"""HSK 1 · Bài 4 (我有两个孩子): sửa slide sau khi chuyển PPT của cô sang web, theo FORM CHUẨN (khung = tools/sua_slides_bai1.py).

Cách chạy (luôn chạy trên bản vừa chuyển, không chạy hai lần lên cùng một tệp):
    python3 tools/pptx2web.py "Bài_4_我有两个孩子.pptx" content/hsk-1 4
    cp content/hsk-1/slides-4.json /tmp/slides-4-goc.json
    python3 tools/sua_slides_bai4.py /tmp/slides-4-goc.json

Âm thanh cắt sẵn trong content/hsk-1/media/4 (kiểm ASR paraformer): w-*.mp3 từng từ (từ 4-2, 4-4, 4-6; 刘明/杨同乐 đọc máy),
k1-*/k2-*/k3-* từng câu (từ 4-1, 4-3, 4-5); âm SBT phần ngữ âm cắt theo từng slide: nam-bien-dieu, nam-thanh-nhe, lt-1…lt-4.
"""
import copy, json, os, random, shutil, sys
os.environ.setdefault('YY_BOOK_DIR', 'content/hsk-1')
sys.path.insert(0, os.path.dirname(__file__))
from form_chung import *

KEY = '4'; M = 'media/4/'
P = CB + 'slides-4.json'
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
L1, L2, L3 = '刘明', '王一雪', '杨同乐'
K1 = [dict(s=L1, zh=['一飞忙吗？'], py=['Yīfēi máng ma?'], vi=['Nhất Phi bận không?'], a=M + 'k1-1.mp3'),
      dict(s=L2, zh=['她很忙。'], py=['Tā hěn máng.'], vi=['Cô ấy rất bận.'], a=M + 'k1-2.mp3'),
      dict(s=L1, zh=['她有多少个学生？'], py=['Tā yǒu duōshao gè xuésheng?'], vi=['Cô ấy có bao nhiêu học sinh?'], a=M + 'k1-3.mp3'),
      dict(s=L2, zh=['她有二十个学生。'], py=['Tā yǒu èrshí gè xuésheng.'], vi=['Cô ấy có hai mươi học sinh.'], a=M + 'k1-4.mp3')]
K2a = [dict(s=L2, zh=['我有两个哥哥，你呢？'], py=['Wǒ yǒu liǎng gè gēge, nǐ ne?'], vi=['Tôi có hai anh trai, còn anh?'], a=M + 'k2-1.mp3'),
       dict(s=L3, zh=['我没有哥哥。'], py=['Wǒ méiyǒu gēge.'], vi=['Tôi không có anh trai.'], a=M + 'k2-2.mp3')]
K2b = [dict(s=L2, zh=['你家有几口人？'], py=['Nǐ jiā yǒu jǐ kǒu rén?'], vi=['Nhà anh có mấy người?'], a=M + 'k2-3.mp3'),
       dict(s=L3, zh=['我家有四口人，', '爸爸、妈妈、妹妹和我。'], py=['Wǒ jiā yǒu sì kǒu rén,', 'bàba, māma, mèimei hé wǒ.'],
            vi=['Nhà tôi có bốn người: bố, mẹ, em gái và tôi.'], a=M + 'k2-4.mp3')]
K3a = [dict(s=L3, zh=['这是您儿子吗？'], py=['Zhè shì nín érzi ma?'], vi=['Đây là con trai chị à?'], a=M + 'k3-1.mp3'),
       dict(s=L2, zh=['是的。我有两个孩子，', '一个儿子，一个女儿。'], py=['Shì de. Wǒ yǒu liǎng gè háizi,', "yí gè érzi, yí gè nǚ'ér."],
            vi=['Đúng vậy. Tôi có hai đứa con, một trai, một gái.'], a=M + 'k3-2.mp3')]
