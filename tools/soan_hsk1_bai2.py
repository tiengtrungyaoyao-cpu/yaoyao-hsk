#!/usr/bin/env python3
"""HSK 1 · Bài 2 (我叫李文): ghi content/hsk-1/2.json (từ vựng âm sách, Cẩm Nang, Lôi Đài, BTVN) + thêm Bài 2 vào index.json.
Cô chốt 21/12/2026: hộp quà đầu giờ TỔNG 8 hộp = 4 hộp câu hỏi (games.js tự thêm 4 hộp đặc biệt); ôn tập và trò chơi trộn cả kiến thức CŨ.
Trò chơi trong PPT vàng của cô: 切水果 ôn Bài 1 (slide 4–9) → chém quả (trộn Bài 1 + Bài 2); nhìn hình/nghĩa chọn từ (slide 75–82) → kantu.
BTVN = phiếu tự luận Bài 2 của cô (PHIẾU BT TỰ LUẬN HSK1 3.0 tr.2–3 + đáp án) + nộp video/SBT.
Chạy: python3 tools/soan_hsk1_bai2.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-1/'
M = 'media/2/'; MC = 'content/hsk-1/media/2/'

W = [('请问', 'qǐngwèn', 'xin hỏi', 'qingwen', '请问，你叫什么名字？'), ('你', 'nǐ', 'bạn, anh, chị, em...', 'ni', '你好，安妮！'),
     ('叫', 'jiào', 'gọi là, tên là', 'jiao', '我叫李文。'), ('什么', 'shénme', 'gì, cái gì', 'shenme', '你叫什么名字？'),
     ('名字', 'míngzi', 'tên', 'mingzi', '老师叫什么名字？'), ('我', 'wǒ', 'tôi, mình...', 'wo', '我叫陈天中。'),
     ('不', 'bù', 'không', 'bu', '我不是安妮。'), ('是', 'shì', 'là', 'shi', '我是白家月。'),
     ('对不起', 'duìbuqǐ', 'xin lỗi', 'duibuqi', '对不起！'), ('没关系', 'méi guānxi', 'không sao', 'meiguanxi', '没关系！'),
     ('没事', 'méishì', 'không sao', 'meishi', '没事，没事！'), ('很', 'hěn', 'rất', 'hen', '我很好。'),
     ('高兴', 'gāoxìng', 'vui, vui vẻ', 'gaoxing', '我也很高兴。'), ('认识', 'rènshi', 'quen, làm quen', 'renshi', '很高兴认识你。'),
     ('也', 'yě', 'cũng', 'ye', '我也是学生。'),
     ('王一飞', 'Wáng Yīfēi', 'Vương Nhất Phi (tên người)', 'wangyifei', '王一飞是老师。'), ('陈天中', 'Chén Tiānzhōng', 'Trần Thiên Trung (tên người)', 'chentianzhong', '我叫陈天中。'),
     ('安妮', 'Ānnī', 'Annie (tên người)', 'anni', '你好，安妮！'), ('白家月', 'Bái Jiāyuè', 'Bạch Gia Nguyệt (tên người)', 'baijiayue', '我是白家月。'),
     ('李文', 'Lǐ Wén', 'Lý Văn (tên người)', 'liwen', '你好！我叫李文。')]

d = {'lesson': '2', 'title': '我叫李文 · Mình tên là Lý Văn',
     'giangDuong': {'source': 'Bài 2 (PPT vàng của cô)', 'slides': 'slides-2.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Trật tự cơ bản của câu: Chủ ngữ + Vị ngữ + Tân ngữ (S + V + O)', 'ex': [['我叫陈天中。', 'Em tên là Trần Thiên Trung.'], ['我是白家月。', 'Mình là Bạch Gia Nguyệt.'],
                                                                         ['你叫什么名字？', 'Bạn tên là gì?']],
   'q': 'Sắp xếp: 名字 / 你 / 什么 / 叫', 'a': '你叫什么名字？ — câu hỏi giữ nguyên trật tự S + V + O, 什么 đứng ở chỗ cần hỏi.'},
  {'t': 'Biến điệu của “不”: bù → bú trước thanh 4', 'ex': [['不好 bù hǎo', 'không tốt'], ['不是 bú shì', 'không phải'], ['我不是安妮。', 'Mình không phải là Annie.']],
   'q': '不客气 đọc là bù kèqi hay bú kèqi?', 'a': 'bú kèqi — 客 thanh 4 nên 不 đổi thành thanh 2.'},
  {'t': 'Phó từ “也”: S + 也 + V / S + 也 + 很 + tính từ', 'ex': [['我也是学生。', 'Tôi cũng là học sinh.'], ['认识你我也很高兴。', 'Mình cũng rất vui được làm quen với bạn.']],
   'q': 'Câu nào đúng: 也我是学生 / 我也是学生 / 我是也学生?', 'a': '我也是学生。 — 也 đứng sau chủ ngữ, trước động từ.'}],
 'keys': ['Hỏi tên: 请问，你叫什么名字？ — Trả lời: 我叫……。', 'Xin lỗi: 对不起！ — Đáp: 没关系！/ 没事！',
          'Làm quen: 很高兴认识你。 — 认识你我也很高兴。', '“不” đứng TRƯỚC động từ / tính từ: 我不是安妮。',
          'Họ tên người Trung Quốc = 姓 (họ) + 名 (tên): 王一飞 = 王 + 一飞.']}

# Lôi Đài — hộp quà ôn tập Bài 1: 4 hộp câu hỏi, games.js thêm 4 hộp đặc biệt = 8 hộp
d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'chon', 'q': 'Cô giáo vào lớp nói “同学们好！”. Cả lớp đáp lại thế nào?', 'opts': ['老师好！', '再见！', '不客气！'], 'a': '老师好！', 'ap': 'Lǎoshī hǎo!'},
    {'k': 'dich', 'q': 'Em cảm ơn cô ạ!', 'a': '谢谢老师！', 'ap': 'Xièxie lǎoshī!'},
    {'k': 'doc', 'q': 'Đọc to: 大家好 · 不客气 · 同学们，再见！', 'a': '大家好 · 不客气 · 同学们，再见！', 'ap': 'dàjiā hǎo · bú kèqi · tóngxuémen, zàijiàn!'},
    {'k': 'hoidap', 'q': 'Đặt câu nói trước để bạn đáp lại: “不客气！”', 'a': '谢谢！', 'ap': 'Xièxie!'},
 ]},
 'kantu': [
    {'img': MC + 'h-renshi.webp', 'opts': ['认识', '高兴', '名字', '什么'], 'ans': 0, 'fb': '认识  rènshi · quen, làm quen'},
    {'img': MC + 'h-duibuqi.webp', 'opts': ['请问', '对不起', '没关系', '谢谢'], 'ans': 1, 'fb': '对不起  duìbuqǐ · xin lỗi'},
    {'img': MC + 'h-gaoxing.webp', 'opts': ['名字', '认识', '高兴', '对不起'], 'ans': 2, 'fb': '高兴  gāoxìng · vui, vui vẻ'},
    {'img': MC + 'h-mingzi.webp', 'opts': ['什么', '我', '你', '名字'], 'ans': 3, 'fb': '名字  míngzi · tên'},
    {'img': MC + 'h-meiguanxi.webp', 'opts': ['没关系', '不客气', '再见', '请问'], 'ans': 0, 'fb': '没关系  méi guānxi · không sao'},
    {'img': MC + 'h-jiao.webp', 'opts': ['是', '叫', '也', '很'], 'ans': 1, 'fb': '叫  jiào · gọi là, tên là'},
    {'m': 'xin hỏi', 'opts': ['请问', '什么', '认识', '叫'], 'ans': 0, 'fb': '请问  qǐngwèn · xin hỏi'},
    {'m': 'cũng', 'opts': ['很', '也', '不', '是'], 'ans': 1, 'fb': '也  yě · cũng'},
    {'m': 'rất', 'opts': ['也', '不', '很', '是'], 'ans': 2, 'fb': '很  hěn · rất'},
    {'m': 'tạm biệt (Bài 1)', 'opts': ['谢谢', '你好', '不客气', '再见'], 'ans': 3, 'fb': 'Ôn Bài 1 · 再见  zàijiàn · tạm biệt'},
    {'m': 'bạn học (Bài 1)', 'opts': ['老师', '同学', '学生', '大家'], 'ans': 1, 'fb': 'Ôn Bài 1 · 同学  tóngxué · bạn học'},
 ],
 'qieshuiguo': [
    {'prompt': '你叫＿＿名字？', 'fruits': [{'t': '什么', 'f': 'cam'}, {'t': '请问', 'f': 'tao'}, {'t': '很', 'f': 'kiwi'}, {'t': '也', 'f': 'chuoi'}], 'ans': 0, 'fb': '你叫什么名字？'},
    {'prompt': 'A：对不起！　B：＿＿！', 'fruits': [{'t': '谢谢', 'f': 'dao'}, {'t': '再见', 'f': 'duahau'}, {'t': '没关系', 'f': 'cam'}, {'t': '高兴', 'f': 'tao'}], 'ans': 2, 'fb': '没关系！'},
    {'prompt': '认识你我＿＿很高兴。', 'fruits': [{'t': '不', 'f': 'kiwi'}, {'t': '也', 'f': 'chuoi'}, {'t': '是', 'f': 'dao'}, {'t': '叫', 'f': 'duahau'}], 'ans': 1, 'fb': '认识你我也很高兴。'},
    {'prompt': '我＿＿是安妮，我是白家月。', 'fruits': [{'t': '很', 'f': 'tao'}, {'t': '也', 'f': 'cam'}, {'t': '叫', 'f': 'kiwi'}, {'t': '不', 'f': 'dao'}], 'ans': 3, 'fb': '我不是安妮，我是白家月。'},
    {'prompt': '(Bài 1) Cô giáo vào lớp, chào cả lớp:', 'fruits': [{'t': '大家好', 'f': 'duahau'}, {'t': '谢谢', 'f': 'chuoi'}, {'t': '再见', 'f': 'tao'}, {'t': '不客气', 'f': 'cam'}], 'ans': 0, 'fb': '大家好！'},
    {'prompt': '(Bài 1) Học sinh chào cô giáo:', 'fruits': [{'t': '你们好', 'f': 'kiwi'}, {'t': '您好', 'f': 'dao'}, {'t': '再见', 'f': 'cam'}, {'t': '谢谢', 'f': 'chuoi'}], 'ans': 1, 'fb': '老师，您好！'},
    {'prompt': '(Bài 1) Bạn nói “谢谢！”, em đáp:', 'fruits': [{'t': '谢谢', 'f': 'tao'}, {'t': '你好', 'f': 'duahau'}, {'t': '不客气', 'f': 'kiwi'}, {'t': '再见', 'f': 'dao'}], 'ans': 2, 'fb': '不客气！'},
    {'prompt': '(Bài 1) Tan học, em chào cô ra về:', 'fruits': [{'t': '你好', 'f': 'chuoi'}, {'t': '谢谢', 'f': 'cam'}, {'t': '大家好', 'f': 'tao'}, {'t': '再见', 'f': 'duahau'}], 'ans': 3, 'fb': '老师，再见！'},
 ],
 'guoqiao': [
    {'tiles': ['我', '叫', '李文'], 'p': 'Wǒ jiào Lǐ Wén.', 'vi': 'Mình tên là Lý Văn.'},
    {'tiles': ['你', '叫', '什么', '名字'], 'p': 'Nǐ jiào shénme míngzi?', 'vi': 'Bạn tên là gì?'},
    {'tiles': ['我', '不是', '安妮'], 'p': 'Wǒ bú shì Ānnī.', 'vi': 'Mình không phải là Annie.'},
    {'tiles': ['我', '也', '是', '学生'], 'p': 'Wǒ yě shì xuésheng.', 'vi': 'Mình cũng là học sinh.'},
    {'tiles': ['很', '高兴', '认识', '你'], 'p': 'Hěn gāoxìng rènshi nǐ.', 'vi': 'Rất vui được làm quen với bạn.'},
 ],
}
for g in d['loiDai']['qieshuiguo']: assert not kiem(g['fb'], 3), g
for g in d['loiDai']['guoqiao']: assert not kiem(''.join(g['tiles']), 3), g; assert len(g['tiles']) <= 4 and all(len(t) <= 3 for t in g['tiles']), g
assert len(d['loiDai']['onTap']['hopqua']) == 4

# ---- BTVN: phiếu tự luận Bài 2
SX = [(['叫', '我', '陈天中'], '我叫陈天中'), (['名字', '你', '什么', '叫'], '你叫什么名字'), (['不', '我', '是', '王老师'], '我不是王老师'),
      (['很', '认识', '高兴', '你'], '很高兴认识你'), (['也', '我', '学生', '是'], '我也是学生')]
p1 = [{'id': f'q{k + 1}', 'type': 'order', 'q': f'({k + 1})', 'tiles': t, 'a': a, 'ex': a + ('？' if a.endswith('名字') else '。')} for k, (t, a) in enumerate(SX)]
VL = [('(1) 我是学生。（chuyển sang câu phủ định）', ['我不是学生'], 'Phủ định: 不 đứng trước 是.'),
      ('(2) 李文是学生。（dùng “也”, chủ ngữ là 陈天中）', ['陈天中也是学生'], '也 đứng sau chủ ngữ, trước động từ.'),
      ('(3) 安妮不是老师。（dùng “也”, chủ ngữ là 我）', ['我也不是老师'], '也 đứng trước 不: 我也不是老师。'),
      ('(4) 我很高兴。（dùng “也”, chủ ngữ là 白家月）', ['白家月也很高兴'], '也 đứng trước 很.')]
p2 = [{'id': f'q{6 + k}', 'type': 'text', 'q': q, 'acc': acc, 'ex': acc[0] + '。 — ' + ex} for k, (q, acc, ex) in enumerate(VL)]
PY = [('不是', ['bú shì', 'bu2 shi4', 'bushi', 'bú shi']), ('不好', ['bù hǎo', 'bu4 hao3']), ('认识', ['rènshi', 'ren4shi', 'rèn shi', 'ren4 shi']),
      ('对不起', ['duìbuqǐ', 'dui4buqi3', 'duì bu qǐ', 'dui4 bu qi3'])]
p0 = [{'id': f'q{10 + k}', 'type': 'py', 'q': h, 'acc': acc, 'ex': acc[0] + ('（不 trước thanh 4 → bú）' if h == '不是' else '')} for k, (h, acc) in enumerate(PY)]
hw = {'parts': [
    {'t': 'Phần 1 · Sắp xếp các từ sau thành câu hoàn chỉnh', 'note': 'Chạm các thẻ theo thứ tự.', 'items': p1},
    {'t': 'Phần 2 · Viết lại câu theo yêu cầu trong ngoặc (gõ chữ Hán)', 'items': p2},
    {'t': 'Phần 3 · Viết phiên âm (chú ý biến điệu của 不)', 'note': 'Gõ dấu thanh hoặc số (bu2 shi4).', 'items': p0},
    {'t': 'Phần 4 · Viết đoạn tự giới thiệu', 'items': [
        {'id': 'q14', 'type': 'essay', 'q': 'Đọc đoạn mẫu rồi viết đoạn tự giới thiệu của em (thay tên, giữ cấu trúc). Mẫu: 老师好！同学们好！我叫陈天中。我是学生。认识你们，我很高兴。',
         'ex': 'Tham khảo: 老师好！同学们好！我叫＿＿。我是学生。认识你们，我很高兴。'}]},
    {'t': 'Phần 5 · Nộp trên Google Classroom', 'items': [
        {'id': 'q15', 'type': 'photo', 'q': 'Quay video tự giới thiệu: 大家好！我叫……。我是学生。很高兴认识你们！'},
        {'id': 'q16', 'type': 'photo', 'q': 'BT SBT bài 2: làm vào sách, chụp ảnh nộp.'}]}]}
d['homework'] = hw

for v in d['vocab']: assert os.path.exists(C + v['a']), v['a']
for k in d['loiDai']['kantu']:
    if k.get('img'): assert os.path.exists(ROOT + k['img']), k['img']
json.dump(d, open(C + '2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['2'] = {'title': d['title'], 'file': '2.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('2.json + index.json xong')
