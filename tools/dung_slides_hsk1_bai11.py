"""HSK 1 · Bài 11 · 我读大学呢 — Giảng Đường (khung tools/hsk1_khung.py). Theo sách tr.078–085 (PDF 94–101) + ảnh PPT NXB."""
import os
os.environ['YY_KEY'] = '11'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk1_khung.py')).read())
REVIEW_TITLE = 'Ôn tập · 复习 Bài 9–10'
V = {
 '时候': ('shíhou', 'dt.', 'lúc, khi', 'shihou', [('日', 'Bộ nhật: mặt trời (时)'), ('亻', 'Bộ nhân đứng: người (候)')], [], ['你什么时候去学校？', '你什么时候下班？'], 'h-shihou.webp'),
 '饭店': ('fàndiàn', 'dt.', 'nhà hàng, khách sạn', 'fandian', [('饣', 'Bộ thực: ăn (饭)'), ('广', 'Bộ nghiễm: mái nhà (店)')], [], ['我们什么时候去饭店？', '那家饭店的菜很好吃。'], 'h-fandian.webp'),
 '知道': ('zhīdào', 'đgt.', 'biết, nhận ra', 'zhidao', [('矢', 'Bộ thỉ: mũi tên (知)'), ('辶', 'Bộ sước: bước đi (道)')], [], ['你知道饭店在哪儿吗？', '我不知道。'], 'h-zhidao.webp'),
 '正在': ('zhèngzài', 'phó.', 'đang (làm gì)', 'zhengzai', [('止', 'Bộ chỉ: dừng (正)'), ('土', 'Bộ thổ: đất (在)')], [], ['我正在上班。', '他正在吃饭呢。'], 'h-zhengzai.webp'),
 '找': ('zhǎo', 'đgt.', 'tìm, kiếm', 'zhao', [('扌', 'Bộ thủ: tay'), ('戈', 'Bộ qua: cây giáo')], [], ['你在哪儿？我正在找你呢。', '我正在找我的书。'], 'h-zhao.webp'),
 '开车': ('kāi chē', 'đgt.', 'lái xe (ô tô)', 'kaiche', [('廾', 'Bộ củng: hai tay (开)'), ('车', 'Bộ xa: xe')], [], ['爸爸会开车。', '他正在开车呢。'], 'h-kaiche.webp'),
 '车': ('chē', 'dt.', 'xe', 'che', [('车', 'Bộ xa: xe'), ('十', 'Bộ thập')], [], ['这是谁的车？', '我坐车去学校。'], 'h-che.webp'),
 '在': ('zài', 'phó.', 'đang', 'zai', [('土', 'Bộ thổ: đất'), ('丨', 'nét sổ')], [], ['你在做什么？', '妈妈在做饭呢。'], 'h-zai.webp'),
 '读': ('dú', 'đgt.', 'học, đọc', 'du', [('讠', 'Bộ ngôn: lời nói'), ('卖', 'mài (phần phải)')], [], ['你在读什么书？', '我喜欢读中文书。'], 'h-du.webp'),
 '大学': ('dàxué', 'dt.', 'đại học', 'daxue', [('大', 'Bộ đại: to'), ('子', 'Bộ tử: con (学)')], [], ['我姐姐在读大学。', '那个大学很漂亮。'], 'h-daxue.webp'),
 '大学生': ('dàxuéshēng', 'dt.', 'sinh viên', 'daxuesheng', [('大', 'Bộ đại: to'), ('生', 'shēng: sinh')], [], ['你是大学生吗？', '我哥哥是大学生。'], 'h-daxuesheng.webp'),
 '学': ('xué', 'đgt.', 'học', 'xue', [('⺍', 'phần trên'), ('子', 'Bộ tử: con')], [], ['你在学什么？', '我在学中文呢。'], 'h-xue.webp'),
 '医': ('yī', 'dt.', 'y, y học, y khoa', 'yi', [('匚', 'Bộ phương: hộp'), ('矢', 'Bộ thỉ: mũi tên')], [], ['我哥哥学医。', '她是学医的大学生。'], 'h-yi.webp'),
 '弟弟': ('dìdi', 'dt.', 'em trai', 'didi', [('弓', 'Bộ cung: cây cung'), ('丷', 'hai chấm')], [], ['我有一个弟弟。', '弟弟在外边玩呢。'], 'h-didi.webp'),
 '起床': ('qǐ chuáng', 'đgt.', 'thức dậy, ngủ dậy', 'qichuang', [('走', 'Bộ tẩu: chạy (起)'), ('广', 'Bộ nghiễm: mái nhà (床)')], [], ['你几点起床？', '弟弟还没起床呢。'], 'h-qichuang.webp'),
 '睡觉': ('shuì jiào', 'đgt.', 'ngủ', 'shuijiao', [('目', 'Bộ mục: mắt (睡)'), ('见', 'Bộ kiến: thấy (觉)')], [], ['我晚上十点睡觉。', '弟弟正在睡觉呢。'], 'h-shuijiao.webp'),
 '睡': ('shuì', 'đgt.', 'ngủ', 'shui', [('目', 'Bộ mục: mắt'), ('垂', 'chuí (gợi âm)')], [], ['他还在睡吗？', '你晚上几点睡？'], 'h-shui.webp'),
 '那里': ('nàlǐ', 'đt.', 'ở kia, chỗ đó', 'nali', [('阝', 'Bộ ấp: vùng đất (那)'), ('里', 'Bộ lý: làng (里)')], [], ['你的书在那里。', '那里有一家饭店。'], 'h-nali.webp'),
 '哪里': ('nǎlǐ', 'đt.', 'đâu, chỗ nào, nơi nào', 'nali3', [('口', 'Bộ khẩu: miệng (哪)'), ('里', 'Bộ lý: làng (里)')], [], ['你在哪里？', '你弟弟在哪里读大学？'], 'h-nali3.webp'),
 '昨天': ('zuótiān', 'dt.', 'hôm qua', 'zuotian', [('日', 'Bộ nhật: mặt trời (昨)'), ('大', 'Bộ đại: to (天)')], [], ['昨天我没去学校。', '昨天是星期几？'], 'h-zuotian.webp'),
 '问': ('wèn', 'đgt.', 'hỏi', 'wen', [('门', 'Bộ môn: cửa'), ('口', 'Bộ khẩu: miệng')], [], ['你想问什么？', '我去问老师。'], 'h-wen.webp'),
 '对': ('duì', 'giới.', 'với, đối với', 'dui', [('又', 'Bộ hựu: lại'), ('寸', 'Bộ thốn: tấc')], [], ['老师对我很好。', '爸爸妈妈对我非常好。'], 'h-dui.webp'),
 '说': ('shuō', 'đgt.', 'nói', 'shuo', [('讠', 'Bộ ngôn: lời nói'), ('兑', 'duì (phần phải)')], [], ['你说什么？', '他对我说，他不去。'], 'h-shuo.webp'),
 '要': ('yào', 'đtnn.', 'cần, muốn, phải', 'yao', [('覀', 'Bộ á (phần trên)'), ('女', 'Bộ nữ: phụ nữ')], [], ['我明天要去学校。', '你要买什么？'], 'h-yao.webp'),
 '小朋友': ('xiǎopéngyǒu', 'dt.', 'bạn nhỏ', 'xiaopengyou', [('小', 'Bộ tiểu: nhỏ'), ('月', 'Bộ nguyệt (朋)')], [], ['小朋友，你叫什么名字？', '小朋友们在外边玩呢。'], 'h-xiaopengyou.webp'),
}
SACH1 = ['时候', '饭店', '知道', '正在', '找', '开车', '车']; SACH2 = ['在', '读', '大学', '大学生', '学', '医']; SACH3 = ['弟弟', '起床', '睡觉', '睡', '那里', '哪里', '昨天', '问', '对', '说', '要', '小朋友']
for h in V: V_MEAN[h] = V[h][2]
kiem_vd(SACH1 + SACH2 + SACH3, ['小朋友们'])
K1 = [lo('王一飞', ['喂，李文，你什么时候', '能到饭店？'], ['A lô, Lý Văn à, khi nào', 'em có thể đến nhà hàng?'], 'k1-1'), lo('李文', ['还不知道，正在找呢。', '它是不是在超市后边？'], ['Em cũng chưa biết ạ, em đang tìm đây.', 'Nó có phải ở phía sau siêu thị không?'], 'k1-2'),
      lo('王一飞', ['是的。', '你开车没开车？'], ['Đúng rồi.', 'Em có lái xe không?'], 'k1-3'), lo('李文', '我没开车，坐车呢。', 'Em không lái xe, đang đi taxi đây.', 'k1-4')]
