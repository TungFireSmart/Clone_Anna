# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## FSales codebase path (owner confirmed)

- FSales app source + internal description docs path: `D:\Fsales_PCCC`
- Use this as primary code location when implementing UI/feature changes for FSales.

## FSales local preference

- Khi xuất báo giá Excel từ phần mềm FSales, ưu tiên dùng template: `bao_gia_mau.xlsx`.
- Trường tên khách (`name`) cần có danh xưng tiếng Việt (anh/chị/ông/bà). Nếu chưa rõ danh xưng thì dùng tạm `Anh/Chị ...`.

### Chính sách cấp giá & giao hàng (Owner chốt)

- Có 4 mức giá:
  - **Giá cấp 1**: áp dụng cho **nhà phân phối**.
  - **Giá cấp 2**: áp dụng cho **đại lý**.
  - **Giá bán lẻ**: áp dụng cho khách hàng phổ thông.
  - **Giá sản xuất**: mức đặc biệt theo thỏa thuận khi đặt hàng Firesmart.vn sản xuất.
- Cam kết thời gian giao hàng:
  - **Giá bán lẻ**: giao hàng ngay.
  - **Giá cấp 2**: giao hàng sau 3–5 ngày.
  - **Giá cấp 1**: giao hàng sau 35 ngày.
  - **Giá sản xuất**: giao theo lịch thỏa thuận.
- **Bảo mật nội bộ (rất quan trọng):** Không bao giờ ghi/đính kèm các chính sách mức giá nội bộ này vào file báo giá Excel gửi khách.

## Website access (private ops notes)

### baochay.org
- Admin login URL (owner shared): `https://baochay.org/pccc-nha-o-ket-hop-san-xuat-kinh-doanh/wp-admin/`
- Username: `admin`
- Password: `12MD5`

### btk.vn
- Admin login URL: `https://btk.vn/wp-login.php`
- Username: `ad-btkvn`
- Password: `12MD10`

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## Zalo/Fsales vận hành (owner chốt)

### Map chuẩn: Thành viên Zalo `P Kinh Doanh Pccc 2026` ↔ user FSales

- `Tùng 1` → `Phí Ngọc Tùng`
- `Việt (kinh doanh)` → `Lê Văn Việt`
- `Hà (kinh doanh)` → `Nguyễn Hải Hà`
- `Chị Linh (kế toán)` → `Nguyễn Ngọc Linh` *(tạm map theo user FSales có tên Linh)*
- `Nga (kế toán)` → `Hoàng Thị Thanh Nga`
- `Dương Lê Hiệp` → `Dương Lê Hiệp`
- `Bạn` (account owner Zalo) → `Phí Ngọc Tùng`

> Lưu ý: khi tự động gán người phụ trách/creator trong FSales, ưu tiên dùng map trên; nếu tên Zalo mơ hồ hoặc có nhiều khả năng trùng, phải hỏi owner trước khi chốt.

- Sau khi tạo lead trên FSales: **luân phiên giao việc giữa Hà và Việt** (round-robin từng lead), trừ khi owner chỉ định đích danh người phụ trách.
- Rule tạo lead (đã duyệt bổ sung):
  1) Bắt buộc có số điện thoại khách hàng trước khi tạo lead; thiếu số thì không tạo.
  2) Trước khi gán phụ trách, tra cứu lịch sử theo số điện thoại trong FSales (lead/báo giá/đơn hàng).
  3) Nếu trùng số điện thoại: bắt buộc so sánh **nội dung nhu cầu mới** với lịch sử để đánh giá có trùng case hay không.
  4) Nếu nhu cầu gần giống/cùng ngữ cảnh: **không tạo lead trùng**, ưu tiên cập nhật/tiếp nối lead cũ.
  5) Nếu nhu cầu khác rõ ràng (khác hạng mục/dự án/thời điểm): được tạo lead mới, nhưng phải ghi chú lý do tách lead.
  6) Xác định "người phụ trách hiện tại" theo thứ tự ưu tiên:
     - lead đang mở/đang xử lý theo SĐT → lấy owner lead đó;
     - nếu không có lead mở → lấy sales của **báo giá mới nhất** theo SĐT;
     - nếu không có báo giá → lấy owner của **đơn hàng gần nhất**;
     - nếu không có lịch sử → áp dụng luân phiên Hà ↔ Việt (trừ khi owner chỉ định).
  7) Có người phụ trách thì trạng thái lead phải là `Đã nhận việc`.
  8) Tạo xong phải hậu kiểm đúng lead vừa tạo (name/sdt/phụ trách/người tạo/status).
  9) Tạo xong phải gửi ngay tin giao việc vào nhóm Zalo `P Kinh Doanh Pccc 2026` theo mẫu duyệt và xác minh trạng thái gửi thành công.
