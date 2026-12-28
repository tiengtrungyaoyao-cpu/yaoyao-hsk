"""Khung dựng bài YCT 2 (khu 小仙童). Mỗi bài một tệp tools/yct2/baiN.py chỉ chứa nội dung; chạy:
  python3 tools/yct2/chay.py N <thư mục tư liệu>     (tư liệu: sach/p-XX.jpg = trang sách 200 dpi, am/N-k.mp3 = băng sách tách từ PPT, fe/icons.json = @iconify-json/fluent-emoji, MIT)
Chuỗi câu viết "chữ Hán|nghĩa|ảnh"; '/' ngăn hai người nói. Phiên âm tự sinh từ TU + THEM, từ chưa học bị chặn (KeyError nêu câu)."""
import hashlib, json, os, random, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, R + '/tools')
import skills_audio as S
C = os.environ.get('YCT', '2')  # cuốn đang dựng: YCT=1 → content/yct-1, nội dung ở tools/yct1b
TD = R + ('/tools/yct1b/' if C == '1' else '/tools/yct2/')
D2 = R + f'/content/yct-{C}/'; M = D2 + 'media/'
Y1 = json.load(open(R + '/content/yct-1/on-tap.json'))['words']
TU = {}      # chữ -> (khoá, phiên âm, nghĩa, bài)
KEY = {}     # khoá -> dict từ
for k, w in Y1.items():
    if C == '1': KEY[k] = {**w, 'au': f'w/{k}.mp3'}; TU[w['h']] = TU.get(w['h']) or (k, w['p'], w['m'], w['b']); continue
    KEY[k] = {**w, 'b': 0, 'img': ('1:' + w['img'] if w['img'] and w['img'][0] not in '#@%~' else w['img']), 'au': '1:w/' + k + '.mp3'}
    TU[w['h']] = (k, w['p'], w['m'], 0)
THEM = {}    # chữ -> phiên âm (từ chức năng, cụm có biến điệu, tên riêng)
def them(s, b=0):
    for x in s.split(';'):
        if x.strip(): h, p = x.strip().split('=', 1); THEM[h] = (p, b)
if C == '2': them('''不=bù;一=yī;一个=yí ge;一口=yì kǒu;一年=yì nián;一只=yì zhī;一本=yì běn;一杯=yì bēi;一块=yí kuài;一天=yì tiān;一起=yìqǐ;这个=zhège;那个=nàge;哪个=nǎge;几个=jǐ ge;三个=sān ge;四个=sì ge;五个=wǔ ge;六个=liù ge;八个=bā ge;小=xiǎo;小猫=xiǎo māo;小狗=xiǎo gǒu;小鸟=xiǎo niǎo;小鱼=xiǎo yú;他=tā;她=tā;他们=tāmen;她们=tāmen;它=tā;它们=tāmen;你=nǐ;我=wǒ;您=nín;月月=Yuèyue;明明=Míngming;越南人=Yuènán rén;越南=Yuènán;中国=Zhōngguó;月=yuè;号=hào;点=diǎn;分=fēn;星期=xīngqī;的=de;儿=r;今天=jīntiān;明天=míngtiān;好的=hǎode;太=tài;天=tiān;人=rén;国=guó;岁=suì;吃饭=chīfàn;饭=fàn;零=líng;十一=shíyī;十二=shí'èr;二十=èrshí;五十=wǔshí;三十=sānshí;了=le;这=zhè;那=nà;弟弟=dìdi;爷爷=yéye;奶奶=nǎinai;小朋友=xiǎo péngyou''')
else:
    _S = ['', '一 yī', '二 èr', '三 sān', '四 sì', '五 wǔ', '六 liù', '七 qī', '八 bā', '九 jiǔ']
    for a in range(1, 10):
        for b in range(10):
            if a == 1 and not b: continue
            x, y, z = _S[a].split(), 0, _S[b].split() if b else ['', '']
            h = ('' if a == 1 else x[0]) + '十' + z[0]; q = ('' if a == 1 else x[1]) + 'shí' + ("'" if b == 2 else '') + z[1]; THEM[h] = (q, 5)
    them('一百=yìbǎi', 5)
PM = {'，': ', ', '。': '. ', '？': '? ', '！': '! ', '、': ', ', '：': ': ', '；': '; ', '……': '… ', '\n': '\n', '·': ' · ', '（': ' (', '）': ') ', '　': '　', '＿': '＿', '“': '“', '”': '” ', ' ': ' '}
T4 = 'àèìòùǜ'
NAY = 99
def tach(z):
    out = []; i = 0
    while i < len(z):
        if z[i:i + 2] == '……': out.append(('……', None)); i += 2; continue
        if z[i] in PM: out.append((z[i], None)); i += 1; continue
        for L in range(min(6, len(z) - i), 0, -1):
            w = z[i:i + L]
            c = [x for x in (THEM.get(w), (TU[w][1], TU[w][3]) if w in TU else None) if x]
            if c:
                p, b = min(c, key=lambda x: x[1])
                if b <= NAY: out.append((w, p)); i += L; break
        else: raise KeyError(f'Chưa học: {z[i:i+4]} trong “{z}” (bài {NAY})')
    return out
