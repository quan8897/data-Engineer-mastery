with open("chi_tieu.csv", mode="r", encoding="utf-8" ) as f:
    dem=0
    for dong in f:
        print(dong.strip())
        dem+=1
print ("so dong trong file la:",dem)    