# 🕵️ RESEARCH 02 — BẢO VỆ QUYỀN RIÊNG TƯ: DATA PRIVACY (MASKING, HASHING & ANONYMIZATION)

> **Task:** 5.2 | **Module:** 5 — Security & Data Governance  
> **Ngày bắt đầu:** 2026-11-16  
> **Trạng thái:** ✅ Hoàn thành (9/10)  

---

## 🎯 Mục tiêu đầu ra (Learning Outcomes)
Sau khi hoàn thành bài nghiên cứu này, bạn làm chủ các năng lực cốt lõi:
1. **Nhận diện dữ liệu nhạy cảm (PII — Personally Identifiable Information):** Phân loại được đâu là Định danh trực tiếp (`Direct Identifier`: CCCD, SĐT) và Định danh gián tiếp (`Quasi-Identifier`: Ngày sinh + Mã bưu điện + Giới tính — thứ có thể kết hợp lại để lộ danh tính tới 87% dân số!).
2. **Phân biệt 4 vũ khí làm mờ/ẩn danh dữ liệu:**
   - **Data Masking (Static vs Dynamic):** Che dấu một phần (`001095******`) trên giao diện hoặc tạo bản sao giả cho môi trường Dev/Test.
   - **Pseudonymization (Giả danh hóa — Tokenization / Hashing):** Thay CCCD thật bằng mã giả cố định để **vẫn `JOIN` được các bảng với nhau** mà không lộ số CCCD thật.
   - **Anonymization (Ẩn danh hóa hoàn toàn — Aggregation / K-Anonymity):** Xóa bỏ hoàn toàn khả năng truy ngược lại cá nhân (không thể đảo ngược).
3. **Cạm bẫy Băm dữ liệu (Unsalted Hashing & Rainbow Table Attack):** Hiểu tại sao băm thuần túy `SHA-256(so_cccd)` là **MỘT THẢM HỌA BẢO MẬT** vì tập số CCCD 12 chữ số quá nhỏ, hacker chỉ mất vài phút chạy Vét cạn (Brute-force / Rainbow Table) là dịch ngược ra toàn bộ CCCD thật! Bắt buộc phải dùng **Salt / HMAC (Cryptographic Salt / Pepper)**.

---

## 🔗 Kết nối kiến thức cũ

```
Task 5.1 (Encryption At-Rest & In-Transit):
  Bạn đã khóa két sắt (At-Rest) và bọc thép xe chở tiền (In-Transit).
  Nhưng khi Data Analyst hoặc Kỹ sư Test (QA) có tài khoản hợp lệ chạy câu lệnh:
    SELECT so_cccd, ho_ten, benh_an, luong FROM gold_nhan_khau;
  → Database tự động giải mã và phơi bày toàn bộ đời tư của 100 triệu công dân!
  → Làm sao để Data Analyst VẪN THỐNG KÊ, VẪN JOIN ĐƯỢC BẢNG mà không nhìn thấy số CCCD thật?
  → Chào mừng đến với Task 5.2: Data Privacy!
```

---

## 📖 Từ Điển Thuật Ngữ Cốt Lõi (Key Terminology & IPA Pronunciation)

