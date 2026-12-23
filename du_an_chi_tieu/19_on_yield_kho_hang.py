'''Bài ôn 10 phút: du_an_chi_tieu/19_on_yield_kho_hang.py
Viết hàm la_dong_sach(dong: dict) 
theo đúng Phễu 5 bước (Guard Clauses) 
— không dùng elif hay else, gán .strip() 
1 lần cho ten, ton, gia sau khi đã 
chặn None, chặn ten == "", 
chặn không phải số nguyên (ton >= 0, gia > 0), 
cuối hàm return True.
Viết hàm Generator doc_hang_sach(ten_file): 
mở file đủ encoding="utf-8", newline="", 
đọc bằng csv.DictReader(..., skipinitialspace=True), 
khử trùng bằng set + tuple, 
rồi yield ra từng dict đã gọt sạch .strip() cả 3 cột.
Bên ngoài hàm, mở kho_hang_sach_v2.csv 
bằng csv.DictWriter (Fail-Fast, không extrasaction="ignore"), 
chạy for hang in doc_hang_sach("kho_hang.csv"): để ghi từng dòng sạch.'''

import csv

def la_dong_sach(dong: dict):
    if None in dong or None in dong.values():
        return False
    ten_hang=dong["ten_hang"].strip()
    ton_kho=dong["ton_kho"].strip()
    gia=dong["gia"].strip()
    if ten_hang=="":
        return False
    if not gia.isdigit() or not ton_kho.isdigit(): 
        return False
    if int(gia)<=0: 
        return False
    return True

def doc_dong_sach(ten_file):
    with open(ten_file, mode="r", encoding="utf-8", newline="") as f_doc:
        bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
        dong_da_gap=set()
        for dong in bo_doc:
            if la_dong_sach(dong):
                dong_khoa=(dong["ten_hang"].strip(), dong["ton_kho"].strip(), dong["gia"].strip())
                if dong_khoa in dong_da_gap:
                    continue
                else:
                    dong_da_gap.add(dong_khoa)
                    dong={"ten_hang":dong["ten_hang"].strip(), "ton_kho":dong["ton_kho"].strip(), "gia":dong["gia"].strip()}
                    yield dong

# ghi dữ liệu sạch vào kho_hang_sach_v2.csv
with open("kho_hang_sach_v2.csv", mode="w", encoding="utf-8", newline="") as f_ghi:
    fieldnames=["ten_hang","ton_kho","gia"]
    bo_ghi=csv.DictWriter(f_ghi, fieldnames=fieldnames)
    bo_ghi.writeheader()
    for dong in doc_dong_sach("kho_hang.csv"):
        print(dong)
        bo_ghi.writerow(dong)
        


    