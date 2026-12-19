"""HSK 1 · Bài 5 · 今天我休息 — dựng Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py, sách HSK 1 nên CÓ phiên âm ở ví dụ).
Chưa có PPT vàng của cô cho Bài 5 → dựng từ đầu theo sách (tr.027–034) + PPT bài 5 có sẵn (ảnh) + SBT tr.022–024 (ngữ âm 不/一).
Quy định mới áp dụng (cô chốt 18/12/2026 ở web Boya): không có “Đến lượt bạn”; ngữ pháp quy nạp (ví dụ → câu hỏi → giải thích);
từ mở rộng liên quan đặt “Mở rộng · …” ngay sau từ; bài nói mẫu dài, dùng tối đa từ đã học.
Ví dụ chỉ dùng từ Bài 1–4 + từ đứng trước trong bài (kiểm bằng tools/tu_hsk1.py).
Chạy: python3 tools/chuan_bi_hsk1_bai5.py && python3 tools/dung_slides_hsk1_bai5.py"""
import os
os.environ['YY_KEY'] = '5'
os.environ['YY_BOOK_DIR'] = 'content/hsk-1'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk1 import kiem
NO_PY = False  # HSK 1: ví dụ, câu hỏi luôn có pinyin trên từng chữ

LEX.update({
 '今天': 'jīntiān', '号': 'hào', '月': 'yuè', '日': 'rì', '星期': 'xīngqī', '星期日': 'xīngqīrì', '星期天': 'xīngqītiān',
 '星期一': 'xīngqīyī', '星期二': "xīngqī'èr", '星期三': 'xīngqīsān', '星期四': 'xīngqīsì', '星期五': 'xīngqīwǔ', '星期六': 'xīngqīliù', '星期几': 'xīngqī jǐ',
 '休息': 'xiūxi', '会': 'huì', '不会': 'bú huì', '会不会': 'huì bu huì', '做饭': 'zuò fàn', '做': 'zuò', '面条儿': 'miàntiáor',
 '饺子': 'jiǎozi', '一些': 'yìxiē', '菜': 'cài', '下班': 'xiàbān', '新': 'xīn', '电脑': 'diànnǎo', '真': 'zhēn', '好看': 'hǎokàn',
 '喜欢': 'xǐhuan', '它': 'tā', '杨同乐': 'Yáng Tónglè', '同乐': 'Tónglè', '刘明': 'Liú Míng', '王一雪': 'Wáng Yīxuě', '王老师': 'Wáng lǎoshī',
 '九月': 'jiǔ yuè', '十月': 'shí yuè', '五月': 'wǔ yuè', '八号': 'bā hào', '一号': 'yī hào', '几号': 'jǐ hào', '几月': 'jǐ yuè', '八日': 'bā rì',
 '十二岁': "shí'èr suì", '二十岁': 'èrshí suì', '五岁': 'wǔ suì', '十六': 'shíliù', '二十二': "èrshí'èr", '十二': "shí'èr",
 '不是': 'bú shì', '不忙': 'bù máng', '不下班': 'bú xiàbān', '没': 'méi', '还没': 'hái méi', '还': 'hái', '是的': 'shì de',
 '我们': 'wǒmen', '你们': 'nǐmen', '他们': 'tāmen', '同学': 'tóngxué', '中国': 'Zhōngguó', '法国': 'Fǎguó', '中国菜': 'Zhōngguó cài',
 '这个': 'zhège', '两个': 'liǎng gè', '一个': 'yí gè', '四口人': 'sì kǒu rén', '很多': 'hěn duō', '工作': 'gōngzuò', '什么': 'shénme',
 '谁的': 'shéi de', '谁': 'shéi', '的': 'de', '吗': 'ma', '呢': 'ne', '也': 'yě', '很': 'hěn', '和': 'hé', '姐姐': 'jiějie', '妹妹': 'mèimei',
 '哥哥': 'gēge', '爸爸': 'bàba', '妈妈': 'māma', '老师': 'lǎoshī', '学生': 'xuésheng', '有': 'yǒu', '家': 'jiā', '忙': 'máng', '好': 'hǎo',
 '昨天': 'zuótiān', '明天': 'míngtiān', '上班': 'shàngbān', '旧': 'jiù', '包饺子': 'bāo jiǎozi', '吃饺子': 'chī jiǎozi', '他': 'tā', '她': 'tā',
 '今年': 'jīnnián', '女儿': "nǚ'ér", '儿子': 'érzi', '孩子': 'háizi', '是': 'shì', '你': 'nǐ', '我': 'wǒ', '这': 'zhè', '这是': 'zhè shì', '几': 'jǐ',
 '大': 'dà', '多大': 'duō dà', '一': 'yī', '二': 'èr', '三': 'sān', '四': 'sì', '五': 'wǔ', '六': 'liù', '七': 'qī', '八': 'bā', '九': 'jiǔ', '十': 'shí',
 '岁': 'suì', '个': 'gè', '口': 'kǒu', '人': 'rén', '新同学': 'xīn tóngxué', '新老师': 'xīn lǎoshī', '真忙': 'zhēn máng', '真好': 'zhēn hǎo',
 '真好看': 'zhēn hǎokàn', '很好看': 'hěn hǎokàn', '喜欢它': 'xǐhuan tā', '做菜': 'zuò cài', '会做': 'huì zuò', '想': 'xiǎng', '包子': 'bāozi', '炒饭': 'chǎofàn', '米饭': 'mǐfàn', '鸡蛋汤': 'jīdàn tāng', '鸡蛋': 'jīdàn', '汤': 'tāng',
})
REVIEW_TITLE = 'Ôn tập · 复习 Bài 4'
R = lambda a, b: (a, b)

