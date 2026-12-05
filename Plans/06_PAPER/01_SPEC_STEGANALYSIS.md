# 01 – Đặc tả: steganalysis hiện đại

> Thuộc [Phase 8](./README.md). Kế hoạch: [03](./03_IMPLEMENTATION_PLAN.md). Kiểm thử: [05](./05_TEST_RULES.md).

## 1. Vấn đề cần giải quyết

Phase 7 chỉ dùng **PoV χ²** (Westfeld–Pfitzmann) với ngưỡng cố định p > 0.95. Đánh giá này có ba lỗ hổng:

1. **PoV χ² chỉ nhạy với LSB replacement**, nên việc LSB matching "qua mặt" χ² gần như đã biết trước (Ker 2005). Đây chưa phải bằng chứng về độ an toàn.
2. **Chỉ có một ngưỡng và một mức tải.** Ngành steganalysis báo cáo **P_E hoặc AUC theo dải bpp**, không báo cáo "tỷ lệ bị gắn cờ" ở một điểm duy nhất.
3. **Không có bộ phát hiện học máy**, trong khi SPAM/SRM kết hợp ensemble classifier là chuẩn tối thiểu từ năm 2012.

## 2. Phạm vi

| Nhóm | Thành phần | Bắt buộc? |
|---|---|---|
| Mô phỏng nhúng | LSBR, LSBM ±1 theo α; vị trí tuần tự hoặc rải ngẫu nhiên; ảnh xám và RGB | Bắt buộc |
| Phát hiện chuyên biệt cho LSBR | PoV χ² (giữ để nối với Phase 7), **RS**, **SPA**, **WS** | Bắt buộc |
| Phát hiện chuyên biệt cho LSBM | **HCF-COM có hiệu chỉnh** (Ker 2005), **ALE** (Zhang–Cox–Doërr 2007) | Bắt buộc |
| Đặc trưng + phân lớp | **SPAM-686** (bậc 2, T = 3) + **FLD ensemble** | Bắt buộc |
| Đặc trưng giàu | **SRMQ1** (ảnh xám) / **SCRMQ1** (ảnh màu), chỉ trên tập con | Nên có, xem cổng G2 |
| CNN (SRNet, …) | | **Ngoài phạm vi**. Máy chỉ có CPU i3 2 nhân; ghi vào nguy cơ sai lệch |
| Thông điệp thật | Chạy lại pipeline thật ở các điểm làm việc để đối chiếu với mô phỏng | Bắt buộc (R-P8-SIM-6) |

## 3. Bộ mô phỏng nhúng — `evaluation/embed_sim.py`

### 3.1 Vì sao cần mô phỏng
Steganalysis cần **nhiều mức α** trên **cùng ảnh phủ**. Pipeline thật chỉ cho đúng một α cho mỗi ảnh bí mật. Bản mã của AES, 3DES và Chaotic có phân bố gần đều, nên thông điệp được mô phỏng bằng **bit ngẫu nhiên đều**. Giả định này phải được **kiểm chứng** (§3.4).

### 3.2 Giao diện

```text
simulate(cover: uint8 (H,W) hoặc (H,W,3), alpha: float, method: "lsbr"|"lsbm",
         location: "sequential"|"random", rng: np.random.Generator) -> stego (cùng shape, uint8)
```

- `n_changes_target`: số giá trị kênh được dùng = `round(α · N)`, với N là tổng số giá trị kênh.
- `sequential`: lấy N giá trị đầu theo thứ tự trải phẳng **giống `lsb.embed`** (RGB xen kẽ, theo hàng). Bỏ qua header 16 byte: header chỉ chiếm 128 giá trị đầu, ảnh hưởng không đáng kể; ghi rõ trong bài.
- `random`: chọn vị trí bằng hoán vị ngẫu nhiên có khóa (`rng.permutation`).
- `lsbr`: đặt LSB bằng bit thông điệp.
- `lsbm`: nếu LSB đã khớp thì giữ nguyên; nếu không thì ±1 ngẫu nhiên, ở biên 0 hoặc 255 thì chỉ đi một hướng. Đây đúng là quy tắc của `src/improvements/lsb_matching._pm1`, và test phải chứng minh hai cách cho cùng kết quả.
- Chỉ xét k = 1, tức α ≤ 1 (giống mọi điểm làm việc của bài). OPAP ở k = 2, 3 không nằm trong lưới steganalysis: ở tải đó mọi bộ phát hiện đều gần hoàn hảo; ghi chú trong bài.
- **Vectorized hoàn toàn**, không có vòng lặp Python trên điểm ảnh (giống luật AST của Phase 7).

