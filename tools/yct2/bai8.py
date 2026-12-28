TEN = '马丁比我大三岁。'; VI = 'Martin lớn hơn mình ba tuổi.'; BIA = 'bk1'
TU = '''didi 弟弟 dìdi em_trai emtrai
pengyou 朋友 péngyou bạn_bè ban
tongxue 同学 tóngxué bạn_cùng_lớp cunglop
xuesheng 学生 xuésheng học_sinh hocsinh
xiaoxuesheng 小学生 xiǎoxuéshēng học_sinh_tiểu_học tieuhoc
zhongxuesheng 中学生 zhōngxuéshēng học_sinh_trung_học trunghoc
daxuesheng 大学生 dàxuéshēng sinh_viên sinhvien
yeye 爷爷 yéye ông_nội ong
nainai 奶奶 nǎinai bà_nội ba'''
THEM = '马丁=Mǎdīng;苏珊=Sūshān;大黄=Dàhuáng;哈哈=hāha;得=de;可是=kěshì;能=néng;事=shì;比高矮=bǐ gāo ǎi;小学生=xiǎoxuéshēng;四个学生=sì ge xuésheng;两岁=liǎng suì;三岁=sān suì;好朋友=hǎo péngyou;那个人=nàge rén'
IMG = {'emtrai': ('38', 1382, 408, 1612, 566), 'emgai': ('38', 1668, 406, 1896, 562), 'ban': 'boy@32,50,58 ; girl@68,50,58 ; two-hearts@50,16,26', 'cunglop': ('38', 2210, 526, 2430, 724), 'hocsinh': 'student', 'tieuhoc': 'child@44,46,74 ; backpack@76,66,44', 'trunghoc': 'boy@44,46,74 ; books@78,68,42', 'sinhvien': 'graduation-cap', 'ong': 'old-man', 'ba': 'old-woman',
 'hon3': 'boy@32,42,60 ; girl@76,60,42', 'caohon': 'giraffe@34,46,84 ; dog@80,74,32', 'lunhon': 'ram@24,66,38 ; camel@66,48,68', 'xeptuoi': 'birthday-cake',
 'bk1': ('38', 1998, 104, 2536, 378), 'bk2': ('38', 1986, 402, 2508, 728), 'tr1': ('42', 702, 160, 952, 454), 'tr2': ('42', 968, 160, 1218, 448), 'tr3': ('42', 702, 474, 952, 776), 'tr4': ('42', 936, 486, 1224, 764),
 'tA': ('42', 1472, 188, 1562, 242), 'tB': ('42', 1588, 164, 1670, 246), 'tC': ('42', 1714, 178, 1792, 240), 'tD': ('42', 1830, 186, 1902, 240),
 'dA': ('42', 1452, 492, 1538, 556), 'dB': ('42', 1588, 496, 1670, 556), 'dC': ('42', 1722, 490, 1774, 556), 'dD': ('42', 1820, 490, 1882, 556)}
