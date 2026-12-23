"""Project 1 ETL Pipeline — Học viên tự hoàn thiện các phần TODO."""

import csv
import os
from typing import Iterator
import pandas as pd
from sqlalchemy import create_engine, text

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
PARQUET_DIR = os.path.join(BASE_DIR, "data", "parquet")
QUARANTINE_DIR = os.path.join(BASE_DIR, "data", "quarantine")

DB_URL = "postgresql+psycopg://de_user:de_password@localhost:5432/national_dw"


def read_csv_lazy(filepath: str) -> Iterator[dict]:
    """TODO 1: Dùng `yield` để đọc file CSV từng dòng, tránh load toàn bộ file vào RAM."""
    # Gợi ý: mở file với csv.DictReader và `yield row`
    raise NotImplementedError("Hãy hoàn thiện TODO 1 bằng yield!")


def validate_row(row: dict) -> tuple[bool, str]:
    """TODO 2: Kiểm tra 1 dòng dữ liệu có hợp lệ không.
    Trả về (True, "") nếu sạch, hoặc (False, "lý do lỗi") nếu bẩn.
    Điều kiện sạch:
      - `so_cccd` không rỗng và có đúng 12 ký tự số
      - `nam_sinh` nằm trong khoảng [1900, 2026]
    """
    raise NotImplementedError("Hãy hoàn thiện TODO 2!")


def process_batch(csv_filename: str, batch_date: str) -> None:
    """TODO 3: Đọc lazy -> tách Clean vs Quarantine -> ghi Parquet Idempotent -> nạp vào bảng stg_nhan_khau."""
    os.makedirs(PARQUET_DIR, exist_ok=True)
    os.makedirs(QUARANTINE_DIR, exist_ok=True)

    csv_path = os.path.join(RAW_DIR, csv_filename)
    clean_rows = []
    bad_rows = []

    for row in read_csv_lazy(csv_path):
        ok, reason = validate_row(row)
        if ok:
            row["nam_sinh"] = int(row["nam_sinh"])
            clean_rows.append(row)
        else:
            row["error_reason"] = reason
            bad_rows.append(row)

    print(f"[{batch_date}] Sạch: {len(clean_rows)} | Bẩn (Quarantine): {len(bad_rows)}")

    # TODO 3a: Ghi clean_rows ra file Parquet tại PARQUET_DIR/citizens_{batch_date}.parquet
    # (Gợi ý: pd.DataFrame(clean_rows).to_parquet(..., index=False) — ghi đè để đảm bảo Idempotent!)

    # TODO 3b: Ghi bad_rows ra QUARANTINE_DIR/bad_{batch_date}.csv để kiểm tra sau.

    # TODO 3c: Nạp clean_rows vào bảng `stg_nhan_khau` trong PostgreSQL một cách Idempotent
    # (Gợi ý: XÓA dữ liệu của `ngay_cap_nhat = batch_date` trước hoặc TRUNCATE staging trước khi INSERT)
    engine = create_engine(DB_URL)
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS stg_nhan_khau (
                so_cccd VARCHAR(12),
                ho_ten VARCHAR(100),
                nam_sinh INT,
                gioi_tinh VARCHAR(10),
                ma_tinh VARCHAR(4),
                dia_chi VARCHAR(200),
                ngay_cap_nhat DATE
            );
        """))
        # Viết tiếp logic xóa cũ + nạp mới tại đây!


if __name__ == "__main__":
    process_batch("day1_citizens.csv", "2026-11-23")
    # Sau khi chạy xong Ngày 1 và nạp vào dim_cong_dan, bạn sẽ chạy tiếp Ngày 2:
    # process_batch("day2_changes.csv", "2026-11-24")
