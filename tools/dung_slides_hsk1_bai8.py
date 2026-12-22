"""HSK 1 · Bài 8 · 我爸爸也在医院工作 — Giảng Đường (khung tools/hsk1_khung.py). Theo sách tr.054–060 (PDF 70–76) + ảnh PPT NXB bài 8.
Chạy: python3 tools/chuan_bi_hsk1_bai8.py && python3 tools/dung_slides_hsk1_bai8.py"""
import os
os.environ['YY_KEY'] = '8'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk1_khung.py')).read())
REVIEW_TITLE = 'Ôn tập · 复习 Bài 6–7'
V = {
 '房间': ('fángjiān', 'dt.', 'căn phòng', 'fangjian', [('户', 'Bộ hộ: cửa (房)'), ('门', 'Bộ môn: cửa (间)')], ['我的房间'], ['这是我的房间。', '姐姐的房间很好看。'], 'h-fangjian.webp'),
 '外': ('wài', 'dt.', 'ngoài, bên ngoài', 'wai', [('夕', 'Bộ tịch: chiều tối'), ('卜', 'Bộ bốc: xem bói')], ['房间外'], ['他在房间外。', '家外有一个超市。'], 'h-wai.webp'),
 '只': ('zhī', 'lượng.', 'con (chim, chó, hổ…)', 'zhi', [('口', 'Bộ khẩu: miệng'), ('八', 'Bộ bát: số tám')], ['一只', '两只'], ['我家有一只小猫。', '他有两只猫。'], 'h-zhi.webp'),
 '小': ('xiǎo', 'tt.', 'nhỏ, bé', 'xiao', [('亅', 'Bộ quyết: nét sổ móc'), ('八', 'hai nét hai bên')], ['很小'], ['这个房间很小。', '我的手机很小。'], 'h-xiao.webp'),
 '猫': ('māo', 'dt.', 'mèo', 'mao', [('犭', 'Bộ khuyển: thú'), ('苗', 'miáo (gợi âm)')], ['一只猫', '小猫'], ['他有两只猫。', '我喜欢小猫。'], 'h-mao.webp'),
 '没': ('méi', 'phó.', 'không, chưa', 'mei', [('氵', 'Bộ thủy: nước'), ('殳', 'Bộ thù: binh khí')], ['没去'], ['我没去超市。', '他今天没上班。'], 'h-mei.webp'),
 '看见': ('kànjiàn', 'đgt.', 'nhìn thấy, trông thấy', 'kanjian', [('目', 'Bộ mục: mắt (看)'), ('见', 'Bộ kiến: thấy')], ['没看见'], ['你看见我的手机吗？', '我没看见小猫。'], 'h-kanjian.webp'),
 '桌子': ('zhuōzi', 'dt.', 'bàn, cái bàn', 'zhuozi', [('木', 'Bộ mộc: gỗ (桌)'), ('子', 'Bộ tử: con')], ['小桌子'], ['这个桌子很小。', '房间里有两个桌子。'], 'h-zhuozi.webp'),
 '下': ('xià', 'dt.', 'dưới, bên dưới', 'xia', [('一', 'Bộ nhất'), ('卜', 'Bộ bốc')], ['桌子下'], ['猫在桌子下。', '桌子下有一只猫。'], 'h-xia.webp'),
 '漂亮': ('piàoliang', 'tt.', 'đẹp, xinh đẹp', 'piaoliang', [('氵', 'Bộ thủy: nước (漂)'), ('亠', 'Bộ đầu (亮)')], ['真漂亮'], ['这只小猫真漂亮！', '姐姐的房间很漂亮。'], 'h-piaoliang.webp'),
 '在': ('zài', 'giới.', 'ở, tại', 'zai', [('土', 'Bộ thổ: đất'), ('丨', 'nét sổ')], ['在家做饭'], ['妈妈在家做饭。', '你在哪儿上课？'], 'h-zai.webp'),
 '学校': ('xuéxiào', 'dt.', 'trường học', 'xuexiao', [('子', 'Bộ tử: con (学)'), ('木', 'Bộ mộc: gỗ (校)')], ['在学校', '去学校'], ['你的学校真漂亮！', '我们在学校上课。'], 'h-xuexiao.webp'),
 '书店': ('shūdiàn', 'dt.', 'hiệu sách, nhà sách', 'shudian', [('乛', 'nét đầu (书)'), ('广', 'Bộ nghiễm: mái nhà (店)')], ['去书店', '书店里'], ['学校里有一个书店。', '我在书店外。'], 'h-shudian.webp'),
 '前': ('qián', 'dt.', 'phía trước', 'qian', [('月', 'Bộ nguyệt'), ('刂', 'Bộ đao: con dao')], ['书店前', '学校前'], ['老师在学校前。', '我们在书店前见。'], 'h-qian.webp'),
 '能': ('néng', 'đtnn.', 'có thể', 'neng', [('月', 'Bộ nguyệt'), ('匕', 'Bộ chủy: cái thìa')], ['能去', '不能去'], ['明天你能去学校吗？', '我今天有事，不能去。'], 'h-neng.webp'),
 '到': ('dào', 'đgt.', 'đến', 'dao', [('至', 'zhì: tới'), ('刂', 'Bộ đao: con dao')], ['到学校', '到家'], ['你几点能到学校？', '我三点能到。'], 'h-dao.webp'),
 '午饭': ('wǔfàn', 'dt.', 'bữa trưa', 'wufan', [('十', 'Bộ thập (午)'), ('饣', 'Bộ thực: ăn (饭)')], ['吃午饭', '做午饭'], ['我在家吃午饭。', '午饭你想吃什么？'], 'h-wufan.webp'),
 '饭': ('fàn', 'dt.', 'cơm', 'fan', [('饣', 'Bộ thực: ăn'), ('反', 'fǎn (gợi âm)')], ['吃饭', '做饭'], ['我们去吃饭吧。', '爸爸在家做饭。'], 'h-fan.webp'),
 '大': ('dà', 'tt.', 'lớn, to', 'da', [('大', 'Bộ đại: to lớn'), ('人', 'Bộ nhân: người')], ['很大', '大医院'], ['这个书店很大。', '那边有一个大超市。'], 'h-da.webp'),
 '病人': ('bìngrén', 'dt.', 'bệnh nhân', 'bingren', [('疒', 'Bộ nạch: bệnh tật (病)'), ('人', 'Bộ nhân: người')], ['一个病人'], ['医院里有很多病人。', '这个病人是我同学。'], 'h-bingren.webp'),
 '多': ('duō', 'tt.', 'nhiều', 'duo', [('夕', 'Bộ tịch: chiều tối'), ('夕', 'hai chữ 夕 chồng nhau')], ['很多', '人很多'], ['大医院病人多。', '超市里人很多。'], 'h-duo.webp'),
 '医生': ('yīshēng', 'dt.', 'bác sĩ', 'yisheng', [('匚', 'Bộ phương: hộp (医)'), ('生', 'shēng: sinh')], ['一个医生'], ['他爸爸是医生。', '医生非常忙。'], 'h-yisheng.webp'),
 '工作': ('gōngzuò', 'đgt.', 'làm việc', 'gongzuo', [('工', 'Bộ công: người thợ'), ('亻', 'Bộ nhân đứng: người (作)')], ['在医院工作'], ['我爸爸在医院工作。', '老师在学校工作。'], 'h-gongzuo.webp'),
 '胡医生': ('Hú yīshēng', 'dt. riêng', 'bác sĩ Hồ', 'huyisheng', [('月', 'Bộ nguyệt (胡)'), ('匚', 'Bộ phương: hộp (医)')], [], [], 'av-huyisheng.webp'),
}
SACH1 = ['房间', '外', '只', '小', '猫', '没', '看见', '桌子', '下', '漂亮']; SACH2 = ['在', '学校', '书店', '前', '能', '到', '午饭']; SACH3 = ['饭', '大', '病人', '多', '医生', '工作']
for h in V: V_MEAN[h] = V[h][2]
kiem_vd(SACH1 + SACH2 + SACH3, ['猫', '小'])
K1 = [lo('白家月', '房间外有一只小猫。', 'Bên ngoài phòng có một con mèo nhỏ.', 'k1-1'), lo('陈天中', ['我没看见，', '它在哪儿呢？'], ['Mình không nhìn thấy,', 'nó ở đâu thế?'], 'k1-2'),
      lo('白家月', '它在桌子下呢。', 'Nó ở dưới cái bàn kìa.', 'k1-3'), lo('陈天中', '这只小猫真漂亮！', 'Con mèo nhỏ này xinh thật!', 'k1-4')]
