# 02 – Đặc tả kỹ thuật: LSB Matching (±1) và OPAP (C2)

> Trạng thái: **Bản nháp đã duyệt hướng**, chưa triển khai.
> Liên quan: [README](./README.md) · [Spec nén](./01_SPEC_COMPRESSION.md) · [Kế hoạch](./03_IMPLEMENTATION_PLAN.md) · [Quy tắc test](./05_TEST_RULES.md)

## 1. Động cơ

`src/stego/lsb.py` dùng **LSB replacement**: ghi đè k bit thấp bằng bit tin (`(v & keep) | symbols`, hàm `_write_lsb`). Khi bit thấp nhất bị thay thế, các cặp giá trị (2i, 2i+1) trong histogram bị cân bằng. Đây chính là dấu vết mà phép thử **PoV χ²** (Westfeld–Pfitzmann) bắt được.

Báo cáo đã đo: **99,84%** ảnh stego bị phát hiện (ngưỡng p > 0,95), dùng hàm `pov_chi_square_pvalue` trong `Reports/My_reports/Latex/tools/run_experiments.py`.

**LSB matching** (còn gọi là ±1 embedding) cho cùng một giá trị bit thấp nhất, nhưng thay vì lật bit thì cộng hoặc trừ 1 ngẫu nhiên. Cách này không tạo ra hiện tượng cân bằng cặp giá trị.

## 2. Yêu cầu

| Mã | Yêu cầu |
|---|---|
| R2.1 | Phía trích xuất **không đổi**: `lsb.extract` đọc đúng ảnh stego tạo bởi matching, và người giải không cần biết lúc giấu dùng chế độ nào. |
| R2.2 | Không sửa `src/stego/lsb.py`. Matching được cài như **hậu xử lý** trên `EmbedResult` do `lsb.embed` trả về. |
| R2.3 | Chế độ `replacement` (mặc định) cho kết quả giống hệt baseline. |
| R2.4 | Có tính tất định: cùng `matching_seed` (lấy từ `configs/improvements.yaml`) thì cho cùng ảnh stego. Seed **không** cần cho việc giải. |
| R2.5 | Hỗ trợ k = 1, 2, 3 và trường hợp ảnh phủ bị phóng to (dùng `EmbedResult.cover_used_rgb`). |
| R2.6 | Vector hóa hoàn toàn bằng NumPy, không có vòng lặp Python theo pixel (giống quy ước của `lsb.py`). |
| R2.7 | Có hàm phát hiện χ² dùng chung cho benchmark, UI và báo cáo, thay cho bản sao trong tools báo cáo. |

## 3. Thuật toán

Ký hiệu:
- `c = cover_used.reshape(-1)` (int16);
- `s = stego_replacement.reshape(-1)` (int16);
- `d = s − c`.

Các vùng trên mảng làm phẳng (theo docstring của `lsb.py`):

```text
R_H = [0, 128)                    header, luôn 1-LSB
R_P = [128, 128 + n_used)         payload, k = num_lsb,  n_used = ceil(8·ct_len / k)
còn lại                           không đụng tới (d = 0)
```

`n_used` tính lại từ `EmbedResult.ciphertext_len` và `EmbedResult.num_lsb`, đúng công thức trong `lsb.embed`.

### 3.1 k = 1 (header, và payload khi num_lsb = 1): ±1 matching

```text
changed = (d != 0)                 # ở các vị trí này LSB(s) ≠ LSB(c), |d| = 1
sign    = rng.choice([-1, +1], size=changed.sum())
sign[c[changed] == 0]   = +1       # không cho xuống dưới 0
sign[c[changed] == 255] = −1       # không cho vượt 255
out[changed] = c[changed] + sign
```

Tính đúng: c ± 1 luôn có LSB ngược với c, tức bằng LSB(s). Vì vậy `extract` đọc ra đúng bit tin.

