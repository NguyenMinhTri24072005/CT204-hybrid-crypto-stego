"""Phase 7 / I1 tests: src/improvements/pipeline_ext.py (05_TEST_RULES §R-REG, §R-COMP).

* R-REG-1  run_pipeline_ext(codec=None, "replacement") == run_pipeline (3 ciphers).
* R-REG-2  (slow) baseline rerun with --limit 200 matches the official CSV.
* R-REG-3  no Phase 1–4 core file differs from tag v1.0-baseline.
* R-COMP-2 end-to-end 3 codecs × 3 ciphers × stego modes (incl. save_stego_png -> read_rgb).
* R-COMP-3 raw fallback gives the baseline ciphertext.
* R-COMP-7 wrong key with compression never returns a "successful" image.
* R-COMP-8 validity of the new metrics, encrypted_view shape and entropy on ct_len bytes.
"""

from __future__ import annotations

import math
import shutil
import subprocess
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
import pytest

from src.config import PROJECT_ROOT, load_config
from src.crypto import CIPHER_NAMES, ciphertext_to_image_view, create_cipher
from src.improvements.compression import (
    CODECS,
    CompressingCipher,
    CompressionError,
    encode_payload,
)
from src.improvements.pipeline_ext import (
    STEGO_MODES,
    SUPPORTED_STEGO_MODES,
    PipelineExtResult,
    change_rate,
    ciphertext_bytes_1d,
    encrypted_display_view,
    hide_ext,
    payload_bpp,
    perturb_center_pixel,
    plaintext_sensitivity,
    reveal_ext,
    run_pipeline_ext,
)
from src.metrics import npcr, shannon_entropy, uaci
from src.pipeline import (
    PipelineResult,
    hide,
    read_gray,
    read_rgb,
    reveal,
    run_pipeline,
    save_stego_png,
)

BASELINE_METRIC_KEYS = (
    "mse",
    "psnr",
    "ssim",
    "npcr_enc",
    "uaci_enc",
    "corr_enc",
    "entropy_enc",
    "npcr_stego",
    "uaci_stego",
    "corr_stego",
    "entropy_stego",
)
NEW_METRIC_KEYS = ("enc_overlap_n", "npcr_ps", "uaci_ps", "chi2_p", "chi2_p_cover")


@pytest.fixture(scope="module")
def cfg():
    return load_config()


@pytest.fixture(scope="module")
def coins(cfg) -> np.ndarray:
    return read_gray(cfg["secret"]["path"])  # 246x300


@pytest.fixture(scope="module")
def coins_156(coins) -> np.ndarray:
    return cv2.resize(coins, (156, 156), interpolation=cv2.INTER_AREA)


@pytest.fixture(scope="module")
def cover(cfg) -> np.ndarray:
    return read_rgb(cfg["paths"]["sample_dir"] / "cover.jpg", size=tuple(cfg["stego"]["cover_size"]))


def _stego_mode_params():
    return list(STEGO_MODES)  # every mode runs since I2 (no skip left)


def test_all_stego_modes_supported():
    assert SUPPORTED_STEGO_MODES == STEGO_MODES == ("replacement", "matching")


