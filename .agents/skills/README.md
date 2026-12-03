# Skill dùng chung

Mọi AI (Claude Code, Codex, Antigravity, Cursor) đọc skill ở đây. `.claude/skills` chỉ là liên kết trỏ vào thư mục này.
Khi cần việc gì, bạn nhắc đúng từ khoá trong `description` của skill là AI tự mở, bạn không phải nhớ mình có skill nào.

| Skill | Làm gì | Nguồn |
|---|---|---|
| `viet-bai/` | Viết bài đăng theo giọng của chủ vault | repo này |
| `tra-cuu-phap-luat/` | Tra cứu pháp luật Việt Nam có trích dẫn nguyên văn, xử lý mâu thuẫn văn bản, lưu vết; hợp với người tự vận hành công ty một mình hoặc đang chạy agent kế toán | repo này |
| `tao-pdf-nhan-dien/` | Dựng hợp đồng, báo giá, phiếu thu ra PDF đúng nhận diện thương hiệu của bạn, có VietQR | repo này |
| `impeccable/` | Soát và sửa giao diện cho khỏi mùi AI: bố cục, chữ, màu, chuyển động, copy; có lệnh audit, polish, quieter, bolder | [pbakaus/impeccable](https://github.com/pbakaus/impeccable), Apache 2.0, cài bằng `./cai-skill.sh` |
| `design-taste-frontend/` | Thiết kế web bớt mùi AI (tasteskill), có bộ kiểm trong trình duyệt thật | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill), MIT, cài bằng `./cai-skill.sh` vì nặng khoảng 40 MB |

Thêm skill mới: tạo thư mục có `SKILL.md` với frontmatter `name` và `description` (ghi rõ từ khoá kích hoạt), rồi thêm một dòng vào bảng này.
Skill lấy từ nơi khác thì khai vào `cai-skill.sh` thay vì chép vào repo.
