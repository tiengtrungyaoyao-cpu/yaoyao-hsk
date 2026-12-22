"""HSK 1 · Bài 15 · 大兴机场见！ — Giảng Đường (khung tools/hsk1_khung.py). Theo sách tr.112–119 (PDF 128–135) + ảnh PPT NXB."""
import os
os.environ['YY_KEY'] = '15'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk1_khung.py')).read())
REVIEW_TITLE = 'Ôn tập · 复习 Bài 13–14'
V = {
 '爱': ('ài', 'đgt.', 'thích, yêu thích', 'ai', [('爫', 'Bộ trảo: móng'), ('友', 'yǒu: bạn')], [], ['你爱吃什么？', '我爱我的家。'], 'h-ai.webp'),
 '哪个': ('nǎge', 'đt.', 'cái nào, nào', 'nage', [('口', 'Bộ khẩu: miệng (哪)'), ('人', 'Bộ nhân: người (个)')], [], ['你要哪个？', '你爱看哪个电影？'], 'h-nage.webp'),
 '去年': ('qùnián', 'dt.', 'năm ngoái', 'qunian', [('土', 'Bộ thổ: đất (去)'), ('厶', 'Bộ khư (去)')], [], ['我去年去了中国。', '去年我女儿五岁。'], 'h-qunian.webp'),
 '男朋友': ('nánpéngyou', 'dt.', 'bạn trai, người yêu', 'nanpengyou', [('田', 'Bộ điền: ruộng (男)'), ('力', 'Bộ lực: sức (男)')], [], ['她男朋友是医生。', '你有男朋友吗？'], 'h-nanpengyou.webp'),
 '几': ('jǐ', 'số.', 'vài, mấy', 'ji', [('丿', 'nét phẩy'), ('乙', 'nét cong móc')], [], ['我买了几个面包。', '桌子上有几本书。'], 'h-ji.webp'),
 '年': ('nián', 'dt.', 'năm', 'nian', [('丿', 'nét phẩy'), ('干', 'gần giống chữ 干')], [], ['我学了一年汉语。', '你在这儿工作几年了？'], 'h-nian.webp'),
 '好玩儿': ('hǎowánr', 'tt.', 'vui, thích, thú vị', 'haowanr', [('女', 'Bộ nữ (好)'), ('王', 'Bộ ngọc: ngọc (玩)')], [], ['那儿非常好玩儿。', '这只小狗真好玩儿！'], 'h-haowanr.webp'),
 '西安': ("Xī'ān", 'dt.', 'Tây An', 'xian', [('覀', 'Bộ á (西)'), ('宀', 'Bộ miên: mái nhà (安)')], [], ['西安非常好玩儿。', '我想坐火车去西安。'], 'h-xian.webp'),
 '北京': ('Běijīng', 'dt.', 'Bắc Kinh', 'beijing', [('匕', 'Bộ chủy (北)'), ('亠', 'Bộ đầu (京)')], [], ['王老师是北京人。', '北京今天下雪了。'], 'h-beijing.webp'),
 '飞机': ('fēijī', 'dt.', 'máy bay', 'feiji', [('飞', 'Bộ phi: bay'), ('木', 'Bộ mộc: gỗ (机)')], [], ['我们坐飞机去北京。', '飞机几点到？'], 'h-feiji.webp'),
 '要': ('yào', 'đgt.', 'cần, mất (thời gian)', 'yao', [('覀', 'Bộ á (phần trên)'), ('女', 'Bộ nữ: phụ nữ')], [], ['去学校要十分钟。', '坐火车去要几天？'], 'h-yao.webp'),
 '小时': ('xiǎoshí', 'dt.', 'tiếng đồng hồ, giờ', 'xiaoshi', [('小', 'Bộ tiểu: nhỏ'), ('日', 'Bộ nhật: mặt trời (时)')], [], ['坐飞机要两个小时。', '我昨天学了三个小时。'], 'h-xiaoshi.webp'),
 '家人': ('jiārén', 'dt.', 'người nhà', 'jiaren', [('宀', 'Bộ miên: mái nhà (家)'), ('人', 'Bộ nhân: người')], [], ['我爱我的家人。', '我家人都在北京。'], 'h-jiaren.webp'),
 '时间': ('shíjiān', 'dt.', 'thời gian', 'shijian', [('日', 'Bộ nhật: mặt trời (时)'), ('门', 'Bộ môn: cửa (间)')], [], ['你今天有时间吗？', '对不起，我没有时间。'], 'h-shijian.webp'),
 '机场': ('jīchǎng', 'dt.', 'sân bay', 'jichang', [('木', 'Bộ mộc: gỗ (机)'), ('土', 'Bộ thổ: đất (场)')], [], ['请问，机场在哪儿？', '去机场要一个小时。'], 'h-jichang.webp'),
 '接': ('jiē', 'đgt.', 'đón, tiếp đón', 'jie', [('扌', 'Bộ thủ: tay'), ('女', 'Bộ nữ: phụ nữ')], [], ['爸爸去机场接妈妈。', '你可以来接我吗？'], 'h-jie.webp'),
 '住': ('zhù', 'đgt.', 'ở', 'zhu', [('亻', 'Bộ nhân đứng: người'), ('主', 'zhǔ (gợi âm)')], [], ['你住哪儿？', '我家人住在北京。'], 'h-zhu.webp'),
 '早': ('zǎo', 'tt.', 'sớm', 'zao', [('日', 'Bộ nhật: mặt trời'), ('十', 'Bộ thập')], [], ['现在还早，再坐一下吧。', '早上五点，太早了！'], 'h-zao.webp'),
 '那': ('nà', 'liên.', 'vậy thì, thế thì', 'na', [('阝', 'Bộ ấp: vùng đất'), ('二', 'nét ngang')], [], ['那我们明天见！', '你没有时间，那我去吧。'], 'h-na.webp'),
 '大兴机场': ('Dàxīng Jīchǎng', 'dt.', 'sân bay Đại Hưng', 'daxing', [('大', 'Bộ đại: to'), ('木', 'Bộ mộc: gỗ (机)')], [], ['大兴机场非常大。', '我们在大兴机场见。'], 'h-daxing.webp'),
}
SACH1 = ['爱', '哪个']; SACH2 = ['去年', '男朋友', '几', '年', '好玩儿', '西安', '北京']; SACH3 = ['飞机', '要', '小时', '家人', '时间', '机场', '接', '住', '早', '那', '大兴机场']
for h in V: V_MEAN[h] = V[h][2]
kiem_vd(SACH1 + SACH2 + SACH3)
K1 = [lo('李文', '你们爱吃哪个菜？', 'Các bạn thích món ăn nào?', 'k1-1'), lo('白家月', '我喜欢这个，也喜欢那个。', 'Mình thích món này, cũng thích món kia nữa.', 'k1-2'), lo('陈天中', '这些菜都好吃，还很好看。', 'Những món ăn này đều ngon, còn rất đẹp mắt nữa.', 'k1-3'),
      lo('李文', ['我爱吃中国菜，也喜欢做。', '大家多吃点儿。'], ['Mình thích ăn món Trung Quốc, cũng rất thích nấu nữa.', 'Mọi người ăn nhiều một chút nhé.'], 'k1-4')]
