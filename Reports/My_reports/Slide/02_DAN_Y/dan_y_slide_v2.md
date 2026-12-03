# Dàn ý slide báo cáo CT204 — bản 2 (sau cải tiến C1 + C2)

**Đề tài:** Khung lai mật mã – giấu tin cho truyền ảnh an toàn (3DES, AES, Chaotic kết hợp giấu tin đa bit LSB) + hai cải tiến của bản thân  
**Người báo cáo:** Nguyễn Minh Trí – MSSV B2308398 · **GVHD:** ThS. Phan Bích Chung · **Người nghe:** giảng viên chấm · **Demo trực tiếp:** có  
**Quy mô:** 32 slide, khoảng 15'00" (đã gồm demo 1'45"). Phần cải tiến chiếm khoảng 5'40" (≈ 38 %), gồm 12 slide và nửa phần demo.  
**Thay cho:** `dan_y_slide.md` (bản 1, 35 slide) và `04_SLIDE_HOAN_CHINH/CT204_Slide_BaoCao.pptx` (36 slide). Hai file cũ giữ nguyên, không sửa.

**Khác bản 1 ở đâu**
- **Bỏ hết slide giải thích code:** bỏ slide "Sinh khóa", "Nhúng LSB" và mọi đoạn ghi tên file, số dòng. Chỉ nói ý tưởng, cấu trúc, quá trình triển khai, khảo sát số liệu và lý do ra quyết định.
- **Gộp phần tái hiện:** từ 22 slide (lý thuyết, thiết kế, thử nghiệm) còn 16 slide. Mỗi kết quả tái hiện kết thúc bằng câu "điều này dẫn tới cải tiến nào".
- **Thêm Phần 5 "Cải tiến của em" (12 slide):** đi theo mạch: động cơ → ý tưởng → thiết kế khảo sát → số liệu từng giai đoạn → quyết định chọn cấu hình → cái giá phải trả → tích hợp.
- **Cập nhật số đã lỗi thời trong deck cũ:**
  - 347 test → **712 test**.
  - "cải tiến mới ở mức phân tích, chưa cài đặt" → **đã cài đặt và khảo sát trên 8000 ảnh**.
  - Ảnh chụp UI cũ không có điều khiển cải tiến.

**Nguồn số liệu:**
- Báo cáo LaTeX `Reports/My_reports/Latex/main.pdf`, 80 trang. Mục 3.9 "Cải tiến đề xuất và đánh giá thực nghiệm" ở tr.48–59; chương 4 ở tr.60.
- Các CSV trong `SOURCES/results/`.

Mọi số trong file này đã đối chiếu với notebook `improvements_analysis.ipynb` và báo cáo. **Không làm tròn lại, không thêm số mới.**

Quy ước: "tr." là số trang in trong báo cáo; BB = bài báo, TH = tái hiện, CT = cải tiến; "8000 ảnh" = toàn bộ Linnaeus 5; "1000 ảnh" = mẫu phân tầng (stride 8).

---

## 0. Giả định cần bạn xác nhận

1. **Thời lượng 15 phút:** lấy theo kịch bản cũ ("khoảng 15 phút, chưa tính hỏi đáp"). Nếu được 20 phút, nên giữ nguyên số slide và nói chậm hơn ở Phần 5, rồi tăng demo lên 2'30". Đừng thêm slide tái hiện.
2. **Demo:** chạy file `.exe` đã build lại ở I6. Bước kiểm tra tay R-INT-4 (chạy đủ luồng demo trên UI) **chưa được diễn tập**, nên bạn cần chạy thử trọn kịch bản ở slide 29 ít nhất một lần trước buổi báo cáo.
3. **Ảnh chụp UI:** 5 ảnh trong `Latex/figures/ui/` được chụp **trước I4**:
   - Ảnh không có ô chọn codec và chế độ giấu tin.
   - Riêng `tab4_benchmark` bị cắt.
   - Muốn ảnh dự phòng cho slide 28–29 thì cần chụp lại. Lệnh chạy từ `SOURCES`: `.venv\Scripts\python.exe ..\Reports\My_reports\Latex\tools\shoot_ui.py . <thư mục ra>`. Script hiện chỉ bấm các nút cũ, nên phải chọn `png + matching` bằng tay rồi chụp, hoặc nhờ Claude Code sửa script trong phiên khác.
4. **Kịch bản nói** `CT204_KichBan_BaoCao.docx` đã lỗi thời (347 test, "chưa cài đặt", 36 slide). Cột "Nói" dưới đây thay cho nó. Có thể nhờ cập nhật docx sau khi deck mới xong.
5. **Tài liệu tham khảo:** không có slide riêng; ghi nguồn nhỏ ở chân slide. Các tài liệu dùng: bài báo gốc, Westfeld–Pfitzmann (χ²), Chan–Cheng 2004 (OPAP), Ker 2005 (LSB matching), Kelsey 2002 (rò rỉ độ dài khi nén).

---

## 1. Cần kiểm tra / cách diễn đạt an toàn

