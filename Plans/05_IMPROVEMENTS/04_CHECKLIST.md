# 04 – Checklist tiến độ cải tiến

Đánh dấu `[x]` khi xong và ghi **ngày (YYYY-MM-DD)** cùng **commit** ở cuối dòng hoặc ở bảng tổng.
Mã yêu cầu (R…) tham chiếu tới [01](./01_SPEC_COMPRESSION.md) / [02](./02_SPEC_LSB_MATCHING.md); mã test (R-…) tham chiếu tới [05](./05_TEST_RULES.md).

## Bảng tổng

| Giai đoạn | Trạng thái | Bắt đầu | Xong | Commit |
|---|---|---|---|---|
| I0 Mốc so sánh | ✅ Xong (rerun rút gọn; bản đầy đủ dời sang sau I4) | 2026-12-03 | 2026-12-03 | `f666b9e` |
| I1 Nén (C1) | ✅ Xong | 2026-12-03 | 2026-12-03 | `f666b9e` |
| I2 LSB matching (C2) | ✅ Xong | 2026-12-03 | 2026-12-03 | `f2ab82e` |
| I3 Script đánh giá | ✅ Xong (thêm `--stride`, `run_baseline_subset.py`) | 2026-12-03 | 2026-12-03 | `f2ab82e` |
| I4 UI | ✅ Xong (thử tay R-INT-4 chờ người dùng xác nhận) | 2026-12-03 | 2026-12-03 | `f2ab82e` |
| I5 Phân tích + báo cáo | ✅ Xong (số liệu tại `f2ab82e`; notebook/báo cáo/README chưa commit) | 2026-12-03 | 2026-12-03 | |
| I6 Đóng gói + nghiệm thu | ✅ Xong (biên bản ĐẠT; R-INT-4 SKIP chờ thử tay) | 2026-12-03 | 2026-12-03 | |

Ký hiệu trạng thái: ⬜ chưa làm · 🟨 đang làm · ✅ xong · ⛔ bị chặn (ghi lý do vào "Vấn đề mở").

---

## I0 – Mốc so sánh
- [x] Thêm `~$*` vào `Project/.gitignore` và gỡ các tệp `~$*` đã lỡ track khỏi git; `git status` sạch.
- [x] Gắn tag `v1.0-baseline` (tại `dd8cdfd`).
- [x] Viết `scripts/make_manifest.py` (kèm `tests/test_make_manifest.py`). — 2026-12-03
- [x] Chạy lại baseline vào `results/baseline_rerun/` kèm manifest: bản rút gọn `--limit 200`; bản đầy đủ 8.000 ảnh dời sang sau I4 (xem Ghi chú). — 2026-12-03
- [x] **Nghiệm thu:** chỉ số tất định trùng CSV chính thức (R-REG-2): 600/600 dòng, sai lệch 0. — 2026-12-03

## I1 – Nén không mất dữ liệu
- [x] Đăng ký marker `slow` trong `SOURCES/pytest.ini`; viết `configs/improvements.yaml` và `src/improvements/config_ext.py` (tương thích `sys._MEIPASS` và trả về mặc định khi `path=None` mà thiếu tệp).
- [x] `compress_secret`/`decompress_secret`: zlib, lzma, png (R1.2, R1.3). — 2026-12-03
- [x] Giới hạn đầu ra chống bom giải nén; với png kiểm tra chữ ký, `IHDR` `(W, H)` (lưu ý thứ tự ngược `(H, W)`), `bit_depth == 8`, `color_type == 0` trước khi `imdecode` (01 §7).
- [x] `encode_payload`/`decode_payload`: raw fallback và tự nhận biết theo độ dài (R1.4, R1.6).
- [x] `CompressingCipher` (Decorator, có `.inner`), tên `"<cipher>+<codec>"`.
- [x] `pipeline_ext`: `hide_ext`, `reveal_ext`, `run_pipeline_ext`, `PipelineExtResult` (tạo `encrypted_view` kích thước `(ceil(ct_len / W), W)` khi `ct_len < H·W`, không dùng vùng đệm `0` cho `entropy_enc` hay Histogram).
- [x] Đo `compress_time_s`, `enc_time_s`, `total_time_s` (01 §5).
- [x] Chỉ số `enc_overlap_n`, `npcr_ps`, `uaci_ps` tại `(H // 2, W // 2)`, entropy trên toàn bản mã (01 §6).
- [x] `tests/test_compression.py`, `tests/test_pipeline_ext.py`.
- [x] **Nghiệm thu:** R-COMP-1…8 và R-REG-1 pass; 347 test cũ vẫn pass. — 2026-12-03

