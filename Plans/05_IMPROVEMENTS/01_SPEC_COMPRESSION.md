# 01 – Đặc tả kỹ thuật: Nén không mất dữ liệu trước khi mã hóa (C1)

> Trạng thái: **Bản nháp đã duyệt hướng**, chưa triển khai.
> Liên quan: [README](./README.md) · [Kế hoạch](./03_IMPLEMENTATION_PLAN.md) · [Quy tắc test](./05_TEST_RULES.md)

## 1. Động cơ

Benchmark tái hiện Bảng 2 giấu ảnh bí mật 156×156 (24.336 B) vào ảnh phủ 256×256×3. Mức tải vì thế là ≈ **0,99 bpp**, gần như lấp đầy 1-LSB. Ảnh coins mặc định (246×300 = 73.800 B) còn vượt sức chứa 3-LSB, nên ảnh phủ bị phóng lên 257×257.

Nén **không mất dữ liệu** ảnh bí mật trước khi mã hóa giúp:
- giảm `ct_len`, nên giảm bpp, giảm số LSB k, và có thể không phải phóng ảnh phủ;
- giữ đúng mục tiêu khôi phục chính xác (MSE = 0);
- tạo tiền đề cho các phương pháp giấu tin thích nghi sau này (S-UNIWARD/WOW chỉ có lợi ở tải thấp).

## 2. Yêu cầu

| Mã | Yêu cầu |
|---|---|
| R1.1 | Thứ tự xử lý bắt buộc là **nén → mã hóa → nhúng**. Phía giải là **trích xuất → giải mã → giải nén → reshape**. Bản mã gần như không nén được, nên không bao giờ nén sau khi mã hóa. |
| R1.2 | Chỉ dùng codec **không mất dữ liệu**. Ảnh khôi phục phải giống bit-for-bit ảnh gốc. |
| R1.3 | Hỗ trợ 3 codec: `zlib`, `lzma` (thư viện chuẩn) và `png` (dùng `cv2.imencode`, đã có trong requirements). Không thêm thư viện mới. |
| R1.4 | **Không đổi header 16 byte.** Người giải **không cần biết** lúc giấu có nén hay không, và không phải tích ô chọn khi giải. |
| R1.5 | Tắt nén (mặc định) thì bản mã và ảnh stego **giống hệt** baseline. |
| R1.6 | Nếu nén không làm dữ liệu nhỏ đi thì lưu bản gốc (*raw fallback*). Trường hợp này bản mã cũng giống hệt baseline. |
| R1.7 | Không sửa file lõi Phase 1–4 (xem README §Nguyên tắc). |
| R1.8 | Đo riêng thời gian nén, thời gian mã hóa và tỷ lệ nén. Chỉ số bảo mật phải được định nghĩa lại cho trường hợp `ct_len ≠ H·W` (§6). |

## 3. Định dạng dữ liệu

### 3.1 Blob nén (là bản rõ đưa vào cipher)

```text
blob = codec_id (1 B) || compressed_bytes
```

| `codec_id` | Codec | Nén | Giải nén |
|---|---|---|---|
| `0x01` | zlib | `zlib.compress(raw, level)` | `zlib.decompress(data)` |
| `0x02` | lzma | `lzma.compress(raw, preset=…)` (định dạng `.xz`, có CRC) | `lzma.decompress(data)` |
| `0x03` | png | `cv2.imencode(".png", secret_2d, [cv2.IMWRITE_PNG_COMPRESSION, level])` | `cv2.imdecode(..., IMREAD_UNCHANGED)`, kiểm tra shape = (H, W) và dtype uint8 |

Ghi chú:
- PNG cần ảnh 2D để dùng được bộ lọc dự đoán theo hàng, nên codec cần biết `secret_shape`. Xem §4.
- Mã `0x00` và `0x04`–`0xFF` được dành riêng. Gặp các mã này khi giải thì báo lỗi `UnknownCodecError`.

### 3.2 Quy tắc tự nhận biết khi giải (thay cho cờ trong header)

Khi mã hóa:
```text
raw = secret.tobytes()                      # len = H·W
blob = codec_id || compress(raw)
plaintext = blob if len(blob) < H·W else raw    # raw fallback (R1.6)
```

Khi giải (H, W đọc từ header qua `lsb.extract`):
```text
p = cipher.decrypt(ciphertext)              # AES/3DES đã gỡ PKCS#7
if len(p) == H·W:  secret = p               # dữ liệu gốc
elif len(p) <  H·W: secret = decompress(p)  # p[0] = codec_id
                    phải đúng len == H·W, nếu không thì DecompressionError
else:              lỗi "độ dài bản rõ vượt H·W"
```

