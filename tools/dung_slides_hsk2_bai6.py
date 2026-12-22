"""HSK 2 · Bài 6 (小雪，生日快乐！): Giảng Đường dựng TỪ ĐẦU theo FORM CHUẨN của 瑶瑶书院 (chốt 15/12/2026),
khung chép từ tools/dung_slides_bai4.py của web Boya (khuôn slide Bài 2 cố định ở tools/khuon/slides-2-v1.json, khung Bài 1 ở tools/mau-boya).
Nguồn: PPT bản cam của NXB (_新HSK教程2_第6课.pptx: ảnh từ vựng, ảnh bài khóa, ảnh 热身) + sách (bài khóa, pinyin, bài tập) + audio 6-1…6-8 cô gửi.
Chạy:  python3 tools/dung_slides_hsk2_bai6.py      → content/hsk-2/slides-6.json
Tư liệu trong content/hsk-2/media/6: k1-*…k4-* (từng câu cắt từ 6-1/6-3/6-5/6-7, kiểm ASR), k*-all (cả bài), w-* (từng từ, cắt từ 6-2/6-4/6-6/6-8),
tm1…tm4 (bảng từ của sách), bt-<mã unicode>.gif (chữ chạy tự tạo), h-* (ảnh từ vựng PPT), ws-* (ảnh 热身), nhom-* (ảnh bài khóa), av-* (ảnh đại diện cắt từ ảnh bìa),
mt-1…4 (tranh 综合练习 cắt từ sách tr.53), mr-* (từ mở rộng), cau-dong-luc*.webp (家和万事兴). Ảnh/âm khung mẫu tự chép vào media/6 (tên m1-…, m2-…).
Cần repo yaoyao-shuyuan nằm cạnh repo này (../yaoyao-shuyuan) để lấy ảnh khung mẫu media/2 nếu thiếu.
"""
import copy, json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('YY_BOOK_DIR', 'content/hsk-2')
from form_chung import *
from pinyin_cau import py_words

KEY = '6'; M = 'media/6/'
P = CB + 'slides-6.json'
B1 = b1()
B2 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'khuon', 'slides-2-v1.json')))['slides']  # khuôn Bài 2 trước khi sửa 15/12 (số slide cố định)
T2 = lambda i: copy.deepcopy(B2[i - 1])
GOLD, LGOLD, CREAM, INK, BROWN, BROWN2, RED, JADE = '#b8862a', '#f6e4b0', '#fff9ec', '#33230f', '#6e5534', '#8a5a2b', '#b02a22', '#2f7d70'
_n = [0]
def nid(p='x'):
    _n[0] += 1; return f'{p}{_n[0]}'

# ================= phần tử cơ bản =================
def T(x, y, w, h, paras, sz=24, c=INK, f='Calibri', al='l', anchor='ctr', hid=False, wrap=True, b=False, id=None, n='Chữ'):
    """paras: chuỗi (tách dòng bằng |) hoặc list run-list."""
    if isinstance(paras, str): paras = [[run(t, sz, c, f, **({'b': 1} if b else {}))] for t in paras.split('|')]
    e = {'id': id or nid('t'), 'n': n, 'x': x, 'y': y, 'w': w, 'h': h, 'g': 'rect',
         'tx': {'anchor': anchor, 'ins': [0, 0, 0, 0], 'wrap': wrap, 'p': [{'runs': r, 'al': al} for r in paras]}}
    if hid: e['hid'] = 1
    return e

def BOX(x, y, w, h, fill='#ffffff', ln=GOLD, rad=0.18, hid=False, n='Khung', g='roundRect', lw=0.2777777777777778):
    e = {'id': nid('k'), 'n': n, 'x': x, 'y': y, 'w': w, 'h': h, 'g': g, 'rad': rad}
    if fill: e['fill'] = {'c': fill}
    if ln: e['ln'] = {'c': ln, 'w': lw, 'd': None}
    if hid: e['hid'] = 1
    return e

def IMG(rel, x, y, w, h, valign='ctr', hid=False, n='Hình'):
    return img_el(nid('i'), n, rel, KEY, x, y, w, h, valign=valign, hid=hid)

def LINE(x, y, w, c=LGOLD, n='Kẻ'):
    return {'id': nid('l'), 'n': n, 'x': x, 'y': y, 'w': w, 'h': 0.0, 'g': 'line', 'ln': {'c': c, 'w': 0.1851851851851852, 'd': None}}

def show(*ids): return [{'id': i, 'a': 'show'} for i in ids]

def sent(s, x, y, w, zh, sz=36, c=INK, hl=(), hlc=GOLD, pysz=None, hid=False, py_color=INK, prefix='', anchor='ctr', h=None, nm='Câu'):
    """Câu chữ Hán một dòng + pinyin trên từng từ. hl: các từ tô màu. Trả về (e, [id pinyin])."""
    runs = []
    if prefix: runs.append(run(prefix, sz, c, 'Calibri'))
    rest = zh
    pat = '(' + '|'.join(map(re.escape, sorted(hl, key=len, reverse=True))) + ')' if hl else None
    for part in (re.split(pat, rest) if pat else [rest]):
        if not part: continue
        runs.append(run(part, sz, hlc if (hl and part in hl) else c, 'KaiTi'))
    e = T(x, y, w, h or Y(sz * 1.3), [runs], anchor=anchor, hid=hid, wrap=False, n=nm)
    s['els'].append(e)
    if NO_PY: return e, []  # HSK 2: ví dụ, bài luyện tập KHÔNG có phiên âm (cô chốt 15/12/2026)
    words = []
    for wd, p in py_words(zh):
        col = hlc if any(wd in k or k in wd for k in hl) and hl else py_color
        words.append((wd, p, col))
    psz = pysz or round(sz * 0.55, 1)
    chars = char_x(e); text = ''.join(c for c, *_ in chars); pos = 0; spans = []
    for wd, p, _ in words:
        i = text.index(wd, pos); pos = i + len(wd)
        spans.append((chars[i][1], chars[i + len(wd) - 1][1] + chars[i + len(wd) - 1][2], p))
    for k, (a, b, p) in enumerate(spans):
        room = (b - a) + 5
        if k + 1 < len(spans) and len(spans[k + 1][2]) <= 2: room += 3
        if tw(p, psz) > room: psz = max(13.0, psz * room / tw(p, psz))
    new = pinyin_over(s, e, words, sz=round(psz, 1), ids_prefix=nid('p') + '_', hid=hid)
    for _ in range(30):  # giãn các ô pinyin chạm nhau (Zhōngguó péngyou…)
        moved = False
        for a, b in zip(new, new[1:]):
            wa = tw(a['tx']['p'][0]['runs'][0]['t'], psz) / 9.6; wb = tw(b['tx']['p'][0]['runs'][0]['t'], psz) / 9.6
            over = (a['x'] + a['w'] / 2 + wa / 2) - (b['x'] + b['w'] / 2 - wb / 2) + 0.6
            if over > 0.05: a['x'] -= over / 2; b['x'] += over / 2; moved = True
        if not moved: break
    return e, [x['id'] for x in new]

def fit_sz(text, sz, maxw_pct, minsz=18):
    w = tw(text, sz)
    if w <= maxw_pct * 9.6: return sz
    return max(minsz, round(sz * maxw_pct * 9.6 / w, 1))

# ================= khung slide (đầu trang + chân trang theo Bài 2) =================
TABNAME = {'sc': '生 词', 'yf': '语 法', 'kw': '课 文'}
def base(title, tab='sc', tabs=True):
    t = T2(18)
    keep = []
    for e in t['els']:
        if e['n'] in ('Header mascot', 'Header title', 'Header underline') or e.get('img', '').endswith('aa43a37f0b.webp') \
           or (e.get('tx') and re.fullmatch(r'Bài 2 · \d+', text_of(e))):
            keep.append(e)
        elif tabs and (e['n'] in ('Header tab', 'Connector 10') or text_of(e) in TABNAME.values()):
            keep.append(e)
    s = {'els': keep, 'steps': []}
    set_title(s, title)
    if tabs: set_tab(s, tab)
    for e in s['els']:
        if e.get('img', '').endswith('aa43a37f0b.webp'): e['img'] = M + 'logo.webp'
    return s

def set_title(s, title):
    for e in s['els']:
        if e['n'] == 'Header title': set_text(e, title)
        if e['n'] == 'Header underline': e['w'] = min(54.0, max(12.0, X(tw(title, 29)) * 0.72))

def set_tab(s, tab):
    tabs = sorted([e for e in s['els'] if e['n'] == 'Header tab'], key=lambda e: e['x'])
    for e, k in zip(tabs, ('sc', 'yf', 'kw')): e['fill'] = {'c': LGOLD if k == tab else '#ffffff'}

def pill(x, y, label, w=None, sz=20.0):
    w = w or X(tw(label, sz) + 34)
    return [BOX(x, y, w, 7.3, LGOLD, None, 0.5, n='Nhãn'), T(x, y, w, 7.3, label, sz, BROWN2, 'KaiTi' if re.search(r'[一-鿿]', label) else 'Calibri', 'ctr', n='Nhãn chữ')], w

def instr(s, label, text, y=18.0):
    ps, w = pill(4.5, y, label)
    s['els'] += ps
    s['els'].append(T(4.5 + w + 1.6, y, 94 - w - 4.5, 7.3, text, 24.5, INK, 'Calibri', n='Hướng dẫn'))




# ================= HSK 2 · Bài 6: pinyin theo từ điển nhỏ (không jieba) =================
LEX = {
 '小雪': 'Xiǎoxuě', '刘明': 'Liú Míng', '王一雪': 'Wáng Yīxuě', '刘小雪': 'Liú Xiǎoxuě', '刘小明': 'Liú Xiǎomíng', '明明': 'Míngming',
 '生日': 'shēngrì', '快乐': 'kuàilè', '忘': 'wàng', '画': 'huà', '画画': 'huà huà', '画笔': 'huàbǐ', '蛋糕': 'dàngāo', '打开': 'dǎkāi',
 '长': 'cháng', '长长的': 'chángcháng de', '鱼': 'yú', '肉': 'ròu', '过': 'guò', '地': 'de', '床': 'chuáng', '舒服': 'shūfu',
 '舒舒服服': 'shūshūfūfū', '高高兴兴': 'gāogāoxìngxìng', '漂漂亮亮': 'piàopiàoliàngliàng', '一雪': 'Yīxuě', '小明': 'Xiǎomíng', '条': 'tiáo', '一条': 'yì tiáo', '裤子': 'kùzi', '不能': 'bù néng', '让人': 'ràng rén', '真让人': 'zhēn ràng rén', '休息的时候': 'xiūxi de shíhou', '的时候': 'de shíhou', '回家了': 'huí jiā le', '打开了': 'dǎkāile', '妈妈送的': 'māma sòng de', '这个': 'zhège', '时间长': 'shíjiān cháng', '不快乐': 'bú kuàilè', '大大的': 'dàdà de', '小小的': 'xiǎoxiǎo de',
 '早早': 'zǎozǎo', '好好': 'hǎohǎo', '快快': 'kuàikuài', '什么的': 'shénmede', '什么': 'shénme', '明天': 'míngtiān', '今天': 'jīntiān',
 '就是': 'jiù shì', '女儿': "nǚ'ér", '的': 'de', '了': 'le', '不': 'bù', '说': 'shuō', '还': 'hái', '真': 'zhēn', '我们': 'wǒmen',
 '给': 'gěi', '她': 'tā', '他': 'tā', '准备': 'zhǔnbèi', '个': 'gè', '一个': 'yí gè', '礼物': 'lǐwù', '呢': 'ne', '喜欢': 'xǐhuan',
 '觉得': 'juéde', '怎么样': 'zěnmeyàng', '就': 'jiù', '送': 'sòng', '吧': 'ba', '那': 'nà', '上午': 'shàngwǔ', '去': 'qù', '买': 'mǎi',
 '好的': 'hǎo de', '再': 'zài', '姐姐': 'jiějie', '这是': 'zhè shì', '爸爸': 'bàba', '妈妈': 'māma', '你': 'nǐ', '我': 'wǒ',
 '看看': 'kànkan', '喜欢不喜欢': 'xǐhuan bu xǐhuan', '很': 'hěn', '想': 'xiǎng', '点儿': 'diǎnr', '家': 'jiā', '有': 'yǒu',
 '弟弟': 'dìdi', '还有': 'hái yǒu', '黑色': 'hēisè', '白色': 'báisè', '狗': 'gǒu', '猫': 'māo', '要': 'yào', '穿': 'chuān',
 '衣服': 'yīfu', '好吃的': 'hǎochī de', '好吃': 'hǎochī', '面条儿': 'miàntiáor', '面条': 'miàntiáo', '啊': 'a', '都是': 'dōu shì', '吃': 'chī',
 '谢谢': 'xièxie', '快': 'kuài', '叫': 'jiào', '过来': 'guòlai', '吃饭': 'chī fàn', '吃完': 'chīwán', '饭': 'fàn', '出去': 'chūqu',
 '玩': 'wán', '玩儿': 'wánr', '好': 'hǎo', '是的': 'shì de', '买了': 'mǎile', '做了': 'zuòle', '做': 'zuò', '晚饭': 'wǎnfàn', '一家人': 'yì jiā rén',
 '看了': 'kànle', '电影': 'diànyǐng', '回家': 'huí jiā', '后': 'hòu', '孩子们': 'háizimen', '孩子': 'háizi', '上床': 'shàng chuáng',
 '上学': 'shàngxué', '不上学': 'bú shàngxué', '睡': 'shuì', '一觉': 'yí jiào', '让': 'ràng', '晚': 'wǎn', '他们': 'tāmen',
 '起床': 'qǐchuáng', '这': 'zhè', '是': 'shì', '忙': 'máng', '累': 'lèi', '但': 'dàn', '一天': 'yì tiān', '大': 'dà', '小': 'xiǎo',
 '每天': 'měi tiān', '每年': 'měi nián', '都': 'dōu', '妹妹': 'mèimei', '帮': 'bāng', '请': 'qǐng', '件': 'jiàn', '太': 'tài',
 '很多': 'hěn duō', '朋友': 'péngyou', '块': 'kuài', '一块': 'yí kuài', '哥哥': 'gēge', '非常': 'fēicháng', '一起': 'yìqǐ',
 '和': 'hé', '高兴': 'gāoxìng', '睡觉': 'shuìjiào', '正在': 'zhèngzài', '上': 'shang', '床上': 'chuáng shang', '天气': 'tiānqì',
 '走走': 'zǒuzou', '张': 'zhāng', '桌子': 'zhuōzi', '电脑': 'diànnǎo', '杯子': 'bēizi', '书': 'shū', '拿来': 'nálai', '一些': 'yìxiē',
 '水': 'shuǐ', '面包': 'miànbāo', '苹果': 'píngguǒ', '只': 'zhī', '时候': 'shíhou', '什么时候': 'shénme shíhou', '休息': 'xiūxi',
 '别': 'bié', '出去了': 'chūqu le', '回': 'huí', '房间': 'fángjiān', '生病': 'shēngbìng', '拿到': 'nádào', '下班': 'xiàbān',
 '在家': 'zài jiā', '在': 'zài', '大家': 'dàjiā', '爷爷': 'yéye', '奶奶': 'nǎinai', '一会儿': 'yíhuìr', '下来': 'xiàlai',
 '上来': 'shànglai', '等': 'děng', '奶茶': 'nǎichá', '进来': 'jìnlai', '下面': 'xiàmian', '走': 'zǒu', '酒店': 'jiǔdiàn',
 '跟': 'gēn', '点': 'diǎn', '十二点': 'shí\'èr diǎn', '八点': 'bā diǎn', '睡觉吧': 'shuìjiào ba', '你们': 'nǐmen', '我的': 'wǒ de',
 '的生日': 'de shēngrì', '想吃': 'xiǎng chī', '多': 'duō', '东西': 'dōngxi', '笑': 'xiào', '笑了': 'xiào le', '学': 'xué',
 '时间': 'shíjiān', '跑步': 'pǎobù', '漂亮': 'piàoliang', '说话': 'shuōhuà', '中国人': 'Zhōngguó rén', '一般': 'yìbān',
 '要吃': 'yào chī', '长寿面': 'chángshòumiàn', '蜡烛': 'làzhú', '生日帽': 'shēngrìmào', '还要': 'hái yào', '真好': 'zhēn hǎo',
 '能': 'néng', '一次': 'yí cì', '二十个': 'èrshí gè', '饺子': 'jiǎozi', '饭店': 'fàndiàn', '这家': 'zhè jiā', '这几天': 'zhè jǐ tiān',
 '早': 'zǎo', '高兴地': 'gāoxìng de', '红色': 'hóngsè', '老师': 'lǎoshī', '教室': 'jiàoshì', '来到': 'láidào', '到': 'dào',
 '很快': 'hěn kuài', '早饭': 'zǎofàn', '上班': 'shàngbān', '写': 'xiě', '日记': 'rìjì', '同学': 'tóngxué', '同学们': 'tóngxuémen',
 '学生': 'xuésheng', '为什么': 'wèi shénme', '谁': 'shéi', '哪儿': 'nǎr', '一张': 'yì zhāng', '吗': 'ma', '没': 'méi',
 '一': 'yī', '两': 'liǎng', '三': 'sān', '四': 'sì', '岁': 'suì', '几岁': 'jǐ suì', '想要': 'xiǎng yào', '生日礼物': 'shēngrì lǐwù',
 '别忘了': 'bié wàng le', '因为': 'yīnwèi', '很快乐': 'hěn kuàilè', '朋友们': 'péngyoumen', '学会': 'xuéhuì',
 '寓意': 'yùyì', '长寿': 'chángshòu', '不对': 'bú duì', '爱': 'ài', '爱吃': 'ài chī', '忘了': 'wàng le', '不忘': 'bú wàng', '我家': 'wǒ jiā', '起': 'qǐ', '新': 'xīn', '咖啡': 'kāfēi',
}


