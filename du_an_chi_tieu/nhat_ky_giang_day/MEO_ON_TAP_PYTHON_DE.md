# Sổ tay Mẹo & Phễu Bắt Lỗi (Ôn tập nhanh)

> Tài liệu này chỉ ghi nguyên tắc tư duy, thứ tự kiểm tra và bảng tra từ khóa — **không chép code đáp án** (xem lại code tự làm tại `14_nac3_csv.py`, `15_on_tap_6_12.py`, `16_on_csv_doi_de.py`).

---

## 1. Phễu 5 bước chặn lỗi (`Guard Clauses` & `Early Exit`)

Thay vì gộp `if / elif / else` chồng chéo, cho từng dòng dữ liệu đi qua 4 trạm kiểm soát từ ngoài vào trong. Sai ở trạm nào thì dừng và loại ngay (`return False`) — không cần `elif` hay `else`.

1. **Tầng 1 — Cấu trúc (Schema):**
   - Kiểm tra dư cột (`None` nằm trong Key của `dict`) hoặc thiếu cột (`None` nằm trong Value của `dict`).
   - *Tác dụng bảo kê:* Đảm bảo 100% các tầng dưới không bao giờ bị sập `AttributeError` khi gọi `.strip()` trên `None`.
2. **Tầng 2 — Làm sạch & Bắt rỗng (`Not Empty`):**
   - Gọt khoảng trắng `.strip()` đúng **1 lần** rồi gán vào biến tạm cho từng cột (tránh lặp `.strip()` nhiều nơi và tránh dữ liệu xuất ra vẫn còn dấu cách cuối).
   - Chặn ngay cột bắt buộc bị chuỗi rỗng `""` (trường hợp đủ dấu phẩy nhưng ô bỏ trống — khác với `None` ở Tầng 1).
3. **Tầng 3 — Kiểu dữ liệu (`Type Check`):**
   - Kiểm tra chuỗi có đúng dạng số nguyên không âm chưa (`.isdigit()`).
   - *Lưu ý:* `.isdigit()` loại sạch chữ (`"abc"`), số âm (`"-5"`), số thập phân (`"12.5"`), dấu phẩy/chấm (`"30.000"`), và rỗng (`""`) — chỉ cho qua **số nguyên không âm (`0, 1, 2...`)**. Vì vậy chỉ cần kiểm thêm `== 0` ở Tầng 4 cho cột cấm số `0` (cột cho phép `0` thì không cần kiểm `< 0`, tránh Dead Code).
   - *Tác dụng bảo kê:* Đảm bảo Tầng 4 gọi `int(...)` không bao giờ bị sập `ValueError`.
4. **Tầng 4 — Luật nghiệp vụ (`Business Rules`):**
   - Kiểm tra miền giá trị hợp lệ sau khi đã ép kiểu an toàn (vd: giá `<= 0`, tồn kho `< 0` nếu có, định dạng ngày...).
   - Mỗi luật nghiệp vụ đứng thành một phép chặn độc lập, dễ thêm/xóa mà không làm vỡ tầng khác.
5. **Bước 5 — Cuối phễu:**
   - Vượt qua đủ cả 4 tầng mới cho đi tiếp (`return True`).

> **Nguyên tắc tối ưu `Early Exit`:** Luôn đặt các phép kiểm tra rẻ tiền và hay hỏng nhất (cấu trúc, rỗng) lên trên cùng để loại sớm dòng lỗi, tránh tốn CPU cho các bước nặng ở dưới.

---

## 2. Mẹo 1 giây phân biệt `and` vs `or`

- **Muốn CHẶN dòng lỗi:** Tự hỏi *"Chỉ cần 1 trong 2 cái sai là hỏng, hay bắt buộc cả 2 cùng sai mới hỏng?"* → Chỉ cần 1 cái sai (thiếu cột **hoặc** dư cột; trống cột A **hoặc** trống cột B) ⇒ dùng **`or`**.
- **Muốn ĐI TIẾP AN TOÀN (Short-circuit):** Tự hỏi *"Vế trước có phải điều kiện bảo kê để vế sau chạy không bị sập?"* → Phải là chữ số **và** mới ép `int()` so sánh `== 0` ⇒ dùng **`and`**.

---

## 3. Bảng tra nhanh "Triệu chứng → Từ khóa sửa" cho `csv`

*(Không cần học vẹt từng chữ tham số — chỉ cần nhớ triệu chứng để tra đúng từ khóa trong 5 giây).*

| Triệu chứng gặp phải | Nguyên nhân | Từ khóa sửa cần tra |
|---|---|---|
| File xuất ra cách 1 dòng trắng trên Windows | Python tự nhân đôi ký tự xuống dòng | `newline=""` trong `open()` |
| Đọc file từ Excel bị lỗi font hoặc dính `\ufeff` ở tên cột đầu | File có BOM của Excel | `encoding="utf-8-sig"` |
| Bị cắt nhầm ô có `"..."` hoặc `KeyError` do dấu cách sau dấu phẩy | Có khoảng trắng chen trước `"` / sau `,` | `skipinitialspace=True` trong `DictReader` |
| Ghi dòng lỗi bị dư cột gây sập `ValueError` | Key `None` không nằm trong `fieldnames` | `extrasaction="ignore"` *(chỉ bật cho file lỗi; file sạch giữ Fail-Fast)* |
| Bỏ `dict` vào `set` bị lỗi `unhashable` | `dict` thay đổi được nên không băm được | Trích các chuỗi bất biến đã `.strip()` thành **`tuple`** rồi mới `.add()` vào `set` *(đặt trong nhánh sạch)* |

---

## 4. Mẹo nhớ nhanh SQLite & SQL thuần

*(Xem lại code tự làm tại `20_bai_sqlite_ket_noi.py`, `21_nac4_nap_sqlite.py`, `22_on_sql_kho_hang.py`)*

- **Phân vai `conn` vs `cur`:**
  - **`conn` (Cánh cửa & két sắt):** Mở kết nối (`connect`), chốt sổ ghi (`commit`), đóng kết nối (`close`).
  - **`cur` (Giao dịch viên):** Gửi lệnh SQL (`execute` / `executemany`) và bốc kết quả về (`fetchone` / `fetchall`).
- **Pha Ghi vs Pha Đọc:**
  - Lệnh ghi (`DELETE`, `INSERT`, `UPDATE`) **bắt buộc** gọi `conn.commit()` mới lưu thật xuống đĩa; đặt 1 lần sau vòng `for` để cả batch an toàn trong 1 Transaction.
  - Lệnh đọc (`SELECT`) **không** cần `commit()`, nhưng nhớ đọc kết quả (`fetchall()`) **ngay sau mỗi `execute()`** trước khi chạy câu SQL kế tiếp.
- **Thứ tự thực thi SQL (`Execution Order`):** `FROM` → `WHERE` → `GROUP BY` → **`HAVING`** → **`SELECT`** → `ORDER BY`.
  - Vì `HAVING` chạy **trước** `SELECT`, tuyệt đối không dùng bí danh `AS` trong `HAVING` — phải gọi lại hàm gốc (vd `HAVING SUM(gia) > 100000`) để chạy chuẩn trên cả PostgreSQL.
