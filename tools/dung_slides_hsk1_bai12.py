"""HSK 1 · Bài 12 · 昨天下雪了 — Giảng Đường (khung tools/hsk1_khung.py). Theo sách tr.086–093 (PDF 102–109) + ảnh PPT NXB."""
import os
os.environ['YY_KEY'] = '12'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk1_khung.py')).read())
REVIEW_TITLE = 'Ôn tập · 复习 Bài 10–11'
V = {
 '天气': ('tiānqì', 'dt.', 'thời tiết', 'tianqi', [('大', 'Bộ đại: to (天)'), ('气', 'Bộ khí: hơi')], [], ['今天天气怎么样？', '今天天气很好。'], 'h-tianqi.webp'),
 '这里': ('zhèlǐ', 'đt.', 'ở đây, chỗ này', 'zheli', [('辶', 'Bộ sước: bước đi (这)'), ('里', 'Bộ lý: làng (里)')], [], ['这里的天气真好。', '这里有一只小猫。'], 'h-zheli.webp'),
 '天': ('tiān', 'dt./lượng.', 'trời, thời tiết; ngày', 'tian', [('大', 'Bộ đại: to'), ('一', 'nét ngang')], [], ['今天的天真好看。', '这里的天不太好。'], 'h-tian.webp'),
 '下雨': ('xià yǔ', 'đgt.', 'mưa, mưa rơi', 'xiayu', [('一', 'nét ngang (下)'), ('雨', 'Bộ vũ: mưa')], [], ['外边在下雨呢。', '明天会下雨吗？'], 'h-xiayu.webp'),
 '了': ('le', 'trợ.', '(cuối câu) có thay đổi mới', 'le', [('乛', 'nét ngang móc'), ('亅', 'nét sổ móc')], [], ['下雨了。', '八点了，我们去上课吧。'], 'h-le.webp'),
 '雨': ('yǔ', 'dt.', 'mưa', 'yu', [('雨', 'Bộ vũ: mưa'), ('丶', 'các giọt mưa')], [], ['外边的雨很大。', '雨大不大？'], 'h-yu.webp'),
 '有点儿': ('yǒudiǎnr', 'phó.', 'hơi, hơi… một chút', 'youdianr', [('月', 'Bộ nguyệt (有)'), ('灬', 'Bộ hỏa: lửa (点)')], [], ['我今天有点儿忙。', '这件衣服有点儿贵。'], 'h-youdianr.webp'),
 '觉得': ('juéde', 'đgt.', 'cảm thấy, thấy', 'juede', [('见', 'Bộ kiến: thấy (觉)'), ('彳', 'Bộ xích: bước chân (得)')], [], ['你觉得这个菜怎么样？', '我觉得这个电影很好看。'], 'h-juede.webp'),
 '冷': ('lěng', 'tt.', 'lạnh', 'leng', [('冫', 'Bộ băng: nước đá'), ('令', 'lìng (gợi âm)')], [], ['今天有点儿冷。', '你觉得冷吗？'], 'h-leng.webp'),
 '下': ('xià', 'đgt.', '(mưa, tuyết…) rơi', 'xia', [('一', 'nét ngang'), ('卜', 'Bộ bốc')], [], ['昨天下大雨了。', '雨还在下呢。'], 'h-xia.webp'),
 '雪': ('xuě', 'dt.', 'tuyết', 'xue', [('雨', 'Bộ vũ: mưa'), ('彐', 'Bộ ký (phần dưới)')], [], ['外边下雪了。', '昨天的雪很大。'], 'h-xue.webp'),
 '来': ('lái', 'đgt.', 'đến', 'lai', [('一', 'nét ngang'), ('米', 'gần giống chữ 米')], [], ['他明天来我家。', '你今天来不来学校？'], 'h-lai.webp'),
 '公司': ('gōngsī', 'dt.', 'công ty', 'gongsi', [('八', 'Bộ bát (公)'), ('口', 'Bộ khẩu: miệng (司)')], [], ['我在这家公司工作。', '他今天没来公司。'], 'h-gongsi.webp'),
 '生病': ('shēng bìng', 'đgt.', 'ốm, bị ốm, bị bệnh', 'shengbing', [('生', 'Bộ sinh'), ('疒', 'Bộ nạch: bệnh (病)')], [], ['他生病了，没来公司。', '你生病了吗？'], 'h-shengbing.webp'),
 '看病': ('kàn bìng', 'đgt.', 'khám bệnh', 'kanbing', [('目', 'Bộ mục: mắt (看)'), ('疒', 'Bộ nạch: bệnh (病)')], [], ['他去医院看病了。', '你生病了，去看病吧。'], 'h-kanbing.webp'),
 '病': ('bìng', 'đgt.', 'ốm, bị ốm, bị bệnh', 'bing', [('疒', 'Bộ nạch: bệnh'), ('丙', 'bǐng (gợi âm)')], [], ['妹妹病了。', '我病了，不能去上班。'], 'h-bing.webp'),
 '一点儿': ('yìdiǎnr', 'sl.', 'một chút, một ít', 'yidianr', [('灬', 'Bộ hỏa: lửa (点)'), ('儿', 'Bộ nhi')], [], ['我想买一点儿水果。', '你吃一点儿东西吧。'], 'h-yidianr.webp'),
 '药': ('yào', 'dt.', 'thuốc', 'yao', [('艹', 'Bộ thảo: cỏ'), ('约', 'yuē (phần dưới)')], [], ['你吃药了吗？', '这个药多少钱？'], 'h-yao.webp'),
 '回': ('huí', 'đgt.', 'về, quay về', 'hui', [('囗', 'Bộ vi: vây quanh'), ('口', 'Bộ khẩu: miệng')], [], ['你几点回家？', '我三点回公司。'], 'h-hui.webp'),
 '再': ('zài', 'phó.', 'rồi mới, sau đó', 'zai', [('一', 'nét ngang'), ('冂', 'Bộ quynh')], [], ['你吃饭后再吃药。', '下雨了，我们明天再去吧。'], 'h-zai.webp'),
 '喝': ('hē', 'đgt.', 'uống', 'he', [('口', 'Bộ khẩu: miệng'), ('曷', 'hé (gợi âm)')], [], ['你想喝什么？', '妹妹喜欢喝牛奶。'], 'h-he.webp'),
 '热': ('rè', 'tt.', 'nóng, ấm', 're', [('扌', 'Bộ thủ: tay'), ('灬', 'Bộ hỏa: lửa')], [], ['今天太热了！', '你觉得热不热？'], 'h-re.webp'),
 '水': ('shuǐ', 'dt.', 'nước', 'shui', [('水', 'Bộ thủy: nước'), ('亅', 'nét sổ móc')], [], ['我想喝水。', '多喝一点儿热水吧。'], 'h-shui.webp'),
}
SACH1 = ['天气', '这里', '天', '下雨', '了', '雨', '有点儿', '觉得', '冷']; SACH2 = ['下', '雪', '来', '公司', '生病', '看病']; SACH3 = ['病', '一点儿', '药', '天', '回', '再', '喝', '热', '水']
for h in V: V_MEAN[h] = V[h][2]
V_MEAN['了'] = 'trợ từ: có thay đổi mới'
kiem_vd(SACH1 + SACH2 + SACH3)
K1 = [lo('王一雪', '今天天气怎么样？', 'Hôm nay thời tiết thế nào?', 'k1-1'), lo('王一飞', ['这里的天不太好，', '下雨了。'], ['Thời tiết ở đây không ổn lắm,', 'mưa rồi ạ.'], 'k1-2'), lo('王一雪', '雨大吗？', 'Mưa to không?', 'k1-3'), lo('王一飞', '有点儿大，我觉得很冷。', 'Hơi to ạ, em cảm thấy rất lạnh.', 'k1-4')]
K2 = [lo('王一雪', '昨天下雪了。', 'Hôm qua tuyết rơi rồi.', 'k2-1'), lo('杨同乐', '是的，太冷了。', 'Đúng vậy, trời lạnh quá.', 'k2-2'), lo('王一雪', ['你昨天没来公司，', '生病了？'], ['Hôm qua em không đến công ty,', 'bị ốm à?'], 'k2-3'), lo('杨同乐', ['对，我昨天去医院', '看病了。'], ['Vâng, hôm qua em đi bệnh viện', 'khám bệnh.'], 'k2-4')]
K3 = [lo('杨同乐', '医生，我病了。', 'Thưa bác sĩ, tôi bị ốm rồi.', 'k3-1'), lo('胡医生', '我看看。你觉得怎么样？', 'Để tôi khám xem. Anh cảm thấy thế nào?', 'k3-2'), lo('杨同乐', '我很冷。', 'Tôi rất lạnh.', 'k3-3'),
      lo('胡医生', ['好的，吃一点儿药，', '今天休息半天吧。'], ['Được rồi, uống một ít thuốc nhé,', 'hôm nay nghỉ ngơi nửa ngày nhé.'], 'k3-4'), lo('杨同乐', '好的。', 'Vâng.', 'k3-5'), lo('胡医生', '回家后再喝些热水。', 'Sau khi về nhà nhớ uống thêm ít nước ấm nhé.', 'k3-6')]
