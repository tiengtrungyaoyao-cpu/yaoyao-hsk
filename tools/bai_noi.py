#!/usr/bin/env python3
"""Bài nói mẫu: gắn FILE NGHE ở đầu trang, chữ Hán ẨN lúc đầu (cô chốt 22/12/2026, mọi bài).
Chạy SAU khi dựng slide:  python3 tools/bai_noi.py hsk-2 8     (một bài)   ·   python3 tools/bai_noi.py all   (mọi bài)
- Bài có trong tools/bai_noi_du_lieu.py: dựng lại các slide bài nói từ dữ liệu đó (đoạn văn). Bài khác: giữ slide bai_noi đã dựng.
- Slide 1: nút "Nghe cả bài" + "Nghe phần 1"; slide sau: "Nghe phần N". Nút Hiện/Ẩn chữ Hán; bấm slide (→) một lần cũng hiện chữ.
- Âm: media/<bài>/bn-<mã>.mp3 (giọng Matcha của tools/skills_audio.py, đọc từng câu, kiểm ASR paraformer rồi ghép). Tên theo mã nội dung nên sửa lời là tự đọc lại.
- Bài có NHOM + CAU_HOI + CHU_DE trong bai_noi_du_lieu.py: kiểu mới (cô chốt 23–24/12/2026): slide 1 = Nghe cả bài + 5 câu hỏi hiện sẵn → mỗi phần một slide chữ to → nghĩa; tiêu đề ghi chủ đề.
Cần mô hình đọc + nhận dạng trong /tmp/tts (xem đầu skills_audio.py, kiem_am.py)."""
import copy, hashlib, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT_ = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from bai_noi_du_lieu import NOI, CAU_HOI, NHOM, CHU_DE

if len(sys.argv) == 2 and sys.argv[1] == 'all':
    for b in ('hsk-1', 'hsk-2', 'hsk-3'):
        for n in [str(i) for i in range(1, 19)] + [f'x{i}' for i in range(1, 7)]:
            if os.path.exists(f'{ROOT_}/content/{b}/slides-{n}.json'): subprocess.run([sys.executable, __file__, b, n], check=True)
    sys.exit()
BOOK, K = sys.argv[1:3]; HY = (BOOK, K) in NHOM
CD = f'{ROOT_}/content/{BOOK}/'; PATH = CD + f'slides-{K}.json'
data = json.load(open(PATH)); SL = data['slides']
def is_bn(s): return any(r.get('t') == 'Bài nói mẫu' or str(r.get('t')).startswith('Bài nói mẫu ·') for e in s['els'] for p in (e.get('tx') or {}).get('p', []) for r in p.get('runs', []))
idx = [i for i, s in enumerate(SL) if is_bn(s)]
if not idx: print(BOOK, K, '— không có bài nói mẫu'); sys.exit()
assert idx == list(range(idx[0], idx[-1] + 1)), idx

def ngat_dong(z, sz, W):
    """ngắt dòng theo từ, không để dấu câu đầu dòng, dấu “ 《 đi với từ sau"""
    ws = []; i = 0
    for w, _p in py_words(z):
        j = z.index(w, i)
        if j > i and ws: ws[-1] += z[i:j]
        elif j > i: w = z[i:j] + w; j = i
        ws.append(w); i = j + len(w)
    if i < len(z): ws[-1] += z[i:]
    for q in range(len(ws) - 1):
        while ws[q][-1] in '“《': ws[q + 1] = ws[q][-1] + ws[q + 1]; ws[q] = ws[q][:-1]
    out, cur = [], '　　'
    for w in ws:
        if X(tw(cur + w, sz)) > W: out.append(cur); cur = w
        else: cur += w
    assert ''.join(out + [cur]).lstrip('　') == z, z
    return out + [cur]