| # | Vấn đề | Cách nói trên slide |
|---|---|---|
| K1 | Entropy 7.05 của BB gần entropy ảnh stego (7.47) hơn bản mã (7.99) | "**gợi ý** bài báo đo trên ảnh stego", không khẳng định |
| K2 | Chaotic 31 µs chỉ đạt khi **cache mặt nạ**; không cache thì ảnh 246×300 mất 834.5 µs, chậm hơn AES | Luôn ghi kèm "có cache mặt nạ" |
| K3 | Độ nhạy khóa, vi sai, KPA chạy trên **một ảnh mẫu 156×156** | Ghi "trên 1 ảnh mẫu" ở chân slide |
| K4 | χ² 99.84 % của bản tái hiện chỉ chạy với **AES**. Ở đối đầu 8000 ảnh, χ² có cho cả 3 thuật toán | Ghi rõ thuật toán dưới mỗi số |
| K5 | **Ma trận đầy đủ** (4 codec × 2 chế độ) mới khảo sát trên **1000 ảnh phân tầng**; chỉ cấu hình được chọn `png + matching` chạy đủ 8000 ảnh | Nói thẳng ở slide 20 và 31 (giảng viên dễ hỏi) |
| K6 | Chaotic: `npcr_ps` tăng từ 0.004 % lên 50.4 % khi nén. Đây là **tác dụng phụ của nén** (một điểm ảnh đổi làm cả dòng nén đổi), **không phải** khuếch tán mật mã | Nếu đưa số này thì phải kèm câu này; tốt nhất chỉ để ở ghi chú người nói |
| K7 | χ² giảm còn ≈ 15 % **không có nghĩa là an toàn**: các bộ phân tích mạnh hơn (RS, SPAM, SRM) chưa được thử | Nói ở slide 27 |
| K8 | Kết quả trên ảnh coins là **một ảnh minh họa**, không phải trung bình | Ghi "1 ảnh, AES" |

---

## 2. Quy ước trình bày (cho người dựng slide)

- **Template:** `03_TEMPLATE/CTU_PowerPoint_Template.pptx`, khổ 13.33 × 7.5 in. Font tiêu đề K2D, font nội dung Readex Pro.
- **Thanh mục lục mỗi slide**, đổi thành 7 mục: `1 Mở đầu · 2 Ý tưởng · 3 Triển khai · 4 Tái hiện · 5 Cải tiến · 6 Demo · 7 Kết luận`.
  - Phần 5 dùng màu nhấn riêng, ví dụ khung viền hoặc nhãn "Đóng góp của em", để giảng viên nhận ra ngay phần tự làm.
- **Không có code, không ghi tên file .py, không ghi số dòng.** Chân slide chỉ ghi nguồn là bảng, hình, trang trong báo cáo.
- **Chữ:** nội dung ≥ 18 pt, bảng 16–18 pt, chân trang ≥ 11 pt. Tối đa khoảng 6 dòng mỗi slide và một thông điệp mỗi slide.
  - Thuật ngữ tiếng Anh giữ nguyên: header, payload, codec, steganalysis, matching…
  - Chỉ số dùng ký hiệu thật: x₀, k = 1, χ².
- **Biểu đồ:** ưu tiên chart gốc PowerPoint (chỉnh được) dựng từ số trong file này. Ảnh PNG từ `figures/generated/` chỉ dùng khi biểu đồ khó dựng lại (2×2 χ², phân phối tỷ lệ nén).
- **Ô "Quyết định":** mọi slide khảo sát ở Phần 5 có một ô nhỏ ở góc dưới phải, dạng "→ Quyết định: …". Đây là mạch chính của phần cải tiến.
- **Ghi chú người nói:** mọi slide có 2–4 câu văn nói (cột "Nói"), đọc số đúng như bảng.

---

## 3. Dàn ý từng slide

### Phần 1 — Mở đầu (1'35")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 1 | Bìa | Tên đề tài; Nguyễn Minh Trí – B2308398; GVHD ThS. Phan Bích Chung; CT204, HK1 2026–2027 | — | Layout bìa của template | (0:10) Chào thầy cô, giới thiệu tên đề tài. |
| 2 | Bài toán và ý tưởng khung lai | **Bài toán:** ảnh truyền qua kênh công khai có thể bị nghe lén hoặc chặn bắt. **Chỉ mã hóa:** bản mã trông như nhiễu nên gây chú ý. **Chỉ giấu tin:** ảnh trông bình thường, nhưng ai trích được LSB là đọc được. **Khung lai:** mã hóa trước rồi giấu bản mã vào LSB ảnh phủ, vừa kín nội dung vừa che sự tồn tại | Báo cáo mục 2.1 (tr.6), mục 1.5 (tr.5) | 3 cột: "Chỉ mã hóa" / "Chỉ giấu tin" / "Khung lai", cột thứ ba tô nhấn | (0:40) Nêu vấn đề, rồi chốt ý tưởng: kết hợp hai lớp để bù điểm yếu của nhau. |
| 3 | Bài báo gốc, mục tiêu và đóng góp của em | **Bài báo:** Raut, Ugale, Chandwadkar – ICITSC 2025; MATLAB R2024a; Linnaeus 5 (8000 ảnh 256×256, 5 lớp); không công bố mã nguồn. **Mục tiêu 1:** tái hiện bằng Python và đối chiếu Bảng 2. **Mục tiêu 2:** đánh giá an toàn sâu hơn bài báo. **Mục tiêu 3 (đóng góp của em):** 2 cải tiến **C1 nén không mất dữ liệu trước khi mã hóa** và **C2 LSB matching**, khảo sát trên 8000 ảnh | Bảng 2.1 (tr.6), mục 3.1 (tr.17), mục 3.9 (tr.48) | 2 khối trái (bài báo, mục tiêu 1–2) + 1 khối phải tô nhấn "Đóng góp của em: C1 + C2" | (0:35) Nói rõ ngay từ đầu: phần em tự làm là hai cải tiến, và chúng chiếm khoảng một phần ba bài trình bày. |
| 4 | Lộ trình | 7 mục; mục 5 "Cải tiến của em" tô nhấn, ghi kèm "≈ 6 phút" | — | Thanh mục lục ngang hoặc danh sách đánh số | (0:10) Đọc nhanh lộ trình. |

