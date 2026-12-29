"""Buổi Tổng kết (学习小结) cho các bài làm bằng tools/h2.py — MỘT tệp dữ liệu tools/noi_dung/<cuốn>-x<k>.py (mẫu: hsk-2-x4.py).
Chạy: python3 tools/tong_ket.py hsk-2 x4   → <mã>.json, skills-<mã>.json, slides-<mã>.json (kèm bài nói mẫu)."""
import json, os, sys, copy, random, shutil, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); ROOT = os.path.dirname(HERE) + '/'
SACH, K = sys.argv[1:3]; C = ROOT + f'content/{SACH}/'
os.environ['YY_BOOK_DIR'] = f'content/{SACH}'; os.environ['YY_KEY'] = K; H3 = SACH == 'hsk-3'
D = {}; exec(open(HERE + f'/noi_dung/{SACH}-{K}.py').read(), D)
BAI = D['BAI']; SO = int(K[1:]); SOZ = '零一二三四五六七八九'[SO]; P = f'{BAI[0]}–{BAI[-1]}'; TKN = f'Tổng kết {SO}'
import btvn_hsk2 as bt
bt.C = C; mc, W2 = bt.mc, bt.W2
if H3: from tu_hsk3 import kiem
else: from tu_hsk2 import kiem
L = {n: json.load(open(C + f'{n}.json')) for n in BAI}; S = {n: json.load(open(C + f'skills-{n}.json')) for n in BAI}
BV = {}
for n in BAI: d_ = {}; exec(open(HERE + f'/noi_dung/{SACH}-{n}.py').read(), d_); BV[n] = d_
rnd = random.Random(SO * 7)

# ================= các gian =================
def merge(title, hall, i, sl, ns=None, **kw):
    items = []
    for n in ns or BAI: items += copy.deepcopy(S[n]['halls'][hall]['parts'][i]['items'][:sl])
    d = dict(t=title, items=items); d.update(kw); return d
def part(n, hall, i, t): p = copy.deepcopy(S[n]['halls'][hall]['parts'][i]); p['t'] = t; return p
cast = {}
for n in BAI: cast.update(S[n]['cast'])
CAST = [k for k in cast if k != 'yy']; B1, B2, B3 = BAI[0], BAI[1], BAI[-1]
VT = {'cast': CAST, 'parts': [
    merge(f'Phần 1 · Nghe từ, chọn nghĩa (Bài {P})', 'van-thanh', 0, 2, note='Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.'),
    merge('Phần 2 · Nghe câu, chọn ảnh', 'van-thanh', 2, 1), merge('Phần 3 · Nghe hội thoại, chọn câu đúng', 'van-thanh', 3, 2), part(B2, 'van-thanh', 4, 'Phần 4 · Nghe hội thoại, điền từ')]}
LD = {'cast': CAST, 'parts': [
    merge('Phần 1 · Nói theo bài khóa', 'luan-dao', 0, 2, note='Nghe giọng mẫu rồi bấm 🎤 nói theo.'), merge('Phần 2 · Trò chuyện cùng YAOYAO', 'luan-dao', 1, 2, note='YAOYAO hỏi, em trả lời bằng câu của mình.'),
    merge('Phần 3 · Nhìn ảnh, nói một câu', 'luan-dao', 2, 1)]}
