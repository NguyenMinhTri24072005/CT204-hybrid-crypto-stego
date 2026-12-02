"""Phase 7 / I0 tests: scripts/make_manifest.py (reproducibility manifest)."""

from __future__ import annotations

import json

from scripts import make_manifest


def test_manifest_contents(tmp_path):
    result_file = tmp_path / "r.csv"
    result_file.write_text("a,b\n1,2\n", encoding="utf-8")
    out = make_manifest.main(
        [
            "--out",
            str(tmp_path / "sub" / "m.json"),
            "--files",
            str(result_file),
            "--note",
            "unit test",
            "--",
            "--secret-size",
            "156",
            "156",
            "--cache-chaotic-mask",
        ]
    )
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["manifest_version"] == 1
    assert data["command"]["script"] == "scripts.run_benchmark"
    assert data["command"]["args"] == ["--secret-size", "156", "156", "--cache-chaotic-mask"]
    assert "-m scripts.run_benchmark --secret-size 156 156" in data["command"]["cmdline"]
    assert set(data["git"]) >= {"commit", "dirty", "tags"}
    assert "default.yaml" in data["configs"]
    assert data["configs"]["default.yaml"]["content"]["crypto"]["key_seed"] == 2025
    assert len(data["configs"]["default.yaml"]["sha256"]) == 64
    for key in ("python", "numpy", "numba", "opencv", "scikit-image", "pycryptodome"):
        assert key in data["libraries"]
    assert data["libraries"]["numpy"]
    assert data["machine"]["cpu"] and data["machine"]["os"]
    assert data["created_utc"].endswith("+00:00")
    (fp,) = data["files"].values()
    assert fp["bytes"] == result_file.stat().st_size and len(fp["sha256"]) == 64
    assert data["extra"] == {"note": "unit test"}


def test_manifest_without_script_args(tmp_path):
    m = make_manifest.build_manifest([], script="scripts.run_single")
    assert m["command"]["args"] == [] and m["command"]["script"] == "scripts.run_single"
    path = make_manifest.write_manifest(tmp_path / "m.json", m)
    assert json.loads(path.read_text(encoding="utf-8"))["command"]["script"] == "scripts.run_single"
