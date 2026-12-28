TEN = '现在几点？'; VI = 'Bây giờ mấy giờ?'; BIA = 'bk1'
TU = '''qichuang 起床 qǐ_chuáng ngủ_dậy day
shuijiao 睡觉 shuì_jiào đi_ngủ ngu
wanshang 晚上 wǎnshang buổi_tối toi
ban4 半 bàn rưỡi,_nửa ~7:30'''
THEM = '纽约=Niǔyuē;北京=Běijīng;悉尼=Xīní;北极=Běijí;一点=yī diǎn;我们=wǒmen;不去=bú qù;零五分=líng wǔ fēn;太早了=tài zǎo le;几个=jǐ ge;三个=sān ge;小鸟=xiǎo niǎo;星期二=Xīngqī\'èr'
IMG = {'day': 'person-in-bed@50,62,72 ; sun@80,22,40', 'ngu': 'sleeping-face@44,54,78 ; crescent-moon@82,24,38', 'toi': 'night-with-stars', 'sang': 'sunrise-over-mountains', 'giay': 'hourglass-not-done', 'phut': 'stopwatch', 'gap': 'waving-hand@50,24,38 ; boy@24,66,46 ; girl@76,66,46', 'somqua': 'yawning-face@42,56,78 ; alarm-clock@82,26,40', 'bayGio': 'mantelpiece-clock',
 'bk1': ('45', 1408, 116, 1802, 391), 'bk2': ('45', 1380, 436, 1848, 676), 'tr1': ('45', 2012, 360, 2266, 580), 'tr2': ('45', 2278, 360, 2530, 580), 'tr3': ('45', 2012, 588, 2266, 808), 'tr4': ('45', 2278, 588, 2530, 768),
 **{f't{q}{t}': ('49', x1, y1, x2, y2) for q, y1, y2 in [(1, 160, 240), (2, 252, 328), (3, 344, 420)] for t, x1, x2 in [('a', 830, 914), ('b', 968, 1048), ('c', 1106, 1186)]},
 'r4': ('49', 826, 520, 888, 592), 'r5': ('49', 1064, 518, 1116, 590), 'r6': ('49', 788, 660, 924, 724), 'r7': ('49', 1054, 660, 1128, 724),
 'h1': ('49', 144, 282, 556, 470), 'h2': ('49', 146, 700, 508, 856)}
MUCTIEU = [('bayGio', 'Hỏi và nói giờ'), ('gap', 'Hẹn bạn mấy giờ gặp'), ('somqua', 'Kêu: sớm quá!')]
ANH_CU = {'xianzai': 'bayGio', 'dian': 'mantel', 'fen': 'phut', 'jian': 'gap', 'zaoshang': 'sang', 'taizaole': 'somqua'}
IMG['mantel'] = 'three-oclock'
ON = [('9-tuan', '今天星期几？', '今天星期五。'), ('shengri', '你的生日是几月几号？', '六月一号。')]

