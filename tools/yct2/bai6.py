TEN = '包子多少钱一个？'; VI = 'Bánh bao bao nhiêu tiền một cái?'; BIA = 'bk1'
TU = '''qian 钱 qián tiền tien
kuai 块 kuài đồng_(tệ) xu
duoshao 多少 duōshao bao_nhiêu may
cha 茶 chá trà tra
lvcha 绿茶 lǜchá trà_xanh traxanh
hongcha 红茶 hóngchá hồng_trà hongtra
naicha 奶茶 nǎichá trà_sữa trasua
guozhi 果汁 guǒzhī nước_ép nuocep
kele 可乐 kělè cô-ca coca
mai 买 mǎi mua mua
hua 花 huā hoa hoa
bei 杯 bēi cốc,_ly coc
taiguile 太贵了 tài_guì_le đắt_quá dat'''
THEM = '一百=yìbǎi;五十块=wǔshí kuài;二十块=èrshí kuài;一百块=yìbǎi kuài;玫瑰花=méiguihuā;枝=zhī;一枝=yì zhī;支=zhī;一支=yì zhī;昨天=zuótiān;吧=ba;对=duì;拍=pāi;几块=jǐ kuài;贵=guì;三块=sān kuài;两块=liǎng kuài;两杯=liǎng bēi;绿的=lǜ de;红的=hóng de;看看=kànkan;十三=shísān;十四=shísì;二月=èr yuè;三个包子=sān ge bāozi'
IMG = {'tien': 'tien:100@44,36,76 ; tien:10@58,62,76', 'xu': 'tien:1', 'may': 'thinking-face@40,52,74 ; tien:5@80,24,40', 'tra': 'teacup-without-handle', 'traxanh': 'teapot@36,46,62 ; teacup-without-handle@76,66,42', 'hongtra': 'hot-beverage', 'trasua': 'bubble-tea', 'nuocep': 'beverage-box', 'coca': 'cup-with-straw', 'mua': 'shopping-cart', 'hoa': 'bouquet', 'coc': 'glass-of-milk', 'dat': 'face-screaming-in-fear@42,54,78 ; money-with-wings@82,24,42',
 'b1': '4-', 'bk1': ('30', 712, 116, 1250, 398), 'bk2': ('30', 714, 442, 1250, 726), 'tr1': ('30', 1996, 160, 2442, 372), 'tr2': ('30', 1984, 376, 2516, 590), 'tr3': ('30', 1998, 596, 2538, 768),
 'g1': 'tien:1', 'g2': 'tien:2', 'g5': 'tien:5', 'g10': 'tien:10', 'g20': 'tien:20', 'g50': 'tien:50', 'g100': 'tien:100',
 'butdem': 'pencil@34,50,60 ; victory-hand@78,56,40',
 'tA': ('34', 184, 172, 264, 240), 'tB': ('34', 296, 170, 380, 246), 'tC': ('34', 416, 182, 516, 232), 'tD': ('34', 538, 188, 612, 236)}