K3b = [dict(s=L3, zh=['您儿子几岁？'], py=['Nín érzi jǐ suì?'], vi=['Con trai chị mấy tuổi?'], a=M + 'k3-3.mp3'),
       dict(s=L2, zh=['他今年五岁。'], py=['Tā jīnnián wǔ suì.'], vi=['Năm nay cháu năm tuổi.'], a=M + 'k3-4.mp3'),
       dict(s=L3, zh=['您女儿多大？'], py=["Nín nǚ'ér duō dà?"], vi=['Con gái chị bao nhiêu tuổi?'], a=M + 'k3-5.mp3'),
       dict(s=L2, zh=['她今年十二。'], py=["Tā jīnnián shí'èr."], vi=['Năm nay cháu mười hai.'], a=M + 'k3-6.mp3')]
BK1 = ('在家里 · 聊天儿', 'Ở nhà, Lưu Minh và Vương Nhất Tuyết đang trò chuyện.', M + '00644daa63.webp', M + '772ddbe6c0.mp3')
BK2 = ('在公司里 · 聊天儿', 'Ở công ty, Vương Nhất Tuyết và Dương Đồng Lạc trò chuyện lúc nghỉ giải lao.', M + 'f4a0c3d273.webp', M + '2fcd7a91ad.mp3')
BK3 = ('在街上 · 偶遇', 'Trên phố, Vương Nhất Tuyết đưa con trai đi và tình cờ gặp Dương Đồng Lạc.', M + '312d6842c7.webp', M + '82a26bd245.mp3')

# (pinyin, từ loại, nghĩa, âm)
V = {
    '刘明': ('Liú Míng', 'dt. riêng', 'Lưu Minh', 'liuming'), '杨同乐': ('Yáng Tónglè', 'dt. riêng', 'Dương Đồng Lạc', 'yangtongle'),
    '有': ('yǒu', 'đgt.', 'có', 'you'), '多少': ('duōshao', 'đt.', 'bao nhiêu', 'duoshao'), '个': ('gè', 'lượng từ', 'cái, chiếc, người', 'ge'),
    '哥哥': ('gēge', 'dt.', 'anh trai', 'gege'), '呢': ('ne', 'trợ từ', '…thì sao? (hỏi lại)', 'ne'), '没有': ('méiyǒu', 'đgt.', 'không có', 'meiyou'),
    '家': ('jiā', 'dt.', 'nhà, gia đình', 'jia'), '几': ('jǐ', 'đt.', 'mấy', 'ji'), '口': ('kǒu', 'lượng từ', 'khẩu (người trong nhà)', 'kou'),
    '爸爸': ('bàba', 'dt.', 'bố', 'baba'), '妈妈': ('māma', 'dt.', 'mẹ', 'mama'), '妹妹': ('mèimei', 'dt.', 'em gái', 'meimei'),
    '和': ('hé', 'liên từ', 'và', 'he'), '儿子': ('érzi', 'dt.', 'con trai', 'erzi'), '孩子': ('háizi', 'dt.', 'con, đứa trẻ', 'haizi'),
    '女儿': ("nǚ'ér", 'dt.', 'con gái', 'nver'), '岁': ('suì', 'lượng từ', 'tuổi', 'sui'), '他': ('tā', 'đt.', 'anh ấy, ông ấy', 'ta'),
    '今年': ('jīnnián', 'dt.', 'năm nay', 'jinnian'), '多': ('duō', 'đt.', 'bao (nhiêu)', 'duo'), '大': ('dà', 'tt.', '(tuổi) lớn', 'da'),
}
card = lambda h: (h, V[h][0], V[h][2], M + f'w-{V[h][3]}.mp3')
flash = lambda h: (V[h][0], h, V[h][1], V[h][2])
# GIF bút thuận, hình minh họa và bộ thủ lấy từ slide từng từ trong PPT của cô
def raw_word(i):
    s = RAW[i - 1]
    g = [e for e in s['els'] if e['n'].startswith('Bút thuận')]
    il = [e['img'] for e in s['els'] if e['n'].startswith('Hình minh')]
    return [(e['n'].split()[-1], e['img']) for e in g], (il[0] if il else None)
