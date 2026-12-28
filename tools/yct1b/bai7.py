TEN = '这是谁的狗？'; VI = 'Đây là chó của ai?'; BIA = 'bk1'
TU = '''shu3 鼠 shǔ chuột chuot 4.98 5.82 3
niu 牛 niú trâu,_bò trau 8.57 9.22 3
hu3 虎 hǔ hổ ho 12.25 13.01 3
tu4 兔 tù thỏ tho 15.77 16.43 3
long 龙 lóng rồng rong 19.37 20.07 3
she 蛇 shé rắn ran 22.98 23.77 3
ma3 马 mǎ ngựa ngua 26.57 27.37 3
yang 羊 yáng dê,_cừu de 30.17 30.87 3
hou 猴 hóu khỉ khi 33.81 34.51 3
ji1 鸡 jī gà ga 37.39 37.96 3
zhu 猪 zhū lợn lon 44.59 45.03 3'''
THEM = '明明=Míngming;小鱼=xiǎo yú;小猫=xiǎo māo;小狗=xiǎo gǒu;小鸟=xiǎo niǎo;小牛=xiǎo niú;小羊=xiǎo yáng;汪=wāng;喵=miāo;哞=mōu;咩=miē;你追我赶=nǐ zhuī wǒ gǎn;热闹=rènao;在=zài;喜欢=xǐhuan;那个=nàge;多多=Duōduo;属=shǔ;一只=yì zhī;两只=liǎng zhī;小熊猫=xiǎo xióngmāo;很多=hěn duō;不是=bú shì;动物歌=dòngwù gē;十二生肖=shí\'èr shēngxiào'
IMG = {'chuot': 'mouse', 'trau': 'ox', 'ho': 'tiger', 'tho': 'rabbit', 'rong': 'dragon', 'ran': 'snake', 'ngua': 'horse', 'de': 'ewe', 'khi': 'monkey', 'ga': 'rooster', 'lon': 'pig',
 'gan': 'backhand-index-pointing-down@50,30,50 ; dog@50,74,50', 'xa': 'backhand-index-pointing-left@72,44,46 ; cat@22,62,36', 'xem': 'eyes', 'oday': 'round-pushpin', 'okia': 'mountain@66,46,66 ; right-arrow@20,60,34', 'nhieu': 'fish@24,28,34 ; fish@64,24,34 ; fish@44,54,34 ; fish@80,60,34 ; fish@20,78,34 ; fish@60,84,30', 'nhieuchim': 'bird@24,28,34 ; bird@64,24,34 ; bird@44,54,34 ; bird@80,60,34 ; bird@20,78,34',
 'bk1': ('29', 2014, 120, 2556, 412), 'bk2': ('29', 2012, 446, 2540, 750), 'v1': ('33', 1004, 196, 1196, 374), 'v2': ('33', 842, 324, 950, 490), 'v3': ('33', 996, 454, 1144, 626), 'v4': ('33', 818, 576, 948, 760),
 't1': ('33', 1534, 168, 1578, 230), 't2': ('33', 1532, 232, 1586, 296), 't3': ('33', 1516, 296, 1596, 364), 't4': ('33', 1510, 362, 1600, 430), 'dA': ('33', 1424, 468, 1506, 568), 'dB': ('33', 1648, 480, 1754, 542), 'dC': ('33', 1418, 566, 1512, 664), 'dD': ('33', 1658, 556, 1736, 656)}
