# 05 – Bộ quy tắc kiểm thử và nghiệm thu

Áp dụng **sau mỗi lần build hoặc trước mỗi commit** của các giai đoạn I1–I6. Mỗi quy tắc có mã để tham chiếu trong [checklist](./04_CHECKLIST.md) và biên bản (§9).

## 0. Quy tắc chung

1. Mọi lệnh chạy trong `SOURCES/` bằng `.venv`. Không dùng `python` hay `pytest` của hệ thống.
2. Test **tất định**:
   - cố định seed (`crypto.key_seed`, `stego_ext.matching_seed`, `np.random.default_rng(<số>)`);
   - không phụ thuộc thời gian hay thứ tự chạy;
   - không cần mạng và không cần bộ Linnaeus 5. Test nào cần dataset thì đánh dấu `@pytest.mark.skipif` khi thiếu thư mục.
3. Test **không** ghi vào `results/` chính thức. Dùng `tmp_path`.
4. Mức "đúng":
   - khôi phục so bằng `np.array_equal`;
   - chỉ số tất định so với dung sai `1e-12` (tuyệt đối);
   - thời gian **không bao giờ** được assert theo giá trị cụ thể.
5. Một lỗi ở nhóm **R-REG** chặn mọi giai đoạn sau, phải sửa trước tiên.
6. Bộ test nhanh (unit) phải chạy dưới khoảng 2 phút. Test chậm (dataset, nhiều ảnh) đánh dấu `@pytest.mark.slow` và chạy riêng.

## 1. Lệnh chạy

```powershell
.\.venv\Scripts\pytest.exe -q
```
```powershell
.\.venv\Scripts\pytest.exe tests/test_compression.py tests/test_lsb_matching.py tests/test_pipeline_ext.py tests/test_steganalysis.py -q
```
```powershell
.\.venv\Scripts\pytest.exe -q -m "not slow"
```
```powershell
.\.venv\Scripts\pytest.exe -q -m slow
```

Muốn dùng mark `slow` thì phải đăng ký trong `pytest.ini` (`markers = slow: ...`). Đây là tệp cấu hình, không phải mã lõi.

---

## 2. R-REG – Hồi quy (bảo vệ bản phục dựng)

| Mã | Quy tắc | Cách kiểm |
|---|---|---|
| R-REG-1 | Tắt cả C1 và C2 thì kết quả giống hệt baseline | `run_pipeline_ext(codec=None, stego_mode="replacement")` so với `run_pipeline`: `ciphertext` bằng nhau, `stego_rgb` `array_equal`, mọi chỉ số tất định bằng nhau. Chạy cho 3 cipher |
| R-REG-2 | Benchmark baseline chạy lại khớp CSV chính thức | `run_benchmark --limit 200 --secret-size 156 156 --cache-chaotic-mask --out-dir <tmp>`; so từng dòng với 600 dòng đầu của `results/benchmark_results.csv` theo các cột tất định (`mse, psnr, ssim, npcr_*, uaci_*, corr_*, entropy_*, num_lsb, was_scaled_up, exact_recovery`). Bỏ qua `enc_time_s`. Đánh dấu `slow` |
| R-REG-3 | Toàn bộ test cũ (347 test lúc baseline) vẫn pass, và không file lõi Phase 1–4 nào bị sửa | `pytest -q`; `git diff --stat v1.0-baseline -- SOURCES/src/crypto SOURCES/src/stego SOURCES/src/pipeline.py SOURCES/src/metrics SOURCES/scripts/run_single.py SOURCES/scripts/run_benchmark.py SOURCES/configs/default.yaml` phải **rỗng** |

## 3. R-COMP – Nén (C1)

