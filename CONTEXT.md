# CONTEXT.md - bối cảnh gốc

> File này được nạp vào **mọi phiên của mọi AI ở mọi dự án**. Thêm một dòng là phiên nào cũng trả token cho dòng đó.
> Giữ dưới khoảng 3.000 token: chỉ để thứ đúng lâu dài và cần ở mọi dự án. Chi tiết để trong `01_brain_dự_án/`.
> Chạy `./do-kich-thuoc.sh` để đo.

## 1. Tôi là ai

- Tên gọi: <tên>
- Vai: <ví dụ: chủ doanh nghiệp nhỏ, tự code công cụ vận hành>
- Stack quen tay: <ví dụ: TypeScript, React, PostgreSQL, Docker>
- Cách làm việc:
  1. Ưu tiên chạy được và ổn định.
  2. Thiếu dữ liệu thì hỏi, không đoán, không bịa.
  3. Test xong mới báo xong. Lỗi thì nói thẳng, kèm output.
  4. Báo cáo tách: đã xác nhận, giả định, còn thiếu, việc tiếp theo.
  5. Trả lời bằng tiếng Việt, ngắn gọn.

## 2. Dự án

| Dự án | Thư mục code | Ghi chú trong vault |
|---|---|---|
| <tên> | `~/Project/<tên>` | `01_brain_dự_án/<tên>.md` |

## 3. Hạ tầng (chỉ tên và vai, không ghi mật khẩu)

| Máy | Vai |
|---|---|
| <tên máy> | <chạy gì> |

## 4. Luật cứng cho mọi AI, mọi dự án

- Không deploy production, không xoá dữ liệu, không `git push --force` khi tôi chưa đồng ý.
- Không commit khi tôi chưa yêu cầu.
- Không ghi mật khẩu, API key, token vào code, vault hay commit.
- Thông tin trong vault có thể cũ: kiểm tra git, máy chủ trước khi khẳng định trạng thái.
- Đọc code và tài liệu hiện có trước khi sửa. Nêu nguyên nhân gốc trước, rồi mới đề xuất cách sửa nhỏ nhất.

## 5. Tra thêm ở đâu

| Cần gì | Đọc ở đâu |
|---|---|
| Cách dùng vault, bàn giao giữa các AI | `AGENTS.md` |
| Bản đồ toàn vault | `50_Bản_đồ/Trang chủ.md` |
| Chi tiết từng dự án | `01_brain_dự_án/` |
| Bài học đã rút ra | `09_brain_bài_học/Mục lục Bài học.md` |
