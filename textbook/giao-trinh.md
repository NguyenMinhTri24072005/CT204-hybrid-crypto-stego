# An toàn và bảo mật thông tin: từ nhập môn đến chuyên sâu

Dec 4, 2026 · @Minh Trí

## Lộ trình tổng quan

Lộ trình gồm 6 giai đoạn, 24 tuần, mỗi tuần khoảng 8–10 giờ. Đi theo thứ tự toán → mật mã → giao thức → hệ thống → nghiên cứu. Mỗi giai đoạn có một cổng kiểm tra: chưa qua thì chưa sang giai đoạn sau.

| GĐ | Tuần | Nội dung | Cổng kiểm tra (chuẩn đầu ra) |
| --- | --- | --- | --- |
| 0 | 1–3 | Số học modular, nhóm/trường hữu hạn, xác suất, độ phức tạp, Python | Tự tính nghịch đảo a^-1 mod n và lũy thừa a^b mod n bằng tay và bằng code; giải thích vì sao thuật toán bình phương-nhân chạy O(log b) |
| 1 | 4–5 | Khái niệm ATTT, mô hình đe dọa, mật mã cổ điển, Shannon | Phá được Vigenère bằng phân tích tần suất; nêu được vì sao one-time pad an toàn tuyệt đối |
| 2 | 6–10 | Mã khối (DES, AES), chế độ hoạt động, hàm băm, MAC, AEAD | Cài đặt AES-128 từ đầu và khớp test vector NIST; mô tả được tấn công padding oracle |
| 3 | 11–15 | RSA, Diffie-Hellman, ECC, chữ ký số, PKI, TLS 1.3 | Cài RSA, DH, ECDSA bản nhỏ; đọc hiểu một lần bắt tay TLS 1.3 trong Wireshark |
| 4 | 16–19 | Xác thực, kiểm soát truy cập, lỗ hổng phần mềm và web, giấu tin | Khai thác được SQL injection, XSS, stack overflow cơ bản trong lab; hoàn thành một bài giấu tin có đo PSNR |
| 5 | 20–24 | An toàn chứng minh được, hậu lượng tử, ZKP, FHE, đọc và tái hiện paper | Đọc kỹ 3 paper, tái hiện 1 paper, viết được đề cương nghiên cứu 4–6 trang |

### Cách học mỗi chương

Mỗi chương đi theo 5 bước, vì chỉ đọc lý thuyết thì không đủ để thành thạo:

1. Đọc lý thuyết và tự phát biểu lại định nghĩa, định lý bằng lời của mình.
2. Tính tay một ví dụ nhỏ (số nhỏ, khối nhỏ) để thấy thuật toán chạy từng bước.
3. Viết lại thuật toán từ đầu bằng Python, không dùng thư viện mật mã, rồi đối chiếu với thư viện chuẩn.
4. Thử phá nó: tìm cách tấn công phiên bản yếu (khóa ngắn, nonce lặp, padding sai).
5. Đọc nguồn gốc: chuẩn NIST/RFC hoặc paper gốc của kỹ thuật đó.

Quy tắc an toàn: code tự viết chỉ để học. Trong sản phẩm thật luôn dùng thư viện đã được kiểm định (libsodium, OpenSSL, cryptography).

### Tài liệu nền

- Giáo trình rộng, dễ vào: W. Stallings, *Cryptography and Network Security*; C. Paar và J. Pelzl, *Understanding Cryptography*.
- Nền tảng lý thuyết chặt: J. Katz và Y. Lindell, *Introduction to Modern Cryptography*; D. Boneh và V. Shoup, *A Graduate Course in Applied Cryptography* (bản miễn phí trên mạng).
- Tra cứu: Menezes, van Oorschot, Vanstone, *Handbook of Applied Cryptography*; R. Anderson, *Security Engineering* (cho phần hệ thống).
- Thực hành: Cryptopals, CryptoHack (mật mã); OverTheWire, PortSwigger Web Security Academy (hệ thống, web).
- Chuẩn: FIPS 197 (AES), FIPS 180-4 (SHA-2), FIPS 202 (SHA-3), FIPS 186 (chữ ký), NIST SP 800-38 (chế độ hoạt động), RFC 8446 (TLS 1.3).

Ghi chú: danh sách tài liệu lấy từ kiến thức sẵn có, chưa tra lại phiên bản mới nhất; hãy kiểm tra ấn bản hiện hành trước khi mua hoặc trích dẫn.

## Chương 0. Nền tảng toán cho mật mã

Hầu hết mật mã hiện đại đứng trên số học modular, nhóm hữu hạn và xác suất. Chương này là điều kiện để hiểu RSA, Diffie-Hellman, ECC và cả AES (AES chạy trên trường GF(2^8)).

### 0.1 Đồng dư và số học modular

Hai số a, b đồng dư theo mô-đun n nếu n chia hết (a − b), viết a ≡ b (mod n). Tập các số dư {0, 1, …, n−1} kèm phép cộng và nhân modulo n gọi là Z\_n. Cộng, trừ, nhân luôn thực hiện được; chia chỉ được khi có nghịch đảo.

Phần tử a có nghịch đảo nhân modulo n khi và chỉ khi gcd(a, n) = 1. Khi n = p nguyên tố, mọi a khác 0 đều có nghịch đảo, và Z\_p thành một trường.

### 0.2 Thuật toán Euclid mở rộng và nghịch đảo

Thuật toán Euclid tìm gcd(a, b) bằng cách lặp gcd(a, b) = gcd(b, a mod b). Bản mở rộng tìm thêm x, y thỏa hệ thức Bézout:

```latex
ax + by = \gcd(a, b)
```

Nếu gcd(a, n) = 1 thì ax + ny = 1, suy ra ax ≡ 1 (mod n), tức x là nghịch đảo của a.

Ví dụ tính tay: tìm nghịch đảo của 7 modulo 40.

```text
40 = 5·7 + 5
 7 = 1·5 + 2
 5 = 2·2 + 1        -> gcd = 1
Quay ngược:
 1 = 5 - 2·2
   = 5 - 2·(7 - 5)      = 3·5 - 2·7
   = 3·(40 - 5·7) - 2·7 = 3·40 - 17·7
Vậy: 7·(-17) ≡ 1 (mod 40), -17 ≡ 23.   Kiểm tra: 7·23 = 161 = 4·40 + 1.
```

### 0.3 Hàm Euler, định lý Fermat và Euler

phi(n) là số các số trong 1..n nguyên tố cùng nhau với n. Với p nguyên tố, phi(p) = p − 1; với p, q nguyên tố khác nhau, phi(pq) = (p − 1)(q − 1). Đây chính là con số ở tâm RSA.

```latex
a^{\varphi(n)} \equiv 1 \pmod n \quad \text{khi } \gcd(a, n) = 1 \qquad \text{(Euler)}
```

```latex
a^{p-1} \equiv 1 \pmod p \quad \text{khi } p \text{ nguyên tố}, \; p \nmid a \qquad \text{(Fermat nhỏ)}
```

Ví dụ: phi(40) = 40 · (1 − 1/2) · (1 − 1/5) = 16. Có 16 số khả nghịch trong Z\_40, trong đó có 7.

### 0.4 Lũy thừa modular nhanh (bình phương và nhân)

Tính a^e mod n bằng cách duyệt từng bit của e: mỗi bước bình phương, bit 1 thì nhân thêm a. Số phép nhân của thuật toán là O(log e), nên RSA 2048 bit vẫn tính được trong mili-giây.

Ví dụ tính 7^13 mod 11. Vì 13 = 1101 (nhị phân), 7^13 = 7^8 · 7^4 · 7^1.

```text
7^1 = 7
7^2 = 49 ≡ 5
7^4 = 5^2 = 25 ≡ 3
7^8 = 3^2 = 9
7^13 ≡ 9 · 3 · 7 = 189 ≡ 2 (mod 11)
Kiểm tra bằng Fermat: 7^10 ≡ 1, nên 7^13 ≡ 7^3 = 343 ≡ 2.
```

### 0.5 Nhóm, phần tử sinh, cấp

Nhóm là tập có một phép toán kết hợp, có phần tử đơn vị và mọi phần tử có nghịch đảo. Z\_p^\* (các phần tử khác 0 của Z\_p, phép nhân) là nhóm cấp p − 1. Cấp của phần tử g là số k nhỏ nhất sao cho g^k ≡ 1. Nếu cấp của g bằng cấp của nhóm thì g là phần tử sinh.

Ví dụ: trong Z\_7^\*, lũy thừa của 3 là 3, 2, 6, 4, 5, 1, nên 3 là phần tử sinh (cấp 6). Ngược lại 2 có cấp 3 (2, 4, 1). Bài toán log rời rạc: cho g, h, tìm x để g^x ≡ h. Với nhóm lớn, đây là bài toán khó và là nền tảng của Diffie-Hellman, ElGamal, DSA, ECC.

### 0.6 Định lý số dư Trung Hoa (CRT)

Nếu các mô-đun m1, m2, … đôi một nguyên tố cùng nhau thì hệ x ≡ r1 (mod m1), x ≡ r2 (mod m2), … có nghiệm duy nhất modulo M = m1·m2·…. Ứng dụng: tăng tốc giải mã RSA (tính theo p và q rồi ghép) và nhiều tấn công.

Ví dụ: x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7). Nghiệm x = 23, vì 23 mod 3 = 2, 23 mod 5 = 3, 23 mod 7 = 2, và M = 105.

### 0.7 Xác suất và entropy

Mật mã luôn nói về xác suất đoán trúng của kẻ tấn công. Ba công cụ cần thạo:

- Phép XOR với một bit ngẫu nhiên đều cho kết quả ngẫu nhiên đều, kể cả khi bit kia đã biết. Đây là lý do one-time pad an toàn.
- Nghịch lý ngày sinh: với hash n bit, chỉ cần khoảng 2^(n/2) mẫu là va chạm với xác suất đáng kể. Vì vậy SHA-256 chịu va chạm ở mức 2^128, không phải 2^256.
- Entropy Shannon đo độ bất định của biến ngẫu nhiên X:

```latex
H(X) = -\sum_{x} p(x) \log_2 p(x)
```

Khóa 128 bit ngẫu nhiên đều có entropy 128 bit; mật khẩu 8 ký tự người dùng tự đặt thường chỉ có entropy rất thấp, vì không ngẫu nhiên.

### 0.8 Độ phức tạp và “khó về mặt tính toán”

Mật mã hiện đại dựa vào hàm một chiều: tính xuôi dễ (thời gian đa thức), đảo ngược khó. Ví dụ nhân hai số nguyên tố lớn thì dễ, phân tích ngược thành thừa số thì cho đến nay chưa có thuật toán đa thức trên máy tính cổ điển. Đây là giả thuyết, chưa được chứng minh. Ba khái niệm cần nắm:

- Tham số bảo mật (security parameter): kích thước khóa, ví dụ “128 bit an toàn” nghĩa là kẻ tấn công tốt nhất cần khoảng 2^128 phép tính.
- Hàm bỏ qua được (negligible): xác suất giảm nhanh hơn mọi 1/đa thức khi tham số tăng.
- Các bài toán nền: phân tích thừa số nguyên (IFP), log rời rạc (DLP), log rời rạc trên đường cong elliptic (ECDLP), bài toán mạng (LWE).

### 0.9 Cài đặt Python để kiểm tra bài tay

```python
def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

def modinv(a, n):
    g, x, _ = egcd(a, n)
    if g != 1:
        raise ValueError("khong co nghich dao")
    return x % n

def modpow(a, e, n):
    r, a = 1, a % n
    while e:
        if e & 1:
            r = r * a % n
        a = a * a % n
        e >>= 1
    return r

def crt(rs, ms):
    M = 1
    for m in ms:
        M *= m
    x = 0
    for r, m in zip(rs, ms):
        Mi = M // m
        x += r * Mi * modinv(Mi, m)
    return x % M

assert modinv(7, 40) == 23
assert modpow(7, 13, 11) == 2 == pow(7, 13, 11)
assert crt([2, 3, 2], [3, 5, 7]) == 23
```

### Bài tập chương 0

1. Tính tay nghịch đảo của 17 modulo 3120 và kiểm tra bằng code.
2. Tính 5^117 mod 19 bằng bình phương-nhân, rồi kiểm tra bằng định lý Fermat.
3. Tìm tất cả phần tử sinh của Z\_11^\*.
4. Chứng minh: nếu gcd(a, n) ≠ 1 thì a không có nghịch đảo modulo n.
5. Với hash 64 bit, cần khoảng bao nhiêu mẫu để va chạm có xác suất gần 50%? Giải thích bằng nghịch lý ngày sinh.

## Chương 1. Tổng quan về an toàn thông tin

An toàn thông tin là bảo vệ thông tin và hệ thống khỏi truy cập, sửa đổi, phá hoại trái phép. Mật mã học chỉ là một công cụ trong đó; phần lớn sự cố thật xảy ra do cấu hình sai, mật khẩu yếu, lỗi phần mềm và con người, không phải do phá được thuật toán mã hóa.

### 1.1 Bộ ba CIA và các mục tiêu mở rộng

- Bí mật (Confidentiality): chỉ người được phép mới đọc được thông tin.
- Toàn vẹn (Integrity): thông tin không bị sửa đổi trái phép mà không bị phát hiện.
- Sẵn sàng (Availability): hệ thống phục vụ được khi cần.
- Mở rộng: xác thực (authenticity), chống chối bỏ (non-repudiation), truy vết trách nhiệm (accountability).

Mỗi mục tiêu có công cụ mật mã tương ứng. Bảng dưới đây là bản đồ để bạn định hướng cho toàn bộ lộ trình:

| Dịch vụ an toàn | Cơ chế mật mã chính | Học ở chương |
| --- | --- | --- |
| Bí mật | Mã hóa đối xứng, mã hóa khóa công khai | 2, 3, 5 |
| Toàn vẹn | Hàm băm, MAC, mã hóa có xác thực (AEAD) | 4 |
| Xác thực thông điệp | MAC, chữ ký số | 4, 6 |
| Chống chối bỏ | Chữ ký số | 6 |
| Xác thực thực thể | Mật khẩu, challenge-response, đa yếu tố | 7 |
| Sẵn sàng | Chống DoS, dự phòng, sao lưu (không phải mật mã) | 7 |

### 1.2 Thuật ngữ rủi ro

- Tài sản (asset): cái cần bảo vệ: dữ liệu, khóa, dịch vụ, uy tín.
- Lỗ hổng (vulnerability): điểm yếu có thể bị lợi dụng.
- Mối đe dọa (threat): tác nhân hoặc sự kiện có thể gây hại.
- Tấn công (attack): hành động khai thác lỗ hổng.
- Biện pháp kiểm soát (control): cách giảm rủi ro: kỹ thuật, quy trình, con người.
- Rủi ro: mức thiệt hại kỳ vọng, ước lượng như xác suất xảy ra nhân với thiệt hại.

### 1.3 Phân loại tấn công

Chuẩn ITU-T X.800 chia tấn công thành hai nhóm:

- Thụ động: nghe lén nội dung, phân tích lưu lượng. Khó phát hiện nên phòng thủ bằng mã hóa.
- Chủ động: giả mạo, phát lại (replay), sửa đổi thông điệp, từ chối dịch vụ (DoS). Dễ phát hiện hơn nên phòng thủ bằng xác thực và toàn vẹn.

Mô hình STRIDE (Microsoft) liệt kê mối đe dọa theo thuộc tính bị phá: Spoofing (xác thực), Tampering (toàn vẹn), Repudiation (chống chối bỏ), Information disclosure (bí mật), Denial of service (sẵn sàng), Elevation of privilege (phân quyền). Dùng STRIDE lên sơ đồ luồng dữ liệu là cách làm threat modeling phổ biến.

### 1.4 Mô hình kẻ tấn công trong mật mã

Một hệ mật mã chỉ có nghĩa khi nói rõ kẻ tấn công biết và làm được gì. Theo sức mạnh tăng dần:

1. Ciphertext-only: chỉ có bản mã.
2. Known-plaintext: có một số cặp (bản rõ, bản mã).
3. Chosen-plaintext (CPA): tự chọn bản rõ để nhờ mã hóa hộ.
4. Chosen-ciphertext (CCA): tự chọn bản mã để nhờ giải mã hộ (trừ bản mã đích).

Mật mã hiện đại yêu cầu an toàn trước CPA, và đối với mã hóa thực tế thường cần cả CCA. Về mạng, mô hình Dolev-Yao coi kẻ tấn công kiểm soát kênh truyền: đọc, chặn, chèn, sửa mọi thông điệp, nhưng không bẻ được mật mã nếu không có khóa.

Nguyên lý Kerckhoffs (1883): độ an toàn chỉ dựa vào sự bí mật của khóa, không dựa vào việc giấu thuật toán. Thuật toán tự che giấu (“security by obscurity”) hầu như luôn bị lộ.

### 1.5 Tám nguyên lý thiết kế hệ thống an toàn (Saltzer và Schroeder, 1975)

1. Economy of mechanism: giữ thiết kế đơn giản, nhỏ.
2. Fail-safe defaults: mặc định từ chối, chỉ cho phép khi được cấp quyền rõ.
3. Complete mediation: mọi truy cập đều phải bị kiểm tra.
4. Open design: thiết kế công khai (cùng tinh thần Kerckhoffs).
5. Separation of privilege: thao tác nhạy cảm cần nhiều điều kiện độc lập.
6. Least privilege: mỗi thành phần chỉ có quyền tối thiểu cần thiết.
7. Least common mechanism: hạn chế cơ chế dùng chung giữa các người dùng.
8. Psychological acceptability: biện pháp phải dễ dùng, nếu không người dùng sẽ lách đi.

Bên cạnh đó là phòng thủ theo chiều sâu (defense in depth): nhiều lớp bảo vệ độc lập, một lớp thủng thì còn lớp khác.

### Bài tập chương 1

1. Chọn một ứng dụng chuyển khoản. Vẽ sơ đồ luồng dữ liệu và liệt kê ít nhất một mối đe dọa STRIDE cho mỗi luồng.
2. Vì sao chỉ mã hóa (không có MAC) không đảm bảo toàn vẹn? Đưa ra ví dụ sửa bản mã mà bên nhận không phát hiện (gợi ý: mã dòng và phép XOR).
3. Hãy chỉ ra nguyên lý Saltzer-Schroeder bị vi phạm trong một sự cố bảo mật có thật mà bạn đọc được, rồi giải thích.

## Chương 2. Mật mã cổ điển và lý thuyết Shannon

Mã cổ điển không còn dùng, nhưng phá chúng là cách nhanh nhất để hiểu vì sao mật mã hiện đại được thiết kế như vậy. Cuối chương là lý thuyết Shannon, nền tảng định nghĩa “an toàn tuyệt đối”.

### 2.1 Hệ mật mã tổng quát

Một hệ mật mã gồm không gian bản rõ M, bản mã C, khóa K và hai thuật toán Enc, Dec. Điều kiện đúng đắn:

```latex
\mathrm{Dec}(k, \mathrm{Enc}(k, m)) = m \quad \text{với mọi } k \in K,\ m \in M
```

### 2.2 Mã dịch chuyển (Caesar) và mã affine

Quy ước A=0, B=1, …, Z=25. Mã dịch chuyển dùng c = (m + k) mod 26. Chỉ có 26 khóa nên dò hết (brute force) là xong. Ví dụ k = 3: HELLO → KHOOR.

Mã affine dùng c = (a·m + b) mod 26 với gcd(a, 26) = 1, tức a thuộc {1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25}. Có 12 × 26 = 312 khóa. Giải mã: m = a^-1 · (c − b) mod 26. Đây là nơi bạn dùng nghịch đảo modulo ở Chương 0.

Ví dụ a = 5, b = 8, mã hóa HELLO:

```text
H=7 -> 5·7+8 = 43 mod 26 = 17 = R
E=4 -> 5·4+8 = 28 mod 26 = 2  = C
L=11 -> 5·11+8 = 63 mod 26 = 11 = L
O=14 -> 5·14+8 = 78 mod 26 = 0  = A
Bản mã: RCLLA
Giải mã: 5^-1 mod 26 = 21 (5·21 = 105 = 4·26 + 1). Với R=17: 21·(17-8) = 189 mod 26 = 7 = H.
```

### 2.3 Mã thay thế đơn bảng và phân tích tần suất

Mã thay thế đơn bảng dùng một hoán vị bất kì của 26 chữ cái làm khóa. Không gian khóa là 26! ≈ 4,03 × 10^26, khoảng 2^88, quá lớn để dò hết. Nhưng nó vẫn bị phá dễ dàng, vì mỗi chữ luôn ánh xạ thành cùng một chữ, nên tần suất chữ cái của tiếng Anh rò rỉ nguyên vẹn (E ≈ 12,7%, T ≈ 9,1%, A ≈ 8,2%). Thêm vào đó là tần suất cặp chữ (TH, HE, IN) và từ ngắn.

Bài học: khóa rất lớn không đủ an toàn nếu bản mã giữ lại cấu trúc thống kê của bản rõ.

### 2.4 Mã Vigenère và cách phá

Vigenère lặp khóa ngắn theo chu kì: c\_i = (m\_i + k\_(i mod L)) mod 26, với L là độ dài khóa. Ví dụ kinh điển: bản rõ ATTACKATDAWN, khóa LEMON.

```text
Bản rõ : A T T A C K A T D A W N
Khóa   : L E M O N L E M O N L E
Bản mã : L X F O P V E F R N H R
(ví dụ: T+E = 19+4 = 23 = X;  T+M = 19+12 = 31 mod 26 = 5 = F)
```

Vigenère từng được gọi là “không thể phá”, nhưng có hai bước phá chuẩn:

1. Ước lượng độ dài khóa L. Phương pháp Kasiski: các đoạn lặp trong bản mã thường cách nhau một bội số của L. Hoặc dùng chỉ số trùng hợp (index of coincidence).
2. Khi đã biết L, tách bản mã thành L cột; mỗi cột là mã dịch chuyển, phá bằng tần suất.

Chỉ số trùng hợp của chuỗi dài N, trong đó chữ thứ i xuất hiện n\_i lần:

```latex
IC = \frac{\sum_{i=0}^{25} n_i (n_i - 1)}{N (N - 1)}
```

Văn bản tiếng Anh có IC ≈ 0,066; chuỗi ngẫu nhiên đều có IC ≈ 0,038. Nếu tách theo đúng độ dài khóa, mỗi cột có IC gần 0,066.

### 2.5 Mã Hill và mã hoán vị

Mã Hill mã hóa theo khối bằng phép nhân ma trận: c = K·m mod 26, với K khả nghịch modulo 26. Nó che được tần suất chữ đơn, nhưng là phép biến đổi tuyến tính nên bị phá hoàn toàn bởi known-plaintext: có đủ n cặp khối độc lập là giải hệ phương trình để ra K. Mã hoán vị (transposition) giữ nguyên chữ nhưng đổi vị trí, nên tần suất chữ không đổi và dễ bị nhận ra.

Bài học: tuyến tính là điểm yếu chết người. Mã khối hiện đại phải chứa các phép biến đổi phi tuyến (S-box).

### 2.6 An toàn tuyệt đối theo Shannon

Hệ mật mã có bí mật hoàn hảo (perfect secrecy) nếu bản mã không cho kẻ tấn công thêm bất kì thông tin nào về bản rõ, với kẻ tấn công có sức mạnh tính toán vô hạn:

```latex
\Pr[M = m \mid C = c] = \Pr[M = m] \quad \text{với mọi } m \in M,\ c \in C
```

Định lý Shannon: mọi hệ có bí mật hoàn hảo đều cần |K| ≥ |M|, tức khóa phải dài ít nhất bằng thông điệp. One-time pad (OTP) đạt được: c = m XOR k, với k ngẫu nhiên đều, dài bằng m, chỉ dùng một lần.

```text
m = 1011
k = 0110
c = m XOR k = 1101        Giải mã: c XOR k = 1011 = m
```

Luận điểm chứng minh OTP: với bản mã c bất kì và bản rõ m bất kì, có đúng một khóa k = m XOR c cho ra c, mà mỗi khóa xuất hiện với xác suất 2^-n. Do đó Pr\[C = c | M = m\] = 2^-n không phụ thuộc m.

Cái giá của OTP: khóa dài bằng dữ liệu và không được dùng lại. Nếu tái sử dụng, c1 XOR c2 = m1 XOR m2, khóa biến mất và kẻ tấn công được phép XOR hai bản rõ với nhau, rất dễ tách. Do đó thực tế dùng mật mã dòng và mã khối, chỉ “gần như” an toàn về mặt tính toán, thay vì tuyệt đối.

### 2.7 Confusion, diffusion và dư thừa của ngôn ngữ

Shannon đề ra hai nguyên tắc thiết kế mã khối: confusion (quan hệ giữa khóa và bản mã phức tạp, thường làm bằng S-box phi tuyến) và diffusion (một bit đầu vào ảnh hưởng tới nhiều bit đầu ra, làm bằng hoán vị/trộn tuyến tính). AES và DES xây dựng theo đúng hai nguyên tắc này qua nhiều vòng. Ngôn ngữ tự nhiên có độ dư thừa (redundancy) lớn, nên văn bản đủ dài chỉ khớp với một khóa duy nhất; độ dài tối thiểu để điều đó xảy ra gọi là unicity distance.

### 2.8 Code: phá Vigenère bằng chỉ số trùng hợp và chi-bình phương

