# ⚡ RESEARCH 03 — STREAM PROCESSING VỚI SPARK STRUCTURED STREAMING

> **Task:** 3.3 | **Module:** 3 — Real-time Streaming & Integration  
> **Ngày bắt đầu:** 2026-10-12  
> **Trạng thái:** 🔄 Đang học  

---

## 🎯 Mục tiêu đầu ra (Learning Outcomes)
Sau khi hoàn thành bài nghiên cứu này, bạn làm chủ các năng lực cốt lõi:
1. **Triết lý Bảng Vô Hạn (Unbounded Table):** Hiểu cách Spark Structured Streaming trừu tượng hóa dòng dữ liệu vô tận thành một bảng liên tục được append dữ liệu mới.
2. **Cơ chế Micro-batch vs Continuous:** Nắm vững cách Spark chia nhỏ stream thành các micro-batch cực nhanh (độ trễ ~100ms) để tái sử dụng toàn bộ sức mạnh tối ưu hóa của Catalyst Optimizer từ Spark SQL.
3. **Phân biệt 3 loại thời gian:** Phân biệt rạch ròi **Event Time** (thời điểm xảy ra sự kiện ở đời thực), **Ingestion Time** (thời điểm vào Kafka), và **Processing Time** (thời điểm worker Spark bắt đầu tính toán).
4. **Watermarking & Late Data:** Hiểu cơ chế Watermark đóng vai trò "hạn chót" để chấp nhận dữ liệu đến muộn và tự động dọn dẹp RAM (State Store) chống sập hệ thống (OOM).
5. **3 Chế độ đầu ra (Output Modes):** Sử dụng chính xác `Append`, `Update`, và `Complete` tùy theo bài toán có hay không có Aggregation/Windowing.

---

## 🔗 Kết nối kiến thức cũ

```
Module 2 — Task 2.3 (Spark Internals):
  Bạn đã biết Spark xử lý dữ liệu Batch qua DataFrame, Catalyst Optimizer và DAG.
  → Spark Structured Streaming mang 100% cú pháp DataFrame đó sang thế giới Streaming! Viết code streaming giống hệt như viết code batch.

Task 3.1 & 3.2 (Kafka & CDC Debezium):
  Kafka là nơi chứa hàng triệu event biến động được Debezium bơm vào liên tục.
  → Spark Structured Streaming đứng ở đầu ra của Kafka, đóng vai trò là Consumer siêu mạnh mẽ để tính toán, làm giàu dữ liệu và đẩy xuống Delta Lakehouse.
```

---

## 📖 Từ Điển Thuật Ngữ Cốt Lõi (Key Terminology & IPA Pronunciation)

