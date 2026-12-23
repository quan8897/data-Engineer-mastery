# 🎛️ RESEARCH 01 — ORCHESTRATION VỚI APACHE AIRFLOW

> **Task:** 4.1 | **Module:** 4 — Orchestration & Data Quality  
> **Ngày bắt đầu:** 2026-11-01 | **Hoàn thành:** 2026-11-09  
> **Trạng thái:** ✅ Hoàn thành (8.6/10)  

---

## 🎯 Mục tiêu đầu ra (Learning Outcomes)
Sau khi hoàn thành bài nghiên cứu này, bạn làm chủ các năng lực cốt lõi:
1. **Triết lý DAG (Directed Acyclic Graph):** Hiểu cách Airflow mô hình hóa toàn bộ pipeline dữ liệu thành một sơ đồ có hướng, không có vòng lặp — đảm bảo thứ tự thực thi đúng và phát hiện dependency tròn.
2. **Cơ chế Scheduler & Executor:** Nắm rõ Scheduler quyết định *khi nào* chạy, Executor quyết định *chạy ở đâu* (local, Celery, Kubernetes).
3. **Retry & Backfill:** Cấu hình tự phục hồi khi job fail và chạy bù dữ liệu quá khứ một cách an toàn.
4. **Operator & Hook:** Sử dụng đúng loại Operator cho từng tác vụ (Python, Bash, Spark, SQL) và kết nối tới hệ thống ngoài qua Hook.
5. **XCom & Trigger Rules:** Truyền dữ liệu giữa các Task và kiểm soát điều kiện kích hoạt Task tiếp theo.

---

## 🔗 Kết nối kiến thức cũ

```
Module 0 — Task 6 (Cron & Background Processes):
  Bạn đã biết cron job: "0 2 * * * python etl.py" chạy lúc 2 giờ sáng.
  → Airflow là cron job được nâng cấp 10000%:
    có UI, retry tự động, dependency, backfill, alert, log tập trung.

Module 2 & 3 (Spark, Kafka, Delta Lake):
  Bạn đã biết cách viết từng job riêng lẻ.
  → Airflow là "nhạc trưởng" điều phối TẤT CẢ các job đó:
    Kafka consumer → Spark transform → Delta Lake load → Quality check
    chạy đúng thứ tự, đúng giờ, tự phục hồi khi sập.
```

---

## 📖 Từ Điển Thuật Ngữ Cốt Lõi (Key Terminology & IPA Pronunciation)

| Thuật ngữ Tiếng Anh | Phiên âm IPA / Loại từ | Nghĩa đen đời thường (Bẻ khóa) | Nghĩa kỹ thuật chuyên ngành cần nhớ |
|---|---|---|---|
| **Orchestration** | /ˌɔː.kɪˈstreɪ.ʃən/ (n) | Chỉ huy dàn nhạc | Điều phối nhiều job/service chạy đúng thứ tự, đúng thời điểm, phối hợp nhịp nhàng. |
| **DAG** | /dæɡ/ (n) | Directed Acyclic Graph — Đồ thị có hướng không có chu trình | Sơ đồ mô tả các Task và thứ tự phụ thuộc giữa chúng. Không có vòng lặp (A→B→A là bất hợp lệ). |
| **Task** | /tɑːsk/ (n) | Nhiệm vụ | Đơn vị công việc nhỏ nhất trong DAG. Mỗi Task là 1 Operator cụ thể. |
| **Operator** | /ˈɒp.ər.eɪ.tər/ (n) | Người vận hành | Template định nghĩa loại tác vụ: `PythonOperator`, `BashOperator`, `SparkSubmitOperator`... |
| **Scheduler** | /ˈʃed.juː.lər/ (n) | Người lên lịch | Tiến trình của Airflow liên tục kiểm tra DAG, quyết định Task nào đến lượt chạy. |
| **Executor** | /ɪɡˈzek.jʊ.tər/ (n) | Người thực thi | Cơ chế quyết định Task chạy ở đâu: LocalExecutor (máy local), CeleryExecutor (nhiều worker), KubernetesExecutor (pod). |
| **Worker** | /ˈwɜː.kər/ (n) | Công nhân | Tiến trình thực sự thực thi code của Task. |
| **DAG Run** | /dæɡ rʌn/ (n) | Lượt chạy DAG | Một lần thực thi cụ thể của DAG tại một thời điểm (execution_date). |
| **Backfill** | /ˈbæk.fɪl/ (n/v) | Lấp đầy ngược | Chạy lại DAG cho các ngày trong quá khứ bị miss (server chết, logic mới). |
| **Catchup** | /ˈkætʃ.ʌp/ (adj) | Bắt kịp | Tham số DAG: nếu `True`, Airflow tự backfill tất cả các khoảng thời gian bị bỏ lỡ khi DAG được bật lại. |
| **XCom** | /ˈeks.kɒm/ (n) | Cross-Communication | Cơ chế truyền dữ liệu nhỏ giữa các Task (vd: Task A tính được file_path → đẩy qua XCom → Task B đọc). |
| **Hook** | /hʊk/ (n) | Móc nối | Lớp kết nối tới hệ thống ngoài (PostgreSQL, S3, Spark, Kafka). Operator dùng Hook để thực thi. |
| **Connection** | /kəˈnek.ʃən/ (n) | Kết nối | Thông tin xác thực (host, port, user, password) lưu trong Airflow UI, Hook đọc để kết nối. |
| **Pool** | /puːl/ (n) | Hồ tài nguyên | Giới hạn số Task chạy đồng thời để tránh quá tải hệ thống downstream (vd: chỉ cho 3 Task Spark chạy cùng lúc). |
| **Trigger Rule** | /ˈtrɪɡ.ər ruːl/ (n) | Quy tắc kích hoạt | Điều kiện để Task bắt đầu: `all_success` (mặc định), `all_failed`, `one_failed`, `none_failed`... |
| **SLA** | /ˌes.el.ˈeɪ/ (n) | Service Level Agreement — Thỏa thuận mức dịch vụ | Ngưỡng thời gian tối đa Task được phép chạy. Vượt ngưỡng → Airflow gửi alert. |
| **Sensor** | /ˈsen.sər/ (n) | Cảm biến | Operator đặc biệt: chờ một điều kiện thỏa mãn (file xuất hiện, API trả về OK) rồi mới cho Task tiếp theo chạy. |

