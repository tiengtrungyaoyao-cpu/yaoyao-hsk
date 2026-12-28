TEN = '我可以坐这儿吗？'; VI = 'Mình ngồi đây được không?'; BIA = 'bk1'
# khoá chữ phiên_âm nghĩa ảnh [băng 1-1: lần đọc thứ hai]
TU = '''keyi 可以 kěyǐ có_thể,_được_phép duoc 11.78 12.90
bukeyi 不可以 bù_kěyǐ không_được khong
zuo 坐 zuò ngồi ngoi
zuoxia 坐下 zuòxia ngồi_xuống xuong
zhanqilai 站起来 zhàn_qǐlai đứng_lên dung
qing 请 qǐng mời,_xin_mời moi 18.55 19.35
bukeqi 不客气 bú_kèqi không_có_gì khongcogi 22.55 23.69
buyao 不要 bú_yào đừng,_không_nên dungnoi 27.02 27.83
shuohua 说话 shuōhuà nói_chuyện noi 30.66 31.68
duibuqi 对不起 duìbuqǐ xin_lỗi xinloi 34.53 35.58
meiguanxi 没关系 méi_guānxi không_sao_đâu khongsao 38.68 39.83'''
THEM = '灰姑娘=Huīgūniang;穿=chuān;跳舞=tiàowǔ;谢谢你=xièxie nǐ;请你=qǐng nǐ;看电视=kàn diànshì'
IMG = {'duoc': 'person-gesturing-ok', 'khong': 'person-gesturing-no', 'ngoi': ('22', 105, 508, 262, 768), 'xuong': 'chair ; down-arrow@84,26,34', 'dung': 'person-standing@44,52,92 ; up-arrow@86,26,30', 'moi': 'woman-tipping-hand',
 'khongcogi': 'smiling-face-with-smiling-eyes@50,46,84 ; waving-hand@84,80,36', 'dungnoi': 'raised-hand@50,52,86', 'noi': 'speaking-head@38,58,74 ; speech-balloon@78,26,42', 'xinloi': 'person-bowing', 'khongsao': 'grinning-face-with-smiling-eyes@46,46,82 ; ok-hand@82,78,42', 'camon': 'folded-hands',
 'bk1': ('06', 66, 106, 590, 386), 'bk2': ('06', 62, 440, 508, 742), 'tr1': ('06', 1368, 180, 1632, 474), 'tr2': ('06', 1628, 180, 1898, 474), 'tr3': ('06', 1388, 508, 1632, 798), 'tr4': ('06', 1662, 500, 1898, 764),
 't1': ('06', 2145, 200, 2240, 280), 't2': ('06', 2148, 287, 2228, 370), 't3': ('06', 2155, 385, 2236, 462), 't4': ('06', 2134, 470, 2242, 552), 'im': 'shushing-face', 'xemtv': 'child@32,60,64 ; television@74,40,54'}