# ------------------------------------------------------------------------------ R-REG-1
@pytest.mark.parametrize("secret_name", ["coins", "coins_156"])
@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_reg1_ext_equals_baseline(request, cfg, cover, name, secret_name, tmp_path):
    secret = request.getfixturevalue(secret_name)
    base = run_pipeline(
        secret, cover, create_cipher(name, cfg), stego_path=tmp_path / "base.png"
    )
    ext = run_pipeline_ext(
        secret,
        cover,
        create_cipher(name, cfg),
        codec=None,
        stego_mode="replacement",
        stego_path=tmp_path / "ext.png",
    )
    assert isinstance(ext, PipelineResult) and isinstance(ext, PipelineExtResult)
    assert ext.cipher_name == base.cipher_name
    assert ext.ciphertext == base.ciphertext
    assert np.array_equal(ext.stego_rgb, base.stego_rgb)
    assert np.array_equal(ext.embed.stego_rgb, base.embed.stego_rgb)
    assert np.array_equal(ext.cover_used_rgb, base.cover_used_rgb)
    assert np.array_equal(ext.encrypted_view, base.encrypted_view)
    assert np.array_equal(ext.recovered, base.recovered) and ext.is_exact
    assert ext.embed.num_lsb == base.embed.num_lsb
    assert ext.embed.was_scaled_up == base.embed.was_scaled_up
    assert (tmp_path / "ext.png").read_bytes() == (tmp_path / "base.png").read_bytes()
    for key in BASELINE_METRIC_KEYS:
        assert ext.metrics[key] == pytest.approx(base.metrics[key], abs=1e-12, rel=0), key
    assert set(ext.metrics) == set(base.metrics) | set(NEW_METRIC_KEYS)
    assert ext.codec is None and ext.compressed is False and ext.stego_mode == "replacement"
    assert ext.raw_len == ext.blob_len == secret.size and ext.compress_ratio == 1.0
    assert ext.metrics["enc_overlap_n"] == secret.size


@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_reg1_hide_ext_and_core_are_interchangeable(cfg, coins_156, cover, name):
    cipher = create_cipher(name, cfg)
    ct_core, emb_core = hide(coins_156, cover, cipher)
    res = hide_ext(coins_156, cover, cipher, codec=None)
    assert res.ciphertext == ct_core
    assert np.array_equal(res.embed.stego_rgb, emb_core.stego_rgb)
    # old stego -> new reveal, new stego -> old reveal (backward compatibility)
    assert np.array_equal(reveal_ext(emb_core.stego_rgb, cipher).recovered, coins_156)
    assert np.array_equal(reveal(res.embed.stego_rgb, cipher), coins_156)


def test_reg1_old_stego_png_still_decodes(cfg):
    path = PROJECT_ROOT / "results" / "single" / "aes_stego.png"
    if not path.is_file():
        pytest.skip("results/single/aes_stego.png not present")
    out = reveal_ext(read_rgb(path), create_cipher("aes", cfg))
    assert out.was_compressed is False and out.codec is None
    assert np.array_equal(out.recovered, reveal(read_rgb(path), create_cipher("aes", cfg)))


# ------------------------------------------------------------------------------ R-COMP-2
@pytest.mark.parametrize("stego_mode", _stego_mode_params())
@pytest.mark.parametrize("codec", CODECS)
@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_comp2_end_to_end_via_png(cfg, coins, cover, name, codec, stego_mode, tmp_path):
    cipher = create_cipher(name, cfg)
    res = hide_ext(coins, cover, cipher, codec=codec, stego_mode=stego_mode, rng=7)
    assert res.compressed is True and res.codec == codec
    path = save_stego_png(tmp_path / f"{name}_{codec}.png", res.embed.stego_rgb)
    stego = read_rgb(path)
    assert np.array_equal(stego, res.embed.stego_rgb)
    # receiver: a fresh cipher object with the same key, no compression option given
    out = reveal_ext(stego, create_cipher(name, cfg))
    assert np.array_equal(out.recovered, coins)
    assert out.was_compressed is True and out.codec == codec
    assert out.secret_shape == coins.shape and out.ct_len == len(res.ciphertext)
    assert out.plaintext_len == res.blob_len < coins.size


@pytest.mark.parametrize("stego_mode", _stego_mode_params())
@pytest.mark.parametrize("codec", CODECS)
@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_comp2_run_pipeline_ext_exact(cfg, coins_156, cover, name, codec, stego_mode, tmp_path):
    res = run_pipeline_ext(
        coins_156,
        cover,
        create_cipher(name, cfg),
        codec=codec,
        stego_mode=stego_mode,
        stego_path=tmp_path / "stego.png",
    )
    assert res.is_exact and res.was_compressed_detected and res.compressed
    assert res.stego_path.is_file()