**Vì sao không thể nhầm:** blob chỉ được dùng khi `len(blob) < H·W` (bất đẳng thức chặt). Vì vậy độ dài `== H·W` luôn có nghĩa là dữ liệu gốc. Không cần thêm cờ, header giữ nguyên version 1.

## 4. Thiết kế mô-đun

```text
SOURCES/src/improvements/
├── __init__.py
├── config_ext.py        # load_improvements_config() → dict, mặc định khi thiếu khóa
├── compression.py       # codec, pack/unpack blob, CompressingCipher
└── pipeline_ext.py      # hide_ext / reveal_ext / run_pipeline_ext
```

### 4.1 `compression.py`

```python
CODEC_IDS = {"zlib": 0x01, "lzma": 0x02, "png": 0x03}

class CompressionError(ValueError): ...           # gồm UnknownCodecError, DecompressionError

def compress_secret(raw: bytes, shape: tuple[int, int], codec: str, level: int) -> bytes:
    """Trả về blob (codec_id || data). Không tự áp dụng raw fallback."""

def decompress_secret(blob: bytes, shape: tuple[int, int]) -> bytes:
    """Ngược lại; kiểm tra codec_id và độ dài kết quả == H·W."""

def encode_payload(raw: bytes, shape, codec: str | None, level) -> tuple[bytes, bool]:
    """Áp dụng R1.6. Trả về (plaintext, compressed_flag)."""

def decode_payload(plaintext: bytes, shape) -> tuple[bytes, bool]:
    """Áp dụng §3.2. Trả về (raw, was_compressed)."""

class CompressingCipher(BaseCipher):
    """Decorator: encrypt = inner.encrypt(encode_payload(x)), decrypt = decode_payload(inner.decrypt(c)).

    - inner: BaseCipher tạo bởi src.crypto.create_cipher (3DES/AES/Chaotic) — không sửa lớp gốc;
      phơi bày qua property ``.inner`` để truy xuất đối tượng gốc khi cần.
    - name: f"{inner.name}+{codec}" (ví dụ 'aes+zlib'); block_size = inner.block_size.
    - secret_shape: bắt buộc (codec png và quy tắc §3.2 cần H, W).
    - warmup(): gọi inner.warmup().
    """
```

Lý do dùng Decorator:
- Đóng gói trọn vẹn hợp đồng `BaseCipher` cho các tác vụ độc lập mà không sửa ba lớp cipher gốc;
- **Lưu ý tích hợp:** Trong `pipeline_ext.py` và `src/ui/controller.py`, luôn truyền trực tiếp `inner_cipher` gốc (`3des` / `aes` / `chaotic`) kết hợp gọi rời `encode_payload` / `decode_payload` (thay vì bọc `CompressingCipher`) để đo tách bạch `compress_time_s` / `enc_time_s`, giữ tương thích `ChaoticCipher.cache_mask`, `canonical_cipher_name` và `_raw_block_decrypt`.

### 4.2 `pipeline_ext.py`

`src/pipeline.reveal` (dòng 126–132) bắt buộc `len(plaintext) == H·W`, và `ciphertext_to_image_view` (`src/crypto/base.py:58`) báo lỗi khi `len(ct) < H·W`. Vì vậy **không thể** dùng `run_pipeline` gốc khi bật nén. Cần một pipeline riêng, tái sử dụng tối đa mã sẵn có:

| Hàm mới | Tái sử dụng |
|---|---|
| `hide_ext(secret, cover, inner_cipher, *, codec, level, stego_mode, rng, max_lsb, interpolation)` | `lsb.embed`, `compression.encode_payload`, `lsb_matching.apply_matching` (C2) |
| `reveal_ext(stego, inner_cipher)` | `lsb.extract`, `compression.decode_payload` |
| `run_pipeline_ext(...) -> PipelineExtResult` | `measure_enc_time`, `compute_visual_metrics`, `compute_dual_security_metrics`, `save_stego_png`, `read_rgb` |

Khi `codec=None` và `stego_mode="replacement"`, `run_pipeline_ext` phải cho `stego_rgb` và `ciphertext` **giống hệt** `src.pipeline.run_pipeline` (kiểm tra bằng test, xem 05 §R-REG).

