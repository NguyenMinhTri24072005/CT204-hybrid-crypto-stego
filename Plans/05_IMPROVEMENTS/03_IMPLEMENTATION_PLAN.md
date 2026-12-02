# 03 – Kế hoạch triển khai cải tiến (I0 → I6)

> Dựa trên: [01_SPEC_COMPRESSION](./01_SPEC_COMPRESSION.md) (C1) · [02_SPEC_LSB_MATCHING](./02_SPEC_LSB_MATCHING.md) (C2)
> Theo dõi tiến độ: [04_CHECKLIST](./04_CHECKLIST.md) · Nghiệm thu: [05_TEST_RULES](./05_TEST_RULES.md)

## Tổng quan

```text
I0 Mốc so sánh ─► I1 Nén (C1) ─┐
                └► I2 Matching (C2) ─┴─► I3 Benchmark mới ─► I4 UI ─► I5 Phân tích + báo cáo ─► I6 Đóng gói + nghiệm thu
```

- I1 và I2 **độc lập** (khác tệp, khác tầng), có thể làm song song hoặc theo thứ tự tùy ý.
- I3 cần cả hai. I4 chỉ cần I1 và I2, nên có thể bắt đầu song song với I3.

| Giai đoạn | Đầu ra chính | Ước lượng |
|---|---|---|
| I0 | Tag `v1.0-baseline`, manifest, baseline chạy lại | 0,5 buổi |
| I1 | `compression.py`, `pipeline_ext.py`, `config_ext.py`, `improvements.yaml`, test | 1–1,5 ngày |
| I2 | `lsb_matching.py`, `steganalysis.py`, test | 0,5–1 ngày |
| I3 | `scripts/run_improvements_benchmark.py`, `scripts/run_improvements_single.py`, CSV + manifest | 1 ngày (chưa kể thời gian máy chạy) |
| I4 | Sửa `src/ui/*`, mở rộng `tests/test_ui_controller.py` | 1–1,5 ngày |
| I5 | Notebook/biểu đồ, bảng trước/sau, cập nhật LaTeX và README | 1–2 ngày |
| I6 | `.exe` mới, chạy toàn bộ bộ test nghiệm thu | 0,5 ngày |

Quy ước commit: mỗi giai đoạn ít nhất một commit kiểu `feat(improve-I1): ...`, chỉ commit khi chủ dự án yêu cầu. Ghi hash commit vào checklist.

---

## I0 – Chốt mốc so sánh (baseline)

**Mục tiêu:** có một điểm chuẩn để so trước/sau, chạy lại được trên cùng máy.

Các bước:
1. Kiểm tra `git status` sạch: thêm `~$*` vào `Project/.gitignore` để bỏ qua tệp khóa Office; nếu có tệp `~$*` đã lỡ được git track từ commit trước (ví dụ trong `Reports/Final/`) thì gỡ khỏi git index (`git rm --cached` / commit dọn sạch) cùng bộ tài liệu `Plans/05_IMPROVEMENTS/` trước khi gắn tag.
2. `git tag v1.0-baseline` tại commit hiện tại.
3. Viết `SOURCES/scripts/make_manifest.py` (**tệp mới**, không sửa `run_benchmark.py`). Script ghi `results/<tên>_manifest.json` gồm:
   - commit hash, cờ "có thay đổi chưa commit";
   - dòng lệnh đã chạy;
   - nội dung `default.yaml` (và `improvements.yaml` nếu có);
   - phiên bản Python, NumPy, Numba, OpenCV, scikit-image, pycryptodome;
   - CPU, hệ điều hành, thời điểm chạy.
4. Chạy lại baseline vào thư mục riêng, **không ghi đè** CSV chính thức:
   ```powershell
   .\.venv\Scripts\python.exe -m scripts.run_benchmark --secret-size 156 156 --cache-chaotic-mask --out-dir results/baseline_rerun
   ```
   ```powershell
   .\.venv\Scripts\python.exe -m scripts.make_manifest --out results/baseline_rerun/benchmark_manifest.json -- --secret-size 156 156 --cache-chaotic-mask
   ```
5. So `results/baseline_rerun/benchmark_summary_table2.csv` với bản chính thức:
   - các chỉ số tất định (MSE, PSNR, SSIM, NPCR, UACI, entropy, tương quan) phải trùng;
   - EncTime được phép lệch.

