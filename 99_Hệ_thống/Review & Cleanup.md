---
type: system
status: evergreen
tags:
  - System/Maintenance
---

# Dọn vault định kỳ

Vault không dọn thì thành bãi rác, AI nạp nặng mà hiểu bạn không hơn. Việc dọn giao cho AI làm, bạn chỉ duyệt. Luật chi tiết cho AI ở `AGENTS.md` mục "Ba việc AI làm với bộ não".

## Mỗi tuần (nói với AI: "dọn hộp thư")

1. AI đọc từng mục trong `00_Hộp_thư_đến/`, viết thành ghi chú ngắn vào đúng phòng `brain_*`, thêm một dòng vào mục lục của phòng đó. Tài liệu thô giữ nguyên hoặc đưa vào `90_Lưu_trữ/`.
2. Việc liên quan dự án ghi vào `01_brain_dự_án/<tên dự án>.md`, không tạo thư mục con.
3. AI liệt kê ghi chú trùng, mâu thuẫn hoặc đã cũ để bạn quyết. AI không tự xoá.
4. Mục tiêu: hộp thư không có mục nào quá 7 ngày.

## Mỗi tháng

- Đọc lại `09_brain_bài_học/`: bài học nào áp cho mọi dự án và bạn đã duyệt thì đưa lên `CONTEXT.md` thành một dòng luật, rồi bỏ bản dài.
- Chạy `./do-kich-thuoc.sh`. Phần nạp mọi phiên quá 4.000 token thì tách bớt sang ghi chú riêng.

## Mỗi quý

- Dự án đã xong hoặc bỏ thì chuyển ghi chú sang `90_Lưu_trữ/` và xoá dòng trong bảng dự án của `CONTEXT.md`.
- Mở `50_Bản_đồ/Trang chủ.md`, kiểm từng phòng còn mục lục đúng không.
- Ảnh đính kèm không còn được liên kết trong `00_Hộp_thư_đến/Attachments/` thì xoá (Obsidian có plugin Clear Unused Images).

## Liên kết

- [[Hiến pháp vault]]
- [[Trang chủ]]
