"""HSK 1 · Bài 1 (AI小语，你好！): sửa slide sau khi chuyển PPT của cô sang web, theo FORM CHUẨN (bản chốt Boya Bài 2).

Cách chạy (luôn chạy trên bản vừa chuyển, không chạy hai lần lên cùng một tệp):
    python3 tools/pptx2web.py "bài 1.pptx" content/hsk-1 1
    YY_BOOK_DIR=content/hsk-1 python3 tools/sua_slides_bai1.py

Âm thanh đã cắt sẵn trong content/hsk-1/media/1 (w-*.mp3 từng từ, k1-*/k2-*/k3-* từng câu bài khóa, kiểm bằng ASR);
khung mẫu Boya (slide từ vựng, thẻ lật, BTVN, tạm biệt) ở tools/mau-boya/slides-2-mau.json, ảnh khung ở tools/mau-boya/media/2.
"""
import copy, json, os, random, shutil, sys
os.environ.setdefault('YY_BOOK_DIR', 'content/hsk-1')
sys.path.insert(0, os.path.dirname(__file__))
from form_chung import *

KEY = '1'; M = 'media/1/'
P = CB + 'slides-1.json'
raw = json.load(open(sys.argv[1] if len(sys.argv) > 1 else P))
RAW = raw['slides']
B1 = b1()
MAU2 = json.load(open(MAU + 'slides-2-mau.json'))
R = lambda i: copy.deepcopy(RAW[i - 1])

# ảnh khung mẫu cần dùng → media/1
for f in ('header.webp', 'dao-trai.webp', 'dao-phai.webp', 'yao-do.webp', 'nv-yaoyao.webp', '65b3eb6321.webp'):
    shutil.copy(MAU + 'media/2/' + f, CB + M + f)


def m2(s):
    """khung mẫu Boya Bài 2 → đường dẫn media/1"""
    s = copy.deepcopy(s)
    for e in s['els']:
        if e.get('img', '').startswith('media/2/'): e['img'] = M + e['img'][8:]
    return s


GOLD = '#b8862a'

