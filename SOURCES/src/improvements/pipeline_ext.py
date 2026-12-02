"""Extended pipeline for Phase 7 improvements (C1 compression; C2 hook for I2).

Spec: ``Plans/05_IMPROVEMENTS/01_SPEC_COMPRESSION.md`` §4.2, §5, §6.

    secret -> raw -> encode_payload (timed: compress_time_s) -> inner.encrypt (timed:
    enc_time_s) -> lsb.embed [-> stego_mode post-processing] -> stego (.png)
    stego -> lsb.extract -> inner.decrypt -> decode_payload -> reshape (H, W)

The core ``src.pipeline.run_pipeline`` cannot be used once compression is on (its
``reveal`` requires ``len(plaintext) == H·W`` and ``ciphertext_to_image_view`` rejects
``len(ct) < H·W``), so this module re-wires the same building blocks without modifying
them. With ``codec=None`` and ``stego_mode="replacement"`` the ciphertext, stego image and
every deterministic metric are identical to ``run_pipeline`` (R-REG-1).

The cipher passed in is always the *original* Phase 2 cipher (``3des`` / ``aes`` /
``chaotic``), never a :class:`~src.improvements.compression.CompressingCipher`, so that
compression and encryption are timed separately and ``ChaoticCipher.cache_mask`` works.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

from src.crypto import BaseCipher, ciphertext_to_image_view
from src.improvements.compression import (
    CompressingCipher,
    codec_of,
    decode_payload,
    encode_payload,
    normalize_codec,
)
from src.improvements.lsb_matching import (
    STEGO_MODES,
    apply_matching,
    change_rate,
    check_stego_mode,
    resolve_rng,
)
from src.improvements.steganalysis import DEFAULT_THRESHOLD, pov_chi_square_pvalue
from src.metrics import (
    compute_all_metrics,
    compute_visual_metrics,
    cross_correlation,
    measure_enc_time,
    npcr,
    shannon_entropy,
    uaci,
)
from src.pipeline import PipelineResult, _secret_bytes, read_rgb, save_stego_png
from src.stego.lsb import EmbedResult, embed, extract

#: Modes implemented: LSB replacement (paper) and LSB matching ±1 / OPAP (C2, phase I2).
SUPPORTED_STEGO_MODES: tuple[str, ...] = STEGO_MODES


# ------------------------------------------------------------------------------ helpers
def _check_stego_mode(stego_mode: str) -> str:
    mode = check_stego_mode(stego_mode)
    if mode not in SUPPORTED_STEGO_MODES:  # pragma: no cover - every mode is supported
        raise NotImplementedError(f"stego_mode={mode!r} is not available")
    return mode


def _check_inner(cipher: BaseCipher) -> BaseCipher:
    if isinstance(cipher, CompressingCipher):
        raise TypeError(
            "pass the original cipher (3des/aes/chaotic) and the codec separately, "
            "not a CompressingCipher (01_SPEC §4.1)"
        )
    return cipher


def _apply_stego_mode(
    result: EmbedResult,
    stego_mode: str,
    rng: np.random.Generator | int | None,
) -> EmbedResult:
    """Post-processing hook after ``lsb.embed`` (D3). Replacement returns ``result`` as is;
    matching applies ±1 / OPAP with ``rng`` (Generator, int seed, or ``None`` =
    ``stego_ext.matching_seed`` from ``configs/improvements.yaml``)."""
    if stego_mode == "replacement":
        return result
    return apply_matching(result, resolve_rng(rng))


def encrypted_display_view(ciphertext: bytes, secret_shape: tuple[int, int]) -> np.ndarray:
    """2D ``uint8`` view of the ciphertext for display (``imshow`` / ``*_encrypted.png``).

    * ``ct_len >= H·W``: exactly ``ciphertext_to_image_view`` (baseline, BM-05);
    * ``ct_len <  H·W``: shape ``(ceil(ct_len / W), W)``; the first ``ct_len`` bytes are
      the ciphertext and at most ``W - 1`` trailing zeros pad the last row. **Display only**:
      entropy and histograms must use :func:`ciphertext_bytes_1d`.
    """
    h, w = (int(v) for v in secret_shape)
    if len(ciphertext) >= h * w:
        return ciphertext_to_image_view(ciphertext, (h, w))
    ct_len = len(ciphertext)
    rows = max(1, math.ceil(ct_len / w))
    view = np.zeros(rows * w, dtype=np.uint8)
    view[:ct_len] = np.frombuffer(ciphertext, dtype=np.uint8)
    return view.reshape(rows, w)


def ciphertext_bytes_1d(ciphertext: bytes) -> np.ndarray:
    """All ``ct_len`` ciphertext bytes as a 1D ``uint8`` array (entropy / histogram source)."""
    return np.frombuffer(ciphertext, dtype=np.uint8).copy()


def perturb_center_pixel(secret: np.ndarray) -> np.ndarray:
    """Copy of ``secret`` with pixel ``(H // 2, W // 2)`` changed by ``+1 (mod 256)``."""
    out = np.array(secret, dtype=np.uint8, copy=True)
    h, w = out.shape
    out[h // 2, w // 2] = np.uint8((int(out[h // 2, w // 2]) + 1) % 256)
    return out


def plaintext_sensitivity(
    secret: np.ndarray,
    inner_cipher: BaseCipher,
    codec: str | None = None,
    level: int | None = None,
    *,
    ciphertext: bytes | None = None,
) -> dict[str, float]:
    """``npcr_ps`` / ``uaci_ps`` (01 §6): one-pixel change at ``(H // 2, W // 2)``,
    re-compress + re-encrypt, compare both ciphertexts on their first ``min(len)`` bytes.

    The result depends only on ``(secret, cipher key, codec, level)``; batch runs with a
    fixed secret and key may compute it once and pass it to :func:`run_pipeline_ext`.
    """
    _check_inner(inner_cipher)
    shape = tuple(secret.shape)
    if ciphertext is None:
        plaintext, _ = encode_payload(_secret_bytes(secret), shape, codec, level)
        ciphertext = inner_cipher.encrypt(plaintext)
    plaintext2, _ = encode_payload(_secret_bytes(perturb_center_pixel(secret)), shape, codec, level)
    ciphertext2 = inner_cipher.encrypt(plaintext2)
    m = min(len(ciphertext), len(ciphertext2))
    if m == 0:
        return {"npcr_ps": 0.0, "uaci_ps": 0.0}
    a = np.frombuffer(ciphertext, dtype=np.uint8, count=m).reshape(1, m)
    b = np.frombuffer(ciphertext2, dtype=np.uint8, count=m).reshape(1, m)
    return {"npcr_ps": npcr(a, b), "uaci_ps": uaci(a, b)}


def payload_bpp(ct_len: int, cover_used_shape: tuple[int, ...]) -> float:
    """Payload bits per channel value: ``8·ct_len / (3·H_c·W_c)``."""
    h_c, w_c = int(cover_used_shape[0]), int(cover_used_shape[1])
    return float(8 * int(ct_len) / (3 * h_c * w_c))


# ------------------------------------------------------------------------------ hide / reveal
@dataclass(frozen=True)
class HideExtResult:
    ciphertext: bytes
    embed: EmbedResult
    codec: str | None  # codec requested (None = compression off)
    compressed: bool  # True when the blob (not the raw secret) was encrypted
    raw_len: int  # H·W
    blob_len: int  # length of the plaintext given to the cipher
    compress_time_s: float


@dataclass(frozen=True)
class RevealExtResult:
    recovered: np.ndarray  # (H, W) uint8
    was_compressed: bool  # detected from the plaintext length (01 §3.2)
    codec: str | None  # codec read from blob[0] when compressed
    secret_shape: tuple[int, int]
    num_lsb: int
    ct_len: int
    plaintext_len: int


def hide_ext(
    secret: np.ndarray,
    cover_rgb: np.ndarray,
    inner_cipher: BaseCipher,
    *,
    codec: str | None = None,
    level: int | None = None,
    stego_mode: str = "replacement",
    rng: np.random.Generator | int | None = None,
    max_lsb: int = 3,
    interpolation: str = "cubic",
) -> HideExtResult:
    """Compress (optional) -> encrypt -> embed (-> stego_mode post-processing)."""
    _check_inner(inner_cipher)
    mode = _check_stego_mode(stego_mode)
    name = normalize_codec(codec)
    raw = _secret_bytes(secret)
    t0 = time.perf_counter()
    plaintext, compressed = encode_payload(raw, secret.shape, name, level)
    compress_time_s = time.perf_counter() - t0
    ciphertext = inner_cipher.encrypt(plaintext)
    result = embed(cover_rgb, ciphertext, secret.shape, max_lsb=max_lsb, interpolation=interpolation)
    result = _apply_stego_mode(result, mode, rng)
    return HideExtResult(
        ciphertext=ciphertext,
        embed=result,
        codec=name,
        compressed=compressed,
        raw_len=len(raw),
        blob_len=len(plaintext),
        compress_time_s=float(compress_time_s),
    )


def reveal_ext(stego_rgb: np.ndarray, inner_cipher: BaseCipher) -> RevealExtResult:
    """Blind extraction + decryption + automatic decompression (no option needed, R1.4)."""
    _check_inner(inner_cipher)
    ciphertext, (h, w), num_lsb = extract(stego_rgb)
    plaintext = inner_cipher.decrypt(ciphertext)
    raw, was_compressed = decode_payload(plaintext, (h, w))
    recovered = np.frombuffer(raw, dtype=np.uint8).reshape(h, w).copy()
    return RevealExtResult(
        recovered=recovered,
        was_compressed=was_compressed,
        codec=codec_of(plaintext) if was_compressed else None,
        secret_shape=(int(h), int(w)),
        num_lsb=int(num_lsb),
        ct_len=len(ciphertext),
        plaintext_len=len(plaintext),
    )


# ------------------------------------------------------------------------------ full run
@dataclass
class PipelineExtResult(PipelineResult):
    """All fields of :class:`src.pipeline.PipelineResult` plus the C1/C2 fields (01 §4.2)."""

    codec: str | None = None
    compressed: bool = False
    raw_len: int = 0
    blob_len: int = 0
    ct_len: int = 0
    compress_ratio: float = 1.0  # raw_len / blob_len
    bpp: float = 0.0  # 8·ct_len / (3·H_c·W_c)
    change_rate: float = 0.0
    stego_mode: str = "replacement"
    compress_time_s: float = 0.0
    total_time_s: float = 0.0  # compress_time_s + enc_time_s
    was_compressed_detected: bool = False  # what reveal_ext detected on the receiving side
    chi2_p: float | None = None  # PoV chi-square p-value of the stego image
    chi2_flagged: bool | None = None  # chi2_p > 0.95 (flagged as stego)
    chi2_p_cover: float | None = None  # same test on cover_used (natural background)

    @property
    def ciphertext_1d(self) -> np.ndarray:
        """Exactly ``ct_len`` ciphertext bytes (use for histograms, never the padded view)."""
        return ciphertext_bytes_1d(self.ciphertext)


def compute_ext_metrics(
    secret: np.ndarray,
    ciphertext: bytes,
    encrypted_view: np.ndarray,
    cover_used_rgb: np.ndarray,
    stego_rgb: np.ndarray,
    *,
    enc_time_s: float,
) -> dict[str, float]:
    """Baseline metrics, redefined for ``ct_len < H·W`` as in 01 §6.

    * ``ct_len >= H·W``: identical to ``compute_all_metrics`` (baseline) and
      ``enc_overlap_n = H·W``;
    * ``ct_len <  H·W``: ``npcr/uaci/corr_enc`` on the common prefix of
      ``n = min(ct_len, H·W)`` bytes as ``(1, n)`` arrays; ``entropy_enc`` on all ``ct_len``
      ciphertext bytes as ``(1, ct_len)``.
    """
    n_secret = int(secret.size)
    ct_len = len(ciphertext)
    if ct_len >= n_secret:
        out = compute_all_metrics(
            secret, encrypted_view, cover_used_rgb, stego_rgb, enc_time_s=enc_time_s
        )
        out["enc_overlap_n"] = n_secret
        return out

    n = min(ct_len, n_secret)
    sec = np.ascontiguousarray(secret).reshape(-1)[:n].reshape(1, n)
    ct = np.frombuffer(ciphertext, dtype=np.uint8, count=n).reshape(1, n)
    out = compute_visual_metrics(cover_used_rgb, stego_rgb)
    out["enc_time_s"] = float(enc_time_s)
    out.update(
        {
            "npcr_enc": npcr(sec, ct),
            "uaci_enc": uaci(sec, ct),
            "corr_enc": cross_correlation(sec, ct),
            "entropy_enc": shannon_entropy(ciphertext_bytes_1d(ciphertext).reshape(1, ct_len)),
            "npcr_stego": npcr(cover_used_rgb, stego_rgb),
            "uaci_stego": uaci(cover_used_rgb, stego_rgb),
            "corr_stego": cross_correlation(cover_used_rgb, stego_rgb),
            "entropy_stego": shannon_entropy(stego_rgb),
            "enc_overlap_n": n,
        }
    )
    return out


def run_pipeline_ext(
    secret: np.ndarray,
    cover_rgb: np.ndarray,
    inner_cipher: BaseCipher,
    *,
    codec: str | None = None,
    level: int | None = None,
    stego_mode: str = "replacement",
    rng: np.random.Generator | int | None = None,
    max_lsb: int = 3,
    interpolation: str = "cubic",
    stego_path: str | Path | None = None,
    compute_metrics: bool = True,
    warmup: bool = True,
    sensitivity: dict[str, float] | None = None,
) -> PipelineExtResult:
    """compress (timed) -> encrypt (timed) -> embed -> (save .png -> reload) -> reveal_ext
    -> metrics.

    ``sensitivity`` may carry precomputed ``{"npcr_ps", "uaci_ps"}`` (see
    :func:`plaintext_sensitivity`); otherwise they are computed when ``compute_metrics``.
    """
    _check_inner(inner_cipher)
    mode = _check_stego_mode(stego_mode)
    name = normalize_codec(codec)
    raw = _secret_bytes(secret)
    shape = tuple(secret.shape)

    t0 = time.perf_counter()
    plaintext, compressed = encode_payload(raw, shape, name, level)
    compress_time_s = float(time.perf_counter() - t0)
    ciphertext, enc_time_s = measure_enc_time(inner_cipher, plaintext, warmup=warmup)

    result = embed(cover_rgb, ciphertext, shape, max_lsb=max_lsb, interpolation=interpolation)
    result = _apply_stego_mode(result, mode, rng)
    stego = result.stego_rgb
    saved: Path | None = None
    if stego_path is not None:
        saved = save_stego_png(stego_path, stego)
        stego = read_rgb(saved)

    revealed = reveal_ext(stego, inner_cipher)
    encrypted_view = encrypted_display_view(ciphertext, shape)

    metrics: dict[str, Any] = {}
    if compute_metrics:
        metrics = compute_ext_metrics(
            secret,
            ciphertext,
            encrypted_view,
            result.cover_used_rgb,
            stego,
            enc_time_s=enc_time_s,
        )
        ps = sensitivity
        if ps is None:
            ps = plaintext_sensitivity(secret, inner_cipher, name, level, ciphertext=ciphertext)
            # The perturbed plaintext may have another length: re-prime a cached chaotic
            # keystream for this run's length so a following timed encrypt is unaffected.
            if getattr(inner_cipher, "cache_mask", False):
                inner_cipher.combined_mask(len(plaintext))
        metrics["npcr_ps"] = float(ps["npcr_ps"])
        metrics["uaci_ps"] = float(ps["uaci_ps"])
        metrics["chi2_p"] = pov_chi_square_pvalue(stego)
        metrics["chi2_p_cover"] = pov_chi_square_pvalue(result.cover_used_rgb)

    raw_len = len(raw)
    blob_len = len(plaintext)
    return PipelineExtResult(
        cipher_name=inner_cipher.name,
        secret=secret,
        ciphertext=ciphertext,
        encrypted_view=encrypted_view,
        embed=result,
        stego_rgb=stego,
        recovered=revealed.recovered,
        stego_path=saved,
        enc_time_s=float(enc_time_s),
        metrics=metrics,
        codec=name,
        compressed=compressed,
        raw_len=raw_len,
        blob_len=blob_len,
        ct_len=len(ciphertext),
        compress_ratio=float(raw_len / blob_len) if blob_len else 0.0,
        bpp=payload_bpp(len(ciphertext), result.cover_used_rgb.shape),
        change_rate=change_rate(result.cover_used_rgb, stego),
        stego_mode=mode,
        compress_time_s=compress_time_s,
        total_time_s=compress_time_s + float(enc_time_s),
        was_compressed_detected=revealed.was_compressed,
        chi2_p=metrics.get("chi2_p"),
        chi2_flagged=(
            bool(metrics["chi2_p"] > DEFAULT_THRESHOLD) if "chi2_p" in metrics else None
        ),
        chi2_p_cover=metrics.get("chi2_p_cover"),
    )


__all__ = [
    "HideExtResult",
    "PipelineExtResult",
    "RevealExtResult",
    "STEGO_MODES",
    "SUPPORTED_STEGO_MODES",
    "change_rate",
    "ciphertext_bytes_1d",
    "compute_ext_metrics",
    "encrypted_display_view",
    "hide_ext",
    "payload_bpp",
    "perturb_center_pixel",
    "plaintext_sensitivity",
    "reveal_ext",
    "run_pipeline_ext",
]
