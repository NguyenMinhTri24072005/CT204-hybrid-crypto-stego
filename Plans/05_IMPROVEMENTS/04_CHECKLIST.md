# 04 – Checklist tiến độ cải tiến

Đánh dấu `[x]` khi xong và ghi **ngày (YYYY-MM-DD)** cùng **commit** ở cuối dòng hoặc ở bảng tổng.
Mã yêu cầu (R…) tham chiếu tới [01](./01_SPEC_COMPRESSION.md) / [02](./02_SPEC_LSB_MATCHING.md); mã test (R-…) tham chiếu tới [05](./05_TEST_RULES.md).

## Bảng tổng

| Giai đoạn | Trạng thái | Bắt đầu | Xong | Commit |
|---|---|---|---|---|
| I0 Mốc so sánh | ✅ Xong (rerun rút gọn; bản đầy đủ hoãn tới trước I3) | 2026-12-03 | 2026-12-03 | |
| I1 Nén (C1) | ✅ Xong | 2026-12-03 | 2026-12-03 | |
| I2 LSB matching (C2) | ⬜ Chưa làm | | | |
| I3 Script đánh giá | ⬜ Chưa làm | | | |
| I4 UI | ⬜ Chưa làm | | | |
| I5 Phân tích + báo cáo | ⬜ Chưa làm | | | |
| I6 Đóng gói + nghiệm thu | ⬜ Chưa làm | | | |

Ký hiệu trạng thái: ⬜ chưa làm · 🟨 đang làm · ✅ xong · ⛔ bị chặn (ghi lý do vào "Vấn đề mở").

---

## I0 – Mốc so sánh
- [x] Thêm `~$*` vào `Project/.gitignore` và gỡ các tệp `~$*` đã lỡ track khỏi git; `git status` sạch.
- [x] Gắn tag `v1.0-baseline` (tại `dd8cdfd`).
- [x] Viết `scripts/make_manifest.py` (kèm `tests/test_make_manifest.py`). — 2026-12-03
- [x] Chạy lại baseline vào `results/baseline_rerun/` kèm manifest: bản rút gọn `--limit 200`; bản đầy đủ 8.000 ảnh hoãn tới ngay trước I3 (xem Ghi chú). — 2026-12-03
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
- [ ] `apply_matching`: ±1 cho k = 1, xử lý `R_H` trước rồi tới `R_P` theo đúng thứ tự `rng` (02 §3.1–3.2).
- [ ] OPAP cho k = 2, 3, hòa thì chọn ngẫu nhiên theo rng; giữ đúng bất biến miền trong `≤ 2^(k−1)` và biên `0`/`255` `≤ |s − c|` (02 §3.2).
- [ ] Xử lý biên 0/255 (không wrap-around).
- [ ] `embed_ext(mode=…)`, `change_rate`.
- [ ] `steganalysis.py`: `pov_chi_square_pvalue`, `chi2_flagged`.
- [ ] `run_experiments.py` import hàm χ² từ mô-đun mới; con số 99,84% không đổi.
- [ ] Nối `stego_mode`/`rng` vào `pipeline_ext`.
- [ ] `tests/test_lsb_matching.py`, `tests/test_steganalysis.py`.
- [ ] **Nghiệm thu:** R-LSBM-1…7 và R-STEG-1…3 pass.

## I3 – Script đánh giá
- [ ] `scripts/run_improvements_single.py` (ma trận codec × mode × cipher, xuất ảnh, histogram, CSV).
- [ ] `scripts/run_improvements_benchmark.py` với đủ CLI (03 §I3).
- [ ] `--secret-mode dataset`.
- [ ] Đủ cột CSV mới; bảng tóm tắt theo `(cipher, codec, stego_mode)`.
- [ ] Ghi manifest mỗi lần chạy.
- [ ] Đo thời gian bằng `--limit 50` để ước lượng lượt A–D: ghi số phút vào "Ghi chú".
- [ ] **Nghiệm thu:** R-INT-2 pass.