## I2 – LSB matching / OPAP
- [x] `apply_matching`: ±1 cho k = 1, xử lý `R_H` trước rồi tới `R_P` theo đúng thứ tự `rng` (02 §3.1–3.2).
- [x] OPAP cho k = 2, 3, hòa thì chọn ngẫu nhiên theo rng; giữ đúng bất biến miền trong `≤ 2^(k−1)` và biên `0`/`255` `≤ |s − c|` (02 §3.2).
- [x] Xử lý biên 0/255 (không wrap-around).
- [x] `embed_ext(mode=…)`, `change_rate` (định nghĩa duy nhất trong `lsb_matching.py`, `pipeline_ext` dùng lại).
- [x] `steganalysis.py`: `pov_chi_square_pvalue`, `chi2_flagged`.
- [x] `run_experiments.py` import hàm χ² từ mô-đun mới; con số 99,84% không đổi (tính lại trên 8.000 ảnh: 99,8375% / nền ảnh phủ 4,575%, trùng tuyệt đối `experiments.json`).
- [x] Nối `stego_mode`/`rng` vào `pipeline_ext` (`rng`: Generator / seed int / `None` → `stego_ext.matching_seed`); thêm `chi2_p`, `chi2_flagged`, `chi2_p_cover`.
- [x] `tests/test_lsb_matching.py` (kèm test AST không vòng lặp), `tests/test_steganalysis.py`.
- [x] **Nghiệm thu:** R-LSBM-1…7 và R-STEG-1…3 pass. — 2026-12-03

## I3 – Script đánh giá
- [x] `scripts/run_improvements_single.py` (ma trận codec × mode × cipher, xuất ảnh, histogram, CSV).
- [x] `scripts/run_improvements_benchmark.py` với đủ CLI (03 §I3).
- [x] `--secret-mode dataset`.
- [x] Đủ cột CSV mới; bảng tóm tắt theo `(cipher, codec, stego_mode)`.
- [x] Ghi manifest mỗi lần chạy.
- [x] Đo thời gian bằng `--limit 50` để ước lượng lượt A–D: ghi số phút vào "Ghi chú".
- [x] **Nghiệm thu:** R-INT-2 pass (và R-INT-1). — 2026-12-03

## I4 – Giao diện
- [x] `run_encrypt_workflow`: tham số `compression`, `stego_mode` (dùng `inner_cipher` gốc); mặc định đi đường cũ (`run_pipeline`), ngược lại `run_pipeline_ext` với mức nén từ `improvements.yaml` và `rng = default_rng(stego_ext.matching_seed)`. — 2026-12-03
- [x] `EncryptWorkflowResult`: `codec`, `compressed`, `compress_ratio`, `raw_len`, `bpp`, `change_rate`, `chi2_p`, `ciphertext_1d` (bí danh `ciphertext_bytes_1d`); Histogram bản mã ở Tab 1, Tab 3 (`draw_figure5`) và `export_compare_bundle` vẽ trên đúng `ct_len` byte. — 2026-12-03
- [x] `run_decrypt_workflow`: `decode_payload`, `stage="decompress"` kèm thông báo tiếng Việt nêu rõ khả năng sai khóa (Chaotic) / sửa payload; `raw_corrupted_preview=None` khi `len(source) < H·W`; `extra["was_compressed"]`, `extra["codec"]`. — 2026-12-03
- [x] Tab 1: mục "4. Cải tiến" có ô nén + codec, combobox kiểu nhúng; KPI `raw_len → ct_len (×tỷ lệ)`, `num_lsb`, phóng ảnh phủ, change rate, χ² p. Giá trị mặc định đọc từ `improvements.yaml`. — 2026-12-03
- [x] Tab 2: dòng "Phát hiện nén: Có (codec) / Không"; không thêm ô chọn. — 2026-12-03
- [x] Tab 3 và Tab 4: Tab 3 chọn codec/kiểu nhúng, bảng có thêm cột "Nén", "Kiểu nhúng", `ct_len`, change rate, χ² p. Tab 4 có nút nạp `results/improvements/` và bộ lọc `codec`/`stego_mode` (tắt khi mở CSV gốc). `BenchmarkBundle` lọc cả `summary` và `details` theo đúng một `(codec, stego_mode)` trước `ours()`, `comparison_table()`, `overview()`. — 2026-12-03
- [x] Mở rộng `tests/test_ui_controller.py`: thêm 72 test (R-UI-1…7, so sánh/histogram, widget đầu–cuối). — 2026-12-03
- [x] Cập nhật `README.md`, `SOURCES/README.md`, `CLAUDE.md` (cấu hình + CLI Phase 7); `packaging/ct204_app.spec` kèm `configs/improvements.yaml` (+ CSV cải tiến nếu có). — 2026-12-03
- [x] **Nghiệm thu (tự động):** R-UI-1…7 pass; `app.py --smoke` thoát mã 0 (R-INT-3). Test widget tự động mô phỏng luồng Tab 1 (png + matching) → lưu PNG → Tab 2 mở PNG, không tích gì → khớp 100%, hiện "Phát hiện nén: Có (png)". — 2026-12-03
- [ ] Thử tay R-INT-4 trên giao diện thật (người dùng).