def py_words(zh, cap=True):
    from pypinyin import pinyin, Style
    out, i, first = [], 0, True
    while i < len(zh):
        c = zh[i]
        if not ('一' <= c <= '鿿'):
            if c in '。！？': first = True
            i += 1; continue
        for L in (6, 5, 4, 3, 2, 1):
            w = zh[i:i + L]
            if w in LEX or L == 1:
                p = LEX.get(w) or pinyin(w, style=Style.TONE)[0][0]
                if w not in LEX: MISS.add(w)
                break
        if first and cap: p = p[0].upper() + p[1:]
        out.append((w, p)); i += len(w); first = False
    return out
MISS = set()

REVIEW_TITLE = 'Ôn tập · 复习 Bài 5'
NO_PY = True  # cô chốt 15/12/2026: HSK 2 bỏ hết phiên âm ở ví dụ và bài luyện tập (bài khóa, thẻ từ, 生词表 vẫn có)

# (pinyin, từ loại, nghĩa, âm, [bộ thủ], [cụm từ], [ví dụ], hình) — thứ tự giảng = thứ tự PPT = thứ tự sách
# ví dụ, cụm từ chỉ dùng từ đã học (HSK 1, HSK 2 Bài 1–5) + từ đứng TRƯỚC nó trong bài
V = {
 '生日': ('shēngrì', 'dt.', 'sinh nhật', 'shengri', [('生', 'Bộ sinh: sinh ra'), ('日', 'Bộ nhật: mặt trời, ngày')], ['我的生日', '生日礼物'],
         ['爸爸给小雪买了个生日礼物。', '今天是我的生日。'], 'h-shengri.webp'),
 '忘': ('wàng', 'đgt.', 'quên', 'wang', [('亡', 'vong: mất đi (phần trên)'), ('心', 'Bộ tâm: lòng, tim')], ['别忘了', '忘了'],
       ['小明的生日是什么时候？我忘了。', '妈妈每年都不忘给我买生日礼物。'], 'h-wang.webp'),
 '画': ('huà', 'đgt./dt.', 'vẽ; tranh', 'hua', [('田', 'Bộ điền: ruộng'), ('凵', 'Bộ khảm: há miệng')], ['画画'],
       ['我喜欢画画。', '你画的是什么？'], 'h-hua.webp'),
 '画笔': ('huàbǐ', 'dt.', 'bút màu, bút vẽ', 'huabi', [('田', 'Bộ điền (画)'), ('⺮', 'Bộ trúc: tre (笔)')], ['我的画笔'],
         ['我有很多画笔。', '谢谢你送我画笔。'], 'h-huabi.webp'),
 '蛋糕': ('dàngāo', 'dt.', 'bánh kem', 'dangao', [('虫', 'Bộ trùng: sâu bọ (蛋)'), ('米', 'Bộ mễ: gạo (糕)')], ['一块蛋糕', '生日蛋糕'],
         ['朋友给我买了一块蛋糕。', '我喜欢吃蛋糕。'], 'h-dangao.webp'),
 '快乐': ('kuàilè', 'tt.', 'vui vẻ', 'kuaile', [('忄', 'Bộ tâm đứng: lòng (快)'), ('丿', 'Bộ phiệt: nét phẩy (乐)')], ['很快乐', '不快乐'],
         ['他每天都很快乐。', '妹妹是一个快乐的孩子。'], 'h-kuaile.webp'),
 '打开': ('dǎkāi', 'đgt.', 'mở ra, bóc ra', 'dakai', [('扌', 'Bộ thủ: tay (打)'), ('廾', 'Bộ củng: chắp tay (开)')], ['打开礼物', '打开看看'],
         ['打开看看，你喜欢这个礼物吗？', '我打开了妈妈送的礼物。'], 'h-dakai.webp'),
 '长': ('cháng', 'tt.', 'dài', 'chang', [('长', 'Bộ trường: dài'), ('丿', 'Bộ phiệt: nét phẩy')], ['很长', '时间长'],
       ['这条裤子太长了，他不能穿。', '妹妹的裤子很长。'], 'h-chang.webp'),
 '鱼': ('yú', 'dt.', 'cá', 'yu', [('鱼', 'Bộ ngư: cá'), ('田', 'Bộ điền (phần giữa)')], ['一条鱼'],
       ['这条鱼真好看。', '哥哥非常喜欢吃鱼。'], 'h-yu.webp'),
 '肉': ('ròu', 'dt.', 'thịt', 'rou', [('冂', 'Bộ quynh: vùng biên'), ('人', 'Bộ nhân: người')], ['吃肉'],
       ['我喜欢吃肉。', '今天妈妈买了很多肉。'], 'h-rou.webp'),
 '过': ('guò', 'đgt.', 'trải qua, đón (sinh nhật)', 'guo', [('辶', 'Bộ sước: đi lại'), ('寸', 'Bộ thốn: tấc')], ['过生日'],
       ['我很喜欢过生日。', '爸爸、妈妈和弟弟一起和我过生日。'], 'nhom-bia.webp'),
 '地': ('de', 'trợ từ', 'trợ từ kết cấu', 'de', [('土', 'Bộ thổ: đất'), ('也', 'dã (phần phải)')], ['高兴地'],
       ['孩子们高兴地说：“谢谢！”', '他高高兴兴地回家了。'], 'nv-yaoyao.webp'),
 '床': ('chuáng', 'dt.', 'giường', 'chuang', [('广', 'Bộ nghiễm: mái nhà'), ('木', 'Bộ mộc: cây, gỗ')], ['上床', '起床'],
       ['我家的床很大。', '妈妈在床上睡觉。'], 'h-chuang.webp'),
 '舒服': ('shūfu', 'tt.', 'thoải mái, dễ chịu', 'shufu', [('舌', 'Bộ thiệt: lưỡi (舒)'), ('月', 'Bộ nguyệt (服)')], ['舒舒服服', '很舒服'],
         ['我太累了，想舒舒服服睡一觉。', '今天天气很舒服，我们出去走走吧。'], 'h-shufu.webp'),
}
PROPER = []
TM1 = ['生日', '忘', '画', '画笔', '蛋糕']; TM2 = ['快乐', '打开']; TM3 = ['长', '鱼', '肉', '过', '地']; TM4 = ['床', '舒服']
ALLW = TM1 + TM2 + TM3 + TM4

def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=[x.replace('、', ', ') for x in z(py)], vi=z(vi), a=M + a + '.mp3')
K1 = [L('王一雪', '明天就是女儿的生日了。', "Míngtiān jiù shì nǚ'ér de shēngrì le.", 'Ngày mai là sinh nhật con gái rồi.', 'k1-1'),
      L('刘明', ['你不说，我还真忘了。', '我们给她准备个什么礼物呢？'], ['Nǐ bù shuō, wǒ hái zhēn wàng le.', 'Wǒmen gěi tā zhǔnbèi gè shénme lǐwù ne?'],
        ['Em không nhắc thì anh quên mất rồi.', 'Chúng ta chuẩn bị quà gì cho con nhỉ?'], 'k1-2'),
      L('王一雪', ['她喜欢画画，', '你觉得画笔怎么样？'], ['Tā xǐhuan huà huà,', 'nǐ juéde huàbǐ zěnmeyàng?'],
        ['Con thích vẽ tranh,', 'anh thấy tặng bút vẽ thế nào?'], 'k1-3'),
      L('刘明', '就送画笔吧！', 'Jiù sòng huàbǐ ba!', 'Thế thì tặng bút vẽ nhé!', 'k1-4'),
      L('王一雪', '那我明天上午就去买。', 'Nà wǒ míngtiān shàngwǔ jiù qù mǎi.', 'Vậy sáng mai em sẽ đi mua.', 'k1-5'),
      L('刘明', ['好的！我再给她买个', '大大的生日蛋糕。'], ['Hǎo de! Wǒ zài gěi tā mǎi gè', 'dàdà de shēngrì dàngāo.'],
        ['Được! Anh sẽ mua thêm cho con', 'một chiếc bánh sinh nhật thật to.'], 'k1-6')]
K2 = [L('刘明', '小雪，生日快乐！', 'Xiǎoxuě, shēngrì kuàilè!', 'Chúc mừng sinh nhật Tiểu Tuyết!', 'k2-1'),
      L('刘小明', '姐姐，生日快乐！', 'Jiějie, shēngrì kuàilè!', 'Chúc mừng sinh nhật chị!', 'k2-2'),
      L('王一雪', ['小雪，这是爸爸、妈妈', '送你的礼物。'], ['Xiǎoxuě, zhè shì bàba、māma', 'sòng nǐ de lǐwù.'], ['Tiểu Tuyết, đây là quà', 'bố mẹ tặng con.'], 'k2-3'),
      L('刘明', '你打开看看喜欢不喜欢。', 'Nǐ dǎkāi kànkan xǐhuan bu xǐhuan.', 'Con mở ra xem có thích không.', 'k2-4'),
      L('刘小雪', '画笔！我很喜欢！', 'Huàbǐ! Wǒ hěn xǐhuan!', 'Bút vẽ ạ! Con rất thích!', 'k2-5'),
      L('王一雪', '那你想画点儿什么？', 'Nà nǐ xiǎng huà diǎnr shénme?', 'Thế con muốn vẽ gì nào?', 'k2-6'),
      L('刘小雪', ['画我们的家！有爸爸、妈妈、弟弟，', '还有黑色的狗、白色的猫什么的。'], ['Huà wǒmen de jiā! Yǒu bàba、māma、dìdi,', 'hái yǒu hēisè de gǒu、báisè de māo shénmede.'],
        ['Vẽ nhà mình ạ! Có bố, mẹ, em trai,', 'còn có chó đen, mèo trắng nữa.'], 'k2-7'),
      L('刘小明', ['那我要画一个', '穿白色衣服的姐姐。'], ['Nà wǒ yào huà yí gè', 'chuān báisè yīfu de jiějie.'], ['Vậy em sẽ vẽ một chị gái', 'mặc quần áo màu trắng.'], 'k2-8')]
