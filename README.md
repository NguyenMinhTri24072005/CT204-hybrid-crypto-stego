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
- **Cải tiến Phase 7 (tùy chọn, mặc định tắt):**
  - C1: nén không mất dữ liệu trước khi mã hóa (`zlib`, `lzma`, `png`), giải nén tự nhận biết;
  - C2: LSB matching ±1 / OPAP thay cho LSB replacement, kèm kiểm định χ²;
  - có trong cả CLI và ứng dụng desktop. Xem [`Plans/05_IMPROVEMENTS/`](Plans/05_IMPROVEMENTS/README.md);
  - trên 8.000 ảnh, `png + matching` tăng PSNR 51,18 → 52,94 dB và giảm tỷ lệ bị χ² phát hiện từ 99,84% xuống ≈ 15% (xem [Kết quả cải tiến](#kết-quả-cải-tiến-phase-7)).
  - Ma trận codec × kiểu nhúng được sàng lọc trên N = 1.000 ảnh phân tầng `--stride 8`.
- **712 bài kiểm thử** pytest (710 bài nhanh + 2 bài `slow` cần bộ dữ liệu).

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
    ├── configs/                 ← default.yaml (tham số phục dựng), improvements.yaml (Phase 7)
    ├── src/                     ← crypto/, stego/, metrics/, pipeline.py, ui/, improvements/
    ├── scripts/                 ← run_single.py, run_benchmark.py, run_improvements_*.py, make_manifest.py
    ├── tests/                   ← 712 bài kiểm thử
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

Benchmark các cải tiến Phase 7 (thuật toán × codec × kiểu nhúng) ghi vào `results/improvements/`:

```powershell
.\.venv\Scripts\python.exe -m scripts.run_improvements_benchmark --secret-size 156 156 --cache-chaotic-mask
```

Bản một cặp ảnh:

```powershell
.\.venv\Scripts\python.exe -m scripts.run_improvements_single
```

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

## Kết quả cải tiến Phase 7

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

Phân tích đầy đủ, gồm bảng và biểu đồ đã thực thi sẵn, nằm trong [`SOURCES/notebooks/improvements_analysis.ipynb`](SOURCES/notebooks/improvements_analysis.ipynb). Lệnh chạy lại từng lượt có trong [SOURCES/README.md](SOURCES/README.md#khảo-sát-cải-tiến-i5).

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

Cải tiến Phase 7 trong ứng dụng:
- Tab 1 bật được nén trước mã hóa (chọn codec) và LSB matching ±1;
- Tab 2 tự nhận biết ảnh có nén (dòng *Phát hiện nén*), không cần tích gì;
- Tab 3 so sánh 3 thuật toán theo cùng cấu hình cải tiến;
- Tab 4 đọc CSV cải tiến và lọc theo codec / kiểu nhúng.

Mặc định mọi cải tiến đều tắt, nên ứng dụng cho kết quả giống hệt bài báo.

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

Các script trong `Reports/My_reports/Latex/tools/` sinh lại toàn bộ hình và số liệu bổ sung của báo cáo từ CSV kết quả. Riêng `make_improvement_figures.py` sinh hình cho mục cải tiến C1 + C2 (mục 3.9).

## Tài liệu liên quan

- [`Docs/145987.md`](Docs/145987.md) – nội dung bài báo gốc dạng markdown.
- [`Plans/README.md`](Plans/README.md) – mục lục đặc tả kỹ thuật, kế hoạch và các quyết định thiết kế.
- [`SOURCES/README.md`](SOURCES/README.md) – chi tiết mã nguồn, cấu hình, CLI và kiểm thử.

## Tham khảo

S. D. Raut, S. P. Ugale, D. M. Chandwadkar, "A Hybrid Crypto-Steganography Framework for Secure Image Transfer", *Proceedings of ICITSC 2025*, vol. 2, pp. 175–182, SCITEPRESS.
