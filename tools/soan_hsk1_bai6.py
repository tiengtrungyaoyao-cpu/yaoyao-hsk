#!/usr/bin/env python3
"""HSK 1 · Bài 6 (你的手机号是多少？): ghi content/hsk-1/6.json (từ vựng có âm sách, Cẩm Nang, Lôi Đài, BTVN) và thêm Bài 6 vào index.json.
Lôi Đài: 复习 = hộp quà ôn Bài 5 (9 hộp, mỗi hộp một dạng); 新课 = kantu / qieshuiguo / guoqiao (chỉ từ Bài 1–6).
BTVN (Thanh Đăng) = phiếu tự luận Bài 6 của cô (PHIẾU BT TỰ LUẬN HSK1 3.0, tr.8–9 + đáp án) + chọn phiên âm (儿化, dấu cách âm của SBT) + nộp ảnh SBT.
Chạy: python3 tools/soan_hsk1_bai6.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-1/'
M = 'media/6/'; MC = 'content/hsk-1/media/6/'; M5 = 'content/hsk-1/media/5/'

W = [('手机', 'shǒujī', 'điện thoại di động', 'shouji', '这是我的新手机。'), ('电话', 'diànhuà', 'điện thoại (máy cố định)', 'dianhua', '这是王老师的电话。'),
     ('号', 'hào', 'số', 'hao', '你的手机号是多少？'), ('明天', 'míngtiān', 'ngày mai', 'mingtian', '明天我休息。'),
     ('去', 'qù', 'đi', 'qu', '明天你去哪儿？'), ('哪儿', 'nǎr', 'đâu, chỗ nào, nơi nào', 'nar', '你去哪儿？'),
     ('想', 'xiǎng', 'muốn', 'xiang', '我想去超市。'), ('超市', 'chāoshì', 'siêu thị', 'chaoshi', '明天你去超市吗？'),
     ('买', 'mǎi', 'mua', 'mai', '你想买什么？'), ('东西', 'dōngxi', 'đồ, đồ đạc', 'dongxi', '我想去超市买东西。'),
     ('些', 'xiē', 'một ít, một vài', 'xie', '我想买些牛奶。'), ('牛奶', 'niúnǎi', 'sữa (bò)', 'niunai', '你去超市买牛奶吗？'),
     ('吃', 'chī', 'ăn', 'chi', '你想吃什么？'), ('晚饭', 'wǎnfàn', 'bữa tối', 'wanfan', '星期天我们去哪儿吃晚饭？'),
     ('那边', 'nàbiān', 'bên kia, chỗ đó', 'nabian', '那边的包子非常好吃。'), ('包子', 'bāozi', 'bánh bao (có nhân)', 'baozi', '我想吃包子。'),
     ('非常', 'fēicháng', 'rất, vô cùng, cực kỳ', 'feichang', '今天我非常忙。'), ('好吃', 'hǎochī', 'ngon', 'haochi', '妈妈做的饺子真好吃！'),
     ('米饭', 'mǐfàn', 'cơm (cơm trắng)', 'mifan', '我想吃米饭。'), ('怎么', 'zěnme', 'thế nào, bằng cách nào', 'zenme', '我们怎么去？'),
     ('坐', 'zuò', 'ngồi, đi (xe, tàu…)', 'zuo', '我们坐出租车去。'), ('出租车', 'chūzūchē', 'xe taxi', 'chuzuche', '她坐出租车去超市。'),
     ('西安饭店', "Xī'ān Fàndiàn", 'nhà hàng Tây An', 'xianfandian', '我还想去西安饭店。')]

d = {'lesson': '6', 'title': '你的手机号是多少？ · Số điện thoại di động của bạn là bao nhiêu?',
     'giangDuong': {'source': 'Bài 6 (dựng theo sách)', 'slides': 'slides-6.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Động từ năng nguyện “想”: S + 想 + V · S + 不想 + V', 'ex': [['我想去超市。', 'Tôi muốn đi siêu thị.'], ['我哥哥不想休息。', 'Anh trai tôi không muốn nghỉ.'],
                                                              ['你想不想去超市？', 'Bạn có muốn đi siêu thị không?']],
   'q': '“Tôi không muốn ăn bánh bao” nói 我想不吃包子 hay 我不想吃包子?', 'a': '我不想吃包子。 — 不 đứng trước 想.'},
  {'t': 'Câu liên động (1): S + 去 + nơi + V + O (mục đích) · S + 坐 + xe + 去 + nơi (phương thức)',
   'ex': [['我想去超市买东西。', 'Tôi muốn đi siêu thị mua đồ.'], ['我们去西安饭店吃晚饭。', 'Chúng ta đến nhà hàng Tây An ăn tối.'],
          ['我们坐出租车去西安饭店。', 'Chúng ta đi taxi đến nhà hàng Tây An.']],
   'q': 'Sắp xếp: 超市 / 去 / 买牛奶 / 我', 'a': '我去超市买牛奶。 — đi đâu trước, làm gì sau.'},
  {'t': 'Đại từ nghi vấn “怎么”: S + 怎么 + V？ (hỏi cách thức)', 'ex': [['我们怎么去？', 'Chúng ta đi bằng cách nào?'], ['她怎么去超市？', 'Cô ấy đi siêu thị bằng cách nào?'],
                                                                   ['饺子怎么做？', 'Sủi cảo làm thế nào?']],
   'q': 'Trả lời câu 你怎么去超市？ thế nào?', 'a': '我坐出租车去。 — nói cách đi (坐 + xe + 去).'}],
 'keys': ['Số điện thoại đọc từng chữ số; số 1 đọc yāo (幺).',
          '号: Bài 5 là “ngày”, Bài 6 là “số” (手机号, 电话号).',
          '儿化: thêm 儿 → phiên âm thêm “r” (哪儿 nǎr, 这儿 zhèr, 面条儿 miàntiáor).',
          "Dấu cách âm ( ' ): âm tiết bắt đầu bằng a, o, e nối sau âm tiết khác (西安 Xī'ān, 十二 shí'èr)."]}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'hoi', 'q': '今天几月几号？星期几？', 'p': 'Jīntiān jǐ yuè jǐ hào? Xīngqī jǐ?', 'a': '今天……月……号，星期……。', 'ap': 'Jīntiān …… yuè …… hào, xīngqī …….'},
    {'k': 'dich', 'q': 'Tôi biết nấu mì.', 'a': '我会做面条儿。', 'ap': 'Wǒ huì zuò miàntiáor.'},
    {'k': 'doc', 'q': '星期天我休息。', 'a': 'Xīngqītiān wǒ xiūxi.', 'ap': 'Chủ nhật tôi được nghỉ.'},
    {'k': 'chon', 'q': '我姐姐＿＿做饭。(không biết)', 'opts': ['会不', '不会', '没有'], 'a': 'B 不会 → 我姐姐不会做饭。'},
    {'k': 'xep', 'tiles': ['好看', '你的电脑', '真'], 'q': 'Xếp các thẻ thành câu.', 'a': '你的电脑真好看！', 'ap': 'Nǐ de diànnǎo zhēn hǎokàn!'},
    {'k': 'sua', 'q': '今天是星期五号。', 'a': '今天是星期五。', 'ap': 'Thứ trong tuần không thêm 号.'},
    {'k': 'hoidap', 'q': '今天星期三。', 'p': 'Jīntiān xīngqīsān.', 'a': '今天星期几？', 'ap': 'Jīntiān xīngqī jǐ?'},
    {'k': 'hinh', 'img': M5 + 'h-jiaozi.webp', 'q': 'Nhìn hình: đây là gì? Nói một câu với từ này.', 'a': '这是饺子。我会做饺子。', 'ap': 'Zhè shì jiǎozi. Wǒ huì zuò jiǎozi.'},
    {'k': 'datcau', 'q': '喜欢', 'p': 'xǐhuan', 'a': '我很喜欢做饭。', 'ap': 'Wǒ hěn xǐhuan zuò fàn.'},
 ]},
 'kantu': [
    {'img': MC + 'h-chaoshi.webp', 'opts': ['东西', '超市', '那边', '晚饭'], 'ans': 1, 'fb': '超市  chāoshì · siêu thị'},
    {'img': MC + 'h-niunai.webp', 'opts': ['米饭', '包子', '牛奶', '面条儿'], 'ans': 2, 'fb': '牛奶  niúnǎi · sữa'},
    {'img': MC + 'h-shouji.webp', 'opts': ['手机', '电话', '电脑', '东西'], 'ans': 0, 'fb': '手机  shǒujī · điện thoại di động'},
    {'img': MC + 'h-baozi.webp', 'opts': ['饺子', '米饭', '菜', '包子'], 'ans': 3, 'fb': '包子  bāozi · bánh bao'},
    {'img': MC + 'h-chuzuche.webp', 'opts': ['超市', '出租车', '电脑', '手机'], 'ans': 1, 'fb': '出租车  chūzūchē · xe taxi'},
    {'img': MC + 'h-mifan.webp', 'opts': ['米饭', '晚饭', '包子', '牛奶'], 'ans': 0, 'fb': '米饭  mǐfàn · cơm'},
    {'img': MC + 'h-dianhua.webp', 'opts': ['手机', '电脑', '电话', '号'], 'ans': 2, 'fb': '电话  diànhuà · điện thoại bàn'},
    {'img': MC + 'h-chi.webp', 'opts': ['买', '去', '坐', '吃'], 'ans': 3, 'fb': '吃  chī · ăn'},
    {'img': MC + 'h-wanfan.webp', 'opts': ['晚饭', '米饭', '东西', '菜'], 'ans': 0, 'fb': '晚饭  wǎnfàn · bữa tối'},
    {'m': 'ngày mai', 'opts': ['今天', '明天', '星期', '今年'], 'ans': 1, 'fb': '明天  míngtiān · ngày mai'},
    {'m': 'muốn', 'opts': ['会', '喜欢', '想', '去'], 'ans': 2, 'fb': '想  xiǎng · muốn'},
    {'m': 'ngon', 'opts': ['好看', '非常', '真', '好吃'], 'ans': 3, 'fb': '好吃  hǎochī · ngon'},
 ],
 'qieshuiguo': [
    {'prompt': '你的手机号是＿＿？', 'fruits': [{'t': '几', 'f': 'cam'}, {'t': '多少', 'f': 'tao'}, {'t': '什么', 'f': 'kiwi'}, {'t': '哪儿', 'f': 'chuoi'}], 'ans': 1, 'fb': '你的手机号是多少？'},
    {'prompt': '明天你去＿＿？(đâu)', 'fruits': [{'t': '哪儿', 'f': 'dao'}, {'t': '谁', 'f': 'duahau'}, {'t': '怎么', 'f': 'cam'}, {'t': '几', 'f': 'tao'}], 'ans': 0, 'fb': '明天你去哪儿？'},
    {'prompt': '我＿＿去超市买东西。(muốn)', 'fruits': [{'t': '有', 'f': 'kiwi'}, {'t': '是', 'f': 'chuoi'}, {'t': '想', 'f': 'dao'}, {'t': '很', 'f': 'duahau'}], 'ans': 2, 'fb': '我想去超市买东西。'},
    {'prompt': '我想买＿＿牛奶。(một ít)', 'fruits': [{'t': '个', 'f': 'tao'}, {'t': '口', 'f': 'cam'}, {'t': '岁', 'f': 'kiwi'}, {'t': '些', 'f': 'dao'}], 'ans': 3, 'fb': '我想买些牛奶。'},
    {'prompt': '我们＿＿去？(bằng cách nào)', 'fruits': [{'t': '怎么', 'f': 'duahau'}, {'t': '什么', 'f': 'chuoi'}, {'t': '哪儿', 'f': 'tao'}, {'t': '多少', 'f': 'cam'}], 'ans': 0, 'fb': '我们怎么去？'},
    {'prompt': '我们＿＿出租车去。', 'fruits': [{'t': '做', 'f': 'kiwi'}, {'t': '坐', 'f': 'dao'}, {'t': '去', 'f': 'cam'}, {'t': '吃', 'f': 'chuoi'}], 'ans': 1, 'fb': '我们坐出租车去。'},
    {'prompt': '那边的包子非常＿＿。', 'fruits': [{'t': '好看', 'f': 'tao'}, {'t': '喜欢', 'f': 'duahau'}, {'t': '好吃', 'f': 'cam'}, {'t': '想', 'f': 'kiwi'}], 'ans': 2, 'fb': '那边的包子非常好吃。'},
    {'prompt': '我＿＿吃包子。(không muốn)', 'fruits': [{'t': '没有', 'f': 'chuoi'}, {'t': '想不', 'f': 'dao'}, {'t': '不是', 'f': 'duahau'}, {'t': '不想', 'f': 'tao'}], 'ans': 3, 'fb': '我不想吃包子。'},
 ],
 'guoqiao': [
    {'tiles': ['你的', '手机号', '是', '多少'], 'p': 'Nǐ de shǒujīhào shì duōshao?', 'vi': 'Số điện thoại di động của bạn là bao nhiêu?'},
    {'tiles': ['明天', '你', '去', '哪儿'], 'p': 'Míngtiān nǐ qù nǎr?', 'vi': 'Ngày mai bạn đi đâu?'},
    {'tiles': ['我', '想去', '超市', '买东西'], 'p': 'Wǒ xiǎng qù chāoshì mǎi dōngxi.', 'vi': 'Tôi muốn đi siêu thị mua đồ.'},
    {'tiles': ['我们', '怎么', '去'], 'p': 'Wǒmen zěnme qù?', 'vi': 'Chúng ta đi bằng cách nào?'},
    {'tiles': ['她', '坐', '出租车', '去'], 'p': 'Tā zuò chūzūchē qù.', 'vi': 'Cô ấy đi taxi.'},
 ],
}
for g in d['loiDai']['qieshuiguo']: assert not kiem(g['fb'], 7), g
for g in d['loiDai']['guoqiao']: assert not kiem(''.join(g['tiles']), 7), g; assert len(g['tiles']) <= 4 and all(len(t) <= 3 for t in g['tiles']), g

# ---- BTVN: phiếu tự luận Bài 6 + phiên âm
MEAN = ['bánh bao', 'điện thoại di động', 'cơm', 'siêu thị', 'đồ, đồ vật', 'bữa tối', 'sữa bò', 'xe taxi']
NOI = [('超市', 'siêu thị', [0, 3, 4, 5]), ('牛奶', 'sữa bò', [6, 2, 0, 7]), ('出租车', 'xe taxi', [3, 1, 7, 4]), ('手机', 'điện thoại di động', [1, 5, 2, 6]),
       ('晚饭', 'bữa tối', [2, 4, 6, 5]), ('东西', 'đồ, đồ vật', [4, 0, 1, 3]), ('包子', 'bánh bao', [7, 6, 5, 0]), ('米饭', 'cơm', [5, 2, 3, 1])]
p1 = []
for k, (h, m, idx) in enumerate(NOI):
    opts = [MEAN[i] for i in idx]; assert m in opts
    p1.append({'id': f'q{k + 1}', 'type': 'mc', 'q': h, 'opts': opts, 'a': m, 'ex': f'{h}: {m}.'})
hw = {'parts': [
    {'t': 'Phần 1 · Chọn nghĩa đúng của từ', 'items': p1},
    {'t': 'Phần 2 · Nối hai câu thành một câu (câu liên động)', 'note': 'Mẫu: 我去超市。我买牛奶。→ 我去超市买牛奶。', 'items': [
        {'id': 'q9', 'type': 'text', 'q': '(1) 我想去西安饭店。我想吃包子。', 'acc': ['我想去西安饭店吃包子'], 'ex': '我想去西安饭店吃包子。— 想 đứng trước cụm động từ thứ nhất.'},
        {'id': 'q10', 'type': 'text', 'q': '(2) 妈妈去超市。妈妈买一些菜。', 'acc': ['妈妈去超市买一些菜', '妈妈去超市买些菜'], 'ex': '妈妈去超市买一些菜。'},
        {'id': 'q11', 'type': 'text', 'q': '(3) 杨同乐坐出租车。他去姐姐家。', 'acc': ['杨同乐坐出租车去姐姐家', '杨同乐坐出租车去他姐姐家'],
         'ex': '杨同乐坐出租车去姐姐家。— phương thức (坐出租车) đứng trước.'},
        {'id': 'q12', 'type': 'text', 'q': '(4) 白家月明天去超市。她想买一些东西。', 'acc': ['白家月明天去超市买一些东西', '白家月明天想去超市买一些东西', '明天白家月去超市买一些东西',
                                                                '明天白家月想去超市买一些东西', '白家月明天去超市买些东西', '白家月明天想去超市买些东西'],
         'ex': '白家月明天去超市买一些东西。（白家月明天想去超市买一些东西。cũng đúng）'}]},
    {'t': 'Phần 3 · Đọc đoạn văn rồi trả lời câu hỏi bằng câu hoàn chỉnh',
     'ex': '明天星期天，我和妹妹想去超市买东西。妹妹想买牛奶，我想买一些菜。晚上我们想去西安饭店吃晚饭，那边的饺子非常好吃。我们坐出租车去西安饭店。', 'items': [
        {'id': 'q13', 'type': 'text', 'q': '(1) “我”和妹妹明天去哪儿买东西？', 'acc': ['“我”和妹妹明天去超市买东西', '我和妹妹明天去超市买东西', '他们明天去超市买东西', '去超市', '去超市买东西', '超市'],
         'ex': '“我”和妹妹明天去超市买东西。'},
        {'id': 'q14', 'type': 'text', 'q': '(2) 妹妹想买什么？', 'acc': ['妹妹想买牛奶', '她想买牛奶', '牛奶', '想买牛奶'], 'ex': '妹妹想买牛奶。'},
        {'id': 'q15', 'type': 'text', 'q': '(3) 晚上“我”和妹妹想去哪儿吃晚饭？', 'acc': ['晚上“我”和妹妹想去西安饭店吃晚饭', '晚上我和妹妹想去西安饭店吃晚饭', '我和妹妹想去西安饭店吃晚饭',
                                                             '他们想去西安饭店吃晚饭', '去西安饭店', '西安饭店', '想去西安饭店吃晚饭'],
         'ex': '晚上“我”和妹妹想去西安饭店吃晚饭。'},
        {'id': 'q16', 'type': 'text', 'q': '(4) 西安饭店的什么非常好吃？', 'acc': ['西安饭店的饺子非常好吃', '那边的饺子非常好吃', '饺子非常好吃', '饺子'], 'ex': '西安饭店的饺子非常好吃。'},
        {'id': 'q17', 'type': 'text', 'q': '(5) “我”和妹妹怎么去西安饭店？', 'acc': ['“我”和妹妹坐出租车去西安饭店', '我和妹妹坐出租车去西安饭店', '他们坐出租车去西安饭店',
                                                             '坐出租车去', '坐出租车', '坐出租车去西安饭店'],
         'ex': '“我”和妹妹坐出租车去西安饭店。'}]},
    {'t': 'Phần 4 · Chọn phiên âm đúng (儿化, dấu cách âm)', 'items': [
        {'id': 'q18', 'type': 'mc', 'q': '哪儿', 'opts': ['nǎ ér', 'nǎr', 'nǎér', 'nàr'], 'a': 'nǎr', 'ex': '儿化: 哪 + 儿 → nǎr (thêm r).'},
        {'id': 'q19', 'type': 'mc', 'q': '西安', 'opts': ['Xīān', 'Xiān', "Xī'ān", "Xí'ān"], 'a': "Xī'ān", 'ex': "ā đứng đầu âm tiết sau → thêm dấu cách âm: Xī'ān."},
        {'id': 'q20', 'type': 'mc', 'q': '面条儿', 'opts': ['miàntiáo ér', 'miàntiáor', 'miàntiāor', 'miāntiáor'], 'a': 'miàntiáor', 'ex': '面条儿 miàntiáor.'},
        {'id': 'q21', 'type': 'mc', 'q': '出租车', 'opts': ['chūzūchē', 'chùzūchē', 'chūzǔchē', 'chūzūché'], 'a': 'chūzūchē', 'ex': '出 chū, 租 zū, 车 chē — đều thanh 1.'}]},
    {'t': 'Phần 5 · Nộp trên Google Classroom', 'items': [
        {'id': 'q22', 'type': 'photo', 'q': 'Quay video kể về ngày Chủ nhật của em dựa vào gợi ý: 明天是星期天。我想去……买……。我坐……去。我们去……吃晚饭，那边的……非常好吃。'},
        {'id': 'q23', 'type': 'photo', 'q': 'BT SBT bài 6 (trang 031–040): làm vào sách, chụp ảnh nộp.'}]}]}
for p in hw['parts'][1:3]:
    for it in p['items']: it['acc'] = sorted(set(it['acc'] + [a.replace('“', '').replace('”', '') for a in it['acc']]))
d['homework'] = hw

for v in d['vocab']: assert os.path.exists(C + v['a']), v['a']
for k in d['loiDai']['kantu']:
    if k.get('img'): assert os.path.exists(ROOT + k['img']), k['img']
json.dump(d, open(C + '6.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['6'] = {'title': d['title'], 'file': '6.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('6.json + index.json xong')