### 3.3 Lưới tham số (đặt trong `configs/paper.yaml`)

| Tham số | Giá trị đề xuất | Ghi chú |
|---|---|---|
| `alpha_grid` | 0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.66, 0.99 | 0.66 và 0.99 là hai điểm làm việc của bài |
| `methods` | lsbr, lsbm | |
| `locations` | sequential (chính), random (thí nghiệm E6) | |
| `seed_embed` | cố định, cộng thêm `image_id` | Tái lập được |

### 3.4 Kiểm chứng giả định "bản mã ≈ bit ngẫu nhiên"
Lấy 1000 ảnh L5 với AES. So sánh **đặc trưng SPAM** và **p̂ của WS** giữa hai loại ảnh stego:
- stego của **pipeline thật** (run_pipeline_ext, none + replacement và png + matching);
- stego **mô phỏng** ở cùng α và cùng cách chọn vị trí.

Tiêu chí: chênh lệch P_E giữa hai cách nằm trong khoảng tin cậy 95 % của 10 lần chia train/test. Nếu không đạt thì mọi thí nghiệm ở điểm làm việc phải dùng ảnh stego thật.

## 4. Bộ phát hiện chuyên biệt — `evaluation/targeted.py`

> **Thứ tự làm:** RS, SPA, WS được cài ở giai đoạn PF ([00 F3](./00_SPEC_LECTURER_FEEDBACK.md)) để bổ sung chỉ số cho bảng ablation; HCF-COM, ALE làm ở P2; đối chiếu Aletheia ở P4. Kết quả dùng RS/SPA/WS trước P4 phải ghi "chưa đối chiếu cài đặt tham chiếu".

Mỗi hàm nhận ảnh (xám hoặc RGB) và trả **điểm số** (càng lớn càng có khả năng là stego). RS, SPA, WS trả thêm **ước lượng p̂**. Với ảnh RGB, mặc định tính trên từng kênh rồi **lấy trung bình p̂**; có cấu hình để thử phương án gộp ba kênh.

| Hàm | Phương pháp | Tài liệu | Đầu ra |
|---|---|---|---|
| `pov_chi2` | Dùng lại `src.improvements.steganalysis.pov_chi_square_pvalue` (không sao chép) | Westfeld–Pfitzmann 1999 | p-value |
| `rs` | RS analysis, mặt nạ [0 1 1 0], nhóm 2×2 | Fridrich, Goljan, Du 2001 | p̂ |
| `spa` | Sample Pair Analysis | Dumitrescu, Wu, Wang 2003 | p̂ |
| `ws` | Weighted Stego-image, bộ dự đoán và trọng số theo bản sửa đổi | Fridrich–Goljan 2004; Ker–Böhme 2008 | p̂ |
| `hcf_com` | Tâm khối của hàm đặc trưng histogram, hiệu chỉnh bằng ảnh thu nhỏ, dạng adjacency | Harmsen–Pearlman 2003; Ker 2005 | điểm |
| `ale` | Biên độ của cực trị cục bộ trên histogram | Zhang, Cox, Doërr 2007 | điểm |

**Thước đo cho bộ ước lượng p̂:**
- bias (lệch hệ thống) và MAE (sai số tuyệt đối trung bình) so với α thật;
- dùng p̂ làm điểm số để tính **AUC và P_E**.

**Đối chiếu với cài đặt tham chiếu:** chạy cùng ảnh qua Aletheia (giấy phép MIT; có RS và SPA). Ngưỡng chấp nhận nằm ở R-P8-TGT-4. WS, HCF-COM và ALE không có trong Aletheia, nên kiểm bằng **ảnh tổng hợp biết trước α** (§R-P8-TGT-1..3).

## 5. Đặc trưng và bộ phân lớp

### 5.1 SPAM-686 — `evaluation/features_spam.py`
- Dùng **SPAM bậc hai**, T = 3, gộp 8 hướng thành trung bình 2 nhóm (ngang/dọc và chéo). Kết quả **686 chiều** (Pevný, Bas, Fridrich 2010).
- Với RGB: tính trên từng kênh rồi **nối lại** (3 × 686 = 2058 chiều). Ghi trong bài đây là lựa chọn đơn giản; mô hình màu chuẩn là SCRMQ1.
- Vectorized bằng NumPy. Lưu đặc trưng dạng `float32` (định dạng `.npz` hoặc `.npy` memmap) trong `data/features/` (không commit).

