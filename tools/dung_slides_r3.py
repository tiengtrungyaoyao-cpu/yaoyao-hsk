"""Tổng hợp ngữ pháp cả cuốn HSK (r3 · 语法总结, sau Ôn tập 2), cô yêu cầu 28/12/2026, theo mẫu r4 Tổng kết ngữ pháp web Boya.
Chạy: python3 tools/dung_slides_r3.py hsk-1 | hsk-2   → slides-r3.json, r3.json (Lôi Đài), index.json. Nội dung: tools/ngu_phap_hsk1.py, ngu_phap_hsk2.py.
Mỗi nhóm: 1 slide ngữ pháp (tên → bấm công thức → bấm ví dụ, chỉ chữ Hán) + 1 slide bài tập; cuối là phần so sánh điểm dễ nhầm. Không phiên âm."""
import os, sys
BK_ = sys.argv[1]; SO = BK_[-1]; os.environ['YY_BOOK_DIR'] = 'content/' + BK_; os.environ['YY_KEY'] = 'r3'; os.environ['YY_LABEL'] = 'Tổng hợp ngữ pháp'
_D = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_D, 'hsk2_khung.py')).read())
NO_PY = True
def hai_dong(title, label, ins, items):
    """câu đề dài: đề ở trên, đáp án bấm hiện ngay dòng dưới (chữ to đều nhau)"""
    s = base(title, 'sc', tabs=False); instr(s, label, ins); st = 66.0 / len(items); sz = min([30.0] + [84.0 * 9.6 / tw(x, 1) for it in items for x in it]); h = min(6.6, st / 2 - 0.2)
    for k, (a, b) in enumerate(items):
        y = 26.5 + k * st; s['els'] += [T(5.0, y, 5.0, h, f'{k + 1}.', sz, GOLD, 'Calibri', n='Số'), T(9.5, y, 87.0, h, [[run(a, round(sz, 1), INK, 'KaiTi')]], wrap=False)]
        e = T(9.5, y + h, 87.0, h, [[run('→ ' + b, round(sz, 1), RED, 'KaiTi')]], hid=True, wrap=False, n='Đáp án'); s['els'].append(e); s['steps'].append(show(e['id']))
    corner_label(s); return s

MRG = 'Mở rộng'; out = []; PHAN = ['']

# ---------- hàm slide ----------
def mau(t, sz, c, hl=(), hlc=RED, **kw):
    """tách run: chữ Hán KaiTi, chữ Việt Calibri; hl tô màu"""
    pat = '(' + '|'.join(map(re.escape, sorted(hl, key=len, reverse=True))) + ')' if hl else None
    r = []
    for part in (re.split(pat, t) if pat else [t]):
        if not part: continue
        for q in re.split(r'([一-鿿，。？！、；：“”（）]+)', part):
            if q: r.append(run(q, sz, hlc if part in hl else c, 'KaiTi' if re.search(r'[一-鿿，。？！]', q) else 'Calibri', **kw))
    return r

