"""Pinyin theo từ cho câu ví dụ / câu hỏi (đặt pinyin đúng trên từng từ).

    from pinyin_cau import py_words
    py_words('我打算唱一首中文歌。')  ->  [('我','Wǒ'), ('打算','dǎsuàn'), ('唱','chàng'), ('一首','yì shǒu'), ...]

Tách từ bằng jieba, phiên âm bằng pypinyin, có bảng sửa tay (thanh nhẹ theo sách Boya), biến điệu 一 / 不,
儿化 ghép vào âm tiết trước. LUÔN in ra để kiểm tay trước khi dùng.
"""
import re, warnings, logging
warnings.filterwarnings('ignore')
import jieba
jieba.setLogLevel(logging.ERROR)
from pypinyin import pinyin, Style

FIX = {
    '行李': 'xíngli', '收拾': 'shōushi', '熟悉': 'shúxi', '面子': 'miànzi', '时候': 'shíhou', '谢谢': 'xièxie',
    '衣服': 'yīfu', '学生': 'xuésheng', '打算': 'dǎsuàn', '整天': 'zhěng tiān', '有点儿': 'yǒudiǎnr', '空儿': 'kòngr',
    '有空儿': 'yǒu kòngr', '那么': 'nàme', '什么': 'shénme', '怎么样': 'zěnmeyàng', '朋友': 'péngyou', '妹妹': 'mèimei',
    '东西': 'dōngxi', '知道': 'zhīdào', '认识': 'rènshi', '漂亮': 'piàoliang', '一会儿': 'yíhuìr', '饺子': 'jiǎozi',
    '喜欢': 'xǐhuan', '名字': 'míngzi', '地方': 'dìfang', '大卫': 'Dàwèi', '玛丽': 'Mǎlì', '李军': 'Lǐ Jūn',
    '张红': 'Zhāng Hóng', '英文': 'Yīngwén', '中文': 'Zhōngwén', '中国': 'Zhōngguó', '哈尔滨': 'Hā\'ěrbīn',
    '北京': 'Běijīng', '好极了': 'hǎo jí le', '极了': 'jí le', '得': 'de', '还': 'hái', '了': 'le', '着': 'zhe',
    '一下儿': 'yíxiàr', '一点儿': 'yìdiǎnr', '点儿': 'diǎnr', '哪儿': 'nǎr', '那儿': 'nàr', '这儿': 'zhèr',
    '听听': 'tīngting', '看看': 'kànkan', '下周': 'xià zhōu', '下次': 'xià cì', '上网': 'shàng wǎng',
    '没问题': 'méi wèntí', '早就': 'zǎo jiù', '带够': 'dàigòu', '听懂': 'tīngdǒng', '看懂': 'kàndǒng',
    '外衣': 'wàiyī', '房间': 'fángjiān', '音乐': 'yīnyuè', '跳舞': 'tiào wǔ', '包': 'bāo', '风景': 'fēngjǐng',
    '紧张': 'jǐnzhāng', '考试': 'kǎoshì', '校园': 'xiàoyuán', '旅行': 'lǚxíng', '手机': 'shǒujī', '干': 'gàn',
    '唱歌': 'chàng gē', '的话': 'dehuà', '有名': 'yǒumíng', '要': 'yào', '会': 'huì', '为什么': 'wèi shénme',
    '节目': 'jiémù', '表演': 'biǎoyǎn', '准备': 'zhǔnbèi', '联欢会': 'liánhuānhuì', '流行': 'liúxíng',
    '歌曲': 'gēqǔ', '民歌': 'míngē', '歌词': 'gēcí', '发音': 'fāyīn', '标准': 'biāozhǔn', '下载': 'xiàzài',
    '需要': 'xūyào', '半天': 'bàntiān', '好听': 'hǎotīng', '睡觉': 'shuì jiào', '进门': 'jìn mén',
    '觉得': 'juéde', '因为': 'yīnwèi', '所以': 'suǒyǐ', '已经': 'yǐjīng', '正在': 'zhèngzài', '出发': 'chūfā',
    '快要': 'kuàiyào', '先生': 'xiānsheng', '多少': 'duōshao', '告诉': 'gàosu', '休息': 'xiūxi', '舒服': 'shūfu',
    '意思': 'yìsi', '晚上': 'wǎnshang', '早上': 'zǎoshang', '一定': 'yídìng', '一起': 'yìqǐ', '一样': 'yíyàng',
    '一共': 'yígòng', '不客气': 'bú kèqi', '客气': 'kèqi', '电视': 'diànshì', '狗': 'gǒu', '冷': 'lěng',
    '中文歌': 'Zhōngwén gē', '英文歌': 'Yīngwén gē', '一个': 'yí ge', '个': 'ge', '两次': 'liǎng cì', '去过': 'qùguo',
    '过': 'guo', '不了': 'bù le', '一首': 'yì shǒu', '唱得': 'chàng de', '唱歌': 'chàng gē', '这首': 'zhè shǒu', '那首': 'nà shǒu', '哪首': 'nǎ shǒu', '外边': 'wàibian', '里边': 'lǐbian',
}
TONE = {'ā': 1, 'á': 2, 'ǎ': 3, 'à': 4, 'ē': 1, 'é': 2, 'ě': 3, 'è': 4, 'ī': 1, 'í': 2, 'ǐ': 3, 'ì': 4,
        'ō': 1, 'ó': 2, 'ǒ': 3, 'ò': 4, 'ū': 1, 'ú': 2, 'ǔ': 3, 'ù': 4, 'ǖ': 1, 'ǘ': 2, 'ǚ': 3, 'ǜ': 4}
