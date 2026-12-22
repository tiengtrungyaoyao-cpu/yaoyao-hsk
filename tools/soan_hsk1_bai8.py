#!/usr/bin/env python3
"""HSK 1 · Bài 8: ghi 8.json (hàm chung tools/soan_hsk1.py). BTVN = phiếu tự luận Bài 8 của cô + nộp video/SBT."""
from soan_hsk1 import *
R = [('房间', 'fángjiān', 'căn phòng', 'fangjian', '这是我的房间。'), ('外', 'wài', 'ngoài, bên ngoài', 'wai', '房间外有一只小猫。'), ('只', 'zhī', 'con (lượng từ: chim, chó, hổ…)', 'zhi', '我家有一只小猫。'),
     ('小', 'xiǎo', 'nhỏ, bé', 'xiao', '这个房间很小。'), ('猫', 'māo', 'mèo', 'mao', '我喜欢小猫。'), ('没', 'méi', 'không, chưa', 'mei', '我没看见小猫。'), ('看见', 'kànjiàn', 'nhìn thấy, trông thấy', 'kanjian', '你看见我的手机吗？'),
     ('桌子', 'zhuōzi', 'bàn, cái bàn', 'zhuozi', '手机在桌子上。'), ('下', 'xià', 'dưới, bên dưới', 'xia', '它在桌子下呢。'), ('漂亮', 'piàoliang', 'đẹp, xinh đẹp', 'piaoliang', '这只小猫真漂亮！'),
     ('在', 'zài', 'ở, tại (giới từ)', 'zai', '我在学校吃午饭。'), ('学校', 'xuéxiào', 'trường học', 'xuexiao', '你的学校真漂亮！'), ('书店', 'shūdiàn', 'hiệu sách, nhà sách', 'shudian', '学校里有一个书店。'),
     ('前', 'qián', 'phía trước', 'qian', '我们在书店前见。'), ('能', 'néng', 'có thể', 'neng', '下午两点你能到吗？'), ('到', 'dào', 'đến', 'dao', '我三点能到。'), ('午饭', 'wǔfàn', 'bữa trưa', 'wufan', '午饭你想吃什么？'),
     ('饭', 'fàn', 'cơm', 'fan', '我们去吃饭吧。'), ('大', 'dà', 'lớn, to', 'da', '这个书店很大。'), ('病人', 'bìngrén', 'bệnh nhân', 'bingren', '医院里有很多病人。'), ('多', 'duō', 'nhiều', 'duo', '大医院病人多。'),
     ('医生', 'yīshēng', 'bác sĩ', 'yisheng', '他爸爸是医生。'), ('工作', 'gōngzuò', 'làm việc', 'gongzuo', '我爸爸在医院工作。'), ('胡医生', 'Hú yīshēng', 'bác sĩ Hồ', 'huyisheng', '胡医生非常忙。')]
v = tu_vung(8, R)
gram = [
 {'t': 'Phương vị từ: danh từ + 上 / 下 / 里 / 外 / 前 / 后', 'ex': [['小雪的手机在桌子上呢。', 'Điện thoại của Tiểu Tuyết ở trên bàn đấy.'], ['房间里有一只小猫。', 'Trong phòng có một con mèo nhỏ.'], ['我们在书店前见。', 'Chúng ta gặp nhau trước hiệu sách.']],
  'q': '“Trên bàn” nói là 上桌子 hay 桌子上?', 'a': '桌子上 — danh từ đứng trước, phương vị từ đứng sau.'},
 {'t': 'Giới từ “在”: S + 在 + nơi chốn + V', 'ex': [['我在学校吃午饭。', 'Mình ăn trưa ở trường.'], ['他爸爸在医院工作。', 'Bố anh ấy làm việc ở bệnh viện.'], ['你在哪儿买菜？', 'Bạn mua thức ăn ở đâu?']],
  'q': 'Sửa câu: 我吃午饭在学校。', 'a': '我在学校吃午饭。 — 在 + nơi chốn đứng TRƯỚC động từ.'},
 {'t': 'Động từ năng nguyện “能”: có thể (năng lực, điều kiện, khả năng)', 'ex': [['下午两点你能到吗？', '2 giờ chiều bạn đến được không?'], ['爸爸能去。', 'Bố đi được.'], ['我不能去学校吃午饭。', 'Mình không đến trường ăn trưa được.']],
  'q': 'Phủ định của 能 là gì?', 'a': '不能 + động từ: 我今天有事，不能去。'}]
keys = ['Hỏi vị trí: ……在哪儿？ — ……在桌子上 / 下。', 'Hẹn gặp: 我们在哪儿见？ — 在学校书店前见吧。', '没 + động từ: chưa / không … (chuyện đã qua): 我没看见。', '小 + họ: cách gọi thân mật người ít tuổi hơn (小胡).', 'Lượng từ đi thẳng với 这: 这只小猫, 这个房间.']
hq = [hop('chon', '“Bây giờ là 2 giờ rưỡi.” nói thế nào?', '现在两点半。', opts=['现在两点半。', '现在二点半。', '现在半两点。']), hop('dich', 'Chiều nay chúng ta đi xem phim nhé.', '我们下午去看电影吧。'), hop('hoidap', 'Đặt câu hỏi cho câu trả lời: 我坐出租车去。', '你怎么去？'), hop('sua', 'Sửa câu sai: 我上课八点。', '我八点上课。')]
ka = [kt('猫', '桌子', '房间', '医生'), kt('桌子', '房间', '书店', '学校'), kt('学校', '医院', '书店', '房间'), kt('书店', '学校', '超市', '桌子'), kt('医生', '病人', '老师', '学生'), kt('病人', '医生', '孩子', '姐姐'), kt('午饭', '晚饭', '牛奶', '菜'),
      kt('房间', '书店', '桌子', '医院'), kt('看见', '工作', '休息', '看'), kt('漂亮', '高兴', '好吃', '忙'), kt('电影院', '医院', '超市', '学校', img=False), kt('上班', '下课', '上课', '休息', img=False)]