ANH_CU = {'ye': 'cunglop'}
MUCTIEU = [('ban', 'Giới thiệu bạn bè, bạn cùng lớp'), ('hon3', 'So tuổi: lớn hơn mấy tuổi'), ('caohon', 'So chiều cao: cao hơn nhiều')]
ON = [('7-mua', '今天天气怎么样？', '今天下雨。'), ('7-hon', '大象大不大？|Voi có to không?', '很大，大象比小狗大。|Rất to, voi to hơn chó con.')]
KHOI = ['baba', 'mama', 'gege', 'jiejie', 'didi', 'meimei']
BANG = '''2 3.57 7.59 哥哥比姐姐高，姐姐比我高，|Anh cao hơn chị, chị cao hơn mình,
2 8.26 10.51 我比弟弟、妹妹高。|mình cao hơn em trai, em gái.
2 11.30 14.11 我们比大黄高很多。|Chúng mình cao hơn Đại Hoàng nhiều.
2 16.58 23.62 这是苏珊，这是马丁，他们是我的好朋友。|Đây là Susan, đây là Martin, các bạn ấy là bạn tốt của mình.
2 25.46 31.53 苏珊和马丁是同学，也是小学生。|Susan và Martin là bạn cùng lớp, cũng là học sinh tiểu học.
2 33.03 35.45 马丁比我大三岁，|Martin lớn hơn mình ba tuổi,
2 36.74 39.19 苏珊比我大两岁。|Susan lớn hơn mình hai tuổi.
3 5.69 7.76 我比你高，哈哈。|Mình cao hơn bạn, ha ha.
3 8.99 11.78 我比你高得多，哈哈。|Mình cao hơn bạn nhiều, ha ha.
3 13.29 15.18 我比你矮。|Mình thấp hơn bạn.
3 16.71 22.30 我比你矮，可是我也能做很多事。|Mình thấp hơn bạn, nhưng mình cũng làm được nhiều việc.
4 7.96 9.58 你弟弟几岁？|Em trai bạn mấy tuổi?
4 13.44 15.34 这儿有四个学生。|Ở đây có bốn học sinh.
4 18.08 20.61 我们两个人是好朋友。|Hai chúng mình là bạn tốt.
4 24.30 26.71 我的个子比你高。|Mình cao hơn bạn.'''
BAI = [
 ('tu', 'didi', '这是我弟弟，他三岁。|Đây là em trai mình, em 3 tuổi.', '弟弟比我小。|Em trai nhỏ hơn mình.'),
 ('mr', '家人||Mở rộng: người trong nhà', ['yeye', 'nainai', 'baba', 'mama', 'didi', 'meimei']),
 ('tu', 'pengyou', '他是我的朋友。|Bạn ấy là bạn mình.', '我有三个好朋友。|Mình có ba người bạn tốt.'),
 ('tu', 'tongxue', '她是我同学。|Bạn ấy là bạn cùng lớp của mình.', '我的同学会说汉语。|Bạn cùng lớp của mình biết nói tiếng Trung.'),
 ('tu', 'xuesheng', '我是学生。|Mình là học sinh.', '那儿有很多学生。|Ở kia có rất nhiều học sinh.'),
 ('mr', '小学生 中学生 大学生||Mở rộng: học sinh các cấp', ['xiaoxuesheng', 'zhongxuesheng', 'daxuesheng']),
 ('tu', 'ye', '我是学生，她也是学生。|Mình là học sinh, bạn ấy cũng là học sinh.|cunglop', '我也喜欢吃苹果。|Mình cũng thích ăn táo.|pingguo'),
 ('thay', '他也是……||Nói thêm “cũng”', '哥哥是学生，弟弟呢？|Anh là học sinh, còn em trai?', '弟弟也是{}。|Em trai cũng là {}.', [('xuesheng', '学生', 'học sinh'), ('xiaoxuesheng', '小学生', 'học sinh tiểu học')]),
 ('thay', 'A 比 B 大三岁||Hơn mấy tuổi?', '你姐姐多大？|Chị bạn bao nhiêu tuổi?', '姐姐比我大{}。|Chị lớn hơn mình {}.', [('#1', '一岁', '1 tuổi'), ('#2', '两岁', '2 tuổi'), ('#3', '三岁', '3 tuổi'), ('#5', '五岁', '5 tuổi')]),
 ('thay', 'A 比 B 高很多||Hơn nhiều', '谁高？|Ai cao hơn?', '{}。|{}.', [('hon3', '哥哥比妹妹高很多', 'Anh cao hơn em gái nhiều'), ('caohon', '长颈鹿比小狗高很多', 'Hươu cao cổ cao hơn chó con nhiều'), ('7-caolun', '爸爸比我高很多', 'Bố cao hơn mình nhiều')]),
 ('bk', 1, 'bk1', ['哥哥比姐姐高，姐姐比我高，', '我比弟弟、妹妹高。', '我们比大黄高很多。'], '大黄是谁？|Đại Hoàng là ai?', ['gou', 'mao', 'gege'], '他比谁高？|Bạn ấy cao hơn ai?', ['didi', 'gege', 'jiejie']),
 ('bk', 2, 'bk2', ['这是苏珊，这是马丁，他们是我的好朋友。', '苏珊和马丁是同学，也是小学生。', '马丁比我大三岁，', '苏珊比我大两岁。'], '马丁比我大几岁？|Martin lớn hơn mình mấy tuổi?', ['#3', '#2', '#5']),
 ('truyen', '比高矮|bǐ gāo ǎi|Truyện nhỏ: So cao thấp', [('tr1', '我比你高，哈哈。'), ('tr2', '我比你高得多，哈哈。'), ('tr3', '我比你矮。'), ('tr4', '我比你矮，可是我也能做很多事。')])]
