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
| `configs/improvements.yaml` | Tham số Phase 7 (mặc định **tắt hết**): `compression` (codec, mức nén), `stego_ext` (`mode`, `matching_seed`), `benchmark_ext` (ma trận chạy). Đọc qua `src.improvements.config_ext.load_improvements_config()` |
| `src/improvements/compression.py` | C1 – nén không mất dữ liệu trước khi mã hóa: blob = `codec_id` (1 byte) + dữ liệu nén (`zlib`, `lzma`, `png`); nén không lợi thì giữ bản thô. `encode_payload` / `decode_payload` (tự nhận biết theo độ dài bản rõ: `== H·W` là thô, `< H·W` là blob nén) |
| `src/improvements/lsb_matching.py` | C2 – LSB matching ±1 (k = 1) và OPAP (k = 2, 3), là bước hậu xử lý trên `EmbedResult`; trích xuất không đổi |
| `src/improvements/steganalysis.py` | Kiểm định χ² cặp giá trị (PoV): `pov_chi_square_pvalue`, `chi2_flagged` (p > 0,95) |
| `src/improvements/pipeline_ext.py` | `run_pipeline_ext`, `hide_ext`, `reveal_ext`: nén → mã hóa → nhúng (replacement/matching) → trích → giải mã → giải nén, kèm chỉ số mới (`compress_ratio`, `bpp`, `change_rate`, `chi2_p`, `npcr_ps`/`uaci_ps`…) |
| `scripts/run_single.py` | Chạy một cặp ảnh qua 3 thuật toán, xuất ảnh và histogram (Hình 4–5 của bài báo) |
| `scripts/run_benchmark.py` | Chạy hàng loạt trên Linnaeus 5, xuất CSV (Bảng 2 của bài báo) |
| `scripts/run_improvements_single.py`, `scripts/run_improvements_benchmark.py` | Phase 7: ma trận thuật toán × codec × kiểu nhúng trên một cặp ảnh / trên Linnaeus 5 |
| `scripts/make_manifest.py` | Ghi manifest JSON tái lập (commit git, lệnh, cấu hình + SHA-256, phiên bản thư viện, CPU/OS) |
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

### Cải tiến Phase 7 (nén C1 + LSB matching C2)

Chi tiết thiết kế ở [`Plans/05_IMPROVEMENTS/`](../Plans/05_IMPROVEMENTS/README.md). Các tính năng mới đều **tắt mặc định**: không bật gì thì bản mã và ảnh stego trùng từng bit với bản phục dựng. Ảnh stego cũ vẫn giải được, vì header 16 byte không đổi và việc giải nén được tự nhận biết theo độ dài bản rõ.

**Một cặp ảnh** (ghi vào `results/improvements/single/`: ảnh, lưới histogram theo codec, `improvements_single.csv` và manifest):

```powershell
.\.venv\Scripts\python.exe -m scripts.run_improvements_single
```

**Benchmark Linnaeus 5** (ghi vào `results/improvements/`):

```powershell
.\.venv\Scripts\python.exe -m scripts.run_improvements_benchmark --secret-size 156 156 --cache-chaotic-mask
```

| Tùy chọn | Ý nghĩa |
|---|---|
| `--ciphers ...` | Thuật toán (mặc định `benchmark.ciphers` trong `default.yaml`) |
| `--codecs none zlib lzma png` | Codec nén; `none` là không nén (mặc định `benchmark_ext.codecs`) |
| `--modes replacement matching` | Kiểu nhúng (mặc định `benchmark_ext.modes`) |
| `--stride K` | Chỉ lấy mỗi ảnh thứ K (`all_entries[::K]`, trước `--limit`); `--stride 8` cho đúng 1.000 ảnh phân tầng (5 lớp × (150 `train` + 50 `test`)). `image_index` giữ chỉ số gốc trong 8.000 ảnh |
| `--secret-mode fixed\|dataset` | `fixed`: một ảnh bí mật cho mọi ảnh phủ; `dataset`: ảnh bí mật của ảnh phủ *i* là ảnh Linnaeus thứ `(i + 1) mod N` (cần `--secret-size`) |
| `--improvements-config PATH` | Tệp YAML khác thay cho `configs/improvements.yaml` |
| `--data-dir`, `--secret`, `--secret-size`, `--limit`, `--vary-key-per-image`, `--cache-chaotic-mask`, `--out-dir`, `--csv-name`, `--config`, `--quiet` | Như `run_benchmark` |

