# 🧱 LỘ TRÌNH "VIÊN GẠCH THỰC CHIẾN" (BRICK-BY-BRICK CASEBOOK)

> **Phương pháp "Zero-Assumption" do Học viên & Mentor thống nhất (2026-11-26):**  
> **Nguyên tắc sống còn:** Mentor **KHÔNG mặc định** học viên đã biết lập trình chỉ vì đã nắm lý thuyết Data Engineering. Không nhảy cóc gộp nhiều khái niệm code mới vào cùng 1 bài!
>
> Mỗi Viên gạch lập trình đi theo đúng **Trình tự 8 Bước + Giải thích lại (Feynman)**:
> 1. **Là gì & Tại sao cần?** (Bản chất khái niệm lập trình đó giải quyết nỗi đau gì)
> 2. **Hoạt động thế nào?** (Cơ chế logic)
> 3. **Thành phần cốt lõi?** (Ví dụ với Function: `Parameters`, `Arguments`, `Return` — kèm IPA chuẩn)
> 4. **Cách Python / SQL thực thi?** (Chuyện gì diễn ra từng dòng trong RAM/CPU)
> 5. **Ví dụ đời thường đơn giản** (KHÔNG liên quan Data Engineering)
> 6. **Ví dụ trong xử lý dữ liệu** (Gắn với bài toán dữ liệu)
> 7. **Giải thích lại bằng lời của bạn + Mini Exercise:** Học viên tự diễn đạt lại để bắt lỗ hổng "tưởng hiểu nhưng chưa vững", rồi tự gõ 1 bài tập siêu nhỏ.
> 8. **Áp dụng vào Task Data Engineering + Ôn Lý thuyết Module liên quan → Tích lũy thành Case (`cases/`)!**

---

## 🗺️ BẢN ĐỒ VIÊN GẠCH TỪ GỐC → GHÉP THÀNH 4 DỰ ÁN LỚN

### 🐍 CHẶNG 0: Xây Gốc Python Từng Viên Gạch (Chuẩn bị vũ khí trước khi lắp Pipeline)
- [ ] **Brick P01 — Biến (`Variables`), Kiểu dữ liệu (`str`, `int`, `float`, `bool`) & Ép kiểu (`int()`):**
  - *Áp dụng DE:* Tại sao đọc từ CSV lên thì năm sinh `"1995"` lại là chữ (`str`) chứ không phải số (`int`), gây lỗi khi so sánh tuổi?
- [ ] **Brick P02 — Câu điều kiện (`if / elif / else`) & Toán tử logic (`and`, `or`, `not`):**
  - *Áp dụng DE:* Xây cổng kiểm tra 1 số CCCD và năm sinh hợp lệ hay bẩn.
- [ ] **Brick P03 — Danh sách (`list`) & Từ điển (`dict` — `key: value`):**
  - *Áp dụng DE:* Biểu diễn 1 dòng hồ sơ công dân dưới dạng `dict` và giỏ dữ liệu sạch/bẩn (`quarantine`) dưới dạng `list`.
- [ ] **Brick P04 — Vòng lặp (`for`, `break`, `continue`) & Biến đếm:**
  - *Áp dụng DE:* Duyệt qua hàng nghìn dòng hồ sơ dân cư và thống kê tỷ lệ lỗi.
- [ ] **Brick P05 — Hàm (`Function`: `def`, `Parameters`, `Arguments`, `return`):**
  - *Áp dụng DE:* Đóng gói bộ lọc thành hàm `validate_row(row)` tái sử dụng ở mọi pipeline.
- [ ] **Brick P06 — Làm việc với File (`with open`), Module `csv` & Phân quyền file (`chmod`):**
  - *Ôn lý thuyết:* Điểm yếu `chmod (r=4, w=2, x=1)` & PoLP (Module 0.2).
  - *Áp dụng DE:* Đọc file `day1_citizens.csv` thật trên ổ cứng và xuất file lỗi `bad_rows.csv`.

---