# ---------- slide từng từ (khung slide 18 Boya Bài 2) ----------
def vocab_slide(title, hz, py, pos, mean, gifs, illus, rads, phrases, exs):
    """gifs: [đường dẫn GIF]; rads: [(bộ, giải thích)]; phrases: [cụm từ]; exs: [(câu, [(chữ, pinyin)])] — từ trùng hz tô vàng."""
    s = m2(MAU2['tu']); E = {e['id']: e for e in s['els']}
    set_text(E['3'], title); E['4']['w'] = max(14.3, X(tw(title, 29) + 20))
    # thẻ từ: chữ | pinyin | từ loại | nghĩa
    x0 = 5.61; f = 1.0
    while True:
        wc = max(11.5, X(tw(hz, 67 * f) + 42 * f)); wp = max(10.0, X(tw(py, 33.5 * f) + 30 * f)); wl = max(8.0, X(tw(pos, 24.5) + 26))
        xp = x0 + wc; xl = xp + wp; xm = xl + wl; wm = 72.6 - xm
        if wm >= min(30.0, X(tw(mean, 30) + 30)) or f < 0.72: break
        f -= 0.04
    for i in ('15', '16'): E[i].update(x=x0, w=wc)
    E['17'].update(x=xp, w=wp); E['18'].update(x=xl, w=wl); E['19'].update(x=xm, w=wm)
    E['14'].update(x=x0, w=xl - x0); E['13'].update(x=x0, w=xm - x0); E['12'].update(x=x0, w=72.6 - x0)
    set_text(E['16'], hz); set_text(E['17'], py); set_text(E['18'], pos); set_text(E['19'], mean)
    E['16']['tx']['p'][0]['runs'][0]['sz'] = round(min(67 * f, (wc * 9.6 - 30) / len(hz)), 1)
    E['17']['tx']['p'][0]['runs'][0]['sz'] = round(33.5 * f, 1)
    if tw(mean, 40.5) > wm * 9.6 - 26:
        r = E['19']['tx']['p'][0]['runs'][0]; r['sz'] = round(max(24, (wm * 9.6 - 26) / tw(mean, 1)), 1)
        if tw(mean, r['sz']) > wm * 9.6 - 26: E['19']['tx']['wrap'] = True; r['sz'] = 26.0; E['19']['n'] = 'Nghĩa 2 dòng'
    # GIF bút thuận
    g0, g1 = E['20'], E['21']; s['els'].remove(g0); s['els'].remove(g1)
    n = len(gifs); W = 10.7 if n <= 2 else 7.8; H = 19.0 if n <= 2 else 13.9
    gx0 = 85.5 - (n * W + (n - 1) * 0.8) / 2
    for k, (ch, g) in enumerate(gifs):
        e = copy.deepcopy(g0); e.update(id=f'gif{k}', n='Bút thuận ' + ch, img=g, x=gx0 + k * (W + 0.8), y=17.9 + (19.0 - H) / 2, w=W, h=H)
        s['els'].insert(s['els'].index(E['34']), e)
    # hình minh họa
    E['34'].update(fit_img(CB + illus, 4.7, 44.5, 24.5, 31.5)); E['34']['img'] = illus; E['34']['n'] = 'Hình minh họa ' + hz
    # cụm từ (cột phải)
    E['35']['tx']['p'] = [{'runs': [run(t, 38.0 if len(phrases) <= 3 else 33.0, '#9a6b2f')], 'al': 'l'} for t in phrases]
    # bộ thủ
    if len(rads) == 1:
        remove(s, ['31', '32', '33']); E['30']['w'] = 75.0
    for (rb, gt), (i, j) in zip(rads, (('28', '30'), ('31', '33'))):
        set_text(E[i], rb); set_text(E[j], gt)
        if tw(gt, 29) > E[j]['w'] * 9.6: E[j]['tx']['p'][0]['runs'][0]['sz'] = round(E[j]['w'] * 9.6 / tw(gt, 1), 1)
    # ví dụ + pinyin
    remove(s, [e['id'] for e in s['els'] if e['n'] == 'Pinyin'])
    steps_ex = []
    for k, (sent, words) in enumerate(exs[:2]):
        e = E['24' if k == 0 else '25']
        mark = [False] * len(sent)
        for m_ in re.finditer(re.escape(hz), sent):
            for j in range(m_.start(), m_.end()): mark[j] = True
        runs = [run(f'{k + 1}.  ', 40.5)]
        for c, mk in zip(sent, mark):
            col = GOLD if mk else '#33230f'
            if runs[-1]['c'] == col and len(runs) > 1: runs[-1]['t'] += c
            else: runs.append(run(c, 40.5, col))
        e['tx']['p'] = [{'runs': runs, 'al': 'l'}]
        full = tw(''.join(r['t'] for r in runs), 40.5)
        if X(full) > 72.6 - e['x']:
            f = (72.6 - e['x']) / X(full)
            for r in runs: r['sz'] = round(40.5 * f, 1)
        new = pinyin_over(s, e, [(zh, p, GOLD if hz in zh else None) for zh, p in words], sz=23, ids_prefix=f'p{k}_', hid=True)
        spread(new)
        steps_ex += [[{'id': e['id'], 'a': 'show'}], [{'id': x['id'], 'a': 'show'} for x in new]]
    if len(exs) < 2: remove(s, ['25'])
    rad_ids = ['28', '29', '30'] + (['31', '32', '33'] if len(rads) > 1 else [])
    s['steps'] = [[{'id': '14', 'a': 'show'}, {'id': '17', 'a': 'show'}], [{'id': '13', 'a': 'show'}, {'id': '18', 'a': 'show'}],
                  [{'id': '12', 'a': 'show'}, {'id': '19', 'a': 'show'}], [{'id': i, 'a': 'show'} for i in rad_ids],
                  [{'id': '35', 'a': 'show'}]] + steps_ex
    return s


def spread(new, gap=0.5):
    """pinyin của các từ sát nhau không chồng lên nhau: đẩy dần sang phải (giữ căn giữa nhất có thể)"""
    for a, b in zip(new, new[1:]):
        ra = a['tx']['p'][0]['runs'][0]; rb = b['tx']['p'][0]['runs'][0]
        wa, wb = X(tw(ra['t'], ra['sz'])), X(tw(rb['t'], rb['sz']))
        ca, cb = a['x'] + a['w'] / 2, b['x'] + b['w'] / 2
        need = (wa + wb) / 2 + gap
        if cb - ca < need: b['x'] += need - (cb - ca)