## I5 – Phân tích và tài liệu
- [x] Thêm `--stride K` vào `run_improvements_benchmark.py` và tạo `scripts/run_baseline_subset.py` (chạy lại `run_pipeline` lõi trên cùng tập con), kèm test. — 2026-12-03
- [x] Giai đoạn sàng lọc trên **1.000 ảnh phân tầng (`--stride 8`)**, chạy tại commit sạch `f2ab82e`, có CSV và manifest:
  - đối chứng `results/baseline_rerun/`;
  - lượt A `improvements_*`, lượt B `runB_matching_2x2_*`, lượt C `runC_dataset_secret_*`;
  - lượt D `single/`. — 2026-12-03
- [x] Giai đoạn đối đầu toàn phần: `png + matching` × 3 cipher trên **đủ 8.000 ảnh** (`full8000_png_matching_*`, 24.000 lượt), so với CSV chính thức `none + replacement`. — 2026-12-03
- [x] `notebooks/improvements_analysis.ipynb` (32 ô, đã thực thi sẵn), gồm:
  - nghiệm thu R-REG-2 / R-ACC;
  - chọn mẫu phân tầng;
  - trước/sau trên coins;
  - lượt A, B, C;
  - đối đầu 8.000 ảnh;
  - `compress_time_s` so với `enc_time_s`.

  Notebook cũ `visualize_results.ipynb` không đổi. — 2026-12-03
- [x] Mục 3.9 "Cải tiến đề xuất và đánh giá thực nghiệm" (`chapters/chuong3_caitien.tex`); hình sinh bằng `tools/make_improvement_figures.py`, kèm số liệu ở `tools/out/improvements.json`. Đã cập nhật Kết luận, Hạn chế (phạm vi 1.000 ảnh) và Hướng phát triển. XeLaTeX → BibTeX → XeLaTeX ×2 (biên dịch trong bản sao): 0 lỗi, 0 overfull, 0 tham chiếu thiếu. — 2026-12-03
- [x] Cập nhật `README.md`, `SOURCES/README.md` (bảng sàng lọc N = 1.000 ảnh phân tầng `--stride 8` và đối đầu 8.000 ảnh, lệnh chạy từng lượt) và `CLAUDE.md`. — 2026-12-03
- [x] **Nghiệm thu:** R-ACC-1…5 PASS (xem biên bản `test_reports/2026-12-03.md`). — 2026-12-03

