# 03 – Kế hoạch triển khai Phase 8 (P0 → P7)

> Dựa trên: [00_SPEC_LECTURER_FEEDBACK](./00_SPEC_LECTURER_FEEDBACK.md) · [01_SPEC_STEGANALYSIS](./01_SPEC_STEGANALYSIS.md) · [02_SPEC_FAIR_COMPARISON](./02_SPEC_FAIR_COMPARISON.md)
> Theo dõi: [04_CHECKLIST](./04_CHECKLIST.md) · Nghiệm thu: [05_TEST_RULES](./05_TEST_RULES.md)

## Tổng quan

```text
P0 Đóng Phase 7 + mốc ─► PF Sửa theo nhận xét giảng viên (ablation, coins MATLAB, RS/SPA/WS, KL, reshape)
   ─► P1 Dữ liệu BOSS + spike đo năng lực máy ─► [G1]
   ─► P2 Mô phỏng nhúng + HCF-COM/ALE ─┐
   ─► P3 SPAM + ensemble ───────────────┴─► P4 Kiểm chứng ─► [G2]
   ─► P5 Chạy thí nghiệm E1–E7 ─► P6 Phân tích, hình, bảng ─► [G3] ─► P7 Bản thảo bài báo
```

- **PF ưu tiên cao nhất:** trả lời trực tiếp 4 nhận xét của giảng viên; chỉ cần dữ liệu L5 và ảnh coins MATLAB, không cần BOSSbase.
- PF làm luôn ba phần nền mà các giai đoạn sau dùng lại: `targeted.py` (RS, SPA, WS), `protocol.py`, `stats.py`. Vì vậy P2, P3 nhẹ đi.
- P2 và P3 **độc lập** (khác tệp), làm song song được.
- E1 (đối chiếu Bảng 2) dùng `stats.py` từ PF, nên chạy được ngay sau PF.

| Giai đoạn | Đầu ra chính | Thời gian làm (gồm viết code và kiểm chứng) | Thời gian máy |
|---|---|---|---|
| P0 | Phase 7 đóng sổ, tag mốc, khung `configs/paper.yaml`, `.gitignore` | 0.5 buổi | — |
| PF | Ablation 4 ô × 3 thuật toán với coins MATLAB; RS/SPA/WS, KL, hiệu suất nhúng; bảng ablation A/B; mục reshape và so sánh công bằng trong báo cáo và slide | 2–3 ngày (code chỉ số rẻ: 0.5–1 ngày) | **≈ 2–2.5 giờ** (AB-B + AB-A1) |
| P1 | BOSSbase đã kiểm, danh sách SHA-256, báo cáo spike | 0.5–1 ngày | vài giờ |
| P2 | `embed_sim.py`, HCF-COM, ALE, test | 1–2 ngày | — |
| P3 | `features_spam.py`, `ensemble.py`, test | 1.5–2 ngày | — |
| P4 | Báo cáo kiểm chứng (mô phỏng so với thật; đối chiếu Aletheia) | 1 ngày | vài giờ |
| P5 | `results/paper/*.csv` kèm manifest | 1 ngày viết script | **đo ở P1**, ước tính 1–3 ngày máy cho SPAM |
| P6 | `notebooks/paper_analysis.ipynb`, hình và bảng (tiếng Anh) | 2 ngày | — |
| P7 | Khung bản thảo LaTeX tiếng Anh, related work, gói tái lập | 5–10 ngày | — |

Quy ước commit: `feat(paper-P2): ...`, chỉ commit khi chủ dự án yêu cầu; ghi hash vào checklist.

---

## P0 – Đóng Phase 7 và chốt mốc

1. Đánh dấu các mục Phase 7 đã xong nhưng chưa tick:
   - `02_EXECUTION_PLAN_AND_ROLES.md`: Chặng 1–4;
   - `05_IMPROVEMENTS/01_SPEC_COMPRESSION.md` §tiêu chí, `02_SPEC_LSB_MATCHING.md` §tiêu chí. Mỗi mục ghi bằng chứng là tên test hoặc tên CSV.