### Phần 2 — Ý tưởng và nền tảng (1'45")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 5 | Kiến trúc khung lai | **Bên gửi:** ảnh bí mật (xám) → mã hóa (1 trong 3 thuật toán) → bản mã → nhúng k-LSB vào ảnh phủ RGB → ảnh stego PNG. **Bên nhận:** trích LSB → giải mã → ảnh khôi phục. Khóa không nằm trong ảnh. Vẽ thêm 1 ô gạch nét đứt "Nén (C1)" trước "Mã hóa" và 1 ô "Matching (C2)" ở bước nhúng, ghi "cải tiến, tùy chọn" | Hình 3.2 (tr.19), vẽ lại | Sơ đồ khối 2 hàng gửi/nhận; 2 ô cải tiến nét đứt màu nhấn | (0:30) Giải thích luồng; chỉ vào hai ô nét đứt: "đây là chỗ em cắm hai cải tiến, phần 5 sẽ nói kỹ". |
| 6 | Ba lớp mã hóa được so sánh | **3DES-192 CBC:** khóa 24 B, khối 8 B. **AES-128 CBC:** khóa 16 B, khối 16 B. **Chaotic + PRNG masking:** ánh xạ Logistic xₙ₊₁ = r·xₙ(1 − xₙ), x₀ = 0.785398, r = 3.999; bản mã = S ⊕ mặt nạ chaos ⊕ mặt nạ PRNG (mã dòng, không đệm) | Mục 2.2.1 (tr.7–9) | Bảng 3 hàng × 3 cột (loại, khóa/khối, đặc điểm) | (0:30) Hai mã khối chuẩn và một mã dòng hỗn loạn; nhấn ý Chaotic là phép XOR, một điểm yếu sẽ quay lại ở phần tái hiện. |
| 7 | Giấu tin k-LSB và độ méo | Ví dụ điểm ảnh c = 154 (10011010₂), thay bit thấp nhất bằng bit bí mật. **Độ méo kỳ vọng:** 1-LSB có MSE ≈ 0.5 (PSNR ≈ 51 dB); 3-LSB có MSE ≈ 10.5 (≈ 38 dB). **Số k nhỏ nhất đủ chứa bản mã;** nếu 3 bit vẫn không đủ thì phóng ảnh phủ | Mục 2.2.1.f, Hình 2.4 (tr.10) | Hình ô bit (8 ô) + bảng nhỏ k → MSE → PSNR | (0:25) Kết luận: **payload càng lớn thì k càng lớn và ảnh càng méo**. Đây là gốc của cải tiến C1. |
| 8 | Đo bằng gì | **Chất lượng:** MSE, PSNR, SSIM (ảnh phủ so với stego). **An toàn bản mã:** NPCR, UACI, entropy, tương quan, EncTime. **Thêm cho cải tiến:** bpp (bit giấu trên mỗi điểm ảnh), change rate (tỷ lệ điểm ảnh bị đổi), χ² PoV (tỷ lệ ảnh bị phát hiện, ngưỡng p > 0.95), thời gian nén | Mục 2.3 (tr.11–15), mục 3.9.4 (tr.50) | 3 nhóm thẻ; nhóm "Thêm cho cải tiến" tô nhấn | (0:20) Ba nhóm của bài báo, cộng bốn độ đo em bổ sung để đánh giá cải tiến. |

### Phần 3 — Quá trình triển khai và các quyết định thiết kế (1'40")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 9 | Quá trình triển khai | **Dòng thời gian 7 giai đoạn:**<br>① Khung dự án + cấu hình một nguồn<br>② Ba thuật toán mã hóa (giao diện chung)<br>③ Giấu tin LSB + đường ống gửi–nhận<br>④ Bộ độ đo<br>⑤ Benchmark 8000 ảnh × 3 thuật toán = 24 000 lượt<br>⑥ Ứng dụng desktop 4 tab + file .exe<br>⑦ **Cải tiến I0–I6:** manifest tái lập → nén → matching → script khảo sát → UI → phân tích → đóng gói và nghiệm thu<br>**Nguyên tắc:** mỗi giai đoạn có kiểm thử; tổng **712 test**; bản tái hiện được đóng băng (tag `v1.0-baseline`) và cải tiến **không sửa** phần lõi | CLAUDE.md, mục 3.2–3.6 (tr.18–29), mục 3.9 (tr.48) | Timeline ngang 7 mốc; mốc 7 tô nhấn và tách thành 7 chấm nhỏ I0–I6 | (0:35) Kể quá trình, không đi vào code. Nhấn nguyên tắc: tái hiện xong thì đóng băng, rồi mới cải tiến trên nhánh riêng, để so sánh công bằng. |
| 10 | Bài báo bỏ ngỏ 10 chi tiết → em phải quyết định | **10 "điểm mù" BM-01..BM-10;** nêu 3 điểm chính:<br>**BM-01 kích thước ảnh bí mật:** Hình 5 dùng 3-LSB nhưng MSE ≈ 0.5 ở Bảng 2 lại là của 1-LSB, nên em chạy **2 kịch bản**: A là ảnh 246×300, 3-LSB, ảnh phủ phóng lên 257×257 (tái hiện Hình 4–5); B là ảnh 156×156, 1-LSB, 24 000 lượt (tái hiện Bảng 2).<br>**BM-06:** bên nhận biết k và kích thước bằng cách nào?<br>**BM-08:** độ đo tính trên bản mã hay ảnh stego?<br>7 điểm còn lại ghi một dòng nhỏ | Bảng 3.2 (tr.20), Bảng 3.5 (tr.31) | Trái: lưới 3 thẻ BM; phải: bảng nhỏ "Kịch bản A / B" (ảnh bí mật, k, số lượt) | (0:40) Đây là quyết định lớn nhất của phần tái hiện. Bản mã AES của ảnh 246×300 dài 73 808 B, vượt dung lượng 3-LSB 73 680 B, nên bắt buộc phải phóng ảnh phủ. Đây cũng chính là vấn đề C1 giải quyết. |
| 11 | Header 16 byte: bên nhận tự đọc được mọi tham số | **Quyết định cho BM-06:** nhúng header cố định **16 B** ở **1-LSB đầu ảnh**, gồm magic, phiên bản, k, kích thước ảnh, độ dài bản mã và CRC-16. Bên nhận **chỉ cần ảnh stego + khóa**. **Hệ quả về sau:** vì header đã chứa độ dài bản mã, C1 có thể **tự nhận biết có nén hay không mà không cần đổi header** | Hình 3.3 (tr.24), mục 3.4.4 (tr.23) | Thanh 16 ô byte chia trường (không hiện struct hay code) + mũi tên "→ C1 (slide 18)" | (0:25) Nói ý tưởng trích xuất mù. Chốt: một quyết định thiết kế sớm giúp cải tiến sau không phá định dạng cũ. |

