"""Buổi Ôn tập (r1, r2) và Thi cuối khóa (kt) cho các cuốn làm bằng tools/h2.py. Dữ liệu: tools/noi_dung/<cuốn>-<mã>.py + điểm ngữ pháp <cuốn>-gp.py (mẫu: hsk-2-r1, r2, kt).
python3 tools/on_tap.py hsk-2 r1 → r1.json, skills-r1.json, slides-r1.json (kèm bài nói mẫu). kt: thêm đường dẫn PDF 学练手册 để cắt tranh đề."""
import json, os, sys, copy, random, shutil, re, subprocess, ast
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); ROOT = os.path.dirname(HERE) + '/'
SACH, K = sys.argv[1:3]; C = ROOT + f'content/{SACH}/'; CAP = SACH[-1]
os.environ['YY_BOOK_DIR'] = f'content/{SACH}'; os.environ['YY_KEY'] = K; H3 = SACH == 'hsk-3'; TOTAL = 18 if H3 else 15
D, GP = {}, {}; exec(open(HERE + f'/noi_dung/{SACH}-{K}.py').read(), D); exec(open(HERE + f'/noi_dung/{SACH}-gp.py').read(), GP); GP = GP['GP']
BAI = {'r1': range(1, 11), 'r2': range(11, TOTAL + 1), 'kt': range(1, TOTAL + 1)}[K]; BAI = [str(n) for n in BAI]; P_ = f'{BAI[0]}–{BAI[-1]}'
TEN = {'r1': ('复习一', 'Fùxí yī', f'Ôn tập 1 · Bài {P_}'), 'r2': ('复习二', 'Fùxí èr', f'Ôn tập 2 · Bài {P_}'), 'kt': ('结业考试', 'Jiéyè kǎoshì', f'Thi cuối khóa · Đề HSK {CAP} + HSKK')}[K]
TKN = TEN[2].split(' · ')[0]
import btvn_hsk2 as bt
bt.C = C; mc, W2 = bt.mc, bt.W2
if H3: from tu_hsk3 import kiem
else: from tu_hsk2 import kiem
L = {n: json.load(open(C + f'{n}.json')) for n in BAI}; S = {n: json.load(open(C + f'skills-{n}.json')) for n in BAI}
def lesson_V(n):
    f = HERE + f'/noi_dung/{SACH}-{n}.py'
    if os.path.exists(f): d = {}; exec(open(f).read(), d); return d['V']
    src = open(HERE + f'/dung_slides_{SACH.replace("-", "")}_bai{n}.py').read(); a = src.index('\nV = {') + 5; return ast.literal_eval(src[a:src.index('\n}\n', a) + 2])
rnd = random.Random({'r1': 11, 'r2': 12, 'kt': 13}[K])

