"""Khung dựng Giảng Đường HSK 2 (tách từ tools/dung_slides_hsk2_bai6.py). Script từng bài: đặt os.environ['YY_KEY']=N rồi
exec(open('tools/hsk2_khung.py').read()), khai báo dữ liệu (LEX thêm, V, K1…, BK…) rồi dựng `out` và gọi finish(out)."""
import copy, json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('YY_BOOK_DIR', 'content/hsk-2')
from form_chung import *
from pinyin_cau import py_words

KEY = os.environ['YY_KEY']; M = f'media/{KEY}/'
P = CB + f'slides-{KEY}.json'
def _mau(sl):  # đường dẫn ảnh/âm của khung mẫu → mauN/… (không lẫn với media/<bài> khi bài = 1, 2)
    return json.loads(re.sub(r'"media/(\d+)/', r'"mau\1/', json.dumps(sl, ensure_ascii=False)))
B1 = _mau(b1())
B2 = _mau(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'khuon', 'slides-2-v1.json')))['slides'])  # khuôn Bài 2 trước khi sửa 15/12 (số slide cố định)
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
            over = (a['x'] + a['w'] / 2 + wa / 2) - (b["x"] + b["w"] / 2 - wb / 2) + 0.9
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
    from lex_hsk1 import bien_dieu
    return bien_dieu(out)  # 不 trước thanh 4 → bú
MISS = set()

REVIEW_TITLE = 'Ôn tập · 复习 Bài 5'
NO_PY = True  # cô chốt 15/12/2026: HSK 2 bỏ hết phiên âm ở ví dụ và bài luyện tập (bài khóa, thẻ từ, 生词表 vẫn có)
# ================= các loại slide =================
def gif_name(c): return M + f'bt-{ord(c):x}.gif'

def vocab_slide(h, title='Bài khóa 1 · 生词', extra=False, to=True):
    """to=True (mặc định, cô chốt 22/12/2026): ảnh minh hoạ to, ví dụ lùi sang phải, bỏ cột cụm từ"""
    p, cl, mn, au, rads, phr, exs, img = V[h]
    s = T2(18); E = {e['id']: e for e in s['els']}
    set_title(s, title)
    n = len(h)
    hz_w = 18.3 if n <= 2 else (17.0 if n == 3 else 20.0)
    hz_sz = 67.0 if n <= 2 else (44.0 if n == 3 else 38.0)
    py_w = max(11.2, X(tw(p, 33.5)) + 4.0); cl_w = max(8.0, X(tw(cl, 24.5)) + 3.2)
    right = {1: 84.6, 2: 73.4, 3: 72.0, 4: 72.0}[n]
    x0 = 5.61
    mn_w = right - (x0 + hz_w + py_w + cl_w)
    E['15'].update(x=x0, w=hz_w); E['16'].update(x=x0, w=hz_w); set_text(E['16'], h); E['16']['tx']['p'][0]['runs'][0]['sz'] = hz_sz
    if n > 2: py_w = max(9.0, X(tw(p, 27.0)) + 3.0); mn_w = right - (x0 + hz_w + py_w + cl_w)
    E['17'].update(x=x0 + hz_w, w=py_w); set_text(E['17'], p)
    if n > 2: E['17']['tx']['p'][0]['runs'][0]['sz'] = 27.0
    E['18'].update(x=x0 + hz_w + py_w, w=cl_w); set_text(E['18'], cl)
    E['19'].update(x=x0 + hz_w + py_w + cl_w, w=mn_w); set_text(E['19'], mn)
    E['19']['tx']['p'][0]['runs'][0]['sz'] = fit_sz(mn, 40.5, mn_w - 2.0, 15)
    E['14'].update(w=hz_w + py_w); E['13'].update(w=hz_w + py_w + cl_w); E['12'].update(w=right - x0)
    # bút thuận
    remove(s, ['20', '21'])
    gifs = []
    if n == 1: pos = [(85.9, 17.9, 10.7, 19.0)]
    elif n == 2: pos = [(74.4, 17.9, 10.66, 18.96), (85.9, 17.9, 10.66, 18.96)]
    elif n == 3: pos = [(73.4, 20.0, 7.9, 14.0), (81.6, 20.0, 7.9, 14.0), (89.8, 20.0, 7.9, 14.0)]
    else: pos = [(72.8 + k * 6.3, 21.5, 6.0, 10.7) for k in range(4)]
    for c, (x, y, w, hh) in zip(h, pos):
        gifs.append({'id': nid('g'), 'n': 'Bút thuận ' + c, 'x': x, 'y': y, 'w': w, 'h': hh, 'img': gif_name(c)})
    insert_after(s, '19', gifs)
    # hình
    big_ex = max([tw('1.  ' + x, 40.5) for x in exs] or [0]) > (72.6 - 29.9) * 9.6
    ex_x = 21.8 if big_ex else 29.9
    E['34'].update(fit_img(CB + M + img, 4.7, 44.5, (16.0 if big_ex else 24.5), 31.0)); E['34']['img'] = M + img; E['34']['n'] = 'Hình minh họa ' + h
    ex_r = 72.6
    if to: E['34'].update(fit_img(CB + M + img, 4.7, 40.0, 35.0, 35.0)); ex_x, ex_r = 42.0, 96.0
    # ví dụ
    remove(s, [e['id'] for e in s['els'] if e['n'] == 'Pinyin'] + ['24', '25'])
    steps_ex = []
    for k, (zh, yy) in enumerate(zip(exs, (46.2, 63.5))):
        if to and len(exs) == 1: yy = 54.0
        sz = fit_sz('1.  ' + zh, 40.5, ex_r - ex_x, 26)
        e, pys = sent(s, ex_x, yy, ex_r - ex_x, zh, sz=sz, hl=[h] if h in zh else [], prefix=f'{k + 1}.  ' if len(exs) > 1 else '', hid=True, pysz=min(23, round(sz * 0.57, 1)), nm=f'Ví dụ {k + 1}')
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
    if to: remove(s, ['35']); s['steps'] = [x for x in s['steps'] if x != show('35')]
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
            if len(p) > 11: py['tx']['p'][0]['runs'][0]['sz'] = min(py['tx']['p'][0]['runs'][0].get('sz', 20), 16.0)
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

def chi_chu(e):
    """HSK 2: nối từ ôn tập đầu giờ chỉ có chữ Hán, không phiên âm (cô chốt 22/12/2026)"""
    e['tx']['p'] = e['tx']['p'][1:]; r = e['tx']['p'][0]['runs'][0]; r['sz'] = 40.0 if len(r['t']) <= 2 else 34.0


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
        if NO_PY and title.startswith('Ôn tập'): chi_chu(e)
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
    n = len(items); gap = 2.2; W = (91.0 - gap * (n - 1)) / n; y0, H = 26.5, (52.0 if note else 62.0); to_ = 1.0 if note else 1.15
    for k, it in enumerate(items):
        x = 4.5 + k * (W + gap)
        b = BOX(x, y0, W, H, '#ffffff', GOLD, 0.08, hid=True, n='Khung ' + it['h'])
        head = T(x, y0 + 1.5, W, 9.5, [[run(it['h'], 40.0, GOLD, 'KaiTi')]], al='ctr', hid=True)
        f = T(x + 1, y0 + 11.5, W - 2, 6.5, [[run(it['f'], fit_sz(it['f'], 25.0, W - 4, 17), RED, 'KaiTi', b=1)]], al='ctr', hid=True)
        m = T(x + 1, y0 + 18.0, W - 2, 6.0, [[run(it['m'], fit_sz(it['m'], 21.0, W - 3, 15), INK, 'Calibri')]], al='ctr', hid=True)
        s['els'] += [b, head, f, m]
        ids = [b['id'], head['id'], f['id'], m['id']]
        yy = y0 + 30.0
        for zh in it['ex']:
            sz = fit_sz(zh, 28.0 * to_, W - 3, 20)
            e, pys = sent(s, x + 1.5, yy, W - 3, zh, sz=sz, hl=it.get('hl', [it['h']]), hlc=RED, hid=True, pysz=15.0)
            ids += [e['id']] + pys; yy += 10.0 * to_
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
    them = 0.0
    for k, (q, opts, ok, fill) in enumerate(items):
        fills = fill if isinstance(fill, list) else None
        y = top + k * step + them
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
        doc_ = below and len(opts) * (ow + 4.0) > 88   # lựa chọn dài: xếp dọc
        if below: ox = 10.0; y = y + 9.5
        if doc_: them += 9.0 * (len(opts) - 1)
        for j, o in enumerate(opts):
            xo = ox + j * (ow + 1.5 if not below else ow + 4.0)
            if doc_: xo = ox; y += 9.0 * (j > 0)
            s['els'] += [BOX(xo, y + 0.6, ow, 7.8, CREAM, GOLD, 0.5, n='Lựa chọn'), T(xo, y + 0.6, ow, 7.8, [[run(o, 26.0, INK, 'KaiTi')]], al='ctr', wrap=False)]
            if j == ok:
                c = {'id': nid('c'), 'n': 'Khoanh đáp án', 'x': xo - 0.8, 'y': y - 0.6, 'w': ow + 1.6, 'h': 10.2, 'g': 'ellipse', 'ln': {'c': RED, 'w': 0.4, 'd': None}, 'hid': 1}
                s['els'].append(c); ids.append(c['id'])
        s['steps'].append(show(*ids))
    if grammar: corner_label(s)
    return s

