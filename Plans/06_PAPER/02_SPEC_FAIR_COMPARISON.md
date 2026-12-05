# 02 – Đặc tả: so sánh công bằng và đối chiếu với tác giả gốc

> Thuộc [Phase 8](./README.md). Bộ phát hiện và giao thức: [01](./01_SPEC_STEGANALYSIS.md).

## 1. Vấn đề trong cách so sánh của Phase 7

| # | Vấn đề | Hậu quả nếu giữ nguyên |
|---|---|---|
| V1 | PSNR từ 51.18 lên 52.94 dB được so ở **hai mức tải khác nhau** (0.99 và 0.66 bpp) | Reviewer coi là hiển nhiên: nhúng ít bit hơn thì méo ít hơn |
| V2 | Chỉ một bộ phát hiện yếu (PoV χ²) | Kết luận "khó bị phát hiện" không có giá trị |
| V3 | Ảnh bí mật của kịch bản B là **một ảnh** cho cả 8000 lượt | Lợi ích của C1 phụ thuộc hoàn toàn vào ảnh này |
| V4 | Số liệu không có khoảng tin cậy hay kiểm định | Không biết chênh lệch có thật hay không |
| V5 | So "số của mình" với "số trong bảng của bài báo" mà không tách rõ hai loại khẳng định | Dễ bị hiểu thành "phương pháp của em tốt hơn bài báo" |
| V6 | Chỉ một nguồn ảnh phủ, lại là ảnh JPEG đã giải nén | Kết luận có thể không tổng quát |

## 2. Năm nguyên tắc so sánh

1. **Tách ba loại khẳng định** và không trộn chúng trong một bảng:
   - (K1) *mức độ tái hiện:* bản tái hiện so với Bảng 2 của bài báo;
   - (K2) *phương pháp nhúng:* LSBR so với LSBM ở **cùng α**;
   - (K3) *điểm làm việc:* pipeline gốc so với pipeline cải tiến khi gửi **cùng ảnh bí mật**, ghép cặp theo từng ảnh.
2. **Cùng tải nhúng.** Mọi so sánh phương pháp (K2) dùng đường cong theo α. Lợi ích của nén (C1) được thể hiện là **dịch điểm làm việc sang trái** trên các đường cong đó, không phải "PSNR cao hơn".
3. **Cùng điều kiện:** cùng ảnh phủ, cùng cặp ghép, cùng các lần chia train/test, cùng seed, cùng máy, cho mọi phương pháp.
4. **Hai nguồn ảnh phủ:** L5 (để so được với bài báo gốc) và BOSS (chuẩn ngành, chưa từng nén). Báo cáo riêng từng nguồn, không gộp.
5. **Thống kê đầy đủ:** mọi trung bình có khoảng tin cậy 95 %; mọi so sánh ghép cặp có kiểm định và cỡ hiệu ứng; có hiệu chỉnh khi so sánh nhiều lần (§8).

## 3. RQ1 – Đối chiếu với Bảng 2 của bài báo gốc (thí nghiệm E1)

**Nguồn:** `results/benchmark_results.csv` (Phase 5, 24 000 dòng). Không chạy lại, chỉ tính thêm thống kê.

**Bổ sung từ PF:** bản tái hiện cũ dùng ảnh coins **thay thế** (resize từ `skimage.data.coins()` 303×384, khác ảnh MATLAB: chênh trung bình 60.4 mức xám/điểm ảnh). E1 vì vậy báo cáo **hai mốc** đặt cạnh nhau: (i) số Phase 5 với ảnh thay thế, giữ làm lịch sử; (ii) cột TH của tập chạy AB-B ([00 F2](./00_SPEC_LECTURER_FEEDBACK.md)) với coins MATLAB thật. Phân loại mức khớp làm cho cả hai, và kết luận RQ1 dựa trên (ii).

| Việc | Chi tiết |
|---|---|
| Khoảng tin cậy | Bootstrap theo ảnh phủ, 10 000 lần, cho mọi chỉ số của Bảng 2, từng thuật toán |
| Phân loại mức khớp | **Khớp** (giá trị của bài báo nằm trong khoảng tin cậy); **Sát** (lệch tương đối dưới 1 %); **Lệch giải thích được** (có nguyên nhân đã chứng minh, vd mức lấp đầy 99.1 % so với 100 %, AES-NI, đối tượng đo); **Lệch chưa giải thích** (vd SSIM chênh 0.0016) |
| Đối tượng đo | Với entropy, NPCR, UACI và tương quan: báo cáo **cả hai** đối tượng (bản mã và ảnh stego), rồi chỉ ra đối tượng nào khớp với bài báo |
| Thời gian mã hóa | Không so giá trị tuyệt đối giữa MATLAB và Python; chỉ so **thứ tự** và **tỷ lệ** giữa các thuật toán. Báo cáo trung vị và IQR, khởi động trước, nói rõ có cache mặt nạ Chaotic hay không |
| 10 điểm mù | Đưa thành bảng *"thông số bài báo bỏ ngỏ → lựa chọn của chúng tôi → ảnh hưởng đo được"* (lấy từ `03_TECHNICAL_BLIND_SPOTS_AND_DECISIONS.md`) |
| Liên hệ tác giả | Chủ dự án gửi email xin mã nguồn hoặc tham số (vd kích thước ảnh bí mật của Bảng 2, đối tượng đo entropy). Ghi ngày gửi và nội dung trả lời vào checklist; trong bài ghi "đã liên hệ, có/không có phản hồi" |

