"""HSK 1 · Bài 6 · 你的手机号是多少？ — dựng Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py, sách HSK 1 nên CÓ phiên âm ở ví dụ).
Chưa có PPT vàng của cô cho Bài 6 → dựng từ đầu theo sách (tr.035–042) + PPT bài 6 có sẵn (ảnh) + SBT tr.031–032 (儿化, dấu cách âm, 听读练).
Quy định áp dụng (cô chốt 18/12/2026): không có “Đến lượt bạn”; ngữ pháp quy nạp (ví dụ → câu hỏi → giải thích);
từ mở rộng liên quan đặt “Mở rộng · …” ngay sau từ; bài nói mẫu dài, dùng tối đa từ đã học.
Ví dụ chỉ dùng từ Bài 1–5 + từ đứng trước trong bài (kiểm bằng tools/tu_hsk1.py).
Âm SBT ngữ âm Bài 6 chưa có → slide ngữ âm chưa có nút loa SBT (có tệp media/6/nam-er.mp3, lt-1.mp3, lt-2.mp3 thì nút tự hiện).
Chạy: python3 tools/chuan_bi_hsk1_bai6.py && python3 tools/dung_slides_hsk1_bai6.py"""
import os
os.environ['YY_KEY'] = '6'
os.environ['YY_BOOK_DIR'] = 'content/hsk-1'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk1 import kiem
NO_PY = False  # HSK 1: ví dụ, câu hỏi luôn có pinyin trên từng chữ

LEX.update({
 '手机': 'shǒujī', '手机号': 'shǒujīhào', '电话': 'diànhuà', '电话号': 'diànhuàhào', '号': 'hào', '明天': 'míngtiān', '后天': 'hòutiān', '去': 'qù',
 '哪儿': 'nǎr', '这儿': 'zhèr', '那儿': 'nàr', '想': 'xiǎng', '不想': 'bù xiǎng', '想不想': 'xiǎng bu xiǎng', '超市': 'chāoshì', '买': 'mǎi', '卖': 'mài',
 '东西': 'dōngxi', '些': 'xiē', '一些': 'yìxiē', '这些': 'zhèxiē', '那些': 'nàxiē', '牛奶': 'niúnǎi', '喝': 'hē', '水': 'shuǐ', '吃': 'chī',
 '晚饭': 'wǎnfàn', '早饭': 'zǎofàn', '午饭': 'wǔfàn', '那边': 'nàbiān', '这边': 'zhèbiān', '包子': 'bāozi', '非常': 'fēicháng', '好吃': 'hǎochī',
 '好喝': 'hǎohē', '米饭': 'mǐfàn', '怎么': 'zěnme', '坐': 'zuò', '出租车': 'chūzūchē', '公交车': 'gōngjiāochē', '地铁': 'dìtiě',
 '西安饭店': "Xī'ān Fàndiàn", '西安': "Xī'ān", '北京': 'Běijīng', '家月': 'Jiāyuè', '白家月': 'Bái Jiāyuè', '李文': 'Lǐ Wén', '陈天中': 'Chén Tiānzhōng',
 '王一雪': 'Wáng Yīxuě', '刘明': 'Liú Míng', '刘小雪': 'Liú Xiǎoxuě', '刘小明': 'Liú Xiǎomíng', '杨同乐': 'Yáng Tónglè', '王老师': 'Wáng lǎoshī',
 '还': 'hái', '好的': 'hǎo de', '是的': 'shì de', '我们': 'wǒmen', '你们': 'nǐmen', '他们': 'tāmen', '中国': 'Zhōngguó', '法国': 'Fǎguó',
 '什么': 'shénme', '多少': 'duōshao', '是': 'shì', '的': 'de', '吗': 'ma', '呢': 'ne', '也': 'yě', '很': 'hěn', '和': 'hé', '不': 'bù',
 '我': 'wǒ', '你': 'nǐ', '他': 'tā', '她': 'tā', '这': 'zhè', '这是': 'zhè shì', '谁': 'shéi', '谁的': 'shéi de', '没有': 'méiyǒu',
 '姐姐': 'jiějie', '妹妹': 'mèimei', '哥哥': 'gēge', '爸爸': 'bàba', '妈妈': 'māma', '老师': 'lǎoshī', '学生': 'xuésheng', '家': 'jiā',
 '今天': 'jīntiān', '星期天': 'xīngqītiān', '星期日': 'xīngqīrì', '星期一': 'xīngqīyī', '星期二': "xīngqī'èr", '星期六': 'xīngqīliù', '星期几': 'xīngqī jǐ',
 '几月': 'jǐ yuè', '几号': 'jǐ hào', '休息': 'xiūxi', '会': 'huì', '做饭': 'zuò fàn', '做': 'zuò', '面条儿': 'miàntiáor', '饺子': 'jiǎozi',
 '菜': 'cài', '新': 'xīn', '电脑': 'diànnǎo', '真': 'zhēn', '好看': 'hǎokàn', '喜欢': 'xǐhuan', '大': 'dà', '忙': 'máng', '好': 'hǎo',
 '您': 'nín', '有': 'yǒu', '几': 'jǐ', '口': 'kǒu', '人': 'rén', '个': 'gè', '这个': 'zhège', '工作': 'gōngzuò', '朋友': 'péngyou',
 '十二': "shí'èr", '天安门': "Tiān'ānmén", '女儿': "nǚ'ér", '吃饭': 'chī fàn', '买菜': 'mǎi cài', '去超市': 'qù chāoshì', '做晚饭': 'zuò wǎnfàn',
 '十月一号': 'shí yuè yī hào', '同学': 'tóngxué', '中国菜': 'Zhōngguó cài', '谢谢': 'xièxie', '一个': 'yí gè', '两个': 'liǎng gè',
})
REVIEW_TITLE = 'Ôn tập · 复习 Bài 5'