## I4 – Giao diện
- [ ] `run_encrypt_workflow`: tham số `compression`, `stego_mode` (dùng `inner_cipher` gốc); mặc định đi đường cũ.
- [ ] `EncryptWorkflowResult`: thuộc tính mới + mảng 1D bản mã cho Histogram (không vẽ phần đệm `0`).
- [ ] `run_decrypt_workflow`: `decode_payload`, `stage="decompress"` kèm thông báo tiếng Việt nêu rõ khả năng sai khóa (Chaotic) / sửa payload.
- [ ] Tab 1: ô nén + codec, radio kiểu nhúng, các nhãn số liệu.
- [ ] Tab 2: dòng "Phát hiện nén".
- [ ] Tab 3 và Tab 4: cột/bộ lọc `codec`, `stego_mode`; `BenchmarkBundle` lọc cả `summary` và `details` trước `ours()` / `overview()`.
- [ ] Mở rộng `tests/test_ui_controller.py`.
- [ ] **Nghiệm thu:** R-UI-1…7 pass; `app.py --smoke` OK; thử tay luồng Tab 1 → PNG → Tab 2.

## I5 – Phân tích và tài liệu
- [ ] Chạy đủ lượt A, B, C, D; lưu CSV và manifest.
- [ ] `notebooks/improvements_analysis.ipynb` gồm bảng trước/sau và biểu đồ.
- [ ] Mục "Cải tiến" trong báo cáo LaTeX; biên dịch 0 lỗi.
- [ ] Cập nhật `README.md`, `SOURCES/README.md`, `CLAUDE.md`.
- [ ] **Nghiệm thu:** R-ACC-1…5 đạt hoặc có giải thích.

## I6 – Đóng gói và nghiệm thu
- [ ] Cập nhật `packaging/ct204_app.spec` (kèm `improvements.yaml`).
- [ ] Build `.exe`; chạy `CT204_CryptoStego.exe --smoke`.
- [ ] Điền biên bản nghiệm thu (05 §9).
- [ ] **Nghiệm thu:** không còn mục FAIL.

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
- **Thay đổi kế hoạch (2026-12-03):** lần chạy lại baseline đầy đủ 8.000 ảnh (kèm manifest) **hoãn tới ngay trước I3**, chạy một mình trên máy, liền với benchmark cải tiến để EncTime so được công bằng. Lần chạy đầy đủ đầu tiên đã bị dừng vì hai tiến trình benchmark chạy trùng nhau, tranh CPU và ghi đè cùng thư mục.
- **EncTime bản rút gọn chưa dùng làm mốc:** lần chạy lại chậm hơn CSV chính thức khoảng 2 lần (3DES 2,64e-3 so với 1,32e-3 s; AES 2,15e-4 so với 1,20e-4 s; Chaotic 7,81e-5 so với 3,79e-5 s), do điều kiện máy khác. Mốc EncTime lấy từ lần chạy đầy đủ trước I3.
- **2026-12-03 – I1, nghiệm thu: ĐẠT.** `pytest -q -m "not slow"`: 546 passed (347 test cũ + 110 `test_compression.py` + 87 `test_pipeline_ext.py` + 2 `test_make_manifest.py`), 18 skipped, ≈ 2 phút 17 giây (máy đang chạy song song benchmark). 18 skip là các tổ hợp `stego_mode="matching"` của R-COMP-2; chúng tự bật khi I2 thêm `"matching"` vào `SUPPORTED_STEGO_MODES`. `git diff --stat v1.0-baseline` trên các tệp lõi Phase 1–4: rỗng (R-REG-3, có test tự động). R-REG-2 có test `slow` (`--limit 200`).
- **Số đo I1 (coins 246×300, ảnh phủ 256×256, AES):** không nén 73.808 B → 3 LSB, phải phóng ảnh phủ lên 257×257; zlib 60.192 B (tỷ lệ 1,23), lzma 50.537 B (1,46), png 47.698 B (1,55). Có nén thì **không phải phóng** ảnh phủ; riêng png còn giảm xuống 2 LSB.
- **Đảo bit blob (I1):** mọi phép cắt blob đều bị bắt. Vài bit đảo không bị phát hiện (bit đệm cuối luồng deflate, CRC của chunk IEND trong PNG) nhưng vẫn cho đúng dữ liệu gốc. Test khẳng định không bao giờ trả về ảnh sai.
- **Môi trường (2026-12-03):** Python gốc của `.venv` (pyenv-win 3.12.8) không còn trên máy. `SOURCES/.venv/pyvenv.cfg` đã được trỏ sang CPython 3.12.8 do uv quản lý (`%APPDATA%/uv/python/cpython-3.12.8-windows-x86_64-none`); bản gốc lưu ở `pyvenv.cfg.bak-pyenv`.