KHOI = ['shi', 'shiyi', 'shier', 'shiwu', 'ershi', 'sanshi']
BANG = '''2 3.30 6.55 妈妈，现在几点？|Mẹ ơi, bây giờ mấy giờ?
2 7.55 10.10 十一点十分。|11 giờ 10 phút.
2 13.28 15.34 明天几点见？|Ngày mai mấy giờ gặp?
2 17.07 18.86 早上五点。|5 giờ sáng.
2 20.21 21.78 太早了！|Sớm quá!
5 6.54 7.59 四点|4 giờ
5 13.13 14.31 七点|7 giờ
5 20.22 21.51 十四号|ngày 14'''
BAI = [
 ('tu', 'dian', '三点|3 giờ|~3:00', '几点？|Mấy giờ?'),
 ('tu', 'xianzai', '现在几点？|Bây giờ mấy giờ?', '现在八点。|Bây giờ 8 giờ.|~8:00'),
 ('thay', '现在几点？||Bấm đồng hồ rồi trả lời', '现在几点？', '现在{}。|Bây giờ {}.', [('~1:00', '一点', '1 giờ'), ('~4:00', '四点', '4 giờ'), ('~6:00', '六点', '6 giờ'), ('~9:00', '九点', '9 giờ'), ('~12:00', '十二点', '12 giờ')]),
 ('tu', 'fen', '一点十分|1 giờ 10 phút|~1:10', '现在十点二十分。|Bây giờ 10 giờ 20 phút.|~10:20'),
 ('mr', '半|bàn|Mở rộng: 7 giờ rưỡi = 七点半', ['ban4']),
 ('thay', '几点几分？||Có cả phút và “rưỡi”', '现在几点？', '现在{}。|Bây giờ {}.', [('~7:10', '七点十分', '7 giờ 10 phút'), ('~2:30', '两点半', '2 giờ rưỡi'), ('~5:15', '五点十五分', '5 giờ 15 phút'), ('~10:30', '十点半', '10 giờ rưỡi')]),
 ('bk', 1, 'bk1', ['妈妈，现在几点？', '十一点十分。'], '现在几点？', ['~11:10', '~10:11', '~2:50']),
 ('tu', 'jian', '明天见！|Mai gặp nhé!', '我们星期天见。|Chủ nhật chúng mình gặp nhé.|@天'),
 ('tu', 'zaoshang', '早上我去学校。|Buổi sáng mình đi học.|xuexiao', '早上七点见。|7 giờ sáng gặp nhé.|~7:00'),
 ('mr', '早上 晚上|zǎoshang wǎnshang|Mở rộng: buổi sáng, buổi tối', ['zaoshang', 'wanshang', 'qichuang', 'shuijiao']),
 ('thay', '你几点……？||Kể một ngày của con', '你几点去学校？|Bạn đi học lúc mấy giờ?', '我{}。|Mình {}.', [('day', '早上六点起床', 'dậy lúc 6 giờ sáng'), ('xuexiao', '早上七点去学校', 'đi học lúc 7 giờ sáng'), ('ngu', '晚上九点睡觉', 'đi ngủ lúc 9 giờ tối')]),
 ('tu', 'taizaole', '四点起床？太早了！|4 giờ dậy á? Sớm quá!|~4:00'),
 ('thay', '明天几点见？||Hẹn giờ gặp bạn', '明天几点见？', '{}见。|{} gặp nhé.', [('~8:00', '八点', '8 giờ'), ('~9:30', '九点半', '9 giờ rưỡi'), ('~3:00', '三点', '3 giờ')]),
 ('bk', 2, 'bk2', ['明天几点见？', '早上五点。', '太早了！'], '明天几点见？', ['~5:00', '~7:00', '~11:00']),
 ('truyen', '现在几点？|Xiànzài jǐ diǎn?|Truyện nhỏ: Bây giờ các nơi mấy giờ?', [('tr1', '纽约现在十二点。|New York bây giờ 12 giờ.'), ('tr2', '北京现在一点。|Bắc Kinh bây giờ 1 giờ.'), ('tr3', '悉尼现在四点。|Sydney bây giờ 4 giờ.'), ('tr4', '北极现在五点。|Bắc Cực bây giờ 5 giờ.')]),
 ('ve', '现在几点？|Xiànzài jǐ diǎn?|Hát cùng cô', (4, 2.86, 46.43), [('h1', '现在几点？现在几点？|Bây giờ mấy giờ? Bây giờ mấy giờ?'), ('~1:00', '现在一点，一一一。|Bây giờ 1 giờ, một một một.'), ('h2', '现在几点？现在几点？|Bây giờ mấy giờ? Bây giờ mấy giờ?'), ('~3:00', '现在三点，三三三。|Bây giờ 3 giờ, ba ba ba.')])]