# ví dụ: (câu, [(chữ, pinyin)])
P_ = lambda *a: list(a)
EX = {
    '有': [('她有二十个学生。', P_(('她', 'Tā'), ('有', 'yǒu'), ('二十', 'èrshí'), ('个', 'gè'), ('学生', 'xuésheng'))),
          ('我有两个哥哥。', P_(('我', 'Wǒ'), ('有', 'yǒu'), ('两', 'liǎng'), ('个', 'gè'), ('哥哥', 'gēge')))],
    '多少': [('她有多少个学生？', P_(('她', 'Tā'), ('有', 'yǒu'), ('多少', 'duōshao'), ('个', 'gè'), ('学生', 'xuésheng'))),
            ('王老师有多少个学生？', P_(('王老师', 'Wáng lǎoshī'), ('有', 'yǒu'), ('多少', 'duōshao'), ('个', 'gè'), ('学生', 'xuésheng')))],
    '个': [('我有两个哥哥。', P_(('我', 'Wǒ'), ('有', 'yǒu'), ('两', 'liǎng'), ('个', 'gè'), ('哥哥', 'gēge'))),
          ('她有一个姐姐。', P_(('她', 'Tā'), ('有', 'yǒu'), ('一', 'yí'), ('个', 'gè'), ('姐姐', 'jiějie')))],
    '哥哥': [('我有两个哥哥。', P_(('我', 'Wǒ'), ('有', 'yǒu'), ('两', 'liǎng'), ('个', 'gè'), ('哥哥', 'gēge'))),
            ('他是我哥哥。', P_(('他', 'Tā'), ('是', 'shì'), ('我', 'wǒ'), ('哥哥', 'gēge')))],
    '呢': [('我有两个哥哥，你呢？', P_(('我', 'Wǒ'), ('有', 'yǒu'), ('两', 'liǎng'), ('个', 'gè'), ('哥哥', 'gēge'), ('你', 'nǐ'), ('呢', 'ne'))),
          ('我是中国人，你呢？', P_(('我', 'Wǒ'), ('是', 'shì'), ('中国人', 'Zhōngguó rén'), ('你', 'nǐ'), ('呢', 'ne')))],
    '没有': [('我没有哥哥。', P_(('我', 'Wǒ'), ('没有', 'méiyǒu'), ('哥哥', 'gēge'))),
            ('我没有姐姐。', P_(('我', 'Wǒ'), ('没有', 'méiyǒu'), ('姐姐', 'jiějie')))],
    '家': [('我家有四口人。', P_(('我', 'Wǒ'), ('家', 'jiā'), ('有', 'yǒu'), ('四', 'sì'), ('口', 'kǒu'), ('人', 'rén'))),
          ('你家有几口人？', P_(('你', 'Nǐ'), ('家', 'jiā'), ('有', 'yǒu'), ('几', 'jǐ'), ('口', 'kǒu'), ('人', 'rén')))],
    '几': [('你家有几口人？', P_(('你', 'Nǐ'), ('家', 'jiā'), ('有', 'yǒu'), ('几', 'jǐ'), ('口', 'kǒu'), ('人', 'rén'))),
          ('您儿子几岁？', P_(('您', 'Nín'), ('儿子', 'érzi'), ('几', 'jǐ'), ('岁', 'suì')))],
    '口': [('我家有三口人。', P_(('我', 'Wǒ'), ('家', 'jiā'), ('有', 'yǒu'), ('三', 'sān'), ('口', 'kǒu'), ('人', 'rén'))),
          ('他家有五口人。', P_(('他', 'Tā'), ('家', 'jiā'), ('有', 'yǒu'), ('五', 'wǔ'), ('口', 'kǒu'), ('人', 'rén')))],
    '爸爸': [('这是我爸爸。', P_(('这', 'Zhè'), ('是', 'shì'), ('我', 'wǒ'), ('爸爸', 'bàba'))),
            ('我爸爸是老师。', P_(('我', 'Wǒ'), ('爸爸', 'bàba'), ('是', 'shì'), ('老师', 'lǎoshī')))],
    '妈妈': [('这是我妈妈。', P_(('这', 'Zhè'), ('是', 'shì'), ('我', 'wǒ'), ('妈妈', 'māma'))),
            ('我妈妈很忙。', P_(('我', 'Wǒ'), ('妈妈', 'māma'), ('很', 'hěn'), ('忙', 'máng')))],
    '妹妹': [('我有一个妹妹。', P_(('我', 'Wǒ'), ('有', 'yǒu'), ('一', 'yí'), ('个', 'gè'), ('妹妹', 'mèimei'))),
            ('我妹妹今年五岁。', P_(('我', 'Wǒ'), ('妹妹', 'mèimei'), ('今年', 'jīnnián'), ('五', 'wǔ'), ('岁', 'suì')))],
    '和': [('爸爸、妈妈、妹妹和我。', P_(('爸爸', 'Bàba'), ('妈妈', 'māma'), ('妹妹', 'mèimei'), ('和', 'hé'), ('我', 'wǒ'))),
          ('我和她是同学。', P_(('我', 'Wǒ'), ('和', 'hé'), ('她', 'tā'), ('是', 'shì'), ('同学', 'tóngxué')))],
    '儿子': [('这是您儿子吗？', P_(('这', 'Zhè'), ('是', 'shì'), ('您', 'nín'), ('儿子', 'érzi'), ('吗', 'ma'))),
            ('我有一个儿子。', P_(('我', 'Wǒ'), ('有', 'yǒu'), ('一', 'yí'), ('个', 'gè'), ('儿子', 'érzi')))],
    '孩子': [('我有两个孩子。', P_(('我', 'Wǒ'), ('有', 'yǒu'), ('两', 'liǎng'), ('个', 'gè'), ('孩子', 'háizi'))),
            ('你有几个孩子？', P_(('你', 'Nǐ'), ('有', 'yǒu'), ('几', 'jǐ'), ('个', 'gè'), ('孩子', 'háizi')))],
    '女儿': [('您女儿多大？', P_(('您', 'Nín'), ('女儿', "nǚ'ér"), ('多', 'duō'), ('大', 'dà'))),
            ('她有一个女儿。', P_(('她', 'Tā'), ('有', 'yǒu'), ('一', 'yí'), ('个', 'gè'), ('女儿', "nǚ'ér")))],
    '岁': [('他今年五岁。', P_(('他', 'Tā'), ('今年', 'jīnnián'), ('五', 'wǔ'), ('岁', 'suì'))),
          ('您儿子几岁？', P_(('您', 'Nín'), ('儿子', 'érzi'), ('几', 'jǐ'), ('岁', 'suì')))],
    '他': [('他今年五岁。', P_(('他', 'Tā'), ('今年', 'jīnnián'), ('五', 'wǔ'), ('岁', 'suì'))),
          ('他是我同学。', P_(('他', 'Tā'), ('是', 'shì'), ('我', 'wǒ'), ('同学', 'tóngxué')))],
    '今年': [('他今年五岁。', P_(('他', 'Tā'), ('今年', 'jīnnián'), ('五', 'wǔ'), ('岁', 'suì'))),
            ('我今年二十岁。', P_(('我', 'Wǒ'), ('今年', 'jīnnián'), ('二十', 'èrshí'), ('岁', 'suì')))],
    '多': [('您女儿多大？', P_(('您', 'Nín'), ('女儿', "nǚ'ér"), ('多', 'duō'), ('大', 'dà'))),
          ('你妈妈今年多大？', P_(('你', 'Nǐ'), ('妈妈', 'māma'), ('今年', 'jīnnián'), ('多', 'duō'), ('大', 'dà')))],
    '大': [('你今年多大？', P_(('你', 'Nǐ'), ('今年', 'jīnnián'), ('多', 'duō'), ('大', 'dà'))),
          ('你哥哥多大？', P_(('你', 'Nǐ'), ('哥哥', 'gēge'), ('多', 'duō'), ('大', 'dà')))],
    '刘明': [('刘明，你好！', P_(('刘明', 'Liú Míng'), ('你好', 'nǐ hǎo'))),
            ('这是刘明。', P_(('这', 'Zhè'), ('是', 'shì'), ('刘明', 'Liú Míng')))],
    '杨同乐': [('杨同乐，你好！', P_(('杨同乐', 'Yáng Tónglè'), ('你好', 'nǐ hǎo'))),
             ('杨同乐没有哥哥。', P_(('杨同乐', 'Yáng Tónglè'), ('没有', 'méiyǒu'), ('哥哥', 'gēge')))],
}
PH = {'有': ['有学生', '有哥哥', '有两个孩子'], '多少': ['多少个学生', '多少人'], '个': ['两个人', '一个哥哥', '几个孩子'],
      '哥哥': ['两个哥哥', '我哥哥'], '呢': ['你呢？', '你家呢？'], '没有': ['没有哥哥', '没有孩子'], '家': ['我家', '你家', '老师家'],
      '几': ['几口人', '几个孩子', '几岁'], '口': ['三口人', '四口人', '几口人'], '爸爸': ['我爸爸', '爸爸和妈妈'], '妈妈': ['我妈妈', '妈妈和我'],
      '妹妹': ['一个妹妹', '我妹妹'], '和': ['爸爸和妈妈', '我和你'], '儿子': ['一个儿子', '您儿子'], '孩子': ['两个孩子', '几个孩子'],
      '女儿': ['一个女儿', '您女儿'], '岁': ['五岁', '几岁', '二十岁'], '他': ['他们', '他家'], '今年': ['今年五岁', '今年多大'],
      '多': ['多大', '多少'], '大': ['多大', '今年多大'], '刘明': ['刘 (họ Lưu)', '明 (tên)'], '杨同乐': ['杨 (họ Dương)', '同乐 (tên)']}