**Xong khi:** có tag, có manifest, các chỉ số tất định trùng khớp (05 §R-REG-2).

---

## I1 – Nén không mất dữ liệu (C1)

**Tệp mới:**
- `SOURCES/configs/improvements.yaml` (01 §4.3);
- `SOURCES/src/improvements/__init__.py`;
- `SOURCES/src/improvements/config_ext.py`;
- `SOURCES/src/improvements/compression.py` (01 §3, §4.1);
- `SOURCES/src/improvements/pipeline_ext.py` (01 §4.2, §5, §6). Phần matching để trống, nhận `stego_mode="replacement"` cho tới khi I2 xong;
- `SOURCES/tests/test_compression.py`, `SOURCES/tests/test_pipeline_ext.py`.

**Tái sử dụng (không sửa):**
- `create_cipher` (`src/crypto/__init__.py`);
- `embed`/`extract` (`src/stego/lsb.py`);
- `measure_enc_time`, `compute_visual_metrics`, `npcr`, `uaci`, `shannon_entropy`, `cross_correlation` (`src/metrics`);
- `read_rgb`, `read_gray`, `ensure_secret_gray`, `save_stego_png` (`src/pipeline.py`).

Các bước:
1. Đăng ký marker `slow` trong `SOURCES/pytest.ini` (`markers = slow: ...`).
2. Viết `config_ext.load_improvements_config(path=None)` hỗ trợ cả `sys._MEIPASS` (khi chạy `.exe`) và trả về dict mặc định khi `path=None` mà tệp chưa tồn tại (giữ xanh test giả lập bundle cũ).
3. Viết `compress_secret`/`decompress_secret` cho 3 codec, có giới hạn đầu ra chống bom giải nén; với PNG kiểm tra chữ ký, `IHDR` `(W, H)`, `bit_depth == 8`, `color_type == 0` trước khi `imdecode` (01 §7).
4. Viết `encode_payload`/`decode_payload` theo quy tắc tự nhận biết (01 §3.2).
5. Viết `CompressingCipher` (Decorator, có property `.inner`), đặt tên `"<cipher>+<codec>"`.
6. Viết `hide_ext`, `reveal_ext`, `run_pipeline_ext` và `PipelineExtResult` (dùng trực tiếp `inner_cipher`, tạo `encrypted_view` kích thước `(ceil(ct_len / W), W)` khi `ct_len < H·W`, tính `entropy_enc` trên mảng 1D bản mã và `npcr_ps`/`uaci_ps` tại `(H // 2, W // 2)`).
7. Test theo 05 §R-COMP và §R-REG-1.

**Xong khi:** toàn bộ test cũ và mới pass; `run_pipeline_ext(codec=None)` cho kết quả giống hệt `run_pipeline`.

---

## I2 – LSB matching / OPAP (C2)

**Tệp mới:**
- `SOURCES/src/improvements/lsb_matching.py` (02 §3);
- `SOURCES/src/improvements/steganalysis.py` (02 §4);
- `SOURCES/tests/test_lsb_matching.py`, `SOURCES/tests/test_steganalysis.py`.

**Sửa nhỏ, không phải lõi:** `Reports/My_reports/Latex/tools/run_experiments.py` import `pov_chi_square_pvalue` từ mô-đun mới thay cho bản sao cục bộ. Sau đó chạy lại tool và kiểm tra con số 99,84% không đổi.

Các bước:
1. Viết `apply_matching`, gồm ±1 cho k = 1 (cả vùng header) và OPAP cho k ≥ 2; xử lý biên 0/255.
2. Viết `embed_ext(mode=...)` và `change_rate`.
3. Viết `pov_chi_square_pvalue` (chuyển nguyên văn) và `chi2_flagged`.
4. Nối vào `pipeline_ext` qua tham số `stego_mode` và `rng`.
5. Test theo 05 §R-LSBM và §R-STEG.

**Xong khi:** các bất biến ở 02 §8 đều có test và pass.

---

## I3 – Script đánh giá mới

