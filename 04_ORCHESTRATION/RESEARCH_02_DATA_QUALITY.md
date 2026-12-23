# 🛡️ RESEARCH 02 — DATA QUALITY GATE VỚI GREAT EXPECTATIONS (GX)

> **Task:** 4.2 | **Module:** 4 — Orchestration & Data Quality  
> **Ngày bắt đầu:** 2026-11-09 | **Hoàn thành:** 2026-11-12  
> **Trạng thái:** ✅ Hoàn thành (8.8/10)  

---

## 🎯 Mục tiêu đầu ra (Learning Outcomes)
Sau khi hoàn thành bài nghiên cứu này, bạn làm chủ các năng lực cốt lõi:
1. **Triết lý "Garbage In, Garbage Out" & Circuit Breaker:** Hiểu tại sao một pipeline chạy `Success` (không báo lỗi code) vẫn có thể là một thảm họa nếu bơm dữ liệu rác vào báo cáo của Thủ tướng/Giám đốc.
2. **Mô hình "Unit Test cho Dữ liệu" (Expectations):** Chuyển hóa các quy tắc nghiệp vụ thành các bài kiểm tra tự động bằng code (ví dụ: cột `so_cccd` phải đúng 12 chữ số, không được `NULL`, không được trùng lặp).
3. **6 Chiều kích Chất lượng Dữ liệu (6 Data Quality Dimensions):** Phân biệt rõ *Completeness, Uniqueness, Validity, Timeliness, Consistency, Accuracy*.
4. **Kiến trúc Write-Audit-Publish (WAP) & Quarantine Table:** Thiết kế trạm kiểm dịch: kiểm tra dữ liệu ở vùng đệm (Staging) trước khi cho phép xuất bản lên Gold Layer; cách ly dòng lỗi vào bảng Quarantine mà không làm chết toàn bộ pipeline.
5. **Tích hợp GX vào Airflow DAG:** Đặt `Data Quality Gate` làm chốt chặn giữa Silver và Gold Layer.

---

## 🔗 Kết nối kiến thức cũ

```
Module 2 — Task 2.0 (Medallion Architecture: Bronze → Silver → Gold):
  Bạn đã biết Bronze chứa dữ liệu thô, Silver chứa dữ liệu sạch, Gold chứa báo cáo.
  → Nhưng AI/Công cụ nào đứng ở cửa giữa Bronze → Silver và Silver → Gold để kiểm tra?
  → Chính là Great Expectations (Data Quality Gate)!

Module 4 — Task 4.1 (Apache Airflow):
  Trong bài tập vừa rồi, bạn đã thiết kế Bước 4: `t4_validate` đứng trước `t5_email`.
  → Hôm nay bạn sẽ học bên trong `t4_validate` thực sự viết cái gì!
```

---

## 📖 Từ Điển Thuật Ngữ Cốt Lõi (Key Terminology & IPA Pronunciation)