K3 = [L('刘明', ['小雪，看看今天', '有什么好吃的。'], ['Xiǎoxuě, kànkan jīntiān', 'yǒu shénme hǎochī de.'], ['Tiểu Tuyết, xem hôm nay', 'có những món gì ngon nào.'], 'k3-1'),
      L('刘小雪', '长长的面条儿，大大的蛋糕。', 'Chángcháng de miàntiáor, dàdà de dàngāo.', 'Mì sợi dài dài, bánh kem to to.', 'k3-2'),
      L('刘明', ['你看，还有鱼啊肉啊什么的，', '都是你喜欢吃的。'], ['Nǐ kàn, hái yǒu yú a ròu a shénmede,', 'dōu shì nǐ xǐhuan chī de.'],
        ['Con xem, còn có cá, thịt nữa,', 'đều là món con thích ăn.'], 'k3-3'),
      L('刘小雪', '谢谢爸爸、妈妈！', 'Xièxie bàba、māma!', 'Con cảm ơn bố mẹ ạ!', 'k3-4'),
      L('王一雪', ['快去叫弟弟过来吃饭吧，', '吃完饭我们还要出去玩呢。'], ['Kuài qù jiào dìdi guòlai chī fàn ba,', 'chīwán fàn wǒmen hái yào chūqu wán ne.'],
        ['Mau gọi em trai ra ăn cơm đi,', 'ăn xong cả nhà còn đi chơi nữa.'], 'k3-5'),
      L('刘小雪', '过生日真好啊！', 'Guò shēngrì zhēn hǎo a!', 'Sinh nhật thật tuyệt!', 'k3-6'),
      L('王一雪', ['是的，过生日就要吃好吃的，', '还要高高兴兴地玩。'], ['Shì de, guò shēngrì jiù yào chī hǎochī de,', 'hái yào gāogāoxìngxìng de wán.'],
        ['Đúng vậy, sinh nhật thì phải ăn món ngon,', 'còn phải vui vẻ đi chơi nữa.'], 'k3-7')]
K4 = [L('王一雪', '今天是女儿的生日。', "Jīntiān shì nǚ'ér de shēngrì.", 'Hôm nay là sinh nhật con gái.', 'k4-1'),
      L('王一雪', ['我们买了蛋糕，做了面条儿，', '还做了鱼啊肉啊什么的。'], ['Wǒmen mǎile dàngāo, zuòle miàntiáor,', 'hái zuòle yú a ròu a shénmede.'],
        ['Chúng tôi mua bánh kem, nấu mì,', 'còn làm cả cá, thịt…'], 'k4-2'),
      L('王一雪', ['吃完晚饭，', '一家人去看了个电影。'], ['Chīwán wǎnfàn,', 'yì jiā rén qù kànle gè diànyǐng.'], ['Ăn tối xong,', 'cả nhà đi xem phim.'], 'k4-3'),
      L('王一雪', ['回家后，', '孩子们早早地就上床了。'], ['Huí jiā hòu,', 'háizimen zǎozǎo de jiù shàng chuáng le.'], ['Về nhà,', 'bọn trẻ lên giường từ sớm.'], 'k4-4'),
      L('王一雪', ['明天不上学，', '他们说要舒舒服服地睡一觉，', '让我们晚点儿叫他们起床。'],
        ['Míngtiān bú shàngxué,', 'tāmen shuō yào shūshūfūfū de shuì yí jiào,', 'ràng wǒmen wǎn diǎnr jiào tāmen qǐchuáng.'],
        ['Mai không đi học,', 'chúng nói muốn ngủ một giấc thật đã,', 'bảo bố mẹ gọi dậy muộn một chút.'], 'k4-5'),
      L('王一雪', ['这是很忙、很累，', '但很快乐的一天。'], ['Zhè shì hěn máng、hěn lèi,', 'dàn hěn kuàilè de yì tiān.'], ['Đây là một ngày rất bận, rất mệt,', 'nhưng rất vui.'], 'k4-6')]
