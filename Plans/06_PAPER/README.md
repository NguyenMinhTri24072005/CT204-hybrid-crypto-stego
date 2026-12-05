# 06 – Phase 8: Chuẩn hóa đánh giá để viết bài báo tạp chí

Phase 7 (C1 nén + C2 LSB matching) đã xong và được nghiệm thu ở mức đồ án. Phase 8 **không thêm tính năng cho ứng dụng**. Nó nâng cách **đánh giá** lên chuẩn mà reviewer ngành steganography/steganalysis đòi hỏi, để viết một bài báo tạp chí.

## Mục tiêu và các quyết định đã chốt (05/12/2026)

| Mã | Quyết định | Nguồn |
|---|---|---|
| Q1 | Mục tiêu: **bài báo tạp chí** (tiếng Anh) | Chủ dự án |
| Q2 | Phạm vi kỹ thuật: **(a) steganalysis hiện đại** và **(b) so sánh công bằng** | Chủ dự án |
| Q3 | **Ngoài phạm vi Phase 8:** sửa lớp mật mã (IV/nonce ngẫu nhiên, AES-GCM, đệm độ dài), đóng góp mới A (nén + giấu tin thích nghi STC/HILL) và B (đo rò rỉ độ dài do nén) | Chủ dự án không chọn |
| Q4 | Bài báo đóng khung là **"tái hiện có phản biện + đánh giá lại công bằng"**; C1/C2 là phần khắc phục được đánh giá nghiêm ngặt | Đề xuất của Claude Code, xem cổng G3 |
| Q5 | `results/single/*` và `Reports/Final/*` đã được khôi phục về bản commit trước khi lập phase này | Chủ dự án |
| Q6 | Nhận xét của giảng viên sau buổi báo cáo (N1 thiếu bảng so sánh từng đề xuất, N2 chỉ số đánh giá ít, N3 so với tác giả chưa công bằng, N4 chưa nói rõ reshape) được xử lý ở **giai đoạn PF, ưu tiên cao nhất**, làm ngay sau P0 và trước P1. PF chỉ cần dữ liệu L5 đã có, không cần BOSSbase | Giảng viên; chủ dự án yêu cầu đưa vào plan |

> **Cảnh báo về độ mới (cổng G3):** với tạp chí, C1 và C2 là kỹ thuật đã biết (OPAP 2004, LSB matching 2005). Nếu chỉ có (a) và (b), bài có khả năng cao bị đánh giá "đóng góp chưa đủ". Vì vậy plan đặt **cổng quyết định G3** sau khi có số liệu P5: hoặc chọn venue nhận bài tái hiện/đánh giá, hoặc mở thêm A hay B thành Phase 9.

## Câu hỏi nghiên cứu (RQ) mà Phase 8 phải trả lời bằng số liệu

| RQ | Câu hỏi | Spec |
|---|---|---|
| RQ1 | Bản tái hiện khớp Bảng 2 của bài báo gốc tới mức nào, khi có **khoảng tin cậy** và **đúng đối tượng đo**? | [02](./02_SPEC_FAIR_COMPARISON.md) §3 |
| RQ2 | Ở **cùng tải nhúng**, LSB matching (C2) khó phát hiện hơn LSB replacement bao nhiêu, theo các bộ phát hiện hiện đại (P_E, AUC theo bpp)? | [01](./01_SPEC_STEGANALYSIS.md), [02](./02_SPEC_FAIR_COMPARISON.md) §4 |
| RQ3 | Nén (C1) dịch **điểm làm việc** (bpp) bao nhiêu, trên **nhiều loại ảnh bí mật**, và phần lợi đó quy ra bao nhiêu P_E? | [02](./02_SPEC_FAIR_COMPARISON.md) §5 |
| RQ4 | Kết luận có còn đúng trên **ảnh phủ chưa từng nén** (BOSSbase), so với Linnaeus 5 (ảnh JPEG đã giải nén)? | [02](./02_SPEC_FAIR_COMPARISON.md) §6 |
| RQ5 | Cách nhúng **tuần tự** (giống pipeline và bài báo gốc) ảnh hưởng thế nào so với nhúng **rải ngẫu nhiên**? | [02](./02_SPEC_FAIR_COMPARISON.md) §7 |

PF trả lời sớm một phần RQ1 (đối chiếu với ảnh coins MATLAB thật), RQ3 (tỷ lệ nén của coins MATLAB) và cho bảng ablation từng đề xuất ở điểm làm việc (K3). RQ2, RQ4, RQ5 vẫn chờ P2–P5.

## Danh mục tài liệu

