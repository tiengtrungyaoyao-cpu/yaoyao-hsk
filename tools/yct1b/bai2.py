TEN = '你叫什么？'; VI = 'Bạn tên là gì?'; BIA = 'bk1'
TU = '''bugaoxing 不高兴 bù_gāoxìng không_vui buon'''
THEM = '星星=Xīngxing;月月=Yuèyue;明明=Míngming;小明=Xiǎo Míng;很好=hěn hǎo;你好=nǐ hǎo;老师好=lǎoshī hǎo;贝贝=Bèibei'
IMG = {'toi': 'person-tipping-hand', 'ten': 'name-badge', 'gi': 'red-question-mark', 'quen': 'handshake', 'rat': 'star-struck', 'vui': 'grinning-face-with-smiling-eyes', 'cogai': 'girl', 'hoi': 'thinking-face@42,54,82 ; white-question-mark@84,22,34', 'khong': 'person-gesturing-no', 'buon': 'crying-face', 'cogiao': 'woman-teacher', 'nguoi': 'alien', 'be': 'boy',
 'bk1': ('05', 2034, 128, 2502, 410), 'bk2': ('05', 2034, 446, 2502, 714), 'the': ('09', 152, 516, 594, 720),
 't1': ('09', 844, 182, 964, 264), 't2': ('09', 844, 272, 966, 356), 't3': ('09', 844, 364, 966, 448), 'r4': ('09', 840, 526, 904, 608), 'r5': ('09', 842, 618, 914, 700), 'r6': ('09', 850, 710, 908, 792)}
MUCTIEU = [('ten', 'Hỏi tên và nói tên mình'), ('vui', 'Nói: rất vui được quen bạn'), ('hoi', 'Đặt câu hỏi với 吗')]
ANH_CU = {'wo': 'toi', 'jiao': 'ten', 'shenme': 'gi', 'renshi': 'quen', 'hen': 'rat', 'gaoxing': 'vui', 'ta1': 'cogai', 'ma': 'hoi', 'bu': 'khong'}
ON = [('1-bk2', '老师好！', '你好！'), ('1-bk3', '再见！', '再见！')]
KHOI = ['laoshi', 'zaijian', 'ni', 'hao', '1', '2']; KHOI = KHOI[:4]
BANG = '''2 2.69 5.84 你好！我叫星星。|Xin chào! Mình tên là Tinh Tinh.
2 6.70 8.05 你叫什么？|Bạn tên là gì?
2 9.71 12.22 我叫月月。|Mình tên là Nguyệt Nguyệt.
2 13.49 16.49 认识你很高兴！|Rất vui được quen bạn!
2 19.66 21.55 你认识她吗？|Bạn có quen bạn ấy không?
2 23.09 24.73 不认识。|Không quen.
3 8.73 10.59 她不高兴。|Bạn ấy không vui.
3 18.71 20.47 我不认识她。|Mình không quen bạn ấy.'''
BAI = [
 ('tu', 'wo', '我！|Mình!', '你好，我好！|Bạn khỏe, mình cũng khỏe!|vui'),
 ('tu', 'jiao', '我叫月月。', '我叫明明。|Mình tên là Minh Minh.|be'),
 ('thay', '我叫……||Con giới thiệu tên các bạn này', '你好！', '我叫{}。|Mình tên là {}.', [('be', '明明', 'Minh Minh'), ('cogai', '月月', 'Nguyệt Nguyệt'), ('nguoi', '星星', 'Tinh Tinh')]),
 ('tu', 'shenme', '什么？|Cái gì cơ?', '你叫什么？'),
 ('tu', 'renshi', '我认识你。|Mình quen bạn.', '我认识老师。|Mình quen cô giáo.|cogiao'),
 ('tu', 'hen', '我很好。|Mình rất khỏe.', '老师很好。|Cô giáo rất tốt.|cogiao'),
 ('tu', 'gaoxing', '我很高兴。|Mình rất vui.', '认识你很高兴！'),
 ('bk', 1, 'bk1', ['你好！我叫星星。', '你叫什么？', '我叫月月。', '认识你很高兴！'], '月月认识星星，高兴吗？|Nguyệt Nguyệt quen Tinh Tinh, có vui không?', ['vui', 'buon', 'khong']),
 ('tu', 'ta1', '她叫月月。|Bạn ấy tên là Nguyệt Nguyệt.', '我认识她。|Mình quen bạn ấy.'),
 ('tu', 'ma', '你好吗？|Bạn khỏe không?', '你认识她吗？'),
 ('tu', 'bu', '不！|Không!', '我不认识她。'),
 ('mr', '高兴 — 不高兴|gāoxìng — bù gāoxìng|Vui hay không vui?', ['gaoxing', 'bugaoxing']),
 ('thay', '……吗？||Bấm tranh, hỏi rồi trả lời', '你认识她吗？', '{}。|{}.', [('quen', '我认识她', 'Mình quen bạn ấy'), ('khong', '我不认识她', 'Mình không quen bạn ấy')]),
 ('bk', 2, 'bk2', ['你认识她吗？', '不认识。'], '她认识她吗？|Bạn ấy có quen bạn kia không?', ['khong', 'quen', 'vui']),
 ('talk', '你叫什么？|Nǐ jiào shénme?|Đổi thẻ tên với bạn', [('the', '你好！你叫什么？|Xin chào! Bạn tên là gì?', '我叫小明，认识你很高兴！|Mình tên là Tiểu Minh, rất vui được quen bạn!'), ('cogai', '她叫什么？|Bạn ấy tên là gì?', '她叫月月。')])]