| Thuật ngữ Tiếng Anh | Phiên âm IPA / Loại từ | Nghĩa đen đời thường (Bẻ khóa) | Nghĩa kỹ thuật chuyên ngành cần nhớ |
|---|---|---|---|
| **Stream Processing** | /striːm ˈprəʊ.ses.ɪŋ/ (n) | Xử lý dòng suối | Xử lý dữ liệu liên tục theo thời gian thực ngay khi từng sự kiện vừa phát sinh. |
| **Unbounded Table** | /ʌnˈbaʊn.dɪd ˈteɪ.bəl/ (n) | Cái bàn không có ranh giới/đáy | Mô hình tư duy cốt lõi của Spark: Coi dòng stream như một bảng dữ liệu vô tận, dòng mới liên tục được thêm vào đáy. |
| **Micro-batch** | /ˈmaɪ.krəʊ bætʃ/ (n) | Lô hàng siêu nhỏ | Cơ chế gom các sự kiện trong một khoảng thời gian cực ngắn (vd: 500ms) thành một mẻ nhỏ để xử lý bằng Spark Engine. |
| **Event Time** | /ɪˈvent taɪm/ (n) | Giờ xảy ra sự kiện | Thời điểm thực tế sự kiện diễn ra tại thiết bị người dùng (được nhúng trong dữ liệu, vd: lúc quẹt thẻ ở cây ATM). |
| **Processing Time** | /ˈprəʊ.ses.ɪŋ taɪm/ (n) | Giờ xử lý | Thời điểm đồng hồ của máy chủ Spark thực sự chạm tay vào xử lý bản tin đó. |
| **Late Data** | /leɪt ˈdeɪ.tə/ (n) | Dữ liệu đến trễ | Bản tin bị gửi muộn hơn bình thường do mạng di động yếu, nghẽn mạng hoặc thiết bị bị mất sóng tạm thời. |
| **Watermark** | /ˈwɔː.tə.mɑːk/ (n) | Vạch ngấn nước lũ | Mốc thời gian "hạn chót" cho phép dữ liệu đến muộn. Dữ liệu trễ hơn vạch này sẽ bị vứt bỏ để giải phóng RAM. |
| **State Store** | /steɪt stɔːr/ (n) | Kho lưu trữ trạng thái | Bộ nhớ RAM (hoặc RocksDB trên đĩa) lưu giữ các phép tính tích lũy trung gian (vd: tổng tiền tạm tính trong 10 phút). |
| **Tumbling Window** | /ˈtʌm.blɪŋ ˈwɪn.dəʊ/ (n) | Cửa sổ lộn nhào (không đè nhau) | Cửa sổ thời gian cố định, không chồng lấn (vd: 0h-1h, 1h-2h, 2h-3h). |
| **Sliding Window** | /ˈslaɪ.dɪŋ ˈwɪn.dəʊ/ (n) | Cửa sổ trượt (chồng lấn nhau) | Cửa sổ thời gian trượt đều đặn và chồng lên nhau (vd: cửa sổ 10 phút, trượt mỗi 5 phút một lần). |
| **Checkpoint Directory** | /ˈtʃek.pɔɪnt daɪˈrek.tər.i/ (n) | Thư mục trạm kiểm soát | Thư mục trên HDFS/S3 lưu trữ tiến độ offset và state, giúp stream tự hồi phục chính xác điểm dừng khi server bị crash. |
| **Output Mode** | /ˈaʊt.pʊt məʊd/ (n) | Chế độ xuất kết quả | Cách Spark ghi kết quả của từng micro-batch ra ngoài: `Append` (chỉ dòng mới), `Update` (dòng thay đổi), `Complete` (toàn bộ bảng). |

---

## 🧠 Framework 5 Tầng — Spark Structured Streaming

### Tầng 1 — WHAT
> *(Viết định nghĩa bằng lời của BẠN — 1 câu, không dùng thuật ngữ rườm rà)*

```
Unbounded Table là một mô hình tư duy — Spark coi dòng stream từ Kafka như một bảng
không có đáy, dữ liệu mới liên tục được append vào đáy bảng đó, và ta có thể chạy
query SQL (GROUP BY, COUNT, FILTER...) trên bảng này y hệt như batch, Spark tự động
chạy lại query đó mỗi khi có dòng mới đến.

Ví dụ: Bảng giao dịch ATM toàn quốc — mỗi lần quẹt thẻ là một dòng mới ập vào đáy.
Spark ngồi trên đó, liên tục đếm số lần quẹt theo từng cửa sổ 10 phút.
```

---

### Tầng 2 — HOW (Cơ chế hoạt động & Cú pháp kỹ thuật)

#### 1. Cú pháp cơ bản: `readStream` $\rightarrow$ `writeStream`
```python
# Đọc dòng stream từ Kafka:
df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "cdc.db_danso.nhan_khau") \
    .load()

# Xử lý và ghi ra Delta Lake:
query = df.writeStream \
    .format("delta") \
    .outputMode("append") \
    .option("checkpointLocation", "/path/to/checkpoint") \
    .start("/path/to/delta/table")
```

