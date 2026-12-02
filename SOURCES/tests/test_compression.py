"""Phase 7 / I1 tests: src/improvements/compression.py + config_ext.py (05_TEST_RULES §R-COMP).

Covers R-COMP-1 (round-trip), R-COMP-3 (raw fallback, codec level), R-COMP-4 (strictness of
the length rule), R-COMP-5 (clear errors, PNG IHDR checks before imdecode), R-COMP-6
(decompression bomb), R-COMP-8 (CompressingCipher name / .inner) and the improvements config
loader. Pipeline-level rules (R-REG-1, R-COMP-2/3/7/8) live in tests/test_pipeline_ext.py.
"""

from __future__ import annotations

import copy
import lzma
import shutil
import sys
import tracemalloc
import zlib
from pathlib import Path

import cv2
import numpy as np
import pytest
import yaml

from src.config import PROJECT_ROOT, load_config
from src.crypto import CIPHER_NAMES, create_cipher
from src.improvements import compression as comp
from src.improvements.compression import (
    CODEC_IDS,
    CODECS,
    CompressingCipher,
    CompressionError,
    DecompressionError,
    PayloadLengthError,
    UnknownCodecError,
    codec_of,
    compress_secret,
    decode_payload,
    decompress_secret,
    encode_payload,
    normalize_codec,
)
from src.improvements.config_ext import (
    DEFAULT_IMPROVEMENTS,
    codec_level,
    default_improvements_path,
    load_improvements_config,
    selected_codec,
)
from src.pipeline import read_gray


# ------------------------------------------------------------------------------ fixtures
@pytest.fixture(scope="module")
def cfg():
    return load_config()


@pytest.fixture(scope="module")
def coins(cfg) -> np.ndarray:
    return read_gray(cfg["secret"]["path"])  # MATLAB coins 246x300 (BM-01)


def _gradient(h: int, w: int) -> np.ndarray:
    return (np.add.outer(np.arange(h) * 3, np.arange(w) * 2) % 256).astype(np.uint8)


def _noise(h: int, w: int, seed: int = 0) -> np.ndarray:
    return np.random.default_rng(seed).integers(0, 256, (h, w), dtype=np.uint8)


def _structured(h: int = 40, w: int = 57) -> np.ndarray:
    img = _gradient(h, w)
    img[5:9, 3:30] = _noise(4, 27, seed=1)
    return img


@pytest.fixture(scope="module")
def images(coins) -> dict[str, np.ndarray]:
    """R-COMP-1 image set."""
    coins_156 = cv2.resize(coins, (156, 156), interpolation=cv2.INTER_AREA)
    return {
        "coins_246x300": coins,
        "coins_156x156": coins_156,
        "constant_zero": np.zeros((64, 80), dtype=np.uint8),
        "gradient": _gradient(96, 128),
        "random_noise": _noise(64, 64, seed=7),
        "one_by_one": np.array([[173]], dtype=np.uint8),
        "odd_width": _gradient(31, 37),
    }


IMAGE_NAMES = [
    "coins_246x300",
    "coins_156x156",
    "constant_zero",
    "gradient",
    "random_noise",
    "one_by_one",
    "odd_width",
]


# ------------------------------------------------------------------------------ R-COMP-1
@pytest.mark.parametrize("codec", CODECS)
@pytest.mark.parametrize("image_name", IMAGE_NAMES)
def test_payload_round_trip(images, image_name, codec):
    img = images[image_name]
    raw = img.tobytes()
    plaintext, compressed = encode_payload(raw, img.shape, codec, None)
    out, was_compressed = decode_payload(plaintext, img.shape)
    assert out == raw
    assert was_compressed == compressed
    if compressed:
        assert plaintext[0] == CODEC_IDS[codec] and len(plaintext) < len(raw)
    else:
        assert plaintext == raw


@pytest.mark.parametrize("codec", CODECS)
@pytest.mark.parametrize("image_name", IMAGE_NAMES)
def test_blob_round_trip_without_fallback(images, image_name, codec):
    """compress_secret/decompress_secret round-trip even when the blob is not smaller."""
    img = images[image_name]
    blob = compress_secret(img.tobytes(), img.shape, codec)
    assert blob[0] == CODEC_IDS[codec] and codec_of(blob) == codec
    assert decompress_secret(blob, img.shape) == img.tobytes()


