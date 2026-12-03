---
created: <ngày>
---

# Không sửa thẳng trên production

- Chuyện gì xảy ra: <ngày>, sửa nóng một file trên máy chủ, lần deploy sau bị ghi đè, lỗi quay lại.
- Luật rút ra: mọi thay đổi đi từ repo, test ở máy mình, rồi mới deploy.
- Áp dụng khi: AI đề xuất `ssh` vào máy chủ để sửa file.
