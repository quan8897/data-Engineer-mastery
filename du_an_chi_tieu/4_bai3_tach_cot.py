with open("chi_tieu.csv", mode="r", encoding='utf-8') as f:
    header=f.readline()
    for dong in f:
        cac_cot=dong.strip().split(",")
        print(cac_cot[2].strip())