# ---------- thẻ lật ôn từ (khung slide 36 Boya Bài 2) ----------
def flash_slides(title, words, seed, per=3):
    """words: [(pinyin, chữ, từ loại, nghĩa)] → trộn vị trí, mỗi slide ≤ 3 thẻ"""
    w = list(words); rnd = random.Random(seed)
    order = list(range(len(w)))
    while len(w) > 1 and order == sorted(order): rnd.shuffle(order)
    w = [w[i] for i in order]
    T = m2(MAU2['the']); out = []
    base = [e for e in T['els'] if not e['n'].startswith('圆角矩形') and not e['n'].startswith('文本框 20')]
    fill = [e for e in T['els'] if e['n'].startswith('圆角矩形 3')][0]
    back = [e for e in T['els'] if e['n'].startswith('文本框 20')][0]
    cov = [e for e in T['els'] if e['n'].startswith('圆角矩形 6')][0]
    groups = [w[i:i + per] for i in range(0, len(w), per)]
    if len(groups) > 1 and len(groups[-1]) == 1: groups[-2:] = [groups[-2][:-1], groups[-2][-1:] + groups[-1]]
    for g in groups:
        s = {'els': copy.deepcopy(base), 'steps': []}
        set_text([e for e in s['els'] if e['n'] == 'Header title'][0], title)
        for k, (py, hz, pos, mn) in enumerate(g):
            a, b, c = copy.deepcopy(fill), copy.deepcopy(back), copy.deepcopy(cov)
            a['id'], b['id'], c['id'] = f'f{k}', f'b{k}', f'c{k}'
            b['tx']['p'] = [{'runs': [run(t, 20)], 'al': 'ctr'} for t in (py, hz, pos, mn)]
            set_text(c, hz)
            s['els'] += [a, b, c]; s['steps'].append([{'id': c['id'], 'a': 'hide'}])
        out.append(s)
    return out


# ---------- luyện tập bài khóa (theo slide 38 Bài 1 Boya) ----------
def luyen_noi(title, l1, l2, zh, words):
    s = copy.deepcopy(B1[37])
    E = {e['id']: e for e in s['els']}
    set_text(E['21'], title)
    remove(s, [e['id'] for e in s['els'] if e['n'] == 'Pinyin'])
    E['23'].update(y=37.0); set_text(E['23'], l1)
    n2 = copy.deepcopy(E['23']); n2.update(id='23b', n='Hướng dẫn 2', y=52.0)
    n2['tx']['p'][0]['runs'][0]['f'] = 'Calibri'; set_text(n2, l2)
    insert_after(s, '23', [n2])
    E['24'].update(y=75.0); set_text(E['24'], zh)
    s['steps'] = [[{'id': '23', 'a': 'show'}], [{'id': '23b', 'a': 'show'}], [{'id': '24', 'a': 'show'}]]
    new = pinyin_over(s, E['24'], words, sz=19.8, ids_prefix='lp', hid=True)
    s['steps'][2] += [{'id': x['id'], 'a': 'show'} for x in new]
    return s


def header_title(s, t):
    for e in s['els']:
        if e['n'] == 'Header title': set_text(e, t)


# ================= dữ liệu bài =================
K1 = [dict(s='王一飞', zh=['AI小语，你好！'], py=['AI Xiǎoyǔ, nǐ hǎo!'], vi=['Chào AI Tiểu Ngữ!'], a=M + 'k1-1.mp3'),
      dict(s='小语', zh=['王老师，你好！'], py=['Wáng lǎoshī, nǐ hǎo!'], vi=['Chào cô Vương!'], a=M + 'k1-2.mp3')]
K2 = [dict(s='王一飞', zh=['大家好！'], py=['Dàjiā hǎo!'], vi=['Chào cả lớp!'], a=M + 'k2-1.mp3'),
      dict(s='学生们', zh=['老师，您好！'], py=['Lǎoshī, nín hǎo!'], vi=['Em chào cô ạ!'], a=M + 'k2-2.mp3'),
      dict(s='小语', zh=['你们好！'], py=['Nǐmen hǎo!'], vi=['Chào các bạn!'], a=M + 'k2-3.mp3'),
      dict(s='学生们', zh=['你好，小语！'], py=['Nǐ hǎo, Xiǎoyǔ!'], vi=['Chào Tiểu Ngữ!'], a=M + 'k2-4.mp3')]