### 3.2 k = 2, 3 (payload khi num_lsb ≥ 2): OPAP

OPAP (Optimal Pixel Adjustment Process, Chan & Cheng 2004): giữ đúng k bit thấp mục tiêu `t = s & (2^k − 1)`, rồi chọn giá trị gần c nhất.

```text
candidates = { s, s + 2^k, s − 2^k } ∩ [0, 255]       # cả 3 đều có k bit thấp = t
out = argmin_{v ∈ candidates} |v − c|
hòa (|v − c| bằng nhau): chọn ngẫu nhiên theo rng
```

**Thứ tự rút số ngẫu nhiên `rng` (để tất định tuyệt đối):** trong `apply_matching`, luôn xử lý vùng header `R_H = [0, 128)` bằng ±1 matching (`k = 1`) **trước**, rồi mới xử lý vùng payload `R_P = [128, 128 + n_used)` (±1 matching nếu `num_lsb == 1`, hoặc OPAP nếu `num_lsb >= 2`).

**Bất biến khoảng cách (phân biệt miền trong và sát biên 0/255):**
- Tại mọi kênh miền trong `2^(k−1) ≤ c ≤ 255 − 2^(k−1)` (ứng viên tối ưu không bị cắt bởi biên `[0, 255]`): `|out − c| ≤ 2^(k−1)` (`≤ 2` khi `k = 2`, `≤ 4` khi `k = 3`).
- Tại sát hai biên `c < 2^(k−1)` hoặc `c > 255 − 2^(k−1)` khi `s − 2^k < 0` hoặc `s + 2^k > 255` bị loại khỏi `candidates` (ví dụ `k = 2, c = 255, t = 0 ⇒ s = 252`, `252 + 4 = 256` vượt biên nên `out = 252`, `|out − c| = 3`): ta luôn có `out = s`, nên trên **toàn ảnh** luôn thỏa `|out − c| ≤ |s − c| ≤ 2^k − 1`, kéo theo `MSE_matching ≤ MSE_replacement` đúng tuyệt đối ở mọi ảnh (kể cả ảnh toàn `0` hoặc toàn `255`).

> **Lưu ý trung thực:** OPAP làm giảm MSE, nhưng các bit thấp vẫn được *thay thế*. Vì vậy hiệu quả chống χ² ở k ≥ 2 **không được đảm bảo**. Phần cải thiện chính kỳ vọng ở k = 1. Benchmark sẽ đo và ghi nhận đúng thực tế.

### 3.3 API

```python
# SOURCES/src/improvements/lsb_matching.py
STEGO_MODES = ("replacement", "matching")

def apply_matching(result: EmbedResult, rng: np.random.Generator) -> EmbedResult:
    """Hậu xử lý EmbedResult (replacement) → EmbedResult (matching/OPAP).
    Trả về bản sao qua dataclasses.replace(result, stego_rgb=...); không sửa input."""

def embed_ext(cover_rgb, ciphertext, secret_shape, *, mode="replacement",
              rng=None, max_lsb=3, interpolation="cubic") -> EmbedResult:
    """lsb.embed + (tùy chọn) apply_matching. mode='replacement' ⇒ đúng bằng lsb.embed."""

def change_rate(cover_used: np.ndarray, stego: np.ndarray) -> float:
    """Tỷ lệ giá trị kênh bị thay đổi, trong khoảng [0, 1]."""
```

`rng = np.random.default_rng(matching_seed + image_index)`. Trong UI, `image_index = 0`.

## 4. Phân tích giấu tin (`src/improvements/steganalysis.py`)

```python
def pov_chi_square_pvalue(img: np.ndarray) -> float      # chuyển nguyên văn từ run_experiments.py:95
def chi2_flagged(img, threshold: float = 0.95) -> bool   # p > threshold ⇒ "bị phát hiện"
```

