"""HSK 1 · Bài 3 (我是中国人): các gian luyện kỹ năng + Ôn Cố + Khoa Cử → skills-3.json (hàm chung tools/ky_nang_hsk1.py, phương án đúng viết đầu tiên).
Chạy: python3 tools/soan_ky_nang_hsk1_bai3.py && python3 tools/skills_audio.py content/hsk-1/skills-3.json && python3 tools/hz_data.py /tmp/hw/package"""
from ky_nang_hsk1 import *
import ky_nang_hsk1 as kn
bat_dau(3, {}); 
kn.CAST.update({'wang': nv(('wangyifei', '王一飞'), 'cô Vương Nhất Phi', 'F'), 'chen': nv(('chentianzhong', '陈天中'), 'Trần Thiên Trung', 'M'), 'an': nv(('anni', '安妮'), 'Annie', 'F3'),
             'bai': nv(('baijiayue', '白家月'), 'Bạch Gia Nguyệt', 'F2'), 'li': nv(('liwen', '李文'), 'Lý Văn', 'M2'), 'xue': nv(('wangyixue', '王一雪'), 'Vương Nhất Tuyết', 'F'),
             'yy': {'img': 'img/nv/yaoyao.webp', 'zh': '瑶瑶', 'p': 'Yáoyao', 'vi': 'YAOYAO', 'v': 'F2'}})
