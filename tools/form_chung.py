"""Phần dùng chung cho mọi bài (form cô chốt ở web Boya sau Bài 1 và Bài 2, 10/12/2026; dùng lại cho 瑶瑶仙门 HSK).

Dùng trong tools/sua_slides_bai<N>.py:
    from form_chung import *

Gồm: bảng màu và phông thống nhất theo Bài 1, đo chữ, đặt pinyin trên chữ, đặt ảnh giữ đúng tỉ lệ,
slide bìa, slide tên bài, slide tạm biệt (hai cành hoa đào + chữ 瑶 đỏ), slide bài khóa (đọc phân vai)
và slide thẻ từ "Từ mới" theo đúng mẫu Bài 1.
"""
import copy, json, os, re
from fontTools.ttLib import TTFont
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
CB = ROOT + os.environ.get('YY_BOOK_DIR', 'content/hsk-2') + '/'
# Khung mẫu Bài 1 Boya (bìa, bài khóa, thẻ từ, tạm biệt…) giữ ở tools/mau-boya, ảnh/âm của nó ở tools/mau-boya/media/1
MAU = ROOT + 'tools/mau-boya/'

# ---------- màu và phông theo Bài 1 ----------
PAL = {
    '#d4a748': '#b8862a', '#d3a748': '#b8862a', '#c9a227': '#b8862a', '#b8903a': '#b8862a', '#e8c766': '#b8862a', '#a57a1f': '#b8862a',
    '#f7d772': '#f6e4b0', '#fbdc7c': '#f6e4b0', '#f7e3a1': '#f6e4b0', '#fbe7a6': '#f8eccb',
    '#fcf3dd': '#fff9ec', '#fff6dc': '#fff9ec', '#eadfc9': '#e6d3a6',
    '#2b2620': '#33230f', '#262626': '#33230f', '#0d0d0d': '#33230f', '#000000': '#33230f',
    '#8f6a1a': '#8a5a2b', '#7a7368': '#6e5534', '#c00000': '#b02a22', '#e0861a': '#9a6b2f', '#2e7d5b': '#2f7d70',
    '#e8a33d': '#b8862a',
}
FONTS = {'Arimo': 'Calibri', 'Arimo Bold': 'Calibri', 'Cambria': 'Calibri', 'Noto Sans Bold': 'Calibri',
         'Times New Roman': 'Calibri', '楷体': 'KaiTi'}
HEX = re.compile(r'#[0-9a-fA-F]{6}')


def recolor(o):
    """Đổi màu, phông của cả slide về bảng màu Bài 1."""
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k == 'c' and isinstance(v, str) and v.lower() in PAL: o[k] = PAL[v.lower()]
            elif k == 'g' and isinstance(v, str) and 'gradient' in v: o[k] = HEX.sub(lambda m: PAL.get(m.group(0).lower(), m.group(0)), v)
            elif k == 'f' and isinstance(v, str) and v in FONTS: o[k] = FONTS[v]
            else: recolor(v)
    elif isinstance(o, list):
        for v in o: recolor(v)


def label_pills(s):
    """Nhãn nhỏ nền vàng nhạt: chữ nâu cho dễ đọc (chữ trắng trên vàng nhạt bị chìm)."""
    for e in s['els']:
        f = (e.get('fill') or {}).get('c')
        if f in ('#f6e4b0', '#f8eccb') and e.get('tx') and e['h'] < 9:
            for p in e['tx']['p']:
                for r in p['runs']:
                    if r.get('c', '').lower() in ('#ffffff', '#fff'): r['c'] = '#8a5a2b'


# ---------- đo chữ ----------
_cf = TTFont(ROOT + 'fonts/carlito-regular.woff2')
_cmap = _cf.getBestCmap(); _hm = _cf['hmtx']; _upm = _cf['head'].unitsPerEm
CJK = re.compile(r'[⺀-鿿　-〿＀-￯]')