THEM += ';两点半=liǎng diǎn bàn;明天见=míngtiān jiàn'
NOI = [('现在几点？', '十点半。|10 giờ rưỡi.'), ('明天几点见？', '早上八点见。|8 giờ sáng gặp nhé.'), ('今天星期几？', '今天星期六。')]
XEP = ['现在 几点？|Bây giờ mấy giờ?', '我们明天 八点 见。|Mai 8 giờ chúng mình gặp nhé.', '我 早上七点 去 学校。|Mình đi học lúc 7 giờ sáng.', '现在 十一点 十分。|Bây giờ 11 giờ 10 phút.', '你 几点 睡觉？|Bạn đi ngủ lúc mấy giờ?', '早上 五点 太早了！|5 giờ sáng sớm quá!']
NOUN = ['qichuang', 'shuijiao', 'zaoshang', 'wanshang', 'taizaole', 'jian', 'xuexiao', 'shengri', 'x1', 'x6', 'gongyuan', 'jintian', 'mingtian', 'ban4']
TV = ['xianzai', 'dian', 'fen', 'jian', 'zaoshang', 'wanshang', 'taizaole', 'qichuang', 'shuijiao', 'jintian', 'mingtian', 'xihuan', 'shengri', 'ban4']
GAMES = ['nghe', 'chem', 'the', 'khac']; DAI = ['hop', 'dapnhanh', 'lohinh']; MAT = ['shengri', 'xuexiao', 'mao', 'gou', 'laoshi']
KHAC = [(['dian', 'fen', 'ban4', 'gou'], 3), (['zaoshang', 'wanshang', 'shangdian', 'jintian'], 2), (['qichuang', 'yanjing', 'shuijiao', 'qu'], 1), (['x1', 'x5', 'x7', 'shier'], 3), (['mao', 'niu', 'jian', 'hou'], 2)]
VIET = '早见点'
NGHE = [('现在几点？/现在两点。|Bây giờ mấy giờ?/Bây giờ 2 giờ.', ['~2:00', '~12:00', '~10:00']), ('你几点起床？/六点半。|Bạn dậy lúc mấy giờ?/6 giờ rưỡi.', ['~6:30', '~6:00', '~7:30']), ('我们几点见？/八点十分。|Mấy giờ chúng mình gặp?/8 giờ 10 phút.', ['~8:10', '~10:08', '~8:30']), ('弟弟在哪儿？/弟弟在家，他在睡觉。|Em trai ở đâu?/Em ở nhà, em đang ngủ.', ['ngu', 'day', 'xuexiao'])]
THEM += ';两点=liǎng diǎn;在睡觉=zài shuì jiào'
THEO = [('bk1', '妈妈，现在几点？'), ('~11:10', '十一点十分。'), ('gap', '明天几点见？'), ('~5:00', '早上五点。'), ('somqua', '太早了！'), ('ngu', '我晚上九点睡觉。|Mình đi ngủ lúc 9 giờ tối.')]
KHAU = [('~10:30', '现在几点？', '现在十点半。', '点'), ('day', '你几点起床？|Bạn dậy lúc mấy giờ?', '我早上六点起床。|Mình dậy lúc 6 giờ sáng.', '点'), ('ngu', '你几点睡觉？', '我晚上九点睡觉。', '点'), ('gap', '明天几点见？', '早上八点见。', '点')]
TEST = {'nghe': [('四点', ['t1a', 't1b', 't1c'], 2), ('七点', ['t2a', 't2b', 't2c'], 1), ('十四号', ['t3a', 't3b', 't3c'], 0)],
 'dien': (['我们', '商店', '三', '现在'], [('爸爸，（　）几点？/十二点。|Bố ơi, bây giờ mấy giờ?/12 giờ.', 3, 'r4'), ('星期二（　）几点见？/八点。|Thứ Ba chúng mình mấy giờ gặp?/8 giờ.', 0, 'r5'), ('这儿有几个人？/这儿有（　）个人。|Ở đây có mấy người?/Ở đây có ba người.', 2, 'r6'), ('明天几点去（　）？/八点。|Mai mấy giờ đi cửa hàng?/8 giờ.', 1, 'r7')])}
THEMNGHE = [('现在三点二十分。|Bây giờ 3 giờ 20 phút.', ['~3:20', '~2:15', '~4:20']), ('你几点去学校？/七点。|Bạn đi học lúc mấy giờ?/7 giờ.', ['~7:00', '~11:00', '~5:00']), ('早上四点起床？太早了！|4 giờ sáng dậy á? Sớm quá!', ['somqua', 'ngu', 'xuexiao'])]
HOP = [('Nhìn đồng hồ, trả lời', '~9:30', '现在几点？', '现在九点半。', ''), ('Làm đồng hồ', '', '三点！', 'Dùng hai tay làm kim đồng hồ', 'cả đội đọc: 现在三点'), ('Nói tiếng Trung', '', 'Mai 8 giờ gặp nhé.', '明天八点见。', ''), ('Ôn Bài 9', '%12/25', '今天几月几号？', '今天十二月二十五号。', '')]
BTVN = 'làm Bài tập YCT 1 – Bài 10, kể một ngày của con (mấy giờ dậy, đi học, đi ngủ), quay video nộp lên Google Classroom.'