# ================= TỪ VỰNG (chữ: pinyin, từ loại, nghĩa, âm, bộ thủ, cụm từ, ví dụ, hình) =================
V = {
 '今天': ('jīntiān', 'dt.', 'hôm nay', 'jintian', [('人', 'Bộ nhân: người (今)'), ('大', 'Bộ đại: to lớn (天)')], ['今天很忙'],
         ['今天我很忙。', '你今天忙吗？'], 'h-jintian.webp'),
 '号': ('hào', 'lượng.', 'ngày, mùng', 'hao', [('口', 'Bộ khẩu: miệng'), ('丂', 'khảo (phần dưới)')], ['八号', '几号'],
       ['今天八号。', '今天几号？'], 'h-hao.webp'),
 '月': ('yuè', 'dt.', 'tháng', 'yue', [('月', 'Bộ nguyệt: mặt trăng'), ('冂', 'khung bao (nét ngoài)')], ['九月', '几月'],
       ['今天是十月一号。', '今天几月几号？'], 'h-yue.webp'),
 '日': ('rì', 'lượng.', 'ngày (văn viết)', 'ri', [('日', 'Bộ nhật: mặt trời'), ('一', 'nét ngang giữa')], ['八日', '几日'],
       ['今天九月八日。', '今天是十月一日。'], 'h-ri.webp'),
 '星期': ('xīngqī', 'dt.', 'thứ, tuần', 'xingqi', [('日', 'Bộ nhật (星)'), ('月', 'Bộ nguyệt (期)')], ['星期一', '星期几'],
        ['今天星期一。', '今天星期几？'], 'h-xingqi.webp'),
 '星期日': ('xīngqīrì', 'dt.', 'Chủ nhật', 'xingqiri', [('日', 'Bộ nhật (星, 日)'), ('月', 'Bộ nguyệt (期)')], ['今天星期日'],
         ['今天星期日。', '星期日你忙吗？'], 'h-xingqiri.webp'),
 '星期天': ('xīngqītiān', 'dt.', 'Chủ nhật', 'xingqitian', [('日', 'Bộ nhật (星)'), ('大', 'Bộ đại (天)')], ['星期天 = 星期日'],
         ['今天星期天。', '星期天我不忙。'], 'h-xingqiri.webp'),
 '休息': ('xiūxi', 'đgt.', 'nghỉ, nghỉ ngơi', 'xiuxi', [('亻', 'Bộ nhân đứng: người (休)'), ('心', 'Bộ tâm: tim (息)')], ['我休息', '星期天休息'],
        ['今天我休息。', '星期天你休息吗？'], 'h-xiuxi.webp'),
 '做': ('zuò', 'đgt.', 'làm, nấu', 'zuo', [('亻', 'Bộ nhân đứng: người'), ('故', 'cố (phần phải)')], ['做什么'],
       ['你们做什么？', '他做什么工作？'], 'h-zuo.webp'),
 '做饭': ('zuò fàn', 'đgt.', 'nấu ăn, nấu cơm', 'zuofan', [('亻', 'Bộ nhân đứng (做)'), ('饣', 'Bộ thực: ăn uống (饭)')], ['我做饭', '妈妈做饭'],
        ['今天我做饭。', '星期天妈妈做饭。'], 'h-zuofan.webp'),
 '会': ('huì', 'đtnn.', 'biết, có thể', 'hui', [('人', 'Bộ nhân: người'), ('云', 'vân (phần dưới)')], ['会做饭', '不会'],
       ['我会做饭。', '你会做饭吗？'], 'h-hui.webp'),
 '面条儿': ('miàntiáor', 'dt.', 'mì, mì sợi', 'miantiaor', [('面', 'Bộ diện: mặt (面)'), ('木', 'Bộ mộc: cây (条)')], ['做面条儿'],
         ['我会做面条儿。', '妈妈做面条儿。'], 'h-miantiaor.webp'),
 '饺子': ('jiǎozi', 'dt.', 'sủi cảo', 'jiaozi', [('饣', 'Bộ thực: ăn uống (饺)'), ('子', 'Bộ tử: con (子)')], ['做饺子', '面条儿和饺子'],
        ['你会做饺子吗？', '我会做面条儿和饺子。'], 'h-jiaozi.webp'),
 '一些': ('yìxiē', 'sl.', 'một số, một vài', 'yixie', [('一', 'Bộ nhất'), ('二', 'Bộ nhị (些)')], ['一些同学'],
        ['我有一些中国同学。', '她有一些法国同学。'], 'h-yixie.webp'),
 '菜': ('cài', 'dt.', 'món ăn, rau', 'cai', [('艹', 'Bộ thảo: cỏ cây'), ('采', 'thái (gợi âm)')], ['做菜', '一些菜', '中国菜'],
       ['我会做一些菜。', '妈妈会做中国菜。'], 'h-cai.webp'),
 '下班': ('xiàbān', 'đgt.', 'tan làm, tan ca', 'xiaban', [('一', 'Bộ nhất (下)'), ('王', 'Bộ ngọc (班)')], ['下班吗'],
        ['你下班吗？', '我妈妈还没下班。'], 'h-xiaban.webp'),
 '新': ('xīn', 'tt.', 'mới', 'xin', [('立', 'Bộ lập (bên trái)'), ('斤', 'Bộ cân (bên phải)')], ['新同学', '新老师'],
       ['他是我们的新同学。', '这是我们的新老师。'], 'h-xin.webp'),
 '电脑': ('diànnǎo', 'dt.', 'máy tính, máy vi tính', 'diannao', [('田', 'Bộ điền (电)'), ('月', 'Bộ nhục/nguyệt (脑)')], ['新电脑', '我的电脑'],
        ['这是我的新电脑。', '这是谁的电脑？'], 'h-diannao.webp'),
 '真': ('zhēn', 'phó.', 'thật, thực sự', 'zhen', [('十', 'Bộ thập (phần trên)'), ('目', 'Bộ mục: mắt')], ['真忙', '真好'],
       ['今天我真忙。', '你们真好！'], 'nv-yaoyao.webp'),
 '好看': ('hǎokàn', 'tt.', 'đẹp', 'haokan', [('女', 'Bộ nữ (好)'), ('目', 'Bộ mục: mắt (看)')], ['真好看', '很好看'],
        ['你的电脑真好看！', '你妹妹很好看。'], 'h-haokan.webp'),
 '喜欢': ('xǐhuan', 'đgt.', 'thích', 'xihuan', [('口', 'Bộ khẩu (喜)'), ('又', 'Bộ hựu (欢)')], ['喜欢中国', '喜欢做饭'],
        ['我很喜欢做饭。', '你喜欢中国菜吗？'], 'h-xihuan.webp'),
 '它': ('tā', 'đt.', 'nó (đồ vật, con vật)', 'ta', [('宀', 'Bộ miên: mái nhà'), ('匕', 'chủy (phần dưới)')], ['喜欢它'],
       ['这是我的电脑，我很喜欢它。', '这个菜真好看，我喜欢它。'], 'h-ta.webp'),
}
SACH1 = ['今天', '号', '月', '日', '星期', '星期日', '星期天', '休息']          # thứ tự sách (thẻ Từ mới, 生词表)
SACH2 = ['会', '做饭', '做', '面条儿', '饺子', '一些', '菜']
SACH3 = ['下班', '新', '电脑', '真', '好看', '喜欢', '它']
DAY1 = SACH1; DAY2 = ['做', '做饭', '会', '面条儿', '饺子', '一些', '菜']; DAY3 = SACH3  # thứ tự giảng (做 → 做饭 → 会 như PPT)
ALLW = SACH1 + SACH2 + SACH3
for h in V: V_MEAN[h] = V[h][2]