**Quy ước `encrypted_view` và Histogram bản mã khi `ct_len < H·W`:**
- Khi `ct_len >= H·W` (tắt nén hoặc rơi vào *raw fallback*): `encrypted_view = ciphertext_to_image_view(ciphertext, secret.shape)` (giống hệt baseline).
- Khi `ct_len < H·W` (đã nén): tạo `encrypted_view` dạng mảng 2D `uint8` kích thước thu gọn `(ceil(ct_len / W), W)`, chép `ct_len` byte đầu từ `ciphertext` và chỉ đệm `0` cho tối đa `W − 1` byte còn thiếu ở hàng cuối cùng để phục vụ hiển thị ảnh 2D (`imshow` / lưu `*_encrypted.png`).
- **Tuyệt đối không dùng mảng `encrypted_view` đã đệm `0` để tính `entropy_enc` hay vẽ Histogram bản mã** (sẽ sinh gai giả tại mức xám `0`). Mọi phép tính `entropy_enc` và vẽ Histogram của bản mã trên UI / script phải truyền mảng 1D `np.frombuffer(ciphertext, dtype=np.uint8)` có đúng `ct_len` phần tử.

`PipelineExtResult` gồm mọi trường của `PipelineResult` (theo quy ước tên của nó) và thêm:

```text
codec: str | None          compressed: bool          raw_len: int
blob_len: int              ct_len: int               compress_ratio: float  (= raw_len / blob_len)
bpp: float                 change_rate: float        stego_mode: str
compress_time_s: float     enc_time_s: float         total_time_s: float
```

### 4.3 Cấu hình `SOURCES/configs/improvements.yaml` (tệp mới)

```yaml
compression:
  enabled: false            # mặc định TẮT (R1.5)
  codec: zlib               # zlib | lzma | png
  zlib_level: 9
  lzma_preset: 9
  png_level: 9
stego_ext:
  mode: replacement         # replacement | matching   (C2, xem 02_SPEC)
  matching_seed: 7
benchmark_ext:
  codecs: [none, zlib, lzma, png]
  modes: [replacement, matching]
  secret_mode: fixed        # fixed | dataset
  csv_name: improvements_results.csv
```

`configs/default.yaml` giữ nguyên. Hàm `config_ext.load_improvements_config(path: str | Path | None = None)`:
- Khi `path=None`: ưu tiên tìm `Path(sys._MEIPASS) / "configs" / "improvements.yaml"` nếu đang chạy trong gói đóng băng PyInstaller (`getattr(sys, "frozen", False)` và có `sys._MEIPASS`), ngược lại đọc `PROJECT_ROOT / "configs" / "improvements.yaml"` qua `src.config.load_config`. Nếu tệp mặc định chưa tồn tại (ví dụ trong các test giả lập bundle cũ chỉ copy `default.yaml`), trả về bản sao sâu của dict mặc định bên trên thay vì ném lỗi.
- Khi `path` được truyền tường minh mà tệp không tồn tại: ném `FileNotFoundError`. Thiếu khóa con nào trong YAML thì tự điền giá trị mặc định.

## 5. Đo thời gian

- `compress_time_s`: thời gian chạy `encode_payload`, đo bằng `time.perf_counter()`.
- `enc_time_s`: thời gian chỉ chạy `inner.encrypt(plaintext)`, đo bằng `measure_enc_time(inner, plaintext)` có sẵn. Vì vậy số này **so trực tiếp được với baseline**.
  - Với Chaotic ở chế độ `cache_mask`, mặt nạ được tính sẵn theo `len(plaintext)`, tức độ dài blob.
- `total_time_s = compress_time_s + enc_time_s`. Báo cáo phải nêu rõ con số nào đang được so.

## 6. Chỉ số bảo mật khi `ct_len ≠ H·W`

| Chỉ số | Khi tắt nén | Khi bật nén |
|---|---|---|
| `npcr_enc`, `uaci_enc`, `corr_enc` | như cũ (secret ↔ encrypted_view) | so trên đoạn đầu chung `n = min(ct_len, H·W)` byte, dạng mảng `(1, n)`. Ghi cột `enc_overlap_n` |
| `entropy_enc` | trên encrypted_view | trên **toàn bộ** bản mã, dạng `(1, ct_len)` |
| `npcr_ps`, `uaci_ps` (**mới**) | đổi pixel `(H // 2, W // 2)` của ảnh bí mật `+1 (mod 256)`, mã hóa lại, so 2 bản mã trên `min(len)` byte | như cột bên trái (nén lại rồi mã hóa lại ảnh đã đổi 1 pixel) |
| `*_stego`, MSE/PSNR/SSIM | như cũ (`cover_used` ↔ stego) | như cũ |

