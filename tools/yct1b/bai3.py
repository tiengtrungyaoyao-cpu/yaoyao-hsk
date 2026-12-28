TEN = '他是谁？'; VI = 'Bạn ấy là ai?'; BIA = 'bk1'
TU = '''zhongguo 中国 Zhōngguó Trung_Quốc cotrung
yuenan 越南 Yuènán Việt_Nam coviet
meiguo 美国 Měiguó Mỹ comy
riben 日本 Rìběn Nhật_Bản conhat
yingguo 英国 Yīngguó Anh coanh'''
THEM = '成龙=Chéng Lóng;章子怡=Zhāng Zǐyí;姚明=Yáo Míng;迈克尔=Màikè\'ěr;杰克逊=Jiékèxùn;艾玛=Àimǎ;他呢=tā ne;他们=tāmen;都=dōu;真漂亮=zhēn piàoliang;妈妈=māma;找=zhǎo;呀=ya;找到=zhǎodào;朋友=péngyou;一个=yí ge;的=de;外国人=wàiguó rén;茄子=qiézi;越南人=Yuènán rén;美国人=Měiguó rén;日本人=Rìběn rén;英国人=Yīngguó rén;很好=hěn hǎo;呢=ne'
CO = 'content/hsk-1/media/3/co-'
IMG = {'cotrung': ('tep', CO + 'zhongguo.webp'), 'coviet': ('tep', CO + 'yuenan.webp'), 'comy': ('tep', CO + 'meiguo.webp'), 'conhat': ('tep', CO + 'riben.webp'), 'coanh': ('tep', CO + 'yingguo.webp'),
 'cautrai': 'boy', 'dung': 'check-mark-button', 'ai': 'bust-in-silhouette@44,54,84 ; red-question-mark@84,22,34', 'nao': 'index-pointing-up@36,56,64 ; red-question-mark@80,40,44', 'nuoc': 'globe-showing-asia-australia', 'nguoi': 'person-standing', 'nguoitrung': 'girl@38,56,70 ; red-paper-lantern@82,34,44', 'cogai': 'girl', 'cogiao': 'woman-teacher',
 'bk1': ('09', 2050, 120, 2526, 410), 'bk2': ('09', 2016, 434, 2530, 728), 'tr1': ('13', 700, 146, 1000, 328), 'tr2': ('13', 1002, 132, 1268, 344), 'tr3': ('13', 730, 344, 976, 540), 'tr4': ('13', 960, 346, 1250, 516), 'tr5': ('13', 734, 546, 1030, 716),
 't1a': ('13', 1442, 172, 1546, 244), 't1b': ('13', 1580, 172, 1684, 242), 't1c': ('13', 1718, 172, 1820, 242), 't2a': ('13', 1472, 266, 1528, 338), 't2b': ('13', 1594, 264, 1674, 338), 't2c': ('13', 1734, 264, 1810, 338), 't3a': ('13', 1446, 358, 1546, 426), 't3b': ('13', 1606, 356, 1664, 430), 't3c': ('13', 1730, 356, 1810, 430),
 'r4': ('13', 1468, 534, 1524, 596), 'r5': ('13', 1460, 614, 1534, 696), 'r6': ('13', 1466, 704, 1524, 786), 'vui': 'grinning-face-with-smiling-eyes', 'banbe': 'boy@32,50,58 ; girl@68,50,58 ; two-hearts@50,16,26', 'buon': 'crying-face'}
