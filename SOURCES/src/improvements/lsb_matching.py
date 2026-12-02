"""LSB matching (±1) and OPAP as a post-processing step after ``lsb.embed`` (Phase 7, C2).

Spec: ``Plans/05_IMPROVEMENTS/02_SPEC_LSB_MATCHING.md`` §3.

``lsb.embed`` (LSB replacement) is left untouched; :func:`apply_matching` turns its
``EmbedResult`` into a matching one that ``lsb.extract`` reads identically (R2.1, R2.2).
With ``c = cover_used`` and ``s = stego_replacement`` on the C-order flattened channel array:

* ``R_H = [0, 128)`` — header, always 1 LSB: **±1 matching**. Where ``s != c``
  (``|s - c| = 1``) the output is ``c + sign`` with a random sign (forced ``+1`` at 0 and
  ``-1`` at 255); ``c ± 1`` has the opposite LSB of ``c``, i.e. the LSB of ``s``.
* ``R_P = [128, 128 + n_used)``, ``n_used = ceil(8·ct_len / k)`` — payload:
  ±1 matching when ``k = num_lsb = 1``; **OPAP** when ``k ∈ {2, 3}``: the value closest to
  ``c`` among ``{s, s + 2^k, s - 2^k} ∩ [0, 255]`` (all share the k target bits), ties
  (``|s - c| = 2^(k-1)``) broken at random.
* everything else is unchanged.

The random generator is consumed in a fixed order — header first, then payload — so the
same seed always gives the same stego image (R2.4). The seed is never needed to decode.
Arithmetic is done in ``int16`` and clipped to ``[0, 255]`` before casting back to
``uint8`` (no wrap-around). Fully NumPy-vectorised: no Python loop over pixels or bits (R2.6).
"""

from __future__ import annotations

import dataclasses
import math

import numpy as np

from src.stego.lsb import HEADER_BITS, EmbedResult, embed

STEGO_MODES: tuple[str, ...] = ("replacement", "matching")

_SIGNS = np.array([-1, 1], dtype=np.int16)


def resolve_rng(rng: np.random.Generator | int | None) -> np.random.Generator:
    """``Generator`` -> itself; ``int`` -> ``default_rng(int)``; ``None`` ->
    ``default_rng(stego_ext.matching_seed)`` from ``configs/improvements.yaml``."""
    if isinstance(rng, np.random.Generator):
        return rng
    if rng is None:
        from src.improvements.config_ext import load_improvements_config

        rng = int(load_improvements_config()["stego_ext"]["matching_seed"])
    if isinstance(rng, (bool, np.bool_)) or not isinstance(rng, (int, np.integer)):
        raise TypeError(f"rng must be a numpy Generator, an int seed or None, got {rng!r}")
    return np.random.default_rng(int(rng))


def check_stego_mode(mode: str) -> str:
    name = str(mode).strip().lower()
    if name not in STEGO_MODES:
        raise ValueError(f"unknown stego mode {mode!r}; expected one of {STEGO_MODES}")
    return name


