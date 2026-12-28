TEN = '你的铅笔呢？'; VI = 'Bút chì của bạn đâu?'; BIA = 'bk1'
TU = '''fangjian 房间 fángjiān căn_phòng phong 9.86 10.90
chuang 床 chuáng cái_giường giuong 12.86 13.57
dianshi 电视 diànshì ti_vi tv 15.92 16.90
zhuozi 桌子 zhuōzi cái_bàn ban 19.14 19.87
yizi 椅子 yǐzi cái_ghế ghe 22.54 23.27
qianbi 铅笔 qiānbǐ bút_chì but 25.50 26.62
shu 书 shū sách sach
shubao 书包 shūbāo cặp_sách cap 28.73 29.76
limian 里面 lǐmian bên_trong trong 31.83 32.73
shangbian 上边 shàngbian bên_trên tren 34.82 35.63
xiabian 下边 xiàbian bên_dưới duoi
zuobian 左边 zuǒbian bên_trái trai
youbian 右边 yòubian bên_phải phai
airen 矮 ǎi thấp,_lùn lun 38.02 38.66'''
THEM = '上，下=shàng, xià;向上看=xiàng shàng kàn;里=lǐ;上=shang;下=xià;左=zuǒ;右=yòu;小矮人=xiǎo ǎirén;七个=qī ge;找=zhǎo;东西=dōngxi;钱包=qiánbāo;眼镜=yǎnjìng;向=xiàng;看电视=kàn diànshì'
IMG = {'phong': ('14', 834, 394, 1118, 632), 'giuong': 'bed', 'tv': 'television', 'ban': ('30', 2268, 562, 2372, 672), 'ghe': 'chair', 'but': 'pencil', 'sach': 'books', 'cap': 'backpack',
 'trong': 'package@50,58,80 ; cat-face@50,34,40', 'tren': 'package@50,68,60 ; cat-face@50,24,40', 'duoi': 'package@50,32,60 ; cat-face@50,78,40', 'trai': 'package@66,54,60 ; cat-face@20,58,38', 'phai': 'package@34,54,60 ; cat-face@80,58,38', 'lun': 'giraffe@30,48,90 ; mouse@78,78,34',
 'bk1': ('14', 1392, 118, 1882, 380), 'bk2': ('14', 1376, 432, 1892, 714), 'tr1': ('18', 108, 168, 358, 462), 'tr2': ('18', 374, 166, 622, 458), 'tr3': ('18', 116, 490, 362, 784), 'tr4': ('18', 380, 486, 622, 768),
 'tA': ('18', 812, 164, 852, 230), 'tB': ('18', 910, 166, 990, 228), 'tC': ('18', 1056, 166, 1108, 230), 'tD': ('18', 1160, 176, 1246, 224),
 'r5': ('18', 846, 524, 938, 602), 'r6': ('18', 1078, 530, 1184, 600), 'r7': ('18', 836, 670, 944, 742), 'r8': ('18', 1098, 672, 1164, 746),
 'catban': ('30', 2268, 562, 2372, 672), 'len': 'boy@40,56,72 ; up-arrow@84,30,30', 'xuong': 'boy@40,56,72 ; down-arrow@84,70,30', 'sangtrai': 'boy@62,54,70 ; left-arrow@16,54,30', 'sangphai': 'boy@38,54,70 ; right-arrow@84,54,30'}
