"""Bài 2 (你是哪国人): sửa slide sau khi chuyển PPT của cô sang web, theo form Bài 1 (cô chốt 10/12/2026).

Cách chạy (luôn chạy trên bản vừa chuyển, không chạy hai lần lên cùng một tệp):
    python3 tools/pptx2web.py "Bai_02_你是哪国人.pptx" content/boya-1 2
    python3 tools/sua_slides_bai2.py

Các tệp âm thanh, ảnh nhân vật đã cắt sẵn trong content/boya-1/media/2 (w-*.mp3 từng từ, k1-*/k2-* từng câu
bài khóa, nv-*/av-*/nhom-* nhân vật, header.webp, dao-*.webp, yao-do.webp) — giữ nguyên khi chuyển lại PPT.
"""
import copy, json, random, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from form_chung import *

KEY = '2'; M = 'media/2/'
P = CB + 'slides-2.json'
raw = json.load(open(sys.argv[1] if len(sys.argv) > 1 else P))
RAW = raw['slides']
B1 = b1()
R = lambda i: copy.deepcopy(RAW[i - 1])

# ---------- 1. từ vựng: cụm từ sang cột phải như Bài 1, bộ thủ trước, ví dụ sau ----------
def vocab_form(s):
    ph = [e for e in s['els'] if e.get('tx') and any(r.get('c', '').lower() == '#e0861a' for p in e['tx']['p'] for r in p['runs'])]
    if not ph or not any(e['n'].startswith('Bút thuận') for e in s['els']): return False
    e = ph[0]
    parts = [x for x in re.split(r'\s{2,}', text_of(e).strip()) if x]
    e.update(x=73.967, y=40.42, w=25.394, h=31.149)
    e['tx'] = {'anchor': 'ctr', 'ins': [0, 0, 0, 0], 'wrap': True,
               'p': [{'runs': [run(t, 38.0, '#9a6b2f')], 'al': 'l'} for t in parts]}
    e['hid'] = 1
    # câu ví dụ + pinyin: lên 5,25 cho giống Bài 1, thu nhỏ nếu lấn sang cột cụm từ
    ex = [x for x in s['els'] if x.get('tx') and re.match(r'\d\.\s', text_of(x)) and x['y'] > 45]
    pys = [x for x in s['els'] if x['n'] == 'Pinyin']
    for x in ex + pys: x['y'] -= 5.25
    for x in ex:
        w = X(sum(tw(r['t'], r['sz']) for r in x['tx']['p'][0]['runs']))
        x['w'] = 72.6 - x['x']
        if x['x'] + w > 72.6:
            f = (72.6 - x['x']) / w
            for r in x['tx']['p'][0]['runs']: r['sz'] = round(r['sz'] * f, 1)
            # kéo pinyin theo chữ đã thu nhỏ
            for p in pys:
                if 0 < x['y'] - p['y'] < 6: p['x'] = x['x'] + (p['x'] - x['x']) * f; p['w'] *= f
    s['steps'].append([{'id': e['id'], 'a': 'show'}])
    vocab_steps(s)
    return True

# ---------- 2. thẻ lật ôn từ: trộn vị trí ----------
def shuffle_cards(slides, seed):
    cards = []
    for s in slides:
        els = s['els']
        for k, e in enumerate(els):
            if e['n'].startswith('圆角矩形 6') and e.get('tx'):
                back = [x for x in els[:k] if x['n'].startswith('文本框 20')][-1]
                cards.append((back, e))
    content = [(copy.deepcopy(b['tx']), copy.deepcopy(c['tx'])) for b, c in cards]
    rnd = random.Random(seed); order = list(range(len(content)))
    while order == sorted(order) or any(order[i] == i for i in range(len(order))): rnd.shuffle(order)
    for (b, c), j in zip(cards, order):
        b['tx'], c['tx'] = copy.deepcopy(content[j][0]), copy.deepcopy(content[j][1])

