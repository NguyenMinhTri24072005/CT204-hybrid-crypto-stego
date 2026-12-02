"""Lossless compression of the secret before encryption (Phase 7, C1).

Spec: ``Plans/05_IMPROVEMENTS/01_SPEC_COMPRESSION.md`` §3, §4.1, §7.

Order is always **compress -> encrypt -> embed** (ciphertext is incompressible) and, on the
receiving side, **extract -> decrypt -> decompress -> reshape**.

Blob format (the plaintext given to the cipher when compression helps)::

    blob = codec_id (1 B) || compressed_bytes        0x01 zlib · 0x02 lzma (.xz) · 0x03 png

Self-detection without any header flag (§3.2) — ``H, W`` come from the stego header:

* encoder: ``plaintext = blob if len(blob) < H·W else raw`` (strict ``<``: raw fallback);
* decoder: ``len == H·W`` -> raw secret; ``len < H·W`` -> blob, decompressed to exactly
  ``H·W`` bytes; ``len > H·W`` -> error.

Decompression-bomb protection (§7): output is never allowed to grow past ``H·W + 1`` bytes;
for PNG the signature and ``IHDR`` (width, height, 8-bit, grayscale) are validated
**before** ``cv2.imdecode`` is called. PNG stores ``(width, height) = (W, H)``, i.e. the
reverse of ``shape = (H, W)``.
"""

from __future__ import annotations

import lzma
import struct
import zlib

import cv2
import numpy as np

from src.crypto.base import BaseCipher
from src.improvements.config_ext import DEFAULT_IMPROVEMENTS, codec_level

CODEC_IDS: dict[str, int] = {"zlib": 0x01, "lzma": 0x02, "png": 0x03}
CODEC_NAMES: dict[int, str] = {v: k for k, v in CODEC_IDS.items()}
CODECS: tuple[str, ...] = tuple(CODEC_IDS)

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
#: signature (8) + IHDR length (4) + "IHDR" (4) + IHDR data (13) + CRC (4)
PNG_MIN_BYTES = 33
#: Safety bound for the xz decoder's dictionary (preset 9 needs ~65 MiB); rejects blobs
#: that declare a huge dictionary instead of allocating it.
LZMA_MEMLIMIT = 1 << 27


class CompressionError(ValueError):
    """Base error of the compression layer (also a ``ValueError`` for old callers)."""


class UnknownCodecError(CompressionError):
    """Codec name or ``codec_id`` byte is not one of zlib / lzma / png."""


class DecompressionError(CompressionError):
    """Blob is corrupt, truncated, too large, or does not decode to exactly H·W bytes."""


class PayloadLengthError(CompressionError):
    """Decrypted plaintext is longer than H·W bytes (cannot be raw nor a valid blob)."""


# ------------------------------------------------------------------------------ helpers
def _shape(shape: tuple[int, int]) -> tuple[int, int]:
    h, w = (int(v) for v in shape)
    if h <= 0 or w <= 0:
        raise ValueError(f"secret shape must be positive, got {shape}")
    return h, w


def normalize_codec(codec: str | None) -> str | None:
    """``None`` / ``'none'`` / ``''`` -> ``None``; otherwise a validated lower-case codec name."""
    if codec is None:
        return None
    name = str(codec).strip().lower()
    if name in ("", "none"):
        return None
    if name not in CODEC_IDS:
        raise UnknownCodecError(f"unknown codec {codec!r}; expected one of {list(CODECS)}")
    return name


def codec_of(blob: bytes) -> str | None:
    """Codec name stored in ``blob[0]``, or ``None`` if the byte is not a known codec id."""
    return CODEC_NAMES.get(blob[0]) if blob else None


def _default_level(codec: str) -> int:
    return codec_level(DEFAULT_IMPROVEMENTS, codec)