# ---- kiểm ví dụ / cụm từ không vượt từ đã học (thứ tự giảng)
_da = []
for h in DAY1 + DAY2 + DAY3:
    _da.append(h)
    for t in V[h][5] + V[h][6]:
        bad = kiem(t.replace(' = ', '，'), 5, _da)
        if bad: print('!! ví dụ vượt từ đã học:', h, t, bad)


def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=[x.replace('、', ', ') for x in z(py)], vi=z(vi), a=M + a + '.mp3')


K1 = [L('王一雪', '今天几号？', 'Jīntiān jǐ hào?', 'Hôm nay ngày mấy anh nhỉ?', 'k1-1'),
      L('刘明', '今天9月8号。', 'Jīntiān jiǔ yuè bā hào.', 'Hôm nay là ngày 8 tháng 9.', 'k1-2'),
      L('王一雪', '星期几？', 'Xīngqī jǐ?', 'Thứ mấy vậy?', 'k1-3'),
      L('刘明', '星期日。今天我休息。', 'Xīngqīrì. Jīntiān wǒ xiūxi.', 'Chủ nhật. Hôm nay anh được nghỉ.', 'k1-4')]
K2 = [L('王一雪', '你会做饭吗？', 'Nǐ huì zuò fàn ma?', 'Em có biết nấu ăn không?', 'k2-1'),
      L('杨同乐', '我会做。', 'Wǒ huì zuò.', 'Em biết.', 'k2-2'),
      L('王一雪', '你会做什么？', 'Nǐ huì zuò shénme?', 'Em biết nấu món gì?', 'k2-3'),
      L('杨同乐', ['我会做面条儿、饺子，', '也会做一些菜。', '星期天我也做饭。'], ['Wǒ huì zuò miàntiáor、jiǎozi,', 'yě huì zuò yìxiē cài.', 'Xīngqītiān wǒ yě zuò fàn.'],
        ['Em biết nấu mì, sủi cảo,', 'cũng biết nấu một số món khác.', 'Chủ nhật em cũng nấu ăn.'], 'k2-4')]
K3 = [L('王一雪', '同乐，下班吗？', 'Tónglè, xiàbān ma?', 'Đồng Lạc, em tan làm chưa?', 'k3-1'),
      L('杨同乐', '下班。', 'Xiàbān.', 'Em tan làm rồi.', 'k3-2'),
      L('王一雪', '这是你的新电脑吗？', 'Zhè shì nǐ de xīn diànnǎo ma?', 'Đây là máy tính mới của em à?', 'k3-3'),
      L('杨同乐', '是的，是我的新电脑。', 'Shì de, shì wǒ de xīn diànnǎo.', 'Đúng vậy, máy tính mới của em.', 'k3-4'),
      L('王一雪', '真好看！', 'Zhēn hǎokàn!', 'Đẹp thật đấy!', 'k3-5'),
      L('杨同乐', '我也很喜欢它。', 'Wǒ yě hěn xǐhuan tā.', 'Em cũng rất thích nó.', 'k3-6')]
BK1 = ('在家里', 'Lưu Minh và Vương Nhất Tuyết đang trò chuyện ở nhà.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在公司里', 'Vương Nhất Tuyết và Dương Đồng Lạc trò chuyện trong giờ nghỉ ở công ty.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在公司里', 'Vương Nhất Tuyết và Dương Đồng Lạc trò chuyện sau giờ làm ở công ty.', M + 'nhom-k3.webp', M + 'k3-all.mp3')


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


