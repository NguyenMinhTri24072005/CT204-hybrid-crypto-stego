"""PF-2 (00_SPEC F1): provenance of the secret images and their operating points.

Writes ``results/paper/feedback/secret_provenance.json`` with, for the MATLAB coins and the
old substitute (``secret.png``):

* file path, SHA-256, shape, mean grey level; the mean absolute difference between the two;
* for scenario A (unresized) and B (``feedback.scenario_b_size``, ``INTER_AREA``) and each
  codec of ``configs/improvements.yaml``: the plaintext length given to the cipher
  (``encode_payload``, codec byte included), the compression ratio and, per cipher, the
  ciphertext length, bpp, ``num_lsb`` and whether the 256×256 cover must be scaled up (R2).

Usage (from ``SOURCES/``)::

    .\\.venv\\Scripts\\python.exe -m scripts.paper.secret_provenance
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

from scripts.make_manifest import build_manifest
from src.config import load_config
from src.crypto import create_cipher
from src.improvements.compression import encode_payload, normalize_codec
from src.improvements.config_ext import codec_level, load_improvements_config
from evaluation.config import load_paper_config
from src.pipeline import read_gray
from src.stego.lsb import choose_num_lsb

CODECS = ["none", "zlib", "lzma", "png"]


def _sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def operating_points(
    secret: np.ndarray, cfg: dict[str, Any], icfg: dict[str, Any], ciphers: list[str]
) -> dict[str, Any]:
    cover_h, cover_w = (int(v) for v in cfg["stego"]["cover_size"])
    channels = cover_h * cover_w * 3
    max_lsb = int(cfg["stego"]["max_lsb"])
    raw = np.ascontiguousarray(secret).tobytes()
    out: dict[str, Any] = {}
    for label in CODECS:
        codec = normalize_codec(label)
        level = codec_level(icfg, codec) if codec else None
        plaintext, compressed = encode_payload(raw, secret.shape, codec, level)
        entry: dict[str, Any] = {
            "compressed": bool(compressed),
            "plaintext_len": len(plaintext),
            "compress_ratio": len(raw) / len(plaintext),
            "ciphers": {},
        }
        for name in ciphers:
            ct_len = len(create_cipher(name, cfg).encrypt(plaintext))
            k = choose_num_lsb(channels, 8 * ct_len, max_lsb)
            entry["ciphers"][name] = {
                "ct_len": ct_len,
                "bpp_256": 8 * ct_len / channels,
                "num_lsb": k if k is not None else max_lsb,
                "scaled_up": k is None,
            }
        out[label] = entry
    return out


def main(argv: list[str] | None = None) -> Path:
    p = argparse.ArgumentParser(description="Provenance + operating points of the secret images (PF-2).")
    p.add_argument("--out", type=Path, default=None, help="Default: <feedback.out_dir>/secret_provenance.json")
    p.add_argument("--paper-config", type=Path, default=None)
    args = p.parse_args(list(sys.argv[1:] if argv is None else argv))
    cfg = load_config()
    icfg = load_improvements_config()
    pcfg = load_paper_config(args.paper_config)
    fb = pcfg["feedback"]
    ciphers = [str(c) for c in fb["ciphers"]]
    size_b = tuple(int(v) for v in fb["scenario_b_size"])

    images: dict[str, Any] = {}
    arrays: dict[str, np.ndarray] = {}
    for key, path in (("matlab", Path(fb["secret_matlab"])), ("old_substitute", Path(fb["secret_old"]))):
        img = read_gray(path)
        arrays[key] = img
        images[key] = {
            "path": str(path),
            "sha256": _sha256(path),
            "shape": list(img.shape),
            "mean": float(img.mean()),
            "scenario_A": operating_points(img, cfg, icfg, ciphers),
            "scenario_B": {
                "size": list(size_b),
                "interpolation": "INTER_AREA",
                **operating_points(read_gray(path, size=size_b), cfg, icfg, ciphers),
            },
        }
    images["matlab"]["source"] = fb.get("secret_matlab_source", "")
    a, b = arrays["matlab"], arrays["old_substitute"]
    diff = (
        {"mean_abs_diff": float(np.mean(np.abs(a.astype(np.int16) - b.astype(np.int16)))),
         "identical": bool(np.array_equal(a, b))}
        if a.shape == b.shape
        else {"note": f"shapes differ: {a.shape} vs {b.shape}"}
    )
    out = Path(args.out) if args.out else Path(fb["out_dir"]) / "secret_provenance.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    doc = {
        "images": images,
        "matlab_vs_old": diff,
        "manifest": build_manifest(list(sys.argv[1:] if argv is None else argv),
                                   script="scripts.paper.secret_provenance"),
    }
    out.write_text(json.dumps(doc, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[secret_provenance] {out}")
    for key in ("matlab", "old_substitute"):
        for sc in ("scenario_A", "scenario_B"):
            pts = images[key][sc]
            line = ", ".join(
                f"{c}: ratio {pts[c]['compress_ratio']:.3f} k={pts[c]['ciphers']['aes']['num_lsb']}"
                f"{' R2' if pts[c]['ciphers']['aes']['scaled_up'] else ''}"
                for c in CODECS
            )
            print(f"  {key:15s} {sc}: {line}")
    return out


if __name__ == "__main__":
    main()