# ================= TỪ VỰNG (chữ: pinyin, từ loại, nghĩa, âm, bộ thủ, cụm từ, ví dụ, hình) =================
V = {
 '手机': ('shǒujī', 'dt.', 'điện thoại di động', 'shouji', [('手', 'Bộ thủ: tay (手)'), ('木', 'Bộ mộc: cây (机)')], ['我的手机', '新手机'],
         ['这是我的新手机。', '你的手机真好看！'], 'h-shouji.webp'),
 '电话': ('diànhuà', 'dt.', 'điện thoại (máy cố định)', 'dianhua', [('田', 'Bộ điền (电)'), ('讠', 'Bộ ngôn: lời nói (话)')], ['老师的电话'],
         ['这是王老师的电话。', '我姐姐没有电话。'], 'h-dianhua.webp'),
 '号': ('hào', 'dt.', 'số', 'hao', [('口', 'Bộ khẩu: miệng'), ('丂', 'khảo (phần dưới)')], ['手机号', '电话号'],
       ['你的手机号是多少？', '这是我的手机号。'], 'h-hao.webp'),
 '明天': ('míngtiān', 'dt.', 'ngày mai', 'mingtian', [('日', 'Bộ nhật (明)'), ('月', 'Bộ nguyệt (明)')], ['明天休息', '明天星期几'],
         ['明天我休息。', '明天几月几号？'], 'h-mingtian.webp'),
 '去': ('qù', 'đgt.', 'đi', 'qu', [('土', 'Bộ thổ (phần trên)'), ('厶', 'Bộ khư (phần dưới)')], ['去中国', '去老师家'],
       ['明天我去中国。', '你们去老师家吗？'], 'h-qu.webp'),
 '哪儿': ('nǎr', 'đt.', 'đâu, chỗ nào, nơi nào', 'nar', [('口', 'Bộ khẩu (哪)'), ('儿', 'Bộ nhân đi (儿)')], ['去哪儿'],
         ['你去哪儿？', '明天你们去哪儿？'], 'h-nar.webp'),
 '想': ('xiǎng', 'đtnn.', 'muốn', 'xiang', [('木', 'Bộ mộc (相)'), ('心', 'Bộ tâm: tim')], ['想去', '想休息'],
       ['我想去中国。', '我哥哥不想休息。'], 'h-xiang.webp'),
 '超市': ('chāoshì', 'dt.', 'siêu thị', 'chaoshi', [('走', 'Bộ tẩu: đi (超)'), ('巾', 'Bộ cân (市)')], ['去超市'],
         ['我想去超市。', '明天你去超市吗？'], 'h-chaoshi.webp'),
 '买': ('mǎi', 'đgt.', 'mua', 'mai', [('乛', 'nét ngang móc (phần trên)'), ('头', 'chữ 头 (phần dưới)')], ['买菜', '买电脑'],
       ['你想买什么？', '我想买一个新电脑。'], 'h-mai.webp'),
 '东西': ('dōngxi', 'dt.', 'đồ, đồ đạc', 'dongxi', [('一', 'Bộ nhất (东)'), ('西', 'Bộ á (西)')], ['买东西', '我的东西'],
         ['我想去超市买东西。', '这是谁的东西？'], 'h-dongxi.webp'),
 '些': ('xiē', 'lượng.', 'một ít, một vài', 'xie', [('此', 'thử (phần trên)'), ('二', 'Bộ nhị (phần dưới)')], ['一些', '买些东西'],
       ['我想买些东西。', '妈妈会做一些菜。'], 'h-xie.webp'),
 '牛奶': ('niúnǎi', 'dt.', 'sữa (bò)', 'niunai', [('牛', 'Bộ ngưu: trâu bò'), ('女', 'Bộ nữ (奶)')], ['买牛奶', '买些牛奶'],
         ['我想买些牛奶。', '你去超市买牛奶吗？'], 'h-niunai.webp'),
 '吃': ('chī', 'đgt.', 'ăn', 'chi', [('口', 'Bộ khẩu: miệng'), ('乞', 'khất (phần phải)')], ['吃饺子', '吃面条儿'],
       ['你想吃什么？', '我想吃面条儿。'], 'h-chi.webp'),
 '晚饭': ('wǎnfàn', 'dt.', 'bữa tối', 'wanfan', [('日', 'Bộ nhật (晚)'), ('饣', 'Bộ thực: ăn uống (饭)')], ['吃晚饭', '做晚饭'],
         ['妈妈做晚饭。', '星期天我们去哪儿吃晚饭？'], 'h-wanfan.webp'),
 '那边': ('nàbiān', 'đt.', 'bên kia, chỗ đó', 'nabian', [('阝', 'Bộ ấp (那)'), ('辶', 'Bộ sước: đi (边)')], ['那边的超市'],
         ['那边是我家。', '那边的超市很大。'], 'h-nabian.webp'),
 '包子': ('bāozi', 'dt.', 'bánh bao (có nhân)', 'baozi', [('勹', 'Bộ bao: bọc'), ('子', 'Bộ tử: con')], ['吃包子', '买包子'],
         ['我想吃包子。', '妈妈会做包子。'], 'h-baozi.webp'),
 '非常': ('fēicháng', 'phó.', 'rất, vô cùng, cực kỳ', 'feichang', [('非', 'Bộ phi'), ('巾', 'Bộ cân (常)')], ['非常忙', '非常好看'],
         ['今天我非常忙。', '你的手机非常好看！'], 'h-feichang.webp'),
 '好吃': ('hǎochī', 'tt.', 'ngon', 'haochi', [('女', 'Bộ nữ (好)'), ('口', 'Bộ khẩu (吃)')], ['非常好吃', '真好吃'],
         ['那边的包子非常好吃。', '妈妈做的饺子真好吃！'], 'h-haochi.webp'),
 '米饭': ('mǐfàn', 'dt.', 'cơm (cơm trắng)', 'mifan', [('米', 'Bộ mễ: gạo'), ('饣', 'Bộ thực (饭)')], ['吃米饭'],
         ['我想吃米饭。', '我不想吃米饭，我想吃包子。'], 'h-mifan.webp'),
 '怎么': ('zěnme', 'đt.', 'thế nào, bằng cách nào', 'zenme', [('心', 'Bộ tâm (怎)'), ('丿', 'nét phẩy (么)')], ['怎么去', '怎么做'],
         ['我们怎么去？', '饺子怎么做？'], 'h-zenme.webp'),
 '坐': ('zuò', 'đgt.', 'ngồi, đi (xe, tàu…)', 'zuo', [('土', 'Bộ thổ'), ('人', 'Bộ nhân (hai chữ 人)')], [],
       ['老师，您坐！', '你坐，我去做饭。'], 'h-zuo.webp'),
 '出租车': ('chūzūchē', 'dt.', 'xe taxi', 'chuzuche', [('凵', 'Bộ khảm (出)'), ('禾', 'Bộ hòa (租)')], ['坐出租车'],
          ['我们坐出租车去。', '她坐出租车去超市。'], 'h-chuzuche.webp'),
 '西安饭店': ("Xī'ān Fàndiàn", 'dt. riêng', 'nhà hàng Tây An', 'xianfandian', [('西', 'Bộ á (西)'), ('广', 'Bộ nghiễm: mái nhà (店)')], [], [], 'nhom-k3.webp'),
}
SACH1 = ['手机', '电话', '号']                                                  # thứ tự sách = thứ tự giảng
SACH2 = ['明天', '去', '哪儿', '想', '超市', '买', '东西', '些', '牛奶']
SACH3 = ['吃', '晚饭', '那边', '包子', '非常', '好吃', '米饭', '怎么', '坐', '出租车']
ALLW = SACH1 + SACH2 + SACH3
for h in V: V_MEAN[h] = V[h][2]

# ---- kiểm ví dụ / cụm từ không vượt từ đã học (thứ tự giảng)
_da = ['西安饭店']
for h in ALLW:
    _da.append(h)
    for t in V[h][5] + V[h][6]:
        bad = kiem(t, 6, _da)
        if bad: print('!! ví dụ vượt từ đã học:', h, t, bad)


def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=[x.replace('、', ', ') for x in z(py)], vi=z(vi), a=M + a + '.mp3')


K1 = [L('李文', '家月，你的手机号是多少？', 'Jiāyuè, nǐ de shǒujīhào shì duōshao?', 'Gia Nguyệt, số điện thoại di động của bạn là bao nhiêu?', 'k1-1'),
      L('白家月', ['我的手机号是', '+33 601493190。'], ['Wǒ de shǒujīhào shì', 'sān sān liù líng yāo sì jiǔ sān yāo jiǔ líng.'],
        ['Số điện thoại di động của mình là', '+33 601493190.'], 'k1-2'),
      L('李文', ['我的手机号是', '+86 13552721160。'], ['Wǒ de shǒujīhào shì', 'bā liù yāo sān wǔ wǔ èr qī èr yāo yāo liù líng.'],
        ['Số của mình là', '+86 13552721160.'], 'k1-3'),
      L('白家月', '好的。', 'Hǎo de.', 'Ừ.', 'k1-4')]
