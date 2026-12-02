"""Write a reproducibility manifest (JSON) next to a benchmark run (Phase 7, I0).

The manifest records everything needed to explain or re-run a CSV:

* git commit hash of the repository and whether the working tree had uncommitted changes;
* the command line that produced the results;
* the parsed content (and SHA-256) of ``configs/default.yaml`` and, if present,
  ``configs/improvements.yaml``;
* versions of Python, NumPy, Numba, OpenCV, scikit-image, pycryptodome (plus SciPy, pandas);
* CPU, logical core count, operating system and the time of the run;
* optionally, the SHA-256 and size of result files (``--files``).

Usage (from ``SOURCES/``) — everything after ``--`` is the argument list of the recorded script:
    .\\.venv\\Scripts\\python.exe -m scripts.make_manifest \\
        --out results/baseline_rerun/benchmark_manifest.json \\
        -- --secret-size 156 156 --cache-chaotic-mask --out-dir results/baseline_rerun

Other scripts (I3) reuse :func:`build_manifest` / :func:`write_manifest` by import.
This module is new and does not modify any Phase 1–4 core file.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path
from typing import Any, Sequence

import yaml

from src.config import PROJECT_ROOT

MANIFEST_VERSION = 1
DEFAULT_SCRIPT = "scripts.run_benchmark"
CONFIG_FILES = ("default.yaml", "improvements.yaml")

# distribution name -> key in the manifest
_PACKAGES = {
    "numpy": "numpy",
    "numba": "numba",
    "opencv-python": "opencv",
    "scikit-image": "scikit-image",
    "pycryptodome": "pycryptodome",
    "scipy": "scipy",
    "pandas": "pandas",
    "PyYAML": "pyyaml",
}


# ------------------------------------------------------------------------------ helpers
def _git(args: Sequence[str], cwd: Path) -> str | None:
    try:
        out = subprocess.run(
            ["git", *args],
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
            check=True,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return out.stdout.strip()


def git_info(cwd: Path = PROJECT_ROOT) -> dict[str, Any]:
    """Commit hash, short hash, branch, tags at HEAD and the 'dirty' flag (None if no git)."""
    commit = _git(["rev-parse", "HEAD"], cwd)
    if commit is None:
        return {"commit": None, "short": None, "branch": None, "tags": [], "dirty": None}
    status = _git(["status", "--porcelain", "--untracked-files=no"], cwd)
    tags = _git(["tag", "--points-at", "HEAD"], cwd) or ""
    return {
        "commit": commit,
        "short": commit[:7],
        "branch": _git(["rev-parse", "--abbrev-ref", "HEAD"], cwd),
        "tags": [t for t in tags.splitlines() if t],
        # tracked files modified but not committed (untracked results are ignored on purpose)
        "dirty": bool(status) if status is not None else None,
    }


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def config_snapshot(config_dir: Path) -> dict[str, Any]:
    """Parsed YAML content + SHA-256 of each known config file that exists in ``config_dir``."""
    out: dict[str, Any] = {}
    for name in CONFIG_FILES:
        path = config_dir / name
        if not path.is_file():
            continue
        with open(path, encoding="utf-8") as f:
            content = yaml.safe_load(f) or {}
        out[name] = {"sha256": _sha256_file(path), "content": content}
    return out


def library_versions() -> dict[str, str | None]:
    versions: dict[str, str | None] = {"python": platform.python_version()}
    for dist, key in _PACKAGES.items():
        try:
            versions[key] = metadata.version(dist)
        except metadata.PackageNotFoundError:
            versions[key] = None
    return versions


def cpu_name() -> str:
    """Human-readable CPU name (Windows registry, /proc/cpuinfo, or platform fallback)."""
    if sys.platform == "win32":
        try:
            import winreg

            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0",
            ) as key:
                return str(winreg.QueryValueEx(key, "ProcessorNameString")[0]).strip()
        except OSError:
            pass
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.is_file():
        for line in cpuinfo.read_text(errors="replace").splitlines():
            if line.lower().startswith("model name"):
                return line.split(":", 1)[1].strip()
    return platform.processor() or platform.machine()


def machine_info() -> dict[str, Any]:
    return {
        "cpu": cpu_name(),
        "logical_cores": os.cpu_count(),
        "machine": platform.machine(),
        "os": platform.platform(),
        "python_executable": sys.executable,
        "python_implementation": platform.python_implementation(),
    }


def file_digests(paths: Sequence[str | Path]) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for p in paths:
        path = Path(p)
        if not path.is_absolute():
            path = (PROJECT_ROOT / path).resolve()
        key = str(Path(p).as_posix())
        if path.is_file():
            out[key] = {"sha256": _sha256_file(path), "bytes": path.stat().st_size}
        else:
            out[key] = {"sha256": None, "bytes": None, "missing": True}
    return out


# ------------------------------------------------------------------------------ public API
def build_manifest(
    script_args: Sequence[str] = (),
    *,
    script: str = DEFAULT_SCRIPT,
    config_dir: Path | None = None,
    files: Sequence[str | Path] = (),
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Build the manifest dict for a run of ``python -m <script> <script_args...>``."""
    args = [str(a) for a in script_args]
    now = datetime.now(timezone.utc)
    manifest: dict[str, Any] = {
        "manifest_version": MANIFEST_VERSION,
        "created_utc": now.isoformat(timespec="seconds"),
        "created_local": now.astimezone().isoformat(timespec="seconds"),
        "git": git_info(),
        "command": {
            "script": script,
            "args": args,
            "cmdline": " ".join(
                [r".\.venv\Scripts\python.exe", "-m", script, *(_quote(a) for a in args)]
            ),
            "cwd": "SOURCES",
        },
        "configs": config_snapshot(config_dir or PROJECT_ROOT / "configs"),
        "libraries": library_versions(),
        "machine": machine_info(),
    }
    if files:
        manifest["files"] = file_digests(files)
    if extra:
        manifest["extra"] = dict(extra)
    return manifest


def write_manifest(out: str | Path, manifest: dict[str, Any]) -> Path:
    path = Path(out)
    if not path.is_absolute():
        path = (PROJECT_ROOT / path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2, default=str)
        f.write("\n")
    return path


def _quote(arg: str) -> str:
    return f'"{arg}"' if (" " in arg or not arg) else arg


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Write a JSON reproducibility manifest for a benchmark run.",
        epilog="Arguments after '--' are recorded as the script's command line.",
    )
    parser.add_argument("--out", type=Path, required=True, help="Output JSON path.")
    parser.add_argument(
        "--script",
        default=DEFAULT_SCRIPT,
        help=f"Module that produced the results (default: {DEFAULT_SCRIPT}).",
    )
    parser.add_argument(
        "--files",
        nargs="*",
        default=[],
        help="Result files to fingerprint (SHA-256 + size), relative to SOURCES/.",
    )
    parser.add_argument("--note", default=None, help="Free-text note stored under 'extra'.")
    return parser


def main(argv: list[str] | None = None) -> Path:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--" in argv:
        split = argv.index("--")
        own, script_args = argv[:split], argv[split + 1 :]
    else:
        own, script_args = argv, []
    args = build_parser().parse_args(own)
    manifest = build_manifest(
        script_args,
        script=args.script,
        files=args.files,
        extra={"note": args.note} if args.note else None,
    )
    path = write_manifest(args.out, manifest)
    print(f"[make_manifest] {path}")
    return path


if __name__ == "__main__":
    main()