MUCTIEU = [('duoc', 'Xin phép: con có thể… không?'), ('camon', 'Nói cảm ơn, xin lỗi lễ phép'), ('dungnoi', 'Nhắc bạn đừng làm gì')]
ON = [('chishenme1', '你吃什么？|Bạn ăn gì?', '我吃苹果。|Mình ăn táo.'), ('xuexiao', '你姐姐在家吗？|Chị bạn có ở nhà không?', '不在，她在学校。|Không, chị ấy ở trường.')]
IMG['chishenme1'] = 'boy@34,54,66 ; red-apple@76,60,42'
KHOI = ['shui', 'dangao', 'zaijian', 'xuexiao', 'pingguo', 'niunai']
BANG = '''2 3.14 5.81 你好，我可以坐这儿吗？|Chào bạn, mình ngồi đây được không?
2 6.61 8.32 可以。请坐。|Được. Mời bạn ngồi.
2 9.24 9.89 谢谢！|Cảm ơn!
2 10.82 11.80 不客气。|Không có gì.
2 13.75 15.49 请不要说话。|Xin đừng nói chuyện.
2 16.64 18.68 好的，对不起。|Vâng, xin lỗi.
2 19.49 20.59 没关系。|Không sao đâu.
4 5.54 8.53 我可以去吗？/不可以。|Con đi được không ạ?/Không được.
4 9.87 14.77 我可以穿吗？/可以。/谢谢你！|Con mặc được không ạ?/Được chứ./Cảm ơn bà!
4 16.77 20.99 我可以请你跳舞吗？/好的。|Tôi mời cô nhảy được không?/Vâng.
4 22.56 23.65 你去哪儿？|Cô đi đâu vậy?
5 8.53 9.61 请坐。|Mời ngồi.
5 11.93 13.51 谢谢妈妈！|Con cảm ơn mẹ!
5 20.42 24.95 今天吃面条，可以吗？/好的。|Hôm nay ăn mì, được không?/Vâng ạ.'''
BAI = [
 ('tu', 'keyi', '我可以喝水吗？|Con uống nước được không ạ?', '可以。|Được.'),
 ('mr', '可以 — 不可以|kěyǐ — bù kěyǐ|Được hay không được?', ['keyi', 'bukeyi']),
 ('thay', '我可以……吗？||Xin phép cô nhé', '可以吗？|Được không ạ?', '我可以{}吗？|Con {} được không ạ?', [('shui', '喝水', 'uống nước'), ('dangao', '吃蛋糕', 'ăn bánh ga-tô'), ('niunai', '喝牛奶', 'uống sữa'), ('shangdian', '去商店', 'đi cửa hàng')]),
 ('tu', 'zuo', '我坐这儿。|Mình ngồi đây.', '妈妈坐那儿。|Mẹ ngồi ở kia.'),
 ('mr', '坐下 — 站起来|zuòxia — zhàn qǐlai|Mở rộng: nghe rồi làm theo', ['zuoxia', 'zhanqilai']),
 ('tu', 'qing', '请坐。|Mời ngồi.', '请喝水。|Mời bạn uống nước.'),
 ('tu', 'bukeqi', '谢谢你！|Cảm ơn bạn!', '不客气。|Không có gì.'),
 ('bk', 1, 'bk1', ['你好，我可以坐这儿吗？', '可以。请坐。', '谢谢！', '不客气。'], '他可以坐这儿吗？|Bạn ấy ngồi đây được không?', ['keyi', 'bukeyi', 'zaijian']),
 ('tu', 'buyao', '不要喝这个。|Đừng uống cái này.', '不要去那儿。|Đừng đi đến đó.'),
 ('tu', 'shuohua', '他们在说话。|Các bạn ấy đang nói chuyện.', '请不要说话。|Xin đừng nói chuyện.|im'),
 ('thay', '请不要……||Nhắc bạn nhé', '不要说话！|Đừng nói chuyện!', '请不要{}。|Xin đừng {}.', [('shuohua', '说话', 'nói chuyện'), ('zhanqilai', '站起来', 'đứng lên'), ('zuoxia', '坐下', 'ngồi xuống')]),
 ('tu', 'duibuqi', '老师，对不起！|Thưa cô, em xin lỗi ạ!'),
 ('tu', 'meiguanxi', '对不起！|Xin lỗi!|duibuqi', '没关系。|Không sao đâu.'),
 ('bk', 2, 'bk2', ['请不要说话。', '好的，对不起。', '没关系。'], '他们可以说话吗？|Các bạn ấy nói chuyện được không?', ['bukeyi', 'keyi', 'zuo']),
 ('truyen', '灰姑娘|Huīgūniang|Truyện nhỏ: Cô bé Lọ Lem', [('tr1', '我可以去吗？/不可以。'), ('tr2', '我可以穿吗？/可以。/谢谢你！'), ('tr3', '我可以请你跳舞吗？/好的。'), ('tr4', '你去哪儿？')]),
 ('ve', '谢谢，不客气||Đọc theo nhịp', (3, 2.41, 118.54), [('camon', '爸爸，爸爸，谢谢您。妈妈，妈妈，谢谢您。|Bố ơi, cảm ơn bố. Mẹ ơi, cảm ơn mẹ.'), ('khongcogi', '不客气，不客气。|Không có gì, không có gì.'), ('xinloi', '哥哥，哥哥，对不起。姐姐，姐姐，对不起。|Anh ơi, em xin lỗi. Chị ơi, em xin lỗi.'), ('khongsao', '没关系，没关系。|Không sao đâu, không sao đâu.')])]