---

## 🧠 Framework 5 Tầng — Apache Airflow

### Tầng 1 — WHAT
> *(Viết định nghĩa bằng lời của BẠN — 1 câu, không dùng thuật ngữ rườm rà)*

```
[Học viên điền vào đây]:

```
Apache Airflow là một phiên bản nâng cấp việc thực thi thụ động các tác vụ, như việc lập lịch thủ công, chạy các etl thủ công, Apache Airflow là một nền tảng dùng để lên lịch, chạy và quản lý các nhiệm vụ một cách tự động, giúp công việc vận hành hệ thống được tự động hóa, và thực hiện nhất quán theo quy trình được thiết lập.
---

### Tầng 2 — HOW (Cơ chế hoạt động & Cú pháp kỹ thuật)

#### 1. Cú pháp DAG cơ bản
```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

# Khai báo DAG
with DAG(
    dag_id="pipeline_nhan_khau",          # Tên DAG (unique)
    start_date=datetime(2026, 11, 1),     # Ngày bắt đầu schedule
    schedule_interval="0 2 * * *",        # Cron: chạy lúc 2h sáng mỗi ngày
    catchup=False,                         # Không backfill tự động
    default_args={
        "retries": 3,                      # Retry 3 lần khi fail
        "retry_delay": timedelta(minutes=5), # Chờ 5 phút giữa mỗi retry
        "owner": "data_team",
    }
) as dag:

    # Task 1: Kiểm tra Kafka có data không
    check_kafka = BashOperator(
        task_id="check_kafka_topic",
        bash_command="kafka-topics.sh --list --bootstrap-server localhost:9092"
    )

    # Task 2: Chạy Spark job transform
    spark_transform = BashOperator(
        task_id="spark_transform",
        bash_command="spark-submit /jobs/transform_nhan_khau.py"
    )

    # Task 3: Validate data quality
    validate = PythonOperator(
        task_id="validate_quality",
        python_callable=check_data_quality   # Hàm Python tự viết
    )

    # Định nghĩa thứ tự chạy (Dependency)
    check_kafka >> spark_transform >> validate
    #    ↑                ↑                ↑
    # Task 1 xong   Task 2 xong      Task 3 chạy
```

#### 2. Các loại Operator phổ biến
```
[Học viên điền vào đây: Giải thích khi nào dùng từng Operator:
- PythonOperator  : Chạy hàm Python
- BashOperator    : Chạy lệnh shell/bash
- SparkSubmitOperator : Submit Spark job lên cluster
- PostgresOperator : Chạy câu SQL trên PostgreSQL
- S3KeySensor     : Chờ file xuất hiện trên S3 rồi mới chạy tiếp
Hỏi: Trong pipeline Kafka → Spark → Delta Lake, Task nào dùng Operator nào?]
```
- PythonOperator  : Chạy hàm Python dùng cho task kafka, Spark
- BashOperator    : Chạy lệnh shell/bash dùng cho task kafka, Spark
- SparkSubmitOperator : Submit Spark job lên cluster dùng cho task Spark


