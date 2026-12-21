"""HSK 1 · Bài 7 · 我晚上六点半下班 — Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py, HSK 1 có phiên âm ví dụ).
Chưa có PPT vàng của cô cho Bài 7 → dựng theo sách (tr.045–053) + ảnh PPT bài 7 có sẵn.
Quy định cô chốt 21/12/2026: KHÔNG slide ngữ âm đầu bài (bìa → tên bài → Mục tiêu → Ôn tập → Khởi động → bài mới);
ngữ pháp CHỈ slide ví dụ → slide giải thích (bỏ slide câu hỏi, cô tự hỏi); 选词填空 và 看图说话 làm Y NGUYÊN sách;
ôn tập trộn cả kiến thức cũ. Từ mở rộng liên quan đặt ngay sau từ. Ví dụ chỉ dùng từ Bài 1–6 + từ đứng trước trong bài.
Chạy: python3 tools/chuan_bi_hsk1_bai7.py && python3 tools/dung_slides_hsk1_bai7.py"""
import os
os.environ['YY_KEY'] = '7'
os.environ['YY_BOOK_DIR'] = 'content/hsk-1'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk1 import kiem
NO_PY = False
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
LEX.update({
 '现在': 'xiànzài', '点': 'diǎn', '几点': 'jǐ diǎn', '早上': 'zǎoshang', '早上好': 'zǎoshang hǎo', '上午': 'shàngwǔ', '中午': 'zhōngwǔ', '分': 'fēn',
 '课': 'kè', '有课': 'yǒu kè', '中文课': 'Zhōngwén kè', '下午': 'xiàwǔ', '见': 'jiàn', '吧': 'ba', '电影院': 'diànyǐngyuàn', '看': 'kàn',
 '电影': 'diànyǐng', '事': 'shì', '有事': 'yǒu shì', '没事': 'méi shì', '上课': 'shàngkè', '呢': 'ne', '半': 'bàn', '下课': 'xiàkè',
 '在': 'zài', '家': 'jiā', '里': 'li', '家里': 'jiā li', '店里': 'diàn li', '超市里': 'chāoshì li', '晚上': 'wǎnshang', '医院': 'yīyuàn',
 '上班': 'shàngbān', '下班': 'xiàbān', '店': 'diàn', '菜': 'cài', '分钟': 'fēnzhōng', '后': 'hòu', '安妮': 'Ānnī', '再见': 'zàijiàn',
 '两点': 'liǎng diǎn', '零': 'líng', '一点': 'yī diǎn', '十分': 'shí fēn', '很多': 'hěn duō', '书': 'shū', '电视': 'diànshì', '书店': 'shūdiàn',
 '饭店': 'fàndiàn', '做菜': 'zuò cài', '高兴': 'gāoxìng', '对': 'duì', '是吗': 'shì ma', '还': 'hái', '喂': 'wèi', '好': 'hǎo',
 '十': 'shí', '九': 'jiǔ', '八': 'bā', '七': 'qī', '六': 'liù', '五': 'wǔ', '四': 'sì', '三': 'sān', '二': 'èr', '一': 'yī', '两': 'liǎng',
 '二十': 'èrshí', '四十': 'sìshí', '五十': 'wǔshí', '十二': "shí'èr", '十五': 'shíwǔ', '二十一': 'èrshíyī', '二十二': "èrshí'èr", '两个': 'liǎng gè',
 '吃饭': 'chī fàn', '午饭': 'wǔfàn', '早饭': 'zǎofàn', '十分钟': 'shí fēnzhōng', '五分钟': 'wǔ fēnzhōng', '十分钟后': 'shí fēnzhōng hòu', '钟': 'zhōng',
})
REVIEW_TITLE = 'Ôn tập · 复习 Bài 6'

