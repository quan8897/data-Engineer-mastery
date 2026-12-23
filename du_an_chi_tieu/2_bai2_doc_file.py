with open("chi_tieu.csv", mode="r", encoding="utf-8" ) as f:
    dong_1= f.readline()
    dong_2= f.readline()
    print(dong_1.strip())
    print(dong_2.strip())