```python
FREQ = [8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966, 0.153,
        0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987, 6.327, 9.056,
        2.758, 0.978, 2.360, 0.150, 1.974, 0.074]   # % tiếng Anh, A..Z

def clean(s):
    return [ord(c) - 65 for c in s.upper() if c.isalpha()]

def vig(text, key, sign=1):
    k = clean(key)
    return "".join(chr((v + sign * k[i % len(k)]) % 26 + 65)
                   for i, v in enumerate(clean(text)))

def ic(v):
    n = len(v)
    cnt = [v.count(i) for i in range(26)]
    return sum(c * (c - 1) for c in cnt) / (n * (n - 1))

def key_length(ct, maxlen=15):
    v = clean(ct)
    avg = {L: sum(ic(v[j::L]) for j in range(L)) / L for L in range(1, maxlen + 1)}
    best = max(avg.values())
    return min(L for L, s in avg.items() if s > best - 0.005)   # L nhỏ nhất gần tốt nhất

def crack_column(col):
    n, best = len(col), (1e18, 0)
    for k in range(26):
        dec = [(x - k) % 26 for x in col]
        chi = sum((dec.count(i) - FREQ[i] / 100 * n) ** 2 / (FREQ[i] / 100 * n)
                  for i in range(26))
        best = min(best, (chi, k))
    return best[1]

def crack(ct):
    v = clean(ct)
    L = key_length(ct)
    return "".join(chr(crack_column(v[j::L]) + 65) for j in range(L))

assert vig("ATTACKATDAWN", "LEMON") == "LXFOPVEFRNHR"
```

Chỉ hoạt động ổn định khi bản mã đủ dài (vài trăm ký tự trở lên). Hãy thử với một đoạn văn tiếng Anh dài tự chọn và một khóa dài 5–8 ký tự.

### Bài tập chương 2

1. Giải mã KHOOR ZRUOG (mã dịch chuyển) bằng brute force và bằng tay.
2. Mã affine với a = 7, b = 3: mã hóa từ CRYPTO, tìm 7^-1 mod 26 và giải mã lại.
3. Vì sao khóa a = 13 không dùng được trong mã affine mô-đun 26?
4. Chứng minh OTP có bí mật hoàn hảo và chỉ ra cụ thể vì sao dùng lại khóa làm nó mất tính chất này.
5. Cho mã Hill 2×2 và hai cặp (bản rõ, bản mã) đã biết. Khôi phục ma trận khóa K.
6. Chạy mã ở mục 2.8 trên một đoạn văn bản 1000 ký tự; thử giảm dần độ dài và ghi lại độ dài tối thiểu để còn phá đúng.

## Chương 3. Mật mã đối xứng: mã khối, mã dòng, chế độ hoạt động

Mật mã đối xứng dùng cùng một khóa để mã hóa và giải mã. Nó nhanh hơn khóa công khai hàng nghìn lần nên là thành phần chịu tải chính trong hầu hết hệ thống. Thách thức là trao đổi khóa, sẽ giải ở Chương 5.

### 3.1 Mã khối và hoán vị giả ngẫu nhiên

Mã khối là một ánh xạ E\_k: {0,1}^n → {0,1}^n, với mỗi khóa k là một song ánh (hoán vị) của các khối n bit. Mục tiêu an toàn chuẩn là PRP (pseudorandom permutation): không phân biệt được E\_k với một hoán vị ngẫu nhiên thật sự nếu không biết k. Không gian hoán vị là (2^n)! lớn hơn không gian khóa rất nhiều, nên mã khối chỉ dùng một phần rất nhỏ trong số đó.

Hai cấu trúc thiết kế phổ biến:

- Mạng Feistel (DES): chia khối thành nửa trái L và nửa phải R. Mỗi vòng: L' = R, R' = L XOR F(R, k\_i). Ưu điểm: hàm F không cần khả nghịch, giải mã chỉ đảo thứ tự khóa vòng.
- Mạng thay thế-hoán vị (SPN, AES): mỗi vòng gồm thay thế phi tuyến (S-box), trộn tuyến tính (khuếch tán) và cộng khóa vòng. Tác động đúng confusion và diffusion của Shannon.

### 3.2 DES và vì sao nó bị thay thế

DES (1977): khối 64 bit, khóa 56 bit, 16 vòng Feistel. Khóa 56 bit chỉ có 2^56 khả năng, đã bị dò hết bằng phần cứng chuyên dụng từ cuối thập niên 1990. 3DES (mã hóa-giải mã-mã hóa với 2 hoặc 3 khóa) kéo dài tuổi thọ nhưng khối 64 bit gây tấn công va chạm khối (Sweet32) khi mã hóa nhiều dữ liệu, nên đã bị loại dần. DES vẫn đáng học để hiểu Feistel, S-box và hai phương pháp phân tích mã khối quan trọng: vi sai (differential) và tuyến tính (linear).

### 3.3 AES: cấu trúc và phép toán

AES (Rijndael, chuẩn FIPS 197): khối 128 bit, khóa 128, 192 hoặc 256 bit, tương ứng 10, 12, 14 vòng. Trạng thái là ma trận 4×4 byte. Mỗi vòng gồm bốn bước (vòng cuối bỏ MixColumns):

1. SubBytes: thay mỗi byte qua S-box. S-box lấy nghịch đảo của byte trong GF(2^8) rồi áp phép biến đổi affine. Đây là nguồn phi tuyến duy nhất.
2. ShiftRows: dịch vòng hàng i sang trái i byte.
3. MixColumns: nhân mỗi cột với ma trận cố định trên GF(2^8), khuếch tán byte trong cột.
4. AddRoundKey: XOR trạng thái với khóa vòng.

Trước vòng 1 có một AddRoundKey ban đầu. Khóa vòng sinh từ khóa chính bằng thuật toán mở rộng khóa (key schedule).

Trường GF(2^8) biểu diễn byte như đa thức bậc tối đa 7 hệ số 0/1, phép cộng là XOR, phép nhân lấy modulo đa thức bất khả quy:

```latex
m(x) = x^8 + x^4 + x^3 + x + 1
```

Ví dụ nhân với x (hay 0x02): dịch trái 1 bit; nếu bit cao nhất của byte gốc là 1 thì XOR thêm 0x1B. Chẳng hạn 0x57 nhân 0x02 = 0xAE; 0x80 nhân 0x02 = 0x00 XOR 0x1B = 0x1B.

AES-128 chưa bị phá trong thực tế: tấn công biết tốt nhất trên toàn bộ số vòng chỉ nhỉnh hơn dò hết không nhiều (khoảng 2^126). Rủi ro thực tế nằm ở cài đặt (tấn công kênh kề như cache-timing) và cách dùng.

### 3.4 Các chế độ hoạt động (modes of operation)

Mã khối chỉ xử lý đúng một khối. Để mã hóa dữ liệu dài cần một chế độ, và chọn sai chế độ là lỗi thực tế phổ biến hơn phá được AES.

| Chế độ | Công thức | Đặc điểm | Khuyến nghị |
| --- | --- | --- | --- |
| ECB | C\_i = E\_k(P\_i) | Khối giống nhau cho bản mã giống nhau, lộ mẫu (“con chim cánh cụt ECB”) | Không dùng cho dữ liệu dài |
| CBC | C\_i = E\_k(P\_i XOR C\_(i-1)), C\_0 = IV | Cần IV ngẫu nhiên, mã hóa tuần tự, cần đệm (padding) | Chỉ dùng khi buộc phải tương thích cũ, kèm MAC |
| CTR | C\_i = P\_i XOR E\_k(nonce ‖ i) | Biến mã khối thành mã dòng, song song, không đệm; cấm tái dùng nonce | Dùng được nhưng phải thêm MAC |
| GCM | CTR cộng tính toán GHASH trên GF(2^128) | Mã hóa kèm xác thực (AEAD), nonce 96 bit | Mặc định cho TLS 1.3 |

Lệnh nhớ thực dụng: mã hóa mà không xác thực là chưa an toàn. Luôn dùng AEAD (AES-GCM hoặc ChaCha20-Poly1305) và không bao giờ dùng lại cặp (khóa, nonce). Với AES-GCM, lặp nonce có thể làm lộ cả khóa xác thực.

### 3.5 Tấn công điển hình vào cách dùng mã khối

- Padding oracle (Vaudenay, 2002) trên CBC: nếu máy chủ phân biệt “padding sai” với “padding đúng”, kẻ tấn công khôi phục toàn bộ bản rõ từng byte mà không cần khóa, với khoảng 128 truy vấn trung bình mỗi byte. Đây là bài học kinh điển về việc phải xác thực trước khi giải mã.
- Bit-flipping trên CBC/CTR: đảo bit trong bản mã làm đảo đúng bit đó (CTR) hoặc làm hỏng một khối và đảo bit ở khối sau (CBC). Không có MAC thì không phát hiện.
- Tái dùng nonce trong CTR: hai thông điệp cùng keystream cho c1 XOR c2 = p1 XOR p2, y hệt lỗi OTP dùng lại khóa.
- Va chạm khối (birthday) khi mã hóa gần 2^(n/2) khối: với AES (n = 128) là khoảng 2^64 khối, cần đổi khóa trước ngưỡng đó.

### 3.6 Mã dòng và ChaCha20

Mã dòng sinh một dòng khóa giả ngẫu nhiên (keystream) từ khóa và nonce rồi XOR với bản rõ, theo tinh thần OTP nhưng dùng khóa ngắn. RC4 đã bị phá và bị cấm trong TLS. ChaCha20 (D. J. Bernstein) dùng các phép cộng, xoay bit, XOR (không cần bảng tra nên ít rủi ro kênh kề) và nhanh trên thiết bị không có lệnh AES phần cứng. Nó thường đi cùng Poly1305 thành AEAD (RFC 8439).

### 3.7 Code: so sánh ECB và CTR, và tấn công dùng lại nonce

Dùng thư viện cryptography (pip install cryptography) để thấy hậu quả của chế độ sai. Đây là mã minh họa để học, không phải mẫu cho sản phẩm.

```python
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = os.urandom(16)

def ecb(data):
    e = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return e.update(data) + e.finalize()

def ctr(data, nonce):
    e = Cipher(algorithms.AES(key), modes.CTR(nonce)).encryptor()
    return e.update(data) + e.finalize()

# 1) ECB lộ mẫu: hai khối giống nhau cho hai khối mã giống nhau
block = b"YELLOW SUBMARINE"
ct = ecb(block * 2)
print(ct[:16] == ct[16:])          # True

# 2) CTR tái dùng nonce: c1 XOR c2 = p1 XOR p2
nonce = os.urandom(16)
p1, p2 = b"attack at dawn!!", b"retreat at dusk!"
c1, c2 = ctr(p1, nonce), ctr(p2, nonce)
x1 = bytes(a ^ b for a, b in zip(c1, c2))
x2 = bytes(a ^ b for a, b in zip(p1, p2))
print(x1 == x2)                    # True

# 3) AEAD: sửa bản mã sẽ bị phát hiện
aes = AESGCM(key)
n = os.urandom(12)
ct = bytearray(aes.encrypt(n, b"chuyen 10 trieu", b"header"))
ct[0] ^= 1
try:
    aes.decrypt(n, bytes(ct), b"header")
except Exception:
    print("phat hien bi sua")
```

### Bài tập chương 3

1. Tính tay một vòng Feistel 8 bit với F(R, k) = R XOR k, kiểm tra giải mã đảo đúng thứ tự khóa.
2. Tính 0x57 · 0x13 trong GF(2^8) với đa thức bất khả quy của AES (đáp số chuẩn: 0xFE).
3. Cài đặt AES-128 từ đầu (SubBytes, ShiftRows, MixColumns, AddRoundKey, key schedule) và khớp test vector FIPS 197 Appendix B/C.
4. Hiện thực hóa tấn công padding oracle đối với một máy chủ CBC tự dựng ở localhost (bài Cryptopals set 3, challenge 17).
5. Vì sao mã hóa AES-CTR với nonce đếm 0, 1, 2, … an toàn khi mỗi khóa chỉ dùng một lần, nhưng không an toàn khi nhiều thiết bị cùng dùng một khóa?

## Chương 4. Hàm băm, MAC và băm mật khẩu

Mã hóa chỉ giữ bí mật. Để phát hiện sửa đổi và xác thực nguồn gốc ta cần hàm băm và mã xác thực thông điệp (MAC). Đây là hai công cụ dùng nhiều nhất sau mã khối.

### 4.1 Hàm băm mật mã và ba tính chất an toàn

Hàm băm H nhận chuỗi bất kì và trả về đầu ra cố định n bit. Ba tính chất, kèm chi phí tấn công lý tưởng:

| Tính chất | Phát biểu | Chi phí tấn công tốt nhất |
| --- | --- | --- |
| Kháng tiền ảnh (preimage) | Cho h, không tìm được x để H(x) = h | khoảng 2^n |
| Kháng tiền ảnh thứ hai | Cho x, không tìm được x' ≠ x để H(x') = H(x) | khoảng 2^n |
| Kháng va chạm (collision) | Không tìm được cặp x ≠ x' để H(x) = H(x') | khoảng 2^(n/2) (nghịch lý ngày sinh) |

Kháng va chạm là tính chất mạnh nhất và cũng là cái bị phá đầu tiên. Thêm vào đó là hiệu ứng tuyết lở (avalanche): đổi 1 bit đầu vào phải đổi khoảng một nửa số bit đầu ra.

### 4.2 Các họ hàm băm

- MD5 (128 bit): va chạm đã được tìm ra năm 2004 (Wang). Không dùng cho an toàn.
- SHA-1 (160 bit): va chạm thực tế “SHAttered” được công bố năm 2017. Không dùng cho chữ ký và chứng chỉ.
- SHA-2 (SHA-256, SHA-512, …), chuẩn FIPS 180-4: hiện vẫn an toàn và dùng rộng rãi nhất.
- SHA-3 (Keccak), chuẩn FIPS 202: dùng cấu trúc sponge, khác Merkle-Damgård nên không dính tấn công mở rộng độ dài.
- BLAKE2, BLAKE3: rất nhanh, dùng nhiều trong phần mềm.

Giá trị để kiểm tra cài đặt: SHA-256("abc") = ba7816bf 8f01cfea 414140de 5dae2223 b00361a3 96177a9c b410ff61 f20015ad.

### 4.3 Cấu trúc Merkle-Damgård và tấn công mở rộng độ dài

MD5, SHA-1, SHA-2 chia thông điệp thành khối, đệm đến bội số độ dài khối (có kèm độ dài gốc), rồi nối chuỗi hàm nén f: h\_i = f(h\_(i-1), m\_i), bắt đầu từ IV cố định. Đầu ra chính là trạng thái cuối, vì thế kẻ tấn công biết H(m) có thể tiếp tục băm thêm dữ liệu mà không cần biết m: đây là tấn công mở rộng độ dài (length extension).

Hệ quả thực tế: tag = H(k || m) là cách làm MAC SAI với SHA-2. Kẻ tấn công từ (m, tag) tính được tag hợp lệ cho m || padding || m' mà không biết k. Dùng HMAC thay vì tự ghép.

### 4.4 MAC và HMAC

MAC tạo thẻ xác thực t = MAC(k, m). Yêu cầu an toàn chuẩn là EUF-CMA: ngay cả khi kẻ tấn công xin thẻ cho nhiều thông điệp tự chọn, hắn vẫn không tạo được thẻ hợp lệ cho thông điệp mới.

HMAC (RFC 2104, FIPS 198-1) dùng hàm băm H với khối B byte:

```latex
\mathrm{HMAC}(k, m) = H\big((k' \oplus \mathrm{opad}) \,\|\, H((k' \oplus \mathrm{ipad}) \,\|\, m)\big)
```

Trong đó k' là khóa được đệm số 0 đến B byte (nếu khóa dài hơn B thì băm trước), ipad là byte 0x36 lặp lại, opad là byte 0x5c lặp lại. HMAC an toàn kể cả khi hàm nén chỉ là PRF, nên HMAC-MD5 vẫn chưa bị phá dù MD5 đã hỏng va chạm (vẫn nên tránh).

Các MAC khác: CMAC (dựa trên mã khối, sửa lỗi độ dài biến đổi của CBC-MAC thô); Poly1305 (MAC một lần nhanh, dùng trong ChaCha20-Poly1305). Khi so sánh thẻ, phải so sánh thời gian hằng (constant-time) để không lộ thông tin qua thời gian phản hồi.

### 4.5 Kết hợp mã hóa và MAC

Thứ tự an toàn đã được chứng minh là Encrypt-then-MAC: mã hóa trước, rồi tính MAC trên bản mã và kiểm tra MAC trước khi giải mã. Các thứ tự MAC-then-Encrypt hay Encrypt-and-MAC dễ dẫn tới tấn công (padding oracle ở Chương 3). Cách thực dụng nhất: dùng sẵn AEAD (AES-GCM, ChaCha20-Poly1305), đóng gói cả hai bước và cho phép xác thực thêm dữ liệu không mã hóa (AAD, như tiêu đề gói tin).

### 4.6 Băm mật khẩu và hàm dẫn xuất khóa

Lưu mật khẩu bằng SHA-256 thuần là sai, vì SHA-256 quá nhanh: GPU thử hàng tỉ mật khẩu mỗi giây. Cần hàm băm chậm có thể điều chỉnh chi phí, kèm salt ngẫu nhiên riêng cho từng người dùng để chống bảng tra (rainbow table) và chống dò song song:

- PBKDF2: lặp HMAC nhiều lần, chỉ tốn thời gian CPU.
- bcrypt: dựa trên Blowfish, tốn thời gian CPU và một ít bộ nhớ.
- scrypt, Argon2 (thắng cuộc thi PHC 2015): tốn nhiều bộ nhớ, gây khó cho GPU/ASIC. Argon2id là lựa chọn được khuyến nghị hiện nay.

Các tham số (số vòng, bộ nhớ) cần tra theo khuyến nghị cập nhật của OWASP khi triển khai, vì chúng thay đổi theo năm.

### 4.7 Ứng dụng khác của hàm băm

- Cây Merkle: băm các lá rồi băm cặp lên trên đến gốc. Chứng minh một phần tử thuộc tập chỉ cần O(log N) băm. Dùng trong Git, Certificate Transparency, blockchain.
- Cam kết (commitment): c = H(m || r) với r ngẫu nhiên; giấu được m (hiding) và khó đổi m sau (binding).
- Chuỗi băm (hash chain): nền tảng của mật khẩu dùng một lần (OTP dạng S/KEY) và chứng minh công việc (proof of work).

### 4.8 Code: tuyết lở, HMAC tự viết và va chạm ngày sinh

```python
import hashlib, hmac, os

# 1) Hiệu ứng tuyết lở: đổi 1 bit đầu vào
m = bytearray(b"hello world")
h1 = hashlib.sha256(m).digest()
m[0] ^= 1
h2 = hashlib.sha256(m).digest()
diff = bin(int.from_bytes(h1, "big") ^ int.from_bytes(h2, "big")).count("1")
print(diff, "/ 256 bit khác nhau")    # khoảng 128

# 2) HMAC-SHA256 tự viết, đối chiếu thư viện
def hmac_sha256(key, msg):
    B = 64
    if len(key) > B:
        key = hashlib.sha256(key).digest()
    key = key.ljust(B, b"\x00")
    ipad = bytes(c ^ 0x36 for c in key)
    opad = bytes(c ^ 0x5C for c in key)
    return hashlib.sha256(opad + hashlib.sha256(ipad + msg).digest()).digest()

k, msg = os.urandom(20), b"thong diep"
assert hmac_sha256(k, msg) == hmac.new(k, msg, hashlib.sha256).digest()
assert hmac.compare_digest(hmac_sha256(k, msg), hmac.new(k, msg, hashlib.sha256).digest())

# 3) Tìm va chạm trên SHA-256 cắt còn 32 bit: khoảng 2^16 · 1,25 ≈ 82 000 lần thử
def trunc32(x):
    return int.from_bytes(hashlib.sha256(x).digest()[:4], "big")

seen, i = {}, 0
while True:
    x = str(i).encode()
    h = trunc32(x)
    if h in seen:
        print("va chạm:", seen[h], x, hex(h), "sau", i + 1, "lần thử")
        break
    seen[h] = x
    i += 1
```

Phép thử 3 kiểm chứng nghịch lý ngày sinh bằng số: không phải duyệt 2^32 giá trị mà chỉ cần vài chục ngàn.

### Bài tập chương 4

1. Chứng minh một hàm băm kháng va chạm thì kháng tiền ảnh thứ hai (gợi ý: chứng minh phản đề).
2. Tính xác suất có va chạm khi băm 2^20 giá trị với đầu ra 64 bit, dùng công thức xấp xỉ 1 − e^(−k^2 / 2N).
3. Giải thích bằng lời cách kẻ tấn công mở rộng độ dài dùng được cho tag = SHA-256(k || m), và vì sao HMAC chặn được.
4. Dựng cây Merkle cho 8 tệp và viết hàm kiểm tra đường chứng minh thuộc cho một lá.
5. Đo thời gian PBKDF2, bcrypt và Argon2 trên máy của bạn với nhiều tham số, rồi ước lượng chi phí dò 1 tỉ mật khẩu.

## Chương 5. Mật mã khóa công khai: Diffie-Hellman, RSA, ECC

Mật mã đối xứng cần hai bên đã chia sẻ khóa. Khóa công khai giải bài toán đó: mỗi bên có cặp khóa (công khai, riêng), người lạ có thể thỏa thuận khóa hoặc gửi tin mật qua kênh ai cũng nghe được. Độ an toàn dựa vào các bài toán một chiều của Chương 0.

### 5.1 Trao đổi khóa Diffie-Hellman (1976)

Hai bên thống nhất số nguyên tố p và phần tử sinh g công khai. Alice chọn a bí mật, gửi A = g^a mod p. Bob chọn b bí mật, gửi B = g^b mod p. Cả hai tính ra cùng khóa chung:

```latex
K = B^a = (g^b)^a = g^{ab} = (g^a)^b = A^b \pmod p
```

Kẻ nghe lén thấy p, g, A, B nhưng muốn tính g^(ab) phải giải bài toán Diffie-Hellman tính toán (CDH), khó chừng nào log rời rạc còn khó.

Ví dụ số nhỏ: p = 23, g = 5, Alice chọn a = 6, Bob chọn b = 15.

```text
A = 5^6  mod 23 = 8
B = 5^15 mod 23 = 19
Alice: K = B^a = 19^6  mod 23 = 2
Bob  : K = A^b = 8^15  mod 23 = 2        -> khóa chung K = 2
```

Diffie-Hellman thuần không xác thực: kẻ tấn công người-ở-giữa (MITM) đứng giữa, thỏa thuận khóa riêng với mỗi bên. Phải kết hợp chữ ký số (Chương 6). Dùng khóa DH tạm thời (ephemeral) mỗi phiên cho bí mật về trước (forward secrecy): lộ khóa dài hạn sau này không mở được lưu lượng cũ.

### 5.2 RSA

Sinh khóa:

1. Chọn hai số nguyên tố lớn p ≠ q; n = p·q; phi = (p − 1)(q − 1).
2. Chọn e với gcd(e, phi) = 1 (thường e = 65537).
3. Tính d = e^-1 mod phi (Euclid mở rộng).
4. Khóa công khai (n, e); khóa riêng d (giữ cả p, q để tăng tốc).

Mã hóa và giải mã (m < n):

```latex
c = m^e \bmod n, \qquad m = c^d \bmod n
```

Tại sao đúng: vì ed ≡ 1 (mod phi) nên ed = 1 + k·phi, suy ra m^(ed) = m·(m^phi)^k ≡ m (mod n) theo định lý Euler (khi gcd(m, n) = 1; trường hợp còn lại dùng CRT). Tính an toàn: biết n mà không phân tích được n thì không tính được phi, không tính được d. Ngược lại, biết phi hay d là phân tích được n.

Ví dụ kinh điển: p = 61, q = 53.

```text
n = 61·53 = 3233,  phi = 60·52 = 3120
e = 17,  d = 2753     (17·2753 = 46801 = 15·3120 + 1)
Mã hóa  m = 65:  c = 65^17   mod 3233 = 2790
Giải mã        :  m = 2790^2753 mod 3233 = 65
```

Khóa RSA 2048 bit cho khoảng 112 bit an toàn, 3072 bit cho khoảng 128 bit (theo NIST SP 800-57).

### 5.3 Vì sao “RSA sách” (textbook RSA) không dùng được

- Xác định: cùng m cho cùng c, kẻ tấn công đoán thử và so bản mã, không đạt được an toàn ngữ nghĩa (CPA).
- Tính nhân: Enc(m1)·Enc(m2) = Enc(m1·m2), nên sửa bản mã có kiểm soát được.
- Thông điệp ngắn và e nhỏ: nếu m^e < n thì c = m^e không modulo, chỉ cần lấy căn bậc e. Đây cũng là gốc của tấn công phát sóng Håstad.

Giải pháp là đệm ngẫu nhiên có cấu trúc: RSA-OAEP cho mã hóa, RSA-PSS cho chữ ký. Đệm PKCS#1 v1.5 cũ bị tấn công Bleichenbacher (1998) khi máy chủ tiết lộ đệm đúng hay sai, tương tự padding oracle ở Chương 3.

Một số sai lầm triển khai kinh điển: p và q quá gần nhau (phân tích Fermat nhanh), dùng chung n cho nhiều người, d quá nhỏ (tấn công Wiener), sinh số nguyên tố bằng bộ ngẫu nhiên yếu (hai khóa chung một số nguyên tố thì gcd(n1, n2) lộ ngay).

### 5.4 Kiểm tra nguyên tố Miller-Rabin

Sinh khóa RSA cần tìm số nguyên tố 1024 bit: chọn số lẻ ngẫu nhiên rồi kiểm tra. Mật độ số nguyên tố quanh N là khoảng 1/ln N, nên thử vài trăm ứng viên là đủ. Miller-Rabin là kiểm tra xác suất: với n hợp số, mỗi lần thử với cơ số ngẫu nhiên sai với xác suất nhỏ hơn 1/4, nên k lần thử cho xác suất nhầm tối đa 4^-k.

### 5.5 Mật mã đường cong elliptic (ECC)

ECC dùng nhóm các điểm trên đường cong y^2 = x^3 + ax + b modulo p cùng điểm vô cực. Phép cộng điểm định nghĩa bằng hình học (đường thẳng cắt cong), tính bằng công thức: với P ≠ Q, độ dốc l = (y2 − y1)/(x2 − x1); với P = Q, l = (3x1^2 + a)/(2y1); khi đó:

```latex
x_3 = \lambda^2 - x_1 - x_2, \qquad y_3 = \lambda (x_1 - x_3) - y_1 \pmod p
```