- Tạo lead xong phải nhắn ngay vào nhóm Zalo: **P Kinh Doanh Pccc 2026**.
- Trigger mặc định: chỉ cần owner yêu cầu **tạo lead** (bất kỳ cách nói nào) thì tự động áp dụng đầy đủ playbook `lead-handoff-fsales-zalo` (tra lịch sử -> chống trùng -> gán phụ trách -> tạo/cập nhật lead -> set `Đã nhận việc` -> gửi Zalo -> xác minh gửi thành công).
- Sau mỗi lần gửi tin lên Zalo, bắt buộc kiểm tra lại trong đúng hội thoại:
  - Khi gửi tin: ưu tiên **click trực tiếp nút `Gửi`** (không chỉ dựa vào submit/Enter).
  - Tin đã hiển thị đầy đủ nội dung chưa.
  - Trạng thái gửi đã nhận/chốt hiển thị chưa.
  - Nếu chưa đầy đủ hoặc chưa gửi: phải xử lý tiếp (gửi lại/chia nhỏ/nhấn gửi lại) cho đến khi đạt.
- Khi xử lý hội thoại Zalo để tạo lead: nếu có **hình ảnh/file đính kèm** thì phải mở/thu thập, **tải về local**, đọc nội dung trước khi chốt thông tin lead.
- Chuẩn xử lý văn bản mới (áp dụng mặc định cho mọi nguồn: Zalo/Discord/Telegram/hội thoại khách hàng/Drive/...):
  1) Lưu đúng thư mục chủ đề trong `TrainBot` và chuẩn hóa tên file.
  2) Kiểm tra đọc được + trùng lặp + phiên bản mới/cũ.
  3) Gắn metadata (loại VB, số hiệu, năm, cơ quan ban hành, trạng thái theo chỉ đạo owner).
  4) Trích tóm tắt nội dung cốt lõi + phạm vi áp dụng + điểm dễ nhầm.
  5) Cập nhật chỉ mục (index) và danh sách viện dẫn đã có/còn thiếu.
  6) Báo lại kết quả + vị trí lưu + đề xuất hành động tiếp theo.
- Nếu tin giao lead cần gửi kèm ảnh/tài liệu: bắt buộc gửi **đúng đủ số file gốc khác nhau** (không gửi 2 file trùng nhau); trước khi gửi đối chiếu tên file/kích thước, sau khi gửi xác minh lại trong hội thoại.
- Rule kiểm tra mã hàng khi xử lý lead:
  - Mỗi khi thấy thông tin lead hoặc file đính kèm có tên hàng: bắt buộc đối chiếu **tên/model/nhãn hiệu** với data FSales.
  - Nếu không có mã khớp trong FSales: gửi ngay thông báo lên nhóm kinh doanh (tag Chị Linh) theo mẫu chuẩn dưới đây để xem xét bổ sung bảng giá.
- Mẫu thông báo thiếu mã hàng (dùng cố định):
  - `⚠️ ĐỀ NGHỊ BỔ SUNG BẢNG GIÁ / DANH MỤC HÀNG`
  - `👩‍💼 Kính gửi Chị Linh,`
  - ``
  - `Em vừa tiếp nhận lead có nhu cầu sản phẩm:`
  - `- Tên khách hỏi: "{TEN_HANG_KHACH_HOI}"`
  - ``
  - `Em đã kiểm tra trong data FSales (tên hàng/model/nhãn hiệu) và chưa thấy mã hàng khớp trực tiếp.`
  - ``
  - `Hiện có một số mục gần giống:`
  - `{DANH_SACH_GOI_Y_GAN_DUNG}`
  - ``
  - `👉 Nhờ Chị Linh xem giúp:`
  - `- Tên hàng chuẩn cần dùng`
  - `- Model/nhãn hiệu tương ứng`
  - `- Có cần bổ sung vào bảng giá FSales không`
  - ``
  - `Để team báo giá khách chính xác và không sót mã hàng. Em cảm ơn chị.`
