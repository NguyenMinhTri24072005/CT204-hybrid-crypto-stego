"""Phase 8 / stage PF: run_all_pf (plan, ETA, skip/resume rules), dataset_manifest, Colab notebook."""

from __future__ import annotations

import gzip
import json
import shutil
import zipfile
from pathlib import Path

import pytest

from evaluation.config import PROJECT_ROOT
from scripts.paper import build_ablation_tables as bat
from scripts.paper import dataset_manifest as dm
from scripts.paper import run_all_pf as runner

SAMPLE_COVER = PROJECT_ROOT / "data" / "sample" / "cover.jpg"


# ------------------------------------------------------------------------------ plan / ETA
def test_steps_are_the_twelve_pf_steps_with_worker_counts():
    steps = runner.build_steps(1, 8)
    assert [s.sid for s in steps] == [f"{i:02d}" for i in range(1, 13)]
    by_id = {s.sid: s for s in steps}
    assert by_id["03"].args[-2:] == ["--workers", "1"]
    assert by_id["08"].args[-2:] == ["--workers", "8"] and by_id["11"].args[-2:] == ["--workers", "8"]
    assert {s.sid for s in steps if s.kind == "ablation"} == {"03", "08", "11"}
    assert {s.sid for s in steps if s.kind == "tables"} == {"04", "10", "12"}
    for s in steps:
        assert all(not Path(o).is_absolute() for o in s.outputs)


def test_step_done_accepts_gzipped_results(tmp_path):
    step = next(s for s in runner.build_steps(1, 2) if s.sid == "03")
    assert not step.done(tmp_path)
    out = tmp_path / runner.FB_REL / "AB-B"
    out.mkdir(parents=True)
    (out / "ablation_results.partial.csv").write_text("x\n")  # half-done run is not "done"
    assert not step.done(tmp_path)
    (out / "ablation_results.csv.gz").write_bytes(gzip.compress(b"a\n1\n"))
    assert step.done(tmp_path)


def test_estimate_uses_measured_rates():
    steps = runner.build_steps(1, 4)
    rates = {"B_main": 0.06, "B_extra": 0.03, "A": 0.04}
    runner.estimate(steps, rates, t_tables=100.0)
    by_id = {s.sid: s for s in steps}
    runs = runner.N_COVERS * runner.CELLS
    assert by_id["03"].estimate_s == pytest.approx(runs * 0.06 + runner.STARTUP_S)
    assert by_id["08"].estimate_s == pytest.approx(runs * 0.03 + runner.STARTUP_S)
    assert by_id["11"].estimate_s == pytest.approx(runs * 0.04 + runner.STARTUP_S)
    assert by_id["04"].estimate_s == pytest.approx(100.0 + runner.STARTUP_S)
    assert all(s.estimate_s > 0 for s in steps)


def test_fmt_durations():
    assert runner._fmt(5) == "5s"
    assert runner._fmt(125) == "2m05s"
    assert runner._fmt(3 * 3600 + 7 * 60) == "3h07m"
    assert runner._fmt(-3) == "0s"


def test_table_seconds_is_positive_and_scales():
    from evaluation.config import load_paper_config

    pcfg = load_paper_config()
    pcfg["stats"] = {**pcfg["stats"], "bootstrap_n": 50, "bootstrap_n_auc": 10}
    assert runner.table_seconds(pcfg, n_covers=200) > 0