# ================= DỰNG =================
out = []
TEN = ('今天我休息', 'Jīntiān wǒ xiūxi', 'Hôm nay anh được nghỉ')
out.append(cover_hsk1('第五课', TEN[0], 'Bài 5 · ' + TEN[2]))
out.append(banner(B1, 5, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('今天几月几号？星期几？', 'Hỏi và nói ngày, tháng, thứ'), ('今天星期日。', 'Câu vị ngữ danh từ'),
                                              ('我会做饭。', 'Động từ năng nguyện “会”'), ('真好看！我很喜欢它。', 'Khen ngợi, nói điều mình thích')]))
# 1. ôn tập Bài 4
V_MEAN.update({'哥哥': 'anh trai', '孩子': 'con, đứa trẻ', '岁': 'tuổi', '家': 'nhà, gia đình', '妹妹': 'em gái'})
_V4 = {'哥哥': 'gēge', '孩子': 'háizi', '岁': 'suì', '家': 'jiā', '妹妹': 'mèimei'}
out.append(noi_tu('Ôn tập · 复习 Bài 4 · Nối từ', [(p, h) for h, p in _V4.items()], ['tuổi', 'em gái', 'anh trai', 'nhà, gia đình', 'con, đứa trẻ'], tab='sc'))
out.append(review_qa('你家有几口人？', '我家有……口人。', ('hong', 'yaoyao')))
out.append(review_qa('你今年多大？', '我今年……岁。', ('mac', 'yaoyao')))
# 2. ngữ âm (SBT tr.022–024): biến điệu 不, 一 + 听读练
out.append(bien_dieu('语音 · Biến điệu của “不”', '“不 (bù)” đứng trước âm tiết thanh 4 thì đọc thành thanh 2.',
                     [('不是', 'bù + shì', 'bú shì'), ('不会', 'bù + huì', 'bú huì'), ('不大', 'bù + dà', 'bú dà'), ('不对', 'bù + duì', 'bú duì')],
                     'Chữ 不 đứng trước âm tiết thanh mấy thì đổi cách đọc?', '不 (bù) + thanh 4 → bú + thanh 4 · trước thanh 1, 2, 3 vẫn đọc bù', M + 'nam-bu.mp3'))
out.append(bien_dieu('语音 · Biến điệu của “一” (1)', '“一 (yī)” đứng trước thanh 1, 2, 3 thì đọc thành thanh 4.',
                     [('一些', 'yī + xiē', 'yì xiē'), ('一年', 'yī + nián', 'yì nián'), ('一口', 'yī + kǒu', 'yì kǒu')],
                     'Trước thanh 1, 2, 3, chữ 一 đọc thành thanh mấy?', '一 (yī) + thanh 1 / 2 / 3 → yì · đọc riêng hoặc chỉ số thứ tự vẫn là yī', M + 'nam-yi1.mp3'))
out.append(bien_dieu('语音 · Biến điệu của “一” (2)', '“一 (yī)” đứng trước thanh 4 thì đọc thành thanh 2.',
                     [('一个', 'yī + gè', 'yí gè'), ('一日', 'yī + rì', 'yí rì'), ('一岁', 'yī + suì', 'yí suì')],
                     'Trước thanh 4, chữ 一 đọc thành thanh mấy?', '一 (yī) + thanh 4 → yí + thanh 4 (giống 不)', M + 'nam-yi2.mp3'))
out.append(khoanh_slide('练习 · Luyện tập phát âm', '听录音，选择听到的音节并大声朗读。', 'Nghe, chọn âm tiết nghe được rồi đọc to. (Bấm vào âm tiết để khoanh đáp án.)',
                        [('gē', 'kē'), ('jiǎng', 'qiǎng'), ('cóng', 'sóng'), ('nìng', 'lìng'), ('jiā', 'xiā'), ('zuàn', 'cuàn'), ('tōu', 'gōu'), ('zhí', 'shí')],
                        M + 'lt-1.mp3'))
out.append(doc_list('练习 · Luyện tập phát âm', 2, '听录音，先跟读，再大声朗读。注意“不”的变调。', 'Nghe, đọc theo rồi đọc to. Chú ý biến điệu của “不”.',
                    [('búyào', '不要'), ('bú kèqi', '不客气'), ('bù hē', '不喝'), ('bù lái', '不来'), ('bù lěng', '不冷'), ('bù zhīdào', '不知道'),
                     ('bù xuéxí', '不学习'), ('bù hǎotīng', '不好听')], M + 'lt-2.mp3'))
out.append(doc_list('练习 · Luyện tập phát âm', 3, '听录音，先跟读，再大声朗读。注意“一”的变调。', 'Nghe, đọc theo rồi đọc to. Chú ý biến điệu của “一”.',
                    [('yìtiān', '一天'), ('yì yuán', '一元'), ('yìdiǎnr', '一点儿'), ('yíbàn', '一半'), ('yì chē', '一车'), ('yì rén', '一人'),
                     ('yì wǎn', '一碗'), ('yíxià', '一下')], M + 'lt-3.mp3'))
# 3. khởi động: 热身 của sách (6 hình)
out.append(guess([('2025年5月', 'èr líng èr wǔ nián wǔ yuè'), ('星期一', 'Xīngqīyī'), ('电脑', 'diànnǎo'), ('做饭', 'zuò fàn'), ('休息', 'xiūxi'), ('饺子', 'jiǎozi')],
                 [(0, M + 'ws-riqi.webp'), (4, M + 'ws-xiuxi.webp'), (5, M + 'ws-jiaozi.webp'), (2, M + 'ws-diannao.webp'), (3, M + 'ws-zuofan.webp'), (1, M + 'ws-xingqiyi.webp')]))