K2 = [L('陈天中', '家月，明天你去哪儿？', 'Jiāyuè, míngtiān nǐ qù nǎr?', 'Gia Nguyệt, ngày mai bạn đi đâu?', 'k2-1'),
      L('白家月', '我想去超市买东西。', 'Wǒ xiǎng qù chāoshì mǎi dōngxi.', 'Mình muốn đi siêu thị mua đồ.', 'k2-2'),
      L('陈天中', '你去超市买什么？', 'Nǐ qù chāoshì mǎi shénme?', 'Bạn đi siêu thị mua gì vậy?', 'k2-3'),
      L('白家月', '我想买些牛奶。', 'Wǒ xiǎng mǎi xiē niúnǎi.', 'Mình muốn mua ít sữa.', 'k2-4')]
K3 = [L('王一雪', '星期天我们去哪儿吃晚饭？', 'Xīngqītiān wǒmen qù nǎr chī wǎnfàn?', 'Chủ nhật này nhà mình đi đâu ăn tối nhỉ?', 'k3-1'),
      L('刘明', '我还想去西安饭店。', "Wǒ hái xiǎng qù Xī'ān Fàndiàn.", 'Bố vẫn muốn đến nhà hàng Tây An.', 'k3-2'),
      L('刘小雪', ['那边的包子非常好吃，', '我想吃包子。'], ['Nàbiān de bāozi fēicháng hǎochī,', 'wǒ xiǎng chī bāozi.'],
        ['Bánh bao ở đó rất ngon,', 'con muốn ăn bánh bao.'], 'k3-3'),
      L('刘小明', ['妈妈，我想吃米饭，', '不想吃包子。'], ['Māma, wǒ xiǎng chī mǐfàn,', 'bù xiǎng chī bāozi.'],
        ['Mẹ ơi, con muốn ăn cơm,', 'không muốn ăn bánh bao đâu.'], 'k3-4'),
      L('王一雪', '好的。我们怎么去？', 'Hǎo de. Wǒmen zěnme qù?', 'Được thôi. Chúng ta đi thế nào nhỉ?', 'k3-5'),
      L('刘明', '坐出租车去。', 'Zuò chūzūchē qù.', 'Đi taxi nhé.', 'k3-6')]
BK1 = ('在校园里', 'Lý Văn hỏi xin số điện thoại di động của Bạch Gia Nguyệt trong khuôn viên trường.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在教室里', 'Bạch Gia Nguyệt và Trần Thiên Trung trò chuyện trong lớp sau khi tan học.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在家里', 'Gia đình Vương Nhất Tuyết bàn về bữa tối cuối tuần.', M + 'nhom-k3.webp', M + 'k3-all.mp3')


# ================= slide riêng của bài (chép từ Bài 5) =================
# ================= slide riêng của bài =================
def mixruns(t, sz, c=INK):
    out = []
    for part in re.split(r'([一-鿿……，。？！、“”]+)', t):
        if part: out.append(run(part, sz, c, 'KaiTi' if re.search(r'[一-鿿]', part) else 'Calibri'))
    return out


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


def hoi_slide(title, qs):
    """Ngữ pháp bước 2 — giáo viên đặt câu hỏi để học viên tự tìm quy luật (không đáp án)."""
    s = base(title, 'yf')
    instr(s, '想一想', 'Trả lời câu hỏi để tự tìm ra quy luật.')
    s['els'].append(IMG(M + 'nv-yaoyao.webp', 2.0, 30.0, 21.0, 62.0, valign='b', n='YAOYAO'))
    n = len(qs); step = min(17.0, 62.0 / n)
    for k, q in enumerate(qs):
        y = 28.0 + k * step
        b = BOX(25.0, y, 70.5, step - 3.0, '#ffffff', GOLD, 0.3, hid=True, n='Câu hỏi')
        t = T(27.0, y, 67.0, step - 3.0, [[run(f'{k + 1}.  ', 25.0, GOLD, 'Calibri', b=1)] + mixruns(q, 25.0)], hid=True, n='Câu hỏi chữ')
        s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id']))
    return s


def ngu_phap(name, vd_rows, qs):
    q = f'Ngữ pháp · {name} · Em phát hiện gì?'
    if len(q) > 38: q = f'{name} · Em phát hiện gì?'
    return [vd_slide(f'Ngữ pháp · {name} · Ví dụ', vd_rows), hoi_slide(q, qs)]


def mr_slide(title, img, rows, note=None):
    """Mở rộng ngay sau từ: ảnh bên trái, mỗi dòng (chữ, pinyin, nghĩa, ví dụ) bấm hiện lần lượt."""
    s = base(title, 'sc')
    s['els'].append(IMG(M + img, 4.5, 20.0, 34.0, 62.0, n='Ảnh'))
    y = 20.5; rh = min(16.0, 64.0 / len(rows))
    for h, p, m, ex in rows:
        s['els'] += [BOX(41.0, y, 55.0, rh - 2.0, CREAM, '#e6d3a6', 0.15, n='Khung ' + h)]
        t = T(42.5, y, 53.0, rh - 2.0, [[run(h, 34.0, INK, 'KaiTi'), run('  ' + p, 20.0, BROWN2, 'Calibri'), run('  ' + m, 20.0, INK, 'Calibri')],
                                         [run(ex, 22.0, GOLD, 'KaiTi')]], hid=True, n='Từ ' + h)
        s['els'].append(t); s['steps'].append(show(t['id'])); y += rh
    if note: s['els'].append(T(4.5, 84.0, 91.5, 6.0, note, 18, BROWN, 'Calibri', 'ctr', n='Ghi chú'))
    return s


def grid_slide(title, cells, cols, note=None, zsz=34.0):
    """Lưới từ (tháng, thứ): chữ Hán + pinyin hiện sẵn, bấm hiện nghĩa tiếng Việt."""
    s = base(title, 'sc')
    rows_ = (len(cells) + cols - 1) // cols; G = 1.6
    W = (91.0 - (cols - 1) * G) / cols; H = min(19.0, (66.0 - (rows_ - 1) * G) / rows_)
    ids = []
    for k, (zh, py, vi) in enumerate(cells):
        r, c = divmod(k, cols); x = 4.5 + c * (W + G); y = 19.0 + r * (H + G)
        s['els'].append(BOX(x, y, W, H, CREAM if (r + c) % 2 == 0 else '#ffffff', '#e6d3a6', 0.12, n='Ô ' + zh))
        s['els'].append(T(x, y + 0.6, W, H * 0.28, [[run(py, 18.0, BROWN2, 'Calibri')]], al='ctr', wrap=False, n='Pinyin'))
        s['els'].append(T(x, y + H * 0.28, W, H * 0.42, [[run(zh, fit_sz(zh, zsz, W - 1.5, 20), INK, 'KaiTi')]], al='ctr', wrap=False, n='Chữ'))
        v = T(x, y + H * 0.70, W, H * 0.28, [[run(vi, 17.0, BROWN, 'Calibri')]], al='ctr', hid=True, wrap=False, n='Nghĩa')
        s['els'].append(v); ids.append(v['id'])
    s['steps'] = [show(*ids)]
    if note:
        b = BOX(4.5, 86.0, 91.0, 7.0, LGOLD, None, 0.3, hid=True, n='Ghi nhớ')
        t = T(6.0, 86.0, 88.0, 7.0, [[run(x, 22.0, BROWN2, 'KaiTi' if re.search('[一-鿿]', x) else 'Calibri') for x in re.split(r'(\S*[一-鿿]\S*)', note) if x]], al='ctr', hid=True)
        s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id']))
    return s