#### 3. XCom — Truyền dữ liệu giữa Task
```python
# Task A: đẩy giá trị vào XCom
def task_a(**context):
    file_path = "/data/nhan_khau_20261101.parquet"
    context['ti'].xcom_push(key='output_path', value=file_path)

# Task B: đọc giá trị từ XCom của Task A
def task_b(**context):
    path = context['ti'].xcom_pull(task_ids='task_a', key='output_path')
    print(f"Đang xử lý file: {path}")
```

---

### Tầng 3 — WHY
> *(Tại sao Airflow tốt hơn cron job thuần túy?)*

```
[Học viên điền vào đây: Phân tích 3 câu hỏi:
1. Cron job không có Retry: Nếu ETL job chạy lúc 2h sáng bị fail do database quá tải,
   bạn sẽ phát hiện lúc nào? Phải làm gì? So sánh với Airflow retry tự động sau 5 phút.
   có thể phát hiện lúc hệ thống bị crash, lúc này phải chạy lại và thực hiện thủ công, airflow có cơ chế retry tự động qua thiết lập điều này giúp thực thi lại trọng một khoảng nhất định khi có lỗi xảy ra ví dụ làm 3 lần mỗi lần cách nhau 30p, khi đó ko được mới đưa ra cảnh báo lỗi
2. Cron job không có Dependency: Nếu Job B phải chờ Job A xong, bạn giải quyết
   bằng cron thuần như thế nào? Tại sao cách đó nguy hiểm?
   cron thuần phải xác định thời điểm chạy, chúng ta sẽ chỉ ướm chừng, hoặc dự đoán thời gian chạy, điều này dẫn đến có thể job A sẽ chạy khi job B chưa xong, nếu 2 job có sự liên quan đến nhau có thể gây ra sai lệch
3. Backfill: Server bị mất điện 3 ngày. Cron job bỏ lỡ 3 ngày dữ liệu.
   Với Airflow, chạy backfill lại 3 ngày dữ liệu bằng 1 lệnh như thế nào?] backfill sẽ chạy lại dữ liệu 3 ngày với lệnh: catchup=True
```

---

### Tầng 4 — FAILURE & CẠM BẪY PRODUCTION
> *(Những thảm họa thực tế khi vận hành Airflow)*

```
[Học viên điền vào đây: Phân tích 3 sự cố kinh điển:
1. Zombie Task: Task đang chạy nhưng Worker bị kill đột ngột → Task mắc kẹt ở trạng thái
   "running" mãi mà thực ra không còn chạy nữa. Airflow phát hiện thế nào? Xử lý ra sao?
   nhờ tín hiệu từ heartbeat, Nếu máy trung tâm không nhận được tín hiệu Heartbeat từ một nút trong một khoảng thời gian nhất định (Timeout), hệ thống sẽ coi như nút đó đã bị lỗi (Dead) và tiến hành các biện pháp xử lý sự cố (đánh dấu failed hoặc up_for_retry).
2. Catchup=True thảm họa: Bạn tạo DAG mới với start_date=2026-01-01 và schedule hàng ngày,
   bật catchup=True. Airflow sẽ làm gì ngay lập tức? Tại sao có thể làm sập toàn bộ cluster?  bật catchup=True với lập lịch hàng ngày khi hệ thống bị tắt và mở lại chúng sẽ lên lịch từng ngày một và chạy song song các task, lượng việc này gây quá tải hệ thống.
3. XCom quá nặng: XCom được thiết kế cho dữ liệu nhỏ (metadata, file path).
   Nếu bạn push một DataFrame 10GB qua XCom, điều gì xảy ra với database Airflow?] XCom không phải nơi trung chuyển dữ liệu lớn, nó chỉ lưu địa chỉ/metadata vào Metadata DB của Airflow. Nhét 10GB vào sẽ làm nổ/quá tải Database và sập hệ thống.
```

---

### Tầng 5 — TRADE-OFF (Khi nào KHÔNG DÙNG Airflow?)

