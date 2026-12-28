TEN = '你今天做什么了？'; VI = 'Hôm nay con đã làm gì?'; BIA = 'bk1'
TU = '''xiangjiao 香蕉 xiāngjiāo chuối chuoi
xiongmao 熊猫 xióngmāo gấu_trúc gautruc
shuiguo 水果 shuǐguǒ hoa_quả hoaqua
xigua 西瓜 xīguā dưa_hấu dua
caomei 草莓 cǎoméi dâu_tây dau
putao 葡萄 pútao nho nho
le 了 le đã,_rồi xong
hua4 画 huà vẽ ve
huahuar 画画儿 huà_huàr vẽ_tranh vetranh
bingqilin 冰淇淋 bīngqílín kem kem
mei 没 méi không,_chưa_(làm) chuaxong'''
THEM = '大熊猫=dà xióngmāo;没有=méiyǒu;动物=dòngwù;看医生=kàn yīshēng;还=hái;很多=hěn duō;东西=dōngxi;四杯=sì bēi;贝贝=Bèibei;饭=fàn;如果=rúguǒ;就=jiù;拍拍手=pāi pāi shǒu;跺跺脚=duò duò jiǎo;没吃=méi chī;没画=méi huà;没有=méiyǒu;看电视=kàn diànshì;看书=kàn shū;只熊猫=zhī xióngmāo;这只=zhè zhī;三个冰淇淋=sān ge bīngqílín;睡觉=shuì jiào;两只大熊猫=liǎng zhī dà xióngmāo'
IMG = {'chuoi': 'banana', 'gautruc': 'panda', 'hoaqua': 'red-apple@28,32,46 ; banana@70,30,46 ; grapes@30,72,44 ; watermelon@72,72,46', 'dua': 'watermelon', 'dau': 'strawberry', 'nho': 'grapes', 'xong': 'check-mark-button@78,76,40 ; fork-and-knife-with-plate@42,42,72', 've': 'paintbrush@34,60,58 ; artist-palette@68,40,58', 'vetranh': ('46', 1482, 434, 1606, 512), 'kem': 'soft-ice-cream',
 'tao1chuoi1': 'red-apple + banana', 'chuaxong': 'cross-mark@78,76,38 ; fork-and-knife-with-plate@42,42,72', 'chimdo': 'bird', 'meovang': 'cat', 'chotrang': 'poodle', 'vochan': 'foot@50,50,70', 'votay': 'clapping-hands',
 'bk1': ('46', 84, 110, 620, 390), 'bk2': ('46', 98, 418, 624, 706), 'tr1': ('46', 748, 158, 1000, 462), 'tr2': ('46', 1012, 158, 1264, 460), 'tr3': ('46', 748, 478, 1000, 782), 'tr4': ('46', 1012, 476, 1264, 762),
 't1': ('46', 1482, 162, 1602, 236), 't2': ('46', 1494, 248, 1588, 328), 't3': ('46', 1510, 338, 1566, 420), 't4': ('46', 1484, 436, 1604, 512)}