def _pm1(c: np.ndarray, s: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """±1 matching on a 1-LSB region (``c``, ``s`` int16); draws one sign per changed value."""
    out = s.copy()
    changed = np.flatnonzero(s != c)
    if changed.size == 0:
        return out
    cc = c[changed]
    sign = rng.choice(_SIGNS, size=changed.size)
    sign[cc == 0] = 1
    sign[cc == 255] = -1
    out[changed] = cc + sign
    return out


def _opap(c: np.ndarray, s: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:
    """OPAP on a k-LSB region: nearest of ``{s, s ± 2^k} ∩ [0, 255]`` to ``c``."""
    step = np.int16(1 << k)
    cand = np.stack((s, s + step, s - step))  # (3, n), every row keeps the k target bits
    valid = (cand >= 0) & (cand <= 255)
    dist = np.where(valid, np.abs(cand - c), np.int16(1024))
    best = dist.min(axis=0)
    is_best = dist == best
    first = np.argmax(is_best, axis=0)  # order: s, s + 2^k, s - 2^k
    # at most two candidates can tie (s and one neighbour, when |s - c| = 2^(k-1))
    tie = is_best.sum(axis=0) > 1
    choice = first.copy()
    tie_idx = np.flatnonzero(tie)
    if tie_idx.size:
        second = 2 - np.argmax(is_best[::-1, tie_idx], axis=0)  # last tied candidate
        pick_second = rng.integers(0, 2, size=tie_idx.size).astype(bool)
        choice[tie_idx] = np.where(pick_second, second, first[tie_idx])
    return np.take_along_axis(cand, choice[None, :], axis=0)[0]


def payload_extent(result: EmbedResult) -> int:
    """``n_used = ceil(8·ct_len / num_lsb)`` channel values, as in ``lsb.embed``."""
    return math.ceil(8 * int(result.ciphertext_len) / int(result.num_lsb))


def apply_matching(
    result: EmbedResult, rng: np.random.Generator | int | None = None
) -> EmbedResult:
    """Replacement ``EmbedResult`` -> matching/OPAP ``EmbedResult`` (new object, input intact).

    Only ``stego_rgb`` changes (``dataclasses.replace``); ``cover_used_rgb``, ``num_lsb``,
    ``secret_shape``, ``ciphertext_len`` and ``was_scaled_up`` are kept, so ``lsb.extract``
    of the result equals ``lsb.extract(result.stego_rgb)``.
    """
    gen = resolve_rng(rng)
    cover = np.asarray(result.cover_used_rgb)
    stego = np.asarray(result.stego_rgb)
    if cover.shape != stego.shape:
        raise ValueError(f"cover_used and stego shapes differ: {cover.shape} vs {stego.shape}")
    c = cover.reshape(-1).astype(np.int16)
    s = stego.reshape(-1).astype(np.int16)
    out = s.copy()

    h_end = min(HEADER_BITS, s.size)
    out[:h_end] = _pm1(c[:h_end], s[:h_end], gen)  # R_H first (fixed rng order)

    k = int(result.num_lsb)
    p_end = min(HEADER_BITS + payload_extent(result), s.size)
    if p_end > HEADER_BITS:
        cp, sp = c[HEADER_BITS:p_end], s[HEADER_BITS:p_end]
        out[HEADER_BITS:p_end] = _pm1(cp, sp, gen) if k == 1 else _opap(cp, sp, k, gen)

    new_stego = np.clip(out, 0, 255).astype(np.uint8).reshape(stego.shape)
    return dataclasses.replace(result, stego_rgb=new_stego)


def embed_ext(
    cover_rgb: np.ndarray,
    ciphertext: bytes,
    secret_shape: tuple[int, int],
    *,
    mode: str = "replacement",
    rng: np.random.Generator | int | None = None,
    max_lsb: int = 3,
    interpolation: str = "cubic",
) -> EmbedResult:
    """``lsb.embed`` + optional :func:`apply_matching`; ``mode='replacement'`` is exactly
    ``lsb.embed``."""
    name = check_stego_mode(mode)
    result = embed(
        cover_rgb, ciphertext, secret_shape, max_lsb=max_lsb, interpolation=interpolation
    )
    return result if name == "replacement" else apply_matching(result, rng)


def change_rate(cover_used: np.ndarray, stego: np.ndarray) -> float:
    """Fraction of channel values that differ between ``cover_used`` and ``stego`` [0, 1]."""
    a = np.asarray(cover_used)
    b = np.asarray(stego)
    if a.shape != b.shape:
        raise ValueError(f"shapes differ: {a.shape} vs {b.shape}")
    return float(np.count_nonzero(a != b) / a.size) if a.size else 0.0


__all__ = [
    "STEGO_MODES",
    "apply_matching",
    "change_rate",
    "check_stego_mode",
    "embed_ext",
    "payload_extent",
    "resolve_rng",
]
