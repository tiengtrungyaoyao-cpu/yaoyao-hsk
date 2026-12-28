TEN = '你好！'; VI = 'Xin chào!'; BIA = 'bk1'
TU = '''nihao1 你好 nǐ_hǎo xin_chào vay 2.76 3.52 2
nin 您 nín thầy,_cô,_ông_bà_(lễ_phép) kinh'''
THEM = '老师好=lǎoshī hǎo;你好=nǐ hǎo;老师再见=lǎoshī zàijiàn;吗=ma;我=wǒ;很=hěn;你好吗=nǐ hǎo ma'
IMG = {'vay': 'waving-hand', 'kinh': 'woman-bowing', 'ban': 'index-pointing-at-the-viewer', 'tot': 'thumbs-up', 'bk1': ('01', 1994, 136, 2410, 348), 'bk2': ('01', 2100, 350, 2514, 562), 'bk3': ('01', 1994, 552, 2412, 744),
 **{f'n{i+1}': ('05', x1, y1, x2, y2) for i, (x1, y1, x2, y2) in enumerate([(98, 322, 156, 410), (182, 322, 246, 410), (274, 322, 344, 410), (364, 322, 440, 410), (464, 324, 552, 410), (88, 418, 182, 502), (186, 424, 252, 502), (278, 418, 358, 502), (382, 418, 448, 502), (476, 416, 534, 506)])},
 't1a': ('05', 853, 176, 914, 252), 't1b': ('05', 992, 176, 1046, 252), 't1c': ('05', 1126, 176, 1188, 252), 't2a': ('05', 846, 276, 922, 340), 't2b': ('05', 988, 268, 1048, 342), 't2c': ('05', 1108, 270, 1206, 340), 't3a': ('05', 846, 362, 916, 434), 't3b': ('05', 990, 362, 1050, 434), 't3c': ('05', 1120, 364, 1196, 434),
 'r4': ('05', 840, 526, 912, 606), 'r5': ('05', 846, 616, 918, 702), 'r6': ('05', 834, 708, 934, 792), 'ban3': ('05', 418, 638, 560, 862), 'sap': 'input-numbers'}
MUCTIEU = [('vay', 'Chào bạn, chào thầy cô'), ('bk3', 'Nói lời tạm biệt'), ('sap', 'Đếm từ 1 đến 10')]
ANH_CU = {'ni': 'ban', 'hao': 'tot'}
ON = []; KHOI = ['yi', 'er', 'san', 'si', 'wu']
BANG = '''2 2.76 3.52 你好！|Xin chào!
2 9.13 10.36 老师好！|Em chào cô ạ!
2 16.12 17.17 再见！|Tạm biệt!
4 7.08 7.52 六|sáu
4 15.14 16.07 你好。|Xin chào.
4 23.81 25.77 老师再见！|Em chào cô, em về ạ!'''
BAI = [
 ('mr', '六 七 八 九 十|liù qī bā jiǔ shí|Đếm tiếp nào', ['liu', 'qi', 'ba', 'jiu', 'shi']),
 ('truyen', '数字手势|shùzì shǒushì|Giơ tay đếm số kiểu Trung Quốc', [(f'n{i+1}', z) for i, z in enumerate(['一|một', '二|hai', '三|ba', '四|bốn', '五|năm', '六', '七|bảy', '八|tám', '九|chín', '十|mười'])], 5),
 ('tu', 'ni', '你好！'),
 ('tu', 'hao', '你好！', '老师好！|Em chào cô ạ!|laoshi'),
 ('bk', 1, 'bk1', ['你好！', '你好。'], '你好！', ['vay', 'zaijian', 'laoshi']),
 ('tu', 'laoshi', '老师好！', '老师，您好！|Em chào thầy ạ!|kinh'),
 ('mr', '你 — 您|nǐ — nín|Với người lớn thì nói 您', ['ni', 'nin']),
 ('bk', 2, 'bk2', ['老师好！', '你好！'], '老师好！', ['laoshi', '#6', 'zaijian']),
 ('tu', 'zaijian', '再见！', '老师再见！'),
 ('bk', 3, 'bk3', ['再见！'], '再见！', ['bk3', 'bk1', 'bk2']),
 ('ve', '你好|nǐ hǎo|Hát cùng cô', (3, 2.74, 59.33), [('vay', '你好，你好，你好，你好。|Xin chào, xin chào.'), ('ban', '你好吗？你好吗？|Bạn có khỏe không?'), ('tot', '我很好，再见。我很好，再见。|Mình rất khỏe, tạm biệt.'), ('zaijian', '再见，再见。|Tạm biệt, tạm biệt.')])]
