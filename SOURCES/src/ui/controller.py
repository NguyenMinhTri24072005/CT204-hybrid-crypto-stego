"""UI business layer: pure Python, independent of Tk windows (unit-testable).

It only *composes* the Phase 1–4 core (crypto, stego, pipeline, metrics) and the Phase 7
improvements (``src.improvements``: lossless compression C1, LSB matching C2); it never
changes them. With the default options (no compression, LSB replacement) every workflow
goes through the original ``run_pipeline`` so the baseline behaviour is bit-identical.
"""

from __future__ import annotations

import hashlib
import math
import zlib
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from typing import Any

import cv2
import numpy as np
import pandas as pd

from src.crypto import (
    AESCipher,
    BaseCipher,
    ChaoticCipher,
    DES3Cipher,
    ciphertext_to_image_view,
    create_cipher,
    derive_bytes,
)
from src.improvements.compression import (
    CODECS,
    CompressionError,
    PayloadLengthError,
    codec_of,
    decode_payload,
    normalize_codec,
)
from src.improvements.config_ext import codec_level, load_improvements_config
from src.improvements.lsb_matching import STEGO_MODES, check_stego_mode
from src.improvements.lsb_matching import change_rate as _change_rate
from src.improvements.pipeline_ext import (
    PipelineExtResult,
    ciphertext_bytes_1d,
    payload_bpp,
    run_pipeline_ext,
)
from src.improvements.steganalysis import DEFAULT_THRESHOLD as CHI2_THRESHOLD
from src.improvements.steganalysis import pov_chi_square_pvalue
from src.pipeline import PipelineResult, read_gray, read_rgb, run_pipeline, save_gray_png, save_stego_png
from src.stego.lsb import HEADER_BITS, HEADER_STRUCT, MAGIC, MAX_SUPPORTED_LSB, VERSION, extract

# ------------------------------------------------------------------------- constants
CIPHER_ORDER: tuple[str, ...] = ("3des", "aes", "chaotic")
CIPHER_LABELS = {
    "3des": "3DES-192 (CBC)",
    "aes": "AES-128 (CBC)",
    "chaotic": "Chaotic (Logistic + ECC)",
}
_ALIASES = {"3des": "3des", "des3": "3des", "aes": "aes", "chaotic": "chaotic"}

KEY_MODE_PAPER = "paper_default"
KEY_MODE_PASSPHRASE = "passphrase"
KEY_MODES = (KEY_MODE_PAPER, KEY_MODE_PASSPHRASE)
KEY_MODE_LABELS = {
    KEY_MODE_PAPER: "Chuẩn bài báo (Seed 2025)",
    KEY_MODE_PASSPHRASE: "Mật khẩu tùy chỉnh (Passphrase)",
}

# Phase 7 improvements (Plans/05_IMPROVEMENTS): C1 compression codecs, C2 embedding modes.
CODEC_NONE = "none"
CODEC_ORDER: tuple[str, ...] = CODECS  # ("zlib", "lzma", "png")
CODEC_LABELS = {
    CODEC_NONE: "Không nén",
    "zlib": "zlib (deflate)",
    "lzma": "lzma (xz)",
    "png": "png (lossless)",
}
STEGO_MODE_REPLACEMENT = "replacement"
STEGO_MODE_MATCHING = "matching"
STEGO_MODE_ORDER: tuple[str, ...] = STEGO_MODES  # ("replacement", "matching")
STEGO_MODE_LABELS = {
    STEGO_MODE_REPLACEMENT: "LSB replacement (bài báo)",
    STEGO_MODE_MATCHING: "LSB matching ±1 (OPAP khi k ≥ 2)",
}
DECOMPRESS_HINT = ("dữ liệu sau giải mã không phải luồng nén hợp lệ — thường do SAI KHÓA "
                   "(với Chaotic) hoặc payload đã bị sửa đổi")

TABLE2_SECRET_SIZE = (156, 156)  # BM-01: fills ~99.1% of the 1-LSB capacity of 256×256×3
MATLAB_COINS_SHAPE = (246, 300)

# Bit of the header flipped by the "flip_header_bit" tamper. The spec text mentions flat[16],
# but bit 16 is the MSB of header byte 2 (inside the magic "HCST"), so the magic would break
# instead of the CRC. Bit 87 is the LSB of byte 10 (ciphertext_len), inside the CRC-protected
# bytes 4..13: the magic stays "HCST" and the CRC-16 check fails, as the demo intends.
HEADER_TAMPER_BIT = 87
PAYLOAD_FLIP_FRACTION = 0.01
GAUSSIAN_SIGMA = 2.0
TAMPER_SEED = 2025

# Raut et al., ICITSC 2025, Table 2 (averages over 8,000 Linnaeus 5 images).
# The paper reports a single "Avg. Entropy" column; it is used for both entropy rows.
PAPER_TABLE2_REFERENCE: dict[str, dict[str, float]] = {
    "3des": {"mse": 0.499975, "psnr": 51.15389, "ssim": 0.998495, "enc_time_s": 0.003552,
             "npcr_enc": 99.59214, "uaci_enc": 30.80843, "corr_enc": 0.00032,
             "entropy_stego": 7.047627, "entropy_enc": 7.047627},
    "aes": {"mse": 0.500006, "psnr": 51.15373, "ssim": 0.998494, "enc_time_s": 0.000601,
            "npcr_enc": 99.61924, "uaci_enc": 30.81756, "corr_enc": -0.00407,
            "entropy_stego": 7.047762, "entropy_enc": 7.047762},
    "chaotic": {"mse": 0.499321, "psnr": 51.14436, "ssim": 0.998099, "enc_time_s": 3.62e-05,
                "npcr_enc": 99.63957, "uaci_enc": 30.96067, "corr_enc": -0.00984,
                "entropy_stego": 6.952836, "entropy_enc": 6.952836},
}
TABLE2_METRICS: tuple[tuple[str, str], ...] = (
    ("mse", "MSE"),
    ("psnr", "PSNR (dB)"),
    ("ssim", "SSIM"),
    ("enc_time_s", "EncTime (s)"),
    ("npcr_enc", "NPCR (%)"),
    ("uaci_enc", "UACI (%)"),
    ("corr_enc", "Correlation"),
    ("entropy_stego", "Entropy Stego"),
    ("entropy_enc", "Entropy Cipher"),
)


# ----------------------------------------------------------------------- key modes
def canonical_cipher_name(name: str) -> str:
    canonical = _ALIASES.get(str(name).strip().lower())
    if canonical is None:
        raise ValueError(f"Thuật toán không hợp lệ: {name!r} (chọn 3des, aes hoặc chaotic)")
    return canonical


def _passphrase_digest(cipher: str, passphrase: str | None) -> bytes:
    if passphrase is None or not str(passphrase).strip():
        raise ValueError("Mật khẩu (passphrase) không được để trống.")
    return hashlib.sha256(f"ct204-ui:{cipher}:{passphrase}".encode("utf-8")).digest()