### Phần 4 — Kết quả tái hiện và các hạn chế phát hiện được (2'15")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 12 | Thiết lập thực nghiệm | Linnaeus 5: 8000 ảnh, 5 lớp (berry, bird, dog, flower, other), 256×256. 24 000 lượt = 8000 × 3 thuật toán. Intel Core i3-1005G1 (AES-NI), 20 GB RAM, Windows 11 | Mục 3.7.1, Bảng 3.4, Hình 3.8 (tr.30) | Ảnh `linnaeus5_samples.png` + 3 dòng chữ | (0:10) Đọc nhanh. |
| 13 | Đối chiếu với Bảng 2 của bài báo | **Bảng TB 8000 ảnh, BB → TH:**<br>• MSE 0.5000 → 0.4956 / 0.4958 / 0.4954<br>• PSNR 51.154 → **51.18 dB**<br>• SSIM 0.9985 → 0.99686<br>• NPCR 99.62 → 99.65 / 99.58 / 99.56 %<br>• UACI 30.82 → 30.33 / 30.35 / 30.51 %<br>• EncTime (µs): 3DES **1 303**, AES **111**, Chaotic **31** (có cache mặt nạ); thứ tự Chaotic < AES < 3DES khớp BB<br>• Entropy 7.05 → stego 7.47 / bản mã 7.99 (**gợi ý** BB đo trên stego)<br>Cột "Mức khớp": Rất sát / Sát / Khác điều kiện đo | Bảng 3.7, 3.8, 3.10, 3.11 (tr.35–41) | Bảng 7 hàng × 3 cột (Độ đo, BB → TH, Mức khớp); ô "Mức khớp" tô màu trạng thái kèm chữ | (0:35) Bản tái hiện khớp bài báo về chất lượng ảnh và thứ tự tốc độ. Chỗ lệch thì giải thích được bằng điều kiện đo. Nhắc K2 về cache. |
| 14 | Lớp mật mã: Chaotic yếu thật sự | **Tấn công biết bản rõ (KPA):** C_A ⊕ C_B = A ⊕ B lộ đường nét; khóa dòng = A ⊕ C_A giải mã ảnh B **chính xác 100 %** mà không cần x₀, r, seed. AES-CBC cùng phép thử chỉ ra nhiễu (PSNR 7.84 dB). **Vi sai:** đổi 1 điểm ảnh → Chaotic chỉ đổi 1 byte bản mã (NPCR **0.0041 %**); CBC chỉ khuếch tán về phía sau. Nên NPCR ≈ 99.6 % của bài báo **không** chứng minh chống vi sai | Mục 3.8.3, Hình 3.19, Bảng 3.13 (tr.42–43); 1 ảnh mẫu | Trái: ảnh `kpa_attack.png`; phải: 2 dòng số lớn | (0:35) Đây là phát hiện quan trọng về an toàn. Nhưng nó thuộc **lớp mật mã**; sửa nó cần đổi thuật toán, nằm ngoài phạm vi cải tiến lần này. |
| 15 | Lớp giấu tin: bị phát hiện và dễ vỡ | **χ² PoV (Westfeld–Pfitzmann) trên 8000 ảnh, AES:** **99.84 %** ảnh stego bị gắn cờ (ảnh phủ sạch báo nhầm 4.575 %), nên PSNR 51 dB **không** có nghĩa là vô hình. **Chỉnh sửa:** JPEG Q95, nhiễu Gauss hay đảo 1 bit header đều bị phát hiện ở header (magic, CRC-16); nhưng CRC không xác thực payload | Mục 3.8.5, Hình 3.22 (tr.46–47); Bảng 3.14 (tr.44) | Cột lớn: số "99.84 %" + biểu đồ cột 2 thanh (stego / phủ sạch); dưới: 1 dòng tóm tắt tamper | (0:30) LSB thay thế để lại dấu vết thống kê rất rõ: cặp giá trị 2i, 2i+1 bị cân bằng. Đây là hạn chế **ở lớp giấu tin**, em sửa được mà không đụng mật mã. |
| 16 | Từ hạn chế đến hướng cải tiến | **Bảng 2 cột "Hạn chế → Hướng xử lý":**<br>① Payload lớn buộc k = 3 hoặc phải phóng ảnh phủ, PSNR tụt còn ≈ 38 dB → **C1: nén trước khi mã hóa**<br>② LSB thay thế bị χ² phát hiện 99.84 % → **C2: LSB matching**<br>③ Chaotic: KPA, không khuếch tán → hướng phát triển (đổi thuật toán)<br>④ CRC không xác thực payload → hướng phát triển (AES-GCM)<br>**Tiêu chí chọn:** cải tiến phải nằm ở lớp giấu tin, **không đổi thuật toán mã hóa** (để còn so sánh với bài báo), và **tùy chọn, tắt mặc định** | Mục 3.9.1 (tr.48), chương 4 (tr.60) | Bảng 4 hàng; hàng ①② tô nhấn "→ em làm", hàng ③④ màu xám "→ hướng phát triển" | (0:25) **Slide bản lề:** giải thích vì sao chọn đúng hai cải tiến này mà không làm cái khác. |