def cw(c, sz):
    if CJK.match(c) or ord(c) not in _cmap: return sz
    return _hm[_cmap[ord(c)]][0] / _upm * sz


def tw(t, sz): return sum(cw(c, sz) for c in t)


X = lambda px: px / 9.6
Y = lambda px: px / 5.4


# ---------- thao tác phần tử ----------
def el(s, i):
    for e in s['els']:
        if e['id'] == i: return e
    raise KeyError(i)


def find(s, pred):
    return [e for e in s['els'] if pred(e)]


def text_of(e):
    return '|'.join(''.join(r['t'] for r in p['runs']) for p in e['tx']['p']) if e.get('tx') else ''


def remove(s, ids):
    ids = set(ids)
    s['els'] = [e for e in s['els'] if e['id'] not in ids]
    if s.get('steps'):
        s['steps'] = [[a for a in st if a['id'] not in ids] for st in s['steps']]
        s['steps'] = [st for st in s['steps'] if st]
    if s.get('trg'):
        s['trg'] = {k: [a for a in v if a['id'] not in ids] for k, v in s['trg'].items() if k not in ids}


def txt(id, n, x, y, w, h, runs, al='l', anchor='ctr', wrap=False, hid=False):
    e = {'id': id, 'n': n, 'x': x, 'y': y, 'w': w, 'h': h, 'g': 'rect',
         'tx': {'anchor': anchor, 'ins': [0, 0, 0, 0], 'wrap': wrap, 'p': [{'runs': runs, 'al': al}]}}
    if hid: e['hid'] = 1
    return e


def run(t, sz, c='#33230f', f='KaiTi', **k):
    r = {'t': t, 'sz': sz, 'c': c, 'f': f}; r.update(k); return r


def insert_after(s, after_id, new):
    i = [e['id'] for e in s['els']].index(after_id)
    s['els'][i + 1:i + 1] = new


def set_text(e, t):
    """Thay chữ, giữ kiểu của run đầu tiên."""
    r0 = dict(e['tx']['p'][0]['runs'][0]); r0['t'] = t
    e['tx']['p'] = [{'runs': [r0], 'al': e['tx']['p'][0].get('al', 'l')}]


def char_x(e):
    x0 = e['x'] * 9.6 + (e['tx']['ins'][3] * 9.6 if e['tx'].get('ins') else 0)
    out = []; x = x0
    al = e['tx']['p'][0].get('al', 'l')
    if al == 'ctr':
        tot = sum(cw(c, r['sz']) for r in e['tx']['p'][0]['runs'] for c in r['t'])
        x = e['x'] * 9.6 + (e['w'] * 9.6 - tot) / 2
    for r in e['tx']['p'][0]['runs']:
        for c in r['t']:
            w = cw(c, r['sz']); out.append((c, x, w, r['sz'])); x += w
    return out


def pinyin_over(s, e, words, sz=22, ids_prefix='py', gap_px=0, color='#33230f', hid=None):
    """words: [(chữ Hán trong e, pinyin, màu|None)] → ô pinyin căn giữa trên đúng chữ."""
    chars = char_x(e)
    text = ''.join(c for c, *_ in chars)
    tsz = max(r['sz'] for r in e['tx']['p'][0]['runs'])
    lh = 1.2 * tsz
    hpx = e['h'] * 5.4
    a = e['tx'].get('anchor', 't')
    top = e['y'] * 5.4 + (0 if a == 't' else (hpx - lh) / 2 if a == 'ctr' else hpx - lh)
    glyph_top = top + 0.12 * tsz
    new = []; pos = 0
    for k, (hz, py, col) in enumerate(words):
        i = text.index(hz, pos); pos = i + len(hz)
        x1 = chars[i][1]; x2 = chars[i + len(hz) - 1][1] + chars[i + len(hz) - 1][2]
        cx = (x1 + x2) / 2; w = max(x2 - x1, tw(py, sz) + 6)
        hh = sz * 1.25
        new.append(txt(f'{ids_prefix}{k}', 'Pinyin', X(cx - w / 2), Y(glyph_top - hh - gap_px), X(w), Y(hh),
                       [run(py, sz, col or color, 'Calibri')], al='ctr', anchor='b', hid=bool(e.get('hid') if hid is None else hid)))
    insert_after(s, e['id'], new)
    return new


