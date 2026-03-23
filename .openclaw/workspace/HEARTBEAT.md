# HEARTBEAT.md

# Daily watchdog (anti-miss)

- Nếu thời gian 08:30-09:00: kiểm tra bản tin kinh doanh sáng đã gửi nhóm Zalo `P Kinh Doanh Pccc 2026` chưa.
- Nếu chưa có: gửi bù ngay + token `[BANTIN-BU-YYYYMMDD]` và xác minh token xuất hiện trong hội thoại.
- Mọi tin nhắn gửi Zalo phải kiểm tra lại hiển thị đầy đủ; nếu lỗi format thì resend theo block ngắn.

# Zalo trực nhóm kinh doanh (60s)

- Mỗi heartbeat: kiểm tra tin mới nhóm `P Kinh Doanh Pccc 2026` theo chu kỳ ~60 giây.
- Hard-check trước khi thao tác: chỉ dùng `browser profile=openclaw`; nếu không đúng profile thì dừng và chuyển đúng profile rồi mới làm.
- Quy tắc phản hồi:
  1) Có tag `Anna`/`@Anna` → trả lời ngay.
  2) Câu hỏi trực tiếp có tên `Anna` (dù không tag) → trả lời.
  3) Tin không cần phản hồi → im lặng (`HEARTBEAT_OK`).
- Khi có gửi tin: xác minh lại đúng hội thoại + nội dung hiển thị đầy đủ sau gửi.
