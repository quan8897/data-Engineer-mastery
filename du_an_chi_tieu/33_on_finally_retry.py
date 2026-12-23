import os
import sqlite3
import logging

import time
# cấu hình đầu file
FILE_DB=os.getenv("FILE_DB", "test_retry.db")
FILE_NGUON=os.getenv("FILE_NGUON", "chi_tieu.csv")
FILE_LOG=os.getenv("FILE_LOG", "on_retry.log")
SO_LAN_THU=3
GIAY_CHO=1

# Cấu hình logging
logging.basicConfig(
    filename=FILE_LOG,
    encoding="utf-8",
    level=logging.INFO,
    format="%(asctime)s|%(levelname)s|%(message)s"
)

for lan in range(1, SO_LAN_THU+1):
    conn=None
    try:
        conn=sqlite3.connect(FILE_DB)
        with open(FILE_NGUON, mode="r", encoding="utf-8") as f_doc:
            dong=f_doc.readline()
        logging.info(f"đọc dòng thứ {lan} thành công {dong.strip()}")
        break
    except Exception as e: 
        if lan <SO_LAN_THU:
            logging.warning((f"lỗi lần {lan}: {e} chờ {GIAY_CHO} giây"))
            time.sleep(GIAY_CHO)
        else:
            logging.critical(f"lần chạy cuối số {lan}: lỗi {e}")
    finally:
        if conn:
            conn.close()
            logging.info("đã đóng kết nối")