NOI = [('谢谢你！', '不客气。'), ('对不起！', '没关系。'), ('你喝水吗？|Bạn uống nước không?', '不喝，谢谢。|Mình không uống, cảm ơn.')]
XEP = ['我 可以 坐 这儿 吗？|Mình ngồi đây được không?', '请 不要 说话。|Xin đừng nói chuyện.', '他们 在 说话。|Các bạn ấy đang nói chuyện.', '我 可以 喝 牛奶 吗？|Con uống sữa được không ạ?', '妈妈 坐 那儿。|Mẹ ngồi ở kia.', '老师， 我 可以 说话 吗？|Thưa cô, em nói được không ạ?']
NOUN = ['zuo', 'shuohua', 'duibuqi', 'keyi', 'bukeyi', 'zhanqilai', 'zuoxia', 'shui', 'dangao', 'niunai', 'mifan', 'pingguo', 'shangdian', 'xuexiao']
TV = ['keyi', 'zuo', 'qing', 'bukeqi', 'buyao', 'shuohua', 'duibuqi', 'meiguanxi', 'xiexie', 'zaijian', 'laoshi', 'zher', 'nar4', 'xuexiao']
GAMES = ['nghe', 'bong', 'cau', 'khac']; DAI = ['hop', 'dapnhanh', 'matthan']; MAT = ['dangao', 'pingguo', 'niunai', 'shui', 'mifan']
KHAC = [(['zuo', 'zhanqilai', 'shuohua', 'pingguo'], 3), (['duibuqi', 'niunai', 'xiexie', 'bukeqi'], 1), (['mao', 'gou', 'qing', 'yu'], 2), (['laoshi', 'gege', 'jiejie', 'buyao'], 3), (['shui', 'niunai', 'zuo', 'mifan'], 2)]
VIET = '坐请不'
NGHE = [('我可以吃蛋糕吗？/可以。|Con ăn bánh được không ạ?/Được.', ['dangao', 'pingguo', 'mifan']), ('你去哪儿？/我去学校。|Bạn đi đâu?/Mình đi đến trường.', ['xuexiao', 'shangdian', 'jia']), ('妈妈，对不起。/没关系。|Mẹ ơi, con xin lỗi./Không sao đâu.', ['duibuqi', 'zuo', 'shuohua']), ('请坐，你喝什么？/我喝水，谢谢。|Mời ngồi, bạn uống gì?/Mình uống nước, cảm ơn.', ['shui', 'niunai', 'dangao'])]
THEO = [('bk1', '你好，我可以坐这儿吗？'), ('ngoi', '请坐。'), ('camon', '谢谢你！'), ('khongcogi', '不客气。'), ('im', '请不要说话。'), ('xinloi', '好的，对不起。')]
KHAU = [('camon', '谢谢你！', '不客气。', '不客气'), ('xinloi', '对不起！', '没关系。', '没关系'), ('ngoi', '我可以坐这儿吗？|Mình ngồi đây được không?', '可以，请坐。|Được, mời bạn ngồi.', '可以|坐'), ('shui', '你喝水吗？', '不喝，谢谢。', '喝|谢谢'), ('dangao', '你爱吃什么？|Bạn thích ăn gì?', '我爱吃蛋糕。|Mình thích ăn bánh ga-tô.', '吃')]
TEST = {'tf': [('请坐。', 't1', 0), ('谢谢妈妈！', 't2', 1), ('请不要说话。', 't3', 1), ('今天吃面条，可以吗？/好的。', 't4', 0)],
 'dap': (['不，谢谢。', '可以，请坐。', '不客气。', '好的，对不起。'], [('谢谢。|Cảm ơn.', 2), ('你喝水吗？', 0), ('请不要说话。', 3), ('你好，我可以坐这儿吗？', 1)])}
THEMNGHE = [('我可以喝牛奶吗？/不可以，喝水。|Con uống sữa được không ạ?/Không, uống nước đi.', ['shui', 'niunai', 'pingguo']), ('请站起来。|Mời em đứng lên.', ['zhanqilai', 'zuoxia', 'shuohua']), ('老师好！/你好，请坐。|Em chào cô ạ!/Chào em, mời em ngồi.', ['zuo', 'duibuqi', 'zhanqilai'])]
HOP = [('Nói tiếng Trung', '', 'Con uống nước được không ạ?', '我可以喝水吗？', ''), ('Làm động tác', '', '请站起来！', 'Đứng lên', 'rồi nói: 谢谢老师！'), ('Trả lời nhanh', 'duibuqi', '对不起！', '没关系。', ''), ('Đặt câu', 'shuohua', 'Dùng từ 不要', '请不要说话。', '')]
BTVN = 'làm Bài tập YCT 2 – Bài 1 và Bài test 1, quay video đọc hai bài khóa rồi nộp lên Google Classroom.'
