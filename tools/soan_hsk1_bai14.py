#!/usr/bin/env python3
"""HSK 1 · Bài 14: ghi 14.json (tools/soan_hsk1.py). BTVN = phiếu tự luận Bài 14 của cô."""
from soan_hsk1 import *
R = [('上', 'shàng', 'lên (xe, tàu); bắt đầu đi học', 'shang', '车来了，我们上车吧。'), ('火车', 'huǒchē', 'tàu hỏa, xe lửa', 'huoche', '我坐火车去西安。'), ('中午', 'zhōngwǔ', 'buổi trưa', 'zhongwu', '你中午吃什么？'), ('开', 'kāi', 'lái, chạy, khởi hành', 'kai', '火车几点开？'), ('有些', 'yǒuxiē', 'có một số, có một vài', 'youxie', '有些人在看书。'), ('有的', 'yǒude', 'có người, có cái', 'youde', '有的人喝茶，有的人喝水。'),
     ('了', 'le', '(sau động từ) đã… xong', 'le', '我看了一本书。'), ('写', 'xiě', 'viết', 'xie', '你在写什么？'), ('都', 'dōu', 'đều', 'dou', '我们都是学生。'), ('听见', 'tīngjiàn', 'nghe thấy', 'tingjian', '对不起，我没听见。'), ('不要', 'búyào', 'đừng, không được', 'buyao', '上课不要睡觉。'), ('说话', 'shuō huà', 'nói chuyện', 'shuohua', '上课不要说话。'), ('听', 'tīng', 'nghe', 'ting', '我喜欢听歌。'),
     ('哪些', 'nǎxiē', 'những… nào', 'naxie', '你会做哪些菜？'), ('字', 'zì', 'chữ', 'zi', '这个字怎么读？'), ('汉语', 'Hànyǔ', 'tiếng Trung Quốc, tiếng Hán', 'hanyu', '你会说汉语吗？'), ('汉字', 'Hànzì', 'chữ Hán', 'hanzi', '我写了五个汉字。'), ('明年', 'míngnián', 'sang năm, năm tới', 'mingnian', '我明年要去中国。'), ('中学', 'zhōngxué', 'trường trung học', 'zhongxue', '姐姐明年上中学。'),
     ('小学', 'xiǎoxué', 'trường tiểu học', 'xiaoxue', '弟弟上小学了。'), ('中学生', 'zhōngxuéshēng', 'học sinh trung học', 'zhongxuesheng', '我姐姐是中学生。'), ('小学生', 'xiǎoxuéshēng', 'học sinh tiểu học', 'xiaoxuesheng', '我儿子是小学生。'), ('上学', 'shàng xué', 'đi học, bắt đầu đi học', 'shangxue', '你几点上学？'), ('他们', 'tāmen', 'họ, các anh ấy', 'tamen', '他们都是我的朋友。'),
     ('她们', 'tāmen', 'họ, các chị ấy (nữ)', 'tamen2', '她们都是服务员。'), ('它们', 'tāmen', 'chúng (đồ vật, con vật)', 'tamen3', '我非常喜欢它们。'), ('晚', 'wǎn', 'muộn, trễ', 'wan', '现在太晚了，睡觉吧。')]
v = tu_vung(14, R)
gram = [
 {'t': 'Trợ từ động thái “了 (2)”: V + 了 + số lượng + O (đã làm xong)', 'ex': [['我看了一个电影。', 'Tôi đã xem một bộ phim.'], ['我买了一个新电脑。', 'Tôi đã mua một cái máy tính mới.'], ['我昨天没去商店买东西。', 'Hôm qua tôi không đi cửa hàng mua đồ.']], 'q': 'Phủ định của 我买了书 là gì?', 'a': '我没买书。 — dùng 没, bỏ 了.'},
 {'t': 'Từ li hợp (1): 睡觉, 上课, 下班, 生病, 说话… có thể tách đôi', 'ex': [['他睡了一觉。', 'Anh ấy đã ngủ một giấc.'], ['我们说了很多话。', 'Chúng tôi đã nói rất nhiều.']], 'q': 'Sửa câu: 我上课中文。', 'a': '我上中文课。 — thêm thành phần vào GIỮA 上 và 课.'},
 {'t': 'Phó từ phạm vi “都”: đều', 'ex': [['我们都会写了。', 'Chúng em đều biết viết rồi.'], ['同学们都没听见。', 'Các bạn đều không nghe thấy.']], 'q': '“都” đứng ở đâu?', 'a': 'Sau người, vật được nói tới, trước động từ; phủ định: 都不 / 都没.'}]