K3 = [dict(s='学生们', zh=['谢谢！'], py=['Xièxie!'], vi=['Cảm ơn!'], a=M + 'k3-1.mp3'),
      dict(s='小语', zh=['不客气！'], py=['Bú kèqi!'], vi=['Không có gì!'], a=M + 'k3-2.mp3'),
      dict(s='王一飞', zh=['同学们，再见！'], py=['Tóngxuémen, zàijiàn!'], vi=['Tạm biệt các em!'], a=M + 'k3-3.mp3'),
      dict(s='学生们', zh=['老师，再见！'], py=['Lǎoshī, zàijiàn!'], vi=['Chào cô ạ!'], a=M + 'k3-4.mp3')]
BK1 = ('办公室里 · 打招呼', 'Ngày đầu đi học, cô Vương chào trợ giảng AI Tiểu Ngữ trong văn phòng.', M + '30626d73ec.webp', M + '8e8f7ae7f4.mp3')
BK2 = ('课堂上 · 打招呼', 'Ngày đầu đi học, cả lớp học cách chào hỏi.', M + 'bc902f1253.webp', M + 'a06fb691a3.mp3')
BK3 = ('课堂上 · 致谢、告别', 'Ngày đầu đi học, cả lớp học cách cảm ơn và tạm biệt.', M + 'e0c901e63c.webp', M + 'c3fa444554.mp3')

# (chữ, pinyin, từ loại, nghĩa, âm)
V = {
    '你好': ('nǐ hǎo', 'cụm từ', 'xin chào, chào bạn', 'nihao'),
    '王老师': ('Wáng lǎoshī', 'dt. riêng', 'cô Vương', 'wanglaoshi'),
    '大家': ('dàjiā', 'đt.', 'mọi người', 'dajia'),
    '好': ('hǎo', 'tt.', 'tốt, khỏe', 'hao'),
    '学生': ('xuéshēng', 'dt.', 'học sinh, sinh viên', 'xuesheng'),
    '们': ('men', 'hậu tố', 'các (chỉ số nhiều)', 'men'),
    '老师': ('lǎoshī', 'dt.', 'thầy giáo, cô giáo', 'laoshi'),
    '您': ('nín', 'đt.', 'ông, bà, thầy, cô… (kính trọng)', 'nin'),
    '你们': ('nǐmen', 'đt.', 'các bạn', 'nimen'),
    '谢谢': ('xièxie', 'đgt.', 'cảm ơn', 'xiexie'),
    '不客气': ('bú kèqi', 'cụm từ', 'không có gì, đừng khách sáo', 'bukeqi'),
    '同学': ('tóngxué', 'dt.', 'bạn học', 'tongxue'),
    '再见': ('zàijiàn', 'đgt.', 'tạm biệt', 'zaijian'),
}
card = lambda h: (h, V[h][0], V[h][2], M + f'w-{V[h][3]}.mp3')
flash = lambda h: (V[h][0], h, V[h][1], V[h][2])
G = {c: M + f for c, f in dict(我='g-wo.gif', 你='a75712723f.gif', 好='a173624b8c.gif', 老='cecd05f50d.gif', 师='deb38b9017.gif', 学='bb8c015dcb.gif',
                                生='bb55eaab24.gif', 同='322d03c7fc.gif', 王='a6a73d7ac2.gif', 大='ee58494d9e.gif', 家='6c0b8c02f3.gif',
                                们='771f12e621.gif', 您='a91cc4de24.gif', 谢='a8d9df8f24.gif', 客='12fce240e5.gif', 气='55f8d562e6.gif',
                                再='dcad28bd74.gif', 见='bac47a91b3.gif').items()}
gifs = lambda h: [(c, G[c]) for c in dict.fromkeys(h) if c in G]


def tu(title, h, illus, rads, phrases, exs, py=None, pos=None, mean=None):
    p, l, m, _ = V.get(h, (py, pos, mean, ''))
    return vocab_slide(title, h, py or p, pos or l, mean or m, gifs(h), M + illus, rads, phrases, exs)


# ================= dựng lại thứ tự slide =================
out = []
s = cover(B1, '第一课', 'AI小语，你好！', 'Bài 1 · Xin chào AI Tiểu Ngữ!')
for e in s['els']:
    if e['n'] == 'Tên sách': set_text(e, '新HSK教程')
    elif e['n'] == 'Tên tập': set_text(e, '一级 · HSK 1')
    elif e['n'] == 'Tên sách tiếng Việt': set_text(e, 'Giáo trình New HSK 1')
