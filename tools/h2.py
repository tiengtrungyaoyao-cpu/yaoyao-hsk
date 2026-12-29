"""Khung dựng TRỌN một bài HSK 2 (từ Bài 10) / HSK 3 từ MỘT tệp nội dung tools/noi_dung/<cuốn>-<bài>.py.
Chạy: python3 tools/h2.py hsk-2 10 [am anh slide noi soan kynang btvn]   (không ghi bước = làm hết theo thứ tự).
Tệp nội dung chỉ khai báo dữ liệu + lambda (xem hsk-2-10.py làm mẫu); phiên âm, ví dụ nhiễu, thẻ lật, nối từ, vị trí đáp án… tự sinh."""
import sys, os, re, json, glob, random, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); ROOT = os.path.dirname(HERE) + '/'
SACH, K = sys.argv[1], sys.argv[2]; BUOC = sys.argv[3:] or ['am', 'anh', 'slide', 'noi', 'soan', 'kynang', 'btvn']
H3 = SACH == 'hsk-3'; BAI = int(K)
C = ROOT + f'content/{SACH}/'; O = C + f'media/{K}/'; os.makedirs(O, exist_ok=True)
os.environ['YY_KEY'] = K; os.environ['YY_BOOK_DIR'] = f'content/{SACH}'
from lex_hsk2 import py, LEX
if H3: from tu_hsk3 import kiem
else: from tu_hsk2 import kiem
SRC = os.environ.get('YY_SRC', '/home/claude/h2/')   # img/<bài>/sNNN-k.png tách từ PPT bản cam
UP = '/mnt/user-data/uploads/HSK 3.0/HSK2/'
SACHNET = UP + 'PPT NEW HSK2/新HSK2教程.pdf'; LECH = 16
if H3: SRC = os.environ.get('YY_SRC', '/home/claude/h3/'); SACHNET = SRC + 'sach.pdf'; LECH = 12   # tư liệu HSK 3: img, sach.pdf, mp/MP3 GIÁO TRÌNH NEW HSK3 3.0/N-k.mp3
G = {}
def nap(them=None):
    g = dict(them or {}); exec(compile(open(HERE + f'/noi_dung/{SACH}-{K}.py').read(), f'{SACH}-{K}.py', 'exec'), g); return g
D = nap(); V = D['V']; TM = D['TM']; ALLW = [w for t in TM for w in t]; GIANG = [w for t in D.get('GIANG', TM) for w in t]
for h in V: LEX[h] = V[h][0]
CJK = re.compile('[一-鿿]')
def khoa(h): return V[h][3]
def wbai(t):   # chữ nào vượt từ đã học
    return kiem(t, BAI, None)
rnd = random.Random(BAI * 7 + 3)

def TUCU():
    """mọi từ đã học của cuốn (bài trước): h → (py, nghĩa, âm, bài)"""
    r = {}
    for b in range(1, BAI):
        f = C + f'{b}.json'
        if os.path.exists(f):
            for v in json.load(open(f))['vocab']: r[v['h']] = (v['p'], v['m'], v['a'], b)
    return r

