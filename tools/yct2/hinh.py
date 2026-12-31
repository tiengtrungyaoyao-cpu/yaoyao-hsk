"""Ảnh cho bài YCT 2. Hai kiểu: ('10', x1, y1, x2, y2) = cắt từ trang sách; chuỗi = ghép biểu tượng Fluent Emoji (MIT):
 'pencil' · 'a + b' (cạnh nhau) · 'chair ; cat-face@50,20,60' (đè lên, @tâm x,y,cỡ theo %) · chữ: 't:?@80,20,30'; 'nv:truc' = nhân vật chibi của cô.
 Ảnh ghi trong chibi_anh.json được ưu tiên hơn spec trong baiN.py (cô yêu cầu 31/12/2026: ảnh có người dùng nét chibi của cô)."""
import base64, json, os, re
from PIL import Image
ICON = None
CANH = 'cam-on hoc-chung lop-hoc di doc hoi kia hoc-doi day ban-than'.split()  # tranh cảnh hình chữ nhật
def tam(TL):
    global ICON
    if ICON is None:
        ICON = json.load(open((TL + '/fe/package/icons.json') if os.path.exists(TL + '/fe/package/icons.json') else '/tmp/fe/package/icons.json'))
        ICON['icons'].update({  # vài hình bộ biểu tượng không có, tự vẽ
         'x-table': {'body': '<rect x="2" y="13" width="28" height="4" rx="1.6" fill="#b9713c"/><rect x="2" y="13" width="28" height="1.6" rx=".8" fill="#dd9a5f"/><path d="M5 17h3l-1 12H5zM24 17h3v12h-2z" fill="#8f5228"/>'},
         'x-money': {'body': '<rect x="2" y="9" width="28" height="15" rx="1.8" fill="#e0616b"/><rect x="4" y="11" width="24" height="11" rx="1" fill="none" stroke="#fbd6cf" stroke-width=".8"/><circle cx="16" cy="16.5" r="4.2" fill="#fbd6cf"/><text x="16" y="18.9" font-size="6.6" font-weight="700" text-anchor="middle" fill="#b73844" font-family="sans-serif">¥</text>'}})
    return ICON
def html(spec, TL):
    I = tam(TL); o = []; n = [0]
    def mot(x, cx, cy, s):
        fl = x.startswith('<'); x = x.lstrip('<')
        if x.startswith('t:'): return f'<div style="position:absolute;left:{cx}%;top:{cy}%;transform:translate(-50%,-50%);white-space:nowrap;font:700 {s*4.8}px YK,sans-serif;color:#c8345c">{x[2:]}</div>'
        if x.startswith('tien:'):
            v = x[5:]; m = {'1': '#c9a227', '2': '#5a9e4b', '5': '#8a63b8', '10': '#3f7fbf', '20': '#c07a3a', '50': '#3a9d78', '100': '#d8505a'}[v]
            return f'<svg style="position:absolute;left:{cx-s/2}%;top:{cy-s/2}%;width:{s}%;height:{s}%" viewBox="0 0 32 32"><rect x="1" y="7" width="30" height="18" rx="2" fill="{m}"/><rect x="2.6" y="8.6" width="26.8" height="14.8" rx="1.2" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width=".7"/><circle cx="16" cy="16" r="6.4" fill="#fff"/><text x="16" y="19" font-size="{8 if len(v)<3 else 6.4}" font-weight="800" text-anchor="middle" fill="{m}" font-family="sans-serif">{v}</text><text x="5.4" y="14" font-size="4.6" font-weight="700" fill="#fff" font-family="sans-serif">¥</text></svg>'
        if x.startswith('nv:'):  # nhân vật chibi của cô (tools/yct2/chibi)
            f = os.path.dirname(os.path.abspath(__file__)) + f'/chibi/{x[3:]}.webp'; w, h = Image.open(f).size; r = max(w, h); w, h = s * w / r, s * h / r
            t = 'border-radius:7%;' if x[3:] in CANH else ''
            return f'<img src="data:image/webp;base64,{base64.b64encode(open(f, "rb").read()).decode()}" style="position:absolute;left:{cx-w/2}%;top:{cy-h/2}%;width:{w}%;height:{h}%;{t}{"transform:scaleX(-1)" if fl else ""}">'
        k = I['icons'][x] if x in I['icons'] else I['icons'][I['aliases'][x]['parent']]; n[0] += 1; b = re.sub(r'(id="|#)([\w-]+)', lambda m: f'{m[1]}u{n[0]}{m[2]}' if m[1] == 'id="' or re.search(r'url\($|href="$', k['body'][:m.start()][-6:]) else m[0], k['body'])
        v = k.get('width', I.get('width', 32)); h = k.get('height', I.get('height', 32))
        return f'<svg style="position:absolute;left:{cx-s/2}%;top:{cy-s/2}%;width:{s}%;height:{s}%{";transform:scaleX(-1)" if fl else ""}" viewBox="0 0 {v} {h}">{b}</svg>'
    ps = [p.strip() for p in spec.split(';')]
    for j, p in enumerate(ps):
        it = [q.strip() for q in p.split(' + ')]
        if len(it) > 1:
            s = 96 / len(it) if len(it) > 2 else 56
            for i, x in enumerate(it): o.append(mot(x, (i + .5) * 100 / len(it), 50, s))
        else:
            m = re.match(r'(.+?)@([\d.]+),([\d.]+),([\d.]+)$', p); o.append(mot(m[1], *map(float, m.groups()[1:])) if m else mot(p, 50, 50, 88))
    return ''.join(o)
