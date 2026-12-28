TEN = '你早上几点起床？'; VI = 'Buổi sáng bạn dậy lúc mấy giờ?'; BIA = 'day'
TU = '''qichuang 起床 qǐ_chuáng ngủ_dậy day 9.38 10.41
shuijiao 睡觉 shuì_jiào đi_ngủ ngu 12.38 13.38
wanshang 晚上 wǎnshang buổi_tối toi 19.30 20.18
zhongwu 中午 zhōngwǔ buổi_trưa trua
dao 到 dào đến,_tới den 22.14 22.59
ne 呢 ne …thì_sao? ne 24.65 24.98
yao 要 yào muốn muon 26.87 27.37
xie 写字 xiězì viết_chữ viet
kanshu 看书 kàn_shū đọc_sách docsach'''
THEM = '做=zuò;朋友们=péngyoumen;出去=chūqu;出来=chūlai;玩=wán;去吧=qù ba;吧=ba;快=kuài;大熊=Dà xióng;怎么=zěnme;青蛙=Qīngwā;都=dōu;冬天=dōngtiān;每天=měi tiān;啦=la;太阳=tàiyáng;月亮=yuèliang;已经=yǐjīng;一点=yī diǎn'
IMG = {'day': ('10', 138, 414, 260, 486), 'ngu': ('10', 378, 414, 500, 488), 'toi': ('10', 376, 543, 492, 614), 'sang': ('10', 128, 543, 262, 611), 'trua': 'sun-with-face@50,40,70 ; steaming-bowl@50,82,34', 'den': '~3:00', 'ne': 'thinking-face@44,54,82 ; red-question-mark@86,22,32', 'muon': 'smiling-face-with-heart-eyes@36,50,66 ; soft-ice-cream@80,56,44', 'viet': 'writing-hand@42,50,72 ; memo@80,60,44', 'docsach': 'child@50,38,62 ; open-book@50,80,52',
 'bk1': ('10', 688, 112, 1212, 408), 'bk2': ('10', 716, 440, 1218, 716), 'tr1': ('10', 1970, 168, 2236, 362), 'tr2': ('10', 2262, 172, 2494, 360), 'tr3': ('10', 2004, 382, 2230, 576), 'tr4': ('10', 2262, 382, 2494, 576), 'tr5': ('10', 1990, 588, 2500, 768),
 **{f't2{c}': ('14', x, 256, x2, 320) for c, x, x2 in [('a', 205, 280), ('b', 322, 420), ('c', 450, 546)]}, **{f't3{c}': ('14', x, 342, x2, 405) for c, x, x2 in [('a', 215, 285), ('b', 345, 400), ('c', 455, 548)]}, **{f't4{c}': ('14', x, 430, x2, 490) for c, x, x2 in [('a', 218, 270), ('b', 348, 392), ('c', 480, 528)]},
 'dA': ('14', 145, 562, 226, 626), 'dB': ('14', 278, 562, 328, 626), 'dC': ('14', 408, 560, 436, 624), 'dD': ('14', 520, 560, 572, 626)}