| Thuật ngữ Tiếng Anh | Phiên âm IPA / Loại từ | Nghĩa đen đời thường (Bẻ khóa) | Nghĩa kỹ thuật chuyên ngành cần nhớ |
|---|---|---|---|
| **PII (Personally Identifiable Information)** | /ˌpiː.aɪˈaɪ/ (n) | Thông tin định danh cá nhân | Bất kỳ dữ liệu nào có thể dùng để xác định danh tính một con người cụ thể (CCCD, SĐT, Email, Khuôn mặt, Vân tay). |
| **Quasi-Identifier** | /ˈkweɪ.zaɪ aɪˈden.tɪ.faɪ.ər/ (n) | Định danh chuẩn / Định danh gián tiếp | Những cột tưởng như vô hại (Ngày sinh, Giới tính, Xã/Phường, Nghề nghiệp) nhưng khi **kết hợp lại** sẽ chỉ đích danh 1 người duy nhất! |
| **Data Masking** | /ˈdeɪ.tə ˈmɑː.skɪŋ/ (n) | Đeo mặt nạ cho dữ liệu | Kỹ thuật che giấu một phần hoặc toàn bộ dữ liệu gốc (vd: `"0912***889"`, `"Nguyen Van *"`). |
| **Dynamic Data Masking (DDM)** | /daɪˈnæm.ɪk ˈdeɪ.tə ˈmɑː.skɪŋ/ (n) | Đeo mặt nạ động (ngay lúc truy vấn) | Dữ liệu gốc trong đĩa vẫn còn nguyên, nhưng khi người không đủ quyền chạy `SELECT`, Database tự động biến thành `******` ngay trên kết quả trả về. |
| **Static Data Masking (SDM)** | /ˈstæt.ɪk ˈdeɪ.tə ˈmɑː.skɪŋ/ (n) | Đeo mặt nạ tĩnh (ghi đè vĩnh viễn) | Tạo ra một bản copy của Database rồi xóa/thay thế vĩnh viễn dữ liệu thật bằng dữ liệu giả để đem sang môi trường **Dev / Test** cho lập trình viên test code. |
| **Pseudonymization** | /ˌsjuː.də.nɪ.maɪˈzeɪ.ʃən/ (n) | Giả danh hóa (Đặt bút danh) | Thay thế định danh thật (`"001095001234"`) bằng một mã giả nhất quán (`"TOKEN_9981"` hoặc mã Hash) sao cho **vẫn liên kết (`JOIN`) được các bản ghi của cùng 1 người** giữa các bảng, nhưng không biết người đó là ai nếu không có bảng tra cứu gốc. |
| **Anonymization** | /əˌnɒn.ɪ.maɪˈzeɪ.ʃən/ (n) | Ẩn danh hóa tuyệt đối (Vô danh) | Xóa bỏ hoặc làm nhòe dữ liệu đến mức **không một ai (kể cả chủ hệ thống)** có thể khôi phục hay truy ngược lại cá nhân gốc (vd: đổi ngày sinh `15/05/1995` thành nhóm tuổi `30-35`). |
| **Cryptographic Hash Function** | /ˌkrɪp.təˈɡræf.ɪk hæʃ ˈfʌŋk.ʃən/ (n) | Hàm băm mật mã (Máy xay thịt 1 chiều) | Thuật toán biến dữ liệu đầu vào thành một chuỗi cố định (vd: SHA-256). Chỉ đi **1 chiều** (không có chìa khóa để giải mã ngược), cùng 1 đầu vào luôn ra cùng 1 đầu ra. |
| **Rainbow Table** | /ˈreɪn.bəʊ ˈteɪ.bəl/ (n) | Bảng cầu vồng (Từ điển tra ngược mã băm) | Bảng tra cứu khổng lồ do hacker tính toán sẵn các cặp `(Giá trị gốc -> Mã Hash)` để dò ngược ra mật khẩu hoặc số CCCD chỉ trong vài giây. |
| **Salt (Cryptographic Salt)** | /sɔːlt/ (n) | Muối (rắc thêm vào trước khi xay) | Một chuỗi ký tự bí mật/ngẫu nhiên được trộn thêm vào số CCCD trước khi đem băm (`SHA256(cccd + SECRET_SALT)`), làm vô hiệu hóa hoàn toàn bảng Rainbow Table của hacker. |
| **K-Anonymity** | /keɪ əˌnɒn.ɪˈmɪt.i/ (n) | Độ ẩn danh bậc K | Tiêu chuẩn bảo mật đảm bảo mỗi cá nhân trong bảng dữ liệu công khai đều **lẫn vào ít nhất $K-1$ người khác** có cùng thuộc tính Quasi-Identifier (không thể chỉ đích danh 1 người). |

---

## 🧠 Framework 5 Tầng — Data Privacy (Masking, Hashing & Anonymization)

