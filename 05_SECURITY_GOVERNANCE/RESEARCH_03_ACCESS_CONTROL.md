# 🛂 RESEARCH 03 — KIỂM SOÁT TRUY CẬP: ACCESS CONTROL (RBAC, ABAC, ROW/COLUMN-LEVEL SECURITY)

> **Task:** 5.3 | **Module:** 5 — Security & Data Governance (Task cuối của lộ trình!)  
> **Ngày bắt đầu:** 2026-11-22  
> **Trạng thái:** ✅ Hoàn thành (9.0/10)  

---

## 🎯 Mục tiêu đầu ra (Learning Outcomes)
1. **Phân biệt AuthN vs AuthZ:** `Authentication` (Xác thực — bạn là ai?) khác hoàn toàn `Authorization` (Phân quyền — bạn được làm gì?).
2. **Nắm 3 mô hình phân quyền:** `DAC` (chủ sở hữu tự cấp), `RBAC` (theo vai trò), `ABAC` (theo thuộc tính ngữ cảnh) — khi nào dùng cái nào.
3. **Row-Level Security (RLS) & Column-Level Security (CLS):** Cán bộ tỉnh Hà Giang chạy `SELECT *` chỉ thấy dân Hà Giang; Analyst không thấy cột `so_cccd`.
4. **Nguyên tắc PoLP & Cạm bẫy production:** Quyền t
hừa (`Privilege Creep`), tài khoản dùng chung, `GRANT ALL`, quên thu hồi quyền khi nhân sự nghỉ việc, và RLS bị bypass bởi superuser/view sai cách.
5. **Audit & Lineage:** Ghi lại ai đã xem gì (`Audit Log`) để truy vết khi có sự cố.

---

## 🔗 Kết nối kiến thức cũ

```
Module 0 — Task 2 (Permissions & PoLP):
  chmod 711/700 chính là Access Control ở tầng file hệ điều hành.
  → Hôm nay nâng cấp lên tầng Database / Data Lake / Warehouse.

Task 5.1 & 5.2:
  Encryption không chặn được người có tài khoản hợp lệ.
  Dynamic Masking không chặn được Inference Attack (WHERE so_cccd LIKE '%1234' rồi đếm).
  → Access Control là lớp khiên quyết định AI được hỏi câu gì, thấy hàng/cột nào.
```

---

## 📖 Từ Điển Thuật Ngữ Cốt Lõi (Key Terminology & IPA Pronunciation)

| Thuật ngữ Tiếng Anh | Phiên âm IPA / Loại từ | Nghĩa đen đời thường (Bẻ khóa) | Nghĩa kỹ thuật chuyên ngành cần nhớ |
|---|---|---|---|
| **Authentication (AuthN)** | /ɔːˌθen.tɪˈkeɪ.ʃən/ (n) | Xác thực (Chứng minh mình là ai) | Kiểm tra danh tính: mật khẩu, MFA, SSO, chứng chỉ. Trả lời "Bạn là ai?". |
| **Authorization (AuthZ)** | /ˌɔː.θər.aɪˈzeɪ.ʃən/ (n) | Phân quyền (Được làm gì) | Sau khi biết bạn là ai, quyết định bạn được đọc/ghi/xóa tài nguyên nào. |
| **Principle of Least Privilege (PoLP)** | /ˈprɪn.sə.pəl əv liːst ˈprɪv.əl.ɪdʒ/ (n) | Nguyên tắc quyền tối thiểu | Chỉ cấp đúng quyền tối thiểu cần để làm việc, không hơn. (Đã học Module 0). |
| **RBAC (Role-Based Access Control)** | /ˌɑːr.biː.eɪˈsiː/ (n) | Phân quyền theo vai trò | Gán quyền cho **Role** (analyst, engineer), rồi gán người vào Role. Đơn giản, dễ audit, nhưng cứng nhắc (dễ "bùng nổ số Role"). |
| **ABAC (Attribute-Based Access Control)** | /ˌeɪ.biː.eɪˈsiː/ (n) | Phân quyền theo thuộc tính | Quyết định dựa trên thuộc tính: người dùng (tỉnh, phòng ban), tài nguyên (độ nhạy), ngữ cảnh (giờ, IP). Linh hoạt, phức tạp hơn. |
| **Row-Level Security (RLS)** | /rəʊ ˈlev.əl sɪˈkjʊə.rə.ti/ (n) | Bảo mật cấp hàng | Cùng 1 câu `SELECT *`, mỗi người chỉ thấy các hàng mình được phép (vd: chỉ dân tỉnh mình). |
| **Column-Level Security (CLS)** | /ˈkɒl.əm ˈlev.əl sɪˈkjʊə.rə.ti/ (n) | Bảo mật cấp cột | Chặn hoặc che hẳn một số cột nhạy cảm (`so_cccd`, `luong`) với người không đủ quyền. |
| **Privilege Creep** | /ˈprɪv.əl.ɪdʒ kriːp/ (n) | Quyền "bò" dần lên | Nhân sự chuyển phòng ban nhưng giữ quyền cũ → tích tụ quyền thừa theo thời gian. |
| **Audit Log** | /ˈɔː.dɪt lɒɡ/ (n) | Nhật ký kiểm toán | Bản ghi bất biến: ai, lúc nào, truy cập dữ liệu gì, từ đâu. Dùng để truy vết sự cố. |
| **Service Account** | /ˈsɜː.vɪs əˈkaʊnt/ (n) | Tài khoản dịch vụ (cho máy) | Danh tính dành cho ứng dụng/pipeline (Airflow, Spark), tách biệt với tài khoản người. |