out.append(s)
out.append(banner(B1, 1, 'AI小语，你好！', 'AI Xiǎoyǔ, nǐ hǎo!', 'Xin chào AI Tiểu Ngữ!', M + '30626d73ec.webp'))
s = copy.deepcopy(B1[2]); E = {e['id']: e for e in s['els']}
set_text(E['4'], 'AI小语，你好！'); set_text(E['7'], 'Xin chào AI Tiểu Ngữ!'); set_text(E['10'], 'AI Xiǎoyǔ, nǐ hǎo!')
r0 = E['14']['tx']['p'][0]['runs']
E['14']['tx']['p'] = [{'runs': [dict(r0[0]), dict(r0[1], t='  ' + zh), dict(r0[2], t='    ' + vi, sz=20.0)], 'al': 'l', 'sa': 14}
                      for zh, vi in (('打招呼、致谢、告别', 'Chào hỏi, cảm ơn và tạm biệt'), ('中文交际礼仪：“您”', 'Nghi thức giao tiếp: dùng “您” để tỏ ý kính trọng'))]
out.append(s)
out += [R(i) for i in (4, 5, 6, 8, 9)]      # ngữ âm: biến điệu thanh 3, thanh nhẹ + luyện tập (cô bỏ bài 1 và 4)
for s_, n_ in ((out[-2], '1  '), (out[-1], '2  ')):         # đánh lại số bài luyện tập
    for e in s_['els']:
        if e['id'] == '7' and e.get('tx'): e['tx']['p'][0]['runs'][0]['t'] = n_
out.append(R(11))                           # nhân vật (课堂用语 học ở buổi 4)
s = R(14); E = {e['id']: e for e in s['els']}            # khởi động: 跟读绕口令
remove(s, ['6'])
for k, (zh, ws, y) in enumerate((('妈 种 麻，我 放 马。', 'Mā zhòng má wǒ fàng mǎ', 41.5), ('马 吃 麻，妈 骂 马。', 'Mǎ chī má mā mà mǎ', 58.5))):
    e = txt(f'rk{k}', 'Câu ' + str(k + 1), 18.0, y, 64.0, 10.0, [run(zh, 46.0)], al='ctr')
    s['els'].insert(s['els'].index(E['7']), e)
    chars = [c for c in zh if c not in '，。 ']
    pinyin_over(s, e, list(zip(chars, ws.split(), [None] * 6)), sz=24, ids_prefix=f'rp{k}_', hid=False)
out.append(s)
# khởi động: đoán danh từ qua hình
GI = [('老师', 'lǎoshī'), ('学生', 'xuéshēng'), ('同学', 'tóngxué'), ('王老师', 'Wáng lǎoshī')]
out.append(guess_slide(B1, GI, [(2, M + '397229c7f9.webp'), (0, M + 'nv-yaoyao.webp'), (3, M + '53ab4f4d3d.webp'), (1, M + '675b18146f.webp')]))
# danh từ riêng
out.append(word_cards(B1, 'Danh từ riêng', [card('王老师')]))
out.append(tu('Danh từ riêng', '王老师', '53ab4f4d3d.webp', [('王', 'Bộ ngọc (王): vua, ngọc')], ['王 (họ Vương)', '+ 老师', '= cô Vương'],
              [('王老师，你好！', [('王老师', 'Wáng lǎoshī'), ('你好', 'nǐ hǎo')]), ('王老师，再见！', [('王老师', 'Wáng lǎoshī'), ('再见', 'zàijiàn')])]))

# ---- bài khóa 1 ----
out.append(dialogue(B1, KEY, 'Bài khóa 1', *BK1, K1))
out.append(word_cards(B1, 'Từ mới (1)', [card('你好')], M + '82a2db83de.mp3'))
T1 = 'Bài khóa 1 · 生词'
out.append(tu(T1, '你好', '0b24db9afa.webp', [('亻', 'Bộ nhân đứng: người (你)'), ('女', 'Bộ nữ: phụ nữ (好)')], ['你好', '老师好', '大家好'],
              [('你好，王老师！', [('你好', 'Nǐ hǎo'), ('王老师', 'Wáng lǎoshī')]), ('同学，你好！', [('同学', 'Tóngxué'), ('你好', 'nǐ hǎo')])]))