### Phần 5 — Cải tiến của em: C1 + C2 (4'40" + 1'00" demo)

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 17 | Hai cải tiến và bốn nguyên tắc | **C1 – nén không mất dữ liệu trước khi mã hóa:** giảm payload, nên giảm k, giảm méo, không cần phóng ảnh phủ. **C2 – LSB matching:** thay vì ghi đè bit, cộng hoặc trừ 1, xóa dấu vết cặp giá trị mà χ² dựa vào. **Nguyên tắc:** ① tùy chọn, **tắt mặc định**; ② khi tắt thì ra **bit-for-bit giống** bản tái hiện; ③ **không sửa** phần lõi đã đóng băng; ④ bên nhận **không cần biết** trước có nén hay matching | Mục 3.9.1 (tr.48) | 2 thẻ lớn C1 / C2 (mỗi thẻ 1 câu "giải quyết hạn chế nào") + hàng 4 biểu tượng nguyên tắc | (0:25) Chốt mục tiêu từng cải tiến, rồi nhấn nguyên tắc ②: nhờ vậy mọi so sánh trước/sau là công bằng. |
| 18 | C1: nén trước, mã hóa sau | **Thứ tự bắt buộc:** nén **trước** khi mã hóa, vì bản mã trông như nhiễu nên không nén được. **3 codec:** zlib, lzma, png (bộ lọc dự đoán của PNG hợp với ảnh). **Khối dữ liệu:** 1 byte mã codec + dữ liệu nén. **Không lợi thì không nén:** nếu không nhỏ hơn ảnh gốc thì gửi ảnh thô. **Bên nhận tự nhận biết** qua độ dài bản rõ sau giải mã: = H·W là ảnh thô, < H·W là đã nén, > H·W là lỗi. Vì header đã có kích thước ảnh, **không phải đổi header**. Có chặn "bom giải nén" | Mục 3.9.2 (tr.49) | Sơ đồ luồng: Ảnh → [Nén] → [Mã hóa] → [Nhúng]; phía nhận có hộp quyết định 3 nhánh theo độ dài | (0:30) Nhấn hai quyết định: vì sao nén trước mã hóa, và vì sao không cần thêm cờ vào header (nhắc lại slide 11). |
| 19 | C2: LSB matching thay cho LSB thay thế | **Ví dụ c = 154, cần giấu bit 1.** Thay thế: luôn ra 155, nên cặp (154, 155) bị cân bằng và χ² bắt được. Matching: chọn **ngẫu nhiên 153 hoặc 155**, LSB vẫn đúng nhưng không còn cân bằng cặp. **k = 1:** ±1 matching, MSE và tỷ lệ đổi **bằng hệt** thay thế. **k = 2, 3:** OPAP (Chan–Cheng 2004) giảm sai số. **Bộ trích xuất giữ nguyên:** bên nhận vẫn chỉ đọc LSB. Số ngẫu nhiên có seed cố định nên chạy lại ra đúng kết quả | Mục 3.9.3 (tr.49–50) | Hai hàng ô bit song song "Thay thế" và "Matching" cho c = 154; ghi chú k = 1 / k = 2,3 | (0:25) Ý chính: matching không tốn thêm méo ở k = 1 mà phá được dấu hiệu thống kê. |
| 20 | Thiết kế khảo sát hai giai đoạn | **Vì sao không chạy hết:** ma trận đầy đủ là 3 thuật toán × 4 codec × 2 chế độ trên 8000 ảnh, quá tốn. **Giai đoạn 0:** ảnh coins (minh họa). **Giai đoạn 1 – sàng lọc:** 1000 ảnh **phân tầng** (lấy mỗi ảnh thứ 8 → 5 lớp × (150 train + 50 test)); **không** lấy 1000 ảnh đầu vì sẽ lệch về một lớp. Có **chạy đối chứng** pipeline gốc trên cùng 1000 ảnh, khớp CSV chính thức **chênh lệch 0**. **Giai đoạn 2 – xác nhận:** cấu hình thắng chạy **đủ 8000 ảnh × 3 thuật toán**, so với CSV chính thức. **Tổng 45 024 lượt, 100 % khôi phục chính xác.** Mỗi lần chạy có manifest (commit, cấu hình, SHA-256, phiên bản thư viện) | Mục 3.9.4, Bảng 3.16 (tr.50) | Sơ đồ phễu 3 tầng (coins → 1000 ảnh, 4 codec × 2 chế độ → 8000 ảnh, 1 cấu hình) + ô "45 024 lượt · khôi phục 100 %" | (0:30) **Slide thể hiện phương pháp:** sàng lọc rẻ trước, xác nhận đắt sau, luôn có đối chứng. Nói thẳng K5: ma trận đầy đủ chỉ có trên 1000 ảnh. |
| 21 | Giai đoạn 0: ảnh coins (nơi C1 tạo khác biệt lớn nhất) | **Ảnh coins, AES:**<br>• Gốc (không nén, thay thế): bản mã 73 808 B, **k = 3**, ảnh phủ **phóng lên 257×257**, PSNR **37.95 dB**<br>• png + matching: 47 712 B, **k = 2**, ảnh phủ **giữ 256×256**, PSNR **46.48 dB**<br>• Tăng **+8.53 dB** (cả 3 thuật toán +8.52 đến 8.53)<br>Tỷ lệ nén: zlib 1.226 / lzma 1.460 / png 1.547. zlib và lzma vẫn cần k = 3 nhưng hết phải phóng ảnh phủ | Bảng 3.17, Hình 3.23 (tr.51–52); 1 ảnh | Chart cột PSNR 4 codec (gốc tô xám, png tô nhấn) + 2 ảnh stego nhỏ trước/sau (`fig_none_grid` và `fig_png_grid`) | (0:20) Nối lại nghịch lý BM-01 ở slide 10: nén giúp bỏ được việc phóng ảnh phủ và hạ từ 3 bit xuống 2 bit. |
| 22 | Giai đoạn 1: sàng lọc 4 codec → chọn png | **1000 ảnh, AES, thay thế, k = 1:**<br>• none: ct 24 352 B, tỷ lệ 1.000, bpp 0.991, PSNR 51.18, χ² 99.7 %<br>• zlib: 20 640 B, 1.180, 0.840, 51.90, 69.8 %<br>• lzma: 17 520 B, 1.390, 0.713, 52.61, 52.4 %<br>• **png: 16 224 B, 1.500, 0.660, 52.94, 47.2 %**<br>Thời gian nén: zlib ≈ 1.2 ms, png ≈ 2.2 ms, lzma ≈ 27 ms. Ảnh phủ sạch bị báo nhầm 5.2 % | Bảng 3.18, Hình 3.24 (tr.52–53) | Bảng 4 hàng (hàng png tô nhấn) + ô "→ Quyết định: **png**: nén tốt nhất, PSNR cao nhất, χ² thấp nhất, chỉ tốn ≈ 2 ms (lzma chậm gấp ≈ 12 lần mà vẫn kém hơn)" | (0:25) Đọc theo cột, chốt quyết định. Lưu ý: nén một mình cũng làm χ² giảm vì phần ảnh phủ không bị ghi đè lớn lên, nhưng vẫn còn gần một nửa số ảnh bị phát hiện. |
| 23 | Nén có hiệu quả với ảnh bí mật khác không? | **Thử 1000 ảnh tự nhiên làm ảnh bí mật** (ảnh Linnaeus khác, codec png): tỷ lệ nén trung vị **1.53**, trung bình 1.60, khoảng 1.15–5.42; **100 %** ảnh thực sự được nén; PSNR 53.14 dB; χ² 46.2 %. **Lưu ý an toàn:** độ dài bản mã giờ **phụ thuộc nội dung ảnh**, nên kẻ nghe lén có thể suy ra thông tin về ảnh từ độ dài (rò rỉ độ dài kiểu CRIME/BREACH, Kelsey 2002) | Hình 3.25 (tr.54), mục 3.9.6 | Histogram tỷ lệ nén (ảnh `imp_ratio_natural.png`) + ô cảnh báo màu vàng có biểu tượng | (0:15) Kết quả không chỉ đúng với một ảnh mẫu. Nhưng em chủ động nêu luôn cái giá: rò rỉ độ dài. |
| 24 | Bảng 2×2: tách tác dụng của C1 và C2 | **Tỷ lệ ảnh bị χ² phát hiện, 1000 ảnh, AES:**<br>• none + thay thế: **99.7 %**<br>• none + matching: **16.3 %**<br>• png + thay thế: 47.2 %<br>• png + matching: **16.8 %**<br>Ở k = 1, ΔPSNR giữa thay thế và matching = **0**. **Đọc bảng:** C2 là thứ hạ χ²; C1 là thứ tăng PSNR và giảm bpp. Hai cải tiến **bổ sung cho nhau**, không chồng chéo | Bảng 3.19, Hình 3.26 (tr.54–55) | Ma trận 2×2 kiểu heatmap (ô có số to, tô màu theo mức) + ô "→ Quyết định: **png + matching**: lấy χ² thấp của C2 và PSNR, bpp tốt của C1" | (0:25) **Slide ra quyết định chính.** Thừa nhận: thêm nén không làm χ² giảm thêm (16.3 so với 16.8 %), lý do giữ C1 là chất lượng ảnh và dung lượng, không phải χ². |
| 25 | Giai đoạn 2: đối đầu trên đủ 8000 ảnh | **Gốc → png + matching (TB 8000 ảnh × 3 thuật toán):**<br>• bpp **0.99 → 0.66**; MSE và tỷ lệ điểm ảnh bị đổi **−33.3 %**<br>• PSNR **51.18 → 52.94 dB**; từng ảnh tăng **+1.70 đến +1.82 dB**, **100 %** cặp ảnh đều tăng<br>• SSIM 0.99686 → 0.99785 (tăng ở 99.8 % cặp)<br>• χ² phát hiện **99.84 % → ≈ 15 %** (3DES 14.95 / AES 15.41 / Chaotic 14.65 %) | Bảng 3.20, Hình 3.27 (tr.56–57) | 3 thẻ số lớn (PSNR, bpp, χ²) dạng "trước → sau" + chart cột χ² trước/sau theo 3 thuật toán | (0:30) **Kết quả chính của phần cải tiến.** Nhấn "100 % cặp ảnh đều tăng PSNR": cải thiện có hệ thống, không phải trung bình may mắn. |
| 26 | Chi tiết đối đầu theo thuật toán | Bảng 3 thuật toán × (PSNR, SSIM, bpp, χ² %, thời gian mã hóa, thời gian nén, tổng):<br>• 3DES: enc 1 259 µs + nén 2 476 µs = **3 734 µs**<br>• AES: 112 + 2 128 = **2 240 µs**<br>• Chaotic: 35 + 2 128 = **2 162 µs**<br>Mọi lượt khôi phục chính xác | Bảng 3.20 (tr.56) | Bảng gọn; cột thời gian tô nhạt để dẫn sang slide 27 | (0:15) Lướt nhanh: ba thuật toán cho cùng xu hướng. Nhìn cột thời gian để thấy cái giá. |
| 27 | Cái giá phải trả và giới hạn | **Thời gian:** nén ≈ 2.1–2.5 ms, **lớn hơn cả thời gian mã hóa** của AES và Chaotic (AES từ 112 µs lên tổng 2 240 µs). **Đánh đổi:**<br>① Rò rỉ độ dài theo nội dung<br>② Mất khả năng khôi phục một phần: hỏng 1 bit là hỏng cả dòng nén<br>③ CRC vẫn không phải xác thực<br>④ Chaotic vẫn dùng lại khóa dòng (KPA còn nguyên)<br>⑤ Qua được χ² **≠ an toàn** trước RS, SPAM, SRM<br>⑥ Ma trận đầy đủ mới có trên 1000 ảnh | Bảng 3.21, Hình 3.28 (tr.58), mục 3.9.8 | Trái: chart cột chồng (mã hóa + nén) cho 3 thuật toán, thang thường; phải: danh sách 6 đánh đổi có biểu tượng | (0:25) Em tự nêu giới hạn trước khi bị hỏi. Đây là đánh đổi có ý thức: tăng 2 ms để đổi lấy +1.76 dB và χ² giảm từ 99.84 xuống ≈ 15 %. |
| 28 | Tích hợp vào ứng dụng và nghiệm thu | **UI:**<br>• Tab 1: chọn codec và chế độ giấu tin<br>• Tab 2: tự báo "Phát hiện nén: Có (png)"<br>• Tab 4: nạp CSV cải tiến, lọc theo cấu hình<br>**Đóng gói:** .exe build lại, chạy smoke test thành công. **Kiểm thử:** 712 test (710 nhanh + 2 chậm) đều qua. **Nghiệm thu:** biên bản ngày 03/12/2026 **ĐẠT** (còn 1 mục kiểm tra tay R-INT-4) | Mục 3.9 (tr.48–59), biên bản nghiệm thu | 3 cột biểu tượng (UI / Đóng gói / Kiểm thử) + ảnh chụp Tab 1 mới (nếu đã chụp lại) | (0:15) Cải tiến không chỉ nằm trong script mà đã vào sản phẩm dùng được. Chuyển sang demo. |