Phép nhân vô hướng kP (cộng P với chính nó k lần) tính nhanh bằng nhân đôi và cộng (tương tự bình phương-nhân). Bài toán log rời rạc trên đường cong (ECDLP): cho P và Q = kP, tìm k. Không có thuật toán dưới mũ tổng quát cho đường cong tốt, nên ECC 256 bit đạt khoảng 128 bit an toàn, tương đương RSA 3072 bit với khóa ngắn hơn nhiều.

Ví dụ số nhỏ: đường cong y^2 = x^3 + 2x + 2 modulo 17, điểm G = (5, 1) có cấp 19. Tính 2G: l = (3·5^2 + 2)/(2·1) = 77/2 ≡ 9·9 = 81 ≡ 13 (vì 2^-1 = 9 mod 17); x3 = 13^2 − 10 = 159 ≡ 6; y3 = 13·(5 − 6) − 1 = −14 ≡ 3. Vậy 2G = (6, 3).

Các đường cong chuẩn phổ biến: NIST P-256, Curve25519 (trao đổi khóa X25519) và Ed25519 (chữ ký). ECDH là Diffie-Hellman trên nhóm điểm: Alice gửi aG, Bob gửi bG, khóa chung là abG.

### 5.6 Mã hóa lai và các khái niệm an toàn

Khóa công khai chậm và chỉ mã hóa được thông điệp ngắn nên trong thực tế dùng mã hóa lai: dùng khóa công khai (hay DH) để thỏa thuận một khóa đối xứng, rồi mã hóa dữ liệu bằng AEAD. Mô hình KEM-DEM là cách chính thức hóa việc này.

Các mức an toàn tăng dần cho mã hóa: OW (không đảo ngược được), IND-CPA (không phân biệt được hai bản rõ), IND-CCA2 (vẫn không phân biệt được dù được nhờ giải mã các bản mã khác). Mức mục tiêu cho mã hóa hiện đại là IND-CCA2. Lý thuyết chi tiết sẽ đào sâu ở Chương 9.

### 5.7 Code: RSA, Miller-Rabin, DH và ECC bản nhỏ

```python
import random

def is_prime(n, k=20):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def gen_prime(bits):
    while True:
        c = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(c):
            return c

def rsa_keygen(bits=512, e=65537):
    while True:
        p, q = gen_prime(bits // 2), gen_prime(bits // 2)
        phi = (p - 1) * (q - 1)
        if p != q and phi % e != 0:
            return (p * q, e), (p * q, pow(e, -1, phi))   # Python >= 3.8

# Kiểm tra bằng ví dụ tay
assert pow(65, 17, 3233) == 2790 and pow(2790, 2753, 3233) == 65
pub, prv = rsa_keygen()
m = 123456789
assert pow(pow(m, pub[1], pub[0]), prv[1], prv[0]) == m

# Diffie-Hellman bản nhỏ
p, g, a, b = 23, 5, 6, 15
assert pow(g, a, p) == 8 and pow(g, b, p) == 19
assert pow(pow(g, b, p), a, p) == pow(pow(g, a, p), b, p) == 2

# Đường cong y^2 = x^3 + 2x + 2 (mod 17)
P, A = 17, 2
def ec_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    (x1, y1), (x2, y2) = p1, p2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if p1 == p2:
        lam = (3 * x1 * x1 + A) * pow(2 * y1, -1, P) % P
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    return (x3, (lam * (x1 - x3) - y1) % P)

def ec_mul(k, pt):
    r = None
    while k:
        if k & 1:
            r = ec_add(r, pt)
        pt = ec_add(pt, pt)
        k >>= 1
    return r

G = (5, 1)
assert ec_mul(2, G) == (6, 3) and ec_mul(19, G) is None
```

Lưu ý: `random` không an toàn mật mã. Trong mã thật phải dùng `secrets` hoặc bộ sinh số của hệ điều hành (os.urandom).

### Bài tập chương 5

1. Với p = 11, q = 13, e = 7, hãy tính n, phi, d và mã hóa m = 9, rồi giải mã bằng tay.
2. Chứng minh: biết phi(n) và n thì phân tích được n = pq (gợi ý: p + q = n − phi + 1, giải phương trình bậc hai).
3. Thực hiện tấn công phân tích Fermat trên n với p, q cách nhau dưới 1000.
4. Vẽ tập tất cả điểm trên đường cong y^2 = x^3 + 2x + 2 modulo 17 và đếm lại cấp 19.
5. Tìm hai khóa RSA dùng chung một số nguyên tố và phân tích cả hai bằng gcd (bài CryptoHack, Cryptopals set 5).
6. Thực hiện MITM trên DH thuần với ba tiến trình (Alice, Bob, Mallory) và đề xuất cách chặn.

## Chương 6. Chữ ký số, PKI và TLS

Chương này ghép các mảnh đã học thành một giao thức chạy thật: TLS, thứ bạn dùng mỗi lần mở một trang https. Trước đó cần hai thành phần: chữ ký số để chứng minh danh tính, và PKI để biết khóa công khai nào thuộc về ai.

### 6.1 Chữ ký số

Chữ ký số gồm ba thuật toán: Gen sinh cặp khóa (sk, pk), Sign(sk, m) → σ, Verify(pk, m, σ) → đúng/sai. Nó đảm bảo xác thực nguồn gốc, toàn vẹn và chống chối bỏ (khác MAC, vì ai có pk cũng kiểm tra được nhưng chỉ chủ sk mới ký được). An toàn chuẩn là EUF-CMA giống MAC. Thực tế luôn ký trên băm (hash-then-sign), không ký trực tiếp dữ liệu dài.

Chữ ký RSA: σ = H(m)^d mod n, kiểm tra σ^e mod n có bằng H(m) không. Phải dùng đệm RSA-PSS chứ không phải RSA thuần, vì cùng lý do tính nhân ở Chương 5 (kẻ tấn công nhân hai chữ ký để ra chữ ký giả).

### 6.2 ECDSA, EdDSA và lỗi dùng lại nonce

Giả sử đường cong có điểm cơ sở G cấp n, khóa riêng d, khóa công khai Q = dG, h là giá trị băm của thông điệp. ECDSA ký với nonce ngẫu nhiên k:

```latex
R = kG,\quad r = x(R) \bmod n,\quad s = k^{-1}(h + r d) \bmod n,\quad \sigma = (r, s)
```

Kiểm tra: w = s^-1 mod n; u1 = h·w; u2 = r·w; X = u1·G + u2·Q; chấp nhận nếu x(X) mod n = r. Đúng vì u1·G + u2·Q = (h + r d)·s^-1·G = kG = R.

Nonce k phải bí mật và không bao giờ lặp. Nếu hai chữ ký dùng cùng k (nhận ra qua cùng giá trị r), ta giải ra k rồi d:

```latex
k = \frac{h_1 - h_2}{s_1 - s_2} \bmod n, \qquad d = \frac{s_1 k - h_1}{r} \bmod n
```

Lỗi này đã làm lộ khóa ký của Sony PlayStation 3 (khoảng 2010) và nhiều ví Bitcoin. Ví dụ số trên đường cong nhỏ ở Chương 5 (n = 19): d = 7, Q = (0, 6), cùng k = 3; h1 = 5 cho (r, s1) = (10, 6) và h2 = 11 cho (10, 8). Khôi phục: k = (5 − 11)/(6 − 8) = 3, d = (6·3 − 5)/10 = 13·2 = 26 ≡ 7.

EdDSA (Ed25519) loại bỏ rủi ro này bằng cách tạo nonce xác định từ khóa riêng và thông điệp, và cũng nhanh hơn. Với ECDSA có thể dùng nonce xác định theo RFC 6979.

### 6.3 Hạ tầng khóa công khai (PKI)

Chữ ký chỉ đúng khi biết pk thật sự của ai. Chứng chỉ X.509 là một tuyên bố “khóa công khai này thuộc về chủ thể kia” do cơ quan chứng thực (CA) ký. Trường chính: chủ thể (subject, gồm tên miền trong SAN), khóa công khai, bên phát hành (issuer), thời hạn, các phần mở rộng, và chữ ký của CA.

- Chuỗi tin cậy: chứng chỉ lá → CA trung gian → CA gốc. CA gốc nằm sẵn trong kho tin cậy của trình duyệt/hệ điều hành.
- Thu hồi: CRL (danh sách thu hồi), OCSP (hỏi trạng thái trực tuyến), OCSP stapling (máy chủ gửi kèm câu trả lời đã ký).
- Certificate Transparency: nhật ký công khai chỉ thêm vào (cây Merkle) để phát hiện CA cấp chứng chỉ sai.
- Let's Encrypt với giao thức ACME cấp chứng chỉ miễn phí tự động; PGP dùng mô hình mạng lưới tin cậy (web of trust) thay vì CA.

Rủi ro cốt lõi của PKI: chỉ cần một CA nào đó trong kho tin cậy bị xâm nhập hay cấp sai là kẻ tấn công có chứng chỉ hợp lệ cho tên miền bất kì (vụ DigiNotar 2011 là ví dụ).

### 6.4 TLS 1.3 (RFC 8446)

TLS cho kết nối bí mật, toàn vẹn và xác thực máy chủ trên TCP. Bản 1.3 đã bỏ các lựa chọn yếu (RSA key exchange, CBC, RC4, nén, SHA-1) và chỉ còn trao đổi khóa tạm thời (EC)DHE cùng mã hóa AEAD (AES-GCM, ChaCha20-Poly1305), nên bắt tay chỉ tốn 1 vòng tròn (1-RTT).

Bắt tay rút gọn:

1. ClientHello: client gửi phiên bản, danh sách bộ mã, và phần chia sẻ khóa DH tạm thời (key\_share) ngay lập tức.
2. ServerHello: server chọn bộ mã và gửi key\_share của mình. Từ đây hai bên đã tính được bí mật chung và dẫn xuất khóa bằng HKDF; mọi thứ sau đã được mã hóa.
3. Server gửi Certificate (chuỗi chứng chỉ) và CertificateVerify (chữ ký trên toàn bộ bản ghi bắt tay, chứng minh sở hữu khóa riêng), rồi Finished (MAC trên bản ghi bắt tay).
4. Client kiểm tra chuỗi chứng chỉ, tên miền, chữ ký, Finished; gửi Finished của mình. Dữ liệu ứng dụng bắt đầu chạy.

Các ý then chốt: DHE tạm thời cho bí mật về trước; chữ ký trên toàn bộ bản ghi bắt tay chống MITM và chống hạ cấp phiên bản; 0-RTT cho phép gửi dữ liệu sớm nhưng có thể bị phát lại (replay), nên chỉ dùng cho yêu cầu an toàn khi lặp.

Lịch sử tấn công vào TLS đáng biết: POODLE (SSL 3.0, đệm CBC), BEAST, CRIME/BREACH (mã hóa nén rò rỉ), Lucky13, FREAK và Logjam (ép hạ bộ mã xuất khẩu yếu), Heartbleed (lỗi cài đặt trong OpenSSL năm 2014, lộ bộ nhớ máy chủ). Phần lớn không phải phá được thuật toán mà là lỗi giao thức, cài đặt hoặc tương thích ngược.

### 6.5 Thực hành

- Xem chuỗi chứng chỉ của một trang: `openssl s_client -connect example.com:443 -servername example.com -tls1_3 -showcerts`.
- Bắt gói bắt tay bằng Wireshark (lọc `tls.handshake`), tìm key\_share, nhận ra “mọi thứ sau ServerHello là dữ liệu mã hóa”. Để giải mã, đặt biến môi trường SSLKEYLOGFILE cho trình duyệt rồi nạp tệp khóa vào Wireshark.
- Tự tạo CA gốc, chứng chỉ lá và chạy máy chủ TLS ở localhost bằng `openssl req`, `openssl x509`, rồi xem trình duyệt chấp nhận khi nạp CA gốc.

### 6.6 Code: ECDSA và Ed25519 bằng thư viện

```python
from cryptography.hazmat.primitives.asymmetric import ec, ed25519
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature

msg = b"chuyen 10 trieu cho B"

# ECDSA P-256
sk = ec.generate_private_key(ec.SECP256R1())
sig = sk.sign(msg, ec.ECDSA(hashes.SHA256()))
sk.public_key().verify(sig, msg, ec.ECDSA(hashes.SHA256()))

# Ed25519: nonce xác định, chữ ký 64 byte
sk2 = ed25519.Ed25519PrivateKey.generate()
sig2 = sk2.sign(msg)
assert len(sig2) == 64 and sig2 == sk2.sign(msg)    # cùng tin, cùng chữ ký

try:
    sk2.public_key().verify(sig2, msg + b"0")
except InvalidSignature:
    print("chữ ký không khớp tin đã sửa")
```

### Bài tập chương 6

1. Chứng minh kiểm tra ECDSA đúng (xác nhận u1·G + u2·Q = kG).
2. Cài ECDSA trên đường cong nhỏ ở Chương 5 và viết mã khôi phục khóa riêng từ hai chữ ký dùng chung nonce.
3. Giải thích vì sao RSA thuần cho phép giả mạo chữ ký khi không băm: cho σ1 = m1^d, σ2 = m2^d, dựng chữ ký cho m1·m2.
4. Một CA bị lộ khóa gốc thì hệ quả gì? Viết kế hoạch ứng phó cho một tổ chức phụ thuộc CA đó.
5. Mô tả bằng lời từng bước của một lần bắt tay TLS 1.3 mà bạn bắt được bằng Wireshark và đánh dấu gói nào đã mã hóa.

## Chương 7. Xác thực, kiểm soát truy cập, an toàn phần mềm, web và mạng

Mật mã tốt vẫn thất bại nếu hệ thống xung quanh có lỗ hổng. Chương này chuyển từ toán sang kỹ thuật hệ thống: ai đang nói chuyện với máy (xác thực), được làm gì (phân quyền), và mã nguồn có bị lợi dụng không.

Quy tắc đạo đức và pháp lý: chỉ thực hành tấn công trên hệ thống của chính bạn, máy ảo cô lập hoặc nền tảng luyện tập được cho phép (DVWA, OWASP Juice Shop, PortSwigger Web Security Academy, OverTheWire, pwn.college). Thử vào hệ thống của người khác khi chưa được cho phép là vi phạm pháp luật.

### 7.1 Xác thực người dùng

Ba loại yếu tố: cái bạn biết (mật khẩu), cái bạn có (điện thoại, khóa phần cứng), cái bạn là (sinh trắc học). Xác thực đa yếu tố (MFA) kết hợp ít nhất hai loại khác nhau.

- Mật khẩu: lưu dưới dạng băm chậm có salt (Chương 4). Các tấn công điển hình: dò từ điển, credential stuffing (dùng mật khẩu lộ từ trang khác), phishing. Biện pháp: giới hạn số lần thử, kiểm tra mật khẩu bị lộ, không ép đổi mật khẩu định kì vô lý.
- Challenge-response: máy chủ gửi số ngẫu nhiên (nonce), người dùng trả MAC hoặc chữ ký trên nonce đó, nên mỗi lần khác nhau và chống phát lại.
- Mã một lần HOTP/TOTP (RFC 4226, RFC 6238): HMAC của bộ đếm hoặc thời gian rồi cắt ngắn.
- FIDO2/WebAuthn (passkey): thiết bị giữ khóa riêng, trả lời challenge bằng chữ ký, khóa gắn với tên miền nên trang phishing không dùng lại được. Đây là lựa chọn kháng phishing mạnh nhất hiện nay.
- Kerberos (vé do KDC cấp, dùng trong miền Windows) và OAuth 2.0/OpenID Connect (đăng nhập một lần, ủy quyền) là hai giao thức xác thực/ủy quyền quan trọng để đọc tiếp sau.

Công thức HOTP với d chữ số; TOTP lấy bộ đếm theo thời gian với bước X = 30 giây:

```latex
\mathrm{HOTP}(K, C) = \mathrm{Truncate}\big(\mathrm{HMAC\text{-}SHA1}(K, C)\big) \bmod 10^{d}, \qquad C = \left\lfloor \frac{T - T_0}{X} \right\rfloor
```

### 7.2 Kiểm soát truy cập

- DAC: chủ sở hữu tự quyết định quyền (quyền tệp Unix: chmod, chown).
- MAC (bắt buộc): hệ thống áp chính sách theo nhãn bảo mật (SELinux).
- RBAC: quyền gắn với vai trò, người dùng gắn với vai trò. ABAC: quyền theo thuộc tính (người, tài nguyên, ngữ cảnh).
- ACL (danh sách theo đối tượng) và capability (vé theo chủ thể).

Hai mô hình cổ điển để suy luận chính thức: Bell-LaPadula bảo vệ bí mật (không đọc lên mức cao hơn, không ghi xuống mức thấp hơn) và Biba bảo vệ toàn vẹn (không đọc xuống mức thấp hơn, không ghi lên mức cao hơn). Hai mô hình ngược chiều nhau vì mục tiêu khác nhau.

### 7.3 Lỗi bộ nhớ và cơ chế phòng thủ

C/C++ không kiểm tra biên mảng. Ghi vào bộ đệm quá kích thước (buffer overflow) trên ngăn xếp có thể ghi đè địa chỉ trả về và chuyển quyền điều khiển. Các lớp lỗi liên quan: tràn số nguyên, chuỗi định dạng, use-after-free, double free.

Các lớp phòng thủ chính, mỗi lớp chặn một kỹ thuật:

| Biện pháp | Chặn cái gì |
| --- | --- |
| Stack canary | Phát hiện ghi đè trên ngăn xếp trước khi hàm trả về |
| NX/DEP | Không cho thực thi mã nằm trong vùng dữ liệu |
| ASLR | Xáo trộn địa chỉ để kẻ tấn công không đoán được vị trí |
| CFI | Giới hạn luồng điều khiển về các đích hợp lệ |
| Ngôn ngữ an toàn bộ nhớ (Rust, Go, Java) | Loại bỏ cả lớp lỗi bộ nhớ từ gốc |

Kẻ tấn công đã vòng qua NX bằng cách tái sử dụng mã sẵn có (return-oriented programming, ROP), vì thế các lớp phòng thủ phải dùng cùng nhau. Hãy học phần này qua các bài lab có hướng dẫn (pwn.college, OverTheWire Narnia) thay vì chỉ đọc.

### 7.4 An toàn ứng dụng web

Danh sách OWASP Top 10 tổng hợp rủi ro web phổ biến nhất; các mục bạn nên nắm trước:

- Kiểm soát truy cập hỏng (broken access control, gồm IDOR: đổi id trên URL để xem dữ liệu người khác). Đây là lỗi phổ biến nhất.
- Tiêm mã (injection): SQL injection, lệnh hệ điều hành. Nguyên nhân: trộn dữ liệu người dùng vào câu lệnh. Cách sửa: truy vấn tham số hóa.
- XSS: chèn script vào trang nạn nhân (lưu trữ, phản chiếu, DOM). Cách sửa: mã hóa đầu ra theo ngữ cảnh, Content-Security-Policy, cookie HttpOnly.
- CSRF: lừa trình duyệt nạn nhân gửi yêu cầu có cookie. Cách sửa: SameSite cookie, token chống CSRF.
- SSRF: lừa máy chủ gọi tới tài nguyên nội bộ. Lỗi cấu hình, thành phần cũ, ghi nhật ký thiếu.

Ví dụ SQL injection và cách sửa bằng truy vấn tham số hóa (chạy trên SQLite trong bộ nhớ, an toàn):

```python
import sqlite3
db = sqlite3.connect(":memory:")
c = db.cursor()
c.execute("CREATE TABLE users(name TEXT, pw TEXT)")
c.execute("INSERT INTO users VALUES('admin', 's3cret')")

def login_sai(n, p):      # nối chuỗi: dễ bị tiêm
    q = f"SELECT * FROM users WHERE name='{n}' AND pw='{p}'"
    return c.execute(q).fetchall()

def login_dung(n, p):     # tham số hóa
    return c.execute("SELECT * FROM users WHERE name=? AND pw=?", (n, p)).fetchall()

print(login_sai("admin' --", "sai"))     # vào được dù sai mật khẩu: [('admin', 's3cret')]
print(login_dung("admin' --", "sai"))    # []
print(login_dung("admin", "s3cret"))     # [('admin', 's3cret')]
```

(Trong hệ thật, mật khẩu phải là bản băm có salt chứ không lưu dạng rõ như ví dụ rút gọn này.)

### 7.5 An toàn mạng

- Tường lửa (firewall), IDS/IPS (phát hiện/ngăn xâm nhập), phân vùng mạng.
- VPN: IPsec (các giao thức AH/ESP, trao đổi khóa IKE) và WireGuard (hiện đại, gọn, dùng Curve25519 và ChaCha20-Poly1305).
- Tấn công tầng liên kết/mạng: ARP spoofing, DNS spoofing (phòng bằng DNSSEC, DNS over HTTPS/TLS), SYN flood (phòng bằng SYN cookies), DDoS (phân tán tải, lọc ở nhà mạng).
- Wi-Fi: WPA2 bị KRACK; WPA3 dùng SAE (trao đổi khóa dựa trên mật khẩu, chống dò từ điển ngoại tuyến).

### 7.6 Quản trị rủi ro và vận hành

Quy trình quản trị rủi ro: xác định tài sản → đánh giá mối đe dọa và lỗ hổng → chọn biện pháp (giảm, chuyển giao, chấp nhận, tránh) → theo dõi. Khung tham chiếu: ISO/IEC 27001 (hệ thống quản lý ATTT), NIST Cybersecurity Framework. Vận hành: vá lỗi kịp thời, sao lưu 3-2-1 (3 bản, 2 loại được, 1 bản ngoại tuyến), ghi nhật ký tập trung, quản lý bí mật (không để khóa trong mã nguồn), và kế hoạch ứng phó sự cố.

### 7.7 Code: HOTP/TOTP tự viết và kiểm bằng test vector RFC

```python
import hmac, hashlib, struct, time

def hotp(key: bytes, counter: int, digits: int = 6) -> str:
    mac = hmac.new(key, struct.pack(">Q", counter), hashlib.sha1).digest()
    off = mac[-1] & 0x0F
    code = (int.from_bytes(mac[off:off + 4], "big") & 0x7FFFFFFF) % 10 ** digits
    return str(code).zfill(digits)

def totp(key: bytes, t=None, step=30, digits=6) -> str:
    t = time.time() if t is None else t
    return hotp(key, int(t) // step, digits)

K = b"12345678901234567890"
assert hotp(K, 0) == "755224" and hotp(K, 1) == "287082"     # RFC 4226
assert totp(K, 59, digits=8) == "94287082"                    # RFC 6238
```

### Bài tập chương 7

1. Dùng phòng lab (DVWA hoặc Juice Shop chạy trong máy ảo/Docker) để khai thác SQL injection, XSS phản chiếu và IDOR, rồi sửa mã để chặn từng lỗi.
2. Thêm TOTP vào một ứng dụng web nhỏ tự viết và quét mã bằng ứng dụng xác thực để kiểm.
3. Giải thích vì sao Bell-LaPadula không đảm bảo toàn vẹn, và Biba không đảm bảo bí mật.
4. Phân tích một đoạn mã C có strcpy: chỉ ra lỗi, biện pháp nào trong bảng 7.3 sẽ phát hiện/chặn, và viết lại mã an toàn.
5. Dựng một mô hình đe dọa STRIDE cho ứng dụng đăng nhập ở bài 2 và liệt kê biện pháp cho từng mối đe dọa.

## Chương 8. Giấu tin, thủy vân và mật mã ảnh

Chương này đi sâu vào mảng gắn trực tiếp với đề tài khung lai mật mã - giấu tin cho truyền ảnh an toàn của bạn: mã hóa ảnh, nhúng dữ liệu vào ảnh vỏ, đo chất lượng và độ khó phát hiện. Đây cũng là một hướng nghiên cứu đủ sâu để làm tiếp sau môn học.

### 8.1 Ba bài toán khác nhau

| Bài toán | Mục tiêu | Điều cần chịu đựng | Ví dụ |
| --- | --- | --- | --- |
| Mật mã | Giấu nội dung | Kẻ tấn công biết có thông điệp mã hóa | AES-GCM |
| Giấu tin (steganography) | Giấu sự tồn tại của thông điệp | Kẻ tấn công kiểm tra ảnh để tìm dấu vết nhúng | LSB, LSB matching |
| Thủy vân (watermarking) | Gắn dấu bản quyền/truy xuất nguồn | Kẻ tấn công biến đổi ảnh (nén, cắt, nhiễu) để xoá dấu | Spread spectrum trên DCT |

Mô hình kinh điển của giấu tin là bài toán người tù của Simmons (1983): hai tù nhân muốn bàn kế hoạch trốn qua thông điệp do quản giáo kiểm tra; nếu phát hiện có thông điệp ẩn, họ bị chặn. Tương tự Kerckhoffs, an toàn phải dựa vào khóa giấu tin (stego-key), không dựa vào việc kẻ tấn công không biết thuật toán.

Ba đại lượng luôn đánh đổi nhau: dung lượng nhúng (bpp, bit trên pixel), độ vô hình (ảnh không bị biến dạng mắt thường nhìn thấy) và độ khó phát hiện bằng thống kê. Nhúng càng nhiều, càng dễ bị phát hiện.

### 8.2 LSB thay thế và LSB matching

LSB thay thế: ghi đè bit thấp nhất của pixel bằng bit cần giấu. Ví dụ pixel 150 = 10010110; nhúng bit 1 thành 10010111 = 151; nhúng bit 0 giữ nguyên 150. Mỗi pixel (mỗi kênh màu) cho 1 bit nên ảnh xám 256×256 chứa tối đa 65 536 bit = 8 192 byte.

LSB thay thế có thiên lệch thống kê rõ: nó chỉ biến đổi giữa các cặp giá trị (2k, 2k+1), không bao giờ đưa pixel sang cặp khác. Khi nhúng bit ngẫu nhiên, số pixel mang giá trị 2k và 2k+1 dần bằng nhau. Tấn công chi-bình phương (Westfeld và Pfitzmann, 1999) đo đúng sự cân bằng này: ảnh tự nhiên thường có h(2k) khác h(2k+1), ảnh đã nhúng đầy thì hai giá trị xấp xỉ bằng nhau. Ngoài ra có phân tích RS và sample-pair.