# ---------- 3. ôn tập Bài 1 · nối từ (dựng lại theo slide nối từ của Bài 2/Bài 1) ----------
def noi_tu():
    s = R(48)
    for e in s['els']:
        if e['n'] == 'Header title': set_text(e, 'Ôn tập · 复习 Bài 1 · Nối từ')
    tops = [e for e in s['els'] if e['n'].startswith('TextBox') and e['y'] < 35 and len(e['tx']['p']) == 2]
    bots = sorted([e for e in s['els'] if e['n'].startswith('TextBox') and 60 < e['y'] < 75], key=lambda e: e['x'])
    lines = [e for e in s['els'] if e.get('g') == 'line' and e['n'].startswith('Line')]
    W = [('xuésheng', '学生'), ('shénme', '什么'), ('míngzi', '名字'), ('xièxie', '谢谢'), ('lǎoshī', '老师')]
    MEAN = ['giáo viên, thầy, cô', 'tên', 'học sinh', 'cảm ơn', 'gì, cái gì']
    PAIR = [2, 4, 1, 3, 0]
    tops = sorted(tops, key=lambda e: e['x'])
    for e, (py, hz) in zip(tops, W):
        e['y'] = 27.5; e['h'] = 18.0
        e['tx']['p'][0]['runs'][0].update(t=py, sz=28.0); e['tx']['p'][1]['runs'][0].update(t=hz, sz=50.0)
    for e, m in zip(bots, MEAN):
        e['y'] = 69.0; e['h'] = 15.0; e['x'] -= 1.0; e['w'] += 2.0
        e['tx']['p'] = [{'runs': [run(m, 28.0 if len(m) < 12 else 24.0, '#33230f', 'Calibri')], 'al': 'ctr'}]
    cx = [e['x'] + e['w'] / 2 for e in tops]; mx = [e['x'] + e['w'] / 2 for e in bots]
    tpl = lines[0]; remove(s, [l['id'] for l in lines])
    s['steps'] = []
    for k in range(5):
        a, b = cx[k], mx[PAIR[k]]
        ln = copy.deepcopy(tpl); ln.update(id=f'ln{k}', x=min(a, b), w=abs(a - b), y=46.5, h=21.5, hid=1)
        ln.pop('fh', None)
        if a > b: ln['fh'] = 1
        s['els'].append(ln); s['steps'].append([{'id': ln['id'], 'a': 'show'}])
    return s

# ---------- 4. thay nhân vật ----------
YELLOW, SMALL = M + '7b2ffe2ebf.webp', M + '3a4f1afaa4.webp'
def swap_chars(s, mapping, valign='b'):
    for e in s['els']:
        src = e.get('img') or (e.get('fill') or {}).get('img')
        if src in mapping: swap_img(e, mapping[src], valign)

def big_text(s, sz=36):
    for e in s['els']:
        if e.get('tx') and e['n'].startswith('TextBox') and re.search(r'[一-鿿]', text_of(e)) and e['y'] > 25:
            for p in e['tx']['p']:
                for r in p['runs']: r['sz'] = sz; r['f'] = 'KaiTi'
            e['w'] = max(e['w'], X(max(tw(''.join(r['t'] for r in p['runs']), sz) for p in e['tx']['p']) + 10))
            need = Y(len(e['tx']['p']) * sz * 1.3)
            if need > e['h']: e['y'] -= (need - e['h']); e['h'] = need

def add_img(s, rel, box, step_with=None, n='Nhân vật', valign='ctr'):
    e = img_el('nv' + str(len(s['els'])), n, rel, KEY, *box, valign=valign, hid=bool(step_with))
    s['els'].append(e)
    if step_with:
        for st in s['steps']:
            if any(a['id'] == step_with for a in st): st.append({'id': e['id'], 'a': 'show'}); break
    return e

def pen_id(s):
    return [e['id'] for e in s['els'] if e['n'].startswith('Bút thuận')][0]

# ---------- 5. luyện tập bài khóa (theo slide 38 Bài 1) ----------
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