MUCTIEU = [('xong', 'Kể việc đã làm: …了'), ('chuaxong', 'Nói việc chưa làm: 没…'), ('hoaqua', 'Gọi tên hoa quả con ăn')]
ON = [('8-ban', '你有几个好朋友？', '我有三个好朋友。'), ('7-nang', '今天天气怎么样？', '今天是晴天。|Hôm nay trời nắng.')]
KHOI = ['pingguo', 'xiangjiao', 'xigua', 'caomei', 'mao', 'gou']
BANG = '''3 3.24 6.03 熊猫贝贝喜欢画画儿。|Gấu trúc Bối Bối thích vẽ tranh.
3 7.01 14.46 今天它画了一只小鸟、一只小猫和一只小狗。|Hôm nay bạn ấy vẽ một con chim nhỏ, một con mèo con và một con chó con.
3 15.47 17.61 小鸟是红色的，|Chim nhỏ màu đỏ,
3 18.26 20.46 小猫是黄色的，|mèo con màu vàng,
3 21.14 23.66 小狗是白色的。|chó con màu trắng.
5 7.22 12.88 你今天吃什么了？/我吃了很多东西。|Hôm nay cháu ăn gì rồi?/Cháu ăn nhiều thứ lắm.
5 14.14 23.77 你吃了什么东西？/吃了一个香蕉、两个苹果，还有冰淇淋。|Cháu đã ăn những gì?/Cháu ăn một quả chuối, hai quả táo, còn có kem nữa.
5 25.12 31.00 你吃了几个冰淇淋？/吃了三个冰淇淋。|Cháu ăn mấy cái kem?/Cháu ăn ba cái kem.
5 32.94 38.45 还吃了什么？/还喝了四杯冰水。|Còn ăn gì nữa?/Cháu còn uống bốn cốc nước đá.
6 10.45 12.46 两只大熊猫|hai con gấu trúc lớn
6 16.35 17.58 没睡觉|không ngủ
6 20.58 22.04 吃香蕉|ăn chuối
6 25.88 26.80 画画儿|vẽ tranh'''
BAI = [
 ('tu', 'xiangjiao', '香蕉是黄色的。|Quả chuối màu vàng.', '我爱吃香蕉。|Mình thích ăn chuối.'),
 ('tu', 'xiongmao', '我喜欢大熊猫。|Mình thích gấu trúc lớn.', '熊猫很可爱。|Gấu trúc rất đáng yêu.'),
 ('tu', 'shuiguo', '你喜欢吃什么水果？|Bạn thích ăn quả gì?', '桌子上有很多水果。|Trên bàn có rất nhiều hoa quả.'),
 ('mr', '水果|shuǐguǒ|Mở rộng: các loại quả', ['pingguo', 'xiangjiao', 'xigua', 'caomei', 'putao']),
 ('thay', '你喜欢吃什么水果？||Chọn quả con thích', '你喜欢吃什么水果？', '我喜欢吃{}。|Mình thích ăn {}.', [('xiangjiao', '香蕉', 'chuối'), ('xigua', '西瓜', 'dưa hấu'), ('caomei', '草莓', 'dâu tây'), ('putao', '葡萄', 'nho'), ('pingguo', '苹果', 'táo')]),
 ('tu', 'le', '你吃什么了？|Bạn ăn gì rồi?', '我吃了一个香蕉。|Mình đã ăn một quả chuối.|chuoi'),
 ('thay', '你吃了什么？||Kể xem con đã ăn gì', '你今天吃什么了？', '我吃了{}。|Mình đã ăn {}.', [('4-haitao', '两个苹果', 'hai quả táo'), ('kem', '一个冰淇淋', 'một cái kem'), ('5-banhbao', '三个包子', 'ba cái bánh bao'), ('tao1chuoi1', '一个苹果和一个香蕉', 'một quả táo và một quả chuối')]),
 ('tu', 'hua4', '我画了一只小猫。|Mình đã vẽ một con mèo con.', '弟弟在画画儿。|Em trai đang vẽ tranh.|vetranh'),
 ('tu', 'mei', '我没吃水果。|Mình chưa ăn hoa quả.|chuaxong', '他没有画熊猫。|Bạn ấy không vẽ gấu trúc.|gautruc'),
 ('mr', '吃了 — 没吃|chī le — méi chī|Đã làm hay chưa làm?', ['le', 'mei']),
 ('thay', '你昨天做什么了？||Bấm tranh rồi kể', '你昨天做什么了？|Hôm qua bạn đã làm gì?', '我昨天{}了。|Hôm qua mình đã {}.', [('huahuar', '画画儿', 'vẽ tranh'), ('dianshi', '看电视', 'xem ti vi'), ('kanshu', '看书', 'đọc sách'), ('zuofan', '做饭', 'nấu ăn')]),
 ('bk', 1, 'bk1', ['你今天吃水果了吗？|Hôm nay con ăn hoa quả chưa?', '吃了。|Con ăn rồi.', '吃了什么水果？|Ăn quả gì?', '吃了一个苹果和一个香蕉。|Con ăn một quả táo và một quả chuối.'], '她吃了什么水果？|Bạn ấy đã ăn quả gì?', ['tao1chuoi1', 'dua', 'nho']),
 ('bk', 2, 'bk2', ['你今天做什么了？', '我画画儿了。|Con vẽ tranh.', '这只熊猫真漂亮！|Con gấu trúc này đẹp thật!', '爸爸，我没画熊猫，这是小狗！|Bố ơi, con có vẽ gấu trúc đâu, đây là chó con mà!'], '他画什么了？|Bạn ấy đã vẽ gì?', ['gou', 'gautruc', 'mao']),
 ('truyen', '熊猫贝贝||Nghe rồi xem Bối Bối vẽ gì', [('gautruc', '熊猫贝贝喜欢画画儿。'), ('ve', '今天它画了一只小鸟、一只小猫和一只小狗。'), ('chimdo', '小鸟是红色的，'), ('meovang', '小猫是黄色的，'), ('chotrang', '小狗是白色的。')]),
 ('truyen', '看医生|kàn yīshēng|Truyện nhỏ: Đi khám bác sĩ', [('tr1', '你今天吃什么了？/我吃了很多东西。'), ('tr2', '你吃了什么东西？/吃了一个香蕉、两个苹果，还有冰淇淋。'), ('tr3', '你吃了几个冰淇淋？/吃了三个冰淇淋。'), ('tr4', '还吃了什么？/还喝了四杯冰水。')]),
 ('ve', '拍拍手，跺跺脚||Hát và làm theo', (4, 3.39, 40.68), [('votay', '如果吃了香蕉你就拍拍手，|Nếu ăn chuối rồi thì con vỗ tay,'), ('vochan', '如果没吃香蕉你就跺跺脚，|Nếu chưa ăn chuối thì con giậm chân,'), ('votay', '如果吃了香蕉你就拍拍手，拍拍手，|Nếu ăn chuối rồi thì con vỗ tay, vỗ tay,'), ('vochan', '如果没吃香蕉你就跺跺脚。|Nếu chưa ăn chuối thì con giậm chân.')])]
