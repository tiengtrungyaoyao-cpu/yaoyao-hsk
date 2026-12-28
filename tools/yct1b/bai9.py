TEN = '今天星期几？'; VI = 'Hôm nay thứ mấy?'; BIA = 'bk2'
TU = '''zuotian 昨天 zuótiān hôm_qua homqua'''
THEM = '一周=yì zhōu;熊猫的一周=xióngmāo de yì zhōu;熊猫=xióngmāo;查身体=chá shēntǐ;学=xué;画画儿=huà huàr;吃大餐=chī dàcān;写汉字=xiě hànzì;跳舞=tiàowǔ;看朋友=kàn péngyou;睡一天=shuì yì tiān;星期歌=xīngqī gē;哪天=nǎ tiān;六月=liù yuè;快乐=kuàilè;生日快乐=shēngrì kuàilè;小猫=xiǎo māo;不去=bú qù;小狗=xiǎo gǒu;星期日=Xīngqīrì;的=de;不在=bú zài'
IMG = {'thang': 'calendar', 'ngay': 'tear-off-calendar', 'homnay': 'spiral-calendar@46,50,78 ; round-pushpin@66,34,32', 'ngaymai': 'spiral-calendar@38,50,66 ; right-arrow@84,50,28', 'homqua': 'spiral-calendar@62,50,66 ; left-arrow@16,50,28', 'tuan': 'spiral-calendar', 'thich': 'smiling-face-with-heart-eyes', 'khongthich': 'unamused-face',
 'bk1': ('41', 722, 118, 1194, 404), 'bk2': ('41', 722, 452, 1230, 724), 'tr1': ('41', 2008, 154, 2264, 320), 'tr2': ('41', 2274, 180, 2530, 352), 'tr3': ('41', 2008, 320, 2264, 488), 'tr4': ('41', 2274, 358, 2530, 528), 'tr5': ('41', 2008, 488, 2264, 654), 'tr6': ('41', 2274, 534, 2530, 706), 'tr7': ('41', 2008, 656, 2264, 820),
 **{f't{q}{t}': ('45', x1, y1, x2, y2) for q, y1, y2 in [(1, 164, 238), (2, 256, 332), (3, 350, 422)] for t, x1, x2 in [('a', 150, 246), ('b', 292, 380), ('c', 422, 526)]},
 'dA': ('45', 156, 468, 216, 542), 'dB': ('45', 388, 476, 442, 548), 'dC': ('45', 156, 560, 224, 634), 'dD': ('45', 386, 562, 442, 638)}