V = {
 '现在': ('xiànzài', 'dt.', 'bây giờ, hiện tại', 'xianzai', [('王', 'Bộ ngọc (现)'), ('土', 'Bộ thổ (在)')], ['现在很忙'], ['现在我很忙。', '你现在去哪儿？'], 'h-xianzai.webp'),
 '点': ('diǎn', 'lượng.', 'giờ', 'dian', [('占', 'chiêm (phần trên)'), ('灬', 'Bộ hỏa (bốn chấm)')], ['八点', '几点'], ['现在几点？', '现在八点。'], 'h-dian.webp'),
 '早上': ('zǎoshang', 'dt.', 'buổi sáng, sáng sớm', 'zaoshang', [('日', 'Bộ nhật (早)'), ('一', 'Bộ nhất (上)')], ['早上好', '早上七点'], ['早上好！', '我早上七点吃包子。'], 'h-zaoshang.webp'),
 '上午': ('shàngwǔ', 'dt.', 'buổi sáng', 'shangwu', [('一', 'Bộ nhất (上)'), ('十', 'Bộ thập (午)')], ['上午十点'], ['我上午很忙。', '上午十点我去超市。'], 'h-shangwu.webp'),
 '分': ('fēn', 'lượng.', 'phút', 'fen', [('八', 'Bộ bát'), ('刀', 'Bộ đao')], ['十分', '八点十分'], ['现在八点十分。', '现在早上七点五十分。'], 'h-fen.webp'),
 '课': ('kè', 'dt.', 'tiết học, giờ học', 'ke', [('讠', 'Bộ ngôn'), ('果', 'quả (phần phải)')], ['中文课', '有课'], ['我上午有课。', '今天你有中文课吗？'], 'h-ke.webp'),
 '下午': ('xiàwǔ', 'dt.', 'buổi chiều', 'xiawu', [('一', 'Bộ nhất (下)'), ('十', 'Bộ thập (午)')], ['下午两点'], ['我下午没有课。', '下午两点你去哪儿？'], 'h-xiawu.webp'),
 '见': ('jiàn', 'đgt.', 'gặp, gặp mặt', 'jian', [('见', 'Bộ kiến: thấy, gặp'), ('儿', 'phần dưới giống 儿')], ['明天见', '下午见'], ['明天见！', '我们下午两点见。'], 'h-jian.webp'),
 '吧': ('ba', 'trợ.', 'nhé (đề nghị, gợi ý, thương lượng)', 'ba', [('口', 'Bộ khẩu: miệng'), ('巴', 'ba (phần phải)')], ['明天见吧'], ['我们下午见吧。', '你去超市买吧。'], 'h-ba.webp'),
 '电影院': ('diànyǐngyuàn', 'dt.', 'rạp chiếu phim', 'dianyingyuan', [('田', 'Bộ điền (电)'), ('阝', 'Bộ phụ (院)')], ['去电影院'], ['我想去电影院。', '那边是电影院。'], 'h-dianyingyuan.webp'),
 '看': ('kàn', 'đgt.', 'xem, nhìn, đọc', 'kan', [('手', 'Bộ thủ biến thể (phần trên)'), ('目', 'Bộ mục: mắt')], ['看电脑'], ['我想看电脑。', '你看，这是我的新手机。'], 'h-kan.webp'),
 '电影': ('diànyǐng', 'dt.', 'phim, điện ảnh', 'dianying', [('田', 'Bộ điền (电)'), ('彡', 'Bộ sam (影)')], ['看电影', '中国电影'], ['我想去电影院看电影。', '我很喜欢看中国电影。'], 'h-dianying.webp'),
 '事': ('shì', 'dt.', 'việc, sự việc', 'shi', [('亅', 'Bộ quyết'), ('一', 'Bộ nhất')], ['有事', '没事'], ['我下午有事。', '你有什么事？'], 'h-shi.webp'),
 '上课': ('shàngkè', 'đgt.', 'lên lớp, đi học', 'shangke', [('一', 'Bộ nhất (上)'), ('讠', 'Bộ ngôn (课)')], ['八点上课'], ['我们八点上课。', '明天你上课吗？'], 'h-shangke.webp'),
 '呢': ('ne', 'trợ.', 'trợ từ cuối câu (nhấn mạnh, xác nhận)', 'ne', [('口', 'Bộ khẩu'), ('尼', 'ni (phần phải)')], [], ['我下午还有事呢。', '妹妹会做菜呢。'], 'h-ne.webp'),
 '半': ('bàn', 'số.', 'một nửa, rưỡi', 'ban', [('丷', 'hai chấm'), ('十', 'Bộ thập')], ['两点半', '八点半'], ['现在九点半。', '我们两点半见吧。'], 'h-ban.webp'),
 '下课': ('xiàkè', 'đgt.', 'tan học', 'xiake', [('一', 'Bộ nhất (下)'), ('讠', 'Bộ ngôn (课)')], ['四点半下课'], ['我们几点下课？', '我四点半下课。'], 'h-xiake.webp'),
 '在': ('zài', 'đgt.', 'ở, tại', 'zai', [('土', 'Bộ thổ'), ('丨', 'nét sổ')], ['在超市', '在电影院'], ['妈妈在超市。', '你在哪儿？'], 'h-zai.webp'),
 '家': ('jiā', 'dt.', 'nhà', 'jia', [('宀', 'Bộ miên: mái nhà'), ('豕', 'Bộ thỉ')], ['在家', '我家'], ['我在家。', '明天我不在家。'], 'h-jia.webp'),
 '里': ('li / lǐ', 'dt.', 'trong, bên trong', 'li', [('田', 'Bộ điền'), ('土', 'Bộ thổ')], ['家里', '超市里'], ['我在家里呢。', '超市里有很多东西。'], 'h-li.webp'),
 '晚上': ('wǎnshang', 'dt.', 'buổi tối', 'wanshang', [('日', 'Bộ nhật (晚)'), ('一', 'Bộ nhất (上)')], ['晚上好', '晚上九点'], ['晚上我在家。', '晚上七点我们去看电影。'], 'h-wanshang.webp'),
 '医院': ('yīyuàn', 'dt.', 'bệnh viện', 'yiyuan', [('匚', 'Bộ phương (医)'), ('阝', 'Bộ phụ (院)')], ['去医院', '在医院'], ['我爸爸在医院。', '明天上午我去医院。'], 'h-yiyuan.webp'),
 '上班': ('shàngbān', 'đgt.', 'đi làm, vào ca', 'shangban', [('一', 'Bộ nhất (上)'), ('王', 'Bộ ngọc (班)')], ['八点上班', '去医院上班'], ['我早上八点上班。', '妈妈去医院上班。'], 'h-shangban.webp'),
 '店': ('diàn', 'dt.', 'cửa hàng, cửa tiệm', 'dian4', [('广', 'Bộ nghiễm: mái nhà'), ('占', 'chiêm')], ['店里', '去店里'], ['店里有很多菜。', '我去店里买东西。'], 'h-dian4.webp'),
 '菜': ('cài', 'dt.', 'thức ăn, món ăn, rau', 'cai', [('艹', 'Bộ thảo: cỏ'), ('采', 'thái')], ['买菜', '做菜'], ['我去店里买些菜。', '妈妈做的菜非常好吃。'], 'h-cai.webp'),
 '分钟': ('fēnzhōng', 'lượng.', 'phút (khoảng thời gian)', 'fenzhong', [('刀', 'Bộ đao (分)'), ('钅', 'Bộ kim (钟)')], ['十分钟', '五分钟'], ['我们休息十分钟。', '我们看十分钟电影吧。'], 'h-fenzhong.webp'),
 '后': ('hòu', 'dt.', 'sau, sau đó', 'hou', [('厂', 'Bộ hán'), ('口', 'Bộ khẩu')], ['十分钟后', '下课后'], ['我十分钟后去。', '下课后我去超市。'], 'h-hou.webp'),
}
SACH1 = ['现在', '点', '早上', '上午', '分', '课', '下午', '见', '吧']
SACH2 = ['电影院', '看', '电影', '事', '上课', '呢', '半', '下课']
SACH3 = ['在', '家', '里', '晚上', '医院', '上班', '店', '菜', '分钟', '后']
ALLW = SACH1 + SACH2 + SACH3
for h in V: V_MEAN[h] = V[h][2]
_da = []
for h in ALLW:
    _da.append(h)
    for t in V[h][5] + V[h][6]:
        bad = kiem(t, 7, _da)
        if bad: print('!! ví dụ vượt từ đã học:', h, t, bad)


