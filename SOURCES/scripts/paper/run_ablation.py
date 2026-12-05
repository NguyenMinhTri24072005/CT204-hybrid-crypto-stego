"""Stage PF ablation run (00_SPEC_LECTURER_FEEDBACK.md F2, F3, F6).

For every cover and every ``cipher × codec × stego_mode`` cell, call the **unchanged**
Phase 7 ``run_pipeline_ext`` and write one row with:

* every column of ``improvements_results.csv`` (same builder as
  ``scripts.run_improvements_benchmark``; with ``secret.png`` these match the Phase 5/7 CSVs,
  R-P8-FB-1);
* the PF columns: ``cover_orig_h/w``, ``size_changed``, ``psnr_orig``, ``n_changed``,
  ``embed_eff``, ``kl_hist`` (cover_used vs stego), ``kl_hist_orig`` (original cover vs stego),
  ``rs_phat``/``spa_phat``/``ws_phat`` on the stego image and ``*_cover`` on the original
  cover, ``chi2_p_cover_orig`` (PoV on the original cover).

Ablation cells: TH = ``none + replacement``, +C1 = ``png + replacement``,
+C2 = ``none + matching``, +C1+C2 = ``png + matching``.

Run sets (00 §3 F2), from ``SOURCES/``::

    # AB-B: scenario B, MATLAB coins resized 156x156, 8,000 covers (~2-2.5 h)
    .\\.venv\\Scripts\\python.exe -m scripts.paper.run_ablation --run-name AB-B --secret-size 156 156 --cache-chaotic-mask
    # AB-A1: scenario A, MATLAB coins 246x300 unresized, the sample cover, every codec
    .\\.venv\\Scripts\\python.exe -m scripts.paper.run_ablation --run-name AB-A1 --cover data/sample/cover.jpg --codecs none zlib lzma png --cache-chaotic-mask

The run is **resumable**: rows are appended to ``<run>_results.partial.csv`` after each
cover; re-running the same command skips finished covers (``--no-resume`` starts over).
Outputs go to ``results/paper/feedback/<run-name>/`` only (R-P8-FB-2).
"""

from __future__ import annotations

import argparse
import dataclasses
import multiprocessing as mp
import hashlib
import json
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from tqdm import tqdm

from scripts.make_manifest import build_manifest, write_manifest
from scripts.run_benchmark import discover_dataset_images
from scripts.run_improvements_benchmark import ALL_COLUMNS, build_row, codec_label, select_entries
from src.config import load_config
from src.crypto import BaseCipher, create_cipher
from src.improvements.compression import normalize_codec
from src.improvements.config_ext import codec_level, load_improvements_config
from src.improvements.lsb_matching import check_stego_mode
from src.improvements.pipeline_ext import PipelineExtResult, plaintext_sensitivity, run_pipeline_ext
from src.improvements.steganalysis import pov_chi_square_pvalue
from evaluation.config import load_paper_config, resolve_path
from evaluation.distortion import embed_eff, kl_hist, n_changed, psnr_orig, size_changed
from evaluation.targeted import targeted_estimates
from src.pipeline import read_gray, read_rgb

SCRIPT = "scripts.paper.run_ablation"

PF_COLUMNS = [
    "run_name",
    "cover_orig_h",
    "cover_orig_w",
    "size_changed",
    "psnr_orig",
    "n_changed",
    "embed_eff",
    "kl_hist",
    "kl_hist_orig",
    "rs_phat",
    "spa_phat",
    "ws_phat",
    "rs_phat_cover",
    "spa_phat_cover",
    "ws_phat_cover",
    "chi2_p_cover_orig",
]
ABLATION_COLUMNS = ALL_COLUMNS + PF_COLUMNS
KEY_COLUMNS = ["image_index", "cipher", "codec", "stego_mode"]

#: (codec, stego_mode) -> ablation cell label
CELL_LABELS: dict[tuple[str, str], str] = {
    ("none", "replacement"): "TH",
    ("png", "replacement"): "+C1",
    ("none", "matching"): "+C2",
    ("png", "matching"): "+C1+C2",
}

