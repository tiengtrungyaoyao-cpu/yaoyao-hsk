#!/usr/bin/env python3
"""HSK 1 · Bài 12: ghi 12.json (tools/soan_hsk1.py). BTVN = phiếu tự luận Bài 12 của cô."""
from soan_hsk1 import *
R = [('天气', 'tiānqì', 'thời tiết', 'tianqi', '今天天气怎么样？'), ('这里', 'zhèlǐ', 'ở đây, chỗ này', 'zheli', '这里的天气真好。'), ('天', 'tiān', 'trời, thời tiết; ngày', 'tian', '这里的天不太好。'), ('下雨', 'xià yǔ', 'mưa, mưa rơi', 'xiayu', '外边在下雨呢。'), ('了', 'le', 'trợ từ cuối câu: có thay đổi mới', 'le', '八点了，我们去上课吧。'), ('雨', 'yǔ', 'mưa', 'yu', '外边的雨很大。'),
     ('有点儿', 'yǒudiǎnr', 'hơi, hơi… một chút', 'youdianr', '这件衣服有点儿贵。'), ('觉得', 'juéde', 'cảm thấy, thấy', 'juede', '你觉得这个菜怎么样？'), ('冷', 'lěng', 'lạnh', 'leng', '你觉得冷吗？'), ('下', 'xià', '(mưa, tuyết…) rơi', 'xia', '雨还在下呢。'), ('雪', 'xuě', 'tuyết', 'xue', '外边下雪了。'), ('来', 'lái', 'đến', 'lai', '他明天来我家。'),
     ('公司', 'gōngsī', 'công ty', 'gongsi', '他今天没来公司。'), ('生病', 'shēng bìng', 'ốm, bị ốm, bị bệnh', 'shengbing', '你生病了吗？'), ('看病', 'kàn bìng', 'khám bệnh', 'kanbing', '他去医院看病了。'), ('病', 'bìng', 'ốm, bị ốm, bị bệnh', 'bing', '医生，我病了。'), ('一点儿', 'yìdiǎnr', 'một chút, một ít', 'yidianr', '我想买一点儿水果。'), ('药', 'yào', 'thuốc', 'yao', '你吃药了吗？'),
     ('回', 'huí', 'về, quay về', 'hui', '你几点回家？'), ('再', 'zài', 'rồi mới, sau đó; lại', 'zai', '下雨了，我们明天再去吧。'), ('喝', 'hē', 'uống', 'he', '你想喝什么？'), ('热', 'rè', 'nóng, ấm', 're', '今天太热了！'), ('水', 'shuǐ', 'nước', 'shui', '我想喝水。')]
v = tu_vung(12, R)
gram = [
 {'t': 'Câu phi chủ vị: câu chỉ có một từ hoặc cụm từ', 'ex': [['下雨了。', 'Mưa rồi.'], ['真漂亮！', 'Đẹp thật!'], ['没关系！', 'Không sao!']], 'q': 'Nói “Vào học rồi.” thế nào?', 'a': '上课了。 — không cần chủ ngữ.'},
 {'t': 'Trợ từ ngữ khí “了 (1)”: có thay đổi, tình huống mới', 'ex': [['昨天下雪了。', 'Hôm qua tuyết rơi rồi.'], ['十二点了，吃午饭吧。', '12 giờ rồi, ăn trưa thôi.'], ['弟弟没起床。', 'Em trai chưa dậy.']], 'q': 'Sửa câu: 他昨天没来公司了。', 'a': '他昨天没来公司。 — đã có 没 thì bỏ 了.'},
 {'t': '“太……了！”: … quá!', 'ex': [['太冷了！', 'Lạnh quá!'], ['这个杯子太小了。', 'Cái cốc này nhỏ quá.']], 'q': '“Không lạnh lắm.” nói thế nào?', 'a': '不太冷。 — phủ định dùng 不太, không có 了.'}]
keys = ['有点儿 + tính từ: hơi… (有点儿冷) · động từ + 一点儿 + danh từ: một ít… (喝一点儿水).', '来: đến (về phía người nói) · 去: đi (tới nơi khác).', 'Uống thuốc: 吃药.', '看看: xem một chút (động từ lặp lại — làm nhanh).', '回 + nơi chốn: 回家, 回学校, 回公司.']
hq = [hop('chon', '“Em trai đang ngủ.” nói thế nào?', '弟弟正在睡觉呢。', opts=['弟弟正在睡觉呢。', '弟弟睡觉正在呢。', '正在弟弟睡觉呢。']), hop('dich', 'Khi nào bạn đến trường? (Hỏi: khi nào)', '你什么时候去学校？'), hop('sua', 'Sửa câu sai: 你去不去超市吗？', '你去不去超市？', ap='Đã dùng 去不去 thì không thêm 吗.'), hop('hoidap', 'Trả lời: 你家有几口人？ (Bài 4)', '我家有……口人。', ap='Đếm người trong nhà: 口.')]
ka = [kt('冷', '热', '雨', '雪'), kt('热', '冷', '水', '药'), kt('雪', '雨', '水', '天'), kt('下雨', '下课', '看病', '喝水'), kt('药', '水', '饭', '雪'), kt('水', '药', '雨', '车'), kt('喝', '吃', '说', '读'), kt('看病', '看书', '开车', '上课'), kt('生病', '睡觉', '起床', '休息'), kt('公司', '医院', '商店', '学校'),
      kt('开车', '坐', '找', '睡觉'), kt('苹果', '水果', '包子', '杯子')]