# ------------------------------------------------------------------------------ codecs
def compress_secret(
    raw: bytes, shape: tuple[int, int], codec: str, level: int | None = None
) -> bytes:
    """Return ``codec_id || compressed(raw)``. Does **not** apply the raw fallback.

    ``level`` defaults to the value in ``configs/improvements.yaml`` defaults
    (``zlib_level`` / ``lzma_preset`` / ``png_level``).
    """
    h, w = _shape(shape)
    name = normalize_codec(codec)
    if name is None:
        raise UnknownCodecError("compress_secret needs a codec (zlib | lzma | png)")
    raw = bytes(raw)
    if len(raw) != h * w:
        raise ValueError(f"raw secret has {len(raw)} bytes, expected H*W = {h * w}")
    lvl = _default_level(name) if level is None else int(level)

    if name == "zlib":
        data = zlib.compress(raw, lvl)
    elif name == "lzma":
        data = lzma.compress(raw, format=lzma.FORMAT_XZ, preset=lvl)
    else:  # png: 2D image so the row predictors of PNG can work
        img = np.frombuffer(raw, dtype=np.uint8).reshape(h, w)
        ok, buf = cv2.imencode(".png", img, [cv2.IMWRITE_PNG_COMPRESSION, lvl])
        if not ok:
            raise CompressionError(f"PNG encoding failed for shape {(h, w)}")
        data = buf.tobytes()
    return bytes([CODEC_IDS[name]]) + data


def _zlib_decompress(data: bytes, n: int) -> bytes:
    d = zlib.decompressobj()
    try:
        out = d.decompress(data, n + 1)  # never more than H·W + 1 bytes
        if len(out) > n or d.unconsumed_tail:
            raise DecompressionError(f"zlib stream expands beyond H*W = {n} bytes")
        out += d.flush()
    except zlib.error as exc:
        raise DecompressionError(f"invalid zlib stream: {exc}") from exc
    if d.unconsumed_tail != b"" or len(out) > n:
        raise DecompressionError(f"zlib stream expands beyond H*W = {n} bytes")
    if not d.eof:
        raise DecompressionError("truncated zlib stream")
    if d.unused_data:
        raise DecompressionError(f"{len(d.unused_data)} trailing bytes after zlib stream")
    return out


def _lzma_decompress(data: bytes, n: int) -> bytes:
    d = lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=LZMA_MEMLIMIT)
    try:
        out = d.decompress(data, max_length=n + 1)
    except lzma.LZMAError as exc:
        raise DecompressionError(f"invalid xz stream: {exc}") from exc
    if len(out) > n:
        raise DecompressionError(f"xz stream expands beyond H*W = {n} bytes")
    if not d.eof:
        reason = "truncated xz stream" if d.needs_input else "xz stream not finished"
        raise DecompressionError(reason)
    if d.unused_data:
        raise DecompressionError(f"{len(d.unused_data)} trailing bytes after xz stream")
    return out