def rads_of(i):
    """bộ thủ (bộ, giải thích) từ slide từ của PPT: các ô ở hàng cuối"""
    s = RAW[i - 1]
    t = [e for e in s['els'] if e.get('tx') and e['y'] > 70 and text_of(e).strip() and '·' not in text_of(e)]
    t.sort(key=lambda e: e['x'])
    vals = [text_of(e).strip() for e in t if text_of(e).strip() not in ('—',)]
    vals = [v for v in vals if not v.startswith('Bài ')]
    return [(vals[k], vals[k + 1]) for k in range(0, len(vals) - 1, 2)]


def tu(title, h, slide_no):
    g, il = raw_word(slide_no)
    p, l, m, _ = V[h]
    return vocab_slide(title, h, p, l, m, g, il, rads_of(slide_no), PH[h], EX[h])


def danh_rieng(h, slide_no):
    s = RAW[slide_no - 1]
    g = [(e['n'].split()[-1], e['img']) for e in s['els'] if e['n'].startswith('Bút thuận')]
    il = [e['img'] for e in s['els'] if e.get('img') and e['w'] > 20][0]
    rr = [e for e in s['els'] if e.get('tx') and e['x'] > 85 and e['y'] < 50] + [e for e in s['els'] if e.get('tx') and 88 < e['x'] + e['w'] < 100 and e['y'] < 50]
    return il, g