BK1 = ('在家里', 'Ở nhà, Lưu Minh và Vương Nhất Tuyết đang trò chuyện.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在客厅', 'Ở phòng khách, cả nhà Lưu Minh đang trò chuyện.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('过生日', 'Cả nhà Lưu Minh tổ chức sinh nhật cho Lưu Tiểu Tuyết.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('写日记', 'Trong phòng, Vương Nhất Tuyết đang viết nhật ký.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= các loại slide =================
def gif_name(c): return M + f'bt-{ord(c):x}.gif'

def vocab_slide(h, title='Bài khóa 1 · 生词', extra=False):
    p, cl, mn, au, rads, phr, exs, img = V[h]
    s = T2(18); E = {e['id']: e for e in s['els']}
    set_title(s, title)
    n = len(h)
    hz_w = 18.3 if n <= 2 else 21.0
    hz_sz = 67.0 if n <= 2 else 50.0
    py_w = max(11.2, X(tw(p, 33.5)) + 4.0); cl_w = max(8.0, X(tw(cl, 24.5)) + 3.2)
    right = {1: 84.6, 2: 73.4, 3: 72.0}[n]
    x0 = 5.61
    mn_w = right - (x0 + hz_w + py_w + cl_w)
    E['15'].update(x=x0, w=hz_w); E['16'].update(x=x0, w=hz_w); set_text(E['16'], h); E['16']['tx']['p'][0]['runs'][0]['sz'] = hz_sz
    E['17'].update(x=x0 + hz_w, w=py_w); set_text(E['17'], p)
    E['18'].update(x=x0 + hz_w + py_w, w=cl_w); set_text(E['18'], cl)
    E['19'].update(x=x0 + hz_w + py_w + cl_w, w=mn_w); set_text(E['19'], mn)
    E['19']['tx']['p'][0]['runs'][0]['sz'] = fit_sz(mn, 40.5, mn_w - 2.5, 22)
    E['14'].update(w=hz_w + py_w); E['13'].update(w=hz_w + py_w + cl_w); E['12'].update(w=right - x0)
    # bút thuận
    remove(s, ['20', '21'])
    gifs = []
    if n == 1: pos = [(85.9, 17.9, 10.7, 19.0)]
    elif n == 2: pos = [(74.4, 17.9, 10.66, 18.96), (85.9, 17.9, 10.66, 18.96)]
    else: pos = [(73.4, 20.0, 7.9, 14.0), (81.6, 20.0, 7.9, 14.0), (89.8, 20.0, 7.9, 14.0)]
    for c, (x, y, w, hh) in zip(h, pos):
        gifs.append({'id': nid('g'), 'n': 'Bút thuận ' + c, 'x': x, 'y': y, 'w': w, 'h': hh, 'img': gif_name(c)})
    insert_after(s, '19', gifs)
    # hình
    big_ex = max([tw('1.  ' + x, 40.5) for x in exs] or [0]) > (72.6 - 29.9) * 9.6
    ex_x = 21.8 if big_ex else 29.9
    E['34'].update(fit_img(CB + M + img, 4.7, 44.5, (16.0 if big_ex else 24.5), 31.0)); E['34']['img'] = M + img; E['34']['n'] = 'Hình minh họa ' + h
    # ví dụ
    remove(s, [e['id'] for e in s['els'] if e['n'] == 'Pinyin'] + ['24', '25'])
    steps_ex = []
    for k, (zh, yy) in enumerate(zip(exs, (46.2, 63.5))):
        sz = fit_sz('1.  ' + zh, 40.5, 72.6 - ex_x, 26)
        e, pys = sent(s, ex_x, yy, 72.6 - ex_x, zh, sz=sz, hl=[h] if h in zh else [], prefix=f'{k + 1}.  ', hid=True, pysz=min(23, round(sz * 0.57, 1)), nm=f'Ví dụ {k + 1}')
        steps_ex += [show(e['id']), show(*pys)]
    # cụm từ
    E['35']['tx']['p'] = [{'runs': [run(t, 38.0 if len(t) <= 4 else 33.0, '#9a6b2f')], 'al': 'l'} for t in phr] or [{'runs': [run(' ', 20.0, INK)], 'al': 'l'}]
    # bộ thủ
    (r1, d1), (r2, d2) = rads
    set_text(E['28'], r1); set_text(E['30'], d1); set_text(E['31'], r2); set_text(E['33'], d2)
    E['28'].update(x=6.8); E['29'].update(x=13.0); E['30'].update(x=17.1, w=30.5); E['31'].update(x=48.6); E['32'].update(x=54.8); E['33'].update(x=58.9, w=38.0)
    for k in ('30', '33'):
        r0 = E[k]['tx']['p'][0]['runs'][0]; r0['f'] = 'Calibri'; r0['sz'] = fit_sz(text_of(E[k]), 27.0, E[k]['w'] - 1, 20)
    s['steps'] = [show('14', '17'), show('13', '18'), show('12', '19'), show('28', '29', '30', '31', '32', '33'), show('35')] + steps_ex
    if extra:
        lab = BOX(30.0, 13.6, 13.0, 5.0, CREAM, GOLD, 0.5, n='Nhãn từ thêm')
        s['els'] += [lab, T(30.0, 13.6, 13.0, 5.0, 'Từ mở rộng', 17, BROWN2, 'Calibri', 'ctr', b=True)]
    return s

def word_cards_n(title, words, all_audio):
    """Thẻ 'Từ mới' nhiều từ (11 từ: 6 + 5), theo slide 9 Bài 1."""
    TT = copy.deepcopy(B1[8]); by = {e['id']: e for e in TT['els']}
    s = {'els': [copy.deepcopy(by[i]) for i in ('2', '3', '4', '17', '18', '19', '20')], 'trg': {}}
    set_text(s['els'][1], title)
    per = 6; rows = [words[i:i + per] for i in range(0, len(words), per)]
    cwid, gapx = 14.6, 1.3
    szc = min(54, min((cwid * 9.6 - 26) / len(w) for w in words))
    ys = [24.1, 60.4] if len(rows) == 2 else [38.0]; ids = {'py': [], 'm': []}; k = 0
    for r, row in enumerate(rows):
        tot = len(row) * cwid + (len(row) - 1) * gapx; x0 = (100 - tot) / 2
        for j, h in enumerate(row):
            p, cl, mn, au = V[h][:4]
            k += 1; x = x0 + j * (cwid + gapx); y = ys[r]
            card = copy.deepcopy(by['21']); card.update(id=f't{k}', n='Thẻ ' + h, x=x, y=y, w=cwid)
            ch = copy.deepcopy(by['22']); ch.update(id=f'h{k}', n='Chữ ' + h, x=x, y=y + 5.4, w=cwid); set_text(ch, h); ch['tx']['p'][0]['runs'][0]['sz'] = round(szc, 1)
            py = copy.deepcopy(by['23']); py.update(id=f'p{k}', n='Pinyin ' + h, x=x, y=y + 18.9, w=cwid); set_text(py, p)
            hit = copy.deepcopy(by['24']); hit.update(id=f'b{k}', n='Bấm lật ' + h, x=x, y=y, w=cwid)
            mm = copy.deepcopy(by['25']); mm.update(id=f'm{k}', n='Nghĩa ' + h, x=x + 0.8, y=y + 24.2, w=cwid - 4.6); set_text(mm, mn)
            room = (cwid - 4.6) * 9.6 - 14
            if tw(mn, 18) > room: mm['tx']['p'][0]['runs'][0]['sz'] = round(max(11, room / tw(mn, 1)), 1)
            lo = copy.deepcopy(by['26']); lo.update(id=f'l{k}', n='Loa ' + h, x=x + cwid - 4.0, y=y + 26.0, audio=M + f'w-{au}.mp3')
            s['els'] += [card, ch, py, hit, mm, lo]
            s['trg'][hit['id']] = [{'id': mm['id'], 'a': 'show'}]
            s['trg'][mm['id']] = [{'id': mm['id'], 'a': 'hide'}]
            s['trg'][lo['id']] = [{'id': lo['id'], 'a': 'play'}]
            ids['py'].append(py['id']); ids['m'].append(mm['id'])
    for i in ('63', '64', '65', '66'): s['els'].append(copy.deepcopy(by[i]))
    s['trg']['63'] = [{'id': i, 'a': 'show'} for i in ids['py']] + [{'id': '64', 'a': 'show'}]
    s['trg']['64'] = [{'id': i, 'a': 'hide'} for i in ids['py']] + [{'id': '64', 'a': 'hide'}]
    s['trg']['65'] = [{'id': '66', 'a': 'show'}] + [{'id': i, 'a': 'hide'} for i in ids['m']]
    s['trg']['66'] = [{'id': i, 'a': 'show'} for i in ids['m']] + [{'id': '66', 'a': 'hide'}]
    nb = copy.deepcopy(by['67']); nb['audio'] = all_audio; s['els'].append(nb); s['trg']['67'] = [{'id': '67', 'a': 'play'}]
    return s

def noi_tu(title, pairs, order, tab='sc'):
    """Nối từ 5 cặp (khuôn slide 34 Bài 2). pairs: [(pinyin, chữ)], order: nghĩa xếp dưới theo thứ tự này."""
    s = T2(34)
    set_title(s, title); set_tab(s, tab)
    tops = sorted([e for e in s['els'] if e.get('tx') and len(e['tx']['p']) == 2 and e['y'] < 40], key=lambda e: e['x'])
    bots = sorted([e for e in s['els'] if e.get('tx') and 60 < e['y'] < 80 and e['n'].startswith('TextBox')], key=lambda e: e['x'])
    lines = [e for e in s['els'] if e.get('g') == 'line' and e['y'] > 40]
    for e, (py, hz) in zip(tops, pairs):
        e['tx']['p'][0]['runs'][0]['t'] = py; e['tx']['p'][1]['runs'][0]['t'] = hz
        e['tx']['p'][0]['runs'][0]['sz'] = 24.0 if len(py) > 10 else 28.0
    means = [order[k] for k in range(5)]
    for e, m in zip(bots, means):
        e['tx']['p'] = [{'runs': [run(m, 26.0 if len(m) < 14 else 21.0, INK, 'Calibri')], 'al': 'ctr'}]
    tpl = copy.deepcopy(lines[0]); remove(s, [l['id'] for l in lines])
    cx = [e['x'] + e['w'] / 2 for e in tops]; mx = [e['x'] + e['w'] / 2 for e in bots]
    s['steps'] = []
    for k in range(5):
        a = cx[k]; b = mx[order.index(V_MEAN[pairs[k][1]])]
        ln = copy.deepcopy(tpl); ln.update(id=f'ln{k}', x=min(a, b), w=max(abs(a - b), 0.0), y=46.5, h=21.5, hid=1); ln.pop('fh', None)
        if a > b: ln['fh'] = 1
        s['els'].append(ln); s['steps'].append(show(ln['id']))
    return s

V_MEAN = {}

def flash_slides(words, title, seed):
    """Thẻ lật ôn từ (khuôn slide 36 Bài 2, 3 thẻ/slide), trộn vị trí."""
    ws = words[:]; random.Random(seed).shuffle(ws)
    out = []
    groups = [ws[i:i + 3] for i in range(0, len(ws), 3)]
    if len(groups[-1]) == 1 and len(groups) > 1: groups[-2:] = [groups[-2][:2], groups[-2][2:] + groups[-1]]
    for g in groups:
        s = T2(36 if len(g) == 3 else 38)
        set_title(s, title)
        els = s['els']; cards = []
        for k, e in enumerate(els):
            if e['n'].startswith('圆角矩形 6') and e.get('tx'):
                back = [x for x in els[:k] if x['n'].startswith('文本框 20')][-1]
                cards.append((back, e))
        for (back, cov), h in zip(cards, g):
            p, cl, mn = V[h][:3]
            back['tx']['p'][0]['runs'][0]['t'] = p; back['tx']['p'][1]['runs'][0]['t'] = h
            back['tx']['p'][2]['runs'][0]['t'] = cl; back['tx']['p'][3]['runs'][0]['t'] = mn
            cov['tx']['p'][0]['runs'][0]['t'] = h
            if len(h) == 3: back['tx']['p'][1]['runs'][0]['sz'] = 40; cov['tx']['p'][0]['runs'][0]['sz'] = 48
        out.append(s)
    return out

def gram_list(title, intro, rows, tab='yf', note=None):
    """Ngữ pháp dạng dòng (khuôn slide 20 Bài 2): rows = [(câu, [từ tô màu], nghĩa tiếng Việt)]."""
    s = base(title, tab)
    s['els'].append(T(4.5, 16.2, 91.0, 8.5, [[run(intro, 24.0, BROWN2, 'KaiTi')]], n='Giải thích'))
    n = len(rows); top = 30.5; step = (88.0 - top) / n if not note else (80.0 - top) / n
    for k, (zh, hl, vi) in enumerate(rows):
        y = top + k * step
        sz = fit_sz(zh, 36.0, 60.0, 26)
        e, pys = sent(s, 7.4, y + 3.6, 60.0, zh, sz=sz, hl=hl, hlc=RED, hid=True, pysz=20.0)
        v = T(66.0, y + 3.6, 30.0, Y(sz * 1.3), vi, 19.0, BROWN, 'Calibri', 'r', hid=True, n='Nghĩa')
        s['els'].append(v)
        s['steps'] += [show(e['id'], v['id']), show(*pys)]
        if k < n - 1: s['els'].append(LINE(4.5, y + step - 0.6, 91.0))
    if note:
        b = BOX(4.5, 82.0, 91.0, 9.0, LGOLD, None, 0.3, hid=True, n='Ghi nhớ')
        t = T(6.0, 82.0, 88.0, 9.0, [[run(note, 23.0, BROWN2, 'KaiTi')]], al='ctr', hid=True)
        s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id']))
    return s

def boxes(title, intro, items, note, tab='yf', label=None):
    """Phân biệt / công thức: 2–3 khung, mỗi khung: chữ to, công thức, nghĩa, ví dụ (có pinyin)."""
    s = base(title, tab)
    if label: instr(s, label, intro)
    else: s['els'].append(T(4.5, 16.2, 91.0, 8.0, [[run(intro, 23.0, BROWN2, 'KaiTi')]], n='Giải thích'))
    n = len(items); gap = 2.2; W = (91.0 - gap * (n - 1)) / n; y0, H = 26.5, 52.0
    for k, it in enumerate(items):
        x = 4.5 + k * (W + gap)
        b = BOX(x, y0, W, H, '#ffffff', GOLD, 0.08, hid=True, n='Khung ' + it['h'])
        head = T(x, y0 + 1.5, W, 9.5, [[run(it['h'], 40.0, GOLD, 'KaiTi')]], al='ctr', hid=True)
        f = T(x + 1, y0 + 11.5, W - 2, 6.5, [[run(it['f'], fit_sz(it['f'], 24.0, W - 3, 17), BROWN2, 'KaiTi')]], al='ctr', hid=True)
        m = T(x + 1, y0 + 18.0, W - 2, 6.0, [[run(it['m'], fit_sz(it['m'], 21.0, W - 3, 15), INK, 'Calibri')]], al='ctr', hid=True)
        s['els'] += [b, head, f, m]
        ids = [b['id'], head['id'], f['id'], m['id']]
        yy = y0 + 30.0
        for zh in it['ex']:
            sz = fit_sz(zh, 28.0, W - 3, 20)
            e, pys = sent(s, x + 1.5, yy, W - 3, zh, sz=sz, hl=it.get('hl', [it['h']]), hlc=RED, hid=True, pysz=15.0)
            ids += [e['id']] + pys; yy += 10.0
        s['steps'].append(show(*ids))
    if note:
        b = BOX(4.5, 81.0, 91.0, 9.5, LGOLD, None, 0.3, hid=True, n='Ghi nhớ')
        t = T(6.0, 81.0, 88.0, 9.5, [[run(note, fit_sz(note, 24.0, 86, 17), BROWN2, 'KaiTi')]], al='ctr', hid=True)
        s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id']))
    return s

def right_wrong(title, intro, rows, note, tab='yf'):
    """Lưu ý ✗ / ✓ (slide 41–42 PPT cũ)."""
    s = base(title, tab)
    s['els'].append(T(4.5, 16.2, 91.0, 8.0, [[run(intro, 24.0, BROWN2, 'KaiTi')]]))
    y = 30.0
    for zh, ok, hl in rows:
        e, pys = sent(s, 14.0, y, 60.0, zh, sz=40.0, hl=hl, hlc=(JADE if ok else RED), pysz=21.0)
        mk = T(6.0, y - 1.0, 7.0, 9.5, '✓' if ok else '✗', 40.0, JADE if ok else RED, 'Calibri', 'ctr', hid=True, n='Đúng sai')
        s['els'].append(mk); s['steps'].append(show(mk['id'])); y += 16.0
    b = BOX(4.5, 80.0, 91.0, 9.5, LGOLD, None, 0.3, hid=True, n='Ghi nhớ')
    t = T(6.0, 80.0, 88.0, 9.5, [[run(note, 24.0, BROWN2, 'KaiTi')]], al='ctr', hid=True)
    s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id']))
    return s

def fill_slide(title, label, ins, opts, items, tab=None, grammar=False):
    """Điền từ: opts hiện trên đầu; items = [(trước, đáp án, sau)]; đáp án hiện ngay trong chỗ trống."""
    s = base(title, tab or 'sc', tabs=bool(tab))
    instr(s, label, ins)
    x = 6.8
    for k, o in enumerate(opts):
        lab = f'{"ABCDEFG"[k]}  {o}'; w = X(tw(lab, 27.0) + 26)
        s['els'] += [BOX(x, 27.6, w, 8.2, CREAM, GOLD, 0.5, n='Lựa chọn'), T(x, 27.6, w, 8.2, [[run(lab, 27.0, GOLD, 'KaiTi')]], al='ctr')]
        x += w + 1.8
    n = len(items); top = 39.5; step = min(10.8, (93.0 - top) / n); sz = 33.5 if n <= 5 else 30.0
    for k, (a, ans, b) in enumerate(items):
        y = top + k * step
        s['els'].append(T(6.8, y, 5.3, 9.0, f'{k + 1}.', sz, GOLD, 'Calibri', n='Số'))
        xa = 12.1; s['els'].append(T(xa, y, X(tw(a, sz)) + 0.4, 9.0, [[run(a, sz, INK, 'KaiTi')]], wrap=False)); xa += X(tw(a, sz)) + 0.4
        bw = max(X(tw(ans, sz)) + 3.0, 7.0)
        s['els'].append(LINE(xa, y + 7.7, bw, BROWN, 'Chỗ trống'))
        e = T(xa, y, bw, 9.0, [[run(ans, sz, RED, 'KaiTi')]], al='ctr', hid=True, wrap=False, n='Đáp án')
        s['els'].append(e); s['steps'].append(show(e['id'])); xa += bw
        if b: s['els'].append(T(xa, y, X(tw(b, sz)) + 1, 9.0, [[run(b, sz, INK, 'KaiTi')]], wrap=False))
    if grammar: corner_label(s)
    return s

def choice_slide(title, label, ins, items, grammar=False, opt_w=None, below=False):
    """Chọn đáp án: items = [(câu có ___, [lựa chọn], chỉ số đúng, điền vào chỗ trống | None)].
    Bấm: khoanh tròn lựa chọn đúng + đáp án hiện trong chỗ trống."""
    s = base(title, 'sc', tabs=False)
    instr(s, label, ins)
    n = len(items); top = 28.5; step = min(11.5 if not below else 21.0, (93.0 - top) / n); sz = 32.0 if n <= 5 else 29.0
    for k, (q, opts, ok, fill) in enumerate(items):
        fills = fill if isinstance(fill, list) else None
        y = top + k * step
        s['els'].append(T(5.0, y, 5.0, 9.0, f'{k + 1}.', sz, GOLD, 'Calibri', n='Số'))
        ids = []
        parts = q.split('___')
        xa = 10.0
        for j, part in enumerate(parts):
            if part:
                fsz = sz if re.search(r'[一-鿿]', part) else sz * 0.8
                s['els'].append(T(xa, y, X(tw(part, fsz)) + 0.3, 9.0, [[run(part, fsz, INK, 'KaiTi')]], wrap=False)); xa += X(tw(part, fsz)) + 0.3
            if j < len(parts) - 1:
                ans = fills[j] if fills else (fill if fill is not None else opts[ok])
                bw = max(X(tw(ans, sz)) + 2.5, 6.5)
                s['els'].append(LINE(xa, y + 7.7, bw, BROWN, 'Chỗ trống'))
                e = T(xa, y, bw, 9.0, [[run(ans, sz, RED, 'KaiTi')]], al='ctr', hid=True, wrap=False, n='Đáp án'); s['els'].append(e); ids.append(e['id'])
                xa += bw
        ow = opt_w or max(X(tw(o, 26.0) + 30) for o in opts)
        ox = 95.5 - len(opts) * (ow + 1.5)
        if below: ox = 10.0; y = y + 9.5
        for j, o in enumerate(opts):
            xo = ox + j * (ow + 1.5 if not below else ow + 4.0)
            s['els'] += [BOX(xo, y + 0.6, ow, 7.8, CREAM, GOLD, 0.5, n='Lựa chọn'), T(xo, y + 0.6, ow, 7.8, [[run(o, 26.0, INK, 'KaiTi')]], al='ctr', wrap=False)]
            if j == ok:
                c = {'id': nid('c'), 'n': 'Khoanh đáp án', 'x': xo - 0.8, 'y': y - 0.6, 'w': ow + 1.6, 'h': 10.2, 'g': 'ellipse', 'ln': {'c': RED, 'w': 0.4, 'd': None}, 'hid': 1}
                s['els'].append(c); ids.append(c['id'])
        s['steps'].append(show(*ids))
    if grammar: corner_label(s)
    return s

def order_slide(title, items, grammar=True):
    """Sắp xếp thành câu: items = [([các mảnh], câu đúng, nghĩa)]."""
    s = base(title, 'sc', tabs=False)
    instr(s, '连词成句', 'Sắp xếp thành câu: đoán trước, rồi bấm để kiểm tra.')
    n = len(items); top = 28.0; step = (92.0 - top) / n
    for k, (parts, ans, vi) in enumerate(items):
        y = top + k * step
        s['els'].append(T(4.5, y, 4.5, 8.0, f'{k + 1}.', 30.0, GOLD, 'Calibri', n='Số'))
        x = 9.5
        for p in parts:
            w = X(tw(p, 28.0) + 26)
            s['els'] += [BOX(x, y + 0.3, w, 7.6, CREAM, GOLD, 0.3, n='Mảnh'), T(x, y + 0.3, w, 7.6, [[run(p, 28.0, INK, 'KaiTi')]], al='ctr', wrap=False)]
            x += w + 1.2
        a = T(x + 2.0, y, 95.0 - x - 2.0, 8.0, [[run('→ ' + ans, fit_sz('→ ' + ans, 30.0, 95.0 - x - 2.5, 20), RED, 'KaiTi')]], hid=True, wrap=False, n='Đáp án')
        v = T(9.5, y + 8.1, 80.0, 4.6, vi, 17.0, BROWN, 'Calibri', hid=True, n='Nghĩa')
        s['els'] += [a, v]; s['steps'].append(show(a['id'], v['id']))
    if grammar: corner_label(s)
    return s

def rewrite_slide(title, items):
    s = base(title, 'sc', tabs=False)
    instr(s, '改写句子', 'Viết lại câu với “多……啊”: bấm để xem đáp án.')
    n = len(items); top = 29.0; step = (92.0 - top) / n
    for k, (a, b) in enumerate(items):
        y = top + k * step
        s['els'].append(T(5.0, y, 5.0, 8.5, f'{k + 1}.', 31.0, GOLD, 'Calibri'))
        s['els'].append(T(10.0, y, 38.0, 8.5, [[run(a, 31.0, INK, 'KaiTi')]], wrap=False))
        s['els'].append(T(47.5, y, 5.0, 8.5, '→', 30.0, GOLD, 'Calibri', 'ctr'))
        bl = BOX(53.0, y + 0.3, 42.5, 8.0, CREAM, GOLD, 0.3, n='Ô đáp án')
        e = T(54.0, y + 0.3, 41.0, 8.0, [[run(b, 31.0, RED, 'KaiTi')]], hid=True, wrap=False, n='Đáp án')
        s['els'] += [bl, e]; s['steps'].append(show(e['id']))
    corner_label(s)
    return s

def match_slide(title, left, right, pairs, sents, grammar=True):
    """替换练习: nối động từ với tân ngữ rồi đọc câu 他正在 + V + O + 呢."""
    s = base(title, 'sc', tabs=False)
    instr(s, '替换练习', 'Nối để tạo câu: 他正在 + V + O + 呢 (bấm để nối từng cặp).')
    yl = [28.0 + k * 10.5 for k in range(len(left))]
    for k, (a, b) in enumerate(zip(left, right)):
        s['els'] += [BOX(8.0, yl[k], 15.0, 8.0, CREAM, GOLD, 0.3, n='Động từ'), T(8.0, yl[k], 15.0, 8.0, [[run(a, 30.0, INK, 'KaiTi')]], al='ctr')]
        s['els'] += [BOX(42.0, yl[k], 15.0, 8.0, '#ffffff', GOLD, 0.3, n='Tân ngữ'), T(42.0, yl[k], 15.0, 8.0, [[run(b, 30.0, INK, 'KaiTi')]], al='ctr')]
    for k, (i, j) in enumerate(pairs):
        a = (23.0, yl[i] + 4.0); b = (42.0, yl[j] + 4.0)
        ln = {'id': nid('ln'), 'n': 'Đường nối', 'x': 23.0, 'y': min(a[1], b[1]), 'w': 19.0, 'h': max(abs(a[1] - b[1]), 0.01), 'g': 'line',
              'ln': {'c': RED, 'w': 0.3, 'd': None}, 'hid': 1}
        if b[1] < a[1]: ln['fv'] = 1
        e, pys = sent(s, 60.5, yl[k] + 1.0, 36.0, sents[k], sz=27.0, hl=[], hid=True, pysz=14.0)
        s['els'].append(ln); s['steps'].append(show(ln['id'], e['id'], *pys))
    if grammar: corner_label(s)
    return s

# ---------- ôn tập, khởi động ----------
def review_qa(q, a, chars):
    """Ôn tập hỏi đáp với nhân vật (khuôn slide 5 Bài 2)."""
    s = T2(5)
    set_title(s, REVIEW_TITLE)
    for e in s['els']:
        if text_of(e) == '你好': e.update(x=40.0, w=56.0, y=26.0, h=10.0); e['tx']['p'][0]['runs'][0]['t'] = q; e['tx']['p'][0]['runs'][0]['sz'] = 36.0; e['tx']['wrap'] = False
        elif text_of(e) == '......': e.update(x=8.0, w=40.0, y=40.0, h=9.0); e['tx']['p'][0]['runs'][0].update(t=a, f='KaiTi', sz=34.0); e['tx']['wrap'] = False
        elif e.get('img', '').endswith('nv-hong.webp'): swap_img(e, M + f'nv-{chars[0]}.webp', 'b')
        elif e.get('img', '').endswith('nv-yaoyao.webp'): swap_img(e, M + f'nv-{chars[1]}.webp', 'b')
        if e['n'] == 'Header mascot': e['img'] = M + 'header.webp'
        if e.get('img', '').endswith('aa43a37f0b.webp'): e['img'] = M + 'logo.webp'
    return s

def poem_slide(title, zh, py, vi, au_note):
    s = base(title, 'kw', tabs=False)
    s['els'].append(BOX(4.5, 16.5, 91.0, 75.0, CREAM, GOLD, 0.05, n='Khung thơ'))
    s['els'].append(T(6.0, 18.0, 88.0, 7.0, [[run(au_note, 24.0, BROWN2, 'KaiTi')]], al='ctr'))
    ids_py, ids_vi = [], []
    for k, (a, b, c) in enumerate(zip(zh, py, vi)):
        y = 31.0 + k * 15.0
        e = T(6.0, y, 44.0, 8.0, [[run(a, 36.0, INK, 'KaiTi')]], al='ctr', wrap=False, n='Câu thơ')
        p = T(6.0, y - 4.6, 44.0, 4.6, [[run(b, 19.0, BROWN, 'Calibri')]], al='ctr', hid=True, wrap=False, n='Pinyin thơ')
        v = T(52.0, y - 2.0, 42.0, 10.0, [[run(c, 21.0, BROWN2, 'Calibri', i=1)]], al='l', hid=True, n='Dịch thơ')
        s['els'] += [p, e, v]; ids_py.append(p['id']); ids_vi.append(v['id'])
    s['els'].append(LINE(51.0, 30.0, 0.0, LGOLD))
    s['steps'] = [show(*ids_py), show(*ids_vi)]
    return s

def guess(items, imgs):
    s = guess_slide(B1, items, imgs)
    for e in s['els']:
        if e['n'] == 'Header mascot': e['img'] = M + 'header.webp'
    return s

# ---------- bài khóa ----------
def bk(title, BK, K, cuts):
    """bài khóa dài: tách nhiều slide (cuts = chỉ số câu bắt đầu mỗi phần), slide nào cũng có Nghe cả bài"""
    b = [0] + list(cuts) + [len(K)]; n = len(b) - 1
    return [dialogue(B1, KEY, f'{title} ({i + 1}/{n})' if n > 1 else title, *BK, K[b[i]:b[i + 1]], max_unit=27.0) for i in range(n)]

def luyen_noi(title, l1, l2, zh):
    s = copy.deepcopy(B1[37]); E = {e['id']: e for e in s['els']}
    set_text(E['21'], title)
    remove(s, [e['id'] for e in s['els'] if e['n'] == 'Pinyin'])
    E['23'].update(y=37.0); set_text(E['23'], l1)
    n2 = copy.deepcopy(E['23']); n2.update(id='23b', n='Hướng dẫn 2', y=52.0); n2['tx']['p'][0]['runs'][0]['f'] = 'Calibri'; set_text(n2, l2)
    insert_after(s, '23', [n2])
    E['24'].update(y=75.0); set_text(E['24'], zh)
    s['steps'] = [show('23'), show('23b'), show('24')]
    new = [] if NO_PY else pinyin_over(s, E['24'], [(w, p, None) for w, p in py_words(zh.replace('……', ''))], sz=19.8, ids_prefix='lp', hid=True)
    s['steps'][2] += show(*[x['id'] for x in new])
    return s

def qa_slide(title, label, ins, qas, audio=None):
    """听后回答 / 课文问答: qas = [(câu hỏi, câu trả lời)] (tối đa 3)."""
    s = base(title, 'kw', tabs=False)
    instr(s, label, ins)
    y = 31.0; s['steps'] = []
    for k, (q, a) in enumerate(qas):
        sz = fit_sz(q, 33.5, 80, 26)
        e, pq = sent(s, 6.7, y, 85.0, q, sz=sz, c=GOLD, prefix=f'{k + 1}.  ', pysz=18.0)
        sa = fit_sz(a, 33.5, 80, 24)
        e2, pa = sent(s, 11.6, y + 12.6, 84.0, '→ ' + a, sz=sa, c=GOLD, hid=True, pysz=17.6, py_color=GOLD)
        s['steps'] += [show(*pq), show(e2['id'], *pa)]
        for i in pq:
            for x in s['els']:
                if x['id'] == i: x['hid'] = 1
        y += 27.5
    if audio:
        b = copy.deepcopy([e for e in B1[55]['els'] if e['n'] == 'Nghe bài khóa'][0]); b['id'] = 'ngbk'; b['audio'] = audio
        s['els'].append(b); s.setdefault('trg', {})['ngbk'] = [{'id': 'ngbk', 'a': 'play'}]
    return s

def den_luot(ins, lines, vd):
    """Đến lượt bạn (khuôn slide 44 Bài 2): lines = [(av, câu)]."""
    s = T2(44)
    for e in s['els']:
        if text_of(e).startswith('Hai bạn'): set_text(e, ins)
        if e['n'] == 'Header mascot': e['img'] = M + 'header.webp'
        if e.get('img', '').endswith('aa43a37f0b.webp'): e['img'] = M + 'logo.webp'
    avs = sorted([e for e in s['els'] if e.get('img', '').startswith('media/2/av-')], key=lambda e: e['y'])
    for e, (av, _) in zip(avs, lines): e['img'] = M + f'av-{av}.webp'
    remove(s, [e['id'] for e in s['els'] if e['n'] == 'Pinyin' or text_of(e) in ('你是哪国人？', '我是___人。') or text_of(e).startswith('VD')])
    bub = sorted([e for e in s['els'] if e['n'].startswith('Rounded Rectangle') and e['w'] > 50], key=lambda e: e['y'])
    for b, (_, zh) in zip(bub, lines):
        sz = min(36.0, (b['w'] * 9.6 - 40) / tw(zh, 1))
        sent(s, b['x'] + 2.0, b['y'] + b['h'] / 2 - Y(sz * 1.3) / 2 + 2.2, b['w'] - 3.0, zh, sz=round(sz, 1), pysz=round(min(19, sz * 0.52), 1))
    v = T(18.0, 82.0, 78.7, 8.0, [[run('VD: ' + vd, 24.5, JADE, 'KaiTi')]], hid=True, n='Ví dụ')
    s['els'].append(v); s['steps'] = [show(v['id'])]
    return s


def tap_viet(chars):
    s = T2(82)
    rowsE = sorted([e for e in s['els'] if e['n'].startswith('Shape') and e.get('fill', {}).get('c') == '#ffffff' and e['x'] < 10], key=lambda e: e['y'])
    remove(s, [e['id'] for e in s['els'] if e['n'] == 'Pinyin'])
    s['steps'] = []
    for box, (c, py, wd, zh) in zip(rowsE, chars):
        y = box['y']
        row = sorted([e for e in s['els'] if e.get('tx') and abs(e['y'] - y) < 0.5], key=lambda e: e['x'])
        set_text(box, c)
        row_t = [e for e in row if e is not box]
        set_text(row_t[0], py); set_text(row_t[1], wd)
        ex = [e for e in s['els'] if e.get('tx') and abs(e['y'] - (y + 7.1)) < 0.5][0]
        remove(s, [ex['id']])
        e, pys = sent(s, 44.3, y + 7.1, 51.7, zh, sz=fit_sz(zh, 36.0, 51, 26), hid=True, pysz=17.0)
        s['steps'] += [show(e['id']), show(*pys)]
    for e in s['els']:
        if e['n'] == 'Header mascot': e['img'] = M + 'header.webp'
        if e.get('img', '').endswith('aa43a37f0b.webp'): e['img'] = M + 'logo.webp'
    return s

def vocab_table(title, words, start):
    s = base(title, 'sc')
    n = len(words); half = (n + 1) // 2
    for col in range(2):
        part = words[col * half:(col + 1) * half]
        x0 = 8.0 + col * 44.0
        for k, h in enumerate(part):
            y = 18.0 + k * 6.6
            for (dx, w, t, f, sz, al) in ((0, 6.0, str(start + col * half + k), 'Calibri', 20.0, 'ctr'), (6.0, 14.0, h, 'KaiTi', 28.0, 'l'), (20.0, 18.0, V[h][0], 'Calibri', 20.0, 'l')):
                s['els'].append(BOX(x0 + dx, y, w, 6.6, '#ffffff' if k % 2 else CREAM, '#d9c08a', 0.0, n='Ô bảng', lw=0.1))
                s['els'].append(T(x0 + dx + 0.8, y, w - 1.0, 6.6, [[run(t, sz, INK, f)]], al=al, wrap=False))
    return s


# ---------- thêm: nút Hiện pinyin / Hiện nghĩa (cô chốt: luyện nói Bài 1–10 có pinyin + nghĩa bấm hiện) ----------
def add_reveal(s, py_ids, vi_ids, x_py=71.0, x_vi=84.6):
    for e in s['els']:
        if e['id'] in py_ids or e['id'] in vi_ids: e['hid'] = 1
    if s.get('steps'):
        s['steps'] = [[a for a in st if a['id'] not in py_ids] for st in s['steps']]
        s['steps'] = [st for st in s['steps'] if st]
    by = {e['id']: e for e in T2(15)['els']}
    t = s.setdefault('trg', {})
    for i in (('65', '64', '62', '63') if py_ids else ('62', '63')):
        b = copy.deepcopy(by[i]); b['x'] = x_py if i in ('64', '65') else x_vi; b['id'] = 'rv' + i; s['els'].append(b)
    t['rv64'] = show(*py_ids) + [{'id': 'rv64', 'a': 'hide'}]
    t['rv65'] = [{'id': i, 'a': 'hide'} for i in py_ids] + [{'id': 'rv64', 'a': 'show'}]
    t['rv63'] = show(*vi_ids) + [{'id': 'rv63', 'a': 'hide'}]
    t['rv62'] = [{'id': i, 'a': 'hide'} for i in vi_ids] + [{'id': 'rv63', 'a': 'show'}]


def vi_el(x, y, w, h, t, sz=19):
    e = T(x, y, w, h, [[run(t, sz, BROWN, 'Calibri', i=1)]], hid=True, n='Nghĩa'); return e


def speak_slide(title, label, ins, rows, side=None, box_title=None, y0=27.0, zsz=30, rh=11.6, steps=False):
    """Luyện nói: mỗi câu một dòng, pinyin trên chữ, nghĩa bên phải — pinyin + nghĩa ẩn, bấm nút hiện."""
    s = base(title, 'kw', tabs=False)
    instr(s, label, ins)
    P_, V_, st = [], [], []
    bw = 70.0 if side else 91.0
    rows_h = len(rows) * rh + (6.5 if box_title else 2.5)
    s['els'].append(BOX(4.5, y0, bw, rows_h, CREAM, '#e6d3a6', 0.06, n='Khung'))
    yy = y0 + 2.0
    if box_title: s['els'].append(T(6.5, yy, 40, 5.0, [[run(box_title, 19, BROWN2, 'Calibri', b=1)]])); yy += 4.5
    for zh, vi in rows:
        wz = X(tw(zh, zsz)) + 1
        e, pys = sent(s, 7.0, yy + rh - 8.4, wz, zh, sz=zsz, pysz=16.0, hid=steps)
        for x in s['els']:
            if x['id'] in pys: x['hid'] = 1
        vx = 7.0 + wz + 1.5
        v = vi_el(vx, yy + rh - 8.4, 4.5 + bw - vx - 1.5, Y(zsz * 1.3), vi)
        s['els'].append(v); P_ += pys; V_.append(v['id'])
        if steps: st.append(show(e['id']))
        yy += rh
    if side: s['els'].append(IMG(side, 76.5, y0 - 4, 20.0, rows_h + 8, valign='b', n='Nhân vật'))
    if st: s['steps'] = st
    add_reveal(s, P_, V_)
    return s


def pair_slide(title, kind, ins1, ins2, zh, vi):
    """Luyện nói theo cặp/nhóm (khung Bài 2) + pinyin/nghĩa bấm hiện."""
    s = luyen_noi(kind, ins1, ins2, zh)
    for e in s['els']:
        if e['id'] == '24': e.pop('hid', None)
    s['steps'] = [st for st in s['steps'] if not any(a['id'] == '24' for a in st)]
    pys = [e['id'] for e in s['els'] if e['n'] == 'Pinyin']
    v = vi_el(7.1, 83.3, 87.0, 6.0, vi); s['els'].append(v)
    add_reveal(s, pys, [v['id']])
    return s


def den_luot2(ins, lines, vd, vis, vdvi):
    """Đến lượt bạn + nghĩa bên phải bong bóng, pinyin/nghĩa bấm hiện."""
    s = den_luot(ins, lines, vd)
    pys = [e['id'] for e in s['els'] if e['n'] == 'Pinyin']
    bub = sorted([e for e in s['els'] if e['n'].startswith('Rounded Rectangle') and e['w'] > 50], key=lambda e: e['y'])
    V_ = []
    for b, t in zip(bub, vis):
        v = vi_el(b['x'] + b['w'] + 1.3, b['y'], 96.5 - b['x'] - b['w'] - 1.3, b['h'], t, 18); v['tx']['anchor'] = 'ctr'; s['els'].append(v); V_.append(v['id'])
    vv = vi_el(18.0, 89.0, 78.0, 4.8, vdvi, 17); s['els'].append(vv)
    s['steps'][0] += show(vv['id'])
    add_reveal(s, pys, V_)
    return s


def proper_slide(h):
    """Danh từ riêng: khung slide 中国 của Bài 2 (ô chữ, pinyin, 'dt. riêng', nghĩa, chữ chạy, hình, bộ thủ)."""
    p, cl, mn, au, rads, _, _, img = V[h]
    s = T2(14); E = {e['id']: e for e in s['els']}
    n = len(h)
    hz_w = 18.3 if n <= 2 else 27.0
    set_text(E['16'], h); E['16']['tx']['p'][0]['runs'][0]['sz'] = 67.0 if n <= 2 else 46.0
    py_w = max(14.0, X(tw(p, 33.3)) + 3.5)
    for k in ('15', '16'): E[k].update(w=hz_w)
    E['17'].update(x=5.61 + hz_w, w=py_w); set_text(E['17'], p)
    E['18'].update(x=5.61 + hz_w + py_w, w=10.8)
    right = 72.6 if n <= 2 else 64.0
    mw = right - (5.61 + hz_w + py_w + 10.8)
    E['19'].update(x=5.61 + hz_w + py_w + 10.8, w=mw); set_text(E['19'], mn); E['19']['tx']['p'][0]['runs'][0]['sz'] = fit_sz(mn, 33.0, mw - 2, 18)
    E['14'].update(w=hz_w + py_w); E['13'].update(w=hz_w + py_w + 10.8); E['12'].update(w=right - 5.61)
    remove(s, ['20', '21'])
    if n <= 2: pos = [(74.4, 17.9, 10.66, 18.96), (85.9, 17.9, 10.66, 18.96)][:n]
    else: pos = [(65.0 + k * 8.0, 20.0, 7.6, 13.5) for k in range(n)]
    insert_after(s, '19', [{'id': nid('g'), 'n': 'Bút thuận ' + c, 'x': x, 'y': y, 'w': w, 'h': hh, 'img': gif_name(c)} for c, (x, y, w, hh) in zip(h, pos)])
    E['34'].update(fit_img(CB + M + img, 31.742, 36.22, 36.319, 43.045)); E['34']['img'] = M + img; E['34']['n'] = 'Hình minh họa ' + h
    (r1, d1), (r2, d2) = rads
    set_text(E['28'], r1); set_text(E['30'], d1); set_text(E['31'], r2); set_text(E['33'], d2)
    return s




def pic_fill(title, label, ins, items):
    """Nhìn tranh hoàn thành câu (2×2): items = [(ảnh, trước, đáp án, sau)] — tranh hiện sẵn, bấm hiện đáp án trong chỗ trống."""
    s = base(title, 'sc', tabs=False)
    instr(s, label, ins)
    W, H, G = 44.5, 35.0, 2.0
    for k, (img, a, ans, b) in enumerate(items):
        r, c = divmod(k, 2); x = 4.5 + c * (W + G); y = 26.5 + r * (H + 1.8)
        s['els'].append(BOX(x, y, W, H, CREAM, '#e6d3a6', 0.06, n='Khung tranh'))
        s['els'].append(IMG(M + img, x + 1.0, y + 1.2, 17.0, H - 2.4, n='Tranh'))
        sz = 26.0; xa = x + 19.0; yy = y + H / 2 - 4.5
        line = a + ans + b
        while tw(line, sz) > (W - 20.5) * 9.6 * 2 and sz > 17: sz -= 1
        # chia 2 dòng nếu dài
        maxw = (W - 20.5) * 9.6
        parts = [(a, False), (ans, True), (b, False)]
        rows, cur, wcur = [[]], 0, 0.0
        for t, isans in parts:
            if isans:
                need = max(tw(t, sz) + 20, 70)
                if wcur + need > maxw: rows.append([]); wcur = 0
                rows[-1].append((t, True)); wcur += need
            else:
                for ch in t:
                    if wcur + tw(ch, sz) > maxw: rows.append([]); wcur = 0
                    if rows[-1] and not rows[-1][-1][1]: rows[-1][-1] = (rows[-1][-1][0] + ch, False)
                    else: rows[-1].append((ch, False))
                    wcur += tw(ch, sz)
        yy = y + H / 2 - len(rows) * 4.6
        for row in rows:
            xx = xa
            for t, isans in row:
                if isans:
                    bw = X(max(tw(t, sz) + 20, 70))
                    s['els'].append(LINE(xx, yy + 7.4, bw, BROWN, 'Chỗ trống'))
                    e = T(xx, yy, bw, 8.5, [[run(t, sz, RED, 'KaiTi')]], al='ctr', hid=True, wrap=False, n='Đáp án')
                    s['els'].append(e); s['steps'].append(show(e['id'])); xx += bw
                else:
                    s['els'].append(T(xx, yy, X(tw(t, sz)) + 0.4, 8.5, [[run(t, sz, INK, 'KaiTi')]], wrap=False)); xx += X(tw(t, sz)) + 0.4
            yy += 9.2
    return s


def ext_cards(title, items):
    s = base(title, 'sc'); n = len(items); W_, H_, G_ = 28.0, 62.0, 3.2
    for k, (h, p, m, f) in enumerate(items):
        x = (100 - n * W_ - (n - 1) * G_) / 2 + k * (W_ + G_); y = 20.0
        s['els'] += [BOX(x + 0.5, y + 0.9, W_, H_, LGOLD, None, 0.08, n='Bóng'), BOX(x, y, W_, H_, CREAM, '#e6d3a6', 0.08, n='Thẻ'),
                     IMG(M + f, x + 2, y + 2.5, W_ - 4, H_ * 0.52, n='Ảnh ' + h)]
        t = T(x, y + H_ * 0.58, W_, H_ * 0.4, [[run(h, 42.0, INK, 'KaiTi', b=1)], [run(p, 24.0, BROWN2, 'Calibri')], [run(m, 21.0, INK, 'Calibri')]], al='ctr', hid=True)
        s['els'].append(t); s['steps'].append(show(t['id']))
    return s



def compound_slide(title, ask, groups):
    """3 khung: hai từ đã học (trên) → từ ghép mới (dưới, chữ cam), bấm hiện từ mới."""
    s = base(title, 'sc', tabs=False)
    s['els'].append(T(5.0, 17.0, 90.0, 7.0, [[run(ask, 20.0, BROWN, 'Calibri')]], al='ctr', wrap=False, n='Câu hỏi'))
    W, G = 28.0, 3.0; x0 = (100 - 3 * W - 2 * G) / 2
    for k, (a, b, c) in enumerate(groups):
        x = x0 + k * (W + G)
        s['els'].append(BOX(x, 28.0, W, 54.0, CREAM, GOLD, 0.12, n='Khung'))
        for j, (h, p) in enumerate((a, b)):
            xx = x + 1.0 + j * (W - 2) / 2
            s['els'].append(T(xx, 31.0, (W - 2) / 2, 5.0, [[run(p, 17.0, BROWN2, 'Calibri')]], al='ctr', wrap=False))
            s['els'].append(T(xx, 36.0, (W - 2) / 2, 10.0, [[run(h, 36.0, INK, 'KaiTi')]], al='ctr', wrap=False))
        s['els'].append(T(x + 2, 48.5, W - 4, 4.0, [[run('↓', 24.0, GOLD, 'Calibri')]], al='ctr', wrap=False))
        e = T(x + 1, 55.0, W - 2, 25.0, [[run(c[1], 18.0, '#d9822b', 'Calibri')], [run(c[0], 44.0, '#d9822b', 'KaiTi', b=1)], [run(c[2], 19.0, INK, 'Calibri')]],
              al='ctr', hid=True, n='Từ mới ' + c[0])
        s['els'].append(e); s['steps'].append(show(e['id']))
    return s


def passage(title, ten, mo_ta, img_rel, full_audio, sents):
    """Bài khóa dạng ĐOẠN VĂN (cô chốt 15/12/2026): cột trái như slide bài khóa; bên phải một khung đoạn văn (chữ Hán ẩn,
    nút Hiện chữ Hán / Hiện nghĩa — không phiên âm), loa từng câu đánh số ở dưới."""
    T0 = copy.deepcopy(B1[7]); by = {e['id']: e for e in T0['els']}
    s = {'els': [copy.deepcopy(by[i]) for i in ['2', '3', '4', '18', '19', '20', '22', '23', '24', '6']], 'trg': {}}
    E = {e['id']: e for e in s['els']}
    set_text(E['3'], title); E['4']['w'] = max(14.3, X(tw(title, 29) + 20))
    set_text(E['22'], ten); set_text(E['23'], mo_ta)
    E['19']['h'] = 92.6 - E['19']['y']
    E['24']['audio'] = full_audio; s['trg']['24'] = [{'id': '24', 'a': 'play'}]
    nb = E['20']; img = E['6']
    img.update(fit_img(CB + img_rel, nb['x'] + 1, nb['y'] + 1.5, nb['w'] - 2, nb['h'] - 3)); img['img'] = img_rel
    bx, by_, bw, bh = 38.6, 15.0, 54.4, 66.0
    s['els'].append(BOX(bx, by_, bw, bh, '#ffffff', '#e6d3a6', 0.05, n='Khung đoạn văn'))
    zh = '　　' + ''.join(x[0] for x in sents)
    sz = 30.0
    while sz > 20 and (tw(zh, sz) / ((bw - 4) * 9.6) + 1) * sz * 1.45 > bh * 5.4 * 0.62: sz -= 1
    c = T(bx + 2, by_ + 2, bw - 4, bh * 0.64, [[run(zh, sz, INK, 'KaiTi')]], anchor='t', hid=True, n='Đoạn văn')
    v = T(bx + 2, by_ + bh * 0.66, bw - 4, bh * 0.33, [[run(' '.join(x[1] for x in sents), 16.5, BROWN, 'Calibri')]], anchor='t', hid=True, n='Nghĩa đoạn văn')
    s['els'] += [c, v]
    tl = by['31']
    s['els'].append(T(bx, 82.8, 12.0, 5.0, [[run('Nghe từng câu:', 15.0, BROWN, 'Calibri')]], wrap=False))
    for k, (_, _, a) in enumerate(sents, 1):
        lo = copy.deepcopy(tl); lo['id'] = f'lo{k}'; lo['n'] = f'Loa câu {k}'; lo['audio'] = a
        x = bx + 12.5 + (k - 1) * 6.6
        lo.update(w=X(30), h=Y(30), x=x, y=82.2)
        s['els'].append(lo); s['trg'][lo['id']] = [{'id': lo['id'], 'a': 'play'}]
        s['els'].append(T(x + X(30), 83.0, 2.8, 4.5, [[run(str(k), 15.0, GOLD, 'Calibri', b=1)]], wrap=False))
    for i in ('an_ch', 'hi_ch', '62', '63'): s['els'].append(copy.deepcopy(by[i]))
    for hi, an, ids in (('hi_ch', 'an_ch', [c['id']]), ('63', '62', [v['id']])):
        s['trg'][hi] = [{'id': i, 'a': 'show'} for i in ids] + [{'id': hi, 'a': 'hide'}]
        s['trg'][an] = [{'id': i, 'a': 'hide'} for i in ids] + [{'id': hi, 'a': 'show'}]
    return s

P4 = [(''.join(l['zh']), ' '.join(l['vi']), l['a']) for l in K4]

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
out = []
# 1. bìa, tên bài, mục tiêu
s = cover(B1, '第六课', '小雪，生日快乐！', 'Bài 6 · Chúc mừng sinh nhật Tiểu Tuyết!')
for e in s['els']:
    if e['n'] == 'Tên sách': set_text(e, '新HSK教程')
    elif e['n'] == 'Tên tập': set_text(e, '二级 · HSK 2')
    elif e['n'] == 'Tên sách tiếng Việt': set_text(e, 'Giáo trình New HSK 2')
out.append(s)
for e in s['els']:
    if '博雅' in text_of(e) or 'Boya' in text_of(e) or 'BOYA' in text_of(e): print('!! bìa còn chữ Boya:', e['n'], text_of(e))
out.append(banner(B1, 6, '小雪，生日快乐！', 'Xiǎoxuě, shēngrì kuàilè!', 'Chúc mừng sinh nhật Tiểu Tuyết!', M + 'nhom-bia.webp'))
s = T2(3)
for e in s['els']:
    t = text_of(e)
    if t == '你是哪国人？': set_text(e, '小雪，生日快乐！')
    elif t == 'Bạn là người nước nào?': set_text(e, 'Chúc mừng sinh nhật Tiểu Tuyết!')
    elif t == 'Nǐ shì nǎ guó rén?': set_text(e, 'Xiǎoxuě, shēngrì kuàilè!')
    elif t == '2': set_text(e, '6')
    elif t.startswith(' >'):
        e['tx']['p'] = []
        for zh, vi in [('大大的 · 高高兴兴', 'Tính từ lặp lại: miêu tả tính chất, trạng thái'), ('……什么的', 'Cụm từ cố định: liệt kê chưa hết'),
                       ('高兴地玩', 'Trợ từ kết cấu “地”: cách thức của hành động'), ('生日快乐！', 'Phong tục sinh nhật của người Trung Quốc')]:
            e['tx']['p'].append({'runs': [run(' >  ', 26.0, GOLD, 'Calibri'), run(zh, 26.0, INK, 'KaiTi'), run('    ' + vi, 15.0, BROWN, 'Calibri')], 'al': 'l'})
out.append(s)
# 2. ôn tập Bài 5 (trên slide; trò chơi ôn tập ở Lôi Đài)
V_MEAN.update({'下来': 'xuống (hướng về người nói)', '等': 'đợi', '礼物': 'quà', '准备': 'chuẩn bị', '奶茶': 'trà sữa'})
out.append(noi_tu('Ôn tập · 复习 Bài 5 · Nối từ', [('xiàlai', '下来'), ('děng', '等'), ('lǐwù', '礼物'), ('zhǔnbèi', '准备'), ('nǎichá', '奶茶')],
                  ['trà sữa', 'chuẩn bị', 'xuống (hướng về người nói)', 'quà', 'đợi'], tab='sc'))
out.append(review_qa('你朋友到了吗？', '到了，她一会儿就上来。', ('hong', 'yaoyao')))
out.append(review_qa('都十二点了，你还不睡觉？', '我等妈妈回来。', ('mac', 'yaoyao')))
# 3. khởi động: đoán danh từ (7 danh từ) + 热身 của sách (4 cụm)
G = [('生日', 'shēngrì'), ('画', 'huà'), ('画笔', 'huàbǐ'), ('蛋糕', 'dàngāo'), ('鱼', 'yú'), ('肉', 'ròu'), ('床', 'chuáng')]
out.append(guess(G, [(3, M + 'h-dangao.webp'), (5, M + 'h-rou.webp'), (0, M + 'h-shengri.webp'), (6, M + 'h-chuang.webp'),
                     (2, M + 'h-huabi.webp'), (4, M + 'h-yu.webp'), (1, M + 'h-hua.webp')]))
G2 = [('画画', 'huà huà'), ('过生日', 'guò shēngrì'), ('很舒服', 'hěn shūfu'), ('打开礼物', 'dǎkāi lǐwù')]
out.append(guess(G2, [(3, M + 'ws-dakai.webp'), (0, M + 'ws-huahua.webp'), (1, M + 'h-de.webp'), (2, M + 'h-shufu.webp')]))
# 4. bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (3,))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
for h in TM1:
    out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Tính từ lặp lại', 'Tính từ 1 âm tiết A → AA, 2 âm tiết AB → AABB: mức độ cao, tình cảm yêu thích.',
                     [('我再给她买个大大的生日蛋糕。', ['大大的'], 'Anh mua thêm cho con chiếc bánh sinh nhật thật to.'),
                      ('这只猫小小的，真让人喜欢。', ['小小的'], 'Con mèo này nho nhỏ, thật đáng yêu.'),
                      ('一雪的女儿每天都漂漂亮亮的。', ['漂漂亮亮'], 'Con gái Nhất Tuyết ngày nào cũng xinh xắn.'),
                      ('他每天都高高兴兴的。', ['高高兴兴'], 'Ngày nào anh ấy cũng vui vẻ.')],
                     note='A → AA (的)：大大的 · 小小的　　AB → AABB (的)：高高兴兴 · 漂漂亮亮'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in TM1], ['bút màu, bút vẽ', 'sinh nhật', 'bánh kem', 'quên', 'vẽ; tranh']))