_SUMMARY_MEAN = [
    "mse", "psnr", "ssim", "enc_time_s", "compress_time_s", "total_time_s",
    "npcr_enc", "uaci_enc", "corr_enc", "entropy_enc",
    "npcr_stego", "uaci_stego", "corr_stego", "entropy_stego",
    "ct_len", "compress_ratio", "bpp", "num_lsb", "change_rate",
    "psnr_orig", "embed_eff", "kl_hist", "kl_hist_orig",
    "rs_phat", "spa_phat", "ws_phat", "rs_phat_cover", "spa_phat_cover", "ws_phat_cover",
    "chi2_p", "chi2_p_cover_orig",
]


# ------------------------------------------------------------------------------ helpers
def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(Path(path).read_bytes())


def cell_label(codec: str, mode: str) -> str:
    return CELL_LABELS.get((codec, mode), f"{codec}+{mode}")


def cover_features(cover_rgb: np.ndarray, pcfg: dict[str, Any]) -> dict[str, float]:
    """Detector scores of the original cover (computed once per cover)."""
    t = pcfg["targeted"]
    est = targeted_estimates(
        cover_rgb, aggregate=str(t["rgb_aggregate"]), variance_offset=float(t["ws_variance_offset"])
    )
    return {
        "rs_phat_cover": est["rs_phat"],
        "spa_phat_cover": est["spa_phat"],
        "ws_phat_cover": est["ws_phat"],
        "chi2_p_cover_orig": pov_chi_square_pvalue(cover_rgb),
    }


def pf_columns(
    res: PipelineExtResult,
    cover_rgb: np.ndarray,
    cover_feats: dict[str, float],
    pcfg: dict[str, Any],
    run_name: str,
) -> dict[str, Any]:
    """The PF columns of one run (F3, F6)."""
    t = pcfg["targeted"]
    stego, used = res.stego_rgb, res.embed.cover_used_rgb
    changed = n_changed(used, stego)
    est = targeted_estimates(
        stego, aggregate=str(t["rgb_aggregate"]), variance_offset=float(t["ws_variance_offset"])
    )
    eps = float(pcfg["kl"]["eps"])
    return {
        "run_name": run_name,
        "cover_orig_h": int(cover_rgb.shape[0]),
        "cover_orig_w": int(cover_rgb.shape[1]),
        "size_changed": size_changed(cover_rgb, stego),
        "psnr_orig": psnr_orig(
            cover_rgb, stego, interpolation=str(pcfg["feedback"]["psnr_orig_interpolation"])
        ),
        "n_changed": changed,
        "embed_eff": embed_eff(res.ct_len, changed),
        "kl_hist": kl_hist(used, stego, eps=eps),
        "kl_hist_orig": kl_hist(cover_rgb, stego, eps=eps),
        **est,
        **cover_feats,
    }


def build_summary(df: pd.DataFrame, ciphers: list[str], codecs: list[str], modes: list[str]) -> pd.DataFrame:
    """Means per ``(cipher, codec, stego_mode)`` (quick look; the paper tables come from
    ``scripts.paper.build_ablation_tables``)."""
    rows: list[dict[str, Any]] = []
    for cipher in ciphers:
        for codec in codecs:
            for mode in modes:
                sub = df[(df["cipher"] == cipher) & (df["codec"] == codec) & (df["stego_mode"] == mode)]
                if sub.empty:
                    continue
                row: dict[str, Any] = {
                    "cipher": cipher,
                    "codec": codec,
                    "stego_mode": mode,
                    "cell": cell_label(codec, mode),
                    "n_images": int(len(sub)),
                    "exact_recovery_rate": float(sub["exact_recovery"].astype(bool).mean()),
                    "scaled_up_rate": float(sub["was_scaled_up"].astype(bool).mean()),
                    "size_changed_rate": float(sub["size_changed"].astype(bool).mean()),
                    "chi2_flagged_rate": float(sub["chi2_flagged"].astype(bool).mean()),
                    "chi2_flagged_rate_cover_orig": float((sub["chi2_p_cover_orig"] > 0.95).mean()),
                }
                for col in _SUMMARY_MEAN:
                    vals = pd.to_numeric(sub[col], errors="coerce").replace([np.inf, -np.inf], np.nan)
                    row[f"avg_{col}"] = float(vals.mean())
                rows.append(row)
    return pd.DataFrame(rows)