## I6 – Đóng gói và nghiệm thu
- [x] Cập nhật `packaging/ct204_app.spec` (kèm `improvements.yaml`, và `results/improvements/improvements_{summary_table2,results}.csv` nếu đã có). Chưa build. — 2026-12-03
- [x] Thêm `results/improvements/full8000_png_matching_summary_table2.csv` vào `optional_files` của spec. — 2026-12-03
- [x] Build `.exe` (`pyinstaller packaging\ct204_app.spec --noconfirm --clean`, ≈ 3 phút, 434 MB). `dist\CT204_CryptoStego\CT204_CryptoStego.exe --smoke` thoát mã 0 (R-INT-5). — 2026-12-03
- [x] Điền biên bản nghiệm thu (05 §9): [`test_reports/2026-12-03.md`](./test_reports/2026-12-03.md). — 2026-12-03
- [x] **Nghiệm thu:** không còn mục FAIL; chỉ R-INT-4 SKIP, chờ thử tay. — 2026-12-03

---

## Quyết định đã chốt

| # | Quyết định | Lý do | Tài liệu |
|---|---|---|---|
| D1 | Nén **trước** mã hóa, chỉ dùng codec không mất dữ liệu | Bản mã không nén được; giữ MSE = 0 | 01 §2 |
| D2 | Không đổi header; tự nhận biết theo `len == H·W` | Tương thích ngược, không sửa lõi | 01 §3.2 |
| D3 | Matching là hậu xử lý sau `lsb.embed` | `extract` giữ nguyên, không sửa lõi | 02 §2 |
| D4 | k ≥ 2 dùng OPAP | ±1 không xác định rõ cho nhiều bit | 02 §3.2 |
| D5 | Tham số mới ở `configs/improvements.yaml` | Không sửa `default.yaml` của Phase 1 | 01 §4.3 |
| D6 | Mặc định tắt cả C1 và C2 | Giữ tái hiện Bảng 2 | README |
| D7 | Lượt B (phát hiện) chỉ chạy với AES | Tầng giấu tin không phụ thuộc cipher | 03 §I3 |

## Vấn đề mở

| # | Vấn đề | Người xử lý | Trạng thái |
|---|---|---|---|
| Q1 | Có muốn thêm codec WebP lossless không (cv2 hỗ trợ khi quality > 100)? | Chủ dự án | Mở |
| Q2 | Có muốn đệm độ dài bản mã để che rò rỉ (01 §7) không, hay chỉ ghi vào hướng phát triển? | Chủ dự án | Mở |

## Ghi chú
<!-- Ghi số đo thời gian, sự cố, thay đổi kế hoạch… kèm ngày. -->