def test_coins_with_compression_avoids_scale_up(cfg, coins, cover):
    """01 §9: baseline coins 246x300 needs a 257x257 cover; with compression it does not."""
    base = run_pipeline_ext(coins, cover, create_cipher("aes", cfg), codec=None)
    assert base.embed.was_scaled_up and base.embed.num_lsb == 3
    for codec in CODECS:
        res = run_pipeline_ext(coins, cover, create_cipher("aes", cfg), codec=codec)
        assert res.is_exact
        assert not res.embed.was_scaled_up
        assert res.cover_used_rgb.shape == cover.shape
        assert res.embed.num_lsb <= 3 and res.bpp < base.bpp


def test_unknown_stego_mode(cfg, coins_156, cover):
    cipher = create_cipher("aes", cfg)
    with pytest.raises(ValueError):
        hide_ext(coins_156, cover, cipher, stego_mode="spread-spectrum")
    with pytest.raises(ValueError):
        run_pipeline_ext(coins_156, cover, cipher, stego_mode="")


@pytest.mark.parametrize("codec", [None, "png"])
def test_matching_pipeline_fields(cfg, coins_156, cover, codec):
    """C2 in pipeline_ext: same ciphertext/extraction as replacement, chi2 fields, seed rules."""
    rep = run_pipeline_ext(coins_156, cover, create_cipher("aes", cfg), codec=codec)
    mat = run_pipeline_ext(
        coins_156, cover, create_cipher("aes", cfg), codec=codec, stego_mode="matching", rng=7
    )
    assert mat.is_exact and mat.stego_mode == "matching"
    assert mat.ciphertext == rep.ciphertext
    assert not np.array_equal(mat.stego_rgb, rep.stego_rgb)
    assert mat.change_rate == pytest.approx(rep.change_rate)  # k = 1 here: same positions
    assert mat.metrics["mse"] == rep.metrics["mse"]
    for res in (rep, mat):
        assert 0.0 <= res.chi2_p <= 1.0 and 0.0 <= res.chi2_p_cover <= 1.0
        assert res.chi2_flagged == (res.chi2_p > 0.95)
        assert res.metrics["chi2_p"] == res.chi2_p
    assert rep.chi2_p_cover == mat.chi2_p_cover
    # rng: None -> matching_seed (7) from improvements.yaml; Generator / int seed accepted
    by_none = run_pipeline_ext(
        coins_156, cover, create_cipher("aes", cfg), codec=codec, stego_mode="matching",
        compute_metrics=False,
    )
    by_gen = run_pipeline_ext(
        coins_156, cover, create_cipher("aes", cfg), codec=codec, stego_mode="matching",
        rng=np.random.default_rng(7), compute_metrics=False,
    )
    assert np.array_equal(by_none.stego_rgb, mat.stego_rgb)
    assert np.array_equal(by_gen.stego_rgb, mat.stego_rgb)
    assert by_none.chi2_p is None and by_none.chi2_flagged is None


def test_compressing_cipher_is_rejected_by_pipeline(cfg, coins_156, cover):
    wrapped = CompressingCipher(create_cipher("aes", cfg), "zlib", coins_156.shape)
    with pytest.raises(TypeError):
        run_pipeline_ext(coins_156, cover, wrapped, codec="zlib")


