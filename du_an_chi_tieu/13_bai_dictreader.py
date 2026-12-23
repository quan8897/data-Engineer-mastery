import csv
with open("chi_tieu.csv", mode="r", encoding="utf-8", newline="") as f:
    bo_doc = csv.DictReader(f, skipinitialspace=True)
    for dong in bo_doc:
        print(dong)