BK1 = ('打电话', 'Vương Nhất Tuyết gọi điện cho Vương Nhất Phi, hỏi thăm tình hình chỗ cô ấy.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在公司', 'Vương Nhất Tuyết và Dương Đồng Lạc trò chuyện trong thang máy công ty.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在医院', 'Hôm qua, bác sĩ Hồ khám bệnh cho Dương Đồng Lạc.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
TEN = ('昨天下雪了', 'Zuótiān xià xuě le', 'Hôm qua tuyết rơi rồi')
out = [cover_hsk1('第十二课', TEN[0], 'Bài 12 · ' + TEN[2]), banner(B1, 12, *TEN, M + 'nhom-bia.webp')]
fit_titles(*out)
out.append(objectives(TEN[0], TEN[2], TEN[1], [('今天天气怎么样？', 'Hỏi và miêu tả thời tiết'), ('医生，我病了。', 'Miêu tả ngắn gọn tình trạng ốm'), ('下雨了。昨天下雪了。', 'Trợ từ ngữ khí “了 (1)”'), ('太冷了！', 'Cấu trúc “太……了”')]))
V_MEAN.update({'时候': 'lúc, khi', '正在': 'đang (làm gì)', '昨天': 'hôm qua', '便宜': 'rẻ', '衣服': 'quần áo'})
out.append(noi5('Ôn tập · 复习 · Nối từ (Bài 10–11)', ['时候', '便宜', '正在', '衣服', '昨天'], 121))
out.append(review_qa('你在做什么呢？', '我在……呢。', ('hong', 'yaoyao')))
out.append(review_qa('你几点起床？几点睡觉？', '我……点起床，……点睡觉。', ('mac', 'yaoyao')))
out.append(guess([('下雨', 'xià yǔ'), ('冷', 'lěng'), ('生病', 'shēng bìng'), ('看病', 'kàn bìng'), ('雪', 'xuě'), ('水', 'shuǐ')],
                 [(5, M + 'ws-1.webp'), (3, M + 'ws-2.webp'), (1, M + 'ws-3.webp'), (4, M + 'ws-4.webp'), (2, M + 'ws-5.webp'), (0, M + 'ws-6.webp')]))
sau1 = {
 '天气': [mr_slide('Mở rộng · Hỏi thời tiết', 'h-tianqi.webp', [('天气怎么样', 'tiānqì zěnmeyàng', 'thời tiết thế nào', '明天天气怎么样？'), ('天气很好', 'tiānqì hěn hǎo', 'thời tiết đẹp', '今天天气非常好。'), ('天气不好', 'tiānqì bù hǎo', 'thời tiết xấu', '昨天天气不太好。')], note='thời gian / nơi chốn + 天气 + 怎么样？')],
 '有点儿': [mr_slide('Mở rộng · 有点儿', 'h-youdianr.webp', [('有点儿贵', 'yǒudiǎnr guì', 'hơi đắt', '这个杯子有点儿贵。'), ('有点儿大', 'yǒudiǎnr dà', 'hơi to', '外边的雨有点儿大。'), ('有点儿忙', 'yǒudiǎnr máng', 'hơi bận', '妈妈今天有点儿忙。')], note='有点儿 + tính từ (điều không như ý)')],
 '觉得': [mr_slide('Mở rộng · 觉得', 'h-juede.webp', [('觉得怎么样', 'juéde zěnmeyàng', 'thấy thế nào', '你觉得这本书怎么样？'), ('觉得很好看', 'juéde hěn hǎokàn', 'thấy rất đẹp / hay', '我觉得这件衣服很好看。')], note='S + 觉得 + tính từ / câu')],
}
gr1 = [np_('Câu phi chủ vị', [('下雨了。', ['下雨了'], 'Mưa rồi.'), ('上课了。', ['上课了'], 'Vào học rồi.'), ('真漂亮！', ['真漂亮'], 'Đẹp thật!')]),
       boxes('Ngữ pháp · 非主谓句', 'Câu chỉ có một từ hoặc một cụm từ, không chia chủ ngữ – vị ngữ. Dùng nhiều khi nói.', [{'h': 'Thời tiết', 'f': 'V + (O) + 了。', 'm': 'không cần chủ ngữ', 'ex': ['下雨了。下雪了。', '上课了。下课了。'], 'hl': ['了']}, {'h': 'Cảm thán', 'f': '真 + Adj！', 'm': '… thật!', 'ex': ['真漂亮！', '真好吃！'], 'hl': ['真']}, {'h': 'Lời lịch sự', 'f': '', 'm': 'nói riêng một mình', 'ex': ['对不起！', '没关系！'], 'hl': []}], '下雪 xià xuě: tuyết rơi'),
       np_('了 (1)', [('下雨了。', ['了'], 'Mưa rồi. (lúc nãy chưa mưa)'), ('十二点了，吃午饭吧。', ['了'], '12 giờ rồi, ăn trưa thôi.'), ('弟弟起床了吗？——没起床呢。', ['了', '没'], 'Em trai dậy chưa? — Chưa dậy.')]),
       boxes('Ngữ pháp · 语气助词“了 (1)”', '“了” đứng cuối câu: có thay đổi hoặc xuất hiện tình huống mới.', [{'h': 'Khẳng định', 'f': '…… + 了', 'm': '… rồi', 'ex': ['下雨了。', '十二点了。'], 'hl': ['了']}, {'h': 'Hỏi', 'f': '…… + 了吗？', 'm': '… chưa?', 'ex': ['弟弟起床了吗？', '他去上课了吗？'], 'hl': ['了吗']}, {'h': 'Phủ định', 'f': 'S + 没 + V', 'm': 'chưa…, không… (bỏ 了)', 'ex': ['弟弟没起床。', '他没去上课。'], 'hl': ['没']}], '✓ 他没去。　✗ 他没去了。')]
out += bai_khoa(1, BK1, K1, (), SACH1, sau1, ['天气', '这里', '下雨', '觉得', '冷'], cuoi=gr1, chon=[('王一飞那儿的天气___。', ['很好', '很不好', '不太好'], 2), ('王一飞觉得___。', ['不冷', '很冷', '有点儿冷'], 1)])
sau2 = {
 '雪': [mr_slide('Mở rộng · 下雨 · 下雪', 'h-xia.webp', [('下大雨', 'xià dà yǔ', 'mưa to', '外边在下大雨。'), ('下大雪', 'xià dà xuě', 'tuyết rơi nhiều', '昨天下大雪了。'), ('没下雨', 'méi xià yǔ', 'không mưa', '今天没下雨。')], note='下 + (大) + 雨 / 雪')],
 '来': [mr_slide('Mở rộng · 来 ⟷ 去', 'h-lai.webp', [('来', 'lái', 'đến (về phía mình)', '你来我家吧。'), ('去', 'qù', 'đi (tới nơi khác)', '我去他家。'), ('没来', 'méi lái', 'không đến', '他昨天没来上课。')], note='来 / 去 + nơi chốn + (V)')],
 '看病': [mr_slide('Mở rộng · 生病 → 看病', 'h-kanbing.webp', [('生病了', 'shēng bìng le', 'bị ốm rồi', '爸爸生病了。'), ('去看病', 'qù kàn bìng', 'đi khám bệnh', '他去医院看病。'), ('病人', 'bìngrén', 'bệnh nhân', '医院里的病人很多。')], note='去 + 医院 + 看病')],
}
gr2 = [np_('太……了', [('太冷了！', ['太', '了'], 'Lạnh quá!'), ('这个杯子太小了。', ['太', '了'], 'Cái cốc này nhỏ quá.'), ('我们今天太高兴了！', ['太', '了'], 'Hôm nay chúng mình vui quá!')]),
       boxes('Ngữ pháp · “太……了！”', 'Dùng để cảm thán về mức độ rất cao.', [{'h': 'Cảm thán', 'f': '太 + Adj + 了！', 'm': '… quá!', 'ex': ['太好了！', '太便宜了！'], 'hl': ['太', '了']}, {'h': 'Không vừa ý', 'f': 'S + 太 + Adj + 了', 'm': '… quá mức', 'ex': ['这件衣服太贵了。', '外边太冷了。'], 'hl': ['太', '了']}, {'h': 'Phủ định', 'f': 'S + 不太 + Adj', 'm': 'không… lắm (không có 了)', 'ex': ['今天不太冷。', '天气不太好。'], 'hl': ['不太']}], '很冷: rất lạnh (nói bình thường)　·　太冷了！: lạnh quá! (cảm thán)')]
out += bai_khoa(2, BK2, K2, (), SACH2, sau2, ['雪', '来', '公司', '生病', '看病'], cuoi=gr2, chon=[('杨同乐昨天___了。', ['生病', '上班', '去公司'], 0), ('杨同乐今天___了。', ['在家里', '去医院', '来公司'], 2)], hoi=[('昨天天气怎么样？', '昨天下雪了，太冷了。'), ('杨同乐昨天做什么了？', '他昨天去医院看病了。')])
sau3 = {
 '一点儿': [mr_slide('Mở rộng · 有点儿 ≠ 一点儿', 'h-yidianr.webp', [('有点儿 + Adj', 'yǒudiǎnr', 'hơi…', '今天有点儿冷。'), ('V + 一点儿 + N', 'yìdiǎnr', 'một ít…', '我想买一点儿水果。'), ('Adj + 一点儿', 'yìdiǎnr', '… hơn một chút', '便宜一点儿吧。')], note='有点儿 + tính từ　·　động từ + 一点儿 + danh từ')],
 '药': [mr_slide('Mở rộng · 吃药 · 半天', 'mr-chiyao.webp', [('吃药', 'chī yào', 'uống thuốc', '你吃药了吗？'), ('一天', 'yì tiān', 'một ngày', '我想休息一天。'), ('半天', 'bàntiān', 'nửa ngày', '今天休息半天吧。')], note='số + 天 = … ngày　·　tiếng Trung nói 吃药, không nói 喝药 với thuốc viên')],
 '回': [mr_slide('Mở rộng · 回', 'h-hui.webp', [('回家', 'huí jiā', 'về nhà', '爸爸六点回家。'), ('回学校', 'huí xuéxiào', 'về trường', '他下午回学校。'), ('回公司', 'huí gōngsī', 'về công ty', '我三点回公司。')], note='回 + nơi chốn')],
 '再': [mr_slide('Mở rộng · 再', 'h-zai.webp', [('明天再来', 'míngtiān zài lái', 'mai hãy đến', '你明天再来吧。'), ('……后再……', '… hòu zài …', 'sau khi… rồi mới…', '吃饭后再看电视。'), ('再见', 'zàijiàn', 'tạm biệt (gặp lại)', '老师，再见！')], note='V1 + 后 + 再 + V2')],
 '热': [mr_slide('Mở rộng · 冷 ⟷ 热', 'h-re.webp', [('有点儿热', 'yǒudiǎnr rè', 'hơi nóng', '房间里有点儿热。'), ('不冷了', 'bù lěng le', 'không lạnh nữa', '我现在不冷了。')], note='不 + tính từ + 了 = không… nữa')],
 '水': [mr_slide('Mở rộng · 多喝热水', 'h-shui.webp', [('喝热水', 'hē rè shuǐ', 'uống nước ấm', '中国人喜欢喝热水。'), ('多喝……', 'duō hē…', 'uống nhiều…', '你病了，多喝热水吧。')], note='Người Trung Quốc cho rằng uống nước ấm tốt cho sức khỏe.')],
}
gr3 = [mr_slide('Mở rộng · 看看', 'nhom-k3.webp', [('看看', 'kànkan', 'xem một chút', '我看看你的书。'), ('想想', 'xiǎngxiang', 'nghĩ một chút', '我想想吧。')], note='V + V: làm nhanh, làm thử một chút')]
out += bai_khoa(3, BK3, K3, (3,), SACH3, sau3, ['病', '药', '回', '喝', '热'], cuoi=gr3, thu_tu=[h for h in SACH3 if h != '天'], chon=[('杨同乐觉得___。', ['很热', '很冷', '有点儿冷'], 1), ('医生对杨同乐说：“今天___吧。”', ['上班', '下班', '休息半天'], 2)], hoi=[('杨同乐生病了吗？', '他生病了。'), ('看病后，杨同乐回家要做什么？', '他要吃药，喝些热水，休息半天。')])
TH = 'Bài tập tổng hợp · 综合练习'
out.append(fill_multi(TH, '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['怎么样', '雪', '了', '看', '太'], [['外边正在下', '雪', '，', '太', '冷了！'], ['他去公司工作', '了', '。'], ['医生：你觉得', '怎么样', '？　杨同乐：我很冷。'], ['王一雪：你昨天去医院', '看', '病了吗？', '|', '杨同乐：没有，我今天去。']]))
out.append(pic_fill_ngang(TH, '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).', [('mt-1.webp', '昨天', '下雨了', '。'), ('mt-2.webp', '今天', '天气很好', '。'), ('mt-3.webp', '杨同乐', '病', '了，', '|', '他昨天去', '医院', '，今天来', '公司', '。'), ('mt-4.webp', '医生对杨同乐说：“今天', '休息半天', '，', '|', '回家', '多喝热水', '。”')]))
LN = ('Luyện tập bài khóa', 'Luyện nói theo cặp')
out.append(pair_slide(*LN, 'Hai người một nhóm, hỏi và trả lời về thời tiết hôm nay, hôm qua:', '今天天气怎么样？ / 昨天下雨了吗？', '今天天气怎么样？——不太好，下雨了，有点儿冷。', 'Hôm nay thời tiết thế nào? — Không đẹp lắm, mưa rồi, hơi lạnh.'))
out.append(pair_slide(*LN, 'Hai người một nhóm, hỏi vì sao bạn không đi học, đi làm:', '你昨天没来上课，……？', '你昨天没来上课，生病了？——对，我去医院看病了。', 'Hôm qua bạn không đi học, bị ốm à? — Ừ, mình đi viện khám bệnh.'))
out.append(pair_slide('Luyện nói · 课堂活动', 'Đóng vai · 角色扮演', 'Một người đóng vai bác sĩ, một người đóng vai bệnh nhân đến khám bệnh:', '你觉得怎么样？ · 冷不冷？ · 吃一点儿药吧。', '医生，我病了。——我看看。你觉得冷不冷？', 'Bác sĩ ơi, tôi bị ốm. — Để tôi xem. Anh có thấy lạnh không?'))
DOAN = [('大家好！我叫阮文安。今天是星期五，天气不太好，下雨了。雨有点儿大，我觉得很冷。', 'Chào mọi người! Mình tên là Nguyễn Văn An. Hôm nay là thứ Sáu, thời tiết không đẹp lắm, mưa rồi. Mưa hơi to, mình thấy rất lạnh.'),
        ('昨天天气也不好，太冷了！我昨天病了，没去学校，妈妈和我去医院看病。医生问我：“你觉得怎么样？”我说：“我有点儿冷，不想吃饭。”', 'Hôm qua thời tiết cũng xấu, lạnh quá! Hôm qua mình bị ốm, không đến trường, mẹ và mình đi bệnh viện khám. Bác sĩ hỏi: “Cháu thấy thế nào?” Mình nói: “Cháu hơi lạnh, không muốn ăn cơm.”'),
        ('医生对我说：“没关系，吃一点儿药，休息半天吧。回家后多喝热水。”我回家吃药，喝热水，晚上八点睡觉。', 'Bác sĩ nói với mình: “Không sao, uống một ít thuốc, nghỉ nửa ngày nhé. Về nhà uống nhiều nước ấm.” Mình về nhà uống thuốc, uống nước ấm, 8 giờ tối đi ngủ.'),
        ('今天我的病好了，能来上课了，太高兴了！你们那里今天天气怎么样？', 'Hôm nay mình khỏi ốm rồi, đi học được rồi, vui quá! Chỗ các bạn hôm nay thời tiết thế nào?')]
kiem_noi([z for z, _ in DOAN], ('阮文安',))
out += bai_noi('昨天我病了 · Hôm qua mình bị ốm', 'Nói về thời tiết và một lần em bị ốm, khoảng 1 phút.', DOAN)
GR = 'Ngữ pháp · 语法 · '
out.append(fill_multi(GR + '了 · 没 · 太', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['了', '没', '太', '有点儿', '一点儿'], [['我昨天', '没', '去公司，我生病了。'], ['这个电影', '太', '好看了！'], ['九点', '了', '，我们回家吧。'], ['我想喝', '一点儿', '水。　今天', '有点儿', '热。']], grammar=True))
out.append(order_slide(GR + '连词成句', [(['了', '昨天', '下雪'], '昨天下雪了。'), (['冷', '有点儿', '觉得', '我'], '我觉得有点儿冷。'), (['去医院', '他', '看病', '了', '昨天'], '他昨天去医院看病了。'), (['热水', '再', '回家后', '喝些'], '回家后再喝些热水。')]))
out.append(bo_thu([('病', '疒 + 丙', '→ bìng'), ('雪', '雨 + 彐', '→ xuě'), ('热', '执 + 灬', '→ rè'), ('点', '占 + 灬', '→ diǎn')], '疒  雨', 'bìngzìtóu · yǔzìtóu', 'Các chữ có 疒 / 雨 liên quan đến gì?', '疒: bệnh tật (病) · 雨: mưa, thời tiết (雪) · 灬: lửa, nóng (热, 点)'))
out.append(tap_viet([('雨', 'yǔ', '下雨', '下雨了。'), ('来', 'lái', '来公司', '他没来公司。'), ('回', 'huí', '回家', '我六点回家。'), ('水', 'shuǐ', '喝水', '我想喝水。')]))
out.append(grid_slide('Từ vựng mở rộng · Thời tiết', [('晴天', 'qíngtiān', 'trời nắng'), ('阴天', 'yīntiān', 'trời âm u'), ('刮风', 'guā fēng', 'có gió'), ('下雪', 'xià xuě', 'tuyết rơi'), ('春天', 'chūntiān', 'mùa xuân'), ('夏天', 'xiàtiān', 'mùa hè'), ('秋天', 'qiūtiān', 'mùa thu'), ('冬天', 'dōngtiān', 'mùa đông')], 4, note='夏天很热，冬天很冷。'))
out.append(grid_slide('Từ vựng mở rộng · 身体 · Sức khỏe', [('感冒', 'gǎnmào', 'cảm'), ('发烧', 'fā shāo', 'sốt'), ('头疼', 'tóu téng', 'đau đầu'), ('累', 'lèi', 'mệt'), ('舒服', 'shūfu', 'dễ chịu'), ('药店', 'yàodiàn', 'hiệu thuốc')], 3, note='我有点儿 + 累 / 头疼　·　我 + 感冒 / 发烧 + 了'))
out += ket([SACH1, SACH2, [h for h in SACH3 if h != '天']], [], [('…… + 了 (phủ định: 没 + V)', '昨天下雪了。'), ('太 + Adj + 了！', '今天太冷了！'), ('有点儿 + Adj · V + 一点儿 + N', '我有点儿冷，想喝一点儿热水。')], ('Quay video nói về thời tiết hôm nay và hôm qua ở chỗ em', 'Đóng vai bác sĩ – bệnh nhân với một bạn'), 13)
xong(out)