MUCTIEU = [('tuan', 'Nói các ngày trong tuần'), ('ngay', 'Nói ngày tháng, sinh nhật'), ('thich', 'Nói mình thích gì')]
ANH_CU = {'yue': 'thang', 'hao4': 'ngay', 'jintian': 'homnay', 'mingtian': 'ngaymai', 'xingqi': 'tuan', 'xihuan': 'thich'}
ON = [('8-odau', '你去哪儿？', '我去学校。'), ('8-o', '你在哪儿？', '我在家。')]
KHOI = ['x1', 'x2', 'x3', 'x4', 'x5', 'x6', 'x7']
BANG = '''2 3.05 6.76 你的生日是几月几号？|Sinh nhật bạn là ngày mấy tháng mấy?
2 7.30 9.05 一月一号。|Ngày 1 tháng 1.
2 11.92 13.80 今天星期几？|Hôm nay thứ mấy?
2 14.56 17.11 今天星期五。|Hôm nay thứ Sáu.
2 17.97 22.96 明天星期六，我喜欢星期六。|Mai là thứ Bảy, con thích thứ Bảy.
4 10.90 15.30 今天星期一，熊猫查身体。|Hôm nay thứ Hai, gấu trúc khám sức khỏe.
4 15.70 20.10 今天星期二，熊猫学画画儿。|Hôm nay thứ Ba, gấu trúc học vẽ.
4 20.50 24.90 今天星期三，熊猫吃大餐。|Hôm nay thứ Tư, gấu trúc ăn tiệc.
4 25.30 29.70 今天星期四，熊猫写汉字。|Hôm nay thứ Năm, gấu trúc viết chữ Hán.
4 30.10 34.50 今天星期五，熊猫学跳舞。|Hôm nay thứ Sáu, gấu trúc học múa.
4 34.90 39.30 今天星期六，熊猫看朋友。|Hôm nay thứ Bảy, gấu trúc thăm bạn.
4 39.70 44.50 今天星期天，熊猫睡一天！|Hôm nay Chủ nhật, gấu trúc ngủ cả ngày!
5 6.77 11.80 今天星期几？/今天星期一。|Hôm nay thứ mấy?/Hôm nay thứ Hai.
5 23.52 29.58 你不去学校吗？/今天星期六。|Bạn không đi học à?/Hôm nay thứ Bảy.
5 41.88 47.04 再见！/再见，明天见！|Tạm biệt!/Tạm biệt, mai gặp nhé!'''
BAI = [
 ('tu', 'shengri', '你的生日|sinh nhật của bạn', '生日快乐！|Chúc mừng sinh nhật!'),
 ('tu', 'yue', '一月|tháng 1|%1/1', '你的生日在几月？|Sinh nhật bạn vào tháng mấy?'),
 ('tu', 'hao4', '八月十六号|ngày 16 tháng 8|%8/16', '你的生日是几月几号？'),
 ('thay', '你的生日是几月几号？||Bấm tờ lịch rồi trả lời', '你的生日是几月几号？', '我的生日是{}。|Sinh nhật mình là {}.', [('%3/8', '三月八号', 'ngày 8 tháng 3'), ('%6/1', '六月一号', 'ngày 1 tháng 6'), ('%9/20', '九月二十号', 'ngày 20 tháng 9'), ('%12/25', '十二月二十五号', 'ngày 25 tháng 12')]),
 ('bk', 1, 'bk1', ['你的生日是几月几号？', '一月一号。'], '她的生日是几月几号？|Sinh nhật bạn ấy là ngày mấy tháng mấy?', ['%1/1', '%1/10', '%10/1']),
 ('tu', 'jintian', '今天三月五号。|Hôm nay ngày 5 tháng 3.|%3/5', '今天是我的生日。|Hôm nay là sinh nhật mình.|shengri'),
 ('tu', 'mingtian', '明天三月六号。|Ngày mai là ngày 6 tháng 3.|%3/6', '明天你去哪儿？|Ngày mai bạn đi đâu?'),
 ('mr', '昨天 今天 明天|zuótiān jīntiān míngtiān|Hôm qua, hôm nay, ngày mai', ['zuotian', 'jintian', 'mingtian']),
 ('tu', 'xingqi', '一个星期有几天？|Một tuần có mấy ngày?', '今天星期几？'),
 ('mr', '星期一 到 星期天||Bảy ngày trong tuần', ['x1', 'x2', 'x3', 'x4', 'x5', 'x6', 'x7']),
 ('thay', '今天星期几？||Bấm tờ lịch rồi trả lời', '今天星期几？', '今天{}。|Hôm nay {}.', [('x1', '星期一', 'thứ Hai'), ('x3', '星期三', 'thứ Tư'), ('x4', '星期四', 'thứ Năm'), ('x6', '星期六', 'thứ Bảy'), ('x7', '星期天', 'Chủ nhật')]),
 ('tu', 'xihuan', '我喜欢小狗。|Mình thích chó con.|gou', '我不喜欢星期一。|Mình không thích thứ Hai.|khongthich'),
 ('thay', '我喜欢……||Con thích gì nào?', '你喜欢什么？|Bạn thích gì?', '我喜欢{}。|Mình thích {}.', [('mao', '小猫', 'mèo con'), ('x7', '星期天', 'Chủ nhật'), ('shengri', '生日', 'sinh nhật'), ('8-congvien', '公园', 'công viên')]),
 ('bk', 2, 'bk2', ['今天星期几？', '今天星期五。', '明天星期六，我喜欢星期六。'], '他喜欢星期几？|Bạn ấy thích thứ mấy?', ['@六', '@五', '@一']),
 ('truyen', '熊猫的一周|xióngmāo de yì zhōu|Truyện nhỏ: Một tuần của gấu trúc (1)', [('tr1', '今天星期一，熊猫查身体。'), ('tr2', '今天星期二，熊猫学画画儿。'), ('tr3', '今天星期三，熊猫吃大餐。'), ('tr4', '今天星期四，熊猫写汉字。')]),
 ('truyen', '熊猫的一周|xióngmāo de yì zhōu|Truyện nhỏ: Một tuần của gấu trúc (2)', [('tr5', '今天星期五，熊猫学跳舞。'), ('tr6', '今天星期六，熊猫看朋友。'), ('tr7', '今天星期天，熊猫睡一天！')]),
 ('ve', '星期歌|xīngqī gē|Đọc theo nhịp', (3, 1.80, 103.70), [('@一', '一、一、一，星期一，二、二、二，星期二，|một một một, thứ Hai, hai hai hai, thứ Ba,'), ('@三', '三、三、三，星期三，四、四、四，星期四，|ba ba ba, thứ Tư, bốn bốn bốn, thứ Năm,'), ('@五', '五、五、五，星期五，六、六、六，星期六，|năm năm năm, thứ Sáu, sáu sáu sáu, thứ Bảy,'), ('@天', '七、七、七，星期天。|bảy bảy bảy, Chủ nhật.')])]
