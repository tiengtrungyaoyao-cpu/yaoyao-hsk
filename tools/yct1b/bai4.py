TEN = '我家有四口人。'; VI = 'Nhà mình có 4 người.'; BIA = 'bk1'
TU = ''
THEM = '一个=yí ge;一个人=yí ge rén;三个=sān ge;两个=liǎng ge;一口=yì kǒu;一只=yì zhī;小狗=xiǎo gǒu;小猫=xiǎo māo;豆豆=Dòudou;多多=Duōduo;也=yě;爱=ài;的=de;嘿=hēi;不是=bú shì;你家=nǐ jiā;好爸爸=hǎo bàba;好妈妈=hǎo māma;好哥哥=hǎo gēge;好姐姐=hǎo jiějie;几个=jǐ ge;哪个=nǎge'
IMG = {'co': 'open-hands@50,66,64 ; red-apple@50,30,36', 'may': 'input-numbers@36,46,62 ; red-question-mark@82,30,36', 'mieng': 'man@24,46,40 ; woman@50,46,40 ; boy@76,54,34', 'va': 'plus', 'khongco': 'open-hands@50,60,66 ; cross-mark@50,26,34', 'cai': 'index-pointing-up',
 'n3': 'man@22,46,42 ; woman@50,46,42 ; boy@78,54,34', 'n4': 'man@16,42,38 ; woman@39,42,38 ; girl@61,52,32 ; boy@83,56,28', 'n5': 'old-man@12,42,32 ; man@31,42,32 ; woman@50,42,32 ; girl@69,50,28 ; boy@87,54,26', '1nguoi': 'person-standing', '2chi': 'girl@34,50,60 ; girl@68,52,54',
 'bk1': ('17', 80, 120, 572, 412), 'bk2': ('17', 74, 456, 572, 738), 'tr1': ('17', 710, 474, 982, 642), 'tr2': ('17', 984, 468, 1252, 644), 'tr3': ('17', 724, 646, 994, 814), 'tr4': ('17', 1000, 650, 1254, 788),
 'vbo': ('17', 1650, 108, 1754, 304), 'vme': ('17', 1438, 262, 1562, 428), 'vanh': ('17', 1668, 392, 1828, 570), 'vchi': ('17', 1478, 518, 1574, 678), 'vnha': ('17', 1616, 662, 1770, 828),
 't1': ('17', 2226, 170, 2298, 234), 't2': ('17', 2214, 236, 2304, 298), 't3': ('17', 2214, 302, 2304, 364), 't4': ('17', 2212, 368, 2302, 430),
 'dA': ('17', 2136, 478, 2190, 570), 'dB': ('17', 2366, 474, 2442, 572), 'dC': ('17', 2136, 572, 2214, 664), 'dD': ('17', 2364, 574, 2442, 680)}
