"""Phase 7 / I2 tests: src/improvements/steganalysis.py (05_TEST_RULES §R-STEG-1..3)."""

from __future__ import annotations

import ast
import shutil
import subprocess
from pathlib import Path

import cv2
import numpy as np
import pytest
from scipy.stats import chi2 as chi2_dist

from src.config import PROJECT_ROOT, load_config
from src.crypto import create_cipher
from src.improvements.lsb_matching import apply_matching
from src.improvements.steganalysis import DEFAULT_THRESHOLD, chi2_flagged, pov_chi_square_pvalue
from src.pipeline import read_gray, read_rgb
from src.stego.lsb import embed

REPO = PROJECT_ROOT.parent
RUN_EXPERIMENTS = REPO / "Reports" / "My_reports" / "Latex" / "tools" / "run_experiments.py"
RUN_EXPERIMENTS_GIT = "Reports/My_reports/Latex/tools/run_experiments.py"


def _reference_copy(img: np.ndarray) -> float:
    """Verbatim copy of the function as it was in run_experiments.py before I2."""
    h = np.bincount(img.reshape(-1), minlength=256).astype(np.float64)
    even, odd = h[0::2], h[1::2]
    expected = (even + odd) / 2.0
    keep = expected > 0
    stat = float(np.sum((even[keep] - expected[keep]) ** 2 / expected[keep]))
    dof = int(keep.sum()) - 1
    return float(chi2_dist.sf(stat, dof)) if dof > 0 else 0.0


def _reference_from_git():
    """``pov_chi_square_pvalue`` compiled from run_experiments.py at tag v1.0-baseline."""
    git = shutil.which("git")
    if git is None or not (REPO / ".git").exists():
        return None
    out = subprocess.run(
        [git, "show", f"v1.0-baseline:{RUN_EXPERIMENTS_GIT}"],
        cwd=REPO,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if out.returncode != 0:
        return None
    tree = ast.parse(out.stdout)
    fn = next(
        (n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "pov_chi_square_pvalue"),
        None,
    )
    if fn is None:
        return None
    namespace = {"np": np, "chi2_dist": chi2_dist}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), "run_experiments_baseline", "exec"), namespace)
    return namespace["pov_chi_square_pvalue"]


@pytest.fixture(scope="module")
def sample_images() -> dict[str, np.ndarray]:
    cfg = load_config()
    cover = read_rgb(cfg["paths"]["sample_dir"] / "cover.jpg", size=(256, 256))
    secret = read_gray(cfg["secret"]["path"])
    ct = create_cipher("aes", cfg).encrypt(cv2.resize(secret, (156, 156)).tobytes())
    rep = embed(cover, ct, (156, 156))
    return {
        "cover": cover,
        "secret_coins": secret,
        "stego_replacement": rep.stego_rgb,
        "stego_matching": apply_matching(rep, 7).stego_rgb,
        "noise": np.random.default_rng(0).integers(0, 256, (128, 128, 3), dtype=np.uint8),
    }


# ------------------------------------------------------------------------------ R-STEG-1
def test_steg1_equals_old_function_on_5_images(sample_images):
    old_git = _reference_from_git()
    for name, img in sample_images.items():
        new = pov_chi_square_pvalue(img)
        assert new == _reference_copy(img), name  # error 0
        if old_git is not None:
            assert new == old_git(img), name


def test_steg1_run_experiments_uses_shared_function():
    if not RUN_EXPERIMENTS.is_file():
        pytest.skip("report tools not present")
    tree = ast.parse(RUN_EXPERIMENTS.read_text(encoding="utf-8"))
    defined = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    assert "pov_chi_square_pvalue" not in defined
    imports = [
        n
        for n in tree.body
        if isinstance(n, ast.ImportFrom) and n.module == "src.improvements.steganalysis"
    ]
    assert any(a.name == "pov_chi_square_pvalue" for n in imports for a in n.names)


# ------------------------------------------------------------------------------ R-STEG-2
def test_steg2_balanced_pairs_are_flagged():
    counts = np.random.default_rng(1).integers(50, 500, 128)
    values = np.repeat(np.arange(256), np.repeat(counts, 2))  # h[2i] == h[2i+1]
    img = values.astype(np.uint8).reshape(1, -1)
    p = pov_chi_square_pvalue(img)
    assert p == pytest.approx(1.0) and p > DEFAULT_THRESHOLD
    assert chi2_flagged(img) is True


def test_steg2_skewed_pairs_are_not_flagged():
    even = np.repeat(np.arange(0, 256, 2), 300)
    odd = np.repeat(np.arange(1, 256, 2), 30)  # 10:1 inside every pair
    img = np.concatenate([even, odd]).astype(np.uint8).reshape(1, -1)
    p = pov_chi_square_pvalue(img)
    assert p == pytest.approx(0.0, abs=1e-12)
    assert chi2_flagged(img) is False


def test_steg2_threshold_and_degenerate_cases(sample_images):
    assert pov_chi_square_pvalue(np.full((8, 8), 7, np.uint8)) == 0.0  # one pair -> dof 0
    p = pov_chi_square_pvalue(sample_images["cover"])
    assert chi2_flagged(sample_images["cover"], threshold=p - 1e-12) is True
    assert chi2_flagged(sample_images["cover"], threshold=p) is False  # strict ">"
    assert chi2_flagged(sample_images["stego_replacement"]) is True
    assert chi2_flagged(sample_images["stego_matching"]) is False


# ------------------------------------------------------------------------------ R-STEG-3 (slow)
@pytest.mark.slow
def test_steg3_matching_detected_much_less_than_replacement(capsys):
    cfg = load_config()
    data_dir = Path(cfg["paths"]["data_dir"])
    if not (data_dir / "train").is_dir():
        pytest.skip("Linnaeus 5 dataset not present")
    from scripts.run_benchmark import discover_dataset_images

    entries = discover_dataset_images(data_dir, [str(s) for s in cfg["benchmark"]["splits"]])[:50]
    secret = read_gray(cfg["secret"]["path"], size=(156, 156))
    aes = create_cipher("aes", cfg)
    ct = aes.encrypt(secret.tobytes())
    seed = 7
    flagged = {"cover": 0, "replacement": 0, "matching": 0}
    for idx, (_, _, path) in enumerate(entries):
        cover = read_rgb(path, size=tuple(cfg["stego"]["cover_size"]))
        rep = embed(cover, ct, secret.shape)
        mat = apply_matching(rep, np.random.default_rng(seed + idx))
        flagged["cover"] += chi2_flagged(rep.cover_used_rgb)
        flagged["replacement"] += chi2_flagged(rep.stego_rgb)
        flagged["matching"] += chi2_flagged(mat.stego_rgb)
    n = len(entries)
    rates = {k: v / n for k, v in flagged.items()}
    with capsys.disabled():
        print(
            f"\n[R-STEG-3] n={n} chi2 flagged rate: cover={rates['cover']:.2%} "
            f"replacement={rates['replacement']:.2%} matching={rates['matching']:.2%}"
        )
    assert rates["matching"] < rates["replacement"]
    assert rates["matching"] <= 0.20
