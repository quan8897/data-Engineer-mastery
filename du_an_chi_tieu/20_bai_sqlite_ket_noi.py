"""
MỤC 4.1 — KẾT NỐI SQLITE & KIỂM CHỨNG COMMIT()

Yêu cầu:
1. Kết nối tới `thu_nghiem.db` và in ra phiên bản SQLite (`SELECT sqlite_version()`).
2. Tạo bảng `ghi_chu(id INTEGER, noi_dung TEXT)` nếu chưa có, rồi `INSERT` 1 dòng
   `(1, 'Test commit')`, nhưng cố ý KHÔNG gọi `conn.commit()` rồi `conn.close()`.
3. Mở lại kết nối `thu_nghiem.db`, chạy `SELECT * FROM ghi_chu` + `fetchall()`
   để kiểm chứng dữ liệu bị hủy khi quên `commit()`, sau đó bổ sung `commit()` và chạy lại.
"""
import sqlite3

conn=sqlite3.connect("thu_nghiem.db")
cur=conn.cursor()
cur.execute("SELECT sqlite_version()")
print(cur.fetchone())# fetchone() lấy 1 dòng kết quả, fetchall() lấy tất cả
cur.execute("""CREATE TABLE IF NOT EXISTS ghi_chu (
    id INTEGER,
    noi_dung TEXT
)""")
cur.execute("""INSERT INTO ghi_chu (id, noi_dung) VALUES (1, 'Test commit')""")
conn.commit()
conn.close()

conn=sqlite3.connect("thu_nghiem.db")
cur=conn.cursor()
cur.execute("SELECT * FROM ghi_chu")
print(cur.fetchall())
conn.close()