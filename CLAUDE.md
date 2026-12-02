# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Python reproduction of the paper *"A Hybrid Crypto-Steganography Framework for Secure Image Transfer"* (ICITSC 2025, originally MATLAB R2024a) for course CT204 Information Security. A grayscale secret image is encrypted with one of three ciphers (3DES-LSB, AES-LSB, Chaotic + PRNG Masking), the ciphertext is hidden in the 1–3 LSBs of a 256×256 RGB cover, then extracted and decrypted; metrics are compared against the paper's Table 2.

- **Paper spec:** `Docs/145987.md` (token-cheap markdown of `Docs/145987.pdf`; figures in `Docs/145987_assets/`). Read the relevant section there instead of the PDF.
- **Code lives in `SOURCES/`.** The git repo root is the parent folder (`Project/`); `Docs/` is outside the code tree.

## Environment & commands (Windows)

Python 3.12 (`pyenv-win`, `SOURCES/.python-version`) with the venv at `SOURCES/.venv`. Always use the venv executables, never bare `python`/`pytest`. Run everything from `SOURCES/`:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\pytest.exe -q                                   # all tests
.\.venv\Scripts\pytest.exe tests/test_crypto.py -q              # one file
.\.venv\Scripts\pytest.exe "tests/test_crypto.py::test_name" -q # one test
.\.venv\Scripts\python.exe -m scripts.run_single                # demo: one cover/secret pair → images + histograms
.\.venv\Scripts\python.exe -m scripts.run_benchmark             # batch over Linnaeus 5 → CSV
.\.venv\Scripts\python.exe app.py                               # offline Tkinter desktop UI (Phase 6A)
.\.venv\Scripts\python.exe app.py --smoke                       # build all 4 tabs, then exit 0 (R-INT-3)
.\.venv\Scripts\pytest.exe -q -m "not slow"                     # fast suite (slow = dataset / multi-image tests)
.\.venv\Scripts\python.exe -m scripts.run_improvements_single   # Phase 7: cipher × codec × stego mode on one pair
.\.venv\Scripts\python.exe -m scripts.run_improvements_benchmark --secret-size 156 156 --cache-chaotic-mask  # Phase 7 batch → results/improvements/
.\.venv\Scripts\python.exe -m scripts.make_manifest --out <json> -- <recorded args>       # reproducibility manifest
```

Imports are package-absolute (`from src.crypto.aes_cipher import AESCipher`); pytest resolves them via `pythonpath = .` in its config.

## Architecture

Data flow (`src/pipeline.py` wires it end to end):

```
secret (H×W uint8) → bytes → BaseCipher.encrypt → ciphertext
  → lsb.embed(cover, header+ciphertext) → stego (.png, lossless)
  → lsb.extract(stego) → header+ciphertext → BaseCipher.decrypt → reshape(H, W) → recovered
