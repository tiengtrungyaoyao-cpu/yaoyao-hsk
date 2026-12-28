TEN = '我六岁。'; VI = 'Mình 6 tuổi.'; BIA = 'bk1'
TU = '''shiyi 十一 shíyī 11 #11
shier 十二 shí'èr 12 #12
shiwu 十五 shíwǔ 15 #15
ershi 二十 èrshí 20 #20
sanshi 三十 sānshí 30 #30
wushi 五十 wǔshí 50 #50
yibai 一百 yìbǎi 100 #100
didi 弟弟 dìdi em_trai emtrai
yeye 爷爷 yéye ông_nội ong
nainai 奶奶 nǎinai bà_nội ba'''
THEM = '玛丽=Mǎlì;大卫=Dàwèi;秘密=mìmì;您=nín;一岁=yí suì;我的哥哥=wǒ de gēge;七号=qī hào;哪个=nǎge;的=de;我家的相册=wǒ jiā de xiàngcè;不是=bú shì;真=zhēn'
IMG = {'emtrai': 'baby', 'ong': 'old-man', 'ba': 'old-woman', 'tuoi': 'birthday-cake', 'maytuoi': 'birthday-cake@38,54,72 ; red-question-mark@84,28,36', 'cung': 'boy@32,50,56 ; plus@62,30,20 ; girl@72,56,50', 'be6': 'girl@38,56,68 ; t:6@80,40,54', 'be7': 'boy@38,56,68 ; t:7@80,40,54', 'be8': 'girl@38,56,68 ; t:8@80,40,54', 'be10': 'boy@38,56,68 ; t:10@80,40,44', 'biMat': 'shushing-face', 'co35': 'woman-teacher@38,56,68 ; t:30@80,36,38',
 'bk1': ('21', 742, 134, 1240, 396), 'bk2': ('21', 740, 438, 1240, 712), 'tr1': ('21', 2114, 218, 2300, 408), 'tr2': ('21', 2320, 218, 2504, 406), 'tr3': ('21', 2114, 516, 2302, 704), 'tr4': ('21', 2324, 516, 2508, 706),
 't1': ('25', 162, 184, 272, 250), 't2': ('25', 160, 274, 282, 348), 't3': ('25', 160, 358, 282, 440), 'r4': ('25', 116, 530, 218, 604), 'r5': ('25', 350, 532, 460, 604), 'r6': ('25', 112, 668, 222, 744), 'r7': ('25', 348, 670, 458, 744)}
