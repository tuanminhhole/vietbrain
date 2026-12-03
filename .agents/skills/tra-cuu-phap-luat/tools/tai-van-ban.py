#!/usr/bin/env python3
"""Tải một văn bản PDF (bản ký số trên datafiles.chinhphu.vn) và chuyển thành Markdown vào kho Văn bản gốc.

Dùng: python3 tai-van-ban.py "<số hiệu>" "<URL PDF>" "<trích yếu>" [--hieu-luc "01/07/2026"] [--nguon-trang URL]
PDF có lớp chữ thì lấy chữ thẳng; PDF scan thì OCR từng trang bằng tesseract tiếng Việt.

Kho bản gốc lấy từ biến môi trường VAULT_VAN_BAN_GOC, mặc định "./Văn bản gốc".
Cần: pip install pypdf. OCR cần tesseract + gói ngôn ngữ vie (đặt TESSDATA_PREFIX nếu tessdata không ở chỗ mặc định).
"""
import argparse, io, os, re, subprocess, tempfile, urllib.request, datetime, hashlib
import pypdf

KHO = os.path.expanduser(os.environ.get("VAULT_VAN_BAN_GOC", "./Văn bản gốc"))
TESS = os.environ.get("TESSDATA_PREFIX", "")

def ten_tep(so):
    return re.sub(r"[/\\:]", "-", so.strip()) + ".md"

def tai(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()

def ocr_anh(du_lieu):
    with tempfile.NamedTemporaryFile(suffix=".img", delete=False) as f:
        f.write(du_lieu); p = f.name
    try:
        env = dict(os.environ)
        if TESS:
            env["TESSDATA_PREFIX"] = os.path.expanduser(TESS)
        out = subprocess.run(["tesseract", p, "-", "-l", "vie", "--psm", "4"], capture_output=True, env=env, timeout=300)
        return out.stdout.decode("utf-8", "ignore")
    finally:
        os.unlink(p)

def trich(pdf_bytes):
    r = pypdf.PdfReader(io.BytesIO(pdf_bytes))
    trang, cach = [], set()
    for i, pg in enumerate(r.pages, 1):
        t = (pg.extract_text() or "").strip()
        if len(t) > 200 and re.search(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", t):
            cach.add("chữ"); trang.append(t); continue
        anh = sorted(pg.images, key=lambda im: len(im.data), reverse=True)
        if anh:
            cach.add("OCR"); trang.append(ocr_anh(anh[0].data).strip())
        else:
            trang.append("[trang không trích được]")
    return trang, "+".join(sorted(cach)) or "không"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("so"); ap.add_argument("url"); ap.add_argument("trich_yeu")
    ap.add_argument("--hieu-luc", default="chưa ghi"); ap.add_argument("--nguon-trang", default="")
    a = ap.parse_args()
    os.makedirs(KHO, exist_ok=True)
    pdf = tai(a.url)
    trang, cach = trich(pdf)
    hom_nay = datetime.date.today().strftime("%d/%m/%Y")
    dau = [
        "---", "tags: [van-ban-goc, phap-ly]", f"so_hieu: \"{a.so}\"", f"hieu_luc: \"{a.hieu_luc}\"",
        f"ngay_tai: \"{hom_nay}\"", f"cach_trich: \"{cach}\"", f"sha256_pdf: \"{hashlib.sha256(pdf).hexdigest()[:16]}\"", "---", "",
        f"# {a.so} - {a.trich_yeu}", "",
        f"- Nguồn PDF ký số: {a.url}",
    ]
    if a.nguon_trang: dau.append(f"- Trang văn bản: {a.nguon_trang}")
    dau += [f"- Tải ngày {hom_nay}, trích bằng: {cach}." + (" **Bản OCR: có thể sai dấu, sai số; trước khi trích dẫn con số hoặc câu chữ quyết định, mở PDF gốc đối chiếu.**" if "OCR" in cach else ""),
            "- Liên quan: [[README]]", ""]
    than = "\n\n".join(f"<!-- trang {i} -->\n{t}" for i, t in enumerate(trang, 1))
    ra = os.path.join(KHO, ten_tep(a.so))
    with open(ra, "w", encoding="utf-8") as f:
        f.write("\n".join(dau) + "\n" + than.replace(chr(0x2014), "-").replace(chr(0x2013), "-") + "\n")
    print(f"{ra} | {len(trang)} trang | {cach}")

if __name__ == "__main__":
    main()
