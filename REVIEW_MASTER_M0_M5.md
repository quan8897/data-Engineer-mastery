# 🔁 CHƯƠNG TRÌNH ÔN TẬP TỔNG HỢP — DATA ENGINEERING MASTERY (MODULE 0 → MODULE 5)

> **Mục tiêu:** Củng cố toàn bộ nền tảng trước khi bước vào **Capstone Project (Dựng Pipeline End-to-End)**.  
> **Hình thức:** 4 Buổi ôn tập (~30–45 phút/buổi), mỗi buổi gồm **Kiểm tra chéo (Recall)** + **1 Tình huống Production (Debug/Design)**. Không học vẹt lý thuyết — trả lời bằng ngôn từ của bạn và phản biện trực tiếp với Mentor.

---

## 📅 LỊCH TRÌNH 4 BUỔI ÔN TẬP

### 🟢 Buổi 1 — Vá 3 Điểm Yếu Cốt Lõi + Module 0 & Module 1 (Nền tảng & SQL)
**Trọng tâm cần vá (từ lần kiểm tra trước):**
1. **`chmod` & PoLP (Module 0.2):** Phân biệt `r=4`, `w=2`, `x=1`; tại sao `711` / `700` bảo vệ được thư mục dữ liệu dùng chung.
2. **Idempotency & SSH Tunneling (Module 0.5, 0.7):** Chạy lại pipeline không sinh dữ liệu trùng; `-L` vs `-R` chống nghe lén.
3. **SQL Execution Order, Window Functions & SCD Type 2 (Module 1.2, 1.3):**
   - Thứ tự chạy SQL (`FROM` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `WINDOW` → `ORDER BY`).
   - `ROW_NUMBER` vs `RANK` vs `DENSE_RANK`; `LAG`/`LEAD`.
   - Tại sao phải dùng **Surrogate Key** cho bảng Dimension SCD Type 2?
4. **Query Optimization (Module 1.4):** `B-Tree Index` ($O(\log N)$ vs Full Scan $O(N)$), Partition Pruning, đọc `EXPLAIN ANALYZE` để phát hiện **Statistics ảo**.

🎯 **Bài test chốt Buổi 1:** Tối ưu 1 câu SQL đang bị `Seq Scan` trên bảng 100 triệu dòng + thiết kế bảng `dim_cong_dan` lưu lịch sử đổi địa chỉ qua 3 lần sáp nhập xã.

---