### Tầng 1 — WHAT
> *(Viết định nghĩa bằng lời của BẠN — phân biệt 3 khái niệm hay bị nhầm lẫn nhất: **Encryption** (Mã hóa 2 chiều - Task 5.1), **Hashing** (Băm 1 chiều), và **Data Masking** (Che mặt nạ))*

```
[Bài làm của học viên]:
- Encryption (Mã hóa): có chìa khóa để giải mã ngược lại dữ liệu gốc (mã hóa đối xứng dùng 1 khóa; bất đối xứng dùng cặp khóa).
- Hashing (Băm): là 1 chiều, cùng 1 đầu vào luôn cho cùng 1 đầu ra, không thể giải mã ngược về lại giá trị gốc. (Hiện nay có thể "giải" nhờ thư viện tra cứu mã băm — bản chất là tấn công Rainbow Table / Brute-force chứ không phải giải mã toán học.)
- Data Masking (Đeo mặt nạ): biến chuỗi thông tin thành không còn đầy đủ, giúp không lộ ID thật, nhìn vào không thể phán đoán hay giải mã được.
```

---

### Tầng 2 — HOW (Cơ chế kỹ thuật & Các phương pháp triển khai trong Pipeline)

#### 1. Bảng so sánh 4 kỹ thuật Bảo vệ Quyền riêng tư trong Data Pipeline

| Kỹ thuật | Ví dụ biến đổi (Gốc: `001095001234`) | Có khôi phục lại số gốc được không? | Có dùng để `JOIN` 2 bảng với nhau được không? | Dùng ở đâu trong thực tế? |
|---|---|---|---|---|
| **1. Dynamic Masking** | `"001095******"` | Có (bản gốc trong DB vẫn nguyên, chỉ che lúc `SELECT`) | ❌ Không (nếu chỉ nhìn thấy `******`) | Giao diện CSKH, BI Dashboard cho nhân viên thường. |
| **2. Static Masking** | `"001095999999"` (Số giả ngẫu nhiên) | ❌ Không (đã ghi đè mất số gốc ở bản copy) | ❌ Không | Tạo dữ liệu giả cho môi trường **Dev / Staging / Test**. |
| **3. Salted Hashing / Tokenization (Pseudonymization)** | `"a9f3e28b1c..."` (SHA-256 + Secret Salt) | ❌ Không giải mã bằng toán học được (trừ khi có bảng Vault tra ngược Token) | ✅ **CÓ!** (Vì cùng 1 số CCCD + cùng 1 Salt luôn ra cùng 1 chuỗi Hash) | Tầng **Silver / Gold** cho Data Analyst / Data Scientist nối bảng (`JOIN` bảng Dân số với bảng Thuế). |
| **4. Generalization / Aggregation (Anonymization)** | Xóa CCCD, đổi Năm sinh `1995` $\rightarrow$ `"Nhóm 30-40 tuổi"` | ❌ Tuyệt đối không thể | ❌ Không | Dữ liệu xuất bản công khai cho báo chí, nghiên cứu y tế cộng đồng. |

#### 2. Minh họa SQL / PySpark thực tế
```sql
-- 1. Dynamic Masking (Che 6 số cuối CCCD cho nhân viên phân tích):
SELECT 
    CONCAT(LEFT(so_cccd, 6), '******') AS cccd_masked,
    ho_ten
FROM silver_nhan_khau;

-- 2. Salted Hashing (Băm kèm khóa bí mật để làm khóa JOIN ẩn danh ở tầng Silver/Gold):
-- Tuyệt đối KHÔNG dùng SHA2(so_cccd, 256) trần trụi!
-- Phải nối thêm Secret Salt (Pepper) lấy từ KMS/Vault:
SELECT 
    SHA2(CONCAT(so_cccd, '{{ env_var("SECRET_PEPPER_KEY") }}'), 256) AS citizen_pseudo_id,
    nam_sinh,
    tinh_thanh
FROM bronze_nhan_khau;
```

---

### Tầng 3 — WHY
> *(Tại sao Data Analyst không cần biết số CCCD thật mà vẫn phân tích được dữ liệu?)*