### 🏗️ CHẶNG 1: Nền Tảng Python ETL & Kho Dữ Liệu SQL (Ôn Module 0 + Module 1 → Ghép thành Project 1)
- [ ] **Case 01 — Nâng cấp `return` thành `yield` (`Generator` đọc CSV không tràn RAM):**
  - *Ôn lý thuyết:* Module 0.8 (Disk I/O, RAM OOM vs Streaming từng dòng).
  - *Học Python (8 bước):* `Generator`, `yield` khác `return` thế nào khi Python thực thi từng bước.
- [ ] **Case 02 — Bộ lọc Dữ liệu bẩn & Quarantine (Data Validation cơ bản):**
  - *Ôn lý thuyết:* Module 4.2 (Quarantine vs Silent Data Corruption).
  - *Học Python:* `dict`, `str.isdigit()`, `len()`, `try/except ValueError`, `tuple`, `list.append()`.
- [ ] **Case 03 — Ghi file Parquet & Tính Lũy Đẳng (Idempotency):**
  - *Ôn lý thuyết:* Module 0.7 & 0.8 (Idempotency, Columnar Parquet vs Row CSV).
  - *Học Python:* `os.makedirs`, `pandas.DataFrame`, `to_parquet()`, chiến lược ghi đè theo `batch_date`.
- [ ] **Case 04 — Nạp Staging PostgreSQL & Bảng Partition theo Tỉnh:**
  - *Ôn lý thuyết:* Module 1.1 & 1.4 (OLTP vs OLAP, List/Range Partition & Partition Pruning).
  - *Học Python & SQL:* `SQLAlchemy engine`, `TRUNCATE/DELETE + INSERT`, `CREATE TABLE ... PARTITION BY LIST`.
- [ ] **Case 05 — Lịch sử công dân chuyển chỗ ở với SCD Type 2 & Window Functions:**
  - *Ôn lý thuyết:* Module 1.2 & 1.3 (Execution Order, `ROW_NUMBER/LAG`, Surrogate Key, SCD Type 1 vs 2).
  - *Học SQL:* `UPDATE ... FROM`, `INSERT INTO ... SELECT`, `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)`.
- [ ] **Case 06 — Phẫu thuật `EXPLAIN ANALYZE` & B-Tree Index:**
  - *Ôn lý thuyết:* Module 1.4 ($O(N)$ Seq Scan vs $O(\log N)$ B-Tree Index, Statistics `ANALYZE`).
  - *Học SQL:* `EXPLAIN ANALYZE`, `CREATE INDEX`, đọc Execution Plan thực tế.
  - 👉 **Ghép Case 01 → 06 = Hoàn thành trọn vẹn Project 1!**

---

### ⚡ CHẶNG 2: Big Data với PySpark & Delta Lake (Ôn Module 2 → Ghép thành Project 2)
- [ ] **Case 07 — Lazy Evaluation & Catalyst Optimizer trong PySpark:**
  - *Ôn lý thuyết:* Điểm yếu `Lazy Evaluation` (Transformations vs Actions) + điểm yếu `HDFS (NameNode/DataNode/Secondary/Standby)`.
  - *Học PySpark:* `SparkSession`, `spark.read.parquet`, `.filter()`, `.select()`, `.explain()`, `.show()`.
- [ ] **Case 08 — Shuffling & Xử lý Data Skew (1 tỉnh chiếm 70% dữ liệu):**
  - *Ôn lý thuyết:* Module 2.3 (Narrow vs Wide Dependency, Shuffle, Salting chống Skew).
  - *Học PySpark:* `.groupBy()`, `F.concat()`, `F.rand()` tạo khóa Salting.
- [ ] **Case 09 — Delta Lake ACID, `MERGE` & Time Travel:**
  - *Ôn lý thuyết:* Module 2.4 (`_delta_log`, MVCC Isolation, Copy-on-Write).
  - *Học PySpark / Delta:* Ghi bảng Delta, `DeltaTable.merge()`, đọc `VERSION AS OF`.
  - 👉 **Ghép Case 07 → 09 = Hoàn thành trọn vẹn Project 2!**

