"""Sinh dữ liệu dân cư giả lập cho Project 1 (Ngày 1 + Ngày 2 biến động + dữ liệu bẩn)."""

import csv
import os
import random

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data", "raw")

PROVINCES = [
    ("01", "Ha Noi"),
    ("02", "Ha Giang"),
    ("04", "Cao Bang"),
    ("48", "Da Nang"),
    ("79", "TP Ho Chi Minh"),
    ("92", "Can Tho"),
]

FIRST_NAMES = ["Nguyen", "Tran", "Le", "Pham", "Hoang", "Phan", "Vu", "Dang"]
MIDDLE_NAMES = ["Van", "Thi", "Minh", "Duc", "Ngoc", "Quang", "Thu"]
LAST_NAMES = ["An", "Binh", "Cuong", "Dung", "Hanh", "Khanh", "Linh", "Nam", "Trang"]


def random_name() -> str:
    return f"{random.choice(FIRST_NAMES)} {random.choice(MIDDLE_NAMES)} {random.choice(LAST_NAMES)}"


def generate_day1(filepath: str, num_rows: int = 100_000) -> list[dict]:
    """Sinh 100,000 công dân ngày 1, gài ~2% dữ liệu bẩn."""
    records = []
    with open(filepath, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["so_cccd", "ho_ten", "nam_sinh", "gioi_tinh", "ma_tinh", "dia_chi", "ngay_cap_nhat"])

        for i in range(1, num_rows + 1):
            ma_tinh, ten_tinh = random.choice(PROVINCES)
            gioi_tinh = random.choice(["Nam", "Nu"])
            nam_sinh = random.randint(1950, 2006)
            so_cccd = f"{ma_tinh}{'0' if gioi_tinh == 'Nam' else '1'}{str(nam_sinh)[-2:]}{i:07d}"
            ho_ten = random_name()
            dia_chi = f"Phuong {random.randint(1, 20)}, {ten_tinh}"

            # Gài dữ liệu bẩn (~2%)
            if i % 100 == 0:
                so_cccd = ""  # Thiếu CCCD
            elif i % 150 == 0:
                nam_sinh = 1850  # Năm sinh vô lý
            elif i % 250 == 0:
                nam_sinh = 2099  # Năm sinh tương lai

            row = [so_cccd, ho_ten, nam_sinh, gioi_tinh, ma_tinh, dia_chi, "2026-11-23"]
            writer.writerow(row)
            if so_cccd and 1900 <= nam_sinh <= 2026:
                records.append({
                    "so_cccd": so_cccd,
                    "ho_ten": ho_ten,
                    "nam_sinh": nam_sinh,
                    "gioi_tinh": gioi_tinh,
                    "ma_tinh": ma_tinh,
                    "dia_chi": dia_chi,
                })
    return records


def generate_day2(filepath: str, clean_day1: list[dict]) -> None:
    """Sinh dữ liệu biến động ngày 2: 3,000 người chuyển chỗ ở + 2,000 công dân mới."""
    with open(filepath, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["so_cccd", "ho_ten", "nam_sinh", "gioi_tinh", "ma_tinh", "dia_chi", "ngay_cap_nhat"])

        # 3,000 người chuyển sang tỉnh/địa chỉ mới (để test SCD Type 2)
        movers = random.sample(clean_day1, min(3_000, len(clean_day1)))
        for person in movers:
            new_tinh, ten_tinh = random.choice(PROVINCES)
            new_dia_chi = f"Phuong {random.randint(1, 20)}, {ten_tinh} (Moi)"
            writer.writerow([
                person["so_cccd"],
                person["ho_ten"],
                person["nam_sinh"],
                person["gioi_tinh"],
                new_tinh,
                new_dia_chi,
                "2026-11-24",
            ])

        # 2,000 công dân mới
        for j in range(200_001, 202_001):
            ma_tinh, ten_tinh = random.choice(PROVINCES)
            gioi_tinh = random.choice(["Nam", "Nu"])
            nam_sinh = random.randint(1960, 2006)
            so_cccd = f"{ma_tinh}{'0' if gioi_tinh == 'Nam' else '1'}{str(nam_sinh)[-2:]}{j:07d}"
            writer.writerow([
                so_cccd,
                random_name(),
                nam_sinh,
                gioi_tinh,
                ma_tinh,
                f"Phuong {random.randint(1, 20)}, {ten_tinh}",
                "2026-11-24",
            ])


if __name__ == "__main__":
    random.seed(42)
    os.makedirs(DATA_DIR, exist_ok=True)
    day1_path = os.path.join(DATA_DIR, "day1_citizens.csv")
    day2_path = os.path.join(DATA_DIR, "day2_changes.csv")

    clean_records = generate_day1(day1_path, num_rows=100_000)
    generate_day2(day2_path, clean_records)

    print(f"Da sinh xong du lieu tai: {DATA_DIR}")
    print(f"- day1_citizens.csv: 100,000 dong (~{100_000 - len(clean_records)} dong ban)")
    print("- day2_changes.csv: 5,000 dong (3,000 chuyen cho o + 2,000 cong dan moi)")