out.append(tu(T1, '你', '81131e9e55.gif', [('亻', 'Bộ nhân đứng: người')], ['你好', '你们', '谢谢你'],
              [('你好！', [('你', 'Nǐ'), ('好', 'hǎo')]), ('谢谢你！', [('谢谢', 'Xièxie'), ('你', 'nǐ')])], py='nǐ', pos='đt.', mean='bạn (ngôi thứ 2 số ít)'))
out.append(tu('Mở rộng · 我', '我', 'nv-yaoyao.webp', [('戈', 'Bộ qua: cây giáo')], ['我们', '你 · 我'],
              [('我 ↔ 你', [('我', 'wǒ'), ('你', 'nǐ')]), ('我们 ↔ 你们', [('我们', 'wǒmen'), ('你们', 'nǐmen')])], py='wǒ', pos='đt.', mean='tôi, mình, em…'))
out.append(tu(T1, '好', '885ab8fc8b.gif', [('女', 'Bộ nữ: phụ nữ'), ('子', 'Bộ tử: con')], ['你好', '您好', '大家好'],
              [('你好！', [('你', 'Nǐ'), ('好', 'hǎo')]), ('老师好！', [('老师', 'Lǎoshī'), ('好', 'hǎo')])], mean='tốt, đẹp'))
out.append(R(26))                                            # nối từ
out += flash_slides('Bài khóa 1', [flash('你好'), flash('王老师')], 11)
out.append(luyen_noi('Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 王一飞 · B 小语',
                     'Hai bạn một nhóm, chào nhau bằng tên thật:', '……，你好！', [('你好', 'nǐ hǎo', None)]))
out.append(dialogue(B1, KEY, 'Đọc phân vai · Bài khóa 1', *BK1, K1))
out.append(R(29))                                            # đến lượt bạn

# ---- bài khóa 2 ----
out.append(dialogue(B1, KEY, 'Bài khóa 2', *BK2, K2))
out.append(word_cards(B1, 'Từ mới (2)', [card(h) for h in ('大家', '好', '学生', '们', '老师', '您', '你们')], M + '48590e7f2b.mp3'))
T2 = 'Bài khóa 2 · 生词'
out.append(tu(T2, '大家', '9852a5b3d6.webp', [('大', 'Bộ đại: to lớn'), ('宀', 'Bộ miên: mái nhà')], ['大家好', '谢谢大家'],
              [('大家好！', [('大家', 'Dàjiā'), ('好', 'hǎo')]), ('谢谢大家！', [('谢谢', 'Xièxie'), ('大家', 'dàjiā')])]))
out.append(tu(T2, '好', '7a3cb8da9f.webp', [('女', 'Bộ nữ: phụ nữ'), ('子', 'Bộ tử: con')], ['大家好', '你们好', '同学们好'],
              [('他学习很好。', [('他', 'Tā'), ('学习', 'xuéxí'), ('很', 'hěn'), ('好', 'hǎo')]), ('我中文不好。', [('我', 'Wǒ'), ('中文', 'Zhōngwén'), ('不', 'bù'), ('好', 'hǎo')])]))
out.append(tu(T2, '学生', '675b18146f.webp', [('子', 'Bộ tử: con, trẻ nhỏ (学)'), ('生', 'Bộ sinh: sinh ra')], ['学生们', '好学生'],
              [('学生们，你们好！', [('学生们', 'Xuéshēngmen'), ('你们', 'nǐmen'), ('好', 'hǎo')]), ('学生们，再见！', [('学生们', 'Xuéshēngmen'), ('再见', 'zàijiàn')])]))
out.append(tu(T2, '们', '8af955b53a.webp', [('亻', 'Bộ nhân đứng: người'), ('门', 'Môn: gợi âm "men"')], ['你们', '学生们', '老师们', '同学们'],
              [('你们好吗？', [('你', 'Nǐ'), ('们', 'men'), ('好', 'hǎo'), ('吗', 'ma')]), ('同学们好！', [('同学', 'Tóngxué'), ('们', 'men'), ('好', 'hǎo')])]))