THEM += ';几天=jǐ tiān;明天见=míngtiān jiàn;一个星期=yí ge xīngqī'
NOI = [('今天星期几？', '今天星期五。'), ('你的生日是几月几号？', '六月一号。|Ngày 1 tháng 6.'), ('你喜欢星期几？|Bạn thích thứ mấy?', '我喜欢星期天。|Mình thích Chủ nhật.')]
XEP = ['今天 星期 几？|Hôm nay thứ mấy?', '你的 生日 是 几月 几号？|Sinh nhật bạn là ngày mấy tháng mấy?', '我 喜欢 星期六。|Mình thích thứ Bảy.', '今天 是 妈妈 的 生日。|Hôm nay là sinh nhật mẹ.', '明天我们 去 商店。|Ngày mai chúng mình đi cửa hàng.', '我 很 喜欢 小猫。|Mình rất thích mèo con.']
NOUN = ['x1', 'x2', 'x3', 'x4', 'x5', 'x6', 'x7', 'shengri', 'xihuan', 'jintian', 'mingtian', 'zuotian', 'gongyuan', 'yiyuan', 'xuexiao']
TV = ['shengri', 'yue', 'hao4', 'jintian', 'mingtian', 'xingqi', 'xihuan', 'x1', 'x3', 'x5', 'x7', 'zuotian', 'nar3', 'qu']
GAMES = ['bong', 'the', 'nha', 'cau']; DAI = ['hop', 'dapnhanh', 'matthan']; MAT = ['shengri', 'mao', 'gou', 'niao', 'laoshi']
NHA = ([['星期', 'xīngqī', 'Ngày trong tuần'], ['去哪儿？', 'qù nǎr?', 'Nơi con đến'], ['动物', 'dòngwù', 'Con vật'], ['身体', 'shēntǐ', 'Cơ thể']], [['x1', 'x3', 'x7'], ['xuexiao', 'shangdian', 'gongyuan'], ['hu3', 'zhu', 'yu'], ['shou', 'yanjing', 'erduo']])
KHAC = [(['x1', 'x6', 'xuexiao', 'x7'], 2), (['jintian', 'mingtian', 'zuotian', 'gou'], 3), (['yue', 'hao4', 'erduo', 'xingqi'], 2), (['shangdian', 'xihuan', 'yiyuan', 'jia'], 1)]
VIET = '月生天'
NGHE = [('今天星期几？/今天星期三。|Hôm nay thứ mấy?/Hôm nay thứ Tư.', ['@三', '@二', '@四']), ('你的生日是几月几号？/五月十八号。|Sinh nhật bạn là ngày mấy tháng mấy?/Ngày 18 tháng 5.', ['%5/18', '%5/8', '%8/5']), ('你喜欢星期几？/我喜欢星期天。', ['@天', '@一', '@五']), ('明天是谁的生日？/是我爸爸的生日。|Mai là sinh nhật ai?/Là sinh nhật bố mình.', ['baba', 'mama', '5-ong'])]
THEO = [('bk1', '你的生日是几月几号？'), ('%1/1', '一月一号。'), ('tuan', '今天星期几？'), ('@五', '今天星期五。'), ('thich', '明天星期六，我喜欢星期六。'), ('tr7', '今天星期天，熊猫睡一天！')]
KHAU = [('tuan', '今天星期几？', '今天星期五。', '星期'), ('shengri', '你的生日是几月几号？', '我的生日是六月一号。', '月|号'), ('thich', '你喜欢星期几？', '我喜欢星期天。', '星期'), ('homnay', '今天几月几号？|Hôm nay ngày mấy tháng mấy?', '今天三月五号。', '月|号')]
TEST = {'nghe': [('今天星期几？/今天星期一。', ['t1a', 't1b', 't1c'], 1), ('你不去学校吗？/今天星期六。', ['t2a', 't2b', 't2c'], 1), ('再见！/再见，明天见！', ['t3a', 't3b', 't3c'], 2)],
 'tranh': (['dA', 'dB', 'dC', 'dD'], [('今天星期二。|Hôm nay thứ Ba.', 2), ('今天十月八号。|Hôm nay ngày 8 tháng 10.', 1), ('妈妈明天去商店。|Ngày mai mẹ đi cửa hàng.', 3), ('我们哪天去学校？/星期六。|Hôm nào chúng mình đến trường?/Thứ Bảy.', 0)])}
THEMNGHE = [('今天九月二十号。|Hôm nay ngày 20 tháng 9.', ['%9/20', '%9/12', '%2/9']), ('明天星期四。|Mai là thứ Năm.', ['@四', '@二', '@六']), ('你喜欢小狗吗？/很喜欢！|Bạn thích chó con không?/Rất thích!', ['thich', 'khongthich', '8-khong'])]
HOP = [('Nhìn lịch, trả lời', '%10/10', '今天几月几号？', '今天十月十号。', ''), ('Trả lời thật', '', '你喜欢什么？', '我喜欢小猫。', ''), ('Nói tiếng Trung', '@天', 'Mai là Chủ nhật.', '明天星期天。', ''), ('Ôn Bài 8', '8-congvien', '你们去哪儿？', '我们去公园。', '')]
BTVN = 'làm Bài tập YCT 1 – Bài 9, nói ngày sinh của mọi người trong nhà, quay video nộp lên Google Classroom.'
