"""HSK 1 · Bài 10 · 这儿的苹果真便宜！ — Giảng Đường (khung tools/hsk1_khung.py). Theo sách tr.070–077 (PDF 86–93) + ảnh PPT NXB."""
import os
os.environ['YY_KEY'] = '10'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk1_khung.py')).read())
REVIEW_TITLE = 'Ôn tập · 复习 Bài 8–9'
V = {
 '杯子': ('bēizi', 'dt.', 'cốc, ly', 'beizi', [('木', 'Bộ mộc: gỗ (杯)'), ('子', 'Bộ tử: con')], [], ['桌子上有一个杯子。', '这个杯子真好看！'], 'h-beizi.webp'),
 '售货员': ('shòuhuòyuán', 'dt.', 'nhân viên bán hàng', 'shouhuoyuan', [('口', 'Bộ khẩu: miệng (售)'), ('贝', 'Bộ bối: tiền của (货, 员)')], [], ['我妈妈是售货员。', '他在超市做售货员。'], 'h-shouhuoyuan.webp'),
 '这边': ('zhèbiān', 'dt.', 'bên này, phía này', 'zhebian', [('文', 'wén (这)'), ('辶', 'Bộ sước: bước đi')], [], ['杯子在这边。', '书店在这边，医院在那边。'], 'h-zhebian.webp'),
 '钱': ('qián', 'dt.', 'tiền', 'qian', [('钅', 'Bộ kim: kim loại'), ('戋', 'jiān (gợi âm)')], [], ['这个杯子多少钱？', '我没有钱。'], 'h-qian.webp'),
 '这些': ('zhèxiē', 'đt.', 'những cái này', 'zhexie', [('辶', 'Bộ sước: bước đi (这)'), ('二', 'hai nét ngang (些)')], [], ['这些是我的书。', '这些杯子多少钱？'], 'h-zhexie.webp'),
 '块': ('kuài', 'lượng.', 'đồng (đơn vị tiền tệ)', 'kuai', [('土', 'Bộ thổ: đất'), ('夬', 'guài (phần phải)')], [], ['这个杯子十块钱。', '这本书三十块。'], 'h-kuai.webp'),
 '那些': ('nàxiē', 'đt.', 'những cái kia', 'naxie', [('阝', 'Bộ ấp: vùng đất (那)'), ('二', 'hai nét ngang (些)')], [], ['那些书是谁的？', '那些包子两块钱一个。'], 'h-naxie.webp'),
 '这儿': ('zhèr', 'đt.', 'ở đây, chỗ này', 'zher', [('辶', 'Bộ sước: bước đi (这)'), ('儿', 'Bộ nhi: đứa trẻ')], [], ['我在这儿。', '这儿有一只小猫。'], 'h-zher.webp'),
 '水果': ('shuǐguǒ', 'dt.', 'hoa quả, trái cây', 'shuiguo', [('水', 'Bộ thủy: nước'), ('木', 'Bộ mộc: cây (果)')], [], ['我想买些水果。', '你喜欢吃什么水果？'], 'h-shuiguo.webp'),
 '少': ('shǎo', 'tt.', 'ít', 'shao', [('小', 'Bộ tiểu: nhỏ'), ('丿', 'nét phẩy')], [], ['今天人很少。', '这儿的水果真不少！'], 'h-shao.webp'),
 '斤': ('jīn', 'lượng.', 'cân (= 0,5 kg)', 'jin', [('斤', 'Bộ cân: cái rìu'), ('丿', 'nét phẩy')], [], ['多少钱一斤？', '我买三斤水果。'], 'h-jin.webp'),
 '苹果': ('píngguǒ', 'dt.', 'táo', 'pingguo', [('艹', 'Bộ thảo: cỏ (苹)'), ('木', 'Bộ mộc: cây (果)')], [], ['苹果三块五一斤。', '我想买两斤苹果。'], 'h-pingguo.webp'),
 '便宜': ('piányi', 'tt.', 'rẻ', 'pianyi', [('亻', 'Bộ nhân đứng: người (便)'), ('宀', 'Bộ miên: mái nhà (宜)')], [], ['这儿的苹果真便宜！', '那个杯子不便宜。'], 'h-pianyi.webp'),
 '商店': ('shāngdiàn', 'dt.', 'cửa hàng', 'shangdian', [('口', 'Bộ khẩu: miệng (商)'), ('广', 'Bộ nghiễm: mái nhà (店)')], [], ['这家商店很大。', '妈妈去商店买水果。'], 'h-shangdian.webp'),
 '衣服': ('yīfu', 'dt.', 'quần áo', 'yifu', [('衣', 'Bộ y: áo'), ('月', 'Bộ nguyệt (服)')], [], ['你的新衣服很好看。', '这些衣服多少钱？'], 'h-yifu.webp'),
 '件': ('jiàn', 'lượng.', 'chiếc, cái (quần áo)', 'jian', [('亻', 'Bộ nhân đứng: người'), ('牛', 'Bộ ngưu: con bò')], [], ['这件衣服真漂亮！', '我想买两件衣服。'], 'h-jian.webp'),
 '元': ('yuán', 'lượng.', 'đồng (nhân dân tệ)', 'yuan', [('二', 'Bộ nhị: số hai'), ('儿', 'Bộ nhi: đứa trẻ')], [], ['这件衣服一百元。', '这本书二十元。'], 'h-yuan.webp'),
 '怎么样': ('zěnmeyàng', 'đt.', 'thế nào, như thế nào', 'zenmeyang', [('心', 'Bộ tâm: trái tim (怎)'), ('木', 'Bộ mộc: cây (样)')], [], ['这件衣服怎么样？', '我们去看电影，怎么样？'], 'h-zenmeyang.webp'),
 '贵': ('guì', 'tt.', 'đắt', 'gui', [('贝', 'Bộ bối: tiền của'), ('中', 'phần trên giống 中')], [], ['那个电脑很贵。', '这件衣服不贵。'], 'h-gui.webp'),
 '穿': ('chuān', 'đgt.', 'mặc', 'chuan', [('穴', 'Bộ huyệt: hang'), ('牙', 'Bộ nha: răng')], [], ['我喜欢穿新衣服。', '这件衣服你能穿吗？'], 'h-chuan.webp'),
 '女': ('nǚ', 'tt.', 'nữ, con gái', 'nv', [('女', 'Bộ nữ: phụ nữ'), ('一', 'Bộ nhất')], [], ['这是女孩子的衣服。', '王老师是女老师。'], 'h-nv.webp'),
 '男': ('nán', 'tt.', 'nam, con trai', 'nan', [('田', 'Bộ điền: ruộng'), ('力', 'Bộ lực: sức')], [], ['那个男孩子是谁？', '男孩子的衣服在那边。'], 'h-nan.webp'),
 '那儿': ('nàr', 'đt.', 'ở kia, chỗ đó', 'nar', [('阝', 'Bộ ấp: vùng đất (那)'), ('儿', 'Bộ nhi: đứa trẻ')], [], ['那儿有一家商店。', '你的手机在那儿。'], 'h-nar.webp'),
}
SACH1 = ['杯子', '售货员', '这边', '钱', '这些', '块', '那些']; SACH2 = ['这儿', '水果', '少', '斤', '苹果', '便宜']; SACH3 = ['商店', '衣服', '件', '元', '怎么样', '贵', '穿', '女', '男', '那儿']
for h in V: V_MEAN[h] = V[h][2]
kiem_vd(SACH1 + SACH2 + SACH3, [])
K1 = [lo('王一雪', '请问，有杯子吗？', 'Xin hỏi, ở đây có bán cốc không?', 'k1-1'), lo('售货员', '有，杯子在这边。', 'Có ạ, cốc ở phía bên này.', 'k1-2'), lo('王一雪', '多少钱一个？', 'Bao nhiêu tiền một chiếc vậy?', 'k1-3'),
      lo('售货员', ['这些五块钱一个，', '那些十块钱一个。'], ['Những chiếc này 5 đồng một chiếc,', 'còn những chiếc kia 10 đồng một chiếc.'], 'k1-4'), lo('王一雪', '我买这个吧。', 'Tôi lấy chiếc này.', 'k1-5')]