out += flash_slides(TM1, 'Bài khóa 1', 6)
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('王一雪和刘明要准备什么礼物？', '他们要准备画笔。'), ('王一雪什么时候去买礼物？', '她明天上午去买。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (3,))
out.append(den_luot2('Hai bạn một nhóm: sắp đến sinh nhật một người bạn, bàn xem tặng quà gì.',
                     [('wangyixue', '明天是___的生日，我们送什么礼物？'), ('liuming', '她喜欢___，就送___吧！')], '她喜欢画画，就送画笔吧！',
                     ['Mai là sinh nhật ___, chúng ta tặng quà gì?', 'Bạn ấy thích ___, tặng ___ nhé!'],
                     'Bạn ấy thích vẽ, tặng bút vẽ nhé!'))
# 5. bài khóa 2
out += bk('Bài khóa 2', BK2, K2, (4,))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
for h in TM2:
    out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · ……什么的', '“什么的” đặt sau một chuỗi liệt kê, nghĩa là “… vân vân”, còn nữa chưa kể hết.',
                     [('还有黑色的狗、白色的猫什么的。', ['什么的'], 'Còn có chó đen, mèo trắng…'),
                      ('桌子上有电脑、杯子、书和画笔什么的。', ['什么的'], 'Trên bàn có máy tính, cốc, sách, bút vẽ…'),
                      ('她拿来了一些水、面包和苹果什么的。', ['什么的'], 'Cô ấy mang đến ít nước, bánh mì, táo…')],
                     note='A、B、C + 什么的'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ('快乐', '打开', '生日', '画笔', '蛋糕')],
                  ['sinh nhật', 'mở ra, bóc ra', 'bánh kem', 'vui vẻ', 'bút màu, bút vẽ']))