IMG['den'] = 'one-oclock@24,50,44 ; right-arrow@50,50,18 ; five-oclock@76,50,44'
MUCTIEU = [('day', 'Nói mấy giờ dậy, mấy giờ ngủ'), ('ne', 'Hỏi lại bạn: 你呢？'), ('muon', 'Nói mình muốn làm gì')]
ON = [('bai1', '我可以坐这儿吗？|Mình ngồi đây được không?', '可以，请坐。|Được, mời bạn ngồi.'), ('~7:10', '现在几点？|Bây giờ mấy giờ?', '七点十分。|7 giờ 10 phút.')]
IMG['bai1'] = 'chair'
KHOI = ['dangao', 'x1', 'niunai', 'x7', 'mifan', 'xuexiao']
BANG = '''2 3.08 5.16 你早上几点起床？|Buổi sáng bạn dậy lúc mấy giờ?
2 6.23 10.05 星期一到星期五我七点起床。|Từ thứ Hai đến thứ Sáu mình dậy lúc 7 giờ.
2 11.03 13.34 星期六和星期天呢？|Thứ Bảy và Chủ nhật thì sao?
2 14.23 18.01 星期六和星期天我十二点起床。|Thứ Bảy và Chủ nhật mình dậy lúc 12 giờ.
2 20.53 24.97 妈妈，今天晚上我可以不睡觉吗？|Mẹ ơi, tối nay con không ngủ được không?
2 26.03 27.33 你要做什么？|Con muốn làm gì?
2 28.84 31.73 我要看小鱼几点睡觉。|Con muốn xem cá con mấy giờ đi ngủ.
4 6.39 11.30 妈妈，我要和朋友们出去玩！/去吧。|Mẹ ơi, con muốn ra ngoài chơi với các bạn!/Con đi đi.
4 13.09 15.99 你们在哪儿？快出来玩吧！|Các bạn ở đâu? Mau ra chơi đi!
4 17.85 21.52 大熊哥哥，你今天怎么不起床？|Anh Gấu ơi, sao hôm nay anh không dậy?
4 23.18 27.16 青蛙弟弟，你今天怎么不起床？|Em Ếch ơi, sao hôm nay em không dậy?
4 28.91 37.95 它们今天怎么都不起床？/冬天它们每天睡觉，不起床。|Sao hôm nay các bạn ấy đều không dậy?/Mùa đông ngày nào các bạn ấy cũng ngủ, không dậy.
5 7.05 12.43 你明天几点去学校？/九点。|Mai con mấy giờ đến trường?/9 giờ.
5 15.96 21.33 今天晚上我们吃什么？/吃米饭，可以吗？|Tối nay mình ăn gì?/Ăn cơm, được không?
5 24.78 29.08 再见！/再见！我们星期四见。|Tạm biệt!/Tạm biệt! Thứ Năm mình gặp nhé.
5 32.60 40.25 爸爸，星期一我可以不去学校吗？/不可以。|Bố ơi, thứ Hai con không đi học được không?/Không được.'''
BAI = [
 ('tu', 'qichuang', '我六点起床。|Mình dậy lúc 6 giờ.', '你几点起床？|Bạn dậy lúc mấy giờ?'),
 ('tu', 'shuijiao', '你几点睡觉？|Bạn đi ngủ lúc mấy giờ?', '我九点睡觉。|Mình đi ngủ lúc 9 giờ.'),
 ('tu', 'wanshang', '晚上我十点睡觉。|Buổi tối mình ngủ lúc 10 giờ.', '今天晚上吃面条。|Tối nay ăn mì.'),
 ('mr', '早上 中午 晚上|zǎoshang zhōngwǔ wǎnshang|Các buổi trong ngày', ['zaoshang', 'zhongwu', 'wanshang']),
 ('thay', '你早上几点起床？||Bấm đồng hồ rồi nói cả câu', '你早上几点起床？', '我早上{}起床。|Mình dậy lúc {} sáng.', [('~6:00', '六点', '6 giờ'), ('~7:00', '七点', '7 giờ'), ('~8:00', '八点', '8 giờ')]),
 ('tu', 'dao', '三点到五点|từ 3 giờ đến 5 giờ', '星期一到星期五我去学校。|Từ thứ Hai đến thứ Sáu mình đi học.'),
 ('tu', 'ne', '我七点起床，你呢？|Mình dậy lúc 7 giờ, còn bạn?', '我爱喝牛奶，你呢？|Mình thích uống sữa, còn bạn?'),
 ('bk', 1, 'bk1', ['你早上几点起床？', '星期一到星期五我七点起床。', '星期六和星期天呢？', '星期六和星期天我十二点起床。'], '他星期六早上几点起床？|Thứ Bảy bạn ấy dậy lúc mấy giờ?', ['~12:00', '~7:00', '~9:00']),
 ('tu', 'yao', '你要喝什么？|Bạn muốn uống gì?', '我要喝水。|Mình muốn uống nước.|shui'),
 ('mr', '写字 — 看书|xiězì — kàn shū|Mở rộng: con muốn làm gì?', ['xie', 'kanshu']),
 ('thay', '你要做什么？||Chọn việc con muốn làm', '你要做什么？', '我要{}。|Con muốn {}.', [('kanshu', '看书', 'đọc sách'), ('xie', '写字', 'viết chữ'), ('shuijiao', '睡觉', 'đi ngủ'), ('dangao', '吃蛋糕', 'ăn bánh ga-tô')]),
 ('bk', 2, 'bk2', ['妈妈，今天晚上我可以不睡觉吗？', '你要做什么？', '我要看小鱼几点睡觉。'], '他要看什么？|Bạn ấy muốn xem gì?', ['yu', 'mao', 'niao']),
 ('truyen', '你怎么不起床？|Nǐ zěnme bù qǐ chuáng?|Truyện nhỏ: Sao bạn không dậy?', [('tr1', '妈妈，我要和朋友们出去玩！/去吧。'), ('tr2', '你们在哪儿？快出来玩吧！'), ('tr3', '大熊哥哥，你今天怎么不起床？'), ('tr4', '青蛙弟弟，你今天怎么不起床？'), ('tr5', '它们今天怎么都不起床？/冬天它们每天睡觉，不起床。')]),
 ('ve', '快快起床||Đọc theo nhịp', (3, 2.74, 56.14), [('day', '快快起床，快快起床，七点啦，七点啦。|Mau dậy thôi, mau dậy thôi, 7 giờ rồi.'), ('sang', '太阳已经很高，太阳已经很高。快起床，快起床！|Mặt trời lên cao rồi. Mau dậy, mau dậy!'), ('ngu', '快快睡觉，快快睡觉，九点啦，九点啦。|Mau ngủ thôi, mau ngủ thôi, 9 giờ rồi.'), ('toi', '月亮已经很高，月亮已经很高。快睡觉，快睡觉！|Mặt trăng lên cao rồi. Mau ngủ, mau ngủ!')])]