NOI = [('你今天吃水果了吗？', '吃了，我吃了一个香蕉。|Rồi, mình ăn một quả chuối.'), ('你画熊猫了吗？|Bạn vẽ gấu trúc à?', '我没画熊猫。|Mình không vẽ gấu trúc.'), ('你昨天做什么了？', '我看电视了。|Mình đã xem ti vi.')]
XEP = ['我 吃了 一个 香蕉。|Mình đã ăn một quả chuối.', '你 今天 做 什么 了？|Hôm nay con đã làm gì?', '我 没画 熊猫。|Mình không vẽ gấu trúc.', '这只 熊猫 真 漂亮！|Con gấu trúc này đẹp thật!', '妹妹 喜欢 吃 草莓。|Em gái thích ăn dâu tây.', '我 昨天 没看 电视。|Hôm qua mình không xem ti vi.']
THEM += ';没看=méi kàn;没=méi;没睡觉=méi shuì jiào;没起床=méi qǐ chuáng'
NOUN = ['xiangjiao', 'xiongmao', 'xigua', 'caomei', 'putao', 'bingqilin', 'huahuar', 'pingguo', 'yeye', 'nainai', 'xiayu', 'naicha', 'hua', 'dianshi']
TV = ['xiangjiao', 'xiongmao', 'shuiguo', 'le', 'hua4', 'mei', 'pengyou', 'xuesheng', 'zuotian', 'tianqi', 'mai', 'haochi', 'zuofan', 'xigua']
GAMES = ['goimon', 'bong', 'nha', 'the']; DAI = ['hop', 'matthan', 'lohinh']; MAT = ['xiangjiao', 'xigua', 'caomei', 'putao', 'pingguo', 'bingqilin']
GOI = [('我喜欢吃草莓。', 'caomei', '1:11-be1'), ('我要一个香蕉。|Mình muốn một quả chuối.', 'xiangjiao', '1:11-be2'), ('西瓜多少钱？|Dưa hấu bao nhiêu tiền?', 'xigua', '1:11-be1'), ('我想吃冰淇淋。|Mình muốn ăn kem.', 'bingqilin', '1:11-be2'), ('我买两个苹果。|Mình mua hai quả táo.', 'pingguo', '1:11-be1'), ('我爱吃葡萄。|Mình thích ăn nho.', 'putao', '1:11-be2')]
THEM += ';想=xiǎng'
NHA = ([['水果', 'shuǐguǒ', 'Hoa quả'], ['动物', 'dòngwù', 'Con vật'], ['喝的', 'hē de', 'Đồ uống'], ['天气', 'tiānqì', 'Thời tiết']], [['xiangjiao', 'xigua', 'caomei', 'putao'], ['xiongmao', 'mao', 'gou'], ['naicha', 'guozhi'], ['xiayu', 'xiaxue', 'qingtian']])
KHAC = [(['xiangjiao', 'xigua', 'xiongmao', 'putao'], 2), (['mao', 'gou', 'xiongmao', 'caomei'], 3), (['huahuar', 'changge', 'tiaowu', 'shuiguo'], 3), (['zuotian', 'pengyou', 'tongxue', 'xuesheng'], 0)]
VIET = '画水果'
NGHE = [('你今天吃水果了吗？/吃了，我吃了草莓。|Hôm nay bạn ăn hoa quả chưa?/Rồi, mình ăn dâu tây.', ['dau', 'dua', 'nho']), ('你昨天做什么了？/我看电视了。', ['3-tv', 'vetranh', '5-nau']), ('你画了什么？/我画了一只熊猫。|Bạn đã vẽ gì?/Mình vẽ một con gấu trúc.', ['gautruc', 'gou', 'niao']), ('妈妈买什么了？/她买了很多香蕉。|Mẹ đã mua gì?/Mẹ mua rất nhiều chuối.', ['chuoi', '6-hoa', 'kem'])]
THEO = [('hoaqua', '你今天吃水果了吗？'), ('tao1chuoi1', '吃了一个苹果和一个香蕉。'), ('bk2', '你今天做什么了？'), ('vetranh', '我画画儿了。'), ('gautruc', '这只熊猫真漂亮！'), ('chotrang', '爸爸，我没画熊猫，这是小狗！')]
KHAU = [('hoaqua', '你今天吃水果了吗？', '吃了，我吃了一个香蕉。', '吃'), ('xong', '你今天吃什么了？', '我吃了两个包子。|Mình đã ăn hai cái bánh bao.', '吃'), ('dau', '你喜欢吃什么水果？', '我喜欢吃草莓。', '喜欢|吃'), ('vetranh', '你昨天做什么了？', '我画画儿了。', '了'), ('gautruc', '你喜欢什么动物？|Bạn thích con vật gì?', '我喜欢熊猫。|Mình thích gấu trúc.', '喜欢')]
TEST = {'tf': [('两只大熊猫', 't1', 0), ('没睡觉', 't2', 1), ('吃香蕉', 't3', 1), ('画画儿', 't4', 1)],
 'dap': (['没起床。', '两个。', '苹果。', '吃了。'], [('你昨天买什么了？|Hôm qua bạn mua gì?', 2), ('你哥哥起床了吗？|Anh bạn dậy chưa?', 0), ('你吃饭了吗？|Bạn ăn cơm chưa?', 3), ('你吃了几个香蕉？|Bạn ăn mấy quả chuối?', 1)])}