2. **R-INT-4** (chủ dự án): thử tay đủ luồng demo trên giao diện, gồm cả bước "sai khóa với png + matching". Ghi kết quả vào `05_IMPROVEMENTS/test_reports/`.
3. Thư mục làm việc sạch: các tệp chưa theo dõi (`Docs/Latex/`, `textbook/`, `texput.log`, `SOURCES/data/sample/secret_matlab_coins.png`) được chủ dự án quyết định commit, bỏ qua hay xóa.
4. Chạy lại toàn bộ test hiện có (712), phải qua hết.
5. Tag `v2.0-improvements` trên commit đóng Phase 7 (chủ dự án duyệt). Kể từ đây, `src/improvements/*` thuộc phần đóng băng.
6. Thêm `data/features/` và `data/bossbase/` vào `SOURCES/.gitignore`. Tạo khung `configs/paper.yaml` (lưới α, seed, số lần chia, B bootstrap, đường dẫn).

**Xong khi:** checklist P0 tick đủ; `git status` sạch; tag đã tạo.

## PF – Sửa theo nhận xét giảng viên

Spec: [00_SPEC_LECTURER_FEEDBACK](./00_SPEC_LECTURER_FEEDBACK.md). Thứ tự làm:

| Bước | Việc | Tệp / đầu ra | Bản sửa |
|---|---|---|---|
| PF-1 | Khung `evaluation/` (`__init__`, `config.py`); `configs/paper.yaml` có mục `feedback` (đường dẫn coins MATLAB, kích thước kịch bản B, danh sách ô ablation, seed bootstrap, B = 10 000) | `evaluation/config.py` | — |
| PF-2 | Ghi nguồn gốc và SHA-256 của coins MATLAB; đo lại tỷ lệ nén **bằng pipeline** (gồm byte mã codec) | `scripts/paper/secret_provenance.py` → `results/paper/feedback/secret_provenance.json` | F1 |
| PF-3 | RS, SPA, WS + KL + hiệu suất nhúng + `psnr_orig` | `evaluation/targeted.py`, `evaluation/distortion.py`; test R-P8-TGT-1..2, R-P8-FB-3 | F3, F6 |
| PF-4 | `protocol.py` (P_E, AUC, chia theo ảnh phủ) và `stats.py` (bootstrap, Wilcoxon, Holm) | test R-P8-CLF-3, R-P8-CLF-5, R-P8-STAT-* | F3, F4 |
| PF-5 | `run_ablation.py`: gọi `run_pipeline_ext`, ghi đủ cột cũ cộng cột mới, có manifest, chạy tiếp được | `scripts/paper/run_ablation.py`, `scripts/paper/check_regression.py`; test R-P8-FB-1..2 | F2 |
| PF-6 | **Chạy thử** `--limit 50`; so cột cũ với CSV Phase 5/7 (dùng ảnh cũ) | log trong `results/paper/feedback/logs/` | F2 |
| PF-7 | **Chạy thật** AB-A1 (vài giây) và AB-B (≈ 2–2.5 giờ, chạy nền; có thể 2 tiến trình chia theo thuật toán). Tùy chọn: AB-Bold, AB-A8000 (chạy thử 50 ảnh trước) | `results/paper/feedback/<run set>/` | F2 |
| PF-8 | Bảng ablation A và B (CSV + `.tex`), có khoảng tin cậy, kiểm định và nhãn mức khớp với Bảng 2 | `scripts/paper/build_ablation_tables.py` → `results/paper/feedback/ablation_{A,B}.csv` và `tables/*.tex` | F4 |
| PF-9 | Báo cáo: sửa câu BM-01 và số 347 test; thêm các mục ablation, chỉ số, so sánh công bằng, reshape | `Reports/My_reports/Latex/chapters/*.tex` (biên dịch trong bản sao tạm) | F5, F6, F7 |
| PF-10 | Slide: 4 slide mới (ablation, chỉ số, so sánh công bằng, reshape) | qua dàn ý; chủ dự án chọn người dựng slide | F7 |
| PF-11 | (tùy chọn, chủ dự án duyệt) UI hiển thị kích thước gốc và kích thước đang dùng; tùy chọn "không cho phóng ảnh phủ" | `src/ui/*`, `tests/test_ui_controller.py` | F6 |

