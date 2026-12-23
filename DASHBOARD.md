# 🧭 DASHBOARD — TRỤC XƯƠNG SỐNG

> **Quy tắc vàng:** Mentor đọc file này đầu tiên ở mỗi phiên mới (theo [`AGENTS.md`](AGENTS.md)).
> Giữ nguyên toàn bộ lịch sử 8 tháng học Lý thuyết (Module 0 → Module 5) ở bên dưới, và bổ sung phần theo dõi **Giai đoạn Thực hành (Dự án xương sống 5 nấc)** ở ngay đầu file.

---

## Hiện tại (Giai đoạn Thực hành — Dự án xương sống 5 nấc)
- **Nấc / Task:** ✅ Đã xong Dự án xương sống 5/5 Nấc → Chốt **Lộ trình Thực chiến 4 Chặng (dự án cá nhân tự làm chủ, học tập cả đời) → tiến lên Data Architecture & Data Governance**. Bắt đầu từ **Chặng 1: Git + Docker + PostgreSQL + Python**.
- **Việc kế tiếp (đúng 1 việc):** Phiên tới (`2026-12-24`) ôn 15 phút mốc 7 ngày `Index`/`EXPLAIN` + mốc 1 ngày `os.path`/Task Scheduler, rồi khởi động **Chặng 1.1: Kiểm tra RAM/WSL2, cài Git (`.gitignore` + `.env` sạch) & dựng Docker PostgreSQL**.
- **Chỗ còn kẹt:** Gặp lỗi chỉ gợi ý Bậc 1 (câu hỏi dẫn dắt) để học viên tự soi log; nhớ `readline()` luôn giữ ký tự `\n` cuối dòng.

## Lịch ôn (Giai đoạn Thực hành & Điểm yếu cần vá)
| Khái niệm | Ngày học | Ôn 1 ngày | Ôn 3 ngày | Ôn 7 ngày |
|---|---|---|---|---|
| `chmod` (phân biệt `r=4, w=2, x=1`) | 2026-10-31 | ✅ 2026-11-26 | ✅ 2026-12-08 | ⏸️ Tạm gác (ôn khi thực hành) |
| HDFS (`NameNode` vs `DataNode` vs `Secondary` vs `Standby`) | 2026-10-31 | ⏸️ Tạm gác (ôn khi thực hành) | ⏳ | ⏳ |
| Spark `Lazy Evaluation` (Transformation vs Action) | 2026-10-31 | ✅ 2026-11-28 | ⏸️ Tạm gác (ôn khi thực hành) | ⏳ 2026-12-05 |
| Module 5 (`Encryption`, `Masking/HMAC/K-Anon`, `AuthN/AuthZ/RLS/PoLP`) | 2026-11-23 | ✅ 2026-11-28 | ⏸️ Tạm gác (ôn khi thực hành) | ⏳ 2026-12-05 |
| Python: `Variable`, `String`, `Integer`, `TypeError` | 2026-11-26 | ✅ 2026-11-27 | ✅ 2026-12-01 | ✅ 2026-12-12 |
| Python: `with open()`, `mode="r"`, `encoding="utf-8"`, `readline()` | 2026-11-26 | ✅ 2026-11-27 | ✅ 2026-12-01 | ✅ 2026-12-12 |
| Python: `for` Loop, `.strip()`, biến đếm (`Nấc 1` hoàn thành) | 2026-11-26 | ✅ 2026-11-27 | ✅ 2026-12-01 | ✅ 2026-12-12 |
| Python: `.split(",")`, `List`, `Index` (0-based), 2 lớp `.strip()` | 2026-11-26 | ✅ 2026-11-27 | ✅ 2026-12-01 | ⏳ 2026-12-05 |
| Python: Bỏ qua `Header` (`readline`), `if / else`, `.isdigit()`, `Boolean` | 2026-11-26 | ✅ 2026-11-27 | ✅ 2026-12-01 | ⏳ 2026-12-05 |
| Python: `try / except IndexError` (chống sập pipeline khi thiếu cột) | 2026-11-26 | ✅ 2026-11-27 | ✅ 2026-12-01 | ⏳ 2026-12-05 |
| Python: `Function` (`def`, `Parameter`, `Argument`, `Return` — **Xong Nấc 2**) | 2026-11-27 | ✅ 2026-11-28 | ✅ 2026-12-01 | ✅ 2026-12-12 |
| Python: `len()`, `continue`, short-circuit `and`, vá 5 ca biên (`8_on_tap_27_11.py`) | 2026-11-28 | ✅ 2026-12-01 | ✅ 2026-12-07 | ✅ 2026-12-12 |
| Python: `set` (`in`, `.add()`), khử trùng lặp, thứ tự lọc trống → trùng → sạch/lỗi | 2026-11-28 | ✅ 2026-12-01 | ✅ 2026-12-07 | ✅ 2026-12-12 |
| Python: Ghi file `mode="w"` vs `"a"`, `.write()` + `\n`, tách 2 file Sạch/Quarantine (`10_nac3_ghi_file.py`) | 2026-12-02 | ✅ 2026-12-03 | ✅ 2026-12-07 | ✅ 2026-12-12 |
| Python: `dict` (`Key: Value`, `KeyError`, `.get()` $O(1)$) (`11_bai_dict.py`) | 2026-12-02 | ✅ 2026-12-03 | ✅ 2026-12-07 | ✅ 2026-12-12 |
| Python: `csv.DictReader` / `DictWriter`, `skipinitialspace`, `None`, `extrasaction`, `tuple` trong `set` (`13_bai_dictreader.py`, `14_nac3_csv.py`) | 2026-12-04 | ✅ 2026-12-07 | ✅ 2026-12-12 | ✅ 2026-12-17 |
| Python: `Generator` (`yield`, `next()`, `StopIteration`, `Lazy`, tách tầng pipeline) (`17_bai_yield.py`, `18_nac3_generator.py`) | 2026-12-13 | ✅ 2026-12-13 | ✅ 2026-12-17 | ✅ 2026-12-22 |
| Python & SQL: `sqlite3` (`Connection`, `Cursor`, `execute()`, `commit()`, `fetchone()`/`fetchall()`, `close()`) (`20_bai_sqlite_ket_noi.py`) | 2026-12-13 | ✅ 2026-12-14 | ✅ 2026-12-17 | ✅ 2026-12-22 |
| Python & SQL: Pipeline CSV→Generator→SQLite (`CREATE TABLE`, `DELETE` Idempotent, Placeholder `?`, `WHERE`, `GROUP BY`/`SUM`) (`21_nac4_nap_sqlite.py`) | 2026-12-13 | ✅ 2026-12-14 | ✅ 2026-12-17 | ✅ 2026-12-22 |
| Python & SQL: B-Tree `CREATE INDEX` / `DROP INDEX`, `EXPLAIN QUERY PLAN` (`SCAN` vs `SEARCH`), bẫy `LIKE '%...'`, đo `time.perf_counter()` (`23_bai_explain_index.py`, `24_nac4_do_toc_do_index.py`) | 2026-12-15 | ✅ 2026-12-17 | ⏳ 2026-12-20 | ⏳ 2026-12-24 |
| Python: `logging` (`basicConfig`, `INFO`/`WARNING`/`ERROR`, `%(asctime)s`), `os.getenv()` / `$env:`, `try/except Exception as e` (`26_bai_logging.py`, `27_bai_env.py`, `28_nac5_logging_env.py`) | 2026-12-18 | ✅ 2026-12-22 | ⏳ 2026-12-25 | ⏳ 2026-12-29 |
| Python: `finally` (`conn = None`, `if conn:`), `Retry` (`range`, `break`, `time.sleep`, `logging.critical`) (`30_bai_finally.py`, `31_bai_retry.py`, `32_nac5_retry_finally.py`) | 2026-12-22 | ✅ 2026-12-23 | ⏳ 2026-12-25 | ⏳ 2026-12-29 |
| Python & Ops: Đường dẫn tuyệt đối (`os.path.abspath(__file__)`, `dirname`, `join`) & Windows Task Scheduler (`taskschd.msc`, `python.exe` path) (`32_nac5_retry_finally.py`) | 2026-12-23 | ⏳ 2026-12-24 | ⏳ 2026-12-26 | ⏳ 2026-12-30 |