for e in out[-1]['els']:
    if e['id'].startswith('gh'):
        t = text_of(e); e['tx']['p'][0]['runs'][0]['sz'] = round(min(30.0, (e['w'] * 9.6 - 10) / tw(t, 1)), 1)
    if e['id'] == 'gp0': e['tx']['p'][0]['runs'][0]['sz'] = 14.0

# 4. BÀI KHÓA 1
out += bk('Bài khóa 1', BK1, K1, ())
out.append(word_cards_n('Từ mới (1)', SACH1, M + 'tm1.mp3'))
for h in DAY1:
    out.append(vocab_slide(h, 'Bài khóa 1 · 生词'))
    if h == '今天':
        out.append(mr_slide('Mở rộng · 昨天 · 今天 · 明天', 'h-jintian.webp',
                            [('昨天', 'zuótiān', 'hôm qua', '昨天我很忙。'), ('今天', 'jīntiān', 'hôm nay', '今天我不忙。'), ('明天', 'míngtiān', 'ngày mai', '明天我也不忙。')],
                            note='昨天 (hôm qua) → 今天 (hôm nay) → 明天 (ngày mai)'))
    if h == '月':
        out.append(grid_slide('Mở rộng · 12 tháng trong năm', [('一月', 'yīyuè', 'tháng 1'), ('二月', 'èryuè', 'tháng 2'), ('三月', 'sānyuè', 'tháng 3'),
                               ('四月', 'sìyuè', 'tháng 4'), ('五月', 'wǔyuè', 'tháng 5'), ('六月', 'liùyuè', 'tháng 6'), ('七月', 'qīyuè', 'tháng 7'),
                               ('八月', 'bāyuè', 'tháng 8'), ('九月', 'jiǔyuè', 'tháng 9'), ('十月', 'shíyuè', 'tháng 10'), ('十一月', 'shíyīyuè', 'tháng 11'),
                               ('十二月', "shí'èryuè", 'tháng 12')], 6, note='Số + 月 = tháng mấy · hỏi: 几月？'))
    if h == '日':
        out.append(mr_slide('Mở rộng · 号 và 日', 'h-hao.webp',
                            [('九月八号', 'jiǔ yuè bā hào', 'ngày 8 tháng 9 (văn nói)', '今天九月八号。'),
                             ('九月八日', 'jiǔ yuè bā rì', 'ngày 8 tháng 9 (văn viết)', '今天九月八日。')],
                            note='号 hay dùng khi nói, 日 hay dùng khi viết — nghĩa như nhau'))
    if h == '星期':
        out.append(grid_slide('Mở rộng · Các ngày trong tuần', [('星期一', 'xīngqīyī', 'thứ Hai'), ('星期二', "xīngqī'èr", 'thứ Ba'), ('星期三', 'xīngqīsān', 'thứ Tư'),
                               ('星期四', 'xīngqīsì', 'thứ Năm'), ('星期五', 'xīngqīwǔ', 'thứ Sáu'), ('星期六', 'xīngqīliù', 'thứ Bảy'),
                               ('星期日', 'xīngqīrì', 'Chủ nhật'), ('星期天', 'xīngqītiān', 'Chủ nhật')], 4,
                              note='星期 + 一 … 六 = thứ Hai … thứ Bảy · Chủ nhật: 星期日 / 星期天'))
    if h == '星期天':
        out += ngu_phap('时间的表达 (1)', [('今天九月八号。', ['九月八号'], 'Hôm nay ngày 8 tháng 9.'),
                                       ('今天十月一号，星期三。', ['十月一号', '星期三'], 'Hôm nay thứ Tư, ngày 1 tháng 10.'),
                                       ('今天几月几号？星期几？', ['几月几号', '星期几'], 'Hôm nay ngày mấy tháng mấy? Thứ mấy?')],
                        ['Tiếng Trung nói tháng trước hay ngày trước?', 'Thứ (星期) đứng trước hay sau ngày tháng?',
                         'So với tiếng Việt (thứ – ngày – tháng – năm), thứ tự có gì khác?', 'Hỏi “ngày mấy”, “thứ mấy” dùng từ nào?'])
        out.append(gram_list('Ngữ pháp · 时间的表达 (1)', '年 → 月 → 日/号 → 星期: từ lớn đến nhỏ (ngược với tiếng Việt).',
                             [('今天九月八号。', ['九月', '八号'], 'Hôm nay ngày 8 tháng 9.'),
                              ('今天十月一号，星期三。', ['十月', '一号', '星期三'], 'Hôm nay thứ Tư, ngày 1 tháng 10.'),
                              ('今天几月几号？星期几？', ['几月', '几号', '星期几'], 'Hôm nay ngày mấy tháng mấy? Thứ mấy?')],
                             note='năm 年 → tháng 月 → ngày 日/号 → thứ 星期'))
        out.append(mr_slide('Mở rộng · Đọc năm', 'h-yue.webp',
                            [('2025年', 'èr líng èr wǔ nián', 'năm 2025', '2025年5月22号'), ('1992年', 'yī jiǔ jiǔ èr nián', 'năm 1992', '1992年5月16日，星期六'),
                             ('2024年', "èr líng èr sì nián", 'năm 2024', "2024年10月22号，星期二")],
                            note='Năm đọc TỪNG CHỮ SỐ + 年 · số 0 đọc líng'))
