TEN = '你的个子真高！'; VI = 'Bạn cao thật đấy!'; BIA = 'bk2'
TU = '''zui 嘴巴 zuǐba miệng mieng
daxiang 大象 dàxiàng con_voi voi
changjinglu 长颈鹿 chángjǐnglù hươu_cao_cổ huou'''
THEM = '小蝌蚪=xiǎo kēdǒu;找=zhǎo;我们=wǒmen;你们=nǐmen;四条腿=sì tiáo tuǐ;没有尾巴=méiyǒu wěiba;爱=ài;头=tóu;肩膀=jiānbǎng;膝盖=xīgài;脚=jiǎo;这是=zhè shì;不是=bú shì;很大=hěn dà'
IMG = {'mieng': 'mouth', 'voi': 'elephant', 'huou': 'giraffe', 'cua': 'girl@34,46,60 ; ear@80,60,38', 'nho': 'mouse@50,64,46', 'to': 'elephant@50,50,96', 'dai': 'woman@50,50,90', 'cao': 'giraffe@50,50,96', 'dang': 'child@28,66,44 ; up-arrow@52,46,18 ; man-standing@78,48,84', 'that': 'star-struck',
 'matnho': 'panda', 'taito': 'elephant', 'thap': 'child@50,62,56', 'matto': 'owl', 'taidai': 'rabbit-face', 'tay': 'hand-with-fingers-splayed',
 'bk1': ('25', 1352, 108, 1804, 408), 'bk2': ('25', 1342, 438, 1816, 712), 'tr1': ('29', 74, 154, 328, 452), 'tr2': ('29', 334, 154, 594, 452), 'tr3': ('29', 72, 456, 326, 804), 'tr4': ('29', 332, 458, 594, 796),
 's1': ('25', 1966, 508, 2116, 678), 's2': ('25', 2104, 694, 2278, 870), 's3': ('25', 2396, 668, 2516, 870), 's4': ('25', 2470, 486, 2548, 650),
 't1': ('29', 916, 170, 1018, 228), 't2': ('29', 930, 236, 1004, 298), 't3': ('29', 916, 300, 1024, 362), 't4': ('29', 916, 364, 1016, 428), 'dA': ('29', 848, 476, 970, 562), 'dB': ('29', 1068, 464, 1162, 572), 'dC': ('29', 848, 574, 914, 666), 'dD': ('29', 1082, 572, 1150, 664)}
