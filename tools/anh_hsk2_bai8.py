"""Ảnh thêm cho HSK 2 Bài 8 (28/12/2026): phương hướng (mượn tranh mèo – hộp web 瑶瑶书院 Bài 5 + la bàn tự vẽ), áp phích các loại phim và ảnh con số tự thiết kế.
Cô gửi ảnh thật thì lưu tools/anh-mo-rong/phim/<tên>.* hoặc tools/anh-mo-rong/con-so/<8|6|9|4>.* rồi chạy lại script này + dung_slides + bai_noi."""
import glob, os, shutil
from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; O = R + 'content/hsk-2/media/8/'; BY = R + '../yaoyao-shuyuan/content/boya-1/media/'
for k in 'shang xia qian hou li wai zuo you pang zhong dui'.split(): shutil.copy(BY + f'5/pv-{k}.webp', O)
for k in ('lantern-row', 'peach', 'thoi-vang', 'dong-xu'): shutil.copy(BY + f'r3/tet/deco/{k}.webp', O + f'tq-{k}.webp')
PH = {'dongzuo': ('💥', '🥊', '#7a1f12,#e8642c'), 'xiju': ('😂', '🎭', '#f7b733,#fc7f3a'), 'donghua': ('🐰', '🌈', '#59c3e8,#b8f0d0'), 'kehuan': ('🚀', '🪐', '#0b1033,#4b3fa8'),
      'kongbu': ('👻', '🌕', '#0a0a12,#4a2350'), 'wuxia': ('⚔️', '🎋', '#1d4d3e,#c9d6a3'), 'jilu': ('🐼', '🎥', '#3d6b35,#a8c686'), 'dianshiju': ('📺', '🍿', '#8a5a2b,#f1d9a4')}
SO = {'8': ('发', 'thoi-vang'), '6': ('顺', 'dong-xu'), '9': ('久', 'peach'), '4': ('死', None)}
MSZ = ['/tmp/yy-hsk2/fonts/msz/package/files/ma-shan-zheng-latin-400-normal.woff2', '/tmp/yy-hsk2/fonts/msz/package/files/ma-shan-zheng-chinese-simplified-400-normal.woff2']
def that(d, k):
    f = glob.glob(R + f'tools/anh-mo-rong/{d}/{k}.*'); return f[0] if f else None
may = "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='120' height='60'><g fill='none' stroke='%23f6d27a' stroke-opacity='.28' stroke-width='3'><circle cx='60' cy='60' r='54'/><circle cx='60' cy='60' r='38'/><circle cx='60' cy='60' r='22'/><circle cx='0' cy='30' r='54'/><circle cx='0' cy='30' r='38'/><circle cx='0' cy='30' r='22'/><circle cx='120' cy='30' r='54'/><circle cx='120' cy='30' r='38'/><circle cx='120' cy='30' r='22'/></g></svg>\")"
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page()
    def ve(html, w, h, ten):
        open('/tmp/ve8.html', 'w').write('<meta charset=utf8><style>' + ''.join(f"@font-face{{font-family:MS;src:url(file://{f})}}" for f in MSZ[:1]) + '*{box-sizing:border-box}body{margin:0}.may{background-image:' + may + ',radial-gradient(circle at 50% 38%,#d8342a,#8f1410)}.xam{background:linear-gradient(160deg,#55585c,#2f3236)}</style>' + html)
        g.set_viewport_size({'width': w, 'height': h}); g.goto('file:///tmp/ve8.html'); g.wait_for_timeout(250); g.screenshot(path='/tmp/ve8.png', omit_background=True); Image.open('/tmp/ve8.png').save(O + ten, quality=90)
    lo = ''.join(f'<i style="position:absolute;top:{y}px;left:{12 + k * 47}px;width:26px;height:16px;border-radius:4px;background:#fff8"></i>' for y in (9, 575) for k in range(13))
    for k, (e, n, c) in PH.items():
        f = that('phim', k)
        if f: ImageOps.fit(Image.open(f).convert('RGB'), (620, 600)).save(O + f'ph-{k}.webp', quality=88); continue
        ve(f'<div style="position:relative;width:620px;height:600px;overflow:hidden;background:linear-gradient(135deg,{c});font-family:Noto Color Emoji"><b style="position:absolute;inset:0 0 auto;height:34px;background:#111"></b><b style="position:absolute;inset:auto 0 0;height:34px;background:#111"></b>{lo}<span style="position:absolute;right:40px;top:56px;font-size:150px;opacity:.75">{n}</span><span style="position:absolute;left:70px;top:165px;font-size:310px;line-height:1.2;filter:drop-shadow(0 14px 16px #0007)">{e}</span></div>', 620, 600, f'ph-{k}.webp')
    goc = ''.join(f'<i style="position:absolute;{a};width:54px;height:54px;border:5px solid {{v}};border-{x}:0;border-{y}:0"></i>' for a, x, y in (('left:22px;top:22px', 'right', 'bottom'), ('right:22px;top:22px', 'left', 'bottom'), ('left:22px;bottom:22px', 'right', 'top'), ('right:22px;bottom:22px', 'left', 'top')))
    for k, (chu, anh) in SO.items():
        f = that('con-so', k); xau = k == '4'; v = '#c9c4bb' if xau else '#f6d27a'
        nen = 'xam' if xau else 'may'
        tr = f'<img src="file://{f}" style="position:absolute;left:34px;top:34px;width:392px;height:300px;object-fit:cover;border-radius:10px;border:5px solid {v}">' if f else ''
        so = f'<div style="position:absolute;left:0;right:0;top:{330 if f else 30}px;text-align:center;font:400 {210 if f else 400}px/1 MS0,MS1;color:transparent;background:linear-gradient(180deg,{"#fff,#9a9a9a" if xau else "#fff3c4,#f0b73a 55%,#c67f14"});-webkit-background-clip:text;filter:drop-shadow(0 6px 5px #0008)">{k}</div>'
        hh = f'<img src="file://{O}tq-{anh}.webp" style="position:absolute;left:44px;bottom:44px;height:96px">' if anh and not f else ''
        ve(f'<div class="{nen}" style="position:relative;width:460px;height:560px;border-radius:26px;overflow:hidden"><i style="position:absolute;inset:12px;border:3px solid {v};border-radius:18px"></i>{goc.replace("{v}", v)}{tr}{so}{hh}<div style="position:absolute;right:42px;bottom:42px;width:108px;height:108px;border-radius:{"12px" if xau else "50%"};background:{v};color:{"#33363a" if xau else "#a01810"};font:400 78px/104px MS1;text-align:center">{chu}</div></div>', 460, 560, f'so-{k}.webp')
    ve('<svg width="400" height="300" viewBox="0 0 400 300" style="background:#dcebe6"><circle cx="200" cy="150" r="96" fill="#fff9ec" stroke="#b8862a" stroke-width="8"/><path d="M200 70 L218 150 L200 230 L182 150Z" fill="#d9c08a"/><path d="M200 70 L218 150 L182 150Z" fill="#b02a22"/><path d="M120 150 L200 136 L280 150 L200 164Z" fill="#8a5a2b" opacity=".55"/><circle cx="200" cy="150" r="9" fill="#33230f"/><g font-family="MS1" font-size="46" text-anchor="middle" fill="#33230f"><text x="200" y="42" fill="#b02a22">北</text><text x="200" y="292">南</text><text x="336" y="166">东</text><text x="64" y="166">西</text></g></svg>', 400, 300, 'pv-labàn.webp'.replace('à', 'a'))
    b.close()
