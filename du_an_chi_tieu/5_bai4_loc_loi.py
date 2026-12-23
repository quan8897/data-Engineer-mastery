with open("chi_tieu.csv", mode="r", encoding='utf-8') as f:
    header=f.readline()
    for dong in f:
        cac_cot=dong.strip().split(",")
        so_tien=cac_cot[2].strip()
        if so_tien.isdigit():
            print(so_tien+" là dữ liệu sạch")
        else:
            print(so_tien+" là dữ liệu lỗi")
        