- **2026-12-03 – I0, nghiệm thu R-REG-2 (bản rút gọn): ĐẠT.** `run_benchmark --limit 200 --secret-size 156 156 --cache-chaotic-mask --out-dir results/baseline_rerun` (≈ 1 phút 20 giây). 600 dòng khớp 600 dòng đầu của `results/benchmark_results.csv` ở mọi cột tất định (sai lệch 0); tóm tắt khớp bảng tính lại trên cùng 600 dòng (sai lệch ≤ 3e-14). Báo cáo: `SOURCES/results/baseline_rerun/compare_vs_official.md`; manifest: `SOURCES/results/baseline_rerun/benchmark_manifest.json` (thư mục `results/` không vào git).
- **Thay đổi kế hoạch (2026-12-03):** ~~lần chạy lại baseline đầy đủ 8.000 ảnh hoãn tới ngay trước I3~~ → **đã thay bằng quyết định bên dưới (dời sang sau I4)**. Lần chạy đầy đủ đầu tiên đã bị dừng vì hai tiến trình benchmark chạy trùng nhau, tranh CPU và ghi đè cùng thư mục.
- **EncTime bản rút gọn chưa dùng làm mốc:** lần chạy lại chậm hơn CSV chính thức khoảng 2 lần (3DES 2,64e-3 so với 1,32e-3 s; AES 2,15e-4 so với 1,20e-4 s; Chaotic 7,81e-5 so với 3,79e-5 s), do điều kiện máy khác. Mốc EncTime lấy từ lần chạy đầy đủ sau I4.
- **2026-12-03 – I1, nghiệm thu: ĐẠT.** `pytest -q -m "not slow"`: 546 passed (347 test cũ + 110 `test_compression.py` + 87 `test_pipeline_ext.py` + 2 `test_make_manifest.py`), 18 skipped, ≈ 2 phút 17 giây (máy đang chạy song song benchmark). 18 skip là các tổ hợp `stego_mode="matching"` của R-COMP-2; chúng tự bật khi I2 thêm `"matching"` vào `SUPPORTED_STEGO_MODES`. `git diff --stat v1.0-baseline` trên các tệp lõi Phase 1–4: rỗng (R-REG-3, có test tự động). R-REG-2 có test `slow` (`--limit 200`).
- **Số đo I1 (coins 246×300, ảnh phủ 256×256, AES):** không nén 73.808 B → 3 LSB, phải phóng ảnh phủ lên 257×257; zlib 60.192 B (tỷ lệ 1,23), lzma 50.537 B (1,46), png 47.698 B (1,55). Có nén thì **không phải phóng** ảnh phủ; riêng png còn giảm xuống 2 LSB.
- **Đảo bit blob (I1):** mọi phép cắt blob đều bị bắt. Vài bit đảo không bị phát hiện (bit đệm cuối luồng deflate, CRC của chunk IEND trong PNG) nhưng vẫn cho đúng dữ liệu gốc. Test khẳng định không bao giờ trả về ảnh sai.
- **Môi trường (2026-12-03):** Python gốc của `.venv` (pyenv-win 3.12.8) không còn trên máy. `SOURCES/.venv/pyvenv.cfg` đã được trỏ sang CPython 3.12.8 do uv quản lý (`%APPDATA%/uv/python/cpython-3.12.8-windows-x86_64-none`); bản gốc lưu ở `pyvenv.cfg.bak-pyenv`.
- **Quyết định kế hoạch mới (2026-12-03, thay ghi chú "hoãn tới ngay trước I3"):** toàn bộ các lượt chạy 8.000 ảnh (`baseline_rerun` đầy đủ + lượt A, B, C) được **gom lại chạy một lần duy nhất SAU KHI xong I4 (UI) và commit sạch mã nguồn**, chạy một mình trên máy để EncTime so được công bằng. Ở I2–I3 chỉ chạy `run_improvements_single` (1 cặp ảnh) và `run_improvements_benchmark --limit 50` vào thư mục tạm ngoài git.
- **2026-12-03 – I2, nghiệm thu: ĐẠT.** R-LSBM-1…7: `tests/test_lsb_matching.py` (57 test, có test AST: `lsb_matching.py` không có vòng lặp Python). R-STEG-1…3: `tests/test_steganalysis.py`. R-STEG-1 so với hàm gốc lấy bằng `git show v1.0-baseline:…/run_experiments.py`, sai số 0. 18 tổ hợp `matching` của R-COMP-2 trong `test_pipeline_ext.py` (trước đây skip) nay chạy và PASS.
- **R-STEG-3 (slow, 50 ảnh Linnaeus đầu, AES, bí mật 156×156, k = 1):** tỷ lệ bị χ² phát hiện: ảnh phủ 2,00%, **replacement 100,00%, matching 18,00%** (ngưỡng tham khảo ≤ 20%: đạt, nhưng sát ngưỡng). Matching vẫn cao hơn nền ảnh phủ: ±1 ở ≈ 50% vị trí làm trơn histogram nên cũng kéo các cặp giá trị lại gần nhau một phần.
- **Lưu ý k ≥ 2 (OPAP), coins 246×300:** χ² p của matching vẫn ≈ 0,81–1,0 (replacement ≈ 1,0), tức OPAP gần như không chống được χ² khi các bit thấp vẫn bị thay thế. Đúng như 02 §3.2 đã cảnh báo; PSNR tăng ≈ 2,2–2,7 dB.
- **2026-12-03 – I3: R-INT-1 ĐẠT.** `run_improvements_single` (coins 246×300, 3 cipher × 4 codec × 2 mode = 24 tổ hợp), 38 giây, mọi tổ hợp `exact_recovery=True`. Không nén: 3 LSB, **phải phóng** ảnh phủ lên 257×257. zlib/lzma: 3 LSB, **không phóng**; png: **2 LSB, không phóng**. Histogram bản mã vẽ từ `res.ciphertext_1d`.
- **2026-12-03 – I3: R-INT-2 ĐẠT.** `run_improvements_benchmark --limit 50 --secret-size 156 156 --cache-chaotic-mask --out-dir <thư mục tạm>`: 1.200 lượt chạy, `exact_recovery` = 100%, CSV đủ các cột của 03 §I3 (thêm `secret_name`), không ô trống; có bảng tóm tắt 24 nhóm `(cipher, codec, stego_mode)` và `improvements_manifest.json`. Kết quả nhanh (50 ảnh, AES): tỷ lệ nén zlib 1,18 / lzma 1,39 / **png 1,50** → codec tốt nhất cho lượt B, C là **png**. χ² phát hiện (none/png × replacement/matching) = 100% / 44% / 18% / 16%. Lượt C (dataset, png): tỷ lệ nén trung vị 1,47 (1,20–2,72).
- **Ước lượng thời gian cho đợt chạy đầy đủ 8.000 ảnh** (đo bằng `--limit 50`, cùng máy, `--cache-chaotic-mask`):

  | Lượt | Ma trận | s/ảnh phủ | Ước lượng 8.000 ảnh |
  |---|---|---|---|
  | `baseline_rerun` | 3 cipher (lõi) | ≈ 0,26–0,40 | ≈ 35–55 phút |
  | A | 3 cipher × {none, zlib, lzma, png} × replacement | 1,03 | ≈ 2 giờ 17 phút |
  | B | aes × {none, png} × {replacement, matching} | 0,28 | ≈ 37 phút |
  | C | aes × {none, png} × replacement, `--secret-mode dataset` | 0,15 | ≈ 20 phút |
  | D | `run_improvements_single` (coins 246×300) | — | ≈ 40 giây |
  | (tham khảo) | ma trận mặc định đầy đủ 3 × 4 × 2 | 1,90 | ≈ 4 giờ 13 phút |

  Tổng đợt sau I4 (`baseline_rerun` + A + B + C + D) ≈ **3 giờ 50 phút – 4 giờ 10 phút**. lzma preset 9 chiếm phần lớn thời gian nén (≈ 33 ms/lần so với zlib ≈ 1,4 ms, png ≈ 2,4 ms).