Quy ước giữ nguyên như báo cáo:
- tính trên histogram 256 bin của **toàn bộ** giá trị kênh màu;
- ngưỡng 0,95.

Sau khi chuyển, `run_experiments.py` nên import từ mô-đun mới để báo cáo và benchmark dùng chung một định nghĩa. Đây là sửa đổi trong tools báo cáo, không phải lõi.

**Giới hạn phải ghi trong báo cáo:**
- PoV χ² chỉ nhạy với kiểu *thay thế* LSB, nên vượt qua được χ² **không có nghĩa** là an toàn.
- Ở tải ≈ 1 bpp, các phương pháp như RS analysis, SPA, histogram characteristic function, SPAM/SRM vẫn có thể phát hiện matching.
- Những phần này, cùng S-UNIWARD/WOW, để ở mục "Hướng phát triển".

## 5. Kết quả kỳ vọng (giả thuyết, phải đo để xác nhận)

| Chỉ số | Replacement (baseline) | Matching, k = 1 |
|---|---|---|
| change rate | ≈ 0,5 trên vùng payload | **bằng đúng** replacement (cùng vị trí bị đổi) |
| MSE / PSNR / SSIM | 0,4956 / 51,18 / 0,9969 | MSE và PSNR **bằng đúng** (\|d\| = 1 tại cùng vị trí). SSIM có thể lệch nhẹ |
| PoV χ² bị phát hiện | 99,84% (ảnh phủ sạch gốc: 4,58%) | giảm mạnh về gần mức nền tự nhiên của ảnh phủ. Mục tiêu tham khảo ≤ 20% |
| Trích xuất / khôi phục | 100% | 100% |

Lập luận MSE bằng nhau: với k = 1, cả hai chế độ đổi đúng cùng tập vị trí, mỗi vị trí lệch đúng 1. Vì vậy `Σd²` không đổi. Điều này là một **test xác định** (05 §R-LSBM-3), không phải giả thuyết.

## 6. Tương tác với C1 (nén)

- Nén làm giảm `ct_len`, tức giảm `n_used` và change rate. χ² trên **toàn ảnh** vì vậy cũng yếu đi, kể cả với replacement.
- Để tách bạch tác động, benchmark phải báo **đủ 4 tổ hợp**: {không nén, có nén} × {replacement, matching}. Không được quy toàn bộ mức giảm phát hiện cho riêng một cải tiến.

## 7. Ảnh hưởng tới UI

- **Tab 1:** ô chọn/radio "Kiểu nhúng: LSB replacement (bài báo) / LSB matching ±1". Kèm nhãn change rate và p-value χ² của ảnh vừa tạo.
- **Tab 2:** không đổi gì (R2.1). Bộ kiểm tra header `inspect_stego_header` đọc được bình thường.
- **Tab 3:** có thể thêm cột χ² p-value.

## 8. Tiêu chí hoàn thành C2

- [ ] `extract(matching_stego)` cho kết quả giống hệt `extract(replacement_stego)` với mọi k và mọi trường hợp phóng to.
- [ ] Với k = 1: `|stego − cover_used| ≤ 1`, change rate bằng nhau, MSE bằng nhau tuyệt đối.
- [ ] Với k ≥ 2: `|stego − cover_used| ≤ 2^(k−1)` tại mọi kênh miền trong (`2^(k−1) ≤ cover_used ≤ 255 − 2^(k−1)`), `|stego − cover_used| ≤ |stego_replacement − cover_used| ≤ 2^k − 1` trên toàn ảnh, và `MSE_matching ≤ MSE_replacement`.
- [ ] Pixel biên 0/255 không bị tràn (không wrap-around uint8).
- [ ] Tất định theo seed. `mode="replacement"` cho kết quả giống hệt `lsb.embed`.
- [ ] Benchmark có các cột `stego_mode`, `change_rate`, `chi2_p`, `chi2_flagged`, kèm bảng 2×2 (nén × chế độ).