s = R(38); header_title(s, 'Ngữ pháp · 们'); out.append(s)
out.append(tu(T2, '老师', 'e93c061579.webp', [('耂', 'Bộ lão: người già'), ('巾', 'Bộ cân: khăn')], ['王老师', '老师们', '老师好'],
              [('王老师，你好！', [('王老师', 'Wáng lǎoshī'), ('你好', 'nǐ hǎo')]), ('老师，再见！', [('老师', 'Lǎoshī'), ('再见', 'zàijiàn')])]))
out.append(tu(T2, '您', '3c943f12da.webp', [('心', 'Bộ tâm: trái tim')], ['您好', '老师，您好'],
              [('老师，您好！', [('老师', 'Lǎoshī'), ('您', 'nín'), ('好', 'hǎo')]), ('王老师，您好！', [('王老师', 'Wáng lǎoshī'), ('您', 'nín'), ('好', 'hǎo')])]))
s = R(39); header_title(s, 'Ngữ pháp · 你 và 您'); out.append(s)
out.append(tu(T2, '你们', 'a55d31cc9d.webp', [('亻', 'Bộ nhân đứng: người')], ['你们好', '谢谢你们'],
              [('你们好！', [('你们', 'Nǐmen'), ('好', 'hǎo')]), ('谢谢你们。', [('谢谢', 'Xièxie'), ('你们', 'nǐmen')])]))
out.append(tu('Mở rộng · 我们', '我们', 'nhom-women.webp', [('戈', 'Bộ qua: cây giáo (我)'), ('亻', 'Bộ nhân đứng: người (们)')], ['我们', '你们'],
              [('我 → 我们', [('我', 'wǒ'), ('我们', 'wǒmen')]), ('我们 ↔ 你们', [('我们', 'wǒmen'), ('你们', 'nǐmen')])], py='wǒmen', pos='đt.', mean='chúng tôi, chúng ta'))
out.append(R(40))                                            # nối từ
out += flash_slides('Bài khóa 2', [flash(h) for h in ('大家', '好', '学生', '们', '老师', '您', '你们')], 22)
out.append(luyen_noi('Luyện nói theo nhóm', 'Phân vai đọc to hội thoại: A 王一飞 · B 学生们 · C 小语',
                     'Nhóm hai người trở lên, chào nhau bằng tên thật:', '老师，您好！— 同学们，你们好！',
                     [('老师', 'Lǎoshī', None), ('您', 'nín', None), ('好', 'hǎo', None), ('同学们', 'Tóngxuémen', None), ('你们', 'nǐmen', None), ('好', 'hǎo', None)]))
out.append(dialogue(B1, KEY, 'Đọc phân vai · Bài khóa 2', *BK2, K2))

# ---- bài khóa 3 ----
out.append(dialogue(B1, KEY, 'Bài khóa 3', *BK3, K3))
out.append(word_cards(B1, 'Từ mới (3)', [card(h) for h in ('谢谢', '不客气', '同学', '再见')], M + 'd830345342.mp3'))
T3 = 'Bài khóa 3 · 生词'
out.append(tu(T3, '谢谢', '3c943f12da.webp', [('讠', 'Bộ ngôn: lời nói')], ['谢谢你', '谢谢老师', '谢谢大家'],
              [('谢谢你！', [('谢谢', 'Xièxie'), ('你', 'nǐ')]), ('谢谢大家！', [('谢谢', 'Xièxie'), ('大家', 'dàjiā')])]))
out.append(tu(T3, '不客气', '015d1431ab.webp', [('宀', 'Bộ miên: mái nhà (客)'), ('气', 'Bộ khí: hơi, khí')], ['客气', '不客气'],
              [('A：谢谢！', [('谢谢', 'Xièxie')]), ('B：不客气！', [('不客气', 'Bú kèqi')])]))
out.append(tu(T3, '同学', '397229c7f9.webp', [('冂', 'Bộ quynh: vùng biên (同)'), ('子', 'Bộ tử: con, trẻ nhỏ (学)')], ['同学们', '同学好'],
              [('同学，你好！', [('同学', 'Tóngxué'), ('你好', 'nǐ hǎo')]), ('同学们，再见！', [('同学们', 'Tóngxuémen'), ('再见', 'zàijiàn')])]))