---

## 🧠 Framework 5 Tầng — Access Control

### Tầng 1 — WHAT
> *(Viết bằng lời của BẠN: Phân biệt Authentication và Authorization; và giải thích RBAC khác ABAC thế nào bằng một ví dụ đời thường.)*

```
[Bài làm của học viên + hiệu đính từ Mentor]:
- **Authentication vs Authorization:**
  - *Học viên:* Authentication là ai được phép truy cập vào hệ thống; Authorization là người đó có quyền gì trong hệ thống (xem, sửa, xóa...).
  - *Mentor hiệu đính:* Tách rạch ròi: **AuthN** = chứng minh bạn đúng là người bạn nói ("Bạn là ai?", qua mật khẩu, MFA, chứng chỉ); **AuthZ** = biết bạn là ai rồi mới xét bạn được làm gì. Luôn chạy **AuthN trước, AuthZ sau**.
- **RBAC vs ABAC:**
  - *Học viên:* RBAC là phân quyền theo vai trò (`admin`, `analyst`, `engineer`, `scientist`...); ABAC là phân quyền theo thuộc tính (vd: theo tỉnh, theo giới tính — dữ liệu Hà Nội chỉ xem được dữ liệu Hà Nội).
  - *Mentor bổ sung:* "Xem dữ liệu của chính mình" (`user.id = row.owner_id`) cũng thuộc **ABAC**; còn "Analyst chỉ xem dữ liệu đã ẩn định danh" là **RBAC + CLS/Masking**. Thực tế kết hợp cả hai: RBAC quyết định vào bảng nào, ABAC/RLS quyết định thấy hàng nào.
```

---

### Tầng 2 — HOW (Cơ chế & triển khai)

#### 1. Ba mô hình phân quyền

| Mô hình | Cách quyết định | Ví dụ | Điểm mạnh | Điểm yếu |
|---|---|---|---|---|
| **DAC** | Chủ sở hữu tự cấp quyền | `chmod`, `GRANT` thủ công | Đơn giản | Lộn xộn, khó kiểm soát khi quy mô lớn |
| **RBAC** | Theo Role | `analyst_role` được `SELECT` bảng Gold | Dễ audit, dễ quản trị | "Bùng nổ Role" khi quy tắc phức tạp |
| **ABAC** | Theo thuộc tính (user + data + context) | "Cán bộ có `tinh = HaGiang` chỉ xem hàng `tinh = HaGiang`, trong giờ hành chính" | Linh hoạt, chi tiết | Phức tạp, khó debug |