MUCTIEU = [('maytuoi', 'Hỏi tuổi: 几岁, 多大'), ('be6', 'Nói mình mấy tuổi'), ('cung', 'Nói “cũng”: 也')]
ANH_CU = {'sui': 'tuoi', 'duoda': 'maytuoi', 'ye': 'cung'}
ON = [('4-n4', '你家有几口人？', '我家有四口人。'), ('4-bk2', '你有姐姐吗？', '没有。我有一个妹妹。')]
KHOI = ['shiyi', 'shier', 'shiwu', 'ershi', 'sanshi', 'yibai']
BANG = '''2 2.98 5.41 月月，你几岁？|Nguyệt Nguyệt, cháu mấy tuổi?
2 6.29 8.44 我六岁。|Cháu 6 tuổi.
2 11.65 13.02 你哥哥多大？|Anh trai cháu bao nhiêu tuổi?
2 13.88 16.35 他也六岁。|Anh ấy cũng 6 tuổi.
4 7.36 12.09 弟弟一岁，妹妹也一岁。|Em trai 1 tuổi, em gái cũng 1 tuổi.
4 13.64 15.29 我七岁。|Mình 7 tuổi.
4 17.30 24.24 爸爸三十五岁，妈妈也三十五岁。|Bố 35 tuổi, mẹ cũng 35 tuổi.
4 26.62 32.69 爷爷六十岁，奶奶也六十岁。|Ông 60 tuổi, bà cũng 60 tuổi.
5 10.51 11.10 五|năm
5 16.79 18.10 我的哥哥|anh trai của mình
5 24.53 29.95 月月，你几岁？/我六岁。|Nguyệt Nguyệt, bạn mấy tuổi?/Mình 6 tuổi.'''
BAI = [
 ('mr', '十一 到 一百||Đếm số lớn hơn 10', ['shiyi', 'shier', 'shiwu', 'ershi', 'sanshi', 'wushi', 'yibai']),
 ('tu', 'sui', '你几岁？|Bạn mấy tuổi?', '妹妹三岁。|Em gái 3 tuổi.|meimei'),
 ('thay', '你几岁？||Bấm tranh rồi trả lời', '你几岁？', '我{}岁。|Mình {} tuổi.', [('be6', '六', '6'), ('be7', '七', '7'), ('be8', '八', '8'), ('be10', '十', '10')]),
 ('bk', 1, 'bk1', ['月月，你几岁？', '我六岁。'], '月月几岁？|Nguyệt Nguyệt mấy tuổi?', ['#6', '#9', '#5']),
 ('tu', 'duoda', '你哥哥多大？|Anh trai bạn bao nhiêu tuổi?', '老师，您多大？|Cô ơi, cô bao nhiêu tuổi ạ?|laoshi'),
 ('mr', '爷爷 奶奶 弟弟||Mở rộng: người trong nhà', ['yeye', 'nainai', 'didi']),
 ('tu', 'ye', '我是越南人，她也是越南人。|Mình là người Việt Nam, bạn ấy cũng là người Việt Nam.|3-coviet', '我八岁，他也八岁。|Mình 8 tuổi, bạn ấy cũng 8 tuổi.|#8'),
 ('thay', '他也……岁||Nói thêm “cũng”', '他多大？|Bạn ấy bao nhiêu tuổi?', '他也{}岁。|Bạn ấy cũng {} tuổi.', [('#6', '六', '6'), ('#9', '九', '9'), ('#12', '十二', '12')]),
 ('bk', 2, 'bk2', ['你哥哥多大？', '他也六岁。'], '她哥哥多大？|Anh trai bạn ấy bao nhiêu tuổi?', ['#6', '#10', '#8']),
 ('truyen', '我家的相册|wǒ jiā de xiàngcè|Truyện nhỏ: Quyển ảnh nhà mình', [('tr1', '弟弟一岁，妹妹也一岁。'), ('tr2', '我七岁。'), ('tr3', '爸爸三十五岁，妈妈也三十五岁。'), ('tr4', '爷爷六十岁，奶奶也六十岁。')]),
 ('ve', '你几岁？|Nǐ jǐ suì?|Hát đối đáp', (3, 2.39, 108.41), [('laoshi', '玛丽，玛丽，你几岁？|Mary, Mary, con mấy tuổi?'), ('be8', '八岁，八岁，我八岁。|Tám tuổi, tám tuổi, con tám tuổi.'), ('laoshi', '老师，老师，您多大？|Cô ơi, cô ơi, cô bao nhiêu tuổi?'), ('biMat', '秘密，秘密，是秘密。|Bí mật, bí mật, là bí mật.')])]