MUCTIEU = [('yanjing', 'Gọi tên các bộ phận trên mặt'), ('cao', 'Tả: to, nhỏ, dài, cao'), ('that', 'Khen: 真高！真大！')]
ANH_CU = {'de': 'cua', 'xiao': 'nho', 'da': 'to', 'chang': 'dai', 'gezi': 'dang', 'zhen': 'that', 'gao': 'cao'}
ON = [('5-maytuoi', '你几岁？', '我八岁。'), ('5-ong', '你爷爷多大？|Ông bạn bao nhiêu tuổi?', '他六十岁。|Ông 60 tuổi.')]
KHOI = ['toufa', 'yanjing', 'bizi', 'erduo', 'shou']
BANG = '''2 2.71 5.95 妹妹的眼睛很小，|Mắt em gái rất nhỏ,
2 6.59 8.71 耳朵很小，|tai rất nhỏ,
2 9.21 10.83 手不大，|tay không to,
2 11.40 13.89 头发不长。|tóc không dài.
2 17.97 21.21 你的个子真高！|Bạn cao thật đấy!
2 21.86 25.08 你的鼻子真长！|Mũi bạn dài thật đấy!
4 7.53 16.51 你是我们的妈妈吗？/我不是。你们的妈妈眼睛很大。|Cô có phải là mẹ của chúng cháu không?/Không phải. Mẹ các cháu mắt rất to.
4 17.75 25.87 你是我们的妈妈吗？/我不是。你们的妈妈有四条腿。|Cô có phải là mẹ của chúng cháu không?/Không phải. Mẹ các cháu có bốn chân.
4 27.34 37.08 你是我们的妈妈吗？/我不是。你们的妈妈没有尾巴。|Cô có phải là mẹ của chúng cháu không?/Không phải. Mẹ các cháu không có đuôi.
4 38.14 48.94 你是我们的妈妈吗？/我是你们的妈妈。我爱你们。/妈妈！妈妈！|Cô có phải là mẹ của chúng cháu không?/Mẹ là mẹ của các con đây. Mẹ yêu các con./Mẹ ơi! Mẹ ơi!
5 9.22 10.03 眼睛|mắt
5 15.87 16.80 头发|tóc
5 22.04 22.81 手|tay
5 30.29 31.07 鼻子|mũi'''
BAI = [
 ('tu', 'toufa', '我有头发。|Mình có tóc.', '弟弟没有头发。|Em trai không có tóc.|5-emtrai'),
 ('tu', 'yanjing', '我有两个眼睛。|Mình có hai mắt.'),
 ('tu', 'bizi', '你有几个鼻子？|Bạn có mấy cái mũi?'),
 ('tu', 'erduo', '我有两个耳朵。|Mình có hai cái tai.'),
 ('tu', 'shou', '我有两个手。|Mình có hai tay.'),
 ('mr', '嘴巴|zuǐba|Mở rộng: chỉ vào mặt mình nhé', ['toufa', 'yanjing', 'bizi', 'zui', 'erduo']),
 ('tu', 'de', '我的耳朵|tai của mình', '妹妹的眼睛|mắt của em gái'),
 ('thay', '我的……||Chỉ vào người rồi nói', '谁的？|Của ai?', '我的{}|{} của mình', [('toufa', '头发', 'tóc'), ('yanjing', '眼睛', 'mắt'), ('bizi', '鼻子', 'mũi'), ('erduo', '耳朵', 'tai'), ('shou', '手', 'tay')]),
 ('tu', 'xiao', '妹妹的手很小。|Tay em gái rất nhỏ.', '我的鼻子很小。|Mũi mình rất nhỏ.|bizi'),
 ('tu', 'da', '爸爸的手很大。|Tay bố rất to.|tay', '我的家很大。|Nhà mình rất to.|jia'),
 ('tu', 'chang', '姐姐的头发很长。|Tóc chị gái rất dài.', '我的头发不长。|Tóc mình không dài.|5-be8'),
 ('mr', '大 小 长||Con vật nào, tả thế nào?', ['da', 'xiao', 'chang']),
 ('bk', 1, 'bk1', ['妹妹的眼睛很小，', '耳朵很小，', '手不大，', '头发不长。'], '妹妹的什么很小？|Cái gì của em gái rất nhỏ?', ['yanjing', 'jia', 'laoshi']),
 ('tu', 'gezi', '我的个子不大。|Vóc dáng mình không to.', '你的个子很大。|Vóc dáng bạn rất to.'),
 ('tu', 'gao', '爸爸的个子很高。|Bố rất cao.', '我的个子不高。|Mình không cao.|thap'),
 ('tu', 'zhen', '姐姐的头发真长！|Tóc chị dài thật!|dai', '你的手真小！|Tay bạn nhỏ thật!|shou'),
 ('mr', '大象 — 长颈鹿|dàxiàng — chángjǐnglù|Mở rộng: hai con vật to', ['daxiang', 'changjinglu']),
 ('thay', '真……！||Khen các con vật', '你好！', '{}！|{}!', [('voi', '大象的鼻子真长', 'Mũi voi dài thật'), ('huou', '长颈鹿真高', 'Hươu cao cổ cao thật'), ('taito', '大象的耳朵真大', 'Tai voi to thật'), ('matnho', '你的眼睛真小', 'Mắt bạn nhỏ thật')]),
 ('bk', 2, 'bk2', ['你的个子真高！', '你的鼻子真长！'], '谁的个子高？|Ai cao?', ['huou', 'voi', 'nho'], '谁的鼻子长？|Mũi ai dài?', ['voi', 'huou', 'nho']),
 ('truyen', '小蝌蚪找妈妈|xiǎo kēdǒu zhǎo māma|Truyện nhỏ: Nòng nọc tìm mẹ', [('tr1', '你是我们的妈妈吗？/我不是。你们的妈妈眼睛很大。'), ('tr2', '你是我们的妈妈吗？/我不是。你们的妈妈有四条腿。'), ('tr3', '你是我们的妈妈吗？/我不是。你们的妈妈没有尾巴。'), ('tr4', '你是我们的妈妈吗？/我是你们的妈妈。我爱你们。/妈妈！妈妈！')]),
 ('ve', '头、肩膀、膝盖、脚||Vừa hát vừa chỉ', (3, 1.95, 59.57), [('s1', '头、肩膀、膝盖、脚、膝盖、脚，|Đầu, vai, gối, chân, gối, chân,'), ('s2', '头、肩膀、膝盖、脚、膝盖、脚。|Đầu, vai, gối, chân, gối, chân.'), ('s4', '眼睛、耳朵、嘴巴和鼻子，|Mắt, tai, miệng và mũi,'), ('s3', '头、肩膀、膝盖、脚、膝盖、脚。|đầu, vai, gối, chân, gối, chân.')])]
