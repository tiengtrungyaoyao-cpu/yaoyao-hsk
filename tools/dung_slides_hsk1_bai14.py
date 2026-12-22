"""HSK 1 · Bài 14 · 我看了一个电影 — Giảng Đường (khung tools/hsk1_khung.py). Theo sách tr.103–111 (PDF 119–127) + ảnh PPT NXB."""
import os
os.environ['YY_KEY'] = '14'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk1_khung.py')).read())
REVIEW_TITLE = 'Ôn tập · 复习 Bài 12–13'
V = {
 '上': ('shàng', 'đgt.', 'lên (xe, tàu); bắt đầu đi học', 'shang', [('卜', 'Bộ bốc'), ('一', 'nét ngang')], [], ['车来了，我们上车吧。', '你几点上车？'], 'h-shang.webp'),
 '火车': ('huǒchē', 'dt.', 'tàu hỏa, xe lửa', 'huoche', [('火', 'Bộ hỏa: lửa'), ('车', 'Bộ xa: xe')], [], ['我坐火车去西安。', '我们上火车吧。'], 'h-huoche.webp'),
 '中午': ('zhōngwǔ', 'dt.', 'buổi trưa', 'zhongwu', [('丨', 'nét sổ (中)'), ('十', 'Bộ thập (午)')], [], ['你中午吃什么？', '今天中午很热。'], 'h-zhongwu.webp'),
 '开': ('kāi', 'đgt.', 'lái, chạy, khởi hành', 'kai', [('一', 'nét ngang'), ('廾', 'Bộ củng: hai tay')], [], ['火车几点开？', '车开了，请坐。'], 'h-kai.webp'),
 '有些': ('yǒuxiē', 'đt.', 'có một số, có một vài', 'youxie', [('月', 'Bộ nguyệt (有)'), ('二', 'Bộ nhị (些)')], [], ['有些人在看书。', '这儿有些东西很贵。'], 'h-youxie.webp'),
 '有的': ('yǒude', 'đt.', 'có người, có cái', 'youde', [('月', 'Bộ nguyệt (有)'), ('白', 'Bộ bạch: trắng (的)')], [], ['有的人喝茶，有的人喝水。', '这些书有的很好看。'], 'h-youde.webp'),
 '了': ('le', 'trợ.', '(sau động từ) đã… xong', 'le', [('乛', 'nét ngang móc'), ('亅', 'nét sổ móc')], [], ['我看了一本书。', '她买了两件衣服。'], 'h-le.webp'),
 '写': ('xiě', 'đgt.', 'viết', 'xie', [('冖', 'Bộ mịch: trùm'), ('与', 'yǔ (phần dưới)')], [], ['你在写什么？', '她写了一个名字。'], 'h-xie.webp'),
 '都': ('dōu', 'phó.', 'đều', 'dou', [('者', 'zhě (phần trái)'), ('阝', 'Bộ ấp: vùng đất')], [], ['我们都是学生。', '你们都吃饭了吗？'], 'h-dou.webp'),
 '听见': ('tīngjiàn', 'đgt.', 'nghe thấy', 'tingjian', [('口', 'Bộ khẩu: miệng (听)'), ('见', 'Bộ kiến: thấy')], [], ['你听见了吗？', '对不起，我没听见。'], 'h-tingjian.webp'),
 '不要': ('búyào', 'phó.', 'đừng, không được', 'buyao', [('一', 'nét ngang (不)'), ('女', 'Bộ nữ (要)')], [], ['上课不要睡觉。', '不要在这儿打电话。'], 'h-buyao.webp'),
 '说话': ('shuō huà', 'đgt.', 'nói chuyện', 'shuohua', [('讠', 'Bộ ngôn: lời nói'), ('舌', 'Bộ thiệt: lưỡi (话)')], [], ['他在和朋友说话呢。', '上课不要说话。'], 'h-shuohua.webp'),
 '听': ('tīng', 'đgt.', 'nghe', 'ting', [('口', 'Bộ khẩu: miệng'), ('斤', 'Bộ cân')], [], ['我喜欢听歌。', '请大家听一下。'], 'h-ting.webp'),
 '哪些': ('nǎxiē', 'đt.', 'những… nào', 'naxie', [('口', 'Bộ khẩu: miệng (哪)'), ('二', 'Bộ nhị (些)')], [], ['你会做哪些菜？', '你们去了哪些商店？'], 'h-naxie.webp'),
 '字': ('zì', 'dt.', 'chữ', 'zi', [('宀', 'Bộ miên: mái nhà'), ('子', 'Bộ tử: con')], [], ['你会写哪些字？', '这个字怎么读？'], 'h-zi.webp'),
 '汉语': ('Hànyǔ', 'dt.', 'tiếng Trung', 'hanyu', [('氵', 'Bộ thủy: nước (汉)'), ('讠', 'Bộ ngôn: lời nói (语)')], [], ['你会说汉语吗？', '我在学汉语呢。'], 'h-hanyu.webp'),
 '汉字': ('Hànzì', 'dt.', 'chữ Hán', 'hanzi', [('氵', 'Bộ thủy: nước (汉)'), ('子', 'Bộ tử: con (字)')], [], ['你会写汉字吗？', '我写了五个汉字。'], 'h-hanzi.webp'),
 '明年': ('míngnián', 'dt.', 'sang năm, năm tới', 'mingnian', [('日', 'Bộ nhật: mặt trời (明)'), ('月', 'Bộ nguyệt: trăng (明)')], [], ['我明年要去中国。', '妹妹明年八岁。'], 'h-mingnian.webp'),
 '中学': ('zhōngxué', 'dt.', 'trường trung học', 'zhongxue', [('口', 'Bộ khẩu (中)'), ('子', 'Bộ tử: con (学)')], [], ['姐姐明年上中学。', '我妈妈在中学工作。'], 'h-zhongxue.webp'),
 '小学': ('xiǎoxué', 'dt.', 'trường tiểu học', 'xiaoxue', [('小', 'Bộ tiểu: nhỏ'), ('子', 'Bộ tử: con (学)')], [], ['弟弟上小学了。', '那个小学很漂亮。'], 'h-xiaoxue.webp'),
 '中学生': ('zhōngxuéshēng', 'dt.', 'học sinh trung học', 'zhongxuesheng', [('子', 'Bộ tử: con (学)'), ('生', 'Bộ sinh')], [], ['我姐姐是中学生。', '这些中学生都会说汉语。'], 'h-zhongxuesheng.webp'),
 '小学生': ('xiǎoxuéshēng', 'dt.', 'học sinh tiểu học', 'xiaoxuesheng', [('小', 'Bộ tiểu: nhỏ'), ('生', 'Bộ sinh')], [], ['我儿子是小学生。', '有些小学生在外边玩。'], 'h-xiaoxuesheng.webp'),
 '上学': ('shàng xué', 'đgt.', 'đi học, bắt đầu đi học', 'shangxue', [('卜', 'Bộ bốc (上)'), ('子', 'Bộ tử: con (学)')], [], ['你几点上学？', '弟弟早上七点上学。'], 'h-shangxue.webp'),
 '他们': ('tāmen', 'đt.', 'họ, các anh ấy', 'tamen', [('亻', 'Bộ nhân đứng: người'), ('门', 'Bộ môn: cửa (们)')], [], ['他们都是我的朋友。', '他们在做什么呢？'], 'h-tamen.webp'),
 '她们': ('tāmen', 'đt.', 'họ, các chị ấy (nữ)', 'tamen2', [('女', 'Bộ nữ: phụ nữ (她)'), ('亻', 'Bộ nhân đứng (们)')], [], ['她们都是服务员。', '我认识她们。'], 'h-tamen2.webp'),
 '它们': ('tāmen', 'đt.', 'chúng (đồ vật, con vật)', 'tamen3', [('宀', 'Bộ miên: mái nhà (它)'), ('亻', 'Bộ nhân đứng (们)')], [], ['这些小猫，它们都很漂亮。', '我非常喜欢它们。'], 'h-tamen3.webp'),
 '晚': ('wǎn', 'tt.', 'muộn, trễ', 'wan', [('日', 'Bộ nhật: mặt trời'), ('免', 'miǎn (phần phải)')], [], ['现在太晚了，睡觉吧。', '十二点吃午饭，有点儿晚。'], 'h-wan.webp'),
}
SACH1 = ['上', '火车', '中午', '开', '有些', '有的', '了']; SACH2 = ['写', '都', '听见', '不要', '说话', '听', '哪些', '字', '汉语', '汉字']; SACH3 = ['明年', '上', '中学', '小学', '中学生', '小学生', '上学', '他们', '她们', '它们', '晚']
for h in V: V_MEAN[h] = V[h][2]
kiem_vd(SACH1 + SACH2 + SACH3)
K1 = [lo('白家月', ['你们上火车后看见', '王老师了吗？'], ['Sau khi lên tàu các bạn có', 'nhìn thấy cô Vương không?'], 'k1-1'), lo('陈天中', ['没看见。中午车开后，有些', '人在看书，有些人睡觉了。'], ['Không nhìn thấy đâu. Buổi trưa, sau khi tàu chạy,', 'có một số người đọc sách, một số người ngủ.'], 'k1-2'), lo('白家月', '你呢？', 'Còn bạn thì sao?', 'k1-3'), lo('陈天中', '我看了一个电影。', 'Mình đã xem một bộ phim.', 'k1-4')]
K2 = [lo('王一飞', ['你们会说汉语了，', '也会写汉字了吗？'], ['Các em đã biết nói tiếng Trung Quốc rồi,', 'cũng đã biết viết chữ Hán rồi phải không?'], 'k2-1'), lo('白家月', '我们都会写了。', 'Chúng em đều biết viết rồi ạ.', 'k2-2'), lo('陈天中', '老师，我听不见。', 'Thưa cô, em không nghe thấy ạ.', 'k2-3'),
      lo('王一飞', ['请大家不要说话！请听老师的', '问题：你们都会写哪些汉字了？'], ['Mọi người đừng nói chuyện! Hãy lắng nghe câu hỏi', 'của cô: Các em đã biết viết những chữ Hán nào rồi?'], 'k2-4'), lo('陈天中', '我会写这些字了，您看！', 'Cô xem này, em đã biết viết những chữ này rồi!', 'k2-5')]
