"""Phiên âm từng chữ cho phần chấm nói (phatam.js). Chạy sau khi soạn/sửa skills-N.json:
     python3 tools/phat_am.py            (mọi cuốn trong content/)
Ghi content/<cuốn>/phat-am.json: {"câu": [["chữ","shi4"], …]} và lib/phatam/chu.json (chữ → âm mặc định, dùng khi câu chưa có trong bảng).
Âm tiết ghi kiểu ni3; thanh khác cũng được chấp nhận viết liền sau: hao32 = thanh 3 hoặc 2 (biến điệu), xi51 = nhẹ hoặc thanh 1.
Phiên âm lấy theo trường p/mp đã soạn trong bài; không có thì pypinyin. 儿 cuốn lưỡi (这儿, 面条儿) không chấm riêng."""
import json, glob, os, re, unicodedata
from pypinyin import pinyin, lazy_pinyin, Style, load_phrases_dict
load_phrases_dict({'觉得': [['jué'], ['de']], '长得': [['zhǎng'], ['de']], '还是': [['hái'], ['shì']], '还有': [['hái'], ['yǒu']], '还可以': [['hái'], ['kě'], ['yǐ']], '都': [['dōu']], '东西': [['dōng'], ['xi']], '喜欢': [['xǐ'], ['huan']], '休息': [['xiū'], ['xi']]})
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MK = {'\u0304': 1, '\u0301': 2, '\u030c': 3, '\u0300': 4}
CN = '零一二三四五六七八九'


def han(c): return '\u4e00' <= c <= '\u9fff'


