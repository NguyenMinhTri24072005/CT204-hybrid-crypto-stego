"""Phase 8 / stage PF: run_ablation, secret provenance and ablation tables (R-P8-FB-1, 2, 4)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from scripts.paper import build_ablation_tables as bat
from scripts.paper import check_regression, run_ablation, secret_provenance
from evaluation.config import PROJECT_ROOT, load_paper_config

SAMPLE_COVER = PROJECT_ROOT / "data" / "sample" / "cover.jpg"
MATLAB_COINS = PROJECT_ROOT / "data" / "sample" / "secret_matlab_coins.png"
PROTECTED = [
    PROJECT_ROOT / "configs" / "default.yaml",
    PROJECT_ROOT / "configs" / "improvements.yaml",
    PROJECT_ROOT / "data" / "sample" / "secret.png",
]
DATASET = PROJECT_ROOT / "data" / "linnaeus5"

pytestmark = pytest.mark.skipif(
    not (SAMPLE_COVER.is_file() and MATLAB_COINS.is_file()), reason="sample cover / MATLAB coins missing"
)


def _digests(paths):
    return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths if p.is_file()}


def _files(root: Path) -> set[str]:
    return {str(p.relative_to(root)).replace("\\", "/") for p in root.rglob("*") if p.is_file()}


@pytest.fixture(scope="module")
def sample_run(tmp_path_factory):
    out = tmp_path_factory.mktemp("abl")
    before = _digests(PROTECTED)
    argv = ["--run-name", "T", "--cover", str(SAMPLE_COVER), "--secret-size", "64", "64",
            "--ciphers", "aes", "chaotic", "--cache-chaotic-mask", "--quiet", "--out-dir", str(out)]
    csv, summary, manifest = run_ablation.main(argv)
    return out, csv, summary, manifest, before


# ------------------------------------------------------------------------------ R-P8-FB-2
def test_run_writes_only_into_out_dir_and_keeps_old_files(sample_run):
    out, csv, summary, manifest, before = sample_run
    assert _files(out) == {"ablation_results.csv", "ablation_summary.csv", "ablation_manifest.json"}
    assert _digests(PROTECTED) == before


def test_run_rows_columns_and_provenance(sample_run):
    out, csv, summary, manifest, _ = sample_run
    df = pd.read_csv(csv)
    assert len(df) == 2 * 2 * 2  # 2 ciphers x {none, png} x {replacement, matching}
    assert list(df.columns) == run_ablation.ABLATION_COLUMNS
    assert df["exact_recovery"].all()
    assert (df["secret_h"] == 64).all() and (df["secret_w"] == 64).all()
    assert df[["kl_hist", "embed_eff", "psnr_orig", "rs_phat", "ws_phat", "spa_phat"]].notna().all().all()
    m = json.loads(Path(manifest).read_text(encoding="utf-8"))
    sec = m["extra"]["secret"]
    assert sec["file_shape"] == [246, 300] and sec["used_shape"] == [64, 64] and sec["resized"]
    assert sec["file_sha256"] == hashlib.sha256(MATLAB_COINS.read_bytes()).hexdigest()
    assert set(pd.read_csv(summary)["cell"]) == {"TH", "+C1", "+C2", "+C1+C2"}


def test_partial_resume_keeps_only_complete_covers(tmp_path):
    cols = run_ablation.ABLATION_COLUMNS
    rows = []
    for idx, n in ((0, 4), (8, 2)):  # cover 0 complete, cover 8 interrupted
        for j in range(n):
            r = dict.fromkeys(cols, 0)
            r.update(image_index=idx, cipher="aes", codec=["none", "png"][j // 2],
                     stego_mode=["replacement", "matching"][j % 2])
            rows.append(r)
    partial = tmp_path / "p.csv"
    pd.DataFrame(rows, columns=cols).to_csv(partial, index=False)
    df, done = run_ablation._load_partial(partial, expected_per_cover=4)
    assert done == {0} and len(df) == 4
    assert len(pd.read_csv(partial)) == 4  # incomplete cover dropped from the file


def test_resume_refuses_other_configuration(tmp_path):
    (tmp_path / "ablation_results.partial.csv").write_text("image_index\n", encoding="utf-8")
    (tmp_path / "run_state.json").write_text(json.dumps({"params": {"run_name": "other"}}), encoding="utf-8")
    with pytest.raises(SystemExit):
        run_ablation.main(["--run-name", "T", "--cover", str(SAMPLE_COVER), "--secret-size", "32", "32",
                           "--ciphers", "aes", "--quiet", "--out-dir", str(tmp_path)])


def test_secret_provenance(tmp_path):
    out = secret_provenance.main(["--out", str(tmp_path / "prov.json")])
    doc = json.loads(out.read_text(encoding="utf-8"))
    mat = doc["images"]["matlab"]
    assert mat["shape"] == [246, 300]
    assert mat["scenario_A"]["none"]["ciphers"]["aes"]["scaled_up"] is True  # R2
    assert mat["scenario_A"]["png"]["compress_ratio"] > 1.5
    assert mat["scenario_B"]["size"] == list(load_paper_config()["feedback"]["scenario_b_size"])
    assert doc["matlab_vs_old"]["mean_abs_diff"] > 10  # the old secret is a different image


# ------------------------------------------------------------------------------ R-P8-FB-4
def _synthetic(df: pd.DataFrame, n: int = 12) -> pd.DataFrame:
    rng = np.random.default_rng(0)
    parts = []
    for i in range(n):
        d = df.copy()
        d["image_index"] = i * 8
        for col in ("mse", "psnr", "ssim", "enc_time_s", "kl_hist", "rs_phat", "ws_phat", "spa_phat",
                    "rs_phat_cover", "spa_phat_cover", "ws_phat_cover", "chi2_p_cover_orig"):
            d[col] = d[col] + rng.normal(0, 0.01, len(d))
        parts.append(d)
    return pd.concat(parts, ignore_index=True)


def test_ablation_long_table_complete(sample_run):
    _, csv, *_ = sample_run
    df = _synthetic(pd.read_csv(csv))
    pcfg = load_paper_config()
    long = bat.build_long_table(df, tag="T", run_name="T", n_boot=200, n_boot_auc=50, level=0.95,
                                seed=1, rel_tol=0.01, detection={**pcfg["detection"], "n_splits": 3})
    cells = ["BB", "TH", "+C1", "+C2", "+C1+C2"]
    for cipher in ("aes", "chaotic"):
        sub = long[long["cipher"] == cipher]
        assert set(sub["metric"]) == {m.key for m in bat.METRICS}
        assert len(sub) == len(bat.METRICS) * len(cells)
        mean_rows = sub[sub["metric"].isin([m.key for m in bat.METRICS if m.kind == "mean"])
                        & sub["cell"].isin(cells[1:])]
        assert mean_rows[["n", "estimate", "ci_lo", "ci_hi"]].notna().all().all()
        imp = mean_rows[mean_rows["cell"] != "TH"]
        assert imp["diff_vs_th"].notna().all()
        assert imp["p_holm"].notna().all()
        th2 = sub[(sub["cell"] == "TH") & (sub["group"] == "table2") & (sub["metric"] != "enc_time_s")]
        assert th2["match"].isin(["Khớp", "Sát", "Lệch"]).all()
        bb = sub[(sub["cell"] == "BB") & (sub["group"] == "table2")]
        assert bb["paper_value"].notna().all()
        det = sub[(sub["group"] == "detect") & (sub["cell"] != "BB")]
        assert det["estimate"].notna().all()
    tex = bat.render_tex(long, "aes", tag="T", n_covers=12)
    assert tex.count("\\\\") > len(bat.METRICS) and "\\toprule" in tex and "\\bottomrule" in tex
    # regenerating from the same CSV gives identical text
    assert tex == bat.render_tex(long, "aes", tag="T", n_covers=12)


def test_ablation_single_image_scenario(sample_run, tmp_path):
    out, *_ = sample_run
    long = bat.main(["--run-dir", str(out), "--tag", "A", "--out-dir", str(tmp_path), "--n-boot", "50"])
    th = long[(long["cell"] == "TH") & (long["metric"] == "psnr")]
    assert th["note"].str.contains("minh họa").all()
    assert (tmp_path / "ablation_A.csv").is_file()
    assert (tmp_path / "tables" / "ablation_A_aes.tex").is_file()


# ------------------------------------------------------------------------------ R-P8-FB-1
@pytest.mark.slow
@pytest.mark.skipif(not DATASET.is_dir(), reason="Linnaeus 5 not available")
def test_regression_against_phase5_and_phase7(tmp_path):
    refs = [r for r in check_regression.REFERENCES if r[2].is_file()]
    if not refs:
        pytest.skip("Phase 5/7 result CSVs not available")
    csv, _, _ = run_ablation.main([
        "--run-name", "R", "--secret", "data/sample/secret.png", "--secret-size", "156", "156",
        "--stride", "400", "--limit", "3", "--cache-chaotic-mask", "--quiet", "--out-dir", str(tmp_path),
    ])
    report = check_regression.compare(csv, refs)
    assert (report["n"] > 0).all()
    assert int(report["mismatches"].sum()) == 0, report[report["mismatches"] > 0]


@pytest.mark.slow
@pytest.mark.skipif(not DATASET.is_dir(), reason="Linnaeus 5 not available")
def test_workers_give_identical_results(tmp_path):
    """--workers N changes only the time columns (CPU contention), never the results."""
    common = ["--run-name", "W", "--secret-size", "64", "64", "--ciphers", "aes", "chaotic",
              "--stride", "800", "--limit", "4", "--cache-chaotic-mask", "--quiet"]
    a, _, _ = run_ablation.main(common + ["--workers", "1", "--out-dir", str(tmp_path / "w1")])
    b, _, _ = run_ablation.main(common + ["--workers", "2", "--out-dir", str(tmp_path / "w2")])
    da, db = pd.read_csv(a), pd.read_csv(b)
    cols = [c for c in da.columns if c not in {"enc_time_s", "compress_time_s", "total_time_s"}]
    assert len(da) == 4 * 2 * 2 * 2
    pd.testing.assert_frame_equal(da[cols], db[cols])
