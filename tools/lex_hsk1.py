"""Từ điển phiên âm HSK 1 dùng chung (gom từ các bài đã kiểm tay) + py(câu) → phiên âm cả câu, giữ dấu câu.
Bài mới có từ mới thì thêm vào LEX1. 不 trước thanh 4 tự đổi thành bú; 一 biến điệu thì ghi cả cụm (一个 yí gè)."""
import re
LEX1 = {
 '太': 'tài',
 '今天': 'jīntiān', '号': 'hào', '月': 'yuè', '日': 'rì', '星期': 'xīngqī', '星期日': 'xīngqīrì', '星期天': 'xīngqītiān', '星期一': 'xīngqīyī', '星期二': "xīngqī'èr",
 '星期三': 'xīngqīsān', '星期四': 'xīngqīsì', '星期五': 'xīngqīwǔ', '星期六': 'xīngqīliù', '星期几': 'xīngqī jǐ', '休息': 'xiūxi', '会': 'huì', '不会': 'bú huì',
 '会不会': 'huì bu huì', '做饭': 'zuò fàn', '做': 'zuò', '面条儿': 'miàntiáor', '饺子': 'jiǎozi', '一些': 'yìxiē', '菜': 'cài', '下班': 'xiàbān', '新': 'xīn',
 '电脑': 'diànnǎo', '真': 'zhēn', '好看': 'hǎokàn', '喜欢': 'xǐhuan', '它': 'tā', '杨同乐': 'Yáng Tónglè', '同乐': 'Tónglè', '刘明': 'Liú Míng', '王一雪': 'Wáng Yīxuě',
 '王老师': 'Wáng lǎoshī', '九月': 'jiǔ yuè', '十月': 'shí yuè', '五月': 'wǔ yuè', '八号': 'bā hào', '一号': 'yī hào', '几号': 'jǐ hào', '几月': 'jǐ yuè',
 '八日': 'bā rì', '十二岁': "shí'èr suì", '二十岁': 'èrshí suì', '五岁': 'wǔ suì', '十六': 'shíliù', '二十二': "èrshí'èr", '十二': "shí'èr", '不是': 'bú shì',
 '不忙': 'bù máng', '不下班': 'bú xiàbān', '没': 'méi', '还没': 'hái méi', '还': 'hái', '是的': 'shì de', '我们': 'wǒmen', '你们': 'nǐmen', '他们': 'tāmen',
 '同学': 'tóngxué', '中国': 'Zhōngguó', '法国': 'Fǎguó', '中国菜': 'Zhōngguó cài', '这个': 'zhège', '两个': 'liǎng gè', '一个': 'yí gè', '四口人': 'sì kǒu rén',
 '很多': 'hěn duō', '工作': 'gōngzuò', '什么': 'shénme', '谁的': 'shéi de', '谁': 'shéi', '的': 'de', '吗': 'ma', '呢': 'ne', '也': 'yě', '很': 'hěn', '和': 'hé',
 '姐姐': 'jiějie', '妹妹': 'mèimei', '哥哥': 'gēge', '爸爸': 'bàba', '妈妈': 'māma', '老师': 'lǎoshī', '学生': 'xuésheng', '有': 'yǒu', '家': 'jiā', '忙': 'máng',
 '好': 'hǎo', '昨天': 'zuótiān', '明天': 'míngtiān', '上班': 'shàngbān', '旧': 'jiù', '包饺子': 'bāo jiǎozi', '吃饺子': 'chī jiǎozi', '他': 'tā', '她': 'tā',
 '今年': 'jīnnián', '女儿': "nǚ'ér", '儿子': 'érzi', '孩子': 'háizi', '是': 'shì', '你': 'nǐ', '我': 'wǒ', '这': 'zhè', '这是': 'zhè shì', '几': 'jǐ', '大': 'dà',
 '多大': 'duō dà', '一': 'yī', '二': 'èr', '三': 'sān', '四': 'sì', '五': 'wǔ', '六': 'liù', '七': 'qī', '八': 'bā', '九': 'jiǔ', '十': 'shí', '岁': 'suì',
 '个': 'gè', '口': 'kǒu', '人': 'rén', '新同学': 'xīn tóngxué', '新老师': 'xīn lǎoshī', '真忙': 'zhēn máng', '真好': 'zhēn hǎo', '真好看': 'zhēn hǎokàn',
 '很好看': 'hěn hǎokàn', '喜欢它': 'xǐhuan tā', '做菜': 'zuò cài', '会做': 'huì zuò', '想': 'xiǎng', '包子': 'bāozi', '炒饭': 'chǎofàn', '米饭': 'mǐfàn',
 '鸡蛋汤': 'jīdàn tāng', '鸡蛋': 'jīdàn', '汤': 'tāng', '手机': 'shǒujī', '手机号': 'shǒujīhào', '电话': 'diànhuà', '电话号': 'diànhuàhào', '后天': 'hòutiān',
 '去': 'qù', '哪儿': 'nǎr', '这儿': 'zhèr', '那儿': 'nàr', '不想': 'bù xiǎng', '想不想': 'xiǎng bu xiǎng', '超市': 'chāoshì', '买': 'mǎi', '卖': 'mài',
 '东西': 'dōngxi', '些': 'xiē', '这些': 'zhèxiē', '那些': 'nàxiē', '牛奶': 'niúnǎi', '喝': 'hē', '水': 'shuǐ', '吃': 'chī', '晚饭': 'wǎnfàn', '早饭': 'zǎofàn',
 '午饭': 'wǔfàn', '那边': 'nàbiān', '这边': 'zhèbiān', '非常': 'fēicháng', '好吃': 'hǎochī', '好喝': 'hǎohē', '怎么': 'zěnme', '坐': 'zuò', '出租车': 'chūzūchē',
 '公交车': 'gōngjiāochē', '地铁': 'dìtiě', '西安饭店': "Xī'ān Fàndiàn", '西安': "Xī'ān", '北京': 'Běijīng', '家月': 'Jiāyuè', '白家月': 'Bái Jiāyuè', '李文': 'Lǐ Wén',
 '陈天中': 'Chén Tiānzhōng', '刘小雪': 'Liú Xiǎoxuě', '刘小明': 'Liú Xiǎomíng', '好的': 'hǎo de', '多少': 'duōshao', '不': 'bù', '没有': 'méiyǒu', '您': 'nín',
 '朋友': 'péngyou', '天安门': "Tiān'ānmén", '吃饭': 'chī fàn', '买菜': 'mǎi cài', '去超市': 'qù chāoshì', '做晚饭': 'zuò wǎnfàn', '十月一号': 'shí yuè yī hào',
 '谢谢': 'xièxie', '现在': 'xiànzài', '点': 'diǎn', '几点': 'jǐ diǎn', '早上': 'zǎoshang', '早上好': 'zǎoshang hǎo', '上午': 'shàngwǔ', '中午': 'zhōngwǔ', '分': 'fēn',
 '课': 'kè', '有课': 'yǒu kè', '中文课': 'Zhōngwén kè', '下午': 'xiàwǔ', '见': 'jiàn', '吧': 'ba', '电影院': 'diànyǐngyuàn', '看': 'kàn', '电影': 'diànyǐng',
 '事': 'shì', '有事': 'yǒu shì', '没事': 'méishì', '上课': 'shàngkè', '半': 'bàn', '下课': 'xiàkè', '在': 'zài', '里': 'li', '家里': 'jiā li', '店里': 'diàn li',
 '超市里': 'chāoshì li', '晚上': 'wǎnshang', '医院': 'yīyuàn', '店': 'diàn', '分钟': 'fēnzhōng', '后': 'hòu', '安妮': 'Ānnī', '再见': 'zàijiàn', '两点': 'liǎng diǎn',
 '零': 'líng', '一点': 'yī diǎn', '十分': 'shí fēn', '书': 'shū', '电视': 'diànshì', '书店': 'shūdiàn', '饭店': 'fàndiàn', '高兴': 'gāoxìng', '对': 'duì',
 '是吗': 'shì ma', '喂': 'wèi', '两': 'liǎng', '二十': 'èrshí', '四十': 'sìshí', '五十': 'wǔshí', '十五': 'shíwǔ', '二十一': 'èrshíyī', '十分钟': 'shí fēnzhōng',
 '五分钟': 'wǔ fēnzhōng', '十分钟后': 'shí fēnzhōng hòu', '钟': 'zhōng', '请问': 'qǐngwèn', '叫': 'jiào', '名字': 'míngzi', '对不起': 'duìbuqǐ', '没关系': 'méi guānxi',
 '认识': 'rènshi', '王一飞': 'Wáng Yīfēi', '你好': 'nǐ hǎo', '您好': 'nín hǎo', '大家': 'dàjiā', '大家好': 'dàjiā hǎo', '们': 'men', '不客气': 'bú kèqi',
 '同学们': 'tóngxuémen', '很好': 'hěn hǎo', '不好': 'bù hǎo', '不高兴': 'bù gāoxìng', '也是': 'yě shì', '也很': 'yě hěn', '我们好': 'wǒmen hǎo', '老师好': 'lǎoshī hǎo',
 '你们好': 'nǐmen hǎo', '同学们好': 'tóngxuémen hǎo', '叫什么': 'jiào shénme', '是学生': 'shì xuésheng', '很高兴': 'hěn gāoxìng', '认识你': 'rènshi nǐ', '小语': 'Xiǎoyǔ',
 '阮文安': "Ruǎn Wén'ān", '姓': 'xìng', '名': 'míng', '一飞': 'Yīfēi', '天中': 'Tiānzhōng', '文': 'Wén', '王': 'Wáng', '陈': 'Chén', '白': 'Bái', '李': 'Lǐ',
 '什么名字': 'shénme míngzi', '认识你们': 'rènshi nǐmen', '泰国': 'Tàiguó', '越南': 'Yuènán', '中文': 'Zhōngwén', '女朋友': 'nǚpéngyou', '哪': 'nǎ', '国': 'guó',
 '哪国人': 'nǎ guó rén', '不太': 'bú tài', '她们': 'tāmen', '多': 'duō',
}
LA = set()
PUNC = {'，': ', ', '。': '. ', '？': '? ', '！': '! ', '、': ', ', '：': ': ', '；': '; ', '“': '“', '”': '”', '…': '…', '＿': '＿', '（': ' (', '）': ') '}


