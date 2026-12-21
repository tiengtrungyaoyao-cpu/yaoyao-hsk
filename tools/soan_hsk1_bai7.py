#!/usr/bin/env python3
"""HSK 1 · Bài 7 (我晚上六点半下班): ghi content/hsk-1/7.json (từ vựng âm sách, Cẩm Nang, Lôi Đài, BTVN) + thêm Bài 7 vào index.json.
Cô chốt 21/12/2026: hộp quà đầu giờ TỔNG 8 hộp = 4 hộp câu hỏi (games.js tự thêm 4 hộp đặc biệt); ôn tập và trò chơi trộn cả kiến thức CŨ.
BTVN = phiếu tự luận Bài 7 của cô (PHIẾU BT TỰ LUẬN HSK1 3.0 tr.11–12 + đáp án) + nộp video/SBT.
Chạy: python3 tools/soan_hsk1_bai7.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-1/'
M = 'media/7/'; MC = 'content/hsk-1/media/7/'; M6 = 'content/hsk-1/media/6/'

W = [('现在', 'xiànzài', 'bây giờ, hiện tại', 'xianzai', '现在几点？'), ('点', 'diǎn', 'giờ', 'dian', '现在八点。'),
     ('早上', 'zǎoshang', 'buổi sáng, sáng sớm', 'zaoshang', '早上八点四十。'), ('上午', 'shàngwǔ', 'buổi sáng', 'shangwu', '我上午十点十分有课。'),
     ('分', 'fēn', 'phút', 'fen', '现在八点十分。'), ('课', 'kè', 'tiết học, giờ học', 'ke', '我上午有课。'),
     ('下午', 'xiàwǔ', 'buổi chiều', 'xiawu', '我们下午两点见吧。'), ('见', 'jiàn', 'gặp, gặp mặt', 'jian', '明天见！'),
     ('吧', 'ba', 'nhé (đề nghị, thương lượng)', 'ba', '你去超市买吧。'), ('电影院', 'diànyǐngyuàn', 'rạp chiếu phim', 'dianyingyuan', '下午我想去电影院看电影。'),
     ('看', 'kàn', 'xem, nhìn, đọc', 'kan', '我想看电影。'), ('电影', 'diànyǐng', 'phim, điện ảnh', 'dianying', '我很喜欢看中国电影。'),
     ('事', 'shì', 'việc, sự việc', 'shi', '我下午还有事。'), ('上课', 'shàngkè', 'lên lớp, đi học', 'shangke', '我们八点上课。'),
     ('呢', 'ne', 'trợ từ cuối câu (xác nhận)', 'ne', '我明天还上课呢。'), ('半', 'bàn', 'một nửa, rưỡi', 'ban', '现在九点半。'),
     ('下课', 'xiàkè', 'tan học', 'xiake', '我四点半下课。'), ('在', 'zài', 'ở, tại', 'zai', '你在哪儿呢？'),
     ('家', 'jiā', 'nhà', 'jia', '我在家里呢。'), ('里', 'li', 'trong, bên trong', 'li', '超市里有很多东西。'),
     ('晚上', 'wǎnshang', 'buổi tối', 'wanshang', '我晚上六点半下班。'), ('医院', 'yīyuàn', 'bệnh viện', 'yiyuan', '我八点去医院上班。'),
     ('上班', 'shàngbān', 'đi làm, vào ca', 'shangban', '妈妈去医院上班。'), ('店', 'diàn', 'cửa hàng, cửa tiệm', 'dian4', '你去店里买些菜吧。'),
     ('菜', 'cài', 'thức ăn, món ăn, rau', 'cai', '妈妈做的菜非常好吃。'), ('分钟', 'fēnzhōng', 'phút (khoảng thời gian)', 'fenzhong', '我们休息十分钟。'),
     ('后', 'hòu', 'sau, sau đó', 'hou', '我十分钟后去。')]

d = {'lesson': '7', 'title': '我晚上六点半下班 · Em tan làm lúc 6 rưỡi tối',
     'giangDuong': {'source': 'Bài 7 (dựng theo sách)', 'slides': 'slides-7.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Cách nói giờ (2): buổi + số + 点 + số + 分', 'ex': [['现在八点十分。', 'Bây giờ là 8 giờ 10 phút.'], ['我上午十点十分有课。', 'Tôi có tiết lúc 10 giờ 10 sáng.'],
                                                        ['下午两点半', '2 rưỡi chiều']],
   'q': '9:05 đọc là 九点五分 hay 九点零五分?', 'a': '九点零五分 — dưới 10 phút đọc thêm 零. 10 phút: 十分 (không bỏ 分).'},
  {'t': 'Trợ từ ngữ khí “吧” (1): ……吧。(đề nghị, bàn bạc)', 'ex': [['我们下午两点见吧。', 'Chúng ta gặp lúc 2 giờ chiều nhé.'], ['你去超市买吧。', 'Bạn đi siêu thị mua nhé.']],
   'q': 'Muốn rủ bạn “Mình đi xem phim nhé” nói thế nào?', 'a': '我们去看电影吧。'},
  {'t': 'Trợ từ ngữ khí “呢” (2): ……呢。(xác nhận sự việc)', 'ex': [['我明天下午两点还上课呢。', '2 giờ chiều mai tôi còn lên lớp đấy.'], ['我在家里呢。', 'Tôi đang ở nhà.']],
   'q': '吗 và 呢 ở cuối câu khác nhau thế nào?', 'a': '吗: câu hỏi có/không. 呢 (2): xác nhận sự việc (我还有事呢。).'},
  {'t': 'Vị trí trạng ngữ: S + phó từ / thời gian + V', 'ex': [['她上午十点半上课。', 'Cô ấy lên lớp lúc 10 rưỡi sáng.'], ['我不想去。', 'Tôi không muốn đi.']],
   'q': 'Sửa câu: 她上课上午十点半。', 'a': '她上午十点半上课。 — thời gian đứng trước động từ.'}],
 'keys': ['Giờ chẵn: số + 点; 2 giờ nói 两点.', 'Buổi: 早上 · 上午 · 中午 · 下午 · 晚上 + giờ.', '半 = rưỡi: 六点半 (6:30).',
          '里 sau 家, 超市… đọc thanh nhẹ li (家里, 店里).', '分 (thời điểm: 八点十分) ≠ 分钟 (khoảng thời gian: 十分钟).']}

# Lôi Đài — hộp quà ôn tập: 4 hộp câu hỏi (trộn Bài 4–6), games.js thêm 4 hộp đặc biệt = 8 hộp
d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'dich', 'q': 'Tôi muốn đi siêu thị mua sữa.', 'a': '我想去超市买牛奶。', 'ap': 'Wǒ xiǎng qù chāoshì mǎi niúnǎi.'},
    {'k': 'xep', 'tiles': ['坐', '我们', '去', '出租车'], 'q': 'Xếp các thẻ thành câu.', 'a': '我们坐出租车去。', 'ap': 'Wǒmen zuò chūzūchē qù.'},
    {'k': 'sua', 'q': '我会不做饭。', 'a': '我不会做饭。', 'ap': 'Bài 5: 不 đứng trước 会.'},
    {'k': 'hinh', 'img': M6 + 'h-baozi.webp', 'q': 'Nhìn hình: đây là gì? Em có muốn ăn không?', 'a': '这是包子。我想吃包子。', 'ap': 'Zhè shì bāozi. Wǒ xiǎng chī bāozi.'},
 ]},
 'kantu': [
    {'img': MC + 'h-dian.webp', 'opts': ['分', '点', '半', '号'], 'ans': 1, 'fb': '点  diǎn · giờ'},
    {'img': MC + 'h-wanshang.webp', 'opts': ['早上', '下午', '晚上', '上午'], 'ans': 2, 'fb': '晚上  wǎnshang · buổi tối'},
    {'img': MC + 'h-yiyuan.webp', 'opts': ['医院', '超市', '电影院', '店'], 'ans': 0, 'fb': '医院  yīyuàn · bệnh viện'},
    {'img': MC + 'h-dianying.webp', 'opts': ['电话', '电脑', '手机', '电影'], 'ans': 3, 'fb': '电影  diànyǐng · phim'},
    {'img': MC + 'h-jia.webp', 'opts': ['家', '店', '国', '课'], 'ans': 0, 'fb': '家  jiā · nhà'},
    {'img': MC + 'h-cai.webp', 'opts': ['包子', '菜', '米饭', '牛奶'], 'ans': 1, 'fb': '菜  cài · rau, thức ăn'},
    {'img': MC + 'h-shangke.webp', 'opts': ['上班', '下课', '上课', '下班'], 'ans': 2, 'fb': '上课  shàngkè · lên lớp'},
    {'img': MC + 'h-ban.webp', 'opts': ['半', '些', '分', '多'], 'ans': 0, 'fb': '半  bàn · một nửa'},
    {'img': M6 + 'h-chuzuche.webp', 'opts': ['手机', '超市', '出租车', '电影院'], 'ans': 2, 'fb': 'Ôn Bài 6 · 出租车  chūzūchē · xe taxi'},
    {'m': 'bây giờ', 'opts': ['今天', '现在', '明天', '晚上'], 'ans': 1, 'fb': '现在  xiànzài · bây giờ'},
    {'m': 'gặp, gặp mặt', 'opts': ['看', '见', '在', '吃'], 'ans': 1, 'fb': '见  jiàn · gặp'},
    {'m': 'nghỉ, nghỉ ngơi (Bài 5)', 'opts': ['休息', '下班', '上课', '工作'], 'ans': 0, 'fb': 'Ôn Bài 5 · 休息  xiūxi · nghỉ ngơi'},
 ],
 'qieshuiguo': [
    {'prompt': '现在＿＿点？', 'fruits': [{'t': '几', 'f': 'cam'}, {'t': '多少', 'f': 'tao'}, {'t': '什么', 'f': 'kiwi'}, {'t': '哪儿', 'f': 'chuoi'}], 'ans': 0, 'fb': '现在几点？'},
    {'prompt': '我们下午两点见＿＿。(nhé)', 'fruits': [{'t': '吗', 'f': 'dao'}, {'t': '呢', 'f': 'duahau'}, {'t': '吧', 'f': 'cam'}, {'t': '的', 'f': 'tao'}], 'ans': 2, 'fb': '我们下午两点见吧。'},
    {'prompt': '喂，你在哪儿＿＿？', 'fruits': [{'t': '吧', 'f': 'kiwi'}, {'t': '呢', 'f': 'chuoi'}, {'t': '吗', 'f': 'dao'}, {'t': '了', 'f': 'duahau'}], 'ans': 1, 'fb': '喂，你在哪儿呢？'},
    {'prompt': '我晚上六点＿＿下班。(rưỡi)', 'fruits': [{'t': '分', 'f': 'tao'}, {'t': '些', 'f': 'cam'}, {'t': '多', 'f': 'kiwi'}, {'t': '半', 'f': 'dao'}], 'ans': 3, 'fb': '我晚上六点半下班。'},
    {'prompt': '我八点去医院＿＿。', 'fruits': [{'t': '上班', 'f': 'duahau'}, {'t': '下课', 'f': 'chuoi'}, {'t': '休息', 'f': 'tao'}, {'t': '吃饭', 'f': 'cam'}], 'ans': 0, 'fb': '我八点去医院上班。'},
    {'prompt': '我十分钟＿＿去。', 'fruits': [{'t': '后', 'f': 'kiwi'}, {'t': '里', 'f': 'dao'}, {'t': '半', 'f': 'cam'}, {'t': '点', 'f': 'chuoi'}], 'ans': 0, 'fb': '我十分钟后去。'},
    {'prompt': '(Bài 6) 我们＿＿去？(bằng cách nào)', 'fruits': [{'t': '什么', 'f': 'tao'}, {'t': '怎么', 'f': 'duahau'}, {'t': '哪儿', 'f': 'cam'}, {'t': '几', 'f': 'kiwi'}], 'ans': 1, 'fb': '我们怎么去？'},
    {'prompt': '(Bài 5) 我姐姐＿＿做饭。(biết)', 'fruits': [{'t': '想', 'f': 'chuoi'}, {'t': '是', 'f': 'dao'}, {'t': '有', 'f': 'cam'}, {'t': '会', 'f': 'tao'}], 'ans': 3, 'fb': '我姐姐会做饭。'},
 ],
 'guoqiao': [
    {'tiles': ['我', '上午', '十点', '有课'], 'p': 'Wǒ shàngwǔ shí diǎn yǒu kè.', 'vi': 'Tôi có tiết lúc 10 giờ sáng.'},
    {'tiles': ['我们', '下午', '见', '吧'], 'p': 'Wǒmen xiàwǔ jiàn ba.', 'vi': 'Chiều nay chúng ta gặp nhé.'},
    {'tiles': ['我', '在', '家里', '呢'], 'p': 'Wǒ zài jiā li ne.', 'vi': 'Tôi đang ở nhà.'},
    {'tiles': ['她', '想去', '电影院', '看电影'], 'p': 'Tā xiǎng qù diànyǐngyuàn kàn diànyǐng.', 'vi': 'Cô ấy muốn đi rạp xem phim.'},
    {'tiles': ['我', '坐', '出租车', '去医院'], 'p': 'Wǒ zuò chūzūchē qù yīyuàn.', 'vi': 'Tôi đi taxi đến bệnh viện.'},
 ],
}
for g in d['loiDai']['qieshuiguo']: assert not kiem(g['fb'], 8), g
for g in d['loiDai']['guoqiao']: assert not kiem(''.join(g['tiles']), 8), g; assert len(g['tiles']) <= 4 and all(len(t) <= 3 for t in g['tiles']), g
assert len(d['loiDai']['onTap']['hopqua']) == 4

# ---- BTVN: phiếu tự luận Bài 7
TG = [('7:00', ['早上七点', '早上七点钟']), ('10:10', ['上午十点十分']), ('14:05', ['下午两点零五分', '下午两点零五']), ('16:30', ['下午四点半', '下午四点三十分', '下午四点三十']),
      ('6:45', ['晚上六点四十五分', '晚上六点四十五', '晚上六点三刻']), ('21:15', ['晚上九点十五分', '晚上九点十五', '晚上九点一刻'])]
TG[4] = ('6:45 (tối)', TG[4][1])
p1 = [{'id': f'q{k + 1}', 'type': 'text', 'q': f'({k + 1}) {t}', 'acc': acc, 'ex': acc[0] + ('（10 phút: không bỏ 分）' if t == '10:10' else '')} for k, (t, acc) in enumerate(TG)]
CH = [('我们明天上午十点在电影院见____。', ['吗', '吧', '呢'], '吧', '吧 biểu thị đề nghị.'), ('喂，你在哪儿____？', ['吧', '吗', '呢'], '呢', '在哪儿呢？'),
      ('A：你下午去看电影吗？ B：不去，我下午还有事____。', ['吧', '吗', '呢'], '呢', '呢 xác nhận sự thật.'), ('A：现在____？ B：现在九点二十。', ['几点', '几号', '星期几'], '几点', 'Hỏi giờ: 几点.'),
      ('我们去店里买____菜吧。', ['一些', '一个', '几'], '一些', '一些 + danh từ: một ít.')]
p2 = [{'id': f'q{7 + k}', 'type': 'mc', 'q': q, 'opts': o, 'a': a, 'ex': ex} for k, (q, o, a, ex) in enumerate(CH)]
TB = [('(1) 刘明早上几点去医院上班？', ['刘明早上八点去医院上班', '他早上八点去医院上班', '早上八点', '早上八点去医院上班']),
      ('(2) 刘明几点下班？', ['刘明下午五点半下班', '他下午五点半下班', '刘明下午五点三十分下班', '下午五点半', '刘明五点半下班', '下午五点半下班']),
      ('(3) 刘明下班后去哪儿？去做什么？', ['刘明下班后去店里买菜', '他下班后去店里买菜', '去店里买菜', '刘明下午六点去店里买菜']),
      ('(4) 刘明晚上几点做晚饭？', ['刘明晚上七点做晚饭', '他晚上七点做晚饭', '晚上七点刘明做晚饭', '晚上七点', '晚上七点做晚饭']),
      ('(5) 刘明晚上几点看电影？', ['刘明晚上八点十分看电影', '他晚上八点十分看电影', '晚上八点十分刘明看电影', '晚上八点十分', '晚上八点十分看电影'])]
p3 = [{'id': f'q{12 + k}', 'type': 'text', 'q': q, 'acc': acc, 'ex': acc[0] + '。— từ chỉ thời gian đứng trước động từ.'} for k, (q, acc) in enumerate(TB)]
hw = {'parts': [
    {'t': 'Phần 1 · Viết thời gian bằng chữ Hán (dùng 早上、上午、下午、晚上)', 'note': 'Ví dụ: 8:00 sáng → 早上八点', 'items': p1},
    {'t': 'Phần 2 · Chọn từ thích hợp', 'items': p2},
    {'t': 'Phần 3 · Thời gian biểu thứ Hai của 刘明 — trả lời bằng câu hoàn chỉnh',
     'ex': '早上 8:00 去医院上班 · 下午 5:30 下班 · 下午 6:00 去店里买菜 · 晚上 7:00 做晚饭 · 晚上 8:10 看电影', 'items': p3},
    {'t': 'Phần 4 · Nộp trên Google Classroom', 'items': [
        {'id': 'q17', 'type': 'photo', 'q': 'Quay video kể về một ngày của em: 早上……点我……。上午……。下午……点下课 / 下班。晚上……。'},
        {'id': 'q18', 'type': 'photo', 'q': 'BT SBT bài 7: làm vào sách, chụp ảnh nộp.'}]}]}
d['homework'] = hw

for v in d['vocab']: assert os.path.exists(C + v['a']), v['a']
for k in d['loiDai']['kantu']:
    if k.get('img'): assert os.path.exists(ROOT + k['img']), k['img']
assert os.path.exists(ROOT + d['loiDai']['onTap']['hopqua'][3]['img'])
json.dump(d, open(C + '7.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['7'] = {'title': d['title'], 'file': '7.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('7.json + index.json xong')
