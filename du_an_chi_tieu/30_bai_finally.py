import sqlite3

conn=None
try:
    conn=sqlite3.connect("thu_muc_ao/test.db")
    open("khong_co.csv")
except Exception as e:
    print(f"lỗi {e}")
finally:
    if conn:
        conn.close()
        print("đã đóng kết nối DB an toàn")