K2 = [lo('王一雪', '这儿的水果真不少！', 'Hoa quả ở đây nhiều nhỉ!', 'k2-1'), lo('售货员', '您想买什么？', 'Chị muốn mua gì?', 'k2-2'), lo('王一雪', '我想买两斤苹果。', 'Tôi muốn mua hai cân táo.', 'k2-3'),
      lo('售货员', ['苹果三块五一斤。', '这些七块二，七块钱吧。'], ['Táo 3 đồng rưỡi một cân.', 'Chỗ này 7,2 đồng, lấy chị 7 đồng nhé.'], 'k2-4'), lo('王一雪', ['好的，这儿的苹果', '真便宜！'], ['Vâng, táo ở đây', 'rẻ thật!'], 'k2-5')]
K3 = [lo('王一雪', ['这家商店衣服真多！', '这件一百元，怎么样？'], ['Cửa hàng này nhiều quần áo thật đấy!', 'Chiếc này 100 đồng, anh thấy thế nào?'], 'k3-1'), lo('刘明', '好看，也不贵。', 'Đẹp đấy, mà cũng không đắt.', 'k3-2'), lo('王一雪', '小雪能穿，买一件吧。', 'Tiểu Tuyết mặc được đấy, mua một chiếc nhé.', 'k3-3'),
      lo('刘明', ['好的。', '小明能穿吗？'], ['Ừ.', 'Tiểu Minh có mặc được không?'], 'k3-4'), lo('王一雪', ['不能。这些是女孩子穿的', '衣服，男孩子的衣服在那儿。'], ['Không được đâu. Những cái này là quần áo', 'dành cho bé gái. Quần áo bé trai ở đằng kia cơ.'], 'k3-5'), lo('刘明', '好的。', 'Ừ nhỉ.', 'k3-6')]