### Phần 6 — Demo trực tiếp (1'45")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 29 | Demo: trước và sau cải tiến | **4 bước** (chạy file .exe):<br>① **Tab 1, cấu hình gốc:** cover + coins, AES, không nén, thay thế → hệ thống tự chọn 3-LSB, phóng ảnh phủ 257×257, PSNR ≈ 38 dB (30 s)<br>② **Tab 1, png + matching:** cùng cặp ảnh → k = 2, giữ 256×256, PSNR ≈ 46.5 dB (30 s)<br>③ **Tab 2:** mở ảnh stego vừa tạo → "Phát hiện nén: Có (png)", khôi phục đúng; thử sai khóa hoặc đảo 1 bit header → bị chặn (30 s)<br>④ **Tab 4:** nạp CSV cải tiến, lọc `png + matching`, so với Bảng 2 (15 s) | Biên bản nghiệm thu (R-INT-4) | 4 ô đánh số (giống deck cũ) + ảnh dự phòng cho từng ô | (1:45) Demo theo đúng thứ tự. Nếu ứng dụng lỗi thì chuyển ngay sang ảnh dự phòng. **Phải diễn tập trước** (giả định 2). |

### Phần 7 — Kết luận (1'20")

| # | Tiêu đề slide | Nội dung chính | Nguồn | Layout / đối tượng | Nói |
|---|---|---|---|---|---|
| 30 | Kết luận | **Tái hiện:** ① khớp Bảng 2 về MSE, PSNR, NPCR và thứ tự tốc độ trên 24 000 lượt; ② làm rõ 10 điểm mù, giải nghịch lý BM-01 bằng 2 kịch bản; ③ chỉ ra Chaotic không chịu được KPA và vi sai, còn LSB thay thế bị χ² phát hiện 99.84 %. **Cải tiến của em:** ④ C1 nén png: bpp 0.99 → 0.66, ảnh coins +8.53 dB; ⑤ C2 matching: χ² 99.84 % → ≈ 15 % mà không tăng méo; ⑥ khảo sát hai giai đoạn có đối chứng, 45 024 lượt khôi phục 100 %, tắt mặc định thì bit-identical | Chương 4 (tr.60) | 2 cột "Tái hiện" / "Cải tiến của em" (cột phải tô nhấn), mỗi cột 3 ý | (0:40) Đọc 6 ý, nhấn 3 ý bên phải. |
| 31 | Hạn chế và hướng phát triển | **Hạn chế:**<br>• Ma trận cải tiến mới đủ trên 1000 ảnh phân tầng<br>• Chưa thử RS, SPAM, SRM<br>• Rò rỉ độ dài<br>• Chaotic vẫn yếu KPA<br>**Hướng phát triển:**<br>• Giấu tin thích nghi (S-UNIWARD, WOW)<br>• Đánh giá bằng SPAM, SRM<br>• AES-GCM (xác thực) + nonce mỗi lần gửi<br>• Đệm độ dài để che rò rỉ<br>• Mở rộng ma trận lên 8000 ảnh | Chương 4 (từ tr.60) | 2 cột | (0:30) Trung thực về phạm vi; mỗi hạn chế đi kèm hướng xử lý cụ thể. |
| 32 | Cảm ơn và hỏi đáp | "Cảm ơn thầy cô đã lắng nghe" | — | Layout kết của template | (0:10) |