def fit_img(path_on_disk, x, y, w, h, valign='ctr'):
    """Khung (x, y, w, h theo %) → khung mới giữ đúng tỉ lệ ảnh, căn giữa (hoặc đáy)."""
    im = Image.open(path_on_disk); ar = im.width / im.height
    bw, bh = w * 9.6, h * 5.4
    if bw / bh > ar: nw, nh = bh * ar, bh
    else: nw, nh = bw, bw / ar
    nx = x * 9.6 + (bw - nw) / 2
    ny = y * 5.4 + ((bh - nh) / 2 if valign == 'ctr' else (bh - nh))
    return dict(x=X(nx), y=Y(ny), w=X(nw), h=Y(nh))


def img_el(id, n, rel, key, x, y, w, h, valign='ctr', hid=False):
    """rel: đường dẫn trong content/hsk-2 (media/<bài>/...)."""
    e = {'id': id, 'n': n, 'img': rel}
    e.update(fit_img(CB + rel, x, y, w, h, valign))
    if hid: e['hid'] = 1
    return e


def swap_img(e, rel, valign='ctr'):
    """Thay ảnh trong một phần tử (img hoặc nền ảnh), giữ khung, đúng tỉ lệ."""
    box = (e['x'], e['y'], e['w'], e['h'])
    e.pop('fill', None); e.pop('g', None); e.pop('crop', None); e.pop('ln', None)
    e['img'] = rel
    e.update(fit_img(CB + rel, *box, valign=valign))


def renumber(slides, key):
    for k, s in enumerate(slides):
        for e in s['els']:
            if e.get('tx'):
                for p in e['tx']['p']:
                    for r in p['runs']:
                        if re.fullmatch(r'Bài \d+ · \d+', r.get('t', '')): r['t'] = f'Bài {key} · {k + 1}'


def b1():
    return json.load(open(MAU + 'slides-1.json'))['slides']


# ---------- bìa và tên bài (theo Bài 1) ----------
def cover(B1, so_bai_zh, ten_zh, ten_vi_dong):
    s = copy.deepcopy(B1[0])
    for e in s['els']:
        t = text_of(e)
        if t == '第一课': set_text(e, so_bai_zh)
        elif e['n'] == 'Tên bài': set_text(e, ten_zh)
        elif e['n'] == 'Tên bài tiếng Việt': set_text(e, ten_vi_dong)
    return s


def banner(B1, so, ten_zh, py, vi, nhom_rel):
    s = copy.deepcopy(B1[1])
    for e in s['els']:
        t = text_of(e)
        if t == '你好': set_text(e, ten_zh)
        elif t == '1':
            set_text(e, str(so))
            if len(str(so)) > 1:  # số bài hai chữ số: thu nhỏ, không xuống dòng
                for r in e['tx']['p'][0]['runs']: r['sz'] = round(r['sz'] * 0.7, 1)
                e['tx']['wrap'] = False
        elif t == 'Xin chào': set_text(e, vi)
        elif t == 'Nǐ hǎo': set_text(e, py)
        elif e.get('img'): swap_img(e, nhom_rel)
    return s


