# 00 – Đặc tả giai đoạn PF: sửa theo nhận xét của giảng viên

> Thuộc [Phase 8](./README.md). Đây là giai đoạn **ưu tiên cao nhất**, chạy ngay sau P0, trước các giai đoạn steganalysis nặng.
> Kế hoạch: [03 §PF](./03_IMPLEMENTATION_PLAN.md#pf--sửa-theo-nhận-xét-giảng-viên) · Checklist: [04 §PF](./04_CHECKLIST.md#pf--sửa-theo-nhận-xét-giảng-viên) · Kiểm thử: [05 §R-P8-FB](./05_TEST_RULES.md#r-p8-fb--giai-đoạn-pf)

## 1. Nhận xét của giảng viên sau buổi báo cáo

Giảng viên đánh giá **đề tài tốt, đề xuất tốt**, nhưng chỉ ra 4 điểm cần sửa:

| Mã | Nhận xét |
|---|---|
| N1 | Chưa có **bảng so sánh từng đề xuất** sau khi áp dụng với phương pháp gốc của tác giả |
| N2 | **Chỉ số đánh giá chưa đủ**: phần cuối chỉ có Chi bình phương (χ²) |
| N3 | Việc **so với tác giả chưa công bằng** |
| N4 | Chưa nói rõ việc **reshape/resize ảnh**: khi demo, ảnh phủ bị đổi kích thước |

## 2. Phân tích và bằng chứng (đo ngày 05/12/2026)

### N1 – Thiếu bảng ablation
Báo cáo có Bảng 3.18 (sàng lọc codec, chỉ C1), Bảng 3.19 (2×2, chỉ χ², AES, 1000 ảnh) và Bảng 3.20 (gốc so với C1 + C2 gộp). **Không bảng nào** đặt *bài báo – tái hiện – +C1 – +C2 – +C1+C2* cạnh nhau trên cùng bộ chỉ số.

Dữ liệu 8000 ảnh hiện chỉ có 2 trên 4 ô: gốc (`benchmark_results.csv`) và C1 + C2 (`full8000_png_matching_*`). Hai ô còn thiếu là `none + matching` và `png + replacement`.

### N2 – Thiếu chỉ số
PoV χ² chỉ nhạy với LSB replacement, nên việc LSB matching qua được χ² là điều đã biết trước (Ker 2005). Con số 99.84 % → ≈ 15 % **không chứng minh** C2 khó bị phát hiện.

### N3 – So sánh chưa công bằng: 4 nguyên nhân
1. **Ảnh bí mật không phải ảnh của tác giả** (phát hiện mới):
   - Tệp `data/sample/secret.png` do `pipeline.ensure_secret_gray` (`SOURCES/src/pipeline.py:87`) tạo ra khi chưa có tệp. `controller.matlab_coins_in_memory` (`src/ui/controller.py:233`) cũng làm như vậy khi UI không tìm thấy tệp. Cả hai **resize ảnh `coins` 303×384 của scikit-image** về 246×300 (`INTER_AREA`). Báo cáo (chuong3.tex, dòng BM-01) lại viết là "đúng `coins.png` của MATLAB"; thực ra chỉ **kích thước** trùng.
   - So với `SOURCES/data/sample/secret_matlab_coins.png` (ảnh MATLAB thật, chủ dự án bổ sung, 246×300): **lệch tuyệt đối trung bình 60.4 mức xám**.
   - Tỷ lệ nén đo nhanh (không gồm byte mã codec; cần xác nhận lại bằng pipeline):

     | Ảnh | zlib | lzma | png |
     |---|---|---|---|
     | `secret.png` (scikit-image đã resize) | 1.226 | 1.460 | 1.547 |
     | `secret_matlab_coins.png` | 1.63 | 1.948 | 1.892 |

     Mọi số liệu của C1 trên ảnh coins sẽ thay đổi khi dùng đúng ảnh.
2. **C1 làm tải nhúng của hai bên khác nhau** (0.99 so với 0.66 bpp). PSNR tăng một phần chỉ vì nhúng ít bit hơn.
3. **Số của bài báo đo bằng MATLAB.** Không rõ kích thước ảnh bí mật của Bảng 2 (BM-01), không rõ đo entropy trên bản mã hay trên ảnh stego (BM-08).
4. **Hai loại khẳng định bị trộn lẫn:** "tái hiện đúng bài báo" và "cải tiến tốt hơn".

### N4 – Bốn chỗ ảnh bị đổi kích thước hoặc hình dạng

| # | Vị trí | Phép biến đổi | Bài báo có nói? | Ảnh hưởng |
|---|---|---|---|---|
| R1 | UI, `controller.normalize_cover` (`src/ui/controller.py:217`) | Ảnh phủ bất kỳ → **256×256**, `INTER_AREA` | Chỉ nói dữ liệu là 256×256 | Ảnh stego không còn kích thước ảnh gốc; chỉ số tính so với ảnh **đã thu nhỏ**. Đây là điều giảng viên thấy khi demo bằng ảnh tự chọn |
| R2 | `lsb.embed` (`src/stego/lsb.py:166`) | Khi 3-LSB không đủ: **phóng ảnh phủ** đẳng hướng tối thiểu (256 → 257), bicubic | Có nói "resized (scaled up)", **không** nói cách làm | PSNR 37.95 dB đo so với **ảnh đã phóng**, nên che phần méo do nội suy. Ảnh 257×257 có kích thước bất thường, tự nó là dấu hiệu đáng ngờ |
| R3 | Ảnh bí mật (`pipeline.py:88`, tham số `--secret-size`) | coins 303×384 → 246×300 (kịch bản A); → **156×156** (kịch bản B, BM-01) | Không nói | Đổi nội dung ảnh, nên ảnh hưởng tỷ lệ nén và mọi chỉ số |
| R4 | `ciphertext_to_image_view` (`src/crypto/base.py:58`), `pipeline_ext.encrypted_display_view` | Xếp bản mã thành ảnh H×W: **cắt** byte đệm PKCS#7; khi có nén thì **thêm số 0 chỉ để hiển thị** | Chỉ nói bước reshape khi khôi phục | NPCR, UACI, entropy và histogram tính trên phần bản mã đã cắt; với bản mã nén thì dùng `ciphertext_1d` |

**Ghi nhận thêm:** `run_improvements_benchmark.py` **không lưu ảnh stego**, chỉ ghi CSV. Vì vậy các chỉ số mới phải được tính ngay trong lúc chạy.

## 3. Các bản sửa F1–F7

### F1 – Dùng đúng ảnh coins MATLAB
- Nguồn: `SOURCES/data/sample/secret_matlab_coins.png` (246×300, uint8).
- Ghi **SHA-256 và nguồn gốc** (MATLAB Image Processing Toolbox) vào `results/paper/feedback/secret_provenance.json`.
- **(chủ dự án)** Kiểm tra điều khoản của ảnh mẫu MATLAB trước khi commit hoặc phát hành tệp này. Nếu không được, để tệp ngoài git và ghi rõ cách lấy.
- **Kịch bản A:** dùng ảnh nguyên 246×300 (không resize). **Kịch bản B:** resize về 156×156 bằng `INTER_AREA` (giữ quyết định BM-01, nói rõ là có resize).
- **Không sửa** `configs/default.yaml` hay `data/sample/secret.png`. Ảnh mới được truyền qua tham số `--secret`.

### F2 – Chạy ablation đủ 4 ô
- Script mới `scripts/paper/run_ablation.py`, thay cho việc chạy `run_improvements_benchmark.py` hai lần, vì cần tính chỉ số mới ngay trong lúc chạy:
  - với mỗi ảnh phủ và mỗi tổ hợp (cipher ∈ {3des, aes, chaotic}) × (codec ∈ {none, png}) × (mode ∈ {replacement, matching}), gọi **`run_pipeline_ext`** của Phase 7 (không sửa);
  - ghi **đủ các cột** của `improvements_results.csv`, cộng các cột F3.
- Tham số: `--secret`, `--secret-size`, `--ciphers`, `--codecs`, `--modes`, `--stride`, `--limit`, `--out-dir`, `--cache-chaotic-mask`. Có manifest; **chạy tiếp được** sau khi bị ngắt.
- Mỗi biến thể là **một tập chạy (run set)**, ghi vào thư mục riêng dưới `results/paper/feedback/`:

| Mã | Tập chạy | Số lượt | Thời gian máy ước tính |
|---|---|---|---|
| AB-B | Kịch bản B, coins MATLAB 156×156, 4 ô × 3 thuật toán × 8000 ảnh | 96 000 | ≈ 1 giờ 40 phút (0.062 s/lượt, đo từ manifest Phase 7) + 10–30 phút cho F3 |
| AB-A1 | Kịch bản A, coins MATLAB 246×300, ảnh phủ mẫu, 4 codec × 2 chế độ × 3 thuật toán | 24 | vài giây |
| AB-Bold | (tùy chọn) Kịch bản B, ảnh coins cũ, **2 ô còn thiếu** | 48 000 | ≈ 50 phút |
| AB-A8000 | (tùy chọn, chạy thử 50 ảnh trước) Kịch bản A trên 8000 ảnh phủ | 96 000 | chưa đo; đoán 3–5 giờ |

- Có thể chạy song song 2 tiến trình (chia theo thuật toán, 2 nhân) để rút ngắn còn khoảng 1–1.5 giờ.
- **Không ghi đè** kết quả Phase 1–7.

### F3 – Bổ sung chỉ số (nhóm rẻ)
Mọi chỉ số tính cho cả ảnh stego và **ảnh phủ sạch** (để có tỷ lệ báo nhầm):

| Cột | Định nghĩa |
|---|---|
| `kl_hist` | KL(P_cover ‖ P_stego) trên histogram 256 bin, gộp mọi kênh. Làm trơn ε = 1e-10 rồi chuẩn hóa lại. Đơn vị bit (log₂) |
| `embed_eff` | Hiệu suất nhúng = (8 · `ct_len` + 128 bit header) / số giá trị kênh bị đổi |
| `rs_phat`, `spa_phat`, `ws_phat` | Ước lượng tải nhúng của RS, SPA, WS ([01 §4](./01_SPEC_STEGANALYSIS.md)); tính từng kênh rồi lấy trung bình |
| `rs_phat_cover`, `spa_phat_cover`, `ws_phat_cover` | Ba ước lượng trên, tính cho ảnh phủ |
| `chi2_p`, `chi2_p_cover` | Giữ nguyên như Phase 7 |

- Từ các cột p̂, tính **AUC và P_E** cho mỗi ô ablation (cover so với stego, 10 lần chia 50/50 theo ảnh phủ, ngưỡng chọn trên phần train). Dùng `protocol.py` và `stats.py` của Phase 8, nên hai module này được làm sớm ở PF.
- **Chuyển từ P2 sang PF:** `targeted.py` (RS, SPA, WS) và test R-P8-TGT-1..2. HCF-COM, ALE và đối chiếu Aletheia vẫn ở P2/P4.
- **Mức kiểm chứng ở PF:** ảnh biết trước α (R-P8-TGT-1..2). Bảng kết quả PF ghi rõ "chưa đối chiếu cài đặt tham chiếu" cho tới khi xong P4.

### F4 – Bảng ablation
Mỗi kịch bản (A và B) một bảng, tách riêng từng thuật toán; mỗi bảng có 5 cột:

| Chỉ số | Bài báo (BB) | Tái hiện (TH) | + C1 | + C2 | + C1 + C2 |
|---|---|---|---|---|---|

- **Hàng của Bảng 2 bài báo:** MSE, PSNR, SSIM, EncTime, NPCR, UACI, tương quan, entropy (ghi rõ đối tượng đo: bản mã hay ảnh stego).
- **Hàng mới:** bpp, k, có phóng ảnh phủ hay không, tỷ lệ đổi, `embed_eff`, `kl_hist`, thời gian nén, tổng thời gian, χ² (tỷ lệ gắn cờ và AUC), AUC/P_E của RS, SPA, WS.
- **Cột BB:** chỉ điền số bài báo có công bố; ô kèm nhãn mức khớp (Khớp / Sát / Lệch giải thích được / Lệch chưa giải thích, theo [02 §3](./02_SPEC_FAIR_COMPARISON.md)). Không có thì để "—".
- **Các cột TH đến +C1+C2:** trung bình kèm khoảng tin cậy 95 % (bootstrap theo ảnh phủ). Ô của +C1, +C2, +C1+C2 có thêm **chênh lệch so với TH** kèm ký hiệu kiểm định Wilcoxon cặp (Holm, mỗi bảng một họ giả thuyết).
- **Kịch bản A** là một ảnh, nên không có khoảng tin cậy; ghi chú "1 ảnh minh họa". Nếu chạy AB-A8000 thì có khoảng tin cậy.
- **Đầu ra:**
  - `results/paper/feedback/ablation_B.csv`, `ablation_A.csv` (dạng dài: một dòng cho mỗi chỉ số × ô × thuật toán);
  - các tệp `.tex` cho báo cáo (`results/paper/feedback/tables/`), sinh bằng `scripts/paper/build_ablation_tables.py` (đặt trong `SOURCES/` để dùng chung `.venv` và có test).

### F5 – Nguyên tắc so sánh công bằng được viết thành văn bản
Áp dụng [02 §2](./02_SPEC_FAIR_COMPARISON.md) ngay cho báo cáo môn học:
1. **Tách ba loại khẳng định.** K1: tái hiện so với bài báo. K2: phương pháp nhúng ở cùng α. K3: điểm làm việc, ghép cặp theo ảnh. Mỗi bảng chỉ chứa một loại.
2. **Mốc của cải tiến là TH chạy cùng điều kiện**, không phải số của bài báo.
3. C1 trình bày như việc **dịch điểm làm việc** (giảm bpp), kèm câu thừa nhận rằng PSNR tăng là hệ quả trực tiếp của việc nhúng ít bit hơn.
4. Ở PF, C2 được so ở cùng α trong phạm vi dữ liệu đang có: ở k = 1, MSE và tỷ lệ đổi của C2 **trùng hoàn toàn** với replacement (đã chứng minh ở Phase 7). Đường cong theo α đầy đủ để cho E3 (P5).
5. **(chủ dự án)** Gửi email cho tác giả gốc hỏi kích thước ảnh bí mật và đối tượng đo; ghi kết quả.

### F6 – Minh bạch về reshape/resize
1. **Báo cáo:** thêm mục "Các phép biến đổi kích thước ảnh trong hệ thống", gồm bảng R1–R4 ở §2, nêu lý do và ảnh hưởng. Nhấn mạnh rằng C1 **bỏ được R2** (với png: k = 2, giữ 256×256).
2. **Chỉ số khi có R2:** ngoài PSNR so với ảnh đã phóng, báo cáo thêm:
   - `psnr_orig`: PSNR giữa ảnh phủ gốc 256×256 và ảnh stego **thu về 256×256** bằng `INTER_AREA`. Đặt tên là "PSNR quy về kích thước gốc (xấp xỉ)" và ghi rõ đây là phép đo xấp xỉ;
   - cột `size_changed` (đúng/sai) để coi việc đổi kích thước là một dấu hiệu bị phát hiện.
3. **UI (tùy chọn, chủ dự án duyệt vì động vào mã Phase 6/7):**
   - hiển thị cả kích thước ảnh gốc lẫn kích thước ảnh đang dùng;
   - thêm tùy chọn "Không cho phóng ảnh phủ": báo lỗi thay vì tự phóng.

   Mặc định giữ hành vi cũ.

### F7 – Cập nhật báo cáo và slide
- **Báo cáo LaTeX** (biên dịch trong bản sao tạm):
  - sửa câu BM-01 ("đúng `coins.png` của MATLAB" → mô tả trung thực ảnh thay thế, và ảnh MATLAB thật từ PF trở đi);
  - sửa số 347 test → 712 (hoặc ghi rõ phạm vi của từng số);
  - thêm bảng ablation (F4), mục chỉ số mới (F3), mục so sánh công bằng (F5), mục reshape (F6);
  - kết quả tái hiện cũ được giữ nguyên làm lịch sử, kết quả coins MATLAB đặt cạnh.
- **Slide:**
  - 1 slide bảng ablation (kịch bản B, AES, kèm phụ lục cho 3DES và Chaotic);
  - 1 slide "Các chỉ số đánh giá";
  - 1 slide "So sánh công bằng";
  - 1 slide "Reshape/resize: R1–R4".

## 4. Tiêu chí hoàn thành PF
1. Đủ 4 ô ablation × 3 thuật toán × 8000 ảnh với coins MATLAB (AB-B) và kịch bản A (AB-A1); mọi lượt khôi phục chính xác.
2. Các cột cũ của `run_ablation.py` **trùng** với CSV Phase 5/7 khi chạy lại bằng ảnh cũ (R-P8-FB-1).
3. Có bảng ablation A và B, đủ khoảng tin cậy và kiểm định; cột BB có nhãn mức khớp.
4. Báo cáo và slide có đủ 4 mục mới (F4–F6) và đã sửa câu BM-01.
5. Mọi số trong các mục mới truy được về CSV kèm manifest.