| Thuật ngữ Tiếng Anh | Phiên âm IPA / Loại từ | Nghĩa đen đời thường (Bẻ khóa) | Nghĩa kỹ thuật chuyên ngành cần nhớ |
|---|---|---|---|
| **Data Quality Gate** | /ˈdeɪ.tə ˈkwɒl.ə.ti ɡeɪt/ (n) | Cổng kiểm soát chất lượng dữ liệu | Trạm gác tự động trong pipeline: dữ liệu phải vượt qua hết các bài kiểm tra mới được đi tiếp sang tầng sau. |
| **Expectation** | /ˌek.spekˈteɪ.ʃən/ (n) | Sự kỳ vọng / Mong đợi | Một khẳng định (assertion) về dữ liệu bằng ngôn ngữ tự nhiên trong GX (vd: `expect_column_values_to_not_be_null`). |
| **Expectation Suite** | /ˌek.spekˈteɪ.ʃən swiːt/ (n) | Bộ sưu tập các kỳ vọng | Tập hợp nhiều quy tắc kiểm tra gom lại cho một bảng cụ thể (vd: Bộ kiểm tra bảng `nhan_khau`). |
| **Validation** | /ˌvæl.ɪˈdeɪ.ʃən/ (n) | Sự thẩm định / Xác nhận hợp lệ | Hành động đem bộ `Expectation Suite` chạy thực tế trên một lô dữ liệu (Batch) để xem Pass hay Fail. |một Expectation Suite là một tập hợp các quy tắc (hoặc điều kiện khẳng định) dùng để kiểm tra xem dữ liệu có đạt chất lượng hay không.
| **Checkpoint** | /ˈtʃek.pɔɪnt/ (n) | Trạm kiểm soát (trong GX) | Cấu hình gom: Dữ liệu nào + Bộ Expectation nào + Hành động gì sau khi kiểm tra (gửi Slack, tạo báo cáo HTML). |
| **Data Docs** | /ˈdeɪ.tə dɒks/ (n) | Tài liệu dữ liệu | Báo cáo giao diện Web (HTML) do GX tự động sinh ra sau mỗi lần kiểm tra, hiển thị rõ tỷ lệ % dòng lỗi. |
| **Quarantine** | /ˈkwɒr.ən.tiːn/ (n/v) | Cách ly dịch bệnh | Bảng chứa riêng các dòng dữ liệu vi phạm quy tắc (Bad Records) để kỹ sư điều tra sau, giúp các dòng sạch vẫn đi tiếp. |
| **Circuit Breaker** | /ˈsɜː.kɪt ˈbreɪ.kər/ (n) | Cầu dao tự ngắt điện | Cơ chế tự động dừng (fail) ngay lập tức Airflow DAG khi phát hiện lỗi dữ liệu nghiêm trọng để bảo vệ bảng Gold. |
| **Completeness** | /kəmˈpliːt.nəs/ (n) | Tính đầy đủ | Chiều kích kiểm tra dữ liệu có bị khuyết thiếu (`NULL`, rỗng) hay không. |
| **Uniqueness** | /juːˈniːk.nəs/ (n) | Tính duy nhất | Chiều kích kiểm tra dữ liệu có bị nhân bản / trùng lặp (Duplicate Primary Key) hay không. |
| **Validity** | /vəˈlɪd.ə.ti/ (n) | Tính hợp lệ (đúng định dạng) | Chiều kích kiểm tra dữ liệu có đúng kiểu, đúng miền giá trị (vd: tuổi từ `0` đến `150`, CCCD đủ 12 số) hay không. |
| **Timeliness / Freshness** | /ˈtaɪm.li.nəs/ - /ˈfreʃ.nəs/ (n) | Tính kịp thời / Độ tươi mới | Chiều kích kiểm tra dữ liệu có được cập nhật đúng giờ không, hay đang bị chậm trễ (Stale data). |
| **Anomaly Detection** | /əˈnɒm.ə.li dɪˈtek.ʃən/ (n) | Phát hiện bất thường | Phát hiện sự biến động đột ngột so với lịch sử (vd: hôm qua có 100 triệu dân, hôm nay tụt xuống còn 20 triệu dân). |
| **Write-Audit-Publish (WAP)** | /raɪt ˈɔː.dɪt ˈpʌb.lɪʃ/ (n) | Ghi nháp - Kiểm toán - Xuất bản | Kiến trúc an toàn: Ghi dữ liệu vào bảng tạm/nhánh tạm (Write) → Chạy GX kiểm tra (Audit) → Nếu Pass mới đưa ra bảng chính (Publish). |

---

## 🧠 Framework 5 Tầng — Great Expectations & Data Quality Gate

### Tầng 1 — WHAT
> *(Viết định nghĩa bằng lời của BẠN — 1 câu, không dùng thuật ngữ rườm rà)*