K2 = [lo('李文', '你们都想去哪儿？', 'Các bạn đều muốn đi đâu vậy?', 'k2-1'), lo('安妮', ['去年我和男朋友去了西安，', '今年我想去北京。'], ['Năm ngoái mình và bạn trai đã đi Tây An,', 'năm nay mình muốn đi Bắc Kinh.'], 'k2-2'),
      lo('白家月', ['前几年我去了西安，非常好玩儿。', '今年我也想去北京。'], ['Mấy năm trước mình đã đi Tây An, rất vui.', 'Năm nay mình cũng muốn đi Bắc Kinh.'], 'k2-3'), lo('李文', ['我和王老师都是北京人，', '北京非常漂亮。'], ['Mình và cô Vương đều là người Bắc Kinh,', 'Bắc Kinh rất đẹp.'], 'k2-4')]
K3 = [lo('王一飞', ['你们的飞机到北京', '要几个小时？'], ['Chuyến bay của các em đến Bắc Kinh', 'mất mấy tiếng?'], 'k3-1'), lo('白家月', '九个小时。', '9 tiếng ạ.', 'k3-2'),
      lo('王一飞', ['我家人都在北京，星期天我姐姐', '也有时间，她可以去机场接', '你们，你们也可以住我家。'], ['Người nhà cô đều ở Bắc Kinh, Chủ nhật chị gái cô', 'cũng có thời gian, chị ấy có thể đi sân bay đón', 'các em, các em cũng có thể ở nhà cô.'], 'k3-3'),
      lo('安妮', ['我们星期日早上八点到', '大兴机场，早不早？'], ['8 giờ sáng Chủ nhật chúng em đến', 'sân bay Đại Hưng, có sớm không cô?'], 'k3-4'), lo('王一飞', '不早。', 'Không sớm đâu.', 'k3-5'), lo('白家月', ['谢谢老师！那我们和您', '姐姐在大兴机场见！'], ['Cảm ơn cô ạ! Vậy chúng em hẹn gặp chị cô', 'ở sân bay Đại Hưng nhé!'], 'k3-6')]