def build_ui_cipher(
    cipher_name: str,
    cfg: dict[str, Any],
    *,
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    cache_chaotic_mask: bool = False,
) -> BaseCipher:
    """Cipher for the UI in one of two key modes (spec §3.2).

    - ``paper_default``: exactly ``create_cipher`` (bit-identical to the CLI scripts).
    - ``passphrase``: every cipher's key stream is derived from SHA-256 of the passphrase.
    """
    name = canonical_cipher_name(cipher_name)
    if key_mode == KEY_MODE_PAPER:
        return create_cipher(name, cfg, cache_chaotic_mask=cache_chaotic_mask)
    if key_mode != KEY_MODE_PASSPHRASE:
        raise ValueError(f"Chế độ khóa không hợp lệ: {key_mode!r}")

    digest = _passphrase_digest(name, passphrase)
    seed_int = int.from_bytes(digest[:8], "big")
    if name == "3des":
        iv = derive_bytes(seed_int, 8, "ui:3des:iv")
        for attempt in range(64):
            try:
                return DES3Cipher(derive_bytes(seed_int, 24, f"ui:3des:key:{attempt}"), iv)
            except ValueError:
                continue  # degenerate 3DES key, try the next candidate
        raise RuntimeError("Không dẫn xuất được khóa 3DES hợp lệ từ mật khẩu.")
    if name == "aes":
        return AESCipher(derive_bytes(seed_int, 16, "ui:aes:key"),
                         derive_bytes(seed_int, 16, "ui:aes:iv"))
    x0 = 0.1 + 0.8 * (int.from_bytes(digest[8:16], "big") / 2**64)
    r = float(cfg["crypto"]["chaotic"]["r"])
    return ChaoticCipher(x0=x0, r=r, ecc_seed=int(seed_int & 0x7FFFFFFF),
                         cache_mask=cache_chaotic_mask)


def mutate_passphrase(passphrase: str) -> str:
    """Change exactly one character (the last one) — for the wrong-key demo."""
    if not passphrase:
        return "x"
    last = passphrase[-1]
    changed = chr(ord(last) ^ 1)
    if not changed.isprintable() or changed.isspace():
        changed = "a" if last != "a" else "b"
    return passphrase[:-1] + changed


def build_wrong_key_cipher(
    cipher_name: str,
    cfg: dict[str, Any],
    *,
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    cache_chaotic_mask: bool = False,
) -> tuple[BaseCipher, str]:
    """A deliberately wrong key of the same cipher, plus a Vietnamese description."""
    name = canonical_cipher_name(cipher_name)
    if key_mode == KEY_MODE_PASSPHRASE:
        wrong = mutate_passphrase(str(passphrase or ""))
        cipher = build_ui_cipher(name, cfg, key_mode=KEY_MODE_PASSPHRASE, passphrase=wrong,
                                 cache_chaotic_mask=cache_chaotic_mask)
        return cipher, f"Mật khẩu lệch đúng 1 ký tự: “{wrong}”"
    seed = int(cfg["crypto"]["key_seed"])
    cipher = create_cipher(name, cfg, seed_offset=1, cache_chaotic_mask=cache_chaotic_mask)
    if name == "chaotic":
        ecc = int(cfg["crypto"]["chaotic"]["ecc_seed"])
        return cipher, f"ECC seed {ecc + 1} thay vì {ecc}"
    return cipher, f"Khóa dẫn xuất từ seed {seed + 1} thay vì {seed}"


# -------------------------------------------------------------------------- images
def normalize_cover(cover_rgb: np.ndarray, cfg: dict[str, Any]) -> np.ndarray:
    """Resize the cover to ``stego.cover_size`` (256×256 in the paper) with INTER_AREA."""
    h, w = (int(v) for v in cfg["stego"]["cover_size"])
    if cover_rgb.shape[:2] == (h, w):
        return np.ascontiguousarray(cover_rgb, dtype=np.uint8)
    return np.ascontiguousarray(cv2.resize(cover_rgb, (w, h), interpolation=cv2.INTER_AREA))


def resize_secret(secret_gray: np.ndarray, size: tuple[int, int] | None) -> np.ndarray:
    if size is None or tuple(secret_gray.shape[:2]) == tuple(size):
        return np.ascontiguousarray(secret_gray, dtype=np.uint8)
    h, w = int(size[0]), int(size[1])
    if h <= 0 or w <= 0:
        raise ValueError(f"Kích thước secret không hợp lệ: {size}")
    return np.ascontiguousarray(cv2.resize(secret_gray, (w, h), interpolation=cv2.INTER_AREA))


def matlab_coins_in_memory() -> np.ndarray:
    """MATLAB-like 246×300 coins image built in RAM (never written to disk)."""
    from skimage import data as skdata

    return np.ascontiguousarray(cv2.resize(
        skdata.coins(), (MATLAB_COINS_SHAPE[1], MATLAB_COINS_SHAPE[0]),
        interpolation=cv2.INTER_AREA))


def sample_cover_path(cfg: dict[str, Any]) -> Path:
    return Path(cfg["paths"]["sample_dir"]) / "cover.jpg"


def load_sample_cover(cfg: dict[str, Any]) -> np.ndarray:
    return read_rgb(sample_cover_path(cfg))


def load_sample_secret(cfg: dict[str, Any]) -> np.ndarray:
    path = Path(cfg["secret"]["path"])
    return read_gray(path) if path.is_file() else matlab_coins_in_memory()


def compute_diff_heatmap(cover_used_rgb: np.ndarray, stego_rgb: np.ndarray,
                         gain: float = 50.0) -> np.ndarray:
    """``|cover − stego| × gain`` clipped to uint8 so LSB-carrying pixels become visible."""
    a = np.asarray(cover_used_rgb)
    b = np.asarray(stego_rgb)
    if a.shape != b.shape:
        raise ValueError(f"Kích thước không khớp: {a.shape} vs {b.shape}")
    diff = np.abs(a.astype(np.int16) - b.astype(np.int16)).astype(np.float32) * float(gain)
    return np.clip(diff, 0, 255).astype(np.uint8)


build_diff_heatmap = compute_diff_heatmap


def compare_images(reference: np.ndarray, candidate: np.ndarray) -> dict[str, Any]:
    """MSE, PSNR, bit error rate and exactness between two equally shaped uint8 images."""
    ref = np.asarray(reference, dtype=np.uint8)
    cand = np.asarray(candidate, dtype=np.uint8)
    if ref.shape != cand.shape:
        raise ValueError(f"Kích thước không khớp: {ref.shape} vs {cand.shape}")
    diff = ref.astype(np.float64) - cand.astype(np.float64)
    mse = float(np.mean(diff * diff))
    psnr = float("inf") if mse == 0.0 else 10.0 * math.log10(255.0**2 / mse)
    bit_errors = int(np.unpackbits(np.bitwise_xor(ref, cand).reshape(-1)).sum())
    return {"mse": mse, "psnr": psnr, "bit_error_rate": bit_errors / (ref.size * 8),
            "is_exact": bool(np.array_equal(ref, cand))}