def add_listen(s, audio):
    """Nút Nghe bài khóa (như Bài 1) cho slide 听后回答."""
    b = copy.deepcopy([e for e in B1[55]['els'] if e['n'] == 'Nghe bài khóa'][0])
    b['id'] = 'ngbk'; b['audio'] = audio; s['els'].append(b)
    s.setdefault('trg', {})['ngbk'] = [{'id': 'ngbk', 'a': 'play'}]

# ================= dựng lại thứ tự slide =================
K1 = [dict(s='刘老师', zh=['同学们好！'], py=['Tóngxuémen hǎo!'], vi=['Chào các em!'], a=M + 'k1-1.mp3'),
      dict(s='学生', zh=['老师好！'], py=['Lǎoshī hǎo!'], vi=['Chào thầy ạ!'], a=M + 'k1-2.mp3'),
      dict(s='刘老师', zh=['我来介绍一下儿。我姓刘，', '叫刘明，是你们的老师。', '你叫什么名字？'],
           py=['Wǒ lái jièshào yíxiàr. Wǒ xìng Liú, jiào Liú Míng,', 'shì nǐmen de lǎoshī. Nǐ jiào shénme míngzi?'],
           vi=['Thầy xin giới thiệu một chút. Thầy họ Lưu, tên là Lưu Minh,', 'là thầy giáo của các em. Em tên là gì?'], a=M + 'k1-3.mp3'),
      dict(s='大卫', zh=['我叫大卫。'], py=['Wǒ jiào Dàwèi.'], vi=['Em tên là David.'], a=M + 'k1-4.mp3'),
      dict(s='刘老师', zh=['你是哪国人？'], py=['Nǐ shì nǎ guó rén?'], vi=['Em là người nước nào?'], a=M + 'k1-5.mp3'),
      dict(s='大卫', zh=['我是美国人。'], py=['Wǒ shì Měiguó rén.'], vi=['Em là người Mỹ.'], a=M + 'k1-6.mp3')]
K2 = [dict(s='大卫', zh=['我来介绍一下儿。', '她叫玛丽，他叫李军。'], py=['Wǒ lái jièshào yíxiàr.', 'Tā jiào Mǎlì, tā jiào Lǐ Jūn.'],
           vi=['Mình giới thiệu một chút.', 'Bạn ấy tên là Mary, bạn ấy tên là Lý Quân.'], a=M + 'k2-1.mp3'),
      dict(s='玛丽', zh=['认识你很高兴。'], py=['Rènshi nǐ hěn gāoxìng.'], vi=['Rất vui được làm quen với bạn.'], a=M + 'k2-2.mp3'),
      dict(s='李军', zh=['我也很高兴。你是美国人吗？'], py=['Wǒ yě hěn gāoxìng. Nǐ shì Měiguó rén ma?'], vi=['Mình cũng rất vui. Bạn là người Mỹ à?'], a=M + 'k2-3.mp3'),
      dict(s='玛丽', zh=['不，我不是美国人，', '我是加拿大人，你呢？'], py=['Bù, wǒ bú shì Měiguó rén,', 'wǒ shì Jiānádà rén, nǐ ne?'],
           vi=['Không, mình không phải người Mỹ,', 'mình là người Canada, còn bạn?'], a=M + 'k2-4.mp3'),
      dict(s='李军', zh=['我是中国人。'], py=['Wǒ shì Zhōngguó rén.'], vi=['Mình là người Trung Quốc.'], a=M + 'k2-5.mp3')]
BK1 = ('我来介绍一下儿', 'Buổi học đầu tiên, thầy Lưu giới thiệu bản thân với cả lớp.', M + 'nhom-k1.webp', M + '87e7ac9ea9.mp3')
BK2 = ('认识你很高兴', 'David giới thiệu Mary và Lý Quân làm quen với nhau.', M + 'nhom-k2.webp', M + 'bf6893c717.mp3')
TM1 = [('同学', 'tóngxué', 'bạn học', 'tongxue'), ('们', 'men', 'chỉ số nhiều (người)', 'men'), ('来', 'lái', 'đến, tới', 'lai'),
       ('介绍', 'jièshào', 'giới thiệu', 'jieshao'), ('一下儿', 'yíxiàr', 'một chút, một tí', 'yixiar'), ('姓', 'xìng', 'họ (họ tên)', 'xing'),
       ('的', 'de', 'của', 'de'), ('哪', 'nǎ', 'nào?', 'na'), ('国', 'guó', 'đất nước, quốc gia', 'guo'), ('人', 'rén', 'người', 'ren')]