#### 2. Minh họa SQL (PostgreSQL)

```sql
-- RBAC: gán quyền cho Role, rồi gán người vào Role
CREATE ROLE analyst_role;
GRANT SELECT ON gold_thong_ke TO analyst_role;
GRANT analyst_role TO nguyen_van_a;

-- Column-Level Security: Analyst KHÔNG được thấy cột so_cccd
REVOKE ALL ON silver_nhan_khau FROM analyst_role;
GRANT SELECT (ho_ten, tinh_thanh, nam_sinh) ON silver_nhan_khau TO analyst_role;

-- Row-Level Security: cán bộ tỉnh chỉ thấy dân tỉnh mình
ALTER TABLE silver_nhan_khau ENABLE ROW LEVEL SECURITY;
CREATE POLICY chi_xem_tinh_minh ON silver_nhan_khau
    FOR SELECT
    USING (tinh_thanh = current_setting('app.tinh_cua_toi'));
```

#### 3. Phân quyền trong Data Platform hiện đại
```
Data Lake (S3/HDFS):  IAM Policy / Ranger / ACL theo thư mục (Bronze chỉ cho Engineer, Gold cho Analyst)
Warehouse (SQL):      RBAC + RLS + CLS + Dynamic Masking
Orchestration:        Service Account riêng cho từng pipeline (Airflow không dùng tài khoản cá nhân)
Secrets:              Key / mật khẩu cất trong KMS / Vault, không hardcode (Task 5.1)
Audit:                Mọi truy cập ghi vào Audit Log bất biến
```

---

### Tầng 3 — WHY
> *(Tại sao đã có Encryption và Masking mà vẫn cần Access Control?)*

```
[Bài làm của học viên + bổ sung từ Mentor]:
1. **Chặn Inference Attack trên Dynamic Masking:**
   - Masking chỉ che kết quả hiển thị, còn `WHERE` lọc trực tiếp trên **dữ liệu gốc**. Vì vậy kẻ dò có thể neo theo `id`/`ho_ten` + `COUNT(*)` và `LIKE` (tối đa ~120 câu, hoặc ~40 câu tìm kiếm nhị phân) để khôi phục trọn 12 số CCCD.
   - **Giải pháp Access Control:** Thu hồi quyền chạy SQL tự do trên bảng gốc; chỉ cho đi qua **API cố định, giao diện form hoặc View cố định** (bắt nhập đủ thông tin mới trả 1 hồ sơ), kết hợp Rate Limiting và Audit Log.
2. **Chống Role Explosion (63 tỉnh / 700 huyện):**
   - RBAC thuần cần ~63 Role cho 63 tỉnh, ~700 Role nếu xuống cấp huyện (và hàng chục nghìn nếu xuống xã + phòng ban).
   - Cần phân cấp theo **danh mục địa giới hành chính thống nhất dùng chung** giữa các hệ thống (ví dụ 3 cấp Tỉnh–Huyện–Xã — nền tảng Master Data Management). Nhờ đó **ABAC + RLS** chỉ cần **1 Policy duy nhất** so khớp mã địa bàn của người dùng với mã địa bàn trên dòng dữ liệu.
```

---

### Tầng 4 — FAILURE & CẠM BẪY PRODUCTION
> *(Những thảm họa thực tế)*