IMG.pop('b1')
MUCTIEU = [('tien', 'Hỏi giá: 多少钱？'), ('mua', 'Đi mua đồ ăn, đồ uống'), ('dat', 'Nói đắt quá!')]
ON = [('5-hanyu', '你会不会说汉语？', '我会说汉语。'), ('5-banhbao', '你要吃什么？', '我要吃包子。')]
KHOI = ['baozi', 'shui', 'niunai', 'dangao', 'pingguo', 'mian']
BANG = '''2 3.33 4.50 你买什么？|Con mua gì?
2 6.35 8.40 包子多少钱一个？|Bánh bao bao nhiêu tiền một cái ạ?
2 9.75 13.56 两块钱一个，五块钱三个。|Hai đồng một cái, năm đồng ba cái.
2 15.06 17.43 我要三个。谢谢！|Cho con ba cái. Con cảm ơn!
2 20.23 21.55 有绿茶吗？|Có trà xanh không?
2 23.33 23.92 有。|Có ạ.
2 25.40 26.83 多少钱一杯？|Bao nhiêu tiền một cốc?
2 28.30 29.30 五十块。|Năm mươi đồng ạ.
2 30.68 33.72 五十块？！太贵了！|Năm mươi đồng?! Đắt quá!
4 6.49 8.67 你好！你买什么？|Chào anh! Anh mua gì ạ?
4 10.00 14.28 玫瑰花多少钱一枝？/十块。|Hoa hồng bao nhiêu tiền một bông?/Mười đồng.
4 15.60 26.58 太贵了！昨天五块吧？/对，昨天二月十三号，今天二月十四号。|Đắt quá! Hôm qua năm đồng mà?/Đúng ạ, hôm qua là 13 tháng 2, hôm nay là 14 tháng 2.
5 7.33 11.31 喝茶吗？/好的，谢谢你！|Bạn uống trà không?/Có, cảm ơn bạn!
5 15.55 20.80 我要买那个绿的。/那个红的也很好。|Mình muốn mua cái xanh kia./Cái đỏ kia cũng rất đẹp.
5 24.92 29.37 姐姐，我们有几块钱？/五块。|Chị ơi, mình có mấy đồng?/Năm đồng.
5 33.08 41.26 那是多少钱？/我看看，一块、两块……|Kia là bao nhiêu tiền?/Để em xem, một đồng, hai đồng…'''
BAI = [
 ('tu', 'qian', '这是谁的钱？|Đây là tiền của ai?', '我没有钱。|Mình không có tiền.'),
 ('tu', 'kuai', '我有五块钱。|Mình có năm đồng.|g5', '这是十块钱。|Đây là mười đồng.|g10'),
 ('thay', '几块钱？||Nhìn tiền rồi nói', '你有几块钱？|Bạn có mấy đồng?', '我有{}钱。|Mình có {}.', [('g1', '一块', '1 đồng'), ('g2', '两块', '2 đồng'), ('g5', '五块', '5 đồng'), ('g10', '十块', '10 đồng'), ('g20', '二十块', '20 đồng'), ('g50', '五十块', '50 đồng')]),
 ('tu', 'duoshao', '包子多少钱？|Bánh bao bao nhiêu tiền?', '这个书包多少钱？|Cái cặp này bao nhiêu tiền?'),
 ('tu', 'cha', '爸爸爱喝茶。|Bố thích uống trà.', '你要喝什么茶？|Bạn muốn uống trà gì?'),
 ('mr', '你要喝什么？||Mở rộng: đồ uống', ['lvcha', 'hongcha', 'naicha', 'guozhi', 'kele']),
 ('tu', 'mai', '我去商店买包子。|Mình đi cửa hàng mua bánh bao.', '你要买什么？|Bạn muốn mua gì?'),
 ('thay', '你买什么？||Đi chợ nào', '你买什么？', '我买{}。|Mình mua {}.', [('baozi', '包子', 'bánh bao'), ('naicha', '奶茶', 'trà sữa'), ('hua', '花', 'hoa'), ('shu', '书', 'sách')]),
 ('bk', 1, 'bk1', ['你买什么？', '包子多少钱一个？', '两块钱一个，五块钱三个。', '我要三个。谢谢！'], '三个包子多少钱？|Ba cái bánh bao bao nhiêu tiền?', ['g5', 'g2', 'g10']),
 ('tu', 'bei', '我要一杯水。|Mình muốn một cốc nước.', '两杯茶，谢谢！|Cho hai cốc trà, cảm ơn!|traxanh'),
 ('thay', '多少钱一杯？||Hỏi giá đồ uống', '你要喝什么？', '{}多少钱一杯？|{} bao nhiêu tiền một cốc?', [('lvcha', '绿茶', 'Trà xanh'), ('naicha', '奶茶', 'Trà sữa'), ('guozhi', '果汁', 'Nước ép'), ('kele', '可乐', 'Cô-ca')]),
 ('tu', 'taiguile', '一百块？太贵了！|Một trăm đồng á? Đắt quá!', '这个太贵了，我不买。|Cái này đắt quá, mình không mua.'),
 ('bk', 2, 'bk2', ['有绿茶吗？', '有。', '多少钱一杯？', '五十块。', '五十块？！太贵了！'], '绿茶多少钱一杯？|Trà xanh bao nhiêu tiền một cốc?', ['g50', 'g5', 'g100']),
 ('truyen', '买花|mǎi huā|Truyện nhỏ: Mua hoa', [('tr1', '你好！你买什么？'), ('tr2', '玫瑰花多少钱一枝？/十块。'), ('tr3', '太贵了！昨天五块吧？/对，昨天二月十三号，今天二月十四号。')]),
 ('ve', '你拍一，我拍一||Vừa đọc vừa vỗ tay với bạn', (3, 4.79, 64.24), [('g1', '你拍一，我拍一，一支铅笔一块一；|Bạn vỗ một, mình vỗ một, một cái bút chì một đồng một;'), ('g2', '你拍二，我拍二，两支铅笔两块二；|Bạn vỗ hai, mình vỗ hai, hai cái bút chì hai đồng hai;'), ('butdem', '你拍三，我拍三，三支铅笔三块三；|Bạn vỗ ba, mình vỗ ba, ba cái bút chì ba đồng ba;'), ('tien', '你拍四，我拍四，四支铅笔四块四；|Bạn vỗ bốn, mình vỗ bốn, bốn cái bút chì bốn đồng bốn;'), ('g5', '你拍五，我拍五，五支铅笔五块五！|Bạn vỗ năm, mình vỗ năm, năm cái bút chì năm đồng năm!')])]