- **2026-12-03 – kiểm thử sau I2+I3:** `pytest -q -m "not slow"`: **634 passed, 0 skipped**, 79 giây. `pytest -q -m slow`: 2 passed (R-REG-2, R-STEG-3). `git diff --stat v1.0-baseline` trên các tệp lõi Phase 1–4: rỗng.
- **2026-12-03 – I4, nghiệm thu tự động: ĐẠT.** `pytest -q -m "not slow"`: **706 passed, 0 skipped**, 88 giây (thêm 72 test Phase 7 trong `test_ui_controller.py`). `app.py --smoke`: mã thoát 0. `git diff --stat v1.0-baseline` trên các tệp lõi Phase 1–4: rỗng (0 dòng). AST test: `src/ui/*` không import `matplotlib.pyplot`, không gọi `matplotlib.use`. Mọi thao tác Tk vẫn ở luồng chính: `collect_params` đọc widget, worker chỉ chạy hàm controller.
- **I4 – các điểm đáng chú ý:**
  - **R-UI-4.** AES/3DES sai khóa trên ảnh có nén thường hỏng PKCS#7 ở giai đoạn `decrypt`. Chaotic sai khóa luôn rơi vào giai đoạn `decompress`. Bản rõ dài hơn `H·W` vẫn báo ở giai đoạn `decrypt`, như cũ.
  - **Cột trái Tab 1 ở 133% DPI.** Mục "4. Cải tiến" rộng 273 px (vừa cột 330 px) và cao khoảng 118 px; nhãn số liệu chỉ hiện khi đã có kết quả. Ở thang 133% (1366×768) cột trái Tab 1 (và Tab 2, vốn đã như vậy từ trước I4) cao hơn vùng nhìn thấy nên phải cuộn. Ở thang 100% thì vừa.