def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=z(py), vi=z(vi), a=M + a + '.mp3')


K1 = [L('白家月', '现在几点？', 'Xiànzài jǐ diǎn?', 'Bây giờ là mấy giờ rồi?', 'k1-1'),
      L('安妮', '早上八点四十。', 'Zǎoshang bā diǎn sìshí.', '8 giờ 40 sáng.', 'k1-2'),
      L('白家月', '我上午十点十分有课。', 'Wǒ shàngwǔ shí diǎn shí fēn yǒu kè.', 'Mình có tiết học lúc 10 giờ 10 phút sáng.', 'k1-3'),
      L('安妮', ['好的，', '我们下午两点见吧。'], ['Hǎo de,', 'wǒmen xiàwǔ liǎng diǎn jiàn ba.'], ['Ừ,', 'vậy chúng ta gặp nhau lúc 2 giờ chiều nhé.'], 'k1-4')]
K2 = [L('李文', ['下午我想去电影院看电影，', '你去吗？'], ['Xiàwǔ wǒ xiǎng qù diànyǐngyuàn kàn diànyǐng,', 'nǐ qù ma?'],
        ['Chiều nay mình muốn đi xem phim ở rạp chiếu phim.', 'Bạn có đi không?'], 'k2-1'),
      L('白家月', '我不想去，下午还有事。', 'Wǒ bù xiǎng qù, xiàwǔ hái yǒu shì.', 'Mình không muốn đi. Chiều nay mình còn có việc.', 'k2-2'),
      L('李文', '好的。明天呢？', 'Hǎo de. Míngtiān ne?', 'Ừ. Vậy ngày mai thì sao?', 'k2-3'),
      L('白家月', ['我明天下午两点还上课呢，', '四点半下课。'], ['Wǒ míngtiān xiàwǔ liǎng diǎn hái shàngkè ne,', 'sì diǎn bàn xiàkè.'],
        ['2 giờ chiều mai mình phải lên lớp,', '4 giờ rưỡi tan học.'], 'k2-4')]