THEM += ';两个=liǎng ge;几个=jǐ ge'
NOI = [('谁的鼻子长？', '大象的鼻子长。|Mũi voi dài.'), ('你有几个耳朵？|Bạn có mấy cái tai?', '两个。|Hai cái.'), ('你的个子高吗？|Bạn có cao không?', '不高。|Không cao.')]
XEP = ['你的 个子 真 高！|Bạn cao thật đấy!', '妹妹 的 眼睛 很 小。|Mắt em gái rất nhỏ.', '姐姐 的 头发 很 长。|Tóc chị gái rất dài.', '大象 的 鼻子 真 长！|Mũi voi dài thật!', '我 有 两个 耳朵。|Mình có hai cái tai.', '爸爸 的 手 很 大。|Tay bố rất to.']
NOUN = ['toufa', 'yanjing', 'bizi', 'erduo', 'shou', 'zui', 'daxiang', 'changjinglu', 'baba', 'didi', 'yeye', 'jia', 'laoshi', 'yuenan']
TV = ['toufa', 'yanjing', 'bizi', 'erduo', 'shou', 'de', 'xiao', 'da', 'chang', 'gezi', 'zhen', 'gao', 'sui', 'ye']
GAMES = ['chem', 'the', 'cau', 'khac']; DAI = ['hop', 'lohinh', 'dapnhanh']; MAT = ['toufa', 'yanjing', 'bizi', 'erduo', 'shou', 'zui']
KHAC = [(['yanjing', 'bizi', 'erduo', 'baba'], 3), (['da', 'xiao', 'jia', 'gao'], 2), (['daxiang', 'shou', 'toufa', 'zui'], 0), (['shiyi', 'ershi', 'yibai', 'chang'], 3), (['yeye', 'yanjing', 'nainai', 'didi'], 1)]
VIET = '大小手'
NGHE = [('我的鼻子很小。', ['bizi', 'erduo', 'shou']), ('谁的头发很长？/我妈妈的头发很长。|Tóc ai rất dài?/Tóc mẹ mình rất dài.', ['dai', '5-emtrai', 'thap']), ('你的手真大！|Tay bạn to thật!', ['shou', 'yanjing', 'zui']), ('谁的个子很高？/长颈鹿。|Ai rất cao?/Hươu cao cổ.', ['huou', 'nho', 'thap'])]
THEO = [('bk1', '妹妹的眼睛很小，'), ('erduo', '耳朵很小，'), ('huou', '你的个子真高！'), ('voi', '你的鼻子真长！'), ('dai', '姐姐的头发很长。'), ('tr4', '我是你们的妈妈。我爱你们。|Mẹ là mẹ của các con. Mẹ yêu các con.')]
KHAU = [('voi', '谁的鼻子长？', '大象的鼻子长。', '大象'), ('cao', '你爸爸的个子高吗？|Bố con có cao không?', '我爸爸的个子很高。|Bố mình rất cao.', '高'), ('toufa', '你的头发长吗？|Tóc con có dài không?', '我的头发不长。', '长'), ('5-maytuoi', '你几岁？', '我八岁。', '岁')]
TEST = {'tf': [('眼睛', 't1', 1), ('头发', 't2', 0), ('手', 't3', 1), ('鼻子', 't4', 0)],
 'tranh': (['dA', 'dB', 'dC', 'dD'], [('我的鼻子很长。|Mũi mình rất dài.', 0), ('她的头发很长。|Tóc bạn ấy rất dài.', 3), ('他的个子不高。|Bạn ấy không cao.', 2), ('这是我的耳朵。|Đây là tai của mình.', 1)])}
THEMNGHE = [('嘴巴|miệng', ['zui', 'bizi', 'yanjing']), ('长颈鹿真高！|Hươu cao cổ cao thật!', ['huou', 'voi', 'nho']), ('耳朵|tai', ['erduo', 'shou', 'toufa'])]
HOP = [('Làm động tác', '', '眼睛、耳朵、嘴巴、鼻子！', 'Chỉ thật nhanh vào mặt mình', 'cả đội cùng làm'), ('Khen một câu', 'huou', 'Dùng từ 真', '你的个子真高！', ''), ('Nói tiếng Trung', 'dai', 'Tóc chị gái rất dài.', '姐姐的头发很长。', ''), ('Ôn Bài 5', '#60', 'Số này đọc thế nào?', '六十', '')]
BTVN = 'làm Bài tập YCT 1 – Bài 6, vẽ một con vật hoặc một người bạn rồi tả (mắt, mũi, tóc, cao hay thấp), quay video nộp lên Google Classroom.'
