TEN = '今天比昨天热。'; VI = 'Hôm nay nóng hơn hôm qua.'; BIA = 'bk1'
TU = '''leng 冷 lěng lạnh lanh
re 热 rè nóng nong
beijing 北京 Běijīng Bắc_Kinh bacKinh
niuyue 纽约 Niǔyuē New_York newyork
bingshui 冰水 bīngshuǐ nước_đá nuocda
reshui 热水 rèshuǐ nước_nóng nuocnong
tianqi 天气 tiānqì thời_tiết thoitiet
zenmeyang 怎么样 zěnmeyàng thế_nào thenao
qingtian 晴天 qíngtiān trời_nắng nang
yintian 阴天 yīntiān trời_âm_u amu
xiayu 下雨 xià_yǔ mưa mua
xiaxue 下雪 xià_xuě tuyết_rơi tuyet
guafeng 刮风 guā_fēng có_gió gio
bi 比 bǐ hơn_(so_sánh) hon
zuotian 昨天 zuótiān hôm_qua homqua
juede 觉得 juéde cảm_thấy,_thấy_là thay
haohe 好喝 hǎohē ngon_(đồ_uống) uongngon'''
THEM = '悉尼=Xīní;聪明=cōngming;可爱=kě\'ài;比一比=bǐ yi bǐ;热牛奶=rè niúnǎi;大=dà;两个人=liǎng ge rén;好喝不好喝=hǎohē bu hǎohē;好吃不好吃=hǎochī bu hǎochī;茶=chá;河内=Hénèi;胡志明市=Húzhìmíng Shì;太=tài;哪个=nǎge'
IMG = {'lanh': 'cold-face', 'nong': 'hot-face', 'bacKinh': ('34', 1112, 396, 1221, 467), 'newyork': 'statue-of-liberty', 'nuocda': 'glass-of-milk@40,54,80 ; ice@80,34,40', 'nuocnong': 'hot-beverage', 'thoitiet': 'sun-behind-small-cloud@34,34,58 ; cloud-with-rain@66,68,58', 'thenao': 'sun@30,40,48 ; cloud-with-rain@72,40,48 ; red-question-mark@50,80,34', 'nang': 'sun', 'amu': 'cloud', 'mua': 'cloud-with-rain', 'tuyet': 'cloud-with-snow', 'gio': 'wind-face', 'hon': 'elephant@32,46,64 ; dog@80,66,32', 'homqua': 'tear-off-calendar@60,50,70 ; left-arrow@16,50,26', 'thay': 'thinking-face@40,56,78 ; thought-balloon@80,22,40', 'uongngon': 'face-savoring-food@38,52,72 ; bubble-tea@82,58,40',
 'uongnong': 'cold-face@32,50,58 ; hot-beverage@76,54,46', 'meochim': 'cat@34,46,64 ; bird@82,66,30', 'caolun': 'man-standing@34,44,86 ; child@70,66,46',
 'bk1': ('34', 1362, 104, 1878, 376), 'bk2': ('34', 1384, 402, 1910, 722), 'tr1': ('38', 126, 438, 380, 614), 'tr2': ('38', 386, 438, 640, 614), 'tr3': ('38', 126, 626, 380, 800), 'tr4': ('38', 386, 626, 640, 766),
 'v1': 'statue-of-liberty', 'v2': 'cold-face', 'v3': 'kangaroo', 'v4': 'hot-face',
 'tA': ('38', 792, 150, 848, 252), 'tB': ('38', 902, 158, 984, 252), 'tC': ('38', 1026, 158, 1098, 252), 'tD': ('38', 1162, 154, 1216, 252),
 'dA': ('38', 776, 488, 854, 555), 'dB': ('38', 902, 506, 994, 538), 'dC': ('38', 1038, 490, 1094, 555), 'dD': ('38', 1140, 488, 1202, 555)}