TM2 = [('他', 'tā', 'anh ấy, ông ấy', 'ta'), ('认识', 'rènshi', 'quen biết', 'renshi'), ('很', 'hěn', 'rất', 'hen'),
       ('高兴', 'gāoxìng', 'vui vẻ', 'gaoxing'), ('也', 'yě', 'cũng', 'ye'), ('呢', 'ne', '… thì sao?', 'ne')]
TM3 = [('刘明', 'Liú Míng', 'Lưu Minh', 'liuming'), ('美国', 'Měiguó', 'nước Mỹ', 'meiguo'), ('加拿大', 'Jiānádà', 'Canada', 'jianada'),
       ('玛丽', 'Mǎlì', 'Mary', 'mali'), ('中国', 'Zhōngguó', 'Trung Quốc', 'zhongguo')]
wc = lambda L: [(h, p, m, M + f'w-{a}.mp3') for h, p, m, a in L]

def bk(title, BK, K, cut):
    """bài khóa dài: tách 2 slide, slide nào cũng có Nghe cả bài"""
    return [dialogue(B1, KEY, title + ' (1/2)', *BK, K[:cut]), dialogue(B1, KEY, title + ' (2/2)', *BK, K[cut:])]

def bubbles(s, texts):
    """Đến lượt bạn: chữ Hán một dòng, vừa khung, pinyin đúng trên chữ, căn giữa khung."""
    bub = sorted([e for e in s['els'] if e['n'].startswith('Rounded Rectangle') and e['w'] > 50], key=lambda e: e['y'])
    for b, (zh, words) in zip(bub, texts):
        ins = [e for e in s['els'] if e.get('tx') and b['y'] - 6 < e['y'] < b['y'] + b['h'] and e['n'] != 'Pinyin' and re.search(r'[一-鿿]', text_of(e)) and e['x'] < 30]
        remove(s, [e['id'] for e in s['els'] if e['n'] == 'Pinyin' and b['y'] - 6 < e['y'] < b['y'] + b['h']])
        remove(s, [e['id'] for e in ins[1:]])
        h = ins[0]
        sz = min(40.5, (b['w'] * 9.6 - 40) / tw(zh, 1))
        szp = min(20, sz * 0.5)
        block = sz * 1.2 + szp * 1.3
        top = b['y'] * 5.4 + (b['h'] * 5.4 - block) / 2 + szp * 1.3
        h.update(x=b['x'] + 2.0, w=b['w'] - 3.0, y=Y(top), h=Y(sz * 1.2))
        h['tx'].update(anchor='t', wrap=False, ins=[0, 0, 0, 0])
        h['tx']['p'] = [{'runs': [run(zh, round(sz, 1))], 'al': 'l'}]
        s['els'].remove(h); s['els'].insert(s['els'].index(b) + 1, h)   # chữ nằm trên khung
        pinyin_over(s, h, words, sz=round(szp, 1), ids_prefix='b' + h['id'] + '_', hid=False)

out = []
out.append(cover(B1, '第二课', '你是哪国人？', 'Bài 2 · Bạn là người nước nào?'))
out.append(banner(B1, 2, '你是哪国人？', 'Nǐ shì nǎ guó rén?', 'Bạn là người nước nào?', M + 'nhom-bia.webp'))
out.append(R(2))
# ôn tập bài 1 (trò chơi đầu giờ đã chuyển sang Lôi Đài)
out.append(noi_tu())
for i in (15, 16, 17):
    s = R(i); swap_chars(s, {YELLOW: M + 'nv-yaoyao.webp', SMALL: M + 'nv-hong.webp'}); big_text(s, 36); out.append(s)
