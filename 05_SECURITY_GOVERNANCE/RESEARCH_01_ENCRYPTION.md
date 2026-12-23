# 🔐 RESEARCH 01 — MÃ HÓA DỮ LIỆU: ENCRYPTION AT-REST & IN-TRANSIT

> **Task:** 5.1 | **Module:** 5 — Security & Data Governance  
> **Ngày bắt đầu:** 2026-11-15  
> **Trạng thái:** ✅ Hoàn thành (9.5/10)  

---

## 🎯 Mục tiêu đầu ra (Learning Outcomes)
Sau khi hoàn thành bài nghiên cứu này, bạn làm chủ các năng lực cốt lõi:
1. **Phân biệt 2 trạng thái bảo vệ dữ liệu:** Nắm vững sự khác biệt và điểm mù giữa **Encryption In-Transit** (Mã hóa khi dữ liệu đang bay trên đường truyền mạng) và **Encryption At-Rest** (Mã hóa khi dữ liệu đang nằm im trên ổ cứng S3/HDFS/Database).
2. **Mã hóa Đối xứng (Symmetric — AES) vs Bất đối xứng (Asymmetric — RSA/TLS):** Hiểu tại sao người ta dùng Bất đối xứng để trao đổi chìa khóa qua mạng, nhưng bắt buộc phải dùng Đối xứng để mã hóa file Parquet 100 GB.
3. **Envelope Encryption (Mã hóa Phong bì) & KMS:** Hiểu kiến trúc chuẩn Cloud (AWS KMS / HashiCorp Vault) dùng `Master Key (KEK)` để khóa `Data Key (DEK)`, giúp đổi chìa khóa định kỳ (Key Rotation) mà không cần mã hóa lại 50 TB dữ liệu.
4. **Cạm bẫy Production:** Nhận diện thảm họa mất chìa khóa (Crypto-shredding ngoài ý muốn), lộ chìa khóa trong Git, và đánh đổi hiệu năng CPU khi bật mã hóa cấp độ cột (Column-level Encryption) khiến Database mất khả năng dùng B-Tree Index cho tìm kiếm khoảng (`RANGE SCAN`).

---

## 🔗 Kết nối kiến thức cũ

```
Module 0 — Task 5 (Networking & SSH Tunneling):
  Bạn đã học cách bọc đường truyền rsync qua cổng SSH để chống nghe lén (MITM).
  → Đó chính là một dạng của Encryption In-Transit! Hôm nay ta mở rộng sang TLS/SSL cho Kafka, Spark và Database.

Module 1 (B-Tree Index) & Module 2 (HDFS / S3 Parquet):
  Dữ liệu dân số 100 triệu người nằm trong các block 128MB trên DataNode.
  → Nếu kẻ gian đột nhập phòng server rút trộm ổ cứng vật lý, hoặc hacker tải trộm file Parquet trên S3,
    làm sao để thứ chúng nhìn thấy chỉ là một đống ký tự vô nghĩa? → Encryption At-Rest!
```

---

## 📖 Từ Điển Thuật Ngữ Cốt Lõi (Key Terminology & IPA Pronunciation)

