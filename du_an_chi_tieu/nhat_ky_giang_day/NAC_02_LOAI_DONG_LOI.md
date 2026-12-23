# 📘 NHẬT KÝ DẪN DẮT & GIÁO TRÌNH THỰC HÀNH — NẤC 2: LOẠI DÒNG LỖI (CHẤT LƯỢNG DỮ LIỆU)

> **Ngày học:** 2026-11-26 | **Dự án xương sống:** Quản lý chi tiêu (`chi_tieu.csv`)  
> **Trạng thái:** ⏳ Chờ ôn mốc 1–3–7 ngày + Cần vá 3 lỗ hổng dữ liệu lọt lưới trước khi lên Nấc 3  
> **⚠️ Lưu ý khi ôn:** File này chứa sẵn đáp án — **KHÔNG mở file này** khi đang làm bài kiểm tra ôn tập!  
> **Lý thuyết kết nối:** Chất lượng dữ liệu (Module 4.2 — `Quarantine` vs `Circuit Breaker`, chống `Silent Data Corruption`).

---

## 1. Ôn lý thuyết trước khi code (Chất lượng dữ liệu)
- **Trao đổi:** Học viên phân biệt tốt **Quarantine** (cách ly dòng lỗi nhỏ lẻ để sửa/chuẩn hóa sau) vs **Circuit Breaker** (ngắt cầu dao dừng hẳn cả pipeline khi lỗi vượt ngưỡng hoặc sai từ khâu thu thập).
- **Hiệu đính nhỏ:** Circuit Breaker là ngắt **toàn bộ pipeline**, không chỉ "ngắt vòng lặp".
- **Nhận định thực chiến của học viên:** Dữ liệu `30.000đ`, `40000ls` là lỗi định dạng lẫn ký tự text vào số nguyên — không được để lọt vào báo cáo tổng chi tiêu.

---

## 2. Mục 2.1 — Tách cột bằng `.split(",")` & `List` (`4_bai3_tach_cot.py`)
- **Bản chất:** Python đọc 1 dòng CSV thành 1 chuỗi dài liền nhau. Phải dùng `.split(",")` cắt theo `Delimiter` (`,`) thành một **`List`** (ngoặc vuông `[...]`), rồi lấy từng cột bằng **`Index`** (Python luôn đếm từ `0`: `[0]` ngày, `[1]` khoản, `[2]` số tiền).
- **Ví dụ đoán kết quả:** `"tao,cam,xoai".split(",")` → ngăn `[1]` là `cam`. Học viên giải thích trơn tru 10/10.
- **Câu hỏi cực sắc của học viên về 2 lớp `.strip()`:**
  - *Thắc mắc:* *"Dòng `dong.strip().split(",")` đã `.strip()` rồi thì tại sao ở dưới `cac_cot[1].strip()` lại phải `.strip()` lần nữa?"*
  - *Giải đáp (cơ chế cắt đầu mút):* `.strip()` **chỉ cắt ở 2 đầu mút ngoài cùng**, không đụng vào dấu cách nằm ở giữa chuỗi.
    1. `dong.strip()` chỉ cắt `\n` cuối dòng → `"Ha Noi, 32, Nang"`.
    2. `.split(",")` cắt thành `["Ha Noi", " 32", " Nang"]` → dấu cách ở giữa lúc này mới biến thành **đầu mút** của phần tử `" 32"`.
    3. `cac_cot[1].strip()` cắt sạch dấu cách ở đầu mút riêng cột đó → `"32"`.
- **Bài tập tự code (`4_bai3_tach_cot.py`):**
  ```python
  with open("chi_tieu.csv", mode="r", encoding='utf-8') as f:
      for dong in f:
          cac_cot = dong.strip().split(",")
          print(cac_cot[2].strip())
  ```

---

## 3. Mục 2.2 — Bỏ qua dòng tiêu đề (`Header`)
- **Vấn đề phát sinh:** Dòng đầu tiên in ra là chữ `so_tien` (tên cột, không phải dữ liệu thật). Nếu không bỏ qua, bộ lọc sẽ báo nhầm dòng tiêu đề là dòng lỗi.
- **Cách giải quyết (dùng lại kiến thức Nấc 1):** Gọi `header = f.readline()` ngay trước vòng `for dong in f:` để con trỏ nhảy qua dòng 1 sang dòng 2. Học viên trả lời chuẩn ngay trong 1 lượt!