def audio_btn(s, audio, label='SBT'):
    """nút loa góc phải trên (âm SBT), bấm phát"""
    s['els'].append({'id': 'au_sbt', 'n': 'Audio SBT', 'x': 84.5, 'y': 4.4, 'w': 4.0, 'h': 7.1, 'img': M + 'loa.webp', 'audio': audio})
    s['els'].append(T(89.1, 4.4, 10.0, 7.1, [[run(label, 20.0, BROWN, 'Calibri', b=1)]], n='Nhãn SBT'))
    s.setdefault('trg', {})['au_sbt'] = [{'id': 'au_sbt', 'a': 'play'}]


def nghe_btn(s, audio):
    b = copy.deepcopy([e for e in B1[55]['els'] if e['n'] == 'Nghe bài khóa'][0]); b['id'] = 'ngbk'; b['audio'] = audio
    s['els'].append(b); s.setdefault('trg', {})['ngbk'] = [{'id': 'ngbk', 'a': 'play'}]


def bien_dieu(title, rule_zh, rows, q, rule, audio):
    """语音: biến điệu 不/一 — mỗi dòng: chữ + phiên âm gốc (hiện sẵn) → phiên âm đọc thật (bấm hiện); câu hỏi + quy tắc bấm hiện."""
    s = base(title, 'sc', tabs=False)
    s['els'].append(T(4.5, 16.5, 91.0, 7.0, [[run(rule_zh, 24.0, BROWN2, 'KaiTi')]], n='Đề'))
    n = len(rows); top = 25.5; rh = min(11.5, 47.0 / n)
    for k, (zh, a, b) in enumerate(rows):
        y = top + k * rh
        s['els'].append(T(7.0, y, 16.0, rh, [[run(zh, 36.0, INK, 'KaiTi')]], wrap=False, n='Chữ'))
        s['els'].append(T(23.0, y, 24.0, rh, [[run(a, 27.0, INK, 'Calibri')]], wrap=False, n='Gốc'))
        e = T(47.0, y, 26.0, rh, [[run('→ ', 24.0, BROWN, 'Calibri'), run(b, 28.0, RED, 'Calibri', b=1)]], hid=True, wrap=False, n='Đọc thật')
        s['els'].append(e); s['steps'].append(show(e['id']))
    s['els'].append(LINE(4.5, 74.0, 91.0))
    qq = T(4.5, 75.0, 91.0, 6.5, [[run('?  ', 22.0, GOLD, 'Calibri', b=1), run(q, 21.0, INK, 'Calibri')]], hid=True, n='Câu hỏi')
    b = BOX(4.5, 82.5, 91.0, 9.0, LGOLD, None, 0.3, hid=True, n='Quy tắc')
    t = T(6.0, 82.5, 88.0, 9.0, [mixruns(rule, 22.0, BROWN2)], al='ctr', hid=True, n='Quy tắc chữ')
    s['els'] += [qq, b, t]; s['steps'] += [show(qq['id']), show(b['id'], t['id'])]
    audio_btn(s, audio)
    return s


def khoanh_slide(title, de_zh, de_vi, pairs, audio):
    """听读练 1: mỗi câu hai âm tiết, bấm vào âm tiết để khoanh (không đáp án sẵn — cô cho lớp nghe rồi khoanh)."""
    s = base(title, 'sc', tabs=False)
    s['els'].append(T(5.25, 17.3, 90.0, 7.3, [[run('1  ', 26.0, BROWN2, 'Calibri', b=1), run(de_zh, 26.0, INK, 'KaiTi', b=1)]], n='Đề'))
    s['els'].append(T(8.6, 24.7, 86.3, 6.0, [[run(de_vi, 20.0, BROWN, 'Calibri', i=1)]], n='Đề Việt'))
    trg = s.setdefault('trg', {})
    for k, (a, b) in enumerate(pairs):
        r, c = divmod(k, 4); x = 3.0 + c * 24.0; y = 36.7 + r * 22.0
        s['els'].append(T(x, y, 3.6, 12.0, [[run(f'({k + 1})', 20.0, BROWN, 'Calibri')]], n='Số'))
        for j, syl in enumerate((a, b)):
            xx = x + 3.8 + j * 10.2
            ov = {'id': nid('o'), 'n': 'Khoanh', 'x': xx - 0.15, 'y': y + 0.93, 'w': 9.675, 'h': 10.133, 'g': 'ellipse',
                  'ln': {'c': GOLD, 'w': 0.5555555555555556, 'd': None}, 'hid': 1}
            tt = T(xx, y, 9.375, 12.0, [[run(syl, 30.0, INK, 'Calibri')]], al='ctr', wrap=False, n='Âm tiết')
            tt['trg'] = 1
            s['els'] += [ov, tt]; trg[tt['id']] = [{'id': ov['id'], 'a': 'show'}]
    audio_btn(s, audio)
    return s


def doc_list(title, so, de_zh, de_vi, items, audio):
    """听读练 2–3: danh sách âm tiết (đã ghi biến điệu) — nghe, đọc theo."""
    s = base(title, 'sc', tabs=False)
    s['els'].append(T(5.25, 17.3, 90.0, 7.3, [[run(f'{so}  ', 26.0, BROWN2, 'Calibri', b=1), run(de_zh, 26.0, INK, 'KaiTi', b=1)]], n='Đề'))
    s['els'].append(T(8.6, 24.7, 86.3, 6.0, [[run(de_vi, 20.0, BROWN, 'Calibri', i=1)]], n='Đề Việt'))
    for k, (py, zh) in enumerate(items):
        r, c = divmod(k, 2); x = 8.0 + c * 45.0; y = 34.0 + r * 13.5
        s['els'].append(BOX(x, y, 41.0, 11.5, CREAM if (r + c) % 2 == 0 else '#ffffff', '#e6d3a6', 0.2, n='Ô'))
        s['els'].append(T(x + 1.5, y, 38.0, 11.5, [[run(f'({k + 1})  ', 22.0, BROWN, 'Calibri'), run(py, 32.0, INK, 'Calibri'),
                                                    run('   ' + zh, 26.0, GOLD, 'KaiTi')]], wrap=False, n='Âm tiết'))
    audio_btn(s, audio)
    return s


def cover_hsk1(so_zh, ten_zh, ten_vi):
    s = cover(B1, so_zh, ten_zh, ten_vi)
    for e in s['els']:
        if e['n'] == 'Tên sách': set_text(e, '新HSK教程')
        elif e['n'] == 'Tên tập': set_text(e, '一级 · HSK 1')
        elif e['n'] == 'Tên sách tiếng Việt': set_text(e, 'Giáo trình New HSK 1')
    return s



# ================= slide riêng Bài 6 =================
def audio_btn(s, audio, label='SBT'):
    """nút loa SBT — chỉ đặt khi đã có tệp âm (âm SBT Bài 6 phần ngữ âm chờ cô gửi)"""
    if not os.path.exists(CB + audio): return
    s['els'].append({'id': 'au_sbt', 'n': 'Audio SBT', 'x': 84.5, 'y': 4.4, 'w': 4.0, 'h': 7.1, 'img': M + 'loa.webp', 'audio': audio})
    s['els'].append(T(89.1, 4.4, 10.0, 7.1, [[run(label, 20.0, BROWN, 'Calibri', b=1)]], n='Nhãn SBT'))
    s.setdefault('trg', {})['au_sbt'] = [{'id': 'au_sbt', 'a': 'play'}]