THEM += ';长颈鹿=chángjǐnglù;大象=dàxiàng;妹妹高=mèimei gāo'
NOI = [('他是谁？|Bạn ấy là ai?', '他是我同学。|Bạn ấy là bạn cùng lớp của mình.'), ('你弟弟几岁？', '他三岁。|Em 3 tuổi.'), ('你和哥哥谁高？|Bạn và anh ai cao hơn?', '哥哥比我高很多。|Anh cao hơn mình nhiều.')]
XEP = ['姐姐 比 我 大 两岁。|Chị lớn hơn mình hai tuổi.', '他们 也是 小学生。|Các bạn ấy cũng là học sinh tiểu học.', '哥哥 比 弟弟 高 很多。|Anh cao hơn em trai nhiều.', '她 是 我的 好 朋友。|Bạn ấy là bạn tốt của mình.', '我 有 三个 好 朋友。|Mình có ba người bạn tốt.', '我的 同学 会 说 汉语。|Bạn cùng lớp của mình biết nói tiếng Trung.']
NOUN = ['didi', 'meimei', 'gege', 'jiejie', 'baba', 'mama', 'yeye', 'nainai', 'pengyou', 'xuesheng', 'xiaoxuesheng', 'daxuesheng', 'yisheng', 'chushi']
TV = ['didi', 'meimei', 'pengyou', 'tongxue', 'xuesheng', 'ye', 'bi', 'gao', 'airen', 'sui', 'yeye', 'nainai', 'tianqi', 'juede']
GAMES = ['nghe', 'chem', 'cau', 'khac']; DAI = ['hop', 'dapnhanh', 'lohinh']; MAT = ['mao', 'gou', 'yu', 'niao']
KHAC = [(['didi', 'meimei', 'gege', 'hua'], 3), (['xuesheng', 'laoshi', 'yisheng', 'naicha'], 3), (['gao', 'da', 'didi', 'airen'], 2), (['yeye', 'xiayu', 'nainai', 'baba'], 1), (['pengyou', 'tongxue', 'xuesheng', 'leng'], 3)]
VIET = '友同也'
NGHE = [('他是谁？/他是我爷爷。|Ông ấy là ai?/Là ông nội mình.', ['ong', 'ba', 'baba']), ('你哥哥是学生吗？/他是大学生。|Anh bạn là học sinh à?/Anh mình là sinh viên.', ['sinhvien', 'tieuhoc', '5-bacsi']), ('你姐姐比你大几岁？/大五岁。|Chị bạn lớn hơn bạn mấy tuổi?/5 tuổi.', ['#5', '#4', '#3']), ('你家有小狗吗？/没有，我家有小猫。|Nhà bạn có chó con không?/Không, nhà mình có mèo con.', ['mao', 'gou', 'yu'])]
THEO = [('bk1', '哥哥比姐姐高，姐姐比我高，'), ('caohon', '我们比大黄高很多。'), ('ban', '我们两个人是好朋友。'), ('cunglop', '苏珊和马丁是同学，也是小学生。'), ('#3', '马丁比我大三岁，'), ('#2', '苏珊比我大两岁。')]
KHAU = [('hocsinh', '你是学生吗？|Bạn là học sinh à?', '是，我是小学生。|Đúng, mình là học sinh tiểu học.', '是'), ('ban', '你有几个好朋友？|Bạn có mấy người bạn tốt?', '我有三个好朋友。', '个|朋友'), ('hon3', '你和妈妈谁高？|Con và mẹ ai cao hơn?', '妈妈比我高。|Mẹ cao hơn mình.', '高'), ('emtrai', '你有弟弟吗？|Bạn có em trai không?', '有，我有一个弟弟。|Có, mình có một em trai.', '有'), ('emtrai', '你弟弟几岁？', '他比我小两岁。|Em nhỏ hơn mình hai tuổi.', '岁')]
TEST = {'nghe': [('你弟弟几岁？', ['tA', 'tB', 'tC', 'tD'], 0), ('这儿有四个学生。', ['tA', 'tB', 'tC', 'tD'], 3), ('我们两个人是好朋友。', ['tA', 'tB', 'tC', 'tD'], 2), ('我的个子比你高。', ['tA', 'tB', 'tC', 'tD'], 1)],
 'tranh': (['dA', 'dB', 'dC', 'dD'], [('这个人是谁？/她是妈妈的一个好朋友。|Người này là ai?/Cô ấy là bạn tốt của mẹ.', 3), ('你认识她吗？/她是我同学。|Bạn quen bạn ấy không?/Bạn ấy là bạn cùng lớp của mình.', 0), ('你弟弟多大？/七岁，他比我小两岁。|Em trai bạn mấy tuổi?/7 tuổi, em nhỏ hơn mình hai tuổi.', 1), ('你们谁高？/他比我高很多。|Hai bạn ai cao hơn?/Bạn ấy cao hơn mình nhiều.', 2)])}
THEMNGHE = [('这是我奶奶，她七十岁。|Đây là bà nội mình, bà 70 tuổi.', ['ba', 'ong', 'mama']), ('你同学比你高吗？/她比我矮。|Bạn cùng lớp có cao hơn bạn không?/Bạn ấy thấp hơn mình.', ['hon3', 'caohon', 'xeptuoi']), ('你爸爸是老师吗？/不是，他是医生。|Bố bạn là thầy giáo à?/Không, bố mình là bác sĩ.', ['5-bacsi', '5-daubep', 'sinhvien'])]
THEM += ';七十=qīshí'
HOP = [('So sánh', 'caohon', '长颈鹿和小狗谁高？', '长颈鹿比小狗高很多。', ''), ('Làm động tác', '', '请两个同学比一比，谁高？', 'Hai bạn đứng cạnh nhau', 'rồi nói: …比…高'), ('Nói tiếng Trung', '', 'Chị lớn hơn mình hai tuổi.', '姐姐比我大两岁。', ''), ('Ôn Bài 7', '7-tuyet', '今天天气怎么样？', '今天下雪，很冷。', '')]
THEM += ';两个同学=liǎng ge tóngxué;比一比=bǐ yi bǐ'
BTVN = 'làm Bài tập YCT 2 – Bài 8 và Bài test 8, quay video giới thiệu một người bạn tốt (mấy tuổi, ai cao hơn) rồi nộp lên Google Classroom.'