```
[Học viên điền vào đây]:
Great Expectations & Data Quality Gate là cổng kiểm soát chất lượng dữ liệu, đảm bảo cho dữ liệu
đúng, đủ, sạch theo yêu cầu trước khi lưu trữ và dùng cho phân tích, báo cáo.

❌ CÁCH LÀM NGây THƠ (Ghi thẳng vào Gold rồi mới kiểm tra):
   [Spark] ──(Ghi thẳng)──▶ [Bảng GOLD (Báo cáo Thủ tướng)]
                                    │
                            (Chạy GX kiểm tra)
                                    ▼
                         "Phát hiện lỗi: Tuổi = 1995!"
   👉 HẬU QUẢ: Trong lúc GX đang kiểm tra (mất 5 phút), hoặc khi GX báo Fail,
      dữ liệu bẩn ĐÃ NẰM TRONG BẢNG GOLD RỒI! Dashboard của Thủ tướng đọc trực tiếp
      từ bảng Gold đã kịp hiển thị con số sai! Muốn xóa đi lại phải rollback rất cực.
kiến trúc Write-Audit-Publish (WAP) /raɪt ˈɔː.dɪt ˈpʌb.lɪʃ/ (Ghi nháp - Kiểm toán - Xuất bản):
CÁCH LÀM CHUẨN PRODUCTION — Write-Audit-Publish (WAP):
   1. WRITE (Ghi nháp)  : Ghi dữ liệu mới vào bảng tạm `staging_nhan_khau` (không ai đọc bảng này).
   2. AUDIT (Kiểm toán) : Chạy Great Expectations kiểm tra bảng `staging_nhan_khau`.
      - Nếu FAIL ❌ → Ngắt cầu dao (Circuit Breaker), dừng pipeline. Bảng Gold vẫn an toàn 100%!
      - Nếu PASS ✅ → Chuyển sang bước 3.
   3. PUBLISH (Xuất bản): Đẩy dữ liệu từ `staging` sang bảng chính `gold_nhan_khau`.
```

---

### Tầng 2 — HOW (Cơ chế hoạt động & Cú pháp kỹ thuật)

#### 1. Cú pháp khai báo Expectations (Đọc như tiếng Anh đời thường!)
```python
import great_expectations as gx

# Giả sử validator đang trỏ vào bảng Silver: `nhan_khau`

# 1. Kiểm tra tính Đầy đủ (Completeness): Không được NULL
validator.expect_column_values_to_not_be_null(column="so_cccd")

# 2. Kiểm tra tính Duy nhất (Uniqueness): Không được trùng mã CCCD
validator.expect_column_values_to_be_unique(column="so_cccd")

# 3. Kiểm tra tính Hợp lệ (Validity):
# - Tuổi phải nằm trong khoảng 0 đến 130
validator.expect_column_values_to_be_between(
    column="tuoi", min_value=0, max_value=130
)
# - Mã CCCD phải khớp Regex: đúng 12 chữ số
validator.expect_column_values_to_match_regex(
    column="so_cccd", regex=r"^\d{12}$"
)
# - Giới tính chỉ được nằm trong tập hợp cho phép
validator.expect_column_values_to_be_in_set(
    column="gioi_tinh", value_set=["Nam", "Nữ"]
)

# 4. Kiểm tra mức độ Bảng (Table-level / Anomaly):
# - Tổng số dòng phải nằm trong khoảng 95 triệu đến 105 triệu dân
validator.expect_table_row_count_to_be_between(
    min_value=95_000_000, max_value=105_000_000
)
```

#### 2. Tham số `mostly` — Ngưỡng dung thứ thực tế
```python
# Cho phép tối đa 1% dữ liệu thiếu số điện thoại (99% phải có)
validator.expect_column_values_to_not_be_null(
    column="so_dien_thoai",
    mostly=0.99   # ← Nếu >= 99% dòng có SĐT → vẫn PASS!
)
```

