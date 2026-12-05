# 04 – Checklist tiến độ Phase 8

Đánh dấu `[x]` khi xong, ghi `(YYYY-MM-DD, commit <hash>)`. Mục có **(chủ dự án)** là việc người dùng tự làm hoặc tự quyết định.

## P0 – Đóng Phase 7 và chốt mốc
- [ ] Tick Chặng 1–4 trong `02_EXECUTION_PLAN_AND_ROLES.md`
- [ ] Tick tiêu chí trong `05_IMPROVEMENTS/01_SPEC_COMPRESSION.md`, mỗi mục kèm bằng chứng
- [ ] Tick tiêu chí trong `05_IMPROVEMENTS/02_SPEC_LSB_MATCHING.md`, mỗi mục kèm bằng chứng
- [ ] **(chủ dự án)** R-INT-4: thử tay đủ luồng demo, gồm "sai khóa với png + matching"; ghi biên bản
- [x] **(chủ dự án)** Quyết định xử lý các tệp chưa theo dõi: `Docs/Latex/`, `textbook/`, `texput.log`, `secret_matlab_coins.png` → đã commit cả bốn (2026-12-05, commit 3f26741)
- [ ] **(chủ dự án)** Sửa "347 ca kiểm thử" trong báo cáo LaTeX (chuong3, chuong4, phuluc), hoặc ghi rõ đó là bộ test của bản tái hiện
- [x] 712 test hiện có đều qua; cùng 33 test Phase 8 là 745 test (2026-12-05, commit 3f26741); thêm 11 test `test_paper_runner.py` (commit 4a6bdaf)
- [ ] **(chủ dự án)** Duyệt tag `v2.0-improvements`
- [x] `SOURCES/.gitignore` có `data/features/`, `data/bossbase/` (2026-12-05, commit 3f26741)
- [x] Khung `configs/paper.yaml` (2026-12-05, commit 3f26741)