```
[Bài làm của học viên]:
1. Cấu trúc CCCD: 6 số đầu thể hiện mã tỉnh, giới tính và năm sinh, nên có thể có hàng chục nghìn người trùng 6 số đầu. Che 6 số cuối thì chỉ lọc được cả nhóm (nam sinh 1995 tại Hà Nội) chứ không còn định danh từng người.
   → Bổ sung sau phản biện của Mentor: SQL ghép mọi cặp dòng có khóa bằng nhau nên xảy ra Many-to-Many Join Explosion: 50,000 × 50,000 = 2.5 tỷ dòng → Spark OOM; đồng thời dữ liệu sai (SUM(chi_phi) bị nhân khống 50,000 lần, bệnh án gán nhầm cho người khác). Muốn thống kê theo nhóm thì GROUP BY từng bảng trước; muốn phân tích cấp cá nhân thì phải dùng khóa duy nhất.
2. Pseudonymization (SHA-256 + Salt): mỗi giá trị cho ra 1 mã băm duy nhất và 1 chiều; thêm Salt giúp chống bị dịch ngược (Rainbow Table) mà vẫn giữ được tính duy nhất của giá trị → JOIN 1-1 chính xác.
   → Lưu ý của Mentor: muốn JOIN giữa nhiều bảng phải dùng CHUNG một khóa bí mật (HMAC / Pepper cất trong KMS), không dùng salt ngẫu nhiên riêng từng dòng.
```

---

### Tầng 4 — FAILURE & CẠM BẪY PRODUCTION
> *(Hai vụ lộ dữ liệu chấn động lịch sử vì ngây thơ khi ẩn danh hóa)*

```
[Bài làm của học viên + kiến thức bổ sung từ Mentor]:
1. Băm không bỏ muối (Unsalted Hashing):
   - Hàm băm không giải mã ngược được về mặt toán học, nhưng không gian đầu vào quá nhỏ (khoảng 100 triệu số điện thoại, 12 chữ số CCCD) nên kẻ tấn công vét cạn (Brute-force) băm thử toàn bộ rồi lập bảng tra ngược (Rainbow Table) — chỉ mất vài phút. Chính học viên đã nhận ra: "hiện tại có thể giải được nhờ thư viện giải mã hàm băm".
   - Rắc Secret Salt / Pepper (khóa bí mật cất trong KMS) khiến kẻ tấn công không thể tạo bảng tra sẵn vì không biết khóa.
2. Quasi-Identifier & Linkage Attack (vụ Thống đốc Massachusetts):
   - Dù xóa Tên/CCCD, tổ hợp Ngày sinh + Giới tính + Phường cư trú gần như là duy nhất (nghiên cứu: định danh ~87% dân số). Nhà báo đem bảng "ẩn danh" JOIN với dữ liệu công khai (Wikipedia, danh sách cử tri) → khớp 1-1 → lộ bệnh án.
   - Cách khắc phục — K-Anonymity bằng Generalization: ngày sinh → khoảng tuổi (70–79), phường → quận/thành phố, sao cho mỗi dòng lẫn vào ít nhất K-1 người giống hệt. Học viên đề xuất "làm nhòe năm sinh"; cần làm nhòe CẢ TỔ HỢP Quasi-Identifier (tuổi + giới tính + địa phương), không chỉ một cột.
   - Điểm yếu còn lại: Homogeneity Attack (cả K người trong nhóm cùng 1 bệnh vẫn lộ bệnh) → cần L-Diversity / Differential Privacy.
```

---

### Tầng 5 — TRADE-OFF (Đánh đổi khi chọn phương pháp bảo vệ dữ liệu)