| Thuật ngữ Tiếng Anh | Phiên âm IPA / Loại từ | Nghĩa đen đời thường (Bẻ khóa) | Nghĩa kỹ thuật chuyên ngành cần nhớ |
|---|---|---|---|
| **Plaintext** | /ˈpleɪn.tekst/ (n) | Văn bản thuần / Chữ trần trụi | Dữ liệu gốc chưa mã hóa, ai nhìn vào cũng đọc được (vd: `"001095001234"`). |
| **Ciphertext** | /ˈsaɪ.fə.tekst/ (n) | Văn bản mật mã | Dữ liệu sau khi đã bị khóa bằng thuật toán mã hóa, nhìn như chuỗi rác vô nghĩa (vd: `"x9#kL!8a..."`). |
| **Encryption In-Transit** | /ɪnˈkrɪp.ʃən ɪn ˈtræn.zɪt/ (n) | Mã hóa trên đường vận chuyển | Bảo vệ dữ liệu khi đang di chuyển qua dây cáp mạng/Wifi (dùng TLS/HTTPS/SSH) chống nghe lén (MITM). |
| **Encryption At-Rest** | /ɪnˈkrɪp.ʃən æt rest/ (n) | Mã hóa khi đang nằm nghỉ | Bảo vệ dữ liệu khi nằm tĩnh trên ổ cứng (SSD/HDD, S3, HDFS, file Backup) chống trộm ổ cứng hoặc đọc trộm file. |
| **Symmetric Encryption** | /sɪˈmet.rɪk ɪnˈkrɪp.ʃən/ (n) | Mã hóa đối xứng | Dùng **cùng 1 chìa khóa** để khóa (Encrypt) và mở khóa (Decrypt). Tốc độ cực nhanh (vd: AES-256). |
| **Asymmetric Encryption** | /ˌeɪ.sɪˈmet.rɪk ɪnˈkrɪp.ʃən/ (n) | Mã hóa bất đối xứng | Dùng **1 cặp 2 khóa**: Khi mã hóa bảo mật, dùng `Public Key` của người nhận để mã hóa và `Private Key` để giải mã. Ngược lại, trong **Chữ ký số (Digital Signature)**, dùng `Private Key` để ký và `Public Key` để xác thực (vd: RSA, ECC). |
| **TLS (Transport Layer Security)** | /ˌtiː.elˈes/ (n) | Bảo mật tầng giao vận (nâng cấp của SSL) | Giao thức chuẩn bảo vệ dữ liệu `In-Transit` (kết hợp cả Asymmetric lúc bắt tay/xác thực chứng chỉ số và Symmetric lúc truyền dữ liệu). |
| **KMS (Key Management Service)** | /kiː ˈmæn.ɪdʒ.mənt ˈsɜː.vɪs/ (n) | Dịch vụ quản lý chìa khóa | Hệ thống két sắt chuyên dụng (như AWS KMS, HashiCorp Vault) chuyên cất giữ, xoay vòng và cấp phát khóa mã hóa, tách biệt hoàn toàn khỏi nơi lưu dữ liệu. |
| **Envelope Encryption** | /ˈen.və.ləʊp ɪnˈkrɪp.ʃən/ (n) | Mã hóa phong bì (Khóa lồng khóa) | Mô hình khóa lồng khóa: Dùng **DEK (Data Encryption Key)** để mã hóa dữ liệu, và dùng **KEK (Key Encryption Key / Master Key)** để mã hóa DEK. |
| **Key Rotation** | /kiː rəʊˈteɪ.ʃən/ (n) | Xoay vòng / Đổi khóa | Quy trình thay khóa mới theo chu kỳ phụ thuộc vào chính sách bảo mật (Security Policy), mức độ rủi ro và khả năng quản lý các phiên bản khóa cũ (Key Versioning). |
| **TDE (Transparent Data Encryption)** | /trænsˈpær.ənt ˈdeɪ.tə ɪnˈkrɪp.ʃən/ (n) | Mã hóa dữ liệu trong suốt | Cơ chế Database/HDFS tự động mã hóa khi ghi xuống đĩa và tự giải mã khi đọc lên RAM; ứng dụng/SQL bên trên không cần sửa code. |

---

## 🧠 Framework 5 Tầng — Encryption (At-rest & In-transit)

### Tầng 1 — WHAT
> *(Viết định nghĩa bằng lời của BẠN — phân biệt ngắn gọn Encryption In-Transit và Encryption At-Rest giống như tiền đang trên xe chở tiền vs tiền nằm trong két sắt ngân hàng)*

```
[Bài làm của học viên]:
- Encryption In-Transit: Là mã hóa khi dữ liệu đang di chuyển trên đường truyền mạng (giống như bọc thép đường hầm/xe chở tiền), tránh kẻ tấn công đọc trộm dữ liệu bằng thủ đoạn nghe lén (MITM) trên đường truyền.
- Encryption At-Rest: Là mã hóa dữ liệu khi đang nằm tĩnh trong kho lưu trữ/ổ cứng (giống như khóa cửa ngôi nhà chứa đồ), tránh việc kẻ tấn công dù có hack lấy được file hay rút trộm ổ cứng vật lý thì dữ liệu bên trong cũng đã bị mã hóa thành chuỗi vô nghĩa, không thể đọc được.
```

---

### Tầng 2 — HOW (Cơ chế hoạt động & Kiến trúc kỹ thuật)