## PF – Sửa theo nhận xét giảng viên
Spec: [00_SPEC_LECTURER_FEEDBACK](./00_SPEC_LECTURER_FEEDBACK.md); bước PF-1..PF-11 ở [03](./03_IMPLEMENTATION_PLAN.md#pf--sửa-theo-nhận-xét-giảng-viên).
- [x] PF-1: `evaluation/config.py`; mục `feedback` trong `configs/paper.yaml` (2026-12-05, commit 3f26741)
- [ ] **(chủ dự án)** Xác nhận nguồn và điều kiện dùng ảnh `coins.png` của MATLAB (F1)
- [x] PF-2: `secret_provenance.json` (SHA-256, kích thước, nguồn); tỷ lệ nén coins MATLAB đo bằng pipeline, kịch bản A (246×300): zlib 1.630 · lzma 1.948 · png 1.892; kịch bản B (156×156): zlib 1.622 · lzma 1.899 · png 1.829. Ảnh coins cũ, B: 1.180 · 1.390 · 1.500 (2026-12-05, Colab, commit 4a6bdaf)
- [x] PF-3: `targeted.py` (RS, SPA, WS) + test R-P8-TGT-1..2; `distortion.py` (`kl_hist`, `embed_eff`, `psnr_orig`) + test R-P8-FB-3 (2026-12-05, commit 3f26741)
- [x] PF-4: `protocol.py` (P_E, AUC, chia theo ảnh phủ) + test R-P8-CLF-3, 5; `stats.py` + test R-P8-STAT-* (2026-12-05, commit 3f26741)
- [x] PF-5: `scripts/paper/run_ablation.py` + test R-P8-FB-1, 2 (2026-12-05, commit 3f26741)
- [x] PF-6: chạy thử `--limit 50`; cột cũ khớp CSV Phase 5/7 (R-P8-FB-1): 20 ảnh (`--stride 400`) × 12 ô, 0 ô lệch so với 4 CSV; 0.075 s/lượt (2026-12-05, commit 3f26741)
- [x] PF-7: chạy cả 12 bước bằng `run_all_pf` trên Colab 8 vCPU (mã commit 4a6bdaf, không dirty; 8000 ảnh khớp SHA-256 `data/linnaeus5_manifest.json`); tổng 5h46m, 0 bước lỗi. AB-A1 xong · AB-B xong (thời gian thực: 1h29m, 1 tiến trình) · AB-Bold xong (1h56m, 8 tiến trình; bước 09: 0 ô lệch so với 4 CSV Phase 5/7) · AB-A8000 xong (2h05m, 8 tiến trình). Mỗi run 8000 ảnh × 12 ô = 96 000 dòng, khôi phục chính xác 100 %. Kết quả: `SOURCES/results/paper/feedback/` (không commit) (2026-12-05)
- [x] PF-8: bảng ablation A, B (CSV + `.tex`) đạt R-P8-FB-4; có thêm bảng Bold, A8000. Đủ 4 ô × 3 thuật toán × 34 chỉ số; mọi ô có `n` + KTC 95 %, ô cải tiến có chênh lệch + p-Holm. Cố ý không có: KTC cho P_E (trung bình 10 lần chia), Wilcoxon cho AUC/P_E (không ghép cặp), nhãn mức khớp cho EncTime (không so tuyệt đối MATLAB/Python), KTC cho kịch bản A 1 ảnh ("ảnh minh họa"). Sinh lại A, B trên laptop: CSV trùng, `.tex` trùng (chỉ khác CRLF/LF) (2026-12-06)
- [x] PF-8b: hình cho báo cáo `Reports/My_reports/Latex/tools/make_feedback_figures.py` → `figures/generated/pf_*.png` (6 hình) + `tools/out/feedback.json` (2026-12-06, chưa commit)
- [x] PF-9: báo cáo: câu BM-01, số 347, mục ablation, chỉ số, so sánh công bằng, reshape (R-P8-FB-5); biên dịch trong bản sao tạm
  - 2026-12-06, chưa commit. BM-01 sửa (ảnh thay thế chỉ khớp kích thước); 347 → 758 ca kiểm thử (275 lõi + 144 UI + 293 C1/C2 + 46 paper), không còn "347".
  - Mục mới §3.10 `chuong3_danhgialai.tex` (`sec:phanhoi`): ảnh bí mật MATLAB + tỷ lệ nén, R1–R4, bảng chỉ số, 5 nguyên tắc công bằng, ablation B/A8000 (AES) + 4 hình `pf_*`; Phụ lục B `phuluc_ablation.tex` (3DES, Chaotic, Bold). Cập nhật chuong3, chuong3_ketqua, chuong3_caitien, chuong4, phuluc, preamble (`\bangablation`, `\makecell`), references.bib (+6), main.tex, README.
  - Bản sao tạm: xelatex → bibtex → xelatex ×2, rc 0, không lỗi, không tham chiếu thiếu, không overfull box; 102 trang.
- ~~PF-10: dàn ý 4 slide mới~~ — **đã bỏ** (2026-12-06, chủ dự án đã báo cáo xong)
- [ ] **(chủ dự án)** Duyệt có làm PF-11 (UI hiển thị kích thước, tùy chọn không phóng ảnh phủ) hay không: ______
- [ ] **(chủ dự án)** Gửi email hỏi tác giả về ảnh bí mật, ảnh phủ, cách đo (có thể gộp với mục email ở P7)
- [ ] Đạt §4 của spec 00; biên bản trong `06_PAPER/test_reports/`

## P1 – Dữ liệu và spike
- [ ] **(chủ dự án)** Tải BOSSbase 1.01 vào `SOURCES/data/bossbase/`; đọc điều khoản sử dụng
- [ ] `check_datasets.py`: BOSS đủ 10 000 ảnh 512×512 uint8; L5 đủ 8000 ảnh; có `datasets_manifest.json`
- [ ] Spike: đo thời gian mô phỏng nhúng, SPAM, SRM (nếu có) cho mỗi ảnh; dung lượng; thời gian huấn luyện ensemble
- [ ] `.venv-ref` với Aletheia: ghi module nào cài được và giấy phép từng thành phần
- [ ] **Cổng G1 (chủ dự án):** chốt lưới α, số ảnh BOSS, phạm vi SRM, tổng thời gian máy dự kiến: ______

## P2 – Mô phỏng nhúng và bộ phát hiện chuyên biệt
- [ ] `evaluation/datasets.py` (`config.py` đã có từ PF)
- [ ] `embed_sim.py` + test R-P8-SIM-1..6
- [ ] `targeted.py`: HCF-COM, ALE; PoV χ² gọi lại hàm Phase 7 + test R-P8-TGT-3 (RS, SPA, WS đã có từ PF)

## P3 – Đặc trưng và bộ phân lớp
- [ ] `features_spam.py` + test R-P8-FEAT-*
- [ ] `ensemble.py` + test R-P8-CLF-1, 2, 4
- [ ] `protocol.py` nhận điểm số của ensemble (bản đầu đã có từ PF)
- [ ] `features_srm.py` (chỉ khi G1 cho phép)

## P4 – Kiểm chứng
- [ ] Mô phỏng so với pipeline thật (spec 01 §3.4): chênh lệch P_E = ______ (trong khoảng tin cậy? có/không)
- [ ] RS, SPA so với Aletheia (R-P8-TGT-4)
- [ ] Ensemble so với `e4s` (R-P8-CLF-4)
- [ ] So định tính với số liệu đã công bố; ghi nguồn
- [ ] **Cổng G2:** mọi mục kiểm chứng đạt; phạm vi SRM cuối cùng: ______

## P5 – Thí nghiệm
- [ ] E1: khoảng tin cậy Bảng 2 và phân loại mức khớp
- [ ] E2: méo theo α (L5, BOSS)
- [ ] E3: phát hiện theo α (L5, BOSS × LSBR, LSBM × mọi bộ phát hiện)
- [ ] E4: phân bố tỷ lệ nén cho S1–S5
- [ ] E5 và K3: điểm làm việc, kiểm định ghép cặp
- [ ] E6: tuần tự so với rải ngẫu nhiên
- [ ] E7: L5 so với BOSS
- [ ] Mọi CSV có manifest; không ghi đè kết quả Phase 1–7 (R-P8-REG-3)

## P6 – Phân tích
- [ ] `notebooks/paper_analysis.ipynb` đã chạy sẵn, chỉ đọc `results/paper/`
- [ ] Hình vector tiếng Anh (`Reports/Paper/tools/make_paper_figures.py`)
- [ ] **Cổng G3 (chủ dự án):** hướng bài báo / có mở Phase 9 (A hoặc B) hay không: ______

## P7 – Bản thảo
- [ ] **(chủ dự án)** Gửi email cho tác giả gốc. Ngày gửi: ______ · Phản hồi: ______
- [ ] **(chủ dự án)** Chọn venue: ______
- [ ] Khung LaTeX tiếng Anh trong `Reports/Paper/`
- [ ] Related work kèm bảng so sánh (spec 02 §9)
- [ ] Mục threats to validity (spec 02 §10)
- [ ] Gói tái lập: README chạy lại từng bảng và hình; manifest; tag
- [ ] Nghiệm thu R-P8-ACC-*; biên bản trong `06_PAPER/test_reports/`
