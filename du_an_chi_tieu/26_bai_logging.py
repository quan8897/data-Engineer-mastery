"""
MỤC 5.1A — GHI NHẬT KÝ CHUẨN VỚI LOGGING (THAY PRINT)

Yêu cầu:
1. Cấu hình `logging.basicConfig(...)` ghi ra `pipeline.log` (chú ý `encoding="utf-8"`,
   `format` có `%(asctime)s` và `%(levelname)s`, thử đổi ngưỡng `level=logging.INFO` vs `DEBUG`).
2. Gọi các mức `logging.debug(...)`, `logging.info(...)`, `logging.warning(...)`.
3. Chạy file 2 lần liên tiếp và kiểm tra `pipeline.log` (nối đuôi `mode="a"`).
"""

import logging

logging.basicConfig(
    filename="pipeline.log",
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s|%(message)s",
    encoding="utf-8",
)
logging.debug('This message should appear on the console')
logging.info('So should this')
logging.warning('And this, too')