out += flash_slides(TM2 + ['忘'], 'Bài khóa 2', 7)
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('刘小雪想画什么？', '她想画她的家。'), ('刘小明想画什么？', '他想画一个穿白色衣服的姐姐。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (4,))
out.append(den_luot2('Hai bạn một nhóm: tặng quà sinh nhật, bạn mở quà ra xem.',
                     [('liuming', '生日快乐！这是送你的礼物。'), ('liuxiaoxue', '谢谢！我打开看看。是___！')], '谢谢！我打开看看。是画笔！我很喜欢！',
                     ['Chúc mừng sinh nhật! Đây là quà tặng bạn.', 'Cảm ơn! Mình mở ra xem nhé. Là ___!'], 'Cảm ơn! Mình mở ra xem. Là bút vẽ! Mình rất thích!'))
# 6. bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
for h in TM3:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '地':
        out.append(gram_list('Ngữ pháp · 语法 · Trợ từ kết cấu “地”', 'Tính từ (thường là tính từ lặp lại) + 地 + động từ: miêu tả cách thức, trạng thái của hành động.',
                             [('过生日就要吃好吃的，还要高高兴兴地玩。', ['高高兴兴地'], 'Sinh nhật phải ăn món ngon, còn phải vui vẻ đi chơi.'),
                              ('老师早早地来到了教室。', ['早早地'], 'Thầy giáo đến lớp từ rất sớm.'),
                              ('爸爸很快地吃完早饭，就去上班了。', ['很快地'], 'Bố ăn sáng thật nhanh rồi đi làm.')],
                             note='Tính từ + 地 + động từ　·　生日快乐的“的”/ 高兴地玩的“地” đều đọc là de'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in TM3],
                  ['thịt', 'trợ từ kết cấu', 'dài', 'trải qua, đón (sinh nhật)', 'cá']))
