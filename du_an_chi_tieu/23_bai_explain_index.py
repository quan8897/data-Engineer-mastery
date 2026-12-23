"""
MỤC 4.3A — CHỤP X-QUANG EXPLAIN QUERY PLAN & CREATE INDEX

Yêu cầu:
1. Mở kết nối `chi_tieu.db` và xóa chỉ mục cũ nếu có (`DROP INDEX IF EXISTS idx_khoan`).
2. Trước Index: Chạy `EXPLAIN QUERY PLAN SELECT * FROM chi_tieu WHERE khoan = 'gửi xe'`
   và in ra màn hình (`SCAN`).
3. Tạo Index: `CREATE INDEX IF NOT EXISTS idx_khoan ON chi_tieu(khoan)`.
4. Sau Index: Chạy lại đúng câu `EXPLAIN QUERY PLAN` trên để thấy chuyển sang `SEARCH USING INDEX`.
5. Đóng kết nối (`conn.close()`).
"""
import sqlite3
conn=sqlite3.connect("chi_tieu.db")
cur=conn.cursor()
cur.execute("DROP INDEX IF EXISTS idx_khoan")
cur.execute("EXPLAIN QUERY PLAN SELECT * FROM chi_tieu WHERE khoan = 'gửi xe'")
print("Trước Index:", cur.fetchall())
cur.execute("CREATE INDEX IF NOT EXISTS idx_khoan ON chi_tieu(khoan)")
cur.execute("EXPLAIN QUERY PLAN SELECT * FROM chi_tieu WHERE khoan = 'gửi xe'")
print("Sau Index:", cur.fetchall())
conn.close()