# ------------------------------------------------------------------------------ R-COMP-3
@pytest.mark.parametrize("codec", CODECS)
@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_comp3_raw_fallback_equals_baseline(cfg, cover, name, codec):
    noise = np.random.default_rng(11).integers(0, 256, (120, 150), dtype=np.uint8)
    off = run_pipeline_ext(noise, cover, create_cipher(name, cfg), codec=None)
    on = run_pipeline_ext(noise, cover, create_cipher(name, cfg), codec=codec)
    assert on.compressed is False and on.was_compressed_detected is False
    assert on.ciphertext == off.ciphertext
    assert np.array_equal(on.stego_rgb, off.stego_rgb)
    assert np.array_equal(on.encrypted_view, off.encrypted_view)
    assert on.is_exact and on.codec == codec
    assert on.blob_len == on.raw_len and on.compress_ratio == 1.0
    for key in BASELINE_METRIC_KEYS:
        assert on.metrics[key] == off.metrics[key], key


# ------------------------------------------------------------------------------ R-COMP-7
@pytest.mark.parametrize("codec", CODECS)
@pytest.mark.parametrize("name", ["3des", "aes"])
def test_comp7_wrong_key_block_ciphers(cfg, coins_156, cover, name, codec):
    res = hide_ext(coins_156, cover, create_cipher(name, cfg), codec=codec)
    wrong = create_cipher(name, cfg, seed_offset=1)
    with pytest.raises(ValueError):  # PKCS#7 padding error or CompressionError
        reveal_ext(res.embed.stego_rgb, wrong)


@pytest.mark.parametrize("seed_offset", [1, 2, 3])
@pytest.mark.parametrize("codec", CODECS)
def test_comp7_wrong_key_chaotic(cfg, coins_156, cover, codec, seed_offset):
    res = hide_ext(coins_156, cover, create_cipher("chaotic", cfg), codec=codec)
    wrong = create_cipher("chaotic", cfg, seed_offset=seed_offset)
    with pytest.raises(CompressionError):
        reveal_ext(res.embed.stego_rgb, wrong)


# ------------------------------------------------------------------------------ R-COMP-8
@pytest.mark.parametrize("codec", CODECS)
@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_comp8_new_metrics_are_valid(cfg, coins, cover, name, codec):
    res = run_pipeline_ext(coins, cover, create_cipher(name, cfg), codec=codec)
    h, w = coins.shape
    m = res.metrics
    assert res.compressed and res.ct_len < h * w
    assert res.raw_len == h * w and res.blob_len < res.raw_len
    assert res.compress_ratio == pytest.approx(res.raw_len / res.blob_len) and res.compress_ratio > 0
    h_c, w_c = res.cover_used_rgb.shape[:2]
    assert res.bpp == pytest.approx(8 * res.ct_len / (3 * h_c * w_c), abs=1e-12)
    assert m["enc_overlap_n"] == min(res.ct_len, h * w) == res.ct_len
    for key in ("npcr_ps", "uaci_ps", "npcr_enc", "uaci_enc", "npcr_stego", "uaci_stego"):
        assert 0.0 <= m[key] <= 100.0, key
    assert res.total_time_s >= res.enc_time_s >= 0.0 and res.compress_time_s >= 0.0
    assert res.total_time_s == pytest.approx(res.compress_time_s + res.enc_time_s)
    assert 0.0 <= res.change_rate <= 1.0
    assert res.change_rate == change_rate(res.cover_used_rgb, res.stego_rgb)
    # encrypted_view: (ceil(ct_len / W), W), ciphertext then at most W-1 zero pad bytes
    assert res.encrypted_view.shape == (math.ceil(res.ct_len / w), w)
    flat = res.encrypted_view.reshape(-1)
    assert flat[: res.ct_len].tobytes() == res.ciphertext
    assert flat.size - res.ct_len <= w - 1 and not flat[res.ct_len :].any()
    # entropy_enc uses exactly the ct_len ciphertext bytes, never the zero padding
    ct_1d = ciphertext_bytes_1d(res.ciphertext)
    assert ct_1d.shape == (res.ct_len,) and np.array_equal(res.ciphertext_1d, ct_1d)
    assert m["entropy_enc"] == pytest.approx(shannon_entropy(ct_1d.reshape(1, -1)), abs=1e-12)
    # enc metrics on the common prefix
    sec = coins.reshape(1, -1)[:, : res.ct_len]
    ct = ct_1d.reshape(1, -1)
    assert m["npcr_enc"] == pytest.approx(npcr(sec, ct), abs=1e-12)
    assert m["uaci_enc"] == pytest.approx(uaci(sec, ct), abs=1e-12)