@pytest.mark.parametrize("codec", CODECS)
def test_compressible_images_are_compressed(images, codec):
    for name in ("coins_246x300", "coins_156x156", "constant_zero", "gradient"):
        img = images[name]
        _, compressed = encode_payload(img.tobytes(), img.shape, codec, None)
        assert compressed, f"{codec} did not shrink {name}"


@pytest.mark.parametrize("codec", [None, "none", "", "NONE"])
def test_codec_none_returns_raw(images, codec):
    img = images["coins_156x156"]
    assert encode_payload(img.tobytes(), img.shape, codec) == (img.tobytes(), False)


def test_png_blob_is_8bit_gray_with_w_h_order(images):
    img = images["odd_width"]  # 31 x 37, non-square
    data = compress_secret(img.tobytes(), img.shape, "png")[1:]
    comp.validate_png_header(data, img.shape)  # no error
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (37, 31)
    assert data[24] == 8 and data[25] == 0


# ------------------------------------------------------------------------------ R-COMP-3 (unit)
@pytest.mark.parametrize("codec", CODECS)
def test_raw_fallback_on_incompressible_noise(images, codec):
    img = images["random_noise"]
    plaintext, compressed = encode_payload(img.tobytes(), img.shape, codec)
    assert compressed is False
    assert plaintext == img.tobytes()


@pytest.mark.parametrize("codec", CODECS)
def test_one_by_one_always_falls_back(codec):
    raw = bytes([5])
    assert encode_payload(raw, (1, 1), codec) == (raw, False)  # blob >= 2 bytes > H*W


@pytest.mark.parametrize("codec", CODECS)
def test_level_is_used(images, codec):
    img = images["coins_156x156"]
    fast = compress_secret(img.tobytes(), img.shape, codec, 0)
    best = compress_secret(img.tobytes(), img.shape, codec, 9)
    assert len(best) <= len(fast)
    assert decompress_secret(fast, img.shape) == decompress_secret(best, img.shape)


# ------------------------------------------------------------------------------ R-COMP-4
def test_length_rule_is_strict_on_200_random_images():
    rng = np.random.default_rng(2025)
    seen = {True: 0, False: 0}
    for i in range(200):
        h, w = int(rng.integers(1, 25)), int(rng.integers(1, 25))
        kind = i % 4
        if kind == 0:
            img = rng.integers(0, 256, (h, w), dtype=np.uint8)
        elif kind == 1:
            img = np.full((h, w), int(rng.integers(0, 256)), dtype=np.uint8)
        elif kind == 2:
            img = rng.integers(0, 4, (h, w), dtype=np.uint8)
        else:
            img = _gradient(h, w)
        raw = img.tobytes()
        for codec in CODECS:
            plaintext, compressed = encode_payload(raw, (h, w), codec)
            seen[compressed] += 1
            if compressed:
                assert len(plaintext) < h * w
            else:
                assert plaintext == raw and len(plaintext) == h * w
            out, was = decode_payload(plaintext, (h, w))
            assert out == raw and was == compressed
    assert seen[True] > 0 and seen[False] > 0  # both branches exercised


# ------------------------------------------------------------------------------ R-COMP-5
@pytest.mark.parametrize("codec_id", [0x00, 0x04, 0x7F, 0xFF])
def test_unknown_codec_id(codec_id):
    with pytest.raises(UnknownCodecError):
        decompress_secret(bytes([codec_id]) + b"\x00" * 20, (8, 8))
    with pytest.raises(UnknownCodecError):  # also through decode_payload (len < H*W)
        decode_payload(bytes([codec_id]) + b"\x00" * 20, (8, 8))


@pytest.mark.parametrize("bad", ["gzip", "bz2", "webp", "ZLIB2"])
def test_unknown_codec_name(bad):
    with pytest.raises(UnknownCodecError):
        normalize_codec(bad)
    with pytest.raises(UnknownCodecError):
        encode_payload(b"\x00" * 16, (4, 4), bad)