IMG['ban'] = 'x-table'; IMG.pop('catban')
MUCTIEU = [('phong', 'Gọi tên đồ vật trong phòng'), ('but', 'Hỏi: …của bạn đâu?'), ('tren', 'Nói vật ở trên, ở trong')]
ON = [('2-day', '你早上几点起床？|Buổi sáng bạn dậy lúc mấy giờ?', '我六点起床。|Mình dậy lúc 6 giờ.'), ('mao', '小猫在哪儿？|Mèo con ở đâu?', '小猫在这儿。|Mèo con ở đây.')]
KHOI = ['shubao', 'qianbi', 'chuang', 'zhuozi', 'yizi', 'dianshi']
BANG = '''2 2.35 4.88 姐姐，你的铅笔呢？|Chị ơi, bút chì của chị đâu?
2 5.82 7.98 在我的书包里。|Ở trong cặp của chị.
2 9.11 11.12 你的书包在哪儿？|Cặp của chị ở đâu?
2 12.07 13.26 在桌子上。|Ở trên bàn.
2 15.56 19.34 你们看，这是七个小矮人的房间，|Các bạn nhìn này, đây là phòng của bảy chú lùn,
2 19.68 24.09 里面有小床、小桌子和小椅子。|bên trong có giường nhỏ, bàn nhỏ và ghế nhỏ.
2 24.87 26.55 电视在哪儿呢？|Thế ti vi ở đâu?
2 27.56 29.92 房间里面没有电视。|Trong phòng không có ti vi.
4 6.46 10.97 妈妈，我的铅笔呢？/在书包里。|Mẹ ơi, bút chì của con đâu?/Ở trong cặp.
4 12.10 15.69 我的书包呢？/在椅子上。|Cặp của con đâu?/Ở trên ghế.
4 16.81 20.47 我的钱包呢？/在房间里。|Ví của anh đâu?/Ở trong phòng.
4 21.38 25.77 我的眼镜呢？/在你的鼻子上。|Kính của anh đâu?/Ở trên mũi của anh.
5 6.71 9.00 里面没有苹果。|Bên trong không có táo.
5 11.91 14.53 我的书在书包里。|Sách của mình ở trong cặp.
5 17.51 20.45 我弟弟有很多铅笔。|Em trai mình có rất nhiều bút chì.
5 23.41 25.42 猫在桌子上。|Con mèo ở trên bàn.'''
BAI = [
 ('tu', 'fangjian', '这是我的房间。|Đây là phòng của mình.', '我的房间很大。|Phòng của mình rất to.'),
 ('tu', 'chuang', '这是谁的床？|Đây là giường của ai?', '我的床很小。|Giường của mình rất nhỏ.'),
 ('tu', 'dianshi', '我喜欢看电视。|Mình thích xem ti vi.', '房间里没有电视。|Trong phòng không có ti vi.'),
 ('tu', 'zhuozi', '这是老师的桌子。|Đây là bàn của cô giáo.'),
 ('tu', 'yizi', '请坐这个椅子。|Mời bạn ngồi cái ghế này.', '我有一个小椅子。|Mình có một cái ghế nhỏ.'),
 ('tu', 'qianbi', '这是谁的铅笔？|Đây là bút chì của ai?', '你的铅笔呢？|Bút chì của bạn đâu?'),
 ('mr', '书|shū|Mở rộng: 书 + 包 = 书包', ['shu', 'shubao']),
 ('tu', 'shubao', '你的书包真大！|Cặp của bạn to thật!', '我的书包呢？|Cặp của mình đâu?'),
 ('thay', '你的……呢？||Hỏi xem đồ của bạn đâu', '你要什么？|Bạn cần gì?', '我的{}呢？|{} của mình đâu?', [('qianbi', '铅笔', 'Bút chì'), ('shubao', '书包', 'Cặp sách'), ('shu', '书', 'Sách'), ('yizi', '椅子', 'Ghế')]),
 ('tu', 'limian', '书包里面有书。|Trong cặp có sách.', '苹果在里面。|Quả táo ở bên trong.'),
 ('tu', 'shangbian', '小猫在上边。|Mèo con ở trên.', '书在桌子上。|Sách ở trên bàn.|r-sach'),
 ('mr', '小猫在哪儿？|Xiǎo māo zài nǎr?|Mở rộng: mèo con ở đâu?', ['shangbian', 'xiabian', 'limian', 'zuobian', 'youbian']),
 ('thay', '小猫在哪儿？||Bấm tranh rồi nói cả câu', '小猫在哪儿？', '小猫在{}。|Mèo con ở {}.', [('shangbian', '上边', 'bên trên'), ('xiabian', '下边', 'bên dưới'), ('limian', '里面', 'bên trong'), ('zuobian', '左边', 'bên trái'), ('youbian', '右边', 'bên phải')]),
 ('tu', 'airen', '他的个子很矮。|Bạn ấy rất thấp.', '这个桌子很矮。|Cái bàn này rất thấp.'),
 ('bk', 1, 'bk1', ['姐姐，你的铅笔呢？', '在我的书包里。', '你的书包在哪儿？', '在桌子上。'], '她的铅笔在哪儿？|Bút chì của chị ấy ở đâu?', ['cap', 'ghe', 'giuong'], '她的书包呢？|Còn cặp của chị ấy?', ['ban', 'ghe', 'giuong']),
 ('bk', 2, 'bk2', ['你们看，这是七个小矮人的房间，', '里面有小床、小桌子和小椅子。', '电视在哪儿呢？', '房间里面没有电视。'], '房间里没有什么？|Trong phòng không có gì?', ['tv', 'ghe', 'giuong']),
 ('truyen', '找东西|zhǎo dōngxi|Truyện nhỏ: Tìm đồ', [('tr1', '妈妈，我的铅笔呢？/在书包里。'), ('tr2', '我的书包呢？/在椅子上。'), ('tr3', '我的钱包呢？/在房间里。'), ('tr4', '我的眼镜呢？/在你的鼻子上。')]),
 ('ve', '上，下，左，右||Vừa đọc vừa chỉ tay', (3, 4.97, 91.52), [('len', '上，下，左，右，上，下，左，右，|Trên, dưới, trái, phải,'), ('xuong', '在上边，在下边，在左边，在右边，|Ở trên, ở dưới, bên trái, bên phải,'), ('sangtrai', '向上看，向下看，|Nhìn lên trên, nhìn xuống dưới,'), ('sangphai', '向左看，向右看。|Nhìn sang trái, nhìn sang phải.')])]