out += ngu_phap('名词谓语句', [('今天星期日。', ['星期日'], 'Hôm nay Chủ nhật.'), ('今天九月八号。', ['九月八号'], 'Hôm nay ngày 8 tháng 9.'),
                             ('我妹妹十二岁。', ['十二岁'], 'Em gái tôi 12 tuổi.')],
                ['Ba câu này có động từ (是, 有…) không?', 'Phần sau chủ ngữ là loại từ gì? Nói về điều gì (ngày tháng, tuổi…)?',
                 '“Hôm nay không phải Chủ nhật” nói thế nào?'])
out.append(gram_list('Ngữ pháp · 名词谓语句', 'Vị ngữ là danh từ / cụm danh từ (thời gian, ngày tháng, tuổi): S + N. Phủ định: S + 不是 + N.',
                     [('今天星期日。', ['星期日'], 'Hôm nay Chủ nhật.'), ('他今年二十岁。', ['二十岁'], 'Anh ấy năm nay 20 tuổi.'),
                      ('今天不是星期日。', ['不是'], 'Hôm nay không phải Chủ nhật.')],
                     note='Khẳng định có thể thêm 是: 今天是星期日。· Phủ định phải dùng 不是'))
out.append(fill_slide('Ngữ pháp · 语法 · 名词谓语句', '完成对话', 'Hai bạn một nhóm hoàn thành hội thoại (đáp án tham khảo).', [],
                      [('A：今天几月几号？　B：今天', '十月一号', '。'), ('A：今天星期几？　B：今天', '星期三', '。'),
                       ('A：你妹妹几岁？　B：她', '五岁', '。'), ('A：今天星期日吗？　B：今天', '不是', '星期日。')], grammar=True))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in ['今天', '号', '星期', '休息', '月']],
                  ['tháng', 'nghỉ, nghỉ ngơi', 'hôm nay', 'thứ, tuần', 'ngày, mùng']))
out += flash_slides(SACH1, 'Bài khóa 1', 51)
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('今天几号？', '今天九月八号。'), ('今天星期几？刘明忙吗？', '今天星期日，刘明休息。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, ())

# 5. BÀI KHÓA 2
out += bk('Bài khóa 2', BK2, K2, ())
out.append(word_cards_n('Từ mới (2)', SACH2, M + 'tm2.mp3'))
for h in DAY2:
    out.append(vocab_slide(h, 'Bài khóa 2 · 生词'))
    if h == '会':
        out += ngu_phap('“会”', [('我会做饭。', ['会'], 'Tôi biết nấu ăn.'), ('姐姐不会做饭。', ['不会'], 'Chị gái không biết nấu ăn.'),
                                     ('你会做饭吗？', ['会', '吗'], 'Bạn có biết nấu ăn không?'), ('你会不会做饭？', ['会不会'], 'Bạn có biết nấu ăn không?')],
                        ['会 đứng trước hay sau động từ 做饭?', '“Không biết nấu ăn” nói 不会做饭 hay 会不做饭?', 'Có mấy cách hỏi “Bạn có biết nấu ăn không?”',
                         'Trả lời ngắn nói thế nào?'])
        out.append(boxes('Ngữ pháp · 能愿动词“会”', '“会” đứng trước động từ: biết làm việc gì đó (nhờ học mà biết).',
                         [{'h': '会', 'f': 'S + 会 + V', 'm': 'biết (làm gì)', 'ex': ['我会做饭。', '我会做面条儿。'], 'hl': ['会']},
                          {'h': '不会', 'f': 'S + 不会 + V', 'm': 'không biết (làm gì)', 'ex': ['姐姐不会做饭。', '我不会做菜。'], 'hl': ['不会']},
                          {'h': '会……吗？', 'f': 'S + 会 + V + 吗？', 'm': 'S + 会不会 + V？', 'ex': ['你会做饭吗？', '你会不会做饭？'], 'hl': ['会', '吗', '会不会']}],
                         'Trả lời ngắn: 会。/ 不会。— 不 trước 会 đọc bú'))
    if h == '饺子':
        out.append(mr_slide('Mở rộng · 饺子', 'h-jiaozi.webp',
                            [('包饺子', 'bāo jiǎozi', 'gói sủi cảo', '你会包饺子吗？'), ('吃饺子', 'chī jiǎozi', 'ăn sủi cảo', '我们吃饺子。')],
                            note='饺子 là món ăn truyền thống của người Trung Quốc, nhất là dịp Tết'))
    if h == '一些':
        out.append(mr_slide('Mở rộng · 一些 + danh từ', 'h-yixie.webp',
                            [('一些苹果', 'yìxiē píngguǒ', 'một ít táo', '我有一些苹果。'), ('一些面包', 'yìxiē miànbāo', 'một ít bánh mì', '我有一些面包。'),
                             ('一些菜', 'yìxiē cài', 'một số món ăn', '我会做一些菜。')], note='一些 + danh từ: một ít, một vài, một số'))
out.append(fill_slide('Ngữ pháp · 语法 · 会', '完成对话', 'Dùng “会 / 不会” hoàn thành hội thoại.', [],
                      [('A：你会做饭吗？　B：', '会', '，我会做面条儿。'), ('A：你妈妈会做饺子吗？　B：她', '会', '做饺子。'),
                       ('A：你姐姐会做菜吗？　B：她', '不会', '做菜。'), ('A：你', '会不会', '做中国菜？　B：我不会。')], grammar=True))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ['会', '做饭', '面条儿', '饺子', '菜']],
                  ['sủi cảo', 'món ăn, rau', 'biết, có thể', 'mì, mì sợi', 'nấu ăn, nấu cơm']))