# ------------------------------------------------------------------- encrypt flow
@dataclass
class EncryptWorkflowResult:
    cipher_name: str
    key_mode: str
    pipeline: PipelineResult
    diff_heatmap: np.ndarray
    cover_input_shape: tuple[int, ...]
    diff_gain: float = 50.0

    @property
    def cipher_label(self) -> str:
        return CIPHER_LABELS[self.cipher_name]

    @property
    def metrics(self) -> dict[str, float]:
        return self.pipeline.metrics

    @property
    def stego_rgb(self) -> np.ndarray:
        return self.pipeline.stego_rgb

    @property
    def cover_used_rgb(self) -> np.ndarray:
        return self.pipeline.cover_used_rgb

    @property
    def secret_gray(self) -> np.ndarray:
        return self.pipeline.secret

    @property
    def encrypted_view(self) -> np.ndarray:
        return self.pipeline.encrypted_view

    @property
    def recovered(self) -> np.ndarray:
        return self.pipeline.recovered

    @property
    def num_lsb(self) -> int:
        return self.pipeline.embed.num_lsb

    @property
    def ciphertext_len(self) -> int:
        return len(self.pipeline.ciphertext)

    @property
    def was_scaled_up(self) -> bool:
        return self.pipeline.embed.was_scaled_up

    @property
    def enc_time_s(self) -> float:
        return self.pipeline.enc_time_s

    @property
    def is_exact(self) -> bool:
        return self.pipeline.is_exact

    # ------------------------------------------------ Phase 7 (compression / matching)
    @property
    def is_improved(self) -> bool:
        """True when the run went through ``run_pipeline_ext`` (compression and/or matching)."""
        return isinstance(self.pipeline, PipelineExtResult)

    @property
    def codec(self) -> str | None:
        """Requested codec (``None`` = compression off)."""
        return self.pipeline.codec if self.is_improved else None

    @property
    def compressed(self) -> bool:
        """True when the compressed blob (not the raw secret) was encrypted (raw fallback → False)."""
        return bool(self.pipeline.compressed) if self.is_improved else False

    @property
    def stego_mode(self) -> str:
        return self.pipeline.stego_mode if self.is_improved else STEGO_MODE_REPLACEMENT

    @property
    def raw_len(self) -> int:
        """Secret size in bytes (H·W)."""
        return int(self.pipeline.raw_len) if self.is_improved else int(self.secret_gray.size)

    @property
    def blob_len(self) -> int:
        """Plaintext length given to the cipher (= raw_len without compression)."""
        return int(self.pipeline.blob_len) if self.is_improved else int(self.secret_gray.size)

    @property
    def compress_ratio(self) -> float:
        """``raw_len / blob_len`` (1.0 without compression)."""
        return float(self.pipeline.compress_ratio) if self.is_improved else 1.0

    @property
    def compress_time_s(self) -> float:
        return float(self.pipeline.compress_time_s) if self.is_improved else 0.0

    @cached_property
    def bpp(self) -> float:
        """Payload bits per cover channel value: ``8·ct_len / (3·H_c·W_c)``."""
        if self.is_improved:
            return float(self.pipeline.bpp)
        return payload_bpp(self.ciphertext_len, self.cover_used_rgb.shape)

    @cached_property
    def change_rate(self) -> float:
        """Fraction of cover channel values changed by the embedding."""
        if self.is_improved:
            return float(self.pipeline.change_rate)
        return _change_rate(self.cover_used_rgb, self.stego_rgb)

    @cached_property
    def chi2_p(self) -> float:
        """PoV χ² p-value of the stego image (> 0.95 ⇒ flagged as stego)."""
        if self.is_improved and self.pipeline.chi2_p is not None:
            return float(self.pipeline.chi2_p)
        return pov_chi_square_pvalue(self.stego_rgb)

    @property
    def chi2_flagged(self) -> bool:
        return bool(self.chi2_p > CHI2_THRESHOLD)

    @cached_property
    def ciphertext_1d(self) -> np.ndarray:
        """Exactly ``ct_len`` ciphertext bytes — histograms use this, never the 2D view
        (which is zero-padded when the ciphertext is shorter than H·W)."""
        return ciphertext_bytes_1d(self.pipeline.ciphertext)

    @property
    def ciphertext_bytes_1d(self) -> np.ndarray:  # name used in 03 §I4
        return self.ciphertext_1d

    @property
    def summary_text(self) -> str:
        """Compact one-line description: ``raw_len → ct_len (×ratio) · k-LSB · ...``."""
        codec = self.codec or CODEC_NONE
        if self.codec is None:
            comp = "không nén"
        elif self.compressed:
            comp = f"{codec} ×{self.compress_ratio:.2f}"
        else:
            comp = f"{codec}: nén không lợi → giữ bản thô"
        return (f"{self.raw_len:,} → {self.ciphertext_len:,} B ({comp}) · {self.num_lsb}-LSB · "
                f"{'phóng ảnh phủ' if self.was_scaled_up else 'không phóng'}")


def _improvement_rng(icfg: Mapping[str, Any]) -> np.random.Generator:
    return np.random.default_rng(int(icfg["stego_ext"]["matching_seed"]))


def improvement_defaults(icfg: Mapping[str, Any] | None = None) -> dict[str, Any]:
    """Initial UI state from ``configs/improvements.yaml`` (missing file -> built-in defaults).

    Returns ``{"enabled": bool, "codec": "zlib"|"lzma"|"png", "stego_mode": str}``; the
    shipped yaml has compression off and LSB replacement, i.e. the paper's baseline.
    """
    try:
        cfg = dict(icfg) if icfg is not None else load_improvements_config()
    except (OSError, ValueError):
        cfg = load_improvements_config(None)
    comp = cfg.get("compression") or {}
    try:
        codec = normalize_codec(comp.get("codec")) or CODEC_ORDER[0]
    except CompressionError:
        codec = CODEC_ORDER[0]
    try:
        mode = check_stego_mode((cfg.get("stego_ext") or {}).get("mode", STEGO_MODE_REPLACEMENT))
    except ValueError:
        mode = STEGO_MODE_REPLACEMENT
    return {"enabled": bool(comp.get("enabled", False)), "codec": codec, "stego_mode": mode}