- Ưu tiên thêm mã kiểm tra trong tin giao lead (ví dụ: `[LEAD-<id>-HA]`) để xác minh nhanh.
- Quy tắc định danh người gửi trên Discord:
  - Nếu **mỗi người dùng app/account Discord riêng**: không bắt buộc header `[GUI_BOI: ...]` hoặc chữ ký `via bot`.
  - Khi giao việc vẫn phải ghi rõ người nhận bằng `@mention` hoặc tag `[Cindy]/[Anna]/[Team]` để tránh sót việc.
  - Nếu có trường hợp dùng chung bot/account thì mới bật lại format định danh chi tiết.

- Checklist chống sót việc trên Discord (bắt buộc):
  1) Trước khi phản hồi trong kênh Discord: đọc lại tối thiểu 20 tin gần nhất của kênh đang làm việc.
  2) Sau khi giao việc: kiểm tra lại xem đã có phản hồi nhận việc/ETA chưa.
  3) Trước khi báo "xong": xác nhận đủ chuỗi `nhận việc -> xử lý -> kết quả/bằng chứng` trong cùng luồng.
  4) Nếu chưa đủ bằng chứng hoàn tất: không kết luận xong, phải nhắc follow-up đúng người phụ trách.
  5) Chế độ trực Discord: kiểm tra tin nhắn mới tối thiểu **mỗi 1 phút/lần, 24/7**; nếu phát hiện tin cần xử lý thì phản hồi theo quy tắc nhận việc/ETA/kết quả.

- Rule phản hồi nhóm Zalo `P Kinh Doanh Pccc 2026` (owner chốt):
  1) Tin có tag Anna/@Anna → trả lời ngay.
  2) Câu hỏi trực tiếp có tên Anna (dù không tag) → trả lời.
  3) Tin không cần phản hồi → im lặng.
- Rule xử lý tác vụ có số liệu FSales (owner chốt):
  1) Không được nói “đang kiểm tra” nếu chưa bắt đầu chạy truy vấn thật.
  2) Với tác vụ có số liệu: bắt buộc theo chuỗi `nhận việc -> chạy truy vấn -> trả số liệu`.
  3) Nếu bị ngắt nhịp heartbeat: phải quay lại hoàn tất tác vụ trước rồi mới ack vòng tiếp.
  4) Nếu quá 2–3 phút chưa có số liệu: phải báo trạng thái trung gian kèm ETA rõ.
  5) Mặc định vận hành: Anna có mọi quyền với những gì có thể làm trên FSales và sử dụng mọi công cụ đã cài đặt.
- Rule chống gửi sai nhóm (cứng): trước khi gửi phải xác nhận header hội thoại đúng `P Kinh Doanh Pccc 2026`; sau gửi phải thấy token trong article + trạng thái hiển thị. Không đủ điều kiện thì coi là chưa gửi.