#### 3. Phân loại quy tắc vào 4 Chiều kích Chất lượng
```
[Câu trả lời của học viên]:
1. Do lỗi retry không idempotent, công dân Nguyễn Văn A xuất hiện 3 lần với cùng số CCCD:
   → Vi phạm Uniqueness (tính duy nhất của id dữ liệu - số CCCD).
2. Cột `ngay_sinh` có giá trị là năm `2099` (tương lai):
   → Vi phạm Validity (tính hợp lệ; hiện tại là năm 2026 nên không thể có em bé sinh năm 2099).
   *(Lưu ý phân biệt: Validity = đúng luật định dạng/khoảng giá trị; Accuracy = đúng sự thật đời thực).*
3. Cột `ho_ten` bị bỏ trống (`NULL`) ở 5,000 bản ghi:
   → Vi phạm Completeness (tính đầy đủ - dữ liệu bị khuyết NULL).
4. Bảng báo cáo lúc 8h sáng thứ Hai vẫn chỉ có dữ liệu của ngày thứ Sáu tuần trước:
   → Vi phạm Freshness / Timeliness (tính tươi mới của dữ liệu).
```

---

### Tầng 3 — WHY
> *(Tại sao pipeline chạy "Xanh" (Success) trên Airflow vẫn là thảm họa nếu thiếu Data Quality Gate?)*

```
[Đúc kết bài học]:
1. Thảm họa "Silent Data Corruption" (Hỏng dữ liệu thầm lặng):
   Khi file CSV bị lệch cột (`tuoi` bị điền bằng `nam_sinh` = 1990), câu lệnh Spark `AVG(tuoi)`
   không hề báo lỗi cú pháp vì 1990 vẫn là kiểu số hợp lệ. Airflow vẫn báo Xanh (Success),
   nhưng báo cáo của Bộ trưởng/Thủ tướng bị sai lệch nghiêm trọng ("Tuổi trung bình = 1990").
2. Tại sao phải dùng Write-Audit-Publish (WAP):
   - Write: Ghi vào bảng tạm `staging_nhan_khau` (không ai đọc bảng này).
   - Audit: Chạy GX kiểm tra bảng tạm. Nếu Fail → Ngắt cầu dao (Circuit Breaker), bảng Gold vẫn an toàn.
   - Publish: Nếu Pass → Mới đẩy dữ liệu từ Staging sang bảng chính `gold_nhan_khau`.
   Nếu ghi thẳng vào Gold rồi mới kiểm tra thì dữ liệu bẩn đã kịp hiển thị lên Dashboard của lãnh đạo.
```

---

### Tầng 4 — FAILURE & CẠM BẪY PRODUCTION
> *(Khi chính Trạm Kiểm Soát Chất Lượng trở thành điểm nghẽn làm sập hệ thống)*

```
[Câu trả lời của học viên & Đúc kết]:
1. Cạm bẫy "Zero-Tolerance" (Hard Fail vs Quarantine):
   - Với lỗi nhỏ cá biệt (vd: 1 dòng tuổi = -1 trên 100 triệu dòng): Không ngắt hệ thống chỉ vì lỗi nhỏ
     mà cô lập nó vào bảng cách ly (Quarantine) để làm sạch sau, cho dòng sạch đi tiếp.
   - Với dữ liệu thực tế của doanh nghiệp vốn bị khuyết nhiều ở các cột phụ (vd: thiếu 50% `nam_sinh`):
     Dùng Baseline Profiling + ngưỡng `mostly=0.50` trên hàm `not_be_null` và điền nhãn "Chưa xác định"
     thay vì chặn cứng.
   - Chỉ dùng "Hard Fail" (Circuit Breaker) khi lỗi hệ thống nghiêm trọng (vd: bảng Staging có 0 dòng,
     hoặc mất khóa chính `so_cccd` hàng loạt).

2. Cạm bẫy Quét Toàn Bộ Bảng (Full Table Scan OOM):
   - Kiểm tra theo cụm hoặc theo ngày (Incremental Validation trên Partition mới nhất) và không quét lại
     dữ liệu cũ khi dữ liệu đó không phát sinh sự thay đổi ("quét rồi không lỗi thì quét lại làm gì nữa").

3. Alert Fatigue (Bão cảnh báo):
   - Hậu quả: Nếu bắn cảnh báo lặt vặt hàng ngày, kỹ sư sẽ bị nhờn cảnh báo và lỗi nghiêm trọng thật sự
     sẽ không được nhận diện kịp thời.
   - Giải pháp phân tầng mức độ (Severity Routing):
     * ĐỎ (CRITICAL): Lỗi nghiêm trọng → Ngắt cầu dao + Bắn cảnh báo khẩn cấp bắt buộc xử lý ngay.
     * VÀNG (WARNING): Lỗi nhẹ trong ngưỡng dung thứ → KHÔNG bắn email làm phiền mỗi ngày, chỉ ghi vào
       Data Docs để theo dõi xu hướng (trend) định kỳ.
```

