# 05 – Quy tắc kiểm thử và nghiệm thu Phase 8

Áp dụng trước mỗi commit của PF và P2–P7. Quy tắc chung (chạy trong `SOURCES/` bằng `.venv`, test tất định, không ghi vào `results/` chính thức, test cần dữ liệu thì đánh dấu `slow` và `skipif`) **giữ nguyên** như `05_IMPROVEMENTS/05_TEST_RULES.md` §0.

```powershell
.\.venv\Scripts\pytest.exe tests/test_paper_*.py -q -m "not slow"
```
```powershell
.\.venv\Scripts\pytest.exe -q
```

## R-P8-REG – Hồi quy

| Mã | Quy tắc |
|---|---|
| R-P8-REG-1 | Toàn bộ test Phase 1–7 (712) vẫn qua |
| R-P8-REG-2 | `git diff --stat v1.0-baseline -- <tệp lõi>` rỗng (giống R-REG-3); `git diff --stat v2.0-improvements -- src/improvements scripts/run_improvements_*.py configs/improvements.yaml` rỗng |
| R-P8-REG-3 | Không script nào của Phase 8 ghi vào `results/` ngoài `results/paper/`. Test kiểm tra bằng cách chạy script với `--out tmp_path` và quét các đường dẫn ghi |

## R-P8-FB – Giai đoạn PF

Giai đoạn PF ([spec 00](./00_SPEC_LECTURER_FEEDBACK.md)) dùng các quy tắc dưới đây, cộng R-P8-TGT-1..2, R-P8-CLF-3, R-P8-CLF-5 và R-P8-STAT-* (các module tương ứng được làm sớm ở PF).

| Mã | Quy tắc |
|---|---|
| R-P8-FB-1 | **Hồi quy:** chạy `run_ablation.py` với ảnh bí mật cũ (`data/sample/secret.png`, 156×156), các ô và tham số giống Phase 5/7, trên một tập con (vd `--stride 400`, 20 ảnh). Mọi cột có trong `benchmark_results.csv` / `improvements_results.csv` (trừ cột thời gian) **bằng nhau**: cột số nguyên bằng tuyệt đối, cột thực sai lệch ≤ 1e-9. Mọi lượt có `recovered == secret` |
| R-P8-FB-2 | **Không động vào dữ liệu cũ:** `configs/default.yaml`, `configs/improvements.yaml`, `data/sample/secret.png` có SHA-256 không đổi trước và sau khi chạy; mọi tệp ghi ra nằm dưới `results/paper/feedback/` (test chạy với `--out-dir tmp_path`). `secret_provenance.json` có SHA-256, kích thước, nguồn của ảnh coins MATLAB. Ngắt giữa chừng rồi chạy lại thì không trùng dòng, không thiếu dòng |
| R-P8-FB-3 | **Chỉ số mới:** `kl_hist(a, a) == 0`; `kl_hist ≥ 0`, không phải NaN/vô cùng khi histogram có bin rỗng. `embed_eff` đúng trên ví dụ tính tay (số bit và số giá trị bị đổi đã biết). `psnr_orig` bằng vô cùng (hoặc giá trị chặn đã quy ước) khi stego trùng ảnh phủ và không có R2; khi có R2 thì kích thước đầu vào được thu về 256×256 bằng `INTER_AREA`. `size_changed` đúng khi và chỉ khi stego khác 256×256 |
| R-P8-FB-4 | **Bảng ablation:** `ablation_B.csv` đủ 4 ô × 3 thuật toán × mọi hàng chỉ số ở spec 00 F4; mỗi ô của TH đến +C1+C2 có `n` và khoảng tin cậy; ô +C1, +C2, +C1+C2 có chênh lệch so với TH và p đã hiệu chỉnh Holm; mọi ô BB có số liệu đều có nhãn mức khớp. `ablation_A.csv` ghi "1 ảnh minh họa" khi không có AB-A8000. Tệp `.tex` sinh lại từ CSV cho ra nội dung giống hệt |
| R-P8-FB-5 | **Báo cáo và slide:** có bảng R1–R4 và câu BM-01 đã sửa; không còn "347" ở chỗ nói về toàn bộ bộ test; mọi số trong các mục mới truy được về một ô CSV kèm manifest; bảng kết quả dùng RS/SPA/WS ghi "chưa đối chiếu cài đặt tham chiếu" cho tới khi xong P4. Báo cáo biên dịch được với 0 lỗi trong bản sao tạm |

## R-P8-SIM – Mô phỏng nhúng

| Mã | Quy tắc |
|---|---|
| R-P8-SIM-1 | Số vị trí được dùng đúng bằng `round(α·N)`; vị trí ngoài vùng dùng **không đổi** |
| R-P8-SIM-2 | LSBR: chỉ bit thấp nhất thay đổi; số giá trị bị đổi xấp xỉ `α·N/2` (bit ngẫu nhiên), trong khoảng 4σ của phân phối nhị thức |
| R-P8-SIM-3 | LSBM: `abs(stego − cover) ≤ 1`; ở 0 và 255 không bị tràn; LSB tại vị trí dùng bằng bit thông điệp |
| R-P8-SIM-4 | `sequential`: tập vị trí trùng thứ tự trải phẳng của `lsb.embed` (bỏ qua header). LSBM dùng cùng quy tắc như `lsb_matching._pm1`: với cùng bit và cùng rng thì kết quả **giống hệt** |
| R-P8-SIM-5 | Tất định theo seed; ảnh đầu vào không bị sửa; chạy được với ảnh xám và RGB; không có vòng lặp Python trên điểm ảnh (luật AST) |
| R-P8-SIM-6 | (slow) Kiểm chứng spec 01 §3.4 trên tập nhỏ: P_E của mô phỏng và của pipeline thật chênh nhau trong khoảng tin cậy |