keys = ['有些人……，有些人…… = 有的人……，有的人……', '听见: nghe thấy · 没听见: không nghe thấy · 听不见: không nghe được.', '(请) 不要 + V: (xin) đừng…', '他们 · 她们 · 它们: đọc giống nhau tāmen, viết khác nhau.', '上小学 → 上中学 → 上大学.']
hq = [hop('chon', '“Cho tôi một cốc trà.” nói thế nào?', '请给我一杯茶。', opts=['请给我一杯茶。', '请给一杯茶我。', '请我给一杯茶。']), hop('sua', 'Sửa câu sai: 我一点儿冷。', '我有点儿冷。', ap='有点儿 + tính từ.'), hop('dich', 'Tôi ngồi đây được không?', '我可以坐这儿吗？'), hop('hoidap', 'Trả lời: 你家的人在做什么呢？ (Bài 11)', '妈妈在……，爸爸在……。', ap='在 + V + 呢')]
ka = [kt('火车', '出租车', '水果', '电影'), kt('写', '听', '读', '说'), kt('听', '写', '看', '喝'), kt('说话', '睡觉', '打电话', '看病'), kt('汉字', '名字', '电话', '衣服'), kt('小学生', '大学生', '服务员', '医生'), kt('中午', '晚上', '早上', '昨天'), kt('不要', '喜欢', '可以', '知道'), kt('听见', '看见', '说话', '再见'), kt('晚', '热', '冷', '忙'),
      kt('茶', '药', '水', '饭'), kt('打电话', '说话', '听歌', '上课')]
ch = [cq('我看＿＿一个电影。', ['了', '都', '的', '在'], '我看了一个电影。'), cq('我们＿＿会写汉字。', ['都', '了', '太', '很'], '我们都会写汉字。'), cq('上课＿＿说话！', ['不要', '没', '了', '可以'], '上课不要说话！'), cq('＿＿人在看书，有些人睡觉了。', ['有些', '一些', '这些', '哪些'], '有些人在看书，有些人睡觉了。'),
      cq('我＿＿听见老师说什么。', ['没', '不', '不要', '都'], '我没听见老师说什么。'), cq('你会写＿＿汉字？', ['哪些', '有的', '什么些', '几'], '你会写哪些汉字？'), cq('(Bài 13) 请＿＿我一杯水。', ['给', '问', '卖', '坐'], '请给我一杯水。'), cq('(Bài 12) 今天＿＿冷了！', ['太', '很', '都', '不'], '今天太冷了！')]
qq = [qc(['我', '看了', '一个', '电影'], '我看了一个电影。', 'Mình đã xem một bộ phim.'), qc(['我们', '都', '会写', '汉字'], '我们都会写汉字。', 'Chúng mình đều biết viết chữ Hán.'), qc(['请', '大家', '不要', '说话'], '请大家不要说话！', 'Xin mọi người đừng nói chuyện!'), qc(['弟弟', '明年', '上小学'], '弟弟明年上小学。', 'Sang năm em trai vào tiểu học.'), qc(['我', '可以', '坐这儿', '吗'], '我可以坐这儿吗？', 'Tôi ngồi đây được không?')]
VT = [('我昨天 A 买 B 一件 C 衣服 D。（了）', 'B', '我昨天买了一件衣服。'), ('我们 A 会 B 写 C 这些 D 汉字。（都）', 'A', '我们都会写这些汉字。'), ('昨天我 A 看 B 两个 C 电影 D。（了）', 'B', '昨天我看了两个电影。'), ('爸爸和妈妈 A 在 B 医院 C 工作 D。（都）', 'A', '爸爸和妈妈都在医院工作。'), ('请大家 A 说话 B，C 听老师的问题 D。（不要）', 'A', '请大家不要说话，听老师的问题。'), ('今天中午我们 A 吃 B 一些 C 饺子 D。（了）', 'B', '今天中午我们吃了一些饺子。')]
p1 = [{'type': 'mc', 'q': f'({k + 1}) {q}', 'opts': ['A', 'B', 'C', 'D'], 'a': a, 'ex': f'{a} — {e}'} for k, (q, a, e) in enumerate(VT)]
CH = [('你昨天买了什么？', '我昨天买了一件衣服。'), ('你会写哪些汉字？', '我会写“你、好、中、国”这些汉字。'), ('你家人都会说汉语吗？', '我家人都不会说汉语。/ 我家人有的会说，有的不会说。'), ('你几岁上小学？', '我六岁上小学。'), ('你明年要做什么？', '我明年要去中国。')]
p2 = [{'type': 'essay', 'q': f'({k + 1}) {q}', 'ex': 'Tham khảo: ' + e} for k, (q, e) in enumerate(CH)]
ghi('我看了一个电影 · Mình đã xem một bộ phim', 'Bài 14', v, R, gram, keys, hq, ka, ch, qq, [
    {'t': 'Phần 1 · Chọn vị trí đúng (A, B, C hoặc D) cho từ trong ngoặc', 'items': p1}, {'t': 'Phần 2 · Trả lời các câu hỏi theo thực tế của em', 'items': p2},
    {'t': 'Phần 3 · Viết đoạn văn', 'items': [{'type': 'essay', 'q': 'Viết đoạn văn (khoảng 50 chữ) kể về ngày hôm qua của em. Gợi ý: 昨天、上午、中午、晚上、了、都、有的', 'ex': 'Tham khảo: 昨天星期天，我们都休息。上午我和朋友们去商店，我买了一件衣服。中午我们吃了一些饺子。晚上我在家看了一个电影。我的朋友们有的看书，有的睡觉了。'}]},
    {'t': 'Phần 4 · Nộp trên Google Classroom', 'items': [{'type': 'photo', 'q': 'Quay video: 昨天上午我……了……，中午……，晚上……。我和……都……。'}, {'type': 'photo', 'q': 'BT SBT bài 14: làm vào sách, chụp ảnh nộp.'}]}])