def test_comp8_entropy_ignores_padding():
    """Padded view would add a fake spike at 0; entropy_enc must not see it."""
    rng = np.random.default_rng(3)
    w = 300
    ct = rng.integers(1, 256, 301, dtype=np.uint8).tobytes()  # 301 bytes -> 299 pad zeros
    view = encrypted_display_view(ct, (246, w))
    assert view.shape == (2, w)
    padded_entropy = shannon_entropy(view)
    true_entropy = shannon_entropy(ciphertext_bytes_1d(ct).reshape(1, -1))
    assert padded_entropy != pytest.approx(true_entropy)
    assert np.count_nonzero(view == 0) == 2 * w - 301


def test_encrypted_display_view_baseline_branch():
    ct = bytes(range(256)) * 3  # 768 >= 16*16 + extra (e.g. PKCS#7)
    assert np.array_equal(encrypted_display_view(ct, (16, 16)), ciphertext_to_image_view(ct, (16, 16)))
    exact = bytes(range(64))
    assert encrypted_display_view(exact, (8, 8)).shape == (8, 8)
    small = bytes(range(9))
    v = encrypted_display_view(small, (8, 8))  # 9 bytes -> 2 rows of 8
    assert v.shape == (2, 8) and v.reshape(-1)[:9].tobytes() == small