def gram(i, t):
    s = R(i); header_title(s, t); return s


# ================= dựng lại thứ tự slide =================
out = []
s = cover(B1, '第四课', '我有两个孩子', 'Bài 4 · Tôi có hai đứa con')
for e in s['els']:
    if e['n'] == 'Tên sách': set_text(e, '新HSK教程')
    elif e['n'] == 'Tên tập': set_text(e, '一级 · HSK 1')
    elif e['n'] == 'Tên sách tiếng Việt': set_text(e, 'Giáo trình New HSK 1')
out.append(s)
out.append(banner(B1, 4, '我有两个孩子', 'Wǒ yǒu liǎng gè háizi', 'Tôi có hai đứa con', M + '6822f47a18.webp'))
s = copy.deepcopy(B1[2]); E = {e['id']: e for e in s['els']}
set_text(E['2'], '4'); set_text(E['4'], '我有两个孩子'); set_text(E['7'], 'Tôi có hai đứa con'); set_text(E['10'], 'Wǒ yǒu liǎng gè háizi')
r0 = E['14']['tx']['p'][0]['runs']
E['14']['tx']['p'] = [{'runs': [dict(r0[0]), dict(r0[1], t='  ' + zh), dict(r0[2], t='    ' + vi, sz=20.0)], 'al': 'l', 'sa': 10}
                      for zh, vi in (('“有”字句（1）', 'Câu chữ “有”: sở hữu người, vật'), ('A……，B呢？', 'Hỏi lại với “呢”'),
                                     ('数词、量词', 'Số đếm và lượng từ 个、口'), ('年龄问答', 'Hỏi – đáp tuổi: 几岁 / 多大'))]