def run_encrypt_workflow(
    cover_rgb: np.ndarray,
    secret_gray: np.ndarray,
    cfg: dict[str, Any],
    *,
    cipher_name: str = "aes",
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    cache_chaotic_mask: bool = False,
    normalize: bool = True,
    secret_size: tuple[int, int] | None = None,
    diff_gain: float = 50.0,
    compression: str | None = None,
    stego_mode: str = STEGO_MODE_REPLACEMENT,
    improvements_cfg: Mapping[str, Any] | None = None,
) -> EncryptWorkflowResult:
    """encrypt (timed) → embed → extract → decrypt → metrics, entirely in RAM.

    ``compression`` (``None``/``"none"``, ``"zlib"``, ``"lzma"``, ``"png"``) and ``stego_mode``
    (``"replacement"`` | ``"matching"``) select the Phase 7 improvements. With both at their
    defaults the original ``run_pipeline`` is called (R-UI-1); otherwise ``run_pipeline_ext``
    is called with the *inner* cipher (never a ``CompressingCipher``), the codec level from
    ``configs/improvements.yaml`` and a matching RNG seeded with ``stego_ext.matching_seed``.
    """
    name = canonical_cipher_name(cipher_name)
    codec = normalize_codec(compression)
    mode = check_stego_mode(stego_mode)
    cipher = build_ui_cipher(name, cfg, key_mode=key_mode, passphrase=passphrase,
                             cache_chaotic_mask=cache_chaotic_mask)
    cover = normalize_cover(cover_rgb, cfg) if normalize else np.ascontiguousarray(cover_rgb)
    secret = resize_secret(secret_gray, secret_size)
    stego_cfg = cfg["stego"]
    max_lsb = int(stego_cfg["max_lsb"])
    interpolation = str(stego_cfg.get("scale_up_interpolation", "cubic"))
    if codec is None and mode == STEGO_MODE_REPLACEMENT:
        result: PipelineResult = run_pipeline(
            secret, cover, cipher, max_lsb=max_lsb, interpolation=interpolation,
            compute_metrics=True, warmup=True,
        )
    else:
        icfg = improvements_cfg if improvements_cfg is not None else load_improvements_config()
        result = run_pipeline_ext(
            secret, cover, cipher,
            codec=codec, level=codec_level(icfg, codec) if codec else None,
            stego_mode=mode, rng=_improvement_rng(icfg),
            max_lsb=max_lsb, interpolation=interpolation,
            compute_metrics=True, warmup=True,
        )
    return EncryptWorkflowResult(
        cipher_name=name, key_mode=key_mode, pipeline=result,
        diff_heatmap=compute_diff_heatmap(result.cover_used_rgb, result.stego_rgb, diff_gain),
        cover_input_shape=tuple(np.asarray(cover_rgb).shape), diff_gain=diff_gain,
    )


# ---------------------------------------------------------------- header inspector
@dataclass
class HeaderInspection:
    is_valid: bool
    magic_raw: bytes
    version: int | None
    num_lsb: int | None
    secret_shape: tuple[int, int] | None
    ciphertext_len: int | None
    crc_expected: int | None  # CRC-16 recomputed from header bytes 0..13
    crc_actual: int | None  # CRC-16 stored in header bytes 14..15
    error_message: str | None
    raw_header: bytes = b""

    @property
    def magic_text(self) -> str:
        return "".join(chr(b) if 32 <= b < 127 else "·" for b in self.magic_raw)

    @property
    def crc_ok(self) -> bool:
        return self.crc_expected is not None and self.crc_expected == self.crc_actual

    @property
    def status_text(self) -> str:
        return "HỢP LỆ ✅" if self.is_valid else "LỖI TOÀN VẸN ❌"


def inspect_stego_header(stego_rgb: np.ndarray) -> HeaderInspection:
    """Parse the 16-byte header at 1 LSB of ``flat[0:128]`` without raising (spec §3.3)."""
    arr = np.asarray(stego_rgb)
    empty = HeaderInspection(False, b"", None, None, None, None, None, None, None)
    if arr.dtype != np.uint8:
        empty.error_message = f"Ảnh phải là uint8, nhận {arr.dtype}."
        return empty
    flat = np.ascontiguousarray(arr).reshape(-1)
    if flat.size < HEADER_BITS:
        empty.error_message = f"Ảnh quá nhỏ: {flat.size} < {HEADER_BITS} giá trị kênh để chứa Header."
        return empty

    raw = np.packbits(flat[:HEADER_BITS] & 1).tobytes()
    magic, version, num_lsb, h, w, ct_len, crc_stored = HEADER_STRUCT.unpack(raw)
    crc_calc = zlib.crc32(raw[:14]) & 0xFFFF
    if magic != MAGIC:
        return HeaderInspection(
            False, magic, None, None, None, None, None, None,
            f"Sai chữ ký Magic: đọc được {magic!r} thay vì {MAGIC!r} — ảnh không chứa tin "
            "hoặc LSB đã bị phá hủy (nén JPEG / nhiễu).", raw)

    info = HeaderInspection(True, magic, version, num_lsb, (h, w), ct_len, crc_calc, crc_stored,
                            None, raw)
    if crc_calc != crc_stored:
        info.is_valid = False
        info.error_message = (f"CRC-16 mismatch: tính lại 0x{crc_calc:04X} ≠ lưu trong Header "
                              f"0x{crc_stored:04X} — metadata đã bị giả mạo/hỏng.")
    elif version != VERSION:
        info.is_valid = False
        info.error_message = f"Phiên bản Header không hỗ trợ: {version} (cần {VERSION})."
    elif not 1 <= num_lsb <= MAX_SUPPORTED_LSB:
        info.is_valid = False
        info.error_message = f"num_lsb không hợp lệ: {num_lsb}."
    elif h == 0 or w == 0:
        info.is_valid = False
        info.error_message = f"Kích thước secret không hợp lệ: {h}×{w}."
    elif HEADER_BITS + math.ceil(8 * ct_len / num_lsb) > flat.size:
        info.is_valid = False
        info.error_message = (f"Header khai {ct_len:,} byte ở {num_lsb}-LSB, vượt sức chứa ảnh "
                              f"({flat.size:,} kênh).")
    return info


# ------------------------------------------------------------------- decrypt flow
@dataclass
class DecryptWorkflowResult:
    success: bool
    stage: str  # "header" | "extract" | "decrypt" | "decompress" | "ok"
    cipher_name: str
    key_mode: str
    header: HeaderInspection
    message: str
    recovered: np.ndarray | None = None
    raw_corrupted_preview: np.ndarray | None = None
    secret_shape: tuple[int, int] | None = None
    num_lsb: int | None = None
    ciphertext_len: int | None = None
    dec_time_s: float | None = None
    recovery_mse: float | None = None
    recovery_psnr: float | None = None
    bit_error_rate: float | None = None
    is_exact: bool | None = None
    key_description: str = ""
    extra: dict[str, Any] = field(default_factory=dict)

    @property
    def display_image(self) -> np.ndarray | None:
        return self.recovered if self.recovered is not None else self.raw_corrupted_preview

    @property
    def was_compressed(self) -> bool | None:
        """Compression detected from the plaintext length (01 §3.2); ``None`` if not decrypted."""
        return self.extra.get("was_compressed")

    @property
    def codec(self) -> str | None:
        """Codec read from the blob's first byte when compressed (``None`` otherwise)."""
        return self.extra.get("codec")

    @property
    def compression_text(self) -> str:
        """Vietnamese "Phát hiện nén" line for Tab 2."""
        if self.was_compressed is None:
            return "Phát hiện nén: —"
        if self.was_compressed:
            return f"Phát hiện nén: Có ({self.codec or 'codec không rõ'})"
        return "Phát hiện nén: Không"