### 5.2 SRMQ1 / SCRMQ1 — `evaluation/features_srm.py` (cổng G2)
- **Phương án ưu tiên:** gọi bộ trích đặc trưng của Aletheia qua một adapter, chạy trong venv riêng (`.venv-ref`), rồi xuất ra `.npy`.
- **Phương án dự phòng:** tự cài đặt SRMQ1 bằng numba.
- Chỉ chạy trên **tập con**: 1000 ảnh phủ phân tầng của L5 (tái dùng `--stride 8`) và 2000 ảnh BOSS, với α ∈ {0.10, 0.30, 0.50, 0.66, 0.99}.
- Thời gian trích đặc trưng mỗi ảnh **đo ở spike P1**. Nếu tổng thời gian dự kiến vượt khoảng 48 giờ máy, thu nhỏ tập con hoặc bỏ SRM (ghi vào nguy cơ sai lệch).

### 5.3 FLD ensemble — `evaluation/ensemble.py`
- Cài đặt theo Kodovský, Fridrich, Holub 2012:
  - bộ học cơ sở là Fisher Linear Discriminant trên không gian con ngẫu nhiên kích thước d_sub;
  - số bộ học L chọn tự động bằng **lỗi out-of-bag (OOB)**, nhưng có cấu hình để cố định;
  - kết hợp bằng biểu quyết đa số;
  - điểm số liên tục = tổng phiếu (dùng để vẽ ROC).
- Đối chiếu với `e4s` của Aletheia trên cùng đặc trưng: P_E chênh không quá 0.02 (R-P8-CLF-4).

## 6. Giao thức đánh giá — `evaluation/protocol.py`

1. **Chia theo ảnh phủ:** cặp (cover, stego) của cùng một ảnh luôn nằm cùng phía train hoặc test. Chia 50/50, **10 lần** với seed cố định. Phân tầng theo lớp và split của L5.
2. **Mỗi tổ hợp** (nguồn ảnh × phương pháp × α × vị trí × bộ phát hiện): báo cáo **P_E trung bình ± độ lệch chuẩn** qua 10 lần chia và **AUC** (khoảng tin cậy bootstrap 95 %).
3. **Bộ phát hiện chuyên biệt không cần huấn luyện**, nhưng ngưỡng cho P_E vẫn chọn trên phần train và đánh giá trên phần test, để so sánh công bằng với bộ phân lớp.
4. **PoV χ²** báo cáo cả hai: tỷ lệ gắn cờ ở p > 0.95 (để nối với Phase 7) và P_E/AUC.
5. **Ảnh phủ sạch** tham gia ở mọi tổ hợp, nên tỷ lệ báo nhầm luôn có sẵn.

## 7. Định dạng đầu ra

| Tệp | Nội dung |
|---|---|
| `results/paper/targeted_scores.csv` | Một dòng cho mỗi (image_id, source, method, alpha, location, detector): score, p_hat, is_stego |
| `results/paper/detect_summary.csv` | Một dòng cho mỗi tổ hợp: P_E_mean, P_E_std, AUC, AUC_lo, AUC_hi, n_cover, n_splits |
| `results/paper/*_manifest.json` | Theo `scripts/make_manifest.py` (commit, cấu hình kèm SHA-256, phiên bản thư viện, CPU) |
| `data/features/<source>_<feat>_<method>_<alpha>_<loc>.npy` | Đặc trưng (không commit) |

## 8. Rủi ro và cách xử lý

| Rủi ro | Xử lý |
|---|---|
| Cài đặt RS, SPA hoặc WS sai một chi tiết nhỏ, khiến bộ phát hiện yếu đi và kết quả có lợi cho mình | Kiểm bằng ảnh tổng hợp biết α + đối chiếu Aletheia + so định tính với kết quả đã công bố |
| SRM quá chậm trên CPU | Cổng G2: thu nhỏ tập con hoặc chỉ dùng SPAM; ghi rõ trong bài |
| Ảnh L5 là JPEG đã giải nén, nên steganalysis có thể dễ một cách bất thường | Chạy song song trên BOSS (RQ4); báo cáo riêng từng nguồn; xem [02](./02_SPEC_FAIR_COMPARISON.md) §6 |
| Rò dữ liệu giữa train và test | Chia theo `image_id`; có test riêng R-P8-CLF-3 |
| Đặc trưng chiếm nhiều dung lượng đĩa | float32, không lưu ảnh stego, trích đặc trưng ngay khi tạo; ước tính dung lượng ở spike P1 |