# ---------- slide tạm biệt: nền sáng, hai cành hoa đào, chữ 瑶 đỏ thư pháp ----------
def end_slide(s, key):
    M = f'media/{key}/'
    for e in s['els']:
        if e['n'] == 'Rectangle 1' and (e.get('fill') or {}).get('g'):
            e['fill'] = {'g': 'linear-gradient(180deg,#fffdf8 0%,#fdf6e6 55%,#f6e4b0 100%)'}
    drop = [e['id'] for e in s['els'] if e['n'].startswith('Cổ phong · cành') or e['n'].startswith('Cổ phong · ấn') or e['n'].startswith('Cổ phong · màu')]
    remove(s, drop)
    last = s['els'][-1]['id']
    new = [
        img_el('dao_l', 'Cành đào trái', M + 'dao-trai.webp', key, -1.0, -2.0, 33.0, 36.0),
        img_el('dao_r', 'Cành đào phải', M + 'dao-phai.webp', key, 70.0, 0.5, 31.0, 30.0),
        img_el('yao_do', 'Chữ 瑶 đỏ', M + 'yao-do.webp', key, 81.5, 70.0, 12.0, 24.0),
    ]
    s['els'].extend(new)
    for e in s['els']:
        if e.get('tx'):
            for p in e['tx']['p']:
                for r in p['runs']:
                    if r.get('c') in ('#3b2a10', '#33230f'): r['c'] = '#5a3d1a'
    return s