K2 = [lo('王一飞', '你还在读大学吗？', 'Em vẫn đang học đại học à?', 'k2-1'), lo('李文', ['对，我读大学呢，', '还是大学生。'], ['Đúng vậy, em đang học đại học,', 'vẫn đang là sinh viên.'], 'k2-2'), lo('王一飞', '你们学习忙不忙？', 'Các em học có bận không?', 'k2-3'),
      lo('李文', ['非常忙，我学医，', '我们的课很多。'], ['Bận lắm ạ, em học ngành y,', 'chúng em có rất nhiều môn học.'], 'k2-4')]
K3 = [lo('刘明', '弟弟起床没起床呢？', 'Em đã thức dậy chưa con?', 'k3-1'), lo('刘小雪', '没起床呢，还在睡觉。', 'Chưa thức dậy ạ, em vẫn còn đang ngủ.', 'k3-2'), lo('刘明', ['还睡呢？他今天', '去不去那里？'], ['Vẫn còn ngủ à? Hôm nay', 'em có đi đến đó không?'], 'k3-3'),
      lo('刘小雪', '去哪里？', 'Đi đâu ạ?', 'k3-4'), lo('刘明', '去超市。', 'Đi siêu thị.', 'k3-5'), lo('刘小雪', ['我昨天问他，他对我说，他不', '去，他今天要和小朋友玩。'], ['Hôm qua con hỏi em rồi. Em nói với con là', 'em không đi, hôm nay em muốn chơi với các bạn.'], 'k3-6')]
