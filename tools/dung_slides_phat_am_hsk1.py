"""Giảng Đường 4 buổi nhập môn HSK 1 (28/12/2026): p1 Phát âm 1 · p2 Phát âm 2 · p3 Phát âm 3 · p4 Ôn phát âm, chữ Hán, số đếm.
Thứ tự âm theo phần ngữ âm của sách (b p m f … → j q x → zh ch sh r z c s); âm đọc cắt từ băng của sách (media/pa). Không trò chơi trên slide.
Chạy: python3 tools/am_phat_am_hsk1.py && python3 tools/tu_lieu_phat_am_hsk1.py && python3 tools/dung_slides_phat_am_hsk1.py p1"""
import os, shutil, sys
K_ = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SO_ = int(K_[1])
os.environ.update(YY_KEY=K_, YY_SO='1', YY_LABEL=f'Nhập môn {SO_}')
exec(open(os.path.join(HERE, 'hsk1_khung.py')).read())
from tu_lieu_phat_am_hsk1 import TU
import chuan_bi_hsk2 as cb
cb.C = CB; os.makedirs(CB + M, exist_ok=True); P_ = 'media/pa/'
for f in ('header.webp', 'logo.webp', 'nv-yaoyao.webp', 'nv-hong.webp', 'nv-mac.webp'): shutil.copy(CB + 'media/10/' + f, CB + M + f)
DL = {'p1': ('万事开头难。', 'Vạn sự khởi đầu nan.'), 'p2': ('一步一个脚印。', 'Mỗi bước đi, một dấu chân vững chắc.'), 'p3': ('勤能补拙。', 'Cần cù bù thông minh.'), 'p4': ('千里之行，始于足下。', 'Đường xa ngàn dặm bắt đầu từ một bước chân.')}[K_]
if not os.path.exists(CB + M + 'cau-dong-luc.webp'): cb.cau_dong_luc(K_, *DL)
CO = lambda f: os.path.exists(CB + P_ + f)


def o_am(s, x, y, w, h, chu, au=None, phu=None, sz=34.0, fill=None, c=INK, f=None, psz=17.0):
    """ô bấm là nghe: chữ to + ghi chú nhỏ ở dưới"""
    hh = h * (.62 if phu else 1.0)
    s['els'].append(BOX(x, y, w, h, fill or CREAM, '#e6d3a6', 0.12, n='Ô ' + chu))
    s['els'].append(T(x, y + (h * .04 if phu else 0), w, hh, [[run(chu, sz, c, f or ('KaiTi' if re.search('[一-鿿]', chu) else 'Calibri'), b=1)]], al='ctr', wrap=False, n='Chữ ' + chu))
    if phu: s['els'].append(T(x + .6, y + hh - h * .02, w - 1.2, h - hh, [[run(phu, psz, BROWN, 'Calibri')]], al='ctr', n='Ghi chú'))
    if au:
        assert CO(au + '.mp3'), au
        i = nid('am'); s['els'].append({'id': i, 'n': 'Nghe ' + chu, 'x': x, 'y': y, 'w': w, 'h': h, 'g': 'rect', 'audio': P_ + au + '.mp3', 'trg': 1}); s.setdefault('trg', {})[i] = [{'id': i, 'a': 'play'}]
        s['els'].append(T(x + w - 3.6, y + .4, 3.2, 4.0, '🔊', 11.0, BROWN, 'Calibri', 'ctr', wrap=False, n='Dấu loa'))
    # ô nghe nằm trên cùng để bấm vào đâu trong ô cũng nghe được
    if au: s['els'].append(s['els'].pop(-2))


def the(title, label, ins, rows, sz=46.0, psz=18.0, tab='sc', cao=None, rong=28.0):
    """thẻ âm: rows = [[(chữ, âm, ghi chú)]…]"""
    s = base(title, tab, tabs=False); instr(s, label, ins); s['steps'] = []; n = len(rows); H = min(cao or 31.0, 64.0 / n - 1.6); y = 27.0 + (64.0 - n * (H + 1.6)) / 2
    for r in rows:
        m = len(r); w = min(rong, (92.0 - (m - 1) * 1.6) / m); x = 50 - (m * w + (m - 1) * 1.6) / 2
        for chu, au, phu in r: o_am(s, x, y, w, H, chu, au, phu, sz=min(sz, (w - 1.5) * 9.6 / tw(chu, 1)), psz=psz); x += w + 1.6
        y += H + 1.6
    return s


def bang_doc(title, hang, ins='Bấm từng ô để nghe, đọc theo, rồi đọc to cả hàng.'):
    """bảng 4 thanh: hang = [âm tiết không dấu…]"""
    return the(title, '跟读', ins, [[(DAU(a, t), a + str(t), None) for t in (1, 2, 3, 4) if CO(f'{a}{t}.mp3')] for a in hang], sz=40.0)


MK = {'a': 'āáǎà', 'o': 'ōóǒò', 'e': 'ēéěè', 'i': 'īíǐì', 'u': 'ūúǔù', 'v': 'ǖǘǚǜ'}
def DAU(a, t):
    k = next((a.index(x) for x in 'aoe' if x in a), None)
    if k is None: k = max(i for i, x in enumerate(a) if x in 'iuv')
    return (a[:k] + MK[a[k]][t - 1] + a[k + 1:]).replace('v', 'ü')


def tranh(title, ks):
    """4 tranh: bấm loa nghe trước → bấm hiện phiên âm → hiện chữ Hán + nghĩa"""
    s = base(title, 'sc', tabs=False); instr(s, '看图 · 跟读', 'Nghe, đọc theo rồi nhìn tranh đọc to.'); s['steps'] = []; n = len(ks); w = min(22.0, (92.0 - (n - 1) * 1.6) / n); x = 50 - (n * w + (n - 1) * 1.6) / 2; a_, b_ = [], []
    for k in ks:
        h, p, vi = TU[k]
        s['els'] += [BOX(x, 28.0, w, 62.0, CREAM, '#e6d3a6', 0.08, n='Thẻ ' + h), IMG_(P_ + f'a-{k}.webp', x + 1.2, 30.0, w - 2.4, 29.0)]
        i = nid('am'); s['els'].append({'id': i, 'n': 'Nghe', 'x': x + w / 2 - 5.5, 'y': 60.5, 'w': 11.0, 'h': 5.6, 'g': 'roundRect', 'rad': .5, 'fill': {'c': '#8a5a2b'}, 'audio': P_ + f't-{k}.mp3', 'trg': 1,
                                        'tx': {'anchor': 'ctr', 'ins': [.2, .2, .2, .2], 'wrap': False, 'p': [{'runs': [{'t': '▶ Nghe', 'sz': 15.0, 'b': 1, 'c': '#fffaf0', 'f': 'Calibri'}], 'al': 'ctr'}]}}); s.setdefault('trg', {})[i] = [{'id': i, 'a': 'play'}]
        e = T(x, 67.0, w, 7.6, [[run(p, fit_sz(p, 30.0, w - 1.5, 18), RED, 'Calibri', b=1)]], al='ctr', hid=True, wrap=False, n='Phiên âm')
        c = T(x, 74.4, w, 14.6, [[run(h, 36.0 if len(h) < 4 else 30.0, INK, 'KaiTi')], [run(vi, 18.0, BROWN, 'Calibri')]], al='ctr', hid=True, wrap=False, n='Chữ + nghĩa')
        s['els'] += [e, c]; a_.append(e['id']); b_.append(c['id']); x += w + 1.6
    s['steps'] = [show(*a_), show(*b_)]; return s
def IMG_(rel, x, y, w, h):
    m = fit_img(CB + rel, x, y, w, h); return dict({'id': nid('im'), 'n': 'Tranh', 'img': rel}, **m)


