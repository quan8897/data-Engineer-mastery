"""
ÔN TẬP MỤC 4.1–4.2 — SQL THUẦN & SQLITE (ĐỔI ĐỀ KHO HÀNG)

Yêu cầu:
1. Extract & Transform: Dùng Phễu 5 bước (`la_dong_sach`) + Generator đọc `kho_hang.csv`
   (`yield` ra `tuple` đã `.strip()`, ép `int` cho `ton_kho` & `gia`, khử trùng bằng `set`).
2. Load vào `kho_hang.db` (Idempotent):
   - Tạo bảng `kho_hang(ten_hang TEXT, ton_kho INTEGER, gia INTEGER)` nếu chưa có.
   - `DELETE` trước khi nạp → `INSERT` bằng Placeholder `?` → `commit()` 1 lần sau pha Ghi.
3. Truy vấn `SELECT` (in `fetchall()` ngay sau từng câu):
   - Câu A (`WHERE` + `ORDER BY`): Lấy các mặt hàng có `gia >= 40000`, sắp xếp giảm dần.
   - Câu B (`SUM`): Tính tổng giá trị toàn bộ hàng tồn kho (`ton_kho * gia`).
   - Câu C (`GROUP BY` + `HAVING`): Nhóm theo `ton_kho`, lấy `ton_kho`, `COUNT(...)`,
     và `SUM(gia)` — chỉ giữ nhóm có `SUM(gia) > 100000`.
"""


import csv 
import sqlite3
#làm sạch dữ liệu
def la_dong_sach(dong:dict):
    if None in dong or None in dong.values():
        return False
    ten_hang=dong["ten_hang"].strip()
    ton_kho=dong["ton_kho"].strip()
    gia=dong["gia"].strip()
    if ten_hang=="":
        return False
    if not ton_kho.isdigit() or not gia.isdigit():
        return False
    if int(gia)==0:
        return False
    return True

def doc_file(ten_file):
    with open(ten_file, mode="r", encoding="utf-8", newline="") as f_doc:
        bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
        dong_da_gap=set()
        for dong in bo_doc:
            if la_dong_sach(dong):
                dong_khoa=(dong["ten_hang"].strip(), int(dong["ton_kho"].strip()), int(dong["gia"].strip()))
                if dong_khoa in dong_da_gap:
                    continue
                dong_da_gap.add(dong_khoa)
                yield dong_khoa

# tạo db
conn=sqlite3.connect("kho_hang.db")
cur=conn.cursor()
cur.execute("""CREATE TABLE if not exists kho_hang (
                    ten_hang TEXT,
                    ton_kho INTEGER,
                    gia INTEGER   )
""")
cur.execute("DELETE FROM kho_hang")
sql="INSERT INTO kho_hang (ten_hang, ton_kho, gia) VALUES (?,?,?)"
for dong in doc_file("kho_hang.csv"):
    cur.execute(sql, dong)
conn.commit()

cur.execute("SELECT * FROM kho_hang WHERE gia>=40000 ORDER BY gia DESC")
print(cur.fetchall())
cur.execute("select sum(ton_kho*gia) as tong_gia_tri_hang_ton from kho_hang ")
print(cur.fetchall())
cur.execute("select ton_kho, count(ten_hang), sum(gia)  from kho_hang group by ton_kho having sum(gia)>100000")
print(cur.fetchall())
conn.close()

