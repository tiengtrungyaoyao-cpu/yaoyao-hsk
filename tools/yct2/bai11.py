TEN = '我来北京一年了。'; VI = 'Mình đến Bắc Kinh được một năm rồi.'; BIA = 'bk1'
TU = '''ling 零 líng số_không so0
wan 玩儿 wánr chơi choi
fenzhong 分钟 fēnzhōng phút_(khoảng_thời_gian) phut
xiaoshi 小时 xiǎoshí tiếng_đồng_hồ gio
lai 来 lái đến den
nian 年 nián năm nam
jinnian 今年 jīnnián năm_nay namnay
xuexi 学习 xuéxí học hoc
yong 用 yòng dùng dung
dadianhua 打电话 dǎ_diànhuà gọi_điện_thoại goi
yiqian 以前 yǐqián trước_đây truoc
yundong 运动 yùndòng vận_động,_thể_thao thethao
xiawu 下午 xiàwǔ buổi_chiều chieu'''
THEM = '一小时=yì xiǎoshí;三点零五=sān diǎn líng wǔ;五分钟=wǔ fēnzhōng;十分钟=shí fēnzhōng;二十分钟=èrshí fēnzhōng;玩=wán;朋友们=péngyoumen;半个小时=bàn ge xiǎoshí;一个小时=yí ge xiǎoshí;两个小时=liǎng ge xiǎoshí;睡=shuì;中午=zhōngwǔ;六零七=liù líng qī;八分钟=bā fēnzhōng;两年=liǎng nián;三年=sān nián;几年=jǐ nián;今年八岁=jīnnián bā suì;比以前=bǐ yǐqián;说=shuō;几个椅子=jǐ ge yǐzi;半=bàn;二零二六年=èr líng èr liù nián;头发长=tóufa cháng;一年了=yì nián le'
IMG = {'so0': 'keycap-0', 'choi': 'playground-slide', 'phut': 'stopwatch', 'gio': 'hourglass-not-done', 'den': 'airplane-arrival', 'nam': 'spiral-calendar', 'namnay': 'party-popper@36,46,62 ; calendar@72,62,50', 'hoc': ('54', 70, 540, 250, 726), 'dung': 'pencil@34,46,60 ; palm-up-hand@64,66,62', 'goi': 'boy@34,50,62 ; mobile-phone@76,52,50', 'truoc': 'baby@26,56,46 ; right-arrow@52,50,16 ; boy@78,50,50', 'thethao': 'soccer-ball@34,44,56 ; basketball@72,64,46', 'chieu': 'sunset',
 'diquoc': 'airplane', 'hocvan': 'child@50,38,62 ; blue-book@50,80,46', 'p5': 'stopwatch@34,46,60 ; t:5@76,56,28', 'p10': 'stopwatch@32,46,58 ; t:10@76,56,26', 'p20': 'stopwatch@32,46,58 ; t:20@76,56,26', 'caolen': 'child@30,64,44 ; up-arrow@54,46,18 ; boy@80,50,60', 'dodung': 'mobile-phone@30,46,52 ; x-table@70,60,54',
 'bk1': ('54', 72, 112, 558, 380), 'bk2': ('54', 70, 402, 580, 706), 'tr1': ('54', 726, 156, 978, 456), 'tr2': ('54', 984, 156, 1240, 456), 'tr3': ('54', 726, 478, 978, 780), 'tr4': ('54', 988, 478, 1242, 768),
 'dA': ('54', 1360, 396, 1436, 454), 'dB': ('54', 1498, 386, 1548, 454), 'dC': ('54', 1612, 386, 1684, 454), 'dD': ('54', 1738, 386, 1786, 454)}
