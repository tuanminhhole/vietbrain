#!/usr/bin/env python3
"""Dò văn bản mới trên vanban.chinhphu.vn. Văn bản liên quan thì in ra stdout và ghi vào mục 8 "Chờ xác minh"
của resources/van-ban-hien-hanh.md.

Không sửa kết luận nào trong danh mục: chỉ đưa vào hàng chờ để người dùng hoặc agent đọc bản gốc rồi xác minh.
Chạy: python3 do-van-ban-moi.py [--thu]
  --thu: chỉ in kết quả, không ghi tệp nào (kể cả da-thay.json).
Lịch: tự đặt cron hoặc launchd theo ý bạn, ví dụ 2 lần một tuần. Script không gửi thông báo đi đâu,
muốn nhận tin thì nối stdout vào kênh của bạn.

Chỉnh TU_KHOA và LOAI_TRU bên dưới theo lĩnh vực bạn quan tâm.
"""
import datetime, json, os, re, sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import vanban_cp  # noqa: E402

DANH_MUC = os.path.join(DIR, "..", "resources", "van-ban-hien-hanh.md")
DA_THAY = os.path.join(DIR, "da-thay.json")
DANH_MUC_MAU = DANH_MUC.replace("van-ban-hien-hanh.md", "van-ban-hien-hanh.example.md")
if not os.path.exists(DANH_MUC) and os.path.exists(DANH_MUC_MAU):
    import shutil
    shutil.copy(DANH_MUC_MAU, DANH_MUC)
    print(f"Chưa có bảng riêng, đã chép mẫu thành {os.path.relpath(DANH_MUC)}.")
BD, KT = "<!-- CHO-XAC-MINH-BAT-DAU -->", "<!-- CHO-XAC-MINH-KET-THUC -->"

# Chỉ xét văn bản quy phạm (luật, nghị quyết QH, nghị định, thông tư, quyết định QPPL, văn bản hợp nhất).
LOAI = re.compile(r"^\d+/20\d{2}/(QH1\d|NĐ-CP|TT-[A-ZĐ]+|QĐ-TTg|NQ-UBTVQH1\d|UBTVQH1\d|VBHN-[A-ZĐ-]+)$", re.I)

# Từ khoá trong trích yếu khiến văn bản được coi là liên quan. Sửa theo lĩnh vực của bạn.
TU_KHOA = [
    "thuế", "hóa đơn", "hoá đơn", "chứng từ", "kế toán", "kiểm toán", "doanh nghiệp", "đăng ký kinh doanh",
    "hộ kinh doanh", "kinh tế tư nhân", "nhỏ và vừa", "đầu tư", "phá sản", "bảo hiểm xã hội", "bảo hiểm thất nghiệp",
    "bảo hiểm y tế", "tiền lương", "lương cơ sở", "lương tối thiểu", "lao động", "việc làm", "dữ liệu",
    "an ninh mạng", "thương mại điện tử", "quảng cáo", "trí tuệ nhân tạo", "giao dịch điện tử", "chữ ký",
    "công nghệ số", "chuyển đổi số", "công nghệ thông tin", "viễn thông", "sở hữu trí tuệ", "quyền tác giả",
    "người tiêu dùng", "thanh toán", "phí", "lệ phí", "tài sản cố định", "khấu hao", "bãi bỏ", "hợp nhất",
]
# Văn bản mà trích yếu chỉ nói tới các ngành này thì bỏ qua (trừ khi vẫn chạm thuế, hoá đơn, kế toán, dữ liệu).
# Mặc định để trống; ví dụ cho một công ty phần mềm: ["khoáng sản", "thủy sản", "quốc phòng", "y tế", "đất đai"].
LOAI_TRU = []
# Thông tư của các bộ này bỏ qua nếu trích yếu không nhắc số hiệu nào có trong danh mục. Ví dụ: ("TT-BYT", "TT-BQP").
CO_QUAN_BO_QUA_KHI_KHONG_NHAC_SO = ()