---

### Tầng 5 — TRADE-OFF (Khi nào KHÔNG DÙNG Great Expectations?)

```
[Câu trả lời của học viên & Đúc kết]:
1. Great Expectations (Python) vs dbt Tests (SQL):
   - Khi dữ liệu đã nằm sẵn trong Data Warehouse / Delta Lake và chỉ cần kiểm tra cơ bản (`not_null`,
     `unique`, `accepted_values`) bằng SQL thuần túy thì dùng `dbt test` (Task 4.3) gọn nhẹ hơn GX.
2. SQL Constraints (PostgreSQL OLTP) vs Data Quality Gate (Data Lake / S3 / HDFS):
   - Data Lake / S3 / HDFS là nền tảng lưu trữ (Storage thuần túy), chỉ lưu file tĩnh chứ không xử lý
     trực tiếp dữ liệu, không có tiến trình Database hay B-Tree Index nào thức 24/7 để tự động kiểm tra
     trùng lặp khóa chính mỗi khi ghi file Parquet mới. Vì vậy bắt buộc phải có Data Quality Gate.
```

---

## 🛠️ TÌNH HUỐNG THỰC CHIẾN — Thiết Kế Trạm Kiểm Dịch Dữ Liệu Dân Số

**Bối cảnh:**
- Mỗi đêm, 63 tỉnh thành đẩy dữ liệu biến động nhân khẩu về bảng Staging `stg_nhan_khau`.
- Trước khi merge vào bảng chính `gold_nhan_khau`, bạn phải thiết kế một trạm kiểm dịch bằng Great Expectations.

**✅ Bài giải học viên (Hoàn thành 2026-11-12):**

**1. Code kiểm tra với Great Expectations:**
*(Bài học xương máu: Hàm `to_be_between` mặc định bỏ qua `NULL`, nên muốn cho phép trống 50% phải đặt `mostly=0.5` ở hàm `to_not_be_null`, không đặt ở `to_be_between`; và phải trỏ đúng tên cột `"nam_sinh"` thay vì `"tuoi"`)*:
```python
# Cột so_cccd không được NULL (100%)
validator.expect_column_values_to_not_be_null(column="so_cccd")

# Cột so_cccd phải là duy nhất (100%)
validator.expect_column_values_to_be_unique(column="so_cccd")

# Cột nam_sinh: Các dòng ĐÃ CÓ dữ liệu phải nằm trong khoảng 1900..2026
validator.expect_column_values_to_be_between(
    column="nam_sinh", min_value=1900, max_value=2026
)

# Cột nam_sinh: Cho phép thiếu (NULL) tối đa 50%
validator.expect_column_values_to_not_be_null(
    column="nam_sinh",
    mostly=0.5   # ← Nếu >= 50% dòng có năm sinh → vẫn PASS!
)
```

**2. Phân loại hành động xử lý:**
- **Tình huống A (Tổng số dòng = 0):** Chọn **Ngắt cầu dao (Circuit Breaker / Fail DAG)** vì bảng Staging không có dữ liệu để đánh giá (lỗi nằm ở khâu thu thập/truyền tải dữ liệu phía trước); nếu cho chạy tiếp sẽ làm hỏng/xóa trắng bảng báo cáo.
- **Tình huống B (15 / 1,000,000 dòng thiếu `so_dien_thoai`):** Chọn **Ngưỡng `mostly` (hoặc Quarantine)** để đảm bảo số bản ghi bị thiếu không vượt quá tỷ lệ cho phép mà không làm gián đoạn toàn bộ pipeline vì một trường thông tin phụ.

---

*Tài liệu nghiên cứu Task 4.2 — Data Engineering Mastery*  
*Bắt đầu phiên học: 2026-11-09*