def _create_cipher(name: str, cfg: dict[str, Any], cache: bool) -> BaseCipher:
    cipher = create_cipher(name, cfg, seed_offset=0, cache_chaotic_mask=cache)
    cipher.warmup()  # Numba JIT outside every timed region (BM-10)
    return cipher


def _load_partial(partial: Path, expected_per_cover: int) -> tuple[pd.DataFrame, set[int]]:
    """Rows of the covers that are complete in ``partial``; rewrites the file to drop the rest."""
    if not partial.is_file():
        return pd.DataFrame(columns=ABLATION_COLUMNS), set()
    df = pd.read_csv(partial, on_bad_lines="skip")
    if df.empty:
        return pd.DataFrame(columns=ABLATION_COLUMNS), set()
    df = df.drop_duplicates(subset=KEY_COLUMNS, keep="last")
    counts = df.groupby("image_index").size()
    done = set(int(i) for i in counts[counts == expected_per_cover].index)
    df = df[df["image_index"].isin(done)]
    df.to_csv(partial, index=False)
    return df, done


# ------------------------------------------------------------------------------ per-cover work
@dataclass
class CoverContext:
    """Everything one process needs to handle a cover (picklable, sent once per worker)."""

    cfg: dict[str, Any]
    pcfg: dict[str, Any]
    secret: np.ndarray
    secret_name: str
    run_name: str
    ciphers: list[str]
    codecs: list[str | None]
    modes: list[str]
    levels: dict[str | None, int | None]
    sensitivity: dict[tuple[str, str | None], dict[str, float]]
    cache_chaotic_mask: bool
    matching_seed: int
    cover_size: tuple[int, int]
    max_lsb: int
    interpolation: str
    static: dict[tuple[str, str | None], BaseCipher] | None = None  # built in each process

    def ensure_ciphers(self) -> None:
        if self.static is None:
            self.static = {
                (n, c): _create_cipher(n, self.cfg, self.cache_chaotic_mask)
                for n in self.ciphers
                for c in self.codecs
            }


def process_cover(ctx: CoverContext, entry: tuple[int, str, str, Path]) -> list[dict[str, Any]]:
    """All ``cipher × codec × mode`` rows of one cover (deterministic: the matching RNG is
    seeded by the cover index, so the worker that runs it does not matter)."""
    ctx.ensure_ciphers()
    img_idx, split, class_name, img_path = entry
    cover_rgb = read_rgb(img_path, size=ctx.cover_size)
    feats = cover_features(cover_rgb, ctx.pcfg)
    rows: list[dict[str, Any]] = []
    for name in ctx.ciphers:
        for codec in ctx.codecs:
            cipher = ctx.static[(name, codec)]
            for mode in ctx.modes:
                res = run_pipeline_ext(
                    ctx.secret,
                    cover_rgb,
                    cipher,
                    codec=codec,
                    level=ctx.levels[codec],
                    stego_mode=mode,
                    rng=np.random.default_rng(ctx.matching_seed + img_idx),
                    max_lsb=ctx.max_lsb,
                    interpolation=ctx.interpolation,
                    compute_metrics=True,
                    warmup=True,
                    sensitivity=ctx.sensitivity[(name, codec)],
                )
                if not res.is_exact:
                    raise RuntimeError(
                        f"lossless recovery failed on {img_path} ({name}, {codec_label(codec)}, {mode})"
                    )
                row = build_row(
                    res,
                    image_index=img_idx,
                    split=split,
                    class_name=class_name,
                    image_name=Path(img_path).name,
                    secret_name=ctx.secret_name,
                )
                row.update(pf_columns(res, cover_rgb, feats, ctx.pcfg, ctx.run_name))
                rows.append(row)
    return rows


_WORKER_CTX: CoverContext | None = None