# ---------- bài khóa / đọc phân vai (theo slide 8 Bài 1) ----------
def dialogue(B1, key, title, ten_bk, mo_ta, nhom_rel, full_audio, lines, max_unit=17.0):
    """lines: [dict(s=tên, zh=[dòng], py=[dòng], vi=[dòng], a='media/..')]"""
    T = copy.deepcopy(B1[7]); by = {e['id']: e for e in T['els']}
    keep = ['2', '3', '4', '18', '19', '20', '22', '23', '24', '6', 'an_ch', 'hi_ch', '65', '64', '62', '63']
    s = {'els': [copy.deepcopy(by[i]) for i in keep[:10]], 'trg': {}}
    E = {e['id']: e for e in s['els']}
    set_text(E['3'], title)
    E['4']['w'] = max(14.3, X(tw(title, 29) + 20))
    set_text(E['22'], ten_bk); set_text(E['23'], mo_ta)
    E['19']['h'] = 92.6 - E['19']['y']
    E['24']['audio'] = full_audio
    s['trg']['24'] = [{'id': '24', 'a': 'play'}]
    nb = E['20']; img = E['6']
    img.update(fit_img(CB + nhom_rel, nb['x'] + 1, nb['y'] + 1.5, nb['w'] - 2, nb['h'] - 3)); img['img'] = nhom_rel
    tname, tbl, tbr, tc, tp, tv, tl = (by[i] for i in ('26', '27', '33', '28', '29', '30', '31'))
    order = []
    for l in lines:
        if l['s'] not in order: order.append(l['s'])
    top, bot = 15.0, 98.6
    wt = lambda l: 1 if len(l['zh']) == 1 else 0.2 + 0.9 * len(l['zh'])
    for l in lines:
        l['left'] = order.index(l['s']) % 2 == 0
        l['long'] = len(l['zh']) > 1
    wsum = sum(wt(l) for l in lines)
    unit = min(max_unit, (bot - top) / wsum); gap = 1.0
    yy = top; ids = {'c': [], 'py': [], 'vi': []}
    for k, l in enumerate(lines, 1):
        slot = unit * wt(l); bh = slot - gap
        inner = bh * 5.4 - 16
        nzh, npy, nvi = len(l['zh']), len(l['py']), len(l['vi'])
        if l['long']:
            hz_h, py_h, vi_h = inner * 0.5, inner * 0.25, inner * 0.25
        else:
            hz_h, py_h, vi_h = inner * 0.52, inner * 0.24, inner * 0.24
        szh = min(42, hz_h / (1.08 * nzh))
        szp = min(21, py_h / (1.12 * npy)); szv = min(20, vi_h / (1.15 * nvi))
        maxw = (50.7 if l['left'] else 57.9) * 9.6
        need = lambda f: max(max(tw(x, szh * f) for x in l['zh']), max(tw(x, szp * f) for x in l['py']) * 1.05,
                             max(tw(x, szv * f) for x in l['vi']) * 1.1) + 66
        f = 1.0
        while need(f) > maxw and f > 0.55: f -= 0.02
        bw = X(need(f))
        bx = 39.6 if l['left'] else 90.3 - bw
        nm = copy.deepcopy(tname); nm['id'] = f'nm{k}'; nm['n'] = 'Tên ' + l['s']; set_text(nm, l['s'])
        nm['w'] = max(6.5, X(tw(l['s'], 16) + 22))
        nm.update(y=yy + (bh - 5.25) / 2, x=(32.4 if l['left'] else 91.3) - (nm['w'] - 6.5 if not l['left'] else nm['w'] - 6.5))
        if l['left']: nm['x'] = 39.6 - 1.0 - nm['w']
        else: nm['x'] = 91.3
        b = copy.deepcopy(tbl if l['left'] else tbr); b['id'] = f'bb{k}'; b['n'] = f'Bong bóng {k}'
        b.update(x=bx, y=yy, w=bw, h=bh)
        s['els'] += [nm, b]
        tx_x = bx + X(14); tx_w = bw - X(14) - X(44); y0 = yy + Y(8)
        for kind, tpl, h, sz, L in (('c', tc, hz_h, szh * f, l['zh']), ('py', tp, py_h, szp * f, l['py']), ('vi', tv, vi_h, szv * f, l['vi'])):
            e = copy.deepcopy(tpl); e['id'] = f'{kind}{k}'; e['n'] = {'c': 'Câu', 'py': 'Pinyin câu', 'vi': 'Nghĩa câu'}[kind] + f' {k}'
            e.update(x=tx_x, y=y0, w=tx_w, h=Y(h)); e['hid'] = 1
            r0 = e['tx']['p'][0]['runs'][0]
            e['tx']['p'] = [{'runs': [dict(r0, t=x, sz=round(sz, 1))], 'al': 'l'} for x in L]
            s['els'].append(e); ids[kind].append(e['id']); y0 += Y(h)
        lo = copy.deepcopy(tl); lo['id'] = f'lo{k}'; lo['n'] = f'Loa câu {k}'; lo['audio'] = l['a']
        lo.update(w=X(30), h=Y(30), x=bx + bw - X(38), y=yy + (bh - Y(30)) / 2)
        s['els'].append(lo); s['trg'][lo['id']] = [{'id': lo['id'], 'a': 'play'}]
        yy += slot
    for i in ('an_ch', 'hi_ch', '65', '64', '62', '63'): s['els'].append(copy.deepcopy(by[i]))
    for hi, an, kind in (('hi_ch', 'an_ch', 'c'), ('64', '65', 'py'), ('63', '62', 'vi')):
        s['trg'][hi] = [{'id': i, 'a': 'show'} for i in ids[kind]] + [{'id': hi, 'a': 'hide'}]
        s['trg'][an] = [{'id': i, 'a': 'hide'} for i in ids[kind]] + [{'id': hi, 'a': 'show'}]
    return s


# ---------- slide từ vựng: thứ tự hiện (cô chốt 10/12/2026) ----------
def vocab_steps(s):
    """Ô chữ Hán + GIF + hình hiện sẵn (không cần bấm) → lần lượt các ô còn lại của thẻ từ → bộ thủ → cụm từ → ví dụ, pinyin."""
    st = s.get('steps') or []
    byid = {x['id']: x for x in s['els']}
    if not any(byid.get(a['id'], {}).get('n', '').startswith('Bút thuận') for step in st for a in step): return False
    first, pill, rad, ph, rest = [], [], [], [], []
    for step in st:
        ns = [byid.get(a['id'], {}) for a in step]
        if any(e.get('n', '').startswith('Bút thuận') for e in ns): first += step
        elif any(e.get('g') == 'rightArrow' for e in ns) or all(abs(e.get('y', 0) - 79.3) < 1.5 for e in ns): rad.append(step)
        elif all(e.get('y', 99) < 38 for e in ns): pill.append(step)
        elif any(abs(e.get('x', 0) - 73.97) < 0.5 and abs(e.get('y', 0) - 40.42) < 0.5 for e in ns): ph.append(step)
        else: rest.append(step)
    for a in first:
        if a['id'] in byid: byid[a['id']].pop('hid', None)
    radm = [a for step in rad for a in step]
    s['steps'] = pill + ([radm] if radm else []) + ph + rest
    return True