ONTU = ['ni', 'hao', 'laoshi', 'zaijian', 'liu', 'qi', 'ba', 'jiu', 'shi']
VD = ['老师好！|Em chào cô ạ!|bk2', '再见！|Tạm biệt!|bk3', '你好！|Xin chào!|bk1', '八|tám|#8', '五|năm|#5', '十|mười|#10']
NOI = [('老师好！', '你好！'), ('再见！', '再见！')]
XEP = ['你 好！|Xin chào!', '老师 好！|Em chào cô ạ!', '老师 再见！|Em chào cô, em về ạ!', '一 二 三 四 五|1 2 3 4 5', '六 七 八 九 十|6 7 8 9 10', '十 九 八 七 六|10 9 8 7 6']
NOUN = ['yi', 'er', 'san', 'si', 'wu', 'liu', 'qi', 'ba', 'jiu', 'shi', 'laoshi', 'zaijian', 'nihao1', 'ni', 'hao']
TV = ['ni', 'hao', 'laoshi', 'zaijian', 'yi', 'er', 'san', 'si', 'wu', 'liu', 'qi', 'ba', 'jiu', 'shi']
GAMES = ['nghe', 'bong', 'the', 'khac']; DAI = ['hop', 'dapnhanh', 'lohinh']; MAT = ['laoshi', 'zaijian', 'ni', 'hao']
KHAC = [(['yi', 'er', 'san', 'laoshi'], 3), (['liu', 'zaijian', 'qi', 'ba'], 1), (['ni', 'nin', 'laoshi', 'shi'], 3), (['wu', 'jiu', 'hao', 'si'], 2)]
VIET = '一二三四五'
NGHE = [('三|ba', ['#3', '#5', '#8']), ('九|chín', ['#9', '#6', '#7']), ('老师再见！', ['bk3', 'bk1', 'bk2']), ('老师好！/你好！|Em chào cô ạ!/Chào em!', ['bk2', 'bk3', 'bk1'])]
THEO = [('bk1', '你好！'), ('bk2', '老师好！'), ('bk3', '再见！'), ('ban3', '老师再见！'), ('n5', '一二三四五|một hai ba bốn năm'), ('n10', '六七八九十|sáu bảy tám chín mười')]
KHAU = [('bk1', '你好！', '你好！', '你好|好'), ('bk3', '再见！', '再见！', '再见'), ('laoshi', '老师好！', '你好！', '好')]
TEST = {'nghe': [('六', ['t1a', 't1b', 't1c'], 1), ('你好。', ['t2a', 't2b', 't2c'], 0), ('老师再见！', ['t3a', 't3b', 't3c'], 2)], 'rtf': [('七|bảy', 'r4', 0), ('老师|cô giáo', 'r5', 0), ('再见|tạm biệt', 'r6', 1)],
 'dap': (['你好！', '再见！'], [('老师好！', 0), ('老师再见！', 1)])}
THEMNGHE = [('八', ['#8', '#1', '#10']), ('四', ['#4', '#10', '#1']), ('再见！', ['bk3', 'bk1', '#2']), ('十', ['#10', '#4', '#7'])]
HOP = [('Đọc to', 'n8', 'Tay này là số mấy?', '八', ''), ('Đếm ngược', '', '五 四 三 二 一', 'Đếm thật nhanh', 'cả đội vỗ tay'), ('Chào hỏi', 'laoshi', 'Gặp cô giáo con nói gì?', '老师好！', ''), ('Làm động tác', '', '再见！', 'Vẫy tay và nói 再见', 'với cả lớp')]
THEM += ';五 四 三 二 一=wǔ sì sān èr yī'
BTVN = 'làm Bài tập YCT 1 – Bài 1, chào ông bà bố mẹ bằng tiếng Trung và đếm từ 1 đến 10, quay video nộp lên Google Classroom.'
