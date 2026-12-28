TEN = '我去商店。'; VI = 'Mình đi cửa hàng.'; BIA = 'bk2'
TU = '''yiyuan 医院 yīyuàn bệnh_viện benhvien
gongyuan 公园 gōngyuán công_viên congvien
huijia 回家 huí_jiā về_nhà venha'''
THEM = '加油=jiāyóu;医院到了=yīyuàn dào le;小手=xiǎo shǒu;小鸟=xiǎo niǎo;小猫=xiǎo māo;小狗=xiǎo gǒu;中国=Zhōngguó;不去=bú qù;不在=bú zài;他们=tāmen;谢谢你=xièxie nǐ;谢谢你们=xièxie nǐmen'
IMG = {'benhvien': 'hospital', 'congvien': 'national-park', 'venha': 'house-with-garden@58,44,78 ; person-walking@18,68,46', 'o': 'house@50,46,84 ; round-pushpin@50,18,30', 'di': 'person-walking-facing-right@36,54,76 ; right-arrow@82,54,30', 'odau': 'world-map@44,54,80 ; red-question-mark@84,24,36', 'cacban': 'index-pointing-at-the-viewer@50,58,64 ; girl@18,24,32 ; boy@82,24,32', 'chungminh': 'boy@22,50,42 ; girl@50,46,42 ; child@78,50,42', 'camon': 'folded-hands', 'khong': 'person-gesturing-no',
 'bk1': ('37', 76, 126, 538, 418), 'bk2': ('37', 48, 460, 566, 726), 'tr1': ('37', 1380, 152, 1862, 350), 'tr2': ('37', 1436, 344, 1898, 552), 'tr3': ('37', 1374, 548, 1810, 836),
 't1': ('37', 2190, 170, 2292, 234), 't2': ('37', 2200, 236, 2278, 300), 't3': ('37', 2200, 302, 2274, 364), 't4': ('37', 2204, 370, 2266, 432), 'dA': ('37', 2106, 480, 2208, 576), 'dB': ('37', 2328, 480, 2418, 572), 'dC': ('37', 2102, 578, 2208, 660), 'dD': ('37', 2342, 574, 2410, 662)}
