
import csv
def la_dong_sach(dong: dict):
    gia=dong["gia"].strip()
    if None in dong or None in dong.values(): 
        return False
    elif dong["ten_hang"].strip()=="":
        return False
    elif gia.isdigit() and int(gia)<=0:
        return False
    else:
        return gia.isdigit() and dong["ton_kho"].strip().isdigit()


with open ("kho_hang.csv", mode="r", encoding="utf-8", newline="") as f_doc,\
    open ("kho_hang_sach.csv", mode="w", encoding="utf-8", newline="") as f_ghi_sach,\
    open("kho_hang_loi.csv", mode="w", encoding="utf-8", newline="") as f_ghi_loi:
    bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
    fieldnames=["ten_hang", "ton_kho", "gia"]
    bo_ghi_sach=csv.DictWriter(f_ghi_sach, fieldnames=fieldnames)
    bo_ghi_loi=csv.DictWriter(f_ghi_loi, fieldnames=fieldnames, extrasaction="ignore")  
    bo_ghi_sach.writeheader()
    bo_ghi_loi.writeheader()
    dong_da_gap=set()
    for dong in bo_doc:
        if la_dong_sach(dong):
            print("dong_sach", dong)
            dong_khoa=(dong["ten_hang"].strip(), dong["ton_kho"].strip(), dong["gia"].strip())
            if dong_khoa in dong_da_gap:
                continue
            else:
                dong_da_gap.add(dong_khoa)
                bo_ghi_sach.writerow(dong)
        else:
            print("dong_loi", dong)
            bo_ghi_loi.writerow(dong)



            
