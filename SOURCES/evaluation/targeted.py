"""Targeted (structural) steganalysis of LSB replacement: RS, SPA, WS — 01_SPEC §4.

Each estimator returns **p-hat**, the estimated fraction of channel values that carry a
message bit (for LSB replacement of a random message at k = 1, p-hat ≈ bpp; the change
rate is p-hat / 2). Larger = more likely stego, so p-hat is also the detection score.
Estimates are *not* clipped to [0, 1]: a clean cover gives values scattered around 0.

* :func:`rs_phat`  — RS analysis, Fridrich, Goljan & Du (2001). Non-overlapping 2×2 groups
  read in snake order ``(a, b, d, c)`` (``a b / c d``), discrimination
  ``f = |b-a| + |d-b| + |c-d|``, mask ``M = [0, 1, 1, 0]`` and ``-M``; the quadratic in
  ``x = p/2``-shift of the original paper, ``p = x / (x - 1/2)``.
* :func:`spa_phat` — Sample Pair Analysis, Dumitrescu, Wu & Wang (2003), horizontal and
  vertical adjacent pairs: ``(γ/2) p² + (2|X| − |P|) p + |Y| − |X| = 0``, smaller root.
* :func:`ws_phat`  — Weighted Stego-image, Fridrich & Goljan (2004) with the Ker & Böhme
  (2008) predictor ``[-1 2 -1; 2 0 2; -1 2 -1] / 4`` and weights ``1 / (5 + σ²)``
  (σ² = variance of the 4 adjacent pixels), on interior pixels, no bias correction.

RGB images: the estimator runs on each channel and the estimates are averaged (configurable
in ``configs/paper.yaml`` → ``targeted.rgb_aggregate``). Verified on synthetic payloads
(R-P8-TGT-1..2); cross-checking against a reference implementation is done in P4
(R-P8-TGT-4) — until then results must be labelled "not yet cross-checked".

Fully vectorised over pixels and channels; only the per-channel quadratic is solved in a
loop of at most C iterations.
"""

from __future__ import annotations

import math
from typing import Callable

import cv2
import numpy as np

AGGREGATES: dict[str, Callable[[np.ndarray], float]] = {
    "mean": lambda v: float(np.mean(v)),
    "median": lambda v: float(np.median(v)),
}


# ------------------------------------------------------------------------------ helpers
def _stack(img: np.ndarray) -> np.ndarray:
    """``(H, W, C)`` uint8 view of a gray ``(H, W)`` or colour ``(H, W, C)`` image."""
    arr = np.asarray(img)
    if arr.dtype != np.uint8:
        raise ValueError(f"image must be uint8, got {arr.dtype}")
    if arr.ndim == 2:
        return arr[:, :, None]
    if arr.ndim == 3:
        return arr
    raise ValueError(f"image must be 2D (gray) or 3D (H, W, C), got shape {arr.shape}")


def _aggregate(values: np.ndarray, how: str) -> float:
    fn = AGGREGATES.get(how)
    if fn is None:
        raise ValueError(f"unknown aggregate {how!r}; use {sorted(AGGREGATES)}")
    return fn(np.asarray(values, dtype=np.float64))


def _smaller_root(a: float, b: float, c: float) -> float:
    """Root of ``a x² + b x + c`` with the smaller magnitude (linear / complex safe)."""
    if abs(a) < 1e-12:
        return -c / b if abs(b) > 1e-12 else 0.0
    disc = b * b - 4.0 * a * c
    if disc < 0.0:
        return -b / (2.0 * a)  # real part (closest real point)
    sq = math.sqrt(disc)
    r1, r2 = (-b + sq) / (2.0 * a), (-b - sq) / (2.0 * a)
    return r1 if abs(r1) <= abs(r2) else r2


# ------------------------------------------------------------------------------ RS
# Each channel is a contiguous 2D plane; counts use np.count_nonzero without an axis (the
# fastest path). The loop is over at most C channels, never over pixels.
def _frac(mask: np.ndarray) -> float:
    return np.count_nonzero(mask) / mask.size


def _rs_counts(a, b, d, c) -> tuple[float, float, float, float]:
    """``(R_M, S_M, R_-M, S_-M)``; groups ``a b / c d`` read as (a, b, d, c), mask
    ``[0, 1, 1, 0]`` (b and d are flipped)."""
    f0 = np.abs(b - a) + np.abs(d - b) + np.abs(c - d)
    bp, dp = b ^ 1, d ^ 1  # F1: 0<->1, 2<->3, ...
    fp = np.abs(bp - a) + np.abs(dp - bp) + np.abs(c - dp)
    bn, dn = ((b + 1) ^ 1) - 1, ((d + 1) ^ 1) - 1  # F-1: -1<->0, 1<->2, ...
    fn = np.abs(bn - a) + np.abs(dn - bn) + np.abs(c - dn)
    return _frac(fp > f0), _frac(fp < f0), _frac(fn > f0), _frac(fn < f0)


