"""Phase 7 / I3 tests: scripts/run_improvements_benchmark.py and run_improvements_single.py.

Uses a tiny synthetic Linnaeus-like dataset in ``tmp_path`` (no real dataset needed) and
small secrets so the tests stay fast. The real R-INT-1/R-INT-2 runs are manual (05 §7).
"""

from __future__ import annotations

import json

import cv2
import numpy as np
import pandas as pd
import pytest

from scripts import run_improvements_benchmark as bench
from scripts import run_improvements_single as single
from src.config import PROJECT_ROOT

NEW_COLUMNS = (
    "codec, compressed, stego_mode, raw_len, blob_len, ct_len, compress_ratio, bpp, "
    "change_rate, compress_time_s, total_time_s, enc_overlap_n, npcr_ps, uaci_ps, chi2_p, "
    "chi2_flagged, chi2_p_cover"
).split(", ")


@pytest.fixture(scope="module")
def tiny_dataset(tmp_path_factory):
    root = tmp_path_factory.mktemp("linnaeus_tiny")
    rng = np.random.default_rng(0)
    y, x = np.mgrid[0:96, 0:96]
    for split in ("train", "test"):
        for cls in ("berry", "bird"):
            d = root / split / cls
            d.mkdir(parents=True)
            for i in range(2):
                base = ((x * (i + 2) + y * 3) % 256).astype(np.uint8)
                img = np.dstack([base, np.flipud(base), rng.integers(0, 256, (96, 96), dtype=np.uint8)])
                cv2.imencode(".jpg", img)[1].tofile(d / f"{i}_256.jpg")
    return root


def _base_columns() -> list[str]:
    official = PROJECT_ROOT / "results" / "benchmark_results.csv"
    if official.is_file():
        return list(pd.read_csv(official, nrows=1).columns)
    return list(bench.BASE_COLUMNS)


def test_benchmark_fixed_secret(tiny_dataset, tmp_path):
    detailed, summary, manifest = bench.main(
        [
            "--data-dir", str(tiny_dataset), "--limit", "3", "--secret-size", "48", "48",
            "--codecs", "none", "png", "--modes", "replacement", "matching",
            "--cache-chaotic-mask", "--out-dir", str(tmp_path), "--quiet",
        ]
    )
    df = pd.read_csv(detailed)
    assert list(df.columns) == bench.ALL_COLUMNS
    assert set(_base_columns()) <= set(df.columns) and set(NEW_COLUMNS) <= set(df.columns)
    assert len(df) == 3 * 3 * 2 * 2  # covers x ciphers x codecs x modes
    assert df["exact_recovery"].all()
    assert set(df["codec"]) == {"none", "png"} and set(df["stego_mode"]) == {"replacement", "matching"}
    assert (df.loc[df.codec == "png", "compressed"]).all()
    # cached npcr_ps/uaci_ps: identical for every cover of one (cipher, codec)
    assert df.groupby(["cipher", "codec"])["npcr_ps"].nunique().eq(1).all()

    s = pd.read_csv(summary)
    assert summary.name == "improvements_summary_table2.csv"
    assert list(s[["cipher", "codec", "stego_mode"]].itertuples(index=False, name=None))[:4] == [
        ("3des", "none", "replacement"),
        ("3des", "none", "matching"),
        ("3des", "png", "replacement"),
        ("3des", "png", "matching"),
    ]
    assert (s["n_images"] == 3).all() and (s["exact_recovery_rate"] == 1.0).all()
    for col in ("chi2_flagged_rate", "avg_compress_ratio", "avg_bpp"):
        assert col in s.columns

    m = json.loads(manifest.read_text(encoding="utf-8"))
    assert manifest.name == "improvements_manifest.json"
    assert m["command"]["script"] == "scripts.run_improvements_benchmark"
    assert "--limit" in m["command"]["args"]
    assert m["extra"]["n_rows"] == len(df) and m["extra"]["plaintext_sensitivity_cached"] is True
    assert set(m["files"]) == {str(detailed.as_posix()), str(summary.as_posix())}


def test_benchmark_dataset_secret_mode(tiny_dataset, tmp_path):
    detailed, _, manifest = bench.main(
        [
            "--data-dir", str(tiny_dataset), "--limit", "3", "--secret-size", "32", "40",
            "--ciphers", "aes", "--codecs", "zlib", "--modes", "replacement",
            "--secret-mode", "dataset", "--out-dir", str(tmp_path), "--csv-name", "c.csv", "--quiet",
        ]
    )
    df = pd.read_csv(detailed)
    assert len(df) == 3 and df["exact_recovery"].all()
    assert (df["secret_h"] == 32).all() and (df["secret_w"] == 40).all()
    # secret of cover i is dataset image (i + 1) mod N: never the cover itself here
    assert df["secret_name"].tolist() == ["1_256.jpg", "0_256.jpg", "1_256.jpg"]
    assert (df["secret_name"] != df["image_name"]).all()
    assert json.loads(manifest.read_text(encoding="utf-8"))["extra"]["plaintext_sensitivity_cached"] is False
    assert manifest.name == "c_manifest.json"


