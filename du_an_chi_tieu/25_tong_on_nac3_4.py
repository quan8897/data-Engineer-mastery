"""
TỔNG ÔN NẤC 3–4 — CSV, GENERATOR, SQLITE, GROUP BY/HAVING & INDEX

Yêu cầu:
1. Extract & Transform:
   - Viết `la_dong_sach(dong: dict)` chuẩn Phễu 5 bước (không `elif`/`else`, không Dead Code).
   - Viết Generator `doc_dong_sach(ten_file)` đọc `chi_tieu.csv` bằng `csv.DictReader`
     (`encoding="utf-8"`, `newline=""`, `skipinitialspace=True`), khử trùng bằng `set` + `tuple`
     (đã `.strip()` và ép `int` cho `so_tien`), rồi `yield` từng dòng sạch.
2. Load Idempotent vào `chi_tieu_v5.db`:
   - `CREATE TABLE IF NOT EXISTS chi_tieu(ngay TEXT, khoan TEXT, so_tien INTEGER)`.
   - `DELETE FROM chi_tieu` → nạp bằng `INSERT ... VALUES (?, ?, ?)` → `conn.commit()` 1 lần.
3. Truy vấn & X-quang Index:
   - Nhóm theo `ngay`, đếm số khoản và tính tổng tiền, chỉ giữ ngày có tổng tiền `>= 50000`
     (chuẩn PostgreSQL `GROUP BY` + `HAVING SUM(...)`) → in `fetchall()`.
   - Chạy `DROP INDEX IF EXISTS idx_khoan` → `EXPLAIN QUERY PLAN` kiểm tra Trước Index.
   - Chạy `CREATE INDEX IF NOT EXISTS idx_khoan ON chi_tieu(khoan)` → kiểm tra Sau Index → `conn.close()`.
"""
from numpy import delete
import sqlite3
import csv
import time

def la_dong_sach(dong : dict):
    if None in dong or None in dong.values():
        return False
    ngay=dong["ngay"].strip()
    khoan=dong["khoan"].strip()
    so_tien=dong["so_tien"].strip()
    if ngay=="" or khoan=="":
        return False
    if not so_tien.isdigit() or int(so_tien)==0:
        return False
    return True

def doc_dong_sach(ten_file):
    with open(ten_file, mode="r", encoding="utf-8", newline="") as f_doc:
        bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
        dong_da_gap=set()
        for dong in bo_doc:
            if la_dong_sach(dong):
                dong_khoa=(dong["ngay"].strip(), dong["khoan"].strip(), int(dong["so_tien"].strip()))
                if dong_khoa in dong_da_gap:
                    continue
                dong_da_gap.add(dong_khoa)
                yield dong_khoa

conn=sqlite3.connect("chi_tieu_v5.db")
cur=conn.cursor()
cur.execute("""create table if not exists chi_tieu(
            ngay text,
            khoan text,
            so_tien integer
            )""")
cur.execute("delete from chi_tieu")
sql="insert into chi_tieu (ngay, khoan, so_tien) values (?,?,?)"
for i in doc_dong_sach("chi_tieu.csv"):
    cur.execute(sql, i)
conn.commit()
cur.execute("select * from chi_tieu")
print(cur.fetchall())
cur.execute("select * from chi_tieu")
print(cur.fetchall())

cur.execute("select ngay, count(khoan), sum(so_tien) as tong_tien from chi_tieu group by ngay having sum(so_tien)>=50000")
print(cur.fetchall())

cur.execute("drop index if exists idx_khoan")
cur.execute("explain query plan select * from chi_tieu where khoan='ăn sáng'")
print("Trước Index:", cur.fetchall())

cur.execute("create index if not exists idx_khoan on chi_tieu(khoan)")
cur.execute("explain query plan select * from chi_tieu where khoan='ăn sáng'")
print("sau Index:", cur.fetchall())

conn.close()