| Thứ tự đọc | Tệp | Nội dung |
|---|---|---|
| 0 | [00_SPEC_LECTURER_FEEDBACK.md](./00_SPEC_LECTURER_FEEDBACK.md) | **Đọc trước.** Phân tích 4 nhận xét của giảng viên (N1–N4) kèm bằng chứng trong mã và số liệu; các bản sửa F1–F7 (coins MATLAB thật, ablation 4 ô, chỉ số KL/hiệu suất nhúng/RS/SPA/WS, bảng ablation, nguyên tắc công bằng, minh bạch reshape R1–R4, cập nhật báo cáo; phần slide đã bỏ); tiêu chí hoàn thành giai đoạn PF |
| 1 | [01_SPEC_STEGANALYSIS.md](./01_SPEC_STEGANALYSIS.md) | Bộ mô phỏng nhúng, bộ phát hiện chuyên biệt (RS, SPA, WS, HCF-COM, ALE, PoV χ²), đặc trưng SPAM/SRM, ensemble classifier, giao thức P_E/AUC |
| 2 | [02_SPEC_FAIR_COMPARISON.md](./02_SPEC_FAIR_COMPARISON.md) | Nguyên tắc so sánh công bằng, các thí nghiệm E1–E7, thống kê, cách đối chiếu với tác giả gốc, nguy cơ sai lệch |
| 3 | [03_IMPLEMENTATION_PLAN.md](./03_IMPLEMENTATION_PLAN.md) | Kế hoạch P0 → PF → P1 → P7, tệp tạo mới, cổng quyết định G1–G3, ước lượng công sức |
| 4 | [04_CHECKLIST.md](./04_CHECKLIST.md) | Checklist tiến độ, đánh dấu `[x]` kèm ngày và commit |
| 5 | [05_TEST_RULES.md](./05_TEST_RULES.md) | Quy tắc kiểm thử và nghiệm thu (mã R-P8-*) |

## Nguyên tắc chung

1. **Đóng băng mã cũ.** Không sửa lõi Phase 1–4 (danh sách ở `05_IMPROVEMENTS/README.md`) và không sửa module Phase 7 (`src/improvements/*`, `scripts/run_improvements_*.py`, `configs/improvements.yaml`). Mốc so sánh là tag `v1.0-baseline` cộng một tag mới cho Phase 7, tạo ở P0.
2. **Mã mới nằm riêng:**
   - mã đánh giá: `SOURCES/evaluation/` (gói riêng, **nằm ngoài `src/`**: `src/` là mã ứng dụng được đóng gói `.exe`; `evaluation/` chỉ đo nó. Phụ thuộc một chiều: `evaluation/` và `scripts/paper/` được import `src/`, còn `src/` không bao giờ import `evaluation/` hay `scripts/`, có test kiểm tra);
   - script: `SOURCES/scripts/paper/`;
   - cấu hình: `SOURCES/configs/paper.yaml`;
   - test: `SOURCES/tests/test_paper_*.py`;
   - kết quả: `SOURCES/results/paper/`;
   - đặc trưng lớn (không commit): `SOURCES/data/features/`.
3. **Không hard-code tham số.** Lưới bpp, seed, số lần chia train/test, số mẫu bootstrap đều nằm trong `configs/paper.yaml`.
4. **Mọi con số trong bài báo truy được về CSV kèm manifest.** Notebook và script vẽ hình chỉ đọc `results/`. Không sửa tay số liệu.
5. **Không ghi đè kết quả Phase 1–7** trong `results/` (đặc biệt `benchmark_*.csv`, `improvements/*`, `baseline_rerun/*`).
6. **Không tự ý commit, tag hay push.** Chỉ làm khi chủ dự án yêu cầu.
7. Môi trường: `SOURCES/.venv` (Python 3.12). Nếu cần công cụ tham chiếu nặng (Aletheia), dùng **venv riêng** và không đưa vào `requirements.txt` của ứng dụng.

## Thuật ngữ bổ sung (so với Phase 7)

| Ký hiệu | Nghĩa |
|---|---|
| α | Tải nhúng tương đối (bpp) = số bit thông điệp / số giá trị kênh của ảnh phủ |
| LSBR / LSBM | LSB replacement / LSB matching ±1 |
| P_FA, P_MD | Tỷ lệ báo nhầm / tỷ lệ bỏ sót của bộ phát hiện |
| P_E | min over ngưỡng của (P_FA + P_MD)/2, chuẩn của ngành steganalysis. P_E = 0.5 là đoán mò |
| AUC | Diện tích dưới đường ROC |
| p̂ | Ước lượng độ dài thông điệp của bộ phát hiện chuyên biệt (RS, SPA, WS) |
| Nguồn ảnh phủ | `L5` = Linnaeus 5 (JPEG đã giải nén, RGB 256×256); `BOSS` = BOSSbase 1.01 (xám 512×512, chưa từng nén) |
| Điểm làm việc | bpp thực tế khi gửi một ảnh bí mật cụ thể qua pipeline (vd 0.99 bpp khi không nén, ≈ 0.66 bpp khi nén png với ảnh coins) |