---

## 4. Gợi ý rút gọn nếu bị cắt giờ

- **Còn 12 phút:**
  - Bỏ slide 12 (nói miệng), slide 26 (gộp 3 tổng thời gian vào slide 27) và slide 8 (gộp vào slide 7).
  - Demo còn bước ①②③.
  - **Không cắt** slide 16, 20, 24, 25 vì đây là xương sống của phần cải tiến.
- **Còn 10 phút:**
  - Bỏ thêm slide 6, 11, 23.
  - Gộp slide 14 với 15 thành "Hai lớp, hai loại hạn chế".
  - Demo chỉ còn ① so với ②.

## 5. Câu hỏi giảng viên dễ hỏi (chuẩn bị sẵn)

1. *"Sao không nén sau khi mã hóa?"* Bản mã trông như nhiễu ngẫu nhiên nên không nén được (slide 18).
2. *"χ² giảm còn 15 % thì đã an toàn chưa?"* Chưa: χ² là bộ phân tích yếu; RS, SPAM, SRM chưa thử (K7).
3. *"Sao chỉ khảo sát 1000 ảnh?"* Vì chi phí; nhưng 1000 ảnh được lấy phân tầng, có đối chứng chênh lệch 0, và cấu hình được chọn đã xác nhận trên đủ 8000 ảnh (K5).
4. *"Nén có hại gì?"* Rò rỉ độ dài, mất khôi phục một phần, tốn ≈ 2 ms (slide 27).
5. *"Matching có làm méo hơn không?"* Ở k = 1 thì không (ΔPSNR = 0); ở k = 2, 3 thì OPAP còn giảm sai số.
6. *"Sao không sửa Chaotic?"* Vì nằm ở lớp mật mã; đổi thuật toán thì mất khả năng so sánh với bài báo; đã đưa vào hướng phát triển.
7. *"NPCR của Chaotic tăng khi nén, vậy Chaotic tốt hơn à?"* Không: đó là tác dụng phụ của nén, không phải khuếch tán (K6).

