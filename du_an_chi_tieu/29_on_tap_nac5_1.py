"""
BÀI ÔN TẬP TỔNG HỢP — NẤC 3, 4 & MỤC 5.1 (ĐỔI ĐỀ: kho_hang.csv)

Dữ liệu đầu vào: kho_hang.csv (3 cột: ten_hang, ton_kho, gia)

Yêu cầu (tự viết từ file trống, không mở file code cũ):
1. Tách 3 cấu hình ở đầu file bằng `os.getenv`:
   - `FILE_CSV` (mặc định `"kho_hang.csv"`)
   - `FILE_DB` (mặc định `"kho_hang_prod.db"`)
   - `FILE_LOG` (mặc định `"kho_hang_prod.log"`)
2. Cấu hình `logging.basicConfig(...)` ngay đầu file để ghi vào `FILE_LOG`:
   - Mức `INFO`, `encoding="utf-8"`, định dạng gồm thời gian, cấp độ, nội dung.
3. Viết hàm kiểm tra + hàm Generator (`yield`) đọc `FILE_CSV` bằng `csv.DictReader`:
   - Lọc thiếu/dư cột, ô rỗng và dòng trùng lặp.
   - Đổi luật nhẹ: `ton_kho` là số nguyên `>= 0` (hết hàng vẫn hợp lệ),
     còn `gia` phải là số nguyên `> 0`.
   - Bỏ `print(...)`, dùng `logging.info` (dòng sạch / tổng kết) và `logging.warning` (dòng bẩn / trùng).
4. Nạp vào SQLite `FILE_DB`, bọc khối chạy chính trong `try / except Exception as e:` (ghi `logging.error`):
   - Tạo bảng `kho_hang`, `DELETE` để Idempotent, `INSERT` dùng Placeholder `?`, `commit()`, `close()`.
5. Chạy kiểm chứng 2 kịch bản trên PowerShell (nhớ `cd` vào thư mục `du_an_chi_tieu`):
   - Lần 1 (Bình thường): `python .\29_on_tap_nac5_1.py`
   - Lần 2 (Đổi biến môi trường sang file lỗi, KHÔNG sửa file `.py`):
     `$env:FILE_CSV="khong_ton_tai.csv"; python .\29_on_tap_nac5_1.py`
     *(Chạy xong nhớ xóa biến tạm bằng `Remove-Item Env:FILE_CSV`).*
"""

import sqlite3
import logging
import csv
import os

#1. lấy cấu hình mặc định, 
# các biến có thể biến đổi trong powerShell 
# nếu ko có thì lấy giá trị mặc định
FILE_CSV=os.getenv("FILE_CSV", "kho_hang.csv")
FILE_DB=os.getenv("FILE_DB", "kho_hang_prod.db")
FILE_LOG=os.getenv("FILE_LOG", "kho_hang_prod.log")

logging.basicConfig(
    filename=FILE_LOG,
    encoding="utf-8",
    level=logging.INFO,
    format="%(asctime)s|%(levelname)s|%(message)s",
)

def la_dong_sach(dong: dict):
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

def doc_file_csv(ten_file):
    with open(ten_file, encoding="utf-8", newline="") as f_doc:
        bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
        so_dong_sach=0
        so_dong_ban=0
        so_dong_trung=0
        dong_trung_lap=set()
        for dong in bo_doc:
            if la_dong_sach(dong):
                dong_khoa=(dong["ten_hang"].strip(), int(dong["ton_kho"].strip()), int(dong["gia"].strip()))
                if dong_khoa in dong_trung_lap:
                    so_dong_trung+=1
                    logging.warning(f"dong_trung: {dong}")
                    continue
                dong_trung_lap.add(dong_khoa)
                so_dong_sach+=1
                logging.info(f"dong_sach: {dong}")
                yield dong_khoa
            else:
                logging.warning(f"dong_ban: {dong}")
                so_dong_ban+=1
        logging.info(f"so_dong_sach: {so_dong_sach}")
        logging.info(f"so_dong_ban: {so_dong_ban}")
        logging.info(f"so_dong_trung: {so_dong_trung}")
try:
    conn=sqlite3.connect(FILE_DB)
    cur=conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS kho_hang(
                    ten_hang text,
                    ton_kho integer,
                    gia integer
    )""")
    cur.execute("delete from kho_hang")
    for dong in doc_file_csv(FILE_CSV):
        cur.execute("insert into kho_hang (ten_hang, ton_kho, gia) values(?,?,?)", dong)
    conn.commit()
    cur.execute("select * from kho_hang")
    logging.info(cur.fetchall())
    conn.close()
except Exception as e:
    logging.error(f"lỗi {e}")