K3 = [L('王一雪', '喂，你在哪儿呢？', 'Wèi, nǐ zài nǎr ne?', 'A lô, anh đang ở đâu thế?', 'k3-1'),
      L('刘明', '我在家里呢。', 'Wǒ zài jiā li ne.', 'Anh đang ở nhà.', 'k3-2'),
      L('王一雪', '我晚上六点半下班。', 'Wǒ wǎnshang liù diǎn bàn xiàbān.', 'Em tan làm lúc 6 rưỡi tối.', 'k3-3'),
      L('刘明', '我八点去医院上班。', 'Wǒ bā diǎn qù yīyuàn shàngbān.', '8 giờ anh đến bệnh viện làm việc.', 'k3-4'),
      L('王一雪', '好的，你去店里买些菜吧。', 'Hǎo de, nǐ qù diàn li mǎi xiē cài ba.', 'Vâng, anh ra cửa hàng mua ít thức ăn nhé.', 'k3-5'),
      L('刘明', '好，我十分钟后去。', 'Hǎo, wǒ shí fēnzhōng hòu qù.', 'Ừ, 10 phút nữa anh đi.', 'k3-6')]
BK1 = ('打电话', 'Bạch Gia Nguyệt và Annie đang nói chuyện điện thoại.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在校园里', 'Lý Văn gặp Bạch Gia Nguyệt trong khuôn viên trường.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在办公室', 'Vương Nhất Tuyết đang gọi điện cho Lưu Minh từ phòng làm việc.', M + 'nhom-k3.webp', M + 'k3-all.mp3')


# ================= slide riêng của bài (chép từ Bài 5/6) =================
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




def np_(name, rows):
    """Ngữ pháp (cô chốt 21/12/2026): CHỈ slide ví dụ, không slide câu hỏi."""
    return vd_slide(f'Ngữ pháp · {name} · Ví dụ', rows)


out = []
TEN = ('我晚上六点半下班', 'Wǒ wǎnshang liù diǎn bàn xiàbān', 'Em tan làm lúc 6 rưỡi tối')
out.append(cover_hsk1('第七课', TEN[0], 'Bài 7 · ' + TEN[2]))
out.append(banner(B1, 7, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('现在几点？', 'Nghe hiểu và nói thời gian xảy ra sự việc'), ('我们下午两点见吧。', 'Trợ từ ngữ khí “吧” (1): đề nghị, thương lượng'),
                                              ('我下午还有事呢。', 'Trợ từ ngữ khí “呢” (2): xác nhận sự việc'), ('她上午十点半上课。', 'Vị trí phó từ, từ chỉ thời gian làm trạng ngữ')]))
# 1. ôn tập (Bài 6 + bài cũ hơn)
V_MEAN.update({'手机': 'điện thoại di động', '超市': 'siêu thị', '出租车': 'xe taxi', '好吃': 'ngon', '电脑': 'máy tính'})
out.append(noi_tu('Ôn tập · 复习 · Nối từ (Bài 5–6)', [('shǒujī', '手机'), ('chāoshì', '超市'), ('chūzūchē', '出租车'), ('hǎochī', '好吃'), ('diànnǎo', '电脑')],
                  ['ngon', 'máy tính', 'siêu thị', 'xe taxi', 'điện thoại di động'], tab='sc'))
out.append(review_qa('明天你去哪儿？你怎么去？', '明天我去……，我坐……去。', ('hong', 'yaoyao')))
out.append(review_qa('今天几月几号？你想做什么？', '今天……月……号，我想……。', ('mac', 'yaoyao')))
# 2. khởi động: 热身 sách (6 đồng hồ)
out.append(guess([('8:15', ''), ('15:20', ''), ('10:10', ''), ('13:45', ''), ('12:30', ''), ('18:00', '')],
                 [(2, M + 'ws-1.webp'), (4, M + 'ws-2.webp'), (3, M + 'ws-3.webp'), (1, M + 'ws-4.webp'), (5, M + 'ws-5.webp'), (0, M + 'ws-6.webp')]))
for e in out[-1]['els']:
    if e.get('n') == 'Pinyin' or (e['id'].startswith('gp')): e['hid'] = 1
    if e['id'] == '20': e['tx']['p'][0]['runs'][0]['t'] = 'Chọn hình đồng hồ tương ứng với các mốc thời gian sau.'
    if e['id'].startswith('gh'): e['tx']['p'][0]['runs'][0]['sz'] = 26.0