MUCTIEU = [('mao', 'Gọi tên các con vật'), ('gou', 'Hỏi: đây là… của ai?'), ('nhieu', 'Nói ở đây, ở kia có rất nhiều')]
ANH_CU = {'zhe': 'gan', 'na4': 'xa', 'kan': 'xem', 'zher': 'oday', 'nar4': 'okia', 'duo': 'nhieu'}
ON = [('6-voi', '谁的鼻子长？', '大象的鼻子长。'), ('6-cao', '你爸爸的个子高吗？', '我爸爸的个子很高。')]
KHOI = ['daxiang', 'changjinglu', 'mao', 'gou', 'yu', 'niao']
BANG = '''2 2.84 5.02 这是谁的狗？|Đây là chó của ai?
2 6.08 7.79 这是我的狗。|Đây là chó của mình.
2 9.40 11.66 那是谁的猫？|Kia là mèo của ai?
2 12.43 14.52 那是明明的猫。|Kia là mèo của Minh Minh.
2 17.82 21.78 你看，这儿有很多小鱼。|Bạn nhìn này, ở đây có rất nhiều cá con.
2 22.73 26.91 你看，那儿有很多小鸟。|Bạn nhìn kìa, ở kia có rất nhiều chim nhỏ.
5 8.79 9.51 鸟|chim
5 16.35 17.55 长耳朵|tai dài
5 24.90 27.69 这儿有很多小鸟。|Ở đây có rất nhiều chim nhỏ.
5 35.53 37.79 看那儿，在那儿。|Nhìn kìa, ở kia kìa.'''
BAI = [
 ('tu', 'mao', '我有一只猫。|Mình có một con mèo.', '猫的眼睛很大。|Mắt mèo rất to.'),
 ('tu', 'gou', '你有小狗吗？|Bạn có chó con không?', '我的狗很大。|Chó của mình rất to.'),
 ('tu', 'yu', '我有小鱼。|Mình có cá con.', '小鱼没有手。|Cá con không có tay.'),
 ('tu', 'niao', '小鸟很小。|Chim nhỏ rất bé.', '小鸟没有耳朵吗？|Chim nhỏ không có tai à?'),
 ('tu', 'zhe', '这是我的狗。', '这是谁的鱼？|Đây là cá của ai?|yu'),
 ('tu', 'na4', '那是明明的猫。', '那是什么？|Kia là con gì?'),
 ('thay', '这是什么？||Bấm con vật rồi trả lời', '这是什么？|Đây là con gì?', '这是{}。|Đây là {}.', [('mao', '猫', 'mèo'), ('gou', '狗', 'chó'), ('yu', '鱼', 'cá'), ('niao', '鸟', 'chim')]),
 ('thay', '那是谁的……？||Bấm người rồi trả lời', '那是谁的狗？|Kia là chó của ai?', '那是{}的狗。|Kia là chó của {}.', [('baba', '爸爸', 'bố'), ('jiejie', '姐姐', 'chị gái'), ('5-ong', '爷爷', 'ông'), ('laoshi', '老师', 'cô giáo')]),
 ('bk', 1, 'bk1', ['这是谁的狗？', '这是我的狗。', '那是谁的猫？', '那是明明的猫。'], '明明有什么？|Minh Minh có con gì?', ['mao', 'gou', 'niao']),
 ('tu', 'kan', '你看，小鸟！|Bạn nhìn kìa, chim nhỏ!|niao', '看，这是我的家。|Nhìn này, đây là nhà mình.|jia'),
 ('tu', 'zher', '小猫在这儿。|Mèo con ở đây.|mao', '这儿有一只小狗。|Ở đây có một con chó con.|gou'),
 ('tu', 'duo', '很多小鱼|rất nhiều cá con', '这儿有很多人。|Ở đây có rất nhiều người.|4-n5'),
 ('tu', 'nar4', '小狗在那儿。|Chó con ở kia.|gou', '那儿有很多小鸟。|Ở kia có rất nhiều chim nhỏ.|nhieuchim'),
 ('bk', 2, 'bk2', ['你看，这儿有很多小鱼。', '你看，那儿有很多小鸟。'], '那儿有什么？|Ở kia có gì?', ['nhieuchim', 'nhieu', 'gou']),
 ('mr', '十二生肖|shí\'èr shēngxiào|Văn hóa: 12 con giáp của Trung Quốc (1)', ['shu3', 'niu', 'hu3', 'tu4', 'long', 'she']),
 ('mr', '十二生肖|shí\'èr shēngxiào|Văn hóa: 12 con giáp của Trung Quốc (2)', ['ma3', 'yang', 'hou', 'ji1', 'gou', 'zhu']),
 ('thay', '你属什么？||Con tuổi con gì?', '你属什么？|Bạn tuổi con gì?', '我属{}。|Mình tuổi {}.', [('hou', '猴', 'khỉ'), ('ji1', '鸡', 'gà'), ('gou', '狗', 'chó'), ('zhu', '猪', 'lợn'), ('shu3', '鼠', 'chuột')]),
 ('ve', '动物歌|dòngwù gē|Đọc và bắt chước tiếng con vật', (4, 2.50, 92.58), [('v1', '小狗小狗，汪汪汪。|Chó con chó con, gâu gâu gâu.'), ('v2', '小猫小猫，喵喵喵。|Mèo con mèo con, meo meo meo.'), ('v3', '小牛小牛，哞哞哞。|Bò con bò con, ụm bò ụm bò.'), ('v4', '小羊小羊，咩咩咩。|Cừu con cừu con, be be be.'), ('gou', '你追我赶真热闹！|Đuổi nhau chạy nhảy thật là vui!')])]