**Xong khi:** đạt §4 của spec 00 và các test R-P8-FB-* qua.

## P1 – Dữ liệu và spike năng lực máy

1. **BOSSbase 1.01:**
   - chủ dự án tải từ trang download của DDE Lab (Binghamton), mục *image databases*, rồi giải nén vào `SOURCES/data/bossbase/`;
   - script `scripts/paper/check_datasets.py` kiểm tra: đúng 10 000 tệp PGM, 512×512, uint8; ghi danh sách SHA-256 vào `results/paper/datasets_manifest.json`;
   - ghi điều khoản sử dụng của bộ dữ liệu (đọc trên trang gốc).
2. **L5:** ghi nhận 8000 tệp JPEG, kích thước, số kênh; ước lượng hệ số chất lượng JPEG nếu làm nhanh được (tùy chọn).
3. **Spike** (`scripts/paper/spike_timing.py`), đo trên 50 ảnh mỗi nguồn:
   - thời gian mô phỏng nhúng, SPAM và SRMQ1 (nếu cài được) cho mỗi ảnh;
   - dung lượng đặc trưng cho mỗi ảnh;
   - thời gian huấn luyện ensemble trên 2000 mẫu.
4. **Môi trường tham chiếu:** thử cài Aletheia vào `.venv-ref`. Ghi lại các module cài được và giấy phép của từng thành phần tải thêm.

**Cổng G1 (chủ dự án duyệt):** từ số đo spike, chốt:
- lưới α cuối cùng;
- số ảnh BOSS dùng (toàn bộ hay tập con);
- có chạy SRM hay không và trên bao nhiêu ảnh.

Ghi tổng thời gian máy dự kiến vào checklist.

## P2 – Mô phỏng nhúng và bộ phát hiện chuyên biệt (phần còn lại)

`config.py`, RS, SPA và WS đã làm ở PF.

| Tệp | Nội dung |
|---|---|
| `evaluation/datasets.py` | Duyệt ảnh L5 và BOSS, đọc thành `uint8`, cấp `image_id` ổn định, chia phân tầng |
| `evaluation/embed_sim.py` | §3 của spec 01 |
| `evaluation/targeted.py` (bổ sung) | HCF-COM, ALE; chạy RS, SPA, WS trên ảnh xám BOSS |
| `tests/test_paper_embed_sim.py`, `tests/test_paper_targeted.py` | R-P8-SIM-*, R-P8-TGT-3 |

**Xong khi:** các test nhóm SIM và TGT qua; luật AST "không vòng lặp Python trên điểm ảnh" áp dụng cho `embed_sim.py`.

## P3 – Đặc trưng và bộ phân lớp

`protocol.py` và `stats.py` đã làm ở PF; P3 chỉ mở rộng để nhận điểm số của ensemble.

| Tệp | Nội dung |
|---|---|
| `evaluation/features_spam.py` | SPAM-686 cho ảnh xám; nối 3 kênh cho ảnh RGB |
| `evaluation/ensemble.py` | FLD ensemble (Kodovský 2012), chọn L bằng lỗi OOB, điểm số liên tục |
| `evaluation/features_srm.py` | Adapter tới Aletheia, chỉ khi G1 cho phép |
| `tests/test_paper_features.py`, `tests/test_paper_ensemble.py` | R-P8-FEAT-*, R-P8-CLF-1, 2, 4 |

## P4 – Kiểm chứng trước khi chạy lớn

1. **Mô phỏng so với pipeline thật** (spec 01 §3.4), 1000 ảnh L5, AES.
2. **Đối chiếu tham chiếu:** RS và SPA của mình so với Aletheia; ensemble của mình so với `e4s` trên cùng đặc trưng (R-P8-TGT-4, R-P8-CLF-4).
3. **So định tính với kết quả đã công bố:**
   - WS và SPA trên BOSS phát hiện LSBR gần hoàn hảo ở α = 0.5;
   - SPAM phát hiện LSBM ở α cao tốt hơn hẳn đoán mò.

   Ghi số đọc được từ bài gốc bên cạnh số của mình. Lệch lớn thì dừng lại tìm lỗi.

