---
name: tao-pdf-nhan-dien
description: Tạo tài liệu PDF theo nhận diện thương hiệu của chủ vault - hợp đồng, phụ lục, báo giá, biên bản, phiếu thu, đề nghị thanh toán. Dựng HTML rồi render bằng Chrome headless, có sẵn bộ sinh VietQR động kèm số tiền và nội dung chuyển khoản. Dùng khi được nhờ "làm hợp đồng", "tạo phiếu thu", "làm báo giá", "xuất PDF", "in ra PDF" hoặc bất kỳ giấy tờ nào gửi cho khách, đối tác. KHÔNG dùng để tạo hoá đơn GTGT.
---

# Tạo tài liệu PDF theo nhận diện thương hiệu

## Skill này làm gì, cần gì

Skill dựng tài liệu công ty (hợp đồng, báo giá, phiếu thu, đề nghị thanh toán...) từ HTML theo bộ nhận diện bạn khai trong `nhan-dien.md`, rồi render ra PDF bằng Chrome headless. Kèm theo:

- `nhan-dien.example.md`: mẫu khai tên công ty, MST, địa chỉ, logo, màu, font, tài khoản ngân hàng. Chép thành `nhan-dien.md` rồi điền.
- `assets/khung.html`: khung HTML dựng sẵn hai tầng letterhead, khối Bên A / Bên B, bảng số liệu, ô QR, khối ký. Placeholder dạng `{{KHOA}}`: khoá viết hoa của `nhan-dien.md` (`TEN_CONG_TY`, `TAGLINE`, `MAU_CHINH`...), cộng `FONT_CSS`, `LOGO_DOI_NGOAI_B64`, `TIEU_DE`, `SO_HIEU`, `NGAY`, `NOI`, thông tin Bên A (`TEN_BEN_A`, `DAI_DIEN_A`...), `BANG_CHU`, `SO_TRANG`. Điền xong phải grep `{{` để chắc không sót.
- `assets/fonts/`: font Kanit (SIL OFL 1.1, xem `assets/fonts/LICENSE-OFL.txt`) đã subset latin + vietnamese.
- `font-css.py`: in CSS `@font-face` nhúng base64 để dán vào HTML.
- `vietqr.py`: sinh VietQR động có số tiền và nội dung chuyển khoản.
- `kiem-pdf.py`: kiểm chữ trong PDF theo các luật cứng bên dưới.

Cần trên máy: Google Chrome (hoặc Chromium), Python 3 với `pip install pypdf qrcode pillow`, macOS (`qlmanage` có sẵn) hoặc Linux (`pdftoppm` trong gói `poppler-utils`) để soi ảnh. Không cần mạng khi render.

**Việc đầu tiên của mọi lần dùng skill: đọc `nhan-dien.md`.** Chưa có thì bảo chủ vault chép từ `nhan-dien.example.md` và điền, không tự bịa tên công ty, MST hay số tài khoản.

## 0. Luật số 0: chọn tầng, lấy bản mẫu, soi mắt

Ba bước này làm trước khi viết một dòng HTML. Bỏ qua bước nào là sai style ngay từ dòng đầu, vì dựng lại từ mô tả bằng chữ luôn lệch so với bản đã chốt.

**Bước 1. Chọn tầng tài liệu.**

| | Tầng đối ngoại (mang tiền về) | Tầng nội bộ (chi tiền, lưu nội bộ) |
|---|---|---|
| Dùng cho | Hợp đồng với khách, phụ lục, báo giá, biên bản nghiệm thu, đề xuất, đề nghị thanh toán | Hợp đồng thuê, hợp đồng với nhà cung cấp, phiếu thu, phiếu chi, giấy đề nghị, biên bản nội bộ, quyết định, bảng kê |
| Letterhead | Banner màu chính full-width | Khối gọn: logo trong hộp 20mm, rồi 3 dòng canh trái: tên công ty (in hoa, đậm), MST, địa chỉ |
| Quốc hiệu | Không | Có, nửa phải, Tiêu ngữ có đường kẻ ngang |
| Email, hotline trên letterhead | Có | Không |
| Logo | `logo_doi_ngoai` (chỉ biểu tượng) | `logo_noi_bo` (logo có chữ) |
| Khối thông tin | Dòng `nhãn : giá trị`, nhãn màu nhấn | Dòng `nhãn | giá trị` không viền, thoáng |
| Bảng viền nền kem | Bảng số liệu | Chỉ bảng số liệu, không dùng cho khối thông tin |