out += flash_slides(SACH2, 'Bài khóa 2', 52)
c2 = choice_slide('听后选择 · Bài khóa 2', '听两遍', 'Nghe hội thoại hai lượt và chọn đáp án đúng.',
                  [('杨同乐___做饭。', ['会', '不', '不会'], 0, None), ('杨同乐___也做饭。', ['星期三', '星期六', '星期日'], 2, None)], opt_w=14.0)
nghe_btn(c2, BK2[3]); out.append(c2)
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('杨同乐会做饭吗？', '杨同乐会做饭。'), ('杨同乐会做什么？', '他会做面条儿、饺子，也会做一些菜。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, ())

# 6. BÀI KHÓA 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', SACH3, M + 'tm3.mp3'))
for h in DAY3:
    out.append(vocab_slide(h, 'Bài khóa 3 · 生词'))
    if h == '下班':
        out.append(mr_slide('Mở rộng · 上班 · 下班', 'h-xiaban.webp',
                            [('上班', 'shàngbān', 'đi làm', '我爸爸今天上班。'), ('下班', 'xiàbān', 'tan làm', '我妈妈还没下班。')], note='上班 (đi làm) ⟷ 下班 (tan làm)'))
    if h == '新':
        out.append(mr_slide('Mở rộng · 新 ⟷ 旧', 'h-xin.webp',
                            [('新', 'xīn', 'mới', '他是我们的新老师。'), ('旧', 'jiù', 'cũ', '这是旧的。')], note='新 (mới) ⟷ 旧 (cũ)'))
    if h == '它':
        out.append(mr_slide('Mở rộng · 他 · 她 · 它', 'h-ta.webp',
                            [('他', 'tā', 'anh ấy, ông ấy (nam)', '他是我哥哥。'), ('她', 'tā', 'cô ấy, chị ấy (nữ)', '她是我姐姐。'),
                             ('它', 'tā', 'nó (đồ vật, con vật)', '这是我的电脑，我很喜欢它。')], note='Ba chữ cùng đọc tā — viết khác, nghĩa khác'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in ['下班', '新', '电脑', '好看', '喜欢']],
                  ['thích', 'máy tính, máy vi tính', 'tan làm, tan ca', 'đẹp', 'mới']))
out += flash_slides(SACH3, 'Bài khóa 3', 53)
c3 = choice_slide('听后选择 · Bài khóa 3', '听两遍', 'Nghe hội thoại hai lượt và chọn đáp án đúng.',
                  [('杨同乐也___。', ['上班', '下班', '休息'], 1, None), ('杨同乐有一个新___。', ['名字', '工作', '电脑'], 2, None)], opt_w=14.0)
nghe_btn(c3, BK3[3]); out.append(c3)
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('杨同乐的新电脑怎么样？', '杨同乐的新电脑真好看。'), ('杨同乐喜欢他的新电脑吗？', '他很喜欢他的新电脑。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))

# 7. LUYỆN TẬP
out.append(fill_slide('Bài tập tổng hợp · 综合练习', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['菜', '喜欢', '6月22号', '新', '真'],
                      [('今天', '6月22号', '。'), ('杨同乐有一个', '新', '电脑。'), ('王一雪：你会做这两个', '菜', '吗？　杨同乐：我会做。'),
                       ('王一雪：你的电脑', '真', '好看！'), ('杨同乐：我也很', '喜欢', '。')]))
out.append(pic_fill('Bài tập tổng hợp · 综合练习', '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '今天', '九月七号，星期日。', ''), ('mt-2.webp', '杨同乐会', '做饭', '。'),
                     ('mt-3.webp', '我', '会做', '两个菜。'), ('mt-4.webp', '今天是', '2025年5月1号', '，星期四。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hỏi đáp theo tình hình thực tế:',
                      'Hỏi bạn hôm nay ngày mấy, thứ mấy, có được nghỉ không:', '今天几月几号？星期几？你休息吗？', 'Hôm nay ngày mấy tháng mấy? Thứ mấy? Bạn có nghỉ không?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hỏi đáp theo tình hình thực tế:',
                      'Hỏi bạn có biết nấu ăn không, biết nấu món gì:', '你会做饭吗？你会做什么？', 'Bạn có biết nấu ăn không? Bạn biết nấu món gì?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 王一雪 · B 杨同乐',
                      'Khen đồ mới của bạn, bạn kia đáp lại:', '这是你的新电脑吗？真好看！', 'Đây là máy tính mới của bạn à? Đẹp thật!'))
out.append(speak_slide('Luyện nói · 课堂活动', 'Trò chơi nhóm', 'Một bạn cầm thẻ từ hỏi cả nhóm: 你们会……吗？',
                       [('你们会做饭吗？', 'Các bạn có biết nấu ăn không?'), ('我会。', 'Mình biết.'), ('你们会做这个菜吗？', 'Các bạn có biết nấu món này không?'),
                        ('我不会做。', 'Mình không biết nấu.'), ('你们会做饺子吗？', 'Các bạn có biết làm sủi cảo không?')],
                       side=M + 'nhom-k2.webp', box_title='Ví dụ của Tiểu Ngữ', rh=10.6, y0=26.0, zsz=28))
TALK = [('今天是九月八号，星期天。', 'Hôm nay là Chủ nhật, ngày 8 tháng 9.'), ('今天我休息，我不忙。', 'Hôm nay tôi được nghỉ, tôi không bận.'),
        ('我家有四口人：爸爸、妈妈、姐姐和我。', 'Nhà tôi có bốn người: bố, mẹ, chị gái và tôi.'), ('星期天，爸爸妈妈也休息。', 'Chủ nhật bố mẹ cũng được nghỉ.'),
        ('我妈妈会做很多菜。', 'Mẹ tôi biết nấu rất nhiều món.'), ('她会做面条儿，也会做饺子。', 'Mẹ biết nấu mì, cũng biết làm sủi cảo.'),
        ('我姐姐不会做饭。', 'Chị gái tôi không biết nấu ăn.'), ('我会做一些菜。', 'Tôi biết nấu một vài món.'),
        ('星期天我也做饭。', 'Chủ nhật tôi cũng nấu ăn.'), ('我有一个新电脑。', 'Tôi có một chiếc máy tính mới.'),
        ('它真好看，我很喜欢它。', 'Nó đẹp thật, tôi rất thích nó.'), ('我很喜欢星期天！', 'Tôi rất thích ngày Chủ nhật!')]
for k in range(3):
    out.append(speak_slide(f'Luyện nói · 说一说 ({k + 1}/3)', 'Bài nói mẫu', 'Kể về ngày Chủ nhật của em: ngày tháng, việc nhà, món ăn, đồ em thích.',
                           TALK[k * 4:(k + 1) * 4], box_title='我的星期天 · Chủ nhật của tôi', rh=12.4, y0=26.0, zsz=30))
for zh, _ in TALK:
    bad = kiem(zh, 6)
    if bad: print('!! bài nói mẫu vượt từ đã học:', zh, bad)
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['我', '会', '做饭', '不'], '我不会做饭。', 'Tôi không biết nấu ăn.'),
                                                   (['星期日', '今天', '九月八号'], '今天九月八号，星期日。', 'Hôm nay Chủ nhật, ngày 8 tháng 9.'),
                                                   (['它', '也', '我', '很喜欢'], '我也很喜欢它。', 'Tôi cũng rất thích nó.'),
                                                   (['做', '你', '什么', '会'], '你会做什么？', 'Bạn biết nấu món gì?')]))
