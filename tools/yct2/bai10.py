TEN = '你怎么了？'; VI = 'Con sao thế?'; BIA = 'bk1'
TU = '''jiao3 脚 jiǎo bàn_chân chan
tou 头 tóu đầu dau
ya 牙 yá răng rang
duzi 肚子 dùzi bụng bung
tui 腿 tuǐ chân,_đùi dui
teng 疼 téng đau dau2
fashao 发烧 fā_shāo sốt sot
kesou 咳嗽 késou ho ho
zenmele 怎么了 zěnme_le sao_thế,_bị_làm_sao saothe
yiyuan 医院 yīyuàn bệnh_viện benhvien'''
THEM = '去看医生=qù kàn yīshēng;看医生=kàn yīshēng;以前=yǐqián;毛毛虫=máomaochóng;小蝴蝶=xiǎo húdié;飞=fēi;还是=háishi;家里=jiā li;不去=bú qù;好多了=hǎo duō le;怎么=zěnme;中午=zhōngwǔ;好了吗=hǎo le ma'
IMG = {'chan': 'foot', 'dau': 'boy', 'rang': 'tooth', 'bung': 'person-standing@50,52,92 ; red-circle@50,52,16', 'dui': 'leg', 'dau2': 'face-with-head-bandage', 'sot': 'face-with-thermometer', 'ho': 'sneezing-face', 'saothe': 'worried-face@42,54,76 ; red-question-mark@84,24,36', 'benhvien': 'hospital',
 'dauchan': 'foot@36,56,66 ; collision@74,28,44', 'dauran': 'tooth@36,56,62 ; collision@74,28,44', 'daudau': 'face-with-head-bandage@42,56,74 ; collision@80,22,38', 'daubung': 'person-standing@46,52,94 ; collision@46,54,24', 'het': 'beaming-face-with-smiling-eyes@42,52,74 ; thumbs-up@80,72,40', 'khongdihoc': 'school@44,50,78 ; cross-mark@76,72,40', 'hetsua': 'glass-of-milk@42,50,76 ; cross-mark@76,72,38',
 'bk1': ('50', 74, 108, 614, 382), 'bk2': ('50', 74, 428, 614, 704), 'tr1': ('50', 1338, 158, 1594, 460), 'tr2': ('50', 1606, 156, 1860, 458), 'tr3': ('50', 1340, 474, 1594, 782), 'tr4': ('50', 1606, 476, 1860, 766)}
for q, y1, y2 in [(1, 167, 231), (2, 255, 318), (3, 341, 404), (4, 430, 490)]:
    for t, x1, x2 in [('a', 2104, 2206), ('b', 2232, 2336), ('c', 2360, 2468)]: IMG[f't{q}{t}'] = ('50', x1, y1, x2, y2)