---

### 🌊 CHẶNG 3: Real-time Streaming & CDC (Ôn Module 3 → Ghép thành Project 3)
- [ ] **Case 10 — Kafka Producer / Consumer Group bằng Python:**
  - *Ôn lý thuyết:* Module 3.1 (Partition Ordering, Consumer Group, `acks`).
  - *Học Python:* `confluent-kafka` / `kafka-python` gửi và đọc sự kiện theo `ma_tinh` key.
- [ ] **Case 11 — Bắt biến động WAL với CDC Debezium:**
  - *Ôn lý thuyết:* Module 3.2 (WAL Log, `REPLICA IDENTITY FULL`, Tombstone).
  - *Thực hành:* Cấu hình Postgres WAL + đọc bản tin JSON `before / after` của Debezium.
- [ ] **Case 12 — Spark Structured Streaming & Watermark chống dữ liệu trễ:**
  - *Ôn lý thuyết:* Module 3.3 (Event Time vs Processing Time, Watermark, Output Modes).
  - *Học PySpark Streaming:* `readStream`, `withWatermark()`, cửa sổ thời gian `window()`.
  - 👉 **Ghép Case 10 → 12 = Hoàn thành trọn vẹn Project 3!**

---

### 🛡️ CHẶNG 4: Orchestration, dbt & Bảo Mật Dữ Liệu Quốc Gia (Ôn Module 4 + 5 → Ghép thành Project 4)
- [ ] **Case 13 — Chuẩn hóa tầng Gold bằng dbt (`ref` & `incremental`):**
  - *Ôn lý thuyết:* Module 4.3 (ELT, `ref()`, `unique_key` + quét lùi chống dữ liệu trễ).
  - *Học dbt SQL/Jinja:* Viết 1 model `incremental` có `is_incremental()`.
- [ ] **Case 14 — Viết DAG Airflow điều phối tự động:**
  - *Ôn lý thuyết:* Module 4.1 (DAG, Retry, Backfill, XCom, Zombie Task, Trigger Rules).
  - *Học Python Airflow:* `@dag`, `@task` / `BashOperator`, thiết lập `>>` dependency.
- [ ] **Case 15 — Mã hóa & Ẩn danh hóa PII bằng Python/SQL (`HMAC` + `K-Anonymity`):**
  - *Ôn lý thuyết:* Module 5.1 & 5.2 (Envelope Encryption, Salted Hashing `HMAC` chống Join Explosion, `K-Anonymity`).
  - *Học Python & SQL:* `hmac.new(..., hashlib.sha256)` tạo `citizen_pseudo_id` để `JOIN` 2 bảng an toàn; gom nhóm tuổi `CASE WHEN`.
- [ ] **Case 16 — Phân quyền PoLP, Row-Level Security (RLS) & Dynamic Masking:**
  - *Ôn lý thuyết:* Module 5.3 (AuthN/AuthZ, ABAC + RLS 1 Policy cho 63 tỉnh, chặn Inference Attack, không dùng `OWNER`).
  - *Học SQL Bảo mật:* `CREATE ROLE`, `ENABLE ROW LEVEL SECURITY`, `CREATE POLICY`, View Masking chống dò `COUNT(*)`.
  - 👉 **Ghép Case 13 → 16 = Khép lại Hệ thống Dữ liệu Quốc gia End-to-End!**

---

## 📁 Cấu trúc lưu trữ mỗi Case tích lũy
Mỗi viên gạch hoàn thành sẽ được lưu gọn gàng vào thư mục `cases/`:
```
cases/
├── case_01_generator_yield/
│   ├── NOTES.md        ← Tóm tắt Lý thuyết vừa ôn + Từ điển cú pháp Python/SQL
│   └── solution.py     ← Code 10–15 dòng chính tay học viên tự gõ & chạy thành công
├── case_02_validation_quarantine/
...
```
