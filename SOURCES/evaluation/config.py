"""Loader of ``configs/paper.yaml`` (Phase 8), filling missing keys with defaults.

Relative paths under ``feedback`` (``secret_matlab``, ``secret_old``, ``out_dir``) are
resolved against ``SOURCES/`` so scripts work from any working directory.
"""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]  # SOURCES/
PAPER_CONFIG_PATH = PROJECT_ROOT / "configs" / "paper.yaml"

DEFAULT_PAPER: dict[str, Any] = {
    "feedback": {
        "secret_matlab": "data/sample/secret_matlab_coins.png",
        "secret_matlab_source": "",
        "secret_old": "data/sample/secret.png",
        "scenario_b_size": [156, 156],
        "ciphers": ["3des", "aes", "chaotic"],
        "codecs": ["none", "png"],
        "modes": ["replacement", "matching"],
        "out_dir": "results/paper/feedback",
        "psnr_orig_interpolation": "area",
    },
    "targeted": {"rgb_aggregate": "mean", "ws_variance_offset": 5.0},
    "kl": {"eps": 1e-10},
    "detection": {"n_splits": 10, "train_fraction": 0.5, "seed": 2026},
    "stats": {
        "bootstrap_n": 10000,
        "bootstrap_n_auc": 2000,
        "ci_level": 0.95,
        "seed": 2026,
        "close_rel_tol": 0.01,
    },
}

_PATH_KEYS = ("secret_matlab", "secret_old", "out_dir")


def _deep_merge(defaults: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    out = copy.deepcopy(defaults)
    for key, value in (override or {}).items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _deep_merge(out[key], value)
        else:
            out[key] = copy.deepcopy(value)
    return out


def resolve_path(value: str | Path) -> Path:
    """Absolute path; relative values are taken from ``SOURCES/``."""
    p = Path(value)
    return p if p.is_absolute() else (PROJECT_ROOT / p).resolve()


def load_paper_config(path: str | Path | None = None) -> dict[str, Any]:
    """Load ``configs/paper.yaml`` (or ``path``) merged over :data:`DEFAULT_PAPER`."""
    config_path = Path(path) if path is not None else PAPER_CONFIG_PATH
    if path is not None and not config_path.is_file():
        raise FileNotFoundError(config_path)
    loaded: dict[str, Any] = {}
    if config_path.is_file():
        with open(config_path, encoding="utf-8") as fh:
            loaded = yaml.safe_load(fh) or {}
    cfg = _deep_merge(DEFAULT_PAPER, loaded)
    for key in _PATH_KEYS:
        cfg["feedback"][key] = resolve_path(cfg["feedback"][key])
    return cfg


__all__ = ["DEFAULT_PAPER", "PAPER_CONFIG_PATH", "PROJECT_ROOT", "load_paper_config", "resolve_path"]
