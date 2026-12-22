"""HSK 1 · Bài 13 · 请给我一杯茶 — Giảng Đường (khung tools/hsk1_khung.py). Theo sách tr.095–102 (PDF 111–118) + ảnh PPT NXB."""
import os
os.environ['YY_KEY'] = '13'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk1_khung.py')).read())
REVIEW_TITLE = 'Ôn tập · 复习 Bài 11–12'
V = {
 '可以': ('kěyǐ', 'đtnn.', 'có thể, được', 'keyi', [('口', 'Bộ khẩu: miệng (可)'), ('人', 'Bộ nhân: người (以)')], [], ['我可以看你的书吗？', '你可以坐车去。'], 'h-keyi.webp'),
 '再': ('zài', 'phó.', 'lại, thêm lần nữa', 'zai', [('一', 'nét ngang'), ('冂', 'Bộ quynh')], [], ['我想再看一个电影。', '你明天可以再来。'], 'h-zai.webp'),
 '问题': ('wèntí', 'dt.', 'câu hỏi, vấn đề', 'wenti', [('门', 'Bộ môn: cửa (问)'), ('页', 'Bộ hiệt: đầu (题)')], [], ['我有一个问题。', '你有什么问题？'], 'h-wenti.webp'),
 '卖': ('mài', 'đgt.', 'bán', 'mai', [('十', 'Bộ thập'), ('买', 'mǎi: mua')], [], ['这家店卖水果。', '那儿卖不卖衣服？'], 'h-mai.webp'),
 '打电话': ('dǎ diànhuà', 'đgt.', 'gọi điện thoại', 'dadianhua', [('扌', 'Bộ thủ: tay (打)'), ('讠', 'Bộ ngôn: lời nói (话)')], [], ['妈妈在打电话呢。', '你在这儿可以打电话。'], 'h-dadianhua.webp'),
 '一下': ('yíxià', 'sl.', 'một chút, thử (sau động từ)', 'yixia', [('一', 'nét ngang'), ('卜', 'Bộ bốc (下)')], [], ['你看一下吧。', '你可以去问一下老师。'], 'h-yixia.webp'),
 '服务员': ('fúwùyuán', 'dt.', 'nhân viên phục vụ', 'fuwuyuan', [('月', 'Bộ nguyệt (服)'), ('力', 'Bộ lực: sức (务)')], [], ['她是饭店的服务员。', '我们问一下服务员吧。'], 'h-fuwuyuan.webp'),
 '女士': ('nǚshì', 'dt.', 'bà, cô, quý bà, quý cô', 'nvshi', [('女', 'Bộ nữ: phụ nữ'), ('士', 'Bộ sĩ')], [], ['女士，您好！', '女士，您想买什么？'], 'h-nvshi.webp'),
 '请': ('qǐng', 'đgt.', 'mời, xin, hãy', 'qing', [('讠', 'Bộ ngôn: lời nói'), ('青', 'qīng (gợi âm)')], [], ['老师，请喝水。', '请问，医院在哪儿？'], 'h-qing.webp'),
 '坐': ('zuò', 'đgt.', 'ngồi', 'zuo', [('人', 'Bộ nhân: hai người'), ('土', 'Bộ thổ: đất')], [], ['女士，请坐！', '我可以坐这儿吗？'], 'h-zuo.webp'),
 '给': ('gěi', 'đgt.', 'đưa cho, cho', 'gei', [('纟', 'Bộ mịch: sợi tơ'), ('合', 'hé: hợp')], [], ['妈妈给我一本书。', '请给我一点儿水。'], 'h-gei.webp'),
 '杯': ('bēi', 'dt.', 'ly, cốc, tách', 'bei', [('木', 'Bộ mộc: gỗ'), ('不', 'bù (phần phải)')], [], ['请给我一杯水。', '我想喝一杯牛奶。'], 'h-bei.webp'),
 '要': ('yào', 'đgt.', 'cần, muốn (gọi món)', 'yao', [('覀', 'Bộ á (phần trên)'), ('女', 'Bộ nữ: phụ nữ')], [], ['女士，您要什么？', '我要一杯热水。'], 'h-yao.webp'),
 '早饭': ('zǎofàn', 'dt.', 'bữa sáng', 'zaofan', [('日', 'Bộ nhật: mặt trời (早)'), ('饣', 'Bộ thực: ăn (饭)')], [], ['你吃早饭了吗？', '我早上七点吃早饭。'], 'h-zaofan.webp'),
 '这个': ('zhège', 'đt.', 'cái này', 'zhege', [('辶', 'Bộ sước: bước đi (这)'), ('人', 'Bộ nhân: người (个)')], [], ['这个多少钱？', '我要这个，不要那个。'], 'h-zhege.webp'),
 '面包': ('miànbāo', 'dt.', 'bánh mì', 'mianbao', [('面', 'Bộ diện: mặt, bột mì'), ('勹', 'Bộ bao: bọc (包)')], [], ['我要两个面包。', '这个面包很好吃。'], 'h-mianbao.webp'),
 '鸡蛋': ('jīdàn', 'dt.', 'trứng gà', 'jidan', [('鸟', 'Bộ điểu: chim (鸡)'), ('虫', 'Bộ trùng: sâu (蛋)')], [], ['我早饭吃鸡蛋和面包。', '请给我一个鸡蛋。'], 'h-jidan.webp'),
 '先生': ('xiānsheng', 'dt.', 'anh, ông, quý ông', 'xiansheng', [('儿', 'Bộ nhi (先)'), ('生', 'Bộ sinh')], [], ['先生，您要什么？', '王先生在公司工作。'], 'h-xiansheng.webp'),
 '一半': ('yíbàn', 'số.', 'một nửa', 'yiban', [('一', 'nét ngang'), ('丷', 'hai chấm (半)')], [], ['面包太大了，我吃一半。', '请给我一半。'], 'h-yiban.webp'),
 '茶': ('chá', 'dt.', 'trà, chè', 'cha', [('艹', 'Bộ thảo: cỏ'), ('木', 'Bộ mộc: cây')], [], ['您喜欢喝茶吗？', '先生，请喝茶。'], 'h-cha.webp'),
}
SACH1 = ['可以', '再', '问题', '卖', '打电话', '一下']; SACH2 = ['服务员', '女士', '请', '坐', '给', '杯', '要', '早饭', '这个', '面包', '鸡蛋']; SACH3 = ['先生', '一半', '茶']
for h in V: V_MEAN[h] = V[h][2]
kiem_vd(SACH1 + SACH2 + SACH3)
K1 = [lo('白家月', ['王老师，我可以再问', '您一个问题吗？'], ['Thưa cô Vương, em có thể hỏi thêm', 'cô một câu nữa không ạ?'], 'k1-1'), lo('王一飞', '可以。你有什么问题？', 'Được chứ. Em có vấn đề gì nào?', 'k1-2'), lo('白家月', '那个小店卖不卖手机？', 'Cửa hàng nhỏ kia có bán điện thoại di động không ạ?', 'k1-3'), lo('王一飞', ['我不知道。', '你可以打电话问一下。'], ['Cô không biết.', 'Em có thể gọi điện thoại hỏi xem.'], 'k1-4')]
K2 = [lo('服务员', '女士，请坐！您喝什么？', 'Mời cô ngồi! Cô uống gì ạ?', 'k2-1'), lo('王一雪', ['我看一下。', '请给我一杯牛奶。'], ['Để tôi xem một chút.', 'Cho tôi một cốc sữa.'], 'k2-2'), lo('服务员', '好的。您还要什么？', 'Vâng. Cô còn dùng thêm gì nữa không?', 'k2-3'), lo('王一雪', ['我还没吃早饭，', '再要这个面包和鸡蛋吧。'], ['Tôi vẫn chưa ăn sáng,', 'cho tôi cái bánh mì này và trứng nhé.'], 'k2-4')]
K3 = [lo('服务员', '先生，请坐！您要什么？', 'Mời anh ngồi! Anh cần gì ạ?', 'k3-1'), lo('刘明', '我要一斤饺子。', 'Cho tôi một cân sủi cảo.', 'k3-2'), lo('服务员', '好的。一斤饺子四十个。', 'Vâng ạ. Một cân sủi cảo có 40 cái.', 'k3-3'),
      lo('刘明', '四十个太多了，我要一半吧。', '40 cái thì nhiều quá, tôi lấy nửa cân thôi nhé.', 'k3-4'), lo('服务员', '半斤二十个。您想喝什么？', 'Nửa cân là 20 cái. Anh muốn uống gì không ạ?', 'k3-5'), lo('刘明', '请给我一杯茶吧。', 'Cho tôi một cốc trà nhé.', 'k3-6')]
