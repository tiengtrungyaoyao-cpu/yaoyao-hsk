#!/usr/bin/env python3
"""HSK 1 · Bài 3 (我是中国人): ghi 3.json + index.json (hàm chung tools/soan_hsk1.py). Trò chơi PPT vàng của cô (slide 87–98) → kantu/chém quả.
BTVN = phiếu tự luận Bài 3 của cô + nộp video/SBT. Chạy: python3 tools/soan_hsk1_bai3.py"""
from soan_hsk1 import *
R = [('人', 'rén', 'người', 'ren', '我是中国人。'), ('的', 'de', 'của (trợ từ kết cấu)', 'de', '我的中文老师也是中国人。'),
     ('这', 'zhè', 'này, đây', 'zhe', '这是我女朋友。'), ('谁', 'shéi', 'ai (cũng đọc shuí)', 'shei', '这是谁？'),
     ('女朋友', 'nǚpéngyou', 'bạn gái, người yêu', 'nvpengyou', '她是陈天中的女朋友。'), ('哪', 'nǎ', 'nào', 'na', '你是哪国人？'),
     ('国', 'guó', 'nước, quốc gia', 'guo', '你女朋友是哪国人？'), ('她', 'tā', 'cô ấy, chị ấy, bạn ấy (nữ)', 'ta', '她也是泰国人。'),
     ('喂', 'wèi', 'a lô', 'wei', '喂，一飞！'), ('姐姐', 'jiějie', 'chị gái', 'jiejie', '她是我姐姐。'), ('工作', 'gōngzuò', 'công việc', 'gongzuo', '你工作还忙吗？'),
     ('还', 'hái', 'vẫn, còn', 'hai', '还很忙。'), ('忙', 'máng', 'bận, bận rộn', 'mang', '我不太忙。'), ('吗', 'ma', '… không? (từ để hỏi)', 'ma', '你也很忙吗？'),
     ('对', 'duì', 'đúng', 'dui', '对，还很忙。'), ('太', 'tài', 'quá, lắm', 'tai', '我不太忙。'), ('我们', 'wǒmen', 'chúng tôi, chúng ta', 'women', '我们很想你。'),
     ('想', 'xiǎng', 'nhớ', 'xiang', '我也想你们。'),
     ('中国', 'Zhōngguó', 'Trung Quốc', 'zhongguo', '李文是中国人。'), ('法国', 'Fǎguó', 'nước Pháp', 'faguo', '白家月是法国人。'),
     ('中文', 'Zhōngwén', 'tiếng Trung', 'zhongwen', '王一飞是中文老师。'), ('泰国', 'Tàiguó', 'Thái Lan', 'taiguo', '陈天中是泰国人。')]
vocab = tu_vung(3, R)
gram = [
 {'t': 'Câu chữ “是”: A 是 B — phủ định: A 不是 B', 'ex': [['我是法国人。', 'Mình là người Pháp.'], ['她是中文老师。', 'Cô ấy là giáo viên tiếng Trung.'], ['我老师不是法国人。', 'Cô giáo mình không phải người Pháp.']],
  'q': 'Câu nào đúng: 我是忙 / 我很忙?', 'a': '我很忙。 — trước tính từ dùng 很, không dùng 是.'},
 {'t': 'Trợ từ kết cấu “的”: A + 的 + danh từ (của A)', 'ex': [['白家月的中文老师是中国人。', 'Cô giáo tiếng Trung của Bạch Gia Nguyệt là người Trung Quốc.'], ['这是你的名字吗？', 'Đây là tên của bạn à?'], ['她是我姐姐。', 'Chị ấy là chị gái mình. (bỏ 的)']],
  'q': '“Cô giáo của tôi” nói thế nào?', 'a': '我的老师 hoặc 我老师 — sau đại từ, trước người thân / người quen có thể bỏ 的.'},
 {'t': 'Câu hỏi dùng “吗”: câu trần thuật + 吗？', 'ex': [['你也很忙吗？', 'Bạn cũng bận lắm à?'], ['你是她的中文老师吗？', 'Bạn là giáo viên tiếng Trung của cô ấy à?'], ['你工作忙吗？', 'Công việc của bạn bận không?']],
  'q': 'Câu này sai ở đâu: 你是哪国人吗？', 'a': 'Đã có 哪 thì không thêm 吗: 你是哪国人？'}]
keys = ['Hỏi quốc tịch: 你是哪国人？ — Trả lời: 我是……人。', 'Hỏi người: 这是谁？ — 这是……。 (谁 đọc shéi hoặc shuí)', 'Gọi điện thoại: 喂，你好！',
        '不太 + tính từ = không … lắm: 我不太忙。', 'Tên nước + 人 → người nước nào: 中国人, 泰国人, 越南人.']
hq = [hop('chon', 'Bạn nói “对不起！”, em đáp lại thế nào?', '没关系！', opts=['没关系！', '谢谢！', '再见！']), hop('dich', 'Xin hỏi, bạn tên là gì?', '请问，你叫什么名字？'),
      hop('xep', 'Xếp thành câu:', '认识你我也很高兴。', tiles=['也', '认识你', '很高兴', '我']), hop('sua', 'Sửa câu sai: 也我是学生。', '我也是学生。')]