#### 1. Sự kết hợp hoàn hảo: Asymmetric (RSA) + Symmetric (AES-256)
- **Symmetric (Đối xứng — AES-256):** Dùng chung 1 chìa khóa. Tốc độ **nhanh gấp ~1,000 lần** Asymmetric, dùng để mã hóa các file dữ liệu lớn (Parquet 100 GB). Điểm yếu: Làm sao gửi cái chìa khóa đó qua mạng cho người nhận mà không bị hacker chặn đường cướp mất?
- **Asymmetric (Bất đối xứng — RSA):** Dùng 2 chìa (`Public Key` để khóa, `Private Key` để mở). Rất chậm nhưng giải quyết được bài toán gửi chìa khóa qua mạng!
- **Cách TLS (In-Transit) hoạt động thực tế:**
  1. Lúc bắt tay (Handshake): Dùng **Asymmetric (RSA)** để trao đổi an toàn một chiếc chìa khóa đối xứng tạm thời (`Session Key`).
  2. Lúc truyền dữ liệu thật (Kafka/Spark streaming hàng GB): Dùng chiếc chìa khóa **Symmetric (AES)** vừa trao đổi để mã hóa dữ liệu với tốc độ ánh sáng!

#### 2. Kiến trúc Envelope Encryption (Mã hóa Phong bì — Chuẩn AWS S3 / HDFS KMS)
```
Làm sao mã hóa file Parquet 100 GB trên S3 mà KHÔNG phải gửi cả 100 GB qua mạng vào két sắt KMS?

Bước 1: S3 xin két sắt KMS sinh ra 1 chìa khóa con gọi là DEK (Data Encryption Key).
Bước 2: KMS trả về cho S3:
        - Bản gốc `Plaintext DEK` (nằm trên RAM)
        - Bản đã bị khóa `Encrypted DEK` (đã bị khóa bởi chìa khóa mẹ `Master Key - KEK` nằm chết trong KMS).
Bước 3: S3 dùng `Plaintext DEK` mã hóa 100 GB dữ liệu ngay tại chỗ bằng AES-256 → rồi XÓA NGAY `Plaintext DEK` khỏi RAM!
Bước 4: S3 đính kèm cái phong bì `Encrypted DEK` (chỉ nặng vài byte) nằm cạnh file 100 GB đã mã hóa.

👉 Khi cần đọc file: S3 gửi cái phong bì `Encrypted DEK` (vài byte) sang KMS nhờ mở khóa → lấy lại `Plaintext DEK` trên RAM → giải mã file 100 GB!
```

---

### Tầng 3 — WHY
> *(Tại sao phải cần CẢ HAI: In-Transit lẫn At-Rest, và tại sao phải dùng Envelope Encryption?)*

```
[Bài làm của học viên]:
1. Tại sao phải bật cả At-Rest lẫn In-Transit:
   - Mã hóa ổ cứng (At-Rest / TDE) giống như khóa cửa nhà, chứ bản thân đồ đạc khi đem ra sử dụng không còn khóa nữa. Khi Database đọc dữ liệu lên RAM để truyền đi, dữ liệu đã được mở khóa thành chữ rõ (Plaintext). Lúc này nếu di chuyển đồ qua đường hầm (dây mạng) mà đường hầm không mã hóa (không bật In-Transit / TLS) thì kẻ nghe lén sẽ nhìn thấy rõ toàn bộ dữ liệu khi di chuyển qua hầm.
   - Ngược lại, nếu chỉ bật In-Transit mà không bật At-Rest thì kẻ tấn công đột nhập kho lưu trữ/ổ cứng sẽ lấy được dữ liệu gốc.

2. Tại sao phải dùng Envelope Encryption (DEK + KEK trong KMS):
   - Khóa mẹ KEK nằm cố định trong phần cứng bảo mật chuyên dụng HSM của KMS (có cơ chế tự hủy vật lý, kiểm soát quyền truy cập IAM/Audit log và nút bấm hủy diệt từ xa Crypto-shredding) và không bao giờ rời khỏi KMS.
   - Nếu dùng thẳng KEK để mã hóa 100 GB dữ liệu thì phải truyền cả 100 GB qua mạng sang KMS gây nghẽn băng thông. Nhờ sinh khóa con DEK mã hóa dữ liệu ngay tại chỗ bằng AES-256, ta chỉ cần gửi đúng 32 bytes của DEK sang nhờ KMS khóa lại.
   - Khi đến chu kỳ đổi khóa (Key Rotation), ta không cần giải mã và mã hóa lại 50 TB dữ liệu lịch sử mà chỉ cần mở khóa và khóa lại các phong bì DEK (32 bytes) chỉ tốn vài giây.
```

---

### Tầng 4 — FAILURE & CẠM BẪY PRODUCTION
> *(Những thảm họa thực tế khi triển khai Mã hóa)*