BK1 = ('在路上', 'Lý Văn đang tìm nhà hàng, Vương Nhất Phi gọi điện cho cậu ấy.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在饭店里', 'Vương Nhất Phi và Lý Văn gặp nhau, trò chuyện ở nhà hàng.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在家里', 'Sáng thứ Bảy, Lưu Minh nói chuyện với con gái trước khi đi làm.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
TEN = ('我读大学呢', 'Wǒ dú dàxué ne', 'Em đang học đại học')
out = [cover_hsk1('第十一课', TEN[0], 'Bài 11 · ' + TEN[2]), banner(B1, 11, *TEN, M + 'nhom-bia.webp')]
fit_titles(*out)
out.append(objectives(TEN[0], TEN[2], TEN[1], [('你去不去超市？', 'Câu hỏi chính phản'), ('他正在睡觉呢。', '“在 / 正在 / 呢”: hành động đang diễn ra'), ('我今天要学中文。', 'Động từ năng nguyện “要”: muốn, định'), ('你什么时候能到？', 'Hỏi thời gian, hoạt động đang làm')]))
V_MEAN.update({'衣服': 'quần áo', '便宜': 'rẻ', '水果': 'hoa quả', '学习': 'học tập', '电视': 'ti vi'})
out.append(noi5('Ôn tập · 复习 · Nối từ (Bài 9–10)', ['衣服', '便宜', '水果', '学习', '电视'], 111))
out.append(review_qa('你的手机多少钱？', '我的手机……块钱。', ('hong', 'yaoyao')))
out.append(review_qa('你的房间里有什么？', '我的房间里有……。', ('mac', 'yaoyao')))
out.append(guess([('开车', 'kāi chē'), ('睡觉', 'shuì jiào'), ('问', 'wèn'), ('饭店', 'fàndiàn'), ('找', 'zhǎo'), ('大学生', 'dàxuéshēng')],
                 [(3, M + 'ws-1.webp'), (5, M + 'ws-2.webp'), (0, M + 'ws-3.webp'), (4, M + 'ws-4.webp'), (2, M + 'ws-5.webp'), (1, M + 'ws-6.webp')]))
sau1 = {
 '时候': [mr_slide('Mở rộng · 时候', 'h-shihou.webp', [('什么时候', 'shénme shíhou', 'khi nào', '你什么时候去超市？'), ('……的时候', '… de shíhou', 'khi, lúc…', '吃饭的时候不看手机。')], note='S + 什么时候 + V？　·　V + 的时候')],
 '知道': [mr_slide('Mở rộng · 知道', 'h-zhidao.webp', [('不知道', 'bù zhīdào', 'không biết', '我不知道他在哪儿。'), ('知道不知道', 'zhīdào bu zhīdào', 'có biết không', '你知道不知道他的手机号？')], note='知道 (biết thông tin) ≠ 会 (biết làm) ≠ 认识 (quen)')],
 '车': [mr_slide('Mở rộng · 开车 · 坐车', 'h-che.webp', [('开车', 'kāi chē', 'lái xe', '我不会开车。'), ('坐车', 'zuò chē', 'đi xe (ngồi xe)', '我坐车去医院。'), ('出租车', 'chūzūchē', 'taxi', '我们坐出租车去吧。')], note='开 / 坐 + 车 + 去 + nơi chốn')],
}
gr1 = [np_('Câu hỏi chính phản', [('它是不是在超市后边？', ['是不是'], 'Nó có phải ở sau siêu thị không?'), ('你去没去学校？', ['去没去'], 'Bạn đã đi học chưa?'), ('这件衣服好看不好看？', ['好看不好看'], 'Chiếc áo này có đẹp không?')]),
       boxes('Ngữ pháp · 正反问', 'Đặt khẳng định và phủ định cạnh nhau để hỏi, KHÔNG thêm 吗.', [{'h': 'V 不 V', 'f': 'S + V + 不 + V + O？', 'm': 'hiện tại, tương lai, thói quen', 'ex': ['你去不去超市？', '你是不是学生？'], 'hl': ['去不去', '是不是']}, {'h': 'V 没 V', 'f': 'S + V + 没 + V + O？', 'm': 'việc đã qua (chưa?)', 'ex': ['你去没去书店？', '他起没起床？'], 'hl': ['去没去', '起没起床']},
                                                                      {'h': 'Adj 不 Adj', 'f': 'S + Adj + 不 + Adj？', 'm': 'tính từ chỉ dùng 不', 'ex': ['衣服贵不贵？', '你忙不忙？'], 'hl': ['贵不贵', '忙不忙']}], '✓ 你去不去？　✗ 你去不去吗？　·　有 → 有没有'),
       vd_slide('Ngữ pháp · 正反问 · 朗读对话', [('他在哪儿？你知道不知道？', ['知道不知道'], '— 我不知道。'), ('昨天你去没去书店？', ['去没去'], '— 我没去。 (昨天 zuótiān: hôm qua)'), ('这件衣服贵不贵？', ['贵不贵'], '— 不贵。')])]
out += bai_khoa(1, BK1, K1, (2,), SACH1, sau1, ['时候', '饭店', '知道', '找', '开车'], cuoi=gr1, hoi=[('饭店在哪儿？', '饭店在超市后边。'), ('李文开车没开车？', '他没开车，他坐车呢。')])
sau2 = {
 '在': [np_('在 / 正在 / 呢', [('你还在读大学吗？', ['在'], 'Bạn vẫn đang học đại học à? (读大学: học đại học)'), ('学生们正在上课呢。', ['正在', '呢'], 'Học sinh đang lên lớp.'), ('我们读书呢。', ['呢'], 'Chúng mình đang đọc sách.')]),
        boxes('Ngữ pháp · 时间副词“在/正在”', 'Hành động đang diễn ra hoặc tình huống đang tiếp diễn.', [{'h': '在 / 正在', 'f': 'S + 在 / 正在 + V', 'm': 'đang…', 'ex': ['妈妈在做饭。', '他正在开车。'], 'hl': ['在', '正在']}, {'h': '……呢', 'f': 'S + (在/正在) + V + 呢', 'm': 'đang… đấy', 'ex': ['他在看书呢。', '我们吃饭呢。'], 'hl': ['在', '呢']}, {'h': 'Phủ định', 'f': 'S + 没(有) + (在) + V', 'm': 'không phải đang…', 'ex': ['我没在看电视。', '我没买菜。'], 'hl': ['没在', '没']}], 'Hỏi: 你在做什么呢？ — 我在看电视呢。'),
        vd_slide('Ngữ pháp · 在/正在 · 朗读对话', [('你在做什么呢？', ['在', '呢'], '— 我正在看电视。'), ('我去看电影，你去不去？', ['去不去'], '— 我在学习呢，不想去。'), ('你在买菜吗？', ['在'], '— 我没买菜，买水果呢。')])],
 '读': [mr_slide('Mở rộng · 读', 'h-du.webp', [('读书', 'dú shū', 'đọc sách, đi học', '妹妹在读书呢。'), ('读大学', 'dú dàxué', 'học đại học', '姐姐在读大学。')], note='读 + 书 / 大学')],
 '学': [mr_slide('Mở rộng · 学 · 学习', 'h-xue.webp', [('学中文', 'xué Zhōngwén', 'học tiếng Trung', '我在学中文呢。'), ('学做饭', 'xué zuò fàn', 'học nấu ăn', '姐姐在学做饭。'), ('学习', 'xuéxí', 'học tập', '他学习很忙。')], note='学 + môn học / V')],
}
out += bai_khoa(2, BK2, K2, (), SACH2, sau2, ['读', '大学', '大学生', '学', '医'], chon=[('李文___读大学。', ['不', '没', '在'], 2), ('李文很忙，有很多___。', ['课', '书', '椅子'], 0)])
sau3 = {
 '睡': [mr_slide('Mở rộng · 起床 ⟷ 睡觉', 'h-shuijiao.webp', [('几点起床', 'jǐ diǎn qǐ chuáng', 'mấy giờ dậy', '你早上几点起床？'), ('几点睡觉', 'jǐ diǎn shuì jiào', 'mấy giờ ngủ', '你晚上几点睡觉？'), ('没起床', 'méi qǐ chuáng', 'chưa dậy', '弟弟还没起床呢。')], note='thời gian + 起床 / 睡觉')],
 '哪里': [mr_slide('Mở rộng · 这里 · 那里 · 哪里', 'h-nali3.webp', [('这里 = 这儿', 'zhèlǐ', 'ở đây', '我在这里。'), ('那里 = 那儿', 'nàlǐ', 'ở kia', '书店在那里。'), ('哪里 = 哪儿', 'nǎlǐ', 'ở đâu', '你想去哪里？')], note='这 / 那 / 哪 + 里 (儿)')],
 '昨天': [mr_slide('Mở rộng · 昨天 · 今天 · 明天', 'h-zuotian.webp', [('昨天', 'zuótiān', 'hôm qua', '昨天我没上课。'), ('今天', 'jīntiān', 'hôm nay', '今天我在家学习。'), ('明天', 'míngtiān', 'ngày mai', '明天你去不去？')], note='昨天 → 今天 → 明天')],
 '说': [mr_slide('Mở rộng · 对……说', 'h-shuo.webp', [('对我说', 'duì wǒ shuō', 'nói với tôi', '老师对我说：“你很好。”'), ('对……很好', 'duì… hěn hǎo', 'đối xử tốt với…', '姐姐对我很好。')], note='对 + ai + 说　·　对 + ai + 很好')],
 '要': [np_('“要”', [('他今天要和小朋友玩。', ['要'], 'Hôm nay cậu bé muốn chơi với các bạn nhỏ.'), ('妈妈要去超市。', ['要'], 'Mẹ định đi siêu thị.'), ('白家月要在家里学中文。', ['要'], 'Bạch Gia Nguyệt định học tiếng Trung ở nhà.')]),
        boxes('Ngữ pháp · 能愿动词“要”', '“要” đứng trước động từ: muốn hoặc có dự định làm việc gì.', [{'h': '要 ＋', 'f': 'S + 要 + V + O', 'm': 'muốn, định…', 'ex': ['我要买衣服。', '他明天要上班。'], 'hl': ['要']}, {'h': 'Phủ định', 'f': 'S + 不想 + V', 'm': 'không muốn… (không dùng 不要)', 'ex': ['我不想去。', '他不想吃饭。'], 'hl': ['不想']}, {'h': 'Hỏi', 'f': 'S + 要 + V + 吗？/ 什么？', 'm': '… không? / gì?', 'ex': ['你要去吗？', '你要做什么？'], 'hl': ['要', '吗']}], '想: muốn (mong muốn)　·　要: muốn, đã định làm')],
}
out += bai_khoa(3, BK3, K3, (3,), SACH3, sau3, ['弟弟', '起床', '睡觉', '昨天', '说'], chon=[('弟弟正在___。', ['玩', '起床', '睡觉'], 2), ('爸爸问姐姐，弟弟___超市。', ['在', '去', '去不去'], 2)], hoi=[('弟弟起床没起床？', '他没起床，还在睡觉。'), ('弟弟今天要做什么？', '他今天要和小朋友玩。')])
TH = 'Bài tập tổng hợp · 综合练习'
out.append(fill_multi(TH, '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['那里', '睡觉', '去不去', '要', '正在'], [['你', '去不去', '超市？'], ['她没在看电视，', '正在', '学习呢。'], ['弟弟：姐姐，我们去', '那里', '玩吧，好不好？　', '|', '姐姐：我不去，我', '要', '读书。'], ['妈妈：爸爸在做什么？　孩子：他在', '睡觉', '呢。']]))
out.append(pic_fill_ngang(TH, '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).', [('mt-1.webp', '我们', '正在买东西呢', '。'), ('mt-2.webp', '桌子上', '有没有', '书？'), ('mt-3.webp', '弟弟', '没', '睡觉，在学习呢，', '|', '他明天', '要上课', '。'), ('mt-4.webp', '她', '没在', '看电视，', '|', '', '她正在读书呢', '。')]))
LN = ('Luyện tập bài khóa', 'Luyện nói theo cặp')
out.append(pair_slide(*LN, 'Hai người một nhóm, gọi điện hỏi bạn đang ở đâu, làm gì:', '你在做什么？ / 你什么时候能到？', '你在做什么呢？——我正在学习呢。', 'Bạn đang làm gì đấy? — Mình đang học.'))
out.append(pair_slide(*LN, 'Hai người một nhóm, hội thoại theo tình huống thực tế:', 'Hỏi về việc học, dùng câu hỏi chính phản', '你学习忙不忙？——很忙，我的课很多。', 'Bạn học có bận không? — Bận lắm, mình có nhiều môn.'))
out.append(pair_slide('Luyện nói · 课堂活动', 'Hoạt động hai người', 'Lần lượt hỏi và trả lời về việc có làm hay không làm một việc:', '去不去 · 学不学 · 买不买 · 看不看', '你去不去吃午饭？——我不去，我在学习呢。', 'Bạn có đi ăn trưa không? — Mình không đi, mình đang học.'))
DOAN = [('大家好！我叫阮文安，我是大学生。我在读大学，我学医。我们的课非常多，我白天很忙。', 'Chào mọi người! Mình tên là Nguyễn Văn An, mình là sinh viên. Mình đang học đại học, mình học ngành y. Chúng mình có rất nhiều môn, ban ngày mình rất bận.'),
        ('我早上六点半起床，七点吃饭，八点上课。你们知道不知道我的大学在哪里？它在一家大医院后边，我坐车去学校。', 'Mình dậy lúc 6 rưỡi sáng, 7 giờ ăn, 8 giờ vào học. Các bạn có biết trường đại học của mình ở đâu không? Nó ở sau một bệnh viện lớn, mình đi xe đến trường.'),
        ('现在是晚上八点，我们家的人在做什么呢？爸爸正在看电视，妈妈在做饭，弟弟在睡觉呢。我没在看电视，我正在学中文呢。', 'Bây giờ là 8 giờ tối, người nhà mình đang làm gì nhỉ? Bố đang xem ti vi, mẹ đang nấu ăn, em trai đang ngủ. Mình không xem ti vi, mình đang học tiếng Trung.'),
        ('昨天朋友问我：“明天我们去看电影，你去不去？”我对他说：“我不去，明天我要在家学习。”你们在学什么？学习忙不忙？', 'Hôm qua bạn hỏi mình: “Ngày mai chúng mình đi xem phim, cậu có đi không?” Mình nói với bạn: “Mình không đi, mai mình phải học ở nhà.” Các bạn đang học gì? Học có bận không?')]
kiem_noi([z for z, _ in DOAN], ('阮文安',))
out += bai_noi('我是大学生 · Mình là sinh viên', 'Giới thiệu việc học và một buổi tối ở nhà em, khoảng 1 phút.', DOAN)
GR = 'Ngữ pháp · 语法 · '
out.append(fill_multi(GR + '在 · 没 · 要 · 不', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['在', '没', '要', '不'], [['你去', '不', '去书店？'], ['妈妈', '在', '做饭呢。'], ['昨天你去', '没', '去学校？'], ['我明天', '要', '和朋友去看电影。']], grammar=True))
out.append(order_slide(GR + '连词成句', [(['呢', '正在', '弟弟', '睡觉'], '弟弟正在睡觉呢。'), (['饭店', '你', '能到', '什么时候'], '你什么时候能到饭店？'), (['贵不贵', '衣服', '这件'], '这件衣服贵不贵？'), (['要', '他', '玩', '和小朋友', '今天'], '他今天要和小朋友玩。')]))
out.append(bo_thu([('说', '讠 + 兑', '→ shuō'), ('读', '讠 + 卖', '→ dú'), ('睡', '目 + 垂', '→ shuì'), ('看', '手 + 目', '→ kàn')], '讠  目', 'yánzìpáng · mùzìpáng', 'Các chữ có 讠 / 目 liên quan đến gì?', '讠: lời nói (说, 读, 请, 谁) · 目: mắt (睡, 看)'))
out.append(tap_viet([('车', 'chē', '开车', '他正在开车呢。'), ('问', 'wèn', '问老师', '我去问老师。'), ('说', 'shuō', '说什么', '你说什么？'), ('要', 'yào', '要去', '我明天要去学校。')]))
out.append(grid_slide('Từ vựng mở rộng · 交通 · Phương tiện', [('公交车', 'gōngjiāochē', 'xe buýt'), ('地铁', 'dìtiě', 'tàu điện ngầm'), ('自行车', 'zìxíngchē', 'xe đạp'), ('摩托车', 'mótuōchē', 'xe máy'), ('高铁', 'gāotiě', 'tàu cao tốc'), ('走路', 'zǒu lù', 'đi bộ')], 3, note='坐 + 公交车 / 地铁 + 去……'))
out.append(grid_slide('Từ vựng mở rộng · Hoạt động hằng ngày', [('刷牙', 'shuā yá', 'đánh răng'), ('洗澡', 'xǐ zǎo', 'tắm'), ('上网', 'shàng wǎng', 'lên mạng'), ('聊天', 'liáo tiān', 'trò chuyện'), ('考试', 'kǎoshì', 'thi'), ('做作业', 'zuò zuòyè', 'làm bài tập')], 3, note='S + 正在 + V + 呢'))
out += ket([SACH1, SACH2, SACH3], [], [('V + 不 / 没 + V？ · Adj + 不 + Adj？', '你去不去超市？'), ('S + 在 / 正在 + V + 呢', '弟弟正在睡觉呢。'), ('S + 要 + V', '他今天要和小朋友玩。')], ('Quay video kể tối nay mọi người trong nhà em đang làm gì', 'Hỏi một bạn 5 câu hỏi chính phản'), 12)
xong(out)