```
[Bài làm của học viên + bổ sung từ Mentor]:
1. Dev / Test phải dùng Static Data Masking: để tránh việc hacker chiếm quyền quản trị database (môi trường Dev bảo mật lỏng, nhiều người có quyền admin) làm lộ giá trị gốc. Ghi đè dữ liệu giả vĩnh viễn thì dữ liệu thật không hề tồn tại trên đĩa Dev; nếu chỉ bật Dynamic Masking thì dữ liệu thật vẫn nằm trên đĩa và lộ qua tài khoản admin hoặc file backup.
2. Production dùng Dynamic Masking: ứng dụng lõi vẫn cần dữ liệu thật để vận hành, che theo quyền ngay lúc truy vấn, không tốn gấp đôi dung lượng lưu bản copy.
   → Lưu ý: Dynamic Masking không chặn được Inference Attack (vd: WHERE so_cccd LIKE '%1234' rồi đếm) → phải kết hợp Access Control (Task 5.3).
```

---

## 🛠️ TÌNH HUỐNG THỰC CHIẾN — Thiết Kế Kiến Trúc Privacy Cho Medallion (Bronze -> Silver -> Gold)

**Bối cảnh:**
Bạn là Kiến trúc sư trưởng thiết kế kho dữ liệu Lakehouse (Bronze $\rightarrow$ Silver $\rightarrow$ Gold) cho Trung tâm Dữ liệu Quốc gia. Có 3 nhóm người dùng cần truy cập dữ liệu nhân khẩu và thu nhập:
- **Nhóm 1 — Nhân viên Tổng đài CSKH:** Cần tra cứu hồ sơ công dân trên phần mềm để hỗ trợ. Họ chỉ được phép xác nhận **4 số cuối** của CCCD và **3 số cuối** của Số điện thoại.
- **Nhóm 2 — Kỹ sư AI / Data Analyst nội bộ:** Cần nối (`JOIN`) bảng `nhan_khau` với bảng `thue_thu_nhap` và bảng `vay_ngan_hang` theo từng cá nhân để huấn luyện mô hình chấm điểm tín dụng, nhưng **tuyệt đối không được biết cá nhân đó là ai ngoài đời thật**.
- **Nhóm 3 — Tổng cục Thống kê (Xuất báo cáo công khai lên cổng thông tin Chính phủ):** Cần công bố bảng dữ liệu mức thu nhập theo độ tuổi và tỉnh thành cho toàn dân tải về nghiên cứu.

**Nhiệm vụ của bạn:**
Hãy chọn đúng vũ khí (`Dynamic Masking`, `Salted Hashing / Pseudonymization`, hay `Anonymization / K-Anonymity`) cho từng nhóm và giải thích cách biến đổi cột `so_cccd`, `ngay_sinh` ở từng trường hợp!

**Bài giải của học viên:**
1. **Nhóm 1 — Tổng đài CSKH → Dynamic Masking:** Nhân viên chỉ là người làm, không có quyền xem đầy đủ thông tin khách hàng, nhưng cần dữ liệu để đối chiếu xác thực. Đeo mặt nạ động ngay lúc truy vấn (`********1234`); khi gọi điện, khách hàng đọc các ký tự cuối của ID và tên để xác thực sơ bộ.
2. **Nhóm 2 — Kỹ sư AI / Analyst → Salted Hashing / Pseudonymization:** Có quyền dùng dữ liệu cho phân tích và huấn luyện mô hình; dùng Pseudonymization để JOIN các bảng không gây OOM/sập hệ thống. Dữ liệu giữ tính duy nhất, dùng được để đối sánh, phân tích, mô hình hóa, đồng thời vẫn ẩn danh tính thật.
3. **Nhóm 3 — Dữ liệu công khai → Anonymization / K-Anonymity:** Không thể truy ngược về cá nhân gốc; ví dụ tuổi cho theo khoảng, số căn cước phân loại theo tỉnh hoặc nhóm tuổi.
   - *Mentor siết lại:* ở dữ liệu công khai nên bỏ hẳn cột CCCD, chỉ giữ `nhóm tuổi + tỉnh + thu nhập theo khoảng`; K-Anonymity giảm rủi ro chứ không loại bỏ tuyệt đối (cần thêm L-Diversity / Differential Privacy).

---

*Tài liệu nghiên cứu Task 5.2 — Data Engineering Mastery*  
*Bắt đầu phiên học: 2026-11-16*