**Bước 2. Lấy bản mẫu đã chốt của đúng tầng đó.** Chủ vault đã duyệt một tài liệu nào trước đây thì mở nguồn HTML của nó, copy rồi sửa nội dung. Chỉ khi chưa có bản nào được duyệt mới bắt đầu từ `assets/khung.html`. Có bản mẫu PDF mà không còn HTML thì render ảnh bản mẫu ra và soi mắt trước khi viết CSS.

Vì vậy **dựng xong tài liệu mới thì phải lưu nguồn HTML cạnh PDF** (tên bắt đầu bằng dấu chấm để Obsidian không index). Mất nguồn HTML là lần sau phải dựng lại từ mô tả, và lệch.

**Bước 3. Soi mắt bằng ảnh render.**

```bash
# macOS, có sẵn
qlmanage -t -s 1700 -o <thư mục> "<file>.pdf"      # ra <file>.pdf.png
# Linux
pdftoppm -r 110 -png "<file>.pdf" <thư mục>/trang   # ra trang-1.png, trang-2.png
```

Render vào thư mục tạm riêng cho mỗi lần thử (`.../v2`, `.../v3`) để khỏi vướng cache Chrome, soi PNG bằng công cụ đọc ảnh, đạt rồi mới render vào vault. **Chưa soi mắt thì chưa được nói là xong**: `kiem-pdf.py` chỉ kiểm được chữ, không kiểm được bố cục.

## 1. Luật cứng: sai là làm lại

### 1.1 Cấm gạch dài ở mọi vị trí

Không dùng gạch dài U+2014 (em dash) hay gạch ngắn U+2013 (en dash) ở bất kỳ đâu: tiêu đề khối, dòng chức vụ, tên ngân hàng, mô tả trong bảng, tagline. Cần gạch thì dùng `-`. Tài liệu có gạch dài đọc như văn dịch máy, và chủ vault sẽ trả lại. Trước khi render:

```python
html = html.replace("\u2014", "-").replace("\u2013", "-")
assert "\u2014" not in html and "\u2013" not in html
```

### 1.2 Ngắt trang phải có nghĩa

Không để một Điều hay một mục bị cắt ngang giữa danh sách. Điều 5 không đủ chỗ ở cuối trang thì đẩy trọn Điều 5 sang trang sau, chừa trắng cuối trang trước. Chừa trắng là bình thường, cắt ngang mục là không đọc được.

```css
h2 { break-after: avoid; }        /* tiêu đề Điều không đứng cuối trang một mình */
.dieu { break-inside: avoid; }    /* bọc MỖI Điều trong <div class="dieu"> */
.ben, table.bang, .canhbao, table.ky { break-inside: avoid; }
```

Điều dài quá một trang thì bọc theo từng mục con (`5.1`, `5.2`) để chỗ cắt rơi vào ranh giới mục.

### 1.3 Khối ký không được rớt sang trang riêng

Khối ký nằm cùng trang với Điều cuối (bọc chung trong `<div class="dieu ket">`). Không đạt thì rút gọn câu, gộp gạch đầu dòng, giảm `line-height`. Không cắt điều khoản bảo vệ bên mình (loại trừ bảo hành, giới hạn trách nhiệm) để lấy chỗ.

### 1.4 Thông tin letterhead phải đúng `nhan-dien.md`

Tên công ty, MST, địa chỉ, email, hotline, website, số tài khoản, người đại diện: lấy nguyên văn từ `nhan-dien.md`, không gõ lại từ trí nhớ. Letterhead ghi `dia_chi_ngan` (một dòng, địa chỉ dài làm rớt dòng); khối thông tin Bên A / Bên B mới ghi `dia_chi_day_du`. Email dùng cho giấy tờ đăng ký doanh nghiệp hay email cá nhân không đưa lên letterhead.