# 3. BÀI KHÓA 1
out += bk('Bài khóa 1', BK1, K1, ())
out.append(word_cards_n('Từ mới (1)', SACH1, M + 'tm1.mp3'))
for h in SACH1:
    out.append(vocab_slide(h, 'Bài khóa 1 · 生词'))
    if h == '点':
        out.append(grid_slide('Mở rộng · Giờ đúng: số + 点', [('一点', 'yī diǎn', '1:00'), ('两点', 'liǎng diǎn', '2:00 (không nói 二点)'), ('三点', 'sān diǎn', '3:00'),
                                                         ('六点', 'liù diǎn', '6:00'), ('九点', 'jiǔ diǎn', '9:00'), ('十二点', "shí'èr diǎn", '12:00')], 3,
                              note='Hỏi giờ: 现在几点？ · 2 giờ nói 两点'))
    if h == '分':
        out.append(np_('Cách nói giờ (1): 点 · 分', [('现在八点十分。', ['八点十分'], 'Bây giờ là 8 giờ 10 phút.'), ('现在九点零五分。', ['九点零五分'], 'Bây giờ là 9 giờ 5 phút.'),
                                               ('现在十点四十。', ['十点四十'], 'Bây giờ là 10 giờ 40.')]))
        out.append(grid_slide('Ngữ pháp · Cách nói giờ (1) · 大声朗读', [('九点', 'jiǔ diǎn', '9:00'), ('二十点', 'èrshí diǎn', '20:00'), ('十五点四十', 'shíwǔ diǎn sìshí', '15:40'),
                                                                 ('二十一点十分', 'èrshíyī diǎn shí fēn', '21:10'), ('二十二点零五', "èrshí'èr diǎn líng wǔ", '22:05')], 3,
                              note='Giờ chẵn: 点 · giờ lẻ thêm 分 (có thể bỏ) · 十分 không bỏ 分 · dưới 10 phút đọc thêm 零', zsz=28.0))
    if h == '下午':
        out.append(grid_slide('Mở rộng · Các buổi trong ngày', [('早上', 'zǎoshang', 'sáng sớm'), ('上午', 'shàngwǔ', 'buổi sáng'), ('中午', 'zhōngwǔ', 'buổi trưa'),
                                                          ('下午', 'xiàwǔ', 'buổi chiều'), ('晚上', 'wǎnshang', 'buổi tối')], 5,
                              note='Buổi + giờ: 上午十点 · 中午十二点 · 下午两点'))
        out.append(np_('Buổi + giờ', [('上午十点十分', ['上午'], '10 giờ 10 phút sáng'), ('中午十二点', ['中午'], '12 giờ trưa'),
                                                    ('下午两点', ['下午'], '2 giờ chiều'), ('早上八点四十', ['早上'], '8 giờ 40 sáng')]))
        out.append(gram_list('Ngữ pháp · 时间的表达 (2) · Cách nói giờ', '点 + 分 nói thời điểm · 上午、中午、下午、晚上 nói khoảng thời gian, phía sau thêm giờ.',
                             [('现在八点十分。', ['八点十分'], 'Bây giờ là 8 giờ 10 phút.'), ('我上午十点十分有课。', ['上午十点十分'], 'Tôi có tiết lúc 10 giờ 10 phút sáng.'),
                              ('我们下午两点见吧。', ['下午两点'], 'Chúng ta gặp lúc 2 giờ chiều nhé.')], note='Thứ tự: buổi → giờ (点) → phút (分)'))
    if h == '见':
        out.append(mr_slide('Mở rộng · ……见', 'h-jian.webp', [('再见', 'zàijiàn', 'tạm biệt', '老师，再见！'), ('明天见', 'míngtiān jiàn', 'mai gặp', '明天见！'),
                                                           ('下午见', 'xiàwǔ jiàn', 'chiều gặp', '我们下午见。')], note='thời gian + 见: hẹn gặp lúc nào'))
    if h == '吧':
        out.append(np_('“吧” (1)', [('我们下午三点见吧。', ['吧'], 'Chúng ta gặp lúc 3 giờ chiều nhé.'), ('你去超市买吧。', ['吧'], 'Bạn đi siêu thị mua nhé.'),
                                  ('我们去西安饭店吃晚饭吧。', ['吧'], 'Chúng ta đến nhà hàng Tây An ăn tối nhé.')]))
        out.append(gram_list('Ngữ pháp · 语气助词“吧” (1)', '“吧” đọc thanh nhẹ (ba), đứng cuối câu: đề nghị, bàn bạc, khuyên nhủ, yêu cầu.',
                             [('我们下午三点见吧。', ['吧'], 'Chúng ta gặp lúc 3 giờ chiều nhé.'), ('你去超市买吧。', ['吧'], 'Bạn đi siêu thị mua nhé.'),
                              ('我们去西安饭店吃晚饭吧。', ['吧'], 'Chúng ta đến nhà hàng Tây An ăn tối nhé.')], note='Câu + 吧。 → giọng nhẹ nhàng, lịch sự (≠ 吗 hỏi)'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in ['现在', '点', '上午', '课', '见']],
                  ['gặp, gặp mặt', 'tiết học, giờ học', 'bây giờ, hiện tại', 'buổi sáng', 'giờ']))