## Đã đạt (Thực hành Code — Chỉ ghi khi qua mốc ôn & đủ 3 tiêu chí Mục 6)
| Khái niệm | Ngày đạt | Case |
|---|---|---|
| Nấc 1 + `Function` + `continue`/short-circuit `and` + `set` + `mode="w"` + `dict` | 2026-12-12 | `du_an_chi_tieu/16_on_csv_doi_de.py` |
| `csv.DictReader` / `DictWriter`, `skipinitialspace`, `None`, `extrasaction`, `tuple` trong `set` | 2026-12-17 | `du_an_chi_tieu/25_tong_on_nac3_4.py` |
| Generator (`yield`, `Lazy`) + Pipeline `sqlite3` (`CREATE TABLE`, `DELETE` Idempotent, Placeholder `?`, `commit`/`close`) | 2026-12-22 | `du_an_chi_tieu/29_on_tap_nac5_1.py` |

## Sổ từ (Tiếng Anh chuyên ngành mới trong giai đoạn Thực hành)
| Từ | IPA | Nghĩa đen | Nghĩa kỹ thuật | Câu của tôi |
|---|---|---|---|---|
| **Newline** | /ˈnjuː.laɪn/ | Dòng mới | Ký tự xuống dòng (Enter) kết thúc 1 hàng dữ liệu trong file | *I have added newlines to the CSV file.* |
| **Delimiter** | /dɪˈlɪm.ɪ.tər/ | Dấu phân ranh | Ký tự ngăn cách các cột trong file văn bản (vd: dấu `,` trong CSV) | *(Chờ bạn đặt câu)* |
| **Variable** | /ˈveə.ri.ə.bəl/ | Thứ có thể thay đổi | Tên nhãn gắn vào một giá trị nằm trong bộ nhớ RAM | *(Chờ bạn đặt câu)* |
| **String** | /strɪŋ/ | Sợi dây / Chuỗi | Kiểu dữ liệu văn bản, đặt trong dấu ngoặc kép (`"..."`) | *(Chờ bạn đặt câu)* |
| **Integer** | /ˈɪn.tɪ.dʒər/ | Số nguyên | Kiểu dữ liệu số nguyên không có ngoặc kép, dùng để tính toán | *(Chờ bạn đặt câu)* |
| **Concatenate** | /kɒnˈkæt.ə.neɪt/ | Nối móc xích | Ghép hai chuỗi văn bản (`str`) lại với nhau | *(Chờ bạn đặt câu)* |
| **Mode** | /məʊd/ | Chế độ | Kiểu mở file trong `open()` (`"r"` đọc, `"w"` ghi đè) | *(Chờ bạn đặt câu)* |
| **Encoding** | /ɪnˈkəʊ.dɪŋ/ | Bảng mã hóa ký tự | Quy tắc chuyển chữ viết (có dấu tiếng Việt) thành byte (`"utf-8"`) | *(Chờ bạn đặt câu)* |
| **Loop** | /luːp/ | Vòng tròn khép kín | Cấu trúc lặp lại cùng một hành động cho từng phần tử dữ liệu | *(Chờ bạn đặt câu)* |
| **Split** | /splɪt/ | Chẻ đôi / Tách ra | Hàm cắt 1 chuỗi thành nhiều mảnh theo ký tự phân ranh (`dong.split(",")`) | *(Chờ bạn đặt câu)* |
| **List** | /lɪst/ | Danh sách | Hộp chứa nhiều phần tử theo thứ tự, đặt trong ngoặc vuông `[...]` | *(Chờ bạn đặt câu)* |
| **Index** | /ˈɪn.deks/ | Số thứ tự / Chỉ mục | Số đánh vị trí từng ngăn trong `List` (Python luôn đếm từ `0`) | *(Chờ bạn đặt câu)* |
| **Header** | /ˈhed.ər/ | Phần đầu / Tiêu đề | Dòng đầu tiên của file CSV chứa tên các cột, không phải dữ liệu thật | *(Chờ bạn đặt câu)* |
| **Condition** | /kənˈdɪʃ.ən/ | Điều kiện | Phép kiểm tra chỉ trả về Đúng (`True`) hoặc Sai (`False`) | *(Chờ bạn đặt câu)* |
| **Boolean** | /ˈbuː.li.ən/ | Đúng / Sai | Kiểu dữ liệu chỉ có 2 giá trị `True` hoặc `False` | *(Chờ bạn đặt câu)* |
| **Digit** | /ˈdɪdʒ.ɪt/ | Chữ số (0–9) | Ký tự chữ số; `.isdigit()` kiểm tra chuỗi có gồm toàn chữ số 0–9 không | *(Chờ bạn đặt câu)* |
| **Exception** | /ɪkˈsep.ʃən/ | Ngoại lệ | Lỗi xảy ra lúc chương trình đang chạy (vd: `IndexError`, `TypeError`) làm sập code nếu không bắt lại | *(Chờ bạn đặt câu)* |
| **Function** | /ˈfʌŋk.ʃən/ | Chức năng / Hàm | Khối code đặt tên sẵn để tái sử dụng nhiều lần (`def`) | *(Chờ bạn đặt câu)* |
| **Parameter** | /pəˈræm.ɪ.tər/ | Tham số (khuôn chờ) | Tên biến khai báo trong ngoặc lúc định nghĩa hàm (`def kiem_tra(dong):`) | *(Chờ bạn đặt câu)* |
| **Argument** | /ˈɑːɡ.jə.mənt/ | Đối số (giá trị thật truyền vào) | Dữ liệu cụ thể đưa vào khi gọi hàm (`kiem_tra("26/11, ăn sáng, 30000")`) | *(Chờ bạn đặt câu)* |
| **Return** | /rɪˈtɜːn/ | Trả lại / Hoàn về | Lệnh trả kết quả từ trong hàm ra bên ngoài để lưu vào biến hoặc tính tiếp (khác `print`) | *(Chờ bạn đặt câu)* |
| **Silent Data Corruption** | /ˈsaɪ.lənt ˈdeɪ.tə kəˈrʌp.ʃən/ | Dữ liệu hỏng trong im lặng | Dữ liệu sai lọt qua hệ thống mà không báo lỗi nào (vd: `1,000,000` bị cắt còn `1` vẫn báo sạch) | *(Chờ bạn đặt câu)* |
| **Buffer** | /ˈbʌf.ər/ | Vùng đệm | Vùng RAM tạm chứa từng khối dữ liệu (~8 KB) đọc từ đĩa để giảm số lần đọc ổ cứng | *(Chờ bạn đặt câu)* |
| **Length** | /leŋθ/ | Chiều dài / Độ dài | Số lượng phần tử trong `List` hoặc số ký tự trong `String` (dùng hàm `len()`) | *I check the length of a string.* |
| **Continue** | /kənˈtɪn.juː/ | Tiếp tục | Từ khóa trong vòng lặp để bỏ qua lượt hiện tại, nhảy thẳng sang lượt tiếp theo | *Continue helps skip duplicates in a for loop.* |
| **Set** | /set/ | Tập hợp | Cấu trúc lưu các phần tử không trùng lặp, tra cứu tức thì $O(1)$ nhờ bảng băm | *I use a set to store unique values and hash to compare them.* |
| **Duplicate** | /ˈdjuː.plɪ.keɪt/ | Bản sao trùng | Bản ghi dữ liệu bị lặp lại nhiều lần trong file hoặc bảng | *Continue helps skip duplicates in a for loop.* |
| **Overwrite** | /ˌəʊ.vəˈraɪt/ | Viết đè lên | Chế độ `mode="w"`: tạo file mới hoặc xóa sạch nội dung cũ để ghi lại từ đầu | *Overwrite replaces old data in a file instead of adding new lines.* |
| **Append** | /əˈpend/ | Nối thêm vào đuôi | Chế độ `mode="a"`: giữ nguyên nội dung cũ, chỉ ghi nối tiếp vào cuối file | *I use append to add new data to a file.* |
| **Dictionary** | /ˈdɪk.ʃən.ər.i/ | Cuốn từ điển | Kiểu `dict` lưu các cặp `Key: Value` trong ngoặc nhọn `{...}`, tra cứu $O(1)$ theo tên | *A dictionary is like a library; it has keys and values.* |
| **Key** | /kiː/ | Chìa khóa | Tên nhãn dùng để tra cứu trong `dict` (bất biến, không trùng lặp, vd: `"so_tien"`) | *A dictionary is like a library; it has keys and values.* |
| **Value** | /ˈvæl.juː/ | Giá trị | Dữ liệu đi kèm với `Key` trong `dict` (sửa đổi được, vd: `5000`) | *A dictionary is like a library; it has keys and values.* |
| **Import** | /ɪmˈpɔːt/ | Nhập khẩu | Lệnh kéo thư viện có sẵn vào file code để sử dụng (`import csv`) | *I import csv in Python to use the module.* |
| **Module** | /ˈmɒd.juːl/ | Khối lắp ghép rời | File chứa sẵn các hàm/công cụ viết sẵn của Python (như module `csv`) | *I learn Data Engineering through Python and SQL modules.* |
| **Parse** | /pɑːs/ | Phân tích cú pháp | Đọc và tách chuỗi văn bản thô theo đúng quy tắc định dạng (vd: tôn trọng `"..."` trong CSV) | *I parse customer data to report to my boss.* |
| **None** | /nʌn/ | Không có gì cả | Giá trị đặc biệt của Python biểu thị dữ liệu vắng mặt (tương đương `NULL` trong SQL) | *The value of a data field is None, and I have to transform it.* |
| **Field** | /fiːld/ | Cánh đồng / Ô điền | Một cột / trường dữ liệu trong bảng hoặc file CSV (`fieldnames`) | *The value of a data field is None, and I have to transform it.* |
| **Generator** | /ˈdʒen.ə.reɪ.tər/ | Máy phát | Hàm dùng `yield` phát ra từng phần tử một khi được yêu cầu, không chứa cả tập dữ liệu trong RAM | *A generator uses yield; yield is lazy, so use it when RAM is smaller than the data.* |
| **Yield** | /jiːld/ | Nhường / Sinh ra sản lượng | Từ khóa trả ra 1 giá trị và tạm dừng hàm tại chỗ, giữ nguyên trạng thái cho lần gọi sau | *A generator uses yield; yield is lazy, so use it when RAM is smaller than the data.* |
| **Lazy** | /ˈleɪ.zi/ | Lười biếng | Cơ chế chỉ tính toán hoặc đọc dữ liệu khi có lệnh yêu cầu lấy kết quả (`for` / `next()`) | *A generator uses yield; yield is lazy, so use it when RAM is smaller than the data.* |
| **Connection** | /kəˈnek.ʃən/ | Sự kết nối | Đường nối đang mở giữa Python và file/server CSDL (`sqlite3.connect(...)`) | *I open a connection to SQLite.* |
| **Cursor** | /ˈkɜː.sər/ | Con trỏ | Đối tượng trung gian để gửi lệnh SQL (`execute`) và đọc từng dòng kết quả trả về | *The cursor runs a query in SQLite, and I commit it to save changes in the database.* |
| **Commit** | /kəˈmɪt/ | Cam kết / Chốt | Lệnh xác nhận lưu vĩnh viễn các thay đổi trong Transaction xuống đĩa | *The cursor runs a query in SQLite, and I commit it to save changes in the database.* |
| **Query** | /ˈkwɪə.ri/ | Câu hỏi truy vấn | Câu lệnh SQL gửi tới CSDL để tạo bảng, ghi, hoặc lấy dữ liệu | *The cursor runs a query in SQLite, and I commit it to save changes in the database.* |
| **Placeholder** | /ˈpleɪs.həʊl.dər/ | Ô giữ chỗ | Ký hiệu giữ chỗ (`?` trong SQLite, `%s` trong PostgreSQL) truyền tham số an toàn vào SQL | *I used a placeholder in an SQL query to pass values safely.* |
| **Scan** | /skæn/ | Quét toàn bộ | `SCAN` trong `EXPLAIN`: DB phải đọc lần lượt từng dòng cả bảng ($O(N)$) do không có chỉ mục phù hợp | *(Chờ bạn đặt câu)* |
| **Explain** | /ɪkˈspleɪn/ | Giải thích | Lệnh `EXPLAIN QUERY PLAN` / `EXPLAIN ANALYZE` xem kế hoạch tìm kiếm của DB trước khi thực thi | *(Chờ bạn đặt câu)* |
| **Trade-off** | /ˈtreɪd.ɒf/ | Sự đánh đổi | Được lợi mặt này phải chịu thiệt mặt khác (Index: Đọc nhanh ↔ Ghi chậm & tốn đĩa) | *(Chờ bạn đặt câu)* |
| **Log** | /lɒɡ/ | Nhật ký hải trình | Bản ghi lịch sử các sự kiện khi chương trình chạy, kèm ngày giờ và mức độ | *(Chờ bạn đặt câu)* |
| **Timestamp** | /ˈtaɪm.stæmp/ | Dấu đóng ngày giờ | Chuỗi ngày giờ chính xác gắn vào mỗi dòng log hoặc bản ghi dữ liệu | *(Chờ bạn đặt câu)* |
| **Level** | /ˈlev.əl/ | Cấp độ | Mức độ nghiêm trọng của dòng log (`DEBUG < INFO < WARNING < ERROR < CRITICAL`) | *(Chờ bạn đặt câu)* |
| **Hardcode** | /ˈhɑːd.kəʊd/ | Khắc cứng vào mã | Viết chết mật khẩu, khóa API, hoặc đường dẫn trực tiếp trong file code `.py` | *(Chờ bạn đặt câu)* |
| **Environment** | /ɪnˈvaɪ.rən.mənt/ | Môi trường | Môi trường chạy code (`Dev` / `Prod`); *Environment Variable* truyền cấu hình ngoài code qua `os.getenv()` | *(Chờ bạn đặt câu)* |
| **Finally** | /ˈfaɪ.nəl.i/ | Cuối cùng / Sau cùng | Khối lệnh sau `try/except` luôn chạy bất kể thành công hay lỗi, dùng đóng kết nối DB/tài nguyên | *(Chờ bạn đặt câu)* |
| **Retry** | /ˌriːˈtraɪ/ | Thử lại | Cơ chế tự động chạy lại thao tác lỗi tạm thời tối đa $N$ lần có khoảng nghỉ trước khi bỏ cuộc | *(Chờ bạn đặt câu)* |
| **Break** | /breɪk/ | Bẻ gãy / Dừng ngang | Từ khóa thoát hẳn ra khỏi vòng lặp `for`/`while` ngay lập tức (khác `continue`) | *(Chờ bạn đặt câu)* |
| **Sleep** | /sliːp/ | Ngủ | Hàm `time.sleep(n)` nhờ OS tạm dừng tiến trình đúng $n$ giây (nhường CPU) | *(Chờ bạn đặt câu)* |
| **Scheduler** | /ˈʃedʒ.uː.lər/ | Người lập thời khóa biểu | Bộ lập lịch của OS (Windows Task Scheduler / Linux `cron`) tự kích chạy pipeline đúng giờ không cần người bấm | *(Chờ bạn đặt câu)* |
| **Absolute Path** | /ˌæb.səˈluːt pɑːθ/ | Đường dẫn tuyệt đối | Địa chỉ đầy đủ từ ổ đĩa gốc (`C:\...\kho_hang.csv`), chạy từ thư mục nào cũng tìm đúng 1 chỗ | *(Chờ bạn đặt câu)* |