MUCTIEU = [('ai', 'Hỏi: bạn ấy là ai?'), ('nuoc', 'Hỏi: bạn là người nước nào?'), ('coviet', 'Gọi tên 5 đất nước')]
ANH_CU = {'ta': 'cautrai', 'shi4': 'dung', 'shei': 'ai', 'na3': 'nao', 'guo': 'nuoc', 'ren': 'nguoi', 'zhongguoren': 'nguoitrung'}
ON = [('2-ten', '你叫什么？', '我叫月月。'), ('2-bk2', '你认识她吗？', '不认识。')]
KHOI = ['zhongguo', 'yuenan', 'meiguo', 'riben', 'yingguo']
BANG = '''2 2.84 4.26 他是谁？|Chú ấy là ai?
2 4.36 6.41 他是成龙。|Chú ấy là Thành Long.
2 9.06 11.67 成龙是哪国人？|Thành Long là người nước nào?
2 12.95 14.35 中国人。|Người Trung Quốc.
4 7.04 13.35 妈妈，她是谁？/她是章子怡。|Mẹ ơi, cô ấy là ai?/Cô ấy là Chương Tử Di.
4 15.18 24.85 他呢？/他是姚明。他们都是中国人。|Thế còn chú ấy?/Chú ấy là Diêu Minh. Họ đều là người Trung Quốc.
4 26.84 32.49 我认识他，他是迈克尔·杰克逊。|Con biết chú ấy, chú ấy là Michael Jackson.
4 34.30 37.88 她是谁？真漂亮！|Cô ấy là ai? Xinh quá!
4 40.49 46.35 你好，我是艾玛。/你好！你好！|Chào cháu, cô là Emma./Cháu chào cô! Chào cô!
5 6.92 7.53 人|người
5 12.78 14.17 中国人|người Trung Quốc
5 20.61 22.23 他很高兴。|Bạn ấy rất vui.'''
BAI = [
 ('tu', 'ta', '他叫明明。|Bạn ấy tên là Minh Minh.', '我认识他。|Mình quen bạn ấy.'),
 ('tu', 'shi4', '他是明明。|Bạn ấy là Minh Minh.|cautrai', '她是老师。|Cô ấy là giáo viên.|cogiao'),
 ('tu', 'shei', '她是谁？|Bạn ấy là ai?', '谁是老师？|Ai là cô giáo?|cogiao'),
 ('thay', '他是谁？||Bấm tranh rồi trả lời', '她是谁？', '{}。|{}.', [('cautrai', '他是明明', 'Bạn ấy là Minh Minh'), ('cogai', '她是月月', 'Bạn ấy là Nguyệt Nguyệt'), ('cogiao', '她是老师', 'Cô ấy là cô giáo')]),
 ('tu', 'na3', '哪国？|Nước nào?'),
 ('tu', 'guo', '中国|Trung Quốc|cotrung', '越南|Việt Nam|coviet'),
 ('mr', '国家|guójiā|Mở rộng: tên các nước', ['zhongguo', 'yuenan', 'meiguo', 'riben', 'yingguo']),
 ('tu', 'ren', '我是越南人。|Mình là người Việt Nam.|coviet', '他是美国人。|Chú ấy là người Mỹ.|comy'),
 ('tu', 'zhongguoren', '她是中国人。|Bạn ấy là người Trung Quốc.', '你是中国人吗？|Bạn là người Trung Quốc à?'),
 ('thay', '你是哪国人？||Bấm cờ rồi trả lời', '你是哪国人？|Bạn là người nước nào?', '我是{}人。|Mình là người {}.', [('yuenan', '越南', 'Việt Nam'), ('zhongguo', '中国', 'Trung Quốc'), ('meiguo', '美国', 'Mỹ'), ('riben', '日本', 'Nhật Bản'), ('yingguo', '英国', 'Anh')]),
 ('bk', 1, 'bk1', ['他是谁？', '他是成龙。'], '他叫什么？|Chú ấy tên là gì?', ['bk1', 'cogai', 'cautrai']),
 ('bk', 2, 'bk2', ['成龙是哪国人？', '中国人。'], '成龙是哪国人？', ['cotrung', 'coviet', 'comy']),
 ('truyen', '她是谁？|Tā shì shéi?|Truyện nhỏ: Cô ấy là ai? (1)', [('tr1', '妈妈，她是谁？/她是章子怡。'), ('tr2', '他呢？/他是姚明。他们都是中国人。'), ('tr3', '我认识他，他是迈克尔·杰克逊。')]),
 ('truyen', '她是谁？|Tā shì shéi?|Truyện nhỏ: Cô ấy là ai? (2)', [('tr4', '她是谁？真漂亮！'), ('tr5', '你好，我是艾玛。/你好！你好！')]),
 ('ve', '找朋友|zhǎo péngyou|Hát và tìm bạn', (3, 2.07, 56.37), [('cogai', '找呀找呀找朋友，|Tìm nào tìm nào tìm bạn bè,'), ('banbe', '找到一个好朋友。|tìm được một người bạn tốt.'), ('cotrung', '成龙，中国人，你是我的好朋友。|Thành Long, người Trung Quốc, bạn là bạn tốt của mình.'), ('zaijian', '再见！|Tạm biệt!')])]