out += flash_slides(TM3, 'Bài khóa 3', 8)
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('今天的东西都是谁爱吃的？', '都是小雪爱吃的。'), ('他们吃完饭要做什么？', '他们吃完饭要出去玩。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))
out.append(den_luot2('Hai bạn một nhóm: hỏi nhau sinh nhật muốn ăn gì.',
                     [('liuming', '过生日的时候，你想吃什么？'), ('liuxiaoxue', '我想吃___、___什么的。')], '我想吃长长的面条儿、大大的蛋糕什么的。',
                     ['Sinh nhật, bạn muốn ăn gì?', 'Mình muốn ăn ___, ___…'], 'Mình muốn ăn mì sợi dài, bánh kem thật to…'))
# 7. bài khóa 4 (nhật ký)
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
for h in TM4:
    out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(noi_tu('Bài khóa 4 · Nối từ', [(V[h][0], h) for h in ('床', '舒服', '快乐', '忘', '画')],
                  ['quên', 'giường', 'vẽ; tranh', 'thoải mái, dễ chịu', 'vui vẻ']))
out += flash_slides(TM4 + ['长'], 'Bài khóa 4', 9)
out.append(qa_slide('Bài khóa 4', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?',
                    [('女儿学会做面条儿了。', '✗ 不对。是他们给女儿做了面条儿。'), ('王一雪今天高高兴兴地过了个生日。', '✗ 不对。今天是女儿的生日。')], audio=BK4[3]))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))
# 8. luyện tập
out.append(fill_slide('Bài tập tổng hợp · 练习', '选词填空 · Điền từ', 'Chọn từ điền vào chỗ trống.', ['忘', '快乐', '打开', '画', '床'],
                      [('明天10点去小雪家，你别', '忘', '了。'), ('衣服在', '床', '上，你看看想穿哪一件？'), ('看，这是我妹妹', '画', '的，漂亮不漂亮？'),
                       ('送你的礼物，快', '打开', '看看。'), ('今天我过了一个非常', '快乐', '的生日，谢谢爸爸、妈妈！')]))
out.append(pic_fill('Bài tập tổng hợp · 练习', '看图说话', 'Dùng từ và ngữ pháp của bài, nói về các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '大家高高兴兴地给他', '过生日', '。'), ('mt-2.webp', '桌子上有电脑、杯子', '什么的', '。'),
                     ('mt-3.webp', '爷爷过生日，奶奶给他做了', '长长的', '面条儿。'), ('mt-4.webp', '下班了，他', '舒舒服服地', '在家休息。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 刘明 · B 王一雪',
                      'Hai bạn bàn chuẩn bị quà sinh nhật:', '我们给她准备个什么礼物呢？', 'Chúng ta chuẩn bị quà gì cho con nhỉ?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo nhóm', 'Phân vai: 刘明 · 王一雪 · 刘小雪 · 刘小明',
                      'Bốn bạn một nhóm: chúc mừng, tặng quà, mở quà:', '小雪，生日快乐！你打开看看喜欢不喜欢。', 'Tiểu Tuyết, chúc mừng sinh nhật! Con mở ra xem có thích không.'))
out.append(speak_slide('Luyện nói · 课堂活动', 'Đóng vai', 'Ba bạn một nhóm: chúc mừng, tặng quà, hỏi muốn ăn gì, đi đâu chơi.',
                       [('明明，今天是你的生日！', 'Minh Minh, hôm nay là sinh nhật bạn!'), ('生日快乐！这是我们送你的礼物。', 'Chúc mừng sinh nhật! Đây là quà bọn mình tặng bạn.'),
                        ('你想吃什么？', 'Bạn muốn ăn gì?'),
                        ('我想吃蛋糕、面条儿什么的。', 'Mình muốn ăn bánh kem, mì…'), ('吃完饭我们高高兴兴地出去玩吧！', 'Ăn xong chúng mình vui vẻ đi chơi nhé!')],
                       side=M + 'nhom-k3.webp', box_title='Hội thoại mẫu', rh=10.6, y0=26.0, zsz=28))
# bài nói mẫu dạng đoạn văn (22/12/2026): dùng bai_noi của tools/hsk2_khung.py
_kh = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read()
exec(_kh[_kh.index('def bai_noi('):_kh.index('def pair_slide(')])
DOAN = [
 ('大家好！今天我想跟大家说说我的生日。我的生日是六月八号。我非常喜欢过生日，因为那天家人和朋友们都跟我在一起。',
  'Chào cả lớp! Hôm nay mình muốn kể với mọi người về sinh nhật của mình. Sinh nhật mình là ngày 8 tháng 6. Mình rất thích đón sinh nhật, vì hôm đó gia đình và bạn bè đều ở bên mình.'),
 ('今年生日那天是星期六，我早早地就起床了。我问妈妈：“今天是几月几号？”妈妈说：“六月八号，你的生日，我们没忘！”爸爸送给我一条长长的裤子，是黑色的。我试了一下，非常舒服。',
  'Sinh nhật năm nay rơi vào thứ Bảy, mình dậy từ rất sớm. Mình hỏi mẹ: “Hôm nay là ngày mấy tháng mấy ạ?” Mẹ nói: “Mùng 8 tháng 6, sinh nhật con, bố mẹ không quên đâu!” Bố tặng mình một chiếc quần dài màu đen. Mình mặc thử, rất thoải mái.'),
 ('上午，妈妈和奶奶在家准备午饭。她们做了很多好吃的菜，有鱼啊、肉啊、饺子什么的，奶奶还给我做了长长的面条儿。爸爸去商店给我买了一个大大的蛋糕。',
  'Buổi sáng, mẹ và bà ở nhà chuẩn bị bữa trưa. Mẹ và bà nấu rất nhiều món ngon, nào là cá, thịt, sủi cảo…, bà còn nấu cho mình món mì sợi dài thật dài. Bố ra cửa hàng mua cho mình một chiếc bánh kem thật to.'),
 ('中午，朋友们都来了。他们高高兴兴地对我说：“生日快乐！”他们送了我很多礼物，有书、杯子、画笔什么的。画笔是小雪送的，因为她知道我喜欢画画。她说：“你快打开看看，喜欢不喜欢？”我高兴地说：“太漂亮了，谢谢你！”',
  'Buổi trưa, các bạn đều đến. Các bạn vui vẻ nói với mình: “Chúc mừng sinh nhật!” Các bạn tặng mình rất nhiều quà, nào là sách, cốc, bút vẽ… Bút vẽ là Tiểu Tuyết tặng, vì bạn ấy biết mình thích vẽ. Bạn ấy nói: “Bạn mau mở ra xem có thích không?” Mình vui mừng nói: “Đẹp quá, cảm ơn bạn!”'),
 ('吃完饭，我们一起吃蛋糕、唱歌，下午还去看了电影。晚上回家后，我有点儿累，但非常快乐。我舒舒服服地睡了一觉。这就是我的生日。你们的生日是什么时候？你们喜欢怎么过生日？谢谢大家！',
  'Ăn cơm xong, bọn mình cùng ăn bánh kem, hát hò, buổi chiều còn đi xem phim. Tối về nhà mình hơi mệt nhưng rất vui. Mình đã ngủ một giấc thật thoải mái. Đó là sinh nhật của mình. Sinh nhật của các bạn là khi nào? Các bạn thích đón sinh nhật thế nào? Cảm ơn mọi người!')]
out += bai_noi('我的生日 · Sinh nhật của mình', 'Kể về sinh nhật của em trong 1,5–2 phút.', DOAN)
# bài tập ngữ pháp (小语讲堂 của sách)
out.append(fill_slide('Ngữ pháp · 语法 · Tính từ lặp lại', '完成对话', 'Hoàn thành hội thoại bằng tính từ lặp lại.', [],
                      [('A：今天买的苹果', '大大的', '，很好吃。'), ('A：这家饭店的饺子', '小小的', '，我能吃二十个。'),
                       ('A：这几天你在家', '好好', '休息，别出去了。')], grammar=True))
out.append(choice_slide('Ngữ pháp · 语法 · ……什么的', '完成对话', 'Chọn câu trả lời dùng “什么的” cho đúng.',
                        [('A：你爱吃什么？　B：___，我都爱吃。', ['鱼、肉什么的', '什么的鱼、肉'], 0, '鱼、肉什么的'),
                         ('A：那间教室里有些什么？　B：有___。', ['什么的桌子、电脑', '桌子、电脑什么的'], 1, '桌子、电脑什么的'),
                         ('A：休息的时候做什么？B：___。', ['画画、看电影什么的', '画画什么的、看电影'], 0, '画画、看电影什么的')],
                        grammar=True, below=True))
out.append(fill_slide('Ngữ pháp · 语法 · 地', '完成对话', 'Dùng từ trong ngoặc + 地 hoàn thành câu.', [],
                      [('她生病了，', '早早地', '回房间休息了。（早）'), ('你回家', '好好地', '睡一觉，明天也别来上班了。（好）'),
                       ('他拿到礼物', '高兴地', '说：“这个礼物太好了！”（高兴）')], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['大大的', '买了', '妈妈', '蛋糕'], '妈妈买了大大的蛋糕。', 'Mẹ mua chiếc bánh kem thật to.'),
                                                   (['地', '玩', '高高兴兴', '我们'], '我们高高兴兴地玩。', 'Chúng tôi chơi thật vui vẻ.'),
                                                   (['什么的', '鱼啊', '有', '肉啊'], '有鱼啊肉啊什么的。', 'Có cá, thịt…')]))
