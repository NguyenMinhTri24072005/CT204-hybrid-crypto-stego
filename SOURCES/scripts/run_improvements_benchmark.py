"""Batch benchmark of the Phase 7 improvements over Linnaeus 5 (I3).

Matrix: ciphers × codecs ({none, zlib, lzma, png}) × stego modes ({replacement, matching}),
for every cover image. Rows = the columns of ``benchmark_results.csv`` plus
``codec, compressed, stego_mode, raw_len, blob_len, ct_len, compress_ratio, bpp,
change_rate, compress_time_s, total_time_s, enc_overlap_n, npcr_ps, uaci_ps, chi2_p,
chi2_flagged, chi2_p_cover`` (and ``secret_name``). The summary is grouped by
``(cipher, codec, stego_mode)``. A ``*_manifest.json`` is always written next to the CSVs.

* ``--secret-mode fixed``: one secret for every cover (as ``run_benchmark``).
* ``--secret-mode dataset``: the secret of cover *i* is Linnaeus image ``(i + 1) mod N``,
  converted to gray and resized to ``--secret-size`` (distribution of compression ratios).
* ``npcr_ps`` / ``uaci_ps`` depend only on ``(secret, key, codec)``: with a fixed secret and
  no ``--vary-key-per-image`` they are computed once per ``(cipher, codec)`` and reused.
* Matching uses ``rng = default_rng(stego_ext.matching_seed + image_index)``.
* ``--stride K`` keeps every K-th image of the sorted 8,000 (``all_entries[::K]``) before
  ``--limit``. ``--stride 8`` gives exactly 1,000 images, stratified: 5 classes x (150 train +
  50 test). ``image_index`` always stays the index in the full sorted list (0, 8, ..., 7992),
  so rows match ``results/benchmark_results.csv`` one to one; the matching RNG and
  ``--vary-key-per-image`` use that same original index.

Usage (from ``SOURCES/``)::

    .\\.venv\\Scripts\\python.exe -m scripts.run_improvements_benchmark --limit 50 \\
        --secret-size 156 156 --cache-chaotic-mask --out-dir <tmp>

    # run A: compression impact
    ... --codecs none zlib lzma png --modes replacement --secret-size 156 156
    # run B: chi-square 2x2 (AES only)
    ... --ciphers aes --codecs none png --modes replacement matching --secret-size 156 156
    # run C: compression ratio distribution on natural images
    ... --ciphers aes --codecs none png --modes replacement --secret-mode dataset --secret-size 156 156
    # stratified 1,000-image subset (I5): add  --stride 8
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from tqdm import tqdm

from scripts.make_manifest import build_manifest, write_manifest
from scripts.run_benchmark import discover_dataset_images, summary_csv_name
from src.config import load_config
from src.crypto import BaseCipher, create_cipher
from src.improvements.compression import normalize_codec
from src.improvements.config_ext import codec_level, load_improvements_config
from src.improvements.lsb_matching import check_stego_mode
from src.improvements.pipeline_ext import PipelineExtResult, plaintext_sensitivity, run_pipeline_ext
from src.pipeline import ensure_secret_gray, read_gray, read_rgb

BASE_COLUMNS = [
    "image_index",
    "split",
    "class_name",
    "image_name",
    "cipher",
    "secret_h",
    "secret_w",
    "cover_used_h",
    "cover_used_w",
    "num_lsb",
    "was_scaled_up",
    "exact_recovery",
    "mse",
    "psnr",
    "ssim",
    "enc_time_s",
    "npcr_enc",
    "uaci_enc",
    "corr_enc",
    "entropy_enc",
    "npcr_stego",
    "uaci_stego",
    "corr_stego",
    "entropy_stego",
]
EXT_COLUMNS = [
    "codec",
    "compressed",
    "stego_mode",
    "raw_len",
    "blob_len",
    "ct_len",
    "compress_ratio",
    "bpp",
    "change_rate",
    "compress_time_s",
    "total_time_s",
    "enc_overlap_n",
    "npcr_ps",
    "uaci_ps",
    "chi2_p",
    "chi2_flagged",
    "chi2_p_cover",
]
ALL_COLUMNS = BASE_COLUMNS + EXT_COLUMNS + ["secret_name"]

_AVG_COLUMNS = [
    "mse",
    "psnr",
    "ssim",
    "enc_time_s",
    "compress_time_s",
    "total_time_s",
    "npcr_enc",
    "uaci_enc",
    "corr_enc",
    "entropy_enc",
    "entropy_stego",
    "npcr_stego",
    "uaci_stego",
    "corr_stego",
    "npcr_ps",
    "uaci_ps",
    "ct_len",
    "compress_ratio",
    "bpp",
    "change_rate",
    "num_lsb",
    "chi2_p",
    "chi2_p_cover",
]
_STD_COLUMNS = ["mse", "psnr", "ssim", "enc_time_s", "compress_ratio", "bpp"]


# ------------------------------------------------------------------------------ helpers
def codec_label(codec: str | None) -> str:
    return codec if codec else "none"


def build_row(
    res: PipelineExtResult,
    *,
    image_index: int,
    split: str,
    class_name: str,
    image_name: str,
    secret_name: str,
) -> dict[str, Any]:
    """One CSV row: baseline columns + the improvement columns (fixed order)."""
    m = res.metrics
    row: dict[str, Any] = {
        "image_index": image_index,
        "split": split,
        "class_name": class_name,
        "image_name": image_name,
        "cipher": res.cipher_name,
        "secret_h": res.secret.shape[0],
        "secret_w": res.secret.shape[1],
        "cover_used_h": res.cover_used_rgb.shape[0],
        "cover_used_w": res.cover_used_rgb.shape[1],
        "num_lsb": res.embed.num_lsb,
        "was_scaled_up": res.embed.was_scaled_up,
        "exact_recovery": res.is_exact,
    }
    for key in BASE_COLUMNS[12:]:
        row[key] = m.get(key)
    row.update(
        {
            "codec": codec_label(res.codec),
            "compressed": res.compressed,
            "stego_mode": res.stego_mode,
            "raw_len": res.raw_len,
            "blob_len": res.blob_len,
            "ct_len": res.ct_len,
            "compress_ratio": res.compress_ratio,
            "bpp": res.bpp,
            "change_rate": res.change_rate,
            "compress_time_s": res.compress_time_s,
            "total_time_s": res.total_time_s,
            "enc_overlap_n": m.get("enc_overlap_n"),
            "npcr_ps": m.get("npcr_ps"),
            "uaci_ps": m.get("uaci_ps"),
            "chi2_p": res.chi2_p,
            "chi2_flagged": res.chi2_flagged,
            "chi2_p_cover": res.chi2_p_cover,
            "secret_name": secret_name,
        }
    )
    return row


def build_ext_summary(
    df: pd.DataFrame,
    cipher_order: list[str],
    codec_order: list[str],
    mode_order: list[str],
    *,
    threshold: float = 0.95,
) -> pd.DataFrame:
    """Averages per ``(cipher, codec, stego_mode)``, in the requested order."""
    rows: list[dict[str, Any]] = []
    for cipher in cipher_order:
        for codec in codec_order:
            for mode in mode_order:
                sub = df[(df["cipher"] == cipher) & (df["codec"] == codec) & (df["stego_mode"] == mode)]
                if sub.empty:
                    continue
                row: dict[str, Any] = {
                    "cipher": cipher,
                    "codec": codec,
                    "stego_mode": mode,
                    "n_images": int(len(sub)),
                    "exact_recovery_rate": float(sub["exact_recovery"].mean()),
                    "compressed_rate": float(sub["compressed"].mean()),
                    "scaled_up_rate": float(sub["was_scaled_up"].mean()),
                    "chi2_flagged_rate": float(sub["chi2_flagged"].astype(bool).mean()),
                    "chi2_flagged_rate_cover": float((sub["chi2_p_cover"] > threshold).mean()),
                }
                for col in _AVG_COLUMNS:
                    row[f"avg_{col}"] = float(sub[col].mean())
                for col in _STD_COLUMNS:
                    row[f"std_{col}"] = float(sub[col].std(ddof=0))
                rows.append(row)
    return pd.DataFrame(rows)


def manifest_name(csv_name: str) -> str:
    """``improvements_results.csv`` -> ``improvements_manifest.json``."""
    stem = Path(csv_name).stem
    stem = stem[: -len("_results")] if stem.endswith("_results") else stem
    return f"{stem}_manifest.json"


def select_entries(
    all_entries: list[tuple[str, str, Path]],
    *,
    stride: int = 1,
    limit: int | None = None,
) -> tuple[list[tuple[int, str, str, Path]], list[tuple[int, str, str, Path]]]:
    """``(strided, selected)`` lists of ``(image_index, split, class_name, path)``.

    ``strided = all_entries[::stride]`` with each entry's ORIGINAL index kept;
    ``selected = strided[:limit]`` (the covers actually processed).
    """
    if stride is None or int(stride) <= 0:
        raise ValueError(f"--stride must be a positive integer, got {stride}")
    if limit is not None and int(limit) <= 0:
        raise ValueError(f"--limit must be positive, got {limit}")
    indexed = [(i, split, cls, path) for i, (split, cls, path) in enumerate(all_entries)]
    strided = indexed[:: int(stride)]
    selected = strided if limit is None else strided[: int(limit)]
    return strided, selected


def _cipher_for(
    name: str, cfg: dict[str, Any], *, seed_offset: int, cache: bool
) -> BaseCipher:
    cipher = create_cipher(name, cfg, seed_offset=seed_offset, cache_chaotic_mask=cache)
    cipher.warmup()  # Numba JIT compiled outside every timed region (BM-10)
    return cipher


# ------------------------------------------------------------------------------ CLI
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Linnaeus 5 benchmark of the improvements: cipher x codec x stego mode."
    )
    p.add_argument("--config", type=Path, default=None, help="Core YAML config (default.yaml).")
    p.add_argument("--improvements-config", type=Path, default=None, help="improvements.yaml path.")
    p.add_argument("--data-dir", type=Path, default=None, help="Override Linnaeus 5 root directory.")
    p.add_argument("--ciphers", nargs="+", default=None, help="Default: benchmark.ciphers.")
    p.add_argument("--codecs", nargs="+", default=None, help="none|zlib|lzma|png (default: benchmark_ext.codecs).")
    p.add_argument("--modes", nargs="+", default=None, help="replacement|matching (default: benchmark_ext.modes).")
    p.add_argument("--secret-mode", choices=("fixed", "dataset"), default=None, help="Default: benchmark_ext.secret_mode.")
    p.add_argument("--secret", type=Path, default=None, help="Grayscale secret for --secret-mode fixed.")
    p.add_argument("--secret-size", type=int, nargs=2, metavar=("H", "W"), default=None, help="Resize secret to (H, W).")
    p.add_argument("--out-dir", type=Path, default=None, help="Default: <results_dir>/improvements.")
    p.add_argument("--csv-name", type=str, default=None, help="Default: benchmark_ext.csv_name.")
    p.add_argument("--stride", type=int, default=1,
                   help="Keep every K-th image (all_entries[::K]) before --limit; 8 -> 1,000 stratified.")
    p.add_argument("--limit", type=int, default=None, help="Process only the first N cover images.")
    p.add_argument("--vary-key-per-image", action="store_true", help="seed_offset = image_index (BM-03).")
    p.add_argument("--cache-chaotic-mask", action="store_true", help="Pre-cache chaotic keystream (BM-10).")
    p.add_argument("--quiet", action="store_true", help="No progress bar / console summary.")
    return p


def main(argv: list[str] | None = None) -> tuple[Path, Path, Path]:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)
    icfg = load_improvements_config(args.improvements_config)
    stego_cfg, bench_cfg, ext_cfg = cfg["stego"], cfg["benchmark"], icfg["benchmark_ext"]

    cipher_names = [str(c) for c in (args.ciphers or bench_cfg["ciphers"])]
    codecs = [normalize_codec(c) for c in (args.codecs or ext_cfg["codecs"])]
    modes = [check_stego_mode(m) for m in (args.modes or ext_cfg["modes"])]
    secret_mode = args.secret_mode or str(ext_cfg.get("secret_mode", "fixed"))
    if secret_mode not in ("fixed", "dataset"):
        raise ValueError(f"secret_mode must be fixed|dataset, got {secret_mode!r}")
    matching_seed = int(icfg["stego_ext"]["matching_seed"])

    data_dir = Path(args.data_dir) if args.data_dir else Path(cfg["paths"]["data_dir"])
    out_dir = Path(args.out_dir) if args.out_dir else Path(cfg["paths"]["results_dir"]) / "improvements"
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_name = args.csv_name or str(ext_cfg.get("csv_name", "improvements_results.csv"))

    cfg_resize = cfg["secret"].get("resize")
    secret_size = (
        (int(args.secret_size[0]), int(args.secret_size[1]))
        if args.secret_size
        else (tuple(cfg_resize) if cfg_resize else None)
    )
    cover_size = tuple(stego_cfg["cover_size"])
    max_lsb = int(stego_cfg["max_lsb"])
    interpolation = str(stego_cfg.get("scale_up_interpolation", "cubic"))

    all_entries = discover_dataset_images(data_dir, [str(s) for s in bench_cfg["splits"]])
    strided, entries = select_entries(all_entries, stride=args.stride, limit=args.limit)

    fixed_secret: np.ndarray | None = None
    fixed_secret_name = ""
    if secret_mode == "fixed":
        secret_path = Path(args.secret) if args.secret else Path(cfg["secret"]["path"])
        fixed_secret = ensure_secret_gray(secret_path, secret_size)
        fixed_secret_name = secret_path.name
    elif secret_size is None:
        raise ValueError("--secret-mode dataset needs --secret-size H W (or secret.resize)")

    levels = {c: (codec_level(icfg, c) if c else None) for c in codecs}
    # one cipher object per (cipher, codec): a cached chaotic keystream keeps its own length
    static: dict[tuple[str, str | None], BaseCipher] = {}
    sensitivity: dict[tuple[str, str | None], dict[str, float]] = {}
    reuse_ps = secret_mode == "fixed" and not args.vary_key_per_image
    if not args.vary_key_per_image:
        for name in cipher_names:
            for codec in codecs:
                cipher = _cipher_for(name, cfg, seed_offset=0, cache=args.cache_chaotic_mask)
                static[(name, codec)] = cipher
                if reuse_ps:
                    sensitivity[(name, codec)] = plaintext_sensitivity(
                        fixed_secret, cipher, codec, levels[codec]
                    )

    rows: list[dict[str, Any]] = []
    t_start = time.perf_counter()
    iterator = tqdm(entries, desc="Improvements benchmark", disable=args.quiet)
    for pos, (img_idx, split, class_name, img_path) in enumerate(iterator):
        cover_rgb = read_rgb(img_path, size=cover_size)
        if fixed_secret is not None:
            secret, secret_name = fixed_secret, fixed_secret_name
        else:
            # next sample of the strided list: secrets are spread over every class and split
            src_path = strided[(pos + 1) % len(strided)][3]
            secret, secret_name = read_gray(src_path, size=secret_size), src_path.name
        for name in cipher_names:
            for codec in codecs:
                if args.vary_key_per_image:
                    cipher = _cipher_for(name, cfg, seed_offset=img_idx, cache=args.cache_chaotic_mask)
                else:
                    cipher = static[(name, codec)]
                for mode in modes:
                    res = run_pipeline_ext(
                        secret,
                        cover_rgb,
                        cipher,
                        codec=codec,
                        level=levels[codec],
                        stego_mode=mode,
                        rng=np.random.default_rng(matching_seed + img_idx),
                        max_lsb=max_lsb,
                        interpolation=interpolation,
                        compute_metrics=True,
                        # cheap: re-primes a cached chaotic mask for this plaintext length
                        # outside the timer; Numba is already compiled
                        warmup=True,
                        sensitivity=sensitivity.get((name, codec)) if reuse_ps else None,
                    )
                    if not res.is_exact:
                        raise RuntimeError(
                            f"lossless recovery failed on {img_path} "
                            f"({name}, {codec_label(codec)}, {mode})"
                        )
                    rows.append(
                        build_row(
                            res,
                            image_index=img_idx,
                            split=split,
                            class_name=class_name,
                            image_name=img_path.name,
                            secret_name=secret_name,
                        )
                    )
    elapsed = time.perf_counter() - t_start

    df = pd.DataFrame(rows, columns=ALL_COLUMNS)
    detailed_csv = out_dir / csv_name
    df.to_csv(detailed_csv, index=False)
    canonical = list(dict.fromkeys(df["cipher"])) if not df.empty else []
    summary = build_ext_summary(df, canonical, [codec_label(c) for c in codecs], modes)
    summary_csv = out_dir / summary_csv_name(csv_name)
    summary.to_csv(summary_csv, index=False)

    manifest = build_manifest(
        argv,
        script="scripts.run_improvements_benchmark",
        files=[detailed_csv, summary_csv],
        extra={
            "n_cover_images": len(entries),
            "stride": args.stride,
            "limit": args.limit,
            "image_index_first_last": [entries[0][0], entries[-1][0]] if entries else None,
            "n_rows": int(len(df)),
            "elapsed_s": elapsed,
            "seconds_per_cover": elapsed / max(1, len(entries)),
            "seconds_per_run": elapsed / max(1, len(df)),
            "ciphers": cipher_names,
            "codecs": [codec_label(c) for c in codecs],
            "codec_levels": {codec_label(c): levels[c] for c in codecs},
            "modes": modes,
            "secret_mode": secret_mode,
            "secret_size": list(secret_size) if secret_size else None,
            "matching_seed": matching_seed,
            "plaintext_sensitivity_cached": reuse_ps,
        },
    )
    manifest_path = write_manifest(out_dir / manifest_name(csv_name), manifest)

    if not args.quiet:
        cols = [
            "cipher", "codec", "stego_mode", "n_images", "exact_recovery_rate", "avg_ct_len",
            "avg_compress_ratio", "avg_bpp", "avg_num_lsb", "avg_psnr", "avg_enc_time_s",
            "avg_compress_time_s", "chi2_flagged_rate",
        ]
        print(f"\n[run_improvements_benchmark] Detailed CSV: {detailed_csv}")
        print(f"[run_improvements_benchmark] Summary CSV : {summary_csv}")
        print(f"[run_improvements_benchmark] Manifest    : {manifest_path}")
        print(f"[run_improvements_benchmark] {len(entries)} covers, {len(df)} runs in {elapsed:.1f} s "
              f"({elapsed / max(1, len(entries)):.3f} s/cover)\n")
        print(summary[cols].to_string(index=False))
    return detailed_csv, summary_csv, manifest_path


if __name__ == "__main__":
    main()