dn = D.get('DOAN', B3)
TT = {'cast': S[dn]['halls']['tang-thu']['cast'], 'parts': [
    merge(f'Phần 1 · Nhận mặt chữ (Bài {P})', 'tang-thu', 0, 3, note='Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.'),
    part(dn, 'tang-thu', 1, 'Phần 2 · Đọc đoạn văn'), part(dn, 'tang-thu', 2, 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai'), merge('Phần 4 · Nối câu hỏi với câu trả lời', 'tang-thu', 4, 1, [B2, B3])]}
HM = {'parts': [
    merge('Phần 1 · Viết chữ theo nét', 'han-mac', 0, 2, note='Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.'), merge('Phần 2 · Sắp xếp thành câu', 'han-mac', 1, 2),
    merge('Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'han-mac', 2, 2, note='Bật bàn phím tiếng Trung (pinyin) để gõ.')]}
OC = {'cast': CAST, 'parts': [part(n, 'on-co', 2, f'Phần {i} · Ngữ pháp Bài {n}: {D["NPTEN"][n]}') for i, n in enumerate(BAI, 1)] + [
    merge('Phần 4 · Nối câu hỏi – câu trả lời', 'on-co', 3, 1, [B2, B3], k='Hỏi – đáp', go=f'Giảng Đường Bài {P}'), merge('Phần 5 · Sắp xếp thành câu', 'on-co', 4, 2, [B2, B3], k='Trật tự câu', go='Hàn Mặc Hiên')]}
kc = lambda i, t, hsk, k, go, per, **kw: merge(t, 'khoa-cu', i, per, hsk=hsk, k=k, go=go, **kw)
KC = {'cast': CAST, 'parts': [
    kc(0, 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'HSK · Nghe phần 1', 'Nghe: từ và hình', 'Vấn Thanh Đường', 2), kc(1, 'Phần 2 · Nghe câu, chọn ảnh', 'HSK · Nghe phần 2', 'Nghe: câu và hình', 'Vấn Thanh Đường', 1),
    kc(2, 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'HSK · Nghe phần 3', 'Nghe: hỏi – đáp', 'Giảng Đường: bài khóa', 2), kc(3, 'Phần 4 · Nhìn ảnh, chọn từ', 'HSK · Đọc phần 1', 'Đọc: từ và hình', 'Giảng Đường: slide từ vựng', 1),
    kc(4, 'Phần 5 · Chọn từ điền vào chỗ trống', 'HSK · Đọc phần 2', 'Đọc: dùng từ đúng', 'Cẩm Nang', 2), kc(6, 'Phần 6 · Viết', 'HSK · Viết', 'Viết câu', 'Hàn Mặc Hiên', 1, note='Sắp xếp thẻ thành câu.')]}
HALLS = {'van-thanh': VT, 'luan-dao': LD, 'tang-thu': TT, 'han-mac': HM, 'luyen-cong': {'count': 15, 'minutes': 8}, 'on-co': OC, 'khoa-cu': KC}
json.dump({'lesson': K, 'noPy': True, 'cast': cast, 'halls': HALLS}, open(C + f'skills-{K}.json', 'w'), ensure_ascii=False, indent=1)

# ================= json =================
vocab = [v for n in BAI for v in L[n]['vocab']]; TEN = (f'学习小结{SOZ}', f'Xuéxí xiǎojié {["", "yī", "èr", "sān", "sì", "wǔ", "liù"][SO]}', f'{TKN} · Bài {P}')
d = {'lesson': K, 'title': f'{TEN[0]} · {TEN[2]}', 'giangDuong': {'source': f'tổng hợp Bài {P}', 'slides': f'slides-{K}.json'}, 'vocab': vocab}
d['camNang'] = {'vocab': [x for n in BAI for x in L[n]['camNang']['vocab']], 'gram': [g for n in BAI for g in L[n]['camNang']['gram']], 'keys': D['KEYS']}
pick = lambda k, cs: [x for n, c in zip(BAI, cs) for x in copy.deepcopy(L[n]['loiDai'][k][:c])]
d['loiDai'] = {'onTap': {'hopqua': [({**h, 'img': f'content/{SACH}/' + h['img']} if h.get('img') else h) for h in D['HOP']]}, 'kantu': pick('kantu', (3, 3, 3)), 'qieshuiguo': pick('qieshuiguo', (3, 3, 2)), 'guoqiao': pick('guoqiao', (2, 2, 1))}
bt.reset(); vt = D['BTVN_VIET']; ng = len(D['TDG'])
d['homework'] = {'parts': [{'t': '1. Chọn đáp án đúng', 'items': [mc(q, rnd.sample(o, len(o)), o[0], ex) for q, o, ex in D['BTVN_MC']]},
    {'t': '2. Viết câu tiếng Trung (gõ chữ Hán)', 'note': 'Mỗi câu dùng đúng điểm ngữ pháp trong ngoặc.', 'items': [W2(*x) for x in vt]},
    {'t': f'3. Tự đánh giá (学习小结 · sách tr.{D["TRANG"]})', 'items': [{'id': K + '-tdg', 'type': 'photo', 'q': f'Chép vào vở bảng tự đánh giá của sách: những từ em đã nhớ / chưa nhớ; {ng} điểm ngữ pháp — đánh dấu “Đã hiểu”, “Đã biết dùng”; ghi những điểm em cần cố gắng. Nộp ảnh trên Google Classroom.'}]}]}
json.dump(d, open(C + f'{K}.json', 'w'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json')); Lx = idx.setdefault('lessons', {}); Lx[K] = {'title': d['title'], 'file': f'{K}.json'}
idx['lessons'] = dict(sorted(Lx.items(), key=lambda kv: (len(kv[0]), kv[0]))); json.dump(idx, open(C + 'index.json', 'w'), ensure_ascii=False, indent=1)
print(K, {k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in HALLS.items()}, 'BTVN', sum(len(p['items']) for p in d['homework']['parts']))

# ================= slide =================
os.environ['YY_LABEL'] = TKN
g = {'__file__': HERE + '/hsk2_khung.py', '__name__': 'khung', 'ROOT_': ROOT}; exec(compile(open(HERE + '/hsk2_khung.py').read(), 'hsk2_khung.py', 'exec'), g)
M = g['M']; O = C + f'media/{K}/'; os.makedirs(O, exist_ok=True); T_, ST = g['text_of'], g['set_text']
for f in ('header.webp', 'logo.webp', 'nv-yaoyao.webp', 'nv-hong.webp', 'nv-mac.webp'): shutil.copy(C + f'media/{B3}/{f}', O)
import chuan_bi_hsk2 as cb
cb.C = C; cb.cau_dong_luc(K, *D['CDL'])
def A(ref):   # '10/mt-1' → chép ảnh vào media/<mã>, trả tên mới
    n, f = ref.split('/'); f += '' if '.' in f else '.webp'; shutil.copy(C + f'media/{n}/{f}', O + f'b{n}-{f}'); return f'b{n}-{f}'
def useV(n):
    V = {}
    for m in (n if isinstance(n, list) else [n]): V.update(BV[m]['V'])
    g['V'] = V
    for h in V: g['V_MEAN'][h] = V[h][2]; g['LEX'][h] = V[h][0]
    return V
from lex_hsk2 import LEX
g['LEX'].update({k: v for k, v in LEX.items() if k not in g['LEX']})
out = []; useV(BAI)
out.append((g['cover_hsk3'] if H3 else g['cover_hsk2'])('学习小结', TEN[0], f'{TKN} · Ôn tập Bài {P}')); out.append(g['banner'](g['B1'], '结', TEN[0], TEN[1], TEN[2], M + A(D['BIA'])))
for e in out[1]['els']:
    if T_(e) == 'Bài': ST(e, 'Tổng kết'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = 22.0; e.update(w=14.0)
g['fit_titles'](out[0], out[1])
out.append(g['objectives'](TEN[0], TEN[2], TEN[1], [(f'{len(vocab)} từ mới', f'Ôn lại từ vựng Bài {P}'), (f'{ng} điểm ngữ pháp', 'Đã hiểu? Đã biết dùng?'), ('综合练习', 'Bài tập tổng hợp'), ('说一说', D['NOI_']['chu'])]))
for e in out[-1]['els']:
    if T_(e) == K: ST(e, '结')
    if T_(e) == 'Bài': ST(e, 'Tổng kết'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = 20.0; e.update(w=13.0)
for n in BAI:
    V = useV(n); ws = [w for t in BV[n]['TM'] for w in t]
    for j in range(0, len(ws), 16): out.append(g['vocab_table'](f'Ôn từ · Bài {n}' + (f' ({j // 16 + 1})' if len(ws) > 16 else ''), ws[j:j + 16], j + 1))
    co = rnd.sample([w for w in ws if len(V[w][2]) < 24], 5); ms = [V[w][2] for w in co]; r = ms[:]
    while any(a == b for a, b in zip(r, ms)): rnd.shuffle(r)
    out.append(g['noi_tu'](f'Ôn từ · Bài {n} · Nối từ', [(V[h][0], h) for h in co], r))
useV(BAI); out += g['flash_slides'](D['THE'], f'Ôn từ · Bài {P}', 42)
for t, rows, note in D['NP']: out.append(g['gram_list'](t, 'Ôn lại các điểm ngữ pháp.', rows, note=note))
HD = ['Điểm ngữ pháp', 'Đã hiểu / Đã biết dùng', 'Ví dụ']; OK_ = '☐ 理解　☐ 会用'; nn = (ng + 4) // 5
for i in range(nn):
    a, b = i * ng // nn, (i + 1) * ng // nn
    out.append(g['table_slide'](f'学习小结 · Tự đánh giá ({i + 1}/{nn})', '理解 · 会用', 'Em đã hiểu và đã biết dùng chưa?', HD, [(x, OK_, y) for x, y in D['TDG'][a:b]], tab='yf'))
bank, cau = D['DIEN']; out.append(g['fill_multi']('Bài tập tổng hợp · 练习', '选词填空', 'Chọn từ điền vào chỗ trống.', bank, cau))
out.append(g['choice_slide']('Bài tập tổng hợp · 练习', '选择', 'Chọn đáp án đúng.', D['CHON'], below=True))
out.append(g['dat_vi_tri']('Bài tập tổng hợp · Đặt từ vào chỗ đúng', D['VITRI'])); out.append(g['order_slide']('Bài tập tổng hợp · 连词成句', D['XEP'], grammar=False))
out.append(g['pic_fill_ngang']('Bài tập tổng hợp · 练习', '看图说话', 'Nhìn tranh, nói một câu.', [(A(x[0]),) + tuple(x[1:]) for x in D['TRANH']]))
out.append(g['speak_slide']('Luyện nói · 课堂活动', 'Hỏi đáp', 'Hai bạn một nhóm, hỏi nhau.', D['HOI'], side=M + A(D['ANHNOI']), box_title='Câu hỏi gợi ý', rh=10.6, y0=26.0))
nd = D['NOI_']; out += g['bai_noi'](nd['tieu'], nd['de'], nd['doan'])
for z in [z for z, _ in nd['doan']] + [q for q, _ in D['HOI']] + [r[0] for _, rows, _ in D['NP'] for r in rows]:
    if kiem(z, int(B3), None): print('!!', z, kiem(z, int(B3), None))
out.append(g['btvn_slide'](['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', f'2.  Làm đề ở gian Khoa Cử (Bài {P})', '3.  Chép bảng tự đánh giá, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích', '1.  Ôn lại từ ở Cẩm Nang và các gian luyện tập', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
for e in out[-1]['els']:
    if T_(e) == f'BTVN · BÀI {K}': ST(e, 'BTVN · ' + TKN.upper())
    if T_(e) == f'BTVN · Bài {K}': ST(e, 'BTVN · ' + TKN)
out.append(g['tam_biet'](D['HEN'])); g['finish'](out)
subprocess.run(['python3', HERE + '/bai_noi.py', SACH, K], check=True)
