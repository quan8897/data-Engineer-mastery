import csv

def la_dong_sach(dong: dict):
    if None in dong or None in dong.values():
        return False
    elif dong["ngay"].strip()=="" or dong["khoan"].strip()=="":
        return False
    elif dong["so_tien"].strip().isdigit() and int(dong["so_tien"])==0:
        return False
    else:
        return dong["so_tien"].strip().isdigit()

with open("chi_tieu.csv", mode="r", encoding="utf-8", newline="") as f_doc,\
    open ("chi_tieu_sach_v3.csv", mode="w", encoding="utf-8", newline="") as f_ghi_sach,\
    open ("chi_tieu_loi_v3.csv", mode="w", encoding="utf-8", newline="") as f_ghi_loi,\
    open ("chi_tieu_trung_v3.csv", mode="w", encoding="utf-8", newline="") as f_ghi_trung:
    bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
    cot_du_lieu=["ngay","khoan","so_tien"]
    bo_ghi_sach=csv.DictWriter(f_ghi_sach, fieldnames=cot_du_lieu)
    bo_ghi_loi=csv.DictWriter(f_ghi_loi, fieldnames=cot_du_lieu, extrasaction="ignore")
    bo_ghi_trung=csv.DictWriter(f_ghi_trung, fieldnames=cot_du_lieu)
    bo_ghi_sach.writeheader()
    bo_ghi_loi.writeheader()
    bo_ghi_trung.writeheader()
    dong_ton_tai=set()
    # khóa dòng để chuyển dữ liệu dict sang tuple trước khi đối sánh với set()
    for dong in bo_doc:
        if la_dong_sach(dong):
            dong_khoa=(dong["ngay"].strip(), dong["khoan"].strip(), dong["so_tien"].strip())
            if dong_khoa in dong_ton_tai:
                print("dong__trung", dong)
                bo_ghi_trung.writerow(dong)
            else:
                dong_ton_tai.add(dong_khoa)
                print ("dong_sach",dong)
                bo_ghi_sach.writerow(dong)

        else:
            print("dong_ban", dong)
            bo_ghi_loi.writerow(dong)