NOI = [('这是谁的狗？', '这是我的狗。'), ('那是什么？', '那是小鸟。|Kia là chim nhỏ.'), ('你有小猫吗？|Bạn có mèo con không?', '有，我有两只。|Có, mình có hai con.')]
XEP = ['这 是 谁的 狗？|Đây là chó của ai?', '那 是 明明 的 猫。|Kia là mèo của Minh Minh.', '这儿 有 很多 小鱼。|Ở đây có rất nhiều cá con.', '你看， 那儿 有 小鸟。|Nhìn kìa, ở kia có chim nhỏ.', '小猫 在 这儿。|Mèo con ở đây.', '我 有 一只 小狗。|Mình có một con chó con.']
NOUN = ['mao', 'gou', 'yu', 'niao', 'shu3', 'niu', 'hu3', 'tu4', 'long', 'she', 'ma3', 'yang', 'hou', 'ji1', 'zhu', 'daxiang', 'changjinglu', 'erduo', 'shou']
TV = ['mao', 'gou', 'yu', 'niao', 'zhe', 'na4', 'kan', 'zher', 'duo', 'nar4', 'de', 'shei', 'da', 'xiao', 'chang']
GAMES = ['nghe', 'bong', 'nha', 'cau']; DAI = ['hop', 'lohinh', 'matthan']; MAT = ['mao', 'gou', 'yu', 'niao', 'hou', 'zhu']
NHA = ([['动物', 'dòngwù', 'Con vật'], ['身体', 'shēntǐ', 'Cơ thể'], ['家人', 'jiārén', 'Người trong nhà'], ['数字', 'shùzì', 'Con số']], [['mao', 'yu', 'niao', 'hu3'], ['erduo', 'shou', 'bizi'], ['baba', 'nainai', 'didi'], ['shier', 'jiu']])
KHAC = [(['mao', 'gou', 'shou', 'yu'], 2), (['zhe', 'na4', 'niao', 'zher'], 2), (['long', 'hu3', 'ma3', 'mama'], 3), (['bizi', 'zhu', 'erduo', 'yanjing'], 1)]
VIET = '鸟马牛'
NGHE = [('这是谁的鱼？/这是我弟弟的鱼。|Đây là cá của ai?/Là cá của em trai mình.', ['yu', 'mao', 'niao']), ('你属什么？/我属虎。|Bạn tuổi con gì?/Mình tuổi hổ.', ['ho', 'tho', 'rong']), ('你看，那儿有很多小鸟。', ['nhieuchim', 'nhieu', 'gou']), ('那是什么？/那是大象，鼻子真长！|Kia là con gì?/Là voi, mũi dài thật!', ['6-voi', '6-huou', 'lon'])]
THEO = [('gou', '这是谁的狗？'), ('gou', '这是我的狗。'), ('mao', '那是明明的猫。'), ('nhieu', '你看，这儿有很多小鱼。'), ('nhieuchim', '你看，那儿有很多小鸟。'), ('khi', '我属猴。|Mình tuổi khỉ.')]
KHAU = [('gou', '这是什么？', '这是狗。|Đây là chó.', '狗'), ('mao', '你有小猫吗？', '我有一只小猫。|Mình có một con mèo con.', '有'), ('ho', '你属什么？', '我属鸡。|Mình tuổi gà.', '属|鼠|牛|虎|兔|龙|蛇|马|羊|猴|鸡|狗|猪'), ('niao', '那是谁的鸟？|Kia là chim của ai?', '那是爷爷的鸟。|Kia là chim của ông.', '的')]
TEST = {'tf': [('鸟', 't1', 0), ('长耳朵', 't2', 0), ('这儿有很多小鸟。', 't3', 1), ('看那儿，在那儿。', 't4', 1)],
 'tranh': (['dA', 'dB', 'dC', 'dD'], [('我的鱼在这儿。|Cá của mình ở đây.', 3), ('我很喜欢小鸟。|Mình rất thích chim nhỏ.', 2), ('小猫，你几岁？|Mèo con ơi, em mấy tuổi?', 1), ('那个小狗叫多多。|Con chó kia tên là Đa Đa.', 0)])}
THEMNGHE = [('这是我的小兔。|Đây là thỏ con của mình.', ['tho', 'chuot', 'mao']), ('这儿有很多小鱼。|Ở đây có rất nhiều cá con.', ['nhieu', 'nhieuchim', 'yu']), ('你属龙吗？/不是，我属蛇。|Bạn tuổi rồng à?/Không, mình tuổi rắn.', ['ran', 'rong', 'ngua'])]
THEM += ';小兔=xiǎo tù'
HOP = [('Bắt chước', '', '小猫小猫！', 'Kêu 喵喵喵', 'cả đội cùng kêu'), ('Nhìn tranh, trả lời', 'gou', '这是什么？', '这是狗。', ''), ('Nói tiếng Trung', 'mao', 'Kia là mèo của ai?', '那是谁的猫？', ''), ('Ôn Bài 6', 'bizi', 'Chỉ vào mũi rồi nói', '我的鼻子', '')]
BTVN = 'làm Bài tập YCT 1 – Bài 7, giới thiệu con vật con thích và hỏi cả nhà tuổi con gì, quay video nộp lên Google Classroom.'