@pytest.mark.parametrize("shape", [(1, 1), (5, 7), (156, 156), (246, 300)])
def test_perturb_center_pixel(shape):
    img = np.full(shape, 255, dtype=np.uint8)
    out = perturb_center_pixel(img)
    h, w = shape
    diff = np.argwhere(out != img)
    assert diff.tolist() == [[h // 2, w // 2]]
    assert out[h // 2, w // 2] == 0  # +1 mod 256
    assert np.all(img == 255)  # input untouched


@pytest.mark.parametrize("codec", [None, *CODECS])
@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_plaintext_sensitivity_definition(cfg, coins_156, name, codec):
    cipher = create_cipher(name, cfg)
    ps = plaintext_sensitivity(coins_156, cipher, codec)
    shape = coins_156.shape
    p1, _ = encode_payload(coins_156.tobytes(), shape, codec)
    p2, _ = encode_payload(perturb_center_pixel(coins_156).tobytes(), shape, codec)
    c1, c2 = cipher.encrypt(p1), cipher.encrypt(p2)
    m = min(len(c1), len(c2))
    a = np.frombuffer(c1, np.uint8, m).reshape(1, m)
    b = np.frombuffer(c2, np.uint8, m).reshape(1, m)
    assert ps == {"npcr_ps": npcr(a, b), "uaci_ps": uaci(a, b)}
    assert 0.0 <= ps["npcr_ps"] <= 100.0 and 0.0 <= ps["uaci_ps"] <= 100.0
    if name == "chaotic" and codec is None:
        assert ps["npcr_ps"] == pytest.approx(100.0 / coins_156.size)  # XOR: 1 byte changes


def test_precomputed_sensitivity_is_reused(cfg, coins_156, cover):
    cipher = create_cipher("aes", cfg)
    ps = plaintext_sensitivity(coins_156, cipher, "zlib")
    a = run_pipeline_ext(coins_156, cover, cipher, codec="zlib")
    b = run_pipeline_ext(coins_156, cover, cipher, codec="zlib", sensitivity=ps)
    assert a.metrics["npcr_ps"] == b.metrics["npcr_ps"] == ps["npcr_ps"]
    assert a.metrics["uaci_ps"] == b.metrics["uaci_ps"] == ps["uaci_ps"]
    fake = run_pipeline_ext(
        coins_156, cover, cipher, codec="zlib", sensitivity={"npcr_ps": 1.5, "uaci_ps": 2.5}
    )
    assert fake.metrics["npcr_ps"] == 1.5 and fake.metrics["uaci_ps"] == 2.5


def test_chaotic_cache_mask_reprimed_after_sensitivity(cfg, coins_156, cover):
    cipher = create_cipher("chaotic", cfg, cache_chaotic_mask=True)
    res = run_pipeline_ext(coins_156, cover, cipher, codec="lzma")
    assert res.is_exact
    assert cipher._cached is not None and cipher._cached[0] == res.blob_len


def test_compute_metrics_can_be_disabled(cfg, coins_156, cover):
    res = run_pipeline_ext(coins_156, cover, create_cipher("aes", cfg), codec="png", compute_metrics=False)
    assert res.metrics == {} and res.is_exact


def test_payload_bpp_formula():
    assert payload_bpp(24336 + 8, (256, 256, 3)) == pytest.approx(8 * 24344 / (3 * 256 * 256))


# ------------------------------------------------------------------------------ R-REG-3
CORE_PATHS = (
    "SOURCES/src/crypto",
    "SOURCES/src/stego",
    "SOURCES/src/pipeline.py",
    "SOURCES/src/metrics",
    "SOURCES/scripts/run_single.py",
    "SOURCES/scripts/run_benchmark.py",
    "SOURCES/configs/default.yaml",
)


def test_reg3_core_files_unchanged_since_baseline_tag():
    git = shutil.which("git")
    repo = PROJECT_ROOT.parent
    if git is None or not (repo / ".git").exists():
        pytest.skip("git repository not available")
    tag = subprocess.run(
        [git, "rev-parse", "--verify", "--quiet", "v1.0-baseline^{commit}"],
        cwd=repo,
        capture_output=True,
        text=True,
    )
    if tag.returncode != 0:
        pytest.skip("tag v1.0-baseline not found")
    # working tree vs tag (covers committed and uncommitted changes)
    diff = subprocess.run(
        [git, "diff", "--stat", "v1.0-baseline", "--", *CORE_PATHS],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    )
    assert diff.stdout.strip() == ""
    untracked = subprocess.run(
        [git, "ls-files", "--others", "--exclude-standard", "--", *CORE_PATHS],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    )
    assert untracked.stdout.strip() == ""


# ------------------------------------------------------------------------------ R-REG-2 (slow)
DETERMINISTIC_COLUMNS = [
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
    "npcr_enc",
    "uaci_enc",
    "corr_enc",
    "entropy_enc",
    "npcr_stego",
    "uaci_stego",
    "corr_stego",
    "entropy_stego",
]


@pytest.mark.slow
def test_reg2_baseline_rerun_matches_official_csv(cfg, tmp_path):
    official = PROJECT_ROOT / "results" / "benchmark_results.csv"
    data_dir = Path(cfg["paths"]["data_dir"])
    if not official.is_file():
        pytest.skip("results/benchmark_results.csv not present")
    if not (data_dir / "train").is_dir():
        pytest.skip("Linnaeus 5 dataset not present")
    from scripts import run_benchmark

    detailed, _ = run_benchmark.main(
        [
            "--limit",
            "200",
            "--secret-size",
            "156",
            "156",
            "--cache-chaotic-mask",
            "--out-dir",
            str(tmp_path),
            "--quiet",
        ]
    )
    rerun = pd.read_csv(detailed)
    ref = pd.read_csv(official).head(600)
    assert len(rerun) == 600
    for col in DETERMINISTIC_COLUMNS:
        a, b = rerun[col].to_numpy(), ref[col].to_numpy()
        if np.issubdtype(a.dtype, np.floating):
            assert np.allclose(a, b, rtol=0.0, atol=1e-12), col
        else:
            assert np.array_equal(a, b), col
