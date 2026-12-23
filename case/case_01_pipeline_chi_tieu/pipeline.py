import logging
import os
import csv
import sqlite3
import time

#1. cấu hình và logging (nấc 5)
THU_MUC_GOC=os.path.dirname(os.path.abspath(__file__))
FILE_CSV=os.getenv("FILE_CSV", os.path.join(THU_MUC_GOC,"chi_tieu.csv"))
FILE_DB=os.getenv("FILE_DB", os.path.join(THU_MUC_GOC, "chi_tieu.db"))
FILE_LOG=os.getenv("FILE_LOG", os.path.join(THU_MUC_GOC, "pipeline.log"))
SO_LAN_THU=3
SO_GIAY=1

#logging
logging.basicConfig(
    filename=FILE_LOG,
    encoding="utf-8",
    level=logging.INFO,
    format="%(asctime)s|%(levelname)s|%(message)s"
)
#2. Đọc & Lọc bằng Generator (Nấc 1–3)
#kiểm tra theo dòng có sạch hay không
def la_dong_sach(dong: dict):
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

# đọc file bằng generator
def doc_file(ten_file):
    with open(ten_file, mode="r", encoding="utf-8", newline="") as f_doc:
        bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
        dong_da_gap=set()
        dem_dong_sach=dem_dong_ban=dem_dong_trung=0
        for dong in bo_doc:
            if la_dong_sach(dong):
                dong_khoa=(dong["ngay"].strip(), dong["khoan"].strip(), int(dong["so_tien"].strip()))
                if dong_khoa in dong_da_gap:
                    dem_dong_trung+=1
                    logging.warning("dòng trùng lặp")
                    continue
                dong_da_gap.add(dong_khoa)
                dem_dong_sach+=1
                logging.info(f"dong sạch: {dong}")
                yield dong_khoa
            else:
                dem_dong_ban+=1
                logging.warning("dòng bẩn")
        logging.info(f"tổng số dòng sạch: {dem_dong_sach}")
        logging.info(f"tổng số dòng bẩn: {dem_dong_ban}")
        logging.info(f"tổng số dòng trung: {dem_dong_trung}")

#3.Nạp SQLite + Index + Báo cáo (Nấc 4):
for lan in range(1,SO_LAN_THU+1):
    conn=None
    try:
        conn=sqlite3.connect(FILE_DB)
        cur=conn.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS chi_tieu(
                    ngay text,
                    khoan text,
                    so_tien integer
                    )""")
        cur.execute("delete from chi_tieu")
        cur.execute("create index if not exists idx_khoan on chi_tieu(khoan) ")
        for dong in doc_file(FILE_CSV):
            cur.execute("INSERT INTO chi_tieu(ngay, khoan, so_tien) values(?,?,?)", dong)
        conn.commit()
        logging.info("đã kết nối đến DB")
        logging.info("đã tạo xong bảng chi_tieu")
        logging.info("đã ghi các dòng sạch chuẩn vào bảng dữ liệu")
        cur.execute("SELECT khoan, SUM(so_tien) FROM chi_tieu GROUP BY khoan")
        logging.info(f" kết quả: {cur.fetchall()}")
        break
    except Exception as e:
        if lan<SO_LAN_THU:
            logging.error(f"lần lỗi thứ {lan}: {e} chờ chạy tiếp trong {SO_GIAY}s")
            time.sleep(SO_GIAY)
        else:
            logging.critical(f"kiểm tra lại: {e}")
    finally:
        if conn:
            conn.close()
            logging.info("đã đóng database")


#4.Kiểm chứng từ thư mục gốc