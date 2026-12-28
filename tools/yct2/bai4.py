TEN = '书包里有两本书。'; VI = 'Trong cặp có hai quyển sách.'; BIA = 'bk1'
TU = '''hongse 红色 hóngsè màu_đỏ do 12.87 13.78
huangse 黄色 huángsè màu_vàng vang 16.53 17.48
lvse 绿色 lǜsè màu_xanh_lá xanhla 19.99 20.97
lanse 蓝色 lánsè màu_xanh_dương xanhduong
heise 黑色 hēisè màu_đen den
baise 白色 báisè màu_trắng trang
zhi 只 zhī con,_chiếc_(đếm_con_vật) con 23.26 23.88
mingzi 名字 míngzi tên ten 26.17 26.96
piaoliang 漂亮 piàoliang đẹp dep 29.39 30.26
yanse 颜色 yánsè màu_sắc mau 33.17 34.11
liang 两 liǎng hai_(hai_cái,_hai_con) hai 36.73 37.37
ben 本 běn quyển quyen 39.85 40.44'''
THEM = '色=sè;一只猫=yì zhī māo;豆豆=Dòudou;马路=mǎlù;过马路=guò mǎlù;过=guò;绿灯=lǜdēng;黄灯=huángdēng;红灯=hóngdēng;两本=liǎng běn;三本=sān běn;两个=liǎng ge;红=hóng;黄=huáng;绿=lǜ;说=shuō;好玩儿=hǎowánr;一只眼睛=yì zhī yǎnjing;一只是=yì zhī shì;那个人=nàge rén;四个=sì ge'
IMG = {'do': 'red-circle', 'vang': 'yellow-circle', 'xanhla': 'green-circle', 'xanhduong': 'blue-circle', 'den': 'black-circle', 'trang': 'white-circle', 'con': 'cat@50,52,86', 'ten': 'name-badge', 'dep': 'princess', 'mau': 'artist-palette', 'hai': 'victory-hand', 'quyen': 'green-book@34,42,54 ; closed-book@66,60,54',
 'cap2': 'backpack@38,50,72 ; books@80,68,40', 'capdo': 'backpack', 'mot': 'cat-face', 'haimeo': 'cat + <cat', 'haitao': 'red-apple + red-apple', 'baichim': 'bird + bird + bird', 'den3': 'vertical', 'denhieu': ('18', 1412, 418, 1520, 660),
 'bk1': ('18', 1988, 112, 2492, 376), 'bk2': ('18', 2008, 418, 2492, 722), 'tr1': ('22', 730, 162, 982, 462), 'tr2': ('22', 990, 162, 1246, 458), 'tr3': ('22', 730, 478, 978, 712), 'tr4': ('22', 996, 484, 1246, 716)}
IMG.pop('den3')
for q, y1, y2 in [(1, 170, 236), (2, 262, 324), (3, 350, 410), (4, 432, 506)]:
    for t, x1, x2 in [('a', 1486, 1590), ('b', 1614, 1724), ('c', 1748, 1850)]: IMG[f't{q}{t}'] = ('22', x1, y1, x2, y2)