out.append(s)
# ngữ âm (âm SBT cắt đúng từng slide)
AU = {7: 'nam-bien-dieu', 8: 'nam-thanh-nhe', 10: 'lt-1', 11: 'lt-2', 12: 'lt-3', 13: 'lt-4'}
for i in (7, 8, 9, 10, 11, 12, 13):
    s = R(i)
    aus = [e for e in s['els'] if e.get('audio')]
    if i in AU:
        if aus:
            for e in aus: e['audio'] = M + AU[i] + '.mp3'
        else:
            lo = copy.deepcopy([e for e in RAW[9]['els'] if e.get('audio')][0]); lo['audio'] = M + AU[i] + '.mp3'
            s['els'].append(lo); s.setdefault('trg', {})[lo['id']] = [{'id': lo['id'], 'a': 'play'}]
            for e in RAW[9]['els']:
                if text_of(e).strip() == 'SBT' and abs(e['y'] - lo['y']) < 5:
                    s['els'].append(copy.deepcopy(e))
    out.append(s)
# khởi động: 热身 của sách (nối từ với tranh) theo dạng đoán từ qua hình
GI = [('五', 'wǔ'), ('哥哥', 'gēge'), ('学生', 'xuésheng'), ('六十岁', 'liùshí suì'), ('妈妈', 'māma'), ('老师', 'lǎoshī')]
out.append(guess_slide(B1, GI, [(3, M + 'b7223ae225.webp'), (0, M + '51f6262aa2.webp'), (2, M + 'cbbcc48356.webp'),
                                (5, M + 'aac69fef28.webp'), (4, M + 'ea75c057db.webp'), (1, M + '017be00ecd.webp')]))
# ảnh 热身 là ảnh ngang, đặt vào ô dọc thì quá nhỏ → phóng to lấp đầy ô, cắt bớt hai bên (không méo)
for e in out[-1]['els']:
    if e['id'].startswith('gi'):
        from PIL import Image as _I
        iw, ih = _I.open(CB + e['img']).size
        e['y'], e['h'] = 55.0, 27.8
        box = e['w'] * 16 / (e['h'] * 9); c = max(0.0, (1 - box / (iw / ih)) / 2)
        e['crop'] = [round(c, 4), 0, round(c, 4), 0]
# danh từ riêng
out.append(word_cards(B1, 'Danh từ riêng', [card('刘明'), card('杨同乐')]))
for h, i in (('刘明', 5), ('杨同乐', 6)):
    il, g = danh_rieng(h, i)
    rd = {5: [('刂', 'Bộ đao đứng: dao (刘)'), ('日', 'Bộ nhật: mặt trời (明)')], 6: [('木', 'Bộ mộc: cây (杨)'), ('冂', 'Bộ quynh: vùng biên (同)')]}[i]
    p, l, m, _ = V[h]
    out.append(vocab_slide('Danh từ riêng', h, p, l, m, g, il, rd, PH[h], EX[h]))

# ---- bài khóa 1 ----
out.append(dialogue(B1, KEY, 'Bài khóa 1', *BK1, K1))
out.append(word_cards(B1, 'Từ mới (1)', [card(h) for h in ('有', '多少', '个')], M + '5428e352e4.mp3'))
T1 = 'Bài khóa 1 · 生词'
out.append(tu(T1, '有', 17))
out += [gram(25, 'Ngữ pháp · “有”字句'), gram(26, 'Ngữ pháp · 有 và 没有')]
out.append(tu(T1, '多少', 18))
out += [gram(27, 'Ngữ pháp · Số đếm 0–9'), gram(28, 'Ngữ pháp · Số đếm 10–99'), gram(29, 'Ngữ pháp · Số đếm 100–9999')]
out.append(tu(T1, '个', 19))
out.append(gram(30, 'Ngữ pháp · 二 và 两'))
out.append(R(20))                                            # nối từ
out += flash_slides('Bài khóa 1', [flash(h) for h in ('有', '多少', '个')], 41)
out.append(luyen_noi('Luyện nói theo cặp', f'Phân vai đọc to hội thoại: A {L1} · B {L2}',
                     'Hai bạn một nhóm, hỏi – đáp về thầy cô của mình:', '王老师有多少个学生？',
                     [('王老师', 'Wáng lǎoshī', None), ('有', 'yǒu', None), ('多少', 'duōshao', None), ('个', 'gè', None), ('学生', 'xuésheng', None)]))
