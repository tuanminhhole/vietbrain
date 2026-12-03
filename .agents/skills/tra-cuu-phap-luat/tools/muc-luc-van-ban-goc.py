#!/usr/bin/env python3
"""Dựng lại README.md (mục lục) của kho Văn bản gốc từ phần đầu (frontmatter) mỗi tệp.

Kho lấy từ biến môi trường VAULT_VAN_BAN_GOC, mặc định "./Văn bản gốc".
Chạy sau mỗi lần thêm văn bản bằng tai-van-ban.py.
"""
import os, re, sys
KHO = os.path.expanduser(os.environ.get("VAULT_VAN_BAN_GOC", "./Văn bản gốc"))
if not os.path.isdir(KHO):
    sys.exit(f"Không thấy kho {KHO!r}. Đặt biến VAULT_VAN_BAN_GOC trỏ tới thư mục kho bản gốc.")
hang = []
for f in sorted(os.listdir(KHO)):
    if not f.endswith(".md") or f == "README.md":
        continue
    s = open(os.path.join(KHO, f), encoding="utf-8").read()
    so = re.search(r'^so_hieu: "(.*)"', s, re.M); ty = re.search(r"^# .*? - (.*)$", s, re.M)
    cach = re.search(r'^cach_trich: "(.*)"', s, re.M); ngay = re.search(r'^ngay_tai: "(.*)"', s, re.M)
    if not so:
        print(f"bỏ qua {f}: thiếu so_hieu trong frontmatter", file=sys.stderr); continue
    trang = len(re.findall(r"<!-- trang \d+ -->", s))
    loai = 0 if "/QH" in so.group(1) else 1 if "NĐ-CP" in so.group(1) else 2
    nam_m = re.search(r"/(20\d\d)", so.group(1))
    nam = int(nam_m.group(1)) if nam_m else 0
    hang.append((loai, -nam, so.group(1), ty.group(1)[:110] if ty else "", trang,
                 cach.group(1) if cach else "", ngay.group(1) if ngay else "", f[:-3]))
hang.sort()
ra = ["---", "tags: [van-ban-goc, phap-ly, muc-luc]", "---", "", "# Văn bản gốc - kho tra cứu pháp lý",
      "", "Bản gốc tải từ `datafiles.chinhphu.vn` (Công báo, bản ký số) rồi chuyển chữ. Dùng để grep và trích nguyên văn "
      "thay vì lên web. **Bản OCR có thể sai dấu, sai số**: câu chữ hay con số quyết định kết luận thì mở PDF gốc (link đầu mỗi tệp) đối chiếu.",
      "", "- Thêm văn bản: `python3 .agents/skills/tra-cuu-phap-luat/tools/tai-van-ban.py \"<số hiệu>\" \"<URL PDF>\" \"<trích yếu>\"` "
      "(tìm URL bằng `tools/vanban_cp.py`), rồi chạy `tools/muc-luc-van-ban-goc.py` để dựng lại trang này.",
      "- Danh mục hiệu lực, văn bản đã hết hiệu lực: `.agents/skills/tra-cuu-phap-luat/resources/van-ban-hien-hanh.md`.", "",
      "| Số hiệu | Trích yếu | Trang | Trích bằng | Tải ngày |", "|---|---|---|---|---|"]
for _, _, so, ty, tr, c, n, f in hang:
    ra.append(f"| [[{f}\\|{so}]] | {ty} | {tr} | {c} | {n} |")
open(os.path.join(KHO, "README.md"), "w", encoding="utf-8").write("\n".join(ra) + "\n")
print(len(hang), "văn bản")