BK1 = ('下课后', 'Sau khi tan học, Bạch Gia Nguyệt hỏi bài cô Vương ở trong lớp.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('吃早饭', 'Vương Nhất Tuyết muốn ăn sáng ở trong quán cà phê.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在饭店里', 'Lưu Minh đang gọi món ăn ở nhà hàng.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
TEN = ('请给我一杯茶', 'Qǐng gěi wǒ yì bēi chá', 'Cho tôi một cốc trà')
out = [cover_hsk1('第十三课', TEN[0], 'Bài 13 · ' + TEN[2]), banner(B1, 13, *TEN, M + 'nhom-bia.webp')]
fit_titles(*out)
out.append(objectives(TEN[0], TEN[2], TEN[1], [('我可以问一个问题吗？', 'Động từ năng nguyện “可以”'), ('你看一下吧。', 'Cấu trúc động từ + “一下”'), ('请给我一杯茶。', 'Câu có hai tân ngữ (1): 给, 问'), ('您要什么？', 'Các mẫu câu gọi đồ ăn, đồ uống')]))
V_MEAN.update({'天气': 'thời tiết', '生病': 'ốm, bị ốm', '喝': 'uống', '知道': 'biết', '公司': 'công ty'})
out.append(noi5('Ôn tập · 复习 · Nối từ (Bài 11–12)', ['天气', '知道', '喝', '生病', '公司'], 131))
out.append(review_qa('今天天气怎么样？', '今天……。', ('hong', 'yaoyao')))
out.append(review_qa('你昨天去没去学校？', '我昨天……。', ('mac', 'yaoyao')))
out.append(guess([('面包', 'miànbāo'), ('说', 'shuō'), ('给', 'gěi'), ('茶', 'chá'), ('一半', 'yíbàn'), ('请', 'qǐng')],
                 [(2, M + 'ws-1.webp'), (0, M + 'ws-2.webp'), (5, M + 'ws-3.webp'), (1, M + 'ws-4.webp'), (3, M + 'ws-5.webp'), (4, M + 'ws-6.webp')]))
sau1 = {
 '再': [mr_slide('Mở rộng · 再', 'h-zai.webp', [('再说一个', 'zài shuō yí gè', 'nói thêm một cái', '你可以再说一个吗？'), ('再来', 'zài lái', 'lại đến', '你明天再来吧。'), ('再吃一点儿', 'zài chī yìdiǎnr', 'ăn thêm một ít', '你再吃一点儿吧。')], note='再 + V + (số lượng)')],
 '问题': [mr_slide('Mở rộng · 问题', 'h-wenti.webp', [('有问题', 'yǒu wèntí', 'có câu hỏi', '老师，我有问题。'), ('没问题', 'méi wèntí', 'không vấn đề gì', '可以，没问题！'), ('问问题', 'wèn wèntí', 'hỏi (đặt câu hỏi)', '学生在问问题呢。')], note='有 / 没 / 问 + 问题')],
 '卖': [mr_slide('Mở rộng · 买 ⟷ 卖', 'h-mai.webp', [('买', 'mǎi', 'mua', '我去商店买衣服。'), ('卖', 'mài', 'bán', '那家店卖衣服。'), ('怎么卖', 'zěnme mài', 'bán thế nào', '苹果怎么卖？')], note='买 mǎi (mua)　·　卖 mài (bán, có 十 ở trên)')],
}
gr1 = [np_('可以', [('我可以再问您一个问题吗？', ['可以'], 'Em có thể hỏi cô thêm một câu nữa không?'), ('你们可以看这本书。', ['可以'], 'Các em có thể đọc quyển sách này.'), ('我可以坐这儿吗？——可以。', ['可以'], 'Tôi ngồi đây được không? — Được. (坐: ngồi)')]),
       boxes('Ngữ pháp · 能愿动词“可以”', '“可以” đứng trước động từ: có thể, được phép.', [{'h': 'Khẳng định', 'f': 'S + 可以 + V', 'm': 'có thể, được', 'ex': ['你可以坐车去。', '你可以打电话。'], 'hl': ['可以']}, {'h': 'Hỏi xin phép', 'f': 'S + 可以 + V + 吗？', 'm': 'được không?', 'ex': ['我可以看一下吗？', '可以回家了吗？'], 'hl': ['可以', '吗']}, {'h': 'Phủ định', 'f': 'S + 不可以 / 不能 + V', 'm': 'không được', 'ex': ['这儿不可以打电话。', '上课不能睡觉。'], 'hl': ['不可以', '不能']}], 'Trả lời: 可以。/ 不可以。　·　会: biết làm (đã học)　·　可以: được phép'),
       np_('V + 一下', [('你可以打电话问一下。', ['问一下'], 'Em có thể gọi điện hỏi xem.'), ('请休息一下。', ['休息一下'], 'Mời nghỉ một chút. (请: mời)'), ('你看一下吧。', ['看一下'], 'Bạn xem thử đi.')]),
       boxes('Ngữ pháp · 动词 + 一下', 'Làm một lần hoặc làm thử, thời gian ngắn; nghe lịch sự hơn.', [{'h': 'Cơ bản', 'f': 'V + 一下', 'm': 'một chút, thử', 'ex': ['你看一下。', '我想一下。'], 'hl': ['一下']}, {'h': 'Có tân ngữ', 'f': 'V + 一下 + O', 'm': '一下 ngay sau động từ', 'ex': ['我问一下老师。', '看一下这本书。'], 'hl': ['一下']}, {'h': 'So sánh', 'f': 'V + 一下 ≈ V + V', 'm': 'nghĩa gần giống nhau', 'ex': ['我看一下。', '我看看。'], 'hl': ['看一下', '看看']}], '✓ 你可以看一下这本书。　✗ 你可以一下看这本书。')]
out += bai_khoa(1, BK1, K1, (), SACH1, sau1, ['可以', '问题', '卖', '打电话', '一下'], cuoi=gr1, chon=[('白家月想再问王老师___。', ['一个问题', '两个问题', '这个问题'], 0), ('王老师___那里卖不卖手机。', ['知道', '不知道', '也想知道'], 1)], hoi=[('白家月还有什么问题？', '那个小店卖不卖手机？'), ('王老师对白家月说什么了？', '你可以打电话问一下。')])
sau2 = {
 '请': [mr_slide('Mở rộng · 请', 'h-qing.webp', [('请问', 'qǐngwèn', 'xin hỏi', '请问，书店在哪儿？'), ('请看', 'qǐng kàn', 'mời xem', '请看一下这本书。'), ('请喝水', 'qǐng hē shuǐ', 'mời uống nước', '女士，请喝水。')], note='请 + V: lời mời, lời nhờ lịch sự')],
 '坐': [mr_slide('Mở rộng · 坐', 'h-zuo.webp', [('请坐', 'qǐng zuò', 'mời ngồi', '老师，请坐！'), ('坐这儿', 'zuò zhèr', 'ngồi đây', '你可以坐这儿。'), ('坐车', 'zuò chē', 'đi xe', '我坐车去上班。')], note='坐 + 这儿 / 那儿 / 椅子上　·　坐 + 车')],
 '杯': [mr_slide('Mở rộng · 杯 · 杯子', 'h-bei.webp', [('一杯水', 'yì bēi shuǐ', 'một cốc nước', '请给我一杯水。'), ('两杯牛奶', 'liǎng bēi niúnǎi', 'hai cốc sữa', '我想买两杯牛奶。'), ('一个杯子', 'yí gè bēizi', 'một cái cốc', '桌子上有一个杯子。')], note='số + 杯 + đồ uống')],
 '要': [mr_slide('Mở rộng · 要 (gọi món)', 'h-yao.webp', [('要 + N', 'yào', 'cần, lấy (món)', '我要一杯牛奶。'), ('要 + V', 'yào', 'muốn làm', '我要喝牛奶。'), ('还要', 'hái yào', 'còn cần thêm', '您还要什么？')], note='您要什么？— 我要 + số lượng + món')],
 '早饭': [mr_slide('Mở rộng · 早饭 · 午饭 · 晚饭', 'h-zaofan.webp', [('早饭', 'zǎofàn', 'bữa sáng', '我没吃早饭。'), ('午饭', 'wǔfàn', 'bữa trưa', '我们去吃午饭吧。'), ('晚饭', 'wǎnfàn', 'bữa tối', '妈妈在做晚饭呢。')], note='吃 / 做 + 早饭 / 午饭 / 晚饭')],
}
gr2 = [np_('Câu có hai tân ngữ', [('请给我一杯牛奶。', ['给', '我', '一杯牛奶'], 'Cho tôi một cốc sữa.'), ('白家月给安妮一个苹果。', ['给', '安妮', '一个苹果'], 'Bạch Gia Nguyệt đưa An Ni một quả táo.'), ('我问老师两个问题。', ['问', '老师', '两个问题'], 'Tôi hỏi cô giáo hai câu hỏi.')]),
       boxes('Ngữ pháp · 双宾语句 (1)', 'Một động từ mang hai tân ngữ: chỉ NGƯỜI đứng trước, chỉ VẬT / VIỆC đứng sau.', [{'h': '给', 'f': 'S + 给 + người + vật', 'm': 'đưa, cho ai cái gì', 'ex': ['妈妈给我一本书。', '给我两个面包。'], 'hl': ['给']}, {'h': '问', 'f': 'S + 问 + người + việc', 'm': 'hỏi ai điều gì', 'ex': ['我问你一个问题。', '他问老师问题。'], 'hl': ['问']}, {'h': 'Lịch sự', 'f': '请 + 给 + 我 + vật', 'm': 'xin cho tôi…', 'ex': ['请给我一杯水。', '请给我这个。'], 'hl': ['请', '给']}], '✓ 请给我一杯水。　✗ 请给一杯水我。')]
out += bai_khoa(2, BK2, K2, (), SACH2, sau2, ['服务员', '早饭', '给', '面包', '鸡蛋'], cuoi=gr2, chon=[('王一雪要喝___。', ['水', '茶', '牛奶'], 2), ('王一雪还想吃___。', ['包子', '面条儿', '面包和鸡蛋'], 2)], hoi=[('服务员问王一雪什么问题了？', '您喝什么？您还要什么？'), ('王一雪吃早饭了吗？', '她还没吃早饭。')])
sau3 = {
 '先生': [mr_slide('Mở rộng · 先生 · 女士', 'h-xiansheng.webp', [('王先生', 'Wáng xiānsheng', 'ông Vương', '王先生，您请坐。'), ('李女士', 'Lǐ nǚshì', 'bà Lý', '李女士，您好！')], note='họ + 先生 / 女士')],
 '一半': [mr_slide('Mở rộng · 半 · 一半', 'h-yiban.webp', [('半斤', 'bàn jīn', 'nửa cân (250 g)', '我要半斤饺子。'), ('半天', 'bàntiān', 'nửa ngày', '我想休息半天。'), ('一半', 'yíbàn', 'một nửa', '苹果给你一半。')], note='半 + lượng từ (半斤, 半天, 半个)')],
}
out += bai_khoa(3, BK3, K3, (3,), SACH3, sau3, ['先生', '一半', '茶', '坐', '要'], chon=[('刘明想吃___。', ['米饭', '饺子', '米饭和饺子'], 1), ('刘明想喝___。', ['水', '茶', '牛奶'], 1)], hoi=[('刘明想要多少饺子？', '他想要半斤饺子，二十个。'), ('刘明要米饭了吗？', '他没要米饭。')])
TH = 'Bài tập tổng hợp · 综合练习'
out.append(fill_multi(TH, '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['一下', '可以', '给', '问题', '要'], [['请', '给', '我一杯热水。'], ['我们', '要', '一斤饺子。'], ['A：我', '可以', '坐这儿吗？　B：没', '问题', '，请坐。'], ['A：这个商店卖不卖手机？　B：你可以去问', '一下', '。']]))
out.append(pic_fill_ngang(TH, '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).', [('mt-1.webp', '我', '可以问一个问题吗', '？'), ('mt-2.webp', '你好！我', '可以', '坐这儿吗？'), ('mt-3.webp', '我', '要', '热水，请', '给', '我', '一杯', '。'), ('mt-4.webp', '服务员：请问，', '您要什么', '？', '|', '刘明：我要', '一斤饺子', '。')]))
LN = ('Luyện tập bài khóa', 'Luyện nói theo cặp')
out.append(pair_slide(*LN, 'Hai người một nhóm, hỏi xin phép làm một việc trong lớp:', '我可以……吗？', '我可以看一下你的书吗？——可以，给你。', 'Mình xem sách của bạn một chút được không? — Được, đây này.'))
out.append(pair_slide(*LN, 'Hai người một nhóm, mời nhau đồ ăn, đồ uống:', '您喝什么？ / 您还要什么？', '您喝什么？——请给我一杯茶。', 'Anh uống gì? — Cho tôi một cốc trà.'))
out.append(pair_slide('Luyện nói · 课堂活动', 'Đóng vai · 角色扮演', 'Ba người một nhóm: một người là nhân viên, hai người là khách đến quán ăn sáng:', '你们要喝什么？ · 你们要吃什么？', '你们要喝什么？——我要一杯茶。——我要一杯牛奶。', 'Các bạn uống gì? — Cho mình một cốc trà. — Cho mình một cốc sữa.'))
DOAN = [('大家好！我叫阮文安。我们学校前边有一个小饭店，那儿的饺子非常好吃，也不贵。今天我没吃早饭，和一个朋友去那儿吃饭。', 'Chào mọi người! Mình tên là Nguyễn Văn An. Trước trường mình có một quán ăn nhỏ, sủi cảo ở đó rất ngon, cũng không đắt. Hôm nay mình chưa ăn sáng, mình cùng một người bạn đến đó.'),
        ('服务员对我们说：“先生，女士，请坐！你们要什么？”我说：“我看一下。请给我半斤饺子和一杯茶。”', 'Nhân viên nói với chúng mình: “Mời anh, mời chị ngồi! Hai bạn dùng gì ạ?” Mình nói: “Để tôi xem một chút. Cho tôi nửa cân sủi cảo và một cốc trà.”'),
        ('我朋友要一个面包、一个鸡蛋和一杯牛奶。面包太大了，她给我一半。', 'Bạn mình gọi một cái bánh mì, một quả trứng và một cốc sữa. Bánh mì to quá, bạn ấy cho mình một nửa.'),
        ('我问服务员：“我可以再要一杯茶吗？”她说：“可以，没问题！”我们很高兴。你们早饭喜欢吃什么？', 'Mình hỏi nhân viên: “Cho tôi thêm một cốc trà nữa được không?” Chị ấy nói: “Được ạ, không vấn đề gì!” Chúng mình rất vui. Bữa sáng các bạn thích ăn gì?')]
kiem_noi([z for z, _ in DOAN], ('阮文安',))
out += bai_noi('我们去吃早饭 · Đi ăn sáng', 'Kể một lần em đi ăn sáng ở quán, khoảng 1 phút.', DOAN)
GR = 'Ngữ pháp · 语法 · '
out.append(fill_multi(GR + '给 · 问 · 一下', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['给', '问', '一下', '可以', '再'], [['妈妈', '给', '我一个苹果。'], ['我想', '问', '老师一个问题。'], ['你休息', '一下', '吧。'], ['我', '可以', '回家了吗？'], ['请', '再', '给我一杯水。']], grammar=True))
out.append(order_slide(GR + '连词成句', [(['一杯', '我', '茶', '请给'], '请给我一杯茶。'), (['老师', '一个', '我问', '问题'], '我问老师一个问题。'), (['这儿', '可以', '坐', '吗', '我'], '我可以坐这儿吗？'), (['问一下', '打电话', '你', '可以'], '你可以打电话问一下。')]))
out.append(bo_thu([('请', '讠 + 青', '→ qǐng'), ('话', '讠 + 舌', '→ huà'), ('茶', '艹 + 人 + 木', '→ chá'), ('药', '艹 + 约', '→ yào')], '讠  艹', 'yánzìpáng · cǎozìtóu', 'Các chữ có 讠 / 艹 liên quan đến gì?', '讠: lời nói (请, 话, 说, 读) · 艹: cây cỏ (茶, 药, 苹)'))
out.append(tap_viet([('坐', 'zuò', '请坐', '老师，请坐！'), ('茶', 'chá', '喝茶', '请喝茶。'), ('卖', 'mài', '卖水果', '这儿卖水果。'), ('再', 'zài', '再来', '明天再来吧。')]))
out.append(grid_slide('Từ vựng mở rộng · Đồ uống', [('咖啡', 'kāfēi', 'cà phê'), ('奶茶', 'nǎichá', 'trà sữa'), ('果汁', 'guǒzhī', 'nước ép'), ('红茶', 'hóngchá', 'hồng trà'), ('绿茶', 'lǜchá', 'trà xanh'), ('啤酒', 'píjiǔ', 'bia')], 3, note='请给我一杯 + 咖啡 / 奶茶 / 果汁'))
out.append(grid_slide('Từ vựng mở rộng · Đồ ăn', [('鱼', 'yú', 'cá'), ('牛肉', 'niúròu', 'thịt bò'), ('鸡肉', 'jīròu', 'thịt gà'), ('香蕉', 'xiāngjiāo', 'chuối'), ('西瓜', 'xīguā', 'dưa hấu'), ('筷子', 'kuàizi', 'đũa')], 3, note='我要 + 一斤牛肉 / 一半西瓜'))
out += ket([SACH1, SACH2, SACH3], [], [('S + 可以 + V + (吗)', '我可以坐这儿吗？'), ('V + 一下 + O', '你问一下老师吧。'), ('给 / 问 + người + vật / việc', '请给我一杯茶。')], ('Quay video đóng vai gọi món ăn sáng', 'Ra quán, thử gọi một món bằng tiếng Trung với bạn'), 14)
xong(out)