def tach_dong(z, mx=13):
    """lời thoại → các dòng ngắn (cắt ở dấu câu, dài quá thì cắt giữa theo từ)"""
    if '|' in z: return z.split('|')
    if len(z) <= mx + 1: return [z]
    p = [x for x in re.split(r'(?<=[，。？！；])(?![”])', z) if x]; out = []
    for x in p:
        if out and len(out[-1]) + len(x) <= mx: out[-1] += x
        elif len(x) > mx + 1:
            from lex_hsk2 import tach
            a = ''; half = max(6, len(x) // 2)
            for w, _ in tach(x):
                if len(a) >= half and w not in '，。？！的了呢吗吧啊”': break
                a += w
            out += [a, x[len(a):]] if len(x) - len(a) > 1 else [x]
        else: out.append(x)
    return out
def chia_vi(v, n):
    if '|' in v and v.count('|') == n - 1: return v.split('|')
    v = v.replace('|', ' ')
    if n == 1: return [v]
    ws = v.split(); L = len(v) / n; out = ['']
    for w in ws:
        if len(out[-1]) >= L - 2 and len(out) < n: out.append('')
        out[-1] = (out[-1] + ' ' + w).strip()
    return out + [' '] * (n - len(out))
def py_dong(ds):
    r = []; dau = True
    for x in ds: r.append(py(x, cap=dau)); dau = x[-1:] in '。？！'
    return r

# ================= ÂM =================
def am():
    import chuan_bi_hsk2 as cb
    cb.C = C
    from cat_am_hsk1 import CatAm
    c = CatAm(K, D.get('AM_DIR', SRC + 'mp/MP3 GIÁO TRÌNH NEW HSK3 3.0' if H3 else UP + 'MP3 GIÁO TRÌNH NEW HSK2 3.0')); f = lambda i: f'{K}-{i}'
    for i, bk in enumerate(D['BK']): c.thoai(f(2 * i + 1), f'k{i + 1}', [x[1] if len(x) == 3 else x[0] for x in (l for l in bk['loi'])]) if bk.get('am', True) else None
    for i, t in enumerate(TM):
        if t: c.tu(D.get('TM_AM', {}).get(i + 1, f(2 * i + 2)), f'tm{i + 1}', [(h, khoa(h)) for h in t])
    for a, (ng, t0, t1) in D.get('CAT_TAY', {}).items(): cb.cut(K, f'{c.src}/{ng}.mp3', t0, t1, a, 0.1)   # cắt tay câu máy tách nhầm
    for a, b in D.get('AM_THEM', {}).items(): shutil.copy(C + b, O + f'w-{a}.mp3')
    doc_may()

def doc_may():
    """từ mở rộng chưa có âm sách: đọc máy (AM_MAY = {khoá: chữ})"""
    tu = {x['h']: x['a'] for x in json.load(open(ROOT + 'content/tu-vung/tu.json'))['tu']}
    for a, z in D.get('AM_MAY', {}).items():
        p = O + f'w-{a}.mp3'
        if os.path.exists(p): continue
        if z in tu: shutil.copy(ROOT + 'content/' + tu[z], p)
        else:
            import tu_vung as tv; r = tv.may(z); shutil.copy(ROOT + 'content/' + r, p)

# ================= ẢNH =================
def anh():
    import chuan_bi_hsk2 as cb
    from PIL import Image, ImageOps
    cb.C = C
    def mo(s):
        if isinstance(s, str) and re.fullmatch(r's\d{3}-\d+', s): return Image.open(SRC + f'img/{K}/{s}.png')
        if isinstance(s, str) and re.fullmatch(r'\d+/s\d{3}-\d+', s): return Image.open(SRC + f'img/{s}.png')
        p = s if s.startswith('/') else ROOT + s
        return Image.open(p)
    for name, s in D['ANH'].items():
        if isinstance(s, tuple) and s[0] == 'GHEP':   # hai ảnh cạnh nhau
            a, b = (ImageOps.fit(mo(x).convert('RGB'), (560, 640), Image.LANCZOS) for x in s[1:3]); im = Image.new('RGB', (1150, 640), 'white'); im.paste(a, (0, 0)); im.paste(b, (590, 0))
        elif isinstance(s, tuple) and s[0] == 'E':   # biểu tượng ('E', 'rainbow' | 'a+b')
            import anh_emoji as ae; im = ae.ve(s[1], ae.NEN[len(name) * 3 % 8] if len(s) < 3 else s[2])
        elif isinstance(s, tuple):   # (nguồn, x0, y0, x1, y1) theo tỉ lệ
            im = mo(s[0]); w, h = im.size; im = im.crop((int(s[1] * w), int(s[2] * h), int(s[3] * w), int(s[4] * h)))
        else: im = mo(s)
        im = im.convert('RGBA') if im.mode in ('RGBA', 'LA', 'P') else im.convert('RGB')
        if im.width < 500: im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
        im.thumbnail((1200, 1200))
        if im.mode == 'RGBA' and im.getextrema()[3][0] == 255: im = im.convert('RGB')
        im.save(O + name + '.webp', quality=86)
    if D.get('MT'):
        tr, boxes = D['MT']; t = f'/tmp/mt-{SACH}-{K}'
        for tp in {b[4] if len(b) > 4 else tr for b in boxes}: subprocess.run(['pdftoppm', '-r', '240', '-png', '-singlefile', '-f', str(tp + D.get('LECH', LECH)), '-l', str(tp + D.get('LECH', LECH)), D.get('SACHNET', SACHNET), f'{t}-{tp}'], check=True)
        for i, b in enumerate(boxes, 1):
            im = Image.open(f'{t}-{b[4] if len(b) > 4 else tr}.png').convert('RGB'); w, h = im.size
            im = im.crop((int(b[0] * w), int(b[1] * h), int(b[2] * w), int(b[3] * h))); im.thumbnail((1100, 1100)); im.save(O + f'mt-{i}.webp', quality=88)
    for a, s in D.get('SAU_ANH', {}).items():   # ảnh lấy từ ảnh vừa làm
        im = Image.open(O + s[0] + '.webp'); w, h = im.size; im.crop((int(s[1] * w), int(s[2] * h), int(s[3] * w), int(s[4] * h))).save(O + a + '.webp', quality=88)
    for s in D.get('AV', []):
        f = next((x for x in sorted(glob.glob(ROOT + 'content/hsk-*/media/*/' + s + '.webp')) if f'/{K}/' not in x or SACH not in x), None)
        if f: shutil.copy(f, O)
        else: print('!! thiếu ảnh', s)
    ch = set(''.join(V)) | set(D.get('GIF', ''))
    cb.gifs(K, ch)
    for f in ('header.webp', 'logo.webp', 'nv-yaoyao.webp', 'nv-hong.webp', 'nv-mac.webp'): shutil.copy(ROOT + f'content/hsk-2/media/6/{f}', O)
    cb.cau_dong_luc(K, *D['CDL'])
    for h in V:
        if not os.path.exists(O + V[h][7]): print('!! thiếu ảnh từ', h, V[h][7])

# ================= SLIDE =================
def slide():
    g = {'__file__': HERE + '/hsk2_khung.py', '__name__': 'khung', 'ROOT_': ROOT}
    code = open(HERE + '/hsk2_khung.py').read()
    exec(compile(code, 'hsk2_khung.py', 'exec'), g)
    g['LEX'].update({k: v for k, v in LEX.items() if k not in g['LEX']})
    M = g['M']; MR = []
    def mr(t, img, rows, note=None):
        rs = []
        for r in rows:   # (chữ, ví dụ) hoặc (chữ, pinyin, ví dụ)
            h, p, ex = (r[0], None, r[1]) if len(r) == 2 else r
            if p is None: p = re.sub(r'\s*(\+|/|·)\s*', r' \1 ', py(h, cap=False)) if CJK.search(h) else ''
            rs.append((h, p, '', ex)); MR.append(ex)
        return g['mr_slide']('Mở rộng · ' + t, img, rs, note)
    def tn(*its, ct):   # trái nghĩa: (chữ, nghĩa, ảnh, khoá âm, ví dụ, nghĩa ví dụ)
        for x in its: MR.append(x[4])
        return g['trai_nghia']('Mở rộng · Từ trái nghĩa', [(h, py(h, cap=False), vi, a, k, vd, vv) for h, vi, a, k, vd, vv in its], ct)
    g.update(mr=mr, tn=tn, V=V, GP=lambda ten, rows: (print('!! tiêu đề dài:', ten) if len(ten) > 24 else 0, g['np_'](ten, rows))[1], DS=lambda c: g['dung_khong'](c), pyc=py)
    ps0 = g['pair_slide']
    def ps(t, k, a, b, zh, vi):
        if len(a) > 56 or len(b) > 62: print('!! luyện nói dài:', a, '|', b)
        return ps0(t, k, a, b, zh, vi)
    g['pair_slide'] = ps
    bx0 = g['boxes']
    def bx(t, sub, bs, *a, **k):
        for b in bs:
            if len(b['h']) > 15: print('!! ô ngữ pháp dài:', b['h'])
        return bx0(t, sub, bs, *a, **k)
    g['boxes'] = bx
    for bk in D['BK']:
        if len(bk['mota']) > 74: print('!! mô tả dài:', bk['mota'])
    Dg = nap(g); g.update({k: v for k, v in Dg.items() if k.isupper()}); g['V'] = V
    for h in V: g['V_MEAN'][h] = V[h][2]
    P = f'Bài {BAI - 2}–{BAI - 1}' if BAI > 2 else D.get('ON_TEN', 'HSK 2')
    g['REVIEW_TITLE'] = 'Ôn tập · 复习 ' + P
    def L(x, k): ds = tach_dong(x[1]); return dict(s=x[0], zh=ds, py=py_dong(ds), vi=chia_vi(x[2], len(ds)), a=M + k + '.mp3')
    for i, h in enumerate(GIANG):
        for z in V[h][6]:
            b = kiem(z, BAI, GIANG[:i + 1])
            if b: print('!! vượt từ:', h, z, b)
    out = []; T = D['TEN']; SO = '零一二三四五六七八九十'; so = SO[BAI] if BAI <= 10 else '十' + SO[BAI - 10]
    out.append((g['cover_hsk3'] if H3 else g['cover_hsk2'])(f'第{so}课', T[0], f'Bài {K} · ' + T[1]))
    tpy = py(T[0]); 
    out.append(g['banner'](g['B1'], BAI, T[0], tpy, T[1], M + 'nhom-bia.webp')); g['fit_titles'](out[0], out[1])
    for e in out[1]['els']:
        if g['text_of'](e) == tpy:
            r = e['tx']['p'][0]['runs'][0]
            while r['sz'] > 14 and g['X'](g['tw'](tpy, r['sz'])) > 45.0: r['sz'] -= 0.5
    out.append(g['objectives'](T[0], T[1], tpy, D['MUCTIEU']))
    cu = TUCU(); on = D['ON']   # [(chữ)] 5 từ bài trước
    for h in on: g['V_MEAN'][h] = cu[h][1]; g['LEX'][h] = cu[h][0]
    def tron(xs): r = list(xs); rnd.shuffle(r); return r if r != list(xs) else r[::-1]
    out.append(g['noi_tu'](f'Ôn tập · 复习 {P} · Nối từ', [(cu[h][0], h) for h in on], tron([cu[h][1] for h in on]), tab='sc'))
    for i, (q, a) in enumerate(D['HOIDAP']):
        if len(q) > 15: print('!! câu hỏi ôn tập dài:', q)
        out.append(g['review_qa'](q, a, (('hong', 'mac')[i % 2], 'yaoyao')))
    ws = D['GUESS']   # [(chữ, ảnh)] theo thứ tự hình
    ds = tron([w for w, _ in ws]); out.append(g['guess']([(w, py(w, cap=False)) for w in ds], [(ds.index(w), M + a) for w, a in ws]))
    if D.get('KD2'): out += Dg['KD2']()
    dahoc = []
    def cuts(ls):
        r = []; n = b = 0
        for i, l in enumerate(ls):
            k = len(l['zh'])
            if b and (n + k > 5 or b >= 4): r.append(i); n = b = 0
            n += k; b += 1
        if r and len(ls) - r[-1] == 1 and len(r) and r[-1] - (r[-2] if len(r) > 1 else 0) > 2: r[-1] -= 1
        return tuple(r)
    nb = len(D['BK'])
    for i, bk in enumerate(D['BK'], 1):
        info = (bk['ten'], bk['mota'], M + f'nhom-k{i}.webp', M + f'k{i}-all.mp3'); doan = len(bk['loi'][0]) == 2
        if doan: P4 = [(z, v, M + f'k{i}-{j}.mp3') for j, (z, v) in enumerate(bk['loi'], 1)]; dl = lambda t: [g['passage'](t, *info, P4)]
        else:
            ls = [L(x, f'k{i}-{j}') for j, x in enumerate(bk['loi'], 1)]; ct = bk.get('cat') or cuts(ls); dl = lambda t: g['bk'](t, info, ls, ct)
        out += dl(f'Bài khóa {i}' + (' · Đoạn văn' if doan else ''))
        tm = TM[i - 1]
        for j in range(0, len(tm), 9): out.append(g['word_cards_n'](f'Từ mới ({i})' + (f' · {j // 9 + 1}' if len(tm) > 9 else ''), tm[j:j + 9], M + f'tm{i}.mp3')) if tm else None
        for h in D.get('GIANG', TM)[i - 1]:
            out.append(g['vocab_slide'](h, '生词 · Từ mới') if h not in D.get('RIENG', []) else (g['proper2'] if len(h) > 2 else g['proper_slide'])(h))
            for f in Dg['SAU'].get(h, []): out.append(f())
        for f in Dg.get('SAUBK', {}).get(i, []): out.append(f())
        them = [w for w in dahoc if w not in tm]
        co = []
        for w in [w for w in tm if len(V[w][2]) < 26] + rnd.sample(them, len(them)) + list(on):
            if len(co) < 5 and w not in co and not any(loai(nghia(w)) & loai(nghia(x)) for x in co): co.append(w)
        out.append(g['noi_tu'](f'Bài khóa {i} · Nối từ', [((V[w][0] if w in V else cu[w][0]), w) for w in co], tron([g['V_MEAN'][w] for w in co])))
        fl = list(tm) + (rnd.sample(them, min(len(them), max(0, 6 - len(tm)))) if len(tm) < 6 else []); out += g['flash_slides'](fl, f'Bài khóa {i}', 90 + i) if len(fl) > 1 else []
        dahoc += tm
        def ch(items):
            r = []
            for q, os_ in items:   # đáp án đúng viết đầu tiên
                x = tron(os_) if len(os_) > 1 else os_; r.append((q, x, x.index(os_[0])))
            return r
        if bk.get('chon'): out.append(g['nghe_chon'](f'Bài khóa {i}', ch(bk['chon']), info[3], **({} if not doan else dict(label='听后选择', ins='Nghe bài khóa, chọn đáp án đúng.'))))
        if bk.get('phan'): out.append(g['qa_slide'](f'Bài khóa {i}', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?', [(q, ('✓ 对。' if a is True else '✗ 不对。' + a)) for q, a in bk['phan']], audio=info[3]))
        if bk.get('hoi'): out.append(g['qa_slide'](f'Bài khóa {i}', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.', bk['hoi'], audio=info[3]))
        if bk.get('doc'): out.append(g['nghe_chon'](f'Bài khóa {i}', ch(bk['doc']), info[3], label='读后选择', ins='Đọc to bài khóa, sau đó chọn đáp án đúng.'))
        out += dl(('Đọc to' if doan else 'Đọc phân vai') + f' · Bài khóa {i}')
    # luyện tập
    bank, cau = D['DIEN']; opt = 'Chọn từ thích hợp điền vào chỗ trống.'; tt = 'Bài tập tổng hợp · 综合练习'
    dong = lambda c: 1 + c.count('|'); tong = sum(map(dong, cau)); p = [cau]
    if tong > 6:   # tách hai slide cho cân
        i = min(range(1, len(cau)), key=lambda i: abs(sum(map(dong, cau[:i])) - tong / 2)); p = [cau[:i], cau[i:]]
    n = 1
    for c in p: out.append(g['fill_multi'](tt, '选词填空', opt, bank, c, bd=n)); n += len(c)
    for f in Dg['LT1']: out += (lambda r: r if isinstance(r, list) else [r])(f())
    nd = D['NOI_']; 
    out += g['bai_noi'](nd['tieu'], nd['de'], nd['doan'])
    for z, _ in nd['doan']:
        if wbai(z): print('!! bài nói:', wbai(z))
    for f in Dg['LT2']: out += (lambda r: r if isinstance(r, list) else [r])(f())
    ten, ex, mau = D['MORONG']
    for k in range(0, len(ex), 4): out.append(g['ext_cards'](f'Từ vựng mở rộng · {ten} ({k // 4 + 1})', [(h, D.get('EXPY', {}).get(h) or (LEX[h] if h in LEX else py(h, cap=False).replace(' ', '')), m, a) for h, m, a in ex[k:k + 4]]))
    out.append(g['speak_slide']('Từ vựng mở rộng · 说一说', 'Câu mẫu', 'Dùng các từ vừa học, hỏi đáp với bạn.', mau, rh=13.0, y0=27.0))
    if D.get('VANHOA'): t, img, rows, note = D['VANHOA']; s = g['mr_slide']('Văn hóa · ' + t, img, [(a, py(a, cap=False) if CJK.search(a) else '', '', b) for a, b in rows], note); out.append(s)
    h2 = (len(TM[0]) + 1) if len(TM[0]) >= 5 else len(TM[0]) + len(TM[1])
    half = (len(ALLW) + 1) // 2; out.append(g['tong_ket'](ALLW[:half], ALLW[half:], D['TONGKET'], 'Phần 1', 'Phần 2', ' '))
    for j in range(0, len(ALLW), 16): out.append(g['vocab_table']('生词表 · Tổng hợp từ vựng' + (f' ({j // 16 + 1})' if len(ALLW) > 16 else ''), ALLW[j:j + 16], j + 1))
    out.append(g['btvn_slide'](['★ Bài tập bắt buộc', ('1.  Làm bài ở gian Thanh Đăng (BTVN) trên web' if 'SBT' in D else '1.  Làm bài ở gian Hàn Mặc và Khoa Cử trên web'), f'2.  Quay video đọc phân vai một bài khóa của bài {K}', '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích', '1.  ' + D['BTVN_THEM'], '2.  Chơi các trò ở gian Du Nghệ Uyển']))
    out.append(g['tam_biet'](f'Tan học! Hẹn gặp lại cả lớp ở Bài {BAI + 1}' if BAI < (18 if H3 else 15) else 'Chúc mừng cả lớp học xong trọn cuốn!'))
    for z in MR:
        if wbai(z): print('!! mở rộng vượt từ:', z, wbai(z))
    import chuan_bi_hsk2 as cb
    cb.C = C; cb.gifs(K, {chr(int(x, 16)) for x in re.findall(r'bt-([0-9a-f]{4})\.gif', json.dumps(out)) if not os.path.exists(O + f'bt-{x}.gif')})
    g['finish'](out)

# ================= json bài =================
QUA = ['cam', 'tao', 'kiwi', 'chuoi', 'dao', 'duahau']
def xoay(opts, i):   # đáp án đúng đứng đầu → vị trí trải đều
    n = len(opts); k = (i * 2 + 1 + i // n) % n; o = list(opts[1:]); rnd.shuffle(o); o.insert(k, opts[0]); return o, k
def nghia(h): return V[h][2] if h in V else (CU[h][1] if h in CU else '')
def soan():
    M = f'media/{K}/'; MC = f'content/{SACH}/{M}'
    d = {'lesson': K, 'title': D['TEN'][0] + ' · ' + D['TEN'][1], 'giangDuong': {'source': f'《新HSK教程{SACH[-1]}》第{K}课.pptx', 'slides': f'slides-{K}.json'},
         'vocab': [{'h': h, 'p': V[h][0], 'm': V[h][2], 'a': M + f'w-{khoa(h)}.mp3'} for h in ALLW]}
    d['camNang'] = {'vocab': [[h, V[h][0], V[h][2], V[h][6][0]] for h in ALLW], 'gram': [{'t': t, 'ex': [list(x) for x in ex], 'q': q, 'a': a} for t, ex, q, a in D['GRAM']], 'keys': D['KEYS']}
    kt = []
    for i, x in enumerate(D['KANTU']):   # (chữ đúng, [3 nhiễu]) – có ảnh thì dùng ảnh của từ, hoặc (chữ, nhiễu, ảnh | 'm')
        h, nh = x[0], x[1]; a = x[2] if len(x) > 2 else (MC + V[h][7] if h in V else None); o, k = xoay([h] + list(nh), i)
        e = {'opts': o, 'ans': k, 'fb': f'{h}  {(V[h][0] if h in V else CU[h][0])} · {nghia(h)}'}
        if a and a != 'm': e['img'] = a if a.startswith('content') else MC + a
        else: e['m'] = nghia(h)
        kt.append(e)
    qs = []
    for i, (p, opts, fb) in enumerate(D['CHEM']):
        o, k = xoay(opts, i + 1); q = QUA[:]; rnd.shuffle(q); qs.append({'prompt': p, 'fruits': [{'t': t, 'f': q[j]} for j, t in enumerate(o)], 'ans': k, 'fb': fb})
    d['loiDai'] = {'onTap': {'hopqua': [({**h, 'img': f'content/{SACH}/' + h['img']} if h.get('img') else h) for h in D['HOP']]}, 'kantu': kt, 'qieshuiguo': qs,
                   'guoqiao': [{'tiles': t, 'p': py(''.join(t) + (e if (e := x[2]) else '。')) if len(x) > 2 else py(''.join(t) + '。'), 'vi': x[1]} for x in D['CAU'] for t in [x[0]]]}
    def quet(o, path=''):
        if isinstance(o, dict): [quet(v, path + '.' + k) for k, v in o.items() if k not in ('img',)]
        elif isinstance(o, list): [quet(v, path) for v in o]
        elif isinstance(o, str) and wbai(o): print('!! từ bài sau:', path, o, wbai(o))
    quet(d['camNang']); quet(d['loiDai'])
    for q in kt + d['loiDai']['onTap']['hopqua']:
        if q.get('img'): assert os.path.exists(ROOT + q['img']), q['img']
    f = C + f'{K}.json'
    if os.path.exists(f):
        o = json.load(open(f))
        if 'homework' in o: d['homework'] = o['homework']
    json.dump(d, open(f, 'w'), ensure_ascii=False, indent=1)
    idx = json.load(open(C + 'index.json')); L = idx.setdefault('lessons', {}); L[K] = {'title': d['title'], 'file': f'{K}.json'}
    idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0]))); json.dump(idx, open(C + 'index.json', 'w'), ensure_ascii=False, indent=1)
    print(f'{K}.json xong')

# ================= các gian =================
TONE = {c: (v, i) for v, s in {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò', 'u': 'ūúǔù', 'ü': 'ǖǘǚǜ'}.items() for i, c in enumerate(s)}
INV = {(v, i): c for c, (v, i) in TONE.items()}
def nhieu_py(p):
    """3 phiên âm sai thanh"""
    pos = [i for i, c in enumerate(p) if c in TONE]; r = set()
    while len(r) < 3:
        q = list(p)
        for i in rnd.sample(pos, rnd.randint(1, min(2, len(pos)))): v, t = TONE[q[i]]; q[i] = INV[v, rnd.choice([x for x in range(4) if x != t])]
        q = ''.join(q)
        if q != p: r.add(q)
    return list(r)
def loai(m): return {x.strip() for x in re.split('[,;()]', m) if x.strip()}
def kynang():
    M = f'media/{K}/'; S = D['SK']; cu = CU; n_ = [0]
    def nx(): n_[0] += 1; return n_[0]
    def IMG(f): f = f if f.startswith('media/') else M + (f if '.' in f else f + '.webp'); assert os.path.exists(C + f), f; return dict(img=f, alt='')
    names = {'wx': ('王一雪', 'F', 'wangyixue'), 'lm': ('刘明', 'M2', 'liuming'), 'xx': ('刘小雪', 'F2', 'liuxiaoxue'), 'xm': ('刘小明', 'M', 'liuxiaoming'), 'bj': ('白家月', 'F', 'baijiayue'), 'lw': ('李文', 'M', 'liwen'),
             'wf': ('王一飞', 'F2', 'wangyifei'), 'tz': ('陈天中', 'M2', 'chentianzhong'), 'an': ('安妮', 'F2', 'anni'), 'tl': ('杨同乐', 'M', 'yangtongle')}
    names.update(D.get('CAST_THEM', {}))
    cast = {k: {'img': f'content/{SACH}/{M}av-{names[k][2]}.webp', 'zh': names[k][0], 'p': '', 'vi': D.get('TENVI', {}).get(k, py(names[k][0], cap=False)), 'v': names[k][1]} for k in S['cast']}
    cast['yy'] = {'img': 'img/nv/yaoyao.webp', 'zh': '瑶瑶', 'p': '', 'vi': 'YAOYAO', 'v': 'F2'}
    for v in cast.values(): v['vi'] = {'Wáng Yīxuě': 'Vương Nhất Tuyết', 'Liú Míng': 'Lưu Minh', 'Liú Xiǎoxuě': 'Lưu Tiểu Tuyết', 'Liú Xiǎomíng': 'Lưu Tiểu Minh', 'Bái Jiāyuè': 'Bạch Gia Nguyệt', 'Lǐ Wén': 'Lý Văn', 'Wáng Yīfēi': 'Vương Nhất Phi', 'Chén Tiānzhōng': 'Trần Thiên Trung', 'Ānnī': 'An Ni', 'Yáng Tónglè': 'Dương Đồng Lạc'}.get(v['vi'], v['vi'])
    L = lambda s, t: dict(s=s, t=t)
    def lw(h, au=None):
        m = nghia(h); pool = [x[2] for x in V.values()] + [x[1] for x in cu.values() if x[3] >= BAI - 2]; pool = sorted({x for x in pool if not loai(x) & loai(m)}); rnd.shuffle(pool)
        o, k = xoay([m] + pool[:3], nx()); d = dict(type='lw', w=h, opts=o, ans=k, ex=f'{h}: {m}.')
        if au: d['au'] = au
        return d
    def ltf(h, x):   # x = chữ có ảnh trong bài, hoặc (tên ảnh, chữ/mô tả)
        a, t = (V[x][7], x) if isinstance(x, str) else x; ok = h == t
        return dict(type='ltf', w=h, pic=IMG(a), ans=ok, ex=f'{h}: {nghia(h)}.' if ok else f'Câu nghe là {h} ({nghia(h)}); ảnh là {t}' + (f' ({nghia(t)})' if nghia(t) else '') + '.')
    def lpic(s, zh, imgs, ex): o, k = xoay(imgs, nx()); return dict(type='lpic', tts=[L(s, zh)], zh=zh, opts=[IMG(a) for a in o], ans=k, ex=ex)
    def mcq(opts, ex, q=None, zh=None, vi=False, pic=None, tts=None, al=None):
        o, k = xoay(opts, nx()); d = dict(type='mcq', opts=o, ans=k, ex=ex)
        for a, b in (('q', q), ('zh', zh), ('pic', pic), ('tts', tts), ('al', al)):
            if b: d[a] = b
        if vi: d['vi'] = 1
        return d
    def ldq(ls, opts, ex): o, k = xoay(opts, nx()); return dict(type='ldq', tts=[L(*x) for x in ls], opts=o, ans=k, ex=ex)
    def order(t, ex='', alt=None):   # t: 'mảnh|mảnh|…' theo thứ tự đúng
        ts = t.split('|'); a = ''.join(ts); r = ts[:]
        while r == ts: rnd.shuffle(r)
        e = '' if a[-1] in '？！' else '。'; clean = re.sub('[，。？！]', '', a); r = [re.sub('[，。？！]', '', x) for x in r]
        d = dict(type='order', tiles=r, ans=clean, ex=ex or 'Trật tự đúng: ' + a + e); d['as'] = a + e
        if alt: d['alt'] = [re.sub('[，。？！]', '', x) for x in alt]
        return d
    def tr(vi, model, keys, ex='', pic=None, cam=None):
        d = dict(type='picw', q=vi if pic else 'Dịch sang tiếng Trung: ' + vi, model=model, keys=[k.split('/') for k in keys], ex=ex or 'Câu mẫu: ' + model)
        if pic: d['pic'] = IMG(pic)
        if cam: d['forbid'] = cam
        return d
    def rtf(x): return dict(type='rtf', zh=x[0], ans=x[1], ex=x[2])
    def rq(x): return dict(type='rq', zh=x[0], model=x[1], keys=[k.split('/') for k in x[2]], ex=x[3] if len(x) > 3 else x[1])
    def match(ps, ex): return dict(type='match', pairs=[list(p) for p in ps], ex=ex)
    def dien(x): return mcq(x[1], x[2] if len(x) > 2 else x[0].replace('＿＿', x[1][0]), zh=x[0])
    BKL = [b['loi'] for b in D['BK']]
    def say(i, j): x = BKL[i - 1][j - 1]; z, v = (x[1], x[2]) if len(x) == 3 else x; return dict(type='say', zh=z.replace('|', ''), p='', vi=v.replace('|', ' '), au=M + f'k{i}-{j}.mp3')
    def chat(q, model, prefix, goi): return dict(type='chat', zh=q, tts=[L('yy', q)], model=model, prefix=prefix.split('/'), acc=[re.sub('[，。？！].*', '', model)] + prefix.split('/')[:2], ex=goi)
    nc = [k for k in S['cast']]
    dd = [h for h in ALLW if h not in D.get('RIENG', [])]
    vt = {'cast': nc, 'parts': [
        {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [lw(h) for h in S['lw']]},
        {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [ltf(*x) for x in S['ltf']]},
        {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [lpic(*x) for x in S['lpic']]},
        {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [ldq(*x) for x in S['ldq']]},
        {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
            dict(type='lfill', bank=(lambda b: (rnd.shuffle(b), b)[1])([x[2] for x in S['lfill'] if len(x) > 2]), tts=[dict(s=x[0], t=x[1], **({'gap': x[2]} if len(x) > 2 else {})) for x in S['lfill']],
                 ex={x[2]: nghia(x[2]) or x[2] for x in S['lfill'] if len(x) > 2})]}]}
    ld = {'cast': nc, 'parts': [
        {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [say(*x) for x in S['say']]},
        {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [chat(*x) for x in S['chat']]},
        {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [dict(type='picsay', pic=IMG(a), model=z, keys=[k.split('/') for k in ks], tts=[L('yy', z)]) for a, z, ks in S['picsay']]}]}
    r7 = S.get('mat') or rnd.sample(dd, 7); nhan = []
    for i, h in enumerate(r7):
        p = V[h][0]
        if i < 4: ot = [x for x in list(V) + list(cu) if x != h and len(x) == len(h) and (nghia(x) != nghia(h))]; nhan.append(mcq([h] + rnd.sample(ot[:40], 3), f'{p} = {h}.', q=f'Chữ Hán của: {p}'))
        else: nhan.append(mcq([p] + nhieu_py(p), f'{h}: {p}.', q=f'Phiên âm của {h}', zh=h, vi=True))
    ps = S['doan']
    tt = {'cast': [ps['ai']], 'parts': [
        {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': nhan},
        {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [dict(type='passage', title=ps['ten'], lines=[dict(s=ps['ai'], t=t, vi=v) for t, v in ps['cau']])]},
        {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [rtf(x) for x in ps['rtf']]},
        {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [rq(x) for x in ps['rq']]},
        {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [match(*S['noi1'])]}]}
    hm = {'parts': [
        {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [dict(type='stroke', ch=c, vi=v) for c, v in S['net']]},
        {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [order(*(x if isinstance(x, tuple) else (x,))) for x in S['xep']]},
        {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [tr(*x) for x in S['dich']]},
        {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [tr(q, m, ks, pic=a) for a, q, m, ks in S['tranhviet']]}]}
    P2 = f'Bài {max(1, BAI - 2)}–{BAI - 1}' if BAI > 2 else 'các bài trước'
    oc = {'cast': nc, 'parts': [
        {'t': f'Phần 1 · Ôn {P2}: nghe từ, chọn nghĩa', 'k': f'Từ vựng {P2}', 'go': f'Cẩm Nang {P2}', 'items': [lw(h, cu[h][2]) for h in S['oncu']]},
        {'t': f'Phần 2 · Ôn ngữ pháp các bài trước', 'k': 'Ngữ pháp bài cũ', 'go': 'Cẩm Nang các bài trước', 'items': [dien(x) for x in S['npcu']]},
        {'t': f'Phần 3 · Ôn Bài {K}: ngữ pháp', 'k': f'Ngữ pháp Bài {K}', 'go': f'Cẩm Nang Bài {K}', 'items': [dien(x) if '＿＿' in x[0] else mcq(x[1], x[2], q=x[0]) for x in S['npmoi']]},
        {'t': 'Phần 4 · Nối bài cũ với bài mới', 'k': 'Hỏi – đáp', 'go': f'Giảng Đường Bài {K}', 'items': [match(*S['noi2'])]},
        {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [order(*(x if isinstance(x, tuple) else (x,))) for x in S['xep2']]}]}
    kc = {'cast': nc, 'parts': [
        {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [ltf(*x) for x in S['kltf']]},
        {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [lpic(*x) for x in S['klpic']]},
        {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [mcq(o, ex, tts=[L(s, q)], al='Nghe câu hỏi') for s, q, o, ex in S['khoi']]},
        {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [mcq(list(o), f'{o[0]}: {nghia(o[0])}.', q='Chọn từ đúng với ảnh:', pic=IMG(V[o[0]][7])) for o in S['ktranh']]},
        {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [dien(x) for x in S['kdien']]},
        {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [match(*S['noi3'])]},
        {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [order(*(x if isinstance(x, tuple) else (x,))) for x in S['kxep']] + [tr(*x) for x in S['kdich']] + [rq(S['kmo'])]}]}
    data = {'lesson': K, 'noPy': True, 'cast': cast, 'halls': {'van-thanh': vt, 'luan-dao': ld, 'tang-thu': tt, 'han-mac': hm, 'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': oc, 'khoa-cu': kc}}
    bad = []
    def walk(o, path=''):
        if isinstance(o, dict):
            for k in [k for k in o if k in ('p', 'op', 'qp', 'mp', 'pp', 'ap')]: o.pop(k)
            for k, v in o.items(): walk(v, path + '.' + k)
        elif isinstance(o, list): [walk(v, path + f'[{i}]') for i, v in enumerate(o)]
        elif isinstance(o, str) and CJK.search(o) and not path.endswith(('.img', '.au')) and '.cast' not in path:
            if kiem(o, BAI, None): bad.append((path[-40:], o, kiem(o, BAI, None)))
    walk(data)
    for x in bad: print('!! từ bài sau:', x)
    json.dump(data, open(C + f'skills-{K}.json', 'w'), ensure_ascii=False, indent=1)
    print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})

# ================= BTVN = SBT y nguyên =================
def btvn():
    if 'SBT' not in D: return print('chưa có SBT → chưa có BTVN')
    import btvn_hsk2 as bt
    bt.C = C; bt.reset(); B = D['SBT']; n = BAI; p0 = (n - 1) * 10
    s = re.sub(r'\n\s*\n+', '\n', open(SRC + 'ln.txt').read().replace('\x0c', '\n')); s = re.sub(r'[ \t]+', ' ', s)
    a = s.index(f'\n {n} {D["TEN"][0]}'); e = s.find('\n —', a); nx = re.search(rf'\n {n + 1} [一-鿿]|HSK（二级）模拟试卷', s[a + 5:]); s = s[a:a + 5 + nx.start()]
    s = re.sub(r'\n ?—\d+—', '', s); it = {}
    for m in re.finditer(r'\n(\d+)\. (.*?)(?=\n\d+\. |\n 第[一二三]部分|$)', s, re.S): it[int(m[1])] = re.sub(r'\s*\n\s*', '\n', m[2]).strip()
    t = re.sub(r'\n\s*\n+', '\n', open(SRC + 'da.txt').read().replace('\x0c', '\n')); a = t.index(f' {n} {D["TEN"][0]}'); t = t[a:a + 900]; m2 = re.search(r'30\.\s*[一-鿿]', t); t = t[:m2.end()]
    da = {int(m[1]): m[2] for m in re.finditer(r'(?<!\d)(\d+)\s*[.．]?\s*([A-F]|[一-鿿])(?![一-鿿])', t.split('模拟测练')[1])}
    tv = [m.strip() for m in re.findall(r'（\d）\s*([一-鿿]+)', t.split('模拟测练')[0])]
    assert len(it) == 10 and all(i in da for i in range(1, 31)) and len(tv) == 3, (len(it), sorted(set(range(1, 31)) - set(da)), tv)
    CN = bt.crop_net; X = {'l1': (p0 + 3, (0.070, 0.6385, 0.884, 0.7945)), 'l2': (p0 + 3, (0.070, 0.7975, 0.884, 0.9535)), 'l3': (p0 + 4, (0.103, 0.076, 0.921, 0.2365)), 'l4-6': (p0 + 4, (0.120, 0.443, 0.880, 0.673)), 'r11-13': (p0 + 6, (0.110, 0.246, 0.870, 0.470))}
    X.update(B.get('hop', {})); I = {k: CN(K, pg, b, k) for k, (pg, b) in X.items()}
    if B.get('chi_anh'): return
    dau = [re.sub('^[男女]：', '', it[i].split('\n')[0]) for i in range(1, 11)]
    au = bt.cat_am(K, UP + f'FILE NGHE SBT NEW HSK2/SBT H2 BÀI {n}.mp3', dau)
    tx = lambda i: it[i].replace('\n', ' '); LET = 'ABCDE'; B4 = B['bo']; f = lambda q, w: q.replace('___', w)
    parts = [
        {'t': '小语讲堂 · 1. Mô phỏng viết chữ Hán, từ ngữ và câu', 'items': [bt.PHOTO('Viết vào vở: ' + B['chep'])]},
        {'t': '小语讲堂 · 2. 字词拓展 · Dùng từ mới hoàn thành câu', 'bank': sorted(tv), 'items': [bt.R2(q, w, f'{f(q, w)} ({m})') for q, w, m in zip(B['tv'], tv, B['tvm'])]},
        {'t': '听力 · Phần 1 (câu 1–3): Nghe một câu, chọn hình phù hợp', 'note': 'Bấm ▶ Nghe (mỗi câu đọc hai lần).', 'items': [bt.L1(au[i - 1], I[f'l{i}'], da[i], it[i]) for i in (1, 2, 3)]},
        {'t': '听力 · Phần 2 (câu 4–6): Nghe hội thoại, chọn hình phù hợp nhất', 'img': I['l4-6'], 'items': [bt.L2(au[i - 1], da[i], tx(i)) for i in (4, 5, 6)]},
        {'t': '听力 · Phần 3 (câu 7–10): Nghe hội thoại, chọn đáp án đúng', 'items': [bt.L3(au[i - 1], B['o7'][i - 7], da[i], tx(i)) for i in (7, 8, 9, 10)]},
        {'t': '阅读 · Phần 1 (câu 11–13): Chọn hình phù hợp nhất với câu', 'img': I['r11-13'], 'items': [bt.R1(z, da[11 + j], f'Hình {da[11 + j]}.') for j, z in enumerate(B['r11'])]},
        {'t': '阅读 · Phần 2 (câu 14–17): Chọn từ thích hợp điền vào chỗ trống', 'bank': B['b14'], 'items': [bt.R2(z, B['b14'][LET.index(da[14 + j])], f(z, B['b14'][LET.index(da[14 + j])])) for j, z in enumerate(B['r14'])]},
        {'t': '阅读 · Phần 3 (câu 18–21): Nối câu', 'items': [bt.R3(z, B['o18'], da[18 + j], z + ' → ' + B['o18'][LET.index(da[18 + j])]) for j, z in enumerate(B['r18'])]},
        {'t': '阅读 · Phần 4 (câu 22–24): Chọn đáp án đúng', 'items': [bt.R4(z, q, o, da[22 + j], ex) for j, (z, q, o, ex) in enumerate(B['r22'])]},
        {'t': '书写 · Phần 1 (câu 25–27): Ghép bộ kiện thành chữ Hán hoàn chỉnh', 'note': 'Chọn bộ kiện còn thiếu: ' + '　'.join(f'{LET[i]} {x}' for i, x in enumerate(B4)), 'items': [bt.W1(w, h, py(w, cap=False), B4, da[25 + j], f'Từ đúng: {w}.') for j, (w, h) in enumerate(B['w25'])]},
        {'t': '书写 · Phần 2 (câu 28–30): Viết chữ Hán theo phiên âm', 'items': [bt.W2(z, da[28 + j], re.sub('（[^）]*）', da[28 + j], z)) for j, z in enumerate(B['w28'])]}]
    f_ = C + f'{K}.json'; d = json.load(open(f_)); d['homework'] = {'parts': parts}; json.dump(d, open(f_, 'w'), ensure_ascii=False, indent=1)
    print('BTVN', sum(len(p['items']) for p in parts), 'câu')

CU = TUCU()
def noi(): subprocess.run(['python3', HERE + '/bai_noi.py', SACH, K], check=True)
if __name__ == '__main__':
    for b in BUOC: print('==', b); globals()[b]()