def bai_noi_to(doan, nhom, hoi):
    """Bài nói chữ to (cô yêu cầu 23/12/2026): slide 1 = Nghe cả bài + câu hỏi hiện sẵn (bấm hiện đáp án) → mỗi nhóm đoạn một slide, cùng một cỡ chữ → nghĩa tiếng Việt 2 slide."""
    out_ = []; s = base('Bài nói mẫu · Nghe và trả lời câu hỏi', 'kw', tabs=False); s['steps'] = []; s['nghe'] = 1
    s['els'].append(BOX(4.0, 15.6, 92.0, 77.0, CREAM, '#e6d3a6', 0.04, n='Khung')); y = 17.2; st = 74.6 / len(hoi)
    ids, vis = [], []
    if not NO_PY: y = 16.2; st = 76.0 / len(hoi)
    for k, (q, a, *vi) in enumerate(hoi):
        if NO_PY:
            s['els'].append(T(6.5, y, 87.0, st * 0.54, [[run(f'{k + 1}.  ', 32.0, GOLD, 'Calibri', b=1), run(q, 35.0, INK, 'KaiTi')]], wrap=False, n='Câu hỏi'))
            e = T(10.5, y + st * 0.54, 83.0, st * 0.42, [[run(a, 28.0, RED, 'KaiTi')]], wrap=False, hid=True, n='Đáp án')
        else:   # Bài 1–10: pinyin trên câu hỏi + nghĩa bên phải (ẩn, có nút), đáp án kèm phiên âm
            _, ps = sent(s, 6.5, y + 2.9, 60.0, q, sz=31.0, pysz=16.5, prefix=f'{k + 1}.  ', nm='Câu hỏi'); ids += ps
            v = T(60.0, y + 2.9, 34.0, 7.4, vi[0], 17.0, BROWN, 'Calibri', 'r', n='Nghĩa câu hỏi'); s['els'].append(v); vis.append(v['id'])
            pa = re.sub(r' ([,.?!:])', r'\1', re.sub(r'(?<=\d)(?=[^\W\d])|(?<=[^\W\d])(?=\d)', ' ', phien_am(a))); pa = pa[0] + pa[1:].replace('Lù', 'lù'); az = 26.0; pz = 17.0
            while tw(a, az) + tw('    ' + pa, pz) > 82.0 * 9.6 and pz > 13: pz -= 0.5; az -= 0.5
            e = T(10.5, y + 9.4, 83.0, 5.0, [[run(a, az, RED, 'KaiTi'), run('    ' + pa, pz, BROWN, 'Calibri')]], wrap=False, hid=True, n='Đáp án')
        s['els'].append(e); s['steps'].append([{'id': e['id'], 'a': 'show'}]); y += st
    if ids: add_reveal(s, ids, vis)
    out_.append(s); g_ = [[doan[i] for i in g] for g in nhom]
    if NO_PY:
        LH = 1.12; dong = lambda g, sz: sum(-(-(len(z) + 2) // int(87.0 * 9.6 / sz - 0.5)) for z, _ in g); sz = 44.0
        while max(dong(g, sz) for g in g_) * sz * 1.2 * LH > 73.0 * 5.4: sz -= 0.5
        for i, g in enumerate(g_):
            s = base(f'Bài nói mẫu · Phần {i + 1}/{len(g_)}', 'kw', tabs=False); s['steps'] = []
            s['els'].append(BOX(4.0, 15.6, 92.0, 77.0, CREAM, '#e6d3a6', 0.04, n='Khung'))
            e = T(6.2, 17.0, 88.0, 74.2, [[run('　　' + z, sz, INK, 'KaiTi')] for z, _ in g], n='Đoạn văn'); out_.append(s); s['els'].append(e)
            for p in e['tx']['p']: p['lh'] = LH
    else:
        W = 87.0; sz = 38.0
        while True:   # một cỡ chữ cho mọi phần
            D = [[d for z, _ in g for d in ngat_dong(z, sz, W)] for g in g_]; m = max(map(len, D))
            if m * sz * 1.95 <= 74.0 * 5.4 or sz <= 26: break
            sz -= 0.5
        for i, ds in enumerate(D):
            s = base(f'Bài nói mẫu · Phần {i + 1}/{len(g_)}', 'kw', tabs=False); s['steps'] = []; ids = []
            s['els'].append(BOX(4.0, 15.6, 92.0, 77.0, CREAM, '#e6d3a6', 0.04, n='Khung'))
            buoc = min(sz * 1.95 / 5.4 * 1.12, 74.0 / len(ds)); y0 = 16.6 + (75.0 - buoc * len(ds)) / 2
            for k, d in enumerate(ds):
                lui = len(d) - len(d.lstrip('　')); e, pys = sent(s, 6.4 + X(tw('　' * lui, sz)), y0 + k * buoc + buoc - Y(sz * 1.3) - 0.4, 88.0, d.lstrip('　'), sz=sz, pysz=round(sz * 0.54, 1)); ids += pys
                if not lui and k and ds[k - 1][-1] not in '。？！”':   # dòng nối tiếp: không viết hoa đầu dòng
                    q = [x for x in s['els'] if x['id'] in pys][:1]; w0 = py_words(d)[0][0]
                    if q and (LEX.get(w0) or 'a')[0].islower(): r = q[0]['tx']['p'][0]['runs'][0]; r['t'] = r['t'][0].lower() + r['t'][1:]
            add_reveal(s, ids, [], x_py=84.6)
            s['els'] = [x for x in s['els'] if x['id'] not in ('rv62', 'rv63')]
            for k in ('rv62', 'rv63'): s['trg'].pop(k, None)
            out_.append(s)
    vs = [v for _, v in doan]; c = min(range(1, len(vs)), key=lambda i: abs(sum(map(len, vs[:i])) - sum(map(len, vs[i:]))))
    cao = lambda g, z: sum(-(-tw(v, z) // (85.0 * 9.6)) for v in g) * z * 1.35; tr = [vs] if cao(vs, 24.0) <= 73.0 * 5.4 else [vs[:c], vs[c:]]
    vz = 26.0
    while vz > 18 and max(cao(g, vz) for g in tr) > 73.0 * 5.4: vz -= 0.5
    for i, g in enumerate(tr):
        s = base('Bài nói mẫu · Nghĩa tiếng Việt' + (f' ({i + 1}/2)' if len(tr) > 1 else ''), 'kw', tabs=False); s['steps'] = []
        s['els'].append(BOX(4.0, 15.6, 92.0, 77.0, CREAM, '#e6d3a6', 0.04, n='Khung'))
        e = T(6.5, 17.0, 87.0, 74.2, [[run(v, vz, BROWN, 'Calibri')] for v in g], n='Nghĩa'); s['els'].append(e); out_.append(s)
        for p in e['tx']['p']: p['lh'] = 1.12
    print('cỡ chữ', sz); return out_


if (BOOK, K) in NOI:
    os.environ['YY_KEY'] = K; os.environ['YY_BOOK_DIR'] = 'content/' + BOOK
    _f = __file__; __file__ = HERE + '/hsk2_khung.py'
    exec(open(__file__).read())
    if BOOK == 'hsk-1':
        from lex_hsk1 import LEX1
        NO_PY = False; LEX.update(LEX1)
    __file__ = _f
    tieu, de, tab, doan = NOI[BOOK, K]
    if BOOK == 'hsk-1': from lex_hsk1 import py as phien_am
    new = bai_noi_to(doan, NHOM[BOOK, K], CAU_HOI[BOOK, K]) if HY else bai_noi(tieu, de, doan, tab)
    for s in new:
        recolor(s); label_pills(s); fit_pill(s); seen = set()
        for e in s['els']:
            if e['n'] == 'Header mascot': e['img'] = f'media/{K}/header.webp'
            if str(e.get('img', '')).endswith('aa43a37f0b.webp'): e['img'] = f'media/{K}/logo.webp'
            if e['n'] == 'Header title':
                for p in e['tx']['p']:
                    for r in p['runs']: r['f'] = 'Calibri'; r['c'] = '#33230f'
                if (BOOK, K) in CHU_DE:   # tiêu đề 2 dòng: Bài nói mẫu · Phần … / Chủ đề
                    r = e['tx']['p'][0]['runs'][0]; e.update(y=2.2, h=9.8, w=45.0)
                    e['tx']['p'] = [{'runs': [dict(r, t=r['t'].replace(' · Nghe và trả lời câu hỏi', ' · Nghe và trả lời') + ' — Chủ đề:', sz=17.0, c='#8a5a2b')], 'al': 'l'}, {'runs': [dict(r, t=CHU_DE[BOOK, K], sz=20.0, b=1)], 'al': 'l'}]
            if (BOOK, K) in CHU_DE and e['n'] == 'Header underline': e['w'] = 45.0
            if e['id'] in seen: e['id'] = nid('d')
            seen.add(e['id'])
    SL[idx[0]:idx[-1] + 1] = new
    lab = next(m.group(1) for s in SL for e in s['els'] for p in (e.get('tx') or {}).get('p', []) for r in p.get('runs', []) if (m := re.fullmatch(r'(.+) · \d+', r.get('t', ''))) and e['x'] < 5 and e['y'] > 90)
    for k, s in enumerate(SL):
        for e in s['els']:
            if e['x'] < 5 and e['y'] > 90:
                for p in (e.get('tx') or {}).get('p', []):
                    for r in p.get('runs', []):
                        if re.fullmatch(r'.+ · \d+', r.get('t', '')): r['t'] = f'{lab} · {k + 1}'
    idx = list(range(idx[0], idx[0] + len(new)))

# ---------- lời từng slide → câu ----------
def zh_of(s):
    return ''.join(r['t'] for e in s['els'] if e['n'] in ('Đoạn văn', 'Câu') for p in e['tx']['p'] for r in p['runs']).replace('　', '')
hs = [SL[i] for i in idx if zh_of(SL[i])]
full = ''.join(map(zh_of, hs)); bounds = []; a = 0
for s in hs: a += len(zh_of(s)); bounds.append(a)
cau = []; pos = 0
for m in re.finditer(r'.+?(?:[。？！]”?|$)', full):
    cau.append((m.group(), next(i for i, b in enumerate(bounds) if m.start() < b)))

import skills_audio as S
import kiem_am as A
# câu máy đọc nuốt chữ → cách viết khác cho máy đọc (chữ trên slide không đổi)
THAY = {'妈妈的生日是八月': '妈嘛的生日是八月', '妈妈很喜欢吃包子。': '妈嘛很喜欢吃包子。', '上午十点我和妈妈去商店买东西。': '上午十点，我和妈妈，去商店买东西。', '请给我半斤饺子和一杯茶。': '请给我半斤饺子，和一杯茶。'}
def doc(t):   # chữ đa âm: viết chữ cùng âm để máy đọc đúng (长长的 cháng, 地 = de, 睡一觉 jiào, V得 = de)
    for a_, b_ in THAY.items(): t = t.replace(a_, b_)
    t = t.replace('长长', '常常').replace('长寿', '常寿').replace('一觉', '一叫')
    t = re.sub(r'(兴兴|服服|高兴)地', r'\1的', t)
    return re.sub(r'(跑|打|游|踢|唱|说|睡|学|写|做|吃)得', r'\1的', t).replace('“', '').replace('”', '')
def chuan(t): return A.norm(t).translate(str.maketrans('地得叫常它誰', '的的觉长他谁'))
TMP = tempfile.mkdtemp(); parts = []; sai = []
CACHE = '/tmp/tts/bn'; os.makedirs(CACHE, exist_ok=True)
for t, sl in cau:
    f = f'{CACHE}/{hashlib.sha1(doc(t).encode()).hexdigest()[:12]}.mp3'
    if not os.path.exists(f):
        for lan in range(8):
            S.synth(doc(t), 'F', f); r = A.hear(f)
            if chuan(r) == chuan(t): break
        else: sai.append((t, r))
    parts.append((f, sl))
def ghep(fs):
    h = hashlib.sha1('|'.join(map(os.path.basename, fs)).encode()).hexdigest()[:8]; rel = f'media/{K}/bn-{h}.mp3'
    if not os.path.exists(CD + rel): t = f'{TMP}/{h}.mp3'; S.concat(fs, t, gap=0.4); os.makedirs(CD + f'media/{K}', exist_ok=True); os.replace(t, CD + rel)
    return rel
am = [ghep([f for f, _ in parts])] + ([ghep([f for f, q in parts if q == i]) for i in range(len(hs))] if len(hs) > 1 else [])
for f in os.listdir(CD + f'media/{K}'):   # dọn bản đọc cũ
    if f.startswith('bn-') and f'media/{K}/{f}' not in am: os.remove(CD + f'media/{K}/{f}')

# ---------- nút nghe, ẩn/hiện chữ Hán ----------
def nut(id, n, x, y, w, t, bg, fg, ln, **kw):
    return dict({'id': id, 'n': n, 'x': x, 'y': y, 'w': w, 'h': 5.512, 'g': 'roundRect', 'rad': 0.5, 'fill': {'c': bg}, 'ln': {'c': ln, 'w': 0.185, 'd': None},
                 'tx': {'anchor': 'ctr', 'ins': [0.2, 0.2, 0.2, 0.2], 'wrap': False, 'p': [{'runs': [{'t': t, 'sz': 15.0, 'b': 1, 'c': fg, 'f': 'Calibri'}], 'al': 'ctr'}]}}, **kw)
for i, s in enumerate(hs):
    s['els'] = [e for e in s['els'] if not str(e['id']).startswith('bn_')]   # chạy lại không chồng nút
    t = s.setdefault('trg', {})
    for k in [k for k in t if k.startswith('bn_')]: del t[k]
    for k in t: t[k] = [a for a in t[k] if not a['id'].startswith('bn_')]
    chu = [e['id'] for e in s['els'] if e['n'] in ('Đoạn văn', 'Câu')]; py = [e['id'] for e in s['els'] if e['n'] == 'Pinyin']
    for e in s['els']:
        if e['id'] in chu: e['hid'] = 1
    nghe = [('Nghe cả bài', am[0])] if i == 0 and not HY else []
    if len(hs) > 1: nghe.append((f'Nghe phần {i + 1}', am[i + 1]))
    x = 94.5 if not HY else 83.6 if not py else 70.0; yn = 5.0 if HY else 27.1
    for q, (tn, u) in reversed(list(enumerate(nghe))):
        x -= 15.0; s['els'].append(nut(f'bn_a{q}', 'Nghe bài nói', x, yn, 14.4, '▶ ' + tn, '#b02a22' if tn == 'Nghe cả bài' else '#8a5a2b', '#fffaf0', '#b8862a', audio=u, trg=1))
    xh = (71.0 if HY else 57.4) if py else 84.6
    s['els'].append(nut('bn_an', 'Nút Ẩn chữ Hán', xh, 4.987, 12.6, 'Ẩn chữ Hán', '#b8862a', '#fffaf0', '#b8862a', trg=1, hid=1))
    s['els'].append(nut('bn_hien', 'Nút Hiện chữ Hán', xh, 4.987, 12.6, 'Hiện chữ Hán', '#ffffff', '#6e5534', '#e6d3a6', trg=1))
    s['els'].append({'id': 'bn_moi', 'n': 'Lời mời nghe', 'x': 6.0, 'y': 50.0, 'w': 88.0, 'h': 12.0, 'g': 'rect', 'tx': {'anchor': 'ctr', 'ins': [0, 0, 0, 0], 'wrap': True, 'p': [
        {'runs': [{'t': 'Nghe bài nói trước, rồi bấm để hiện chữ Hán.', 'sz': 26.0, 'c': '#8a5a2b', 'f': 'Calibri', 'i': 1}], 'al': 'ctr'}]}})
    hien = [{'id': k, 'a': 'show'} for k in chu + ['bn_an']] + [{'id': k, 'a': 'hide'} for k in ('bn_moi', 'bn_hien')]
    t['bn_hien'] = hien
    t['bn_an'] = [{'id': k, 'a': 'hide'} for k in chu + py + ['bn_an']] + [{'id': k, 'a': 'show'} for k in ['bn_moi', 'bn_hien'] + (['rv64'] if py else [])]
    if py and 'rv64' in t: t['rv64'] = t['rv64'] + [a for a in hien]   # Hiện pinyin thì chữ Hán cũng hiện
    s['steps'] = [hien]
    if py and HY: s['steps'].append([{'id': k, 'a': 'show'} for k in py + ['rv65']] + [{'id': 'rv64', 'a': 'hide'}])   # bấm lần 2: phiên âm trên đầu chữ
if HY:   # trang câu hỏi: nút Nghe cả bài góc phải
    s = next(s for s in SL if s.pop('nghe', 0)); s['els'].append(nut('bn_a0', 'Nghe bài nói', 80.6 if NO_PY else 55.0, 4.987, 15.4, '▶ Nghe cả bài', '#b02a22', '#fffaf0', '#b8862a', audio=am[0], trg=1))
open(PATH, 'w').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', CD + am[0]], capture_output=True, text=True).stdout or 0)
print(BOOK, K, f'slide {idx[0] + 1}–{idx[-1] + 1}/{len(SL)} · {len(re.sub("[^一-鿿]", "", full))} chữ · {dur:.0f} giây · {len(cau)} câu')
for x in sai: print('   MÁY NGHE KHÁC:', *x)