MUCTIEU = [('n4', 'Nói nhà mình có mấy người'), ('mama', 'Gọi tên người trong nhà'), ('khongco', 'Nói có và không có')]
ANH_CU = {'you': 'co', 'ji': 'may', 'kou': 'mieng', 'he2': 'va', 'meiyou': 'khongco', 'ge': 'cai'}
ON = [('3-nuoc', '你是哪国人？', '我是越南人。'), ('3-cogiao', '她是谁？', '她是老师。')]
KHOI = ['baba', 'mama', 'gege', 'jiejie', 'meimei', 'laoshi']
BANG = '''2 3.89 6.23 你家有几口人？|Nhà bạn có mấy người?
2 7.25 14.33 四口人，爸爸、妈妈、哥哥和我。|Bốn người: bố, mẹ, anh trai và mình.
2 17.44 19.87 你有姐姐吗？|Bạn có chị gái không?
2 21.39 25.15 没有。我有一个妹妹。|Không có. Mình có một em gái.
3 5.29 11.54 我家有三口人，爸爸、妈妈和我。|Nhà mình có ba người: bố, mẹ và mình.
3 12.83 19.22 我爱爸爸妈妈，爸爸妈妈也爱我。|Mình yêu bố mẹ, bố mẹ cũng yêu mình.
3 20.76 32.84 我有一只小狗和一只小猫。/小狗叫豆豆，小猫叫多多。|Mình có một chú chó con và một chú mèo con./Chó con tên là Đậu Đậu, mèo con tên là Đa Đa.
3 33.82 39.65 豆豆爱多多，多多也爱豆豆。|Đậu Đậu yêu Đa Đa, Đa Đa cũng yêu Đậu Đậu.
5 8.84 9.55 爸爸|bố
5 16.58 17.90 一个人|một người
5 24.94 27.22 爸爸和妈妈|bố và mẹ
5 37.40 39.65 她是我姐姐。|Chị ấy là chị gái mình.'''
BAI = [
 ('tu', 'baba', '他是我爸爸。|Đây là bố mình.', '我爸爸是老师。|Bố mình là thầy giáo.'),
 ('tu', 'mama', '她是我妈妈。|Đây là mẹ mình.', '妈妈很高兴。|Mẹ rất vui.'),
 ('tu', 'jia', '我家|nhà mình', '你家|nhà bạn'),
 ('tu', 'gege', '他是我哥哥。|Đây là anh trai mình.', '哥哥叫明明。|Anh trai tên là Minh Minh.'),
 ('tu', 'jiejie', '她是我姐姐。', '姐姐很好。|Chị gái rất tốt.'),
 ('tu', 'meimei', '妹妹叫月月。|Em gái tên là Nguyệt Nguyệt.'),
 ('thay', '他是谁？||Bấm tranh rồi giới thiệu', '她是谁？', '{}。|{}.', [('baba', '他是我爸爸', 'Đây là bố mình'), ('mama', '她是我妈妈', 'Đây là mẹ mình'), ('gege', '他是我哥哥', 'Đây là anh trai mình'), ('jiejie', '她是我姐姐', 'Đây là chị gái mình')]),
 ('tu', 'you', '我有哥哥。|Mình có anh trai.|gege', '你有妹妹吗？|Bạn có em gái không?|meimei'),
 ('tu', 'ji', '几？|Mấy?', '一、二、三……几？|Một, hai, ba… mấy?'),
 ('tu', 'kou', '四口人|bốn người|n4', '你家有几口人？'),
 ('tu', 'he2', '爸爸和妈妈', '你和我|bạn và mình|2-quen'),
 ('thay', '你家有几口人？||Đếm rồi trả lời', '你家有几口人？', '我家有{}口人。|Nhà mình có {} người.', [('n3', '三', '3'), ('n4', '四', '4'), ('n5', '五', '5')]),
 ('bk', 1, 'bk1', ['你家有几口人？', '四口人，爸爸、妈妈、哥哥和我。'], '他家有几口人？|Nhà bạn ấy có mấy người?', ['#4', '#3', '#5']),
 ('tu', 'meiyou', '我没有哥哥。|Mình không có anh trai.', '他没有姐姐。|Bạn ấy không có chị gái.'),
 ('tu', 'ge', '一个人|một người|1nguoi', '我有两个姐姐。|Mình có hai chị gái.|2chi'),
 ('thay', '你有……吗？||Hỏi bạn xem', '你有姐姐吗？', '我有一个{}。|Mình có một {}.', [('meimei', '妹妹', 'em gái'), ('gege', '哥哥', 'anh trai'), ('jiejie', '姐姐', 'chị gái')]),
 ('bk', 2, 'bk2', ['你有姐姐吗？', '没有。我有一个妹妹。'], '他有谁？|Bạn ấy có ai?', ['meimei', 'jiejie', 'gege']),
 ('truyen', '我的家|wǒ de jiā|Truyện nhỏ: Nhà của mình', [('tr1', '我家有三口人，爸爸、妈妈和我。'), ('tr2', '我爱爸爸妈妈，爸爸妈妈也爱我。'), ('tr3', '我有一只小狗和一只小猫。/小狗叫豆豆，小猫叫多多。'), ('tr4', '豆豆爱多多，多多也爱豆豆。')]),
 ('ve', '我爱我的家|wǒ ài wǒ de jiā|Đọc theo nhịp', (4, 2.36, 82.68), [('vbo', '爸爸，爸爸，好爸爸，我爱好爸爸。|Bố ơi, bố ơi, người bố tốt, con yêu bố.'), ('vme', '妈妈，妈妈，好妈妈，我爱好妈妈。|Mẹ ơi, mẹ ơi, người mẹ tốt, con yêu mẹ.'), ('vanh', '哥哥，哥哥，好哥哥，我爱好哥哥。|Anh ơi, anh ơi, người anh tốt, em yêu anh.'), ('vchi', '姐姐，姐姐，好姐姐，我爱好姐姐。|Chị ơi, chị ơi, người chị tốt, em yêu chị.'), ('vnha', '我爱我的家，嘿，我爱我的家。|Mình yêu nhà mình, hê, mình yêu nhà mình.')])]