**Tệp mới:**
- `SOURCES/scripts/run_improvements_single.py`: một cặp ảnh, chạy ma trận {không nén, zlib, lzma, png} × {replacement, matching} × 3 cipher. Xuất ảnh, histogram, `improvements_single.csv` vào `results/improvements/single/`.
- `SOURCES/scripts/run_improvements_benchmark.py`, chạy trên Linnaeus 5. Tái sử dụng `discover_dataset_images` và `summary_csv_name` từ `scripts/run_benchmark.py` bằng import, không copy.

**Tham số dòng lệnh:**

| Tùy chọn | Mặc định |
|---|---|
| `--ciphers` | lấy từ `default.yaml` (`3des aes chaotic`) |
| `--codecs` | `benchmark_ext.codecs` |
| `--modes` | `benchmark_ext.modes` |
| `--secret-mode fixed\|dataset` | `fixed` |
| `--secret`, `--secret-size H W` | như `run_benchmark` |
| `--limit`, `--out-dir`, `--csv-name`, `--cache-chaotic-mask`, `--quiet` | như `run_benchmark` |

- `--secret-mode dataset`: ảnh bí mật của ảnh phủ thứ i là ảnh Linnaeus thứ `(i+1) mod N`, chuyển xám và resize về `--secret-size`. Mục đích là có **phân bố** tỷ lệ nén thay vì một con số.
- **Tối ưu lượt chạy `--secret-mode fixed`:** khi không bật `--vary-key-per-image`, cặp `(npcr_ps, uaci_ps)` chỉ phụ thuộc `(secret, cipher, codec)` nên được cache theo `(cipher, codec)` thay vì nén lại ảnh nhiễu 1 pixel `8.000` lần (tiết kiệm lớn thời gian ở `lzma` preset 9 mà không đổi kết quả). Với `run_improvements_single.py`, luôn vẽ Histogram bản mã từ mảng 1D `np.frombuffer(ciphertext, dtype=np.uint8)` để tránh gai đệm `0`.
- **Cột CSV** = các cột cũ của `benchmark_results.csv` cộng thêm:
  `codec, compressed, stego_mode, raw_len, blob_len, ct_len, compress_ratio, bpp, change_rate, compress_time_s, total_time_s, enc_overlap_n, npcr_ps, uaci_ps, chi2_p, chi2_flagged, chi2_p_cover`.
- Bảng tóm tắt được nhóm theo `(cipher, codec, stego_mode)`, thêm `chi2_flagged_rate`, `avg_compress_ratio`, `avg_bpp`.
- Luôn ghi kèm manifest (dùng lại `make_manifest`).

**Các lượt chạy đề xuất** (ước lượng thời gian bằng `--limit 50` trước):

| Lượt | Ma trận | Mục đích |
|---|---|---|
| A | 3 cipher × {none, zlib, lzma, png} × replacement, secret fixed 156×156 | Tác động của nén lên bpp, EncTime, chỉ số |
| B | aes × {none, codec tốt nhất} × {replacement, matching} | Bảng 2×2 phát hiện χ². Tầng giấu tin không phụ thuộc cipher, vì bản mã nào cũng như ngẫu nhiên đều |
| C | aes × {none, codec tốt nhất} × replacement, secret dataset | Phân bố tỷ lệ nén trên ảnh tự nhiên |
| D | `run_improvements_single` với coins 246×300 | Ví dụ trước/sau: số LSB và việc phóng ảnh phủ |

**Xong khi:** chạy được `--limit 50` cho mọi lượt; CSV đủ cột; tóm tắt hợp lệ; có manifest.

---

## I4 – Giao diện người dùng