out.append(dialogue(B1, KEY, 'Đọc phân vai · Bài khóa 1', *BK1, K1))
out.append(R(23))                                            # đến lượt bạn
out.append(R(24))                                            # câu hỏi bài khóa 1

# ---- bài khóa 2 ----
out.append(dialogue(B1, KEY, 'Bài khóa 2 (1/2)', *BK2, K2a))
out.append(dialogue(B1, KEY, 'Bài khóa 2 (2/2)', *BK2, K2b))
out.append(word_cards(B1, 'Từ mới (2)', [card(h) for h in ('哥哥', '呢', '没有', '家', '几', '口', '爸爸', '妈妈', '妹妹', '和')], M + '7d983edc28.mp3'))
T2 = 'Bài khóa 2 · 生词'
out.append(tu(T2, '哥哥', 37))
out.append(tu(T2, '呢', 38)); out.append(gram(56, 'Ngữ pháp · 呢'))
out.append(tu(T2, '没有', 39))
out.append(tu(T2, '家', 40))
out.append(tu(T2, '几', 41))
out.append(tu(T2, '口', 42)); out.append(gram(57, 'Ngữ pháp · Số + lượng từ + danh từ'))
for h, i in (('爸爸', 43), ('妈妈', 44), ('妹妹', 45), ('和', 46)): out.append(tu(T2, h, i))
out += [R(47), R(48)]                                        # nối từ
out += flash_slides('Bài khóa 2', [flash(h) for h in ('哥哥', '呢', '没有', '家', '几', '口', '爸爸', '妈妈', '妹妹', '和')], 42)
out.append(luyen_noi('Luyện nói theo cặp', f'Phân vai đọc to hội thoại: A {L2} · B {L3}',
                     'Hai người một nhóm, hội thoại theo tình huống thực tế của mình:', '你家有几口人？',
                     [('你', 'Nǐ', None), ('家', 'jiā', None), ('有', 'yǒu', None), ('几', 'jǐ', None), ('口', 'kǒu', None), ('人', 'rén', None)]))
s = R(32); header_title(s, '听后回答 · Bài khóa 2'); out.append(s)
out.append(dialogue(B1, KEY, 'Đọc phân vai · Bài khóa 2 (1/2)', *BK2, K2a))
out.append(dialogue(B1, KEY, 'Đọc phân vai · Bài khóa 2 (2/2)', *BK2, K2b))
out.append(R(55))                                            # đến lượt bạn

# ---- bài khóa 3 ----
out.append(dialogue(B1, KEY, 'Bài khóa 3 (1/2)', *BK3, K3a))
out.append(dialogue(B1, KEY, 'Bài khóa 3 (2/2)', *BK3, K3b))
out.append(word_cards(B1, 'Từ mới (3)', [card(h) for h in ('儿子', '孩子', '女儿', '岁', '他', '今年', '多', '大')], M + 'd22eb6d38d.mp3'))
T3 = 'Bài khóa 3 · 生词'
for h, i in (('儿子', 65), ('孩子', 66), ('女儿', 67), ('岁', 68), ('他', 69), ('今年', 70), ('多', 71), ('大', 72)): out.append(tu(T3, h, i))
out.append(gram(79, 'Ngữ pháp · 几岁 và 多大'))
out += [R(73), R(74)]                                        # nối từ
out += flash_slides('Bài khóa 3', [flash(h) for h in ('儿子', '孩子', '女儿', '岁', '他', '今年', '多', '大')], 43)
out.append(luyen_noi('Luyện nói theo cặp', f'Phân vai đọc to hội thoại: A {L3} · B {L2}',
                     'Hai người một nhóm, hỏi – đáp về tuổi của người trong gia đình:', '你哥哥多大？',
                     [('你', 'Nǐ', None), ('哥哥', 'gēge', None), ('多', 'duō', None), ('大', 'dà', None)]))
s = R(60); header_title(s, '听后回答 · Bài khóa 3'); out.append(s)
out.append(dialogue(B1, KEY, 'Đọc phân vai · Bài khóa 3 (1/2)', *BK3, K3a))
out.append(dialogue(B1, KEY, 'Đọc phân vai · Bài khóa 3 (2/2)', *BK3, K3b))
out.append(R(82))                                            # đến lượt bạn
out.append(R(81))                                            # câu hỏi bài khóa 3