ch = [cq('昨天下雪＿＿。', ['了', '吗', '的', '很'], '昨天下雪了。'), cq('今天＿＿冷。', ['有点儿', '一点儿', '了', '是'], '今天有点儿冷。'), cq('我想喝＿＿水。', ['一点儿', '有点儿', '很', '太'], '我想喝一点儿水。'), cq('＿＿冷了！', ['太', '很', '不', '有'], '太冷了！'),
      cq('他昨天＿＿来公司。', ['没', '了', '太', '的'], '他昨天没来公司。'), cq('你＿＿这个菜怎么样？', ['觉得', '看病', '知道', '来'], '你觉得这个菜怎么样？'), cq('(Bài 11) 你什么＿＿起床？', ['时候', '天', '点', '号'], '你什么时候起床？'), cq('(Bài 10) 苹果多少钱一＿＿？', ['斤', '件', '本', '口'], '苹果多少钱一斤？')]
qq = [qc(['昨天', '下雪', '了'], '昨天下雪了。', 'Hôm qua tuyết rơi rồi.'), qc(['我', '觉得', '有点儿', '冷'], '我觉得有点儿冷。', 'Mình thấy hơi lạnh.'), qc(['他', '去医院', '看病', '了'], '他去医院看病了。', 'Anh ấy đi viện khám bệnh rồi.'), qc(['我们', '明天', '再去吧'], '我们明天再去吧。', 'Mai chúng mình hãy đi nhé.'), qc(['弟弟', '正在', '喝', '牛奶呢'], '弟弟正在喝牛奶呢。', 'Em trai đang uống sữa.')]
DT = [('我＿＿冷，我们回家吧。', ['有点儿'], '有点儿 + tính từ.'), ('医生：你吃＿＿药，今天休息吧。', ['一点儿'], 'động từ + 一点儿 + danh từ.'), ('下雪＿＿，外边很冷。', ['了'], '了: tình huống mới.'), ('这个苹果＿＿贵了！', ['太'], '太……了！'), ('他昨天＿＿来公司，他生病了。', ['没'], 'Phủ định: 没 + V, không có 了.'), ('我今天不能去，我们明天＿＿去看电影吧。', ['再'], '明天再去: mai hãy đi.')]
p1 = [{'type': 'text', 'q': f'({k + 1}) {q}', 'acc': a, 'ex': e} for k, (q, a, e) in enumerate(DT)]
HT = [('A：今天天气怎么样？　B：＿＿＿＿。（下雨）', '下雨了。'), ('A：你觉得冷吗？　B：＿＿＿＿。（有点儿）', '我有点儿冷。'), ('A：你昨天怎么没来公司？　B：＿＿＿＿。（生病）', '我生病了。'), ('A：你去医院了吗？　B：＿＿＿＿。（看病）', '去了，我去医院看病了。'), ('A：你现在怎么样？　B：＿＿＿＿。（不……了）', '我今天不冷了。')]
p2 = [{'type': 'essay', 'q': f'({k + 1}) {q}', 'ex': 'Tham khảo: ' + e} for k, (q, e) in enumerate(HT)]
ghi('昨天下雪了 · Hôm qua tuyết rơi rồi', 'Bài 12', v, R, gram, keys, hq, ka, ch, qq, [
    {'t': 'Phần 1 · Chọn từ thích hợp điền vào chỗ trống (有点儿 · 一点儿 · 了 · 太 · 没 · 再 — mỗi từ một lần)', 'items': p1}, {'t': 'Phần 2 · Hoàn thành hội thoại, dùng từ trong ngoặc', 'items': p2},
    {'t': 'Phần 3 · Viết đoạn văn theo mẫu', 'items': [{'type': 'essay', 'q': 'Đoạn mẫu: 昨天下雨了，天气有点儿冷。我生病了，没去公司。我去医院看病，医生说我要喝热水，回家休息。今天天气很好，我也不冷了。 — Viết lại đoạn mới: hôm qua tuyết rơi, trời quá lạnh; em là học sinh, bị ốm nên không đến trường; em đi khám bệnh… (giữ cấu trúc đoạn mẫu).', 'ex': 'Tham khảo: 昨天下雪了，天气太冷了。我生病了，没去学校。我去医院看病，医生说我要喝热水，回家休息。今天天气很好，我也不冷了。'}]},
    {'t': 'Phần 4 · Nộp trên Google Classroom', 'items': [{'type': 'photo', 'q': 'Quay video: 今天天气……，昨天天气……。我觉得……。'}, {'type': 'photo', 'q': 'BT SBT bài 12: làm vào sách, chụp ảnh nộp.'}]}])