# khởi động: đoán tất cả danh từ của bài qua hình (thay 4 slide khởi động cũ)
G = [('同学', 'tóngxué'), ('刘明', 'Liú Míng'), ('玛丽', 'Mǎlì'), ('中国', 'Zhōngguó'), ('美国', 'Měiguó'), ('加拿大', 'Jiānádà'), ('国', 'guó'), ('人', 'rén')]
s = guess_slide(B1, G, [(4, M + '63d280dc3a.webp'), (7, M + 'nv-yaoyao.webp'), (1, M + 'nv-liu.webp'), (0, M + 'nhom-tx.webp'), (6, M + 'cac-nuoc.webp'), (5, M + 'd754bfc304.webp'), (2, M + 'nv-dao.webp'), (3, M + '164545480b.webp')])
out.append(s)
# danh từ riêng lên ngay sau khởi động
out.append(word_cards(B1, 'Danh từ riêng', wc(TM3), None, per_row=5))
for i in (83, 84, 85, 86, 87):
    s = R(i)
    if i == 83:
        e = [e for e in s['els'] if e['n'].startswith('Hình minh họa')][0]; e.update(x=36.0, y=36.0, w=28.0, h=42.0); swap_img(e, M + 'nv-liu.webp')
    if i == 86: swap_img([e for e in s['els'] if e['n'].startswith('Hình minh họa')][0], M + 'nv-dao.webp')
    for e in s['els']:
        if e['n'] == 'Header title': set_text(e, 'Danh từ riêng')
    out.append(s)
# bài khóa 1
out += bk('Bài khóa 1', BK1, K1, 3)
out.append(word_cards(B1, 'Từ mới (1)', wc(TM1), M + '6bb972e40f.mp3'))
GRAM_EX = (39, 40, 44, 78, 81, 82)          # bài tập ngữ pháp → phần luyện tập
for i in range(29, 48):
    if i in GRAM_EX: continue
    s = R(i)
    if i == 33: swap_img([e for e in s['els'] if e['n'].startswith('Tranh')][0], M + 'nhom-men.webp')
    if i == 47: add_img(s, M + 'nv-yaoyao.webp', (4.7, 40.5, 24.5, 36.0), step_with=pen_id(s), n='Hình minh họa 人')
    out.append(s)
out += [R(48), R(49)]
fc1 = [R(i) for i in (50, 51, 52, 53)]; shuffle_cards(fc1, 2); out += fc1
out.append(luyen_noi('Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 刘老师 · B 学生 / 大卫',
                     'Đóng vai thầy giáo, giới thiệu bản thân với lớp:', '我来介绍一下儿。我姓……，叫……。',
                     [('我', 'Wǒ', None), ('来', 'lái', None), ('介绍', 'jièshào', None), ('一下儿', 'yíxiàr', None), ('我', 'wǒ', None), ('姓', 'xìng', None), ('叫', 'jiào', None)]))
s = R(55); add_listen(s, BK1[3]); out.append(s)
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, 3)
s = R(60); swap_chars(s, {M + '7abc0025ad.webp': M + 'av-mac.webp', M + '9ee0123d9f.webp': M + 'av-truc.webp'}, 'ctr')
bubbles(s, [('你是哪国人？', [('你', 'Nǐ', None), ('是', 'shì', None), ('哪国人', 'nǎ guó rén', None)]),
            ('我是___人。', [('我', 'Wǒ', None), ('是', 'shì', None), ('人', 'rén', None)])])
out += [s, R(61), R(62)]
# bài khóa 2
out += bk('Bài khóa 2', BK2, K2, 3)
out.append(word_cards(B1, 'Từ mới (2)', wc(TM2), M + '118d2174c4.mp3'))
for i in range(69, 83):
    if i in GRAM_EX: continue
    s = R(i)
    if i == 69: add_img(s, M + 'nv-mac.webp', (4.7, 40.5, 24.5, 36.0), step_with=pen_id(s), n='Hình minh họa 他')
    if i == 71:
        swap_chars(s, {YELLOW: M + 'nv-yaoyao.webp'})
        e = [x for x in s['els'] if x.get('img') == M + 'nv-yaoyao.webp'][0]; e.update(fit_img(CB + e['img'], 2.0, 38.0, 17.0, 56.0, 'b'))
    if i == 76: swap_img([e for e in s['els'] if e['n'].startswith('Hình minh họa')][0], M + 'nhom-ye.webp')
    out.append(s)
