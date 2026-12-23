"""
MỤC 5.2 — GHÉP FINALLY + RETRY VÀO PIPELINE HOÀN CHỈNH (kho_hang.csv)

*(Bạn được phép chép phần `la_dong_sach` và `doc_file_csv` đã đạt từ `29_on_tap_nac5_1.py`;
tự tay gõ mới hoàn toàn phần cấu hình và khối `Retry + try / except / finally`.)*

Yêu cầu:
1. Cấu hình ở đầu file:  
   - Thêm `import time` cùng các thư viện cũ.
   - Tách 3 cấu hình bằng `os.getenv`:
     * `FILE_CSV` (mặc định `"kho_hang.csv"`)
     * `FILE_DB` (mặc định `"kho_hang_prod.db"`)
     * `FILE_LOG` (mặc định `"kho_hang_final.log"`)
   - Khai báo 2 hằng số: `SO_LAN_THU = 3`, `GIAY_CHO = 1`.
   - Cấu hình `logging.basicConfig(...)` ngay đầu file (`level=logging.INFO`, `encoding="utf-8"`,
     format `%(asctime)s|%(levelname)s|%(message)s`).

2. Bọc khối nạp SQLite trong vòng lặp Retry `for lan in range(1, SO_LAN_THU + 1):`:
   - Đặt `conn = None` ngay trong vòng `for` (trước `try:`).
   - Trong `try:`:
     * Mở `sqlite3.connect(FILE_DB)`, tạo bảng `kho_hang` (nếu chưa có), `DELETE FROM kho_hang`,
       chạy Generator `doc_file_csv(FILE_CSV)` để `INSERT` bằng Placeholder `?`, `conn.commit()`.
     * Ghi `logging.info(f"Lần {lan}: Nạp dữ liệu thành công!")`.
     * Gọi `break` để thoát vòng lặp ngay khi thành công.
   - Trong `except Exception as e:`:
     * Ghi `logging.error(f"Lần {lan}/{SO_LAN_THU} thất bại: {e}")`.
     * Nếu `lan < SO_LAN_THU`: ghi `logging.warning(...)` và gọi `time.sleep(GIAY_CHO)`.
     * Ngược lại (`else:`): ghi `logging.critical("Pipeline dừng hẳn sau khi thử lại thất bại!")`.
   - Trong `finally:`:
     * Kiểm tra `if conn:`: gọi `conn.close()` và ghi `logging.info("Đã đóng kết nối DB an toàn.")`.

3. Chạy kiểm chứng 2 kịch bản trên PowerShell (nhớ `cd` vào `du_an_chi_tieu`):
   - Kịch bản 1 (Thành công):
     `python .\32_nac5_retry_finally.py`
   - Kịch bản 2 (Thất bại đủ 3 lần — KHÔNG sửa file `.py`):
     `$env:FILE_CSV="khong_ton_tai.csv"; python .\32_nac5_retry_finally.py`
     *(Xong nhớ xóa biến tạm: `Remove-Item Env:FILE_CSV`).*

Mục tiêu kết quả trong file `kho_hang_final.log`:
- Sau Kịch bản 1:
  * Chỉ chạy đúng **1 lần** (`Lần 1: Nạp dữ liệu thành công!`), nạp đủ **6 dòng sạch**.
  * Ngay sau `break`, vẫn có dòng `INFO|Đã đóng kết nối DB an toàn.` (chứng minh `finally` chạy cả khi gặp `break`).
- Sau Kịch bản 2:
  * Có đúng **3 dòng `ERROR`** (Lần 1/3, Lần 2/3, Lần 3/3), **2 dòng `WARNING`** chờ 1 giây giữa các lần (mốc thời gian cách nhau ~1 giây), và **1 dòng `CRITICAL`** ở cuối.
  * Sau **mỗi lần thất bại** (cả 3 lần), đều có dòng `INFO|Đã đóng kết nối DB an toàn.` (không rò rỉ kết nối).
"""
import csv
import logging
import sqlite3
import os
import time

THU_MUC_GOC=os.path.dirname(os.path.abspath(__file__))
FILE_CSV=os.getenv("FILE_CSV",os.path.join(THU_MUC_GOC,"kho_hang.csv"))
FILE_DB=os.getenv("FILE_DB",os.path.join(THU_MUC_GOC,"kho_hang_prod123.db"))
FILE_LOG=os.getenv("FILE_LOG",os.path.join(THU_MUC_GOC,"kho_hang_final123.log"))
SO_LAN_THU = 3
GIAY_CHO = 1

logging.basicConfig(
    filename=FILE_LOG,
    encoding="utf-8",
    level=logging.INFO,
    format="%(asctime)s|%(levelname)s|%(message)s"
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


for lan in range(1, SO_LAN_THU+1):
    conn=None
    try:
        conn=sqlite3.connect(FILE_DB)
        cur=conn.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS kho_hang (
                ten_hang text,
                ton_kho integer,
                gia integer    ) 
        """)
        cur.execute("delete from kho_hang")
        sql="insert into kho_hang (ten_hang, ton_kho, gia) values(?,?,?)"
        for dong in doc_file_csv(FILE_CSV):
            cur.execute(sql, dong)
        conn.commit()
        logging.info(f"Lần {lan}: Nạp dữ liệu thành công!")
        break
    except Exception as e:
        logging.error(f"Lần {lan}/{SO_LAN_THU} thất bại: {e}")
        if lan<SO_LAN_THU:
            logging.warning(f"Chờ {GIAY_CHO} giây rồi thử lại...")
            time.sleep(GIAY_CHO)
        else:
            logging.critical("Pipeline dừng hẳn sau khi thử lại thất bại!")
    finally:
        if conn:
            conn.close()
            logging.info("Đã đóng kết nối DB an toàn.")