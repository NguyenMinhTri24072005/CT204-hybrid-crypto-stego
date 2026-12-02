"""Phase 7 / I2 tests: src/improvements/lsb_matching.py (05_TEST_RULES §R-LSBM-1..7).

Small covers and random ciphertexts keep these tests fast; one test uses the sample cover.
Capacity of a 64x64x3 cover: (12288 - 128) bits per LSB = 1520 bytes per LSB.
"""

from __future__ import annotations

import ast
import copy
import inspect

import numpy as np
import pytest

from src.config import load_config
from src.improvements import lsb_matching
from src.improvements.lsb_matching import (
    STEGO_MODES,
    apply_matching,
    change_rate,
    embed_ext,
    payload_extent,
    resolve_rng,
)
from src.metrics import mse
from src.pipeline import read_rgb
from src.stego.lsb import HEADER_BITS, embed, extract

SHAPE = (10, 10)  # secret shape written in the header (not checked against ct_len)

# (label, ciphertext length) for a 64x64 cover: k=1, k=2, k=3, scaled up
CASES = [("k1", 1000, 1, False), ("k2", 2500, 2, False), ("k3", 4000, 3, False), ("scaled", 5000, 3, True)]


def _cover(h: int = 64, w: int = 64, seed: int = 0) -> np.ndarray:
    return np.random.default_rng(seed).integers(0, 256, (h, w, 3), dtype=np.uint8)


def _smooth_cover(h: int = 64, w: int = 64) -> np.ndarray:
    y, x = np.mgrid[0:h, 0:w]
    base = (x * 4 + y * 3) % 256
    return np.dstack([base, (base + 85) % 256, (base + 170) % 256]).astype(np.uint8)


def _ct(n: int, seed: int = 1) -> bytes:
    return np.random.default_rng(seed).integers(0, 256, n, dtype=np.uint8).tobytes()


def _pair(cover: np.ndarray, n: int, seed: int = 3):
    rep = embed(cover, _ct(n), SHAPE)
    mat = apply_matching(rep, np.random.default_rng(seed))
    return rep, mat


# ------------------------------------------------------------------------------ R-LSBM-1
@pytest.mark.parametrize("cover_kind", ["random", "smooth"])
@pytest.mark.parametrize("label,n,k,scaled", CASES)
def test_lsbm1_extract_identical(label, n, k, scaled, cover_kind):
    cover = _cover() if cover_kind == "random" else _smooth_cover()
    rep, mat = _pair(cover, n)
    assert rep.num_lsb == k and rep.was_scaled_up == scaled
    assert extract(mat.stego_rgb) == extract(rep.stego_rgb)
    assert extract(mat.stego_rgb)[0] == _ct(n)
    # only stego_rgb differs between the two EmbedResults
    for f in ("num_lsb", "secret_shape", "ciphertext_len", "was_scaled_up"):
        assert getattr(mat, f) == getattr(rep, f)
    assert np.array_equal(mat.cover_used_rgb, rep.cover_used_rgb)
    assert mat.stego_rgb.shape == rep.stego_rgb.shape and mat.stego_rgb.dtype == np.uint8


def test_lsbm1_real_cover_ciphertext_sizes():
    cfg = load_config()
    cover = read_rgb(cfg["paths"]["sample_dir"] / "cover.jpg", size=(256, 256))
    for n, k in ((24344, 1), (40000, 2), (70000, 3)):
        rep, mat = _pair(cover, n)
        assert rep.num_lsb == k
        assert extract(mat.stego_rgb) == extract(rep.stego_rgb)


# ------------------------------------------------------------------------------ R-LSBM-2 / 3
def test_lsbm2_k1_max_change_is_one():
    rep, mat = _pair(_cover(), 1000)
    diff = np.abs(mat.stego_rgb.astype(np.int16) - mat.cover_used_rgb.astype(np.int16))
    assert diff.max() == 1


@pytest.mark.parametrize("cover_kind", ["random", "smooth", "sample"])
def test_lsbm3_k1_same_positions_rate_and_mse(cover_kind):
    if cover_kind == "sample":
        cover = read_rgb(load_config()["paths"]["sample_dir"] / "cover.jpg", size=(256, 256))
        n = 24344
    else:
        cover = _cover() if cover_kind == "random" else _smooth_cover()
        n = 1500
    rep, mat = _pair(cover, n)
    assert rep.num_lsb == 1
    changed_rep = rep.stego_rgb != rep.cover_used_rgb
    changed_mat = mat.stego_rgb != mat.cover_used_rgb
    assert np.array_equal(changed_rep, changed_mat)
    assert change_rate(mat.cover_used_rgb, mat.stego_rgb) == change_rate(
        rep.cover_used_rgb, rep.stego_rgb
    )
    assert mse(mat.cover_used_rgb, mat.stego_rgb) == mse(rep.cover_used_rgb, rep.stego_rgb)
    # it is really matching: some changed values went the "other" way (+1 on odd / -1 on even)
    assert not np.array_equal(mat.stego_rgb, rep.stego_rgb)


