# AGENTS.md - cách mọi AI làm việc với bộ não này

> Claude Code, Codex, Antigravity, Gemini CLI, Cursor... đều đọc file này. Luật chỉ viết ở đây, file của từng AI chỉ trỏ về.

## Thứ tự đọc khi mở phiên

1. `CONTEXT.md` - bạn là ai, dự án nào, luật cứng.
2. Thư gửi mình trong `00_Hộp_thư_đến/Bàn giao/` (mục có tiêu đề `Cho <tên AI>` hoặc `Cho mọi AI`).
3. Trong repo code: `AGENTS.md` của repo và khối "Đang dở" trong `TASKS.md`.
4. Chỉ mở thêm ghi chú khi việc đang làm cần. Tìm qua `50_Bản_đồ/Trang chủ.md` hoặc mục lục của từng phòng, không quét cả vault.

## Khi người dùng nói "setup bộ não này cho tôi"

Làm theo thứ tự, phần nào làm được thì làm trước, phần cần hỏi thì gom câu hỏi lại hỏi một lượt:

1. Đọc `README.md`, `CONTEXT.md`, `01_brain_dự_án/Dự án mẫu.md`.
2. Hỏi người dùng để điền `CONTEXT.md` mục 1, 3 và 4: tên gọi, vai trò, stack quen tay, cách muốn AI làm việc, hạ tầng đang chạy, luật cứng riêng. Chưa có câu trả lời thì để nguyên chỗ trống, không bịa.
3. Với mỗi thư mục dự án người dùng chỉ: đọc README, file cấu hình (package.json, go.mod, composer.json...), `git log` gần nhất, rồi tạo `01_brain_dự_án/<tên dự án>.md` theo khung `Dự án mẫu.md`, thêm một dòng vào bảng dự án trong `CONTEXT.md` mục 2 và vào mục "Danh sách dự án" của `50_Bản_đồ/Bản đồ Dự án.md`.
4. Chép 4 file trong `mau-repo/` vào gốc mỗi repo đó, không ghi đè file đã có. Điền `AGENTS.md` và `TASKS.md` của repo theo code thật (lệnh chạy, lệnh test, nhánh).
5. Chạy `./do-kich-thuoc.sh` và báo số token `CONTEXT.md` đang chiếm.
6. Chỉ chạy `cai-dat.sh` khi người dùng đồng ý. Máy đã có `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` hay `~/.gemini/GEMINI.md` thì script bỏ qua file đó: nói cho người dùng biết phải tự thêm dòng trỏ về `CONTEXT.md` của bộ não.
7. Không commit, không xoá `Dự án mẫu.md` khi chưa được bảo.

## Ba việc AI làm với bộ não

- **Nạp:** tài liệu thô (link, file, ghi chép) vào `00_Hộp_thư_đến/`. AI đọc rồi viết thành ghi chú ngắn trong đúng phòng `brain_*`, thêm một dòng vào mục lục của phòng đó. Không sửa tài liệu thô.
- **Hỏi:** đọc mục lục trước, mở đúng ghi chú, trả lời kèm đường dẫn ghi chú đã dùng.
- **Dọn:** mỗi tuần, tìm ghi chú trùng nhau, mâu thuẫn hoặc đã cũ. Liệt kê ra cho chủ vault duyệt, **không tự xoá**.

## Khi hết quota hoặc đổi AI giữa chừng

- Trước khi dừng hoặc sắp nén context: cập nhật khối "Đang dở" trong `TASKS.md` của repo (nhánh, commit, đã làm gì, bước tiếp theo, lệnh test, quyết định đã chốt).
- AI vào sau đọc khối đó rồi làm tiếp. Không đoán, không làm lại từ đầu.
- Việc chéo dự án ghi vào `00_Hộp_thư_đến/Bàn giao/tu-<tên AI>.md`. Chỉ ghi thêm, mỗi AI chỉ ghi file của mình.

## Bài học thành luật

- Gặp lỗi hoặc bị chủ vault sửa thì ghi một ghi chú vào `09_brain_bài_học/`, thêm một dòng vào `Mục lục Bài học.md`.
- Bài học áp cho mọi dự án và đã được chủ vault duyệt thì mới đưa lên `CONTEXT.md` mục luật cứng, viết một dòng.

## Skill dùng chung

- Skill nằm ở `.agents/skills/<tên>/SKILL.md`. `.claude/skills` là đường tắt trỏ vào cùng thư mục đó.
- AI nào không tự nạp skill thì đọc `SKILL.md` khi việc khớp với phần mô tả.

## Cách viết ghi chú

- Mỗi ghi chú một ý, tên file nói đúng nội dung.
- Có ngày, có nguồn.
- Liên kết bằng `[[Tên ghi chú]]`.
- Thông tin có thể cũ: ghi "đối soát ngày ..." và kiểm tra nguồn thật trước khi khẳng định.

## Cấm

- Không ghi mật khẩu, API key, token, khoá vào vault.
- Không xoá hay di chuyển ghi chú khi chủ vault chưa đồng ý.
- Không chép nguyên `CONTEXT.md` sang chỗ khác, chỉ trỏ tới nó.