def _worker_init(ctx: CoverContext) -> None:
    global _WORKER_CTX
    import cv2

    cv2.setNumThreads(1)  # one process per core: avoid OpenCV thread oversubscription
    _WORKER_CTX = ctx
    _WORKER_CTX.ensure_ciphers()  # Numba JIT + key setup once per worker


def _worker_task(entry: tuple[int, str, str, Path]) -> list[dict[str, Any]]:
    assert _WORKER_CTX is not None
    return process_cover(_WORKER_CTX, entry)


# ------------------------------------------------------------------------------ CLI
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Stage PF ablation: cipher x codec x stego mode + PF metrics.")
    p.add_argument("--run-name", required=True, help="Run set id, e.g. AB-B, AB-A1, AB-Bold, AB-A8000.")
    p.add_argument("--config", type=Path, default=None, help="Core YAML config (default.yaml).")
    p.add_argument("--improvements-config", type=Path, default=None, help="improvements.yaml path.")
    p.add_argument("--paper-config", type=Path, default=None, help="paper.yaml path.")
    p.add_argument("--data-dir", type=Path, default=None, help="Override Linnaeus 5 root directory.")
    p.add_argument("--cover", type=Path, default=None,
                   help="Use this single cover instead of the dataset (scenario A illustration).")
    p.add_argument("--secret", type=Path, default=None, help="Grayscale secret (default: feedback.secret_matlab).")
    p.add_argument("--secret-size", type=int, nargs=2, metavar=("H", "W"), default=None,
                   help="Resize the secret to (H, W) with INTER_AREA (scenario B: 156 156).")
    p.add_argument("--ciphers", nargs="+", default=None, help="Default: feedback.ciphers.")
    p.add_argument("--codecs", nargs="+", default=None, help="none|zlib|lzma|png (default: feedback.codecs).")
    p.add_argument("--modes", nargs="+", default=None, help="replacement|matching (default: feedback.modes).")
    p.add_argument("--out-dir", type=Path, default=None, help="Default: <feedback.out_dir>/<run-name>.")
    p.add_argument("--stride", type=int, default=1, help="Keep every K-th image before --limit.")
    p.add_argument("--limit", type=int, default=None, help="Process only the first N covers.")
    p.add_argument("--cache-chaotic-mask", action="store_true", help="Pre-cache chaotic keystream (BM-10).")
    p.add_argument("--workers", type=int, default=1,
                   help="Parallel processes (default 1). >1 is faster but the time columns "
                        "(enc/compress) then include CPU contention; other columns are identical.")
    p.add_argument("--no-resume", action="store_true", help="Ignore an existing partial CSV and start over.")
    p.add_argument("--quiet", action="store_true", help="No progress bar / console summary.")
    return p