IMG['hoc'] = IMG.pop('hocvan'); IMG.pop('dodung'); IMG.pop('diquoc')
MUCTIEU = [('phut', 'Nói giờ có “零”, nói mấy phút'), ('den', 'Nói đến đây bao lâu rồi'), ('caolen', 'Kể mình đã thay đổi: 高了, 长了')]
ON = [('10-daudau', '你怎么了？', '我头疼。'), ('~3:10', '现在几点？|Bây giờ mấy giờ?', '三点十分。|3 giờ 10 phút.')]
KHOI = ['x1', 'dianshi', 'kanshu', 'xuexiao', 'beijing', 'shuijiao']
BANG = '''2 3.76 5.55 妈妈，几点了？|Mẹ ơi, mấy giờ rồi?
2 6.52 8.25 三点零五了。|3 giờ 05 rồi.
2 9.56 12.55 我可以去那儿玩十分钟吗？|Con ra kia chơi mười phút được không ạ?
2 14.01 14.84 可以。|Được.
2 18.01 22.45 我和爸爸妈妈来北京一年了。|Mình và bố mẹ đến Bắc Kinh được một năm rồi.
2 23.42 30.39 我喜欢学习汉语，现在会用汉语打电话了。|Mình thích học tiếng Trung, bây giờ biết gọi điện thoại bằng tiếng Trung rồi.
2 31.79 35.65 我的个子高了，头发长了，|Mình cao lên rồi, tóc dài ra rồi,
2 36.76 41.14 朋友们说我比以前漂亮了！|các bạn nói mình xinh hơn trước!
3 7.51 12.36 早上，我和爸爸运动两个小时。|Buổi sáng, mình và bố tập thể thao hai tiếng.
3 13.71 17.00 中午，我睡一个小时。|Buổi trưa, mình ngủ một tiếng.
3 18.47 22.20 下午，我看一个小时电视。|Buổi chiều, mình xem ti vi một tiếng.
3 23.66 27.30 晚上，我看半个小时书。|Buổi tối, mình đọc sách nửa tiếng.
4 10.23 11.97 现在几点了？|Bây giờ mấy giờ rồi?
4 16.68 18.73 我可以玩十分钟吗？|Mình chơi mười phút được không?
4 22.39 23.89 你在做什么呢？|Bạn đang làm gì thế?
4 27.71 30.18 你弟弟在哪个房间？|Em trai bạn ở phòng nào?'''
BAI = [
 ('tu', 'ling', '三点零五分|3 giờ 05 phút|~3:05', '他的房间是六零七。|Phòng của bạn ấy là 607.'),
 ('thay', '几点了？||Nhìn đồng hồ rồi nói', '几点了？|Mấy giờ rồi?', '{}了。|{} rồi.', [('~3:05', '三点零五', '3 giờ 05'), ('~10:07', '十点零七', '10 giờ 07'), ('~2:08', '两点零八', '2 giờ 08'), ('~6:03', '六点零三', '6 giờ 03')]),
 ('tu', 'wan', '我们去那儿玩儿。|Chúng mình ra kia chơi đi.', '小猫喜欢玩儿。|Mèo con thích chơi.|mao'),
 ('tu', 'fenzhong', '我可以玩十分钟吗？', '看五分钟电视|xem ti vi năm phút|3-tv'),
 ('thay', '可以玩几分钟？||Xin phép mẹ', '你要玩几分钟？|Con muốn chơi mấy phút?', '我可以玩{}吗？|Con chơi {} được không ạ?', [('p5', '五分钟', 'năm phút'), ('p10', '十分钟', 'mười phút'), ('p20', '二十分钟', 'hai mươi phút')]),
 ('bk', 1, 'bk1', ['妈妈，几点了？', '三点零五了。', '我可以去那儿玩十分钟吗？', '可以。'], '现在几点了？', ['~3:05', '~5:03', '~3:50']),
 ('tu', 'lai', '我来北京玩儿。|Mình đến Bắc Kinh chơi.', '你来我家吧！|Bạn đến nhà mình đi!|jia'),
 ('tu', 'nian', '一年有十二个月。|Một năm có mười hai tháng.', '我来北京一年了。|Mình đến Bắc Kinh được một năm rồi.|bk2'),
 ('mr', '今年|jīnnián|Mở rộng: năm nay con mấy tuổi?', ['nian', 'jinnian']),
 ('tu', 'xuexi', '我在学校学习。|Mình học ở trường.', '姐姐喜欢学习。|Chị thích học.'),
 ('tu', 'hanyu', '我学习汉语一年了。|Mình học tiếng Trung được một năm rồi.', '汉语很好玩儿。|Tiếng Trung rất vui.'),
 ('tu', 'yong', '我可以用你的铅笔吗？|Mình dùng bút chì của bạn được không?', '你用这个吧。|Bạn dùng cái này đi.'),
 ('thay', '我可以用……吗？||Mượn đồ lễ phép nhé', '你要用什么？|Bạn cần dùng gì?', '我可以用你的{}吗？|Mình dùng {} của bạn được không?', [('qianbi', '铅笔', 'bút chì'), ('shu', '书', 'sách'), ('yizi', '椅子', 'ghế'), ('zhuozi', '桌子', 'bàn')]),
 ('tu', 'dadianhua', '妈妈在打电话。|Mẹ đang gọi điện thoại.', '我会用汉语打电话。|Mình biết gọi điện bằng tiếng Trung.'),
 ('tu', 'yiqian', '我比以前高了。|Mình cao hơn trước rồi.|caolen', '以前我不会说汉语。|Trước đây mình không biết nói tiếng Trung.'),
 ('thay', '……了||Con đã thay đổi thế nào?', '你怎么样了？|Bạn thế nào rồi?', '{}了。|{} rồi.', [('caolen', '我的个子高', 'Mình cao lên'), ('toufa', '我的头发长', 'Tóc mình dài ra'), ('hanyu', '我会说汉语', 'Mình biết nói tiếng Trung')]),
 ('bk', 2, 'bk2', ['我和爸爸妈妈来北京一年了。', '我喜欢学习汉语，现在会用汉语打电话了。', '我的个子高了，头发长了，', '朋友们说我比以前漂亮了！'], '她现在会做什么了？|Bây giờ bạn ấy biết làm gì rồi?', ['goi', '5-nau', '5-hat']),
 ('mr', '小时 运动 下午||Từ mới trong truyện', ['xiaoshi', 'yundong', 'xiawu']),
 ('truyen', '我的星期天|wǒ de Xīngqītiān|Truyện nhỏ: Chủ nhật của mình', [('tr1', '早上，我和爸爸运动两个小时。'), ('tr2', '中午，我睡一个小时。'), ('tr3', '下午，我看一个小时电视。'), ('tr4', '晚上，我看半个小时书。')])]