### 🟡 Buổi 2 — Module 2: Distributed Systems & Big Data (HDFS, YARN, Spark, Delta Lake)
**Trọng tâm cần vá:**
1. **HDFS Roles (Điểm yếu #2):** Phân biệt rạch ròi:
   - **NameNode** (Metadata, SPOF) vs **DataNode** (Block 128MB, Replication x3).
   - **Secondary NameNode** (Checkpoint helper — *không phải* backup!) vs **Standby NameNode** (HA Failover).
   - Thảm họa **Small Files Problem** làm cạn kiệt RAM của NameNode.
2. **Spark Internals & Lazy Evaluation (Điểm yếu #3):**
   - **Transformations** (`filter`, `select`, `groupBy`) vs **Actions** (`show`, `collect`, `write`) và cơ chế tối ưu của **Catalyst Optimizer**.
   - **Narrow vs Wide Dependency (Shuffling)**, xử lý **Data Skew** (Salting) & **OOM**.
3. **Delta Lake (Module 2.4):** Cơ chế `_delta_log` mang lại **ACID**, **MVCC Isolation** (đọc/ghi song song không hỏng file) và **Time Travel**.

🎯 **Bài test chốt Buổi 2:** Chẩn đoán một Spark job chạy chậm 10x vào cuối tháng (99/100 task xong trong 1 phút, 1 task treo 40 phút → Data Skew + Shuffle).

---

### 🟠 Buổi 3 — Module 3 & Module 4: Streaming, Orchestration & Data Quality
**Trọng tâm cần ôn:**
1. **Kafka & CDC Debezium (Module 3.1, 3.2):**
   - Partition vs Consumer Group (`consumers > partitions` → idle).
   - `acks=0 / 1 / all` & Ordering theo Partition Key.
   - **WAL (Write-Ahead Log)** của PostgreSQL & `REPLICA IDENTITY FULL` khi `UPDATE`/`DELETE`.
2. **Spark Structured Streaming (Module 3.3):**
   - **Event Time vs Processing Time**, **Watermark** giữ State không bị OOM khi có dữ liệu đến trễ (Late Data).
   - 3 Output Modes (`Append`, `Update`, `Complete`).
3. **Airflow, Great Expectations & dbt (Module 4):**
   - Airflow: `DAG`, `XCom` (chỉ metadata), `Zombie Task` (Heartbeat), `Backfill` song song vs tuần tự, `Trigger Rules`.
   - Great Expectations: **WAP (Write-Audit-Publish)**, **Quarantine vs Circuit Breaker**, tách điều kiện kiểm tra để tránh **Silent Data Corruption**.
   - dbt: Cơ chế 2 pha của `ref()`, `Incremental` + `unique_key` + quét lùi N ngày chống dữ liệu trễ.

🎯 **Bài test chốt Buổi 3:** Thiết kế luồng xử lý sự cố: *Trạm thu phí/ATM mất mạng 6 phút rồi đẩy bù dữ liệu về Kafka → Streaming, Batch dbt và Quality Gate xử lý thế nào để không mất và không nhân đôi dữ liệu?*

---

### 🔴 Buổi 4 — Module 5: Security & Data Governance + Mock Interview Tổng Hợp
**Trọng tâm cần vá (từ các lỗi tư duy ở Module 5):**
1. **Encryption (Task 5.1):** `In-Transit (TLS)` vs `At-Rest (TDE)`, `Envelope Encryption` (`DEK` 32B + `KEK` trong `HSM/KMS`), Key Rotation, mất `B-Tree Range Scan` khi mã hóa cột.
2. **Data Privacy (Task 5.2):**
   - **Dynamic Masking** không chống được **Inference Attack** (`WHERE` lọc trên gốc).
   - **Pseudonymization (`HMAC / Pepper` dùng chung trong KMS)** để `JOIN` 1-1 mà không lộ CCCD (tránh *Many-to-Many Join Explosion* khi `JOIN` bằng cột đã Masking).
   - **K-Anonymity** (Generalization cả tổ hợp *Quasi-Identifier* chống *Linkage Attack*) và giới hạn trước *Homogeneity Attack* (*L-Diversity / Differential Privacy*).
3. **Access Control (Task 5.3):**
   - **AuthN** (xác thực danh tính) ≠ **AuthZ** (phân quyền).
   - **RBAC** vs **ABAC + RLS** (1 Policy theo danh mục địa giới 3 cấp chống *Role Explosion*), `OWNER/SUPERUSER` bypass RLS (vi phạm PoLP).
   - **Service Account**, `Accountability` trong Audit Log, `Privilege Creep` (Mover/Offboarding) và `Shadow IT` (cân bằng bằng Self-Service + JIT Access).

🎯 **Bài test chốt Buổi 4 (Tổng sát hạch 6 Module):** Kiến trúc sư trưởng bảo vệ bản thiết kế **Hệ thống Dữ liệu Quốc gia 63 tỉnh** từ lúc dữ liệu rời máy tính xã đến khi lên Dashboard của Bộ trưởng và cổng dữ liệu mở.

---

## 📌 CÁCH BẮT ĐẦU ÔN TẬP
Khi sẵn sàng, bạn chỉ cần nhắn:
- **`ôn buổi 1`** (hoặc buổi bất kỳ bạn muốn ôn trước)
- Hoặc **`thi thử tổng hợp`** nếu muốn làm luôn bài sát hạch cuối khóa!

*Tài liệu ôn tập tổng hợp — Data Engineering Mastery (2026-11-23)*