ka = [kt('中国', '泰国', '法国', '中文'), kt('法国', '中国', '中文', '泰国'), kt('泰国', '法国', '中国', '中文'), kt('姐姐', '女朋友', '老师', '同学'), kt('女朋友', '姐姐', '我们', '老师'),
      kt('忙', '想', '太', '高兴'), kt('想', '忙', '对', '认识'), kt('工作', '名字', '中文', '国'), kt('喂', '对', '吗', '谁'), kt('对', '太', '还', '不'),
      kt('高兴', '认识', '忙', '想'), kt('同学', '老师', '姐姐', '大家', img=False)]
ch = [cq('你是＿＿国人？', ['哪', '谁', '什么', '吗'], '你是哪国人？'), cq('这是＿＿？——这是我姐姐。', ['谁', '哪', '吗', '的'], '这是谁？——这是我姐姐。'), cq('这是陈天中＿＿女朋友。', ['的', '是', '吗', '也'], '这是陈天中的女朋友。'),
      cq('你工作忙＿＿？', ['吗', '的', '太', '谁'], '你工作忙吗？'), cq('我不＿＿忙。', ['太', '还', '也', '的'], '我不太忙。'), cq('白家月＿＿是中国人，她是法国人。', ['不', '也', '很', '太'], '白家月不是中国人，她是法国人。'),
      cq('(Bài 2) 你叫什么＿＿？', ['名字', '中文', '工作', '老师'], '你叫什么名字？'), cq('(Bài 2) 很高兴＿＿你。', ['认识', '请问', '名字', '想'], '很高兴认识你。')]
qq = [qc(['你', '是', '哪', '国人'], '你是哪国人？', 'Bạn là người nước nào?'), qc(['她', '也是', '泰国人'], '她也是泰国人。', 'Cô ấy cũng là người Thái Lan.'), qc(['我', '的', '中文', '老师'], '我的中文老师', 'cô giáo tiếng Trung của mình'),
      qc(['你', '工作', '还', '忙吗'], '你工作还忙吗？', 'Công việc của bạn vẫn bận à?'), qc(['我们', '很', '想', '你'], '我们很想你。', 'Chúng mình rất nhớ bạn.')]
BT = [('你', '亻', 'Bộ nhân đứng'), ('好', '女', 'Bộ nữ'), ('她', '女', 'Bộ nữ'), ('姐', '女', 'Bộ nữ'), ('想', '心', 'Bộ tâm'), ('忙', '忄', 'Bộ tâm đứng')]
p1 = [{'type': 'mc', 'q': f'Bộ thủ của chữ 【{c}】 là:', 'opts': o, 'a': b, 'ex': f'{c}: {b} ({m}).'} for (c, b, m), o in zip(BT, (['女', '亻', '忄'], ['女', '子', '口'], ['也', '亻', '女'], ['口', '女', '且'], ['相', '木', '心'], ['忄', '亡', '心']))]
VT = [('陈天中 A 是 B 泰 C 国 D 人。（也）', 'A', '陈天中也是泰国人。'), ('我 A 是 B 法国 C 人 D。（不）', 'A', '我不是法国人。'), ('姐姐 A 工作 B 很 C 忙 D 吗？（还）', 'B', '姐姐工作还很忙吗？'),
      ('她 A 是 B 你 C 女朋友 D？（吗）', 'D', '她是你女朋友吗？'), ('我 A 不 B 忙 C D。（太）', 'B', '我不太忙。'), ('她 A 是 B 王老师 C 姐姐 D。（的）', 'C', '她是王老师的姐姐。')]
p2 = [{'type': 'mc', 'q': q, 'opts': ['A', 'B', 'C', 'D'], 'a': a, 'ex': ex} for q, a, ex in VT]
DV = '这是我们的中文老师，她是中国人，她工作很忙。这是安妮，她是泰国人，她是陈天中的女朋友。我叫白家月，我是法国人。'
HD = [('中文老师是哪国人？', ['中文老师是中国人', '她是中国人', '老师是中国人', '中国人', '是中国人'], '中文老师是中国人。'), ('中文老师工作忙吗？', ['中文老师工作很忙', '她工作很忙', '老师工作很忙', '很忙', '工作很忙', '对她工作很忙'], '她工作很忙。'),
      ('安妮是谁的女朋友？', ['安妮是陈天中的女朋友', '她是陈天中的女朋友', '陈天中的女朋友', '是陈天中的女朋友', '陈天中'], '安妮是陈天中的女朋友。'), ('白家月是哪国人？', ['白家月是法国人', '她是法国人', '法国人', '是法国人'], '白家月是法国人。')]
p3 = [dict({'type': 'text', 'q': f'({k + 1}) {q}', 'acc': acc, 'ex': ex}, **({'zh': DV} if k == 0 else {})) for k, (q, acc, ex) in enumerate(HD)]
ghi('我是中国人 · Mình là người Trung Quốc', 'Bài 3 (PPT vàng của cô)', vocab, R, gram, keys, hq, ka, ch, qq, [
    {'t': 'Phần 1 · Chọn bộ thủ của các chữ Hán sau', 'items': p1}, {'t': 'Phần 2 · Đặt từ trong ngoặc vào vị trí thích hợp', 'items': p2},
    {'t': 'Phần 3 · Đọc đoạn văn và trả lời câu hỏi (gõ chữ Hán)', 'items': p3},
    {'t': 'Phần 4 · Nộp trên Google Classroom', 'items': [{'type': 'photo', 'q': 'Quay video giới thiệu bản thân và một người bạn: 我叫……，我是……人。这是我同学，她叫……，她也是……人。'},
                                                     {'type': 'photo', 'q': 'BT SBT bài 3: làm vào sách, chụp ảnh nộp.'}]}])
