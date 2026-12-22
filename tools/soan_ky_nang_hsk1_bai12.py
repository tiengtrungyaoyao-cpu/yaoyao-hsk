"""HSK 1 · Bài 12: các gian luyện kỹ năng + Ôn Cố + Khoa Cử → skills-12.json (tools/ky_nang_hsk1.py)."""
from ky_nang_hsk1 import *
import ky_nang_hsk1 as kn
bat_dau(12, {})
kn.CAST.update({'xue': nv(('wangyixue', '王一雪'), 'Vương Nhất Tuyết', 'F'), 'fei': nv(('wangyifei', '王一飞'), 'Vương Nhất Phi', 'F2'), 'yang': nv(('yangtongle', '杨同乐'), 'Dương Đồng Lạc', 'M'), 'hu': nv(('huyisheng', '胡医生'), 'bác sĩ Hồ', 'M2'),
             'yy': {'img': 'img/nv/yaoyao.webp', 'zh': '瑶瑶', 'p': 'Yáoyao', 'vi': 'YAOYAO', 'v': 'F2'}})
van = gian(['xue', 'fei', 'yang', 'hu'],
  P('Phần 1 · Nghe từ, chọn nghĩa', [lw('天气', 'hôm nay', 'mưa, mưa rơi', 'ngày mai'), lw('觉得', 'biết, nhận ra', 'hỏi', 'uống'), lw('公司', 'bệnh viện', 'trường học', 'cửa hàng'), lw('有点儿', 'một chút, một ít', 'rất', 'nhiều'), lw('看病', 'xem sách', 'uống thuốc', 'đi làm'), lw('回', 'đến', 'đi', 'tìm, kiếm')], 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.'),
  P('Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', [ltf('下雨'), ltf('冷', '热'), ltf('药'), ltf('水', '雪'), ltf('开车')]),
  P('Phần 3 · Nghe câu, chọn ảnh', [lpic('xue', '外边下雪了。', [H('雪'), H('下雨'), H('天')], '下雪: tuyết rơi.'), lpic('yang', '我想喝水。', [H('喝'), H('药'), H('回')], '喝水: uống nước.'), lpic('fei', '他生病了，不能上班。', [IMG('mt-3'), H('公司'), IMG('mt-2')], '生病: bị ốm.')]),
  P('Phần 4 · Nghe hội thoại, chọn câu đúng', [
      ldq([('xue', '你们那儿天气怎么样？'), ('yang', '下雨了，有点儿冷。')], ['那儿下雨了。', '那儿下雪了。', '那儿很热。'], '下雨了: mưa rồi.'),
      ldq([('fei', '你昨天怎么没来上班？'), ('yang', '我生病了，去医院了。')], ['他昨天去医院了。', '他昨天来公司了。', '他昨天在家看电视。'], '生病了，去医院了.'),
      ldq([('hu', '你觉得怎么样？'), ('xue', '我不冷了，有点儿热。')], ['她觉得有点儿热。', '她觉得很冷。', '她想喝水。'], '不冷了，有点儿热.'),
      ldq([('yang', '我们今天去看电影吧。'), ('fei', '下大雨了，明天再去吧。')], ['他们今天不去看电影。', '今天天气很好。', '他们明天去医院。'], '明天再去: mai hãy đi.')]),
  P('Phần 5 · Nghe hội thoại, điền từ', [lfill(['怎么样', '有点儿', '药', '热水'], [('hu', '你觉得怎么样？', '怎么样'), ('yang', '我觉得有点儿冷。', '有点儿'), ('hu', '你吃药了吗？', '药'), ('hu', '回家后多喝热水吧。', '热水')], {'怎么样': '怎么样: thế nào', '有点儿': '有点儿 + 冷', '药': '吃药: uống thuốc', '热水': '热水: nước ấm'})], 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.'))
luan = gian(['xue', 'fei', 'yang', 'hu'],
  P('Phần 1 · Nói theo bài khóa', [say('今天天气怎么样？', 'Hôm nay thời tiết thế nào?', 'k1-1'), say('有点儿大，我觉得很冷。', 'Hơi to ạ, em cảm thấy rất lạnh.', 'k1-4'), say('昨天下雪了。', 'Hôm qua tuyết rơi rồi.', 'k2-1'), say('你昨天没来公司，生病了？', 'Hôm qua em không đến công ty, bị ốm à?', 'k2-3'), say('对，我昨天去医院看病了。', 'Vâng, hôm qua em đi bệnh viện khám bệnh.', 'k2-4'),
      say('好的，吃一点儿药，今天休息半天吧。', 'Được rồi, uống một ít thuốc nhé, hôm nay nghỉ ngơi nửa ngày nhé.', 'k3-4'), say('回家后再喝些热水。', 'Sau khi về nhà nhớ uống thêm ít nước ấm nhé.', 'k3-6')], 'Nghe giọng mẫu rồi bấm 🎤 nói theo.'),
  P('Phần 2 · Trò chuyện cùng YAOYAO', [chat('今天天气怎么样？', '今天天气很好，不太冷。', ['今天', '天气', '下雨', '很', '有点儿'], ['今天天气很好', '下雨了', '很热', '有点儿冷'], '今天天气…… / 下雨了。'), chat('你觉得冷不冷？', '我觉得有点儿冷。', ['我觉得', '不冷', '很冷', '有点儿'], ['有点儿冷', '不冷', '很冷', '不太冷'], '我觉得……。'), chat('你想喝什么？', '我想喝一点儿水。', ['我想喝', '水', '牛奶'], ['我想喝水', '我想喝牛奶'], '我想喝……。'),
      chat('你几点回家？', '我下午五点回家。', ['我', '点'], ['点回家', '点半回家'], 'giờ + 回家。'), dict(q='Ôn Bài 11', **chat('你在做什么呢？', '我在学中文呢。', ['我在', '我正在', '在', '正在'], ['我在学中文', '我正在学习'], 'Ôn Bài 11: 我在……呢。'))], 'YAOYAO nói, em đáp lại bằng câu của mình.'),
  P('Phần 3 · Nhìn ảnh, nói một câu', [picsay(IMG('mt-1'), '下雨了。', [['下雨']]), picsay(IMG('mt-3'), '他生病了。', [['病']]), picsay(H('喝'), '他在喝水呢。', [['喝']])]))
PSG = [('我叫杨同乐，在一家大公司工作。', 'Tôi là Dương Đồng Lạc, làm việc ở một công ty lớn.'), ('昨天下雪了，天气太冷了。', 'Hôm qua tuyết rơi, trời lạnh quá.'), ('我生病了，没去公司，去医院看病了。', 'Tôi bị ốm, không đến công ty mà đi bệnh viện khám.'),
       ('医生问我：“你觉得怎么样？”我说我很冷。', 'Bác sĩ hỏi: “Anh thấy thế nào?” Tôi nói tôi rất lạnh.'), ('医生说，回家后多喝一点儿热水，休息半天。', 'Bác sĩ nói về nhà uống nhiều nước ấm một chút, nghỉ nửa ngày.'), ('今天我的病好了，来公司上班了。', 'Hôm nay tôi khỏi ốm, đến công ty đi làm rồi.')]
tang = gian(['yang'],
  P('Phần 1 · Nhận mặt chữ', [chu('雪', '雨', '水', '热'), chu('药', '要', '喝', '回'), chu('有点儿', '一点儿', '有', '点'), chu('看病', '生病', '看见', '病人'), am('觉得', 'juěde', 'zhuéde', 'juéduo'), am('冷', 'něng', 'lèng', 'lǎng'), am('公司', 'gōngxī', 'kōngsī', 'gōngshī')], 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.'),
  P('Phần 2 · Đọc đoạn văn', [passage('我生病了', [('yang', a, b) for a, b in PSG])], 'Bật/tắt phiên âm và nghĩa; nghe mẫu rồi tự đọc từng câu.'),
  P('Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', [rtf('昨天下雨了。', False, '昨天下雪了.'), rtf('杨同乐昨天没去公司。', True, '他生病了，没去公司.'), rtf('他觉得很冷。', True, '我说我很冷.'), rtf('他今天在家休息。', False, '今天他来公司上班了.')]),
  P('Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', [rq('昨天天气怎么样？', '昨天下雪了，太冷了。', [['下雪', '冷']], '昨天下雪了，天气太冷了.'), rq('他昨天去哪里了？', '他去医院看病了。', [['医院']], '没去公司，去医院看病了.')]),
  P('Phần 5 · Nối câu hỏi với câu trả lời', [match([('今天天气怎么样？', '下雪了，很冷。'), ('你觉得这个菜怎么样？', '太好吃了！'), ('你昨天去哪里了？', '去医院看病了。'), ('你什么时候回家？', '下午五点半。')], '天气 → 下雪、冷; 菜 → 好吃; 哪里 → nơi chốn; 什么时候 → giờ.')]))
hanm = gian(None,
  P('Phần 1 · Viết chữ theo nét', stroke(('雨', 'yǔ', 'mưa'), ('雪', 'xuě', 'tuyết'), ('水', 'shuǐ', 'nước'), ('来', 'lái', 'đến'), ('回', 'huí', 'về'), ('药', 'yào', 'thuốc')), 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.'),
  P('Phần 2 · Sắp xếp thành câu', [order(['了', '昨天', '下大雪'], '昨天下大雪了。', '了 đứng cuối câu.'), order(['觉得', '有点儿', '我', '热'], '我觉得有点儿热。', '有点儿 + tính từ.'), order(['没', '他', '公司', '昨天', '来'], '他昨天没来公司。', '没 + V, không có 了.', alt=['昨天他没来公司']), order(['想', '一点儿', '我', '水果', '吃'], '我想吃一点儿水果。', 'V + 一点儿 + N.'),
      order(['太', '杯子', '了', '小', '这个'], '这个杯子太小了。', '太 + Adj + 了.')]),
  P('Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', [tr('Hôm nay thời tiết thế nào?', '今天天气怎么样？', [['今天'], ['天气'], ['怎么样']], '天气 + 怎么样？'), tr('Lạnh quá!', '太冷了！', [['太'], ['冷'], ['了']], '太……了！'), tr('Hôm qua anh ấy không đến công ty.', '他昨天没来公司。', [['昨天'], ['没来', '没去'], ['公司']], '没 + V, bỏ 了.', ['了']), tr('Mình muốn uống một ít nước ấm.', '我想喝一点儿热水。', [['想喝', '要喝'], ['一点儿', '一点', '些'], ['热水']], 'V + 一点儿 + N.')], 'Bật bàn phím tiếng Trung (pinyin) để gõ.'),
  P('Phần 4 · Nhìn tranh viết câu (gõ chữ Hán)', [picw('Thời tiết thế nào? Viết một câu có 了.', IMG('mt-1'), '下雨了。', [['下雨'], ['了']], 'Ví dụ: 下雨了。'), picw('Hôm nay thời tiết thế nào? Viết một câu.', IMG('mt-2'), '今天天气很好。', [['天气', '天', '热'], ['好', '热']], 'Ví dụ: 今天天气很好。')]))
on = gian(['xue', 'fei', 'yang'],
  P('Phần 1 · Ôn Bài 9–11: nghe từ, chọn nghĩa', [lw('时候', 'hôm qua', 'giờ', 'ban ngày'), lw('知道', 'nói', 'hỏi', 'quen'), lw('椅子', 'cái bàn', 'cái cốc', 'quần áo'), lw('便宜', 'đắt', 'nhiều', 'đẹp')], k='Ôn từ vựng cũ', go='Cẩm Nang Bài 9, 10, 11'),
  P('Phần 2 · Ôn Bài 10–11: chọn đúng', [mcq('Câu nào đúng?', ['你去不去公司？', '你去不去公司吗？', '你不去去公司？'], 'Chính phản không thêm 吗.', op=False), mcq(None, ['正在', '了', '太'], '正在 + V + 呢.', zh='妈妈＿＿做饭呢。'), mcq('“3,5 元” đọc là:', ['三块五', '五块三', '三五块'], '块 trước, 毛 sau.'), mcq(None, ['件', '斤', '本'], '一件衣服.', zh='我想买一＿＿衣服。')], k='Ôn Bài 10–11', go='Giảng Đường Bài 11'),
  P('Phần 3 · Bài 12: chọn đúng', [mcq('Câu nào đúng?', ['他昨天没来。', '他昨天没来了。', '他昨天不来了没。'], 'Đã có 没 thì bỏ 了.', op=False), mcq(None, ['有点儿', '一点儿', '太'], '有点儿 + tính từ.', zh='我＿＿冷。'), mcq(None, ['一点儿', '有点儿', '很'], 'V + 一点儿 + N.', zh='你吃＿＿东西吧。'), mcq(None, ['太', '很', '不'], '太……了！', zh='这个菜＿＿好吃了！')], k='Ngữ pháp Bài 12', go='Cẩm Nang Bài 12'),
  P('Phần 4 · Nối các bài: sắp xếp thành câu', [order(['弟弟', '在家', '要', '休息', '今天'], '弟弟今天要在家休息。', '要 + 在 + nơi chốn + V (Bài 11).', alt=['今天弟弟要在家休息']), order(['便宜', '太', '苹果', '了', '这儿的'], '这儿的苹果太便宜了！', 'Bài 10 + 太……了.'), order(['看病', '什么时候', '你', '去'], '你什么时候去看病？', '什么时候 (Bài 11).')], k='Trật tự câu', go='Hàn Mặc Hiên'))
khoa = gian(['xue', 'fei', 'yang', 'hu'],
  P('Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', [ltf('雪'), ltf('喝', '药'), ltf('公司'), ltf('生病', '看病')], hsk='HSK · Nghe phần 1', k='Nghe: từ và hình', go='Vấn Thanh Đường'),
  P('Phần 2 · Nghe câu, chọn ảnh', [lpic('fei', '今天下雨了。', [IMG('mt-1'), IMG('mt-2'), H('雪')], '下雨: mưa.'), lpic('hu', '你吃一点儿药吧。', [H('药'), H('水'), H('公司')], '药: thuốc.'), lpic('xue', '他在医院看病呢。', [IMG('mt-4'), IMG('mt-3'), H('回')], '看病: khám bệnh.')], hsk='HSK · Nghe phần 2', k='Nghe: câu và hình', go='Vấn Thanh Đường'),
  P('Phần 3 · Nghe câu, chọn câu đáp lại', [mcq(None, ['不太好，下雨了。', '今天星期六。', '我很好。'], '天气怎么样 → 下雨了.', au=K('k1-1')), mcq(None, ['对，我去看病了。', '我去公司。', '没关系。'], '生病了？ → 对.', au=K('k2-3')), mcq(None, ['有点儿大。', '有两个。', '我不大。'], '雨大吗 → 有点儿大.', au=K('k1-3')), mcq(None, ['非常忙，课很多。', '我是大学生。', '我学中文。'], 'Ôn Bài 11: 忙不忙.', au=K('k2-3', 11))], hsk='HSK · Nghe phần 3', k='Nghe: hỏi – đáp', go='Giảng Đường: bài khóa'),
  P('Phần 4 · Nhìn ảnh, chọn từ', [mcq('Chọn từ đúng với ảnh:', ['冷', '热', '忙'], '冷 lěng: lạnh.', pic=H('冷')), mcq('Chọn từ đúng với ảnh:', ['水', '药', '雪'], '水 shuǐ: nước.', pic=H('水')), mcq('Chọn từ đúng với ảnh:', ['看病', '看书', '上课'], '看病 kàn bìng: khám bệnh.', pic=H('看病'))], hsk='HSK · Đọc phần 1', k='Đọc: từ và hình', go='Giảng Đường: slide từ vựng'),
  P('Phần 5 · Chọn từ điền vào chỗ trống', [mcq(None, ['觉得', '知道', '喜欢'], '觉得怎么样.', zh='你＿＿这本书怎么样？'), mcq(None, ['回', '来', '在'], '回家.', zh='六点了，我要＿＿家了。'), mcq(None, ['再', '太', '还'], '明天再去.', zh='今天下雨，我们明天＿＿去吧。'), mcq(None, ['对', '和', '在'], 'Ôn Bài 11: 对我说.', zh='医生＿＿我说：“多喝热水。”')], hsk='HSK · Đọc phần 2', k='Đọc: dùng từ đúng', go='Cẩm Nang'),
  P('Phần 6 · Nối câu với câu đáp', [match([('你病了吗？', '对，我有点儿冷。'), ('外边下雪了吗？', '没下雪，下雨呢。'), ('你想喝什么？', '我想喝牛奶。'), ('你在找什么？', '我在找手机呢。')], '病了吗 → 对; 下雪了吗 → 没下雪; 喝什么 → 牛奶; 在找什么 (Bài 11) → 在找……呢.')], hsk='HSK · Đọc phần 3', k='Đọc: hỏi – đáp', go='Tàng Thư Các'),
  P('Phần 7 · Viết', [order(['看病', '他', '医院', '去', '了'], '他去医院看病了。', '去 + nơi chốn + V + 了.'), order(['今天', '热', '太', '了'], '今天太热了。', '太……了.'), tr('Mưa rồi.', '下雨了。', [['下雨'], ['了']], '下雨 + 了.'), tr('Mẹ mấy giờ về nhà?', '妈妈几点回家？', [['妈妈'], ['几点', '什么时候'], ['回家']], '几点 + 回家.'),
      rq('今天天气怎么样？', '今天天气很好。', [['好', '冷', '热', '雨', '雪']], 'Trả lời thật: 今天天气……。', ['怎么样'])], 'Sắp xếp thẻ thành câu; gõ chữ Hán.', hsk='HSK · Viết', k='Viết câu', go='Hàn Mặc Hiên'))
ket_thuc({'van-thanh': van, 'luan-dao': luan, 'tang-thu': tang, 'han-mac': hanm, 'on-co': on, 'khoa-cu': khoa})