# ================= các gian =================
def merge(t, hall, i, sl, bo=0, ns=None, toi=99, **kw):
    """lấy câu thứ bo…bo+sl của phần i ở từng bài; toi = tối đa bao nhiêu câu (chọn trải đều)"""
    its = []
    for n in ns or BAI: q = S[n]['halls'][hall]['parts'][i]['items']; its += copy.deepcopy(q[bo:bo + sl] or q[:sl])
    if len(its) > toi: its = [its[j * len(its) // toi] for j in range(toi)]
    d = dict(t=t, items=its); d.update(kw); return d
def part(n, hall, i, t, **kw): p = copy.deepcopy(S[n]['halls'][hall]['parts'][i]); p['t'] = t; p.update(kw); return p
cast = {}
for n in BAI: cast.update(S[n]['cast'])
def dung(h):
    s = [x['s'] for p in h.get('parts', []) for it in p['items'] for x in it.get('tts', []) + it.get('lines', [])]; return [x for x in dict.fromkeys(s) if x != 'yy' and x in cast][:6]
np_ = lambda n: [x for x in copy.deepcopy(S[n]['halls']['on-co']['parts'][2]['items'])]
if K != 'kt':
    m = 1 if len(BAI) > 6 else 2; cuoi = BAI[-3:]
    g3 = [BAI[i * len(BAI) // 3:(i + 1) * len(BAI) // 3] for i in range(3)] if len(BAI) > 6 else [BAI[:2], BAI[2:4], BAI[4:]]
    VT = {'parts': [merge('Phần 1 · Nghe từ, chọn nghĩa', 'van-thanh', 0, m, 2, note='Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.'), merge('Phần 2 · Nghe câu, chọn ảnh', 'van-thanh', 2, 1, 1, toi=6),
                    merge('Phần 3 · Nghe hội thoại, chọn câu đúng', 'van-thanh', 3, 1, 1, toi=6), part(BAI[-1], 'van-thanh', 4, 'Phần 4 · Nghe hội thoại, điền từ')]}
    LD = {'parts': [merge('Phần 1 · Nói theo bài khóa', 'luan-dao', 0, m, 3, note='Nghe giọng mẫu rồi bấm 🎤 nói theo.'), merge('Phần 2 · Trò chuyện cùng YAOYAO', 'luan-dao', 1, 1, 2, note='YAOYAO hỏi, em trả lời bằng câu của mình.', toi=8), merge('Phần 3 · Nhìn ảnh, nói một câu', 'luan-dao', 2, 1, 1, toi=5)]}
    TT = {'parts': [merge('Phần 1 · Nhận mặt chữ', 'tang-thu', 0, m, 3, note='Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.')] + [part(D.get('DOAN', BAI[-2]), 'tang-thu', i, t) for i, t in ((1, 'Phần 2 · Đọc đoạn văn'), (2, 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai'))] + [merge('Phần 4 · Nối câu hỏi với câu trả lời', 'tang-thu', 4, 1, ns=[BAI[1], BAI[-1]])]}
    HM = {'parts': [merge('Phần 1 · Viết chữ theo nét', 'han-mac', 0, 1, 3, toi=8, note='Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.'), merge('Phần 2 · Sắp xếp thành câu', 'han-mac', 1, m, 3, toi=8), merge('Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'han-mac', 2, m, 1, toi=8, note='Bật bàn phím tiếng Trung (pinyin) để gõ.')]}
    nh = lambda g: f'Bài {g[0]}' + (f'–{g[-1]}' if len(g) > 1 else '')
    OC = {'parts': [dict(t=f'Phần {i} · Ngữ pháp {nh(g)}', items=[x for n in g for x in np_(n)[:3 if len(BAI) < 7 else 2]], k=f'Ngữ pháp {nh(g)}', go=f'Cẩm Nang {nh(g)}') for i, g in enumerate(g3, 1)] +
          [merge('Phần 4 · Sắp xếp thành câu', 'on-co', 4, 1, 1, toi=6, k='Trật tự câu', go='Hàn Mặc Hiên'), merge('Phần 5 · Nối câu hỏi với câu trả lời', 'on-co', 3, 1, ns=[BAI[-1], BAI[2]], k='Hỏi – đáp', go='Tàng Thư Các')]}
    kc = lambda i, t, hsk, k, go, toi, bo=2, **kw: merge(t, 'khoa-cu', i, 1 if len(BAI) > 6 else 2, bo, toi=toi, hsk=hsk, k=k, go=go, **kw)
    KC = {'test': True, 'minutes': 40, 'title': f'Đề thử HSK cấp {CAP} · {TEN[2]}', 'intro': 'Đề gồm phần nghe, đọc và viết. Làm hết rồi bấm Nộp bài; đáp án và điểm hiện sau khi nộp. Em được thi lại nhiều lần, web giữ điểm cao nhất.', 'parts': [
        kc(0, 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'HSK · Nghe', 'Nghe: từ và hình', 'Vấn Thanh Đường', 5), kc(1, 'Phần 2 · Nghe câu, chọn ảnh', 'HSK · Nghe', 'Nghe: câu và hình', 'Vấn Thanh Đường', 5), kc(2, 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'HSK · Nghe', 'Nghe: hỏi – đáp', 'Giảng Đường: bài khóa', 8),
        kc(3, 'Phần 4 · Nhìn ảnh, chọn từ', 'HSK · Đọc', 'Đọc: từ và hình', 'Giảng Đường: slide từ vựng', 5, 1), kc(4, 'Phần 5 · Chọn từ điền vào chỗ trống', 'HSK · Đọc', 'Đọc: dùng từ đúng', 'Cẩm Nang', 10), merge('Phần 6 · Nối câu hỏi với câu trả lời', 'khoa-cu', 5, 1, ns=[BAI[-2]], hsk='HSK · Đọc', k='Đọc: hỏi – đáp', go='Tàng Thư Các'),
        kc(6, 'Phần 7 · Sắp xếp thành câu', 'HSK · Viết', 'Viết câu', 'Hàn Mặc Hiên', 6)]}
    HALLS = {'van-thanh': VT, 'luan-dao': LD, 'tang-thu': TT, 'han-mac': HM, 'luyen-cong': {'count': 15, 'minutes': 8}, 'on-co': OC, 'khoa-cu': KC}
else:
    nua = len(BAI) // 2
    OC = {'parts': [dict(t=f'Phần 1 · Ngữ pháp Bài 1–{nua}', items=[x for n in BAI[:nua] for x in np_(n)[3:4]], k=f'Ngữ pháp Bài 1–{nua}', go='Cẩm Nang · Tra ngữ pháp'), dict(t=f'Phần 2 · Ngữ pháp Bài {nua + 1}–{TOTAL}', items=[x for n in BAI[nua:] for x in np_(n)[3:4]], k=f'Ngữ pháp Bài {nua + 1}–{TOTAL}', go='Cẩm Nang · Tra ngữ pháp'),
          merge('Phần 3 · Sắp xếp thành câu', 'on-co', 4, 1, 2, toi=6, k='Trật tự câu', go='Hàn Mặc Hiên'), merge('Phần 4 · Thi nói HSKK · Nghe rồi nhắc lại', 'luan-dao', 0, 1, 4, toi=8, note='Bấm ▶ nghe câu mẫu, rồi bấm 🎤 nhắc lại cả câu.', k='Nói: nhắc lại', go='Luận Đạo'),
          dict(t='Phần 5 · Thi nói HSKK · Trả lời câu hỏi', items=[{'type': 'chat', 'q': q, 'tts': [{'s': 'yy', 't': q}], 'model': md, 'keys': ks} for q, md, ks in D['NOI_THI']], note='Nghe câu hỏi, trả lời bằng câu của em.', k='Nói: trả lời', go='Luận Đạo')]}
    im = lambda t: {'img': D['IM'] + t + '.webp', 'alt': '', 'fit': 1}; A6 = 'ABCDEF'; W, N = D.get('GIONG', {'F': 'wx', 'M': 'lm'}), 'yy'
    PT = lambda t, hsk, k, go, items, **x: dict({'t': t, 'hsk': hsk, 'k': k, 'go': go, 'items': items}, **x)
    hd = lambda a, b, v: [{'s': W[v[0]], 't': a}, {'s': W[v[1]], 't': b}]; opl = lambda s: s.split()
    chung = lambda x: f'Năm câu dùng chung một bộ ảnh.' + (f' Ảnh {x} là ví dụ của đề nên không dùng cho câu nào.' if x else '')
    def thoai(s): return [{'s': W[x[0]], 't': x[2:]} for x in s.split('|')]
    KC = {'test': True, 'minutes': 55, 'title': f'Đề thi thử HSK cấp {CAP} · Thi cuối khóa', 'intro': 'Đề 60 câu: nghe 25 câu, đọc 25 câu, viết 10 câu. Khi thi thật mỗi câu nghe đọc hai lần, em bấm ▶ nghe tối đa hai lần nhé. Làm hết rồi bấm Nộp bài; đáp án và điểm hiện sau khi nộp. Em được thi lại nhiều lần, web giữ điểm cao nhất.', 'parts': [
        PT('Phần 1 · Câu 1–5 · Nghe câu, chọn ảnh', '听力 · 第一部分', 'Nghe: câu và hình', 'Vấn Thanh Đường', [dict(type='lpic', tts=[{'s': 'wx' if i % 2 else 'lm', 't': z}], zh=z, opts=[im(f'{i}{c}') for c in 'abc'], ans=A6.index(a), ex=e) for i, (z, a, e) in enumerate(D['N1'], 1)]),
        PT('Phần 2 · Câu 6–10 · Nghe hội thoại, chọn ảnh', '听力 · 第二部分', 'Nghe: hội thoại và hình', 'Giảng Đường: bài khóa', [dict(type='lpic', tts=hd(a, b, v), zh=f'{a} — {b}', opts=[im(f'6{c}') for c in 'abcdef'], ans=A6.index(x), ex=e) for a, b, v, x, e in D['N2']], note=chung('D')),
        PT('Phần 3 · Câu 11–15 · Nghe hội thoại, chọn ảnh', '听力 · 第二部分', 'Nghe: hội thoại và hình', 'Giảng Đường: bài khóa', [dict(type='lpic', tts=hd(a, b, v), zh=f'{a} — {b}', opts=[im(f'11{c}') for c in 'abcde'], ans=A6.index(x), ex=e) for a, b, v, x, e in D['N3']], note=chung('')),
        PT('Phần 4 · Câu 16–25 · Nghe hội thoại, trả lời câu hỏi', '听力 · 第三部分', 'Nghe: hội thoại', 'Vấn Thanh Đường', [dict(type='mcq', tts=thoai(s) + [{'s': N, 't': q}], opts=opl(o), ans=A6.index(a), al='Nghe hội thoại và câu hỏi', ex=' '.join({'F': '女：', 'M': '男：'}[x[0]] + x[2:] for x in s.split('|')) + f' 问：{q} → {opl(o)[A6.index(a)]}') for s, q, o, a in D['N4']]),
        PT('Phần 5 · Câu 26–30 · Đọc câu, chọn ảnh', '阅读 · 第一部分', 'Đọc: câu và hình', 'Tàng Thư Các', [dict(type='lpic', doc=1, zh=z, opts=[im(f'26{c}') for c in 'abcdef'], ans=A6.index(a), ex=e) for z, a, e in D['D1']], note=chung('D')),
        PT('Phần 6 · Câu 31–35 · Chọn từ điền vào chỗ trống', '阅读 · 第二部分', 'Đọc: dùng từ đúng', 'Cẩm Nang', [dict(type='mcq', zh=z, opts=D['KHO'], ans=D['KHO'].index(a), ex=e) for z, a, e in D['D2']], note='Từ 完 là ví dụ của đề nên không dùng cho câu nào.'),
        PT('Phần 7 · Câu 36–45 · Nối câu với câu trả lời', '阅读 · 第三部分', 'Đọc: hỏi – đáp', 'Tàng Thư Các', [dict(type='match', pairs=[list(p) for p in x], ex=' · '.join(f'{a} → {b}' for a, b in x)) for x in D['D3']]),
        PT('Phần 8 · Câu 46–50 · Đọc đoạn ngắn, trả lời câu hỏi', '阅读 · 第四部分', 'Đọc: đoạn ngắn', 'Tàng Thư Các', [dict(type='mcq', zh=f'{z}\n★ {q}', opts=opl(o), ans=A6.index(a), ex=e) for z, q, o, a, e in D['D4']]),
        PT('Phần 9 · Câu 51–55 · Chọn bộ phận còn thiếu của chữ', '书写 · 第一部分', 'Viết: bộ phận của chữ', 'Hàn Mặc Hiên', [dict(type='mcq', q=f'Chữ còn thiếu bộ phận nào? ({p})', pic=im(f'5{i}'), opts=D['BO'], ans=D['BO'].index(b), ex=f'{h} {p}: cần bộ phận {b}.') for i, (h, p, b) in enumerate(D['V1'], 1)], note='Bộ phận 十 là ví dụ của đề nên không dùng cho câu nào.'),
        PT('Phần 10 · Câu 56–60 · Viết chữ theo phiên âm', '书写 · 第二部分', 'Viết: chữ Hán', 'Hàn Mặc Hiên', [dict(type='picw', q=f'Gõ MỘT chữ Hán vào chỗ trống: {z}', model=a, acc=[a], ex=re.sub('（.*?）', a, z)) for z, a in D['V2']], note='Bật bàn phím tiếng Trung (pinyin), chỉ gõ chữ còn thiếu.')]}
    HALLS = {'on-co': OC, 'khoa-cu': KC}
    if len(sys.argv) > 3:   # cắt tranh đề
        from PIL import Image; import numpy as np
        os.makedirs(C + D['IM'], exist_ok=True); pg = {}
        for tr, t, b in D['O']:
            if tr not in pg:
                p = str(D.get('TRANG0', 153) + tr); subprocess.run(['pdftoppm', '-r', '300', '-singlefile', '-png', '-f', p, '-l', p, sys.argv[3], f'/tmp/de{tr}'], check=True); pg[tr] = Image.open(f'/tmp/de{tr}.png').convert('RGB')
            x = pg[tr]; fx, fy = x.width / 653.33, x.height / 946.4; a = x.crop((int(b[0] * fx), int(b[1] * fy), int(b[2] * fx), int(b[3] * fy)))
            if not t.startswith('5') or t in ('5a', '5b', '5c'):
                z = np.array(a.convert('L')) < 225; r = np.where(z.mean(1) > .01)[0]; c = np.where(z.mean(0) > .01)[0]; a = a.crop((max(0, c[0] - 6), max(0, r[0] - 6), min(a.width, c[-1] + 7), min(a.height, r[-1] + 7)))
            a = a.point(lambda v: 255 if v > 246 else v); a.thumbnail((560, 560)); a.save(C + D['IM'] + t + '.webp', quality=86)
for h in HALLS.values():
    if h.get('parts') and h is not HALLS.get('han-mac'): h['cast'] = dung(h) or list(cast)[:3]
json.dump({'lesson': K, 'noPy': True, 'cast': cast, 'halls': HALLS}, open(C + f'skills-{K}.json', 'w'), ensure_ascii=False, indent=1)

# ================= json =================
vocab, co = [], set()
for n in BAI:
    for v in L[n]['vocab']:
        if v['h'] not in co: co.add(v['h']); vocab.append(v)
d = {'lesson': K, 'title': f'{TEN[0]} · {TEN[2]}'}
if K != 'kt': d['giangDuong'] = {'source': f'tổng hợp Bài {P_}', 'slides': f'slides-{K}.json'}
d['vocab'] = vocab
d['camNang'] = {'vocab': [x for n in BAI for x in L[n]['camNang']['vocab']], 'gram': [g for n in BAI for g in L[n]['camNang']['gram']], 'keys': D['KEYS']}
if K != 'kt':
    def deu(k, tong):
        r = []; i = 1
        while len(r) < tong and i < 12:
            for n in BAI:
                c = L[n]['loiDai'].get(k, [])
                if i < len(c) and len(r) < tong: r.append(copy.deepcopy(c[i]))
            i += 1
        return r
    d['loiDai'] = {'onTap': {'hopqua': [({**h, 'img': f'content/{SACH}/' + h['img']} if h.get('img') else h) for h in D['HOP']]}, 'kantu': deu('kantu', 12), 'qieshuiguo': deu('qieshuiguo', 8), 'guoqiao': deu('guoqiao', 5)}
    bt.reset()
    d['homework'] = {'parts': [{'t': '1. Chọn đáp án đúng', 'items': [mc(q, rnd.sample(o, len(o)), o[0], ex) for q, o, ex in D['BTVN_MC']]}, {'t': '2. Viết câu tiếng Trung (gõ chữ Hán)', 'note': 'Mỗi câu dùng đúng điểm ngữ pháp trong ngoặc.', 'items': [W2(*x) for x in D['BTVN_VIET']]},
        {'t': '3. Nộp trên Google Classroom', 'items': [{'id': K + '-video', 'type': 'photo', 'q': f'Quay video 1,5–2 phút, nói theo chủ đề “{D["NOI_"]["chu"]}” (xem Bài nói mẫu ở Giảng Đường).'}]}]}
json.dump(d, open(C + f'{K}.json', 'w'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json')); Lx = idx.setdefault('lessons', {}); Lx[K] = {'title': d['title'], 'file': f'{K}.json'}
idx['lessons'] = dict(sorted(Lx.items(), key=lambda kv: (len(kv[0]), kv[0]))); json.dump(idx, open(C + 'index.json', 'w'), ensure_ascii=False, indent=1)
print(K, {k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in HALLS.items()}, 'BTVN', sum(len(p['items']) for p in d.get('homework', {}).get('parts', [])), 'từ', len(vocab))
if K == 'kt': sys.exit()

# ================= slide =================
os.environ['YY_LABEL'] = TKN
g = {'__file__': HERE + '/hsk2_khung.py', '__name__': 'khung', 'ROOT_': ROOT}; exec(compile(open(HERE + '/hsk2_khung.py').read(), 'hsk2_khung.py', 'exec'), g)
src = open(HERE + '/dung_slides_on_tap_hsk1.py').read(); a = src.index('def gp_slide('); exec('import re\n' + src[a:src.index('\nnhom = ', a)], g)
M = g['M']; O = C + f'media/{K}/'; os.makedirs(O, exist_ok=True); T_, ST = g['text_of'], g['set_text']
for f in ('header.webp', 'logo.webp', 'nv-yaoyao.webp', 'nv-hong.webp', 'nv-mac.webp'): shutil.copy(C + f'media/{BAI[-1]}/{f}', O)
import chuan_bi_hsk2 as cb
cb.C = C; cb.cau_dong_luc(K, *D['CDL'])
def A(ref): n, f = ref.split('/'); f += '' if '.' in f else '.webp'; shutil.copy(C + f'media/{n}/{f}', O + f'b{n}-{f}'); return f'b{n}-{f}'
VS = {n: lesson_V(n) for n in BAI}; V = {}
for n in BAI: V.update(VS[n])
g['V'] = V
for h in V: g['V_MEAN'][h] = V[h][2]; g['LEX'][h] = V[h][0]
from lex_hsk2 import LEX
g['LEX'].update({k: v for k, v in LEX.items() if k not in g['LEX']})
out = [(g['cover_hsk3'] if H3 else g['cover_hsk2'])(TKN, TEN[0], TEN[2]), g['banner'](g['B1'], '复', TEN[0], TEN[1], TEN[2], M + A(D['BIA']))]
def nhan(s, w, sz):
    for e in s['els']:
        if T_(e) == K: ST(e, '复')
        if T_(e) == 'Bài': ST(e, 'Ôn tập'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = sz; e.update(w=w)
nhan(out[1], 14.0, 22.0); g['fit_titles'](out[0], out[1])
ng = sum(len(GP[int(n)]) for n in BAI)
out.append(g['objectives'](TEN[0], TEN[2], TEN[1], [(f'{len(vocab)} từ', f'Ôn từ vựng Bài {P_}'), (f'{ng} điểm ngữ pháp', 'Ví dụ → công thức'), ('综合练习', 'Bài tập tổng hợp'), ('说一说', D['NOI_']['chu'])])); nhan(out[-1], 13.0, 20.0)
cap = [BAI[i:i + 2] for i in range(0, len(BAI), 2)] if len(BAI) > 8 else [[n] for n in BAI]
for c in cap:
    ws = [w for n in c for w in VS[n] if len(V[w][2]) < 24]; tot = [w for w in ws if w not in D['THE'] and len(w) > 1]; ws = tot if len(tot) > 4 else ws; co = rnd.sample(ws, 5); ms = [V[w][2] for w in co]; r = ms[:]
    while any(x == y for x, y in zip(r, ms)): rnd.shuffle(r)
    out.append(g['noi_tu'](f'Ôn từ · Bài {"–".join(c)} · Nối từ', [(V[h][0], h) for h in co], r))
out += g['flash_slides'](D['THE'], f'Ôn từ · Bài {P_}', 42)
for n in BAI: out.append(g['gp_slide'](f'Ngữ pháp · Bài {n}', GP[int(n)]))
BT = 'Bài tập tổng hợp · 综合练习'
for i, (bank, cau) in enumerate(D['DIEN']): out.append(g['fill_multi'](BT, '选词填空', 'Chọn từ điền vào chỗ trống.', bank, cau, bd=1 + sum(len(x[1]) for x in D['DIEN'][:i])))
for c in D['CHON']: out.append(g['choice_slide'](BT, '选择', 'Chọn đáp án đúng.', c, below=True))
out.append(g['dat_vi_tri']('Bài tập tổng hợp · Đặt từ vào chỗ đúng', D['VITRI']))
for x in D['XEP']: out.append(g['order_slide']('Bài tập tổng hợp · 连词成句', x, grammar=False))
out.append(g['pic_fill_ngang'](BT, '看图说话', 'Nhìn tranh, nói một câu.', [(A(x[0]),) + tuple(x[1:]) for x in D['TRANH']]))
out.append(g['speak_slide']('Luyện nói · 课堂活动', 'Hỏi đáp', 'Hai bạn một nhóm, hỏi nhau.', D['HOI'], side=M + A(D['ANHNOI']), box_title='Câu hỏi gợi ý', rh=10.6, y0=26.0))
nd = D['NOI_']; out += g['bai_noi'](nd['tieu'], nd['de'], nd['doan'])
for z in [z for z, _ in nd['doan']] + [q for q, _ in D['HOI']] + [x[2] for n in BAI for x in GP[int(n)]] + [''.join(x) for _, c in D['DIEN'] for x in c] + [y[1] for x in D['XEP'] for y in x] + [re.sub('_+', y[1][y[2]], y[0]) for x in D['CHON'] for y in x]:
    if kiem(z, int(BAI[-1]), None): print('!!', z, kiem(z, int(BAI[-1]), None))
out.append(g['btvn_slide'](['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Làm đề thử HSK ở gian Khoa Cử', '3.  Quay video 1,5–2 phút theo bài nói mẫu, nộp Google Classroom', '☆ Bài tập khuyến khích', '1.  Ôn lại từ ở Cẩm Nang và các gian luyện tập', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
for e in out[-1]['els']:
    if T_(e) == f'BTVN · BÀI {K}': ST(e, 'BTVN · ' + TKN.upper())
    if T_(e) == f'BTVN · Bài {K}': ST(e, 'BTVN · ' + TKN)
out.append(g['tam_biet'](D['HEN'])); g['finish'](out)
subprocess.run(['python3', HERE + '/bai_noi.py', SACH, K], check=True)