Lưu ý:
- Dùng phép chia nguyên `(H // 2, W // 2)` để hoạt động đúng với cả ảnh kích thước lẻ và ảnh `1×1`.
- Trong benchmark hàng loạt khi `secret` và khóa cipher không đổi giữa các ảnh phủ (`--secret-mode fixed` và không bật `--vary-key-per-image`), cặp `(npcr_ps, uaci_ps)` chỉ phụ thuộc `(secret, cipher, codec)` nên được phép tính một lần rồi dùng lại cho các ảnh phủ cùng cấu hình để tránh lặp lại `lzma.compress` hàng chục nghìn lần.
- `npcr_ps`/`uaci_ps` là định nghĩa "chuẩn" của độ nhạy bản rõ, và được đo cho **cả hai chế độ** để so được với nhau.
- Kết quả dự kiến (cần đo, không được khẳng định trước):
  - **Không nén:** CBC với IV cố định chỉ lan thay đổi sang các khối phía sau; Chaotic (XOR) chỉ đổi 1 byte.
  - **Có nén:** thay đổi ở giữa ảnh làm lệch luồng nén từ vị trí đó trở đi.

## 7. Rủi ro và đánh đổi (phải ghi vào báo cáo)

| Rủi ro | Mô tả | Xử lý |
|---|---|---|
| Rò rỉ độ dài | `ct_len` phụ thuộc độ phức tạp ảnh bí mật (cùng loại với tấn công CRIME/BREACH) | Nêu trong báo cáo. Hướng phát triển: đệm độ dài lên các mức cố định |
| Mất khả năng khôi phục từng phần | Baseline sai vài bit vẫn cho ảnh gần đúng. Khi có nén, một lỗi nhỏ thường làm hỏng toàn bộ phần giải nén | Ghi rõ là đánh đổi. Tamper Lab hiển thị đúng thông báo |
| Không phải xác thực | zlib (Adler-32), xz (CRC) và PNG (CRC từng chunk) giúp **phát hiện** dữ liệu hỏng, nhưng kẻ tấn công có thể tạo dữ liệu hợp lệ | Gọi đúng tên là "tầng phát hiện lỗi"; xác thực mật mã (GCM/HMAC) để ở hướng phát triển |
| Bom giải nén | Một blob độc hại có thể bung ra rất lớn | Giới hạn đầu ra đúng H·W: zlib dùng `decompressobj().decompress(data, max_length=H·W + 1)` (kiểm tra thêm `unconsumed_tail == b""` sau `flush`), lzma dùng `LZMADecompressor().decompress(data, max_length=H·W + 1)` (kiểm tra `needs_input` / `eof`). Với png (`data = blob[1:]`), kiểm tra `len(data) >= 33`, chữ ký PNG `data[:8] == b"\x89PNG\r\n\x1a\n"`, `data[12:16] == b"IHDR"`, đọc `(width, height) = struct.unpack(">II", data[16:24])` (**lưu ý PNG lưu `(W, H)` ngược thứ tự với `shape = (H, W)`!**), `bit_depth = data[24] == 8` và `color_type = data[25] == 0` (ảnh xám 8-bit) **trước khi** gọi `imdecode`. Sai bất kỳ điều kiện nào thì báo `DecompressionError` |
| Keystream Chaotic vẫn bị dùng lại | Nén không sửa được điểm yếu dùng chung khóa/IV | Ngoài phạm vi. Ghi vào hướng phát triển (nonce) |

## 8. Ảnh hưởng tới UI (chi tiết ở kế hoạch I4)

- **Tab 1:** ô chọn "Nén không mất dữ liệu trước khi mã hóa" (mặc định tắt) cùng danh sách codec. Hiển thị `raw_len → ct_len (tỷ lệ)`, số LSB, và có phóng ảnh phủ hay không.
- **Tab 2:** **không có** ô chọn, vì giải tự nhận biết theo §3.2. Thêm `stage = "decompress"` khi giải nén lỗi, với thông báo tiếng Việt nêu rõ cả nguyên nhân *"dữ liệu sau giải mã không phải luồng nén hợp lệ — thường do SAI KHÓA (với Chaotic) hoặc payload đã bị sửa đổi"*. Khi `len(source) < H·W`, `raw_corrupted_preview` để `None`.
- **Tab 3:** tùy chọn so sánh khi bật và tắt nén.
- **Tab 4:** nạp được CSV benchmark mới.

## 9. Tiêu chí hoàn thành C1

- [ ] Round-trip đúng 100% với 3 codec × 3 cipher × 2 chế độ giấu tin.
- [ ] Khi tắt nén, kết quả giống hệt baseline (bản mã, stego, chỉ số).
- [ ] Dữ liệu không nén được (ví dụ ảnh nhiễu ngẫu nhiên) → raw fallback, bản mã giống baseline.
- [ ] Ảnh coins 246×300 khi bật nén: ghi lại `num_lsb` và `was_scaled_up` thực đo. Kỳ vọng không phải phóng ảnh phủ.
- [ ] Các cột mới có trong CSV benchmark; có tệp manifest.
