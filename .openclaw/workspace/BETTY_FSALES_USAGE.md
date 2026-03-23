# BETTY_FSALES_USAGE.md

Mục tiêu: dùng bộ `Fsales PCCC` trên máy bot đích (Betty/Cindy/bot khác) đúng chuẩn vận hành Anna.

## A. Chuẩn bị

1. Tải file `Fsales_PCCC_full.zip` từ thư mục Drive `OpenClaw Anna`.
2. Giải nén vào đường dẫn cố định, khuyến nghị: `D:\Fsales_PCCC`.
3. Đảm bảo Python trên máy bot đích hoạt động (`python --version`).

## B. Thiết lập môi trường connector

1. Vào thư mục connector (ví dụ):
   - `D:\Fsales_PCCC\fsales_connector`
2. Cài dependency:
   - `pip install -r requirements.txt` (nếu có)
   - nếu thiếu thì cài tay các gói tối thiểu dự án đang dùng.
3. Cấu hình biến môi trường/secret FSales cho máy bot đích (API URL, token, account/tenant...).

## C. Rule bắt buộc khi vận hành

1. FSales chỉ thao tác qua connector, **không dùng browser**.
2. Trước tạo lead phải tra SĐT.
3. Nếu trùng SĐT phải so nhu cầu để chống trùng case.
4. Xác định owner theo thứ tự:
   - lead đang mở > báo giá mới nhất > đơn gần nhất > round-robin Hà↔Việt.

## D. Lệnh test tối thiểu

1. Test connector chạy được.
2. Test tra cứu theo SĐT.
3. Test flow integrity-check (nếu có CLI).
4. Chỉ sau khi pass mới cho bot đích chạy tác vụ thật.

## E. Khắc phục nhanh khi lỗi

- Lỗi auth/API: kiểm tra token/endpoint/tenant.
- Lỗi import package: cài thiếu dependency.
- Lỗi dữ liệu mapping user: đối chiếu map Zalo↔FSales trong TOOLS.md.

---

Khuyến nghị: giữ bản zip trong Drive như bản chuẩn để restore nhanh cho Betty khi cần.
