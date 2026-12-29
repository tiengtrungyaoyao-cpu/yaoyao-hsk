"""Vẽ biểu tượng Fluent Emoji (MIT) thành ảnh minh họa từ. Dữ liệu: /tmp/fe/package/icons.json (npm pack @iconify-json/fluent-emoji)."""
import json, io, functools
NEN = ['#eaf4fb', '#fdf3dc', '#eef7ea', '#fbecec', '#f1edfa', '#e8f5f3', '#fff0e2', '#f3f0e6']
@functools.lru_cache(None)
def kho(): return json.load(open('/tmp/fe/package/icons.json'))
def ve(tens, nen='#fdf3dc', w=900, h=640):
    """tens: 'rainbow' hoặc 'a+b' (hai biểu tượng cạnh nhau) → ảnh PIL"""
    from PIL import Image
    from playwright.sync_api import sync_playwright
    d = kho(); W, H = d.get('width', 32), d.get('height', 32); ts = tens.split('+')
    for t in ts:
        if t not in d['icons'] and t not in d.get('aliases', {}): raise SystemExit(f'không có biểu tượng {t}')
    def ic(t): t = d.get('aliases', {}).get(t, {}).get('parent', t); x = d['icons'][t]; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x.get("width", W)} {x.get("height", H)}" style="height:{74 if len(ts) == 1 else 56}%">{x["body"]}</svg>'
    html = f'<body style="margin:0"><div style="width:{w}px;height:{h}px;background:{nen};display:flex;align-items:center;justify-content:center;gap:28px">' + ''.join(map(ic, ts)) + '</div>'
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': w, 'height': h}); pg.set_content(html); r = pg.screenshot(); b.close()
    return Image.open(io.BytesIO(r)).convert('RGB')