### 1.5 Bố cục đã chốt cho phiếu, đề nghị thanh toán, báo giá, biên bản

1. **Không dùng `display:flex` cho bố cục ngang.** Nhiều hệ thống in PDF (wkhtmltopdf trong ERP, một số máy in ảo) không hiểu flexbox: logo bị đẩy lên trên chữ, QR nằm trên thông tin, ô ký về giữa. Chrome hiểu flex nên xem trước thấy đúng mà PDF thật vẫn vỡ. Letterhead, ô QR, khối ký dựng bằng `<table>` để chép sang hệ thống nào cũng ra đúng.
2. **Ô ký:** chứng từ một bên phát hành (đề nghị thanh toán, phiếu, hoá đơn thương mại) dùng một ô canh phải `54% | 46%`. Văn bản hai bên (hợp đồng, báo giá, biên bản) dùng hai ô `46% | 8% | 46%`.
3. **Khoảng cách:** tiêu đề tài liệu cách letterhead tối thiểu 16px; khối ký cách khung phía trên tối thiểu 18px; chỗ trống để ký 40px.
4. **Nhãn sát giá trị:** cột nhãn chỉ rộng vừa nhãn dài nhất (88 đến 98px, `white-space:nowrap`), giá trị mở đầu bằng `": "` đứng ngay sau. Cột nhãn rộng 118px trở lên làm giá trị trôi xa, khó đọc.
5. **Ô QR thanh toán:** khung viền, 1/3 bên trái cho QR (khoảng 118px, dòng nhỏ "Quét bằng app ngân hàng", vạch đứt ngăn), 2/3 bên phải cho thông tin (ngân hàng, số TK, chủ TK, số tiền to màu nhấn, nội dung).
6. **Ghi chú gộp một khung `.canhbao`, ngắn gọn**, không lặp hotline, email. Mẫu cho đề nghị thanh toán: "Quét mã QR là có sẵn số tiền và nội dung; chuyển thủ công vui lòng ghi đúng nội dung trên. Hoá đơn GTGT phát hành sau khi nhận đủ thanh toán, bản in này không phải hoá đơn."
7. **Bảng hàng:** tiêu đề cột không gãy dòng (`SL`, `Đơn vị`, `Đơn giá`, `Thành tiền`, `white-space:nowrap`); ghi "(đơn vị: đồng)" một lần ở dòng tổng thay vì "(VND)" trong từng cột.
8. **Chứng từ kế toán nội bộ chỉ in ô ký của người ký thật.** Ô nào in ra là phải ký (Thông tư 133/2016, Điều 85 khoản 5), và doanh nghiệp được tự thiết kế biểu mẫu (Điều 84 khoản 2). Công ty ít người thì gom các chức danh một người kiêm vào một ô, ví dụ "Giám đốc (kiêm người lập phiếu, thủ quỹ)". Chỉ thêm ô thứ hai khi có chủ thể khác: người nộp hoặc nhận tiền, người đề nghị tạm ứng, khách, đối tác. Luật Kế toán 88/2015 Điều 16 yêu cầu "chữ ký, họ và tên" nên **in sẵn họ tên dưới mọi ô ký**; Điều 19 khoản 3 yêu cầu phiếu chi có chữ ký kế toán trưởng hoặc người được uỷ quyền, nên phiếu chi giữ thêm ô đó. Chi tiết áp dụng cho công ty bạn thì hỏi kế toán của bạn, skill này không thay tư vấn.

## 2. Quy trình render

