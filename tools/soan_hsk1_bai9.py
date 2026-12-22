#!/usr/bin/env python3
"""HSK 1 · Bài 9: ghi 9.json (tools/soan_hsk1.py). BTVN = phiếu tự luận Bài 9 của cô."""
from soan_hsk1 import *
R = [('前边', 'qiánbian', 'phía trước', 'qianbian', '学校前边有一家电影院。'), ('边', 'bian / biān', 'phía, bên', 'bian', '书店在那边。'), ('家', 'jiā', 'cái, chiếc (lượng từ: cửa hàng, công ty)', 'jia', '前边有一家书店。'), ('那个', 'nàge', 'đó, cái đó', 'nage', '那个人是谁？'),
     ('外边', 'wàibian', 'phía ngoài, bên ngoài', 'waibian', '外边有很多人。'), ('椅子', 'yǐzi', 'ghế', 'yizi', '这是我的椅子。'), ('上', 'shang / shàng', 'trên (sau danh từ, chỉ vị trí)', 'shang', '小猫在椅子上。'), ('本', 'běn', 'quyển, cuốn', 'ben', '桌子上有一本书。'),
     ('书', 'shū', 'sách', 'shu', '那是谁的书？'), ('那', 'nà', 'kia, đó', 'na', '那是谁？'), ('第', 'dì', 'thứ (chỉ số thứ tự)', 'di', '这是我的第二本中文书。'), ('学习', 'xuéxí', 'học, học tập', 'xuexi', '我明天上午在学校学习。'),
     ('做', 'zuò', 'làm', 'zuo', '明天你做什么？'), ('白天', 'báitiān', 'ban ngày', 'baitian', '爸爸白天不在家。'), ('读书', 'dú shū', 'đọc sách, xem sách', 'dushu', '我喜欢读书。'), ('和', 'hé', 'với, cùng', 'he', '我和朋友去看电影。'),
     ('朋友', 'péngyou', 'bạn, bạn bè', 'pengyou', '他是我的好朋友。'), ('唱', 'chàng', 'hát', 'chang', '你会唱吗？'), ('歌', 'gē', 'bài hát', 'ge', '我会唱中文歌。'), ('好听', 'hǎotīng', 'hay, nghe hay', 'haoting', '你唱歌很好听。'),
     ('电视', 'diànshì', 'ti vi, vô tuyến', 'dianshi', '妈妈在家看电视。'), ('狗', 'gǒu', 'chó', 'gou', '我也有一只小狗。'), ('玩', 'wán', 'chơi', 'wan', '孩子们在外边玩。')]
v = tu_vung(9, R)
gram = [
 {'t': 'Câu tồn hiện (1): nơi chốn + 有 / 是 + người, vật', 'ex': [['学校前边有一家电影院。', 'Trước trường có một rạp chiếu phim.'], ['电影院前边是一家超市。', 'Trước rạp chiếu phim là một siêu thị.'], ['桌子上没有小猫。', 'Trên bàn không có mèo.']],
  'q': 'Sửa câu: 桌子上没有一本书。', 'a': '桌子上没有书。 — câu phủ định không thêm số lượng.'},
 {'t': 'Trật tự: S + thời gian + 在 + nơi chốn + V', 'ex': [['我们七点在电影院外边见。', 'Chúng mình gặp nhau lúc 7 giờ ở ngoài rạp.'], ['我明天上午在学校学习。', 'Sáng mai mình học ở trường.']],
  'q': 'Câu nào đúng: 我在学校今天学习 / 我今天在学校学习?', 'a': '我今天在学校学习。 — thời gian đứng trước nơi chốn.'},
 {'t': '“第” chỉ số thứ tự: 第 + số từ (+ lượng từ + danh từ)', 'ex': [['这是我的第二本中文书。', 'Đây là quyển sách tiếng Trung thứ hai của mình.'], ['第一个学生是李文。', 'Học sinh thứ nhất là Lý Văn.']],
  'q': '“Quyển thứ hai” là 第两本 hay 第二本?', 'a': '第二本 — số thứ tự dùng 二, số lượng dùng 两 (两本).'}]
keys = ['Hẹn gặp: 我们七点在电影院外边见，好吗？', '家 (lượng từ) dùng cho cửa hàng, bệnh viện, rạp chiếu phim: 一家书店.', '和 + ai + V: cùng ai làm gì — 我和朋友去唱歌。', '那个 trong khẩu ngữ còn đọc là nèige; 玩 thường nói 玩儿 wánr.', '好听 (nghe hay) · 好看 (đẹp) · 好吃 (ngon).']
hq = [hop('chon', '“Con mèo ở dưới bàn.” nói thế nào?', '小猫在桌子下。', opts=['小猫在桌子下。', '小猫在下桌子。', '小猫桌子下在。']), hop('dich', 'Bố mình làm việc ở bệnh viện.', '我爸爸在医院工作。'), hop('xep', 'Xếp thành câu:', '你下午两点能到吗？', tiles=['能到', '你', '吗', '下午两点']), hop('hoidap', 'Đặt câu hỏi cho câu trả lời: 我在学校吃午饭。', '你在哪儿吃午饭？')]
ka = [kt('椅子', '桌子', '电视', '书'), kt('书', '歌', '本', '椅子'), kt('学习', '唱', '玩', '休息'), kt('电视', '电脑', '手机', '电影'), kt('狗', '猫', '歌', '孩子'), kt('玩', '学习', '做', '唱'), kt('唱', '歌', '玩', '吃'), kt('读书', '看见', '做饭', '休息'), kt('朋友', '老师', '医生', '病人'),
      kt('外边', '前边', '椅子', '白天'), kt('桌子', '房间', '椅子', '书店'), kt('午饭', '晚饭', '牛奶', '包子', img=False)]