def py(z):
    a = tach(z); r = ''; hoa = True
    for i, (w, p) in enumerate(a):
        if p is None: r = r.rstrip(' ') + PM[w]; hoa = hoa or w in '。？！\n：'; continue
        if w == '不':
            nx = a[i + 1][1] if i + 1 < len(a) else None; pv = a[i - 1][0] if i else ''
            m = nx and re.match(r'[^aāáǎàeēéěèiīíǐìoōóǒòuūúǔùüǘǚǜ]*([aāáǎàeēéěèiīíǐìoōóǒòuūúǔùüǘǚǜ]+)', nx, re.I)
            p = 'bu' if nx and a[i + 1][0] == pv else 'bú' if m and any(c in T4 for c in m[1]) else 'bù'
        if w == '儿': r = r.rstrip(' ') + 'r '; continue
        r += (p[0].upper() + p[1:] if hoa else p) + ' '; hoa = False
    return re.sub(r' +', ' ', r).strip().replace(' \n', '\n')
TTS = {}
def _au(z, v):
    k = f'{B.n}/sk/' + hashlib.md5((v + z).encode()).hexdigest()[:10] + '.mp3'; TTS[k] = z; o = M + k
    if not os.path.exists(o):
        os.makedirs(os.path.dirname(o), exist_ok=True); ps = z.split('/')
        if len(ps) == 1: S.synth(z, v, o)
        else:
            t = []
            for i, x in enumerate(ps):
                q = f'{M}{B.n}/sk/_t{i}.mp3'; S.synth(x, 'F' if i % 2 == 0 else 'M2', q); t.append(q)
            S.concat(t, o); [os.remove(q) for q in t]
    return k
class B: n = 0; img = {}; cau = {}
_N = TD + 'nghia.json'  # nghĩa các câu đã dùng ở bài trước, khỏi gõ lại
NHO = json.load(open(_N)) if os.path.exists(_N) else {}
import atexit; atexit.register(lambda: json.dump(NHO, open(_N, 'w'), ensure_ascii=False, indent=0))
VO = ['F', 'M2', 'F2']
def c(s, v=None):
    """'chữ|nghĩa|ảnh' → câu (đã khai ở băng sách thì dùng âm sách)"""
    if isinstance(s, dict): return s
    a = s.split('|'); z = a[0]; vi = a[1] if len(a) > 1 else ''
    if z in B.cau: r = dict(B.cau[z]); r['vi'] = vi or r['vi']; NHO[z] = r['vi']; return r
    vi = vi or NHO.get(z, '') or ('/' in z and all(x in NHO for x in z.split('/')) and '/'.join(NHO[x] for x in z.split('/'))); assert vi, z; NHO[z] = vi
    zz = z.replace('/', '\n'); v = v or VO[int(hashlib.md5(z.encode()).hexdigest(), 16) % 3]
    return {'zh': zz, 'py': py(zz), 'vi': vi.replace('/', '\n'), 'au': _au(z, v)}
def anh(s): a = s.split('|'); return ref(a[2]) if len(a) > 2 else ''
def ref(x):
    """khoá từ → ảnh của từ; '#@%~' giữ nguyên; tên ảnh của bài → 'N-tên'"""
    x = x.strip()
    if not x or x[0] in '#@%~' or x.startswith('1:'): return x
    if x in B.img: return f'{B.n}-{x}'
    if x in KEY and KEY[x]['img']: return KEY[x]['img']
    if os.path.exists(f'{M}img/{x}.webp') or re.match(r'\d+-', x): return x
    raise KeyError('Thiếu ảnh ' + x)
def w(k): x = KEY[k]; return {'zh': x['h'], 'py': x['p'], 'vi': x['m'], 'au': x['au']}
def cat(src, a, b, out):
    out = M + out; os.makedirs(os.path.dirname(out), exist_ok=True); d = b - a + .24
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{max(0, a - .1):.2f}', '-t', f'{d:.2f}', '-i', src, '-af', f'afade=t=in:d=0.03,afade=t=out:st={d - .06:.2f}:d=0.06,loudnorm=I=-17:TP=-2', '-ac', '1', '-ar', '44100', '-b:a', '64k', out], check=True)