def khoanh2(title, de_zh, de_vi, pairs, audio):
    """听读练 1 (hai âm tiết đôi): 3 cặp một hàng, bấm vào phương án để khoanh."""
    s = base(title, 'sc', tabs=False)
    s['els'].append(T(5.25, 17.3, 90.0, 7.3, [[run('1  ', 26.0, BROWN2, 'Calibri', b=1), run(de_zh, 26.0, INK, 'KaiTi', b=1)]], n='Đề'))
    s['els'].append(T(8.6, 24.7, 86.3, 6.0, [[run(de_vi, 20.0, BROWN, 'Calibri', i=1)]], n='Đề Việt'))
    trg = s.setdefault('trg', {})
    for k, (a, b) in enumerate(pairs):
        r, c = divmod(k, 3); x = 4.0 + c * 31.0; y = 37.0 + r * 24.0
        s['els'].append(T(x, y, 4.2, 12.0, [[run(f'({k + 1})', 20.0, BROWN, 'Calibri')]], n='Số'))
        for j, syl in enumerate((a, b)):
            xx = x + 4.4 + j * 12.8
            ov = {'id': nid('o'), 'n': 'Khoanh', 'x': xx - 0.2, 'y': y + 0.9, 'w': 12.4, 'h': 10.2, 'g': 'ellipse',
                  'ln': {'c': GOLD, 'w': 0.5555555555555556, 'd': None}, 'hid': 1}
            tt = T(xx, y, 12.0, 12.0, [[run(syl, 26.0, INK, 'Calibri')]], al='ctr', wrap=False, n='Âm tiết')
            tt['trg'] = 1
            s['els'] += [ov, tt]; trg[tt['id']] = [{'id': ov['id'], 'a': 'show'}]
    audio_btn(s, audio)
    return s


def fill_multi(title, label, ins, opts, items, grammar=False):
    """Điền từ nhiều chỗ trống: items = [[chữ, đáp án, chữ, đáp án, chữ…]]; đáp án hiện trong chỗ trống theo cú bấm (mỗi câu một bấm)."""
    s = base(title, 'sc', tabs=False)
    instr(s, label, ins)
    x = 6.8
    for k, o in enumerate(opts):
        lab = f'{"ABCDEFG"[k]}  {o}'; w = X(tw(lab, 27.0) + 26)
        s['els'] += [BOX(x, 27.6, w, 8.2, CREAM, GOLD, 0.5, n='Lựa chọn'), T(x, 27.6, w, 8.2, [[run(lab, 27.0, GOLD, 'KaiTi')]], al='ctr')]
        x += w + 1.8
    nl = sum(1 + segs.count('|') for segs in items); top = 39.5; step = min(12.5, (93.0 - top) / nl); sz = 32.0
    y = top - step
    for k, segs in enumerate(items):
        y += step
        s['els'].append(T(6.8, y, 5.3, 9.0, f'{k + 1}.', sz, GOLD, 'Calibri', n='Số'))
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


# ================= DỰNG =================
out = []
TEN = ('你的手机号是多少？', 'Nǐ de shǒujīhào shì duōshao?', 'Số điện thoại di động của bạn là bao nhiêu?')
out.append(cover_hsk1('第六课', TEN[0], 'Bài 6 · ' + TEN[2]))
out.append(banner(B1, 6, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('你的手机号是多少？', 'Hỏi và nói số điện thoại'), ('我想去超市买东西。', 'Động từ năng nguyện “想”'),
                                              ('我们坐出租车去西安饭店。', 'Câu liên động (1)'), ('我们怎么去？', 'Hỏi cách thức: “怎么”')]))
# 1. ôn tập Bài 5
V_MEAN.update({'好看': 'đẹp', '休息': 'nghỉ, nghỉ ngơi', '饺子': 'sủi cảo', '电脑': 'máy tính', '喜欢': 'thích', '星期': 'thứ, tuần'})
_V5 = {'休息': 'xiūxi', '饺子': 'jiǎozi', '电脑': 'diànnǎo', '喜欢': 'xǐhuan', '星期': 'xīngqī'}
out.append(noi_tu('Ôn tập · 复习 Bài 5 · Nối từ', [(p, h) for h, p in _V5.items()], ['thích', 'thứ, tuần', 'nghỉ, nghỉ ngơi', 'máy tính', 'sủi cảo'], tab='sc'))
out.append(review_qa('今天几月几号？星期几？', '今天……月……号，星期……。', ('hong', 'yaoyao')))
out.append(review_qa('你会做饭吗？你会做什么？', '我会做……。', ('mac', 'yaoyao')))
# 2. ngữ âm (SBT tr.031–032): 儿化, dấu cách âm + 听读练
out.append(grid_slide('语音 · 儿化 · Âm uốn lưỡi “儿”', [('这儿', 'zhè → zhèr', 'đt. · chỗ này'), ('哪儿', 'nǎ → nǎr', 'đt. · chỗ nào'),
                                                    ('画儿', 'huà → huàr', 'dt. · bức tranh'), ('盖儿', 'gài → gàir', 'dt. · cái nắp'),
                                                    ('个儿', 'gè → gèr', 'dt. · vóc dáng'), ('眼儿', 'yǎn → yǎnr', 'dt. · cái lỗ')], 3,
                      note='Từ + 儿 → thêm “r” vào cuối phiên âm: 面条儿 miàntiáor'))
out.append(grid_slide('语音 · 隔音符号 · Dấu cách âm', [('十二', "shí'èr", 'mười hai'), ('西安', "Xī'ān", 'Tây An'), ('天安门', "Tiān'ānmén", 'Thiên An Môn'),
                                                  ('女儿', "nǚ'ér", 'con gái')], 4,
                      note="Âm tiết bắt đầu bằng a, o, e nối sau âm tiết khác → thêm dấu cách âm ( ' )"))
out.append(khoanh2('练习 · Luyện tập phát âm', '听录音，选择听到的双音节并大声朗读。', 'Nghe, chọn từ nghe được rồi đọc to. (Bấm vào phương án để khoanh.)',
                   [('nà piān', 'nàbiān'), ('dōngxi', 'dōngxī'), ('chāoshì', 'cháoshī'), ('wǎnfàn', 'wǎnfēng'), ('shǒují', 'shǒujī'), ('diànhuà', 'biànhuà')],
                   M + 'lt-1.mp3'))
out.append(doc_list('练习 · Luyện tập phát âm', 2, '听录音，分辨儿化与非儿化发音的不同，再跟读、朗读。', 'Nghe, phân biệt có / không uốn lưỡi, rồi đọc theo và đọc to.',
                    [('nà — nàr', ''), ('cí — cír', ''), ('huàr — huà', ''), ('yíkuàir — yí kuài', ''), ('jiāyóu — jiāyóur', ''), ('chàng gēr — chàng gē', '')],
                    M + 'lt-2.mp3'))
# 3. khởi động: 热身 của sách (6 hình) + danh từ riêng
out.append(guess([('手机', 'shǒujī'), ('晚饭', 'wǎnfàn'), ('超市', 'chāoshì'), ('牛奶', 'niúnǎi'), ('出租车', 'chūzūchē'), ('米饭', 'mǐfàn')],
                 [(2, M + 'ws-chaoshi.webp'), (0, M + 'ws-shouji.webp'), (3, M + 'ws-niunai.webp'), (5, M + 'ws-mifan.webp'), (4, M + 'ws-chuzuche.webp'), (1, M + 'ws-wanfan.webp')]))