ch = [cq('学校前边＿＿一家电影院。', ['有', '在', '到', '能'], '学校前边有一家电影院。'), cq('那边有一＿＿书店。', ['家', '本', '只', '口'], '那边有一家书店。'), cq('椅子上有一＿＿书。', ['本', '家', '只', '个'], '椅子上有一本书。'), cq('这是我的＿＿二本书。', ['第', '个', '几', '本'], '这是我的第二本书。'),
      cq('我＿＿朋友去唱歌。', ['和', '是', '有', '的'], '我和朋友去唱歌。'), cq('你唱歌很＿＿。', ['好听', '好吃', '学习', '外边'], '你唱歌很好听。'), cq('(Bài 8) 房间里有一＿＿小猫。', ['只', '本', '家', '口'], '房间里有一只小猫。'), cq('(Bài 8) 我有事，不＿＿去。', ['能', '有', '是', '到'], '我有事，不能去。')]
qq = [qc(['我', '在家', '看', '电视'], '我在家看电视。', 'Mình xem ti vi ở nhà.'), qc(['桌子上', '有', '一本', '书'], '桌子上有一本书。', 'Trên bàn có một quyển sách.'), qc(['那是', '谁', '的', '书'], '那是谁的书？', 'Kia là sách của ai?'),
      qc(['我和', '朋友', '去', '唱歌'], '我和朋友去唱歌。', 'Mình đi hát với bạn.'), qc(['小猫', '在', '桌子', '下'], '小猫在桌子下。', 'Con mèo ở dưới bàn.')]
KN = [(['桌子', '椅子', '电视', '歌'], '歌', 'còn lại là đồ vật trong nhà'), (['唱', '玩', '读书', '好听'], '好听', 'tính từ; còn lại là động từ'), (['前边', '外边', '白天', '后边'], '白天', 'chỉ thời gian; còn lại chỉ phương vị'), (['第一', '第二', '那个', '第三'], '那个', 'còn lại là số thứ tự với 第'), (['本', '只', '家', '书'], '书', 'danh từ; còn lại là lượng từ')]
p1 = [{'type': 'mc', 'q': f'({k + 1}) {" · ".join(o)}', 'opts': o, 'a': a, 'ex': f'{a}: {e}.'} for k, (o, a, e) in enumerate(KN)]
TH = [('椅子上 / 一本书', '椅子上有一本书'), ('桌子下 / 一只小狗', '桌子下有一只小狗'), ('我家外边 / 一家超市', '我家外边有一家超市'), ('书店前边 / 电影院（dùng “是”）', '书店前边是电影院'), ('房间里 / 小猫（chuyển sang câu phủ định）', '房间里没有小猫')]
p2 = [{'type': 'text', 'q': f'({k + 1}) {q}', 'acc': [a], 'ex': a + '。'} for k, (q, a) in enumerate(TH)]
DV = '我叫李文，我是学生。明天星期六，我上午在家里学习，下午两点和朋友们在学校外边玩。我们学校前边有一家电影院，晚上七点我和白家月在电影院看电影。'
B = [('上午 · 在哪儿？', ['在家里', '家里', '在家'], '在家里'), ('上午 · 做什么？', ['学习'], '学习'), ('下午两点 · 在哪儿？', ['在学校外边', '学校外边'], '在学校外边'), ('下午两点 · 做什么？', ['和朋友们玩', '玩', '和朋友玩'], '和朋友们玩'), ('晚上七点 · 在哪儿？', ['在电影院', '电影院'], '在电影院'), ('晚上七点 · 做什么？', ['看电影', '和白家月看电影'], '和白家月看电影')]
p3 = [dict({'type': 'text', 'q': f'({k + 1}) {q}', 'acc': a, 'ex': e}, **({'zh': DV} if k == 0 else {})) for k, (q, a, e) in enumerate(B)]
p3.append({'type': 'text', 'q': '(7) Viết hoạt động buổi tối của 李文 thành một câu hoàn chỉnh', 'acc': ['李文晚上七点和白家月在电影院看电影', '晚上七点李文和白家月在电影院看电影', '李文和白家月晚上七点在电影院看电影'], 'ex': '李文晚上七点和白家月在电影院看电影。 — thời gian đứng trước nơi chốn, cả hai đứng trước động từ.'})
ghi('我明天上午在学校学习 · Sáng mai mình học ở trường', 'Bài 9', v, R, gram, keys, hq, ka, ch, qq, [
    {'t': 'Phần 1 · Tìm từ KHÔNG cùng nhóm với các từ còn lại', 'items': p1}, {'t': 'Phần 2 · Viết câu tồn hiện theo mẫu', 'note': 'Mẫu: 学校前边 / 一家电影院 → 学校前边有一家电影院。', 'items': p2},
    {'t': 'Phần 3 · Đọc đoạn văn, điền thông tin (gõ chữ Hán)', 'items': p3},
    {'t': 'Phần 4 · Nộp trên Google Classroom', 'items': [{'type': 'photo', 'q': 'Quay video nói về cuối tuần: 星期六我上午在……，下午和……去……。星期天……。'}, {'type': 'photo', 'q': 'BT SBT bài 9: làm vào sách, chụp ảnh nộp.'}]}])
