# Văn bản hiện hành của bạn (bảng mẫu, tự điền)

> **Mốc đối soát: chưa có.** Đọc tệp này TRƯỚC khi mở file domain. Domain cho khung quy trình; tệp này cho số hiệu đúng tại thời điểm của bạn.
>
> Tệp này là **trạng thái riêng của mỗi người dùng**, repo chỉ cung cấp khung rỗng. Bạn điền dần sau mỗi lần tra cứu: tra xong một văn bản thì thêm một dòng, ghi mức tin cậy và ngày kiểm.
>
> Mức tin cậy (cột "Mức"):
> - 🟢 **Đã đọc gốc**: đã trích nguyên văn từ bản gốc trong một báo cáo hoặc trong kho bản gốc. Dùng được, vẫn nên mở lại điều khoản khi trích.
> - ✅ **Nhiều nguồn**: từ 2 nguồn thứ cấp trở lên khớp số hiệu, ngày, hiệu lực. Chưa đọc nguyên văn: trước khi trích PHẢI mở văn bản gốc.
> - 🟡 **Chưa chắc**: một nguồn, hoặc các nguồn mâu thuẫn. Coi là đầu mối, không dùng làm căn cứ.
>
> **Hạn dùng (bắt buộc):** dòng có "Kiểm lần cuối" quá **90 ngày**, hoặc đã qua một mốc ở mục 7, thì PHẢI tra lại chiều ngang (đã bị sửa, thay thế chưa) theo `cross-reference-guide.md` trước khi dùng làm căn cứ; tra xong sửa dòng và đổi ngày. Văn bản ở mục 8 "Chờ xác minh" mà đụng tới vấn đề đang tra thì đọc nó trước.
>
> **Bản gốc trên máy:** văn bản đã có trong kho bản gốc (biến `VAULT_VAN_BAN_GOC`, xem `README.md` ở đó) thì grep bản gốc trước, chỉ lên web khi không có hoặc cần kiểm bản mới hơn.
>
> Tệp này là ảnh chụp. Văn bản ra liên tục; mỗi lần tra vẫn phải chạy chiều ngang. Phát hiện dòng nào sai thì **sửa ngay tệp này** và đổi mốc đối soát ở đầu.

## Cách điền một dòng

| Cột | Ghi gì |
|---|---|
| Văn bản | Loại, số hiệu, tên gọi ngắn; văn bản sửa đổi ghi "sửa bởi ..." |
| Hiệu lực | Ngày có hiệu lực (DD/MM/YYYY); ghi rõ nếu từng phần có ngày khác nhau |
| Ghi chú | Điều khoản hay dùng, điểm khác bản cũ, văn bản nào bị thay |
| Mức | 🟢, ✅ hoặc 🟡 theo định nghĩa ở trên |
| Kiểm lần cuối | Ngày bạn tra chiều ngang gần nhất (DD/MM/YYYY). Quá 90 ngày là phải tra lại |

Ví dụ một dòng (minh hoạ cách ghi, không phải căn cứ; tự kiểm trước khi dùng):

| Văn bản | Hiệu lực | Ghi chú | Mức | Kiểm lần cuối |
|---|---|---|---|---|
| Bộ luật Lao động 45/2019/QH14 + NĐ 145/2020/NĐ-CP | 01/01/2021 | Đ36 đơn phương chấm dứt, Đ42 phương án sử dụng lao động | ✅ | 01/01/2026 |

---

## 1. Doanh nghiệp, đăng ký kinh doanh, hộ kinh doanh

| Văn bản | Hiệu lực | Ghi chú | Mức | Kiểm lần cuối |
|---|---|---|---|---|
| | | | | |

## 2. Kế toán, chứng từ, hoá đơn

| Văn bản | Hiệu lực | Ghi chú | Mức | Kiểm lần cuối |
|---|---|---|---|---|
| | | | | |

## 3. Thuế

| Văn bản | Hiệu lực | Ghi chú | Mức | Kiểm lần cuối |
|---|---|---|---|---|
| | | | | |

## 4. Lao động, BHXH, tiền lương

| Văn bản | Hiệu lực | Ghi chú | Mức | Kiểm lần cuối |
|---|---|---|---|---|
| | | | | |

## 5. Dữ liệu cá nhân, an ninh mạng, thương mại điện tử, quảng cáo, AI, sở hữu trí tuệ, người tiêu dùng

| Văn bản | Hiệu lực | Ghi chú | Mức | Kiểm lần cuối |
|---|---|---|---|---|
| | | | | |

---

## 6. ĐỪNG VIỆN DẪN: văn bản đã hết hiệu lực hay bị gọi nhầm

Mỗi lần phát hiện một văn bản đã bị thay thế, thêm một dòng vào đây để lần sau không trích nhầm.

| Văn bản cũ | Hết hiệu lực | Dùng thay |
|---|---|---|
| | | |

## 7. Theo dõi (dự thảo, mốc sắp tới)

Ghi các mốc ngày mà qua đó phải tra lại (ví dụ: ngày hết hạn một chính sách giảm thuế, ngày một luật mới có hiệu lực) và các dự thảo đang chờ thông qua.

- (chưa có)

## 8. Chờ xác minh (`tools/do-van-ban-moi.py` tự thêm, bạn xác minh)

> Script quét vanban.chinhphu.vn; văn bản mới khớp từ khoá hoặc nhắc số hiệu có trong tệp này thì được thêm vào giữa hai dấu mốc dưới đây. Khi xác minh: đọc bản gốc, đúng thì chuyển vào mục 1-6 (sửa dòng cũ, thêm vào bảng ĐỪNG VIỆN DẪN nếu bị thay), rồi xoá khỏi đây. Không liên quan thì xoá. Giữ nguyên hai dòng chú thích HTML vì script dựa vào chúng.

<!-- CHO-XAC-MINH-BAT-DAU -->
<!-- CHO-XAC-MINH-KET-THUC -->