def _raw_block_decrypt(cipher: BaseCipher, ciphertext: bytes) -> bytes | None:
    """CBC decryption WITHOUT unpadding (to show the noise produced by a wrong key)."""
    from Crypto.Cipher import AES, DES3

    if isinstance(cipher, AESCipher):
        module, block = AES, 16
    elif isinstance(cipher, DES3Cipher):
        module, block = DES3, 8
    else:
        return None
    if not ciphertext or len(ciphertext) % block:
        return None
    return module.new(cipher.key, module.MODE_CBC, iv=cipher.iv).decrypt(ciphertext)


def run_decrypt_workflow(
    stego_rgb: np.ndarray,
    cfg: dict[str, Any],
    *,
    cipher_name: str = "aes",
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    reference_secret_gray: np.ndarray | None = None,
    cipher: BaseCipher | None = None,
    key_description: str = "",
    cache_chaotic_mask: bool = False,
) -> DecryptWorkflowResult:
    """extract → decrypt → decode_payload → reshape, reporting failures instead of raising.

    A wrong key on AES/3DES usually breaks PKCS#7 unpadding; the result then carries
    ``raw_corrupted_preview`` (CBC output without unpad) so the UI can show the noise — but
    only when that output covers ``H·W`` bytes (a compressed payload is shorter: ``None``).

    Compression needs no option here: ``decode_payload`` detects it from the plaintext length
    (01 §3.2). An invalid compressed stream gives ``stage="decompress"``. ``extra`` carries
    ``was_compressed`` and ``codec`` once the payload has been decrypted.
    """
    import time

    name = canonical_cipher_name(cipher.name if cipher is not None else cipher_name)
    header = inspect_stego_header(stego_rgb)
    base = dict(cipher_name=name, key_mode=key_mode, header=header, key_description=key_description)
    if not header.is_valid:
        return DecryptWorkflowResult(success=False, stage="header",
                                     message=header.error_message or "Header không hợp lệ.", **base)
    try:
        ciphertext, shape, num_lsb = extract(stego_rgb)
    except ValueError as exc:
        return DecryptWorkflowResult(success=False, stage="extract", message=str(exc), **base)
    if cipher is None:
        cipher = build_ui_cipher(name, cfg, key_mode=key_mode, passphrase=passphrase,
                                 cache_chaotic_mask=cache_chaotic_mask)
    base.update(secret_shape=shape, num_lsb=num_lsb, ciphertext_len=len(ciphertext))
    h, w = shape

    t0 = time.perf_counter()
    try:
        plaintext = cipher.decrypt(ciphertext)
        error: str | None = None
    except ValueError as exc:
        plaintext, error = None, str(exc)
    dec_time = time.perf_counter() - t0

    raw_secret: bytes | None = None
    decompress_error: str | None = None
    extra: dict[str, Any] = {}
    if plaintext is not None:
        t1 = time.perf_counter()
        try:
            raw_secret, was_compressed = decode_payload(plaintext, shape)
            extra["was_compressed"] = was_compressed
            extra["codec"] = codec_of(plaintext) if was_compressed else None
        except PayloadLengthError:
            pass  # longer than H·W: reported below as a decrypt failure (old behaviour)
        except CompressionError as exc:
            decompress_error = str(exc)
            extra["was_compressed"] = True
            extra["codec"] = codec_of(plaintext)
        extra["decompress_time_s"] = time.perf_counter() - t1

    out: DecryptWorkflowResult
    if raw_secret is not None:
        recovered = np.frombuffer(raw_secret, dtype=np.uint8).reshape(h, w).copy()
        msg = "Trích xuất & giải mã hoàn tất."
        if extra.get("was_compressed"):
            msg = f"Trích xuất, giải mã & giải nén ({extra['codec']}) hoàn tất."
        out = DecryptWorkflowResult(success=True, stage="ok", recovered=recovered,
                                    dec_time_s=dec_time, message=msg, **base)
    elif decompress_error is not None:
        got = len(plaintext) if plaintext is not None else 0
        out = DecryptWorkflowResult(
            success=False, stage="decompress", dec_time_s=dec_time, raw_corrupted_preview=None,
            message=(f"Giải nén thất bại ({decompress_error}): {DECOMPRESS_HINT}. Bản rõ dài "
                     f"{got:,} byte < {h * w:,} byte = {h}×{w} nên được hiểu là luồng nén."),
            **base)
    else:
        raw = _raw_block_decrypt(cipher, ciphertext)
        preview = None
        source = raw if raw is not None else plaintext
        if source is not None and len(source) >= h * w:
            preview = ciphertext_to_image_view(source, shape)
        if error is not None:
            msg = (f"Lỗi xác thực PKCS#7 padding ({error}) — gần như chắc chắn do SAI KHÓA "
                   "hoặc payload bị sửa: khối CBC cuối giải mã ra rác nên không gỡ được padding.")
        else:
            got = 0 if plaintext is None else len(plaintext)
            msg = (f"Độ dài bản rõ {got:,} byte không khớp kích thước secret {h}×{w} = {h * w:,} "
                   "byte — sai khóa hoặc payload bị sửa.")
        out = DecryptWorkflowResult(success=False, stage="decrypt", message=msg,
                                    raw_corrupted_preview=preview, dec_time_s=dec_time, **base)
    out.extra.update(extra)

    image = out.display_image
    if reference_secret_gray is not None and image is not None:
        ref = np.asarray(reference_secret_gray, dtype=np.uint8)
        if ref.shape == image.shape:
            stats = compare_images(ref, image)
            out.recovery_mse = stats["mse"]
            out.recovery_psnr = stats["psnr"]
            out.bit_error_rate = stats["bit_error_rate"]
            out.is_exact = stats["is_exact"] and out.success
            if out.success and not out.is_exact:
                out.message = ("Giải mã chạy xong nhưng ảnh khác ảnh gốc "
                               f"(MSE = {out.recovery_mse:,.2f}) — sai khóa hoặc payload bị sửa.")
        else:
            out.extra["reference_shape_mismatch"] = (ref.shape, image.shape)
    return out


# --------------------------------------------------------------------- tamper lab
TAMPER_MODES: dict[str, str] = {
    "jpeg_q95": "Nén JPEG chất lượng 95",
    "flip_header_bit": "Đảo 1 bit LSB trong vùng CRC của Header",
    "flip_payload_bits": "Đảo 1% bit LSB của payload",
    "gaussian_noise": "Cộng nhiễu Gaussian σ = 2.0",
}