def ngu_phap(ten, rows):
    """rows = (tên, công thức, ví dụ, [tô đỏ], nghĩa, bài | 'Mở rộng'). Bấm 1: công thức; bấm 2: ví dụ (chỉ chữ Hán — cô chốt 27/12/2026: câu ví dụ KHÔNG nghĩa; trường nghĩa chỉ để tra)."""
    s = base(PHAN[0] + ' · ' + ten, 'yf'); s['steps'] = []
    n = len(rows); top = 16.0; rh = min(25.0, (90.6 - top) / n)
    fs = 25.0 if n <= 3 else 22.5; es = 46.0 if n <= 3 else 38.0
    for k, (name, f, zh, hl, vi, les) in enumerate(rows):
        y = top + k * rh; ext = les == MRG
        s['els'].append(BOX(4.0, y + 0.7, 92.0, rh - 1.4, '#eef6f2' if ext else (CREAM if k % 2 == 0 else '#ffffff'), '#9cc4b6' if ext else '#e6d3a6', 0.08, n='Khung điểm ngữ pháp'))
        nz = min(30.0, 20.0 * 9.6 / max(tw(x, 1) for x in name.split('|')))
        s['els'].append(T(5.2, y + 1.4, 20.6, rh - 2.8 - (4.6 if n > 3 else 5.4), [mau(x, nz, GOLD, b=1) for x in name.split('|')], n='Tên ngữ pháp', wrap=False))
        lab = MRG if ext else f'Bài {les}'; w = 9.0 if ext else 8.0; yb = y + rh - 6.0
        s['els'] += [BOX(5.2, yb, w, 4.3, JADE if ext else LGOLD, None, 0.5, n='Nhãn bài'), T(5.2, yb, w, 4.3, lab, 15.0, '#ffffff' if ext else BROWN2, 'Calibri', 'ctr', b=True, n='Bài')]
        s['els'].append(LINE(26.6, y + rh * 0.5, 0.0))
        fz = fit_sz(f, fs, 66.0, 15); ez = fit_sz(zh, es, 66.0, 20)
        ft = T(28.0, y + rh * 0.09, 67.0, rh * 0.28, [mau(f, fz, RED, b=1)], hid=True, wrap=False, n='Công thức')
        et = T(28.0, y + rh * 0.42, 67.0, rh * 0.48, [mau(zh, ez, INK, hl)], hid=True, wrap=False, n='Ví dụ')
        s['els'] = [e for e in s['els'] if not (e['n'] == 'Kẻ' and e['w'] == 0)]
        s['els'] += [ft, et]; s['steps'] += [show(ft['id']), show(et['id'])]
    out.append(s)

BT = lambda t: f'Bài tập · {t}'
def dien(ten, opts, items, ins='Chọn từ điền vào chỗ trống (bấm để xem đáp án).'):
    """items = 'chữ___chữ' + đáp án (chuỗi hoặc list)"""
    segs = []
    for q, a in items:
        a = [a] if isinstance(a, str) else list(a); p = q.split('___'); assert len(p) == len(a) + 1, q
        g = []
        for i, x in enumerate(p):
            g.append(x)
            if i < len(a): g.append(a[i])
        segs.append(g)
    s = fill_multi(BT(ten), '选词填空', ins, opts, segs); out.append(s)
    for e in s['els']:
        if e.get('tx') and e['x'] + e['w'] > 98.5: print('!! tràn', ten, text_of(e))
def doi(ten, nhan, ins, items):
    s = hai_dong(BT(ten), nhan, ins, items); s['els'] = [e for e in s['els'] if 'góc' not in e['n'].lower()]; out.append(s)
def dich(ten, items): doi(ten, '翻译', 'Dịch sang tiếng Trung (bấm để xem đáp án).', items)
def sua(ten, items): doi(ten, '改错句', 'Tìm chỗ sai và sửa lại câu (bấm để xem đáp án).', items)
def xep(ten, items): out.append(order_slide(BT(ten), items, grammar=False))
def vitri(ten, items): out.append(dat_vi_tri(BT(ten), items))
def chon(ten, qs, ins='Bấm chọn đáp án đúng.'):
    s = base(BT(ten), 'sc', tabs=False); s['steps'] = []; instr(s, '选一选', ins)
    top = 27.0; gap = 1.5; bh = (92.0 - top - gap * (len(qs) - 1)) / len(qs)
    for k, (q, opts, ans) in enumerate(qs):
        y = top + k * (bh + gap); s['els'].append(BOX(3.5, y - 0.6, 93.0, bh + 0.6, CREAM if k % 2 == 0 else '#ffffff', '#e6d3a6', 0.08, n='Khung câu'))
        s['els'].append({'id': nid('q'), 'n': 'Câu hỏi', 'x': 5.0, 'y': y + 0.7, 'w': 90.0, 'h': bh - 1.0, 'g': 'rect', 'mcq': {'q': f'{k + 1}. {q}', 'vi': '', 'opts': opts, 'ans': ans, 'sz': 4.3, 'cols': len(opts)}})
    out.append(s)