K2 = [lo('白家月', '我们在哪儿见呢？', 'Chúng mình gặp nhau ở đâu nhỉ?', 'k2-1'), lo('李文', '在学校书店前见吧。', 'Ở trước cửa hiệu sách của trường nhé.', 'k2-2'),
      lo('白家月', ['好的。', '下午两点你能到吗？'], ['Ừ.', '2 giờ chiều bạn đến được không?'], 'k2-3'), lo('李文', ['我能到。', '我在学校吃午饭。'], ['Mình đến được.', 'Mình ăn trưa ở trường.'], 'k2-4')]
K3 = [lo('刘明', '小胡，还没吃饭呢？', 'Tiểu Hồ, em vẫn chưa ăn cơm à?', 'k3-1'), lo('胡医生', '没吃呢。', 'Em chưa ăn ạ.', 'k3-2'),
      lo('刘明', ['大医院病人多，', '医生非常忙。'], ['Ở bệnh viện lớn, bệnh nhân rất đông,', 'bác sĩ cực kỳ bận.'], 'k3-3'),
      lo('胡医生', ['是的。我爸爸也在医院', '工作，他也非常忙。'], ['Vâng. Bố em cũng làm việc ở bệnh viện,', 'ông ấy cũng bận lắm.'], 'k3-4'),
      lo('刘明', '你家有两个医生？', 'Nhà em có hai bác sĩ cơ à?', 'k3-5'), lo('胡医生', '对。', 'Vâng.', 'k3-6')]
