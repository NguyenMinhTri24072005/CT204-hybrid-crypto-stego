"""Statistics for the paper tables (02_SPEC_FAIR_COMPARISON.md §8).

* :func:`bootstrap_ci` — percentile bootstrap CI of a statistic (default: mean); resampling
  unit = one cover image; deterministic for a given ``seed``; chunked to bound memory.
* :func:`wilcoxon_paired` — Wilcoxon signed-rank test on paired values (``scipy``), with
  the matched-pairs rank-biserial effect size; all-zero differences give ``p = 1``.
* :func:`holm` — Holm–Bonferroni adjusted p-values (one family per table).
* :func:`auc_bootstrap_ci` — CI of the AUC for paired (cover, stego) scores, resampling cover
  images (a cover and its stego image stay together).
* :func:`match_label` — K1 match classes against a published value (02 §3):
  ``Khớp`` (inside the CI), ``Sát`` (relative difference < ``rel_tol``), else ``Lệch``.
  Whether a ``Lệch`` is "explained" is decided by a human in the report.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable

import numpy as np
from scipy.stats import rankdata, wilcoxon

from evaluation.protocol import auc_score

MATCH_EXACT = "Khớp"
MATCH_CLOSE = "Sát"
MATCH_OFF = "Lệch"


@dataclass(frozen=True)
class CI:
    estimate: float
    lo: float
    hi: float
    n: int


def _finite(values: np.ndarray) -> np.ndarray:
    arr = np.asarray(values, dtype=np.float64).reshape(-1)
    return arr[np.isfinite(arr)]


def bootstrap_ci(
    values: np.ndarray,
    *,
    stat: Callable[[np.ndarray], np.ndarray] | None = None,
    n_boot: int = 10000,
    level: float = 0.95,
    seed: int = 2026,
    chunk: int = 500,
) -> CI:
    """Percentile bootstrap CI. ``stat`` must reduce along ``axis=1`` (default: mean).

    Non-finite values (``nan``/``inf``) are dropped first; ``n`` reports how many remain.
    """
    x = _finite(values)
    n = int(x.size)
    if n == 0:
        return CI(float("nan"), float("nan"), float("nan"), 0)
    reduce = stat or (lambda a: a.mean(axis=1))
    est = float(reduce(x.reshape(1, -1))[0])
    if n == 1 or np.all(x == x[0]):
        return CI(est, est, est, n)
    rng = np.random.default_rng(seed)
    boots = np.empty(int(n_boot), dtype=np.float64)
    for start in range(0, int(n_boot), int(chunk)):
        m = min(int(chunk), int(n_boot) - start)
        idx = rng.integers(0, n, size=(m, n))
        boots[start : start + m] = reduce(x[idx])
    alpha = (1.0 - level) / 2.0
    lo, hi = np.quantile(boots, [alpha, 1.0 - alpha])
    return CI(est, float(lo), float(hi), n)


@dataclass(frozen=True)
class PairedTest:
    n: int
    mean_diff: float
    statistic: float
    p_value: float
    rank_biserial: float


def rank_biserial_paired(diff: np.ndarray) -> float:
    """Matched-pairs rank-biserial ``(W+ - W-) / (W+ + W-)`` on non-zero differences."""
    d = _finite(diff)
    d = d[d != 0]
    if d.size == 0:
        return 0.0
    r = rankdata(np.abs(d))
    w_pos, w_neg = float(r[d > 0].sum()), float(r[d < 0].sum())
    return (w_pos - w_neg) / (w_pos + w_neg)


def wilcoxon_paired(x: np.ndarray, y: np.ndarray) -> PairedTest:
    """Two-sided Wilcoxon signed-rank test of ``x - y`` (pairs with a non-finite value dropped)."""
    a = np.asarray(x, dtype=np.float64).reshape(-1)
    b = np.asarray(y, dtype=np.float64).reshape(-1)
    if a.shape != b.shape:
        raise ValueError(f"paired samples must have the same length: {a.shape} vs {b.shape}")
    keep = np.isfinite(a) & np.isfinite(b)
    d = a[keep] - b[keep]
    n = int(d.size)
    if n == 0:
        return PairedTest(0, float("nan"), float("nan"), float("nan"), float("nan"))
    mean_diff = float(d.mean())
    if np.count_nonzero(d) == 0:
        return PairedTest(n, mean_diff, 0.0, 1.0, 0.0)
    res = wilcoxon(d, zero_method="wilcox", alternative="two-sided", method="auto")
    return PairedTest(n, mean_diff, float(res.statistic), float(res.pvalue), rank_biserial_paired(d))


def holm(p_values: np.ndarray) -> np.ndarray:
    """Holm–Bonferroni adjusted p-values (``nan`` entries are kept and ignored)."""
    p = np.asarray(p_values, dtype=np.float64).reshape(-1)
    out = np.full_like(p, np.nan)
    ok = np.flatnonzero(np.isfinite(p))
    m = ok.size
    if m == 0:
        return out
    order = ok[np.argsort(p[ok], kind="mergesort")]
    adj = np.minimum(1.0, (m - np.arange(m)) * p[order])
    out[order] = np.maximum.accumulate(adj)
    return out


def auc_bootstrap_ci(
    cover_scores: np.ndarray,
    stego_scores: np.ndarray,
    *,
    n_boot: int = 2000,
    level: float = 0.95,
    seed: int = 2026,
) -> CI:
    """AUC with a percentile CI for **paired** scores: ``cover_scores[i]`` and
    ``stego_scores[i]`` come from the same cover image. Each resample draws cover images with
    replacement and keeps both scores of an image together (no leakage between pairs)."""
    cs = np.asarray(cover_scores, dtype=np.float64).reshape(-1)
    ss = np.asarray(stego_scores, dtype=np.float64).reshape(-1)
    if cs.shape != ss.shape:
        raise ValueError(f"paired scores must have the same length: {cs.shape} vs {ss.shape}")
    n = int(cs.size)
    est = auc_score(cs, ss)
    if n < 2:
        return CI(float(est), float(est), float(est), n)
    rng = np.random.default_rng(seed)
    boots = np.empty(int(n_boot))
    for b in range(int(n_boot)):
        pick = rng.integers(0, n, n)
        boots[b] = auc_score(cs[pick], ss[pick])
    alpha = (1.0 - level) / 2.0
    lo, hi = np.quantile(boots, [alpha, 1.0 - alpha])
    return CI(float(est), float(lo), float(hi), n)


def match_label(paper_value: float | None, ci: CI, *, rel_tol: float = 0.01) -> str:
    """``Khớp`` / ``Sát`` / ``Lệch`` of a published value against our estimate and CI;
    ``""`` when the paper reports nothing."""
    if paper_value is None or (isinstance(paper_value, float) and math.isnan(paper_value)):
        return ""
    pv = float(paper_value)
    if ci.lo <= pv <= ci.hi:
        return MATCH_EXACT
    denom = abs(pv) if pv != 0 else 1.0
    if abs(ci.estimate - pv) / denom < rel_tol:
        return MATCH_CLOSE
    return MATCH_OFF


__all__ = [
    "CI",
    "MATCH_CLOSE",
    "MATCH_EXACT",
    "MATCH_OFF",
    "PairedTest",
    "auc_bootstrap_ci",
    "bootstrap_ci",
    "holm",
    "match_label",
    "rank_biserial_paired",
    "wilcoxon_paired",
]