NOI = [('你早上几点起床？', '七点。|7 giờ.'), ('你要吃什么？|Bạn muốn ăn gì?', '我要吃米饭。|Mình muốn ăn cơm.'), ('我爱喝牛奶，你呢？', '我爱喝水。|Mình thích uống nước.')]
XEP = ['你 早上 几点 起床？|Buổi sáng bạn dậy lúc mấy giờ?', '我 晚上 九点 睡觉。|Buổi tối mình ngủ lúc 9 giờ.', '你 要 做 什么？|Con muốn làm gì?', '我 要 吃 蛋糕。|Mình muốn ăn bánh ga-tô.', '我 七点 起床， 你呢？|Mình dậy lúc 7 giờ, còn bạn?', '星期天 我 去 商店。|Chủ nhật mình đi cửa hàng.']
NOUN = ['qichuang', 'shuijiao', 'wanshang', 'zhongwu', 'kanshu', 'xie', 'zuo', 'shuohua', 'duibuqi', 'dangao', 'niunai', 'yu', 'mao', 'xuexiao']
TV = ['qichuang', 'shuijiao', 'zaoshang', 'wanshang', 'dao', 'ne', 'yao', 'keyi', 'zuo', 'shuohua', 'dian', 'jintian', 'mingtian', 'kanshu']
GAMES = ['chem', 'the', 'cau', 'nha']; DAI = ['hop', 'lohinh', 'dapnhanh']; MAT = ['dangao', 'niunai', 'mifan', 'pingguo']
NHA = ([['早上', 'zǎoshang', 'Buổi sáng'], ['晚上', 'wǎnshang', 'Buổi tối'], ['吃喝', 'chī hē', 'Đồ ăn, đồ uống'], ['动物', 'dòngwù', 'Con vật']], [['qichuang'], ['shuijiao'], ['mifan', 'niunai', 'dangao', 'mian'], ['mao', 'gou', 'yu', 'niao']])
KHAC = [(['zaoshang', 'wanshang', 'zhongwu', 'yu'], 3), (['qichuang', 'mao', 'shuijiao', 'kanshu'], 1), (['mifan', 'dangao', 'mian', 'x1'], 3), (['x1', 'x5', 'ne', 'x7'], 2)]
VIET = '早上晚'
NGHE = [('你几点睡觉？/我九点睡觉。|Bạn ngủ lúc mấy giờ?/Mình ngủ lúc 9 giờ.', ['~9:00', '~7:00', '~10:00']), ('你要喝什么？/我要喝牛奶。|Bạn muốn uống gì?/Mình muốn uống sữa.', ['niunai', 'shui', 'dangao']), ('你要做什么？/我要看书。|Con muốn làm gì?/Con muốn đọc sách.', ['kanshu', 'xie', 'shuijiao']), ('今天星期几？/今天星期六。|Hôm nay thứ mấy?/Hôm nay thứ Bảy.', ['@六', '@五', '@天'])]
THEO = [('day', '你早上几点起床？'), ('~7:00', '星期一到星期五我七点起床。'), ('ngu', '我九点睡觉。|Mình đi ngủ lúc 9 giờ.'), ('muon', '你要做什么？'), ('yu', '我要看小鱼几点睡觉。'), ('ne', '我七点起床，你呢？|Mình dậy lúc 7 giờ, còn bạn?')]
KHAU = [('day', '你早上几点起床？', '我早上六点起床。|Mình dậy lúc 6 giờ sáng.', '点'), ('ngu', '你晚上几点睡觉？|Buổi tối bạn ngủ lúc mấy giờ?', '我九点睡觉。|Mình đi ngủ lúc 9 giờ.', '点'), ('muon', '你要吃什么？', '我要吃蛋糕。|Mình muốn ăn bánh ga-tô.', '吃'), ('', '今天星期几？|Hôm nay thứ mấy?', '今天星期五。|Hôm nay thứ Sáu.', '星期'), ('niunai', '我爱喝牛奶，你呢？', '我爱喝水。', '喝|也')]
TEST = {'nghe': [('你明天几点去学校？/九点。', ['~6:00', '~9:00', '~12:00'], 1), ('今天晚上我们吃什么？/吃米饭，可以吗？', ['t2a', 't2b', 't2c'], 2), ('再见！/再见！我们星期四见。', ['t3a', 't3b', 't3c'], 1), ('爸爸，星期一我可以不去学校吗？/不可以。', ['t4a', 't4b', 't4c'], 1)],
 'tranh': (['dA', 'dB', 'dC', 'dD'], [('我晚上九点睡觉，你呢？/我十点多睡觉。|Buổi tối mình ngủ lúc 9 giờ, còn bạn?/Hơn 10 giờ mình ngủ.', 3), ('你要吃苹果吗？/不吃，谢谢！|Bạn muốn ăn táo không?/Mình không ăn, cảm ơn!', 1), ('你早上几点起床？/七点。|Buổi sáng bạn dậy lúc mấy giờ?/7 giờ.', 0), ('你星期几去中国？/星期二。|Thứ mấy bạn đi Trung Quốc?/Thứ Ba.', 2)])}
THEMNGHE = [('你早上吃什么？/我吃面条。|Buổi sáng bạn ăn gì?/Mình ăn mì.', ['mian', 'mifan', 'dangao']), ('现在几点？/七点，请起床！|Bây giờ mấy giờ?/7 giờ, mời con dậy!', ['~7:00', '~9:00', '~12:00']), ('妹妹在睡觉，请不要说话。|Em gái đang ngủ, xin đừng nói chuyện.', ['shuijiao', 'qichuang', 'kanshu'])]
HOP = [('Nhìn đồng hồ, trả lời', '~7:00', '你几点起床？', '我七点起床。', ''), ('Hỏi bạn một câu', '', 'Dùng từ 呢', '我爱喝水，你呢？', ''), ('Nói tiếng Trung', 'shuijiao', 'Em gái đang ngủ.', '妹妹在睡觉。', ''), ('Nói lễ phép', 'bai1', 'Xin phép ngồi vào ghế', '我可以坐这儿吗？', '')]
BTVN = 'làm Bài tập YCT 2 – Bài 2 và Bài test 2, quay video đọc hai bài khóa rồi nộp lên Google Classroom.'