#### 2. Phân biệt 3 Chế độ đầu ra (Output Modes)
```
1. APPEND Mode:
   - Chỉ ghi những dòng MỚI HOÀN TOÀN — không bao giờ sửa dòng cũ.
   - Dùng khi KHÔNG có Aggregation (filter, transform đơn giản).
   - Spark CẤM dùng Append với Aggregation không có Watermark vì:
     COUNT(*) thay đổi mỗi micro-batch → dòng đó không còn là "mới hoàn toàn"
     → Spark không biết khi nào window "đóng cửa" để ghi ra an toàn.
   - Khi có Watermark: Spark biết window đã đóng → mới cho phép Append.

2. UPDATE Mode:
   - Ghi ra những dòng CÓ THAY ĐỔI trong micro-batch vừa rồi (dù mới hay cũ).
   - Tiết kiệm băng thông: dòng không đổi → không ghi lại.
   - Tốt cho fraud detection: COUNT thay đổi → ghi ngay → phát hiện nhanh.
   - Khác Append: Update ghi lại dòng cũ khi giá trị thay đổi; Append thì không.

3. COMPLETE Mode:
   - Ghi ra TOÀN BỘ bảng kết quả sau mỗi micro-batch (kể cả dòng không đổi).
   - Dùng cho dashboard leaderboard cần snapshot đầy đủ.
   - NGUY HIỂM: Stream chạy nhiều năm → hàng triệu CCCD tích lũy trong State Store
     → Mỗi batch ghi lại toàn bộ → RAM/disk vỡ (OOM).
```

#### 3. Cơ chế Cửa sổ (Windowing) & Watermark
```
Cú pháp Sliding Window:
  groupBy(window(col("event_time"), "10 minutes", "2 minutes"))
           ↑ cột thời gian    ↑ kích thước cửa sổ  ↑ bước trượt

  Ví dụ: Cửa sổ 10 phút, trượt mỗi 2 phút:
    [22:00 - 22:10], [22:02 - 22:12], [22:04 - 22:14], ...
    → Một event lúc 22:05 xuất hiện trong NHIỀU cửa sổ chồng lấn nhau.

Cú pháp Watermark:
  withWatermark("event_time", "5 minutes")
  → Chấp nhận dữ liệu trễ tối đa 5 phút so với Event Time lớn nhất đã thấy.

Cách Watermark di chuyển:
  Event Time lớn nhất Spark thấy = 22:45:00
  Watermark = 22:45:00 - 5 phút = 22:35:00  ← vạch hạn chót

  Event lúc 22:36 → ✅ chấp nhận (còn trong vùng)
  Event lúc 22:34 → ❌ Silently Dropped (quá vạch, không báo lỗi!)
  State Store của window 22:20-22:30 → 🗑️ tự động xóa khỏi RAM

  Vạch Watermark TỰ ĐỘNG DI CHUYỂN về phía trước theo Event Time lớn nhất.
  Không đứng yên — nó trượt theo dòng thời gian thực của dữ liệu.
```

---

### Tầng 3 — WHY
> *(Tại sao trong bài toán thời gian thực, Event Time và Watermark là sự sống còn?)*

```
1. Tại sao KHÔNG ĐƯỢC dùng Processing Time cho số liệu kinh doanh:

   Kịch bản: Giao dịch xảy ra lúc 23:59:58 ngày 31/12/2026.
   Do nghẽn mạng, Spark nhận được lúc 00:00:03 ngày 01/01/2027.

   Nếu dùng Processing Time (đồng hồ máy chủ Spark):
   → Giao dịch được ghi vào báo cáo năm 2027, không phải 2026.
   → Doanh thu năm 2026 bị thiếu → Báo cáo kiểm toán SAI.
   → Thuế TNDN tính sai năm → Bị truy thu thuế.
   → KPI doanh thu năm 2026 thiếu → Thưởng nhân viên bị oan.

   Event Time = timestamp được ghi vào dữ liệu TẠI THIẾT BỊ lúc giao dịch xảy ra.
   → Luôn chính xác bất kể network delay bao lâu.

2. Tại sao không có Watermark → hệ thống chắc chắn sập OOM:

   Spark phải giữ kết quả tính toán trung gian (State Store) trong RAM.
   Nếu không có giới hạn chờ:
   → State Store tích lũy mãi cho mọi Event Time có thể đến trễ.
   → Hàng triệu CCCD × hàng nghìn window = RAM Executor cạn kiệt.
   → Job bị kill → Out Of Memory Error → toàn bộ stream sập.

   Watermark = "hạn chót" → sau vạch này, dọn sạch State Store.
   Đánh đổi: Chấp nhận mất một ít late data để hệ thống không bao giờ sập.
```

