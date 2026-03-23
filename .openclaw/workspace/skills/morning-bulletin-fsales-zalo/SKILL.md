---
name: morning-bulletin-fsales-zalo
description: Tạo và gửi Bản tin Kinh doanh Sáng từ dữ liệu FSales vào nhóm Zalo P Kinh Doanh Pccc 2026 theo mẫu owner đã duyệt. Dùng khi user yêu cầu gửi bản tin sáng, morning bulletin, bản tin kinh doanh, hoặc kiểm tra/gửi bù bản tin theo token BANTIN-LSEP.
---

# Morning Bulletin FSales → Zalo

## Quy trình bắt buộc

1. Lấy dữ liệu trong phạm vi **7 ngày gần nhất tính đến thời điểm gửi**.
2. Chỉ hiển thị 4 sale:
   - Nguyễn Hải Hà
   - Lê Văn Việt
   - Hoàng Thị Thanh Nga
   - Nguyễn Ngọc Linh
3. Loại khỏi báo cáo: Nguyễn Thanh Vương, Nguyễn T M Huệ.
4. Tính cho từng sale:
   - báo giá
   - chuyển đơn
   - tỉ lệ thành công = chuyển đơn / báo giá, làm tròn **1 chữ số thập phân**
   - doanh số đơn đã chốt
5. Tính tổng toàn bảng với cùng quy tắc.
6. Định dạng tiền bắt buộc: `189.262.000đ` (dấu chấm ngăn nghìn, không có khoảng trắng trước `đ`).
7. Soạn đúng format block:

📊 BẢN TIN KINH DOANH SÁNG (7 ngày gần nhất: từ ngày DD/MM/YYYY đến DD/MM/YYYY)

- Nguyễn Hải Hà: X báo giá | Y chuyển đơn | Z.Z% | doanh số chốt Nđ
- Lê Văn Việt: ...
- Hoàng Thị Thanh Nga: ...
- Nguyễn Ngọc Linh: ...

Tổng:
- Báo giá mới: ...
- Chuyển thành đơn: ...
- Tỉ lệ thành công: ...
- Doanh số đơn đã chốt: ...

[BANTIN-LSEP-YYYYMMDD-HHMM]

8. Token bắt buộc: `[BANTIN-LSEP-YYYYMMDD-HHMM]` với `HHMM` là **giờ gửi thực tế**.
9. Gửi đúng nhóm Zalo `P Kinh Doanh Pccc 2026`.
10. Hậu kiểm bắt buộc sau gửi:
    - đúng hội thoại nhóm
    - nội dung hiển thị đầy đủ
    - token xuất hiện trong article
    - trạng thái gửi hiển thị thành công (ví dụ: Đã nhận)

## Script tự sinh nội dung

- File: `scripts/generate_bulletin.py`
- Lệnh dùng nhanh (in ra màn hình):
  - `python skills/morning-bulletin-fsales-zalo/scripts/generate_bulletin.py`
- Lệnh xuất ra file (để gửi/paste nhanh):
  - `python skills/morning-bulletin-fsales-zalo/scripts/generate_bulletin.py --out tmp/morning-bulletin.txt`

Script đã cố định đúng rule duyệt: 7 ngày gần nhất, đúng 4 sale, loại sale ngoài danh sách, tỉ lệ 1 chữ số thập phân, định dạng tiền chuẩn, token `[BANTIN-LSEP-YYYYMMDD-HHMM]` theo giờ chạy thực tế.

## Vận hành an toàn Zalo

- Luôn dùng `browser profile=openclaw`.
- Không mở tab Zalo mới nếu đã có tab `https://chat.zalo.me/` đang hoạt động.
- Nếu gửi lỗi do ref/input đổi: snapshot lại và gửi lại, không nhảy profile.
