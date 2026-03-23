---
name: contract-export-from-quote
description: Xuất hợp đồng DOCX từ số báo giá FSales theo mẫu công ty, điền đúng đại diện pháp lý/chức vụ từ ds_cong_ty, tính tiền hàng từ tổng thành tiền từng dòng báo giá (không cộng trực tiếp sum8/sum10/sum0), xuất file vào C:\Users\Admin\Downloads. Dùng khi user yêu cầu tạo/xuất hợp đồng từ báo giá hoặc kiểm tra sai số tiền hợp đồng.
---

# Contract Export From Quote

Thực hiện tuần tự, không bỏ bước.

## 1) Đầu vào bắt buộc

- `so_bg` (số báo giá).
- Template tồn tại: `D:\Fsales_PCCC\mau_hop_dong.docx`.

## 2) Truy vấn dữ liệu

1. Lấy `lead_id`, `noi_dung` từ `ds_bao_gia` theo `so_bg`.
2. Lấy thông tin liên hệ từ `sale_lead` theo `lead_id`.
3. Lấy thông tin pháp lý công ty từ `ds_cong_ty` theo ưu tiên:
   - tra theo MST chuẩn hóa
   - nếu không có thì tra theo tên công ty.

## 3) Rule cứng cho đại diện/chức vụ

- Người đại diện hợp đồng phải lấy từ `ds_cong_ty.nguoi_dai_dien`.
- Chức vụ phải lấy từ `ds_cong_ty.chuc_vu_ndd`.
- Nếu `nguoi_dai_dien` lưu dạng gộp `"Tên - Chức vụ"` và `chuc_vu_ndd` trống, tách chuỗi để điền đúng 2 trường.
- Chỉ fallback về dữ liệu lead khi thiếu dữ liệu công ty, và phải báo cảnh báo.

## 4) Rule cứng tính tiền

- Parse từng dòng hàng từ `noi_dung` báo giá (`sl`, `don_gia`, `thue`).
- `tiền hàng` = tổng `sl * don_gia` của tất cả dòng.
- `VAT` = cộng theo thuế từng dòng (8%/10%).
- `tổng cộng` = `tiền hàng + VAT`.
- Không dùng công thức `sum8 + sum10 + sum0` để ra tiền hàng hợp đồng.

## 5) Xuất hợp đồng

- Replace placeholder trong template.
- Đổ bảng hàng hóa theo marker `{{ITEM_TABLE}}`.
- Xuất file vào thư mục cố định: `C:\Users\Admin\Downloads`.
- Tên file: `Hop_dong_BG_<so_bg>_<TEN_CONG_TY>.docx`.

## 6) Hậu kiểm bắt buộc

- File tồn tại và mở được.
- Kiểm tra nhanh trong nội dung có đủ:
  - tên công ty
  - người đại diện pháp lý
  - chức vụ
  - tổng tiền hàng / VAT / tổng cộng
- Nếu sai, sửa dữ liệu nguồn + xuất lại, không báo hoàn tất sớm.

## 7) Script chuẩn

- Dùng script: `scripts/export_contract.py`
- Lệnh mẫu:
  - `python skills/contract-export-from-quote/scripts/export_contract.py --so-bg 6509 --stk "19129746547017" --bank "TMCP Kỹ Thương Việt Nam (Techcombank) - CN Gia Định"`