MUCTIEU = [('saothe', 'Hỏi thăm: 你怎么了？'), ('dauchan', 'Nói mình đau ở đâu'), ('het', 'Nói: hết đau rồi, không … nữa')]
ON = [('9-xong', '你今天吃什么了？', '我吃了两个包子。'), ('9-vetranh', '你昨天做什么了？', '我画画儿了。')]
KHOI = ['shou', 'yanjing', 'erduo', 'bizi', 'toufa', 'yisheng']
BANG = '''2 2.72 4.56 明明，起床！|Minh Minh, dậy đi con!
2 5.90 10.79 妈妈，我今天不去学校了，可以吗？|Mẹ ơi, hôm nay con không đi học nữa được không?
2 12.10 13.16 你怎么了？|Con sao thế?
2 14.60 15.89 我脚疼！|Con đau chân!
2 17.35 19.02 我们去看医生。|Mẹ con mình đi khám bác sĩ.
2 20.17 24.39 妈妈，我不去医院，我去学校。|Mẹ ơi, con không đi bệnh viện, con đi học.
2 25.39 28.59 去学校？你脚不疼了？|Đi học? Chân con hết đau rồi à?
2 30.03 30.91 不疼了！|Hết đau rồi ạ!
3 6.72 11.57 你们好！/你是谁？我们不认识你！|Chào các bạn!/Bạn là ai? Chúng mình không quen bạn!
3 12.52 16.93 我以前是毛毛虫，现在是小蝴蝶了！|Trước đây mình là sâu róm, bây giờ là bướm nhỏ rồi!
3 18.56 22.63 你会飞了！/你比以前漂亮了！|Bạn biết bay rồi!/Bạn đẹp hơn trước rồi!
3 24.76 30.62 以前我们是好朋友，现在还是好朋友！|Trước đây chúng mình là bạn tốt, bây giờ vẫn là bạn tốt!
4 7.76 11.74 你姐姐去哪儿了？/她去医院了。|Chị bạn đi đâu rồi?/Chị ấy đi bệnh viện rồi.
4 15.15 20.30 你的脚怎么样了？/好多了，谢谢你。|Chân bạn thế nào rồi?/Đỡ nhiều rồi, cảm ơn bạn.
4 23.79 28.73 医生，我的耳朵好了吗？/我看看。|Bác sĩ ơi, tai cháu khỏi chưa ạ?/Để bác xem.
4 32.51 38.09 他怎么了？/没关系，他觉得不好吃。|Em ấy sao thế?/Không sao, em ấy thấy không ngon.'''
BAI = [
 ('tu', 'jiao3', '我的脚很大。|Bàn chân mình rất to.', '你的脚真小！|Chân bạn nhỏ thật!'),
 ('mr', '头 牙 肚子 腿||Mở rộng: cơ thể của mình', ['tou', 'ya', 'duzi', 'tui']),
 ('tu', 'teng', '疼不疼？|Có đau không?', '我脚疼。|Mình đau chân.|dauchan'),
 ('tu', 'zenmele', '弟弟怎么了？|Em trai sao thế?', '你怎么了？'),
 ('thay', '你怎么了？||Bấm tranh rồi nói đau ở đâu', '你怎么了？', '我{}疼。|Con đau {}.', [('dauchan', '脚', 'chân'), ('daudau', '头', 'đầu'), ('dauran', '牙', 'răng'), ('daubung', '肚子', 'bụng')]),
 ('mr', '发烧 — 咳嗽|fā shāo — késou|Mở rộng: con bị ốm', ['fashao', 'kesou']),
 ('bk', 1, 'bk1', ['明明，起床！', '妈妈，我今天不去学校了，可以吗？', '你怎么了？', '我脚疼！'], '明明怎么了？|Minh Minh sao thế?', ['dauchan', 'dauran', 'daudau']),
 ('tu', 'yiyuan', '这是医院。|Đây là bệnh viện.', '我不要去医院。|Con không muốn đi bệnh viện.'),
 ('tu', 'yisheng', '他是医院的医生。|Chú ấy là bác sĩ của bệnh viện.', '我们去看医生。'),
 ('thay', '不……了||Không … nữa', '你怎么了？', '我{}了。|Mình {} nữa.', [('het', '不疼', 'không đau'), ('khongdihoc', '不去学校', 'không đi học'), ('9-chuaxong', '不吃', 'không ăn'), ('hetsua', '不喝牛奶', 'không uống sữa')]),
 ('bk', 2, 'bk2', ['我们去看医生。', '妈妈，我不去医院，我去学校。', '去学校？你脚不疼了？', '不疼了！'], '明明要去哪儿？|Minh Minh muốn đi đâu?', ['xuexiao', 'benhvien', 'shangdian']),
 ('truyen', '好朋友|hǎo péngyou|Truyện nhỏ: Bạn tốt', [('tr1', '你们好！/你是谁？我们不认识你！'), ('tr2', '我以前是毛毛虫，现在是小蝴蝶了！'), ('tr3', '你会飞了！/你比以前漂亮了！'), ('tr4', '以前我们是好朋友，现在还是好朋友！')])]