Chương trình xuất ba tệp:
- `improvements_results.csv`: các cột của `benchmark_results.csv` cộng thêm `codec, compressed, stego_mode, raw_len, blob_len, ct_len, compress_ratio, bpp, change_rate, compress_time_s, total_time_s, enc_overlap_n, npcr_ps, uaci_ps, chi2_p, chi2_flagged, chi2_p_cover, secret_name`;
- `improvements_summary_table2.csv`: trung bình theo `(cipher, codec, stego_mode)`;
- `improvements_manifest.json`: manifest tái lập của lượt chạy.

**Đối chứng pipeline gốc trên cùng tập con** (gọi `src.pipeline.run_pipeline` lõi, cùng cột với `benchmark_results.csv`, ghi vào `results/baseline_subset/` kèm `benchmark_manifest.json`):

```powershell
.\.venv\Scripts\python.exe -m scripts.run_baseline_subset --stride 8 --secret-size 156 156 --cache-chaotic-mask
```

**Manifest cho một lượt chạy bất kỳ** (mọi thứ sau `--` là tham số của lệnh được ghi lại):

```powershell
.\.venv\Scripts\python.exe -m scripts.make_manifest --out results/baseline_rerun/benchmark_manifest.json -- --secret-size 156 156 --cache-chaotic-mask
```

### Khảo sát cải tiến (I5)

Các lệnh dưới đây là đúng các lệnh đã chạy, được ghi lại trong manifest của từng lượt (commit `f2ab82e`). Chạy chúng trong `SOURCES/`.

| Lượt | Lệnh | Đầu ra |
|---|---|---|
| Đối chứng (1.000 ảnh) | `.\.venv\Scripts\python.exe -m scripts.run_baseline_subset --stride 8 --secret-size 156 156 --cache-chaotic-mask --out-dir results/baseline_rerun` | `results/baseline_rerun/` |
| A – 4 codec (1.000 ảnh) | `... -m scripts.run_improvements_benchmark --stride 8 --secret-size 156 156 --modes replacement --cache-chaotic-mask --out-dir results/improvements` | `improvements_*` |
| B – 2×2 (1.000 ảnh) | `... -m scripts.run_improvements_benchmark --stride 8 --ciphers aes --codecs none png --modes replacement matching --secret-size 156 156 --out-dir results/improvements --csv-name runB_matching_2x2_results.csv` | `runB_matching_2x2_*` |
| C – bí mật tự nhiên (1.000 ảnh) | `... -m scripts.run_improvements_benchmark --stride 8 --ciphers aes --codecs none png --modes replacement --secret-mode dataset --secret-size 156 156 --out-dir results/improvements --csv-name runC_dataset_secret_results.csv` | `runC_dataset_secret_*` |
| D – `coins` 246×300 | `... -m scripts.run_improvements_single` | `single/` |
| Toàn phần (8.000 ảnh) | `... -m scripts.run_improvements_benchmark --ciphers 3des aes chaotic --codecs png --modes matching --secret-size 156 156 --cache-chaotic-mask --out-dir results/improvements --csv-name full8000_png_matching_results.csv` | `full8000_png_matching_*` |

Notebook [`notebooks/improvements_analysis.ipynb`](notebooks/improvements_analysis.ipynb) đã được thực thi sẵn. Nó chỉ đọc các CSV và manifest trên, và gồm:

- nghiệm thu R-REG-2 và R-ACC-1..5;
- cách chọn mẫu phân tầng;
- bảng trước/sau trên `coins`;
- so sánh 4 codec, phân bố tỷ lệ nén trên ảnh tự nhiên và bảng 2×2 χ²;
- đối đầu 8.000 ảnh;
- tách `compress_time_s` khỏi `enc_time_s`.

Khảo sát gồm hai giai đoạn, cùng commit sạch `f2ab82e`, có manifest SHA-256 cho mọi CSV:

1. **Sàng lọc trên N = 1.000 ảnh phân tầng `--stride 8`** (5 lớp × (150 `train` + 50 `test`), ảnh bí mật 156×156). Đối chứng là pipeline gốc chạy lại trên đúng 1.000 ảnh đó (`results/baseline_rerun/`); 3.000 dòng của nó trùng tuyệt đối các dòng `image_index % 8 == 0` của CSV chính thức 8.000 ảnh.
2. **Đối đầu toàn phần trên đủ 8.000 ảnh** (24.000 lượt mỗi bên): cấu hình được chọn `png + matching` so với pipeline bài báo `none + replacement`.