---

## 4. Mục 2.3 — Cổng lọc `if / else` & `.isdigit()` (`5_bai4_loc_loi.py`)
- **Thắc mắc của học viên:** *"`.isdigit()` có phải hàm kiểm tra dữ liệu có phải số không?"*
- **Giải đáp:** Kiểm tra toàn bộ ký tự trong chuỗi có phải đều là chữ số `0–9` không (trả về `Boolean`: `True` / `False`). Tiện lợi vì tự chặn luôn chữ (`30.000đ`, `40000ls`), số âm (`-50000` dính dấu `-`), và chuỗi rỗng (`""`).
- **Bài tập tự code (`5_bai4_loc_loi.py`):**
  ```python
  with open("chi_tieu.csv", mode="r", encoding='utf-8') as f:
      header = f.readline()
      for dong in f:
          cac_cot = dong.strip().split(",")
          so_tien = cac_cot[2].strip()
          if so_tien.isdigit():
              print(so_tien + " là dữ liệu sạch")
          else:
              print(so_tien + " là dữ liệu lỗi")
  ```
- **Ghi chú sư phạm:** Học viên đã từng học qua Python nên nắm nhanh cú pháp → chuyển sang **Bản rút gọn** (kiểm tra nhanh + hệ thống hóa bản chất/bẫy thực tế + thực hành ngay).

---

## 5. Mục 2.4 — Cố ý làm hỏng dòng thiếu cột (`IndexError`) & `try / except`
- **Cố ý làm hỏng:** Thêm dòng thiếu cột `27/11/2026, ăn trưa` vào cuối `chi_tieu.csv` → chạy lại `5_bai4_loc_loi.py`.
- **Lỗi thực tế xuất hiện:** `IndexError: list index out of range` (dòng chỉ có 2 cột `[0]`, `[1]`, không có `[2]` → đánh sập toàn bộ vòng lặp, bỏ ngang mọi dòng sạch phía sau).
- **Hệ thống hóa `try / except`:**
  - Bọc khối có nguy cơ lỗi trong `try: ... except IndexError:` để vòng lặp không sập.
  - **Nguyên tắc vàng DE:** Luôn bắt đúng tên lỗi cụ thể (`except IndexError:`), tránh `except:` trống vì sẽ nuốt nhầm cả lỗi gõ sai tên biến.
- **Bài tập tự code (`6_bai5_try_except.py`) — ĐẠT 10/10:**
  ```python
  with open("chi_tieu.csv", mode="r", encoding='utf-8') as f:
      header = f.readline()
      for dong in f:
          cac_cot = dong.strip().split(",")
          try:
              so_tien = cac_cot[2].strip() # đây là cột có nguy cơ văng lỗi
              if so_tien.isdigit():
                  print(so_tien + " là dữ liệu sạch")
              else:
                  print(so_tien + " là dữ liệu lỗi")
          except IndexError:
              print("dữ liệu bị thiếu giá trị")
  ```
- **Mẹo thực chiến Mentor bổ sung:** Trong `except IndexError:` nên in kèm nội dung dòng lỗi (`print(dong.strip(), "-> thiếu cột")`) để khi file có 1 triệu dòng vẫn biết chính xác dòng nào bị hỏng.

---

## 6. Mục 2.4 (Phần B) — Đóng gói thành Hàm (`def Function`) & Chốt Nấc 2
- **Điểm tư duy cần chốt:**
  - **`return` vs `print`:** Học viên nắm chuẩn — `return` trả giá trị ra ngoài để lưu vào biến/dùng tiếp (`if la_dong_sach(dong):`), còn `print` chỉ hiện lên màn hình rồi trả về `None`.
  - **`Parameter` vs Tên hàm vs `Argument`:** Hiệu đính lại nhầm lẫn nhỏ: trong `def nhan_doi_B(x):`, `nhan_doi_B` là **tên hàm**, `x` là **`Parameter`** (khuôn chờ), còn số `5` trong `nhan_doi_B(5)` là **`Argument`** (giá trị thật).