def test_error_hierarchy():
    assert issubclass(UnknownCodecError, CompressionError)
    assert issubclass(DecompressionError, CompressionError)
    assert issubclass(PayloadLengthError, CompressionError)
    assert issubclass(CompressionError, ValueError)


@pytest.mark.parametrize("codec", CODECS)
def test_truncated_blob_raises(codec):
    img = _structured()
    blob = compress_secret(img.tobytes(), img.shape, codec)
    for cut in range(0, len(blob)):
        with pytest.raises(CompressionError):
            decompress_secret(blob[:cut], img.shape)


@pytest.mark.parametrize("codec", CODECS)
def test_bit_flips_never_return_wrong_data(codec):
    """Every single-bit flip raises CompressionError or (only for bits the format ignores:
    deflate end padding, PNG IEND CRC) still yields the exact original. Never a wrong image."""
    img = _structured()
    raw = img.tobytes()
    blob = compress_secret(raw, img.shape, codec)
    detected = total = 0
    for pos in range(len(blob)):
        for bit in (0, 3, 7):
            flipped = bytearray(blob)
            flipped[pos] ^= 1 << bit
            total += 1
            try:
                out = decompress_secret(bytes(flipped), img.shape)
            except CompressionError:
                detected += 1
            else:
                assert out == raw, f"silent corruption at byte {pos} bit {bit}"
    assert detected / total >= 0.95