Toàn bộ 45.024 lượt chạy đều khôi phục chính xác 100%.

**Sàng lọc 4 codec trên 1.000 ảnh phân tầng** (AES-128, nhúng replacement, k = 1):

| Cấu hình | ct_len (B) | Tỷ lệ nén | bpp | PSNR (dB) | Bị PoV χ² phát hiện |
|---|---|---|---|---|---|
| Pipeline gốc / `none` | 24.352 | 1,000 | 0,991 | 51,18 | 99,7% |
| `zlib` | 20.640 | 1,180 | 0,840 | 51,90 | 69,8% |
| `lzma` | 17.520 | 1,390 | 0,713 | 52,61 | 52,4% |
| `png` | 16.224 | 1,500 | 0,660 | 52,94 | 47,2% |

Bảng 2×2 trên cùng 1.000 ảnh (AES):

| | `replacement` | `matching` |
|---|---|---|
| `none` | 99,7% | 16,3% |
| `png` | 47,2% | 16,8% |

Ô là tỷ lệ bị PoV χ² phát hiện; ảnh phủ sạch là 5,2%. Ở k = 1, `matching` giữ nguyên MSE và PSNR (ΔPSNR = 0).

Trên 1.000 ảnh bí mật tự nhiên (`--secret-mode dataset`), tỷ lệ nén `png` có trung vị 1,53 và dao động 1,15–5,42.

**Đối đầu toàn phần trên 8.000 ảnh** (gốc `none + replacement` → cải tiến `png + matching`):

| Chỉ số | 3DES | AES-128 | Chaotic |
|---|---|---|---|
| Tải nhúng (bpp) | 0,991 → 0,660 | 0,991 → 0,660 | 0,990 → 0,660 |
| MSE | 0,4956 → 0,3304 | 0,4958 → 0,3304 | 0,4954 → 0,3303 |
| PSNR (dB) | 51,18 → 52,94 | 51,18 → 52,94 | 51,18 → 52,94 |
| SSIM | 0,99686 → 0,99785 | 0,99686 → 0,99785 | 0,99686 → 0,99785 |
| Bị PoV χ² phát hiện | 99,7%¹ → 14,95% | 99,84% → 15,41% | 99,7%¹ → 14,65% |
| EncTime + nén png (µs) | 1.303 → 1.259 + 2.476 | 111 → 112 + 2.128 | 31 → 35 + 2.128 |

¹ Lấy từ lượt sàng lọc 1.000 ảnh. Tỷ lệ 99,84% của AES đo trên 8.000 ảnh. Ảnh phủ sạch bị báo nhầm 4,58%.

- **PSNR:** 100% cặp ảnh đều cải thiện, mức tăng +1,70 đến +1,82 dB.
- **Ảnh `coins` 246×300:** cải tiến giảm từ 3-LSB và phóng ảnh phủ 257×257 xuống 2-LSB, giữ nguyên 256×256, PSNR tăng +8,53 dB (37,95 → 46,48 dB với AES).
- **Đánh đổi:**
  - độ dài bản mã rò rỉ độ phức tạp của ảnh;
  - một lỗi bit làm hỏng toàn bộ phần giải nén;
  - checksum của codec không phải xác thực;
  - nén tốn ≈ 2,1–2,5 ms mỗi ảnh;
  - vượt qua χ² không có nghĩa là an toàn trước RS hay SPAM/SRM.
- **Phạm vi:** ma trận codec × kiểu nhúng chỉ khảo sát trên 1.000 ảnh. Riêng `png + matching` được chạy đủ 8.000 ảnh.

### Ứng dụng desktop

```powershell
.\.venv\Scripts\python.exe app.py
```
```powershell
.\.venv\Scripts\python.exe app.py --smoke
```

`--smoke` dựng đủ 4 tab rồi tự thoát, dùng để kiểm tra khởi động.

