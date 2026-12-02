"""One cover/secret pair through the improvement matrix (I3, run D / R-INT-1).

Matrix: {none, zlib, lzma, png} × {replacement, matching} × 3 ciphers. Outputs to
``results/improvements/single/`` (default):

* ``cover.png``, ``secret.png``;
* ``<cipher>_<codec>_encrypted.png`` — 2D view of the ciphertext (display only; when
  compressed it is ``(ceil(ct_len / W), W)`` with at most ``W - 1`` zero pad bytes);
* ``<cipher>_<codec>_<mode>_stego.png`` — lossless stego images (re-read for decoding);
* ``fig_<codec>_grid.png`` — per codec: encrypted view, **ciphertext histogram computed from
  ``res.ciphertext_1d``** (exactly ``ct_len`` bytes, never the zero-padded view), stego
  histograms for replacement and matching;
* ``improvements_single.csv`` (same columns as the benchmark) + ``improvements_single_manifest.json``.

Usage (from ``SOURCES/``)::

    .\\.venv\\Scripts\\python.exe -m scripts.run_improvements_single
    .\\.venv\\Scripts\\python.exe -m scripts.run_improvements_single --secret-size 156 156
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from scripts.make_manifest import build_manifest, write_manifest
from scripts.run_improvements_benchmark import ALL_COLUMNS, build_row, codec_label
from scripts.run_single import _ensure_cover
from src.config import load_config
from src.crypto import create_cipher
from src.improvements.compression import normalize_codec
from src.improvements.config_ext import codec_level, load_improvements_config
from src.improvements.lsb_matching import check_stego_mode
from src.improvements.pipeline_ext import PipelineExtResult, run_pipeline_ext
from src.pipeline import ensure_secret_gray, save_gray_png, save_stego_png

_HIST_COLOR = "#1f3b4d"
_MATCH_COLOR = "#b45309"
_TITLES = {"3des": "3DES", "aes": "AES-128", "chaotic": "Chaotic + PRNG"}


def _hist(ax: plt.Axes, values: np.ndarray, title: str, color: str = _HIST_COLOR) -> None:
    counts = np.bincount(np.asarray(values, dtype=np.uint8).reshape(-1), minlength=256)
    ax.bar(np.arange(256), counts, width=1.0, color=color, edgecolor="none")
    ax.set_xlim(-0.5, 255.5)
    ax.set_title(title, fontsize=9)
    ax.tick_params(labelsize=7)


def save_codec_grid(
    codec: str,
    by_cipher: dict[str, dict[str, PipelineExtResult]],
    out_path: Path,
) -> Path:
    """Rows: encrypted view, ciphertext histogram (1D, ct_len bytes), stego histograms."""
    names = list(by_cipher)
    fig, axes = plt.subplots(4, len(names), figsize=(4.0 * len(names), 11.5), constrained_layout=True)
    axes = np.asarray(axes).reshape(4, len(names))
    for col, name in enumerate(names):
        modes = by_cipher[name]
        ref = modes.get("replacement") or next(iter(modes.values()))
        head = _TITLES.get(name, name)
        state = "compressed" if ref.compressed else "raw"
        axes[0, col].imshow(ref.encrypted_view, cmap="gray", vmin=0, vmax=255, aspect="auto")
        axes[0, col].set_title(
            f"{head} + {codec} ({state})\nct_len = {ref.ct_len} B, k = {ref.embed.num_lsb}, "
            f"{'scaled' if ref.embed.was_scaled_up else 'no scale-up'}",
            fontsize=9,
            fontweight="bold",
        )
        axes[0, col].axis("off")
        _hist(axes[1, col], ref.ciphertext_1d, f"Ciphertext histogram ({ref.ct_len} bytes)")
        for row, mode in ((2, "replacement"), (3, "matching")):
            res = modes.get(mode)
            if res is None:
                axes[row, col].axis("off")
                continue
            color = _HIST_COLOR if mode == "replacement" else _MATCH_COLOR
            _hist(axes[row, col], res.stego_rgb, f"Stego histogram – {mode} (χ² p = {res.chi2_p:.3g})", color)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Improvement matrix on one cover/secret pair.")
    p.add_argument("--config", type=Path, default=None, help="Core YAML config (default.yaml).")
    p.add_argument("--improvements-config", type=Path, default=None, help="improvements.yaml path.")
    p.add_argument("--cover", type=Path, default=None, help="RGB cover (default: sample cover.jpg).")
    p.add_argument("--secret", type=Path, default=None, help="Grayscale secret (default: coins 246x300).")
    p.add_argument("--secret-size", type=int, nargs=2, metavar=("H", "W"), default=None, help="Resize secret.")
    p.add_argument("--ciphers", nargs="+", default=None, help="Default: benchmark.ciphers.")
    p.add_argument("--codecs", nargs="+", default=None, help="Default: benchmark_ext.codecs.")
    p.add_argument("--modes", nargs="+", default=None, help="Default: benchmark_ext.modes.")
    p.add_argument("--out-dir", type=Path, default=None, help="Default: <results_dir>/improvements/single.")
    p.add_argument("--cache-chaotic-mask", action="store_true", help="Pre-cache chaotic keystream (BM-10).")
    p.add_argument("--quiet", action="store_true", help="No console summary.")
    return p


def main(argv: list[str] | None = None) -> Path:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)
    icfg = load_improvements_config(args.improvements_config)
    stego_cfg, ext_cfg = cfg["stego"], icfg["benchmark_ext"]

    out_dir = Path(args.out_dir) if args.out_dir else Path(cfg["paths"]["results_dir"]) / "improvements" / "single"
    out_dir.mkdir(parents=True, exist_ok=True)
    cipher_names = [str(c) for c in (args.ciphers or cfg["benchmark"]["ciphers"])]
    codecs = [normalize_codec(c) for c in (args.codecs or ext_cfg["codecs"])]
    modes = [check_stego_mode(m) for m in (args.modes or ext_cfg["modes"])]
    seed = int(icfg["stego_ext"]["matching_seed"])  # image_index = 0

    cover_path = Path(args.cover) if args.cover else Path(cfg["paths"]["sample_dir"]) / "cover.jpg"
    secret_path = Path(args.secret) if args.secret else Path(cfg["secret"]["path"])
    cfg_resize = cfg["secret"].get("resize")
    secret_size = (
        (int(args.secret_size[0]), int(args.secret_size[1]))
        if args.secret_size
        else (tuple(cfg_resize) if cfg_resize else None)
    )
    cover_rgb = _ensure_cover(cover_path, cfg, tuple(stego_cfg["cover_size"]))
    secret = ensure_secret_gray(secret_path, secret_size)
    save_stego_png(out_dir / "cover.png", cover_rgb)
    save_gray_png(out_dir / "secret.png", secret)

    rows: list[dict[str, Any]] = []
    grids: dict[str, dict[str, dict[str, PipelineExtResult]]] = {}
    for codec in codecs:
        label = codec_label(codec)
        level = codec_level(icfg, codec) if codec else None
        for name in cipher_names:
            cipher = create_cipher(name, cfg, cache_chaotic_mask=args.cache_chaotic_mask)
            cipher.warmup()
            for mode in modes:
                res = run_pipeline_ext(
                    secret,
                    cover_rgb,
                    cipher,
                    codec=codec,
                    level=level,
                    stego_mode=mode,
                    rng=np.random.default_rng(seed),
                    max_lsb=int(stego_cfg["max_lsb"]),
                    interpolation=str(stego_cfg.get("scale_up_interpolation", "cubic")),
                    stego_path=out_dir / f"{cipher.name}_{label}_{mode}_stego.png",
                    compute_metrics=True,
                    warmup=True,
                )
                if not res.is_exact:
                    raise RuntimeError(f"recovery failed for {cipher.name}/{label}/{mode}")
                grids.setdefault(label, {}).setdefault(cipher.name, {})[mode] = res
                rows.append(
                    build_row(
                        res,
                        image_index=0,
                        split="sample",
                        class_name="",
                        image_name=cover_path.name,
                        secret_name=secret_path.name,
                    )
                )
            first = grids[label][cipher.name][modes[0]]
            save_gray_png(out_dir / f"{cipher.name}_{label}_encrypted.png", first.encrypted_view)

    figures = [save_codec_grid(label, by_cipher, out_dir / f"fig_{label}_grid.png") for label, by_cipher in grids.items()]

    df = pd.DataFrame(rows, columns=ALL_COLUMNS)
    csv_path = out_dir / "improvements_single.csv"
    df.to_csv(csv_path, index=False)
    manifest = build_manifest(
        argv,
        script="scripts.run_improvements_single",
        files=[csv_path, *figures],
        extra={
            "cover": str(cover_path),
            "secret": str(secret_path),
            "secret_shape": list(secret.shape),
            "matching_seed": seed,
            "ciphers": cipher_names,
            "codecs": [codec_label(c) for c in codecs],
            "modes": modes,
        },
    )
    manifest_path = write_manifest(out_dir / "improvements_single_manifest.json", manifest)

    if not args.quiet:
        cols = [
            "cipher", "codec", "stego_mode", "compressed", "ct_len", "compress_ratio", "num_lsb",
            "was_scaled_up", "bpp", "change_rate", "psnr", "chi2_p", "exact_recovery",
        ]
        print(f"\n[run_improvements_single] Outputs : {out_dir}")
        print(f"[run_improvements_single] Manifest: {manifest_path}")
        print(f"[run_improvements_single] Secret {secret.shape[0]}x{secret.shape[1]}, cover {cover_rgb.shape[0]}x{cover_rgb.shape[1]}\n")
        with pd.option_context("display.width", 200, "display.precision", 4):
            print(df[cols].to_string(index=False))
    return out_dir


if __name__ == "__main__":
    main()
