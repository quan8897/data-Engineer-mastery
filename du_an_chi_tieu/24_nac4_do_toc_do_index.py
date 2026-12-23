"""
MỤC 4.3B — ĐO TỐC ĐỘ INDEX TRÊN 200.000 DÒNG & BẪY LIKE '%...'

Yêu cầu:
1. Mở `chi_tieu_lon.db`, tạo bảng `chi_tieu(ngay TEXT, khoan TEXT, so_tien INTEGER)`,
   chạy `DELETE FROM chi_tieu` và `DROP INDEX IF EXISTS idx_khoan`.
2. Dùng `for i in range(200000):` nạp 200.000 dòng bằng `?` (dòng `i == 188888` là
   `'mua laptop'`, các dòng khác là `'ăn sáng'`), xong vòng `for` mới `conn.commit()` 1 lần.
3. Đo 1 (Chưa Index): Bấm giờ `SELECT * FROM chi_tieu WHERE khoan = 'mua laptop'` (`time.perf_counter()`).
4. Tạo `idx_khoan` rồi Đo 2 (Có Index): Bấm giờ lại đúng câu `SELECT` trên để so chênh lệch.
5. Bẫy giết Index: Chạy `EXPLAIN QUERY PLAN SELECT * FROM chi_tieu WHERE khoan LIKE '%laptop%'`
   để kiểm chứng dấu `%` ở đầu làm Index vô hiệu, rơi về `SCAN`.
"""
import time
import sqlite3
conn=sqlite3.connect("chi_tieu_lon.db")
cur=conn.cursor()
cur.execute("""create table if not exists chi_tieu (
            ngay TEXT,
            khoan TEXT, 
            so_tien INTEGER
            )""")
cur.execute("delete from chi_tieu")
cur.execute("DROP INDEX IF EXISTS idx_khoan")
for i in range(200000):
    sql=("INSERT INTO chi_tieu (ngay, khoan, so_tien) values(?,?,?)")
    if(i==188888):
        cur.execute(sql,('10/11/2025','mua laptop','300000'))
    cur.execute(sql, ('?','an_sang','300000'))
conn.commit()
bat_dau = time.perf_counter()
cur.execute("SELECT * FROM chi_tieu WHERE khoan = 'mua laptop'")
cur.fetchall()
tg_chua_index = time.perf_counter() - bat_dau
print("Chưa Index:", tg_chua_index, "giây")

cur.execute("CREATE INDEX IF NOT EXISTS idx_khoan ON chi_tieu(khoan)")
bat_dau1 = time.perf_counter()
cur.execute("SELECT * FROM chi_tieu WHERE khoan = 'mua laptop'")
#print(cur.fetchall())
#kq=(cur.fetchall())
cur.fetchall()
tg_co_index = time.perf_counter() - bat_dau1
print("co Index:", tg_co_index, "giây")

cur.execute("EXPLAIN QUERY PLAN SELECT * FROM chi_tieu WHERE khoan LIKE '%laptop%'")
print(cur.fetchall())
conn.close()
    