out.append(tu(T3, '再见', 'c45d02c11e.webp', [('见', 'Bộ kiến: nhìn thấy')], ['再见', '老师，再见'],
              [('再见，明天见！', [('再见', 'Zàijiàn'), ('明天', 'míngtiān'), ('见', 'jiàn')]), ('老师，再见！', [('老师', 'Lǎoshī'), ('再见', 'zàijiàn')])]))
out.append(R(51))                                            # nối từ
out += flash_slides('Bài khóa 3', [flash(h) for h in ('谢谢', '不客气', '同学', '再见')], 33)
out.append(luyen_noi('Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 学生们 · B 小语 · C 王一飞',
                     'Hai người một nhóm, dùng tên của nhau để hội thoại:', '谢谢！— 不客气！……，再见！',
                     [('谢谢', 'Xièxie', None), ('不客气', 'Bú kèqi', None), ('再见', 'zàijiàn', None)]))
out.append(dialogue(B1, KEY, 'Đọc phân vai · Bài khóa 3', *BK3, K3))

# ---- luyện tập, tổng kết ----
out.append(R(55))                                            # nhìn tranh nối câu
out += [R(56), R(57)]                                        # tổng kết, 生词表
s = m2(MAU2['btvn'])
for e in s['els']:
    t = text_of(e)
    if t.startswith('BTVN · Buổi'): set_text(e, 'BTVN · Buổi 5')
    elif t.startswith('BTVN BUỔI'): set_text(e, 'BTVN BUỔI 5  · BÀI 1')
    elif t.startswith('★'):
        items = [('★ Bài tập bắt buộc', None), ('Quay video đọc lại ba bài khóa bài 1', 1), ('BT tự luận bài 1', 2),
                 ('Luyện viết và học thuộc từ mới bài 1 (luyện viết trong vở tập viết)', 3), ('☆ Bài tập khuyến khích', None),
                 ('Gõ lại ba bài khóa bài 1', 1), ('Chép trước từ vựng bài 2', 2)]
        e['tx']['p'] = [{'runs': [run(t, 22.0, '#8a5a2b', 'Calibri')], 'al': 'l'} if n is None else
                        {'runs': [run(f'{n}.  ', 22.0, GOLD, 'Calibri'), run(t, 22.0, '#33230f', 'Calibri')], 'al': 'l'} for t, n in items]
out.append(s)
s = m2(MAU2['ket'])
remove(s, ['13', '14'])
for e in s['els']:
    if text_of(e).startswith('Tan học!'): set_text(e, 'Tan học! Hẹn gặp lại cả lớp ở Bài 2')
s['els'] += [txt('cdl1', 'Câu động lực', 5.0, 48.0, 90.0, 12.0, [run('千里之行，始于足下', 44.0, '#b02a22')], al='ctr'),
             txt('cdl2', 'Câu động lực', 5.0, 60.5, 90.0, 7.5, [run('Hành trình ngàn dặm bắt đầu từ một bước chân.', 23.0, '#6e5534', 'Calibri', i=1)], al='ctr')]
out.append(s)

# ---------- toàn bài: màu, phông, linh vật đầu trang, nhãn ----------
for k, s in enumerate(out):
    fix_flashcards(s); fit_pill(s)
    recolor(s)
    label_pills(s)
    for e in s['els']:
        if e['n'] == 'Header mascot': e['img'] = M + 'header.webp'
        if e['n'] == 'Header title' and e.get('tx'):
            for p in e['tx']['p']:
                for r in p['runs']: r['f'] = 'Calibri'; r['c'] = '#33230f'
def doi_chu(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 't' and isinstance(v, str): o[k] = v.replace('Khinh thanh', 'Thanh nhẹ').replace('khinh thanh', 'thanh nhẹ')
            else: doi_chu(v)
    elif isinstance(o, list):
        for v in o: doi_chu(v)
doi_chu(out)                                                 # cô chốt: "khinh thanh" → "thanh nhẹ"
renumber(out, KEY)
raw['slides'] = out
json.dump(raw, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))

# ảnh/âm của khung mẫu Bài 1 Boya còn thiếu → chép sang
need = set(re.findall(r'media/1/[^"]+', json.dumps(out, ensure_ascii=False)))
for f in need:
    if not os.path.exists(CB + f):
        src = MAU + 'media/1/' + f[8:]
        if os.path.exists(src): shutil.copy(src, CB + f)
        else: print('THIẾU', f)
print('Bài 1:', len(out), 'slide')