IMG['r-sach'] = 'x-table@50,62,90 ; books@50,30,40'
NOI = [('你的书包在哪儿？', '在桌子上。'), ('你的铅笔呢？', '在我的书包里。'), ('你要做什么？', '我要看电视。|Mình muốn xem ti vi.')]
XEP = ['我的 书包 在 桌子 上。|Cặp của mình ở trên bàn.', '你的 铅笔 在 哪儿？|Bút chì của bạn ở đâu?', '房间 里面 没有 电视。|Trong phòng không có ti vi.', '我的 书 在 书包 里。|Sách của mình ở trong cặp.', '小猫 在 椅子 上。|Mèo con ở trên ghế.', '弟弟 有 很多 铅笔。|Em trai có rất nhiều bút chì.']
NOUN = ['fangjian', 'chuang', 'dianshi', 'zhuozi', 'yizi', 'qianbi', 'shu', 'shubao', 'shuijiao', 'qichuang', 'pingguo', 'mao', 'gou', 'niunai']
TV = ['fangjian', 'chuang', 'dianshi', 'zhuozi', 'yizi', 'qianbi', 'shubao', 'limian', 'shangbian', 'airen', 'yao', 'qichuang', 'shuijiao', 'keyi']
GAMES = ['nghe', 'bong', 'the', 'khac']; DAI = ['hop', 'matthan', 'lohinh']; MAT = ['qianbi', 'shubao', 'shu', 'yizi', 'dianshi']
KHAC = [(['zhuozi', 'yizi', 'chuang', 'gou'], 3), (['shangbian', 'qianbi', 'xiabian', 'limian'], 1), (['shu', 'shubao', 'qianbi', 'niunai'], 3), (['zuobian', 'youbian', 'shuijiao', 'shangbian'], 2), (['mao', 'dianshi', 'yu', 'niao'], 1)]
VIET = '上下书'
NGHE = [('我的书包呢？/在椅子上。', ['yizi', 'zhuozi', 'chuang']), ('你要做什么？/我要看电视。', ['dianshi', 'shu', 'chuang']), ('小猫在哪儿？/小猫在里面。|Mèo con ở đâu?/Mèo con ở bên trong.', ['limian', 'shangbian', 'xiabian']), ('这是谁的铅笔？/这是我的铅笔。|Đây là bút chì của ai?/Đây là bút chì của mình.', ['qianbi', 'shu', 'shubao'])]
THEO = [('bk1', '姐姐，你的铅笔呢？'), ('cap', '在我的书包里。'), ('ban', '在桌子上。'), ('tv', '房间里面没有电视。'), ('sach', '我的书在书包里。'), ('tren', '小猫在上边。')]
KHAU = [('but', '你的铅笔在哪儿？|Bút chì của bạn ở đâu?', '在书包里。|Ở trong cặp.', '在'), ('tren', '小猫在哪儿？', '小猫在上边。', '上'), ('tv', '你喜欢看电视吗？|Bạn thích xem ti vi không?', '喜欢。|Mình thích.', '喜欢'), ('phong', '你的房间里有什么？|Phòng của bạn có gì?', '有床、桌子和椅子。|Có giường, bàn và ghế.', '床|桌子|椅子|电视|书'), ('cap', '书包里有什么？|Trong cặp có gì?', '有书和铅笔。|Có sách và bút chì.', '书|铅笔')]
TEST = {'nghe': [('里面没有苹果。', ['tA', 'tB', 'tC', 'tD'], 1), ('我的书在书包里。', ['tA', 'tB', 'tC', 'tD'], 2), ('我弟弟有很多铅笔。', ['tA', 'tB', 'tC', 'tD'], 0), ('猫在桌子上。', ['tA', 'tB', 'tC', 'tD'], 3)],
 'rtf': [('看电视|xem ti vi', 'r5', 0), ('桌子和椅子|bàn và ghế', 'r6', 1), ('在上边|ở bên trên', 'r7', 0), ('在里面|ở bên trong', 'r8', 1)]}