# ---------- thẻ lật ôn từ (thẻ vàng): đều cỡ chữ, thẳng hàng, giãn cách ----------
def fix_flashcards(s):
    els = s['els']; cards = []
    for k, e in enumerate(els):
        if e['n'].startswith('圆角矩形 6') and e.get('tx'):
            back = [x for x in els[:k] if x['n'].startswith('文本框 20')][-1]
            fill = [x for x in els[:k] if x['n'].startswith('圆角矩形 3')][-1]
            cards.append((fill, back, e))
    if not cards: return False
    n = len(cards); W, H, Y0 = 24.0, 56.0, 26.0
    gap = 6.0 if n >= 3 else 10.0
    x0 = (100 - n * W - (n - 1) * gap) / 2
    for i, (fill, back, cov) in enumerate(cards):
        x = x0 + i * (W + gap)
        for e in (fill, cov): e.update(x=x, y=Y0, w=W, h=H); e['ln'] = {'c': '#b8862a', 'w': 0.2777777777777778, 'd': None}
        parts = [''.join(r['t'] for r in p['runs']).strip() for p in back['tx']['p']]
        parts = [t for t in parts if t] + ['', '', '', '']
        py, hz, cl, mn = parts[:4]
        back.update(x=x + 1.0, y=Y0 + 3.0, w=W - 2.0, h=H - 6.0)
        back['tx'] = {'anchor': 'ctr', 'ins': [0, 0, 0, 0], 'wrap': True, 'p': [
            {'runs': [run(py, 26, '#6e5534', 'Calibri')], 'al': 'ctr'},
            {'runs': [run(hz, 48, '#33230f', 'KaiTi')], 'al': 'ctr'},
            {'runs': [run(cl, 19, '#8a5a2b', 'Calibri', i=1)], 'al': 'ctr'},
            {'runs': [run(mn, 21, '#33230f', 'Calibri', b=1)], 'al': 'ctr'}]}
        w = ''.join(r['t'] for p in cov['tx']['p'] for r in p['runs']).strip()
        cov['tx'] = {'anchor': 'ctr', 'ins': [0, 0, 0, 0], 'wrap': True, 'p': [{'runs': [run(w, 56, '#33230f', 'KaiTi')], 'al': 'ctr'}]}
    return True


def fit_pill(s):
    """Chữ trong các ô thẻ từ (pinyin, từ loại, nghĩa) nằm gọn, không chạm viền."""
    if not any(e['n'].startswith('Bút thuận') for e in s['els']): return
    for e in s['els']:
        if e.get('tx') and e['n'] in ('TextBox 16', 'TextBox 17', 'TextBox 18') and abs(e['y'] - 19.6) < 1:
            r = e['tx']['p'][0]['runs']; t = ''.join(x['t'] for x in r)
            room = e['w'] * 9.6 - 26
            w1 = tw(t, 1)
            if w1 and w1 * r[0]['sz'] > room:
                for x in r: x['sz'] = round(room / w1, 1)
            e['tx']['wrap'] = False


