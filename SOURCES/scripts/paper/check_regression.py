"""R-P8-FB-1: an ablation CSV made with the OLD secret must equal the Phase 5/7 CSVs.

Run ``run_ablation`` with ``--secret data/sample/secret.png --secret-size 156 156`` on a
subset whose image indices are multiples of 8 (e.g. ``--stride 400``), then::

    .\\.venv\\Scripts\\python.exe -m scripts.paper.check_regression <ablation_results.csv>

Reference rows (read-only):

* ``none + replacement``  -> ``results/benchmark_results.csv`` (Phase 5, 3 ciphers)
* ``png + replacement``   -> ``results/improvements/improvements_results.csv`` (run A, stride 8)
* ``png + matching``      -> ``results/improvements/full8000_png_matching_results.csv``
* ``none + matching``     -> ``results/improvements/runB_matching_2x2_results.csv`` (AES only)

Every shared column except timings must be equal: exact for integers/booleans/strings,
``|a - b| <= 1e-9`` (relative to max(1, |b|)) for floats. Exit code 1 on any mismatch.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from evaluation.config import PROJECT_ROOT

TIMING_COLUMNS = {"enc_time_s", "compress_time_s", "total_time_s"}
KEYS = ["image_index", "cipher", "codec", "stego_mode"]

REFERENCES: list[tuple[str, str, Path]] = [
    ("none", "replacement", PROJECT_ROOT / "results" / "benchmark_results.csv"),
    ("png", "replacement", PROJECT_ROOT / "results" / "improvements" / "improvements_results.csv"),
    ("png", "matching", PROJECT_ROOT / "results" / "improvements" / "full8000_png_matching_results.csv"),
    ("none", "matching", PROJECT_ROOT / "results" / "improvements" / "runB_matching_2x2_results.csv"),
]


def _equal(a: pd.Series, b: pd.Series, tol: float) -> np.ndarray:
    if pd.api.types.is_float_dtype(a) or pd.api.types.is_float_dtype(b):
        x = pd.to_numeric(a, errors="coerce").to_numpy(dtype=float)
        y = pd.to_numeric(b, errors="coerce").to_numpy(dtype=float)
        both_nan = np.isnan(x) & np.isnan(y)
        same_inf = np.isinf(x) & np.isinf(y) & (np.sign(x) == np.sign(y))
        with np.errstate(invalid="ignore"):
            close = np.abs(x - y) <= tol * np.maximum(1.0, np.abs(y))
        return both_nan | same_inf | close
    return (a.astype(str).str.lower().to_numpy() == b.astype(str).str.lower().to_numpy())


def compare(ablation_csv: Path, references=REFERENCES, *, tol: float = 1e-9) -> pd.DataFrame:
    """One row per (reference, column) with the number of compared and mismatching cells."""
    ab = pd.read_csv(ablation_csv)
    out = []
    for codec, mode, ref_path in references:
        if not Path(ref_path).is_file():
            out.append({"reference": Path(ref_path).name, "cell": f"{codec}+{mode}", "column": "<missing file>",
                        "n": 0, "mismatches": 0})
            continue
        ref = pd.read_csv(ref_path)
        if "codec" not in ref.columns:
            ref = ref.assign(codec="none", stego_mode="replacement")
        sub = ab[(ab["codec"] == codec) & (ab["stego_mode"] == mode)]
        merged = sub.merge(ref, on=KEYS, how="inner", suffixes=("", "__ref"))
        shared = [c for c in ref.columns if c in sub.columns and c not in KEYS and c not in TIMING_COLUMNS]
        for col in shared:
            ok = _equal(merged[col], merged[f"{col}__ref"], tol) if len(merged) else np.array([], bool)
            out.append({"reference": Path(ref_path).name, "cell": f"{codec}+{mode}", "column": col,
                        "n": int(len(merged)), "mismatches": int((~ok).sum())})
    return pd.DataFrame(out)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="R-P8-FB-1 regression check against the Phase 5/7 CSVs.")
    p.add_argument("ablation_csv", type=Path)
    p.add_argument("--tol", type=float, default=1e-9)
    args = p.parse_args(list(sys.argv[1:] if argv is None else argv))
    report = compare(args.ablation_csv, tol=args.tol)
    per_ref = report.groupby(["reference", "cell"]).agg(rows=("n", "max"), columns=("column", "count"),
                                                         mismatches=("mismatches", "sum"))
    print(per_ref.to_string())
    bad = report[report["mismatches"] > 0]
    if not bad.empty:
        print("\nMismatching columns:\n" + bad.to_string(index=False))
    compared = int(report["n"].max()) if not report.empty else 0
    if compared == 0:
        print("\nNo overlapping rows: use image indices that are multiples of 8 (e.g. --stride 400).")
        return 1
    return 1 if not bad.empty else 0


if __name__ == "__main__":
    raise SystemExit(main())
