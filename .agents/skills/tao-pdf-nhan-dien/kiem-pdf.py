#!/usr/bin/env python3
"""Kiểm chữ trong PDF vừa render theo các luật cứng của skill tao-pdf-nhan-dien.

    python3 kiem-pdf.py "<file>.pdf" [--cum "8.600.000" --cum "Điều 5"] [--nhan-dien nhan-dien.md]

Kiểm được: gạch dài, email/MST/hotline trên letterhead khớp nhan-dien.md, khối ký không
đứng riêng một trang, số trang khai trong văn bản khớp số trang thật, cụm bắt buộc.
KHÔNG kiểm được bố cục: vẫn phải soi mắt bằng ảnh render (qlmanage hoặc pdftoppm).

Lưu ý: pypdf extract_text() chèn khoảng trắng giữa chữ và dấu tiếng Việt ('C Ộ NG HÒA'),
nên mọi phép so khớp đều bỏ hết khoảng trắng trước khi so.
Cần: pip install pypdf
"""
import argparse
import pathlib
import re
import sys

try:
    from pypdf import PdfReader
except ImportError:
    sys.exit('Thiếu thư viện: pip install pypdf')

HERE = pathlib.Path(__file__).resolve().parent


def doc_nhan_dien(duong_dan=None):
    ung_vien = [pathlib.Path(duong_dan)] if duong_dan else [
        HERE / 'nhan-dien.md',
        pathlib.Path.cwd() / 'nhan-dien.md',
    ]
    for p in ung_vien:
        if p.is_file():
            kq = {}
            for dong in p.read_text(encoding='utf-8').splitlines():
                m = re.match(r'^([a-z_]+):\s*(.+?)\s*$', dong)
                if m:
                    kq[m.group(1)] = m.group(2).strip('"\'')
            return kq
    return {}


def gon(s: str) -> str:
    return re.sub(r'\s+', '', s)


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('pdf')
ap.add_argument('--cum', action='append', default=[], help='cụm bắt buộc phải có, lặp lại được')
ap.add_argument('--nhan-dien', help='đường dẫn nhan-dien.md nếu không ở chỗ mặc định')
ap.add_argument('--khong-letterhead', action='store_true', help='bỏ qua kiểm email/MST (tài liệu không có letterhead)')
A = ap.parse_args()

nd = doc_nhan_dien(A.nhan_dien)
r = PdfReader(A.pdf)
trang = [p.extract_text() or '' for p in r.pages]
t = ''.join(trang)
g = gon(t)
g_hoa = g.upper()
loi = []
canh_bao = []

print(f'PDF: {A.pdf}\n   {len(r.pages)} trang')

# 1. Gạch dài: cấm ở mọi vị trí
if '\u2014' in t or '\u2013' in t:
    loi.append('còn gạch dài (em/en dash) trong tài liệu; chỉ dùng "-"')

# 2. Letterhead khớp nhan-dien.md
# Tầng nội bộ (có Quốc hiệu) dùng letterhead gọn: tên công ty + MST + địa chỉ, không có email/hotline.
# Tầng đối ngoại (banner) mới bắt buộc có email.
tang_noi_bo = 'CỘNGHÒAXÃHỘI' in g_hoa
if nd and not A.khong_letterhead:
    email = nd.get('email', '')
    if email and not tang_noi_bo and gon(email) not in g:
        loi.append(f'letterhead thiếu email {email} (tầng đối ngoại bắt buộc có)')
    mst = nd.get('ma_so_thue', '')
    if mst and gon(mst) not in g:
        loi.append(f'không thấy mã số thuế {mst} trong tài liệu')
    ten = nd.get('ten_cong_ty', '')
    if ten and gon(ten).upper() not in g_hoa:
        loi.append(f'không thấy tên công ty "{ten}" (kiểm chính tả, in hoa)')
elif not nd:
    canh_bao.append('không có nhan-dien.md nên bỏ qua kiểm email/MST/tên công ty')

# 3. Khối ký phải cùng trang với nội dung cuối
cuoi = gon(trang[-1])
cuoi_hoa = cuoi.upper()
co_khoi_ky = (
    (cuoi.count('Ký,') + cuoi.count('Signature')) >= 2
    or ('BÊNA' in cuoi_hoa and 'BÊNB' in cuoi_hoa)
    or ('ĐẠIDIỆN' in cuoi_hoa and 'Ký,' in cuoi)
)
if co_khoi_ky:
    chu = len(re.sub(r'[^\wÀ-ỹ]', '', cuoi))
    if chu < 220:
        loi.append(f'khối ký gần như đứng riêng một trang (trang cuối chỉ {chu} ký tự); rút nội dung để kéo lên cùng trang')
else:
    loi.append('không tìm thấy khối ký ở trang cuối (cần "(Ký, ..." hoặc "ĐẠI DIỆN ...")')

# 4. Số trang khai trong văn bản
m = re.search(r'gồm(\d{1,2})trang', g)
if m and int(m.group(1)) != len(r.pages):
    loi.append(f'văn bản ghi "gồm {m.group(1)} trang" nhưng PDF có {len(r.pages)} trang')

# 5. Cụm bắt buộc
for c in A.cum:
    if gon(c) not in g:
        loi.append(f'thiếu cụm bắt buộc: {c}')

for x in canh_bao:
    print('   (!)', x)
if loi:
    print('\nCHƯA ĐẠT:')
    for x in loi:
        print('   -', x)
    sys.exit(1)
print('\nĐạt hết các luật kiểm được tự động.')
print('   Chưa kiểm hình thức: render ảnh (qlmanage / pdftoppm) rồi soi chỗ ngắt trang và khối ký.')