TEST['dien'] = (['在', '呢', '里', '有'], [('我的书包（　）？/在桌子上。|Cặp của mình đâu?/Ở trên bàn.', 1), ('铅笔（　）哪儿？/在椅子上。|Bút chì ở đâu?/Ở trên ghế.', 0), ('房间里（　）什么？/有小床。|Trong phòng có gì?/Có giường nhỏ.', 3), ('你的书在哪儿？/在书包（　）。|Sách của bạn ở đâu?/Ở trong cặp.', 2)])
THEMNGHE = [('我的铅笔呢？/在床上。|Bút chì của mình đâu?/Ở trên giường.', ['chuang', 'yizi', 'zhuozi']), ('你晚上几点看电视？/八点。|Buổi tối bạn xem ti vi lúc mấy giờ?/8 giờ.', ['~8:00', '~6:00', '~10:00']), ('小狗在哪儿？/在房间里。|Chó con ở đâu?/Ở trong phòng.', ['fangjian', 'xuexiao', 'shangdian'])]
HOP = [('Nhìn tranh, trả lời', 'duoi', '小猫在哪儿？', '小猫在下边。', ''), ('Nói tiếng Trung', '', 'Cặp của mình đâu?', '我的书包呢？', ''), ('Làm động tác', '', '请坐在椅子上！', 'Ngồi lên ghế', 'và đọc lại cả câu'), ('Kể 3 đồ vật', 'phong', '房间里有什么？', '有床、桌子和椅子。', '')]
BTVN = 'làm Bài tập YCT 2 – Bài 3 và Bài test 3, vẽ căn phòng của con rồi giới thiệu, quay video nộp lên Google Classroom.'