**Sửa (Phase 6, được phép):**
- `src/ui/controller.py` (và `src/ui/plots.py` nếu cần tách dữ liệu Histogram bản mã khỏi ảnh hiển thị 2D):
  - `run_encrypt_workflow` (dòng 300) thêm tham số `compression: str | None = None` và `stego_mode: str = "replacement"`. Khi cả hai ở giá trị mặc định thì gọi `run_pipeline` như cũ; ngược lại gọi `run_pipeline_ext` với `inner_cipher` gốc (không bọc `CompressingCipher`).
  - `EncryptWorkflowResult` thêm các thuộc tính `codec`, `compressed`, `compress_ratio`, `raw_len`, `bpp`, `change_rate`, `chi2_p` và `ciphertext_bytes_1d` (để các hàm vẽ Histogram bản mã ở Tab 1, Tab 3 và `export_compare_bundle` vẽ trên đúng `ct_len` byte, không dính phần đệm `0`).
  - `run_decrypt_workflow` (dòng 445): thay phép so `len(plaintext) == h * w` (dòng 489) bằng `decode_payload`, thêm `stage="decompress"` kèm thông báo tiếng Việt nêu rõ khả năng *"sai khóa (với Chaotic) hoặc payload đã bị sửa đổi"*, và để `raw_corrupted_preview=None` khi `len(source) < h * w`.
  - `run_compare_workflow`: thêm tùy chọn chạy theo cấu hình cải tiến (`compression`, `stego_mode`).
  - `BenchmarkBundle` & `load_benchmark_bundle`: nhận diện thêm cột `codec` và `stego_mode` trong CSV cải tiến; lọc cả `summary` lẫn `details` theo `(codec, stego_mode)` trước khi tính `ours()`, `comparison_table()` và `overview()` để các dòng cùng `cipher` không ghi đè nhau hoặc cộng dồn sai `n_images`.
- `src/ui/tabs/tab_encrypt.py`:
  - ô "Nén không mất dữ liệu" kèm combobox codec;
  - radio "LSB replacement / LSB matching";
  - nhãn hiển thị `raw_len → ct_len (×tỷ lệ)`, `num_lsb`, phóng ảnh phủ, change rate, χ² p.
- `src/ui/tabs/tab_decrypt.py`: hiển thị dòng "Phát hiện nén: có (zlib) / không". Không thêm ô chọn nào.
- `src/ui/tabs/tab_compare.py`, `src/ui/tabs/tab_benchmark.py`: thêm cột và bộ lọc theo `codec`/`stego_mode`.
- `tests/test_ui_controller.py`: thêm test theo 05 §R-UI.

**Xong khi:**
- `app.py --smoke` chạy qua;
- mọi test UI pass;
- tạo stego có nén và matching ở Tab 1 → lưu PNG → giải ở Tab 2 không cần tích gì → khớp 100%.

---

## I5 – Chạy đầy đủ, phân tích, cập nhật tài liệu

1. Chạy đầy đủ các lượt A–D của I3, kèm manifest.
2. Notebook mới `SOURCES/notebooks/improvements_analysis.ipynb` (không sửa notebook cũ), gồm:
   - bảng trước/sau (baseline ↔ C1 ↔ C2 ↔ C1+C2);
   - biểu đồ phân bố tỷ lệ nén, bpp, χ² p (replacement và matching);
   - EncTime tách phần nén.
3. Báo cáo LaTeX: thêm chương hoặc mục "Cải tiến" gồm phương pháp, kết quả, đánh đổi (01 §7, 02 §4) và hướng phát triển (S-UNIWARD/WOW, SPAM, GCM, nonce).
4. Cập nhật `README.md`, `SOURCES/README.md` (cấu hình mới, CLI mới, cột CSV) và `CLAUDE.md` (Phase 7).

**Xong khi:** mọi số liệu trong báo cáo truy được về CSV và manifest; báo cáo biên dịch không lỗi.

---

## I6 – Đóng gói và nghiệm thu

1. Cập nhật `packaging/ct204_app.spec` để kèm `configs/improvements.yaml` và CSV cải tiến (nếu muốn hiển thị ở Tab 4).
2. Build lại `.exe`, chạy `--smoke` từ thư mục `dist/`.
3. Chạy toàn bộ [05_TEST_RULES](./05_TEST_RULES.md) và điền biên bản (05 §9).

**Xong khi:** biên bản nghiệm thu không còn mục FAIL.

## Rủi ro kế hoạch

| Rủi ro | Ứng phó |
|---|---|
| Benchmark đầy đủ quá lâu (ma trận lớn) | Làm theo lượt A–D thay vì tích Descartes đầy đủ; đo trước bằng `--limit 50` |
| χ² với matching không giảm như kỳ vọng | Đây là kết quả khoa học, không phải lỗi. Ghi nhận và phân tích (ví dụ ảnh hưởng của header và vùng không nhúng) |
| Thay đổi UI làm hỏng luồng cũ | Mặc định đi đúng đường `run_pipeline` cũ; có test hồi quy UI |
| Lệch EncTime do máy khác | Luôn so với baseline chạy lại có manifest trên cùng máy |
