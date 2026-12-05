"""Run every stage-PF benchmark in order, with a time estimate (ETA) per step and in total.

Works on Windows and Linux/Colab (``run_all_pf.bat`` just calls this file). From ``SOURCES/``::

    python -m scripts.paper.run_all_pf                 # pilot, plan with ETA, then run all
    python -m scripts.paper.run_all_pf --plan-only     # pilot + ETA table only
    python -m scripts.paper.run_all_pf --workers-main 8 --workers-extra 8   # e.g. Colab 8 vCPU

How the ETA is made
-------------------
1. **Pilot**: short ``run_ablation`` runs in a temporary folder (scenario B with the main and
   the extra worker counts, scenario A with the extra count) give the seconds per run *on
   this machine*; a micro-benchmark of the bootstrap / AUC gives the table-building time.
2. Each step's estimate = its number of runs × measured seconds per run (+ start-up).
3. After every step the estimates of the remaining steps of the same kind are rescaled by
   ``actual / estimated``, and the remaining total and expected finish time are printed.
   Inside long steps ``tqdm`` shows its own live ETA.

Steps whose output already exists are skipped, and ``run_ablation`` resumes a half-done run,
so re-running this command after an interruption continues where it stopped.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np

from evaluation.config import PROJECT_ROOT, load_paper_config

FB_REL = "results/paper/feedback"
N_COVERS = 8000
CELLS = 12  # 3 ciphers x {none, png} x {replacement, matching}
STARTUP_S = 8.0  # python start + imports + Numba JIT of one step (rough)
DEFAULT_S_RUN = {"B1": 0.063, "Bn": 0.045, "A_factor": 1.37}  # laptop i3-1005G1, if no pilot


def _fmt(seconds: float) -> str:
    seconds = max(0.0, float(seconds))
    h, rem = divmod(int(round(seconds)), 3600)
    m, s = divmod(rem, 60)
    return f"{h}h{m:02d}m" if h else (f"{m}m{s:02d}s" if m else f"{s}s")


def _now() -> datetime:
    try:
        from zoneinfo import ZoneInfo

        return datetime.now(ZoneInfo("Asia/Ho_Chi_Minh"))
    except Exception:  # pragma: no cover - zoneinfo/tzdata missing
        return datetime.now()


# ------------------------------------------------------------------------------ steps
@dataclass
class Step:
    sid: str
    title: str
    kind: str  # quick | ablation | tables
    module: str
    args: list[str]
    outputs: list[str]  # any existing -> step skipped (paths relative to SOURCES/)
    estimate_s: float = 0.0
    capture_to: str | None = None  # write stdout+stderr to this file (regression check)
    requires: list[str] = field(default_factory=list)  # one of them must exist before running

    def done(self, root: Path) -> bool:
        return any((root / o).exists() for o in self.outputs)


def _results(run: str) -> list[str]:
    return [f"{FB_REL}/{run}/ablation_results.csv", f"{FB_REL}/{run}/ablation_results.csv.gz"]


def build_steps(workers_main: int, workers_extra: int) -> list[Step]:
    fb = FB_REL
    return [
        Step("01", "secret_provenance", "quick", "scripts.paper.secret_provenance", [],
             [f"{fb}/secret_provenance.json"]),
        Step("02", "run_ablation AB-A1 (kịch bản A, ảnh phủ mẫu)", "quick", "scripts.paper.run_ablation",
             ["--run-name", "AB-A1", "--cover", "data/sample/cover.jpg", "--codecs", "none", "zlib", "lzma", "png",
              "--cache-chaotic-mask"], _results("AB-A1")),
        Step("03", f"run_ablation AB-B (kịch bản B, 8000 ảnh, {workers_main} tiến trình)", "ablation",
             "scripts.paper.run_ablation",
             ["--run-name", "AB-B", "--secret-size", "156", "156", "--cache-chaotic-mask",
              "--workers", str(workers_main)], _results("AB-B")),
        Step("04", "build_ablation_tables B", "tables", "scripts.paper.build_ablation_tables",
             ["--run-dir", f"{fb}/AB-B", "--tag", "B"], [f"{fb}/ablation_B.csv"], requires=_results("AB-B")),
        Step("05", "build_ablation_tables A", "quick", "scripts.paper.build_ablation_tables",
             ["--run-dir", f"{fb}/AB-A1", "--tag", "A"], [f"{fb}/ablation_A.csv"], requires=_results("AB-A1")),
        Step("06", "run_improvements_single coins MATLAB, kịch bản A (hình)", "quick",
             "scripts.run_improvements_single",
             ["--secret", "data/sample/secret_matlab_coins.png", "--cache-chaotic-mask", "--out-dir",
              f"{fb}/single_A"], [f"{fb}/single_A"]),
        Step("07", "run_improvements_single coins MATLAB, kịch bản B (hình)", "quick",
             "scripts.run_improvements_single",
             ["--secret", "data/sample/secret_matlab_coins.png", "--secret-size", "156", "156",
              "--cache-chaotic-mask", "--out-dir", f"{fb}/single_B"], [f"{fb}/single_B"]),
        Step("08", f"run_ablation AB-Bold (ảnh coins cũ, 8000 ảnh, {workers_extra} tiến trình)", "ablation",
             "scripts.paper.run_ablation",
             ["--run-name", "AB-Bold", "--secret", "data/sample/secret.png", "--secret-size", "156", "156",
              "--cache-chaotic-mask", "--workers", str(workers_extra)], _results("AB-Bold")),
        Step("09", "check_regression AB-Bold so với CSV Phase 5/7", "quick", "scripts.paper.check_regression",
             [f"{fb}/AB-Bold/ablation_results.csv"], [f"{fb}/AB-Bold/regression_check.txt"],
             capture_to=f"{fb}/AB-Bold/regression_check.txt",
             requires=[f"{fb}/AB-Bold/ablation_results.csv"]),
        Step("10", "build_ablation_tables Bold", "tables", "scripts.paper.build_ablation_tables",
             ["--run-dir", f"{fb}/AB-Bold", "--tag", "Bold"], [f"{fb}/ablation_Bold.csv"],
             requires=_results("AB-Bold")),
        Step("11", f"run_ablation AB-A8000 (kịch bản A, 8000 ảnh, {workers_extra} tiến trình)", "ablation",
             "scripts.paper.run_ablation",
             ["--run-name", "AB-A8000", "--cache-chaotic-mask", "--workers", str(workers_extra)],
             _results("AB-A8000")),
        Step("12", "build_ablation_tables A8000", "tables", "scripts.paper.build_ablation_tables",
             ["--run-dir", f"{fb}/AB-A8000", "--tag", "A8000"], [f"{fb}/ablation_A8000.csv"],
             requires=_results("AB-A8000")),
    ]


# ------------------------------------------------------------------------------ pilot
def _pilot_run(workers: int, covers: int, scenario: str, root: Path) -> float:
    """Steady-state seconds per run of a short run_ablation (start-up excluded; it is added
    once per step as ``STARTUP_S``)."""
    out = Path(tempfile.mkdtemp(prefix="pf_pilot_"))
    try:
        args = [sys.executable, "-m", "scripts.paper.run_ablation", "--run-name", "pilot",
                "--stride", str(max(1, N_COVERS // covers)), "--limit", str(covers),
                "--cache-chaotic-mask", "--quiet", "--no-resume", "--workers", str(workers),
                "--out-dir", str(out)]
        if scenario == "B":
            args += ["--secret-size", "156", "156"]
        t0 = time.perf_counter()
        subprocess.run(args, cwd=root, check=True, env=_env())
        wall = time.perf_counter() - t0
        man = json.loads((out / "ablation_manifest.json").read_text(encoding="utf-8"))
        steady = man.get("extra", {}).get("steady_seconds_per_run")
        return float(steady) if steady else wall / (covers * CELLS)
    finally:
        shutil.rmtree(out, ignore_errors=True)


def table_seconds(pcfg: dict, n_covers: int = N_COVERS) -> float:
    """Micro-benchmark of build_ablation_tables on this machine for ``n_covers`` covers."""
    from evaluation.protocol import auc_score
    from evaluation.stats import bootstrap_ci
    from scripts.paper.build_ablation_tables import METRICS

    st = pcfg["stats"]
    x = np.random.default_rng(0).normal(size=n_covers)
    t0 = time.perf_counter()
    bootstrap_ci(x, n_boot=int(st["bootstrap_n"]), seed=1)
    t_boot = time.perf_counter() - t0
    t0 = time.perf_counter()
    for _ in range(20):
        auc_score(x, x + 0.1)
    t_auc = (time.perf_counter() - t0) / 20
    n_mean = sum(1 for m in METRICS if m.kind == "mean")
    n_auc = sum(1 for m in METRICS if m.kind == "auc")
    boots = 3 * n_mean * 7  # 3 ciphers x metrics x (4 cells + 3 differences)
    aucs = 3 * n_auc * 4 * int(st["bootstrap_n_auc"])
    return boots * t_boot + aucs * t_auc + 20.0


def estimate(steps: list[Step], rates: dict[str, float], t_tables: float) -> None:
    for s in steps:
        if s.kind == "tables":
            s.estimate_s = t_tables + STARTUP_S
        elif s.kind == "ablation":
            key = "A" if s.sid == "11" else ("B_main" if s.sid == "03" else "B_extra")
            s.estimate_s = N_COVERS * CELLS * rates[key] + STARTUP_S
        else:
            s.estimate_s = 15.0 if s.sid not in ("09",) else 30.0


# ------------------------------------------------------------------------------ run
def _env() -> dict[str, str]:
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def print_plan(steps: list[Step], root: Path, log) -> float:
    todo = [s for s in steps if not s.done(root)]
    total = sum(s.estimate_s for s in todo)
    log("")
    log(f"{'Bước':5} {'Ước tính':>9}  Việc")
    for s in steps:
        mark = "đã có  " if s.done(root) else _fmt(s.estimate_s).rjust(7)
        log(f"{s.sid:5} {mark:>9}  {s.title}")
    end = _now() + timedelta(seconds=total)
    log(f"TỔNG còn lại ≈ {_fmt(total)}  ->  dự kiến xong lúc {end:%H:%M %d/%m} (giờ Việt Nam)")
    log("")
    return total


def run_step(step: Step, root: Path) -> int:
    cmd = [sys.executable, "-m", step.module, *step.args]
    if step.requires and not any((root / r).exists() for r in step.requires):
        print(f"  !!! thiếu {step.requires[0]} (bước trước chưa xong)")
        return 1
    if step.capture_to:
        res = subprocess.run(cmd, cwd=root, env=_env(), capture_output=True, text=True, encoding="utf-8")
        text = (res.stdout or "") + (res.stderr or "")
        (root / step.capture_to).write_text(text, encoding="utf-8")
        print(text)
        return res.returncode
    return subprocess.run(cmd, cwd=root, env=_env()).returncode


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Run all stage-PF benchmarks with ETA.")
    p.add_argument("--workers-main", type=int, default=1,
                   help="Processes for AB-B (default 1: clean encryption/compression times).")
    p.add_argument("--workers-extra", type=int, default=os.cpu_count() or 1,
                   help="Processes for AB-Bold and AB-A8000 (default: all logical CPUs).")
    p.add_argument("--plan-only", action="store_true", help="Pilot + ETA table, then exit.")
    p.add_argument("--skip-pilot", action="store_true", help="Use default laptop rates instead of a pilot.")
    p.add_argument("--pilot-covers", type=int, default=None, help="Covers per pilot run (default 12 x workers, >= 48).")
    p.add_argument("--dry", action="store_true", help="Print the commands only (implies --skip-pilot).")
    args = p.parse_args(list(sys.argv[1:] if argv is None else argv))
    for stream in (sys.stdout, sys.stderr):  # Vietnamese text on a cp1252 Windows console
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    root = PROJECT_ROOT
    pcfg = load_paper_config()
    (root / FB_REL / "logs").mkdir(parents=True, exist_ok=True)
    log_path = root / FB_REL / "logs" / f"run_all_pf_{_now():%Y%m%d_%H%M%S}.log"

    def log(msg: str) -> None:
        print(msg, flush=True)
        with open(log_path, "a", encoding="utf-8") as fh:
            fh.write(msg + "\n")

    wm, we = max(1, args.workers_main), max(1, args.workers_extra)
    steps = build_steps(wm, we)
    log(f"Stage PF — bắt đầu {_now():%H:%M %d/%m/%Y}; CPU logic: {os.cpu_count()}; "
        f"workers AB-B = {wm}, AB-Bold/AB-A8000 = {we}")
    log(f"Log: {log_path}")

    pending = {s.sid for s in steps if not s.done(root)}
    rates = {"B_main": DEFAULT_S_RUN["B1"] if wm == 1 else DEFAULT_S_RUN["Bn"],
             "B_extra": DEFAULT_S_RUN["B1"] if we == 1 else DEFAULT_S_RUN["Bn"]}
    rates["A"] = rates["B_extra"] * DEFAULT_S_RUN["A_factor"]
    if not (args.skip_pilot or args.dry) and pending & {"03", "08", "11"}:
        log("Chạy thử (pilot) để đo tốc độ máy này...")
        cache: dict[tuple[int, str], float] = {}

        def pilot(w: int, sc: str) -> float:
            if (w, sc) not in cache:
                covers = args.pilot_covers or max(48, 12 * w)
                cache[(w, sc)] = _pilot_run(w, covers, sc, root)
                log(f"  pilot kịch bản {sc}, {w} tiến trình, {covers} ảnh: {cache[(w, sc)]:.4f} s/lượt")
            return cache[(w, sc)]

        if "03" in pending:
            rates["B_main"] = pilot(wm, "B")
        if "08" in pending:
            rates["B_extra"] = pilot(we, "B")
        if "11" in pending:
            rates["A"] = pilot(we, "A")
    t_tables = table_seconds(pcfg)
    estimate(steps, rates, t_tables)
    print_plan(steps, root, log)
    if args.plan_only:
        return 0

    failed = 0
    factor = {"ablation": 1.0, "tables": 1.0, "quick": 1.0}
    t_all = time.perf_counter()
    for i, step in enumerate(steps):
        if step.done(root):
            log(f"[{step.sid}] bỏ qua (đã có kết quả): {step.title}")
            continue
        remaining = sum(s.estimate_s * factor[s.kind] for s in steps[i:] if not s.done(root))
        end = _now() + timedelta(seconds=remaining)
        log("=" * 78)
        log(f"[{step.sid}] {step.title}")
        log(f"     ước tính bước này ≈ {_fmt(step.estimate_s * factor[step.kind])}; "
            f"còn lại ≈ {_fmt(remaining)}; dự kiến xong lúc {end:%H:%M %d/%m}")
        log("=" * 78)
        if args.dry:
            log("     [dry] " + " ".join([sys.executable, "-m", step.module, *step.args]))
            continue
        t0 = time.perf_counter()
        rc = run_step(step, root)
        took = time.perf_counter() - t0
        status = "OK" if rc == 0 else f"LỖI (exit {rc})"
        if rc != 0:
            failed += 1
        elif step.kind != "quick" and step.estimate_s > 60:
            factor[step.kind] = took / step.estimate_s  # recalibrate the rest of this kind
        log(f"[{step.sid}] {status} sau {_fmt(took)} (ước tính {_fmt(step.estimate_s)}); "
            f"tổng đã chạy {_fmt(time.perf_counter() - t_all)}")
    log("=" * 78)
    log(f"XONG lúc {_now():%H:%M %d/%m}; tổng {_fmt(time.perf_counter() - t_all)}; số bước lỗi: {failed}")
    log(f"Kết quả: {root / FB_REL}")
    if args.dry:
        return 0
    summary = {"finished": _now().isoformat(timespec="seconds"), "failed_steps": failed,
               "workers_main": wm, "workers_extra": we, "cpu_count": os.cpu_count()}
    (root / FB_REL / "logs" / "last_run.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return failed


if __name__ == "__main__":
    raise SystemExit(main())