```
[Bài làm của học viên + bổ sung từ Mentor]:
1. **Privilege Creep & Quy trình điều chuyển/nghỉ việc:**
   - Khi chuyển tỉnh (vd: Hà Giang → Cao Bằng), phải **thu hồi toàn bộ quyền cũ** của người dùng trước, rồi qua đơn vị mới phụ trách đến đâu mới phân quyền mới tương ứng đến đó để tránh lộ lọt thông tin liên tỉnh.
   - Quy trình chuẩn: Khi có điều chuyển/nghỉ việc phải gắn liền bàn giao công việc và thu hồi toàn bộ tài khoản công việc liên quan (chữ ký số, tài khoản truy cập...), kết hợp **Access Review** định kỳ.
2. **GRANT ALL & Tài khoản dùng chung (`admin_chung`):**
   - Dùng chung tài khoản (kể cả cho người và Airflow) khiến **Audit Log mất khả năng quy trách nhiệm (`Accountability`)** — không thể xác định ai đã tải trộm dữ liệu lúc 2 giờ sáng.
   - Nếu lộ mật khẩu hoặc 1 người nghỉ việc, **Blast Radius** rất lớn (đổi mật khẩu làm sập cả pipeline). Giải pháp: Mỗi người 1 tài khoản cá nhân; pipeline dùng **`Service Account`** riêng theo PoLP.
3. **RLS bị xuyên thủng bởi OWNER / Superuser:**
   - Cấp tài khoản `OWNER` hoặc `SUPERUSER` cho người dùng cuối vi phạm nguyên tắc **PoLP (Module 0.2)**. Trong PostgreSQL, `OWNER` và `SUPERUSER` mặc định được **bỏ qua (bypass) RLS**, nên mọi Policy RLS đều trở nên vô tác dụng.
```

---

### Tầng 5 — TRADE-OFF (Đánh đổi)

```
[Bài làm của học viên + bổ sung từ Mentor]:
1. **RBAC vs ABAC:** RBAC đơn giản, dễ kiểm toán cho vai trò cố định (Engineer, Analyst); ABAC/RLS bắt buộc khi phân cấp theo địa bàn (63 tỉnh/700 huyện/10,000 xã) hoặc ngữ cảnh (giờ hành chính, IP nội bộ) dù cấu hình và debug phức tạp hơn.
2. **Bảo mật chặt vs Năng suất (Shadow IT):**
   - Khi quy trình xin quyền quá rườm rà (nhiều cấp duyệt, chờ nhiều ngày), nhân viên sẽ tìm cách lách luật để làm được việc: **mượn tài khoản người khác**, hoặc **chép dữ liệu ra ngoài phạm vi kiểm soát** (Excel, Power BI local, Google Sheets, máy cá nhân) — khiến Encryption, Masking, RLS và Audit Log đều mất tác dụng.
   - *Cân bằng:* Mở sẵn vùng Self-Service trên tầng Gold đã Masking/Pseudonymization + cấp quyền **Just-In-Time (JIT Access)** tạm thời, tự động thu hồi khi hết hạn.
```

---

## 🛠️ TÌNH HUỐNG THỰC CHIẾN — Thiết Kế Phân Quyền Cho Trung Tâm Dữ Liệu Quốc Gia

**Bối cảnh:** Lakehouse Bronze → Silver → Gold, bảng `silver_nhan_khau` có 100 triệu dòng (cột: `so_cccd`, `ho_ten`, `ngay_sinh`, `tinh_thanh`, `thu_nhap`). 4 nhóm người dùng:
- **Data Engineer (5 người):** Xây pipeline, cần đọc/ghi Bronze và Silver.
- **Cán bộ tỉnh (63 tỉnh, ~2,000 người):** Chỉ được xem dân thuộc tỉnh mình; không cần thấy `thu_nhap`.
- **Data Analyst trung ương (30 người):** Xem toàn quốc nhưng chỉ ở tầng Gold, không thấy `so_cccd`/`ho_ten`.
- **Pipeline Airflow (máy):** Tự động chạy hằng đêm.

**Nhiệm vụ của bạn:**
1. Với mỗi nhóm, chọn cơ chế (RBAC / RLS / CLS / Service Account) và nêu **quyền tối thiểu** (PoLP) cần cấp.
2. Chọn mô hình cho nhóm "Cán bộ tỉnh" (RBAC thuần hay ABAC/RLS) và giải thích vì sao.
3. Một cán bộ tỉnh Hà Giang chuyển sang làm ở tỉnh Cao Bằng. Quy trình xử lý quyền của người này là gì để tránh `Privilege Creep`? Và bạn ghi `Audit Log` những gì để phát hiện việc ai đó tải bất thường toàn bộ dữ liệu?

---

*Tài liệu nghiên cứu Task 5.3 — Data Engineering Mastery*  
*Bắt đầu phiên học: 2026-11-22*