---

## 🔁 LỊCH ÔN TẬP NGẮT QUÃNG (LÝ THUYẾT CŨ ĐÃ TÍCH LŨY)
| Khái niệm | Nguồn | Lần ôn cuối | Ôn tiếp theo | Streak | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Idempotency & ETL fail-safe | [RESEARCH_07](file:///c:/Users/ACER/.gemini/antigravity/scratch/data-Engineer-mastery/00_HARDCORE_FOUNDATION/RESEARCH_07_ETL_FOUNDATION.md) | 2026-08-11 | 2026-08-18 | 1 | 🟡 Ôn lại sau 7 ngày |
| Read Replica & CDC (OLTP→OLAP sync) | [MODULE_01_SUMMARY](file:///c:/Users/ACER/.gemini/antigravity/scratch/data-Engineer-mastery/01_DATA_WAREHOUSING_SQL/MODULE_01_SUMMARY.md#L53) | 2026-08-11 | 2026-08-18 | 1 | 🟡 Ôn lại sau 7 ngày |
| Compute vs Storage (Spark vs SQL) | [RESEARCH_07](file:///c:/Users/ACER/.gemini/antigravity/scratch/data-Engineer-mastery/00_HARDCORE_FOUNDATION/RESEARCH_07_ETL_FOUNDATION.md) | 2026-08-11 | 2026-08-18 | 1 | 🟡 Ôn lại sau 7 ngày |
| SSH Tunneling (-L vs -R) | [RESEARCH_05](file:///c:/Users/ACER/.gemini/antigravity/scratch/data-Engineer-mastery/00_HARDCORE_FOUNDATION/RESEARCH_05_NETWORKING.md) | 2026-08-11 | 2026-08-18 | 1 | 🟡 Ôn lại sau 7 ngày |
| Cú pháp cron | [PROGRESS.md](file:///c:/Users/ACER/.gemini/antigravity/scratch/data-Engineer-mastery/PROGRESS.md#L25) | 2026-08-11 | 2026-08-18 | 1 | 🟡 Ôn lại sau 7 ngày |
| HAVING vs WHERE & Execution Order | [MODULE_01_SUMMARY](file:///c:/Users/ACER/.gemini/antigravity/scratch/data-Engineer-mastery/01_DATA_WAREHOUSING_SQL/MODULE_01_SUMMARY.md#L30) | 2026-08-11 | 2026-08-18 | 1 | 🟡 Ôn lại sau 7 ngày |
| Window Functions (Ranking, Lag/Lead) | [RESEARCH_02_WINDOW_FUNCTIONS.md](file:///c:/Users/ACER/.gemini/antigravity/scratch/data-Engineer-mastery/01_DATA_WAREHOUSING_SQL/RESEARCH_02_WINDOW_FUNCTIONS.md) | 2026-08-11 | 2026-08-18 | 3 | 🟡 Ôn lại sau 7 ngày |
| WAL Log & Transaction Isolation | [RESEARCH_07](file:///c:/Users/ACER/.gemini/antigravity/scratch/data-Engineer-mastery/00_HARDCORE_FOUNDATION/RESEARCH_07_ETL_FOUNDATION.md) | 2026-08-11 | 2026-08-25 | 1 | 🟢 Mới học — ôn sau 14 ngày |
| Delta Lake ACID & Copy-on-Write | [RESEARCH_04](file:///c:/Users/ACER/.gemini/antigravity/scratch/data-Engineer-mastery/02_DISTRIBUTED_SYSTEMS/RESEARCH_04_STORAGE_LAYER.md) | 2026-09-21 | 2026-09-28 | 1 | 🟢 Mới học — ôn sau 7 ngày |

---

## 🗺️ CÂY LỘ TRÌNH (TOÀN BỘ HÀNH TRÌNH ĐÃ HỌC & THỰC HÀNH MỚI)

```
DATA ENGINEERING MASTERY — Trung tâm Dữ liệu Quốc gia
│
├── ✅ MODULE 0: The Hardcore Foundation  (HOÀN THÀNH)
│   ├── ✅ Task 1: Linux & CLI / Storage Layout
│   ├── ✅ Task 2: Permissions & PoLP
│   ├── ✅ Task 3: Disk & LVM
│   ├── ✅ Task 4: Automation Cleanup Pipeline (Bash, 4 lớp bảo vệ)
│   ├── ✅ Task 5: Networking & SSH Tunneling (rsync, MITM)
│   ├── ✅ Task 6: Cron & Background Processes
│   ├── ✅ Task 7: ETL Foundation (Python pipeline, Idempotency)
│   └── ✅ Task 8: DSA & Disk I/O (Generator/yield, Buffering, Parquet)
│
├── ✅ MODULE 1: Data Warehousing & SQL Mastery  (HOÀN THÀNH)
│   ├── ✅ Task 1: DW Fundamentals (OLTP/OLAP, Star Schema, SQL cơ bản)
│   ├── ✅ Task 2: Window Functions (Ranking, Lag/Lead, Windows)
│   ├── ✅ Task 3: Data Modeling (Snowflake, SCD Type 1/2/3, Surrogate Key)
│   └── ✅ Task 4: Query Optimization (Index, EXPLAIN, Partition)
│
├── ✅ MODULE 2: Distributed Systems & Big Data  (HOÀN THÀNH)
│   ├── ✅ Task 2.0: Medallion Architecture & Cloud Storage
│   ├── ✅ Task 2.1: Hadoop Ecosystem (HDFS)
│   ├── ✅ Task 2.2: YARN — Resource Negotiator
│   ├── ✅ Task 2.3: Apache Spark Internals (RDD, DAG, Shuffling)
│   └── ✅ Task 2.4: Storage Layer (Delta Lake, Iceberg)
│
├── ✅ MODULE 3: Real-time Streaming  (HOÀN THÀNH)
│   ├── ✅ Task 3.1: Apache Kafka Fundamentals (Pub/Sub, Partitioning, Consumer Group, Replication, acks)
│   ├── ✅ Task 3.2: CDC (Change Data Capture) với Debezium & Kafka Connect
│   └── ✅ Task 3.3: Stream Processing với Spark Structured Streaming (Micro-batch, Watermark, Event Time)
│
├── ✅ MODULE 4: Orchestration & Data Quality  (HOÀN THÀNH)
│   ├── ✅ Task 4.1: Apache Airflow (DAG, Retry, Backfill, XCom, Zombie Task)
│   ├── ✅ Task 4.2: Great Expectations (Data Quality Gate, WAP, Quarantine, 6 Dimensions)
│   └── ✅ Task 4.3: dbt - Transform bằng SQL thuần (ref, Materialization, Incremental)
│
├── ✅ MODULE 5: Security & Data Governance  (HOÀN THÀNH)
│   ├── ✅ Task 5.1: Encryption (At-rest & In-transit) — 9.5/10
│   ├── ✅ Task 5.2: Data Privacy (Anonymization, Masking, Hashing) — 9.0/10
│   └── ✅ Task 5.3: Access Control (RBAC, ABAC, Row/Column-level Security) — 9.0/10
│
├── ✅ GIAI ĐOẠN THỰC HÀNH MỚI: Dự án xương sống 5 nấc (CSV chi tiêu — HOÀN THÀNH)
│   ├── ✅ Nấc 1: Đọc file, in từng dòng (Variable, String/Int, with open, for Loop, .strip)
│   ├── ✅ Nấc 2: Loại dòng lỗi (Ôn: Chất lượng dữ liệu — HOÀN THÀNH)
│   │   ├── ✅ 2.1 Tách cột với `.split(",")` & `List` (`[0], [1], [2]`)
│   │   ├── ✅ 2.2 Bỏ qua dòng tiêu đề (`Header`)
│   │   ├── ✅ 2.3 Điều kiện `if / elif / else` & kiểm tra số tiền hợp lệ
│   │   └── ✅ 2.4 Bắt lỗi `try / except` & đóng gói thành Hàm (`def Function`)
│   ├── ✅ Nấc 3: Ghi dữ liệu sạch & lỗi ra file mới (Ôn: ETL & Idempotency — HOÀN THÀNH)
│   │   ├── ✅ 3.1 Ghi file `mode="w"` vs `"a"` & tách 2 file (Sạch / Quarantine)
│   │   ├── ✅ 3.2 Thư viện `csv` (`DictReader` / `DictWriter`) & `Dict`
│   │   └── ✅ 3.3 Nâng cấp Idempotency & Generator (`yield`)
│   ├── ✅ Nấc 4: Nạp vào CSDL, truy vấn SQL (Ôn: Chỉ mục, Phân vùng, EXPLAIN — HOÀN THÀNH)
│   │   ├── ✅ 4.1 Kết nối DB bằng Python (`sqlite3` → PostgreSQL)
│   │   ├── ✅ 4.2 `CREATE TABLE`, `INSERT`, `SELECT` (`WHERE`/`GROUP BY`)
│   │   └── ✅ 4.3 Tạo B-Tree Index & soi `EXPLAIN QUERY PLAN` (Partition & `EXPLAIN ANALYZE` sang PostgreSQL Chặng 1)
│   └── ✅ Nấc 5: Chạy tự động hằng ngày (HOÀN THÀNH — chờ chốt mốc ôn 3–7 ngày)
│       ├── ✅ 5.1 Ghi `logging` thay `print` & tách bí mật ra ngoài code
│       ├── ✅ 5.2 Cơ chế `finally`, `Retry`, `os.path` & Lập lịch tự động (Windows Task Scheduler)
│       └── ✅ 5.3 Đóng gói hoàn chỉnh (`case/case_01_pipeline_chi_tieu/`) → Sẵn sàng mở rộng sang PostgreSQL / Airflow / Spark / Kafka
│
└── 🎯 GIAI ĐOẠN THỰC CHIẾN CƯỜNG ĐỘ CAO (Dự án cá nhân → Architecture & Governance)
    ├── 🔄 Chặng 1 (Tuần 1–2): Git (`.gitignore`/`.env`) + Docker (WSL2) + PostgreSQL (`psycopg2`, Star Schema, SCD2, Partition, `EXPLAIN ANALYZE`)
    ├── Chặng 2 (Tuần 3–4): Apache Airflow + dbt (dựng tối thiểu thông luồng, Retry, Backfill, Data Quality)
    ├── Chặng 3 (Tuần 5–6): PySpark + Parquet / Delta Lake (dựng tối thiểu, soi Spark UI: `Lazy Evaluation`, `Shuffle`, `Data Skew`)
    ├── Chặng 4 (Tuần 7–8): Apache Kafka + Streaming + Capstone End-to-End lên GitHub (kèm README kịch bản lỗi & phục hồi)
    └── Chặng 5 (Tầng Đỉnh): Data Architecture & Data Governance thực chiến (Medallion/Lakehouse, Lineage, Catalog, Access Control, Trade-off thiết kế)
```

---

## 📋 NHẬT KÝ TOÀN KHÓA (2026-03-14 → HIỆN TẠI)

| Ngày | Module/Task | Việc đã làm | Trạng thái |
|---|---|---|---|
| 2026-03-14 | M0/T1 | Storage Layout, Data Life Cycle | ✅ Hoàn thành |
| 2026-03-15 | M0/T2 | Permissions, PoLP (chmod 711/700) | ✅ Hoàn thành |
| 2026-03-15 | M0/T3 | Disk, LVM, Zero Downtime Expansion | ✅ Hoàn thành |
| 2026-03-21 | M0/T4 | Bash cleanup script, 4-layer protection | ✅ Hoàn thành |
| 2026-04-01 | M0/T5 | SSH Tunneling, rsync, MITM, Lab 63 tỉnh | ✅ Hoàn thành |
| 2026-04-05 | M0/T6 | Cron, PATH env, nohup, background process | ✅ Hoàn thành |
| 2026-04-07 | M0/T7 | Python ETL pipeline, Idempotency | ✅ Hoàn thành |
| 2026-?? | M0/T8 | Generator/yield, Buffering, Parquet vs CSV | ✅ Hoàn thành |
| 2026-06-30 | M1/T1 | Ôn tập OLTP/OLAP, Star Schema, Execution Order | ✅ Hoàn thành |
| 2026-07-02 | M1/T2 | Hoàn thành thực hành Lab 3 Challenges Window Functions | ✅ Hoàn thành |
| 2026-07-02 | M1/T3 | Giao bài nghiên cứu Snowflake/Star Schema & SCD | ⏳ Đang nghiên cứu |
| 2026-08-11 | ÔN TẬP | Phiên ôn tập kích hoạt lại 6 khái niệm bị quên (83 ngày gap) | ✅ Hoàn thành |
| 2026-08-11 | ÔN TẬP | Sửa 3 câu trả lời sai trong RESEARCH_07 & MODULE_01_SUMMARY | ✅ Hoàn thành |
| 2026-08-11 | MỚI | Học thêm: WAL Log tuần tự, ROLLBACK pending | ✅ Đã giải đáp qua Audit |
| 2026-08-11 | AUDIT | Kích hoạt Chế độ Hiệu trưởng. Học viên phân biệt được WAL (Write-optimized) vs SCD (Read-optimized) | ✅ PASS |
| 2026-08-12 | M1/T3-A | Sửa lỗi tư duy Fact/Dimension. Đang học lý thuyết SCD Type 1, 2 | ⏳ Đang làm |
| 2026-08-16 | M1/T3-A | Vượt qua bài kiểm tra thảm họa kiểm toán SCD Type 1. Hoàn thành Task 1.3-A | ✅ Hoàn thành |
| 2026-08-19 | M1/T3-B | Bắt đầu Task 1.3-B. Phân tích kiến trúc Medallion (OLTP -> CDC -> OLAP). Chờ làm bài tập Star Schema | ⏳ Đang làm |
| 2026-08-20 | M1/T3-B | Thiết kế bảng Fact. Vượt qua câu hỏi JOIN Star vs Snowflake (4 vs 6 joins). Hoàn thành Task 1.3-B | ✅ Hoàn thành |
| 2026-08-21 | M1/T3-C | Viết SQL tạo SCD Type 2. Vượt qua bài kiểm tra Surrogate Key bảo vệ tính đúng đắn của lịch sử. Hoàn thành Task 3 | ✅ Hoàn thành |
| 2026-08-23 | M1/T4-A | Giải thích B-Tree Index, EXPLAIN QUERY PLAN. Phân tích O(log n) vs O(n). Hoàn thành Task 1.4-A | ✅ Hoàn thành |
| 2026-08-24 | M1/T4-B | Học Range/List Partition và Partition Pruning. Khai báo SQL PostgreSQL. Trả lời đúng cơ chế cắt giảm I/O. Hoàn thành Task 1.4-B | ✅ Hoàn thành |
| 2026-08-25 | M1/T4-C | EXPLAIN vs EXPLAIN ANALYZE. BEGIN/ROLLBACK để X-quang DELETE an toàn. Đọc output Seq Scan, phát hiện ảo tưởng Statistics, kê đơn ANALYZE + INDEX. Hoàn thành Task 1.4-C & toàn bộ Module 1 | ✅ Hoàn thành |
| 2026-09-02 | M2/T2.0 | Medallion Architecture: Bronze/Silver/Gold. Parquet open format. Storage-compute separation. Thiết kế 3 layer cho Bộ Nội Vụ 63 tỉnh. Validation rules Silver layer. | ✅ Hoàn thành |
| 2026-09-07 | M2/T2.1 | HDFS: NameNode/DataNode, Block size, Replication Factor. Tính toán dung lượng cho 800GB dân số. Phân tích Small Files Problem & cạn kiệt RAM NameNode. Hoàn thành Task 2.1 | ✅ Hoàn thành |
| 2026-09-08 | M2/T2.2 | YARN: RM, NM, AM, Container. Phân bổ tài nguyên 5 node, so sánh FIFO vs Fair Scheduler, luồng thu hồi Container. Hoàn thành Task 2.2 | ✅ Hoàn thành |
| 2026-09-18 | M2/T2.3 | Spark Internals: In-Memory vs MapReduce, RDD Lineage, Lazy Evaluation & Catalyst Optimizer, Narrow/Wide Dependency, Shuffling, OOM & Data Skew. Hoàn thành Task 2.3 | ✅ Hoàn thành |
| 2026-10-01 | M3/T3.1 | Hoàn thành xuất sắc Task 3.1 Kafka Fundamentals (Sát hạch 8.9/10, tạo KAFKA_VISUAL_REFERENCE.md). | ✅ Hoàn thành |
| 2026-10-01 | M3/T3.2 | Bắt đầu Task 3.2 CDC Debezium & Kafka Connect. Đã hoàn thành Tầng 1, 2. Nâng chuẩn phản biện Production Reality cho Tầng 3, 4, 5. | ⏳ Đang làm |
| 2026-10-12 | M3/T3.2 | Hoàn thành xuất sắc Task 3.2 (Test 7.5/10). Chuẩn hóa thuật ngữ Tiếng Anh IPA, lab mô phỏng REPLICA IDENTITY, thiết lập quy tắc bắt buộc vào kiến trúc Mentor. | ✅ Hoàn thành |
| 2026-10-12 | M3/T3.3 | Bắt đầu Task 3.3 Spark Structured Streaming. Thấu suốt Unbounded Table, Stream-Table Duality, 3 Output Modes, Event Time vs Processing Time, Watermark & Late Data qua case Grab. | ⏳ Đang làm |
| 2026-10-31 | M3/T3.3 | Hoàn thành Task 3.3. Nắm 5 tầng: Unbounded Table, Micro-batch, Event Time, Watermark/OOM, Trade-off Flink vs Batch. Code fraud detection CCCD (countDistinct, update mode, Lambda Architecture). | ✅ Hoàn thành |
| 2026-10-31 | MODULE 3 | **HOÀN THÀNH TOÀN BỘ MODULE 3** — Kafka → CDC Debezium → Spark Structured Streaming. | ✅ 🎉 |
| 2026-10-31 | ÔN TẬP | Phiên ôn tập 10 câu toàn bộ Module 0-3. Điểm TB 8.3/10. Điểm yếu: chmod x/r/w, HDFS NameNode roles, Lazy Evaluation. | ✅ Hoàn thành |
| 2026-11-09 | M4/T4.1 | Hoàn thành Task 4.1 Apache Airflow (8.6/10). Nắm vững DAG, Retry/Dependency vs Cron, XCom metadata-only, Catchup song song, Zombie Task (Heartbeat) và Trigger Rules (`one_failed` vs `all_done`). | ✅ Hoàn thành |
| 2026-11-11 | M4/T4.2 | Hoàn thành xuất sắc Task 4.2 Great Expectations (8.8/10). Làm chủ WAP, Quarantine vs Circuit Breaker, Incremental Validation, tách bạch `to_not_be_null(mostly)` vs `to_be_between`, và bản chất Storage vs Compute. | ✅ Hoàn thành |
| 2026-11-14 | M4/T4.3 | Hoàn thành xuất sắc Task 4.3 dbt (9.2/10). Nắm vững chữ T trong ELT, cơ chế 2 pha của `ref()`, chiến lược `view`/`table`/`incremental`, `unique_key` chống trễ & nhân đôi, phân vai Airflow vs PySpark vs dbt. | ✅ Hoàn thành |
| 2026-11-14 | MODULE 4 | **HOÀN THÀNH TOÀN BỘ MODULE 4** — Airflow → Great Expectations → dbt. | ✅ 🎉 |
| 2026-11-16 | M5/T5.1 | Hoàn thành xuất sắc Task 5.1 Encryption (9.5/10). Làm chủ At-Rest (TDE) vs In-Transit (TLS), Symmetric (AES) vs Asymmetric (RSA/Digital Signature), Envelope Encryption (DEK/KEK/HSM), và Trade-off mất B-Tree Range Scan khi mã hóa cấp độ cột. | ✅ Hoàn thành |
| 2026-11-22 | M5/T5.2 | Hoàn thành Task 5.2 Data Privacy (9.0/10). Phân biệt Encryption/Hashing/Masking, Many-to-Many Join Explosion khi dùng Masking làm khóa JOIN, Linkage Attack & Quasi-Identifier, K-Anonymity (Generalization), Static vs Dynamic Masking. | ✅ Hoàn thành |
| 2026-11-23 | M5/T5.3 | Hoàn thành Task 5.3 Access Control (9.0/10). Nắm AuthN vs AuthZ, RBAC vs ABAC (Role Explosion & Master Data địa giới 3 cấp), chặn Inference Attack, RLS bypass bởi OWNER (PoLP), Service Account, Privilege Creep, Shadow IT. | ✅ Hoàn thành |
| 2026-11-23 | MODULE 5 | **HOÀN THÀNH TOÀN BỘ MODULE 5 & LỘ TRÌNH LÝ THUYẾT 6 MODULE (M0→M5)!** | ✅ 🎉 |
| 2026-11-26 | THỰC HÀNH | Thiết lập `AGENTS.md` mới & hoàn thành **Nấc 1** Dự án xương sống (`chi_tieu.csv`, `bai1_bien.py`, `bai2_doc_file.py`, `nac1_doc_file.py`): nắm chắc `Variable`, `String`/`Integer`, lỗi `TypeError`, `with open` (đóng file sớm, không tự retry), `for` Loop (biến tạm giữ giá trị), `.strip()`, biến đếm `dem += 1`. Lên chương trình dài hạn 5 Nấc. | ✅ Xong Nấc 1 |
| 2026-11-27 | THỰC HÀNH | Hoàn thành xuất sắc **Nấc 2** (`4_bai3_tach_cot.py` → `7_bai6_ham_loc.py`): nắm chắc `.split(",")`, `List`, `Index` 0-based, 2 lớp `.strip()`, bỏ qua `Header`, `if/else`, `.isdigit()`, `try/except IndexError` và đóng gói `def Function` (`Parameter`, `Argument`, `Return` vs `print`). Đã lưu trọn giáo trình tại `NAC_02_LOAI_DONG_LOI.md`. | ✅ Xong Nấc 2 |
| 2026-11-28 | THỰC HÀNH | Qua ôn 1 ngày Nấc 1–2 (`8_on_tap_27_11.py` viết lại từ file trống). Học `len()`, `continue`, short-circuit `and`, `set` (`Hash Table`, không giữ thứ tự); tự debug `IndexError`, `ValueError`, lỗi vị trí lọc trống trước trùng lặp. Vá đủ 6 ca biên (thiếu/dư cột `1,000,000`, rỗng, số `0`, khoảng trắng giữa số, trống, trùng lặp). | ⏳ Chờ ôn 1–3–7 ngày |
| 2026-12-02 | THỰC HÀNH | Qua ôn 3 ngày Nấc 1–2 (`9_on_tap_29_11.py`). Hoàn thành Nấc 3 Mục 3.1 (`10_nac3_ghi_file.py`: tách ghi 2 file `chi_tieu_sach.csv` & `chi_tieu_loi.csv` dùng `mode="w"` Idempotent, tự sửa 4 lỗi `\n`, ép `int` cho số `0`, `set`, `continue`) và Mục 3.2A (`11_bai_dict.py`: `dict`, `KeyError`, `.get()`). | ⏳ Chờ ôn 1–3–7 ngày |
| 2026-12-04 | THỰC HÀNH | Qua ôn 1 ngày Mục 3.1 & `dict` (`12_on_tap_03_12.py`). Hoàn thành Mục 3.2B (`13_bai_dictreader.py`, `14_nac3_csv.py`): nắm `csv.DictReader`/`DictWriter`, tự phát hiện bẫy dấu cách trước `"` (`skipinitialspace=True`), `None in dong` / `None in dong.values()`, `extrasaction="ignore"` chỉ cho file lỗi, và bản chất `tuple` bất biến (vỏ + ruột) để bỏ vào `set`. | ⏳ Chờ ôn 1–3–7 ngày |
| 2026-12-07 | THỰC HÀNH | Qua ôn Nấc 3 (`15_on_tap_6_12.py` — viết lại từ file trống, tự mở rộng thêm file `chi_tieu_trung_v3.csv`): chốt xong `and` vs `or`, vị trí khóa `tuple` `.strip()` bên trong nhánh sạch để tránh `None.strip()`, và chốt Sổ từ (`Import`, `Module`, `Parse`, `None`, `Field`). | ⏳ Chờ ôn 3–7 ngày |
| 2026-12-12 | THỰC HÀNH | Hoàn thành bài đổi đề không nhìn tài liệu (`16_on_csv_doi_de.py`, `kho_hang.csv`): nắm chắc `None in dong` vs `None in dong.values()` vs `.strip() == ""`, vá đủ ca biên dấu cách cuối dòng và `ton_kho` chữ (`abc`). Chốt **Đã đạt** mốc 7 ngày cho Nấc 1, `Function`, `set`, `mode="w"`, `dict` và qua mốc ôn 3 ngày `csv`. | ✅ Đạt mốc 7 ngày |
| 2026-12-13 | THỰC HÀNH | Hoàn thành **Mục 3.3 & Nấc 3/5** (`17_bai_yield.py`, `18_nac3_generator.py`): nắm bản chất `Generator`/`yield`/`next()`/`StopIteration`, tách tầng đọc-lọc bằng `yield` sang `DictWriter` (`chi_tieu_sach_v4.csv` sạch 4 dòng không dấu cách cuối), tự sửa lỗi `set` vs `dict` (`{}`), thứ tự Phễu 5 bước và `encoding="utf-8"`. Lưu sổ tay [MEO_ON_TAP_PYTHON_DE.md](du_an_chi_tieu/nhat_ky_giang_day/MEO_ON_TAP_PYTHON_DE.md). | ✅ Xong Nấc 3 (chờ ôn 1–3–7 ngày) |
| 2026-12-13 (tối) | THỰC HÀNH | Qua ôn 1 ngày `Generator` (`yield`) bằng bài đổi đề từ file trống (`19_on_yield_kho_hang.py` → `kho_hang_sach_v2.csv` sạch 5 dòng, tự vá lỗi thiếu `.strip()` làm rớt dòng `giày`). Mở khóa **Nấc 4** và hoàn thành **Mục 4.1 & 4.2** (`20_bai_sqlite_ket_noi.py`, `21_nac4_nap_sqlite.py`: ghép trọn pipeline CSV → Phễu 5 bước → `yield` → SQLite `DELETE` + `INSERT` Placeholder `?` + `WHERE`/`GROUP BY`/`SUM` Idempotent). | ✅ Xong Mục 4.1–4.2 (chờ ôn 1–3–7 ngày) |
| 2026-12-14 | THỰC HÀNH | Qua ôn 1 ngày `sqlite3` & tự gõ SQL thuần bài đổi đề (`22_on_sql_kho_hang.py`, `kho_hang.db`): Phễu 5 bước sạch không Dead Code, ép `int()` trong `yield`, tách `conn.commit()` sau pha Ghi, tự viết `WHERE`/`ORDER BY`/`SUM`/`GROUP BY`/`HAVING SUM(gia)` chuẩn PostgreSQL. Cập nhật [MEO_ON_TAP_PYTHON_DE.md](du_an_chi_tieu/nhat_ky_giang_day/MEO_ON_TAP_PYTHON_DE.md). | ✅ Qua ôn 1 ngày 4.1–4.2 |
| 2026-12-15 | THỰC HÀNH | Hoàn thành **Mục 4.3 & Nấc 4/5** (`23_bai_explain_index.py`, `24_nac4_do_toc_do_index.py`): chụp X-quang `EXPLAIN QUERY PLAN` (`SCAN` → `SEARCH USING INDEX`), tự đo tốc độ Index trên 200.000 dòng nhanh gấp ~100 lần, kiểm chứng bẫy `LIKE '%laptop%'` làm hỏng Index quay về `SCAN`. Chuẩn bị lên **Nấc 5/5**! | ✅ Xong Nấc 4 (chờ ôn 1–3–7 ngày) |
| 2026-12-17 | THỰC HÀNH | Qua bài tổng ôn Nấc 3–4 từ file trống (`25_tong_on_nac3_4.py`): Phễu 5 bước dùng short-circuit `or`, `yield`, `sqlite3`, tự sửa `GROUP BY`/`HAVING` chuẩn PostgreSQL, `EXPLAIN QUERY PLAN` trước/sau Index. Chốt **Đã đạt** mốc 7 ngày `csv`, qua mốc 3 ngày `yield` & `sqlite3`, mốc 1 ngày `Index`/`EXPLAIN` → **Mở khóa Nấc 5/5**! | ✅ Mở Nấc 5/5 |
| 2026-12-18 | THỰC HÀNH | Hoàn thành **Mục 5.1** (`26_bai_logging.py`, `27_bai_env.py`, `28_nac5_logging_env.py`): nắm `logging` (`basicConfig` đầu file, mức `DEBUG`/`INFO`/`WARNING`/`ERROR`, `mode="a"`), tách cấu hình bằng `os.getenv()` & PowerShell `$env:`, bắt lỗi `try/except Exception as e` ghi dòng `ERROR` chuẩn ra `pipeline_prod.log` khi thiếu file mà không sửa code. | ✅ Xong Mục 5.1 (chờ ôn 1–3–7 ngày) |
| 2026-12-22 | THỰC HÀNH | Qua bài tổng ôn đổi đề từ file trống (`29_on_tap_nac5_1.py`, `kho_hang.csv`, luật `ton_kho >= 0` & `gia > 0`): tự sửa 5 lỗi (`.isdigit()`, `int(gia)`, `.strip()`, `else:` sau `yield`, `DELETE FROM`), tự thêm 4 dòng test bẩn/trùng và kiểm chứng Kịch bản 2 bằng `$env:FILE_CSV` ra đúng `ERROR` trong `kho_hang_prod.log`. Chốt **Đã đạt** mốc 7 ngày `Generator` & `sqlite3`, qua mốc ôn Mục 5.1 → **Mở khóa Mục 5.2**. | ✅ Đạt mốc 7 ngày Nấc 3–4 |
| 2026-12-22 (chiều) | THỰC HÀNH | Hoàn thành **Mục 5.2A–B (`finally` & `Retry`)** (`30_bai_finally.py`, `31_bai_retry.py`, `32_nac5_retry_finally.py`): nắm chắc `conn = None` + `if conn:` chống `NameError`, `finally` luôn chạy kể cả khi `break`, phân biệt `break` vs `continue`, `range(1, N+1)`, `time.sleep`, `logging.critical`. Kiểm chứng đủ 2 kịch bản ra đúng `kho_hang_final.log`. | ⏳ Chờ ôn 1–3–7 ngày |
| 2026-12-23 | THỰC HÀNH | Qua mốc ôn 1 ngày `finally` + `Retry` từ file trống (`33_on_finally_retry.py`, `on_retry.log`): tự soi 3 câu hỏi Bậc 1 sửa sạch `\n` thừa, đảo đúng chiều `time.sleep` vào `lan < SO_LAN_THU`, ghi `{e}` vào `CRITICAL`, đóng DB đủ 3 lần. Bắt đầu **Mục 5.2C (Absolute Path & Windows Task Scheduler)**. | ✅ Qua ôn 1 ngày 5.2A–B |
| 2026-12-23 (tối) | THỰC HÀNH | Hoàn thành **Mục 5.2C (Absolute Path & Windows Task Scheduler)**: tự kiểm chứng bẫy đường dẫn tương đối mọc file nhầm ở thư mục cha, vá bằng `os.path.dirname(os.path.abspath(__file__))` + `os.path.join(...)`, cấu hình `PipelineKhoHang` trên `taskschd.msc` (để trống `Start in`) chạy thành công lúc `21:01:48` sinh đúng `kho_hang_prod12.db` và `kho_hang_final12.log`. | ⏳ Chờ ôn 1–3–7 ngày |
| 2026-12-23 (khuya) | THỰC HÀNH | Hoàn thành **Mục 5.3 & DỰ ÁN XƯƠNG SỐNG 5/5 NẤC** (`case/case_01_pipeline_chi_tieu/`): đóng gói độc lập `pipeline.py` gom trọn 5 Nấc (CSV → Generator → SQLite + Index + `GROUP BY` → `logging` + `os.getenv` + `os.path` + `Retry` + `finally`), tự soi log theo gợi ý Bậc 1 vá `break`, `time.sleep(SO_GIAY)`, tổng kết đếm & log đóng DB; tự viết `readme.md` đầu tay đủ cách chạy và 2 bẫy Task Scheduler. | ✅ Xong 5/5 Nấc |

---

## 📂 SƠ ĐỒ FILE (Tìm tài liệu nhanh)

```
data-Engineer-mastery/
├── AGENTS.md                           ← QUY TẮC CHO AI MENTOR (Tự động nạp)
├── DASHBOARD.md                        ← FILE NÀY (Đọc đầu tiên)
├── NEURAL_LEARNING_MAP.md              ← 🧠 BẢN ĐỒ LIÊN KẾT THẦN KINH & ÔN LUYỆN
├── HABIT_TRACKER.md                    ← BẢNG KỶ LUẬT THÉP & CHECK-IN HÀNG NGÀY
├── MASTERY_PLAN.md                     ← Lộ trình tổng thể & cam kết
├── GLOSSARY_AND_CONCEPTS.md            ← Từ điển thuật ngữ
├── PROGRESS.md                         ← Nhật ký chi tiết từng Task
├── 00_HARDCORE_FOUNDATION/
├── 01_DATA_WAREHOUSING_SQL/
├── 02_DISTRIBUTED_SYSTEMS/
├── 03_REALTIME_STREAMING/
├── 04_ORCHESTRATION/
├── 05_SECURITY_GOVERNANCE/
└── cases/                              ← Kho tích lũy các case thực hành tự code
```