def order_slide(title, items, grammar=True):
    """Sắp xếp thành câu (cô chốt 22/12/2026): bấm các mảnh theo đúng thứ tự → nhảy xuống dòng câu; bấm sai → mảnh lắc.
    Không ghi nghĩa tiếng Việt, không ghi hướng dẫn chữ lắc. items = [([các mảnh], câu đúng[, nghĩa])]."""
    import itertools
    items = [([re.sub('[，。？！]', '', p) for p in x[0]],) + tuple(x[1:]) for x in items]
    s = base(title, 'sc', tabs=False)
    instr(s, '连词成句', 'Bấm vào các từ theo đúng thứ tự để tạo thành câu.')
    s['steps'] = []; n = len(items); H = 66.0 / ((n + 1) // 2)
    for k, it in enumerate(items):
        parts, ans = it[0], it[1]; goc = re.sub('[，。？！、；：\\s]', '', ans)
        dung = next(q for q in itertools.permutations(parts) if ''.join(q) == goc)
        if list(dung) == list(parts): parts = parts[::-1]
        r, c = divmod(k, 2); x = 4.0 + c * 47.0; y = 26.5 + r * H
        s['els'].append(BOX(x, y, 45.0, H - 2.5, CREAM, '#e6d3a6', 0.06, n=f'Khung câu {k + 1}'))
        s['els'].append(T(x + 0.6, y + 1.2, 4.0, 8.0, f'{k + 1}.', 30.0, GOLD, 'Calibri', n='Số'))
        dau = ans[-1] if ans[-1] in '。？！' else ''
        sz = 5.4
        while sum(map(len, parts)) * sz * 5.4 + len(parts) * 21 + (len(parts) - 1) * 8 > 368 and sz > 3.6: sz -= 0.1
        s['els'].append({'id': nid('ord'), 'n': f'Xếp câu {k + 1}', 'x': x + 5.0, 'y': y + 1.8, 'w': 39.0, 'h': H - 6.0, 'ord': {'tiles': list(parts), 'ans': list(dung), 'sz': round(sz, 1)}})
    if grammar: corner_label(s)
    return s

def rewrite_slide(title, items, ins='Viết lại câu với “多……啊”.'):
    s = base(title, 'sc', tabs=False)
    instr(s, '改写句子', ins)
    n = len(items); top = 29.0; step = (92.0 - top) / n
    dai = any(tw(a, 31.0) > 38.0 * 9.6 or tw(b, 31.0) > 40.0 * 9.6 for a, b in items)   # câu dài: đề ở trên, đáp án ở dưới
    for k, (a, b) in enumerate(items):
        y = top + k * step
        s['els'].append(T(5.0, y, 5.0, 8.5, f'{k + 1}.', 31.0, GOLD, 'Calibri'))
        s['els'].append(T(10.0, y, 86.0 if dai else 38.0, 8.5, [[run(a, 31.0, INK, 'KaiTi')]], wrap=False))
        xx, yy = (10.0, y + 9.0) if dai else (47.5, y); W = 80.0 if dai else 42.5
        s['els'].append(T(xx, yy, 5.0, 8.5, '→', 30.0, GOLD, 'Calibri', 'ctr'))
        bl = BOX(xx + 5.5, yy + 0.3, W, 8.0, CREAM, GOLD, 0.3, n='Ô đáp án')
        e = T(xx + 6.5, yy + 0.3, W - 1.5, 8.0, [[run(b, 31.0, RED, 'KaiTi')]], hid=True, wrap=False, n='Đáp án')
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
    b3 = len(qas) > 2  # 3 câu: thu khoảng cách cho vừa slide
    if b3: y = 28.6
    for k, (q, a) in enumerate(qas):
        sz = fit_sz(q, 28.0 if b3 else 33.5, 80, 24)
        e, pq = sent(s, 6.7, y, 85.0, q, sz=sz, c=GOLD, prefix=f'{k + 1}.  ', pysz=18.0)
        sa = fit_sz(a, 28.0 if b3 else 33.5, 80, 24)
        e2, pa = sent(s, 11.6, y + (10.8 if b3 else 12.6), 84.0, '→ ' + a, sz=sa, c=GOLD, hid=True, pysz=17.6, py_color=GOLD)
        s['steps'] += [show(*pq), show(e2['id'], *pa)]
        for i in pq:
            for x in s['els']:
                if x['id'] == i: x['hid'] = 1
        y += 21.8 if b3 else 27.5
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
    avs = sorted([e for e in s['els'] if e.get('img', '').startswith('mau2/av-')], key=lambda e: e['y'])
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
    n = len(words); half = (n + 1) // 2; rh = min(6.6, 72.0 / half)
    for col in range(2):
        part = words[col * half:(col + 1) * half]
        x0 = 8.0 + col * 44.0
        for k, h in enumerate(part):
            y = 18.0 + k * rh
            for (dx, w, t, f, sz, al) in ((0, 6.0, str(start + col * half + k), 'Calibri', 20.0, 'ctr'), (6.0, 14.0, h, 'KaiTi', 28.0, 'l'), (20.0, 18.0, V[h][0], 'Calibri', 20.0, 'l')):
                s['els'].append(BOX(x0 + dx, y, w, rh, '#ffffff' if k % 2 else CREAM, '#d9c08a', 0.0, n='Ô bảng', lw=0.1))
                s['els'].append(T(x0 + dx + 0.8, y, w - 1.0, rh, [[run(t, sz, INK, f)]], al=al, wrap=False))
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


def bai_noi(tieu, de, doan, tab='Luyện nói · 说一说'):
    """Bài nói mẫu dạng ĐOẠN VĂN liền mạch (cô chốt 22/12/2026), không tách từng câu. doan = [(đoạn chữ Hán, nghĩa)] — bài dài 1,5–2 phút (HSK 2 ~280–340 chữ; HSK 1 ~130–180 chữ).
    HSK 2: chữ Hán không phiên âm; HSK 1: phiên âm trên chữ, nút Hiện pinyin. Slide cuối: nghĩa tiếng Việt."""
    nch = sum(len(z) for z, _ in doan); out_ = []
    def khung(t):
        s = base(t, 'kw', tabs=False); instr(s, 'Bài nói mẫu', de)
        s['els'].append(BOX(4.0, 26.0, 92.0, 66.0, CREAM, '#e6d3a6', 0.04, n='Khung')); s['steps'] = []
        s['els'].append(T(6.0, 27.0, 80.0, 6.0, [[run(x, 22.0, BROWN2, 'KaiTi' if re.search('[一-鿿]', x) else 'Calibri', b=1) for x in re.split('([一-鿿]+)', tieu) if x]], n='Tên bài nói'))
        return s
    if NO_PY:
        zs = [z for z, _ in doan]; cat = min(range(1, len(zs)), key=lambda i: max(sum(map(len, zs[:i])), sum(map(len, zs[i:])))) if len(zs) > 1 else len(zs)
        nhom = [g for g in (zs[:cat], zs[cat:]) if g]
        def dong(g, sz): return sum(-(-(len(z) + 2) // int(87.0 * 9.6 / (sz * 1.02))) for z in g)
        sz = 36.0
        while sz > 24 and max(dong(g, sz) for g in nhom) * sz * 1.32 > 58.0 * 5.4: sz -= 1
        for i, g in enumerate(nhom):
            s = khung(f'{tab} ({i + 1}/{len(nhom)})' if len(nhom) > 1 else tab)
            s['els'].append(T(6.0, 33.5, 88.0, 57.0, [[run('　　' + z, sz, INK, 'KaiTi')] for z in g], anchor='t', n='Đoạn văn')); out_.append(s)
    else:
        sz = 28.0; W = 86.0; dongs = []
        for z, _ in doan:   # ngắt dòng theo từ, không để dấu câu đầu dòng
            ws = []; i = 0
            for w, _p in py_words(z):
                j = z.index(w, i)
                if j > i and ws: ws[-1] += z[i:j]
                elif j > i: w = z[i:j] + w
                ws.append(w); i = j + len(z[j:j + len(w)]) if z[j:j + len(w)] == w else z.index(w, i) + len(w)
            if i < len(z): ws[-1] += z[i:]
            for q in range(len(ws) - 1):  # dấu “ đi với từ sau
                if ws[q].endswith('“'): ws[q] = ws[q][:-1]; ws[q + 1] = '“' + ws[q + 1]
            cur = '　　'
            for w in ws:
                if X(tw(cur + w, sz)) > W: dongs.append(cur); cur = w
                else: cur += w
            dongs.append(cur)
        ns = -(-len(dongs) // 5); moi = -(-len(dongs) // ns)
        for i in range(ns):
            s = khung(f'{tab} ({i + 1}/{ns})' if ns > 1 else tab); ids = []
            for k, d in enumerate(dongs[i * moi:(i + 1) * moi]):
                lui = len(d) - len(d.lstrip('　')); dau = i * moi + k
                e, pys = sent(s, 6.0 + X(tw('　' * lui, sz)), 37.0 + k * 11.0, 88.0, d.lstrip('　'), sz=sz, pysz=16.0); ids += pys
                truoc = dongs[dau - 1] if dau else '。'
                if not lui and truoc[-1] not in '。？！':  # dòng nối tiếp: không viết hoa đầu dòng
                    q = [x for x in s['els'] if x['id'] in pys][:1]
                    r = q[0]['tx']['p'][0]['runs'][0] if q else None
                    w0 = py_words(d)[0][0]
                    if r and (LEX.get(w0) or 'a')[0].islower(): r['t'] = r['t'][0].lower() + r['t'][1:]
            for x in s['els']:
                if x['id'] in ids: x['hid'] = 1
            add_reveal(s, ids, [])
            for x in list(s['els']):
                if 'ghĩa' in json.dumps(x, ensure_ascii=False) and x['y'] < 14: s['els'].remove(x)
            out_.append(s)
    s = khung(tab + ' · Nghĩa tiếng Việt'); vs = [v for _, v in doan]; sz = 25.0
    while sz > 16 and sum(-(-tw(v, sz) // (86.0 * 9.6)) for v in vs) * sz * 1.28 > 57.0 * 5.4: sz -= 0.5
    s['els'].append(T(6.0, 33.5, 88.0, 57.0, [[run(v, sz, BROWN, 'Calibri')] for v in vs], anchor='t', n='Nghĩa')); out_.append(s)
    print(f'bài nói mẫu: {len(re.sub("[^一-鿿]", "", "".join(z for z, _ in doan)))} chữ')
    return out_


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
    hz_w = 18.3 if n <= 2 else (27.0 if n == 3 else 24.0)
    set_text(E['16'], h); E['16']['tx']['p'][0]['runs'][0]['sz'] = 67.0 if n <= 2 else (46.0 if n == 3 else 38.0)
    py_w = max(14.0, X(tw(p, 33.3)) + 3.5)
    for k in ('15', '16'): E[k].update(w=hz_w)
    E['17'].update(x=5.61 + hz_w, w=py_w); set_text(E['17'], p)
    E['18'].update(x=5.61 + hz_w + py_w, w=10.8)
    right = 72.6 if n <= 2 else (64.0 if n == 3 else 96.0)
    mw = right - (5.61 + hz_w + py_w + 10.8)
    E['19'].update(x=5.61 + hz_w + py_w + 10.8, w=mw); set_text(E['19'], mn); E['19']['tx']['p'][0]['runs'][0]['sz'] = fit_sz(mn, 33.0, mw - 2, 18)
    E['14'].update(w=hz_w + py_w); E['13'].update(w=hz_w + py_w + 10.8); E['12'].update(w=right - 5.61)
    remove(s, ['20', '21'])
    if n <= 2: pos = [(74.4, 17.9, 10.66, 18.96), (85.9, 17.9, 10.66, 18.96)][:n]
    elif n == 3: pos = [(65.0 + k * 8.0, 20.0, 7.6, 13.5) for k in range(n)]
    else: pos = [(72.5 + (k % 2) * 12.0, 33.0 + (k // 2) * 20.0, 10.5, 18.7) for k in range(n)]
    insert_after(s, '19', [{'id': nid('g'), 'n': 'Bút thuận ' + c, 'x': x, 'y': y, 'w': w, 'h': hh, 'img': gif_name(c)} for c, (x, y, w, hh) in zip(h, pos)])
    E['34'].update(fit_img(CB + M + img, 31.742, 36.22, 36.319, 43.045)); E['34']['img'] = M + img; E['34']['n'] = 'Hình minh họa ' + h
    (r1, d1), (r2, d2) = rads
    set_text(E['28'], r1); set_text(E['30'], d1); set_text(E['31'], r2); set_text(E['33'], d2)
    return s




def pic_fill(title, label, ins, items):
    """Nhìn tranh hoàn thành câu (2×2): items = [(ảnh, trước, đáp án, sau)] hoặc nhiều chỗ trống (ảnh, chữ, đáp án, chữ, đáp án, chữ) — tranh hiện sẵn, bấm hiện đáp án trong chỗ trống."""
    s = base(title, 'sc', tabs=False)
    instr(s, label, ins)
    W, H, G = 44.5, 35.0, 2.0
    for k, it in enumerate(items):
        img, segs = it[0], list(it[1:])
        r, c = divmod(k, 2); x = 4.5 + c * (W + G); y = 26.5 + r * (H + 1.8)
        s['els'].append(BOX(x, y, W, H, CREAM, '#e6d3a6', 0.06, n='Khung tranh'))
        s['els'].append(IMG(M + img, x + 1.0, y + 1.2, 17.0, H - 2.4, n='Tranh'))
        sz = 26.0; xa = x + 19.0; yy = y + H / 2 - 4.5
        line = ''.join(segs)
        while tw(line, sz) > (W - 20.5) * 9.6 * 2 and sz > 17: sz -= 1
        # chia 2 dòng nếu dài
        maxw = (W - 20.5) * 9.6
        parts = [(t, j % 2 == 1) for j, t in enumerate(segs)]
        rows, cur, wcur = [[]], 0, 0.0
        for t, isans in parts:
            if isans:
                need = max(tw(t, sz) + 20, 70)
                if wcur + need > maxw: rows.append([]); wcur = 0
                rows[-1].append((t, True)); wcur += need
            else:
                for ch in t:
                    if wcur + tw(ch, sz) > maxw and ch not in '，。？！、；：': rows.append([]); wcur = 0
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


def pic_fill_ngang(title, label, ins, items):
    """看图说话 tranh NGANG (2×2) bố cục như sách: tranh to ở trên, câu có chỗ trống ở dưới. items như pic_fill; '|' ở vị trí đáp án = xuống dòng."""
    s = base(title, 'sc', tabs=False); instr(s, label, ins, y=16.0)
    W, H, G, sz, lh = 45.0, 34.6, 1.6, 24.0, 6.2
    IH = 20.0
    if len(items) <= 2: H, IH, sz, lh = 62.0, 38.0, 27.0, 8.0
    for k, it in enumerate(items):
        r, c = divmod(k, 2); x = 4.2 + c * (W + G); y = 24.4 + r * (H + 1.0)
        s['els'].append(BOX(x, y, W, H, CREAM, '#e6d3a6', 0.06, n='Khung tranh'))
        s['els'].append(IMG(M + it[0], x + 1.0, y + 0.9, W - 2.0, IH, n='Tranh'))
        segs = list(it[1:]); rows = [[]]
        for j, t in enumerate(segs):
            if j % 2 and t == '|': rows.append([]); continue
            if t: rows[-1].append((t, j % 2 == 1))
        yy = y + IH + 1.2 + (H - IH - 1.2 - len(rows) * lh) / 2
        for row in rows:
            wd = [max(X(tw(t, sz)) + 2.5, 7.5) if a else X(tw(t, sz)) + 0.3 for t, a in row]
            xx = x + (W - sum(wd)) / 2 if len(rows) == 1 else x + 2.0
            for (t, a), w in zip(row, wd):
                if a:
                    s['els'].append(LINE(xx, yy + 5.7, w, BROWN, 'Chỗ trống'))
                    e = T(xx, yy, w, lh, [[run(t, sz, RED, 'KaiTi')]], al='ctr', hid=True, wrap=False, n='Đáp án')
                    s['els'].append(e); s['steps'].append(show(e['id']))
                else: s['els'].append(T(xx, yy, w, lh, [[run(t, sz, INK, 'KaiTi')]], wrap=False))
                xx += w
            yy += lh
    return s


def ext_cards(title, items):
    s = base(title, 'sc'); n = len(items); G_ = 3.2; W_ = min(28.0, (94.0 - (n - 1) * G_) / n); H_ = 62.0
    hsz = min([42.0] + [(W_ - 2) * 9.6 / tw(h, 1) for h, *_ in items])  # chữ dài (打高尔夫球) không tràn thẻ, cỡ đều nhau
    for k, (h, p, m, f) in enumerate(items):
        x = (100 - n * W_ - (n - 1) * G_) / 2 + k * (W_ + G_); y = 20.0
        s['els'] += [BOX(x + 0.5, y + 0.9, W_, H_, LGOLD, None, 0.08, n='Bóng'), BOX(x, y, W_, H_, CREAM, '#e6d3a6', 0.08, n='Thẻ'),
                     IMG(M + f, x + 2, y + 2.5, W_ - 4, H_ * 0.52, n='Ảnh ' + h)]
        t = T(x, y + H_ * 0.58, W_, H_ * 0.4, [[run(h, round(hsz, 1), INK, 'KaiTi', b=1)], [run(p, fit_sz(p, 24.0, W_ - 1.5, 15), BROWN2, 'Calibri')], [run(m, fit_sz(m, 21.0, W_ - 1.5, 14), INK, 'Calibri')]], al='ctr', hid=True)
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
    vi_ = ' '.join(x[1] for x in sents); vs_ = 16.5
    while vs_ > 12 and (tw(vi_, vs_) / ((bw - 4) * 9.6) + 0.6) * vs_ * 1.25 > bh * 5.4 * 0.32: vs_ -= 0.5
    c = T(bx + 2, by_ + 2, bw - 4, bh * 0.64, [[run(zh, sz, INK, 'KaiTi')]], anchor='t', hid=True, n='Đoạn văn')
    v = T(bx + 2, by_ + bh * 0.66, bw - 4, bh * 0.33, [[run(vi_, vs_, BROWN, 'Calibri')]], anchor='t', hid=True, n='Nghĩa đoạn văn')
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


# ================= các slide dùng chung cho mọi bài HSK 2 (tách từ dung_slides_hsk2_bai6.py) =================
def cover_hsk2(so_zh, ten_zh, ten_vi):
    s = cover(B1, so_zh, ten_zh, ten_vi)
    for e in s['els']:
        if e['n'] == 'Tên sách': set_text(e, '新HSK教程')
        elif e['n'] == 'Tên tập': set_text(e, '二级 · HSK 2')
        elif e['n'] == 'Tên sách tiếng Việt': set_text(e, 'Giáo trình New HSK 2')
    return s


def fit_titles(*slides):
    """tên bài dài (bìa, dải tên bài): thu cỡ chữ cho vừa một dòng"""
    for sl in slides:
        for e in sl['els']:
            if e['n'] in ('Tên bài', 'Tên bài tiếng Việt', '文本框 3', '文本框 6', '文本框 9') and e.get('tx'):
                if e['n'] == '文本框 6': e['w'] = 48.0
                r = e['tx']['p'][0]['runs']; t = ''.join(x['t'] for x in r)
                sz = r[0]['sz']
                while sz > 14 and X(tw(t, sz)) > e['w'] * 0.95: sz -= 0.5
                for x in r: x['sz'] = sz


def so2(e):
    """số bài hai chữ số: thu nhỏ cho nằm trên một dòng"""
    if len(text_of(e)) > 1:
        for r in e['tx']['p'][0]['runs']: r['sz'] = round(r['sz'] * 0.62, 1)
        e['tx']['wrap'] = False


def objectives(ten_zh, ten_vi, ten_py, rows):
    s = T2(3)
    for e in s['els']:
        t = text_of(e)
        if t == '你是哪国人？': set_text(e, ten_zh)
        elif t == 'Bạn là người nước nào?': set_text(e, ten_vi)
        elif t == 'Nǐ shì nǎ guó rén?': set_text(e, ten_py)
        elif t == '2': set_text(e, KEY); so2(e)
        elif t.startswith(' >'):
            e['tx']['p'] = []
            for zh, vi in rows:
                e['tx']['p'].append({'runs': [run(' >  ', 26.0, GOLD, 'Calibri'), run(zh, 26.0, INK, 'KaiTi'), run('    ' + vi, 15.0, BROWN, 'Calibri')], 'al': 'l'})
    return s


def bo_thu(rows, rads, rads_py, question, note):
    """rows = [(chữ, 'bộ + phần', '→ pinyin')] ×4 (theo SBT 小语讲堂 · 汉字)"""
    s = T2(81)
    txt_els = sorted([e for e in s['els'] if e.get('tx') and 24 <= e['y'] < 70 and e['x'] < 64], key=lambda e: (round(e['y']), e['x']))
    by_row = {}
    for e in txt_els: by_row.setdefault(round(e['y']), []).append(e)
    rws = sorted(by_row.items())
    for k, (yk, es) in enumerate(rws):
        es.sort(key=lambda e: e['x'])
        if k >= len(rows):
            remove(s, [e['id'] for e in es]); continue
        a, b, c = rows[k]
        vals = [a, b, c] if len(es) == 3 else [b, c]
        for e, v in zip(es, vals): e['tx']['p'][0]['runs'][0]['t'] = v
    for e in s['els']:
        t = text_of(e)
        if t.startswith('?|'): e['tx']['p'][1]['runs'][0]['t'] = question
        elif t == '讠  口': set_text(e, rads)
        elif t.startswith('yánzìpáng'): set_text(e, rads_py)
        elif t.startswith('讠:'): set_text(e, note)
    return s


def culture(title, lines_zh, vi):
    s = base(title, 'kw', tabs=False)
    s['els'].append(BOX(4.5, 17.0, 91.0, 72.0, CREAM, '#e6d3a6', 0.05, n='Khung'))
    pys = []
    for k, z in enumerate(lines_zh):
        e, p = sent(s, 7.0, 24.0 + k * 13.0, 86.0, z, sz=32.0, pysz=17.0); pys += p
    v = T(7.0, 26.0 + len(lines_zh) * 13.0, 86.0, 22.0, vi, 22.0, BROWN, 'Calibri', hid=True, n='Nghĩa')
    s['els'].append(v); s['steps'] = [show(v['id'])]
    add_reveal(s, pys, [v['id']])
    return s


def tong_ket(g1, g2, grams, lab1='Phần 1', lab2='Phần 2', proper=' '):
    """grams = [(cấu trúc, ví dụ)] ×3"""
    s = T2(95)
    keys = [('Đại từ/N chỉ người + 们', '同学们好！'), ('S + 也 + V', '我也是学生。'), ('……，你呢？', '我是中国人，你呢？')]
    rep = {}
    for (a, b), (c, d) in zip(keys, grams): rep[a] = c; rep[b] = d
    for e in s['els']:
        t = text_of(e)
        if t.startswith('同学 · 们'): set_text(e, ' · '.join(g1))
        elif t.startswith('他 · 认识'): set_text(e, ' · '.join(g2))
        elif t.startswith('刘明 · 美国'): set_text(e, proper)
        elif t == 'Danh từ riêng': set_text(e, 'Danh từ riêng' if proper.strip() else ' ')
        elif t in rep:
            set_text(e, rep[t])
            if t in [k[0] for k in keys]:  # công thức: đậm, đỏ
                z = fit_sz(rep[t], e['tx']['p'][0]['runs'][0]['sz'], e['w'] - 2.5, 14)
                for r in e['tx']['p'][0]['runs']: r.update(c=RED, b=1, sz=min(r['sz'], z))
        elif t == 'Bài khóa 1': set_text(e, lab1)
        elif t == 'Bài khóa 2': set_text(e, lab2)
    return s


def btvn_slide(lines):
    s = T2(98)
    for e in s['els']:
        t = text_of(e)
        if t.startswith('BTVN · Buổi'): set_text(e, f'BTVN · Bài {KEY}')
        elif t.startswith('BTVN BUỔI'): set_text(e, f'BTVN · BÀI {KEY}')
        elif t.startswith('★'):
            r0 = e['tx']['p'][1]['runs'][0] if len(e['tx']['p']) > 1 else e['tx']['p'][0]['runs'][0]
            h0 = e['tx']['p'][0]['runs'][0]
            e['tx']['p'] = [{'runs': [dict(h0 if x[0] in '★☆' else r0, t=x)], 'al': 'l'} for x in lines]
    return s


def tam_biet(next_txt):
    s = T2(99)
    for e in s['els']:
        t = text_of(e)
        if t.startswith('Tan học'): set_text(e, next_txt)
        if t == '下课！老师，再见！': e['tx']['p'][0]['runs'][0]['sz'] = 54.0
        if t.startswith('Xiàkè'): e['tx']['p'][0]['runs'][0]['sz'] = 22.0
        if e.get('img', '').endswith('48862305b5.webp'): e['img'] = M + 'cau-dong-luc.webp'; e.update(fit_img(CB + e['img'], 8.9, 48.6, 82.1, 13.1))
        elif e.get('img', '').endswith('5d4a76bebc.webp'): e['img'] = M + 'cau-dong-luc-vi.webp'; e.update(fit_img(CB + e['img'], 24.9, 62.4, 50.2, 8.4))
    return s


def table_slide(title, label, ins, head, rows, tab='sc'):
    """bảng (vd 热身 2: điều tra), cột cuối ẩn, bấm hiện từng dòng"""
    s = base(title, tab, tabs=False); instr(s, label, ins)
    n = len(head); ws = ([10.0, 36.0, 44.0] if not head[0] else [24.0, 28.0, 38.0])[:n]; x0 = (100 - sum(ws)) / 2; y = 27.5; rh = min(12.0, 54.0 / len(rows)); zs = 36.0 if max(tw(c, 1) for r in rows for c in r) < 5 and rh > 9 else (32.0 if max(len(c) for r in rows for c in r) < 4 and rh > 7 else 24.0)  # cô dặn 28/12/2026: chữ trong bảng to
    for j, h in enumerate(head):
        s['els'].append(BOX(x0 + sum(ws[:j]), y, ws[j], 8.0, LGOLD, '#d9c08a', 0.0, lw=0.1))
        s['els'].append(T(x0 + sum(ws[:j]) + 0.6, y, ws[j] - 1.2, 8.0, [[run(h, 22.0, BROWN2, 'Calibri', b=1)]], al='ctr', wrap=False))
    for i, r in enumerate(rows):
        yy = y + 8.0 + i * rh
        for j, c in enumerate(r):
            s['els'].append(BOX(x0 + sum(ws[:j]), yy, ws[j], rh, '#ffffff' if i % 2 else CREAM, '#d9c08a', 0.0, lw=0.1))
            f = 'KaiTi' if re.search('[一-鿿]', c) and j else 'Calibri'
            e = T(x0 + sum(ws[:j]) + 0.6, yy, ws[j] - 1.2, rh, [[run(x, zs if f == 'KaiTi' else 20.0, INK, f)] for x in c.split('|')], al='ctr', hid=(j == n - 1))
            s['els'].append(e)
            if j == n - 1: s['steps'].append(show(e['id']))
    return s


# ---------- hàm slide mới theo quy định 21/12/2026 (tách từ dung_slides_hsk1_bai7.py) ----------
def vd_slide(title, rows):
    """Ngữ pháp bước 1 — ví dụ dẫn dắt: câu + pinyin hiện sẵn, trọng điểm tô đỏ; bấm hiện nghĩa từng câu."""
    s = base(title, 'yf')
    instr(s, '看一看', 'Đọc và quan sát các ví dụ.')
    n = len(rows); top = 27.0; step = (88.0 - top) / n
    for k, (zh, hl, vi) in enumerate(rows):
        y = top + k * step
        sz = fit_sz(zh, 36.0, 57.0, 24)
        e, pys = sent(s, 7.4, y + step / 2 - 3.2, 57.0, zh, sz=sz, hl=hl, hlc=RED, pysz=19.0)
        v = T(65.0, y + step / 2 - 3.2, 31.0, Y(sz * 1.3), vi, 19.0, BROWN, 'Calibri', 'r', hid=True, n='Nghĩa')
        s['els'].append(v); s['steps'].append(show(v['id']))
        if k < n - 1: s['els'].append(LINE(4.5, y + step - 0.6, 91.0))
    return s


def _mr_to(s, img, rows, note):
    """HSK 2 (cô chốt 22/12/2026): chữ to, cân đối, HSK 2 KHÔNG nghĩa tiếng Việt (HSK 1 có), công thức in đậm màu đỏ ở dưới"""
    H = 62.0 if note else 72.0; y = 18.5; rh = H / len(rows)
    s['els'].append(IMG(M + img, 4.0, y, 33.0, H - 2.0, n='Ảnh'))
    N = lambda p, m: p if NO_PY else p + '   ' + m
    ps = 24.0
    while ps > 17 and max(X(tw(h, 32.0) + tw('   ' + N(p, m), ps)) for h, p, m, _ in rows) > 53.0: ps -= 1
    hs = min(fit_sz(h, 46.0, 53.0 - X(tw('   ' + N(p, m), ps)), 26) for h, p, m, _ in rows)
    es = min(fit_sz(ex, 36.0, 54.0, 26) for *_, ex in rows)
    for h, p, m, ex in rows:
        s['els'].append(BOX(39.0, y, 57.0, rh - 2.0, CREAM, '#e6d3a6', 0.12, n='Khung ' + h))
        t = T(40.8, y, 55.0, rh - 2.0, [[run(h, hs, INK, 'KaiTi'), run('   ' + p, ps, BROWN2, 'Calibri')] + ([] if NO_PY else [run('   ' + m, ps, INK, 'Calibri')]), [run(ex, es, GOLD, 'KaiTi')]], hid=True, wrap=False, n='Từ ' + h)
        s['els'].append(t); s['steps'].append(show(t['id'])); y += rh
    if note:
        s['els'].append(BOX(4.0, 81.5, 88.0, 9.5, LGOLD, None, 0.3, n='Công thức'))
        s['els'].append(T(5.0, 81.5, 86.0, 9.5, [[run(x, fit_sz(note, 32.0, 84.0, 22), RED, 'KaiTi' if re.search('[一-鿿…]', x) else 'Calibri', b=1) for x in re.split('([一-鿿…]+)', note) if x]], al='ctr', n='Công thức chữ'))
    return s


def mr_slide(title, img, rows, note=None):
    """Mở rộng ngay sau từ: ảnh bên trái, mỗi dòng (chữ, pinyin, nghĩa, ví dụ) bấm hiện lần lượt."""
    s = base(title, 'sc')
    return _mr_to(s, img, rows, note)


def fill_multi(title, label, ins, opts, items, grammar=False, bd=1):
    """Điền từ nhiều chỗ trống: items = [[chữ, đáp án, chữ, đáp án, chữ…]]; đáp án hiện trong chỗ trống theo cú bấm (mỗi câu một bấm)."""
    s = base(title, 'sc', tabs=False)
    instr(s, label, ins)
    x = 6.8
    for k, o in enumerate(opts):
        lab = f'{"ABCDEFG"[k]}  {o}'; w = X(tw(lab, 27.0) + 26)
        s['els'] += [BOX(x, 27.6, w, 8.2, CREAM, GOLD, 0.5, n='Lựa chọn'), T(x, 27.6, w, 8.2, [[run(lab, 27.0, GOLD, 'KaiTi')]], al='ctr')]
        x += w + 1.8
    nl = sum(1 + segs.count('|') for segs in items); top = 39.5 if opts else 30.0; step = min(12.5, (93.0 - top) / nl); sz = 32.0
    y = top - step
    for k, segs in enumerate(items):
        y += step
        s['els'].append(T(6.8, y, 5.3, 9.0, f'{k + bd}.', sz, GOLD, 'Calibri', n='Số'))
        xa = 12.1; ids = []
        for j, t in enumerate(segs):
            if t == '|': y += step; xa = 12.1; continue  # xuống dòng (ở vị trí chữ)
            if j % 2 == 0:
                if t: s['els'].append(T(xa, y, X(tw(t, sz)) + 0.4, 9.0, [[run(t, sz, INK, 'KaiTi')]], wrap=False)); xa += X(tw(t, sz)) + 0.4
            else:
                bw = max(X(tw(t, sz)) + 3.0, 7.0)
                s['els'].append(LINE(xa, y + 7.7, bw, BROWN, 'Chỗ trống'))
                e = T(xa, y, bw, 9.0, [[run(t, sz, RED, 'KaiTi')]], al='ctr', hid=True, wrap=False, n='Đáp án')
                s['els'].append(e); ids.append(e['id']); xa += bw
        s['steps'].append(show(*ids))
    if grammar: corner_label(s)
    return s


def np_(name, rows):
    """Ngữ pháp (cô chốt 21/12/2026): CHỈ slide ví dụ, không slide câu hỏi."""
    return vd_slide(f'Ngữ pháp · {name} · Ví dụ', rows)


def nghe_chon(title, items, audio, label='听后选择', ins='Nghe hội thoại hai lần, chọn đáp án đúng.', chu=True):
    """Bài nghe chọn đáp án của sách (A/B/C): bấm khoanh đáp án; nút Nghe bài khóa ở góc."""
    s = choice_slide(title, label, ins, [(q, [f'{"ABC"[j]}  {o}' for j, o in enumerate(opts)] if chu else opts, ok, '') for q, opts, ok in items], below=True)
    b = copy.deepcopy([e for e in B1[55]['els'] if e['n'] == 'Nghe bài khóa'][0]); b['id'] = 'ngbk'; b['audio'] = audio
    s['els'].append(b); s.setdefault('trg', {})['ngbk'] = [{'id': 'ngbk', 'a': 'play'}]
    return s


def survey_slide(title, label, ins, head, ws, nrow, vd):
    """Khảo sát theo nhóm (课堂活动): bảng trống để cô/học viên điền bằng bút + lời mẫu của sách."""
    s = base(title, 'kw', tabs=False); instr(s, label, ins)
    x0 = (100 - sum(ws)) / 2; y = 28.0
    for j, h_ in enumerate(head):
        x = x0 + sum(ws[:j])
        s['els'] += [BOX(x, y, ws[j], 9.0, LGOLD, '#d9c08a', 0.0, lw=0.1), T(x, y, ws[j], 9.0, [[run(h_ or ' ', 25.0, BROWN2, 'KaiTi', b=1)]], al='ctr', wrap=False)]
        for i in range(nrow):
            yy = y + 9.0 + i * 11.0
            s['els'].append(BOX(x, yy, ws[j], 11.0, '#ffffff' if i % 2 else CREAM, '#d9c08a', 0.0, lw=0.1))
            if j == 0: s['els'].append(T(x, yy, ws[j], 11.0, str(i + 1), 24.0, BROWN2, 'Calibri', 'ctr'))
    yy = y + 9.0 + nrow * 11.0 + 3.0
    s['els'].append(BOX(x0, yy, sum(ws), 4.0 + len(vd) * 6.6, CREAM, '#e6d3a6', 0.1, n='Khung mẫu'))
    for k, z in enumerate(vd): s['els'].append(T(x0 + 3, yy + 2.0 + k * 6.6, sum(ws) - 6, 6.6, [[run(z, 28.0, INK, 'KaiTi')]], wrap=False))
    return s


def cover_hsk1(so_zh, ten_zh, ten_vi):
    s = cover(B1, so_zh, ten_zh, ten_vi)
    for e in s['els']:
        if e['n'] == 'Tên sách': set_text(e, '新HSK教程')
        elif e['n'] == 'Tên tập': set_text(e, '一级 · HSK 1')
        elif e['n'] == 'Tên sách tiếng Việt': set_text(e, 'Giáo trình New HSK 1')
    return s


def cover_hsk3(so_zh, ten_zh, ten_vi):
    s = cover(B1, so_zh, ten_zh, ten_vi)
    for e in s['els']:
        if e['n'] == 'Tên sách': set_text(e, '新HSK教程')
        elif e['n'] == 'Tên tập': set_text(e, '三级 · HSK 3')
        elif e['n'] == 'Tên sách tiếng Việt': set_text(e, 'Giáo trình New HSK 3')
    return s


# ===== mẫu slide cô chốt 24/12/2026 (Bài 5 Boya), dùng cho mọi bài =====
def loa(s, x, y, au):
    lo = copy.deepcopy(next(e for e in B1[8]['els'] if e['id'] == '26')); lo.update(id=nid('loa'), n='Loa', x=x, y=y, audio=M + f'w-{au}.mp3')
    s['els'].append(lo); s.setdefault('trg', {})[lo['id']] = [{'id': lo['id'], 'a': 'play'}]


def trai_nghia(title, items, cong_thuc):
    """Mở rộng từ trái nghĩa (cô yêu cầu 24/12/2026): 2 thẻ to, chữ + bút thuận + mặt cười/buồn hiện sẵn → bấm pinyin + nghĩa → ví dụ. items = [(chữ, pinyin, nghĩa, ảnh, âm, ví dụ, nghĩa ví dụ)]"""
    s = base(title, 'sc'); s['steps'] = []; w = 44.0
    for k, (h, p, vi, img, au, vd, vvi) in enumerate(items):
        x = 4.0 + k * 48.0
        s['els'] += [BOX(x, 17.5, w, 63.5, CREAM, '#e6d3a6', 0.06, n='Thẻ ' + h), T(x + 1.5, 19.5, 14.0 if len(h) == 1 else 28.0, 20.5, h, 82.0, INK, 'KaiTi', 'ctr', wrap=False, n='Chữ ' + h),
                     *([{'id': nid('g'), 'n': 'Bút thuận ' + h, 'x': x + 17.0, 'y': 19.8, 'w': 11.2, 'h': 19.9, 'img': gif_name(h)}] if len(h) == 1 else []), IMG(M + img, x + 30.6, 19.8, 11.5, 19.9, n='Hình ' + h)]
        a = T(x, 42.0, w, 8.5, [[run(p, 33.0, BROWN2, 'Calibri'), run('   ' + vi, 33.0, INK, 'Calibri')]], al='ctr', hid=True, n='Pinyin + nghĩa')
        s['els'].append(a); loa(s, x + w - 5.4, 43.4, au)
        cw = X(tw(vd, 37.0)) + 0.6; e, pys = sent(s, x + (w - cw) / 2, 61.5, cw, vd, sz=37.0, hl=[h], hlc=RED, pysz=20.0, hid=True)
        v = T(x, 72.0, w, 6.5, vvi, 22.0, BROWN, 'Calibri', 'ctr', hid=True, n='Nghĩa ví dụ'); s['els'].append(v)
        s['steps'] += [show(a['id']), show(e['id'], *pys, v['id'])]
    s['els'] += [T(47.0, 44.0, 6.0, 9.0, '↔', 40.0, RED, 'Calibri', 'ctr', b=True, n='Trái nghĩa'),
                 BOX(4.0, 83.0, 84.0, 7.5, LGOLD, None, 0.3, n='Thanh công thức'), T(4.0, 83.0, 84.0, 7.5, [[run(cong_thuc, 25.0, RED, 'KaiTi', b=1)]], al='ctr', n='Công thức')]
    return s


def dong_nghia(title, h, p, vi, img, au, vds, cong_thuc):
    """Mở rộng từ đồng nghĩa: ảnh to bên trái; chữ + bút thuận hiện sẵn → bấm pinyin + nghĩa → từng ví dụ. vds = [(câu, nghĩa)]"""
    s = base(title, 'sc'); s['steps'] = []; x = 50.5; w = 45.5
    s['els'].append(IMG(M + img, 4.0, 18.0, 44.5, 62.5, n='Hình ' + h))
    s['els'].append(T(x, 18.0, 20.0, 15.0, h, 60.0, INK, 'KaiTi', 'l', wrap=False, n='Chữ ' + h))
    for k, c in enumerate(h): s['els'].append({'id': nid('g'), 'n': 'Bút thuận ' + c, 'x': x + 20.6 + k * 8.4, 'y': 18.4, 'w': 7.9, 'h': 14.0, 'img': gif_name(c)})
    a = T(x, 35.0, w - 6, 8.0, [[run(p, 31.0, BROWN2, 'Calibri'), run('   ' + vi, 31.0, INK, 'Calibri')]], hid=True, n='Pinyin + nghĩa'); s['els'].append(a); s['steps'].append(show(a['id'])); loa(s, x + w - 4.6, 36.2, au)
    for k, (vd, vvi) in enumerate(vds):
        y = 50.5 + k * 17.5; e, pys = sent(s, x, y, w, vd, sz=33.0, hl=[h], hlc=RED, pysz=18.0, hid=True)
        v = T(x, y + 7.6, w, 5.0, vvi, 20.0, BROWN, 'Calibri', hid=True, n='Nghĩa ví dụ'); s['els'].append(v); s['steps'].append(show(e['id'], *pys, v['id']))
    s['els'] += [BOX(4.0, 83.0, 84.0, 7.5, LGOLD, None, 0.3, n='Thanh công thức'), T(4.0, 83.0, 84.0, 7.5, [[run(cong_thuc, 25.0, RED, 'KaiTi', b=1)]], al='ctr', n='Công thức')]
    return s


def bien_hieu(title, items, cong_thuc):
    """Mở rộng 男 / 女: biển hiệu to bên trái mỗi thẻ, chữ + bút thuận hiện sẵn → bấm pinyin + nghĩa → ví dụ. items như trai_nghia"""
    s = base(title, 'sc'); s['steps'] = []; w = 45.0
    for k, (h, p, vi, img, au, vd, vvi) in enumerate(items):
        x = 4.0 + k * 47.0; x2 = x + 17.6; w2 = w - 18.4
        s['els'] += [BOX(x, 17.5, w, 63.5, CREAM, '#e6d3a6', 0.06, n='Thẻ ' + h), IMG(M + img, x + 1.0, 20.0, 16.0, 58.5, n='Biển ' + h), T(x2, 20.0, 12.5, 20.0, h, 80.0, INK, 'KaiTi', 'ctr', n='Chữ ' + h),
                     {'id': nid('g'), 'n': 'Bút thuận ' + h, 'x': x2 + 13.6, 'y': 20.2, 'w': 11.2, 'h': 19.9, 'img': gif_name(h)}]
        a = T(x2, 42.5, w2 - 5.0, 8.5, [[run(p, 31.0, BROWN2, 'Calibri'), run('   ' + vi, 31.0, INK, 'Calibri')]], al='ctr', hid=True, n='Pinyin + nghĩa')
        s['els'].append(a); loa(s, x + w - 5.4, 43.9, au)
        cw = X(tw(vd, 29.0)) + 0.6; e, pys = sent(s, x2 + (w2 - cw) / 2, 61.0, cw, vd, sz=29.0, hl=[h], hlc=RED, pysz=15.0, hid=True)
        v = T(x2, 69.5, w2, 8.5, vvi, 18.0, BROWN, 'Calibri', 'ctr', hid=True, n='Nghĩa ví dụ'); s['els'].append(v)
        s['steps'] += [show(a['id']), show(e['id'], *pys, v['id'])]
    s['els'] += [BOX(4.0, 83.0, 84.0, 7.5, LGOLD, None, 0.3, n='Thanh công thức'), T(4.0, 83.0, 84.0, 7.5, [[run(cong_thuc, 25.0, RED, 'KaiTi', b=1)]], al='ctr', n='Công thức')]
    return s


def dat_vi_tri(title, items):
    """Đặt từ vào chỗ đúng (cô chốt 24/12/2026): bấm → khoanh đỏ ngay vị trí A/B/C/D TRONG câu, không có hàng đáp án. items = [(từ, câu có chữ A–D, vị trí đúng)]"""
    s = base(title, 'sc', tabs=False); instr(s, '选择位置', 'Từ trong ngoặc đặt ở vị trí A, B, C hay D?'); s['steps'] = []; sz = 33.0; lw = 4.8; step = 64.0 / len(items)
    for k, (tu, cau, dung) in enumerate(items):
        y = 28.0 + k * step; s['els'].append(BOX(4.0, y, 92.0, step - 2.4, CREAM, '#e6d3a6', 0.12, n=f'Khung câu {k + 1}')); y += (step - 2.4 - 9.0) / 2
        s['els'].append(T(5.2, y, 4.0, 9.0, f'{k + 1}.', 30.0, GOLD, 'Calibri', n='Số')); x = 9.4
        s['els'].append(T(x, y, X(tw(f'（{tu}）', sz)) + 0.4, 9.0, [[run(f'（{tu}）', sz, RED, 'KaiTi')]], wrap=False, n='Từ cho sẵn')); x += X(tw(f'（{tu}）', sz)) + 0.4
        for m in re.findall('[A-D]|[^A-D]+', cau):
            if m in 'ABCD':
                s['els'].append(T(x, y, lw, 9.0, m, 32.0, GOLD, 'Calibri', 'ctr', b=True, wrap=False, n='Vị trí ' + m))
                if m == dung:
                    c = {'id': nid('c'), 'n': 'Khoanh đáp án', 'x': x + 0.2, 'y': y + 0.23, 'w': lw - 0.4, 'h': (lw - 0.4) * 16 / 9, 'g': 'ellipse', 'ln': {'c': RED, 'w': 0.5, 'd': None}, 'hid': 1}
                    s['els'].append(c); s['steps'].append(show(c['id']))
                x += lw
            else: s['els'].append(T(x, y, X(tw(m, sz)) + 0.2, 9.0, [[run(m, sz, INK, 'KaiTi')]], wrap=False, n='Câu')); x += X(tw(m, sz)) + 0.2
        assert x < 96, (cau, x)
    corner_label(s); return s


def tranh_thoai(title, label, ins, img, lines):
    """看图说话 dạng HỘI THOẠI (HSK 3): tranh to bên trái, lời thoại bên phải. lines = [(người, [chữ, đáp án, chữ, đáp án…])]; '|' ở vị trí đáp án = xuống dòng; bấm hiện đáp án từng lời."""
    s = base(title, 'sc', tabs=False); instr(s, label, ins)
    s['els'] += [BOX(4.0, 27.0, 34.0, 63.0, CREAM, '#e6d3a6', 0.05, n='Khung tranh'), IMG(M + img, 5.0, 28.5, 32.0, 60.0, n='Tranh')]
    n = sum(1 + segs[1::2].count('|') for _, segs in lines); rh = min(12.0, 62.0 / n); x0 = 41.0; W = 55.0; sz = 33.0
    def rong(segs):
        w, best = 0, 0
        for j, t in enumerate(segs):
            if j % 2 and t == '|': best = max(best, w); w = 0
            else: w += X(tw(t, sz)) + (3.0 if j % 2 else 0.4)
        return max(best, w)
    while sz > 22 and max(rong(g) for _, g in lines) > W - 5.0: sz -= 0.5
    y = 27.0 + (63.0 - n * rh) / 2
    for ai, segs in lines:
        s['els'].append(T(x0, y, 5.0, 9.0, ai + '：', sz, GOLD, 'KaiTi', n='Người nói', wrap=False)); xa = x0 + 5.0; ids = []
        for j, t in enumerate(segs):
            if j % 2 and t == '|': y += rh; xa = x0 + 5.0; continue
            if not t: continue
            if j % 2 == 0: s['els'].append(T(xa, y, X(tw(t, sz)) + 0.4, 9.0, [[run(t, sz, INK, 'KaiTi')]], wrap=False)); xa += X(tw(t, sz)) + 0.4
            else:
                bw = X(tw(t, sz)) + 3.0; s['els'].append(LINE(xa, y + 7.7, bw, BROWN, 'Chỗ trống'))
                e = T(xa, y, bw, 9.0, [[run(t, sz, RED, 'KaiTi')]], al='ctr', hid=True, wrap=False, n='Đáp án'); s['els'].append(e); ids.append(e['id']); xa += bw
        if ids: s['steps'].append(show(*ids))
        y += rh
    return s


def grid_slide(title, cells, cols, note=None, zsz=34.0):
    """Lưới từ: chữ Hán + pinyin hiện sẵn, bấm hiện nghĩa tiếng Việt; ô tự to theo số hàng. note = công thức (đậm, đỏ)."""
    s = base(title, 'sc')
    rows_ = (len(cells) + cols - 1) // cols; G = 1.8
    W = (91.0 - (cols - 1) * G) / cols; H = min(30.0, (64.0 - (rows_ - 1) * G) / rows_); k_ = min(1.45, max(1.0, H / 19.0))
    zs = min(fit_sz(z, zsz * k_, W - 1.5, 20) for z, _, _ in cells); ps = min([19.0 * k_] + [fit_sz(p, 19.0 * k_, W - 1.0, 14) for _, p, _ in cells]); vs = min([18.0 * k_] + [fit_sz(v, 18.0 * k_, W - 1.0, 13) for _, _, v in cells])
    ids = []
    for k, (zh, py_, vi) in enumerate(cells):
        r, c = divmod(k, cols); x = 4.5 + c * (W + G); y = 18.5 + r * (H + G)
        s['els'].append(BOX(x, y, W, H, CREAM if (r + c) % 2 == 0 else '#ffffff', '#e6d3a6', 0.12, n='Ô ' + zh))
        s['els'].append(T(x, y + H * 0.04, W, H * 0.26, [[run(py_, ps, BROWN2, 'Calibri')]], al='ctr', wrap=False, n='Pinyin'))
        s['els'].append(T(x, y + H * 0.29, W, H * 0.42, [[run(zh, zs, INK, 'KaiTi')]], al='ctr', wrap=False, n='Chữ'))
        v = T(x, y + H * 0.70, W, H * 0.27, [[run(vi, vs, BROWN, 'Calibri')]], al='ctr', hid=True, wrap=False, n='Nghĩa')
        s['els'].append(v); ids.append(v['id'])
    s['steps'] = [show(*ids)]
    if note:
        b = BOX(4.5, 84.0, 87.0, 8.0, LGOLD, None, 0.3, hid=True, n='Công thức')
        t = T(5.5, 84.0, 85.0, 8.0, [[run(x, fit_sz(note, 28.0, 83.0, 17), RED, 'KaiTi' if re.search('[一-鿿…]', x) else 'Calibri', b=1) for x in re.split('([一-鿿…]+)', note) if x]], al='ctr', hid=True)
        s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id']))
    return s


def deco(rel, x, y, w, h, n='Trang trí', valign='ctr'):
    e = IMG(rel, x, y, w, h, n=n); e.update(fit_img(CB + rel, x, y, w, h, valign=valign)); return e


def dung_khong(cau, title='Ngữ pháp · Đúng hay sai?', hoi='这个句子对吗？', vi='Câu này có đúng không?'):
    """một câu thật to để học viên tự suy nghĩ trước khi xem quy tắc; KHÔNG có đáp án trên slide"""
    s = base(title, 'yf'); s['els'] += [BOX(8.0, 25.0, 84.0, 34.0, CREAM, GOLD, 0.12, n='Khung'), T(9.0, 25.0, 82.0, 34.0, [[run(cau, fit_sz(cau, 76.0, 78.0, 40), INK, 'KaiTi')]], al='ctr', wrap=False, n='Câu'),
                                        T(8.0, 65.0, 84.0, 11.0, [[run(hoi, 44.0, RED, 'KaiTi')]], al='ctr', wrap=False, n='Câu hỏi'), T(8.0, 77.0, 84.0, 7.0, [[run(vi, 26.0, BROWN, 'Calibri')]], al='ctr', wrap=False, n='Nghĩa câu hỏi')]
    s['steps'] = []; return s


def phuong_huong(title, cells, cols=4):
    """tổng kết vị trí, phương hướng: ô = (ảnh, chữ, pinyin, nghĩa); tranh hiện sẵn, bấm hiện từng từ"""
    s = base(title, 'sc', tabs=False); s['steps'] = []; G = 1.4; r_ = -(-len(cells) // cols); W = (93.0 - (cols - 1) * G) / cols; H = (74.0 - (r_ - 1) * G) / r_
    for k, (img, zh, p, vi) in enumerate(cells):
        d, c = divmod(k, cols); x = 3.5 + c * (W + G); y = 16.5 + d * (H + G); a = W * .5
        t = T(x + a, y + .6, W - a - .3, H - 1.2, [[run(z, 32.0 if len(zh) < 4 else 26.0, INK, 'KaiTi')] for z in zh.split('|')] + [[run(z, min(19.0, fit_sz(z, 19.0, W - a - .8, 12)), BROWN2, 'Calibri')] for z in p.split('|')] + [[run(vi, fit_sz(vi, 18.0, W - a - .8, 11), RED, 'Calibri')]], al='ctr', hid=True, wrap=False, n='Từ ' + zh)
        s['els'] += [BOX(x, y, W, H, CREAM, '#e6d3a6', 0.1, n='Ô'), IMG(M + img, x + .8, y + 1.2, a - .8, H - 2.4, n='Tranh'), t]; s['steps'].append(show(t['id']))
    return s


def con_so(title, cot):
    """văn hóa con số, trang trí kiểu Trung Quốc: cot = [(ảnh, câu chữ Hán, nghĩa)]; bấm hiện từng cột"""
    s = base(title, 'kw', tabs=False); s['steps'] = []; s['bg'] = {'c': '#fdeee2'}
    s['els'] = s['els'] + [deco(M + 'tq-lantern-row.webp', 74.0, 0.0, 26.0, 24.0, valign='t')]
    n = len(cot); w = 21.2; g = (94.0 - n * w) / (n - 1)
    for k, (img, zh, vi) in enumerate(cot):
        x = 3.0 + k * (w + g); s['els'].append(deco(M + img, x, 19.0, w, 45.5, n='Ảnh ' + img)); L_ = zh.split('|')
        b = BOX(x, 66.0, w, 24.0, '#fffaf0', '#c8322b', 0.1, hid=True, n='Khung chữ'); t = T(x + .4, 66.0, w - .8, 24.0, [[run(z, min(fit_sz(q, 29.0, w - 1.6, 16) for q in L_), INK, 'KaiTi')] for z in L_] + [[run(vi, 18.0, RED, 'Calibri', b=1)]], al='ctr', hid=True, n='Lời')
        s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id']))
    return s


def nghe_btn(s, audio):
    b = copy.deepcopy([e for e in B1[55]['els'] if e['n'] == 'Nghe bài khóa'][0]); b['id'] = 'ngbk'; b['audio'] = audio
    s['els'].append(b); s.setdefault('trg', {})['ngbk'] = [{'id': 'ngbk', 'a': 'play'}]


def tranh_hoi_thoai(title, label, ins, imgs, lines, ans):
    """Nhìn tranh chọn hội thoại (SBT): 4 tranh A–D ở trên, 4 hội thoại ở dưới; bấm hiện số hội thoại dưới mỗi tranh."""
    s = base(title, 'sc', tabs=False)
    instr(s, label, ins)
    W, G = 21.0, 2.3; x0 = (100 - 4 * W - 3 * G) / 2
    for k, img in enumerate(imgs):
        x = x0 + k * (W + G)
        s['els'].append(BOX(x, 26.5, W, 27.0, '#ffffff', '#e6d3a6', 0.06, n='Khung tranh'))
        s['els'].append(IMG(M + img, x + 0.6, 27.2, W - 1.2, 21.0, n='Tranh ' + 'ABCD'[k]))
        s['els'].append(T(x, 48.0, 7.0, 5.4, 'ABCD'[k], 24.0, GOLD, 'Calibri', 'ctr', b=True, n='Chữ tranh'))
        e = T(x + 7.0, 48.0, W - 7.5, 5.4, [[run('→ ' + str(ans[k]), 24.0, RED, 'Calibri', b=1)]], al='ctr', hid=True, n='Đáp án')
        s['els'].append(e); s['steps'].append(show(e['id']))
    for k, (a, b) in enumerate(lines):
        x = 4.5 + (k % 2) * 46.0; y = 57.0 + (k // 2) * 17.5
        s['els'].append(BOX(x, y, 45.0, 16.0, CREAM, '#e6d3a6', 0.08, n='Khung hội thoại'))
        s['els'].append(T(x + 1.0, y + 0.6, 45.0 - 2, 15.0, [[run(f'{k + 1}.  ', 22.0, GOLD, 'Calibri', b=1), run('A：' + a, 24.0, INK, 'KaiTi')],
                                                         [run('      ', 22.0, INK, 'Calibri'), run('B：' + b, 24.0, INK, 'KaiTi')]], n='Hội thoại'))
    return s


def proper2(h):
    """Tên 3 chữ: chữ chạy xuống hàng dưới bên phải để ô nghĩa đủ rộng."""
    s = proper_slide(h)
    if len(h) != 3: return s
    E = {e['id']: e for e in s['els']}
    x = E['19']['x']; E['19']['w'] = 96.0 - x; E['12']['w'] = 96.0 - E['12']['x']
    E['19']['tx']['p'][0]['runs'][0]['sz'] = fit_sz(V[h][2], 33.0, 96.0 - x - 2, 18)
    gs = [e for e in s['els'] if e['n'].startswith('Bút thuận')]
    for k, g in enumerate(gs): g.update(x=71.0 + k * 8.6, y=36.0, w=8.2, h=14.6)
    return s


def mixruns(t, sz, c=INK):
    out = []
    for part in re.split(r'([一-鿿……，。？！、“”]+)', t):
        if part: out.append(run(part, sz, c, 'KaiTi' if re.search(r'[一-鿿]', part) else 'Calibri'))
    return out


def ext_grid(title, items):
    """Từ vựng mở rộng theo chủ đề, 6 thẻ (3×2): ảnh bên trái, chữ + phiên âm + nghĩa bên phải bấm hiện. items = [(chữ, pinyin, nghĩa, ảnh)]"""
    s = base(title, 'sc'); W, H, G = 29.3, 33.0, 1.6
    hsz = min([38.0] + [(W * 0.52) * 9.6 / tw(h, 1) for h, *_ in items])
    for k, (h, p, m, f) in enumerate(items):
        r, c = divmod(k, 3); x = 4.4 + c * (W + G); y = 18.0 + r * (H + 2.4)
        s['els'] += [BOX(x, y, W, H, CREAM, '#e6d3a6', 0.08, n='Thẻ'), IMG(M + f, x + 0.8, y + 2.5, W * 0.42, H - 5.0, n='Ảnh ' + h)]
        t = T(x + W * 0.45, y, W * 0.54, H, [[run(h, round(hsz, 1), INK, 'KaiTi', b=1)], [run(p, fit_sz(p, 22.0, W * 0.52, 13), BROWN2, 'Calibri')], [run(m, fit_sz(m, 19.0, W * 0.52, 13), INK, 'Calibri')]], al='ctr', hid=True)
        s['els'].append(t); s['steps'].append(show(t['id']))
    return s


def finish(out):
    from bo_ghi_chu_bam import sach; sach(out)   # không ghi “bấm để xem…” (cô chốt 28/12/2026)
    for s_ in out:  # thẻ tên người nói (tên dài) không tràn mép phải
        for e in s_['els']:
            if e['n'].startswith('Tên ') and e['x'] + e['w'] > 99.6:
                dx = e['x'] + e['w'] - 99.6
                for o in s_['els']:  # dời cả bong bóng cùng hàng sang trái
                    if o['x'] >= 40 and o['y'] < e['y'] + e['h'] and o['y'] + o['h'] > e['y'] and o['h'] < 40: o['x'] = round(o['x'] - dx, 2)
    for s in out:
        tabs = sorted([e for e in s['els'] if e['n'] == 'Header tab'], key=lambda e: e['x'])
        on = {TABNAME[k] for e, k in zip(tabs, ('sc', 'yf', 'kw')) if e.get('fill', {}).get('c', '').lower() != '#ffffff'}
        for e in s['els']:
            if e.get('tx'):
                for p in e['tx']['p']:
                    for r in p['runs']:
                        if r.get('t') in TABNAME.values(): r['b'] = 1 if r['t'] in on else None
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
                        if re.fullmatch(r'Bài \d+ · \d+', r.get('t', '')): r['t'] = os.environ.get('YY_LABEL', f'Bài {KEY}') + f' · {k + 1}'
        seen = set()
        for e in s['els']:
            if e['id'] in seen: e['id'] = nid('d')
            seen.add(e['id'])
    import shutil
    BOYA = os.path.join(ROOT, '..', 'yaoyao-shuyuan', 'content', 'boya-1') + '/'
    def src_of(sub, f):
        for d in (MAU + f'media/{sub}/', BOYA + f'media/{sub}/', ROOT + f'content/hsk-1/media/{sub}/', CB + f'media/6/'):
            if os.path.exists(d + f): return d + f
            if os.path.exists(d + f'm{sub}-{f}'): return d + f'm{sub}-{f}'
        return None
    js = json.dumps({'ratio': 16 / 9, 'slides': out}, ensure_ascii=False, separators=(',', ':'))
    bad = 0
    for kind, sub, f in sorted(set(re.findall(r'(media|mau)/?(\d+)/([^"\\]+)', js))):
        if kind == 'media' and sub == KEY:
            if not os.path.exists(CB + M + f): print('!! thiếu tệp', M + f); bad += 1
            continue
        dst = f'm{sub}-{f}'; sp = src_of(sub, f)
        if sp is None: print('!! không tìm thấy', sub, f); bad += 1; continue
        if os.path.abspath(sp) != os.path.abspath(CB + M + dst): shutil.copy(sp, CB + M + dst)
        js = js.replace(f'"{kind}/{sub}/{f}"' if kind == 'media' else f'"mau{sub}/{f}"', f'"{M}{dst}"')
    open(P, 'w').write(js)
    print(os.environ['YY_BOOK_DIR'].split('/')[-1], f'Bài {KEY}:', len(out), 'slide')
    if MISS: print('Chữ đọc bằng pypinyin (kiểm tay):', ' '.join(sorted(MISS)))
