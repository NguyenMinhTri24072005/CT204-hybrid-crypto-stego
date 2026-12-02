"""Loader for ``configs/improvements.yaml`` (Phase 7, 01_SPEC_COMPRESSION §4.3).

``configs/default.yaml`` stays untouched; the improvement parameters live in their own
file and are read through the existing :func:`src.config.load_config`. Missing keys are
filled from :data:`DEFAULT_IMPROVEMENTS` so an old or partial YAML keeps working.

Lookup when ``path`` is ``None``:
1. inside a PyInstaller bundle (``sys.frozen`` and ``sys._MEIPASS``):
   ``Path(sys._MEIPASS) / "configs" / "improvements.yaml"``;
2. otherwise ``SOURCES/configs/improvements.yaml``;
3. if that default file does not exist (e.g. an older bundle that only ships
   ``default.yaml``), a deep copy of :data:`DEFAULT_IMPROVEMENTS` is returned.

An explicit ``path`` that does not exist raises :class:`FileNotFoundError`.
"""

from __future__ import annotations

import copy
import sys
from pathlib import Path
from typing import Any

from src.config import PROJECT_ROOT, load_config

IMPROVEMENTS_RELATIVE = Path("configs") / "improvements.yaml"

#: Mirror of configs/improvements.yaml — every feature OFF by default (R1.5, D6).
DEFAULT_IMPROVEMENTS: dict[str, Any] = {
    "compression": {
        "enabled": False,
        "codec": "zlib",
        "zlib_level": 9,
        "lzma_preset": 9,
        "png_level": 9,
    },
    "stego_ext": {
        "mode": "replacement",
        "matching_seed": 7,
    },
    "benchmark_ext": {
        "codecs": ["none", "zlib", "lzma", "png"],
        "modes": ["replacement", "matching"],
        "secret_mode": "fixed",
        "csv_name": "improvements_results.csv",
    },
}

#: Config key holding the compression level of each codec.
CODEC_LEVEL_KEYS: dict[str, str] = {
    "zlib": "zlib_level",
    "lzma": "lzma_preset",
    "png": "png_level",
}


def default_improvements_path() -> Path:
    """``_MEIPASS/configs/improvements.yaml`` when frozen, else ``SOURCES/configs/...``."""
    meipass = getattr(sys, "_MEIPASS", None)
    if getattr(sys, "frozen", False) and meipass:
        return Path(meipass).resolve() / IMPROVEMENTS_RELATIVE
    return PROJECT_ROOT / IMPROVEMENTS_RELATIVE


def _deep_merge(defaults: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    """Return ``defaults`` updated recursively with ``override`` (inputs are not modified)."""
    out = copy.deepcopy(defaults)
    for key, value in (override or {}).items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _deep_merge(out[key], value)
        else:
            out[key] = copy.deepcopy(value)
    return out


def load_improvements_config(path: str | Path | None = None) -> dict[str, Any]:
    """Load the improvements config, filling every missing key with its default."""
    if path is None:
        config_path = default_improvements_path()
        if not config_path.is_file():
            return copy.deepcopy(DEFAULT_IMPROVEMENTS)
    else:
        config_path = Path(path)
        if not config_path.is_file():
            raise FileNotFoundError(config_path)
    loaded = load_config(config_path)
    return _deep_merge(DEFAULT_IMPROVEMENTS, loaded)


def codec_level(cfg: dict[str, Any], codec: str) -> int:
    """Compression level configured for ``codec`` ('zlib' | 'lzma' | 'png')."""
    key = CODEC_LEVEL_KEYS.get(str(codec).strip().lower())
    if key is None:
        raise ValueError(f"unknown codec {codec!r}; expected one of {sorted(CODEC_LEVEL_KEYS)}")
    section = cfg.get("compression") or {}
    return int(section.get(key, DEFAULT_IMPROVEMENTS["compression"][key]))


def selected_codec(cfg: dict[str, Any]) -> str | None:
    """Codec to use according to ``compression.enabled`` / ``compression.codec`` (None = off)."""
    section = cfg.get("compression") or {}
    if not section.get("enabled", False):
        return None
    codec = str(section.get("codec", DEFAULT_IMPROVEMENTS["compression"]["codec"])).lower()
    return None if codec == "none" else codec