def so(n):
    n = int(n)
    if n < 10: return CN[n]
    if n < 100: return ('' if n // 10 == 1 else CN[n // 10]) + '十' + (CN[n % 10] if n % 10 else '')
    if n < 1000: return CN[n // 100] + '百' + ('' if n % 100 == 0 else ('零' if n % 100 < 10 else '一' if n % 100 < 20 else '') + so(n % 100))
    return ''.join(CN[int(c)] for c in str(n))


def bare(s):
    """'Nǐ hǎo' → [(chữ cái, thanh)]"""
    out = []
    for c in unicodedata.normalize('NFD', s.lower()):
        if c in MK: out[-1][1] = MK[c]
        elif c == '\u0308' and out: out[-1][0] = 'ü'
        elif c.isalpha(): out.append([c, 0])
    return out


def theo_p(chars, p):
    L = bare(p); S = ''.join(c for c, _ in L); memo = {}
    def go(k, i):
        if k == len(chars): return [] if i == len(S) else None
        if (k, i) in memo: return memo[(k, i)]
        r = None; c = chars[k]; cs = []
        for x in pinyin(c, style=Style.NORMAL, heteronym=True)[0]:
            x = x.replace('v', 'ü')
            if x not in cs: cs.append(x)
        if c == '儿': cs.append('r')
        for x in cs:
            if S.startswith(x, i):
                t = go(k + 1, i + len(x))
                if t is not None:
                    n = max([a for _, a in L[i:i + len(x)]] or [0]); r = [(x, n or 5)] + t; break
        memo[(k, i)] = r; return r
    return go(0, 0)


ERHUA = re.compile('(?<=[这那哪点玩边条事会花空味样])儿')


def lam(text, p=None):
    toks = []; i = 0
    t = re.sub(r'\s', '', text)
    while i < len(t):
        c = t[i]
        if han(c): toks.append([c, c]); i += 1
        elif c.isdigit():
            j = i
            while j < len(t) and t[j].isdigit(): j += 1
            s = t[i:j]; toks.append([s, ''.join(CN[int(x)] for x in s) if t[j:j + 1] == '年' or len(s) > 4 else so(s)]); i = j
        else: toks.append([c, '']); i += 1
    chars = ''.join(b for _, b in toks)
    if not chars: return None
    base = [re.match(r'([a-zü]+)(\d?)', x.replace('v', 'ü')).groups() for x in lazy_pinyin(chars, style=Style.TONE3, neutral_tone_with_five=True)]
    base = [(a, int(b or 5)) for a, b in base]
    P = theo_p(chars, p) if p else None
    if P is None: P = base
    er = {m.start() for m in ERHUA.finditer(chars)}
    out = []
    for k, (s, n) in enumerate(P):
        c = chars[k]
        if s == 'r' or (c == '儿' and k in er): out.append(''); continue
        ns = [n]; dic = int((re.search(r'\d', lazy_pinyin(c, style=Style.TONE3, neutral_tone_with_five=True)[0]) or [5])[0])
        if n == 5 and dic != 5: ns.append(dic)
        if base[k][0] == s and base[k][1] not in ns: ns.append(base[k][1])
        nx = P[k + 1][1] if k + 1 < len(P) else 0
        if n == 3 and nx == 3: ns = [3, 2]
        if c == '不': ns = [2, 5] if nx == 4 else [4, 5]
        if c == '一' and nx: ns = [2, 1, 5] if nx == 4 else [4, 1, 5]
        if c == '个' and k: ns = [5, 4]
        if c in '边们子头' and k and n != 5 and c != '头': ns.append(5)
        out.append(s + ''.join(map(str, dict.fromkeys(ns))))
    res = []; q = 0
    for d, b in toks:
        x = ' '.join(z for z in out[q:q + len(b)] if z); q += len(b); res.append([d, x])
    return res


def gom(o, out):
    """gom mọi câu mà học viên có thể phải nói"""
    if isinstance(o, dict):
        ty = o.get('type')
        if ty == 'say': out.append((o['zh'], o.get('p')))
        if ty == 'passage': out.extend((l['t'], l.get('p')) for l in o['lines'])
        if ty in ('chat', 'ask', 'picsay'):
            ms = re.split(r'\s*/\s*', o.get('model', '')); ps = re.split(r'\s*/\s*', o.get('mp') or '')
            out.extend((m, ps[i] if len(ps) == len(ms) else None) for i, m in enumerate(ms))
            out.extend((a, None) for a in o.get('acc', []) + o.get('prefix', []))
            if ty == 'chat' and o.get('zh'): out.append((o['zh'], o.get('p')))
            for g in o.get('keys', []): out.extend((a, None) for a in ([g] if isinstance(g, str) else g))
        for v in o.values(): gom(v, out)
    elif isinstance(o, list):
        for v in o: gom(v, out)


def chinh():
    chu = set()
    for d in sorted(glob.glob(os.path.join(ROOT, 'content', '*'))):
        M = {}
        for f in sorted(glob.glob(d + '/skills-*.json')):
            L = []; gom(json.load(open(f, encoding='utf-8')), L)
            for t, p in L:
                if t and (t not in M or p):
                    r = lam(t, p)
                    if r: M[t] = r
        if os.path.basename(d).startswith('yct'):
            def y(o):
                if isinstance(o, dict):
                    if isinstance(o.get('zh'), str) and isinstance(o.get('py'), str) and len(o['zh']) <= 30:
                        r = lam(o['zh'], o['py']);
                        if r: M[o['zh']] = r
                    for v in o.values(): y(v)
                elif isinstance(o, list):
                    for v in o: y(v)
            for f in glob.glob(d + '/*.json'):
                if not f.endswith(('index.json', 'phat-am.json')): y(json.load(open(f, encoding='utf-8')))
        if not M: continue
        json.dump(M, open(d + '/phat-am.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        for r in M.values(): chu |= {c for a, _ in r for c in a if han(c)}
        print(os.path.basename(d), len(M), 'câu')
    for f in glob.glob(os.path.join(ROOT, 'content', '*', '[0-9x]*.json')): chu |= {c for c in open(f, encoding='utf-8').read() if han(c)}
    D = {}
    for c in sorted(chu):
        x = lazy_pinyin(c, style=Style.TONE3, neutral_tone_with_five=True)[0].replace('v', 'ü'); D[c] = x
    D.update({'的': 'de5', '了': 'le5', '得': 'de5', '还': 'hai2', '都': 'dou1', '着': 'zhe5', '吗': 'ma5', '吧': 'ba5', '呢': 'ne5'})
    json.dump(D, open(os.path.join(ROOT, 'lib/phatam/chu.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))


if __name__ == '__main__': chinh()
