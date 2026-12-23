"""
MỤC 5.1B — BIẾN MÔI TRƯỜNG (ENVIRONMENT VARIABLE) & OS.GETENV()

Yêu cầu:
1. Dùng `os.getenv("USERNAME")` để đọc biến môi trường có sẵn của Windows.
2. Dùng `os.getenv("MAT_KHAU_BI_MAT")` (không mặc định → `None`) và
   `os.getenv("MAT_KHAU_BI_MAT", "CHƯA CÀI ĐẶT")` (có mặc định).
3. Chạy 2 lần: trước và sau khi đặt `$env:MAT_KHAU_BI_MAT="bi_mat_999"` trên PowerShell
   để thấy giá trị thay đổi mà không cần sửa code `.py`.
"""

import os
print(os.getenv("USERNAME"))
print(os.getenv("MAT_KHAU_BI_MAT"))
print(os.getenv("MAT_KHAU_BI_MAT", "CHƯA CÀI ĐẶT"))