## R-P8-TGT – Bộ phát hiện chuyên biệt

TGT-1..2 (RS, SPA, WS) kiểm ở PF; TGT-3 ở P2; TGT-4 ở P4.

| Mã | Quy tắc |
|---|---|
| R-P8-TGT-1 | Với ảnh tự nhiên tổng hợp có sẵn trong test (vd `skimage.data` camera, coins) cộng LSBR ở α ∈ {0, 0.25, 0.5, 1}: p̂ của RS, SPA, WS có sai số tuyệt đối không quá 0.1 (ngưỡng ban đầu, chốt lại sau P4) và **tăng đơn điệu** theo α |
| R-P8-TGT-2 | Với ảnh phủ sạch, giá trị trung bình của p̂ gần 0 (\|p̂\| ≤ 0.05 trên ảnh mẫu) |
| R-P8-TGT-3 | HCF-COM và ALE: điểm số trung bình của ảnh LSBM ở α = 1 lớn hơn của ảnh phủ sạch trên tập ảnh mẫu (đúng chiều). PoV χ² gọi đúng hàm của Phase 7 (kiểm bằng `is`/import, không sao chép mã) |
| R-P8-TGT-4 | (slow, cần `.venv-ref`) RS và SPA: hệ số tương quan p̂ với Aletheia ≥ 0.99 và sai số tuyệt đối trung vị ≤ 0.01 trên 200 ảnh |

## R-P8-FEAT – Đặc trưng

| Mã | Quy tắc |
|---|---|
| R-P8-FEAT-1 | SPAM: ảnh xám cho 686 chiều, ảnh RGB cho 2058 chiều; giá trị không âm; mỗi khối ma trận đồng xuất hiện có tổng bằng 1 (sai số 1e-9) |
| R-P8-FEAT-2 | Tất định; ảnh hằng số cho vector đã biết trước (chỉ ô hiệu 0 khác 0) |
| R-P8-FEAT-3 | (slow, nếu có tham chiếu) So với cài đặt tham chiếu trên 20 ảnh: sai số tuyệt đối tối đa ≤ 1e-6 |

## R-P8-CLF – Bộ phân lớp và giao thức

| Mã | Quy tắc |
|---|---|
| R-P8-CLF-1 | Dữ liệu tổng hợp tách được tuyến tính cho P_E ≤ 0.01; hai lớp cùng phân phối cho P_E trong khoảng [0.45, 0.55] |
| R-P8-CLF-2 | Tất định theo seed; chọn L bằng OOB dừng được; điểm số đơn điệu theo số phiếu |
| R-P8-CLF-3 | **Không rò dữ liệu:** mọi lần chia, tập `image_id` của train và test không giao nhau; cover và stego của cùng ảnh luôn ở cùng phía |
| R-P8-CLF-4 | (slow, cần `.venv-ref`) Trên cùng đặc trưng, \|P_E của mình − P_E của `e4s`\| ≤ 0.02 |
| R-P8-CLF-5 | P_E = min over ngưỡng của (P_FA + P_MD)/2, kiểm bằng ví dụ tính tay; AUC khớp `sklearn.metrics.roc_auc_score` nếu đã có sklearn, nếu không thì so với cách tính trapezoid viết tay |

## R-P8-STAT – Thống kê

| Mã | Quy tắc |
|---|---|
| R-P8-STAT-1 | Bootstrap tất định theo seed; với mẫu chuẩn lớn, khoảng tin cậy phủ giá trị thật khoảng 95 % (mô phỏng 200 lần, chấp nhận 90–99 %) |
| R-P8-STAT-2 | Wilcoxon và Holm khớp kết quả tính tay hoặc `scipy` trên ví dụ nhỏ |
| R-P8-STAT-3 | Mọi bảng tổng hợp có cột `n` và cột khoảng tin cậy; không có ô thiếu khoảng tin cậy |

## R-P8-ACC – Nghiệm thu cuối

| Mã | Quy tắc |
|---|---|
| R-P8-ACC-1 | Mỗi con số trong bản thảo truy được về một ô CSV trong `results/paper/` (hoặc CSV Phase 5–7) có manifest. Danh sách truy vết nằm trong `Reports/Paper/tools/out/numbers.json` |
| R-P8-ACC-2 | Chạy lại notebook và script vẽ hình từ CSV cho ra số và hình giống hệt; notebook không ghi vào `results/` |
| R-P8-ACC-3 | Mọi so sánh có trong bài đều tuân theo nguyên tắc ở spec 02 §2: không có bảng nào trộn K1, K2, K3 |
| R-P8-ACC-4 | Mục threats to validity có đủ 9 điểm ở spec 02 §10 |
| R-P8-ACC-5 | Bản thảo biên dịch được với 0 lỗi, 0 tham chiếu thiếu (biên dịch trong bản sao tạm) |