def simulate_tamper(stego_rgb: np.ndarray, mode: str) -> tuple[np.ndarray, str]:
    """Return a tampered COPY of the stego image (RAM only) and a Vietnamese explanation."""
    src = np.ascontiguousarray(np.asarray(stego_rgb, dtype=np.uint8))
    if src.ndim != 3 or src.shape[2] != 3:
        raise ValueError(f"Ảnh stego phải là (H, W, 3) uint8, nhận {src.shape}")

    if mode == "jpeg_q95":
        ok, buf = cv2.imencode(".jpg", cv2.cvtColor(src, cv2.COLOR_RGB2BGR),
                               [cv2.IMWRITE_JPEG_QUALITY, 95])
        if not ok:
            raise RuntimeError("Nén JPEG thất bại")
        out = cv2.cvtColor(cv2.imdecode(buf, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
        changed = int(np.count_nonzero(out != src))
        return np.ascontiguousarray(out), (
            f"Đã nén JPEG Q=95 ({len(buf):,} byte): {changed:,} giá trị kênh bị thay đổi → "
            "các bit LSB (Header HCST + CRC-16 + payload) bị phá hủy do nén có tổn hao.")

    out = src.copy()
    flat = out.reshape(-1)
    if mode == "flip_header_bit":
        flat[HEADER_TAMPER_BIT] ^= 1
        byte_i, bit_i = divmod(HEADER_TAMPER_BIT, 8)
        return out, (f"Đã đảo 1 bit LSB tại flat[{HEADER_TAMPER_BIT}] (byte {byte_i}, bit {bit_i} "
                     "của Header — trường ciphertext_len). Magic “HCST” còn nguyên nhưng CRC-16 "
                     "phải phát hiện metadata bị giả mạo.")
    if mode == "flip_payload_bits":
        info = inspect_stego_header(src)
        end = flat.size
        if info.is_valid and info.ciphertext_len is not None and info.num_lsb:
            end = min(flat.size, HEADER_BITS + math.ceil(8 * info.ciphertext_len / info.num_lsb))
        region = end - HEADER_BITS
        if region <= 0:
            raise ValueError("Ảnh không có vùng payload để đảo bit.")
        n = max(1, int(round(region * PAYLOAD_FLIP_FRACTION)))
        rng = np.random.default_rng(TAMPER_SEED)
        idx = HEADER_BITS + rng.choice(region, size=n, replace=False)
        flat[idx] ^= 1
        return out, (f"Đã đảo {n:,} bit LSB ({PAYLOAD_FLIP_FRACTION:.0%} vùng payload "
                     f"flat[{HEADER_BITS}:{end}]); Header 16-byte giữ nguyên nên vẫn qua kiểm tra "
                     "CRC, nhưng bản mã đã sai → CBC lan lỗi / ảnh khôi phục bị nhiễu.")
    if mode == "gaussian_noise":
        rng = np.random.default_rng(TAMPER_SEED)
        noisy = src.astype(np.float64) + rng.normal(0.0, GAUSSIAN_SIGMA, size=src.shape)
        out = np.clip(np.rint(noisy), 0, 255).astype(np.uint8)
        changed = int(np.count_nonzero(out != src))
        return out, (f"Đã cộng nhiễu Gaussian σ = {GAUSSIAN_SIGMA} (seed {TAMPER_SEED}): "
                     f"{changed:,} giá trị kênh thay đổi → kênh giấu tin LSB vốn mong manh "
                     "(fragile) bị phá vỡ.")
    raise ValueError(f"Chế độ tấn công không hỗ trợ: {mode!r} (chọn {', '.join(TAMPER_MODES)})")


simulate_attack = simulate_tamper


# ---------------------------------------------------------------- compare 3 ciphers
COMPARE_COLUMNS: tuple[str, ...] = (
    "Thuật toán", "num_lsb", "Cover Used", "MSE", "PSNR (dB)", "SSIM", "EncTime (µs)",
    "Tăng tốc so với 3DES (×)", "NPCR_enc (%)", "UACI_enc (%)", "Corr_enc", "Entropy_stego",
    "Entropy_enc", "Nén", "Kiểu nhúng", "ct_len (B)", "Change rate (%)", "χ² p",
    "Khôi phục (MSE=0)",
)
#: Text columns of COMPARE_COLUMNS (the others are numbers formatted by the tab).
COMPARE_TEXT_COLUMNS = frozenset({"Thuật toán", "num_lsb", "Cover Used", "Nén", "Kiểu nhúng",
                                  "Khôi phục (MSE=0)"})


def compression_label(res: EncryptWorkflowResult) -> str:
    """``—`` (off), ``png ×1.50`` (compressed) or ``png → thô`` (raw fallback)."""
    if res.codec is None:
        return "—"
    return f"{res.codec} ×{res.compress_ratio:.2f}" if res.compressed else f"{res.codec} → thô"


@dataclass
class CompareWorkflowResult:
    results: dict[str, EncryptWorkflowResult]
    table: pd.DataFrame
    cover_rgb: np.ndarray
    secret_gray: np.ndarray
    key_mode: str

    @property
    def compression(self) -> str | None:
        first = next(iter(self.results.values()), None)
        return None if first is None else first.codec

    @property
    def stego_mode(self) -> str:
        first = next(iter(self.results.values()), None)
        return STEGO_MODE_REPLACEMENT if first is None else first.stego_mode

    def panels(self) -> dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]]:
        """cipher -> ``(encrypted_view (2D display), ciphertext_1d (histogram), stego_rgb)``."""
        return {n: (r.encrypted_view, r.ciphertext_1d, r.stego_rgb) for n, r in self.results.items()}

    def enc_times(self) -> dict[str, float]:
        return {n: r.enc_time_s for n, r in self.results.items()}

    def recovered(self) -> dict[str, np.ndarray]:
        return {n: r.recovered for n, r in self.results.items()}

    def metrics_frame(self) -> pd.DataFrame:
        rows = []
        for n, r in self.results.items():
            row: dict[str, Any] = {"cipher": n, "secret_h": r.secret_gray.shape[0],
                                   "secret_w": r.secret_gray.shape[1],
                                   "cover_used_h": r.cover_used_rgb.shape[0],
                                   "cover_used_w": r.cover_used_rgb.shape[1],
                                   "num_lsb": r.num_lsb, "was_scaled_up": r.was_scaled_up,
                                   "exact_recovery": r.is_exact, "key_mode": r.key_mode,
                                   "codec": r.codec or CODEC_NONE, "compressed": r.compressed,
                                   "stego_mode": r.stego_mode, "raw_len": r.raw_len,
                                   "ct_len": r.ciphertext_len, "compress_ratio": r.compress_ratio,
                                   "bpp": r.bpp, "change_rate": r.change_rate}
            row.update(r.metrics)
            row["chi2_p"] = r.chi2_p
            rows.append(row)
        return pd.DataFrame(rows)


def build_compare_table(results: Mapping[str, EncryptWorkflowResult]) -> pd.DataFrame:
    ref = results["3des"].enc_time_s if "3des" in results else None
    rows = []
    for name, r in results.items():
        m = r.metrics
        h, w = r.cover_used_rgb.shape[:2]
        rows.append({
            "Thuật toán": CIPHER_LABELS[name],
            "num_lsb": r.num_lsb,
            "Cover Used": f"{h}×{w}" + (" (scaled)" if r.was_scaled_up else ""),
            "MSE": m["mse"],
            "PSNR (dB)": m["psnr"],
            "SSIM": m["ssim"],
            "EncTime (µs)": r.enc_time_s * 1e6,
            "Tăng tốc so với 3DES (×)": (ref / r.enc_time_s) if ref and r.enc_time_s > 0 else float("nan"),
            "NPCR_enc (%)": m["npcr_enc"],
            "UACI_enc (%)": m["uaci_enc"],
            "Corr_enc": m["corr_enc"],
            "Entropy_stego": m["entropy_stego"],
            "Entropy_enc": m["entropy_enc"],
            "Nén": compression_label(r),
            "Kiểu nhúng": "matching" if r.stego_mode == STEGO_MODE_MATCHING else "replacement",
            "ct_len (B)": r.ciphertext_len,
            "Change rate (%)": 100.0 * r.change_rate,
            "χ² p": r.chi2_p,
            "Khôi phục (MSE=0)": "✅" if r.is_exact else "❌",
        })
    return pd.DataFrame(rows, columns=list(COMPARE_COLUMNS))