def luoi(ten, nhan, ins, cells, cols=4):
    """lưới ô: đề trên, đáp án đỏ bấm hiện dưới"""
    s = base(BT(ten), 'sc', tabs=False); s['steps'] = []; instr(s, nhan, ins)
    n = -(-len(cells) // cols); G = 1.8; W = (92.0 - G * (cols - 1)) / cols; H = (65.0 - G * (n - 1)) / n
    ps = min(38.0, min((W - 2) * 9.6 / tw(a, 1) for a, _ in cells)); as_ = min(36.0, min((W - 2) * 9.6 / tw(b, 1) for _, b in cells))
    for k, (a, b) in enumerate(cells):
        r, c = divmod(k, cols); x = 4.0 + c * (W + G); y = 27.0 + r * (H + G)
        s['els'] += [BOX(x, y, W, H, CREAM if (r + c) % 2 == 0 else '#ffffff', '#e6d3a6', 0.1, n='Ô'), T(x, y + H * 0.08, W, H * 0.4, [mau(a, ps, INK)], al='ctr', wrap=False, n='Đề'), LINE(x + W * 0.15, y + H * 0.52, W * 0.7)]
        e = T(x, y + H * 0.55, W, H * 0.38, [mau(b, as_, RED)], al='ctr', hid=True, wrap=False, n='Đáp án'); s['els'].append(e); s['steps'].append(show(e['id']))
    out.append(s)
def hoi(ten, items):
    """đặt câu hỏi cho phần in đỏ: (câu, phần đỏ, câu hỏi)"""
    doi(ten, '提问', 'Đặt câu hỏi cho phần chữ đỏ (bấm để xem đáp án).', [(a, b) for a, _, b in items]); s = out[-1]
    for a, h, _ in items:
        e = next(e for e in s['els'] if e.get('tx') and text_of(e) == a); r = e['tx']['p'][0]['runs'][0]; i = a.index(h)
        e['tx']['p'][0]['runs'] = [dict(r, t=t, c=c) for t, c in ((a[:i], INK), (h, RED), (a[i + len(h):], INK)) if t]
def so_sanh(ten, cols, loi):
    """so sánh điểm dễ nhầm: cột = (từ, công thức, khi nào dùng ('|' xuống dòng), ví dụ, [tô đỏ], nghĩa); loi = [(câu sai, câu đúng)] × 2.
    Bấm: công thức → cách dùng → ví dụ (mỗi hàng hiện cả mấy cột để đối chiếu) → câu sai → câu đúng."""
    s = base('So sánh · ' + ten, 'yf'); s['steps'] = []
    n = len(cols); G = 1.6; W = (92.0 - G * (n - 1)) / n; y0 = 16.0; H = 55.0
    zf = min(fit_sz(c[1], 24.0, W - 3, 13) for c in cols); zd = min(fit_sz(x, 21.0, W - 3, 13) for c in cols for x in c[2].split('|'))
    ze = min(fit_sz(c[3], 44.0, W - 3, 18) for c in cols)
    hang = [[], [], []]
    for k, (h, f, d, ex, hl, vi) in enumerate(cols):
        x = 4.0 + k * (W + G)
        s['els'] += [BOX(x, y0, W, H, '#ffffff', '#e6d3a6', 0.05, n='Khung cột'), BOX(x, y0, W, 11.5, LGOLD, None, 0.2, n='Nền từ'), T(x, y0, W, 11.5, [mau(h, 42.0, RED, b=1)], al='ctr', wrap=False, n='Từ')]
        a = T(x + 1, y0 + 12.5, W - 2, 8.0, [mau(f, zf, RED, b=1)], al='ctr', hid=True, wrap=False, n='Công thức')
        b = T(x + 1, y0 + 21.0, W - 2, 12.0, [mau(q, zd, BROWN2) for q in d.split('|')], al='ctr', hid=True, wrap=False, n='Cách dùng')
        c = T(x + 1, y0 + 36.0, W - 2, 17.0, [mau(ex, ze, INK, hl)], al='ctr', hid=True, wrap=False, n='Ví dụ')
        s['els'] += [LINE(x + 3, y0 + 34.0, W - 6), a, b, c]; hang[0].append(a['id']); hang[1].append(b['id']); hang[2].append(c['id'])
    s['steps'] += [show(*q) for q in hang]
    w = 45.2; zl = min(fit_sz(m + q, 28.0, w - 4, 18) for z in loi for m, q in (('✗ ', z[0]), ('✓ ', z[1])))
    for k, (sai, dung) in enumerate(loi):
        x = 4.0 + k * 46.8; s['els'].append(BOX(x, 73.0, w, 17.6, CREAM, '#e6d3a6', 0.1, n='Khung lỗi'))
        a = T(x + 2, 73.8, w - 3, 8.0, [mau('✗ ' + sai, zl, RED)], hid=True, wrap=False, n='Câu sai'); b = T(x + 2, 81.8, w - 3, 8.0, [mau('✓ ' + dung, zl, JADE)], hid=True, wrap=False, n='Câu đúng')
        s['els'] += [a, b]; s['steps'] += [show(a['id']), show(b['id'])]
    out.append(s)
def phan(so, zh, vi, ds):
    PHAN[0] = f'Phần {so}'; s = base(f'Phần {so}', 'sc', tabs=False)
    s['els'] += [IMG(M + 'nv-yaoyao.webp', 6.0, 20.0, 22.0, 70.0, valign='b', n='YAOYAO'), BOX(31.0, 30.0, 62.0, 40.0, CREAM, GOLD, 0.1, n='Khung'),
                 T(32.0, 34.0, 60.0, 13.0, [mau(zh, 48.0, RED)], al='ctr', n='Tên phần'), T(32.0, 48.0, 60.0, 7.0, vi, 27.0, BROWN2, 'Calibri', 'ctr', b=True, n='Tên tiếng Việt'),
                 T(33.0, 56.5, 58.0, 11.0, [mau(ds, 20.0, INK)], al='ctr', n='Mô tả')]
    out.append(s)


NP = ngu_phap
def muc_luc():
    out.append((cover_hsk1 if SO == '1' else cover_hsk2)('语法总结', '第一课 — 第十五课', f'Tổng hợp ngữ pháp HSK {SO}'))
    for e in out[-1]['els']:
        if e['n'] == 'Tên bài': e['tx']['p'][0]['runs'][0]['sz'] = 30.0
    s = base(f'Tổng hợp ngữ pháp HSK {SO}', 'sc', tabs=False); instr(s, '目录', f'{len(MUC)} phần · mỗi điểm: tên → công thức → ví dụ, sau mỗi nhóm có bài tập')
    for k, (z, v) in enumerate(MUC):
        c, r = divmod(k, 4); x = 4.0 + c * 46.6; y = 27.0 + r * 15.8
        s['els'] += [BOX(x, y, 45.2, 14.4, CREAM, '#e6d3a6', 0.12, n='Mục'), T(x + 1.5, y, 5.0, 14.4, str(k + 1), 36.0, GOLD, 'Calibri', 'ctr', b=True, n='Số'), T(x + 8.0, y + 1.2, 36.0, 7.0, [mau(z, 29.0, INK)], wrap=False, n='Tên mục'), T(x + 8.0, y + 8.0, 36.0, 5.0, v, 18.0, BROWN, 'Calibri', wrap=False, n='Nghĩa mục')]
    out.append(s)
def K(m, opts, fb): return dict(ask='Chọn cách nói đúng với nghĩa', m=m, opts=list(opts), fb=fb)
exec(open(os.path.join(_D, f'ngu_phap_hsk{SO}.py')).read())
out.append(tam_biet(LOI_CHUC)); finish(out)
js = open(P).read()
for f in sorted(set(re.findall(r'media/r3/([^"\\]+)', js))):
    if not os.path.exists(CB + M + f): print('!! thiếu tệp', f)
# ---------- chữ chưa học ----------
import tu_hsk1, tu_hsk2
CH = set(''.join(''.join(v) for v in tu_hsk1.BAI.values())) | set('改错句读一写翻译提问顺序词选填空连成语法总结第课基本定状疑数字间能愿动容易的和“”')
if SO == '2': CH |= set(''.join(tu_hsk2.HSK2))
src = re.sub(r"(phan|so_sanh|doi|luoi)\(.*?'", '', open(os.path.join(_D, f'ngu_phap_hsk{SO}.py')).read()); src = src[src.index('NP('):]
print('chữ ngoài bảng từ:', ''.join(sorted({c for c in src if '一' <= c <= '鿿'} - CH)))
# ---------- Lôi Đài ----------
F = ['cam', 'tao', 'kiwi', 'chuoi', 'dao', 'duahau']
for i, x in enumerate(kantu): a = x['opts'].pop(0); x['ans'] = i % 4; x['opts'].insert(x['ans'], a); x['fb'] = f"{a}　·　{x['fb']}"
def qua(p, o, fb, i):
    o = list(o); a = o.pop(0); k = (i * 3 + 1) % 4; o.insert(k, a); assert len(set(o)) == 4, o; return a, o, k
qie = []; ch = []
for i, (p, o, fb) in enumerate(qs): a, o, k = qua(p, o, fb, i); qie.append({'prompt': p.replace('___', '＿＿'), 'fruits': [{'t': t, 'f': F[(i + j) % 6]} for j, t in enumerate(o)], 'ans': k, 'fb': f'{a}　·　{fb}'})
for i, (p, o, fb) in enumerate(list(cauHoi) + list(qs)): assert len(set(o)) == 4, o; ch.append(dict(q=p, opts=list(o), ans=0, a=p.replace('___', o[0]), fb=fb))
def Z(t, a, fb): t = t.split('/'); b = next(i for i, x in enumerate(t) if x[0] == '*'); t[b] = t[b][1:]; return dict(t=t, bad=b, a=a, fb=fb)
LD = {'onTap': {'hopqua': hop}, 'kantu': kantu, 'qieshuiguo': qie, 'guoqiao': [{'tiles': t, 'vi': v} for t, v in qiao], 'zhaocuo': [Z(*z) for z in zc], 'fenlei': [dict(ask=a, bs=b, items=c) for a, b, c in fenlei],
      'lianlian': [dict(ask=a, pairs=[list(x) for x in b]) for a, b in lianlian], 'cauHoi': ch, 'dungSai': [dict(q=q, ok=bool(ok), a=a or q, fb=fb) for q, ok, a, fb in [(x + ('',))[:4] for x in dungSai]], 'tiaozhan': [{'c': c, 'qs': [{'q': q, 'a': a} for q, a in L]} for c, L in tiaozhan],
      'lopHoc': ['longzhou', 'tiaozhan', 'zhaocuo', 'fenlei', 'lianlian', 'kantu', 'qieshuiguo', 'guoqiao', 'chuangguan', 'duicuo', 'bahe'], 'duNghe': ['nhinhinh', 'dientu', 'xepcau']}
for x in LD['guoqiao']: assert len(x['tiles']) == 4, x
d = {'lesson': 'r3', 'title': f'语法总结 · Tổng hợp ngữ pháp HSK {SO}', 'loiDai': LD, 'giangDuong': {'source': f'Tổng hợp ngữ pháp HSK {SO} (tools/dung_slides_r3.py)', 'slides': 'slides-r3.json'}}
json.dump(d, open(CB + 'r3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
ix = json.load(open(CB + 'index.json', encoding='utf-8')); ix['lessons']['r3'] = {'title': d['title'], 'file': 'r3.json'}; json.dump(ix, open(CB + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(BK_, len(out), 'slide')
