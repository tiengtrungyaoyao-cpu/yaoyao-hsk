"""Hình cho game khu YCT (g/yct/*.webp).
  python3 tools/yct_game_anh.py tam <thư mục có fe/package/icons.json>   → hình tạm + đồ, con vật (biểu tượng Fluent, MIT); không đè hình thật
  python3 tools/yct_game_anh.py cat <thư mục ảnh cô gửi: 1.png … 14.png> → tự tách từng hình trong ảnh, lưu đúng tên, đè hình tạm
Danh sách ảnh cô gửi (30/12/2026) = SHEET, thứ tự trái → phải, trên → dưới. Hình thật ghi vào g/yct/that.json để 'tam' không đè lại."""
import glob, json, os, sys
from collections import deque
from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = R + '/g/yct/'; TJ = R + '/tools/yct_game_that.json'
THAT = json.load(open(TJ)) if os.path.exists(TJ) else []
thu = lambda t: [t + '-1', t + '-2', t + '-3', t + '-ngu']
SHEET = {1: ['trung-1', 'trung-2', 'long-dong', 'long-mo', 'bua', 'dao-bi-mat'], 2: thu('meo'), 3: thu('cho'), 4: thu('tho'), 5: thu('ga'), 6: ['rong-1', 'rong-2', 'rong-3'],
         7: [f'dao-1-{i}' for i in range(1, 7)], 8: [f'dao-1-{i}' for i in range(7, 13)], 9: [f'dao-2-{i}' for i in range(1, 7)], 10: [f'dao-2-{i}' for i in range(7, 13)],
         11: ['nen-1'], 12: ['nen-2'], 13: ['nen-nha'],
         14: ['@1:mr-waigong', '@1:mr-waipo', '@1:mr-shushu', '@1:mr-ayi', '@1:mr-dongwuyuan', '@1:mr-tushuguan', '@1:mr-dianyingyuan', '@2:mr-siji', '@2:mr-xiangpi']}
def noi(x): return (O + x if x[0] != '@' else f'{R}/content/yct-{x[1]}/media/img/{x[3:]}') + '.webp'
def xoa_nen(im):
    """nền trắng/đồng màu nối với mép ảnh → trong suốt (giữ màu trắng nằm trong hình)"""
    im = im.convert('RGBA')
    if im.getextrema()[3][0] < 200: return im
    import numpy as np
    a = np.array(im).astype(int); n = a[[0, 0, -1, -1], [0, -1, 0, -1], :3].mean(0); gan = (abs(a[..., :3] - n).max(-1) < 22)
    from PIL import ImageDraw
    m = Image.fromarray((gan * 255).astype('uint8')); m2 = Image.new('L', (m.width + 2, m.height + 2), 255); m2.paste(m, (1, 1)); ImageDraw.floodfill(m2, (0, 0), 128)
    al = Image.fromarray(((np.array(m2)[1:-1, 1:-1] != 128) * 255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)); im.putalpha(al); return im