BK1 = ('在一家小店', 'Vương Nhất Tuyết mua cốc ở một cửa hàng nhỏ.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在菜市场', 'Vương Nhất Tuyết đang mua hoa quả ở chợ.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在商场里', 'Lưu Minh và Vương Nhất Tuyết mua quần áo cho các con.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
TEN = ('这儿的苹果真便宜！', 'Zhèr de píngguǒ zhēn piányi!', 'Táo ở đây rẻ thật!')
out = [cover_hsk1('第十课', TEN[0], 'Bài 10 · ' + TEN[2]), banner(B1, 10, *TEN, M + 'nhom-bia.webp')]
fit_titles(*out)
out.append(objectives(TEN[0], TEN[2], TEN[1], [('苹果三块五一斤。', 'Cách nói số tiền: 块 · 毛 · 分'), ('这儿的苹果真便宜！', 'Câu vị ngữ tính từ'), ('这件衣服怎么样？', 'Hỏi ý kiến bằng “怎么样”'), ('多少钱一个？', 'Hỏi giá, mua bán')]))
V_MEAN.update({'椅子': 'cái ghế', '学习': 'học tập', '朋友': 'bạn bè', '书店': 'hiệu sách', '漂亮': 'xinh đẹp'})
out.append(noi5('Ôn tập · 复习 · Nối từ (Bài 8–9)', ['椅子', '学习', '朋友', '书店', '漂亮'], 101))
out.append(review_qa('你家前边有什么？', '我家前边有……。', ('hong', 'yaoyao')))
out.append(review_qa('星期天你做什么？', '星期天我和……去……。', ('mac', 'yaoyao')))
out.append(guess([('衣服', 'yīfu'), ('便宜', 'piányi'), ('苹果', 'píngguǒ'), ('穿', 'chuān'), ('杯子', 'bēizi'), ('商店', 'shāngdiàn')],
                 [(2, M + 'ws-1.webp'), (0, M + 'ws-2.webp'), (4, M + 'ws-3.webp'), (3, M + 'ws-4.webp'), (5, M + 'ws-5.webp'), (1, M + 'ws-6.webp')]))
sau1 = {
 '钱': [mr_slide('Mở rộng · Hỏi giá', 'h-qian.webp', [('多少钱？', 'duōshao qián', 'bao nhiêu tiền?', '这本书多少钱？'), ('多少钱一个？', 'duōshao qián yí gè', 'bao nhiêu tiền một cái?', '杯子多少钱一个？')], note='N + 多少钱？　·　多少钱 + 一 + lượng từ？')],
 '这些': [mr_slide('Mở rộng · 些', 'h-zhexie.webp', [('这些', 'zhèxiē', 'những cái này', '这些是中文书。'), ('一些', 'yìxiē', 'một ít', '我想买一些水果。'), ('些', 'xiē', '(sau động từ) một ít', '你去买些菜吧。')], note='这 / 那 / 一 + 些 + N')],
}
gr1 = [ext_grid('Mở rộng · 人民币 · Tiền Trung Quốc', [('一块', 'yí kuài', '1 đồng', 't-1.webp'), ('五块', 'wǔ kuài', '5 đồng', 't-5.webp'), ('十块', 'shí kuài', '10 đồng', 't-10.webp'), ('二十块', 'èrshí kuài', '20 đồng', 't-20.webp'), ('五十块', 'wǔshí kuài', '50 đồng', 't-50.webp'), ('一百块', 'yìbǎi kuài', '100 đồng', 't-100.webp')]),
       np_('Cách nói số tiền', [('这个杯子五块钱。', ['五块'], 'Cái cốc này 5 đồng.'), ('那些包子三块二。', ['三块二'], 'Những cái bánh bao kia 3,2 đồng.'), ('这些六块零两分。', ['六块零两分'], 'Chỗ này 6,02 đồng.')]),
       boxes('Ngữ pháp · 钱数的表达', 'Đọc từ đơn vị lớn đến nhỏ. 1 块 = 10 毛 = 100 分.', [{'h': '口语', 'f': '块 → 毛 → 分', 'm': 'nói hằng ngày', 'ex': ['三块五毛', '两毛钱'], 'hl': ['块', '毛']}, {'h': '书面', 'f': '元 → 角 → 分', 'm': 'viết trên nhãn, hóa đơn', 'ex': ['三元五角', '一百元'], 'hl': ['元', '角']}], '3,5 đồng: 三块五(毛) — bỏ đơn vị cuối　·　0,2 đồng: 两毛'),
       grid_slide('Ngữ pháp · 大声朗读 · Đọc số tiền', [('两分', 'liǎng fēn', '0,02 元'), ('两毛', 'liǎng máo', '0,2 元'), ('三块', 'sān kuài', '3 元'), ('三块二', 'sān kuài èr', '3,2 元'), ('六块零两分', 'liù kuài líng liǎng fēn', '6,02 元'), ('二百零二块两毛', 'èrbǎi líng èr kuài liǎng máo', '202,2 元')], 3, note='块 → 毛 → 分')]
out += bai_khoa(1, BK1, K1, (3,), SACH1, sau1, ['杯子', '售货员', '钱', '这些', '那些'], cuoi=gr1, hoi=[('杯子在哪儿？', '杯子在这边。'), ('那些杯子多少钱一个？', '那些十块钱一个。')])
sau2 = {
 '这儿': [mr_slide('Mở rộng · 这儿 · 那儿 · 哪儿', 'h-zher.webp', [('这儿 = 这里', 'zhèr', 'ở đây', '我的手机在这儿。'), ('那儿 = 那里', 'nàr', 'ở kia', '商店在那儿。'), ('哪儿 = 哪里', 'nǎr', 'ở đâu', '水果在哪儿？')], note='这儿 (gần) ⟷ 那儿 (xa) · 哪儿？ (hỏi)')],
 '少': [mr_slide('Mở rộng · 多 ⟷ 少', 'h-shao.webp', [('很少', 'hěn shǎo', 'rất ít', '今天学生很少。'), ('不少', 'bù shǎo', 'không ít, khá nhiều', '超市里人不少。'), ('多少', 'duōshao', 'bao nhiêu', '你有多少钱？')], note='多 ⟷ 少　·　真 + 不少')],
 '斤': [mr_slide('Mở rộng · Giá + 一斤', 'h-jin.webp', [('多少钱一斤？', 'duōshao qián yì jīn', 'bao nhiêu tiền một cân?', '水果多少钱一斤？'), ('三块五一斤', 'sān kuài wǔ yì jīn', '3,5 đồng một cân', '这些三块五一斤。')], note='số tiền + 一 + lượng từ　·　1 斤 = 0,5 kg')],
}
gr2 = [np_('Câu vị ngữ tính từ', [('这儿的水果真不少！', ['真不少'], 'Hoa quả ở đây nhiều thật!'), ('我的房间不大。', ['不大'], 'Phòng của mình không to.'), ('那个苹果好吃。', ['好吃'], 'Quả táo kia ngon.')]),
       boxes('Ngữ pháp · 形容词谓语句', 'Tính từ trực tiếp làm vị ngữ, KHÔNG dùng “是”.', [{'h': 'Khẳng định', 'f': 'S + 很 / 真 / 非常 + Adj', 'm': 'thêm phó từ chỉ mức độ', 'ex': ['苹果很便宜。', '小猫真漂亮！'], 'hl': ['很', '真']}, {'h': 'Phủ định', 'f': 'S + 不 / 不太 + Adj', 'm': 'không… / không… lắm', 'ex': ['苹果不贵。', '房间不太大。'], 'hl': ['不', '不太']}], '✓ 这儿的苹果很便宜。　✗ 这儿的苹果是便宜。')]
out += bai_khoa(2, BK2, K2, (3,), SACH2, sau2, ['水果', '少', '斤', '苹果', '便宜'], cuoi=gr2, chon=[('这儿的水果___。', ['很少', '真不少', '真不多'], 1), ('苹果___一斤。', ['三块', '三块五', '七块二'], 1)])
sau3 = {
 '件': [mr_slide('Mở rộng · Lượng từ đã học', 'h-jian.webp', [('一件衣服', 'yí jiàn yīfu', 'một chiếc áo', '这件衣服很贵。'), ('一本书', 'yì běn shū', 'một quyển sách', '那本书很便宜。'), ('一斤苹果', 'yì jīn píngguǒ', 'một cân táo', '一斤苹果三块钱。')], note='số từ / 这 / 那 + 件 / 本 / 只 / 家 + N')],
 '元': [mr_slide('Mở rộng · 元 = 块', 'h-yuan.webp', [('一百元', 'yìbǎi yuán', '(viết) 100 đồng', '这件衣服一百元。'), ('一百块', 'yìbǎi kuài', '(nói) 100 đồng', '这件衣服一百块。')], note='元 (viết) = 块 (nói)')],
 '怎么样': [np_('Hỏi bằng “怎么样”', [('这个杯子怎么样？', ['怎么样'], 'Cái cốc này thế nào? — 我很喜欢，也不贵。'), ('这本书怎么样？', ['怎么样'], 'Quyển sách này thế nào? — 很好看。'), ('这个菜怎么样？', ['怎么样'], 'Món này thế nào? — 不太好吃，我不喜欢。')]),
            boxes('Ngữ pháp · 疑问代词“怎么样”', 'Hỏi ý kiến hoặc hỏi thăm tình hình.', [{'h': 'Hỏi nhận xét', 'f': 'N + 怎么样？', 'm': '… thế nào?', 'ex': ['这件衣服怎么样？', '你的工作怎么样？'], 'hl': ['怎么样']}, {'h': 'Đề nghị', 'f': 'Việc muốn làm + ，怎么样？', 'm': '… được không?', 'ex': ['去看电影，怎么样？', '明天见，怎么样？'], 'hl': ['怎么样']}], 'Trả lời: 很好看。/ 不太好吃。/ 好的。/ 好吧。')],
 '贵': [mr_slide('Mở rộng · 贵 ⟷ 便宜', 'h-gui.webp', [('贵', 'guì', 'đắt', '那个手机非常贵。'), ('便宜', 'piányi', 'rẻ', '这些水果很便宜。'), ('不太贵', 'bú tài guì', 'không đắt lắm', '这件衣服不太贵。')], note='贵 ⟷ 便宜')],
 '男': [mr_slide('Mở rộng · 男 ⟷ 女', 'h-nan.webp', [('男孩子', 'nán háizi', 'bé trai', '那个男孩子是我儿子。'), ('女孩子', 'nǚ háizi', 'bé gái', '女孩子的衣服真漂亮！'), ('男老师', 'nán lǎoshī', 'thầy giáo', '我的中文老师是男老师。')], note='男 / 女 + N')],
}
out += bai_khoa(3, BK3, K3, (3,), SACH3, sau3, ['商店', '衣服', '怎么样', '贵', '穿'], chon=[('这件衣服___。', ['二十元', '一百元', '一百一十元'], 1), ('这件衣服___。', ['太贵', '很贵', '不贵'], 2)], hoi=[('那件衣服王一雪想买几件？', '她想买一件。'), ('男孩子的衣服在哪儿？', '男孩子的衣服在那儿。')])
TH = 'Bài tập tổng hợp · 综合练习'
out.append(fill_multi(TH, '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['杯子', '怎么样', '多少', '这些', '块'], [['请问，这本书', '多少', '钱？'], ['这个', '杯子', '不便宜，六十五', '块', '钱一个。'], ['售货员：', '这些', '苹果很好吃，你买一些吧。', '|', '王一雪：好的，我买五个。'], ['安　妮：这件衣服', '怎么样', '？　白家月：很好看。']]))
out.append(pic_fill_ngang(TH, '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).', [('mt-1.webp', '这儿的苹果', '真便宜', '。'), ('mt-2.webp', '这个电影', '怎么样', '？'), ('mt-3.webp', '那些杯子', '五块钱一个', '，', '|', '非常', '便宜', '。'), ('mt-4.webp', '这件衣服', '不贵', '，一件', '八十', '块。')]))
LN = ('Luyện tập bài khóa', 'Luyện nói theo cặp')
out.append(pair_slide(*LN, 'Hai người một nhóm, chọn một món đồ, hỏi đáp về giá:', 'N + 多少钱？/ 多少钱一个？', '这个杯子多少钱？——十五块钱一个。', 'Cái cốc này bao nhiêu tiền? — 15 đồng một cái.'))
out.append(pair_slide(*LN, 'Một người đóng vai khách, một người đóng vai người bán hàng:', 'Mua hoa quả: hỏi giá, mua mấy cân', '苹果多少钱一斤？——三块五一斤。', 'Táo bao nhiêu tiền một cân? — 3,5 đồng một cân.'))
out.append(pair_slide('Luyện nói · 课堂活动', 'Đóng vai · 角色扮演', 'Nhóm ba người: 1 người bán hàng, 2 khách hàng', 'Hội thoại dựa theo ba bài khóa của bài:', '这件衣服怎么样？——很好看，也不贵。', 'Chiếc áo này thế nào? — Rất đẹp, cũng không đắt.'))
DOAN = [('今天星期天，我不上课。上午十点我和妈妈去商店买东西。那家商店在我家前边，商店很大，里边的人真不少！', 'Hôm nay Chủ nhật, mình không đi học. 10 giờ sáng mình và mẹ đi cửa hàng mua đồ. Cửa hàng đó ở trước nhà mình, cửa hàng rất to, bên trong đông người thật!'),
        ('妈妈想买衣服。这件衣服怎么样？很漂亮，一百二十块钱，不太贵，妈妈很喜欢。我也想买一件新衣服，那件小的我能穿。', 'Mẹ muốn mua quần áo. Chiếc này thế nào? Rất đẹp, 120 đồng, không đắt lắm, mẹ rất thích. Mình cũng muốn mua một chiếc áo mới, chiếc nhỏ kia mình mặc được.'),
        ('商店外边有一家水果店，那儿的水果真便宜！苹果三块五一斤，我们买四斤苹果，十四块钱。', 'Bên ngoài cửa hàng có một tiệm hoa quả, hoa quả ở đó rẻ thật! Táo 3,5 đồng một cân, mẹ con mình mua bốn cân, 14 đồng.'),
        ('我还想买杯子。杯子在哪儿？杯子在那边。这些杯子五块钱一个，那些十块钱一个。我喜欢那个小的，它非常好看。今天我和妈妈很高兴！', 'Mình còn muốn mua cốc. Cốc ở đâu? Cốc ở bên kia. Những chiếc này 5 đồng một chiếc, những chiếc kia 10 đồng một chiếc. Mình thích chiếc nhỏ kia, nó cực kỳ đẹp. Hôm nay mình và mẹ rất vui!')]
kiem_noi([z for z, _ in DOAN], ('水果店',))
out += bai_noi('去商店买东西 · Đi cửa hàng mua đồ', 'Kể một lần em đi mua đồ trong khoảng 1 phút.', DOAN)
GR = 'Ngữ pháp · 语法 · '
out.append(fill_multi(GR + '块 · 件 · 真 · 怎么样', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['块', '件', '真', '怎么样'], [['苹果五', '块', '六一斤。'], ['我想买一', '件', '新衣服。'], ['这儿的水果', '真', '便宜！'], ['我们去吃饺子，', '怎么样', '？']], grammar=True))
out.append(order_slide(GR + '连词成句', [(['多少', '钱', '杯子', '一个'], '杯子多少钱一个？'), (['的', '真', '这儿', '便宜', '苹果'], '这儿的苹果真便宜！'), (['怎么样', '衣服', '这件'], '这件衣服怎么样？'), (['水果', '两斤', '我', '想买'], '我想买两斤水果。')]))
out.append(bo_thu([('钱', '钅 + 戋', '→ qián'), ('钟', '钅 + 中', '→ zhōng'), ('苹', '艹 + 平', '→ píng'), ('菜', '艹 + 采', '→ cài')], '钅  艹', 'jīnzìpáng · cǎozìtóu', 'Các chữ có 钅 / 艹 liên quan đến gì?', '钅: kim loại, tiền (钱, 钟) · 艹: cây cỏ, rau quả (苹, 菜)'))
out.append(tap_viet([('钱', 'qián', '多少钱', '这本书多少钱？'), ('块', 'kuài', '五块', '杯子五块钱一个。'), ('件', 'jiàn', '一件', '这件衣服很漂亮。'), ('贵', 'guì', '不贵', '苹果不贵。')]))
out.append(grid_slide('Từ vựng mở rộng · 衣服 · Quần áo', [('裤子', 'kùzi', 'quần'), ('裙子', 'qúnzi', 'váy'), ('鞋', 'xié', 'giày'), ('帽子', 'màozi', 'mũ'), ('衬衫', 'chènshān', 'áo sơ mi'), ('手表', 'shǒubiǎo', 'đồng hồ đeo tay')], 3, note='……多少钱？ · ……怎么样？'))
out.append(grid_slide('Từ vựng mở rộng · 颜色 · Màu sắc', [('红色', 'hóngsè', 'màu đỏ'), ('白色', 'báisè', 'màu trắng'), ('黑色', 'hēisè', 'màu đen'), ('绿色', 'lǜsè', 'màu xanh lá')], 2, note='我喜欢 + màu + 的衣服'))
out += ket([SACH1, SACH2, SACH3], [], [('số + 块 + số + 毛 + số + 分', '苹果三块五一斤。'), ('S + 很 / 真 / 不 + Adj', '这儿的苹果真便宜！'), ('……怎么样？', '这件衣服怎么样？')], ('Quay video đóng vai mua hoa quả hoặc quần áo với một bạn', 'Ghi giá 5 món đồ bằng chữ Hán'), 11)
xong(out)