THEMNGHE = [('你喝什么了？/我喝了一杯果汁。|Bạn đã uống gì?/Mình uống một cốc nước ép.', ['6-nuocep', '6-tra', '6-coca']), ('弟弟画熊猫了吗？/没有，他画了一只小鸟。|Em trai vẽ gấu trúc à?/Không, em vẽ một con chim nhỏ.', ['niao', 'gautruc', 'mao']), ('你姐姐买西瓜了吗？/没买，她买了葡萄。|Chị bạn mua dưa hấu à?/Không mua, chị mua nho.', ['nho', 'dua', 'dau'])]
THEM += ';没买=méi mǎi'
HOP = [('Kể thật', 'xong', '你今天吃什么了？', '我吃了两个包子。', ''), ('Đổi sang “chưa làm”', '', '我吃水果了。', '我没吃水果。', ''), ('Vẽ nhanh lên bảng', 've', '请画一只熊猫！', 'Vẽ gấu trúc trong 10 giây', 'cả đội nói: 这只熊猫真可爱！'), ('Ôn Bài 8', '8-caohon', 'So sánh, dùng 高很多', '长颈鹿比小狗高很多。', '')]
BTVN = 'làm Bài tập YCT 2 – Bài 9 và Bài test 9, vẽ một con vật rồi kể hôm nay con đã làm gì, quay video nộp lên Google Classroom.'