LSB matching (±1 embedding, Sharp 2001): nếu LSB của pixel đã trùng bit cần nhúng thì giữ nguyên; nếu khác thì cộng hoặc trừ 1 một cách ngẫu nhiên (giới hạn ở biên 0 và 255). Cách này vẫn đổi đúng LSB, và số pixel bị sửa và mức sửa (±1) giống LSB thay thế, nên chất lượng PSNR tương đương. Khác biệt là nó không bị ép vào cặp (2k, 2k+1) nên không tạo ra dấu vết cân bằng cặp; vì vậy các phép thử dựa trên điều đó khiến nó khó phát hiện hơn. Tuy vậy LSB matching vẫn phát hiện được bằng các đặc trưng khác (ví dụ tâm khối lượng của hàm đặc trưng histogram theo Harmsen và Pearlman, và các bộ đặc trưng SPAM/SRM cùng mạng CNN).

Đo độ biến dạng bằng MSE và PSNR (tham số MAX là 255 với ảnh 8 bit):

```latex
\mathrm{MSE} = \frac{1}{HW} \sum_{i,j} \big(I(i,j) - S(i,j)\big)^2, \qquad \mathrm{PSNR} = 10 \log_{10} \frac{255^2}{\mathrm{MSE}} \ \text{(dB)}
```

Tính nhanh: nhúng đầy 1 bpp, mỗi pixel bị sửa với xác suất 1/2 và độ lệch 1, nên MSE = 0,5 và PSNR = 10 log10(255^2 / 0,5) ≈ 51,14 dB. Nhúng một nửa dung lượng thì MSE giảm một nửa, PSNR tăng thêm khoảng 3 dB. Đây là lý do giảm kích thước dữ liệu cần nhúng (ví dụ nén trước) luôn cải thiện cả chất lượng lẫn độ khó phát hiện.

### 8.3 Giấu tin thích nghi và mã sửa lỗi

- Matrix embedding (F5, Westfeld 2001): dùng mã Hamming để nhúng p bit vào 2^p − 1 bit vỏ, chỉ sửa tối đa 1 bit. Với p = 3: 3 bit tin trong 7 bit vỏ, ít nhất 1 bit được giữ nguyên. Giảm số thay đổi trên mỗi bit nhúng.
- Giấu tin thích nghi: chỉ nhúng vào vùng có kết cấu phức tạp (cạnh, vùng nhiễu), nơi sửa pixel khó bị thấy. Khung hiện đại: gán chi phí biến dạng cho từng pixel rồi dùng mã syndrome-trellis (STC, Filler, Judas, Fridrich 2011) để nhúng với tổng chi phí nhỏ nhất. Các hàm chi phí phổ biến: HUGO, WOW, S-UNIWARD.
- Phát hiện (steganalysis) hiện đại: trích đặc trưng phần dư ảnh (SRM, Fridrich và Kodovský 2012) rồi huấn luyện bộ phân lớp, hoặc mạng CNN chuyên dụng (SRNet). Chuẩn đánh giá là sai số phát hiện P\_E trên bộ dữ liệu như BOSSbase.

### 8.4 Mã hóa ảnh và các phép đo

Ảnh có tương quan cao giữa pixel kề nhau và dư thừa lớn, nên mã hóa ECB lộ ngay hình dạng (Chương 3). Cách an toàn: coi ảnh như chuỗi byte và mã hóa bằng AES-CTR/GCM hoặc ChaCha20 (nonce không lặp). Có rất nhiều bài báo về mã hóa ảnh dựa trên hỗn loạn; nhiều thuật toán loại này đã bị phá bởi tấn công chọn bản rõ, nên khi đọc phải xem tác giả có trình bày mô hình kẻ tấn công và chứng minh an toàn hay chỉ đo thống kê.

Các phép đo thường dùng khi đánh giá (cần biết đúng ý nghĩa và giới hạn của chúng):

| Phép đo | Đo cái gì | Giá trị lý tưởng ở ảnh 8 bit |
| --- | --- | --- |
| Entropy Shannon | Độ ngẫu nhiên của ảnh mã | gần 8 bit/pixel |
| Hệ số tương quan pixel kề | Mức còn liên hệ giữa pixel | gần 0 |
| Histogram, chi-bình phương | Độ đều của phân bố màu | gần đều |
| NPCR | Tỉ lệ pixel ảnh mã thay đổi khi đổi 1 pixel ảnh gốc | khoảng 99,61% |
| UACI | Mức thay đổi cường độ trung bình ở ảnh mã | khoảng 33,46% |
| PSNR, SSIM | Chất lượng ảnh stego so với ảnh vỏ | càng cao càng tốt (PSNR trên 50 dB là rất khó thấy) |

Lưu ý quan trọng: các phép đo này là điều kiện cần, không phải điều kiện đủ. Một thuật toán có entropy 7,99 vẫn có thể bị phá hoàn toàn nếu không đạt được an toàn theo định nghĩa mật mã (mục 5.6). Đó là lý do nên chọn các mã chuẩn (AES, ChaCha20) cho khâu mã hóa, và để phần thí nghiệm và cải tiến tập trung vào phần giấu tin.

### 8.5 Khung lai mã hóa và giấu tin: để ý các lựa chọn thiết kế

Một khung lai thường là: ảnh bí mật → (nén) → mã hóa → nhúng vào ảnh vỏ → truyền → trích → giải mã → (giải nén). Các quyết định thiết kế quan trọng, đều có lập luận cụ thể:

- Nén trước khi mã hóa, không bao giờ sau: dữ liệu đã mã hóa gần như ngẫu nhiên nên không nén được. Nén không mất mát trước làm giảm số bit phải nhúng, theo 8.2 điều này tăng PSNR và giảm dấu vết. Đổi lại, độ dài bản mã sẽ phụ thuộc nội dung ảnh và có thể lộ thông tin về độ phức tạp ảnh; với một kênh chỉ gửi một ảnh thì rủi ro này nhỏ, nhưng cần nêu trong phần thảo luận.
- Dữ liệu sau mã hóa nhìn như bit ngẫu nhiên đều, nên nhúng bit đó vào LSB làm hủy sự bất cân bằng cặp tự nhiên nhanh nhất. Đây là lập luận tự nhiên để thay LSB thay thế bằng LSB matching, và bạn nên kiểm chứng nó bằng thí nghiệm chứ không chỉ bằng suy luận.
- Vị trí nhúng phải do khóa giấu tin quyết định (hoán vị giả ngẫu nhiên có khóa), và bộ sinh ngẫu nhiên nên là một PRG mật mã (ví dụ AES-CTR) trong hệ thật, không dùng bộ sinh thống kê như trong mã minh họa bên dưới.
- Phải nhúng kèm độ dài, nonce, thẻ xác thực (GCM) và ghi rõ định dạng phần đầu. Trích ra bản mã bị sửa phải bị phát hiện.
- Xác định kẻ tấn công: không phát hiện được (steganalysis), hay không đọc được nội dung, hay không sửa được ảnh. Mỗi mục tiêu cần phép đo riêng.

Hướng nghiên cứu liên quan đáng đọc: giấu dữ liệu thuận nghịch (reversible data hiding, RDH) như dịch histogram (Ni và cộng sự 2006) và mở rộng hiệu (Tian 2003); RDH trong ảnh đã mã hóa (RDHEI, khởi đầu bởi Zhang 2011) cho phép nhúng tin rồi khôi phục ảnh gốc hoàn toàn; thủy vân bền vững trên miền biến đổi (DCT, DWT, SVD) theo mô hình spread spectrum của Cox và cộng sự (1997).

### 8.6 Code: nhúng LSB thay thế và LSB matching, đo PSNR và thống kê cặp

Mã dưới chạy trên mảng numpy 2 chiều uint8 (thí dụ nạp ảnh xám bằng Pillow). Đã kiểm tra trên ảnh ngẫu nhiên 256×256: trích ra đúng toàn bộ bit và PSNR ≈ 51,11 dB ở 1 bpp cho cả hai chế độ, khớp lý thuyết 51,14 dB.

```python
import numpy as np

def _order(n, key):
    # Hoán vị giả ngẫu nhiên theo khóa. Chỉ để học: hệ thật phải dùng PRG mật mã.
    return np.random.default_rng(key).permutation(n)

def to_bits(data: bytes):
    return np.unpackbits(np.frombuffer(data, np.uint8))

def embed(img, bits, key, mode="lsbm"):
    flat = img.flatten().astype(np.int16)
    idx = _order(flat.size, key)[:len(bits)]
    cur = flat[idx]
    diff = (cur & 1) != bits
    if mode == "lsb":                       # thay thế
        flat[idx[diff]] = cur[diff] ^ 1
    else:                                   # LSB matching: +-1 ngẫu nhiên
        rng = np.random.default_rng(key + 1)
        new = cur[diff] + rng.choice([-1, 1], size=int(diff.sum()))
        new[new < 0] = 1                    # chạm biên 0
        new[new > 255] = 254                # chạm biên 255
        flat[idx[diff]] = new
    return flat.reshape(img.shape).astype(np.uint8)

def extract(stego, nbits, key):
    idx = _order(stego.size, key)[:nbits]
    return (stego.flatten()[idx] & 1).astype(np.uint8)

def psnr(a, b):
    mse = np.mean((a.astype(float) - b.astype(float)) ** 2)
    return float("inf") if mse == 0 else 10 * np.log10(255 ** 2 / mse)

def chi_pairs(img):
    # Thống kê cân bằng cặp (2k, 2k+1): giảm mạnh sau khi LSB thay thế nhúng đầy.
    # Dùng trên ảnh chụp thật; ảnh ngẫu nhiên hoàn toàn không có bất cân bằng cặp để phát hiện.
    h = np.bincount(img.ravel(), minlength=256).astype(float)
    a, b = h[0::2], h[1::2]
    e = (a + b) / 2
    m = e > 0
    return float(np.sum((a[m] - e[m]) ** 2 / e[m]))
```

Cách thí nghiệm đúng: lấy ít nhất vài trăm ảnh xám thật (BOSSbase hoặc ảnh tự chụp), nhúng các mức 0,1; 0,25; 0,5; 1 bpp bằng từng phương pháp, rồi ghi PSNR, SSIM, thống kê cặp và sai số của bộ phân lớp phát hiện. Báo cáo trung bình và độ lệch chuẩn, không chỉ một ảnh đẹp.

### Bài tập chương 8

1. Tính tay: nhúng chuỗi bit 1011 vào bốn pixel 150, 151, 22, 255 bằng LSB thay thế, rồi bằng LSB matching (nêu các lựa chọn ngẫu nhiên có thể xảy ra, chú ý pixel 255).
2. Chứng minh MSE kỳ vọng của nhúng đầy 1 bpp là 0,5 cho cả hai phương pháp, rồi tính PSNR cho 0,25 bpp.
3. Cài đặt matrix embedding với mã Hamming (7,4): nhúng 3 bit vào 7 bit LSB với tối đa 1 thay đổi và kiểm tra trích ra đúng với mọi đầu vào.
4. Thí nghiệm chi-bình phương cặp trên ảnh thật: vẽ thống kê theo tỉ lệ nhúng cho LSB thay thế và LSB matching.
5. Mã hóa một ảnh bằng AES-ECB và AES-CTR; tính entropy, tương quan, NPCR, UACI cho cả hai; giải thích vì sao ECB vẫn có entropy cao nhưng lộ hình.
6. Đọc một bài RDHEI và viết tóm tắt 1 trang: mô hình kẻ tấn công, mức dung lượng, chi phí tính toán, và điểm yếu.

## Chương 9. Nâng cao và nghiên cứu

Đây là chỗ chuyển từ “dùng được” sang “chứng minh được và mở rộng được”. Mục tiêu của chương: hiểu cách mật mã học định nghĩa an toàn bằng trò chơi, nắm bốn hướng mới (hậu lượng tử, ZKP, mã hóa đồng cấu, tấn công kênh kề) và biết cách làm nghiên cứu.

### 9.1 An toàn chứng minh được

Mật mã hiện đại không nói “không ai phá được”, mà nói: mọi kẻ tấn công hiệu quả (thời gian đa thức) chỉ thắng trò chơi an toàn với lợi thế bỏ qua được, trừ khi giải được một bài toán được tin là khó. Chứng minh theo phép quy dẫn (reduction): nếu có kẻ tấn công A phá được hệ mật mã thì xây được thuật toán B dùng A để giải bài toán khó. Một bảo đảm an toàn vì thế luôn gắn với: một định nghĩa (trò chơi), một giả thiết, và một chứng minh quy dẫn.

Trò chơi IND-CPA cho mã hóa:

1. Người thách đố chọn khóa k và bit b ngẫu nhiên.
2. Kẻ tấn công A được hỏi mã hóa nhiều thông điệp tùy ý.
3. A gửi hai thông điệp cùng độ dài m0, m1 và nhận Enc(k, m\_b).
4. A đoán bit b'.

```latex
\mathrm{Adv}^{\mathrm{IND\text{-}CPA}}(A) = \left| \Pr[b' = b] - \tfrac{1}{2} \right|
```

Hệ an toàn nếu lợi thế này bỏ qua được với mọi A hiệu quả. IND-CCA2 thêm vào quyền nhờ giải mã mọi bản mã trừ bản thách đố; EUF-CMA là trò chơi tương ứng cho MAC và chữ ký.

An toàn cụ thể (concrete security) cho biết cận có số, không chỉ “bỏ qua được”. Ví dụ bổ đề chuyển PRP-PRF: phân biệt một hoán vị ngẫu nhiên với hàm ngẫu nhiên sau q truy vấn có lợi thế tối đa khoảng q^2 / 2^(n+1). Với AES (n = 128), đây là lý do nên đổi khóa trước khi mã hóa đến khoảng 2^64 khối (Chương 3).

Hai mô hình chứng minh: mô hình chuẩn (không giả thiết thêm) và mô hình orácle ngẫu nhiên (coi hàm băm là hàm ngẫu nhiên lý tưởng). OAEP, PSS, Fiat-Shamir chứng minh trong mô hình thứ hai; đây là điều cần ghi nhớ khi đọc phát biểu “chứng minh được an toàn”.

### 9.2 Giao thức và xác minh hình thức

Một giao thức có thể sai dù mọi thành phần mật mã đều tốt (replay, reflection, MITM, hạ cấp). Công cụ ProVerif và Tamarin kiểm chứng giao thức theo mô hình Dolev-Yao và đã được dùng cho TLS 1.3 và Signal. Giao thức Signal (X3DH + Double Ratchet) là học phẩm đẹp: mỗi tin nhắn dùng khóa mới nên có bí mật về trước và khả năng tự phục hồi sau khi bị lộ khóa (post-compromise security). Noise Protocol Framework (nền của WireGuard) là một khung gọn để đọc tiếp.

### 9.3 Mật mã hậu lượng tử (PQC)

Máy tính lượng tử đủ lớn sẽ phá RSA, Diffie-Hellman và ECC bằng thuật toán Shor (1994), vì nó phân tích thừa số và giải log rời rạc trong thời gian đa thức. Thuật toán Grover chỉ tăng tốc tìm kiếm theo căn bậc hai, nên mã đối xứng chỉ cần gấp đôi độ dài khóa (AES-256) và hàm băm cần đầu ra dài hơn. Mối lo trước mắt là “thu thập bây giờ, giải mã sau” (harvest now, decrypt later) đối với dữ liệu cần giữ bí mật nhiều năm.