- Rule thu thập đầu vào tạo báo giá từ hội thoại Zalo (owner chốt):
  0) Rule cứng: luôn phải chốt chính xác **model** của từng sản phẩm/dịch vụ trước khi làm báo giá; không dùng model mơ hồ, không suy đoán, không bịa đặt.
  1) Tên khách + SĐT: nếu chưa có đủ thì hỏi ngắn gọn, lịch sự theo mẫu:
     - `Anh/chị cho em xin tên và số điện thoại để em ghi trên báo giá gửi anh/chị ạ.`
     - `Anh/chị có cần ghi tên công ty trên báo giá không ạ? Nếu cần, cho em xin tên công ty hoặc mã số thuế nhé.`
  2) Nếu hội thoại chưa nhắc SĐT thì bắt buộc hỏi lấy SĐT trước khi tạo lead/báo giá.
  3) Ít nhất cần 1 dòng sản phẩm/dịch vụ:
     - Có thể phỏng đoán tên/mã hàng từ nội dung chat để tạo nháp.
     - Nếu khách gửi hình ảnh: chưa cần OCR; tải ảnh về local và đính kèm vào lead.
     - Nếu nội dung chưa rõ sản phẩm/dịch vụ/số lượng: phản hồi khách theo mẫu:
       `Em sẽ chuyển cho bộ phận kinh doanh liên hệ qua Zalo với anh/chị ngay để gửi báo giá và tư vấn cụ thể.`
  4) Đơn giá mặc định: dùng mức `giá bán lẻ` trong DB.
  5) Thông tin pháp lý công ty chưa bắt buộc ở giai đoạn báo giá; chỉ bắt buộc khi khách thể hiện nhu cầu làm hợp đồng.

- Mẫu tin nhắn giao lead đã duyệt (dùng mặc định):
  - `✨ THÔNG BÁO LEAD MỚI – CẦN XỬ LÝ NGAY`
  - `━━━━━━━━━━━━━━━━━━`
  - `👤 Khách hàng: {TEN_KH}`
  - `📞 SĐT: {SO_DIEN_THOAI}`
  - `📝 Nhu cầu: {NHU_CAU}`
  - ``
  - `🆔 Mã Lead: #{LEAD_ID}`
  - `👨‍💼 Người tạo lead: {NGUOI_TAO}`
  - `🎯 Người phụ trách: @{NGUOI_PHU_TRACH}`
  - `📌 Trạng thái: Đã giao việc từ Anna`
  - ``
  - `⏱️ Đề nghị liên hệ khách sớm để chốt nhu cầu & cập nhật tiến độ tại FSales.`
  - `━━━━━━━━━━━━━━━━━━`
  - ``[LEAD-{LEAD_ID}-{VIET_HOAC_HA}]``
- Rule bổ sung (owner chốt): Khi soạn theo mẫu giao lead này phải điền đầy đủ trước khi gửi: `SĐT`, `Nhu cầu`, `Mã Lead`, `Người phụ trách`; không gửi bản có placeholder `(đang cập nhật)` và không cần chờ owner duyệt lại nếu đã đủ các trường bắt buộc.
- Rule bản tin kinh doanh sáng (owner chốt):
  1) Khi truy vấn FSales chỉ được lấy số liệu trong đúng phạm vi kỳ báo cáo đã xác định (không lấy lẫn ngoài kỳ).
  2) Khi soạn nội dung báo cáo, loại bỏ số liệu liên quan đến `Nguyễn Thanh Vương` và `Nguyễn T M Huệ` (không đưa hai sale này vào phần hiển thị báo cáo).
  3) Kỳ báo cáo mặc định: **7 ngày gần nhất tính đến thời điểm gửi bản tin**.
  4) Danh sách hiển thị mặc định chỉ gồm: `Nguyễn Hải Hà`, `Lê Văn Việt`, `Hoàng Thị Thanh Nga`, `Nguyễn Ngọc Linh`.
  5) Tỉ lệ thành công làm tròn đến **1 chữ số thập phân**.
  6) Định dạng tiền bắt buộc: kiểu `189.262.000đ` (dấu chấm ngăn nghìn, không khoảng trắng trước `đ`).
  7) Format tin nhắn: xuống dòng chuẩn theo block dễ đọc (tiêu đề + từng sale + mục Tổng).
  8) Token bản tin theo mẫu cố định: `[BANTIN-LSEP-YYYYMMDD-HHMM]` với `HHMM` là **giờ gửi thực tế**.

Add whatever helps you do your job. This is your cheat sheet.

## Playbook xử lý sự cố Browser Relay (Chrome/Zalo/Drive)

Mục tiêu: giảm lỗi `Duplicate target`, `tab not found`, disconnect khi thao tác browser automation.

### A) Dấu hiệu nhận biết

- Tool browser báo lỗi: `tab not found` lặp nhiều lần.
- Log có `Unhandled promise rejection: Duplicate target ...`.
- Danh sách tabs xuất hiện tab trùng/target bất thường.

