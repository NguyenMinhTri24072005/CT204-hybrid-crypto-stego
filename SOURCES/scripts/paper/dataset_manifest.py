"""SHA-256 manifest of the Linnaeus 5 copy, to prove another machine (e.g. Colab) uses the
very same 8,000 images, plus a zip packer for moving the dataset.

    # on the original machine (from SOURCES/)
    .\\.venv\\Scripts\\python.exe -m scripts.paper.dataset_manifest create
    .\\.venv\\Scripts\\python.exe -m scripts.paper.dataset_manifest pack --zip data/linnaeus5.zip
    # on the other machine, after unzipping into data/linnaeus5
    python -m scripts.paper.dataset_manifest verify

The manifest (``data/linnaeus5_manifest.json``, small, committed) lists every ``*.jpg`` under
``data/linnaeus5`` by POSIX relative path with its SHA-256, and one combined digest.
The zip stores the same relative paths (``train/berry/1_256.jpg`` ...), JPEGs uncompressed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

from evaluation.config import PROJECT_ROOT

DEFAULT_DATA = PROJECT_ROOT / "data" / "linnaeus5"
DEFAULT_MANIFEST = PROJECT_ROOT / "data" / "linnaeus5_manifest.json"


def list_images(root: Path) -> list[Path]:
    return sorted(p for p in Path(root).rglob("*") if p.is_file() and p.suffix.lower() == ".jpg")


def build(root: Path) -> dict:
    root = Path(root)
    files = {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in list_images(root)}
    combined = hashlib.sha256("\n".join(f"{k} {v}" for k, v in sorted(files.items())).encode()).hexdigest()
    return {"n_files": len(files), "combined_sha256": combined, "files": files}


def verify(root: Path, manifest: dict) -> list[str]:
    """Problems found (empty list = identical copy)."""
    got = build(root)
    want = manifest["files"]
    problems = [f"missing: {k}" for k in sorted(set(want) - set(got["files"]))]
    problems += [f"extra: {k}" for k in sorted(set(got["files"]) - set(want))]
    problems += [f"different: {k}" for k in sorted(set(want) & set(got["files"])) if want[k] != got["files"][k]]
    return problems


def pack(root: Path, zip_path: Path) -> Path:
    zip_path = Path(zip_path)
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_STORED) as zf:
        for p in list_images(root):
            zf.write(p, p.relative_to(root).as_posix())
    return zip_path


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Linnaeus 5 SHA-256 manifest / verify / zip.")
    p.add_argument("action", choices=("create", "verify", "pack"))
    p.add_argument("--data-dir", type=Path, default=DEFAULT_DATA)
    p.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    p.add_argument("--zip", type=Path, default=PROJECT_ROOT / "data" / "linnaeus5.zip")
    args = p.parse_args(list(sys.argv[1:] if argv is None else argv))
    if args.action == "create":
        doc = build(args.data_dir)
        args.manifest.write_text(json.dumps(doc, indent=1), encoding="utf-8")
        print(f"[dataset_manifest] {doc['n_files']} files, combined {doc['combined_sha256'][:16]}... -> {args.manifest}")
        return 0
    if args.action == "pack":
        out = pack(args.data_dir, args.zip)
        print(f"[dataset_manifest] {len(list_images(args.data_dir))} files -> {out} ({out.stat().st_size / 2**20:.0f} MiB)")
        return 0
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    problems = verify(args.data_dir, manifest)
    if problems:
        print(f"[dataset_manifest] NOT identical: {len(problems)} problem(s)")
        print("\n".join(problems[:20]))
        return 1
    print(f"[dataset_manifest] OK: {manifest['n_files']} files identical (combined {manifest['combined_sha256'][:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
