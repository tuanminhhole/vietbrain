# Nguồn GIF demo

`demo.gif` (tiếng Việt) và `demo.en.gif` (tiếng Anh, tape `demo.en.tape`, script `bin-en/`) ở thư mục trên là mô phỏng dựng bằng [vhs](https://github.com/charmbracelet/vhs): `bin/claude` và `bin/codex` là hai script giả in câu trả lời theo kịch bản, không gọi AI thật. Dự án `shop-api` và nội dung trả lời là dữ liệu giả lập; file `TASKS.md`, `CONTEXT.md` và luồng bàn giao là thật.

Dựng lại:

```bash
brew install vhs
cd assets/demo && vhs demo.tape && vhs demo.en.tape
```