def _rs_plane(ch: np.ndarray) -> float:
    h, w = (ch.shape[0] // 2) * 2, (ch.shape[1] // 2) * 2
    if h == 0 or w == 0:
        return 0.0
    y = ch[:h, :w].astype(np.int16)
    a, b = np.ascontiguousarray(y[0::2, 0::2]), np.ascontiguousarray(y[0::2, 1::2])
    c, d = np.ascontiguousarray(y[1::2, 0::2]), np.ascontiguousarray(y[1::2, 1::2])
    rm0, sm0, rn0, sn0 = _rs_counts(a, b, d, c)
    rm1, sm1, rn1, sn1 = _rs_counts(a ^ 1, b ^ 1, d ^ 1, c ^ 1)  # all LSBs flipped
    d0, d1 = rm0 - sm0, rm1 - sm1
    dn0, dn1 = rn0 - sn0, rn1 - sn1
    z = _smaller_root(2.0 * (d1 + d0), dn0 - dn1 - d1 - 3.0 * d0, d0 - dn0)
    return 1.0 if abs(z - 0.5) < 1e-12 else float(z / (z - 0.5))


def _rs_batch(x: np.ndarray) -> np.ndarray:
    return np.array([_rs_plane(np.ascontiguousarray(x[:, :, i])) for i in range(x.shape[2])])


# ------------------------------------------------------------------------------ SPA
def _spa_plane(ch: np.ndarray) -> float:
    y = ch.astype(np.int16)
    u = np.concatenate([y[:, :-1].ravel(), y[:-1, :].ravel()])
    v = np.concatenate([y[:, 1:].ravel(), y[1:, :].ravel()])
    n = float(u.size)
    if n == 0:
        return 0.0
    v_even = (v & 1) == 0
    lt, gt = u < v, u > v
    x_cnt = float(np.count_nonzero((v_even & lt) | (~v_even & gt)))
    y_cnt = float(np.count_nonzero((v_even & gt) | (~v_even & lt)))
    gamma = float(np.count_nonzero((u >> 1) == (v >> 1)))
    if gamma == 0.0:
        return 0.0
    return float(_smaller_root(gamma / 2.0, 2.0 * x_cnt - n, y_cnt - x_cnt))


def _spa_batch(x: np.ndarray) -> np.ndarray:
    return np.array([_spa_plane(np.ascontiguousarray(x[:, :, i])) for i in range(x.shape[2])])


# ------------------------------------------------------------------------------ WS
_KB_PREDICTOR = np.array([[-1, 2, -1], [2, 0, 2], [-1, 2, -1]], dtype=np.float64) / 4.0
_FOUR_MEAN = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], dtype=np.float64) / 4.0


def _ws_batch(x: np.ndarray, variance_offset: float = 5.0) -> np.ndarray:
    if x.shape[0] < 3 or x.shape[1] < 3:
        return np.zeros(x.shape[2])
    out = np.empty(x.shape[2])
    for i in range(x.shape[2]):  # cv2 filters one 2D float64 plane at a time
        ch = np.ascontiguousarray(x[:, :, i], dtype=np.float64)
        pred = cv2.filter2D(ch, -1, _KB_PREDICTOR)[1:-1, 1:-1]
        mean4 = cv2.filter2D(ch, -1, _FOUR_MEAN)[1:-1, 1:-1]
        meansq4 = cv2.filter2D(ch * ch, -1, _FOUR_MEAN)[1:-1, 1:-1]
        var = np.maximum(meansq4 - mean4 * mean4, 0.0)  # variance of the 4 adjacent pixels
        weights = 1.0 / (float(variance_offset) + var)
        sign = 2.0 * (x[1:-1, 1:-1, i] & 1) - 1.0  # s - s_bar (LSB flipped)
        out[i] = 2.0 * float(np.sum(weights * sign * (ch[1:-1, 1:-1] - pred))) / float(np.sum(weights))
    return out


# ------------------------------------------------------------------------------ public API
def rs_channel(ch: np.ndarray) -> float:
    """RS p-hat of one 2D uint8 channel."""
    return float(_rs_batch(_stack(ch))[0])


def spa_channel(ch: np.ndarray) -> float:
    """SPA p-hat of one 2D uint8 channel (horizontal + vertical pairs)."""
    return float(_spa_batch(_stack(ch))[0])


def ws_channel(ch: np.ndarray, *, variance_offset: float = 5.0) -> float:
    """WS p-hat of one 2D uint8 channel (interior pixels)."""
    return float(_ws_batch(_stack(ch), variance_offset)[0])


def rs_phat(img: np.ndarray, *, aggregate: str = "mean") -> float:
    return _aggregate(_rs_batch(_stack(img)), aggregate)


def spa_phat(img: np.ndarray, *, aggregate: str = "mean") -> float:
    return _aggregate(_spa_batch(_stack(img)), aggregate)


def ws_phat(img: np.ndarray, *, aggregate: str = "mean", variance_offset: float = 5.0) -> float:
    return _aggregate(_ws_batch(_stack(img), variance_offset), aggregate)


DETECTORS: tuple[str, ...] = ("rs", "spa", "ws")


def targeted_estimates(
    img: np.ndarray, *, aggregate: str = "mean", variance_offset: float = 5.0
) -> dict[str, float]:
    """``{"rs_phat", "spa_phat", "ws_phat"}`` of one image."""
    return {
        "rs_phat": rs_phat(img, aggregate=aggregate),
        "spa_phat": spa_phat(img, aggregate=aggregate),
        "ws_phat": ws_phat(img, aggregate=aggregate, variance_offset=variance_offset),
    }


__all__ = [
    "AGGREGATES",
    "DETECTORS",
    "rs_channel",
    "rs_phat",
    "spa_channel",
    "spa_phat",
    "targeted_estimates",
    "ws_channel",
    "ws_phat",
]