def corner_label(s, text='Bài tập ngữ pháp'):
    s['els'].append({'id': 'nhan_goc', 'n': 'Nhãn góc', 'x': 79.5, 'y': 4.6, 'w': 17.5, 'h': 6.2, 'g': 'roundRect', 'rad': 0.5,
                     'fill': {'c': '#f6e4b0'}, 'ln': {'c': '#b8862a', 'w': 0.1851851851851852, 'd': None},
                     'tx': {'anchor': 'ctr', 'ins': [0, 0, 0, 0], 'wrap': False, 'p': [{'runs': [run(text, 17, '#8a5a2b', 'Calibri', b=1)], 'al': 'ctr'}]}})


# ---------- khởi động: đoán từ theo hình (theo slide 4 Bài 1) ----------
def guess_slide(B1, items, img_order, label='热身'):
    """items: [(chữ, pinyin)] theo thứ tự A, B, C…; img_order: [(chỉ số item, đường dẫn ảnh)] theo thứ tự hình.
    ≤ 6 từ: một hàng chữ, một hàng hình (như Bài 1); 7–8 từ: một hàng chữ, hai hàng hình."""
    T = copy.deepcopy(B1[3]); by = {e['id']: e for e in T['els']}
    s = {'els': [copy.deepcopy(by[i]) for i in ('2', '3', '4', '17', '18', '19', '20')], 'steps': []}
    n = len(items); L = 'ABCDEFGH'
    W = 21.2 if n <= 4 else (94.0 - (n - 1) * 1.2) / n; G = 23.0 - 21.2 if n <= 4 else 1.2
    x0 = (100 - n * W - (n - 1) * G) / 2
    szw = 36.0 if n <= 4 else min(34.0, (W * 9.6 - 8) / (max(len(h) for h, _ in items) + 1.4))
    for k, (h, p) in enumerate(items):
        x = x0 + k * (W + G)
        a = copy.deepcopy(by['21']); a.update(id=f'gp{k}', x=x, w=W); set_text(a, p)
        if n > 6: a['tx']['p'][0]['runs'][0]['sz'] = 18.0
        b = copy.deepcopy(by['22']); b.update(id=f'gh{k}', x=x, w=W); set_text(b, f'{L[k]} {h}'); b['tx']['p'][0]['runs'][0]['sz'] = round(szw, 1)
        if n > 6: b.update(y=31.0, h=8.0)
        s['els'] += [a, b]
    two = n > 6
    per = 4 if two else n
    IW = 21.2 if per <= 4 else W; IG = 1.8 if per <= 4 else G
    for k, (idx, rel) in enumerate(img_order):
        r, c = divmod(k, per)
        ix0 = (100 - per * IW - (per - 1) * IG) / 2
        x = ix0 + c * (IW + IG)
        y = (41.0 + r * 27.0) if two else 44.9
        hh = 25.5 if two else 47.4
        bg = copy.deepcopy(by['29']); bg.update(id=f'gb{k}', x=x, y=y, w=IW, h=hh)
        im = img_el(f'gi{k}', f'Hình {k + 1}', rel, '', x + (5.6 if two else 0.9), y + 1.4, IW - (6.5 if two else 1.8), hh - (2.8 if two else 10.7))
        box = copy.deepcopy(by['32']); box.update(id=f'go{k}', x=x + 0.9, y=y + 1.0)
        an = copy.deepcopy(by['33']); an.update(id=f'ga{k}', x=x + 1.3, y=y + 1.6); set_text(an, L[idx]); an['hid'] = 1
        s['els'] += [bg, im]
        if not two:
            cap = copy.deepcopy(by['31']); cap.update(id=f'gc{k}', x=x, w=IW); set_text(cap, f'Hình {k + 1}'); s['els'].append(cap)
        s['els'] += [box, an]; s['steps'].append([{'id': an['id'], 'a': 'show'}])
    return s