| Mã | Quy tắc |
|---|---|
| R-COMP-1 | Round-trip `decode_payload(encode_payload(raw))` bằng `raw` với mọi codec ∈ {zlib, lzma, png}, trên các ảnh: coins 246×300, coins 156×156, ảnh hằng (toàn 0), ảnh gradient, ảnh nhiễu ngẫu nhiên, ảnh 1×1, ảnh có W lẻ |
| R-COMP-2 | Đầu cuối: `reveal_ext(hide_ext(...))` khớp 100% với 3 codec × 3 cipher × 2 stego_mode (18 tổ hợp), kể cả khi qua `save_stego_png` → `read_rgb` |
| R-COMP-3 | Raw fallback: ảnh nhiễu ngẫu nhiên (không nén được) cho `compressed=False`, và `ciphertext` **giống hệt** khi tắt nén |
| R-COMP-4 | Tính chặt của quy tắc §3.2: khi `compressed=True` thì `len(blob) < H·W`. Kiểm bằng vòng lặp 200 ảnh ngẫu nhiên cỡ nhỏ có seed (không thêm thư viện mới) |
| R-COMP-5 | Lỗi rõ ràng, không treo, không crash: mã codec lạ → `UnknownCodecError`; blob bị cắt hoặc đảo bit → `DecompressionError` (hoặc `CompressionError`); kết quả giải nén sai độ dài → lỗi; PNG khai `IHDR` khác `(W, H)` (kể cả đảo ngược `H` và `W` trên ảnh không vuông) hoặc khác `8-bit grayscale` (`bit_depth != 8` hay `color_type != 0`) → lỗi **trước khi** `imdecode` |
| R-COMP-6 | Chống bom giải nén: blob zlib/lzma bung ra lớn hơn H·W thì bị chặn ở `H·W + 1` byte và báo lỗi. Bộ nhớ không tăng vọt (kiểm bằng blob nén 50 MB số 0) |
| R-COMP-7 | Giải sai khóa khi có nén: AES/3DES báo lỗi padding hoặc giải nén; Chaotic báo lỗi giải nén. Không cái nào trả về ảnh "thành công" |
| R-COMP-8 | Chỉ số mới hợp lệ: `compress_ratio = raw_len / blob_len` > 0; `bpp = 8·ct_len / (3·H_c·W_c)`; `enc_overlap_n = min(ct_len, H·W)`; `npcr_ps`, `uaci_ps` ∈ [0, 100]; `total_time_s ≥ enc_time_s ≥ 0`. Khi `ct_len < H·W`, `encrypted_view.shape == (ceil(ct_len / W), W)` và `entropy_enc` tính trên đúng `ct_len` byte bản mã (không dính byte đệm `0`). `CompressingCipher.name` có dạng `"aes+zlib"` và có `.inner` |

## 4. R-LSBM – LSB matching / OPAP (C2)

| Mã | Quy tắc |
|---|---|
| R-LSBM-1 | `lsb.extract(stego_matching)` bằng `lsb.extract(stego_replacement)` (cùng ciphertext, shape, num_lsb) với k = 1, 2, 3 và trường hợp ảnh phủ bị phóng to |
| R-LSBM-2 | k = 1: `max |stego − cover_used| ≤ 1` trên toàn ảnh |
| R-LSBM-3 | k = 1: tập vị trí bị đổi **trùng** với replacement, nên `change_rate` bằng nhau và MSE bằng nhau tuyệt đối |
| R-LSBM-4 | k ≥ 2: tại mọi kênh miền trong (`2^(k−1) ≤ cover_used ≤ 255 − 2^(k−1)`) có `|stego − cover_used| ≤ 2^(k−1)`; trên toàn ảnh (kể cả biên `0`/`255`) có `|stego − cover_used| ≤ |stego_replacement − cover_used| ≤ 2^k − 1` và `MSE_matching ≤ MSE_replacement` |
| R-LSBM-5 | Biên: ảnh phủ toàn 0 và toàn 255 (và bàn cờ 0/255) không bị tràn, dtype vẫn là uint8, round-trip đúng |
| R-LSBM-6 | Tất định: cùng seed cho stego bằng nhau, khác seed cho stego khác nhau nhưng vẫn giải đúng. `mode="replacement"` cho kết quả bằng `lsb.embed` |
| R-LSBM-7 | Không sửa input: `cover_rgb` và `EmbedResult` gốc không đổi sau `apply_matching` (so bản sao trước/sau) |

## 5. R-STEG – Phân tích giấu tin

| Mã | Quy tắc |
|---|---|
| R-STEG-1 | `pov_chi_square_pvalue` mới cho **đúng bằng** hàm cũ trong `run_experiments.py` trên 5 ảnh mẫu (sai số 0) |
| R-STEG-2 | Kiểm tra tính hợp lý trên ảnh tổng hợp: histogram cặp hoàn toàn cân bằng → p ≈ 1, bị phát hiện; histogram lệch mạnh trong từng cặp → p ≈ 0, không bị phát hiện |
| R-STEG-3 | (slow) Trên 50 ảnh Linnaeus đầu tiên, ảnh bí mật 156×156, AES: tỷ lệ bị phát hiện của matching **nhỏ hơn hẳn** replacement. Ghi cả hai con số vào biên bản; ngưỡng tham khảo là matching ≤ 20% |

## 6. R-UI – Giao diện (controller, không cần Tk)