NOI = [('你叫什么？', '我叫月月。'), ('你认识她吗？', '不认识。'), ('你好！', '你好！')]
XEP = ['你 叫 什么？|Bạn tên là gì?', '我 叫 月月。|Mình tên là Nguyệt Nguyệt.', '认识 你 很 高兴！|Rất vui được quen bạn!', '你 认识她 吗？|Bạn có quen bạn ấy không?', '我 不 认识 她。|Mình không quen bạn ấy.', '老师 很 高兴。|Cô giáo rất vui.']
NOUN = ['wo', 'ta1', 'gaoxing', 'bugaoxing', 'renshi', 'jiao', 'laoshi', 'zaijian', 'ni', 'hao', 'yi', 'san', 'wu', 'ba']
TV = ['wo', 'jiao', 'shenme', 'renshi', 'hen', 'gaoxing', 'ta1', 'ma', 'bu', 'ni', 'hao', 'laoshi', 'zaijian']
GAMES = ['chem', 'cau', 'the', 'khac']; DAI = ['hop', 'dapnhanh', 'lohinh']; MAT = ['laoshi', 'gaoxing', 'bugaoxing', 'zaijian', 'ta1']
KHAC = [(['wo', 'ni', 'ta1', 'liu'], 3), (['gaoxing', 'er', 'bugaoxing', 'hao'], 1), (['yi', 'qi', 'renshi', 'jiu'], 2), (['ni', 'laoshi', 'wo', 'shi'], 3)]
VIET = '我不叫'
NGHE = [('你叫什么？/我叫明明。|Bạn tên là gì?/Mình tên là Minh Minh.', ['be', 'cogai', 'nguoi']), ('你认识她吗？/认识，她叫月月。|Bạn quen bạn ấy không?/Có, bạn ấy tên là Nguyệt Nguyệt.', ['quen', 'khong', 'buon']), ('你高兴吗？/我很高兴！|Bạn có vui không?/Mình rất vui!', ['vui', 'buon', 'khong']), ('老师再见！', ['zaijian', 'cogiao', 'quen'])]
THEO = [('bk1', '你好！我叫星星。'), ('ten', '你叫什么？'), ('cogai', '我叫月月。'), ('vui', '认识你很高兴！'), ('bk2', '你认识她吗？'), ('khong', '不认识。')]
KHAU = [('ten', '你叫什么？', '我叫月月。', '我|叫'), ('vui', '你高兴吗？|Con có vui không?', '我很高兴。', '高兴'), ('cogiao', '你认识老师吗？|Con có quen cô giáo không?', '认识。|Có quen.', '认识'), ('hoi', '你好吗？', '我很好。', '好')]
TEST = {'tf': [('她不高兴。', 't1', 0), ('我不认识她。', 't2', 0), ('认识你很高兴！', 't3', 1)], 'rtf': [('她|bạn ấy (nữ)', 'r4', 1), ('很好|rất tốt', 'r5', 1), ('高兴|vui', 'r6', 0)],
 'dap': (['不认识。', '你好！', '我叫月月。'], [('你好！', 1), ('你叫什么？', 2), ('你认识她吗？', 0)])}
THEMNGHE = [('她很高兴。|Bạn ấy rất vui.', ['vui', 'buon', 'khong']), ('我不认识她。', ['khong', 'quen', 'zaijian']), ('你叫什么？/我叫星星。|Bạn tên là gì?/Mình tên là Tinh Tinh.', ['nguoi', 'be', 'cogai'])]
HOP = [('Trả lời thật', 'ten', '你叫什么？', '我叫月月。', ''), ('Nói tiếng Trung', 'vui', 'Rất vui được quen bạn!', '认识你很高兴！', ''), ('Làm mặt', '', '我不高兴！', 'Làm mặt buồn', 'cả đội nói: 不高兴！'), ('Ôn Bài 1', '1-n9', 'Tay này là số mấy?', '九', '')]
BTVN = 'làm Bài tập YCT 1 – Bài 2, làm thẻ tên tiếng Trung của con rồi giới thiệu, quay video nộp lên Google Classroom.'