MUCTIEU = [('mau', 'Hỏi và nói màu sắc'), ('haimeo', 'Đếm: 一只猫, 两本书'), ('ten', 'Giới thiệu tên bạn mèo')]
ON = [('3-cap', '你的书包在哪儿？', '在桌子上。'), ('3-trong', '小猫在哪儿？', '小猫在里面。|Mèo con ở bên trong.')]
KHOI = ['hongse', 'huangse', 'lvse', 'shubao', 'shu', 'mao']
BANG = '''2 3.09 6.59 我有一只猫，名字叫豆豆。|Mình có một con mèo, tên là Đậu Đậu.
2 7.44 10.13 豆豆的眼睛很漂亮，|Mắt của Đậu Đậu rất đẹp,
2 11.00 15.99 一只是绿色的，一只是黄色的。|một bên màu xanh lá, một bên màu vàng.
2 16.90 19.60 豆豆很喜欢吃鱼。|Đậu Đậu rất thích ăn cá.
2 21.35 24.32 你的书包是什么颜色的？|Cặp của cháu màu gì?
2 25.41 26.44 红色的。|Màu đỏ ạ.
2 27.80 29.95 书包里有什么？|Trong cặp có gì?
2 30.92 32.48 有两本书。|Có hai quyển sách ạ.
3 6.26 10.59 一二一，一二一。|Một hai một, một hai một.
3 11.48 19.57 妈妈，现在可以过马路吗？/现在是绿灯，可以过。|Mẹ ơi, bây giờ qua đường được chưa ạ?/Bây giờ là đèn xanh, qua được.
3 20.53 26.70 现在可以过马路吗？/现在是黄灯，快！快！|Bây giờ qua đường được không ạ?/Bây giờ là đèn vàng, nhanh lên!
3 27.46 33.80 现在可以过马路吗？/现在是红灯，不可以过。|Bây giờ qua đường được không ạ?/Bây giờ là đèn đỏ, không được qua.
4 8.20 13.41 你有绿色的铅笔吗？/有，这儿有。|Bạn có bút chì màu xanh lá không?/Có, ở đây có.
4 16.80 22.34 你喜欢哪个椅子？/我喜欢红色的那个。|Bạn thích cái ghế nào?/Mình thích cái màu đỏ kia.
4 25.88 30.37 我的铅笔在这儿。/有绿色的吗？|Bút chì của mình ở đây./Có màu xanh lá không?
4 33.50 38.29 你要什么颜色的？/我要黄色的那个。|Bạn muốn cái màu gì?/Mình muốn cái màu vàng kia.'''
BAI = [
 ('tu', 'hongse', '我喜欢红色。|Mình thích màu đỏ.', '苹果是红色的。|Quả táo màu đỏ.|pingguo'),
 ('tu', 'huangse', '小鸟是黄色的。|Chim nhỏ màu vàng.', '她的头发是黄色的。|Tóc bạn ấy màu vàng.'),
 ('tu', 'lvse', '这是绿色的铅笔。|Đây là bút chì màu xanh lá.', '我要绿色的。|Mình muốn cái màu xanh lá.'),
 ('mr', '蓝色 黑色 白色||Mở rộng: thêm ba màu nữa', ['lanse', 'heise', 'baise']),
 ('tu', 'zhi', '我有一只小狗。|Mình có một con chó con.', '这儿有三只小鸟。|Ở đây có ba con chim nhỏ.|baichim'),
 ('tu', 'mingzi', '你叫什么名字？|Bạn tên là gì?', '小猫的名字叫月月。|Mèo con tên là Nguyệt Nguyệt.'),
 ('tu', 'piaoliang', '姐姐真漂亮！|Chị xinh thật!', '你的书包很漂亮。|Cặp của bạn rất đẹp.'),
 ('bk', 1, 'bk1', ['我有一只猫，名字叫豆豆。', '豆豆的眼睛很漂亮，', '一只是绿色的，一只是黄色的。', '豆豆很喜欢吃鱼。'], '豆豆喜欢吃什么？|Đậu Đậu thích ăn gì?', ['yu', 'pingguo', 'mifan']),
 ('tu', 'yanse', '你喜欢什么颜色？|Bạn thích màu gì?', '这是什么颜色？|Đây là màu gì?'),
 ('thay', '是什么颜色的？||Nhìn màu rồi nói cả câu', '你的书包是什么颜色的？', '我的书包是{}的。|Cặp của mình {}.', [(k, h, v) for k, h, v in [('hongse', '红色', 'màu đỏ'), ('huangse', '黄色', 'màu vàng'), ('lvse', '绿色', 'màu xanh lá'), ('lanse', '蓝色', 'màu xanh dương'), ('heise', '黑色', 'màu đen'), ('baise', '白色', 'màu trắng')]]),
 ('tu', 'liang', '我吃两个苹果。|Mình ăn hai quả táo.|haitao', '我有两只猫。|Mình có hai con mèo.|haimeo'),
 ('tu', 'ben', '这儿有三本书。|Ở đây có ba quyển sách.', '我有两本书。|Mình có hai quyển sách.'),
 ('thay', '有几……？||Đếm rồi nói cả câu', '房间里有什么？|Trong phòng có gì?', '房间里有{}。|Trong phòng có {}.', [('haimeo', '两只猫', 'hai con mèo'), ('ben', '两本书', 'hai quyển sách'), ('baichim', '三只鸟', 'ba con chim'), ('haitao', '两个苹果', 'hai quả táo')]),
 ('bk', 2, 'bk2', ['你的书包是什么颜色的？', '红色的。', '书包里有什么？', '有两本书。'], '书包是什么颜色的？|Cái cặp màu gì?', ['do', 'vang', 'xanhla'], '书包里有什么？', ['quyen', '3-but', 'pingguo']),
 ('truyen', '过马路|guò mǎlù|Truyện nhỏ: Qua đường', [('tr1', '一二一，一二一。'), ('tr2', '妈妈，现在可以过马路吗？/现在是绿灯，可以过。'), ('tr3', '现在可以过马路吗？/现在是黄灯，快！快！'), ('tr4', '现在可以过马路吗？/现在是红灯，不可以过。')])]