def test_benchmark_rejects_dataset_mode_without_size(tiny_dataset, tmp_path):
    with pytest.raises(ValueError):
        bench.main(
            ["--data-dir", str(tiny_dataset), "--limit", "1", "--secret-mode", "dataset",
             "--out-dir", str(tmp_path), "--quiet", "--ciphers", "aes", "--codecs", "none",
             "--modes", "replacement"]
        )


def test_single_script_outputs(tmp_path):
    out = single.main(
        [
            "--secret-size", "40", "48", "--ciphers", "aes", "--codecs", "none", "lzma",
            "--out-dir", str(tmp_path), "--quiet",
        ]
    )
    df = pd.read_csv(out / "improvements_single.csv")
    assert len(df) == 1 * 2 * 2 and df["exact_recovery"].all()
    for name in ("cover.png", "secret.png", "fig_none_grid.png", "fig_lzma_grid.png",
                 "aes_lzma_encrypted.png", "aes_none_matching_stego.png",
                 "improvements_single_manifest.json"):
        assert (out / name).is_file(), name
    enc = cv2.imdecode(np.fromfile(out / "aes_lzma_encrypted.png", np.uint8), cv2.IMREAD_UNCHANGED)
    ct_len = int(df[(df.cipher == "aes") & (df.codec == "lzma")]["ct_len"].iloc[0])
    assert enc.shape == (-(-ct_len // 48), 48)  # (ceil(ct_len / W), W) display view


def test_manifest_name():
    assert bench.manifest_name("improvements_results.csv") == "improvements_manifest.json"
    assert bench.manifest_name("run_a.csv") == "run_a_manifest.json"


# ======================================================================================
# I5 stratified subset: --stride (run_improvements_benchmark) + scripts/run_baseline_subset
# ======================================================================================
from pathlib import Path  # noqa: E402

from scripts import run_baseline_subset as baseline  # noqa: E402
from scripts import run_benchmark as core_bench  # noqa: E402

LINNAEUS_CLASSES = ("berry", "bird", "dog", "flower", "other")
#: deterministic columns of benchmark_results.csv (everything but the timing)
DETERMINISTIC = [
    "image_index", "split", "class_name", "image_name", "cipher", "secret_h", "secret_w",
    "cover_used_h", "cover_used_w", "num_lsb", "was_scaled_up", "exact_recovery", "mse", "psnr",
    "ssim", "npcr_enc", "uaci_enc", "corr_enc", "entropy_enc", "npcr_stego", "uaci_stego",
    "corr_stego", "entropy_stego",
]


def _linnaeus_like_entries() -> list[tuple[str, str, Path]]:
    """Same order as discover_dataset_images on Linnaeus 5: train (5 x 1200), test (5 x 400)."""
    out = []
    for split, n in (("train", 1200), ("test", 400)):
        for cls in LINNAEUS_CLASSES:
            out += [(split, cls, Path(split, cls, f"{i}_256.jpg")) for i in range(n)]
    return out


def _assert_same_deterministic(a: pd.DataFrame, b: pd.DataFrame) -> None:
    a = a[DETERMINISTIC].sort_values(["image_index", "cipher"]).reset_index(drop=True)
    b = b[DETERMINISTIC].sort_values(["image_index", "cipher"]).reset_index(drop=True)
    assert len(a) == len(b) and len(a) > 0
    for col in DETERMINISTIC:
        if pd.api.types.is_float_dtype(a[col]):
            assert np.allclose(a[col], b[col], rtol=0.0, atol=1e-12, equal_nan=True), col
        else:
            assert a[col].tolist() == b[col].tolist(), col


def test_select_entries_stride8_is_stratified_1000():
    entries = _linnaeus_like_entries()
    assert len(entries) == 8000
    strided, selected = bench.select_entries(entries, stride=8)
    assert selected == strided and len(selected) == 1000
    assert [e[0] for e in selected] == list(range(0, 8000, 8))  # original indices 0..7992
    counts = pd.Series([(s, c) for _, s, c, _ in selected]).value_counts()
    for cls in LINNAEUS_CLASSES:
        assert counts[("train", cls)] == 150 and counts[("test", cls)] == 50
    # --limit is applied AFTER the stride; the secret pool (strided) is not truncated
    strided, selected = bench.select_entries(entries, stride=8, limit=3)
    assert [e[0] for e in selected] == [0, 8, 16] and len(strided) == 1000
    assert bench.select_entries(entries)[1][5][0] == 5  # stride 1 = unchanged order
    for bad in (0, -2):
        with pytest.raises(ValueError):
            bench.select_entries(entries, stride=bad)
    with pytest.raises(ValueError):
        bench.select_entries(entries, stride=8, limit=0)


def test_benchmark_stride_keeps_original_index(tiny_dataset, tmp_path):
    detailed, summary, manifest = bench.main(
        [
            "--data-dir", str(tiny_dataset), "--stride", "2", "--secret-size", "32", "40",
            "--ciphers", "aes", "--codecs", "png", "--modes", "replacement",
            "--secret-mode", "dataset", "--out-dir", str(tmp_path), "--quiet",
        ]
    )
    df = pd.read_csv(detailed)
    assert df["image_index"].tolist() == [0, 2, 4, 6] and df["exact_recovery"].all()
    # one image per (split, class) of the tiny dataset
    assert sorted(zip(df["split"], df["class_name"])) == [
        ("test", "berry"), ("test", "bird"), ("train", "berry"), ("train", "bird")]
    # secret of sample pos = strided[(pos + 1) % len(strided)] -> the next selected image
    assert df["secret_name"].tolist() == df["image_name"].tolist()[1:] + df["image_name"].tolist()[:1]
    assert pd.read_csv(summary)["n_images"].tolist() == [4]
    extra = json.loads(manifest.read_text(encoding="utf-8"))["extra"]
    assert extra["stride"] == 2 and extra["image_index_first_last"] == [0, 6]

    detailed, _, _ = bench.main(
        [
            "--data-dir", str(tiny_dataset), "--stride", "2", "--limit", "3", "--secret-size", "32", "40",
            "--ciphers", "aes", "--codecs", "none", "--modes", "matching",
            "--out-dir", str(tmp_path / "lim"), "--quiet",
        ]
    )
    assert pd.read_csv(detailed)["image_index"].tolist() == [0, 2, 4]
    with pytest.raises(ValueError):
        bench.main(["--data-dir", str(tiny_dataset), "--stride", "0", "--out-dir", str(tmp_path), "--quiet"])


def test_baseline_subset_matches_run_benchmark_rows(tiny_dataset, tmp_path):
    """Same deterministic rows as the core scripts.run_benchmark at the same image_index."""
    detailed, summary, manifest = baseline.main(
        [
            "--data-dir", str(tiny_dataset), "--stride", "2", "--secret-size", "40", "48",
            "--cache-chaotic-mask", "--out-dir", str(tmp_path / "sub"), "--quiet",
        ]
    )
    df = pd.read_csv(detailed)
    assert detailed.name == "benchmark_results.csv" and summary.name == "benchmark_summary_table2.csv"
    assert manifest.name == "benchmark_manifest.json"
    assert list(df.columns) == DETERMINISTIC[:15] + ["enc_time_s"] + DETERMINISTIC[15:]  # = official
    assert sorted(df["image_index"].unique()) == [0, 2, 4, 6] and len(df) == 4 * 3
    assert df["exact_recovery"].all()
    s = pd.read_csv(summary)
    assert s["cipher"].tolist() == ["3des", "aes", "chaotic"] and (s["n_images"] == 4).all()
    m = json.loads(manifest.read_text(encoding="utf-8"))
    assert m["command"]["script"] == "scripts.run_baseline_subset"
    assert m["extra"]["stride"] == 2 and m["extra"]["n_cover_images"] == 4
    assert m["extra"]["images_per_split_class"] == {
        "test/berry": 1, "test/bird": 1, "train/berry": 1, "train/bird": 1}

    full_csv, _ = core_bench.main(
        ["--data-dir", str(tiny_dataset), "--secret-size", "40", "48",
         "--out-dir", str(tmp_path / "full"), "--quiet"]
    )
    full = pd.read_csv(full_csv)
    _assert_same_deterministic(df, full[full["image_index"] % 2 == 0])

    with pytest.raises(ValueError):
        baseline.main(["--data-dir", str(tiny_dataset), "--stride", "-1", "--out-dir", str(tmp_path), "--quiet"])


def test_baseline_subset_stride400_matches_official_csv(tmp_path):
    """--stride 400 on the real Linnaeus 5: 20 images (5 classes x (3 train + 1 test)), every
    deterministic value identical to the matching row of results/benchmark_results.csv."""
    from src.config import load_config

    cfg = load_config()
    official = PROJECT_ROOT / "results" / "benchmark_results.csv"
    if not (Path(cfg["paths"]["data_dir"]) / "train").is_dir() or not official.is_file():
        pytest.skip("Linnaeus 5 dataset or official benchmark CSV not present")
    detailed, _, _ = baseline.main(
        ["--stride", "400", "--secret-size", "156", "156", "--cache-chaotic-mask",
         "--out-dir", str(tmp_path), "--quiet"]
    )
    df = pd.read_csv(detailed)
    idx = sorted(df["image_index"].unique())
    assert idx == list(range(0, 8000, 400))
    per = df.drop_duplicates("image_index").groupby(["split", "class_name"]).size()
    for cls in LINNAEUS_CLASSES:
        assert per[("train", cls)] == 3 and per[("test", cls)] == 1
    ref = pd.read_csv(official)
    _assert_same_deterministic(df, ref[ref["image_index"].isin(idx)])