- **Quyết định (2026-12-03) – khảo sát I5 trên 1.000 ảnh phân tầng thay cho 8.000 ảnh** (thay quyết định "gom chạy 8.000 ảnh sau I4" ở trên).
  - **Vì sao không dùng `--limit 1000`:** `discover_dataset_images` xếp `train/berry` (1.200 ảnh) đầu tiên, nên `--limit 1000` chỉ lấy toàn ảnh `berry` của `train`.
  - **Cách chọn mẫu:** `--stride 8`, tức `all_entries[::8]`. Kết quả là đúng 1.000 ảnh cân bằng tuyệt đối: 5 lớp × (150 `train` + 50 `test`), tổng 750 `train` + 250 `test`.
  - **Đối chiếu 1–1 với CSV chính thức:** `image_index` giữ chỉ số gốc trong 8.000 ảnh (0, 8, …, 7992), nên mỗi dòng đối chiếu được với `results/benchmark_results.csv`. RNG của matching và `--vary-key-per-image` cũng dùng chỉ số gốc này.
  - **Ảnh bí mật ở `--secret-mode dataset`:** mẫu thứ `pos` lấy ảnh `strided[(pos + 1) % len(strided)]`, nên ảnh bí mật cũng trải đều 5 lớp và cả `train`/`test`. `--limit` (nếu có) áp dụng sau `--stride` và không cắt bớt danh sách nguồn ảnh bí mật.
  - **Đối chứng công bằng:** pipeline cũ (`src.pipeline.run_pipeline` gốc, không qua `pipeline_ext`) chạy lại trên đúng 1.000 ảnh đó, cùng máy, cùng đợt, nên EncTime so được.
  - **Kiểm thử:** `tests/test_improvements_scripts.py` có `--stride 400` trên Linnaeus thật (20 ảnh = 5 lớp × (3 `train` + 1 `test`)); mọi giá trị tất định trùng tuyệt đối với dòng tương ứng của CSV chính thức (sai số ≤ 1e-12).
  - **Lệnh** (chạy trong `SOURCES/`, chạy riêng một mình trên máy; thời gian ước lượng = 1/8 bảng ước lượng ở trên, tổng ≈ 30–35 phút):

    | Lượt | Lệnh | Ước lượng |
    |---|---|---|
    | Đối chứng | `.\.venv\Scripts\python.exe -m scripts.run_baseline_subset --stride 8 --secret-size 156 156 --cache-chaotic-mask` → `results/baseline_subset/` | ≈ 4–7 phút |
    | A | `.\.venv\Scripts\python.exe -m scripts.run_improvements_benchmark --stride 8 --codecs none zlib lzma png --modes replacement --secret-size 156 156 --cache-chaotic-mask --csv-name run_a_results.csv` | ≈ 17 phút |
    | B | `... --stride 8 --ciphers aes --codecs none png --modes replacement matching --secret-size 156 156 --cache-chaotic-mask --csv-name run_b_results.csv` | ≈ 5 phút |
    | C | `... --stride 8 --ciphers aes --codecs none png --modes replacement --secret-mode dataset --secret-size 156 156 --cache-chaotic-mask --csv-name run_c_results.csv` | ≈ 2,5 phút |
    | D | `.\.venv\Scripts\python.exe -m scripts.run_improvements_single` | ≈ 40 giây |
- **2026-12-03 – I5/I6 hoàn tất.** Biên bản đầy đủ ở [`test_reports/2026-12-03.md`](./test_reports/2026-12-03.md).
  - **Tên tệp thực tế** khác bảng lệnh dự kiến ở trên: lượt A ghi tên mặc định `improvements_*`, B là `runB_matching_2x2_*`, C là `runC_dataset_secret_*`; đối chứng ghi vào `results/baseline_rerun/`. Lệnh chính xác nằm trong từng manifest và trong `SOURCES/README.md`.
  - **Bổ sung giai đoạn 2:** `png + matching` × 3 cipher chạy trên đủ 8.000 ảnh (1.481 s). Kết quả: PSNR 51,18 → 52,94 dB (100% cặp ảnh cải thiện), bpp 0,99 → 0,66, χ² 99,84% → 14,65–15,41%. Nén png tốn ≈ 2,1–2,5 ms mỗi ảnh.
  - **Thời gian cùng phiên (1.000 ảnh):** EncTime đối chứng 3DES / AES / Chaotic = 1.610 / 146 / 43 µs; CSV chính thức 8.000 ảnh = 1.303 / 111 / 31 µs.
  - **Quan sát:** lzma (≈ 27 ms) làm EncTime đo ngay sau đó tăng gần gấp đôi với AES và Chaotic.