NOI = [('你怎么了？', '我头疼。|Mình đau đầu.'), ('你脚不疼了？|Chân bạn hết đau rồi à?', '不疼了！'), ('妈妈去哪儿了？|Mẹ đi đâu rồi?', '她去医院了。')]
XEP = ['我 今天 不去 学校 了。|Hôm nay mình không đi học nữa.', '你的 脚 还 疼 吗？|Chân bạn còn đau không?', '我们 去 医院 看医生。|Mẹ con mình đi bệnh viện khám bác sĩ.', '家里 没有 牛奶 了。|Trong nhà hết sữa rồi.', '我 的 头 不疼 了。|Đầu mình hết đau rồi.', '我 吃了 很多 冰淇淋， 肚子 疼。|Mình ăn nhiều kem nên đau bụng.']
NOUN = ['jiao3', 'tou', 'ya', 'duzi', 'tui', 'yiyuan', 'yisheng', 'fashao', 'kesou', 'shou', 'yanjing', 'erduo', 'bizi', 'xuexiao', 'bingqilin', 'xiongmao']
TV = ['jiao3', 'tou', 'ya', 'duzi', 'teng', 'zenmele', 'yiyuan', 'yisheng', 'shou', 'erduo', 'shuiguo', 'le', 'hua4', 'pengyou']
GAMES = ['nghe', 'chem', 'nha', 'khac']; DAI = ['hop', 'dapnhanh', 'lohinh']; MAT = ['xiangjiao', 'bingqilin', 'baozi', 'pingguo']
NHA = ([['身体', 'shēntǐ', 'Cơ thể'], ['水果', 'shuǐguǒ', 'Hoa quả'], ['人', 'rén', 'Người'], ['动物', 'dòngwù', 'Con vật']], [['jiao3', 'shou', 'erduo', 'yanjing', 'bizi'], ['xiangjiao', 'xigua', 'putao'], ['yisheng', 'chushi', 'laoshi'], ['xiongmao', 'mao', 'niao']])
KHAC = [(['jiao3', 'shou', 'tou', 'xiangjiao'], 3), (['yiyuan', 'xuexiao', 'shangdian', 'ya'], 3), (['fashao', 'huahuar', 'kesou', 'teng'], 1), (['yisheng', 'laoshi', 'xuesheng', 'bingqilin'], 3)]
VIET = '头牙手'
NGHE = [('你怎么了？/我牙疼。|Bạn sao thế?/Mình đau răng.', ['dauran', 'dauchan', 'daubung']), ('你去哪儿？/我去医院看医生。|Bạn đi đâu?/Mình đi bệnh viện khám bác sĩ.', ['benhvien', 'xuexiao', 'shangdian']), ('妹妹怎么了？/她发烧了。|Em gái sao thế?/Em bị sốt.', ['sot', 'dauchan', 'dauran']), ('你头还疼吗？/不疼了！|Đầu bạn còn đau không?/Hết đau rồi!', ['het', 'daudau', 'ho'])]
THEM += ';还=hái'
THEO = [('saothe', '你怎么了？'), ('dauchan', '我脚疼！'), ('khongdihoc', '妈妈，我今天不去学校了，可以吗？'), ('5-bacsi', '我们去看医生。'), ('het', '不疼了！'), ('tr2', '我以前是毛毛虫，现在是小蝴蝶了！')]
KHAU = [('daudau', '你怎么了？', '我头疼。', '疼'), ('het', '你脚不疼了？', '不疼了，谢谢！|Hết đau rồi, cảm ơn!', '疼'), ('benhvien', '你要去医院吗？|Con có muốn đi bệnh viện không?', '我不要去医院。', '去|医院'), ('hetsua', '家里有牛奶吗？|Trong nhà có sữa không?', '家里没有牛奶了。', '没有|有'), ('sot', '你今天怎么不去学校？|Sao hôm nay bạn không đi học?', '我发烧了。|Mình bị sốt.', '疼|发烧|咳嗽|医')]
TEST = {'nghe': [('你姐姐去哪儿了？/她去医院了。', ['t1a', 't1b', 't1c'], 2), ('你的脚怎么样了？/好多了，谢谢你。', ['t2a', 't2b', 't2c'], 1), ('医生，我的耳朵好了吗？/我看看。', ['t3a', 't3b', 't3c'], 1), ('他怎么了？/没关系，他觉得不好吃。', ['t4a', 't4b', 't4c'], 0)],
 'dien': (['怎么', '不', '了', '可以'], [('妈妈，家里没有牛奶（　）。/我明天去买。|Mẹ ơi, trong nhà hết sữa rồi./Mai mẹ đi mua.', 2), ('请喝茶。/（　）喝了，我现在要去学校。|Mời bạn uống trà./Mình không uống nữa, bây giờ mình phải đến trường.', 1), ('姐姐，你的手（　）了？/没关系。|Chị ơi, tay chị sao thế?/Không sao đâu.', 0), ('今天中午吃米饭，（　）吗？/可以。|Trưa nay ăn cơm, được không?/Được.', 3)])}
THEMNGHE = [('你怎么了？/我肚子疼。|Bạn sao thế?/Mình đau bụng.', ['daubung', 'daudau', 'dauran']), ('你今天去学校吗？/不去，我咳嗽。|Hôm nay bạn đi học không?/Không, mình bị ho.', ['ho', 'dauchan', 'het']), ('妈妈，我要喝牛奶。/家里没有牛奶了。|Mẹ ơi, con muốn uống sữa./Trong nhà hết sữa rồi.', ['hetsua', '9-chuaxong', 'khongdihoc'])]
HOP = [('Đóng vai bác sĩ', '5-bacsi', '你怎么了？', '我牙疼。', ''), ('Làm động tác', '', '我肚子疼！', 'Ôm bụng', 'cả lớp hỏi: 你怎么了？'), ('Nói tiếng Trung', '', 'Hôm nay mình không đi học nữa.', '我今天不去学校了。', ''), ('Ôn Bài 9', '9-chuaxong', 'Đổi sang “chưa ăn”: 我吃水果了。', '我没吃水果。', '')]
THEM += ';没吃=méi chī;没=méi'
BTVN = 'làm Bài tập YCT 2 – Bài 10 và Bài test 10, đóng vai bác sĩ – bệnh nhân với bố mẹ, quay video nộp lên Google Classroom.'
