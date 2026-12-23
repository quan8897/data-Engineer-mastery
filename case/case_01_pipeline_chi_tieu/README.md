# Tên dự án: tạo pipeline cho dự án chi tiêu
## 1. pipeline này có gì?
-    import các thư viện
    1. cấu hình và logging (nấc 5)
    2. Đọc & Lọc bằng Generator (Nấc 1–3.)
    3. Nạp SQLite + Index + Báo cáo (Nấc 4):
    4. Kiểm chứng từ thư mục gốc
- pipeline trên thực hiện việc quét dữ liệu từ file csv qua đường dẫn tuyệt đối, đảm bảo việc linh hoạt khi chạy, sau đó transform dữ liệu bẩn trong csv thành dữ liệu sạch và lưu trữ vào database sử dụng sqlite3, kết hợp với logging để ghi log toàn bộ quá trình diễn ra của pipeline, ngoài ra có thể thực hiện phân tích, báo cáo kết quả từ dữ liệu sạch được ghi vào trong db, tất cả đã được ghi trong log
# 2.cách chạy
chạy lần lượt để test
```python .\case\case_01_pipeline_chi_tieu\pipeline.py```
```$env:FILE_CSV="khong_ton_tai.csv"``` 
```python.\case\case_01_pipeline_chi_tieu\pipeline.py```
```Remove-Item Env:FILE_CSV```
## lưu ý khi chạy tự động
# 3. Lỗi hay gặp:
- bẫy laptop dùng pin trên Task Scheduler (bỏ tick AC power trong tab Conditions)

Phải truyền đường dẫn tuyệt đối cho thư mục cần quét.
## các file có trong thư mục dự án mini
`pipeline.py`, file chính dự án pipeline
`chi_tieu.csv`, file csv thô
kết quả sau transform : `chi_tieu.db` cơ sở dữ liệu lưu trữ dữ liệu sạch, `pipeline.log` log hệ thống

# đề bài:
Tạo thư mục & viết cases/case_01_pipeline_chi_tieu/pipeline.py

Bạn tự tạo thư mục cases\case_01_pipeline_chi_tieu\, copy chi_tieu.csv sang đó, rồi tạo file pipeline.py gom trọn 5 Nấc (không thêm cú pháp mới, chỉ lắp gọn gàng những thứ bạn đã tự tay làm được):

Cấu hình & Logging (Nấc 5): THU_MUC_GOC (os.path.abspath(__file__)), os.path.join + os.getenv cho FILE_CSV ("chi_tieu.csv"), FILE_DB ("chi_tieu.db"), FILE_LOG ("pipeline.log"), SO_LAN_THU = 3, GIAY_CHO = 1, logging.basicConfig đầu file (không print).
Đọc & Lọc bằng Generator (Nấc 1–3): la_dong_sach(dong) (lọc None, rỗng, .isdigit(), int(so_tien) > 0) + doc_file_csv(ten_file) (csv.DictReader, skipinitialspace=True, set khử trùng, yield, đếm tổng kết sạch/bẩn/trùng).
Nạp SQLite + Index + Báo cáo (Nấc 4): Trong vòng Retry + conn = None + try / except / finally:
CREATE TABLE IF NOT EXISTS chi_tieu(ngay TEXT, khoan TEXT, so_tien INTEGER)
CREATE INDEX IF NOT EXISTS idx_khoan ON chi_tieu(khoan) (ôn lại Nấc 4.3!)
DELETE FROM chi_tieu (Idempotent) → INSERT dùng ? → conn.commit().
Truy vấn báo cáo tổng chi theo từng khoan (SELECT khoan, SUM(so_tien) FROM chi_tieu GROUP BY khoan) rồi ghi kết quả ra logging.info(...).
Kiểm chứng từ thư mục gốc data-Engineer-mastery:
Kịch bản 1: python .\cases\case_01_pipeline_chi_tieu\pipeline.py (không mọc file lạ ở thư mục gốc, log báo nạp sạch + tổng chi theo khoản + đóng DB).
Kịch bản 2: đổi $env:FILE_CSV="khong_ton_tai.csv" chạy thử 3 lần + CRITICAL + đóng DB cả 3 lần (xong nhớ Remove-Item Env:FILE_CSV).

cases/
└── case_01_pipeline_chi_tieu/
    ├── chi_tieu.csv        ← Copy từ du_an_chi_tieu/chi_tieu.csv sang
    ├── pipeline.py         ← 1 file hoàn chỉnh gom đủ 5 Nấc
    └── README.md           ← 10 dòng tự viết: cách chạy & 2 bẫy Task Scheduler