```
[Bài làm của học viên]:
1. Lộ chìa khóa / Đánh cắp tài khoản hợp lệ (Compromised Credentials):
   Thuật toán AES-256 không thể bị bẻ khóa bằng toán học, nhưng các vụ hack mất dữ liệu lớn vẫn xảy ra vì lập trình viên để lộ khóa hoặc hacker chiếm được tài khoản SQL/API Key hợp lệ của ứng dụng. Khi có tài khoản hợp lệ, hệ thống KMS và Database tưởng là chủ nhà nên tự động giải mã dâng dữ liệu chữ rõ (Plaintext) cho kẻ tấn công.
2. Thảm họa "Tự hủy dữ liệu" (Accidental Crypto-shredding):
   Nếu xóa vĩnh viễn Master Key (KEK) trong KMS mà không có bản sao lưu, toàn bộ 50 TB dữ liệu đang khóa bằng DEK sẽ biến thành rác vĩnh viễn, không một siêu máy tính nào cứu lại được.
3. Ảo tưởng về TDE (Transparent Data Encryption):
   TDE và TLS không ngăn cản được nhân viên phân tích dữ liệu nội bộ hoặc hacker đã lấy được tài khoản SQL của ứng dụng, vì lúc đó dữ liệu đã được lấy ra khỏi cửa nhà (TDE tự động giải mã lên RAM khi chạy lệnh SELECT) và người có tài khoản hợp lệ có toàn quyền xem Database có gì.
```

---

### Tầng 5 — TRADE-OFF (Đánh đổi giữa Bảo mật và Hiệu năng truy vấn SQL)

```
[Bài làm của học viên]:
Khi áp dụng Column-level Encryption (mã hóa cấp độ cột ngay từ ứng dụng trước khi lưu vào DB):
1. Mất hoàn toàn khả năng dùng B-Tree Index cho tìm kiếm khoảng (BETWEEN, >, <):
   Vì dữ liệu sau khi mã hóa đã biến thành các chuỗi ký tự ngẫu nhiên vô nghĩa, mất toàn bộ thứ tự lớn/nhỏ ban đầu. (Nếu nó vẫn giữ nguyên thứ tự sắp xếp thì chẳng khác nào tự phơi bày quy luật giải mã).
2. Sụp đổ hiệu năng khi lọc khoảng:
   Muốn thực hiện câu lệnh tìm kiếm khoảng hay tính toán, hệ thống buộc phải tải toàn bộ bảng (Full Table Scan - 100 triệu dòng) lên CPU để giải mã toàn bộ ra chữ rõ rồi mới lọc và tính toán được, gây quá tải CPU nghiêm trọng.
```

---

## 🛠️ TÌNH HUỐNG THỰC CHIẾN — Kiểm Toán Bảo Mật Đường Ống Dữ Liệu Quốc Gia

**Bối cảnh:**
Dữ liệu CCCD đi qua hành trình 3 chặng:
- **Chặng 1:** Từ máy tính cán bộ xã gửi qua mạng Internet về Kafka trung ương.
- **Chặng 2:** Nằm lưu trữ lâu dài dưới dạng các file Parquet trên ổ đĩa S3 / HDFS.
- **Chặng 3:** Một chuyên viên phân tích dữ liệu (Data Analyst) được cấp tài khoản chạy câu lệnh `SELECT * FROM silver_nhan_khau` để làm báo cáo.

**Bài giải của học viên:**
1. **Chặng 1 (Trên đường truyền mạng):** Dùng **Encryption In-Transit** (bọc đường truyền mạng từ xã lên trung ương bằng giao thức **TLS/SSL** hoặc **SSH Tunneling**).
2. **Chặng 2 (Lưu trữ dưới đĩa):** Dùng **Encryption At-Rest** mã hóa dữ liệu nằm im dưới đĩa theo mô hình **Envelope Encryption**: Dùng thuật toán đối xứng **AES-256** với khóa con **DEK** để mã hóa nhanh file Parquet 100 GB và lưu bản `Encrypted DEK` cùng dữ liệu; dùng máy chủ **KMS** sinh và giữ khóa mẹ **KEK** để mã hóa `DEK`.
3. **Chặng 3 (Chuyên viên phân tích chạy SELECT):** Mã hóa ổ cứng (At-Rest) không che được vì khi chạy `SELECT`, dữ liệu đã được giải mã. Cần dùng kỹ thuật **Data Masking / Anonymization / Hashing (Task 5.2)** — làm mờ một phần thành dấu `*` (vd: `001095******`) hoặc băm một chiều để chuyên viên không suy luận ra được con số CCCD chính xác.

---

*Tài liệu nghiên cứu Task 5.1 — Data Engineering Mastery*  
*Bắt đầu phiên học: 2026-11-15*