K3 = [lo('刘明', '明年女儿上中学。', 'Sang năm con gái lên trung học.', 'k3-1'), lo('王一雪', '对。儿子也上小学了。', 'Đúng vậy. Con trai cũng lên tiểu học.', 'k3-2'), lo('刘明', '我们家有了一个中学生。', 'Nhà mình có một học sinh trung học rồi.', 'k3-3'),
      lo('王一雪', '还有了一个小学生。', 'Còn có thêm một học sinh tiểu học nữa.', 'k3-4'), lo('刘明', '上学后，他们都忙了。', 'Sau khi vào học, các con đều bận rộn cả.', 'k3-5'), lo('王一雪', '是的。太晚了，睡觉吧。', 'Đúng vậy. Muộn quá rồi, đi ngủ thôi.', 'k3-6')]
BK1 = ('在火车上', 'Bạch Gia Nguyệt và Trần Thiên Trung nói về chuyến đi lần trước.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('上汉语课', 'Cô Vương Nhất Phi hỏi thăm tình hình học tập của học sinh.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在家里', 'Lưu Minh và Vương Nhất Tuyết nói về việc học của các con.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
TEN = ('我看了一个电影', 'Wǒ kàn le yí gè diànyǐng', 'Mình đã xem một bộ phim')
out = [cover_hsk1('第十四课', TEN[0], 'Bài 14 · ' + TEN[2]), banner(B1, 14, *TEN, M + 'nhom-bia.webp')]
fit_titles(*out)
out.append(objectives(TEN[0], TEN[2], TEN[1], [('我看了一个电影。', 'Trợ từ động thái “了 (2)”'), ('我们都会写了。', 'Phó từ “都”: đều'), ('睡觉 → 睡了觉', 'Từ li hợp (1)'), ('你会写哪些汉字？', 'Miêu tả tình hình học tập')]))
V_MEAN.update({'可以': 'có thể, được', '问题': 'câu hỏi', '给': 'đưa cho, cho', '觉得': 'cảm thấy', '药': 'thuốc'})
out.append(noi5('Ôn tập · 复习 · Nối từ (Bài 12–13)', ['可以', '觉得', '药', '给', '问题'], 141))
out.append(review_qa('您要什么？', '请给我……。', ('hong', 'yaoyao')))
out.append(review_qa('你昨天生病了吗？', '我昨天……。', ('mac', 'yaoyao')))
out.append(guess([('火车', 'huǒchē'), ('看见', 'kànjiàn'), ('汉字', 'Hànzì'), ('听', 'tīng'), ('小学生', 'xiǎoxuéshēng'), ('说话', 'shuō huà')],
                 [(1, M + 'ws-1.webp'), (2, M + 'ws-2.webp'), (3, M + 'ws-3.webp'), (5, M + 'ws-4.webp'), (4, M + 'ws-5.webp'), (0, M + 'ws-6.webp')]))
sau1 = {
 '火车': [mr_slide('Mở rộng · 上车 ⟷ 下车', 'h-shang.webp', [('上车', 'shàng chē', 'lên xe', '车来了，上车吧。'), ('下车', 'xià chē', 'xuống xe', '我们在这儿下车。'), ('坐火车', 'zuò huǒchē', 'đi tàu hỏa', '他坐火车回家。')], note='上 / 下 + 车 / 火车')],
 '中午': [mr_slide('Mở rộng · Các buổi trong ngày', 'h-zhongwu.webp', [('上午', 'shàngwǔ', 'buổi sáng', '我上午有课。'), ('中午', 'zhōngwǔ', 'buổi trưa', '中午休息一下吧。'), ('下午', 'xiàwǔ', 'buổi chiều', '下午我去超市。')], note='早上 → 上午 → 中午 → 下午 → 晚上')],
 '有的': [mr_slide('Mở rộng · 有些 = 有的', 'h-youxie.webp', [('有些人……', 'yǒuxiē rén…', 'có người…', '有些人看书，有些人睡觉。'), ('有的……', 'yǒude…', 'có cái…', '这些菜有的贵，有的便宜。')], note='有些 / 有的 + N + V，有些 / 有的 + N + V')],
}
gr1 = [np_('了 (2)', [('我看了一个电影。', ['看了'], 'Tôi đã xem một bộ phim.'), ('我买了一个新电脑。', ['买了'], 'Tôi đã mua một cái máy tính mới.'), ('我昨天没去商店买东西。', ['没'], 'Hôm qua tôi không đi cửa hàng mua đồ.')]),
       boxes('Ngữ pháp · 动态助词“了 (2)”', '“了” đứng ngay sau động từ: hành động đã xảy ra hoặc đã hoàn thành.', [{'h': 'Khẳng định', 'f': 'S + V + 了 + số lượng + O', 'm': 'đã…', 'ex': ['我买了一本书。', '他吃了两个包子。'], 'hl': ['了']}, {'h': 'Phủ định', 'f': 'S + 没 + V + O', 'm': 'không, chưa… (bỏ 了)', 'ex': ['我没买书。', '他没吃包子。'], 'hl': ['没']}, {'h': 'Hỏi', 'f': 'S + V + O + 了吗？', 'm': 'đã… chưa?', 'ex': ['你吃饭了吗？', '你看见他了吗？'], 'hl': ['了吗']}], '✓ 我没看电影。　✗ 我没看了电影。'),
       fill_multi('Ngữ pháp · 语法 · 了 / 没', '完成对话', 'Điền “了” hoặc “没” hoàn thành hội thoại.', ['了', '没'], [['A：你去哪儿', '了', '？'], ['B：我今天有课，去学校上', '了', '课，', '|', '还在那儿吃', '了', '午饭。'], ['A：我昨天看', '了', '电影，', '没', '去超市。你呢？'], ['B：我昨天去', '了', '超市，', '没', '看电影。']], grammar=True),
       np_('Từ li hợp', [('他昨天睡觉了。', ['睡觉'], 'Hôm qua anh ấy đã ngủ.'), ('我中午睡了一觉。', ['睡了一觉'], 'Buổi trưa mình đã ngủ một giấc.'), ('他生了大病。', ['生了大病'], 'Anh ấy bị bệnh nặng.')]),
       grid_slide('Ngữ pháp · 离合词 (1) · Hợp và tách', [('睡觉', 'shuì jiào', '睡了觉 · 睡了一觉'), ('上课', 'shàng kè', '上了课 · 上中文课'), ('下班', 'xià bān', '下了班'), ('生病', 'shēng bìng', '生了病 · 生了大病'), ('说话', 'shuō huà', '说了话 · 说了很多话'), ('看病', 'kàn bìng', '看了病')], 3, note='V + 了 / số lượng + O　·　✗ 上课中文 → ✓ 上中文课')]
out += bai_khoa(1, BK1, K1, (), SACH1, sau1, ['火车', '中午', '开', '有些', '了'], cuoi=gr1, chon=[('陈天中___王老师。', ['正在看', '没看见', '看见了'], 1), ('陈天中在火车上___。', ['读书', '找王老师', '看了一个电影'], 2)], hoi=[('车开后，大家在做什么？', '有些人在看书，有些人睡觉了。'), ('陈天中为什么没看见王老师？', '他在车上看电影呢。')])
sau2 = {
 '写': [mr_slide('Mở rộng · 听 · 说 · 读 · 写', 'h-xie.webp', [('听歌', 'tīng gē', 'nghe nhạc', '他在听歌呢。'), ('读书', 'dú shū', 'đọc sách', '学生们在读书。'), ('写名字', 'xiě míngzi', 'viết tên', '请写一下你的名字。')], note='听 nghe · 说 nói · 读 đọc · 写 viết')],
 '听见': [mr_slide('Mở rộng · 听见 · 看见', 'h-tingjian.webp', [('听见了', 'tīngjiàn le', 'nghe thấy rồi', '我听见了。'), ('没听见', 'méi tīngjiàn', 'không nghe thấy (đã qua)', '他没听见我说话。'), ('听不见', 'tīng bú jiàn', 'không nghe được', '老师，我听不见。')], note='听 / 看 + 见 (có kết quả)')],
 '不要': [mr_slide('Mở rộng · 不要', 'h-buyao.webp', [('不要说话', 'búyào shuō huà', 'đừng nói chuyện', '上课不要说话！'), ('不要买', 'búyào mǎi', 'đừng mua', '太贵了，不要买。'), ('请不要……', 'qǐng búyào…', 'xin đừng…', '请不要坐这儿。')], note='(请) + 不要 + V！')],
 '汉字': [mr_slide('Mở rộng · 汉语 · 汉字 · 中文', 'h-hanzi.webp', [('说汉语', 'shuō Hànyǔ', 'nói tiếng Trung', '她会说汉语。'), ('写汉字', 'xiě Hànzì', 'viết chữ Hán', '我喜欢写汉字。'), ('学中文', 'xué Zhōngwén', 'học tiếng Trung', '他明天要学中文。')], note='说 + 汉语 / 中文　·　写 + 汉字')],
}
gr2 = [np_('都', [('我们都会写了。', ['都'], 'Chúng em đều biết viết rồi.'), ('我和我的朋友们都去。', ['都'], 'Tôi và các bạn tôi đều đi.'), ('同学们都没听见。', ['都'], 'Các bạn đều không nghe thấy.')]),
       boxes('Ngữ pháp · 范围副词“都”', '“都” chỉ toàn bộ. Người, vật được nói đến đứng TRƯỚC 都.', [{'h': 'Khẳng định', 'f': 'S (số nhiều) + 都 + V', 'm': 'đều', 'ex': ['我们都是学生。', '你们都去吗？'], 'hl': ['都']}, {'h': 'Phủ định', 'f': 'S + 都 + 不 / 没 + V', 'm': 'đều không', 'ex': ['我们都不去。', '大家都没听见。'], 'hl': ['都不', '都没']}, {'h': 'O lên trước', 'f': 'O, S + 都 + V', 'm': '… đều…', 'ex': ['面包、鸡蛋我都吃。', '这些字我都会写。'], 'hl': ['都']}], '✓ 我们都会写。　✗ 都我们会写。')]
out += bai_khoa(2, BK2, K2, (3,), SACH2, sau2, ['写', '听见', '不要', '说话', '哪些'], cuoi=gr2, chon=[('同学们___汉语了。', ['想说', '不会说', '都会说'], 2), ('陈天中___王老师在说什么。', ['听见了', '没听见', '不想听'], 1)], hoi=[('白家月会写汉字了吗？', '她会写了。'), ('陈天中会写汉字了吗？', '他也会写了。')])
sau3 = {
 '明年': [mr_slide('Mở rộng · 今年 · 明年', 'h-mingnian.webp', [('今年', 'jīnnián', 'năm nay', '我今年二十岁。'), ('明年', 'míngnián', 'sang năm', '他明年要去法国工作。')], note='今年 → 明年　·　今天 → 明天')],
 '小学': [mr_slide('Mở rộng · 上小学 · 上中学 · 上大学', 'h-xiaoxue.webp', [('上小学', 'shàng xiǎoxué', 'học tiểu học', '弟弟今年上小学。'), ('上中学', 'shàng zhōngxué', 'học trung học', '妹妹明年上中学。'), ('上大学', 'shàng dàxué', 'học đại học', '哥哥在上大学呢。')], note='上 + 小学 → 中学 → 大学')],
 '它们': [mr_slide('Mở rộng · 他们 · 她们 · 它们', 'h-tamen.webp', [('他们', 'tāmen', 'nam, hoặc cả nam và nữ', '他们都是我的同学。'), ('她们', 'tāmen', 'toàn nữ', '她们都很漂亮。'), ('它们', 'tāmen', 'con vật, đồ vật', '我喜欢小猫，它们都很漂亮。')], note='đọc giống nhau: tāmen, viết khác nhau')],
 '晚': [mr_slide('Mở rộng · 晚', 'h-wan.webp', [('太晚了', 'tài wǎn le', 'muộn quá rồi', '太晚了，我要回家了。'), ('来晚了', 'lái wǎn le', 'đến muộn', '对不起，我来晚了。')], note='太 + 晚 + 了　·　V + 晚 + 了')],
}
out += bai_khoa(3, BK3, K3, (3,), SACH3, sau3, ['明年', '中学', '小学生', '上学', '晚'], thu_tu=[h for h in SACH3 if h != '上'], chon=[('明年刘明和王一雪的女儿___。', ['上小学', '上中学', '上大学'], 1), ('___孩子们都忙了。', ['上学', '上学前', '上学后'], 2)], hoi=[('明年女儿和儿子都上小学吗？', '不是，女儿上中学，儿子上小学。'), ('上学后，他们忙不忙？', '他们都忙了。')])
TH = 'Bài tập tổng hợp · 综合练习'
out.append(fill_multi(TH, '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['上学', '了', '都', '听见', '有的'], [['我写', '了', '很多汉字。'], ['他没', '听见', '老师说什么。'], ['白家月：你们昨天在车上做什么了？', '|', '陈天中：我看了一本书，', '有的', '人在睡觉。'], ['刘明：明年', '上学', '后，他们', '都', '忙了。　王一雪：是的。']]))
out.append(pic_fill_ngang(TH, '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).', [('mt-1.webp', '姐姐和弟弟', '去上学了', '。'), ('mt-2.webp', '我们昨天', '上了课', '，没去看电影。'), ('mt-3.webp', '鸡蛋、面包我', '都吃', '。'), ('mt-4.webp', '老师说：“', '请大家不要说话', '！”')]))
LN = ('Luyện tập bài khóa', 'Luyện nói theo cặp')
out.append(pair_slide(*LN, 'Hai người một nhóm, hỏi bạn hôm qua đã làm gì:', '你昨天做什么了？', '你昨天做什么了？——我去了商店，买了一件衣服。', 'Hôm qua bạn làm gì? — Mình đi cửa hàng, mua một chiếc áo.'))
out.append(pair_slide(*LN, 'Hai người một nhóm, hỏi về việc học tiếng Trung:', '你会写哪些汉字了？ / 你们都会说汉语了吗？', '你会写哪些汉字了？——我会写这些字了，你看！', 'Bạn biết viết những chữ Hán nào rồi? — Mình biết viết những chữ này rồi, xem này!'))
out.append(pair_slide('Luyện nói · 课堂活动', 'Hoạt động hai người', 'Nói về những việc em đã làm vào thứ Bảy hoặc Chủ nhật tuần trước:', '上午…… · 中午…… · 下午…… · 晚上……', '我星期六上了中文课，晚上看了一个电影。', 'Thứ Bảy mình học tiếng Trung, buổi tối xem một bộ phim.'))
DOAN = [('大家好！我叫阮文安。昨天是星期天，我和朋友们都不上课。上午我们坐车去了一个大商店，我买了一件衣服，她们买了很多水果。', 'Chào mọi người! Mình tên là Nguyễn Văn An. Hôm qua là Chủ nhật, mình và các bạn đều không phải học. Buổi sáng chúng mình đi xe đến một cửa hàng lớn, mình mua một chiếc áo, các bạn ấy mua rất nhiều hoa quả.'),
        ('中午我们在饭店吃了午饭，有的人喝茶，有的人喝牛奶。', 'Buổi trưa chúng mình ăn trưa ở nhà hàng, có người uống trà, có người uống sữa.'),
        ('下午我们看了一个中国电影。电影非常好看，大家都很喜欢。', 'Buổi chiều chúng mình xem một bộ phim Trung Quốc. Phim rất hay, mọi người đều thích.'),
        ('晚上我在家学汉语，写了三十个汉字。我明年想去中国上大学。你们昨天都做什么了？会写哪些汉字了？', 'Buổi tối mình học tiếng Trung ở nhà, viết ba mươi chữ Hán. Sang năm mình muốn sang Trung Quốc học đại học. Hôm qua các bạn đã làm gì? Biết viết những chữ Hán nào rồi?')]
kiem_noi([z for z, _ in DOAN], ('阮文安',))
out += bai_noi('我的星期天 · Chủ nhật của mình', 'Kể những việc em đã làm hôm Chủ nhật, khoảng 1 phút.', DOAN)
GR = 'Ngữ pháp · 语法 · '
out.append(fill_multi(GR + '了 · 都 · 不要', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['了', '都', '没', '不要', '有的'], [['我昨天买', '了', '两本书。'], ['我们', '都', '会说汉语。'], ['他昨天', '没', '来上课。'], ['上课', '不要', '说话！'], ['', '有的', '人在看书，', '有的', '人在睡觉。']], grammar=True))
out.append(order_slide(GR + '连词成句', [(['电影', '看了', '一个', '我'], '我看了一个电影。'), (['都', '写汉字', '我们', '会'], '我们都会写汉字。'), (['说话', '大家', '不要', '请'], '请大家不要说话！'), (['上中学', '明年', '女儿', '她的'], '她的女儿明年上中学。')]))
out.append(bo_thu([('汉', '氵 + 又', '→ hàn'), ('没', '氵 + 殳', '→ méi'), ('字', '宀 + 子', '→ zì'), ('家', '宀 + 豕', '→ jiā')], '氵  宀', 'sāndiǎnshuǐ · bǎogàitóu', 'Các chữ có 氵 / 宀 liên quan đến gì?', '氵: nước (汉, 没) · 宀: mái nhà (字, 家, 它)'))
out.append(tap_viet([('写', 'xiě', '写字', '我会写字。'), ('听', 'tīng', '听歌', '我喜欢听歌。'), ('字', 'zì', '汉字', '你会写汉字吗？'), ('开', 'kāi', '车开了', '火车几点开？')]))
out.append(grid_slide('Từ vựng mở rộng · Thời gian', [('每天', 'měi tiān', 'mỗi ngày'), ('周末', 'zhōumò', 'cuối tuần'), ('春节', 'Chūn Jié', 'Tết'), ('以前', 'yǐqián', 'trước đây'), ('以后', 'yǐhòu', 'sau này'), ('刚才', 'gāngcái', 'vừa nãy')], 3, note='thời gian + S + V + 了……'))
out.append(grid_slide('Từ vựng mở rộng · Học tập', [('词', 'cí', 'từ'), ('练习', 'liànxí', 'luyện tập'), ('英语', 'Yīngyǔ', 'tiếng Anh'), ('留学生', 'liúxuéshēng', 'du học sinh'), ('难', 'nán', 'khó'), ('容易', 'róngyì', 'dễ')], 3, note='汉语 + 难不难？— 不太难 / 很容易'))
out += ket([SACH1, SACH2, [h for h in SACH3 if h != '上']], [], [('S + V + 了 + số lượng + O', '我看了一个电影。'), ('S (số nhiều) + 都 + V', '我们都会写了。'), ('V + 了 + O (từ li hợp: tách đôi)', '他睡了一觉。')], ('Quay video kể những việc em đã làm hôm qua', 'Viết 10 chữ Hán em biết và đọc cho bạn nghe'), 15)
xong(out)