def cat_sach(a, TL):
    g, x1, y1, x2, y2 = a[:5]; k = int((x1 + x2) / 2 // 644); f = lambda x, y: ((x - 644 * k - 3.4) / 637, (y - 3.4) / 901)
    im = Image.open(f'{TL}/sach200/p-{int(g) + k:02d}.jpg').convert('RGB'); W, H = im.size; p, q = f(x1, y1), f(x2, y2)
    im = im.crop((int(p[0] * W), int(p[1] * H), int(q[0] * W), int(q[1] * H)))
    im.thumbnail((900, 900)); return im
def ve(ds, TL, out):
    """ds: {tên: spec}; bỏ qua ảnh đã có cùng spec"""
    os.makedirs(out, exist_ok=True); so = os.path.dirname(os.path.abspath(__file__)) + ('/../yct1b' if '/yct-1/' in out else '') + '/anh.json'; cu = json.load(open(so)) if os.path.exists(so) else {}
    f = os.path.dirname(os.path.abspath(__file__)) + '/chibi_anh.json'; doi = json.load(open(f))['1' if '/yct-1/' in out else '2']; ds = {k: doi.get(k, v) for k, v in ds.items()}  # ảnh có người → nhân vật chibi của cô
    can = {k: v for k, v in ds.items() if cu.get(k) != json.loads(json.dumps(v)) or not os.path.exists(f'{out}{k}.webp')}
    em = {k: v for k, v in can.items() if isinstance(v, str)}
    G = os.path.dirname(os.path.abspath(__file__)) + '/../../'
    for k, v in can.items():
        if isinstance(v, (tuple, list)) and v[0] == 'tep': im = Image.open(G + v[1]); im.thumbnail((640, 640)); im.save(f'{out}{k}.webp', quality=86)  # ('tep', đường dẫn trong repo)
        elif not isinstance(v, str): cat_sach(v, TL).save(f'{out}{k}.webp', quality=82)
    if em:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(viewport={'width': 480, 'height': 480})
            for k, v in em.items():
                pg.set_content(f'<body style="margin:0;background:transparent"><div style="position:relative;width:480px;height:480px">{html(v, TL)}</div>', wait_until='load'); pg.screenshot(path='/tmp/_e.png', omit_background=True)
                Image.open('/tmp/_e.png').save(f'{out}{k}.webp', quality=86)
            b.close()
    cu.update(ds); json.dump(cu, open(so, 'w'), ensure_ascii=False, indent=0)
    return len(can)