```bash
# 1. Đọc nhan-dien.md, chọn tầng, copy bản mẫu (hoặc assets/khung.html)
# 2. Sinh CSS font rồi dán vào <style>
python3 .agents/skills/tao-pdf-nhan-dien/font-css.py > /tmp/font.css
# 3. Render (macOS; Linux thay bằng google-chrome hoặc chromium)
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu \
  --user-data-dir="$(mktemp -d)" --no-pdf-header-footer \
  --print-to-pdf="<out>.pdf" "file://<đường dẫn tuyệt đối>.html"
# 4. Đếm trang, sửa dòng "gồm ... trang" cho khớp, render lại
# 5. Kiểm chữ
python3 .agents/skills/tao-pdf-nhan-dien/kiem-pdf.py "<out>.pdf" --cum "<số tiền>" --cum "<tên khách>"
# 6. Soi mắt (mục 0, bước 3)
```

- Dùng Chrome headless vì giữ đúng font và CSS hiện đại; không cần cài `weasyprint`, `wkhtmltopdf`, `pandoc`.
- **Không để `<link>` tới `fonts.googleapis.com` trong HTML.** Chrome headless gặp link ngoài có thể treo vô hạn và để lại hàng trăm tiến trình (dọn bằng `pkill -f "Google Chrome.*--headless"`). Font nhúng base64 bằng `@font-face` kèm `unicode-range` qua `font-css.py`.
- `--user-data-dir` mới cho mỗi lần render để hai lệnh Chrome không giành khoá hồ sơ.
- Logo nhúng **base64 data URI** (`base64 -i logo.png`); `src` trỏ file ngoài thì Chrome headless không tải.
- `extract_text()` của pypdf chèn khoảng trắng giữa chữ và dấu tiếng Việt (`C Ộ NG HÒA`); mọi phép so khớp chuỗi tiếng Việt phải bỏ hết khoảng trắng trước. `kiem-pdf.py` đã làm sẵn.
- Render nhiều lần mà số trang không đổi thì nghi Chrome cache: chèn một chuỗi lạ vào HTML rồi grep trong PDF. Đổi tên file hoặc render từ thư mục mới là hết.

## 3. Sinh VietQR động

```bash
python3 .agents/skills/tao-pdf-nhan-dien/vietqr.py --so-tien 8600000 \
  --noi-dung "TT HD 01-2026" --ra /tmp/qr.png
```

Mã BIN và số tài khoản đọc từ `nhan-dien.md` (`ngan_hang_bin`, `so_tai_khoan`), hoặc truyền `--bin`, `--tk`. Service `QRIBFTTA` (chuyển tới số tài khoản). Bỏ `--so-tien` thì ra QR tĩnh.

**Đổi số tài khoản thì phải sinh lại và quét thử bằng app ngân hàng thật** trước khi gửi khách. Sai một số là tiền đi nơi khác.

## 4. Khối thông tin hai bên

Mọi tài liệu (hợp đồng, báo giá, phiếu thu, đề nghị thanh toán) dùng cùng một khối `BÊN A` / `BÊN B` dạng dọc: bảng 2 cột, cột nhãn vừa nhãn dài nhất, cột giá trị bắt đầu bằng `": "` để mọi dấu hai chấm thẳng hàng. Dòng `Đại diện` đậm màu nhấn. Thông tin chưa có thì để chuỗi chấm `.....`.

**Bên A là khách, Bên B là công ty mình.** Không đảo, không đổi sang kiểu 2 cột ngang `SELLER / BUYER`: kiểu đó là mẫu hoá đơn thương mại tiếng Anh, lệch khỏi bộ tài liệu đã thống nhất.

**Viết tiếng Việt**, kể cả khi khách là pháp nhân nước ngoài. Tên dịch vụ giữ đúng chữ khách yêu cầu (ví dụ `Chatbot for customer service`) rồi giải thích tiếng Việt ở dòng `<small>` bên dưới.

### Ép tài liệu về một trang: thứ tự nén

Khối cuối (`.dieu.ket` gồm mục cuối + khối ký) có `break-inside:avoid` nên nhảy nguyên khối sang trang sau khi không đủ chỗ. Nén theo thứ tự này, hiệu quả giảm dần:

