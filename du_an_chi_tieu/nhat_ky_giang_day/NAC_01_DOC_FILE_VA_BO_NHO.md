# 📘 NHẬT KÝ DẪN DẮT & GIÁO TRÌNH THỰC HÀNH — NẤC 1: ĐỌC FILE, IN TỪNG DÒNG

> **Ngày học:** 2026-11-26 | **Dự án xương sống:** Quản lý chi tiêu (`chi_tieu.csv`) | **Trạng thái:** ⏳ Chờ ôn mốc 1–3–7 ngày  
> **⚠️ Lưu ý khi ôn:** File này chứa sẵn đáp án — **KHÔNG mở file này** khi đang làm bài kiểm tra ôn tập!  
> **Mục tiêu:** Từ người chưa quen cú pháp Python → tự tay viết chương trình đọc file CSV từng dòng tiết kiệm RAM từ file trống.  
> **Lý thuyết kết nối:** Đọc ghi đĩa cứng (Disk) ↔ Bộ nhớ (RAM), cấu trúc CSV, và phân quyền `chmod`.

---

## 1. Bối cảnh & Điểm khởi đầu (Ôn trước, học mới sau)
- **Ôn điểm yếu `chmod`:**
  - *Câu hỏi mở:* `chmod 750 chi_tieu.csv` là gì?
  - *Điểm cần lưu ý sư phạm:* Học viên nhớ đúng kết quả (`rwx`, `r-x`, `---`) nhưng cần giải thích cách cộng từ gốc (`r=4, w=2, x=1`).
  - *Thắc mắc thực tế của học viên:* *"Quyền `x` có giá trị gì trong thư mục, có thêm/sửa/xóa file được không?"*
  - *Phép so sánh gỡ rối (Căn phòng hồ sơ):* `r` = nhìn qua kính thấy danh sách tên file (`ls`); `x` = mở cửa bước chân vào phòng (`cd`) — **một mình `x` không thêm/xóa được**; `w + x` = thêm/xóa/đổi tên file trong phòng.
  - *Đổi đề chốt đạt:* `chmod 640` (`4+2=6`, `4`, `0`) → **Đạt!**

---

## 2. Bước chuẩn bị dữ liệu — Lỗi thực tế #1 (Cấu trúc CSV)
- **Đề bài:** Tự tạo `du_an_chi_tieu/chi_tieu.csv` có 3 cột `ngay,khoan,so_tien` và cố ý gài vài dòng lỗi.
- **Lỗi học viên gặp ở lần 1:**
  ```csv
  ngay,khoan,so_tien
  26/11/2026, ăn sáng, 30.000đ; 26/11/2026, mua sắm quần áo, 500000đ; 25/11/2026, kham benh, 1000000
  ```
- **Cách dẫn dắt:** Ví CSV như bảng Excel bỏ đường kẻ — **Delimiter** (`,`) ngăn cách **cột**, **Newline** (`Enter`) ngăn cách **hàng**. Gộp chung 1 dòng sẽ làm Python hiểu nhầm cả 3 khoản là 1 hàng 9 cột.
- **Kết quả sau tự sửa:** Học viên tách mỗi khoản xuống 1 dòng riêng, giữ lại các dòng bẩn cực thực tế (`30.000đ`, `500000đ`, `40000ls`).

---