out.append(bo_thu([('饭', '饣 + 反', '→ fàn'), ('饺', '饣 + 交', '→ jiǎo'), ('休', '亻 + 木', '→ xiū'), ('做', '亻 + 故', '→ zuò')],
                  '饣  亻', 'shízìpáng · dānrénpáng', 'Các chữ có 饣 / 亻 liên quan đến gì?',
                  '饣: ăn uống (饭, 饺) · 亻: người (休, 做)'))
out.append(tap_viet([('休', 'xiū', '休息', '今天我休息。'), ('饭', 'fàn', '做饭', '我会做饭。'), ('菜', 'cài', '做菜', '我会做一些菜。'),
                     ('新', 'xīn', '新电脑', '这是我的新电脑。')]))
# từ vựng mở rộng theo chủ đề: MÓN ĂN (cô chọn 19/12/2026). Ảnh media/5/mr-<tên>.webp — chưa có thì tạm YAOYAO (chờ cô gửi ảnh)
MON = [('米饭', 'mǐfàn', 'cơm', 'mifan'), ('包子', 'bāozi', 'bánh bao', 'baozi'), ('炒饭', 'chǎofàn', 'cơm rang', 'chaofan'), ('馒头', 'mántou', 'màn thầu', 'mantou'),
       ('鸡蛋', 'jīdàn', 'trứng gà', 'jidan'), ('汤', 'tāng', 'canh, súp', 'tang'), ('苹果', 'píngguǒ', 'quả táo', 'pingguo'), ('面包', 'miànbāo', 'bánh mì', 'mianbao')]
_mi = lambda f: f'mr-{f}.webp' if os.path.exists(CB + M + f'mr-{f}.webp') else 'nv-yaoyao.webp'
out.append(ext_cards('Từ vựng mở rộng · Món ăn (1/2)', [(h, p, m, _mi(f)) for h, p, m, f in MON[:4]]))
out.append(ext_cards('Từ vựng mở rộng · Món ăn (2/2)', [(h, p, m, _mi(f)) for h, p, m, f in MON[4:]]))
out.append(speak_slide('Từ vựng mở rộng · Món ăn', 'Nói một câu', 'Dùng món ăn vừa học, nói em biết nấu món gì, thích món gì.',
                       [('我会做炒饭。', 'Tôi biết làm cơm rang.'), ('我妈妈会做包子。', 'Mẹ tôi biết làm bánh bao.'),
                        ('我很喜欢鸡蛋汤。', 'Tôi rất thích canh trứng.'), ('星期天我做米饭和一些菜。', 'Chủ nhật tôi nấu cơm và vài món.')],
                       box_title='Câu mẫu', rh=12.4, y0=26.0, zsz=30))
# 8. tổng kết, 生词表, BTVN, tạm biệt
out.append(tong_ket(SACH1, SACH2 + SACH3, [('年 → 月 → 日/号 → 星期', '今天九月八号，星期日。'), ('S + N (名词谓语句)', '今天星期日。'),
                                          ('S + 会 / 不会 + V', '我会做饭。')], 'Bài khóa 1', 'Bài 2–3', ' '))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (1/2)', SACH1 + SACH2[:3], 1))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (2/2)', SACH2[3:] + SACH3, 12))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Làm SBT Bài 5 (tr.022–030), chụp ảnh nộp Google Classroom',
                       '3.  Quay video kể về ngày Chủ nhật của em (dùng 今天、星期、休息、会、喜欢)', '☆ Bài tập khuyến khích',
                       '1.  Chơi các trò ở gian Du Nghệ Uyển', '2.  Viết 5 câu về những món em biết nấu (dùng 会 / 不会)']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 6'))
finish(out)
