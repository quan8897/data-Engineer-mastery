'''Viết hàm la_dong_sach(dong: dict) 
áp dụng đúng Phễu 5 bước 
(không elif/else, không lặp .strip()).
Viết hàm Generator doc_dong_sach(ten_file): 
mở ten_file bằng csv.DictReader, 
dùng la_dong_sach và set khử trùng → 
gặp dòng sạch mới thì yield ra ngoài 
(nhớ gọt .strip() sạch cả 3 giá trị 
trong dict trước khi yield).
Bên ngoài hàm, mở chi_tieu_sach_v4.csv 
bằng csv.DictWriter, chạy for dong in 
doc_dong_sach("chi_tieu.csv"): 
để ghi từng dòng sạch ra file.'''


import csv

def la_dong_sach(dong: dict):
    if None in dong or None in dong.values():#nhiều dấu , hơn hoặc ít dấu phẩy hơn
        return False
    ngay=dong["ngay"].strip()
    khoan=dong["khoan"].strip()
    so_tien=dong["so_tien"].strip()
    if ngay=="" or khoan=="":
        return False
    elif so_tien.isdigit() and int(so_tien)<=0:
        return False
    elif ngay.isdigit() or khoan.isdigit():
        return False
    else:
        return so_tien.isdigit()    

def doc_dong_sach(ten_file):
    with open(ten_file, mode="r", encoding="utf-8", newline="") as f_doc:
        bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
        dong_da_gap=set()
        for dong in bo_doc:
            if la_dong_sach(dong):
                dong_khoa=(dong["ngay"].strip(), dong["khoan"].strip(), dong["so_tien"].strip())
                if dong_khoa in dong_da_gap:
                    continue
                else:
                    print("dong_sach", dong)
                    dong_da_gap.add(dong_khoa)
                    dong={"ngay":dong["ngay"].strip(), "khoan":dong["khoan"].strip(), "so_tien":dong["so_tien"].strip()}
                    yield dong

with open("chi_tieu_sach_v4.csv", mode="w", encoding="utf-8", newline="") as f_ghi:
    fieldnames=["ngay", "khoan", "so_tien"]
    bo_ghi_sach=csv.DictWriter(f_ghi, fieldnames=fieldnames)
    bo_ghi_sach.writeheader()
    for dong in doc_dong_sach("chi_tieu.csv"):
        bo_ghi_sach.writerow(dong)