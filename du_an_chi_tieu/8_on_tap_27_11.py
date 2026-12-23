# hàm để xác định giá trị đưa vào là sạch hay lỗi
def xac_dinh_du_lieu(dong_dl):
    # loại trừ ngoại lệ dòng 1 dòng có nhiều hoặc ít hơn 3 phần tử
    if len(dong_dl) != 3:
        return False
    # loại trừ dòng có số tiền là số nhưng có giá trị bằng 0
    # chú ý trong việc sử dụng int-ép kiểu số nguyên và isdigit()- trả về kết quả true/false
    elif dong_dl[2].strip().isdigit() and int(dong_dl[2].strip())==0:
        return False
    # loại bỏ dòng có phần tử đầu hoặc phần tử thứ 2 có giá trị rỗng
    elif dong_dl[0].strip()=="" or dong_dl[1].strip()=="":
        return False
    else:
        # giá trị quan tâm tại chỉ mục thứ 2 trong list
        cot_gia_tri=dong_dl[2].strip()#dòng có thể mắc lôĩ là cot_gia_tri (số tiền)
        return cot_gia_tri.isdigit()
with open("chi_tieu.csv", mode="r", encoding="utf-8") as f:
    header=f.readline()# khử tiêu đề
    dem_dong_loi=dem_dong_dung=0
    da_gap=set()
    so_dong_trung_lap=0 
    for dong in f:
        dong_sach = dong.strip()
        if (dong_sach==""):continue
        if dong_sach in da_gap: 
            so_dong_trung_lap+=1
            continue
        else: 
            da_gap.add(dong_sach)
        #ngăn cách dòng bởi dấu phẩy loại bỏ dấu cách 2 đầu, tạo list danh sách chứa các phần tử
        # dong_dl là một list
        if xac_dinh_du_lieu(dong_sach.split(",")): 
            dem_dong_dung+=1
            print ("dữ liệu đúng "+ dong_sach)
        else: 
            dem_dong_loi+=1
            print ("dữ liệu sai "+ dong_sach)
print ("so dong lỗi: ", dem_dong_loi)
print ("so dong đúng: ", dem_dong_dung)
print("---------------------")
for i in da_gap:
    print(i)
print (so_dong_trung_lap)