THEM += ';十二个月=shí\'èr ge yuè;好玩儿=hǎowánr;吧=ba;十点零七=shí diǎn líng qī;两点零八=liǎng diǎn líng bā;六点零三=liù diǎn líng sān;两点零七=liǎng diǎn líng qī'
NOI = [('几点了？', '三点零五了。'), ('你来北京几年了？|Bạn đến Bắc Kinh mấy năm rồi?', '一年了。|Một năm rồi.'), ('我可以玩十分钟吗？', '可以。')]
XEP = ['我 来 北京 一年 了。|Mình đến Bắc Kinh được một năm rồi.', '我 可以 玩 十分钟 吗？|Mình chơi mười phút được không?', '我 会 用 汉语 打电话。|Mình biết gọi điện thoại bằng tiếng Trung.', '我 比 以前 高 了。|Mình cao hơn trước rồi.', '姐姐 喜欢 学习 汉语。|Chị thích học tiếng Trung.', '现在 三点 零五 了。|Bây giờ 3 giờ 05 rồi.']
NOUN = ['wan', 'fenzhong', 'xiaoshi', 'xuexi', 'dadianhua', 'yundong', 'xiawu', 'lai', 'huahuar', 'yiyuan', 'xiongmao', 'hanyu', 'kanshu', 'dianshi']
TV = ['ling', 'wan', 'fenzhong', 'lai', 'nian', 'xuexi', 'hanyu', 'yong', 'dadianhua', 'yiqian', 'yiyuan', 'zenmele', 'shuiguo', 'tongxue']
GAMES = ['bong', 'the', 'cau', 'khac']; DAI = ['hop', 'lohinh', 'dapnhanh']; MAT = ['shu', 'qianbi', 'dianshi', 'xiangjiao']
KHAC = [(['fenzhong', 'xiaoshi', 'nian', 'yiyuan'], 3), (['xuexi', 'dadianhua', 'yundong', 'xigua'], 3), (['xiawu', 'ya', 'zaoshang', 'wanshang'], 1), (['yiyuan', 'xuexiao', 'beijing', 'yong'], 3), (['tou', 'jiao3', 'lai', 'shou'], 2)]
VIET = '来年学'
NGHE = [('几点了？/两点零八了。|Mấy giờ rồi?/2 giờ 08 rồi.', ['~2:08', '~8:02', '~2:40']), ('姐姐在做什么呢？/她在打电话。|Chị đang làm gì thế?/Chị đang gọi điện thoại.', ['goi', 'hoc', '9-vetranh']), ('你昨天下午做什么了？/我和爸爸运动了。|Chiều qua bạn làm gì?/Mình và bố tập thể thao.', ['thethao', '3-tv', 'hoc']), ('我可以用你的铅笔吗？/可以。|Mình dùng bút chì của bạn được không?/Được.', ['3-but', '3-sach', '3-cap'])]
THEO = [('~3:05', '妈妈，几点了？'), ('~3:05', '三点零五了。'), ('choi', '我可以去那儿玩十分钟吗？'), ('bk2', '我和爸爸妈妈来北京一年了。'), ('goi', '我喜欢学习汉语，现在会用汉语打电话了。'), ('caolen', '我的个子高了，头发长了，')]
KHAU = [('~10:07', '几点了？', '十点零七了。|10 giờ 07 rồi.', '点'), ('hoc', '你学习汉语几年了？|Bạn học tiếng Trung mấy năm rồi?', '我学习汉语一年了。', '年'), ('namnay', '你今年几岁了？|Năm nay bạn mấy tuổi rồi?', '我今年八岁了。|Năm nay mình 8 tuổi rồi.', '岁'), ('goi', '你会用汉语打电话吗？', '会。|Mình biết.', '会'), ('thethao', '星期天你做什么？|Chủ nhật bạn làm gì?', '我和爸爸运动。|Mình tập thể thao với bố.', '运动|看|玩|学习|去|画')]
KHAU[3] = ('goi', '你会用汉语打电话吗？|Bạn biết gọi điện bằng tiếng Trung không?', '会。|Mình biết.', '会')
TEST = {'chon': [('现在几点了？', ['两点零七', '再见', '星期一']), ('我可以玩十分钟吗？', ['可以', '几个椅子', '不客气']), ('你在做什么呢？', ['打电话', '八分钟', '来北京']), ('你弟弟在哪个房间？', ['他在六零七', '他在房间里', '他今年八岁了'])],
 'tranh': (['dA', 'dB', 'dC', 'dD'], [('现在几点了？/九点。|Bây giờ mấy giờ rồi?/9 giờ.', 0), ('我的头发长吗？/很长。|Tóc mình dài không?/Rất dài.', 3), ('你会用汉语打电话吗？/会。', 1), ('谁的个子高？/姐姐的个子比弟弟高。|Ai cao hơn?/Chị cao hơn em trai.', 2)])}
THEMNGHE = [('你可以玩二十分钟。|Con được chơi hai mươi phút.', ['p20', 'p10', 'p5']), ('下午你去哪儿？/我去医院看爷爷。|Buổi chiều bạn đi đâu?/Mình đến bệnh viện thăm ông.', ['10-benhvien', 'xuexiao', 'shangdian']), ('你在学习吗？/没有，我在玩儿。|Bạn đang học à?/Không, mình đang chơi.', ['choi', 'hoc', 'goi'])]
HOP = [('Nhìn đồng hồ, trả lời', '~3:05', '几点了？', '三点零五了。', ''), ('Kể thật', 'hoc', '你学习汉语几年了？', '我学习汉语一年了。', ''), ('Nói tiếng Trung', '', 'Mình cao hơn trước rồi.', '我比以前高了。', ''), ('Ôn Bài 10', '10-dauran', '你怎么了？', '我牙疼。', '')]
BTVN = 'làm Bài tập YCT 2 – Bài 11 và Bài test 11, kể một ngày Chủ nhật của con, quay video nộp lên Google Classroom.'