BK1 = ('在李文家', 'Lý Văn mời các bạn thưởng thức món ăn Trung Quốc tại nhà mình.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('西安和北京', 'Mọi người vừa ăn vừa nói về kế hoạch kỳ nghỉ tại nhà Lý Văn.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('去北京', 'Bạch Gia Nguyệt, An Ni và cô Vương nói chuyện đi Bắc Kinh.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
TEN = ('大兴机场见！', 'Dàxīng Jīchǎng jiàn!', 'Hẹn gặp ở sân bay Đại Hưng!')
out = [cover_hsk1('第十五课', TEN[0], 'Bài 15 · ' + TEN[2]), banner(B1, 15, *TEN, M + 'nhom-bia.webp')]
fit_titles(*out)
out.append(objectives(TEN[0], TEN[2], TEN[1], [('今年我想去北京。', 'Nói ý định, kế hoạch đi du lịch'), ('我喜欢这个，也喜欢那个。', 'Câu ghép “……，还 / 也……”'), ('大家多吃点儿。', 'Cách mời khách của người Trung Quốc'), ('北京非常漂亮。', 'Biết về thủ đô Bắc Kinh')]))
V_MEAN.update({'火车': 'tàu hỏa', '听见': 'nghe thấy', '早饭': 'bữa sáng', '不要': 'đừng', '问题': 'câu hỏi'})
out.append(noi5('Ôn tập · 复习 · Nối từ (Bài 13–14)', ['火车', '问题', '不要', '早饭', '听见'], 151))
out.append(review_qa('你昨天做什么了？', '我昨天……了……。', ('hong', 'yaoyao')))
out.append(review_qa('你会写哪些汉字？', '我会写……。', ('mac', 'yaoyao')))
out.append(guess([('北京', 'Běijīng'), ('好玩儿', 'hǎowánr'), ('飞机', 'fēijī'), ('早饭', 'zǎofàn'), ('早', 'zǎo'), ('男朋友', 'nánpéngyou')],
                 [(1, M + 'ws-1.webp'), (0, M + 'ws-2.webp'), (3, M + 'ws-3.webp'), (4, M + 'ws-4.webp'), (2, M + 'ws-5.webp'), (5, M + 'ws-6.webp')]))
sau1 = {
 '爱': [mr_slide('Mở rộng · 爱', 'h-ai.webp', [('爱吃', 'ài chī', 'thích ăn', '弟弟爱吃鸡蛋。'), ('爱看书', 'ài kàn shū', 'thích đọc sách', '姐姐很爱看书。'), ('爱你', 'ài nǐ', 'yêu bạn', '妈妈，我爱您！')], note='爱 + V (thích làm)　·　爱 + người (yêu)')],
 '哪个': [mr_slide('Mở rộng · 这个 · 那个 · 哪个', 'h-nage.webp', [('这个', 'zhège', 'cái này', '这个很便宜。'), ('那个', 'nàge', 'cái kia', '那个有点儿贵。'), ('哪个', 'nǎge', 'cái nào', '你想买哪个？')], note='这 / 那 / 哪 + 个 (件, 本…) + N')],
}
gr1 = [np_('……，还/也……', [('我喜欢这个，也喜欢那个。', ['也'], 'Tôi thích cái này, cũng thích cái kia.'), ('王老师是北京人，李文也是北京人。', ['也'], 'Cô Vương là người Bắc Kinh, Lý Văn cũng vậy.'), ('我喜欢喝中国茶，还喜欢吃中国菜。', ['还'], 'Tôi thích uống trà, còn thích ăn món Trung Quốc.')]),
       boxes('Ngữ pháp · 并列复句“……，还/也……”', 'Nối hai câu ngang hàng nhau: …, cũng… / …, còn….', [{'h': '也: cũng', 'f': 'S + V1 + O1，也 + V2 + O2', 'm': 'một chủ ngữ', 'ex': ['我爱吃饺子，', '也爱吃包子。'], 'hl': ['也']}, {'h': '还: còn', 'f': 'S + V1 + O1，还 + V2 + O2', 'm': 'thêm một ý nữa', 'ex': ['我会说汉语，', '还会写汉字。'], 'hl': ['还']}, {'h': 'Hai chủ ngữ', 'f': 'S1 + V，S2 + 也 + V', 'm': 'chỉ dùng 也', 'ex': ['妈妈爱喝茶，', '爸爸也爱喝茶。'], 'hl': ['也']}], '✓ 他去，我也去。　✗ 他去，也我去。'),
       mr_slide('Mở rộng · 多吃点儿', 'nhom-k1.webp', [('多吃点儿', 'duō chī diǎnr', 'ăn nhiều một chút', '大家多吃点儿。'), ('多喝点儿', 'duō hē diǎnr', 'uống nhiều một chút', '你多喝点儿水吧。')], note='多 + V + 点儿: lời mời khách nhiệt tình')]
out += bai_khoa(1, BK1, K1, (), SACH1, sau1, ['爱', '哪个', '火车', '不要', '早饭'], cuoi=gr1, chon=[('李文问大家___吃哪个菜。', ['好', '爱', '不爱'], 1), ('李文说：“大家___。”', ['吃点儿', '少吃点儿', '多吃点儿'], 2)], hoi=[('白家月爱吃哪个菜？', '她喜欢这个，也喜欢那个。'), ('李文做饭好吃不好吃？', '好吃，还很好看。')])
sau2 = {
 '去年': [mr_slide('Mở rộng · 去年 · 今年 · 明年', 'h-qunian.webp', [('去年', 'qùnián', 'năm ngoái', '去年我在西安。'), ('今年', 'jīnnián', 'năm nay', '今年我学汉语。'), ('明年', 'míngnián', 'sang năm', '明年我要上大学。')], note='去年 → 今年 → 明年')],
 '年': [mr_slide('Mở rộng · 几年 · 前几年', 'h-nian.webp', [('一年', 'yì nián', 'một năm', '我学了一年汉语。'), ('几年', 'jǐ nián', 'mấy năm', '你学了几年汉语？'), ('前几年', 'qián jǐ nián', 'mấy năm trước', '前几年我在中国。')], note='số + 年 (không thêm 个)')],
 '好玩儿': [mr_slide('Mở rộng · 好 + V', 'h-haowanr.webp', [('好玩儿', 'hǎowánr', 'vui, thú vị', '西安非常好玩儿。'), ('好吃', 'hǎochī', 'ngon', '中国菜很好吃。'), ('好听', 'hǎotīng', 'hay (nghe)', '这个歌真好听！')], note='好 + 玩儿 / 吃 / 喝 / 看 / 听')],
}
out += bai_khoa(2, BK2, K2, (), SACH2, sau2, ['去年', '男朋友', '年', '好玩儿', '北京'], chon=[('安妮和她男朋友去年去了___。', ['西安', '北京', '学校'], 0), ('王老师和李文都是___。', ['西安人', '北京人', '哪里人'], 1)], hoi=[('安妮今年想去哪儿？', '她今年想去北京。'), ('前几年白家月去了哪儿？', '她去了西安。')])
sau3 = {
 '小时': [mr_slide('Mở rộng · 要 + thời gian', 'h-xiaoshi.webp', [('要几个小时', 'yào jǐ gè xiǎoshí', 'mất mấy tiếng', '坐飞机要几个小时？'), ('半个小时', 'bàn gè xiǎoshí', 'nửa tiếng', '去学校要半个小时。'), ('十分钟', 'shí fēnzhōng', 'mười phút', '去超市要十分钟。')], note='số + 个 + 小时　·　số + 分钟')],
 '时间': [mr_slide('Mở rộng · 有时间 · 没有时间', 'h-shijian.webp', [('有时间', 'yǒu shíjiān', 'có thời gian', '我明天有时间。'), ('没有时间', 'méiyǒu shíjiān', 'không có thời gian', '我今天没有时间。')], note='(没)有 + 时间 + V: 我没有时间看电影。')],
 '接': [mr_slide('Mở rộng · 接', 'h-jie.webp', [('接人', 'jiē rén', 'đón người', '他去机场接人。'), ('接孩子', 'jiē háizi', 'đón con', '妈妈去学校接孩子。'), ('来接我', 'lái jiē wǒ', 'đến đón tôi', '爸爸来接我了。')], note='去 / 来 + nơi chốn + 接 + người')],
 '住': [mr_slide('Mở rộng · 住', 'h-zhu.webp', [('住哪儿', 'zhù nǎr', 'ở đâu', '你家人住哪儿？'), ('住在……', 'zhù zài…', 'ở (nơi nào)', '他住在学校里。'), ('住几天', 'zhù jǐ tiān', 'ở mấy ngày', '你们想住几天？')], note='住 + (在) + nơi chốn　·　住 + số + 天 / 年')],
 '早': [mr_slide('Mở rộng · 早 ⟷ 晚', 'h-zao.webp', [('太早了', 'tài zǎo le', 'sớm quá', '五点起床，太早了！'), ('太晚了', 'tài wǎn le', 'muộn quá', '十二点了，太晚了。'), ('早点儿', 'zǎo diǎnr', 'sớm một chút', '明天早点儿来吧。')], note='早 / 晚 + 点儿 + V')],
}
out += bai_khoa(3, BK3, K3, (3,), SACH3, sau3, ['飞机', '小时', '时间', '机场', '接'], chon=[('白家月和安妮坐___去北京。', ['火车', '飞机', '出租车'], 1), ('王老师的___都在北京。', ['家人', '朋友', '学生'], 0)], hoi=[('大兴机场在哪儿？', '大兴机场在北京。'), ('王老师的姐姐可以去接她们吗？', '可以，她星期天有时间。')])
TH = 'Bài tập tổng hợp · 综合练习'
out.append(fill_multi(TH, '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['爱', '时间', '早不早', '都', '飞机'], [['这本书有15课，我们', '都', '学了。'], ['我的家人都', '爱', '喝茶。'], ['陈天中：我们明天晚上六点到，你觉得', '早不早', '？', '|', '李文：不早。'], ['王一飞：她们想坐', '飞机', '去北京，你们呢？', '|', '陈天中：我们没有', '时间', '，不能出去玩。']]))
out.append(pic_fill_ngang(TH, '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).', [('mt-1.webp', '我爱吃面包，', '也爱吃包子', '。'), ('mt-2.webp', '去年我去', '了北京', '。'), ('mt-3.webp', '王一飞的姐姐', '在机场接我们', '。'), ('mt-4.webp', '王老师是', '北京', '人，', '|', '她', '家人也都在北京', '。')]))
LN = ('Luyện tập bài khóa', 'Luyện nói theo cặp')
out.append(pair_slide(*LN, 'Hai người một nhóm, hỏi bạn năm ngoái đã đi đâu, năm nay muốn đi đâu:', '你去年去了哪儿？ / 今年想去哪儿？', '今年你想去哪儿？——我想去西安，还想去北京。', 'Năm nay bạn muốn đi đâu? — Mình muốn đi Tây An, còn muốn đi Bắc Kinh.'))
out.append(pair_slide(*LN, 'Hai người một nhóm, hỏi đi lại mất bao lâu:', '去……要几个小时？ / 你怎么去？', '你坐飞机去要几个小时？——要四个小时。', 'Bạn đi máy bay mất mấy tiếng? — Mất bốn tiếng.'))
out.append(pair_slide('Luyện nói · 课堂活动', 'Đóng vai · 角色扮演', 'Ba người một nhóm: Lý Văn mời Trần Thiên Trung, Bạch Gia Nguyệt đến nhà cùng nấu món Trung Quốc:', '有时间吗？ · 来我家吧。', '你们星期六有时间吗？——有，我也有时间。', 'Thứ Bảy các bạn có thời gian không? — Có, mình cũng có.'))
DOAN = [('大家好！我叫阮文安，是一个大学生。我爱学汉语，也爱吃中国菜。', 'Chào mọi người! Mình tên là Nguyễn Văn An, là sinh viên. Mình thích học tiếng Trung, cũng thích ăn món Trung Quốc.'),
        ('去年我和家人坐飞机去了西安，要四个小时。西安非常好玩儿，那儿的面条儿很好吃，也不贵。我们在西安住了五天，买了很多东西。', 'Năm ngoái mình và gia đình đi máy bay đến Tây An, mất bốn tiếng. Tây An rất vui, mì ở đó rất ngon, cũng không đắt. Chúng mình ở Tây An năm ngày, mua rất nhiều đồ.'),
        ('今年我想去北京，还想看一下大兴机场。我有一个中国朋友，他家人都住在北京。他对我说：“你来吧，我去机场接你，你可以住我家。”', 'Năm nay mình muốn đi Bắc Kinh, còn muốn ngắm sân bay Đại Hưng. Mình có một người bạn Trung Quốc, người nhà bạn ấy đều ở Bắc Kinh. Bạn ấy nói với mình: “Cậu đến đi, mình ra sân bay đón, cậu có thể ở nhà mình.”'),
        ('太好了！那我们大兴机场见！你们今年有时间吗？想去哪儿？', 'Tuyệt quá! Vậy hẹn gặp ở sân bay Đại Hưng! Năm nay các bạn có thời gian không? Muốn đi đâu?')]
kiem_noi([z for z, _ in DOAN], ('阮文安',))
out += bai_noi('我想去北京 · Mình muốn đi Bắc Kinh', 'Nói về một chuyến đi và nơi em muốn đến, khoảng 1 phút.', DOAN)
GR = 'Ngữ pháp · 语法 · '
out.append(fill_multi(GR + '还 · 也 · 要', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['还', '也', '要', '那', '几'], [['姐姐会说汉语，妹妹', '也', '会说汉语。'], ['我想去北京，', '还', '想去西安。'], ['去机场', '要', '半个小时。'], ['我去年买了', '几', '件衣服。'], ['你有时间？', '那', '我们去看电影吧！']], grammar=True))
out.append(order_slide(GR + '连词成句', [(['北京', '去', '我今年', '想'], '我今年想去北京。'), (['一个', '机场', '小时', '要', '去'], '去机场要一个小时。'), (['接', '去机场', '姐姐', '你们', '可以'], '姐姐可以去机场接你们。'), (['都', '他家人', '北京', '住在'], '他家人都住在北京。')]))
out.append(bo_thu([('机', '木 + 几', '→ jī'), ('杯', '木 + 不', '→ bēi'), ('接', '扌 + 妾', '→ jiē'), ('打', '扌 + 丁', '→ dǎ')], '木  扌', 'mùzìpáng · tíshǒupáng', 'Các chữ có 木 / 扌 liên quan đến gì?', '木: cây, gỗ (机, 杯, 椅) · 扌: hành động của tay (接, 打, 找)'))
out.append(tap_viet([('飞', 'fēi', '飞机', '我坐飞机去。'), ('年', 'nián', '去年', '去年我去了北京。'), ('住', 'zhù', '住在', '你住在哪儿？'), ('早', 'zǎo', '太早了', '现在太早了。')]))
out.append(grid_slide('Từ vựng mở rộng · Đi du lịch', [('机票', 'jīpiào', 'vé máy bay'), ('车站', 'chēzhàn', 'bến xe, nhà ga'), ('船', 'chuán', 'tàu thủy'), ('打车', 'dǎ chē', 'bắt taxi'), ('堵车', 'dǔ chē', 'tắc đường'), ('洗手间', 'xǐshǒujiān', 'nhà vệ sinh')], 3, note='请问，车站 / 洗手间在哪儿？'))
out.append(grid_slide('Từ vựng mở rộng · Thành phố, danh thắng', [('上海', 'Shànghǎi', 'Thượng Hải'), ('广州', 'Guǎngzhōu', 'Quảng Châu'), ('长城', 'Chángchéng', 'Trường Thành'), ('天安门', "Tiān'ānmén", 'Thiên An Môn'), ('河内', 'Hénèi', 'Hà Nội'), ('胡志明市', 'Húzhìmíng Shì', 'TP. Hồ Chí Minh')], 3, note='我想去……，还想去……。'))
out += ket([SACH1, SACH2, SACH3], [], [('S + V1，也 / 还 + V2', '我喜欢这个，也喜欢那个。'), ('S1 + V，S2 + 也 + V', '王老师是北京人，李文也是北京人。'), ('要 + số + 个 + 小时', '坐飞机要九个小时。')], ('Quay video nói về nơi em muốn đi năm nay', 'Ôn lại 15 bài, chọn 10 câu em thích nhất đọc cho bạn nghe'), 'Chúc mừng cả lớp đã học xong 15 bài của HSK 1!')
xong(out)