1. Khối `.ben`: `td` font `12.4px` padding `0.5px`, `h3` font `14px` margin `0 0 3px`. Riêng bước này thường cứu được cả một trang.
2. Body font `12.4` đến `13px`, `line-height` `1.34` đến `1.4`.
3. QR `88` đến `120px`, khoảng trống ký `30` đến `44px`, letterhead `padding 8px 13px`, logo `66` đến `76px`.
4. Gộp các dòng ghi chú phụ thành một đoạn.
5. Hoá đơn thương mại, đề nghị thanh toán chỉ cần một ô ký của Bên B (chứng từ bên bán phát hành). Hợp đồng vẫn hai ô.

## 5. Cấu trúc tài liệu

Letterhead, tiêu đề in hoa + thanh gradient màu nhấn, số hiệu, dòng "Hôm nay, ngày...", khối Bên A / Bên B, các Điều, khối ký. Số hiệu mới phải kiểm thư mục lưu hợp đồng của vault trước để không trùng; đặt theo một quy ước cố định, ví dụ `01/2026/HĐPM/<tên viết tắt>`.

## 6. Không bịa thông tin khách

Thiếu họ tên, CCCD, MST, địa chỉ thì để chuỗi chấm `.....` và **nói rõ với chủ vault chỗ nào còn trống**. Suy đoán tên từ biệt danh thì ghi chú `(cần xác nhận theo CCCD)`: tên sai làm hợp đồng vô giá trị.

## 7. Chữ cho dòng phần mềm tự phát triển

Nếu công ty bán phần mềm tự viết, chữ trên hợp đồng quyết định cách tính thuế GTGT của dòng đó, nên:

- Ghi "Cung ứng sản phẩm phần mềm [tên] - gói [tên], sản phẩm phần mềm do [công ty] phát triển, thời hạn bản quyền [kỳ]" và nêu rõ thuế suất áp dụng theo tư vấn của kế toán.
- Không dùng "thuê bao", "thuê", "cho thuê", "phí dịch vụ" cho dòng phần mềm; chữ "cho thuê" chỉ xuất hiện trong điều cấm khách cho thuê lại.
- Phí máy chủ, cài đặt, bảo trì, hỗ trợ luôn là **dòng riêng** với thuế suất riêng.
- Vai của khách ghi "BÊN MUA", không ghi "BÊN SỬ DỤNG DỊCH VỤ".

Thuế suất cụ thể thay đổi theo thời điểm và theo doanh nghiệp: hỏi kế toán, không tự chốt.

## 8. Không tự tạo hoá đơn GTGT bằng PDF

Hoá đơn GTGT, hoá đơn bán hàng phải phát hành từ hệ thống hoá đơn điện tử có mã cơ quan thuế. PDF tự dựng không phải hoá đơn và không có giá trị pháp lý. Skill này chỉ tạo:

- Phiếu đề nghị thanh toán (gửi khách để chuyển tiền, kèm VietQR)
- Phiếu thu, phiếu chi (chứng từ nội bộ)
- Hợp đồng, phụ lục, báo giá, biên bản, quyết định

## 9. Sau khi tạo xong

1. Lưu bản gốc vào đúng thư mục của vault (ví dụ `07_brain_kinh_doanh/Hợp đồng/` hoặc `07_brain_kinh_doanh/Chứng từ/YYYY-MM/`).
2. Đặt tên: `<số hiệu> - <nội dung> - <đối tác> - <trạng thái>.pdf` (`CHO KY` / `DA KY`).
3. Lưu `.html` nguồn cạnh PDF, tên bắt đầu bằng dấu chấm.
4. Chỉ đưa ra thư mục in, ký (ngoài vault) khi chủ vault đã chốt nội dung, và là **copy, không move**: vault là nguồn sự thật có git. Sửa lại sau khi đã copy thì copy đè ngay và nói rõ bản ngoài đã cập nhật. Mỗi giấy chỉ nằm một chỗ để không in nhầm bản cũ.
5. Ký xong: đổi tên bản trong vault thành `DA KY`, lưu ảnh hoặc scan bản ký cạnh đó.

## 10. Đổi tên file thì phải nói

Đổi tên hoặc xoá bản cũ làm link chủ vault đã bấm trước đó chết. Đổi tên thì gửi lại file kèm một câu nói rõ tên cũ không còn.
