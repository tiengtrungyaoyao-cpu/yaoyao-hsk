"""Phiên âm tự sinh cho HSK 2 (từ Bài 10) và HSK 3: LEX = lex_chung.json (gom từ web Boya) + bảng từ các bài HSK đã làm + THEM (từ đọc sai thì thêm vào đây). py(câu)."""
import json, glob, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from lex_hsk1 import LEX1, bien_dieu, PUNC
LEX = json.load(open(H + '/lex_chung.json')); LEX.update({k: v for k, v in LEX1.items() if k not in LEX})
for f in sorted(glob.glob(H + '/../content/hsk-[123]/*.json')):
    b = os.path.basename(f)[:-5]
    if b.isdigit():
        for v in json.load(open(f)).get('vocab', []):
            h = v['h']
            if len(h) > 1 and re.fullmatch('[一-鿿]+', h): LEX[h] = v['p'].split(' / ')[0]
THEM = {'得': 'de', '还是': 'háishi', '地': 'de', '着': 'zhe', '了': 'le', '还': 'hái', '长': 'cháng', '过': 'guo', '教': 'jiāo', '头': 'tóu', '上课': 'shàng kè', '还没': 'hái méi', '过生日': 'guò shēngrì', '过来': 'guòlai', '过去': 'guòqu',
 '个': 'ge', '一个': 'yí ge', '哪个': 'nǎge', '那个': 'nàge', '这个': 'zhège', '两个': 'liǎng ge', '几个': 'jǐ ge', '每个': 'měi ge', '十个': 'shí ge', '多个': 'duō ge', '准备好': 'zhǔnbèi hǎo', '在做': 'zài zuò', '不想': 'bù xiǎng',
 '好好': 'hǎohāo', '好好看看': 'hǎohāo kànkan', '好好休息': 'hǎohāo xiūxi', '看一看': 'kàn yi kàn', '好不好': 'hǎo bu hǎo', '是不是': 'shì bu shì', '一名': 'yì míng', '第一名': 'dì-yī míng', '桌子上': 'zhuōzi shang', '床上': 'chuáng shang',
 '本子上': 'běnzi shang', '晚上': 'wǎnshang', '早上': 'zǎoshang', '路上': 'lùshang', '身上': 'shēnshang', '车里': 'chē li', '家里': 'jiā li', '教室里': 'jiàoshì li', '小雪': 'Xiǎoxuě', '小明': 'Xiǎomíng', '家月': 'Jiāyuè', '李文': 'Lǐ Wén',
 '白家月': 'Bái Jiāyuè', '王一飞': 'Wáng Yīfēi', '一飞': 'Yīfēi', '王一雪': 'Wáng Yīxuě', '一雪': 'Yīxuě', '杨同乐': 'Yáng Tónglè', '同乐': 'Tónglè', '陈天中': 'Chén Tiānzhōng', '天中': 'Tiānzhōng', '安妮': 'Ānnī', '刘明': 'Liú Míng',
 '刘小雪': 'Liú Xiǎoxuě', '刘小明': 'Liú Xiǎomíng', '王老师': 'Wáng lǎoshī', '北大': 'Běidà', '颐和园': 'Yíhé Yuán', '一点儿': 'yìdiǎnr', '一会儿': 'yíhuìr', '有点儿': 'yǒudiǎnr', '起来': 'qǐlai', '站起来': 'zhàn qǐlai', '听见': 'tīngjiàn',
 '看见': 'kànjiàn', '为': 'wèi', '为什么': 'wèi shénme', '下雨': 'xià yǔ', '下雪': 'xià xuě', '回来': 'huílai', '回去': 'huíqu', '出来': 'chūlai', '出去': 'chūqu', '进来': 'jìnlai', '进去': 'jìnqu', '上来': 'shànglai', '上去': 'shàngqu', '下来': 'xiàlai', '下去': 'xiàqu',
 '开开门': 'kāikai mén', '花': 'huā', '有意思': 'yǒu yìsi', '没意思': 'méi yìsi', '看书': 'kàn shū', '洗手': 'xǐ shǒu', '洗完手': 'xǐwán shǒu', '一次': 'yí cì', '几次': 'jǐ cì', '一起': 'yìqǐ', '不': 'bù', '都': 'dōu', '种': 'zhǒng', '行': 'xíng', '便宜': 'piányi', '觉得': 'juéde', '记得': 'jìde',
 '累了': 'lèi le', '好了': 'hǎo le', '一家': 'yì jiā', '一位': 'yí wèi', '一只': 'yì zhī', '一条': 'yì tiáo', '一杯': 'yì bēi', '一件': 'yí jiàn', '一下': 'yíxià', '一天': 'yì tiān', '一年': 'yì nián', '一声': 'yì shēng', '新年': 'xīnnián', '拿着': 'názhe', '小时候': 'xiǎoshíhou', '时候': 'shíhou', '相': 'xiāng'}
LEX.update(THEM)


def tach(zh):
    out = []; i = 0
    while i < len(zh):
        c = zh[i]
        if not '一' <= c <= '鿿': out.append((c, None)); i += 1; continue
        for L in range(min(7, len(zh) - i), 0, -1):
            w = zh[i:i + L]
            if w in LEX: out.append((w, LEX[w])); break
        else:
            from pypinyin import pinyin, Style
            w = c; L = 1; out.append((c, pinyin(c, style=Style.TONE)[0][0]))
        i += L
    return bien_dieu(out)


def py(zh, cap=True):
    s = ''; first = cap; ends = '。？！'
    for w, p in tach(zh):
        if p is None:
            s = s.rstrip() + PUNC.get(w, w) if w in '，。？！、：；）”…' else s + PUNC.get(w, w)
            if w in '。？！：“': first = True
        else:
            if first: p = p[0].upper() + p[1:]; first = False
            if s and re.search(r'[\w]$', s): s += ' '
            s += p
    return re.sub(r'\s+', ' ', s).strip()