| Mã | Quy tắc |
|---|---|
| R-UI-1 | `run_encrypt_workflow` với tham số mặc định cho kết quả giống hệt bản trước cải tiến (cùng `stego_rgb`, cùng chỉ số) |
| R-UI-2 | Encrypt có nén và/hoặc matching, rồi `run_decrypt_workflow` **không truyền** tùy chọn nén → `success=True`, `is_exact=True` (4 tổ hợp × 3 cipher × 2 chế độ khóa) |
| R-UI-3 | Ảnh stego cũ (tạo trước cải tiến, ví dụ `results/single/aes_stego.png`) vẫn giải đúng bằng controller mới |
| R-UI-4 | Lỗi giải nén cho `success=False`, `stage="decompress"`, thông báo tiếng Việt không rỗng (có nhắc khả năng sai khóa / sửa payload); không ném exception lên UI |
| R-UI-5 | Tamper Lab (`simulate_tamper`, 4 chế độ) và `wrong_key` trên ảnh có nén: không crash; mọi kết quả đều có `stage` và thông báo hợp lệ (`raw_corrupted_preview` được phép là `None` khi `ct_len < H·W`) |
| R-UI-6 | `inspect_stego_header` đọc đúng header của ảnh stego tạo bằng matching và nén (`is_valid=True`) |
| R-UI-7 | `BenchmarkBundle` nạp CSV cải tiến có nhiều dòng cho cùng `cipher` (nhóm theo `(cipher, codec, stego_mode)`): lọc đúng theo `(codec, stego_mode)`, không bị dòng sau ghi đè `ours()` và không cộng dồn sai `overview()["n_images"]` |

## 7. R-INT – Tích hợp sau build

| Mã | Lệnh / thao tác | Kỳ vọng |
|---|---|---|
| R-INT-1 | `.\.venv\Scripts\python.exe -m scripts.run_improvements_single` | Chạy xong; với coins 246×300 + nén, ghi `num_lsb` và `was_scaled_up` thực đo (kỳ vọng không phóng ảnh phủ); mọi tổ hợp đều `exact_recovery=True` |
| R-INT-2 | `.\.venv\Scripts\python.exe -m scripts.run_improvements_benchmark --limit 50 --secret-size 156 156 --cache-chaotic-mask` | CSV đủ cột (03 §I3), có tóm tắt, có manifest, `exact_recovery` = 100% |
| R-INT-3 | `.\.venv\Scripts\python.exe app.py --smoke` | Thoát với mã 0 |
| R-INT-4 | Thử tay trên UI: Tab 1 bật nén và matching → lưu PNG → Tab 2 mở PNG → giải | Khớp 100%, hiển thị "Phát hiện nén: có" |
| R-INT-5 | `.\.venv\Scripts\pyinstaller.exe packaging\ct204_app.spec`, rồi `dist\CT204_CryptoStego\CT204_CryptoStego.exe --smoke` | Build không lỗi; smoke thoát với mã 0 |

## 8. R-ACC – Nghiệm thu số liệu (sau benchmark đầy đủ ở I5)

| Mã | Tiêu chí |
|---|---|
| R-ACC-1 | `exact_recovery_rate` = 1,0 cho **mọi** cấu hình |
| R-ACC-2 | C1: `avg_ct_len` có nén < không nén với ảnh coins; ghi `avg_compress_ratio` của từng codec |
| R-ACC-3 | C2 (k = 1): `|avg_psnr_matching − avg_psnr_replacement| ≤ 0,1 dB` (lý thuyết là bằng nhau) |
| R-ACC-4 | C2: `chi2_flagged_rate` của matching < replacement; báo đủ bảng 2×2 {nén} × {mode} |
| R-ACC-5 | Mọi CSV dùng trong báo cáo đều có manifest tương ứng, commit trong manifest khớp commit đã gắn ở checklist |

Nếu R-ACC-2…4 **không đạt** vì lý do khoa học (ví dụ χ² không giảm như kỳ vọng), không được sửa số liệu. Ghi PASS kèm ghi chú "kết quả trái kỳ vọng", rồi phân tích trong báo cáo. Chỉ ghi FAIL khi có lỗi phần mềm.

---

## 9. Mẫu biên bản nghiệm thu

Sao chép khối dưới vào mục "Ghi chú" của checklist (hoặc tệp `Plans/05_IMPROVEMENTS/test_reports/<ngày>.md`) sau mỗi lần nghiệm thu:

```markdown
### Biên bản kiểm thử – <YYYY-MM-DD> – commit <hash> – giai đoạn <I?>
Máy: <CPU / RAM / Windows build>   Python: <3.12.x>   Người chạy: <tên>

| Nhóm | Số quy tắc | PASS | FAIL | SKIP | Ghi chú |
|---|---|---|---|---|---|
| R-REG  | 3 | | | | |
| R-COMP | 8 | | | | |
| R-LSBM | 7 | | | | |
| R-STEG | 3 | | | | |
| R-UI   | 7 | | | | |
| R-INT  | 5 | | | | |
| R-ACC  | 5 | | | | |

pytest: <N passed, M skipped> trong <t> s
Số đo chính: compress_ratio(zlib/lzma/png) = … ; χ² flagged (repl/match) = … % / … %
Kết luận: ĐẠT / CHƯA ĐẠT – việc cần làm tiếp: …
```
