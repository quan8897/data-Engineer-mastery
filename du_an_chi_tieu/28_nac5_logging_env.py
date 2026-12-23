"""
MỤC 5.1 — NÂNG CẤP PIPELINE VỚI LOGGING, OS.GETENV & TRY/EXCEPT

Yêu cầu:
1. Tách 3 cấu hình ở đầu file bằng `os.getenv`:
   - `FILE_CSV` (mặc định `"chi_tieu.csv"`)
   - `FILE_DB` (mặc định `"chi_tieu_prod.db"`)
   - `FILE_LOG` (mặc định `"pipeline_prod.log"`)
2. Cấu hình `logging.basicConfig(...)` ngay đầu file để ghi vào `FILE_LOG`
   (`level=logging.INFO`, `encoding="utf-8"`, format có `%(asctime)s|%(levelname)s|%(message)s`).
3. Nạp `FILE_CSV` → Phễu 5 bước → `yield` → SQLite `FILE_DB` (Idempotent `DELETE` + `INSERT ?`
   + `commit()` + `close()`), bỏ `print(...)` và thay bằng `logging.info` / `logging.warning`.
4. Bọc khối chạy chính trong `try / except Exception as e:` → ghi `logging.error(...)`.
5. Chạy kiểm chứng 2 kịch bản trên PowerShell:
   - Lần 1 (Bình thường): `python .\\28_nac5_logging_env.py`
   - Lần 2 (Đổi biến môi trường sang file lỗi, KHÔNG sửa file `.py`):
     `$env:FILE_CSV="khong_ton_tai.csv"; python .\\28_nac5_logging_env.py`
     *(Xong nhớ chạy `Remove-Item Env:FILE_CSV` để xóa biến tạm).*
"""

import sqlite3
import os
import csv
import logging

FILE_CSV=os.getenv("FILE_CSV","chi_tieu.csv")
FILE_DB=os.getenv("FILE_DB", "chi_tieu_prod.db")
FILE_LOG=os.getenv("FILE_LOG", "pipeline_prod.log")

logging.basicConfig(
    filename=FILE_LOG,
    level=logging.INFO,
    format="%(asctime)s|%(levelname)s|%(message)s",
    encoding="utf-8",
)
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

def doc_file(ten_file):
    with open(ten_file, mode="r", encoding="utf-8", newline="") as f_doc:
        bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
        dong_da_gap=set()
        dem_dong_sach=0
        dem_dong_ban=0
        dem_dong_trung=0
        for dong in bo_doc:
            if la_dong_sach(dong):
                dong_khoa=(dong["ngay"].strip(), dong["khoan"].strip(), int(dong["so_tien"].strip()))
                if dong_khoa in dong_da_gap:
                    dem_dong_trung+=1
                    logging.warning(f"dòng: {dong} :trùng")
                    continue
                dong_da_gap.add(dong_khoa)
                logging.info(f"dòng {dong} sạch" )
                dem_dong_sach+=1
                yield dong_khoa
            else:
                dem_dong_ban+=1
                logging.warning(f"dòng :{dong}: bẩn" )             
        logging.info(f"số dòng sạch đã được tạo:  {dem_dong_sach}")
        logging.warning(f"số dòng bẩn đã bị loại bỏ: {dem_dong_ban}")
        logging.warning(f"số dòng trùng đã bị loại bỏ: {dem_dong_trung}")
try:
    conn=sqlite3.connect(FILE_DB)
    cur=conn.cursor()
    cur.execute("""create table if not exists chi_tieu(
                ngay text,
                khoan text,
                so_tien integer
                )""")
    cur.execute("delete from chi_tieu")
    sql="insert into chi_tieu (ngay, khoan, so_tien) values (?,?,?)"
    for i in doc_file(FILE_CSV):
        cur.execute(sql, i)
    conn.commit()
    conn.close()
except Exception as e:
    logging.error(f"pipeline gặp lỗi: {e}")