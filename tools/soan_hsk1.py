"""Hàm chung ghi content/hsk-1/N.json (từ vựng, Cẩm Nang, Lôi Đài, BTVN) + index.json cho HSK 1 (từ Bài 3, 22/12/2026).
Đáp án đúng viết ĐẦU TIÊN trong mọi danh sách lựa chọn, hàm tự dời vị trí; phiên âm tự sinh (tools/lex_hsk1.py)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem
from lex_hsk1 import py, LA
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-1/'
N = 0; W = {}; _c = [0]
QUA = ['cam', 'tao', 'kiwi', 'chuoi', 'dao', 'duahau']


def tu_vung(n, rows):
    """rows: (chữ, phiên âm, nghĩa, khoá âm, câu ví dụ)"""
    global N
    N = n
    for k in range(1, n):
        f = C + f'{k}.json'
        if os.path.exists(f):
            for v in json.load(open(f))['vocab']: W[v['h']] = (v['p'], v['m'], v['a'], k)
    for h, p, m, a, _ in rows: W[h] = (p, m, f'media/{n}/w-{a}.mp3', n)
    return [{'h': h, 'p': p, 'm': m, 'a': f'media/{n}/w-{a}.mp3'} for h, p, m, a, _ in rows]


def _doi(o):
    a = [2, 0, 3, 1, 0, 2, 1, 3][_c[0] % 8] % len(o); _c[0] += 1
    o = list(o); x = o.pop(0); o.insert(a, x); return o, a


def kt(w, *sai, img=None):
    """nhìn hình chọn từ (ảnh h-… của từ); img=False → cho nghĩa thay hình (kèm số bài nếu là từ cũ)"""
    p, m, a, bai = W[w]; o, k = _doi([w] + list(sai)); d = {}
    f = img or f'media/{bai}/h-' + os.path.basename(a)[2:-4] + '.webp'
    if img is False or not os.path.exists(C + f): d['m'] = m + (f' (Bài {bai})' if bai != N else '')
    else: d['img'] = 'content/hsk-1/' + f
    d.update(opts=o, ans=k, fb=(f'Ôn Bài {bai} · ' if bai != N else '') + f'{w}  {p} · {m}'); return d


def cq(prompt, opts, fb):
    """chém quả"""
    o, k = _doi(opts); i = _c[0]
    return {'prompt': prompt, 'fruits': [{'t': t, 'f': QUA[(i + j) % 6]} for j, t in enumerate(o)], 'ans': k, 'fb': fb}


def qc(tiles, cau, vi):
    """qua cầu: ≤4 thẻ, mỗi thẻ ≤3 chữ"""
    assert len(tiles) <= 4 and all(len(t) <= 3 for t in tiles) and ''.join(tiles) == re.sub('[，。？！]', '', cau), (tiles, cau)
    return {'tiles': tiles, 'p': py(cau), 'vi': vi}


def hop(k, q, a, **kw):
    if 'opts' in kw: kw['opts'], _ = _doi(kw['opts'])
    return dict(k=k, q=q, a=a, ap=kw.pop('ap', None) or py(a), **kw)


def ghi(title, nguon, vocab, rows, gram, keys, hopqua, kantu, chem, qua_cau, parts, bo=(), extra=None):
    d = {'lesson': str(N), 'title': title, 'giangDuong': {'source': nguon, 'slides': f'slides-{N}.json'}, 'vocab': vocab,
         'camNang': {'vocab': [[h, p, m, ex] for h, p, m, _, ex in rows], 'gram': gram, 'keys': keys},
         'loiDai': {'onTap': {'hopqua': hopqua}, 'kantu': kantu, 'qieshuiguo': chem, 'guoqiao': qua_cau}, 'homework': {'parts': parts}}
    if extra: d['loiDai']['onTap'].update(extra)
    assert len(hopqua) == 4
    sx = lambda t: re.sub('|'.join(['……', '阮文安'] + list(bo)), '|', t)
    for t in [r[4] for r in rows] + [g['fb'] for g in chem] + [''.join(g['tiles']) for g in qua_cau] + [e[0] for g in gram for e in g['ex']]:
        if kiem(sx(t), N + 1): print('!! vượt từ:', t, kiem(sx(t), N + 1))
    for h in hopqua:
        if kiem(sx(re.sub(r'\(.*?\)', '', h['a'])), N): print('!! hộp quà vượt bài trước:', h['a'], kiem(sx(h['a']), N))
    n = 0
    for p in parts:
        for it in p['items']: n += 1; it['id'] = f'q{n}'
    for v in vocab: assert os.path.exists(C + v['a']), v['a']
    if LA: print('Chữ đọc bằng pypinyin (kiểm tay):', ' '.join(sorted(LA)))
    json.dump(d, open(C + f'{N}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    idx = json.load(open(C + 'index.json', encoding='utf-8')); Ls = idx.setdefault('lessons', {})
    Ls[str(N)] = {'title': title, 'file': f'{N}.json'}
    idx['lessons'] = dict(sorted(Ls.items(), key=lambda kv: (len(kv[0]), kv[0])))
    json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{N}.json: {len(vocab)} từ, BTVN {n} câu')