def test_header_region_is_pm1_even_when_payload_is_opap():
    rep, mat = _pair(_cover(), 4000)  # k = 3 payload, header still 1 LSB
    c = rep.cover_used_rgb.reshape(-1)[:HEADER_BITS].astype(np.int16)
    m = mat.stego_rgb.reshape(-1)[:HEADER_BITS].astype(np.int16)
    s = rep.stego_rgb.reshape(-1)[:HEADER_BITS].astype(np.int16)
    assert np.abs(m - c).max() <= 1
    assert np.array_equal(m != c, s != c)


# ------------------------------------------------------------------------------ R-LSBM-4
@pytest.mark.parametrize("cover_kind", ["random", "smooth", "extremes"])
@pytest.mark.parametrize("label,n,k,scaled", [c for c in CASES if c[2] >= 2])
def test_lsbm4_opap_bounds(label, n, k, scaled, cover_kind):
    if cover_kind == "random":
        cover = _cover()
    elif cover_kind == "smooth":
        cover = _smooth_cover()
    else:  # many values next to 0 / 255 to exercise the clipped candidates
        rng = np.random.default_rng(5)
        cover = rng.choice(np.array([0, 1, 2, 3, 252, 253, 254, 255], np.uint8), (64, 64, 3))
    rep, mat = _pair(cover, n)
    assert rep.num_lsb == k
    c = mat.cover_used_rgb.astype(np.int16)
    d_mat = np.abs(mat.stego_rgb.astype(np.int16) - c)
    d_rep = np.abs(rep.stego_rgb.astype(np.int16) - c)
    half = 1 << (k - 1)
    flat_c = c.reshape(-1)
    payload = np.zeros(flat_c.size, dtype=bool)
    payload[HEADER_BITS : HEADER_BITS + payload_extent(rep)] = True
    interior = (flat_c >= half) & (flat_c <= 255 - half)
    assert d_mat.reshape(-1)[payload & interior].max(initial=0) <= half
    assert np.all(d_mat <= d_rep)
    assert d_rep.max() <= (1 << k) - 1
    assert mse(mat.cover_used_rgb, mat.stego_rgb) <= mse(rep.cover_used_rgb, rep.stego_rgb)


def test_opap_tie_break_uses_rng():
    """|s - c| = 2^(k-1) is a tie between s and s ± 2^k; both outcomes must appear."""
    k, n = 2, 2500
    cover = np.full((64, 64, 3), 130, dtype=np.uint8)
    rep = embed(cover, _ct(n), SHAPE)
    assert rep.num_lsb == k
    outs = [apply_matching(rep, seed).stego_rgb for seed in (1, 2)]
    c = rep.cover_used_rgb.reshape(-1).astype(np.int16)
    s = rep.stego_rgb.reshape(-1).astype(np.int16)
    region = slice(HEADER_BITS, HEADER_BITS + payload_extent(rep))
    tie = np.abs(s[region] - c[region]) == 2
    assert tie.any()
    chosen = outs[0].reshape(-1)[region].astype(np.int16)[tie]
    assert set(np.unique(chosen - c[region][tie])) == {-2, 2}
    assert not np.array_equal(outs[0], outs[1])


# ------------------------------------------------------------------------------ R-LSBM-5
@pytest.mark.parametrize("fill", ["zeros", "full", "checker"])
@pytest.mark.parametrize("label,n,k,scaled", CASES)
def test_lsbm5_saturated_covers(fill, label, n, k, scaled):
    if fill == "zeros":
        cover = np.zeros((64, 64, 3), dtype=np.uint8)
    elif fill == "full":
        cover = np.full((64, 64, 3), 255, dtype=np.uint8)
    else:
        y, x = np.mgrid[0:64, 0:64]
        cover = np.repeat((((x + y) % 2) * 255).astype(np.uint8)[..., None], 3, axis=2)
    rep, mat = _pair(cover, n)
    assert mat.stego_rgb.dtype == np.uint8
    assert extract(mat.stego_rgb) == extract(rep.stego_rgb)
    diff_mat = np.abs(mat.stego_rgb.astype(np.int16) - mat.cover_used_rgb.astype(np.int16))
    diff_rep = np.abs(rep.stego_rgb.astype(np.int16) - rep.cover_used_rgb.astype(np.int16))
    assert np.all(diff_mat <= diff_rep)  # no wrap-around (a wrap would be a jump of 255)
    if not scaled:  # cubic up-scaling may create in-between values
        cu = mat.cover_used_rgb
        assert np.all(mat.stego_rgb[cu == 0] <= (1 << k) - 1)
        assert np.all(mat.stego_rgb[cu == 255] >= 256 - (1 << k))


