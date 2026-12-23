# 🧱 RESEARCH 03 — TRANSFORM DỮ LIỆU VỚI DBT (DATA BUILD TOOL)

> **Task:** 4.3 | **Module:** 4 — Orchestration & Data Quality  
> **Ngày bắt đầu:** 2026-11-11 | **Hoàn thành:** 2026-11-14  
> **Trạng thái:** ✅ Hoàn thành (9.2/10)  

---

## 🎯 Mục tiêu đầu ra (Learning Outcomes)
Sau khi hoàn thành bài nghiên cứu này, bạn làm chủ các năng lực cốt lõi:
1. **Triết lý ELT vs ETL & Chữ "T" trong dbt:** Hiểu tại sao dbt chỉ làm đúng một việc là **Transform (Chữ T)** ngay bên trong Data Warehouse / Lakehouse bằng câu lệnh `SELECT` SQL thuần túy.
2. **Hàm `ref()` & Tự động xây dựng Lineage DAG:** Không bao giờ viết cứng tên bảng (`FROM silver.nhan_khau`), mà dùng `{{ ref('stg_nhan_khau') }}` để dbt tự biết bảng nào phải chạy trước, bảng nào chạy sau.
3. **4 Chiến lược Materialization:** Phân biệt rạch ròi khi nào cấu hình model là `view`, `table`, `incremental` (chỉ nạp phần mới), và `ephemeral` (CTE ẩn).
4. **dbt Tests & Documentation:** Viết kiểm tra chất lượng dữ liệu (`unique`, `not_null`, `accepted_values`, `relationships`) chỉ bằng vài dòng YAML cực kỳ gọn nhẹ.
5. **Jinja & Macros:** Dùng vòng lặp `for`, câu điều kiện `if` ngay trong SQL để không phải copy-paste code lặp đi lặp lại (nguyên lý DRY — Don't Repeat Yourself).

---

## 🔗 Kết nối kiến thức cũ

```
Module 1 (SQL & SCD Type 2) + Module 2 (Delta Lake):
  Trước đây, để tạo bảng Gold từ bảng Silver, bạn phải tự viết lệnh:
  `CREATE TABLE gold_danso AS SELECT ...` hoặc `MERGE INTO ...` dài hàng trăm dòng.
  → Với dbt: Bạn CHỈ CẦN VIẾT CÂU LỆNH `SELECT ...`!
    Việc tạo bảng (`CREATE TABLE`), tạo View, hay gộp dữ liệu (`MERGE INTO`)
    dbt sẽ TỰ ĐỘNG dịch và chạy giúp bạn!

Module 4 — Task 4.1 (Airflow) & Task 4.2 (Great Expectations):
  - Airflow là "Nhạc trưởng" gọi lệnh `dbt run` lúc 2h sáng.
  - Great Expectations kiểm tra dữ liệu phức tạp bằng Python ở cửa ngõ;
    còn dbt có sẵn `dbt test` để kiểm tra nhanh `unique`, `not_null` ngay trong SQL!
```

---

## 📖 Từ Điển Thuật Ngữ Cốt Lõi (Key Terminology & IPA Pronunciation)

| Thuật ngữ Tiếng Anh | Phiên âm IPA / Loại từ | Nghĩa đen đời thường (Bẻ khóa) | Nghĩa kỹ thuật chuyên ngành cần nhớ |
|---|---|---|---|
| **dbt (Data Build Tool)** | /ˌdiː.biːˈtiː/ (n) | Công cụ xây dựng dữ liệu | Công cụ biến các file chứa câu lệnh `SELECT` SQL thành các bảng/view hoàn chỉnh trong Data Warehouse/Lakehouse. |
| **Model** | /ˈmɒd.əl/ (n) | Mô hình / Khuôn mẫu | Trong dbt, 1 Model đơn giản là **1 file `.sql`** chứa duy nhất **1 câu lệnh `SELECT`**, đại diện cho 1 bảng hoặc view. |
| **Materialization** | /məˌtɪə.ri.ə.laɪˈzeɪ.ʃən/ (n) | Sự hiện thực hóa / Vật chất hóa | Cách dbt lưu kết quả của câu `SELECT` xuống Database: lưu thành bảng thật (`table`), bảng ảo (`view`), hay bảng cộng dồn (`incremental`). |
| **Incremental Model** | /ˌɪŋ.krəˈmen.təl ˈmɒd.əl/ (n) | Mô hình tăng trưởng cộng dồn | Thay vì xóa đi xây lại toàn bộ bảng 50 TB mỗi đêm, chỉ `INSERT/MERGE` những dòng dữ liệu mới phát sinh từ lần chạy trước. |
| **Ephemeral** | /ɪˈfem.ər.əl/ (adj) | Phù du / Sớm nở tối tàn | Loại model không tạo ra bảng hay view nào trong DB; dbt chỉ nhúng nó như một đoạn `WITH (CTE)` vào trong model khác. |
| **Lineage** | /ˈlɪn.i.ɪdʒ/ (n) | Gia phả / Dòng dõi huyết thống | Sơ đồ cho biết bảng báo cáo này lấy dữ liệu gốc từ những bảng nào, trải qua các bước biến đổi nào. |
| **Jinja** | /ˈdʒɪn.dʒə/ (n) | Ngôn ngữ khuôn mẫu Jinja | Cú pháp `{{ ... }}` và `{% ... %}` giúp nhúng biến số, hàm, vòng lặp `for`, điều kiện `if` của Python vào trong file SQL. |
| **Macro** | /ˈmæk.rəʊ/ (n) | Lệnh gộp / Hàm tái sử dụng | Một hàm viết bằng Jinja + SQL dùng chung cho nhiều bảng (giống như `def function()` trong Python). |
| **Seed** | /siːd/ (n) | Hạt giống | File `.csv` tĩnh kích thước nhỏ (vd: danh sách mã 63 tỉnh thành) đặt trong project dbt để đẩy thẳng lên thành bảng trong DB. |
| **Source** | /sɔːs/ (n) | Nguồn cội | Bảng dữ liệu thô (Bronze) đã có sẵn trong Database (do Kafka/Spark/Debezium đổ vào), được khai báo bằng hàm `{{ source() }}`. |
| **Snapshot** | /ˈsnæp.ʃɒt/ (n) | Ảnh chụp nhanh | Tính năng của dbt tự động biến một bảng thông thường thành bảng lịch sử **SCD Type 2** (tự thêm `dbt_valid_from`, `dbt_valid_to`). |
| **Idempotent** | /ˌaɪ.demˈpəʊ.tənt/ (adj) | Tính bất biến kết quả khi chạy lại | Khi chạy `dbt run` 10 lần liên tiếp, dbt tự động `DROP` bảng cũ / `CREATE OR REPLACE` bảng mới nên không bao giờ bị nhân đôi dữ liệu. |

---

## 🧠 Framework 5 Tầng — dbt (Data Build Tool)

### Tầng 1 — WHAT
> *(Viết định nghĩa bằng lời của BẠN — 1 câu, không dùng thuật ngữ rườm rà)*

```
[Câu trả lời của học viên]:
Trong quy trình E - L - T (Extract - Load - Transform), dbt chỉ phụ trách chữ T (Transform),
không làm nhiệm vụ E và L. Bản chất dbt không trực tiếp tính toán dữ liệu mà chỉ lưu trữ/biên dịch
các dòng code SQL (không tốn bộ nhớ xử lý nặng) để đẩy xuống cho nền tảng Database/Data Warehouse
kết nối bên dưới tự tính toán bằng năng lực của SQL.
```

---

### Tầng 2 — HOW (Cơ chế hoạt động & Cú pháp kỹ thuật)

#### 1. Sự kỳ diệu của dbt: Bạn viết `SELECT`, dbt tự dịch ra `CREATE TABLE`!
Giả sử bạn tạo một file tên là `models/gold_dan_so_tinh.sql`:
```sql
-- Cấu hình Materialization: Lưu thành bảng vật lý (table)
{{ config(materialized='table') }}

SELECT
    ma_tinh,
    COUNT(so_cccd) AS tong_dan_so,
    AVG(tuoi) AS tuoi_trung_binh
FROM {{ ref('silver_nhan_khau') }}   -- ← Dùng ref() thay vì gõ tên bảng cứng!
WHERE trang_thai = 'Còn sống'
GROUP BY ma_tinh
```
Khi bạn gõ lệnh `dbt run`, dbt sẽ tự động biên dịch (compile) file trên thành lệnh chạy trên Spark/Delta Lake hoặc PostgreSQL:
```sql
CREATE OR REPLACE TABLE gold.gold_dan_so_tinh AS (
    SELECT
        ma_tinh,
        COUNT(so_cccd) AS tong_dan_so,
        AVG(tuoi) AS tuoi_trung_binh
    FROM silver.silver_nhan_khau
    WHERE trang_thai = 'Còn sống'
    GROUP BY ma_tinh
);
```

#### 2. Incremental Model — Giải pháp cho bảng 50 TB (Chỉ xử lý dòng mới!)
```sql
{{ config(
    materialized='incremental',
    unique_key='ma_giao_dich'   -- Nếu trùng mã giao dịch thì UPDATE (MERGE), mới thì INSERT
) }}

SELECT *
FROM {{ source('kafka_bronze', 'raw_giao_dich') }}

{% if is_incremental() %}
  -- Lần chạy thứ 2 trở đi: CHỈ lấy dữ liệu mới hơn thời điểm lớn nhất trong bảng hiện tại!
  WHERE ngay_giao_dich > (SELECT MAX(ngay_giao_dich) FROM {{ this }})
{% endif %}
```

#### 3. Kiểm tra chất lượng dữ liệu bằng `schema.yml` (`dbt test`)
```yaml
version: 2

models:
  - name: silver_nhan_khau
    description: "Bảng nhân khẩu đã làm sạch ở tầng Silver"
    columns:
      - name: so_cccd
        tests:
          - not_null     # Không được NULL
          - unique       # Không được trùng lặp
      - name: gioi_tinh
        tests:
          - accepted_values:
              values: ['Nam', 'Nữ']
```

---

### Tầng 3 — WHY
> *(Tại sao cả thế giới Data Engineering phát cuồng vì dbt thay vì viết các file `.sql` truyền thống?)*

```
[Câu trả lời của học viên & Đúc kết]:
1. Tại sao phải dùng `{{ ref('silver_nhan_khau') }}` thay vì gõ thẳng tên bảng cứng?
   - Lợi ích 1 (Đa môi trường): Linh hoạt, tự động cập nhật tên Schema/Database (Dev vs Prod)
     mà không phải chỉnh sửa code thủ công.
   - Lợi ích 2 (Tự động xây dựng Lineage DAG): dbt quét các hàm `ref()` trước khi chạy để biết
     sự phụ thuộc giữa các bảng. Ví dụ: `model_A` chạy đầu tiên, `B` và `C` cùng `ref('model_A')`
     nên chạy song song, còn `D` có `ref('B')` và `ref('C')` sẽ tự động đợi cả B và C chạy xong
     thì D mới chạy cuối cùng.

2. Phân biệt `view` vs `table` vs `incremental` trong Materialization:
   - `view`: Dùng khi model chỉ là thay đổi/cập nhật tên cột hoặc ép kiểu nhẹ (Staging). Không tốn
     ổ cứng nhưng mỗi lần gọi `SELECT` mới chạy lại.
   - `table`: Dùng khi có gom nhóm (`GROUP BY`), lọc/JOIN nặng, hoặc bảng báo cáo cuối (Gold) phục vụ
     lãnh đạo truy xuất nhanh.
   - `incremental`: Dùng khi chỉ muốn lấy dữ liệu phát sinh mới sau dữ liệu gốc (qua `INSERT`/`MERGE`),
     bắt buộc dùng cho các bảng lịch sử khổng lồ (vd: 50 tỷ dòng) để không phải tạo lại toàn bộ bảng.

3. dbt Snapshot (Tự động hóa SCD Type 2):
   Thay vì tự viết hàng chục dòng SQL đóng `end_date` cũ và mở dòng mới như ở Module 1, chỉ cần
   khai báo `snapshot` trong dbt, công cụ sẽ tự động theo dõi sự thay đổi và tự gắn cột
   `dbt_valid_from`, `dbt_valid_to`.
```

---

### Tầng 4 — FAILURE & CẠM BẪY PRODUCTION
> *(Những thảm họa thực tế khi vận hành dbt)*

```
[Câu trả lời của học viên]:
1. Bẫy "Late Arriving Data" trong Incremental Model (`WHERE ngay_giao_dich > MAX(...)`):
   - Vấn đề: Nếu bảng đích đã có dữ liệu ngày 14/11, mà một giao dịch phát sinh thực tế trong
     ngày 13/11 đến trễ hôm nay mới vào bảng nguồn, điều kiện `> MAX(...)` sẽ không lấy được và
     giao dịch đó bị bỏ sót vĩnh viễn.
   - Giải pháp: Quét lùi lại cửa sổ thời gian (vd: `MAX(...) - 3 ngày`) kết hợp với cấu hình
     `unique_key='ma_giao_dich'` trong `config(...)`. Nhờ `unique_key`, dbt dùng lệnh `MERGE` để
     chỉ bắt những giao dịch mới và cập nhật đè những key giao dịch đã quét rồi, đảm bảo dù
     SELECT lại nhiều lần cũng không bao giờ làm nhân đôi (x2) các giao dịch trùng nhau.

2. Bẫy lạm dụng `view` chồng `view` (View-on-View Cascade 10 tầng):
   - Vấn đề: Nếu cả 10 tầng từ `Model_1` đến `Model_10` đều chọn `view`, khi người dùng gọi
     `SELECT * FROM Model_10`, Database phải chạy lại toàn bộ câu lệnh lồng nhau theo thứ tự từ
     1 đến 10 ngay lúc đó, gây quá tải hệ thống cơ sở dữ liệu.
   - Giải pháp: Không chọn `view` cho tất cả và cũng không chọn `table` cho tất cả. Các bước đầu
     chỉ đổi tên cột thì dùng `view`/`ephemeral`, còn các bước gom nhóm/tính toán nặng hoặc bảng
     báo cáo cuối (`Model_10`) thì chọn `table` (hoặc `incremental`).
```

---

### Tầng 5 — TRADE-OFF (Khi nào KHÔNG DÙNG dbt?)

```
[Câu trả lời của học viên & Đúc kết]:
1. dbt vs Apache Spark (PySpark / Python):
   - Không dùng được dbt cho những task không viết được bằng SQL hoặc xử lý dữ liệu phi cấu trúc
     (như file ảnh `.jpg`, file ghi âm `.mp3`, gọi REST API bên ngoài, huấn luyện Machine Learning,
     Streaming 100ms, hoặc JSON đệ quy siêu phức tạp) vì bản thân dbt chỉ biên dịch câu lệnh SQL.
   - Ví dụ thực tế: Có 10 triệu file ghi âm `.mp3` → Bước 1 phải dùng Python/PySpark để chuyển
     âm thanh thành bảng dữ liệu chữ; Bước 2 mới dùng dbt để tự động tính tổng số cuộc gọi bằng SQL.

2. dbt vs Apache Airflow:
   - Điểm giống: Cả hai đều không trực tiếp tính toán dữ liệu nặng mà đẩy xuống nền tảng bên dưới.
   - Điểm khác: Airflow là bộ lập lịch (Scheduler 24/7) điều phối toàn bộ pipeline đa công nghệ
     (từ Python/Spark sang dbt rồi gửi Email); còn dbt chỉ chuyên quản lý và biên dịch các bảng SQL
     bên trong Data Warehouse khi được Airflow gọi lệnh `dbt run`.
```

---

## 🛠️ TÌNH HUỐNG THỰC CHIẾN — Xây Dựng Bảng Gold Dân Số Bằng dbt

**Bối cảnh:**
- Bảng Silver `silver_nhan_khau` có 100 triệu dòng.
- Bảng lịch sử giao dịch `silver_lich_su_quet_the` có 50 tỷ dòng (mỗi ngày tăng thêm 50 triệu dòng).

**✅ Bài giải học viên (Hoàn thành 2026-11-14):**

**1. Chọn chiến lược `materialized`:**
- **Model A (`gold_dan_so_63_tinh`):** Chọn **`table`** — gom nhóm 100 triệu dân ra bảng mới gồm 63 dòng, giúp truy xuất dữ liệu cực nhanh phục vụ lãnh đạo (nếu chọn `view` thì mỗi lần lãnh đạo mở xem mới chạy `SELECT` tính toán lại 100 triệu dòng gây quá tải).
- **Model B (`silver_lich_su_quet_the` — 50 tỷ dòng):** Chọn **`incremental`** — chỉ ghi nhận những dòng mới phát sinh (50 triệu dòng/ngày) qua `INSERT`/`MERGE` (nếu chọn `table` sẽ kích hoạt tạo lại bảng mới 50 tỷ dòng mỗi đêm gây sập hệ thống).

**2. Code chuẩn dbt cho Model A (`gold_dan_so_63_tinh.sql`):**
```sql
{{ config(materialized='table') }}

SELECT
    ma_tinh,
    COUNT(so_cccd) AS tong_dan_so,
    AVG(tuoi) AS tuoi_trung_binh
FROM {{ ref('silver_nhan_khau') }}   -- ← Dùng ref() thay vì gõ tên bảng cứng!
WHERE trang_thai = 'Còn sống'
GROUP BY ma_tinh
```

---

*Tài liệu nghiên cứu Task 4.3 — Data Engineering Mastery*  
*Bắt đầu phiên học: 2026-11-11*