def main(argv: list[str] | None = None) -> tuple[Path, Path, Path]:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)
    icfg = load_improvements_config(args.improvements_config)
    pcfg = load_paper_config(args.paper_config)
    fb = pcfg["feedback"]
    stego_cfg, bench_cfg = cfg["stego"], cfg["benchmark"]

    run_name = str(args.run_name)
    ciphers = [str(c) for c in (args.ciphers or fb["ciphers"])]
    codecs = [normalize_codec(c) for c in (args.codecs or fb["codecs"])]
    codec_names = [codec_label(c) for c in codecs]
    modes = [check_stego_mode(m) for m in (args.modes or fb["modes"])]
    matching_seed = int(icfg["stego_ext"]["matching_seed"])
    cover_size = tuple(stego_cfg["cover_size"])
    max_lsb = int(stego_cfg["max_lsb"])
    interpolation = str(stego_cfg.get("scale_up_interpolation", "cubic"))

    out_dir = Path(args.out_dir) if args.out_dir else Path(fb["out_dir"]) / run_name
    out_dir.mkdir(parents=True, exist_ok=True)
    detailed_csv = out_dir / "ablation_results.csv"
    partial_csv = out_dir / "ablation_results.partial.csv"
    state_path = out_dir / "run_state.json"
    summary_csv = out_dir / "ablation_summary.csv"

    # ---- secret (F1): never resized unless --secret-size; provenance recorded
    secret_path = resolve_path(args.secret) if args.secret else Path(fb["secret_matlab"])
    secret_size = (int(args.secret_size[0]), int(args.secret_size[1])) if args.secret_size else None
    secret_file = read_gray(secret_path)
    secret = read_gray(secret_path, size=secret_size)
    secret_info = {
        "path": str(secret_path),
        "file_sha256": sha256_file(secret_path),
        "file_shape": list(secret_file.shape),
        "used_shape": list(secret.shape),
        "resized": secret_size is not None and tuple(secret_file.shape) != tuple(secret_size),
        "resize_interpolation": "INTER_AREA" if secret_size else None,
        "used_array_sha256": sha256_bytes(np.ascontiguousarray(secret).tobytes()),
    }

    # ---- covers
    if args.cover is not None:
        cover_path = resolve_path(args.cover)
        entries = [(0, "sample", "sample", cover_path)]
    else:
        data_dir = Path(args.data_dir) if args.data_dir else Path(cfg["paths"]["data_dir"])
        all_entries = discover_dataset_images(data_dir, [str(s) for s in bench_cfg["splits"]])
        _, entries = select_entries(all_entries, stride=args.stride, limit=args.limit)
    expected = len(ciphers) * len(codecs) * len(modes)

    # ---- resume
    params = {
        "run_name": run_name,
        "secret": secret_info["used_array_sha256"],
        "ciphers": ciphers,
        "codecs": codec_names,
        "modes": modes,
        "cover": str(args.cover) if args.cover else None,
        "stride": args.stride,
        "limit": args.limit,
    }
    state: dict[str, Any] = {"params": params, "elapsed_s": 0.0, "sessions": 0}
    if args.no_resume:
        partial_csv.unlink(missing_ok=True)
    elif partial_csv.is_file():
        old = json.loads(state_path.read_text(encoding="utf-8")) if state_path.is_file() else {}
        if old.get("params") != params:
            raise SystemExit(
                f"{partial_csv} belongs to another configuration (or has no run_state.json); "
                "use --no-resume or another --out-dir"
            )
        state = old
    _, done = _load_partial(partial_csv, expected)
    todo = [e for e in entries if e[0] not in done]

    # ---- ciphers and plaintext sensitivity (fixed secret and key: once per (cipher, codec))
    if args.workers < 1:
        raise SystemExit("--workers must be >= 1")
    levels = {c: (codec_level(icfg, c) if c else None) for c in codecs}
    ctx = CoverContext(
        cfg=cfg, pcfg=pcfg, secret=secret, secret_name=secret_path.name, run_name=run_name,
        ciphers=ciphers, codecs=codecs, modes=modes, levels=levels, sensitivity={},
        cache_chaotic_mask=args.cache_chaotic_mask, matching_seed=matching_seed,
        cover_size=cover_size, max_lsb=max_lsb, interpolation=interpolation,
    )
    ctx.ensure_ciphers()
    ctx.sensitivity = {
        key: plaintext_sensitivity(secret, cipher, key[1], levels[key[1]]) for key, cipher in ctx.static.items()
    }

    state["sessions"] = int(state.get("sessions", 0)) + 1
    state["workers"] = int(args.workers)
    base_elapsed = float(state.get("elapsed_s", 0.0))
    state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
    t_start = time.perf_counter()
    progress = tqdm(total=len(entries), initial=len(entries) - len(todo),
                    desc=f"PF ablation {run_name}", disable=args.quiet)

    # steady-state speed (used by run_all_pf's ETA): time after the first ``workers`` covers,
    # so process start-up and warm-up are excluded
    warm = {"n": 0, "t": None, "rows": 0}

    def _write(rows: list[dict[str, Any]]) -> None:
        block = pd.DataFrame(rows, columns=ABLATION_COLUMNS)
        block.to_csv(partial_csv, mode="a", header=not partial_csv.is_file(), index=False)
        now = time.perf_counter()
        warm["n"] += 1
        if warm["n"] == max(1, int(args.workers)):
            warm["t"] = now
        elif warm["t"] is not None:
            warm["rows"] += len(rows)
            state["steady_s_per_run"] = (now - warm["t"]) / warm["rows"]
        state["elapsed_s"] = base_elapsed + (now - t_start)
        state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
        progress.update(1)

    if args.workers == 1 or len(todo) <= 1:
        for entry in todo:
            _write(process_cover(ctx, entry))
    else:
        worker_ctx = dataclasses.replace(ctx, static=None)  # ciphers are rebuilt in each worker
        with mp.get_context("spawn").Pool(int(args.workers), _worker_init, (worker_ctx,)) as pool:
            for rows in pool.imap_unordered(_worker_task, todo, chunksize=1):
                _write(rows)
    progress.close()
    state["elapsed_s"] = base_elapsed + (time.perf_counter() - t_start)
    state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")

    # ---- final CSV (sorted, complete covers only), summary, manifest
    df, done = _load_partial(partial_csv, expected)
    missing = [e[0] for e in entries if e[0] not in done]
    if missing:
        raise RuntimeError(f"{len(missing)} covers incomplete; re-run the same command to resume")
    order = {
        "cipher": {c: i for i, c in enumerate(ciphers)},
        "codec": {c: i for i, c in enumerate(codec_names)},
        "stego_mode": {m: i for i, m in enumerate(modes)},
    }
    df = df.assign(**{f"_{k}": df[k].map(v) for k, v in order.items()})
    df = df.sort_values(["image_index", "_cipher", "_codec", "_stego_mode"]).drop(
        columns=[f"_{k}" for k in order]
    )
    df = df[ABLATION_COLUMNS]
    df.to_csv(detailed_csv, index=False)
    summary = build_summary(df, ciphers, codec_names, modes)
    summary.to_csv(summary_csv, index=False)
    partial_csv.unlink(missing_ok=True)

    n_runs = int(len(df))
    manifest = build_manifest(
        argv,
        script=SCRIPT,
        files=[detailed_csv, summary_csv],
        extra={
            "run_name": run_name,
            "secret": {**secret_info, "source": fb.get("secret_matlab_source", "")},
            "cover": str(args.cover) if args.cover else "linnaeus5",
            "n_cover_images": len(entries),
            "stride": args.stride,
            "limit": args.limit,
            "image_index_first_last": [entries[0][0], entries[-1][0]] if entries else None,
            "n_rows": n_runs,
            "elapsed_s_total": state["elapsed_s"],
            "sessions": state["sessions"],
            "workers": int(args.workers),
            "seconds_per_run": state["elapsed_s"] / max(1, n_runs),
            "steady_seconds_per_run": state.get("steady_s_per_run"),
            "ciphers": ciphers,
            "codecs": codec_names,
            "codec_levels": {codec_label(c): levels[c] for c in codecs},
            "modes": modes,
            "matching_seed": matching_seed,
            "cells": {f"{c}|{m}": cell_label(c, m) for c in codec_names for m in modes},
            "paper_config": {k: pcfg[k] for k in ("targeted", "kl")},
            "plaintext_sensitivity_cached": True,
        },
    )
    manifest_path = write_manifest(out_dir / "ablation_manifest.json", manifest)
    state_path.unlink(missing_ok=True)

    if not args.quiet:
        cols = ["cipher", "cell", "n_images", "avg_bpp", "avg_num_lsb", "avg_psnr", "avg_psnr_orig",
                "avg_kl_hist", "avg_embed_eff", "avg_rs_phat", "avg_ws_phat", "chi2_flagged_rate"]
        print(f"\n[run_ablation] Detailed CSV: {detailed_csv}")
        print(f"[run_ablation] Summary CSV : {summary_csv}")
        print(f"[run_ablation] Manifest    : {manifest_path}")
        print(f"[run_ablation] {len(entries)} covers, {n_runs} runs, {state['elapsed_s']:.1f} s in total\n")
        with pd.option_context("display.width", 200):
            print(summary[cols].to_string(index=False))
    return detailed_csv, summary_csv, manifest_path


if __name__ == "__main__":
    main()