```
[Học viên điền vào đây:
1. Airflow vs Spark Streaming:
   - Airflow điều phối job chạy ĐỊNH KỲ (batch pipeline).
   - Spark Streaming chạy LIÊN TỤC 24/7.
   - Khi nào KHÔNG nên dùng Airflow để trigger Spark Streaming?lượng dữ liệu Spark Streaming rất lớn chạy realtime, việc Airflow điều phối job chạy ĐỊNH KỲ có thể không phù hợp 
2. Airflow vs Prefect/Dagster (thế hệ mới):
   - Airflow viết DAG bằng code Python → linh hoạt nhưng phức tạp.
   - Prefect/Dagster có UI hiện đại hơn, dynamic DAG dễ hơn.
   - Tại sao Airflow vẫn là standard của ngành dù đã 10 tuổi? có thể điều phối nhiều nền tảng, linh hoạt
3. Overhead: Airflow cần Scheduler, Webserver, Database (PostgreSQL/MySQL), Executor riêng.
   Khi nào chi phí vận hành Airflow không xứng với pipeline chỉ có 2-3 job đơn giản?] việc thủ công có thể đáp ứng bài toán cho doanh nghiệp, việc chạy các tác vụ không quá phức tạp, đơn giản
```

---

## 🛠️ TÌNH HUỐNG THỰC CHIẾN — Pipeline Tích Hợp Dân Số Quốc Gia

**Bối cảnh:**
- Hệ thống Trung tâm Dữ liệu Quốc gia cần pipeline chạy mỗi đêm lúc 2h sáng:
  1. Kiểm tra Kafka topic `cdc.nhan_khau` có dữ liệu mới không
  2. Chạy Spark job đọc từ Kafka, transform và ghi vào Delta Lake Silver layer
  3. Chạy dbt model để tổng hợp lên Gold layer
  4. Validate data quality: tổng số dân không được giảm đột ngột > 1%
  5. Gửi báo cáo tóm tắt qua email cho team Data

**Nhiệm vụ của bạn:**
1. Thiết kế DAG với đúng 5 Task theo thứ tự trên.
2. Task 4 (Validate) fail → Task 5 (Email) vẫn phải chạy để báo lỗi. Cần dùng `trigger_rule` gì?
3. Nếu Task 2 (Spark) fail → retry tối đa 3 lần, chờ 10 phút mỗi lần. Cấu hình thế nào?

**✅ Bài giải học viên (Hoàn thành 2026-11-09):**
- **Câu 1 (Chuỗi Dependency):** `t1_check_kafka >> t2_spark >> t3_dbt >> t4_validate >> t5_email`
- **Câu 2 (Trigger Rule):** Mặc định Bước 4 fail thì Bước 5 không chạy (vì `all_success`). Thay bằng `trigger_rule="one_failed"` (nếu chỉ gửi mail khi lỗi) hoặc `trigger_rule="all_done"` (nếu gửi mail báo cáo mỗi ngày bất kể thành công hay thất bại).
- **Câu 3 (Retry cấu hình):**
```python
default_args={
    "retries": 3,                        # Retry 3 lần khi fail
    "retry_delay": timedelta(minutes=10) # Chờ 10 phút giữa mỗi retry
}
```

---

## 🔑 Kiến trúc Airflow Production (Tham khảo)

```
┌─────────────────────────────────────────────────────────┐
│                    AIRFLOW CLUSTER                       │
│                                                         │
│  ┌──────────────┐    ┌──────────────┐                  │
│  │  Web Server  │    │  Scheduler   │                  │
│  │  (UI port    │    │  (Đọc DAG,   │                  │
│  │   8080)      │    │   tạo task   │                  │
│  └──────────────┘    │   instance)  │                  │
│                      └──────┬───────┘                  │
│                             │                           │
│                      ┌──────▼───────┐                  │
│                      │   Message    │                   │
│                      │   Broker     │ (Redis/RabbitMQ) │
│                      └──────┬───────┘                  │
│                             │                           │
│            ┌────────────────┼────────────────┐         │
│            ▼                ▼                ▼         │
│      ┌──────────┐    ┌──────────┐    ┌──────────┐     │
│      │ Worker 1 │    │ Worker 2 │    │ Worker 3 │     │
│      │(Executor)│    │(Executor)│    │(Executor)│     │
│      └──────────┘    └──────────┘    └──────────┘     │
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │         Metadata Database (PostgreSQL)           │  │
│  │  DAG definitions, Task states, XCom, Logs...    │  │
│  └──────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

---

*Tài liệu nghiên cứu Task 4.1 — Data Engineering Mastery*  
*Bắt đầu phiên học: 2026-11-01*