def tach(im, n):
    """tách n hình rời nhau: gom các mảng liền nhau, mảng nhỏ nhập vào mảng gần nhất"""
    import numpy as np
    k = max(im.size) / 260; s = im.getchannel('A').resize((int(im.width / k), int(im.height / k))); a = np.array(s) > 40; L = np.zeros(a.shape, int); B = []
    for y, x in zip(*np.nonzero(a)):
        if L[y, x]: continue
        c = len(B) + 1; q = deque([(y, x)]); L[y, x] = c; b = [x, y, x, y, 0]
        while q:
            v, u = q.popleft(); b = [min(b[0], u), min(b[1], v), max(b[2], u), max(b[3], v), b[4] + 1]
            for dv in (-1, 0, 1):
                for du in (-1, 0, 1):
                    p, t = v + dv, u + du
                    if 0 <= p < a.shape[0] and 0 <= t < a.shape[1] and a[p, t] and not L[p, t]: L[p, t] = c; q.append((p, t))
        B.append(b + [{c}])
    B = [b for b in B if b[4] > 6]
    while len(B) > n:
        B.sort(key=lambda b: b[4]); b = B.pop(0); kc = lambda o: max(o[0] - b[2], b[0] - o[2], 0) + max(o[1] - b[3], b[1] - o[3], 0); o = min(B, key=kc)
        o[:] = [min(o[0], b[0]), min(o[1], b[1]), max(o[2], b[2]), max(o[3], b[3]), o[4] + b[4], o[5] | b[5]]
    if len(B) < n: raise SystemExit(f'Chỉ tách được {len(B)}/{n} hình: các hình dính nhau, cần cắt tay')
    cao = sorted(b[3] - b[1] for b in B)[n // 2]; B.sort(key=lambda b: (b[1] + b[3]) / 2); H = [[B[0]]]
    for b in B[1:]: (H[-1].append(b) if (b[1] + b[3]) / 2 - sum((c[1] + c[3]) / 2 for c in H[-1]) / len(H[-1]) < cao * .55 else H.append([b]))
    r = []
    for b in (b for h in H for b in sorted(h, key=lambda b: b[0])):
        m = Image.fromarray((np.isin(L, list(b[5])) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).resize(im.size); c = im.copy()
        from PIL import ImageChops
        c.putalpha(ImageChops.multiply(im.getchannel('A'), m)); r.append(c.crop(c.getchannel('A').getbbox()))
    return r
def luu(im, x, to=640):
    im.thumbnail((to, to)); os.makedirs(os.path.dirname(noi(x)), exist_ok=True); im.save(noi(x), quality=88)
def cat(d):
    for f in sorted(glob.glob(d + '/*')):
        t = os.path.splitext(os.path.basename(f))[0]
        if not t.isdigit() or int(t) not in SHEET: continue
        T = SHEET[int(t)]; im = Image.open(f)
        if len(T) == 1: luu(im.convert('RGB'), T[0], 1800)
        else:
            for x, p in zip(T, tach(xoa_nen(im), len(T))):
                if x.startswith('long-'):  # khoảng trống giữa các song lồng cũng trong suốt
                    import numpy as np
                    a = np.array(p); a[(a[..., :3].min(-1) > 236), 3] = 0; p = Image.fromarray(a)
                luu(p, x)
        THAT.extend(x for x in T if x not in THAT); print(t, T)
    json.dump(THAT, open(TJ, 'w'), ensure_ascii=False)
E_ = {'trung-1': 'egg', 'trung-2': 'hatching-chick', 'bua': 'scroll', 'dao-bi-mat': 'desert-island@50,60,90 ; cloud@28,30,44 ; cloud@74,36,40',
      'rong-1': 'dragon-face@50,60,60', 'rong-2': 'dragon-face', 'rong-3': 'dragon', 'the': 'joker', 'phep': 'magic-wand', 'goi': 'microphone',
      'an-meo': 'fish', 'an-cho': 'bone', 'an-tho': 'carrot', 'an-ga': 'ear-of-corn',
      'do-crown': 'crown', 'do-top-hat': 'top-hat', 'do-ribbon': 'ribbon', 'do-cap': 'graduation-cap', 'do-party': 'x-mu', 'do-plant': 'potted-plant', 'do-teddy': 'teddy-bear', 'do-kite': 'kite', 'do-lantern': 'red-paper-lantern', 'do-ball': 'soccer-ball', 'do-rainbow': 'rainbow'}
for t, (a, b) in {'meo': ('cat-face', 'cat'), 'cho': ('dog-face', 'dog'), 'tho': ('rabbit-face', 'rabbit'), 'ga': ('front-facing-baby-chick', 'chicken')}.items():
    E_.update({t + '-1': a + '@50,62,62', t + '-2': a, t + '-3': b, t + '-ngu': a + '@46,60,72 ; zzz@82,20,32'})
for x in ['baby-chick:chick', 'hedgehog', 'koala', 'monkey', 'bear', 'giraffe', 'ewe', 'chipmunk', 'owl', 'pig', 'cow', 'deer', 'duck', 'frog', 'turtle', 'tropical-fish', 'butterfly', 'panda', 'penguin', 'elephant', 'horse', 'parrot', 'dolphin', 'honeybee:bee']:
    a, _, b = x.partition(':'); E_['cuu-' + (b or a)] = a
DAO = {1: ['waving-hand', 'name-badge', 'globe-showing-asia-australia', 'house-with-garden', 'birthday-cake', 'giraffe', 'dog', 'convenience-store', 'spiral-calendar', 'alarm-clock', 'steaming-bowl', 'castle'],
       2: ['school', 'sun-with-face', 'backpack', 'rainbow', 'cooking', 'bubble-tea', 'sun-behind-rain-cloud', 'playground-slide', 'artist-palette', 'hospital', 'japanese-castle', 'castle']}
def tam(TL):
    sys.path.insert(0, R + '/tools/yct2'); import hinh
    from playwright.sync_api import sync_playwright
    I = hinh.tam(TL); I['icons']['x-dao'] = {'body': '<ellipse cx="16" cy="25" rx="15" ry="5.4" fill="#e9cf93"/><path d="M2 22c2-7 9-9 14-9s12 2 14 9c-3 4-25 4-28 0z" fill="#7cc36a"/><path d="M4 21c4-5 8-6 12-6s6 1 8 3c-7-1-14 0-20 3z" fill="#9ad983"/>'}
    song = ''.join(f'<rect x="{x}" y="8" width="1.8" height="19" rx=".9" fill="#b9893a"/>' for x in (5, 10, 15, 20, 25))
    I['icons']['x-long'] = {'body': f'<path d="M4 9C5 2 27 2 28 9z" fill="#d9a94e"/>{song}<rect x="3" y="26" width="26" height="3.6" rx="1.6" fill="#8f5f22"/><rect x="3" y="7.4" width="26" height="2.4" rx="1.2" fill="#8f5f22"/><circle cx="16" cy="2.6" r="1.7" fill="none" stroke="#8f5f22"/>'}
    I['icons']['x-longmo'] = {'body': '<path d="M4 9C5 2 27 2 28 9z" fill="#d9a94e"/><rect x="5" y="8" width="1.8" height="19" rx=".9" fill="#b9893a"/><rect x="25" y="8" width="1.8" height="19" rx=".9" fill="#b9893a"/><rect x="3" y="26" width="26" height="3.6" rx="1.6" fill="#8f5f22"/><rect x="3" y="7.4" width="26" height="2.4" rx="1.2" fill="#8f5f22"/><circle cx="16" cy="2.6" r="1.7" fill="none" stroke="#8f5f22"/>'}
    I['icons']['x-mu'] = {'body': '<path d="M16 4 26 27c-6 3-14 3-20 0z" fill="#ff7fa5"/><path d="M12.4 12.4l8.6 4.2 1.7 4-12.4-3.4zM8 22.6l15 2.8.9 2.1c-5 1.6-11 1.6-16-.2z" fill="#ffd84d"/><circle cx="16" cy="4.6" r="3" fill="#5bbde4"/>'}
    ds = {**E_, 'long-dong': 'x-long', 'long-mo': 'x-longmo', **{f'dao-{c}-{i + 1}': f'x-dao@50,58,100 ; {e}@50,38,50' for c in DAO for i, e in enumerate(DAO[c])}}
    co = lambda e: e in I['icons'] or e in I.get('aliases', {})
    thieu = [(k, p) for k, v in ds.items() for p in [q.split('@')[0].strip() for q in v.split(';')] if not co(p)]; assert not thieu, thieu
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 480, 'height': 480})
        for k, v in ds.items():
            if k in THAT: continue
            pg.set_content(f'<body style="margin:0;background:transparent"><div style="position:relative;width:480px;height:480px">{hinh.html(v, TL)}</div>'); pg.screenshot(path='/tmp/_g.png', omit_background=True)
            im = Image.open('/tmp/_g.png'); bb = im.getchannel('A').getbbox(); im = im.crop(bb); im.thumbnail((360, 360)); im.save(noi(k), quality=86)
        b.close()
if __name__ == '__main__': {'tam': tam, 'cat': cat}[sys.argv[1]](sys.argv[2])
