with open("chi_tieu.csv", mode="r", encoding='utf-8') as f:
    header=f.readline()
    for dong in f:
        cac_cot=dong.strip().split(",")
        try:
            so_tien=cac_cot[2].strip() #đây là cột có nguy cơ văng lỗi
            if so_tien.isdigit():
                print(so_tien+" là dữ liệu sạch")
            else:
                print(so_tien+" là dữ liệu lỗi")
        except IndexError:
            print(dong.strip(),">>> thiếu cột số tiền")