ONTU = ['sui', 'duoda', 'ye', 'shiyi', 'ershi', 'yibai', 'didi', 'yeye', 'nainai']
NOI = [('你几岁？', '我七岁。|Mình 7 tuổi.'), ('你哥哥多大？|Anh trai bạn bao nhiêu tuổi?', '他十二岁。|Anh ấy 12 tuổi.'), ('你家有几口人？', '四口人。')]
XEP = ['你 哥哥 多大？|Anh trai bạn bao nhiêu tuổi?', '我 妹妹 也 六岁。|Em gái mình cũng 6 tuổi.', '他 是 我 弟弟。|Đây là em trai mình.', '爸爸 三十五 岁。|Bố 35 tuổi.', '你 几 岁？|Bạn mấy tuổi?', '奶奶 也 六十 岁。|Bà cũng 60 tuổi.']
NOUN = ['shiyi', 'shier', 'shiwu', 'ershi', 'sanshi', 'wushi', 'yibai', 'didi', 'yeye', 'nainai', 'baba', 'mama', 'gege', 'jiejie', 'meimei', 'jia']
TV = ['sui', 'duoda', 'ye', 'shiyi', 'shier', 'ershi', 'yibai', 'didi', 'yeye', 'nainai', 'jia', 'gege', 'you', 'ji']
GAMES = ['nghe', 'bong', 'nha', 'khac']; DAI = ['hop', 'dapnhanh', 'matthan']; MAT = ['yeye', 'nainai', 'didi', 'baba', 'mama', 'gege']
NHA = ([['家人', 'jiārén', 'Người trong nhà'], ['数字', 'shùzì', 'Con số'], ['国家', 'guójiā', 'Đất nước'], ['高兴吗？', 'gāoxìng ma?', 'Vui hay không?']], [['yeye', 'nainai', 'didi', 'mama'], ['shiyi', 'ershi', 'yibai'], ['zhongguo', 'yuenan'], ['gaoxing', 'bugaoxing']])
KHAC = [(['shiyi', 'ershi', 'nainai', 'yibai'], 2), (['yeye', 'nainai', 'didi', 'zhongguo'], 3), (['baba', 'sanshi', 'mama', 'gege'], 1), (['sui', 'laoshi', 'didi', 'ta'], 0)]
VIET = '六七八九十'
NGHE = [('你几岁？/我八岁。|Bạn mấy tuổi?/Mình 8 tuổi.', ['be8', 'be6', 'be10']), ('你爷爷多大？/他六十岁。|Ông bạn bao nhiêu tuổi?/Ông 60 tuổi.', ['#60', '#16', '#50']), ('他是谁？/他是我弟弟，他一岁。|Đây là ai?/Là em trai mình, em 1 tuổi.', ['emtrai', 'ong', 'gege']), ('十五|mười lăm', ['#15', '#50', '#5'])]
THEO = [('bk1', '月月，你几岁？'), ('be6', '我六岁。'), ('gege', '你哥哥多大？'), ('#6', '他也六岁。'), ('tr1', '弟弟一岁，妹妹也一岁。'), ('tr4', '爷爷六十岁，奶奶也六十岁。')]
KHAU = [('be8', '你几岁？', '我八岁。|Mình 8 tuổi.', '岁'), ('gege', '你爸爸多大？|Bố con bao nhiêu tuổi?', '我爸爸三十五岁。|Bố mình 35 tuổi.', '岁'), ('4-n4', '你家有几口人？', '我家有四口人。', '口|人'), ('3-nuoc', '你是哪国人？', '我是越南人。', '越南|人')]
TEST = {'tf': [('五', 't1', 0), ('我的哥哥', 't2', 1), ('月月，你几岁？/我六岁。', 't3', 0)],
 'dien': (['九', '是', '哪', '有'], [('你家（　）几口人？/四口人。|Nhà bạn có mấy người?/Bốn người.', 3, 'r4'), ('你是（　）国人？/我是中国人。|Bạn là người nước nào?/Mình là người Trung Quốc.', 2, 'r5'), ('哪个（　）你哥哥？/七号。|Ai là anh trai bạn?/Số 7.', 1, 'r6'), ('你八岁吗？/不，我（　）岁。|Bạn 8 tuổi à?/Không, mình 9 tuổi.', 0, 'r7')])}
THEMNGHE = [('二十|hai mươi', ['#20', '#12', '#2']), ('我妹妹六岁。|Em gái mình 6 tuổi.', ['be6', 'be7', 'be10']), ('她是谁？/她是我奶奶。|Bà ấy là ai?/Là bà nội mình.', ['ba', 'ong', 'mama']), ('一百|một trăm', ['#100', '#10', '#11'])]
HOP = [('Trả lời thật', 'maytuoi', '你几岁？', '我八岁。', ''), ('Đọc số', '#35', 'Số này đọc thế nào?', '三十五', ''), ('Nói tiếng Trung', 'cung', 'Bạn ấy cũng 8 tuổi.', '他也八岁。', ''), ('Ôn Bài 4', '4-n3', '他家有几口人？', '他家有三口人。', '')]
BTVN = 'làm Bài tập YCT 1 – Bài 5, hỏi tuổi 3 người trong nhà rồi kể lại, quay video nộp lên Google Classroom.'
