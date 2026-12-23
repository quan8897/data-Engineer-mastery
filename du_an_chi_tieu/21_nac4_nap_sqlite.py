"""
MỤC 4.2 — NẠP DỮ LIỆU CSV → GENERATOR → SQLITE & SELECT

Yêu cầu:
1. Tái sử dụng `la_dong_sach` (Phễu 5 bước) và Generator `doc_dong_sach("chi_tieu.csv")`.
2. Mở `chi_tieu.db`, tạo bảng `chi_tieu(ngay TEXT, khoan TEXT, so_tien INTEGER)` nếu chưa có.
3. Chạy `DELETE FROM chi_tieu` (Idempotent) → lặp `INSERT` bằng Placeholder `?`
   (nhớ ép `int` cho `so_tien`) → `conn.commit()` 1 lần duy nhất sau vòng `for`.
4. Chạy 2 câu `SELECT` và in kết quả bằng `fetchall()`:
   - Câu A: Lấy các dòng có `so_tien >= 50000` (`WHERE`).
   - Câu B: Tính tổng tiền theo từng ngày (`GROUP BY ngay` + `SUM(so_tien)`).
5. Chạy file 2 lần liên tiếp để kiểm chứng tính Idempotency.
"""
import sqlite3
import csv 
#xử lý dòng sạch
def la_dong_sach(dong: dict):
    if None in dong or None in dong.values():
        return False
    ngay=dong["ngay"].strip()
    khoan=dong["khoan"].strip()
    so_tien=dong["so_tien"].strip()
    if ngay=="" or khoan=="":
        return False
    if ngay.isdigit() or khoan.isdigit():
        return False
    if not so_tien.isdigit():
        return False
    if int(so_tien)<=0:
        return False
    return True
#xử lý file gốc và làm sạch
def doc_dong_sach(ten_file):
    with open(ten_file, mode="r", encoding="utf-8", newline="") as f_doc:
        bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
        dong_da_gap=set()
        for dong in bo_doc:
            if la_dong_sach(dong):
                dong_khoa=(dong["ngay"].strip(), dong["khoan"].strip(), int(dong["so_tien"].strip()))
                if dong_khoa in dong_da_gap:
                    continue
                else:
                    dong_da_gap.add(dong_khoa)
                    yield dong_khoa
# mở và kết nối vào DB để ghi dữ liệu sạch theo yêu cầu                   
conn=sqlite3.connect("chi_tieu.db")
cur=conn.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS chi_tieu (
    ngay TEXT,
    khoan TEXT,
    so_tien INTEGER
)""")
#xóa dữ liệu cũ-đảm bảo chạy lại ko bị trùng dòng
cur.execute("DELETE FROM chi_tieu")
# ghi dữ liệu sạch vào trong DB chi_tieu.db
sql="INSERT INTO chi_tieu (ngay, khoan, so_tien) VALUES (?,?,?)"
for dong in doc_dong_sach("chi_tieu.csv"):
    cur.execute(sql, dong)
conn.commit()

print("cau A")
cur.execute("SELECT * FROM chi_tieu WHERE so_tien >= 50000")
print(cur.fetchall())
print("cau B")
cur.execute("SELECT ngay, SUM(so_tien) FROM chi_tieu GROUP BY ngay")
print(cur.fetchall())
conn.close()