**Câu chữ trong bài:** chỉ được nói *"reproduced within CI"* hoặc *"consistent up to …"*. **Không** dùng các con số của bài báo để kết luận "phương pháp của chúng tôi tốt hơn".

## 4. RQ2 – Phương pháp nhúng ở cùng tải (thí nghiệm E2, E3)

| Mã | Thí nghiệm | Đầu ra |
|---|---|---|
| E2 | **Méo theo tải:** PSNR, SSIM, MSE và tỷ lệ thay đổi theo α, cho LSBR và LSBM, trên L5 và BOSS | Hình "đường cong méo theo tải"; với k = 1, kỳ vọng hai phương pháp **trùng nhau** (đã chứng minh ở Phase 7). Đây là một khẳng định cần nói rõ |
| E3 | **Phát hiện theo tải:** P_E(α) và AUC(α) cho mọi bộ phát hiện trong [01](./01_SPEC_STEGANALYSIS.md) §4–5, với LSBR và LSBM, trên cả hai nguồn | Bảng `detect_summary.csv`; hình P_E theo α, mỗi bộ phát hiện một đường |

Kỳ vọng cần kiểm chứng, không được viết sẵn như kết quả:
- LSBR bị RS, SPA, WS phát hiện tốt ngay ở α thấp;
- LSBM vô hiệu hóa PoV χ², RS, SPA, WS nhưng vẫn bị SPAM hoặc SRM phát hiện ở α cao.

**Điểm mấu chốt của bài:** cho biết C2 dời đường cong P_E lên bao nhiêu, đo **ở cùng α**.

## 5. RQ3 – Điểm làm việc và đa dạng ảnh bí mật (thí nghiệm E4, E5)

### 5.1 Các tập ảnh bí mật (E4)

| Tập | Mô tả | Lý do |
|---|---|---|
| S1 | `coins.png` **của MATLAB** (246×300; kịch bản A giữ nguyên, kịch bản B resize 156×156), lấy từ PF F1. Ảnh thay thế cũ chỉ dùng làm đối chứng | So được với bài báo gốc |
| S2 | Ảnh L5 làm ảnh bí mật, đổi kích thước 156×156 (giống lượt C của Phase 7) | Ảnh tự nhiên, đã có sẵn số liệu |
| S3 | Ảnh BOSS cắt giữa 156×156 | Ảnh xám tự nhiên chưa từng nén |
| S4 | Nhiễu đều (không nén được) | **Trường hợp xấu nhất:** C1 phải tự gửi ảnh thô, α không đổi |
| S5 | (tùy chọn) ảnh văn bản quét hoặc ảnh y tế có giấy phép dùng được | Ảnh nén rất tốt, cho cận trên của lợi ích |

**Với mỗi tập:** báo cáo **phân bố** tỷ lệ nén (trung vị, IQR, min/max) của zlib, lzma và png, cùng α tương ứng khi giấu vào ảnh phủ 256×256 RGB.

### 5.2 Quy đổi ra khả năng bị phát hiện (E5)
Ghép phân bố α của từng tập ảnh bí mật với đường cong P_E(α) của E3 (nội suy). Kết quả là **P_E kỳ vọng** khi gửi một ảnh lấy ngẫu nhiên từ tập đó.

Kiểm tra chéo bằng **ảnh stego thật** của pipeline ở các điểm làm việc, đúng tiêu chí ở [01](./01_SPEC_STEGANALYSIS.md) §3.4.

### 5.3 So sánh ghép cặp ở điểm làm việc (K3)
Dùng lại `full8000_png_matching_*` và `benchmark_results.csv`, ghép cặp theo `image_index` (dữ liệu đã có, không chạy lại):
- **kiểm định Wilcoxon cặp** cho PSNR và SSIM;
- cỡ hiệu ứng: trung vị chênh lệch kèm rank-biserial;
- khoảng tin cậy bootstrap.

Bổ sung P_E của SPAM tại hai điểm làm việc (0.99 LSBR và ≈ 0.66 LSBM).

## 6. RQ4 – Nguồn ảnh phủ (thí nghiệm E7)

