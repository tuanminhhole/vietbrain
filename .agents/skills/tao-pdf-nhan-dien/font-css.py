#!/usr/bin/env python3
"""In khối CSS @font-face nhúng base64 cho font trong assets/fonts/ để dán vào <style> của HTML.

    python3 font-css.py > /tmp/font.css
    python3 font-css.py --fonts /duong/dan/khac

Vì sao nhúng base64: Chrome headless gặp <link> tới fonts.googleapis.com có thể treo vô hạn
và để lại hàng trăm tiến trình; nhúng thẳng vào HTML thì render ổn định, không cần mạng.
Tên tệp phải theo dạng <ten>-<weight>-<normal|italic>-<latin|vietnamese>.woff2
(đúng cách đặt tên của gói @fontsource).
"""
import argparse
import base64
import pathlib
import re
import sys

UNICODE_RANGE = {
    'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+2074, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD',
    'vietnamese': 'U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB',
}

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--fonts', default=str(pathlib.Path(__file__).resolve().parent / 'assets' / 'fonts'))
A = ap.parse_args()

thu_muc = pathlib.Path(A.fonts)
tep = sorted(thu_muc.glob('*.woff2'))
if not tep:
    sys.exit(f'Không thấy .woff2 trong {thu_muc}. Tải font từ Google Fonts hoặc gói @fontsource rồi đặt vào đó.')

for f in tep:
    m = re.fullmatch(r'([a-z0-9]+)-(\d{3})-(normal|italic)-(latin|vietnamese)\.woff2', f.name)
    if not m:
        print(f'/* bỏ qua {f.name}: tên không đúng dạng */', file=sys.stderr)
        continue
    ten, weight, style, subset = m.groups()
    b64 = base64.b64encode(f.read_bytes()).decode()
    print(f"""@font-face {{
  font-family: '{ten.capitalize()}';
  font-style: {style};
  font-weight: {weight};
  font-display: block;
  src: url(data:font/woff2;base64,{b64}) format('woff2');
  unicode-range: {UNICODE_RANGE[subset]};
}}""")