out.append(R(88))
fc2 = [R(89), R(90)]; shuffle_cards(fc2, 7); out += fc2
out.append(luyen_noi('Luyện nói theo nhóm', 'Phân vai đọc to hội thoại: A 大卫 · B 玛丽 · C 李军',
                     'Ba bạn một nhóm: một bạn giới thiệu hai bạn kia làm quen:', '我来介绍一下儿。他叫……，她叫……。',
                     [('我', 'Wǒ', None), ('来', 'lái', None), ('介绍', 'jièshào', None), ('一下儿', 'yíxiàr', None), ('他', 'tā', None), ('叫', 'jiào', None), ('她', 'tā', None), ('叫', 'jiào', None)]))
for i in (92, 93):
    s = R(i); add_listen(s, BK2[3]); out.append(s)
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, 3)
s = R(97); swap_chars(s, {M + '0bc2e5bc42.webp': M + 'av-dao.webp', M + '9ee0123d9f.webp': M + 'av-truc.webp'}, 'ctr')
bubbles(s, [('认识你很高兴。我是越南人，你呢？', [('认识', 'Rènshi', None), ('你', 'nǐ', None), ('很', 'hěn', None), ('高兴', 'gāoxìng', None), ('我', 'wǒ', None), ('是', 'shì', None), ('越南人', 'Yuènán rén', None), ('你', 'nǐ', None), ('呢', 'ne', None)]),
            ('我也很高兴。我是___人。', [('我', 'Wǒ', None), ('也', 'yě', None), ('很', 'hěn', None), ('高兴', 'gāoxìng', None), ('我', 'wǒ', None), ('是', 'shì', None), ('人', 'rén', None)])])
out += [s, R(98), R(99)]
# ---- phần luyện tập: bài tập tổng hợp + luyện nói → bài tập ngữ pháp → chữ Hán → mở rộng ----
out.append(R(118))
s = R(119)
e = [x for x in s['els'] if x.get('img') and x['n'].startswith('图片')][0]
e.update(x=74.0, y=38.0, w=20.0, h=56.0); swap_img(e, M + 'nv-liu.webp', 'b'); out.append(s)
s = R(120)
remove(s, [e['id'] for e in s['els'] if e['n'].startswith('Thanh giờ') or e['n'].startswith('Đồng hồ') or '60s' in text_of(e) or (e['n'] in ('Shape 24', 'Shape 27'))])
out.append(s)
for i in GRAM_EX:
    s = R(i); corner_label(s); out.append(s)
out += [R(i) for i in range(104, 109)]
s = R(109); remove(s, [e['id'] for e in s['els'] if e.get('tx') and (text_of(e).startswith('?') or text_of(e).startswith('Gợi ý'))]); out.append(s)
out += [R(i) for i in range(110, 118)]
out += [R(121), R(122), R(123)]
s = R(124); swap_img([e for e in s['els'] if e['n'] == '瑶老师'][0], M + 'nv-yaoyao.webp', 'b'); out.append(s)
s = R(125); end_slide(s, KEY); out.append(s)

# ---------- toàn bài: màu, phông, linh vật đầu trang, nhãn ----------
for k, s in enumerate(out):
    if k > 1: vocab_form(s); vocab_steps(s)
    fix_flashcards(s); fit_pill(s)
    recolor(s)
    label_pills(s)
    for e in s['els']:
        if e['n'] == 'Header mascot': e['img'] = M + 'header.webp'
        if e['n'] == 'Header title' and e.get('tx'):
            for p in e['tx']['p']:
                for r in p['runs']: r['f'] = 'Calibri'; r['c'] = '#33230f'
renumber(out, KEY)
raw['slides'] = out
json.dump(raw, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
print('Bài 2:', len(out), 'slide')