MUCTIEU = [('odau', 'Hỏi: bạn đi đâu, bạn ở đâu?'), ('xuexiao', 'Nói mình ở đâu, đi đâu'), ('camon', 'Nói cảm ơn')]
ANH_CU = {'zai': 'o', 'xiexie': 'camon', 'qu': 'di', 'nimen': 'cacban', 'women': 'chungminh', 'nar3': 'odau'}
ON = [('gou', '这是谁的狗？', '这是我的狗。'), ('niao', '那是什么？', '那是小鸟。')]
KHOI = ['jia', 'xuexiao', 'shangdian', 'laoshi', 'baba', 'jiejie']
BANG = '''2 2.66 5.02 你姐姐在家吗？|Chị bạn có ở nhà không?
2 5.83 8.88 不在，她在学校。|Không, chị ấy ở trường.
2 10.94 13.36 谢谢，再见！|Cảm ơn, tạm biệt!
2 13.99 15.10 再见！|Tạm biệt!
2 18.27 21.81 我去商店，你们去吗？|Mẹ đi cửa hàng, các con có đi không?
2 23.41 26.86 不去。我们在家。|Không đi. Bố con anh ở nhà.
2 27.83 29.65 妈妈，我去。|Mẹ ơi, con đi.
4 8.01 10.24 加油！/加油！|Cố lên!/Cố lên!
4 13.49 17.31 医院到了。/谢谢你们。|Đến bệnh viện rồi./Cảm ơn các bạn.
4 20.09 29.35 你们去哪儿？/我去学校。/我去商店。/我回家。|Các bạn đi đâu?/Mình đi đến trường./Mình đi cửa hàng./Mình về nhà.
5 9.12 11.53 我去商店。|Mình đi cửa hàng.
5 20.41 22.78 我在学校。|Mình ở trường.
5 32.17 34.62 你的耳朵在这儿。|Tai của bạn ở đây.
5 43.17 47.13 我去学校，再见！|Con đi học đây, tạm biệt!'''
BAI = [
 ('tu', 'xuexiao', '这是我们学校。|Đây là trường của chúng mình.', '我的学校很大。|Trường mình rất to.'),
 ('tu', 'shangdian', '那是商店。|Kia là cửa hàng.', '这儿有很多商店。|Ở đây có rất nhiều cửa hàng.'),
 ('mr', '医院 公园||Mở rộng: thêm hai nơi nữa', ['yiyuan', 'gongyuan', 'jia', 'xuexiao', 'shangdian']),
 ('tu', 'zai', '我在家。|Mình ở nhà.|jia', '爸爸在商店。|Bố ở cửa hàng.|shangdian'),
 ('tu', 'qu', '我去学校。|Mình đi đến trường.|xuexiao', '妈妈去商店。|Mẹ đi cửa hàng.|shangdian'),
 ('tu', 'nar3', '你去哪儿？|Bạn đi đâu?', '小猫在哪儿？|Mèo con ở đâu?|mao'),
 ('thay', '你去哪儿？||Bấm nơi con muốn đến', '你去哪儿？', '我去{}。|Mình đi {}.', [('xuexiao', '学校', 'đến trường'), ('shangdian', '商店', 'cửa hàng'), ('yiyuan', '医院', 'bệnh viện'), ('gongyuan', '公园', 'công viên')]),
 ('thay', '你在哪儿？||Bấm nơi con đang ở', '你在哪儿？|Bạn ở đâu?', '我在{}。|Mình ở {}.', [('jia', '家', 'nhà'), ('xuexiao', '学校', 'trường'), ('shangdian', '商店', 'cửa hàng'), ('gongyuan', '公园', 'công viên')]),
 ('tu', 'nimen', '你们好！|Chào các bạn!', '你们去哪儿？|Các bạn đi đâu?'),
 ('tu', 'women', '我们去学校。|Chúng mình đi đến trường.', '我们很高兴。|Chúng mình rất vui.'),
 ('tu', 'xiexie', '谢谢老师！|Em cảm ơn cô ạ!', '谢谢你们！|Cảm ơn các bạn!'),
 ('bk', 1, 'bk1', ['你姐姐在家吗？', '不在，她在学校。', '谢谢，再见！', '再见！'], '他姐姐在哪儿？|Chị bạn ấy ở đâu?', ['xuexiao', 'jia', 'shangdian']),
 ('bk', 2, 'bk2', ['我去商店，你们去吗？', '不去。我们在家。', '妈妈，我去。'], '妈妈去哪儿？|Mẹ đi đâu?', ['shangdian', 'xuexiao', 'benhvien'], '爸爸在哪儿？|Bố ở đâu?', ['jia', 'shangdian', 'xuexiao']),
 ('truyen', '你们去哪儿？|Nǐmen qù nǎr?|Truyện nhỏ: Các bạn đi đâu?', [('tr1', '加油！/加油！'), ('tr2', '医院到了。/谢谢你们。'), ('tr3', '你们去哪儿？/我去学校。/我去商店。/我回家。')]),
 ('ve', '鼻子在这儿|bízi zài zhèr|Đọc và chỉ vào mặt mình', (3, 3.98, 32.80), [('bizi', '鼻子，鼻子，鼻子在这儿。|Mũi, mũi, mũi ở đây.'), ('erduo', '耳朵，耳朵，耳朵在这儿。|Tai, tai, tai ở đây.'), ('yanjing', '眼睛，眼睛，眼睛在这儿。|Mắt, mắt, mắt ở đây.'), ('toufa', '头发，头发，头发在这儿。|Tóc, tóc, tóc ở đây.'), ('shou', '小手，小手，小手在那儿。|Bàn tay nhỏ ở kia.')])]