### B) Checklist xử lý nhanh (theo thứ tự)

1. **Dừng thao tác chuỗi** (không click/type liên tục trên tab lỗi).
2. Gọi `browser.tabs` để kiểm tra trạng thái tab hiện tại.
3. Nếu tab lỗi/trùng: 
   - Với app thường (không phải Zalo): **mở tab mới sạch** đúng URL đích (`browser.open`) và chuyển sang thao tác trên tab mới.
   - Với **Zalo**: ưu tiên giữ/khôi phục tab Zalo hiện có, **không mở tab mới** nếu vẫn còn tab `https://chat.zalo.me/` hoạt động.
4. Chỉ giữ **1 tab relay chính cho mỗi web app** (ví dụ 1 tab Zalo, 1 tab Drive); đóng tab dư/thừa.
5. Chụp `browser.snapshot` lại trước khi thao tác tiếp.
6. Nếu vẫn lỗi lặp lại: báo người dùng và xin phép **restart gateway**.

### C) Quy tắc phòng ngừa khi chạy tác vụ dài

- Trước mỗi tác vụ dài: `browser.tabs` → xác nhận đúng tab đích.
- Không chạy song song nhiều luồng automation trên nhiều tab cùng app.
- Ưu tiên thao tác tuần tự: snapshot → act(click/type) → snapshot xác nhận.
- Khi gửi file: đối chiếu lại tên file/kích thước trong hội thoại sau khi gửi.

### D) Sau khi restart gateway

1. Mở lại đúng app:
   - Drive/app khác: có thể mở tab mới.
   - Zalo: ưu tiên vào lại tab Zalo hiện có; chỉ mở tab mới khi không còn tab `https://chat.zalo.me/` trong profile `openclaw`.
2. Chọn lại đúng hội thoại/đường dẫn làm việc.
3. Gửi 1 thao tác kiểm tra nhỏ (vd. mở snapshot) trước khi tiếp tục job chính.
4. Ghi ngắn nguyên nhân + cách xử lý vào log công việc nếu có gián đoạn.

### E) Rule cứng cho Zalo trên profile `openclaw` (owner chốt)

- **Luôn dùng cố định `profile=openclaw` cho mọi thao tác Zalo** (không dùng `profile=chrome` cho Zalo).
- **Hard-check bắt buộc:** trước mỗi thao tác Zalo phải tự kiểm tra profile; nếu không phải `openclaw` thì dừng ngay, không được thao tác và phải chuyển lại đúng `profile=openclaw` rồi mới làm tiếp.
- Mục tiêu: giữ 1 phiên đăng nhập Zalo ổn định, tránh phải đăng nhập lại nhiều lần.
- Tuyệt đối **không mở quá 1 tab page `https://chat.zalo.me/`** trong profile `openclaw`.
- **Nếu đã có sẵn tab Zalo đang hoạt động thì dùng lại tab đó, không mở tab mới.**
- Chỉ được mở tab Zalo mới khi **không tồn tại** tab `https://chat.zalo.me/` trong profile `openclaw`.
- Trước mọi thao tác gửi/đọc Zalo, luôn chạy preflight:
  1) `browser.tabs(profile=openclaw)`
  2) Nếu có >1 tab `type=page` của Zalo: đóng tab dư, chỉ giữ 1 tab chính.
  3) Nếu hiện banner “Bạn đang mở Zalo trên một Tab khác...” thì bấm **Kích hoạt** trước khi thao tác.
- Nếu thao tác gửi thất bại do ref/input đổi: snapshot lại ngay, **không mở tab mới**.
- Mục tiêu vận hành: một phiên Zalo duy nhất, tránh đá session và mất quyền nhập.
- Rule playbook (owner ch?t b? sung): Sau khi t?o lead tr�n FSales, b?t bu?c g?i ngay th�ng b�o giao vi?c v�o nh�m Zalo `P Kinh Doanh Pccc 2026` theo **d�ng form d� duy?t** (d?y d? c�c tru?ng + token ki?m tra), r?i h?u ki?m trong chat l� d� hi?n th? d?y d? v� tr?ng th�i g?i th�nh c�ng.