MUCTIEU = [('thoitiet', 'Hỏi thời tiết thế nào'), ('hon', 'So sánh: A 比 B …'), ('thay', 'Nói mình thấy thế nào')]
ON = [('6-g5', '奶茶多少钱一杯？', '五块钱一杯。'), ('6-traxanh', '你要喝什么？', '我要喝绿茶。|Mình muốn uống trà xanh.')]
KHOI = ['qingtian', 'xiayu', 'xiaxue', 'guafeng', 'cha', 'shui']
BANG = '''2 3.90 5.96 北京天气怎么样？|Thời tiết Bắc Kinh thế nào?
2 7.35 11.14 很好，不冷也不热。纽约呢？|Rất đẹp, không lạnh cũng không nóng. Còn New York?
2 12.09 14.69 纽约今天比昨天热。|New York hôm nay nóng hơn hôm qua.
2 18.56 24.00 我喜欢喝冰水，爸爸妈妈喜欢喝热水。|Mình thích uống nước đá, bố mẹ thích uống nước nóng.
2 24.74 28.07 我觉得冰水比热水好喝，|Mình thấy nước đá ngon hơn nước nóng,
2 28.85 33.16 爸爸妈妈觉得热水比冰水好喝。|bố mẹ thấy nước nóng ngon hơn nước đá.
2 33.83 35.48 他们不热吗？|Bố mẹ không nóng sao?
4 5.95 7.66 哥哥比我聪明。|Anh thông minh hơn mình.
4 8.23 9.89 姐姐比我漂亮。|Chị xinh hơn mình.
4 10.58 12.96 我不聪明，也不漂亮。|Mình không thông minh, cũng không xinh.
4 15.75 19.06 你很可爱，我们爱你！|Em rất đáng yêu, anh chị yêu em!
5 8.18 10.81 妹妹爱喝热牛奶。|Em gái thích uống sữa nóng.
5 14.66 17.37 爸爸的个子比我高。|Bố cao hơn mình.
5 20.91 23.82 你看，我的书包怎么样？|Bạn nhìn này, cặp của mình thế nào?
5 27.99 32.05 你觉得这儿的面条好吃不好吃？|Bạn thấy mì ở đây có ngon không?'''
BAI = [
 ('tu', 'leng', '我很冷。|Mình rất lạnh.', '你冷不冷？|Bạn có lạnh không?'),
 ('tu', 're', '今天真热！|Hôm nay nóng thật!', '今天不热。|Hôm nay không nóng.|lanh'),
 ('tu', 'beijing', '爸爸在北京。|Bố ở Bắc Kinh.', '我要去北京。|Mình muốn đi Bắc Kinh.'),
 ('tu', 'niuyue', '姐姐在纽约。|Chị ở New York.', '纽约很冷。|New York rất lạnh.|lanh'),
 ('mr', '冰水 — 热水|bīngshuǐ — rèshuǐ|Nước đá, nước nóng', ['bingshui', 'reshui']),
 ('tu', 'bingshui', '我要喝冰水。|Mình muốn uống nước đá.', '一杯冰水，谢谢！|Cho một cốc nước đá, cảm ơn!'),
 ('tu', 'tianqi', '今天天气很好。|Thời tiết hôm nay rất đẹp.|nang', '北京天气很冷。|Thời tiết Bắc Kinh rất lạnh.|tuyet'),
 ('mr', '晴天 阴天 下雨 下雪 刮风||Mở rộng: thời tiết', ['qingtian', 'yintian', 'xiayu', 'xiaxue', 'guafeng']),
 ('tu', 'zenmeyang', '今天天气怎么样？|Thời tiết hôm nay thế nào?', '这个包子怎么样？|Cái bánh bao này thế nào?|baozi'),
 ('thay', '今天天气怎么样？||Con là người dự báo thời tiết', '今天天气怎么样？', '今天{}。|Hôm nay {}.', [('qingtian', '是晴天', 'trời nắng'), ('yintian', '是阴天', 'trời âm u'), ('xiayu', '下雨', 'trời mưa'), ('xiaxue', '下雪', 'có tuyết rơi'), ('guafeng', '刮风', 'có gió')]),
 ('tu', 'zuotian', '昨天是星期天。|Hôm qua là Chủ nhật.', '昨天很热。|Hôm qua rất nóng.|nong'),
 ('tu', 'bi', '小狗比小猫大。|Chó con to hơn mèo con.', '哥哥比我高。|Anh cao hơn mình.|caolun'),
 ('thay', 'A 比 B ……||Nhìn tranh rồi so sánh', '你看，怎么样？|Bạn nhìn này, thế nào?', '{}。|{}.', [('hon', '大象比小狗大', 'Voi to hơn chó con'), ('meochim', '小猫比小鸟大', 'Mèo con to hơn chim con'), ('caolun', '爸爸比我高', 'Bố cao hơn mình'), ('nong', '今天比昨天热', 'Hôm nay nóng hơn hôm qua')]),
 ('bk', 1, 'bk1', ['北京天气怎么样？', '很好，不冷也不热。纽约呢？', '纽约今天比昨天热。'], '纽约今天天气怎么样？|Hôm nay thời tiết New York thế nào?', ['nong', 'lanh', 'tuyet']),
 ('tu', 'juede', '我觉得很冷。|Mình thấy rất lạnh.|lanh', '你觉得这本书怎么样？|Bạn thấy quyển sách này thế nào?'),
 ('tu', 'haohe', '奶茶很好喝。|Trà sữa rất ngon.', '我觉得冰水好喝。|Mình thấy nước đá ngon.'),
 ('bk', 2, 'bk2', ['我喜欢喝冰水，爸爸妈妈喜欢喝热水。', '我觉得冰水比热水好喝，', '爸爸妈妈觉得热水比冰水好喝。', '他们不热吗？'], '爸爸觉得热水和冰水哪个好喝？|Bố thấy nước nóng và nước đá, cái nào ngon?', ['nuocnong', 'nuocda', '6-coca']),
 ('truyen', '比一比|bǐ yi bǐ|Truyện nhỏ: So một chút', [('tr1', '哥哥比我聪明。'), ('tr2', '姐姐比我漂亮。'), ('tr3', '我不聪明，也不漂亮。'), ('tr4', '你很可爱，我们爱你！')]),
 ('ve', '天气怎么样？|Tiānqì zěnmeyàng?|Hát cùng cô', (3, 4.09, 83.09), [('v1', '纽约天气怎么样？天气怎么样？|Thời tiết New York thế nào?'), ('v2', '纽约比北京冷，冷，冷，冷，冷，冷。|New York lạnh hơn Bắc Kinh.'), ('v3', '悉尼天气怎么样？天气怎么样？|Thời tiết Sydney thế nào?'), ('v4', '悉尼比北京热，热，热，热，热，热。|Sydney nóng hơn Bắc Kinh.')])]
