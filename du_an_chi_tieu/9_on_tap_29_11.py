'''Mở file bằng with open(...), 
bỏ qua dòng tiêu đề (Header), 
bỏ qua dòng trống (continue) 
và chặn dòng trùng lặp (set).
Viết hàm kiểm tra dòng sạch 
(đủ 3 cột, không cột nào rỗng, số tiền là chữ số và > 0).
Đổi đề nhẹ: Ngoài in tổng số dòng 
đúng / lỗi / trùng sau khi đã đóng file, 
hãy tính và in thêm tong_tien của các dòng đúng 
(không tính dòng trùng).'''
# hàm kiểm tra dòng sạch theo yêu cầu
def ham_KT_dong_sach(dong_sach):
    dong_sach_theo_cot=dong_sach.split(",")
    if dong_sach=="":
        return False
    elif len(dong_sach_theo_cot)!=3:
        return False
    elif dong_sach_theo_cot[0].strip()=="" or dong_sach_theo_cot[1].strip()=="":
        return False
    elif dong_sach_theo_cot[2].strip().isdigit() and int(dong_sach_theo_cot[2].strip())==0:
        return False
    else: return dong_sach_theo_cot[2].strip().isdigit() 

with open("chi_tieu.csv", mode="r", encoding="utf-8") as f:
    header=f.readline()
    tong_tien=0
    so_dong_dung=so_dong_loi=so_dong_trung=0
    ds_dong_dung=set()
    for dong in f:
        dong_sach=dong.strip()
        if (dong_sach==""):continue
        if ham_KT_dong_sach(dong_sach):
            dong_chuan=[cot.strip() for cot in dong_sach.split(",")]
            if tuple(dong_chuan) in ds_dong_dung:
                so_dong_trung+=1
            else:
                so_dong_dung+=1  
                ds_dong_dung.add(tuple(dong_chuan))
        else:
            so_dong_loi+=1
            continue
        print("-----", ds_dong_dung)
#tong_tien = sum(int(item[2]) for item in ds_dong_dung)
for item in ds_dong_dung:
    tong_tien+=int(item[2])
print("so dong dung", so_dong_dung)
print("so dong lỗi", so_dong_loi)
print("so dong trùng", so_dong_trung)
print("tổng: ",tong_tien)

#print("tong tien: ", sum_tien_dong_dung)