def nghe_chon_(title, ins, items, cols=2):
    """nghe rồi chọn: items = [(tệp âm, [đúng, sai…])]; bấm → khoanh đáp án lần lượt"""
    s = base(title, 'kw', tabs=False); instr(s, '听一听，选一选', ins); s['steps'] = []; n = len(items); r = -(-n // cols); H = min(15.0, 62.0 / r - 1.6); W = (92.0 - (cols - 1) * 2.0) / cols
    for i, (au, ops) in enumerate(items):
        assert CO(au + '.mp3'), au
        c, d = divmod(i, r); x = 4.0 + c * (W + 2.0); y = 28.0 + d * (H + 1.6); k = [1, 0, 2, 0, 1, 2, 1, 0][i % 8] % len(ops); o = ops[1:]; o.insert(k, ops[0])
        s['els'] += [BOX(x, y, W, H, CREAM if d % 2 == 0 else '#ffffff', '#e6d3a6', 0.14, n='Khung'), T(x + .8, y, 4.0, H, f'{i + 1}.', 24.0, GOLD, 'Calibri', b=True)]
        j = nid('am'); s['els'].append({'id': j, 'n': 'Nghe', 'x': x + 5.0, 'y': y + H / 2 - 3.2, 'w': 9.0, 'h': 6.4, 'g': 'roundRect', 'rad': .5, 'fill': {'c': '#b02a22'}, 'audio': P_ + au + '.mp3', 'trg': 1,
                                        'tx': {'anchor': 'ctr', 'ins': [.2, .2, .2, .2], 'wrap': False, 'p': [{'runs': [{'t': '▶ Nghe', 'sz': 14.0, 'b': 1, 'c': '#fffaf0', 'f': 'Calibri'}], 'al': 'ctr'}]}}); s.setdefault('trg', {})[j] = [{'id': j, 'a': 'play'}]
        w = (W - 16.0) / len(ops)
        for q, t in enumerate(o):
            xx = x + 15.0 + q * w; s['els'].append(T(xx, y, w, H, t, min(34.0, *[(w - 2.6) * 9.6 / tw(z, 1) for z in ops]), INK, 'Calibri', 'ctr', wrap=False, n='Lựa chọn'))
            if q == k:
                e = {'id': nid('kh'), 'n': 'Khoanh', 'x': xx - .1, 'y': y + 1.0, 'w': w + .2, 'h': H - 2.0, 'g': 'ellipse', 'ln': {'c': RED, 'w': 0.45, 'd': None}, 'hid': 1}; s['els'].append(e); s['steps'].append(show(e['id']))
    return s


def quy_tac(title, intro, rows, ghi=None):
    """quy tắc viết: rows = [(trước, sau, ví dụ)] bấm hiện từng dòng"""
    s = base(title, 'yf', tabs=False); instr(s, '规则', intro); s['steps'] = []; n = len(rows); H = min(12.0, (54.0 if ghi else 62.0) / n - 1.4)
    for k, (a, b, vd) in enumerate(rows):
        y = 28.0 + k * (H + 1.4); s['els'].append(BOX(4.0, y, 92.0, H, CREAM if k % 2 == 0 else '#ffffff', '#e6d3a6', 0.14, n='Khung'))
        g = lambda t, sz, c, b_=1: [run(x, sz, c, 'KaiTi' if re.search('[一-鿿]', x) else 'Calibri', b=b_) for x in re.split('([一-鿿]+)', t) if x]
        s['els'].append(T(6.0, y, 26.0, H, [g(a, fit_sz(a, 30.0, 25.5, 16), INK)], wrap=False, n='Trước'))
        e = T(33.0, y, 26.0, H, [g('→ ' + b, fit_sz('→ ' + b, 30.0, 25.5, 16), RED)], hid=True, wrap=False, n='Sau'); v = T(60.0, y, 35.0, H, [g(vd, fit_sz(vd, 25.0, 34.0, 14), BROWN, None)], hid=True, wrap=False, n='Ví dụ')
        s['els'] += [e, v]; s['steps'].append(show(e['id'], v['id']))
    if ghi:
        s['els'] += [BOX(4.0, 83.0, 84.0, 8.0, LGOLD, None, 0.3, n='Ghi nhớ khung'), T(5.0, 83.0, 82.0, 8.0, [[run(x, fit_sz(ghi, 24.0, 80.0, 15), RED, 'KaiTi' if re.search('[一-鿿]', x) else 'Calibri', b=1) for x in re.split('([一-鿿]+)', ghi) if x]], al='ctr', wrap=False, n='Ghi nhớ')]
    return s


def bang_ghep(title, tm, vm, khong=()):
    """bảng ghép âm: ô không ghép được để trống"""
    s = base(title, 'sc', tabs=False); instr(s, '拼读', 'Ghép thanh mẫu với vận mẫu, đọc to từng hàng (ô trống là không ghép được).'); s['steps'] = []
    w0 = 7.0; w = (92.0 - w0) / len(vm); h = min(13.0, 62.0 / (len(tm) + 1)); y = 28.0
    for j, v in enumerate([''] + vm): s['els'] += [BOX(4.0 + (w0 + (j - 1) * w if j else 0), y, w if j else w0, h, LGOLD, '#d9c08a', 0.0, lw=.1), T(4.0 + (w0 + (j - 1) * w if j else 0), y, w if j else w0, h, v, 20.0, RED, 'Calibri', 'ctr', b=True, wrap=False)]
    for i, t in enumerate(tm):
        yy = y + (i + 1) * h
        for j, v in enumerate([''] + vm):
            x = 4.0 + (w0 + (j - 1) * w if j else 0); z = t if not j else ('' if (t, v) in khong else GHEP(t, v))
            s['els'] += [BOX(x, yy, w if j else w0, h, LGOLD if not j else '#ffffff' if i % 2 else CREAM, '#d9c08a', 0.0, lw=.1), T(x, yy, w if j else w0, h, z or ' ', min(21.0, w * 9.6 / max(1, tw(z or 'a', 1)) - 2), RED if not j else INK, 'Calibri', 'ctr', b=not j, wrap=False)]
    return s
def GHEP(t, v):
    if t in 'jqx': v = v.replace('ü', 'u')
    return t + {'iou': 'iu', 'uei': 'ui', 'uen': 'un'}.get(v, v)


def danh_dau(title, ins, ds, nhan='标声调'):
    """viết dấu thanh: ds = [(chưa dấu + số thanh, đáp án)]"""
    s = base(title, 'kw', tabs=False); instr(s, nhan, ins); s['steps'] = []; c = 4; r = -(-len(ds) // c); H = min(18.0, 60.0 / r - 1.8); W = 21.6; ids = []
    for i, (a, b) in enumerate(ds):
        d, q = divmod(i, c); x = 4.0 + q * (W + 1.8); y = 29.0 + d * (H + 1.8); s['els'].append(BOX(x, y, W, H, CREAM, '#e6d3a6', 0.12, n='Ô'))
        s['els'].append(T(x, y + .5, W, H * .45, a, 24.0, BROWN2, 'Calibri', 'ctr', wrap=False)); e = T(x, y + H * .43, W, H * .55, b, 32.0, RED, 'Calibri', 'ctr', b=True, hid=True, wrap=False, n='Đáp án'); s['els'].append(e); s['steps'].append(show(e['id']))
    return s


def tong_(title, cot):
    """tổng kết: cot = [(tiêu đề, [dòng])]"""
    s = base(title, 'kw', tabs=False); s['steps'] = []; n = len(cot); w = (92.0 - (n - 1) * 2.0) / n
    for k, (h, ds) in enumerate(cot):
        x = 4.0 + k * (w + 2.0); s['els'] += [BOX(x, 18.0, w, 72.0, CREAM, '#e6d3a6', 0.06, n='Khung'), BOX(x, 18.0, w, 9.0, LGOLD, None, 0.2, n='Đầu'), T(x, 18.0, w, 9.0, h, 24.0, BROWN2, 'Calibri', 'ctr', b=True, wrap=False)]
        e = T(x + 1.5, 29.0, w - 3.0, 59.0, [[run(z, min(fit_sz(d, 27.0, w - 3.4, 15) for d in ds), INK, 'KaiTi' if re.search('[一-鿿]', z) else 'Calibri') for z in re.split('([一-鿿]+)', d) if z] for d in ds], anchor='t', hid=True, n='Nội dung')
        for p in e['tx']['p']: p['lh'] = 1.35
        s['els'].append(e); s['steps'].append(show(e['id']))
    return s


TEN = {'p1': ('发音一', 'Fāyīn yī', 'Phát âm · Buổi 1'), 'p2': ('发音二', 'Fāyīn èr', 'Phát âm · Buổi 2'), 'p3': ('发音三', 'Fāyīn sān', 'Phát âm · Buổi 3'), 'p4': ('汉字入门', 'Hànzì rùmén', 'Ôn phát âm · Chữ Hán · Số đếm')}[K_]
def dau(muc):
    r = [cover_hsk1('入门', TEN[0], TEN[2]), banner(B1, '音' if SO_ < 4 else '字', *TEN, M + 'nv-yaoyao.webp')]
    def nhan(s, sz, w):
        for e in s['els']:
            if text_of(e) == 'Bài': set_text(e, 'Nhập môn'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = sz; e.update(w=w)
            if text_of(e) == KEY: set_text(e, str(SO_))
    nhan(r[1], 21.0, 14.5); fit_titles(*r); o = objectives(TEN[0], TEN[2], TEN[1], muc); nhan(o, 19.0, 13.5); return r + [o]
def cuoi(bt, ke):
    r = [btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', *bt, '☆ Bài tập khuyến khích', '1.  Luyện nói ở gian Luận Đạo, máy chấm từng âm', '2.  Chơi các trò ở gian Du Nghệ Uyển'])]
    for e in r[0]['els']:
        if text_of(e) == f'BTVN · BÀI {KEY}': set_text(e, f'BTVN · NHẬP MÔN {SO_}')
        if text_of(e) == f'BTVN · Bài {KEY}': set_text(e, f'BTVN · Nhập môn {SO_}')
    return r + [tam_biet('Tan học! Hẹn gặp lại cả lớp ở ' + ke)]
C_ = lambda *z: [(x, 'c-' + x, g) for x, g in z]
V_ = lambda *z: [(x[0], 'v-' + (x[2] if len(x) > 2 else x[0]), x[1]) for x in z]

if K_ == 'p1':
    out = dau([('Âm tiết tiếng Trung', 'Thanh mẫu + vận mẫu + thanh điệu'), ('4 thanh điệu', 'Đọc đúng ā á ǎ à'), ('11 thanh mẫu', 'b p m f · d t n l · g k h'), ('15 vận mẫu', 'a o e i u er · ai ei ao ou · an en ang eng ong')])
    out.append(quy_tac('汉语音节 · Âm tiết tiếng Trung', 'Mỗi chữ Hán thường là một âm tiết: thanh mẫu + vận mẫu + thanh điệu.', [('b + a + ˉ', 'bā', '八 số tám'), ('b + a + ˊ', 'bá', '拔 nhổ'), ('b + a + ˇ', 'bǎ', '把 cầm, nắm'), ('b + a + ˋ', 'bà', '爸 bố')], 'Có âm tiết không có thanh mẫu: ā 啊, èr 二'))
    out.append(the('四声 · Bốn thanh điệu', '声调', 'Bấm nghe. Vừa đọc vừa đưa tay theo hướng của thanh.', [[('ā', 'a1', 'Thanh 1 (55): cao, bằng, kéo dài đều →'), ('á', 'a2', 'Thanh 2 (35): đi lên, gần như dấu sắc ↗'), ('ǎ', 'a3', 'Thanh 3 (214): xuống thấp rồi lên ↘↗'), ('à', 'a4', 'Thanh 4 (51): xuống nhanh, dứt khoát ↘')]], sz=80.0, psz=20.0, cao=50.0))
    out.append(the('单韵母 · Vận mẫu đơn', '韵母', 'Bấm nghe rồi đọc theo, chú ý hình miệng.', [V_(('a', 'như “a”, miệng mở to'), ('o', 'như “ô”, môi tròn'), ('e', 'giữa “ơ” và “ưa”, môi dẹt')), V_(('i', 'như “i”'), ('u', 'như “u”, môi tròn, chúm'), ('er', 'như “ơ” rồi uốn lưỡi'))]))
    out.append(bang_doc('声调练习 · Đọc theo bốn thanh (1)', ['a', 'e', 'er']))
    out.append(the('声母 · b p m f', '声母', 'Âm môi. Bấm nghe rồi đọc theo.', [C_(('b', 'gần như “p” tiếng Việt, KHÔNG bật hơi'), ('p', 'giống b nhưng BẬT HƠI mạnh'), ('m', 'như “m”'), ('f', 'như “ph”'))], sz=80.0, psz=20.0, cao=46.0))
    out.append(the('声母 · d t n l', '声母', 'Âm đầu lưỡi. Bấm nghe rồi đọc theo.', [C_(('d', 'như “t” tiếng Việt, KHÔNG bật hơi'), ('t', 'như “th”, BẬT HƠI mạnh'), ('n', 'như “n”'), ('l', 'như “l”'))], sz=80.0, psz=20.0, cao=46.0))
    out.append(the('声母 · g k h', '声母', 'Âm cuống lưỡi. Bấm nghe rồi đọc theo.', [C_(('g', 'như “c”, KHÔNG bật hơi'), ('k', 'như “c” nhưng BẬT HƠI mạnh'), ('h', 'như “kh” nhẹ'))], sz=80.0, psz=20.0, cao=46.0))
    out.append(quy_tac('不送气 · 送气 · Bật hơi hay không?', 'Đặt tờ giấy trước miệng: âm bật hơi thì tờ giấy rung.', [('b （không bật hơi）', 'p （bật hơi）', 'bà 爸 bố  ·  pà 怕 sợ'), ('d （không bật hơi）', 't （bật hơi）', 'dǎ 打 đánh  ·  tǎ 塔 tháp'), ('g （không bật hơi）', 'k （bật hơi）', 'gē 歌 bài hát  ·  kē 科 môn học')], 'b – p · d – t · g – k: khác nhau ở luồng hơi, không khác ở miệng'))
    out.append(the('复韵母 · ai ei ao ou', '韵母', 'Bấm nghe rồi đọc theo.', [V_(('ai', 'như “ai”'), ('ei', 'như “ây”'), ('ao', 'như “ao”'), ('ou', 'như “âu”'))], sz=70.0, psz=20.0, cao=46.0))
    out.append(the('鼻韵母 · an en ang eng ong', '韵母', '-n: lưỡi chạm lợi trên · -ng: hơi ra mũi, miệng vẫn mở.', [V_(('an', 'như “an”'), ('en', 'như “ân”')), V_(('ang', 'như “ang”'), ('eng', 'như “âng”'), ('ong', 'như “ung”'))], sz=54.0))
    NO = {(a, 'e') for a in 'bpf'} | {('m', 'x')} | {(a, 'i') for a in 'fgkh'} | {(a, 'o') for a in 'dtnlgkh'} | {(a, 'ong') for a in 'bpmf'} | {('b', 'ou'), ('t', 'ei'), ('k', 'ei'), ('f', 'ai'), ('f', 'ao'), ('d', 'en'), ('t', 'en'), ('l', 'en')}
    TM_ = list('bpmfdtnlgkh')
    out.append(bang_ghep('拼音表 · Bảng ghép âm (1)', TM_, ['a', 'o', 'e', 'i', 'u', 'ai', 'ei'], NO)); out.append(bang_ghep('拼音表 · Bảng ghép âm (2)', TM_, ['ao', 'ou', 'an', 'en', 'ang', 'eng', 'ong'], NO))
    out.append(bang_doc('声调练习 · Đọc theo bốn thanh (2)', ['da', 'ke', 'mo', 'fu'])); out.append(bang_doc('声调练习 · Đọc theo bốn thanh (3)', ['di', 'tao', 'lou', 'han'])); out.append(bang_doc('声调练习 · Đọc theo bốn thanh (4)', ['pang', 'gen']))
    out.append(nghe_chon_('听音练习 · Nghe chọn thanh mẫu', 'Nghe rồi chọn âm tiết đúng (bấm để khoanh đáp án).', [('tao1', ['tāo', 'dāo']), ('pang2', ['páng', 'báng']), ('ke4', ['kè', 'gè']), ('han4', ['hàn', 'fàn']), ('da3', ['dǎ', 'tǎ']), ('gen1', ['gēn', 'kēn']), ('fu2', ['fú', 'hú']), ('lou3', ['lǒu', 'gǒu'])]))
    out.append(nghe_chon_('听音练习 · Nghe chọn vận mẫu', 'Nghe rồi chọn âm tiết đúng (bấm để khoanh đáp án).', [('han1', ['hān', 'hāng']), ('pang4', ['pàng', 'pàn']), ('gen4', ['gèn', 'gèng']), ('lou2', ['lóu', 'láo']), ('tao3', ['tǎo', 'tǒu']), ('t-mao', ['māo', 'mōu']), ('t-gou', ['gǒu', 'gǎo']), ('t-cai', ['cài', 'cèi'])]))
    out.append(nghe_chon_('听音练习 · Nghe chọn thanh điệu', 'Nghe rồi chọn âm tiết đúng (bấm để khoanh đáp án).', [('di2', ['dí', 'dǐ', 'dì']), ('mo4', ['mò', 'mō', 'mó']), ('da1', ['dā', 'dá', 'dà']), ('fu3', ['fǔ', 'fú', 'fù']), ('t-he', ['hē', 'hé', 'hè']), ('t-fan', ['fàn', 'fān', 'fǎn']), ('t-kou', ['kǒu', 'kóu', 'kòu']), ('t-cha', ['chá', 'chā', 'chà'])]))
    out.append(quy_tac('标调规则 · Đặt dấu thanh ở đâu?', 'Dấu thanh đặt trên nguyên âm chính của vận mẫu.', [('Có a → đặt trên a', 'hǎo · māo', '好 tốt · 猫 mèo'), ('Không có a: đặt trên o, e', 'gǒu · běi', '狗 chó · 北 bắc'), ('Chỉ có i, u, ü', 'nǐ · wǔ', '你 bạn · 五 năm'), ('iu, ui: chữ ĐỨNG SAU', 'jiǔ · shuǐ', '九 chín · 水 nước')], 'a → o, e → i, u, ü · chữ i có dấu thanh thì bỏ dấu chấm'))
    out.append(danh_dau('标调练习 · Đặt dấu thanh', 'Viết dấu thanh theo số (bấm xem đáp án).', [('hao (3)', 'hǎo'), ('mei (4)', 'mèi'), ('lou (2)', 'lóu'), ('tang (1)', 'tāng'), ('ben (3)', 'běn'), ('kai (1)', 'kāi'), ('dong (1)', 'dōng'), ('fei (1)', 'fēi')]))
    for i, ks in enumerate((['mao', 'gou', 'cha', 'cai'], ['kou', 'fan', 'he', 'er'], ['nihao', 'pengyou', 'mianbao', 'meimei'], ['fangjian', 'baitian', 'fandian', 'diannao'], ['beizi', 'xuesheng', 'laoshi', 'jidan']), 1): out.append(tranh(f'看图读一读 · Nhìn tranh đọc từ ({i})', ks))
    out.append(the('日常用语 · Câu chào đầu tiên', '说一说', 'Bấm nghe, đọc theo, rồi chào bạn bên cạnh.', [[('你好！', 't-nihao', 'Nǐ hǎo! · Xin chào!')], [('谢谢！', 't-xiexie', 'Xièxie! · Cảm ơn!')], [('老师，再见！', 'l-12', 'Lǎoshī, zàijiàn! · Em chào cô ạ!')]], sz=40.0, psz=22.0, rong=60.0))
    out.append(tong_('小结 · Tổng kết buổi 1', [('Thanh mẫu', ['b  p  m  f', 'd  t  n  l', 'g  k  h']), ('Vận mẫu', ['a  o  e  i  u  er', 'ai  ei  ao  ou', 'an  en  ang  eng  ong']), ('Thanh điệu', ['ā  thanh 1: bằng', 'á  thanh 2: lên', 'ǎ  thanh 3: xuống – lên', 'à  thanh 4: xuống'])]))
    out += cuoi(['2.  Quay video đọc bốn thanh: a, da, mo, tao', '3.  Chép bảng thanh mẫu, vận mẫu vào vở'], 'buổi Phát âm 2')

if K_ == 'p2':
    out = dau([('j q x', '3 thanh mẫu mặt lưỡi'), ('ü và nhóm i, ü', '13 vận mẫu: ia ie iao iou … üe üan ün'), ('Quy tắc viết', 'yi · wu · yu · you · iu · ju'), ('Đọc từ có tranh', '16 từ quen thuộc')])
    out.append(bang_doc('复习 · Ôn buổi 1: đọc to', ['tao', 'gen', 'pang', 'ke'], 'Đọc to trước, rồi bấm nghe để kiểm tra.'))
    out.append(nghe_chon_('复习 · Ôn buổi 1: nghe và chọn', 'Nghe rồi chọn âm tiết đúng (bấm để khoanh đáp án).', [('t-mao', ['māo', 'máo', 'mào']), ('ke3', ['kě', 'gě', 'hě']), ('t-fan', ['fàn', 'fàng', 'hàn']), ('lou4', ['lòu', 'lào', 'nòu']), ('di4', ['dì', 'tì', 'dí']), ('t-gou', ['gǒu', 'kǒu', 'gōu'])]))
    out.append(the('声母 · j q x', '声母', 'Mặt lưỡi nâng sát vòm miệng, môi dẹt như đang cười.', [C_(('j', 'gần như “ch” tiếng Việt, KHÔNG bật hơi'), ('q', 'như j nhưng BẬT HƠI mạnh'), ('x', 'gần như “x”, mặt lưỡi, môi dẹt'))], sz=80.0, psz=20.0, cao=46.0))
    out.append(the('韵母 · i và ü', '韵母', 'ü: giữ nguyên lưỡi của i, tròn môi lại như huýt sáo.', [V_(('i', 'môi dẹt, như “i”', 'i2'), ('ü', 'lưỡi của “i”, môi tròn (gần như “uy”)'))], sz=90.0, psz=22.0, cao=50.0))
    out.append(bang_doc('声调练习 · ji qu xu', ['ji', 'qu', 'xu'], 'Bấm nghe, đọc theo. Chú ý: qu, xu là q + ü, x + ü.'))
    out.append(the('韵母 · ia ie iao iou', '韵母', 'Đọc lướt âm i thật nhanh sang âm sau.', [V_(('ia', 'i + a'), ('ie', 'gần như “iê”'), ('iao', 'gần như “eo”'), ('iou', 'i + “âu”, viết tắt là iu'))], sz=64.0, psz=20.0, cao=46.0))
    out.append(the('韵母 · ian in iang ing iong', '韵母', 'Phân biệt -n và -ng.', [V_(('ian', 'như “iên”'), ('in', 'như “in”')), V_(('iang', 'i + “ang”'), ('ing', 'gần như “ing”, hơi ra mũi'), ('iong', 'i + “ung”'))], sz=54.0))
    out.append(the('韵母 · üe üan ün', '韵母', 'Bắt đầu bằng môi tròn của ü.', [V_(('üe', 'ü + “ê”'), ('üan', 'ü + “en”'), ('ün', 'ü + n'))], sz=70.0, psz=22.0, cao=46.0))
    out.append(bang_ghep('拼音表 · Bảng ghép j q x', list('jqx'), ['i', 'ia', 'ie', 'iao', 'iou', 'ian', 'in'])); out.append(bang_ghep('拼音表 · Bảng ghép j q x (tiếp)', list('jqx'), ['iang', 'ing', 'iong', 'ü', 'üe', 'üan', 'ün']))
    out.append(quy_tac('拼写规则 · Quy tắc viết (1): i, u, ü', 'Khi đứng một mình, không có thanh mẫu.', [('i', 'yi', 'yī 一 một · yǐzi 椅子 ghế'), ('u', 'wu', 'wǔ 五 năm'), ('ü', 'yu', 'yǔ 雨 mưa'), ('iou', 'you', 'yǒu 有 có')], 'i → yi · u → wu · ü → yu · iou → you'))
    out.append(bang_doc('声调练习 · yi wu yu you', ['yi', 'wu', 'yu', 'you']))
    out.append(quy_tac('拼写规则 · Quy tắc viết (2): j q x + ü', 'ü đi sau j, q, x thì bỏ hai dấu chấm.', [('j + ü', 'ju', 'jú 橘 quả quýt'), ('q + ü', 'qu', 'qù 去 đi'), ('x + ü', 'xu', 'xū 需 cần'), ('n, l + ü: GIỮ hai chấm', 'nü · lü', 'nǚ 女 nữ · lǜ 绿 xanh lá')], 'j q x không bao giờ ghép với u → thấy ju, qu, xu là đọc ü'))
    out.append(bang_doc('声调练习 · ju qu xu', ['ju', 'qu', 'xu']))
    out.append(quy_tac('拼写规则 · Quy tắc viết (3): iou → iu', 'iou đứng sau thanh mẫu viết là iu, dấu thanh đặt trên u.', [('n + iou', 'niu', 'niú 牛 con bò'), ('l + iou', 'liu', 'liù 六 sáu'), ('j + iou', 'jiu', 'jiǔ 九 chín'), ('x + iou', 'xiu', 'xiū 休 nghỉ')], 'iu: dấu thanh đặt trên u · jiǔ, liù'))
    out.append(the('读一读 · Đọc các âm tiết có iu', '跟读', 'Bấm từng ô để nghe, đọc theo.', [[('miù', 'miu4', None), ('diū', 'diu1', None), ('niú', 'niu2', None), ('liǔ', 'liu3', None)], [('jiù', 'jiu4', None), ('qiū', 'qiu1', None), ('qiú', 'qiu2', None), ('xiǔ', 'xiu3', None)]], sz=46.0))
    out.append(the('读一读 · Đọc các âm tiết với j q x', '跟读', 'Bấm từng ô để nghe, đọc theo.', [[('jiā', 'jia1', None), ('jiàn', 'jian4', None), ('quán', 'quan2', None)], [('qǐng', 'qing3', None), ('xiǎng', 'xiang3', None), ('xīn', 'xin1', None)]], sz=50.0))
    out.append(nghe_chon_('听音练习 · Nghe chọn âm tiết (1)', 'Nghe rồi chọn âm tiết đúng (bấm để khoanh đáp án).', [('xu1', ['xū', 'qū']), ('qing3', ['qǐng', 'jǐng']), ('jia1', ['jiā', 'qiā']), ('xiang3', ['xiǎng', 'qiǎng']), ('ji4', ['jì', 'xì']), ('qu4', ['qù', 'xù']), ('xin1', ['xīn', 'jīn']), ('quan2', ['quán', 'xuán'])]))
    out.append(nghe_chon_('听音练习 · Nghe chọn âm tiết (2)', 'Nghe rồi chọn âm tiết đúng (bấm để khoanh đáp án).', [('yu2', ['yú', 'yí', 'wú']), ('wu3', ['wǔ', 'yǔ', 'wù']), ('jian4', ['jiàn', 'jìn', 'jiàng']), ('t-xie', ['xiě', 'xuě', 'xiǎ']), ('niu2', ['niú', 'nú', 'niǔ']), ('you3', ['yǒu', 'yóu', 'yòu']), ('t-ji', ['jī', 'jí', 'qī']), ('t-qi', ['qī', 'xī', 'jī'])]))
    for i, ks in enumerate((['ji', 'qi', 'xie', 'qing'], ['zaijian', 'xiexie', 'xingqi', 'gaoxing'], ['yu', 'wu', 'yi', 'yizi'], ['jiu', 'pengyou', 'niunai', 'xiuxi']), 1): out.append(tranh(f'看图读一读 · Nhìn tranh đọc từ ({i})', ks))
    out.append(danh_dau('拼写练习 · Viết lại cho đúng', 'Viết theo quy tắc vừa học (bấm xem đáp án).', [('ī', 'yī'), ('ǔ', 'wǔ'), ('ǖ', 'yū'), ('iǒu', 'yǒu'), ('q + ù (ü)', 'qù'), ('j + iǒu', 'jiǔ'), ('x + üě', 'xuě'), ('n + ǚ', 'nǚ')]))
    out.append(tong_('小结 · Tổng kết buổi 2', [('Thanh mẫu', ['j  q  x']), ('Vận mẫu', ['ü', 'ia  ie  iao  iou (iu)', 'ian  in', 'iang  ing  iong', 'üe  üan  ün']), ('Quy tắc viết', ['i → yi · u → wu · ü → yu', 'iou → you / -iu', 'j q x + ü → ju qu xu', 'nü, lü giữ hai chấm'])]))
    out += cuoi(['2.  Quay video đọc: ji qi xi · ju qu xu · you iu', '3.  Chép ba quy tắc viết vào vở, mỗi quy tắc 3 ví dụ'], 'buổi Phát âm 3')

if K_ == 'p3':
    out = dau([('zh ch sh r · z c s', '7 thanh mẫu cuối cùng'), ('Nhóm vận mẫu u', 'ua uo uai uei uan uen uang ueng'), ('Biến điệu', '3 + 3 · 不 · 一'), ('Thanh nhẹ, vần uốn lưỡi', '妈妈 · 花儿')])
    out.append(nghe_chon_('复习 · Ôn buổi 1–2: nghe và chọn', 'Nghe rồi chọn âm tiết đúng (bấm để khoanh đáp án).', [('ju3', ['jǔ', 'jǐ', 'qǔ']), ('qiu2', ['qiú', 'jiú', 'qú']), ('xiang3', ['xiǎng', 'xǐng', 'xiǎn']), ('t-xiexie', ['xièxie', 'jièjie', 'xuéxi']), ('yu4', ['yù', 'wù', 'yì']), ('t-niunai', ['niúnǎi', 'niúlái', 'niǔnài'])]))
    out.append(the('声母 · zh ch sh r', '声母', 'CONG đầu lưỡi lên, chạm hoặc gần ngạc cứng.', [C_(('zh', 'gần như “tr”, KHÔNG bật hơi'), ('ch', 'như zh nhưng BẬT HƠI mạnh'), ('sh', 'gần như “s” cong lưỡi'), ('r', 'như sh nhưng rung dây thanh'))], sz=76.0, psz=20.0, cao=46.0))
    out.append(the('声母 · z c s', '声母', 'Đầu lưỡi thẳng, đặt sát sau răng trên.', [C_(('z', 'như “ch” đầu lưỡi sát răng, KHÔNG bật hơi'), ('c', 'như z nhưng BẬT HƠI mạnh'), ('s', 'gần như “x”, đầu lưỡi sát răng'))], sz=80.0, psz=20.0, cao=46.0))
    out.append(quy_tac('平舌 · 翘舌 · Lưỡi thẳng hay cong lưỡi?', 'So sánh từng cặp, đọc to nhiều lần.', [('z （lưỡi thẳng）', 'zh （cong lưỡi）', 'zǎo 早 sớm  ·  zhǎo 找 tìm'), ('c （lưỡi thẳng）', 'ch （cong lưỡi）', 'cūn 村 làng  ·  chūn 春 mùa xuân'), ('s （lưỡi thẳng）', 'sh （cong lưỡi）', 'sì 四 bốn  ·  shì 是 là')], 'Sau zh ch sh r z c s, chữ i đọc như “ư”: zhī chī shī rì zī cī sī'))
    out.append(the('韵母 · ua uo uai uei', '韵母', 'Tròn môi ở âm u rồi lướt nhanh sang âm sau.', [V_(('ua', 'như “oa”'), ('uo', 'gần như “ua / uô”'), ('uai', 'như “oai”'), ('uei', 'như “uây”, viết tắt là ui'))], sz=64.0, psz=20.0, cao=46.0))
    out.append(the('韵母 · uan uen uang ueng', '韵母', 'Phân biệt -n và -ng.', [V_(('uan', 'như “oan”'), ('uen', 'như “uân”, viết tắt là un'), ('uang', 'như “oang”'), ('ueng', 'như “uâng”'))], sz=60.0, psz=20.0, cao=46.0))
    TM_ = ['zh', 'ch', 'sh', 'r', 'z', 'c', 's']; NO = {('r', 'ua'), ('r', 'a'), ('r', 'ai'), ('sh', 'ong'), ('z', 'ua'), ('c', 'ua'), ('s', 'ua'), ('z', 'uai'), ('c', 'uai'), ('s', 'uai'), ('z', 'uang'), ('c', 'uang'), ('s', 'uang'), ('r', 'uai'), ('r', 'uang')}
    out.append(bang_ghep('拼音表 · Bảng ghép (1)', TM_, ['a', 'e', 'i', 'u', 'ai', 'ao', 'ou'], NO)); out.append(bang_ghep('拼音表 · Bảng ghép (2)', TM_, ['an', 'en', 'ang', 'eng', 'ong'], NO)); out.append(bang_ghep('拼音表 · Bảng ghép (3)', TM_, ['ua', 'uo', 'uai', 'uei', 'uan', 'uen', 'uang'], NO))
    out.append(bang_doc('声调练习 · Đọc theo bốn thanh', ['zha', 'she', 'chuang', 'zuo']))
    out.append(quy_tac('拼写规则 · Quy tắc viết: nhóm u', 'Đứng một mình thì u viết thành w; sau thanh mẫu thì uei, uen viết gọn.', [('ua uo uai uei', 'wa wo wai wei', 'wǒ 我 tôi · wéi 喂 a lô'), ('uan uen uang ueng', 'wan wen wang weng', 'wǎn 晚 muộn · wèn 问 hỏi'), ('thanh mẫu + uei', '-ui', 'shuǐ 水 nước · suì 岁 tuổi'), ('thanh mẫu + uen', '-un', 'chūn 春 mùa xuân · cūn 村 làng')], 'ui: dấu thanh đặt trên i · un: dấu thanh đặt trên u'))
    out.append(bang_doc('声调练习 · wa wei', ['wa', 'wei']))
    out.append(nghe_chon_('听音练习 · Nghe chọn thanh mẫu', 'Nghe rồi chọn âm tiết đúng (bấm để khoanh đáp án).', [('zha1', ['zhā', 'chā']), ('she2', ['shé', 'sé']), ('chuang2', ['chuáng', 'zhuáng']), ('zuo4', ['zuò', 'cuò']), ('t-ren', ['rén', 'lén']), ('t-shu', ['shū', 'sū']), ('t-cun', ['cūn', 'chūn']), ('t-chun', ['chūn', 'cūn'])]))
    out.append(nghe_chon_('听音练习 · Nghe chọn vận mẫu, thanh điệu', 'Nghe rồi chọn âm tiết đúng (bấm để khoanh đáp án).', [('wa4', ['wà', 'wò', 'wá']), ('wei2', ['wéi', 'wái', 'wěi']), ('t-shui', ['shuì', 'shuài', 'shuí']), ('t-zui', ['zuǐ', 'zuì', 'zhuǐ']), ('zuo3', ['zuǒ', 'zǒu', 'zuó']), ('chuang1', ['chuāng', 'chuān', 'chuáng']), ('she4', ['shè', 'shà', 'shē']), ('wei3', ['wěi', 'wéi', 'wèi'])]))
    for i, ks in enumerate((['ren', 'zuo', 'shu', 'cai'], ['shouji', 'yisheng', 'zhuozi', 'chuzuche'], ['chun', 'cun', 'shui', 'zui']), 1): out.append(tranh(f'看图读一读 · Nhìn tranh đọc từ ({i})', ks))
    out.append(quy_tac('变调 · Biến điệu (1): hai thanh 3', 'Thanh 3 thứ nhất đọc thành thanh 2; khi viết vẫn ghi thanh 3.', [('nǐ + hǎo', 'ní hǎo', '你好 xin chào'), ('hěn + hǎo', 'hén hǎo', '很好 rất tốt'), ('kě + yǐ', 'kéyǐ', '可以 có thể'), ('shuǐ + guǒ', 'shuíguǒ', '水果 hoa quả')], 'ˇ + ˇ → ˊ + ˇ'))
    out.append(the('变调练习 · Đọc hai thanh 3', '跟读', 'Bấm từng ô để nghe, đọc theo.', [[('你好', 't-nihao', 'nǐ hǎo'), ('很好', 'm-henhao', 'hěn hǎo'), ('可以', 'm-keyi', 'kěyǐ')], [('水果', 'm-shuiguo', 'shuǐguǒ'), ('手表', 'm-shoubiao', 'shǒubiǎo')]], sz=46.0, psz=24.0))
    out.append(quy_tac('变调 · Biến điệu (2): 不', '不 bình thường đọc bù; đứng trước thanh 4 thì đọc bú.', [('不 + thanh 1', 'bù chī', '不吃 không ăn'), ('不 + thanh 2', 'bù máng', '不忙 không bận'), ('不 + thanh 3', 'bù hǎo', '不好 không tốt'), ('不 + thanh 4', 'bú shì · bú qù', '不是 không phải · 不去 không đi')], '不 + thanh 4 → bú'))
    out.append(quy_tac('变调 · Biến điệu (3): 一', '一 đọc riêng, đếm số, số thứ tự: yī.', [('一 + thanh 1', 'yì tiān', '一天 một ngày'), ('一 + thanh 2', 'yì nián', '一年 một năm'), ('一 + thanh 3', 'yì běn', '一本 một quyển'), ('一 + thanh 4', 'yí gè', '一个 một cái')], '一 + thanh 1, 2, 3 → yì · 一 + thanh 4 → yí'))
    out.append(the('变调练习 · Đọc 不 và 一', '跟读', 'Bấm từng ô để nghe, đọc theo.', [[('不吃', 'm-buchi', 'bù chī'), ('不忙', 'm-bumang', 'bù máng'), ('不好', 'm-buhao', 'bù hǎo'), ('不是', 'm-bushi', 'bú shì')], [('一天', 'm-yitian', 'yì tiān'), ('一年', 'm-yinian', 'yì nián'), ('一本', 'm-yiben', 'yì běn'), ('一个', 'm-yige', 'yí gè')]], sz=46.0, psz=24.0))
    out.append(the('轻声 · Thanh nhẹ', '跟读', 'Âm tiết thứ hai đọc nhẹ, ngắn, không ghi dấu thanh.', [[('妈妈', 'm-mama', 'māma · mẹ'), ('爸爸', 'm-baba', 'bàba · bố'), ('谢谢', 't-xiexie', 'xièxie · cảm ơn'), ('朋友', 't-pengyou', 'péngyou · bạn')], [('椅子', 't-yizi', 'yǐzi · ghế'), ('饺子', 'm-jiaozi', 'jiǎozi · sủi cảo'), ('漂亮', 'm-piaoliang', 'piàoliang · đẹp'), ('东西', 'm-dongxi', 'dōngxi · đồ vật')]], sz=44.0, psz=20.0))
    out.append(the('儿化 · Vần uốn lưỡi', '跟读', 'Thêm r ở cuối âm tiết: vừa đọc vừa uốn lưỡi.', [[('花儿', 'm-huar', 'huār · bông hoa'), ('玩儿', 'm-wanr', 'wánr · chơi'), ('哪儿', 'm-nar', 'nǎr · ở đâu')]], sz=70.0, psz=24.0, cao=46.0))
    out.append(tong_('小结 · Tổng kết buổi 3', [('Âm mới', ['zh  ch  sh  r', 'z  c  s', 'ua  uo  uai  uei (ui)', 'uan  uen (un)', 'uang  ueng']), ('Biến điệu', ['ˇ + ˇ → ˊ + ˇ', '不 + thanh 4 → bú', '一 + thanh 1, 2, 3 → yì', '一 + thanh 4 → yí']), ('Đọc nhẹ, uốn lưỡi', ['妈妈 māma', '谢谢 xièxie', '花儿 huār', '哪儿 nǎr'])]))
    out += cuoi(['2.  Quay video đọc: zh ch sh r · z c s · zī – zhī, cī – chī, sī – shī', '3.  Chép ba quy tắc biến điệu, mỗi quy tắc 3 ví dụ'], 'buổi Chữ Hán · Số đếm')

if K_ == 'p4':
    out = dau([('Ôn phát âm', 'Thanh mẫu, vận mẫu, biến điệu'), ('Chữ Hán', 'Nét cơ bản, quy tắc bút thuận, bộ thủ'), ('Số đếm 0–100', 'Đọc, viết và nói số'), ('Câu nói trên lớp', 'Hiểu lời cô, biết hỏi lại')])
    cb.gifs(K_, '一二三四五六七八九十零百日月山水火木人口小国你们妈问')
    G_ = lambda c, x, y, w: {'id': nid('g'), 'n': 'Bút thuận ' + c, 'x': x, 'y': y, 'w': w, 'h': w * 16 / 9, 'img': gif_name(c)}
    out.append(the('复习 · 21 thanh mẫu', '声母', 'Đọc to cả bảng. Bấm để nghe lại âm chưa chắc.', [[(x, 'c-' + x, None) for x in r.split()] for r in ('b p m f d t n l', 'g k h j q x', 'zh ch sh r z c s')], sz=40.0))
    out.append(the('复习 · Bảng vận mẫu', '韵母', 'Đọc to cả bảng. Bấm để nghe lại âm chưa chắc.', [[(x, 'v-' + x, None) for x in r.split()] for r in ('a o e i u ü er', 'ai ei ao ou an en ang eng ong', 'ia ie iao iou ian in iang ing iong', 'ua uo uai uei uan uen uang ueng', 'üe üan ün')], sz=30.0))
    out.append(nghe_chon_('复习 · Nghe và chọn (1)', 'Các cặp dễ nhầm (bấm để khoanh đáp án).', [('tao1', ['tāo', 'dāo', 'kāo']), ('qu4', ['qù', 'jù', 'xù']), ('t-shu', ['shū', 'sū', 'xū']), ('t-cun', ['cūn', 'chūn', 'zūn']), ('gen1', ['gēn', 'gēng', 'kēn']), ('yu2', ['yú', 'yí', 'wú']), ('chuang2', ['chuáng', 'chuán', 'zhuáng']), ('niu2', ['niú', 'liú', 'niù'])]))
    out.append(nghe_chon_('复习 · Nghe và chọn (2)', 'Nghe từ hai âm tiết (bấm để khoanh đáp án).', [('t-laoshi', ['lǎoshī', 'láoshī', 'lǎoshì']), ('t-xuesheng', ['xuéshēng', 'xuěshēng', 'xuéshéng']), ('t-shouji', ['shǒujī', 'shōujī', 'shǒují']), ('t-yisheng', ['yīshēng', 'yīsēng', 'yìshēng']), ('m-bushi', ['bú shì', 'bù shī', 'bù shí']), ('m-yige', ['yí gè', 'yì gē', 'yī gé'])], cols=1))
    s = base('汉字 · Chữ Hán bắt đầu từ hình vẽ', 'sc', tabs=False); instr(s, '看图认字', 'Nhìn hình đoán chữ, bấm xem chữ Hán và nghĩa. Bấm chữ để nghe.'); s['steps'] = []
    for i, (k, c, p, v) in enumerate((('ri', '日', 'rì', 'mặt trời'), ('yue', '月', 'yuè', 'mặt trăng'), ('shan', '山', 'shān', 'núi'), ('shui', '水', 'shuǐ', 'nước'), ('huo', '火', 'huǒ', 'lửa'), ('mu', '木', 'mù', 'cây, gỗ'), ('ren', '人', 'rén', 'người'), ('kou', '口', 'kǒu', 'miệng'))):
        d, q = divmod(i, 4); x = 4.0 + q * 23.4; y = 27.5 + d * 32.5; s['els'] += [BOX(x, y, 21.8, 31.0, CREAM, '#e6d3a6', 0.08, n='Thẻ'), IMG_(P_ + f'e-{k}.webp', x + .8, y + 3.0, 9.0, 16.0)]
        e = T(x + 10.4, y + 1.0, 11.0, 20.0, c, 70.0, INK, 'KaiTi', 'ctr', hid=True, wrap=False, n='Chữ'); v_ = T(x, y + 21.5, 21.8, 8.5, [[run(p, 24.0, RED, 'Calibri', b=1), run('  ' + v, 20.0, BROWN, 'Calibri')]], al='ctr', hid=True, wrap=False, n='Âm + nghĩa')
        j = nid('am'); a = {'id': j, 'n': 'Nghe ' + c, 'x': x + 10.4, 'y': y + 1.0, 'w': 11.0, 'h': 20.0, 'g': 'rect', 'audio': P_ + f'h-{k}.mp3', 'trg': 1}; s.setdefault('trg', {})[j] = [{'id': j, 'a': 'play'}]; s['els'] += [e, v_, a]; s['steps'].append(show(e['id'], v_['id']))
    out.append(s)
    def net(title, ins, ds):
        s = base(title, 'sc', tabs=False); instr(s, '笔画', ins); s['steps'] = []; n = len(ds); w = (92.0 - (n - 1) * 1.6) / n
        for i, (a, p, v, c, g) in enumerate(ds):
            x = 4.0 + i * (w + 1.6); s['els'] += [BOX(x, 28.0, w, 62.0, CREAM, '#e6d3a6', 0.07, n='Thẻ'), T(x, 29.5, w, 11.0, a, 52.0, RED, 'KaiTi', 'ctr', wrap=False, n='Nét'), T(x, 40.5, w, 9.5, [[run(p, 21.0, BROWN2, 'Calibri', b=1)], [run(v, 18.0, INK, 'Calibri')]], al='ctr', wrap=False, n='Tên nét')]
            gw = min(w - 5.0, 15.0); s['els'] += [G_(c, x + (w - gw) / 2, 52.0, gw), T(x + .6, 80.0, w - 1.2, 9.0, g, 17.0, BROWN, 'Calibri', 'ctr', n='Cách viết')]
        return s
    out.append(net('基本笔画 · Nét cơ bản (1)', 'Xem chữ chạy rồi viết theo trên không.', [('一', 'héng 横', 'nét ngang', '一', 'từ trái sang phải'), ('丨', 'shù 竖', 'nét sổ', '十', 'từ trên xuống dưới'), ('丿', 'piě 撇', 'nét phẩy', '人', 'từ trên xuống, sang trái'), ('㇏', 'nà 捺', 'nét mác', '八', 'từ trên xuống, sang phải')]))
    out.append(net('基本笔画 · Nét cơ bản (2)', 'Xem chữ chạy rồi viết theo trên không.', [('丶', 'diǎn 点', 'nét chấm', '六', 'chấm từ trên xuống'), ('㇀', 'tí 提', 'nét hất', '零', 'hất từ dưới lên'), ('𠃍', 'zhé 折', 'nét gập', '口', 'đang đi thì đổi hướng'), ('亅', 'gōu 钩', 'nét móc', '小', 'cuối nét hất lên thành móc')]))
    out.append(net('笔顺规则 · Quy tắc bút thuận (1)', 'Viết đúng thứ tự thì chữ mới cân và nhanh.', [('十', 'Ngang trước, sổ sau', '先横后竖', '十', '一 → 十'), ('人', 'Phẩy trước, mác sau', '先撇后捺', '人', '丿 → 人'), ('三', 'Trên trước, dưới sau', '从上到下', '三', '一 → 二 → 三'), ('你', 'Trái trước, phải sau', '从左到右', '你', '亻 → 你')]))
    out.append(net('笔顺规则 · Quy tắc bút thuận (2)', 'Viết đúng thứ tự thì chữ mới cân và nhanh.', [('月', 'Ngoài trước, trong sau', '先外后里', '月', '冂 → 月'), ('国', 'Vào nhà rồi mới đóng cửa', '先外后里再封口', '国', '冂 → 玉 → 一'), ('小', 'Giữa trước, hai bên sau', '先中间后两边', '小', '亅 → 小')]))
    for sl in out[-2:]:   # chữ Hán trong ô tên quy tắc hiển thị phông Khải
        for e in sl['els']:
            if e['n'] in ('Tên nét', 'Cách viết'):
                for p in e['tx']['p']:
                    for r in p['runs']:
                        if re.search('[一-鿿]', r['t']): r['f'] = 'KaiTi'; r['sz'] = 20.0
    out.append(quy_tac('汉字结构 · Cấu tạo chữ Hán', 'Nhìn chữ xem gồm mấy phần, đặt cạnh nhau thế nào.', [('独体 · chữ đơn', '人 · 口 · 大', 'chỉ một phần'), ('左右 · trái – phải', '你 · 好 · 妈', '亻+ 尔 · 女 + 子 · 女 + 马'), ('上下 · trên – dưới', '爸 · 是 · 学', '父 + 巴 · 日 + 𤴓'), ('包围 · bao quanh', '国 · 问 · 这', '囗 + 玉 · 门 + 口 · 辶 + 文')], 'Biết bộ thủ thì đoán được nghĩa, dễ nhớ chữ'))
    out.append(grid_slide('常用部首 · Bộ thủ thường gặp', [('亻 你 · 他', 'Bộ nhân', 'người'), ('女 妈 · 她', 'Bộ nữ', 'phụ nữ'), ('口 吃 · 喝', 'Bộ khẩu', 'miệng, ăn nói'), ('氵 没 · 汉', 'Bộ thủy', 'nước'), ('讠 说 · 请', 'Bộ ngôn', 'lời nói'), ('木 杯 · 桌', 'Bộ mộc', 'cây, gỗ'), ('饣 饭 · 饺', 'Bộ thực', 'đồ ăn'), ('日 星 · 明', 'Bộ nhật', 'mặt trời, thời gian')], 4))
    so = [('零', 'líng', 0), ('一', 'yī', 1), ('二', 'èr', 2), ('三', 'sān', 3), ('四', 'sì', 4), ('五', 'wǔ', 5), ('六', 'liù', 6), ('七', 'qī', 7), ('八', 'bā', 8), ('九', 'jiǔ', 9), ('十', 'shí', 10)]
    out.append(the('数字 · Số đếm 0–10', '跟读', 'Bấm nghe, đọc theo; vừa đọc vừa giơ tay ra số.', [[(c, f's-{n}', f'{n} · {p}') for c, p, n in so[:6]], [(c, f's-{n}', f'{n} · {p}') for c, p, n in so[6:]]], sz=58.0, psz=24.0))
    def viet_so(title, cs):
        s = base(title, 'sc', tabs=False); instr(s, '写一写', 'Xem chữ chạy, viết theo vào vở.'); s['steps'] = []; n = len(cs); w = min(21.0, (92.0 - (n - 1) * 1.6) / n); x = 50 - (n * w + (n - 1) * 1.6) / 2
        for c, p, k in cs:
            gw = min(w - 2.0, 17.0); s['els'] += [BOX(x, 32.0, w, 50.0, CREAM, '#e6d3a6', 0.07, n='Thẻ'), G_(c, x + (w - gw) / 2, 34.0, gw), T(x, 36.0 + gw * 16 / 9, w, 9.0, [[run(f'{k} · ', 24.0, BROWN2, 'Calibri'), run(p, 26.0, RED, 'Calibri', b=1)]], al='ctr', wrap=False)]; x += w + 1.6
        return s
    out.append(viet_so('写数字 · Viết số (1)', so[1:6])); out.append(viet_so('写数字 · Viết số (2)', so[6:]))
    out.append(quy_tac('数字 · Đọc số từ 11 đến 100', 'Tiếng Trung đọc số giống tiếng Việt: hàng chục trước, hàng đơn vị sau.', [('11 = 10 + 1', '十一 shíyī', '12 十二 · 15 十五 · 19 十九'), ('20 = 2 × 10', '二十 èrshí', '30 三十 · 50 五十 · 90 九十'), ('21 = 20 + 1', "二十一 èrshíyī", '35 三十五 · 48 四十八'), ('100', '一百 yìbǎi', '99 九十九 → 100 一百')], '11 đọc 十一, KHÔNG đọc 一十一'))
    out.append(the('读数字 · Nghe và đọc số', '跟读', 'Bấm để nghe, đọc theo.', [[('十一', 's-11', '11'), ('十二', 's-12', '12'), ('二十', 's-20', '20'), ('二十一', 's-21', '21')], [('三十五', 's-35', '35'), ('四十八', 's-48', '48'), ('九十九', 's-99', '99'), ('一百', 's-100', '100')]], sz=46.0, psz=26.0))
    s = danh_dau('读一读 · Nhìn số, đọc bằng tiếng Trung', 'Đọc to số, rồi bấm xem đáp án.', [('8', '八'), ('14', '十四'), ('20', '二十'), ('27', '二十七'), ('36', '三十六'), ('55', '五十五'), ('79', '七十九'), ('100', '一百')], '读一读')
    for e in s['els']:
        if e['n'] == 'Đáp án': e['tx']['p'][0]['runs'][0]['f'] = 'KaiTi'
        if e['n'] == 'Pill label': pass
    out.append(s)
    def cau_(title, ds):
        s = base(title, 'kw', tabs=False); instr(s, '课堂用语', 'Bấm nghe, đọc theo; bấm chuột để xem nghĩa.'); s['steps'] = []; n = len(ds); H = min(15.0, 63.0 / n - 1.4)
        for i, (z, p, v, a) in enumerate(ds):
            y = 27.5 + i * (H + 1.4); s['els'].append(BOX(4.0, y, 92.0, H, CREAM if i % 2 == 0 else '#ffffff', '#e6d3a6', 0.14, n='Khung'))
            s['els'].append(T(14.0, y, 50.0, H, [[run(p, 19.0, RED, 'Calibri')], [run(z, 32.0, INK, 'KaiTi')]], wrap=False, n='Câu')); e = T(64.0, y, 31.0, H, v, 22.0, BROWN, 'Calibri', 'r', hid=True, n='Nghĩa'); s['els'].append(e); s['steps'].append(show(e['id']))
            j = nid('am'); s['els'].append({'id': j, 'n': 'Nghe', 'x': 5.0, 'y': y + H / 2 - 3.0, 'w': 8.0, 'h': 6.0, 'g': 'roundRect', 'rad': .5, 'fill': {'c': '#8a5a2b'}, 'audio': P_ + a + '.mp3', 'trg': 1, 'tx': {'anchor': 'ctr', 'ins': [.2, .2, .2, .2], 'wrap': False, 'p': [{'runs': [{'t': '▶ Nghe', 'sz': 13.0, 'b': 1, 'c': '#fffaf0', 'f': 'Calibri'}], 'al': 'ctr'}]}}); s.setdefault('trg', {})[j] = [{'id': j, 'a': 'play'}]
        return s
    out.append(cau_('课堂用语 · Cô giáo nói', [('现在上课。', 'Xiànzài shàng kè.', 'Chúng ta vào học nhé.', 'l-1'), ('请打开书。', 'Qǐng dǎkāi shū.', 'Các em mở sách.', 'l-2'), ('请跟我读。', 'Qǐng gēn wǒ dú.', 'Hãy đọc theo cô.', 'l-3'), ('请你读。', 'Qǐng nǐ dú.', 'Mời em đọc.', 'l-4'), ('请坐。', 'Qǐng zuò.', 'Mời ngồi.', 'l-6')]))
    out.append(cau_('课堂用语 · Học viên nói', [('请再说一遍。', 'Qǐng zài shuō yí biàn.', 'Xin cô nói lại một lần nữa.', 'l-8'), ('老师，请慢点儿说。', 'Lǎoshī, qǐng màn diǎnr shuō.', 'Thưa cô, xin cô nói chậm một chút.', 'l-9'), ('这个是什么意思？', 'Zhège shì shénme yìsi?', 'Cái này nghĩa là gì ạ?', 'l-10'), ('老师，再见！', 'Lǎoshī, zàijiàn!', 'Em chào cô ạ!', 'l-12')]))
    out.append(tong_('小结 · Tổng kết phần nhập môn', [('Phát âm', ['21 thanh mẫu', 'bảng vận mẫu', '4 thanh điệu + thanh nhẹ', 'ˇ + ˇ → ˊ + ˇ', '不 bú · 一 yí / yì']), ('Chữ Hán', ['横 竖 撇 捺', '点 提 折 钩', 'Ngang trước, sổ sau', 'Trái trước, phải sau', 'Trên trước, dưới sau']), ('Số đếm', ['一 二 三 四 五', '六 七 八 九 十', '11 十一 · 20 二十', '35 三十五', '100 一百'])]))
    out += cuoi(['2.  Quay video đếm từ 0 đến 20', '3.  Viết vào vở: 一 đến 十, mỗi chữ một dòng'], 'Bài 1')
xong(out)