def test_dry_run_prints_plan_and_writes_only_a_log(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(runner, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(runner, "table_seconds", lambda pcfg, n_covers=runner.N_COVERS: 60.0)
    assert runner.main(["--dry", "--workers-extra", "2"]) == 0
    text = capsys.readouterr().out
    assert "TỔNG còn lại" in text and "[dry]" in text and "--workers 2" in text
    files = [p.relative_to(tmp_path).as_posix() for p in tmp_path.rglob("*") if p.is_file()]
    assert len(files) == 1 and files[0].startswith(f"{runner.FB_REL}/logs/run_all_pf_")


def test_missing_requirement_fails_step_without_running(tmp_path):
    step = next(s for s in runner.build_steps(1, 1) if s.sid == "04")
    assert runner.run_step(step, tmp_path) == 1


# ------------------------------------------------------------------------------ run_ablation
@pytest.mark.skipif(not SAMPLE_COVER.is_file(), reason="sample cover missing")
def test_manifest_has_steady_time_and_tables_read_gzip(tmp_path):
    from scripts.paper import run_ablation

    out = tmp_path / "run"
    csv, _, manifest = run_ablation.main([
        "--run-name", "G", "--cover", str(SAMPLE_COVER), "--secret-size", "32", "32",
        "--ciphers", "aes", "--codecs", "none", "--modes", "replacement", "--quiet", "--out-dir", str(out),
    ])
    extra = json.loads(Path(manifest).read_text(encoding="utf-8"))["extra"]
    assert "steady_seconds_per_run" in extra  # None for a one-cover run, a number otherwise
    with open(csv, "rb") as fi, gzip.open(out / "ablation_results.csv.gz", "wb") as fo:
        shutil.copyfileobj(fi, fo)
    Path(csv).unlink()
    long = bat.main(["--run-dir", str(out), "--tag", "G", "--out-dir", str(tmp_path / "t"), "--n-boot", "20"])
    assert not long.empty and (tmp_path / "t" / "ablation_G.csv").is_file()


# ------------------------------------------------------------------------------ dataset_manifest
def _fake_dataset(root: Path) -> None:
    for rel, payload in {"train/berry/1_256.jpg": b"a", "train/dog/2_256.jpg": b"b", "test/bird/3_256.jpg": b"c"}.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(payload)
    (root / ".gitkeep").write_text("")


def test_dataset_manifest_create_verify_pack(tmp_path):
    data = tmp_path / "linnaeus5"
    _fake_dataset(data)
    man = tmp_path / "m.json"
    assert dm.main(["create", "--data-dir", str(data), "--manifest", str(man)]) == 0
    doc = json.loads(man.read_text(encoding="utf-8"))
    assert doc["n_files"] == 3 and "train/berry/1_256.jpg" in doc["files"]
    assert dm.main(["verify", "--data-dir", str(data), "--manifest", str(man)]) == 0

    zpath = tmp_path / "d.zip"
    assert dm.main(["pack", "--data-dir", str(data), "--zip", str(zpath)]) == 0
    with zipfile.ZipFile(zpath) as zf:
        assert sorted(zf.namelist()) == sorted(doc["files"])
        zf.extractall(tmp_path / "copy")
    assert dm.verify(tmp_path / "copy", doc) == []

    (data / "train/dog/2_256.jpg").write_bytes(b"changed")
    (data / "test/bird/3_256.jpg").unlink()
    problems = dm.verify(data, doc)
    assert "different: train/dog/2_256.jpg" in problems and "missing: test/bird/3_256.jpg" in problems
    assert dm.main(["verify", "--data-dir", str(data), "--manifest", str(man)]) == 1


def test_committed_manifest_lists_8000_images():
    man = PROJECT_ROOT / "data" / "linnaeus5_manifest.json"
    if not man.is_file():
        pytest.skip("data/linnaeus5_manifest.json not present")
    doc = json.loads(man.read_text(encoding="utf-8"))
    assert doc["n_files"] == 8000 == len(doc["files"])


# ------------------------------------------------------------------------------ Colab notebook
def test_colab_notebook_uses_drive_for_data_and_results():
    nb = json.loads((PROJECT_ROOT / "notebooks" / "colab_run_pf.ipynb").read_text(encoding="utf-8"))
    code = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
    assert '"git", "clone"' in code  # source code from GitHub
    assert "scripts.paper.run_all_pf" in code and "dataset_manifest" in code
    assert "MyDrive/COMPUTER SCIENCE/NAM4_HK1_(2026-2027)/CT204_Information Security/Project" in code
    assert 'RESULTS_DRIVE = f"{DRIVE_SRC}/results/paper/feedback"' in code
    assert "sync_to_drive()" in code
    assert "GITHUB_TOKEN" not in code and "push" not in code  # results go to Drive, not git
    assert "@gmail" not in code
    assert all(not c.get("outputs") for c in nb["cells"] if c["cell_type"] == "code")