Các tùy chọn Phase 7 trong giao diện (mặc định lấy từ `configs/improvements.yaml`, tức đúng như bài báo):
- **Tab 1**: mục "4. Cải tiến" có ô *Nén lossless trước mã hóa* kèm codec (`zlib`, `lzma`, `png`) và kiểu nhúng (*LSB replacement* / *LSB matching ±1*). Sau khi chạy, tab hiện `raw_len → ct_len (×tỷ lệ)`, số LSB, có phóng ảnh phủ hay không, change rate và χ² p. Histogram bản mã vẽ trên đúng `ct_len` byte.
- **Tab 2**: không có ô chọn nào. Dòng *Phát hiện nén: Có (codec) / Không* cho biết kết quả tự nhận biết. Nếu giải nén lỗi (thường do sai khóa với Chaotic hoặc payload bị sửa), kết quả báo ở giai đoạn `decompress`.
- **Tab 3**: chọn codec và kiểu nhúng áp dụng cho cả 3 thuật toán; bảng có thêm cột *Nén*, *Kiểu nhúng*, `ct_len`, change rate, χ² p.
- **Tab 4**: nút *Nạp CSV cải tiến* đọc `results/improvements/`. Bộ lọc *Codec* / *Kiểu nhúng* chọn đúng một cấu hình để tính bảng và biểu đồ; với CSV gốc, hai bộ lọc này bị tắt.

### Đóng gói `.exe`

```powershell
.\.venv\Scripts\python.exe -m pip install pyinstaller
```
```powershell
.\.venv\Scripts\pyinstaller.exe packaging\ct204_app.spec
```

Kết quả nằm ở `dist/CT204_CryptoStego/CT204_CryptoStego.exe`. Bản đóng gói có kèm cấu hình (`default.yaml`, `improvements.yaml`), ảnh mẫu và CSV kết quả (gồm cả `improvements_{summary_table2,results}.csv` và `full8000_png_matching_summary_table2.csv` trong `results/improvements/` nếu đã chạy benchmark), nhưng không kèm 8.000 ảnh Linnaeus 5. Cache Numba được đặt trong thư mục tạm của hệ điều hành.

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
| `tests/test_ui_controller.py` | Controller của UI: chế độ khóa, Tamper Lab, so sánh, dashboard; Phase 7 R-UI-1…7 và luồng widget Tab 1 → PNG → Tab 2 |
| `tests/test_compression.py`, `tests/test_pipeline_ext.py` | Phase 7 – nén C1 và pipeline mở rộng (R-COMP, R-REG) |
| `tests/test_lsb_matching.py`, `tests/test_steganalysis.py` | Phase 7 – LSB matching / OPAP (R-LSBM) và χ² (R-STEG) |
| `tests/test_improvements_scripts.py`, `tests/test_make_manifest.py` | Phase 7 – script benchmark cải tiến (bộ dữ liệu giả lập nhỏ) và manifest |

Tổng cộng có 712 bài kiểm thử. Bộ nhanh (`-m "not slow"`, 710 bài) chạy mất khoảng 1,5 phút; 2 bài `slow` cần bộ Linnaeus 5:

```powershell
.\.venv\Scripts\pytest.exe -q -m "not slow"
```
```powershell
.\.venv\Scripts\pytest.exe -q -m slow
```

## Lưu ý

- **Không hard-code tham số.** Mọi giá trị đều lấy từ `configs/default.yaml`; tham số cải tiến Phase 7 lấy từ `configs/improvements.yaml`.
- **Phase 7 không sửa mã lõi Phase 1–4** (`src/crypto/`, `src/stego/lsb.py`, `src/pipeline.py`, `src/metrics/`, `scripts/run_single.py`, `scripts/run_benchmark.py`, `configs/default.yaml`). Kiểm tra bằng `git diff --stat v1.0-baseline -- <các tệp lõi>`, kết quả phải rỗng.
- **Khóa sinh tất định từ `crypto.key_seed`** nên các lần chạy cho kết quả lặp lại được. Khóa không bao giờ được lưu trong ảnh stego.
- **Đo EncTime chỉ tính `cipher.encrypt`**, dùng `time.perf_counter()`. Thuật toán Chaotic được chạy khởi động một lần trước để loại thời gian biên dịch JIT.
- **Bỏ qua khi commit:** `data/linnaeus5/` và các kết quả chạy tùy ý được bỏ qua qua `SOURCES/.gitignore`. Chỉ hai CSV chính thức và `results/single/` được commit.