for e in out[-1]['els']:
    if e['id'].startswith('gh'):
        t = text_of(e); e['tx']['p'][0]['runs'][0]['sz'] = round(min(30.0, (e['w'] * 9.6 - 10) / tw(t, 1)), 1)
out.append(proper_slide('西安饭店'))

# 4. BÀI KHÓA 1
out += bk('Bài khóa 1', BK1, K1, (2,))
out.append(word_cards_n('Từ mới (1)', SACH1, M + 'tm1.mp3'))
for h in SACH1:
    out.append(vocab_slide(h, 'Bài khóa 1 · 生词'))
    if h == '号':
        out.append(mr_slide('Mở rộng · 手机号 · 电话号', 'h-hao.webp',
                            [('手机号', 'shǒujīhào', 'số điện thoại di động', '你的手机号是多少？'), ('电话号', 'diànhuàhào', 'số điện thoại bàn', '这是王老师的电话号。')],
                            note='号 (Bài 5: ngày, mùng) — ở đây 号 là “số”: 手机号, 电话号'))
        out.append(grid_slide('Mở rộng · Đọc số điện thoại', [('0', 'líng', 'không'), ('1', 'yāo', 'một (đọc yāo)'), ('2', 'èr', 'hai'), ('3', 'sān', 'ba'),
                                                         ('4', 'sì', 'bốn'), ('5', 'wǔ', 'năm'), ('6', 'liù', 'sáu'), ('7', 'qī', 'bảy'),
                                                         ('8', 'bā', 'tám'), ('9', 'jiǔ', 'chín')], 5,
                              note='Số điện thoại đọc TỪNG CHỮ SỐ · số 1 đọc yāo: 138… = yāo sān bā …'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in SACH1] + [('diànnǎo', '电脑'), ('hǎokàn', '好看')],
                  ['đẹp', 'số', 'điện thoại di động', 'máy tính', 'điện thoại (máy cố định)']))
out += flash_slides(SACH1, 'Bài khóa 1', 61)
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('白家月的手机号是多少？', '她的手机号是+33 601493190。'), ('李文的手机号是多少？', '他的手机号是+86 13552721160。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (2,))

# 5. BÀI KHÓA 2
out += bk('Bài khóa 2', BK2, K2, ())
out.append(word_cards_n('Từ mới (2)', SACH2, M + 'tm2.mp3'))
for h in SACH2:
    out.append(vocab_slide(h, 'Bài khóa 2 · 生词'))
    if h == '明天':
        out.append(mr_slide('Mở rộng · 今天 · 明天 · 后天', 'h-mingtian.webp',
                            [('今天', 'jīntiān', 'hôm nay', '今天星期五。'), ('明天', 'míngtiān', 'ngày mai', '明天星期六。'), ('后天', 'hòutiān', 'ngày kia', '后天星期天。')],
                            note='昨天 (hôm qua) → 今天 → 明天 → 后天 (ngày kia)'))
    if h == '去':
        out.append(mr_slide('Mở rộng · 去 + nơi chốn', 'h-qu.webp',
                            [('去中国', 'qù Zhōngguó', 'đi Trung Quốc', '明天我去中国。'), ('去北京', 'qù Běijīng', 'đi Bắc Kinh', '我爸爸去北京。'),
                             ('去老师家', 'qù lǎoshī jiā', 'đến nhà cô giáo', '我们去老师家。')], note='去 + nơi chốn: đi đến đâu'))
    if h == '哪儿':
        out.append(mr_slide('Mở rộng · 这儿 · 那儿 · 哪儿', 'h-nar.webp',
                            [('这儿', 'zhèr', 'chỗ này, ở đây', '这儿是我家。'), ('那儿', 'nàr', 'chỗ kia, ở đó', '那儿是老师的家。'), ('哪儿', 'nǎr', 'chỗ nào, đâu', '你去哪儿？')],
                            note='这 + 儿 → 这儿 · 那 + 儿 → 那儿 · 哪 + 儿 → 哪儿'))
    if h == '想':
        out.append(mr_slide('Mở rộng · Hai nghĩa của 想', 'h-xiang.webp',
                            [('想 + người', 'xiǎng', 'nhớ (Bài 3)', '我很想妈妈。'), ('想 + động từ', 'xiǎng', 'muốn', '我想去中国。')],
                            note='想 + người: nhớ ai · 想 + V: muốn làm gì'))
    if h == '买':
        out.append(mr_slide('Mở rộng · 买 ⟷ 卖', 'h-mai.webp',
                            [('买', 'mǎi', 'mua (thanh 3)', '我想买一个电脑。'), ('卖', 'mài', 'bán (thanh 4)', '这个超市卖电脑。')], note='买 mǎi (mua) ⟷ 卖 mài (bán) — chú ý thanh điệu'))
    if h == '些':
        out.append(mr_slide('Mở rộng · 一些 · 这些 · 那些', 'h-xie.webp',
                            [('一些', 'yìxiē', 'một vài, một ít', '我想买一些东西。'), ('这些', 'zhèxiē', 'những … này', '这些是我的东西。'),
                             ('那些', 'nàxiē', 'những … kia', '那些是谁的东西？')], note='一 / 这 / 那 + 些 + danh từ (nhiều hơn một)'))
    if h == '牛奶':
        out.append(mr_slide('Mở rộng · 喝 · uống', 'mr-shui.webp',
                            [('喝', 'hē', 'uống', '你想喝什么？'), ('喝牛奶', 'hē niúnǎi', 'uống sữa', '我想喝牛奶。'), ('水', 'shuǐ', 'nước', '我想喝水。')],
                            note='吃 (ăn) — 喝 (uống)'))
out += ngu_phap('“想”', [('我想去超市。', ['想'], 'Tôi muốn đi siêu thị.'), ('我哥哥不想休息。', ['不想'], 'Anh trai tôi không muốn nghỉ.'),
                         ('你想买什么？', ['想'], 'Bạn muốn mua gì?'), ('你想不想去超市？', ['想不想'], 'Bạn có muốn đi siêu thị không?')],
                ['想 đứng trước hay sau động từ (去, 买…)?', '“Không muốn” nói 不想 hay 想不?', 'Có mấy cách hỏi “Bạn có muốn … không?”', 'So sánh với 会 ở Bài 5: giống nhau chỗ nào?'])
out.append(boxes('Ngữ pháp · 能愿动词“想”', '“想” đứng trước động từ: muốn, định làm việc gì.',
                 [{'h': '想', 'f': 'S + 想 + V', 'm': 'muốn (làm gì)', 'ex': ['我想去超市。', '我想买牛奶。'], 'hl': ['想']},
                  {'h': '不想', 'f': 'S + 不想 + V', 'm': 'không muốn (làm gì)', 'ex': ['我哥哥不想休息。', '我不想去。'], 'hl': ['不想']},
                  {'h': '想……吗？', 'f': 'S + 想 + V + 吗？', 'm': 'S + 想不想 + V？', 'ex': ['你想去超市吗？', '你想不想去超市？'], 'hl': ['想', '吗', '想不想']}],
                 'Trả lời ngắn: 想。/ 不想。— 想 cũng như 会: đứng trước động từ'))
out.append(fill_slide('Ngữ pháp · 语法 · 想', '完成对话', 'Dùng “想 / 不想” hoàn thành hội thoại.', [],
                      [('A：明天你去哪儿？　B：我', '想', '去超市。'), ('A：你想买什么？　B：我', '想买', '些牛奶。'),
                       ('A：你想休息吗？　B：我', '不想', '休息，我很忙。'), ('A：你', '想不想', '去中国？　B：我想去。')], grammar=True))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ['去', '哪儿', '超市', '买', '牛奶']],
                  ['mua', 'sữa (bò)', 'đi', 'siêu thị', 'đâu, chỗ nào, nơi nào']))