out += flash_slides(SACH1, 'Bài khóa 1', 71)
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, ())
# 4. BÀI KHÓA 2
out += bk('Bài khóa 2', BK2, K2, ())
out.append(word_cards_n('Từ mới (2)', SACH2, M + 'tm2.mp3'))
for h in SACH2:
    out.append(vocab_slide(h, 'Bài khóa 2 · 生词'))
    if h == '电影':
        out.append(mr_slide('Mở rộng · 看 + …', 'h-kan.webp', [('看电影', 'kàn diànyǐng', 'xem phim', '我想看电影。'), ('看书', 'kàn shū', 'đọc sách', '我在家看书。'),
                                                          ('看电视', 'kàn diànshì', 'xem ti vi', '爸爸在家看电视。')], note='看: xem, nhìn, đọc'))
    if h == '事':
        out.append(mr_slide('Mở rộng · 有事 · 没事', 'h-shi.webp', [('有事', 'yǒu shì', 'có việc (bận)', '我下午有事。'), ('没事', 'méi shì', 'không có gì, không sao', '没事，我们明天见。')],
                            note='有事 ⟷ 没事'))
    if h == '呢':
        out.append(np_('“呢” (2)', [('我明天下午两点还上课呢。', ['呢'], '2 giờ chiều mai tôi còn phải lên lớp đấy.'), ('妹妹会做两个菜呢。', ['呢'], 'Em gái biết làm hai món đấy.'),
                                  ('李文下午还有事呢。', ['呢'], 'Chiều nay Lý Văn còn có việc đấy.')]))
        out.append(gram_list('Ngữ pháp · 语气助词“呢” (2)', '“呢” đứng cuối câu trần thuật, xác nhận một sự thật. Cấu trúc: ……呢。',
                             [('我明天下午两点还上课呢。', ['呢'], '2 giờ chiều mai tôi còn lên lớp đấy.'), ('妹妹会做两个菜呢。', ['呢'], 'Em gái biết làm hai món đấy.'),
                              ('李文下午还有事呢。', ['呢'], 'Chiều nay Lý Văn còn có việc đấy.')], note='Bài 4: 你呢？(hỏi lại) · Bài 7: ……呢。(xác nhận)'))
    if h == '下课':
        out.append(mr_slide('Mở rộng · 上 ⟷ 下', 'h-xiake.webp', [('上课', 'shàngkè', 'vào học', '我们八点上课。'), ('下课', 'xiàkè', 'tan học', '我们四点半下课。'),
                                                            ('上班 · 下班', 'shàngbān · xiàbān', 'đi làm · tan làm', '妈妈五点下班。')], note='上 (bắt đầu) ⟷ 下 (kết thúc)'))
out.append(np_('Vị trí trạng ngữ', [('我不想去。', ['不'], 'Tôi không muốn đi.'), ('妹妹很高兴。', ['很'], 'Em gái rất vui.'),
                                                   ('她上午十点半上课。', ['上午十点半'], 'Cô ấy lên lớp lúc 10 rưỡi sáng.')]))
out.append(boxes('Ngữ pháp · Vị trí trạng ngữ', 'Phó từ và từ chỉ thời gian làm trạng ngữ thường đứng TRƯỚC động từ / tính từ.',
                 [{'h': 'Phó từ', 'f': 'S + 不/很/也/还 + V/Adj', 'm': 'đứng trước động từ, tính từ', 'ex': ['我不想去。', '妹妹很高兴。'], 'hl': ['不', '很']},
                  {'h': 'Thời gian', 'f': 'S + thời gian + V', 'm': 'hoặc thời gian + S + V', 'ex': ['她上午十点半上课。', '下午我想去电影院。'], 'hl': ['上午十点半', '下午']}],
                 'Không nói: 她上课上午十点半。'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ['电影院', '看', '事', '半', '下课']],
                  ['tan học', 'một nửa, rưỡi', 'rạp chiếu phim', 'việc, sự việc', 'xem, nhìn, đọc']))
out += flash_slides(SACH2, 'Bài khóa 2', 72)
c2 = choice_slide('听后选择 · Bài khóa 2', '听两遍', 'Nghe hội thoại hai lượt và chọn đáp án đúng.',
                  [('李文下午想去___。', ['超市', '看电影', '西安饭店'], 1, None), ('白家月明天下午还___。', ['上课', '有事', '去超市'], 0, None)], opt_w=14.0, below=True)