def run_compare_workflow(
    cover_rgb: np.ndarray,
    secret_gray: np.ndarray,
    cfg: dict[str, Any],
    *,
    ciphers: Iterable[str] = CIPHER_ORDER,
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    cache_chaotic_mask: bool = True,
    normalize: bool = True,
    secret_size: tuple[int, int] | None = None,
    progress: Callable[[str], None] | None = None,
    compression: str | None = None,
    stego_mode: str = STEGO_MODE_REPLACEMENT,
    improvements_cfg: Mapping[str, Any] | None = None,
) -> CompareWorkflowResult:
    """Run the three ciphers one after another on the same cover/secret pair.

    ``compression`` / ``stego_mode`` apply the same Phase 7 configuration to every cipher
    (defaults = the paper's baseline, through ``run_pipeline``).
    """
    codec = normalize_codec(compression)
    mode = check_stego_mode(stego_mode)
    icfg = improvements_cfg
    if icfg is None and (codec is not None or mode != STEGO_MODE_REPLACEMENT):
        icfg = load_improvements_config()
    cover = normalize_cover(cover_rgb, cfg) if normalize else np.ascontiguousarray(cover_rgb)
    secret = resize_secret(secret_gray, secret_size)
    results: dict[str, EncryptWorkflowResult] = {}
    for name in ciphers:
        canonical = canonical_cipher_name(name)
        if progress is not None:
            progress(canonical)
        results[canonical] = run_encrypt_workflow(
            cover, secret, cfg, cipher_name=canonical, key_mode=key_mode, passphrase=passphrase,
            cache_chaotic_mask=cache_chaotic_mask and canonical == "chaotic",
            normalize=False, secret_size=None, compression=codec, stego_mode=mode,
            improvements_cfg=icfg)
    return CompareWorkflowResult(results=results, table=build_compare_table(results),
                                 cover_rgb=cover, secret_gray=secret, key_mode=key_mode)


def export_compare_bundle(result: CompareWorkflowResult, out_dir: str | Path) -> list[Path]:
    """Write Figure 4, Figure 5, the comparison CSV and per-cipher PNGs to ``out_dir``."""
    from matplotlib.backends.backend_agg import FigureCanvasAgg

    from src.ui import plots

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    fig4 = plots.new_figure((9.5, 7.5))
    FigureCanvasAgg(fig4)
    plots.draw_figure4(fig4, result.cover_rgb, result.secret_gray)
    fig4.savefig(out / "fig4_cover_secret_histograms.png", dpi=150)
    written.append(out / "fig4_cover_secret_histograms.png")
    fig5 = plots.new_figure((12, 9.5))
    FigureCanvasAgg(fig5)
    plots.draw_figure5(fig5, result.panels())
    fig5.savefig(out / "fig5_comparison_grid.png", dpi=150)
    written.append(out / "fig5_comparison_grid.png")
    result.metrics_frame().to_csv(out / "compare_metrics.csv", index=False)
    written.append(out / "compare_metrics.csv")
    written.append(save_stego_png(out / "cover.png", result.cover_rgb))
    written.append(save_gray_png(out / "secret.png", result.secret_gray))
    for name, r in result.results.items():
        written.append(save_stego_png(out / f"{name}_stego.png", r.stego_rgb))
        written.append(save_gray_png(out / f"{name}_encrypted.png", r.encrypted_view))
        written.append(save_gray_png(out / f"{name}_recovered.png", r.recovered))
    return written


# -------------------------------------------------------------------- benchmark
SUMMARY_CSV = "benchmark_summary_table2.csv"
DETAILS_CSV = "benchmark_results.csv"
#: Phase 7 benchmark outputs (scripts.run_improvements_benchmark), in results/improvements/.
IMPROVEMENTS_DIR = "improvements"
IMPROVEMENTS_SUMMARY_CSV = "improvements_summary_table2.csv"
IMPROVEMENTS_DETAILS_CSV = "improvements_results.csv"
VARIANT_COLUMNS = ("codec", "stego_mode")


def _clean_variant_columns(df: pd.DataFrame) -> pd.DataFrame:
    df["cipher"] = df["cipher"].astype(str).str.lower()
    if "codec" in df.columns:
        df["codec"] = df["codec"].fillna(CODEC_NONE).astype(str).str.lower()
    if "stego_mode" in df.columns:
        df["stego_mode"] = df["stego_mode"].fillna(STEGO_MODE_REPLACEMENT).astype(str).str.lower()
    return df


