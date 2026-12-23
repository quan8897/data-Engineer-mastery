'''
Bạn tạo file mới du_an_chi_tieu/12_on_tap_03_12.py, 
tự gõ và chạy 2 yêu cầu ngắn sau:
Ghi file Idempotent: Mở chi_tieu.csv, 
lọc dòng sạch/lỗi (đủ ca biên đã học) và 
ghi ra 2 file riêng sao cho chạy lại 5 lần 
nội dung vẫn y hệt lần đầu.
Tra cứu dict an toàn: 
Tạo 1 dict đại diện cho 1 dòng chi tiêu 
(gồm 3 khóa: "ngay", "khoan", "so_tien"), 
sau đó lấy giá trị của khóa "ghi_chu" 
(không tồn tại) sao cho không bị sập vì KeyError 
và in ra mặc định "khong co".'''

def la_dong_sach(dong_chuan):
    dong_theo_cot=dong_chuan.split(",")
    if dong_chuan=="": 
        return False
    elif len(dong_theo_cot)!=3: 
        return False
    elif dong_theo_cot[0].strip()=="" or dong_theo_cot[1].strip()=="": 
        return False
    elif dong_theo_cot[2].strip().isdigit() and int(dong_theo_cot[2].strip())==0:
        return False
    else:
        return dong_theo_cot[2].strip().isdigit()
with open("chi_tieu.csv", mode="r", encoding="utf-8") as f_doc, \
    open("chi_tieu_loi1.csv", mode="w", encoding="utf-8") as f_ghi_loi,\
    open("chi_tieu_sach1.csv", mode="w", encoding="utf-8") as f_ghi_sach:
    header=f_doc.readline()
    f_ghi_loi.write(header)
    f_ghi_sach.write(header)
    set_loai_bo_trung_lap=set()
    for dong in f_doc:
        dong_chuan=dong.strip()
        if dong_chuan=="":
            continue
        # loại bỏ toàn bộ trùng lặp
        if dong_chuan in set_loai_bo_trung_lap:
            continue
        else:
            set_loai_bo_trung_lap.add(dong_chuan)
        if la_dong_sach(dong_chuan):
            f_ghi_sach.write(dong_chuan+ "\n")
        else:
            f_ghi_loi.write(dong_chuan+ "\n")
ten_cot={"ngay":"", "khoan": "","so_tien":""}
print (ten_cot.get("ghi_chu", "khong co"))