out += flash_slides(SACH2, 'Bài khóa 2', 62)
c2 = choice_slide('听后选择 · Bài khóa 2', '听两遍', 'Nghe hội thoại hai lượt và chọn đáp án đúng.',
                  [('白家月___想去超市。', ['星期天', '今天', '明天'], 2, None), ('白家月想买___。', ['菜', '牛奶', '面条儿和牛奶'], 1, None)], opt_w=17.0, below=True)
nghe_btn(c2, BK2[3]); out.append(c2)
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('明天白家月去哪儿？', '她想去超市买东西。'), ('白家月去超市买什么？', '她想买些牛奶。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, ())

# 6. BÀI KHÓA 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', SACH3, M + 'tm3.mp3'))
for h in SACH3:
    out.append(vocab_slide(h, 'Bài khóa 3 · 生词'))
    if h == '吃':
        out.append(mr_slide('Mở rộng · 吃 + món ăn', 'h-chi.webp',
                            [('吃饭', 'chī fàn', 'ăn cơm, ăn uống', '你想吃饭吗？'), ('吃饺子', 'chī jiǎozi', 'ăn sủi cảo', '我们吃饺子。'),
                             ('吃面条儿', 'chī miàntiáor', 'ăn mì', '我想吃面条儿。')], note='吃 + món ăn: ăn gì'))
    if h == '晚饭':
        out.append(mr_slide('Mở rộng · 早饭 · 午饭 · 晚饭', 'h-wanfan.webp',
                            [('早饭', 'zǎofàn', 'bữa sáng', '我早饭吃包子。'), ('午饭', 'wǔfàn', 'bữa trưa', '你午饭吃什么？'), ('晚饭', 'wǎnfàn', 'bữa tối', '妈妈做晚饭。')],
                            note='早 (sáng) · 午 (trưa) · 晚 (tối) + 饭'))
    if h == '那边':
        out.append(mr_slide('Mở rộng · 这边 · 那边', 'h-nabian.webp',
                            [('这边', 'zhèbiān', 'bên này', '这边是我家。'), ('那边', 'nàbiān', 'bên kia', '那边是超市。')], note='这边 (bên này) ⟷ 那边 (bên kia)'))
    if h == '非常':
        out.append(mr_slide('Mở rộng · 很 · 真 · 非常', 'h-feichang.webp',
                            [('很', 'hěn', 'rất', '你的手机很好看。'), ('真', 'zhēn', 'thật (là)', '你的手机真好看！'), ('非常', 'fēicháng', 'vô cùng, cực kỳ', '你的手机非常好看！')],
                            note='Mức độ: 很 < 非常 · 真 dùng để cảm thán, khen'))
    if h == '好吃':
        out.append(mr_slide('Mở rộng · 好看 · 好吃 · 好喝', 'h-haochi.webp',
                            [('好看', 'hǎokàn', 'đẹp (nhìn)', '你的电脑真好看！'), ('好吃', 'hǎochī', 'ngon (đồ ăn)', '妈妈做的包子非常好吃。'),
                             ('好喝', 'hǎohē', 'ngon (đồ uống)', '这个牛奶很好喝。')], note='好 + động từ giác quan: 好看 · 好吃 · 好喝'))
    if h == '怎么':
        out += ngu_phap('“怎么”', [('我们怎么去？', ['怎么'], 'Chúng ta đi bằng cách nào?'), ('她怎么去超市？', ['怎么'], 'Cô ấy đi siêu thị bằng cách nào?'),
                                    ('饺子怎么做？', ['怎么'], 'Sủi cảo làm thế nào?')],
                        ['怎么 đứng trước hay sau động từ?', '怎么 dùng để hỏi về điều gì: ai, ở đâu hay cách làm?', 'Ở câu 3, 饺子 đứng ở đâu?'])
        out.append(gram_list('Ngữ pháp · 疑问代词“怎么”', '怎么 + động từ: hỏi cách thức, phương thức làm việc gì.',
                             [('我们怎么去？', ['怎么'], 'Chúng ta đi bằng cách nào?'), ('她怎么去超市？', ['怎么'], 'Cô ấy đi siêu thị bằng cách nào?'),
                              ('饺子怎么做？', ['怎么'], 'Sủi cảo làm thế nào?')], note='S + 怎么 + V (+ O)？ — đáp: nói cách làm (坐出租车去…)'))
    if h == '出租车':
        out.append(mr_slide('Mở rộng · Phương tiện đi lại', 'h-chuzuche.webp',
                            [('出租车', 'chūzūchē', 'xe taxi', '我们坐出租车去。'), ('公交车', 'gōngjiāochē', 'xe buýt', '我坐公交车去超市。'),
                             ('地铁', 'dìtiě', 'tàu điện ngầm', '她坐地铁去老师家。')], note='坐 + phương tiện: đi bằng xe gì'))
out += ngu_phap('连动句 (1)', [('我想去超市买东西。', ['去超市', '买东西'], 'Tôi muốn đi siêu thị mua đồ.'),
                             ('我们去西安饭店吃晚饭。', ['去西安饭店', '吃晚饭'], 'Chúng ta đến nhà hàng Tây An ăn tối.'),
                             ('我们坐出租车去西安饭店。', ['坐出租车', '去西安饭店'], 'Chúng ta đi taxi đến nhà hàng Tây An.'),
                             ('她坐出租车去超市。', ['坐出租车', '去超市'], 'Cô ấy đi taxi đến siêu thị.')],
                ['Mỗi câu có mấy cụm động từ?', 'Câu 1–2: cụm sau (买东西, 吃晚饭) nói lên điều gì — đi để làm gì?',
                 'Câu 3–4: cụm trước (坐出租车) nói lên điều gì — đi bằng cách nào?', 'Có thể đổi chỗ hai cụm động từ không?'])
out.append(boxes('Ngữ pháp · 连动句 (1)', 'Vị ngữ có hai cụm động từ nối tiếp nhau, cùng một chủ ngữ.',
                 [{'h': 'Mục đích', 'f': 'S + 去 + nơi + V + O', 'm': 'cụm sau = mục đích', 'ex': ['我想去超市买东西。', '我们去西安饭店吃晚饭。'], 'hl': ['买东西', '吃晚饭']},
                  {'h': 'Phương thức', 'f': 'S + 坐 + xe + 去 + nơi', 'm': 'cụm trước = cách đi', 'ex': ['我们坐出租车去西安饭店。', '她坐出租车去超市。'], 'hl': ['坐出租车']},
                  {'h': 'Có 想', 'f': 'S + 想 + V1 + V2', 'm': '想 đứng trước cụm thứ nhất', 'ex': ['我想去超市买东西。', '我想坐出租车去。'], 'hl': ['想']}],
                 'Thứ tự cố định: làm trước – làm sau · phương thức trước – hành động sau'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in ['吃', '晚饭', '包子', '好吃', '出租车']],
                  ['ngon', 'xe taxi', 'ăn', 'bánh bao (có nhân)', 'bữa tối']))
