#!/usr/bin/env python3
"""Sinh VietQR động (có sẵn số tiền + nội dung chuyển khoản).

    python3 vietqr.py --so-tien 8600000 --noi-dung "TT HD 01-2026" --ra /tmp/qr.png
    python3 vietqr.py --bin 970436 --tk 0123456789 --so-tien 500000 --ra qr.png

Mã BIN và số tài khoản lấy theo thứ tự: tham số dòng lệnh > file nhan-dien.md
(khoá ngan_hang_bin, so_tai_khoan). Không có cả hai thì báo lỗi, không đoán.

Payload theo chuẩn EMVCo / VietQR: TLV lồng nhau, CRC16-CCITT (poly 0x1021, init 0xFFFF).
Đổi số tài khoản thì phải sinh lại VÀ quét thử bằng app ngân hàng thật trước khi gửi.
Cần: pip install qrcode pillow
"""
import argparse
import pathlib
import re
import sys

SERVICE = 'QRIBFTTA'   # chuyển tới số tài khoản (QRIBFTTC là tới số thẻ)
HERE = pathlib.Path(__file__).resolve().parent


def doc_nhan_dien(duong_dan=None):
    """Đọc các dòng `khoa: giá trị` trong nhan-dien.md. Trả dict rỗng nếu không có file."""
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


def tlv(tag, val):
    return f'{tag}{len(val):02d}{val}'


def crc16(s: str) -> str:
    crc = 0xFFFF
    for b in s.encode('utf-8'):
        crc ^= b << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return f'{crc:04X}'


def payload(bin_nh, tk, so_tien=None, noi_dung=None):
    # 38 = Merchant Account Information (VietQR)
    mai = tlv('00', 'A000000727') + tlv('01', tlv('00', bin_nh) + tlv('01', tk)) + tlv('02', SERVICE)
    s = (tlv('00', '01')
         + tlv('01', '12' if so_tien else '11')      # 12 = động (một lần), 11 = tĩnh
         + tlv('38', mai)
         + tlv('53', '704')                          # VND
         + (tlv('54', str(int(so_tien))) if so_tien else '')
         + tlv('58', 'VN'))
    if noi_dung:
        s += tlv('62', tlv('08', noi_dung))
    s += '6304'
    return s + crc16(s)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--so-tien', type=int, help='số tiền VND, bỏ trống thì ra QR tĩnh')
    ap.add_argument('--noi-dung', help='nội dung chuyển khoản, không dấu, ngắn')
    ap.add_argument('--ra', required=True, help='đường dẫn PNG đầu ra')
    ap.add_argument('--bin', help='mã BIN ngân hàng 6 số (mặc định đọc nhan-dien.md)')
    ap.add_argument('--tk', help='số tài khoản (mặc định đọc nhan-dien.md)')
    ap.add_argument('--nhan-dien', help='đường dẫn nhan-dien.md nếu không ở chỗ mặc định')
    A = ap.parse_args()

    nd = doc_nhan_dien(A.nhan_dien)
    bin_nh = A.bin or nd.get('ngan_hang_bin')
    tk = A.tk or nd.get('so_tai_khoan')
    if not bin_nh or not tk:
        sys.exit('Thiếu mã BIN hoặc số tài khoản: truyền --bin/--tk hoặc điền nhan-dien.md (chép từ nhan-dien.example.md).')
    if not re.fullmatch(r'\d{6}', bin_nh):
        sys.exit(f'Mã BIN phải là 6 chữ số, đang là: {bin_nh}')
    if not re.fullmatch(r'[A-Za-z0-9]{4,25}', tk):
        sys.exit(f'Số tài khoản không hợp lệ: {tk}')
    if A.noi_dung and not re.fullmatch(r'[A-Za-z0-9 .\-/]{1,50}', A.noi_dung):
        sys.exit('Nội dung chuyển khoản chỉ nên gồm chữ không dấu, số, khoảng trắng, dấu . - / và tối đa 50 ký tự.')

    p = payload(bin_nh, tk, A.so_tien, A.noi_dung)
    print('payload:', p)
    try:
        import qrcode
    except ImportError:
        sys.exit('Thiếu thư viện: pip install qrcode pillow')
    img = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=2)
    img.add_data(p)
    img.make(fit=True)
    out = pathlib.Path(A.ra)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.make_image(fill_color='black', back_color='white').save(out)
    print('đã ghi:', out, out.stat().st_size, 'bytes')
