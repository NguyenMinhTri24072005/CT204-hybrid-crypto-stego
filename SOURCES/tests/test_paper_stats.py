"""Phase 8 / stage PF: detection protocol (R-P8-CLF-3, R-P8-CLF-5) and statistics (R-P8-STAT-*)."""

from __future__ import annotations

import numpy as np
import pytest
from scipy.stats import wilcoxon

from evaluation.protocol import (
    auc_score,
    best_threshold,
    cover_splits,
    error_at,
    evaluate_splits,
    pe_score,
)
from evaluation.stats import (
    MATCH_CLOSE,
    MATCH_EXACT,
    MATCH_OFF,
    CI,
    auc_bootstrap_ci,
    bootstrap_ci,
    holm,
    match_label,
    rank_biserial_paired,
    wilcoxon_paired,
)


# ------------------------------------------------------------------------------ protocol
def _trapezoid_auc(c, s):
    """ROC by sweeping thresholds, area by the trapezoid rule (independent check)."""
    thr = np.unique(np.concatenate([c, s]))[::-1]
    tpr = [0.0] + [float(np.mean(s >= t)) for t in thr]
    fpr = [0.0] + [float(np.mean(c >= t)) for t in thr]
    return float(np.trapezoid(tpr, fpr))


def test_pe_hand_example():
    cover = np.array([0.1, 0.2, 0.3, 0.6])
    stego = np.array([0.4, 0.5, 0.7, 0.8])
    # threshold 0.3: P_FA = 1/4 (0.6), P_MD = 0 -> P_E = 0.125
    assert pe_score(cover, stego) == pytest.approx(0.125)
    t = best_threshold(cover, stego)
    assert error_at(cover, stego, t) == pytest.approx(0.125)


def test_auc_matches_trapezoid_with_ties():
    rng = np.random.default_rng(0)
    c = rng.integers(0, 6, 50).astype(float)
    s = rng.integers(2, 8, 60).astype(float)
    assert auc_score(c, s) == pytest.approx(_trapezoid_auc(c, s))


def test_separable_and_identical_distributions():
    rng = np.random.default_rng(1)
    c, s = rng.normal(0, 1, 500), rng.normal(10, 1, 500)
    assert pe_score(c, s) <= 0.01 and auc_score(c, s) == pytest.approx(1.0)
    c2, s2 = rng.normal(0, 1, 4000), rng.normal(0, 1, 4000)
    ids = np.arange(4000)
    res = evaluate_splits(ids, c2, ids, s2, n_splits=5, seed=3)
    assert 0.45 <= res.pe_test_mean <= 0.55
    assert 0.45 <= res.auc <= 0.55


def test_cover_splits_no_leakage_and_deterministic():
    ids = np.arange(100)
    splits = cover_splits(ids, n_splits=10, train_fraction=0.5, seed=7)
    assert len(splits) == 10
    for train, test in splits:
        assert np.intersect1d(train, test).size == 0
        assert np.array_equal(np.union1d(train, test), ids)
    again = cover_splits(ids, n_splits=10, train_fraction=0.5, seed=7)
    assert all(np.array_equal(a[0], b[0]) for a, b in zip(splits, again))


# ------------------------------------------------------------------------------ stats
def test_bootstrap_deterministic_and_degenerate():
    x = np.random.default_rng(2).normal(size=200)
    a = bootstrap_ci(x, n_boot=500, seed=11)
    b = bootstrap_ci(x, n_boot=500, seed=11)
    assert a == b and a.lo <= a.estimate <= a.hi and a.n == 200
    const = bootstrap_ci(np.full(10, 3.0), n_boot=100)
    assert const.lo == const.hi == const.estimate == 3.0
    with_nan = bootstrap_ci(np.array([1.0, np.nan, 3.0, np.inf]), n_boot=50)
    assert with_nan.n == 2


def test_bootstrap_coverage_about_95_percent():
    rng = np.random.default_rng(3)
    hits = 0
    for i in range(200):
        x = rng.normal(5.0, 2.0, 100)
        ci = bootstrap_ci(x, n_boot=400, seed=i)
        hits += ci.lo <= 5.0 <= ci.hi
    assert 0.90 <= hits / 200 <= 0.99


def test_wilcoxon_matches_scipy_and_zero_case():
    rng = np.random.default_rng(4)
    x = rng.normal(0.3, 1, 40)
    y = rng.normal(0, 1, 40)
    t = wilcoxon_paired(x, y)
    ref = wilcoxon(x - y)
    assert t.p_value == pytest.approx(ref.pvalue)
    assert t.n == 40 and t.mean_diff == pytest.approx(float(np.mean(x - y)))
    z = wilcoxon_paired(np.ones(5), np.ones(5))
    assert z.p_value == 1.0 and z.rank_biserial == 0.0


def test_rank_biserial_hand_example():
    # |d| ranks: 1 -> 1, -2 -> 2, 3 -> 3: W+ = 4, W- = 2 -> (4-2)/6
    assert rank_biserial_paired(np.array([1.0, -2.0, 3.0, 0.0])) == pytest.approx(2 / 6)


def test_holm_hand_example():
    out = holm(np.array([0.01, 0.04, 0.03, np.nan]))
    assert out[:3] == pytest.approx([0.03, 0.06, 0.06])
    assert np.isnan(out[3])


def test_auc_bootstrap_ci_contains_estimate():
    rng = np.random.default_rng(5)
    c, s = rng.normal(0, 1, 300), rng.normal(0.8, 1, 300)
    ci = auc_bootstrap_ci(c, s, n_boot=200, seed=1)
    assert ci.lo <= ci.estimate <= ci.hi and ci.n == 300
    with pytest.raises(ValueError):
        auc_bootstrap_ci(c, s[:10])


def test_match_label():
    ci = CI(estimate=0.4953, lo=0.4950, hi=0.4956, n=8000)
    assert match_label(0.4954, ci) == MATCH_EXACT
    assert match_label(0.5000, ci) == MATCH_CLOSE  # 0.94 % away
    assert match_label(0.6, ci) == MATCH_OFF
    assert match_label(None, ci) == ""
