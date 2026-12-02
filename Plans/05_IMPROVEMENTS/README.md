# 05 – Hướng cải tiến sau phục dựng

Thư mục này chứa đặc tả, kế hoạch, checklist và quy tắc kiểm thử cho các cải tiến **sau khi** phục dựng bài báo (Phase 1–6A) đã xong. Bản phục dựng được giữ làm **mốc so sánh** (baseline). Mọi cải tiến đều là tùy chọn và mặc định **tắt**.

## Phạm vi đợt cải tiến này

| # | Cải tiến | Mục tiêu | Tầng |
|---|---|---|---|
| C1 | **Nén không mất dữ liệu** ảnh bí mật trước khi mã hóa | Giảm tải nhúng (bpp), giảm số LSB, tránh phóng to ảnh phủ | Mật mã (bọc quanh cipher) |
| C2 | **LSB matching (±1) / OPAP** thay cho LSB replacement | Giảm tỷ lệ bị phát hiện bằng χ² (baseline: 99,84% ảnh stego bị phát hiện), giữ nguyên PSNR | Giấu tin (hậu xử lý sau `embed`) |

Hai cải tiến **độc lập** nhau: bật/tắt riêng được, cả trong script lẫn trên UI.

**Ngoài phạm vi** (chỉ ghi vào mục "hướng phát triển"):
- S-UNIWARD/WOW kèm STC;
- bộ phát hiện SPAM/SRM/CNN;
- AES-GCM/HMAC;
- IV/nonce ngẫu nhiên;
- PBKDF2.

## Danh mục tài liệu

| Thứ tự đọc | Tệp | Nội dung |
|---|---|---|
| 1 | [01_SPEC_COMPRESSION.md](./01_SPEC_COMPRESSION.md) | Đặc tả C1: codec, định dạng blob, quy tắc tự nhận biết khi giải, pipeline mở rộng, cách đo chỉ số, rủi ro |
| 2 | [02_SPEC_LSB_MATCHING.md](./02_SPEC_LSB_MATCHING.md) | Đặc tả C2: thuật toán ±1 (k = 1) và OPAP (k = 2, 3), bất biến, phép thử χ², rủi ro |
| 3 | [03_IMPLEMENTATION_PLAN.md](./03_IMPLEMENTATION_PLAN.md) | Kế hoạch triển khai I0 → I6: tệp tạo/sửa, tiêu chí xong, ước lượng công sức |
| 4 | [04_CHECKLIST.md](./04_CHECKLIST.md) | Checklist tiến độ: đánh dấu `[x]` khi xong, ghi ngày và commit |
| 5 | [05_TEST_RULES.md](./05_TEST_RULES.md) | Bộ quy tắc kiểm thử và nghiệm thu sau mỗi lần build |

## Nguyên tắc chung (áp dụng cho mọi tài liệu trong thư mục)

1. **Không sửa lõi Phase 1–4:**
   - `src/crypto/*`, `src/stego/lsb.py`, `src/pipeline.py`, `src/metrics/*`;
   - `scripts/run_single.py`, `scripts/run_benchmark.py`;
   - `configs/default.yaml`.

   Mã mới nằm trong `SOURCES/src/improvements/` và `SOURCES/scripts/run_improvements_*.py`. Riêng UI (`src/ui/*`, Phase 6) được phép sửa.
2. **Không hard-code tham số.** Tham số mới đặt trong `SOURCES/configs/improvements.yaml` và nạp bằng `src.config.load_config(path)` sẵn có.
3. **Mặc định tắt và tương thích ngược:**
   - khi tắt cả C1 và C2, ảnh stego, bản mã và mọi chỉ số phải **giống hệt** bản phục dựng;
   - ảnh stego tạo bằng bản mới phải giải được bằng `lsb.extract` cũ, và ngược lại.
4. **Không đổi header 16 byte** (`HCST`, version 1). Cả C1 và C2 đều được thiết kế để không cần cờ mới trong header.
5. **Benchmark mới có manifest** (commit, tham số, cấu hình, phiên bản thư viện, CPU) và luôn so với baseline **chạy lại trên cùng máy**.
6. Môi trường: `SOURCES/.venv` (Python 3.12). Mọi lệnh chạy trong `SOURCES/`.

## Thuật ngữ

| Ký hiệu | Nghĩa |
|---|---|
| H, W | Kích thước ảnh bí mật (lưu trong header) |
| `raw_len` | H·W byte, tức ảnh bí mật chưa nén |
| `blob` | Dữ liệu sau bước nén (gồm 1 byte mã codec) |
| `ct_len` | Độ dài bản mã thực sự được nhúng |
| bpp | Số bit tải trên mỗi giá trị kênh màu = `8·ct_len / (3·H_c·W_c)` |
| k | `num_lsb`, số bit thấp dùng cho payload (1–3) |
| change rate | Tỷ lệ giá trị kênh bị thay đổi giữa ảnh phủ và ảnh stego |
| PoV χ² | Phép thử cặp giá trị Westfeld–Pfitzmann. Bị xem là "phát hiện" khi p > 0,95 (giống báo cáo) |
