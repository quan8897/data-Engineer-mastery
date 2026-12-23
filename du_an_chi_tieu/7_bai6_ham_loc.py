def la_dong_sach(dong):
    dong_dl=dong.strip().split(",")
    try:
        cot_so_tien=dong_dl[2].strip()# giá trị có thể lỗi
        return cot_so_tien.isdigit() # hàm .isdigit() trả ra giá trị kiểu boolean
    except IndexError:
        return False

with open("chi_tieu.csv", mode="r", encoding="utf-8") as f:
    header=f.readline()
    for dong in f:
        if la_dong_sach(dong):
            print("SACH:", dong.strip())
        else:
            print("Lỗi:", dong.strip())