out += flash_slides(SACH3, 'Bài khóa 3', 63)
c3 = choice_slide('听后选择 · Bài khóa 3', '听两遍', 'Nghe hội thoại hai lượt và chọn đáp án đúng.',
                  [('王一雪一家人想去西安饭店___。', ['吃早饭', '吃午饭', '吃晚饭'], 2, None), ('刘小明不想吃___。', ['米饭', '包子', '面条儿'], 1, None)], opt_w=14.0, below=True)
nghe_btn(c3, BK3[3]); out.append(c3)
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('西安饭店的包子好吃吗？', '那边的包子非常好吃。'), ('他们怎么去西安饭店？', '他们坐出租车去。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))

# 7. LUYỆN TẬP
out.append(fill_multi('Bài tập tổng hợp · 综合练习', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['多少', '买', '米饭', '坐', '去'],
                      [['我想', '去', '超市', '买', '牛奶。'], ['我们', '坐', '出租车去西安饭店吃晚饭。'], ['妈妈：你想吃什么？　孩子：我想吃', '米饭', '。'],
                       ['老师：你的手机号是', '多少', '？', '|', '学生：我的手机号是13126975002。']]))
out.append(pic_fill('Bài tập tổng hợp · 综合练习', '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '她的', '手机号', '是多少？'), ('mt-2.webp', '我想', '去', '超市', '买', '牛奶。'),
                     ('mt-3.webp', '王一雪想', '坐出租车', '去超市。'), ('mt-4.webp', '这些包子非常', '好吃', '。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hỏi đáp theo tình hình thực tế:',
                      'Hỏi số điện thoại di động của bạn:', '你的手机号是多少？', 'Số điện thoại di động của bạn là bao nhiêu?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hỏi đáp theo tình hình thực tế:',
                      'Hỏi bạn ngày mai đi đâu, mua gì:', '明天你去哪儿？你去超市买什么？', 'Ngày mai bạn đi đâu? Bạn đi siêu thị mua gì?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo nhóm', 'Ba, bốn người một nhóm: bàn xem Chủ nhật đi đâu ăn tối, muốn ăn gì, đi bằng gì:',
                      'Hỏi và trả lời:', '星期天我们去哪儿吃晚饭？我们怎么去？', 'Chủ nhật chúng ta đi đâu ăn tối? Chúng ta đi bằng cách nào?'))
out.append(speak_slide('Luyện nói · 课堂活动', 'Hỏi đáp theo nhóm', 'Hỏi nhau thứ Hai, thứ Ba, thứ Bảy bữa sáng ăn gì.',
                       [('星期一你早饭吃什么？', 'Thứ Hai bữa sáng bạn ăn gì?'), ('星期一我吃饺子。', 'Thứ Hai mình ăn sủi cảo.'),
                        ('星期二呢？', 'Còn thứ Ba?'), ('星期二我吃包子。', 'Thứ Ba mình ăn bánh bao.'), ('星期六我吃面条儿。', 'Thứ Bảy mình ăn mì.')],
                       side=M + 'nhom-k3.webp', box_title='Ví dụ của Tiểu Ngữ', rh=10.6, y0=26.0, zsz=28))
TALK = [('明天是星期天，我休息。', 'Ngày mai là Chủ nhật, tôi được nghỉ.'), ('我想去超市买东西。', 'Tôi muốn đi siêu thị mua đồ.'),
        ('我想买些牛奶，也想买一些菜。', 'Tôi muốn mua ít sữa, cũng muốn mua một ít rau.'), ('我坐出租车去超市。', 'Tôi đi taxi đến siêu thị.'),
        ('星期天，我和爸爸妈妈去西安饭店吃晚饭。', 'Chủ nhật, tôi và bố mẹ đến nhà hàng Tây An ăn tối.'), ('那边的包子非常好吃。', 'Bánh bao ở đó rất ngon.'),
        ('妈妈很喜欢吃包子。', 'Mẹ rất thích ăn bánh bao.'), ('我不想吃包子，我想吃米饭和菜。', 'Tôi không muốn ăn bánh bao, tôi muốn ăn cơm và thức ăn.'),
        ('爸爸想吃面条儿。', 'Bố muốn ăn mì.'), ('我们怎么去？', 'Chúng tôi đi bằng cách nào?'),
        ('我们坐出租车去。', 'Chúng tôi đi taxi.'), ('我很喜欢星期天！', 'Tôi rất thích ngày Chủ nhật!')]
for k in range(3):
    out.append(speak_slide(f'Luyện nói · 说一说 ({k + 1}/3)', 'Bài nói mẫu', 'Kể về ngày Chủ nhật của em: đi đâu, mua gì, ăn gì, đi bằng gì.',
                           TALK[k * 4:(k + 1) * 4], box_title='我的星期天 · Chủ nhật của tôi', rh=12.4, y0=26.0, zsz=30))
for zh, _ in TALK:
    bad = kiem(zh, 7)
    if bad: print('!! bài nói mẫu vượt từ đã học:', zh, bad)
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['去', '我', '超市', '想'], '我想去超市。', 'Tôi muốn đi siêu thị.'),
                                                   (['买', '去超市', '我们', '东西'], '我们去超市买东西。', 'Chúng tôi đi siêu thị mua đồ.'),
                                                   (['出租车', '她', '去', '坐'], '她坐出租车去。', 'Cô ấy đi taxi.'),
                                                   (['去', '我们', '怎么', '西安饭店'], '我们怎么去西安饭店？', 'Chúng ta đến nhà hàng Tây An bằng cách nào?')]))
out.append(bo_thu([('吃', '口 + 乞', '→ chī'), ('哪', '口 + 那', '→ nǎ'), ('话', '讠 + 舌', '→ huà'), ('谢', '讠 + 射', '→ xiè')],
                  '口  讠', 'kǒuzìpáng · yánzìpáng', 'Các chữ có 口 / 讠 liên quan đến gì?',
                  '口: miệng, ăn, hỏi (吃, 哪) · 讠: lời nói (话, 谢)'))
out.append(tap_viet([('机', 'jī', '手机', '这是我的新手机。'), ('去', 'qù', '去超市', '我想去超市。'), ('买', 'mǎi', '买东西', '我想买东西。'),
                     ('吃', 'chī', '吃米饭', '我想吃米饭。')]))
# 8. tổng kết, 生词表, BTVN, tạm biệt
out.append(tong_ket(SACH1 + SACH2, SACH3, [('S + 想 / 不想 + V', '我想去超市。'), ('连动句: S + 去超市 + 买东西', '我坐出租车去超市。'),
                                         ('S + 怎么 + V？', '我们怎么去？')], 'Bài khóa 1–2', 'Bài khóa 3', '西安饭店'))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (1/2)', SACH1 + SACH2[:8], 1))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (2/2)', SACH2[8:] + SACH3, 12))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Làm SBT Bài 6 (tr.031–040), chụp ảnh nộp Google Classroom',
                       '3.  Quay video kể về ngày Chủ nhật của em (dùng 想、去、买、吃、坐、怎么)', '☆ Bài tập khuyến khích',
                       '1.  Chơi các trò ở gian Du Nghệ Uyển', '2.  Viết 5 câu liên động về việc em muốn làm cuối tuần']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 7'))
print('MISS pinyin:', sorted(MISS))
finish(out)