NOI = [('包子多少钱一个？', '两块钱一个。|Hai đồng một cái.'), ('你买什么？', '我买包子。|Mình mua bánh bao.'), ('有绿茶吗？', '有，五块一杯。|Có, năm đồng một cốc.')]
XEP = ['包子 多少 钱 一个？|Bánh bao bao nhiêu tiền một cái?', '我 要 一杯 绿茶。|Mình muốn một cốc trà xanh.', '我 去 商店 买 奶茶。|Mình đi cửa hàng mua trà sữa.', '这个 书包 太贵了！|Cái cặp này đắt quá!', '果汁 五块 钱 一杯。|Nước ép năm đồng một cốc.', '你 要 买 什么？|Bạn muốn mua gì?']
NOUN = ['qian', 'cha', 'naicha', 'guozhi', 'kele', 'hua', 'mai', 'taiguile', 'baozi', 'dangao', 'shubao', 'shu', 'qianbi', 'yisheng', 'chushi']
TV = ['qian', 'kuai', 'duoshao', 'cha', 'mai', 'bei', 'taiguile', 'baozi', 'haochi', 'zuofan', 'hui', 'liang', 'shangdian', 'naicha']
GAMES = ['goimon', 'chem', 'cau', 'nha']; DAI = ['hop', 'nhahang', 'matthan']; MAT = ['baozi', 'naicha', 'guozhi', 'kele', 'dangao']
GOI = [('我要一杯绿茶。', 'lvcha', '1:11-be1'), ('我要喝奶茶。|Mình muốn uống trà sữa.', 'naicha', '1:11-be2'), ('我买两个包子。|Mình mua hai cái bánh bao.', 'baozi', '1:11-be1'), ('果汁多少钱一杯？', 'guozhi', '1:11-be2'), ('可乐多少钱一杯？', 'kele', '1:11-be1'), ('我要一个蛋糕。|Mình muốn một cái bánh ga-tô.', 'dangao', '1:11-be2')]
NHAHANG = {'an': ['baozi', 'mian', 'mifan', 'dangao', 'pingguo'], 'uong': ['lvcha', 'naicha', 'guozhi', 'kele', 'niunai'], 'gia': {'baozi': 2, 'mian': 16, 'mifan': 3, 'dangao': 18, 'pingguo': 6, 'lvcha': 5, 'naicha': 12, 'guozhi': 10, 'kele': 4, 'niunai': 8}, 'loi': ['你买什么？', '多少钱？|Bao nhiêu tiền ạ?', '谢谢！|Cảm ơn!']}
NHA = ([['吃的', 'chī de', 'Đồ ăn'], ['喝的', 'hē de', 'Đồ uống'], ['书包', 'shūbāo', 'Đồ trong cặp'], ['动物', 'dòngwù', 'Con vật']], [['baozi', 'mian', 'dangao'], ['naicha', 'guozhi', 'cha', 'kele'], ['shu', 'qianbi'], ['mao', 'gou', 'yu']])
KHAC = [(['naicha', 'guozhi', 'shu', 'lvcha'], 2), (['qian', 'baozi', 'mian', 'dangao'], 0), (['yisheng', 'chushi', 'laoshi', 'kele'], 3), (['ben', 'zhi', 'bei', 'hua'], 3), (['mai', 'huangse', 'chi', 'he'], 1)]
VIET = '买茶多'
NGHE = [('你买什么？/我买一杯奶茶。|Bạn mua gì?/Mình mua một cốc trà sữa.', ['trasua', 'coca', 'nuocep']), ('这本书多少钱？/二十块。|Quyển sách này bao nhiêu tiền?/20 đồng.', ['g20', 'g2', 'g10']), ('有果汁吗？/没有果汁，有可乐。|Có nước ép không?/Không có nước ép, có cô-ca.', ['coca', 'nuocep', 'tra']), ('妈妈去哪儿？/妈妈去买花。|Mẹ đi đâu?/Mẹ đi mua hoa.', ['hoa', 'tra', 'sachmoi'])]
IMG['sachmoi'] = 'books'
THEO = [('5-banhbao', '包子多少钱一个？'), ('g2', '两块钱一个，五块钱三个。'), ('bk1', '我要三个。谢谢！'), ('traxanh', '有绿茶吗？'), ('coc', '多少钱一杯？'), ('dat', '五十块？！太贵了！')]
KHAU = [('mua', '你要买什么？', '我要买包子。|Mình muốn mua bánh bao.', '买'), ('g5', '奶茶多少钱一杯？|Trà sữa bao nhiêu tiền một cốc?', '五块钱一杯。|Năm đồng một cốc.', '块'), ('tra', '你要喝什么？', '我要喝果汁。|Mình muốn uống nước ép.', '喝|茶|汁|水|奶'), ('g10', '你有几块钱？', '我有十块钱。|Mình có mười đồng.', '块|钱'), ('dat', '一杯水一百块，你买不买？|Một cốc nước 100 đồng, bạn có mua không?', '太贵了，我不买。|Đắt quá, mình không mua.', '贵|不买')]
TEST = {'nghe': [('喝茶吗？/好的，谢谢你！', ['tA', 'tB', 'tC', 'tD'], 1), ('我要买那个绿的。/那个红的也很好。', ['tA', 'tB', 'tC', 'tD'], 3), ('姐姐，我们有几块钱？/五块。', ['tA', 'tB', 'tC', 'tD'], 2), ('那是多少钱？/我看看，一块、两块……', ['tA', 'tB', 'tC', 'tD'], 0)],
 'dien': (['多少', '买', '块', '茶'], [('你（　）什么？/我买苹果。|Bạn mua gì?/Mình mua táo.', 1), ('小朋友，两个五是（　）？/是十。|Bạn nhỏ, hai số 5 là bao nhiêu?/Là 10.', 0), ('这个铅笔多少钱？/三（　）。|Cái bút chì này bao nhiêu tiền?/Ba đồng.', 2), ('请坐，你喝什么？喝（　）？/我不喝了。|Mời ngồi, bạn uống gì? Uống trà nhé?/Mình không uống nữa.', 3)])}
THEMNGHE = [('蛋糕多少钱一个？/十块钱一个。|Bánh ga-tô bao nhiêu tiền một cái?/Mười đồng một cái.', ['g10', 'g5', 'g50']), ('你要红茶吗？/不要，我要一杯果汁。|Bạn lấy hồng trà không?/Không, mình lấy một cốc nước ép.', ['nuocep', 'hongtra', 'coca']), ('这个书包一百块。/太贵了！|Cái cặp này 100 đồng./Đắt quá!', ['dat', 'mua', 'hoa'])]
HOP = [('Nhìn tiền, trả lời', 'g50', '这是多少钱？', '这是五十块钱。', ''), ('Đóng vai người bán', '5-banhbao', '包子多少钱一个？', '两块钱一个。', ''), ('Nói tiếng Trung', '', 'Trà xanh bao nhiêu tiền một cốc?', '绿茶多少钱一杯？', ''), ('Ôn Bài 5', '5-daubep', '你爸爸是不是厨师？', '不是，我爸爸是医生。', '')]
BTVN = 'làm Bài tập YCT 2 – Bài 6 và Bài test 6, đóng vai người mua – người bán với bố mẹ, quay video nộp lên Google Classroom.'
