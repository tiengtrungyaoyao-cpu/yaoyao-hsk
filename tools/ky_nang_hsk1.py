"""Hàm chung soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử cho HSK 1 (từ Bài 3, 22/12/2026) → content/hsk-1/skills-N.json.
from ky_nang_hsk1 import *; bat_dau(N, cast) ; dựng các gian bằng các hàm dưới; ket_thuc({...}).
Quy ước: phương án ĐÚNG luôn viết ĐẦU TIÊN, hàm tự dời vị trí đáp án cho đa dạng; phiên âm tự sinh từ tools/lex_hsk1.py (in ra chữ không có trong từ điển để kiểm tay);
từ không phải của bài thì tự lấy âm sách của bài cũ. ket_thuc() báo từ vượt bài và ảnh/âm thiếu."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem, BAI
from lex_hsk1 import py, LEX1, LA
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-1/')
N = 0; CAST = {}; VOC = {}; _n = {}


def bat_dau(n, cast):
    global N
    N = n; CAST.update(cast)
    for k in range(1, n + 1):
        f = B + f'{k}.json'
        if os.path.exists(f):
            for v in json.load(open(f))['vocab']: VOC[v['h']] = dict(v, bai=k)
    return CAST


def nv(ten, vai, giong, img=None):
    """nhân vật: ảnh đại diện av-<tên>.webp của bài"""
    return {'img': img or f'content/hsk-1/media/{N}/av-{ten[0]}.webp', 'zh': ten[1], 'p': LEX1.get(ten[1]) or py(ten[1]), 'vi': vai, 'v': giong}


han = lambda s: bool(re.search('[一-鿿]', s)) if isinstance(s, str) else False
def L(s, t): return dict(s=s, t=t, p=py(t))
def K(f, n=None): return f'media/{n or N}/{f}.mp3'
def IMG(f, fit=True, n=None, alt=''):
    d = dict(img=f'media/{n or N}/{f}' + ('' if '.' in f else '.webp'), alt=alt)
    if fit: d['fit'] = 1
    return d
def H(tu):  # ảnh minh hoạ của một từ (h-<khoá âm>) ở bài dạy từ đó
    v = VOC[tu]; return IMG('h-' + os.path.basename(v['a'])[2:-4], n=v['bai'])
AV = lambda k: IMG('av-' + k)


def doi(opts, *khac):
    """opts[0] đúng → dời tới vị trí luân phiên"""
    n = len(opts); c = _n.get(n, 0); _n[n] = c + 1
    ans = {2: [1, 0, 0, 1], 3: [1, 0, 2, 2, 0, 1], 4: [2, 0, 3, 1, 1, 3, 0, 2]}[n]; ans = ans[c % len(ans)]
    def d(x):
        x = list(x); a = x.pop(0); x.insert(ans, a); return x
    return (d(opts), ans) + tuple(d(k) if k else None for k in khac)
def ngh(w): return VOC[w]['m']


def lw(w, *sai):
    o, a = doi([re.split(r' \(', ngh(w))[0]] + list(sai)); return dict(type='lw', w=w, opts=o, ans=a, ex=f'{w} {VOC[w]["p"]}: {ngh(w)}.')
def ltf(w, tranh=None, pic=None, ex=None):
    """nghe từ w, xem ảnh của từ `tranh` (mặc định đúng từ w)"""
    ok = tranh in (None, w)
    return dict(type='ltf', w=w, pic=pic or H(tranh or w), ans=ok, ex=ex or (f'{w} {VOC[w]["p"]}: {ngh(w)}.' if ok else f'Từ nghe là {w} ({ngh(w)}); ảnh là {tranh} ({ngh(tranh)}).'))
def lpic(s, zh, opts, ex):
    o, a = doi(opts); return dict(type='lpic', tts=[L(s, zh)], zh=zh, p=py(zh), opts=o, ans=a, ex=ex)
def mcq(q, opts, ex, zh=None, pic=None, au=None, al=None, vi=False, op=True):
    p = [py(x) for x in opts] if op and not vi and all(han(x) for x in opts) else None
    o, a, p = doi(opts, p); d = dict(type='mcq', opts=o, ans=a, ex=ex)
    for k, v in (('q', q), ('op', p), ('zh', zh), ('qp', py(zh) if zh and not vi else None), ('pic', pic), ('au', au), ('al', al or ('Nghe câu' if au else None))):
        if v: d[k] = v
    if vi: d['vi'] = 1
    return d
def chu(w, *sai): return mcq('Chữ Hán của: ' + VOC[w]['p'], [w] + list(sai), f'{w} {VOC[w]["p"]}: {ngh(w)}.', op=False)
def am(w, *sai): return mcq('Phiên âm của ' + w, [VOC[w]['p'] if w in VOC else py(w)] + list(sai), f'{w} {VOC[w]["p"] if w in VOC else py(w)}.', zh=w, vi=True)
def order(tiles, as_, ex, alt=None):
    ans = re.sub('[，。？！、]', '', as_); assert sorted(''.join(tiles)) == sorted(ans), (tiles, ans)
    d = dict(type='order', tiles=tiles, ans=ans, ap=py(as_), ex=ex); d['as'] = as_
    if alt: d['alt'] = alt
    return d
def say(zh, vi, au): return dict(type='say', zh=zh, p=py(zh), vi=vi, au=K(au))
def chat(zh, model, prefix, acc, ex): return dict(type='chat', zh=zh, p=py(zh), tts=[L('yy', zh)], model=model, mp=py(model), prefix=prefix, acc=acc, ex=ex)
def tr(vi, model, keys, ex, forbid=None):
    d = dict(type='picw', q='Dịch sang tiếng Trung: ' + vi, model=model, mp=py(model), keys=keys, ex=ex)
    if forbid: d['forbid'] = forbid
    return d
def picw(q, pic, model, keys, ex): return dict(type='picw', q=q, pic=pic, model=model, mp=py(model), keys=keys, ex=ex)
def picsay(pic, model, keys): return dict(type='picsay', pic=pic, model=model, mp=py(model), keys=keys, tts=[L('yy', model)])
def ldq(lines, opts, ex):
    o, a, p = doi(opts, [py(x) for x in opts]); return dict(type='ldq', tts=[L(*x) for x in lines], opts=o, op=p, ans=a, ex=ex)
def lfill(bank, lines, ex): return dict(type='lfill', bank=bank, tts=[dict(L(s, t), gap=g) for s, t, g in lines], ex=ex)
def passage(title, lines): return dict(type='passage', title=title, lines=[dict(s=s, t=t, p=py(t), vi=v) for s, t, v in lines])
def rtf(zh, ans, ex): return dict(type='rtf', zh=zh, p=py(zh), ans=ans, ex=ex)
def rq(zh, model, keys, ex, forbid=None):
    d = dict(type='rq', zh=zh, p=py(zh), model=model, mp=py(model), keys=keys, ex=ex)
    if forbid: d['forbid'] = forbid
    return d
def match(pairs, ex): return dict(type='match', pairs=[list(x) for x in pairs], pp=[[py(a), py(b)] for a, b in pairs], ex=ex)
def stroke(*ds): return [dict(type='stroke', ch=c, p=p, vi=v) for c, p, v in ds]
def P(t, items, note=None, k=None, go=None, hsk=None):
    d = {'t': t}
    for a, b in (('note', note), ('hsk', hsk), ('k', k), ('go', go)):
        if b: d[a] = b
    d['items'] = items; return d
def gian(cast, *parts): return dict(cast=cast, parts=list(parts)) if cast else dict(parts=list(parts))


def ket_thuc(halls, bo=()):
    """bo: tên riêng / từ cho phép ngoài bảng từ"""
    halls = dict(halls); halls.setdefault('luyen-cong', {'count': 12, 'minutes': 6})
    halls = {k: halls[k] for k in ('van-thanh', 'luan-dao', 'tang-thu', 'han-mac', 'luyen-cong', 'on-co', 'khoa-cu')}
    bad = {}
    def chk(t):
        if han(t):
            b = kiem(re.sub('|'.join(['……', '阮文安'] + list(bo)), '|', t), N + 1)
            if b: bad[t] = b
    def ton(f): assert os.path.exists(B + f), f
    for h in halls.values():
        for p in h.get('parts', []):
            for it in p['items']:
                for k in ('zh', 'model', 'w', 'as'): chk(it.get(k))
                for o in it.get('opts', []): ton(o['img']) if isinstance(o, dict) else chk(o)
                for x in it.get('tts', []) + it.get('lines', []): chk(x['t']); assert x['s'] in CAST, x['s']
                for pr in it.get('pairs', []): [chk(x) for x in pr]
                if isinstance(it.get('pic'), dict) and it['pic'].get('img'): ton(it['pic']['img'])
                if it.get('type') in ('lw', 'ltf') and VOC[it['w']]['bai'] != N: it['au'] = VOC[it['w']]['a']
                if it.get('au'): ton(it['au'])
    if bad: print('!! vượt từ đã học:', bad)
    if LA: print('Chữ đọc bằng pypinyin (kiểm tay):', ' '.join(sorted(LA)))
    json.dump({'lesson': str(N), 'cast': CAST, 'halls': halls}, open(B + f'skills-{N}.json', 'w'), ensure_ascii=False, indent=1)
    print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in halls.items()})