THEM += ';大象=dàxiàng'
NOI = [('今天天气怎么样？', '今天很热。|Hôm nay rất nóng.'), ('你要喝什么？', '我要喝冰水。'), ('你觉得奶茶怎么样？|Bạn thấy trà sữa thế nào?', '奶茶很好喝。')]
XEP = ['今天 比 昨天 热。|Hôm nay nóng hơn hôm qua.', '北京 天气 怎么样？|Thời tiết Bắc Kinh thế nào?', '哥哥 比 我 高。|Anh cao hơn mình.', '我 觉得 冰水 很 好喝。|Mình thấy nước đá rất ngon.', '今天 不冷 也 不热。|Hôm nay không lạnh cũng không nóng.', '昨天 是 晴天。|Hôm qua trời nắng.']
NOUN = ['leng', 're', 'beijing', 'niuyue', 'bingshui', 'reshui', 'qingtian', 'yintian', 'xiayu', 'xiaxue', 'guafeng', 'naicha', 'baozi', 'hua', 'yisheng']
TV = ['leng', 're', 'beijing', 'niuyue', 'bingshui', 'tianqi', 'zenmeyang', 'bi', 'zuotian', 'juede', 'haohe', 'duoshao', 'mai', 'hui']
GAMES = ['bong', 'the', 'cau', 'khac']; DAI = ['hop', 'lohinh', 'matthan']; MAT = ['qingtian', 'xiayu', 'xiaxue', 'guafeng', 'yintian']
KHAC = [(['xiayu', 'xiaxue', 'guafeng', 'kele'], 3), (['zuotian', 'jintian', 'mingtian', 'cha'], 3), (['leng', 'baozi', 're', 'gao'], 1), (['bingshui', 'reshui', 'yizi', 'naicha'], 2), (['beijing', 'niuyue', 'haochi', 'xuexiao'], 2)]
VIET = '冷比昨'
NGHE = [('今天天气怎么样？/今天下雨。|Hôm nay thời tiết thế nào?/Hôm nay mưa.', ['mua', 'nang', 'tuyet']), ('你喝冰水吗？/不，我觉得很冷，我要喝热水。|Bạn uống nước đá không?/Không, mình thấy lạnh, mình muốn uống nước nóng.', ['nuocnong', 'nuocda', '6-coca']), ('你爸爸在哪儿？/他在北京。|Bố bạn ở đâu?/Bố mình ở Bắc Kinh.', ['bacKinh', 'newyork', 'jia']), ('昨天热不热？/昨天比今天热。|Hôm qua có nóng không?/Hôm qua nóng hơn hôm nay.', ['nong', 'lanh', 'tuyet'])]
THEO = [('bacKinh', '北京天气怎么样？'), ('nang', '很好，不冷也不热。纽约呢？'), ('nong', '纽约今天比昨天热。'), ('nuocda', '我觉得冰水比热水好喝，'), ('caolun', '哥哥比我高。'), ('tr4', '你很可爱，我们爱你！')]
KHAU = [('thoitiet', '今天天气怎么样？', '今天天气很好。', '天气|热|冷|晴|雨|好'), ('nong', '今天热不热？|Hôm nay có nóng không?', '今天很热。', '热'), ('nuocda', '你觉得冰水好喝吗？|Bạn thấy nước đá ngon không?', '我觉得很好喝。|Mình thấy rất ngon.', '好喝'), ('caolun', '你和爸爸谁高？|Con và bố ai cao hơn?', '爸爸比我高。', '比|高'), ('mua', '你喜欢下雨吗？|Bạn thích trời mưa không?', '不喜欢，我喜欢晴天。|Không, mình thích trời nắng.', '喜欢')]
TEST = {'nghe': [('妹妹爱喝热牛奶。', ['tA', 'tB', 'tC', 'tD'], 1), ('爸爸的个子比我高。', ['tA', 'tB', 'tC', 'tD'], 0), ('你看，我的书包怎么样？', ['tA', 'tB', 'tC', 'tD'], 3), ('你觉得这儿的面条好吃不好吃？', ['tA', 'tB', 'tC', 'tD'], 2)],
 'tranh': (['dA', 'dB', 'dC', 'dD'], [('我们两个人谁的手大？/你的手比我的小。|Hai chúng mình tay ai to hơn?/Tay bạn nhỏ hơn tay mình.', 1), ('今天天气怎么样？/比昨天冷。|Hôm nay thời tiết thế nào?/Lạnh hơn hôm qua.', 0), ('这茶好喝不好喝？/很好喝！|Trà này có ngon không?/Rất ngon!', 2), ('我的汉语怎么样？/很好，很好！|Tiếng Trung của mình thế nào?/Rất tốt, rất tốt!', 3)])}
THEMNGHE = [('昨天下雪，很冷。|Hôm qua tuyết rơi, rất lạnh.', ['tuyet', 'mua', 'nang']), ('你觉得奶茶好喝吗？/很好喝！|Bạn thấy trà sữa ngon không?/Rất ngon!', ['6-trasua', '6-tra', '6-coca']), ('小狗和小猫谁大？/小狗比小猫大。|Chó con và mèo con ai to hơn?/Chó con to hơn mèo con.', ['gou', 'mao', 'niao'])]
HOP = [('Dự báo thời tiết', 'mua', '今天天气怎么样？', '今天下雨。', ''), ('So sánh', 'hon', 'Dùng từ 比', '大象比小狗大。', ''), ('Nói tiếng Trung', '', 'Mình thấy trà sữa rất ngon.', '我觉得奶茶很好喝。', ''), ('Ôn Bài 6', '6-g20', '这是多少钱？', '这是二十块钱。', '')]
BTVN = 'làm Bài tập YCT 2 – Bài 7 và Bài test 7, làm người dự báo thời tiết ba ngày tới, quay video nộp lên Google Classroom.'