def tach(zh, lex=None):
    """tách câu thành [(từ, phiên âm | None nếu là dấu)]"""
    from pypinyin import pinyin, Style
    lex = lex or LEX1; out, i = [], 0
    while i < len(zh):
        c = zh[i]
        if not ('一' <= c <= '鿿'): out.append((c, None)); i += 1; continue
        for n in range(min(7, len(zh) - i), 0, -1):
            w = zh[i:i + n]
            if w in lex or n == 1:
                p = lex.get(w)
                if not p: p = pinyin(w, style=Style.TONE)[0][0]; LA.add(w)
                break
        out.append((w, p)); i += len(w)
    return bien_dieu(out)


def bien_dieu(ws):
    """不 đứng riêng trước âm tiết thanh 4 → bú"""
    for k in range(len(ws) - 1):
        if ws[k][0] == '不' and ws[k][1] and ws[k][1].lower() == 'bù' and ws[k + 1][1]:
            syl = re.match(r'[^aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]*[aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]+', ws[k + 1][1].lower())
            if syl and re.search('[àèìòùǜ]', syl.group()): ws[k] = ('不', ws[k][1].replace('ù', 'ú'))
    return ws


def py(zh, cap=None):
    """phiên âm cả câu; viết hoa đầu câu khi câu có dấu kết thúc (hoặc cap=True)"""
    if cap is None: cap = bool(re.search('[。？！]', zh))
    s = ''; first = cap
    for w, p in tach(zh):
        if p is None:
            s = s.rstrip() + PUNC.get(w, w) if w in '，。？！、：；）' else s + PUNC.get(w, w)
            if w in '。？！' and cap: first = True
            if w in '：“' and cap: first = True
        else:
            if first: p = p[0].upper() + p[1:]; first = False
            if s and re.search(r'[\w]$', s): s += ' '
            elif s.endswith('＿'): s += ' '
            s += p
    s = re.sub(r'([^\s＿“(])(＿+)', r'\1 \2', s)
    return re.sub(r'\s+', ' ', s).replace(' ”', '”').strip()


if __name__ == '__main__':
    for t in ('你好！我不是安妮，我是白家月。', '你叫＿＿名字？', '他不去。他不太忙。', '哪国人', '我＿＿是老师。'): print(t, py(t))