NOI = [('你家有几口人？', '四口人。|Bốn người.'), ('你有姐姐吗？', '没有。|Không có.'), ('他是谁？|Đây là ai?', '他是我哥哥。')]
XEP = ['我家 有 四口 人。|Nhà mình có bốn người.', '你 有 姐姐 吗？|Bạn có chị gái không?', '我 有 一个 妹妹。|Mình có một em gái.', '他 是 我 哥哥。|Đây là anh trai mình.', '你家 有 几口 人？|Nhà bạn có mấy người?', '我 没有 哥哥。|Mình không có anh trai.']
THEM += ';几口=jǐ kǒu'
NOUN = ['baba', 'mama', 'gege', 'jiejie', 'meimei', 'jia', 'laoshi', 'zhongguo', 'yuenan', 'riben', 'gaoxing', 'zaijian', 'ta', 'ta1']
TV = ['baba', 'mama', 'jia', 'gege', 'jiejie', 'meimei', 'you', 'ji', 'kou', 'he2', 'meiyou', 'ge', 'shei', 'ren']
GAMES = ['the', 'chem', 'cau', 'khac']; DAI = ['hop', 'matthan', 'lohinh']; MAT = ['baba', 'mama', 'gege', 'jiejie', 'meimei']
KHAC = [(['baba', 'mama', 'zhongguo', 'gege'], 2), (['jiejie', 'meimei', 'gege', 'qi'], 3), (['yuenan', 'jia', 'riben', 'zhongguo'], 1), (['you', 'meiyou', 'er', 'shi4'], 2)]
VIET = '爸妈有口'
NGHE = [('你家有几口人？/我家有五口人。|Nhà bạn có mấy người?/Nhà mình có năm người.', ['n5', 'n3', 'n4']), ('他是谁？/他是我爸爸。|Đây là ai?/Là bố mình.', ['baba', 'mama', 'gege']), ('你有妹妹吗？/没有，我有一个哥哥。|Bạn có em gái không?/Không, mình có một anh trai.', ['gege', 'meimei', 'jiejie']), ('你妈妈是哪国人？/我妈妈是越南人。|Mẹ bạn là người nước nào?/Mẹ mình là người Việt Nam.', ['3-coviet', '3-cotrung', '3-comy'])]
THEO = [('bk1', '你家有几口人？'), ('n4', '四口人，爸爸、妈妈、哥哥和我。'), ('bk2', '你有姐姐吗？'), ('meimei', '没有。我有一个妹妹。'), ('n3', '我家有三口人，爸爸、妈妈和我。'), ('vnha', '我爱我的家。|Mình yêu nhà mình.')]
KHAU = [('n4', '你家有几口人？', '我家有四口人。', '口|人'), ('jiejie', '你有姐姐吗？', '没有。', '有'), ('gege', '他是谁？|Đây là ai?', '他是我哥哥。', '哥哥'), ('mama', '你妈妈是哪国人？|Mẹ con là người nước nào?', '我妈妈是越南人。|Mẹ mình là người Việt Nam.', '人')]
TEST = {'tf': [('爸爸', 't1', 1), ('一个人', 't2', 0), ('爸爸和妈妈', 't3', 0), ('她是我姐姐。', 't4', 1)],
 'tranh': (['dA', 'dB', 'dC', 'dD'], [('我家有四口人。', 2), ('我有一个姐姐。|Mình có một chị gái.', 0), ('他是我哥哥。', 1), ('妈妈，再见！|Con chào mẹ!', 3)])}
THEMNGHE = [('我家有三口人。', ['n3', 'n4', 'n5']), ('她是我妈妈。', ['mama', 'baba', 'jiejie']), ('你有哥哥吗？/没有，我有两个姐姐。|Bạn có anh trai không?/Không, mình có hai chị gái.', ['2chi', 'gege', '1nguoi'])]
HOP = [('Đếm và nói', 'n5', '他家有几口人？', '他家有五口人。', ''), ('Trả lời thật', '', '你有妹妹吗？', '我有一个妹妹。', ''), ('Nói tiếng Trung', 'mama', 'Mình yêu mẹ.', '我爱妈妈。', ''), ('Ôn Bài 3', '3-comy', '他是哪国人？', '他是美国人。', '')]
BTVN = 'làm Bài tập YCT 1 – Bài 4, vẽ gia đình rồi giới thiệu từng người, quay video nộp lên Google Classroom.'
