# 🏗️ PROJECT 1 — BATCH ETL, DATA MODELING (SCD TYPE 2) & SQL OPTIMIZATION

> **Ôn tập & Thực chiến:** Module 0 (Generator, Disk I/O, Parquet, Idempotency) + Module 1 (Star Schema, SCD Type 2, Partitioning, B-Tree Index, `EXPLAIN ANALYZE`)  
> **Mục tiêu:** Tự tay dựng đường ống đọc CSV dân cư bẩn $\rightarrow$ làm sạch bằng Python Generator $\rightarrow$ lưu Parquet $\rightarrow$ nạp vào PostgreSQL DW có **SCD Type 2 + Partition + Index** và tự soi **`EXPLAIN ANALYZE`**.

---

## 📂 Cấu trúc thư mục
```
01_batch_etl_dw/
├── README.md                 ← Hướng dẫn từng bước (file này)
├── docker-compose.yml        ← PostgreSQL 16 Data Warehouse
├── requirements.txt          ← Thư viện Python cần thiết
├── data/                     ← Dữ liệu thô & Parquet (tự sinh ra)
├── scripts/
│   ├── generate_data.py      ← Sinh dữ liệu giả lập 2 ngày (Day 1 + Day 2 biến động)
│   └── etl_pipeline.py       ← [BẠN TỰ CODE CÁC PHẦN TODO]
└── sql/
    └── 01_schema_and_tasks.sql ← [BẠN TỰ CODE DDL, SCD TYPE 2 & EXPLAIN ANALYZE]
```

---

## 🚀 Các bước thực hành (Làm theo đúng thứ tự)

### Bước 1: Chuẩn bị môi trường
1. Cài thư viện Python:
   ```powershell
   pip install -r requirements.txt
   ```
2. Sinh dữ liệu giả lập (100,000 dân cư ngày 1 + 5,000 biến động ngày 2, có gài dữ liệu bẩn):
   ```powershell
   python scripts/generate_data.py
   ```
3. Khởi động PostgreSQL bằng Docker:
   ```powershell
   docker compose up -d
   ```

### Bước 2: Hoàn thiện `scripts/etl_pipeline.py` (Ôn Module 0.7 & 0.8)
Mở [`scripts/etl_pipeline.py`](scripts/etl_pipeline.py) và hoàn thành **3 nhiệm vụ `TODO`**:
- **TODO 1:** Dùng `yield` viết Generator đọc file CSV từng dòng (không load toàn bộ file vào RAM).
- **TODO 2:** Lọc dữ liệu bẩn (bỏ dòng thiếu `so_cccd`, `nam_sinh < 1900` hoặc `> 2026`) và ghi thống kê số dòng sạch / dòng lỗi.
- **TODO 3:** Ghi dữ liệu sạch ra file **Parquet** theo cơ chế **Idempotent** (chạy lại 3 lần cho cùng 1 ngày vẫn chỉ ra đúng 1 kết quả, không nhân đôi dữ liệu) và nạp vào bảng `stg_nhan_khau` trong PostgreSQL.

### Bước 3: Thiết kế DW & SCD Type 2 trong `sql/01_schema_and_tasks.sql` (Ôn Module 1)
Kết nối vào PostgreSQL (qua DBeaver / pgAdmin hoặc `docker exec -it de_postgres psql -U de_user -d national_dw`) và hoàn thành các **TODO trong `sql/01_schema_and_tasks.sql`**:
- **TODO 1:** Tạo bảng `dim_cong_dan` dạng **SCD Type 2** (có `citizen_sk` Surrogate Key, `so_cccd`, `ho_ten`, `ma_tinh`, `dia_chi`, `start_date`, `end_date`, `is_current`) và **Partition theo `ma_tinh`** (List/Hash Partition).
- **TODO 2:** Viết câu lệnh **SCD Type 2 Merge** cho dữ liệu Ngày 2 (`day2_changes`): khi công dân chuyển tỉnh/đổi địa chỉ $\rightarrow$ đóng dòng cũ (`end_date = '2026-11-24'`, `is_current = FALSE`) và `INSERT` dòng mới (`is_current = TRUE`).
- **TODO 3:** Chạy `EXPLAIN ANALYZE` tìm 1 công dân theo `so_cccd` và `ma_tinh` **TRƯỚC** khi tạo Index (chụp lại kết quả `Seq Scan`), sau đó tạo **B-Tree Index** và chạy lại `EXPLAIN ANALYZE` để kiểm chứng chuyển sang `Index Scan` + `Partition Pruning`.

---

## ✅ Tiêu chí nghiệm thu với Mentor
Khi làm xong, bạn gửi cho Mentor:
1. File `etl_pipeline.py` bạn đã hoàn thiện (giải thích tại sao nó Idempotent).
2. Kết quả `SELECT * FROM dim_cong_dan WHERE so_cccd = ...` của 1 người dân có 2 dòng lịch sử (cũ `FALSE`, mới `TRUE`).
3. Kết quả `EXPLAIN ANALYZE` **trước và sau** khi đánh B-Tree Index + Partition Pruning.