# ---- luyện tập ----
out += [R(83), R(84)]                                        # bài tập tổng hợp
out.append(R(85))                                            # hoạt động trên lớp (luyện nói)
s = R(58); corner_label(s); out.append(s)                    # bài tập ngữ pháp
out += [R(86), R(87), R(88)]                                 # tổng kết, 生词表
s = m2(MAU2['btvn'])
for e in s['els']:
    t = text_of(e)
    if t.startswith('BTVN · Buổi'): set_text(e, 'BTVN · Buổi 9')
    elif t.startswith('BTVN BUỔI'): set_text(e, 'BTVN BUỔI 9  · BÀI 4')
    elif t.startswith('★'):
        items = [('★ Bài tập bắt buộc', None),
                 ('Quay video giới thiệu bản thân và gia đình dựa vào gợi ý sau: “大家好。我姓……，叫……。我是越南人。我家有……口人：爸爸、……和我。我爸爸妈妈也是越南人。我有哥哥，没有姐姐。我今年……岁。我爸爸……岁、妈妈……岁。他们是老师。我哥哥……岁。他是学生。我也是学生。”', 1),
                 ('BT SBT bài 4 (trang 015–021)', 2), ('BT tự luận bài 4', 3), ('☆ Bài tập khuyến khích', None),
                 ('Luyện viết và học thuộc từ mới bài 4 (luyện viết trong vở tập viết)', 1), ('Gõ lại ba bài khóa bài 4', 2), ('Chép trước từ vựng bài 5', 3)]
        e['tx']['p'] = [{'runs': [run(t, 20.0, '#8a5a2b', 'Calibri')], 'al': 'l'} if n is None else
                        {'runs': [run(f'{n}.  ', 20.0, GOLD, 'Calibri'), run(t, 20.0, '#33230f', 'Calibri' if not re.search('[一-鿿]', t) else 'KaiTi')], 'al': 'l'} for t, n in items]
        e['tx']['wrap'] = True
out.append(s)
s = m2(MAU2['ket'])
remove(s, ['13', '14'])
for e in s['els']:
    if text_of(e).startswith('Tan học!'): set_text(e, 'Tan học! Hẹn gặp lại cả lớp ở Bài 5')
s['els'] += [txt('cdl1', 'Câu động lực', 5.0, 48.0, 90.0, 12.0, [run('家和万事兴', 44.0, '#b02a22')], al='ctr'),
             txt('cdl2', 'Câu động lực', 5.0, 60.5, 90.0, 7.5, [run('Gia đình hòa thuận thì mọi việc đều hưng thịnh.', 23.0, '#6e5534', 'Calibri', i=1)], al='ctr')]
out.append(s)

# ---------- toàn bài: màu, phông, linh vật đầu trang, nhãn ----------
for k, s in enumerate(out):
    fix_flashcards(s); fit_pill(s)
    recolor(s)
    label_pills(s)
    for e in s['els']:
        if e.get('tx') and text_of(e).startswith('你来说 ·'):            # nhãn "Đến lượt bạn": chữ trắng trên nền nhạt bị chìm
            for p in e['tx']['p']:
                for r in p['runs']: r['c'] = '#8a5a2b'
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
# ảnh/âm của khung mẫu (đường dẫn media/1 của khung Boya) → chép sang media/4
js = json.dumps(out, ensure_ascii=False)
for f in set(re.findall(r'media/1/([^"]+)', js)):
    src = MAU + 'media/1/' + f
    if not os.path.exists(src): src = CB + 'media/1/' + f
    if os.path.exists(src): shutil.copy(src, CB + M + f)
    else: print('THIẾU', f)
out = json.loads(js.replace('media/1/', M))
renumber(out, KEY)
raw['slides'] = out
json.dump(raw, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
for f in set(re.findall(r'media/4/[^"]+', json.dumps(out, ensure_ascii=False))):
    if not os.path.exists(CB + f): print('THIẾU', f)
print('Bài 4:', len(out), 'slide')