nghe_btn(c2, BK2[3]); out.append(c2)
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, ())
# 5. BÀI KHÓA 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', SACH3, M + 'tm3.mp3'))
for h in SACH3:
    out.append(vocab_slide(h, 'Bài khóa 3 · 生词'))
    if h == '里':
        out.append(mr_slide('Mở rộng · ……里', 'h-li.webp', [('家里', 'jiā li', 'trong nhà', '我在家里呢。'), ('店里', 'diàn li', 'trong cửa hàng', '妈妈在店里。'),
                                                          ('超市里', 'chāoshì li', 'trong siêu thị', '超市里有很多东西。')],
                            note='Sau 家、超市… đọc thanh nhẹ li; trong 里边 đọc thanh 3 lǐ'))
    if h == '晚上':
        out.append(mr_slide('Mở rộng · 晚上', 'h-wanshang.webp', [('晚上好', 'wǎnshang hǎo', 'chào buổi tối', '老师，晚上好！'), ('晚上九点', 'wǎnshang jiǔ diǎn', '9 giờ tối', '我晚上九点休息。')],
                            note='早上好 · 晚上好'))
    if h == '店':
        out.append(mr_slide('Mở rộng · ……店', 'h-dian4.webp', [('饭店', 'fàndiàn', 'nhà hàng', '我们去饭店吃饭吧。'), ('书店', 'shūdiàn', 'hiệu sách', '书店里有很多书。')],
                            note='danh từ + 店: cửa hàng bán gì'))
    if h == '菜':
        out.append(mr_slide('Mở rộng · 菜', 'h-cai.webp', [('买菜', 'mǎi cài', 'mua thức ăn', '我去店里买菜。'), ('做菜', 'zuò cài', 'nấu ăn', '妈妈在家做菜。'),
                                                     ('中国菜', 'Zhōngguó cài', 'món Trung Quốc', '我很喜欢吃中国菜。')], note='菜: rau, thức ăn, món ăn'))
    if h == '后':
        out.append(mr_slide('Mở rộng · ……后', 'h-hou.webp', [('十分钟后', 'shí fēnzhōng hòu', '10 phút sau', '我十分钟后去。'), ('下课后', 'xiàkè hòu', 'sau khi tan học', '下课后我去超市。'),
                                                       ('下班后', 'xiàbān hòu', 'sau khi tan làm', '下班后我去店里买菜。')], note='thời gian / việc + 后: sau…'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in ['家', '晚上', '医院', '上班', '菜']],
                  ['bệnh viện', 'thức ăn, món ăn, rau', 'nhà', 'đi làm, vào ca', 'buổi tối']))
out += flash_slides(SACH3, 'Bài khóa 3', 73)
c3 = choice_slide('听后选择 · Bài khóa 3', '听两遍', 'Nghe hội thoại hai lượt và chọn đáp án đúng.',
                  [('刘明___呢。', ['上班', '买菜', '在家里'], 2, None), ('王一雪___下班。', ['五点', '六点', '六点半'], 2, None)], opt_w=14.0, below=True)