# ---------- thẻ từ "Từ mới" (theo slide 9 Bài 1) ----------
def word_cards(B1, title, words, all_audio=None, per_row=None):
    """words: [(chữ, pinyin, nghĩa, audio)]"""
    T = copy.deepcopy(B1[8]); by = {e['id']: e for e in T['els']}
    s = {'els': [copy.deepcopy(by[i]) for i in ('2', '3', '4', '17', '18', '19', '20')], 'trg': {}}
    set_text(s['els'][1], title)
    n = len(words); per = per_row or (5 if n > 8 else 4 if n in (4, 7, 8) else 3)
    rows = [words[i:i + per] for i in range(0, n, per)]
    cwid = 21.531 if per <= 4 else 17.2; gapx = 23.0 - 21.531 if per <= 4 else 2.0
    szc_all = min(66, min((cwid * 9.6 - 34) / len(w[0]) for w in words))
    ys = [24.1, 60.4] if len(rows) == 2 else [38.0]
    ids = {'py': [], 'm': []}; k = 0
    for r, row in enumerate(rows):
        tot = len(row) * cwid + (len(row) - 1) * gapx; x0 = (100 - tot) / 2
        for j, (h, p, m, a) in enumerate(row):
            k += 1; x = x0 + j * (cwid + gapx); y = ys[r]
            card = copy.deepcopy(by['21']); card.update(id=f't{k}', n='Thẻ ' + h, x=x, y=y, w=cwid)
            ch = copy.deepcopy(by['22']); ch.update(id=f'h{k}', n='Chữ ' + h, x=x, y=y + 5.4, w=cwid)
            set_text(ch, h); ch['tx']['p'][0]['runs'][0]['sz'] = round(szc_all, 1)
            py = copy.deepcopy(by['23']); py.update(id=f'p{k}', n='Pinyin ' + h, x=x, y=y + 18.9, w=cwid); set_text(py, p)
            hit = copy.deepcopy(by['24']); hit.update(id=f'b{k}', n='Bấm lật ' + h, x=x, y=y, w=cwid)
            mm = copy.deepcopy(by['25']); mm.update(id=f'm{k}', n='Nghĩa ' + h, x=x + 1.03, y=y + 24.2, w=cwid - 5.6); set_text(mm, m)
            room = (cwid - 5.6) * 9.6 - 30
            if tw(m, 18) > room: mm['tx']['p'][0]['runs'][0]['sz'] = round(max(12, room / tw(m, 1)), 1)
            lo = copy.deepcopy(by['26']); lo.update(id=f'l{k}', n='Loa ' + h, x=x + cwid - 4.2, y=y + 26.0, audio=a)
            s['els'] += [card, ch, py, hit, mm, lo]
            s['trg'][hit['id']] = [{'id': mm['id'], 'a': 'show'}]
            s['trg'][mm['id']] = [{'id': mm['id'], 'a': 'hide'}]
            s['trg'][lo['id']] = [{'id': lo['id'], 'a': 'play'}]
            ids['py'].append(py['id']); ids['m'].append(mm['id'])
    for i in ('63', '64', '65', '66'): s['els'].append(copy.deepcopy(by[i]))
    s['trg']['63'] = [{'id': i, 'a': 'show'} for i in ids['py']] + [{'id': '64', 'a': 'show'}]
    s['trg']['64'] = [{'id': i, 'a': 'hide'} for i in ids['py']] + [{'id': '64', 'a': 'hide'}]
    s['trg']['65'] = [{'id': '66', 'a': 'show'}] + [{'id': i, 'a': 'hide'} for i in ids['m']]
    s['trg']['66'] = [{'id': i, 'a': 'show'} for i in ids['m']] + [{'id': '66', 'a': 'hide'}]
    if all_audio:
        nb = copy.deepcopy(by['67']); nb['audio'] = all_audio; s['els'].append(nb); s['trg']['67'] = [{'id': '67', 'a': 'play'}]
    return s


if __name__ == '__main__':
    print('form_chung.py là thư viện, dùng trong tools/sua_slides_baiN.py (xem tools/mau_sua_slides_boya_bai2.py).')