BK1 = ('在王一飞家', 'Bạch Gia Nguyệt và Trần Thiên Trung đến thăm nhà Vương Nhất Phi.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在教室里', 'Tan học, Bạch Gia Nguyệt gọi điện cho Lý Văn.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在医院里', 'Lưu Minh trò chuyện với đồng nghiệp là bác sĩ Hồ.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
TEN = ('我爸爸也在医院工作', 'Wǒ bàba yě zài yīyuàn gōngzuò', 'Bố em cũng làm việc ở bệnh viện')
out = [cover_hsk1('第八课', TEN[0], 'Bài 8 · ' + TEN[2]), banner(B1, 8, *TEN, M + 'nhom-bia.webp')]
fit_titles(*out)
out.append(objectives(TEN[0], TEN[2], TEN[1], [('猫在桌子下。', 'Phương vị từ: 上, 下, 里, 外, 前, 后'), ('我在学校吃午饭。', 'Giới từ “在”: làm gì ở đâu'), ('你能到吗？', 'Động từ năng nguyện “能”: có thể'), ('他是医生。', 'Nói về nơi làm việc, vị trí đồ vật')]))
V_MEAN.update({'现在': 'bây giờ', '电影院': 'rạp chiếu phim', '晚上': 'buổi tối', '超市': 'siêu thị', '好吃': 'ngon'})
out.append(noi5('Ôn tập · 复习 · Nối từ (Bài 6–7)', ['现在', '电影院', '晚上', '超市', '好吃'], 81))
out.append(review_qa('你早上几点上课？', '我早上……点上课。', ('hong', 'yaoyao')))
out.append(review_qa('下课后你想去哪儿？', '下课后我想去……。', ('mac', 'yaoyao')))
out.append(guess([('小猫', 'xiǎo māo'), ('学校', 'xuéxiào'), ('书店', 'shūdiàn'), ('医生', 'yīshēng'), ('桌子', 'zhuōzi'), ('房间', 'fángjiān')],
                 [(2, M + 'ws-1.webp'), (5, M + 'ws-2.webp'), (1, M + 'ws-3.webp'), (0, M + 'ws-4.webp'), (3, M + 'ws-5.webp'), (4, M + 'ws-6.webp')]))
out += [word_cards_n('Danh từ riêng · 专有名词', ['胡医生'], M + 'w-huyisheng.mp3'), proper2('胡医生')]
sau1 = {
 '只': [mr_slide('Mở rộng · 这 / 那 / 几 + 只', 'h-zhi.webp', [('一只', 'yì zhī', 'một con', '一只小猫'), ('这只', 'zhè zhī', 'con này', '这只小猫真好看。'), ('几只', 'jǐ zhī', 'mấy con', '你家有几只猫？')], note='这 / 那 / 几 + 只 + N')],
 '没': [mr_slide('Mở rộng · 没 · 不', 'h-mei.webp', [('没去', 'méi qù', 'đã không đi / chưa đi', '我今天没去超市。'), ('不去', 'bú qù', 'không đi (không muốn, không định)', '我明天不去超市。'), ('还没……呢', 'hái méi… ne', 'vẫn chưa…', '我还没下班呢。')], note='S + 没 + V　·　S + 还没 + V + 呢')],
 '下': [grid_slide('Mở rộng · Phương vị từ', [('上 · 上边', 'shàng · shàngbian', 'trên'), ('里 · 里边', 'lǐ · lǐbian', 'trong'), ('前 · 前边', 'qián · qiánbian', 'trước'), ('下 · 下边', 'xià · xiàbian', 'dưới'), ('外 · 外边', 'wài · wàibian', 'ngoài'), ('后 · 后边', 'hòu · hòubian', 'sau')], 3, note='N + 上 / 下 / 里 / 外 / 前 / 后')],
}
gr1 = [np_('Phương vị từ', [('房间里有一只小猫。', ['里'], 'Trong phòng có một con mèo nhỏ.'), ('我们去书店外吧。', ['外'], 'Chúng ta ra ngoài hiệu sách đi. (书店 shūdiàn: hiệu sách)'), ('小雪的手机在桌子上呢。', ['上'], 'Điện thoại của Tiểu Tuyết ở trên bàn đấy.')]),
       boxes('Ngữ pháp · 方位词', 'Chỉ phương hướng, vị trí: 上、下、里、外、前、后、外边.', [{'h': 'N + 上/下/里/外…', 'f': 'Danh từ đứng TRƯỚC', 'm': 'trên bàn = 桌子上 (bàn + trên)', 'ex': ['桌子上', '房间外'], 'hl': ['上', '外']},
                                                       {'h': '……在……', 'f': 'A + 在 + N + 方位词', 'm': 'A ở trên / dưới / trong…', 'ex': ['手机在桌子上。', '小猫在桌子下。'], 'hl': ['在', '上', '下']}], '✓ 桌子上　✗ 上桌子　·　Sau danh từ, 上 / 里 đọc thanh nhẹ')]
out += bai_khoa(1, BK1, K1, (), SACH1, sau1, ['房间', '小', '看见', '桌子', '漂亮'], cuoi=gr1, hoi=[('小猫在哪儿？', '它在桌子下。'), ('小猫漂亮吗？', '这只小猫真漂亮。')])
sau2 = {
 '在': [np_('Giới từ “在”', [('我在学校吃午饭。', ['在学校'], 'Mình ăn trưa ở trường. (学校 xuéxiào: trường · 午饭: bữa trưa)'), ('他爸爸在医院工作。', ['在医院'], 'Bố anh ấy làm việc ở bệnh viện.'), ('你在哪儿买菜？', ['在哪儿'], 'Bạn mua thức ăn ở đâu?')]),
        boxes('Ngữ pháp · 介词“在”', 'Giới từ “在” + nơi chốn đứng TRƯỚC động từ: làm việc gì ở đâu.', [{'h': '在 (giới từ)', 'f': 'S + 在 + nơi chốn + V', 'm': 'làm gì Ở ĐÂU', 'ex': ['我在家做饭。', '妈妈在超市买菜。'], 'hl': ['在']},
                                                       {'h': '在 (động từ)', 'f': 'S + 在 + nơi chốn', 'm': 'ở đâu (Bài 7)', 'ex': ['我在家。', '妈妈在超市。'], 'hl': ['在']}], '✓ 我在学校吃午饭。　✗ 我吃午饭在学校。')],
 '书店': [mr_slide('Mở rộng · 学校 · 书店', 'h-shudian.webp', [('学校里', 'xuéxiào li', 'trong trường', '学校里有一个书店。'), ('书店里', 'shūdiàn li', 'trong hiệu sách', '书店里有很多人。'), ('书店外', 'shūdiàn wài', 'ngoài hiệu sách', '李文在书店外。')], note='Nơi chốn + 里 / 外')],
 '前': [mr_slide('Mở rộng · 前 ⟷ 后', 'h-qian.webp', [('前边', 'qiánbian', 'phía trước', '医院在学校前边。'), ('后边', 'hòubian', 'phía sau', '学校在医院后边。')], note='A 在 B 前边 ⟷ B 在 A 后边')],
 '能': [np_('“能”', [('下午两点你能到吗？', ['能'], '2 giờ chiều bạn đến được không? (到 dào: đến)'), ('爸爸能去。', ['能'], 'Bố đi được.'), ('我不能去学校吃午饭。', ['不能'], 'Mình không đến trường ăn trưa được.')]),
        boxes('Ngữ pháp · 能愿动词“能”', '“能” đứng trước động từ: có năng lực, có điều kiện hoặc có khả năng làm việc gì.', [{'h': '能 ＋', 'f': 'S + 能 + V', 'm': 'có thể …', 'ex': ['我能去。', '爸爸能做饭。'], 'hl': ['能']}, {'h': '能 －', 'f': 'S + 不能 + V', 'm': 'không thể …', 'ex': ['我不能去。', '他不能上班。'], 'hl': ['不能']},
                                                       {'h': '能 ？', 'f': 'S + 能 + V + 吗？', 'm': '… được không?', 'ex': ['你能去吗？', '他能做饭吗？'], 'hl': ['能', '吗']}], '会: biết làm (nhờ học)　·　能: có thể, có điều kiện làm')],
 '到': [mr_slide('Mở rộng · 到 + nơi chốn', 'h-dao.webp', [('到学校', 'dào xuéxiào', 'đến trường', '我八点到学校。'), ('到家', 'dào jiā', 'về đến nhà', '爸爸晚上七点到家。'), ('几点到', 'jǐ diǎn dào', 'mấy giờ đến', '你几点能到？')], note='thời gian + 到 + nơi chốn')],
 '午饭': [mr_slide('Mở rộng · 早饭 · 午饭 · 晚饭', 'h-wufan.webp', [('早饭', 'zǎofàn', 'bữa sáng', '我七点吃早饭。'), ('午饭', 'wǔfàn', 'bữa trưa', '我在学校吃午饭。'), ('晚饭', 'wǎnfàn', 'bữa tối', '我在家吃晚饭。')], note='吃 / 做 + 早饭 · 午饭 · 晚饭')],
}
out += bai_khoa(2, BK2, K2, (), SACH2, sau2, ['学校', '书店', '前', '能', '午饭'],
                chon=[('白家月和李文在___见。', ['家里', '书店里', '书店前'], 2), ('李文下午___能到。', ['两点', '两点半', '三点后'], 0)])
sau3 = {
 '大': [mr_slide('Mở rộng · 大 ⟷ 小', 'h-xiao.webp', [('大', 'dà', 'lớn, to', '这个房间很大。'), ('小', 'xiǎo', 'nhỏ, bé', '我的房间很小。'), ('大不大', 'dà bu dà', 'to không', '你家大不大？')], note='大 ⟷ 小')],
 '多': [mr_slide('Mở rộng · 多 ⟷ 少', 'h-duo.webp', [('很多', 'hěn duō', 'rất nhiều', '学校里有很多学生。'), ('很少', 'hěn shǎo', 'rất ít', '今天病人很少。')], note='多 (nhiều) ⟷ 少 (shǎo: ít)')],
 '医生': [mr_slide('Mở rộng · Cách xưng hô', 'av-huyisheng.webp', [('胡医生', 'Hú yīshēng', 'bác sĩ Hồ', '胡医生非常忙。'), ('王老师', 'Wáng lǎoshī', 'cô Vương', '王老师在学校。'), ('小胡', 'Xiǎo Hú', 'Tiểu Hồ (thân mật)', '小胡，你好！')], note='họ + 医生 / 老师　·　小 + họ')],
}
out += bai_khoa(3, BK3, K3, (3,), SACH3, sau3, ['饭', '病人', '多', '医生', '工作'], chon=[('大医院里___。', ['人很少', '病人多', '医生不忙'], 1), ('胡医生家有___医生。', ['一个', '两个', '三个'], 1)],
                hoi=[('胡医生的爸爸在哪儿工作？', '他在医院工作。'), ('胡医生的爸爸工作忙吗？', '他工作非常忙。')])
TH = 'Bài tập tổng hợp · 综合练习'
out.append(fill_multi(TH, '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['哪儿', '在', '桌子', '书店', '能'],
                      [['胡医生的爸爸', '在', '医院工作。'], ['我下午两点', '能', '到学校。'], ['陈天中：小猫在', '哪儿', '呢？　白家月：小猫在', '桌子', '下。'], ['白家月：我们去', '书店', '，你去吗？', '|', '李　文：我现在有事，不能去。']]))
out.append(pic_fill_ngang(TH, '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).', [('mt-1.webp', '医生', '非常忙', '。'), ('mt-2.webp', '我们在', '书店', '见吧。'), ('mt-3.webp', '你', '能', '去', '超市', '吗？'), ('mt-4.webp', '桌子上', '有一只猫', '。')]))
LN = ('Luyện tập bài khóa', 'Luyện nói theo cặp')
out.append(pair_slide(*LN, 'Hai người một nhóm, chọn một đồ vật, hỏi đáp vị trí của đồ vật đó:', '在 + danh từ + 上 / 下 / 里 / 外', '你的手机在哪儿？——我的手机在桌子上。', 'Điện thoại của bạn ở đâu? — Điện thoại của mình ở trên bàn.'))
out.append(pair_slide(*LN, 'Hai người một nhóm, hẹn gặp nhau theo tình huống thực tế:', 'Hỏi nơi gặp, giờ gặp, dùng 在 và 能', '我们在哪儿见？——在学校前见吧。', 'Chúng mình gặp nhau ở đâu? — Gặp ở trước trường nhé.'))
out.append(pair_slide('Luyện nói · 课堂活动', 'Hoạt động hai người', 'Dùng các từ sau để hội thoại:', '哪儿 · 东西 · 呢 · 下 · 小猫 · 吃 · 在', '你的手机呢？——我的手机在家里。', 'Còn điện thoại của bạn? — Điện thoại của mình ở trong nhà.'))
DOAN = [('大家好！我叫阮文安，我是学生。我家有四口人，爸爸、妈妈、妹妹和我。', 'Chào mọi người! Mình tên là Nguyễn Văn An, mình là học sinh. Nhà mình có bốn người: bố, mẹ, em gái và mình.'),
        ('我爸爸是医生，他在一个大医院工作。医院里病人很多，他非常忙。我妈妈在书店工作，书店在我们学校外边。', 'Bố mình là bác sĩ, bố làm việc ở một bệnh viện lớn. Trong bệnh viện rất đông bệnh nhân, bố cực kỳ bận. Mẹ mình làm việc ở hiệu sách, hiệu sách ở bên ngoài trường mình.'),
        ('我和妹妹早上八点上课，在学校吃午饭，下午四点半下课。晚上我们在家吃饭，妈妈做的菜非常好吃。', 'Mình và em gái 8 giờ sáng vào học, ăn trưa ở trường, 4 rưỡi chiều tan học. Buổi tối nhà mình ăn cơm ở nhà, món mẹ nấu cực kỳ ngon.'),
        ('我家还有一只小猫，它很小，也很漂亮。你看，它在桌子下呢！我们很喜欢它。', 'Nhà mình còn có một con mèo nhỏ, nó rất bé và cũng rất xinh. Bạn nhìn kìa, nó đang ở dưới bàn đấy! Cả nhà mình rất thích nó.')]
kiem_noi([z for z, _ in DOAN], ('阮文安',))
out += bai_noi('我的家人 · Gia đình mình', 'Giới thiệu gia đình trong khoảng 1 phút: ai làm nghề gì, làm việc ở đâu.', DOAN, tab='Luyện nói · 课堂活动')
GR = 'Ngữ pháp · 语法 · '
out.append(fill_multi(GR + '在 · 能 · 没 · 不', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['在', '能', '没', '不'], [['我哥哥', '在', '学校工作。'], ['我今天有课，', '不', '能去看电影。'], ['我', '没', '看见你的小猫。'], ['明天早上八点你', '能', '到医院吗？']], grammar=True))
out.append(order_slide(GR + '连词成句', [(['在', '工作', '爸爸', '医院'], '爸爸在医院工作。', 'Bố làm việc ở bệnh viện.'), (['下', '小猫', '桌子', '在'], '小猫在桌子下。', 'Con mèo ở dưới bàn.'), (['到', '你', '吗', '能', '两点'], '你两点能到吗？', '2 giờ bạn đến được không?'), (['有', '房间里', '两只', '猫'], '房间里有两只猫。', 'Trong phòng có hai con mèo.')]))
out.append(bo_thu([('猫', '犭 + 苗', '→ māo'), ('没', '氵 + 殳', '→ méi'), ('漂', '氵 + 票', '→ piào'), ('桌', '卜 + 日 + 木', '→ zhuō')], '犭  氵', 'quǎnzìpáng · sāndiǎnshuǐ', 'Các chữ có 犭 / 氵 liên quan đến gì?', '犭: con vật (猫, 狗) · 氵: nước (没, 漂, 法, 泰 có 氺)'))
out.append(tap_viet([('外', 'wài', '房间外', '他在房间外。'), ('前', 'qián', '书店前', '我们在书店前见。'), ('能', 'néng', '不能', '我明天不能去。'), ('饭', 'fàn', '吃饭', '我们去吃饭吧。')]))
out.append(grid_slide('Từ vựng mở rộng · 职业 · Nghề nghiệp', [('护士', 'hùshi', 'y tá'), ('司机', 'sījī', 'tài xế'), ('工人', 'gōngrén', 'công nhân'), ('经理', 'jīnglǐ', 'giám đốc, quản lý'), ('警察', 'jǐngchá', 'cảnh sát'), ('律师', 'lǜshī', 'luật sư')], 3, note='他是……，他在……工作。'))
out.append(grid_slide('Từ vựng mở rộng · 地点 · Nơi chốn', [('左边', 'zuǒbian', 'bên trái'), ('右边', 'yòubian', 'bên phải'), ('旁边', 'pángbiān', 'bên cạnh'), ('公园', 'gōngyuán', 'công viên'), ('银行', 'yínháng', 'ngân hàng'), ('门口', 'ménkǒu', 'cửa ra vào')], 3, note='A 在 B 左边 / 右边 / 旁边'))
out += ket([SACH1, SACH2, SACH3], ['胡医生'], [('N + 上 / 下 / 里 / 外 / 前 / 后', '小猫在桌子下。'), ('S + 在 + nơi chốn + V', '我爸爸在医院工作。'), ('S + 能 / 不能 + V', '下午两点你能到吗？')],
           ('Quay video giới thiệu gia đình: bố mẹ làm nghề gì, làm việc ở đâu', 'Tả vị trí 5 đồ vật trong phòng em bằng tiếng Trung'), 9)
xong(out)
