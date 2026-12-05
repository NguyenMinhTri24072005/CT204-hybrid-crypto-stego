"""Phase 8 / stage PF: distortion metrics (R-P8-FB-3) and targeted detectors (R-P8-TGT-1..2)."""

from __future__ import annotations

import math

import cv2
import numpy as np
import pytest
from skimage import data as skdata

from evaluation.distortion import (
    embed_eff,
    embedded_bits,
    kl_hist,
    n_changed,
    psnr_orig,
    size_changed,
)
from evaluation.targeted import rs_phat, spa_phat, targeted_estimates, ws_phat
from src.stego.lsb import HEADER_BITS


# ------------------------------------------------------------------------------ R-P8-FB-3
def _rgb(seed: int = 0, shape=(32, 40, 3)) -> np.ndarray:
    return np.random.default_rng(seed).integers(0, 256, shape, dtype=np.uint8)


def test_kl_identical_is_zero_and_nonnegative():
    a = _rgb(1)
    assert kl_hist(a, a) == pytest.approx(0.0, abs=1e-12)
    b = _rgb(2)
    assert kl_hist(a, b) >= 0.0


def test_kl_empty_bins_finite():
    a = np.zeros((8, 8, 3), np.uint8)  # one bin only
    b = np.full((8, 8, 3), 255, np.uint8)
    v = kl_hist(a, b)
    assert math.isfinite(v) and v > 0


def test_kl_size_independent():
    a = _rgb(3, (16, 16, 3))
    tiled = np.tile(a, (2, 2, 1))  # same histogram shape, 4x the counts
    assert kl_hist(a, tiled) == pytest.approx(0.0, abs=1e-12)


def test_embed_eff_hand_example():
    cover = np.zeros((4, 4, 3), np.uint8)
    stego = cover.copy()
    stego.reshape(-1)[:10] = 1
    assert n_changed(cover, stego) == 10
    assert embedded_bits(5) == 40 + HEADER_BITS
    assert embed_eff(5, 10) == pytest.approx((40 + HEADER_BITS) / 10)
    assert math.isnan(embed_eff(5, 0))


def test_psnr_orig_and_size_changed():
    cover = _rgb(4, (32, 32, 3))
    assert math.isinf(psnr_orig(cover, cover.copy()))
    assert not size_changed(cover, cover)
    big = cv2.resize(cover, (33, 33), interpolation=cv2.INTER_CUBIC)
    assert size_changed(cover, big)
    expected = cv2.resize(big, (32, 32), interpolation=cv2.INTER_AREA)
    diff = cover.astype(float) - expected.astype(float)
    mse = float(np.mean(diff * diff))
    assert psnr_orig(cover, big) == pytest.approx(10 * math.log10(255**2 / mse))


def test_metrics_do_not_modify_inputs():
    a, b = _rgb(5), _rgb(6)
    a0, b0 = a.copy(), b.copy()
    kl_hist(a, b), n_changed(a, b), psnr_orig(a, b), targeted_estimates(a)
    assert np.array_equal(a, a0) and np.array_equal(b, b0)


# ------------------------------------------------------------------------------ R-P8-TGT-1..2
def _lsbr(img: np.ndarray, alpha: float, rng: np.random.Generator) -> np.ndarray:
    x = img.copy().reshape(-1)
    k = int(round(alpha * x.size))
    idx = rng.choice(x.size, k, replace=False)
    x[idx] = (x[idx] & 0xFE) | rng.integers(0, 2, k).astype(np.uint8)
    return x.reshape(img.shape)


SAMPLES = [skdata.camera(), skdata.coins(), skdata.moon()]
DETECTORS = {"rs": rs_phat, "spa": spa_phat, "ws": ws_phat}


@pytest.mark.parametrize("name", sorted(DETECTORS))
def test_targeted_estimates_track_alpha(name):
    fn = DETECTORS[name]
    rng = np.random.default_rng(2026)
    means = []
    for alpha in (0.0, 0.25, 0.5, 1.0):
        est = [fn(_lsbr(img, alpha, rng)) for img in SAMPLES]
        means.append(float(np.mean(est)))
        assert abs(means[-1] - alpha) <= 0.1, (name, alpha, est)
    assert all(b > a for a, b in zip(means, means[1:])), means  # monotone in alpha


@pytest.mark.parametrize("name", sorted(DETECTORS))
def test_targeted_clean_cover_near_zero(name):
    for img in SAMPLES:
        assert abs(DETECTORS[name](img)) <= 0.05


def test_targeted_rgb_is_mean_of_channels():
    rgb = np.ascontiguousarray(np.stack([img[:256, :256] for img in SAMPLES], axis=-1))
    for fn in DETECTORS.values():
        per = [fn(rgb[..., c]) for c in range(3)]
        assert fn(rgb) == pytest.approx(float(np.mean(per)))


def test_targeted_rejects_non_uint8():
    with pytest.raises(ValueError):
        rs_phat(np.zeros((8, 8), np.float32))


# ------------------------------------------------------------------------------ separation
def test_application_never_imports_evaluation_or_scripts():
    """``src/`` and ``app.py`` (the application) must not depend on evaluation code."""
    import ast
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    files = [root / "app.py", *sorted((root / "src").rglob("*.py"))]
    offenders = []
    for path in files:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module]
            for name in names:
                if name.split(".")[0] in ("evaluation", "scripts"):
                    offenders.append(f"{path.relative_to(root)}: {name}")
    assert not offenders, offenders
