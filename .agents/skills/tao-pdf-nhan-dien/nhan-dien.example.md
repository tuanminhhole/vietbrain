# Nhận diện thương hiệu cho tài liệu PDF

Chép file này thành `nhan-dien.md` (cùng thư mục skill, hoặc gốc vault) rồi điền giá trị thật. AI đọc `nhan-dien.md` trước khi dựng bất kỳ tài liệu nào; các script `vietqr.py`, `kiem-pdf.py` cũng đọc file này. Giữ đúng dạng `khoa: giá trị`, mỗi dòng một khoá. Không ghi mật khẩu hay khoá API vào đây.

## Pháp nhân

ten_cong_ty: CÔNG TY TNHH VÍ DỤ
ma_so_thue: 0000000000
dia_chi_ngan: 12 Đường Ví Dụ, P. Mẫu, TP. Hồ Chí Minh
dia_chi_day_du: Số 12, Đường Ví Dụ, Phường Mẫu, Thành phố Hồ Chí Minh
email: lienhe@vidu.vn
hotline: 0900 000 000
website: vidu.vn
dai_dien: NGUYỄN VĂN A
chuc_vu: Giám đốc
tagline: Phần mềm theo yêu cầu | Tự động hoá | Tư vấn số

## Logo (đường dẫn tương đối tính từ thư mục skill)

logo_doi_ngoai: assets/logo/mark.png
logo_noi_bo: assets/logo/logo-full.png

## Màu và chữ

mau_chinh: #0F3D3E
mau_nhan: #E07A1F
mau_nen_bang: #F7F4EE
font: Kanit

## Tài khoản nhận tiền (dùng cho VietQR)

ngan_hang_bin: 970436
ngan_hang_ten: Ngân hàng TMCP Ngoại thương Việt Nam (Vietcombank)
so_tai_khoan: 0000000000
chu_tai_khoan: CONG TY TNHH VI DU

## Ghi chú

- `tagline` là dòng nghiêng dưới tên công ty trên banner đối ngoại, ghi 2-4 mảng dịch vụ, không câu sáo. Không có thì để trống.
- `dia_chi_ngan` in trên letterhead (một dòng). `dia_chi_day_du` chỉ dùng trong khối thông tin Bên A / Bên B.
- `ngan_hang_bin` là mã BIN 6 số theo danh sách Napas (tra tại vietqr.io hoặc trang ngân hàng). Đổi số tài khoản thì sinh lại QR và quét thử bằng app ngân hàng thật.
- `mau_chinh` dùng cho banner letterhead và tiêu đề. `mau_nhan` dùng cho nhãn, thanh gạch dưới tiêu đề, số tiền. `mau_nen_bang` là nền ô tiêu đề bảng số liệu.