## 6. File cần đính kèm khi nhờ Claude (Cowork) dựng slide

Claude chat **không đọc được repo**, nên phải đính kèm. Đường dẫn tính từ `Project/`:

| Mục đích | File |
|---|---|
| Dàn ý (bắt buộc) | `Reports/My_reports/Slide/02_DAN_Y/dan_y_slide_v2.md` (file này) |
| Template (bắt buộc) | `Reports/My_reports/Slide/03_TEMPLATE/CTU_PowerPoint_Template.pptx` |
| Số liệu cải tiến dạng máy đọc | `Reports/My_reports/Latex/tools/out/improvements.json` |
| Hình cải tiến (slide 21–27) | `Reports/My_reports/Latex/figures/generated/imp_coins_psnr.png`, `imp_screening_codecs.png`, `imp_ratio_natural.png`, `imp_chi2_2x2.png`, `imp_full8000.png`, `imp_time.png` |
| Ảnh trước/sau ảnh coins (slide 21) | `SOURCES/results/improvements/single/fig_none_grid.png`, `fig_png_grid.png` |
| Hình tái hiện (slide 12, 14, 15) | `Reports/My_reports/Latex/figures/generated/linnaeus5_samples.png`, `kpa_attack.png`, `chi2_steganalysis.png` |
| Ảnh dự phòng demo (slide 28–29) | `Reports/My_reports/Latex/figures/ui/*.png` (**bản cũ trước I4**; nên chụp lại, xem giả định 3) |
| Tham chiếu (không bắt buộc) | `Reports/My_reports/Latex/main.pdf` (để Cowork tra Bảng/Hình); deck cũ `CT204_Slide_BaoCao.pptx` (để giữ phong cách) |

**Lời nhắn gợi ý gửi kèm cho Cowork:**
> Dựng slide .pptx theo đúng dàn ý `dan_y_slide_v2.md` trên template CTU đính kèm. Giữ nguyên mọi con số, không làm tròn lại, không thêm số không có trong dàn ý. Không đưa code. Chữ ≥ 18 pt, tối đa 6 dòng mỗi slide. Biểu đồ dựng bằng chart gốc PowerPoint từ số trong dàn ý (hoặc từ improvements.json); hình PNG chỉ dùng ở các slide ghi rõ tên file. Cột "Nói" đưa vào speaker notes. Phần 5 dùng màu nhấn riêng và có ô "→ Quyết định" ở các slide 22, 24.

**Sau khi Cowork trả file, kiểm tra lại các số sau** (dễ bị sai khi chép):
- 99.84 %, 4.575 %
- 51.18 → 52.94 dB, +8.53 dB, +1.70 đến 1.82 dB
- 0.99 → 0.66 bpp
- 14.95 / 15.41 / 14.65 %
- 16.3 / 16.8 / 47.2 / 99.7 %
- 45 024 lượt, 712 test