def validate_png_header(data: bytes, shape: tuple[int, int]) -> None:
    """Check signature + IHDR = (W, H), 8-bit grayscale **before** any decoding."""
    h, w = _shape(shape)
    if len(data) < PNG_MIN_BYTES:
        raise DecompressionError(f"PNG blob too short ({len(data)} < {PNG_MIN_BYTES} bytes)")
    if data[:8] != PNG_SIGNATURE:
        raise DecompressionError("missing PNG signature")
    if data[12:16] != b"IHDR":
        raise DecompressionError("first PNG chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])  # PNG order is (W, H)
    if (width, height) != (w, h):
        raise DecompressionError(
            f"PNG IHDR declares (W, H) = ({width}, {height}), expected ({w}, {h})"
        )
    bit_depth, color_type = data[24], data[25]
    if bit_depth != 8 or color_type != 0:
        raise DecompressionError(
            f"PNG must be 8-bit grayscale, got bit_depth={bit_depth} color_type={color_type}"
        )


def _png_decompress(data: bytes, shape: tuple[int, int]) -> bytes:
    validate_png_header(data, shape)
    try:
        img = cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    except cv2.error as exc:
        raise DecompressionError(f"invalid PNG stream: {exc}") from exc
    if img is None:
        raise DecompressionError("invalid PNG stream (decoder returned nothing)")
    if img.dtype != np.uint8 or tuple(img.shape) != tuple(shape):
        raise DecompressionError(
            f"PNG decoded to {img.shape} {img.dtype}, expected {tuple(shape)} uint8"
        )
    return np.ascontiguousarray(img).tobytes()


def decompress_secret(blob: bytes, shape: tuple[int, int]) -> bytes:
    """Inverse of :func:`compress_secret`; the result is exactly ``H·W`` bytes or an error."""
    h, w = _shape(shape)
    n = h * w
    blob = bytes(blob)
    if len(blob) < 2:
        raise DecompressionError(f"blob too short ({len(blob)} bytes)")
    name = CODEC_NAMES.get(blob[0])
    if name is None:
        raise UnknownCodecError(f"unknown codec id 0x{blob[0]:02x}")
    data = blob[1:]
    if name == "zlib":
        out = _zlib_decompress(data, n)
    elif name == "lzma":
        out = _lzma_decompress(data, n)
    else:
        out = _png_decompress(data, (h, w))
    if len(out) != n:
        raise DecompressionError(f"decompressed {len(out)} bytes, expected H*W = {n}")
    return out


# ------------------------------------------------------------------------------ payload
def encode_payload(
    raw: bytes, shape: tuple[int, int], codec: str | None, level: int | None = None
) -> tuple[bytes, bool]:
    """Apply R1.6: return ``(plaintext, compressed)``.

    ``plaintext`` is the blob only when it is strictly shorter than ``H·W``; otherwise (or
    with ``codec=None``) it is ``raw`` itself, so the ciphertext equals the baseline one.
    """
    h, w = _shape(shape)
    raw = bytes(raw)
    if len(raw) != h * w:
        raise ValueError(f"raw secret has {len(raw)} bytes, expected H*W = {h * w}")
    name = normalize_codec(codec)
    if name is None:
        return raw, False
    blob = compress_secret(raw, (h, w), name, level)
    if len(blob) < h * w:
        return blob, True
    return raw, False


def decode_payload(plaintext: bytes, shape: tuple[int, int]) -> tuple[bytes, bool]:
    """Apply §3.2: return ``(raw, was_compressed)`` from a decrypted plaintext."""
    h, w = _shape(shape)
    n = h * w
    plaintext = bytes(plaintext)
    if len(plaintext) == n:
        return plaintext, False
    if len(plaintext) < n:
        return decompress_secret(plaintext, (h, w)), True
    raise PayloadLengthError(f"plaintext has {len(plaintext)} bytes, more than H*W = {n}")


# ------------------------------------------------------------------------------ decorator
class CompressingCipher(BaseCipher):
    """Decorator around a Phase 2 cipher: ``encrypt = inner.encrypt(encode_payload(x))``,
    ``decrypt = decode_payload(inner.decrypt(c))``.

    The original cipher classes are not modified; the wrapped object is available as
    :attr:`inner`. ``pipeline_ext`` and the UI call ``encode_payload``/``decode_payload``
    directly around the *inner* cipher so that compression and encryption are timed
    separately (01 §4.1); this class is for standalone use of the ``BaseCipher`` contract.
    """

    def __init__(
        self,
        inner: BaseCipher,
        codec: str,
        secret_shape: tuple[int, int],
        *,
        level: int | None = None,
    ) -> None:
        if not isinstance(inner, BaseCipher):
            raise TypeError(f"inner must be a BaseCipher, got {type(inner).__name__}")
        name = normalize_codec(codec)
        if name is None:
            raise UnknownCodecError("CompressingCipher needs a codec (zlib | lzma | png)")
        if secret_shape is None:
            raise ValueError("secret_shape (H, W) is required")
        self._inner = inner
        self._codec = name
        self._shape = _shape(secret_shape)
        self._level = _default_level(name) if level is None else int(level)

    @property
    def inner(self) -> BaseCipher:
        return self._inner

    @property
    def codec(self) -> str:
        return self._codec

    @property
    def level(self) -> int:
        return self._level

    @property
    def secret_shape(self) -> tuple[int, int]:
        return self._shape

    @property
    def name(self) -> str:
        return f"{self._inner.name}+{self._codec}"

    @property
    def block_size(self) -> int | None:
        return self._inner.block_size

    def warmup(self) -> None:
        self._inner.warmup()

    def encrypt(self, plaintext: bytes) -> bytes:
        payload, _ = encode_payload(plaintext, self._shape, self._codec, self._level)
        return self._inner.encrypt(payload)

    def decrypt(self, ciphertext: bytes) -> bytes:
        raw, _ = decode_payload(self._inner.decrypt(ciphertext), self._shape)
        return raw


__all__ = [
    "CODECS",
    "CODEC_IDS",
    "CODEC_NAMES",
    "CompressingCipher",
    "CompressionError",
    "DecompressionError",
    "PayloadLengthError",
    "UnknownCodecError",
    "codec_of",
    "compress_secret",
    "decode_payload",
    "decompress_secret",
    "encode_payload",
    "normalize_codec",
    "validate_png_header",
]