NOI = [('你姐姐在家吗？', '她不在。|Chị ấy không có nhà.'), ('你去哪儿？', '我去商店。'), ('你去学校吗？|Bạn đi đến trường à?', '我不去学校。|Mình không đi đến trường.')]
XEP = ['我 去 商店。|Mình đi cửa hàng.', '你 姐姐 在 家 吗？|Chị bạn có ở nhà không?', '妈妈 在 哪儿？|Mẹ ở đâu?', '我们 不去 学校。|Chúng mình không đi đến trường.', '爸爸和妈妈 去 医院。|Bố và mẹ đi bệnh viện.', '你们 去 哪儿？|Các bạn đi đâu?']
NOUN = ['xuexiao', 'shangdian', 'jia', 'yiyuan', 'gongyuan', 'huijia', 'xiexie', 'mao', 'gou', 'niao', 'hou', 'laoshi', 'yanjing', 'yeye']
TV = ['xuexiao', 'shangdian', 'zai', 'xiexie', 'qu', 'nimen', 'women', 'nar3', 'jia', 'zher', 'nar4', 'kan', 'yiyuan', 'gongyuan']
GAMES = ['nghe', 'chem', 'cau', 'khac']; DAI = ['hop', 'matthan', 'dapnhanh']; MAT = ['mao', 'gou', 'yu', 'niao', 'hou']
KHAC = [(['xuexiao', 'shangdian', 'yiyuan', 'tu4'], 3), (['women', 'nimen', 'niu', 'wo'], 2), (['mao', 'jia', 'gou', 'yu'], 1), (['zher', 'nar4', 'nar3', 'didi'], 3), (['xiexie', 'zaijian', 'nihao1', 'zhu'], 3)]
VIET = '去在们'
NGHE = [('你去哪儿？/我去医院。|Bạn đi đâu?/Mình đi bệnh viện.', ['benhvien', 'congvien', 'shangdian']), ('你爸爸在家吗？/不在，他在商店。|Bố bạn có ở nhà không?/Không, bố mình ở cửa hàng.', ['shangdian', 'jia', 'xuexiao']), ('小狗在哪儿？/小狗在公园。|Chó con ở đâu?/Chó con ở công viên.', ['congvien', 'jia', 'benhvien']), ('谢谢你！/再见！|Cảm ơn bạn!/Tạm biệt!', ['camon', 'khong', 'mao'])]
THEO = [('jiejie', '你姐姐在家吗？'), ('xuexiao', '不在，她在学校。'), ('camon', '谢谢，再见！'), ('shangdian', '我去商店，你们去吗？'), ('jia', '不去。我们在家。'), ('odau', '你去哪儿？')]
KHAU = [('odau', '你去哪儿？', '我去学校。', '去'), ('o', '你在哪儿？', '我在家。', '在'), ('mama', '你妈妈在哪儿？|Mẹ con ở đâu?', '我妈妈在家。|Mẹ mình ở nhà.', '在'), ('ho7', '你属什么？', '我属鸡。', '属|鼠|牛|虎|兔|龙|蛇|马|羊|猴|鸡|狗|猪')]
IMG['ho7'] = 'tiger'; THEM += ';属=shǔ'
TEST = {'tf': [('我去商店。', 't1', 0), ('我在学校。', 't2', 1), ('你的耳朵在这儿。', 't3', 0), ('我去学校，再见！', 't4', 1)],
 'tranh': (['dA', 'dB', 'dC', 'dD'], [('小鸟在那儿。|Chim nhỏ ở kia.', 3), ('你去哪儿？学校？|Con đi đâu? Đến trường à?', 2), ('她和爸爸妈妈去商店。|Bạn ấy cùng bố mẹ đi cửa hàng.', 0), ('老师，中国在这儿。|Cô ơi, Trung Quốc ở đây ạ.', 1)])}
THEMNGHE = [('我们去公园。|Chúng mình đi công viên.', ['congvien', 'xuexiao', 'benhvien']), ('妹妹在哪儿？/妹妹在家。|Em gái ở đâu?/Em gái ở nhà.', ['jia', 'shangdian', 'xuexiao']), ('老师在学校吗？/在。|Cô giáo có ở trường không?/Có.', ['xuexiao', 'jia', 'congvien'])]
HOP = [('Trả lời nhanh', 'xuexiao', '你去哪儿？', '我去学校。', ''), ('Nói tiếng Trung', '', 'Các bạn đi đâu?', '你们去哪儿？', ''), ('Làm động tác', '', '鼻子在哪儿？', 'Chỉ vào mũi và nói', '鼻子在这儿！'), ('Ôn Bài 7', '7-khi', '这是什么？', '这是猴。', '')]
BTVN = 'làm Bài tập YCT 1 – Bài 8, hỏi mỗi người trong nhà “你去哪儿？” rồi kể lại, quay video nộp lên Google Classroom.'