CO = lambda n: IMG('co-' + n)
van = gian(['wang', 'chen', 'an', 'bai', 'li'],
  P('Phần 1 · Nghe từ, chọn nghĩa', [lw('姐姐', 'bạn gái', 'cô giáo', 'bạn học'), lw('工作', 'tiếng Trung', 'tên', 'người'), lw('忙', 'nhớ', 'đúng', 'vui, vui vẻ'), lw('谁', 'nào', 'gì, cái gì', 'này, đây'), lw('想', 'quen, làm quen', 'bận, bận rộn', 'gọi là'),
                                    lw('对', 'không', 'vẫn, còn', 'quá, lắm')], 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.'),
  P('Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', [ltf('忙'), ltf('女朋友', '姐姐'), ltf('中文'), ltf('法国', '泰国'), ltf('高兴')]),
  P('Phần 3 · Nghe câu, chọn ảnh', [lpic('bai', '我是法国人。', [CO('faguo'), CO('zhongguo'), CO('taiguo')], '法国: nước Pháp — cờ xanh, trắng, đỏ.'), lpic('li', '我是中国人。', [CO('zhongguo'), CO('faguo'), CO('meiguo')], '中国: Trung Quốc.'),
                                   lpic('chen', '这是我女朋友。', [H('女朋友'), H('中文'), H('忙')], '女朋友: bạn gái.')]),
  P('Phần 4 · Nghe hội thoại, chọn câu đúng', [
      ldq([('an', '你是哪国人？'), ('chen', '我是泰国人。')], ['陈天中是泰国人。', '陈天中是中国人。', '安妮是法国人。'], '我是泰国人.'),
      ldq([('bai', '这是谁？'), ('li', '这是我姐姐。')], ['这是李文的姐姐。', '这是李文的老师。', '这是白家月的姐姐。'], '李文 nói: 这是我姐姐.'),
      ldq([('chen', '老师，您工作忙吗？'), ('wang', '我工作不太忙。')], ['老师不太忙。', '老师很忙。', '陈天中不太忙。'], '不太忙: không bận lắm.'),
      ldq([('li', '你的中文老师是中国人吗？'), ('bai', '对，我的中文老师是中国人。')], ['白家月的老师是中国人。', '白家月是中国人。', '李文的老师是法国人。'], '我的中文老师是中国人.')]),
  P('Phần 5 · Nghe hội thoại, điền từ', [lfill(['谁', '女朋友', '哪', '也'], [('an', '这是谁？', '谁'), ('chen', '这是我女朋友。', '女朋友'), ('an', '她是哪国人？', '哪'), ('chen', '她也是泰国人。', '也')],
      {'谁': '谁: ai', '女朋友': '女朋友: bạn gái', '哪': '哪国人: người nước nào', '也': '也: cũng'})], 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.'))
luan = gian(['wang', 'chen', 'an', 'bai', 'li', 'xue'],
  P('Phần 1 · Nói theo bài khóa', [say('我是中国人。', 'Mình là người Trung Quốc.', 'k1-1'), say('这是谁？', 'Đây là ai vậy?', 'k2-1'), say('这是我女朋友。', 'Đây là bạn gái mình.', 'k2-2'), say('你女朋友是哪国人？', 'Bạn gái của bạn là người nước nào?', 'k2-3'),
      say('你工作还忙吗？', 'Công việc của em vẫn bận à?', 'k3-3'), say('我不太忙。我们很想你。', 'Chị không bận lắm. Mọi người rất nhớ em.', 'k3-5'), say('我也想你们。', 'Em cũng nhớ mọi người.', 'k3-6')], 'Nghe giọng mẫu rồi bấm 🎤 nói theo.'),
  P('Phần 2 · Trò chuyện cùng YAOYAO', [chat('你是哪国人？', '我是越南人。', ['我是'], ['我是越南人', '越南人'], 'Trả lời: 我是 + tên nước + 人。'), chat('你是老师吗？', '我不是老师，我是学生。', ['我不是', '不是', '我是', '对'], ['不是', '我是学生'], 'Trả lời: 不是，我是…… hoặc 对，我是……。'),
      chat('你工作忙吗？', '我工作不太忙。', ['我工作', '很忙', '不忙', '不太忙', '我很忙', '我不'], ['我很忙', '不太忙', '我不太忙'], '很忙 / 不太忙 / 不忙。'), chat('你的中文老师是中国人吗？', '不是，她是越南人。', ['不是', '对', '是', '她是', '我的'], ['对', '不是', '她是越南人', '对她是中国人'], '对，她是中国人。/ 不是，她是……人。'),
      dict(q='Ôn Bài 2', **chat('很高兴认识你。', '认识你我也很高兴。', ['认识你', '我也很高兴', '也很高兴'], ['认识你我也很高兴', '我也很高兴'], 'Ôn Bài 2: 认识你我也很高兴。'))], 'YAOYAO nói, em đáp lại bằng câu của mình.'),
  P('Phần 3 · Nhìn ảnh, nói một câu', [picsay(IMG('mt-1'), '她是我女朋友。', [['女朋友']]), picsay(H('忙'), '我工作很忙。', [['忙']]), picsay(CO('yuenan'), '我是越南人。', [['越南']])]))
PSG = [('大家好！我叫李文，我是中国人。', 'Chào mọi người! Mình tên là Lý Văn, mình là người Trung Quốc.'), ('我是学生，我还不是老师。', 'Mình là học sinh, mình vẫn chưa phải giáo viên.'), ('这是白家月，她是我同学。', 'Đây là Bạch Gia Nguyệt, bạn ấy là bạn học của mình.'),
       ('白家月是法国人，她不是中国人。', 'Bạch Gia Nguyệt là người Pháp, bạn ấy không phải người Trung Quốc.'), ('她的中文老师叫王一飞。', 'Cô giáo tiếng Trung của bạn ấy tên là Vương Nhất Phi.'), ('王老师工作很忙，我们很想她。', 'Cô Vương công việc rất bận, chúng mình rất nhớ cô.')]
tang = gian(['li'],
  P('Phần 1 · Nhận mặt chữ', [chu('谁', '这', '哪', '她'), chu('忙', '想', '对', '太'), chu('工作', '中文', '名字', '姐姐'), chu('国', '人', '的', '还'), am('女朋友', 'nǚpéngyǒu', 'nǔpéngyou', 'nǚpēngyou'), am('姐姐', 'jiějiě', 'jiéjie', 'jièjie'), am('还', 'huán', 'hāi', 'hài')], 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.'),
  P('Phần 2 · Đọc đoạn văn', [passage('我的同学', [('li', a, b) for a, b in PSG])], 'Bật/tắt phiên âm và nghĩa; nghe mẫu rồi tự đọc từng câu.'),
  P('Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', [rtf('李文是中国人。', True, '我叫李文，我是中国人.'), rtf('白家月也是中国人。', False, '她不是中国人.'), rtf('王一飞是中文老师。', True, '她的中文老师叫王一飞.'), rtf('王老师不忙。', False, '王老师工作很忙.')]),
  P('Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', [rq('白家月是哪国人？', '白家月是法国人。', [['法国']], '她是法国人.'), rq('白家月的中文老师叫什么名字？', '她的中文老师叫王一飞。', [['王一飞']], '她的中文老师叫王一飞.')]),
  P('Phần 5 · Nối câu hỏi với câu trả lời', [match([('你是哪国人？', '我是泰国人。'), ('这是谁？', '这是我姐姐。'), ('你工作忙吗？', '我不太忙。'), ('你叫什么名字？', '我叫安妮。')], '哪国人 → quốc tịch; 谁 → người; 忙吗 → 忙 / 不忙; 名字 (Bài 2) → 我叫…….')]))
hanm = gian(None,
  P('Phần 1 · Viết chữ theo nét', stroke(('人', 'rén', 'người'), ('国', 'guó', 'nước'), ('她', 'tā', 'cô ấy'), ('忙', 'máng', 'bận'), ('想', 'xiǎng', 'nhớ'), ('这', 'zhè', 'này, đây')), 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.'),
  P('Phần 2 · Sắp xếp thành câu', [order(['人', '你', '哪国', '是'], '你是哪国人？', '哪国人 đứng sau 是.'), order(['女朋友', '这', '陈天中', '是', '的'], '这是陈天中的女朋友。', 'A + 的 + N.'), order(['忙', '还', '工作', '你', '吗'], '你工作还忙吗？', '吗 đứng cuối câu.'),
      order(['不太', '我', '忙', '工作'], '我工作不太忙。', '不太 + tính từ.'), order(['也', '我', '你们', '想'], '我也想你们。', '也 đứng trước động từ.')]),
  P('Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', [tr('Bạn là người nước nào?', '你是哪国人？', [['哪国人']], '哪国人: người nước nào.', ['吗']), tr('Đây là bạn học của mình.', '这是我同学。', [['这是'], ['同学']], '我(的)同学.'), tr('Công việc của bạn bận không?', '你工作忙吗？', [['工作'], ['忙吗']], '……吗？'),
      tr('Cô giáo tiếng Trung của mình là người Trung Quốc.', '我的中文老师是中国人。', [['中文老师'], ['中国人']], 'A + 的 + N + 是 …')], 'Bật bàn phím tiếng Trung (pinyin) để gõ.'),
  P('Phần 4 · Nhìn tranh viết câu (gõ chữ Hán)', [picw('Cô giáo Vương Nhất Phi đang làm việc. Viết một câu về công việc của cô.', IMG('mt-2'), '王老师工作很忙。', [['忙', '工作', '老师']], 'Ví dụ: 王老师工作很忙。'), picw('Đây là cờ nước nào? Viết câu “Tôi là người …”.', CO('yuenan'), '我是越南人。', [['越南'], ['人']], '我是越南人。')]))
on = gian(['wang', 'an', 'li', 'bai'],
  P('Phần 1 · Ôn Bài 1–2: nghe từ, chọn nghĩa', [lw('名字', 'bạn học', 'cô giáo', 'xin hỏi'), lw('认识', 'vui, vui vẻ', 'xin lỗi', 'gọi là, tên là'), lw('没关系', 'đừng khách sáo', 'xin lỗi', 'cảm ơn'), lw('同学', 'mọi người', 'cô giáo', 'học sinh')], k='Ôn từ vựng cũ', go='Cẩm Nang Bài 1, 2'),
  P('Phần 2 · Ôn Bài 1–2: chọn đúng', [mcq(None, ['什么', '谁', '哪'], '你叫什么名字？', zh='你叫＿＿名字？'), mcq(None, ['也', '不', '叫'], '认识你我也很高兴。', zh='认识你我＿＿很高兴。'), mcq('Bạn nói “对不起！”, em đáp:', ['没关系！', '谢谢！', '不客气！'], '对不起 → 没关系.'),
      mcq('Câu nào đúng?', ['我也是学生。', '也我是学生。', '我是也学生。'], '也 đứng sau chủ ngữ, trước động từ.', op=False)], k='Ôn Bài 1–2', go='Giảng Đường Bài 2'),
  P('Phần 3 · Bài 3: chọn đúng', [mcq(None, ['的', '是', '吗'], 'A + 的 + N.', zh='她是王一飞＿＿姐姐。'), mcq('Câu nào đúng?', ['你是哪国人？', '你是哪国人吗？', '哪国人是你吗？'], 'Đã có 哪 thì không dùng 吗.', op=False), mcq('Câu nào đúng?', ['我很忙。', '我是忙。', '我忙很。'], 'Trước tính từ dùng 很.', op=False),
      mcq(None, ['太', '还', '的'], '不太忙: không bận lắm.', zh='我不＿＿忙。')], k='Ngữ pháp Bài 3', go='Cẩm Nang Bài 3'),
  P('Phần 4 · Nối các bài: sắp xếp thành câu', [order(['名字', '老师', '叫', '什么', '你的'], '你的老师叫什么名字？', 'Bài 2 (什么名字) + 的.'), order(['学生', '还', '吗', '是', '你'], '你还是学生吗？', '还 đứng trước 是.'), order(['认识', '高兴', '你们', '很', '我们'], '我们很高兴认识你们。', 'Bài 2 + 我们.')], k='Trật tự câu', go='Hàn Mặc Hiên'))
khoa = gian(['wang', 'chen', 'an', 'bai', 'li', 'xue'],
  P('Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', [ltf('工作'), ltf('想', '喂'), ltf('女朋友'), ltf('中国', '法国')], hsk='HSK · Nghe phần 1', k='Nghe: từ và hình', go='Vấn Thanh Đường'),
  P('Phần 2 · Nghe câu, chọn ảnh', [lpic('an', '她是泰国人。', [CO('taiguo'), CO('faguo'), CO('yuenan')], '泰国: Thái Lan.'), lpic('xue', '喂，你好！', [H('喂'), H('中文'), H('国')], '喂: a lô — gọi điện thoại.'), lpic('li', '王老师很忙。', [H('忙'), H('女朋友'), H('对')], '忙: bận.')], hsk='HSK · Nghe phần 2', k='Nghe: câu và hình', go='Vấn Thanh Đường'),
  P('Phần 3 · Nghe câu, chọn câu đáp lại', [mcq(None, ['这是我女朋友。', '我是泰国人。', '我不太忙。'], '这是谁？→ 这是我女朋友。', au=K('k2-1')), mcq(None, ['她是泰国人。', '她是我姐姐。', '她很忙。'], '哪国人 → 泰国人。', au=K('k2-3')), mcq(None, ['对，还很忙。', '对，我是老师。', '我也想你。'], '你工作还忙吗？→ 对，还很忙。', au=K('k3-3')),
      mcq(None, ['我叫李文。', '我是法国人。', '没关系！'], 'Ôn Bài 2: 你叫什么名字？→ 我叫李文。', au=K('k1-1', 2))], hsk='HSK · Nghe phần 3', k='Nghe: hỏi – đáp', go='Giảng Đường: bài khóa'),
  P('Phần 4 · Nhìn ảnh, chọn từ', [mcq('Chọn từ đúng với ảnh:', ['姐姐', '老师', '学生'], '姐姐 jiějie: chị gái.', pic=H('姐姐')), mcq('Chọn từ đúng với ảnh:', ['中文', '工作', '名字'], '中文 Zhōngwén: tiếng Trung.', pic=H('中文')), mcq('Chọn từ đúng với ảnh:', ['法国', '中国', '泰国'], '法国 Fǎguó: nước Pháp.', pic=CO('faguo'))], hsk='HSK · Đọc phần 1', k='Đọc: từ và hình', go='Giảng Đường: slide từ vựng'),
  P('Phần 5 · Chọn từ điền vào chỗ trống', [mcq(None, ['哪', '谁', '什么'], '哪国人.', zh='你女朋友是＿＿国人？'), mcq(None, ['谁', '哪', '吗'], '谁: ai.', zh='她是＿＿的老师？'), mcq(None, ['吗', '的', '谁'], 'Câu hỏi có / không: 吗.', zh='你是中国人＿＿？'), mcq(None, ['请问', '对不起', '谢谢'], 'Ôn Bài 2: 请问: xin hỏi.', zh='＿＿，你叫什么名字？')], hsk='HSK · Đọc phần 2', k='Đọc: dùng từ đúng', go='Cẩm Nang'),
  P('Phần 6 · Nối câu với câu đáp', [match([('你是法国人吗？', '不是，我是泰国人。'), ('她是谁？', '她是我的中文老师。'), ('姐姐，你忙吗？', '我不忙，我很想你。'), ('对不起！', '没关系！')], '……吗 → 对 / 不是; 谁 → người; 忙吗 → 不忙; 对不起 (Bài 2) → 没关系.')], hsk='HSK · Đọc phần 3', k='Đọc: hỏi – đáp', go='Tàng Thư Các'),
  P('Phần 7 · Viết', [order(['老师', '是', '的', '她', '中文', '我'], '她是我的中文老师。', 'A 是 B; 我的中文老师.', alt=['我是她的中文老师']), order(['是', '不', '我', '法国人'], '我不是法国人。', '不 trước 是.'), tr('Đây là ai?', '这是谁？', [['谁']], '这是谁？'), tr('Chúng mình rất nhớ bạn.', '我们很想你。', [['我们'], ['想你']], '很想你.'),
      rq('你是哪国人？', '我是越南人。', [['人'], ['我是', '越南']], 'Trả lời thật: 我是……人。', ['哪'])], 'Sắp xếp thẻ thành câu; gõ chữ Hán.', hsk='HSK · Viết', k='Viết câu', go='Hàn Mặc Hiên'))
ket_thuc({'van-thanh': van, 'luan-dao': luan, 'tang-thu': tang, 'han-mac': hanm, 'on-co': on, 'khoa-cu': khoa}, bo=('越南',))