# bộ thủ
s = T2(81)
rows = [('笔', '⺮ + 毛', '→ bǐ'), ('第', '⺮ + 弟', '→ dì'), ('快', '忄 + 夬', '→ kuài'), ('忙', '忄 + 亡', '→ máng')]  # theo SBT Bài 6 (竹字头, 竖心旁)
txt_els = sorted([e for e in s['els'] if e.get('tx') and 24 <= e['y'] < 70 and e['x'] < 64], key=lambda e: (round(e['y']), e['x']))
by_row = {}
for e in txt_els: by_row.setdefault(round(e['y']), []).append(e)
for (yk, es), (a, b, c) in zip(sorted(by_row.items()), rows):
    es.sort(key=lambda e: e['x'])
    vals = [a, b, c] if len(es) == 3 else [b, c]
    for e, v in zip(es, vals): e['tx']['p'][0]['runs'][0]['t'] = v
for e in s['els']:
    t = text_of(e)
    if t.startswith('?|'): e['tx']['p'][1]['runs'][0]['t'] = 'Các chữ có ⺮ / 忄 liên quan đến gì?'
    elif t == '讠  口': set_text(e, '⺮  忄')
    elif t.startswith('yánzìpáng'): set_text(e, 'zhúzìtóu · shùxīnpáng')
    elif t.startswith('讠:'): set_text(e, '⺮ (竹字头): tre, trúc — 笔, 第 · 忄 (竖心旁): lòng, tình cảm — 快, 忙.')
out.append(s)
# tập viết
out.append(tap_viet([('笔', 'bǐ', '画笔', '桌子上有书、画笔什么的。'), ('第', 'dì', '第二', '你再好好地写一下第二个字。'),
                     ('快', 'kuài', '快乐', '我们每天都要快快乐乐的。'), ('忙', 'máng', '很忙', '他很忙，早早地去工作了。')]))  # chữ + câu theo SBT Bài 6
# mở rộng từ (字词拓展 của SBT Bài 6): 打开+手机→开机 · 鸡蛋+肉→鸡肉 · 红色+画笔→红笔
out.append(compound_slide('Mở rộng từ · 字词拓展', 'Hai từ đã biết ghép thành từ mới — 开、鸡、红、笔 nghĩa là gì?',
                          [(('打开', 'dǎkāi'), ('手机', 'shǒujī'), ('开机', 'kāijī', 'mở máy, bật máy')),
                           (('鸡蛋', 'jīdàn'), ('肉', 'ròu'), ('鸡肉', 'jīròu', 'thịt gà')),
                           (('红色', 'hóngsè'), ('画笔', 'huàbǐ'), ('红笔', 'hóng bǐ', 'bút đỏ'))]))
out.append(fill_slide('Mở rộng từ · 字词拓展', '做一做', 'Dùng từ mới vừa học hoàn thành câu.', ['开机', '鸡肉', '红笔'],
                      [('我很喜欢吃', '鸡肉', '，你呢？'), ('你有', '红笔', '吗？我想写几个字。'), ('我的手机不能', '开机', '了，你能帮忙看看吗？')]))
# từ vựng mở rộng: sinh nhật của người Trung Quốc (小语助力 + 小语的彩蛋 của sách)
out.append(ext_cards('Từ vựng mở rộng · Sinh nhật', [('长寿面', 'chángshòumiàn', 'mì trường thọ', 'mr-changshoumian.webp'),
                                                   ('蜡烛', 'làzhú', 'nến', 'mr-lazhu.webp'), ('生日帽', 'shēngrìmào', 'mũ sinh nhật', 'mr-shengrimao.webp')]))
s = base('Văn hóa · 中国人过生日', 'kw', tabs=False)
s['els'].append(BOX(4.5, 17.0, 91.0, 72.0, CREAM, '#e6d3a6', 0.05, n='Khung'))
e, pys = sent(s, 7.0, 26.0, 86.0, '中国人过生日的时候一般要吃面条儿，', sz=34.0, pysz=17.0)
e2, pys2 = sent(s, 7.0, 42.0, 86.0, '因为面条儿长长的，寓意“长寿”。', sz=34.0, pysz=17.0)
v = T(7.0, 58.0, 86.0, 22.0, 'Khi tổ chức sinh nhật, người Trung Quốc thường ăn mì sợi (长寿面 – mì trường thọ),|vì sợi mì dài có ngụ ý là “trường thọ”.', 23.0, BROWN, 'Calibri', hid=True, n='Nghĩa')
s['els'].append(v); s['steps'] = [show(v['id'])]
add_reveal(s, pys + pys2, [v['id']])
out.append(s)
# 9. tổng kết, 生词表, BTVN, tạm biệt
s = T2(95)
for e in s['els']:
    t = text_of(e)
    if t.startswith('同学 · 们'): set_text(e, ' · '.join(TM1 + TM2))
    elif t.startswith('他 · 认识'): set_text(e, ' · '.join(TM3 + TM4))
    elif t.startswith('刘明 · 美国') or t == 'Danh từ riêng': set_text(e, ' ')
    elif t == 'Đại từ/N chỉ người + 们': set_text(e, 'Tính từ lặp lại AA / AABB')
    elif t == '同学们好！': set_text(e, '大大的蛋糕 · 高高兴兴')
    elif t == 'S + 也 + V': set_text(e, 'A、B、C + 什么的')
    elif t == '我也是学生。': set_text(e, '有鱼啊肉啊什么的。')
    elif t == '……，你呢？': set_text(e, 'Tính từ + 地 + động từ')
    elif t == '我是中国人，你呢？': set_text(e, '他早早地到了教室。')
    elif t == 'Bài khóa 1': set_text(e, 'Phần 1')
    elif t == 'Bài khóa 2': set_text(e, 'Phần 2')
out.append(s)
out.append(vocab_table('生词表 · Tổng hợp từ vựng', ALLW, 1))
s = T2(98)
for e in s['els']:
    t = text_of(e)
    if t.startswith('BTVN · Buổi'): set_text(e, 'BTVN · Bài 6')
    elif t.startswith('BTVN BUỔI'): set_text(e, 'BTVN · BÀI 6')
    elif t.startswith('★'):
        Lx = ['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Quay video đọc phân vai một bài khóa của bài 6',
              '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
              '1.  Viết 5 câu kể về sinh nhật của em (dùng 什么的, 地)', '2.  Chơi các trò ở gian Du Nghệ Uyển']
        r0 = e['tx']['p'][1]['runs'][0] if len(e['tx']['p']) > 1 else e['tx']['p'][0]['runs'][0]
        h0 = e['tx']['p'][0]['runs'][0]
        e['tx']['p'] = [{'runs': [dict(h0 if x[0] in '★☆' else r0, t=x)], 'al': 'l'} for x in Lx]
out.append(s)
s = T2(99)
for e in s['els']:
    t = text_of(e)
    if t.startswith('Tan học'): set_text(e, 'Tan học! Hẹn gặp lại cả lớp ở buổi Tổng kết 2')
    if t == '下课！老师，再见！': e['tx']['p'][0]['runs'][0]['sz'] = 54.0
    if t.startswith('Xiàkè'): e['tx']['p'][0]['runs'][0]['sz'] = 22.0
    if e.get('img', '').endswith('48862305b5.webp'): e['img'] = M + 'cau-dong-luc.webp'; e.update(fit_img(CB + e['img'], 8.9, 48.6, 82.1, 13.1))
    elif e.get('img', '').endswith('5d4a76bebc.webp'): e['img'] = M + 'cau-dong-luc-vi.webp'; e.update(fit_img(CB + e['img'], 24.9, 62.4, 50.2, 8.4))
out.append(s)

# tab đang chọn: chữ đậm khớp với ô tô màu
for s in out:
    tabs = sorted([e for e in s['els'] if e['n'] == 'Header tab'], key=lambda e: e['x'])
    on = {TABNAME[k] for e, k in zip(tabs, ('sc', 'yf', 'kw')) if e.get('fill', {}).get('c', '').lower() != '#ffffff'}
    for e in s['els']:
        if e.get('tx'):
            for p in e['tx']['p']:
                for r in p['runs']:
                    if r.get('t') in TABNAME.values(): r['b'] = 1 if r['t'] in on else None

# ================= toàn bài =================
for k, s in enumerate(out):
    if s.get('steps'): s['steps'] = [st for st in s['steps'] if st]
    recolor(s); label_pills(s); fit_pill(s)
    for e in s['els']:
        if e['n'] == 'Header mascot': e['img'] = M + 'header.webp'
        if isinstance(e.get('img'), str) and e['img'].endswith('aa43a37f0b.webp'): e['img'] = M + 'logo.webp'
        if e['n'] == 'Header title' and e.get('tx'):
            for p in e['tx']['p']:
                for r in p['runs']: r['f'] = 'Calibri'; r['c'] = '#33230f'
        if e.get('tx'):
            for p in e['tx']['p']:
                for r in p['runs']:
                    if re.fullmatch(r'Bài \d+ · \d+', r.get('t', '')): r['t'] = f'Bài 6 · {k + 1}'
    seen = set()
    for e in s['els']:
        if e['id'] in seen: e['id'] = nid('d')
        seen.add(e['id'])

# ảnh/âm của khung mẫu (media/1, media/2 của Boya) → chép vào media/6 (tên mX-…) rồi đổi đường dẫn
import shutil
BOYA = os.path.join(ROOT, '..', 'yaoyao-shuyuan', 'content', 'boya-1') + '/'
def src_of(sub, f):
    for d in (MAU + f'media/{sub}/', BOYA + f'media/{sub}/', ROOT + f'content/hsk-1/media/{sub}/'):
        if os.path.exists(d + f): return d + f
    return None
js = json.dumps({'ratio': 16 / 9, 'slides': out}, ensure_ascii=False, separators=(',', ':'))
for sub, f in sorted(set(re.findall(r'media/(\d+)/([^"\\]+)', js))):
    if sub == KEY:
        if not os.path.exists(CB + M + f): print('!! thiếu tệp', M + f)
        continue
    dst = f'm{sub}-{f}'; sp = src_of(sub, f)
    if sp is None: print('!! không tìm thấy', sub, f); continue
    shutil.copy(sp, CB + M + dst)
    js = js.replace(f'media/{sub}/{f}', M + dst)
open(P, 'w').write(js)
print('HSK 2 · Bài 6:', len(out), 'slide')
if MISS: print('Chữ đọc bằng pypinyin (kiểm tay):', ' '.join(sorted(MISS)))
