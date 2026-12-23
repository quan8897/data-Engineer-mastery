'''
Bài tập áp dụng Mục 3.2B (nâng cấp pipeline Nấc 3)

Bước 1 (Ca biên): Mở chi_tieu.csv, thêm 1 dòng 
sạch có dấu phẩy trong ngoặc kép: 
28/11/2026,"ăn sáng, uống cà phê",50000 
Và bạn tự nghĩ thêm 3 dòng dữ liệu bẩn mới 
cho vào file, tự đoán trước xem từng dòng 
sẽ đi vào file sạch hay file lỗi.
1000, 2000, 3000 file_sach
0, 0, 0 file_lỗi
ăn sáng, 27/11/2026, 40000 file_sạch
Bước 2 (Code mới): Tạo file du_an_chi_tieu/14_nac3_csv.py, 
viết lại pipeline lọc và ghi ra 2 file 
chi_tieu_sach_v2.csv và chi_tieu_loi_v2.csv:
Dùng csv.DictReader để đọc (không dùng .split(",") nữa).
Viết lại hàm la_dong_sach(dong) nhận vào dict 
(nhớ dùng None in dong và None in dong.values() 
để chặn dư/thiếu cột trước khi gọi .strip()).
Dùng csv.DictWriter để ghi 
(riêng bo_ghi_loi thêm extrasaction="ignore" 
để ghi được dòng dư cột sang file lỗi mà không 
sập ValueError).
Vẫn giữ bước khử trùng lặp 
(nếu gặp lỗi khi bỏ dict vào set, cứ đọc kỹ thông báo
 lỗi rồi báo mình nhé!).
 ---------------------------kiến thức-------

Các bước chính

• Mở file đúng cách: Dùng mode="w" để ghi mới (hoặc mode="a" để ghi nối thêm), encoding="utf-8" để không lỗi tiếng Việt, và newline="" để tránh dòng trống thừa trên Windows.
• Khởi tạo DictWriter: Truyền file và fieldnames (danh sách key quyết định thứ tự cột).
• Ghi key (tiêu đề): Gọi writer.writeheader() trước khi ghi dữ liệu.
• Ghi giá trị: Dùng writer.writerow(dict_don) cho 1 dòng hoặc writer.writerows(danh_sach_dict) cho nhiều dòng.

Lưu ý khi dữ liệu lệch key

• Thiếu key trong dict: Mặc định ghi rỗng, hoặc dùng restval="N/A" khi tạo DictWriter để điền giá trị thay thế.
• Thừa key không nằm trong fieldnames: Mặc định báo ValueError; có thể đặt extrasaction="ignore" để bỏ qua key thừa.
'''
import csv
def la_dong_sach(dong: dict):
    if None in dong or None in dong.values(): 
        return False
    elif dong["ngay"].strip()=="" or dong["khoan"].strip()=="":
        return False
    elif dong["so_tien"].strip().isdigit() and int(dong["so_tien"])==0:
        return False 
    else:
        return dong["so_tien"].strip().isdigit()
with open("chi_tieu.csv", mode="r", encoding="utf-8", newline="") as f_doc,\
    open("chi_tieu_sach_v2.csv", mode="w", encoding="utf-8", newline="") as f_ghi_sach,\
    open("chi_tieu_loi_v2.csv", mode="w", encoding="utf-8", newline="") as f_ghi_loi:
    bo_doc=csv.DictReader(f_doc, skipinitialspace=True)
    fieldnames = ["ngay", "khoan", "so_tien"]# xác định các key có trong bảng dữ liệu
    bo_ghi_sach=csv.DictWriter(f_ghi_sach, fieldnames=fieldnames)
    bo_ghi_loi=csv.DictWriter(f_ghi_loi, fieldnames=fieldnames, extrasaction="ignore")
    bo_ghi_sach.writeheader()
    bo_ghi_loi.writeheader()
    da_ton_tai=set()
    for dong in bo_doc:
        if la_dong_sach(dong):
            khoa_dong=(dong["ngay"].strip(), dong["khoan"].strip(), dong["so_tien"].strip())
            if khoa_dong in da_ton_tai:
                print("dong_trung")
                continue
            else: 
                da_ton_tai.add(khoa_dong)
                print("dòng sạch", dong)
                bo_ghi_sach.writerow(dong)
        else:
            print("dòng bẩn", dong)
            bo_ghi_loi.writerow(dong)