nghe_btn(c3, BK3[3]); out.append(c3)
out.append(qa_slide('Bài khóa 3', '根据课文内容回答问题', 'Trả lời câu hỏi theo nội dung bài khóa.',
                    [('刘明晚上还去做什么？', '他晚上去医院上班。'), ('刘明十分钟后去做什么？', '他十分钟后去店里买些菜。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))
# 6. LUYỆN TẬP — 选词填空, 看图说话 Y NGUYÊN SÁCH (tr.052)
out.append(fill_multi('Bài tập tổng hợp · 综合练习', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['医院', '十二点半', '课', '现在', '见'],
                      [['她星期天没有', '课', '。'], ['我们中午', '十二点半', '下课，下午两点', '见', '吧。'],
                       ['白家月：对不起，我', '现在', '有事呢，你去吧。', '|', '李　文：好的，你忙吧。'],
                       ['王一雪：你今天晚上几点去', '医院', '上班？', '|', '刘　明：晚上八点。']]))
out.append(pic_fill('Bài tập tổng hợp · 综合练习', '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '现在是', '七', '点', '二十', '分。'), ('mt-2.webp', '我们上午', '十点十分见', '吧。'),
                     ('mt-3.webp', '我今天晚上', '九点', '还', '有事', '呢。'), ('mt-4.webp', '妹妹', '两点', '有课。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hỏi đáp theo tình hình thực tế:',
                      'Hỏi giờ và hẹn gặp:', '现在几点？你几点有课？我们几点见？', 'Bây giờ mấy giờ? Mấy giờ bạn có tiết? Chúng ta gặp lúc mấy giờ?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hỏi đáp theo tình hình thực tế:',
                      'Rủ bạn đi xem phim:', '下午我想去看电影，你去吗？明天呢？', 'Chiều nay mình muốn đi xem phim, bạn đi không? Còn ngày mai?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hỏi đáp theo tình hình thực tế:',
                      'Gọi điện hỏi bạn:', '喂，你在哪儿呢？你几点下班 / 下课？', 'A lô, bạn đang ở đâu? Mấy giờ bạn tan làm / tan học?'))
out.append(speak_slide('Luyện nói · 课堂活动', 'Hỏi đáp theo nhóm', 'Ba người một nhóm hỏi nhau giờ ăn trưa, nghỉ, tan học.',
                       [('你几点吃午饭？', 'Mấy giờ bạn ăn trưa?'), ('我十二点吃午饭。', 'Mình ăn trưa lúc 12 giờ.'), ('你几点休息？', 'Mấy giờ bạn nghỉ?'),
                        ('我一点休息。', 'Mình nghỉ lúc 1 giờ.'), ('你几点下课？', 'Mấy giờ bạn tan học?'), ('我下午四点下课。', 'Mình tan học lúc 4 giờ chiều.')],
                       side=M + 'nhom-k2.webp', rh=9.4, y0=28.0, zsz=26))
TALK = [('今天星期一，我很忙。', 'Hôm nay thứ Hai, tôi rất bận.'), ('早上八点，我去上课。', '8 giờ sáng, tôi đi học.'),
        ('我上午八点半有课，十一点半下课。', 'Tôi có tiết lúc 8 rưỡi sáng, 11 rưỡi tan học.'), ('十二点，我和同学去吃面条儿。', '12 giờ, tôi và bạn học đi ăn mì.'),
        ('下午两点，我还有课呢。', '2 giờ chiều, tôi còn có tiết đấy.'), ('我们四点半下课。', 'Chúng tôi tan học lúc 4 rưỡi.'),
        ('下课后，我去超市买些牛奶。', 'Tan học xong, tôi đi siêu thị mua ít sữa.'), ('晚上六点，我在家里吃晚饭。', '6 giờ tối, tôi ăn tối ở nhà.'),
        ('妈妈做的菜非常好吃。', 'Món mẹ nấu rất ngon.'), ('晚上七点半，我和姐姐去电影院看电影。', '7 rưỡi tối, tôi và chị gái đi rạp xem phim.'),
        ('我们坐出租车去。', 'Chúng tôi đi taxi.'), ('晚上十点，我休息。', '10 giờ tối, tôi nghỉ ngơi.')]
for k in range(3):
    out.append(speak_slide(f'Luyện nói · 说一说 ({k + 1}/3)', 'Bài nói mẫu', 'Kể về một ngày của em: mấy giờ làm gì, ở đâu.',
                           TALK[k * 4:(k + 1) * 4], box_title='我的一天 · Một ngày của tôi', rh=12.4, y0=26.0, zsz=30))
for zh, _ in TALK:
    bad = kiem(zh, 8)
    if bad: print('!! bài nói mẫu vượt từ đã học:', zh, bad)
out.append(fill_multi('Ngữ pháp · 语法 · 完成对话', '完成对话', 'Hoàn thành hội thoại (theo sách).', ['下午几', '两点', '上午八点', '下午四点', '下午'],
                      [['A：我们', '下午几', '点见？　B：我们下午', '两点', '见吧。'], ['A：你上午去上课，是吗？　B：对，我', '上午八点', '有课。'],
                       ['A：我们', '下午', '去超市吧。', '|', 'B：对不起，我', '下午四点', '有课。']], grammar=True))
out.append(fill_multi('Ngữ pháp · 语法 · 吧 · 呢 · 吗', '选词填空', 'Chọn 吧, 呢 hoặc 吗 điền vào chỗ trống.', ['吧', '呢', '吗'],
                      [['你下午有课', '吗', '？'], ['我们去超市', '吧', '。'], ['我明天还上课', '呢', '。'], ['喂，你在哪儿', '呢', '？']], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['上课', '她', '十点半', '上午'], '她上午十点半上课。', 'Cô ấy lên lớp lúc 10 rưỡi sáng.'),
                                                   (['去', '不想', '我', '电影院'], '我不想去电影院。', 'Tôi không muốn đi rạp chiếu phim.'),
                                                   (['见', '下午', '我们', '吧'], '我们下午见吧。', 'Chiều nay chúng ta gặp nhé.'),
                                                   (['家里', '在', '我', '呢'], '我在家里呢。', 'Tôi đang ở nhà.')]))
out.append(bo_thu([('晚', '日 + 免', '→ wǎn'), ('早', '日 + 十', '→ zǎo'), ('想', '相 + 心', '→ xiǎng'), ('您', '你 + 心', '→ nín')],
                  '日  心', 'rìzìpáng · xīnzìdǐ', 'Các chữ có 日 / 心 liên quan đến gì?', '日: mặt trời, thời gian (晚, 早) · 心: tâm trí, tình cảm (想, 您)'))
out.append(tap_viet([('点', 'diǎn', '八点', '现在八点。'), ('课', 'kè', '上课', '我上午有课。'), ('看', 'kàn', '看电影', '我想去看电影。'), ('家', 'jiā', '在家', '我在家里呢。')]))
out.append(tong_ket(SACH1 + SACH2, SACH3, [('Buổi + 点 + 分', '我上午十点十分有课。'), ('……吧。 · ……呢。', '我们下午两点见吧。'),
                                         ('S + thời gian / phó từ + V', '她上午十点半上课。')], 'Bài khóa 1–2', 'Bài khóa 3', ' '))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (1/3)', SACH1, 1))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (2/3)', SACH2, 10))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (3/3)', SACH3, 18))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Làm SBT Bài 7, chụp ảnh nộp Google Classroom',
                       '3.  Quay video kể về một ngày của em (mấy giờ làm gì)', '☆ Bài tập khuyến khích',
                       '1.  Chơi các trò ở gian Du Nghệ Uyển', '2.  Viết thời gian biểu một ngày của em bằng tiếng Trung']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 8'))
print('MISS pinyin:', sorted(MISS))
finish(out)