**Cổng G2:** nếu có mục kiểm chứng không đạt, sửa xong mới sang P5. Chốt phạm vi SRM lần cuối.

## P5 – Chạy thí nghiệm

| Script (`scripts/paper/`) | Thí nghiệm | Đầu ra (`results/paper/`) |
|---|---|---|
| `run_e1_reproduction_ci.py` | E1: khoảng tin cậy và phân loại mức khớp Bảng 2, hai mốc: CSV Phase 5 (coins thay thế) và cột TH của AB-B (coins MATLAB) ([02 §3](./02_SPEC_FAIR_COMPARISON.md)); chỉ đọc CSV | `e1_table2_ci.csv` |
| `run_e2_distortion.py` | E2: méo theo α | `e2_distortion.csv` |
| `run_e3_detection.py` | E3 (và E6 khi `--location random`): điểm số và đặc trưng, rồi P_E/AUC | `targeted_scores.csv`, `detect_summary.csv` |
| `run_e4_secrets.py` | E4: phân bố tỷ lệ nén và α cho các tập S1–S5 | `e4_secret_ratios.csv` |
| `run_e5_operating_points.py` | E5 và so sánh ghép cặp K3 | `e5_operating_points.csv`, `k3_paired_tests.csv` |
| `run_e7_sources.py` | E7: so L5 với BOSS (gộp từ E3) | `e7_sources.csv` |

- Mỗi script ghi manifest, hỗ trợ `--limit`/`--stride` để chạy thử, và **tiếp tục được** sau khi bị ngắt (bỏ qua các phần đã có kết quả).
- Lệnh chạy dài thì chạy nền, có thanh tiến độ `tqdm`, ghi log vào `results/paper/logs/`.

## P6 – Phân tích

- `notebooks/paper_analysis.ipynb`, chạy sẵn, chỉ đọc `results/paper/`. Gồm:
  - bảng E1;
  - đường cong E2 và E3 cho mỗi nguồn ảnh;
  - hình đổi điểm làm việc (E4 + E5);
  - E6;
  - E7;
  - bảng kiểm định K3.
- `Reports/Paper/tools/make_paper_figures.py`: vẽ hình vector (PDF) cho bản thảo, chữ tiếng Anh, theo bảng màu đã kiểm tra mù màu.

**Cổng G3 (chủ dự án quyết định, dựa trên số liệu P5):**

| Tình huống | Đề xuất |
|---|---|
| C2 dời P_E rõ rệt ở cùng α với SPAM, và nén dịch điểm làm việc đáng kể trên S2/S3 | Viết bài "tái hiện có phản biện + đánh giá công bằng" cho tạp chí nhận bài tái hiện hoặc đánh giá; hoặc mở Phase 9 thêm đóng góp A/B để tăng độ mới |
| SPAM phát hiện LSBM gần hoàn hảo ở các điểm làm việc | C2 không còn là "cải tiến an toàn". Bài chuyển trọng tâm sang phản biện (RQ1, RQ4, RQ5) |
| L5 cho kết quả khác hẳn BOSS | Kết luận chính dựa trên BOSS; L5 chỉ dùng để so với bài gốc |

## P7 – Bản thảo

1. `Reports/Paper/`: LaTeX tiếng Anh theo cấu trúc IMRaD. Dùng template của venue sau khi chủ dự án chọn venue. Biên dịch ở bản sao tạm, như quy ước của báo cáo hiện tại.
2. **Related work:** danh sách đọc gồm các framework crypto–stego gần đây và các công trình steganalysis đã dùng. Bảng so sánh theo §9 của spec 02.
3. **Gói tái lập:**
   - README chạy lại từng bảng và hình;
   - manifest của mọi lần chạy;
   - tag phiên bản;
   - (tùy chọn) lưu trữ có DOI.
4. **Liên hệ tác giả gốc** (chủ dự án), ghi lại kết quả.
5. **Danh sách venue** (chủ dự án chọn): Claude Code chỉ liệt kê tiêu chí (phạm vi, nhận bài tái hiện, phí, thời gian phản biện). Không tự gửi bài.