1. **Ghi nhận:** cả 8000 ảnh L5 là tệp `.jpg`, tức ảnh phủ là **JPEG đã giải nén**. Đây là điều kiện cho tấn công JPEG compatibility (Fridrich, Goljan, Du 2001), vốn có thể phát hiện thay đổi rất nhỏ trong miền điểm ảnh. Phải nêu trong phần *threats to validity*.
2. **Đo ảnh hưởng:** so P_E giữa L5 và BOSS ở cùng α và cùng bộ phát hiện. Nếu L5 dễ phát hiện hơn hẳn thì kết luận chính của bài dựa trên BOSS.
3. **Tùy chọn (cổng G2):** ước lượng hệ số chất lượng JPEG của L5 để mô tả tập dữ liệu. Không cài đặt tấn công JPEG compatibility (ngoài phạm vi).
4. Kích thước khác nhau (L5 256×256 RGB, BOSS 512×512 xám) được chuẩn hóa bằng α. Nói rõ trong bài rằng P_E phụ thuộc kích thước ảnh.

## 7. RQ5 – Nhúng tuần tự hay rải ngẫu nhiên (thí nghiệm E6)

Pipeline (và nhiều khả năng cả bài báo gốc) nhúng **tuần tự từ đầu ảnh**. Với α < 1, phần đầu ảnh bị đổi còn phần cuối giữ nguyên, nên các bộ phát hiện cục bộ có thể bắt dễ hơn.

E6 so P_E giữa `sequential` và `random` ở α ∈ {0.10, 0.30, 0.50, 0.66}, cho cả LSBR và LSBM.

Kết quả của E6 quyết định có đề xuất "rải ngẫu nhiên theo khóa" làm khuyến nghị trong bài hay không. Đây chỉ là khuyến nghị, **không** sửa pipeline trong Phase 8.

## 8. Thống kê — `evaluation/stats.py`

| Việc | Phương pháp |
|---|---|
| Khoảng tin cậy của trung bình | Bootstrap percentile, B = 10 000, lấy mẫu lại theo ảnh phủ, seed cố định |
| So sánh ghép cặp | Wilcoxon signed-rank (`scipy.stats.wilcoxon`); cỡ hiệu ứng là trung vị chênh lệch kèm rank-biserial |
| Nhiều phép so sánh | Holm–Bonferroni trong từng họ giả thuyết (mỗi RQ là một họ) |
| P_E | Trung bình ± độ lệch chuẩn qua 10 lần chia (theo thông lệ ngành) |
| AUC | Bootstrap theo ảnh phủ, khoảng tin cậy 95 % |
| Báo cáo | Không dùng chữ "significant" nếu thiếu p đã hiệu chỉnh và cỡ hiệu ứng |

## 9. Bảng so sánh với các công trình khác

- Chỉ đưa vào bài báo những công trình **cùng bộ dữ liệu và cùng tải**, hoặc những công trình **chạy lại được**.
- Không chép số từ bài khác khi điều kiện đo khác nhau. Nếu vẫn cần nêu, đặt vào bảng riêng có ghi chú "điều kiện khác".
- Danh sách đọc (P7): các framework crypto–stego gần đây cùng hướng với bài gốc; các phương pháp nhúng thích nghi (HILL, WOW, S-UNIWARD) **chỉ để thảo luận**, vì đó là đóng góp A, nằm ngoài phạm vi.

## 10. Nguy cơ sai lệch (threats to validity) phải có trong bài

1. Không chạy lại được mã MATLAB của bài báo gốc; so sánh dựa trên các con số đã công bố.
2. Ảnh phủ L5 là JPEG đã giải nén (§6).
3. Không có CNN steganalysis, vì giới hạn phần cứng.
4. Thông điệp được mô phỏng bằng bit ngẫu nhiên (đã kiểm chứng ở [01](./01_SPEC_STEGANALYSIS.md) §3.4).
5. Lớp mật mã: khóa và IV xác định theo seed (để tái lập), dùng lại khóa dòng của Chaotic, CRC không xác thực. Các điểm này nằm ngoài phạm vi Phase 8 nhưng **phải** nêu là giới hạn.
6. Nén (C1) gây rò rỉ độ dài. Chưa đo, ghi là hướng nghiên cứu tiếp (đóng góp B).
7. Chỉ có một máy đo thời gian (i3-1005G1, có AES-NI).
8. Bản tái hiện Phase 1–7 dùng ảnh coins **thay thế** chứ không phải `coins.png` của MATLAB; mọi số Phase 5–7 phụ thuộc ảnh bí mật (bpp, k, tỷ lệ nén, PSNR) phải đọc kèm điểm này. Từ PF, số chính dùng ảnh MATLAB thật.
9. Hệ thống có các phép đổi kích thước R1–R4 ([00 §2](./00_SPEC_LECTURER_FEEDBACK.md)), đặc biệt R2 (phóng ảnh phủ 256 → 257 khi 3 LSB không đủ). PSNR so với ảnh đã phóng không so trực tiếp được với ảnh gốc; báo cáo thêm `psnr_orig` và `size_changed`.