## 3. Khái niệm 1: Biến (`Variable`), `String`, `Integer` & Tập đọc lỗi (`TypeError`)
- **Kiểm tra đầu vào (Bản rút gọn):** Học viên đoán đúng đoạn code gán lại `gia = 30000` → `gia = 50000` sẽ in `50000`.
- **Phép so sánh:** Biến là **nhãn tên dán lên chiếc hộp** trong RAM. Phân biệt `"30000"` (`String` — ghép chữ thành `"3000050000"`) vs `30000` (`Integer` — cộng số thành `80000`).
- **Mini Exercise (`bai1_bien.py`):** Học viên tự tạo file trống, lưu tên file và số tiền vào 2 biến, in ra thành công.
- **Cố ý làm hỏng để tập sửa (Lỗi thực tế #2):**
  - Thử cộng `String + Integer` → Python báo: `TypeError: can only concatenate str (not "int") to str`.
  - *Bài học rút ra:* Không thể nối (`concatenate`) trực tiếp số vào chữ; phải đổi số thành chữ bằng `str(...)` hoặc truyền 2 tham số cách nhau bởi dấu phẩy vào `print("...", bien_so)`.

---

## 4. Khái niệm 2: Mở & đọc file từ đĩa với `with open()`
- **Bản chất & phép so sánh:** File nằm trên ổ cứng (Disk), Python chạy trên RAM. `open()` mở cánh cửa nối tới file; `with` giống **cửa tự khép phòng máy lạnh** — tự đóng file khi xong hoặc khi có lỗi.
- **Gắn lý thuyết Đọc ghi đĩa ↔ RAM:**
  - `f.read()`: đổ nguyên file 50 GB lên 8 GB RAM → tràn RAM (OOM).
  - `f.readline()`: kéo đúng 1 dòng lên RAM, xử lý xong giải phóng rồi đọc tiếp.
- **Lỗi tư duy học viên gặp (#3) & cách sửa:**
  - Học viên hiểu đúng `with` giải phóng tài nguyên khi gặp lỗi, nhưng nhầm tưởng `with` sẽ *"tự chạy lại"*.
  - *Hiệu đính:* `with` **chỉ đóng file an toàn** rồi chương trình vẫn báo lỗi và dừng. Tự chạy lại (**Retry**) là việc của Airflow hoặc logic khác.
- **Mini Exercise (`bai2_doc_file.py`):**
  - Học viên tự viết code đọc 2 dòng đầu của `chi_tieu.csv` với `encoding="utf-8"` → chạy đúng, không lỗi font tiếng Việt.
- **Phát hiện thực tế #4 (Dòng trống thừa):**
  - Kết quả in bị cách 1 dòng trống vì `readline()` đọc luôn ký tự `Newline` (`\n`) cuối dòng, cộng thêm `print()` tự xuống dòng lần 2.
  - Học viên tự chủ động thêm `.strip()` để cắt sạch `\n` thừa!

---

## 5. Khái niệm 3: Vòng lặp `for` (`Loop`) & Hoàn thiện Nấc 1
- **Lý do tồn tại:** Không thể gõ tay `dong_1`, `dong_2`... cho file 1 triệu dòng.
- **Lỗi tư duy học viên gặp (#5) & cách sửa:**
  - Trong `for so in [1, 2, 3]:`, học viên gọi `so` là *"chỉ mục"* (index 0, 1, 2).
  - *Hiệu đính bằng ví dụ chữ:* `for qua in ["cam", "xoai"]:` → biến `qua` giữ **chính giá trị phần tử** (`"cam"`, `"xoai"`), không phải vị trí số 0, 1.
  - Khi lặp trực tiếp `for dong in f:`, bên dưới Python **đọc đĩa theo từng khối đệm (`Buffer`, thường ~8 KB/lần)** để giảm số lần truy cập ổ cứng chậm chạp, rồi mới cắt từng dòng từ vùng đệm trên RAM đưa cho vòng lặp `for` → vừa nhanh vừa không nạp cả file 50 GB vào RAM!
- **Lưu ý về biến đếm `dem`:** Trong `nac1_doc_file.py`, `dem` đang đếm **tổng số dòng vật lý** (tính cả dòng tiêu đề `Header` và dòng trống), chưa phải số bản ghi dữ liệu thực.
- **Thử thách đổi đề (Biến đếm `dem`) & Code hoàn chỉnh học viên tự viết (`nac1_doc_file.py`):**
  ```python
  with open("chi_tieu.csv", mode="r", encoding="utf-8") as f:
      dem = 0
      for dong in f:
          print(dong.strip())
          dem += 1
      print("so dong trong file la:", dem)
  ```
- **Câu hỏi đào sâu xuất sắc của học viên (#6):**
  - *"Đặt `print(dem)` ngang hàng `for` (trong `with`) vs ngang hàng `with` (ngoài `with`) khác nhau gì, có lợi ích gì?"*
  - *Giải đáp Production:* Đưa `print` ra ngoài `with` để **đóng file sớm nhất có thể** — tránh giữ khóa file (File Lock trên Windows chặn tiến trình khác), tránh cạn giới hạn File Descriptor khi xử lý hàng nghìn file, và tách bạch rõ phần đọc ổ cứng vs xử lý trên RAM.

---

## 6. Sổ từ Tiếng Anh chuyên ngành đã học ở Nấc 1
| Từ | IPA | Nghĩa đen | Nghĩa kỹ thuật |
|---|---|---|---|
| **Delimiter** | /dɪˈlɪm.ɪ.tər/ | Dấu phân ranh | Ký tự tách các cột (vd: dấu `,` trong CSV) |
| **Newline** | /ˈnjuː.laɪn/ | Dòng mới | Ký tự xuống dòng (`\n`) kết thúc 1 hàng dữ liệu |
| **Variable** | /ˈveə.ri.ə.bəl/ | Thứ thay đổi được | Tên nhãn gắn vào giá trị trong RAM |
| **String** | /strɪŋ/ | Sợi dây / Chuỗi | Kiểu dữ liệu văn bản trong ngoặc kép `"..."` |
| **Integer** | /ˈɪn.tɪ.dʒər/ | Số nguyên | Kiểu dữ liệu số nguyên dùng để tính toán |
| **Concatenate** | /kɒnˈkæt.ə.neɪt/ | Nối móc xích | Ghép 2 chuỗi văn bản (`str`) lại với nhau |
| **Mode** | /məʊd/ | Chế độ | Kiểu mở file (`"r"` đọc, `"w"` ghi đè) |
| **Encoding** | /ɪnˈkəʊ.dɪŋ/ | Bảng mã ký tự | Quy tắc chuyển chữ có dấu thành byte (`"utf-8"`) |
| **Loop** | /luːp/ | Vòng tròn khép kín | Cấu trúc lặp lại hành động cho từng phần tử |
