'''Đọc chi_tieu.csv, bỏ qua dòng 
trống và dòng trùng (như Nấc 2).
Mở 2 file đích ở chế độ mode="w":
chi_tieu_sach.csv: ghi dòng tiêu đề (Header) 
và các dòng sạch (nhớ \n cuối mỗi dòng!).
chi_tieu_loi.csv (Quarantine): ghi dòng tiêu đề 
và các dòng lỗi.
Chạy python 10_nac3_ghi_file.py 2 lần liên tiếp,
 rồi mở 2 file vừa sinh ra kiểm tra xem có bị dính 
 dòng hay bị nhân đôi dòng không.'''
def la_dong_sach(dong_chuan):
    dulieu_theo_cot=dong_chuan.split(",")
    if dong_chuan=="":
        return False
    elif  len(dulieu_theo_cot)!=3:
        return False
    elif dulieu_theo_cot[0].strip()=="" or dulieu_theo_cot[1].strip()=="":
        return False
    elif dulieu_theo_cot[2].strip().isdigit() and int(dulieu_theo_cot[2].strip())==0:
        return False
    else:
        return dulieu_theo_cot[2].strip().isdigit()

with open ("chi_tieu.csv", mode="r", encoding="utf-8") as f_doc,\
    open("chi_tieu_loi.csv", mode="w", encoding="utf-8") as f_ghi_loi,\
    open("chi_tieu_sach.csv", mode="w", encoding="utf-8") as f_ghi_sach:
    header=f_doc.readline()
    f_ghi_sach.write(header)
    f_ghi_loi.write(header)
    set_dong_chuan=set()
    for dong in f_doc:
        dong_chuan=dong.strip()
        if dong_chuan=="":
            continue
        if la_dong_sach (dong_chuan):
            if dong_chuan in set_dong_chuan:
                continue
            else:
                set_dong_chuan.add(dong_chuan)
                f_ghi_sach.write(dong_chuan+ "\n")
        else:
            f_ghi_loi.write(dong_chuan+ "\n")
