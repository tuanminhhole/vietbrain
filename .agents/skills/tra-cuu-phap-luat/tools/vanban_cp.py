"""Đọc danh sách và tìm kiếm văn bản trên vanban.chinhphu.vn (trang ASP.NET, cần gửi lại __VIEWSTATE)."""
import html, re, urllib.parse, urllib.request, http.cookiejar

URL = "https://vanban.chinhphu.vn/he-thong-van-ban"
UA = {"User-Agent": "Mozilla/5.0"}
_cj = http.cookiejar.CookieJar()
_op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(_cj))

def _get(url, data=None):
    req = urllib.request.Request(url, data=data, headers=UA)
    with _op.open(req, timeout=60) as r:
        return r.read().decode("utf-8", "ignore")

def _an(s):
    return dict(re.findall(r'<input type="hidden" name="([^"]+)" id="[^"]*" value="([^"]*)"', s))

def doc_dong(s):
    """Trả về list dict: so, ngay, trich_yeu, pdf, trang."""
    ra = []
    for m in re.finditer(r"<tr>\s*<td>(.*?)</tr>", s, re.S):
        k = m.group(1)
        so = re.search(r'<span class="code">(.*?)</span>', k, re.S)
        if not so:
            continue
        ngay = re.search(r'<span class="issued-date">(.*?)</span>', k)
        ty = re.search(r'<span class="substract">(.*?)</span>', k, re.S)
        pdf = re.findall(r'class="bl-doc-file"><a href="([^"]+)"', k)
        trang = re.search(r"href='(/\?pageid=27160&docid=\d+)'", k)
        ra.append({
            "so": re.sub(r"\s+", "", html.unescape(so.group(1))),
            "ngay": ngay.group(1).strip() if ngay else "",
            "trich_yeu": re.sub(r"\s+", " ", html.unescape(ty.group(1))).strip() if ty else "",
            "pdf": [html.unescape(p) for p in pdf],
            "trang": "https://vanban.chinhphu.vn" + trang.group(1) if trang else "",
        })
    return ra

def moi_nhat():
    return doc_dong(_get(URL))

def tim(tu_khoa):
    s = _get(URL)
    f = _an(s)
    f.update({"ctrl_191017_163$txtSearchKeyword": tu_khoa, "ctrl_191017_163$btnSearch": "Tìm kiếm",
              "ctrl_191017_163$hidIsSearch": "1"})
    for sel in ("drdDocCategory", "drdDocOrg", "drdDocYear"):
        f.setdefault("ctrl_191017_163$" + sel, "0")
    f.setdefault("ctrl_191017_163$drdRecordPerPage", "50")
    return doc_dong(_get(URL, urllib.parse.urlencode(f).encode()))