---

### Tầng 4 — FAILURE & CẠM BẪY PRODUCTION
> *(Những thảm họa thực tế khi vận hành Spark Streaming)*

```
1. Thảm họa State Store Bloat:
   Watermark đặt "7 ngày" trong hệ thống hàng triệu giao dịch/giây:
   → State Store phải giữ 7 ngày × hàng triệu CCCD × hàng nghìn window.
   → RAM Executor cạn kiệt → OOM Error → job bị kill.
   → Quy tắc: Watermark đủ lớn để bắt late data, nhưng không lớn hơn mức cần thiết.
   → Phải dựa trên SLA thực tế của thiết bị (ATM mất điện tối đa bao lâu?).

2. Silently Dropped — Dữ liệu "bốc hơi" không báo lỗi:
   Event có Event Time nằm ngoài vạch Watermark:
   → Spark KHÔNG throw exception, KHÔNG ghi log warning rõ ràng.
   → Event bị âm thầm bỏ qua hoàn toàn.
   → Ví dụ: ATM mất điện 6 phút, Watermark 5 phút → 50 giao dịch bị mất lặng lẽ.
   → Giải pháp: Lambda Architecture — Batch Layer đọc lại từ Kafka để reconcile.

3. Cạm bẫy hỏng Checkpoint Directory:
   Khi thay đổi schema hoặc logic transform giữa chừng rồi restart job từ checkpoint cũ:
   → Spark cố đọc state cũ với schema mới → không khớp → crash ngay lập tức.
   → Bắt buộc xóa checkpoint khi: đổi schema, đổi tên cột, thay đổi kiểu Aggregation.
   → Hậu quả: phải đọc lại từ đầu từ Kafka (mất offset cũ nếu Kafka đã xóa data).
```

---

### Tầng 5 — TRADE-OFF (Khi nào KHÔNG DÙNG Spark Streaming?)

```
1. Spark Streaming vs Apache Flink:
   - Spark (Micro-batch): Độ trễ ~100ms. Phù hợp: fraud detection ngân hàng,
     dashboard real-time, pipeline Kafka → Delta Lake.
   - Flink (Native Event-by-event): Độ trễ ~1ms.
   - Bài toán buộc phải dùng Flink:
     * High-Frequency Trading (HFT): mua/bán cổ phiếu cao tần —
       100ms = mất hàng tỷ đồng, cần phản ứng trong micro-giây.
     * Xe tự lái / điều khiển robot: 100ms ở 108km/h = xe đi thêm 3m → nguy hiểm tính mạng.
     * Real-time bidding quảng cáo: quyết định đấu giá trong <10ms.

2. Khi nào Batch tốt hơn Spark Streaming 24/7:
   - Volume thấp: Giao dịch ít, không cần phản ứng trong giây.
   - Kết quả chấp nhận trễ vài phút/giờ: Báo cáo tổng hợp cuối ngày.
   - Chi phí: Streaming cluster chạy 24/7 tốn tiền dù không có data.
     Batch chạy 15 phút/lần → chỉ trả tiền khi thực sự xử lý.
   - Ít lỗi hơn: Không cần quản lý State Store, Watermark, Checkpoint.
   - Ví dụ: Tổng hợp log server hàng đêm, báo cáo doanh thu cuối tháng.

BONUS — Lambda Architecture (giải pháp khi cần cả tốc độ lẫn chính xác):
   Speed Layer (Spark Streaming) → phản ứng nhanh, có thể mất ít late data
   Batch Layer (Spark Batch, chạy mỗi 1 tiếng) → đọc lại Kafka, kết quả chính xác 100%
   Serving Layer (Delta Lake) → merge 2 kết quả, đưa ra số liệu uy quyền
   → Dùng cho: Ngân hàng, Cổng dịch vụ công — không được phép mất bất kỳ giao dịch nào.
```