- **Bài tập chốt Nấc 2 (`7_bai6_ham_loc.py`) — Học viên tự code từ file trống:**
  ```python
  def la_dong_sach(dong):
      dong_dl = dong.strip().split(",")
      try:
          cot_so_tien = dong_dl[2].strip() # giá trị có thể lỗi
          return cot_so_tien.isdigit() # hàm .isdigit() trả ra giá trị kiểu boolean
      except IndexError:
          return False

  with open("chi_tieu.csv", mode="r", encoding="utf-8") as f:
      header = f.readline()
      for dong in f:
          if la_dong_sach(dong):
              print("SACH:", dong.strip())
          else:
              print("Lỗi:", dong.strip())
  ```
- **Góp ý nhỏ:** Thụt lề dòng `return False` đều 4 dấu cách giống khối `try` cho sạch chuẩn PEP8.

---

## 7. Audit Thực Tế — 3 Lỗ Hổng Dữ Liệu Lọt Lưới (Cần vá trước khi lên Nấc 3!)
Khi kiểm thử sâu hơn trên `chi_tieu.csv`, code Nấc 2 hiện tại vẫn còn **3 lỗ hổng Production**:
1. **Silent Data Corruption (`/ˈsaɪ.lənt ˈdeɪ.tə kəˈrʌp.ʃən/` — Nguy hiểm nhất):**
   - Dòng `27/11/2026, tien nha, 1,000,000` khi gọi `.split(",")` bị cắt thành **5 mảnh** `['27/11/2026', ' tien nha', ' 1', '000', '000']`.
   - `dong_dl[2].strip()` lấy ra `"1"` → `.isdigit()` trả về **`True` (BÁO SẠCH!)**, dù tiền nhà 1 triệu đã bị cắt cụt còn 1 đồng mà không ai hay biết!
   - *Hướng vá:* Kiểm tra đúng số cột (`len(dong_dl) == 3`), và sang Nấc 3 dùng thư viện `csv` chuẩn (xử lý chuẩn dấu ngoặc kép `"1,000,000"`).
2. **Dòng trống (`""`):** Hiện đang bị báo lỗi chung với dòng hỏng thật → cần tách xử lý riêng (`if not dong.strip(): continue`).
3. **Dòng trùng lặp (Duplicates):** Các dòng lặp lại trong CSV chưa bị phát hiện → dòng sạch bị cộng 2 lần (sẽ xử lý khử trùng bằng `set` ở phiên tới).

---

## 8. Sổ từ Tiếng Anh mới ở Nấc 2
| Từ | IPA | Nghĩa đen | Nghĩa kỹ thuật |
|---|---|---|---|
| **Split** | /splɪt/ | Chẻ đôi / Tách ra | Cắt chuỗi thành nhiều mảnh theo dấu phân ranh (`dong.split(",")`) |
| **List** | /lɪst/ | Danh sách | Cấu trúc chứa nhiều phần tử theo thứ tự `[...]` |
| **Index** | /ˈɪn.deks/ | Chỉ mục / Số thứ tự | Vị trí từng phần tử trong `List` (đếm từ `0`) |
| **Header** | /ˈhed.ər/ | Phần đầu / Tiêu đề | Dòng đầu tiên của CSV chứa tên cột |
| **Condition** | /kənˈdɪʃ.ən/ | Điều kiện | Phép kiểm tra trả về Đúng/Sai |
| **Boolean** | /ˈbuː.li.ən/ | Đúng / Sai | Kiểu dữ liệu chỉ có `True` hoặc `False` |
| **Digit** | /ˈdɪdʒ.ɪt/ | Chữ số (0–9) | Ký tự chữ số; `.isdigit()` kiểm tra chuỗi toàn chữ số |
| **Exception** | /ɪkˈsep.ʃən/ | Ngoại lệ | Lỗi phát sinh khi chạy code (`IndexError`, `TypeError`...) |
| **Function** | /ˈfʌŋk.ʃən/ | Chức năng / Hàm | Khối code đặt tên sẵn (`def`) để tái sử dụng nhiều lần |
| **Parameter** | /pəˈræm.ɪ.tər/ | Tham số (khuôn chờ) | Tên biến khai báo trong ngoặc lúc định nghĩa hàm |
| **Argument** | /ˈɑːɡ.jə.mənt/ | Đối số (giá trị thật) | Dữ liệu cụ thể truyền vào khi gọi hàm |
| **Return** | /rɪˈtɜːn/ | Trả lại / Hoàn về | Lệnh trả kết quả từ trong hàm ra ngoài để dùng tiếp |
