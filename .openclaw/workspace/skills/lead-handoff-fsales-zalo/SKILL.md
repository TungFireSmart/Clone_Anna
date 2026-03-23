---
name: lead-handoff-fsales-zalo
description: Tạo lead trong FSales từ hội thoại khách hàng, tra số điện thoại để xác định người phụ trách gần nhất (không dùng để tự merge lead cũ), gán đúng người phụ trách theo rule nội bộ, đặt trạng thái lead đúng quy định, gửi thông báo giao việc vào nhóm Zalo P Kinh Doanh Pccc 2026, và xác minh gửi thành công. Dùng khi user yêu cầu tạo lead/giao lead từ tin nhắn khách hàng.
---

# Lead handoff FSales + Zalo

Thực hiện đúng trình tự, không bỏ bước.

## 1) Thu thập và chuẩn hoá đầu vào

Bắt buộc có:
- Tên khách (thêm danh xưng VN: Anh/Chị/Ông/Bà; nếu chưa rõ thì dùng `Anh/Chị ...`)
- Số điện thoại
- Nhu cầu

Khuyến nghị có thêm:
- Địa chỉ công trình
- Điểm hẹn/thời gian hẹn
- Ảnh/tài liệu đính kèm

Nếu thiếu số điện thoại: dừng và yêu cầu bổ sung, không tạo lead.

## 2) Tra cứu lịch sử theo số điện thoại (bắt buộc)

Dùng FSales connector để tìm lịch sử lead/báo giá/đơn theo số điện thoại.

**Mục đích duy nhất của bước này:** xác định người phụ trách gần nhất theo số điện thoại để giao đúng người.

Rule cứng:
- Không tự động merge/cập nhật lead cũ chỉ vì trùng số điện thoại.
- Cùng một số điện thoại có thể tạo nhiều lead mới theo nhu cầu/thời điểm khác nhau.

## 3) Xác định người phụ trách

Rule mặc định: **giao cho người phụ trách gần nhất theo số điện thoại**, trừ khi user chỉ định người khác.

Theo thứ tự ưu tiên:
1. Nếu user chỉ định đích danh người phụ trách -> dùng theo chỉ định user.
2. Nếu số điện thoại đã có lịch sử phụ trách -> dùng lại đúng người phụ trách gần nhất theo số đó.
3. Nếu không có lịch sử -> luân phiên Hà ↔ Việt.

Rule luân phiên bắt buộc:
- Trước khi gán theo luân phiên, phải kiểm tra **lead gần nhất do Anna tạo** đang giao cho Hà hay Việt.
- Lead mới phải giao cho người còn lại để giữ đúng turn.

## 4) Tạo/cập nhật lead trong FSales

- Mặc định tạo **lead mới** cho nhu cầu mới.
- Chỉ cập nhật lead cũ khi user yêu cầu rõ ràng cập nhật lead cụ thể.
- **Người tạo lead (`creator`) luôn cố định là `Phí Ngọc Tùng`.**
- Khi đã có người phụ trách thì bắt buộc set trạng thái `Đã nhận việc`.

## 5) Upload file đính kèm theo lead (bắt buộc nếu có)

Nếu nguồn lead có hình ảnh/tài liệu đính kèm:
- Bắt buộc tải file về local trước.
- Upload đúng các file đó lên **đúng lead vừa tạo/cập nhật** trong FSales (dùng chức năng upload file theo lead của connector).
- Không bỏ sót file, không upload nhầm lead, không upload trùng bản sao không cần thiết.
- Sau upload phải kiểm tra lại số lượng/tên file đã gắn đúng với lead mục tiêu.

## 6) Hậu kiểm (bắt buộc)

Sau khi ghi dữ liệu (và upload file nếu có), đọc lại đúng lead vừa thao tác và kiểm tra:
- lead_id
- name
- sdt
- phu_trach
- nguoi_tao_lead
- status
- danh sách file đính kèm (nếu có)

Nếu sai bất kỳ trường nào, sửa ngay rồi kiểm tra lại.

## 7) Soạn tin giao việc Zalo theo mẫu duyệt

Dùng mẫu trong file tham chiếu:
- `references/zalo-handoff-template.md`

Bắt buộc điền đủ:
- SĐT
- Nhu cầu
- Mã Lead
- Người phụ trách

Không gửi placeholder kiểu `(đang cập nhật)`.

## 8) Gửi vào đúng nhóm Zalo và xác minh

Nhóm đích duy nhất:
- `P Kinh Doanh Pccc 2026`

Quy trình gửi:
1. Xác nhận đúng hội thoại nhóm trước khi gửi
2. Ưu tiên click nút `Gửi` trực tiếp
3. Sau gửi, xác minh:
   - Tin đã hiển thị trong đúng hội thoại
   - Nội dung đầy đủ
   - Có token kiểm tra dạng `[LEAD-<id>-HA|VIET]`
   - Trạng thái gửi thành công (ví dụ: Đã nhận)

Nếu chưa đạt, resend theo block ngắn và xác minh lại đến khi đạt.

## 9) Lỗi thường gặp

- Zalo chưa đăng nhập: dừng gửi, yêu cầu quét QR đăng nhập lại rồi gửi tiếp.
- FSales connector lỗi môi trường Python/dependency: sửa runtime trước, không bỏ qua bước tra cứu lịch sử.
- Token bị literal (ví dụ `$leadId`): sửa template và gửi lại đúng token thật.

## 10) Đầu ra cuối cùng cho user

Trả tóm tắt ngắn:
- Lead #ID
- Người phụ trách
- Trạng thái lead
- Gửi Zalo: thành công/chưa thành công + lý do