@pytest.mark.parametrize("codec", CODECS)
def test_flips_inside_compressed_body_raise(codec):
    img = _structured()
    blob = compress_secret(img.tobytes(), img.shape, codec)
    for pos in range(1, len(blob) - 16, max(1, (len(blob) - 17) // 40)):
        flipped = bytearray(blob)
        flipped[pos] ^= 0x10
        with pytest.raises(CompressionError):
            decompress_secret(bytes(flipped), img.shape)


@pytest.mark.parametrize("delta", [-1, +1, -50])
def test_wrong_decompressed_length_zlib_lzma(delta):
    h, w = 20, 30
    raw = _gradient(h, w).tobytes()
    other = (raw * 2)[: h * w + delta]
    for blob in (
        b"\x01" + zlib.compress(other, 9),
        b"\x02" + lzma.compress(other, format=lzma.FORMAT_XZ),
    ):
        with pytest.raises(DecompressionError):
            decompress_secret(blob, (h, w))


def test_trailing_garbage_rejected():
    h, w = 20, 30
    raw = _gradient(h, w).tobytes()
    for blob in (
        b"\x01" + zlib.compress(raw, 9) + b"junk",
        b"\x02" + lzma.compress(raw, format=lzma.FORMAT_XZ) + b"junk",
    ):
        with pytest.raises(DecompressionError):
            decompress_secret(blob, (h, w))


def test_decode_payload_longer_than_hw():
    with pytest.raises(PayloadLengthError):
        decode_payload(b"\x00" * 17, (4, 4))


@pytest.fixture
def no_imdecode(monkeypatch):
    """Fail loudly if cv2.imdecode is reached (checks must run *before* decoding)."""
    calls: list[int] = []

    def _forbidden(*args, **kwargs):  # pragma: no cover - only hit on regression
        calls.append(1)
        raise AssertionError("cv2.imdecode must not be called for an invalid PNG header")

    monkeypatch.setattr(comp.cv2, "imdecode", _forbidden)
    return calls


def _png_bytes(img: np.ndarray) -> bytes:
    ok, buf = cv2.imencode(".png", img)
    assert ok
    return buf.tobytes()


def test_png_ihdr_transposed_shape_rejected_before_imdecode(no_imdecode):
    h, w = 31, 37
    transposed = _gradient(w, h)  # PNG IHDR says (W, H) = (31, 37) instead of (37, 31)
    blob = b"\x03" + _png_bytes(transposed)
    with pytest.raises(DecompressionError, match="IHDR"):
        decompress_secret(blob, (h, w))
    assert not no_imdecode


def test_png_ihdr_other_size_rejected_before_imdecode(no_imdecode):
    blob = b"\x03" + _png_bytes(_gradient(64, 64))
    with pytest.raises(DecompressionError):
        decompress_secret(blob, (32, 32))
    assert not no_imdecode


def test_png_16bit_rejected_before_imdecode(no_imdecode):
    img16 = (_gradient(20, 30).astype(np.uint16) * 257)
    data = _png_bytes(img16)
    assert data[24] == 16
    with pytest.raises(DecompressionError, match="bit_depth"):
        decompress_secret(b"\x03" + data, (20, 30))
    assert not no_imdecode


def test_png_color_rejected_before_imdecode(no_imdecode):
    rgb = np.dstack([_gradient(20, 30)] * 3)
    rgb[..., 1] = 255 - rgb[..., 1]
    data = _png_bytes(rgb)
    assert data[25] != 0
    with pytest.raises(DecompressionError, match="color_type"):
        decompress_secret(b"\x03" + data, (20, 30))
    assert not no_imdecode


def test_png_short_bad_signature_and_chunk_rejected_before_imdecode(no_imdecode):
    good = compress_secret(_gradient(20, 30).tobytes(), (20, 30), "png")
    data = good[1:]
    cases = [
        data[:32],  # shorter than 33 bytes
        b"\x00" + data[1:],  # signature broken
        data[:12] + b"IDAT" + data[16:],  # first chunk not IHDR
    ]
    for case in cases:
        with pytest.raises(DecompressionError):
            decompress_secret(b"\x03" + case, (20, 30))
    assert not no_imdecode


# ------------------------------------------------------------------------------ R-COMP-6
_BOMB_BYTES = 50 * 1024 * 1024  # 50 MB of zeros


@pytest.fixture(scope="module")
def bombs() -> dict[str, bytes]:
    zeros = bytes(_BOMB_BYTES)
    out = {
        "zlib": b"\x01" + zlib.compress(zeros, 9),
        "lzma": b"\x02" + lzma.compress(zeros, format=lzma.FORMAT_XZ, preset=1),
    }
    del zeros
    return out


@pytest.mark.parametrize("codec", ["zlib", "lzma"])
def test_decompression_bomb_is_capped(bombs, codec):
    blob = bombs[codec]
    assert len(blob) < 1024 * 1024  # tiny blob that expands to 50 MB
    tracemalloc.start()
    try:
        with pytest.raises(DecompressionError, match="beyond"):
            decompress_secret(blob, (100, 100))
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    assert peak < 16 * 1024 * 1024, f"peak {peak / 2**20:.1f} MiB: output was not capped"


def test_bomb_cap_is_exactly_hw_plus_one(monkeypatch):
    """The zlib/lzma decoders are asked for at most H*W + 1 bytes."""
    h, w = 10, 10
    requested: list[int] = []
    real_obj = zlib.decompressobj

    class _Spy:
        def __init__(self):
            self._d = real_obj()

        def decompress(self, data, max_length=0):
            requested.append(max_length)
            return self._d.decompress(data, max_length)

        def __getattr__(self, name):
            return getattr(self._d, name)

    monkeypatch.setattr(comp.zlib, "decompressobj", _Spy)
    with pytest.raises(DecompressionError):
        decompress_secret(b"\x01" + zlib.compress(bytes(1000)), (h, w))
    assert requested == [h * w + 1]


# ------------------------------------------------------------------------------ R-COMP-8 (unit)
@pytest.mark.parametrize("name", CIPHER_NAMES)
@pytest.mark.parametrize("codec", CODECS)
def test_compressing_cipher_contract(cfg, coins, name, codec):
    inner = create_cipher(name, cfg)
    wrapped = CompressingCipher(inner, codec, coins.shape)
    assert wrapped.inner is inner
    assert wrapped.name == f"{inner.name}+{codec}"
    assert wrapped.block_size == inner.block_size
    assert wrapped.codec == codec and wrapped.secret_shape == coins.shape
    wrapped.warmup()
    ct = wrapped.encrypt(coins.tobytes())
    assert len(ct) < coins.size  # coins compress well with every codec
    assert wrapped.decrypt(ct) == coins.tobytes()
    blob, _ = encode_payload(coins.tobytes(), coins.shape, codec)
    assert ct == inner.encrypt(blob)  # decorator == explicit encode + inner.encrypt


def test_compressing_cipher_name_example(cfg):
    wrapped = CompressingCipher(create_cipher("aes", cfg), "zlib", (4, 4))
    assert wrapped.name == "aes+zlib"


def test_compressing_cipher_rejects_bad_args(cfg):
    inner = create_cipher("aes", cfg)
    with pytest.raises(UnknownCodecError):
        CompressingCipher(inner, "none", (4, 4))
    with pytest.raises(ValueError):
        CompressingCipher(inner, "zlib", None)
    with pytest.raises(TypeError):
        CompressingCipher(object(), "zlib", (4, 4))


# ------------------------------------------------------------------------------ config_ext
def test_improvements_yaml_matches_defaults():
    path = PROJECT_ROOT / "configs" / "improvements.yaml"
    assert path.is_file()
    with open(path, encoding="utf-8") as f:
        assert yaml.safe_load(f) == DEFAULT_IMPROVEMENTS


def test_load_default_config_everything_off():
    cfg = load_improvements_config()
    assert cfg == DEFAULT_IMPROVEMENTS
    assert cfg["compression"]["enabled"] is False
    assert cfg["stego_ext"]["mode"] == "replacement"
    assert selected_codec(cfg) is None
    assert codec_level(cfg, "zlib") == 9 and codec_level(cfg, "lzma") == 9


def test_explicit_missing_path_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_improvements_config(tmp_path / "nope.yaml")


def test_partial_yaml_is_filled_with_defaults(tmp_path):
    path = tmp_path / "improvements.yaml"
    path.write_text("compression:\n  enabled: true\n  codec: png\n", encoding="utf-8")
    cfg = load_improvements_config(path)
    assert cfg["compression"]["enabled"] is True and cfg["compression"]["codec"] == "png"
    assert cfg["compression"]["png_level"] == 9
    assert cfg["stego_ext"] == DEFAULT_IMPROVEMENTS["stego_ext"]
    assert selected_codec(cfg) == "png"


def test_frozen_bundle_without_file_returns_default_copy(monkeypatch, tmp_path):
    bundle = tmp_path / "bundle"
    (bundle / "configs").mkdir(parents=True)
    shutil.copy(PROJECT_ROOT / "configs" / "default.yaml", bundle / "configs" / "default.yaml")
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "_MEIPASS", str(bundle), raising=False)
    assert default_improvements_path() == bundle.resolve() / "configs" / "improvements.yaml"
    before = copy.deepcopy(DEFAULT_IMPROVEMENTS)
    cfg = load_improvements_config()
    assert cfg == DEFAULT_IMPROVEMENTS and cfg is not DEFAULT_IMPROVEMENTS
    cfg["compression"]["enabled"] = True  # deep copy: module defaults untouched
    cfg["benchmark_ext"]["codecs"].append("webp")
    assert DEFAULT_IMPROVEMENTS == before


def test_frozen_bundle_reads_meipass_file(monkeypatch, tmp_path):
    bundle = tmp_path / "bundle"
    (bundle / "configs").mkdir(parents=True)
    (bundle / "configs" / "improvements.yaml").write_text(
        "compression:\n  enabled: true\n  codec: lzma\n  lzma_preset: 6\n", encoding="utf-8"
    )
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "_MEIPASS", str(bundle), raising=False)
    cfg = load_improvements_config()
    assert selected_codec(cfg) == "lzma" and codec_level(cfg, "lzma") == 6


def test_not_frozen_ignores_meipass(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "frozen", False, raising=False)
    monkeypatch.setattr(sys, "_MEIPASS", str(tmp_path), raising=False)
    assert default_improvements_path() == PROJECT_ROOT / "configs" / "improvements.yaml"


def test_codec_level_unknown_codec():
    with pytest.raises(ValueError):
        codec_level(DEFAULT_IMPROVEMENTS, "webp")
