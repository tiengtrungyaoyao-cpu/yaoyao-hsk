"""python3 tools/yct2/chay.py <N[,N…]|all> <thư mục tư liệu>  → content/yct-2/N.json, tu.json, index.json"""
import glob, importlib, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
if os.environ.get('YCT') == '1': sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../yct1b')
import khung as K, hinh
from khung import c, w, ref, anh, KEY, TU, D2, M
TL = os.path.abspath(sys.argv[2]); OUT = {}
os.makedirs(M + 'img', exist_ok=True)
TEN = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二']
def tr(t): a = (t.split('|') + ['', ''])[:3]; return a
def lua(n, o, ok0=0):
    """đáp án đúng viết đầu tiên → dời chỗ theo thứ tự câu"""
    j = (n * 2 + 1) % len(o); o = list(o); d = o.pop(0); o.insert(j, d); return o, j
def dung(n):
    m = importlib.import_module(f'bai{n}'); K.B.n = n; K.B.cau = {}; K.B.img = m.IMG; K.NAY = n; K.TTS.clear()
    for ln in filter(None, m.TU.strip().split('\n')):  # khoá chữ phiên_âm nghĩa ảnh(khoá/tên/-) [a b]
        a = ln.split(' '); k, h, p, v, im = a[:5]; p = p.replace('_', ' '); v = v.replace('_', ' ')
        assert k not in KEY, k
        TU[h] = (k, p, v, n); x = {'h': h, 'p': p, 'm': v, 'b': n, 'img': '' if im == '-' else im}
        if len(a) > 5: K.cat(f'{TL}/am/{n}-{a[7] if len(a) > 7 else 1}.mp3', float(a[5]), float(a[6]), f'w/{k}.mp3'); x['au'] = f'w/{k}.mp3'
        KEY[k] = x
    K.them(m.THEM, n)
    print(n, 'ảnh mới:', hinh.ve({f'{n}-{k}': v for k, v in m.IMG.items()}, TL, M + 'img/'))
    for k, v in getattr(m, 'ANH_CU', {}).items(): KEY[k]['img'] = KEY[k]['img'] or ref(v)  # từ cũ chưa có ảnh
    MOI = [k for k in KEY if KEY[k]['b'] == n]
    for k in MOI:
        x = KEY[k]; x['img'] = ref(x['img']) if x['img'] else ''
        if 'au' not in x: x['au'] = K._au(x['h'] + '。', 'F')
    if SO_TU: return
    for ln in filter(None, m.BANG.strip().split('\n')):  # tệp a b chữ|nghĩa   (chữ có / = nhiều lời)
        f, a, b, s = ln.split(' ', 3); z, v = s.split('|'); zz = z.replace('/', '\n'); o = f'{n}/s/{f}-{a.replace(".", "_")}.mp3'
        if f != '0' and not os.path.exists(M + o): K.cat(f'{TL}/am/{n}-{f}.mp3', float(a), float(b), o)
        K.B.cau[z] = {'zh': zz, 'py': K.py(zz), 'vi': v.replace('/', '\n'), 'au': o}
    sl = [{'k': 'bia', 'zh': m.TEN, 'py': K.py(m.TEN), 'vi': m.VI, 'so': f'第{TEN[n]}课', 'img': ref(m.BIA)},
          {'k': 'muctieu', 'o': [[ref(a), b] for a, b in m.MUCTIEU]},
          *[{'k': 'talk', 't': ['复习', 'fùxí', 'Ôn bài cũ'], 'o': [{'img': ref(i), 'q': c(q, 'F'), 'a': c(a, 'M2')} for i, q, a in m.ON]}] * bool(m.ON),
          {'k': 'cards', 't': ['热身', 'rèshēn', 'Bấm tranh xem là gì?'], 'w': m.KHOI, 'n': min(6, len(m.KHOI)) if len(m.KHOI) <= 6 else (len(m.KHOI) + 1) // 2}]
    vd = []; day = []
    for s in m.BAI:
        t = s[0]
        if t == 'tu': day.append(s[1]); v = [c(x) for x in s[2:]]; sl.append({'k': 'tu', 'w': s[1], 'vd': v}); vd += [(x, anh(y) or KEY[s[1]]['img']) for x, y in zip(v, s[2:])]
        elif t == 'mr': sl.append({'k': 'cards', 't': tr(s[1]), 'w': s[2], 'n': len(s[2]) if len(s[2]) < 5 else (len(s[2]) + 1) // 2})
        elif t == 'thay':  # tiêu đề, câu hỏi, mẫu 'chữ {}|nghĩa {}', [khoá | (khoá ảnh, chữ, nghĩa)]
            z, v = s[3].split('|'); o = []
            for x in s[4]:
                k, h, g = x if isinstance(x, tuple) else (x, KEY[x]['h'], KEY[x]['m']); o.append({'img': k if k in KEY else ref(k), 's': c(z.replace('{}', h) + '|' + v.replace('{}', g))})
            sl.append({'k': 'thay', 't': tr(s[1]), 'q': c(s[2]), 'o': o, 'mau': [z.replace('{}', '＿＿'), '']}); vd += [(x['s'], KEY[x['img']]['img'] if x['img'] in KEY else x['img']) for x in o]
        elif t == 'bk':  # số, ảnh, [câu], câu hỏi, [3 ảnh], …
            L = [c(x) for x in s[3]]; sl.append({'k': 'doan', 't': [f'课文{TEN[s[1]]}', 'kèwén ' + ['', 'yī', 'èr', 'sān'][s[1]], f'Bài khóa {s[1]}'], 'img': ref(s[2]), 'o': L})
            for j in range(4, len(s), 2):
                o, ok = lua(s[1] + j, s[j + 1]); sl.append({'k': 'hoi', 't': ['听后回答', '', 'Nghe bài khóa rồi trả lời'], 'nghe': [x['au'] for x in L], 's': c(s[j]), 'opts': [ref(x) for x in o], 'ok': ok})
        elif t == 'talk': sl.append({'k': 'talk', 't': tr(s[1]), 'o': [{'img': ref(i), 'q': c(q, 'F'), 'a': c(a, 'M2')} for i, q, a in s[2]]})
        elif t == 'hoi': o, ok = lua(1, s[4]); sl.append({'k': 'hoi', 't': tr(s[1]), 'nghe': [c(x)['au'] for x in s[2]], 's': c(s[3]), 'opts': [ref(x) for x in o], 'ok': ok})
        elif t == 'truyen': sl.append({'k': 'truyen', 't': tr(s[1]), 'o': [[ref(a), c(b)] for a, b in s[2]], 'n': s[3] if len(s) > 3 else 0})
        elif t == 've':
            f, a, b = s[2]; o = f'{n}/s/ve.mp3'; os.path.exists(M + o) or K.cat(f'{TL}/am/{n}-{f}.mp3', a, b, o)
            sl.append({'k': 'loi', 't': tr(s[1]), 'au': o, 'o': [[ref(i) if i else '', z.split('|')[0], K.py(z.split('|')[0]), z.split('|')[1]] for i, z in s[3]]})
    R = random.Random(n); x = getattr(m, 'ONTU', None) or list(dict.fromkeys(day))
    noi = [[c(a), c(b)] for a, b in m.NOI]
    cq = [{'t': z[0].split(' '), 's': c(z[0].replace(' ', '') + '|' + z[1])} for z in [s.split('|') for s in m.XEP]]
    on = R.sample(x, len(x)); hang = lambda L: len(L) if len(L) <= 5 else (len(L) + 1) // 2
    i = next(j for j, s in enumerate(sl) if s['k'] in ('truyen', 'loi')) if any(s['k'] in ('truyen', 'loi') for s in sl) else len(sl)
    sl[i:i] = [{'k': 'cards', 't': ['生词', 'shēngcí', 'Nhìn tranh đọc từ'], 'w': on, 'n': hang(on)}, {'k': 'noi', 't': ['连一连', 'lián yi lián', 'Nối câu hỏi với câu trả lời'], 'o': noi, 'tt': [[1, 0], [2, 0, 1]][len(noi) - 2]}]
    sl += [{'k': 'xep', 't': ['连词成句', '', 'Bấm chữ theo đúng thứ tự'], 'o': cq[:4]}, {'k': 'cards', 't': ['总结', 'zǒngjié', 'Hôm nay con đã học'], 'w': x, 'n': hang(x), 'mo': 1}, {'k': 'ket'}]
    tf = lambda s, i, ok: {'k': 'tf', 's': s, 'img': i, 'ok': ok}
    def tranh(s, q):  # 'câu|nghĩa', [ảnh đúng, …]
        o, ok = lua(q, s[1]); return {'k': 'pic', 's': c(s[0]), 'opts': [ref(y) for y in o], 'ok': ok}
    noun = m.NOUN; hinhtu = [k for k in x if KEY[k]['img']]
    sai = lambda k: KEY[R.choice([y for y in noun if KEY[y]['img'] != KEY[k]['img']])]['img']
    vd += [(c(y), anh(y)) for y in getattr(m, 'VD', [])]
    vs = [v for v in vd if v[1]]; R.shuffle(vs); ks = R.sample(hinhtu, min(5, len(hinhtu)))
    ngh = [tf(w(ks[0]), KEY[ks[0]]['img'], 1), tf(w(ks[1]), sai(ks[1]), 0)] + [tf(v[0], v[1], 1) for v in vs[:1]] + [tf(vs[1][0], next(y[1] for y in vs[2:] + vs[:1] if y[1] != vs[1][1]), 0)] + [tranh(s, q) for q, s in enumerate(m.NGHE)]
    th = []; te = m.TEST
    if te.get('tf'): th.append({'t': 'Nghe · Đúng hay sai', 'vi': 'dungsai', 'items': [tf(c(s), ref(i), ok) for s, i, ok in te['tf']]})
    if te.get('chon'): th.append({'t': 'Nghe · Chọn chữ', 'vi': 'chonchu', 'items': [{'k': 'ltxt', 's': c(s), 'opts': [[y, K.py(y).rstrip('.')] for y in z[0]], 'ok': z[1]} for s, z in [(s, lua(q, o)) for q, (s, o) in enumerate(te['chon'])]]})
    th.append({'t': 'Nghe · Chọn tranh', 'vi': 'chontranh', 'items': [{'k': 'pic', 's': c(s), 'opts': [ref(y) for y in o], 'ok': ok} for s, o, ok in te.get('nghe', [])] + [tranh(s, q + 1) for q, s in enumerate(m.THEMNGHE)]})
    rs = [v for v in vs if '\n' not in v[0]['zh']][2:]; k2 = ks[2:4]
    th.append({'t': 'Đọc · Đúng hay sai', 'vi': 'docdungsai', 'items': [{'k': 'rtf', 's': {y: s[y] for y in ('zh', 'py', 'vi')}, 'img': i, 'ok': ok} for s, i, ok in ([(c(a), ref(b), o) for a, b, o in te['rtf']] if te.get('rtf') else [(w(k2[0]), KEY[k2[0]]['img'], 1), (w(k2[1]), sai(k2[1]), 0), (rs[0][0], next(y[1] for y in rs[1:] if y[1] != rs[0][1]), 0), (rs[1][0], rs[1][1], 1)])]})
    if te.get('tranh'): th.append({'t': 'Đọc · Chọn tranh', 'vi': 'doctranh', 'items': [{'k': 'rpic', 's': {y: z[y] for y in ('zh', 'py', 'vi')}, 'opts': [ref(y) for y in te['tranh'][0]], 'ok': ok} for z, ok in [(c(s), ok) for s, ok in te['tranh'][1]]]})
    if te.get('dien'):
        o = [[y, K.py(y).rstrip('.').lower()] for y in te['dien'][0]]; it = []
        for s, ok, *hi in te['dien'][1]: z, v = s.split('|'); z = z.replace('/', '\n'); it.append({'k': 'fill', **({'img': ref(hi[0])} if hi else {}), 's': {'zh': z, 'py': K.py(z), 'vi': v.replace('/', '\n')}, 'opts': o, 'ok': ok})
        th.append({'t': 'Đọc · Chọn từ điền vào chỗ trống', 'vi': 'dientu', 'items': it})
    if te.get('dap'):
        o = [[y, K.py(y)] for y in te['dap'][0]]; th.append({'t': 'Đọc · Chọn câu trả lời', 'vi': 'choncau', 'items': [{'k': 'fill', 's': {y: z[y] for y in ('zh', 'py', 'vi')}, 'opts': o, 'ok': ok} for z, ok in [(c(s), ok) for s, ok in te['dap'][1]]]})
    theo = [{'s': c(s), 'img': anh(s) or ref(i)} for i, s in m.THEO]
    kn = [{'q': c(q, 'F'), 'a': c(a, 'M2'), 'keys': k, 'img': ref(i)} for i, q, a, k in m.KHAU]
    hop = [{'k': k, **({'img': ref(i)} if i else {}), 'q': q, **({'qp': K.py(q)} if '一' <= q[0] <= '鿿' else {}), 'a': a, 'ap': K.py(a) if '一' <= a[0] <= '鿿' else e} for k, i, q, a, e in m.HOP]
    d = {'title': m.TEN, 'vi': f'Bài {n} · {m.VI}', 'slides': sl, 'games': m.GAMES, 'tv': m.TV + [k for k in MOI if k not in m.TV], 'noun': noun, 'cauqua': [{'t': q['t'], 's': q['s']} for q in cq], 'khac': [list(z) for z in m.KHAC], 'viet': list(m.VIET), 'nghe': ngh, 'theo': theo, 'khaungu': kn, 'thi': th, 'dai': {'games': m.DAI, 'hop': hop, 'matthan': {'w': m.MAT}, **({'nhahang': {**m.NHAHANG, 'loi': [c(s) for s in m.NHAHANG['loi']]}} if hasattr(m, 'NHAHANG') else {})}, 'btvn': m.BTVN}
    if hasattr(m, 'GOI'): d['goimon'] = [{'s': c(s), 'ok': k, 'be': ref(b)} for s, k, b in m.GOI]
    if hasattr(m, 'GOI'): d['mon'] = list(dict.fromkeys([k for _, k, _ in m.GOI] + m.MAT + ['niunai', 'shui']))
    if hasattr(m, 'NHA'): d['houses'] = m.NHA[0]; d['sort'] = [[k, i] for i, L in enumerate(m.NHA[1]) for k in L]
    need = [y for z in d['noun'] + d['tv'] + [k for q in d['khac'] for k in q[0]] + m.MAT for y in [z]]; bad = [y for y in need if y not in KEY]; assert not bad, bad
    assert all(KEY[y]['img'] for y in d['noun']), [y for y in d['noun'] if not KEY[y]['img']]
    json.dump(d, open(D2 + f'{n}.json', 'w'), ensure_ascii=False, indent=1)
    sk = f'{M}{n}/sk/'
    dung_ = {k.split('/')[-1] for k in K.TTS}
    os.makedirs(sk, exist_ok=True)
    for f in os.listdir(sk):
        if f not in dung_: os.remove(sk + f)
    OUT.update(K.TTS); print(f'Bài {n}: {len(sl)} slide, kiểm tra {sum(len(p["items"]) for p in th)} câu, {len(K.TTS)} câu đọc máy')
CO = sorted(int(os.path.basename(f)[3:-3]) for f in glob.glob(K.TD + 'bai*.py'))
LAM = CO if sys.argv[1] == 'all' else [int(x) for x in sys.argv[1].split(',')]
for n in CO:
    if n > max(LAM): break
    SO_TU = n not in LAM; dung(n)
cu = json.load(open(D2 + 'tu.json')) if os.path.exists(D2 + 'tu.json') else {}
json.dump({**{k: v for k, v in cu.items() if v['b'] > max(LAM) and k not in KEY}, **KEY}, open(D2 + 'tu.json', 'w'), ensure_ascii=False)
json.dump(OUT, open(TL + '/tts.json', 'w'), ensure_ascii=False)