NOI = [('他是谁？|Bạn ấy là ai?', '他是明明。'), ('你是哪国人？', '我是越南人。'), ('你叫什么？', '我叫月月。')]
XEP = ['他 是 谁？|Bạn ấy là ai?', '你 是 哪 国 人？|Bạn là người nước nào?', '我 是 越南 人。|Mình là người Việt Nam.', '她 是 我 老师。|Cô ấy là cô giáo của mình.', '成龙 是 中国 人。|Thành Long là người Trung Quốc.', '我 认识 他。|Mình quen bạn ấy.']
NOUN = ['zhongguo', 'yuenan', 'meiguo', 'riben', 'yingguo', 'ta', 'ta1', 'laoshi', 'gaoxing', 'bugaoxing', 'zaijian', 'renshi', 'shi', 'liu']
TV = ['ta', 'shi4', 'shei', 'na3', 'guo', 'ren', 'zhongguoren', 'zhongguo', 'yuenan', 'renshi', 'gaoxing', 'shenme', 'jiao', 'laoshi']
GAMES = ['nghe', 'bong', 'nha', 'cau']; DAI = ['hop', 'lohinh', 'matthan']; MAT = ['zhongguo', 'yuenan', 'meiguo', 'riben', 'yingguo']
NHA = ([['国家', 'guójiā', 'Đất nước'], ['人', 'rén', 'Người'], ['数字', 'shùzì', 'Con số'], ['高兴吗？', 'gāoxìng ma?', 'Vui hay không?']], [['zhongguo', 'yuenan', 'meiguo', 'riben'], ['ta', 'ta1', 'laoshi'], ['wu', 'ba'], ['gaoxing', 'bugaoxing']])
KHAC = [(['zhongguo', 'yuenan', 'laoshi', 'meiguo'], 2), (['ta', 'ta1', 'wo', 'ba'], 3), (['shei', 'shenme', 'na3', 'zaijian'], 3), (['riben', 'si', 'yingguo', 'yuenan'], 1)]
VIET = '他是人'
NGHE = [('你是哪国人？/我是越南人。|Bạn là người nước nào?/Mình là người Việt Nam.', ['coviet', 'cotrung', 'comy']), ('她是谁？/她是我老师。|Cô ấy là ai?/Là cô giáo của mình.', ['cogiao', 'cogai', 'cautrai']), ('他是中国人吗？/不是，他是日本人。|Bạn ấy là người Trung Quốc à?/Không, là người Nhật Bản.', ['conhat', 'cotrung', 'coanh']), ('你高兴吗？/我很高兴！', ['vui', 'buon', 'ai'])]
THEM += ';不是=bú shì'
THEO = [('bk1', '他是谁？'), ('bk1', '他是成龙。'), ('nuoc', '成龙是哪国人？'), ('cotrung', '中国人。'), ('coviet', '我是越南人。'), ('cogiao', '她是老师。')]
KHAU = [('nuoc', '你是哪国人？', '我是越南人。', '越南|人'), ('cogiao', '她是谁？', '她是老师。', '老师'), ('cotrung', '成龙是哪国人？', '中国人。', '中国'), ('2-ten', '你叫什么？', '我叫月月。', '我|叫')]
TEST = {'nghe': [('人', ['t1a', 't1b', 't1c'], 0), ('中国人', ['t2a', 't2b', 't2c'], 1), ('他很高兴。', ['t3a', 't3b', 't3c'], 2)], 'rtf': [('二|hai', 'r4', 1), ('他|bạn ấy (nam)', 'r5', 0), ('中国', 'r6', 1)],
 'dap': (['我是越南人。', '他是明明。', '不认识。'], [('他是谁？|Bạn ấy là ai?', 1), ('你是哪国人？', 0), ('你认识她吗？', 2)])}
THEMNGHE = [('他是美国人。', ['comy', 'coanh', 'coviet']), ('她是老师。', ['cogiao', 'cautrai', 'cogai']), ('你是英国人吗？/是，我是英国人。|Bạn là người Anh à?/Đúng, mình là người Anh.', ['coanh', 'conhat', 'comy'])]
HOP = [('Nhìn cờ, trả lời', 'conhat', '他是哪国人？', '他是日本人。', ''), ('Hỏi bạn một câu', '', 'Dùng từ 谁', '他是谁？', ''), ('Nói tiếng Trung', 'coviet', 'Mình là người Việt Nam.', '我是越南人。', ''), ('Ôn Bài 2', '2-vui', 'Rất vui được quen bạn!', '认识你很高兴！', '')]
BTVN = 'làm Bài tập YCT 1 – Bài 3, giới thiệu tên và quốc tịch của con, quay video nộp lên Google Classroom.'
