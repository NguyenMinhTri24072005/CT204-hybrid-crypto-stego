"""Re-run the ORIGINAL pipeline on a stratified subset of Linnaeus 5 (Phase 7, I5 control run).

The improvement survey (I5) runs on a stratified 1,000-image subset (``--stride 8``: every
8th image of the sorted 8,000 = 5 classes x (150 train + 50 test)). This script is the fair
control: it re-runs the untouched Phase 1–4 ``src.pipeline.run_pipeline`` (no
``pipeline_ext``, no compression, LSB replacement) on exactly the same images, on the same
machine and in the same session as the improvement runs, so EncTime is comparable.

* Rows have the same columns as ``results/benchmark_results.csv``; ``image_index`` is the
  index in the full sorted list (0, 8, 16, ..., 7992), so every deterministic metric can be
  matched one to one against the official CSV.
* Summary via ``scripts.run_benchmark.build_summary_dataframe``; a manifest
  (``benchmark_manifest.json`` for the default CSV name) is always written.
* ``scripts/run_benchmark.py`` itself is a Phase 1–4 core file and is not modified.

Usage (from ``SOURCES/``)::

    .\\.venv\\Scripts\\python.exe -m scripts.run_baseline_subset --stride 8 --secret-size 156 156 --cache-chaotic-mask
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from typing import Any

import pandas as pd
from tqdm import tqdm

from scripts.make_manifest import build_manifest, write_manifest
from scripts.run_benchmark import build_summary_dataframe, discover_dataset_images, summary_csv_name
from scripts.run_improvements_benchmark import manifest_name, select_entries
from src.config import load_config
from src.crypto import BaseCipher, create_cipher
from src.pipeline import ensure_secret_gray, read_rgb, run_pipeline

DEFAULT_SUBDIR = "baseline_subset"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Original pipeline (Table 2 benchmark) on a strided Linnaeus 5 subset."
    )
    p.add_argument("--config", type=Path, default=None, help="Core YAML config (default.yaml).")
    p.add_argument("--data-dir", type=Path, default=None, help="Override Linnaeus 5 root directory.")
    p.add_argument("--secret", type=Path, default=None, help="Override grayscale secret path.")
    p.add_argument("--secret-size", type=int, nargs=2, metavar=("H", "W"), default=None,
                   help="Resize secret to (H, W), e.g. 156 156 (Table 2, 1-LSB).")
    p.add_argument("--stride", type=int, default=1,
                   help="Keep every K-th image (all_entries[::K]) before --limit; 8 -> 1,000 stratified.")
    p.add_argument("--limit", type=int, default=None, help="Process only the first N selected images.")
    p.add_argument("--vary-key-per-image", action="store_true",
                   help="seed_offset = original image_index (BM-03).")
    p.add_argument("--cache-chaotic-mask", action="store_true", help="Pre-cache chaotic keystream (BM-10).")
    p.add_argument("--out-dir", type=Path, default=None, help=f"Default: <results_dir>/{DEFAULT_SUBDIR}.")
    p.add_argument("--csv-name", type=str, default=None, help="Default: benchmark.csv_name (benchmark_results.csv).")
    p.add_argument("--quiet", action="store_true", help="No progress bar / console summary.")
    return p


def _prepare(cipher: BaseCipher, cache: bool, n_bytes: int) -> BaseCipher:
    cipher.warmup()  # Numba JIT compiled outside every timed region (BM-10)
    if cache and cipher.name == "chaotic":
        cipher.encrypt(b"\x00" * n_bytes)  # pre-cache the keystream for this length
    return cipher


def main(argv: list[str] | None = None) -> tuple[Path, Path, Path]:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)
    stego_cfg, bench_cfg = cfg["stego"], cfg["benchmark"]

    data_dir = Path(args.data_dir) if args.data_dir else Path(cfg["paths"]["data_dir"])
    out_dir = Path(args.out_dir) if args.out_dir else Path(cfg["paths"]["results_dir"]) / DEFAULT_SUBDIR
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_name = args.csv_name or str(bench_cfg.get("csv_name", "benchmark_results.csv"))

    secret_path = Path(args.secret) if args.secret else Path(cfg["secret"]["path"])
    cfg_resize = cfg["secret"].get("resize")
    secret_size = (
        (int(args.secret_size[0]), int(args.secret_size[1]))
        if args.secret_size
        else (tuple(cfg_resize) if cfg_resize else None)
    )
    secret_gray = ensure_secret_gray(secret_path, secret_size)

    cover_size = tuple(stego_cfg["cover_size"])
    max_lsb = int(stego_cfg["max_lsb"])
    interpolation = str(stego_cfg.get("scale_up_interpolation", "cubic"))
    cipher_names = [str(c) for c in bench_cfg["ciphers"]]

    all_entries = discover_dataset_images(data_dir, [str(s) for s in bench_cfg["splits"]])
    _, entries = select_entries(all_entries, stride=args.stride, limit=args.limit)

    static: dict[str, BaseCipher] = {
        name: _prepare(create_cipher(name, cfg, cache_chaotic_mask=args.cache_chaotic_mask),
                       args.cache_chaotic_mask, secret_gray.size)
        for name in cipher_names
    }

    rows: list[dict[str, Any]] = []
    t_start = time.perf_counter()
    for img_idx, split, class_name, img_path in tqdm(entries, desc="Baseline subset", disable=args.quiet):
        cover_rgb = read_rgb(img_path, size=cover_size)
        for name in cipher_names:
            if args.vary_key_per_image:
                cipher = _prepare(
                    create_cipher(name, cfg, seed_offset=img_idx, cache_chaotic_mask=args.cache_chaotic_mask),
                    args.cache_chaotic_mask, secret_gray.size)
            else:
                cipher = static[name]
            res = run_pipeline(
                secret_gray, cover_rgb, cipher,
                max_lsb=max_lsb, interpolation=interpolation, stego_path=None,
                compute_metrics=True, warmup=False,
            )
            if not res.is_exact:
                raise RuntimeError(f"lossless recovery failed on image {img_path} with cipher {cipher.name}")
            row: dict[str, Any] = {
                "image_index": img_idx,  # index in the full sorted dataset, not the position
                "split": split,
                "class_name": class_name,
                "image_name": img_path.name,
                "cipher": res.cipher_name,
                "secret_h": res.secret.shape[0],
                "secret_w": res.secret.shape[1],
                "cover_used_h": res.cover_used_rgb.shape[0],
                "cover_used_w": res.cover_used_rgb.shape[1],
                "num_lsb": res.embed.num_lsb,
                "was_scaled_up": res.embed.was_scaled_up,
                "exact_recovery": res.is_exact,
            }
            row.update(res.metrics)
            rows.append(row)
    elapsed = time.perf_counter() - t_start

    df = pd.DataFrame(rows)
    detailed_csv = out_dir / csv_name
    df.to_csv(detailed_csv, index=False)
    summary = build_summary_dataframe(df, [static[n].name for n in cipher_names])
    summary_csv = out_dir / summary_csv_name(csv_name)
    summary.to_csv(summary_csv, index=False)

    counts = (
        df.drop_duplicates("image_index").groupby(["split", "class_name"]).size()
        if not df.empty else pd.Series(dtype=int)
    )
    manifest = build_manifest(
        argv,
        script="scripts.run_baseline_subset",
        files=[detailed_csv, summary_csv],
        extra={
            "pipeline": "src.pipeline.run_pipeline (Phase 1-4, unchanged)",
            "stride": args.stride,
            "limit": args.limit,
            "n_cover_images": len(entries),
            "n_rows": int(len(df)),
            "image_index_first_last": [entries[0][0], entries[-1][0]] if entries else None,
            "images_per_split_class": {f"{s}/{c}": int(n) for (s, c), n in counts.items()},
            "secret": str(secret_path),
            "secret_shape": list(secret_gray.shape),
            "ciphers": cipher_names,
            "elapsed_s": elapsed,
            "seconds_per_cover": elapsed / max(1, len(entries)),
        },
    )
    manifest_path = write_manifest(out_dir / manifest_name(csv_name), manifest)

    if not args.quiet:
        cols = ["cipher", "n_images", "exact_recovery_rate", "avg_mse", "avg_psnr", "avg_ssim",
                "avg_enc_time_s", "avg_npcr_enc", "avg_uaci_enc", "avg_corr_enc",
                "avg_entropy_stego", "avg_entropy_enc"]
        print(f"\n[run_baseline_subset] Detailed CSV: {detailed_csv}")
        print(f"[run_baseline_subset] Summary CSV : {summary_csv}")
        print(f"[run_baseline_subset] Manifest    : {manifest_path}")
        print(f"[run_baseline_subset] stride={args.stride}: {len(entries)} covers in {elapsed:.1f} s\n")
        print(summary[cols].to_string(index=False))
    return detailed_csv, summary_csv, manifest_path


if __name__ == "__main__":
    main()