@dataclass
class BenchmarkBundle:
    """Table 2 summary (+ optional per-image CSV), baseline or Phase 7 improvements.

    An improvement CSV has several rows per cipher, one per ``(codec, stego_mode)``. Every
    statistic is then computed on ONE variant only: :attr:`variant`, chosen with
    :meth:`select_variant` (default ``("none", "replacement")`` when present). Rows of the
    same cipher therefore never overwrite each other in :meth:`ours` nor add up in
    :meth:`overview` (R-UI-7).
    """

    summary: pd.DataFrame
    details: pd.DataFrame | None
    summary_path: Path
    details_path: Path | None
    paper_reference: dict[str, dict[str, float]] = field(
        default_factory=lambda: {k: dict(v) for k, v in PAPER_TABLE2_REFERENCE.items()})
    variant: tuple[str, str] | None = None

    def __post_init__(self) -> None:
        if self.is_improvement and self.variant is None:
            variants = self.variants
            default = (CODEC_NONE, STEGO_MODE_REPLACEMENT)
            self.variant = default if default in variants else (variants[0] if variants else None)

    # ------------------------------------------------------------------ variants
    @property
    def is_improvement(self) -> bool:
        return set(VARIANT_COLUMNS) <= set(self.summary.columns)

    @property
    def variants(self) -> list[tuple[str, str]]:
        if not self.is_improvement:
            return []
        pairs = self.summary[list(VARIANT_COLUMNS)].itertuples(index=False, name=None)
        return list(dict.fromkeys((str(c), str(m)) for c, m in pairs))

    @property
    def codecs(self) -> list[str]:
        return list(dict.fromkeys(c for c, _ in self.variants))

    @property
    def stego_modes(self) -> list[str]:
        return list(dict.fromkeys(m for _, m in self.variants))

    def select_variant(self, codec: str, stego_mode: str) -> BenchmarkBundle:
        """Select the active ``(codec, stego_mode)``; a pair absent from the CSV raises."""
        if not self.is_improvement:
            return self
        pair = (str(codec).lower(), str(stego_mode).lower())
        if pair not in self.variants:
            raise ValueError(f"CSV không có cấu hình codec={pair[0]}, stego_mode={pair[1]}")
        self.variant = pair
        return self

    def _only_variant(self, df: pd.DataFrame | None) -> pd.DataFrame | None:
        if df is None or self.variant is None or not set(VARIANT_COLUMNS) <= set(df.columns):
            return df
        codec, mode = self.variant
        return df[(df["codec"] == codec) & (df["stego_mode"] == mode)]

    @property
    def summary_view(self) -> pd.DataFrame:
        """Summary rows of the active variant (all rows for a baseline CSV)."""
        return self._only_variant(self.summary)

    @property
    def details_view(self) -> pd.DataFrame | None:
        return self._only_variant(self.details)

    # --------------------------------------------------------------- statistics
    @property
    def ciphers(self) -> list[str]:
        return list(dict.fromkeys(str(c) for c in self.summary_view["cipher"]))

    def ours(self, details: pd.DataFrame | None = None) -> dict[str, dict[str, float]]:
        """Per-cipher averages: from (filtered) details when given, else from the summary."""
        details = self._only_variant(details)
        if details is not None and not details.empty:
            out = {}
            for name, sub in details.groupby("cipher", sort=False):
                out[str(name)] = {k: float(sub[k].mean()) for k, _ in TABLE2_METRICS if k in sub}
            return out
        out = {}
        for _, row in self.summary_view.iterrows():
            out[str(row["cipher"])] = {k: float(row[f"avg_{k}"]) for k, _ in TABLE2_METRICS
                                       if f"avg_{k}" in row}
        return out

    def comparison_table(self, details: pd.DataFrame | None = None) -> pd.DataFrame:
        ours = self.ours(details)
        rows = []
        for name in [c for c in CIPHER_ORDER if c in ours]:
            for key, label in TABLE2_METRICS:
                mine = ours[name].get(key, float("nan"))
                paper = self.paper_reference.get(name, {}).get(key, float("nan"))
                rows.append({"cipher": name, "metric": key, "label": label, "ours": mine,
                             "paper": paper, "delta": mine - paper})
        return pd.DataFrame(rows)

    def filter_details(self, split: str | None = None, class_name: str | None = None) -> pd.DataFrame:
        df = self.details_view
        if df is None:
            return pd.DataFrame()
        if split and split != "all":
            df = df[df["split"] == split]
        if class_name and class_name != "all":
            df = df[df["class_name"] == class_name]
        return df

    def overview(self) -> dict[str, Any]:
        summary = self.summary_view
        has_n = "n_images" in summary and len(summary) > 0
        n_images = int(summary["n_images"].max()) if has_n else 0
        runs = int(summary["n_images"].sum()) if has_n else 0
        exact = float(summary["exact_recovery_rate"].min()) \
            if "exact_recovery_rate" in summary and len(summary) else float("nan")
        config = "—"
        details = self.details_view
        if details is not None and not details.empty:
            n_images = int(details["image_index"].nunique())
            runs = int(len(details))
            exact = float(details["exact_recovery"].mean())
            h = int(details["secret_h"].mode().iloc[0])
            w = int(details["secret_w"].mode().iloc[0])
            k = int(details["num_lsb"].mode().iloc[0])
            config = f"{h}×{w} ({k}-LSB)"
        if self.variant is not None:
            codec, mode = self.variant
            config = f"{config} · {codec} · {mode}" if config != "—" else f"{codec} · {mode}"
        return {"n_images": n_images, "n_runs": runs, "exact_rate": exact, "config": config,
                "variant": self.variant}


def _details_candidates(summary_path: Path) -> list[Path]:
    """``x_summary_table2.csv`` -> ``x_results.csv``, ``x.csv`` (inverse of summary_csv_name)."""
    stem = summary_path.stem
    stem = stem[: -len("_summary_table2")] if stem.endswith("_summary_table2") else stem
    names = [DETAILS_CSV] if summary_path.name == SUMMARY_CSV else []
    names += [f"{stem}_results.csv", f"{stem}.csv"]
    return [summary_path.parent / n for n in dict.fromkeys(names) if n != summary_path.name]


def load_benchmark_bundle(
    results_dir: str | Path | None = None,
    *,
    summary_path: str | Path | None = None,
    details_path: str | Path | None = None,
    improvements: bool = False,
) -> BenchmarkBundle:
    """Load the Table 2 summary (required) and the per-image CSV (optional).

    Baseline CSVs (``benchmark_summary_table2.csv``) and Phase 7 CSVs (columns ``codec`` and
    ``stego_mode``, e.g. ``improvements/improvements_summary_table2.csv``) are both accepted;
    ``improvements=True`` loads the latter from ``<results_dir>/improvements/``.
    """
    from src.ui.resources import get_resource_root

    base = Path(results_dir) if results_dir is not None else get_resource_root() / "results"
    if summary_path is not None:
        s_path = Path(summary_path)
    elif improvements:
        s_path = base / IMPROVEMENTS_DIR / IMPROVEMENTS_SUMMARY_CSV
    else:
        s_path = base / SUMMARY_CSV
    if not s_path.is_file():
        raise FileNotFoundError(f"không tìm thấy file tổng hợp: {s_path}")
    summary = pd.read_csv(s_path)
    if "cipher" not in summary.columns:
        raise ValueError(f"{s_path.name} thiếu cột 'cipher' — không phải file tổng hợp Bảng 2")
    summary = _clean_variant_columns(summary)
    improvement = set(VARIANT_COLUMNS) <= set(summary.columns)

    candidates = [Path(details_path)] if details_path is not None else _details_candidates(s_path)
    d_path = next((p for p in candidates if p.is_file()), None)
    details = None
    if d_path is not None:
        details = pd.read_csv(d_path)
        matches = "cipher" in details.columns and (
            not improvement or set(VARIANT_COLUMNS) <= set(details.columns))
        if matches:
            details = _clean_variant_columns(details)
        else:  # e.g. a baseline per-image CSV next to an improvement summary
            details, d_path = None, None
    return BenchmarkBundle(summary=summary, details=details, summary_path=s_path,
                           details_path=d_path)


# ------------------------------------------------------------------------ formatting
def fmt_num(value: Any, digits: int = 4) -> str:
    try:
        v = float(value)
    except (TypeError, ValueError):
        return str(value)
    if math.isnan(v):
        return "—"
    if math.isinf(v):
        return "∞"
    if v != 0 and (abs(v) < 1e-3 or abs(v) >= 1e6):
        return f"{v:.3e}"
    return f"{v:,.{digits}f}"


def fmt_time_us(seconds: float) -> str:
    return f"{seconds * 1e6:,.1f} µs"


def guess_cipher_from_filename(path: str | Path) -> str | None:
    stem = Path(path).stem.lower()
    for name in ("3des", "des3", "aes", "chaotic"):
        if stem.startswith(name + "_") or stem == name:
            return _ALIASES[name]
    return None