ch = [cq('我爸爸＿＿医院工作。', ['在', '是', '有', '能'], '我爸爸在医院工作。'), cq('小猫在桌子＿＿。', ['下', '到', '去', '能'], '小猫在桌子下。'), cq('我有事，不＿＿去看电影。', ['能', '是', '在', '有'], '我有事，不能去看电影。'), cq('我＿＿看见你的手机。', ['没', '吗', '在', '很'], '我没看见你的手机。'),
      cq('这＿＿小猫真漂亮！', ['只', '口', '岁', '点'], '这只小猫真漂亮！'), cq('医院里病人很＿＿。', ['多', '能', '到', '前'], '医院里病人很多。'), cq('(Bài 7) 我们下午两点见＿＿。', ['吧', '吗', '的', '些'], '我们下午两点见吧。'), cq('(Bài 6) 你＿＿去医院？——坐出租车。', ['怎么', '什么', '多少', '哪儿'], '你怎么去医院？——坐出租车。')]
qq = [qc(['小猫', '在', '桌子', '下'], '小猫在桌子下。', 'Con mèo nhỏ ở dưới bàn.'), qc(['我', '在学校', '吃', '午饭'], '我在学校吃午饭。', 'Mình ăn trưa ở trường.'), qc(['你', '两点', '能到', '吗'], '你两点能到吗？', '2 giờ bạn đến được không?'),
      qc(['大医院', '病人', '多'], '大医院病人多。', 'Bệnh viện lớn đông bệnh nhân.'), qc(['我', '八点', '去医院', '上班'], '我八点去医院上班。', '8 giờ mình đến bệnh viện làm việc.')]
GH = [('小猫在哪儿？', 'C'), ('你下午两点能到吗？', 'E'), ('你在哪儿吃午饭？', 'D'), ('你爸爸在哪儿工作？', 'B'), ('我们在哪儿见？', 'A')]
LC = {'A': '在学校书店前见吧。', 'B': '他在医院工作，他是医生。', 'C': '它在桌子下。', 'D': '我在学校吃午饭。', 'E': '能，我两点能到。'}
p1 = [{'type': 'mc', 'q': f'({k + 1}) {q}', 'opts': [f'{x}. {t}' for x, t in LC.items()], 'a': f'{a}. {LC[a]}', 'ex': f'{q} — {LC[a]}'} for k, (q, a) in enumerate(GH)]
HT = [('我们 / 学校 / 吃午饭', '我们在学校吃午饭'), ('妈妈 / 店里 / 买菜', '妈妈在店里买菜'), ('白家月 / 家里 / 做饭', '白家月在家里做饭'), ('陈天中 / 房间里 / 看电影', '陈天中在房间里看电影'), ('我们 / 书店前 / 见吧', '我们在书店前见吧')]
p2 = [{'type': 'text', 'q': f'({k + 1}) {q}', 'acc': [a], 'ex': a + '。 — 在 + nơi chốn đứng trước động từ.'} for k, (q, a) in enumerate(HT)]
HO = [('你叫什么名字？', '我叫……。'), ('你今年多大？', '我今年……岁。'), ('你家有几口人？', '我家有……口人。'), ('你爸爸（或妈妈）在哪儿工作？', '我爸爸在医院工作。'), ('你在哪儿吃午饭？', '我在学校吃午饭。'), ('明天下午你几点能到学校？', '明天下午我两点能到学校。')]
ghi('我爸爸也在医院工作 · Bố em cũng làm việc ở bệnh viện', 'Bài 8', v, R, gram, keys, hq, ka, ch, qq, [
    {'t': 'Phần 1 · Ghép câu hỏi với câu trả lời phù hợp', 'items': p1}, {'t': 'Phần 2 · Hoàn thành câu theo mẫu', 'note': 'Mẫu: 胡医生 / 医院 / 工作 → 胡医生在医院工作。', 'items': p2},
    {'t': 'Phần 3 · Phiếu thông tin cá nhân (trả lời bằng câu hoàn chỉnh)', 'items': [{'type': 'essay', 'q': q, 'ex': 'Tham khảo: ' + a} for q, a in HO]},
    {'t': 'Phần 4 · Nộp trên Google Classroom', 'items': [{'type': 'photo', 'q': 'Quay video giới thiệu gia đình: 我家有……口人。我爸爸是……，他在……工作。我妈妈在……工作。我在学校上课，中午在……吃午饭。'}, {'type': 'photo', 'q': 'BT SBT bài 8: làm vào sách, chụp ảnh nộp.'}]}])