NOI = [('你的书包是什么颜色的？', '红色的。'), ('书包里有什么？', '有两本书。'), ('你叫什么名字？', '我叫月月。|Mình tên là Nguyệt Nguyệt.')]
XEP = ['书包 里 有 两本 书。|Trong cặp có hai quyển sách.', '我 有 一只 小猫。|Mình có một con mèo con.', '你的 书包 是 什么 颜色 的？|Cặp của bạn màu gì?', '苹果 是 红色 的。|Quả táo màu đỏ.', '小狗 的 名字 叫 豆豆。|Chó con tên là Đậu Đậu.', '你 喜欢 什么 颜色？|Bạn thích màu gì?']
NOUN = ['hongse', 'huangse', 'lvse', 'lanse', 'heise', 'baise', 'shu', 'shubao', 'qianbi', 'yizi', 'dianshi', 'chuang', 'gou', 'yu']
TV = ['hongse', 'huangse', 'lvse', 'zhi', 'mingzi', 'piaoliang', 'yanse', 'liang', 'ben', 'shubao', 'shu', 'qianbi', 'xihuan', 'heise', 'baise']
GAMES = ['bong', 'chem', 'nha', 'cau']; DAI = ['hop', 'dapnhanh', 'matthan']; MAT = ['shu', 'shubao', 'qianbi', 'yizi', 'pingguo']
NHA = ([['颜色', 'yánsè', 'Màu sắc'], ['动物', 'dòngwù', 'Con vật'], ['房间', 'fángjiān', 'Đồ trong phòng'], ['书包', 'shūbāo', 'Đồ trong cặp']], [['hongse', 'lanse', 'huangse', 'heise'], ['mao', 'gou', 'yu'], ['chuang', 'zhuozi', 'yizi', 'dianshi'], ['shu', 'qianbi']])
KHAC = [(['hongse', 'huangse', 'shubao', 'lvse'], 2), (['ben', 'zhi', 'ge', 'yu'], 3), (['liang', 'san', 'si', 'mao'], 3), (['chuang', 'baise', 'heise', 'lanse'], 0)]
VIET = '两本红'
NGHE = [('你喜欢什么颜色？/我喜欢绿色。|Bạn thích màu gì?/Mình thích màu xanh lá.', ['lvse', 'hongse', 'huangse']), ('你有几只猫？/我有两只猫。|Bạn có mấy con mèo?/Mình có hai con mèo.', ['haimeo', 'mot', 'baichim']), ('书包里有什么？/有两本书。', ['quyen', 'qianbi', 'haitao']), ('你要什么颜色的铅笔？/我要黄色的。|Bạn cần bút chì màu gì?/Mình cần màu vàng.', ['huangse', 'heise', 'lanse'])]
THEO = [('bk1', '我有一只猫，名字叫豆豆。'), ('dep', '豆豆的眼睛很漂亮，'), ('mau', '你的书包是什么颜色的？'), ('do', '红色的。'), ('quyen', '有两本书。'), ('bk1', '豆豆很喜欢吃鱼。')]
KHAU = [('ten', '你叫什么名字？', '我叫月月。', '我|叫'), ('mau', '你喜欢什么颜色？', '我喜欢红色。', '色'), ('pingguo', '苹果是什么颜色的？|Quả táo màu gì?', '苹果是红色的。', '红|绿'), ('haimeo', '这儿有几只猫？|Ở đây có mấy con mèo?', '有两只猫。|Có hai con mèo.', '两|二'), ('cap2', '你的书包里有什么？|Trong cặp của bạn có gì?', '有两本书和铅笔。|Có hai quyển sách và bút chì.', '书|铅笔')]
TEST = {'nghe': [('你有绿色的铅笔吗？/有，这儿有。', ['t1a', 't1b', 't1c'], 2), ('你喜欢哪个椅子？/我喜欢红色的那个。', ['t2a', 't2b', 't2c'], 1), ('我的铅笔在这儿。/有绿色的吗？', ['t3a', 't3b', 't3c'], 0), ('你要什么颜色的？/我要黄色的那个。', ['t4a', 't4b', 't4c'], 2)],
 'dien': (['黄', '两', '漂亮', '名字'], [('我有（　）只鸟，喜欢吗？/喜欢，真好玩儿。|Mình có hai con chim, bạn thích không?/Thích, vui quá.', 1), ('那个人叫什么（　）？/对不起，你说谁？|Người kia tên là gì?/Xin lỗi, bạn nói ai?', 3), ('你的小猫是什么颜色的？/我的小猫是（　）色的。|Mèo con của bạn màu gì?/Mèo con của mình màu vàng.', 0), ('你的眼睛真（　）。/是吗？谢谢你！|Mắt bạn đẹp thật./Thế à? Cảm ơn bạn!', 2)])}
THEMNGHE = [('你的椅子是什么颜色的？/蓝色的。|Ghế của bạn màu gì?/Màu xanh dương.', ['lanse', 'lvse', 'heise']), ('你吃几个苹果？/两个。|Bạn ăn mấy quả táo?/Hai quả.', ['haitao', 'baichim', 'haimeo']), ('这儿有三只小鸟，真漂亮！|Ở đây có ba con chim nhỏ, đẹp thật!', ['baichim', 'haimeo', 'gou'])]
HOP = [('Nhìn màu, trả lời', 'xanhla', '这是什么颜色？', '这是绿色。', ''), ('Đếm và nói', 'haimeo', '这儿有几只猫？', '这儿有两只猫。', ''), ('Nói tiếng Trung', '', 'Trong cặp có hai quyển sách.', '书包里有两本书。', ''), ('Ôn Bài 3', '3-duoi', '小猫在哪儿？', '小猫在下边。', '')]
BTVN = 'làm Bài tập YCT 2 – Bài 4 và Bài test 4, tô màu một con vật rồi giới thiệu tên và màu của nó, quay video nộp lên Google Classroom.'