metrics: visual (cover vs stego), security (secret vs encrypted, and on stego)
```

### `configs/default.yaml`
Single source of all parameters: chaotic `x0=0.785398`, `r=3.999`, ECC mask seed, key-generation seed, key/IV lengths, data/result paths, max LSBs. Code must not hard-code these values. Load it with `src.config.load_config()`, which returns a dict and resolves `paths.*` and `secret.path` to absolute paths relative to `SOURCES/`.

### `src/crypto/` — Strategy pattern
`base.py` defines abstract `BaseCipher` with `encrypt(bytes) -> bytes` and `decrypt(bytes) -> bytes`. Pipeline/stego code depends only on this interface; ciphers are chosen by name from config.

| File | Cipher | Key / IV | Notes |
|---|---|---|---|
| `des3_cipher.py` | 3DES-192, CBC, EDE | 24 B key / 8 B IV | `pycryptodome` `DES3`; PKCS7 pad to 8 B; use `DES3.adjust_key_parity` (pycryptodome rejects degenerate 3DES keys) |
| `aes_cipher.py` | AES-128, CBC | 16 B key / 16 B IV | `pycryptodome` `AES`; PKCS7 pad to 16 B |
| `chaotic_cipher.py` | Logistic map ⊕ simulated ECC mask | x0, r, seed | Stream/XOR, no padding: `enc = S ^ chaos_mask ^ ecc_mask`; decrypt is the same operation |

Chaotic details: `x_{n+1} = r·x_n·(1−x_n)`, generate N values (N = payload length) in a `@numba.njit` loop, scale to uint8 with a single documented rule (e.g. `floor(x·256)` clipped to 255 — the paper does not specify; keep it consistent and record it in the docstring). ECC mask = `np.random.default_rng(seed).integers(0, 256, N, dtype=np.uint8)` (the paper's ECC is only *simulated*).

Keys/IVs are generated deterministically from the config seed so encrypt/decrypt and benchmark runs are reproducible; keys are never stored in the stego image.

### `src/stego/lsb.py`
- Fully vectorized NumPy bit operations (`np.unpackbits`/`packbits`, masks, reshape) — no per-pixel Python loops.
- Bits are written across R, G, B channels of the flattened cover. `num_lsb ∈ {1,2,3}` = smallest k such that `len(bits) ≤ H·W·3·k`; if 3 LSBs are not enough, scale the cover up (e.g. `cv2.resize`, INTER_CUBIC) until it fits.
- A small fixed-size header is embedded first (always at 1 LSB so it can be read before `num_lsb` is known): ciphertext length, secret `(H, W)`, `num_lsb`. Extraction must need nothing but the stego image + cipher.
- Stego images are saved as PNG only (JPEG destroys LSBs).

### `src/metrics/`
- `visual.py`: MSE, PSNR (`10·log10(255²/MSE)`), SSIM (`skimage.metrics`, `channel_axis=-1` for RGB) — cover vs stego.
- `security.py`: `EncTime`, NPCR, UACI, entropy (`−Σ p log2 p`, 256 bins), correlation coefficient. Functions accept any two images so they can run on **secret vs encrypted** and on **stego** images.
  - `EncTime` times only `cipher.encrypt` with `time.perf_counter()`; call the chaotic cipher once on a dummy input before timing to exclude Numba JIT compilation.

### Phase 7 improvements — `configs/improvements.yaml`, `src/improvements/`
Optional, **all OFF by default** (default options ⇒ ciphertext/stego bit-identical to the reproduction). Spec: `Plans/05_IMPROVEMENTS/` (01 compression, 02 LSB matching, 03 plan I0–I6, 04 checklist, 05 test rules R-*). Never modifies Phase 1–4 core files; `v1.0-baseline` tag marks the reproduction (`git diff --stat v1.0-baseline -- <core files>` must stay empty).
- `configs/improvements.yaml` (load with `src.improvements.config_ext.load_improvements_config()`, `_MEIPASS`-aware): `compression` (enabled, codec zlib|lzma|png, levels), `stego_ext` (mode replacement|matching, `matching_seed`), `benchmark_ext` (codecs, modes, secret_mode, csv_name).
- `compression.py` (C1): blob = `codec_id` byte (0x01 zlib, 0x02 lzma, 0x03 png) + data; raw fallback when `len(blob) >= H·W`. No header flag: `decode_payload` detects by plaintext length (`== H·W` raw, `< H·W` blob, `>` → `PayloadLengthError`). Errors subclass `CompressionError(ValueError)`. `CompressingCipher` decorator exists, but pipeline/UI call `encode_payload`/`decode_payload` around the **inner** cipher (compression timed separately from `EncTime`).
- `lsb_matching.py` (C2): ±1 matching at k = 1 (header region first), OPAP at k = 2, 3; post-processing of `EmbedResult`, extraction unchanged; vectorized (an AST test forbids Python loops).
- `steganalysis.py`: PoV χ² `pov_chi_square_pvalue` (flagged when p > 0.95), shared with `Reports/.../tools/run_experiments.py`.
- `pipeline_ext.py`: `run_pipeline_ext(secret, cover, inner_cipher, *, codec, level, stego_mode, rng, ...)` → `PipelineExtResult` (subclass of `PipelineResult`: codec, compressed, raw_len, blob_len, ct_len, compress_ratio, bpp, change_rate, chi2_p, `ciphertext_1d`…). When compressed, `encrypted_view` is `(ceil(ct_len/W), W)` zero-padded **for display only**; histograms must use `ciphertext_1d`.
- UI (`src/ui/controller.py`): `run_encrypt_workflow(..., compression=None, stego_mode="replacement")` calls the old `run_pipeline` at defaults (R-UI-1), else `run_pipeline_ext`; `run_decrypt_workflow` auto-detects compression (`stage="decompress"` on invalid stream); `BenchmarkBundle` filters improvement CSVs to one `(codec, stego_mode)` variant before `ours()`/`overview()` (R-UI-7).

### `scripts/`
- `run_single.py`: one cover + secret through all three ciphers; saves cover/secret/encrypted/stego/recovered images and histograms (reproduces Figures 4–5) to `results/`.
- `run_benchmark.py`: all 8,000 Linnaeus 5 images (`data/linnaeus5/`, 5 classes × (1200 train + 400 test), 256×256) × 3 ciphers; per-image rows + averages to CSV (reproduces Table 2). Use `tqdm`.
- `run_improvements_single.py` / `run_improvements_benchmark.py` (Phase 7): matrix cipher × codec {none,zlib,lzma,png} × mode {replacement,matching}; outputs `results/improvements/{single/, improvements_results.csv, improvements_summary_table2.csv, improvements_manifest.json}`. `--secret-mode dataset` uses Linnaeus image `(i+1) mod N` as secret (needs `--secret-size`).
- `run_baseline_subset.py`: control run of the untouched `run_pipeline` on the same strided subset (`--stride 8` = 1,000 stratified images, `image_index` = original index, rows match `results/benchmark_results.csv`). `run_improvements_benchmark.py` has the same `--stride` (applied before `--limit`).
- `make_manifest.py`: `build_manifest`/`write_manifest` (git commit/dirty, command, configs + SHA-256, library versions, CPU/OS), reused by the Phase 7 scripts.

### `tests/`
`test_crypto.py` (round-trip, key/IV sizes, padding, determinism), `test_lsb.py` (embed/extract round-trip, header, capacity → `num_lsb`, scale-up), `test_pipeline.py` (end-to-end: recovered secret identical, MSE = 0). Phase 7: `test_compression.py`, `test_lsb_matching.py`, `test_steganalysis.py`, `test_pipeline_ext.py`, `test_improvements_scripts.py`, `test_make_manifest.py`; UI rules R-UI-1..7 + widget end-to-end in `test_ui_controller.py`. `@pytest.mark.slow` (registered in `pytest.ini`) marks dataset / multi-image tests.

## Reproduction targets & known paper quirks

Paper Table 2 averages (3DES / AES / Chaotic): MSE ≈ 0.50, PSNR ≈ 51.15 dB, SSIM ≈ 0.998, EncTime 3.55e-3 / 6.0e-4 / 3.6e-5 s, NPCR ≈ 99.6 %, UACI ≈ 30.8–31.0 %, correlation ≈ 0, entropy ≈ 7.05 / 7.05 / 6.95.

- MSE ≈ 0.5 / PSNR ≈ 51.14 dB is exactly what 1-LSB embedding of a random bitstream filling the whole cover gives; payload size (secret dimensions) drives these numbers, so keep the secret size configurable.
- The paper's secret is a grayscale coins image (MATLAB `coins.png` is 246×300; `skimage.data.coins()` is 303×384 — different sizes give different capacity/`num_lsb`).
- Entropy ≈ 7.0 (< 8) and UACI < 33.44 % suggest the paper measured some metrics on stego images or against a non-uniform secret; report both measurement targets and note which matches.
- Paper text refers to "Eq. 1" for MSE; it means Eq. 3.

## Implementation phases

1. Project skeleton: `configs/default.yaml`, pytest config, `SOURCES/.gitignore`. (Completed)
2. `src/crypto/` + `tests/test_crypto.py`. (Completed)
3. `src/stego/lsb.py` + `src/pipeline.py` + `tests/test_lsb.py`, `tests/test_pipeline.py`. (Completed)
4. `src/metrics/` + `scripts/run_single.py`, `scripts/run_benchmark.py`. (Completed)
5. Full 8,000-image benchmark (`results/*.csv`) + `notebooks/visualize_results.ipynb`. (Completed)
6. Offline Tkinter Desktop UI (`SOURCES/app.py`, `SOURCES/src/ui/*`, `SOURCES/tests/test_ui_controller.py`) & PyInstaller `.exe` readiness — **strictly follow `Plans/04_TKINTER_UI_SPEC_AND_PLAN.md` without modifying any Phase 1–4 core files**. UI rules: no `matplotlib.pyplot` / `matplotlib.use` in `src/ui/*` (AST test), the worker thread never touches Tk widgets, the left control column must fit 1366×768 / High-DPI.
7. Improvements (`Plans/05_IMPROVEMENTS/`, progress in `04_CHECKLIST.md`): I0 manifest + I1 compression (Completed), I2 LSB matching + I3 scripts (Completed), I4 UI (Completed), I5 analysis + report (Completed), I6 `.exe` rebuild + acceptance (Completed; R-INT-4 manual check pending, record in `Plans/05_IMPROVEMENTS/test_reports/2026-12-03.md`). I5 used a two-stage design at commit `f2ab82e`: screening on 1,000 stratified images (`--stride 8`: `results/baseline_rerun/`, runs A `improvements_*`, B `runB_matching_2x2_*`, C `runC_dataset_secret_*`, D `single/`), then `png + matching` × 3 ciphers on all 8,000 images (`results/improvements/full8000_png_matching_*`) vs the official CSV. Analysis: `SOURCES/notebooks/improvements_analysis.ipynb` (pre-executed; read-only on `results/`); report section `Reports/My_reports/Latex/chapters/chuong3_caitien.tex`, figures from `tools/make_improvement_figures.py`. Never overwrite these result CSVs.

## Gitignore note

The root `Project/.gitignore` patterns `data/linnaeus5/` and `results/*.csv|png` contain a slash, so git anchors them to `Project/` and they do **not** match `SOURCES/data/...` or `SOURCES/results/...`. Put project-specific ignores in `SOURCES/.gitignore`.