for w in list(FIX):
    if len(w) > 1: jieba.add_word(w)
jieba.del_word('歌唱')
for w in ('唱得', '一首', '没面子', '有空儿', '流行歌曲', '中文歌', '英文歌', '听懂', '带够'):
    jieba.add_word(w)


def tone(sy):
    for c in sy:
        if c in TONE: return TONE[c]
    return 5


def syl(ch):
    return pinyin(ch, style=Style.TONE, heteronym=False)[0][0]


def py_words(s, cap=True):
    """→ [(từ, pinyin)] chỉ các từ chữ Hán (bỏ dấu câu, chữ Latin)."""
    toks = [t for t in jieba.cut(s)]
    # ghép 儿 vào từ trước
    m = []
    for t in toks:
        if t == '儿' and m: m[-1] += t
        else: m.append(t)
    toks = m
    out = []
    flat = []          # (index in out, char, syllable) để xử lý biến điệu 一/不
    for t in toks:
        if not re.search(r'[一-鿿]', t): out.append((t, None)); continue
        if t in FIX:
            out.append((t, FIX[t])); continue
        sy = []
        i = 0
        while i < len(t):
            c = t[i]
            if i + 1 < len(t) and t[i + 1] == '儿':
                sy.append(syl(c) + 'r'); i += 2; continue
            sy.append(syl(c)); i += 1
        out.append((t, sy))
    # biến điệu 一 / 不 (chỉ với từ chưa có trong FIX)
    def next_tone(k, j):
        sy = out[k][1]
        if isinstance(sy, list) and j + 1 < len(sy): return tone(sy[j + 1])
        for kk in range(k + 1, len(out)):
            p = out[kk][1]
            if p is None: return None
            first = p[0] if isinstance(p, list) else p.split()[0]
            return tone(first)
        return None
    for k, (w, sy) in enumerate(out):
        if not isinstance(sy, list): continue
        for j, c in enumerate(w.replace('儿', '') if False else w):
            pass
        chars = [c for c in w if c != '儿']
        for j, c in enumerate(chars):
            if j >= len(sy): break
            nt = next_tone(k, j)
            if c == '一' and nt and not (len(chars) == 1 and nt is None):
                sy[j] = 'yí' if nt == 4 else 'yì'
            if c == '不' and nt == 4: sy[j] = 'bú'
    res = []
    for w, sy in out:
        if sy is None: continue
        p = (' '.join(sy) if len(sy) >= 3 else ''.join(sy)) if isinstance(sy, list) else sy
        res.append((w, p))
    if cap and res:
        w, p = res[0]; res[0] = (w, p[0].upper() + p[1:])
    return res


if __name__ == '__main__':
    import sys
    for s in sys.argv[1:]: print(py_words(s))
