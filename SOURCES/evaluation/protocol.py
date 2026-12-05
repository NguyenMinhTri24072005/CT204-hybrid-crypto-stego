"""Detection protocol: P_E and AUC of a scalar detector, cover vs stego (01_SPEC §6).

Conventions
-----------
* A detector gives a **score**; larger = more likely stego (p-hat of RS/SPA/WS, PoV p-value).
* ``P_E = min over thresholds of (P_FA + P_MD) / 2`` (0.5 = random guessing).
* ``AUC`` = probability that a random stego score exceeds a random cover score (ties = 1/2),
  i.e. the Mann–Whitney statistic; equals ``sklearn.metrics.roc_auc_score``.
* **No leakage** (R-P8-CLF-3): splits are made on *cover ids*; the cover image and every
  stego image built from it always fall on the same side.
* :func:`evaluate_splits`: for each of ``n_splits`` random splits, the threshold is chosen on
  the training covers (minimising ``(P_FA + P_MD) / 2``) and applied to the test covers;
  reported as mean ± std of the test P_E, plus test AUC.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.stats import rankdata


def _as_1d(x: np.ndarray) -> np.ndarray:
    arr = np.asarray(x, dtype=np.float64).reshape(-1)
    if arr.size == 0:
        raise ValueError("empty score array")
    if not np.all(np.isfinite(arr)):
        raise ValueError("scores must be finite")
    return arr


def auc_score(cover_scores: np.ndarray, stego_scores: np.ndarray) -> float:
    """Mann–Whitney AUC (ties counted 1/2)."""
    c, s = _as_1d(cover_scores), _as_1d(stego_scores)
    ranks = rankdata(np.concatenate([c, s]))
    r_s = float(ranks[c.size :].sum())
    return (r_s - s.size * (s.size + 1) / 2.0) / (c.size * s.size)


def _error_curve(c: np.ndarray, s: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Thresholds ``t`` (decide stego when score > t) and ``(P_FA + P_MD)/2`` at each."""
    thr = np.unique(np.concatenate([c, s]))
    thr = np.concatenate([[-np.inf], thr])  # -inf: everything is called stego
    c_sorted, s_sorted = np.sort(c), np.sort(s)
    p_fa = 1.0 - np.searchsorted(c_sorted, thr, side="right") / c.size  # cover > t
    p_md = np.searchsorted(s_sorted, thr, side="right") / s.size  # stego <= t
    return thr, (p_fa + p_md) / 2.0


def pe_score(cover_scores: np.ndarray, stego_scores: np.ndarray) -> float:
    """``min_t (P_FA(t) + P_MD(t)) / 2`` on the given samples (in-sample, optimistic)."""
    _, err = _error_curve(_as_1d(cover_scores), _as_1d(stego_scores))
    return float(err.min())


def best_threshold(cover_scores: np.ndarray, stego_scores: np.ndarray) -> float:
    """Threshold minimising ``(P_FA + P_MD)/2``; midpoint to the next score for stability."""
    c, s = _as_1d(cover_scores), _as_1d(stego_scores)
    thr, err = _error_curve(c, s)
    i = int(np.argmin(err))
    t = thr[i]
    if not np.isfinite(t):
        return float(np.min(np.concatenate([c, s])) - 1.0)
    higher = np.unique(np.concatenate([c, s]))
    nxt = higher[higher > t]
    return float((t + nxt[0]) / 2.0) if nxt.size else float(t)


def error_at(cover_scores: np.ndarray, stego_scores: np.ndarray, threshold: float) -> float:
    """``(P_FA + P_MD)/2`` when deciding stego for ``score > threshold``."""
    c, s = _as_1d(cover_scores), _as_1d(stego_scores)
    return float((np.mean(c > threshold) + np.mean(s <= threshold)) / 2.0)


def cover_splits(
    cover_ids: np.ndarray, *, n_splits: int = 10, train_fraction: float = 0.5, seed: int = 2026
) -> list[tuple[np.ndarray, np.ndarray]]:
    """``n_splits`` random ``(train_ids, test_ids)`` partitions of the unique cover ids."""
    ids = np.unique(np.asarray(cover_ids))
    if ids.size < 2:
        raise ValueError("need at least 2 distinct cover ids")
    if not 0.0 < train_fraction < 1.0:
        raise ValueError(f"train_fraction must be in (0, 1), got {train_fraction}")
    rng = np.random.default_rng(seed)
    n_train = min(max(1, int(round(train_fraction * ids.size))), ids.size - 1)
    out = []
    for _ in range(int(n_splits)):
        perm = rng.permutation(ids)
        out.append((np.sort(perm[:n_train]), np.sort(perm[n_train:])))
    return out


@dataclass(frozen=True)
class DetectionResult:
    n_covers: int
    auc: float  # all covers, in-sample
    pe_insample: float  # all covers, threshold fitted on the same data
    pe_test_mean: float  # threshold fitted on train covers, error on test covers
    pe_test_std: float
    auc_test_mean: float
    n_splits: int


def evaluate_splits(
    cover_ids: np.ndarray,
    cover_scores: np.ndarray,
    stego_ids: np.ndarray,
    stego_scores: np.ndarray,
    *,
    n_splits: int = 10,
    train_fraction: float = 0.5,
    seed: int = 2026,
) -> DetectionResult:
    """P_E / AUC of one detector with train/test splits made on cover ids."""
    cid, cs = np.asarray(cover_ids), _as_1d(cover_scores)
    sid, ss = np.asarray(stego_ids), _as_1d(stego_scores)
    if cid.shape[0] != cs.size or sid.shape[0] != ss.size:
        raise ValueError("ids and scores must have the same length")
    pes, aucs = [], []
    for train, test in cover_splits(cid, n_splits=n_splits, train_fraction=train_fraction, seed=seed):
        c_tr, s_tr = np.isin(cid, train), np.isin(sid, train)
        c_te, s_te = np.isin(cid, test), np.isin(sid, test)
        if not (c_tr.any() and s_tr.any() and c_te.any() and s_te.any()):
            continue
        t = best_threshold(cs[c_tr], ss[s_tr])
        pes.append(error_at(cs[c_te], ss[s_te], t))
        aucs.append(auc_score(cs[c_te], ss[s_te]))
    if not pes:
        raise ValueError("no usable split (each side needs cover and stego samples)")
    return DetectionResult(
        n_covers=int(np.unique(np.concatenate([cid, sid])).size),
        auc=auc_score(cs, ss),
        pe_insample=pe_score(cs, ss),
        pe_test_mean=float(np.mean(pes)),
        pe_test_std=float(np.std(pes, ddof=1)) if len(pes) > 1 else 0.0,
        auc_test_mean=float(np.mean(aucs)),
        n_splits=len(pes),
    )


__all__ = [
    "DetectionResult",
    "auc_score",
    "best_threshold",
    "cover_splits",
    "error_at",
    "evaluate_splits",
    "pe_score",
]