def _chuan(loai):
    loai = loai.upper()
    return "QH" if loai.startswith("QH") or loai == "LUẬT" else loai[:2]


def so_trong_danh_muc():
    """Tập (số/năm, loại) có trong danh mục: 'NĐ 254/2026', 'Luật 108/2025', '254/2026/NĐ-CP'."""
    s = open(DANH_MUC, encoding="utf-8").read()
    a = {(n, _chuan(l)) for l, n in re.findall(r"\b(Luật|NĐ|TT|NQ)\s+(\d{1,4}/20\d{2})\b", s)}
    b = {(n, _chuan(l)) for n, l in re.findall(r"\b(\d{1,4}/20\d{2})/(QH1\d|NĐ|TT|NQ)", s)}
    return a | b


def so_nhac_trong(text):
    return {(n, _chuan(l)) for n, l in re.findall(r"\b(\d{1,4}/20\d{2})/(QH1\d|NĐ|TT|NQ)", text)}


def lien_quan(d, so_dm):
    so, ty = d["so"], d["trich_yeu"].lower()
    if not LOAI.search(so):
        return None
    nhac = sorted(n + " " + l for n, l in so_nhac_trong(d["trich_yeu"]) & so_dm)
    if nhac:
        return "sửa/nhắc " + ", ".join(nhac) + " (có trong danh mục)"
    if CO_QUAN_BO_QUA_KHI_KHONG_NHAC_SO and so.upper().endswith(CO_QUAN_BO_QUA_KHI_KHONG_NHAC_SO):
        return None
    tk = [k for k in TU_KHOA if re.search(r"(?<!\w)" + re.escape(k) + r"(?!\w)", ty)]
    if not tk:
        return None
    if any(x in ty for x in LOAI_TRU) and not any(k in ty for k in ("thuế", "hóa đơn", "hoá đơn", "kế toán", "dữ liệu")):
        return None
    return "từ khoá: " + ", ".join(tk[:4])


def main():
    thu = "--thu" in sys.argv
    da = set(json.load(open(DA_THAY))) if os.path.exists(DA_THAY) else set()
    lan_dau = not da
    ds = vanban_cp.moi_nhat()
    if not ds:
        print("LỖI: không đọc được danh sách vanban.chinhphu.vn (trang đổi cấu trúc?)", file=sys.stderr)
        sys.exit(1)
    so_dm = so_trong_danh_muc()
    moi = []
    for d in ds:
        khoa = d["so"] + "|" + d["ngay"]
        if khoa in da:
            continue
        da.add(khoa)
        ly_do = lien_quan(d, so_dm)
        if ly_do:
            moi.append((d, ly_do))
    hom_nay = datetime.date.today().strftime("%d/%m/%Y")
    dong = [f"- [ ] {hom_nay} · **{d['so']}** ({d['ngay']}) {d['trich_yeu'][:220]} · "
            f"[PDF]({(d['pdf'] or [d['trang']])[0]}) · {ly}" for d, ly in moi]
    print(f"{hom_nay}: đọc {len(ds)} văn bản trên trang, {len(moi)} liên quan" + (" (lần chạy đầu)" if lan_dau else ""))
    print("\n".join(dong) or "(không có văn bản mới liên quan)")
    if thu:
        return
    if dong:
        s = open(DANH_MUC, encoding="utf-8").read()
        if KT not in s:
            sys.exit(f"Không thấy dấu mốc {KT} trong {DANH_MUC}; không ghi được mục Chờ xác minh.")
        i = s.index(KT)
        s = s[:i] + "\n".join(dong) + "\n" + s[i:]
        open(DANH_MUC, "w", encoding="utf-8").write(s)
        print(f"Đã ghi {len(dong)} dòng vào mục 8 Chờ xác minh của van-ban-hien-hanh.md.")
    json.dump(sorted(da), open(DA_THAY, "w"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
