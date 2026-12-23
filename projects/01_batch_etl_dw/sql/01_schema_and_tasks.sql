-- =====================================================================
-- PROJECT 1: DATA MODELING (SCD TYPE 2), PARTITIONING & EXPLAIN ANALYZE
-- =====================================================================

-- TODO 1: Tạo bảng `dim_cong_dan` lưu lịch sử SCD Type 2 và PARTITION theo `ma_tinh`
-- Gợi ý:
--   - Khóa chính phải chứa cả cột partition (`PRIMARY KEY (citizen_sk, ma_tinh)`)
--   - Các cột cần có: citizen_sk BIGSERIAL, so_cccd, ho_ten, nam_sinh, gioi_tinh,
--                     ma_tinh, dia_chi, start_date DATE, end_date DATE, is_current BOOLEAN
--   - Dùng PARTITION BY LIST (ma_tinh) và tạo các partition cho '01','02','04','48','79','92' (+ DEFAULT)

-- Viết DDL của bạn ở đây:



-- =====================================================================
-- TODO 2: Viết câu lệnh nạp Ngày 1 (2026-11-23) từ stg_nhan_khau vào dim_cong_dan
-- Sau đó, khi chạy Ngày 2 (2026-11-24), viết 2 bước SCD Type 2:
--   Bước 2a (UPDATE): Đóng dòng cũ (end_date = '2026-11-23', is_current = FALSE)
--                     với những người có thay đổi ma_tinh hoặc dia_chi.
--   Bước 2b (INSERT): Thêm dòng mới (start_date = '2026-11-24', end_date = NULL, is_current = TRUE)
--                     cho người mới VÀ người vừa thay đổi địa chỉ.
-- (Lưu ý PostgreSQL Partitioned Table: nếu UPDATE làm đổi `ma_tinh` — khóa partition —
--  PostgreSQL 11+ hỗ trợ row movement tự động chuyển dòng sang partition mới!)
-- =====================================================================




-- =====================================================================
-- TODO 3: Tối ưu truy vấn với EXPLAIN ANALYZE
-- Bước 3a: Chạy truy vấn tìm kiếm công dân TRƯỚC khi tạo Index và ghi lại kết quả:
--   EXPLAIN ANALYZE
--   SELECT * FROM dim_cong_dan
--   WHERE ma_tinh = '01' AND so_cccd = '010950000123' AND is_current = TRUE;
--
-- Bước 3b: Tạo B-Tree Index trên (so_cccd) rồi chạy lại EXPLAIN ANALYZE ở trên.
--   Quan sát: "Parallel Seq Scan" biến mất -> thay bằng "Index Scan" + chỉ quét đúng 1 Partition!
-- =====================================================================
