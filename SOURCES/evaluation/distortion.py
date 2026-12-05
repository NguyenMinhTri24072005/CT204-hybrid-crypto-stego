"""Cheap distortion / efficiency metrics added in stage PF (00_SPEC_LECTURER_FEEDBACK.md F3, F6).

* :func:`kl_hist`     — KL(P_cover || P_stego) on 256-bin histograms of all channel values;
* :func:`n_changed`   — number of channel values that differ;
* :func:`embed_eff`   — embedding efficiency = embedded bits / changed channel values;
* :func:`psnr_orig`   — PSNR against the *original* cover when the cover was scaled up (R2):
  the stego image is brought back to the original size with ``INTER_AREA`` (approximate);
* :func:`size_changed` — True when the stego image no longer has the original cover size.

All functions are NumPy-vectorised and never modify their inputs.
"""

from __future__ import annotations

import math

import cv2
import numpy as np

from src.metrics.visual import psnr
from src.stego.lsb import HEADER_BITS, INTERPOLATIONS


def histogram_256(img: np.ndarray) -> np.ndarray:
    """Counts of the 256 grey levels over every channel value of ``img`` (uint8)."""
    arr = np.asarray(img)
    if arr.dtype != np.uint8:
        raise ValueError(f"image must be uint8, got {arr.dtype}")
    return np.bincount(arr.reshape(-1), minlength=256).astype(np.float64)


def kl_hist(cover: np.ndarray, stego: np.ndarray, *, eps: float = 1e-10, base: float = 2.0) -> float:
    """``KL(P_cover || P_stego)`` in bits (``base=2``) on 256-bin histograms.

    Both histograms are normalised, smoothed with ``eps`` and renormalised, so empty bins
    never give ``inf``/``NaN``. Histograms are size-independent, so ``cover`` and ``stego``
    may have different shapes (e.g. an original cover against an up-scaled stego image).
    """
    p = histogram_256(cover)
    q = histogram_256(stego)
    p = p / p.sum() + eps
    q = q / q.sum() + eps
    p /= p.sum()
    q /= q.sum()
    value = float(np.sum(p * np.log(p / q)) / math.log(base))
    return max(value, 0.0)  # clamp tiny negative round-off


def n_changed(cover_used: np.ndarray, stego: np.ndarray) -> int:
    """Number of channel values that differ (same shapes required)."""
    a, b = np.asarray(cover_used), np.asarray(stego)
    if a.shape != b.shape:
        raise ValueError(f"shapes differ: {a.shape} vs {b.shape}")
    return int(np.count_nonzero(a != b))


def embedded_bits(ct_len: int) -> int:
    """Bits written by ``lsb.embed``: 8 per ciphertext byte + the 128-bit header."""
    return 8 * int(ct_len) + HEADER_BITS


def embed_eff(ct_len: int, changed: int) -> float:
    """Embedding efficiency = embedded bits / changed channel values (``nan`` if none changed).

    For LSB replacement of random bits at k = 1 the expected value is 2 bits per change.
    """
    if int(changed) <= 0:
        return float("nan")
    return float(embedded_bits(ct_len) / int(changed))


def size_changed(cover_orig: np.ndarray, stego: np.ndarray) -> bool:
    """True when the stego image does not have the original cover's (H, W)."""
    return tuple(np.asarray(cover_orig).shape[:2]) != tuple(np.asarray(stego).shape[:2])


def psnr_orig(cover_orig: np.ndarray, stego: np.ndarray, *, interpolation: str = "area") -> float:
    """PSNR between the original cover and the stego image brought to the cover's size.

    Without scale-up (R2) this equals the usual PSNR. With R2 the stego image is resized
    back with ``interpolation`` (default ``INTER_AREA``): an **approximate** measure of what
    the receiver sees relative to the image the sender started from.
    """
    cover = np.asarray(cover_orig)
    st = np.asarray(stego)
    if size_changed(cover, st):
        interp = INTERPOLATIONS.get(str(interpolation).lower())
        if interp is None:
            raise ValueError(f"unknown interpolation {interpolation!r}")
        h, w = cover.shape[:2]
        st = cv2.resize(st, (int(w), int(h)), interpolation=interp)
    return psnr(cover, st)


__all__ = [
    "embed_eff",
    "embedded_bits",
    "histogram_256",
    "kl_hist",
    "n_changed",
    "psnr_orig",
    "size_changed",
]