---

## 🛠️ TÌNH HUỐNG THỰC CHIẾN — Phát Hiện Gian Lận Quẹt Thẻ CCCD Thời Gian Thực

**Bối cảnh:**
- Cổng dịch vụ công quốc gia tiếp nhận sự kiện xác thực thẻ CCCD từ khắp các bệnh viện và chi nhánh ngân hàng trên toàn quốc.
- Hacker thực hiện hành vi gian lận: Dùng cùng 1 mã thẻ CCCD quẹt tại 2 địa điểm cách nhau 500km chỉ trong vòng 10 phút.

**Nhiệm vụ của bạn:**
1. Thiết kế câu truy vấn Spark Streaming sử dụng **Sliding Window (10 phút, trượt 2 phút)** kèm **Watermark 5 phút** để phát hiện các thẻ CCCD có số lần quẹt $\ge 2$ tại các địa điểm khác nhau.
2. Trình bày cách chọn `outputMode` và giải thích lý do lựa chọn.

**✅ Giải pháp (đã hoàn thành 2026-10-31):**

**Output Mode: `update`** — Vì có Aggregation (COUNT) + Watermark.
- `append` bị loại: Spark cần chờ window đóng hẳn (tới 15 phút) → hacker kịp rút tiền.
- `update`: Mỗi khi COUNT thay đổi → ghi ra ngay → phát hiện trong vài giây. ✅

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, window, count, countDistinct
from pyspark.sql.functions import from_json
from pyspark.sql.types import StructType, StringType, TimestampType

spark = SparkSession.builder.appName("FraudDetection").getOrCreate()

# ① Đọc stream từ Kafka
df_raw = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "cccd.transactions") \
    .load()

# ② Parse JSON
schema = StructType() \
    .add("card_id", StringType()) \
    .add("location", StringType()) \
    .add("event_time", TimestampType())

df = df_raw.select(
    from_json(col("value").cast("string"), schema).alias("data")
).select("data.*")

# ③ Watermark 5 phút — chấp nhận trễ tối đa 5 phút
df_watermarked = df.withWatermark("event_time", "5 minutes")

# ④ Sliding Window 10 phút / bước trượt 2 phút + đếm địa điểm KHÁC NHAU
fraud_alerts = df_watermarked \
    .groupBy(
        col("card_id"),
        window(col("event_time"), "10 minutes", "2 minutes")
    ) \
    .agg(
        count("*").alias("total_swipes"),
        countDistinct("location").alias("distinct_locations")
        # countDistinct (không phải count) vì cùng 1 địa điểm nhiều lần là bình thường!
    ) \
    .filter(col("distinct_locations") >= 2)  # 2 địa điểm khác nhau → báo động

# ⑤ Ghi ra với Update Mode
query = fraud_alerts.writeStream \
    .outputMode("update") \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("topic", "fraud.alerts") \
    .option("checkpointLocation", "/checkpoint/fraud_detection") \
    .start()

query.awaitTermination()
```

**Lưu ý production:**
- Watermark 5 phút: ATM mất điện > 5 phút → giao dịch bị Silently Dropped.
- Giải pháp: Lambda Architecture — Batch Layer đọc lại Kafka mỗi 1 tiếng để reconcile.
- ATM nên có local storage để buffer giao dịch khi mất mạng, gửi lại với Event Time gốc.

---

*Tài liệu nghiên cứu Task 3.3 — Data Engineering Mastery*  
*Bắt đầu phiên học: 2026-10-12 | Hoàn thành: 2026-10-31*
