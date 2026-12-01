# Codebase Export: Project

> File này được tạo tự động bởi `export_codebase.py` để cung cấp ngữ cảnh cho AI chat.

## 1. Tổng quan

- **Thư mục gốc:** `E:\COMPUTER SCIENCE\NAM4_HK1_(2026-2027)\CT204_Information Security\Project`
- **Thời điểm export:** 2026-12-01 01:40:16
- **Số file:** 88
- **Tổng số dòng:** 15,355
- **Ước lượng token:** ~192,133

**Thống kê theo ngôn ngữ:**

| Ngôn ngữ | Số file |
|---|---|
| python | 40 |
| other | 29 |
| markdown | 12 |
| gitignore | 3 |
| text | 2 |
| yaml | 1 |
| ini | 1 |

## 2. Sơ đồ cây dự án

```text
Project/
├── .antigravity/
│   └── rules.md
├── Docs/
│   └── 145987.md
├── Plans/
│   ├── 01_TECHNICAL_SPEC.md
│   ├── 02_EXECUTION_PLAN_AND_ROLES.md
│   ├── 03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md
│   ├── 04_TKINTER_UI_SPEC_AND_PLAN.md
│   └── README.md
├── Reports/
│   └── My_reports/
│       ├── Latex/
│       │   ├── chapters/
│       │   │   ├── chuong1.tex
│       │   │   ├── chuong2.tex
│       │   │   ├── chuong3.tex
│       │   │   ├── chuong3_ketqua.tex
│       │   │   ├── chuong4.tex
│       │   │   └── phuluc.tex
│       │   ├── frontmatter/
│       │   │   ├── biachinh.tex
│       │   │   ├── loicamon.tex
│       │   │   ├── nhanxet.tex
│       │   │   └── viettat.tex
│       │   ├── tools/
│       │   │   ├── make_figures.py
│       │   │   ├── make_theory_figures.py
│       │   │   ├── run_experiments.py
│       │   │   └── shoot_ui.py
│       │   ├── .gitignore
│       │   ├── .latexmkrc
│       │   ├── main.aux
│       │   ├── main.bbl
│       │   ├── main.blg
│       │   ├── main.lof
│       │   ├── main.log
│       │   ├── main.lot
│       │   ├── main.tex
│       │   ├── main.toc
│       │   ├── preamble.tex
│       │   ├── README.md
│       │   ├── references.bib
│       │   └── thongtin.tex
│       └── Slide/
│           ├── 02_DAN_Y/
│           │   └── dan_y_slide.md
│           └── QUY_TRINH.txt
├── SOURCES/
│   ├── configs/
│   │   └── default.yaml
│   ├── data/
│   │   ├── linnaeus5/
│   │   │   └── .gitkeep
│   │   └── sample/
│   │       └── .gitkeep
│   ├── packaging/
│   │   └── ct204_app.spec
│   ├── results/
│   │   ├── single/
│   │   │   └── single_metrics.csv
│   │   ├── .gitkeep
│   │   └── benchmark_summary_table2.csv
│   ├── scripts/
│   │   ├── __init__.py
│   │   ├── run_benchmark.py
│   │   └── run_single.py
│   ├── src/
│   │   ├── crypto/
│   │   │   ├── __init__.py
│   │   │   ├── aes_cipher.py
│   │   │   ├── base.py
│   │   │   ├── chaotic_cipher.py
│   │   │   └── des3_cipher.py
│   │   ├── metrics/
│   │   │   ├── __init__.py
│   │   │   ├── security.py
│   │   │   └── visual.py
│   │   ├── stego/
│   │   │   ├── __init__.py
│   │   │   └── lsb.py
│   │   ├── ui/
│   │   │   ├── tabs/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── common.py
│   │   │   │   ├── tab_benchmark.py
│   │   │   │   ├── tab_compare.py
│   │   │   │   ├── tab_decrypt.py
│   │   │   │   └── tab_encrypt.py
│   │   │   ├── __init__.py
│   │   │   ├── app_window.py
│   │   │   ├── controller.py
│   │   │   ├── plots.py
│   │   │   ├── resources.py
│   │   │   ├── theme.py
│   │   │   ├── widgets.py
│   │   │   └── worker.py
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── pipeline.py
│   ├── tests/
│   │   ├── test_crypto.py
│   │   ├── test_lsb.py
│   │   ├── test_metrics.py
│   │   ├── test_pipeline.py
│   │   └── test_ui_controller.py
│   ├── .gitignore
│   ├── .python-version
│   ├── app.py
│   ├── pytest.ini
│   ├── README.md
│   └── requirements.txt
├── .gitignore
├── CLAUDE.md
└── README.md
```

## 3. Mục lục & vị trí mã nguồn

| # | File (đường dẫn tương đối) | Ngôn ngữ | Dòng |
|---|---|---|---|
| 1 | [`.antigravity/rules.md`](#antigravityrulesmd) | markdown | 59 |
| 2 | [`.gitignore`](#gitignore) | gitignore | 8 |
| 3 | [`CLAUDE.md`](#claudemd) | markdown | 93 |
| 4 | [`Docs/145987.md`](#docs145987md) | markdown | 298 |
| 5 | [`Plans/01_TECHNICAL_SPEC.md`](#plans01_technical_specmd) | markdown | 303 |
| 6 | [`Plans/02_EXECUTION_PLAN_AND_ROLES.md`](#plans02_execution_plan_and_rolesmd) | markdown | 153 |
| 7 | [`Plans/03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md`](#plans03_technical_blind_spots_and_decisionsmd) | markdown | 161 |
| 8 | [`Plans/04_TKINTER_UI_SPEC_AND_PLAN.md`](#plans04_tkinter_ui_spec_and_planmd) | markdown | 311 |
| 9 | [`Plans/README.md`](#plansreadmemd) | markdown | 42 |
| 10 | [`README.md`](#readmemd) | markdown | 202 |
| 11 | [`Reports/My_reports/Latex/.gitignore`](#reportsmy_reportslatexgitignore) | gitignore | 19 |
| 12 | [`Reports/My_reports/Latex/.latexmkrc`](#reportsmy_reportslatexlatexmkrc) | - | 6 |
| 13 | [`Reports/My_reports/Latex/chapters/chuong1.tex`](#reportsmy_reportslatexchapterschuong1tex) | - | 214 |
| 14 | [`Reports/My_reports/Latex/chapters/chuong2.tex`](#reportsmy_reportslatexchapterschuong2tex) | - | 513 |
| 15 | [`Reports/My_reports/Latex/chapters/chuong3.tex`](#reportsmy_reportslatexchapterschuong3tex) | - | 518 |
| 16 | [`Reports/My_reports/Latex/chapters/chuong3_ketqua.tex`](#reportsmy_reportslatexchapterschuong3_ketquatex) | - | 597 |
| 17 | [`Reports/My_reports/Latex/chapters/chuong4.tex`](#reportsmy_reportslatexchapterschuong4tex) | - | 75 |
| 18 | [`Reports/My_reports/Latex/chapters/phuluc.tex`](#reportsmy_reportslatexchaptersphuluctex) | - | 68 |
| 19 | [`Reports/My_reports/Latex/frontmatter/biachinh.tex`](#reportsmy_reportslatexfrontmatterbiachinhtex) | - | 48 |
| 20 | [`Reports/My_reports/Latex/frontmatter/loicamon.tex`](#reportsmy_reportslatexfrontmatterloicamontex) | - | 29 |
| 21 | [`Reports/My_reports/Latex/frontmatter/nhanxet.tex`](#reportsmy_reportslatexfrontmatternhanxettex) | - | 14 |
| 22 | [`Reports/My_reports/Latex/frontmatter/viettat.tex`](#reportsmy_reportslatexfrontmatterviettattex) | - | 45 |
| 23 | [`Reports/My_reports/Latex/main.aux`](#reportsmy_reportslatexmainaux) | - | 364 |
| 24 | [`Reports/My_reports/Latex/main.bbl`](#reportsmy_reportslatexmainbbl) | - | 211 |
| 25 | [`Reports/My_reports/Latex/main.blg`](#reportsmy_reportslatexmainblg) | - | 46 |
| 26 | [`Reports/My_reports/Latex/main.lof`](#reportsmy_reportslatexmainlof) | - | 34 |
| 27 | [`Reports/My_reports/Latex/main.log`](#reportsmy_reportslatexmainlog) | - | 2152 |
| 28 | [`Reports/My_reports/Latex/main.lot`](#reportsmy_reportslatexmainlot) | - | 24 |
| 29 | [`Reports/My_reports/Latex/main.tex`](#reportsmy_reportslatexmaintex) | - | 64 |
| 30 | [`Reports/My_reports/Latex/main.toc`](#reportsmy_reportslatexmaintoc) | - | 98 |
| 31 | [`Reports/My_reports/Latex/preamble.tex`](#reportsmy_reportslatexpreambletex) | - | 229 |
| 32 | [`Reports/My_reports/Latex/README.md`](#reportsmy_reportslatexreadmemd) | markdown | 49 |
| 33 | [`Reports/My_reports/Latex/references.bib`](#reportsmy_reportslatexreferencesbib) | - | 301 |
| 34 | [`Reports/My_reports/Latex/thongtin.tex`](#reportsmy_reportslatexthongtintex) | - | 25 |
| 35 | [`Reports/My_reports/Latex/tools/make_figures.py`](#reportsmy_reportslatextoolsmake_figurespy) | python | 245 |
| 36 | [`Reports/My_reports/Latex/tools/make_theory_figures.py`](#reportsmy_reportslatextoolsmake_theory_figurespy) | python | 52 |
| 37 | [`Reports/My_reports/Latex/tools/run_experiments.py`](#reportsmy_reportslatextoolsrun_experimentspy) | python | 364 |
| 38 | [`Reports/My_reports/Latex/tools/shoot_ui.py`](#reportsmy_reportslatextoolsshoot_uipy) | python | 66 |
| 39 | [`Reports/My_reports/Slide/02_DAN_Y/dan_y_slide.md`](#reportsmy_reportsslide02_dan_ydan_y_slidemd) | markdown | 149 |
| 40 | [`Reports/My_reports/Slide/QUY_TRINH.txt`](#reportsmy_reportsslidequy_trinhtxt) | text | 28 |
| 41 | [`SOURCES/.gitignore`](#sourcesgitignore) | gitignore | 24 |
| 42 | [`SOURCES/.python-version`](#sourcespython-version) | - | 1 |
| 43 | [`SOURCES/app.py`](#sourcesapppy) | python | 34 |
| 44 | [`SOURCES/configs/default.yaml`](#sourcesconfigsdefaultyaml) | yaml | 35 |
| 45 | [`SOURCES/data/linnaeus5/.gitkeep`](#sourcesdatalinnaeus5gitkeep) | - | 0 |
| 46 | [`SOURCES/data/sample/.gitkeep`](#sourcesdatasamplegitkeep) | - | 0 |
| 47 | [`SOURCES/packaging/ct204_app.spec`](#sourcespackagingct204_appspec) | - | 76 |
| 48 | [`SOURCES/pytest.ini`](#sourcespytestini) | ini | 4 |
| 49 | [`SOURCES/README.md`](#sourcesreadmemd) | markdown | 152 |
| 50 | [`SOURCES/requirements.txt`](#sourcesrequirementstxt) | text | 23 |
| 51 | [`SOURCES/results/.gitkeep`](#sourcesresultsgitkeep) | - | 0 |
| 52 | [`SOURCES/results/benchmark_summary_table2.csv`](#sourcesresultsbenchmark_summary_table2csv) | - | 4 |
| 53 | [`SOURCES/results/single/single_metrics.csv`](#sourcesresultssinglesingle_metricscsv) | - | 4 |
| 54 | [`SOURCES/scripts/__init__.py`](#sourcesscripts__init__py) | python | 0 |
| 55 | [`SOURCES/scripts/run_benchmark.py`](#sourcesscriptsrun_benchmarkpy) | python | 242 |
| 56 | [`SOURCES/scripts/run_single.py`](#sourcesscriptsrun_singlepy) | python | 218 |
| 57 | [`SOURCES/src/__init__.py`](#sourcessrc__init__py) | python | 0 |
| 58 | [`SOURCES/src/config.py`](#sourcessrcconfigpy) | python | 31 |
| 59 | [`SOURCES/src/crypto/__init__.py`](#sourcessrccrypto__init__py) | python | 43 |
| 60 | [`SOURCES/src/crypto/aes_cipher.py`](#sourcessrccryptoaes_cipherpy) | python | 69 |
| 61 | [`SOURCES/src/crypto/base.py`](#sourcessrccryptobasepy) | python | 72 |
| 62 | [`SOURCES/src/crypto/chaotic_cipher.py`](#sourcessrccryptochaotic_cipherpy) | python | 121 |
| 63 | [`SOURCES/src/crypto/des3_cipher.py`](#sourcessrccryptodes3_cipherpy) | python | 84 |
| 64 | [`SOURCES/src/metrics/__init__.py`](#sourcessrcmetrics__init__py) | python | 56 |
| 65 | [`SOURCES/src/metrics/security.py`](#sourcessrcmetricssecuritypy) | python | 139 |
| 66 | [`SOURCES/src/metrics/visual.py`](#sourcessrcmetricsvisualpy) | python | 88 |
| 67 | [`SOURCES/src/pipeline.py`](#sourcessrcpipelinepy) | python | 242 |
| 68 | [`SOURCES/src/stego/__init__.py`](#sourcessrcstego__init__py) | python | 5 |
| 69 | [`SOURCES/src/stego/lsb.py`](#sourcessrcstegolsbpy) | python | 218 |
| 70 | [`SOURCES/src/ui/__init__.py`](#sourcessrcui__init__py) | python | 5 |
| 71 | [`SOURCES/src/ui/app_window.py`](#sourcessrcuiapp_windowpy) | python | 156 |
| 72 | [`SOURCES/src/ui/controller.py`](#sourcessrcuicontrollerpy) | python | 835 |
| 73 | [`SOURCES/src/ui/plots.py`](#sourcessrcuiplotspy) | python | 203 |
| 74 | [`SOURCES/src/ui/resources.py`](#sourcessrcuiresourcespy) | python | 68 |
| 75 | [`SOURCES/src/ui/tabs/__init__.py`](#sourcessrcuitabs__init__py) | python | 1 |
| 76 | [`SOURCES/src/ui/tabs/common.py`](#sourcessrcuitabscommonpy) | python | 136 |
| 77 | [`SOURCES/src/ui/tabs/tab_benchmark.py`](#sourcessrcuitabstab_benchmarkpy) | python | 202 |
| 78 | [`SOURCES/src/ui/tabs/tab_compare.py`](#sourcessrcuitabstab_comparepy) | python | 182 |
| 79 | [`SOURCES/src/ui/tabs/tab_decrypt.py`](#sourcessrcuitabstab_decryptpy) | python | 439 |
| 80 | [`SOURCES/src/ui/tabs/tab_encrypt.py`](#sourcessrcuitabstab_encryptpy) | python | 328 |
| 81 | [`SOURCES/src/ui/theme.py`](#sourcessrcuithemepy) | python | 159 |
| 82 | [`SOURCES/src/ui/widgets.py`](#sourcessrcuiwidgetspy) | python | 344 |
| 83 | [`SOURCES/src/ui/worker.py`](#sourcessrcuiworkerpy) | python | 128 |
| 84 | [`SOURCES/tests/test_crypto.py`](#sourcesteststest_cryptopy) | python | 377 |
| 85 | [`SOURCES/tests/test_lsb.py`](#sourcesteststest_lsbpy) | python | 262 |
| 86 | [`SOURCES/tests/test_metrics.py`](#sourcesteststest_metricspy) | python | 408 |
| 87 | [`SOURCES/tests/test_pipeline.py`](#sourcesteststest_pipelinepy) | python | 210 |
| 88 | [`SOURCES/tests/test_ui_controller.py`](#sourcesteststest_ui_controllerpy) | python | 650 |

**File bị bỏ qua (không có nội dung bên dưới):**

- `SOURCES/notebooks/visualize_results.ipynb` — quá lớn (6690 KB)
- `SOURCES/results/benchmark_results.csv` — quá lớn (6868 KB)

## 4. Nội dung chi tiết

### .antigravity/rules.md

- **Vị trí:** `.antigravity/rules.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 59  |  **File 1/88**

```markdown
# Antigravity Project Rules — Hybrid Crypto-Steganography Framework (CT204)

## 1. Project Context & Repository Layout
- **Objective:** Python 3.12 reproduction of *"A Hybrid Crypto-Steganography Framework for Secure Image Transfer"* (ICITSC 2025, originally MATLAB R2024a) for course CT204 Information Security.
- **Paper Specification:** `Docs/145987.md` (lightweight Markdown transcription of `Docs/145987.pdf`; figures in `Docs/145987_assets/`). Always read `Docs/145987.md` instead of parsing the PDF.
- **Planning, Technical Spec & ADRs:** `Plans/01_TECHNICAL_SPEC.md`, `Plans/02_EXECUTION_PLAN_AND_ROLES.md`, `Plans/03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md` (`BM-01` through `BM-10`), and `Plans/04_TKINTER_UI_SPEC_AND_PLAN.md` (Phase 6 Tkinter Offline Desktop UI & `.exe` packaging spec, outside `SOURCES/`). Always consult and strictly follow the locked-in decisions in `Plans/` when implementing or reviewing phases.
- **Code Root:** `SOURCES/` (Git root is the parent directory `Project/`). All Python source code, configs, tests, scripts, and virtual environment live under `SOURCES/`.

## 2. Environment & Terminal Execution Rules (Windows)
- **Python Runtime:** Local Python 3.12 (`pyenv-win`, pinned in `SOURCES/.python-version` = `3.12.8`) with virtual environment at `SOURCES/.venv`.
- **Mandatory Executables:** NEVER invoke bare `python`, `pip`, or `pytest`. Always execute via the venv binaries from `SOURCES/`:
  - Python: `.\.venv\Scripts\python.exe`
  - Pytest: `.\.venv\Scripts\pytest.exe`
  - (If running from the repository root `Project/`, invoke `.\SOURCES\.venv\Scripts\python.exe` or change working directory to `SOURCES/` first.)
- **Imports:** Always use package-absolute imports rooted at `SOURCES/` (e.g., `from src.config import load_config`, `from src.crypto.base import BaseCipher`). Pytest resolves imports via `pythonpath = .` in `SOURCES/pytest.ini`.

## 3. Mandatory Architecture & Actual Config Schema (Post-Phase 1)

### 3.1 Configuration (`SOURCES/configs/default.yaml` & `SOURCES/src/config.py`)
- Single source of truth loaded via `src.config.load_config()`, which resolves `paths.*` (`data_dir`, `sample_dir`, `results_dir`) and `secret.path` to `pathlib.Path` objects relative to `SOURCES/`.
- **Exact Config Keys:**
  - `paths`: `data_dir` (`data/linnaeus5`), `sample_dir` (`data/sample`), `results_dir` (`results`).
  - `crypto`:
    - `key_seed`: `2025`
    - `des3`: `key_bytes: 24`, `iv_bytes: 8`
    - `aes`: `key_bytes: 16`, `iv_bytes: 16`
    - `chaotic`: `x0: 0.785398`, `r: 3.999`, `ecc_seed: 42`
  - `stego`: `cover_size: [256, 256]`, `max_lsb: 3`, `header_lsb: 1`, `scale_up_interpolation: cubic`.
  - `secret`: `path: data/sample/secret.png`, `resize: null`.
  - `benchmark`: `ciphers: [3des, aes, chaotic]`, `splits: [train, test]`, `csv_name: benchmark_results.csv`.
- **Rule:** Never hard-code hyperparameters, keys, seeds, or file paths inside `src/`.

### 3.2 Cryptography Layer (`SOURCES/src/crypto/`) — Strategy Pattern
- Define abstract `BaseCipher` in `src/crypto/base.py` with `encrypt(plaintext: bytes) -> bytes`, `decrypt(ciphertext: bytes) -> bytes`, `name` property, and optional `warmup()` hook.
- Pipeline and steganography modules must depend ONLY on `BaseCipher`.
- **3 Required Branches:**
  1. `des3_cipher.py` (`DES3Cipher`): 3DES-192 (EDE), CBC mode, 24-byte key, 8-byte IV, PKCS7 padding (8B block) via `pycryptodome`. Apply `DES3.adjust_key_parity` and guard against degenerate keys. Instantiate a fresh CBC cipher object per call.
  2. `aes_cipher.py` (`AESCipher`): AES-128, CBC mode, 16-byte key, 16-byte IV, PKCS7 padding (16B block) via `pycryptodome`. Instantiate a fresh CBC cipher object per call.
  3. `chaotic_cipher.py` (`ChaoticCipher`): Logistic Map $x_{n+1} = r \cdot x_n \cdot (1 - x_n)$ ($x_0 = 0.785398$, $r = 3.999$), `@numba.njit` accelerated, scaled deterministically to `uint8` (`clip(floor(x * 256), 0, 255)`), combined with simulated ECC mask (`np.random.default_rng(ecc_seed).integers(0, 256, size=n, dtype=np.uint8)`), stream XOR `S ^ chaos_mask ^ ecc_mask` (no block padding).
- **Key Management:** Keys and IVs are derived deterministically from `crypto.key_seed` (with domain separation between ciphers) and are NEVER stored in stego images.

### 3.3 Steganography Layer (`SOURCES/src/stego/lsb.py`)
- Embed ciphertext bits into **1–3 LSBs** of R, G, B channels of a `256×256` RGB cover using **fully vectorized NumPy bitwise operations** (no per-pixel Python loops).
- Prepend a fixed 16-byte (128-bit) metadata header in the first 128 channel values at `header_lsb = 1` containing magic bytes, `num_lsb`, secret `(H, W)`, `ciphertext_len`, and checksum; embed payload from channel index 128 onward at `num_lsb ∈ {1, 2, 3}`.
- If payload exceeds `max_lsb = 3` capacity, automatically scale up cover image (`cv2.INTER_CUBIC`).
- **Lossless Output Only:** Stego images MUST be saved in `.png` format.

### 3.4 Metrics, Pipeline & Scripts
- `visual.py`: MSE, PSNR, SSIM (`scikit-image`, `channel_axis=-1` for RGB) for Cover vs. Stego.
- `security.py`: `EncTime` (`time.perf_counter()` on `cipher.encrypt` only, after Numba `warmup()`), NPCR, UACI, Entropy (256 bins), Correlation Coefficient — supporting both **Secret vs. Encrypted** and **Stego** measurements.
- `pipeline.py`: End-to-end orchestration.
- `scripts/run_single.py` & `scripts/run_benchmark.py`: Demo Figures 4–5 and 8,000-image Linnaeus 5 CSV benchmark (`tqdm`).

## 4. Phased Implementation Status & Testing Rules
- **Phase 1 (Skeleton & Config):** COMPLETED (by Claude Code).
- **Phase 2:** `src/crypto/` + `tests/test_crypto.py`.
- **Phase 3:** `src/stego/lsb.py` + `src/pipeline.py` + `tests/test_lsb.py` & `tests/test_pipeline.py`.
- **Phase 4:** `src/metrics/` + `scripts/run_single.py` & `scripts/run_benchmark.py`.
- Finish and pass all `pytest` suites for a phase before starting the next; assert exact recovery (`MSE == 0`) end-to-end.
```

### .gitignore

- **Vị trí:** `.gitignore`  |  **Ngôn ngữ:** gitignore  |  **Dòng:** 8  |  **File 2/88**

```gitignore
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
data/linnaeus5/
results/*.csv
results/*.png
.ipynb_checkpoints/
```

### CLAUDE.md

- **Vị trí:** `CLAUDE.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 93  |  **File 3/88**

````markdown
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

### `scripts/`
- `run_single.py`: one cover + secret through all three ciphers; saves cover/secret/encrypted/stego/recovered images and histograms (reproduces Figures 4–5) to `results/`.
- `run_benchmark.py`: all 8,000 Linnaeus 5 images (`data/linnaeus5/`, 5 classes × (1200 train + 400 test), 256×256) × 3 ciphers; per-image rows + averages to CSV (reproduces Table 2). Use `tqdm`.

### `tests/`
`test_crypto.py` (round-trip, key/IV sizes, padding, determinism), `test_lsb.py` (embed/extract round-trip, header, capacity → `num_lsb`, scale-up), `test_pipeline.py` (end-to-end: recovered secret identical, MSE = 0).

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
6. Offline Tkinter Desktop UI (`SOURCES/app.py`, `SOURCES/src/ui/*`, `SOURCES/tests/test_ui_controller.py`) & PyInstaller `.exe` readiness — **strictly follow `Plans/04_TKINTER_UI_SPEC_AND_PLAN.md` without modifying any Phase 1–4 core files**.

## Gitignore note

The root `Project/.gitignore` patterns `data/linnaeus5/` and `results/*.csv|png` contain a slash, so git anchors them to `Project/` and they do **not** match `SOURCES/data/...` or `SOURCES/results/...`. Put project-specific ignores in `SOURCES/.gitignore`.
````

### Docs/145987.md

- **Vị trí:** `Docs/145987.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 298  |  **File 4/88**

````markdown
---
title: "A Hybrid Crypto-Steganography Framework for Secure Image Transfer"
authors: [Snehal Dipak Raut, Sunita P. Ugale, Dinesh M. Chandwadkar]
affiliation: "Dept. of E&TC Engineering, K. K. Wagh Institute of Engineering Education and Research, Nashik (SPPU), India"
venue: "ICITSC 2025 (FusionX Global), Vol. 2, pp. 175-182, SCITEPRESS 2026"
doi: 10.5220/0014598700004852
isbn: 978-989-758-839-6
license: CC BY-NC-ND 4.0
keywords: [3DES, AES, Chaos Encryption, Data Security, LSB Steganography]
source_pdf: 145987.pdf
---

# A Hybrid Crypto-Steganography Framework for Secure Image Transfer

## Abstract

Image sharing over the internet needs secure transmission (e.g., against MITM attacks). The paper proposes a **hybrid cryptography + steganography framework**: a secret payload is encrypted with one of three algorithms — **3DES**, **AES**, or **chaos-based encryption** — and the ciphertext is embedded into a **256×256 colour cover image** using **LSB steganography**. Dual-layer security = cryptographic protection + steganographic concealment.

- Implementation: **MATLAB R2024a**.
- Evaluated on cover, stego, secret, and recovered secret images with **PSNR, MSE, SSIM** and other parameters.
- Findings: **AES-based embedding** gives slightly better perceptual quality (higher PSNR/SSIM) than 3DES and chaos; the **chaos-based** approach gives more randomness and robustness. Integrating encryption with LSB embedding improves both security and imperceptibility.

## 1 Introduction

- Image communication over insecure networks faces interception, tampering, unauthorized access.
- **Encryption alone** → confidentiality, but ciphertext looks suspicious and attracts attackers.
- **Steganography alone** → hides existence, but once detected, data is exposed.
- **Hybrid crypto-steganography**: encrypt sensitive data, then embed the ciphertext into image pixels → balance of robustness and invisibility.
- Paper outline: challenge → benefits of combining → related work → proposed framework (3DES, AES, Chaotic + PRNG Masking, each with LSB) → methodology & metrics → comparative results → conclusion & future work.

## 2 Joint Cryptography Steganography

- Cryptography (AES, DES, RSA) gives confidentiality/integrity but ciphertext looks like random noise → attracts attention; it does not conceal that communication exists.
- Steganography hides the presence of data in media (image/audio/video) but has no intrinsic security if extracted.
- Summary: *cryptography = secure but not invisible; steganography = invisible but not secure.*
- Joint approach: encryption and embedding are **correlated/complementary**, not merely sequential:
  1. Secret image/message is encrypted (strong confusion & diffusion) → noise-like encrypted image.
  2. Encrypted image is embedded into a cover image using LSB or another adaptive embedding technique. Embedding positions / bit layers may be influenced by the cryptographic key (interdependence).
  3. Extraction: retrieve data from stego image, then decrypt with the key to reconstruct the secret. Extracted data is meaningless without the key.

**Figure 1 – Block diagram of Joint Crypto Steganographic System** ([original](145987_assets/fig1_joint_crypto_stego_block_diagram.jpeg))

```mermaid
flowchart LR
    C[Cover Image] --> S[Steganography]
    SI[Secret Image] --> E[Encryption Algorithm]
    E -- Encrypted Image --> S
    S -- Stego Image --> D[Decryption and Recovery]
    D --> R[Recovered Secret Image]
```

## 3 Related Work

- Various steganography-based data hiding methods: Kumar, Nagar & Kumar 2020.
- LSB hiding + genetic-algorithm-based encryption: Kaushik, Jain & Jain 2018.
- Integration of steganography and cryptography: Arora et al. 2021; Radha S. Phadte 2017.
- **DES + LSB** substitution (encrypt first, then embed into LSBs): Basri et al. 2018; Karthikeyan et al. 2017; Yang et al. 2014.
- **AES + LSB** hybrid protecting both content and existence (confidentiality, integrity, authentication): Abbas & Chong 2023; Chikouche & Noureddine 2017; Kotkar et al. 2022; M. Kumar et al. 2022; Ranjan & Bhosale 2016.

## 4 Methodology

Three methods implemented: **3DES-LSB**, **AES-LSB**, **Chaotic + PRNG Masking LSB**.

### 4.1 3DES (Triple Data Encryption Standard)

Symmetric block cipher applying DES three times per 64-bit block, usually **Encrypt-Decrypt-Encrypt (EDE)**, with two or three independent 56-bit keys. Commonly in **CBC mode** (each plaintext block XORed with previous ciphertext block).

1. Convert secret image to bytes; encrypt with 3DES, **192-bit (24-byte) key**, **64-bit (8-byte) IV**, CBC mode.
2. Determine LSB embedding capacity (**1–3 bits per colour channel**) from encrypted data size and cover pixel count.
3. Convert encrypted bytes to bitstream; embed into LSBs of RGB cover pixels.
4. Extract bits from stego LSBs, rebuild encrypted bytes, decrypt with same 3DES key + IV (EDE).
5. Recover secret image by reshaping decrypted bytes to original dimensions.
6. Compute quality metrics (MSE, PSNR, SSIM) and security metrics (NPCR, UACI, mean RGB channel correlation, entropy).

### 4.2 AES LSB

AES: symmetric block cipher, **128-bit blocks**, **128-bit key**; multiple rounds of substitution, permutation, mixing.

Workflow for AES-LSB image steganography:

1. Load all RGB cover images and the grayscale secret image.
2. Convert secret image to bytes; encrypt with **AES-128 (16-byte key + 16-byte IV, CBC mode)**.
3. Determine number of LSBs per colour channel (1–3) needed for the whole encrypted payload.
4. Convert AES-encrypted bytes to a bitstream.
5. Embed each bit into LSBs across R, G, B channels according to capacity.
6. Generate stego image.
7. Extract LSBs from stego → bitstream → bytes → decrypt with same AES key + IV.
8. Recover and reshape the secret image.
9. Compute MSE, PSNR, SSIM, NPCR, UACI, mean channel-wise correlation, entropy for each stego image.

### 4.3 Chaotic + PRNG Masking LSB Steganography

Combines (simulated) **elliptic curve cryptography (ECC)** and **chaotic masking (logistic map)** as a dual encryption layer before LSB embedding into RGB covers.

#### 4.3.1 Chaotic Mask Generation (Logistic Map)

Pseudorandom chaotic sequence $\{x_n\}$:

$$x_{n+1} = r \times x_n \times (1 - x_n) \tag{1}$$

- $x_0 = 0.785398$ (initial condition)
- $r = 3.999$ (system parameter)
- $x_n$ is generated iteratively and scaled to 0–255 to form the chaotic mask.

#### 4.3.2 ECC Mask (Simulated)

Pseudo-random byte sequence from a **fixed random seed**, simulating an ECC key stream.

**Combined encryption (XOR):** secret image bytes $S$ are XORed with both masks:

$$\text{encBytes} = S \oplus \text{chaosMask} \oplus \text{ecc\_key\_mask} \tag{2}$$

Double XOR → security from chaos-induced randomness + ECC key masking.

#### 4.3.3 Embedding Encrypted Bits

Encrypted bytes → bits → embedded into the `numLSB` least significant bits of cover pixels. If bits needed exceed capacity, the cover image is **resized (scaled up)** before embedding.

**Figure 2 – Block Diagram of Chaotic + PRNG Masking Encryption** ([original](145987_assets/fig2_chaotic_prng_masking_encryption.jpeg))

```mermaid
flowchart LR
    S[Secret image converted to Bytes] --> X1((XOR))
    P1[/"x0, r, and length N"/] --> CM[Chaotic Mask Generator]
    CM -- Pseudorandom chaotic sequence --> X1
    P2[/"Fixed random seed, length N"/] --> EM[ECC Mask Generator]
    EM --> RB[Random byte mask]
    X1 --> X2((XOR))
    RB --> X2
    X2 --> OUT[Encrypted secret image bytes]
```

**Chaotic LSB Embedding and Extraction Algorithm**

1. Produce a pseudorandom mask with the logistic chaotic map for the secret image size.
2. Simulate an ECC mask as a strong random key.
3. XOR secret bytes with chaotic and ECC masks → encrypted payload.
4. Transform payload into a bit sequence.
5. Determine required number of LSBs; resize cover if needed so all bits fit.
6. Insert bits into LSBs of cover pixels → stego image.
7. Recover bits from stego LSBs, rebuild encrypted secret, decrypt using ECC and chaotic masks.
8. Calculate MSE, PSNR, SSIM, entropy, NPCR, UACI, correlation.
9. Visual analysis: save/display original, stego, encrypted, recovered images + histograms.
10. Results export: record metrics per test into a CSV file.

**Table 1 – Comparison between AES, 3DES and Chaotic LSB in the implemented methods**

| Aspect / Metric | 3DES-LSB | AES-LSB | Chaotic-LSB |
|---|---|---|---|
| Encryption algorithm | 192-bit 3DES (CBC, 8B IV) | 128-bit AES (CBC, 16B IV) | Chaotic + PRNG Masking Encryption |
| Block size | 64 bits | 128 bits | N/A (stream / byte-wise) |
| Key / Parameter | 24-byte key + 8-byte IV | 16-byte key + 16-byte IV | Logistic map (x0=0.785398, r=3.999), ECC simulated mask (random uint8 vector) |
| Padding | 8 bytes | 16 bytes | No block padding; byte stream / XOR |

### 4.4 Evaluation Parameters

#### 4.4.1 Visual Quality Analysis

Embedding may slightly change pixels; MSE, PSNR, SSIM measure imperceptibility.

**MSE (Mean Squared Error)** – pixel-wise error between original and stego; lower is better (ideal ≈ 0).

$$MSE = \frac{1}{M \times N}\sum_{i=0}^{M}\sum_{j=0}^{N}\left[I(i,j) - K(i,j)\right]^2 \tag{3}$$

- $M \times N$: total pixels; $I(i,j)$: original pixel; $K(i,j)$: stego pixel.

**PSNR (Peak Signal-to-Noise Ratio)** – extent of alteration in stego vs. original; higher is better.

$$PSNR = 10\log_{10}\left(\frac{255^2}{MSE}\right) \tag{4}$$

(Paper says "MSE measured with Eq. 1"; it actually refers to Eq. 3.)

**SSIM (Structural Similarity Index)** – similarity between original and stego.

$$SSIM(x,y) = \frac{(2\mu_x\mu_y + C_1)(2\sigma_{xy} + C_2)}{(\mu_x^2 + \mu_y^2 + C_1)(\sigma_x^2 + \sigma_y^2 + C_2)} \tag{5}$$

- $x, y$: original and stego images; $\mu_x, \mu_y$: means; $\sigma_x^2, \sigma_y^2$: variances; $\sigma_{xy}$: covariance; $C_1, C_2$: stabilizing constants.

#### 4.4.2 Statistical Analysis

**Histogram** – pixel intensity distribution. A stego image's histogram should closely mimic the cover's; an encrypted image's histogram should be **uniform** (high randomness → strong encryption, resistant to statistical detection).

#### 4.4.3 Differential Analysis

**NPCR (Number of Pixel Change Rate)** – how many pixels change between original and encrypted images (sensitivity to image/key changes).

$$NPCR = \frac{1}{mn}\sum_{i,j=1}^{mn} E_T(i,j) \times 100\% \tag{6}$$

$$E_T(i,j) = \begin{cases} 0 & \text{if } I_0(i,j) = I_e(i,j) \\ 1 & \text{if } I_0(i,j) \neq I_e(i,j) \end{cases}$$

- $m, n$: image dimensions; $I_0, I_e$: pixel values of original and encrypted images.

**UACI (Unified Average Change Intensity)** – average intensity difference between original and encrypted images; higher = stronger encryption; **33.44%** considered the minimum acceptable level.

$$UACI = \frac{1}{mn}\left(\sum_{i=0}^{m}\sum_{j=0}^{n}\frac{|I_0(i,j) - I_e(i,j)|}{255}\right) \times 100\% \tag{7}$$

#### 4.4.4 Entropy Analysis

Average information per pixel; measures randomness of encrypted image (ideal ≈ 8 for 8-bit).

$$H = -\sum_{i=0}^{L-1} p_i \log_2 p_i \tag{8}$$

- $H$: entropy; $L$: number of possible pixel values (256 for 8-bit grayscale); $p_i$: probability of pixel value $i$.

#### 4.4.5 Correlation Coefficient (CC)

Relationship between pixel values of original and encrypted images. Originals have strong correlation; encrypted images should have **CC ≈ 0**.

#### 4.4.6 Speed Analysis

Execution time of the algorithm; lower = more efficient.

## 5 Experimental Results and Discussion

**Dataset: Linnaeus 5** – colour images **256×256**, 5 classes: berry, bird, dog, flower, other. 1200 training + 400 test images per class. **All 8,000 images** used; metrics are averaged.

**Figure 3 – Cover image samples from Linnaeus 5 dataset**: grid of thumbnails, one row per class (berry, bird, dog, flower, other).

![Figure 3: Linnaeus 5 samples](145987_assets/fig3_linnaeus5_cover_samples.jpeg)

**Figure 4 – Cover and secret images with their histograms**

| Sample Cover Image (blackberries, 256×256 RGB) | Secret Image (grayscale coins – payload) |
|---|---|
| ![cover](145987_assets/fig4a_cover_image.jpeg) | ![secret](145987_assets/fig4b_secret_image.png) |
| ![cover hist](145987_assets/fig4c_cover_histogram.jpeg) | ![secret hist](145987_assets/fig4d_secret_histogram.jpeg) |
| Cover histogram: broad, smooth single hump peaking ~6500 around intensity 100–120, spanning ~0–255 | Secret histogram: very sharp spike (~4500) near intensity ~60–70 (dark background), small low bump ~170–220 (coins) |

The cover has rich colour and complex pixel patterns → good carrier.

**Figure 5 – Comparison of 3DES-LSB, AES-LSB and ECC Chaotic Steganography (encrypted secret images and histograms)**

| Row | 3DES-LSB | AES-LSB | Chaotic + PRNG Masking |
|---|---|---|---|
| 1. Encrypted secret image | ![](145987_assets/fig5_3des_encrypted_secret.jpeg) | ![](145987_assets/fig5_aes_encrypted_secret.jpeg) | ![](145987_assets/fig5_chaotic_encrypted_secret.jpeg) |
| 2. Histogram of encrypted secret | ![](145987_assets/fig5_3des_encrypted_hist.jpeg) | ![](145987_assets/fig5_aes_encrypted_hist.jpeg) | ![](145987_assets/fig5_chaotic_encrypted_hist.jpeg) |
| 3. Stego histogram | ![](145987_assets/fig5_3des_stego_hist.jpeg) | ![](145987_assets/fig5_aes_stego_hist.jpeg) | ![](145987_assets/fig5_chaotic_stego_hist.jpeg) |

Interpretation (text-only summary of Figure 5):
- **Row 1**: all three encrypted secrets look like uniform random noise → strong encryption.
- **Row 2**: encrypted-secret histograms are nearly **flat/uniform** for all methods → high randomness, resistant to statistical attacks.
- **Row 3**: stego histograms closely match the cover histogram (same single-hump shape) → minimal embedding distortion.

**Table 2 – Statistical performance of 3DES, AES and Chaotic algorithms (averages over 8,000 images)**

| Metric | 3DES | AES | Chaotic + PRNG Masking |
|---|---|---|---|
| Avg. MSE | 0.499975 | 0.500006 | 0.499321 |
| Avg. PSNR (dB) | 51.15389 | 51.15373 | 51.14436 |
| Avg. SSIM | 0.998495 | 0.998494 | 0.998099 |
| Avg. EncTime (s) | 0.003552 | 0.000601 | 3.62E-05 |
| NPCR (%) | 99.59214 | 99.61924 | 99.63957 |
| UACI (%) | 30.80843 | 30.81756 | 30.96067 |
| Avg. Correlation | 0.00032 | -0.00407 | -0.00984 |
| Avg. Entropy | 7.047627 | 7.047762 | 6.952836 |

Observations from Table 2:
- Visual quality is almost identical across methods (PSNR ≈ 51.15 dB, SSIM ≈ 0.998).
- Chaotic is fastest by ~2 orders of magnitude (3.62e-5 s vs 6.01e-4 s AES vs 3.55e-3 s 3DES).
- Chaotic has marginally highest NPCR/UACI but lowest entropy (6.95 vs ~7.05).
- Note: all UACI values (~30.8–31.0%) are below the 33.44% threshold the paper itself cites; entropy is well below the ideal 8.

## 6 Conclusion

- All three methods (3DES-LSB, AES-LSB, Chaotic + PRNG Masking LSB) give excellent image quality and strong security (high PSNR, SSIM, NPCR, UACI).
- **ECC Chaotic** has significantly lower computation time → suited to speed-critical applications.
- ECC Chaotic shows the highest sensitivity to input changes (marginally better NPCR/UACI), but its slightly lower entropy needs further investigation for possible randomness weaknesses.
- Choice depends on application: **ECC Chaotic** for efficiency/fast processing; **AES / 3DES** for established security protocols.

## 7 Future Work

- Adaptive parameter tuning for ECC chaotic steganography (stronger encryption without losing speed).
- Combine SLMM with advanced embedding techniques to raise capacity while keeping imperceptibility.
- Evaluate resistance to emerging steganalysis attacks.
- Extend to video and audio.
- Build a comprehensive system integrating these improvements for real-world use.

## References

1. Abbas, Z., Chong, K. T. (2023). A Novel Approach Towards Fusion of Steganography and Cryptography for Enhanced Data Security Using RGB Image. IEEE Int. Conf. on Electro Information Technology, pp. 309–313.
2. AL-Shaaby, A. A., AlKharobi, T. (2017). Cryptography and Steganography: New Approach. Transactions on Networks and Communications 5(6). doi:10.14738/tnc.56.3914.
3. Arora, H., Soni, G. K., Kushwaha, R. K., Prasoon, P. (2021). Digital Image Security Based on the Hybrid Model of Image Hiding and Encryption. ICCES 2021, pp. 1153–1157. (Also listed as an undated duplicate.)
4. Awadh, W. A., Alasady, A. S., Hamoud, A. K. (2022). Hybrid Information Security System via Combination of Compression, Cryptography, and Image Steganography. IJECE 12(6):6574–84. doi:10.11591/ijece.v12i6.pp6574-6584.
5. Babu, V. S., Helen K. J. (2015). A Study on Combined Cryptography and Steganography. Vol. 2. arcjournals.org.
6. Basri, M., Mawengkang, H., Zamzami, E. M. (2018). Cloud Computing Security Model with Combination of DES and LSB. J. Phys.: Conf. Series, Vol. 970.
7. Chikouche, S. L., Noureddine, C. (2017). An Improved Approach for LSB-Based Image Steganography Using AES Algorithm. ICEE-B, IEEE.
8. Karthikeyan, B., Deepak, A., Subalakshmi, K. S. (2017). A Combined Approach of Steganography with LSB Encoding Technique and DES Algorithm. AEEICB17, IEEE.
9. Kaushik, P., Jain, M., Jain, A. (2018). A Pixel-Based Digital Medical Images Protection Using Genetic Algorithm. Vol. 11. irphouse.com.
10. Kotkar, A., Khadapkar, S., Gupta, A., Jangale, S. (2022). Multiple Layered Security Using Combination of Cryptography with Rotational, Flipping Steganography and Message Authentication. ICDSIS 2022, IEEE.
11. Kumar, S., Nagar, H., Kumar, M. (2020). Comparative Analysis of Different Steganography Technique for Image or Data Security. IJAST 29(4):11246–53.
12. Mittal, M., Gupta, S., Keserwani, P. K., Govil, M. C. (2023). Security Enhancement Using Vectoring, Cryptography and Steganography. ISACC 2023, IEEE.
13. Rashmi N., Jyothi K. (2018). An Improved Method for Reversible Data Hiding Steganography Combined with Cryptography. Int. Conf. on Inventive Systems and Control, p. 908.
14. Pekerti, A. A., Sasongko, A., Indrayanto, A. (2024). Secure End-to-End Voice Communication: A Comprehensive Review of Steganography, Modem-Based Cryptography, and Chaotic Cryptography Techniques. IEEE Access 12:75146–68. doi:10.1109/ACCESS.2024.3405317.
15. Radha S. Phadte (2017). Enhanced Blend of Image Steganography And [Cryptography]. IEEE.
16. Taha, M. S., Rahim, M. S. M., Lafta, S. A., Hashim, M. M., Alzuabidi, H. M. (2019). Combination of Steganography and Cryptography: A Short Survey. IOP Conf. Series: MSE, Vol. 518.
17. Tripathi, R., Umrao, L. S., Tripathi, A. (2021). Review on Metamorphic Cryptography: A Combined Approach of Cryptography and Steganography Techniques. ICACFCT 2021, pp. 237–242.

*(Cited in text but missing from the reference list: Yang et al. 2014; M. Kumar et al. 2022; Ranjan & Bhosale 2016.)*
````

### Plans/01_TECHNICAL_SPEC.md

- **Vị trí:** `Plans/01_TECHNICAL_SPEC.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 303  |  **File 5/88**

````markdown
# Đặc tả Kỹ thuật Toàn diện (Technical Specification)

**Dự án:** Tái hiện bài báo *"A Hybrid Crypto-Steganography Framework for Secure Image Transfer"* (Snehal Dipak Raut et al., ICITSC 2025, trang 175–182) từ MATLAB R2024a sang Python 3.12.  
**Môn học:** CT204 – An toàn và Bảo mật Thông tin.  
**Tài liệu liên kết:** [Docs/145987.md](../Docs/145987.md) | [03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md](./03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md) *(Hồ sơ lý giải 10 quyết định thiết kế BM-01 → BM-10)*

---

## 1. Kiến trúc Tổng thể & Quy ước Biểu diễn Dữ liệu

Hệ thống bảo vệ ảnh bí mật qua **2 lớp bảo mật nối tiếp**:
1. **Cryptography Layer (`src/crypto/`):** Biến đổi ảnh xám bí mật $S \in \{0,\dots,255\}^{H_s \times W_s}$ thành chuỗi byte bản mã nhiễu ngẫu nhiên bằng một trong 3 thuật toán theo mẫu thiết kế **Strategy Pattern** (`3DES-CBC`, `AES-128-CBC`, `Chaotic Logistic Map + Simulated ECC Mask`).
2. **Steganography Layer (`src/stego/lsb.py`):** Đóng gói bản mã kèm Header 16-byte tự mô tả rồi nhúng vào **1–3 bit ít quan trọng nhất (LSB)** trên 3 kênh màu R, G, B của ảnh phủ $C \in \{0,\dots,255\}^{256 \times 256 \times 3}$ (tự động phóng đại ảnh phủ nếu vượt sức chứa 3 LSB), xuất ra ảnh Stego định dạng nén không mất dữ liệu (`.png`).

### Quy ước Biểu diễn Bộ nhớ Chuẩn (Theo quyết định `BM-01`, `BM-02`)
- **Thứ tự mảng (`BM-02`):** Toàn bộ mảng ảnh trong hệ thống chuẩn hóa theo **`Row-major` (C-contiguous)** của NumPy:
  - Ảnh bí mật (`secret`): mảng 2D `uint8` kích thước `(H_s, W_s)`. Chuyển sang byte bằng `np.ascontiguousarray(secret, dtype=np.uint8).tobytes()`.
  - Ảnh phủ / ảnh giấu tin (`cover` / `stego`): mảng 3D `uint8` theo thứ tự kênh **RGB** `(H_c, W_c, 3)` (pixel-interleaved). Mọi thao tác đọc/ghi qua OpenCV (`cv2.imread`/`cv2.imwrite`) phải chuyển đổi `BGR ↔ RGB` ngay tại ranh giới hàm I/O.
- **Kích thước chuẩn của ảnh bí mật mẫu (`BM-01`):**
  - File mẫu mặc định `SOURCES/data/sample/secret.png` được chuẩn hóa về kích thước **`246 × 300` (`73,800` bytes)** — khớp chính xác với ảnh `coins.png` của MATLAB được tác giả dùng ở Hình 4–5.
  - Tham số `secret.resize` trong `default.yaml` (hoặc cờ CLI `--secret-size H W`) hỗ trợ chuyển đổi linh hoạt sang **`[156, 156]` (`24,336` bytes, lấp ~99.1% sức chứa 1-LSB của ảnh `256×256×3`)** để tái hiện điều kiện `MSE ≈ 0.50, PSNR ≈ 51.15 dB` của Bảng 2.

```mermaid
flowchart LR
    subgraph Sender ["Phía gửi (Encrypt + Embed)"]
        S["Secret Image<br/>(H_s × W_s, uint8, C-order)"] --> B1["tobytes()"]
        B1 --> ENC["BaseCipher.encrypt()<br/>3DES | AES | Chaotic"]
        ENC --> HDR["Header 16B (1-LSB)<br/>+ Full Ciphertext (1–3 LSB)"]
        COV["Cover Image<br/>(256 × 256 × 3, RGB)"] --> EMB["lsb.embed()<br/>Vectorized NumPy + Auto Scale-up"]
        HDR --> EMB
        EMB --> STG["Stego Image (.png)<br/>Lossless"]
    end

    subgraph Receiver ["Phía nhận (Extract + Decrypt)"]
        STG --> EXT["lsb.extract()<br/>flat[0:128] -> Header -> Payload"]
        EXT --> DEC["BaseCipher.decrypt()"]
        DEC --> REC["Reshape (H_s, W_s)<br/>Recovered Secret (MSE = 0)"]
    end

    subgraph Eval ["Đánh giá Kép (Dual Metrics - BM-08)"]
        COV -.-> VIS["visual.py (Cover_used vs Stego)<br/>MSE (÷ 3HW), PSNR, SSIM"]
        STG -.-> VIS
        S -.-> SEC["security.py<br/>1) *_enc (Secret vs Encrypted View)<br/>2) *_stego (Cover vs Stego / Stego)"]
        ENC -.-> SEC
        STG -.-> SEC
    end
```

---

## 2. Hợp đồng Cấu hình Chuẩn (Khớp Giai đoạn 1)

Mọi module từ Giai đoạn 2–4 **bắt buộc** đọc cấu hình qua `src.config.load_config()` từ [SOURCES/configs/default.yaml](../SOURCES/configs/default.yaml):

| Nhóm | Khóa YAML đầy đủ | Kiểu từ `load_config()` | Giá trị mặc định | Ghi chú kỹ thuật |
|---|---|---|---|---|
| `paths` | `paths.data_dir` | `Path` (tuyệt đối) | `SOURCES/data/linnaeus5` | `{train,test}/{berry,bird,dog,flower,other}/*.jpg` |
| `paths` | `paths.sample_dir` | `Path` (tuyệt đối) | `SOURCES/data/sample` | Chứa `secret.png` (`246×300`) & `cover.jpg` |
| `paths` | `paths.results_dir` | `Path` (tuyệt đối) | `SOURCES/results` | Lưu ảnh `.png`, histogram và file `.csv` |
| `crypto` | `crypto.key_seed` | `int` | `2025` | Hạt giống gốc sinh key/IV tất định (tách miền SHA-256) |
| `crypto` | `crypto.des3.key_bytes` | `int` | `24` | 192-bit 3DES (3-key EDE) |
| `crypto` | `crypto.des3.iv_bytes` | `int` | `8` | 64-bit IV cho CBC |
| `crypto` | `crypto.aes.key_bytes` | `int` | `16` | 128-bit AES |
| `crypto` | `crypto.aes.iv_bytes` | `int` | `16` | 128-bit IV cho CBC |
| `crypto` | `crypto.chaotic.x0` | `float` | `0.785398` | Điều kiện đầu Logistic Map (Eq. 1) |
| `crypto` | `crypto.chaotic.r` | `float` | `3.999` | Tham số hỗn loạn Logistic Map (Eq. 1) |
| `crypto` | `crypto.chaotic.ecc_seed` | `int` | `42` | Seed cố định sinh mặt nạ ECC mô phỏng |
| `stego` | `stego.cover_size` | `list[int]` | `[256, 256]` | `[H_c, W_c]` chuẩn của ảnh cover |
| `stego` | `stego.max_lsb` | `int` | `3` | Số bit LSB tối đa trên mỗi kênh R, G, B |
| `stego` | `stego.header_lsb` | `int` | `1` | Số bit LSB cố định cho vùng Header (`flat[0:128]`) |
| `stego` | `stego.scale_up_interpolation` | `str` | `"cubic"` | Ánh xạ sang `cv2.INTER_CUBIC` |
| `secret` | `secret.path` | `Path` (tuyệt đối) | `SOURCES/data/sample/secret.png` | Ảnh xám bí mật (`246×300` chuẩn MATLAB) |
| `secret` | `secret.resize` | `list[int] \| None` | `null` | `null` giữ `246×300`; `[156, 156]` để chạy kịch bản 1-LSB Bảng 2 |
| `benchmark` | `benchmark.ciphers` | `list[str]` | `["3des", "aes", "chaotic"]` | Danh sách thuật toán chạy batch |
| `benchmark` | `benchmark.splits` | `list[str]` | `["train", "test"]` | Tập con Linnaeus 5 (tổng 8,000 ảnh) |
| `benchmark` | `benchmark.csv_name` | `str` | `"benchmark_results.csv"` | Xuất tại `paths.results_dir / csv_name` |

---

## 3. Đặc tả Chi tiết Từng Module (Đã tích hợp Quyết định `BM-01` → `BM-10`)

### 3.1 Giai đoạn 2: Tầng Mã hóa (`SOURCES/src/crypto/`)

#### 3.1.1 `src/crypto/base.py` (Quyết định `BM-03`, `BM-05`)
```python
class BaseCipher(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        """Tên chuẩn hóa: '3des' | 'aes' | 'chaotic'."""

    @property
    def block_size(self) -> int | None:
        """Kích thước khối tính bằng byte (8 cho 3DES, 16 cho AES, None cho Chaotic)."""
        return None

    @abstractmethod
    def encrypt(self, plaintext: bytes) -> bytes:
        """Mã hóa chuỗi byte đầu vào thành chuỗi byte bản mã."""

    @abstractmethod
    def decrypt(self, ciphertext: bytes) -> bytes:
        """Giải mã chuỗi byte bản mã về nguyên bản plaintext."""

    def warmup(self) -> None:
        """Khởi động trước khi đo EncTime (dùng cho Numba JIT ở ChaoticCipher)."""
        return None


def derive_bytes(seed: int, length: int, label: str) -> bytes:
    """Sinh chuỗi byte tất định tách miền (BM-03):
    digest = hashlib.sha256(f'{seed}:{label}'.encode('utf-8')).digest()
    rng = np.random.default_rng(int.from_bytes(digest, 'big'))
    return rng.integers(0, 256, size=length, dtype=np.uint8).tobytes()
    """


def ciphertext_to_image_view(ciphertext: bytes, secret_shape: tuple[int, int]) -> np.ndarray:
    """Chuyển bản mã sang mảng 2D (H_s, W_s) uint8 phục vụ hiển thị & tính NPCR/UACI (BM-05).
    Cắt đúng H_s * W_s byte đầu (bỏ phần byte dôi PKCS7 ở cuối mà KHÔNG đệm 255 giả tạo).
    """
```

#### 3.1.2 `src/crypto/des3_cipher.py` (`DES3Cipher` — Quyết định `BM-03`, `BM-05`)
- **Thuật toán:** 3DES-192 (EDE), chế độ CBC (`DES3.MODE_CBC`), đệm chuẩn **PKCS#7** (`block_size = 8`).
- **Chữ ký:**
  - `__init__(self, key: bytes, iv: bytes) -> None`
  - `@classmethod def from_config(cls, cfg: dict[str, Any], *, seed_offset: int = 0) -> DES3Cipher`
    *(Tham số `seed_offset` mặc định `0` giữ khóa cố định từ `crypto.key_seed`; khi truyền `seed_offset = img_idx` hỗ trợ chế độ `--vary-key-per-image` ở `BM-03`.)*
- **Ràng buộc bắt buộc:**
  1. Kiểm tra `len(key) == 24`, `len(iv) == 8`.
  2. Gọi `DES3.adjust_key_parity(key)` và thử tạo `DES3.new(adjusted_key, DES3.MODE_CBC, iv=iv)` ngay trong `__init__` để bắt lỗi khóa suy biến ($K_1 = K_2$ hoặc $K_2 = K_3$). Trong `from_config`, dùng nhãn `f"3des:key:{attempt}"` tăng dần `attempt` nếu rơi vào khóa suy biến, và nhãn `"3des:iv"` cho IV.
  3. Tạo mới đối tượng `DES3.new(...)` trong **mỗi lần gọi** `encrypt()` / `decrypt()` để không rò rỉ trạng thái CBC.
  4. Khi `decrypt`: kiểm tra `len(ciphertext) > 0` và `len(ciphertext) % 8 == 0` trước khi `unpad(..., 8, style="pkcs7")`.

#### 3.1.3 `src/crypto/aes_cipher.py` (`AESCipher` — Quyết định `BM-03`, `BM-05`)
- **Thuật toán:** AES-128, chế độ CBC (`AES.MODE_CBC`), đệm chuẩn **PKCS#7** (`block_size = 16`).
- **Chữ ký:**
  - `__init__(self, key: bytes, iv: bytes) -> None`
  - `@classmethod def from_config(cls, cfg: dict[str, Any], *, seed_offset: int = 0) -> AESCipher`
- **Ràng buộc bắt buộc:**
  1. Kiểm tra `len(key) == 16`, `len(iv) == 16`; dùng nhãn `"aes:key"` và `"aes:iv"` trong `derive_bytes(key_seed + seed_offset, ...)`.
  2. Tạo mới `AES.new(self._key, AES.MODE_CBC, iv=self._iv)` mỗi lần gọi `encrypt()` / `decrypt()`.
  3. Kiểm tra `len(ciphertext) > 0` và `len(ciphertext) % 16 == 0` khi giải mã.

#### 3.1.4 `src/crypto/chaotic_cipher.py` (`ChaoticCipher` — Quyết định `BM-04`, `BM-10`)
- **Thuật toán & Quy tắc lượng tử hóa cố định (`BM-04`):**
  - Sinh chuỗi hỗn loạn Logistic Map trên kiểu `float64` bằng `@numba.njit(cache=True)`:
    $$x_{n+1} = r \cdot x_n \cdot (1 - x_n), \quad \text{chaosMask}[n] = \text{clip}\left(\lfloor x_{n+1} \times 256.0 \rfloor,\, 0,\, 255\right), \quad n = 0, \dots, N-1$$
    *(Bắt đầu lưu từ $x_1$, bỏ qua giá trị khởi tạo $x_0$.)*
  - Sinh mặt nạ ECC mô phỏng:
    $$\text{eccMask} = \text{np.random.default\_rng}(\text{ecc\_seed}).\text{integers}(0, 256, \text{size}=N, \text{dtype}=\text{np.uint8})$$
  - Phép mã hóa / giải mã (Stream XOR đối xứng, không block padding):
    $$\text{out} = S \oplus \text{chaosMask} \oplus \text{eccMask}$$
- **Chữ ký & Chế độ Cache Tường minh (`BM-10`):**
  ```python
  class ChaoticCipher(BaseCipher):
      def __init__(
          self,
          x0: float,
          r: float,
          ecc_seed: int,
          *,
          cache_mask: bool = False,
      ) -> None: ...

      @classmethod
      def from_config(
          cls,
          cfg: dict[str, Any],
          *,
          seed_offset: int = 0,
          cache_mask: bool = False,
      ) -> ChaoticCipher: ...

      def warmup(self) -> None:
          """Biên dịch trước hàm @numba.njit trên mảng nháp 16 bytes."""
  ```
  - **`seed_offset` trên `ChaoticCipher`:** Chỉ cộng `seed_offset` vào `ecc_seed` (giữ nguyên `x0 = 0.785398` và `r = 3.999` của bài báo để không rơi khỏi miền hỗn loạn).
  - **Mặc định `cache_mask = False`:** Mỗi lần gọi `encrypt`/`decrypt` đều tính động `chaos_mask` (qua Numba JIT `logistic_mask(x0, r, n)`) và `ecc_mask` để phản ánh trung thực chi phí toàn phần của thuật toán.
  - **Khi bật `cache_mask = True`:** Lưu cache cặp mặt nạ tổng hợp `combined_mask(n) = chaos_mask ^ ecc_mask` theo độ dài `N` gần nhất để phục vụ thí nghiệm đo tốc độ XOR keystream thuần (đối chiếu con số `3.62e-5 s` của Bảng 2). *(Lưu ý: không sửa in-place mảng trả về từ `combined_mask`).*
- **Kiểm tra biên:** Ném `ValueError` nếu không thỏa `0.0 < x0 < 1.0` hoặc `0.0 < r <= 4.0` (kể cả `NaN`/`Inf`); trả về `b""` nếu đầu vào `b""`.

#### 3.1.5 `src/crypto/__init__.py` (Factory)
```python
def create_cipher(
    name: str,
    cfg: dict[str, Any],
    *,
    seed_offset: int = 0,
    cache_chaotic_mask: bool = False,
) -> BaseCipher:
    """Khởi tạo cipher từ tên ('3des' | 'des3' | 'aes' | 'chaotic') và cấu hình."""
```

---

### 3.2 Giai đoạn 3: Tầng Giấu tin LSB (`SOURCES/src/stego/lsb.py`) & Pipeline (`SOURCES/src/pipeline.py`)

#### 3.2.1 Giao thức Nhị phân Header 16-byte (Quyết định `BM-06`)

Đóng gói cố định **16 bytes = 128 bits** theo Big-Endian `struct.Struct(">4sBBHHIH")`:

| Offset (Byte) | Trường | Kiểu | Độ lớn | Mô tả |
|---|---|---|---|---|
| `0..3` | `magic` | `4s` | 4 B | Hằng số `b"HCST"` |
| `4` | `version` | `B` | 1 B | Phiên bản = `1` |
| `5` | `num_lsb` | `B` | 1 B | Số LSB dùng cho vùng Payload (`1..max_lsb`) |
| `6..7` | `secret_h` | `H` | 2 B | Chiều cao ảnh bí mật $H_s$ (`1..65535`) |
| `8..9` | `secret_w` | `H` | 2 B | Chiều rộng ảnh bí mật $W_s$ (`1..65535`) |
| `10..13` | `ciphertext_len` | `I` | 4 B | Số byte chính xác của `ciphertext` (gồm cả PKCS#7 padding) |
| `14..15` | `crc16` | `H` | 2 B | `zlib.crc32(header[:14]) & 0xFFFF` kiểm tra toàn vẹn Header |

#### 3.2.2 Phân vùng Kênh màu, Chọn `num_lsb` & Auto Scale-up (Quyết định `BM-06`, `BM-07`)

Trên mảng kênh màu trải phẳng C-order `flat = cover_used.reshape(-1)` có tổng độ dài $M = H_c \cdot W_c \cdot 3$:
1. **Vùng Header (`flat[0:128]`):** Luôn nhúng 128 bit Header vào **`header_lsb = 1` LSB** đầu tiên (`(flat[:128] & 0xFE) | header_bits`).
2. **Quy tắc bậc thang `num_lsb` & Phóng đại ảnh Cover (`BM-07`):**
   - Số kênh dành cho Payload: $M_{\text{avail}} = M - 128$. Số bit bản mã: $B = 8 \times \text{ciphertext\_len}$.
   - Nếu tồn tại $k \in \{1, \dots, \text{max\_lsb}\}$ sao cho $B \le M_{\text{avail}} \cdot k$: chọn $k$ nhỏ nhất, giữ nguyên ảnh cover (`was_scaled_up = False`).
   - Nếu $B > M_{\text{avail}} \cdot \text{max\_lsb}$ (vượt sức chứa 3-LSB):
     - Giữ `num_lsb = max_lsb` ($3$).
     - Tính $M_{\text{req}} = \lceil B / \text{max\_lsb} \rceil + 128$, hệ số phóng đại đẳng hướng $s = \sqrt{M_{\text{req}} / (H_c \cdot W_c \cdot 3)}$.
     - Kích thước mới $H'_c = \lceil H_c \cdot s \rceil$, $W'_c = \lceil W_c \cdot s \rceil$ (nếu $3 H'_c W'_c < M_{\text{req}}$ thì cộng thêm `1` vào chiều nhỏ hơn).
     - Phóng đại ảnh cover bằng `cv2.resize(cover_rgb, (W'_c, H'_c), interpolation=cv2.INTER_CUBIC)` tạo thành `cover_used`, đặt `was_scaled_up = True`.
3. **Vùng Payload (`flat[128 : 128 + N_used]`):**
   - Đệm `0` tối đa $k - 1$ bit ở cuối mảng bit bản mã cho chẵn bội số của $k$, gom nhóm `(N_used, k)` và ghi vào $k$ bit thấp bằng phép mặt nạ bit NumPy vector hóa **100% không vòng lặp pixel**.

#### 3.2.3 Chữ ký hàm trong `src/stego/lsb.py` & `src/pipeline.py`
```python
@dataclass(frozen=True)
class EmbedResult:
    stego_rgb: np.ndarray          # Ảnh stego sau nhúng (H'_c, W'_c, 3) uint8
    cover_used_rgb: np.ndarray     # Ảnh cover cùng kích thước (H'_c, W'_c, 3) dùng đối chiếu MSE/PSNR (BM-07)
    num_lsb: int                   # Số LSB thực tế đã dùng cho payload (1..3)
    secret_shape: tuple[int, int]
    ciphertext_len: int
    was_scaled_up: bool


def embed(
    cover_rgb: np.ndarray,
    ciphertext: bytes,
    secret_shape: tuple[int, int],
    *,
    max_lsb: int = 3,
    interpolation: str = "cubic",
) -> EmbedResult: ...


def extract(stego_rgb: np.ndarray) -> tuple[bytes, tuple[int, int], int]:
    """Trả về (ciphertext, secret_shape, num_lsb) độc lập 100% từ ảnh stego.
    Ném ValueError nếu ảnh quá nhỏ (< 128 kênh), sai magic 'HCST', sai CRC16, hoặc tràn biên.
    """
```
- Trong `src/pipeline.py` (các hàm đã chốt từ Giai đoạn 3):
  - I/O an toàn Unicode Windows (`np.fromfile` + `cv2.imdecode` / `cv2.imencode` + `tofile`): `read_rgb(path, size=None)`, `read_gray(path, size=None)`, `save_stego_png(path, stego_rgb)` (bắt buộc đuôi `.png`).
  - Nghiệp vụ: `hide(secret, cover_rgb, cipher, ...)`, `reveal(stego_rgb, cipher)`, `run_pipeline(...) -> PipelineResult`, `run_from_config(...) -> PipelineResult`.
  - Ở Giai đoạn 4: tích hợp bấm giờ `enc_time_s` quanh `cipher.encrypt(...)` (sau `warmup` khi bật) và điền đầy đủ `PipelineResult.metrics` (mặc định `compute_metrics: bool = True`).

---

### 3.3 Giai đoạn 4: Tầng Đánh giá (`SOURCES/src/metrics/`) & Scripts (`SOURCES/scripts/`)

#### 3.3.1 `src/metrics/visual.py` (Quyết định `BM-07`, `BM-09`)
So sánh giữa `cover_used_rgb` và `stego_rgb` (cùng kích thước `(H, W, 3)`):
- **`mse(img_a: np.ndarray, img_b: np.ndarray) -> float` (`BM-09`):**
  $$\text{MSE} = \frac{1}{H \cdot W \cdot C} \sum \left(\text{float64}(I_a) - \text{float64}(I_b)\right)^2$$
  *(Chia cho tổng phần tử $H \times W \times 3$ trên ảnh RGB, tương đương chính xác `immse` của MATLAB.)*
- **`psnr(img_a: np.ndarray, img_b: np.ndarray) -> float`:** $10 \log_{10}(255^2 / \text{MSE})$ (trả về `float("inf")` khi $\text{MSE} == 0$).
- **`ssim(img_a: np.ndarray, img_b: np.ndarray) -> float` (`BM-09`):** Dùng cửa sổ Gaussian `11×11` chuẩn Wang et al. (2004) / MATLAB `ssim` (`structural_similarity(..., data_range=255, channel_axis=-1, gaussian_weights=True, sigma=1.5, use_sample_covariance=False)`) cho ảnh có kích thước `>= 11×11` (fallback sang cửa sổ đều lẻ nếu `3 <= min(H, W) < 11`).

#### 3.3.2 `src/metrics/security.py` (Quyết định `BM-08`, `BM-09`, `BM-10`)
- **`measure_enc_time(cipher: BaseCipher, plaintext: bytes, *, warmup: bool = True) -> tuple[bytes, float]`:**
  - Nếu `warmup=True`: gọi `cipher.warmup()` trước khi đo.
  - Bấm giờ `time.perf_counter()` bao quanh duy nhất lệnh `cipher.encrypt(plaintext)`.
- **`npcr(img_a: np.ndarray, img_b: np.ndarray) -> float`:** Tỷ lệ phần trăm phần tử khác nhau (`!=`).
- **`uaci(img_a: np.ndarray, img_b: np.ndarray) -> float`:** Trung bình `|float64(img_a) - float64(img_b)| / 255.0 * 100.0`.
- **`shannon_entropy(img: np.ndarray) -> float`:** $-\sum_{v=0}^{255} p_v \log_2(p_v)$ với `np.bincount(img.ravel(), minlength=256)`.
- **`cross_correlation(img_a: np.ndarray, img_b: np.ndarray) -> float` (`BM-09`):**
  - Nếu ảnh 2D: tương quan Pearson giữa `img_a.ravel()` và `img_b.ravel()`.
  - Nếu ảnh 3D `(H, W, 3)`: trung bình cộng tương quan Pearson trên 3 kênh R, G, B (*"mean RGB channel correlation"*).
  - Trả về `0.0` nếu độ lệch chuẩn của một kênh bằng `0`.
- **`adjacent_pixel_correlation(img: np.ndarray, direction: str = "horizontal") -> float`:** Tương quan cặp pixel kề nhau theo chiều ngang / dọc / chéo phục vụ phân tích chuyên sâu.
- **`compute_dual_security_metrics(secret_gray, encrypted_view_gray, cover_used_rgb, stego_rgb) -> dict[str, float]` (`BM-08`):**
  Trả về đầy đủ cả 2 bộ chỉ số:
  - Nhóm mã hóa (`Secret vs. Encrypted View`): `npcr_enc`, `uaci_enc`, `corr_enc`, `entropy_enc`.
  - Nhóm ảnh giấu tin (`Cover vs. Stego & Stego`): `npcr_stego`, `uaci_stego`, `corr_stego`, `entropy_stego`.

#### 3.3.3 `scripts/run_single.py` & `scripts/run_benchmark.py` (Quyết định `BM-01`, `BM-08`, `BM-10`)
- **`scripts/run_single.py`:**
  - Hỗ trợ CLI: `--config`, `--cover`, `--secret`, `--secret-size H W`, `--cache-chaotic-mask`.
  - Nếu `data/sample/secret.png` chưa tồn tại, tự động khởi tạo từ `skimage.data.coins()` resize `cv2.INTER_AREA` về `(246, 300)` chuẩn MATLAB (`BM-01`).
  - **Quy chuẩn vẽ Histogram (`BM-10`):**
    - Với ảnh xám (`Secret`, `Encrypted Secret`): `img.ravel()` trên 256 bins `[0, 256)`.
    - Với ảnh màu RGB (`Cover`, `Stego`): **trải phẳng gộp cả 3 kênh `img_rgb.ravel()`** trên 256 bins `[0, 256)` với 1 màu cột thống nhất — tái hiện chính xác hình dạng và thang trục tung (`0..8000+`) của Hình 4c & Hình 5 trong bài báo gốc.
  - Xuất ảnh rời + `fig4_cover_secret_histograms.png` + `fig5_comparison_grid.png` vào `results/single/`.
- **`scripts/run_benchmark.py`:**
  - Hỗ trợ CLI: `--config`, `--limit N`, `--secret-size H W`, `--vary-key-per-image`, `--cache-chaotic-mask`.
  - Warm-up tất cả cipher 1 lần trước vòng lặp `tqdm` trên 8,000 ảnh Linnaeus 5.
  - Xuất 2 file CSV vào `paths.results_dir`:
    1. `benchmark_results.csv`: toàn bộ dòng chi tiết từng `(image, split, class, cipher)` với đầy đủ `mse`, `psnr`, `ssim`, `enc_time_s`, `num_lsb`, `was_scaled_up`, nhóm `*_enc` và nhóm `*_stego`.
    2. `benchmark_summary_table2.csv`: bảng trung bình theo từng thuật toán gồm cả **chế độ chuẩn lý thuyết** lẫn **cột đối chiếu khớp Bảng 2 bài báo** (`mse`, `psnr`, `ssim`, `enc_time_s`, `npcr_enc`, `uaci_enc`, `corr_enc`, `entropy_stego`, `entropy_enc`).
````

### Plans/02_EXECUTION_PLAN_AND_ROLES.md

- **Vị trí:** `Plans/02_EXECUTION_PLAN_AND_ROLES.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 153  |  **File 6/88**

```markdown
# Kế hoạch Thực hiện Chi tiết & Phân công Vai trò (Project Execution Plan)

Tài liệu này là **bảng điều khiển trung tâm (Master Tracker)** dành cho bạn (người chủ trì đồ án môn CT204) để nắm rõ:
1. Dự án hiện đang ở đâu, cái gì đã xong, cái gì chưa làm.
2. Phân chia công việc tối ưu giữa **Bạn**, **Claude Code (Opus)** và **Antigravity (Gemini 4 Neon / Carbon)** dựa trên bộ đặc tả đã khóa chặt mọi điểm mù tại [01_TECHNICAL_SPEC.md](./01_TECHNICAL_SPEC.md) và [03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md](./03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md).
3. Từng bước thực hiện, lệnh chạy kiểm tra và điểm chốt Git commit từ nay đến khi hoàn tất báo cáo.

---

## 1. Bảng Theo dõi Trạng thái Dự án Hiện tại (Project Dashboard)

*Cập nhật: 27/11/2026 — Đã hoàn thành và chốt Git toàn bộ GĐ1 → GĐ5 (`f03d754`: 275/275 tests, thực nghiệm 8,000 ảnh Linnaeus 5 khôi phục 100%, và Notebook 11 biểu đồ). Đang chuyển sang **Giai đoạn 6: Xây dựng Ứng dụng Desktop Tkinter Offline & Đóng gói `.exe`** theo đặc tả [04_TKINTER_UI_SPEC_AND_PLAN.md](./04_TKINTER_UI_SPEC_AND_PLAN.md).*

| Giai đoạn | Hạng mục chính | Trạng thái | Người thực hiện chính | Người Review / Nghiệm thu | Git Commit |
|---|---|---|---|---|---|
| **Khởi tạo & Thiết kế** | Quét bài báo `Docs/145987.pdf`, tạo `.venv` Python 3.12.8, `CLAUDE.md`, `.antigravity/rules.md`, bộ `Plans/` (Spec + Execution Plan + 10 Điểm mù ADR) | ✅ **Hoàn thành** | Bạn + Claude + Gemini | Bạn | `5d04422` |
| **Giai đoạn 1** | Khung cấu hình & môi trường: `SOURCES/.gitignore`, `pytest.ini`, `configs/default.yaml`, `src/config.py`, `scripts/__init__.py`, `.gitkeep` | ✅ **Hoàn thành** | **Claude Code (Opus)** | **Gemini** (pass) + **Bạn** | `5d04422` |
| **Chuẩn bị Data** | Tải đủ Linnaeus 5 (`train=6000`, `test=2000` = **8,000 ảnh**), tạo `secret.png` (`246×300` uint8) & `cover.jpg` (`256×256×3`) | ✅ **Hoàn thành** | **Bạn** | **Gemini** (đã kiểm chứng đủ 8,000 ảnh & kích thước) | `bc009e1` |
| **Giai đoạn 2** | Tầng Mã hóa (`src/crypto/base.py`, `des3_cipher.py`, `aes_cipher.py`, `chaotic_cipher.py`, `__init__.py`) + `tests/test_crypto.py` theo `BM-03, BM-04, BM-05, BM-10` | ✅ **Hoàn thành & Đã Audit** *(`126/126 PASSED`)* | **Claude Code (Opus)** | **Gemini** (pass) + **Bạn** | `08c2b15` |
| **Giai đoạn 3** | Tầng Giấu tin LSB vector hóa (`src/stego/lsb.py` với Header 16B & auto scale-up) + `src/pipeline.py` + `tests/test_lsb.py` & `tests/test_pipeline.py` theo `BM-02, BM-06, BM-07` | ✅ **Hoàn thành & Đã Audit** *(`236/236 PASSED`)* | **Claude Code (Opus)** | **Gemini** (pass) + **Bạn** | `30ce5ac` |
| **Giai đoạn 4** | Tầng Metrics kép (`src/metrics/visual.py`, `security.py`, `__init__.py`) + tích hợp `pipeline.py` + Scripts (`run_single.py`, `run_benchmark.py`) + `tests/test_metrics.py` theo `BM-01, BM-08, BM-09, BM-10` | ✅ **Hoàn thành & Đã Audit** *(`275/275 PASSED`)* | **Gemini (Carbon)** | **Claude Code (Opus)** (audit pass) + **Gemini** (SSIM Gaussian `σ=1.5`) | `93c72e1` |
| **Giai đoạn 5A (Thực nghiệm)** | Chạy `run_single` (Hình 4–5) & `run_benchmark` trên **8,000 ảnh Linnaeus 5** (`24,000` lượt chạy, khôi phục `100%`) | ✅ **Hoàn thành** | **Bạn** | **Gemini** (đã kiểm chứng & đối chiếu Bảng 2) | `f03d754` |
| **Giai đoạn 5B (Notebook)** | Viết & thực thi `SOURCES/notebooks/visualize_results.ipynb` (nạp dữ liệu từ GitHub clone, 11 biểu đồ đa chiều & bảng tổng hợp) | ✅ **Hoàn thành** | **Gemini (Carbon)** | **Bạn** | `f03d754` |
| **Giai đoạn 6A (Desktop UI)** | Thiết kế đặc tả [04_TKINTER_UI_SPEC_AND_PLAN.md](./04_TKINTER_UI_SPEC_AND_PLAN.md) & Cài đặt ứng dụng Tkinter Offline (`SOURCES/app.py`, `SOURCES/src/ui/*`, `tests/test_ui_controller.py`) | ✅ **Hoàn thành & Đã Audit** *(`347/347 PASSED`)* | **Gemini** (Spec) + **Claude Code (Opus)** (Code) | **Gemini** (Audit pass + sửa 3 điểm biên) + **Bạn** | ⏳ Sẵn sàng `git commit` |
| **Giai đoạn 6B (Đóng gói `.exe`)** | Cấu hình `PyInstaller` (`ct204_app.spec` + `build_exe.ps1`), nhúng `configs/`, `sample/`, `results/*.csv` và xuất file `.exe` chạy độc lập | ⏳ **Kế hoạch tiếp theo** | **Claude / Gemini** + **Bạn** | **Bạn** chạy kiểm thử `.exe` ngoài `.venv` | ⏳ Chưa thực hiện |

---

## 2. Chiến lược Phân công Vai trò (Ai làm gì tốt nhất?)

Áp dụng mô hình **"1 bên Code chính — 1 bên Audit/Test chéo — Bạn giữ quyền Chốt Git & Dữ liệu"**:

### 👤 Vai trò 1: BẠN (Project Owner / System Integrator)
- **Quyền hạn duy nhất:** Quyết định chuyển giai đoạn, thực hiện `git add` / `git commit` / `git push` sau mỗi giai đoạn pass test.
- **Công việc trực tiếp:**
  1. Tải bộ dataset **Linnaeus 5 (`256×256`, 8,000 ảnh)** đặt vào `SOURCES/data/linnaeus5/{train,test}/{berry,bird,dog,flower,other}/` và tạo ảnh `secret.png` chuẩn `246×300`.
  2. Chạy nghiệm thu thực nghiệm 8,000 ảnh trên máy cá nhân với các kịch bản cấu hình đã định.
  3. Viết báo cáo môn học CT204 (tận dụng trực tiếp các phân tích trong [03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md](./03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md) cho chương Phương pháp & Thảo luận kết quả!).

### 🤖 Vai trò 2: CLAUDE CODE — OPUS (Core Algorithm Builder)
- **Thế mạnh:** Viết code thuật toán lõi gọn gàng, chặt chẽ ở mức thao tác bit/byte, tuân thủ đúng chữ ký hàm.
- **Nhiệm vụ phù hợp nhất:**
  - **Đã xong:** Giai đoạn 1 (`default.yaml`, `src/config.py`, `pytest.ini`, `SOURCES/.gitignore`).
  - **Tiếp theo:**
    - **Giai đoạn 2 (Core Crypto):** Cài đặt `src/crypto/*` và `tests/test_crypto.py` theo Mục 3.1 của `01_TECHNICAL_SPEC.md`.
    - **Giai đoạn 3 (Core LSB & Pipeline):** Cài đặt `src/stego/lsb.py` (Header 16-byte + NumPy bitwise vector hóa + auto scale-up trả về `cover_used_rgb`) và `src/pipeline.py` + `tests/test_lsb.py`, `tests/test_pipeline.py` theo Mục 3.2 của `01_TECHNICAL_SPEC.md`.

### 🚀 Vai trò 3: ANTIGRAVITY — GEMINI 4 NEON / CARBON (Architect, Auditor, Metrics & Analytics)
- **Thế mạnh:** Quét ngữ cảnh rộng, đối chiếu bài báo gốc, audit bắt lỗi biên (cross-agent review), chuẩn hóa công thức thống kê, trực quan hóa `matplotlib` chuẩn bài báo và xây dựng Notebook phân tích.
- **Nhiệm vụ phù hợp nhất:**
  - **Đã xong:** Thiết kế toàn bộ `Plans/` (`01_TECHNICAL_SPEC.md`, `02_EXECUTION_PLAN_AND_ROLES.md`, `03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md`) và `.antigravity/rules.md`.
  - **Tiếp theo:**
    - **Audit sau GĐ2 & GĐ3:** Kiểm tra chéo code của Claude (tách miền khóa SHA-256, không rò rỉ CBC state, không vòng lặp pixel, bảo toàn Header khi `num_lsb=3`, khôi phục `MSE == 0`).
    - **Giai đoạn 4 (Metrics, Visualization & CLI Scripts):** Cài đặt `src/metrics/visual.py` (`MSE` chia $3HW$), `src/metrics/security.py` (đo kép `*_enc` & `*_stego`), `scripts/run_single.py` (vẽ Histogram gộp phẳng 3 kênh khớp Hình 4c & 5), `scripts/run_benchmark.py` + `tests/test_metrics.py`.
    - **Giai đoạn 5 (Notebook & Tổng hợp Học thuật):** Viết `SOURCES/notebooks/visualize_results.ipynb` và xuất bảng biểu đối chiếu MATLAB vs Python cho báo cáo.

---

## 3. Lộ trình Thực thi Từng Bước Chi tiết (Step-by-Step Playbook)

### Bước 0: Chốt Git cho Giai đoạn 1 & Bộ Hồ sơ `Plans/` — ✅ ĐÃ HOÀN THÀNH (`5d04422`)

---

### Bước 1: Triển khai Giai đoạn 2 — Tầng Mã hóa `src/crypto/` — ✅ ĐÃ HOÀN THÀNH & AUDIT PASS

- **Người thực hiện chính:** **Claude Code (Opus)** — đã hoàn thành 6 file trong `SOURCES/src/crypto/*` và `SOURCES/tests/test_crypto.py`.
- **Kết quả Audit độc lập bởi Gemini (27/11/2026):**
  - Chạy lại `.\.venv\Scripts\pytest.exe tests/test_crypto.py -v`: **126/126 PASSED (2.84s)**.
  - Kiểm chứng thực tế trên `SOURCES/data/sample/secret.png` (`246×300`) & biên `NaN`: khôi phục chính xác 100%, chặn được `NaN` và khóa 3DES suy biến kể cả sau bước chỉnh bit parity.
  - Đo thử tốc độ median (100 lần chạy sau `warmup()` trên ảnh `246×300`): `3DES ≈ 3.84 ms` (sát `3.55 ms` bài báo), `AES ≈ 0.15 ms` (nhờ AES-NI), `Chaotic (cache=False) ≈ 0.43 ms`, `Chaotic (cache=True) ≈ 0.048 ms` (sát `0.036 ms` bài báo!).
  - **Phê duyệt 3 chi tiết cài đặt bổ sung của Claude:** (1) `seed_offset` trên Chaotic chỉ cộng vào `ecc_seed`, giữ nguyên `x0, r` chuẩn bài báo; (2) Kiểm tra chặt `key_bytes/iv_bytes` trong YAML (`24/8`, `16/16`); (3) Thuộc tính chỉ đọc `.key`, `.iv` (kiểu `bytes` bất biến) và `combined_mask(n)` (không sửa in-place mảng trả về).
- **Tiêu chí Nghiệm thu GĐ2 (Definition of Done):**
  - [x] Tách miền khóa bằng SHA-256 từ `crypto.key_seed: 2025` (16 byte đầu của khóa 3DES khác hoàn toàn khóa AES); hỗ trợ `seed_offset`.
  - [x] Gọi `encrypt()` nhiều lần trên cùng instance trả kết quả y hệt nhau; `ciphertext_to_image_view` cắt đúng `H_s * W_s` byte đầu không đệm `255` và trả về bản sao ghi được.
  - [x] `DES3Cipher` từ chối khóa suy biến (`K1 == K2` hoặc `K2 == K3`, kể cả sau `adjust_key_parity`).
  - [x] `ChaoticCipher` chạy đúng cả `cache_mask=False` (mặc định) và `cache_mask=True`, có `warmup()`, xử lý tốt `b""` và ảnh `246×300` / `303×384`.
  - [x] `.\.venv\Scripts\pytest.exe tests/test_crypto.py -v` đạt **100% PASSED** (`126/126`).
- **Chốt mốc:** ✅ Đã commit tại `08c2b15`.

---

### Bước 2: Triển khai Giai đoạn 3 — Tầng Giấu tin LSB & Pipeline khép kín — ✅ ĐÃ HOÀN THÀNH & AUDIT PASS

- **Người thực hiện chính:** **Claude Code (Opus)** — đã hoàn thành `src/stego/lsb.py`, `src/stego/__init__.py`, `src/pipeline.py`, `tests/test_lsb.py`, `tests/test_pipeline.py`.
- **Kết quả Audit độc lập bởi Gemini (27/11/2026):**
  - Chạy lại toàn bộ `.\.venv\Scripts\pytest.exe -v`: **236/236 PASSED (4.40s)** (126 test GĐ2 + 110 test GĐ3).
  - Kiểm tra AST xác nhận 0 vòng lặp Python (`for`/`while`/comprehension) trong `lsb.py`, không tràn số `uint8` kể cả ở `k = 8`.
  - Dùng `np.fromfile` + `cv2.imdecode` / `cv2.imencode` + `buf.tofile` giúp an toàn 100% với đường dẫn tiếng Việt và dấu cách trên Windows.
  - Kiểm chứng thực tế trên cặp ảnh mẫu thật (`cover.jpg` + `secret.png`):
    - Cỡ gốc `246×300`: tự động chọn `num_lsb = 3`, scale-up từ `256×256` lên đúng `(257, 257, 3)`, `MSE ≈ 10.45, PSNR ≈ 37.94 dB`, khôi phục `MSE == 0`.
    - Cỡ Bảng 2 `156×156`: tự động chọn `num_lsb = 1`, giữ nguyên `(256, 256, 3)`, đạt **`MSE ≈ 0.495, PSNR ≈ 51.18 dB`** (khớp lý thuyết và sát sạt Bảng 2!), khôi phục `MSE == 0`.
  - **Phê duyệt 2 quyết định bổ sung của Claude:** (1) `run_from_config` chuẩn hóa ảnh cover đầu vào khác cỡ về `stego.cover_size` (`256×256`) bằng `INTER_AREA` (ảnh Linnaeus 5 giữ nguyên không chạm); (2) Định dạng Header hỗ trợ `num_lsb ∈ 1..8`, còn chính sách nhúng giới hạn bởi `stego.max_lsb = 3`.
- **Tiêu chí Nghiệm thu GĐ3 (Definition of Done):**
  - [x] Không có vòng lặp Python duyệt pixel/bit trong `lsb.py` (đã có test AST tự động bảo vệ).
  - [x] Tách tin độc lập 100% chỉ từ `stego_rgb`; phát hiện và ném `ValueError` khi đưa ảnh không giấu tin, nén JPEG hoặc hỏng CRC16.
  - [x] Trả về đúng `cover_used_rgb` cùng kích thước với `stego_rgb` kể cả khi ảnh cover được phóng đại (`256×256` → `257×257`).
  - [x] Lưu `.png` trên đĩa rồi đọc lại giải mã đạt **`MSE == 0`** (`np.array_equal(secret, recovered)`) với cả 3 thuật toán; cố tình lưu `.jpg` bị chặn bằng `ValueError`.
- **Chốt mốc:** ✅ Đã commit tại `30ce5ac`.

---

### Bước 3: Chuẩn bị Ảnh Mẫu `246×300` & Dataset Linnaeus 5 — ✅ ĐÃ HOÀN THÀNH (`bc009e1`)

- [x] `SOURCES/data/sample/secret.png`: đã xác nhận `(246, 300), uint8`.
- [x] `SOURCES/data/sample/cover.jpg`: đã có sẵn (`256×256×3`).
- [x] `SOURCES/data/linnaeus5/`: đã xác nhận đủ `train = 6,000`, `test = 2,000`, tổng **8,000 ảnh `.jpg`** và được `.gitignore` chặn an toàn.

---

### Bước 4: Triển khai Giai đoạn 4 — Tầng Metrics Kép, Hình vẽ Figures 4–5 & Benchmark Scripts — ✅ ĐÃ HOÀN THÀNH & AUDIT PASS (`93c72e1`)

- **Người thực hiện chính:** **Antigravity (Gemini 4 Carbon)** — cài đặt `src/metrics/{visual.py,security.py,__init__.py}`, tích hợp `src/pipeline.py`, `scripts/{run_single.py,run_benchmark.py}`, và `tests/test_metrics.py`.
- **Kết quả Audit chéo bởi Claude Code (Opus) & Hoàn thiện cuối:**
  - Claude xác nhận toàn bộ công thức toán học (Eq. 3–8) và hai nhóm chỉ số kép `*_enc` / `*_stego` chính xác; bổ sung tính sẵn mặt nạ trong `measure_enc_time(..., warmup=True)` khi `cache_mask=True`, chuẩn hóa tên file `benchmark_summary_table2.csv` + `fig5_comparison_grid.png` + `xlim(-0.5, 255.5)`, và thêm 15 test biên.
  - Gemini cập nhật `ssim()` sang cửa sổ Gaussian `11×11, σ = 1.5` (`gaussian_weights=True, sigma=1.5, use_sample_covariance=False`) khớp chuẩn Wang et al. (2004) / MATLAB `ssim` (`0.99855` vs `0.998494` của Bảng 2) và thêm unit test kiểm chứng $\rightarrow$ tổng **275/275 tests PASSED**.
- **Tiêu chí Nghiệm thu GĐ4 (Definition of Done):**
  - [x] `MSE` chia cho $H \times W \times 3$ và `SSIM` dùng cửa sổ Gaussian `σ = 1.5` chuẩn MATLAB (`BM-09`).
  - [x] `security.py` xuất đầy đủ cả 2 nhóm `*_enc` và `*_stego` (`BM-08`), bấm giờ `EncTime` sau `cipher.warmup()` và precompute khi `cache_mask=True` (`BM-10`).
  - [x] `run_single.py` xuất đủ ảnh rời + `fig4_cover_secret_histograms.png` + `fig5_comparison_grid.png` (gộp phẳng `img_rgb.ravel()` 256 bins khớp Hình 4c & Hình 5).
  - [x] `run_benchmark.py` tách rời hoàn toàn khỏi `matplotlib`, xuất `benchmark_results.csv` và `benchmark_summary_table2.csv`.
- **Chốt mốc:** ✅ Đã commit tại `93c72e1`.

---

### Bước 5: Chạy Thực nghiệm Đầy đủ & Viết Báo cáo CT204 (Giai đoạn 5)

- [x] **Kịch bản A — Đã chạy `scripts.run_single` (`coins` `246×300` chuẩn MATLAB):** Xuất đủ 11 ảnh `.png`, `fig4_cover_secret_histograms.png`, `fig5_comparison_grid.png`, và `single_metrics.csv` tại `SOURCES/results/single/`.
- [x] **Kịch bản B — Đã chạy `scripts.run_benchmark` trên toàn bộ 8,000 ảnh Linnaeus 5 (`156×156`, 1-LSB, `--cache-chaotic-mask`):**
  - Tổng cộng **24,000 / 24,000 lượt chạy khôi phục nguyên bản 100% (`MSE == 0`)**.
  - Kết quả trung bình ghi tại `SOURCES/results/benchmark_summary_table2.csv`:
    - `Avg. MSE`: `0.49560` (3DES) / `0.49577` (AES) / `0.49544` (Chaotic) — khớp bài báo (`~0.4998`).
    - `Avg. PSNR`: `51.179 dB` (3DES) / `51.178 dB` (AES) / `51.181 dB` (Chaotic) — lệch bài báo chỉ `+0.025 dB`.
    - `Avg. SSIM`: `0.99686` ở cả 3 thuật toán — sát `0.9981–0.9985` của bài báo.
    - `Avg. EncTime`: `1.30e-3 s` (3DES) > `1.11e-4 s` (AES) > `3.13e-5 s` (Chaotic, khớp `3.62e-5 s` bài báo!).
    - `NPCR_enc`: `99.65% / 99.58% / 99.56%` (khớp `99.59%–99.64%` bài báo).
    - `UACI_enc`: `30.33% / 30.35% / 30.51%` (khớp `30.81%–30.96%` bài báo và giữ đúng thứ tự `3DES < AES < Chaotic`).
    - `Corr_enc`: `+0.0062 / -0.0014 / -0.0134` (khớp đúng dấu và độ lớn `+0.0003 / -0.0041 / -0.0098` của bài báo!).
    - `Entropy`: `7.992–7.993` trên bản mã (`entropy_enc`) và `7.466` trên ảnh giấu tin (`entropy_stego`).
- [x] **Bước hoàn thiện cuối (Giai đoạn 5B):** Đã viết và chạy sẵn toàn bộ 11 biểu đồ chuyên sâu + bảng đối chiếu trong `SOURCES/notebooks/visualize_results.ipynb` (tự động `git clone https://github.com/NguyenMinhTri24072005/CT204-hybrid-crypto-stego.git` để nạp dữ liệu), đồng thời cập nhật `SOURCES/.gitignore` cho phép đẩy `benchmark_results.csv`, `benchmark_summary_table2.csv` và `results/single/*` lên GitHub (`f03d754`).

---

### Bước 6: Xây dựng Ứng dụng Desktop Tkinter Offline & Đóng gói `.exe` (Giai đoạn 6)

- **Đặc tả kỹ thuật chuẩn:** [04_TKINTER_UI_SPEC_AND_PLAN.md](./04_TKINTER_UI_SPEC_AND_PLAN.md)
- **Giai đoạn 6A — Cài đặt Giao diện Desktop Tkinter (`SOURCES/app.py`, `SOURCES/src/ui/*`, `SOURCES/tests/test_ui_controller.py`):**
  - [ ] **Claude Code (Opus)** cài đặt đầy đủ 4 Tab (Mã hóa & Giấu tin, Giải mã & Tamper Lab, So sánh trực tiếp 3 thuật toán, Dashboard 8,000 ảnh) + `resources.py` sẵn sàng cho `PyInstaller`, không chạm vào code lõi GĐ1–GĐ4.
  - [ ] **Antigravity (Gemini)** audit code, kiểm tra `git diff` tầng lõi = 0, chạy `pytest` toàn hệ thống và kiểm thử khởi chạy ứng dụng.
  - [ ] **Bạn** trải nghiệm trực tiếp giao diện `.\.venv\Scripts\python.exe app.py` và chốt Git commit GĐ6A.
- **Giai đoạn 6B — Đóng gói thành file `.exe` độc lập bằng `PyInstaller`:**
  - [ ] Tạo cấu hình `SOURCES/packaging/ct204_app.spec` + `build_exe.ps1` (hỗ trợ `NUMBA_CACHE_DIR` và nhúng `configs/`, `data/sample/`, `results/*.csv`).
  - [ ] Xuất bản `.exe` và kiểm thử chạy độc lập hoàn toàn ngoài môi trường Python `.venv`.
```

### Plans/03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md

- **Vị trí:** `Plans/03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 161  |  **File 7/88**

```markdown
# Hồ sơ Điểm mù Kỹ thuật của Bài báo Gốc & Quyết định Thiết kế (ADR)

**Dự án:** Tái hiện bài báo *"A Hybrid Crypto-Steganography Framework for Secure Image Transfer"* (ICITSC 2025, trang 175–182) từ MATLAB R2024a sang Python 3.12.  
**Mục đích tài liệu:** Ghi nhận đầy đủ **10 điểm mù kỹ thuật (Technical Blind Spots)** mà bài báo gốc bỏ ngỏ hoặc mâu thuẫn nội tại, phân tích các phương án giải quyết, **chốt 1 phương án tối ưu nhất cho mỗi điểm mù** kèm lý do khoa học/kỹ thuật, làm căn cứ thiết kế chính thức cho [01_TECHNICAL_SPEC.md](./01_TECHNICAL_SPEC.md) và [02_EXECUTION_PLAN_AND_ROLES.md](./02_EXECUTION_PLAN_AND_ROLES.md).

---

## Bảng Tóm tắt Nhanh 10 Quyết định Thiết kế Đã Chốt

| Mã | Điểm mù kỹ thuật trong bài báo | Phương án được chọn (Best Proposal) | Tác động tới Giai đoạn |
|---|---|---|---|
| **BM-01** | Kích thước ảnh `coins` không công bố; mâu thuẫn giữa Hình 5 và `MSE ≈ 0.50` ở Bảng 2 | Chuẩn hóa `data/sample/secret.png` về `246×300` (chuẩn `coins.png` MATLAB) + hỗ trợ `secret.resize: [156, 156]` (khớp 1-LSB Bảng 2) | GĐ3, GĐ4, GĐ5 |
| **BM-02** | Thứ tự trải phẳng byte ảnh (`Column-major` Planar MATLAB vs `Row-major` NumPy) | Chuẩn hóa `Row-major` (C-contiguous) & Pixel-interleaved RGB `(H, W, 3)` xuyên suốt | GĐ2, GĐ3 |
| **BM-03** | Không công bố giá trị Key/IV/Seed và quy ước khóa qua 8,000 ảnh | Sinh khóa tất định tách miền `SHA-256(f"{seed}:{cipher}:{role}")`; mặc định khóa cố định + thêm cờ `--vary-key-per-image` cho benchmark | GĐ2, GĐ4 |
| **BM-04** | Không nêu công thức ép $x_n \in (0,1)$ sang `uint8`; "ECC Mask" không có đường cong Elliptic | Dùng `clip(int(floor(x * 256.0)), 0, 255)` trên `float64` từ $x_1 \dots x_N$ + `default_rng(ecc_seed).integers(0, 256, dtype=uint8)` | GĐ2 |
| **BM-05** | Không nêu chuẩn Padding cụ thể; bản mã sau pad dài hơn $H_s \times W_s$ không reshape được | Dùng **PKCS#7** đầy đủ khi nhúng/giải mã; cắt `ciphertext[:H_s*W_s]` **chỉ** khi dựng ảnh minh họa & tính NPCR/UACI | GĐ2, GĐ3, GĐ4 |
| **BM-06** | Không có cơ chế truyền Metadata (`num_lsb`, kích thước ảnh, độ dài mã) sang phía nhận | Thiết kế **Header nhị phân cố định 16-byte (128 bit)** có `magic="HCST"` + `CRC16` ở `1-LSB` tại `flat[0:128]`; Payload từ `flat[128:]` | GĐ3 |
| **BM-07** | Không nêu công thức phóng đại Cover khi tràn 3-LSB và ảnh gốc đối chiếu tính MSE | Tăng `num_lsb` `1 → 2 → 3` trước; nếu tràn 3-LSB thì giữ `num_lsb=3`, phóng đại đẳng hướng bằng `cv2.INTER_CUBIC`; tính MSE giữa `cover_used` và `stego` | GĐ3, GĐ4 |
| **BM-08** | Mâu thuẫn đối tượng đo `Entropy`, `NPCR`, `UACI`, `Correlation` (Encrypted vs Stego) ở Bảng 2 | Tính và xuất **song song cả 2 nhóm độ đo** (`*_enc` và `*_stego`) kèm bảng ghép "Table 2 Aligned View" | GĐ4, GĐ5 |
| **BM-09** | Mẫu số `MSE` ghi $M \times N$ cho ảnh màu; cửa sổ `SSIM`; `Correlation` mô tả 2 kiểu | `MSE` chia $H \times W \times 3$; `SSIM` dùng cửa sổ Gaussian `σ=1.5` chuẩn MATLAB/Wang2004; cài cả `cross_correlation` lẫn `adjacent_pixel_correlation` | GĐ4 |
| **BM-10** | Cách vẽ Histogram ảnh màu RGB (Hình 4c & 5) và phạm vi đo `EncTime` của Chaotic | Vẽ Histogram RGB gộp phẳng `img_rgb.ravel()` (256 bins); `ChaoticCipher` mặc định `cache_mask=False` (sau `warmup()`) nhưng hỗ trợ tùy chọn `cache_mask=True` | GĐ2, GĐ4 |

---

## Chi tiết Phân tích Từng Điểm mù, Đề xuất & Lý do Lựa chọn

### BM-01: Kích thước thực của ảnh bí mật (`coins`) và nghịch lý sức chứa 1-LSB vs 3-LSB

- **Điểm mù & Bằng chứng từ bài báo:**
  - Mục 5 (trang 180) chỉ ghi *"Secret Image, a grayscale picture of coins"*, không công bố kích thước `(H, W)`. Trong Python `skimage.data.coins()` có kích thước `303 × 384 = 116,352 B`, còn `coins.png` có sẵn của MATLAB có kích thước `246 × 300 = 73,800 B`.
  - **Bằng chứng từ Hình 5:** Trục tung của `Histogram of Encrypted Secret` cao đồng đều `~288` pixel/mức xám $\Rightarrow 288.28 \times 256 = \mathbf{73,800\text{ B}}$ (chứng minh tác giả dùng `coins.png` `246×300` của MATLAB). Do `73,808 B` (sau PKCS7) vượt nhẹ trần 3-LSB của ảnh `256×256×3` (`73,728 B`), ảnh cover ở Hình 5 đã bị phóng đại nhẹ (trục tung `Stego Histogram` tăng từ `~6,300` lên `~8,200`).
  - **Nghịch lý với Bảng 2:** Nếu nhúng ở 3-LSB thì sai số kỳ vọng phải là $\text{MSE} \approx 10.5$ ($\text{PSNR} \approx 37.9\text{ dB}$). Ngược lại, Bảng 2 ghi nhận `Avg. MSE ≈ 0.5000`, `Avg. PSNR ≈ 51.15 dB` — đây chính xác là hằng số toán học của phép nhúng **1-LSB lấp đầy gần 100% kênh màu** ($\mathbb{E}[\Delta^2] = 0.5 \times 1^2 = 0.50 \Rightarrow 10\log_{10}(255^2/0.5) = 51.141\text{ dB}$, tương đương payload `~24,560 B` hay ảnh cỡ `156 × 156`).
- **Các phương án đề xuất:**
  1. *Phương án A:* Cố định cứng ảnh `skimage.data.coins()` gốc (`303×384`) cho mọi tác vụ $\rightarrow$ luôn tràn 3-LSB, ra `MSE ≈ 10.5`, không thể tái hiện được `MSE ≈ 0.50` của Bảng 2.
  2. *Phương án B:* Cố định cứng ảnh resize `156×156` cho mọi tác vụ $\rightarrow$ khớp Bảng 2 nhưng mất khả năng tái hiện đúng Hình 4–5 và không kiểm chứng được nhánh 2–3 LSB / scale-up trên dữ liệu thật.
  3. *Phương án C (Tối ưu):* Tạo file mẫu `SOURCES/data/sample/secret.png` ở kích thước **`246 × 300`** (resize từ `skimage.data.coins()` bằng `cv2.INTER_AREA` để khớp đúng `coins.png` của MATLAB), đồng thời hỗ trợ tham số `secret.resize` trong `default.yaml` và cờ CLI `--secret-size H W` ở `run_single.py` / `run_benchmark.py`.
- **Quyết định chọn:** **Phương án C.**
- **Tại sao chọn:** Cho phép tái hiện chính xác **cả hai phần thực nghiệm của bài báo**: dùng `246×300` (`resize: null`) khi chạy `run_single.py` để khớp trực quan Hình 4–5, và dùng `resize: [156, 156]` (`24,336 B`, chiếm `99.1%` sức chứa 1-LSB của `256×256×3`) khi chạy `run_benchmark.py` để tái hiện sát sạt `MSE ≈ 0.50, PSNR ≈ 51.15 dB` của Bảng 2.

---

### BM-02: Thứ tự trải phẳng byte ảnh (`Column-major` của MATLAB vs `Row-major` của Python/NumPy)

- **Điểm mù & Bằng chứng từ bài báo:**
  - Bài báo chỉ viết *"Convert secret image to bytes"* và *"Embed across R, G, B channels"*. MATLAB trải phẳng mảng `H × W × 3` theo cột (`Fortran order`) và đi hết toàn bộ kênh `R` rồi mới sang kênh `G`, kênh `B`; trong khi NumPy mặc định trải theo hàng (`C order`) và xen kẽ `[R, G, B]` tại từng pixel.
- **Các phương án đề xuất:**
  1. *Phương án A:* Ép `order="F"` và `.transpose(2, 0, 1)` ở mọi bước để mô phỏng bộ nhớ MATLAB $\rightarrow$ phát sinh nhiều bản sao mảng không liên tục (`non-contiguous copies`), giảm tốc độ khi chạy 24,000 lượt và dễ gây lỗi lệch trục.
  2. *Phương án B (Tối ưu):* Chuẩn hóa đồng nhất theo **`Row-major` (C-contiguous) & Pixel-interleaved RGB `(H, W, 3)`** chuẩn của NumPy ở cả chiều mã hóa/nhúng lẫn chiều tách/giải mã.
- **Quyết định chọn:** **Phương án B.**
- **Tại sao chọn:** Mọi độ đo đánh giá (MSE, PSNR, Entropy, NPCR, UACI) đều bất biến 100% đối với hoán vị thứ tự pixel/kênh khi bit nhúng là ngẫu nhiên đều, trong khi C-order cho phép dùng `np.frombuffer` zero-copy và đạt tốc độ cao nhất trên Python.

---

### BM-03: Cơ chế sinh Key/IV/Seed và Quy ước khóa qua 8,000 ảnh Benchmark

- **Điểm mù & Bằng chứng từ bài báo:**
  - Bài báo không công bố giá trị cụ thể của khóa 3DES (24B), khóa AES (16B), IV hay `seed` của ECC Mask; cũng không nêu rõ trong vòng lặp 8,000 ảnh thì dùng 1 bộ khóa cố định hay sinh khóa mới cho từng ảnh.
- **Các phương án đề xuất:**
  1. *Phương án A:* Sinh ngẫu nhiên bằng `os.urandom()` mỗi lần chạy $\rightarrow$ kết quả thay đổi mỗi lần chạy, vi phạm tính tái lập khoa học và khó viết unit test tất định.
  2. *Phương án B:* Khởi tạo `np.random.default_rng(key_seed)` trực tiếp trong từng lớp cipher $\rightarrow$ 16 byte đầu của khóa 3DES trùng hệt 16 byte khóa AES-128.
  3. *Phương án C (Tối ưu):* Sinh khóa tất định có **phân tách miền (domain separation)** qua hàm băm `SHA-256(f"{key_seed}:{cipher_name}:{role}")` làm hạt giống cho `np.random.default_rng`. Mặc định giữ khóa cố định theo `crypto.key_seed: 2025` và `ecc_seed: 42`; bổ sung thêm cờ tùy chọn `--vary-key-per-image` ở `run_benchmark.py` (cộng `image_index` vào seed) để khảo sát trung bình thống kê của NPCR/UACI qua 8,000 khóa khác nhau.
- **Quyết định chọn:** **Phương án C.**
- **Tại sao chọn:** Đảm bảo an toàn mật mã học (khóa 3DES, khóa AES và các IV hoàn toàn độc lập thống kê), tái lập 100% kết quả thực nghiệm mà không cần nhúng khóa vào ảnh stego, đồng thời hỗ trợ kiểm chứng cả kịch bản khóa tĩnh lẫn khóa động trên tập 8,000 ảnh.

---

### BM-04: Quy tắc lượng tử hóa số thực Logistic Map $x_n \in (0, 1)$ sang `uint8` & Bản chất "ECC Mask"

- **Điểm mù & Bằng chứng từ bài báo:**
  - Mục 4.3.1 chỉ ghi *"scaled to the range 0–255 to form the chaotic mask"*, không có công thức làm tròn. Trong MATLAB, `uint8(x * 255)` làm tròn `round`, khiến hai mức biên `0` và `255` chỉ có độ rộng khoảng bằng một nửa các mức `1..254`. Đồng thời, Mục 4.3.2 gọi là *"ECC Mask (Simulated)"* nhưng bản chất chỉ là mảng `uint8` sinh từ PRNG với seed cố định, hoàn toàn không có phép toán đường cong Elliptic.
- **Các phương án đề xuất:**
  1. *Phương án A:* Dùng `np.rint(x * 255.0)` mô phỏng hàm ép kiểu `uint8` của MATLAB $\rightarrow$ gây lệch phân phối tại 2 đầu mút `0` và `255`.
  2. *Phương án B:* Dùng phép trích xuất chữ số thập phân bậc cao `floor((x * 1e14) % 256)` $\rightarrow$ đi xa khỏi mô tả *"scaled to the range 0–255"* của bài báo.
  3. *Phương án C (Tối ưu):* Tính lặp $x_{n+1} = r \cdot x_n \cdot (1 - x_n)$ trên `float64` (lấy từ $x_1$ đến $x_N$, bỏ $x_0$), lượng tử hóa bằng **`clip(int(np.floor(x * 256.0)), 0, 255)`** bên trong `@numba.njit(cache=True)`, kết hợp `ecc_mask = np.random.default_rng(ecc_seed).integers(0, 256, size=N, dtype=np.uint8)`.
- **Quyết định chọn:** **Phương án C.**
- **Tại sao chọn:** Bám sát đúng mô tả *"scaled to 0–255"* của bài báo nhưng chia miền `[0, 1)` thành đúng 256 khoảng đều nhau `[k/256, (k+1)/256)`, không bị lệch biên, tốc độ biên dịch mã máy Numba cực cao và tất định tuyệt đối.

---

### BM-05: Chuẩn Padding của 3DES/AES và Cách khớp kích thước khi dựng "Encrypted Secret Image"

- **Điểm mù & Bằng chứng từ bài báo:**
  - Bảng 1 ghi `Padding: 8 bytes` (3DES) và `16 bytes` (AES) mà không ghi tên chuẩn. Sau khi thêm padding, `len(ciphertext) > H_s * W_s` nên không thể reshape trực tiếp về `(H_s, W_s)`. Trên thực tế, ở góc phải của [fig5_aes_encrypted_hist.jpeg](../Docs/145987_assets/fig5_aes_encrypted_hist.jpeg) xuất hiện một gai nhọn bất thường ở mức `255` (cao gấp đôi mức trung bình `~288` lên gần `600`), chứng tỏ tác giả đã chèn thêm hàng trăm byte đệm `255` để ép thành ma trận chữ nhật lớn hơn khi vẽ ảnh!
- **Các phương án đề xuất:**
  1. *Phương án A:* Dùng Zero-padding $\rightarrow$ làm hỏng byte `0x00` hợp lệ ở cuối ảnh bí mật khi giải mã (vi phạm yêu cầu khôi phục nguyên vẹn `MSE == 0`).
  2. *Phương án B:* Đệm thêm `255` cho đủ dòng mới khi dựng ảnh mã hóa $\rightarrow$ tạo gai giả tạo trên Histogram và làm sai lệch Entropy/UACI của bản mã.
  3. *Phương án C (Tối ưu):* Dùng chuẩn **PKCS#7** (`Crypto.Util.Padding`) và nhúng **đầy đủ 100% byte của `ciphertext`** vào ảnh stego để giải mã không suy hao; riêng khi dựng ảnh hiển thị 2D hoặc đo NPCR/UACI/Correlation với ảnh gốc `(H_s, W_s)`, cung cấp hàm chuẩn hóa `ciphertext_to_image_view(ciphertext, secret_shape)` cắt đúng `H_s * W_s` byte đầu (`ciphertext[:H_s * W_s]`).
- **Quyết định chọn:** **Phương án C.**
- **Tại sao chọn:** Khôi phục ảnh bí mật đạt `MSE = 0` trong mọi trường hợp biên (kể cả ảnh toàn màu đen `0x00` hay kích thước chia hết cho 8/16), đồng thời giữ cho Histogram và các chỉ số thống kê của ảnh mã hóa phản ánh trung thực phân phối của bản mã mà không sinh nhiễu giả tạo ở mức `255`.

---

### BM-06: Thiết kế Header cho phép Tách và Giải mã Độc lập (Blind Extraction)

- **Điểm mù & Bằng chứng từ bài báo:**
  - Bài báo hoàn toàn không nhắc tới việc lưu kích thước ảnh gốc `(H_s, W_s)`, độ dài bản mã `ciphertext_len` hay `num_lsb` ở đâu. Nếu truyền qua biến phụ trong bộ nhớ thì người nhận chỉ cầm file `stego.png` không thể giải mã được.
- **Các phương án đề xuất:**
  1. *Phương án A:* Truyền tham số bên ngoài vào hàm `extract(stego, num_lsb, length, shape)` $\rightarrow$ không đáp ứng yêu cầu giải mã độc lập 100%.
  2. *Phương án B:* Nhúng chuỗi phân cách kết thúc (`delimiter`) ở cuối bản mã $\rightarrow$ bản mã AES/3DES là nhị phân ngẫu nhiên nên có thể ngẫu nhiên trùng chuỗi phân cách, gây cắt cụt bản mã.
  3. *Phương án C (Tối ưu):* Thiết kế **Header nhị phân cố định 16 bytes (128 bits)** theo format Big-Endian `>4sBBHHIH` (`magic=b"HCST"`, `version=1`, `num_lsb`, `secret_h`, `secret_w`, `ciphertext_len`, `crc16`), luôn nhúng ở **`1-LSB` tại 128 giá trị kênh màu đầu tiên (`flat[0:128]`)**; toàn bộ vùng Payload nhúng tách biệt từ **`flat[128:]`** với `num_lsb ∈ {1, 2, 3}`.
- **Quyết định chọn:** **Phương án C.**
- **Tại sao chọn:** Giải mã độc lập 100% chỉ từ `(stego_png, cipher)`, không bao giờ xảy ra xung đột ghi đè giữa Payload (dù ở 2 hay 3 LSB) và Header (ở 1 LSB), có `magic` + `CRC16` phát hiện tức thì ảnh không giấu tin hoặc ảnh bị hỏng do nén JPEG, và chỉ tốn 128 bit (`0.065%` ảnh `256×256`).

---

### BM-07: Quy tắc chọn `num_lsb`, Phóng đại ảnh Cover (Auto Scale-up) & Ảnh đối chiếu tính MSE

- **Điểm mù & Bằng chứng từ bài báo:**
  - Mục 4.3.3 nêu *"If the bits needed exceed capacity, the cover image is resized (scaled up)"*, nhưng không chỉ rõ: sau khi phóng đại thì nhúng mấy LSB, phóng đại theo công thức nào, và khi tính MSE/PSNR thì lấy ảnh nào trừ cho ảnh `stego` (vì ảnh cover gốc `256×256` khác kích thước với ảnh `stego` đã phóng đại!).
- **Các phương án đề xuất:**
  1. *Phương án A:* Phóng đại ảnh cover ngay khi vượt 1-LSB $\rightarrow$ bỏ phí bậc 2-LSB và 3-LSB đã mô tả ở Mục 4.1 & 4.2.
  2. *Phương án B:* Khi tràn 3-LSB, phóng đại ảnh cover rồi hạ ngược về 1-LSB $\rightarrow$ kích thước ảnh phình to gấp ~3 lần diện tích cần thiết.
  3. *Phương án C (Tối ưu):* Ưu tiên chọn `num_lsb` nhỏ nhất trong `{1, 2, 3}` trên ảnh cover hiện tại; chỉ khi $B > (3 H_c W_c - 128) \times 3$ mới giữ `num_lsb = 3` và phóng đại đẳng hướng tối thiểu theo hệ số $s = \sqrt{(\lceil B/3 \rceil + 128) / (3 H_c W_c)}$ bằng nội suy `cv2.INTER_CUBIC`. Khi đo MSE/PSNR/SSIM, thực hiện giữa **`cover_used` (ảnh cover sau bước chuẩn hóa kích thước dùng để nhúng)** và **`stego_rgb`**.
- **Quyết định chọn:** **Phương án C.**
- **Tại sao chọn:** Khớp đúng lưu đồ thuật toán Mục 4.1–4.3, tối thiểu hóa mức thay đổi kích thước ảnh (ví dụ ảnh `coins` `246×300` chỉ làm ảnh cover tăng từ `256×256` lên `257×257`!), và đảm bảo phép đo độ méo do giấu tin (Cover vs. Stego) luôn hợp lệ toán học.

---

### BM-08: Mâu thuẫn Đối tượng Đo của `Entropy`, `NPCR`, `UACI`, `Correlation` trong Bảng 2

- **Điểm mù & Bằng chứng từ bài báo:**
  - Mục 4.4 định nghĩa NPCR, UACI, Entropy, CC giữa **Secret và Encrypted Secret**, nhưng Mục 4.2 bước 9 lại viết tính các chỉ số này **"for each stego image"**.
  - Kiểm chứng toán học trên Bảng 2: `NPCR ≈ 99.61%` ($255/256 = 99.609\%$), `UACI ≈ 30.8%` và `CC ≈ 0` chắc chắn đo trên **Secret vs. Encrypted**; trái lại `Avg. Entropy ≈ 7.047` (3DES/AES) và `6.953` (Chaotic) thấp hơn hẳn mức `~7.998` của bản mã khối chuẩn, trùng khớp với **Entropy của ảnh màu tự nhiên (Stego Image)**!
- **Các phương án đề xuất:**
  1. *Phương án A:* Chỉ xuất độ đo trên ảnh Encrypted $\rightarrow$ lệch cột `Entropy` so với Bảng 2.
  2. *Phương án B:* Chỉ xuất độ đo trên ảnh Stego $\rightarrow$ lệch cột `NPCR`, `UACI`, `Correlation` so với Bảng 2.
  3. *Phương án C (Tối ưu):* Cài đặt các hàm trong `src/metrics/security.py` độc lập đối tượng (nhận mảng `uint8` 2D/3D bất kỳ) và trong pipeline/CSV xuất **đầy đủ cả 2 nhóm cột** (`*_enc` đo trên Secret/Encrypted và `*_stego` đo trên Cover/Stego), kèm bảng tóm tắt ánh xạ trực tiếp sang Bảng 2.
- **Quyết định chọn:** **Phương án C.**
- **Tại sao chọn:** Minh bạch khoa học 100%, không gọt chân cho vừa giày mà cung cấp đầy đủ bằng chứng thực nghiệm giải thích trọn vẹn mọi con số trong Bảng 2 cho báo cáo môn CT204.

---

### BM-09: Mẫu số công thức `MSE` màu RGB, Cửa sổ `SSIM` và Định nghĩa `Correlation Coefficient`

- **Điểm mù & Bằng chứng từ bài báo:**
  - Eq. (3) viết mẫu số MSE là $M \times N$ (công thức sách giáo khoa cho ảnh xám), trong khi áp dụng cho ảnh màu RGB `256×256×3`. Nếu chia cho $M \times N$ thì nhúng 1-LSB sẽ ra `MSE = 1.50` thay vì `0.50` như Bảng 2!
  - Với `SSIM` (Eq. 5): Thư viện `scikit-image` mặc định dùng cửa sổ hộp đều `7×7` (`0.99885`), trong khi hàm `ssim()` của MATLAB R2024a dùng cửa sổ Gaussian `11×11, σ = 1.5` theo chuẩn Wang et al. 2004 (`0.99855` — trùng khít `0.998494` của Bảng 2).
  - Với `Correlation`: Mục 4.4.5 mô tả tương quan chéo giữa ảnh gốc và ảnh mã hóa, còn Mục 4.1 bước 6 & Mục 4.2 bước 9 viết *"mean RGB channel correlation"*.
- **Các phương án đề xuất:**
  1. *Phương án A:* Chia MSE cho $H \times W$ và giữ cửa sổ hộp đều `7×7` mặc định của `skimage` $\rightarrow$ MSE lệch gấp 3 lần và SSIM lệch nhẹ ở chữ số thập phân thứ 4 so với MATLAB.
  2. *Phương án B (Tối ưu):*
     - Tính `MSE` bằng trung bình cộng bình phương sai số trên **toàn bộ phần tử mảng $H \times W \times C$** (`np.mean((a.astype(np.float64) - b.astype(np.float64)) ** 2)`).
     - Tính `SSIM` với `gaussian_weights=True, sigma=1.5, use_sample_covariance=False` (fallback sang cửa sổ lẻ nhỏ khi ảnh test `< 11×11`).
     - Cài đặt `cross_correlation(img_a, img_b)` hỗ trợ cả ảnh 2D (tương quan phẳng Pearson) và ảnh 3D RGB (trung bình cộng tương quan Pearson của từng cặp kênh R, G, B), đồng thời cung cấp thêm `adjacent_pixel_correlation(img)` (ngang/dọc/chéo) cho phân tích mở rộng.
- **Quyết định chọn:** **Phương án B.**
- **Tại sao chọn:** Tương đương chính xác 100% với hàm `immse(A, B)` và `ssim(A, B)` của MATLAB R2024a (tốc độ chỉ chênh ~45 giây trên 24,000 lượt chạy) và bao phủ trọn vẹn cả hai cách diễn đạt về hệ số tương quan trong bài báo.

---

### BM-10: Quy ước vẽ Histogram ảnh màu RGB (Hình 4c & Hình 5) và Phạm vi đo `EncTime`

- **Điểm mù & Bằng chứng từ bài báo:**
  - **Về Histogram:** Ở Hình 4c, ảnh cover chỉ có `65,536` pixel nhưng đỉnh histogram cao trên `6,300` (tổng diện tích các cột bằng `196,608 = 256×256×3`) và hiển thị 1 khối màu duy nhất $\Rightarrow$ tác giả đã gộp phẳng cả 3 kênh `img(:)` để vẽ 1 histogram 256-bin chung.
  - **Về `EncTime`:** Bảng 2 ghi Chaotic đạt `3.62e-5 s` (`36.2 µs`). Trên thực tế, nếu mỗi lần gọi đều sinh lại từ đầu 73,800 phần tử Logistic Map + 73,800 số ngẫu nhiên PRNG thì ngay cả mã C/JIT cũng tốn `~100–250 µs`; con số `36 µs` cho thấy nhiều khả năng tác giả đã tạo sẵn mặt nạ ngoài vòng lặp rồi chỉ bấm giờ phép XOR, hoặc đo trên payload nhỏ hơn (`156×156`).
- **Các phương án đề xuất:**
  1. *Phương án A:* Vẽ 3 đường histogram R/G/B riêng và luôn cache cứng mặt nạ Chaotic ngầm bên trong `encrypt()` $\rightarrow$ hình vẽ khác giao diện bài báo và việc cache ngầm không công bằng với AES/3DES.
  2. *Phương án B (Tối ưu):*
     - Trong `run_single.py`, vẽ Histogram cho Cover và Stego bằng cách **trải phẳng gộp 3 kênh `img_rgb.ravel()` trên 256 bins (`bins=256, range=(0, 256)`)** giống hệt `histogram(img(:), 0:256)` của MATLAB.
     - Trong `ChaoticCipher.__init__(self, x0, r, ecc_seed, *, cache_mask: bool = False)`: **mặc định `cache_mask=False`** (tính động cả `chaos_mask` bằng Numba JIT và `ecc_mask` ở mỗi lần gọi sau khi đã `warmup()` để công bằng mật mã học), nhưng cho phép bật `cache_mask=True` như một chế độ thực nghiệm tường minh khi muốn so sánh tốc độ XOR thuần với con số `3.62e-5 s` của bài báo.
- **Quyết định chọn:** **Phương án B.**
- **Tại sao chọn:** Tái tạo biểu đồ Histogram khớp trực quan 100% với Hình 4–5 của bài báo gốc, đồng thời giữ sự trung thực học thuật trong phép đo thời gian thực thi (có số liệu cho cả chế độ tính động lẫn chế độ keystream tính sẵn).
```

### Plans/04_TKINTER_UI_SPEC_AND_PLAN.md

- **Vị trí:** `Plans/04_TKINTER_UI_SPEC_AND_PLAN.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 311  |  **File 8/88**

````markdown
# Đặc tả Kỹ thuật & Kế hoạch Triển khai Ứng dụng Desktop Tkinter (`Giai đoạn 6`)

Tài liệu này là **Đặc tả Kỹ thuật Chuẩn (Single Source of Truth)** và **Kế hoạch Thực thi** cho việc xây dựng giao diện người dùng Desktop chạy **Offline 100%** bằng `tkinter` / `tkinter.ttk` (Giai đoạn 6A) và lộ trình đóng gói thành file thực thi Windows `.exe` độc lập bằng `PyInstaller` (Giai đoạn 6B) cho đồ án môn **CT204 — An toàn Thông tin**.

---

## 1. Mục tiêu & Nguyên tắc Thiết kế Bắt buộc

1. **Offline 100% & Không phát sinh thư viện UI bên thứ ba:**
   - Sử dụng trực tiếp `tkinter` + `tkinter.ttk` (có sẵn trong Python 3.12, Tk 8.6), kết hợp `Pillow` (`PIL.Image`, `PIL.ImageTk` — đã có sẵn trong `.venv`) để hiển thị ảnh chất lượng cao và `matplotlib.backends.backend_tkagg.FigureCanvasTkAgg` để nhúng biểu đồ tương tác.
   - Không yêu cầu kết nối mạng, không chạy local web server, không cài thêm framework ngoài (`streamlit`, `gradio`, `customtkinter`, `PyQt`...).
2. **Bảo toàn tuyệt đối Tầng Lõi (Zero Core Modification):**
   - **KHÔNG sửa đổi** bất kỳ file nào thuộc Giai đoạn 1 → 4 (`src/config.py`, `src/crypto/*`, `src/stego/*`, `src/metrics/*`, `src/pipeline.py`, `scripts/*`).
   - Toàn bộ **275 unit tests hiện hữu** phải tiếp tục `PASSED 100%`.
   - Mọi module giao diện nằm cô lập trong package mới `SOURCES/src/ui/` và entry point `SOURCES/app.py`.
3. **Kiến trúc Sẵn sàng Đóng gói `.exe` ngay từ đầu (PyInstaller-Ready):**
   - Mọi truy cập tài nguyên (`configs/default.yaml`, `data/sample/*`, `results/*.csv`) bắt buộc đi qua lớp phân giải đường dẫn `src/ui/resources.py` có hỗ trợ `sys.frozen` và `sys._MEIPASS`.
   - Cấu hình trước biến môi trường bộ nhớ đệm `NUMBA_CACHE_DIR` vào thư mục tạm của hệ điều hành khi chạy ở chế độ đóng gói (`frozen`) trước khi import `src.crypto`.
   - Tuyệt đối không ghi file tạm vào thư mục mã nguồn hay thư mục cài đặt `.exe`; chỉ ghi file khi người dùng chủ động bấm nút Xuất/Lưu qua `filedialog`.
4. **Không treo giao diện (Non-Blocking UI) & Tương thích Máy chiếu:**
   - Các tác vụ tốn thời gian (biên dịch Numba lần đầu, chạy pipeline 3 thuật toán đồng thời, nạp `benchmark_results.csv` 24.000 dòng) phải chạy trên luồng nền (`threading.Thread(daemon=True)`) và giao tiếp về luồng chính qua `queue.Queue` + `widget.after()`.
   - **Quy tắc vàng Tcl/Tk:** Luồng nền chỉ xử lý mảng `numpy` / `pandas` / mật mã; **mọi thao tác cập nhật `tk.Widget`, `ImageTk.PhotoImage` và `canvas.draw_idle()` bắt buộc thực hiện trên Main Thread**.
   - Bố cục hỗ trợ màn hình độ phân giải thấp của máy chiếu hội đồng bảo vệ (`1366×768` trở lên) nhờ vùng cuộn dọc `ScrollableFrame` có hỗ trợ con lăn chuột (`<MouseWheel>`) và bật High-DPI Awareness trên Windows.

---

## 2. Cấu trúc Mã nguồn Giao diện (`SOURCES/`)

```text
SOURCES/
├── app.py                              # Entry point khởi chạy ứng dụng Desktop (cấu hình Numba/DPI + launch_app)
├── requirements.txt                    # Bổ sung khai báo tường minh Pillow>=10.3.0,<14.0.0 (đã cài sẵn trong .venv)
├── src/
│   └── ui/
│       ├── __init__.py                 # Export launch_app(), CT204App
│       ├── resources.py                # Phân giải đường dẫn Dev vs PyInstaller (_MEIPASS), load_ui_config()
│       ├── theme.py                    # Bảng màu học thuật sáng sủa, font Segoe UI, ttk.Style('clam'), High-DPI
│       ├── controller.py               # Tầng nghiệp vụ thuần Python (không phụ thuộc cửa sổ Tk, dễ unit-test):
│       │                               #   - build_ui_cipher() (chế độ Seed bài báo & chế độ Mật khẩu tùy chỉnh)
│       │                               #   - run_encrypt_workflow(), inspect_stego_header(), run_decrypt_workflow()
│       │                               #   - simulate_attack() (Wrong Key / JPEG Q=95 / Flip Header Bit / Gaussian Noise)
│       │                               #   - run_compare_workflow() (3DES + AES + Chaotic song song tuần tự)
│       │                               #   - load_benchmark_bundle() + hằng số tham chiếu Bảng 2 bài báo gốc
│       │                               #   - build_diff_heatmap() (|Cover - Stego| khuếch đại trực quan)
│       ├── worker.py                   # TaskRunner: chạy hàm nền qua Thread + Queue + root.after() an toàn
│       ├── widgets.py                  # Các thành phần UI tái sử dụng:
│       │                               #   - ScrollableFrame (Canvas + ttk.Scrollbar + MouseWheel binding)
│       │                               #   - ImagePreviewCard (hiển thị ảnh RGB/Gray giữ tỷ lệ + click đúp phóng to)
│       │                               #   - KpiBadgeRow & StyledTreeview (bảng chỉ số có màu xen kẽ)
│       │                               #   - MatplotlibCard (nhúng matplotlib.figure.Figure OOP qua FigureCanvasTkAgg)
│       ├── app_window.py               # Cửa sổ chính CT204App: Header banner, ttk.Notebook (4 Tabs), StatusBar
│       └── tabs/
│           ├── __init__.py
│           ├── tab_encrypt.py          # Tab 1: Mã hóa & Giấu tin (Encrypt & Embed)
│           ├── tab_decrypt.py          # Tab 2: Trích xuất, Giải mã & Phòng thí nghiệm Tấn công (Decrypt & Tamper Lab)
│           ├── tab_compare.py          # Tab 3: So sánh trực tiếp 3 Thuật toán & Tái hiện Hình 4–5 (Live Comparison)
│           └── tab_benchmark.py        # Tab 4: Dashboard 8,000 ảnh Linnaeus 5 & Đối chiếu Bảng 2 Bài báo
└── tests/
    └── test_ui_controller.py           # Unit tests cho resources, controller, chế độ mật khẩu, tamper lab & smoke test Tk
```

*(Giai đoạn 6B sau khi nghiệm thu UI sẽ bổ sung thêm `SOURCES/packaging/ct204_app.spec` và `SOURCES/packaging/build_exe.ps1`.)*

---

## 3. Đặc tả Chi tiết Tầng Nghiệp vụ UI (`resources.py` & `controller.py`)

### 3.1. Phân giải tài nguyên tương thích `.exe` (`src/ui/resources.py`)

```python
def is_frozen() -> bool:
    return bool(getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"))

def get_resource_root() -> Path:
    """Trả về Path(sys._MEIPASS) khi chạy từ .exe PyInstaller, ngược lại trả về thư mục SOURCES/."""

def get_default_export_dir() -> Path:
    """Khi frozen: Path(sys.executable).parent / 'exports'; khi dev: get_resource_root() / 'results' / 'ui_exports'."""

def load_ui_config(config_path: str | Path | None = None) -> dict[str, Any]:
    """Đọc configs/default.yaml từ get_resource_root() và chuẩn hóa lại paths.*, secret.path
    tương đối theo get_resource_root() để hoạt động giống hệt nhau ở cả chế độ dev và .exe."""
```

### 3.2. Hai Chế độ Quản lý Khóa Thống nhất cho cả 3 Thuật toán (`build_ui_cipher`)

Một điểm rất quan trọng khi demo môn An toàn thông tin: trong `configs/default.yaml`, `DES3` và `AES` dẫn xuất khóa từ `crypto.key_seed` (`2025`), trong khi `ChaoticCipher` dùng `x0=0.785398, r=3.999, ecc_seed=42`. Do đó `controller.py` phải hỗ trợ **2 chế độ khóa rõ ràng**:

1. **`key_mode = "paper_default"` (Mặc định — Khớp chuẩn Bài báo & CLI):**
   - Gọi trực tiếp `create_cipher(cipher_name, cfg, cache_chaotic_mask=cache_chaotic_mask)`.
   - Đảm bảo kết quả trên UI **trùng khớp 100% từng bit** với `scripts/run_single.py` (người dùng mở bất kỳ ảnh `results/single/*_stego.png` nào ở Tab 2 cũng giải mã ra ngay ảnh gốc `MSE == 0`).

2. **`key_mode = "passphrase"` (Mật khẩu người dùng tự nhập — Phục vụ sử dụng thực tế & Demo Sai Khóa):**
   - Nhận chuỗi `passphrase: str` (không rỗng setelah `.strip()`, nếu rỗng ném `ValueError` thân thiện).
   - Băm `digest = hashlib.sha256(f"ct204-ui:{cipher_canonical}:{passphrase}".encode("utf-8")).digest()`, lấy `seed_int = int.from_bytes(digest[:8], "big")`:
     - **`3des`**: `iv = derive_bytes(seed_int, 8, "ui:3des:iv")`; thử `attempt = 0..63` với `key = derive_bytes(seed_int, 24, f"ui:3des:key:{attempt}")` khởi tạo `DES3Cipher(key, iv)` (tự động tránh khóa suy biến).
     - **`aes`**: `key = derive_bytes(seed_int, 16, "ui:aes:key")`, `iv = derive_bytes(seed_int, 16, "ui:aes:iv")` $\rightarrow$ `AESCipher(key, iv)`.
     - **`chaotic`**: dẫn xuất `ecc_seed = int(seed_int & 0x7FFFFFFF)` và dịch vi lượng an toàn `x0`:
       $$x_0 = 0.1 + 0.8 \times \frac{\text{int.from\_bytes}(\text{digest}[8:16], \text{"big"})}{2^{64}}$$
       giữ `r = float(cfg["crypto"]["chaotic"]["r"])` (`3.999`) $\rightarrow$ `ChaoticCipher(x0=x0, r=r, ecc_seed=ecc_seed, cache_mask=cache_chaotic_mask)`.
   - **Hệ quả bảo mật đạt được:** Chỉ cần nhập lệch **1 ký tự** mật khẩu, **cả 3 thuật toán (`3DES`, `AES`, `Chaotic`) đều thay đổi hoàn toàn luồng khóa**!

### 3.3. Hợp đồng Dữ liệu & Hàm Nghiệp vụ trong `src/ui/controller.py`

- **`compute_diff_heatmap(cover_used_rgb: np.ndarray, stego_rgb: np.ndarray, gain: float = 50.0) -> np.ndarray`**:
  - Tính `diff = np.abs(cover_used_rgb.astype(np.int16) - stego_rgb.astype(np.int16))` và nhân `gain` (mặc định `×50` hoặc `×85`), cắt ngưỡng `[0, 255]` kiểu `uint8` RGB để mắt thường nhìn thấy rõ các pixel mang tin LSB.
- **`inspect_stego_header(stego_rgb: np.ndarray) -> HeaderInspection`**:
  - Đọc 128 kênh đầu ở 1-LSB và phân tích cấu trúc 16-byte `>4sBBHHIH`:
  - Trả về dataclass `HeaderInspection(is_valid: bool, magic_raw: bytes, version: int | None, num_lsb: int | None, secret_shape: tuple[int, int] | None, ciphertext_len: int | None, crc_expected: int | None, crc_actual: int | None, error_message: str | None)`.
  - Không ném exception ra ngoài khi ảnh là ảnh thường hoặc bị hỏng CRC — thay vào đó trả `is_valid=False` kèm lý do cụ thể bằng tiếng Việt để Tab 2 hiển thị trực quan trạng thái Header.
- **`run_decrypt_workflow(...) -> DecryptWorkflowResult`**:
  - Thực hiện `extract(stego_rgb)` $\rightarrow$ `cipher.decrypt(ciphertext)` $\rightarrow$ `reshape(H_s, W_s)`.
  - **Xử lý sư phạm khi Sai Khóa trên Block Cipher (`AES` / `3DES`):**
    - Khi nhập sai mật khẩu, `pycryptodome` `unpad()` thường ném `ValueError("Padding is incorrect.")`.
    - `run_decrypt_workflow` bắt lỗi này, đánh dấu `success=False`, ghi rõ thông báo lỗi xác thực PKCS#7, **đồng thời** tạo một bản `raw_corrupted_preview: np.ndarray` (`H_s × W_s uint8`) bằng cách giải mã CBC thô không `unpad` (cắt `H_s * W_s` byte đầu qua `ciphertext_to_image_view`) để giao diện vẫn cho giảng viên thấy "ảnh nhiễu tuyết hoàn toàn do sai khóa" bên cạnh cảnh báo lỗi Padding!
  - Nếu có `reference_secret_gray` cùng kích thước với ảnh giải mã được, tính kèm `recovery_mse`, `recovery_psnr`, `bit_error_rate` và `is_exact = np.array_equal(...)`.
- **`simulate_tamper(stego_rgb: np.ndarray, mode: str) -> tuple[np.ndarray, str]`**:
  - Hỗ trợ 4 chế độ tấn công/phá hoại phục vụ demo trực tiếp ở Tab 2 (không ghi file rác ra đĩa, xử lý hoàn toàn trên RAM bằng `cv2.imencode`/`imdecode` và mảng NumPy):
    1. `"jpeg_q95"`: Nén JPEG chất lượng cao (`IMWRITE_JPEG_QUALITY = 95`) rồi giải mã lại sang RGB $\rightarrow$ làm hỏng LSB & chữ ký `HCST` / `CRC-16`.
    2. `"flip_header_bit"`: Đảo đúng 1 bit LSB tại `flat[16]` (nằm trong 14 byte đầu của Header) $\rightarrow$ `Magic = HCST` vẫn còn nhưng `CRC-16` báo lỗi `CRC16 mismatch` ngay lập tức.
    3. `"flip_payload_bits"`: Đảo 1% số bit LSB trong vùng payload (`flat[128:]`), giữ nguyên Header 16-byte $\rightarrow$ chứng minh Header qua cửa nhưng giải mã CBC sập khối hoặc ảnh khôi phục bị nhiễu.
    4. `"gaussian_noise"`: Cộng nhiễu Gaussian nhẹ `σ = 2.0` (`rng = np.random.default_rng(2025)`) vào ảnh Stego $\rightarrow$ phá vỡ hoàn toàn kênh giấu tin không bền vững (fragile LSB).
- **`load_benchmark_bundle(results_dir: Path | None = None) -> BenchmarkBundle`**:
  - Nạp `benchmark_summary_table2.csv` và (nếu có) `benchmark_results.csv` bằng `pandas`.
  - Đóng gói kèm hằng số `PAPER_TABLE2_REFERENCE` (số liệu Bảng 2 của Raut et al., ICITSC 2025 cho `3des`, `aes`, `chaotic`) để Tab 4 hiển thị bảng so sánh đối chiếu kể cả khi người dùng chỉ giữ file summary.

---

## 4. Đặc tả Giao diện & Bố cục Chi tiết 4 Tab (`src/ui/`)

### 4.1. Khung Cửa sổ Chính & Phong cách Thẩm mỹ (`theme.py`, `app_window.py`)
- **Tiêu đề cửa sổ:** `"CT204 — Hybrid Crypto-Steganography Framework (3DES · AES · Chaotic + Multi-LSB)"`
- **Kích thước:** Mặc định `1360×840`, tối thiểu `minsize(1060, 680)`, căn giữa màn hình khi mở.
- **Theme & Bảng màu (`ttk.Style` nền `'clam'`, giao diện sáng học thuật sạch sẽ, tương phản cao khi chiếu máy chiếu):**
  - Nền chính: `#F4F6F9` | Nền thẻ (Card): `#FFFFFF` | Viền mảnh: `#D8E0EA`
  - Màu nhấn chính (Primary Accent): `#1E3A5F` (Navy) & `#2563EB` (Royal Blue)
  - Trạng thái Đạt / Toàn vẹn (`MSE == 0`, `CRC OK`): `#15803D` (Xanh lá đậm)
  - Trạng thái Cảnh báo / Lỗi tấn công (`CRC Mismatch`, `Wrong Key`): `#B91C1C` (Đỏ đậm)
  - Font chữ: `("Segoe UI", 10)` cho nội dung, `("Segoe UI", 10, "bold")` cho tiêu đề thẻ, `("Consolas", 10)` cho số liệu kỹ thuật và trường Hex/CRC.
- **Thanh Trạng thái (Bottom Status Bar):**
  - Bên trái: thông điệp trạng thái hiện tại (ví dụ: `"Sẵn sàng — Đã nạp cấu hình configs/default.yaml"` hoặc `"Đang mã hóa và nhúng tin bằng Chaotic..."`).
  - Bên phải: `ttk.Progressbar(mode="indeterminate")` tự chạy khi có tác vụ nền và dừng khi hoàn tất.
- **Quy ước bắt buộc khi vẽ Matplotlib trong Tkinter (`widgets.py`):**
  - **KHÔNG** dùng `import matplotlib.pyplot as plt` hay `matplotlib.use("Agg")` bên trong `src/ui/`.
  - Luôn khởi tạo trực tiếp `from matplotlib.figure import Figure` (`fig = Figure(figsize=..., dpi=100)`) và gắn vào `FigureCanvasTkAgg(fig, master=frame)` để tránh rò rỉ bộ nhớ và xung đột backend toàn cục.

---

### 4.2. Tab 1 — Mã hóa & Giấu tin (`tab_encrypt.py`)

- **Cột Điều khiển bên trái (`width ~ 330px`):**
  1. **Ảnh Phủ (Cover RGB):**
     - Nút `📂 Chọn ảnh Cover...` (`.jpg/.jpeg/.png/.bmp`) và nút `🖼 Ảnh mẫu (cover.jpg)`.
     - Checkbox `Chuẩn hóa Cover về 256×256 (chuẩn bài báo)` *(mặc định: Bật)*.
  2. **Ảnh Bí mật (Secret Grayscale):**
     - Nút `📂 Chọn ảnh Secret...` và nút `🪙 Ảnh mẫu (coins 246×300)`.
     - Combobox **Chế độ kích thước Secret (`BM-01`):**
       - `Giữ nguyên gốc (246×300 — Hình 4 & 5 bài báo)`
       - `Chuẩn Bảng 2 1-LSB (Resize 156×156)`
       - `Tùy chỉnh (nhập H × W)`
  3. **Thuật toán & Khóa:**
     - Radio / Combobox chọn thuật toán: `3DES-192 (CBC)`, `AES-128 (CBC)`, `Chaotic (Logistic + ECC)`.
     - Chế độ khóa: `Chuẩn bài báo (Seed 2025)` hoặc `Mật khẩu tùy chỉnh (Passphrase)` (có ô nhập mật khẩu + nút 👁 Hiện/Ẩn).
     - Checkbox `Pre-cache mặt nạ Chaotic (BM-10)` *(mặc định: Bật khi chọn Chaotic)*.
  4. **Hành động:**
     - Nút chính **`▶ Mã hóa & Giấu tin`**
     - Nút **`💾 Lưu ảnh Stego (.png)...`** *(chỉ bật sau khi chạy xong; ép đuôi `.png` lossless)*
     - Nút **`➡ Chuyển sang Tab Giải mã`** *(gửi trực tiếp mảng `stego_rgb`, `secret_gray` gốc tham chiếu, tên thuật toán và cấu hình khóa sang Tab 2 rồi tự chuyển tab)*.

- **Vùng Kết quả bên phải (đặt trong `ScrollableFrame`):**
  1. **Hàng 4 Thẻ Ảnh (`ImagePreviewCard`, click đúp vào ảnh bất kỳ mở cửa sổ `Toplevel` phóng lớn):**
     - `1. Cover thực dùng` (ghi rõ `H×W`, hiện nhãn `Auto-scaled 256→257` nếu `was_scaled_up=True`)
     - `2. Secret gốc (Gray)` (`H_s×W_s`)
     - `3. Bản mã Ciphertext View` (`BM-05`)
     - `4. Ảnh Stego (.png)` kèm nút gạt `Xem ảnh Stego` ↔ `Xem Bản đồ Sai khác |Cover − Stego| × 50`
  2. **Hàng KPI & Bảng Chỉ số Kép (`BM-08`, `BM-09`):**
     - Dải KPI nhanh: `Số bit LSB: k` | `Kích thước bản mã: N bytes` | `MSE` | `PSNR (dB)` | `SSIM` | `EncTime` | `Kiểm chứng vòng kín: MSE = 0 ✅`.
     - Bảng `Treeview` đối chiếu 2 nhóm chỉ số bảo mật:
       - Nhóm **Bản mã (`Secret vs Encrypted`)**: `NPCR_enc (%)`, `UACI_enc (%)`, `Corr_enc`, `Entropy_enc (bits)`
       - Nhóm **Ảnh giấu tin (`Cover vs Stego`)**: `NPCR_stego (%)`, `UACI_stego (%)`, `Corr_stego`, `Entropy_stego (bits)`
  3. **Khung Biểu đồ Histogram 256-bin (3 cột ngang):**
     - `Cover Histogram` | `Encrypted Secret Histogram` | `Stego Histogram` (`xlim(-0.5, 255.5)`).

---

### 4.3. Tab 2 — Trích xuất, Giải mã & Phòng thí nghiệm Tấn công (`tab_decrypt.py`)

- **Cột Điều khiển bên trái:**
  1. **Nguồn ảnh Stego:**
     - Nút `📂 Mở ảnh Stego (.png)...` (mặc định mở vào `results/single/` nếu tồn tại).
     - Nút `📥 Lấy ảnh Stego vừa tạo từ Tab 1`.
     - *(Tùy chọn)* Nút `📂 Chọn ảnh Secret gốc để đối chiếu MSE/BER...` (nếu nhận từ Tab 1 thì tự động gắn sẵn).
  2. **Bảng Kiểm tra Nhanh Header 16-byte (`HCST` Live Inspector):**
     - Ngay khi nạp ảnh, hiển thị lập tức: `Magic`, `Version`, `num_lsb`, `Secret Shape (H×W)`, `Ciphertext (bytes)`, `CRC-16 (Expected vs Actual)` và trạng thái **`HỢP LỆ ✅`** hoặc **`LỖI TOÀN VẸN ❌`**.
  3. **Cấu hình Giải mã:**
     - Chọn thuật toán (`3DES / AES / Chaotic`) + Chế độ khóa (`Seed 2025` hoặc `Passphrase`).
     - Nút chính **`🔓 Trích xuất & Giải mã`** và nút **`💾 Lưu ảnh Secret khôi phục (.png)...`**.
  4. **Phòng thí nghiệm Tấn công & Độ bền (`Security & Tamper Demo Lab`):**
     - 4 nút mô phỏng 1-click trên bản sao của ảnh Stego đang nạp:
       - `🔑 Thử Giải mã Sai Khóa` (dùng khóa lệch để chứng minh tính bí mật)
       - `📷 Nén JPEG (Quality = 95)` (chứng minh nén có tổn hao phá hủy LSB & CRC-16)
       - `⚡ Đảo 1 Bit Header` (chứng minh CRC-16 phát hiện giả mạo metadata)
       - `🔊 Đảo Bit Payload / Nhiễu Kênh truyền` (chứng minh hiệu ứng thác đổ CBC / nhiễu ảnh)
     - Nút `↩ Khôi phục lại ảnh Stego gốc ban đầu` (reset trạng thái sạch).

- **Vùng Kết quả bên phải:**
  - Hiển thị cạnh nhau: `Ảnh Stego đang kiểm tra` | `Ảnh Secret khôi phục (hoặc Bản xem trước nhiễu thô khi sai khóa)` | `Ảnh Secret gốc đối chiếu (nếu có)`.
  - Hộp kết luận nổi bật (Banner màu xanh khi khôi phục hoàn hảo `MSE = 0.000000, BER = 0.00%`; Banner màu đỏ giải thích rõ nguyên nhân kỹ thuật khi bị tấn công: lỗi `HCST magic`, lỗi `CRC-16 mismatch`, hay lỗi `PKCS#7 Padding / Wrong Key`).

---

### 4.4. Tab 3 — So sánh Trực tiếp 3 Thuật toán (`tab_compare.py`)

- **Thanh điều khiển trên cùng:**
  - Chọn nguồn Cover/Secret (dùng cặp đang chọn ở Tab 1 hoặc cặp mẫu `cover.jpg` + `secret.png`), chọn Preset kích thước Secret (`246×300 Hình 5` vs `156×156 Bảng 2`), bật/tắt `Pre-cache Chaotic Mask`, nút **`⚡ Chạy So sánh cả 3 Thuật toán`**, và nút **`📤 Xuất bộ ảnh Hình 4, Hình 5 & CSV...`**.
- **Vùng hiển thị chính:**
  1. **Bảng So sánh Ngang (`3DES` vs `AES` vs `Chaotic`):**
     - Đầy đủ cột: `Thuật toán`, `num_lsb`, `Cover Used`, `MSE`, `PSNR (dB)`, `SSIM`, `EncTime (µs)`, `Tăng tốc so với 3DES (×)`, `NPCR_enc (%)`, `UACI_enc (%)`, `Corr_enc`, `Entropy_stego`, `Entropy_enc`, `Khôi phục (MSE=0)`.
  2. **Chế độ xem trực quan (chuyển bằng Radio/Sub-tabs):**
     - **Chế độ A — Tái hiện Hình 5 Bài báo (Lưới 3×3):** Cột = `3DES / AES / Chaotic`; Hàng 1 = Ảnh mã hóa, Hàng 2 = Histogram bản mã, Hàng 3 = Histogram ảnh Stego.
     - **Chế độ B — Tốc độ Mã hóa & Ảnh Khôi phục:** Biểu đồ cột ngang `EncTime` (thang đo logarit + nhãn `µs` và hệ số `× faster`) đặt cạnh 3 ảnh Secret khôi phục.

---

### 4.5. Tab 4 — Dashboard Thực nghiệm 8.000 Ảnh Linnaeus 5 (`tab_benchmark.py`)

- **Hoạt động Offline 100%** từ `results/benchmark_summary_table2.csv` và `results/benchmark_results.csv` (tự động nạp khi mở tab lần đầu bằng worker thread, có nút `📂 Nạp file CSV khác...`).
- **Các thành phần hiển thị:**
  1. **Dải Thẻ Tổng quan Thực nghiệm:** `Tổng số ảnh: 8,000` | `Tổng lượt mã hóa-giải mã: 24,000` | `Khôi phục chính xác (MSE=0): 100.00%` | `Cấu hình: 156×156 (1-LSB)`.
  2. **Bảng Đối chiếu Học thuật (Python Reproduction vs. MATLAB Paper Table 2):**
     - Hiển thị song song kết quả trung bình của ta và con số công bố trong Bảng 2 bài báo gốc cho từng thuật toán (`MSE`, `PSNR`, `SSIM`, `EncTime`, `NPCR`, `UACI`, `Correlation`, `Entropy Stego`, `Entropy Cipher`), kèm cột chênh lệch `Δ`.
  3. **Bộ lọc & Biểu đồ Tương tác (`FigureCanvasTkAgg`):**
     - Bộ lọc: `Tập dữ liệu` (`Tất cả / train / test`), `Lớp ảnh Linnaeus 5` (`Tất cả / berry / bird / dog / flower / other`), và `Loại biểu đồ`:
       1. *Đối chiếu Bài báo vs Thực nghiệm (PSNR, NPCR, UACI, EncTime log-scale)*
       2. *Phân bố PSNR / SSIM / Entropy Stego theo 5 lớp ảnh Linnaeus 5*
       3. *Phân bố thời gian mã hóa EncTime (µs) của 3 thuật toán trên tập dữ liệu*

---

## 5. Đặc tả Kiểm thử Tự động (`SOURCES/tests/test_ui_controller.py`)

Bổ sung file test mới chạy chung trong `.\.venv\Scripts\pytest.exe -q`:

1. **Test phân giải đường dẫn (`resources.py`):**
   - Kiểm tra `get_resource_root()` ở chế độ thường và giả lập `monkeypatch` thuộc tính `sys.frozen = True`, `sys._MEIPASS = tmp_path` để chắc chắn cơ chế đóng gói `.exe` đọc đúng config/sample/CSV.
2. **Test quản lý khóa (`build_ui_cipher`):**
   - Chế độ `"paper_default"` tạo ra bản mã trùng khít 100% với `create_cipher` chuẩn.
   - Chế độ `"passphrase"` mã hóa – giải mã khôi phục `MSE == 0` trên cả `3des`, `aes`, `chaotic`; đổi 1 ký tự mật khẩu khiến cả 3 thuật toán thất bại giải mã hoặc ra ảnh khác hẳn (`MSE > 1000`), và với `3des`/`aes` trả về `raw_corrupted_preview` hợp lệ đúng kích thước.
3. **Test Inspector Header 16-byte & 4 kịch bản Tamper Lab:**
   - Ảnh Stego sạch $\rightarrow$ `HeaderInspection.is_valid is True`, đúng `num_lsb`, `secret_shape`, `ciphertext_len`.
   - Ảnh RGB ngẫu nhiên không giấu tin $\rightarrow$ `is_valid is False` (sai magic `HCST`).
   - `"flip_header_bit"` $\rightarrow$ `is_valid is False` và báo lỗi `CRC`.
   - `"jpeg_q95"` $\rightarrow$ giải mã thất bại đúng như lý thuyết LSB.
   - `"flip_payload_bits"` & `"gaussian_noise"` $\rightarrow$ phát hiện lỗi giải mã hoặc `is_exact is False`.
4. **Test nạp dữ liệu Benchmark (`load_benchmark_bundle`):**
   - Đọc đúng `results/benchmark_summary_table2.csv`, đủ 3 hàng (`3des`, `aes`, `chaotic`) và khớp khóa với `PAPER_TABLE2_REFERENCE`.
5. **Smoke test khởi tạo cửa sổ `CT204App`:**
   - Khởi tạo `root = tk.Tk(); root.withdraw()`, dựng `CT204App(root)`, gọi `root.update_idletasks()`, sau đó `root.destroy()` sạch sẽ (bọc `pytest.skip` nếu chạy trên môi trường headless Linux không có Tcl/Tk display, nhưng trên Windows `.venv` phải chạy thật và PASS).

---

## 6. Kế hoạch Đóng gói `.exe` Độc lập bằng PyInstaller (`Giai đoạn 6B` — Sau khi nghiệm thu UI)

Để sau này chuyển sang `.exe` nộp kèm đồ án trơn tru không phát sinh lỗi ẩn, quy trình đóng gói chuẩn ở Giai đoạn 6B được thiết kế sẵn như sau:

### 6.1. Xử lý đặc thù `Numba` + `PyInstaller` trong `SOURCES/app.py`
Ngay ở đầu `SOURCES/app.py` (**trước khi** import `src.ui` hay `src.crypto`):
```python
import os
import sys
import tempfile
from pathlib import Path

if getattr(sys, "frozen", False):
    cache_dir = Path(tempfile.gettempdir()) / "ct204_hybrid_crypto_stego_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("NUMBA_CACHE_DIR", str(cache_dir))
```
Và trong file cấu hình `ct204_app.spec` của PyInstaller (6.x+), đặt `module_collection_mode={"src": "pyz+py"}` để `src/crypto/chaotic_cipher.py` luôn có mặt dưới dạng `.py` cho trình biên dịch `@numba.njit(cache=True)`.

### 6.2. Tài nguyên nhúng kèm gói `.exe` (`datas` trong PyInstaller)
Chỉ nhúng những file gọn nhẹ cần thiết (tổng dung lượng dữ liệu < 15 MB, **không** nhúng 8.000 ảnh gốc Linnaeus 5):
- `configs/default.yaml` $\rightarrow$ `configs/`
- `data/sample/cover.jpg`, `data/sample/secret.png` $\rightarrow$ `data/sample/`
- `results/benchmark_summary_table2.csv`, `results/benchmark_results.csv` $\rightarrow$ `results/`
- `results/single/*.png`, `results/single/single_metrics.csv` $\rightarrow$ `results/single/`

### 6.3. Hai phương án xuất bản `.exe`
1. **Phương án Khuyên dùng khi Nộp Đồ án & Bảo vệ (`--onedir --windowed`):**
   - Xuất ra thư mục `dist/CT204_CryptoStego/CT204_CryptoStego.exe` (nén `.zip` đính kèm đồ án).
   - **Ưu điểm lớn:** Bấm đúp mở cửa sổ lên ngay trong **~1–2 giây** (không tốn thời gian giải nén `Numba + OpenCV + SciPy + Matplotlib` vào `%TEMP%` mỗi lần mở).
2. **Phương án 1 File Duy nhất (`--onefile --windowed`):**
   - Xuất ra 1 file độc lập `dist/CT204_CryptoStego_Single.exe` (~150–220 MB), tiện chép USB chạy nhanh (thời gian khởi động lần mở ~5–8 giây).

---

## 7. Phân công Thực hiện & Tiêu chí Nghiệm thu (Definition of Done)

| Bước | Nội dung công việc | Người thực hiện | Người nghiệm thu |
|---|---|---|---|
| **GĐ 6A — Code UI** | Cài đặt `SOURCES/app.py`, toàn bộ `SOURCES/src/ui/*`, cập nhật `requirements.txt` (thêm `Pillow`) và viết `SOURCES/tests/test_ui_controller.py` | **Claude Code (Opus)** | **Gemini** (Audit code + chạy full `pytest` + kiểm tra chạy thử app) & **Bạn** |
| **GĐ 6B — Đóng gói `.exe`** | Cài `pyinstaller` vào `.venv` (hoặc môi trường build), tạo `SOURCES/packaging/ct204_app.spec` + `build_exe.ps1`, xuất `.exe` và kiểm thử chạy độc lập ngoài `.venv` | **Claude Code** hoặc **Gemini** + **Bạn** | **Bạn** chạy thử file `.exe` thực tế trên Windows |

### Checklist Nghiệm thu Giai đoạn 6A (dành cho Claude Code & Gemini Audit):
- [x] `git diff src/config.py src/crypto src/stego src/metrics src/pipeline.py scripts` **trống hoàn toàn (0 dòng thay đổi trên code lõi)**.
- [x] Chạy `.\.venv\Scripts\pytest.exe -v` từ `SOURCES/` đạt **100% PASSED** (toàn bộ 275 test cũ + 72 test mới trong `tests/test_ui_controller.py` = **347/347 PASSED**).
- [x] Chạy `.\.venv\Scripts\python.exe app.py` từ `SOURCES/` mở lên giao diện sạch đẹp (~5.5s), tiếng Việt hiển thị rõ nét, đủ 4 Tab hoạt động trơn tru không văng lỗi console.
- [x] Tab 1 mã hóa – nhúng tin – lưu `.png` và chuyển sang Tab 2 giải mã đạt `MSE == 0` cho cả 3 thuật toán ở cả 2 chế độ khóa (`Seed 2025` và `Passphrase`).
- [x] Tab 2 demo đủ 5 nút kịch bản tấn công độc lập (`Sai khóa`, `Nén JPEG Q=95`, `Đảo 1 bit Header tại flat[87]`, `Đảo 1% bit Payload`, `Nhiễu Gaussian σ=2`) và nút Reset hoạt động đúng theo mọi thứ tự bấm.
- [x] Tab 3 vẽ đúng lưới Hình 5 bài báo & bảng so sánh 3 thuật toán không làm treo cửa sổ; xuất bộ ảnh trên worker thread bằng `FigureCanvasAgg` an toàn.
- [x] Tab 4 đọc offline thành công CSV 8.000 ảnh, hiển thị bảng đối chiếu Bảng 2 bài báo và lọc biểu đồ mượt theo lớp ảnh Linnaeus 5.
````

### Plans/README.md

- **Vị trí:** `Plans/README.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 42  |  **File 9/88**

````markdown
# Thư mục Quản lý Kế hoạch & Đặc tả Kỹ thuật (`Plans/`)

Thư mục này nằm độc lập bên ngoài `SOURCES/` để lưu trữ toàn bộ **Đặc tả kỹ thuật chuẩn (Single Technical Spec)**, **Hồ sơ xử lý các điểm mù của bài báo (ADR)** và **Kế hoạch điều phối thực hiện dự án** giữa **Bạn (Chủ dự án)**, **Claude Code (Opus)** và **Antigravity (Gemini 4 Neon / Carbon)**.

## Danh mục tài liệu

| STT | Tài liệu | Mục đích sử dụng |
|---|---|---|
| 1 | [01_TECHNICAL_SPEC.md](./01_TECHNICAL_SPEC.md) | **Đặc tả Kỹ thuật Toàn diện (Giai đoạn 1 → 4):** Kiến trúc hệ thống, hợp đồng cấu hình khớp với `SOURCES/configs/default.yaml`, chữ ký class/hàm từng module, giao thức nhị phân LSB Header 16-byte, công thức toán học các độ đo và toàn bộ quy ước kỹ thuật đã chốt. Dùng làm chuẩn duy nhất khi code và review. |
| 2 | [02_EXECUTION_PLAN_AND_ROLES.md](./02_EXECUTION_PLAN_AND_ROLES.md) | **Kế hoạch Thực hiện Chi tiết & Phân công Vai trò:** Bảng theo dõi tiến độ dự án hiện tại (GĐ1 đã hoàn thành bởi Claude Code), ma trận phân việc tối ưu theo thế mạnh từng tác nhân (**Bạn** vs. **Claude Opus** vs. **Gemini Neon/Carbon**), checklist nghiệm thu từng giai đoạn, chuẩn bị dữ liệu và prompt điều phối. |
| 3 | [03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md](./03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md) | **Hồ sơ 10 Điểm mù Kỹ thuật & Quyết định Thiết kế (ADR):** Liệt kê 10 điểm bài báo gốc bỏ ngỏ hoặc mâu thuẫn nội tại, bằng chứng suy luận ngược từ PDF/Histogram/Table 2, phân tích các phương án đề xuất, phương án tốt nhất được chọn và lý do lựa chọn. Rất hữu ích khi viết phần Phương pháp & Bàn luận của báo cáo CT204. |
| 4 | [04_TKINTER_UI_SPEC_AND_PLAN.md](./04_TKINTER_UI_SPEC_AND_PLAN.md) | **Đặc tả Kỹ thuật & Kế hoạch Ứng dụng Desktop Tkinter + Đóng gói `.exe` (Giai đoạn 6):** Kiến trúc giao diện `tkinter`/`ttk` chạy Offline 100%, tách biệt hoàn toàn khỏi lõi `src/`, hợp đồng 2 chế độ khóa (Seed chuẩn & Passphrase), 4 Tab chức năng (kèm Phòng thí nghiệm Tấn công/Toàn vẹn), kiểm thử tự động và thiết kế đóng gói `.exe` bằng PyInstaller. |

## Cấu trúc tổng thể Repository hiện tại

```text
Project/                                              # Git repository root
├── .antigravity/rules.md                             # Quy tắc ràng buộc cho Antigravity (Gemini)
├── CLAUDE.md                                         # Quy tắc hướng dẫn cho Claude Code (Opus)
├── Docs/
│   ├── 145987.pdf                                    # Bài báo gốc ICITSC 2025
│   ├── 145987.md                                     # Bản đặc tả Markdown rút gọn của bài báo
│   └── 145987_assets/                                # Hình trích xuất từ bài báo (Figures 1–5)
├── Plans/                                            # Hồ sơ quản lý dự án, Spec & ADR
│   ├── README.md                                     # Mục lục hướng dẫn đọc nhanh
│   ├── 01_TECHNICAL_SPEC.md                          # Đặc tả kỹ thuật chi tiết GĐ1–GĐ4
│   ├── 02_EXECUTION_PLAN_AND_ROLES.md                # Lộ trình, tiến độ & phân công Người / Claude / Gemini
│   ├── 03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md     # 10 điểm mù bài báo, các đề xuất & lý do chốt thiết kế
│   └── 04_TKINTER_UI_SPEC_AND_PLAN.md                # Đặc tả ứng dụng Desktop Tkinter Offline & kế hoạch đóng gói .exe
└── SOURCES/                                          # Thư mục mã nguồn Python 3.12 + .venv
    ├── .venv/                                        # Virtual environment cục bộ (Python 3.12.8)
    ├── app.py                                        # [GĐ6A] Entry point ứng dụng Desktop Tkinter Offline
    ├── .gitignore                                    # [GĐ1 - Xong] Chặn .venv, dataset; cho phép CSV & single results
    ├── pytest.ini                                    # [GĐ1 - Xong] pythonpath = ., testpaths = tests
    ├── configs/default.yaml                          # [GĐ1 - Xong] Tham số chuẩn toàn hệ thống
    ├── src/config.py                                 # [GĐ1 - Xong] Hàm load_config()
    ├── src/{crypto,stego,metrics}/                   # [GĐ2–GĐ4 - Xong] Các tầng nghiệp vụ lõi
    ├── src/ui/                                       # [GĐ6A] Giao diện Desktop Tkinter (controller, widgets, 4 tabs)
    ├── scripts/                                      # [GĐ4 - Xong] run_single.py & run_benchmark.py
    ├── notebooks/visualize_results.ipynb             # [GĐ5B - Xong] Notebook phân tích & 11 biểu đồ thực nghiệm
    └── tests/                                        # [GĐ2–GĐ6] Unit tests & Integration tests
```
````

### README.md

- **Vị trí:** `README.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 202  |  **File 10/88**

````markdown
# Khung lai Mật mã – Giấu tin cho Truyền ảnh An toàn

Đồ án học phần **CT204 – An toàn và Bảo mật Thông tin**, Trường CNTT&TT, Đại học Cần Thơ.

Dự án tái hiện bằng Python bài báo *"A Hybrid Crypto-Steganography Framework for Secure Image Transfer"* (Raut et al., ICITSC 2025). Bản gốc của bài báo được viết bằng MATLAB R2024a.

Quy trình gồm ba bước:
1. Mã hóa một ảnh bí mật xám bằng một trong ba thuật toán: **3DES**, **AES** hoặc **Chaotic + PRNG Masking**.
2. Giấu bản mã vào 1–3 bit thấp (LSB) của một ảnh phủ RGB 256×256.
3. Trích xuất, giải mã, khôi phục ảnh và đo các chỉ số để so với Bảng 2 của bài báo.

| | |
|---|---|
| Sinh viên | Nguyễn Minh Trí – B2308398 – K49, Khoa học máy tính |
| Giảng viên hướng dẫn | ThS. Phan Bích Chung |
| Ngôn ngữ / môi trường | Python 3.12 · Windows · Tkinter (chạy offline) |

---

## Điểm nổi bật

- **Ba thuật toán chung một giao diện** (Strategy pattern, `BaseCipher`):
  - 3DES-192 CBC (EDE);
  - AES-128 CBC (PKCS#7);
  - ánh xạ logistic hỗn loạn (`x0 = 0.785398`, `r = 3.999`) XOR với mặt nạ PRNG mô phỏng ECC, biên dịch bằng Numba.
- **Giấu tin LSB đa bit, vector hóa hoàn toàn bằng NumPy:**
  - tự chọn số bit `k ∈ {1, 2, 3}` nhỏ nhất đủ chứa dữ liệu;
  - nếu 3 bit vẫn không đủ thì phóng to ảnh phủ (INTER_CUBIC).
- **Header 16 byte có CRC**, luôn nhúng ở 1 LSB. Khi giải chỉ cần ảnh stego và khóa; khóa không bao giờ nằm trong ảnh.
- **Đo theo hai mục tiêu** (bí mật ↔ bản mã và phủ ↔ stego), vì bài báo không nói rõ đo trên ảnh nào.
- **Benchmark trên toàn bộ 8.000 ảnh Linnaeus 5 × 3 thuật toán**, tức 24.000 lượt chạy, khôi phục đúng 100%.
- **Ứng dụng desktop 4 tab**:
  - mã hóa;
  - giải mã kèm *Tamper Lab* (sửa ảnh, đổi khóa);
  - so sánh 3 thuật toán;
  - dashboard 8.000 ảnh.

  Ứng dụng đóng gói được thành `.exe` chạy không cần cài Python.
- **347 bài kiểm thử** pytest.

---

## Cấu trúc thư mục

```text
Project/                         ← gốc repository git
├── README.md                    ← tệp này
├── CLAUDE.md                    ← hướng dẫn cho tác nhân AI
├── Docs/                        ← bài báo gốc (145987.pdf) + bản markdown + hình trích xuất
├── Plans/                       ← đặc tả kỹ thuật, kế hoạch, 10 "điểm mù" của bài báo (ADR), đặc tả UI
├── Reports/
│   ├── Refers/                  ← báo cáo mẫu của giảng viên
│   └── My_reports/
│       ├── Latex/               ← báo cáo LaTeX (main.tex → main.pdf), xem README riêng
│       └── Slide/               ← slide thuyết trình (.pptx)
└── SOURCES/                     ← toàn bộ mã nguồn Python (xem SOURCES/README.md)
    ├── app.py                   ← ứng dụng desktop Tkinter
    ├── configs/default.yaml     ← nguồn tham số duy nhất
    ├── src/                     ← crypto/, stego/, metrics/, pipeline.py, ui/
    ├── scripts/                 ← run_single.py, run_benchmark.py
    ├── tests/                   ← 347 bài kiểm thử
    ├── notebooks/               ← visualize_results.ipynb
    ├── packaging/               ← ct204_app.spec (PyInstaller)
    ├── data/                    ← sample/ (ảnh mẫu), linnaeus5/ (tự tải, không commit)
    └── results/                 ← CSV benchmark + ảnh demo
```

---

## Bắt đầu nhanh (Windows, PowerShell)

Mọi lệnh đều chạy trong thư mục `SOURCES/` và dùng môi trường ảo `.venv`. Không dùng `python` của hệ thống.

**1. Tạo môi trường ảo** (Python 3.12) và cài thư viện:

```powershell
cd SOURCES
```
```powershell
py -3.12 -m venv .venv
```
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Nếu dùng `pyenv-win` thay cho `py` launcher, chạy `python -m venv .venv`: tệp `.python-version` đã chọn sẵn Python 3.12.8.

**2. Chạy kiểm thử:**

```powershell
.\.venv\Scripts\pytest.exe -q
```

**3. Chạy demo một cặp ảnh** (ảnh, histogram và `single_metrics.csv` được ghi vào `results/single/`):

```powershell
.\.venv\Scripts\python.exe -m scripts.run_single
```

**4. Mở ứng dụng desktop:**

```powershell
.\.venv\Scripts\python.exe app.py
```

Nếu thiếu `data/sample/secret.png`, chương trình tự tạo ảnh *coins* 246×300 (giống `coins.png` của MATLAB) từ `skimage.data.coins()`.

---

## Bộ dữ liệu Linnaeus 5 (cho benchmark)

Tải tại <http://chaladze.com/l5/> (bản 256×256). Giải nén vào `SOURCES/data/linnaeus5/` theo cấu trúc sau:

```text
data/linnaeus5/
├── train/{berry,bird,dog,flower,other}/   ← 1.200 ảnh mỗi lớp
└── test/{berry,bird,dog,flower,other}/    ← 400 ảnh mỗi lớp
```

Thư mục này đã được `.gitignore` bỏ qua. Lệnh tái hiện Bảng 2 (ảnh bí mật 156×156, lấp ≈ 99% sức chứa 1-LSB):

```powershell
.\.venv\Scripts\python.exe -m scripts.run_benchmark --secret-size 156 156 --cache-chaotic-mask
```

Kết quả được ghi vào `results/benchmark_results.csv` (từng ảnh) và `results/benchmark_summary_table2.csv` (trung bình). Các tùy chọn khác như `--limit`, `--vary-key-per-image`, `--out-dir` và `--quiet` được liệt kê trong [SOURCES/README.md](SOURCES/README.md).

---

## Kết quả chính (8.000 ảnh, 1-LSB)

| Chỉ số | Bài báo (3DES / AES / Chaotic) | Dự án này (3DES / AES / Chaotic) |
|---|---|---|
| MSE | ≈ 0,50 | 0,4956 / 0,4958 / 0,4954 |
| PSNR (dB) | ≈ 51,15 | 51,18 / 51,18 / 51,18 |
| SSIM | ≈ 0,998 | 0,9969 (cả ba) |
| EncTime (s) | 3,55e-3 / 6,0e-4 / 3,6e-5 | 1,30e-3 / 1,11e-4 / 3,13e-5 |
| NPCR (%) | ≈ 99,6 | 99,65 / 99,58 / 99,56 |
| UACI (%) | 30,8 – 31,0 | 30,33 / 30,35 / 30,51 |
| Hệ số tương quan | ≈ 0 | 0,006 / −0,001 / −0,013 |
| Entropy | 7,05 / 7,05 / 6,95 | bản mã: 7,993 · ảnh stego: 7,466 |

Tỷ lệ khôi phục chính xác là **100%** ở cả 24.000 lượt chạy (MSE giữa ảnh bí mật và ảnh khôi phục bằng 0).

Ghi chú:
- MSE ≈ 0,5 và PSNR ≈ 51,1 dB đúng bằng giá trị lý thuyết khi nhúng 1-LSB một chuỗi bit ngẫu nhiên lấp đầy ảnh phủ.
- Entropy ≈ 7,0 trong bài báo không khớp với bản mã (≈ 8). Báo cáo phân tích lệch này cùng các điểm khác ở Chương 3.
- Báo cáo còn có các thử nghiệm mở rộng:
  - độ nhạy khóa và độ nhạy bản rõ;
  - tấn công biết bản rõ lên Chaotic (khôi phục được hoàn toàn);
  - Tamper Lab;
  - phân tích giấu tin χ²: 99,84% ảnh stego bị phát hiện.

---

## Ứng dụng desktop và bản `.exe`

| Tab | Chức năng |
|---|---|
| 1. Mã hóa & Giấu tin | Chọn ảnh phủ, ảnh bí mật, thuật toán và chế độ khóa, rồi xuất ảnh stego PNG |
| 2. Giải mã & Tamper Lab | Trích xuất và giải mã; thử sửa pixel hoặc dùng sai khóa để xem hệ thống phát hiện |
| 3. So sánh 3 Thuật toán | Chạy cả ba thuật toán trên cùng một cặp ảnh và so chỉ số, histogram |
| 4. Dashboard 8.000 ảnh | Đọc CSV benchmark và vẽ biểu đồ |

Ứng dụng có hai chế độ khóa:
- **Seed chuẩn**: khóa sinh từ `configs/default.yaml`, cho kết quả trùng với script;
- **Passphrase**: khóa sinh từ SHA-256 của mật khẩu.

Ảnh stego chỉ lưu dạng PNG, vì JPEG phá hủy các bit LSB.

Đóng gói thành thư mục độc lập `dist/CT204_CryptoStego/`:

```powershell
.\.venv\Scripts\python.exe -m pip install pyinstaller
```
```powershell
.\.venv\Scripts\pyinstaller.exe packaging\ct204_app.spec
```

Để kiểm tra nhanh khả năng khởi động (dựng đủ 4 tab rồi tự thoát):

```powershell
.\.venv\Scripts\python.exe app.py --smoke
```

---

## Báo cáo

Báo cáo LaTeX nằm ở [`Reports/My_reports/Latex/`](Reports/My_reports/Latex/README.md) và được biên dịch bằng **XeLaTeX → BibTeX → XeLaTeX ×2**, kết quả là `main.pdf`.

Các script trong `Reports/My_reports/Latex/tools/` sinh lại toàn bộ hình và số liệu bổ sung của báo cáo từ CSV kết quả.

## Tài liệu liên quan

- [`Docs/145987.md`](Docs/145987.md) – nội dung bài báo gốc dạng markdown.
- [`Plans/README.md`](Plans/README.md) – mục lục đặc tả kỹ thuật, kế hoạch và các quyết định thiết kế.
- [`SOURCES/README.md`](SOURCES/README.md) – chi tiết mã nguồn, cấu hình, CLI và kiểm thử.

## Tham khảo

S. D. Raut, S. P. Ugale, D. M. Chandwadkar, "A Hybrid Crypto-Steganography Framework for Secure Image Transfer", *Proceedings of ICITSC 2025*, vol. 2, pp. 175–182, SCITEPRESS.
````

### Reports/My_reports/Latex/.gitignore

- **Vị trí:** `Reports/My_reports/Latex/.gitignore`  |  **Ngôn ngữ:** gitignore  |  **Dòng:** 19  |  **File 11/88**

```gitignore
# Tệp trung gian của LaTeX
*.aux
*.bbl
*.blg
*.fdb_latexmk
*.fls
*.lof
*.log
*.lol
*.lot
*.out
*.toc
*.xdv
*.synctex.gz
*.synctex(busy)
*.run.xml
*.bcf
# Kết quả trung gian của script
tools/__pycache__/
```

### Reports/My_reports/Latex/.latexmkrc

- **Vị trí:** `Reports/My_reports/Latex/.latexmkrc`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 6  |  **File 12/88**

```
# latexmk: biên dịch bằng XeLaTeX (dùng được với LaTeX Workshop trong VS Code)
$pdf_mode = 5;
$xelatex = 'xelatex -synctex=1 -interaction=nonstopmode -file-line-error %O %S';
$bibtex_use = 2;
$out_dir = '.';
$clean_ext = 'bbl synctex.gz xdv run.xml lol';
```

### Reports/My_reports/Latex/chapters/chuong1.tex

- **Vị trí:** `Reports/My_reports/Latex/chapters/chuong1.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 214  |  **File 13/88**

```
% =====================================================================
\chapter{Tổng quan về an toàn và bảo mật thông tin}
\label{chap:tongquan}
% =====================================================================

\section{Các khái niệm cơ bản}

Mật mã học (\tn{cryptography}) là ngành khoa học nghiên cứu các kỹ thuật bảo vệ thông tin
bằng cách biến đổi dữ liệu từ dạng có thể đọc được sang dạng không thể hiểu được đối với
người không có thẩm quyền. Mục đích của mật mã học là bảo đảm tính bí mật, tính toàn vẹn
và tính xác thực của thông tin trong quá trình lưu trữ cũng như truyền tải
\cite{stallings2020, menezes1996}. Ngày nay, mật mã học hiện diện trong hầu hết hoạt động
số: từ giao thức HTTPS khi duyệt web, giao dịch ngân hàng trực tuyến cho đến việc chia sẻ
hình ảnh trên mạng xã hội.

\subsection{Mã hóa và giải mã}

\textbf{Mã hóa} (\tn{encryption}) là quá trình dùng một thuật toán $E$ và một khóa $K$ để
biến bản rõ (\tn{plaintext}) $P$ thành bản mã (\tn{ciphertext}) $C$. \textbf{Giải mã}
(\tn{decryption}) là quá trình ngược lại, dùng thuật toán $D$ để khôi phục bản rõ từ bản mã:
\begin{equation}
  C = E_K(P), \qquad P = D_{K'}(C).
  \label{eq:enc-dec}
\end{equation}
Một hệ mật hoạt động đúng phải thỏa điều kiện $D_{K'}\bigl(E_K(P)\bigr) = P$ với mọi bản rõ
$P$. Nếu $K' = K$ ta có hệ mật khóa đối xứng; nếu $K' \neq K$ và không thể suy ra $K'$ từ
$K$ một cách hiệu quả, ta có hệ mật khóa bất đối xứng (khóa công khai).

\subsection{Khóa mã hóa và nguyên lý Kerckhoffs}

Khóa là thông tin bí mật quyết định phép biến đổi cụ thể của thuật toán. Theo
\textbf{nguyên lý Kerckhoffs} \cite{kerckhoffs1883}, độ an toàn của một hệ mật chỉ được phép
dựa vào bí mật của khóa, không được dựa vào việc giữ kín thuật toán. Hệ quả trực tiếp là
không gian khóa phải đủ lớn để chống tấn công vét cạn và khóa phải được sinh, lưu trữ, phân
phối an toàn. Nguyên lý này sẽ được dùng ở Chương~\ref{chap:vandung} để đánh giá lớp mã hóa
Chaotic của bài báo, vốn có các tham số được công bố công khai.

\section{Các mục tiêu của an toàn thông tin}

An toàn thông tin hướng đến bảo đảm ba thuộc tính cốt lõi thường gọi là bộ ba \textbf{CIA},
cùng với thuộc tính chống chối bỏ \cite{stallings2020}:
\begin{itemize}
  \item \textbf{Tính bí mật} (\tn{Confidentiality}): thông tin chỉ được truy cập bởi những
        người có thẩm quyền. Mã hóa là công cụ chính để đạt được tính bí mật.
  \item \textbf{Tính toàn vẹn} (\tn{Integrity}): thông tin không bị sửa đổi trái phép, hoặc
        nếu bị sửa đổi thì phải phát hiện được. Công cụ thường dùng là hàm băm mật mã, mã xác
        thực thông điệp (MAC) và chữ ký số.
  \item \textbf{Tính sẵn sàng} (\tn{Availability}): hệ thống và dữ liệu luôn sẵn sàng phục
        vụ người dùng hợp pháp khi cần; mối đe dọa điển hình là tấn công từ chối dịch vụ.
  \item \textbf{Tính chống chối bỏ} (\tn{Non-repudiation}): người gửi không thể phủ nhận đã
        gửi và người nhận không thể phủ nhận đã nhận thông tin; công cụ chính là chữ ký số.
\end{itemize}

Bên cạnh bộ ba CIA, trong bài toán truyền ảnh còn có một yêu cầu đặc thù là \textbf{tính
không thể nhận biết} (\tn{undetectability}): đối phương không được biết rằng có một thông
điệp bí mật đang được truyền đi. Đây chính là mục tiêu của kỹ thuật giấu tin trình bày ở
mục~\ref{sec:giautin}.

\section{Các loại thuật toán mật mã}

\subsection{Mã hóa đối xứng}

Mã hóa đối xứng dùng cùng một khóa bí mật cho cả mã hóa và giải mã. Hai bên liên lạc phải
chia sẻ trước khóa này qua một kênh an toàn. Ưu điểm lớn nhất của mã hóa đối xứng là tốc độ
cao, phù hợp để mã hóa khối lượng dữ liệu lớn như hình ảnh hay video \cite{stallings2020}.
Các thuật toán đối xứng chia thành hai nhóm:
\begin{itemize}
  \item \textbf{Mã khối} (\tn{block cipher}): xử lý dữ liệu theo từng khối có kích thước cố
        định, ví dụ DES và 3DES (khối 64 bit), AES (khối 128 bit). Để mã hóa thông điệp dài
        hơn một khối, mã khối được dùng kèm một \textbf{chế độ hoạt động} (\tn{mode of
        operation}) như ECB, CBC, CTR hay GCM \cite{sp80038a}.
  \item \textbf{Mã dòng} (\tn{stream cipher}): sinh ra một dòng khóa (\tn{keystream}) giả
        ngẫu nhiên rồi XOR với bản rõ theo từng byte hoặc từng bit, ví dụ RC4, ChaCha20. Các
        lược đồ mã hóa ảnh dựa trên hệ hỗn loạn cũng thường có cấu trúc của mã dòng.
\end{itemize}

Chế độ hoạt động ảnh hưởng trực tiếp đến độ an toàn khi mã hóa ảnh. Với chế độ ECB, các khối
bản rõ giống nhau cho ra các khối bản mã giống nhau nên đường nét của ảnh vẫn lộ ra trên bản
mã. Chế độ CBC khắc phục điều này bằng cách XOR mỗi khối bản rõ với khối bản mã liền trước
trước khi mã hóa; đây cũng là chế độ mà bài báo được tái hiện lựa chọn cho cả 3DES và AES.

\subsection{Mã hóa bất đối xứng}

Mã hóa bất đối xứng dùng một cặp khóa: khóa công khai để mã hóa (hoặc xác minh chữ ký) và
khóa riêng để giải mã (hoặc ký). Hệ RSA dựa trên độ khó của bài toán phân tích số nguyên lớn
ra thừa số nguyên tố, còn \textbf{mật mã đường cong elliptic} (ECC) dựa trên bài toán logarit
rời rạc trên nhóm điểm của đường cong elliptic. Với cùng mức an toàn, ECC cần khóa ngắn hơn
RSA nhiều lần \cite{katz2020}. Mã hóa bất đối xứng chậm hơn đáng kể so với mã đối xứng nên
trong thực tế thường chỉ dùng để trao đổi khóa phiên và ký số. Bài báo gốc có nhắc đến ECC,
nhưng như sẽ phân tích ở Chương~\ref{chap:baibao}, thành phần ``ECC'' trong bài báo thực chất
chỉ là một mặt nạ giả ngẫu nhiên được \emph{mô phỏng}, không có phép toán đường cong nào.

\subsection{Hàm băm mật mã}

Hàm băm mật mã $H$ ánh xạ đầu vào có độ dài tùy ý thành giá trị băm có độ dài cố định
(ví dụ 256 bit với SHA-256). Một hàm băm mật mã tốt có các tính chất:
\begin{itemize}
  \item \textbf{Một chiều}: biết $h$, không thể tìm được $m$ sao cho $H(m) = h$;
  \item \textbf{Kháng va chạm}: rất khó tìm hai đầu vào $m_1 \neq m_2$ với $H(m_1) = H(m_2)$;
  \item \textbf{Hiệu ứng tuyết lở}: thay đổi một bit đầu vào làm khoảng một nửa số bit đầu ra
        thay đổi.
\end{itemize}
Trong đề tài này, SHA-256 được dùng để \emph{dẫn xuất khóa} một cách tất định từ hạt giống
cấu hình hoặc từ mật khẩu người dùng (mục~\ref{sec:caidat}). Cần phân biệt hàm băm mật mã với
mã kiểm tra dư vòng CRC: CRC chỉ phát hiện lỗi ngẫu nhiên do kênh truyền gây ra, \emph{không}
chống được sửa đổi có chủ đích vì kẻ tấn công có thể tính lại CRC.

\section{Giấu tin trong ảnh số}
\label{sec:giautin}

\subsection{Khái niệm và mô hình}

Giấu tin (\tn{steganography}) là kỹ thuật nhúng một thông điệp bí mật vào một vật mang
(\tn{cover}) như ảnh, âm thanh hay video sao cho sự tồn tại của thông điệp không bị phát
hiện \cite{johnson1998, cheddad2010}. Mô hình kinh điển của giấu tin là ``bài toán người tù''
của Simmons \cite{simmons1984}: hai tù nhân muốn trao đổi kế hoạch vượt ngục qua người cai
ngục; mọi thư từ đều bị đọc, và chỉ cần một dấu hiệu khả nghi là liên lạc bị cắt. Vì vậy
thông điệp phải được giấu trong những lá thư trông hoàn toàn bình thường. Các thành phần của
một hệ giấu tin được minh họa ở \hinh{fig:stego-model}.

\begin{figure}[H]
\centering
\resizebox{\linewidth}{!}{%
\begin{tikzpicture}[node distance=4mm and 6mm, every node/.append style={font=\footnotesize}]
  \node[box] (msg) {Thông điệp\\bí mật};
  \node[box, above=of msg] (cover) {Ảnh phủ\\(\tn{cover})};
  \node[box, below=of msg] (key) {Khóa giấu tin\\(\tn{stego-key})};
  \node[pbox, right=9mm of msg, minimum height=13mm] (emb) {Bộ nhúng\\(\tn{embedding})};
  \node[box, right=of emb] (stego) {Ảnh mang tin\\(\tn{stego})};
  \node[dbox, right=of stego, minimum height=13mm] (ch) {Kênh công khai\\(bị giám sát)};
  \node[pbox, right=of ch, minimum height=13mm] (ext) {Bộ trích xuất\\(\tn{extraction})};
  \node[box, right=of ext] (out) {Thông điệp\\khôi phục};
  \draw[arr] (cover.east) -| ($(emb.north west)+(-3mm,0)$) -- ($(emb.north west)+(0,0)$);
  \draw[arr] (msg) -- (emb);
  \draw[arr] (key.east) -| ($(emb.south west)+(-3mm,0)$) -- ($(emb.south west)+(0,0)$);
  \draw[arr] (emb) -- (stego);
  \draw[arr] (stego) -- (ch);
  \draw[arr] (ch) -- (ext);
  \draw[arr] (ext) -- (out);
  \draw[arr, dashed] (key.south) -- ++(0,-3mm) -| node[lbl, pos=0.25, below] {cùng khóa ở phía nhận} (ext.south);
\end{tikzpicture}}
\caption{Mô hình tổng quát của một hệ giấu tin}
\label{fig:stego-model}
\end{figure}

\subsection{Các yêu cầu đối với một hệ giấu tin}

Một hệ giấu tin trong ảnh được đánh giá theo ba yêu cầu có quan hệ đánh đổi lẫn nhau:
\begin{itemize}
  \item \textbf{Tính vô hình} (\tn{imperceptibility}): ảnh mang tin phải giống ảnh phủ đến
        mức mắt người không phân biệt được, thường đo bằng PSNR và SSIM;
  \item \textbf{Dung lượng} (\tn{capacity}): số bit có thể nhúng trên mỗi điểm ảnh; tăng dung
        lượng thường làm giảm tính vô hình;
  \item \textbf{Độ bền vững} (\tn{robustness}): khả năng giữ được thông điệp khi ảnh bị xử lý
        như nén, lọc nhiễu, cắt xén.
\end{itemize}
Ngoài ra còn yêu cầu \textbf{an toàn trước phân tích giấu tin} (\tn{steganalysis}): các phép
kiểm định thống kê không được phân biệt ảnh mang tin với ảnh tự nhiên.

\subsection{Phân loại kỹ thuật giấu tin trong ảnh}

Theo miền nhúng, kỹ thuật giấu tin trong ảnh được chia thành \cite{cheddad2010}:
\begin{itemize}
  \item \textbf{Miền không gian}: sửa trực tiếp giá trị điểm ảnh. Tiêu biểu là kỹ thuật
        \textbf{LSB} (\tn{Least Significant Bit}) thay các bit thấp nhất của điểm ảnh bằng bit
        thông điệp. LSB đơn giản, dung lượng lớn, nhưng rất mong manh trước nén mất dữ liệu.
  \item \textbf{Miền biến đổi}: nhúng vào hệ số của các phép biến đổi như DCT (nền tảng của
        JPEG) hoặc DWT; bền vững hơn nhưng dung lượng thấp hơn.
  \item \textbf{Giấu tin thích nghi}: chọn vị trí nhúng theo độ phức tạp cục bộ của ảnh (vùng
        có nhiều kết cấu) để giảm khả năng bị phát hiện \cite{holub2014}.
\end{itemize}

\subsection{Phân tích giấu tin}

Phân tích giấu tin là lĩnh vực đối nghịch, nhằm phát hiện sự tồn tại của thông điệp ẩn. Với
LSB, hai phương pháp nổi tiếng là \textbf{tấn công thị giác} (quan sát trực tiếp mặt phẳng bit
thấp nhất) và \textbf{kiểm định $\chi^2$ trên cặp giá trị} (\tn{Pairs of Values}) của Westfeld
và Pfitzmann \cite{westfeld2000}. Phép kiểm định thứ hai khai thác hiện tượng: khi LSB bị thay
bằng bit ngẫu nhiên, tần suất của mỗi cặp giá trị $(2k, 2k+1)$ trong histogram bị san bằng.
Phương pháp RS của Fridrich và cộng sự \cite{fridrich2001} còn ước lượng được độ dài thông
điệp đã nhúng. Chương~\ref{chap:vandung} sẽ áp dụng kiểm định $\chi^2$ lên 8000 ảnh mang tin để
đánh giá khả năng bị phát hiện của lược đồ trong bài báo.

\section{Mật mã học và giấu tin: hai lớp bảo vệ bổ sung cho nhau}

Mật mã học và giấu tin giải quyết hai khía cạnh khác nhau của cùng một bài toán.
\bang{tab:crypto-vs-stego} tóm tắt sự khác biệt giữa hai kỹ thuật.

\begin{table}[H]
\centering
\caption{So sánh mật mã học và giấu tin}
\label{tab:crypto-vs-stego}
\small
\begin{tabularx}{\linewidth}{@{}P{3.4cm}LL@{}}
\toprule
\thead{Tiêu chí} & \thead{Mật mã học} & \thead{Giấu tin}\\
\midrule
Mục tiêu chính & Che giấu \emph{nội dung} thông điệp & Che giấu \emph{sự tồn tại} của thông điệp\\
Dạng dữ liệu truyền & Bản mã trông như nhiễu ngẫu nhiên, dễ gây chú ý & Ảnh tự nhiên, không gây nghi ngờ\\
Khi bị phát hiện & Nội dung vẫn an toàn nếu khóa an toàn & Nội dung bị lộ nếu không được mã hóa\\
Cơ sở an toàn & Độ khó tính toán, không gian khóa & Tính vô hình, khả năng chống phân tích thống kê\\
Điểm yếu & Thu hút sự chú ý của kẻ tấn công & Không tự bảo vệ nội dung\\
\bottomrule
\end{tabularx}
\end{table}

Có thể tóm gọn: \emph{mật mã an toàn nhưng không vô hình, còn giấu tin vô hình nhưng không an
toàn} \cite{raut2026hybrid}. Kết hợp hai kỹ thuật theo trình tự ``mã hóa trước, nhúng sau''
cho phép tận dụng ưu điểm của cả hai. Nếu ảnh mang tin không bị nghi ngờ, kẻ tấn công không
biết có gì để tấn công. Nếu bị phát hiện và trích xuất, dữ liệu thu được vẫn chỉ là bản mã
không có ý nghĩa khi thiếu khóa. Thêm vào đó, bản mã có phân bố bit gần đều nên khi nhúng vào
LSB sẽ hành xử như nhiễu ngẫu nhiên, giúp các độ đo chất lượng ảnh có thể dự đoán được bằng
lý thuyết. Đây chính là động lực của khung lai mật mã -- giấu tin được trình bày trong bài
báo và được tái hiện trong báo cáo này.
```

### Reports/My_reports/Latex/chapters/chuong2.tex

- **Vị trí:** `Reports/My_reports/Latex/chapters/chuong2.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 513  |  **File 14/88**

```
% =====================================================================
\chapter{Tổng quan về bài báo}
\label{chap:baibao}
% =====================================================================

\section{Mô tả bài báo}

Bài báo được chọn làm đề tài là \emph{``\BaiBaoGoc''} của Snehal Dipak Raut, Sunita P. Ugale và
Dinesh M. Chandwadkar, công bố tại hội nghị ICITSC 2025 \cite{raut2026hybrid}. Thông tin chính của
bài báo được tóm tắt trong \bang{tab:paper-info}.

\begin{table}[H]
\centering
\caption{Thông tin bài báo được tái hiện}
\label{tab:paper-info}
\small
\begin{tabularx}{\linewidth}{@{}P{3.6cm}L@{}}
\toprule
\thead{Mục} & \thead{Nội dung}\\
\midrule
Tên bài báo & \BaiBaoGoc\\
Tác giả & S.\,D.~Raut, S.\,P.~Ugale, D.\,M.~Chandwadkar (K.\,K.~Wagh Institute of Engineering Education and Research, Nashik, Ấn Độ)\\
Nơi công bố & ICITSC 2025 (FusionX Global), Tập 2, tr. 175--182, SCITEPRESS, 2026\\
DOI & 10.5220/0014598700004852\\
Từ khóa & 3DES, AES, Chaos Encryption, Data Security, LSB Steganography\\
Công cụ cài đặt & MATLAB R2024a\\
Dữ liệu thực nghiệm & Linnaeus 5 -- 8000 ảnh màu $256\times256$, 5 lớp \cite{chaladze2017}\\
\bottomrule
\end{tabularx}
\end{table}

Bài toán mà bài báo hướng đến là \textbf{truyền ảnh an toàn qua mạng không tin cậy}, nơi dữ
liệu có thể bị nghe lén, chặn bắt hoặc sửa đổi (chẳng hạn bởi tấn công người đứng giữa -- MITM).
Các tác giả nhận định rằng chỉ mã hóa thì bản mã trông như nhiễu và dễ thu hút sự chú ý, còn chỉ
giấu tin thì nội dung sẽ lộ ngay khi bị phát hiện. Từ đó bài báo đề xuất một \textbf{khung lai
mật mã -- giấu tin} hai lớp: ảnh bí mật được mã hóa bằng một trong ba thuật toán (\textbf{3DES},
\textbf{AES} hoặc \textbf{mã hóa hỗn loạn kết hợp mặt nạ giả ngẫu nhiên}), sau đó bản mã được
nhúng vào 1--3 bit thấp của một ảnh phủ màu $256\times256$.

Đóng góp chính của bài báo gồm:
\begin{itemize}
  \item Xây dựng ba biến thể của cùng một khung: \textbf{3DES-LSB}, \textbf{AES-LSB} và
        \textbf{Chaotic + PRNG Masking LSB};
  \item Đánh giá trên toàn bộ 8000 ảnh của Linnaeus 5 bằng một bộ độ đo gồm chất lượng thị giác
        (MSE, PSNR, SSIM), độ an toàn thống kê (NPCR, UACI, entropy, hệ số tương quan) và tốc độ
        mã hóa;
  \item Đưa ra khuyến nghị: phương pháp hỗn loạn nhanh hơn khoảng hai bậc độ lớn nên phù hợp
        ứng dụng thời gian thực, còn AES/3DES phù hợp với các hệ thống cần tuân thủ chuẩn mật mã.
\end{itemize}

\section{Vấn đề và giải pháp liên quan đến bài toán}

\subsection{Kiến thức cơ sở}

\subsubsection{DES và Triple DES (3DES)}

DES (\tn{Data Encryption Standard}) là mã khối cấu trúc Feistel 16 vòng, khối 64 bit, khóa
56 bit hiệu dụng (64 bit kể cả 8 bit chẵn lẻ). Với sức mạnh tính toán hiện nay, khóa 56 bit
có thể bị vét cạn nên DES không còn an toàn. \textbf{Triple DES} (3DES, hay TDEA) kéo dài tuổi
thọ của DES bằng cách áp dụng DES ba lần theo trình tự \textbf{mã hóa -- giải mã -- mã hóa}
(EDE) với ba khóa con $K_1, K_2, K_3$ \cite{sp80067}:
\begin{equation}
  C = E_{K_3}\Bigl(D_{K_2}\bigl(E_{K_1}(P)\bigr)\Bigr), \qquad
  P = D_{K_1}\Bigl(E_{K_2}\bigl(D_{K_3}(C)\bigr)\Bigr).
  \label{eq:3des}
\end{equation}
Với ba khóa độc lập (khóa 192 bit, tức 168 bit hiệu dụng), do tấn công gặp nhau ở giữa
(\tn{meet-in-the-middle}) nên độ an toàn thực tế của 3DES chỉ khoảng 112 bit. Thiết kế EDE còn
bảo đảm tương thích ngược: khi $K_1 = K_2 = K_3$, 3DES suy biến thành DES đơn. Vì kích thước khối
chỉ 64 bit, 3DES dễ bị tấn công va chạm khi mã hóa lượng dữ liệu lớn với cùng một khóa
(tấn công Sweet32 \cite{bhargavan2016}). NIST đã không cho phép dùng 3DES để mã hóa dữ liệu mới
sau năm 2023 \cite{sp800131a}.

\begin{figure}[H]
\centering
\begin{tikzpicture}[node distance=7mm]
  \node (p) {$P$ (64 bit)};
  \node[pbox, right=of p] (e1) {$E_{K_1}$\\DES};
  \node[pbox, right=of e1] (d2) {$D_{K_2}$\\DES$^{-1}$};
  \node[pbox, right=of d2] (e3) {$E_{K_3}$\\DES};
  \node[right=of e3] (c) {$C$ (64 bit)};
  \draw[arr] (p) -- (e1); \draw[arr] (e1) -- (d2); \draw[arr] (d2) -- (e3); \draw[arr] (e3) -- (c);
  \node[lbl, below=2mm of d2] {Khóa 192 bit $= K_1 \,\|\, K_2 \,\|\, K_3$ (mỗi khóa 64 bit gồm 56 bit hiệu dụng)};
\end{tikzpicture}
\caption{Cấu trúc mã hóa 3DES theo trình tự EDE}
\label{fig:3des}
\end{figure}

\subsubsection{Chuẩn mã hóa nâng cao AES}

AES (\tn{Advanced Encryption Standard}) được NIST chuẩn hóa năm 2001 để thay thế DES
\cite{fips197, daemen2002}. AES là mạng thay thế -- hoán vị (SPN) làm việc trên khối 128 bit được
biểu diễn thành ma trận trạng thái $4\times4$ byte. Với khóa 128, 192 và 256 bit, số vòng tương ứng
là 10, 12 và 14. Mỗi vòng (trừ vòng cuối không có MixColumns) gồm bốn phép biến đổi:
\begin{itemize}
  \item \textbf{SubBytes}: thay thế từng byte qua hộp S-box phi tuyến xây dựng từ phép nghịch đảo
        trong trường hữu hạn $\mathrm{GF}(2^8)$ kết hợp biến đổi affine, tạo tính \emph{hỗn loạn}
        (\tn{confusion});
  \item \textbf{ShiftRows}: dịch vòng hàng $i$ của ma trận trạng thái sang trái $i$ byte;
  \item \textbf{MixColumns}: nhân mỗi cột với một ma trận cố định trên $\mathrm{GF}(2^8)$, tạo tính
        \emph{khuếch tán} (\tn{diffusion});
  \item \textbf{AddRoundKey}: XOR trạng thái với khóa vòng sinh ra từ thuật toán mở rộng khóa.
\end{itemize}
Đến nay chưa có tấn công thực tế nào làm suy yếu đáng kể AES khi được dùng đúng cách. Các CPU
hiện đại còn có tập lệnh phần cứng AES-NI giúp AES đạt tốc độ rất cao.

\subsubsection{Chế độ CBC và đệm PKCS\#7}

Cả 3DES và AES trong bài báo đều chạy ở \textbf{chế độ CBC} (\tn{Cipher Block Chaining})
\cite{sp80038a}. Bản rõ được chia thành các khối $P_1, \dots, P_n$; mỗi khối được XOR với khối
bản mã trước đó rồi mới đưa vào hàm mã hóa, với khối đầu tiên dùng vectơ khởi tạo IV:
\begin{equation}
  C_0 = \mathit{IV}, \qquad C_i = E_K\left(P_i \xor C_{i-1}\right), \qquad
  P_i = D_K(C_i) \xor C_{i-1}, \quad i = 1, \dots, n.
  \label{eq:cbc}
\end{equation}
Từ \pt{eq:cbc} có thể rút ra hai tính chất sẽ được kiểm chứng ở Chương~\ref{chap:vandung}:
\begin{itemize}
  \item \textbf{Lan truyền khi mã hóa}: thay đổi một bit ở khối $P_i$ làm thay đổi toàn bộ các
        khối $C_i, C_{i+1}, \dots, C_n$, nhưng không ảnh hưởng các khối đứng trước $C_i$;
  \item \textbf{Lan truyền lỗi khi giải mã}: một bit lỗi trong $C_i$ làm hỏng hoàn toàn khối
        $P_i$ và đảo đúng một bit tương ứng trong $P_{i+1}$; các khối khác không bị ảnh hưởng.
\end{itemize}

\begin{figure}[H]
\centering
\begin{tikzpicture}[x=3.4cm, y=1cm]
  \foreach \i/\x in {1/1, 2/2, 3/3}{
    \node (p\i) at (\x, 2.2) {$P_{\i}$};
    \node[xorn] (x\i) at (\x, 1.3) {$\oplus$};
    \node[pbox, minimum width=16mm] (e\i) at (\x, 0.2) {$E_K$};
    \node (c\i) at (\x, -0.9) {$C_{\i}$};
    \draw[arr] (p\i) -- (x\i);
    \draw[arr] (x\i) -- (e\i);
    \draw[arr] (e\i) -- (c\i);
  }
  \node (iv) at (0.2, 1.3) {$\mathit{IV}$};
  \draw[arr] (iv) -- (x1);
  \draw[arr] ($(e1.south)+(0,-0.35)$) -| ++(0.5,0) |- (x2);
  \draw[arr] ($(e2.south)+(0,-0.35)$) -| ++(0.5,0) |- (x3);
\end{tikzpicture}
\caption{Mã hóa ở chế độ CBC}
\label{fig:cbc}
\end{figure}

Vì mã khối chỉ xử lý dữ liệu có độ dài là bội số của kích thước khối $b$ ($b=8$ byte với 3DES,
$b=16$ byte với AES), bản rõ phải được \textbf{đệm} (\tn{padding}). Chuẩn PKCS\#7
\cite{rfc5652} thêm $n = b - (|M| \bmod b)$ byte, mỗi byte có giá trị bằng $n$
($1 \le n \le b$). Ví dụ, với $b = 8$ và bản rõ dài 5 byte thì cần thêm 3 byte
\code{03 03 03}; nếu bản rõ đã đủ bội số của $b$ thì vẫn thêm nguyên một khối gồm $b$ byte
giá trị $b$. Khi giải mã, nếu byte cuối không tạo thành chuỗi đệm hợp lệ thì phép gỡ đệm báo
lỗi. Tính chất này khiến việc giải mã bằng sai khóa gần như luôn bị phát hiện, vì khối cuối
giải mã ra dữ liệu rác. Ảnh $156\times156$ (\num{24336} byte) sau khi đệm thành \num{24344}
byte với 3DES và \num{24352} byte với AES.

\subsubsection{Hệ hỗn loạn và ánh xạ Logistic}

Hệ hỗn loạn (\tn{chaotic system}) là hệ động lực tất định nhưng có hành vi trông như ngẫu nhiên
và \textbf{cực kỳ nhạy cảm với điều kiện đầu}. Tính chất này giống các yêu cầu hỗn loạn và khuếch
tán của Shannon \cite{shannon1949}, nên hệ hỗn loạn được dùng rộng rãi để thiết kế mã hóa ảnh
\cite{kocarev2001}. Ánh xạ \textbf{Logistic} là một trong những hệ hỗn loạn đơn giản nhất
\cite{may1976}:
\begin{equation}
  x_{n+1} = r \cdot x_n \cdot (1 - x_n), \qquad x_n \in (0, 1),\; r \in (0, 4].
  \label{eq:logistic}
\end{equation}
Khi $r$ tăng từ khoảng $3$ trở lên, hệ trải qua chuỗi rẽ nhánh nhân đôi chu kỳ và bước vào miền
hỗn loạn khi $r \gtrsim 3.57$ (\hinh{fig:logistic}a). Bài báo chọn $x_0 = 0.785398$ và
$r = 3.999$, sát giá trị $4$ để chuỗi phân bố trên gần như toàn bộ khoảng $(0,1)$.
\hinh{fig:logistic}b cho thấy hai quỹ đạo xuất phát từ $x_0$ và $x_0 + 10^{-10}$ trùng nhau ở
khoảng 30 bước đầu rồi tách rời hoàn toàn.

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{logistic_map}
\caption{Ánh xạ Logistic: (a) giản đồ rẽ nhánh theo $r$; (b) độ nhạy với điều kiện đầu}
\label{fig:logistic}
\end{figure}

Tuy vậy, cần lưu ý rằng ``hỗn loạn'' không đồng nghĩa với ``an toàn mật mã''. Alvarez và Li
\cite{alvarez2006} chỉ ra nhiều lược đồ mã hóa hỗn loạn bị phá vì không gian khóa nhỏ, phân bố
chuỗi không đều hoặc dùng lại dòng khóa. Đây là cơ sở để đánh giá lớp mã hóa hỗn loạn của bài
báo ở mục~\ref{sec:antoan-morong}.

\subsubsection{Toán tử XOR và mã dòng}

Phép XOR ($\xor$) có các tính chất giao hoán, kết hợp, $A \xor 0 = A$ và tự nghịch đảo
$A \xor A = 0$. Do đó nếu $C = P \xor K$ thì $P = C \xor K$, tức cùng một phép toán được dùng cho
cả mã hóa và giải mã. Khi dòng khóa $K$ thật sự ngẫu nhiên, dài bằng bản rõ và \emph{chỉ dùng một
lần}, ta có sổ mật mã dùng một lần (\tn{one-time pad}), an toàn tuyệt đối theo Shannon
\cite{shannon1949}. Ngược lại, nếu cùng một dòng khóa được dùng cho hai bản rõ $P_1, P_2$ thì:
\begin{equation}
  C_1 \xor C_2 = (P_1 \xor K) \xor (P_2 \xor K) = P_1 \xor P_2,
  \label{eq:twotime}
\end{equation}
nghĩa là dòng khóa bị triệt tiêu và cấu trúc của hai bản rõ lộ ra. Hơn nữa, chỉ cần biết một
cặp $(P_1, C_1)$ là kẻ tấn công khôi phục được $K = P_1 \xor C_1$ \cite{katz2020}.

\subsubsection{Giấu tin LSB đa bit}

Với điểm ảnh 8 bit có giá trị $c$, kỹ thuật \textbf{$k$-LSB} thay $k$ bit thấp nhất của $c$ bằng
một nhóm $k$ bit thông điệp có giá trị $m \in \{0, \dots, 2^k - 1\}$:
\begin{equation}
  s = c - (c \bmod 2^k) + m, \qquad |s - c| \le 2^k - 1.
  \label{eq:klsb}
\end{equation}
Mỗi kênh màu R, G, B được dùng như một ``điểm'' nhúng độc lập nên ảnh màu $H \times W$ có dung
lượng $3HWk$ bit. \hinh{fig:lsb-example} minh họa nhúng 1 bit và 3 bit vào một giá trị kênh màu.

\begin{figure}[H]
\centering
\begin{tikzpicture}[
  bit/.style={draw, minimum width=6mm, minimum height=6mm, font=\ttfamily\small, inner sep=0pt},
  hb/.style={bit, fill=orange!25}]
  \node[anchor=east] at (-0.2, 0) {$c = 154$:};
  \foreach \b [count=\i] in {1,0,0,1,1,0,1,0}{ \node[bit] at (\i*0.6, 0) {\b}; }
  \node[anchor=east] at (-0.2, -1) {1-LSB, $m=1$:};
  \foreach \b [count=\i] in {1,0,0,1,1,0,1}{ \node[bit] at (\i*0.6, -1) {\b}; }
  \node[hb] at (4.8, -1) {1};
  \node[anchor=west] at (5.4, -1) {$s = 155,\ |s-c| = 1$};
  \node[anchor=east] at (-0.2, -2) {3-LSB, $m=5$:};
  \foreach \b [count=\i] in {1,0,0,1,1}{ \node[bit] at (\i*0.6, -2) {\b}; }
  \foreach \b [count=\i] in {1,0,1}{ \node[hb] at (3.0+\i*0.6, -2) {\b}; }
  \node[anchor=west] at (5.4, -2) {$s = 157,\ |s-c| = 3 \le 7$};
\end{tikzpicture}
\caption{Ví dụ nhúng 1-LSB và 3-LSB vào một giá trị kênh màu (ô tô màu là bit thông điệp)}
\label{fig:lsb-example}
\end{figure}

Khi bit thông điệp là ngẫu nhiên đều và độc lập với ảnh phủ (đúng với bản mã tốt), $k$ bit thấp
của $c$ và $m$ đều phân bố đều trên $\{0,\dots,L-1\}$ với $L = 2^k$. Sai số bình phương kỳ vọng
tại mỗi kênh khi đó bằng:
\begin{equation}
  \mathbb{E}\bigl[(s-c)^2\bigr] = 2\,\mathrm{Var}(U_L) = \frac{L^2 - 1}{6}
  = \begin{cases} 0.5 & k = 1,\\ 2.5 & k = 2,\\ 10.5 & k = 3. \end{cases}
  \label{eq:lsb-mse}
\end{equation}
Công thức \pt{eq:lsb-mse} là chìa khóa để giải thích các con số MSE và PSNR trong bài báo:
nhúng 1-LSB lấp đầy toàn bộ ảnh cho $\mathrm{MSE} \approx 0.5$, tương ứng
$\mathrm{PSNR} = 10\log_{10}(255^2/0.5) \approx \SI{51.14}{dB}$.

\subsection{Tiêu chí đánh giá}
\label{sec:tieuchi}

Bài báo dùng ba nhóm tiêu chí: chất lượng thị giác của ảnh mang tin, độ an toàn thống kê của bản
mã và tốc độ thực thi.

\subsubsection{Sai số bình phương trung bình và PSNR}

Với ảnh phủ $I$ và ảnh mang tin $K$ kích thước $M \times N$ (mỗi điểm ảnh có $c$ kênh):
\begin{equation}
  \mathrm{MSE} = \frac{1}{MNc}\sum_{i,j,ch}\bigl[I(i,j,ch) - K(i,j,ch)\bigr]^2, \qquad
  \mathrm{PSNR} = 10\log_{10}\frac{255^2}{\mathrm{MSE}} \;(\mathrm{dB}).
  \label{eq:mse-psnr}
\end{equation}
MSE càng nhỏ và PSNR càng lớn thì ảnh mang tin càng giống ảnh phủ; PSNR trên khoảng
\SI{40}{dB} thường được coi là không phân biệt được bằng mắt thường. Bài báo ghi mẫu số của MSE
là $M \times N$; tuy nhiên để ra được $\mathrm{MSE} \approx 0.5$ như Bảng~2 của bài báo thì phải
chia cho toàn bộ $M \times N \times 3$ phần tử (giống hàm \code{immse} của MATLAB).

\subsubsection{Chỉ số tương đồng cấu trúc SSIM}

SSIM \cite{wang2004ssim} so sánh độ sáng, độ tương phản và cấu trúc cục bộ của hai ảnh $x, y$:
\begin{equation}
  \mathrm{SSIM}(x,y) = \frac{(2\mu_x\mu_y + C_1)(2\sigma_{xy} + C_2)}
                            {(\mu_x^2 + \mu_y^2 + C_1)(\sigma_x^2 + \sigma_y^2 + C_2)},
  \label{eq:ssim}
\end{equation}
trong đó $\mu$, $\sigma^2$, $\sigma_{xy}$ là trung bình, phương sai và hiệp phương sai tính trên cửa
sổ trượt; $C_1 = (0.01\cdot255)^2$, $C_2 = (0.03\cdot255)^2$. SSIM nằm trong $[-1, 1]$ và bằng 1
khi hai ảnh giống hệt nhau.

\subsubsection{Phân tích histogram}

Histogram biểu diễn tần suất xuất hiện của từng mức xám. Ảnh tự nhiên có histogram nhiều đỉnh,
không đều; một thuật toán mã hóa tốt phải cho histogram bản mã gần như \emph{phẳng}, nhờ đó chống
được tấn công thống kê. Ngược lại, histogram của ảnh mang tin phải gần như trùng với histogram ảnh
phủ để không để lại dấu vết.

\subsubsection{Phân tích vi sai: NPCR và UACI}

NPCR (\tn{Number of Pixels Change Rate}) đo tỷ lệ điểm ảnh khác nhau giữa hai ảnh $I_1, I_2$
kích thước $m\times n$; UACI (\tn{Unified Average Changing Intensity}) đo độ chênh cường độ trung
bình \cite{wu2011npcr}:
\begin{equation}
  \mathrm{NPCR} = \frac{1}{mn}\sum_{i,j} D(i,j)\times100\%, \quad
  D(i,j) = \begin{cases}0 & I_1(i,j) = I_2(i,j)\\ 1 & I_1(i,j) \neq I_2(i,j)\end{cases},
  \label{eq:npcr}
\end{equation}
\begin{equation}
  \mathrm{UACI} = \frac{1}{mn}\sum_{i,j}\frac{|I_1(i,j) - I_2(i,j)|}{255}\times100\%.
  \label{eq:uaci}
\end{equation}
Với hai ảnh ngẫu nhiên đều và độc lập, giá trị kỳ vọng là
$\mathrm{NPCR} = (1 - 2^{-8})\times100\% \approx 99.609\%$ và $\mathrm{UACI} \approx 33.464\%$
\cite{wu2011npcr}. Cần lưu ý: theo định nghĩa chuẩn của phân tích vi sai, $I_1$ và $I_2$ là
\emph{hai bản mã} của hai bản rõ chỉ khác nhau một điểm ảnh. Bài báo lại tính NPCR, UACI giữa
\emph{ảnh bí mật và bản mã của chính nó}; khác biệt này được phân tích ở
mục~\ref{sec:antoan-morong}.

\subsubsection{Entropy thông tin}

Entropy Shannon \cite{shannon1948} đo độ bất định trung bình của một điểm ảnh:
\begin{equation}
  H = -\sum_{i=0}^{L-1} p_i \log_2 p_i \quad (\text{bit}),
  \label{eq:entropy}
\end{equation}
với $L = 256$ mức xám và $p_i$ là xác suất xuất hiện mức $i$. Giá trị tối đa là 8 bit, đạt được
khi phân bố đều; bản mã tốt phải có entropy rất gần 8.

\subsubsection{Hệ số tương quan}

Hệ số tương quan Pearson giữa hai dãy giá trị $x, y$ độ dài $N$:
\begin{equation}
  r_{xy} = \frac{\sum_{i=1}^N (x_i - \bar x)(y_i - \bar y)}
                {\sqrt{\sum_{i=1}^N (x_i - \bar x)^2}\sqrt{\sum_{i=1}^N (y_i - \bar y)^2}}.
  \label{eq:corr}
\end{equation}
Bài báo dùng $r$ giữa ảnh bí mật và bản mã (kỳ vọng $r \approx 0$). Một cách dùng phổ biến khác
là tương quan giữa các cặp \emph{điểm ảnh kề nhau} theo chiều ngang, dọc, chéo: ảnh tự nhiên có
$r$ gần 1, bản mã tốt phải có $r$ gần 0.

\subsubsection{Thời gian mã hóa}

Thời gian mã hóa (\tn{EncTime}) đo chi phí tính toán của bước mã hóa ảnh bí mật; giá trị càng nhỏ
thì thuật toán càng phù hợp cho ứng dụng thời gian thực hoặc thiết bị hạn chế tài nguyên.

\subsection{Kỹ thuật áp dụng trong bài báo}

\subsubsection{Kiến trúc tổng thể}

Khung đề xuất gồm hai lớp nối tiếp (\hinh{fig:paper-arch}). Ở phía gửi, ảnh bí mật xám được
chuyển thành chuỗi byte và mã hóa thành ``ảnh mã hóa'' trông như nhiễu; sau đó bản mã được nhúng
vào các bit LSB của ảnh phủ màu để tạo ảnh mang tin. Ở phía nhận, các bit LSB được trích xuất để
dựng lại bản mã và giải mã bằng đúng khóa để thu lại ảnh bí mật.

\begin{figure}[H]
\centering
\resizebox{\linewidth}{!}{%
\begin{tikzpicture}[every node/.append style={font=\footnotesize}]
  \node[box] (si) {Ảnh bí mật\\(xám)};
  \node[pbox, right=8mm of si] (enc) {Mã hóa\\3DES / AES / Chaotic};
  \node[pbox, right=17mm of enc] (st) {Giấu tin\\LSB (1--3 bit)};
  \node[box, above=7mm of st] (cov) {Ảnh phủ\\RGB $256\times256$};
  \node[pbox, right=22mm of st] (dr) {Trích xuất\\và giải mã};
  \node[box, right=8mm of dr] (rs) {Ảnh bí mật\\khôi phục};
  \draw[arr] (si) -- (enc);
  \draw[arr] (enc) -- node[lbl, above] {bản mã} (st);
  \draw[arr] (cov) -- (st);
  \draw[arr] (st) -- node[lbl, above, pos=0.28] {ảnh stego} (dr);
  \draw[arr] (dr) -- (rs);
  \node[lbl, below=2mm of enc] {khóa $K$};
  \node[lbl, below=2mm of dr] {khóa $K$};
  \coordinate (mid) at ($(st.east)!0.6!(dr.west)$);
  \draw[dashed, gray] ($(mid)+(0,0.9)$) -- ($(mid)+(0,-0.8)$);
  \node[lbl, gray, anchor=south] at ($(mid)+(0,0.9)$) {kênh công khai};
\end{tikzpicture}}
\caption{Sơ đồ khối của hệ mật mã -- giấu tin kết hợp (vẽ lại theo Hình~1 của bài báo
\cite{raut2026hybrid})}
\label{fig:paper-arch}
\end{figure}

\subsubsection{Phương pháp 3DES-LSB}

\begin{enumerate}
  \item Chuyển ảnh bí mật thành chuỗi byte; mã hóa bằng 3DES khóa 192 bit (24 byte), IV 64 bit
        (8 byte), chế độ CBC, trình tự EDE.
  \item Xác định số bit LSB cần dùng trên mỗi kênh màu (1--3 bit) từ kích thước bản mã và số điểm
        ảnh của ảnh phủ.
  \item Chuyển bản mã thành chuỗi bit và nhúng vào các bit LSB của ảnh phủ RGB.
  \item Phía nhận trích các bit LSB, dựng lại bản mã, giải mã bằng cùng khóa và IV.
  \item Định hình lại (\tn{reshape}) dữ liệu giải mã về kích thước ban đầu của ảnh bí mật.
  \item Tính các độ đo chất lượng (MSE, PSNR, SSIM) và an toàn (NPCR, UACI, tương quan, entropy).
\end{enumerate}

\subsubsection{Phương pháp AES-LSB}

Quy trình hoàn toàn tương tự 3DES-LSB, chỉ khác lớp mã hóa: AES-128 với khóa 16 byte, IV 16 byte,
chế độ CBC. Kích thước khối 128 bit khiến bản mã được đệm thành bội số của 16 byte.

\subsubsection{Phương pháp Chaotic + PRNG Masking}

Lớp mã hóa thứ ba là một mã dòng gồm hai mặt nạ cùng độ dài $N$ với chuỗi byte ảnh bí mật $S$
(\hinh{fig:paper-chaotic}):
\begin{itemize}
  \item \textbf{Mặt nạ hỗn loạn}: sinh dãy $\{x_n\}$ theo \pt{eq:logistic} với $x_0 = 0.785398$,
        $r = 3.999$, rồi co giãn về khoảng $0$--$255$;
  \item \textbf{Mặt nạ ``ECC'' mô phỏng}: một dãy byte giả ngẫu nhiên sinh từ một hạt giống
        (\tn{seed}) cố định, được tác giả gọi là mô phỏng dòng khóa ECC.
\end{itemize}
Bản mã được tính bằng hai phép XOR liên tiếp, và giải mã chính là lặp lại đúng phép toán đó:
\begin{equation}
  \mathit{encBytes} = S \xor \mathit{chaosMask} \xor \mathit{eccMask}.
  \label{eq:chaotic}
\end{equation}
Nếu số bit cần nhúng vượt quá dung lượng 3-LSB, ảnh phủ được phóng to trước khi nhúng.

\begin{figure}[H]
\centering
\resizebox{0.92\linewidth}{!}{%
\begin{tikzpicture}[every node/.append style={font=\footnotesize}]
  \node[box] (s) at (0,0) {Ảnh bí mật\\dạng byte $S$};
  \node[xorn] (x1) at (3.6,0) {$\oplus$};
  \node[xorn] (x2) at (8.4,0) {$\oplus$};
  \node[box] (out) at (11.4,0) {Bản mã\\\textit{encBytes}};
  \node[pbox] (cm) at (3.6,2.1) {Sinh mặt nạ hỗn loạn\\Logistic $(x_0,\, r,\, N)$};
  \node[pbox] (em) at (8.4,2.1) {Sinh mặt nạ ``ECC'' (PRNG)\\seed cố định, độ dài $N$};
  \draw[arr] (s) -- (x1);
  \draw[arr] (cm) -- node[lbl, right] {\textit{chaosMask}} (x1);
  \draw[arr] (x1) -- (x2);
  \draw[arr] (em) -- node[lbl, right] {\textit{eccMask}} (x2);
  \draw[arr] (x2) -- (out);
\end{tikzpicture}}
\caption{Lớp mã hóa Chaotic + PRNG Masking (vẽ lại theo Hình~2 của bài báo \cite{raut2026hybrid})}
\label{fig:paper-chaotic}
\end{figure}

\subsubsection{So sánh ba phương pháp}

\bang{tab:paper-table1} tóm tắt các thông số kỹ thuật của ba phương pháp theo Bảng~1 của bài báo.

\begin{table}[H]
\centering
\caption{So sánh ba phương pháp trong bài báo (theo Bảng~1 của \cite{raut2026hybrid})}
\label{tab:paper-table1}
\small
\begin{tabularx}{\linewidth}{@{}P{2.6cm}LLL@{}}
\toprule
\thead{Tiêu chí} & \thead{3DES-LSB} & \thead{AES-LSB} & \thead{Chaotic-LSB}\\
\midrule
Thuật toán & 3DES 192 bit, CBC & AES 128 bit, CBC & Logistic + mặt nạ PRNG\\
Kích thước khối & 64 bit & 128 bit & Không có (mã dòng)\\
Khóa / tham số & Khóa 24 byte + IV 8 byte & Khóa 16 byte + IV 16 byte & $x_0 = 0.785398$, $r = 3.999$, mặt nạ ECC mô phỏng\\
Đệm & Bội số 8 byte & Bội số 16 byte & Không đệm\\
\bottomrule
\end{tabularx}
\end{table}

\subsubsection{Thực nghiệm và kết quả công bố}

Bài báo thực nghiệm trên bộ dữ liệu \textbf{Linnaeus 5} \cite{chaladze2017} gồm 8000 ảnh màu
$256\times256$ thuộc 5 lớp \code{berry}, \code{bird}, \code{dog}, \code{flower}, \code{other}
(mỗi lớp 1200 ảnh huấn luyện và 400 ảnh kiểm tra). Ảnh bí mật là ảnh xám ``coins'' có sẵn trong
MATLAB. Mỗi ảnh của Linnaeus 5 lần lượt làm ảnh phủ; các độ đo được tính trung bình trên toàn bộ
8000 ảnh và trình bày trong \bang{tab:paper-table2}.

\begin{table}[H]
\centering
\caption{Kết quả công bố trong Bảng~2 của bài báo (trung bình trên 8000 ảnh)}
\label{tab:paper-table2}
\small
\begin{tabular}{@{}lrrr@{}}
\toprule
\thead{Độ đo} & \thead{3DES} & \thead{AES} & \thead{Chaotic + PRNG}\\
\midrule
MSE                  & 0.499975 & 0.500006 & 0.499321\\
PSNR (dB)            & 51.15389 & 51.15373 & 51.14436\\
SSIM                 & 0.998495 & 0.998494 & 0.998099\\
EncTime (s)          & 0.003552 & 0.000601 & 3.62E-05\\
NPCR (\%)            & 99.59214 & 99.61924 & 99.63957\\
UACI (\%)            & 30.80843 & 30.81756 & 30.96067\\
Hệ số tương quan     & 0.00032  & $-0.00407$ & $-0.00984$\\
Entropy              & 7.047627 & 7.047762 & 6.952836\\
\bottomrule
\end{tabular}
\end{table}

Từ các kết quả trên, bài báo kết luận: chất lượng thị giác của ba phương pháp gần như như nhau
(PSNR $\approx$ \SI{51.15}{dB}, SSIM $\approx 0.998$); phương pháp hỗn loạn nhanh hơn AES khoảng 17
lần và nhanh hơn 3DES khoảng 98 lần, có NPCR/UACI nhỉnh hơn nhưng entropy thấp hơn (6.95 so với
khoảng 7.05); lựa chọn phương pháp tùy thuộc yêu cầu về tốc độ hay về tuân thủ chuẩn mật mã.

\subsection{Ưu nhược điểm của giải pháp đề xuất}

\subsubsection{Ưu điểm}

\begin{itemize}
  \item \textbf{Bảo vệ hai lớp}: lớp mã hóa bảo vệ nội dung, lớp giấu tin che giấu sự tồn tại của
        thông điệp; ngay cả khi bị trích xuất, dữ liệu vẫn vô nghĩa nếu không có khóa.
  \item \textbf{Chất lượng ảnh mang tin cao}: ở chế độ 1-LSB, PSNR đạt trên \SI{51}{dB}, sai khác
        hoàn toàn không nhận thấy bằng mắt thường.
  \item \textbf{Thiết kế mô-đun}: cùng một khung có thể thay lớp mã hóa (3DES, AES, hỗn loạn) mà
        không ảnh hưởng lớp giấu tin.
  \item \textbf{Thực nghiệm quy mô lớn}: đánh giá trên 8000 ảnh với nhiều độ đo, có so sánh định
        lượng giữa ba thuật toán.
\end{itemize}

\subsubsection{Nhược điểm và các điểm chưa rõ}

Trong quá trình đọc và tái hiện, em nhận thấy bài báo còn một số hạn chế về mặt an toàn và nhiều
chi tiết kỹ thuật không được công bố, khiến việc tái hiện chính xác gặp khó khăn:
\begin{itemize}
  \item \textbf{Thiếu chi tiết cài đặt}: không công bố kích thước ảnh bí mật, giá trị khóa/IV, cách
        lượng tử hóa dãy Logistic về byte, chuẩn đệm, thứ tự trải phẳng điểm ảnh, công thức phóng to
        ảnh phủ và cách bên nhận biết số bit LSB, kích thước ảnh, độ dài bản mã.
  \item \textbf{Mâu thuẫn nội tại}: nếu dùng ảnh ``coins'' $246\times300$ thì bắt buộc phải nhúng
        3-LSB và MSE phải khoảng 10.5 theo \pt{eq:lsb-mse}, trong khi Bảng~2 báo MSE $\approx 0.5$
        (đặc trưng của 1-LSB). Entropy $\approx 7.05$ cũng quá thấp so với một bản mã tốt
        ($\approx 8$), gợi ý rằng entropy được đo trên ảnh mang tin chứ không phải trên bản mã.
  \item \textbf{Lớp ``ECC'' chỉ là mô phỏng}: không có phép toán đường cong elliptic nào; mặt nạ thực
        chất là đầu ra của một bộ sinh số giả ngẫu nhiên với seed cố định.
  \item \textbf{Quản lý khóa yếu}: các tham số $x_0$, $r$ của lớp hỗn loạn được công bố công khai,
        trái với nguyên lý Kerckhoffs; dòng khóa không phụ thuộc vào ảnh nên bị dùng lại cho mọi ảnh.
  \item \textbf{Giấu tin không bền vững}: kỹ thuật LSB thay thế bị phá hủy hoàn toàn khi ảnh bị
        nén JPEG hoặc thêm nhiễu, và dễ bị phát hiện bởi phân tích thống kê. Bài báo không đánh giá
        các khía cạnh này.
  \item \textbf{Không có cơ chế toàn vẹn}: chế độ CBC không xác thực bản mã, nên một ảnh mang tin bị
        sửa đổi vẫn có thể được giải mã ra dữ liệu sai mà không có cảnh báo.
\end{itemize}

Các điểm chưa rõ nói trên được giải quyết bằng mười quyết định thiết kế trình bày ở
mục~\ref{sec:diemmu}. Các hạn chế về an toàn được kiểm chứng bằng thực nghiệm ở
mục~\ref{sec:antoan-morong}.
```

### Reports/My_reports/Latex/chapters/chuong3.tex

- **Vị trí:** `Reports/My_reports/Latex/chapters/chuong3.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 518  |  **File 15/88**

```
% =====================================================================
\chapter{Vận dụng kỹ thuật trong báo cáo môn học}
\label{chap:vandung}
% =====================================================================

Để kiểm chứng các kết luận của bài báo, em đã cài đặt lại toàn bộ khung lai mật mã -- giấu tin
bằng ngôn ngữ Python thay cho MATLAB R2024a mà các tác giả sử dụng. Sản phẩm gồm ba phần: một
thư viện lõi (mã hóa, giấu tin, đánh giá), các kịch bản dòng lệnh để tái hiện Hình~4--5 và
Bảng~2 của bài báo, và một ứng dụng desktop chạy ngoại tuyến để trình diễn trực quan. Chương này
trình bày kiến trúc, các quyết định thiết kế, cách cài đặt, giao diện, kiểm thử và kết quả thực
nghiệm, kèm theo một số phân tích an toàn mở rộng mà bài báo chưa thực hiện.

\section{Mục tiêu và phạm vi tái hiện}

Các mục tiêu cụ thể của phần vận dụng:
\begin{enumerate}
  \item Cài đặt đúng ba lớp mã hóa (3DES-CBC, AES-128-CBC, Chaotic + PRNG) và lớp giấu tin LSB
        đa bit theo mô tả của bài báo, bảo đảm khôi phục ảnh bí mật \emph{chính xác từng bit}
        ($\mathrm{MSE} = 0$).
  \item Làm rõ và xử lý nhất quán các chi tiết bài báo không công bố hoặc mô tả mâu thuẫn.
  \item Tái hiện Hình~4, Hình~5 (một cặp ảnh mẫu) và Bảng~2 (8000 ảnh Linnaeus 5) của bài báo,
        đối chiếu định lượng với số liệu gốc.
  \item Đánh giá thêm các khía cạnh an toàn mà bài báo chưa đề cập: độ nhạy khóa, phân tích vi
        sai đúng định nghĩa, tấn công biết bản rõ, khả năng chống chỉnh sửa và khả năng bị phát hiện.
  \item Xây dựng ứng dụng desktop trực quan, đóng gói thành tệp thực thi chạy độc lập trên
        Windows.
\end{enumerate}

\section{Kiến trúc và luồng xử lý hệ thống}

\subsection{Công nghệ sử dụng}

Hệ thống được viết bằng Python 3.12 và chỉ dùng các thư viện mã nguồn mở phổ biến
(\bang{tab:tech}). Toàn bộ tham số thuật toán được tập trung trong một tệp cấu hình YAML duy nhất
(\path{configs/default.yaml}), không có giá trị nào được viết cứng trong mã nguồn.

\begin{table}[H]
\centering
\caption{Công nghệ và thư viện sử dụng}
\label{tab:tech}
\small
\begin{tabularx}{\linewidth}{@{}P{3.4cm}P{1.9cm}L@{}}
\toprule
\thead{Thư viện} & \thead{Phiên bản} & \thead{Vai trò}\\
\midrule
Python & 3.12.8 & Ngôn ngữ cài đặt (môi trường ảo \code{.venv})\\
PyCryptodome \cite{pycryptodome} & 3.24.1 & Mã khối DES3, AES chế độ CBC; đệm PKCS\#7\\
NumPy \cite{harris2020numpy} & 2.2.6 & Biểu diễn ảnh, thao tác bit vectơ hóa, sinh số giả ngẫu nhiên PCG64\\
Numba \cite{lam2015numba} & 0.68.1 & Biên dịch JIT vòng lặp ánh xạ Logistic sang mã máy\\
OpenCV \cite{bradski2000} & 4.14.0 & Đọc/ghi ảnh, phóng to ảnh phủ (nội suy bicubic), nén JPEG thử nghiệm\\
scikit-image \cite{vanderwalt2014} & 0.26.0 & SSIM cửa sổ Gauss; ảnh mẫu \code{coins}\\
SciPy, pandas & 1.18.1, 2.3.3 & Thống kê, kiểm định $\chi^2$; tổng hợp kết quả benchmark ra CSV\\
Matplotlib & 3.11.2 & Vẽ histogram và biểu đồ (giao diện OOP, không dùng \code{pyplot} trong GUI)\\
Tkinter/ttk, Pillow & 8.6, 13.0.0 & Giao diện desktop; hiển thị ảnh\\
pytest & 8.4.2 & Kiểm thử tự động (347 ca kiểm thử)\\
PyInstaller & 6.22.3 & Đóng gói ứng dụng thành tệp \code{.exe}\\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Kiến trúc phân lớp}

Mã nguồn được tổ chức thành các gói độc lập theo trách nhiệm (\hinh{fig:architecture}). Tầng mã
hóa áp dụng \textbf{mẫu thiết kế Strategy}: lớp trừu tượng \code{BaseCipher} quy định giao diện
chung \code{encrypt(bytes) -> bytes} và \code{decrypt(bytes) -> bytes}, ba lớp con
\code{DES3Cipher}, \code{AESCipher}, \code{ChaoticCipher} cài đặt cụ thể, và hàm
\code{create\_cipher} khởi tạo thuật toán theo tên. Nhờ đó tầng giấu tin, tầng đánh giá và giao
diện chỉ phụ thuộc vào giao diện chung; việc thêm một thuật toán mới không phải sửa các tầng khác.

\begin{figure}[H]
\centering
\begin{adjustbox}{max width=\linewidth}
\begin{tikzpicture}[
  layer/.style={draw, rounded corners=3pt, fill=codebg, inner sep=4pt},
  mod/.style={box, text width=34mm, minimum height=11mm, font=\footnotesize},
  core/.style={box, text width=42mm, minimum height=16mm, font=\footnotesize},
  wide/.style={box, text width=144mm, minimum height=8mm, font=\footnotesize}]
  % tầng trình diễn: GUI và kịch bản dòng lệnh
  \node[mod, fill=tblhead] (app) {\code{app.py}\\GUI Tkinter (4 tab)};
  \node[mod, fill=tblhead, right=3.5mm of app]  (ctrl) {\code{ui/controller.py}\\nghiệp vụ của GUI};
  \node[mod, fill=tblhead, right=3.5mm of ctrl] (cli1) {\code{run\_single.py}\\Hình 4--5};
  \node[mod, fill=tblhead, right=3.5mm of cli1] (cli2) {\code{run\_benchmark.py}\\Bảng 2, CSV};
  % pipeline
  \node[wide, below=8mm of $(ctrl.south)!0.5!(cli1.south)$] (pipe)
      {\code{pipeline.py}: \code{hide()}, \code{reveal()}, \code{run\_pipeline()} --- mã hóa (đo thời gian)
       $\rightarrow$ nhúng $\rightarrow$ trích $\rightarrow$ giải mã $\rightarrow$ tính độ đo};
  % lõi
  \node[core, below=8mm of pipe] (stego) {\code{stego/lsb.py}\\header 16 byte\\nhúng/trích $k$-LSB};
  \node[core, left=4mm of stego] (crypto) {\code{crypto/}\\\code{BaseCipher} (Strategy)\\DES3, AES, Chaotic};
  \node[core, right=4mm of stego] (metrics) {\code{metrics/}\\\code{visual.py}, \code{security.py}\\MSE, PSNR, NPCR, \ldots};
  \node[wide, fill=white, below=8mm of stego] (cfg)
      {\code{config.py} + \code{default.yaml}: $x_0$, $r$, seed khóa, độ dài khóa/IV, kích thước ảnh phủ, số LSB tối đa};
  \begin{scope}[on background layer]
    \node[layer, fit=(app)(cli2)] {};
    \node[layer, fit=(crypto)(metrics)] {};
  \end{scope}
  \foreach \n in {app, ctrl, cli1, cli2}{ \draw[arr] (\n.south) -- (\n.south |- pipe.north); }
  \foreach \n in {crypto, stego, metrics}{
    \draw[arr] (\n.north |- pipe.south) -- (\n.north);
    \draw[arr, dashed] (\n.south |- cfg.north) -- (\n.south); }
\end{tikzpicture}
\end{adjustbox}
\caption{Kiến trúc phân lớp của hệ thống tái hiện}
\label{fig:architecture}
\end{figure}

\subsection{Luồng xử lý phía gửi và phía nhận}

\hinh{fig:flow} mô tả luồng dữ liệu hoàn chỉnh. Điểm khác biệt quan trọng so với bài báo là phía
nhận \textbf{chỉ cần ảnh mang tin và khóa}: mọi siêu dữ liệu cần thiết (số bit LSB, kích thước ảnh
bí mật, độ dài bản mã) được đọc từ một header 16 byte nhúng sẵn trong ảnh.

\begin{figure}[H]
\centering
\begin{tikzpicture}[node distance=5mm and 7mm, every node/.style={font=\footnotesize}]
  \node[box] (s) {Ảnh bí mật\\$H_s\times W_s$, uint8};
  \node[pbox, right=of s] (b) {\code{tobytes()}\\(thứ tự hàng)};
  \node[pbox, right=of b] (e) {\code{cipher.encrypt}\\(đo EncTime)};
  \node[pbox, right=of e] (h) {Header 16 B\\+ bản mã};
  \node[pbox, right=of h] (em) {\code{lsb.embed}\\$k$-LSB};
  \node[box, above=of em] (c) {Ảnh phủ RGB\\$256\times256$};
  \node[box, below=8mm of em] (st) {Ảnh stego\\(.png)};
  \node[pbox, left=of st] (ex) {\code{lsb.extract}\\đọc header};
  \node[pbox, left=of ex] (d) {\code{cipher.decrypt}\\gỡ đệm};
  \node[pbox, left=of d] (r) {reshape\\$(H_s, W_s)$};
  \node[box, left=of r] (rec) {Ảnh khôi phục\\MSE $=0$};
  \draw[arr] (s) -- (b); \draw[arr] (b) -- (e); \draw[arr] (e) -- (h); \draw[arr] (h) -- (em);
  \draw[arr] (c) -- (em); \draw[arr] (em) -- (st); \draw[arr] (st) -- (ex);
  \draw[arr] (ex) -- (d); \draw[arr] (d) -- (r); \draw[arr] (r) -- (rec);
  \node[lbl, above=1mm of b, xshift=8mm] {\textbf{Phía gửi}};
  \node[lbl, below=1mm of d, xshift=8mm] {\textbf{Phía nhận}};
\end{tikzpicture}
\caption{Luồng xử lý gửi -- nhận của hệ thống}
\label{fig:flow}
\end{figure}

\subsection{Cấu trúc mã nguồn}

\begin{lstlisting}[style=plain, caption={Cấu trúc thư mục mã nguồn}, label={lst:tree}]
SOURCES/
|-- app.py                      # diem vao ung dung desktop
|-- configs/default.yaml        # nguon tham so duy nhat
|-- src/
|   |-- config.py               # doc YAML, chuan hoa duong dan
|   |-- pipeline.py             # hide / reveal / run_pipeline
|   |-- crypto/  base.py, des3_cipher.py, aes_cipher.py, chaotic_cipher.py
|   |-- stego/   lsb.py         # header 16 byte + nhung/trich k-LSB
|   |-- metrics/ visual.py, security.py
|   `-- ui/      app_window.py, controller.py, worker.py, plots.py, tabs/...
|-- scripts/     run_single.py, run_benchmark.py
|-- tests/       test_crypto.py, test_lsb.py, test_metrics.py,
|                test_pipeline.py, test_ui_controller.py
|-- packaging/ct204_app.spec    # cau hinh PyInstaller
`-- results/     benchmark_results.csv, benchmark_summary_table2.csv, single/
\end{lstlisting}

\section{Giải quyết các điểm mù kỹ thuật của bài báo}
\label{sec:diemmu}

Bài báo không công bố mã nguồn và bỏ ngỏ nhiều chi tiết. Em đã liệt kê mười ``điểm mù''
(ký hiệu BM-01 đến BM-10). Với mỗi điểm mù, em so sánh các phương án và chọn một phương án duy
nhất có lý do rõ ràng (\bang{tab:bm}). Mục này trình bày chi tiết ba quyết định ảnh hưởng nhiều
nhất đến việc đối chiếu kết quả.

{\small
\begin{longtable}{@{}P{1.3cm}P{5.6cm}P{8.1cm}@{}}
\caption{Mười điểm mù kỹ thuật và quyết định thiết kế đã chọn}
\label{tab:bm}\\
\toprule
\thead{Mã} & \thead{Điểm mù trong bài báo} & \thead{Quyết định thiết kế}\\
\midrule
\endfirsthead
\toprule
\thead{Mã} & \thead{Điểm mù trong bài báo} & \thead{Quyết định thiết kế}\\
\midrule
\endhead
\bottomrule
\endfoot
BM-01 & Không công bố kích thước ảnh ``coins''; mâu thuẫn giữa Hình~5 (3-LSB) và MSE $\approx 0.5$ ở Bảng~2 (1-LSB)
      & Ảnh mẫu chuẩn hóa về $246\times300$ (đúng \code{coins.png} của MATLAB) để tái hiện Hình~4--5; hỗ trợ tham số \code{--secret-size 156 156} để tái hiện Bảng~2 ở chế độ 1-LSB\\
BM-02 & Thứ tự trải phẳng byte (MATLAB theo cột, NumPy theo hàng)
      & Thống nhất thứ tự hàng (C-contiguous), kênh màu xen kẽ RGB $(H, W, 3)$ ở mọi bước\\
BM-03 & Không công bố khóa, IV, seed; không rõ dùng một khóa hay khóa riêng cho mỗi ảnh
      & Dẫn xuất tất định có phân tách miền: $\mathrm{SHA\text{-}256}(\text{seed}:\text{nhãn})$ làm hạt giống PRNG; mặc định khóa cố định, có tùy chọn \code{--vary-key-per-image}\\
BM-04 & Không nêu cách đưa $x_n \in (0,1)$ về byte; ``ECC'' không có đường cong elliptic
      & $\mathit{chaosMask}[n] = \min(\lfloor 256\,x_{n+1} \rfloor, 255)$ lấy từ $x_1$; mặt nạ ECC $=$ PCG64(\code{ecc\_seed}) sinh byte đều\\
BM-05 & Không nêu chuẩn đệm; bản mã sau đệm dài hơn $H_s W_s$ nên không reshape được
      & Đệm PKCS\#7, nhúng \emph{toàn bộ} bản mã; chỉ cắt $H_s W_s$ byte đầu khi hiển thị ảnh mã hóa và tính NPCR/UACI\\
BM-06 & Không có cơ chế truyền siêu dữ liệu sang phía nhận
      & Header nhị phân 16 byte (magic \code{HCST}, phiên bản, $k$, $H_s$, $W_s$, độ dài bản mã, CRC-16) nhúng ở 1-LSB của 128 giá trị kênh đầu tiên\\
BM-07 & Không nêu công thức phóng to ảnh phủ và ảnh đối chiếu khi tính MSE
      & Tăng $k$ từ 1 đến 3 trước; nếu vẫn thiếu thì phóng to đẳng hướng tối thiểu bằng nội suy bicubic; MSE tính giữa ảnh phủ \emph{đã dùng} và ảnh stego\\
BM-08 & Mâu thuẫn đối tượng đo entropy, NPCR, UACI, tương quan (bản mã hay ảnh stego)
      & Tính song song hai nhóm độ đo: \code{*\_enc} (ảnh bí mật -- bản mã) và \code{*\_stego} (ảnh phủ -- ảnh stego)\\
BM-09 & Mẫu số MSE ghi $M\times N$ cho ảnh màu; không nêu cửa sổ SSIM; hai cách hiểu về tương quan
      & MSE chia cho $H\times W\times3$; SSIM cửa sổ Gauss $11\times11$, $\sigma = 1.5$ (chuẩn Wang 2004, giống MATLAB); cài cả tương quan chéo và tương quan điểm ảnh kề\\
BM-10 & Cách vẽ histogram ảnh màu; phạm vi đo EncTime của Chaotic
      & Histogram 256 mức gộp phẳng cả 3 kênh (giống \code{img(:)} của MATLAB); Chaotic mặc định sinh lại mặt nạ mỗi lần, có chế độ ``cache mặt nạ'' để đo riêng phép XOR\\
\end{longtable}}

\paragraph{BM-01 -- Nghịch lý dung lượng 1-LSB và 3-LSB.}
Histogram bản mã ở Hình~5 của bài báo cao đều khoảng 288 điểm ảnh mỗi mức, tức tổng
$288.28 \times 256 \approx \num{73800}$ byte $= 246\times300$. Điều này chứng tỏ tác giả dùng
\code{coins.png} của MATLAB. Bản mã AES của ảnh này dài \num{73808} byte, vượt dung lượng 3-LSB của
ảnh $256\times256$ là $(3\cdot256^2 - 128)\cdot 3 / 8 = \num{73680}$ byte, nên bắt buộc phải nhúng
3-LSB và phóng to ảnh phủ. Theo \pt{eq:lsb-mse}, MSE khi đó phải xấp xỉ 10.5 chứ không thể là 0.5.
Ngược lại, $\mathrm{MSE} \approx 0.50$ và PSNR $\approx \SI{51.15}{dB}$ ở Bảng~2 là ``hằng số toán
học'' của phép nhúng 1-LSB gần lấp đầy ảnh, tương ứng tải tin khoảng \num{24500} byte, tức ảnh
khoảng $156\times156$. Vì vậy hệ thống hỗ trợ cả hai cấu hình: $246\times300$ để tái hiện
Hình~4--5 và $156\times156$ (\num{24336} byte, lấp $99.09\%$ dung lượng 1-LSB) để tái hiện Bảng~2.

\paragraph{BM-06 -- Header tự mô tả cho phép trích xuất ``mù''.}
Bài báo không cho biết phía nhận làm sao biết được số bit LSB, kích thước ảnh và độ dài bản mã.
Truyền các giá trị này qua kênh phụ thì không thực tế. Còn dùng chuỗi phân cách thì không an
toàn, vì bản mã là dữ liệu ngẫu nhiên nên có thể trùng chuỗi phân cách. Em thiết kế một header
nhị phân cố định 16 byte, luôn nhúng ở 1-LSB nên đọc được trước khi biết $k$. Chi tiết được trình
bày ở mục~\ref{sec:header}.

\paragraph{BM-08 -- Hai nhóm độ đo an toàn.}
Mục 4.4 của bài báo định nghĩa NPCR, UACI, entropy, tương quan giữa ảnh bí mật và bản mã, nhưng
bước 9 của thuật toán AES-LSB lại ghi tính các độ đo này ``cho mỗi ảnh stego''. Kiểm tra số liệu
cho thấy NPCR $\approx 99.6\%$ và tương quan $\approx 0$ chỉ có thể đến từ bản mã, trong khi
entropy $\approx 7.05$ lại giống entropy của một ảnh màu tự nhiên. Vì vậy hệ thống tính và xuất
\emph{cả hai nhóm}, để kết quả ở mục~\ref{sec:ketqua-antoan} có thể giải thích trọn vẹn Bảng~2.

\section{Cài đặt các thành phần chính}
\label{sec:caidat}

\subsection{Sinh khóa tất định có phân tách miền}

Để kết quả tái lập được giữa các lần chạy mà không phải lưu khóa vào ảnh, khóa và IV được dẫn xuất
tất định từ hạt giống \code{key\_seed = 2025} trong tệp cấu hình (\doanma{lst:derive}). Mỗi vai trò
dùng một nhãn riêng (\code{"aes:key"}, \code{"aes:iv"}, \code{"3des:key:0"}, \ldots). Đi qua
SHA-256 bảo đảm các khóa độc lập thống kê với nhau. Nếu khởi tạo PRNG trực tiếp bằng cùng một seed
thì 16 byte đầu của khóa 3DES sẽ trùng khóa AES. Với 3DES, nếu khóa dẫn xuất bị suy biến
($K_1 = K_2$ hoặc $K_2 = K_3$, khiến 3DES thoái hóa thành DES đơn), hệ thống thử nhãn kế tiếp
\code{"3des:key:1"}, \ldots{} cho đến khi được khóa hợp lệ.

\begin{lstlisting}[caption={Hàm dẫn xuất byte tất định có phân tách miền (\code{crypto/base.py})}, label={lst:derive}]
def derive_bytes(seed: int, length: int, label: str) -> bytes:
    digest = hashlib.sha256(f"{seed}:{label}".encode("utf-8")).digest()
    rng = np.random.default_rng(int.from_bytes(digest, "big"))
    return rng.integers(0, 256, size=length, dtype=np.uint8).tobytes()
\end{lstlisting}

Lưu ý rằng cơ chế này phục vụ \emph{tái lập thực nghiệm}, không phải cơ chế quản lý khóa an toàn:
ai biết seed trong tệp cấu hình đều dựng lại được khóa. Ứng dụng desktop vì thế bổ sung chế độ
``mật khẩu tùy chỉnh'', trong đó khóa của cả ba thuật toán được dẫn xuất từ
$\mathrm{SHA\text{-}256}(\code{"ct204-ui:"}\,\|\,\text{thuật toán}\,\|\,\text{mật khẩu})$.

\subsection{Mã hóa 3DES và AES ở chế độ CBC}

Hai lớp \code{DES3Cipher} và \code{AESCipher} có cấu trúc giống nhau (\doanma{lst:des3}): kiểm tra
độ dài khóa/IV ngay khi khởi tạo, tạo \emph{mới} đối tượng CBC cho mỗi lần gọi vì đối tượng CBC của
PyCryptodome có trạng thái và chỉ dùng được một lần, đệm PKCS\#7 khi mã hóa, và kiểm tra độ dài bản
mã là bội số của kích thước khối trước khi giải mã.

\begin{lstlisting}[caption={Lớp mã hóa 3DES-CBC (\code{crypto/des3\_cipher.py}, rút gọn)}, label={lst:des3}]
class DES3Cipher(BaseCipher):
    def __init__(self, key: bytes, iv: bytes) -> None:
        # raises ValueError for degenerate keys (K1 == K2 or K2 == K3)
        adjusted = DES3.adjust_key_parity(bytes(key))
        DES3.new(adjusted, DES3.MODE_CBC, iv=bytes(iv))
        self._key, self._iv = adjusted, bytes(iv)

    def _new(self):  # fresh CBC object per call: CBC objects are single-use
        return DES3.new(self._key, DES3.MODE_CBC, iv=self._iv)

    def encrypt(self, plaintext: bytes) -> bytes:
        return self._new().encrypt(pad(plaintext, 8, style="pkcs7"))

    def decrypt(self, ciphertext: bytes) -> bytes:
        if len(ciphertext) == 0 or len(ciphertext) % 8 != 0:
            raise ValueError("ciphertext length must be a positive multiple of 8")
        return unpad(self._new().decrypt(ciphertext), 8, style="pkcs7")
\end{lstlisting}

\subsection{Mã hóa hỗn loạn Chaotic + PRNG}

Vòng lặp ánh xạ Logistic có tính tuần tự ($x_{n+1}$ phụ thuộc $x_n$) nên không thể vectơ hóa bằng
NumPy. Em dùng Numba \cite{lam2015numba} để biên dịch vòng lặp sang mã máy (\doanma{lst:chaotic}).
Quy tắc lượng tử hóa $\lfloor 256\,x \rfloor$ chia đều khoảng $[0,1)$ thành đúng 256 khoảng con.
Cách \code{uint8(255*x)} của MATLAB (làm tròn) thì làm hai mức biên 0 và 255 chỉ rộng bằng một nửa
các mức khác. Để thời gian biên dịch JIT không bị tính vào EncTime, hàm \code{warmup()} chạy thử
hàm đã biên dịch trên 16 byte trước khi đo.

\begin{lstlisting}[caption={Sinh mặt nạ hỗn loạn và mã hóa XOR (\code{crypto/chaotic\_cipher.py}, rút gọn)}, label={lst:chaotic}]
@numba.njit(cache=True)
def logistic_mask(x0: float, r: float, n: int) -> np.ndarray:
    out = np.empty(n, dtype=np.uint8)
    x = x0
    for i in range(n):
        x = r * x * (1.0 - x)                  # logistic map, starts at x_1
        v = int(np.floor(x * 256.0))
        out[i] = 0 if v < 0 else (255 if v > 255 else v)
    return out

def ecc_mask(ecc_seed: int, n: int) -> np.ndarray:  # "simulated ECC" = seeded PRNG
    return np.random.default_rng(ecc_seed).integers(0, 256, size=n, dtype=np.uint8)

class ChaoticCipher(BaseCipher):
    def _xor(self, data: bytes) -> bytes:
        buf = np.frombuffer(data, dtype=np.uint8)
        mask = logistic_mask(self._x0, self._r, buf.size) ^ ecc_mask(self._ecc_seed, buf.size)
        return (buf ^ mask).tobytes()
    encrypt = decrypt = _xor                     # XOR is its own inverse
\end{lstlisting}

\subsection{Giao thức header 16 byte}
\label{sec:header}

Header được đóng gói bằng mô-đun \code{struct} của Python theo định dạng big-endian
\code{">4sBBHHIH"} (\hinh{fig:header}). Trường CRC-16 bằng 16 bit thấp của CRC-32 tính trên 14 byte đầu. Khi trích
xuất, hệ thống lần lượt kiểm tra magic, CRC, phiên bản, $k$, kích thước ảnh và việc bản mã có vượt
quá dung lượng ảnh hay không. Bất kỳ sai lệch nào cũng dừng quá trình với thông báo lỗi rõ ràng thay
vì giải mã ra dữ liệu rác. Header chỉ chiếm 128 bit, khoảng $0.065\%$ số giá trị kênh của ảnh
$256\times256$.

\begin{figure}[H]
\centering
\begin{bytefield}[bitwidth=0.9cm, bitheight=0.9cm]{16}
  \bitheader{0-15}\\
  \bitbox{4}{\small magic \code{"HCST"}} &
  \bitbox{1}{\scriptsize ver} &
  \bitbox{1}{\small $k$} &
  \bitbox{2}{\small $H_s$} &
  \bitbox{2}{\small $W_s$} &
  \bitbox{4}{\small \code{ciphertext\_len}} &
  \bitbox{2}{\small CRC-16}
\end{bytefield}

\vspace{4mm}
\begin{tikzpicture}[x=0.96cm, y=1cm]
  \draw[fill=orange!25] (0,0) rectangle (1.6,0.7) node[midway, font=\scriptsize, align=center] {Header\\1-LSB};
  \draw[fill=tblhead] (1.6,0) rectangle (11.0,0.7) node[midway, font=\scriptsize] {Bản mã: $8\cdot\mathit{len}$ bit, mỗi giá trị kênh chứa $k$ bit};
  \draw[fill=white] (11.0,0) rectangle (14.4,0.7) node[midway, font=\scriptsize] {Không thay đổi};
  \node[font=\scriptsize, below] at (0,0) {0};
  \node[font=\scriptsize, below] at (1.6,0) {128};
  \node[font=\scriptsize, below] at (11.0,0) {$128 + \lceil 8\,\mathit{len}/k \rceil$};
  \node[font=\scriptsize, below] at (14.4,0) {$3HW$};
  \node[font=\scriptsize, anchor=east] at (-0.1,0.35) {\code{flat}};
\end{tikzpicture}
\caption{Cấu trúc header 16 byte (trên) và bố cục nhúng trên mảng kênh màu trải phẳng (dưới)}
\label{fig:header}
\end{figure}

\subsection{Nhúng và trích xuất LSB vectơ hóa}

Ảnh phủ $(H, W, 3)$ được trải phẳng thành mảng \code{flat} gồm $M = 3HW$ giá trị kênh. Số bit LSB
$k$ được chọn là giá trị nhỏ nhất trong $\{1, 2, 3\}$ thỏa $8\cdot\mathit{len} \le (M - 128)\,k$.
Nếu ngay cả $k = 3$ cũng không đủ, ảnh phủ được phóng to đẳng hướng với hệ số tối thiểu
\begin{equation}
  s = \sqrt{\frac{\lceil 8\,\mathit{len}/3 \rceil + 128}{3HW}}, \qquad
  H' = \lceil sH \rceil,\; W' = \lceil sW \rceil,
  \label{eq:scaleup}
\end{equation}
bằng nội suy bicubic. Ví dụ, ảnh ``coins'' $246\times300$ chỉ làm ảnh phủ tăng từ $256\times256$
lên $257\times257$.

Toàn bộ thao tác bit được vectơ hóa hoàn toàn bằng NumPy, không có vòng lặp Python trên từng điểm
ảnh (\doanma{lst:lsb}). Chuỗi bit được chia thành nhóm $k$ bit, mỗi nhóm được đổi thành một ``ký
hiệu'' $m \in [0, 2^k)$ bằng tích vô hướng với vectơ trọng số $(2^{k-1}, \dots, 2, 1)$, rồi ghi vào
$k$ bit thấp bằng phép AND/OR theo \pt{eq:klsb}.

\begin{lstlisting}[caption={Ghi và đọc $k$ bit thấp theo kiểu vectơ hóa (\code{stego/lsb.py})}, label={lst:lsb}]
def _write_lsb(values: np.ndarray, bits: np.ndarray, k: int) -> np.ndarray:
    n = values.size
    groups = np.zeros(n * k, dtype=np.uint8)
    groups[: bits.size] = bits                       # zero-pad the last group
    weights = (1 << np.arange(k - 1, -1, -1)).astype(np.uint8)
    symbols = (groups.reshape(n, k) * weights).sum(axis=1, dtype=np.uint16).astype(np.uint8)
    keep = np.uint8(0xFF ^ ((1 << k) - 1))           # e.g. k=3 -> 0b11111000
    return (values & keep) | symbols

def _read_lsb(values: np.ndarray, k: int, n_bits: int) -> np.ndarray:
    shifts = np.arange(k - 1, -1, -1, dtype=np.uint8)
    bits = (values[:, None] >> shifts) & np.uint8(1)
    return bits.reshape(-1)[:n_bits]
\end{lstlisting}

\subsection{Đo lường và đánh giá}

Mô-đun \code{metrics} cài đặt các công thức ở mục~\ref{sec:tieuchi} dưới dạng hàm thuần, nhận hai
ảnh \code{uint8} bất kỳ (2D hoặc 3D), nhờ đó cùng một hàm dùng được cho cả cặp (ảnh bí mật, bản mã)
lẫn cặp (ảnh phủ, ảnh stego). Mọi phép trừ được thực hiện trên \code{float64} để tránh tràn số
\code{uint8}. Thời gian mã hóa được đo bằng \code{time.perf\_counter()} bao quanh \emph{duy nhất}
lời gọi \code{cipher.encrypt}, sau khi đã khởi động (\doanma{lst:enctime}).

\begin{lstlisting}[caption={Đo thời gian mã hóa (\code{metrics/security.py}, rút gọn)}, label={lst:enctime}]
def measure_enc_time(cipher, plaintext: bytes, *, warmup: bool = True):
    if warmup:
        cipher.warmup()                          # compile Numba JIT outside the timer
        if getattr(cipher, "cache_mask", False):
            cipher.combined_mask(len(plaintext)) # cached mode: time only the XOR
    t0 = time.perf_counter()
    ciphertext = cipher.encrypt(plaintext)
    return ciphertext, time.perf_counter() - t0
\end{lstlisting}

\section{Giao diện ứng dụng desktop}

\subsection{Tổng quan}

Ngoài các kịch bản dòng lệnh, em xây dựng một ứng dụng desktop bằng Tkinter/ttk để trình diễn
toàn bộ khung trực quan và chạy hoàn toàn ngoại tuyến. Ứng dụng gồm bốn tab tương ứng bốn kịch bản
sử dụng. Các tác vụ nặng như mã hóa, nhúng hay chạy so sánh được đưa sang luồng nền; kết quả trả về
luồng giao diện qua hàng đợi \code{queue.Queue} và cơ chế \code{after()} của Tk, nên giao diện
không bị treo. Biểu đồ được vẽ bằng giao diện hướng đối tượng của Matplotlib nhúng vào Tk. Ứng dụng
gọi lại đúng các hàm lõi của thư viện, không sửa bất kỳ tệp lõi nào, nên kết quả trên giao diện
trùng khớp bit với kết quả của kịch bản dòng lệnh.

\subsection{Tab 1 -- Mã hóa và giấu tin}

Người dùng chọn ảnh phủ, ảnh bí mật, chế độ kích thước ảnh bí mật (giữ nguyên $246\times300$ theo
Hình~4--5, $156\times156$ theo Bảng~2, hoặc tùy chọn), thuật toán và chế độ khóa (khóa mặc định của
bài báo hoặc mật khẩu tùy chỉnh). Kết quả hiển thị bốn ảnh (ảnh phủ thực dùng, ảnh bí mật, bản mã,
ảnh stego hoặc bản đồ sai khác khuếch đại), các chỉ số chính, bảng hai nhóm độ đo an toàn và ba
histogram (\hinh{fig:ui-tab1}).

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{tab1_encrypt}
\caption{Tab 1 -- mã hóa AES-128 và giấu ảnh $246\times300$ (tự động chọn 3-LSB và phóng to ảnh
phủ lên $257\times257$)}
\label{fig:ui-tab1}
\end{figure}

\subsection{Tab 2 -- Giải mã và phòng thí nghiệm tấn công}

Tab 2 mô phỏng phía nhận: mở một ảnh stego bất kỳ (hoặc nhận trực tiếp từ Tab 1), đọc và hiển thị
từng trường của header kèm trạng thái kiểm tra CRC, rồi trích xuất và giải mã. Phần ``phòng thí
nghiệm tấn công'' (\tn{tamper lab}) cho phép áp dụng năm kịch bản lên ảnh stego: giải mã bằng sai
khóa, nén JPEG chất lượng 95, đảo một bit trong header, đảo 1\% bit LSB của vùng dữ liệu và cộng
nhiễu Gauss $\sigma = 2$. Hệ thống báo rõ quá trình dừng ở giai đoạn nào (header, trích xuất hay
giải mã) và vì sao (\hinh{fig:ui-tab2}).

\begin{figure}[H]
\centering
\begin{subfigure}{\linewidth}
  \centering\includegraphics[width=0.93\linewidth]{tab2_tamper}
  \caption{Đảo 1 bit trong trường \code{ciphertext\_len}: magic vẫn đúng nhưng CRC-16 phát hiện
  header bị sửa}
\end{subfigure}

\vspace{3mm}
\begin{subfigure}{\linewidth}
  \centering\includegraphics[width=0.93\linewidth]{tab2_wrongkey}
  \caption{Giải mã AES bằng khóa sai: lỗi gỡ đệm PKCS\#7, hiển thị dữ liệu giải mã thô (nhiễu)}
\end{subfigure}
\caption{Tab 2 -- kiểm tra header và phòng thí nghiệm tấn công}
\label{fig:ui-tab2}
\end{figure}

\subsection{Tab 3 -- So sánh ba thuật toán}

Tab 3 chạy cả ba thuật toán trên cùng một cặp ảnh và dựng lại Hình~5 của bài báo (ảnh mã hóa,
histogram bản mã, histogram ảnh stego của từng thuật toán), kèm bảng so sánh đầy đủ các độ đo và hệ
số tăng tốc so với 3DES (\hinh{fig:ui-tab3}). Toàn bộ kết quả có thể xuất ra thư mục dưới dạng ảnh
PNG và tệp CSV.

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{tab3_compare}
\caption{Tab 3 -- so sánh 3DES, AES và Chaotic trên cùng một cặp ảnh}
\label{fig:ui-tab3}
\end{figure}

\subsection{Tab 4 -- Bảng điều khiển kết quả 8000 ảnh}

Tab 4 nạp hai tệp CSV kết quả benchmark, hiển thị bảng đối chiếu ``Python -- bài báo -- chênh lệch''
cho từng thuật toán và các biểu đồ có thể lọc theo tập dữ liệu (\code{train}/\code{test}) và theo
lớp ảnh (\hinh{fig:ui-tab4}).

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{tab4_benchmark}
\caption{Tab 4 -- bảng điều khiển đối chiếu kết quả 8000 ảnh với Bảng~2 của bài báo}
\label{fig:ui-tab4}
\end{figure}

\subsection{Đóng gói thành tệp thực thi}

Ứng dụng được đóng gói bằng PyInstaller ở chế độ \emph{onedir} (\code{packaging/ct204\_app.spec}),
cho ra thư mục \code{CT204\_CryptoStego} gồm tệp \code{CT204\_CryptoStego.exe} và thư mục
\code{\_internal}. Gói kèm tệp cấu hình, cặp ảnh mẫu và các tệp kết quả benchmark, nhưng không kèm
8000 ảnh gốc. Khi chạy dạng \code{.exe}, ứng dụng tự xác định thư mục tài nguyên qua biến
\code{sys.\_MEIPASS} và chuyển bộ nhớ đệm JIT của Numba sang thư mục tạm để tránh lỗi ghi vào thư
mục chương trình. Người dùng chỉ cần giải nén và chạy, không cần cài Python.

\section{Kiểm thử phần mềm}

Hệ thống được kiểm thử tự động bằng pytest với tổng cộng \textbf{347 ca kiểm thử}
(\bang{tab:tests}). Toàn bộ 347 ca đều đạt khi chạy trên môi trường ở \bang{tab:tech}. Các ca kiểm
thử quan trọng nhất là kiểm thử khứ hồi (\tn{round-trip}): với mọi thuật toán, mọi kích thước ảnh
(kể cả ảnh toàn 0, ảnh có kích thước là bội số của 8/16, ảnh lớn buộc phải phóng to ảnh phủ), ảnh
khôi phục phải giống hệt ảnh gốc.

\begin{table}[H]
\centering
\caption{Thống kê các ca kiểm thử tự động}
\label{tab:tests}
\small
\begin{tabularx}{\linewidth}{@{}P{4.6cm}rL@{}}
\toprule
\thead{Tệp kiểm thử} & \thead{Số ca} & \thead{Nội dung chính}\\
\midrule
\code{test\_crypto.py}   & 126 & Khứ hồi cả 3 thuật toán; độ dài khóa/IV; đệm PKCS\#7; tính tất định; khóa 3DES suy biến; JIT warm-up; chế độ cache mặt nạ\\
\code{test\_lsb.py}      & 71  & Đóng gói/kiểm tra header, CRC; chọn $k$; công thức phóng to; nhúng/trích khứ hồi; phát hiện ảnh hỏng; không có vòng lặp Python trên điểm ảnh\\
\code{test\_metrics.py}  & 38  & MSE, PSNR, SSIM, NPCR, UACI, entropy, tương quan trên các ca đã biết đáp án; đo EncTime; chạy thử hai kịch bản \code{run\_single}, \code{run\_benchmark}\\
\code{test\_pipeline.py} & 40  & Đầu -- cuối: ảnh khôi phục giống hệt (MSE $=0$); ghi/đọc PNG; từ chối lưu JPEG\\
\code{test\_ui\_controller.py} & 72 & Nghiệp vụ giao diện: hai chế độ khóa, kiểm tra header, 4 kịch bản tấn công, xuất kết quả, luồng nền, chạy thử toàn bộ giao diện\\
\midrule
\textbf{Tổng} & \textbf{347} & \textbf{Tất cả đều đạt}\\
\bottomrule
\end{tabularx}
\end{table}

\input{chapters/chuong3_ketqua}
```

### Reports/My_reports/Latex/chapters/chuong3_ketqua.tex

- **Vị trí:** `Reports/My_reports/Latex/chapters/chuong3_ketqua.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 597  |  **File 16/88**

```
% =====================================================================
%  Chương 3 (tiếp) — Kết quả thực nghiệm và phân tích an toàn mở rộng
% =====================================================================

\section{Kết quả thực nghiệm}
\label{sec:ketqua}

\subsection{Dữ liệu, môi trường và kịch bản thực nghiệm}

Ảnh phủ là toàn bộ 8000 ảnh của bộ dữ liệu Linnaeus 5 \cite{chaladze2017}, gồm 5 lớp
(\hinh{fig:linnaeus}), mỗi lớp 1200 ảnh huấn luyện và 400 ảnh kiểm tra, kích thước $256\times256$.
Ảnh bí mật là ảnh xám ``coins'', lấy từ \code{skimage.data.coins()} và chuẩn hóa về kích thước
\code{coins.png} của MATLAB ($246\times300$) bằng nội suy \code{INTER\_AREA}. Cấu hình máy chạy thực
nghiệm được nêu ở \bang{tab:env}.

\begin{figure}[H]
\centering
\includegraphics[width=0.86\linewidth]{linnaeus5_samples}
\caption{Một số ảnh phủ của bộ dữ liệu Linnaeus 5 (mỗi hàng là một lớp)}
\label{fig:linnaeus}
\end{figure}

\begin{table}[H]
\centering
\caption{Môi trường thực nghiệm}
\label{tab:env}
\small
\begin{tabularx}{0.85\linewidth}{@{}P{3.6cm}L@{}}
\toprule
\thead{Thành phần} & \thead{Cấu hình}\\
\midrule
Bộ xử lý & Intel Core i3-1005G1 (2 nhân, 4 luồng, xung cơ bản 1.20 GHz, hỗ trợ AES-NI)\\
Bộ nhớ & 20 GB RAM\\
Hệ điều hành & Windows 11 IoT Enterprise LTSC 2024 (64 bit)\\
Phần mềm & Python 3.12.8 và các thư viện ở \bang{tab:tech}\\
\bottomrule
\end{tabularx}
\end{table}

Theo quyết định BM-01, thực nghiệm được tổ chức thành hai kịch bản bổ sung cho nhau
(\bang{tab:scenarios}).

\begin{table}[H]
\centering
\caption{Hai kịch bản thực nghiệm}
\label{tab:scenarios}
\small
\begin{tabularx}{\linewidth}{@{}P{3.2cm}LL@{}}
\toprule
\thead{Thuộc tính} & \thead{Kịch bản A -- một cặp ảnh} & \thead{Kịch bản B -- benchmark}\\
\midrule
Mục đích & Tái hiện Hình~4 và Hình~5 & Tái hiện Bảng~2\\
Ảnh phủ & Ảnh mẫu \code{berry} & 8000 ảnh Linnaeus 5\\
Ảnh bí mật & $246\times300$ (\num{73800} byte) & $156\times156$ (\num{24336} byte)\\
Số bit LSB & 3 (ảnh phủ phóng to lên $257\times257$) & 1 (không phóng to)\\
Số lượt chạy & 3 (một lượt mỗi thuật toán) & \num{24000} ($8000 \times 3$)\\
Chaotic khi đo EncTime & Sinh lại mặt nạ mỗi lần & Cache mặt nạ (\code{--cache-chaotic-mask})\\
Kịch bản dòng lệnh & \code{scripts.run\_single} & \code{scripts.run\_benchmark --secret-size 156 156}\\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Kết quả trên một cặp ảnh mẫu}

\hinh{fig:fig4} và \hinh{fig:fig5} là kết quả tái hiện Hình~4 và Hình~5 của bài báo. Histogram
ảnh phủ và ảnh bí mật (\hinh{fig:fig4}) có hình dạng tương tự bài báo: ảnh phủ có một đỉnh lớn
quanh mức 100--130, còn ảnh ``coins'' tập trung ở vùng tối 30--60 do nền ảnh. Ở \hinh{fig:fig5},
bản mã của cả ba thuật toán trông như nhiễu ngẫu nhiên, histogram phẳng với khoảng 288 điểm ảnh
mỗi mức, và histogram ảnh stego giữ nguyên hình dạng histogram ảnh phủ.

\begin{figure}[H]
\centering
\includegraphics[width=0.82\linewidth]{fig4_cover_secret_histograms}
\caption{Tái hiện Hình~4 của bài báo: ảnh phủ, ảnh bí mật và histogram tương ứng}
\label{fig:fig4}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.92\linewidth]{fig5_comparison_grid}
\caption{Tái hiện Hình~5 của bài báo: bản mã, histogram bản mã và histogram ảnh stego của
3DES-LSB, AES-LSB và Chaotic-LSB (ảnh bí mật $246\times300$)}
\label{fig:fig5}
\end{figure}

\bang{tab:single} trình bày các độ đo của kịch bản A. Cả ba thuật toán đều khôi phục ảnh bí mật
chính xác tuyệt đối. Do tải tin \num{73800} byte vượt dung lượng 3-LSB của ảnh $256\times256$, hệ
thống tự động chọn $k = 3$ và phóng to ảnh phủ lên $257\times257$. MSE đo được ($\approx 10.43$)
khớp với giá trị lý thuyết $10.5\times99.3\%$ suy ra từ \pt{eq:lsb-mse}, trong đó $99.3\%$ là tỷ lệ
kênh màu thực sự được dùng. PSNR \SI{37.94}{dB} vẫn đủ cao để mắt thường không phân biệt được.

\begin{table}[H]
\centering
\caption{Kết quả kịch bản A -- ảnh bí mật $246\times300$, 3-LSB, ảnh phủ $257\times257$}
\label{tab:single}
\small
\begin{tabular}{@{}lrrr@{}}
\toprule
\thead{Độ đo} & \thead{3DES} & \thead{AES-128} & \thead{Chaotic}\\
\midrule
Độ dài bản mã (byte) & \num{73808} & \num{73808} & \num{73800}\\
MSE / PSNR (dB) & 10.448 / 37.94 & 10.426 / 37.95 & 10.468 / 37.93\\
SSIM & 0.97156 & 0.97151 & 0.97140\\
EncTime ($\mu$s) & \num{3587.7} & 285.1 & 834.5\\
NPCR\textsubscript{enc} / UACI\textsubscript{enc} (\%) & 99.622 / 30.584 & 99.560 / 30.486 & 99.618 / 30.570\\
Entropy bản mã (bit) & 7.99760 & 7.99751 & 7.99727\\
Khôi phục chính xác (MSE $= 0$) & \ok & \ok & \ok\\
\bottomrule
\end{tabular}
\end{table}

\hinh{fig:distortion} so sánh độ méo do nhúng ở hai mức tải tin. Ở 1-LSB, mỗi giá trị kênh thay đổi
nhiều nhất 1 đơn vị và chỉ $49.5\%$ số giá trị bị thay đổi (vì một nửa số bit nhúng tình cờ trùng
bit gốc). Ở 3-LSB, độ lệch tối đa là 7 và $86.8\%$ số giá trị bị thay đổi. Trong cả hai trường hợp,
bản đồ sai khác (đã khuếch đại) đều là nhiễu đều, không lộ đường nét của ảnh bí mật, nhờ bản mã có
phân bố bit ngẫu nhiên.

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{embedding_distortion}
\caption{Độ méo do nhúng: ảnh phủ, ảnh stego, sai khác tuyệt đối đã khuếch đại và mặt phẳng bit
thấp nhất (kênh R) ở hai mức tải tin}
\label{fig:distortion}
\end{figure}

\subsection{Chất lượng thị giác trên 8000 ảnh}

Ở kịch bản B, bản mã \num{24336}--\num{24352} byte cùng 128 bit header chiếm
$(128 + 8\cdot\num{24336}) / (3\cdot256^2) = 99.09\%$ số giá trị kênh. Theo \pt{eq:lsb-mse}, giá trị
kỳ vọng của MSE là $0.5\times0.9909 = 0.4954$, tương ứng PSNR $= \SI{51.18}{dB}$. Kết quả thực nghiệm
(\bang{tab:visual}, \hinh{fig:visual}) khớp gần như tuyệt đối với giá trị lý thuyết này. Toàn bộ
\num{24000} lượt chạy đều khôi phục ảnh bí mật chính xác và đều dùng 1-LSB.

\begin{table}[H]
\centering
\caption{Chất lượng thị giác trung bình trên 8000 ảnh (độ lệch chuẩn trong ngoặc)}
\label{tab:visual}
\small
\begin{tabular}{@{}llll@{}}
\toprule
\thead{Thuật toán} & \thead{MSE} & \thead{PSNR (dB)} & \thead{SSIM}\\
\midrule
3DES -- bài báo   & 0.499975 & 51.15389 & 0.998495\\
3DES -- tái hiện  & 0.495602 (0.0011) & 51.17948 (0.0099) & 0.996861 (0.0019)\\
AES -- bài báo    & 0.500006 & 51.15373 & 0.998494\\
AES -- tái hiện   & 0.495773 (0.0011) & 51.17798 (0.0098) & 0.996860 (0.0019)\\
Chaotic -- bài báo & 0.499321 & 51.14436 & 0.998099\\
Chaotic -- tái hiện & 0.495439 (0.0011) & 51.18092 (0.0097) & 0.996860 (0.0019)\\
\midrule
Lý thuyết (tải 99.09\%) & 0.4954 & 51.18 & --\\
\bottomrule
\end{tabular}
\end{table}

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{visual_paper_vs_ours}
\caption{So sánh MSE, PSNR, SSIM trung bình giữa bài báo và kết quả tái hiện}
\label{fig:visual}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{psnr_ssim_distribution}
\caption{Phân bố PSNR và SSIM trên 8000 ảnh (đường chấm: PSNR lý thuyết khi lấp đầy 100\% 1-LSB)}
\label{fig:psnr-dist}
\end{figure}

Nhận xét:
\begin{itemize}
  \item MSE và PSNR lệch bài báo dưới $1\%$ (PSNR lệch khoảng \SI{0.03}{dB}). Chênh lệch nhỏ này
        hoàn toàn do tỷ lệ lấp đầy: bài báo có MSE $\approx 0.5000$, tức đã lấp gần $100\%$ dung
        lượng 1-LSB, trong khi ảnh $156\times156$ lấp $99.09\%$.
  \item PSNR dao động rất hẹp (\SIrange{51.14}{51.22}{dB}) và gần như không phụ thuộc nội dung ảnh
        phủ hay thuật toán mã hóa, đúng như dự đoán từ \pt{eq:lsb-mse}: khi bit nhúng là ngẫu
        nhiên, độ méo chỉ phụ thuộc số bit nhúng.
  \item SSIM trung bình thấp hơn bài báo khoảng $0.0016$. Trên ảnh phủ đầu tiên (\code{berry}),
        SSIM đạt $0.99855$, gần như trùng giá trị $0.998495$ của bài báo; nhưng trên toàn bộ dữ liệu,
        các ảnh có vùng nền phẳng lớn (bầu trời, phông mờ) có SSIM thấp tới $0.972$ và kéo trung bình
        xuống. Bài báo không công bố cách tính SSIM cho ảnh màu nên không thể xác định chính xác
        nguyên nhân chênh lệch này.
\end{itemize}

\subsection{Độ an toàn thống kê của bản mã}
\label{sec:ketqua-antoan}

\bang{tab:enc-metrics} và \hinh{fig:dual} trình bày hai nhóm độ đo an toàn theo quyết định BM-08.
Một điểm quan trọng: vì khóa cố định và ảnh bí mật không đổi, bản mã của mỗi thuật toán \emph{giống
hệt nhau} trên cả 8000 lượt. Do đó các độ đo nhóm \code{*\_enc} thực chất là giá trị của một bản mã
duy nhất. Khác biệt NPCR giữa các thuật toán (ví dụ $99.59\%$ so với $99.64\%$ trong bài báo) chỉ là
dao động thống kê của một mẫu, không phản ánh thuật toán nào ``tốt hơn''.

\begin{table}[H]
\centering
\caption{Hai nhóm độ đo an toàn trung bình trên 8000 ảnh (ảnh bí mật $156\times156$)}
\label{tab:enc-metrics}
\small
\begin{tabular}{@{}lrrrr@{}}
\toprule
\thead{Độ đo} & \thead{3DES} & \thead{AES-128} & \thead{Chaotic} & \thead{Bài báo (AES)}\\
\midrule
\multicolumn{5}{@{}l}{\textit{Nhóm bản mã (ảnh bí mật -- bản mã)}}\\
NPCR\textsubscript{enc} (\%)    & 99.6548 & 99.5768 & 99.5562 & 99.6192\\
UACI\textsubscript{enc} (\%)    & 30.3253 & 30.3483 & 30.5124 & 30.8176\\
Tương quan\textsubscript{enc}   & 0.00617 & $-0.00145$ & $-0.01336$ & $-0.00407$\\
Entropy bản mã (bit)            & 7.99285 & 7.99189 & 7.99318 & --\\
\midrule
\multicolumn{5}{@{}l}{\textit{Nhóm ảnh stego (ảnh phủ -- ảnh stego)}}\\
NPCR\textsubscript{stego} (\%)  & 49.560 & 49.577 & 49.544 & --\\
UACI\textsubscript{stego} (\%)  & 0.1944 & 0.1944 & 0.1943 & --\\
Tương quan\textsubscript{stego} & 0.99989 & 0.99989 & 0.99989 & --\\
Entropy ảnh stego (bit)         & 7.46633 & 7.46633 & 7.46634 & 7.04776\\
\bottomrule
\end{tabular}
\end{table}

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{dual_metrics}
\caption{Hai nhóm độ đo: bản mã (\code{*\_enc}) và ảnh stego (\code{*\_stego})}
\label{fig:dual}
\end{figure}

Từ kết quả trên có thể giải thích đầy đủ các con số an toàn trong Bảng~2 của bài báo:
\begin{itemize}
  \item \textbf{NPCR} của cả ba thuật toán xấp xỉ giá trị lý thuyết $255/256 = 99.609\%$ của một
        bản mã ngẫu nhiên đều.
  \item \textbf{UACI} $\approx 30.3$--$30.5\%$, thấp hơn ngưỡng $33.46\%$ mà bài báo nêu. Đây
        \emph{không} phải dấu hiệu bản mã yếu. Khi so một ảnh bí mật cố định với một bản mã ngẫu
        nhiên đều $U$, giá trị kỳ vọng của UACI bằng
        $\frac{1}{mn}\sum_{i,j}\mathbb{E}\,|I(i,j) - U| / 255$ và phụ thuộc phân bố mức xám của
        ảnh bí mật. Tính trực tiếp trên ảnh ``coins'' $156\times156$ (độ sáng trung bình 96.9) cho
        giá trị kỳ vọng $30.41\%$, khớp với thực nghiệm. Ngưỡng $33.46\%$ chỉ đúng khi so hai ảnh
        ngẫu nhiên đều với nhau.
  \item \textbf{Entropy}: bản mã của cả ba thuật toán có entropy $\approx 7.992$--$7.993$ bit, sát
        cực đại 8. Giá trị $\approx 7.05$ trong bài báo nằm trong khoảng entropy của ảnh stego (ảnh
        màu tự nhiên, ở đây trung bình $7.47$), chứng tỏ bài báo đo entropy trên ảnh stego chứ
        không phải trên bản mã. Entropy của ảnh stego gần như bằng entropy của ảnh phủ và hầu như
        không phụ thuộc thuật toán mã hóa. Vì vậy kết luận của bài báo rằng Chaotic ``có entropy
        thấp hơn, cần nghiên cứu thêm về tính ngẫu nhiên'' không có cơ sở.
  \item \textbf{Tương quan} giữa ảnh bí mật và bản mã xấp xỉ 0 ở cả ba thuật toán, trong khi tương
        quan giữa ảnh phủ và ảnh stego là $0.9999$, phản ánh đúng vai trò của hai lớp: lớp mã hóa
        phá vỡ mọi liên hệ với bản rõ, lớp giấu tin giữ ảnh mang tin gần như không đổi.
\end{itemize}

Để đánh giá kỹ hơn tính ngẫu nhiên, em tính thêm tương quan giữa các điểm ảnh kề nhau và kiểm định
$\chi^2$ tính đều của histogram ($\chi^2 = \sum_i (o_i - e_i)^2/e_i$ với 255 bậc tự do, giá trị
tới hạn ở mức ý nghĩa $5\%$ là $293.25$). Kết quả ở \bang{tab:adjacent} và \hinh{fig:scatter} cho
thấy ảnh bí mật có tương quan điểm ảnh kề rất cao (0.89--0.94), còn bản mã của cả ba thuật toán có
tương quan xấp xỉ 0 và đều vượt qua kiểm định tính đều.

\begin{table}[H]
\centering
\caption{Tương quan điểm ảnh kề, entropy và kiểm định $\chi^2$ tính đều ($156\times156$)}
\label{tab:adjacent}
\small
\begin{tabular}{@{}lrrrrrc@{}}
\toprule
\thead{Ảnh} & \thead{Ngang} & \thead{Dọc} & \thead{Chéo} & \thead{Entropy} & \thead{$\chi^2$} & \thead{Đều?}\\
\midrule
Ảnh bí mật       & 0.92566 & 0.94084 & 0.88696 & 7.4252 & \num{15143.5} & \no\\
Bản mã 3DES      & $-0.00255$ & 0.00860 & 0.00398 & 7.9928 & 241.2 & \ok\\
Bản mã AES-128   & $-0.00565$ & $-0.00265$ & 0.01160 & 7.9919 & 272.3 & \ok\\
Bản mã Chaotic   & $-0.00211$ & 0.00702 & 0.00050 & 7.9932 & 231.9 & \ok\\
\bottomrule
\end{tabular}
\end{table}

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{adjacent_scatter}
\caption{Phân bố cặp điểm ảnh kề theo chiều ngang (3000 cặp ngẫu nhiên)}
\label{fig:scatter}
\end{figure}

\subsection{Hiệu năng tốc độ mã hóa}

\bang{tab:enctime} và \hinh{fig:enctime} so sánh thời gian mã hóa với bài báo.

\begin{table}[H]
\centering
\caption{Thời gian mã hóa ($\mu$s) -- kịch bản B: 8000 lượt mỗi thuật toán}
\label{tab:enctime}
\small
\begin{tabular}{@{}lrrrrr@{}}
\toprule
\thead{Thuật toán} & \thead{Bài báo} & \thead{Trung bình} & \thead{Trung vị} & \thead{P95} & \thead{$246\times300$}\\
\midrule
3DES-192 CBC          & \num{3552} & \num{1303.1} & \num{1199.6} & \num{1602.2} & \num{3587.7}\\
AES-128 CBC           & 601        & 111.1        & 100.4        & 149.3        & 285.1\\
Chaotic + PRNG        & 36.2       & 31.3         & 26.0         & 51.3         & 834.5\textsuperscript{*}\\
\bottomrule
\multicolumn{6}{@{}l}{\footnotesize \textsuperscript{*} Không cache mặt nạ: thời gian gồm cả sinh \num{73800} giá trị Logistic và \num{73800} byte PRNG.}
\end{tabular}
\end{table}

\begin{figure}[H]
\centering
\includegraphics[width=0.9\linewidth]{enctime_compare}
\caption{Thời gian mã hóa: bài báo và kết quả tái hiện (thang logarit)}
\label{fig:enctime}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.9\linewidth]{enctime_distribution}
\caption{Phân bố thời gian mã hóa trên 8000 lượt chạy của mỗi thuật toán}
\label{fig:enctime-dist}
\end{figure}

Nhận xét:
\begin{itemize}
  \item Thứ tự tốc độ \textbf{Chaotic $<$ AES $<$ 3DES} của bài báo được tái hiện đúng. Với ảnh
        $156\times156$, Chaotic nhanh hơn 3DES khoảng $41.6$ lần và nhanh hơn AES khoảng $3.5$ lần;
        AES nhanh hơn 3DES khoảng $11.7$ lần.
  \item Thời gian 3DES trên ảnh $246\times300$ (\SI{3588}{\micro s}) gần như trùng giá trị
        \SI{3552}{\micro s} của bài báo. Điều này củng cố nhận định ở BM-01 rằng bài báo đo EncTime
        trên ảnh ``coins'' kích thước đầy đủ.
  \item AES trong bản tái hiện nhanh hơn bài báo khoảng $5.4$ lần nhờ PyCryptodome dùng tập lệnh
        phần cứng AES-NI. 3DES không có hỗ trợ phần cứng tương tự nên chậm hơn hẳn, vì phải chạy 48
        vòng Feistel trên khối 64 bit.
  \item Con số \SI{36.2}{\micro s} của Chaotic trong bài báo chỉ đạt được khi \emph{mặt nạ được tính
        sẵn} và chỉ đo phép XOR (chế độ cache: \SI{31.3}{\micro s}). Nếu tính cả chi phí sinh mặt nạ,
        Chaotic trên ảnh $246\times300$ mất \SI{834.5}{\micro s}, chậm hơn AES. Như vậy lợi thế tốc
        độ ``hai bậc độ lớn'' mà bài báo nêu phụ thuộc mạnh vào cách đo.
  \item Phân bố thời gian có đuôi dài (\hinh{fig:enctime-dist}) do ảnh hưởng của bộ lập lịch hệ điều
        hành và bộ nhớ đệm CPU; trung vị là đại lượng ổn định hơn trung bình khi so sánh.
\end{itemize}

\subsection{Phân tích theo lớp ảnh phủ}

Bài báo chỉ công bố giá trị trung bình gộp. Khi tách theo 5 lớp của Linnaeus 5
(\hinh{fig:class}), PSNR gần như không đổi nhưng SSIM và entropy ảnh stego khác nhau rõ rệt. Các
lớp nhiều kết cấu chi tiết như \code{dog} (SSIM $0.99721$, entropy $7.54$) và \code{berry}
($0.99709$; $7.51$) che giấu biến đổi LSB tốt hơn các lớp có nền phẳng như \code{flower}
($0.99653$) và \code{bird} ($0.99664$; entropy $7.37$). Nguyên nhân là SSIM nhạy với nhiễu $\pm1$
trên vùng phẳng hơn trên vùng nhiều chi tiết, gọi là hiệu ứng che lấp thị giác (\tn{visual
masking}). Kết quả trên tập \code{train} và \code{test} gần như trùng nhau (PSNR chênh dưới
\SI{0.001}{dB}, SSIM chênh dưới $0.0001$), cho thấy cỡ mẫu 8000 ảnh đủ để các giá trị trung bình
hội tụ.

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{class_analysis}
\caption{SSIM và entropy ảnh stego theo 5 lớp ảnh phủ của Linnaeus 5}
\label{fig:class}
\end{figure}

\subsection{Đối chiếu tổng hợp với Bảng 2 của bài báo}

\bang{tab:compare-all} đặt cạnh nhau toàn bộ số liệu Bảng~2 của bài báo và kết quả tái hiện. Với
entropy, bản tái hiện đối chiếu cả hai cách đo.

\begin{table}[H]
\centering
\caption{Đối chiếu Bảng~2 của bài báo (BB) với kết quả tái hiện (TH) trên 8000 ảnh}
\label{tab:compare-all}
\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{tabular}{@{}lrrrrrrl@{}}
\toprule
& \multicolumn{2}{c}{\thead{3DES}} & \multicolumn{2}{c}{\thead{AES-128}} & \multicolumn{2}{c}{\thead{Chaotic}} & \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}
\thead{Độ đo} & \thead{BB} & \thead{TH} & \thead{BB} & \thead{TH} & \thead{BB} & \thead{TH} & \thead{Mức khớp}\\
\midrule
MSE          & 0.49998 & 0.49560 & 0.50001 & 0.49577 & 0.49932 & 0.49544 & Rất sát\\
PSNR (dB)    & 51.1539 & 51.1795 & 51.1537 & 51.1780 & 51.1444 & 51.1809 & Rất sát\\
SSIM         & 0.99850 & 0.99686 & 0.99849 & 0.99686 & 0.99810 & 0.99686 & Sát\\
EncTime ($\mu$s) & 3552 & 1303 & 601 & 111 & 36.2 & 31.3 & Đúng thứ tự\\
NPCR (\%)    & 99.592 & 99.655 & 99.619 & 99.577 & 99.640 & 99.556 & Rất sát\\
UACI (\%)    & 30.808 & 30.325 & 30.818 & 30.348 & 30.961 & 30.512 & Sát, đúng thứ tự\\
Tương quan   & 0.0003 & 0.0062 & $-0.0041$ & $-0.0014$ & $-0.0098$ & $-0.0134$ & $\approx 0$\\
Entropy stego & 7.048 & 7.466 & 7.048 & 7.466 & 6.953 & 7.466 & Cùng đối tượng\\
Entropy bản mã & -- & 7.993 & -- & 7.992 & -- & 7.993 & Bài báo không đo\\
\bottomrule
\end{tabular}
\end{table}

Có thể kết luận bản tái hiện khớp với bài báo ở các điểm chính: MSE, PSNR, NPCR khớp gần như tuyệt
đối; UACI và SSIM khớp ở mức sát với chênh lệch đã được giải thích; thứ tự tốc độ được giữ nguyên.
Riêng entropy ảnh stego của bản tái hiện ($7.47$) cao hơn bài báo ($7.05$). Đây là đại lượng phụ
thuộc hoàn toàn vào ảnh phủ chứ không vào thuật toán, nên khác biệt có thể đến từ cách bài báo tính
entropy cho ảnh màu (ví dụ chuyển sang ảnh xám trước khi tính).

% =====================================================================
\section{Phân tích an toàn mở rộng}
\label{sec:antoan-morong}
% =====================================================================

Các độ đo trong bài báo chủ yếu mô tả \emph{tính thống kê} của bản mã và ảnh stego. Một hệ mật mã
chỉ có thể coi là an toàn khi chịu được các mô hình tấn công cụ thể. Phần này đánh giá thêm năm khía
cạnh mà bài báo chưa đề cập, dùng chính mã nguồn đã cài đặt và ảnh bí mật $156\times156$.

\subsection{Độ nhạy khóa}

Một hệ mật tốt phải cho bản mã khác hoàn toàn khi khóa thay đổi dù rất nhỏ, và giải mã bằng khóa
gần đúng không được tiết lộ thông tin. \bang{tab:keysens} cho thấy cả ba thuật toán đều đạt yêu cầu
này: đảo một bit khóa 3DES/AES, hay thay đổi $x_0$ hoặc $r$ chỉ $10^{-10}$, đều làm khoảng $99.3$--$99.6\%$
điểm ảnh bản mã thay đổi, UACI xấp xỉ $33.4\%$ (giá trị của hai ảnh ngẫu nhiên độc lập), và ảnh giải
mã bằng khóa sai chỉ còn là nhiễu (PSNR $\approx \SI{8.7}{dB}$). Với Chaotic, NPCR thấp hơn đôi chút
($99.3\%$) vì hai quỹ đạo Logistic chỉ tách nhau sau khoảng 30 bước lặp (\hinh{fig:logistic}b), nên
vài chục byte đầu của hai bản mã trùng nhau.

\begin{table}[H]
\centering
\caption{Độ nhạy khóa: so sánh bản mã của khóa đúng và khóa bị thay đổi rất nhỏ}
\label{tab:keysens}
\small
\begin{tabularx}{\linewidth}{@{}lLrrr@{}}
\toprule
\thead{Thuật toán} & \thead{Thay đổi khóa} & \thead{NPCR (\%)} & \thead{UACI (\%)} & \thead{PSNR giải mã sai}\\
\midrule
3DES    & Đảo 1 bit của $K_1$ (bit 1, byte 0) & 99.626 & 33.385 & \SI{8.61}{dB}\\
AES-128 & Đảo 1 bit của khóa (bit 0, byte 0)  & 99.552 & 33.466 & \SI{8.63}{dB}\\
Chaotic & $x_0 \to x_0 + 10^{-10}$            & 99.310 & 32.708 & \SI{8.72}{dB}\\
Chaotic & $r \to r + 10^{-10}$                & 99.240 & 32.771 & \SI{8.71}{dB}\\
Chaotic & \code{ecc\_seed}: $42 \to 43$       & 99.643 & 33.390 & \SI{8.72}{dB}\\
\bottomrule
\end{tabularx}
\end{table}

\subsection{Độ nhạy bản rõ -- phân tích vi sai đúng định nghĩa}

Trong phân tích vi sai chuẩn \cite{wu2011npcr}, kẻ tấn công mã hóa hai ảnh chỉ khác nhau \emph{một
điểm ảnh} rồi so sánh hai bản mã. Lược đồ tốt phải cho NPCR $\approx 99.6\%$ để không có quan hệ
khai thác được giữa thay đổi bản rõ và thay đổi bản mã. \bang{tab:plainsens} cho kết quả khi tăng
giá trị một điểm ảnh lên 1 ở ba vị trí khác nhau.

\begin{table}[H]
\centering
\caption{Độ nhạy bản rõ: NPCR/UACI (\%) giữa hai bản mã khi ảnh bí mật đổi đúng một điểm ảnh}
\label{tab:plainsens}
\small
\begin{tabular}{@{}lrrr@{}}
\toprule
\thead{Vị trí điểm ảnh thay đổi} & \thead{3DES} & \thead{AES-128} & \thead{Chaotic}\\
\midrule
Đầu ảnh $(0, 0)$        & 99.626 / 33.520 & 99.667 / 33.600 & 0.0041 / 0.00002\\
Giữa ảnh $(78, 78)$     & 49.511 / 16.594 & 49.466 / 16.483 & 0.0041 / 0.00005\\
Cuối ảnh $(155, 155)$   & 0.0329 / 0.0151 & 0.0657 / 0.0272 & 0.0041 / 0.00008\\
\bottomrule
\end{tabular}
\end{table}

Kết quả phản ánh đúng cấu trúc của từng thuật toán:
\begin{itemize}
  \item Với CBC, thay đổi ở khối $P_i$ lan sang mọi khối \emph{phía sau} theo \pt{eq:cbc}. Thay đổi
        điểm ảnh đầu làm toàn bộ bản mã thay đổi, ở giữa ảnh thì khoảng một nửa, còn ở điểm ảnh cuối
        thì chỉ đúng một khối thay đổi (8 byte $= 0.033\%$ với 3DES, 16 byte $= 0.066\%$ với AES).
  \item Với Chaotic + PRNG, dòng khóa không phụ thuộc bản rõ nên thay đổi một điểm ảnh chỉ làm
        \emph{đúng một byte} bản mã thay đổi ($1/\num{24336} = 0.0041\%$). Lược đồ hoàn toàn không có
        tính khuếch tán.
\end{itemize}
Như vậy, NPCR $\approx 99.6\%$ trong bài báo (đo giữa ảnh bí mật và bản mã) \emph{không} chứng minh
được khả năng chống tấn công vi sai. Khi đo đúng định nghĩa, Chaotic thất bại hoàn toàn, còn 3DES và
AES ở chế độ CBC với IV cố định chỉ đạt yêu cầu khi thay đổi nằm ở đầu ảnh.

\subsection{Tấn công biết bản rõ lên lớp Chaotic + PRNG}

Mặt nạ của lớp Chaotic được sinh từ các tham số cố định $(x_0, r, \mathit{seed})$, không phụ thuộc
bản rõ và không có số dùng một lần (\tn{nonce}). Vì vậy mọi ảnh đều được XOR với \emph{cùng một dòng
khóa} và lược đồ rơi vào đúng trường hợp dùng lại dòng khóa ở \pt{eq:twotime}. Em mô phỏng một kẻ tấn
công biết một cặp (ảnh bí mật $A$, bản mã $C_A$), ví dụ một ảnh đã từng bị lộ, và thu được bản mã
$C_B$ của một ảnh khác $B$ (ảnh ``camera''). Kết quả ở \hinh{fig:kpa}:
\begin{itemize}
  \item Chỉ cần XOR hai bản mã, $C_A \xor C_B = A \xor B$ đã lộ rõ đường nét chồng lên nhau của cả
        hai ảnh (hệ số tương quan với $A \xor B$ bằng $1.0$);
  \item Dòng khóa khôi phục được bằng $A \xor C_A$, từ đó giải mã được $B = C_B \xor (A \xor C_A)$
        \textbf{chính xác 100\%} mà không cần biết $x_0$, $r$ hay seed;
  \item Cùng phép tấn công đó với AES-CBC chỉ cho ra nhiễu (PSNR \SI{7.84}{dB}, tương quan $0.005$),
        vì AES là hoán vị giả ngẫu nhiên chứ không phải phép XOR với dòng khóa cố định.
\end{itemize}

\begin{figure}[H]
\centering
\includegraphics[width=0.95\linewidth]{kpa_attack}
\caption{Tấn công biết bản rõ: lớp Chaotic + PRNG bị phá hoàn toàn, AES-CBC không bị ảnh hưởng}
\label{fig:kpa}
\end{figure}

Ngoài ra, bài báo công bố công khai $x_0 = 0.785398$, $r = 3.999$, và mặt nạ ``ECC'' chỉ phụ thuộc
một seed số nguyên. Không gian khóa thực tế vì thế rất nhỏ so với 112 bit của 3DES hay 128 bit của
AES, vi phạm cả nguyên lý Kerckhoffs lẫn các yêu cầu cơ bản cho hệ mật hỗn loạn mà Alvarez và Li đã
nêu \cite{alvarez2006}. Kết luận rằng phương pháp hỗn loạn ``an toàn và nhanh hơn'' của bài báo vì
vậy cần được hiểu thận trọng: nó nhanh hơn chính vì nó chỉ là một mã dòng đơn giản dùng lại khóa.

\subsection{Khả năng chống chỉnh sửa}

Dùng phòng thí nghiệm tấn công của ứng dụng (Tab~2), em áp dụng năm kịch bản lên ảnh stego của cả ba
thuật toán. Kết quả tổng hợp ở \bang{tab:tamper} và \hinh{fig:tamper}.

\begin{table}[H]
\centering
\caption{Phản ứng của hệ thống trước các kịch bản tấn công/chỉnh sửa ảnh stego}
\label{tab:tamper}
\small
\begin{tabularx}{\linewidth}{@{}P{3.3cm}P{2.5cm}LL@{}}
\toprule
\thead{Kịch bản} & \thead{Dừng ở bước} & \thead{3DES / AES-128} & \thead{Chaotic}\\
\midrule
Không tấn công & -- & Khôi phục chính xác & Khôi phục chính xác\\
Giải mã sai khóa (seed + 1) & Giải mã & Phát hiện: lỗi gỡ đệm PKCS\#7; dữ liệu thô là nhiễu (PSNR 8.66/8.67 dB) & Không phát hiện: trả về ảnh nhiễu như kết quả hợp lệ (PSNR 8.72 dB)\\
Nén JPEG Q = 95 & Header & \multicolumn{2}{l}{Phát hiện: sai magic \code{HCST}, toàn bộ LSB bị phá hủy}\\
Đảo 1 bit trong header & Header & \multicolumn{2}{l}{Phát hiện: CRC-16 không khớp}\\
Đảo 1\% bit payload & Giải mã & Lỗi lan truyền theo khối: BER 24.1\% / 35.9\%, PSNR 11.9 / 10.0 dB; lần này lỗi đệm báo hiệu & Không phát hiện: BER đúng 1.0\%, PSNR 24.9 dB, lỗi rải rác\\
Nhiễu Gauss $\sigma = 2$ & Header & \multicolumn{2}{l}{Phát hiện: sai magic \code{HCST}}\\
\bottomrule
\end{tabularx}
\end{table}

\begin{figure}[H]
\centering
\includegraphics[width=0.92\linewidth]{tamper_grid}
\caption{Ảnh khôi phục dưới các kịch bản tấn công (cột cuối: bị chặn ngay ở bước kiểm tra header)}
\label{fig:tamper}
\end{figure}

Những nhận xét rút ra:
\begin{itemize}
  \item Giấu tin LSB thay thế là kỹ thuật \emph{mong manh} (\tn{fragile}): chỉ một lần nén JPEG chất
        lượng cao hoặc nhiễu rất nhỏ cũng phá hủy toàn bộ thông điệp. Header có magic và CRC-16 giúp
        hệ thống phát hiện ngay các trường hợp này thay vì giải mã ra dữ liệu rác, nhưng không khôi
        phục được thông điệp.
  \item CRC-16 chỉ phát hiện sai lệch ngẫu nhiên. Kẻ tấn công chủ động có thể sửa header rồi tính
        lại CRC. Phần payload hoàn toàn không được bảo vệ toàn vẹn: với 3DES/AES, việc phát hiện chỉ
        là ``tình cờ'' khi khối cuối bị hỏng làm sai đệm PKCS\#7; với Chaotic thì không có bất kỳ cơ
        chế phát hiện nào.
  \item Ở khía cạnh độ bền, Chaotic lại có ưu điểm: lỗi bit không lan truyền nên ảnh khôi phục vẫn
        nhận ra được (PSNR \SI{24.9}{dB}), trong khi CBC khuếch đại mỗi bit lỗi thành cả một khối
        hỏng.
\end{itemize}

\subsection{Khả năng bị phát hiện bởi phân tích giấu tin}

Mục tiêu cốt lõi của lớp giấu tin là không bị phát hiện. Tuy nhiên, ở chế độ 1-LSB lấp $99\%$ dung
lượng, mặt phẳng bit thấp nhất của ảnh stego bị thay hoàn toàn bằng dữ liệu ngẫu nhiên
(\hinh{fig:lsb-plane}). Trong khi đó mặt phẳng bit thấp của ảnh tự nhiên vẫn còn mang dấu vết cấu trúc
của ảnh, đặc biệt ở các vùng bão hòa hoặc phẳng.

\begin{figure}[H]
\centering
\includegraphics[width=0.62\linewidth]{lsb_plane}
\caption{Mặt phẳng bit thấp nhất (kênh R) của ảnh phủ và ảnh stego}
\label{fig:lsb-plane}
\end{figure}

Em áp dụng kiểm định $\chi^2$ trên cặp giá trị của Westfeld và Pfitzmann \cite{westfeld2000} cho cả
8000 ảnh phủ và 8000 ảnh stego tương ứng (AES, $156\times156$). Ảnh được coi là ``có giấu tin'' khi
giá trị $p > 0.95$. Kết quả (\hinh{fig:chi2}):
\begin{itemize}
  \item \textbf{99.84\%} ảnh stego bị phát hiện (trung vị $p = 0.999999$);
  \item chỉ \textbf{4.58\%} ảnh phủ gốc bị báo nhầm (trung vị $p \approx 2.4\times10^{-24}$).
\end{itemize}
Như vậy, với một phép kiểm định thống kê đơn giản công bố từ năm 1999, kẻ tấn công gần như luôn biết
ảnh nào đang mang tin. Lớp giấu tin của bài báo vì thế không đạt được mục tiêu ``vô hình'' trước một
đối thủ có kiến thức, dù đạt PSNR rất cao trước mắt người. Lý do là LSB \emph{thay thế} làm cân bằng
tần suất của các cặp giá trị $(2k, 2k+1)$, một dấu vết mà ảnh tự nhiên không có.

\begin{figure}[H]
\centering
\includegraphics[width=0.82\linewidth]{chi2_steganalysis}
\caption{Phân bố giá trị $p$ của kiểm định $\chi^2$ cặp giá trị trên 8000 ảnh phủ và 8000 ảnh stego
(đường đứt: ngưỡng $p = 0.95$)}
\label{fig:chi2}
\end{figure}

\subsection{Tổng hợp đánh giá và đề xuất cải tiến}

\bang{tab:improve} tổng hợp các hạn chế đã được kiểm chứng bằng thực nghiệm và hướng khắc phục tương
ứng.

\begin{table}[H]
\centering
\caption{Các hạn chế đã kiểm chứng và đề xuất cải tiến}
\label{tab:improve}
\small
\begin{tabularx}{\linewidth}{@{}P{4.5cm}L@{}}
\toprule
\thead{Hạn chế} & \thead{Đề xuất khắc phục}\\
\midrule
Chaotic dùng lại dòng khóa; tham số công khai; không khuếch tán
  & Dẫn xuất dòng khóa từ khóa bí mật và một nonce ngẫu nhiên lưu trong header; tốt hơn là dùng mã dòng chuẩn như ChaCha20\\
IV cố định cho CBC: hai ảnh giống phần đầu cho bản mã giống phần đầu
  & Sinh IV ngẫu nhiên cho mỗi lần mã hóa và lưu vào header (IV không cần bí mật)\\
Không xác thực bản mã; CRC không chống sửa đổi có chủ đích
  & Dùng mã hóa có xác thực AES-GCM \cite{sp80038d} (hoặc ChaCha20-Poly1305) và đưa header vào dữ liệu liên kết (AAD) để mọi sửa đổi đều bị phát hiện\\
Khóa dẫn xuất từ seed công khai / SHA-256 của mật khẩu
  & Dùng hàm dẫn xuất khóa chậm có muối như Argon2 \cite{rfc9106} hoặc PBKDF2\\
3DES đã bị NIST loại bỏ, khối 64 bit dễ bị tấn công va chạm
  & Chỉ giữ 3DES để so sánh; dùng AES cho ứng dụng thực tế\\
LSB thay thế dễ bị kiểm định $\chi^2$ phát hiện
  & Dùng LSB matching ($\pm1$) \cite{mielikainen2006}, hoán vị vị trí nhúng bằng khóa, giảm tỷ lệ tải tin hoặc dùng giấu tin thích nghi \cite{holub2014}\\
Giấu tin không bền trước nén và nhiễu
  & Nếu cần độ bền: kết hợp mã sửa lỗi và nhúng trong miền biến đổi (DCT/DWT), chấp nhận giảm dung lượng\\
\bottomrule
\end{tabularx}
\end{table}
```

### Reports/My_reports/Latex/chapters/chuong4.tex

- **Vị trí:** `Reports/My_reports/Latex/chapters/chuong4.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 75  |  **File 17/88**

```
% =====================================================================
\chapter{Kết luận}
\label{chap:ketluan}
% =====================================================================

\section{Kết quả đạt được}

Đề tài đã nghiên cứu và tái hiện đầy đủ bài báo ``\BaiBaoGoc'' \cite{raut2026hybrid} từ MATLAB sang
Python. Các kết quả chính gồm:
\begin{itemize}
  \item \textbf{Về lý thuyết}: hệ thống hóa các kiến thức nền tảng của đề tài, gồm mã khối 3DES và
        AES ở chế độ CBC, đệm PKCS\#7, hệ hỗn loạn Logistic, mã dòng XOR, giấu tin LSB đa bit, và các
        tiêu chí đánh giá (MSE, PSNR, SSIM, NPCR, UACI, entropy, hệ số tương quan). Từ đó em rút ra
        công thức sai số kỳ vọng $(L^2-1)/6$ của phép nhúng $k$-LSB, giải thích được vì sao bài báo
        đạt $\mathrm{MSE} \approx 0.5$ và PSNR $\approx \SI{51.15}{dB}$.
  \item \textbf{Về cài đặt}: xây dựng thư viện lõi gồm ba thuật toán mã hóa theo mẫu Strategy, lớp
        giấu tin LSB 1--3 bit vectơ hóa hoàn toàn bằng NumPy, header 16 byte tự mô tả cho phép bên
        nhận giải mã chỉ từ ảnh stego và khóa, và bộ độ đo đánh giá kép. Hệ thống có 347 ca kiểm thử
        tự động, tất cả đều đạt.
  \item \textbf{Về tái hiện}: xác định và giải quyết nhất quán mười điểm mù kỹ thuật của bài báo.
        Trên toàn bộ 8000 ảnh Linnaeus 5 (\num{24000} lượt chạy), \textbf{100\%} ảnh bí mật được khôi
        phục chính xác từng bit. MSE ($0.4956$), PSNR (\SI{51.18}{dB}) và NPCR ($\approx 99.6\%$) khớp
        sát Bảng~2; thứ tự tốc độ Chaotic $<$ AES $<$ 3DES được giữ nguyên. Thời gian 3DES trên ảnh
        $246\times300$ (\SI{3588}{\micro s}) gần như trùng số liệu của bài báo (\SI{3552}{\micro s}).
  \item \textbf{Về phân tích}: giải thích được các con số ``bất thường'' trong Bảng~2. UACI thấp hơn
        $33.46\%$ là do phân bố mức xám của ảnh bí mật (giá trị kỳ vọng tính được là $30.41\%$);
        entropy $\approx 7.05$ thực chất là entropy của ảnh stego, trong khi entropy bản mã đạt
        $7.993$.
  \item \textbf{Về đánh giá an toàn mở rộng}: chỉ ra bằng thực nghiệm các hạn chế mà bài báo chưa
        nêu. Lớp Chaotic + PRNG bị phá hoàn toàn bởi tấn công biết bản rõ và không có tính khuếch tán
        (đổi một điểm ảnh chỉ đổi một byte bản mã). CBC với IV cố định chỉ khuếch tán về phía sau.
        Giấu tin LSB thay thế bị kiểm định $\chi^2$ phát hiện ở $99.84\%$ ảnh stego và bị phá hủy bởi
        nén JPEG hay nhiễu nhẹ.
  \item \textbf{Về sản phẩm}: xây dựng ứng dụng desktop bốn tab chạy ngoại tuyến, gồm mã hóa và giấu
        tin, giải mã kèm phòng thí nghiệm tấn công, so sánh ba thuật toán, và bảng điều khiển kết quả
        8000 ảnh. Ứng dụng được đóng gói thành tệp \code{.exe} chạy độc lập trên Windows.
\end{itemize}

Về câu hỏi nên chọn thuật toán nào, kết quả của báo cáo cho thấy chất lượng ảnh stego \emph{không
phụ thuộc} thuật toán mã hóa, chỉ phụ thuộc số bit nhúng. Trong ba lựa chọn, \textbf{AES-128} là
phương án cân bằng nhất: nhanh nhờ AES-NI, là chuẩn được công nhận rộng rãi, và chống được tấn công
biết bản rõ. Phương án Chaotic + PRNG của bài báo chỉ nhanh hơn khi mặt nạ được tính sẵn, và không đủ
an toàn cho ứng dụng thực tế ở dạng hiện tại.

\section{Hạn chế}

\begin{itemize}
  \item Do bài báo không công bố mã nguồn, khóa và nhiều chi tiết cài đặt, bản tái hiện chỉ có thể
        bám sát ở mức các đại lượng có thể suy luận được. Một số chênh lệch nhỏ (SSIM, entropy ảnh
        stego) chưa xác định được nguyên nhân chính xác.
  \item Thời gian mã hóa được đo trên một máy tính cụ thể (Intel Core i3-1005G1) bằng Python, nên chỉ
        có ý nghĩa so sánh tương đối với MATLAB.
  \item Các cải tiến đề xuất ở \bang{tab:improve} mới dừng ở mức phân tích, chưa được cài đặt và đánh
        giá đầy đủ trong khuôn khổ đề tài.
  \item Phần đánh giá phân tích giấu tin mới dùng kiểm định $\chi^2$; chưa thử các phương pháp mạnh
        hơn như phân tích RS \cite{fridrich2001} hay các bộ phân loại học sâu.
\end{itemize}

\section{Hướng phát triển}

\begin{itemize}
  \item \textbf{Nâng cấp lớp mật mã}: thay CBC bằng mã hóa có xác thực AES-GCM \cite{sp80038d} với
        nonce ngẫu nhiên cho mỗi ảnh, đưa header vào dữ liệu liên kết để phát hiện mọi chỉnh sửa; dẫn
        xuất khóa từ mật khẩu bằng Argon2 \cite{rfc9106}.
  \item \textbf{Cải tiến lớp hỗn loạn}: thiết kế lại theo các yêu cầu của Alvarez và Li
        \cite{alvarez2006}, gồm khóa bí mật đủ dài, dòng khóa phụ thuộc nonce và có vòng khuếch tán
        trên toàn ảnh; sau đó đánh giá lại bằng phân tích vi sai đúng định nghĩa.
  \item \textbf{Cải tiến lớp giấu tin}: thử nghiệm LSB matching \cite{mielikainen2006}, hoán vị vị
        trí nhúng bằng khóa, giấu tin thích nghi theo độ phức tạp vùng ảnh \cite{holub2014}; đánh giá
        bằng phân tích RS và các bộ phát hiện dựa trên học máy.
  \item \textbf{Tăng độ bền vững}: kết hợp mã sửa lỗi và nhúng trong miền DCT/DWT để thông điệp sống
        sót qua nén JPEG.
  \item \textbf{Mở rộng ứng dụng}: hỗ trợ ảnh bí mật màu, video và âm thanh như hướng phát triển mà
        bài báo gốc đề xuất.
\end{itemize}
```

### Reports/My_reports/Latex/chapters/phuluc.tex

- **Vị trí:** `Reports/My_reports/Latex/chapters/phuluc.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 68  |  **File 18/88**

```
% =====================================================================
\chapter{Hướng dẫn cài đặt và sử dụng chương trình}
\label{app:huongdan}
% =====================================================================

\section{Cài đặt môi trường}

Chương trình chạy trên Windows với Python 3.12. Từ thư mục \code{SOURCES}, tạo môi trường ảo và cài
các thư viện cần thiết:

\begin{lstlisting}[style=plain]
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
\end{lstlisting}

Bộ dữ liệu Linnaeus 5 được đặt trong thư mục \path{SOURCES/data/linnaeus5/}, gồm hai thư mục con
\code{train} và \code{test}, mỗi thư mục chứa năm lớp \code{berry}, \code{bird}, \code{dog},
\code{flower}, \code{other}. Cặp ảnh mẫu \code{cover.jpg} và \code{secret.png} nằm trong
\path{SOURCES/data/sample/}.

\section{Chạy kiểm thử và các kịch bản thực nghiệm}

\begin{lstlisting}[style=plain]
# 347 ca kiem thu tu dong
.\.venv\Scripts\pytest.exe -q
# Kich ban A (Hinh 4-5): ket qua trong results/single/
.\.venv\Scripts\python.exe -m scripts.run_single
# Kich ban B (Bang 2): ket qua trong results/*.csv
.\.venv\Scripts\python.exe -m scripts.run_benchmark --secret-size 156 156 --cache-chaotic-mask
\end{lstlisting}

Các tùy chọn dòng lệnh chính:
\begin{itemize}
  \item \code{--secret-size H W}: thay đổi kích thước ảnh bí mật (mặc định giữ $246\times300$);
  \item \code{--cache-chaotic-mask}: tính sẵn mặt nạ Chaotic, chỉ đo thời gian phép XOR;
  \item \code{--vary-key-per-image}: dùng khóa khác nhau cho mỗi ảnh trong benchmark;
  \item \code{--limit N}: chỉ chạy $N$ ảnh đầu tiên (chạy thử nhanh, chỉ \code{run\_benchmark});
  \item \code{--cover} (chỉ \code{run\_single}), \code{--secret}, \code{--config}: chỉ định ảnh phủ,
        ảnh bí mật, tệp cấu hình.
\end{itemize}

\section{Ứng dụng desktop}

\begin{lstlisting}[style=plain]
# chay giao dien
.\.venv\Scripts\python.exe app.py
# kiem tra khoi dong (tu dong dong cua so)
.\.venv\Scripts\python.exe app.py --smoke
# dong goi thanh dist\CT204_CryptoStego\
.\.venv\Scripts\pyinstaller.exe packaging\ct204_app.spec
\end{lstlisting}

Bản đóng gói chỉ cần giải nén thư mục \code{CT204\_CryptoStego} và chạy
\code{CT204\_CryptoStego.exe}, không cần cài Python. Ảnh stego luôn được lưu ở định dạng PNG; hệ thống
từ chối lưu JPEG vì nén mất dữ liệu sẽ phá hủy các bit LSB.

\section{Tái tạo hình ảnh và số liệu trong báo cáo}

Các hình và số liệu bổ sung trong Chương~\ref{chap:vandung} được sinh bởi các script trong thư mục
\path{Reports/My_reports/Latex/tools}. Chúng chạy bằng môi trường ảo của dự án và không sửa đổi mã
nguồn lõi:

\begin{lstlisting}[style=plain]
cd SOURCES
.\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\make_figures.py
.\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\make_theory_figures.py
.\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\run_experiments.py
\end{lstlisting}
```

### Reports/My_reports/Latex/frontmatter/biachinh.tex

- **Vị trí:** `Reports/My_reports/Latex/frontmatter/biachinh.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 48  |  **File 19/88**

```
% ============================== TRANG BÌA ==============================
\begin{titlepage}
\setstretch{1.15}%
\centering
\vspace*{-0.4cm}
{\fontsize{13}{17}\selectfont
 % khung viền đôi vẽ bằng TikZ (overlay: không chiếm chỗ trong dòng chữ)
 \begin{tikzpicture}[remember picture, overlay]
   \draw[line width=2.4pt]
     ($(current page.north west)+(2.4cm,-1.8cm)$) rectangle
     ($(current page.south east)+(-1.6cm,1.8cm)$);
   \draw[line width=0.7pt]
     ($(current page.north west)+(2.58cm,-1.98cm)$) rectangle
     ($(current page.south east)+(-1.78cm,1.98cm)$);
 \end{tikzpicture}%
 BỘ GIÁO DỤC VÀ ĐÀO TẠO\\
 \textbf{\TenTruong}\\
 \textbf{\TenKhoa}\par}
\vspace{4pt}
\includegraphics[width=2.7cm]{ornament}\par
\vspace{0.9cm}
\includegraphics[width=3.6cm]{logo_ctu}\par
\vspace{1.0cm}
{\fontsize{15}{20}\selectfont\bfseries
 BÁO CÁO ĐỒ ÁN HỌC PHẦN\\
 \TenHocPhan\ (\MaHocPhan)\par}
\vfill
{\fontsize{14}{18}\selectfont\bfseries ĐỀ TÀI\par}
\vspace{8pt}
{\fontsize{21}{28}\selectfont\bfseries
 \TenDeTaiDongMot\\ \TenDeTaiDongHai\par}
\vspace{6pt}
{\fontsize{13}{17}\selectfont\bfseries (\PhuDeDeTai)\par}
\vspace{8pt}
{\small\itshape Tái hiện và phân tích bài báo ``\BaiBaoGoc''\\
 (S.\,D.~Raut, S.\,P.~Ugale, D.\,M.~Chandwadkar --- ICITSC 2025)\par}
\vfill
{\fontsize{13}{18}\selectfont
\begin{tabular}{@{}l@{\hspace{2.2cm}}l@{}}
  \textbf{Giảng viên hướng dẫn} & \textbf{Sinh viên thực hiện}\\[2pt]
  \GiangVien & \SinhVien\\
             & MSSV: \MSSV\\
             & Ngành: \Nganh\ -- \Khoa
\end{tabular}\par}
\vspace{1.6cm}
{\fontsize{13}{17}\selectfont \NoiThoiGian\par}
\vspace*{-0.4cm}
\end{titlepage}
```

### Reports/My_reports/Latex/frontmatter/loicamon.tex

- **Vị trí:** `Reports/My_reports/Latex/frontmatter/loicamon.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 29  |  **File 20/88**

```
% ============================== LỜI CẢM ƠN ==============================
\chapter*{Lời cảm ơn}
\thispagestyle{empty}

Lời đầu tiên, em xin gửi lời cảm ơn chân thành đến quý thầy cô Trường Công nghệ Thông tin
và Truyền thông, Trường Đại học Cần Thơ, đã tận tình giảng dạy và truyền đạt cho em những
kiến thức nền tảng trong suốt quá trình học tập tại trường.

Đặc biệt, em xin bày tỏ lòng biết ơn sâu sắc đến cô \GiangVien, giảng viên phụ trách học
phần An toàn và Bảo mật Thông tin. Những bài giảng và sự hướng dẫn của cô đã giúp em hình
thành cách nhìn có hệ thống về mật mã học, từ các hệ mã khối kinh điển như DES, AES đến cách
đánh giá một lược đồ bảo mật bằng các tiêu chí định lượng. Đây chính là nền tảng để em có
thể đọc, phân tích và tái hiện lại bài báo khoa học được chọn làm đề tài.

Trong quá trình thực hiện, em đã cố gắng tìm hiểu kỹ bài báo gốc, cài đặt lại toàn bộ
hệ thống và kiểm chứng kết quả trên tập dữ liệu lớn. Tuy nhiên, do kiến thức và thời gian
còn hạn chế, báo cáo khó tránh khỏi những thiếu sót. Em rất mong nhận được sự góp ý của
quý thầy cô để em có thể hoàn thiện hơn.

Em xin chân thành cảm ơn!

\vspace{1cm}
\hfill
\begin{tabular}{c}
  \NoiThoiGian\\
  Sinh viên thực hiện\\[1.6cm]
  \textbf{\SinhVien}
\end{tabular}
\hspace*{0.8cm}
```

### Reports/My_reports/Latex/frontmatter/nhanxet.tex

- **Vị trí:** `Reports/My_reports/Latex/frontmatter/nhanxet.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 14  |  **File 21/88**

```
% ======================= NHẬN XÉT CỦA GIẢNG VIÊN =======================
\chapter*{Nhận xét của giảng viên}
\thispagestyle{empty}
\vspace{0.4cm}
\noindent
\foreach \i in {1,...,14}{%
  \rule{\linewidth}{0.4pt}\par\vspace{0.62cm}\noindent}
\vspace{0.6cm}
\hfill
\begin{tabular}{c}
  \NgayKy\\
  \textit{(Ký và ghi rõ họ tên)}
\end{tabular}
\hspace*{0.5cm}
```

### Reports/My_reports/Latex/frontmatter/viettat.tex

- **Vị trí:** `Reports/My_reports/Latex/frontmatter/viettat.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 45  |  **File 22/88**

```
% ========================= DANH MỤC TỪ VIẾT TẮT =========================
\chapter*{Danh mục từ viết tắt}
\addcontentsline{toc}{chapter}{DANH MỤC TỪ VIẾT TẮT}

{\small\setstretch{1.0}\renewcommand{\arraystretch}{1.12}
\begin{longtable}{@{}P{2.6cm}P{6.4cm}P{6.0cm}@{}}
\toprule
\thead{Viết tắt} & \thead{Tiếng Anh} & \thead{Tiếng Việt}\\
\midrule
\endfirsthead
\toprule
\thead{Viết tắt} & \thead{Tiếng Anh} & \thead{Tiếng Việt}\\
\midrule
\endhead
\bottomrule
\endfoot
AES     & Advanced Encryption Standard & Chuẩn mã hóa nâng cao\\
BER     & Bit Error Rate & Tỷ lệ lỗi bit\\
CBC     & Cipher Block Chaining & Chế độ móc xích khối mã\\
CIA     & Confidentiality, Integrity, Availability & Bí mật, toàn vẹn, sẵn sàng\\
CRC     & Cyclic Redundancy Check & Mã kiểm tra dư vòng\\
CSV     & Comma-Separated Values & Tệp dữ liệu phân tách bằng dấu phẩy\\
DES     & Data Encryption Standard & Chuẩn mã hóa dữ liệu\\
3DES    & Triple DES (TDEA) & Mã hóa DES ba lần\\
ECB     & Electronic Codebook & Chế độ sách mã điện tử\\
ECC     & Elliptic Curve Cryptography & Mật mã đường cong elliptic\\
EDE     & Encrypt--Decrypt--Encrypt & Mã hóa -- giải mã -- mã hóa\\
GUI     & Graphical User Interface & Giao diện đồ họa người dùng\\
IV      & Initialization Vector & Vectơ khởi tạo\\
JIT     & Just-In-Time compilation & Biên dịch tức thời\\
KPA     & Known-Plaintext Attack & Tấn công biết bản rõ\\
LSB     & Least Significant Bit & Bit ít quan trọng nhất\\
MITM    & Man-In-The-Middle & Tấn công người đứng giữa\\
MSE     & Mean Squared Error & Sai số bình phương trung bình\\
NIST    & National Institute of Standards and Technology & Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ\\
NPCR    & Number of Pixels Change Rate & Tỷ lệ số điểm ảnh thay đổi\\
PKCS    & Public-Key Cryptography Standards & Bộ tiêu chuẩn mật mã khóa công khai\\
PNG     & Portable Network Graphics & Định dạng ảnh nén không mất dữ liệu\\
PoV     & Pairs of Values & Cặp giá trị (kiểm định $\chi^2$)\\
PRNG    & Pseudo-Random Number Generator & Bộ sinh số giả ngẫu nhiên\\
PSNR    & Peak Signal-to-Noise Ratio & Tỷ số tín hiệu đỉnh trên nhiễu\\
SHA     & Secure Hash Algorithm & Thuật toán băm an toàn\\
SSIM    & Structural Similarity Index & Chỉ số tương đồng cấu trúc\\
UACI    & Unified Average Changing Intensity & Cường độ thay đổi trung bình hợp nhất\\
\end{longtable}}
```

### Reports/My_reports/Latex/main.aux

- **Vị trí:** `Reports/My_reports/Latex/main.aux`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 364  |  **File 23/88**

```
\relax 
\providecommand*\new@tpo@label[2]{}
\providecommand\hyper@newdestlabel[2]{}
\providecommand*\HyPL@Entry[1]{}
\ProvideDocumentCommand \xpg@aux {mm}{}
\HyPL@Entry{0<</S/r>>}
\@writefile{toc}{\xpg@aux {}{vietnamese}}
\pgfsyspdfmark {pgfid1}{15009462}{49200889}
\HyPL@Entry{1<</S/r>>}
\pgfsyspdfmark {pgfid2}{15009462}{49384760}
\HyPL@Entry{2<</S/r>>}
\HyPL@Entry{4<</S/r>>}
\citation{raut2026hybrid}
\citation{raut2026hybrid}
\@writefile{toc}{\contentsline {chapter}{DANH MỤC HÌNH}{iv}{section*.4}\protected@file@percent }
\citation{raut2026hybrid}
\@writefile{toc}{\contentsline {chapter}{DANH MỤC BẢNG}{vi}{section*.6}\protected@file@percent }
\gdef \LT@i {\LT@entry 
    {1}{79.97733pt}\LT@entry 
    {1}{194.09746pt}\LT@entry 
    {1}{176.71652pt}}
\@writefile{toc}{\contentsline {chapter}{DANH MỤC TỪ VIẾT TẮT}{vii}{chapter*.8}\protected@file@percent }
\citation{stallings2020,menezes1996}
\citation{kerckhoffs1883}
\citation{stallings2020}
\HyPL@Entry{11<</S/D>>}
\@writefile{toc}{\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Chương\ 1:\ Tổng quan về an toàn và bảo mật thông tin}}{Chương\ 1: Tổng quan về an toàn và bảo mật thông tin}}{1}{chapter.1}\protected@file@percent }
\@writefile{lof}{\addvspace {10\p@ }}
\@writefile{lot}{\addvspace {10\p@ }}
\newlabel{chap:tongquan}{{1}{1}{Tổng quan về an toàn và bảo mật thông tin}{chapter.1}{}}
\@writefile{toc}{\contentsline {section}{\numberline {1.1}Các khái niệm cơ bản}{1}{section.1.1}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {1.1.1}Mã hóa và giải mã}{1}{subsection.1.1.1}\protected@file@percent }
\newlabel{eq:enc-dec}{{1.1}{1}{Mã hóa và giải mã}{equation.1.1}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {1.1.2}Khóa mã hóa và nguyên lý Kerckhoffs}{1}{subsection.1.1.2}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {1.2}Các mục tiêu của an toàn thông tin}{1}{section.1.2}\protected@file@percent }
\citation{stallings2020}
\citation{sp80038a}
\citation{katz2020}
\@writefile{toc}{\contentsline {section}{\numberline {1.3}Các loại thuật toán mật mã}{2}{section.1.3}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {1.3.1}Mã hóa đối xứng}{2}{subsection.1.3.1}\protected@file@percent }
\citation{johnson1998,cheddad2010}
\citation{simmons1984}
\@writefile{toc}{\contentsline {subsection}{\numberline {1.3.2}Mã hóa bất đối xứng}{3}{subsection.1.3.2}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {1.3.3}Hàm băm mật mã}{3}{subsection.1.3.3}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {1.4}Giấu tin trong ảnh số}{3}{section.1.4}\protected@file@percent }
\newlabel{sec:giautin}{{1.4}{3}{Giấu tin trong ảnh số}{section.1.4}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {1.4.1}Khái niệm và mô hình}{3}{subsection.1.4.1}\protected@file@percent }
\citation{cheddad2010}
\citation{holub2014}
\citation{westfeld2000}
\citation{fridrich2001}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~1.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Mô hình tổng quát của một hệ giấu tin}}{4}{figure.caption.9}\protected@file@percent }
\providecommand*\caption@xref[2]{\@setref\relax\@undefined{#1}}
\newlabel{fig:stego-model}{{1.1}{4}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Mô hình tổng quát của một hệ giấu tin}{figure.caption.9}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {1.4.2}Các yêu cầu đối với một hệ giấu tin}{4}{subsection.1.4.2}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {1.4.3}Phân loại kỹ thuật giấu tin trong ảnh}{4}{subsection.1.4.3}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {1.4.4}Phân tích giấu tin}{4}{subsection.1.4.4}\protected@file@percent }
\citation{raut2026hybrid}
\@writefile{toc}{\contentsline {section}{\numberline {1.5}Mật mã học và giấu tin: hai lớp bảo vệ bổ sung cho nhau}{5}{section.1.5}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~1.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces So sánh mật mã học và giấu tin}}{5}{table.caption.10}\protected@file@percent }
\newlabel{tab:crypto-vs-stego}{{1.1}{5}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces So sánh mật mã học và giấu tin}{table.caption.10}{}}
\citation{raut2026hybrid}
\citation{chaladze2017}
\@writefile{toc}{\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Chương\ 2:\ Tổng quan về bài báo}}{Chương\ 2: Tổng quan về bài báo}}{6}{chapter.2}\protected@file@percent }
\@writefile{lof}{\addvspace {10\p@ }}
\@writefile{lot}{\addvspace {10\p@ }}
\newlabel{chap:baibao}{{2}{6}{Tổng quan về bài báo}{chapter.2}{}}
\@writefile{toc}{\contentsline {section}{\numberline {2.1}Mô tả bài báo}{6}{section.2.1}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~2.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Thông tin bài báo được tái hiện}}{6}{table.caption.11}\protected@file@percent }
\newlabel{tab:paper-info}{{2.1}{6}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Thông tin bài báo được tái hiện}{table.caption.11}{}}
\citation{sp80067}
\citation{bhargavan2016}
\citation{sp800131a}
\citation{fips197,daemen2002}
\@writefile{toc}{\contentsline {section}{\numberline {2.2}Vấn đề và giải pháp liên quan đến bài toán}{7}{section.2.2}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {2.2.1}Kiến thức cơ sở}{7}{subsection.2.2.1}\protected@file@percent }
\@writefile{toc}{\contentsline {subsubsection}{\numberline {a.}DES và Triple DES (3DES)}{7}{subsubsection.2.2.1.1}\protected@file@percent }
\newlabel{eq:3des}{{2.1}{7}{DES và Triple DES (3DES)}{equation.2.1}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~2.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Cấu trúc mã hóa 3DES theo trình tự EDE}}{7}{figure.caption.12}\protected@file@percent }
\newlabel{fig:3des}{{2.1}{7}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Cấu trúc mã hóa 3DES theo trình tự EDE}{figure.caption.12}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {b.}Chuẩn mã hóa nâng cao AES}{7}{subsubsection.2.2.1.2}\protected@file@percent }
\citation{sp80038a}
\citation{rfc5652}
\citation{shannon1949}
\citation{kocarev2001}
\citation{may1976}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {c.}Chế độ CBC và đệm PKCS\#7}{8}{subsubsection.2.2.1.3}\protected@file@percent }
\newlabel{eq:cbc}{{2.2}{8}{Chế độ CBC và đệm PKCS\#7}{equation.2.2}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~2.2:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Mã hóa ở chế độ CBC}}{8}{figure.caption.13}\protected@file@percent }
\newlabel{fig:cbc}{{2.2}{8}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Mã hóa ở chế độ CBC}{figure.caption.13}{}}
\citation{alvarez2006}
\citation{shannon1949}
\citation{katz2020}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {d.}Hệ hỗn loạn và ánh xạ Logistic}{9}{subsubsection.2.2.1.4}\protected@file@percent }
\newlabel{eq:logistic}{{2.3}{9}{Hệ hỗn loạn và ánh xạ Logistic}{equation.2.3}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~2.3:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Ánh xạ Logistic: (a) giản đồ rẽ nhánh theo $r$; (b) độ nhạy với điều kiện đầu}}{9}{figure.caption.14}\protected@file@percent }
\newlabel{fig:logistic}{{2.3}{9}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Ánh xạ Logistic: (a) giản đồ rẽ nhánh theo $r$; (b) độ nhạy với điều kiện đầu}{figure.caption.14}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {e.}Toán tử XOR và mã dòng}{9}{subsubsection.2.2.1.5}\protected@file@percent }
\newlabel{eq:twotime}{{2.4}{9}{Toán tử XOR và mã dòng}{equation.2.4}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {f.}Giấu tin LSB đa bit}{10}{subsubsection.2.2.1.6}\protected@file@percent }
\newlabel{eq:klsb}{{2.5}{10}{Giấu tin LSB đa bit}{equation.2.5}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~2.4:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Ví dụ nhúng 1-LSB và 3-LSB vào một giá trị kênh màu (ô tô màu là bit thông điệp)}}{10}{figure.caption.15}\protected@file@percent }
\newlabel{fig:lsb-example}{{2.4}{10}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Ví dụ nhúng 1-LSB và 3-LSB vào một giá trị kênh màu (ô tô màu là bit thông điệp)}{figure.caption.15}{}}
\newlabel{eq:lsb-mse}{{2.6}{10}{Giấu tin LSB đa bit}{equation.2.6}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {2.2.2}Tiêu chí đánh giá}{10}{subsection.2.2.2}\protected@file@percent }
\newlabel{sec:tieuchi}{{2.2.2}{10}{Tiêu chí đánh giá}{subsection.2.2.2}{}}
\citation{wang2004ssim}
\citation{wu2011npcr}
\citation{wu2011npcr}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {a.}Sai số bình phương trung bình và PSNR}{11}{subsubsection.2.2.2.1}\protected@file@percent }
\newlabel{eq:mse-psnr}{{2.7}{11}{Sai số bình phương trung bình và PSNR}{equation.2.7}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {b.}Chỉ số tương đồng cấu trúc SSIM}{11}{subsubsection.2.2.2.2}\protected@file@percent }
\newlabel{eq:ssim}{{2.8}{11}{Chỉ số tương đồng cấu trúc SSIM}{equation.2.8}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {c.}Phân tích histogram}{11}{subsubsection.2.2.2.3}\protected@file@percent }
\@writefile{toc}{\contentsline {subsubsection}{\numberline {d.}Phân tích vi sai: NPCR và UACI}{11}{subsubsection.2.2.2.4}\protected@file@percent }
\newlabel{eq:npcr}{{2.9}{11}{Phân tích vi sai: NPCR và UACI}{equation.2.9}{}}
\newlabel{eq:uaci}{{2.10}{11}{Phân tích vi sai: NPCR và UACI}{equation.2.10}{}}
\citation{shannon1948}
\citation{raut2026hybrid}
\citation{raut2026hybrid}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {e.}Entropy thông tin}{12}{subsubsection.2.2.2.5}\protected@file@percent }
\newlabel{eq:entropy}{{2.11}{12}{Entropy thông tin}{equation.2.11}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {f.}Hệ số tương quan}{12}{subsubsection.2.2.2.6}\protected@file@percent }
\newlabel{eq:corr}{{2.12}{12}{Hệ số tương quan}{equation.2.12}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {g.}Thời gian mã hóa}{12}{subsubsection.2.2.2.7}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {2.2.3}Kỹ thuật áp dụng trong bài báo}{12}{subsection.2.2.3}\protected@file@percent }
\@writefile{toc}{\contentsline {subsubsection}{\numberline {a.}Kiến trúc tổng thể}{12}{subsubsection.2.2.3.1}\protected@file@percent }
\citation{raut2026hybrid}
\citation{raut2026hybrid}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~2.5:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Sơ đồ khối của hệ mật mã -- giấu tin kết hợp (vẽ lại theo Hình~1 của bài báo \cite  {raut2026hybrid})}}{13}{figure.caption.16}\protected@file@percent }
\newlabel{fig:paper-arch}{{2.5}{13}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Sơ đồ khối của hệ mật mã -- giấu tin kết hợp (vẽ lại theo Hình~1 của bài báo \cite {raut2026hybrid})}{figure.caption.16}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {b.}Phương pháp 3DES-LSB}{13}{subsubsection.2.2.3.2}\protected@file@percent }
\@writefile{toc}{\contentsline {subsubsection}{\numberline {c.}Phương pháp AES-LSB}{13}{subsubsection.2.2.3.3}\protected@file@percent }
\@writefile{toc}{\contentsline {subsubsection}{\numberline {d.}Phương pháp Chaotic + PRNG Masking}{13}{subsubsection.2.2.3.4}\protected@file@percent }
\newlabel{eq:chaotic}{{2.13}{13}{Phương pháp Chaotic + PRNG Masking}{equation.2.13}{}}
\citation{raut2026hybrid}
\citation{raut2026hybrid}
\citation{chaladze2017}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~2.6:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Lớp mã hóa Chaotic + PRNG Masking (vẽ lại theo Hình~2 của bài báo \cite  {raut2026hybrid})}}{14}{figure.caption.17}\protected@file@percent }
\newlabel{fig:paper-chaotic}{{2.6}{14}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Lớp mã hóa Chaotic + PRNG Masking (vẽ lại theo Hình~2 của bài báo \cite {raut2026hybrid})}{figure.caption.17}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {e.}So sánh ba phương pháp}{14}{subsubsection.2.2.3.5}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~2.2:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces So sánh ba phương pháp trong bài báo (theo Bảng~1 của \cite  {raut2026hybrid})}}{14}{table.caption.18}\protected@file@percent }
\newlabel{tab:paper-table1}{{2.2}{14}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces So sánh ba phương pháp trong bài báo (theo Bảng~1 của \cite {raut2026hybrid})}{table.caption.18}{}}
\@writefile{toc}{\contentsline {subsubsection}{\numberline {f.}Thực nghiệm và kết quả công bố}{14}{subsubsection.2.2.3.6}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~2.3:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Kết quả công bố trong Bảng~2 của bài báo (trung bình trên 8000 ảnh)}}{15}{table.caption.19}\protected@file@percent }
\newlabel{tab:paper-table2}{{2.3}{15}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Kết quả công bố trong Bảng~2 của bài báo (trung bình trên 8000 ảnh)}{table.caption.19}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {2.2.4}Ưu nhược điểm của giải pháp đề xuất}{15}{subsection.2.2.4}\protected@file@percent }
\@writefile{toc}{\contentsline {subsubsection}{\numberline {a.}Ưu điểm}{15}{subsubsection.2.2.4.1}\protected@file@percent }
\@writefile{toc}{\contentsline {subsubsection}{\numberline {b.}Nhược điểm và các điểm chưa rõ}{15}{subsubsection.2.2.4.2}\protected@file@percent }
\citation{pycryptodome}
\citation{harris2020numpy}
\citation{lam2015numba}
\citation{bradski2000}
\citation{vanderwalt2014}
\@writefile{toc}{\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Chương\ 3:\ Vận dụng kỹ thuật trong báo cáo môn học}}{Chương\ 3: Vận dụng kỹ thuật trong báo cáo môn học}}{17}{chapter.3}\protected@file@percent }
\@writefile{lof}{\addvspace {10\p@ }}
\@writefile{lot}{\addvspace {10\p@ }}
\newlabel{chap:vandung}{{3}{17}{Vận dụng kỹ thuật trong báo cáo môn học}{chapter.3}{}}
\@writefile{toc}{\contentsline {section}{\numberline {3.1}Mục tiêu và phạm vi tái hiện}{17}{section.3.1}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {3.2}Kiến trúc và luồng xử lý hệ thống}{17}{section.3.2}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {3.2.1}Công nghệ sử dụng}{17}{subsection.3.2.1}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Công nghệ và thư viện sử dụng}}{18}{table.caption.20}\protected@file@percent }
\newlabel{tab:tech}{{3.1}{18}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Công nghệ và thư viện sử dụng}{table.caption.20}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.2.2}Kiến trúc phân lớp}{18}{subsection.3.2.2}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Kiến trúc phân lớp của hệ thống tái hiện}}{19}{figure.caption.21}\protected@file@percent }
\newlabel{fig:architecture}{{3.1}{19}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Kiến trúc phân lớp của hệ thống tái hiện}{figure.caption.21}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.2.3}Luồng xử lý phía gửi và phía nhận}{19}{subsection.3.2.3}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.2:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Luồng xử lý gửi -- nhận của hệ thống}}{19}{figure.caption.22}\protected@file@percent }
\newlabel{fig:flow}{{3.2}{19}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Luồng xử lý gửi -- nhận của hệ thống}{figure.caption.22}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.2.4}Cấu trúc mã nguồn}{19}{subsection.3.2.4}\protected@file@percent }
\newlabel{lst:tree}{{3.1}{19}{Cấu trúc thư mục mã nguồn}{lstlisting.3.1}{}}
\@writefile{lol}{\contentsline {lstlisting}{\numberline {3.1}{\ignorespaces Cấu trúc thư mục mã nguồn}}{19}{lstlisting.3.1}\protected@file@percent }
\gdef \LT@ii {\LT@entry 
    {1}{42.98866pt}\LT@entry 
    {1}{171.3356pt}\LT@entry 
    {1}{236.46748pt}}
\@writefile{toc}{\contentsline {section}{\numberline {3.3}Giải quyết các điểm mù kỹ thuật của bài báo}{20}{section.3.3}\protected@file@percent }
\newlabel{sec:diemmu}{{3.3}{20}{Giải quyết các điểm mù kỹ thuật của bài báo}{section.3.3}{}}
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.2:}{\ignorespaces Mười điểm mù kỹ thuật và quyết định thiết kế đã chọn}}{20}{table.3.2}\protected@file@percent }
\newlabel{tab:bm}{{3.2}{20}{Mười điểm mù kỹ thuật và quyết định thiết kế đã chọn}{table.3.2}{}}
\@writefile{toc}{\contentsline {paragraph}{BM-01 -- Nghịch lý dung lượng 1-LSB và 3-LSB.}{21}{section*.23}\protected@file@percent }
\@writefile{toc}{\contentsline {paragraph}{BM-06 -- Header tự mô tả cho phép trích xuất ``mù''.}{21}{section*.24}\protected@file@percent }
\@writefile{toc}{\contentsline {paragraph}{BM-08 -- Hai nhóm độ đo an toàn.}{21}{section*.25}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {3.4}Cài đặt các thành phần chính}{22}{section.3.4}\protected@file@percent }
\newlabel{sec:caidat}{{3.4}{22}{Cài đặt các thành phần chính}{section.3.4}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.4.1}Sinh khóa tất định có phân tách miền}{22}{subsection.3.4.1}\protected@file@percent }
\newlabel{lst:derive}{{3.2}{22}{Hàm dẫn xuất byte tất định có phân tách miền (\code {crypto/base.py})}{lstlisting.3.2}{}}
\@writefile{lol}{\contentsline {lstlisting}{\numberline {3.2}{\ignorespaces Hàm dẫn xuất byte tất định có phân tách miền (\texttt  {\small  \let \_\textunderscore \allowbreak  crypto/base.py})}}{22}{lstlisting.3.2}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {3.4.2}Mã hóa 3DES và AES ở chế độ CBC}{22}{subsection.3.4.2}\protected@file@percent }
\newlabel{lst:des3}{{3.3}{22}{Lớp mã hóa 3DES-CBC (\code {crypto/des3\_cipher.py}, rút gọn)}{lstlisting.3.3}{}}
\@writefile{lol}{\contentsline {lstlisting}{\numberline {3.3}{\ignorespaces Lớp mã hóa 3DES-CBC (\texttt  {\small  \let \_\textunderscore \allowbreak  crypto/des3\_cipher.py}, rút gọn)}}{22}{lstlisting.3.3}\protected@file@percent }
\citation{lam2015numba}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.4.3}Mã hóa hỗn loạn Chaotic + PRNG}{23}{subsection.3.4.3}\protected@file@percent }
\newlabel{lst:chaotic}{{3.4}{23}{Sinh mặt nạ hỗn loạn và mã hóa XOR (\code {crypto/chaotic\_cipher.py}, rút gọn)}{lstlisting.3.4}{}}
\@writefile{lol}{\contentsline {lstlisting}{\numberline {3.4}{\ignorespaces Sinh mặt nạ hỗn loạn và mã hóa XOR (\texttt  {\small  \let \_\textunderscore \allowbreak  crypto/chaotic\_cipher.py}, rút gọn)}}{23}{lstlisting.3.4}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {3.4.4}Giao thức header 16 byte}{23}{subsection.3.4.4}\protected@file@percent }
\newlabel{sec:header}{{3.4.4}{23}{Giao thức header 16 byte}{subsection.3.4.4}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.3:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Cấu trúc header 16 byte (trên) và bố cục nhúng trên mảng kênh màu trải phẳng (dưới)}}{24}{figure.caption.26}\protected@file@percent }
\newlabel{fig:header}{{3.3}{24}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Cấu trúc header 16 byte (trên) và bố cục nhúng trên mảng kênh màu trải phẳng (dưới)}{figure.caption.26}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.4.5}Nhúng và trích xuất LSB vectơ hóa}{24}{subsection.3.4.5}\protected@file@percent }
\newlabel{eq:scaleup}{{3.1}{24}{Nhúng và trích xuất LSB vectơ hóa}{equation.3.1}{}}
\newlabel{lst:lsb}{{3.5}{24}{Ghi và đọc $k$ bit thấp theo kiểu vectơ hóa (\code {stego/lsb.py})}{lstlisting.3.5}{}}
\@writefile{lol}{\contentsline {lstlisting}{\numberline {3.5}{\ignorespaces Ghi và đọc $k$ bit thấp theo kiểu vectơ hóa (\texttt  {\small  \let \_\textunderscore \allowbreak  stego/lsb.py})}}{24}{lstlisting.3.5}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {3.4.6}Đo lường và đánh giá}{25}{subsection.3.4.6}\protected@file@percent }
\newlabel{lst:enctime}{{3.6}{25}{Đo thời gian mã hóa (\code {metrics/security.py}, rút gọn)}{lstlisting.3.6}{}}
\@writefile{lol}{\contentsline {lstlisting}{\numberline {3.6}{\ignorespaces Đo thời gian mã hóa (\texttt  {\small  \let \_\textunderscore \allowbreak  metrics/security.py}, rút gọn)}}{25}{lstlisting.3.6}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {3.5}Giao diện ứng dụng desktop}{25}{section.3.5}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {3.5.1}Tổng quan}{25}{subsection.3.5.1}\protected@file@percent }
\@writefile{toc}{\contentsline {subsection}{\numberline {3.5.2}Tab 1 -- Mã hóa và giấu tin}{25}{subsection.3.5.2}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.4:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tab 1 -- mã hóa AES-128 và giấu ảnh $246\times 300$ (tự động chọn 3-LSB và phóng to ảnh phủ lên $257\times 257$)}}{26}{figure.caption.27}\protected@file@percent }
\newlabel{fig:ui-tab1}{{3.4}{26}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Tab 1 -- mã hóa AES-128 và giấu ảnh $246\times 300$ (tự động chọn 3-LSB và phóng to ảnh phủ lên $257\times 257$)}{figure.caption.27}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.5.3}Tab 2 -- Giải mã và phòng thí nghiệm tấn công}{26}{subsection.3.5.3}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.5:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tab 2 -- kiểm tra header và phòng thí nghiệm tấn công}}{27}{figure.caption.28}\protected@file@percent }
\newlabel{fig:ui-tab2}{{3.5}{27}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Tab 2 -- kiểm tra header và phòng thí nghiệm tấn công}{figure.caption.28}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.5.4}Tab 3 -- So sánh ba thuật toán}{27}{subsection.3.5.4}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.6:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tab 3 -- so sánh 3DES, AES và Chaotic trên cùng một cặp ảnh}}{28}{figure.caption.29}\protected@file@percent }
\newlabel{fig:ui-tab3}{{3.6}{28}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Tab 3 -- so sánh 3DES, AES và Chaotic trên cùng một cặp ảnh}{figure.caption.29}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.5.5}Tab 4 -- Bảng điều khiển kết quả 8000 ảnh}{28}{subsection.3.5.5}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.7:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tab 4 -- bảng điều khiển đối chiếu kết quả 8000 ảnh với Bảng~2 của bài báo}}{28}{figure.caption.30}\protected@file@percent }
\newlabel{fig:ui-tab4}{{3.7}{28}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Tab 4 -- bảng điều khiển đối chiếu kết quả 8000 ảnh với Bảng~2 của bài báo}{figure.caption.30}{}}
\citation{chaladze2017}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.5.6}Đóng gói thành tệp thực thi}{29}{subsection.3.5.6}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {3.6}Kiểm thử phần mềm}{29}{section.3.6}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.3:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Thống kê các ca kiểm thử tự động}}{29}{table.caption.31}\protected@file@percent }
\newlabel{tab:tests}{{3.3}{29}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Thống kê các ca kiểm thử tự động}{table.caption.31}{}}
\@writefile{toc}{\contentsline {section}{\numberline {3.7}Kết quả thực nghiệm}{30}{section.3.7}\protected@file@percent }
\newlabel{sec:ketqua}{{3.7}{30}{Kết quả thực nghiệm}{section.3.7}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.7.1}Dữ liệu, môi trường và kịch bản thực nghiệm}{30}{subsection.3.7.1}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.8:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Một số ảnh phủ của bộ dữ liệu Linnaeus 5 (mỗi hàng là một lớp)}}{30}{figure.caption.32}\protected@file@percent }
\newlabel{fig:linnaeus}{{3.8}{30}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Một số ảnh phủ của bộ dữ liệu Linnaeus 5 (mỗi hàng là một lớp)}{figure.caption.32}{}}
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.4:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Môi trường thực nghiệm}}{30}{table.caption.33}\protected@file@percent }
\newlabel{tab:env}{{3.4}{30}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Môi trường thực nghiệm}{table.caption.33}{}}
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.5:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Hai kịch bản thực nghiệm}}{31}{table.caption.34}\protected@file@percent }
\newlabel{tab:scenarios}{{3.5}{31}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Hai kịch bản thực nghiệm}{table.caption.34}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.7.2}Kết quả trên một cặp ảnh mẫu}{31}{subsection.3.7.2}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.9:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tái hiện Hình~4 của bài báo: ảnh phủ, ảnh bí mật và histogram tương ứng}}{32}{figure.caption.35}\protected@file@percent }
\newlabel{fig:fig4}{{3.9}{32}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Tái hiện Hình~4 của bài báo: ảnh phủ, ảnh bí mật và histogram tương ứng}{figure.caption.35}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.10:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tái hiện Hình~5 của bài báo: bản mã, histogram bản mã và histogram ảnh stego của 3DES-LSB, AES-LSB và Chaotic-LSB (ảnh bí mật $246\times 300$)}}{33}{figure.caption.36}\protected@file@percent }
\newlabel{fig:fig5}{{3.10}{33}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Tái hiện Hình~5 của bài báo: bản mã, histogram bản mã và histogram ảnh stego của 3DES-LSB, AES-LSB và Chaotic-LSB (ảnh bí mật $246\times 300$)}{figure.caption.36}{}}
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.6:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Kết quả kịch bản A -- ảnh bí mật $246\times 300$, 3-LSB, ảnh phủ $257\times 257$}}{33}{table.caption.37}\protected@file@percent }
\newlabel{tab:single}{{3.6}{33}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Kết quả kịch bản A -- ảnh bí mật $246\times 300$, 3-LSB, ảnh phủ $257\times 257$}{table.caption.37}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.11:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Độ méo do nhúng: ảnh phủ, ảnh stego, sai khác tuyệt đối đã khuếch đại và mặt phẳng bit thấp nhất (kênh R) ở hai mức tải tin}}{34}{figure.caption.38}\protected@file@percent }
\newlabel{fig:distortion}{{3.11}{34}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Độ méo do nhúng: ảnh phủ, ảnh stego, sai khác tuyệt đối đã khuếch đại và mặt phẳng bit thấp nhất (kênh R) ở hai mức tải tin}{figure.caption.38}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.7.3}Chất lượng thị giác trên 8000 ảnh}{34}{subsection.3.7.3}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.7:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Chất lượng thị giác trung bình trên 8000 ảnh (độ lệch chuẩn trong ngoặc)}}{35}{table.caption.39}\protected@file@percent }
\newlabel{tab:visual}{{3.7}{35}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Chất lượng thị giác trung bình trên 8000 ảnh (độ lệch chuẩn trong ngoặc)}{table.caption.39}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.12:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces So sánh MSE, PSNR, SSIM trung bình giữa bài báo và kết quả tái hiện}}{35}{figure.caption.40}\protected@file@percent }
\newlabel{fig:visual}{{3.12}{35}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces So sánh MSE, PSNR, SSIM trung bình giữa bài báo và kết quả tái hiện}{figure.caption.40}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.13:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phân bố PSNR và SSIM trên 8000 ảnh (đường chấm: PSNR lý thuyết khi lấp đầy 100\% 1-LSB)}}{35}{figure.caption.41}\protected@file@percent }
\newlabel{fig:psnr-dist}{{3.13}{35}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Phân bố PSNR và SSIM trên 8000 ảnh (đường chấm: PSNR lý thuyết khi lấp đầy 100\% 1-LSB)}{figure.caption.41}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.7.4}Độ an toàn thống kê của bản mã}{36}{subsection.3.7.4}\protected@file@percent }
\newlabel{sec:ketqua-antoan}{{3.7.4}{36}{Độ an toàn thống kê của bản mã}{subsection.3.7.4}{}}
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.8:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Hai nhóm độ đo an toàn trung bình trên 8000 ảnh (ảnh bí mật $156\times 156$)}}{36}{table.caption.42}\protected@file@percent }
\newlabel{tab:enc-metrics}{{3.8}{36}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Hai nhóm độ đo an toàn trung bình trên 8000 ảnh (ảnh bí mật $156\times 156$)}{table.caption.42}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.14:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Hai nhóm độ đo: bản mã (\texttt  {\small  \let \_\textunderscore \allowbreak  *\_enc}) và ảnh stego (\texttt  {\small  \let \_\textunderscore \allowbreak  *\_stego})}}{37}{figure.caption.43}\protected@file@percent }
\newlabel{fig:dual}{{3.14}{37}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Hai nhóm độ đo: bản mã (\code {*\_enc}) và ảnh stego (\code {*\_stego})}{figure.caption.43}{}}
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.9:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tương quan điểm ảnh kề, entropy và kiểm định $\mitchi ^2$ tính đều ($156\times 156$)}}{38}{table.caption.44}\protected@file@percent }
\newlabel{tab:adjacent}{{3.9}{38}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Tương quan điểm ảnh kề, entropy và kiểm định $\chi ^2$ tính đều ($156\times 156$)}{table.caption.44}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.15:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phân bố cặp điểm ảnh kề theo chiều ngang (3000 cặp ngẫu nhiên)}}{38}{figure.caption.45}\protected@file@percent }
\newlabel{fig:scatter}{{3.15}{38}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Phân bố cặp điểm ảnh kề theo chiều ngang (3000 cặp ngẫu nhiên)}{figure.caption.45}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.7.5}Hiệu năng tốc độ mã hóa}{38}{subsection.3.7.5}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.10:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Thời gian mã hóa ($\mitmu $s) -- kịch bản B: 8000 lượt mỗi thuật toán}}{38}{table.caption.46}\protected@file@percent }
\newlabel{tab:enctime}{{3.10}{38}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Thời gian mã hóa ($\mu $s) -- kịch bản B: 8000 lượt mỗi thuật toán}{table.caption.46}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.16:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Thời gian mã hóa: bài báo và kết quả tái hiện (thang logarit)}}{39}{figure.caption.47}\protected@file@percent }
\newlabel{fig:enctime}{{3.16}{39}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Thời gian mã hóa: bài báo và kết quả tái hiện (thang logarit)}{figure.caption.47}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.17:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phân bố thời gian mã hóa trên 8000 lượt chạy của mỗi thuật toán}}{39}{figure.caption.48}\protected@file@percent }
\newlabel{fig:enctime-dist}{{3.17}{39}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Phân bố thời gian mã hóa trên 8000 lượt chạy của mỗi thuật toán}{figure.caption.48}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.7.6}Phân tích theo lớp ảnh phủ}{40}{subsection.3.7.6}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.18:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces SSIM và entropy ảnh stego theo 5 lớp ảnh phủ của Linnaeus 5}}{40}{figure.caption.49}\protected@file@percent }
\newlabel{fig:class}{{3.18}{40}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces SSIM và entropy ảnh stego theo 5 lớp ảnh phủ của Linnaeus 5}{figure.caption.49}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.7.7}Đối chiếu tổng hợp với Bảng 2 của bài báo}{40}{subsection.3.7.7}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.11:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Đối chiếu Bảng~2 của bài báo (BB) với kết quả tái hiện (TH) trên 8000 ảnh}}{41}{table.caption.50}\protected@file@percent }
\newlabel{tab:compare-all}{{3.11}{41}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Đối chiếu Bảng~2 của bài báo (BB) với kết quả tái hiện (TH) trên 8000 ảnh}{table.caption.50}{}}
\@writefile{toc}{\contentsline {section}{\numberline {3.8}Phân tích an toàn mở rộng}{41}{section.3.8}\protected@file@percent }
\newlabel{sec:antoan-morong}{{3.8}{41}{Phân tích an toàn mở rộng}{section.3.8}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.8.1}Độ nhạy khóa}{41}{subsection.3.8.1}\protected@file@percent }
\citation{wu2011npcr}
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.12:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Độ nhạy khóa: so sánh bản mã của khóa đúng và khóa bị thay đổi rất nhỏ}}{42}{table.caption.51}\protected@file@percent }
\newlabel{tab:keysens}{{3.12}{42}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Độ nhạy khóa: so sánh bản mã của khóa đúng và khóa bị thay đổi rất nhỏ}{table.caption.51}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.8.2}Độ nhạy bản rõ -- phân tích vi sai đúng định nghĩa}{42}{subsection.3.8.2}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.13:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Độ nhạy bản rõ: NPCR/UACI (\%) giữa hai bản mã khi ảnh bí mật đổi đúng một điểm ảnh}}{42}{table.caption.52}\protected@file@percent }
\newlabel{tab:plainsens}{{3.13}{42}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Độ nhạy bản rõ: NPCR/UACI (\%) giữa hai bản mã khi ảnh bí mật đổi đúng một điểm ảnh}{table.caption.52}{}}
\citation{alvarez2006}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.8.3}Tấn công biết bản rõ lên lớp Chaotic + PRNG}{43}{subsection.3.8.3}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.19:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tấn công biết bản rõ: lớp Chaotic + PRNG bị phá hoàn toàn, AES-CBC không bị ảnh hưởng}}{43}{figure.caption.53}\protected@file@percent }
\newlabel{fig:kpa}{{3.19}{43}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Tấn công biết bản rõ: lớp Chaotic + PRNG bị phá hoàn toàn, AES-CBC không bị ảnh hưởng}{figure.caption.53}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.8.4}Khả năng chống chỉnh sửa}{44}{subsection.3.8.4}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.14:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phản ứng của hệ thống trước các kịch bản tấn công/chỉnh sửa ảnh stego}}{44}{table.caption.54}\protected@file@percent }
\newlabel{tab:tamper}{{3.14}{44}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Phản ứng của hệ thống trước các kịch bản tấn công/chỉnh sửa ảnh stego}{table.caption.54}{}}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.20:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Ảnh khôi phục dưới các kịch bản tấn công (cột cuối: bị chặn ngay ở bước kiểm tra header)}}{45}{figure.caption.55}\protected@file@percent }
\newlabel{fig:tamper}{{3.20}{45}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Ảnh khôi phục dưới các kịch bản tấn công (cột cuối: bị chặn ngay ở bước kiểm tra header)}{figure.caption.55}{}}
\citation{westfeld2000}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.8.5}Khả năng bị phát hiện bởi phân tích giấu tin}{46}{subsection.3.8.5}\protected@file@percent }
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.21:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Mặt phẳng bit thấp nhất (kênh R) của ảnh phủ và ảnh stego}}{46}{figure.caption.56}\protected@file@percent }
\newlabel{fig:lsb-plane}{{3.21}{46}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Mặt phẳng bit thấp nhất (kênh R) của ảnh phủ và ảnh stego}{figure.caption.56}{}}
\citation{sp80038d}
\citation{rfc9106}
\citation{mielikainen2006}
\citation{holub2014}
\@writefile{lof}{\contentsline {figure}{\numberline {Hình~3.22:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phân bố giá trị $p$ của kiểm định $\mitchi ^2$ cặp giá trị trên 8000 ảnh phủ và 8000 ảnh stego (đường đứt: ngưỡng $p = 0.95$)}}{47}{figure.caption.57}\protected@file@percent }
\newlabel{fig:chi2}{{3.22}{47}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Phân bố giá trị $p$ của kiểm định $\chi ^2$ cặp giá trị trên 8000 ảnh phủ và 8000 ảnh stego (đường đứt: ngưỡng $p = 0.95$)}{figure.caption.57}{}}
\@writefile{toc}{\contentsline {subsection}{\numberline {3.8.6}Tổng hợp đánh giá và đề xuất cải tiến}{47}{subsection.3.8.6}\protected@file@percent }
\@writefile{lot}{\contentsline {table}{\numberline {Bảng~3.15:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Các hạn chế đã kiểm chứng và đề xuất cải tiến}}{48}{table.caption.58}\protected@file@percent }
\newlabel{tab:improve}{{3.15}{48}{\texorpdfstring {\xpg@aux {\xpg@current@opts }{\languagename }}{}\ignorespaces Các hạn chế đã kiểm chứng và đề xuất cải tiến}{table.caption.58}{}}
\citation{raut2026hybrid}
\@writefile{toc}{\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Chương\ 4:\ Kết luận}}{Chương\ 4: Kết luận}}{49}{chapter.4}\protected@file@percent }
\@writefile{lof}{\addvspace {10\p@ }}
\@writefile{lot}{\addvspace {10\p@ }}
\newlabel{chap:ketluan}{{4}{49}{Kết luận}{chapter.4}{}}
\@writefile{toc}{\contentsline {section}{\numberline {4.1}Kết quả đạt được}{49}{section.4.1}\protected@file@percent }
\citation{fridrich2001}
\citation{sp80038d}
\citation{rfc9106}
\citation{alvarez2006}
\citation{mielikainen2006}
\citation{holub2014}
\bibstyle{unsrtnat}
\bibdata{references}
\@writefile{toc}{\contentsline {section}{\numberline {4.2}Hạn chế}{50}{section.4.2}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {4.3}Hướng phát triển}{50}{section.4.3}\protected@file@percent }
\bibcite{raut2026hybrid}{{1}{2026}{{Raut et~al.}}{{Raut, Ugale, and Chandwadkar}}}
\bibcite{stallings2020}{{2}{2020}{{Stallings}}{{}}}
\bibcite{menezes1996}{{3}{1996}{{Menezes et~al.}}{{Menezes, van Oorschot, and Vanstone}}}
\bibcite{kerckhoffs1883}{{4}{1883}{{Kerckhoffs}}{{}}}
\bibcite{sp80038a}{{5}{2001}{{Dworkin}}{{}}}
\bibcite{katz2020}{{6}{2020}{{Katz and Lindell}}{{}}}
\bibcite{johnson1998}{{7}{1998}{{Johnson and Jajodia}}{{}}}
\bibcite{cheddad2010}{{8}{2010}{{Cheddad et~al.}}{{Cheddad, Condell, Curran, and Mc~Kevitt}}}
\bibcite{simmons1984}{{9}{1984}{{Simmons}}{{}}}
\bibcite{holub2014}{{10}{2014}{{Holub et~al.}}{{Holub, Fridrich, and Denemark}}}
\bibcite{westfeld2000}{{11}{2000}{{Westfeld and Pfitzmann}}{{}}}
\bibcite{fridrich2001}{{12}{2001}{{Fridrich et~al.}}{{Fridrich, Goljan, and Du}}}
\bibcite{chaladze2017}{{13}{2017}{{Chaladze and Kalatozishvili}}{{}}}
\@writefile{toc}{\contentsline {chapter}{TÀI LIỆU THAM KHẢO}{51}{chapter*.59}\protected@file@percent }
\bibcite{sp80067}{{14}{2017}{{Barker and Mouha}}{{}}}
\bibcite{bhargavan2016}{{15}{2016}{{Bhargavan and Leurent}}{{}}}
\bibcite{sp800131a}{{16}{2019}{{Barker and Roginsky}}{{}}}
\bibcite{fips197}{{17}{2001}{{National Institute of Standards and Technology}}{{}}}
\bibcite{daemen2002}{{18}{2002}{{Daemen and Rijmen}}{{}}}
\bibcite{rfc5652}{{19}{2009}{{Housley}}{{}}}
\bibcite{shannon1949}{{20}{1949}{{Shannon}}{{}}}
\bibcite{kocarev2001}{{21}{2001}{{Kocarev}}{{}}}
\bibcite{may1976}{{22}{1976}{{May}}{{}}}
\bibcite{alvarez2006}{{23}{2006}{{Alvarez and Li}}{{}}}
\bibcite{wang2004ssim}{{24}{2004}{{Wang et~al.}}{{Wang, Bovik, Sheikh, and Simoncelli}}}
\bibcite{wu2011npcr}{{25}{2011}{{Wu et~al.}}{{Wu, Noonan, and Agaian}}}
\bibcite{shannon1948}{{26}{1948}{{Shannon}}{{}}}
\bibcite{pycryptodome}{{27}{2024}{{Eijs}}{{}}}
\bibcite{harris2020numpy}{{28}{2020}{{Harris et~al.}}{{Harris, Millman, van~der Walt, et~al.}}}
\bibcite{lam2015numba}{{29}{2015}{{Lam et~al.}}{{Lam, Pitrou, and Seibert}}}
\bibcite{bradski2000}{{30}{2000}{{Bradski}}{{}}}
\bibcite{vanderwalt2014}{{31}{2014}{{van~der Walt et~al.}}{{van~der Walt, Sch{\"o}nberger, Nunez-Iglesias, et~al.}}}
\bibcite{sp80038d}{{32}{2007}{{Dworkin}}{{}}}
\bibcite{rfc9106}{{33}{2021}{{Biryukov et~al.}}{{Biryukov, Dinu, Khovratovich, and Josefsson}}}
\bibcite{mielikainen2006}{{34}{2006}{{Mielikainen}}{{}}}
\@writefile{toc}{\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Phụ lục\ A:\ Hướng dẫn cài đặt và sử dụng chương trình}}{Phụ lục\ A: Hướng dẫn cài đặt và sử dụng chương trình}}{54}{appendix.A}\protected@file@percent }
\@writefile{lof}{\addvspace {10\p@ }}
\@writefile{lot}{\addvspace {10\p@ }}
\newlabel{app:huongdan}{{A}{54}{Hướng dẫn cài đặt và sử dụng chương trình}{appendix.A}{}}
\@writefile{toc}{\contentsline {section}{\numberline {A.1}Cài đặt môi trường}{54}{appendix.A.1}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {A.2}Chạy kiểm thử và các kịch bản thực nghiệm}{54}{appendix.A.2}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {A.3}Ứng dụng desktop}{54}{appendix.A.3}\protected@file@percent }
\@writefile{toc}{\contentsline {section}{\numberline {A.4}Tái tạo hình ảnh và số liệu trong báo cáo}{55}{appendix.A.4}\protected@file@percent }
\gdef \@abspage@last{66}
```

### Reports/My_reports/Latex/main.bbl

- **Vị trí:** `Reports/My_reports/Latex/main.bbl`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 211  |  **File 24/88**

```
\begin{thebibliography}{34}
\providecommand{\natexlab}[1]{#1}
\providecommand{\url}[1]{\texttt{#1}}
\expandafter\ifx\csname urlstyle\endcsname\relax
  \providecommand{\doi}[1]{doi: #1}\else
  \providecommand{\doi}{doi: \begingroup \urlstyle{rm}\Url}\fi

\bibitem[Raut et~al.(2026)Raut, Ugale, and Chandwadkar]{raut2026hybrid}
Snehal~Dipak Raut, Sunita~P. Ugale, and Dinesh~M. Chandwadkar.
\newblock A hybrid crypto-steganography framework for secure image transfer.
\newblock In \emph{Proceedings of the International Conference on Innovations
  in Technology and Smart Computing (ICITSC 2025), FusionX Global}, volume~2,
  pages 175--182. SCITEPRESS, 2026.
\newblock \doi{10.5220/0014598700004852}.

\bibitem[Stallings(2020)]{stallings2020}
William Stallings.
\newblock \emph{Cryptography and Network Security: Principles and Practice}.
\newblock Pearson, 8th edition, 2020.

\bibitem[Menezes et~al.(1996)Menezes, van Oorschot, and Vanstone]{menezes1996}
Alfred~J. Menezes, Paul~C. van Oorschot, and Scott~A. Vanstone.
\newblock \emph{Handbook of Applied Cryptography}.
\newblock CRC Press, 1996.

\bibitem[Kerckhoffs(1883)]{kerckhoffs1883}
Auguste Kerckhoffs.
\newblock La cryptographie militaire.
\newblock \emph{Journal des sciences militaires}, IX:\penalty0 5--38, 161--191,
  1883.

\bibitem[Dworkin(2001)]{sp80038a}
Morris Dworkin.
\newblock Recommendation for block cipher modes of operation: Methods and
  techniques.
\newblock Special Publication 800-38A, NIST, 2001.

\bibitem[Katz and Lindell(2020)]{katz2020}
Jonathan Katz and Yehuda Lindell.
\newblock \emph{Introduction to Modern Cryptography}.
\newblock CRC Press, 3rd edition, 2020.

\bibitem[Johnson and Jajodia(1998)]{johnson1998}
Neil~F. Johnson and Sushil Jajodia.
\newblock Exploring steganography: Seeing the unseen.
\newblock \emph{IEEE Computer}, 31\penalty0 (2):\penalty0 26--34, 1998.

\bibitem[Cheddad et~al.(2010)Cheddad, Condell, Curran, and
  Mc~Kevitt]{cheddad2010}
Abbas Cheddad, Joan Condell, Kevin Curran, and Paul Mc~Kevitt.
\newblock Digital image steganography: Survey and analysis of current methods.
\newblock \emph{Signal Processing}, 90\penalty0 (3):\penalty0 727--752, 2010.

\bibitem[Simmons(1984)]{simmons1984}
Gustavus~J. Simmons.
\newblock The prisoners' problem and the subliminal channel.
\newblock In \emph{Advances in Cryptology: Proceedings of Crypto 83}, pages
  51--67. Plenum Press, 1984.

\bibitem[Holub et~al.(2014)Holub, Fridrich, and Denemark]{holub2014}
Vojt{\v{e}}ch Holub, Jessica Fridrich, and Tom{\'a}{\v{s}} Denemark.
\newblock Universal distortion function for steganography in an arbitrary
  domain.
\newblock \emph{EURASIP Journal on Information Security}, 2014\penalty0 (1),
  2014.

\bibitem[Westfeld and Pfitzmann(2000)]{westfeld2000}
Andreas Westfeld and Andreas Pfitzmann.
\newblock Attacks on steganographic systems.
\newblock In \emph{Information Hiding (IH 1999)}, volume 1768 of \emph{Lecture
  Notes in Computer Science}, pages 61--76. Springer, 2000.

\bibitem[Fridrich et~al.(2001)Fridrich, Goljan, and Du]{fridrich2001}
Jessica Fridrich, Miroslav Goljan, and Rui Du.
\newblock Reliable detection of {LSB} steganography in color and grayscale
  images.
\newblock In \emph{Proceedings of the ACM Workshop on Multimedia and Security},
  pages 27--30, 2001.

\bibitem[Chaladze and Kalatozishvili(2017)]{chaladze2017}
G.~Chaladze and L.~Kalatozishvili.
\newblock {Linnaeus 5} dataset for machine learning.
\newblock \url{http://chaladze.com/l5/}, 2017.

\bibitem[Barker and Mouha(2017)]{sp80067}
Elaine Barker and Nicky Mouha.
\newblock Recommendation for the triple data encryption algorithm ({TDEA})
  block cipher.
\newblock Special Publication 800-67 Rev. 2, NIST, 2017.

\bibitem[Bhargavan and Leurent(2016)]{bhargavan2016}
Karthikeyan Bhargavan and Ga{\"e}tan Leurent.
\newblock On the practical (in-)security of 64-bit block ciphers: Collision
  attacks on {HTTP} over {TLS} and {OpenVPN}.
\newblock In \emph{Proceedings of the 2016 ACM SIGSAC Conference on Computer
  and Communications Security (CCS)}, pages 456--467, 2016.

\bibitem[Barker and Roginsky(2019)]{sp800131a}
Elaine Barker and Allen Roginsky.
\newblock Transitioning the use of cryptographic algorithms and key lengths.
\newblock Special Publication 800-131A Rev. 2, NIST, 2019.

\bibitem[{National Institute of Standards and Technology}(2001)]{fips197}
{National Institute of Standards and Technology}.
\newblock Advanced encryption standard ({AES}).
\newblock Federal Information Processing Standards Publication FIPS 197, NIST,
  2001.

\bibitem[Daemen and Rijmen(2002)]{daemen2002}
Joan Daemen and Vincent Rijmen.
\newblock \emph{The Design of {Rijndael}: {AES} -- The Advanced Encryption
  Standard}.
\newblock Springer, 2002.

\bibitem[Housley(2009)]{rfc5652}
Russ Housley.
\newblock Cryptographic message syntax ({CMS}).
\newblock RFC 5652, Internet Engineering Task Force, 2009.

\bibitem[Shannon(1949)]{shannon1949}
Claude~E. Shannon.
\newblock Communication theory of secrecy systems.
\newblock \emph{Bell System Technical Journal}, 28\penalty0 (4):\penalty0
  656--715, 1949.

\bibitem[Kocarev(2001)]{kocarev2001}
Ljupco Kocarev.
\newblock Chaos-based cryptography: A brief overview.
\newblock \emph{IEEE Circuits and Systems Magazine}, 1\penalty0 (3):\penalty0
  6--21, 2001.

\bibitem[May(1976)]{may1976}
Robert~M. May.
\newblock Simple mathematical models with very complicated dynamics.
\newblock \emph{Nature}, 261:\penalty0 459--467, 1976.

\bibitem[Alvarez and Li(2006)]{alvarez2006}
Gonzalo Alvarez and Shujun Li.
\newblock Some basic cryptographic requirements for chaos-based cryptosystems.
\newblock \emph{International Journal of Bifurcation and Chaos}, 16\penalty0
  (8):\penalty0 2129--2151, 2006.

\bibitem[Wang et~al.(2004)Wang, Bovik, Sheikh, and Simoncelli]{wang2004ssim}
Zhou Wang, Alan~C. Bovik, Hamid~R. Sheikh, and Eero~P. Simoncelli.
\newblock Image quality assessment: From error visibility to structural
  similarity.
\newblock \emph{IEEE Transactions on Image Processing}, 13\penalty0
  (4):\penalty0 600--612, 2004.

\bibitem[Wu et~al.(2011)Wu, Noonan, and Agaian]{wu2011npcr}
Yue Wu, Joseph~P. Noonan, and Sos Agaian.
\newblock {NPCR} and {UACI} randomness tests for image encryption.
\newblock \emph{Cyber Journals: Multidisciplinary Journals in Science and
  Technology, Journal of Selected Areas in Telecommunications (JSAT)}, pages
  31--38, 2011.

\bibitem[Shannon(1948)]{shannon1948}
Claude~E. Shannon.
\newblock A mathematical theory of communication.
\newblock \emph{Bell System Technical Journal}, 27\penalty0 (3):\penalty0
  379--423, 1948.

\bibitem[Eijs(2024)]{pycryptodome}
Helder Eijs.
\newblock {PyCryptodome}: A self-contained cryptographic library for {Python}.
\newblock \url{https://www.pycryptodome.org}, 2024.

\bibitem[Harris et~al.(2020)Harris, Millman, van~der Walt,
  et~al.]{harris2020numpy}
Charles~R. Harris, K.~Jarrod Millman, St{\'e}fan~J. van~der Walt, et~al.
\newblock Array programming with {NumPy}.
\newblock \emph{Nature}, 585:\penalty0 357--362, 2020.

\bibitem[Lam et~al.(2015)Lam, Pitrou, and Seibert]{lam2015numba}
Siu~Kwan Lam, Antoine Pitrou, and Stanley Seibert.
\newblock Numba: A {LLVM}-based {Python} {JIT} compiler.
\newblock In \emph{Proceedings of the Second Workshop on the LLVM Compiler
  Infrastructure in HPC}, pages 1--6, 2015.

\bibitem[Bradski(2000)]{bradski2000}
Gary Bradski.
\newblock The {OpenCV} library.
\newblock \emph{Dr. Dobb's Journal of Software Tools}, 2000.

\bibitem[van~der Walt et~al.(2014)van~der Walt, Sch{\"o}nberger,
  Nunez-Iglesias, et~al.]{vanderwalt2014}
St{\'e}fan van~der Walt, Johannes~L. Sch{\"o}nberger, Juan Nunez-Iglesias,
  et~al.
\newblock scikit-image: Image processing in {Python}.
\newblock \emph{PeerJ}, 2:\penalty0 e453, 2014.

\bibitem[Dworkin(2007)]{sp80038d}
Morris Dworkin.
\newblock Recommendation for block cipher modes of operation: {Galois/Counter
  Mode (GCM)} and {GMAC}.
\newblock Special Publication 800-38D, NIST, 2007.

\bibitem[Biryukov et~al.(2021)Biryukov, Dinu, Khovratovich, and
  Josefsson]{rfc9106}
Alex Biryukov, Daniel Dinu, Dmitry Khovratovich, and Simon Josefsson.
\newblock {Argon2} memory-hard function for password hashing and proof-of-work
  applications.
\newblock RFC 9106, Internet Engineering Task Force, 2021.

\bibitem[Mielikainen(2006)]{mielikainen2006}
Jarno Mielikainen.
\newblock {LSB} matching revisited.
\newblock \emph{IEEE Signal Processing Letters}, 13\penalty0 (5):\penalty0
  285--287, 2006.

\end{thebibliography}
```

### Reports/My_reports/Latex/main.blg

- **Vị trí:** `Reports/My_reports/Latex/main.blg`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 46  |  **File 25/88**

```
This is BibTeX, Version 0.99e (TeX Live 2026)
Capacity: max_strings=200000, hash_size=200000, hash_prime=170003
The top-level auxiliary file: main.aux
The style file: unsrtnat.bst
Database file #1: references.bib
You've used 34 entries,
            2481 wiz_defined-function locations,
            747 strings with 9419 characters,
and the built_in function-call counts, 12292 in all, are:
= -- 1101
> -- 494
< -- 37
+ -- 208
- -- 140
* -- 825
:= -- 1905
add.period$ -- 106
call.type$ -- 34
change.case$ -- 66
chr.to.int$ -- 34
cite$ -- 34
duplicate$ -- 674
empty$ -- 1187
format.name$ -- 192
if$ -- 2671
int.to.chr$ -- 1
int.to.str$ -- 35
missing$ -- 29
newline$ -- 179
num.names$ -- 102
pop$ -- 299
preamble$ -- 1
purify$ -- 34
quote$ -- 0
skip$ -- 430
stack$ -- 0
substring$ -- 544
swap$ -- 128
text.length$ -- 14
text.prefix$ -- 0
top$ -- 0
type$ -- 226
warning$ -- 0
while$ -- 113
width$ -- 0
write$ -- 449
```

### Reports/My_reports/Latex/main.lof

- **Vị trí:** `Reports/My_reports/Latex/main.lof`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 34  |  **File 26/88**

```
\addvspace {10\p@ }
\contentsline {figure}{\numberline {Hình~1.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Mô hình tổng quát của một hệ giấu tin}}{4}{figure.caption.9}%
\addvspace {10\p@ }
\contentsline {figure}{\numberline {Hình~2.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Cấu trúc mã hóa 3DES theo trình tự EDE}}{7}{figure.caption.12}%
\contentsline {figure}{\numberline {Hình~2.2:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Mã hóa ở chế độ CBC}}{8}{figure.caption.13}%
\contentsline {figure}{\numberline {Hình~2.3:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Ánh xạ Logistic: (a) giản đồ rẽ nhánh theo $r$; (b) độ nhạy với điều kiện đầu}}{9}{figure.caption.14}%
\contentsline {figure}{\numberline {Hình~2.4:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Ví dụ nhúng 1-LSB và 3-LSB vào một giá trị kênh màu (ô tô màu là bit thông điệp)}}{10}{figure.caption.15}%
\contentsline {figure}{\numberline {Hình~2.5:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Sơ đồ khối của hệ mật mã -- giấu tin kết hợp (vẽ lại theo Hình~1 của bài báo \cite {raut2026hybrid})}}{13}{figure.caption.16}%
\contentsline {figure}{\numberline {Hình~2.6:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Lớp mã hóa Chaotic + PRNG Masking (vẽ lại theo Hình~2 của bài báo \cite {raut2026hybrid})}}{14}{figure.caption.17}%
\addvspace {10\p@ }
\contentsline {figure}{\numberline {Hình~3.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Kiến trúc phân lớp của hệ thống tái hiện}}{19}{figure.caption.21}%
\contentsline {figure}{\numberline {Hình~3.2:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Luồng xử lý gửi -- nhận của hệ thống}}{19}{figure.caption.22}%
\contentsline {figure}{\numberline {Hình~3.3:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Cấu trúc header 16 byte (trên) và bố cục nhúng trên mảng kênh màu trải phẳng (dưới)}}{24}{figure.caption.26}%
\contentsline {figure}{\numberline {Hình~3.4:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tab 1 -- mã hóa AES-128 và giấu ảnh $246\times 300$ (tự động chọn 3-LSB và phóng to ảnh phủ lên $257\times 257$)}}{26}{figure.caption.27}%
\contentsline {figure}{\numberline {Hình~3.5:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tab 2 -- kiểm tra header và phòng thí nghiệm tấn công}}{27}{figure.caption.28}%
\contentsline {figure}{\numberline {Hình~3.6:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tab 3 -- so sánh 3DES, AES và Chaotic trên cùng một cặp ảnh}}{28}{figure.caption.29}%
\contentsline {figure}{\numberline {Hình~3.7:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tab 4 -- bảng điều khiển đối chiếu kết quả 8000 ảnh với Bảng~2 của bài báo}}{28}{figure.caption.30}%
\contentsline {figure}{\numberline {Hình~3.8:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Một số ảnh phủ của bộ dữ liệu Linnaeus 5 (mỗi hàng là một lớp)}}{30}{figure.caption.32}%
\contentsline {figure}{\numberline {Hình~3.9:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tái hiện Hình~4 của bài báo: ảnh phủ, ảnh bí mật và histogram tương ứng}}{32}{figure.caption.35}%
\contentsline {figure}{\numberline {Hình~3.10:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tái hiện Hình~5 của bài báo: bản mã, histogram bản mã và histogram ảnh stego của 3DES-LSB, AES-LSB và Chaotic-LSB (ảnh bí mật $246\times 300$)}}{33}{figure.caption.36}%
\contentsline {figure}{\numberline {Hình~3.11:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Độ méo do nhúng: ảnh phủ, ảnh stego, sai khác tuyệt đối đã khuếch đại và mặt phẳng bit thấp nhất (kênh R) ở hai mức tải tin}}{34}{figure.caption.38}%
\contentsline {figure}{\numberline {Hình~3.12:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces So sánh MSE, PSNR, SSIM trung bình giữa bài báo và kết quả tái hiện}}{35}{figure.caption.40}%
\contentsline {figure}{\numberline {Hình~3.13:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phân bố PSNR và SSIM trên 8000 ảnh (đường chấm: PSNR lý thuyết khi lấp đầy 100\% 1-LSB)}}{35}{figure.caption.41}%
\contentsline {figure}{\numberline {Hình~3.14:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Hai nhóm độ đo: bản mã (\texttt {\small \let \_\textunderscore \allowbreak *\_enc}) và ảnh stego (\texttt {\small \let \_\textunderscore \allowbreak *\_stego})}}{37}{figure.caption.43}%
\contentsline {figure}{\numberline {Hình~3.15:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phân bố cặp điểm ảnh kề theo chiều ngang (3000 cặp ngẫu nhiên)}}{38}{figure.caption.45}%
\contentsline {figure}{\numberline {Hình~3.16:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Thời gian mã hóa: bài báo và kết quả tái hiện (thang logarit)}}{39}{figure.caption.47}%
\contentsline {figure}{\numberline {Hình~3.17:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phân bố thời gian mã hóa trên 8000 lượt chạy của mỗi thuật toán}}{39}{figure.caption.48}%
\contentsline {figure}{\numberline {Hình~3.18:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces SSIM và entropy ảnh stego theo 5 lớp ảnh phủ của Linnaeus 5}}{40}{figure.caption.49}%
\contentsline {figure}{\numberline {Hình~3.19:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tấn công biết bản rõ: lớp Chaotic + PRNG bị phá hoàn toàn, AES-CBC không bị ảnh hưởng}}{43}{figure.caption.53}%
\contentsline {figure}{\numberline {Hình~3.20:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Ảnh khôi phục dưới các kịch bản tấn công (cột cuối: bị chặn ngay ở bước kiểm tra header)}}{45}{figure.caption.55}%
\contentsline {figure}{\numberline {Hình~3.21:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Mặt phẳng bit thấp nhất (kênh R) của ảnh phủ và ảnh stego}}{46}{figure.caption.56}%
\contentsline {figure}{\numberline {Hình~3.22:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phân bố giá trị $p$ của kiểm định $\mitchi ^2$ cặp giá trị trên 8000 ảnh phủ và 8000 ảnh stego (đường đứt: ngưỡng $p = 0.95$)}}{47}{figure.caption.57}%
\addvspace {10\p@ }
\addvspace {10\p@ }
```

### Reports/My_reports/Latex/main.log

- **Vị trí:** `Reports/My_reports/Latex/main.log`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 2152  |  **File 27/88**

```
This is XeTeX, Version 3.141592653-2.6-0.999998 (TeX Live 2026) (preloaded format=xelatex 2026.11.27)  28 NOV 2026 13:54
entering extended mode
 restricted \write18 enabled.
 %&-line parsing enabled.
**main.tex
(./main.tex
LaTeX2e <2026-11-01>
L3 programming layer <2026-11-16>
(c:/texlive/2026/texmf-dist/tex/latex/base/report.cls
Document Class: report 2026-06-04 v1.4n Standard LaTeX document class
(c:/texlive/2026/texmf-dist/tex/latex/base/size12.clo
File: size12.clo 2026-06-04 v1.4n Standard LaTeX file (size option)
)
\c@part=\count273
\c@chapter=\count274
\c@section=\count275
\c@subsection=\count276
\c@subsubsection=\count277
\c@paragraph=\count278
\c@subparagraph=\count279
\c@figure=\count280
\c@table=\count281
\abovecaptionskip=\skip49
\belowcaptionskip=\skip50
\bibindent=\dimen150
) (./thongtin.tex)
(./preamble.tex (c:/texlive/2026/texmf-dist/tex/latex/koma-script/scrextend.sty
Package: scrextend 2026/10/19 v3.49.3 KOMA-Script package (extend other classes
 with features of KOMA-Script classes)
(c:/texlive/2026/texmf-dist/tex/latex/koma-script/scrkbase.sty
Package: scrkbase 2026/10/19 v3.49.3 KOMA-Script package (KOMA-Script-dependent
 basics and keyval usage)

(c:/texlive/2026/texmf-dist/tex/latex/koma-script/scrbase.sty
Package: scrbase 2026/10/19 v3.49.3 KOMA-Script package (KOMA-Script-independen
t basics and keyval usage)

(c:/texlive/2026/texmf-dist/tex/latex/koma-script/scrlfile.sty
Package: scrlfile 2026/10/19 v3.49.3 KOMA-Script package (file load hooks)

(c:/texlive/2026/texmf-dist/tex/latex/koma-script/scrlfile-hook.sty
Package: scrlfile-hook 2026/10/19 v3.49.3 KOMA-Script package (using LaTeX hook
s)

(c:/texlive/2026/texmf-dist/tex/latex/koma-script/scrlogo.sty
Package: scrlogo 2026/10/19 v3.49.3 KOMA-Script package (logo)
)))
(c:/texlive/2026/texmf-dist/tex/latex/graphics/keyval.sty
Package: keyval 2026-06-01 v1.15 key=value parser (DPC)
\KV@toks@=\toks17
)
Applying: [2021/05/01] Usage of raw or classic option list on input line 235.
Already applied: [0000/00/00] Usage of raw or classic option list on input line
 351.
)))
(c:/texlive/2026/texmf-dist/tex/latex/geometry/geometry.sty
Package: geometry 2026/11/24 v6.3a Page Geometry

(c:/texlive/2026/texmf-dist/tex/generic/iftex/ifvtex.sty
Package: ifvtex 2026/10/27 v1.7 ifvtex compatibility package

(c:/texlive/2026/texmf-dist/tex/generic/iftex/iftex.sty
Package: iftex 2026/11/17 v1.0h TeX engine tests
))
\Gm@cnth=\count282
\Gm@cntv=\count283
\c@Gm@tempcnt=\count284
\Gm@bindingoffset=\dimen151
\Gm@wd@mp=\dimen152
\Gm@odd@mp=\dimen153
\Gm@even@mp=\dimen154
\Gm@layoutwidth=\dimen155
\Gm@layoutheight=\dimen156
\Gm@layouthoffset=\dimen157
\Gm@layoutvoffset=\dimen158
\Gm@dimlist=\toks18
)
(c:/texlive/2026/texmf-dist/tex/latex/amsmath/amsmath.sty
Package: amsmath 2026-08-26 v2.18e AMS math features
\@mathmargin=\skip51

For additional information on amsmath, use the `?' option.
(c:/texlive/2026/texmf-dist/tex/latex/amsmath/amstext.sty
Package: amstext 2026/06/26 v2.01 AMS text

(c:/texlive/2026/texmf-dist/tex/latex/amsmath/amsgen.sty
File: amsgen.sty 1999/11/30 v2.0 generic functions
\@emptytoks=\toks19
\ex@=\dimen159
))
(c:/texlive/2026/texmf-dist/tex/latex/amsmath/amsbsy.sty
Package: amsbsy 1999/11/29 v1.2d Bold Symbols
\pmbraise@=\dimen160
)
(c:/texlive/2026/texmf-dist/tex/latex/amsmath/amsopn.sty
Package: amsopn 2022/04/08 v2.04 operator names
)
\inf@bad=\count285
LaTeX Info: Redefining \frac on input line 233.
\uproot@=\count286
\leftroot@=\count287
LaTeX Info: Redefining \overline on input line 370.
LaTeX Info: Redefining \colon on input line 381.
\classnum@=\count288
\DOTSCASE@=\count289
LaTeX Info: Redefining \ldots on input line 467.
LaTeX Info: Redefining \dots on input line 470.
LaTeX Info: Redefining \cdots on input line 591.
\Mathstrutbox@=\box53
\strutbox@=\box54
LaTeX Info: Redefining \big on input line 693.
LaTeX Info: Redefining \Big on input line 694.
LaTeX Info: Redefining \bigg on input line 695.
LaTeX Info: Redefining \Bigg on input line 696.
\big@size=\dimen161
LaTeX Font Info:    Redeclaring font encoding OML on input line 714.
LaTeX Font Info:    Redeclaring font encoding OMS on input line 715.
\macc@depth=\count290
LaTeX Info: Redefining \bmod on input line 876.
LaTeX Info: Redefining \pmod on input line 881.
LaTeX Info: Redefining \smash on input line 911.
LaTeX Info: Redefining \relbar on input line 941.
LaTeX Info: Redefining \Relbar on input line 942.
\c@MaxMatrixCols=\count291
\dotsspace@=\muskip17
\c@parentequation=\count292
\dspbrk@lvl=\count293
\tag@help=\toks20
\row@=\count294
\column@=\count295
\maxfields@=\count296
\andhelp@=\toks21
\eqnshift@=\dimen162
\alignsep@=\dimen163
\tagshift@=\dimen164
\tagwidth@=\dimen165
\totwidth@=\dimen166
\lineht@=\dimen167
\@envbody=\toks22
\multlinegap=\skip52
\multlinetaggap=\skip53
\mathdisplay@stack=\toks23
LaTeX Info: Redefining \[ on input line 2937.
LaTeX Info: Redefining \] on input line 2938.
)
(c:/texlive/2026/texmf-dist/tex/latex/amsfonts/amssymb.sty
Package: amssymb 2013/01/14 v3.01 AMS font symbols

(c:/texlive/2026/texmf-dist/tex/latex/amsfonts/amsfonts.sty
Package: amsfonts 2013/01/14 v3.01 Basic AMSFonts support
\symAMSa=\mathgroup4
\symAMSb=\mathgroup5
LaTeX Font Info:    Redeclaring math symbol \hbar on input line 98.
LaTeX Font Info:    Overwriting math alphabet `\mathfrak' in version `bold'
(Font)                  U/euf/m/n --> U/euf/b/n on input line 106.
))
(c:/texlive/2026/texmf-dist/tex/latex/mathtools/mathtools.sty
Package: mathtools 2026/11/12 v1.32 mathematical typesetting tools

(c:/texlive/2026/texmf-dist/tex/latex/tools/calc.sty
Package: calc 2025/03/01 v4.3b Infix arithmetic (KKT,FJ)
\calc@Acount=\count297
\calc@Bcount=\count298
\calc@Adimen=\dimen168
\calc@Bdimen=\dimen169
\calc@Askip=\skip54
\calc@Bskip=\skip55
LaTeX Info: Redefining \setlength on input line 86.
LaTeX Info: Redefining \addtolength on input line 87.
\calc@Ccount=\count299
\calc@Cskip=\skip56
)
(c:/texlive/2026/texmf-dist/tex/latex/mathtools/mhsetup.sty
Package: mhsetup 2021/03/18 v1.4 programming setup (MH)
)
\g_MT_multlinerow_int=\count300
\l_MT_multwidth_dim=\dimen170
\origjot=\skip57
\l_MT_shortvdotswithinadjustabove_dim=\dimen171
\l_MT_shortvdotswithinadjustbelow_dim=\dimen172
\l_MT_above_intertext_sep=\dimen173
\l_MT_below_intertext_sep=\dimen174
\l_MT_above_shortintertext_sep=\dimen175
\l_MT_below_shortintertext_sep=\dimen176
\xmathstrut@box=\box55
\xmathstrut@dim=\dimen177
)
(c:/texlive/2026/texmf-dist/tex/latex/fontspec/fontspec.sty
Package: fontspec 2026/08/11 v2.9h Font selection for XeLaTeX and LuaLaTeX

(c:/texlive/2026/texmf-dist/tex/latex/fontspec/fontspec-xetex.sty
Package: fontspec-xetex 2026/08/11 v2.9h Font selection for XeLaTeX and LuaLaTe
X
\l__fontspec_script_int=\count301
\l__fontspec_language_int=\count302
\l__fontspec_strnum_int=\count303
\l__fontspec_tmp_int=\count304
\l__fontspec_tmpa_int=\count305
\l__fontspec_tmpb_int=\count306
\l__fontspec_tmpc_int=\count307
\l__fontspec_em_int=\count308
\l__fontspec_emdef_int=\count309
\l__fontspec_strong_int=\count310
\l__fontspec_strongdef_int=\count311
\l__fontspec_tmpa_dim=\dimen178
\l__fontspec_tmpb_dim=\dimen179
\l__fontspec_tmpc_dim=\dimen180

(c:/texlive/2026/texmf-dist/tex/latex/base/fontenc.sty
Package: fontenc 2026-07-31 v2.2a Standard LaTeX package
)
(c:/texlive/2026/texmf-dist/tex/latex/fontspec/fontspec.cfg)))
(c:/texlive/2026/texmf-dist/tex/latex/unicode-math/unicode-math.sty
(c:/texlive/2026/texmf-dist/tex/latex/l3kernel/expl3.sty
Package: expl3 2026-11-16 L3 programming layer (loader) 

(c:/texlive/2026/texmf-dist/tex/latex/l3kernel/l3backend-xetex.def
File: l3backend-xetex.def 2026-11-16 L3 backend support: XeTeX
\g__graphics_track_int=\count312
\g__pdfannot_backend_int=\count313
\g__pdfannot_backend_link_int=\count314
))
Package: unicode-math 2023/08/13 v0.8r Unicode maths in XeLaTeX and LuaLaTeX

(c:/texlive/2026/texmf-dist/tex/latex/unicode-math/unicode-math-xetex.sty
Package: unicode-math-xetex 2023/08/13 v0.8r Unicode maths in XeLaTeX and LuaLa
TeX

(c:/texlive/2026/texmf-dist/tex/latex/l3packages/xparse/xparse.sty
Package: xparse 2025-10-09 L3 Experimental document command parser
)
(c:/texlive/2026/texmf-dist/tex/latex/l3packages/l3keys2e/l3keys2e.sty
Package: l3keys2e 2025-10-09 LaTeX2e option processing using LaTeX3 keys
)
(c:/texlive/2026/texmf-dist/tex/latex/base/fix-cm.sty
Package: fix-cm 2020/11/24 v1.1t fixes to LaTeX

(c:/texlive/2026/texmf-dist/tex/latex/base/ts1enc.def
File: ts1enc.def 2001/06/05 v3.0e (jk/car/fm) Standard LaTeX file
LaTeX Font Info:    Redeclaring font encoding TS1 on input line 47.
LaTeX Encoding Info:    Redeclaring text command \capitalcedilla (encoding TS1)
 on input line 49.
LaTeX Encoding Info:    Redeclaring text command \capitalogonek (encoding TS1) 
on input line 52.
LaTeX Encoding Info:    Redeclaring text command \capitalgrave (encoding TS1) o
n input line 55.
LaTeX Encoding Info:    Redeclaring text command \capitalacute (encoding TS1) o
n input line 56.
LaTeX Encoding Info:    Redeclaring text command \capitalcircumflex (encoding T
S1) on input line 57.
LaTeX Encoding Info:    Redeclaring text command \capitaltilde (encoding TS1) o
n input line 58.
LaTeX Encoding Info:    Redeclaring text command \capitaldieresis (encoding TS1
) on input line 59.
LaTeX Encoding Info:    Redeclaring text command \capitalhungarumlaut (encoding
 TS1) on input line 60.
LaTeX Encoding Info:    Redeclaring text command \capitalring (encoding TS1) on
 input line 61.
LaTeX Encoding Info:    Redeclaring text command \capitalcaron (encoding TS1) o
n input line 62.
LaTeX Encoding Info:    Redeclaring text command \capitalbreve (encoding TS1) o
n input line 63.
LaTeX Encoding Info:    Redeclaring text command \capitalmacron (encoding TS1) 
on input line 64.
LaTeX Encoding Info:    Redeclaring text command \capitaldotaccent (encoding TS
1) on input line 65.
LaTeX Encoding Info:    Redeclaring text command \t (encoding TS1) on input lin
e 66.
LaTeX Encoding Info:    Redeclaring text command \capitaltie (encoding TS1) on 
input line 67.
LaTeX Encoding Info:    Redeclaring text command \newtie (encoding TS1) on inpu
t line 68.
LaTeX Encoding Info:    Redeclaring text command \capitalnewtie (encoding TS1) 
on input line 69.
LaTeX Encoding Info:    Redeclaring text symbol \textcapitalcompwordmark (encod
ing TS1) on input line 70.
LaTeX Encoding Info:    Redeclaring text symbol \textascendercompwordmark (enco
ding TS1) on input line 71.
LaTeX Encoding Info:    Redeclaring text symbol \textquotestraightbase (encodin
g TS1) on input line 72.
LaTeX Encoding Info:    Redeclaring text symbol \textquotestraightdblbase (enco
ding TS1) on input line 73.
LaTeX Encoding Info:    Redeclaring text symbol \texttwelveudash (encoding TS1)
 on input line 74.
LaTeX Encoding Info:    Redeclaring text symbol \textthreequartersemdash (encod
ing TS1) on input line 75.
LaTeX Encoding Info:    Redeclaring text symbol \textleftarrow (encoding TS1) o
n input line 76.
LaTeX Encoding Info:    Redeclaring text symbol \textrightarrow (encoding TS1) 
on input line 77.
LaTeX Encoding Info:    Redeclaring text symbol \textblank (encoding TS1) on in
put line 78.
LaTeX Encoding Info:    Redeclaring text symbol \textdollar (encoding TS1) on i
nput line 79.
LaTeX Encoding Info:    Redeclaring text symbol \textquotesingle (encoding TS1)
 on input line 80.
LaTeX Encoding Info:    Redeclaring text command \textasteriskcentered (encodin
g TS1) on input line 81.
LaTeX Encoding Info:    Redeclaring text symbol \textdblhyphen (encoding TS1) o
n input line 92.
LaTeX Encoding Info:    Redeclaring text symbol \textfractionsolidus (encoding 
TS1) on input line 93.
LaTeX Encoding Info:    Redeclaring text symbol \textzerooldstyle (encoding TS1
) on input line 94.
LaTeX Encoding Info:    Redeclaring text symbol \textoneoldstyle (encoding TS1)
 on input line 95.
LaTeX Encoding Info:    Redeclaring text symbol \texttwooldstyle (encoding TS1)
 on input line 96.
LaTeX Encoding Info:    Redeclaring text symbol \textthreeoldstyle (encoding TS
1) on input line 97.
LaTeX Encoding Info:    Redeclaring text symbol \textfouroldstyle (encoding TS1
) on input line 98.
LaTeX Encoding Info:    Redeclaring text symbol \textfiveoldstyle (encoding TS1
) on input line 99.
LaTeX Encoding Info:    Redeclaring text symbol \textsixoldstyle (encoding TS1)
 on input line 100.
LaTeX Encoding Info:    Redeclaring text symbol \textsevenoldstyle (encoding TS
1) on input line 101.
LaTeX Encoding Info:    Redeclaring text symbol \texteightoldstyle (encoding TS
1) on input line 102.
LaTeX Encoding Info:    Redeclaring text symbol \textnineoldstyle (encoding TS1
) on input line 103.
LaTeX Encoding Info:    Redeclaring text symbol \textlangle (encoding TS1) on i
nput line 104.
LaTeX Encoding Info:    Redeclaring text symbol \textminus (encoding TS1) on in
put line 105.
LaTeX Encoding Info:    Redeclaring text symbol \textrangle (encoding TS1) on i
nput line 106.
LaTeX Encoding Info:    Redeclaring text symbol \textmho (encoding TS1) on inpu
t line 107.
LaTeX Encoding Info:    Redeclaring text symbol \textbigcircle (encoding TS1) o
n input line 108.
LaTeX Encoding Info:    Redeclaring text command \textcircled (encoding TS1) on
 input line 109.
LaTeX Encoding Info:    Redeclaring text symbol \textohm (encoding TS1) on inpu
t line 115.
LaTeX Encoding Info:    Redeclaring text symbol \textlbrackdbl (encoding TS1) o
n input line 116.
LaTeX Encoding Info:    Redeclaring text symbol \textrbrackdbl (encoding TS1) o
n input line 117.
LaTeX Encoding Info:    Redeclaring text symbol \textuparrow (encoding TS1) on 
input line 118.
LaTeX Encoding Info:    Redeclaring text symbol \textdownarrow (encoding TS1) o
n input line 119.
LaTeX Encoding Info:    Redeclaring text symbol \textasciigrave (encoding TS1) 
on input line 120.
LaTeX Encoding Info:    Redeclaring text symbol \textborn (encoding TS1) on inp
ut line 121.
LaTeX Encoding Info:    Redeclaring text symbol \textdivorced (encoding TS1) on
 input line 122.
LaTeX Encoding Info:    Redeclaring text symbol \textdied (encoding TS1) on inp
ut line 123.
LaTeX Encoding Info:    Redeclaring text symbol \textleaf (encoding TS1) on inp
ut line 124.
LaTeX Encoding Info:    Redeclaring text symbol \textmarried (encoding TS1) on 
input line 125.
LaTeX Encoding Info:    Redeclaring text symbol \textmusicalnote (encoding TS1)
 on input line 126.
LaTeX Encoding Info:    Redeclaring text symbol \texttildelow (encoding TS1) on
 input line 127.
LaTeX Encoding Info:    Redeclaring text symbol \textdblhyphenchar (encoding TS
1) on input line 128.
LaTeX Encoding Info:    Redeclaring text symbol \textasciibreve (encoding TS1) 
on input line 129.
LaTeX Encoding Info:    Redeclaring text symbol \textasciicaron (encoding TS1) 
on input line 130.
LaTeX Encoding Info:    Redeclaring text symbol \textacutedbl (encoding TS1) on
 input line 131.
LaTeX Encoding Info:    Redeclaring text symbol \textgravedbl (encoding TS1) on
 input line 132.
LaTeX Encoding Info:    Redeclaring text symbol \textdagger (encoding TS1) on i
nput line 133.
LaTeX Encoding Info:    Redeclaring text symbol \textdaggerdbl (encoding TS1) o
n input line 134.
LaTeX Encoding Info:    Redeclaring text symbol \textbardbl (encoding TS1) on i
nput line 135.
LaTeX Encoding Info:    Redeclaring text symbol \textperthousand (encoding TS1)
 on input line 136.
LaTeX Encoding Info:    Redeclaring text symbol \textbullet (encoding TS1) on i
nput line 137.
LaTeX Encoding Info:    Redeclaring text symbol \textcelsius (encoding TS1) on 
input line 138.
LaTeX Encoding Info:    Redeclaring text symbol \textdollaroldstyle (encoding T
S1) on input line 139.
LaTeX Encoding Info:    Redeclaring text symbol \textcentoldstyle (encoding TS1
) on input line 140.
LaTeX Encoding Info:    Redeclaring text symbol \textflorin (encoding TS1) on i
nput line 141.
LaTeX Encoding Info:    Redeclaring text symbol \textcolonmonetary (encoding TS
1) on input line 142.
LaTeX Encoding Info:    Redeclaring text symbol \textwon (encoding TS1) on inpu
t line 143.
LaTeX Encoding Info:    Redeclaring text symbol \textnaira (encoding TS1) on in
put line 144.
LaTeX Encoding Info:    Redeclaring text symbol \textguarani (encoding TS1) on 
input line 145.
LaTeX Encoding Info:    Redeclaring text symbol \textpeso (encoding TS1) on inp
ut line 146.
LaTeX Encoding Info:    Redeclaring text symbol \textlira (encoding TS1) on inp
ut line 147.
LaTeX Encoding Info:    Redeclaring text symbol \textrecipe (encoding TS1) on i
nput line 148.
LaTeX Encoding Info:    Redeclaring text symbol \textinterrobang (encoding TS1)
 on input line 149.
LaTeX Encoding Info:    Redeclaring text symbol \textinterrobangdown (encoding 
TS1) on input line 150.
LaTeX Encoding Info:    Redeclaring text symbol \textdong (encoding TS1) on inp
ut line 151.
LaTeX Encoding Info:    Redeclaring text symbol \texttrademark (encoding TS1) o
n input line 152.
LaTeX Encoding Info:    Redeclaring text symbol \textpertenthousand (encoding T
S1) on input line 153.
LaTeX Encoding Info:    Redeclaring text symbol \textpilcrow (encoding TS1) on 
input line 154.
LaTeX Encoding Info:    Redeclaring text symbol \textbaht (encoding TS1) on inp
ut line 155.
LaTeX Encoding Info:    Redeclaring text symbol \textnumero (encoding TS1) on i
nput line 156.
LaTeX Encoding Info:    Redeclaring text symbol \textdiscount (encoding TS1) on
 input line 157.
LaTeX Encoding Info:    Redeclaring text symbol \textestimated (encoding TS1) o
n input line 158.
LaTeX Encoding Info:    Redeclaring text symbol \textopenbullet (encoding TS1) 
on input line 159.
LaTeX Encoding Info:    Redeclaring text symbol \textservicemark (encoding TS1)
 on input line 160.
LaTeX Encoding Info:    Redeclaring text symbol \textlquill (encoding TS1) on i
nput line 161.
LaTeX Encoding Info:    Redeclaring text symbol \textrquill (encoding TS1) on i
nput line 162.
LaTeX Encoding Info:    Redeclaring text symbol \textcent (encoding TS1) on inp
ut line 163.
LaTeX Encoding Info:    Redeclaring text symbol \textsterling (encoding TS1) on
 input line 164.
LaTeX Encoding Info:    Redeclaring text symbol \textcurrency (encoding TS1) on
 input line 165.
LaTeX Encoding Info:    Redeclaring text symbol \textyen (encoding TS1) on inpu
t line 166.
LaTeX Encoding Info:    Redeclaring text symbol \textbrokenbar (encoding TS1) o
n input line 167.
LaTeX Encoding Info:    Redeclaring text symbol \textsection (encoding TS1) on 
input line 168.
LaTeX Encoding Info:    Redeclaring text symbol \textasciidieresis (encoding TS
1) on input line 169.
LaTeX Encoding Info:    Redeclaring text symbol \textcopyright (encoding TS1) o
n input line 170.
LaTeX Encoding Info:    Redeclaring text symbol \textordfeminine (encoding TS1)
 on input line 171.
LaTeX Encoding Info:    Redeclaring text symbol \textcopyleft (encoding TS1) on
 input line 172.
LaTeX Encoding Info:    Redeclaring text symbol \textlnot (encoding TS1) on inp
ut line 173.
LaTeX Encoding Info:    Redeclaring text symbol \textcircledP (encoding TS1) on
 input line 174.
LaTeX Encoding Info:    Redeclaring text symbol \textregistered (encoding TS1) 
on input line 175.
LaTeX Encoding Info:    Redeclaring text symbol \textasciimacron (encoding TS1)
 on input line 176.
LaTeX Encoding Info:    Redeclaring text symbol \textdegree (encoding TS1) on i
nput line 177.
LaTeX Encoding Info:    Redeclaring text symbol \textpm (encoding TS1) on input
 line 178.
LaTeX Encoding Info:    Redeclaring text symbol \texttwosuperior (encoding TS1)
 on input line 179.
LaTeX Encoding Info:    Redeclaring text symbol \textthreesuperior (encoding TS
1) on input line 180.
LaTeX Encoding Info:    Redeclaring text symbol \textasciiacute (encoding TS1) 
on input line 181.
LaTeX Encoding Info:    Redeclaring text symbol \textmu (encoding TS1) on input
 line 182.
LaTeX Encoding Info:    Redeclaring text symbol \textparagraph (encoding TS1) o
n input line 183.
LaTeX Encoding Info:    Redeclaring text symbol \textperiodcentered (encoding T
S1) on input line 184.
LaTeX Encoding Info:    Redeclaring text symbol \textreferencemark (encoding TS
1) on input line 185.
LaTeX Encoding Info:    Redeclaring text symbol \textonesuperior (encoding TS1)
 on input line 186.
LaTeX Encoding Info:    Redeclaring text symbol \textordmasculine (encoding TS1
) on input line 187.
LaTeX Encoding Info:    Redeclaring text symbol \textsurd (encoding TS1) on inp
ut line 188.
LaTeX Encoding Info:    Redeclaring text symbol \textonequarter (encoding TS1) 
on input line 189.
LaTeX Encoding Info:    Redeclaring text symbol \textonehalf (encoding TS1) on 
input line 190.
LaTeX Encoding Info:    Redeclaring text symbol \textthreequarters (encoding TS
1) on input line 191.
LaTeX Encoding Info:    Redeclaring text symbol \texteuro (encoding TS1) on inp
ut line 192.
LaTeX Encoding Info:    Redeclaring text symbol \texttimes (encoding TS1) on in
put line 193.
LaTeX Encoding Info:    Redeclaring text symbol \textdiv (encoding TS1) on inpu
t line 194.
))
\g__um_fam_int=\count315
\g__um_fonts_used_int=\count316
\l__um_primecount_int=\count317
\g__um_primekern_muskip=\muskip18

(c:/texlive/2026/texmf-dist/tex/latex/unicode-math/unicode-math-table.tex)))

Package fontspec Info: 
(fontspec)             Font family 'TimesNewRoman(0)' created for font 'Times
(fontspec)             New Roman' with options [Ligatures=TeX].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.: <->"Times New
(fontspec)             Roman/OT:script=latn;language=dflt;mapping=tex-text;"
(fontspec)             - 'small caps'  (m/sc) with NFSS spec.: <->"Times New
(fontspec)             Roman/OT:script=latn;language=dflt;+smcp;mapping=tex-tex
t;"
(fontspec)             - 'bold' (b/n) with NFSS spec.: <->"Times New
(fontspec)             Roman/B/OT:script=latn;language=dflt;mapping=tex-text;"
(fontspec)             - 'bold small caps'  (b/sc) with NFSS spec.: <->"Times
(fontspec)             New
(fontspec)             Roman/B/OT:script=latn;language=dflt;+smcp;mapping=tex-t
ext;"
(fontspec)             - 'italic' (m/it) with NFSS spec.: <->"Times New
(fontspec)             Roman/I/OT:script=latn;language=dflt;mapping=tex-text;"
(fontspec)             - 'italic small caps'  (m/scit) with NFSS spec.:
(fontspec)             <->"Times New
(fontspec)             Roman/I/OT:script=latn;language=dflt;+smcp;mapping=tex-t
ext;"
(fontspec)             - 'bold italic' (b/it) with NFSS spec.: <->"Times New
(fontspec)             Roman/BI/OT:script=latn;language=dflt;mapping=tex-text;"

(fontspec)             - 'bold italic small caps'  (b/scit) with NFSS spec.:
(fontspec)             <->"Times New
(fontspec)             Roman/BI/OT:script=latn;language=dflt;+smcp;mapping=tex-
text;"


Package fontspec Info: 
(fontspec)             Font family 'TimesNewRoman(1)' created for font 'Times
(fontspec)             New Roman' with options [].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.: <->"Times New
(fontspec)             Roman/OT:script=latn;language=dflt;"
(fontspec)             - 'small caps'  (m/sc) with NFSS spec.: <->"Times New
(fontspec)             Roman/OT:script=latn;language=dflt;+smcp;"
(fontspec)             - 'bold' (b/n) with NFSS spec.: <->"Times New
(fontspec)             Roman/B/OT:script=latn;language=dflt;"
(fontspec)             - 'bold small caps'  (b/sc) with NFSS spec.: <->"Times
(fontspec)             New Roman/B/OT:script=latn;language=dflt;+smcp;"
(fontspec)             - 'italic' (m/it) with NFSS spec.: <->"Times New
(fontspec)             Roman/I/OT:script=latn;language=dflt;"
(fontspec)             - 'italic small caps'  (m/scit) with NFSS spec.:
(fontspec)             <->"Times New
(fontspec)             Roman/I/OT:script=latn;language=dflt;+smcp;"
(fontspec)             - 'bold italic' (b/it) with NFSS spec.: <->"Times New
(fontspec)             Roman/BI/OT:script=latn;language=dflt;"
(fontspec)             - 'bold italic small caps'  (b/scit) with NFSS spec.:
(fontspec)             <->"Times New
(fontspec)             Roman/BI/OT:script=latn;language=dflt;+smcp;"

LaTeX Font Info:    Overwriting math alphabet `\mathrm' in version `normal'
(Font)                  OT1/cmr/m/n --> TU/TimesNewRoman(1)/m/n on input line 1
8.
LaTeX Font Info:    Overwriting math alphabet `\mathit' in version `normal'
(Font)                  OT1/cmr/m/it --> TU/TimesNewRoman(1)/m/it on input line
 18.
LaTeX Font Info:    Overwriting math alphabet `\mathbf' in version `normal'
(Font)                  OT1/cmr/bx/n --> TU/TimesNewRoman(1)/b/n on input line 
18.

Package fontspec Info: 
(fontspec)             Font family 'Arial(0)' created for font 'Arial' with
(fontspec)             options [Ligatures=TeX].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.:
(fontspec)             <->"Arial/OT:script=latn;language=dflt;mapping=tex-text;
"
(fontspec)             - 'small caps'  (m/sc) with NFSS spec.:
(fontspec)             <->"Arial/OT:script=latn;language=dflt;+smcp;mapping=tex
-text;"
(fontspec)             - 'bold' (b/n) with NFSS spec.:
(fontspec)             <->"Arial/B/OT:script=latn;language=dflt;mapping=tex-tex
t;"
(fontspec)             - 'bold small caps'  (b/sc) with NFSS spec.:
(fontspec)             <->"Arial/B/OT:script=latn;language=dflt;+smcp;mapping=t
ex-text;"
(fontspec)             - 'italic' (m/it) with NFSS spec.:
(fontspec)             <->"Arial/I/OT:script=latn;language=dflt;mapping=tex-tex
t;"
(fontspec)             - 'italic small caps'  (m/scit) with NFSS spec.:
(fontspec)             <->"Arial/I/OT:script=latn;language=dflt;+smcp;mapping=t
ex-text;"
(fontspec)             - 'bold italic' (b/it) with NFSS spec.:
(fontspec)             <->"Arial/BI/OT:script=latn;language=dflt;mapping=tex-te
xt;"
(fontspec)             - 'bold italic small caps'  (b/scit) with NFSS spec.:
(fontspec)             <->"Arial/BI/OT:script=latn;language=dflt;+smcp;mapping=
tex-text;"


Package fontspec Info: 
(fontspec)             Font family 'Arial(1)' created for font 'Arial' with
(fontspec)             options [].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.:
(fontspec)             <->"Arial/OT:script=latn;language=dflt;"
(fontspec)             - 'small caps'  (m/sc) with NFSS spec.:
(fontspec)             <->"Arial/OT:script=latn;language=dflt;+smcp;"
(fontspec)             - 'bold' (b/n) with NFSS spec.:
(fontspec)             <->"Arial/B/OT:script=latn;language=dflt;"
(fontspec)             - 'bold small caps'  (b/sc) with NFSS spec.:
(fontspec)             <->"Arial/B/OT:script=latn;language=dflt;+smcp;"
(fontspec)             - 'italic' (m/it) with NFSS spec.:
(fontspec)             <->"Arial/I/OT:script=latn;language=dflt;"
(fontspec)             - 'italic small caps'  (m/scit) with NFSS spec.:
(fontspec)             <->"Arial/I/OT:script=latn;language=dflt;+smcp;"
(fontspec)             - 'bold italic' (b/it) with NFSS spec.:
(fontspec)             <->"Arial/BI/OT:script=latn;language=dflt;"
(fontspec)             - 'bold italic small caps'  (b/scit) with NFSS spec.:
(fontspec)             <->"Arial/BI/OT:script=latn;language=dflt;+smcp;"

LaTeX Font Info:    Overwriting math alphabet `\mathsf' in version `normal'
(Font)                  OT1/cmss/m/n --> TU/Arial(1)/m/n on input line 19.
LaTeX Font Info:    Overwriting math alphabet `\mathsf' in version `bold'
(Font)                  OT1/cmss/bx/n --> TU/Arial(1)/b/n on input line 19.

Package fontspec Info: 
(fontspec)             Consolas scale = 0.88.


Package fontspec Info: 
(fontspec)             Consolas scale = 0.88.


Package fontspec Info: 
(fontspec)             Consolas/B scale = 0.88.


Package fontspec Info: 
(fontspec)             Consolas/I scale = 0.88.


Package fontspec Info: 
(fontspec)             Consolas/BI scale = 0.88.


Package fontspec Info: 
(fontspec)             Font family 'Consolas(0)' created for font 'Consolas'
(fontspec)             with options
(fontspec)             [WordSpace={1,0,0},HyphenChar=None,PunctuationSpace=Word
Space,Scale=0.88].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.:
(fontspec)             <->s*[0.88]"Consolas/OT:script=latn;language=dflt;"
(fontspec)             - 'bold' (b/n) with NFSS spec.:
(fontspec)             <->s*[0.88]"Consolas/B/OT:script=latn;language=dflt;"
(fontspec)             - 'italic' (m/it) with NFSS spec.:
(fontspec)             <->s*[0.88]"Consolas/I/OT:script=latn;language=dflt;"
(fontspec)             - 'bold italic' (b/it) with NFSS spec.:
(fontspec)             <->s*[0.88]"Consolas/BI/OT:script=latn;language=dflt;"


Package fontspec Info: 
(fontspec)             Consolas scale = 0.88.


Package fontspec Info: 
(fontspec)             Consolas scale = 0.88.


Package fontspec Info: 
(fontspec)             Consolas/B scale = 0.88.


Package fontspec Info: 
(fontspec)             Consolas/I scale = 0.88.


Package fontspec Info: 
(fontspec)             Consolas/BI scale = 0.88.


Package fontspec Info: 
(fontspec)             Font family 'Consolas(1)' created for font 'Consolas'
(fontspec)             with options [Scale=0.88].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.:
(fontspec)             <->s*[0.88]"Consolas/OT:script=latn;language=dflt;"
(fontspec)             - 'bold' (b/n) with NFSS spec.:
(fontspec)             <->s*[0.88]"Consolas/B/OT:script=latn;language=dflt;"
(fontspec)             - 'italic' (m/it) with NFSS spec.:
(fontspec)             <->s*[0.88]"Consolas/I/OT:script=latn;language=dflt;"
(fontspec)             - 'bold italic' (b/it) with NFSS spec.:
(fontspec)             <->s*[0.88]"Consolas/BI/OT:script=latn;language=dflt;"

LaTeX Font Info:    Overwriting math alphabet `\mathtt' in version `normal'
(Font)                  OT1/cmtt/m/n --> TU/Consolas(1)/m/n on input line 19.
LaTeX Font Info:    Overwriting math alphabet `\mathtt' in version `bold'
(Font)                  OT1/cmtt/m/n --> TU/Consolas(1)/b/n on input line 19.
LaTeX Font Info:    Calculating math sizes for size <13> on input line 21.

Package fontspec Info: 
(fontspec)             Could not resolve font "TeX Gyre Termes Math/B" (it
(fontspec)             probably doesn't exist).


Package fontspec Info: 
(fontspec)             Font family 'TeXGyreTermesMath(0)' created for font
(fontspec)             'TeX Gyre Termes Math' with options
(fontspec)             [BoldItalicFont={},ItalicFont={},SmallCapsFont={},Script
=Math].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.: <->"TeX Gyre Termes
(fontspec)             Math/OT:script=math;language=dflt;"


Package fontspec Info: 
(fontspec)             Could not resolve font "TeX Gyre Termes Math/B" (it
(fontspec)             probably doesn't exist).


Package fontspec Info: 
(fontspec)             Font family 'TeXGyreTermesMath(1)' created for font
(fontspec)             'TeX Gyre Termes Math' with options
(fontspec)             [BoldItalicFont={},ItalicFont={},SmallCapsFont={},Script
=Math,SizeFeatures={{Size=11.31-},{Size=8.385-11.31,Font=TeX
(fontspec)             Gyre Termes
(fontspec)             Math,Style=MathScript},{Size=-8.385,Font=TeX Gyre
(fontspec)             Termes Math,Style=MathScriptScript}}].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.: <11.31->"TeX Gyre
(fontspec)             Termes
(fontspec)             Math/OT:script=math;language=dflt;"<8.385-11.31>"TeX
(fontspec)             Gyre Termes
(fontspec)             Math/OT:script=math;language=dflt;+ssty=0;"<-8.385>"TeX
(fontspec)             Gyre Termes Math/OT:script=math;language=dflt;+ssty=1;"

LaTeX Font Info:    Encoding `OT1' has changed to `TU' for symbol font
(Font)              `operators' in the math version `normal' on input line 21.
LaTeX Font Info:    Overwriting symbol font `operators' in version `normal'
(Font)                  OT1/cmr/m/n --> TU/TeXGyreTermesMath(1)/m/n on input li
ne 21.
LaTeX Font Info:    Encoding `OT1' has changed to `TU' for symbol font
(Font)              `operators' in the math version `bold' on input line 21.
LaTeX Font Info:    Overwriting symbol font `operators' in version `bold'
(Font)                  OT1/cmr/bx/n --> TU/TeXGyreTermesMath(1)/b/n on input l
ine 21.

Package fontspec Info: 
(fontspec)             TeX Gyre Termes Math scale = 1.0001.


Package fontspec Info: 
(fontspec)             Could not resolve font "TeX Gyre Termes Math/B" (it
(fontspec)             probably doesn't exist).


Package fontspec Info: 
(fontspec)             TeX Gyre Termes Math scale = 1.0001.


Package fontspec Info: 
(fontspec)             TeX Gyre Termes Math scale = 1.0001.


Package fontspec Info: 
(fontspec)             TeX Gyre Termes Math scale = 1.0001.


Package fontspec Info: 
(fontspec)             Font family 'TeXGyreTermesMath(2)' created for font
(fontspec)             'TeX Gyre Termes Math' with options
(fontspec)             [BoldItalicFont={},ItalicFont={},SmallCapsFont={},Script
=Math,SizeFeatures={{Size=11.31-},{Size=8.385-11.31,Font=TeX
(fontspec)             Gyre Termes
(fontspec)             Math,Style=MathScript},{Size=-8.385,Font=TeX Gyre
(fontspec)             Termes
(fontspec)             Math,Style=MathScriptScript}},ScaleAgain=1.0001,FontAdju
stment={\fontdimen
(fontspec)             8\font =8.242pt\relax \fontdimen 9\font =5.59pt\relax
(fontspec)             \fontdimen 10\font =5.59pt\relax \fontdimen 11\font
(fontspec)             =7.774pt\relax \fontdimen 12\font =3.458pt\relax
(fontspec)             \fontdimen 13\font =4.407pt\relax \fontdimen 14\font
(fontspec)             =4.407pt\relax \fontdimen 15\font =3.692pt\relax
(fontspec)             \fontdimen 16\font =2.886pt\relax \fontdimen 17\font
(fontspec)             =2.886pt\relax \fontdimen 18\font =2.886pt\relax
(fontspec)             \fontdimen 19\font =1.443pt\relax \fontdimen 22\font
(fontspec)             =3.25pt\relax \fontdimen 20\font =0pt\relax \fontdimen
(fontspec)             21\font =0pt\relax }].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.:
(fontspec)             <11.31->s*[1.0001]"TeX Gyre Termes
(fontspec)             Math/OT:script=math;language=dflt;"<8.385-11.31>s*[1.000
1]"TeX
(fontspec)             Gyre Termes
(fontspec)             Math/OT:script=math;language=dflt;+ssty=0;"<-8.385>s*[1.
0001]"TeX
(fontspec)             Gyre Termes Math/OT:script=math;language=dflt;+ssty=1;"

LaTeX Font Info:    Encoding `OMS' has changed to `TU' for symbol font
(Font)              `symbols' in the math version `normal' on input line 21.
LaTeX Font Info:    Overwriting symbol font `symbols' in version `normal'
(Font)                  OMS/cmsy/m/n --> TU/TeXGyreTermesMath(2)/m/n on input l
ine 21.
LaTeX Font Info:    Encoding `OMS' has changed to `TU' for symbol font
(Font)              `symbols' in the math version `bold' on input line 21.
LaTeX Font Info:    Overwriting symbol font `symbols' in version `bold'
(Font)                  OMS/cmsy/b/n --> TU/TeXGyreTermesMath(2)/b/n on input l
ine 21.

Package fontspec Info: 
(fontspec)             TeX Gyre Termes Math scale = 0.9999.


Package fontspec Info: 
(fontspec)             Could not resolve font "TeX Gyre Termes Math/B" (it
(fontspec)             probably doesn't exist).


Package fontspec Info: 
(fontspec)             TeX Gyre Termes Math scale = 0.9999.


Package fontspec Info: 
(fontspec)             TeX Gyre Termes Math scale = 0.9999.


Package fontspec Info: 
(fontspec)             TeX Gyre Termes Math scale = 0.9999.


Package fontspec Info: 
(fontspec)             Font family 'TeXGyreTermesMath(3)' created for font
(fontspec)             'TeX Gyre Termes Math' with options
(fontspec)             [BoldItalicFont={},ItalicFont={},SmallCapsFont={},Script
=Math,SizeFeatures={{Size=11.31-},{Size=8.385-11.31,Font=TeX
(fontspec)             Gyre Termes
(fontspec)             Math,Style=MathScript},{Size=-8.385,Font=TeX Gyre
(fontspec)             Termes
(fontspec)             Math,Style=MathScriptScript}},ScaleAgain=0.9999,FontAdju
stment={\fontdimen
(fontspec)             8\font =0.676pt\relax \fontdimen 9\font =1.3pt\relax
(fontspec)             \fontdimen 10\font =1.3pt\relax \fontdimen 11\font
(fontspec)             =1.3pt\relax \fontdimen 12\font =5.629pt\relax
(fontspec)             \fontdimen 13\font =0pt\relax }].
(fontspec)              
(fontspec)              This font family consists of the following NFSS
(fontspec)             series/shapes:
(fontspec)              
(fontspec)             - 'normal' (m/n) with NFSS spec.:
(fontspec)             <11.31->s*[0.9999]"TeX Gyre Termes
(fontspec)             Math/OT:script=math;language=dflt;"<8.385-11.31>s*[0.999
9]"TeX
(fontspec)             Gyre Termes
(fontspec)             Math/OT:script=math;language=dflt;+ssty=0;"<-8.385>s*[0.
9999]"TeX
(fontspec)             Gyre Termes Math/OT:script=math;language=dflt;+ssty=1;"

LaTeX Font Info:    Encoding `OMX' has changed to `TU' for symbol font
(Font)              `largesymbols' in the math version `normal' on input line 2
1.
LaTeX Font Info:    Overwriting symbol font `largesymbols' in version `normal'
(Font)                  OMX/cmex/m/n --> TU/TeXGyreTermesMath(3)/m/n on input l
ine 21.
LaTeX Font Info:    Encoding `OMX' has changed to `TU' for symbol font
(Font)              `largesymbols' in the math version `bold' on input line 21.

LaTeX Font Info:    Overwriting symbol font `largesymbols' in version `bold'
(Font)                  OMX/cmex/m/n --> TU/TeXGyreTermesMath(3)/b/n on input l
ine 21.

(c:/texlive/2026/texmf-dist/tex/latex/polyglossia/polyglossia.sty
Package: polyglossia 2026/09/11 v2.13 Modern multilingual typesetting with XeLa
TeX and LuaLaTeX

(c:/texlive/2026/texmf-dist/tex/latex/etoolbox/etoolbox.sty
Package: etoolbox 2025/10/02 v2.5m e-TeX tools for LaTeX (JAW)
\etb@tempcnta=\count318
)
\l_xpg_alias_keyvals_int=\count319

(c:/texlive/2026/texmf-dist/tex/latex/polyglossia/gloss-latex.ldf
File: gloss-latex.ldf 2026/09/11 v2.13 polyglossia: module for default language

))
(c:/texlive/2026/texmf-dist/tex/latex/polyglossia/gloss-vietnamese.ldf
File: gloss-vietnamese.ldf 2026/09/11 v2.13 polyglossia: module for Vietnamese
)

Package polyglossia Info: Default language is vietnamese


(c:/texlive/2026/texmf-dist/tex/latex/polyglossia/gloss-english.ldf
File: gloss-english.ldf 2026/09/11 v2.13 polyglossia: module for English
)
(c:/texlive/2026/texmf-dist/tex/latex/setspace/setspace.sty
Package: setspace 2022/12/04 v6.7b set line spacing
)
(c:/texlive/2026/texmf-dist/tex/latex/tools/indentfirst.sty
Package: indentfirst 2023/07/02 v1.03 Indent first paragraph (DPC)
)
(c:/texlive/2026/texmf-dist/tex/latex/microtype/microtype.sty
Package: microtype 2026/03/01 v3.2d Micro-typographical refinements (RS)
\MT@toks=\toks24
\MT@tempbox=\box56
\MT@count=\count320
LaTeX Info: Redefining \noprotrusionifhmode on input line 1084.
LaTeX Info: Redefining \leftprotrusion on input line 1085.
\MT@prot@toks=\toks25
LaTeX Info: Redefining \rightprotrusion on input line 1104.
LaTeX Info: Redefining \textls on input line 1449.
\MT@outer@kern=\dimen181
LaTeX Info: Redefining \microtypecontext on input line 2053.
LaTeX Info: Redefining \textmicrotypecontext on input line 2070.
\MT@listname@count=\count321

(c:/texlive/2026/texmf-dist/tex/latex/microtype/microtype-xetex.def
File: microtype-xetex.def 2026/03/01 v3.2d Definitions specific to xetex (RS)
LaTeX Info: Redefining \lsstyle on input line 443.
LaTeX Info: Redefining \lslig on input line 451.
\MT@outer@space=\skip58
)
Package microtype Info: Loading configuration file microtype.cfg.

(c:/texlive/2026/texmf-dist/tex/latex/microtype/microtype.cfg
File: microtype.cfg 2026/03/01 v3.2d microtype main configuration file (RS)
)
LaTeX Info: Redefining \microtypesetup on input line 3065.
)
(c:/texlive/2026/texmf-dist/tex/latex/adjustbox/adjustbox.sty
Package: adjustbox 2025/02/26 v1.3c Adjusting TeX boxes (trim, clip, ...)

(c:/texlive/2026/texmf-dist/tex/latex/xkeyval/xkeyval.sty
Package: xkeyval 2025/11/04 v2.10 package option processing (HA)

(c:/texlive/2026/texmf-dist/tex/generic/xkeyval/xkeyval.tex
(c:/texlive/2026/texmf-dist/tex/generic/xkeyval/xkvutils.tex
\XKV@toks=\toks26
\XKV@tempa@toks=\toks27
\XKV@tempb@toks=\toks28
)
\XKV@depth=\count322
File: xkeyval.tex 2014/12/03 v2.7a key=value parser (HA)
))
(c:/texlive/2026/texmf-dist/tex/latex/adjustbox/adjcalc.sty
Package: adjcalc 2012/05/16 v1.1 Provides advanced setlength with multiple back
-ends (calc, etex, pgfmath)
)
(c:/texlive/2026/texmf-dist/tex/latex/adjustbox/trimclip.sty
Package: trimclip 2025/02/21 v1.2a Trim and clip general TeX material

(c:/texlive/2026/texmf-dist/tex/latex/graphics/graphicx.sty
Package: graphicx 2026-06-26 v1.2e Enhanced LaTeX Graphics (DPC,SPQR)

(c:/texlive/2026/texmf-dist/tex/latex/graphics/graphics.sty
Package: graphics 2026-05-17 v1.4h Standard LaTeX Graphics (DPC,SPQR)

(c:/texlive/2026/texmf-dist/tex/latex/graphics/trig.sty
Package: trig 2023/12/02 v1.11 sin cos tan (DPC)
)
(c:/texlive/2026/texmf-dist/tex/latex/graphics-cfg/graphics.cfg
File: graphics.cfg 2016/06/04 v1.11 sample graphics configuration
)
Package graphics Info: Driver file: xetex.def on input line 106.

(c:/texlive/2026/texmf-dist/tex/latex/graphics-def/xetex.def
File: xetex.def 2025/11/01 v5.0p Graphics/color driver for xetex
))
\Gin@req@height=\dimen182
\Gin@req@width=\dimen183
)
(c:/texlive/2026/texmf-dist/tex/latex/collectbox/collectbox.sty
Package: collectbox 2022/10/17 v0.4c Collect macro arguments as boxes
\collectedbox=\box57
)
\tc@llx=\dimen184
\tc@lly=\dimen185
\tc@urx=\dimen186
\tc@ury=\dimen187
Package trimclip Info: Using driver 'tc-xetex.def'.

(c:/texlive/2026/texmf-dist/tex/latex/adjustbox/tc-xetex.def
File: tc-xetex.def 2019/01/04 v2.2 Clipping driver for xetex
))
\adjbox@Width=\dimen188
\adjbox@Height=\dimen189
\adjbox@Depth=\dimen190
\adjbox@Totalheight=\dimen191
\adjbox@pwidth=\dimen192
\adjbox@pheight=\dimen193
\adjbox@pdepth=\dimen194
\adjbox@ptotalheight=\dimen195

(c:/texlive/2026/texmf-dist/tex/latex/varwidth/varwidth.sty
Package: varwidth 2009/03/30 ver 0.92;  Variable-width minipages
\@vwid@box=\box58
\sift@deathcycles=\count323
\@vwid@loff=\dimen196
\@vwid@roff=\dimen197
)
==> First Aid for varwidth.sty applied!
) (c:/texlive/2026/texmf-dist/tex/latex/xcolor/xcolor.sty
Package: xcolor 2024/09/29 v3.02 LaTeX color extensions (UK)

(c:/texlive/2026/texmf-dist/tex/latex/graphics-cfg/color.cfg
File: color.cfg 2016/01/02 v1.6 sample color configuration
)
Package xcolor Info: Driver file: xetex.def on input line 274.

(c:/texlive/2026/texmf-dist/tex/latex/graphics/mathcolor.ltx)
Package xcolor Info: Model `cmy' substituted by `cmy0' on input line 1349.
Package xcolor Info: Model `RGB' extended on input line 1365.
Package xcolor Info: Model `HTML' substituted by `rgb' on input line 1367.
Package xcolor Info: Model `Hsb' substituted by `hsb' on input line 1368.
Package xcolor Info: Model `tHsb' substituted by `hsb' on input line 1369.
Package xcolor Info: Model `HSB' substituted by `hsb' on input line 1370.
Package xcolor Info: Model `Gray' substituted by `gray' on input line 1371.
Package xcolor Info: Model `wave' substituted by `hsb' on input line 1372.
)
(c:/texlive/2026/texmf-dist/tex/latex/colortbl/colortbl.sty
Package: colortbl 2026/05/01 v1.0l Color table columns (DPC)

(c:/texlive/2026/texmf-dist/tex/latex/tools/array.sty
Package: array 2026/06/26 v2.7b Tabular extension package (FMi)
\col@sep=\dimen198
\ar@mcellbox=\box59
\extrarowheight=\dimen199
\NC@list=\toks29
\extratabsurround=\skip59
\backup@length=\skip60
\ar@cellbox=\box60
)
new hooks used!!
\minrowclearance=\skip61
\rownum=\count324
) (c:/texlive/2026/texmf-dist/tex/latex/float/float.sty
Package: float 2001/11/08 v1.3d Float enhancements (AL)
\c@float@type=\count325
\float@exts=\toks30
\float@box=\box61
\@float@everytoks=\toks31
\@floatcapt=\box62
)
(c:/texlive/2026/texmf-dist/tex/latex/caption/caption.sty
Package: caption 2023/08/05 v3.6o Customizing captions (AR)

(c:/texlive/2026/texmf-dist/tex/latex/caption/caption3.sty
Package: caption3 2023/07/31 v2.4d caption3 kernel (AR)
\caption@tempdima=\dimen256
\captionmargin=\dimen257
\caption@leftmargin=\dimen258
\caption@rightmargin=\dimen259
\caption@width=\dimen260
\caption@indent=\dimen261
\caption@parindent=\dimen262
\caption@hangindent=\dimen263
Package caption Info: Standard document class detected.
)
\c@caption@flags=\count326
\c@continuedfloat=\count327
Package caption Info: float package is loaded.
Package caption Info: scrextend package is loaded.
\caption@addmargin@hsize=\dimen264
\caption@addmargin@linewidth=\dimen265
)
(c:/texlive/2026/texmf-dist/tex/latex/caption/subcaption.sty
Package: subcaption 2023/07/28 v1.6b Sub-captions (AR)
Package caption Info: New subtype `subfigure' on input line 238.
\c@subfigure=\count328
Package caption Info: New subtype `subtable' on input line 238.
\c@subtable=\count329
)
==> First Aid for subcaption.sty applied!
(c:/texlive/2026/texmf-dist/tex/latex/booktabs/booktabs.sty
Package: booktabs 2020/01/12 v1.61803398 Publication quality tables
\heavyrulewidth=\dimen266
\lightrulewidth=\dimen267
\cmidrulewidth=\dimen268
\belowrulesep=\dimen269
\belowbottomsep=\dimen270
\aboverulesep=\dimen271
\abovetopsep=\dimen272
\cmidrulesep=\dimen273
\cmidrulekern=\dimen274
\defaultaddspace=\dimen275
\@cmidla=\count330
\@cmidlb=\count331
\@aboverulesep=\dimen276
\@belowrulesep=\dimen277
\@thisruleclass=\count332
\@lastruleclass=\count333
\@thisrulewidth=\dimen278
)
(c:/texlive/2026/texmf-dist/tex/latex/tools/tabularx.sty
Package: tabularx 2026-06-01 v2.12a `tabularx' package (DPC)
\TX@col@width=\dimen279
\TX@old@table=\dimen280
\TX@old@col=\dimen281
\TX@target=\dimen282
\TX@delta=\dimen283
\TX@cols=\count334
\TX@ftn=\toks32
)
(c:/texlive/2026/texmf-dist/tex/latex/tools/longtable.sty
Package: longtable 2026-10-05 v4.28 Multi-page Table package (DPC)
\LTleft=\skip62
\LTright=\skip63
\LTpre=\skip64
\LTpost=\skip65
\LTchunksize=\count335
\LTcapwidth=\dimen284
\LT@head=\box63
\LT@firsthead=\box64
\LT@foot=\box65
\LT@lastfoot=\box66
\LT@gbox=\box67
\LT@cols=\count336
\LT@rows=\count337
\c@LT@tables=\count338
\c@LT@chunks=\count339
\LT@p@ftn=\toks33
)
(c:/texlive/2026/texmf-dist/tex/latex/siunitx/siunitx.sty
Package: siunitx 2026-11-06 v3.6.7 A comprehensive (SI) units package
\l__siunitx_number_uncert_offset_int=\count340
\l__siunitx_number_exponent_fixed_int=\count341
\l__siunitx_number_min_decimal_int=\count342
\l__siunitx_number_min_integer_int=\count343
\l__siunitx_number_round_precision_int=\count344
\l__siunitx_number_lower_threshold_int=\count345
\l__siunitx_number_upper_threshold_int=\count346
\l__siunitx_number_group_first_int=\count347
\l__siunitx_number_group_size_int=\count348
\l__siunitx_number_group_min_int=\count349
\l__siunitx_number_group_minimum_int=\count350
\l__siunitx_compound_count_int=\count351

Include code introduced on 2026-09-12
\l__siunitx_table_tmp_box=\box68
\l__siunitx_table_tmp_dim=\dimen285
\l__siunitx_table_column_width_dim=\dimen286
\l__siunitx_table_integer_box=\box69
\l__siunitx_table_decimal_box=\box70
\l__siunitx_table_uncert_box=\box71
\l__siunitx_table_before_box=\box72
\l__siunitx_table_after_box=\box73
\l__siunitx_table_before_dim=\dimen287
\l__siunitx_table_carry_dim=\dimen288
\l__siunitx_unit_tmp_int=\count352
\l__siunitx_unit_position_int=\count353
\l__siunitx_unit_total_int=\count354
\l__siunitx_sexagesimal_tmp_dim=\dimen289
\l__siunitx_sexagesimal_marker_box=\box74
\l__siunitx_sexagesimal_unit_box=\box75
)

Package siunitx Info: Option "detect-all" has been deprecated in this release.
(siunitx)             
(siunitx)             Use "mode = match, propagate-math-font = true,
(siunitx)             reset-math-version = false, reset-text-family = false,
(siunitx)             reset-text-series = false, reset-text-shape = false,
(siunitx)             text-family-to-math = true, text-series-to-math = true"
(siunitx)             as a replacement.

 (c:/texlive/2026/texmf-dist/tex/latex/enumitem/enumitem.sty
Package: enumitem 2025/02/06 v3.11 Customized lists
\labelindent=\skip66
\enit@outerparindent=\dimen290
\enit@toks=\toks34
\enit@inbox=\box76
\enit@count@id=\count355
\enitdp@description=\count356
)
(c:/texlive/2026/texmf-dist/tex/latex/pgf/frontendlayer/tikz.sty
(c:/texlive/2026/texmf-dist/tex/latex/pgf/basiclayer/pgf.sty
(c:/texlive/2026/texmf-dist/tex/latex/pgf/utilities/pgfrcs.sty
(c:/texlive/2026/texmf-dist/tex/generic/pgf/utilities/pgfutil-common.tex
\pgfutil@everybye=\toks35
\pgfutil@tempdima=\dimen291
\pgfutil@tempdimb=\dimen292
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/utilities/pgfutil-latex.def
\pgfutil@abb=\box77
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/utilities/pgfrcs.code.tex
(c:/texlive/2026/texmf-dist/tex/generic/pgf/pgf.revision.tex)
Package: pgfrcs 2026-08-01 v3.1.12 (3.1.12)
))
Package: pgf 2026-08-01 v3.1.12 (3.1.12)

(c:/texlive/2026/texmf-dist/tex/latex/pgf/basiclayer/pgfcore.sty
(c:/texlive/2026/texmf-dist/tex/latex/pgf/systemlayer/pgfsys.sty
(c:/texlive/2026/texmf-dist/tex/generic/pgf/systemlayer/pgfsys.code.tex
Package: pgfsys 2026-08-01 v3.1.12 (3.1.12)

(c:/texlive/2026/texmf-dist/tex/generic/pgf/utilities/pgfkeys.code.tex
\pgfkeys@pathtoks=\toks36
\pgfkeys@temptoks=\toks37

(c:/texlive/2026/texmf-dist/tex/generic/pgf/utilities/pgfkeyslibraryfiltered.co
de.tex
\pgfkeys@tmptoks=\toks38
))
\pgf@x=\dimen293
\pgf@y=\dimen294
\pgf@xa=\dimen295
\pgf@ya=\dimen296
\pgf@xb=\dimen297
\pgf@yb=\dimen298
\pgf@xc=\dimen299
\pgf@yc=\dimen300
\pgf@xd=\dimen301
\pgf@yd=\dimen302
\w@pgf@writea=\write3
\r@pgf@reada=\read2
\c@pgf@counta=\count357
\c@pgf@countb=\count358
\c@pgf@countc=\count359
\c@pgf@countd=\count360
\t@pgf@toka=\toks39
\t@pgf@tokb=\toks40
\t@pgf@tokc=\toks41
\pgf@sys@id@count=\count361
 (c:/texlive/2026/texmf-dist/tex/generic/pgf/systemlayer/pgf.cfg
File: pgf.cfg 2026-08-01 v3.1.12 (3.1.12)
)
Driver file for pgf: pgfsys-xetex.def

(c:/texlive/2026/texmf-dist/tex/generic/pgf/systemlayer/pgfsys-xetex.def
File: pgfsys-xetex.def 2026-08-01 v3.1.12 (3.1.12)

(c:/texlive/2026/texmf-dist/tex/generic/pgf/systemlayer/pgfsys-dvipdfmx.def
File: pgfsys-dvipdfmx.def 2026-08-01 v3.1.12 (3.1.12)

(c:/texlive/2026/texmf-dist/tex/generic/pgf/systemlayer/pgfsys-common-pdf.def
File: pgfsys-common-pdf.def 2026-08-01 v3.1.12 (3.1.12)
)
\pgfsys@objnum=\count362
)))
(c:/texlive/2026/texmf-dist/tex/generic/pgf/systemlayer/pgfsyssoftpath.code.tex
File: pgfsyssoftpath.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgfsyssoftpath@smallbuffer@items=\count363
\pgfsyssoftpath@bigbuffer@items=\count364
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/systemlayer/pgfsysprotocol.code.tex
File: pgfsysprotocol.code.tex 2026-08-01 v3.1.12 (3.1.12)
)) (c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcore.code.tex
Package: pgfcore 2026-08-01 v3.1.12 (3.1.12)

(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmath.code.tex
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathutil.code.tex)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathparser.code.tex
\pgfmath@dimen=\dimen303
\pgfmath@count=\count365
\pgfmath@box=\box78
\pgfmath@toks=\toks42
\pgfmath@stack@operand=\toks43
\pgfmath@stack@operation=\toks44
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfunctions.code.tex)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfunctions.basic.code.te
x)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfunctions.trigonometric
.code.tex)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfunctions.random.code.t
ex)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfunctions.comparison.co
de.tex)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfunctions.base.code.tex
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfunctions.round.code.te
x)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfunctions.misc.code.tex
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfunctions.integerarithm
etics.code.tex)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathcalc.code.tex)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmathfloat.code.tex
\c@pgfmathroundto@lastzeros=\count366
))
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfint.code.tex)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorepoints.code.tex
File: pgfcorepoints.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgf@picminx=\dimen304
\pgf@picmaxx=\dimen305
\pgf@picminy=\dimen306
\pgf@picmaxy=\dimen307
\pgf@pathminx=\dimen308
\pgf@pathmaxx=\dimen309
\pgf@pathminy=\dimen310
\pgf@pathmaxy=\dimen311
\pgf@xx=\dimen312
\pgf@xy=\dimen313
\pgf@yx=\dimen314
\pgf@yy=\dimen315
\pgf@zx=\dimen316
\pgf@zy=\dimen317
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorepathconstruct.cod
e.tex
File: pgfcorepathconstruct.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgf@path@lastx=\dimen318
\pgf@path@lasty=\dimen319
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorepathusage.code.te
x
File: pgfcorepathusage.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgf@shorten@end@additional=\dimen320
\pgf@shorten@start@additional=\dimen321
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorescopes.code.tex
File: pgfcorescopes.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgfpic=\box79
\pgf@hbox=\box80
\pgf@layerbox@main=\box81
\pgf@picture@serial@count=\count367
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcoregraphicstate.code
.tex
File: pgfcoregraphicstate.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgflinewidth=\dimen322
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcoretransformations.c
ode.tex
File: pgfcoretransformations.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgf@pt@x=\dimen323
\pgf@pt@y=\dimen324
\pgf@pt@temp=\dimen325
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorequick.code.tex
File: pgfcorequick.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcoreobjects.code.tex
File: pgfcoreobjects.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorepathprocessing.co
de.tex
File: pgfcorepathprocessing.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorearrows.code.tex
File: pgfcorearrows.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgfarrowsep=\dimen326
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcoreshade.code.tex
File: pgfcoreshade.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgf@max=\dimen327
\pgf@sys@shading@range@num=\count368
\pgf@shadingcount=\count369
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcoreimage.code.tex
File: pgfcoreimage.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcoreexternal.code.tex
File: pgfcoreexternal.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgfexternal@startupbox=\box82
) (c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorelayers.code.tex
File: pgfcorelayers.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcoretransparency.code
.tex
File: pgfcoretransparency.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorepatterns.code.tex
File: pgfcorepatterns.code.tex 2026-08-01 v3.1.12 (3.1.12)
) (c:/texlive/2026/texmf-dist/tex/generic/pgf/basiclayer/pgfcorerdf.code.tex
File: pgfcorerdf.code.tex 2026-08-01 v3.1.12 (3.1.12)
))) (c:/texlive/2026/texmf-dist/tex/generic/pgf/modules/pgfmoduleshapes.code.te
x
File: pgfmoduleshapes.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgfnodeparttextbox=\box83
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/modules/pgfmoduleplot.code.tex
File: pgfmoduleplot.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/latex/pgf/compatibility/pgfcomp-version-0-65.st
y
Package: pgfcomp-version-0-65 2026-08-01 v3.1.12 (3.1.12)
\pgf@nodesepstart=\dimen328
\pgf@nodesepend=\dimen329
)
(c:/texlive/2026/texmf-dist/tex/latex/pgf/compatibility/pgfcomp-version-1-18.st
y
Package: pgfcomp-version-1-18 2026-08-01 v3.1.12 (3.1.12)
)) (c:/texlive/2026/texmf-dist/tex/latex/pgf/utilities/pgffor.sty
(c:/texlive/2026/texmf-dist/tex/latex/pgf/utilities/pgfkeys.sty
(c:/texlive/2026/texmf-dist/tex/generic/pgf/utilities/pgfkeys.code.tex))
(c:/texlive/2026/texmf-dist/tex/latex/pgf/math/pgfmath.sty
(c:/texlive/2026/texmf-dist/tex/generic/pgf/math/pgfmath.code.tex))
(c:/texlive/2026/texmf-dist/tex/generic/pgf/utilities/pgffor.code.tex
Package: pgffor 2026-08-01 v3.1.12 (3.1.12)
\pgffor@iter=\dimen330
\pgffor@skip=\dimen331
\pgffor@stack=\toks45
\pgffor@toks=\toks46
))
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/tikz.code.tex
Package: tikz 2026-08-01 v3.1.12 (3.1.12)

(c:/texlive/2026/texmf-dist/tex/generic/pgf/libraries/pgflibraryplothandlers.co
de.tex
File: pgflibraryplothandlers.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgf@plot@mark@count=\count370
\pgfplotmarksize=\dimen332
)
\tikz@lastx=\dimen333
\tikz@lasty=\dimen334
\tikz@lastxsaved=\dimen335
\tikz@lastysaved=\dimen336
\tikz@lastmovetox=\dimen337
\tikz@lastmovetoy=\dimen338
\tikzleveldistance=\dimen339
\tikzsiblingdistance=\dimen340
\tikz@figbox=\box84
\tikz@figbox@bg=\box85
\tikz@tempbox=\box86
\tikz@tempbox@bg=\box87
\tikztreelevel=\count371
\tikznumberofchildren=\count372
\tikznumberofcurrentchild=\count373
\tikz@fig@count=\count374

(c:/texlive/2026/texmf-dist/tex/generic/pgf/modules/pgfmodulematrix.code.tex
File: pgfmodulematrix.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgfmatrixcurrentrow=\count375
\pgfmatrixcurrentcolumn=\count376
\pgf@matrix@numberofcolumns=\count377
)
\tikz@expandcount=\count378

(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
brarytopaths.code.tex
File: tikzlibrarytopaths.code.tex 2026-08-01 v3.1.12 (3.1.12)
)))
(c:/texlive/2026/texmf-dist/tex/generic/pgf/libraries/pgflibraryarrows.meta.cod
e.tex
File: pgflibraryarrows.meta.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgfarrowinset=\dimen341
\pgfarrowlength=\dimen342
\pgfarrowwidth=\dimen343
\pgfarrowlinewidth=\dimen344
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
brarypositioning.code.tex
File: tikzlibrarypositioning.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
brarycalc.code.tex
File: tikzlibrarycalc.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
braryfit.code.tex
File: tikzlibraryfit.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
brarybackgrounds.code.tex
File: tikzlibrarybackgrounds.code.tex 2026-08-01 v3.1.12 (3.1.12)
\pgf@layerbox@background=\box88
\pgf@layerboxsaved@background=\box89
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
braryshapes.geometric.code.tex
File: tikzlibraryshapes.geometric.code.tex 2026-08-01 v3.1.12 (3.1.12)

(c:/texlive/2026/texmf-dist/tex/generic/pgf/libraries/shapes/pgflibraryshapes.g
eometric.code.tex
File: pgflibraryshapes.geometric.code.tex 2026-08-01 v3.1.12 (3.1.12)
))
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
braryshapes.misc.code.tex
File: tikzlibraryshapes.misc.code.tex 2026-08-01 v3.1.12 (3.1.12)

(c:/texlive/2026/texmf-dist/tex/generic/pgf/libraries/shapes/pgflibraryshapes.m
isc.code.tex
File: pgflibraryshapes.misc.code.tex 2026-08-01 v3.1.12 (3.1.12)
))
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
brarymatrix.code.tex
File: tikzlibrarymatrix.code.tex 2026-08-01 v3.1.12 (3.1.12)
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
brarydecorations.pathreplacing.code.tex
(c:/texlive/2026/texmf-dist/tex/generic/pgf/frontendlayer/tikz/libraries/tikzli
brarydecorations.code.tex
(c:/texlive/2026/texmf-dist/tex/generic/pgf/modules/pgfmoduledecorations.code.t
ex
\pgfdecoratedcompleteddistance=\dimen345
\pgfdecoratedremainingdistance=\dimen346
\pgfdecoratedinputsegmentcompleteddistance=\dimen347
\pgfdecoratedinputsegmentremainingdistance=\dimen348
\pgf@decorate@distancetomove=\dimen349
\pgf@decorate@repeatstate=\count379
\pgfdecorationsegmentamplitude=\dimen350
\pgfdecorationsegmentlength=\dimen351
)
\tikz@lib@dec@box=\box90
)
(c:/texlive/2026/texmf-dist/tex/generic/pgf/libraries/decorations/pgflibrarydec
orations.pathreplacing.code.tex))
(c:/texlive/2026/texmf-dist/tex/latex/bytefield/bytefield.sty
Package: bytefield 2025/01/25 v2.9 Network protocol diagrams
\bytefield@height=\skip67
\bytefield@height@increment=\skip68
\entire@bytefield@picture=\box91
\bf@bitwidth=\skip69
\bf@bitheight=\skip70
\units@wide=\skip71
\units@tall=\skip72
\units@high=\skip73
\header@xpos=\skip74
\c@header@val=\count380
\c@max@header@val=\count381
\curly@box=\box92
\wordlabelr@start=\skip75
\wordlabelr@end=\skip76
\wordlabell@start=\skip77
\wordlabell@end=\skip78
\total@lbox@width=\skip79
\label@box@width=\skip80
\label@box@height=\skip81
\word@label@box=\box93
)
(c:/texlive/2026/texmf-dist/tex/latex/listings/listings.sty
\lst@mode=\count382
\lst@gtempboxa=\box94
\lst@token=\toks47
\lst@length=\count383
\lst@currlwidth=\dimen352
\lst@column=\count384
\lst@pos=\count385
\lst@lostspace=\dimen353
\lst@width=\dimen354
\lst@newlines=\count386
\lst@lineno=\count387
\lst@maxwidth=\dimen355

(c:/texlive/2026/texmf-dist/tex/latex/listings/lstpatch.sty
File: lstpatch.sty 2025/11/14 1.11b (Carsten Heinz)
)
(c:/texlive/2026/texmf-dist/tex/latex/listings/lstmisc.sty
File: lstmisc.sty 2025/11/14 1.11b (Carsten Heinz)
\c@lstnumber=\count388
\lst@skipnumbers=\count389
\lst@framebox=\box95
)
(c:/texlive/2026/texmf-dist/tex/latex/listings/listings.cfg
File: listings.cfg 2025/11/14 1.11b listings configuration
))
Package: listings 2025/11/14 1.11b (Carsten Heinz)

(c:/texlive/2026/texmf-dist/tex/latex/listings/lstlang1.sty
File: lstlang1.sty 2025/11/14 1.11b listings language file
)
(c:/texlive/2026/texmf-dist/tex/latex/fancyhdr/fancyhdr.sty
Package: fancyhdr 2025/02/07 v5.2 Extensive control of page headers and footers

\f@nch@headwidth=\skip82
\f@nch@offset@elh=\skip83
\f@nch@offset@erh=\skip84
\f@nch@offset@olh=\skip85
\f@nch@offset@orh=\skip86
\f@nch@offset@elf=\skip87
\f@nch@offset@erf=\skip88
\f@nch@offset@olf=\skip89
\f@nch@offset@orf=\skip90
\f@nch@height=\skip91
\f@nch@footalignment=\skip92
\f@nch@widthL=\skip93
\f@nch@widthC=\skip94
\f@nch@widthR=\skip95
\@temptokenb=\toks48
)
(c:/texlive/2026/texmf-dist/tex/latex/natbib/natbib.sty
Package: natbib 2010/09/13 8.31b (PWD, AO)
\bibhang=\skip96
\bibsep=\skip97
LaTeX Info: Redefining \cite on input line 694.
\c@NAT@ctr=\count390
)
(c:/texlive/2026/texmf-dist/tex/latex/url/url.sty
\Urlmuskip=\muskip19
Package: url 2013/09/16  ver 3.4  Verb mode for urls, etc.
)
(c:/texlive/2026/texmf-dist/tex/latex/hyperref/hyperref.sty
Package: hyperref 2026-11-03 v7.01t Hypertext links for LaTeX

(c:/texlive/2026/texmf-dist/tex/latex/kvsetkeys/kvsetkeys.sty
Package: kvsetkeys 2022-10-05 v1.19 Key value parser (HO)
)
(c:/texlive/2026/texmf-dist/tex/generic/kvdefinekeys/kvdefinekeys.sty
Package: kvdefinekeys 2019-12-19 v1.6 Define keys (HO)
)
(c:/texlive/2026/texmf-dist/tex/generic/pdfescape/pdfescape.sty
Package: pdfescape 2019/12/09 v1.15 Implements pdfTeX's escape features (HO)

(c:/texlive/2026/texmf-dist/tex/generic/ltxcmds/ltxcmds.sty
Package: ltxcmds 2023-12-04 v1.26 LaTeX kernel commands for general use (HO)
)
(c:/texlive/2026/texmf-dist/tex/generic/pdftexcmds/pdftexcmds.sty
Package: pdftexcmds 2026-10-28 v0.34 Utility functions of pdfTeX for LuaTeX (HO
)

(c:/texlive/2026/texmf-dist/tex/generic/infwarerr/infwarerr.sty
Package: infwarerr 2019/12/03 v1.5 Providing info/warning/error messages (HO)
)
Package pdftexcmds Info: \pdf@primitive is available.
Package pdftexcmds Info: \pdf@ifprimitive is available.
Package pdftexcmds Info: \pdfdraftmode not found.
))
(c:/texlive/2026/texmf-dist/tex/latex/hycolor/hycolor.sty
Package: hycolor 2020-01-27 v1.10 Color options for hyperref/bookmark (HO)
)
(c:/texlive/2026/texmf-dist/tex/latex/nameref/nameref.sty
Package: nameref 2026-11-03 v2.60 Cross-referencing by name of section

(c:/texlive/2026/texmf-dist/tex/latex/refcount/refcount.sty
Package: refcount 2019/12/15 v3.6 Data extraction from label references (HO)
)
(c:/texlive/2026/texmf-dist/tex/generic/gettitlestring/gettitlestring.sty
Package: gettitlestring 2026/10/27 v1.6a Cleanup title references (HO)

(c:/texlive/2026/texmf-dist/tex/latex/kvoptions/kvoptions.sty
Package: kvoptions 2026-10-27 v3.17 Key value format for package options (HO)
))
\c@section@level=\count391
)
(c:/texlive/2026/texmf-dist/tex/generic/stringenc/stringenc.sty
Package: stringenc 2019/11/29 v1.12 Convert strings between diff. encodings (HO
)
)
\@linkdim=\dimen356
\Hy@linkcounter=\count392
\Hy@pagecounter=\count393

(c:/texlive/2026/texmf-dist/tex/latex/hyperref/pd1enc.def
File: pd1enc.def 2026-11-03 v7.01t Hyperref: PDFDocEncoding definition (HO)
)
(c:/texlive/2026/texmf-dist/tex/generic/intcalc/intcalc.sty
Package: intcalc 2019/12/15 v1.3 Expandable calculations with integers (HO)
)
\Hy@SavedSpaceFactor=\count394

(c:/texlive/2026/texmf-dist/tex/latex/hyperref/puenc.def
File: puenc.def 2026-11-03 v7.01t Hyperref: PDF Unicode definition (HO)
)
Package hyperref Info: Option `colorlinks' set `true' on input line 4070.
Package hyperref Info: Option `bookmarksnumbered' set `true' on input line 4070
.
Package hyperref Info: Option `unicode' set `true' on input line 4070.
Package hyperref Info: Hyper figures OFF on input line 4199.
Package hyperref Info: Link nesting OFF on input line 4204.
Package hyperref Info: Hyper index ON on input line 4207.
Package hyperref Info: Plain pages OFF on input line 4214.
Package hyperref Info: Backreferencing OFF on input line 4219.
Package hyperref Info: Implicit mode ON; LaTeX internals redefined.
Package hyperref Info: Bookmarks ON on input line 4466.
\c@Hy@tempcnt=\count395
LaTeX Info: Redefining \url on input line 4805.
\XeTeXLinkMargin=\dimen357

(c:/texlive/2026/texmf-dist/tex/generic/bitset/bitset.sty
Package: bitset 2019/12/09 v1.3 Handle bit-vector datatype (HO)

(c:/texlive/2026/texmf-dist/tex/generic/bigintcalc/bigintcalc.sty
Package: bigintcalc 2019/12/15 v1.5 Expandable calculations on big integers (HO
)
))
\Fld@menulength=\count396
\Field@Width=\dimen358
\Fld@charsize=\dimen359
Package hyperref Info: Hyper figures OFF on input line 6091.
Package hyperref Info: Link nesting OFF on input line 6096.
Package hyperref Info: Hyper index ON on input line 6099.
Package hyperref Info: backreferencing OFF on input line 6106.
Package hyperref Info: Link coloring ON on input line 6109.
Package hyperref Info: Link coloring with OCG OFF on input line 6116.
Package hyperref Info: PDF/A mode OFF on input line 6121.
\Hy@abspage=\count397
\c@Item=\count398
\c@Hfootnote=\count399
)
Package hyperref Info: Driver (autodetected): hxetex.

(c:/texlive/2026/texmf-dist/tex/latex/hyperref/hxetex.def
File: hxetex.def 2026-11-03 v7.01t Hyperref driver for XeTeX
\pdfm@box=\box96
\c@Hy@AnnotLevel=\count400
\HyField@AnnotCount=\count401
\Fld@listcount=\count402
\c@bookmark@seq@number=\count403

(c:/texlive/2026/texmf-dist/tex/latex/rerunfilecheck/rerunfilecheck.sty
Package: rerunfilecheck 2025-06-21 v1.11 Rerun checks for auxiliary files (HO)

(c:/texlive/2026/texmf-dist/tex/generic/uniquecounter/uniquecounter.sty
Package: uniquecounter 2019/12/15 v1.4 Provide unlimited unique counter (HO)
)
Package uniquecounter Info: New unique counter `rerunfilecheck' on input line 2
84.
)
\Hy@SectionHShift=\skip98
)
(c:/texlive/2026/texmf-dist/tex/latex/bookmark/bookmark.sty
Package: bookmark 2026-10-17 v1.33 PDF bookmarks (HO)

(c:/texlive/2026/texmf-dist/tex/latex/bookmark/bkm-xetex.def
File: bkm-xetex.def 2026-10-17 v1.33 bookmark driver for xetex (HO)
\BKM@id=\count404
))
(c:/texlive/2026/texmf-dist/tex/latex/psnfss/pifont.sty
Package: pifont 2020/03/25 PSNFSS-v9.3 Pi font support (SPQR) 
LaTeX Font Info:    Trying to load font information for U+pzd on input line 63.


(c:/texlive/2026/texmf-dist/tex/latex/psnfss/upzd.fd
File: upzd.fd 2001/06/04 font definitions for U/pzd.
)
LaTeX Font Info:    Trying to load font information for U+psy on input line 64.


(c:/texlive/2026/texmf-dist/tex/latex/psnfss/upsy.fd
File: upsy.fd 2001/06/04 font definitions for U/psy.
))
\ghichubox=\box97
) (./main.aux)
\openout1 = `main.aux'.

LaTeX Font Info:    Checking defaults for OML/cmm/m/it on input line 24.
LaTeX Font Info:    ... okay on input line 24.
LaTeX Font Info:    Checking defaults for OMS/cmsy/m/n on input line 24.
LaTeX Font Info:    ... okay on input line 24.
LaTeX Font Info:    Checking defaults for OT1/cmr/m/n on input line 24.
LaTeX Font Info:    ... okay on input line 24.
LaTeX Font Info:    Checking defaults for T1/cmr/m/n on input line 24.
LaTeX Font Info:    ... okay on input line 24.
LaTeX Font Info:    Checking defaults for TS1/cmr/m/n on input line 24.
LaTeX Font Info:    ... okay on input line 24.
LaTeX Font Info:    Checking defaults for TU/lmr/m/n on input line 24.
LaTeX Font Info:    ... okay on input line 24.
LaTeX Font Info:    Checking defaults for OMX/cmex/m/n on input line 24.
LaTeX Font Info:    ... okay on input line 24.
LaTeX Font Info:    Checking defaults for U/cmr/m/n on input line 24.
LaTeX Font Info:    ... okay on input line 24.
LaTeX Font Info:    Checking defaults for PD1/pdf/m/n on input line 24.
LaTeX Font Info:    ... okay on input line 24.
LaTeX Font Info:    Checking defaults for PU/pdf/m/n on input line 24.
LaTeX Font Info:    ... okay on input line 24.

*geometry* driver: auto-detecting
*geometry* detected driver: xetex
*geometry* verbose mode - [ preamble ] result:
* driver: xetex
* paper: a4paper
* layout: <same size as paper>
* layoutoffset:(h,v)=(0.0pt,0.0pt)
* modes: 
* h-part:(L,W,R)=(85.35826pt, 455.24411pt, 56.9055pt)
* v-part:(T,H,B)=(71.13188pt, 702.78308pt, 71.13188pt)
* \paperwidth=597.50787pt
* \paperheight=845.04684pt
* \textwidth=455.24411pt
* \textheight=702.78308pt
* \oddsidemargin=13.08827pt
* \evensidemargin=13.08827pt
* \topmargin=-38.90039pt
* \headheight=15.0pt
* \headsep=22.76228pt
* \topskip=12.0pt
* \footskip=34.14322pt
* \marginparwidth=35.0pt
* \marginparsep=10.0pt
* \columnsep=10.0pt
* \skip\footins=11.69997pt plus 5.19942pt minus 2.60054pt
* \hoffset=0.0pt
* \voffset=0.0pt
* \mag=1000
* \@twocolumnfalse
* \@twosidefalse
* \@mparswitchfalse
* \@reversemarginfalse
* (1in=72.27pt=25.4mm, 1cm=28.453pt)


Package unicode-math Warning: Using \overbracket and \underbracket from
(unicode-math)                `mathtools' package.
(unicode-math)                 
(unicode-math)                 Use \Uoverbracket and \Uunderbracket for
(unicode-math)                original `unicode-math' definition.


Package unicode-math Warning: I'm going to overwrite the following commands
(unicode-math)                from the `mathtools' package: 
(unicode-math)                 
(unicode-math)                     \dblcolon, \coloneqq, \Coloneqq, \eqqcolon.
(unicode-math)                
(unicode-math)                 
(unicode-math)                 Note that since I won't overwrite the other
(unicode-math)                colon-like commands, using them will lead to
(unicode-math)                inconsistencies.

Package microtype Info: Patching varwidth to enable character protrusion.
\MT@vwid@leftmargin=\dimen360
\MT@vwid@rightmargin=\dimen361
LaTeX Info: Redefining \microtypecontext on input line 24.
Package microtype Info: Applying patch `item' on input line 24.
Package microtype Info: Applying patch `toc' on input line 24.
Package microtype Info: Applying patch `eqnum' on input line 24.
Package microtype Info: Applying patch `footnote' on input line 24.
Package microtype Info: Applying patch `verbatim' on input line 24.
LaTeX Info: Redefining \microtypesetup on input line 24.
Package microtype Info: Character protrusion enabled (level 2).
Package microtype Info: Using default protrusion set `alltext'.
Package microtype Info: No adjustment of tracking.
Package microtype Info: No adjustment of spacing.
Package microtype Info: No adjustment of kerning.
Package microtype Info: Loading generic protrusion settings for font family
(microtype)             `TimesNewRoman' (encoding: TU).
(microtype)             For optimal results, create family-specific settings.
(microtype)             See the microtype manual for details.
Package caption Info: Begin \AtBeginDocument code.
Package caption Info: hyperref package is loaded.
Package caption Info: listings package is loaded.
Package caption Info: longtable package is loaded.
(c:/texlive/2026/texmf-dist/tex/latex/caption/ltcaption.sty
Package: ltcaption 2021/01/08 v1.4c longtable captions (AR)
)
Package caption Info: End \AtBeginDocument code.
\c@lstlisting=\count405
Package hyperref Info: Link coloring ON on input line 24.

(./frontmatter/biachinh.tex
File: figures/common/ornament.png Graphic file (type bmp)
<figures/common/ornament.png>
File: figures/common/logo_ctu.png Graphic file (type bmp)
<figures/common/logo_ctu.png>
Package microtype Info: Loading generic protrusion settings for font family
(microtype)             `TeXGyreTermesMath' (encoding: TU).
(microtype)             For optimal results, create family-specific settings.
(microtype)             See the microtype manual for details.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 13.00139pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 9.62102pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 7.15076pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 12.99861pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 9.61896pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 7.14922pt on input line 39.
LaTeX Font Info:    Trying to load font information for U+msa on input line 39.


(c:/texlive/2026/texmf-dist/tex/latex/amsfonts/umsa.fd
File: umsa.fd 2013/01/14 v3.01 AMS symbols A
)
(c:/texlive/2026/texmf-dist/tex/latex/microtype/mt-msa.cfg
File: mt-msa.cfg 2006/02/04 v1.1 microtype config. file: AMS symbols (a) (RS)
)
LaTeX Font Info:    Trying to load font information for U+msb on input line 39.


(c:/texlive/2026/texmf-dist/tex/latex/amsfonts/umsb.fd
File: umsb.fd 2013/01/14 v3.01 AMS symbols B
)
(c:/texlive/2026/texmf-dist/tex/latex/microtype/mt-msb.cfg
File: mt-msb.cfg 2005/06/01 v1.0 microtype config. file: AMS symbols (b) (RS)
) [1

])
(./frontmatter/biachinh.tex
File: figures/common/ornament.png Graphic file (type bmp)
<figures/common/ornament.png>
File: figures/common/logo_ctu.png Graphic file (type bmp)
<figures/common/logo_ctu.png>
 [1]) (./frontmatter/nhanxet.tex)
(./frontmatter/loicamon.tex [1

]) [2

] (./main.toc [1



] [2])
\tf@toc=\write4
\openout4 = `main.toc'.

 [3] (./main.lof
[4



]
LaTeX Font Info:    Font shape `TU/Consolas(0)/m/n' will be
(Font)              scaled to size 11.44006pt on input line 24.
Package microtype Info: Loading generic protrusion settings for font family
(microtype)             `Consolas' (encoding: TU).
(microtype)             For optimal results, create family-specific settings.
(microtype)             See the microtype manual for details.
LaTeX Font Info:    Font shape `TU/Consolas(0)/m/n' will be
(Font)              scaled to size 10.43912pt on input line 24.
)
\tf@lof=\write5
\openout5 = `main.lof'.

 [5] (./main.lot)
\tf@lot=\write6
\openout6 = `main.lot'.

 (./frontmatter/viettat.tex [6



]
LaTeX Font Info:    Calculating math sizes for size <11.86258> on input line 39
.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 11.86385pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 8.30464pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 5.93192pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 11.8613pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 8.30286pt on input line 39.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 5.93065pt on input line 39.
) [7

]
(./chapters/chuong1.tex
Chương 1.
[1



] [2] [3] [4]) (./chapters/chuong2.tex [5]
Chương 2.
[6

]
LaTeX Font Info:    Calculating math sizes for size <10.83347> on input line 83
.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 10.83461pt on input line 83.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 7.5842pt on input line 83.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 5.4173pt on input line 83.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 10.8323pt on input line 83.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 7.58257pt on input line 83.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 5.41615pt on input line 83.
 [7] [8]
File: figures/generated/logistic_map.png Graphic file (type bmp)
<figures/generated/logistic_map.png>
 [9] [10] [11] [12] [13] [14] [15]) (./chapters/chuong3.tex [16]
Chương 3.
[17

]
LaTeX Font Info:    Font shape `TU/Consolas(0)/m/n' will be
(Font)              scaled to size 9.5335pt on input line 79.
 [18]
Package hyperref Info: bookmark level for unknown lstlisting defaults to 0 on i
nput line 139.
LaTeX Font Info:    Font shape `TU/Consolas(0)/m/it' will be
(Font)              scaled to size 9.5335pt on input line 141.
 [19] [20] [21]
LaTeX Font Info:    Font shape `TU/Consolas(0)/b/n' will be
(Font)              scaled to size 9.5335pt on input line 240.
 [22] [23]
\width=\dimen362 (locally)
\height=\dimen363 (locally)
\depth=\dimen364 (locally)
\totalheight=\dimen365 (locally)
\width=\dimen362 (locally)
\height=\dimen363 (locally)
\depth=\dimen364 (locally)
\totalheight=\dimen365 (locally)
\width=\dimen362 (locally)
\height=\dimen363 (locally)
\depth=\dimen364 (locally)
\totalheight=\dimen365 (locally)
\width=\dimen362 (locally)
\height=\dimen363 (locally)
\depth=\dimen364 (locally)
\totalheight=\dimen365 (locally)
\width=\dimen362 (locally)
\height=\dimen363 (locally)
\depth=\dimen364 (locally)
\totalheight=\dimen365 (locally)
\width=\dimen362 (locally)
\height=\dimen363 (locally)
\depth=\dimen364 (locally)
\totalheight=\dimen365 (locally)
\width=\dimen362 (locally)
\height=\dimen363 (locally)
\depth=\dimen364 (locally)
\totalheight=\dimen365 (locally)
LaTeX Font Info:    Calculating math sizes for size <8.66673> on input line 335
.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 8.66765pt on input line 335.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 6.06732pt on input line 335.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(2)/m/n' will be
(Font)              scaled to size 4.33382pt on input line 335.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 8.6658pt on input line 335.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 6.06602pt on input line 335.
LaTeX Font Info:    Font shape `TU/TeXGyreTermesMath(3)/m/n' will be
(Font)              scaled to size 4.33289pt on input line 335.
LaTeX Font Info:    Font shape `TU/Consolas(0)/m/n' will be
(Font)              scaled to size 7.62675pt on input line 341.
 [24]
File: figures/ui/tab1_encrypt.png Graphic file (type bmp)
<figures/ui/tab1_encrypt.png>
 [25]
File: figures/ui/tab2_tamper.png Graphic file (type bmp)
<figures/ui/tab2_tamper.png>
File: figures/ui/tab2_wrongkey.png Graphic file (type bmp)
<figures/ui/tab2_wrongkey.png>
 [26]
File: figures/ui/tab3_compare.png Graphic file (type bmp)
<figures/ui/tab3_compare.png>
 [27]
File: figures/ui/tab4_benchmark.png Graphic file (type bmp)
<figures/ui/tab4_benchmark.png>
 [28]
(./chapters/chuong3_ketqua.tex [29]
File: figures/generated/linnaeus5_samples.png Graphic file (type bmp)
<figures/generated/linnaeus5_samples.png>
 [30]
File: figures/results/fig4_cover_secret_histograms.png Graphic file (type bmp)
<figures/results/fig4_cover_secret_histograms.png>
 [31]
File: figures/results/fig5_comparison_grid.png Graphic file (type bmp)
<figures/results/fig5_comparison_grid.png>
 [32] [33]
File: figures/generated/embedding_distortion.png Graphic file (type bmp)
<figures/generated/embedding_distortion.png>
 [34]
File: figures/generated/visual_paper_vs_ours.png Graphic file (type bmp)
<figures/generated/visual_paper_vs_ours.png>
File: figures/generated/psnr_ssim_distribution.png Graphic file (type bmp)
<figures/generated/psnr_ssim_distribution.png>
 [35]
File: figures/generated/dual_metrics.png Graphic file (type bmp)
<figures/generated/dual_metrics.png>
 [36] [37]
File: figures/generated/adjacent_scatter.png Graphic file (type bmp)
<figures/generated/adjacent_scatter.png>
File: figures/generated/enctime_compare.png Graphic file (type bmp)
<figures/generated/enctime_compare.png>

[38]
File: figures/generated/enctime_distribution.png Graphic file (type bmp)
<figures/generated/enctime_distribution.png>
 [39]
File: figures/generated/class_analysis.png Graphic file (type bmp)
<figures/generated/class_analysis.png>
 [40] [41] [42]
File: figures/generated/kpa_attack.png Graphic file (type bmp)
<figures/generated/kpa_attack.png>
 [43]
File: figures/generated/tamper_grid.png Graphic file (type bmp)
<figures/generated/tamper_grid.png>
 [44] [45]
File: figures/generated/lsb_plane.png Graphic file (type bmp)
<figures/generated/lsb_plane.png>
File: figures/generated/chi2_steganalysis.png Graphic file (type bmp)
<figures/generated/chi2_steganalysis.png>
 [46])) (./chapters/chuong4.tex [47]
[48]
Chương 4.
[49

]) (./main.bbl [50]
Underfull \hbox (badness 1609) in paragraph at lines 61--66
\TU/TimesNewRoman(0)/m/n/13 function for steganography in an arbitrary domain. 
 \TU/TimesNewRoman(0)/m/it/13 EURASIP Journal on
 []

[51

]
Underfull \hbox (badness 1142) in paragraph at lines 99--102
[]\TU/TimesNewRoman(0)/m/n/13 Elaine Barker and Allen Roginsky.  Transitioning 
the use of cryptographic
 []

[52]
Underfull \hbox (badness 2626) in paragraph at lines 193--197
[]\TU/TimesNewRoman(0)/m/n/13 Morris Dworkin.  Recommendation for block cipher 
modes of operation:
 []

) (./chapters/phuluc.tex [53]
Phụ lục A.

Underfull \hbox (badness 1168) in paragraph at lines 53--56
[]\TU/TimesNewRoman(0)/m/n/13 Bản đóng gói chỉ cần giải nén thư mục \TU/Consola
s(0)/m/n/11.86258 CT204_CryptoStego \TU/TimesNewRoman(0)/m/n/13 và chạy \TU/Con
solas(0)/m/n/11.86258 CT204_
 []

[54

]) [55] (./main.aux)
 ***********
LaTeX2e <2026-11-01>
L3 programming layer <2026-11-16>
 ***********
 ) 
Here is how much of TeX's memory you used:
 43369 strings out of 468782
 901958 string characters out of 5441038
 1829897 words of memory out of 5000000
 71882 multiletter control sequences out of 15000+600000
 642461 words of font info for 210 fonts, out of 8000000 for 9000
 430 hyphenation exceptions out of 8191
 113i,16n,120p,1001b,2638s stack positions out of 10000i,1000n,20000p,200000b,200000s

Output written on main.pdf (66 pages).
```

### Reports/My_reports/Latex/main.lot

- **Vị trí:** `Reports/My_reports/Latex/main.lot`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 24  |  **File 28/88**

```
\addvspace {10\p@ }
\contentsline {table}{\numberline {Bảng~1.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces So sánh mật mã học và giấu tin}}{5}{table.caption.10}%
\addvspace {10\p@ }
\contentsline {table}{\numberline {Bảng~2.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Thông tin bài báo được tái hiện}}{6}{table.caption.11}%
\contentsline {table}{\numberline {Bảng~2.2:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces So sánh ba phương pháp trong bài báo (theo Bảng~1 của \cite {raut2026hybrid})}}{14}{table.caption.18}%
\contentsline {table}{\numberline {Bảng~2.3:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Kết quả công bố trong Bảng~2 của bài báo (trung bình trên 8000 ảnh)}}{15}{table.caption.19}%
\addvspace {10\p@ }
\contentsline {table}{\numberline {Bảng~3.1:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Công nghệ và thư viện sử dụng}}{18}{table.caption.20}%
\contentsline {table}{\numberline {Bảng~3.2:}{\ignorespaces Mười điểm mù kỹ thuật và quyết định thiết kế đã chọn}}{20}{table.3.2}%
\contentsline {table}{\numberline {Bảng~3.3:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Thống kê các ca kiểm thử tự động}}{29}{table.caption.31}%
\contentsline {table}{\numberline {Bảng~3.4:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Môi trường thực nghiệm}}{30}{table.caption.33}%
\contentsline {table}{\numberline {Bảng~3.5:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Hai kịch bản thực nghiệm}}{31}{table.caption.34}%
\contentsline {table}{\numberline {Bảng~3.6:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Kết quả kịch bản A -- ảnh bí mật $246\times 300$, 3-LSB, ảnh phủ $257\times 257$}}{33}{table.caption.37}%
\contentsline {table}{\numberline {Bảng~3.7:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Chất lượng thị giác trung bình trên 8000 ảnh (độ lệch chuẩn trong ngoặc)}}{35}{table.caption.39}%
\contentsline {table}{\numberline {Bảng~3.8:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Hai nhóm độ đo an toàn trung bình trên 8000 ảnh (ảnh bí mật $156\times 156$)}}{36}{table.caption.42}%
\contentsline {table}{\numberline {Bảng~3.9:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Tương quan điểm ảnh kề, entropy và kiểm định $\mitchi ^2$ tính đều ($156\times 156$)}}{38}{table.caption.44}%
\contentsline {table}{\numberline {Bảng~3.10:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Thời gian mã hóa ($\mitmu $s) -- kịch bản B: 8000 lượt mỗi thuật toán}}{38}{table.caption.46}%
\contentsline {table}{\numberline {Bảng~3.11:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Đối chiếu Bảng~2 của bài báo (BB) với kết quả tái hiện (TH) trên 8000 ảnh}}{41}{table.caption.50}%
\contentsline {table}{\numberline {Bảng~3.12:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Độ nhạy khóa: so sánh bản mã của khóa đúng và khóa bị thay đổi rất nhỏ}}{42}{table.caption.51}%
\contentsline {table}{\numberline {Bảng~3.13:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Độ nhạy bản rõ: NPCR/UACI (\%) giữa hai bản mã khi ảnh bí mật đổi đúng một điểm ảnh}}{42}{table.caption.52}%
\contentsline {table}{\numberline {Bảng~3.14:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Phản ứng của hệ thống trước các kịch bản tấn công/chỉnh sửa ảnh stego}}{44}{table.caption.54}%
\contentsline {table}{\numberline {Bảng~3.15:}{\ignorespaces \xpg@aux {}{vietnamese}\ignorespaces Các hạn chế đã kiểm chứng và đề xuất cải tiến}}{48}{table.caption.58}%
\addvspace {10\p@ }
\addvspace {10\p@ }
```

### Reports/My_reports/Latex/main.tex

- **Vị trí:** `Reports/My_reports/Latex/main.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 64  |  **File 29/88**

```
% !TeX program = xelatex
% !TeX TS-program = xelatex
% !BIB program = bibtex
% !BIB TS-program = bibtex
% !TeX encoding = UTF-8
% !TeX spellcheck = vi_VN
% =====================================================================
%  BÁO CÁO HỌC PHẦN CT204 — AN TOÀN VÀ BẢO MẬT THÔNG TIN
%  Đề tài: Khung lai mật mã – giấu tin cho truyền ảnh an toàn
%  Biên dịch: XeLaTeX → BibTeX → XeLaTeX → XeLaTeX  (xem README.md)
% =====================================================================
\documentclass[12pt, a4paper, oneside]{report}

\input{thongtin}
\input{preamble}

\hypersetup{
  pdftitle={Báo cáo CT204 - Khung lai mật mã - giấu tin cho truyền ảnh an toàn},
  pdfauthor={\SinhVien\space - \MSSV},
  pdfsubject={An toàn và Bảo mật Thông tin (CT204)},
  pdfkeywords={3DES, AES, Chaotic, LSB, Steganography, Image Security}
}

\begin{document}

% ------------------------------------------------------------ phần mở đầu
\pagenumbering{roman}
\input{frontmatter/biachinh}   % bìa chính
\input{frontmatter/biachinh}   % bìa phụ (giống bìa chính)
\pagestyle{dau}
\input{frontmatter/nhanxet}
\input{frontmatter/loicamon}

\cleardoublepage
\setcounter{page}{1}
\tableofcontents
\cleardoublepage
\phantomsection\addcontentsline{toc}{chapter}{DANH MỤC HÌNH}
\listoffigures
\cleardoublepage
\phantomsection\addcontentsline{toc}{chapter}{DANH MỤC BẢNG}
\listoftables
\input{frontmatter/viettat}

% ------------------------------------------------------------ nội dung chính
\cleardoublepage
\pagenumbering{arabic}
\pagestyle{noidung}
\makeatletter\let\ps@plain\ps@noidung\makeatother  % trang đầu chương cũng có tiêu đề

\input{chapters/chuong1}
\input{chapters/chuong2}
\input{chapters/chuong3}
\input{chapters/chuong4}

% ------------------------------------------------------------ tài liệu tham khảo
\bibliographystyle{unsrtnat}
\bibliography{references}

% ------------------------------------------------------------ phụ lục
\appendix
\input{chapters/phuluc}

\end{document}
```

### Reports/My_reports/Latex/main.toc

- **Vị trí:** `Reports/My_reports/Latex/main.toc`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 98  |  **File 30/88**

```
\xpg@aux {}{vietnamese}
\contentsline {chapter}{DANH MỤC HÌNH}{iv}{section*.4}%
\contentsline {chapter}{DANH MỤC BẢNG}{vi}{section*.6}%
\contentsline {chapter}{DANH MỤC TỪ VIẾT TẮT}{vii}{chapter*.8}%
\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Chương\ 1:\ Tổng quan về an toàn và bảo mật thông tin}}{Chương\ 1: Tổng quan về an toàn và bảo mật thông tin}}{1}{chapter.1}%
\contentsline {section}{\numberline {1.1}Các khái niệm cơ bản}{1}{section.1.1}%
\contentsline {subsection}{\numberline {1.1.1}Mã hóa và giải mã}{1}{subsection.1.1.1}%
\contentsline {subsection}{\numberline {1.1.2}Khóa mã hóa và nguyên lý Kerckhoffs}{1}{subsection.1.1.2}%
\contentsline {section}{\numberline {1.2}Các mục tiêu của an toàn thông tin}{1}{section.1.2}%
\contentsline {section}{\numberline {1.3}Các loại thuật toán mật mã}{2}{section.1.3}%
\contentsline {subsection}{\numberline {1.3.1}Mã hóa đối xứng}{2}{subsection.1.3.1}%
\contentsline {subsection}{\numberline {1.3.2}Mã hóa bất đối xứng}{3}{subsection.1.3.2}%
\contentsline {subsection}{\numberline {1.3.3}Hàm băm mật mã}{3}{subsection.1.3.3}%
\contentsline {section}{\numberline {1.4}Giấu tin trong ảnh số}{3}{section.1.4}%
\contentsline {subsection}{\numberline {1.4.1}Khái niệm và mô hình}{3}{subsection.1.4.1}%
\contentsline {subsection}{\numberline {1.4.2}Các yêu cầu đối với một hệ giấu tin}{4}{subsection.1.4.2}%
\contentsline {subsection}{\numberline {1.4.3}Phân loại kỹ thuật giấu tin trong ảnh}{4}{subsection.1.4.3}%
\contentsline {subsection}{\numberline {1.4.4}Phân tích giấu tin}{4}{subsection.1.4.4}%
\contentsline {section}{\numberline {1.5}Mật mã học và giấu tin: hai lớp bảo vệ bổ sung cho nhau}{5}{section.1.5}%
\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Chương\ 2:\ Tổng quan về bài báo}}{Chương\ 2: Tổng quan về bài báo}}{6}{chapter.2}%
\contentsline {section}{\numberline {2.1}Mô tả bài báo}{6}{section.2.1}%
\contentsline {section}{\numberline {2.2}Vấn đề và giải pháp liên quan đến bài toán}{7}{section.2.2}%
\contentsline {subsection}{\numberline {2.2.1}Kiến thức cơ sở}{7}{subsection.2.2.1}%
\contentsline {subsubsection}{\numberline {a.}DES và Triple DES (3DES)}{7}{subsubsection.2.2.1.1}%
\contentsline {subsubsection}{\numberline {b.}Chuẩn mã hóa nâng cao AES}{7}{subsubsection.2.2.1.2}%
\contentsline {subsubsection}{\numberline {c.}Chế độ CBC và đệm PKCS\#7}{8}{subsubsection.2.2.1.3}%
\contentsline {subsubsection}{\numberline {d.}Hệ hỗn loạn và ánh xạ Logistic}{9}{subsubsection.2.2.1.4}%
\contentsline {subsubsection}{\numberline {e.}Toán tử XOR và mã dòng}{9}{subsubsection.2.2.1.5}%
\contentsline {subsubsection}{\numberline {f.}Giấu tin LSB đa bit}{10}{subsubsection.2.2.1.6}%
\contentsline {subsection}{\numberline {2.2.2}Tiêu chí đánh giá}{10}{subsection.2.2.2}%
\contentsline {subsubsection}{\numberline {a.}Sai số bình phương trung bình và PSNR}{11}{subsubsection.2.2.2.1}%
\contentsline {subsubsection}{\numberline {b.}Chỉ số tương đồng cấu trúc SSIM}{11}{subsubsection.2.2.2.2}%
\contentsline {subsubsection}{\numberline {c.}Phân tích histogram}{11}{subsubsection.2.2.2.3}%
\contentsline {subsubsection}{\numberline {d.}Phân tích vi sai: NPCR và UACI}{11}{subsubsection.2.2.2.4}%
\contentsline {subsubsection}{\numberline {e.}Entropy thông tin}{12}{subsubsection.2.2.2.5}%
\contentsline {subsubsection}{\numberline {f.}Hệ số tương quan}{12}{subsubsection.2.2.2.6}%
\contentsline {subsubsection}{\numberline {g.}Thời gian mã hóa}{12}{subsubsection.2.2.2.7}%
\contentsline {subsection}{\numberline {2.2.3}Kỹ thuật áp dụng trong bài báo}{12}{subsection.2.2.3}%
\contentsline {subsubsection}{\numberline {a.}Kiến trúc tổng thể}{12}{subsubsection.2.2.3.1}%
\contentsline {subsubsection}{\numberline {b.}Phương pháp 3DES-LSB}{13}{subsubsection.2.2.3.2}%
\contentsline {subsubsection}{\numberline {c.}Phương pháp AES-LSB}{13}{subsubsection.2.2.3.3}%
\contentsline {subsubsection}{\numberline {d.}Phương pháp Chaotic + PRNG Masking}{13}{subsubsection.2.2.3.4}%
\contentsline {subsubsection}{\numberline {e.}So sánh ba phương pháp}{14}{subsubsection.2.2.3.5}%
\contentsline {subsubsection}{\numberline {f.}Thực nghiệm và kết quả công bố}{14}{subsubsection.2.2.3.6}%
\contentsline {subsection}{\numberline {2.2.4}Ưu nhược điểm của giải pháp đề xuất}{15}{subsection.2.2.4}%
\contentsline {subsubsection}{\numberline {a.}Ưu điểm}{15}{subsubsection.2.2.4.1}%
\contentsline {subsubsection}{\numberline {b.}Nhược điểm và các điểm chưa rõ}{15}{subsubsection.2.2.4.2}%
\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Chương\ 3:\ Vận dụng kỹ thuật trong báo cáo môn học}}{Chương\ 3: Vận dụng kỹ thuật trong báo cáo môn học}}{17}{chapter.3}%
\contentsline {section}{\numberline {3.1}Mục tiêu và phạm vi tái hiện}{17}{section.3.1}%
\contentsline {section}{\numberline {3.2}Kiến trúc và luồng xử lý hệ thống}{17}{section.3.2}%
\contentsline {subsection}{\numberline {3.2.1}Công nghệ sử dụng}{17}{subsection.3.2.1}%
\contentsline {subsection}{\numberline {3.2.2}Kiến trúc phân lớp}{18}{subsection.3.2.2}%
\contentsline {subsection}{\numberline {3.2.3}Luồng xử lý phía gửi và phía nhận}{19}{subsection.3.2.3}%
\contentsline {subsection}{\numberline {3.2.4}Cấu trúc mã nguồn}{19}{subsection.3.2.4}%
\contentsline {section}{\numberline {3.3}Giải quyết các điểm mù kỹ thuật của bài báo}{20}{section.3.3}%
\contentsline {paragraph}{BM-01 -- Nghịch lý dung lượng 1-LSB và 3-LSB.}{21}{section*.23}%
\contentsline {paragraph}{BM-06 -- Header tự mô tả cho phép trích xuất ``mù''.}{21}{section*.24}%
\contentsline {paragraph}{BM-08 -- Hai nhóm độ đo an toàn.}{21}{section*.25}%
\contentsline {section}{\numberline {3.4}Cài đặt các thành phần chính}{22}{section.3.4}%
\contentsline {subsection}{\numberline {3.4.1}Sinh khóa tất định có phân tách miền}{22}{subsection.3.4.1}%
\contentsline {subsection}{\numberline {3.4.2}Mã hóa 3DES và AES ở chế độ CBC}{22}{subsection.3.4.2}%
\contentsline {subsection}{\numberline {3.4.3}Mã hóa hỗn loạn Chaotic + PRNG}{23}{subsection.3.4.3}%
\contentsline {subsection}{\numberline {3.4.4}Giao thức header 16 byte}{23}{subsection.3.4.4}%
\contentsline {subsection}{\numberline {3.4.5}Nhúng và trích xuất LSB vectơ hóa}{24}{subsection.3.4.5}%
\contentsline {subsection}{\numberline {3.4.6}Đo lường và đánh giá}{25}{subsection.3.4.6}%
\contentsline {section}{\numberline {3.5}Giao diện ứng dụng desktop}{25}{section.3.5}%
\contentsline {subsection}{\numberline {3.5.1}Tổng quan}{25}{subsection.3.5.1}%
\contentsline {subsection}{\numberline {3.5.2}Tab 1 -- Mã hóa và giấu tin}{25}{subsection.3.5.2}%
\contentsline {subsection}{\numberline {3.5.3}Tab 2 -- Giải mã và phòng thí nghiệm tấn công}{26}{subsection.3.5.3}%
\contentsline {subsection}{\numberline {3.5.4}Tab 3 -- So sánh ba thuật toán}{27}{subsection.3.5.4}%
\contentsline {subsection}{\numberline {3.5.5}Tab 4 -- Bảng điều khiển kết quả 8000 ảnh}{28}{subsection.3.5.5}%
\contentsline {subsection}{\numberline {3.5.6}Đóng gói thành tệp thực thi}{29}{subsection.3.5.6}%
\contentsline {section}{\numberline {3.6}Kiểm thử phần mềm}{29}{section.3.6}%
\contentsline {section}{\numberline {3.7}Kết quả thực nghiệm}{30}{section.3.7}%
\contentsline {subsection}{\numberline {3.7.1}Dữ liệu, môi trường và kịch bản thực nghiệm}{30}{subsection.3.7.1}%
\contentsline {subsection}{\numberline {3.7.2}Kết quả trên một cặp ảnh mẫu}{31}{subsection.3.7.2}%
\contentsline {subsection}{\numberline {3.7.3}Chất lượng thị giác trên 8000 ảnh}{34}{subsection.3.7.3}%
\contentsline {subsection}{\numberline {3.7.4}Độ an toàn thống kê của bản mã}{36}{subsection.3.7.4}%
\contentsline {subsection}{\numberline {3.7.5}Hiệu năng tốc độ mã hóa}{38}{subsection.3.7.5}%
\contentsline {subsection}{\numberline {3.7.6}Phân tích theo lớp ảnh phủ}{40}{subsection.3.7.6}%
\contentsline {subsection}{\numberline {3.7.7}Đối chiếu tổng hợp với Bảng 2 của bài báo}{40}{subsection.3.7.7}%
\contentsline {section}{\numberline {3.8}Phân tích an toàn mở rộng}{41}{section.3.8}%
\contentsline {subsection}{\numberline {3.8.1}Độ nhạy khóa}{41}{subsection.3.8.1}%
\contentsline {subsection}{\numberline {3.8.2}Độ nhạy bản rõ -- phân tích vi sai đúng định nghĩa}{42}{subsection.3.8.2}%
\contentsline {subsection}{\numberline {3.8.3}Tấn công biết bản rõ lên lớp Chaotic + PRNG}{43}{subsection.3.8.3}%
\contentsline {subsection}{\numberline {3.8.4}Khả năng chống chỉnh sửa}{44}{subsection.3.8.4}%
\contentsline {subsection}{\numberline {3.8.5}Khả năng bị phát hiện bởi phân tích giấu tin}{46}{subsection.3.8.5}%
\contentsline {subsection}{\numberline {3.8.6}Tổng hợp đánh giá và đề xuất cải tiến}{47}{subsection.3.8.6}%
\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Chương\ 4:\ Kết luận}}{Chương\ 4: Kết luận}}{49}{chapter.4}%
\contentsline {section}{\numberline {4.1}Kết quả đạt được}{49}{section.4.1}%
\contentsline {section}{\numberline {4.2}Hạn chế}{50}{section.4.2}%
\contentsline {section}{\numberline {4.3}Hướng phát triển}{50}{section.4.3}%
\contentsline {chapter}{TÀI LIỆU THAM KHẢO}{51}{chapter*.59}%
\contentsline {chapter}{\texorpdfstring {\MakeUppercase {Phụ lục\ A:\ Hướng dẫn cài đặt và sử dụng chương trình}}{Phụ lục\ A: Hướng dẫn cài đặt và sử dụng chương trình}}{54}{appendix.A}%
\contentsline {section}{\numberline {A.1}Cài đặt môi trường}{54}{appendix.A.1}%
\contentsline {section}{\numberline {A.2}Chạy kiểm thử và các kịch bản thực nghiệm}{54}{appendix.A.2}%
\contentsline {section}{\numberline {A.3}Ứng dụng desktop}{54}{appendix.A.3}%
\contentsline {section}{\numberline {A.4}Tái tạo hình ảnh và số liệu trong báo cáo}{55}{appendix.A.4}%
```

### Reports/My_reports/Latex/preamble.tex

- **Vị trí:** `Reports/My_reports/Latex/preamble.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 229  |  **File 31/88**

```
% =====================================================================
%  PREAMBLE — biên dịch bằng XeLaTeX (font hệ thống Times New Roman)
% =====================================================================

% ---------------------------------------------------------------- cỡ chữ 13pt
% lớp report chỉ có 10/11/12pt; scrextend (KOMA-Script) đặt lại cỡ chữ gốc thành 13pt
\usepackage[fontsize=13pt]{scrextend}

% ---------------------------------------------------------------- trang
\usepackage[a4paper, left=3cm, right=2cm, top=2.5cm, bottom=2.5cm,
            headheight=15pt, headsep=0.8cm, footskip=1.2cm]{geometry}

% ---------------------------------------------------------------- font & ngôn ngữ
\usepackage{amsmath, amssymb, mathtools}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{Times New Roman}
\setsansfont{Arial}
\setmonofont{Consolas}[Scale=0.88]
\setmathfont{TeX Gyre Termes Math}
\usepackage{polyglossia}
\setdefaultlanguage{vietnamese}
\setotherlanguage{english}
\PolyglossiaSetup{vietnamese}{indentfirst=true}  % thụt đầu dòng cả đoạn đầu sau tiêu đề

\usepackage{setspace}
\setstretch{1.2}
\usepackage{indentfirst}
\setlength{\parindent}{1cm}
\setlength{\parskip}{3pt plus 1pt}
\usepackage{microtype}
\setlength{\emergencystretch}{3em}  % tránh tràn lề khi dòng có mã nguồn không ngắt được
\usepackage{adjustbox}

% ---------------------------------------------------------------- màu, hình, bảng
\usepackage[table]{xcolor}
\definecolor{ctublue}{HTML}{1F4E8C}
\definecolor{codebg}{HTML}{F5F7FA}
\definecolor{codeframe}{HTML}{C9D3E0}
\definecolor{codekw}{HTML}{1F4E8C}
\definecolor{codestr}{HTML}{A3361B}
\definecolor{codecom}{HTML}{5B6B7B}
\definecolor{tblhead}{HTML}{DCE6F2}
\definecolor{tblrow}{HTML}{F4F7FB}
\definecolor{okgreen}{HTML}{15803D}
\definecolor{badred}{HTML}{B91C1C}

\usepackage{graphicx}
\graphicspath{{figures/}{figures/common/}{figures/results/}{figures/generated/}{figures/ui/}{figures/paper/}}
\usepackage{float}
\usepackage{caption}
\captionsetup{font=small, labelsep=colon, justification=centering, skip=6pt}
\captionsetup[table]{position=top}
\DeclareCaptionListFormat{hinh}{\figurename~#1#2:}
\DeclareCaptionListFormat{bang}{\tablename~#1#2:}
\captionsetup[figure]{listformat=hinh}
\captionsetup[table]{listformat=bang}
\usepackage{subcaption}
\usepackage{booktabs, array, tabularx, longtable}
\renewcommand{\arraystretch}{1.18}
\newcolumntype{L}{>{\raggedright\arraybackslash}X}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\newcolumntype{R}{>{\raggedleft\arraybackslash}X}
\newcolumntype{P}[1]{>{\raggedright\arraybackslash}p{#1}}
\usepackage{siunitx}
\sisetup{group-separator={\,}, group-minimum-digits=5, output-decimal-marker={.},
         detect-all}
\usepackage{enumitem}
\setlist{itemsep=1pt, topsep=3pt, parsep=1pt}
\setlist[itemize,1]{label=--, leftmargin=1.2cm}
\setlist[itemize,2]{label=+, leftmargin=0.8cm}
\setlist[enumerate,1]{leftmargin=1.2cm}

% ---------------------------------------------------------------- TikZ
\usepackage{tikz}
\usetikzlibrary{arrows.meta, positioning, calc, fit, backgrounds, shapes.geometric,
                shapes.misc, matrix, decorations.pathreplacing}
\tikzset{
  >={Stealth[length=2.2mm]},
  box/.style={draw, rounded corners=2pt, align=center, minimum height=8mm,
              inner sep=4pt, fill=white, font=\small},
  pbox/.style={box, fill=tblhead},
  dbox/.style={box, fill=codebg, dashed},
  xorn/.style={draw, circle, inner sep=0pt, minimum size=6mm, font=\small},
  lbl/.style={font=\footnotesize, align=center},
  arr/.style={->, thick},
}
\usepackage{bytefield}

% ---------------------------------------------------------------- mã nguồn
\usepackage{listings}
\lstdefinestyle{py}{
  language=Python,
  basicstyle=\ttfamily\footnotesize\setstretch{1.0},
  keywordstyle=\color{codekw}\bfseries,
  stringstyle=\color{codestr},
  commentstyle=\color{codecom}\itshape,
  numberstyle=\tiny\color{codecom},
  numbers=left, numbersep=6pt, xleftmargin=1.4em, framexleftmargin=1.2em,
  backgroundcolor=\color{codebg}, frame=single, rulecolor=\color{codeframe},
  breaklines=true, columns=fullflexible, keepspaces=true, showstringspaces=false,
  tabsize=4, aboveskip=6pt, belowskip=4pt, upquote=true,
  morekeywords={self, True, False, None, as, with},
}
\lstdefinestyle{plain}{
  basicstyle=\ttfamily\footnotesize\setstretch{1.0}, numbers=none, xleftmargin=0pt,
  framexleftmargin=0pt, commentstyle=\color{codecom}\itshape, morecomment=[l]{\#},
  backgroundcolor=\color{codebg}, frame=single, rulecolor=\color{codeframe},
  columns=fullflexible, keepspaces=true, breaklines=true, aboveskip=6pt, belowskip=4pt,
}
\lstset{style=py}

% ---------------------------------------------------------------- tiêu đề trang
\usepackage{fancyhdr}
\fancypagestyle{noidung}{%
  \fancyhf{}%
  \fancyhead[L]{\small\itshape \TenNgan}%
  \fancyhead[R]{\small\itshape \MaHocPhan}%
  \fancyfoot[C]{\small\thepage}%
  \renewcommand{\headrulewidth}{0.4pt}%
  \renewcommand{\footrulewidth}{0pt}}
\fancypagestyle{dau}{%
  \fancyhf{}%
  \fancyfoot[C]{\small\thepage}%
  \renewcommand{\headrulewidth}{0pt}}

% ---------------------------------------------------------------- tiêu đề chương / mục
\makeatletter
\renewcommand\@makechapterhead[1]{%
  \vspace*{-6pt}%
  {\centering\normalfont\fontsize{16}{21}\selectfont\bfseries
   \ifnum\c@secnumdepth>\m@ne
     \MakeUppercase{\@chapapp}\ \thechapter:\ %
   \fi
   \MakeUppercase{#1}\par}%
  \vspace{16pt}}
\renewcommand\@makeschapterhead[1]{%
  \vspace*{-6pt}%
  {\centering\normalfont\fontsize{16}{21}\selectfont\bfseries\MakeUppercase{#1}\par}%
  \vspace{16pt}}
\renewcommand\section{\@startsection{section}{1}{\z@}%
  {-2.6ex \@plus -0.8ex \@minus -.2ex}{1.0ex \@plus .2ex}%
  {\normalfont\fontsize{14}{17}\selectfont\bfseries}}
\renewcommand\subsection{\@startsection{subsection}{2}{0.6em}%
  {-2.2ex \@plus -0.6ex \@minus -.2ex}{0.8ex \@plus .2ex}%
  {\normalfont\normalsize\bfseries\itshape}}
\renewcommand\subsubsection{\@startsection{subsubsection}{3}{1.2em}%
  {-1.8ex \@plus -0.5ex \@minus -.2ex}{0.6ex \@plus .2ex}%
  {\normalfont\normalsize\itshape}}
\setcounter{secnumdepth}{3}
\setcounter{tocdepth}{2}
\renewcommand\thesubsubsection{\alph{subsubsection}.}
% đánh số hình/bảng/phương trình theo chương
\renewcommand\theequation{\thechapter.\arabic{equation}}
% mục lục: dòng cấp chương in hoa giống tiêu đề chương ("CHƯƠNG 1: ...", "PHỤ LỤC A: ...")
\def\@chapter[#1]#2{%
  \ifnum\c@secnumdepth>\m@ne
    \refstepcounter{chapter}%
    \typeout{\@chapapp\space\thechapter.}%
    \addcontentsline{toc}{chapter}{%
      \protect\texorpdfstring{\protect\MakeUppercase{\@chapapp\ \thechapter:\ #1}}%
                             {\@chapapp\ \thechapter: #1}}%
  \else
    \addcontentsline{toc}{chapter}{#1}%
  \fi
  \chaptermark{#1}%
  \addtocontents{lof}{\protect\addvspace{10\p@}}%
  \addtocontents{lot}{\protect\addvspace{10\p@}}%
  \@makechapterhead{#2}\@afterheading}
% danh mục hình/bảng: ghi đầy đủ "Hình 1.1:" / "Bảng 1.1:"
\renewcommand*\l@figure{\@dottedtocline{1}{0em}{5.6em}}
\renewcommand*\l@table{\@dottedtocline{1}{0em}{5.6em}}
\makeatother

% ---------------------------------------------------------------- tên tiếng Việt
\usepackage{etoolbox}
\gappto\captionsvietnamese{%
  \renewcommand\contentsname{Mục lục}%
  \renewcommand\listfigurename{Danh mục hình}%
  \renewcommand\listtablename{Danh mục bảng}%
  \renewcommand\bibname{Tài liệu tham khảo}%
  \renewcommand\figurename{Hình}%
  \renewcommand\tablename{Bảng}%
  \renewcommand\chaptername{Chương}%
  \renewcommand\appendixname{Phụ lục}%
}
\AtBeginDocument{%
  \renewcommand\lstlistingname{Đoạn mã}%
  \renewcommand\lstlistlistingname{Danh mục đoạn mã}}

% ---------------------------------------------------------------- tài liệu tham khảo
\usepackage[numbers, square, sort&compress]{natbib}
\setlength{\bibsep}{3pt plus 1pt}
\renewcommand{\bibsection}{%
  \chapter*{\bibname}\addcontentsline{toc}{chapter}{TÀI LIỆU THAM KHẢO}}

% ---------------------------------------------------------------- liên kết
\usepackage[hyphens]{url}
\usepackage[colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black,
            bookmarksnumbered=true, unicode=true]{hyperref}
\usepackage{bookmark}

% ---------------------------------------------------------------- tiện ích
% tên tệp/hàm: chữ đơn cách; cho phép xuống dòng sau dấu "_" để không tràn lề
\newcommand{\codeus}{\textunderscore\allowbreak}
\newcommand{\code}[1]{\texttt{\small\let\_\codeus #1}}
\newcommand{\tn}[1]{\textit{#1}}                     % thuật ngữ tiếng Anh
\newcommand{\xor}{\oplus}
\newcommand{\hinh}[1]{Hình~\ref{#1}}
\newcommand{\bang}[1]{Bảng~\ref{#1}}
\newcommand{\doanma}[1]{Đoạn mã~\ref{#1}}
\newcommand{\pt}[1]{(\ref{#1})}
\newcommand{\muc}[1]{mục~\ref{#1}}
\newcommand{\ok}{\ding{51}}   % dấu tick (màu đen)
\newcommand{\no}{\ding{55}}   % dấu chéo (màu đen)
\usepackage{pifont}
% ô tiêu đề bảng có nền
\newcommand{\thead}[1]{\textbf{#1}}   % hàng tiêu đề bảng: in đậm, không tô nền
% khối ghi chú: một khung nền nhạt có tiêu đề in đậm
\newsavebox{\ghichubox}
\newenvironment{ghichu}[1][Nhận xét]{%
  \par\smallskip\noindent
  \begin{lrbox}{\ghichubox}%
  \begin{minipage}{\dimexpr\linewidth-12pt-2\fboxrule\relax}%
  \setlength{\parindent}{0pt}\setlength{\parskip}{3pt}%
  \textbf{\color{ctublue}#1.}\ }%
  {\end{minipage}\end{lrbox}%
  {\setlength{\fboxsep}{6pt}\fcolorbox{codeframe}{codebg}{\usebox{\ghichubox}}}%
  \par\smallskip}
```

### Reports/My_reports/Latex/README.md

- **Vị trí:** `Reports/My_reports/Latex/README.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 49  |  **File 32/88**

````markdown
# Báo cáo CT204 — LaTeX

Báo cáo học phần An toàn và Bảo mật Thông tin (CT204): *Khung lai mật mã – giấu tin cho truyền ảnh an toàn*
(tái hiện bài báo Raut et al., ICITSC 2025).

## Biên dịch

Báo cáo **bắt buộc dùng XeLaTeX** (font hệ thống Times New Roman + tiếng Việt qua `polyglossia`);
tài liệu tham khảo dùng **BibTeX** (`unsrtnat`).

### TeXstudio
`main.tex` đã có magic comment `% !TeX TS-program = xelatex` nên TeXstudio tự chọn XeLaTeX.
Nếu không, vào *Options → Configure TeXstudio → Build*:
- *Default Compiler*: **XeLaTeX**
- *Default Bibliography Tool*: **BibTeX**

Trình tự biên dịch lần đầu: **F6** (XeLaTeX) → **F8** (BibTeX) → **F6** → **F6**.
Hoặc chọn *Build & View* (F5) nhiều lần.

### Dòng lệnh / VS Code (LaTeX Workshop)
Thư mục có sẵn `.latexmkrc` (XeLaTeX + BibTeX):
```powershell
latexmk main.tex
```

## Cấu trúc

| Tệp/thư mục | Nội dung |
|---|---|
| `main.tex` | Tệp chính, ghép các phần |
| `thongtin.tex` | **Thông tin cá nhân, tên đề tài, ngày tháng** — sửa ở đây |
| `preamble.tex` | Định dạng: lề, font, tiêu đề chương, bảng, mã nguồn, header/footer |
| `frontmatter/` | Bìa, nhận xét GV, lời cảm ơn, danh mục từ viết tắt |
| `chapters/` | Chương 1–4 (`chuong3.tex` + `chuong3_ketqua.tex`) và phụ lục |
| `references.bib` | Tài liệu tham khảo |
| `figures/` | `common/` (logo), `results/` (ảnh từ `SOURCES/results/single`), `generated/` (biểu đồ do script sinh), `ui/` (ảnh chụp giao diện), `paper/` (hình từ bài báo) |
| `tools/` | Script sinh lại hình và số liệu (chạy bằng venv của `SOURCES`) |

## Sinh lại hình và số liệu

Chạy từ thư mục `SOURCES` (không sửa mã nguồn lõi):
```powershell
.\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\make_figures.py
.\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\make_theory_figures.py
.\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\run_experiments.py
```
`run_experiments.py` ghi toàn bộ số liệu bổ sung (độ nhạy khóa, phân tích vi sai, tấn công biết bản rõ,
tamper lab, kiểm định χ²) vào `tools/out/experiments.json`; các bảng ở mục 3.7–3.8 lấy số từ đây.
Ảnh giao diện được chụp bằng `tools/shoot_ui.py`.
````

### Reports/My_reports/Latex/references.bib

- **Vị trí:** `Reports/My_reports/Latex/references.bib`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 301  |  **File 33/88**

```
% =====================================================================
%  TÀI LIỆU THAM KHẢO — kiểu unsrtnat (đánh số theo thứ tự trích dẫn)
% =====================================================================

@inproceedings{raut2026hybrid,
  author    = {Raut, Snehal Dipak and Ugale, Sunita P. and Chandwadkar, Dinesh M.},
  title     = {A Hybrid Crypto-Steganography Framework for Secure Image Transfer},
  booktitle = {Proceedings of the International Conference on Innovations in Technology and Smart Computing (ICITSC 2025), FusionX Global},
  volume    = {2},
  pages     = {175--182},
  publisher = {SCITEPRESS},
  year      = {2026},
  doi       = {10.5220/0014598700004852}
}

@book{stallings2020,
  author    = {Stallings, William},
  title     = {Cryptography and Network Security: Principles and Practice},
  edition   = {8th},
  publisher = {Pearson},
  year      = {2020}
}

@book{katz2020,
  author    = {Katz, Jonathan and Lindell, Yehuda},
  title     = {Introduction to Modern Cryptography},
  edition   = {3rd},
  publisher = {CRC Press},
  year      = {2020}
}

@book{menezes1996,
  author    = {Menezes, Alfred J. and van Oorschot, Paul C. and Vanstone, Scott A.},
  title     = {Handbook of Applied Cryptography},
  publisher = {CRC Press},
  year      = {1996}
}

@article{kerckhoffs1883,
  author  = {Kerckhoffs, Auguste},
  title   = {La cryptographie militaire},
  journal = {Journal des sciences militaires},
  volume  = {IX},
  pages   = {5--38, 161--191},
  year    = {1883}
}

@techreport{fips197,
  author      = {{National Institute of Standards and Technology}},
  title       = {Advanced Encryption Standard ({AES})},
  institution = {NIST},
  type        = {Federal Information Processing Standards Publication},
  number      = {FIPS 197},
  year        = {2001}
}

@book{daemen2002,
  author    = {Daemen, Joan and Rijmen, Vincent},
  title     = {The Design of {Rijndael}: {AES} -- The Advanced Encryption Standard},
  publisher = {Springer},
  year      = {2002}
}

@techreport{sp80067,
  author      = {Barker, Elaine and Mouha, Nicky},
  title       = {Recommendation for the Triple Data Encryption Algorithm ({TDEA}) Block Cipher},
  institution = {NIST},
  type        = {Special Publication},
  number      = {800-67 Rev. 2},
  year        = {2017}
}

@techreport{sp800131a,
  author      = {Barker, Elaine and Roginsky, Allen},
  title       = {Transitioning the Use of Cryptographic Algorithms and Key Lengths},
  institution = {NIST},
  type        = {Special Publication},
  number      = {800-131A Rev. 2},
  year        = {2019}
}

@techreport{sp80038a,
  author      = {Dworkin, Morris},
  title       = {Recommendation for Block Cipher Modes of Operation: Methods and Techniques},
  institution = {NIST},
  type        = {Special Publication},
  number      = {800-38A},
  year        = {2001}
}

@techreport{sp80038d,
  author      = {Dworkin, Morris},
  title       = {Recommendation for Block Cipher Modes of Operation: {Galois/Counter Mode (GCM)} and {GMAC}},
  institution = {NIST},
  type        = {Special Publication},
  number      = {800-38D},
  year        = {2007}
}

@misc{rfc5652,
  author       = {Housley, Russ},
  title        = {Cryptographic Message Syntax ({CMS})},
  howpublished = {RFC 5652, Internet Engineering Task Force},
  year         = {2009}
}

@misc{rfc9106,
  author       = {Biryukov, Alex and Dinu, Daniel and Khovratovich, Dmitry and Josefsson, Simon},
  title        = {{Argon2} Memory-Hard Function for Password Hashing and Proof-of-Work Applications},
  howpublished = {RFC 9106, Internet Engineering Task Force},
  year         = {2021}
}

@inproceedings{bhargavan2016,
  author    = {Bhargavan, Karthikeyan and Leurent, Ga{\"e}tan},
  title     = {On the Practical (In-)Security of 64-bit Block Ciphers: Collision Attacks on {HTTP} over {TLS} and {OpenVPN}},
  booktitle = {Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Security (CCS)},
  pages     = {456--467},
  year      = {2016}
}

@article{shannon1948,
  author  = {Shannon, Claude E.},
  title   = {A Mathematical Theory of Communication},
  journal = {Bell System Technical Journal},
  volume  = {27},
  number  = {3},
  pages   = {379--423},
  year    = {1948}
}

@article{shannon1949,
  author  = {Shannon, Claude E.},
  title   = {Communication Theory of Secrecy Systems},
  journal = {Bell System Technical Journal},
  volume  = {28},
  number  = {4},
  pages   = {656--715},
  year    = {1949}
}

@article{may1976,
  author  = {May, Robert M.},
  title   = {Simple Mathematical Models with Very Complicated Dynamics},
  journal = {Nature},
  volume  = {261},
  pages   = {459--467},
  year    = {1976}
}

@article{kocarev2001,
  author  = {Kocarev, Ljupco},
  title   = {Chaos-Based Cryptography: A Brief Overview},
  journal = {IEEE Circuits and Systems Magazine},
  volume  = {1},
  number  = {3},
  pages   = {6--21},
  year    = {2001}
}

@article{alvarez2006,
  author  = {Alvarez, Gonzalo and Li, Shujun},
  title   = {Some Basic Cryptographic Requirements for Chaos-Based Cryptosystems},
  journal = {International Journal of Bifurcation and Chaos},
  volume  = {16},
  number  = {8},
  pages   = {2129--2151},
  year    = {2006}
}

@article{wang2004ssim,
  author  = {Wang, Zhou and Bovik, Alan C. and Sheikh, Hamid R. and Simoncelli, Eero P.},
  title   = {Image Quality Assessment: From Error Visibility to Structural Similarity},
  journal = {IEEE Transactions on Image Processing},
  volume  = {13},
  number  = {4},
  pages   = {600--612},
  year    = {2004}
}

@article{wu2011npcr,
  author  = {Wu, Yue and Noonan, Joseph P. and Agaian, Sos},
  title   = {{NPCR} and {UACI} Randomness Tests for Image Encryption},
  journal = {Cyber Journals: Multidisciplinary Journals in Science and Technology, Journal of Selected Areas in Telecommunications (JSAT)},
  pages   = {31--38},
  year    = {2011}
}

@inproceedings{simmons1984,
  author    = {Simmons, Gustavus J.},
  title     = {The Prisoners' Problem and the Subliminal Channel},
  booktitle = {Advances in Cryptology: Proceedings of Crypto 83},
  pages     = {51--67},
  publisher = {Plenum Press},
  year      = {1984}
}

@article{johnson1998,
  author  = {Johnson, Neil F. and Jajodia, Sushil},
  title   = {Exploring Steganography: Seeing the Unseen},
  journal = {IEEE Computer},
  volume  = {31},
  number  = {2},
  pages   = {26--34},
  year    = {1998}
}

@article{cheddad2010,
  author  = {Cheddad, Abbas and Condell, Joan and Curran, Kevin and Mc Kevitt, Paul},
  title   = {Digital Image Steganography: Survey and Analysis of Current Methods},
  journal = {Signal Processing},
  volume  = {90},
  number  = {3},
  pages   = {727--752},
  year    = {2010}
}

@inproceedings{westfeld2000,
  author    = {Westfeld, Andreas and Pfitzmann, Andreas},
  title     = {Attacks on Steganographic Systems},
  booktitle = {Information Hiding (IH 1999)},
  series    = {Lecture Notes in Computer Science},
  volume    = {1768},
  pages     = {61--76},
  publisher = {Springer},
  year      = {2000}
}

@inproceedings{fridrich2001,
  author    = {Fridrich, Jessica and Goljan, Miroslav and Du, Rui},
  title     = {Reliable Detection of {LSB} Steganography in Color and Grayscale Images},
  booktitle = {Proceedings of the ACM Workshop on Multimedia and Security},
  pages     = {27--30},
  year      = {2001}
}

@article{mielikainen2006,
  author  = {Mielikainen, Jarno},
  title   = {{LSB} Matching Revisited},
  journal = {IEEE Signal Processing Letters},
  volume  = {13},
  number  = {5},
  pages   = {285--287},
  year    = {2006}
}

@article{holub2014,
  author  = {Holub, Vojt{\v{e}}ch and Fridrich, Jessica and Denemark, Tom{\'a}{\v{s}}},
  title   = {Universal Distortion Function for Steganography in an Arbitrary Domain},
  journal = {EURASIP Journal on Information Security},
  volume  = {2014},
  number  = {1},
  year    = {2014}
}

@misc{chaladze2017,
  author       = {Chaladze, G. and Kalatozishvili, L.},
  title        = {{Linnaeus 5} Dataset for Machine Learning},
  howpublished = {\url{http://chaladze.com/l5/}},
  year         = {2017}
}

@article{harris2020numpy,
  author  = {Harris, Charles R. and Millman, K. Jarrod and van der Walt, St{\'e}fan J. and others},
  title   = {Array Programming with {NumPy}},
  journal = {Nature},
  volume  = {585},
  pages   = {357--362},
  year    = {2020}
}

@inproceedings{lam2015numba,
  author    = {Lam, Siu Kwan and Pitrou, Antoine and Seibert, Stanley},
  title     = {Numba: A {LLVM}-based {Python} {JIT} Compiler},
  booktitle = {Proceedings of the Second Workshop on the LLVM Compiler Infrastructure in HPC},
  pages     = {1--6},
  year      = {2015}
}

@article{vanderwalt2014,
  author  = {van der Walt, St{\'e}fan and Sch{\"o}nberger, Johannes L. and Nunez-Iglesias, Juan and others},
  title   = {scikit-image: Image Processing in {Python}},
  journal = {PeerJ},
  volume  = {2},
  pages   = {e453},
  year    = {2014}
}

@article{bradski2000,
  author  = {Bradski, Gary},
  title   = {The {OpenCV} Library},
  journal = {Dr. Dobb's Journal of Software Tools},
  year    = {2000}
}

@misc{pycryptodome,
  author       = {Eijs, Helder},
  title        = {{PyCryptodome}: A Self-Contained Cryptographic Library for {Python}},
  howpublished = {\url{https://www.pycryptodome.org}},
  year         = {2024}
}
```

### Reports/My_reports/Latex/thongtin.tex

- **Vị trí:** `Reports/My_reports/Latex/thongtin.tex`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 25  |  **File 34/88**

```
% =====================================================================
%  THÔNG TIN CHUNG CỦA BÁO CÁO — chỉ cần sửa ở file này
% =====================================================================
\newcommand{\TenTruong}{TRƯỜNG ĐẠI HỌC CẦN THƠ}
\newcommand{\TenKhoa}{TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG}
\newcommand{\TenHocPhan}{AN TOÀN VÀ BẢO MẬT THÔNG TIN}
\newcommand{\MaHocPhan}{CT204}

% Tên đề tài (in hoa trên trang bìa)
\newcommand{\TenDeTaiDongMot}{KHUNG LAI MẬT MÃ -- GIẤU TIN}
\newcommand{\TenDeTaiDongHai}{CHO TRUYỀN ẢNH AN TOÀN}
\newcommand{\PhuDeDeTai}{3DES, AES, Chaotic kết hợp giấu tin đa bit LSB}
% Tên ngắn in ở đầu mỗi trang
\newcommand{\TenNgan}{Khung lai mật mã -- giấu tin cho truyền ảnh an toàn}

\newcommand{\BaiBaoGoc}{A Hybrid Crypto-Steganography Framework for Secure Image Transfer}

\newcommand{\GiangVien}{ThS. Phan Bích Chung}
\newcommand{\SinhVien}{Nguyễn Minh Trí}
\newcommand{\MSSV}{B2308398}
\newcommand{\Nganh}{Khoa học máy tính}
\newcommand{\Khoa}{K49}

\newcommand{\NoiThoiGian}{Cần Thơ, tháng 11/2026}
\newcommand{\NgayKy}{Cần Thơ, ngày \ldots{} tháng \ldots{} năm 2026}
```

### Reports/My_reports/Latex/tools/make_figures.py

- **Vị trí:** `Reports/My_reports/Latex/tools/make_figures.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 245  |  **File 35/88**

```python
r"""Sinh biểu đồ cho báo cáo từ các file CSV benchmark và sao chép ảnh kết quả của dự án.

Chạy từ thư mục SOURCES:

    .\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\make_figures.py

Đầu vào : SOURCES/results/benchmark_summary_table2.csv, benchmark_results.csv, single/*
Đầu ra  : figures/generated/*.png, figures/results/*.png, tools/out/summary.json
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

LATEX_DIR = Path(__file__).resolve().parents[1]
PROJECT = LATEX_DIR.parents[2]
SOURCES = PROJECT / "SOURCES"
sys.path.insert(0, str(SOURCES))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from src.pipeline import read_rgb  # noqa: E402

RESULTS = SOURCES / "results"
OUT_GEN = LATEX_DIR / "figures" / "generated"
OUT_RES = LATEX_DIR / "figures" / "results"
OUT_PAPER = LATEX_DIR / "figures" / "paper"
OUT_JSON = LATEX_DIR / "tools" / "out"
for d in (OUT_GEN, OUT_RES, OUT_PAPER, OUT_JSON):
    d.mkdir(parents=True, exist_ok=True)

CIPHERS = ["3des", "aes", "chaotic"]
LABELS = {"3des": "3DES", "aes": "AES-128", "chaotic": "Chaotic"}
C_PAPER = "#9ca3af"
C_OURS = "#1f4e8c"
C_ALT = "#d97706"

# Bảng 2 của bài báo gốc (MATLAB R2024a)
PAPER = {
    "3des": dict(mse=0.499975, psnr=51.15389, ssim=0.998495, enc=0.003552, npcr=99.59214,
                 uaci=30.80843, corr=0.00032, ent=7.047627),
    "aes": dict(mse=0.500006, psnr=51.15373, ssim=0.998494, enc=0.000601, npcr=99.61924,
                uaci=30.81756, corr=-0.00407, ent=7.047762),
    "chaotic": dict(mse=0.499321, psnr=51.14436, ssim=0.998099, enc=3.62e-05, npcr=99.63957,
                    uaci=30.96067, corr=-0.00984, ent=6.952836),
}

plt.rcParams.update({
    "font.family": "Times New Roman",
    "mathtext.fontset": "stix",
    "font.size": 10,
    "axes.titlesize": 10.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
})


def bar_labels(ax, bars, fmt, rotation=0, size=7.5):
    for b in bars:
        h = b.get_height()
        ax.annotate(fmt(h), (b.get_x() + b.get_width() / 2, h), xytext=(0, 2),
                    textcoords="offset points", ha="center", va="bottom", fontsize=size,
                    rotation=rotation)


def main() -> None:
    summary = pd.read_csv(RESULTS / "benchmark_summary_table2.csv").set_index("cipher")
    details = pd.read_csv(RESULTS / "benchmark_results.csv")
    single = pd.read_csv(RESULTS / "single" / "single_metrics.csv").set_index("cipher")

    # ----------------------------------------------------------- copy project images
    for f in (RESULTS / "single").glob("*.png"):
        shutil.copy2(f, OUT_RES / f.name)
    assets = PROJECT / "Docs" / "145987_assets"
    for name in ("fig3_linnaeus5_cover_samples.jpeg", "fig5_aes_encrypted_hist.jpeg",
                 "fig4c_cover_histogram.jpeg", "fig5_aes_stego_hist.jpeg"):
        if (assets / name).is_file():
            shutil.copy2(assets / name, OUT_PAPER / name)

    x = np.arange(len(CIPHERS))
    w = 0.36

    # ------------------------------------------- 1) visual quality: paper vs ours
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7))
    specs = [("mse", "avg_mse", "std_mse", "MSE (↓)", (0.48, 0.508), lambda v: f"{v:.4f}"),
             ("psnr", "avg_psnr", "std_psnr", "PSNR (dB, ↑)", (51.0, 51.27), lambda v: f"{v:.3f}"),
             ("ssim", "avg_ssim", "std_ssim", "SSIM (↑)", (0.995, 0.9993), lambda v: f"{v:.4f}")]
    for ax, (pk, col, std, title, ylim, fmt) in zip(axes, specs):
        b1 = ax.bar(x - w / 2, [PAPER[c][pk] for c in CIPHERS], w, color=C_PAPER, label="Bài báo (MATLAB)")
        b2 = ax.bar(x + w / 2, summary.loc[CIPHERS, col], w, color=C_OURS,
                    label="Tái hiện (Python, TB 8000 ảnh)")
        ax.set_ylim(*ylim)
        ax.set_xticks(x, [LABELS[c] for c in CIPHERS])
        ax.set_title(title)
        bar_labels(ax, b1, fmt, rotation=90, size=7)
        bar_labels(ax, b2, fmt, rotation=90, size=7)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=2, frameon=False, fontsize=8.5)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(OUT_GEN / "visual_paper_vs_ours.png")
    plt.close(fig)

    # ------------------------------------------------------- 2) EncTime (log scale)
    fig, ax = plt.subplots(figsize=(6.2, 2.7))
    ww = 0.26
    t_paper = [PAPER[c]["enc"] * 1e6 for c in CIPHERS]
    t_156 = [summary.loc[c, "avg_enc_time_s"] * 1e6 for c in CIPHERS]
    t_246 = [single.loc[c, "enc_time_s"] * 1e6 for c in CIPHERS]
    bars = [ax.bar(x - ww, t_paper, ww, color=C_PAPER, label="Bài báo (MATLAB R2024a)"),
            ax.bar(x, t_156, ww, color=C_OURS, label="Python — 156×156, TB 8000 ảnh (Chaotic: mặt nạ cache)"),
            ax.bar(x + ww, t_246, ww, color=C_ALT, label="Python — 246×300, 1 lần chạy (Chaotic: sinh lại mặt nạ)")]
    for bs in bars:
        bar_labels(ax, bs, lambda v: f"{v:.0f}" if v >= 100 else f"{v:.1f}")
    ax.set_yscale("log")
    ax.set_ylim(10, 4e4)
    ax.set_ylabel("Thời gian mã hóa (µs, thang log)")
    ax.set_xticks(x, [LABELS[c] for c in CIPHERS])
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT_GEN / "enctime_compare.png")
    plt.close(fig)

    # ------------------------------------------- 3) EncTime distribution (8,000 runs)
    fig, ax = plt.subplots(figsize=(6.2, 2.4))
    data = [details.loc[details.cipher == c, "enc_time_s"].to_numpy() * 1e6 for c in CIPHERS]
    bp = ax.boxplot(data, vert=False, widths=0.55, showfliers=True, patch_artist=True,
                    flierprops=dict(marker=".", markersize=2, alpha=0.3))
    for patch in bp["boxes"]:
        patch.set_facecolor("#dbe5f3")
    ax.set_xscale("log")
    ax.set_yticks([1, 2, 3], [LABELS[c] for c in CIPHERS])
    ax.set_xlabel("EncTime mỗi ảnh (µs, thang log) — 8000 lượt/thuật toán")
    fig.tight_layout()
    fig.savefig(OUT_GEN / "enctime_distribution.png")
    plt.close(fig)

    # --------------------------------------------- 4) dual metrics enc vs stego
    fig, axes = plt.subplots(1, 4, figsize=(7.4, 2.4))
    pairs = [("avg_entropy_enc", "avg_entropy_stego", "Entropy (bit)", (0, 8.8), "{:.3f}"),
             ("avg_npcr_enc", "avg_npcr_stego", "NPCR (%)", (0, 112), "{:.2f}"),
             ("avg_uaci_enc", "avg_uaci_stego", "UACI (%)", (0, 36), "{:.2f}"),
             ("avg_corr_enc", "avg_corr_stego", "Hệ số tương quan", (-0.1, 1.15), "{:.3f}")]
    for ax, (ce, cs, title, ylim, fmt) in zip(axes, pairs):
        b1 = ax.bar(x - w / 2, summary.loc[CIPHERS, ce], w, color=C_OURS, label="Bản mã (*_enc)")
        b2 = ax.bar(x + w / 2, summary.loc[CIPHERS, cs], w, color=C_ALT, label="Ảnh stego (*_stego)")
        ax.set_ylim(*ylim)
        ax.set_title(title)
        ax.set_xticks(x, ["3DES", "AES", "Chaos"], fontsize=8.5)
        for bs in (b1, b2):
            bar_labels(ax, bs, lambda v, f=fmt: f.format(v), size=6.5)
        ax.axhline(0, color="black", lw=0.6)
    axes[0].axhline(7.05, color="#374151", ls=":", lw=1.2, label="Entropy công bố trong bài báo (≈ 7.05)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, frameon=False, fontsize=8.5,
               bbox_to_anchor=(0.5, -0.06))
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(OUT_GEN / "dual_metrics.png")
    plt.close(fig)

    # --------------------------------------------- 5) per-class analysis (AES rows)
    aes = details[details.cipher == "aes"]
    classes = ["berry", "bird", "dog", "flower", "other"]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.6))
    axes[0].boxplot([aes.loc[aes.class_name == k, "ssim"] for k in classes], widths=0.55,
                    showfliers=False, patch_artist=True,
                    boxprops=dict(facecolor="#dbe5f3"))
    axes[0].set_xticks(range(1, 6), classes)
    axes[0].set_title("SSIM ảnh stego theo lớp (AES, 1600 ảnh/lớp)")
    ent = aes.groupby("class_name")["entropy_stego"].mean().loc[classes]
    ssim_mean = aes.groupby("class_name")["ssim"].mean().loc[classes]
    bars = axes[1].bar(classes, ent, color=C_OURS)
    bar_labels(axes[1], bars, lambda v: f"{v:.2f}")
    axes[1].set_ylim(7.0, 7.7)
    axes[1].set_title("Entropy trung bình của ảnh stego theo lớp")
    fig.tight_layout()
    fig.savefig(OUT_GEN / "class_analysis.png")
    plt.close(fig)

    # ------------------------------------------------- 6) PSNR / SSIM distributions
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.4))
    colors = {"3des": "#6b7280", "aes": C_OURS, "chaotic": C_ALT}
    for c in CIPHERS:
        sub = details[details.cipher == c]
        axes[0].hist(sub["psnr"], bins=60, histtype="step", lw=1.1, color=colors[c], label=LABELS[c])
        axes[1].hist(sub["ssim"], bins=60, histtype="step", lw=1.1, color=colors[c], label=LABELS[c])
    axes[0].axvline(10 * np.log10(255**2 / 0.5), color="black", ls=":", lw=1)
    axes[0].set_xlabel("PSNR (dB)")
    axes[1].set_xlabel("SSIM")
    axes[0].set_ylabel("Số ảnh")
    axes[0].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT_GEN / "psnr_ssim_distribution.png")
    plt.close(fig)

    # ------------------------------------------------ 7) Linnaeus 5 sample grid
    data_dir = SOURCES / "data" / "linnaeus5" / "train"
    fig, axes = plt.subplots(5, 7, figsize=(7.0, 5.2))
    for r, k in enumerate(classes):
        files = sorted((data_dir / k).glob("*.jpg"))[:7]
        for c, f in enumerate(files):
            ax = axes[r, c]
            ax.imshow(read_rgb(f))
            ax.set_xticks([]); ax.set_yticks([])
            for s in ax.spines.values():
                s.set_visible(False)
            if c == 0:
                ax.set_ylabel(k, fontsize=10)
    fig.subplots_adjust(wspace=0.04, hspace=0.04)
    fig.savefig(OUT_GEN / "linnaeus5_samples.png")
    plt.close(fig)

    # ---------------------------------------------------------- numbers for the text
    info = {
        "n_rows": int(len(details)),
        "exact_recovery_all": bool(details["exact_recovery"].all()),
        "num_lsb_values": sorted(details["num_lsb"].unique().tolist()),
        "scaled_any": bool(details["was_scaled_up"].any()),
        "class_ssim_aes": ssim_mean.round(5).to_dict(),
        "class_entropy_aes": ent.round(3).to_dict(),
        "split_psnr": details.groupby(["cipher", "split"])["psnr"].mean().round(4).unstack().to_dict(),
        "split_ssim": details.groupby(["cipher", "split"])["ssim"].mean().round(5).unstack().to_dict(),
        "enctime_median_us": {c: float(np.median(d)) for c, d in zip(CIPHERS, data)},
        "enctime_p95_us": {c: float(np.percentile(d, 95)) for c, d in zip(CIPHERS, data)},
        "psnr_min_max": {c: [float(details.loc[details.cipher == c, "psnr"].min()),
                             float(details.loc[details.cipher == c, "psnr"].max())] for c in CIPHERS},
        "ssim_min_max": {c: [float(details.loc[details.cipher == c, "ssim"].min()),
                             float(details.loc[details.cipher == c, "ssim"].max())] for c in CIPHERS},
    }
    (OUT_JSON / "summary.json").write_text(json.dumps(info, indent=2, ensure_ascii=False),
                                           encoding="utf-8")
    print(json.dumps(info, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
```

### Reports/My_reports/Latex/tools/make_theory_figures.py

- **Vị trí:** `Reports/My_reports/Latex/tools/make_theory_figures.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 52  |  **File 36/88**

```python
r"""Hình minh họa lý thuyết: giản đồ rẽ nhánh của ánh xạ Logistic và độ nhạy điều kiện đầu.

    .\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\make_theory_figures.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "figures" / "generated"
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.family": "Times New Roman", "mathtext.fontset": "stix",
                     "font.size": 10, "savefig.dpi": 220, "savefig.bbox": "tight",
                     "axes.spines.top": False, "axes.spines.right": False})

fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.6))
# (a) bifurcation diagram
rs = np.linspace(2.5, 4.0, 1800)
x = np.full_like(rs, 0.5)
for _ in range(600):
    x = rs * x * (1 - x)
pts_r, pts_x = [], []
for _ in range(150):
    x = rs * x * (1 - x)
    pts_r.append(rs.copy()); pts_x.append(x.copy())
axes[0].plot(np.concatenate(pts_r), np.concatenate(pts_x), ",", color="#1f4e8c", alpha=0.25)
axes[0].axvline(3.999, color="#dc2626", lw=0.9, ls="--")
axes[0].text(3.95, 0.04, "$r = 3.999$", color="#dc2626", ha="right", fontsize=9)
axes[0].set_xlabel("Tham số $r$"); axes[0].set_ylabel("$x_n$")
axes[0].set_title("(a) Giản đồ rẽ nhánh")
# (b) sensitivity to x0
n = 60
a = np.empty(n); b = np.empty(n)
a[0], b[0] = 0.785398, 0.785398 + 1e-10
for i in range(1, n):
    a[i] = 3.999 * a[i - 1] * (1 - a[i - 1])
    b[i] = 3.999 * b[i - 1] * (1 - b[i - 1])
axes[1].plot(a, "-o", ms=2.2, lw=0.9, color="#1f4e8c", label="$x_0 = 0.785398$")
axes[1].plot(b, "-s", ms=2.0, lw=0.9, color="#d97706", label="$x_0 + 10^{-10}$")
axes[1].set_xlabel("Bước lặp $n$"); axes[1].set_ylabel("$x_n$")
axes[1].set_title("(b) Nhạy cảm với điều kiện đầu ($r = 3.999$)")
# chú thích đặt ngoài vùng vẽ (dưới trục hoành) để không bị các đường che
axes[1].legend(frameon=False, fontsize=8, loc="upper center", ncol=2,
               bbox_to_anchor=(0.5, -0.27), handlelength=2.2, columnspacing=1.2)
fig.tight_layout()
fig.savefig(OUT / "logistic_map.png")
first = int(np.argmax(np.abs(a - b) > 0.1))
print("diverge (>0.1) at n =", first)
```

### Reports/My_reports/Latex/tools/run_experiments.py

- **Vị trí:** `Reports/My_reports/Latex/tools/run_experiments.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 364  |  **File 37/88**

```python
r"""Thực nghiệm bổ sung cho báo cáo CT204 (chạy lại được, không sửa code lõi trong SOURCES).

Chạy từ thư mục SOURCES (để dùng đúng venv và package ``src``):

    .\.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\run_experiments.py

Kết quả:
    figures/generated/*.png          hình minh họa cho Chương 3
    tools/out/experiments.json       toàn bộ số liệu dùng trong các bảng của báo cáo
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

LATEX_DIR = Path(__file__).resolve().parents[1]
SOURCES = LATEX_DIR.parents[2] / "SOURCES"
sys.path.insert(0, str(SOURCES))

import cv2  # noqa: E402
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from Crypto.Cipher import AES, DES3  # noqa: E402
from scipy.stats import chi2 as chi2_dist  # noqa: E402
from skimage import data as skdata  # noqa: E402

from src.config import load_config  # noqa: E402
from src.crypto import AESCipher, ChaoticCipher, DES3Cipher, create_cipher  # noqa: E402
from src.crypto.base import ciphertext_to_image_view  # noqa: E402
from src.metrics.security import (  # noqa: E402
    adjacent_pixel_correlation,
    npcr,
    shannon_entropy,
    uaci,
)
from src.metrics.visual import psnr  # noqa: E402
from src.pipeline import read_gray, read_rgb  # noqa: E402
from src.stego.lsb import embed  # noqa: E402
from src.ui.controller import (  # noqa: E402
    build_wrong_key_cipher,
    run_decrypt_workflow,
    run_encrypt_workflow,
    simulate_tamper,
)

OUT_FIG = LATEX_DIR / "figures" / "generated"
OUT_JSON = LATEX_DIR / "tools" / "out"
OUT_FIG.mkdir(parents=True, exist_ok=True)
OUT_JSON.mkdir(parents=True, exist_ok=True)

CIPHERS = ("3des", "aes", "chaotic")
LABELS = {"3des": "3DES", "aes": "AES-128", "chaotic": "Chaotic + PRNG"}

plt.rcParams.update({
    "font.family": "Times New Roman",
    "mathtext.fontset": "stix",
    "font.size": 10,
    "axes.titlesize": 10,
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
})


def view(ct: bytes, shape: tuple[int, int]) -> np.ndarray:
    return ciphertext_to_image_view(ct, shape)


def raw_block_decrypt(cipher, ct: bytes) -> bytes:
    """CBC decrypt without unpad (to visualise what a wrong key produces)."""
    if isinstance(cipher, AESCipher):
        return AES.new(cipher.key, AES.MODE_CBC, iv=cipher.iv).decrypt(ct)
    if isinstance(cipher, DES3Cipher):
        return DES3.new(cipher.key, DES3.MODE_CBC, iv=cipher.iv).decrypt(ct)
    return cipher.decrypt(ct)


def flip_key_bit(key: bytes, byte_i: int, mask: int) -> bytes:
    b = bytearray(key)
    b[byte_i] ^= mask
    return bytes(b)


def chi_square_uniform(img: np.ndarray) -> float:
    counts = np.bincount(img.reshape(-1), minlength=256).astype(np.float64)
    expected = img.size / 256.0
    return float(np.sum((counts - expected) ** 2 / expected))


def pov_chi_square_pvalue(img: np.ndarray) -> float:
    """Westfeld–Pfitzmann pairs-of-values test: p ≈ 1 ⇒ LSB plane looks fully embedded."""
    h = np.bincount(img.reshape(-1), minlength=256).astype(np.float64)
    even, odd = h[0::2], h[1::2]
    expected = (even + odd) / 2.0
    keep = expected > 0
    stat = float(np.sum((even[keep] - expected[keep]) ** 2 / expected[keep]))
    dof = int(keep.sum()) - 1
    return float(chi2_dist.sf(stat, dof)) if dof > 0 else 0.0


def main() -> None:
    cfg = load_config()
    sample = Path(cfg["paths"]["sample_dir"])
    cover = read_rgb(sample / "cover.jpg", size=tuple(cfg["stego"]["cover_size"]))
    secret_full = read_gray(cfg["secret"]["path"])
    secret = read_gray(cfg["secret"]["path"], size=(156, 156))
    shape = secret.shape
    p_bytes = secret.tobytes()
    out: dict = {"secret_shape": list(shape), "secret_full_shape": list(secret_full.shape)}

    ciphers = {c: create_cipher(c, cfg) for c in CIPHERS}
    for c in ciphers.values():
        c.warmup()
    cts = {c: ciphers[c].encrypt(p_bytes) for c in CIPHERS}
    views = {c: view(cts[c], shape) for c in CIPHERS}

    # ---------------------------------------------------------------- E1: key sensitivity
    base_aes, base_3des = ciphers["aes"], ciphers["3des"]
    variants = {
        "3des": [("Đảo 1 bit của khóa K1 (bit 1, byte 0)",
                  DES3Cipher(flip_key_bit(base_3des.key, 0, 0x02), base_3des.iv))],
        "aes": [("Đảo 1 bit của khóa (bit 0, byte 0)",
                 AESCipher(flip_key_bit(base_aes.key, 0, 0x01), base_aes.iv))],
        "chaotic": [
            ("x0 + 1e-10", ChaoticCipher(0.785398 + 1e-10, 3.999, 42)),
            ("r + 1e-10", ChaoticCipher(0.785398, 3.999 + 1e-10, 42)),
            ("ecc_seed 42 → 43", ChaoticCipher(0.785398, 3.999, 43)),
        ],
    }
    key_sens = []
    for name, items in variants.items():
        for desc, alt in items:
            alt.warmup()
            ct2 = alt.encrypt(p_bytes)
            v2 = view(ct2, shape)
            dec = raw_block_decrypt(alt, cts[name])
            dec_img = view(dec, shape)
            key_sens.append({
                "cipher": name, "change": desc,
                "npcr_ct": npcr(views[name], v2), "uaci_ct": uaci(views[name], v2),
                "psnr_wrong_dec": psnr(secret, dec_img),
                "npcr_wrong_dec": npcr(secret, dec_img),
            })
    out["key_sensitivity"] = key_sens

    # ------------------------------------------------------- E2: plaintext sensitivity
    diff = []
    for pos_name, (i, j) in {"Điểm ảnh đầu (0,0)": (0, 0),
                             "Điểm ảnh giữa (78,78)": (78, 78),
                             "Điểm ảnh cuối (155,155)": (155, 155)}.items():
        s2 = secret.copy()
        s2[i, j] = np.uint8((int(s2[i, j]) + 1) % 256)
        for name in CIPHERS:
            v2 = view(ciphers[name].encrypt(s2.tobytes()), shape)
            diff.append({"cipher": name, "position": pos_name,
                         "npcr": npcr(views[name], v2), "uaci": uaci(views[name], v2)})
    out["plaintext_sensitivity"] = diff

    # --------------------------------------------- E3: statistics of encrypted images
    stats = []
    for label, img in [("secret", secret)] + [(c, views[c]) for c in CIPHERS]:
        stats.append({
            "image": label,
            "corr_h": adjacent_pixel_correlation(img, "horizontal"),
            "corr_v": adjacent_pixel_correlation(img, "vertical"),
            "corr_d": adjacent_pixel_correlation(img, "diagonal"),
            "entropy": shannon_entropy(img),
            "chi2": chi_square_uniform(img),
        })
    out["cipher_statistics"] = stats
    out["chi2_critical_0.05_255"] = float(chi2_dist.ppf(0.95, 255))

    # adjacent-pixel scatter (horizontal) — secret vs AES vs Chaotic
    rng = np.random.default_rng(7)
    fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.1), sharey=True)
    for ax, (label, img) in zip(axes, [("Ảnh bí mật", secret)] +
                                [(LABELS[c], views[c]) for c in CIPHERS]):
        ys = rng.integers(0, img.shape[0], 3000)
        xs = rng.integers(0, img.shape[1] - 1, 3000)
        ax.scatter(img[ys, xs], img[ys, xs + 1], s=0.6, c="#1f4e8c", alpha=0.6, linewidths=0)
        ax.set_title(label)
        ax.set_xlim(0, 255); ax.set_ylim(0, 255)
        ax.set_xticks([0, 128, 255]); ax.set_yticks([0, 128, 255])
        ax.set_aspect("equal")
        ax.set_xlabel("$p(x, y)$")
    axes[0].set_ylabel("$p(x+1, y)$")
    fig.subplots_adjust(wspace=0.12)
    fig.savefig(OUT_FIG / "adjacent_scatter.png")
    plt.close(fig)

    # ----------------------------------------------------- E4: tamper lab (controller)
    tamper = []
    tamper_imgs: dict = {}
    modes = ["baseline", "wrong_key", "jpeg_q95", "flip_header_bit", "flip_payload_bits",
             "gaussian_noise"]
    for name in CIPHERS:
        res = run_encrypt_workflow(cover, secret, cfg, cipher_name=name, normalize=False)
        for mode in modes:
            stego = res.stego_rgb
            cipher = None
            if mode == "wrong_key":
                cipher, _ = build_wrong_key_cipher(name, cfg)
            elif mode != "baseline":
                stego, _ = simulate_tamper(res.stego_rgb, mode)
            dec = run_decrypt_workflow(stego, cfg, cipher_name=name, cipher=cipher,
                                       reference_secret_gray=secret)
            tamper.append({
                "cipher": name, "mode": mode, "stage": dec.stage, "success": dec.success,
                "is_exact": bool(dec.is_exact) if dec.is_exact is not None else False,
                "psnr": dec.recovery_psnr, "ber": dec.bit_error_rate,
                "header_valid": dec.header.is_valid,
                "message": dec.message,
            })
            tamper_imgs[(name, mode)] = dec.display_image
    out["tamper"] = tamper

    # figure: AES vs Chaotic under payload flips / Gaussian noise / wrong key
    cols = [("baseline", "Không tấn công"), ("flip_payload_bits", "Đảo 1% bit payload"),
            ("wrong_key", "Sai khóa (seed + 1)"), ("gaussian_noise", "Nhiễu Gauss σ = 2")]
    fig, axes = plt.subplots(3, 4, figsize=(7.0, 5.6))
    for r, name in enumerate(CIPHERS):
        for c, (mode, title) in enumerate(cols):
            ax = axes[r, c]
            img = tamper_imgs.get((name, mode))
            row = next(t for t in tamper if t["cipher"] == name and t["mode"] == mode)
            if img is None:
                ax.imshow(np.full(shape, 235, np.uint8), cmap="gray", vmin=0, vmax=255)
                ax.text(0.5, 0.5, "Dừng ở bước\nkiểm tra Header\n(CRC/Magic sai)",
                        ha="center", va="center", transform=ax.transAxes, fontsize=8.5,
                        color="#b91c1c")
            else:
                ax.imshow(img, cmap="gray", vmin=0, vmax=255)
                p = row["psnr"]
                tag = "∞" if p is not None and np.isinf(p) else (f"{p:.2f} dB" if p else "—")
                ax.set_xlabel(f"PSNR = {tag}", fontsize=8.5)
            ax.set_xticks([]); ax.set_yticks([])
            if r == 0:
                ax.set_title(title, fontsize=9)
            if c == 0:
                ax.set_ylabel(LABELS[name], fontsize=9.5)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "tamper_grid.png")
    plt.close(fig)

    # ------------------------------------- E5: known-plaintext / two-time-pad attack
    other = cv2.resize(skdata.camera(), (156, 156), interpolation=cv2.INTER_AREA)
    kpa = {}
    fig, axes = plt.subplots(2, 4, figsize=(7.0, 3.75))
    for r, name in enumerate(("chaotic", "aes")):
        ciph = ciphers[name]
        ca, cb = cts[name], ciph.encrypt(other.tobytes())
        n = 156 * 156
        keystream = np.frombuffer(p_bytes, np.uint8) ^ np.frombuffer(ca[:n], np.uint8)
        guess_b = (np.frombuffer(cb[:n], np.uint8) ^ keystream).reshape(156, 156)
        xor_ct = (np.frombuffer(ca[:n], np.uint8) ^ np.frombuffer(cb[:n], np.uint8)).reshape(156, 156)
        kpa[name] = {
            "recovered_exact": bool(np.array_equal(guess_b, other)),
            "psnr_guess": psnr(other, guess_b),
            "npcr_guess": npcr(other, guess_b),
            "corr_xor_vs_plain_xor": float(np.corrcoef(
                xor_ct.ravel().astype(float),
                (secret ^ other).ravel().astype(float))[0, 1]),
        }
        panels = [(other, "Ảnh B (bí mật)"), (view(cb, shape), "Bản mã $C_B$"),
                  (xor_ct, "$C_A \\oplus C_B$"), (guess_b, "$C_B \\oplus (A \\oplus C_A)$")]
        for c, (img, title) in enumerate(panels):
            ax = axes[r, c]
            ax.imshow(img, cmap="gray", vmin=0, vmax=255)
            ax.set_xticks([]); ax.set_yticks([])
            if r == 0:
                ax.set_title(title, fontsize=9.5)
            if c == 0:
                ax.set_ylabel(LABELS[name], fontsize=9.5)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "kpa_attack.png")
    plt.close(fig)
    out["known_plaintext"] = kpa

    # ------------------------------ E6: embedding distortion (1-LSB vs 3-LSB + scale-up)
    emb_rows = []
    fig, axes = plt.subplots(2, 4, figsize=(7.2, 3.9))
    for r, (sec, title, gain) in enumerate([(secret, "1-LSB (156×156)", 85),
                                             (secret_full, "3-LSB + phóng đại (246×300)", 32)]):
        ct = ciphers["aes"].encrypt(sec.tobytes())
        e = embed(cover, ct, sec.shape, max_lsb=3)
        d = np.abs(e.cover_used_rgb.astype(np.int16) - e.stego_rgb.astype(np.int16))
        emb_rows.append({"case": title, "num_lsb": e.num_lsb,
                         "cover_used": list(e.cover_used_rgb.shape[:2]),
                         "scaled": e.was_scaled_up, "max_abs_diff": int(d.max()),
                         "changed_ratio": float(np.count_nonzero(d) / d.size)})
        lsb_plane = (e.stego_rgb[..., 0] & 1) * 255
        panels = [(e.cover_used_rgb, "Ảnh phủ"), (e.stego_rgb, "Ảnh stego"),
                  (np.clip(d * gain, 0, 255).astype(np.uint8), f"|phủ − stego| × {gain}"),
                  (lsb_plane, "Mặt phẳng bit 0 (kênh R)")]
        for c, (img, ttl) in enumerate(panels):
            ax = axes[r, c]
            ax.imshow(img, cmap=None if img.ndim == 3 else "gray", vmin=0, vmax=255)
            ax.set_xticks([]); ax.set_yticks([])
            if r == 0:
                ax.set_title(ttl, fontsize=9.5)
            if c == 0:
                ax.set_ylabel(title, fontsize=9)
    fig.tight_layout()
    fig.savefig(OUT_FIG / "embedding_distortion.png")
    plt.close(fig)
    out["embedding"] = emb_rows

    # cover LSB plane alone (for comparison with the stego LSB plane)
    fig, axes = plt.subplots(1, 2, figsize=(4.2, 2.2))
    axes[0].imshow((cover[..., 0] & 1) * 255, cmap="gray"); axes[0].set_title("Ảnh phủ gốc")
    ct = ciphers["aes"].encrypt(p_bytes)
    st = embed(cover, ct, shape, max_lsb=3).stego_rgb
    axes[1].imshow((st[..., 0] & 1) * 255, cmap="gray"); axes[1].set_title("Ảnh stego (1-LSB)")
    for ax in axes:
        ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout()
    fig.savefig(OUT_FIG / "lsb_plane.png")
    plt.close(fig)

    # --------------------------- E7: chi-square steganalysis over all Linnaeus 5 covers
    data_dir = Path(cfg["paths"]["data_dir"])
    files = sorted(data_dir.glob("*/*/*.jpg"))
    t0 = time.perf_counter()
    p_cover, p_stego = [], []
    aes = ciphers["aes"]
    for f in files:
        cv_img = read_rgb(f, size=(256, 256))
        st = embed(cv_img, aes.encrypt(p_bytes), shape, max_lsb=3).stego_rgb
        p_cover.append(pov_chi_square_pvalue(cv_img))
        p_stego.append(pov_chi_square_pvalue(st))
    p_cover, p_stego = np.array(p_cover), np.array(p_stego)
    out["steganalysis"] = {
        "n_images": int(len(files)),
        "seconds": time.perf_counter() - t0,
        "threshold": 0.95,
        "cover_flagged_rate": float(np.mean(p_cover > 0.95)),
        "stego_flagged_rate": float(np.mean(p_stego > 0.95)),
        "cover_p_median": float(np.median(p_cover)),
        "stego_p_median": float(np.median(p_stego)),
    }
    fig, ax = plt.subplots(figsize=(5.6, 2.3))
    bins = np.linspace(0, 1, 41)
    ax.hist(p_cover, bins=bins, color="#2563eb", alpha=0.75, label="Ảnh phủ gốc")
    ax.hist(p_stego, bins=bins, color="#dc2626", alpha=0.75, label="Ảnh stego (1-LSB, 99% sức chứa)")
    ax.axvline(0.95, color="black", ls="--", lw=1)
    ax.set_yscale("log")
    ax.set_xlabel("Giá trị $p$ của kiểm định $\\chi^2$ cặp giá trị (PoV)")
    ax.set_ylabel("Số ảnh (thang log)")
    ax.legend(frameon=False, fontsize=8.5, loc="upper center")
    fig.savefig(OUT_FIG / "chi2_steganalysis.png")
    plt.close(fig)

    (OUT_JSON / "experiments.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2, default=float), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1, default=float))


if __name__ == "__main__":
    main()
```

### Reports/My_reports/Latex/tools/shoot_ui.py

- **Vị trí:** `Reports/My_reports/Latex/tools/shoot_ui.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 66  |  **File 38/88**

```python
r"""Chụp màn hình 4 tab của ứng dụng cho báo cáo.

Cách chạy (từ SOURCES): .venv\Scripts\python.exe <đường dẫn>/shoot_ui.py <SOURCES> <thư mục ảnh ra>
"""
import sys
import time
from pathlib import Path

SOURCES = Path(sys.argv[1])
OUT = Path(sys.argv[2])
sys.path.insert(0, str(SOURCES))

from PIL import ImageGrab  # noqa: E402

from src.ui.app_window import CT204App  # noqa: E402
from src.ui.theme import enable_windows_dpi_awareness  # noqa: E402
import tkinter as tk  # noqa: E402

enable_windows_dpi_awareness()
root = tk.Tk()
app = CT204App(root, quiet_dialogs=True)
sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry(f"{min(1600, sw - 20)}x{min(900, sh - 60)}+0+0")


def pump(sec=0.5):
    end = time.time() + sec
    while time.time() < end or app.runner.busy:
        root.update()
        time.sleep(0.02)


def shot(name):
    pump(0.8)
    root.lift()
    root.attributes("-topmost", True)
    pump(0.4)
    x, y = root.winfo_rootx(), root.winfo_rooty()
    w, h = root.winfo_width(), root.winfo_height()
    ImageGrab.grab(bbox=(x, y, x + w, y + h), all_screens=True).save(OUT / f"{name}.png")
    root.attributes("-topmost", False)


pump(1)
enc = app.tab_encrypt
enc.run()
pump()
enc.run()  # lần 2: EncTime không còn chi phí khởi động
pump()
shot("tab1_encrypt")
enc.send_to_decrypt()
pump()
app.tab_decrypt.try_wrong_key()
pump()
shot("tab2_wrongkey")
app.tab_decrypt.apply_tamper("flip_header_bit")
pump()
shot("tab2_tamper")
app.select_tab("compare")
app.tab_compare.run()
pump()
shot("tab3_compare")
app.select_tab("benchmark")
pump(2)
shot("tab4_benchmark")
app.close()
```

### Reports/My_reports/Slide/02_DAN_Y/dan_y_slide.md

- **Vị trí:** `Reports/My_reports/Slide/02_DAN_Y/dan_y_slide.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 149  |  **File 39/88**

```markdown
# Dàn ý slide báo cáo đồ án CT204 – An toàn và Bảo mật thông tin

**Đề tài:** Khung lai mật mã – giấu tin cho truyền ảnh an toàn (3DES, AES, Chaotic kết hợp giấu tin đa bit LSB)  
**Người báo cáo:** Nguyễn Minh Trí – MSSV B2308398 · **GVHD:** ThS. Phan Bích Chung · **Người nghe:** giảng viên chấm · **Demo trực tiếp:** có  
**Quy mô dàn ý:** 35 slide, tổng thời gian nói 15'00" (đã gồm demo 2'30")  

**Nguồn chính (chỉ đọc, không sửa):**  
- Báo cáo LaTeX: `E:\COMPUTER SCIENCE\NAM4_HK1_(2026-2027)\CT204_Information Security\Project\Reports\My_reports\Latex\main.tex` (ghép `chapters/chuong1–4.tex`, `chuong3_ketqua.tex`; PDF 66 trang đối chiếu số trang/bảng/hình)  
- Mã nguồn: `E:\COMPUTER SCIENCE\NAM4_HK1_(2026-2027)\CT204_Information Security\Project\SOURCES`  
- Template: `Slide\03_TEMPLATE\CTU_PowerPoint_Template.pptx` (13,33 × 7,5 in; font nhúng K2D cho tiêu đề, Readex Pro cho nội dung)  

Quy ước nguồn: 'tr.' là số trang in trong báo cáo; Bảng/Hình đánh số theo danh mục trong báo cáo (vd Bảng 3.8 = chương 3, bảng thứ 8).

---

## 0. Giả định cần bạn xác nhận (đọc trước)

1. **Thời lượng và số slide:** yêu cầu để trống ('[vd 15 phút]', '[vd 30–35]'), nên tôi lấy **15 phút** và **35 slide** (cận trên của 30–35). Trung bình ≈ 26 giây/slide nếu tính cả 2'30" demo, tức khá dày. Có bản rút gọn 28 slide ở mục 4. Nếu thời lượng thật khác, nói tôi số phút, tôi chỉnh lại số slide và giây nói.
2. **Slide 5 'Mô hình đe dọa':** báo cáo không có mục mô hình đe dọa riêng. Slide này tôi tổng hợp từ các mục 2.1, 1.4.4, 3.8.3–3.8.5. Nếu thầy cô/bạn không muốn, có thể bỏ và nói miệng ở slide 2.
3. **Entropy 7.05 của bài báo (slide 23, 26):** báo cáo mục 3.7.4 viết 'chứng tỏ' bài báo đo trên ảnh stego, còn mục 3.7.7 chỉ viết 'có thể'. Trên slide tôi dùng 'gợi ý / nhiều khả năng', không khẳng định. Bạn xác nhận cách diễn đạt.
4. **Demo (slide 32):** tôi đề xuất chạy `CT204_CryptoStego.exe` đã build sẵn (hoặc `python app.py`). Tôi chưa chạy thử ứng dụng trong phiên này. Slide có 4 ảnh crop làm phương án dự phòng.
5. **Tài liệu tham khảo:** dàn ý không có slide riêng; sẽ ghi nguồn nhỏ ở chân slide cần thiết (bài báo gốc, Westfeld–Pfitzmann). Muốn thêm 1 slide Tài liệu tham khảo thì báo tôi (thành 36 slide).

---

## 1. Cần kiểm tra

### 1.1 Số liệu (đã tính lại từ số liệu gốc)

| # | Mức | Vấn đề | Tôi sẽ dùng trên slide |
|---|---|---|---|
| K1 | Nhẹ | Mục 3.7.3 viết 'bản mã 24336–24352 byte … chiếm 99.09%'. Con số 99.09% chỉ đúng với **Chaotic** (24 336 B, không đệm). Với 3DES (24 344 B) tỷ lệ lấp là 99.12% và AES (24 352 B) là 99.15%. MSE lý thuyết tương ứng 0.49561 và 0.49577, khớp thực nghiệm (0.495602 và 0.495773) sát hơn. Hàng 'Lý thuyết (tải 99.09%)' ở Bảng 3.7 vì vậy là giá trị của Chaotic. | Ghi 'tỷ lệ lấp ≈ 99.1%' và 'MSE kỳ vọng ≈ 0.4954–0.4958'. Không sửa báo cáo. |
| K2 | Trung bình | Giải thích entropy 7.05 của bài báo: mục 3.7.4 nói 'chứng tỏ' đo trên ảnh stego; mục 3.7.7 nói 'có thể đến từ cách tính' (vd chuyển ảnh xám). Entropy stego tái hiện là 7.47, không phải 7.05, nên chưa chứng minh được. | Dùng 'gợi ý', không dùng 'chứng tỏ'. |
| K3 | Nhẹ | SSIM tái hiện 0.99686 thấp hơn bài báo 0.99850 (chênh 0.0016). Báo cáo thừa nhận chưa xác định nguyên nhân. | Ghi 'chưa giải thích được'. |
| K4 | Trung bình | Bảng 3.10 trộn hai điều kiện: Chaotic 31.3 µs là trung bình 8000 ảnh 156×156 **có cache mặt nạ**; 834.5 µs là ảnh 246×300 **không cache**. 3DES/AES có cả hai cột. Dễ bị đọc nhầm là 'Chaotic nhanh hơn AES' hay 'chậm hơn AES'. | Ghi rõ điều kiện đo ngay trên slide 25; không so chéo hai cột. |
| K5 | Nhẹ | Mục 3.8.1 viết 'UACI xấp xỉ 33.4%', trong khi Chaotic (x₀, r) là 32.71% và 32.77%. | Dùng số trong bảng. |
| K6 | Trung bình | Phạm vi mẫu nhỏ hơn cảm giác: χ² (99.84%/4.58%) chỉ chạy với **AES**; độ nhạy khóa, vi sai, tamper, KPA chạy trên **một** ảnh bí mật 156×156, một khóa, một vị trí, không có độ lệch chuẩn. Bản mã mỗi thuật toán là **một** bản duy nhất trên cả 8000 lượt (khóa cố định) nên NPCR/UACI/entropy bản mã không phản ánh thuật toán nào 'tốt hơn' (báo cáo đã nói ở mục 3.7.4). | Ghi 'trên 1 ảnh mẫu' / 'với AES' ở chân slide 23, 27–31; không dùng chữ 'luôn'. |

### 1.2 Báo cáo ↔ mã nguồn

**Khớp (đã đối chiếu, không thấy chỗ lệch):** x₀ = 0.785398, r = 3.999, ecc_seed = 42, key_seed = 2025 (`configs/default.yaml`) · 3DES khóa 24 B/IV 8 B, AES khóa 16 B/IV 16 B, CBC, PKCS#7 · SHA-256 phân tách miền (`crypto/base.py` dòng 45–55) · thử nhãn kế khi khóa 3DES suy biến (`des3_cipher.py`) · Chaotic bắt đầu từ x₁, lượng tử hóa ⌊256·x⌋ (`chaotic_cipher.py` dòng 20–32) · header `>4sBBHHIH` 16 B, CRC-16 = CRC-32 của 14 B đầu & 0xFFFF, header ở 128 giá trị kênh đầu 1-LSB, magic `HCST` (`stego/lsb.py`) · nội suy cubic, max_lsb = 3 · MSE chia H×W×3, SSIM Gauss 11×11 σ = 1.5 (`metrics/visual.py`) · hai nhóm độ đo *_enc/*_stego (`metrics/security.py`) · mật khẩu giao diện `ct204-ui:{thuật toán}:{mật khẩu}` (`ui/controller.py` dòng 98) · 4 kịch bản tamper + 'sai khóa' riêng = 5 kịch bản · số liệu bảng 3.6–3.8, 3.10 khớp `single_metrics.csv`, `benchmark_summary_table2.csv`, `summary.json`; bảng 3.12–3.14 và χ² khớp `experiments.json`.

**Chưa đối chiếu được:** số ca pytest 347 (tổng bảng 126+71+38+40+72 = 347 đúng, nhưng tôi chưa chạy lại pytest) · phiên bản thư viện Bảng 3.1 (`requirements.txt` chỉ ghi khoảng; riêng NumPy 2.2.6 khớp `dist/…/numpy-2.2.6.dist-info`) · `results/benchmark_results.csv` (7 MB) chỉ dùng bản tổng hợp, chưa đọc từng dòng · các tab giao diện (`ui/tabs/*`), `tests/`, notebook, `scripts/run_*.py` chưa đọc kỹ · phụ lục A, `references.bib`, lời cảm ơn chưa đọc kỹ.

### 1.3 Hình và trình bày

- **Ảnh chụp giao diện** (`figures/ui/*.png`, 1600×900, toàn cửa sổ): chữ trong ảnh nhỏ (≈ 9–10 pt), thu về slide sẽ khó đọc. `tab4_benchmark.png` (đã mở xem) **bị cắt biểu đồ ở phía dưới** và hiện đường dẫn `E:\COMPUTER SCIENCE\…`. 4 ảnh còn lại cùng kích thước nên có thể cùng vấn đề (chưa mở xem từng ảnh). Slide 32 chỉ dùng ảnh crop và demo trực tiếp.
- **Biểu đồ matplotlib** (1,1–1,6 nghìn px): đã mở xem `kpa_attack.png` và `chi2_steganalysis.png`, đủ nét. Giữ làm ảnh ở slide 8, 29, 31. Các biểu đồ cột sẽ dựng lại thành chart gốc từ số trong bảng.
- **Biểu đồ χ² (Hình 3.22)** là histogram 40 cột log; `experiments.json` chỉ lưu tổng hợp (99.84%, 4.58%, trung vị p), không lưu p từng ảnh, nên không dựng lại thành chart gốc được. Slide 31 dùng ảnh gốc kèm chart 2 giá trị.
- **Ảnh trong `figures/paper/*.jpeg`** (3–8 KB, rất mờ) không được dùng trong báo cáo (chỉ nằm trong graphicspath) → không đưa lên slide.
- Template nhúng font K2D và Readex Pro. Khi render kiểm tra bằng LibreOffice sẽ dùng font thay thế nên tôi để dư chỗ ≈ 10%. PowerPoint trên máy bạn sẽ hiển thị đúng font nhúng.

---

## 2. Quy ước đối tượng và trình bày

- **Chart gốc PowerPoint (chỉnh được, có Excel nhúng):** slide 18, 22, 25, 28, 31. Thang log ở slide 25. Không có thanh sai số/đường xu hướng.
- **Bảng gốc:** slide 3, 7, 9, 14, 21, 23, 24, 26, 27, 30, 33 (tắt banding, header tô tay).
- **Sơ đồ vẽ lại bằng hình khối + mũi tên:** slide 2, 5, 6, 10, 11, 12, 13, 15 (kèm ô bit ở slide 9).
- **Ảnh:** slide 8, 19, 20, 29, 31, 32 (crop đúng tỉ lệ trước khi chèn).
- **Code:** slide 16, 17 (≤ 10 dòng, monospace, ghi file + dòng).
- **Chữ:** nội dung ≥ 18 pt, bảng 16–19 pt, chú thích ≥ 11–12 pt; tối đa ≈ 6 dòng/slide; công thức và ký hiệu dùng chỉ số trên/dưới thật (x₀, Cᵢ, 10⁻¹⁰, V_s…). Thuật ngữ tiếng Anh giữ nguyên (encryption, header, CBC, steganalysis…). Tiêu đề ≤ 2 dòng.
- **Ghi chú người nói:** mọi slide (2–3 câu văn nói, đọc số đúng).
- Cột 'Nội dung chính' dưới đây là **bản nháp** để duyệt ý; chữ trên slide sẽ ngắn hơn và đưa số liệu vào bảng/biểu đồ.

---

## 3. Dàn ý từng slide

### Phần 1 — Mở đầu: bài toán, bài báo, mục tiêu  (1'40")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 1 | Bìa | Khung lai mật mã – giấu tin cho truyền ảnh an toàn · (3DES, AES, Chaotic kết hợp giấu tin đa bit LSB) · CT204 – An toàn và Bảo mật thông tin · SV: Nguyễn Minh Trí, MSSV B2308398 · GVHD: ThS. Phan Bích Chung · Cần Thơ, 11/2026 | thongtin.tex; frontmatter/biachinh.tex | Title Slide (nền xanh, có logo) | 10 s |
| 2 | Truyền ảnh qua kênh không tin cậy | 3 thẻ: Chỉ mã hóa (bản mã như nhiễu, dễ gây chú ý) · Chỉ giấu tin (lộ nội dung khi bị phát hiện) · Khung lai hai lớp (mã hóa trước, nhúng sau). Dòng đầu: ảnh có thể bị nghe lén, chặn bắt, sửa đổi (MITM) | Mục 2.1 (tr.6); mục 1.5 (tr.5) | Title Only + 3 thẻ bo góc (hình khối) | 25 s |
| 3 | Mật mã và giấu tin bổ sung cho nhau | Bảng 3 hàng × 2 cột (Mật mã / Giấu tin): mục tiêu (che nội dung / che sự tồn tại) · khi bị phát hiện (nội dung vẫn an toàn nếu khóa an toàn / lộ nếu không mã hóa) · điểm yếu (thu hút chú ý / không tự bảo vệ nội dung) | Bảng 1.1 (tr.5), rút gọn | Title Only + bảng gốc | 20 s |
| 4 | Bài báo gốc và mục tiêu đề tài | Trái: Raut, Ugale, Chandwadkar – ICITSC 2025 (SCITEPRESS 2026, tr.175–182); cài đặt MATLAB R2024a; Linnaeus 5: 8000 ảnh 256×256, 5 lớp. Phải – 4 mục tiêu: tái hiện 3 lớp mã hóa + LSB đa bit (khôi phục chính xác từng bit) · làm rõ 10 điểm mù · đối chiếu Hình 4–5, Bảng 2 · đánh giá an toàn mở rộng · ứng dụng desktop | Bảng 2.1 (tr.6); mục 3.1 (tr.17) | Comparison (2 cột chữ) | 25 s |
| 5 | Mô hình đe dọa của hệ thống | 4 thẻ (kẻ tấn công → cách kiểm chứng): nghe lén kênh công khai (bản mã là nhiễu) · phân tích giấu tin χ² (slide 31) · biết bản rõ – KPA (slide 29) · chỉnh sửa ảnh stego: JPEG, nhiễu, đảo bit (slide 30). Mục tiêu bảo vệ: bí mật, vô hình, toàn vẹn | Tổng hợp từ mục 2.1, 1.4.4, 3.8.3–3.8.5 (báo cáo không có mục 'mô hình đe dọa' riêng) — CẦN XÁC NHẬN | Title Only + 4 thẻ | 20 s |

### Phần 2 — Cơ sở lý thuyết  (2'00")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 6 | Kiến trúc khung lai hai lớp | Sơ đồ khối vẽ lại: Ảnh bí mật (xám) → Mã hóa 3DES/AES/Chaotic [khóa K] → Giấu tin LSB 1–3 bit ← Ảnh phủ RGB 256×256 → ảnh stego → kênh công khai → Trích xuất + giải mã [khóa K] → Ảnh khôi phục | Hình 2.5 (tr.13), vẽ lại | Title Only + hình khối/mũi tên | 20 s |
| 7 | Ba lớp mã hóa được so sánh | Bảng 3 cột: 3DES-CBC (EDE, khối 64 bit, khóa 24 B + IV 8 B, đệm bội 8 B) · AES-128-CBC (khối 128 bit, khóa 16 B + IV 16 B, đệm bội 16 B) · Chaotic + PRNG (mã dòng, x₀ = 0.785398, r = 3.999, không đệm). Dòng công thức CBC: Cᵢ = E_K(Pᵢ ⊕ Cᵢ₋₁) | Bảng 2.2 (tr.14); mục 2.2.1.c (tr.8) | Title Only + bảng gốc + 1 dòng công thức (chỉ số dưới) | 25 s |
| 8 | Chaotic + PRNG masking | x_{n+1} = r·x_n·(1 − x_n), x₀ = 0.785398, r = 3.999 · chaosMask[n] = min(⌊256·x_{n+1}⌋, 255) · encBytes = S ⊕ chaosMask ⊕ eccMask · 'ECC' chỉ là PRNG seed cố định, không có phép toán đường cong elliptic. Dưới: Hình 2.3 (giản đồ rẽ nhánh + độ nhạy điều kiện đầu) | Mục 2.2.1.d–e (tr.9); Hình 2.3 (tr.9); Hình 2.6 (tr.14); code crypto/chaotic_cipher.py dòng 20–38 | Title Only + công thức (chỉ số) + ảnh logistic_map.png (1562×505) | 25 s |
| 9 | Giấu tin k-LSB và độ méo kỳ vọng | s = c − (c mod 2ᵏ) + m, ∣s − c∣ ≤ 2ᵏ − 1 · E[(s − c)²] = (L² − 1)/6, L = 2ᵏ → MSE 0.5 / 2.5 / 10.5 cho k = 1 / 2 / 3 · MSE 0.5 ⇒ PSNR ≈ 51.14 dB. Ví dụ bit: c = 154 → 155 (1-LSB), 157 (3-LSB) | Mục 2.2.1.f (tr.10); Hình 2.4 (tr.10) vẽ lại | Title Only + ô bit (hình khối) + bảng 3 hàng k / MSE kỳ vọng | 30 s |
| 10 | Bộ độ đo đánh giá | 3 thẻ: Chất lượng ảnh stego – MSE (chia H×W×3), PSNR, SSIM (cửa sổ Gauss 11×11, σ = 1.5) · An toàn bản mã – NPCR, UACI, entropy, tương quan; hai nhóm *_enc và *_stego · Tốc độ và phát hiện – EncTime, χ² cặp giá trị. Công thức PSNR = 10·log₁₀(255²/MSE) | Mục 2.2.2 (tr.10–12); BM-08, BM-09 (tr.20–21); code metrics/visual.py, metrics/security.py | Title Only + 3 thẻ | 20 s |

### Phần 3 — Thiết kế và hiện thực  (2'40")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 11 | Kiến trúc phân lớp của hệ thống | Sơ đồ 4 tầng vẽ lại: Trình diễn (app.py GUI 4 tab, ui/controller.py, run_single.py, run_benchmark.py) → pipeline.py (hide / reveal / run_pipeline) → Lõi: crypto/ (BaseCipher – Strategy: DES3, AES, Chaotic) · stego/lsb.py · metrics/ → config.py + default.yaml (mọi tham số) | Hình 3.1 (tr.19); code src/crypto/__init__.py (create_cipher), configs/default.yaml | Title Only + hình khối/mũi tên | 20 s |
| 12 | Luồng xử lý gửi – nhận | Sơ đồ vẽ lại: Ảnh bí mật → tobytes → cipher.encrypt (đo EncTime) → header 16 B + bản mã → lsb.embed (k-LSB) ← ảnh phủ → ảnh stego (.png) → lsb.extract (đọc header) → cipher.decrypt (gỡ đệm) → reshape → ảnh khôi phục (MSE = 0). Nhấn mạnh: phía nhận chỉ cần ảnh stego và khóa | Hình 3.2 (tr.19); code src/pipeline.py (hide, reveal, run_pipeline) | Title Only + hình khối/mũi tên | 20 s |
| 13 | Mười điểm mù của bài báo | 3 thẻ nổi bật: BM-01 (kích thước ảnh bí mật: 1-LSB hay 3-LSB?) · BM-06 (bên nhận biết k, kích thước, độ dài bằng cách nào?) · BM-08 (đo trên bản mã hay ảnh stego?). Chân slide: 7 điểm còn lại (thứ tự trải phẳng, khóa/IV, lượng tử hóa Logistic, chuẩn đệm, phóng to ảnh phủ, mẫu số MSE/SSIM, histogram/EncTime) ở Bảng 3.2 | Bảng 3.2 (tr.20); BM-01, 06, 08 (tr.21) | Title Only + 3 thẻ — slide lướt | 15 s |
| 14 | BM-01: một nghịch lý, hai kịch bản | Bảng 3 cột (Kịch bản A / B): mục đích (Hình 4–5 / Bảng 2) · ảnh bí mật (246×300 = 73 800 B / 156×156 = 24 336 B) · LSB (3-LSB, cover phóng 257×257 / 1-LSB) · số lượt (3 / 24 000). Lý do: bản mã AES 73 808 B > dung lượng 3-LSB 73 680 B ⇒ phải 3-LSB ⇒ MSE ≈ 10.5; Bảng 2 báo ≈ 0.5 (đặc trưng 1-LSB) | Bảng 3.5 (tr.31); BM-01 (tr.21) | Title Only + bảng gốc | 25 s |
| 15 | Header 16 byte: trích xuất mù | Sơ đồ byte vẽ lại: magic 'HCST' (4 B) · ver (1) · k (1) · H_s (2) · W_s (2) · ciphertext_len (4) · CRC-16 (2). Thanh dưới: header 1-LSB (128 giá trị kênh đầu) · bản mã k-LSB · phần còn lại không đổi. Kiểm tra theo thứ tự magic → CRC → version → k → kích thước → dung lượng; sai thì dừng, không giải mã ra rác | Hình 3.3 (tr.24); mục 3.4.4 (tr.23); code stego/lsb.py dòng 30 (HEADER_STRUCT), 56 (pack_header), 195 (extract) | Title Only + hình khối | 25 s |
| 16 | Sinh khóa tất định và mã hóa CBC | Đoạn code (4 dòng): derive_bytes – SHA-256(seed:nhãn) → PCG64 · Ý chính: mỗi vai trò một nhãn ('aes:key', 'aes:iv', '3des:key:0'…) · khóa 3DES suy biến (K₁ = K₂ hoặc K₂ = K₃) thì thử nhãn kế · đối tượng CBC tạo mới mỗi lần gọi · Lưu ý: chỉ để tái lập thực nghiệm, không phải quản lý khóa an toàn | Mục 3.4.1–3.4.2 (tr.22); code crypto/base.py dòng 45, 53–55; crypto/des3_cipher.py | Title Only + khung code (monospace) + 3 gạch đầu dòng | 20 s |
| 17 | Nhúng LSB vectơ hóa | Đoạn code _write_lsb (9 dòng) · k nhỏ nhất ∈ {1, 2, 3} thỏa 8·len ≤ (M − 128)·k; không đủ thì phóng to ảnh phủ bicubic, s = √((⌈8·len/3⌉ + 128)/(3HW)) · không có vòng lặp Python trên điểm ảnh · ví dụ coins 246×300 → ảnh phủ 257×257 | Mục 3.4.5 (tr.24); code stego/lsb.py dòng 93–101 (_write_lsb), 117–138 | Title Only + khung code + 3 gạch đầu dòng | 20 s |
| 18 | Công nghệ và kiểm thử | Trái: Python 3.12.8 · PyCryptodome 3.24.1 · NumPy 2.2.6 · Numba 0.68.1 · OpenCV · scikit-image · Tkinter · mọi tham số trong default.yaml. Phải: biểu đồ cột ngang số ca pytest (crypto 126, lsb 71, metrics 38, pipeline 40, ui_controller 72) = 347, tất cả đạt | Bảng 3.1 (tr.18); Bảng 3.3 (tr.29) | Title Only + CHART gốc (cột ngang) + 1 khối chữ | 15 s |

### Phần 4 — Thử nghiệm và đánh giá  (5'00")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 19 | Thiết lập thực nghiệm | Linnaeus 5: 8000 ảnh, 5 lớp (berry, bird, dog, flower, other), 256×256 · 24 000 lượt (8000 × 3 thuật toán) · Intel Core i3-1005G1 (2 nhân/4 luồng, AES-NI), 20 GB RAM, Windows 11 IoT Enterprise LTSC 2024 · ảnh minh họa linnaeus5_samples.png | Mục 3.7.1 (tr.30); Bảng 3.4; Hình 3.8 (tr.30) | Title Only + ảnh (1278×919) + 3 dòng — slide lướt | 15 s |
| 20 | Kịch bản A: bản mã như nhiễu, khôi phục chính xác | Ảnh fig5_comparison_grid.png (2160×1710). 3 chỉ số: cả 3 thuật toán khôi phục MSE = 0 · 3-LSB: MSE ≈ 10.43, PSNR ≈ 37.94 dB (khớp lý thuyết 10.5 × 99.3%) · entropy bản mã ≈ 7.9976 (histogram phẳng) | Bảng 3.6 (tr.33); Hình 3.10 (tr.33); results/single/single_metrics.csv | Title Only + ảnh + 3 thẻ số | 25 s |
| 21 | Chất lượng ảnh stego trên 8000 ảnh | Bảng: MSE / PSNR / SSIM của bài báo (BB) và tái hiện (TH) cho 3 thuật toán + hàng lý thuyết. Ví dụ AES: MSE 0.50001 vs 0.49577 · PSNR 51.1537 vs 51.1780 dB. Kết luận: lệch < 1% (PSNR ≈ 0.03 dB), do tỷ lệ lấp đầy ≈ 99.1% so với ≈ 100% của bài báo; SSIM TH thấp hơn 0.0016, chưa rõ nguyên nhân | Bảng 3.7 (tr.35); mục 3.7.3; results/benchmark_summary_table2.csv | Title Only + bảng gốc (7 cột) | 30 s |
| 22 | SSIM và entropy theo lớp ảnh phủ | 2 biểu đồ cột (AES): SSIM theo lớp (dog 0.99721, berry 0.99709, other 0.99684, bird 0.99664, flower 0.99653) · entropy stego (dog 7.54, flower 7.516, berry 7.511, other 7.401, bird 7.365). Lớp nhiều kết cấu che giấu tốt hơn nền phẳng (che lấp thị giác) | Hình 3.18 (tr.40); Latex/tools/out/summary.json | Title Only + 2 CHART gốc (cột) — slide lướt | 10 s |
| 23 | Độ an toàn thống kê của bản mã | Bảng (3DES / AES / Chaotic / BB-AES): NPCR_enc 99.65 / 99.58 / 99.56 / 99.62 · UACI_enc 30.33 / 30.35 / 30.51 / 30.82 · tương quan 0.0062 / −0.0015 / −0.0134 / −0.0041 · entropy bản mã 7.993 / 7.992 / 7.993 / – · entropy stego 7.466 / 7.466 / 7.466 / 7.048. Ý: NPCR ≈ 255/256 = 99.609%; UACI kỳ vọng với ảnh bí mật này là 30.41% (ngưỡng 33.46% chỉ cho 2 ảnh ngẫu nhiên); entropy 7.05 của BB gần entropy ảnh stego hơn bản mã (gợi ý đo trên ảnh stego) | Bảng 3.8 (tr.36); mục 3.7.4; results/benchmark_summary_table2.csv | Title Only + bảng gốc + 2 dòng kết luận | 30 s |
| 24 | Tương quan điểm ảnh kề và χ² tính đều | Bảng 4 hàng (ảnh bí mật, 3DES, AES, Chaotic) × (ngang, dọc, chéo, entropy, χ²): ảnh bí mật 0.926 / 0.941 / 0.887, χ² = 15 143.5 (không đều); bản mã ∣r∣ ≤ 0.012, entropy ≈ 7.99, χ² = 241.2 / 272.3 / 231.9 < 293.25 (đều) | Bảng 3.9 (tr.38); Latex/tools/out/experiments.json (cipher_statistics) | Title Only + bảng gốc — slide lướt | 10 s |
| 25 | Tốc độ mã hóa | Biểu đồ cột (thang log, µs) BB vs TH: 3DES 3552 / 1303.1 · AES 601 / 111.1 · Chaotic 36.2 / 31.3. Ý: thứ tự Chaotic < AES < 3DES được tái hiện; 3DES trên 246×300 = 3587.7 µs ≈ 3552 µs của BB (BB đo ảnh đầy đủ); Chaotic 36.2 µs chỉ khi cache mặt nạ — không cache, 246×300: 834.5 µs, chậm hơn AES (285.1 µs) | Bảng 3.10 (tr.38); Hình 3.16 (tr.39); summary.json (trung vị, P95) | Title Only + CHART gốc (cột nhóm, trục log) + 2 dòng | 30 s |
| 26 | Đối chiếu tổng hợp với Bảng 2 của bài báo | Bảng 6 hàng (độ đo → mức khớp): MSE, PSNR – rất sát · NPCR, tương quan – rất sát (≈ 0) · SSIM – sát (−0.0016, chưa rõ nguyên nhân) · UACI – sát (30.3–30.5 vs 30.8–31.0; giải thích bằng phân bố mức xám) · EncTime – đúng thứ tự (AES nhanh hơn 5.4× nhờ AES-NI) · entropy stego – khác (7.47 vs 7.05; cần cách đo của BB) | Bảng 3.11 (tr.41) | Title Only + bảng gốc | 25 s |
| 27 | Độ nhạy khóa | Bảng: 3DES đảo 1 bit K₁: NPCR 99.626 / UACI 33.385 / PSNR giải mã sai 8.61 dB · AES đảo 1 bit: 99.552 / 33.466 / 8.63 · Chaotic x₀ + 10⁻¹⁰: 99.310 / 32.708 / 8.72 · r + 10⁻¹⁰: 99.240 / 32.771 / 8.71 · ecc_seed 42 → 43: 99.643 / 33.390 / 8.72. Cả 3 đạt; Chaotic thấp hơn chút vì quỹ đạo Logistic chỉ tách sau ≈ 30 bước | Bảng 3.12 (tr.42); experiments.json (key_sensitivity) | Title Only + bảng gốc — slide lướt | 10 s |
| 28 | Phân tích vi sai đúng định nghĩa | Biểu đồ cột nhóm: NPCR (%) khi đổi 1 điểm ảnh ở đầu / giữa / cuối ảnh: 3DES 99.626 / 49.511 / 0.033 · AES 99.667 / 49.466 / 0.066 · Chaotic 0.0041 ở cả 3 vị trí. Ý: CBC chỉ khuếch tán về phía sau; Chaotic không khuếch tán (đổi 1 điểm ảnh chỉ đổi 1 byte bản mã); NPCR ≈ 99.6% trong BB không chứng minh chống vi sai | Bảng 3.13 (tr.42); experiments.json (plaintext_sensitivity) | Title Only + CHART gốc (cột nhóm, nhãn số) + 2 dòng | 30 s |
| 29 | Tấn công biết bản rõ lên Chaotic | Ảnh kpa_attack.png (1518×788). Ý: C_A ⊕ C_B = A ⊕ B lộ đường nét (tương quan 1.0) · khóa dòng = A ⊕ C_A ⇒ giải mã B chính xác 100% mà không cần x₀, r, seed · cùng phép tấn công với AES-CBC chỉ ra nhiễu (PSNR 7.84 dB, tương quan 0.005) | Mục 3.8.3 (tr.43); Hình 3.19 (tr.43); experiments.json (known_plaintext) | Title Only + ảnh + 3 dòng | 30 s |
| 30 | Chống chỉnh sửa ảnh stego | Bảng (kịch bản → 3DES/AES → Chaotic): sai khóa → phát hiện (lỗi đệm PKCS#7) → không phát hiện (ảnh nhiễu) · JPEG Q = 95, nhiễu Gauss σ = 2 → phát hiện ở header (sai magic) · đảo 1 bit header → CRC-16 · đảo 1% bit payload → CBC: BER 24.1% / 35.9%, phát hiện nhờ lỗi đệm; Chaotic: BER 1.0%, PSNR 24.9 dB, không phát hiện. Ý: LSB thay thế mong manh; CRC chỉ chống lỗi ngẫu nhiên; payload không được bảo vệ toàn vẹn | Bảng 3.14 (tr.44); Hình 3.20 (tr.45); experiments.json (tamper) | Title Only + bảng gốc + 1 dòng | 25 s |
| 31 | Bị phát hiện bởi phân tích giấu tin χ² | Trái: biểu đồ cột 2 giá trị (ảnh stego bị phát hiện 99.84%; ảnh phủ báo nhầm 4.58%). Phải: ảnh chi2_steganalysis.png (1110×535). Ý: ngưỡng p > 0.95; AES, 156×156, 1-LSB lấp ≈ 99%; PSNR cao nhưng không 'vô hình' trước đối thủ biết kiểm định cặp giá trị (Westfeld–Pfitzmann) | Mục 3.8.5 (tr.46); Hình 3.22 (tr.47); experiments.json (steganalysis) | Title Only + CHART gốc + ảnh | 30 s |

### Phần 5 — Demo trực tiếp  (2'30")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 32 | Demo ứng dụng desktop | Kịch bản ≈ 2'30": (1) Tab 1: ảnh phủ + coins 246×300, AES-128 → tự chọn 3-LSB, phóng 257×257, xem 4 ảnh + histogram (30 s) · (2) Tab 2: mở ảnh stego → header + CRC; thử 'sai khóa' (lỗi PKCS#7) và 'đảo 1 bit header' (CRC mismatch) (60 s) · (3) Tab 3: so sánh 3 thuật toán cùng cặp ảnh (30 s) · (4) Tab 4: dashboard 8000 ảnh (30 s). Slide: 4 ảnh crop theo tab làm nền cho demo/dự phòng | Mục 3.5 (tr.25–29); Hình 3.4–3.7; chạy SOURCES\dist\CT204_CryptoStego\CT204_CryptoStego.exe hoặc python app.py | Title Only + 4 ảnh crop (2×2) + nhãn bước | 150 s |

### Phần 6 — Hạn chế, kết luận  (1'10")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 33 | Hạn chế đã kiểm chứng và hướng cải tiến | Bảng 5 hàng (hạn chế → khắc phục): Chaotic dùng lại dòng khóa, không khuếch tán → nonce + khóa bí mật / ChaCha20 · IV cố định → IV ngẫu nhiên lưu header · không xác thực bản mã → AES-GCM, header làm AAD · khóa từ seed/SHA-256 → Argon2/PBKDF2 · LSB thay thế bị χ² phát hiện, không bền → LSB matching, hoán vị theo khóa, giấu thích nghi, DCT/DWT. Chân slide: cải tiến mới ở mức phân tích, chưa cài đặt | Bảng 3.15 (tr.48); mục 4.2–4.3 (tr.50) | Title Only + bảng gốc | 30 s |
| 34 | Kết luận | 5 ý: tái hiện đầy đủ khung (3 thuật toán + LSB 1–3 bit), 24 000 lượt khôi phục chính xác 100%, 347 ca kiểm thử đạt · khớp Bảng 2: MSE 0.4956, PSNR 51.18 dB, NPCR ≈ 99.6% · giải thích số liệu bất thường (UACI 30.41%, entropy bản mã 7.99) · Chaotic bị KPA phá hoàn toàn, LSB bị χ² phát hiện 99.84% · AES-128 là phương án cân bằng nhất | Mục 4.1 (tr.49) | Title and Content with logo | 30 s |
| 35 | Cảm ơn | CÁM ƠN / Thank you · Xin cảm ơn thầy/cô đã lắng nghe — Hỏi đáp | Slide mẫu 'Title Blue Background' của template (giữ lại) | Title Blue Background | 10 s |

**Tổng: 35 slide · 15'00"** (khớp 15 phút). Phân bổ: Phần 1 = slide 1–5 (1'40"); Phần 2 = slide 6–10 (2'00"); Phần 3 = slide 11–18 (2'40"); Phần 4 = slide 19–31 (5'00"); Phần 5 = slide 32–32 (2'30"); Phần 6 = slide 33–35 (1'10").

---

## 4. Gợi ý rút gọn

**Bản 28 slide** (bỏ slide 3, 10, 13, 18, 22, 24, 27; tiết kiệm 1'40", còn 13'20"): slide 3 gộp vào lời nói ở slide 2; slide 10 (bộ độ đo) nói miệng khi vào slide 21; slide 13 gộp vào 14; slide 18 (công nghệ/kiểm thử) chuyển 1 câu sang slide 34; slide 22, 24, 27 là các slide 'lướt' (≤ 10 s), có thể bỏ hoặc để dự phòng cho phần hỏi đáp.

**Slide 'lướt' (≤ 15 s) đã đánh dấu:** 13, 18, 19, 22, 24, 27. Nếu bị cắt giờ, giữ nguyên các slide kết quả quan trọng nhất: 20, 21, 25, 28, 29, 31 và demo.

---

## 5. Bước tiếp theo

Dừng ở bước duyệt dàn ý. Chưa dựng slide. Khi bạn nói **'tiến hành'** (kèm chỉnh sửa nếu có), tôi dựng `.pptx` bằng python-pptx trên template, kiểm tra (validate, render từng slide, đối chiếu số liệu với bảng gốc) rồi lưu vào `04_SLIDE_HOAN_CHINH`.
```

### Reports/My_reports/Slide/QUY_TRINH.txt

- **Vị trí:** `Reports/My_reports/Slide/QUY_TRINH.txt`  |  **Ngôn ngữ:** text  |  **Dòng:** 28  |  **File 40/88**

```text
QUY TRINH LAM SLIDE BAO CAO DO AN CT204 - AN TOAN VA BAO MAT THONG TIN
Thu muc nay: ...\Project\Reports\My_reports\Slide

CAU TRUC
  01_NOI_DUNG\          (co san, khong dung trong quy trinh nay; bao cao LaTeX nam o thu muc Latex)
  02_DAN_Y\             dan_y_slide.md  (dan y de duyet)
  03_TEMPLATE\          CTU_PowerPoint_Template.pptx
  04_SLIDE_HOAN_CHINH\  file .pptx cuoi
  QUY_TRINH.txt         file nay

NGUON (chi doc, khong sua)
  Bao cao LaTeX : ...\My_reports\Latex\main.tex (PDF cung thu muc de doi chieu)
  Ma nguon      : ...\Project\SOURCES
  Khong chep ban LaTeX vao thu muc Slide.

5 BUOC
  1. Doc bao cao + ma nguon, liet ke muc "Can kiem tra"        [xong]
  2. Viet dan y vao 02_DAN_Y\dan_y_slide.md                     [xong - 35 slide, 15'00"]
  3. DUNG, bao nguoi dung duyet. Chua dung slide khi chua noi "tien hanh"   [dang cho duyet]
  4. Dung .pptx bang python-pptx tren template (chart/bang goc, so do ve lai
     bang hinh khoi, ky hieu chi so tren/duoi, ghi chu nguoi noi moi slide)
  5. Kiem tra: validate, render xem tung slide, doi chieu so lieu voi bang goc;
     luu vao 04_SLIDE_HOAN_CHINH va bao ngan

QUY UOC
  Noi tieng Viet, giu nguyen thuat ngu tieng Anh chuyen nganh.
  Chu noi dung >= 18pt, toi da ~6 dong/slide, moi slide mot thong diep.
  Cho nao khong chac thi ghi ro va hoi, khong tu bia so lieu hay mo ta.
```

### SOURCES/.gitignore

- **Vị trí:** `SOURCES/.gitignore`  |  **Ngôn ngữ:** gitignore  |  **Dòng:** 24  |  **File 41/88**

```gitignore
# Python
__pycache__/
*.py[cod]
.venv/
.pytest_cache/
.ipynb_checkpoints/

# Dataset (Linnaeus 5, ~8,000 images) — download locally, never commit
data/linnaeus5/*
!data/linnaeus5/.gitkeep

# Generated outputs — ignore ad-hoc runs, but track official CSVs & single demo for GitHub/Colab notebook
results/*
!results/.gitkeep
!results/benchmark_results.csv
!results/benchmark_summary_table2.csv
!results/single/
results/single/*
!results/single/*.csv
!results/single/*.png

# PyInstaller build outputs
build/
dist/
```

### SOURCES/.python-version

- **Vị trí:** `SOURCES/.python-version`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 1  |  **File 42/88**

```
3.12.8
```

### SOURCES/app.py

- **Vị trí:** `SOURCES/app.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 34  |  **File 43/88**

```python
"""CT204 Hybrid Crypto-Steganography — offline Tkinter desktop app (Phase 6A).

Run from ``SOURCES/``:
    .\\.venv\\Scripts\\python.exe app.py            # open the window
    .\\.venv\\Scripts\\python.exe app.py --smoke    # build all tabs, then exit (startup check)
"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

# Must run BEFORE importing src.* (src.crypto compiles @numba.njit(cache=True) at import/use):
# inside a PyInstaller bundle the source folder is read-only/temporary, so point Numba's
# cache to the OS temp folder.
if getattr(sys, "frozen", False):
    _cache_dir = Path(tempfile.gettempdir()) / "ct204_hybrid_crypto_stego_cache"
    _cache_dir.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("NUMBA_CACHE_DIR", str(_cache_dir))
else:
    # Allow `python app.py` from any working directory: make SOURCES/ importable.
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from src.ui import launch_app  # noqa: E402  (import after the environment setup above)


def main(argv: list[str] | None = None) -> int:
    return launch_app(argv)


if __name__ == "__main__":
    raise SystemExit(main())
```

### SOURCES/configs/default.yaml

- **Vị trí:** `SOURCES/configs/default.yaml`  |  **Ngôn ngữ:** yaml  |  **Dòng:** 35  |  **File 44/88**

```yaml
# Default configuration — single source of truth for all algorithm parameters.
# Paths are relative to SOURCES/ (resolved by src.config.load_config).

paths:
  data_dir: data/linnaeus5        # Linnaeus 5: {train,test}/{berry,bird,dog,flower,other}/*.jpg
  sample_dir: data/sample         # small cover/secret pair for run_single and tests
  results_dir: results

crypto:
  key_seed: 2025                  # deterministic key/IV generation (reproducible runs)
  des3:                           # 3DES-192, CBC, EDE, PKCS7 (paper §4.1)
    key_bytes: 24
    iv_bytes: 8
  aes:                            # AES-128, CBC, PKCS7 (paper §4.2)
    key_bytes: 16
    iv_bytes: 16
  chaotic:                        # Logistic map + simulated ECC mask (paper §4.3)
    x0: 0.785398
    r: 3.999
    ecc_seed: 42

stego:
  cover_size: [256, 256]          # H, W of RGB cover
  max_lsb: 3                      # paper: 1–3 LSBs per colour channel
  header_lsb: 1                   # header always at 1 LSB so it is readable before num_lsb is known
  scale_up_interpolation: cubic   # used when payload exceeds max_lsb capacity

secret:
  path: data/sample/secret.png    # grayscale secret (paper: coins image)
  resize: null                    # [H, W] to resize the secret, or null to keep original size

benchmark:
  ciphers: [3des, aes, chaotic]
  splits: [train, test]
  csv_name: benchmark_results.csv
```

### SOURCES/data/linnaeus5/.gitkeep

- **Vị trí:** `SOURCES/data/linnaeus5/.gitkeep`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 0  |  **File 45/88**

```

```

### SOURCES/data/sample/.gitkeep

- **Vị trí:** `SOURCES/data/sample/.gitkeep`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 0  |  **File 46/88**

```

```

### SOURCES/packaging/ct204_app.spec

- **Vị trí:** `SOURCES/packaging/ct204_app.spec`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 76  |  **File 47/88**

```
# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

# SPECPATH là thư mục SOURCES/packaging -> parent là SOURCES/
ROOT = Path(SPECPATH).resolve().parent

# 1. Chọn đúng tài nguyên cần nhúng (không nhúng 8.000 ảnh gốc Linnaeus 5)
datas = [
    (str(ROOT / "configs" / "default.yaml"), "configs"),
    (str(ROOT / "data" / "sample" / "cover.jpg"), "data/sample"),
]

optional_files = [
    (ROOT / "data" / "sample" / "secret.png", "data/sample"),
    (ROOT / "results" / "benchmark_summary_table2.csv", "results"),
    (ROOT / "results" / "benchmark_results.csv", "results"),
]
for src_path, dest_dir in optional_files:
    if src_path.is_file():
        datas.append((str(src_path), dest_dir))

single_dir = ROOT / "results" / "single"
if single_dir.is_dir():
    for f in single_dir.iterdir():
        if f.suffix.lower() in {".png", ".csv"}:
            datas.append((str(f), "results/single"))

datas += collect_data_files("skimage", includes=["data/*"])

# 2. Thu thập các module động của PyCryptodome & Numba
hiddenimports = (
    collect_submodules("Crypto")
    + collect_submodules("numba")
    + collect_submodules("llvmlite")
)

a = Analysis(
    [str(ROOT / "app.py")],
    pathex=[str(ROOT)],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["pytest", "_pytest", "IPython", "jupyter", "notebook"],
    noarchive=False,
    # Giữ kèm file .py cho package src để @numba.njit(cache=True) hoạt động mượt
    module_collection_mode={"src": "pyz+py"},
)

pyz = PYZ(a.pure)

# 3. Cấu hình chế độ THƯ MỤC ĐỘC LẬP (onedir): exclude_binaries=True + COLLECT
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="CT204_CryptoStego",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,  # Ẩn cửa sổ dòng lệnh đen phía sau giao diện
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="CT204_CryptoStego",
)
```

### SOURCES/pytest.ini

- **Vị trí:** `SOURCES/pytest.ini`  |  **Ngôn ngữ:** ini  |  **Dòng:** 4  |  **File 48/88**

```ini
[pytest]
pythonpath = .
testpaths = tests
addopts = -ra
```

### SOURCES/README.md

- **Vị trí:** `SOURCES/README.md`  |  **Ngôn ngữ:** markdown  |  **Dòng:** 152  |  **File 49/88**

````markdown
# SOURCES – Mã nguồn Python

Đây là mã nguồn của đồ án CT204. Phần tổng quan và kết quả nằm ở [README gốc](../README.md).

Mọi lệnh dưới đây chạy **trong thư mục `SOURCES/`** bằng các tệp thực thi của `.venv` (Python 3.12, xem `.python-version`).

## Cài đặt

```powershell
py -3.12 -m venv .venv
```
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Các thư viện chính:
- `pycryptodome` (3DES, AES);
- `numpy`, `numba` (ánh xạ logistic biên dịch JIT);
- `opencv-python`, `scikit-image`, `scipy`;
- `pandas`, `matplotlib`, `PyYAML`, `Pillow`, `tqdm`, `pytest`.

## Kiến trúc

```text
secret (H×W uint8) → bytes → BaseCipher.encrypt → ciphertext
  → lsb.embed(cover, header + ciphertext) → stego (.png)
  → lsb.extract(stego) → header + ciphertext → BaseCipher.decrypt → reshape(H, W) → recovered
metrics: visual (cover ↔ stego) · security (secret ↔ encrypted, và trên stego)
```

| Đường dẫn | Vai trò |
|---|---|
| `configs/default.yaml` | Nguồn tham số duy nhất: seed khóa, `x0`, `r`, `ecc_seed`, kích thước khóa/IV, `max_lsb`, đường dẫn. Đọc qua `src.config.load_config()` |
| `src/crypto/base.py` | Lớp trừu tượng `BaseCipher` (`encrypt`/`decrypt`) và `derive_bytes(seed, length, label)`. Hàm này sinh khóa/IV tất định có tách miền theo `SHA-256(f"{seed}:{label}")` |
| `src/crypto/des3_cipher.py` | 3DES-192, CBC, EDE, PKCS#7 (khóa 24 B, IV 8 B, dùng `DES3.adjust_key_parity`) |
| `src/crypto/aes_cipher.py` | AES-128, CBC, PKCS#7 (khóa 16 B, IV 16 B) |
| `src/crypto/chaotic_cipher.py` | `enc = S ⊕ chaos_mask ⊕ ecc_mask`. `chaos_mask[n] = clip(floor(x·256), 0, 255)` với ánh xạ logistic chạy bằng `@numba.njit`. `ecc_mask = default_rng(ecc_seed)`. Mã hóa và giải mã là cùng một phép XOR |
| `src/stego/lsb.py` | `embed` / `extract` LSB đa bit, vector hóa bằng `np.unpackbits`/`packbits`, tự chọn `num_lsb` và phóng to ảnh phủ khi cần |
| `src/pipeline.py` | `hide`, `reveal`, `run_pipeline`, `run_from_config`; đọc/ghi ảnh (`save_stego_png` chỉ cho phép PNG) |
| `src/metrics/visual.py` | MSE, PSNR, SSIM (Gaussian σ = 1,5 kiểu MATLAB) |
| `src/metrics/security.py` | `measure_enc_time`, NPCR, UACI, entropy, hệ số tương quan, tương quan điểm ảnh kề nhau, `compute_dual_security_metrics` |
| `src/ui/` | Ứng dụng Tkinter: `controller.py` không phụ thuộc Tk nên kiểm thử được; còn có `app_window.py`, `tabs/`, `widgets.py`, `worker.py` (luồng nền), `plots.py`, `theme.py` |
| `scripts/run_single.py` | Chạy một cặp ảnh qua 3 thuật toán, xuất ảnh và histogram (Hình 4–5 của bài báo) |
| `scripts/run_benchmark.py` | Chạy hàng loạt trên Linnaeus 5, xuất CSV (Bảng 2 của bài báo) |
| `notebooks/visualize_results.ipynb` | Phân tích và vẽ biểu đồ từ CSV benchmark |
| `packaging/ct204_app.spec` | Cấu hình PyInstaller (chế độ onedir) |

### Header giấu tin (16 byte, luôn nhúng ở 1 LSB)

| Trường | Kiểu | Ý nghĩa |
|---|---|---|
| magic | 4 B | `HCST` |
| version | 1 B | `1` |
| num_lsb | 1 B | 1–3 |
| H, W | 2 B + 2 B | kích thước ảnh bí mật |
| ciphertext_len | 4 B | độ dài bản mã |
| crc | 2 B | 16 bit thấp của CRC32 trên 14 byte đầu |

Định dạng `struct` là `">4sBBHHIH"`. Bản mã được nhúng ngay sau header với `num_lsb` bit trên mỗi kênh màu, nên khi trích xuất chỉ cần ảnh stego và bộ giải mã.

## Dòng lệnh

### `scripts.run_single`

```powershell
.\.venv\Scripts\python.exe -m scripts.run_single
```

| Tùy chọn | Ý nghĩa |
|---|---|
| `--config PATH` | Tệp YAML khác thay cho `configs/default.yaml` |
| `--cover PATH` / `--secret PATH` | Thay ảnh phủ RGB / ảnh bí mật xám |
| `--secret-size H W` | Resize ảnh bí mật (ví dụ `156 156` để dùng đúng 1-LSB như Bảng 2) |
| `--out-dir PATH` | Thư mục kết quả (mặc định `results/single`) |
| `--cache-chaotic-mask` | Sinh sẵn mặt nạ chaotic trước khi đo thời gian |
| `--quiet` | Không in bảng tóm tắt |

Mặc định chương trình dùng `data/sample/cover.jpg` và ảnh *coins* 246×300. Kết quả là 3 thuật toán đều dùng 3-LSB, ảnh phủ được phóng lên 257×257, và tất cả đều khôi phục chính xác.

### `scripts.run_benchmark`

```powershell
.\.venv\Scripts\python.exe -m scripts.run_benchmark --secret-size 156 156 --cache-chaotic-mask
```

| Tùy chọn | Ý nghĩa |
|---|---|
| `--data-dir PATH` | Thư mục gốc Linnaeus 5 (mặc định `data/linnaeus5`) |
| `--secret PATH`, `--secret-size H W` | Ảnh bí mật và kích thước |
| `--limit N` | Chỉ chạy N ảnh phủ đầu tiên, dùng để thử nhanh |
| `--vary-key-per-image` | Mỗi ảnh dùng một khóa/IV/seed riêng (seed + chỉ số ảnh) |
| `--cache-chaotic-mask` | Không tính thời gian sinh mặt nạ vào EncTime của Chaotic |
| `--out-dir PATH`, `--csv-name NAME` | Nơi lưu và tên CSV chi tiết |
| `--config PATH`, `--quiet` | Như trên |

Chương trình xuất hai tệp:
- `results/benchmark_results.csv`: mỗi dòng là một cặp ảnh × thuật toán;
- `results/benchmark_summary_table2.csv`: giá trị trung bình và độ lệch chuẩn theo từng thuật toán.

Ví dụ chạy thử 50 ảnh:

```powershell
.\.venv\Scripts\python.exe -m scripts.run_benchmark --limit 50 --secret-size 156 156
```

### Ứng dụng desktop

```powershell
.\.venv\Scripts\python.exe app.py
```
```powershell
.\.venv\Scripts\python.exe app.py --smoke
```

`--smoke` dựng đủ 4 tab rồi tự thoát, dùng để kiểm tra khởi động.

### Đóng gói `.exe`

```powershell
.\.venv\Scripts\python.exe -m pip install pyinstaller
```
```powershell
.\.venv\Scripts\pyinstaller.exe packaging\ct204_app.spec
```

Kết quả nằm ở `dist/CT204_CryptoStego/CT204_CryptoStego.exe`. Bản đóng gói có kèm cấu hình, ảnh mẫu và CSV kết quả, nhưng không kèm 8.000 ảnh Linnaeus 5. Cache Numba được đặt trong thư mục tạm của hệ điều hành.

## Kiểm thử

```powershell
.\.venv\Scripts\pytest.exe -q
```
```powershell
.\.venv\Scripts\pytest.exe tests/test_crypto.py -q
```

| Tệp | Nội dung |
|---|---|
| `tests/test_crypto.py` | Mã hóa rồi giải mã khôi phục đúng, kích thước khóa/IV, padding, tính tất định |
| `tests/test_lsb.py` | Nhúng/trích xuất, header và CRC, chọn `num_lsb`, phóng to ảnh phủ |
| `tests/test_metrics.py` | Các công thức MSE/PSNR/SSIM/NPCR/UACI/entropy/tương quan |
| `tests/test_pipeline.py` | Đầu cuối: ảnh khôi phục trùng khớp, MSE = 0 |
| `tests/test_ui_controller.py` | Controller của UI: chế độ khóa, Tamper Lab, so sánh, dashboard |

Tổng cộng có 347 bài kiểm thử, chạy mất khoảng 40 giây.

## Lưu ý

- **Không hard-code tham số.** Mọi giá trị đều lấy từ `configs/default.yaml`.
- **Khóa sinh tất định từ `crypto.key_seed`** nên các lần chạy cho kết quả lặp lại được. Khóa không bao giờ được lưu trong ảnh stego.
- **Đo EncTime chỉ tính `cipher.encrypt`**, dùng `time.perf_counter()`. Thuật toán Chaotic được chạy khởi động một lần trước để loại thời gian biên dịch JIT.
- **Bỏ qua khi commit:** `data/linnaeus5/` và các kết quả chạy tùy ý được bỏ qua qua `SOURCES/.gitignore`. Chỉ hai CSV chính thức và `results/single/` được commit.
````

### SOURCES/requirements.txt

- **Vị trí:** `SOURCES/requirements.txt`  |  **Ngôn ngữ:** text  |  **Dòng:** 23  |  **File 50/88**

```text
# Cryptography
pycryptodome>=3.20.0,<4.0.0

# Core Array & Image Processing
numpy>=2.0.0,<2.3.0
opencv-python>=4.10.0.84,<5.0.0
scikit-image>=0.24.0,<1.0.0
scipy>=1.14.0,<2.0.0

# JIT Acceleration (Chaotic Map)
numba>=0.61.0,<1.0.0

# Data, Config & Visualization
pandas>=2.2.2,<3.0.0
matplotlib>=3.9.0,<4.0.0
PyYAML>=6.0.1,<7.0.0

# Desktop UI (Phase 6A): tkinter/ttk ship with Python; Pillow renders images (ImageTk)
Pillow>=10.3.0,<14.0.0
tqdm>=4.66.4,<5.0.0

# Testing
pytest>=8.2.0,<9.0.0
```

### SOURCES/results/.gitkeep

- **Vị trí:** `SOURCES/results/.gitkeep`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 0  |  **File 51/88**

```

```

### SOURCES/results/benchmark_summary_table2.csv

- **Vị trí:** `SOURCES/results/benchmark_summary_table2.csv`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 4  |  **File 52/88**

```
cipher,n_images,exact_recovery_rate,avg_mse,avg_psnr,avg_ssim,avg_enc_time_s,avg_npcr_enc,avg_uaci_enc,avg_corr_enc,avg_entropy_stego,avg_entropy_enc,avg_npcr_stego,avg_uaci_stego,avg_corr_stego,std_mse,std_psnr,std_ssim,std_enc_time_s
3des,8000,1.0,0.49560249074300133,51.179480000993095,0.9968605619625808,0.0013031055745013874,99.65483234714003,30.32533098709569,0.006174365725314,7.466332479091997,7.992845396210414,49.56024907430013,0.1943539179384319,0.9998945042962079,0.001125342258812095,0.009861238067732737,0.0018928877404503948,0.0006529095541508316
aes,8000,1.0,0.4957732404073079,51.177983925268784,0.9968600947869393,0.00011105138756829547,99.5767587113741,30.348277706874978,-0.0014482026898414294,7.4663327720238835,7.991892331246761,49.57732404073079,0.19442087859110113,0.999894472715741,0.001122642176180369,0.009834452607631914,0.0019000705242286193,8.81552740025416e-05
chaotic,8000,1.0,0.4954386266072591,51.18091587778133,0.9968596310719224,3.130217578291195e-05,99.5562130177515,30.512417656082807,-0.013358962569231934,7.46633539141385,7.993182393818888,49.54386266072591,0.1942896574930428,0.9998945303440196,0.0011100317852992911,0.00973018163351573,0.0019003567078307105,1.1531216157690885e-05
```

### SOURCES/results/single/single_metrics.csv

- **Vị trí:** `SOURCES/results/single/single_metrics.csv`  |  **Ngôn ngữ:** unknown  |  **Dòng:** 4  |  **File 53/88**

```
cipher,secret_h,secret_w,cover_used_h,cover_used_w,num_lsb,was_scaled_up,exact_recovery,mse,psnr,ssim,enc_time_s,npcr_enc,uaci_enc,corr_enc,entropy_enc,npcr_stego,uaci_stego,corr_stego,entropy_stego
3des,246,300,257,257,3,True,True,10.448192503545348,37.94039195170323,0.9715631438376519,0.0035877000191248953,99.6219512195122,30.584319039268827,0.0010177336077065308,7.997600952303017,86.86631642164654,1.0230907000417695,0.9983850998498904,7.780477493440998
aes,246,300,257,257,3,True,True,10.42562340080849,37.949783277797614,0.9715118052348561,0.0002850999590009451,99.55962059620596,30.48596099686487,0.005890596136708063,7.997510761878061,86.80625999888971,1.0217923967519855,0.9983885899468851,7.780664794857765
chaotic,246,300,257,257,3,True,True,10.468071684153683,37.932136728911075,0.9714026617119863,0.0008345000096596777,99.6178861788618,30.57045007704979,-0.00030662294530085094,7.997270703707943,86.86883980075399,1.0243236923428902,0.9983815483864532,7.780746539782872
```

### SOURCES/scripts/__init__.py

- **Vị trí:** `SOURCES/scripts/__init__.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 0  |  **File 54/88**

```python

```

### SOURCES/scripts/run_benchmark.py

- **Vị trí:** `SOURCES/scripts/run_benchmark.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 242  |  **File 55/88**

```python
"""Batch benchmark over the Linnaeus 5 dataset (8,000 images x 3 ciphers) reproducing Table 2.

Usage (from ``SOURCES/``):
    .\\.venv\\Scripts\\python.exe -m scripts.run_benchmark --limit 10 --secret-size 156 156
    .\\.venv\\Scripts\\python.exe -m scripts.run_benchmark --secret-size 156 156
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import pandas as pd
from tqdm import tqdm

from src.config import load_config
from src.crypto import BaseCipher, create_cipher
from src.pipeline import ensure_secret_gray, read_rgb, run_pipeline

_IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png"}


def discover_dataset_images(data_dir: Path, splits: list[str]) -> list[tuple[str, str, Path]]:
    """Return deterministically sorted ``(split, class_name, image_path)`` entries."""
    entries: list[tuple[str, str, Path]] = []
    for split in splits:
        split_dir = data_dir / split
        if not split_dir.is_dir():
            continue
        for class_dir in sorted(p for p in split_dir.iterdir() if p.is_dir()):
            files = sorted(
                (
                    f
                    for f in class_dir.iterdir()
                    if f.is_file() and f.suffix.lower() in _IMAGE_SUFFIXES
                ),
                key=lambda f: f.name,
            )
            for img_path in files:
                entries.append((split, class_dir.name, img_path))
    if not entries:
        raise FileNotFoundError(
            f"no dataset images found in {data_dir} for splits={splits}"
        )
    return entries


def summary_csv_name(csv_name: str) -> str:
    """``benchmark_results.csv`` -> ``benchmark_summary_table2.csv`` (spec §3.3.3)."""
    stem = Path(csv_name).stem
    stem = stem[: -len("_results")] if stem.endswith("_results") else stem
    return f"{stem}_summary_table2.csv"


def build_summary_dataframe(df: pd.DataFrame, cipher_order: list[str]) -> pd.DataFrame:
    """Aggregate per-cipher averages and standard deviations aligned with Paper Table 2."""
    summary_rows: list[dict[str, Any]] = []
    for cipher_name in cipher_order:
        sub = df[df["cipher"] == cipher_name]
        if sub.empty:
            continue
        summary_rows.append(
            {
                "cipher": cipher_name,
                "n_images": int(len(sub)),
                "exact_recovery_rate": float(sub["exact_recovery"].mean()),
                "avg_mse": float(sub["mse"].mean()),
                "avg_psnr": float(sub["psnr"].mean()),
                "avg_ssim": float(sub["ssim"].mean()),
                "avg_enc_time_s": float(sub["enc_time_s"].mean()),
                "avg_npcr_enc": float(sub["npcr_enc"].mean()),
                "avg_uaci_enc": float(sub["uaci_enc"].mean()),
                "avg_corr_enc": float(sub["corr_enc"].mean()),
                "avg_entropy_stego": float(sub["entropy_stego"].mean()),
                "avg_entropy_enc": float(sub["entropy_enc"].mean()),
                "avg_npcr_stego": float(sub["npcr_stego"].mean()),
                "avg_uaci_stego": float(sub["uaci_stego"].mean()),
                "avg_corr_stego": float(sub["corr_stego"].mean()),
                "std_mse": float(sub["mse"].std(ddof=0)),
                "std_psnr": float(sub["psnr"].std(ddof=0)),
                "std_ssim": float(sub["ssim"].std(ddof=0)),
                "std_enc_time_s": float(sub["enc_time_s"].std(ddof=0)),
            }
        )
    return pd.DataFrame(summary_rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run Linnaeus 5 batch benchmark across 3DES, AES, and Chaotic ciphers."
    )
    parser.add_argument("--config", type=Path, default=None, help="Path to YAML config file.")
    parser.add_argument("--data-dir", type=Path, default=None, help="Override Linnaeus 5 root directory.")
    parser.add_argument("--secret", type=Path, default=None, help="Override grayscale secret path.")
    parser.add_argument(
        "--secret-size",
        type=int,
        nargs=2,
        metavar=("H", "W"),
        default=None,
        help="Resize secret image to (H, W), e.g. --secret-size 156 156 for Table 2 1-LSB setup.",
    )
    parser.add_argument("--out-dir", type=Path, default=None, help="Override results output directory.")
    parser.add_argument("--csv-name", type=str, default=None, help="Override detailed CSV filename.")
    parser.add_argument("--limit", type=int, default=None, help="Process only the first N cover images.")
    parser.add_argument(
        "--vary-key-per-image",
        action="store_true",
        help="Derive a fresh deterministic key/IV/seed per image via seed_offset=image_index (BM-03).",
    )
    parser.add_argument(
        "--cache-chaotic-mask",
        action="store_true",
        help="Pre-cache chaotic+ECC keystream mask before timing (BM-10).",
    )
    parser.add_argument("--quiet", action="store_true", help="Disable tqdm progress bar and stdout summary.")
    return parser


def main(argv: list[str] | None = None) -> tuple[Path, Path]:
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)
    stego_cfg = cfg["stego"]
    bench_cfg = cfg["benchmark"]

    data_dir = Path(args.data_dir) if args.data_dir is not None else Path(cfg["paths"]["data_dir"])
    out_dir = Path(args.out_dir) if args.out_dir is not None else Path(cfg["paths"]["results_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)

    secret_path = Path(args.secret) if args.secret is not None else Path(cfg["secret"]["path"])
    cfg_resize = cfg["secret"].get("resize")
    secret_size = (
        (int(args.secret_size[0]), int(args.secret_size[1]))
        if args.secret_size is not None
        else (tuple(cfg_resize) if cfg_resize else None)
    )
    secret_gray = ensure_secret_gray(secret_path, secret_size)

    cover_size = tuple(stego_cfg["cover_size"])
    max_lsb = int(stego_cfg["max_lsb"])
    interpolation = str(stego_cfg.get("scale_up_interpolation", "cubic"))
    cipher_names: list[str] = [str(c) for c in bench_cfg["ciphers"]]
    splits: list[str] = [str(s) for s in bench_cfg["splits"]]

    entries = discover_dataset_images(data_dir, splits)
    if args.limit is not None:
        if args.limit <= 0:
            raise ValueError(f"--limit must be positive, got {args.limit}")
        entries = entries[: args.limit]

    # Warm up all ciphers once up front so Numba JIT compile cost is excluded (BM-10).
    static_ciphers: dict[str, BaseCipher] = {}
    for name in cipher_names:
        c = create_cipher(name, cfg, cache_chaotic_mask=args.cache_chaotic_mask)
        c.warmup()
        if args.cache_chaotic_mask and c.name == "chaotic":
            c.encrypt(b"\x00" * secret_gray.size)
        static_ciphers[name] = c

    rows: list[dict[str, Any]] = []
    iterator = tqdm(entries, desc="Linnaeus-5 Benchmark", disable=args.quiet)
    for img_idx, (split, class_name, img_path) in enumerate(iterator):
        cover_rgb = read_rgb(img_path, size=cover_size)
        for name in cipher_names:
            if args.vary_key_per_image:
                cipher = create_cipher(
                    name,
                    cfg,
                    seed_offset=img_idx,
                    cache_chaotic_mask=args.cache_chaotic_mask,
                )
                if args.cache_chaotic_mask and cipher.name == "chaotic":
                    cipher.encrypt(b"\x00" * secret_gray.size)
            else:
                cipher = static_ciphers[name]

            res = run_pipeline(
                secret_gray,
                cover_rgb,
                cipher,
                max_lsb=max_lsb,
                interpolation=interpolation,
                stego_path=None,
                compute_metrics=True,
                warmup=False,
            )
            if not res.is_exact:
                raise RuntimeError(
                    f"lossless recovery failed on image {img_path} with cipher {cipher.name}"
                )

            row: dict[str, Any] = {
                "image_index": img_idx,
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

    df = pd.DataFrame(rows)
    csv_name = args.csv_name or str(bench_cfg.get("csv_name", "benchmark_results.csv"))
    detailed_csv = out_dir / csv_name
    df.to_csv(detailed_csv, index=False)

    canonical_order = [static_ciphers[n].name for n in cipher_names]
    summary_df = build_summary_dataframe(df, canonical_order)
    summary_csv = out_dir / summary_csv_name(csv_name)
    summary_df.to_csv(summary_csv, index=False)

    if not args.quiet:
        table2_cols = [
            "cipher",
            "n_images",
            "avg_mse",
            "avg_psnr",
            "avg_ssim",
            "avg_enc_time_s",
            "avg_npcr_enc",
            "avg_uaci_enc",
            "avg_corr_enc",
            "avg_entropy_stego",
            "avg_entropy_enc",
        ]
        print(f"\n[run_benchmark] Detailed CSV: {detailed_csv}")
        print(f"[run_benchmark] Summary CSV : {summary_csv}\n")
        print(summary_df[table2_cols].to_string(index=False))

    return detailed_csv, summary_csv


if __name__ == "__main__":
    main()
```

### SOURCES/scripts/run_single.py

- **Vị trí:** `SOURCES/scripts/run_single.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 218  |  **File 56/88**

```python
"""Single-pair demo script reproducing Paper Figures 4 & 5 and saving images + metrics.

Usage (from ``SOURCES/``):
    .\\.venv\\Scripts\\python.exe -m scripts.run_single
    .\\.venv\\Scripts\\python.exe -m scripts.run_single --secret-size 156 156
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.config import load_config
from src.crypto import create_cipher
from src.pipeline import (
    PipelineResult,
    ensure_secret_gray,
    read_rgb,
    run_pipeline,
    save_gray_png,
    save_stego_png,
)

_HIST_COLOR = "#1f3b4d"
_TITLES = {
    "3des": "3DES-LSB\nSteganography",
    "aes": "AES-LSB\nSteganography",
    "chaotic": "Chaotic + PRNG Masking\nSteganography",
}


def _ensure_cover(cover_path: Path, cfg: dict[str, Any], cover_size: tuple[int, int]) -> np.ndarray:
    """Load RGB cover; fall back to first Linnaeus 5 image if sample cover is absent."""
    if cover_path.is_file():
        return read_rgb(cover_path, size=cover_size)
    data_dir = Path(cfg["paths"]["data_dir"])
    candidates = sorted(data_dir.glob("*/*/*.jpg"))
    if candidates:
        return read_rgb(candidates[0], size=cover_size)
    raise FileNotFoundError(f"cover image not found at {cover_path} or under {data_dir}")


def _plot_pooled_histogram(ax: plt.Axes, img: np.ndarray, title: str) -> None:
    """Plot 256-bin intensity histogram over ``img.ravel()`` (BM-10, matches MATLAB Figure 4/5)."""
    counts = np.bincount(img.reshape(-1), minlength=256)
    ax.bar(np.arange(256), counts, width=1.0, color=_HIST_COLOR, edgecolor="none")
    ax.set_xlim(-0.5, 255.5)  # full width of the 0 and 255 bins
    ax.set_title(title, fontsize=10, fontweight="bold")
    ax.tick_params(labelsize=8)


def save_figure4(cover_rgb: np.ndarray, secret_gray: np.ndarray, out_path: Path) -> Path:
    """Reproduce Paper Figure 4: cover + secret images and their 256-bin histograms."""
    fig, axes = plt.subplots(2, 2, figsize=(9.5, 7.5), constrained_layout=True)

    axes[0, 0].imshow(cover_rgb)
    axes[0, 0].set_title(f"Sample Cover Image ({cover_rgb.shape[0]}x{cover_rgb.shape[1]} RGB)", fontsize=10, fontweight="bold")
    axes[0, 0].axis("off")

    axes[0, 1].imshow(secret_gray, cmap="gray", vmin=0, vmax=255)
    axes[0, 1].set_title(f"Secret Image ({secret_gray.shape[0]}x{secret_gray.shape[1]} Gray)", fontsize=10, fontweight="bold")
    axes[0, 1].axis("off")

    _plot_pooled_histogram(axes[1, 0], cover_rgb, "Cover Histogram")
    _plot_pooled_histogram(axes[1, 1], secret_gray, "Histogram of Original Secret")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=180)
    plt.close(fig)
    return out_path


def save_figure5(results: list[PipelineResult], out_path: Path) -> Path:
    """Reproduce Paper Figure 5: 3 rows (Encrypted, Encrypted Hist, Stego Hist) x 3 ciphers."""
    cols = len(results)
    fig, axes = plt.subplots(3, cols, figsize=(4.0 * cols, 9.5), constrained_layout=True)
    if cols == 1:
        axes = axes[:, None]

    for col, res in enumerate(results):
        header = _TITLES.get(res.cipher_name, res.cipher_name.upper())
        axes[0, col].imshow(res.encrypted_view, cmap="gray", vmin=0, vmax=255)
        axes[0, col].set_title(f"{header}\n\nEncrypted Secret Image", fontsize=10, fontweight="bold")
        axes[0, col].axis("off")

        _plot_pooled_histogram(axes[1, col], res.encrypted_view, "Histogram of Encrypted Secret")
        _plot_pooled_histogram(axes[2, col], res.stego_rgb, "Stego Histogram")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=180)
    plt.close(fig)
    return out_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run single cover/secret pair across all 3 ciphers.")
    parser.add_argument("--config", type=Path, default=None, help="Path to YAML config file.")
    parser.add_argument("--cover", type=Path, default=None, help="Override RGB cover image path.")
    parser.add_argument("--secret", type=Path, default=None, help="Override grayscale secret path.")
    parser.add_argument(
        "--secret-size",
        type=int,
        nargs=2,
        metavar=("H", "W"),
        default=None,
        help="Resize secret image to (H, W), e.g. --secret-size 156 156 for Table 2 1-LSB setup.",
    )
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory (default: results/single).")
    parser.add_argument(
        "--cache-chaotic-mask",
        action="store_true",
        help="Pre-cache chaotic+ECC keystream mask before timing (BM-10).",
    )
    parser.add_argument("--quiet", action="store_true", help="Suppress console summary output.")
    return parser


def main(argv: list[str] | None = None) -> Path:
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)
    stego_cfg = cfg["stego"]

    out_dir = Path(args.out_dir) if args.out_dir is not None else Path(cfg["paths"]["results_dir"]) / "single"
    out_dir.mkdir(parents=True, exist_ok=True)

    cover_path = Path(args.cover) if args.cover is not None else Path(cfg["paths"]["sample_dir"]) / "cover.jpg"
    secret_path = Path(args.secret) if args.secret is not None else Path(cfg["secret"]["path"])
    cfg_resize = cfg["secret"].get("resize")
    secret_size = (
        (int(args.secret_size[0]), int(args.secret_size[1]))
        if args.secret_size is not None
        else (tuple(cfg_resize) if cfg_resize else None)
    )

    cover_rgb = _ensure_cover(cover_path, cfg, tuple(stego_cfg["cover_size"]))
    secret_gray = ensure_secret_gray(secret_path, secret_size)

    save_stego_png(out_dir / "cover.png", cover_rgb)
    save_gray_png(out_dir / "secret.png", secret_gray)

    results: list[PipelineResult] = []
    rows: list[dict[str, Any]] = []

    for cipher_name in cfg["benchmark"]["ciphers"]:
        cipher = create_cipher(cipher_name, cfg, cache_chaotic_mask=args.cache_chaotic_mask)
        cipher.warmup()
        if args.cache_chaotic_mask and cipher.name == "chaotic":
            cipher.encrypt(b"\x00" * secret_gray.size)

        stego_path = out_dir / f"{cipher.name}_stego.png"
        res = run_pipeline(
            secret_gray,
            cover_rgb,
            cipher,
            max_lsb=int(stego_cfg["max_lsb"]),
            interpolation=str(stego_cfg.get("scale_up_interpolation", "cubic")),
            stego_path=stego_path,
            compute_metrics=True,
            warmup=False,
        )
        if not res.is_exact:
            raise RuntimeError(f"recovery failed (MSE != 0) for cipher {cipher.name}")

        save_gray_png(out_dir / f"{cipher.name}_encrypted.png", res.encrypted_view)
        save_gray_png(out_dir / f"{cipher.name}_recovered.png", res.recovered)
        results.append(res)

        row: dict[str, Any] = {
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

    save_figure4(cover_rgb, secret_gray, out_dir / "fig4_cover_secret_histograms.png")
    save_figure5(results, out_dir / "fig5_comparison_grid.png")

    df = pd.DataFrame(rows)
    csv_path = out_dir / "single_metrics.csv"
    df.to_csv(csv_path, index=False)

    if not args.quiet:
        display_cols = [
            "cipher",
            "num_lsb",
            "was_scaled_up",
            "mse",
            "psnr",
            "ssim",
            "enc_time_s",
            "npcr_enc",
            "uaci_enc",
            "corr_enc",
            "entropy_stego",
            "entropy_enc",
        ]
        print(f"\n[run_single] Saved figures and images to: {out_dir}")
        print(df[display_cols].to_string(index=False))

    return out_dir


if __name__ == "__main__":
    main()
```

### SOURCES/src/__init__.py

- **Vị trí:** `SOURCES/src/__init__.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 0  |  **File 57/88**

```python

```

### SOURCES/src/config.py

- **Vị trí:** `SOURCES/src/config.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 31  |  **File 58/88**

```python
"""Configuration loading for the crypto-steganography pipeline."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = PROJECT_ROOT / "configs" / "default.yaml"


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    """Load a YAML config and resolve every entry under ``paths`` (and ``secret.path``)
    to an absolute path relative to the project root (``SOURCES/``)."""
    config_path = Path(path) if path is not None else DEFAULT_CONFIG_PATH
    with open(config_path, encoding="utf-8") as f:
        cfg: dict[str, Any] = yaml.safe_load(f) or {}

    for key, value in cfg.get("paths", {}).items():
        cfg["paths"][key] = _resolve(value)
    secret = cfg.get("secret")
    if secret and secret.get("path"):
        secret["path"] = _resolve(secret["path"])
    return cfg


def _resolve(value: str | Path) -> Path:
    p = Path(value)
    return p if p.is_absolute() else (PROJECT_ROOT / p).resolve()
```

### SOURCES/src/crypto/__init__.py

- **Vị trí:** `SOURCES/src/crypto/__init__.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 43  |  **File 59/88**

```python
"""Cryptography layer (Strategy pattern) and cipher factory."""

from __future__ import annotations

from typing import Any

from src.crypto.aes_cipher import AESCipher
from src.crypto.base import BaseCipher, ciphertext_to_image_view, derive_bytes
from src.crypto.chaotic_cipher import ChaoticCipher
from src.crypto.des3_cipher import DES3Cipher

CIPHER_NAMES: tuple[str, ...] = ("3des", "aes", "chaotic")
_ALIASES = {"3des": "3des", "des3": "3des", "aes": "aes", "chaotic": "chaotic"}


def create_cipher(
    name: str,
    cfg: dict[str, Any],
    *,
    seed_offset: int = 0,
    cache_chaotic_mask: bool = False,
) -> BaseCipher:
    """Build a cipher from its name ('3des' | 'des3' | 'aes' | 'chaotic') and config."""
    canonical = _ALIASES.get(str(name).strip().lower())
    if canonical is None:
        raise ValueError(f"unknown cipher {name!r}; expected one of {sorted(_ALIASES)}")
    if canonical == "3des":
        return DES3Cipher.from_config(cfg, seed_offset=seed_offset)
    if canonical == "aes":
        return AESCipher.from_config(cfg, seed_offset=seed_offset)
    return ChaoticCipher.from_config(cfg, seed_offset=seed_offset, cache_mask=cache_chaotic_mask)


__all__ = [
    "AESCipher",
    "BaseCipher",
    "CIPHER_NAMES",
    "ChaoticCipher",
    "DES3Cipher",
    "ciphertext_to_image_view",
    "create_cipher",
    "derive_bytes",
]
```

### SOURCES/src/crypto/aes_cipher.py

- **Vị trí:** `SOURCES/src/crypto/aes_cipher.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 69  |  **File 60/88**

```python
"""AES-128 in CBC mode with PKCS#7 padding (paper §4.2)."""

from __future__ import annotations

from typing import Any

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

from src.crypto.base import BaseCipher, derive_bytes

KEY_BYTES = 16
IV_BYTES = 16
BLOCK_BYTES = 16


class AESCipher(BaseCipher):
    def __init__(self, key: bytes, iv: bytes) -> None:
        if len(key) != KEY_BYTES:
            raise ValueError(f"AES-128 key must be {KEY_BYTES} bytes, got {len(key)}")
        if len(iv) != IV_BYTES:
            raise ValueError(f"AES IV must be {IV_BYTES} bytes, got {len(iv)}")
        self._key = bytes(key)
        self._iv = bytes(iv)

    @classmethod
    def from_config(cls, cfg: dict[str, Any], *, seed_offset: int = 0) -> AESCipher:
        crypto = cfg["crypto"]
        section = crypto.get("aes", {})
        key_bytes = int(section.get("key_bytes", KEY_BYTES))
        iv_bytes = int(section.get("iv_bytes", IV_BYTES))
        if (key_bytes, iv_bytes) != (KEY_BYTES, IV_BYTES):
            raise ValueError(
                f"crypto.aes must be key_bytes={KEY_BYTES}, iv_bytes={IV_BYTES}; "
                f"got {key_bytes}, {iv_bytes}"
            )
        seed = int(crypto["key_seed"]) + int(seed_offset)
        return cls(derive_bytes(seed, KEY_BYTES, "aes:key"), derive_bytes(seed, IV_BYTES, "aes:iv"))

    @property
    def name(self) -> str:
        return "aes"

    @property
    def block_size(self) -> int:
        return BLOCK_BYTES

    @property
    def key(self) -> bytes:
        return self._key

    @property
    def iv(self) -> bytes:
        return self._iv

    def _new(self):
        # Fresh CBC object per call: CBC objects are stateful and single-use.
        return AES.new(self._key, AES.MODE_CBC, iv=self._iv)

    def encrypt(self, plaintext: bytes) -> bytes:
        return self._new().encrypt(pad(plaintext, BLOCK_BYTES, style="pkcs7"))

    def decrypt(self, ciphertext: bytes) -> bytes:
        if len(ciphertext) == 0 or len(ciphertext) % BLOCK_BYTES != 0:
            raise ValueError(
                f"AES ciphertext length must be a positive multiple of {BLOCK_BYTES}, "
                f"got {len(ciphertext)}"
            )
        return unpad(self._new().decrypt(ciphertext), BLOCK_BYTES, style="pkcs7")
```

### SOURCES/src/crypto/base.py

- **Vị trí:** `SOURCES/src/crypto/base.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 72  |  **File 61/88**

```python
"""Strategy interface for the cryptography layer and shared helpers.

Design decisions (see Plans/03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md):
- BM-03: keys/IVs are derived deterministically with SHA-256 domain separation.
- BM-05: ciphertexts keep full PKCS#7 padding; only the *image view* is truncated.
"""

from __future__ import annotations

import hashlib
from abc import ABC, abstractmethod

import numpy as np


class BaseCipher(ABC):
    """Abstract cipher used by the pipeline (Strategy pattern)."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Canonical name: '3des' | 'aes' | 'chaotic'."""

    @property
    def block_size(self) -> int | None:
        """Block size in bytes (8 for 3DES, 16 for AES, None for stream ciphers)."""
        return None

    @abstractmethod
    def encrypt(self, plaintext: bytes) -> bytes:
        """Encrypt ``plaintext`` and return the ciphertext bytes."""

    @abstractmethod
    def decrypt(self, ciphertext: bytes) -> bytes:
        """Decrypt ``ciphertext`` and return the original plaintext bytes."""

    def warmup(self) -> None:
        """Pre-run hook before timing EncTime (compiles Numba JIT for ChaoticCipher)."""
        return None

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r})"


def derive_bytes(seed: int, length: int, label: str) -> bytes:
    """Deterministic, domain-separated byte string (BM-03).

    ``SHA-256(f"{seed}:{label}")`` seeds a NumPy PCG64 generator, so different labels
    (e.g. ``"aes:key"`` vs ``"3des:key:0"``) yield statistically independent bytes.
    """
    if length < 0:
        raise ValueError(f"length must be >= 0, got {length}")
    digest = hashlib.sha256(f"{seed}:{label}".encode("utf-8")).digest()
    rng = np.random.default_rng(int.from_bytes(digest, "big"))
    return rng.integers(0, 256, size=length, dtype=np.uint8).tobytes()


def ciphertext_to_image_view(ciphertext: bytes, secret_shape: tuple[int, int]) -> np.ndarray:
    """2D ``uint8`` view of a ciphertext for display and NPCR/UACI/correlation (BM-05).

    Keeps exactly the first ``H_s * W_s`` bytes (drops trailing PKCS#7 bytes) and never
    pads artificial values. The full ciphertext must still be embedded for decryption.
    """
    h, w = (int(v) for v in secret_shape)
    if h <= 0 or w <= 0:
        raise ValueError(f"secret_shape must be positive, got {secret_shape}")
    n = h * w
    if len(ciphertext) < n:
        raise ValueError(
            f"ciphertext has {len(ciphertext)} bytes, fewer than H_s*W_s = {n}"
        )
    return np.frombuffer(ciphertext, dtype=np.uint8, count=n).reshape(h, w).copy()
```

### SOURCES/src/crypto/chaotic_cipher.py

- **Vị trí:** `SOURCES/src/crypto/chaotic_cipher.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 121  |  **File 62/88**

```python
"""Chaotic + PRNG masking stream cipher (paper §4.3, Eq. 1–2).

    x_{n+1} = r * x_n * (1 - x_n)                       (Eq. 1, float64)
    chaosMask[n] = clip(floor(x_{n+1} * 256), 0, 255)   (BM-04, starts at x_1, skips x_0)
    eccMask = default_rng(ecc_seed).integers(0, 256, N, uint8)   ("simulated ECC")
    out = S ^ chaosMask ^ eccMask                        (Eq. 2; decrypt == encrypt)
"""

from __future__ import annotations

from typing import Any

import numba
import numpy as np

from src.crypto.base import BaseCipher


@numba.njit(cache=True)
def logistic_mask(x0: float, r: float, n: int) -> np.ndarray:
    """Chaotic uint8 mask of length ``n`` from x_1 .. x_n (BM-04)."""
    out = np.empty(n, dtype=np.uint8)
    x = x0
    for i in range(n):
        x = r * x * (1.0 - x)
        v = int(np.floor(x * 256.0))
        if v < 0:
            v = 0
        elif v > 255:
            v = 255
        out[i] = v
    return out


def ecc_mask(ecc_seed: int, n: int) -> np.ndarray:
    """Simulated ECC key stream: seeded PRNG bytes (no elliptic-curve math, BM-04)."""
    return np.random.default_rng(ecc_seed).integers(0, 256, size=n, dtype=np.uint8)


class ChaoticCipher(BaseCipher):
    def __init__(
        self,
        x0: float,
        r: float,
        ecc_seed: int,
        *,
        cache_mask: bool = False,
    ) -> None:
        x0 = float(x0)
        r = float(r)
        if not 0.0 < x0 < 1.0:
            raise ValueError(f"x0 must be in (0, 1), got {x0}")
        if not 0.0 < r <= 4.0:
            raise ValueError(f"r must be in (0, 4], got {r}")
        self._x0 = x0
        self._r = r
        self._ecc_seed = int(ecc_seed)
        self._cache_mask = bool(cache_mask)
        # BM-10: only populated when cache_mask=True; keyed by the last length N.
        self._cached: tuple[int, np.ndarray] | None = None

    @classmethod
    def from_config(
        cls,
        cfg: dict[str, Any],
        *,
        seed_offset: int = 0,
        cache_mask: bool = False,
    ) -> ChaoticCipher:
        """``seed_offset`` shifts only the ECC seed (``--vary-key-per-image``, BM-03);
        the chaotic parameters x0 and r stay those of the paper."""
        c = cfg["crypto"]["chaotic"]
        return cls(
            c["x0"], c["r"], int(c["ecc_seed"]) + int(seed_offset), cache_mask=cache_mask
        )

    @property
    def name(self) -> str:
        return "chaotic"

    @property
    def x0(self) -> float:
        return self._x0

    @property
    def r(self) -> float:
        return self._r

    @property
    def ecc_seed(self) -> int:
        return self._ecc_seed

    @property
    def cache_mask(self) -> bool:
        return self._cache_mask

    def warmup(self) -> None:
        """Compile the Numba kernel on a 16-byte dummy so JIT time is excluded from EncTime."""
        logistic_mask(self._x0, self._r, 16)

    def combined_mask(self, n: int) -> np.ndarray:
        """``chaosMask ^ eccMask`` of length ``n`` (recomputed unless cache_mask=True)."""
        if self._cache_mask and self._cached is not None and self._cached[0] == n:
            return self._cached[1]
        mask = logistic_mask(self._x0, self._r, n) ^ ecc_mask(self._ecc_seed, n)
        if self._cache_mask:
            self._cached = (n, mask)
        return mask

    def _xor(self, data: bytes) -> bytes:
        n = len(data)
        if n == 0:
            return b""
        buf = np.frombuffer(data, dtype=np.uint8)
        return (buf ^ self.combined_mask(n)).tobytes()

    def encrypt(self, plaintext: bytes) -> bytes:
        return self._xor(plaintext)

    def decrypt(self, ciphertext: bytes) -> bytes:
        return self._xor(ciphertext)
```

### SOURCES/src/crypto/des3_cipher.py

- **Vị trí:** `SOURCES/src/crypto/des3_cipher.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 84  |  **File 63/88**

```python
"""3DES-192 (EDE, 3-key) in CBC mode with PKCS#7 padding (paper §4.1)."""

from __future__ import annotations

from typing import Any

from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad, unpad

from src.crypto.base import BaseCipher, derive_bytes

KEY_BYTES = 24
IV_BYTES = 8
BLOCK_BYTES = 8
_MAX_KEY_ATTEMPTS = 64


class DES3Cipher(BaseCipher):
    def __init__(self, key: bytes, iv: bytes) -> None:
        if len(key) != KEY_BYTES:
            raise ValueError(f"3DES key must be {KEY_BYTES} bytes, got {len(key)}")
        if len(iv) != IV_BYTES:
            raise ValueError(f"3DES IV must be {IV_BYTES} bytes, got {len(iv)}")
        # Raises ValueError for degenerate keys (K1 == K2 or K2 == K3), which would
        # silently collapse 3DES to single DES.
        adjusted = DES3.adjust_key_parity(bytes(key))
        DES3.new(adjusted, DES3.MODE_CBC, iv=bytes(iv))
        self._key = adjusted
        self._iv = bytes(iv)

    @classmethod
    def from_config(cls, cfg: dict[str, Any], *, seed_offset: int = 0) -> DES3Cipher:
        crypto = cfg["crypto"]
        _check_sizes(crypto.get("des3", {}))
        seed = int(crypto["key_seed"]) + int(seed_offset)
        iv = derive_bytes(seed, IV_BYTES, "3des:iv")
        for attempt in range(_MAX_KEY_ATTEMPTS):
            key = derive_bytes(seed, KEY_BYTES, f"3des:key:{attempt}")
            try:
                return cls(key, iv)
            except ValueError:
                continue  # degenerate key: derive the next candidate
        raise RuntimeError(f"no non-degenerate 3DES key after {_MAX_KEY_ATTEMPTS} attempts")

    @property
    def name(self) -> str:
        return "3des"

    @property
    def block_size(self) -> int:
        return BLOCK_BYTES

    @property
    def key(self) -> bytes:
        return self._key

    @property
    def iv(self) -> bytes:
        return self._iv

    def _new(self):
        # Fresh CBC object per call: CBC objects are stateful and single-use.
        return DES3.new(self._key, DES3.MODE_CBC, iv=self._iv)

    def encrypt(self, plaintext: bytes) -> bytes:
        return self._new().encrypt(pad(plaintext, BLOCK_BYTES, style="pkcs7"))

    def decrypt(self, ciphertext: bytes) -> bytes:
        if len(ciphertext) == 0 or len(ciphertext) % BLOCK_BYTES != 0:
            raise ValueError(
                f"3DES ciphertext length must be a positive multiple of {BLOCK_BYTES}, "
                f"got {len(ciphertext)}"
            )
        return unpad(self._new().decrypt(ciphertext), BLOCK_BYTES, style="pkcs7")


def _check_sizes(section: dict[str, Any]) -> None:
    key_bytes = int(section.get("key_bytes", KEY_BYTES))
    iv_bytes = int(section.get("iv_bytes", IV_BYTES))
    if (key_bytes, iv_bytes) != (KEY_BYTES, IV_BYTES):
        raise ValueError(
            f"crypto.des3 must be key_bytes={KEY_BYTES}, iv_bytes={IV_BYTES}; "
            f"got {key_bytes}, {iv_bytes}"
        )
```

### SOURCES/src/metrics/__init__.py

- **Vị trí:** `SOURCES/src/metrics/__init__.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 56  |  **File 64/88**

```python
"""Visual imperceptibility and cryptographic security evaluation metrics."""

from __future__ import annotations

import numpy as np

from src.metrics.security import (
    adjacent_pixel_correlation,
    compute_dual_security_metrics,
    cross_correlation,
    measure_enc_time,
    npcr,
    shannon_entropy,
    uaci,
)
from src.metrics.visual import compute_visual_metrics, mse, psnr, ssim, validate_image_pair


def compute_all_metrics(
    secret_gray: np.ndarray,
    encrypted_view_gray: np.ndarray,
    cover_used_rgb: np.ndarray,
    stego_rgb: np.ndarray,
    *,
    enc_time_s: float | None = None,
) -> dict[str, float]:
    """Combine visual metrics, dual security metrics, and optional ``enc_time_s``."""
    out = compute_visual_metrics(cover_used_rgb, stego_rgb)
    if enc_time_s is not None:
        out["enc_time_s"] = float(enc_time_s)
    out.update(
        compute_dual_security_metrics(
            secret_gray,
            encrypted_view_gray,
            cover_used_rgb,
            stego_rgb,
        )
    )
    return out


__all__ = [
    "adjacent_pixel_correlation",
    "compute_all_metrics",
    "compute_dual_security_metrics",
    "compute_visual_metrics",
    "cross_correlation",
    "measure_enc_time",
    "mse",
    "npcr",
    "psnr",
    "shannon_entropy",
    "ssim",
    "uaci",
    "validate_image_pair",
]
```

### SOURCES/src/metrics/security.py

- **Vị trí:** `SOURCES/src/metrics/security.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 139  |  **File 65/88**

```python
"""Cryptographic security, differential, entropy, correlation, and speed metrics.

Paper references (Docs/145987.md §4.4.2–4.4.6, Eq. 6–8) & ADR decisions:
- BM-08: expose generic functions and compute dual metric groups:
    * ``*_enc``   measured on ``secret_gray`` vs ``encrypted_view_gray``
    * ``*_stego`` measured on ``cover_used_rgb`` vs ``stego_rgb`` (and ``stego_rgb`` entropy)
- BM-09: ``cross_correlation`` computes flat Pearson r for 2D images and channel-averaged
  Pearson r across R, G, B for 3D images ("mean RGB channel correlation").
- BM-10: ``measure_enc_time`` warms up ``cipher`` beforehand (excluding Numba JIT compile
  cost) and times strictly ``cipher.encrypt(plaintext)`` via ``time.perf_counter()``.
"""

from __future__ import annotations

import math
import time

import numpy as np

from src.crypto.base import BaseCipher
from src.metrics.visual import validate_image_pair

_DIRECTIONS = ("horizontal", "vertical", "diagonal")


def _validate_single_image(img: np.ndarray) -> np.ndarray:
    arr = np.asarray(img)
    if arr.dtype != np.uint8:
        raise ValueError(f"image must be uint8, got {arr.dtype}")
    if arr.ndim not in (2, 3) or arr.size == 0:
        raise ValueError(f"image must be a non-empty 2D or 3D array, got shape {arr.shape}")
    return arr


def measure_enc_time(
    cipher: BaseCipher,
    plaintext: bytes,
    *,
    warmup: bool = True,
) -> tuple[bytes, float]:
    """Time strictly ``cipher.encrypt(plaintext)`` in seconds (BM-10).

    With ``warmup=True`` the Numba JIT is compiled first and, for a ChaoticCipher built with
    ``cache_mask=True``, the keystream for ``len(plaintext)`` is precomputed so that only the
    XOR is timed (the documented meaning of the cached mode). Both steps are outside the timer.
    """
    if warmup:
        cipher.warmup()
        if getattr(cipher, "cache_mask", False):
            cipher.combined_mask(len(plaintext))
    t0 = time.perf_counter()
    ciphertext = cipher.encrypt(plaintext)
    elapsed = time.perf_counter() - t0
    return ciphertext, float(elapsed)


def npcr(img_a: np.ndarray, img_b: np.ndarray) -> float:
    """Number of Pixels Change Rate in percent [0, 100] (Eq. 6)."""
    a, b = validate_image_pair(img_a, img_b)
    return float(np.count_nonzero(a != b) / a.size * 100.0)


def uaci(img_a: np.ndarray, img_b: np.ndarray) -> float:
    """Unified Average Changing Intensity in percent [0, 100] (Eq. 7, float64 safe)."""
    a, b = validate_image_pair(img_a, img_b)
    mean_abs = float(np.mean(np.abs(a.astype(np.float64) - b.astype(np.float64))))
    return float(mean_abs / 255.0 * 100.0)


def shannon_entropy(img: np.ndarray) -> float:
    """Shannon information entropy in bits/byte over 256 intensity bins [0, 8] (Eq. 8)."""
    arr = _validate_single_image(img)
    counts = np.bincount(arr.reshape(-1), minlength=256)
    nonzero = counts[counts > 0]
    probs = nonzero.astype(np.float64) / float(arr.size)
    return float(-np.sum(probs * np.log2(probs)))


def _pearson_1d(x: np.ndarray, y: np.ndarray) -> float:
    """Numerically safe Pearson correlation in [-1, 1]; returns 0.0 if variance is zero."""
    xf = x.astype(np.float64, copy=False).reshape(-1)
    yf = y.astype(np.float64, copy=False).reshape(-1)
    if xf.size < 2:
        return 0.0
    dx = xf - xf.mean()
    dy = yf - yf.mean()
    denom = math.sqrt(float(np.dot(dx, dx)) * float(np.dot(dy, dy)))
    if denom == 0.0:
        return 0.0
    r = float(np.dot(dx, dy)) / denom
    return max(-1.0, min(1.0, r))


def cross_correlation(img_a: np.ndarray, img_b: np.ndarray) -> float:
    """Pearson correlation between two images (flat for 2D; mean per-channel for 3D, BM-09)."""
    a, b = validate_image_pair(img_a, img_b)
    if a.ndim == 2:
        return _pearson_1d(a, b)
    channels = a.shape[2]
    return float(sum(_pearson_1d(a[..., c], b[..., c]) for c in range(channels)) / channels)


def adjacent_pixel_correlation(img: np.ndarray, direction: str = "horizontal") -> float:
    """Correlation between adjacent pixel pairs along ``horizontal | vertical | diagonal``."""
    arr = _validate_single_image(img)
    kind = str(direction).strip().lower()
    if kind not in _DIRECTIONS:
        raise ValueError(f"direction must be one of {_DIRECTIONS}, got {direction!r}")
    if kind == "horizontal":
        x, y = arr[:, :-1], arr[:, 1:]
    elif kind == "vertical":
        x, y = arr[:-1, :], arr[1:, :]
    else:
        x, y = arr[:-1, :-1], arr[1:, 1:]
    if x.size == 0:
        return 0.0
    if arr.ndim == 2:
        return _pearson_1d(x, y)
    channels = arr.shape[2]
    return float(sum(_pearson_1d(x[..., c], y[..., c]) for c in range(channels)) / channels)


def compute_dual_security_metrics(
    secret_gray: np.ndarray,
    encrypted_view_gray: np.ndarray,
    cover_used_rgb: np.ndarray,
    stego_rgb: np.ndarray,
) -> dict[str, float]:
    """Compute both ``*_enc`` and ``*_stego`` security metric groups (BM-08)."""
    return {
        "npcr_enc": npcr(secret_gray, encrypted_view_gray),
        "uaci_enc": uaci(secret_gray, encrypted_view_gray),
        "corr_enc": cross_correlation(secret_gray, encrypted_view_gray),
        "entropy_enc": shannon_entropy(encrypted_view_gray),
        "npcr_stego": npcr(cover_used_rgb, stego_rgb),
        "uaci_stego": uaci(cover_used_rgb, stego_rgb),
        "corr_stego": cross_correlation(cover_used_rgb, stego_rgb),
        "entropy_stego": shannon_entropy(stego_rgb),
    }
```

### SOURCES/src/metrics/visual.py

- **Vị trí:** `SOURCES/src/metrics/visual.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 88  |  **File 66/88**

```python
"""Visual quality metrics between the reference cover image and the stego image.

Paper references (Docs/145987.md §4.4.1, Eq. 3–5) & ADR decisions:
- BM-07: compare ``cover_used_rgb`` (same dimensions as ``stego_rgb``) against ``stego_rgb``.
- BM-09: for RGB images, MSE divides by ``H * W * 3`` (matching MATLAB ``immse``), so
  full 1-LSB embedding of uniform bits yields MSE ≈ 0.50 and PSNR ≈ 51.14 dB (Table 2).
"""

from __future__ import annotations

import math

import numpy as np
from skimage.metrics import structural_similarity


def validate_image_pair(img_a: np.ndarray, img_b: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Validate two non-empty uint8 images (2D grayscale or 3D multi-channel) of equal shape."""
    a = np.asarray(img_a)
    b = np.asarray(img_b)
    if a.dtype != np.uint8 or b.dtype != np.uint8:
        raise ValueError(f"images must be uint8, got {a.dtype} and {b.dtype}")
    if a.shape != b.shape:
        raise ValueError(f"image shapes must match, got {a.shape} vs {b.shape}")
    if a.ndim not in (2, 3) or a.size == 0:
        raise ValueError(f"images must be non-empty 2D or 3D arrays, got shape {a.shape}")
    return a, b


def mse(img_a: np.ndarray, img_b: np.ndarray) -> float:
    """Mean Squared Error over all array elements ``H * W (* C)`` in float64 (Eq. 3, BM-09)."""
    a, b = validate_image_pair(img_a, img_b)
    diff = a.astype(np.float64) - b.astype(np.float64)
    return float(np.mean(diff * diff))


def psnr(img_a: np.ndarray, img_b: np.ndarray, *, data_range: float = 255.0) -> float:
    """Peak Signal-to-Noise Ratio in dB (Eq. 4); returns ``inf`` when images are identical."""
    err = mse(img_a, img_b)
    if err == 0.0:
        return float("inf")
    return float(10.0 * math.log10((data_range * data_range) / err))


def ssim(img_a: np.ndarray, img_b: np.ndarray) -> float:
    """Structural Similarity Index (Eq. 5) matching Wang et al. (2004) / MATLAB ``ssim`` (BM-09).

    Uses an 11x11 Gaussian window (``sigma=1.5``, ``use_sample_covariance=False``) for images
    at least 11x11; falls back to an odd uniform window when ``3 <= min(H, W) < 11``.
    """
    a, b = validate_image_pair(img_a, img_b)
    min_side = min(a.shape[0], a.shape[1])
    if min_side < 3:
        raise ValueError(f"SSIM requires spatial dimensions >= 3, got {a.shape[:2]}")
    channel_axis = -1 if a.ndim == 3 else None
    if min_side >= 11:
        return float(
            structural_similarity(
                a,
                b,
                data_range=255,
                channel_axis=channel_axis,
                gaussian_weights=True,
                sigma=1.5,
                use_sample_covariance=False,
            )
        )
    win_size = min_side if min_side % 2 == 1 else min_side - 1
    return float(
        structural_similarity(
            a,
            b,
            data_range=255,
            channel_axis=channel_axis,
            win_size=win_size,
        )
    )


def compute_visual_metrics(cover_used_rgb: np.ndarray, stego_rgb: np.ndarray) -> dict[str, float]:
    """Compute ``mse``, ``psnr``, and ``ssim`` in a single pass."""
    err = mse(cover_used_rgb, stego_rgb)
    peak = float("inf") if err == 0.0 else float(10.0 * math.log10((255.0 * 255.0) / err))
    return {
        "mse": err,
        "psnr": peak,
        "ssim": ssim(cover_used_rgb, stego_rgb),
    }
```

### SOURCES/src/pipeline.py

- **Vị trí:** `SOURCES/src/pipeline.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 242  |  **File 67/88**

```python
"""End-to-end pipeline: image I/O + crypto + LSB stego + visual/security metrics.

    secret (H_s, W_s) uint8 -> tobytes (C-order) -> cipher.encrypt -> embed -> stego .png
    stego .png -> extract -> cipher.decrypt -> reshape (H_s, W_s) -> recovered secret

All arrays are RGB / C-order inside the program (BM-02); BGR <-> RGB conversion happens only
in the I/O helpers. Images are read/written via ``cv2.imdecode``/``imencode`` so Windows
paths with spaces or non-ASCII characters work.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import cv2
import numpy as np

from src.crypto import BaseCipher, ciphertext_to_image_view, create_cipher
from src.metrics import compute_all_metrics, measure_enc_time
from src.stego.lsb import EmbedResult, embed, extract

LOSSLESS_SUFFIX = ".png"
MATLAB_COINS_SHAPE = (246, 300)  # BM-01: H=246, W=300


# ------------------------------------------------------------------------------- I/O
def _read(path: str | Path, flags: int) -> np.ndarray:
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(path)
    img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), flags)
    if img is None:
        raise ValueError(f"cannot decode image: {path}")
    return img


def read_rgb(path: str | Path, size: tuple[int, int] | None = None) -> np.ndarray:
    """Read a colour image as (H, W, 3) uint8 RGB; optionally resize to ``size=(H, W)``."""
    img = cv2.cvtColor(_read(path, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
    if size is not None and tuple(img.shape[:2]) != tuple(size):
        img = cv2.resize(img, (int(size[1]), int(size[0])), interpolation=cv2.INTER_AREA)
    return np.ascontiguousarray(img, dtype=np.uint8)


def read_gray(path: str | Path, size: tuple[int, int] | None = None) -> np.ndarray:
    """Read a grayscale secret as (H, W) uint8; optionally resize to ``size=(H, W)`` (BM-01)."""
    img = _read(path, cv2.IMREAD_GRAYSCALE)
    if size is not None and tuple(img.shape[:2]) != tuple(size):
        img = cv2.resize(img, (int(size[1]), int(size[0])), interpolation=cv2.INTER_AREA)
    return np.ascontiguousarray(img, dtype=np.uint8)


def save_stego_png(path: str | Path, stego_rgb: np.ndarray) -> Path:
    """Write the stego image losslessly. Any non-.png suffix (e.g. .jpg) raises ValueError."""
    path = Path(path)
    if path.suffix.lower() != LOSSLESS_SUFFIX:
        raise ValueError(f"stego images must be saved as lossless .png, got {path.name!r}")
    stego = np.asarray(stego_rgb)
    if stego.dtype != np.uint8 or stego.ndim != 3 or stego.shape[2] != 3:
        raise ValueError(f"stego must be (H, W, 3) uint8, got {stego.shape} {stego.dtype}")
    ok, buf = cv2.imencode(LOSSLESS_SUFFIX, cv2.cvtColor(stego, cv2.COLOR_RGB2BGR))
    if not ok:
        raise ValueError(f"PNG encoding failed for {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    buf.tofile(path)
    return path


def save_gray_png(path: str | Path, gray: np.ndarray) -> Path:
    """Write a 2D uint8 grayscale image as lossless .png (Unicode-safe on Windows)."""
    path = Path(path)
    if path.suffix.lower() != LOSSLESS_SUFFIX:
        raise ValueError(f"grayscale images must be saved as .png, got {path.name!r}")
    arr = np.asarray(gray)
    if arr.dtype != np.uint8 or arr.ndim != 2:
        raise ValueError(f"grayscale image must be (H, W) uint8, got {arr.shape} {arr.dtype}")
    ok, buf = cv2.imencode(LOSSLESS_SUFFIX, np.ascontiguousarray(arr, dtype=np.uint8))
    if not ok:
        raise ValueError(f"PNG encoding failed for {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    buf.tofile(path)
    return path


def ensure_secret_gray(secret_path: str | Path, size: tuple[int, int] | None = None) -> np.ndarray:
    """Load grayscale secret; if missing on disk, synthesize MATLAB 246x300 coins (BM-01)."""
    path = Path(secret_path)
    if not path.is_file():
        from skimage import data as skdata

        coins = cv2.resize(
            skdata.coins(),
            (MATLAB_COINS_SHAPE[1], MATLAB_COINS_SHAPE[0]),
            interpolation=cv2.INTER_AREA,
        )
        save_gray_png(path, coins)
    return read_gray(path, size=size)


# ---------------------------------------------------------------------- crypto+stego
def _secret_bytes(secret: np.ndarray) -> bytes:
    secret = np.asarray(secret)
    if secret.dtype != np.uint8 or secret.ndim != 2:
        raise ValueError(f"secret must be a 2D uint8 array, got {secret.shape} {secret.dtype}")
    return np.ascontiguousarray(secret).tobytes()


def hide(
    secret: np.ndarray,
    cover_rgb: np.ndarray,
    cipher: BaseCipher,
    *,
    max_lsb: int = 3,
    interpolation: str = "cubic",
) -> tuple[bytes, EmbedResult]:
    """Encrypt the secret and embed the full ciphertext; returns ``(ciphertext, EmbedResult)``."""
    ciphertext = cipher.encrypt(_secret_bytes(secret))
    result = embed(
        cover_rgb, ciphertext, secret.shape, max_lsb=max_lsb, interpolation=interpolation
    )
    return ciphertext, result


def reveal(stego_rgb: np.ndarray, cipher: BaseCipher) -> np.ndarray:
    """Recover the secret from the stego image and the cipher only (blind extraction)."""
    ciphertext, (h, w), _ = extract(stego_rgb)
    plaintext = cipher.decrypt(ciphertext)
    if len(plaintext) != h * w:
        raise ValueError(f"decrypted {len(plaintext)} bytes, expected H_s*W_s = {h * w}")
    return np.frombuffer(plaintext, dtype=np.uint8).reshape(h, w).copy()


@dataclass
class PipelineResult:
    cipher_name: str
    secret: np.ndarray  # (H_s, W_s) uint8
    ciphertext: bytes  # full ciphertext incl. PKCS#7 padding
    encrypted_view: np.ndarray  # (H_s, W_s) uint8 view of the ciphertext (BM-05)
    embed: EmbedResult  # stego_rgb, cover_used_rgb, num_lsb, was_scaled_up, ...
    stego_rgb: np.ndarray  # image actually decoded (re-read from disk when saved)
    recovered: np.ndarray  # (H_s, W_s) uint8
    stego_path: Path | None = None
    enc_time_s: float = 0.0
    metrics: dict[str, float] = field(default_factory=dict)

    @property
    def cover_used_rgb(self) -> np.ndarray:
        return self.embed.cover_used_rgb

    @property
    def is_exact(self) -> bool:
        """True when the recovered secret is bit-identical to the original (MSE == 0)."""
        return self.recovered.shape == self.secret.shape and np.array_equal(
            self.recovered, self.secret
        )


def run_pipeline(
    secret: np.ndarray,
    cover_rgb: np.ndarray,
    cipher: BaseCipher,
    *,
    max_lsb: int = 3,
    interpolation: str = "cubic",
    stego_path: str | Path | None = None,
    compute_metrics: bool = True,
    warmup: bool = True,
) -> PipelineResult:
    """encrypt (timed) -> embed -> (save .png -> reload) -> extract -> decrypt -> metrics."""
    plaintext = _secret_bytes(secret)
    ciphertext, enc_time_s = measure_enc_time(cipher, plaintext, warmup=warmup)
    result = embed(
        cover_rgb, ciphertext, secret.shape, max_lsb=max_lsb, interpolation=interpolation
    )
    stego = result.stego_rgb
    saved: Path | None = None
    if stego_path is not None:
        saved = save_stego_png(stego_path, stego)
        stego = read_rgb(saved)
    recovered = reveal(stego, cipher)
    encrypted_view = ciphertext_to_image_view(ciphertext, secret.shape)
    metrics = (
        compute_all_metrics(
            secret,
            encrypted_view,
            result.cover_used_rgb,
            stego,
            enc_time_s=enc_time_s,
        )
        if compute_metrics
        else {}
    )
    return PipelineResult(
        cipher_name=cipher.name,
        secret=secret,
        ciphertext=ciphertext,
        encrypted_view=encrypted_view,
        embed=result,
        stego_rgb=stego,
        recovered=recovered,
        stego_path=saved,
        enc_time_s=enc_time_s,
        metrics=metrics,
    )


def run_from_config(
    cfg: dict[str, Any],
    cipher_name: str,
    *,
    cover_path: str | Path | None = None,
    secret_path: str | Path | None = None,
    secret_size: tuple[int, int] | None = None,
    stego_path: str | Path | None = None,
    seed_offset: int = 0,
    cache_chaotic_mask: bool = False,
    compute_metrics: bool = True,
    warmup: bool = True,
) -> PipelineResult:
    """Run the pipeline with defaults from config (cover: ``paths.sample_dir/cover.jpg``;
    secret: ``secret.path`` resized to ``secret_size`` or ``secret.resize``)."""
    stego_cfg = cfg["stego"]
    cover_path = cover_path or Path(cfg["paths"]["sample_dir"]) / "cover.jpg"
    secret_path = secret_path or cfg["secret"]["path"]
    size = secret_size or cfg["secret"].get("resize")
    cover = read_rgb(cover_path, size=tuple(stego_cfg["cover_size"]))
    secret = read_gray(secret_path, size=tuple(size) if size else None)
    cipher = create_cipher(
        cipher_name, cfg, seed_offset=seed_offset, cache_chaotic_mask=cache_chaotic_mask
    )
    return run_pipeline(
        secret,
        cover,
        cipher,
        max_lsb=int(stego_cfg["max_lsb"]),
        interpolation=str(stego_cfg.get("scale_up_interpolation", "cubic")),
        stego_path=stego_path,
        compute_metrics=compute_metrics,
        warmup=warmup,
    )
```

### SOURCES/src/stego/__init__.py

- **Vị trí:** `SOURCES/src/stego/__init__.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 5  |  **File 68/88**

```python
"""Steganography layer: vectorized multi-LSB embedding with a 16-byte header."""

from src.stego.lsb import EmbedResult, embed, extract

__all__ = ["EmbedResult", "embed", "extract"]
```

### SOURCES/src/stego/lsb.py

- **Vị trí:** `SOURCES/src/stego/lsb.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 218  |  **File 69/88**

```python
"""Vectorized multi-LSB steganography with a self-describing 16-byte header.

Layout on the C-order flattened channel array ``flat = cover.reshape(-1)`` (BM-02, BM-06):

    flat[0:128]           header (16 B = 128 bits), always at 1 LSB
    flat[128:128+N_used]  ciphertext bits, num_lsb ∈ {1..max_lsb} bits per channel value
    flat[128+N_used:]     untouched

Header (big-endian ``>4sBBHHIH``): magic b"HCST", version 1, num_lsb, secret_h, secret_w,
ciphertext_len, crc16 = zlib.crc32(header[:14]) & 0xFFFF.

num_lsb is the smallest k with 8·len(ct) <= (M-128)·k; beyond max_lsb the cover is scaled
up isotropically with cv2 (BM-07) and ``cover_used_rgb`` is returned for MSE/PSNR/SSIM.

All bit manipulation is NumPy-vectorized: there are no Python loops over pixels or bits.
"""

from __future__ import annotations

import math
import struct
import zlib
from dataclasses import dataclass

import cv2
import numpy as np

MAGIC = b"HCST"
VERSION = 1
HEADER_STRUCT = struct.Struct(">4sBBHHIH")
_HEADER_BODY = struct.Struct(">4sBBHHI")  # first 14 bytes, covered by the CRC
HEADER_BYTES = HEADER_STRUCT.size  # 16
HEADER_BITS = HEADER_BYTES * 8  # 128
MAX_SUPPORTED_LSB = 8

INTERPOLATIONS = {
    "nearest": cv2.INTER_NEAREST,
    "linear": cv2.INTER_LINEAR,
    "cubic": cv2.INTER_CUBIC,
    "area": cv2.INTER_AREA,
    "lanczos": cv2.INTER_LANCZOS4,
}


@dataclass(frozen=True)
class EmbedResult:
    stego_rgb: np.ndarray  # (H'_c, W'_c, 3) uint8 stego image
    cover_used_rgb: np.ndarray  # same shape as stego_rgb: reference for MSE/PSNR/SSIM (BM-07)
    num_lsb: int  # LSBs actually used for the payload (1..max_lsb)
    secret_shape: tuple[int, int]
    ciphertext_len: int
    was_scaled_up: bool


# --------------------------------------------------------------------------- header
def pack_header(num_lsb: int, secret_shape: tuple[int, int], ciphertext_len: int) -> bytes:
    """Serialize the 16-byte header (magic, version, num_lsb, H_s, W_s, length, CRC16)."""
    h, w = int(secret_shape[0]), int(secret_shape[1])
    if not 1 <= num_lsb <= MAX_SUPPORTED_LSB:
        raise ValueError(f"num_lsb must be in 1..{MAX_SUPPORTED_LSB}, got {num_lsb}")
    if not (1 <= h <= 0xFFFF and 1 <= w <= 0xFFFF):
        raise ValueError(f"secret_shape must be within 1..65535, got {secret_shape}")
    if not 0 <= ciphertext_len <= 0xFFFFFFFF:
        raise ValueError(f"ciphertext_len out of range: {ciphertext_len}")
    body = _HEADER_BODY.pack(MAGIC, VERSION, num_lsb, h, w, ciphertext_len)
    return body + struct.pack(">H", zlib.crc32(body) & 0xFFFF)


def unpack_header(header: bytes) -> tuple[int, tuple[int, int], int]:
    """Parse and validate a header; returns ``(num_lsb, (H_s, W_s), ciphertext_len)``."""
    if len(header) != HEADER_BYTES:
        raise ValueError(f"header must be {HEADER_BYTES} bytes, got {len(header)}")
    magic, version, num_lsb, h, w, ct_len, crc = HEADER_STRUCT.unpack(header)
    if magic != MAGIC:
        raise ValueError(f"bad magic {magic!r}: image carries no HCST payload")
    if crc != zlib.crc32(header[:14]) & 0xFFFF:
        raise ValueError("header CRC16 mismatch: stego image corrupted")
    if version != VERSION:
        raise ValueError(f"unsupported header version {version}")
    if not 1 <= num_lsb <= MAX_SUPPORTED_LSB:
        raise ValueError(f"invalid num_lsb {num_lsb} in header")
    if h == 0 or w == 0:
        raise ValueError(f"invalid secret shape {(h, w)} in header")
    return num_lsb, (h, w), ct_len


# ----------------------------------------------------------------------- bit helpers
def _bytes_to_bits(data: bytes) -> np.ndarray:
    """MSB-first bit array (uint8 0/1)."""
    return np.unpackbits(np.frombuffer(data, dtype=np.uint8))


def _write_lsb(values: np.ndarray, bits: np.ndarray, k: int) -> np.ndarray:
    """Write ``bits`` into the k low bits of ``values`` (one group of k bits per value)."""
    n = values.size
    groups = np.zeros(n * k, dtype=np.uint8)
    groups[: bits.size] = bits  # zero-pad the last group (<= k-1 bits)
    weights = (1 << np.arange(k - 1, -1, -1)).astype(np.uint8)  # MSB-first within a group
    symbols = (groups.reshape(n, k) * weights).sum(axis=1, dtype=np.uint16).astype(np.uint8)
    keep = np.uint8(0xFF ^ ((1 << k) - 1))
    return (values & keep) | symbols


def _read_lsb(values: np.ndarray, k: int, n_bits: int) -> np.ndarray:
    """Inverse of ``_write_lsb``: first ``n_bits`` bits stored in the k low bits."""
    shifts = np.arange(k - 1, -1, -1, dtype=np.uint8)
    bits = (values[:, None] >> shifts) & np.uint8(1)
    return bits.reshape(-1)[:n_bits]


# ------------------------------------------------------------------------- capacity
def payload_capacity_bits(num_channels: int, num_lsb: int) -> int:
    """Payload bits available after the 128-channel header region."""
    return max(num_channels - HEADER_BITS, 0) * num_lsb


def choose_num_lsb(num_channels: int, payload_bits: int, max_lsb: int) -> int | None:
    """Smallest k in 1..max_lsb that fits the payload, or None if it needs a scale-up."""
    ks = np.arange(1, max_lsb + 1)
    fits = payload_bits <= max(num_channels - HEADER_BITS, 0) * ks
    return int(ks[np.argmax(fits)]) if fits.any() else None


def scaled_cover_size(h: int, w: int, payload_bits: int, max_lsb: int) -> tuple[int, int]:
    """Minimal isotropic up-scaling so the payload fits at ``max_lsb`` (BM-07)."""
    m_req = math.ceil(payload_bits / max_lsb) + HEADER_BITS
    s = math.sqrt(m_req / (h * w * 3))
    new_h, new_w = math.ceil(h * s), math.ceil(w * s)
    if 3 * new_h * new_w < m_req:  # guard against float rounding
        if new_h <= new_w:
            new_h += 1
        else:
            new_w += 1
    if 3 * new_h * new_w < m_req:
        raise RuntimeError("scale-up size computation failed")
    return new_h, new_w


# ----------------------------------------------------------------------- public API
def embed(
    cover_rgb: np.ndarray,
    ciphertext: bytes,
    secret_shape: tuple[int, int],
    *,
    max_lsb: int = 3,
    interpolation: str = "cubic",
) -> EmbedResult:
    """Hide ``ciphertext`` (plus header) in ``cover_rgb``; never modifies the input."""
    cover = np.asarray(cover_rgb)
    if cover.dtype != np.uint8 or cover.ndim != 3 or cover.shape[2] != 3:
        raise ValueError(f"cover must be (H, W, 3) uint8, got {cover.shape} {cover.dtype}")
    if not 1 <= max_lsb <= MAX_SUPPORTED_LSB:
        raise ValueError(f"max_lsb must be in 1..{MAX_SUPPORTED_LSB}, got {max_lsb}")
    interp = INTERPOLATIONS.get(str(interpolation).lower())
    if interp is None:
        raise ValueError(f"unknown interpolation {interpolation!r}; use {sorted(INTERPOLATIONS)}")

    ct_len = len(ciphertext)
    payload_bits = 8 * ct_len
    h_c, w_c = cover.shape[:2]

    num_lsb = choose_num_lsb(cover.size, payload_bits, max_lsb)
    if num_lsb is None:
        num_lsb = max_lsb
        new_h, new_w = scaled_cover_size(h_c, w_c, payload_bits, max_lsb)
        cover_used = cv2.resize(cover, (new_w, new_h), interpolation=interp)
        was_scaled_up = True
    else:
        cover_used = cover.copy()
        was_scaled_up = False
    cover_used = np.ascontiguousarray(cover_used, dtype=np.uint8)

    header = pack_header(num_lsb, secret_shape, ct_len)
    stego = cover_used.copy()
    flat = stego.reshape(-1)  # view (C-contiguous)
    flat[:HEADER_BITS] = _write_lsb(flat[:HEADER_BITS], _bytes_to_bits(header), 1)

    n_used = math.ceil(payload_bits / num_lsb)
    if n_used:
        region = flat[HEADER_BITS : HEADER_BITS + n_used]
        flat[HEADER_BITS : HEADER_BITS + n_used] = _write_lsb(
            region, _bytes_to_bits(ciphertext), num_lsb
        )

    return EmbedResult(
        stego_rgb=stego,
        cover_used_rgb=cover_used,
        num_lsb=num_lsb,
        secret_shape=(int(secret_shape[0]), int(secret_shape[1])),
        ciphertext_len=ct_len,
        was_scaled_up=was_scaled_up,
    )


def extract(stego_rgb: np.ndarray) -> tuple[bytes, tuple[int, int], int]:
    """Blind extraction: returns ``(ciphertext, secret_shape, num_lsb)`` from the image alone.

    Raises ValueError for images smaller than 128 channel values, a wrong magic, a CRC16
    mismatch, or a header whose payload would run past the end of the image.
    """
    stego = np.asarray(stego_rgb)
    if stego.dtype != np.uint8:
        raise ValueError(f"stego image must be uint8, got {stego.dtype}")
    flat = np.ascontiguousarray(stego).reshape(-1)
    if flat.size < HEADER_BITS:
        raise ValueError(f"image has {flat.size} channel values, fewer than {HEADER_BITS}")

    header = np.packbits(_read_lsb(flat[:HEADER_BITS], 1, HEADER_BITS)).tobytes()
    num_lsb, secret_shape, ct_len = unpack_header(header)

    payload_bits = 8 * ct_len
    n_used = math.ceil(payload_bits / num_lsb)
    if HEADER_BITS + n_used > flat.size:
        raise ValueError(
            f"header declares {ct_len} bytes at {num_lsb} LSB, exceeding image capacity"
        )
    bits = _read_lsb(flat[HEADER_BITS : HEADER_BITS + n_used], num_lsb, payload_bits)
    return np.packbits(bits).tobytes(), secret_shape, num_lsb
```

### SOURCES/src/ui/__init__.py

- **Vị trí:** `SOURCES/src/ui/__init__.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 5  |  **File 70/88**

```python
"""Offline Tkinter desktop UI (Phase 6A). Only composes the Phase 1–4 core; never modifies it."""

from src.ui.app_window import CT204App, launch_app

__all__ = ["CT204App", "launch_app"]
```

### SOURCES/src/ui/app_window.py

- **Vị trí:** `SOURCES/src/ui/app_window.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 156  |  **File 71/88**

```python
"""Main window ``CT204App``: header banner, 4-tab ``ttk.Notebook`` and a status bar."""

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import messagebox, ttk
from typing import Any

from src.ui.resources import CONFIG_RELATIVE, is_frozen, load_ui_config
from src.ui.tabs.tab_benchmark import BenchmarkTab
from src.ui.tabs.tab_compare import CompareTab
from src.ui.tabs.tab_decrypt import DecryptTab
from src.ui.tabs.tab_encrypt import EncryptTab
from src.ui.theme import COLORS, FONTS, apply_theme, enable_windows_dpi_awareness
from src.ui.worker import TaskRunner

WINDOW_TITLE = "CT204 — Hybrid Crypto-Steganography Framework (3DES · AES · Chaotic + Multi-LSB)"
DEFAULT_SIZE = (1360, 840)
MIN_SIZE = (1060, 680)
STATUS_TONES = {"info": COLORS["text"], "ok": COLORS["ok"], "bad": COLORS["bad"],
                "warn": COLORS["warn"]}


class CT204App:
    def __init__(self, root: tk.Tk | tk.Toplevel, cfg: dict[str, Any] | None = None, *,
                 quiet_dialogs: bool = False) -> None:
        self.root = root
        self.cfg = cfg if cfg is not None else load_ui_config()
        self.quiet_dialogs = quiet_dialogs
        self.colors = COLORS
        self.last_dialog: tuple[str, str, str] | None = None
        self.style = apply_theme(root)

        root.title(WINDOW_TITLE)
        root.minsize(*MIN_SIZE)
        self._center_window()

        self._build_header()
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=(6, 0))
        self._build_status_bar()
        self.runner = TaskRunner(root, on_busy_change=self._on_busy)

        self.tab_encrypt = EncryptTab(self.notebook, self)
        self.tab_decrypt = DecryptTab(self.notebook, self)
        self.tab_compare = CompareTab(self.notebook, self)
        self.tab_benchmark = BenchmarkTab(self.notebook, self)
        self.tabs = {"encrypt": self.tab_encrypt, "decrypt": self.tab_decrypt,
                     "compare": self.tab_compare, "benchmark": self.tab_benchmark}
        self.notebook.add(self.tab_encrypt, text="🔐 1. Mã hóa & Giấu tin")
        self.notebook.add(self.tab_decrypt, text="🔓 2. Giải mã & Tamper Lab")
        self.notebook.add(self.tab_compare, text="⚖ 3. So sánh 3 Thuật toán")
        self.notebook.add(self.tab_benchmark, text="📊 4. Dashboard 8.000 ảnh")
        self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_changed)
        root.protocol("WM_DELETE_WINDOW", self.close)

        mode = " (.exe)" if is_frozen() else ""
        self.set_status(f"Sẵn sàng — Đã nạp cấu hình {CONFIG_RELATIVE.as_posix()}{mode}")

    # ----------------------------------------------------------------------- layout
    def _center_window(self) -> None:
        self.root.update_idletasks()
        sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        w = min(DEFAULT_SIZE[0], max(MIN_SIZE[0], sw - 40))
        h = min(DEFAULT_SIZE[1], max(MIN_SIZE[1], sh - 80))
        x = max(0, (sw - w) // 2)
        y = max(0, (sh - h) // 2 - 20)
        self.root.geometry(f"{w}x{h}+{x}+{y}")

    def _build_header(self) -> None:
        header = tk.Frame(self.root, background=COLORS["navy"], padx=16, pady=10)
        header.pack(fill="x")
        tk.Label(header, text="Hybrid Crypto-Steganography Framework for Secure Image Transfer",
                 background=COLORS["navy"], foreground="white", font=FONTS["title"]).pack(anchor="w")
        tk.Label(header, text="CT204 — An toàn Thông tin · Tái hiện Raut et al., ICITSC 2025 · "
                 "3DES-192 · AES-128 · Chaotic (Logistic + ECC) + Multi-LSB · Offline 100%",
                 background=COLORS["navy"], foreground=COLORS["header_sub"],
                 font=FONTS["subtitle"]).pack(anchor="w")

    def _build_status_bar(self) -> None:
        bar = tk.Frame(self.root, background=COLORS["card"], highlightbackground=COLORS["border"],
                       highlightthickness=1, padx=10, pady=4)
        bar.pack(fill="x", side="bottom")
        self.status_label = tk.Label(bar, text="", anchor="w", background=COLORS["card"],
                                     foreground=COLORS["text"], font=FONTS["body"])
        self.status_label.pack(side="left", fill="x", expand=True)
        # shown only while a background task runs (an idle indeterminate bar looks "busy")
        self.progress = ttk.Progressbar(bar, mode="indeterminate", length=180)

    # --------------------------------------------------------------------- helpers
    def set_status(self, message: str, tone: str = "info") -> None:
        self.status_label.configure(text=message, foreground=STATUS_TONES.get(tone, COLORS["text"]))

    def _on_busy(self, busy: bool) -> None:
        if busy:
            self.progress.pack(side="right")
            self.progress.start(12)
        else:
            self.progress.stop()
            self.progress.pack_forget()

    def show_error(self, title: str, message: str) -> None:
        self.last_dialog = ("error", title, message)
        if self.quiet_dialogs:
            return
        messagebox.showerror(title, message, parent=self.root)

    def show_info(self, title: str, message: str) -> None:
        self.last_dialog = ("info", title, message)
        if self.quiet_dialogs:
            return
        messagebox.showinfo(title, message, parent=self.root)

    def select_tab(self, name: str) -> None:
        self.notebook.select(self.tabs[name])

    def _on_tab_changed(self, _event: tk.Event | None = None) -> None:
        try:
            current = self.notebook.nametowidget(self.notebook.select())
        except (KeyError, tk.TclError):
            return
        on_show = getattr(current, "on_show", None)
        if callable(on_show):
            on_show()

    def close(self) -> None:
        self.runner.shutdown()
        try:
            self.root.destroy()
        except tk.TclError:
            pass


def launch_app(argv: list[str] | None = None) -> int:
    """Create the Tk root, build ``CT204App`` and run the main loop.

    ``--smoke`` builds every tab, runs one idle cycle and exits (headless startup check).
    """
    args = list(sys.argv[1:] if argv is None else argv)
    smoke = "--smoke" in args
    if not smoke:
        enable_windows_dpi_awareness()
    root = tk.Tk()
    if smoke:
        root.withdraw()
    app = CT204App(root, quiet_dialogs=smoke)
    if smoke:
        root.update_idletasks()
        root.update()
        for name in ("decrypt", "compare", "benchmark", "encrypt"):
            app.select_tab(name)
            root.update_idletasks()
        root.after(300, app.close)
    root.mainloop()
    return 0
```

### SOURCES/src/ui/controller.py

- **Vị trí:** `SOURCES/src/ui/controller.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 835  |  **File 72/88**

```python
"""UI business layer: pure Python, independent of Tk windows (unit-testable).

It only *composes* the Phase 1–4 core (crypto, stego, pipeline, metrics); it never changes it.
"""

from __future__ import annotations

import hashlib
import math
import zlib
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import cv2
import numpy as np
import pandas as pd

from src.crypto import (
    AESCipher,
    BaseCipher,
    ChaoticCipher,
    DES3Cipher,
    ciphertext_to_image_view,
    create_cipher,
    derive_bytes,
)
from src.pipeline import PipelineResult, read_gray, read_rgb, run_pipeline, save_gray_png, save_stego_png
from src.stego.lsb import HEADER_BITS, HEADER_STRUCT, MAGIC, MAX_SUPPORTED_LSB, VERSION, extract

# ------------------------------------------------------------------------- constants
CIPHER_ORDER: tuple[str, ...] = ("3des", "aes", "chaotic")
CIPHER_LABELS = {
    "3des": "3DES-192 (CBC)",
    "aes": "AES-128 (CBC)",
    "chaotic": "Chaotic (Logistic + ECC)",
}
_ALIASES = {"3des": "3des", "des3": "3des", "aes": "aes", "chaotic": "chaotic"}

KEY_MODE_PAPER = "paper_default"
KEY_MODE_PASSPHRASE = "passphrase"
KEY_MODES = (KEY_MODE_PAPER, KEY_MODE_PASSPHRASE)
KEY_MODE_LABELS = {
    KEY_MODE_PAPER: "Chuẩn bài báo (Seed 2025)",
    KEY_MODE_PASSPHRASE: "Mật khẩu tùy chỉnh (Passphrase)",
}

TABLE2_SECRET_SIZE = (156, 156)  # BM-01: fills ~99.1% of the 1-LSB capacity of 256×256×3
MATLAB_COINS_SHAPE = (246, 300)

# Bit of the header flipped by the "flip_header_bit" tamper. The spec text mentions flat[16],
# but bit 16 is the MSB of header byte 2 (inside the magic "HCST"), so the magic would break
# instead of the CRC. Bit 87 is the LSB of byte 10 (ciphertext_len), inside the CRC-protected
# bytes 4..13: the magic stays "HCST" and the CRC-16 check fails, as the demo intends.
HEADER_TAMPER_BIT = 87
PAYLOAD_FLIP_FRACTION = 0.01
GAUSSIAN_SIGMA = 2.0
TAMPER_SEED = 2025

# Raut et al., ICITSC 2025, Table 2 (averages over 8,000 Linnaeus 5 images).
# The paper reports a single "Avg. Entropy" column; it is used for both entropy rows.
PAPER_TABLE2_REFERENCE: dict[str, dict[str, float]] = {
    "3des": {"mse": 0.499975, "psnr": 51.15389, "ssim": 0.998495, "enc_time_s": 0.003552,
             "npcr_enc": 99.59214, "uaci_enc": 30.80843, "corr_enc": 0.00032,
             "entropy_stego": 7.047627, "entropy_enc": 7.047627},
    "aes": {"mse": 0.500006, "psnr": 51.15373, "ssim": 0.998494, "enc_time_s": 0.000601,
            "npcr_enc": 99.61924, "uaci_enc": 30.81756, "corr_enc": -0.00407,
            "entropy_stego": 7.047762, "entropy_enc": 7.047762},
    "chaotic": {"mse": 0.499321, "psnr": 51.14436, "ssim": 0.998099, "enc_time_s": 3.62e-05,
                "npcr_enc": 99.63957, "uaci_enc": 30.96067, "corr_enc": -0.00984,
                "entropy_stego": 6.952836, "entropy_enc": 6.952836},
}
TABLE2_METRICS: tuple[tuple[str, str], ...] = (
    ("mse", "MSE"),
    ("psnr", "PSNR (dB)"),
    ("ssim", "SSIM"),
    ("enc_time_s", "EncTime (s)"),
    ("npcr_enc", "NPCR (%)"),
    ("uaci_enc", "UACI (%)"),
    ("corr_enc", "Correlation"),
    ("entropy_stego", "Entropy Stego"),
    ("entropy_enc", "Entropy Cipher"),
)


# ----------------------------------------------------------------------- key modes
def canonical_cipher_name(name: str) -> str:
    canonical = _ALIASES.get(str(name).strip().lower())
    if canonical is None:
        raise ValueError(f"Thuật toán không hợp lệ: {name!r} (chọn 3des, aes hoặc chaotic)")
    return canonical


def _passphrase_digest(cipher: str, passphrase: str | None) -> bytes:
    if passphrase is None or not str(passphrase).strip():
        raise ValueError("Mật khẩu (passphrase) không được để trống.")
    return hashlib.sha256(f"ct204-ui:{cipher}:{passphrase}".encode("utf-8")).digest()


def build_ui_cipher(
    cipher_name: str,
    cfg: dict[str, Any],
    *,
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    cache_chaotic_mask: bool = False,
) -> BaseCipher:
    """Cipher for the UI in one of two key modes (spec §3.2).

    - ``paper_default``: exactly ``create_cipher`` (bit-identical to the CLI scripts).
    - ``passphrase``: every cipher's key stream is derived from SHA-256 of the passphrase.
    """
    name = canonical_cipher_name(cipher_name)
    if key_mode == KEY_MODE_PAPER:
        return create_cipher(name, cfg, cache_chaotic_mask=cache_chaotic_mask)
    if key_mode != KEY_MODE_PASSPHRASE:
        raise ValueError(f"Chế độ khóa không hợp lệ: {key_mode!r}")

    digest = _passphrase_digest(name, passphrase)
    seed_int = int.from_bytes(digest[:8], "big")
    if name == "3des":
        iv = derive_bytes(seed_int, 8, "ui:3des:iv")
        for attempt in range(64):
            try:
                return DES3Cipher(derive_bytes(seed_int, 24, f"ui:3des:key:{attempt}"), iv)
            except ValueError:
                continue  # degenerate 3DES key, try the next candidate
        raise RuntimeError("Không dẫn xuất được khóa 3DES hợp lệ từ mật khẩu.")
    if name == "aes":
        return AESCipher(derive_bytes(seed_int, 16, "ui:aes:key"),
                         derive_bytes(seed_int, 16, "ui:aes:iv"))
    x0 = 0.1 + 0.8 * (int.from_bytes(digest[8:16], "big") / 2**64)
    r = float(cfg["crypto"]["chaotic"]["r"])
    return ChaoticCipher(x0=x0, r=r, ecc_seed=int(seed_int & 0x7FFFFFFF),
                         cache_mask=cache_chaotic_mask)


def mutate_passphrase(passphrase: str) -> str:
    """Change exactly one character (the last one) — for the wrong-key demo."""
    if not passphrase:
        return "x"
    last = passphrase[-1]
    changed = chr(ord(last) ^ 1)
    if not changed.isprintable() or changed.isspace():
        changed = "a" if last != "a" else "b"
    return passphrase[:-1] + changed


def build_wrong_key_cipher(
    cipher_name: str,
    cfg: dict[str, Any],
    *,
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    cache_chaotic_mask: bool = False,
) -> tuple[BaseCipher, str]:
    """A deliberately wrong key of the same cipher, plus a Vietnamese description."""
    name = canonical_cipher_name(cipher_name)
    if key_mode == KEY_MODE_PASSPHRASE:
        wrong = mutate_passphrase(str(passphrase or ""))
        cipher = build_ui_cipher(name, cfg, key_mode=KEY_MODE_PASSPHRASE, passphrase=wrong,
                                 cache_chaotic_mask=cache_chaotic_mask)
        return cipher, f"Mật khẩu lệch đúng 1 ký tự: “{wrong}”"
    seed = int(cfg["crypto"]["key_seed"])
    cipher = create_cipher(name, cfg, seed_offset=1, cache_chaotic_mask=cache_chaotic_mask)
    if name == "chaotic":
        ecc = int(cfg["crypto"]["chaotic"]["ecc_seed"])
        return cipher, f"ECC seed {ecc + 1} thay vì {ecc}"
    return cipher, f"Khóa dẫn xuất từ seed {seed + 1} thay vì {seed}"


# -------------------------------------------------------------------------- images
def normalize_cover(cover_rgb: np.ndarray, cfg: dict[str, Any]) -> np.ndarray:
    """Resize the cover to ``stego.cover_size`` (256×256 in the paper) with INTER_AREA."""
    h, w = (int(v) for v in cfg["stego"]["cover_size"])
    if cover_rgb.shape[:2] == (h, w):
        return np.ascontiguousarray(cover_rgb, dtype=np.uint8)
    return np.ascontiguousarray(cv2.resize(cover_rgb, (w, h), interpolation=cv2.INTER_AREA))


def resize_secret(secret_gray: np.ndarray, size: tuple[int, int] | None) -> np.ndarray:
    if size is None or tuple(secret_gray.shape[:2]) == tuple(size):
        return np.ascontiguousarray(secret_gray, dtype=np.uint8)
    h, w = int(size[0]), int(size[1])
    if h <= 0 or w <= 0:
        raise ValueError(f"Kích thước secret không hợp lệ: {size}")
    return np.ascontiguousarray(cv2.resize(secret_gray, (w, h), interpolation=cv2.INTER_AREA))


def matlab_coins_in_memory() -> np.ndarray:
    """MATLAB-like 246×300 coins image built in RAM (never written to disk)."""
    from skimage import data as skdata

    return np.ascontiguousarray(cv2.resize(
        skdata.coins(), (MATLAB_COINS_SHAPE[1], MATLAB_COINS_SHAPE[0]),
        interpolation=cv2.INTER_AREA))


def sample_cover_path(cfg: dict[str, Any]) -> Path:
    return Path(cfg["paths"]["sample_dir"]) / "cover.jpg"


def load_sample_cover(cfg: dict[str, Any]) -> np.ndarray:
    return read_rgb(sample_cover_path(cfg))


def load_sample_secret(cfg: dict[str, Any]) -> np.ndarray:
    path = Path(cfg["secret"]["path"])
    return read_gray(path) if path.is_file() else matlab_coins_in_memory()


def compute_diff_heatmap(cover_used_rgb: np.ndarray, stego_rgb: np.ndarray,
                         gain: float = 50.0) -> np.ndarray:
    """``|cover − stego| × gain`` clipped to uint8 so LSB-carrying pixels become visible."""
    a = np.asarray(cover_used_rgb)
    b = np.asarray(stego_rgb)
    if a.shape != b.shape:
        raise ValueError(f"Kích thước không khớp: {a.shape} vs {b.shape}")
    diff = np.abs(a.astype(np.int16) - b.astype(np.int16)).astype(np.float32) * float(gain)
    return np.clip(diff, 0, 255).astype(np.uint8)


build_diff_heatmap = compute_diff_heatmap


def compare_images(reference: np.ndarray, candidate: np.ndarray) -> dict[str, Any]:
    """MSE, PSNR, bit error rate and exactness between two equally shaped uint8 images."""
    ref = np.asarray(reference, dtype=np.uint8)
    cand = np.asarray(candidate, dtype=np.uint8)
    if ref.shape != cand.shape:
        raise ValueError(f"Kích thước không khớp: {ref.shape} vs {cand.shape}")
    diff = ref.astype(np.float64) - cand.astype(np.float64)
    mse = float(np.mean(diff * diff))
    psnr = float("inf") if mse == 0.0 else 10.0 * math.log10(255.0**2 / mse)
    bit_errors = int(np.unpackbits(np.bitwise_xor(ref, cand).reshape(-1)).sum())
    return {"mse": mse, "psnr": psnr, "bit_error_rate": bit_errors / (ref.size * 8),
            "is_exact": bool(np.array_equal(ref, cand))}


# ------------------------------------------------------------------- encrypt flow
@dataclass
class EncryptWorkflowResult:
    cipher_name: str
    key_mode: str
    pipeline: PipelineResult
    diff_heatmap: np.ndarray
    cover_input_shape: tuple[int, ...]
    diff_gain: float = 50.0

    @property
    def cipher_label(self) -> str:
        return CIPHER_LABELS[self.cipher_name]

    @property
    def metrics(self) -> dict[str, float]:
        return self.pipeline.metrics

    @property
    def stego_rgb(self) -> np.ndarray:
        return self.pipeline.stego_rgb

    @property
    def cover_used_rgb(self) -> np.ndarray:
        return self.pipeline.cover_used_rgb

    @property
    def secret_gray(self) -> np.ndarray:
        return self.pipeline.secret

    @property
    def encrypted_view(self) -> np.ndarray:
        return self.pipeline.encrypted_view

    @property
    def recovered(self) -> np.ndarray:
        return self.pipeline.recovered

    @property
    def num_lsb(self) -> int:
        return self.pipeline.embed.num_lsb

    @property
    def ciphertext_len(self) -> int:
        return len(self.pipeline.ciphertext)

    @property
    def was_scaled_up(self) -> bool:
        return self.pipeline.embed.was_scaled_up

    @property
    def enc_time_s(self) -> float:
        return self.pipeline.enc_time_s

    @property
    def is_exact(self) -> bool:
        return self.pipeline.is_exact


def run_encrypt_workflow(
    cover_rgb: np.ndarray,
    secret_gray: np.ndarray,
    cfg: dict[str, Any],
    *,
    cipher_name: str = "aes",
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    cache_chaotic_mask: bool = False,
    normalize: bool = True,
    secret_size: tuple[int, int] | None = None,
    diff_gain: float = 50.0,
) -> EncryptWorkflowResult:
    """encrypt (timed) → embed → extract → decrypt → metrics, entirely in RAM."""
    name = canonical_cipher_name(cipher_name)
    cipher = build_ui_cipher(name, cfg, key_mode=key_mode, passphrase=passphrase,
                             cache_chaotic_mask=cache_chaotic_mask)
    cover = normalize_cover(cover_rgb, cfg) if normalize else np.ascontiguousarray(cover_rgb)
    secret = resize_secret(secret_gray, secret_size)
    stego_cfg = cfg["stego"]
    result = run_pipeline(
        secret, cover, cipher,
        max_lsb=int(stego_cfg["max_lsb"]),
        interpolation=str(stego_cfg.get("scale_up_interpolation", "cubic")),
        compute_metrics=True, warmup=True,
    )
    return EncryptWorkflowResult(
        cipher_name=name, key_mode=key_mode, pipeline=result,
        diff_heatmap=compute_diff_heatmap(result.cover_used_rgb, result.stego_rgb, diff_gain),
        cover_input_shape=tuple(np.asarray(cover_rgb).shape), diff_gain=diff_gain,
    )


# ---------------------------------------------------------------- header inspector
@dataclass
class HeaderInspection:
    is_valid: bool
    magic_raw: bytes
    version: int | None
    num_lsb: int | None
    secret_shape: tuple[int, int] | None
    ciphertext_len: int | None
    crc_expected: int | None  # CRC-16 recomputed from header bytes 0..13
    crc_actual: int | None  # CRC-16 stored in header bytes 14..15
    error_message: str | None
    raw_header: bytes = b""

    @property
    def magic_text(self) -> str:
        return "".join(chr(b) if 32 <= b < 127 else "·" for b in self.magic_raw)

    @property
    def crc_ok(self) -> bool:
        return self.crc_expected is not None and self.crc_expected == self.crc_actual

    @property
    def status_text(self) -> str:
        return "HỢP LỆ ✅" if self.is_valid else "LỖI TOÀN VẸN ❌"


def inspect_stego_header(stego_rgb: np.ndarray) -> HeaderInspection:
    """Parse the 16-byte header at 1 LSB of ``flat[0:128]`` without raising (spec §3.3)."""
    arr = np.asarray(stego_rgb)
    empty = HeaderInspection(False, b"", None, None, None, None, None, None, None)
    if arr.dtype != np.uint8:
        empty.error_message = f"Ảnh phải là uint8, nhận {arr.dtype}."
        return empty
    flat = np.ascontiguousarray(arr).reshape(-1)
    if flat.size < HEADER_BITS:
        empty.error_message = f"Ảnh quá nhỏ: {flat.size} < {HEADER_BITS} giá trị kênh để chứa Header."
        return empty

    raw = np.packbits(flat[:HEADER_BITS] & 1).tobytes()
    magic, version, num_lsb, h, w, ct_len, crc_stored = HEADER_STRUCT.unpack(raw)
    crc_calc = zlib.crc32(raw[:14]) & 0xFFFF
    if magic != MAGIC:
        return HeaderInspection(
            False, magic, None, None, None, None, None, None,
            f"Sai chữ ký Magic: đọc được {magic!r} thay vì {MAGIC!r} — ảnh không chứa tin "
            "hoặc LSB đã bị phá hủy (nén JPEG / nhiễu).", raw)

    info = HeaderInspection(True, magic, version, num_lsb, (h, w), ct_len, crc_calc, crc_stored,
                            None, raw)
    if crc_calc != crc_stored:
        info.is_valid = False
        info.error_message = (f"CRC-16 mismatch: tính lại 0x{crc_calc:04X} ≠ lưu trong Header "
                              f"0x{crc_stored:04X} — metadata đã bị giả mạo/hỏng.")
    elif version != VERSION:
        info.is_valid = False
        info.error_message = f"Phiên bản Header không hỗ trợ: {version} (cần {VERSION})."
    elif not 1 <= num_lsb <= MAX_SUPPORTED_LSB:
        info.is_valid = False
        info.error_message = f"num_lsb không hợp lệ: {num_lsb}."
    elif h == 0 or w == 0:
        info.is_valid = False
        info.error_message = f"Kích thước secret không hợp lệ: {h}×{w}."
    elif HEADER_BITS + math.ceil(8 * ct_len / num_lsb) > flat.size:
        info.is_valid = False
        info.error_message = (f"Header khai {ct_len:,} byte ở {num_lsb}-LSB, vượt sức chứa ảnh "
                              f"({flat.size:,} kênh).")
    return info


# ------------------------------------------------------------------- decrypt flow
@dataclass
class DecryptWorkflowResult:
    success: bool
    stage: str  # "header" | "extract" | "decrypt" | "ok"
    cipher_name: str
    key_mode: str
    header: HeaderInspection
    message: str
    recovered: np.ndarray | None = None
    raw_corrupted_preview: np.ndarray | None = None
    secret_shape: tuple[int, int] | None = None
    num_lsb: int | None = None
    ciphertext_len: int | None = None
    dec_time_s: float | None = None
    recovery_mse: float | None = None
    recovery_psnr: float | None = None
    bit_error_rate: float | None = None
    is_exact: bool | None = None
    key_description: str = ""
    extra: dict[str, Any] = field(default_factory=dict)

    @property
    def display_image(self) -> np.ndarray | None:
        return self.recovered if self.recovered is not None else self.raw_corrupted_preview


def _raw_block_decrypt(cipher: BaseCipher, ciphertext: bytes) -> bytes | None:
    """CBC decryption WITHOUT unpadding (to show the noise produced by a wrong key)."""
    from Crypto.Cipher import AES, DES3

    if isinstance(cipher, AESCipher):
        module, block = AES, 16
    elif isinstance(cipher, DES3Cipher):
        module, block = DES3, 8
    else:
        return None
    if not ciphertext or len(ciphertext) % block:
        return None
    return module.new(cipher.key, module.MODE_CBC, iv=cipher.iv).decrypt(ciphertext)


def run_decrypt_workflow(
    stego_rgb: np.ndarray,
    cfg: dict[str, Any],
    *,
    cipher_name: str = "aes",
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    reference_secret_gray: np.ndarray | None = None,
    cipher: BaseCipher | None = None,
    key_description: str = "",
    cache_chaotic_mask: bool = False,
) -> DecryptWorkflowResult:
    """extract → decrypt → reshape, reporting failures instead of raising (spec §3.3).

    A wrong key on AES/3DES usually breaks PKCS#7 unpadding; the result then carries
    ``raw_corrupted_preview`` (CBC output without unpad) so the UI can show the noise.
    """
    import time

    name = canonical_cipher_name(cipher.name if cipher is not None else cipher_name)
    header = inspect_stego_header(stego_rgb)
    base = dict(cipher_name=name, key_mode=key_mode, header=header, key_description=key_description)
    if not header.is_valid:
        return DecryptWorkflowResult(success=False, stage="header",
                                     message=header.error_message or "Header không hợp lệ.", **base)
    try:
        ciphertext, shape, num_lsb = extract(stego_rgb)
    except ValueError as exc:
        return DecryptWorkflowResult(success=False, stage="extract", message=str(exc), **base)
    if cipher is None:
        cipher = build_ui_cipher(name, cfg, key_mode=key_mode, passphrase=passphrase,
                                 cache_chaotic_mask=cache_chaotic_mask)
    base.update(secret_shape=shape, num_lsb=num_lsb, ciphertext_len=len(ciphertext))
    h, w = shape

    t0 = time.perf_counter()
    try:
        plaintext = cipher.decrypt(ciphertext)
        error: str | None = None
    except ValueError as exc:
        plaintext, error = None, str(exc)
    dec_time = time.perf_counter() - t0

    out: DecryptWorkflowResult
    if plaintext is not None and len(plaintext) == h * w:
        recovered = np.frombuffer(plaintext, dtype=np.uint8).reshape(h, w).copy()
        out = DecryptWorkflowResult(success=True, stage="ok", recovered=recovered,
                                    dec_time_s=dec_time,
                                    message="Trích xuất & giải mã hoàn tất.", **base)
    else:
        raw = _raw_block_decrypt(cipher, ciphertext)
        preview = None
        source = raw if raw is not None else plaintext
        if source is not None and len(source) >= h * w:
            preview = ciphertext_to_image_view(source, shape)
        if error is not None:
            msg = (f"Lỗi xác thực PKCS#7 padding ({error}) — gần như chắc chắn do SAI KHÓA "
                   "hoặc payload bị sửa: khối CBC cuối giải mã ra rác nên không gỡ được padding.")
        else:
            got = 0 if plaintext is None else len(plaintext)
            msg = (f"Độ dài bản rõ {got:,} byte không khớp kích thước secret {h}×{w} = {h * w:,} "
                   "byte — sai khóa hoặc payload bị sửa.")
        out = DecryptWorkflowResult(success=False, stage="decrypt", message=msg,
                                    raw_corrupted_preview=preview, dec_time_s=dec_time, **base)

    image = out.display_image
    if reference_secret_gray is not None and image is not None:
        ref = np.asarray(reference_secret_gray, dtype=np.uint8)
        if ref.shape == image.shape:
            stats = compare_images(ref, image)
            out.recovery_mse = stats["mse"]
            out.recovery_psnr = stats["psnr"]
            out.bit_error_rate = stats["bit_error_rate"]
            out.is_exact = stats["is_exact"] and out.success
            if out.success and not out.is_exact:
                out.message = ("Giải mã chạy xong nhưng ảnh khác ảnh gốc "
                               f"(MSE = {out.recovery_mse:,.2f}) — sai khóa hoặc payload bị sửa.")
        else:
            out.extra["reference_shape_mismatch"] = (ref.shape, image.shape)
    return out


# --------------------------------------------------------------------- tamper lab
TAMPER_MODES: dict[str, str] = {
    "jpeg_q95": "Nén JPEG chất lượng 95",
    "flip_header_bit": "Đảo 1 bit LSB trong vùng CRC của Header",
    "flip_payload_bits": "Đảo 1% bit LSB của payload",
    "gaussian_noise": "Cộng nhiễu Gaussian σ = 2.0",
}


def simulate_tamper(stego_rgb: np.ndarray, mode: str) -> tuple[np.ndarray, str]:
    """Return a tampered COPY of the stego image (RAM only) and a Vietnamese explanation."""
    src = np.ascontiguousarray(np.asarray(stego_rgb, dtype=np.uint8))
    if src.ndim != 3 or src.shape[2] != 3:
        raise ValueError(f"Ảnh stego phải là (H, W, 3) uint8, nhận {src.shape}")

    if mode == "jpeg_q95":
        ok, buf = cv2.imencode(".jpg", cv2.cvtColor(src, cv2.COLOR_RGB2BGR),
                               [cv2.IMWRITE_JPEG_QUALITY, 95])
        if not ok:
            raise RuntimeError("Nén JPEG thất bại")
        out = cv2.cvtColor(cv2.imdecode(buf, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
        changed = int(np.count_nonzero(out != src))
        return np.ascontiguousarray(out), (
            f"Đã nén JPEG Q=95 ({len(buf):,} byte): {changed:,} giá trị kênh bị thay đổi → "
            "các bit LSB (Header HCST + CRC-16 + payload) bị phá hủy do nén có tổn hao.")

    out = src.copy()
    flat = out.reshape(-1)
    if mode == "flip_header_bit":
        flat[HEADER_TAMPER_BIT] ^= 1
        byte_i, bit_i = divmod(HEADER_TAMPER_BIT, 8)
        return out, (f"Đã đảo 1 bit LSB tại flat[{HEADER_TAMPER_BIT}] (byte {byte_i}, bit {bit_i} "
                     "của Header — trường ciphertext_len). Magic “HCST” còn nguyên nhưng CRC-16 "
                     "phải phát hiện metadata bị giả mạo.")
    if mode == "flip_payload_bits":
        info = inspect_stego_header(src)
        end = flat.size
        if info.is_valid and info.ciphertext_len is not None and info.num_lsb:
            end = min(flat.size, HEADER_BITS + math.ceil(8 * info.ciphertext_len / info.num_lsb))
        region = end - HEADER_BITS
        if region <= 0:
            raise ValueError("Ảnh không có vùng payload để đảo bit.")
        n = max(1, int(round(region * PAYLOAD_FLIP_FRACTION)))
        rng = np.random.default_rng(TAMPER_SEED)
        idx = HEADER_BITS + rng.choice(region, size=n, replace=False)
        flat[idx] ^= 1
        return out, (f"Đã đảo {n:,} bit LSB ({PAYLOAD_FLIP_FRACTION:.0%} vùng payload "
                     f"flat[{HEADER_BITS}:{end}]); Header 16-byte giữ nguyên nên vẫn qua kiểm tra "
                     "CRC, nhưng bản mã đã sai → CBC lan lỗi / ảnh khôi phục bị nhiễu.")
    if mode == "gaussian_noise":
        rng = np.random.default_rng(TAMPER_SEED)
        noisy = src.astype(np.float64) + rng.normal(0.0, GAUSSIAN_SIGMA, size=src.shape)
        out = np.clip(np.rint(noisy), 0, 255).astype(np.uint8)
        changed = int(np.count_nonzero(out != src))
        return out, (f"Đã cộng nhiễu Gaussian σ = {GAUSSIAN_SIGMA} (seed {TAMPER_SEED}): "
                     f"{changed:,} giá trị kênh thay đổi → kênh giấu tin LSB vốn mong manh "
                     "(fragile) bị phá vỡ.")
    raise ValueError(f"Chế độ tấn công không hỗ trợ: {mode!r} (chọn {', '.join(TAMPER_MODES)})")


simulate_attack = simulate_tamper


# ---------------------------------------------------------------- compare 3 ciphers
COMPARE_COLUMNS: tuple[str, ...] = (
    "Thuật toán", "num_lsb", "Cover Used", "MSE", "PSNR (dB)", "SSIM", "EncTime (µs)",
    "Tăng tốc so với 3DES (×)", "NPCR_enc (%)", "UACI_enc (%)", "Corr_enc", "Entropy_stego",
    "Entropy_enc", "Khôi phục (MSE=0)",
)


@dataclass
class CompareWorkflowResult:
    results: dict[str, EncryptWorkflowResult]
    table: pd.DataFrame
    cover_rgb: np.ndarray
    secret_gray: np.ndarray
    key_mode: str

    def panels(self) -> dict[str, tuple[np.ndarray, np.ndarray]]:
        return {n: (r.encrypted_view, r.stego_rgb) for n, r in self.results.items()}

    def enc_times(self) -> dict[str, float]:
        return {n: r.enc_time_s for n, r in self.results.items()}

    def recovered(self) -> dict[str, np.ndarray]:
        return {n: r.recovered for n, r in self.results.items()}

    def metrics_frame(self) -> pd.DataFrame:
        rows = []
        for n, r in self.results.items():
            row: dict[str, Any] = {"cipher": n, "secret_h": r.secret_gray.shape[0],
                                   "secret_w": r.secret_gray.shape[1],
                                   "cover_used_h": r.cover_used_rgb.shape[0],
                                   "cover_used_w": r.cover_used_rgb.shape[1],
                                   "num_lsb": r.num_lsb, "was_scaled_up": r.was_scaled_up,
                                   "exact_recovery": r.is_exact, "key_mode": r.key_mode}
            row.update(r.metrics)
            rows.append(row)
        return pd.DataFrame(rows)


def build_compare_table(results: Mapping[str, EncryptWorkflowResult]) -> pd.DataFrame:
    ref = results["3des"].enc_time_s if "3des" in results else None
    rows = []
    for name, r in results.items():
        m = r.metrics
        h, w = r.cover_used_rgb.shape[:2]
        rows.append({
            "Thuật toán": CIPHER_LABELS[name],
            "num_lsb": r.num_lsb,
            "Cover Used": f"{h}×{w}" + (" (scaled)" if r.was_scaled_up else ""),
            "MSE": m["mse"],
            "PSNR (dB)": m["psnr"],
            "SSIM": m["ssim"],
            "EncTime (µs)": r.enc_time_s * 1e6,
            "Tăng tốc so với 3DES (×)": (ref / r.enc_time_s) if ref and r.enc_time_s > 0 else float("nan"),
            "NPCR_enc (%)": m["npcr_enc"],
            "UACI_enc (%)": m["uaci_enc"],
            "Corr_enc": m["corr_enc"],
            "Entropy_stego": m["entropy_stego"],
            "Entropy_enc": m["entropy_enc"],
            "Khôi phục (MSE=0)": "✅" if r.is_exact else "❌",
        })
    return pd.DataFrame(rows, columns=list(COMPARE_COLUMNS))


def run_compare_workflow(
    cover_rgb: np.ndarray,
    secret_gray: np.ndarray,
    cfg: dict[str, Any],
    *,
    ciphers: Iterable[str] = CIPHER_ORDER,
    key_mode: str = KEY_MODE_PAPER,
    passphrase: str | None = None,
    cache_chaotic_mask: bool = True,
    normalize: bool = True,
    secret_size: tuple[int, int] | None = None,
    progress: Callable[[str], None] | None = None,
) -> CompareWorkflowResult:
    """Run the three ciphers one after another on the same cover/secret pair."""
    cover = normalize_cover(cover_rgb, cfg) if normalize else np.ascontiguousarray(cover_rgb)
    secret = resize_secret(secret_gray, secret_size)
    results: dict[str, EncryptWorkflowResult] = {}
    for name in ciphers:
        canonical = canonical_cipher_name(name)
        if progress is not None:
            progress(canonical)
        results[canonical] = run_encrypt_workflow(
            cover, secret, cfg, cipher_name=canonical, key_mode=key_mode, passphrase=passphrase,
            cache_chaotic_mask=cache_chaotic_mask and canonical == "chaotic",
            normalize=False, secret_size=None)
    return CompareWorkflowResult(results=results, table=build_compare_table(results),
                                 cover_rgb=cover, secret_gray=secret, key_mode=key_mode)


def export_compare_bundle(result: CompareWorkflowResult, out_dir: str | Path) -> list[Path]:
    """Write Figure 4, Figure 5, the comparison CSV and per-cipher PNGs to ``out_dir``."""
    from matplotlib.backends.backend_agg import FigureCanvasAgg

    from src.ui import plots

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    fig4 = plots.new_figure((9.5, 7.5))
    FigureCanvasAgg(fig4)
    plots.draw_figure4(fig4, result.cover_rgb, result.secret_gray)
    fig4.savefig(out / "fig4_cover_secret_histograms.png", dpi=150)
    written.append(out / "fig4_cover_secret_histograms.png")
    fig5 = plots.new_figure((12, 9.5))
    FigureCanvasAgg(fig5)
    plots.draw_figure5(fig5, result.panels())
    fig5.savefig(out / "fig5_comparison_grid.png", dpi=150)
    written.append(out / "fig5_comparison_grid.png")
    result.metrics_frame().to_csv(out / "compare_metrics.csv", index=False)
    written.append(out / "compare_metrics.csv")
    written.append(save_stego_png(out / "cover.png", result.cover_rgb))
    written.append(save_gray_png(out / "secret.png", result.secret_gray))
    for name, r in result.results.items():
        written.append(save_stego_png(out / f"{name}_stego.png", r.stego_rgb))
        written.append(save_gray_png(out / f"{name}_encrypted.png", r.encrypted_view))
        written.append(save_gray_png(out / f"{name}_recovered.png", r.recovered))
    return written


# -------------------------------------------------------------------- benchmark
SUMMARY_CSV = "benchmark_summary_table2.csv"
DETAILS_CSV = "benchmark_results.csv"


@dataclass
class BenchmarkBundle:
    summary: pd.DataFrame
    details: pd.DataFrame | None
    summary_path: Path
    details_path: Path | None
    paper_reference: dict[str, dict[str, float]] = field(
        default_factory=lambda: {k: dict(v) for k, v in PAPER_TABLE2_REFERENCE.items()})

    @property
    def ciphers(self) -> list[str]:
        return [str(c) for c in self.summary["cipher"]]

    def ours(self, details: pd.DataFrame | None = None) -> dict[str, dict[str, float]]:
        """Per-cipher averages: from (filtered) details when given, else from the summary."""
        if details is not None and not details.empty:
            out = {}
            for name, sub in details.groupby("cipher", sort=False):
                out[str(name)] = {k: float(sub[k].mean()) for k, _ in TABLE2_METRICS if k in sub}
            return out
        out = {}
        for _, row in self.summary.iterrows():
            out[str(row["cipher"])] = {k: float(row[f"avg_{k}"]) for k, _ in TABLE2_METRICS
                                       if f"avg_{k}" in row}
        return out

    def comparison_table(self, details: pd.DataFrame | None = None) -> pd.DataFrame:
        ours = self.ours(details)
        rows = []
        for name in [c for c in CIPHER_ORDER if c in ours]:
            for key, label in TABLE2_METRICS:
                mine = ours[name].get(key, float("nan"))
                paper = self.paper_reference.get(name, {}).get(key, float("nan"))
                rows.append({"cipher": name, "metric": key, "label": label, "ours": mine,
                             "paper": paper, "delta": mine - paper})
        return pd.DataFrame(rows)

    def filter_details(self, split: str | None = None, class_name: str | None = None) -> pd.DataFrame:
        if self.details is None:
            return pd.DataFrame()
        df = self.details
        if split and split != "all":
            df = df[df["split"] == split]
        if class_name and class_name != "all":
            df = df[df["class_name"] == class_name]
        return df

    def overview(self) -> dict[str, Any]:
        n_images = int(self.summary["n_images"].max()) if "n_images" in self.summary else 0
        runs = int(self.summary["n_images"].sum()) if "n_images" in self.summary else 0
        exact = float(self.summary["exact_recovery_rate"].min()) \
            if "exact_recovery_rate" in self.summary else float("nan")
        config = "—"
        if self.details is not None and not self.details.empty:
            n_images = int(self.details["image_index"].nunique())
            runs = int(len(self.details))
            exact = float(self.details["exact_recovery"].mean())
            h = int(self.details["secret_h"].mode().iloc[0])
            w = int(self.details["secret_w"].mode().iloc[0])
            k = int(self.details["num_lsb"].mode().iloc[0])
            config = f"{h}×{w} ({k}-LSB)"
        return {"n_images": n_images, "n_runs": runs, "exact_rate": exact, "config": config}


def load_benchmark_bundle(
    results_dir: str | Path | None = None,
    *,
    summary_path: str | Path | None = None,
    details_path: str | Path | None = None,
) -> BenchmarkBundle:
    """Load the Table 2 summary (required) and the per-image CSV (optional)."""
    from src.ui.resources import get_resource_root

    base = Path(results_dir) if results_dir is not None else get_resource_root() / "results"
    s_path = Path(summary_path) if summary_path is not None else base / SUMMARY_CSV
    if not s_path.is_file():
        raise FileNotFoundError(f"không tìm thấy file tổng hợp: {s_path}")
    summary = pd.read_csv(s_path)
    if "cipher" not in summary.columns:
        raise ValueError(f"{s_path.name} thiếu cột 'cipher' — không phải file tổng hợp Bảng 2")
    summary["cipher"] = summary["cipher"].astype(str).str.lower()

    d_path = Path(details_path) if details_path is not None else s_path.parent / DETAILS_CSV
    details = None
    if d_path.is_file():
        details = pd.read_csv(d_path)
        details["cipher"] = details["cipher"].astype(str).str.lower()
    else:
        d_path = None
    return BenchmarkBundle(summary=summary, details=details, summary_path=s_path,
                           details_path=d_path)


# ------------------------------------------------------------------------ formatting
def fmt_num(value: Any, digits: int = 4) -> str:
    try:
        v = float(value)
    except (TypeError, ValueError):
        return str(value)
    if math.isnan(v):
        return "—"
    if math.isinf(v):
        return "∞"
    if v != 0 and (abs(v) < 1e-3 or abs(v) >= 1e6):
        return f"{v:.3e}"
    return f"{v:,.{digits}f}"


def fmt_time_us(seconds: float) -> str:
    return f"{seconds * 1e6:,.1f} µs"


def guess_cipher_from_filename(path: str | Path) -> str | None:
    stem = Path(path).stem.lower()
    for name in ("3des", "des3", "aes", "chaotic"):
        if stem.startswith(name + "_") or stem == name:
            return _ALIASES[name]
    return None
```

### SOURCES/src/ui/plots.py

- **Vị trí:** `SOURCES/src/ui/plots.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 203  |  **File 73/88**

```python
"""Pure ``matplotlib.figure.Figure`` painters shared by the tabs and the exporters.

No ``pyplot`` and no backend switching: every function receives a ``Figure`` and draws on it,
so the same code renders inside Tk (``FigureCanvasTkAgg``) or saves to PNG (``savefig``).
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import numpy as np
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.figure import Figure

from src.ui.theme import CIPHER_COLORS, COLORS, HIST_COLOR, PAPER_COLOR

CIPHER_TITLES = {
    "3des": "3DES-LSB",
    "aes": "AES-LSB",
    "chaotic": "Chaotic + PRNG Masking",
}


def new_figure(figsize: tuple[float, float], dpi: int = 100) -> Figure:
    return Figure(figsize=figsize, dpi=dpi, facecolor="white")


def _style_axes(ax: Axes) -> None:
    ax.tick_params(labelsize=8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def plot_hist256(ax: Axes, img: np.ndarray, title: str, *, color: str = HIST_COLOR) -> None:
    """256-bin histogram of ``img.ravel()`` (RGB channels pooled, BM-10)."""
    counts = np.bincount(np.asarray(img, dtype=np.uint8).reshape(-1), minlength=256)
    ax.bar(np.arange(256), counts, width=1.0, color=color, edgecolor="none")
    ax.set_xlim(-0.5, 255.5)
    ax.set_title(title, fontsize=9, fontweight="bold", color=COLORS["navy"])
    _style_axes(ax)


def draw_triple_histograms(fig: Figure, cover: np.ndarray, encrypted_view: np.ndarray,
                           stego: np.ndarray) -> None:
    axes = fig.subplots(1, 3)
    plot_hist256(axes[0], cover, "Cover Histogram")
    plot_hist256(axes[1], encrypted_view, "Encrypted Secret Histogram")
    plot_hist256(axes[2], stego, "Stego Histogram")
    fig.tight_layout()


def draw_figure4(fig: Figure, cover: np.ndarray, secret: np.ndarray) -> None:
    """Paper Figure 4: cover + secret and their 256-bin histograms."""
    axes = fig.subplots(2, 2)
    axes[0, 0].imshow(cover)
    axes[0, 0].set_title(f"Sample Cover Image ({cover.shape[0]}×{cover.shape[1]})", fontsize=9,
                         fontweight="bold")
    axes[0, 1].imshow(secret, cmap="gray", vmin=0, vmax=255)
    axes[0, 1].set_title(f"Secret Image ({secret.shape[0]}×{secret.shape[1]})", fontsize=9,
                         fontweight="bold")
    for ax in axes[0]:
        ax.axis("off")
    plot_hist256(axes[1, 0], cover, "Cover Histogram")
    plot_hist256(axes[1, 1], secret, "Histogram of Original Secret")
    fig.tight_layout()


def draw_figure5(fig: Figure, panels: Mapping[str, tuple[np.ndarray, np.ndarray]]) -> None:
    """Paper Figure 5: columns = ciphers; rows = encrypted image, its histogram, stego histogram.

    ``panels`` maps cipher name -> ``(encrypted_view, stego_rgb)``.
    """
    names = list(panels)
    axes = fig.subplots(3, len(names), squeeze=False)
    for col, name in enumerate(names):
        enc, stego = panels[name]
        title = CIPHER_TITLES.get(name, name.upper())
        axes[0, col].imshow(enc, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
        axes[0, col].set_title(f"{title}\nEncrypted Secret Image", fontsize=9, fontweight="bold",
                               color=COLORS["navy"])
        axes[0, col].axis("off")
        plot_hist256(axes[1, col], enc, "Histogram of Encrypted Secret")
        plot_hist256(axes[2, col], stego, "Stego Histogram")
    fig.tight_layout()


def draw_speed_and_recovered(fig: Figure, enc_times_s: Mapping[str, float],
                             recovered: Mapping[str, np.ndarray]) -> None:
    """Horizontal EncTime bars (log µs, × faster vs 3DES) next to the recovered secrets."""
    names = list(enc_times_s)
    grid = fig.add_gridspec(len(names), 2, width_ratios=[1.6, 1.0])
    ax = fig.add_subplot(grid[:, 0])
    us = np.array([max(enc_times_s[n], 1e-9) * 1e6 for n in names])
    ref = enc_times_s.get("3des")
    y = np.arange(len(names))
    ax.barh(y, us, color=[CIPHER_COLORS.get(n, COLORS["blue"]) for n in names])
    ax.set_yticks(y, [CIPHER_TITLES.get(n, n) for n in names], fontsize=9)
    ax.invert_yaxis()
    ax.set_xscale("log")
    ax.set_xlabel("EncTime (µs, thang log)", fontsize=9)
    ax.set_title("Tốc độ mã hóa", fontsize=10, fontweight="bold", color=COLORS["navy"])
    for i, n in enumerate(names):
        label = f"{us[i]:,.1f} µs"
        if ref:
            label += f"  (×{ref / max(enc_times_s[n], 1e-12):.1f})"
        ax.text(us[i], i, "  " + label, va="center", fontsize=8)
    ax.set_xlim(us.min() / 3, us.max() * 30)
    _style_axes(ax)
    for i, n in enumerate(names):
        rax = fig.add_subplot(grid[i, 1])
        img = recovered.get(n)
        if img is not None:
            rax.imshow(img, cmap="gray", vmin=0, vmax=255)
        rax.set_title(f"{CIPHER_TITLES.get(n, n)} — khôi phục", fontsize=8)
        rax.axis("off")
    fig.tight_layout()


# ----------------------------------------------------------------------- benchmark
_PAPER_VS_OURS_PANELS: Sequence[tuple[str, str, bool]] = (
    ("psnr", "PSNR (dB)", False),
    ("npcr_enc", "NPCR (%)", False),
    ("uaci_enc", "UACI (%)", False),
    ("enc_time_s", "EncTime (µs, log)", True),
)


def draw_paper_vs_ours(fig: Figure, ours: Mapping[str, Mapping[str, float]],
                       paper: Mapping[str, Mapping[str, float]]) -> None:
    """Grouped bars (ours vs paper Table 2) for PSNR, NPCR, UACI and EncTime (log)."""
    names = [n for n in ("3des", "aes", "chaotic") if n in ours]
    axes = fig.subplots(1, len(_PAPER_VS_OURS_PANELS))
    x = np.arange(len(names))
    w = 0.38
    for ax, (key, label, is_time) in zip(axes, _PAPER_VS_OURS_PANELS):
        scale = 1e6 if is_time else 1.0
        ours_v = np.array([ours[n].get(key, np.nan) * scale for n in names], dtype=float)
        paper_v = np.array([paper.get(n, {}).get(key, np.nan) * scale for n in names], dtype=float)
        ax.bar(x - w / 2, ours_v, w, label="Python (ours)",
               color=[CIPHER_COLORS.get(n, COLORS["blue"]) for n in names])
        ax.bar(x + w / 2, paper_v, w, label="Bài báo (MATLAB)", color=PAPER_COLOR)
        ax.set_xticks(x, [n.upper() for n in names], fontsize=8)
        ax.set_title(label, fontsize=9, fontweight="bold", color=COLORS["navy"])
        if is_time:
            ax.set_yscale("log")
        else:
            finite = np.concatenate([ours_v[np.isfinite(ours_v)], paper_v[np.isfinite(paper_v)]])
            if finite.size:
                lo, hi = finite.min(), finite.max()
                pad = max((hi - lo) * 0.6, abs(hi) * 0.002, 1e-6)
                ax.set_ylim(lo - pad, hi + pad)
        _style_axes(ax)
    axes[0].legend(fontsize=7, loc="lower left")
    fig.tight_layout()


def draw_class_distributions(fig: Figure, details: pd.DataFrame) -> None:
    """Box plots of PSNR / SSIM / Entropy stego per Linnaeus 5 class."""
    axes = fig.subplots(1, 3)
    if details.empty:
        for ax in axes:
            ax.axis("off")
        axes[1].text(0.5, 0.5, "Không có dữ liệu cho bộ lọc này", ha="center", va="center")
        return
    classes = sorted(details["class_name"].unique())
    for ax, (col, label) in zip(axes, (("psnr", "PSNR (dB)"), ("ssim", "SSIM"),
                                       ("entropy_stego", "Entropy Stego (bits)"))):
        data = [details.loc[details["class_name"] == c, col].to_numpy() for c in classes]
        box = ax.boxplot(data, patch_artist=True, showfliers=False, widths=0.6)
        for patch in box["boxes"]:
            patch.set_facecolor("#DBE7FB")
            patch.set_edgecolor(COLORS["navy"])
        for median in box["medians"]:
            median.set_color(COLORS["bad"])
        ax.set_xticks(np.arange(1, len(classes) + 1), classes, fontsize=8, rotation=20)
        ax.set_title(label, fontsize=9, fontweight="bold", color=COLORS["navy"])
        _style_axes(ax)
    fig.tight_layout()


def draw_enctime_distribution(fig: Figure, details: pd.DataFrame) -> None:
    """Histogram of EncTime (µs, log bins) per cipher."""
    ax = fig.add_subplot(111)
    if details.empty:
        ax.axis("off")
        ax.text(0.5, 0.5, "Không có dữ liệu cho bộ lọc này", ha="center", va="center")
        return
    us = details["enc_time_s"].to_numpy(dtype=float) * 1e6
    us = us[us > 0]
    bins = np.logspace(np.log10(us.min()), np.log10(us.max()), 60) if us.size else 10
    for name in ("3des", "aes", "chaotic"):
        sub = details.loc[details["cipher"] == name, "enc_time_s"].to_numpy(dtype=float) * 1e6
        sub = sub[sub > 0]
        if sub.size:
            ax.hist(sub, bins=bins, alpha=0.75, color=CIPHER_COLORS[name],
                    label=f"{CIPHER_TITLES[name]} (median {np.median(sub):,.1f} µs)")
    ax.set_xscale("log")
    ax.set_xlabel("EncTime (µs, thang log)", fontsize=9)
    ax.set_ylabel("Số lượt", fontsize=9)
    ax.legend(fontsize=8)
    _style_axes(ax)
    fig.tight_layout()
```

### SOURCES/src/ui/resources.py

- **Vị trí:** `SOURCES/src/ui/resources.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 68  |  **File 74/88**

```python
"""Resource path resolution that works both from source and from a PyInstaller bundle.

Every UI access to ``configs/``, ``data/sample/`` and ``results/`` goes through this module
so that the same code runs unchanged in development and inside a frozen ``.exe``
(``sys.frozen`` + ``sys._MEIPASS``).
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import yaml

# src/ui/resources.py -> parents[2] == SOURCES/
_SOURCES_ROOT = Path(__file__).resolve().parents[2]
CONFIG_RELATIVE = Path("configs") / "default.yaml"


def is_frozen() -> bool:
    """True when running from a PyInstaller bundle."""
    return bool(getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"))


def get_resource_root() -> Path:
    """``Path(sys._MEIPASS)`` inside a PyInstaller bundle, otherwise the ``SOURCES/`` folder."""
    if is_frozen():
        return Path(getattr(sys, "_MEIPASS")).resolve()
    return _SOURCES_ROOT


def resource_path(*parts: str | Path) -> Path:
    """Absolute path of a bundled resource, e.g. ``resource_path("data", "sample")``."""
    return get_resource_root().joinpath(*parts)


def get_default_export_dir() -> Path:
    """Suggested folder for user exports (never created until the user saves something).

    Frozen: ``<folder of the .exe>/exports``; development: ``SOURCES/results/ui_exports``.
    """
    if is_frozen():
        return Path(sys.executable).resolve().parent / "exports"
    return get_resource_root() / "results" / "ui_exports"


def load_ui_config(config_path: str | Path | None = None) -> dict[str, Any]:
    """Read ``configs/default.yaml`` and resolve ``paths.*`` and ``secret.path`` against
    :func:`get_resource_root` so dev and ``.exe`` runs behave identically."""
    root = get_resource_root()
    path = Path(config_path) if config_path is not None else root / CONFIG_RELATIVE
    if not path.is_file():
        raise FileNotFoundError(f"không tìm thấy file cấu hình: {path}")
    with open(path, encoding="utf-8") as f:
        cfg: dict[str, Any] = yaml.safe_load(f) or {}

    for key, value in cfg.get("paths", {}).items():
        cfg["paths"][key] = _resolve(value, root)
    secret = cfg.get("secret")
    if secret and secret.get("path"):
        secret["path"] = _resolve(secret["path"], root)
    return cfg


def _resolve(value: str | Path, root: Path) -> Path:
    p = Path(value)
    return p if p.is_absolute() else (root / p).resolve()
```

### SOURCES/src/ui/tabs/__init__.py

- **Vị trí:** `SOURCES/src/ui/tabs/__init__.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 1  |  **File 75/88**

```python
"""The four notebook tabs of the CT204 desktop app."""
```

### SOURCES/src/ui/tabs/common.py

- **Vị trí:** `SOURCES/src/ui/tabs/common.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 136  |  **File 76/88**

```python
"""Shared building blocks for the four tabs."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from typing import TYPE_CHECKING

from src.ui.controller import (
    CIPHER_LABELS,
    CIPHER_ORDER,
    KEY_MODE_LABELS,
    KEY_MODE_PAPER,
    KEY_MODE_PASSPHRASE,
)
from src.ui.widgets import ScrollableFrame

if TYPE_CHECKING:
    from src.ui.app_window import CT204App

IMAGE_FILETYPES = [("Ảnh", "*.png *.jpg *.jpeg *.bmp"), ("Tất cả", "*.*")]
PNG_FILETYPES = [("PNG lossless", "*.png")]
LEFT_PANEL_WIDTH = 330


class TwoPaneTab(ttk.Frame):
    """Left scrollable control column + right scrollable result area."""

    def __init__(self, master: tk.Misc, app: CT204App) -> None:
        super().__init__(master, padding=(8, 8, 8, 4))
        self.app = app
        self.cfg = app.cfg
        self.left_scroll = ScrollableFrame(self, width=LEFT_PANEL_WIDTH, fit_width=True)
        self.right_scroll = ScrollableFrame(self)
        self.left_scroll.grid(row=0, column=0, sticky="nsw", padx=(0, 8))
        self.right_scroll.grid(row=0, column=1, sticky="nsew")
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        self.left = self.left_scroll.inner
        self.right = self.right_scroll.inner

    def section(self, title: str) -> ttk.LabelFrame:
        box = ttk.LabelFrame(self.left, text=title, padding=10)
        box.pack(fill="x", pady=(0, 8))
        return box


class KeySelector(ttk.Frame):
    """Cipher combobox + key mode radios + passphrase entry with a show/hide toggle."""

    def __init__(self, master: tk.Misc, *, default_cipher: str = "aes",
                 on_cipher_change=None) -> None:
        super().__init__(master, style="Plain.TFrame")
        self._label_to_name = {CIPHER_LABELS[n]: n for n in CIPHER_ORDER}
        self.cipher_var = tk.StringVar(value=CIPHER_LABELS[default_cipher])
        self.key_mode_var = tk.StringVar(value=KEY_MODE_PAPER)
        self.passphrase_var = tk.StringVar(value="")
        self._show = False
        self._on_cipher_change = on_cipher_change

        ttk.Label(self, text="Thuật toán:").pack(anchor="w")
        self.cipher_combo = ttk.Combobox(self, textvariable=self.cipher_var, state="readonly",
                                         values=[CIPHER_LABELS[n] for n in CIPHER_ORDER])
        self.cipher_combo.pack(fill="x", pady=(2, 8))
        self.cipher_combo.bind("<<ComboboxSelected>>", lambda _e: self._cipher_changed())

        ttk.Label(self, text="Chế độ khóa:").pack(anchor="w")
        for mode in (KEY_MODE_PAPER, KEY_MODE_PASSPHRASE):
            ttk.Radiobutton(self, text=KEY_MODE_LABELS[mode], value=mode,
                            variable=self.key_mode_var,
                            command=self._mode_changed).pack(anchor="w")
        row = ttk.Frame(self, style="Plain.TFrame")
        row.pack(fill="x", pady=(4, 0))
        self.pass_entry = ttk.Entry(row, textvariable=self.passphrase_var, show="•")
        self.pass_entry.pack(side="left", fill="x", expand=True)
        self.show_btn = ttk.Button(row, text="👁", width=3, command=self.toggle_show)
        self.show_btn.pack(side="left", padx=(4, 0))
        self._mode_changed()

    @property
    def cipher_name(self) -> str:
        return self._label_to_name[self.cipher_var.get()]

    def set_cipher(self, name: str) -> None:
        self.cipher_var.set(CIPHER_LABELS[name])
        self._cipher_changed()

    @property
    def key_mode(self) -> str:
        return self.key_mode_var.get()

    @property
    def passphrase(self) -> str | None:
        return self.passphrase_var.get() if self.key_mode == KEY_MODE_PASSPHRASE else None

    def set_key(self, key_mode: str, passphrase: str | None) -> None:
        self.key_mode_var.set(key_mode)
        self.passphrase_var.set(passphrase or "")
        self._mode_changed()

    def validate(self) -> str | None:
        """Vietnamese error message, or None when the key settings are usable."""
        if self.key_mode == KEY_MODE_PASSPHRASE and not self.passphrase_var.get().strip():
            return "Hãy nhập mật khẩu (passphrase) hoặc chọn chế độ “Chuẩn bài báo”."
        return None

    def toggle_show(self) -> None:
        self._show = not self._show
        self.pass_entry.configure(show="" if self._show else "•")
        self.show_btn.configure(text="🙈" if self._show else "👁")

    def _mode_changed(self) -> None:
        state = "normal" if self.key_mode == KEY_MODE_PASSPHRASE else "disabled"
        self.pass_entry.configure(state=state)
        self.show_btn.configure(state=state)

    def _cipher_changed(self) -> None:
        if self._on_cipher_change is not None:
            self._on_cipher_change(self.cipher_name)


def png_path(path: str) -> str:
    """Force the ``.png`` suffix on a user-chosen path (lossless stego only)."""
    from pathlib import Path

    p = Path(path)
    return str(p if p.suffix.lower() == ".png" else p.with_suffix(".png"))


def existing_dir(*candidates) -> str | None:
    from pathlib import Path

    for c in candidates:
        if c is not None and Path(c).is_dir():
            return str(c)
    return None
```

### SOURCES/src/ui/tabs/tab_benchmark.py

- **Vị trí:** `SOURCES/src/ui/tabs/tab_benchmark.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 202  |  **File 77/88**

```python
"""Tab 4 — Dashboard 8.000 ảnh Linnaeus 5 & đối chiếu Bảng 2 bài báo (offline từ CSV)."""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk
from typing import TYPE_CHECKING

from src.ui import plots
from src.ui.controller import (
    CIPHER_LABELS,
    BenchmarkBundle,
    fmt_num,
    load_benchmark_bundle,
)
from src.ui.tabs.common import existing_dir
from src.ui.widgets import KpiBadgeRow, MatplotlibCard, ScrollableFrame, StyledTreeview

if TYPE_CHECKING:
    from src.ui.app_window import CT204App

ALL = "Tất cả"
CHART_PAPER = "Đối chiếu Bài báo vs Thực nghiệm (PSNR, NPCR, UACI, EncTime log)"
CHART_CLASSES = "Phân bố PSNR / SSIM / Entropy Stego theo 5 lớp ảnh"
CHART_TIME = "Phân bố thời gian mã hóa EncTime (µs) của 3 thuật toán"


class BenchmarkTab(ttk.Frame):
    def __init__(self, master: tk.Misc, app: CT204App) -> None:
        super().__init__(master, padding=(8, 8, 8, 4))
        self.app = app
        self.cfg = app.cfg
        self.bundle: BenchmarkBundle | None = None
        self._loading = False
        self._loaded_once = False
        self._build()

    def _build(self) -> None:
        bar = ttk.Frame(self, style="Card.TFrame", padding=10)
        bar.pack(fill="x", pady=(0, 8))
        self.source_label = ttk.Label(bar, text="Chưa nạp dữ liệu benchmark.", style="Muted.TLabel")
        self.source_label.pack(side="left")
        ttk.Button(bar, text="📂 Nạp file CSV khác...", command=self.choose_csv).pack(side="right")
        self.reload_btn = ttk.Button(bar, text="🔄 Nạp lại results/", command=self.load_default)
        self.reload_btn.pack(side="right", padx=(0, 8))

        self.scroll = ScrollableFrame(self)
        self.scroll.pack(fill="both", expand=True)
        body = self.scroll.inner

        self.kpis = KpiBadgeRow(body)
        self.kpis.pack(fill="x", pady=(0, 6))
        self.kpis.set_items([("Trạng thái", "Đang chờ nạp CSV...", "neutral")])

        card = ttk.Frame(body, style="Card.TFrame", padding=8)
        card.pack(fill="x", pady=(0, 8))
        ttk.Label(card, text="Python Reproduction vs. MATLAB Paper — Bảng 2 (Raut et al., ICITSC 2025)",
                  style="CardTitle.TLabel").pack(anchor="w")
        self.table = StyledTreeview(card, [
            ("metric", "Chỉ số", 150, "w"),
            ("3des_ours", "3DES (ours)", 105, "e"), ("3des_paper", "3DES (paper)", 105, "e"),
            ("3des_delta", "Δ 3DES", 90, "e"),
            ("aes_ours", "AES (ours)", 105, "e"), ("aes_paper", "AES (paper)", 105, "e"),
            ("aes_delta", "Δ AES", 90, "e"),
            ("chaotic_ours", "Chaotic (ours)", 105, "e"), ("chaotic_paper", "Chaotic (paper)", 105, "e"),
            ("chaotic_delta", "Δ Chaotic", 90, "e"),
        ], height=9, show_hscroll=True)
        self.table.pack(fill="x", pady=(4, 0))
        ttk.Label(card, text="Bảng 2 chỉ có 1 cột “Avg. Entropy” — dùng chung cho Entropy Stego và "
                  "Entropy Cipher (xem BM-08). Bảng ở trên tính theo bộ lọc hiện tại.",
                  style="Muted.TLabel").pack(anchor="w", pady=(4, 0))

        filters = ttk.Frame(body, style="Card.TFrame", padding=8)
        filters.pack(fill="x", pady=(0, 8))
        ttk.Label(filters, text="Tập dữ liệu:").grid(row=0, column=0, sticky="w")
        self.split_var = tk.StringVar(value=ALL)
        self.split_combo = ttk.Combobox(filters, textvariable=self.split_var, state="readonly",
                                        width=10, values=[ALL, "train", "test"])
        self.split_combo.grid(row=0, column=1, padx=(6, 16))
        ttk.Label(filters, text="Lớp ảnh Linnaeus 5:").grid(row=0, column=2, sticky="w")
        self.class_var = tk.StringVar(value=ALL)
        self.class_combo = ttk.Combobox(filters, textvariable=self.class_var, state="readonly",
                                        width=10, values=[ALL, "berry", "bird", "dog", "flower", "other"])
        self.class_combo.grid(row=0, column=3, padx=(6, 16))
        ttk.Label(filters, text="Loại biểu đồ:").grid(row=0, column=4, sticky="w")
        self.chart_var = tk.StringVar(value=CHART_PAPER)
        self.chart_combo = ttk.Combobox(filters, textvariable=self.chart_var, state="readonly",
                                        width=58, values=[CHART_PAPER, CHART_CLASSES, CHART_TIME])
        self.chart_combo.grid(row=0, column=5, padx=(6, 0))
        self.filter_info = ttk.Label(filters, text="", style="Muted.TLabel")
        self.filter_info.grid(row=1, column=0, columnspan=6, sticky="w", pady=(6, 0))
        for combo in (self.split_combo, self.class_combo, self.chart_combo):
            combo.bind("<<ComboboxSelected>>", lambda _e: self.refresh())

        self.chart = MatplotlibCard(body, figsize=(11.5, 3.9), toolbar=True)
        self.chart.pack(fill="x")
        self.chart.show_message("Dữ liệu benchmark sẽ được nạp khi mở tab này.")

    # -------------------------------------------------------------------- loading
    def on_show(self) -> None:
        if not self._loaded_once and not self._loading:
            self.load_default()

    def load_default(self) -> None:
        self._load(results_dir=Path(self.cfg["paths"]["results_dir"]))

    def choose_csv(self) -> None:
        path = filedialog.askopenfilename(
            parent=self, title="Chọn benchmark_summary_table2.csv (file chi tiết cùng thư mục sẽ tự nạp)",
            initialdir=existing_dir(self.cfg["paths"]["results_dir"]),
            filetypes=[("CSV", "*.csv")])
        if path:
            self._load(summary_path=Path(path))

    def _load(self, **kwargs) -> None:
        self._loading = True
        self.reload_btn.configure(state="disabled")
        self.app.set_status("Đang nạp CSV benchmark 8.000 ảnh (luồng nền)...")
        self.app.runner.submit(load_benchmark_bundle, **kwargs, on_success=self.show_bundle,
                               on_error=self._on_error)

    def _on_error(self, exc: BaseException, _tb: str) -> None:
        self._loading = False
        self._loaded_once = True
        self.reload_btn.configure(state="normal")
        self.kpis.set_items([("Trạng thái", "Không nạp được CSV", "bad")])
        self.chart.show_message(f"Không nạp được dữ liệu benchmark:\n{exc}")
        self.app.set_status(f"Lỗi nạp benchmark: {exc}", tone="bad")

    def show_bundle(self, bundle: BenchmarkBundle) -> None:
        self._loading = False
        self._loaded_once = True
        self.reload_btn.configure(state="normal")
        self.bundle = bundle
        ov = bundle.overview()
        details = "" if bundle.details_path is None else f" + {bundle.details_path.name}"
        self.source_label.configure(text=f"Nguồn: {bundle.summary_path}{details}")
        exact = ov["exact_rate"]
        self.kpis.set_items([
            ("Tổng số ảnh", f"{ov['n_images']:,}", "info"),
            ("Tổng lượt mã hóa–giải mã", f"{ov['n_runs']:,}", "info"),
            ("Khôi phục chính xác (MSE=0)", f"{exact:.2%}" if exact == exact else "—",
             "ok" if exact == 1.0 else "bad"),
            ("Cấu hình", ov["config"], "neutral"),
        ])
        has_details = bundle.details is not None
        for combo in (self.split_combo, self.class_combo):
            combo.configure(state="readonly" if has_details else "disabled")
        self.refresh()
        self.app.set_status(f"Đã nạp benchmark: {ov['n_runs']:,} lượt trên {ov['n_images']:,} ảnh.",
                            tone="ok")

    # ------------------------------------------------------------------ rendering
    def _filtered(self):
        bundle = self.bundle
        if bundle is None or bundle.details is None:
            return None
        split = self.split_var.get()
        cls = self.class_var.get()
        return bundle.filter_details(None if split == ALL else split, None if cls == ALL else cls)

    def refresh(self) -> None:
        bundle = self.bundle
        if bundle is None:
            return
        details = self._filtered()
        if details is not None:
            self.filter_info.configure(
                text=f"{len(details):,} lượt sau lọc ({details['image_index'].nunique():,} ảnh)")
        else:
            self.filter_info.configure(text="Chỉ có file tổng hợp — bộ lọc và biểu đồ phân bố bị tắt.")
        comp = bundle.comparison_table(details if details is not None and not details.empty else None)
        rows = []
        for key, group in comp.groupby("metric", sort=False):
            label = group["label"].iloc[0]
            row = [label]
            for name in ("3des", "aes", "chaotic"):
                g = group[group["cipher"] == name]
                if g.empty:
                    row += ["—", "—", "—"]
                    continue
                digits = 6 if key in ("ssim", "corr_enc") else 4
                row += [fmt_num(g["ours"].iloc[0], digits), fmt_num(g["paper"].iloc[0], digits),
                        fmt_num(g["delta"].iloc[0], digits)]
            rows.append(row)
        self.table.set_rows(rows)

        chart = self.chart_var.get()
        if chart == CHART_PAPER:
            ours = bundle.ours(details if details is not None and not details.empty else None)
            self.chart.draw(lambda fig: plots.draw_paper_vs_ours(fig, ours, bundle.paper_reference))
        elif details is None:
            self.chart.show_message("Biểu đồ phân bố cần file benchmark_results.csv (chi tiết từng ảnh).")
        elif chart == CHART_CLASSES:
            self.chart.draw(lambda fig: plots.draw_class_distributions(fig, details))
        else:
            self.chart.draw(lambda fig: plots.draw_enctime_distribution(fig, details))

    @staticmethod
    def cipher_label(name: str) -> str:
        return CIPHER_LABELS.get(name, name)
```

### SOURCES/src/ui/tabs/tab_compare.py

- **Vị trí:** `SOURCES/src/ui/tabs/tab_compare.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 182  |  **File 78/88**

```python
"""Tab 3 — So sánh trực tiếp 3 thuật toán & tái hiện Hình 4–5 (Live Comparison)."""

from __future__ import annotations

import tkinter as tk
from tkinter import filedialog, ttk
from typing import TYPE_CHECKING

from src.ui import plots
from src.ui.controller import (
    COMPARE_COLUMNS,
    KEY_MODE_PAPER,
    MATLAB_COINS_SHAPE,
    TABLE2_SECRET_SIZE,
    CompareWorkflowResult,
    export_compare_bundle,
    fmt_num,
    load_sample_cover,
    load_sample_secret,
    run_compare_workflow,
)
from src.ui.resources import get_default_export_dir
from src.ui.tabs.common import existing_dir
from src.ui.widgets import MatplotlibCard, ScrollableFrame, StyledTreeview

if TYPE_CHECKING:
    from src.ui.app_window import CT204App

SOURCE_TAB1 = "tab1"
SOURCE_SAMPLE = "sample"
PRESET_FIG5 = "246×300 — Hình 5 (giữ nguyên gốc)"
PRESET_TABLE2 = "156×156 — Bảng 2 (1-LSB)"

_COL_WIDTHS = {"Thuật toán": 170, "Cover Used": 110, "Tăng tốc so với 3DES (×)": 150,
               "Khôi phục (MSE=0)": 120}


class CompareTab(ttk.Frame):
    def __init__(self, master: tk.Misc, app: CT204App) -> None:
        super().__init__(master, padding=(8, 8, 8, 4))
        self.app = app
        self.cfg = app.cfg
        self.result: CompareWorkflowResult | None = None
        self._build()

    def _build(self) -> None:
        bar = ttk.Frame(self, style="Card.TFrame", padding=10)
        bar.pack(fill="x", pady=(0, 8))
        ttk.Label(bar, text="Nguồn:").grid(row=0, column=0, sticky="w")
        self.source_var = tk.StringVar(value=SOURCE_SAMPLE)
        ttk.Radiobutton(bar, text="Cặp mẫu (cover.jpg + coins)", value=SOURCE_SAMPLE,
                        variable=self.source_var).grid(row=0, column=1, sticky="w", padx=(6, 0))
        ttk.Radiobutton(bar, text="Cặp đang chọn ở Tab 1", value=SOURCE_TAB1,
                        variable=self.source_var).grid(row=0, column=2, sticky="w", padx=(6, 0))
        ttk.Label(bar, text="Kích thước Secret:").grid(row=0, column=3, sticky="w", padx=(18, 0))
        self.preset_var = tk.StringVar(value=PRESET_FIG5)
        ttk.Combobox(bar, textvariable=self.preset_var, state="readonly", width=30,
                     values=[PRESET_FIG5, PRESET_TABLE2]).grid(row=0, column=4, sticky="w", padx=(6, 0))
        self.cache_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(bar, text="Pre-cache Chaotic Mask (BM-10)", variable=self.cache_var).grid(
            row=1, column=1, columnspan=2, sticky="w", pady=(6, 0), padx=(6, 0))
        ttk.Label(bar, text="Khóa: Chuẩn bài báo (Seed 2025)", style="Muted.TLabel").grid(
            row=1, column=3, columnspan=2, sticky="w", padx=(18, 0), pady=(6, 0))
        self.run_btn = ttk.Button(bar, text="⚡ Chạy So sánh cả 3 Thuật toán",
                                  style="Primary.TButton", command=self.run)
        self.run_btn.grid(row=0, column=5, rowspan=2, padx=(18, 0), sticky="ns")
        self.export_btn = ttk.Button(bar, text="📤 Xuất bộ ảnh Hình 4, Hình 5 & CSV...",
                                     command=self.export, state="disabled")
        self.export_btn.grid(row=0, column=6, rowspan=2, padx=(8, 0), sticky="ns")

        self.scroll = ScrollableFrame(self)
        self.scroll.pack(fill="both", expand=True)
        body = self.scroll.inner

        card = ttk.Frame(body, style="Card.TFrame", padding=8)
        card.pack(fill="x", pady=(0, 8))
        ttk.Label(card, text="Bảng so sánh ngang 3DES · AES · Chaotic", style="CardTitle.TLabel").pack(
            anchor="w")
        self.table = StyledTreeview(
            card, [(c, c, _COL_WIDTHS.get(c, 92), "w" if c == "Thuật toán" else "e")
                   for c in COMPARE_COLUMNS], height=3, show_hscroll=True)
        self.table.pack(fill="x", pady=(4, 0))

        mode_row = ttk.Frame(body)
        mode_row.pack(fill="x", pady=(0, 4))
        ttk.Label(mode_row, text="Chế độ xem:", style="Bg.TLabel").pack(side="left")
        self.view_var = tk.StringVar(value="fig5")
        for value, text in (("fig5", "A — Tái hiện Hình 5 (lưới 3×3)"),
                            ("speed", "B — Tốc độ mã hóa & Ảnh khôi phục")):
            rb = tk.Radiobutton(mode_row, text=text, value=value, variable=self.view_var,
                                command=self.redraw, background=self.app.colors["bg"],
                                activebackground=self.app.colors["bg"], font=("Segoe UI", 10))
            rb.pack(side="left", padx=(10, 0))
        self.chart = MatplotlibCard(body, figsize=(11.5, 8.2))
        self.chart.pack(fill="x")
        self.chart.show_message("Bấm “⚡ Chạy So sánh cả 3 Thuật toán” để tái hiện Hình 5 bài báo.")

    # ------------------------------------------------------------------ actions
    def _inputs(self):
        if self.source_var.get() == SOURCE_TAB1:
            tab = self.app.tab_encrypt
            if tab.cover_rgb is None or tab.secret_gray is None:
                raise ValueError("Tab 1 chưa có đủ ảnh Cover và Secret.")
            return tab.cover_rgb, tab.secret_gray
        return load_sample_cover(self.cfg), load_sample_secret(self.cfg)

    def run(self) -> None:
        try:
            cover, secret = self._inputs()
        except (OSError, ValueError) as exc:
            self.app.show_error("Thiếu ảnh đầu vào", str(exc))
            return
        size = TABLE2_SECRET_SIZE if self.preset_var.get() == PRESET_TABLE2 else (
            MATLAB_COINS_SHAPE if self.source_var.get() == SOURCE_SAMPLE else None)
        self.run_btn.configure(state="disabled")
        self.app.set_status("Đang chạy 3DES → AES → Chaotic trên cùng cặp ảnh...")
        self.app.runner.submit(run_compare_workflow, cover, secret, self.cfg,
                               key_mode=KEY_MODE_PAPER, cache_chaotic_mask=bool(self.cache_var.get()),
                               secret_size=size, on_success=self.show_result, on_error=self._on_error)

    def _on_error(self, exc: BaseException, _tb: str) -> None:
        self.run_btn.configure(state="normal")
        self.app.set_status(f"Lỗi khi so sánh: {exc}", tone="bad")
        self.app.show_error("So sánh thất bại", str(exc))

    def show_result(self, res: CompareWorkflowResult) -> None:
        self.result = res
        self.run_btn.configure(state="normal")
        self.export_btn.configure(state="normal")
        rows, tags = [], []
        for _, row in res.table.iterrows():
            values = []
            for col in COMPARE_COLUMNS:
                v = row[col]
                if col in ("Thuật toán", "Cover Used", "Khôi phục (MSE=0)", "num_lsb"):
                    values.append(v)
                elif col == "EncTime (µs)":
                    values.append(f"{v:,.1f}")
                elif col == "Tăng tốc so với 3DES (×)":
                    values.append(f"×{v:,.1f}")
                else:
                    values.append(fmt_num(v, 5 if col in ("SSIM", "Corr_enc") else 4))
            rows.append(values)
            tags.append(["ok"] if row["Khôi phục (MSE=0)"] == "✅" else ["bad"])
        self.table.set_rows(rows, tags)
        self.redraw()
        exact = all(r.is_exact for r in res.results.values())
        self.app.set_status(
            "So sánh xong 3 thuật toán — " + ("cả 3 khôi phục MSE = 0 ✅" if exact else "CÓ LỖI khôi phục ❌"),
            tone="ok" if exact else "bad")

    def redraw(self) -> None:
        res = self.result
        if res is None:
            return
        if self.view_var.get() == "speed":
            self.chart.draw(lambda fig: plots.draw_speed_and_recovered(fig, res.enc_times(), res.recovered()))
        else:
            self.chart.draw(lambda fig: plots.draw_figure5(fig, res.panels()))

    def export(self) -> None:
        if self.result is None:
            return
        folder = filedialog.askdirectory(parent=self, title="Chọn thư mục xuất Hình 4, Hình 5 & CSV",
                                         initialdir=existing_dir(get_default_export_dir()),
                                         mustexist=False)
        if not folder:
            return
        self.export_btn.configure(state="disabled")
        self.app.set_status(f"Đang xuất bộ ảnh vào {folder}...")
        self.app.runner.submit(export_compare_bundle, self.result, folder,
                               on_success=self._exported, on_error=self._export_failed)

    def _exported(self, paths) -> None:
        self.export_btn.configure(state="normal")
        folder = paths[0].parent if paths else ""
        self.app.set_status(f"Đã xuất {len(paths)} file vào {folder}", tone="ok")

    def _export_failed(self, exc: BaseException, _tb: str) -> None:
        self.export_btn.configure(state="normal")
        self.app.set_status(f"Xuất thất bại: {exc}", tone="bad")
        self.app.show_error("Xuất thất bại", str(exc))
```

### SOURCES/src/ui/tabs/tab_decrypt.py

- **Vị trí:** `SOURCES/src/ui/tabs/tab_decrypt.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 439  |  **File 79/88**

```python
"""Tab 2 — Trích xuất, Giải mã & Phòng thí nghiệm Tấn công (Decrypt & Tamper Lab)."""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk
from typing import TYPE_CHECKING

import numpy as np

from src.pipeline import read_gray, read_rgb, save_gray_png
from src.ui.controller import (
    CIPHER_LABELS,
    TAMPER_MODES,
    DecryptWorkflowResult,
    EncryptWorkflowResult,
    HeaderInspection,
    build_wrong_key_cipher,
    compare_images,
    fmt_num,
    guess_cipher_from_filename,
    inspect_stego_header,
    run_decrypt_workflow,
    simulate_tamper,
)
from src.ui.resources import get_default_export_dir
from src.ui.tabs.common import (
    IMAGE_FILETYPES,
    PNG_FILETYPES,
    KeySelector,
    TwoPaneTab,
    existing_dir,
    png_path,
)
from src.ui.widgets import Banner, ImagePreviewCard

if TYPE_CHECKING:
    from src.ui.app_window import CT204App

HEADER_FIELDS = (
    ("magic", "Magic"),
    ("version", "Version"),
    ("num_lsb", "num_lsb"),
    ("shape", "Secret Shape (H×W)"),
    ("ct_len", "Ciphertext (bytes)"),
    ("crc", "CRC-16 (Expected / Actual)"),
    ("status", "Trạng thái"),
)


class DecryptTab(TwoPaneTab):
    def __init__(self, master: tk.Misc, app: CT204App) -> None:
        super().__init__(master, app)
        self.original_stego: np.ndarray | None = None
        self.current_stego: np.ndarray | None = None
        self.reference_secret: np.ndarray | None = None
        self.source_label = ""
        self.tamper_note = ""
        self.last_result: DecryptWorkflowResult | None = None
        self._build_controls()
        self._build_results()
        self._update_buttons()

    # ------------------------------------------------------------------ controls
    def _build_controls(self) -> None:
        box = self.section("1. Nguồn ảnh Stego")
        ttk.Button(box, text="📂 Mở ảnh Stego (.png)...", command=self.open_stego).pack(fill="x")
        ttk.Button(box, text="📥 Lấy ảnh Stego vừa tạo từ Tab 1",
                   command=self.pull_from_encrypt).pack(fill="x", pady=(6, 0))
        ttk.Button(box, text="📂 Chọn ảnh Secret gốc để đối chiếu MSE/BER...",
                   command=self.choose_reference).pack(fill="x", pady=(6, 0))
        self.source_info = ttk.Label(box, text="Chưa nạp ảnh Stego.", style="Muted.TLabel",
                                     wraplength=290, justify="left")
        self.source_info.pack(anchor="w", pady=(6, 0))

        box = self.section("2. Header 16-byte (HCST Live Inspector)")
        self.header_labels: dict[str, ttk.Label] = {}
        grid = ttk.Frame(box, style="Plain.TFrame")
        grid.pack(fill="x")
        for i, (key, label) in enumerate(HEADER_FIELDS):
            ttk.Label(grid, text=label + ":", style="Muted.TLabel").grid(row=i, column=0, sticky="w",
                                                                       pady=1)
            value = ttk.Label(grid, text="—", style="Mono.TLabel")
            value.grid(row=i, column=1, sticky="w", padx=(8, 0), pady=1)
            self.header_labels[key] = value
        self.header_error = ttk.Label(box, text="", style="Bad.TLabel", wraplength=290,
                                      justify="left")
        self.header_error.pack(anchor="w", pady=(4, 0))

        box = self.section("3. Cấu hình Giải mã")
        self.key_selector = KeySelector(box, default_cipher="aes")
        self.key_selector.pack(fill="x")
        self.decrypt_btn = ttk.Button(box, text="🔓 Trích xuất & Giải mã", style="Primary.TButton",
                                      command=self.decrypt)
        self.decrypt_btn.pack(fill="x", pady=(10, 0))
        self.save_btn = ttk.Button(box, text="💾 Lưu ảnh Secret khôi phục (.png)...",
                                   command=self.save_recovered)
        self.save_btn.pack(fill="x", pady=(6, 0))

        box = self.section("4. Security & Tamper Demo Lab")
        self.tamper_buttons: list[ttk.Button] = []
        for text, cmd in (
            ("🔑 Thử Giải mã Sai Khóa", self.try_wrong_key),
            ("📷 Nén JPEG (Quality = 95)", lambda: self.apply_tamper("jpeg_q95")),
            ("⚡ Đảo 1 Bit Header", lambda: self.apply_tamper("flip_header_bit")),
            ("🔊 Đảo 1% Bit Payload", lambda: self.apply_tamper("flip_payload_bits")),
            ("📡 Nhiễu Kênh truyền (Gaussian σ=2)", lambda: self.apply_tamper("gaussian_noise")),
        ):
            btn = ttk.Button(box, text=text, command=cmd)
            btn.pack(fill="x", pady=(0, 4))
            self.tamper_buttons.append(btn)
        self.reset_btn = ttk.Button(box, text="↩ Khôi phục lại ảnh Stego gốc ban đầu",
                                    command=self.reset_stego)
        self.reset_btn.pack(fill="x", pady=(6, 0))

    def _build_results(self) -> None:
        ttk.Label(self.right, text="Kết quả Trích xuất & Giải mã", style="Section.TLabel").pack(
            anchor="w", pady=(0, 6))
        cards = ttk.Frame(self.right)
        cards.pack(fill="x")
        box = (270, 240)
        self.card_stego = ImagePreviewCard(cards, "Ảnh Stego đang kiểm tra", box=box)
        self.card_recovered = ImagePreviewCard(cards, "Ảnh Secret khôi phục", box=box)
        self.card_reference = ImagePreviewCard(cards, "Ảnh Secret gốc đối chiếu", box=box)
        for i, card in enumerate((self.card_stego, self.card_recovered, self.card_reference)):
            card.grid(row=0, column=i, padx=(0, 8), pady=(0, 8), sticky="n")
        self.banner = Banner(self.right, "Nạp một ảnh Stego rồi bấm “🔓 Trích xuất & Giải mã”.",
                             tone="info")
        self.banner.pack(fill="x", pady=(0, 8))
        details = ttk.Frame(self.right, style="Card.TFrame", padding=10)
        details.pack(fill="x")
        ttk.Label(details, text="Chi tiết kỹ thuật", style="CardTitle.TLabel").pack(anchor="w")
        self.details_label = ttk.Label(details, text="—", style="Mono.TLabel", justify="left",
                                       wraplength=800)
        self.details_label.pack(anchor="w", pady=(4, 0))

    def _set_action_buttons_disabled(self) -> None:
        self.decrypt_btn.configure(state="disabled")
        for btn in self.tamper_buttons:
            btn.configure(state="disabled")
        self.reset_btn.configure(state="disabled")
        self.save_btn.configure(state="disabled")

    def _update_buttons(self) -> None:
        has = self.current_stego is not None
        state = "normal" if has else "disabled"
        self.decrypt_btn.configure(state=state)
        for btn in self.tamper_buttons:
            btn.configure(state=state)
        self.reset_btn.configure(state="normal" if has and self.tamper_note else "disabled")
        recovered = self.last_result is not None and self.last_result.recovered is not None
        self.save_btn.configure(state="normal" if recovered else "disabled")

    # ------------------------------------------------------------------- inputs
    def load_stego(self, stego: np.ndarray, source: str, *, reference: np.ndarray | None = None,
                   keep_reference: bool = False) -> None:
        self.original_stego = np.ascontiguousarray(stego)
        self.current_stego = self.original_stego.copy()
        self.source_label = source
        self.tamper_note = ""
        if not keep_reference:
            self.reference_secret = reference
        self.last_result = None
        self.card_recovered.set_image(None, "")
        self._show_reference()
        self._refresh_stego()
        self.banner.set("Đã nạp ảnh Stego — bấm “🔓 Trích xuất & Giải mã”.", "info")
        self.details_label.configure(text="—")
        self._update_buttons()

    def receive_from_encrypt(self, res: EncryptWorkflowResult, *, key_mode: str,
                             passphrase: str | None) -> None:
        """Tab 1 → Tab 2 hand-off: stego, reference secret, cipher and key settings."""
        self.key_selector.set_cipher(res.cipher_name)
        self.key_selector.set_key(key_mode, passphrase)
        self.load_stego(res.stego_rgb, f"Từ Tab 1 — {CIPHER_LABELS[res.cipher_name]}",
                        reference=res.secret_gray)
        self.app.set_status("Đã nhận ảnh Stego + Secret gốc từ Tab 1.", tone="info")

    def pull_from_encrypt(self) -> None:
        tab = self.app.tab_encrypt
        if tab.result is None:
            self.app.show_error("Chưa có ảnh Stego", "Hãy chạy “▶ Mã hóa & Giấu tin” ở Tab 1 trước.")
            return
        tab.send_to_decrypt()

    def open_stego(self) -> None:
        results_single = Path(self.cfg["paths"]["results_dir"]) / "single"
        path = filedialog.askopenfilename(parent=self, title="Mở ảnh Stego (.png)",
                                          initialdir=existing_dir(results_single),
                                          filetypes=[("PNG", "*.png"), *IMAGE_FILETYPES])
        if path:
            self.open_stego_path(path)

    def open_stego_path(self, path: str | Path) -> None:
        path = Path(path)
        try:
            stego = read_rgb(path)
        except (OSError, ValueError) as exc:
            self.app.show_error("Không đọc được ảnh", str(exc))
            return
        guess = guess_cipher_from_filename(path)
        if guess is not None:
            self.key_selector.set_cipher(guess)
        reference = None
        note = ""
        info = inspect_stego_header(stego)
        candidate = path.parent / "secret.png"
        if candidate.is_file() and info.is_valid:
            try:
                ref = read_gray(candidate)
                if ref.shape == info.secret_shape:
                    reference, note = ref, " (tự động gắn secret.png cùng thư mục)"
            except (OSError, ValueError):
                pass
        self.load_stego(stego, f"{path.name}{note}", reference=reference)

    def set_reference_secret(self, ref_gray: np.ndarray | None) -> None:
        self.reference_secret = None if ref_gray is None else np.ascontiguousarray(ref_gray, dtype=np.uint8)
        self._show_reference()
        res = self.last_result
        if res is not None and res.display_image is not None:
            res.extra.pop("reference_shape_mismatch", None)
            if self.reference_secret is None:
                res.recovery_mse = None
                res.recovery_psnr = None
                res.bit_error_rate = None
                res.is_exact = None
            elif self.reference_secret.shape == res.display_image.shape:
                stats = compare_images(self.reference_secret, res.display_image)
                res.recovery_mse = stats["mse"]
                res.recovery_psnr = stats["psnr"]
                res.bit_error_rate = stats["bit_error_rate"]
                res.is_exact = stats["is_exact"] and res.success
            else:
                res.recovery_mse = None
                res.recovery_psnr = None
                res.bit_error_rate = None
                res.is_exact = None
                res.extra["reference_shape_mismatch"] = (
                    self.reference_secret.shape,
                    res.display_image.shape,
                )
            self.show_result(res)

    def choose_reference(self) -> None:
        path = filedialog.askopenfilename(parent=self, title="Chọn ảnh Secret gốc (xám)",
                                          filetypes=IMAGE_FILETYPES)
        if not path:
            return
        try:
            ref = read_gray(path)
        except (OSError, ValueError) as exc:
            self.app.show_error("Không đọc được ảnh", str(exc))
            return
        self.set_reference_secret(ref)

    def _show_reference(self) -> None:
        if self.reference_secret is None:
            self.card_reference.set_image(None, "Không có ảnh đối chiếu")
        else:
            h, w = self.reference_secret.shape
            self.card_reference.set_image(self.reference_secret, f"{h}×{w}")

    def _refresh_stego(self) -> None:
        stego = self.current_stego
        if stego is None:
            return
        h, w = stego.shape[:2]
        tag = f" — {self.tamper_note}" if self.tamper_note else ""
        self.card_stego.set_image(stego, f"{h}×{w}{tag}", tone="bad" if self.tamper_note else None)
        self.source_info.configure(text=f"Nguồn: {self.source_label}\nKích thước: {w}×{h} RGB")
        self.show_header(inspect_stego_header(stego))

    def show_header(self, info: HeaderInspection) -> None:
        values = {
            "magic": f"{info.magic_text!r}  ({info.magic_raw.hex(' ').upper()})" if info.magic_raw else "—",
            "version": "—" if info.version is None else str(info.version),
            "num_lsb": "—" if info.num_lsb is None else str(info.num_lsb),
            "shape": "—" if info.secret_shape is None else f"{info.secret_shape[0]}×{info.secret_shape[1]}",
            "ct_len": "—" if info.ciphertext_len is None else f"{info.ciphertext_len:,}",
            "crc": "—" if info.crc_expected is None
            else f"0x{info.crc_expected:04X} / 0x{info.crc_actual:04X}",
            "status": info.status_text,
        }
        for key, label in self.header_labels.items():
            label.configure(text=values[key], style="Mono.TLabel")
        self.header_labels["status"].configure(style="Ok.TLabel" if info.is_valid else "Bad.TLabel")
        if info.crc_expected is not None:
            self.header_labels["crc"].configure(style="Ok.TLabel" if info.crc_ok else "Bad.TLabel")
        self.header_error.configure(text=info.error_message or "")

    # ------------------------------------------------------------------ actions
    def _key_problem(self) -> str | None:
        if self.current_stego is None:
            return "Hãy nạp một ảnh Stego trước."
        return self.key_selector.validate()

    def decrypt(self) -> None:
        problem = self._key_problem()
        if problem:
            self.app.show_error("Chưa thể giải mã", problem)
            return
        ks = self.key_selector
        self._set_action_buttons_disabled()
        self.app.set_status(f"Đang trích xuất & giải mã bằng {CIPHER_LABELS[ks.cipher_name]}...")
        self.app.runner.submit(
            run_decrypt_workflow, self.current_stego, self.cfg, cipher_name=ks.cipher_name,
            key_mode=ks.key_mode, passphrase=ks.passphrase,
            reference_secret_gray=self.reference_secret,
            on_success=self.show_result, on_error=self._on_error)

    def try_wrong_key(self) -> None:
        if self.original_stego is not None and self.tamper_note:
            self.current_stego = self.original_stego.copy()
            self.tamper_note = ""
            self._refresh_stego()
        problem = self._key_problem()
        if problem:
            self.app.show_error("Chưa thể thử sai khóa", problem)
            return
        ks = self.key_selector
        try:
            cipher, desc = build_wrong_key_cipher(ks.cipher_name, self.cfg, key_mode=ks.key_mode,
                                                  passphrase=ks.passphrase)
        except ValueError as exc:
            self.app.show_error("Không tạo được khóa sai", str(exc))
            return
        self._set_action_buttons_disabled()
        self.app.set_status(f"Thử giải mã sai khóa: {desc}...")
        self.app.runner.submit(
            run_decrypt_workflow, self.current_stego, self.cfg, cipher=cipher,
            key_mode=ks.key_mode, reference_secret_gray=self.reference_secret,
            key_description=f"SAI KHÓA — {desc}",
            on_success=self.show_result, on_error=self._on_error)

    def apply_tamper(self, mode: str) -> None:
        if self.current_stego is None:
            return
        try:
            tampered, note = simulate_tamper(self.original_stego, mode)
        except (ValueError, RuntimeError) as exc:
            self.app.show_error("Mô phỏng tấn công thất bại", str(exc))
            return
        self.current_stego = tampered
        self.tamper_note = TAMPER_MODES[mode]
        self._refresh_stego()
        self.details_label.configure(text=note)
        self._update_buttons()
        self.app.set_status(f"Đã mô phỏng tấn công: {TAMPER_MODES[mode]} — đang thử giải mã...",
                            tone="warn")
        if self.key_selector.validate() is None:
            self.decrypt()

    def reset_stego(self) -> None:
        if self.original_stego is None:
            return
        self.current_stego = self.original_stego.copy()
        self.tamper_note = ""
        self.last_result = None
        self.card_recovered.set_image(None, "")
        self._refresh_stego()
        self.banner.set("Đã khôi phục ảnh Stego gốc ban đầu (trạng thái sạch).", "info")
        self.details_label.configure(text="—")
        self._update_buttons()
        self.app.set_status("Đã khôi phục ảnh Stego gốc.", tone="info")

    def _on_error(self, exc: BaseException, _tb: str) -> None:
        self._update_buttons()
        self.app.set_status(f"Lỗi khi giải mã: {exc}", tone="bad")
        self.app.show_error("Giải mã thất bại", str(exc))

    def show_result(self, res: DecryptWorkflowResult) -> None:
        """Render a decrypt result (main thread)."""
        self.last_result = res
        self._update_buttons()
        image = res.display_image
        if res.recovered is not None:
            caption = "Khôi phục" + (" — KHỚP ✅" if res.is_exact else "")
            tone = "ok" if res.is_exact else ("bad" if res.is_exact is False else None)
            self.card_recovered.set_title("Ảnh Secret khôi phục")
            self.card_recovered.set_image(image, caption, tone=tone)
        elif image is not None:
            self.card_recovered.set_title("Bản xem trước nhiễu thô (không unpad)")
            self.card_recovered.set_image(image, "Giải mã CBC thô — sai khóa ⇒ nhiễu tuyết", tone="bad")
        else:
            self.card_recovered.set_title("Ảnh Secret khôi phục")
            self.card_recovered.set_image(None, "Không trích xuất được payload", tone="bad")

        prefix = f"{res.key_description}\n" if res.key_description else ""
        if res.success and res.is_exact:
            text = (f"✅ KHÔI PHỤC HOÀN HẢO — MSE = {res.recovery_mse:.6f}, BER = "
                    f"{res.bit_error_rate:.2%}. Header CRC-16 hợp lệ, giải mã {CIPHER_LABELS[res.cipher_name]} "
                    "đúng từng bit.")
            tone = "ok"
        elif res.success and res.is_exact is None:
            text = ("✅ Trích xuất & giải mã thành công (không có ảnh gốc để đối chiếu MSE/BER).")
            tone = "ok"
        else:
            reason = {"header": "Header bị hỏng", "extract": "Không trích xuất được payload",
                      "decrypt": "Giải mã thất bại", "ok": "Ảnh khôi phục sai lệch"}[res.stage]
            text = f"❌ {reason}: {res.message}"
            tone = "bad"
        self.banner.set(prefix + text, tone)

        lines = [f"Thuật toán: {CIPHER_LABELS[res.cipher_name]}   |   Giai đoạn: {res.stage}"]
        if res.secret_shape is not None:
            lines.append(f"Secret {res.secret_shape[0]}×{res.secret_shape[1]}, "
                         f"{res.ciphertext_len:,} byte bản mã ở {res.num_lsb}-LSB")
        if res.dec_time_s is not None:
            lines.append(f"Thời gian giải mã: {res.dec_time_s * 1e6:,.1f} µs")
        if res.recovery_mse is not None:
            lines.append(f"So với ảnh gốc: MSE = {fmt_num(res.recovery_mse, 6)}, "
                         f"PSNR = {fmt_num(res.recovery_psnr, 3)} dB, BER = {res.bit_error_rate:.4%}")
        if "reference_shape_mismatch" in res.extra:
            ref_shape, img_shape = res.extra["reference_shape_mismatch"]
            lines.append(f"Ảnh đối chiếu {ref_shape} khác kích thước ảnh giải mã {img_shape} — bỏ qua MSE/BER.")
        if self.tamper_note:
            lines.append(f"Ảnh đang bị tấn công: {self.tamper_note}")
        self.details_label.configure(text="\n".join(lines))
        self.app.set_status(text.splitlines()[0][:160], tone=tone)

    def save_recovered(self) -> None:
        res = self.last_result
        if res is None or res.recovered is None:
            return
        path = filedialog.asksaveasfilename(
            parent=self, title="Lưu ảnh Secret khôi phục", defaultextension=".png",
            filetypes=PNG_FILETYPES, initialfile=f"{res.cipher_name}_recovered.png",
            initialdir=existing_dir(get_default_export_dir()))
        if not path:
            return
        try:
            saved = save_gray_png(png_path(path), res.recovered)
        except (OSError, ValueError) as exc:
            self.app.show_error("Không lưu được ảnh", str(exc))
            return
        self.app.set_status(f"Đã lưu ảnh Secret khôi phục: {saved}", tone="ok")
```

### SOURCES/src/ui/tabs/tab_encrypt.py

- **Vị trí:** `SOURCES/src/ui/tabs/tab_encrypt.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 328  |  **File 80/88**

```python
"""Tab 1 — Mã hóa & Giấu tin (Encrypt & Embed)."""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk
from typing import TYPE_CHECKING, Any

import numpy as np

from src.pipeline import read_gray, read_rgb, save_stego_png
from src.ui import plots
from src.ui.controller import (
    CIPHER_LABELS,
    KEY_MODE_LABELS,
    TABLE2_SECRET_SIZE,
    EncryptWorkflowResult,
    fmt_num,
    fmt_time_us,
    load_sample_cover,
    load_sample_secret,
    run_encrypt_workflow,
)
from src.ui.resources import get_default_export_dir
from src.ui.tabs.common import (
    IMAGE_FILETYPES,
    PNG_FILETYPES,
    KeySelector,
    TwoPaneTab,
    existing_dir,
    png_path,
)
from src.ui.widgets import ImagePreviewCard, KpiBadgeRow, MatplotlibCard, StyledTreeview

if TYPE_CHECKING:
    from src.ui.app_window import CT204App

SIZE_ORIGINAL = "Giữ nguyên gốc (246×300 — Hình 4 & 5 bài báo)"
SIZE_TABLE2 = "Chuẩn Bảng 2 1-LSB (Resize 156×156)"
SIZE_CUSTOM = "Tùy chỉnh (nhập H × W)"


class EncryptTab(TwoPaneTab):
    def __init__(self, master: tk.Misc, app: CT204App) -> None:
        super().__init__(master, app)
        self.cover_rgb: np.ndarray | None = None
        self.cover_name = ""
        self.secret_gray: np.ndarray | None = None
        self.secret_name = ""
        self.result: EncryptWorkflowResult | None = None

        self._build_controls()
        self._build_results()
        self.load_sample_cover()
        self.load_sample_secret()

    # ------------------------------------------------------------------ controls
    def _build_controls(self) -> None:
        box = self.section("1. Ảnh Phủ (Cover RGB)")
        row = ttk.Frame(box, style="Plain.TFrame")
        row.pack(fill="x")
        ttk.Button(row, text="📂 Chọn ảnh Cover...", command=self.choose_cover).pack(side="left")
        ttk.Button(row, text="🖼 Ảnh mẫu (cover.jpg)", command=self.load_sample_cover).pack(
            side="left", padx=(6, 0))
        self.normalize_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(box, text="Chuẩn hóa Cover về 256×256 (chuẩn bài báo)",
                        variable=self.normalize_var).pack(anchor="w", pady=(8, 0))
        self.cover_info = ttk.Label(box, text="", style="Muted.TLabel")
        self.cover_info.pack(anchor="w", pady=(4, 0))

        box = self.section("2. Ảnh Bí mật (Secret Grayscale)")
        row = ttk.Frame(box, style="Plain.TFrame")
        row.pack(fill="x")
        ttk.Button(row, text="📂 Chọn ảnh Secret...", command=self.choose_secret).pack(side="left")
        ttk.Button(row, text="🪙 Ảnh mẫu (coins 246×300)", command=self.load_sample_secret).pack(
            side="left", padx=(6, 0))
        ttk.Label(box, text="Chế độ kích thước Secret (BM-01):").pack(anchor="w", pady=(8, 2))
        self.size_var = tk.StringVar(value=SIZE_ORIGINAL)
        self.size_combo = ttk.Combobox(box, textvariable=self.size_var, state="readonly",
                                       values=[SIZE_ORIGINAL, SIZE_TABLE2, SIZE_CUSTOM])
        self.size_combo.pack(fill="x")
        self.size_combo.bind("<<ComboboxSelected>>", lambda _e: self._size_mode_changed())
        row = ttk.Frame(box, style="Plain.TFrame")
        row.pack(fill="x", pady=(6, 0))
        self.custom_h = tk.IntVar(value=128)
        self.custom_w = tk.IntVar(value=128)
        ttk.Label(row, text="H").pack(side="left")
        self.spin_h = ttk.Spinbox(row, from_=8, to=4096, width=6, textvariable=self.custom_h)
        self.spin_h.pack(side="left", padx=(4, 10))
        ttk.Label(row, text="W").pack(side="left")
        self.spin_w = ttk.Spinbox(row, from_=8, to=4096, width=6, textvariable=self.custom_w)
        self.spin_w.pack(side="left", padx=(4, 0))
        self.secret_info = ttk.Label(box, text="", style="Muted.TLabel")
        self.secret_info.pack(anchor="w", pady=(4, 0))
        self._size_mode_changed()

        box = self.section("3. Thuật toán & Khóa")
        self.key_selector = KeySelector(box, default_cipher="aes",
                                        on_cipher_change=self._cipher_changed)
        self.key_selector.pack(fill="x")
        self.cache_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(box, text="Pre-cache mặt nạ Chaotic (BM-10)",
                        variable=self.cache_var).pack(anchor="w", pady=(8, 0))

        box = self.section("4. Hành động")
        self.run_btn = ttk.Button(box, text="▶ Mã hóa & Giấu tin", style="Primary.TButton",
                                  command=self.run)
        self.run_btn.pack(fill="x")
        self.save_btn = ttk.Button(box, text="💾 Lưu ảnh Stego (.png)...", command=self.save_stego,
                                   state="disabled")
        self.save_btn.pack(fill="x", pady=(6, 0))
        self.send_btn = ttk.Button(box, text="➡ Chuyển sang Tab Giải mã", command=self.send_to_decrypt,
                                   state="disabled")
        self.send_btn.pack(fill="x", pady=(6, 0))

    def _size_mode_changed(self) -> None:
        state = "normal" if self.size_var.get() == SIZE_CUSTOM else "disabled"
        self.spin_h.configure(state=state)
        self.spin_w.configure(state=state)

    def _cipher_changed(self, name: str) -> None:
        self.cache_var.set(name == "chaotic")

    def selected_secret_size(self) -> tuple[int, int] | None:
        mode = self.size_var.get()
        if mode == SIZE_TABLE2:
            return TABLE2_SECRET_SIZE
        if mode == SIZE_CUSTOM:
            try:
                h, w = int(self.custom_h.get()), int(self.custom_w.get())
            except (tk.TclError, ValueError) as exc:
                raise ValueError("Kích thước H × W phải là số nguyên dương.") from exc
            if h < 8 or w < 8 or h > 4096 or w > 4096:
                raise ValueError("Kích thước H × W phải nằm trong khoảng 8..4096.")
            return (h, w)
        return None

    # ------------------------------------------------------------------- results
    def _build_results(self) -> None:
        ttk.Label(self.right, text="Kết quả Mã hóa & Giấu tin", style="Section.TLabel").pack(
            anchor="w", pady=(0, 6))
        cards = ttk.Frame(self.right)
        cards.pack(fill="x")
        self.card_cover = ImagePreviewCard(cards, "1. Cover thực dùng", box=(185, 165))
        self.card_secret = ImagePreviewCard(cards, "2. Secret gốc (Gray)", box=(185, 165))
        self.card_cipher = ImagePreviewCard(cards, "3. Bản mã Ciphertext View", box=(185, 165))
        self.card_stego = ImagePreviewCard(cards, "4. Ảnh Stego (.png)", box=(185, 165))
        for i, card in enumerate((self.card_cover, self.card_secret, self.card_cipher, self.card_stego)):
            card.grid(row=0, column=i, padx=(0, 8), pady=(0, 8), sticky="n")
        self.stego_view_var = tk.StringVar(value="stego")
        ttk.Radiobutton(self.card_stego.footer, text="Xem ảnh Stego", value="stego",
                        variable=self.stego_view_var, command=self._refresh_stego_card).pack(anchor="w")
        ttk.Radiobutton(self.card_stego.footer, text="Bản đồ sai khác |Cover − Stego| × 50",
                        value="diff", variable=self.stego_view_var,
                        command=self._refresh_stego_card).pack(anchor="w")

        self.kpis = KpiBadgeRow(self.right)
        self.kpis.pack(fill="x", pady=(2, 6))
        self.kpis.set_items([("Trạng thái", "Chưa chạy", "neutral")])

        card = ttk.Frame(self.right, style="Card.TFrame", padding=8)
        card.pack(fill="x", pady=(0, 8))
        ttk.Label(card, text="Bảng chỉ số bảo mật kép (BM-08)", style="CardTitle.TLabel").pack(anchor="w")
        self.table = StyledTreeview(card, [
            ("group", "Nhóm đo", 250, "w"), ("npcr", "NPCR (%)", 110, "e"),
            ("uaci", "UACI (%)", 110, "e"), ("corr", "Corr", 110, "e"),
            ("entropy", "Entropy (bits)", 120, "e")], height=2)
        self.table.pack(fill="x", pady=(4, 0))

        self.hist_card = MatplotlibCard(self.right, figsize=(9.4, 2.6),
                                        title="Histogram 256-bin (gộp phẳng kênh RGB — BM-10)")
        self.hist_card.pack(fill="x")
        self.hist_card.show_message("Bấm “▶ Mã hóa & Giấu tin” để vẽ histogram.")

    # ------------------------------------------------------------------- inputs
    def _set_cover(self, img: np.ndarray, name: str) -> None:
        self.cover_rgb, self.cover_name = img, name
        h, w = img.shape[:2]
        self.cover_info.configure(text=f"{name}: {w}×{h} RGB")
        self.card_cover.set_image(img, f"{name} — {h}×{w} (chưa nhúng)")

    def _set_secret(self, img: np.ndarray, name: str) -> None:
        self.secret_gray, self.secret_name = img, name
        h, w = img.shape[:2]
        self.secret_info.configure(text=f"{name}: {h}×{w} gray")
        self.card_secret.set_image(img, f"{name} — {h}×{w}")

    def load_sample_cover(self) -> None:
        try:
            self._set_cover(load_sample_cover(self.cfg), "cover.jpg")
        except (OSError, ValueError) as exc:
            self.app.show_error("Không đọc được ảnh mẫu", str(exc))

    def load_sample_secret(self) -> None:
        try:
            self._set_secret(load_sample_secret(self.cfg), "coins")
        except (OSError, ValueError) as exc:
            self.app.show_error("Không đọc được ảnh mẫu", str(exc))

    def choose_cover(self) -> None:
        path = filedialog.askopenfilename(parent=self, title="Chọn ảnh Cover (RGB)",
                                          filetypes=IMAGE_FILETYPES)
        if path:
            try:
                self._set_cover(read_rgb(path), Path(path).name)
            except (OSError, ValueError) as exc:
                self.app.show_error("Không đọc được ảnh", str(exc))

    def choose_secret(self) -> None:
        path = filedialog.askopenfilename(parent=self, title="Chọn ảnh Secret (sẽ chuyển sang xám)",
                                          filetypes=IMAGE_FILETYPES)
        if path:
            try:
                self._set_secret(read_gray(path), Path(path).name)
            except (OSError, ValueError) as exc:
                self.app.show_error("Không đọc được ảnh", str(exc))

    # ------------------------------------------------------------------ actions
    def collect_params(self) -> dict[str, Any]:
        """Read every control on the main thread (the worker never touches Tk)."""
        if self.cover_rgb is None or self.secret_gray is None:
            raise ValueError("Hãy chọn đủ ảnh Cover và ảnh Secret.")
        problem = self.key_selector.validate()
        if problem:
            raise ValueError(problem)
        return dict(
            cover_rgb=self.cover_rgb, secret_gray=self.secret_gray, cfg=self.cfg,
            cipher_name=self.key_selector.cipher_name, key_mode=self.key_selector.key_mode,
            passphrase=self.key_selector.passphrase, cache_chaotic_mask=bool(self.cache_var.get()),
            normalize=bool(self.normalize_var.get()), secret_size=self.selected_secret_size(),
        )

    def run(self) -> None:
        try:
            params = self.collect_params()
        except ValueError as exc:
            self.app.show_error("Thiếu thông tin", str(exc))
            return
        label = CIPHER_LABELS[params["cipher_name"]]
        self.run_btn.configure(state="disabled")
        self.app.set_status(f"Đang mã hóa và nhúng tin bằng {label}...")
        cover, secret, cfg = params.pop("cover_rgb"), params.pop("secret_gray"), params.pop("cfg")
        self.app.runner.submit(run_encrypt_workflow, cover, secret, cfg, **params,
                               on_success=self.show_result, on_error=self._on_error)

    def _on_error(self, exc: BaseException, _tb: str) -> None:
        self.run_btn.configure(state="normal")
        self.app.set_status(f"Lỗi khi mã hóa: {exc}", tone="bad")
        self.app.show_error("Mã hóa thất bại", str(exc))

    def show_result(self, res: EncryptWorkflowResult) -> None:
        """Render a finished workflow (main thread)."""
        self.result = res
        self.run_btn.configure(state="normal")
        self.save_btn.configure(state="normal")
        self.send_btn.configure(state="normal")
        m = res.metrics
        ch, cw = res.cover_used_rgb.shape[:2]
        ih, iw = res.cover_input_shape[:2]
        cover_caption = f"{ch}×{cw}"
        if res.was_scaled_up:
            cover_caption += f" — Auto-scaled {ih}→{ch}" if ih == iw else f" — Auto-scaled từ {ih}×{iw}"
        self.card_cover.set_image(res.cover_used_rgb, cover_caption, tone="bad" if res.was_scaled_up else None)
        sh, sw = res.secret_gray.shape
        self.card_secret.set_image(res.secret_gray, f"{sh}×{sw}")
        self.card_cipher.set_image(res.encrypted_view,
                                   f"{res.ciphertext_len:,} byte (hiển thị {sh * sw:,} — BM-05)")
        self._refresh_stego_card()

        exact = res.is_exact
        self.kpis.set_items([
            ("Số bit LSB", f"k = {res.num_lsb}", "info"),
            ("Kích thước bản mã", f"{res.ciphertext_len:,} bytes", "neutral"),
            ("MSE", fmt_num(m["mse"]), "neutral"),
            ("PSNR (dB)", fmt_num(m["psnr"], 3), "neutral"),
            ("SSIM", fmt_num(m["ssim"], 5), "neutral"),
            ("EncTime", fmt_time_us(res.enc_time_s), "neutral"),
            ("Kiểm chứng vòng kín", "MSE = 0 ✅" if exact else "MSE ≠ 0 ❌", "ok" if exact else "bad"),
        ])
        self.table.set_rows([
            ("Bản mã (Secret vs Encrypted)", fmt_num(m["npcr_enc"]), fmt_num(m["uaci_enc"]),
             fmt_num(m["corr_enc"], 5), fmt_num(m["entropy_enc"])),
            ("Ảnh giấu tin (Cover vs Stego)", fmt_num(m["npcr_stego"]), fmt_num(m["uaci_stego"]),
             fmt_num(m["corr_stego"], 5), fmt_num(m["entropy_stego"])),
        ])
        self.hist_card.draw(lambda fig: plots.draw_triple_histograms(
            fig, res.cover_used_rgb, res.encrypted_view, res.stego_rgb))
        self.app.set_status(
            f"Hoàn tất {res.cipher_label} ({KEY_MODE_LABELS[res.key_mode]}): k = {res.num_lsb}, "
            f"PSNR = {fmt_num(m['psnr'], 3)} dB, khôi phục {'MSE = 0 ✅' if exact else 'LỖI ❌'}",
            tone="ok" if exact else "bad")

    def _refresh_stego_card(self) -> None:
        res = self.result
        if res is None:
            return
        h, w = res.stego_rgb.shape[:2]
        if self.stego_view_var.get() == "diff":
            changed = int(np.count_nonzero(res.diff_heatmap))
            self.card_stego.set_image(res.diff_heatmap,
                                      f"|Cover − Stego| × {res.diff_gain:g} — {changed:,} kênh đổi")
        else:
            self.card_stego.set_image(res.stego_rgb, f"{h}×{w} — {res.num_lsb}-LSB")

    def save_stego(self) -> None:
        if self.result is None:
            return
        path = filedialog.asksaveasfilename(
            parent=self, title="Lưu ảnh Stego (PNG lossless)", defaultextension=".png",
            filetypes=PNG_FILETYPES, initialfile=f"{self.result.cipher_name}_stego.png",
            initialdir=existing_dir(get_default_export_dir()))
        if not path:
            return
        try:
            saved = save_stego_png(png_path(path), self.result.stego_rgb)
        except (OSError, ValueError) as exc:
            self.app.show_error("Không lưu được ảnh", str(exc))
            return
        self.app.set_status(f"Đã lưu ảnh Stego lossless: {saved}", tone="ok")

    def send_to_decrypt(self) -> None:
        if self.result is None:
            return
        self.app.tab_decrypt.receive_from_encrypt(
            self.result, key_mode=self.key_selector.key_mode,
            passphrase=self.key_selector.passphrase_var.get())
        self.app.select_tab("decrypt")
```

### SOURCES/src/ui/theme.py

- **Vị trí:** `SOURCES/src/ui/theme.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 159  |  **File 81/88**

```python
"""Bright, high-contrast academic theme (readable on projectors) built on ``ttk`` 'clam'."""

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

COLORS = {
    "bg": "#F4F6F9",  # main background
    "card": "#FFFFFF",  # card background
    "border": "#D8E0EA",  # thin borders
    "navy": "#1E3A5F",  # primary accent
    "blue": "#2563EB",  # secondary accent / primary buttons
    "blue_dark": "#1D4ED8",
    "ok": "#15803D",  # integrity OK (MSE == 0, CRC OK)
    "bad": "#B91C1C",  # attack / error (CRC mismatch, wrong key)
    "warn": "#B45309",
    "text": "#1F2937",
    "muted": "#5B6B7F",
    "ok_bg": "#DCFCE7",
    "bad_bg": "#FEE2E2",
    "info_bg": "#E0ECFF",
    "warn_bg": "#FEF3C7",
    "stripe": "#F1F5FB",
    "header_sub": "#C7D6EA",
}

# One colour per cipher, reused by every chart.
CIPHER_COLORS = {"3des": "#1E3A5F", "aes": "#2563EB", "chaotic": "#15803D"}
PAPER_COLOR = "#9CA3AF"
HIST_COLOR = "#1F3B4D"

FONT_FAMILY = "Segoe UI"
MONO_FAMILY = "Consolas"
FONTS = {
    "body": (FONT_FAMILY, 10),
    "bold": (FONT_FAMILY, 10, "bold"),
    "small": (FONT_FAMILY, 9),
    "card_title": (FONT_FAMILY, 10, "bold"),
    "title": (FONT_FAMILY, 15, "bold"),
    "subtitle": (FONT_FAMILY, 10),
    "mono": (MONO_FAMILY, 10),
    "mono_bold": (MONO_FAMILY, 10, "bold"),
    "kpi_label": (FONT_FAMILY, 9),
    "kpi_value": (FONT_FAMILY, 12, "bold"),
    "banner": (FONT_FAMILY, 11, "bold"),
}

TONE_COLORS = {
    "ok": (COLORS["ok_bg"], COLORS["ok"]),
    "bad": (COLORS["bad_bg"], COLORS["bad"]),
    "warn": (COLORS["warn_bg"], COLORS["warn"]),
    "info": (COLORS["info_bg"], COLORS["navy"]),
    "neutral": (COLORS["card"], COLORS["text"]),
}


def enable_windows_dpi_awareness() -> bool:
    """Make Tk render crisply on high-DPI Windows screens. Must run before ``tk.Tk()``.

    Returns True when a DPI-awareness call succeeded; never raises.
    """
    if sys.platform != "win32":
        return False
    try:
        import ctypes

        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)  # system-DPI aware
            return True
        except (AttributeError, OSError):
            return bool(ctypes.windll.user32.SetProcessDPIAware())
    except Exception:  # noqa: BLE001 - purely cosmetic, must never break startup
        return False


def apply_theme(root: tk.Misc) -> ttk.Style:
    """Configure ttk styles and default fonts; returns the ``ttk.Style``."""
    style = ttk.Style(root)
    style.theme_use("clam")
    c = COLORS

    for name in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont"):
        try:
            tkfont.nametofont(name).configure(family=FONT_FAMILY, size=10)
        except tk.TclError:
            pass
    root.option_add("*TCombobox*Listbox.font", FONTS["body"])
    if isinstance(root, (tk.Tk, tk.Toplevel)):
        root.configure(background=c["bg"])

    style.configure(".", background=c["bg"], foreground=c["text"], font=FONTS["body"],
                    bordercolor=c["border"], focuscolor=c["blue"])
    style.configure("TFrame", background=c["bg"])
    style.configure("Card.TFrame", background=c["card"], bordercolor=c["border"],
                    lightcolor=c["card"], darkcolor=c["card"], relief="solid", borderwidth=1)
    style.configure("Plain.TFrame", background=c["card"])

    style.configure("TLabel", background=c["card"], foreground=c["text"])
    style.configure("Bg.TLabel", background=c["bg"])
    style.configure("CardTitle.TLabel", background=c["card"], foreground=c["navy"],
                    font=FONTS["card_title"])
    style.configure("Section.TLabel", background=c["bg"], foreground=c["navy"],
                    font=(FONT_FAMILY, 11, "bold"))
    style.configure("Muted.TLabel", background=c["card"], foreground=c["muted"], font=FONTS["small"])
    style.configure("Mono.TLabel", background=c["card"], font=FONTS["mono"])
    style.configure("MonoBold.TLabel", background=c["card"], font=FONTS["mono_bold"])
    style.configure("Ok.TLabel", background=c["card"], foreground=c["ok"], font=FONTS["mono_bold"])
    style.configure("Bad.TLabel", background=c["card"], foreground=c["bad"], font=FONTS["mono_bold"])
    style.configure("Status.TLabel", background=c["card"], foreground=c["text"])

    style.configure("TLabelframe", background=c["card"], bordercolor=c["border"],
                    lightcolor=c["card"], darkcolor=c["card"], relief="solid", borderwidth=1)
    style.configure("TLabelframe.Label", background=c["card"], foreground=c["navy"],
                    font=FONTS["card_title"])

    style.configure("TCheckbutton", background=c["card"])
    style.map("TCheckbutton", background=[("active", c["card"])])
    style.configure("TRadiobutton", background=c["card"])
    style.map("TRadiobutton", background=[("active", c["card"])])

    style.configure("TButton", padding=(10, 5), background="#EEF2F7", bordercolor=c["border"],
                    lightcolor="#F8FAFC", darkcolor="#E2E8F0")
    style.map("TButton", background=[("disabled", "#F1F5F9"), ("active", "#E2E8F0")],
              foreground=[("disabled", "#9CA3AF")])
    style.configure("Primary.TButton", padding=(12, 7), background=c["blue"], foreground="white",
                    bordercolor=c["blue_dark"], lightcolor=c["blue"], darkcolor=c["blue_dark"],
                    font=FONTS["bold"])
    style.map("Primary.TButton",
              background=[("disabled", "#93B4F5"), ("active", c["blue_dark"])],
              foreground=[("disabled", "#EEF2FF")])
    style.configure("Danger.TButton", foreground=c["bad"])

    style.configure("TEntry", fieldbackground="white", bordercolor=c["border"])
    style.configure("TCombobox", fieldbackground="white", bordercolor=c["border"])
    style.map("TCombobox", fieldbackground=[("readonly", "white")])
    style.configure("TSpinbox", fieldbackground="white", bordercolor=c["border"])

    style.configure("TNotebook", background=c["bg"], borderwidth=0, tabmargins=(8, 6, 8, 0))
    style.configure("TNotebook.Tab", padding=(16, 7), background="#E5EAF1", foreground=c["muted"],
                    font=FONTS["bold"], bordercolor=c["border"])
    style.map("TNotebook.Tab", background=[("selected", c["card"])],
              foreground=[("selected", c["navy"])])

    style.configure("Treeview", background="white", fieldbackground="white", rowheight=24,
                    font=FONTS["body"], bordercolor=c["border"])
    style.configure("Treeview.Heading", background=c["navy"], foreground="white",
                    font=FONTS["bold"], relief="flat", padding=(6, 4))
    style.map("Treeview.Heading", background=[("active", c["blue"])])
    style.map("Treeview", background=[("selected", "#CFE0FF")],
              foreground=[("selected", c["text"])])

    style.configure("Horizontal.TProgressbar", background=c["blue"], troughcolor="#E5EAF1",
                    bordercolor=c["border"], lightcolor=c["blue"], darkcolor=c["blue"])
    style.configure("TScrollbar", background="#E2E8F0", troughcolor=c["bg"],
                    bordercolor=c["border"], arrowcolor=c["muted"])
    return style
```

### SOURCES/src/ui/widgets.py

- **Vị trí:** `SOURCES/src/ui/widgets.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 344  |  **File 82/88**

```python
"""Reusable Tk widgets: scrollable frame, image cards, KPI badges, tables, matplotlib cards.

Matplotlib is used strictly object-oriented (``matplotlib.figure.Figure`` +
``FigureCanvasTkAgg``); ``matplotlib.pyplot`` is never imported in ``src/ui``.
"""

from __future__ import annotations

import tkinter as tk
from collections.abc import Callable, Sequence
from tkinter import ttk
from typing import Any

import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
from PIL import Image, ImageTk

from src.ui.theme import COLORS, FONTS, TONE_COLORS


# --------------------------------------------------------------------------- helpers
def array_to_pil(img: np.ndarray) -> Image.Image:
    """uint8 (H, W) gray or (H, W, 3) RGB array -> PIL image."""
    arr = np.ascontiguousarray(img)
    if arr.dtype != np.uint8:
        raise ValueError(f"image must be uint8, got {arr.dtype}")
    if arr.ndim == 2:
        return Image.fromarray(arr, mode="L")
    if arr.ndim == 3 and arr.shape[2] == 3:
        return Image.fromarray(arr, mode="RGB")
    raise ValueError(f"unsupported image shape {arr.shape}")


def fit_size(w: int, h: int, max_w: int, max_h: int, *, allow_upscale: bool = True) -> tuple[int, int]:
    """Largest size with the same aspect ratio that fits in ``max_w × max_h``."""
    scale = min(max_w / w, max_h / h)
    if not allow_upscale:
        scale = min(scale, 1.0)
    return max(1, int(round(w * scale))), max(1, int(round(h * scale)))


def resize_for_display(pil: Image.Image, max_w: int, max_h: int, *, max_upscale: float = 4.0) -> Image.Image:
    """Keep aspect ratio; NEAREST when enlarging (shows pixels/noise), LANCZOS when shrinking."""
    w, h = pil.size
    scale = min(max_w / w, max_h / h, max_upscale)
    size = (max(1, int(round(w * scale))), max(1, int(round(h * scale))))
    if size == (w, h):
        return pil
    resample = Image.Resampling.NEAREST if scale >= 1.0 else Image.Resampling.LANCZOS
    return pil.resize(size, resample)


# ------------------------------------------------------------------- ScrollableFrame
class ScrollableFrame(ttk.Frame):
    """Vertical scroll container (Canvas + ttk.Scrollbar) with mouse-wheel support.

    Put children in ``.inner``. The wheel scrolls the ScrollableFrame under the pointer
    (one global ``<MouseWheel>`` binding per Tk root), except over widgets that scroll
    themselves (Treeview, Listbox, Text).
    """

    def __init__(self, master: tk.Misc, *, width: int | None = None, inner_style: str = "TFrame",
                 fit_width: bool = False, **kwargs: Any) -> None:
        """``fit_width=True``: the canvas always matches the content's requested width
        (used for the left control column so nothing is clipped at high DPI scaling)."""
        super().__init__(master, **kwargs)
        self.fit_width = fit_width
        self.canvas = tk.Canvas(self, background=COLORS["bg"], highlightthickness=0, borderwidth=0)
        if width is not None:
            self.canvas.configure(width=width)
        self.vsb = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vsb.set)
        self.inner = ttk.Frame(self.canvas, style=inner_style)
        self._window = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")

        self.inner.bind("<Configure>", self._on_inner_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.vsb.grid(row=0, column=1, sticky="ns")
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        self._install_wheel_handler()

    def _on_inner_configure(self, _event: tk.Event) -> None:
        if self.fit_width:
            req = self.inner.winfo_reqwidth()
            if int(self.canvas.cget("width")) != req:
                self.canvas.configure(width=req)
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event: tk.Event) -> None:
        req = self.inner.winfo_reqwidth()
        self.canvas.itemconfigure(self._window, width=max(event.width, req))

    def can_scroll(self) -> bool:
        return self.inner.winfo_reqheight() > self.canvas.winfo_height()

    def scroll_units(self, units: int) -> None:
        if units and self.can_scroll():
            self.canvas.yview_scroll(units, "units")

    def scroll_to_top(self) -> None:
        self.canvas.yview_moveto(0.0)

    # global wheel dispatch ----------------------------------------------------------
    _WHEEL_FLAG = "ct204_wheel_installed"

    def _install_wheel_handler(self) -> None:
        # bind_all is interpreter-wide, so install exactly once per Tcl interpreter
        # (several windows/Toplevels must not stack duplicate handlers).
        if self.tk.getboolean(self.tk.call("info", "exists", self._WHEEL_FLAG)):
            return
        self.setvar(self._WHEEL_FLAG, 1)
        self.bind_all("<MouseWheel>", ScrollableFrame._dispatch_wheel, add="+")
        self.bind_all("<Button-4>", ScrollableFrame._dispatch_wheel, add="+")  # X11
        self.bind_all("<Button-5>", ScrollableFrame._dispatch_wheel, add="+")

    @staticmethod
    def _dispatch_wheel(event: tk.Event) -> str | None:
        try:
            widget = event.widget.winfo_containing(event.x_root, event.y_root)
        except (tk.TclError, KeyError, AttributeError):
            return None
        while widget is not None:
            if isinstance(widget, (ttk.Treeview, tk.Listbox, tk.Text)):
                return None  # let self-scrolling widgets handle it
            if isinstance(widget, ScrollableFrame):
                if getattr(event, "num", None) == 4:
                    units = -1
                elif getattr(event, "num", None) == 5:
                    units = 1
                else:
                    delta = int(getattr(event, "delta", 0))
                    units = -int(delta / 120) if abs(delta) >= 120 else (-1 if delta > 0 else 1)
                if widget.can_scroll():
                    widget.scroll_units(units)
                    return "break"
            widget = getattr(widget, "master", None)
        return None


# -------------------------------------------------------------------- ImagePreviewCard
class ImagePreviewCard(ttk.Frame):
    """Card with a title, an aspect-preserving image and a caption.

    Double-click the image to open an enlarged view in a ``Toplevel`` window.
    ``.footer`` is a free frame under the caption for extra controls.
    """

    def __init__(self, master: tk.Misc, title: str, *, box: tuple[int, int] = (240, 200),
                 placeholder: str = "(chưa có ảnh)") -> None:
        super().__init__(master, style="Card.TFrame", padding=8)
        self.box = box
        self.placeholder = placeholder
        self._array: np.ndarray | None = None
        self._photo: ImageTk.PhotoImage | None = None
        self._zoom_windows: list[tk.Toplevel] = []

        self.title_label = ttk.Label(self, text=title, style="CardTitle.TLabel")
        self.title_label.pack(anchor="w")
        self.image_label = tk.Label(self, background="#EEF2F7", foreground=COLORS["muted"],
                                    width=box[0], height=box[1], text=placeholder,
                                    font=FONTS["small"], cursor="hand2", compound="center")
        # width/height of a tk.Label with an image are in pixels; keep a fixed box
        self.image_label.configure(width=box[0], height=box[1])
        self._blank = tk.PhotoImage(master=self, width=box[0], height=box[1])
        self.image_label.configure(image=self._blank)
        self.image_label.pack(pady=(6, 4))
        self.caption = ttk.Label(self, text="", style="Muted.TLabel", wraplength=box[0],
                                 justify="center")
        self.caption.pack()
        self.footer = ttk.Frame(self, style="Plain.TFrame")
        self.footer.pack(fill="x")
        self.image_label.bind("<Double-Button-1>", lambda _e: self.open_zoom())

    @property
    def array(self) -> np.ndarray | None:
        return self._array

    def set_title(self, title: str) -> None:
        self.title_label.configure(text=title)

    def set_caption(self, text: str, *, tone: str | None = None) -> None:
        style = {"ok": "Ok.TLabel", "bad": "Bad.TLabel"}.get(tone or "", "Muted.TLabel")
        self.caption.configure(text=text, style=style)

    def set_image(self, img: np.ndarray | None, caption: str | None = None, *,
                  tone: str | None = None) -> None:
        """Show ``img`` (uint8 gray/RGB) or the placeholder when ``None``. Main thread only."""
        self._array = None if img is None else np.asarray(img)
        if img is None:
            self._photo = None
            self.image_label.configure(image=self._blank, text=self.placeholder)
        else:
            pil = resize_for_display(array_to_pil(self._array), *self.box)
            self._photo = ImageTk.PhotoImage(pil, master=self)
            self.image_label.configure(image=self._photo, text="")
        if caption is not None:
            self.set_caption(caption, tone=tone)

    def open_zoom(self) -> tk.Toplevel | None:
        if self._array is None:
            return None
        top = tk.Toplevel(self)
        top.title(f"Phóng lớn — {self.title_label.cget('text')}")
        top.configure(background=COLORS["bg"])
        sw, sh = top.winfo_screenwidth(), top.winfo_screenheight()
        pil = resize_for_display(array_to_pil(self._array), int(sw * 0.8), int(sh * 0.75),
                                 max_upscale=6.0)
        photo = ImageTk.PhotoImage(pil, master=top)
        label = tk.Label(top, image=photo, background=COLORS["bg"])
        label.image = photo  # keep a reference
        label.pack(padx=12, pady=(12, 4))
        h, w = self._array.shape[:2]
        ttk.Label(top, text=f"{w}×{h} px — hiển thị {pil.size[0]}×{pil.size[1]} (NEAREST khi phóng)",
                  style="Bg.TLabel").pack(pady=(0, 10))
        top.bind("<Escape>", lambda _e: top.destroy())
        top.focus_set()
        self._zoom_windows.append(top)
        return top


# ------------------------------------------------------------------------ KPI badges
class KpiBadgeRow(ttk.Frame):
    """Row of small KPI badges: ``set_items([(label, value, tone), ...])``."""

    def __init__(self, master: tk.Misc, **kwargs: Any) -> None:
        super().__init__(master, **kwargs)
        self._badges: list[tk.Frame] = []

    def set_items(self, items: Sequence[tuple[str, str, str]]) -> None:
        for badge in self._badges:
            badge.destroy()
        self._badges = []
        for i, (label, value, tone) in enumerate(items):
            bg, fg = TONE_COLORS.get(tone, TONE_COLORS["neutral"])
            badge = tk.Frame(self, background=bg, highlightbackground=COLORS["border"],
                             highlightthickness=1, padx=10, pady=5)
            tk.Label(badge, text=label, background=bg, foreground=COLORS["muted"],
                     font=FONTS["kpi_label"]).pack(anchor="w")
            tk.Label(badge, text=value, background=bg, foreground=fg,
                     font=FONTS["kpi_value"]).pack(anchor="w")
            badge.grid(row=i // 4 if len(items) > 8 else 0, column=i % 4 if len(items) > 8 else i,
                       padx=(0, 8), pady=4, sticky="nsew")
            self._badges.append(badge)

    def values(self) -> list[str]:
        out = []
        for badge in self._badges:
            labels = badge.winfo_children()
            out.append(labels[1].cget("text"))
        return out


# --------------------------------------------------------------------- StyledTreeview
class StyledTreeview(ttk.Frame):
    """Treeview with zebra striping and ok/bad row tags.

    ``columns`` is a sequence of ``(id, heading, width, anchor)``.
    """

    def __init__(self, master: tk.Misc, columns: Sequence[tuple[str, str, int, str]], *,
                 height: int = 4, show_hscroll: bool = False) -> None:
        super().__init__(master, style="Plain.TFrame")
        self.column_ids = [c[0] for c in columns]
        self.tree = ttk.Treeview(self, columns=self.column_ids, show="headings", height=height,
                                 selectmode="browse")
        for cid, heading, width, anchor in columns:
            self.tree.heading(cid, text=heading, anchor=anchor)
            self.tree.column(cid, width=width, minwidth=40, anchor=anchor, stretch=True)
        self.tree.tag_configure("even", background="white")
        self.tree.tag_configure("odd", background=COLORS["stripe"])
        self.tree.tag_configure("ok", foreground=COLORS["ok"])
        self.tree.tag_configure("bad", foreground=COLORS["bad"])
        self.tree.tag_configure("group", font=FONTS["bold"], foreground=COLORS["navy"])
        self.tree.grid(row=0, column=0, sticky="nsew")
        if show_hscroll:
            hsb = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
            self.tree.configure(xscrollcommand=hsb.set)
            hsb.grid(row=1, column=0, sticky="ew")
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

    def set_rows(self, rows: Sequence[Sequence[Any]], tags: Sequence[Sequence[str]] | None = None) -> None:
        self.tree.delete(*self.tree.get_children())
        for i, row in enumerate(rows):
            row_tags = ["odd" if i % 2 else "even"]
            if tags is not None and i < len(tags):
                row_tags.extend(tags[i])
            self.tree.insert("", "end", values=list(row), tags=row_tags)

    def rows(self) -> list[list[Any]]:
        return [list(self.tree.item(i, "values")) for i in self.tree.get_children()]


# ---------------------------------------------------------------------- MatplotlibCard
class MatplotlibCard(ttk.Frame):
    """Embeds an OOP ``Figure`` through ``FigureCanvasTkAgg``. Redraw with ``draw(fn)``."""

    def __init__(self, master: tk.Misc, *, figsize: tuple[float, float] = (8.0, 3.0),
                 title: str | None = None, toolbar: bool = False) -> None:
        super().__init__(master, style="Card.TFrame", padding=6)
        if title:
            ttk.Label(self, text=title, style="CardTitle.TLabel").pack(anchor="w", pady=(0, 4))
        self.figure = Figure(figsize=figsize, dpi=100, facecolor="white")
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.toolbar: NavigationToolbar2Tk | None = None
        if toolbar:
            self.toolbar = NavigationToolbar2Tk(self.canvas, self, pack_toolbar=False)
            self.toolbar.update()
            self.toolbar.pack(side="bottom", fill="x")
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def draw(self, painter: Callable[[Figure], None]) -> None:
        """Clear the figure, let ``painter(fig)`` draw, then ``draw_idle``. Main thread only."""
        self.figure.clear()
        painter(self.figure)
        self.canvas.draw_idle()

    def show_message(self, text: str) -> None:
        def paint(fig: Figure) -> None:
            ax = fig.add_subplot(111)
            ax.axis("off")
            ax.text(0.5, 0.5, text, ha="center", va="center", fontsize=11, color=COLORS["muted"],
                    wrap=True)

        self.draw(paint)


# --------------------------------------------------------------------------- Banner
class Banner(tk.Label):
    """Coloured conclusion banner (tone: ok / bad / warn / info / neutral)."""

    def __init__(self, master: tk.Misc, text: str = "", tone: str = "info") -> None:
        super().__init__(master, text=text, font=FONTS["banner"], anchor="w", justify="left",
                         padx=14, pady=10, wraplength=760)
        self.set(text, tone)

    def set(self, text: str, tone: str = "info") -> None:
        bg, fg = TONE_COLORS.get(tone, TONE_COLORS["info"])
        self.configure(text=text, background=bg, foreground=fg)
        self.tone = tone
```

### SOURCES/src/ui/worker.py

- **Vị trí:** `SOURCES/src/ui/worker.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 128  |  **File 83/88**

```python
"""Background task runner: worker threads + ``queue.Queue`` + ``root.after`` polling.

Golden Tcl/Tk rule: the worker thread only touches NumPy / pandas / crypto objects. Every
callback (``on_success`` / ``on_error`` / ``on_busy_change``) is invoked from ``_poll`` which
runs on the Tk main thread, so callbacks may freely update widgets, ``ImageTk.PhotoImage``
objects and ``canvas.draw_idle()``.
"""

from __future__ import annotations

import queue
import sys
import threading
import traceback
import tkinter as tk
from collections.abc import Callable
from typing import Any

SuccessCallback = Callable[[Any], None]
ErrorCallback = Callable[[BaseException, str], None]


class TaskRunner:
    def __init__(
        self,
        root: tk.Misc,
        *,
        on_busy_change: Callable[[bool], None] | None = None,
        poll_ms: int = 40,
    ) -> None:
        self._root = root
        self._queue: queue.Queue[tuple[str, Callable | None, Any, str]] = queue.Queue()
        self._active = 0
        self._after_id: str | None = None
        self._on_busy_change = on_busy_change
        self._poll_ms = poll_ms
        self._closed = False

    @property
    def busy(self) -> bool:
        return self._active > 0

    @property
    def active_tasks(self) -> int:
        return self._active

    def submit(
        self,
        fn: Callable[..., Any],
        *args: Any,
        on_success: SuccessCallback | None = None,
        on_error: ErrorCallback | None = None,
        **kwargs: Any,
    ) -> threading.Thread:
        """Run ``fn(*args, **kwargs)`` on a daemon thread; callbacks run on the main thread."""
        if self._closed:
            raise RuntimeError("TaskRunner has been shut down")
        self._active += 1
        if self._active == 1:
            self._notify_busy(True)

        def target() -> None:
            try:
                result = fn(*args, **kwargs)
            except BaseException as exc:  # noqa: BLE001 - forwarded to the main thread
                self._queue.put(("error", on_error, exc, traceback.format_exc()))
            else:
                self._queue.put(("ok", on_success, result, ""))

        thread = threading.Thread(target=target, name=f"ct204-{getattr(fn, '__name__', 'task')}",
                                  daemon=True)
        thread.start()
        self._schedule_poll()
        return thread

    def shutdown(self) -> None:
        """Stop polling (call before destroying the root window)."""
        self._closed = True
        if self._after_id is not None:
            try:
                self._root.after_cancel(self._after_id)
            except tk.TclError:
                pass
            self._after_id = None

    # ------------------------------------------------------------------ main thread
    def _schedule_poll(self) -> None:
        if self._after_id is None and not self._closed:
            try:
                self._after_id = self._root.after(self._poll_ms, self._poll)
            except tk.TclError:
                self._after_id = None

    def _poll(self) -> None:
        self._after_id = None
        if self._closed:
            return
        while True:
            try:
                kind, callback, payload, tb = self._queue.get_nowait()
            except queue.Empty:
                break
            self._active -= 1
            if self._closed:
                continue
            try:
                if kind == "ok":
                    if callback is not None:
                        callback(payload)
                elif callback is not None:
                    callback(payload, tb)
                else:
                    sys.stderr.write(tb)
            except Exception:  # noqa: BLE001 - a broken callback must not kill the loop
                sys.stderr.write(traceback.format_exc())
        if self._closed:
            return
        if self._active > 0:
            self._schedule_poll()
        else:
            self._notify_busy(False)

    def _notify_busy(self, busy: bool) -> None:
        if self._on_busy_change is not None:
            try:
                self._on_busy_change(busy)
            except tk.TclError:
                pass
```

### SOURCES/tests/test_crypto.py

- **Vị trí:** `SOURCES/tests/test_crypto.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 377  |  **File 84/88**

```python
"""Phase 2 tests: src/crypto (BM-03, BM-04, BM-05, BM-10)."""

from __future__ import annotations

import copy
import math

import numpy as np
import pytest

from src.config import load_config
from src.crypto import (
    CIPHER_NAMES,
    AESCipher,
    BaseCipher,
    ChaoticCipher,
    DES3Cipher,
    ciphertext_to_image_view,
    create_cipher,
    derive_bytes,
)
from src.crypto import des3_cipher as des3_module
from src.crypto.chaotic_cipher import ecc_mask, logistic_mask

COINS_SHAPE = (246, 300)  # BM-01: MATLAB coins.png


@pytest.fixture(scope="module")
def cfg():
    return load_config()


@pytest.fixture(params=CIPHER_NAMES)
def cipher(request, cfg) -> BaseCipher:
    c = create_cipher(request.param, cfg)
    c.warmup()
    return c


def _entropy(data: bytes) -> float:
    counts = np.bincount(np.frombuffer(data, dtype=np.uint8), minlength=256)
    p = counts[counts > 0] / counts.sum()
    return float(-(p * np.log2(p)).sum())


# --------------------------------------------------------------------------- derive_bytes
class TestDeriveBytes:
    def test_deterministic_and_length(self):
        a = derive_bytes(2025, 24, "3des:key:0")
        assert a == derive_bytes(2025, 24, "3des:key:0")
        assert isinstance(a, bytes) and len(a) == 24

    def test_zero_length(self):
        assert derive_bytes(2025, 0, "x") == b""

    def test_negative_length_rejected(self):
        with pytest.raises(ValueError):
            derive_bytes(2025, -1, "x")

    def test_domain_separation_by_label(self):
        assert derive_bytes(2025, 16, "aes:key") != derive_bytes(2025, 16, "aes:iv")
        assert derive_bytes(2025, 16, "aes:key") != derive_bytes(2025, 16, "3des:key:0")

    def test_domain_separation_by_seed(self):
        assert derive_bytes(2025, 16, "aes:key") != derive_bytes(2026, 16, "aes:key")

    def test_matches_spec_formula(self):
        import hashlib

        digest = hashlib.sha256(b"7:demo").digest()
        expected = (
            np.random.default_rng(int.from_bytes(digest, "big"))
            .integers(0, 256, size=10, dtype=np.uint8)
            .tobytes()
        )
        assert derive_bytes(7, 10, "demo") == expected


# ------------------------------------------------------------------- common cipher contract
class TestCipherContract:
    @pytest.mark.parametrize("length", [0, 1, 7, 8, 15, 16, 17, 1000, 65536])
    def test_roundtrip(self, cipher, length):
        data = np.random.default_rng(length).integers(0, 256, length, dtype=np.uint8).tobytes()
        assert cipher.decrypt(cipher.encrypt(data)) == data

    def test_roundtrip_coins_sized_image(self, cipher):
        secret = np.random.default_rng(1).integers(0, 256, COINS_SHAPE, dtype=np.uint8)
        pt = np.ascontiguousarray(secret).tobytes()
        recovered = np.frombuffer(cipher.decrypt(cipher.encrypt(pt)), dtype=np.uint8)
        assert np.array_equal(recovered.reshape(COINS_SHAPE), secret)

    @pytest.mark.parametrize("fill", [0x00, 0xFF])
    def test_roundtrip_constant_image(self, cipher, fill):
        # BM-05 edge cases: all-black / all-white secret, size divisible by 8 and 16.
        pt = bytes([fill]) * (64 * 64)
        assert cipher.decrypt(cipher.encrypt(pt)) == pt

    def test_ciphertext_length(self, cipher):
        for length in (0, 1, 15, 16, 73800):
            ct = cipher.encrypt(b"\x00" * length)
            if cipher.block_size is None:
                assert len(ct) == length
            else:
                bs = cipher.block_size
                assert len(ct) % bs == 0
                assert len(ct) == (length // bs + 1) * bs  # PKCS#7 always adds 1..bs bytes

    def test_encrypt_is_deterministic_and_stateless(self, cipher):
        pt = b"hybrid crypto-steganography" * 10
        assert cipher.encrypt(pt) == cipher.encrypt(pt)

    def test_ciphertext_differs_from_plaintext(self, cipher):
        pt = bytes(range(256)) * 4
        assert cipher.encrypt(pt)[: len(pt)] != pt

    def test_ciphertext_looks_random_on_black_image(self, cipher):
        ct = cipher.encrypt(b"\x00" * (COINS_SHAPE[0] * COINS_SHAPE[1]))
        assert _entropy(ct) > 7.99

    def test_same_config_same_ciphertext(self, cipher, cfg):
        other = create_cipher(cipher.name, cfg)
        assert other.encrypt(b"abc" * 50) == cipher.encrypt(b"abc" * 50)

    def test_seed_offset_changes_ciphertext(self, cipher, cfg):
        other = create_cipher(cipher.name, cfg, seed_offset=1)
        assert other.encrypt(b"abc" * 50) != cipher.encrypt(b"abc" * 50)

    def test_is_base_cipher(self, cipher):
        assert isinstance(cipher, BaseCipher)
        assert cipher.name in CIPHER_NAMES


# ------------------------------------------------------------------------------ 3DES
class TestDES3:
    def test_sizes(self, cfg):
        c = DES3Cipher.from_config(cfg)
        assert c.name == "3des" and c.block_size == 8
        assert len(c.key) == 24 and len(c.iv) == 8

    def test_key_has_odd_parity(self, cfg):
        key = DES3Cipher.from_config(cfg).key
        assert all(bin(b).count("1") % 2 == 1 for b in key)

    def test_derived_from_spec_labels(self, cfg):
        seed = cfg["crypto"]["key_seed"]
        c = DES3Cipher.from_config(cfg)
        assert c.iv == derive_bytes(seed, 8, "3des:iv")
        assert c.key == des3_module.DES3.adjust_key_parity(derive_bytes(seed, 24, "3des:key:0"))

    @pytest.mark.parametrize("key_len,iv_len", [(16, 8), (23, 8), (24, 7), (24, 16)])
    def test_rejects_wrong_sizes(self, key_len, iv_len):
        with pytest.raises(ValueError):
            DES3Cipher(b"\x01" * key_len, b"\x02" * iv_len)

    @pytest.mark.parametrize(
        "key",
        [
            b"ABCDEFGH" * 2 + b"12345678",  # K1 == K2
            b"ABCDEFGH" + b"12345678" * 2,  # K2 == K3
        ],
    )
    def test_rejects_degenerate_key(self, key):
        with pytest.raises(ValueError):
            DES3Cipher(key, b"\x00" * 8)

    def test_from_config_skips_degenerate_key(self, cfg, monkeypatch):
        real = des3_module.derive_bytes
        degenerate = b"ABCDEFGH" * 2 + b"12345678"
        labels: list[str] = []

        def fake(seed, length, label):
            labels.append(label)
            if label == "3des:key:0":
                return degenerate
            return real(seed, length, label)

        monkeypatch.setattr(des3_module, "derive_bytes", fake)
        c = DES3Cipher.from_config(cfg)
        assert "3des:key:1" in labels
        assert c.key == des3_module.DES3.adjust_key_parity(
            real(cfg["crypto"]["key_seed"], 24, "3des:key:1")
        )

    @pytest.mark.parametrize("length", [0, 7, 9, 15])
    def test_decrypt_rejects_bad_length(self, cfg, length):
        with pytest.raises(ValueError):
            DES3Cipher.from_config(cfg).decrypt(b"\x00" * length)

    def test_config_size_mismatch(self, cfg):
        bad = copy.deepcopy(cfg)
        bad["crypto"]["des3"]["key_bytes"] = 16
        with pytest.raises(ValueError):
            DES3Cipher.from_config(bad)


# ------------------------------------------------------------------------------- AES
class TestAES:
    def test_sizes(self, cfg):
        c = AESCipher.from_config(cfg)
        assert c.name == "aes" and c.block_size == 16
        assert len(c.key) == 16 and len(c.iv) == 16

    def test_derived_from_spec_labels(self, cfg):
        seed = cfg["crypto"]["key_seed"]
        c = AESCipher.from_config(cfg)
        assert c.key == derive_bytes(seed, 16, "aes:key")
        assert c.iv == derive_bytes(seed, 16, "aes:iv")

    def test_key_independent_from_3des(self, cfg):
        # BM-03 option B pitfall: a shared RNG would make AES key == 3DES key[:16].
        aes, des3 = AESCipher.from_config(cfg), DES3Cipher.from_config(cfg)
        assert aes.key != des3.key[:16]
        assert aes.iv[:8] != des3.iv

    @pytest.mark.parametrize("key_len,iv_len", [(24, 16), (32, 16), (16, 8)])
    def test_rejects_wrong_sizes(self, key_len, iv_len):
        with pytest.raises(ValueError):
            AESCipher(b"\x01" * key_len, b"\x02" * iv_len)

    @pytest.mark.parametrize("length", [0, 8, 15, 17])
    def test_decrypt_rejects_bad_length(self, cfg, length):
        with pytest.raises(ValueError):
            AESCipher.from_config(cfg).decrypt(b"\x00" * length)

    def test_decrypt_wrong_key_fails_or_differs(self, cfg):
        pt = b"secret image bytes" * 20
        ct = AESCipher.from_config(cfg).encrypt(pt)
        other = AESCipher.from_config(cfg, seed_offset=99)
        try:
            assert other.decrypt(ct) != pt
        except ValueError:
            pass  # invalid PKCS#7 padding is the usual outcome

    def test_config_size_mismatch(self, cfg):
        bad = copy.deepcopy(cfg)
        bad["crypto"]["aes"]["key_bytes"] = 32
        with pytest.raises(ValueError):
            AESCipher.from_config(bad)


# --------------------------------------------------------------------------- Chaotic
def _reference_logistic(x0: float, r: float, n: int) -> np.ndarray:
    out, x = [], x0
    for _ in range(n):
        x = r * x * (1.0 - x)
        out.append(min(max(math.floor(x * 256.0), 0), 255))
    return np.array(out, dtype=np.uint8)


class TestChaotic:
    def test_config_parameters(self, cfg):
        c = ChaoticCipher.from_config(cfg)
        assert c.name == "chaotic" and c.block_size is None
        assert c.x0 == 0.785398 and c.r == 3.999 and c.ecc_seed == 42
        assert c.cache_mask is False

    def test_logistic_matches_reference(self):
        assert np.array_equal(
            logistic_mask(0.785398, 3.999, 5000), _reference_logistic(0.785398, 3.999, 5000)
        )

    def test_mask_starts_at_x1(self):
        x1 = 3.999 * 0.785398 * (1.0 - 0.785398)
        assert logistic_mask(0.785398, 3.999, 1)[0] == math.floor(x1 * 256.0)

    def test_mask_clips_x_equal_one(self):
        # x0=0.5, r=4 -> x1 = 1.0 exactly -> floor(256) must clip to 255, then x stays 0.
        assert logistic_mask(0.5, 4.0, 3).tolist() == [255, 0, 0]

    def test_mask_dtype_and_length(self):
        m = logistic_mask(0.785398, 3.999, 100)
        assert m.dtype == np.uint8 and m.shape == (100,)
        assert logistic_mask(0.785398, 3.999, 0).shape == (0,)

    def test_ecc_mask_is_seeded_prng(self):
        expected = np.random.default_rng(42).integers(0, 256, size=64, dtype=np.uint8)
        assert np.array_equal(ecc_mask(42, 64), expected)

    def test_encrypt_is_double_xor(self, cfg):
        c = ChaoticCipher.from_config(cfg)
        pt = np.random.default_rng(3).integers(0, 256, 4096, dtype=np.uint8)
        expected = pt ^ logistic_mask(0.785398, 3.999, 4096) ^ ecc_mask(42, 4096)
        assert c.encrypt(pt.tobytes()) == expected.tobytes()

    def test_empty_input(self, cfg):
        c = ChaoticCipher.from_config(cfg)
        assert c.encrypt(b"") == b"" and c.decrypt(b"") == b""

    def test_seed_offset_shifts_only_ecc_seed(self, cfg):
        c = ChaoticCipher.from_config(cfg, seed_offset=5)
        assert (c.x0, c.r, c.ecc_seed) == (0.785398, 3.999, 47)

    @pytest.mark.parametrize("x0", [0.0, 1.0, -0.1, 1.5])
    def test_rejects_bad_x0(self, x0):
        with pytest.raises(ValueError):
            ChaoticCipher(x0, 3.999, 42)

    @pytest.mark.parametrize("r", [0.0, -1.0, 4.0001])
    def test_rejects_bad_r(self, r):
        with pytest.raises(ValueError):
            ChaoticCipher(0.5, r, 42)

    def test_accepts_r_equal_four(self):
        ChaoticCipher(0.3, 4.0, 1)

    def test_cache_mask_same_output(self, cfg):
        pt = bytes(range(256)) * 50
        plain = ChaoticCipher.from_config(cfg)
        cached = ChaoticCipher.from_config(cfg, cache_mask=True)
        assert cached.encrypt(pt) == plain.encrypt(pt)
        assert cached.decrypt(cached.encrypt(pt)) == pt

    def test_cache_mask_reuses_and_recomputes_by_length(self, cfg):
        c = ChaoticCipher.from_config(cfg, cache_mask=True)
        m1 = c.combined_mask(100)
        assert c.combined_mask(100) is m1  # reused
        m2 = c.combined_mask(200)
        assert m2 is not m1 and m2.shape == (200,)
        assert np.array_equal(m2[:100], m1)  # same keystream prefix

    def test_no_cache_by_default(self, cfg):
        c = ChaoticCipher.from_config(cfg)
        assert c.combined_mask(100) is not c.combined_mask(100)

    def test_warmup(self, cfg):
        ChaoticCipher.from_config(cfg).warmup()


# ---------------------------------------------------------------- ciphertext_to_image_view
class TestImageView:
    def test_truncates_padding(self, cfg):
        aes = AESCipher.from_config(cfg)
        ct = aes.encrypt(b"\x00" * (COINS_SHAPE[0] * COINS_SHAPE[1]))
        assert len(ct) == 73808
        view = ciphertext_to_image_view(ct, COINS_SHAPE)
        assert view.shape == COINS_SHAPE and view.dtype == np.uint8
        assert view.tobytes() == ct[:73800]

    def test_exact_length_stream(self, cfg):
        ct = ChaoticCipher.from_config(cfg).encrypt(b"\x10" * 12)
        assert ciphertext_to_image_view(ct, (3, 4)).tobytes() == ct

    def test_view_is_writable_copy(self):
        view = ciphertext_to_image_view(b"\x01" * 4, (2, 2))
        view[0, 0] = 9  # must not raise (frombuffer arrays are read-only)

    def test_too_short(self):
        with pytest.raises(ValueError):
            ciphertext_to_image_view(b"\x00" * 5, (2, 3))

    @pytest.mark.parametrize("shape", [(0, 3), (3, -1)])
    def test_bad_shape(self, shape):
        with pytest.raises(ValueError):
            ciphertext_to_image_view(b"\x00" * 9, shape)


# --------------------------------------------------------------------------------- factory
class TestFactory:
    @pytest.mark.parametrize(
        "name,cls",
        [("3des", DES3Cipher), ("des3", DES3Cipher), ("3DES", DES3Cipher),
         ("aes", AESCipher), (" AES ", AESCipher), ("chaotic", ChaoticCipher)],
    )
    def test_names_and_aliases(self, cfg, name, cls):
        assert isinstance(create_cipher(name, cfg), cls)

    def test_unknown_name(self, cfg):
        with pytest.raises(ValueError):
            create_cipher("rsa", cfg)

    def test_cache_flag_passthrough(self, cfg):
        assert create_cipher("chaotic", cfg, cache_chaotic_mask=True).cache_mask is True
        assert create_cipher("chaotic", cfg).cache_mask is False

    def test_benchmark_cipher_list_is_supported(self, cfg):
        for name in cfg["benchmark"]["ciphers"]:
            create_cipher(name, cfg)
```

### SOURCES/tests/test_lsb.py

- **Vị trí:** `SOURCES/tests/test_lsb.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 262  |  **File 85/88**

```python
"""Phase 3 tests: src/stego/lsb.py (BM-02, BM-06, BM-07)."""

from __future__ import annotations

import ast
import inspect
import struct
import zlib

import numpy as np
import pytest

from src.stego import lsb
from src.stego.lsb import (
    HEADER_BITS,
    EmbedResult,
    choose_num_lsb,
    embed,
    extract,
    pack_header,
    scaled_cover_size,
    unpack_header,
)

H, W = 256, 256
M = H * W * 3  # 196,608 channel values
M_AVAIL = M - HEADER_BITS  # 196,480
CAP_BYTES = {k: M_AVAIL * k // 8 for k in (1, 2, 3)}  # 24,560 / 49,120 / 73,680


@pytest.fixture(scope="module")
def cover() -> np.ndarray:
    return np.random.default_rng(0).integers(0, 256, (H, W, 3), dtype=np.uint8)


def _payload(n: int, seed: int = 1) -> bytes:
    return np.random.default_rng(seed).integers(0, 256, n, dtype=np.uint8).tobytes()


# ------------------------------------------------------------------------------ header
class TestHeader:
    def test_size_and_layout(self):
        hdr = pack_header(2, (246, 300), 73808)
        assert len(hdr) == 16
        magic, ver, k, h, w, n, crc = struct.unpack(">4sBBHHIH", hdr)
        assert (magic, ver, k, h, w, n) == (b"HCST", 1, 2, 246, 300, 73808)
        assert crc == zlib.crc32(hdr[:14]) & 0xFFFF

    def test_roundtrip(self):
        assert unpack_header(pack_header(3, (65535, 1), 2**32 - 1)) == (3, (65535, 1), 2**32 - 1)

    def test_bad_magic(self):
        hdr = bytearray(pack_header(1, (2, 2), 4))
        hdr[0:4] = b"XXXX"
        with pytest.raises(ValueError, match="magic"):
            unpack_header(bytes(hdr))

    @pytest.mark.parametrize("byte_index", [4, 5, 7, 12, 15])
    def test_crc_detects_corruption(self, byte_index):
        hdr = bytearray(pack_header(1, (10, 20), 200))
        hdr[byte_index] ^= 0x01
        with pytest.raises(ValueError, match="CRC"):
            unpack_header(bytes(hdr))

    def test_bad_version_with_valid_crc(self):
        body = struct.pack(">4sBBHHI", b"HCST", 2, 1, 4, 4, 16)
        hdr = body + struct.pack(">H", zlib.crc32(body) & 0xFFFF)
        with pytest.raises(ValueError, match="version"):
            unpack_header(hdr)

    def test_wrong_length(self):
        with pytest.raises(ValueError):
            unpack_header(b"\x00" * 15)

    @pytest.mark.parametrize(
        "k,shape,n",
        [(0, (2, 2), 4), (9, (2, 2), 4), (1, (0, 2), 4), (1, (2, 65536), 4), (1, (2, 2), -1),
         (1, (2, 2), 2**32)],
    )
    def test_pack_rejects_out_of_range(self, k, shape, n):
        with pytest.raises(ValueError):
            pack_header(k, shape, n)


# --------------------------------------------------------------- num_lsb & scale-up
class TestCapacity:
    @pytest.mark.parametrize(
        "n_bytes,expected",
        [(0, 1), (1, 1), (CAP_BYTES[1], 1), (CAP_BYTES[1] + 1, 2), (CAP_BYTES[2], 2),
         (CAP_BYTES[2] + 1, 3), (CAP_BYTES[3], 3), (CAP_BYTES[3] + 1, None)],
    )
    def test_choose_num_lsb_boundaries(self, n_bytes, expected):
        assert choose_num_lsb(M, 8 * n_bytes, 3) == expected

    def test_choose_respects_max_lsb(self):
        assert choose_num_lsb(M, 8 * (CAP_BYTES[1] + 1), 1) is None

    def test_coins_scale_to_257(self):
        # BM-07: 246x300 coins + PKCS#7 = 73,808 B -> cover grows from 256x256 to 257x257.
        assert scaled_cover_size(256, 256, 8 * 73808, 3) == (257, 257)

    @pytest.mark.parametrize("n_bytes", [CAP_BYTES[3] + 1, 100_000, 500_000])
    def test_scaled_size_fits_and_is_minimal(self, n_bytes):
        bits = 8 * n_bytes
        h, w = scaled_cover_size(256, 256, bits, 3)
        assert (3 * h * w - HEADER_BITS) * 3 >= bits
        assert (3 * (h - 1) * (w - 1) - HEADER_BITS) * 3 < bits

    def test_non_square_cover_keeps_aspect(self):
        h, w = scaled_cover_size(100, 200, 8 * 30_000, 3)
        assert abs(w / h - 2.0) < 0.05


# ---------------------------------------------------------------- embed / extract
class TestEmbedExtract:
    @pytest.mark.parametrize(
        "n_bytes,k", [(1, 1), (1000, 1), (CAP_BYTES[1], 1), (CAP_BYTES[1] + 1, 2),
                      (CAP_BYTES[2], 2), (CAP_BYTES[2] + 1, 3), (CAP_BYTES[3], 3)],
    )
    def test_roundtrip_each_num_lsb(self, cover, n_bytes, k):
        ct = _payload(n_bytes)
        res = embed(cover, ct, (7, 9))
        assert isinstance(res, EmbedResult)
        assert res.num_lsb == k and not res.was_scaled_up
        assert res.stego_rgb.shape == cover.shape == res.cover_used_rgb.shape
        assert res.ciphertext_len == n_bytes and res.secret_shape == (7, 9)
        assert extract(res.stego_rgb) == (ct, (7, 9), k)

    @pytest.mark.parametrize("n_bytes", [5, CAP_BYTES[1] + 3, CAP_BYTES[2] + 7, CAP_BYTES[3]])
    def test_only_allowed_bits_change(self, cover, n_bytes):
        res = embed(cover, _payload(n_bytes), (1, 1))
        k = res.num_lsb
        n_used = -(-8 * n_bytes // k)
        diff = (res.stego_rgb ^ cover).reshape(-1)
        assert not np.any(diff[:HEADER_BITS] & 0xFE)  # header: 1 LSB only
        assert not np.any(diff[HEADER_BITS : HEADER_BITS + n_used] & (0xFF ^ ((1 << k) - 1)))
        assert not np.any(diff[HEADER_BITS + n_used :])  # rest untouched

    def test_header_survives_three_lsb_payload(self, cover):
        res = embed(cover, _payload(CAP_BYTES[3]), (3, 4))
        hdr = np.packbits(res.stego_rgb.reshape(-1)[:HEADER_BITS] & 1).tobytes()
        assert unpack_header(hdr) == (3, (3, 4), CAP_BYTES[3])

    def test_payload_starts_at_flat_128(self, cover):
        res = embed(cover, b"\xff", (1, 1))  # 8 one-bits at 1 LSB
        flat = res.stego_rgb.reshape(-1)
        assert np.all(flat[HEADER_BITS : HEADER_BITS + 8] & 1 == 1)

    def test_bit_order_msb_first_within_group(self, cover):
        res = embed(cover, b"\xb4", (1, 1))  # 1011 0100; fits 1 LSB
        flat = res.stego_rgb.reshape(-1)
        assert (flat[HEADER_BITS : HEADER_BITS + 8] & 1).tolist() == [1, 0, 1, 1, 0, 1, 0, 0]

    def test_empty_ciphertext(self, cover):
        res = embed(cover, b"", (1, 1))
        assert res.num_lsb == 1
        assert extract(res.stego_rgb) == (b"", (1, 1), 1)
        assert np.array_equal(res.stego_rgb.reshape(-1)[HEADER_BITS:], cover.reshape(-1)[HEADER_BITS:])

    def test_input_cover_not_modified(self, cover):
        before = cover.copy()
        res = embed(cover, _payload(5000), (1, 1))
        assert np.array_equal(cover, before)
        assert not np.shares_memory(res.stego_rgb, cover)
        assert not np.shares_memory(res.stego_rgb, res.cover_used_rgb)

    def test_scale_up_coins_payload(self, cover):
        ct = _payload(73808)
        res = embed(cover, ct, (246, 300))
        assert res.was_scaled_up and res.num_lsb == 3
        assert res.stego_rgb.shape == res.cover_used_rgb.shape == (257, 257, 3)
        assert extract(res.stego_rgb) == (ct, (246, 300), 3)
        diff = res.stego_rgb ^ res.cover_used_rgb  # stego differs from cover_used only in LSBs
        assert not np.any(diff & 0xF8)

    def test_scale_up_large_payload(self, cover):
        ct = _payload(300_000)
        res = embed(cover, ct, (500, 600))
        assert res.was_scaled_up and res.num_lsb == 3
        assert extract(res.stego_rgb)[0] == ct

    def test_max_lsb_one_scales_earlier(self, cover):
        res = embed(cover, _payload(CAP_BYTES[1] + 1), (1, 1), max_lsb=1)
        assert res.was_scaled_up and res.num_lsb == 1
        assert extract(res.stego_rgb)[2] == 1

    def test_tiny_cover_scales_up(self):
        tiny = np.full((4, 4, 3), 128, dtype=np.uint8)  # 48 channels < 128 header bits
        res = embed(tiny, b"abc", (1, 3))
        assert res.was_scaled_up
        assert extract(res.stego_rgb)[0] == b"abc"

    @pytest.mark.parametrize("interp", ["nearest", "linear", "area", "lanczos", "CUBIC"])
    def test_interpolations(self, cover, interp):
        res = embed(cover, _payload(80_000), (1, 1), interpolation=interp)
        assert extract(res.stego_rgb)[0] == _payload(80_000)


# ------------------------------------------------------------------------ validation
class TestValidation:
    @pytest.mark.parametrize(
        "bad",
        [np.zeros((16, 16), np.uint8), np.zeros((16, 16, 4), np.uint8),
         np.zeros((16, 16, 3), np.float32), np.zeros((16, 16, 3), np.uint16)],
    )
    def test_embed_rejects_bad_cover(self, bad):
        with pytest.raises(ValueError):
            embed(bad, b"x", (1, 1))

    @pytest.mark.parametrize("max_lsb", [0, 9])
    def test_embed_rejects_bad_max_lsb(self, cover, max_lsb):
        with pytest.raises(ValueError):
            embed(cover, b"x", (1, 1), max_lsb=max_lsb)

    def test_embed_rejects_unknown_interpolation(self, cover):
        with pytest.raises(ValueError):
            embed(cover, b"x", (1, 1), interpolation="bogus")

    @pytest.mark.parametrize("shape", [(0, 5), (5, 70000)])
    def test_embed_rejects_bad_secret_shape(self, cover, shape):
        with pytest.raises(ValueError):
            embed(cover, b"x", shape)

    def test_extract_plain_cover_fails(self, cover):
        with pytest.raises(ValueError):
            extract(cover)

    def test_extract_constant_image_fails(self):
        with pytest.raises(ValueError, match="magic"):
            extract(np.zeros((64, 64, 3), np.uint8))

    def test_extract_too_small(self):
        with pytest.raises(ValueError):
            extract(np.zeros((6, 7, 3), np.uint8))  # 126 < 128

    def test_extract_rejects_non_uint8(self):
        with pytest.raises(ValueError):
            extract(np.zeros((64, 64, 3), np.float64))

    def test_extract_detects_flipped_header_bit(self, cover):
        res = embed(cover, _payload(100), (10, 10))
        stego = res.stego_rgb.copy()
        stego.reshape(-1)[100] ^= 1  # inside the CRC-protected length/shape fields
        with pytest.raises(ValueError):
            extract(stego)

    def test_extract_detects_truncated_image(self, cover):
        res = embed(cover, _payload(CAP_BYTES[1]), (1, 1))
        with pytest.raises(ValueError, match="capacity"):
            extract(res.stego_rgb[:128])  # header intact, payload cut off


# ------------------------------------------------------------------ no pixel loops
def test_lsb_module_has_no_python_loops():
    """DoD: no Python loops over pixels/bits anywhere in lsb.py."""
    tree = ast.parse(inspect.getsource(lsb))
    loops = [
        type(n).__name__
        for n in ast.walk(tree)
        if isinstance(n, (ast.For, ast.While, ast.AsyncFor, ast.comprehension))
    ]
    assert loops == []
```

### SOURCES/tests/test_metrics.py

- **Vị trí:** `SOURCES/tests/test_metrics.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 408  |  **File 86/88**

```python
"""Phase 4 tests: visual metrics, dual security metrics, and CLI scripts (BM-08, BM-09, BM-10)."""

from __future__ import annotations

import math
import time

import cv2
import numpy as np
import pandas as pd
import pytest

from scripts import run_benchmark, run_single
from src.config import load_config
from src.crypto import BaseCipher, ChaoticCipher, create_cipher
from src.metrics import (
    adjacent_pixel_correlation,
    compute_all_metrics,
    compute_dual_security_metrics,
    compute_visual_metrics,
    cross_correlation,
    measure_enc_time,
    mse,
    npcr,
    psnr,
    shannon_entropy,
    ssim,
    uaci,
)
from src.pipeline import read_gray, read_rgb, run_from_config


@pytest.fixture(scope="module")
def cfg():
    return load_config()


# --------------------------------------------------------------------------- visual.py
class TestVisualMetrics:
    def test_identical_images(self):
        img = np.random.default_rng(10).integers(0, 256, (64, 64, 3), dtype=np.uint8)
        assert mse(img, img) == 0.0
        assert math.isinf(psnr(img, img))
        assert ssim(img, img) == pytest.approx(1.0)

    def test_mse_rgb_divides_by_all_three_channels_bm09(self):
        # BM-09: half of all H*W*3 channel values differ by 1 -> MSE == 0.5, PSNR == 51.1411 dB.
        a = np.zeros((32, 32, 3), dtype=np.uint8)
        b = a.copy()
        flat = b.reshape(-1)
        flat[: flat.size // 2] = 1
        assert mse(a, b) == pytest.approx(0.5, abs=1e-12)
        assert psnr(a, b) == pytest.approx(10.0 * math.log10(255.0**2 / 0.5), rel=1e-12)

    def test_no_uint8_underflow_in_mse(self):
        zeros = np.zeros((16, 16, 3), dtype=np.uint8)
        ones = np.full((16, 16, 3), 255, dtype=np.uint8)
        assert mse(zeros, ones) == pytest.approx(255.0**2)
        assert mse(ones, zeros) == pytest.approx(255.0**2)
        assert psnr(zeros, ones) == pytest.approx(0.0, abs=1e-12)

    def test_ssim_2d_and_small_window(self):
        a = np.arange(25, dtype=np.uint8).reshape(5, 5)
        b = a.copy()
        assert ssim(a, b) == pytest.approx(1.0)
        with pytest.raises(ValueError):
            ssim(np.zeros((2, 2), dtype=np.uint8), np.zeros((2, 2), dtype=np.uint8))

    def test_ssim_uses_gaussian_weights_matching_matlab_bm09(self):
        from skimage.metrics import structural_similarity

        rng = np.random.default_rng(42)
        a = rng.integers(0, 256, (32, 32, 3), dtype=np.uint8)
        b = a.copy()
        b[8:16, 8:16] = 255 - b[8:16, 8:16]
        expected_gauss = float(
            structural_similarity(
                a,
                b,
                data_range=255,
                channel_axis=-1,
                gaussian_weights=True,
                sigma=1.5,
                use_sample_covariance=False,
            )
        )
        uniform_box = float(structural_similarity(a, b, data_range=255, channel_axis=-1))
        assert ssim(a, b) == pytest.approx(expected_gauss, abs=1e-12)
        assert abs(ssim(a, b) - uniform_box) > 1e-3

    def test_compute_visual_metrics_keys(self):
        a = np.full((32, 32, 3), 100, dtype=np.uint8)
        b = np.full((32, 32, 3), 101, dtype=np.uint8)
        res = compute_visual_metrics(a, b)
        assert set(res) == {"mse", "psnr", "ssim"}
        assert res["mse"] == pytest.approx(1.0)
        assert res["psnr"] == pytest.approx(10.0 * math.log10(255.0**2))

    @pytest.mark.parametrize(
        "a,b",
        [
            (np.zeros((8, 8, 3), np.uint8), np.zeros((8, 9, 3), np.uint8)),
            (np.zeros((8, 8, 3), np.float32), np.zeros((8, 8, 3), np.float32)),
            (np.zeros((8,), np.uint8), np.zeros((8,), np.uint8)),
            (np.zeros((0, 8), np.uint8), np.zeros((0, 8), np.uint8)),
        ],
    )
    def test_rejects_invalid_pairs(self, a, b):
        with pytest.raises(ValueError):
            mse(a, b)


# ------------------------------------------------------------------------- security.py
class TestSecurityMetrics:
    def test_npcr_exact_values(self):
        a = np.zeros((10, 20), dtype=np.uint8)
        b = np.zeros((10, 20), dtype=np.uint8)
        assert npcr(a, b) == 0.0
        b[:5, :] = 1
        assert npcr(a, b) == pytest.approx(50.0)
        b[:, :] = 7
        assert npcr(a, b) == pytest.approx(100.0)

    def test_uaci_symmetric_and_no_uint8_underflow(self):
        a = np.full((16, 16), 10, dtype=np.uint8)
        b = np.full((16, 16), 35, dtype=np.uint8)
        expected = (25.0 / 255.0) * 100.0
        assert uaci(a, b) == pytest.approx(expected)
        assert uaci(b, a) == pytest.approx(expected)
        assert uaci(np.zeros((4, 4), np.uint8), np.full((4, 4), 255, np.uint8)) == pytest.approx(100.0)

    def test_shannon_entropy_known_distributions(self):
        assert shannon_entropy(np.full((32, 32), 42, dtype=np.uint8)) == 0.0
        half = np.array([0, 255] * 512, dtype=np.uint8).reshape(32, 32)
        assert shannon_entropy(half) == pytest.approx(1.0)
        uniform = np.repeat(np.arange(256, dtype=np.uint8), 64).reshape(128, 128)
        assert shannon_entropy(uniform) == pytest.approx(8.0, abs=1e-12)

    def test_cross_correlation_2d_and_3d_matches_numpy_bm09(self):
        rng = np.random.default_rng(99)
        g1 = rng.integers(0, 256, (40, 50), dtype=np.uint8)
        g2 = rng.integers(0, 256, (40, 50), dtype=np.uint8)
        expected_2d = float(np.corrcoef(g1.ravel(), g2.ravel())[0, 1])
        assert cross_correlation(g1, g2) == pytest.approx(expected_2d, abs=1e-12)
        assert cross_correlation(g1, g1) == pytest.approx(1.0)
        assert cross_correlation(g1, (255 - g1).astype(np.uint8)) == pytest.approx(-1.0)

        rgb1 = rng.integers(0, 256, (30, 30, 3), dtype=np.uint8)
        rgb2 = rng.integers(0, 256, (30, 30, 3), dtype=np.uint8)
        expected_3d = float(
            np.mean([np.corrcoef(rgb1[..., c].ravel(), rgb2[..., c].ravel())[0, 1] for c in range(3)])
        )
        assert cross_correlation(rgb1, rgb2) == pytest.approx(expected_3d, abs=1e-12)

    def test_cross_correlation_constant_image_returns_zero_without_warning(self):
        const = np.full((16, 16), 128, dtype=np.uint8)
        rand = np.random.default_rng(7).integers(0, 256, (16, 16), dtype=np.uint8)
        assert cross_correlation(const, rand) == 0.0
        assert cross_correlation(const, const) == 0.0

    @pytest.mark.parametrize("direction", ["horizontal", "vertical", "diagonal"])
    def test_adjacent_pixel_correlation(self, direction):
        grad = np.tile(np.arange(128, dtype=np.uint8), (128, 1))
        noise = np.random.default_rng(123).integers(0, 256, (128, 128), dtype=np.uint8)
        if direction != "vertical":
            assert adjacent_pixel_correlation(grad, direction) > 0.95
        assert abs(adjacent_pixel_correlation(noise, direction)) < 0.05

    def test_adjacent_rejects_bad_direction(self):
        with pytest.raises(ValueError):
            adjacent_pixel_correlation(np.zeros((8, 8), dtype=np.uint8), " sideways ")

    def test_measure_enc_time_and_warmup_hook(self, cfg, monkeypatch):
        calls: list[str] = []
        cipher = ChaoticCipher.from_config(cfg)
        real_warmup = cipher.warmup

        def tracked_warmup():
            calls.append("warmup")
            real_warmup()

        monkeypatch.setattr(cipher, "warmup", tracked_warmup)
        ct1, dt1 = measure_enc_time(cipher, b"hello world" * 100, warmup=True)
        assert calls == ["warmup"] and dt1 > 0.0
        ct2, dt2 = measure_enc_time(cipher, b"hello world" * 100, warmup=False)
        assert calls == ["warmup"] and dt2 > 0.0
        assert ct1 == ct2 == cipher.encrypt(b"hello world" * 100)

    def test_dual_metrics_match_table2_regime_bm08(self, cfg):
        res = run_from_config(cfg, "aes", secret_size=(156, 156))
        m = res.metrics
        assert m["mse"] == pytest.approx(0.50, abs=0.02)
        assert m["psnr"] == pytest.approx(51.15, abs=0.25)
        assert m["ssim"] > 0.995
        assert m["npcr_enc"] == pytest.approx(99.61, abs=0.35)
        assert 29.0 <= m["uaci_enc"] <= 33.0
        assert abs(m["corr_enc"]) < 0.05
        assert m["entropy_enc"] > 7.99
        # Stego vs cover has tiny UACI and high correlation, while stego entropy stays natural (~7.x).
        assert m["uaci_stego"] < 0.5
        assert m["corr_stego"] > 0.999
        assert 6.5 <= m["entropy_stego"] <= 7.9

    def test_compute_all_metrics_without_enc_time(self):
        s = np.zeros((16, 16), np.uint8)
        e = np.full((16, 16), 200, np.uint8)
        c = np.full((16, 16, 3), 100, np.uint8)
        st = np.full((16, 16, 3), 101, np.uint8)
        m = compute_all_metrics(s, e, c, st)
        assert "enc_time_s" not in m and len(m) == 11


# ---------------------------------------------------------------------------- scripts/
class TestScripts:
    def test_run_single_generates_images_figures_and_csv(self, tmp_path):
        out_dir = tmp_path / "single_out"
        returned = run_single.main(
            ["--secret-size", "156", "156", "--out-dir", str(out_dir), "--quiet"]
        )
        assert returned == out_dir
        expected_files = [
            "cover.png",
            "secret.png",
            "fig4_cover_secret_histograms.png",
            "fig5_comparison_grid.png",
            "single_metrics.csv",
        ]
        for c in ("3des", "aes", "chaotic"):
            expected_files.extend([f"{c}_encrypted.png", f"{c}_stego.png", f"{c}_recovered.png"])
        for fname in expected_files:
            fpath = out_dir / fname
            assert fpath.is_file() and fpath.stat().st_size > 0

        # Verify saved stego PNGs are exact 256x256 and recovered PNGs equal secret.png.
        sec = read_gray(out_dir / "secret.png")
        assert sec.shape == (156, 156)
        for c in ("3des", "aes", "chaotic"):
            assert read_rgb(out_dir / f"{c}_stego.png").shape == (256, 256, 3)
            assert np.array_equal(read_gray(out_dir / f"{c}_recovered.png"), sec)

        df = pd.read_csv(out_dir / "single_metrics.csv")
        assert list(df["cipher"]) == ["3des", "aes", "chaotic"]
        assert df["exact_recovery"].all()

    def test_run_single_synthesizes_missing_secret(self, tmp_path):
        missing_secret = tmp_path / "auto_secret.png"
        out_dir = tmp_path / "out"
        run_single.main(
            ["--secret", str(missing_secret), "--out-dir", str(out_dir), "--quiet"]
        )
        assert missing_secret.is_file()
        assert cv2.imread(str(missing_secret), cv2.IMREAD_GRAYSCALE).shape == (246, 300)

    def test_run_benchmark_smoke_limit(self, tmp_path):
        out_dir = tmp_path / "bench_out"
        detailed_csv, summary_csv = run_benchmark.main(
            [
                "--limit",
                "4",
                "--secret-size",
                "156",
                "156",
                "--vary-key-per-image",
                "--cache-chaotic-mask",
                "--out-dir",
                str(out_dir),
                "--quiet",
            ]
        )
        assert detailed_csv.is_file() and summary_csv.is_file()
        df = pd.read_csv(detailed_csv)
        summary = pd.read_csv(summary_csv)
        assert len(df) == 4 * 3
        assert len(summary) == 3
        assert list(summary["cipher"]) == ["3des", "aes", "chaotic"]
        assert (summary["exact_recovery_rate"] == 1.0).all()
        assert summary["avg_psnr"].between(50.5, 52.0).all()
        assert summary_csv.name == "benchmark_summary_table2.csv"  # spec §3.3.3
        assert detailed_csv.name == "benchmark_results.csv"


# ------------------------------------------------------------------ audit edge cases
class _SlowCipher(BaseCipher):
    """Test double: warmup and encrypt have known, distinct costs."""

    def __init__(self, warmup_s: float, encrypt_s: float) -> None:
        self.warmup_s, self.encrypt_s = warmup_s, encrypt_s

    @property
    def name(self) -> str:
        return "slow"

    def warmup(self) -> None:
        time.sleep(self.warmup_s)

    def encrypt(self, plaintext: bytes) -> bytes:
        time.sleep(self.encrypt_s)
        return bytes(b ^ 0x5A for b in plaintext)

    def decrypt(self, ciphertext: bytes) -> bytes:
        return bytes(b ^ 0x5A for b in ciphertext)


class TestAuditEdgeCases:
    def test_enc_time_excludes_warmup(self):
        _, dt = measure_enc_time(_SlowCipher(0.30, 0.02), b"abc", warmup=True)
        assert 0.015 <= dt < 0.25

    def test_pipeline_enc_time_excludes_embedding(self, monkeypatch):
        import src.pipeline as pipeline_mod

        real_embed = pipeline_mod.embed

        def slow_embed(*args, **kwargs):
            time.sleep(0.30)
            return real_embed(*args, **kwargs)

        monkeypatch.setattr(pipeline_mod, "embed", slow_embed)
        secret = np.random.default_rng(0).integers(0, 256, (16, 16), dtype=np.uint8)
        cover = np.random.default_rng(1).integers(0, 256, (32, 32, 3), dtype=np.uint8)
        res = pipeline_mod.run_pipeline(secret, cover, _SlowCipher(0.0, 0.02))
        assert res.is_exact
        assert 0.015 <= res.enc_time_s < 0.25

    def test_cached_chaotic_mask_is_precomputed_before_timing(self, cfg):
        # BM-10: cache_mask=True must time the XOR only, even without manual priming.
        cipher = create_cipher("chaotic", cfg, cache_chaotic_mask=True)
        pt = b"\x00" * 73800
        _, dt = measure_enc_time(cipher, pt, warmup=True)
        assert cipher._cached is not None and cipher._cached[0] == len(pt)
        ct_again = cipher.encrypt(pt)
        assert ct_again == create_cipher("chaotic", cfg).encrypt(pt)
        assert dt > 0.0

    def test_uncached_chaotic_is_not_cached_by_timing(self, cfg):
        cipher = create_cipher("chaotic", cfg)
        measure_enc_time(cipher, b"\x01" * 1000, warmup=True)
        assert cipher._cached is None

    def test_correlation_rgb_with_one_constant_channel(self):
        rng = np.random.default_rng(5)
        a = rng.integers(0, 256, (20, 20, 3), dtype=np.uint8)
        b = rng.integers(0, 256, (20, 20, 3), dtype=np.uint8)
        a[..., 1] = 77  # zero variance in G -> that channel contributes 0.0
        expected = (
            np.corrcoef(a[..., 0].ravel(), b[..., 0].ravel())[0, 1]
            + 0.0
            + np.corrcoef(a[..., 2].ravel(), b[..., 2].ravel())[0, 1]
        ) / 3
        assert cross_correlation(a, b) == pytest.approx(expected, abs=1e-12)

    def test_correlation_near_constant_large_image_matches_numpy(self):
        a = np.full((512, 512), 250, dtype=np.uint8)
        b = np.full((512, 512), 3, dtype=np.uint8)
        a[0, 0], a[5, 7], b[0, 0], b[100, 9] = 251, 249, 4, 2
        expected = float(np.corrcoef(a.ravel(), b.ravel())[0, 1])
        assert cross_correlation(a, b) == pytest.approx(expected, abs=1e-12)

    def test_correlation_single_pixel_is_zero(self):
        one = np.array([[7]], dtype=np.uint8)
        assert cross_correlation(one, one) == 0.0

    def test_entropy_pools_all_rgb_channels(self):
        img = np.zeros((1, 2, 3), dtype=np.uint8)
        img[0, 1] = 255  # 3 zeros + 3 x 255 -> exactly 1 bit
        assert shannon_entropy(img) == pytest.approx(1.0)

    def test_scaled_cover_metrics_use_cover_used(self, cfg):
        # BM-07: coins 246x300 forces 257x257; metrics must compare equal-size images.
        res = run_from_config(cfg, "aes")
        assert res.cover_used_rgb.shape == res.stego_rgb.shape == (257, 257, 3)
        assert res.metrics["mse"] == pytest.approx(mse(res.cover_used_rgb, res.stego_rgb))
        assert res.metrics["npcr_stego"] == pytest.approx(npcr(res.cover_used_rgb, res.stego_rgb))
        assert 9.5 < res.metrics["mse"] < 11.5  # 3-LSB regime of BM-01 (~10.5)

    def test_enc_metrics_use_truncated_view_not_padded_ciphertext(self, cfg):
        res = run_from_config(cfg, "3des")
        assert len(res.ciphertext) == 73808 and res.encrypted_view.size == 73800
        assert res.metrics["npcr_enc"] == pytest.approx(npcr(res.secret, res.encrypted_view))
        assert res.metrics["entropy_enc"] == pytest.approx(shannon_entropy(res.encrypted_view))

    def test_summary_aggregation(self):
        df = pd.DataFrame(
            {
                "cipher": ["aes", "aes", "chaotic"],
                "exact_recovery": [True, True, True],
                **{
                    k: [1.0, 3.0, 5.0]
                    for k in (
                        "mse", "psnr", "ssim", "enc_time_s", "npcr_enc", "uaci_enc",
                        "corr_enc", "entropy_stego", "entropy_enc", "npcr_stego",
                        "uaci_stego", "corr_stego",
                    )
                },
            }
        )
        out = run_benchmark.build_summary_dataframe(df, ["3des", "aes", "chaotic"])
        assert list(out["cipher"]) == ["aes", "chaotic"]  # missing cipher skipped
        aes = out.iloc[0]
        assert aes["n_images"] == 2 and aes["avg_mse"] == 2.0 and aes["std_mse"] == 1.0

    @pytest.mark.parametrize(
        "name,expected",
        [("benchmark_results.csv", "benchmark_summary_table2.csv"),
         ("run_a.csv", "run_a_summary_table2.csv")],
    )
    def test_summary_csv_name(self, name, expected):
        assert run_benchmark.summary_csv_name(name) == expected
```

### SOURCES/tests/test_pipeline.py

- **Vị trí:** `SOURCES/tests/test_pipeline.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 210  |  **File 87/88**

```python
"""Phase 3 tests: src/pipeline.py end-to-end (exact recovery, MSE == 0)."""

from __future__ import annotations

import copy

import cv2
import numpy as np
import pytest

from src.config import load_config
from src.crypto import CIPHER_NAMES, ciphertext_to_image_view, create_cipher
from src.pipeline import (
    hide,
    read_gray,
    read_rgb,
    reveal,
    run_from_config,
    run_pipeline,
    save_stego_png,
)
from src.stego.lsb import extract


@pytest.fixture(scope="module")
def cfg():
    return load_config()


@pytest.fixture(scope="module")
def secret(cfg) -> np.ndarray:
    return read_gray(cfg["secret"]["path"])


@pytest.fixture(scope="module")
def cover(cfg) -> np.ndarray:
    return read_rgb(cfg["paths"]["sample_dir"] / "cover.jpg", size=tuple(cfg["stego"]["cover_size"]))


def _mse(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.mean((a.astype(np.float64) - b.astype(np.float64)) ** 2))


# ------------------------------------------------------------------------ sample data
def test_sample_images(secret, cover):
    assert secret.shape == (246, 300) and secret.dtype == np.uint8  # BM-01
    assert cover.shape == (256, 256, 3) and cover.dtype == np.uint8


# ------------------------------------------------------------------------- end-to-end
@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_end_to_end_coins_via_png(cfg, secret, cover, name, tmp_path):
    cipher = create_cipher(name, cfg)
    res = run_pipeline(secret, cover, cipher, stego_path=tmp_path / f"stego_{name}.png")
    assert res.stego_path.is_file()
    assert res.is_exact and _mse(secret, res.recovered) == 0.0
    # 246x300 (+ padding) exceeds 3-LSB capacity of 256x256 -> scaled to 257x257 (BM-07)
    assert res.embed.was_scaled_up and res.embed.num_lsb == 3
    assert res.stego_rgb.shape == res.cover_used_rgb.shape == (257, 257, 3)
    assert np.array_equal(res.stego_rgb, res.embed.stego_rgb)  # PNG is lossless
    assert res.encrypted_view.shape == secret.shape
    expected_metric_keys = {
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
    }
    assert set(res.metrics) == expected_metric_keys
    assert res.enc_time_s == res.metrics["enc_time_s"] > 0.0


def test_compute_metrics_can_be_disabled(cfg, secret, cover):
    res = run_pipeline(secret, cover, create_cipher("aes", cfg), compute_metrics=False)
    assert res.is_exact
    assert res.metrics == {}
    assert res.enc_time_s > 0.0


@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_end_to_end_table2_size_uses_one_lsb(cfg, secret, cover, name, tmp_path):
    small = cv2.resize(secret, (156, 156), interpolation=cv2.INTER_AREA)
    res = run_pipeline(small, cover, create_cipher(name, cfg), stego_path=tmp_path / "s.png")
    assert res.is_exact and _mse(small, res.recovered) == 0.0
    assert res.embed.num_lsb == 1 and not res.embed.was_scaled_up
    assert res.cover_used_rgb.shape == cover.shape


@pytest.mark.parametrize("name", CIPHER_NAMES)
@pytest.mark.parametrize("fill", [0, 255])
def test_constant_secret_roundtrip(cfg, cover, name, fill):
    flat = np.full((64, 80), fill, dtype=np.uint8)  # BM-05: all-black / all-white edge cases
    res = run_pipeline(flat, cover, create_cipher(name, cfg))
    assert res.is_exact


@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_blind_reveal_from_file_with_fresh_cipher(cfg, secret, cover, name, tmp_path):
    _, emb = hide(secret, cover, create_cipher(name, cfg))
    path = save_stego_png(tmp_path / "only_this_file.png", emb.stego_rgb)
    recovered = reveal(read_rgb(path), create_cipher(name, cfg))  # receiver side
    assert np.array_equal(recovered, secret)


@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_ciphertext_fully_embedded(cfg, secret, cover, name):
    ct, emb = hide(secret, cover, create_cipher(name, cfg))
    extracted, shape, _ = extract(emb.stego_rgb)
    assert extracted == ct and shape == secret.shape
    assert emb.ciphertext_len == len(ct)
    assert np.array_equal(ciphertext_to_image_view(ct, shape).reshape(-1), np.frombuffer(ct[: shape[0] * shape[1]], np.uint8))


def test_wrong_key_does_not_recover(cfg, secret, cover):
    _, emb = hide(secret, cover, create_cipher("aes", cfg))
    try:
        assert not np.array_equal(reveal(emb.stego_rgb, create_cipher("aes", cfg, seed_offset=1)), secret)
    except ValueError:
        pass  # wrong key usually breaks PKCS#7 padding

    _, emb = hide(secret, cover, create_cipher("chaotic", cfg))
    wrong = reveal(emb.stego_rgb, create_cipher("chaotic", cfg, seed_offset=1))
    assert not np.array_equal(wrong, secret)


def test_jpeg_compression_destroys_payload(cfg, secret, cover):
    _, emb = hide(secret, cover, create_cipher("aes", cfg))
    ok, buf = cv2.imencode(".jpg", cv2.cvtColor(emb.stego_rgb, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
    jpeg = cv2.cvtColor(cv2.imdecode(buf, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
    with pytest.raises(ValueError):
        reveal(jpeg, create_cipher("aes", cfg))


def test_reveal_plain_cover_fails(cfg, cover):
    with pytest.raises(ValueError):
        reveal(cover, create_cipher("aes", cfg))


# ------------------------------------------------------------------------------- I/O
@pytest.mark.parametrize("name", ["stego.jpg", "stego.jpeg", "stego.JPG", "stego.bmp", "stego"])
def test_save_rejects_non_png(tmp_path, name):
    with pytest.raises(ValueError):
        save_stego_png(tmp_path / name, np.zeros((8, 8, 3), np.uint8))
    assert not (tmp_path / name).exists()


def test_save_accepts_uppercase_png_and_creates_dirs(tmp_path):
    img = np.random.default_rng(0).integers(0, 256, (9, 11, 3), dtype=np.uint8)
    path = save_stego_png(tmp_path / "a" / "b" / "STEGO.PNG", img)
    assert np.array_equal(read_rgb(path), img)


def test_save_rejects_bad_array(tmp_path):
    with pytest.raises(ValueError):
        save_stego_png(tmp_path / "x.png", np.zeros((8, 8), np.uint8))


def test_rgb_bgr_boundary(tmp_path):
    img = np.zeros((2, 2, 3), np.uint8)
    img[..., 0] = 200  # pure red in RGB
    path = save_stego_png(tmp_path / "red.png", img)
    raw_bgr = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_COLOR)
    assert raw_bgr[0, 0].tolist() == [0, 0, 200]
    assert read_rgb(path)[0, 0].tolist() == [200, 0, 0]


def test_unicode_and_space_path(tmp_path):
    img = np.random.default_rng(1).integers(0, 256, (5, 5, 3), dtype=np.uint8)
    path = save_stego_png(tmp_path / "thư mục ảnh" / "giấu tin.png", img)
    assert np.array_equal(read_rgb(path), img)


def test_read_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_rgb(tmp_path / "nope.png")


def test_read_resize(cfg):
    assert read_gray(cfg["secret"]["path"], size=(156, 156)).shape == (156, 156)
    assert read_rgb(cfg["paths"]["sample_dir"] / "cover.jpg", size=(128, 100)).shape == (128, 100, 3)


@pytest.mark.parametrize("bad", [np.zeros((4, 4, 3), np.uint8), np.zeros((4, 4), np.float32)])
def test_hide_rejects_bad_secret(cfg, cover, bad):
    with pytest.raises(ValueError):
        hide(bad, cover, create_cipher("aes", cfg))


# ---------------------------------------------------------------------- from config
@pytest.mark.parametrize("name", CIPHER_NAMES)
def test_run_from_config_defaults(cfg, name, tmp_path):
    res = run_from_config(cfg, name, stego_path=tmp_path / "s.png")
    assert res.is_exact and res.secret.shape == (246, 300)
    assert res.cipher_name == name


def test_run_from_config_secret_resize(cfg, tmp_path):
    cfg2 = copy.deepcopy(cfg)
    cfg2["secret"]["resize"] = [156, 156]
    res = run_from_config(cfg2, "chaotic", cache_chaotic_mask=True)
    assert res.is_exact and res.secret.shape == (156, 156) and res.embed.num_lsb == 1
    res2 = run_from_config(cfg, "aes", secret_size=(100, 120))
    assert res2.is_exact and res2.secret.shape == (100, 120)
```

### SOURCES/tests/test_ui_controller.py

- **Vị trí:** `SOURCES/tests/test_ui_controller.py`  |  **Ngôn ngữ:** python  |  **Dòng:** 650  |  **File 88/88**

```python
"""Phase 6A tests: src/ui resources, controller (key modes, header inspector, tamper lab,
benchmark bundle), worker threading and a CT204App smoke/integration test."""

from __future__ import annotations

import shutil
import sys
import threading
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from src.config import load_config
from src.crypto import create_cipher
from src.pipeline import read_gray, read_rgb
from src.ui import controller as ctl
from src.ui import resources
from src.ui.controller import (
    CIPHER_ORDER,
    KEY_MODE_PAPER,
    KEY_MODE_PASSPHRASE,
    PAPER_TABLE2_REFERENCE,
    TAMPER_MODES,
    build_ui_cipher,
    build_wrong_key_cipher,
    compute_diff_heatmap,
    inspect_stego_header,
    load_benchmark_bundle,
    mutate_passphrase,
    run_compare_workflow,
    run_decrypt_workflow,
    run_encrypt_workflow,
    simulate_tamper,
)

SOURCES = Path(__file__).resolve().parents[1]
SMALL = (64, 80)  # fast secret size for most tests


@pytest.fixture(scope="module")
def cfg():
    return resources.load_ui_config()


@pytest.fixture(scope="module")
def cover(cfg):
    return ctl.load_sample_cover(cfg)


@pytest.fixture(scope="module")
def secret(cfg):
    return ctl.load_sample_secret(cfg)


@pytest.fixture(scope="module")
def small_secret(secret):
    return ctl.resize_secret(secret, SMALL)


@pytest.fixture(scope="module")
def encrypted(cfg, cover, small_secret):
    """One clean encrypt result per cipher in passphrase mode."""
    return {
        name: run_encrypt_workflow(cover, small_secret, cfg, cipher_name=name,
                                   key_mode=KEY_MODE_PASSPHRASE, passphrase="ct204-demo")
        for name in CIPHER_ORDER
    }


# =============================================================== 1. resources.py
class TestResources:
    def test_dev_mode_root_is_sources(self):
        assert resources.is_frozen() is False
        root = resources.get_resource_root()
        assert root == SOURCES
        assert (root / "configs" / "default.yaml").is_file()

    def test_dev_export_dir_not_created(self):
        export = resources.get_default_export_dir()
        assert export == SOURCES / "results" / "ui_exports"

    def test_load_ui_config_matches_core_loader(self, cfg):
        core = load_config()
        assert cfg["paths"] == core["paths"]
        assert cfg["secret"]["path"] == core["secret"]["path"]
        assert cfg["crypto"] == core["crypto"]

    def test_missing_config(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            resources.load_ui_config(tmp_path / "nope.yaml")

    def test_frozen_mode_uses_meipass(self, monkeypatch, tmp_path):
        bundle = tmp_path / "_MEI12345"
        (bundle / "configs").mkdir(parents=True)
        shutil.copy(SOURCES / "configs" / "default.yaml", bundle / "configs" / "default.yaml")
        (bundle / "data" / "sample").mkdir(parents=True)
        shutil.copy(SOURCES / "data" / "sample" / "cover.jpg", bundle / "data" / "sample")
        exe = tmp_path / "dist" / "CT204_CryptoStego.exe"
        monkeypatch.setattr(sys, "frozen", True, raising=False)
        monkeypatch.setattr(sys, "_MEIPASS", str(bundle), raising=False)
        monkeypatch.setattr(sys, "executable", str(exe))

        assert resources.is_frozen() is True
        assert resources.get_resource_root() == bundle.resolve()
        assert resources.get_default_export_dir() == exe.resolve().parent / "exports"
        cfg = resources.load_ui_config()
        assert cfg["paths"]["sample_dir"] == (bundle / "data" / "sample").resolve()
        assert cfg["paths"]["results_dir"] == (bundle / "results").resolve()
        assert cfg["secret"]["path"] == (bundle / "data" / "sample" / "secret.png").resolve()
        # sample cover read through the bundle; missing secret falls back to in-RAM coins
        assert ctl.load_sample_cover(cfg).shape == (256, 256, 3)
        assert ctl.load_sample_secret(cfg).shape == (246, 300)
        assert not (bundle / "data" / "sample" / "secret.png").exists()  # nothing written

    def test_frozen_requires_meipass(self, monkeypatch):
        monkeypatch.setattr(sys, "frozen", True, raising=False)
        monkeypatch.delattr(sys, "_MEIPASS", raising=False)
        assert resources.is_frozen() is False


# ======================================================== 2. key modes (build_ui_cipher)
class TestKeyModes:
    @pytest.mark.parametrize("name", CIPHER_ORDER)
    def test_paper_default_matches_create_cipher(self, cfg, name):
        pt = bytes(range(256)) * 40
        ui = build_ui_cipher(name, cfg, key_mode=KEY_MODE_PAPER)
        assert ui.encrypt(pt) == create_cipher(name, cfg).encrypt(pt)

    @pytest.mark.parametrize("name", CIPHER_ORDER)
    def test_passphrase_roundtrip_exact(self, cfg, encrypted, name):
        enc = encrypted[name]
        assert enc.is_exact
        dec = run_decrypt_workflow(enc.stego_rgb, cfg, cipher_name=name,
                                   key_mode=KEY_MODE_PASSPHRASE, passphrase="ct204-demo",
                                   reference_secret_gray=enc.secret_gray)
        assert dec.success and dec.is_exact
        assert dec.recovery_mse == 0.0 and dec.bit_error_rate == 0.0
        assert np.array_equal(dec.recovered, enc.secret_gray)

    @pytest.mark.parametrize("name", CIPHER_ORDER)
    def test_passphrase_differs_from_paper_and_is_deterministic(self, cfg, name):
        pt = b"\x00" * 4096
        a = build_ui_cipher(name, cfg, key_mode=KEY_MODE_PASSPHRASE, passphrase="hello")
        b = build_ui_cipher(name, cfg, key_mode=KEY_MODE_PASSPHRASE, passphrase="hello")
        paper = build_ui_cipher(name, cfg)
        assert a.encrypt(pt) == b.encrypt(pt)
        assert a.encrypt(pt) != paper.encrypt(pt)

    def test_passphrase_domain_separated_per_cipher(self, cfg):
        aes = build_ui_cipher("aes", cfg, key_mode=KEY_MODE_PASSPHRASE, passphrase="same")
        des3 = build_ui_cipher("3des", cfg, key_mode=KEY_MODE_PASSPHRASE, passphrase="same")
        assert aes.key != des3.key[:16]

    def test_chaotic_passphrase_parameters(self, cfg):
        c = build_ui_cipher("chaotic", cfg, key_mode=KEY_MODE_PASSPHRASE, passphrase="pw",
                            cache_chaotic_mask=True)
        assert 0.1 <= c.x0 < 0.9 and c.r == 3.999 and 0 <= c.ecc_seed <= 0x7FFFFFFF
        assert c.cache_mask is True

    def test_3des_passphrase_skips_degenerate_keys(self, cfg, monkeypatch):
        real = ctl.derive_bytes
        degenerate = b"ABCDEFGH" * 2 + b"12345678"
        monkeypatch.setattr(ctl, "derive_bytes", lambda seed, n, label: degenerate
                            if label == "ui:3des:key:0" else real(seed, n, label))
        c = build_ui_cipher("3des", cfg, key_mode=KEY_MODE_PASSPHRASE, passphrase="pw")
        assert c.decrypt(c.encrypt(b"abc")) == b"abc"

    @pytest.mark.parametrize("bad", [None, "", "   "])
    def test_empty_passphrase_rejected(self, cfg, bad):
        with pytest.raises(ValueError, match="trống"):
            build_ui_cipher("aes", cfg, key_mode=KEY_MODE_PASSPHRASE, passphrase=bad)

    def test_invalid_mode_and_cipher(self, cfg):
        with pytest.raises(ValueError):
            build_ui_cipher("aes", cfg, key_mode="bogus")
        with pytest.raises(ValueError):
            build_ui_cipher("rsa", cfg)

    def test_mutate_passphrase_changes_one_char(self):
        for p in ("ct204-demo", "a", "Z9", "mật khẩu"):
            m = mutate_passphrase(p)
            assert len(m) == len(p) and m != p
            assert sum(x != y for x, y in zip(m, p)) == 1

    @pytest.mark.parametrize("name", CIPHER_ORDER)
    def test_one_char_wrong_passphrase_fails(self, cfg, encrypted, name):
        enc = encrypted[name]
        dec = run_decrypt_workflow(enc.stego_rgb, cfg, cipher_name=name,
                                   key_mode=KEY_MODE_PASSPHRASE,
                                   passphrase=mutate_passphrase("ct204-demo"),
                                   reference_secret_gray=enc.secret_gray)
        assert dec.is_exact is False
        assert (not dec.success) or dec.recovery_mse > 1000
        assert dec.recovery_mse is not None and dec.recovery_mse > 1000
        if name in ("3des", "aes") and not dec.success:
            assert dec.stage == "decrypt" and "PKCS#7" in dec.message
            assert dec.raw_corrupted_preview is not None
            assert dec.raw_corrupted_preview.shape == SMALL
            assert dec.raw_corrupted_preview.dtype == np.uint8

    @pytest.mark.parametrize("name", CIPHER_ORDER)
    @pytest.mark.parametrize("mode", [KEY_MODE_PAPER, KEY_MODE_PASSPHRASE])
    def test_wrong_key_cipher_helper(self, cfg, cover, small_secret, name, mode):
        pw = "ct204-demo" if mode == KEY_MODE_PASSPHRASE else None
        enc = run_encrypt_workflow(cover, small_secret, cfg, cipher_name=name, key_mode=mode,
                                   passphrase=pw)
        wrong, desc = build_wrong_key_cipher(name, cfg, key_mode=mode, passphrase=pw)
        assert desc
        dec = run_decrypt_workflow(enc.stego_rgb, cfg, cipher=wrong, key_mode=mode,
                                   reference_secret_gray=enc.secret_gray, key_description=desc)
        assert dec.is_exact is False and dec.key_description == desc
        assert dec.display_image is not None and dec.display_image.shape == SMALL

    def test_cli_results_single_decrypt_bit_exact(self, cfg):
        """paper_default must open the PNGs produced by scripts/run_single.py (MSE == 0)."""
        single = Path(cfg["paths"]["results_dir"]) / "single"
        if not (single / "secret.png").is_file():
            pytest.skip("results/single not generated")
        reference = read_gray(single / "secret.png")
        for name in CIPHER_ORDER:
            stego = read_rgb(single / f"{name}_stego.png")
            dec = run_decrypt_workflow(stego, cfg, cipher_name=name, key_mode=KEY_MODE_PAPER,
                                       reference_secret_gray=reference)
            assert dec.success and dec.is_exact, name


# ================================================================ encrypt workflow
class TestEncryptWorkflow:
    def test_scaled_coins_case(self, cfg, cover, secret):
        res = run_encrypt_workflow(cover, secret, cfg, cipher_name="aes")
        assert res.was_scaled_up and res.num_lsb == 3
        assert res.cover_used_rgb.shape == res.stego_rgb.shape == (257, 257, 3)
        assert res.diff_heatmap.shape == res.stego_rgb.shape
        assert res.is_exact and set(res.metrics) >= {"mse", "psnr", "ssim", "npcr_enc", "entropy_stego"}

    def test_table2_size_and_cover_normalisation(self, cfg, cover, secret):
        big_cover = np.repeat(np.repeat(cover, 2, axis=0), 2, axis=1)  # 512×512
        res = run_encrypt_workflow(big_cover, secret, cfg, cipher_name="chaotic",
                                   cache_chaotic_mask=True, secret_size=(156, 156))
        assert res.cover_input_shape == (512, 512, 3)
        assert res.cover_used_rgb.shape == (256, 256, 3) and res.num_lsb == 1
        assert 0.45 < res.metrics["mse"] < 0.55

    def test_no_normalisation_keeps_cover(self, cfg, cover, small_secret):
        odd = cover[:200, :230]
        res = run_encrypt_workflow(odd, small_secret, cfg, normalize=False)
        assert res.cover_used_rgb.shape == (200, 230, 3)

    def test_diff_heatmap(self):
        a = np.zeros((4, 4, 3), np.uint8)
        b = a.copy()
        b[0, 0, 0], b[1, 1, 1], b[2, 2, 2] = 1, 3, 9
        h = compute_diff_heatmap(a, b, gain=50)
        assert h.dtype == np.uint8 and h[0, 0, 0] == 50 and h[1, 1, 1] == 150 and h[2, 2, 2] == 255
        assert compute_diff_heatmap(b, a)[0, 0, 0] == 50  # symmetric, no uint8 underflow
        with pytest.raises(ValueError):
            compute_diff_heatmap(a, b[:3])


# ========================================================= 3. header inspector & tamper
class TestHeaderAndTamper:
    @pytest.mark.parametrize("name", CIPHER_ORDER)
    def test_clean_header_valid(self, encrypted, name):
        enc = encrypted[name]
        info = inspect_stego_header(enc.stego_rgb)
        assert info.is_valid and info.error_message is None and info.crc_ok
        assert info.magic_raw == b"HCST" and info.magic_text == "HCST" and info.version == 1
        assert info.num_lsb == enc.num_lsb and info.secret_shape == SMALL
        assert info.ciphertext_len == enc.ciphertext_len
        assert "HỢP LỆ" in info.status_text

    def test_random_image_invalid_magic(self):
        img = np.random.default_rng(1).integers(0, 256, (64, 64, 3), dtype=np.uint8)
        info = inspect_stego_header(img)
        assert info.is_valid is False and "Magic" in info.error_message
        assert info.secret_shape is None and "LỖI" in info.status_text

    @pytest.mark.parametrize("img", [np.zeros((5, 5, 3), np.uint8), np.zeros((64, 64, 3), np.float32)])
    def test_small_or_wrong_dtype_never_raises(self, img):
        assert inspect_stego_header(img).is_valid is False

    def test_capacity_overflow_reported(self, encrypted):
        cropped = encrypted["aes"].stego_rgb[:2]  # header intact, payload cut off
        info = inspect_stego_header(cropped)
        assert info.is_valid is False and "sức chứa" in info.error_message

    def test_flip_header_bit_crc(self, encrypted):
        tampered, note = simulate_tamper(encrypted["aes"].stego_rgb, "flip_header_bit")
        info = inspect_stego_header(tampered)
        assert info.is_valid is False and "CRC" in info.error_message
        assert info.magic_raw == b"HCST"  # magic untouched, only the CRC catches it
        assert info.crc_expected != info.crc_actual and "CRC" in note
        diff = np.flatnonzero(tampered.reshape(-1) != encrypted["aes"].stego_rgb.reshape(-1))
        assert diff.tolist() == [ctl.HEADER_TAMPER_BIT]

    @pytest.mark.parametrize("name", CIPHER_ORDER)
    def test_jpeg_q95_breaks_decryption(self, cfg, encrypted, name):
        tampered, note = simulate_tamper(encrypted[name].stego_rgb, "jpeg_q95")
        assert "JPEG" in note
        dec = run_decrypt_workflow(tampered, cfg, cipher_name=name, key_mode=KEY_MODE_PASSPHRASE,
                                   passphrase="ct204-demo")
        assert dec.success is False and dec.stage in ("header", "extract")

    @pytest.mark.parametrize("name", CIPHER_ORDER)
    @pytest.mark.parametrize("mode", ["flip_payload_bits", "gaussian_noise"])
    def test_payload_and_noise_detected(self, cfg, encrypted, name, mode):
        enc = encrypted[name]
        tampered, _ = simulate_tamper(enc.stego_rgb, mode)
        dec = run_decrypt_workflow(tampered, cfg, cipher_name=name, key_mode=KEY_MODE_PASSPHRASE,
                                   passphrase="ct204-demo", reference_secret_gray=enc.secret_gray)
        assert (not dec.success) or dec.is_exact is False
        if mode == "flip_payload_bits":
            assert inspect_stego_header(tampered).is_valid  # header passes, payload is wrong

    def test_flip_payload_fraction(self, encrypted):
        enc = encrypted["chaotic"]
        tampered, _ = simulate_tamper(enc.stego_rgb, "flip_payload_bits")
        diff = (tampered ^ enc.stego_rgb).reshape(-1)
        assert not diff[: ctl.HEADER_BITS].any() and set(np.unique(diff)) <= {0, 1}
        n_used = -(-8 * enc.ciphertext_len // enc.num_lsb)
        assert int(diff.sum()) == max(1, round(n_used * 0.01))

    @pytest.mark.parametrize("mode", list(TAMPER_MODES))
    def test_tamper_is_copy_and_deterministic(self, encrypted, mode):
        stego = encrypted["aes"].stego_rgb
        before = stego.copy()
        a, _ = simulate_tamper(stego, mode)
        b, _ = simulate_tamper(stego, mode)
        assert np.array_equal(stego, before) and not np.shares_memory(a, stego)
        assert np.array_equal(a, b) and a.shape == stego.shape and a.dtype == np.uint8
        assert not np.array_equal(a, stego)

    def test_unknown_tamper_mode(self, encrypted):
        with pytest.raises(ValueError):
            simulate_tamper(encrypted["aes"].stego_rgb, "laser")
        assert ctl.simulate_attack is simulate_tamper

    def test_decrypt_reference_shape_mismatch(self, cfg, encrypted):
        enc = encrypted["aes"]
        dec = run_decrypt_workflow(enc.stego_rgb, cfg, cipher_name="aes",
                                   key_mode=KEY_MODE_PASSPHRASE, passphrase="ct204-demo",
                                   reference_secret_gray=np.zeros((10, 10), np.uint8))
        assert dec.success and dec.is_exact is None and "reference_shape_mismatch" in dec.extra


# ======================================================== compare + export
class TestCompare:
    def test_compare_three_ciphers(self, cfg, cover, secret, tmp_path):
        res = run_compare_workflow(cover, secret, cfg, secret_size=(156, 156))
        assert list(res.results) == list(CIPHER_ORDER)
        assert list(res.table.columns) == list(ctl.COMPARE_COLUMNS)
        assert (res.table["Khôi phục (MSE=0)"] == "✅").all()
        assert res.table["num_lsb"].tolist() == [1, 1, 1]
        assert res.table["Tăng tốc so với 3DES (×)"].iloc[0] == pytest.approx(1.0)
        paths = ctl.export_compare_bundle(res, tmp_path / "export")
        names = {p.name for p in paths}
        assert {"fig4_cover_secret_histograms.png", "fig5_comparison_grid.png",
                "compare_metrics.csv", "aes_stego.png", "chaotic_recovered.png"} <= names
        assert all(p.is_file() and p.stat().st_size > 0 for p in paths)
        df = pd.read_csv(tmp_path / "export" / "compare_metrics.csv")
        assert df["exact_recovery"].all() and len(df) == 3


# =============================================================== 4. benchmark bundle
class TestBenchmarkBundle:
    @pytest.fixture(scope="class")
    def bundle(self):
        summary = SOURCES / "results" / ctl.SUMMARY_CSV
        if not summary.is_file():
            pytest.skip("results/benchmark_summary_table2.csv not generated")
        return load_benchmark_bundle()

    def test_summary_rows_match_paper_keys(self, bundle):
        assert bundle.ciphers == list(CIPHER_ORDER)
        assert set(bundle.ciphers) == set(PAPER_TABLE2_REFERENCE)
        for ref in PAPER_TABLE2_REFERENCE.values():
            assert {k for k, _ in ctl.TABLE2_METRICS} == set(ref)

    def test_comparison_table(self, bundle):
        comp = bundle.comparison_table()
        assert len(comp) == 3 * len(ctl.TABLE2_METRICS)
        aes_psnr = comp[(comp.cipher == "aes") & (comp.metric == "psnr")].iloc[0]
        assert aes_psnr.paper == PAPER_TABLE2_REFERENCE["aes"]["psnr"]
        assert aes_psnr.delta == pytest.approx(aes_psnr.ours - aes_psnr.paper)
        assert abs(aes_psnr.delta) < 0.5

    def test_overview_and_filters(self, bundle):
        ov = bundle.overview()
        if bundle.details is None:
            pytest.skip("details CSV absent")
        assert ov["n_runs"] == len(bundle.details) and ov["exact_rate"] == 1.0
        berry_test = bundle.filter_details("test", "berry")
        assert set(berry_test["split"]) == {"test"} and set(berry_test["class_name"]) == {"berry"}
        ours = bundle.ours(berry_test)
        assert set(ours) == set(CIPHER_ORDER)

    def test_summary_only_bundle(self, tmp_path):
        src = SOURCES / "results" / ctl.SUMMARY_CSV
        if not src.is_file():
            pytest.skip("summary CSV absent")
        shutil.copy(src, tmp_path / ctl.SUMMARY_CSV)
        b = load_benchmark_bundle(tmp_path)
        assert b.details is None and b.details_path is None
        assert b.filter_details("train").empty
        assert b.overview()["n_images"] > 0 and len(b.comparison_table()) == 27

    def test_errors(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            load_benchmark_bundle(tmp_path)
        pd.DataFrame({"x": [1]}).to_csv(tmp_path / ctl.SUMMARY_CSV, index=False)
        with pytest.raises(ValueError, match="cipher"):
            load_benchmark_bundle(tmp_path)


# ====================================================== matplotlib usage rule (spec §4.1)
def test_ui_package_never_uses_pyplot():
    """Spec §4.1: no pyplot import and no backend switching anywhere in src/ui (AST check)."""
    import ast

    for path in (SOURCES / "src" / "ui").rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                assert all("pyplot" not in a.name for a in node.names), path
            elif isinstance(node, ast.ImportFrom):
                assert "pyplot" not in (node.module or ""), path
                assert all(a.name != "pyplot" for a in node.names), path
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                is_use = (node.func.attr == "use" and isinstance(node.func.value, ast.Name)
                          and node.func.value.id == "matplotlib")
                assert not is_use, path


# ============================================================ worker + Tk smoke tests
_SHARED_TK: list = []


def _shared_tk():
    """One Tk interpreter for the whole session.

    Creating/destroying several ``tk.Tk()`` in one process is unreliable on Windows
    (intermittent "Can't find a usable init.tcl"), so every window under test is a
    ``Toplevel`` of this single root. Skips only when no display is available.
    """
    tk = pytest.importorskip("tkinter")
    if not _SHARED_TK:
        try:
            root = tk.Tk()
        except tk.TclError as exc:  # headless Linux without a display
            pytest.skip(f"Tk not available: {exc}")
        root.withdraw()
        _SHARED_TK.append(root)
    return _SHARED_TK[0]


def _tk_root():
    import tkinter as tk

    top = tk.Toplevel(_shared_tk())
    top.withdraw()
    return top


def _pump(root, runner, timeout: float = 60.0) -> None:
    deadline = time.monotonic() + timeout
    root.update()
    while runner.busy:
        if time.monotonic() > deadline:
            raise TimeoutError("background task did not finish")
        root.update()
        time.sleep(0.01)
    root.update()


class TestWorker:
    def test_callbacks_run_on_main_thread(self):
        from src.ui.worker import TaskRunner

        root = _tk_root()
        try:
            busy_log: list[bool] = []
            runner = TaskRunner(root, on_busy_change=busy_log.append)
            seen: dict[str, object] = {}

            def work(x):
                seen["worker_thread"] = threading.current_thread()
                return x * 2

            def done(value):
                seen["value"] = value
                seen["callback_thread"] = threading.current_thread()

            def failed(exc, tb):
                seen["error"] = (type(exc).__name__, "boom" in tb)

            def boom():
                raise RuntimeError("boom")

            runner.submit(work, 21, on_success=done)
            runner.submit(boom, on_error=failed)
            _pump(root, runner)
            assert seen["value"] == 42
            assert seen["callback_thread"] is threading.main_thread()
            assert seen["worker_thread"] is not threading.main_thread()
            assert seen["error"] == ("RuntimeError", True)
            assert busy_log == [True, False] and runner.busy is False
            runner.shutdown()
            with pytest.raises(RuntimeError):
                runner.submit(work, 1)
        finally:
            root.destroy()

    def test_shutdown_suppresses_late_callbacks(self):
        from src.ui.worker import TaskRunner

        root = _tk_root()
        try:
            runner = TaskRunner(root, poll_ms=200)
            called: list[int] = []
            gate = threading.Event()

            def slow_work():
                gate.wait(timeout=2.0)
                return 99

            thread = runner.submit(slow_work, on_success=called.append)
            runner.shutdown()
            gate.set()
            thread.join(timeout=2.0)
            runner._poll()  # even if a scheduled poll fires around shutdown, callbacks stay silent
            assert called == []
        finally:
            root.destroy()


class TestAppSmoke:
    def test_create_and_destroy(self, cfg):
        from src.ui.app_window import CT204App, WINDOW_TITLE

        root = _tk_root()
        try:
            app = CT204App(root, cfg, quiet_dialogs=True)
            root.update_idletasks()
            assert root.title() == WINDOW_TITLE
            assert len(app.notebook.tabs()) == 4
            assert app.tab_encrypt.cover_rgb is not None and app.tab_encrypt.secret_gray is not None
            assert "Sẵn sàng" in app.status_label.cget("text")
        finally:
            root.destroy()

    def test_end_to_end_through_widgets(self, cfg, tmp_path):
        """Drive the real tabs: encrypt (passphrase) → Tab 2 decrypt → tamper → reset →
        wrong key → compare → benchmark dashboard."""
        from src.ui.app_window import CT204App

        root = _tk_root()
        try:
            app = CT204App(root, cfg, quiet_dialogs=True)
            enc = app.tab_encrypt
            enc.key_selector.set_cipher("aes")
            enc.key_selector.set_key(KEY_MODE_PASSPHRASE, "")
            enc.run()  # empty passphrase -> friendly error, nothing submitted
            assert app.last_dialog and app.last_dialog[0] == "error" and not app.runner.busy

            enc.key_selector.set_key(KEY_MODE_PASSPHRASE, "ct204-demo")
            enc.size_var.set("Chuẩn Bảng 2 1-LSB (Resize 156×156)")
            enc.run()
            _pump(root, app.runner)
            assert enc.result is not None and enc.result.is_exact and enc.result.num_lsb == 1
            assert str(enc.save_btn.cget("state")) == "normal"
            enc.stego_view_var.set("diff")
            enc._refresh_stego_card()
            assert enc.card_stego.array is enc.result.diff_heatmap
            assert any("MSE = 0" in v for v in enc.kpis.values())

            enc.send_to_decrypt()
            dec = app.tab_decrypt
            assert app.notebook.select() == str(dec)
            assert dec.reference_secret is not None and dec.key_selector.cipher_name == "aes"
            assert dec.header_labels["status"].cget("text").startswith("HỢP LỆ")
            dec.decrypt()
            _pump(root, app.runner)
            assert dec.last_result.success and dec.last_result.is_exact
            assert dec.banner.tone == "ok"

            dec.apply_tamper("flip_header_bit")
            _pump(root, app.runner)
            assert dec.banner.tone == "bad" and dec.last_result.stage == "header"
            assert dec.header_labels["status"].cget("text").startswith("LỖI")
            dec.reset_stego()
            assert np.array_equal(dec.current_stego, dec.original_stego)

            dec.try_wrong_key()
            _pump(root, app.runner)
            assert dec.last_result.is_exact is False and dec.banner.tone == "bad"
            assert dec.card_recovered.array is not None  # noisy preview shown

            dec.apply_tamper("jpeg_q95")
            _pump(root, app.runner)
            assert dec.last_result.success is False

            # Pressing "Wrong Key" directly after a destructive tamper (without manual reset)
            # must auto-restore the clean stego so the demo shows the wrong-key failure, not JPEG/CRC.
            dec.try_wrong_key()
            _pump(root, app.runner)
            assert dec.header_labels["status"].cget("text").startswith("HỢP LỆ")
            assert dec.last_result.stage == "decrypt" and dec.banner.tone == "bad"
            assert dec.card_recovered.array is not None

            # Attaching/clearing reference secret after decryption immediately refreshes MSE/BER.
            saved_ref = dec.reference_secret
            dec.load_stego(enc.result.stego_rgb, "no-ref-yet", reference=None)
            dec.decrypt()
            _pump(root, app.runner)
            assert dec.last_result.success and dec.last_result.is_exact is None
            dec.set_reference_secret(saved_ref)
            assert dec.last_result.is_exact is True and dec.last_result.recovery_mse == 0.0
            assert "KHÔI PHỤC HOÀN HẢO" in dec.banner.cget("text")

            cmp_tab = app.tab_compare
            cmp_tab.preset_var.set("156×156 — Bảng 2 (1-LSB)")
            cmp_tab.run()
            _pump(root, app.runner)
            assert cmp_tab.result is not None and len(cmp_tab.table.rows()) == 3
            cmp_tab.view_var.set("speed")
            cmp_tab.redraw()

            # Export bundle on the background worker while TkAgg is active on the main thread.
            export_dir = tmp_path / "ui_export_worker"
            app.runner.submit(ctl.export_compare_bundle, cmp_tab.result, export_dir,
                              on_success=cmp_tab._exported, on_error=cmp_tab._export_failed)
            _pump(root, app.runner)
            assert (export_dir / "fig5_comparison_grid.png").is_file()

            bench = app.tab_benchmark
            app.select_tab("benchmark")  # triggers lazy CSV loading on the worker
            _pump(root, app.runner, timeout=120)
            if bench.bundle is not None:
                assert len(bench.table.rows()) == len(ctl.TABLE2_METRICS)
                for chart in ("Phân bố PSNR / SSIM / Entropy Stego theo 5 lớp ảnh",
                              "Phân bố thời gian mã hóa EncTime (µs) của 3 thuật toán"):
                    bench.chart_var.set(chart)
                    bench.class_var.set("bird")
                    bench.refresh()
                root.update()
        finally:
            app.close()
```

---
*Hết export.*