Trạng thái chuẩn hóa của NIST theo trang chính thức (cập nhật 08/2026): FIPS 203, 204, 205 được công bố ngày 13/08/2024 cho các thuật toán dựa trên CRYSTALS-Kyber (trao đổi khóa, ML-KEM), CRYSTALS-Dilithium (chữ ký, ML-DSA) và SPHINCS+ (chữ ký dựa trên hàm băm, SLH-DSA); Falcon (FN-DSA) được chọn và sẽ thành FIPS 206 (đang soạn); HQC được chọn để chuẩn hóa ngày 11/03/2025. Nguồn: [NIST PQC Standardization](https://csrc.nist.gov/projects/post-quantum-cryptography/pqc-standardization).

Các họ bài toán đứng sau: mạng (LWE, Ring-LWE, Module-LWE), hàm băm (SPHINCS+), mã sửa lỗi (HQC, Classic McEliece). Bài học thận trọng: SIKE, một ứng viên dựa trên isogeny của vòng cuối NIST, bị phá hảo bằng máy tính thường năm 2022 (Castryck và Decru). Triển khai thực tế hiện nay thường chạy lai: X25519 cộng ML-KEM để an toàn nếu một trong hai bị phá.

Bài toán LWE: cho ma trận A ngẫu nhiên và b = A s + e (mod q) với e là nhiễu nhỏ, tìm s. Nếu không có nhiễu thì chỉ là giải hệ tuyến tính; nhiễu làm nó khó (Regev, 2005). Ví dụ dưới đây là mã hóa 1 bit kiểu Regev, chỉ để học, tham số quá nhỏ để an toàn.

### 9.4 Chứng minh không tiết lộ tri thức (ZKP)

ZKP cho phép người chứng minh thuyết phục người kiểm tra rằng một mệnh đề đúng (thường là “tôi biết x sao cho y = g^x”) mà không lộ thêm gì ngoài tính đúng đắn. Ba tính chất: đầy đủ (người thật luôn qua), vững chắc (người gian lận hầu như không qua), không tiết lộ tri thức (người kiểm tra không học thêm x).

Giao thức Schnorr (nhóm cấp nguyên tố q, phần tử sinh g, y = g^x):

1. Người chứng minh chọn r ngẫu nhiên, gửi cam kết t = g^r.
2. Người kiểm tra gửi thách thức ngẫu nhiên c.
3. Người chứng minh trả lời s = r + c·x mod q.
4. Kiểm tra: g^s = t · y^c. Đúng vì g^(r + cx) = g^r · (g^x)^c.

Thay thách thức c bằng H(t, thông điệp) (biến đổi Fiat-Shamir) ta được chữ ký Schnorr, nền tảng của EdDSA. Thế hệ sau là zk-SNARK và zk-STARK cho phép chứng minh tính đúng của phép tính bất kì với bằng chứng rất ngắn, dùng trong tiền mã hóa bảo mật và xác minh tính toán ủy thác. Ví dụ số: p = 23, q = 11, g = 2, x = 7 nên y = 13; r = 5 cho t = 9; c = 3; s = 5 + 21 mod 11 = 4; kiểm tra g^s = 16 và t·y^c = 9 · 12 = 108 ≡ 16.

### 9.5 Mã hóa đồng cấu và tính toán trên dữ liệu mã

Mã hóa đồng cấu cho phép tính trực tiếp trên bản mã. RSA và ElGamal đồng cấu theo phép nhân; Paillier đồng cấu theo phép cộng: Enc(m1) · Enc(m2) mod n^2 = Enc(m1 + m2), và Enc(m)^k = Enc(k·m). Mã hóa đồng cấu toàn phần (FHE, Gentry 2009) hỗ trợ cả cộng và nhân tuỳ ý; các sơ đồ thực dụng là BGV, BFV, CKKS (số xấp xỉ, dùng cho học máy) và TFHE; thư viện thông dụng gồm Microsoft SEAL, OpenFHE. Cái giá hiện nay là tốc độ và kích thước bản mã lớn hơn nhiều lần so với tính trên dữ liệu rõ.

Các khối xây dựng liên quan: chia sẻ bí mật Shamir (chia khóa thành n phần, cần t phần để khôi phục, dựa trên đa thức bậc t − 1), tính toán đa bên an toàn (MPC, gồm mạch mã hóa Yao), và môi trường thực thi tin cậy (TEE). Hướng này liên quan trực tiếp đến xử lý ảnh nhạy cảm (ảnh y tế, vân tay, khuôn mặt) mà không phơi bày dữ liệu gốc.

### 9.6 Tấn công kênh kề và độ an toàn khi cài đặt

Thuật toán đúng vẫn có thể rò rỉ qua cách chạy. Kocher (1996) chỉ ra thời gian chạy RSA phụ thuộc vào bit khóa; Kocher và cộng sự (1999) phân tích công suất vi sai (DPA). Ngoài ra có tấn công bộ nhớ đệm (cache-timing, dính cả AES dùng bảng tra), tấn công gây lỗi (fault), Spectre/Meltdown (2018) khai thác suy đoán của CPU, Rowhammer khai thác bộ nhớ DRAM. Nguyên tắc phòng thủ: mã chạy thời gian hằng, không rẽ nhánh theo bí mật, không tra bảng theo chỉ số bí mật, dùng thư viện đã được kiểm định.

### 9.7 Làm nghiên cứu

Nơi đăng và đọc, theo lĩnh vực:

| Lĩnh vực | Nơi công bố uy tín |
| --- | --- |
| Mật mã lý thuyết và ứng dụng | CRYPTO, EUROCRYPT, ASIACRYPT, TCC, PKC, CHES, FSE; bản thảo miễn phí trên IACR ePrint |
| An ninh hệ thống | IEEE S&P, USENIX Security, ACM CCS, NDSS |
| Giấu tin, pháp ý số, ảnh | IEEE TIFS, ACM IH&MMSec, IEEE TCSVT, các tạp chí về xử lý ảnh đa phương tiện |

Danh sách hội nghị và tạp chí lấy từ hiểu biết sẵn có; hãy kiểm tra xếp hạng và phạm vi hiện tại trước khi chọn nơi gửi bài.

Cách đọc một bài báo theo ba lượt (S. Keshav, “How to Read a Paper”): lượt 1 (5–10 phút) đọc tiêu đề, tóm tắt, mở đầu, kết luận để biết bài nói về cái gì; lượt 2 (khoảng 1 giờ) đọc kỹ hình, bảng, bỏ qua chứng minh; lượt 3 tái hiện hóa bài trong đầu hoặc bằng code. Khi đọc bài về an toàn, luôn hỏi:

- Mô hình kẻ tấn công là gì, có nói rõ không?
- Khẳng định an toàn được chứng minh, hay chỉ đo thống kê (entropy, histogram)?
- So sánh với những thuật toán nào, trên bộ dữ liệu nào, bao nhiêu mẫu, tham số có công bằng không?
- Có mã nguồn để tái hiện không? Kết quả có khoảng tin cậy/kiểm định thống kê không?
- Điểm yếu mà tác giả không nêu là gì?

Quy trình một dự án nghiên cứu: chọn đề tài hẹp → đọc 20–30 bài, lập bảng so sánh → tìm khoảng trống → đặt giả thuyết đo được → thí nghiệm đối chứng (cố định seed, nhiều lần chạy, bộ dữ liệu chuẩn, baseline công bằng) → viết bằng LaTeX → công khai mã nguồn. Một đóng góp nhỏ nhưng được đo kỹ (ví dụ một cải tiến có ablation rõ ràng) có giá trị hơn một tuyên bố lớn không được kiểm chứng.

Một số hướng đề tài có thể theo đuổi sau khi xong lộ trình:

- Giấu dữ liệu thuận nghịch trong ảnh mã hóa bằng mã chuẩn, đo dung lượng và độ khó phát hiện.
- Giấu tin thích nghi chống phát hiện bằng CNN, có đối kháng (adversarial embedding).
- Phân tích mật mã các sơ đồ mã hóa ảnh dựa trên hỗn loạn: đã bị phá ở mức nào, điều kiện nào.
- Bảo mật dữ liệu ảnh y tế: mã hóa đồng cấu hoặc học liên kết có bảo vệ riêng tư.
- Triển khai ML-KEM trên thiết bị nhỏ (IoT), đo thời gian và năng lượng.

### 9.8 Code: ZKP Schnorr, Paillier và LWE nhỏ

Cả ba đoạn dưới đã chạy đúng trên tham số nhỏ (cần Python 3.9 trở lên cho math.lcm). Đây là mã học tập, không dùng cho sản phẩm.

```python
import random, math

# --- Schnorr: nhóm con cấp 11 trong Z_23* ---
p, q, g = 23, 11, 2
x = 7; y = pow(g, x, p)                    # bí mật x, công khai y = 13
r = 5; t = pow(g, r, p)                    # cam kết
c = 3; s = (r + c * x) % q                 # thách thức, phản hồi
assert pow(g, s, p) == t * pow(y, c, p) % p

# --- Paillier (cộng đồng cấu) ---
def paillier_keygen(P, Q):
    n = P * Q
    lam = math.lcm(P - 1, Q - 1)
    return n, (lam, pow(lam, -1, n))

def enc(n, m):
    while True:
        r = random.randrange(1, n)
        if math.gcd(r, n) == 1:
            break
    return pow(n + 1, m, n * n) * pow(r, n, n * n) % (n * n)

def dec(n, key, c):
    lam, mu = key
    return (pow(c, lam, n * n) - 1) // n * mu % n

n, key = paillier_keygen(1000003, 999983)
a, b = enc(n, 123456), enc(n, 654321)
assert dec(n, key, a * b % (n * n)) == 777777    # Enc(m1) * Enc(m2) = Enc(m1 + m2)

# --- LWE: mã hóa 1 bit kiểu Regev (tham số đồ chơi) ---
nn, qq, m = 16, 3329, 40

def lwe_keygen():
    s = [random.randrange(qq) for _ in range(nn)]
    A = [[random.randrange(qq) for _ in range(nn)] for _ in range(m)]
    e = [random.choice([-1, 0, 1]) for _ in range(m)]
    b = [(sum(A[i][j] * s[j] for j in range(nn)) + e[i]) % qq for i in range(m)]
    return s, (A, b)

def lwe_enc(pk, bit):
    A, b = pk
    S = [i for i in range(m) if random.random() < 0.5]
    c1 = [sum(A[i][j] for i in S) % qq for j in range(nn)]
    c2 = (sum(b[i] for i in S) + bit * (qq // 2)) % qq
    return c1, c2

def lwe_dec(s, ct):
    c1, c2 = ct
    v = (c2 - sum(c1[j] * s[j] for j in range(nn))) % qq
    return 1 if qq // 4 < v < 3 * qq // 4 else 0

s, pk = lwe_keygen()
assert all(lwe_dec(s, lwe_enc(pk, bit)) == bit for bit in (0, 1, 1, 0, 1))
```

### Bài tập chương 9

1. Phát biểu trò chơi IND-CPA cho mã hóa ECB và chỉ ra kẻ tấn công có lợi thế gần 1/2 (gợi ý: chọn m0, m1 sao cho m0 có hai khối bằng nhau).
2. Chứng minh Schnorr có tính không tiết lộ tri thức với người kiểm tra trung thực (dựng bộ mô phỏng: chọn c, s trước rồi tính t = g^s · y^(−c)).
3. Tính chi phí Shor/Grover: AES-128 sau Grover còn bao nhiêu bit an toàn? Vì sao khuyến nghị AES-256?
4. Dùng Paillier để cộng hai số mã hóa và để máy chủ tính tổng khi không biết từng số; mở rộng để tính tổng có trọng số của 100 số.
5. Cài Shamir (3, 5) trên GF(p) với p nguyên tố lớn, kiểm tra khôi phục từ mọi tập 3 phần và thất bại với 2 phần.
6. Chọn một bài trong hội nghị hoặc tạp chí ở bảng 9.7, đọc theo ba lượt và trả lời 5 câu hỏi ở trên bằng một trang.

## Phụ lục A. Số học nâng cao và các thuật toán tấn công

Phụ lục này bổ sung phần số học mà các chương chính chỉ nhắc đến, và các thuật toán dùng để phá RSA, DLP khi tham số yếu. Mọi đoạn code dưới đây đã được chạy thử với các số nhỏ có đáp án biết trước.

### A.1. Thặng dư bậc hai, ký hiệu Legendre và Jacobi

Với p là số nguyên tố lẻ, a là thặng dư bậc hai mod p nếu tồn tại x sao cho x^2 = a (mod p). Có đúng (p-1)/2 thặng dư bậc hai khác 0.

**Tiêu chuẩn Euler:** a^((p-1)/2) mod p bằng 1 nếu a là thặng dư bậc hai, và bằng p-1 (tức -1) nếu không. Ký hiệu Legendre (a/p) nhận giá trị 1, -1 hoặc 0 tương ứng.

**Ký hiệu Jacobi** mở rộng cho n lẻ bất kỳ bằng tích các ký hiệu Legendre theo phân tích n thành thừa số nguyên tố. Điểm quan trọng: có thể tính Jacobi bằng luật thuận nghịch bậc hai mà không cần phân tích n, với độ phức tạp như Euclid. Nếu Jacobi bằng -1 thì chắc chắn a không phải thặng dư bậc hai; nếu bằng 1 với n hợp thì chưa kết luận được. Tính chất này là nền của kiểm tra nguyên tố Solovay–Strassen và của mã hoá Goldwasser–Micali.

```python
def jacobi(a, n):
    """Ky hieu Jacobi (a/n), n le duong."""
    assert n > 0 and n % 2 == 1
    a %= n
    t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return t if n == 1 else 0

def euler_criterion(a, p):
    r = pow(a, (p - 1) // 2, p)
    return -1 if r == p - 1 else r
```

Kiểm tra: jacobi(5, 21) = 1, jacobi(2, 15) = 1, jacobi(3, 7) = -1, và với mọi số nguyên tố p thử (7, 11, 13, 101, 10007) thì jacobi(a, p) trùng euler\_criterion(a, p) với mọi a từ 1 đến p-1.

### A.2. Căn bậc hai modulo p (Tonelli–Shanks)

Cho a là thặng dư bậc hai mod p, tìm x với x^2 = a (mod p). Nếu p = 3 (mod 4) thì x = a^((p+1)/4) mod p. Trường hợp tổng quát dùng Tonelli–Shanks: viết p-1 = q \* 2^s với q lẻ, tìm một phần tử không phải thặng dư z, rồi hiệu chỉnh dần nghiệm thử cho đến khi t = 1.

```python
def tonelli_shanks(a, p):
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r
```

Ví dụ đã chạy: với p = 10009, a = 1234 thì tonelli\_shanks trả về 1872 và 1872^2 mod 10009 = 1234. Ứng dụng: giải nén điểm trên đường cong elliptic (tìm y từ x), và là bước cuối của sàng bậc hai.

### A.3. Phân tích thừa số: Pollard rho và Pollard p-1

**Pollard rho.** Ý tưởng: dãy x\_{i+1} = x\_i^2 + c mod n sẽ lặp theo chu kỳ mod p (p là ước nhỏ của n) sau khoảng căn bậc hai của p bước, theo nghịch lý ngày sinh (chương 0). Khi hai chỉ số cùng đồng dư mod p mà khác mod n thì gcd(|x - y|, n) cho ước thật sự. Dùng thuật toán thỏ–rùa của Floyd để phát hiện chu kỳ mà không lưu dãy.

```python
from math import gcd
import random

def pollard_rho(n):
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        x = y = random.randrange(2, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
```

Đã chạy: 8051 = 83 \* 97 cho ra 97; 10403 = 101 \* 103 cho ra 101; 1000003 \* 998244353 (khoảng 10^15) cho ra 1000003 gần như tức thì. Độ phức tạp kỳ vọng khoảng căn bậc hai của p, với p là ước nguyên tố nhỏ nhất. Vì vậy hai thừa số của RSA phải có kích thước xấp xỉ nhau và đủ lớn.

**Pollard p-1.** Nếu p là ước của n và p-1 chỉ gồm các ước nguyên tố nhỏ (B-smooth), tính a = 2^(B!) mod n thì a = 1 (mod p) theo Fermat, còn mod ước kia thường khác 1, nên gcd(a - 1, n) lộ ra p.

```python
def pollard_p1(n, B=10000):
    a = 2
    for j in range(2, B):
        a = pow(a, j, n)
        d = gcd(a - 1, n)
        if 1 < d < n:
            return d
    return None
```

Đã chạy: n = 2311 · 1000003, trong đó 2311 - 1 = 2310 = 2·3·5·7·11 rất mịn, tìm ra 2311 ngay. Với n = 1000003 · 998244353, vì 998244353 - 1 = 2^23 · 7 · 17 cũng rất mịn nên thuật toán tìm ra 998244353 dù số này lớn. **Bài học:** số nguyên tố dùng cho RSA nên là "safe prime" hoặc ít nhất p-1 và p+1 có ước nguyên tố lớn. Thư viện sinh khoá hiện đại đã kiểm tra điều này.

### A.4. Logarit rời rạc: Baby-step giant-step và Pohlig–Hellman

Bài toán: cho g, h, p tìm x với g^x = h (mod p). Đây là nền của DH, ElGamal, DSA.

**Baby-step giant-step (BSGS).** Đặt m = ceil(căn(p-1)), viết x = i\*m + j. Khi đó g^j = h \* (g^-m)^i. Lưu bảng g^j cho j từ 0 đến m-1 (baby step), rồi duyệt i (giant step) tìm khớp. Thời gian và bộ nhớ đều khoảng căn của p, đổi bộ nhớ lấy thời gian.

```python
from math import isqrt

def bsgs_order(g, h, p, order):
    m = isqrt(order - 1) + 1
    table = {pow(g, j, p): j for j in range(m)}
    factor = pow(g, -m, p)
    gamma = h
    for i in range(m):
        if gamma in table:
            return (i * m + table[gamma]) % order
        gamma = gamma * factor % p
    return None

def bsgs(g, h, p):
    return bsgs_order(g, h, p, p - 1)
```

Đã chạy: p = 1000003, g = 2, h = 2^765432 thì bsgs tìm đúng x = 765432.

**Pohlig–Hellman.** Nếu p-1 = tích các q^e nhỏ, ta giải DLP trong từng nhóm con cấp q^e (bằng BSGS) rồi ghép bằng định lý số dư Trung Hoa (chương 0). Thời gian chỉ phụ thuộc vào ước nguyên tố lớn nhất của p-1. Do đó nhóm dùng cho DH phải có cấp chứa một ước nguyên tố lớn (hoặc dùng nhóm cấp nguyên tố, như đường cong elliptic chuẩn).

```python
def crt(rs, ms):
    x, M = 0, 1
    for r, m in zip(rs, ms):
        t = (r - x) * pow(M, -1, m) % m
        x += M * t
        M *= m
    return x % M

def pohlig_hellman(g, h, p, factors):
    """factors: {q: e} la phan tich cua p-1."""
    n = p - 1
    rs, ms = [], []
    for q, e in factors.items():
        qe = q ** e
        gi = pow(g, n // qe, p)
        hi = pow(h, n // qe, p)
        rs.append(bsgs_order(gi, hi, p, qe))
        ms.append(qe)
    return crt(rs, ms)
```

Đã chạy: p = 2^31 - 1 (số nguyên tố Mersenne), p - 1 = 2 \* 3^2 \* 7 \* 11 \* 31 \* 151 \* 331, g = 7 là phần tử sinh. Với x0 = 1234567890, h = 7^x0 mod p, Pohlig–Hellman khôi phục đúng 1234567890 mà chỉ dùng các bảng rất nhỏ. Nếu chạy BSGS trực tiếp cần bảng khoảng 46341 phần tử; với số nguyên tố 256 bit có p-1 mịn thì tấn công khả thi, còn không mịn thì không.

### A.5. Bảng độ phức tạp tấn công

| Bài toán | Thuật toán | Độ phức tạp (xấp xỉ) | Ghi chú |
| --- | --- | --- | --- |
| Phân tích n (hợp) | Chia thử | căn n | chỉ dùng với n rất nhỏ |
| Phân tích n | Pollard rho | căn của ước nhỏ nhất p, tức n^(1/4) khi hai thừa số cân | bộ nhớ nhỏ |
| Phân tích n | Pollard p-1 | phụ thuộc độ mịn của p-1 | tránh bằng safe prime |
| Phân tích n | GNFS | exp((64/9)^(1/3) \* (ln n)^(1/3) \* (ln ln n)^(2/3)), dưới mũ nhưng trên đa thức | thuật toán tốt nhất đã biết cho RSA |
| DLP trong Z\_p\* | BSGS, rho | căn của cấp nhóm |  |
| DLP trong Z\_p\* | Index calculus, GNFS-DL | dưới mũ | vì vậy DH cần p từ 2048 bit |
| DLP trên đường cong elliptic | rho Pollard | căn của cấp nhóm | chưa có thuật toán dưới mũ cho đường cong chuẩn, nên 256 bit đủ |

Đây cũng là lý do ECC cần khoá ngắn hơn RSA nhiều cho cùng mức an toàn (xem chương 5). Mức an toàn cần được tra lại theo khuyến nghị hiện hành của NIST SP 800-57 vì số liệu thay đổi theo thời gian.

### A.6. Bài tập cho phụ lục A

1. Tính tay jacobi(1001, 9907) bằng luật thuận nghịch rồi kiểm lại bằng code. Cho biết 1001 có phải thặng dư bậc hai mod 9907 không (9907 là số nguyên tố).
2. Phân tích n = 455459 bằng pollard\_rho và bằng pollard\_p1, so sánh số vòng lặp. Giải thích kết quả theo độ mịn của p-1.
3. Sinh hai số nguyên tố p, q có p-1 là 2^10-smooth rồi cho pollard\_p1 phá n = p\*q. Sau đó thay bằng safe prime và đo lại.
4. Với p = 2^31 - 1, tự chọn x0 và so sánh thời gian bsgs trực tiếp với pohlig\_hellman.
5. Cài đặt rho cho DLP (Pollard) với ba lớp phân hoạch và so sánh bộ nhớ với BSGS.
6. (Mở rộng) Tìm hiểu sàng bậc hai (quadratic sieve) và cài đặt cho n khoảng 40 bit.

## Phụ lục B. DES đầy đủ

Chương 3 chỉ nêu cấu trúc chung. Phụ lục này đưa toàn bộ đặc tả DES (FIPS 46-3, đã bị rút) để bạn tự cài đặt và học phân tích mã ở Phụ lục D. DES không còn an toàn để dùng, nhưng là ví dụ sạch nhất của mạng Feistel.

### B.1 Cấu trúc tổng thể

DES mã hóa khối 64 bit bằng khóa 64 bit, trong đó chỉ 56 bit là khóa thật (8 bit còn lại là bit kiểm tra lẻ). Quy trình:

1. Hoán vị đầu IP trên khối 64 bit, rồi tách nửa trái L0 và nửa phải R0 (mỗi nửa 32 bit).
2. 16 vòng Feistel, với vòng i = 1..16:

```latex
L_i = R_{i-1}, \qquad R_i = L_{i-1} \oplus F(R_{i-1}, K_i)
```

3. Đảo hai nửa (R16 đứng trước L16) rồi áp hoán vị cuối FP = IP^-1 để ra bản mã.

Giải mã dùng cùng mạch, chỉ đảo thứ tự khóa vòng K16, …, K1. Lý do: từ L\_i = R\_(i-1) và R\_i = L\_(i-1) XOR F(R\_(i-1), K\_i) ta khôi phục ngược L\_(i-1) = R\_i XOR F(L\_i, K\_i) mà không cần F khả nghịch.

### B.2 Hàm F

1. Mở rộng E: R (32 bit) thành 48 bit bằng cách lặp một số bit (mỗi nhóm 4 bit được kèm hai bit biên của nhóm lân cận).
2. XOR với khóa vòng 48 bit K\_i.
3. Chia 48 bit thành 8 nhóm 6 bit, mỗi nhóm qua một S-box 6 bit vào, 4 bit ra. Với nhóm b1 b2 b3 b4 b5 b6: hàng = b1 b6 (hai bit biên), cột = b2 b3 b4 b5 (bốn bit giữa).
4. Ghép 8 × 4 = 32 bit rồi hoán vị P.

S-box là phần phi tuyến duy nhất (confusion); E và P giúp khuếch tán (diffusion). Mỗi hàng của mọi S-box là một hoán vị của 0..15 (đã kiểm tra bằng mã bên dưới), và đổi một bit đầu vào làm đổi ít nhất hai bit đầu ra.

### B.3 Lịch khóa

Từ khóa 64 bit, hoán vị PC1 bỏ 8 bit kiểm tra và hoán vị còn 56 bit, chia thành hai nửa C0, D0 (28 bit). Ở vòng i, xoay trái cả hai nửa 1 bit (vòng 1, 2, 9, 16) hoặc 2 bit (các vòng còn lại), rồi chọn 48 trong 56 bit bằng PC2 để ra K\_i. Tổng số dịch sau 16 vòng là 28, nên C16, D16 trở về giá trị ban đầu.

### B.4 Ví dụ chạy tay và đối chiếu

Ví dụ kinh điển: khóa 133457799BBCDFF1, bản rõ 0123456789ABCDEF cho bản mã 85E813540F0AB405 (hex). Các giá trị trung gian do mã bên dưới in ra:

```text
K1  = 000110 110000 001011 101111 111111 000111 000001 110010
L0  = 11001100000000001100110011111111
R0  = 11110000101010101111000010101010
F(R0, K1) = 00100011010010101010100110111011
L1  = 11110000101010101111000010101010      (= R0)
R1  = 11101111010010100110010101000100      (= L0 XOR F)
```

Bạn nên tự tính tay ít nhất vòng 1 (mở rộng E, XOR K1, tra S-box, hoán vị P) rồi so với bảng trên.

### B.5 Tính chất và điểm yếu

- Tính bù: DES(\~k, \~p) = \~DES(k, p). Hệ quả dò khóa chỉ cần khoảng 2^55 thay vì 2^56 với tấn công chọn bản rõ.
- Khóa yếu: 4 khóa mà mã hóa hai lần trả lại bản rõ (ví dụ 0101010101010101). Khóa nửa yếu: 6 cặp khóa, mã hóa bằng khóa này rồi bằng khóa cặp của nó là đảo ngược (ví dụ 01FE01FE01FE01FE và FE01FE01FE01FE01).
- Dò khóa: không gian 2^56 đã bị phá bằng máy chuyên dụng từ những năm 1990.
- 2DES không đủ an toàn như 2 × 56 bit: tấn công gặp giữa (meet-in-the-middle) cần khoảng 2^57 phép tính nhưng phải lưu khoảng 2^56 bản ghi. Vì vậy có 3DES (EDE) với độ mạnh xấp xỉ 112 bit, nhưng khối 64 bit khiến nó dính va chạm khối (Sweet32), nên đã bị loại bỏ.

Bản cài đặt dưới đây đối chiếu đúng với ví dụ trên và với thư viện cryptography trên 200 cặp (khóa, bản rõ) ngẫu nhiên; tính bù, khóa yếu và nửa yếu cũng đã được kiểm bằng mã này.

### B.6 Cài đặt tham chiếu (des\_ref.py)

```python
# des_ref.py: DES tu dau, chi de hoc (khong dung cho san pham)

IP = [
    58, 50, 42, 34, 26, 18, 10,  2,
    60, 52, 44, 36, 28, 20, 12,  4,
    62, 54, 46, 38, 30, 22, 14,  6,
    64, 56, 48, 40, 32, 24, 16,  8,
    57, 49, 41, 33, 25, 17,  9,  1,
    59, 51, 43, 35, 27, 19, 11,  3,
    61, 53, 45, 37, 29, 21, 13,  5,
    63, 55, 47, 39, 31, 23, 15,  7,
]
FP = [
    40,  8, 48, 16, 56, 24, 64, 32,
    39,  7, 47, 15, 55, 23, 63, 31,
    38,  6, 46, 14, 54, 22, 62, 30,
    37,  5, 45, 13, 53, 21, 61, 29,
    36,  4, 44, 12, 52, 20, 60, 28,
    35,  3, 43, 11, 51, 19, 59, 27,
    34,  2, 42, 10, 50, 18, 58, 26,
    33,  1, 41,  9, 49, 17, 57, 25,
]
E = [
    32,  1,  2,  3,  4,  5,
     4,  5,  6,  7,  8,  9,
     8,  9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32,  1,
]
P = [
    16,  7, 20, 21, 29, 12, 28, 17,
     1, 15, 23, 26,  5, 18, 31, 10,
     2,  8, 24, 14, 32, 27,  3,  9,
    19, 13, 30,  6, 22, 11,  4, 25,
]
PC1 = [
    57, 49, 41, 33, 25, 17,  9,
     1, 58, 50, 42, 34, 26, 18,
    10,  2, 59, 51, 43, 35, 27,
    19, 11,  3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
     7, 62, 54, 46, 38, 30, 22,
    14,  6, 61, 53, 45, 37, 29,
    21, 13,  5, 28, 20, 12,  4,
]
PC2 = [
    14, 17, 11, 24,  1,  5,
     3, 28, 15,  6, 21, 10,
    23, 19, 12,  4, 26,  8,
    16,  7, 27, 20, 13,  2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32,
]
SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]
SBOX = [
    [
        [14,  4, 13,  1,  2, 15, 11,  8,  3, 10,  6, 12,  5,  9,  0,  7],
        [ 0, 15,  7,  4, 14,  2, 13,  1, 10,  6, 12, 11,  9,  5,  3,  8],
        [ 4,  1, 14,  8, 13,  6,  2, 11, 15, 12,  9,  7,  3, 10,  5,  0],
        [15, 12,  8,  2,  4,  9,  1,  7,  5, 11,  3, 14, 10,  0,  6, 13],
    ],
    [
        [15,  1,  8, 14,  6, 11,  3,  4,  9,  7,  2, 13, 12,  0,  5, 10],
        [ 3, 13,  4,  7, 15,  2,  8, 14, 12,  0,  1, 10,  6,  9, 11,  5],
        [ 0, 14,  7, 11, 10,  4, 13,  1,  5,  8, 12,  6,  9,  3,  2, 15],
        [13,  8, 10,  1,  3, 15,  4,  2, 11,  6,  7, 12,  0,  5, 14,  9],
    ],
    [
        [10,  0,  9, 14,  6,  3, 15,  5,  1, 13, 12,  7, 11,  4,  2,  8],
        [13,  7,  0,  9,  3,  4,  6, 10,  2,  8,  5, 14, 12, 11, 15,  1],
        [13,  6,  4,  9,  8, 15,  3,  0, 11,  1,  2, 12,  5, 10, 14,  7],
        [ 1, 10, 13,  0,  6,  9,  8,  7,  4, 15, 14,  3, 11,  5,  2, 12],
    ],
    [
        [ 7, 13, 14,  3,  0,  6,  9, 10,  1,  2,  8,  5, 11, 12,  4, 15],
        [13,  8, 11,  5,  6, 15,  0,  3,  4,  7,  2, 12,  1, 10, 14,  9],
        [10,  6,  9,  0, 12, 11,  7, 13, 15,  1,  3, 14,  5,  2,  8,  4],
        [ 3, 15,  0,  6, 10,  1, 13,  8,  9,  4,  5, 11, 12,  7,  2, 14],
    ],
    [
        [ 2, 12,  4,  1,  7, 10, 11,  6,  8,  5,  3, 15, 13,  0, 14,  9],
        [14, 11,  2, 12,  4,  7, 13,  1,  5,  0, 15, 10,  3,  9,  8,  6],
        [ 4,  2,  1, 11, 10, 13,  7,  8, 15,  9, 12,  5,  6,  3,  0, 14],
        [11,  8, 12,  7,  1, 14,  2, 13,  6, 15,  0,  9, 10,  4,  5,  3],
    ],
    [
        [12,  1, 10, 15,  9,  2,  6,  8,  0, 13,  3,  4, 14,  7,  5, 11],
        [10, 15,  4,  2,  7, 12,  9,  5,  6,  1, 13, 14,  0, 11,  3,  8],
        [ 9, 14, 15,  5,  2,  8, 12,  3,  7,  0,  4, 10,  1, 13, 11,  6],
        [ 4,  3,  2, 12,  9,  5, 15, 10, 11, 14,  1,  7,  6,  0,  8, 13],
    ],
    [
        [ 4, 11,  2, 14, 15,  0,  8, 13,  3, 12,  9,  7,  5, 10,  6,  1],
        [13,  0, 11,  7,  4,  9,  1, 10, 14,  3,  5, 12,  2, 15,  8,  6],
        [ 1,  4, 11, 13, 12,  3,  7, 14, 10, 15,  6,  8,  0,  5,  9,  2],
        [ 6, 11, 13,  8,  1,  4, 10,  7,  9,  5,  0, 15, 14,  2,  3, 12],
    ],
    [
        [13,  2,  8,  4,  6, 15, 11,  1, 10,  9,  3, 14,  5,  0, 12,  7],
        [ 1, 15, 13,  8, 10,  3,  7,  4, 12,  5,  6, 11,  0, 14,  9,  2],
        [ 7, 11,  4,  1,  9, 12, 14,  2,  0,  6, 10, 13, 15,  3,  5,  8],
        [ 2,  1, 14,  7,  4, 10,  8, 13, 15, 12,  9,  0,  3,  5,  6, 11],
    ],
]

def bits(x, n):
    return [(x >> (n - 1 - i)) & 1 for i in range(n)]

def num(b):
    v = 0
    for x in b:
        v = (v << 1) | x
    return v

def permute(b, table):
    return [b[i - 1] for i in table]

def subkeys(key64):
    k = permute(bits(key64, 64), PC1)
    c, d = k[:28], k[28:]
    out = []
    for s in SHIFTS:
        c, d = c[s:] + c[:s], d[s:] + d[:s]
        out.append(permute(c + d, PC2))
    return out

def feistel(r, k):
    x = [a ^ b for a, b in zip(permute(r, E), k)]
    y = []
    for i in range(8):
        s = x[6 * i:6 * i + 6]
        row, col = (s[0] << 1) | s[5], num(s[1:5])
        y += bits(SBOX[i][row][col], 4)
    return permute(y, P)

def des_block(block64, key64, decrypt=False):
    ks = subkeys(key64)
    if decrypt:
        ks = ks[::-1]
    b = permute(bits(block64, 64), IP)
    l, r = b[:32], b[32:]
    for k in ks:
        l, r = r, [a ^ f for a, f in zip(l, feistel(r, k))]
    return num(permute(r + l, FP))

if __name__ == "__main__":
    c = des_block(0x0123456789ABCDEF, 0x133457799BBCDFF1)
    assert c == 0x85E813540F0AB405
    assert des_block(c, 0x133457799BBCDFF1, True) == 0x0123456789ABCDEF
    print("DES OK")
```

Bài tập gắn với phụ lục này: (1) đo thời gian một khối và giải thích vì sao bản này chậm hơn thư viện hàng nghìn lần; (2) viết tấn công dò khóa trên DES rút gọn còn 4 vòng với khóa 20 bit để thấy nguyên lý; (3) cài tấn công meet-in-the-middle lên 2DES với khóa rút gọn mỗi khóa 20 bit và đếm chi phí; (4) chứng minh tính bù từ cấu trúc (XOR với khóa và trạng thái bị đảo cùng nhau triệt tiêu ở bước XOR khóa).

## Phụ lục C. Cài đặt tham chiếu AES-128, ChaCha20 và Poly1305

Mục tiêu: tự tay viết lại các nguyên thủy hiện đại để hiểu từng bước, rồi đối chiếu với vector kiểm thử chính thức. Code ở đây chỉ để học, không dùng trong sản phẩm (không chống tấn công kênh kề, chậm, không kiểm tra đầu vào). Trong thực tế luôn dùng thư viện đã kiểm toán như `cryptography`, libsodium hoặc OpenSSL.

### C.1. AES-128 từ đầu (FIPS 197)

Ba ý chính cần nhớ lại từ chương 3:

- S-box là phép nghịch đảo trong GF(2^8) (đa thức tối giản x^8 + x^4 + x^3 + x + 1, tức 0x11B) theo sau bởi một phép biến đổi affine cố định cộng hằng 0x63. Code dưới đây tự sinh S-box thay vì chép bảng, nên nếu sai một chi tiết là kết quả sai ngay.
- ShiftRows dịch vòng hàng r sang trái r vị trí. MixColumns nhân mỗi cột với ma trận có hệ số 2, 3, 1, 1 trong GF(2^8).
- Khoá 128 bit mở rộng thành 11 khoá vòng; vòng cuối bỏ MixColumns.

Trạng thái được lưu theo cột: chỉ số byte = 4 · cột + hàng, đúng thứ tự byte vào của FIPS 197.

```python
# ---------- AES-128 tham chieu (FIPS 197), chi de hoc ----------
def xtime(a):
    a <<= 1
    return (a ^ 0x11B) & 0xFF if a & 0x100 else a

def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = xtime(a)
        b >>= 1
    return r

def make_sbox():
    # nghich dao trong GF(2^8) roi bien doi affine
    inv = [0] * 256
    for a in range(1, 256):
        for b in range(1, 256):
            if gmul(a, b) == 1:
                inv[a] = b
                break
    sbox = []
    for a in range(256):
        x = inv[a]
        y = x
        for i in range(1, 5):
            y ^= ((x << i) | (x >> (8 - i))) & 0xFF
        sbox.append(y ^ 0x63)
    return sbox

SBOX = make_sbox()
INV_SBOX = [0] * 256
for i, v in enumerate(SBOX):
    INV_SBOX[v] = i

def expand_key(key):
    w = [list(key[4 * i:4 * i + 4]) for i in range(4)]
    rcon = 1
    for i in range(4, 44):
        t = w[i - 1][:]
        if i % 4 == 0:
            t = t[1:] + t[:1]
            t = [SBOX[b] for b in t]
            t[0] ^= rcon
            rcon = xtime(rcon)
        w.append([a ^ b for a, b in zip(w[i - 4], t)])
    return [sum(w[4 * r:4 * r + 4], []) for r in range(11)]

def add_round_key(s, k):
    return [a ^ b for a, b in zip(s, k)]

def sub_bytes(s, box=SBOX):
    return [box[b] for b in s]

def shift_rows(s):
    # s la 16 byte theo cot: chi so = 4*cot + hang
    return [s[4 * ((c + r) % 4) + r] for c in range(4) for r in range(4)]

def inv_shift_rows(s):
    return [s[4 * ((c - r) % 4) + r] for c in range(4) for r in range(4)]

def mix_columns(s, m=(2, 3, 1, 1)):
    out = []
    for c in range(4):
        col = s[4 * c:4 * c + 4]
        for r in range(4):
            out.append(
                gmul(col[0], m[(0 - r) % 4]) ^ gmul(col[1], m[(1 - r) % 4]) ^
                gmul(col[2], m[(2 - r) % 4]) ^ gmul(col[3], m[(3 - r) % 4]))
    return out

def inv_mix_columns(s):
    return mix_columns(s, (14, 11, 13, 9))

def aes128_encrypt_block(block, key):
    rk = expand_key(key)
    s = add_round_key(list(block), rk[0])
    for r in range(1, 10):
        s = add_round_key(mix_columns(shift_rows(sub_bytes(s))), rk[r])
    return bytes(add_round_key(shift_rows(sub_bytes(s)), rk[10]))

def aes128_decrypt_block(block, key):
    rk = expand_key(key)
    s = add_round_key(list(block), rk[10])
    for r in range(9, 0, -1):
        s = inv_shift_rows(s)
        s = sub_bytes(s, INV_SBOX)
        s = inv_mix_columns(add_round_key(s, rk[r]))
    s = add_round_key(sub_bytes(inv_shift_rows(s), INV_SBOX), rk[0])
    return bytes(s)
```

Vector kiểm thử (FIPS 197, Phụ lục C.1): khoá 000102030405060708090a0b0c0d0e0f, bản rõ 00112233445566778899aabbccddeeff cho bản mã 69c4e0d86a7b0430d8cdb78070b4c55a. Đã chạy: khớp vector này, khớp ví dụ ở Phụ lục B của FIPS 197 (bản mã 3925841d02dc09fbdc118597196a0b32), S-box có SBOX\[0x00\] = 0x63, SBOX\[0x53\] = 0xED, SBOX\[0xFF\] = 0x16, và 200 khối ngẫu nhiên cho kết quả giống hệt thư viện `cryptography` ở chế độ ECB (cả mã hoá lẫn giải mã).

### C.2. ChaCha20 và Poly1305 (RFC 8439)

**ChaCha20** là mã dòng thuộc họ ARX (cộng, xoay bit, XOR), không dùng bảng tra nên tự nhiên chống tấn công thời gian truy cập bộ nhớ đệm. Trạng thái gồm 16 từ 32 bit: 4 hằng số "expand 32-byte k", 8 từ khoá, 1 bộ đếm khối, 3 từ nonce. Mỗi khối chạy 20 vòng (10 cặp vòng cột/đường chéo) của quarter-round rồi cộng lại trạng thái ban đầu, cho 64 byte keystream. Mã hoá chính là XOR keystream với dữ liệu, giống chế độ CTR, nên cũng có bài học cũ: không bao giờ dùng lại cặp (khoá, nonce).

**Poly1305** là MAC dùng một lần: khoá 32 bit chia thành r (16 byte, bị "clamp" xoá một số bit) và s (16 byte). Thông điệp cắt thành khối 16 byte, mỗi khối thêm byte 0x01 rồi coi như số nguyên; tích luỹ acc = (acc + khối) · r mod (2^130 - 5); thẻ là (acc + s) mod 2^128. Vì là MAC dùng một lần, khoá Poly1305 phải khác nhau cho mỗi thông điệp: trong ChaCha20-Poly1305 (AEAD của TLS 1.3) khoá này lấy từ khối ChaCha20 có bộ đếm 0, còn dữ liệu được mã hoá từ bộ đếm 1.

```python
# ---------- ChaCha20 (RFC 8439) ----------
def rotl32(x, n):
    return ((x << n) & 0xFFFFFFFF) | (x >> (32 - n))

def quarter_round(s, a, b, c, d):
    s[a] = (s[a] + s[b]) & 0xFFFFFFFF; s[d] = rotl32(s[d] ^ s[a], 16)
    s[c] = (s[c] + s[d]) & 0xFFFFFFFF; s[b] = rotl32(s[b] ^ s[c], 12)
    s[a] = (s[a] + s[b]) & 0xFFFFFFFF; s[d] = rotl32(s[d] ^ s[a], 8)
    s[c] = (s[c] + s[d]) & 0xFFFFFFFF; s[b] = rotl32(s[b] ^ s[c], 7)

def chacha20_block(key, counter, nonce):
    import struct
    const = [0x61707865, 0x3320646E, 0x79622D32, 0x6B206574]
    state = const + list(struct.unpack("<8I", key)) + [counter] + list(struct.unpack("<3I", nonce))
    w = state[:]
    for _ in range(10):
        quarter_round(w, 0, 4, 8, 12); quarter_round(w, 1, 5, 9, 13)
        quarter_round(w, 2, 6, 10, 14); quarter_round(w, 3, 7, 11, 15)
        quarter_round(w, 0, 5, 10, 15); quarter_round(w, 1, 6, 11, 12)
        quarter_round(w, 2, 7, 8, 13); quarter_round(w, 3, 4, 9, 14)
    out = [(a + b) & 0xFFFFFFFF for a, b in zip(w, state)]
    return struct.pack("<16I", *out)

def chacha20_xor(key, counter, nonce, data):
    out = bytearray()
    for i in range(0, len(data), 64):
        ks = chacha20_block(key, counter + i // 64, nonce)
        out += bytes(a ^ b for a, b in zip(data[i:i + 64], ks))
    return bytes(out)

# ---------- Poly1305 (RFC 8439) ----------
def poly1305(key, msg):
    r = int.from_bytes(key[:16], "little") & 0x0FFFFFFC0FFFFFFC0FFFFFFC0FFFFFFF
    s = int.from_bytes(key[16:], "little")
    p = (1 << 130) - 5
    acc = 0
    for i in range(0, len(msg), 16):
        n = int.from_bytes(msg[i:i + 16] + b"\x01", "little")
        acc = (acc + n) * r % p
    return ((acc + s) & ((1 << 128) - 1)).to_bytes(16, "little")
```

Đã chạy và khớp vector của RFC 8439: khối ChaCha20 ở mục 2.3.2 (khoá 00..1f, bộ đếm 1, nonce 000000090000004a00000000, khối bắt đầu bằng 10f1e7e4d13b5915500fdd1fa32071c4); mã hoá thông điệp "Ladies and Gentlemen of the class of '99..." ở mục 2.4.2 (bản mã bắt đầu bằng 6e2e359a2568f98041ba0728dd0d6981, giải mã ngược lại đúng bản rõ); Poly1305 ở mục 2.5.2 với khoá 85d6be78...f51b và thông điệp "Cryptographic Forum Research Group" cho thẻ a8061dc1305136c6c22b8baf0c0127a9.

Đoạn kiểm thử tự động gom lại:

```python
if __name__ == "__main__":
    key = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    pt = bytes.fromhex("00112233445566778899aabbccddeeff")
    ct = aes128_encrypt_block(pt, key)
    assert ct.hex() == "69c4e0d86a7b0430d8cdb78070b4c55a"
    assert aes128_decrypt_block(ct, key) == pt
    ck = bytes(range(32)); cn = bytes.fromhex("000000090000004a00000000")
    assert chacha20_block(ck, 1, cn).hex().startswith("10f1e7e4d13b5915500fdd1fa32071c4")
    pk = bytes.fromhex("85d6be7857556d337f4452fe42d506a80103808afb0db2fd4abff6af4149f51b")
    assert poly1305(pk, b"Cryptographic Forum Research Group").hex() == "a8061dc1305136c6c22b8baf0c0127a9"
    print("OK")
```

### C.3. GCM: ý tưởng và cái bẫy

AES-GCM là CTR (mã hoá) cộng GHASH (xác thực). GHASH là đa thức trong GF(2^128) với đa thức tối giản x^128 + x^7 + x^2 + x + 1: khoá băng H = AES\_K(0^128); dữ liệu xác thực thêm (AAD) và bản mã được đệm thành khối 128 bit, cộng với khối độ dài, rồi tính Y\_i = (Y\_{i-1} XOR khối\_i) · H. Thẻ cuối là GHASH XOR AES\_K(J0), với J0 là khối đếm khởi đầu dẫn từ nonce 96 bit.

Hai điểm cần nhớ, cả hai đã nêu ở chương 3 và đáng làm thành bài thực hành:

1. Nonce 96 bit không bao giờ được lặp với cùng một khoá. Nếu lặp, keystream bị dùng lại (lộ XOR của hai bản rõ) và kẻ tấn công còn khôi phục được H bằng cách giải phương trình đa thức, từ đó giả mạo thẻ tuỳ ý ("forbidden attack").
2. Thẻ bị cắt ngắn làm giảm mạnh độ an toàn xác thực; giữ thẻ đủ 128 bit.

Vì GHASH cần phép nhân không có hằng thời gian khi cài đặt tay, nên mới có lý do để nhiều giao thức mới chọn ChaCha20-Poly1305 trên thiết bị không có tăng tốc AES.

### C.4. Bài tập cho phụ lục C

1. Thêm hàm aes128\_ctr(key, nonce, data) dựa trên aes128\_encrypt\_block, kiểm tra với thư viện `cryptography`.
2. Cài đặt AES-128-CBC có đệm PKCS7, rồi viết một padding oracle giả lập tấn công nó (xem chương 3).
3. Đo số lần gọi gmul trong một lần mã hoá và đề xuất cách tăng tốc bằng bảng T hoặc bảng nhân sẵn. Thảo luận vì sao bảng tra làm lộ thông tin qua bộ nhớ đệm.
4. Ghép chacha20\_block (bộ đếm 0) với poly1305 để cài đặt AEAD ChaCha20-Poly1305 theo RFC 8439 mục 2.8 (nhớ đệm AAD và bản mã về bội của 16 byte và nối độ dài 64 bit của AAD và bản mã), rồi so với `ChaCha20Poly1305` trong thư viện `cryptography`.
5. Mô phỏng tấn công dùng lại nonce của ChaCha20: mã hoá hai thông điệp bằng cùng (khoá, nonce) và khôi phục một thông điệp khi biết một phần thông điệp kia (crib dragging).

## Phụ lục D. Thám mã vi sai và tuyến tính

Hai kỹ thuật này là lý do vì sao S-box và số vòng của mã khối được thiết kế như hiện nay. Phụ lục này làm trên S-box 4 bit của PRESENT (nhỏ để in được toàn bộ bảng và tự kiểm bằng tay), rồi nêu cách mở rộng sang AES và DES.

### D.1. Thám mã vi sai (differential cryptanalysis)

Ý tưởng của Biham–Shamir: chọn cặp bản rõ có hiệu XOR định trước dx, rồi quan sát hiệu XOR dy của hai bản mã. Nếu cặp (dx, dy) xuất hiện với xác suất cao hơn ngẫu nhiên thì có thể dùng để loại phần lớn giá trị khoá. XOR với khoá không làm đổi hiệu XOR, nên khoá "biến mất" khỏi đặc trưng vi sai; chỉ S-box mới quyết định xác suất.

**Bảng phân phối vi sai (DDT).** DDT\[dx\]\[dy\] là số đầu vào x (trong 16 giá trị) sao cho S(x) XOR S(x XOR dx) = dy. Mỗi hàng có tổng 16. Độ đều vi sai là giá trị lớn nhất trong bảng (trừ hàng dx = 0), càng nhỏ càng tốt.

```python
S = [0xC, 0x5, 0x6, 0xB, 0x9, 0x0, 0xA, 0xD, 0x3, 0xE, 0xF, 0x8, 0x4, 0x7, 0x1, 0x2]

def ddt(S):
    n = len(S)
    T = [[0] * n for _ in range(n)]
    for x in range(n):
        for dx in range(n):
            T[dx][S[x] ^ S[x ^ dx]] += 1
    return T
```

Đã chạy: mọi hàng có tổng 16, DDT\[0\]\[0\] = 16, độ đều vi sai bằng 4 (S-box 4 bit tốt nhất có thể đạt 4). Với dx = 1, hàng DDT là \[0,0,0,4,0,0,0,4,0,4,0,0,0,4,0,0\], tức dy chỉ có thể là 3, 7, 9 hoặc 13, mỗi giá trị với xác suất 4/16 = 1/4. Giá trị lớn nhất 4 cũng xuất hiện ở (dx, dy) = (0xF, 0xF).

**Tấn công một vòng.** Giả sử y = S(x XOR k) với k 4 bit bí mật. Với mỗi cặp (x, x XOR dx) biết cả hai đầu ra, chỉ giữ các ứng viên k thoả S(x XOR k) XOR S(x XOR dx XOR k) = y1 XOR y2. Giao các tập ứng viên qua nhiều cặp sẽ thu hẹp k.

```python
import random

def candidates(S, pairs, dx):
    """pairs: danh sach (x, y1, y2) voi y = S(x ^ k)."""
    return {k for k in range(16)
            if all(S[x ^ k] ^ S[x ^ dx ^ k] == y1 ^ y2 for x, y1, y2 in pairs)}

k = 0xB
pairs = [(x, S[x ^ k], S[x ^ 1 ^ k]) for x in random.sample(range(16), 6)]
print(candidates(S, pairs, 1))   # {10, 11}: k va k ^ dx
```

Đã chạy: với k = 0xB và dx = 1 ra tập {10, 11}. Luôn còn đúng hai ứng viên k và k XOR dx, vì hoán đổi hai phần tử của cặp không đổi hiệu. Để phân biệt cần thêm một cặp với dx khác hoặc kiểm tra trên một bản rõ/mã đã biết.

**Nhiều vòng.** Đặc trưng vi sai qua r vòng có xác suất xấp xỉ tích xác suất các S-box "hoạt động" (có hiệu khác 0) trên đường đi. Số cặp cần chọn khoảng 1 chia cho xác suất đó. Với DES 16 vòng, Biham–Shamir cần khoảng 2^47 cặp bản rõ chọn trước, nhanh hơn vét cạn 2^56 nhưng cần dữ liệu không thực tế. Theo tài liệu công khai, S-box của DES đã được thiết kế để chống tấn công này từ trước khi nó được công bố rộng rãi.

### D.2. Thám mã tuyến tính (linear cryptanalysis)

Ý tưởng của Matsui: tìm biểu thức XOR một số bit bản rõ, một số bit bản mã và một số bit khoá sao cho đúng với xác suất khác 1/2. Độ lệch eps = xác suất - 1/2 gọi là độ thiên (bias). Cần khoảng 1/eps^2 cặp bản rõ–bản mã biết trước để phân biệt.

**Bảng xấp xỉ tuyến tính (LAT).** Quy ước: LAT\[a\]\[b\] = số x sao cho trùng parity(a AND x) = parity(b AND S(x)), trừ n/2 = 8. Giá trị 0 nghĩa là không thiên, giá trị ±4 tương ứng độ thiên 4/16 = 1/4.

```python
def parity(v):
    return bin(v).count("1") & 1

def lat(S):
    n = len(S)
    return [[sum(parity(a & x) == parity(b & S[x]) for x in range(n)) - n // 2
             for b in range(n)] for a in range(n)]
```

Đã chạy: max |LAT\[a\]\[b\]| với a, b khác 0 bằng 4 (ví dụ LAT\[0xF\]\[0xA\] = 4), độ thiên lớn nhất của một S-box PRESENT là 1/4.

**Bổ đề xếp chồng (piling-up).** Ghép n xấp xỉ độc lập có độ thiên eps\_1, ..., eps\_n thì độ thiên tổng là 2^(n-1) nhân tích các eps\_i. Ví dụ ba S-box hoạt động với độ thiên 1/4: 2^2 · (1/4)^3 = 1/16, cần khoảng 16^2 = 256 cặp. Matsui áp dụng cho DES 16 vòng với khoảng 2^43 cặp bản rõ biết trước (kết quả công bố năm 1993), là tấn công đầu tiên được thực hiện thực nghiệm trên DES.

### D.3. Chiến lược đường rộng (wide trail) của AES

Thay vì chỉ dựa vào S-box, AES chứng minh cận trên theo số S-box hoạt động tối thiểu. ShiftRows và MixColumns (ma trận MDS) đảm bảo trong bốn vòng liên tiếp có ít nhất 25 S-box hoạt động. S-box của AES có độ đều vi sai 4 trên 256, tức mỗi S-box hoạt động nhân xác suất tối đa 2^-6. Do đó xác suất đặc trưng vi sai bốn vòng nhỏ hơn hoặc bằng (2^-6)^25 = 2^-150, thấp hơn nhiều so với 2^-128, nên tấn công theo hướng này không khả thi. Lập luận tương tự áp dụng cho thám mã tuyến tính với tương quan của S-box. Đây là cách "thiết kế có chứng minh" thay cho thử sai; nguồn đầy đủ là sách The Design of Rijndael của Daemen và Rijmen.

Các con số trong phụ lục này về DES (2^47, 2^43) và AES (25 S-box, 2^-150) lấy từ tài liệu gốc chứ không phải do máy tính lại trong phiên này; chỉ các kết quả DDT, LAT và tấn công một vòng ở trên được chạy kiểm chứng.

### D.4. Bài tập cho phụ lục D

1. In toàn bộ DDT và LAT của S-box PRESENT. Tìm tất cả cặp (dx, dy) có xác suất 1/4 và liệt kê các đầu vào làm nó đúng.
2. Tính độ đều vi sai và độ phi tuyến của S-box AES (sinh bằng phụ lục C), so sánh với S-box 4 bit.
3. Cài một SPN nhỏ gồm 4 S-box PRESENT, hoán vị bit và khoá vòng 16 bit, 3 vòng. Tìm đặc trưng vi sai tốt nhất bằng tìm kiếm vét cạn trên DDT.
4. Mở rộng tấn công ở D.1 để khôi phục khoá vòng cuối của SPN ở câu 3 (tấn công 4 vòng hoặc ngắn hơn); đo số cặp cần dùng và so với 1 chia cho xác suất đặc trưng.
5. Dùng piling-up để ước lượng số cặp dữ liệu cho một xấp xỉ tuyến tính bạn tìm được ở câu 3, rồi kiểm chứng bằng thực nghiệm với khoá ngẫu nhiên.

## Phụ lục E. Một số chứng minh an toàn mẫu

Mục tiêu là học cách lập luận của an toàn chứng minh được (chương 9): phát biểu định nghĩa bằng trò chơi, rồi quy (reduction) việc phá sơ đồ về việc phá một giả định đã biết. Các chứng minh dưới đây viết ở mức phác thảo đủ để hiểu ý tưởng, không chặt chẽ từng hằng số như bài báo gốc. Khi cần cận chính xác, hãy xem nguồn được nêu cuối mỗi mục.

### E.1. One-time pad có bí mật hoàn hảo

**Phát biểu.** Với khoá K phân phối đều trên n bit và C = M XOR K, với mọi bản rõ m và bản mã c: xác suất Pr\[C = c | M = m\] không phụ thuộc m.

**Chứng minh.** C = c khi và chỉ khi K = m XOR c. Vì K đều nên xác suất này bằng 2^-n, không phụ thuộc m. Theo định nghĩa Shannon, bí mật hoàn hảo: bản mã không cho kẻ tấn công thêm thông tin nào về bản rõ, dù hắ có sức mạnh tính toán vô hạn. (Kiểm tra thực nghiệm đã chạy: với n = 3 bit, mỗi bản mã trong 8 giá trị xuất hiện đúng một lần khi duyệt 8 khoá, với m = 000 cũng như m = 101.)

**Giới hạn liên quan.** Shannon chứng minh không gian khoá phải chứa ít nhất bằng số bản rõ có thể. Khoá dùng lại hai lần làm mất tính chất này: c1 XOR c2 = m1 XOR m2, đây là gốc của lỗi tái dụng nonce ở chương 3.

### E.2. Mã dòng dựa trên PRG

**Sơ đồ.** Cho PRG G mở rộng khoá ngắn k thành dãy dài; mã hoá E(k, m) = m XOR G(k).

**Định lý.** Nếu G là PRG an toàn thì sơ đồ an toàn ngữ nghĩa đối với kẻ chỉ nghe lén một bản mã. Cụ thể: với mọi kẻ tấn công A, tồn tại kẻ phân biệt B (chạy thời gian gần bằng A) sao cho lợi thế của A ít hơn hoặc bằng 2 nhân lợi thế phân biệt PRG của B.

**Phác thảo chứng minh (lai ghiép, hybrid).**

1. Trò chơi thật: thách thức mã hoá m\_b XOR G(k) với k ngẫu nhiên.
2. Trò chơi lai: thay G(k) bằng chuỗi thực sự ngẫu nhiên r. Khi đó m\_b XOR r là đều và độc lập với b (theo E.1), nên A chỉ đoán đúng với xác suất 1/2.
3. Nếu A phân biệt được trò thật với trò lai thì xây B như sau: nhận một chuỗi y (là G(k) hoặc ngẫu nhiên), đưa m\_b XOR y cho A, in kết quả "A đoán đúng". Sai khác giữa hai trò chơi chính là lợi thế của B.

Bài học: an toàn chỉ được đảm bảo cho một lần dùng; dùng cùng khoá hai lần là phá giả thiết của trò chơi một lần, không phải lỗi của PRG.

### E.3. Chế độ CTR là IND-CPA nếu F là PRF

**Sơ đồ.** Mã hoá thông điệp gồm l khối: chọn nonce ngẫu nhiên r, bản mã là (r, m\_1 XOR F\_k(r+1), ..., m\_l XOR F\_k(r+l)).

**Định lý (Bellare–Desai–Jokipii–Rogaway 1997, dạng rút gọn).** Nếu F là PRF có đầu ra n bit và kẻ tấn công hỏi q lần mã hoá, mỗi lần không quá l khối, thì lợi thế IND-CPA nhỏ hơn hoặc bằng 2 nhân lợi thế phân biệt PRF của F cộng một số hạng ngày sinh cỡ q²l / 2^n.

**Phác thảo.** Thay F\_k bằng hàm ngẫu nhiên thật f (tốn 2 nhân lợi thế PRF theo cách xây B ở E.2). Với f ngẫu nhiên, mỗi lần gọi f ở điểm mới cho giá trị đều và độc lập, nên bản mã che được bản rõ y như OTP. Rủi ro duy nhất là hai lần mã hoá dùng các đoạn "r+1..r+l" chồng nhau; theo nghịch lý ngày sinh xác suất điều này cỡ q²l / 2^n. Đây là lý do vì sao CTR với khối 64 bit (3DES, Blowfish) cần đổi khoá sau khoảng 2^32 khối và vì sao AES (n = 128) thoải mái hơn nhiều.

### E.4. MAC từ PRF và bài học CBC-MAC

**Sơ đồ.** Với thông điệp đúng một khối, thẻ t = F\_k(m).

**Định lý.** Nếu F là PRF có đầu ra n bit thì sơ đồ là MAC an toàn trước giả mạo (EUF-CMA) với lợi thế nhỏ hơn hoặc bằng lợi thế phân biệt PRF cộng 2^-n.

**Chứng minh.** Nếu F\_k bị thay bằng hàm ngẫu nhiên f, thì thẻ của một thông điệp mới m\* (chưa được hỏi) là giá trị đều chưa từng lộ, nên kẻ tấn công đoán đúng với xác suất 2^-n. Chênh lệch giữa hai thế giới là lợi thế của một kẻ phân biệt PRF.

**Bài học: CBC-MAC không an toàn với thông điệp độ dài thay đổi.** Nếu biết t1 = CBC-MAC(m1) và t2 = CBC-MAC(m2) (m1, m2 mỗi cái một khối), thì thông điệp m3 = m1 || (m2 XOR t1) có thẻ CBC-MAC bằng đúng t2, không cần hỏi thêm. Lý do: sau khối đầu trạng thái là t1, khối hai XOR vào sẽ triệt tiêu t1 và đưa về đúng trạng thái như khi mã hoá m2 từ IV bằng 0. Đã chạy với AES và khoá ngẫu nhiên: thẻ của m3 trùng t2. Do đó người ta dùng CMAC (khoá phụ cho khối cuối) hoặc HMAC cho thông điệp dài bất kỳ.

### E.5. Encrypt-then-MAC cho an toàn chống bản mã chọn

**Sơ đồ.** Mã hoá m bằng khoá k1 (IND-CPA) được c, rồi trả (c, T) với T = MAC\_k2(c). Giải mã kiểm tra thẻ trước; sai thì từ chối, không giải mã.

**Định lý.** Nếu mã hoá là IND-CPA và MAC là SUF-CMA (mạnh hơn EUF: không tạo được thẻ mới cho cả thông điệp đã hỏi) và hai khoá độc lập, thì sơ đồ là IND-CCA2.

**Phác thảo.** Giả sử kẻ tấn công hỏi giải mã một (c, T) khác với bản thách thức. Có hai khả năng. (a) Cặp này chưa từng do bên mã hoá sinh ra: thì T là một giả mạo MAC, xảy ra với xác suất đã bị chặn bởi SUF-CMA, nên giải mã từ chối. (b) Cặp này đã do mã hoá sinh ra (và khác bản thách thức): việc này chỉ xảy ra với (c, T') khác thẻ, nên cũng là giả mạo mạnh. Vì vậy mọi truy vấn giải mã hợp lệ đều đã biết kết quả (mà không cần khoá), nên oracle giải mã không cho thêm thông tin, và IND-CCA2 quy về IND-CPA.

**So sánh.** MAC-then-encrypt và encrypt-and-MAC không có bảo đảm chung này; bản mã CBC với kiểm tra MAC sau khi giải mã và đệm là đúng tình huống của padding oracle (chương 3). Đây là lý do GCM, ChaCha20-Poly1305 (phụ lục C) và các chế độ AEAD khác được khuyến nghị.

### E.6. Nguồn để đọc tiếp

- M. Bellare, A. Desai, E. Jokipii, P. Rogaway, A Concrete Security Treatment of Symmetric Encryption (1997): cận chính xác cho CTR/CBC.
- M. Bellare, C. Namprempre, Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm (2000): chứng minh đầy đủ cho E.5.
- J. Katz, Y. Lindell, Introduction to Modern Cryptography: giáo trình chuẩn cho cách trình bày trò chơi và reduction.

Các tài liệu trên được nêu từ kiến thức sẵn có, chưa được tra lại trực tuyến trong phiên này; hãy tìm bản gốc để kiểm tra các hằng số trước khi trích dẫn.

### E.7. Bài tập cho phụ lục E

1. Viết lại chứng minh E.1 cho trường hợp khoá chỉ phân phối đều trên một nhóm con của {0,1}^n; chỉ ra bí mật hoàn hảo bị phá ra sao.
2. Mô phỏng trò chơi IND-CPA cho CTR: với nonce 16 bit (quá ngắn) đo xác suất kẻ tấn công thắng khi q thay đổi, so với cận q²l / 2^n.
3. Nếu MAC chỉ an toàn EUF-CMA (không phải SUF-CMA), điểm nào của chứng minh E.5 bị hỏng? Đưa ví dụ một MAC như vậy.
4. Tấn công CBC-MAC ở E.4 cho thông điệp dài hai khối rồi viết test tự động.
5. Chứng minh rằng dùng hàm băm kháng va chạm vẫn chưa đủ để MAC H(k || m) an toàn (gợi ý: length extension, chương 4).

## Phụ lục F. Số ngẫu nhiên mật mã, dẫn xuất khoá và quản lý khoá

Mọi thuật toán trong giáo trình đều giả định khoá được sinh ngẫu nhiên đều và giữ bí mật. Trong hệ thống thật, hai giả định này là nơi hay hỏng nhất, nhiều hơn cả việc thuật toán bị phá.

### F.1. Nguồn ngẫu nhiên và CSPRNG

**Entropy** là lượng bất định mà kẻ tấn công không đoán được, đo bằng bit. Hệ điều hành thu entropy từ phần cứng (thời gian ngắt, dao động, bộ sinh số ngẫu nhiên trong CPU) rồi trộn qua một **CSPRNG** (bộ sinh giả ngẫu nhiên an toàn mật mã). Điều cần nhớ:

- Trên Linux dùng `getrandom()` hoặc `/dev/urandom`; trên Windows dùng `BCryptGenRandom`. Trong Python dùng module `secrets` hoặc `os.urandom`, không dùng `random`.
- Module `random` của Python dùng Mersenne Twister, không đạt yêu cầu mật mã. Đoạn code dưới đây chứng minh: chỉ cần 624 đầu ra 32 bit liên tiếp là khôi phục được toàn bộ trạng thái và đoán mọi giá trị tiếp theo.
- Entropy không được đo bằng "trông có vẻ ngẫu nhiên". Entropy Shannon theo byte của 100000 byte từ `os.urandom` đo được 7.9984 bit/byte (gần 8), còn đoạn văn bản lặp lại chỉ khoảng 2.79 bit/byte. Nhưng một dãy sinh từ seed 12345 bằng MT cũng đạt entropy byte cao, mà vẫn hoàn toàn dự đoán được: thống kê không thay thế được thiết kế.

```python
import random

def untemper(y):
    y ^= y >> 18
    y ^= (y << 15) & 0xEFC60000
    t = y
    for _ in range(5):
        t = y ^ ((t << 7) & 0x9D2C5680)
    y = t
    t = y
    for _ in range(3):
        t = y ^ (t >> 11)
    return t

victim = random.Random(12345)
out = [victim.getrandbits(32) for _ in range(624)]
state = [untemper(v) for v in out]
clone = random.Random()
clone.setstate((3, tuple(state + [624]), None))
assert [clone.getrandbits(32) for _ in range(5)] == [victim.getrandbits(32) for _ in range(5)]
```

Đã chạy: assert đúng, bản sao clone dự đoán chính xác các giá trị tiếp theo của bản gốc.

**DRBG chuẩn.** NIST SP 800-90A mô tả Hash\_DRBG, HMAC\_DRBG và CTR\_DRBG, khởi tạo từ entropy thật. Bản gốc SP 800-90A cũng từng có Dual\_EC\_DRBG; đây là ví dụ kinh điển về bộ sinh có nghi vấn cài sẵn cửa sau (hằng số điểm trên đường cong do người thiết kế chọn), và đã bị rút khỏi chuẩn. Hãy tự tra lại lịch sử đầy đủ trên trang NIST trước khi trích dẫn vì phần này viết từ kiến thức sẵn có.

### F.2. HKDF (RFC 5869)

Một khoá gốc (ví dụ bí mật chung từ DH) không được dùng trực tiếp làm khoá AES: nó không đều và bạn thường cần nhiều khoá khác nhau (mã hoá, MAC, hai chiều). HKDF làm hai việc:

- **Extract:** PRK = HMAC(salt, IKM), gộp entropy rải rác của IKM thành một khoá giả ngẫu nhiên đều.
- **Expand:** T(i) = HMAC(PRK, T(i-1) || info || i), nối các T(i) lấy đủ độ dài. Tham số info tách miền dùng (ví dụ "client write key" và "server write key").

TLS 1.3 dùng HKDF làm nền cho toàn bộ lịch khoá (chương 6).

```python
import hmac, hashlib

def hkdf_extract(salt, ikm, h=hashlib.sha256):
    if not salt:
        salt = bytes(h().digest_size)
    return hmac.new(salt, ikm, h).digest()

def hkdf_expand(prk, info, length, h=hashlib.sha256):
    t, okm, i = b"", b"", 1
    while len(okm) < length:
        t = hmac.new(prk, t + info + bytes([i]), h).digest()
        okm += t
        i += 1
    return okm[:length]

def hkdf(salt, ikm, info, length, h=hashlib.sha256):
    return hkdf_expand(hkdf_extract(salt, ikm, h), info, length, h)
```

Đã chạy và khớp RFC 5869 Test Case 1 (IKM = 22 byte 0x0b, salt = 000102...0c, info = f0f1...f9, L = 42): PRK = 077709362c2e32df0ddc3f0dc47bba6390b6c73bb50f9c3122ec844ad7c2b3e5, OKM = 3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865. Khớp cả Test Case 3 (salt và info rỗng) với OKM bắt đầu bằng 8da4e775a563c18f715f802a063c5a31b8a11f5c5ee1879ec3454e5f3c738d2d, và 50 bộ tham số ngẫu nhiên cho kết quả giống hệt HKDF của thư viện `cryptography`.

Lưu ý: HKDF dành cho khoá gốc đã có entropy cao. Với mật khẩu người dùng (entropy thấp) phải dùng KDF chậm có bộ nhớ như Argon2, scrypt hoặc PBKDF2 (chương 4).

### F.3. Quản lý khoá

Các nguyên tắc thực dụng, đúng với hầu hết hướng dẫn hiện hành (ví dụ NIST SP 800-57):

1. **Phân cấp khoá.** Khoá gốc (master/KEK) bảo vệ khoá dữ liệu (DEK). Chỉ khoá gốc nằm trong HSM hoặc dịch vụ quản lý khoá (KMS); khoá dữ liệu lưu cạnh dữ liệu dưới dạng đã mã hoá (envelope encryption). Đổi khoá gốc chỉ cần mã hoá lại các DEK, không cần mã hoá lại toàn bộ dữ liệu.
2. **Một khoá một mục đích.** Không dùng cùng một khoá cho mã hoá và ký, hoặc cho hai hệ thống khác nhau. Dùng HKDF với info khác nhau để tách.
3. **Vòng đời.** Sinh, phân phối, sử dụng, xoay vòng (rotation) theo thời gian hoặc theo lượng dữ liệu, thu hồi khi nghi lộ, tiêu hủ. Giới hạn số bản tin cho mỗi khoá (ví dụ GCM với nonce 96 bit ngẫu nhiên nên giới hạn khoảng 2^32 bản tin mỗi khoá, xem phụ lục C).
4. **Không đặt khoá trong mã nguồn hay Git.** Dùng biến môi trường có kiểm soát, trình quản lý bí mật hoặc KMS; quét khoá bị lộ bằng công cụ như gitleaks, và xoay khoá ngay nếu đã lộ, vì xóa commit không đủ.
5. **Xoay và xóa an toàn.** Khoá sao lưu cũng là bề mặt tấn công. Ghi chép ai được phép dùng khoá nào.
6. **Chia sẻ bí mật** (Shamir, chương 9) cho khoá gốc cần nhiều người cùng mở.

Một điểm cần để ý với đồ án của bạn: framework lai ở chương 8 cần trình bày rõ khoá phiên được sinh từ đâu (CSPRNG hay hạt từ mật khẩu bằng KDF chậm), nonce của chế độ AEAD được quản lý ra sao, và khoá được tách thành khoá mã hoá và khoá nhúng tin bằng HKDF như thế nào.

### F.4. Bài tập cho phụ lục F

1. Viết hàm sinh mật khẩu ngẫu nhiên dùng `secrets.choice` với bảng ký tự cho trước, và tính entropy lý thuyết theo độ dài (log2 của số tổ hợp).
2. Mở rộng đoạn clone Mersenne Twister: dự đoán một mã đăng nhập 6 chữ số sinh bằng `random.randrange` sau khi quan sát 624 mã trước đó (gợi ý: nhớ cách randrange dùng getrandbits).
3. Cài HKDF-SHA512 bằng cách đổi h, kiểm bằng RFC 5869 (Test Case 1 dùng SHA-256, nên tự đối chiếu với thư viện).
4. Thiết kế sơ đồ envelope encryption cho ứng dụng lưu ảnh đã nhúng tin (chương 8): vẽ sơ đồ khoá, nêu cách xoay khoá gốc.
5. Đọc mã nguồn một dự án mã nguồn mở nhỏ và liệt kê mọi nơi sinh số ngẫu nhiên; phân loại nơi nào dùng cho mục đích bảo mật.

## Phụ lục G. Đáp án tham khảo cho một số bài tập

Cách dùng: làm bài trước, rồi mới đối chiếu. Mọi con số dưới đây đã được tính bằng máy trong phiên này. Chỉ có đáp án cho các bài có kết quả số hoặc chứng minh ngắn ở chương 0 đến 9 (chỉ những bài có kết quả xác định); bài mở và bài lập trình dùng bộ test ở phần bài tập lập trình để tự kiểm.

### G.1. Chương 0

1. 17^-1 mod 3120 = 2753, vì 17 · 2753 = 46801 = 15 · 3120 + 1. Euclid mở rộng cho ra cùng kết quả (3120 là phi(3233) với 3233 = 61 · 53, khóa RSA của ví dụ 5.2).
2. phi(19) = 18 nên 5^18 = 1 (Fermat), 117 mod 18 = 9, do đó 5^117 = 5^9 mod 19. Bình phương-nhân cho 5^9 mod 19 = 1. Kết quả: 1. (5 có cấp 9 mod 19, không phải phần tử sinh.)
3. Các phần tử sinh của Z\_11^\* là 2, 6, 7, 8 (có phi(10) = 4 phần tử sinh). Kiểm tra bằng cách thấy g sinh ra đủ 10 giá trị khác nhau.
4. Giả sử d = gcd(a, n) > 1 và tồn tại b với ab = 1 (mod n), tức ab = 1 + kn. Vế trái chia hết cho d, vế phải 1 + kn chia d dư 1 (vì d chia n), mâu thuẫn với d > 1.
5. Với N = 2^64 giá trị, xác suất va chạm 50% ứng với k khoảng 1.1774 · 2^32, xấp xỉ 5.06 · 10^9 mẫu. Công thức 1 - e^(-k^2 / 2N) đạt 0.5 khi k = căn(2 ln 2 · N).

### G.2. Chương 2

1. KHOOR ZRUOG giải mã với dịch 3 thành HELLO WORLD. Brute force 26 khóa, chỉ khóa 3 cho văn bản có nghĩa.
2. CRYPTO với a = 7, b = 3 mã hoá thành RSPEGX. 7^-1 mod 26 = 15 (7 · 15 = 105 = 4 · 26 + 1). Giải mã x = 15 · (y - 3) mod 26 trả về CRYPTO.
3. gcd(13, 26) = 13 khác 1 nên 13 không khả nghịch mod 26, ánh xạ x -> 13x mod 26 không song ánh: mọi chữ ở vị trí chẵn (A, C, E, ...) đều thành A (với b = 0), nên không giải mã được.

### G.3. Chương 4

2. Với k = 2^20 và N = 2^64: k^2 / 2N = 2^40 / 2^65 = 2^-25, nên xác suất va chạm khoảng 2^-25 = 2.98 · 10^-8 (máy tính cho 2.980 · 10^-8). Rất nhỏ, nhưng kẻ tấn công chọn được k lớn hơn nên độ dài 64 bit không đủ với hàm băm mật mã.

### G.4. Chương 5

1. n = 11 · 13 = 143, phi = 10 · 12 = 120, d = 7^-1 mod 120 = 103 (7 · 103 = 721 = 6 · 120 + 1). Mã hoá m = 9: c = 9^7 mod 143 = 48. Giải mã: 48^103 mod 143 = 9, đúng.
2. Đặt s = p + q = n - phi + 1. Khi đó p và q là nghiệm của t^2 - s t + n = 0, t = (s ± căn(s^2 - 4n)) / 2. Chứng minh: phi = (p-1)(q-1) = n - (p + q) + 1. Thử với p = 1000003, q = 998244353: làm theo công thức cho lại đúng hai số này và s^2 - 4n là số chính phương.
3. Fermat: viết n = a^2 - b^2 với a = ceil(căn n) rồi tăng a cho đến khi a^2 - n là số chính phương. Với p = 1000003, q = 1000033 (cách nhau 30) tìm thấy ngay ở lần thử đầu. Hai thừa số càng gần nhau thuật toán càng nhanh; đây là lý do RSA cần p, q không quá gần nhau.
4. Đường cong y^2 = x^3 + 2x + 2 mod 17 có 18 điểm hữu hạn (affine): (0,6), (0,11), (3,1), (3,16), (5,1), (5,16), (6,3), (6,14), (7,6), (7,11), (9,1), (9,16), (10,6), (10,11), (13,7), (13,10), (16,4), (16,13). Cộng điểm ở vô cùng thì cấp nhóm là 19 (nguyên tố nên mọi điểm khác vô cùng đều là phần tử sinh).
5. Nếu n1 = p · q1 và n2 = p · q2 dùng chung p thì gcd(n1, n2) = p, rồi q1 = n1 / p, q2 = n2 / p. Ví dụ p = 1000003, q1 = 1000033, q2 = 999983: gcd trả về 1000003 và hai khóa bị phá cùng lúc. Thực tế đã gặp với khóa sinh trên thiết bị thiếu entropy (xem phụ lục F).

### G.5. Chương 1

2. Mã dòng c = m XOR ks. Kẻ tấn công XOR vào c một độ lệch delta thì bản rõ giải mã bị XOR đúng delta, mà không cần biết khoá. Ví dụ thông điệp "PAY 0100 TO BOB " với delta = "0100" XOR "9100" tại vị trí 4..7 giải mã thành "PAY 9100 TO BOB " (đã chạy), và bên nhận không phát hiện được vì không có MAC. Mã hoá chỉ che bí mật, không cam kết toàn vẹn; cần MAC hoặc AEAD (chương 4, phụ lục E).

Bài 1 và 3 là bài mở, không có đáp án duy nhất; hãy tự làm rồi nhờ Claude phản biện.

### G.6. Chương 3

1. Feistel 8 bit: chia bản rõ thành L (4 bit) và R (4 bit), mỗi vòng (L, R) -> (R, L XOR F(R, k)) với F(R, k) = R XOR k, hoán vị L và R sau vòng cuối. Ví dụ bản rõ 0xB7, khoá vòng 0x3, 0xA, 0x5: vòng 1: L=7, R=0xB XOR (7 XOR 3)=0xF; vòng 2: L=0xF, R=7 XOR (0xF XOR 0xA)=2; vòng 3: L=2, R=0xF XOR (2 XOR 5)=8; hoán vị cho 0x82. Giải mã dùng cùng hàm với khoá đảo thứ tự 5, A, 3 và trả về 0xB7 (đã chạy). Điểm cốt lõi: F không cần khả nghịch.
2. 0x57 · 0x13 = 0x57 · (0x10 + 0x02 + 0x01). Chuỗi xtime: 0x57 · 2 = 0xAE, · 4 = 0x47, · 8 = 0x8E, · 16 = 0x07. XOR: 0x07 XOR 0xAE XOR 0x57 = 0xFE. Đúng đáp số chuẩn.
3. Xem phụ lục C: khớp FIPS 197 Phụ lục B và C.1.
4. Padding oracle cho một khối CBC: với các byte từ cuối, thay IV giả và thử 256 giá trị cho đến khi oracle báo đệm hợp lệ; khi đó giá trị trung gian I\[j\] = g XOR pad, rồi bản rõ P\[j\] = I\[j\] XOR IV\[j\]. Chi tiết cần nhớ: ở byte cuối phải loại trường hợp đệm ..02 02 bằng cách đổi byte liền kề rồi hỏi lại. Đã chạy một máy chủ giả lập dùng `cryptography`: khôi phục đúng "Hello, padding!" cộng byte đệm 0x01 chỉ bằng truy vấn oracle. Với nhiều khối, lặp lại cho từng cặp khối liền kề.
5. CTR phụ thuộc vào (khoá, nonce, bộ đếm) là duy nhất cho mỗi khối keystream. Nếu một thiết bị dùng một khoá với bộ đếm 0, 1, 2... thì an toàn; nhưng nhiều thiết bị cùng khoá và cùng cách đếm sẽ tạo cùng keystream, nên c1 XOR c2 = m1 XOR m2 (như two-time pad). Cách sửa: mỗi thiết bị có khoá riêng hoặc tiền tố nonce riêng (ID thiết bị) không trùng nhau.

### G.7. Chương 6

1. Chữ ký (r, s) với s = k^-1 (h + r d) mod n. Đặt u1 = h s^-1, u2 = r s^-1. Khi đó u1 G + u2 Q = (h + r d) s^-1 G = k G, vì s^-1 (h + r d) = k. Lấy hoành độ x của điểm đó mod n bằng r.
2. Hai chữ ký cùng r (cùng nonce k): s1 - s2 = k^-1 (h1 - h2), nên k = (h1 - h2) / (s1 - s2) mod n, rồi d = (s1 k - h1) / r mod n. Trên đường cong đồ chơi cấp n = 19 với d = 7, k = 3, h1 = 5, h2 = 11: (r, s1) = (10, 6), (r, s2) = (10, 8). Tính ra k = (5 - 11) / (6 - 8) = 3 và d = (6 · 3 - 5) / 10 = 7 mod 19 (đã chạy), đúng với khoá riêng ban đầu. Đây là lỗi khóa riêng bị lộ từ nonce lặp ở chương 6.
3. RSA thuần: s(m) = m^d mod N. Vì s(m1) s(m2) = (m1 m2)^d mod N = s(m1 m2), kẻ tấn công từ hai chữ ký hợp lệ tạo ngay chữ ký cho m1 m2. Ví dụ N = 61 · 53, e = 17, m1 = 42, m2 = 55: tích hai chữ ký nâng lên e khớp m1 m2 mod N (đã chạy). Cách chặn: luôn ký H(m) cùng đệm (PSS), không ký trực tiếp m.

Bài 4 và 5 là bài quy trình và thực hành, không có đáp án số.

### G.8. Chương 7

3. Bell–LaPadula chỉ cấm đọc lên (no read up) và ghi xuống (no write down), nên bảo vệ bí mật. Nhưng nó không cấm chủ thể mức thấp ghi lên đối tượng mức cao, nên một tiến trình mức thấp có thể ghi đè dữ liệu mức cao, phá toàn vẹn. Biba đảo ngược quy tắc (no read down, no write up) để bảo vệ toàn vẹn, nhưng không cấm chủ thể mức cao ghi xuống đối tượng mức thấp, nên thông tin mật có thể rò xuống mức thấp. Mỗi mô hình chỉ bảo vệ một trong hai thuộc tính.

Bài 1, 2, 4, 5 là bài thực hành/phân tích mã nên kết quả phụ thuộc máy của bạn, không có đáp án mẫu.

### G.9. Chương 8

1. Bốn pixel 150, 151, 22, 255 và chuỗi bit 1, 0, 1, 1 (LSB hiện tại lần lượt 0, 1, 0, 1).
   - LSB thay thế: đặt LSB bằng bit, cho 151, 150, 23, 255. Ba trong bốn pixel đổi.
   - LSB matching: pixel đã khớp bit giữ nguyên (255 có LSB 1 trùng bit 1 nên không đổi). Pixel lệch bit thì ±1 ngẫu nhiên: 150 -> 149 hoặc 151; 151 -> 150 hoặc 152; 22 -> 21 hoặc 23. Tổng cộng 2^3 = 8 kết quả có thể. Quy tắc biên: pixel 255 mà cần đổi thì bắt buộc -1 (254), và pixel 0 bắt buộc +1, không được tràn.
2. Với bit nhúng ngẫu nhiên, mỗi pixel bị đổi với xác suất 1/2 và độ lệch luôn là ±1 (cả hai phương pháp), nên E\[(độ lệch)^2\] = 1/2 · 1 + 1/2 · 0 = 0.5 khi nhúng đầy 1 bpp. Tỷ lệ nhúng 0.25 bpp thì MSE = 0.25 · 0.5 = 0.125, PSNR = 10 log10(255^2 / 0.125) = 57.16 dB (1 bpp: 51.14 dB).
3. Matrix embedding Hamming (7,4): ma trận kiểm tra H có cột j là biểu diễn nhị phân của j (j = 1..7). Để nhúng 3 bit m vào 7 bit x: tính hội chứng s = Hx; nếu s = m thì không đổi; nếu khác, lật đúng bit ở vị trí (s XOR m) đọc như số nhị phân. Trích ra: m = Hy. Code dưới đây đã chạy trên toàn bộ 128 · 8 = 1024 cặp (x, m): luôn trích đúng và đổi tối đa 1 bit.

```python
H = [[(j >> i) & 1 for j in range(1, 8)] for i in range(3)]

def syndrome(x):
    return [sum(H[i][j] * x[j] for j in range(7)) % 2 for i in range(3)]

def embed(x, m):
    s = syndrome(x)
    d = [a ^ b for a, b in zip(s, m)]
    pos = d[0] | (d[1] << 1) | (d[2] << 2)
    y = x[:]
    if pos:
        y[pos - 1] ^= 1
    return y

for xv in range(128):
    x = [(xv >> i) & 1 for i in range(7)]
    for mv in range(8):
        m = [(mv >> i) & 1 for i in range(3)]
        y = embed(x, m)
        assert syndrome(y) == m and sum(a != b for a, b in zip(x, y)) <= 1
```

Hiệu quả: 3 bit cho tối đa 1 thay đổi trên 7 pixel, thay vì khoảng 1.5 thay đổi kỳ vọng nếu nhúng trực tiếp, tức giảm số pixel đổi đáng kể ở cùng dung lượng.

**Bài 4.** Thí nghiệm chi-bình phương cặp. Lưu ý trung thực: tôi chỉ chạy được trên ảnh tổng hợp 256x256 (không có ảnh chụp thật trong môi trường này), nên hãy chạy lại trên ảnh thật của bạn trước khi ghi kết quả vào báo cáo. Mã thống kê (giá trị p cao là dấu hiệu các cặp giá trị (2k, 2k+1) cân bằng, nghi có nhúng):

```python
import numpy as np
from scipy.stats import chi2

def chi_pairs(img):
    h = np.bincount(img.ravel(), minlength=256).astype(float)
    ev = (h[0::2] + h[1::2]) / 2      # kỳ vọng nếu đã nhúng
    od = h[0::2]                      # số đếm quan sát của giá trị chẵn
    m = ev >= 5
    stat = ((od[m] - ev[m]) ** 2 / ev[m]).sum()
    return 1 - chi2.cdf(stat, m.sum() - 1)
```

Kết quả trên ảnh tổng hợp có độ tương phản kéo giãn (lịch sử có khoảng trống, 221 mức xám khác nhau): ảnh sạch cho p gần 0; với tỉ lệ nhúng 10%, 25%, 50% cả hai phương pháp vẫn cho p rất nhỏ; ở 100% cả hai đều đạt p = 1. Vậy trên ảnh này phép thử chỉ báo hiệu ở nhúng đầy và không phân biệt được LSB thay thế với LSB matching. Với một ảnh tổng hợp khác có nhiễu (độ lệch chuẩn 12, không kéo giãn), ảnh sạch đã cho p = 0.90 nên phép thử không phân biệt được gì. Bài học: sức mạnh của chi-bình phương cặp phụ thuộc mạnh vào lịch sử ảnh gốc, nên đánh giá độ ẩn cần thêm bộ phân tích tiên tiến hơn (ví dụ RS, SPA, hoặc steganalysis hiện đại dùng học máy) trên bộ ảnh thật.

**Bài 5.** Mã hoá ảnh tổng hợp 256x256 gồm ít khối nền khác nhau (ảnh gốc: entropy 1.749 bit/byte, tương quan pixel liền kề 0.985):

| Chế độ | Entropy | Tương quan liền kề | NPCR (%) | UACI (%) |
| --- | --- | --- | --- | --- |
| AES-ECB | 5.3816 | 0.1878 | 0.0244 | 0.0080 |
| AES-CTR | 7.9973 | 0.0053 | 0.0015 | 0.0000 |

Giải thích: ECB mã hoá từng khối 16 byte độc lập nên khối bằng nhau cho bản mã bằng nhau, hình dạng vẫn lộ dù giá trị pixel đã thay đổi. Entropy chỉ đo phân phối giá trị, không đo cấu trúc không gian; với ảnh chụp tự nhiên (gần như mọi khối khác nhau) ECB thường cho entropy rất gần 8, nhưng tôi chưa đo trên ảnh thật trong phiên này. Ảnh tổng hợp ở đây ít khối khác nhau nên entropy ECB chỉ 5.38.

Điểm rất quan trọng cho đồ án của bạn: NPCR và UACI đo bằng cách đổi một pixel của ảnh gốc rồi xem bao nhiêu pixel của ảnh mã thay đổi. Với ECB chỉ một khối 16 byte đổi (16/65536 = 0.0244%), với CTR chỉ đúng 1 byte đổi (1/65536 = 0.0015%). Cả hai đều xa mức kỳ vọng 99.61% và 33.46% của một mã ảnh "tốt", nhưng điều này không có nghĩa là AES-CTR kém: AES-CTR/GCM vẫn an toàn về mật mã, chỉ là NPCR/UACI là phép đo dành cho mã ảnh tự thiết kế có khuếch tán toàn ảnh. Nếu báo cáo của bạn dùng AES-CTR/GCM thì chỉ nên báo entropy, tương quan và giải thích rõ vì sao không dùng NPCR/UACI như tiêu chí chất lượng.

**Bài 6.** Là bài đọc, không có đáp án số.

### G.10. Chương 9

1. Trò chơi IND-CPA cho ECB: kẻ tấn công chọn m0 = A||A và m1 = A||B (A, B là hai khối 16 byte khác nhau). Nhận bản mã c = c1||c2, đoán 0 nếu c1 = c2, ngược lại đoán 1. Vì ECB tất định theo từng khối, đoán luôn đúng. Mô phỏng 1000 lần cho tỉ lệ thắng 1.0 (lợi thế 1/2 nếu định nghĩa là xác suất thắng trừ 1/2, hoặc 1 nếu định nghĩa là |2 Pr - 1|). Khi không được phép dùng truy vấn mã hoá ngẫu nhiên hóa, mọi mã tất định đều bị phá theo cách này.
2. Bộ mô phỏng cho Schnorr: cho khoá công khai y = g^x, người kiểm tra trung thực chọn thách thức c. Bộ mô phỏng (không biết x) chọn c và s ngẫu nhiên rồi đặt t = g^s · y^(-c). Bộ ba (t, c, s) thỏa g^s = t · y^c và có cùng phân phối với bộ ba thật (trong bộ ba thật, t = g^r với r ngẫu nhiên nên t đều, c ngẫu nhiên, s = r + cx đều; với c, s ngẫu nhiên độc lập thì t xác định duy nhất bởi hai biến còn lại). Đã chạy trên nhóm nhỏ cấp q = 1019 (p = 2039, g = 4): 500 bộ ba thật và 500 bộ ba mô phỏng đều qua phép kiểm tra. Vì bộ ba tạo ra không cần biết x, giao thức không lộ thông tin gì về x ngoài việc người chứng biết x.
3. Grover cho tìm khoá AES-128 cần khoảng 2^64 lần gọi mạch AES lượng tử (căn bậc hai của 2^128), AES-256 cần khoảng 2^128. Vậy về mặt đếm lần gọi, AES-128 đạt khoảng 64 bit an toàn trước Grover. Nhưng số này là cận dưới thực tế rất nhiều: Grover bất khả song song hóa hiệu quả (chạy 2^64 bước tuần tự là không khả thi), mỗi bước cần mạch sửa lỗi. Vì vậy nhiều ước tính cho rằng AES-128 vẫn khó bị phá bằng Grover; tuy nhiên AES-256 vẫn được khuyến nghị cho dữ liệu dùng lâu dài để có biên an toàn. Shor không áp dụng cho AES; Shor phá RSA, DH và ECC (xem phần 9.3, trạng thái chuẩn PQC đã tra từ trang NIST). Phần ước tính chi phí tính toán cụ thể của Grover lấy từ hiểu biết sẵn có và chưa được tra lại nguyên văn trong phiên này.
4. Paillier: mã hoá Enc(m) = g^m r^N mod N^2 với g = N + 1. Tính chất cộng: Enc(a) · Enc(b) mod N^2 giải mã thành a + b. Mở rộng có trọng số: Enc(v)^w = Enc(w · v), tích các Enc(v\_i)^(w\_i) giải mã thành tổng có trọng số, mà máy chủ không biết từng v\_i. Đã chạy với N = 1009 · 1013 (nhỏ, chỉ để thử): 1234 + 5678 giải mã đúng 6912; tổng có trọng số của 100 số ngẫu nhiên với 100 trọng số giải mã đúng (23159 trong lần chạy, bằng tổng tính trực tiếp). Lưu ý: kết quả phải nhỏ hơn N; khóa thật cần N ít nhất 2048 bit.
5. Shamir (3, 5) trên GF(p), p = 2^61 - 1: chọn đa thức bậc 2 với hệ số tự do là bí mật tại x = 0, phần i là (i, f(i)). Khôi phục bằng nội suy Lagrange tại 0. Kết quả đã chạy: cả 10 tập 3 phần đều khôi phục đúng bí mật; không tập 2 phần nào khôi phục đúng. Quan trọng hơn: với 2 phần, mọi giá trị bí mật giả định đều ứng với đúng một đa thức bậc 2 qua hai phần đó (100 giá trị thử ngẫu nhiên đều hợp lệ), nên hai phần không cho kẻ tấn công thông tin nào về bí mật: an toàn về mặt thông tin, không phụ thuộc sức mạnh tính toán.
6. Bài đọc bài báo, không có đáp án số.

### G.11. Phần chưa có đáp án

Bài tập ở các phụ lục A, C, D, E, F và các bài mở/bài đọc của các chương chưa có đáp án mẫu. Các bài lập trình kiểm bằng bộ test, còn các bài chứng minh nên nhờ Claude kiểm tra lập luận của bạn sau khi bạn đã tự làm.

## Bộ bài tập lập trình có test

Các bài tập cuối mỗi chương chủ yếu là bài tính tay và câu hỏi. Bộ này là phần lập trình đầy đủ, chạy được, có đáp án để tự chấm. Quy tắc chung: tự viết trước, không dùng thư viện mật mã cho phần lõi; sau khi qua test thì đối chiếu với thư viện (hashlib, cryptography). Mỗi bài nộp ba thứ: mã nguồn, tệp test (pytest), và ghi chú tối đa 10 dòng nêu bài này cho thấy tấn công hay sai lầm nào. Mọi bài chạy trên máy của bạn hoặc localhost.

| Mã | Chương | Đề bài | Tiêu chí đạt |
| --- | --- | --- | --- |
| L0.1 | 0 | Viết egcd, modinv, modpow, crt, is\_prime (Miller-Rabin) | Qua test L0 bên dưới; is\_prime nhận đúng số Carmichael 561 là hợp số |
| L0.2 | 0 | Mô phỏng va chạm của SHA-256 cắt còn 16, 24, 32 bit; vẽ số lần thử theo 2^(n/2) | Số lần thử trung bình (30 lần chạy) nằm trong khoảng 0,5 đến 2 lần 2^(n/2) |
| L1.1 | 2 | Mã dịch chuyển, affine và bộ phân tích tần suất; phá bằng brute force | "KHOOR ZRUOG" giải ra "HELLO WORLD"; affine (a=5, b=8) mã hóa HELLO thành RCLLA |
| L2.1 | 2 | Mở rộng mã phá Vigenère bằng Kasiski | Đoán đúng khóa độ dài 4 đến 10 trên văn bản 400 ký tự |
| L2.2 | 2 | Tấn công dùng lại khóa OTP: cho hai bản mã cùng khóa, khôi phục bản rõ bằng crib dragging | Khôi phục được ít nhất 80% ký tự của hai văn bản tiếng Anh tự chọn |
| L3.1 | 3 | Hàm gmul trên GF(2^8) | gmul(0x57, 0x13) = 0xFE; gmul(0x57, 0x02) = 0xAE |
| L3.2 | 3 | AES-128 mã hóa và giải mã một khối, tự viết key schedule | Qua hai test vector FIPS 197 bên dưới, và giải mã đảo đúng |
| L3.3 | 3 | CBC, CTR và đệm PKCS#7 trên AES của bạn | Khớp thư viện cryptography trên 1000 dữ liệu ngẫu nhiên độ dài 0 đến 100 byte |
| L3.4 | 3 | Dựng máy chủ localhost trả “padding đúng/sai” rồi viết tấn công padding oracle | Giải mã được thông điệp 3 khối mà không biết khóa, khoảng 128 truy vấn mỗi byte |
| L3.5 | 3 | CBC bit-flipping: sửa bản mã để chuỗi “;admin=true;” xuất hiện trong bản rõ | Máy chủ không có MAC chấp nhận; thêm AES-GCM thì tấn công thất bại |
| L4.1 | 4 | HMAC-SHA256 chỉ dùng hashlib.sha256 | Qua test RFC 4231 case 1 bên dưới |
| L4.2 | 4 | PBKDF2-HMAC-SHA1 tự viết | Qua hai test vector RFC 6070 bên dưới |
| L4.3 | 4 | Cây Merkle: build, proof, verify | Sửa 1 byte của 1 tệp thì verify thất bại; proof dài log2(N) |
| L4.4 | 4 | (Tùy chọn) SHA-256 viết từ đầu | Khớp hashlib trên 1000 chuỗi ngẫu nhiên độ dài 0 đến 300 byte |
| L5.1 | 5 | RSA keygen 512 bit, mã hóa, giải mã; rồi ba tấn công: gcd chung, Fermat, Håstad với e = 3 | Mã hóa rồi giải mã đúng; cả ba tấn công phá đúng khóa yếu do bạn tự tạo |
| L5.2 | 5 | Diffie-Hellman và mô phỏng MITM ba tiến trình | Mallory đọc được tin Alice gửi; thêm chữ ký thì Mallory bị phát hiện |
| L5.3 | 5 | Cộng điểm và nhân vô hướng trên y^2 = x^3 + 2x + 2 mod 17; sau đó P-256 bằng số nguyên Python; rồi X25519 | 2G = (6, 3), 19G là điểm vô cực; ECDH P-256 khớp thư viện; X25519 qua test RFC 7748 bên dưới |
| L6.1 | 6 | ECDSA trên đường cong nhỏ và khôi phục khóa từ nonce lặp | Với d = 7, k = 3, h = 5 và 11, ra (r, s) = (10, 6) và (10, 8), khôi phục được d = 7 |
| L6.2 | 6 | Máy chủ và client TLS 1.3 cục bộ bằng module ssl với CA tự tạo | In ra phiên bản TLSv1.3 và bộ mã; client từ chối kết nối nếu không tin CA |
| L7.1 | 7 | HOTP và TOTP | Qua test RFC 4226 và RFC 6238 bên dưới |
| L7.2 | 7 | Web app nhỏ: đăng nhập với hashlib.scrypt có salt, truy vấn tham số hóa, giới hạn số lần thử | Payload "admin' --" không vào được; sai 5 lần bị khóa tạm |
| L8.1 | 8 | Nhúng và trích LSB và LSB matching theo khóa, đo PSNR | Trích đúng 100% bit; PSNR khoảng 51,1 dB ở 1 bpp và khoảng 57,2 dB ở 0,25 bpp trên ảnh ngẫu nhiên |
| L8.2 | 8 | Matrix embedding Hamming (7,4): 3 bit vào 7 bit vỏ | Với cả 1024 tổ hợp (128 vỏ × 8 tin) trích đúng và sửa tối đa 1 bit |
| L8.3 | 8 | Đường ống lai: nén zlib → AES-GCM → nhúng → trích → giải mã → giải nén | Ảnh khôi phục giống hệt ảnh gốc; sửa 1 bit ảnh stego thì giải mã báo lỗi; đo PSNR có và không có nén |
| L8.4 | 8 | Hàm đo entropy, tương quan pixel kề, NPCR, UACI | Với hai ảnh ngẫu nhiên độc lập: NPCR khoảng 99,61%, UACI khoảng 33,46%, entropy gần 8 |
| L9.1 | 9 | Giao thức Schnorr và bộ mô phỏng không tiết lộ tri thức | Với p=23, q=11, g=2, x=7, r=5, c=3 ra s=4 và kiểm tra đúng |
| L9.2 | 9 | Paillier và tính tổng trên dữ liệu mã | Giải mã tích các bản mã bằng tổng bản rõ của 100 số |
| L9.3 | 9 | Chia sẻ bí mật Shamir (3, 5) trên GF(p) | Mọi tập 3 phần khôi phục đúng; mọi tập 2 phần không suy ra được bí mật |
| L9.4 | 9 | LWE 1 bit: đo tỉ lệ giải mã đúng khi nhiễu e trên {-1,0,1} rồi {-50..50} | Đúng trên 99% với nhiễu nhỏ; giải thích vì sao tỉ lệ tụt khi nhiễu lớn |

### Tệp test mẫu (pytest)

Các hằng số dưới đây đã được đối chiếu với thư viện cryptography và hashlib. Tên module (ch0, aes, ...) là gợi ý, hãy đặt theo mã của bạn.

```python
# test_vectors.py  (chạy: pytest -q)
from ch0 import modinv, modpow, crt, is_prime
from aes import aes128_encrypt_block, aes128_decrypt_block, gmul
from mac import hmac_sha256, pbkdf2_hmac_sha1
from otp import hotp, totp

def test_ch0():
    assert modinv(7, 40) == 23
    assert modpow(7, 13, 11) == 2
    assert crt([2, 3, 2], [3, 5, 7]) == 23
    assert not is_prime(561) and is_prime(2**127 - 1)

def test_gf():
    assert gmul(0x57, 0x13) == 0xFE and gmul(0x57, 0x02) == 0xAE

def test_aes_fips197():
    k = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    p = bytes.fromhex("00112233445566778899aabbccddeeff")
    c = bytes.fromhex("69c4e0d86a7b0430d8cdb78070b4c55a")      # Phụ lục C.1
    assert aes128_encrypt_block(k, p) == c and aes128_decrypt_block(k, c) == p
    k = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
    p = bytes.fromhex("3243f6a8885a308d313198a2e0370734")
    c = bytes.fromhex("3925841d02dc09fbdc118597196a0b32")      # Phụ lục B
    assert aes128_encrypt_block(k, p) == c

def test_hmac_rfc4231_case1():
    t = hmac_sha256(b"\x0b" * 20, b"Hi There")
    assert t.hex() == "b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7"

def test_pbkdf2_rfc6070():
    assert pbkdf2_hmac_sha1(b"password", b"salt", 1, 20).hex() == "0c60c80f961f0e71f3a9b524af6012062fe037a6"
    assert pbkdf2_hmac_sha1(b"password", b"salt", 2, 20).hex() == "ea6c014dc72d6f8ccd1ed92ace1d41f0d8de8957"

def test_hotp_rfc():
    K = b"12345678901234567890"
    assert hotp(K, 0) == "755224" and hotp(K, 1) == "287082"
    assert totp(K, 59, digits=8) == "94287082"

def test_x25519_rfc7748():
    from x25519 import x25519
    a = bytes.fromhex("77076d0a7318a57d3c16c17251b26645df4c2f87ebc0992ab177fba51db92c2a")
    B = bytes.fromhex("de9edb7d7b7dc1b4d35b61c2ece435373f8343c85b78674dadfc7e146f882b4f")
    assert x25519(a, B).hex() == "4a5d9d5ba4ce2de1728e3bf480350f25e07e21c947d19e3376f09b3c1e161742"
```

Ba nhóm bài nên làm kỹ nhất vì đây là nơi mã thực tế hay sai: L3.4 (padding oracle), L6.1 (nonce lặp) và L8.3 (đường ống lai gắn với đề tài của bạn).

Giới hạn: tệp test trên mới được kiểm phần hằng số (đúng với thư viện), chưa chạy với bài làm nào vì chưa có mã của bạn; các ngưỡng định lượng như “khoảng 0,5 đến 2 lần”, “80% ký tự”, “99%” là mức tôi đặt để tự kiểm tra, không phải chuẩn.

## Lịch học 24 tuần, dự án tổng hợp và tiêu chí “thành thạo”

Hết 24 tuần (khoảng 8–10 giờ mỗi tuần) bạn sẽ có nền tảng vững, đủ để đọc được paper và bắt đầu nghiên cứu. Thành thạo thực sự còn cần thêm khoảng 1–2 năm đọc paper, làm dự án và được phản biện; không có lộ trình nào rút gọn được điều đó. Nếu đang học CT204 song song, hãy nén tuần 1–5 cho khớp tiến độ trên lớp, nhưng đừng bỏ bước tự cài đặt.

| Tuần | Nội dung | Thực hành | Sản phẩm nộp |
| --- | --- | --- | --- |
| 1 | Chương 0: đồng dư, Euclid mở rộng, Euler, Fermat | Bài tập chương 0 (1, 2, 4) | egcd, modinv, modpow, có test |
| 2 | Chương 0: nhóm, phần tử sinh, CRT | Bài tập chương 0 (3), CRT | Hàm tìm phần tử sinh, crt() |
| 3 | Chương 0: xác suất, entropy, độ phức tạp | Bài tập 0 (5); mô phỏng nghịch lý ngày sinh | Đồ thị xác suất va chạm theo kích thước hash |
| 4 | Chương 1: CIA, mô hình đe dọa, Saltzer-Schroeder | Bài tập chương 1 | Sơ đồ luồng dữ liệu + bảng STRIDE |
| 5 | Chương 2: mã cổ điển, Shannon, OTP | Phá Vigenère; Cryptopals set 1 | Mã phá Vigenère + chứng minh OTP |
| 6 | Chương 3: Feistel, DES, GF(2^8) | Feistel 8 bit, nhân GF(2^8) | Hàm gmul + test vector |
| 7 | Chương 3: AES | Cài AES-128 từ đầu | AES khớp FIPS 197 |
| 8 | Chương 3: chế độ, padding oracle | Cryptopals set 2–3 | Máy chủ CBC + tấn công padding oracle ở localhost |
| 9 | Chương 4: hàm băm, MD, length extension | HMAC tự viết, va chạm ngày sinh | HMAC khớp thư viện |
| 10 | Chương 4: MAC, băm mật khẩu, cây Merkle | Đo PBKDF2/bcrypt/Argon2; cây Merkle | Báo cáo tham số băm mật khẩu + Merkle |
| 11 | Chương 5: Diffie-Hellman, RSA | RSA từ đầu và Miller-Rabin | RSA 512 bit chạy đúng |
| 12 | Chương 5: tấn công RSA, đệm OAEP/PSS | CryptoHack (RSA); Fermat, gcd chung | 3 tấn công RSA chạy được |
| 13 | Chương 5: ECC, ECDH | Cài cộng điểm, nhân vô hướng | ECDH trên đường cong nhỏ → P-256 dùng thư viện |
| 14 | Chương 6: chữ ký, ECDSA, lỗi nonce | Bài tập chương 6 (1–3) | ECDSA nhỏ + khôi phục khóa từ nonce lặp |
| 15 | Chương 6: PKI, TLS 1.3 | Wireshark, openssl s\_client, tự tạo CA | Báo cáo một lần bắt tay TLS 1.3 |
| 16 | Chương 7: xác thực, TOTP, kiểm soát truy cập | Thêm TOTP vào web app | App có đăng nhập + TOTP |
| 17 | Chương 7: lỗi bộ nhớ, web, mạng | DVWA/Juice Shop; OverTheWire Narnia | Nhật ký khai thác và bản vá cho 3 lỗi web |
| 18 | Chương 8: LSB, LSB matching, PSNR | Nhúng/trích, đo PSNR theo tỉ lệ nhúng | Thí nghiệm trên ít nhất 100 ảnh thật |
| 19 | Chương 8: mã hóa ảnh, đo NPCR/UACI, RDH | AES-CTR cho ảnh, đo bộ chỉ số | Báo cáo so sánh ECB/CTR và khung lai |
| 20 | Chương 9: an toàn chứng minh được, IND-CPA/CCA | Bài tập chương 9 (1) | Một chứng minh quy dẫn viết tay |
| 21 | Chương 9: hậu lượng tử, LWE | LWE nhỏ, ML-KEM bằng thư viện | So sánh kích thước khóa/chữ ký RSA, ECC, ML-KEM |
| 22 | Chương 9: ZKP, mã hóa đồng cấu, Shamir | Schnorr, Paillier, Shamir | 3 giao thức nhỏ có test |
| 23 | Chương 9: kênh kề, đọc paper | Đọc 3 paper theo ba lượt | 3 bản tóm tắt 1 trang |
| 24 | Tổng hợp | Hoàn thiện dự án tổng hợp | Đề cương nghiên cứu 4–6 trang |

### Ba dự án tổng hợp (chọn ít nhất hai)

1. Thư viện mật mã mini: AES-128, SHA-256, HMAC, RSA/ECDSA tự cài, mọi hàm đều có test vector NIST/RFC; ghi rõ phần nào không chạy thời gian hằng.
2. Ứng dụng nhắn tin an toàn nhỏ: trao đổi khóa X25519 tạm thời kèm chữ ký Ed25519, dẫn xuất khóa bằng HKDF, mã hóa AES-GCM hoặc ChaCha20-Poly1305, chống replay bằng bộ đếm; viết mô hình đe dọa STRIDE cho nó.
3. Dự án nghiên cứu mini về giấu tin: so sánh LSB thay thế, LSB matching và một phương pháp thích nghi trên ít nhất 200 ảnh thật, đo PSNR, SSIM, thống kê cặp và sai số của một bộ phân lớp phát hiện; báo cáo theo mẫu bài báo.

### Tiêu chí “thành thạo” để tự kiểm tra

- Giải thích: trình bày được, không nhìn tài liệu, vì sao RSA đúng, vì sao AES-GCM lặp nonce thảm họa, vì sao ECDSA cần nonce bí mật.
- Cài đặt: viết được AES, SHA-256, RSA, ECDSA, Diffie-Hellman từ đầu và khớp test vector.
- Tấn công: tự thực hiện được padding oracle, nonce reuse, phân tích RSA yếu, tấn công thống kê lên LSB.
- Đánh giá: đọc một đề xuất bảo mật và chỉ ra mô hình kẻ tấn công, khẳng định bị thiếu bằng chứng, và điểm yếu.
- Nghiên cứu: đặt được giả thuyết đo được, thiết kế thí nghiệm đối chứng, viết được báo cáo có thể tái hiện.

### Cách học cùng Claude

- Mỗi tuần gửi bài làm (lời giải, mã nguồn, kết quả đo) để được chấm và chỉ lỗi, kể cả lỗi trong chứng minh.
- Yêu cầu giảng lại bằng ví dụ số khác khi chưa hiểu, hoặc ra thêm đề ở đúng mức bạn đang yếu.
- Khi đọc paper, dán đoạn khó hiểu để phân tích phương pháp; với bài đầy đủ, hãy tự đọc trước rồi thảo luận.

Ghi chú về độ tin cậy: các đoạn code Python và ví dụ số trong tài liệu đã được chạy kiểm tra (Python 3, thư viện cryptography 50.0.1); mã phá Vigenère đã thử trên văn bản tiếng Anh độ dài 250 ký tự trở lên. Chưa kiểm tra: hàm chi\_pairs trên ảnh chụp thật (cần bạn tự thí nghiệm) và các lệnh openssl, Wireshark. Danh sách tài liệu, hội nghị, tham số băm mật khẩu lấy từ hiểu biết sẵn có (chưa tra lại); riêng trạng thái chuẩn PQC được tra trực tiếp từ trang NIST. Các phụ lục A, B, C, D (phần DDT/LAT và tấn công một vòng), E (ví dụ CBC-MAC), F và G: code và số liệu đều đã chạy, đối chiếu với vector chuẩn (FIPS 197, RFC 8439, RFC 5869) hoặc thư viện. Chưa kiểm tra bằng máy: các con số về DES/AES ở D.1 và D.3, các hằng số trong E.3, và các phát biểu về Dual\_EC\_DRBG ở F.1 (viết từ kiến thức sẵn có). Các chứng minh ở phụ lục E chỉ ở mức phác thảo. Đáp án chương 8 (mục G.9, bài 4 và 5) đo trên ảnh tổng hợp, chưa chạy trên ảnh chụp thật; ước tính chi phí Grover ở mục G.10 bài 3 là kiến thức sẵn có.

### Nguồn

- [NIST: PQC Standardization Process](https://csrc.nist.gov/projects/post-quantum-cryptography/pqc-standardization), tra cứu ngày 04/12/2026.