# ------------------------------------------------------------------------------ R-LSBM-6
@pytest.mark.parametrize("label,n,k,scaled", CASES)
def test_lsbm6_determinism(label, n, k, scaled):
    rep = embed(_cover(), _ct(n), SHAPE)
    a = apply_matching(rep, np.random.default_rng(11))
    b = apply_matching(rep, np.random.default_rng(11))
    c = apply_matching(rep, 11)  # int seed == default_rng(seed)
    d = apply_matching(rep, np.random.default_rng(12))
    assert np.array_equal(a.stego_rgb, b.stego_rgb) and np.array_equal(a.stego_rgb, c.stego_rgb)
    assert not np.array_equal(a.stego_rgb, d.stego_rgb)
    assert extract(d.stego_rgb) == extract(a.stego_rgb) == extract(rep.stego_rgb)


@pytest.mark.parametrize("label,n,k,scaled", CASES)
def test_lsbm6_replacement_mode_equals_lsb_embed(label, n, k, scaled):
    cover = _cover()
    ref = embed(cover, _ct(n), SHAPE)
    got = embed_ext(cover, _ct(n), SHAPE, mode="replacement", rng=99)
    assert np.array_equal(got.stego_rgb, ref.stego_rgb)
    for f in ("num_lsb", "secret_shape", "ciphertext_len", "was_scaled_up"):
        assert getattr(got, f) == getattr(ref, f)
    assert np.array_equal(got.cover_used_rgb, ref.cover_used_rgb)
    mat = embed_ext(cover, _ct(n), SHAPE, mode="matching", rng=99)
    assert np.array_equal(mat.stego_rgb, apply_matching(ref, 99).stego_rgb)


def test_rng_none_uses_config_seed():
    rep = embed(_cover(), _ct(1000), SHAPE)
    from src.improvements.config_ext import load_improvements_config

    cfg_seed = load_improvements_config()["stego_ext"]["matching_seed"]
    assert np.array_equal(apply_matching(rep, None).stego_rgb, apply_matching(rep, cfg_seed).stego_rgb)


def test_rng_order_header_first():
    """The rng draws header signs first: the header part equals a manual ±1 with fresh draws."""
    rep = embed(_cover(), _ct(1000), SHAPE)
    mat = apply_matching(rep, np.random.default_rng(21))
    c = rep.cover_used_rgb.reshape(-1)[:HEADER_BITS].astype(np.int16)
    s = rep.stego_rgb.reshape(-1)[:HEADER_BITS].astype(np.int16)
    changed = np.flatnonzero(s != c)
    sign = np.random.default_rng(21).choice(np.array([-1, 1], np.int16), size=changed.size)
    sign[c[changed] == 0] = 1
    sign[c[changed] == 255] = -1
    expected = s.copy()
    expected[changed] = c[changed] + sign
    assert np.array_equal(mat.stego_rgb.reshape(-1)[:HEADER_BITS], expected)


@pytest.mark.parametrize("bad", ["7", 1.5, True, object()])
def test_resolve_rng_rejects_bad_types(bad):
    with pytest.raises(TypeError):
        resolve_rng(bad)


def test_embed_ext_unknown_mode():
    with pytest.raises(ValueError):
        embed_ext(_cover(), _ct(100), SHAPE, mode="opap")
    assert STEGO_MODES == ("replacement", "matching")


# ------------------------------------------------------------------------------ R-LSBM-7
@pytest.mark.parametrize("label,n,k,scaled", CASES)
def test_lsbm7_inputs_not_modified(label, n, k, scaled):
    cover = _cover()
    cover_copy = cover.copy()
    rep = embed(cover, _ct(n), SHAPE)
    snapshot = copy.deepcopy(rep)
    mat = apply_matching(rep, 5)
    assert np.array_equal(cover, cover_copy)
    assert np.array_equal(rep.stego_rgb, snapshot.stego_rgb)
    assert np.array_equal(rep.cover_used_rgb, snapshot.cover_used_rgb)
    assert mat is not rep and mat.stego_rgb is not rep.stego_rgb
    assert not np.shares_memory(mat.stego_rgb, rep.stego_rgb)


def test_change_rate():
    a = np.zeros((2, 2, 3), np.uint8)
    b = a.copy()
    b[0, 0, 0] = 1
    b[1, 1, 2] = 255
    assert change_rate(a, a) == 0.0
    assert change_rate(a, b) == pytest.approx(2 / 12)
    with pytest.raises(ValueError):
        change_rate(a, b[:1])


# ------------------------------------------------------------------------------ R2.6
def test_lsb_matching_module_has_no_python_loops():
    """R2.6: no Python loops over pixels/bits anywhere in lsb_matching.py (as test_lsb.py)."""
    tree = ast.parse(inspect.getsource(lsb_matching))
    loops = [
        type(n).__name__
        for n in ast.walk(tree)
        if isinstance(n, (ast.For, ast.While, ast.AsyncFor, ast.comprehension))
    ]
    assert loops == []
