# Changelog

## v2.0.0 - 2026-12-03

- `README.md` và `README.en.md` song ngữ, trỏ nhau bằng hàng cờ ở đầu trang. Câu mở đầu nêu nỗi đau trước (hết quota giữa chừng, đổi AI vẫn biết đang làm tới đâu), định nghĩa sau. Mô tả repo trên GitHub bằng tiếng Anh.
- GIF demo ngay dưới banner, hai bản `assets/demo.gif` (Việt) và `assets/demo.en.gif` (Anh): hỏi Claude Code "đang làm tới đâu", nó trả lời từ `TASKS.md`; hết quota, mở Codex hỏi lại, nó làm tiếp đúng bước. GIF là mô phỏng dựng bằng vhs từ kịch bản ở `assets/demo/`, không quay AI thật; dự án và câu trả lời là dữ liệu giả lập.
- Đổi hướng: bộ não chung cho các AI code (Claude Code, Codex, Antigravity, Cursor), thay cho bản xoay quanh bot AI chạy nền.
- Thêm `CONTEXT.md` (bối cảnh gốc, giữ dưới khoảng 3.000 token), `AGENTS.md` (luật chung cho mọi AI), `CLAUDE.md` và `GEMINI.md` chỉ trỏ về `AGENTS.md`.
- Thêm hộp thư `00_Hộp_thư_đến/Bàn giao/`, thư mục `Ghi chú phiên/`, mẫu ghi chú phiên.
- Thêm `mau-repo/` (CLAUDE.md, AGENTS.md, GEMINI.md, TASKS.md có khối "Đang dở") để chép vào từng repo code.
- Thêm skill dùng chung ở `.agents/skills/` (`.claude/skills` trỏ vào cùng chỗ): `viet-bai`, `tra-cuu-phap-luat`, `tao-pdf-nhan-dien`.
- Thêm `cai-dat.sh` (tạo file luật toàn máy, không ghi đè), `cai-skill.sh` (cài skill bên thứ ba: tasteskill, impeccable) và `do-kich-thuoc.sh` (ước lượng token mỗi phiên).
- Bỏ hướng dẫn cài bot chạy nền và `AGENT.md` cũ. Thay `vault-constitution.md` bằng `Hiến pháp vault.md` ngắn hơn.

## v1.0.0 - 2026-06-20

- Bộ khung Second Brain tiếng Việt cho Obsidian: phòng tri thức, PARA, Zettelkasten, MOC, CODE.
