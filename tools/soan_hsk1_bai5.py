#!/usr/bin/env python3
"""HSK 1 · Bài 5 (今天我休息): ghi content/hsk-1/5.json (từ vựng có âm sách, Cẩm Nang, Lôi Đài, BTVN) và thêm Bài 5 vào index.json.
Lôi Đài: 复习 = hộp quà ôn Bài 4 (9 hộp, mỗi hộp một dạng); 新课 = kantu / qieshuiguo / guoqiao (chỉ từ Bài 1–5).
BTVN (Thanh Đăng) = phiếu tự luận Bài 5 của cô (PHIẾU BT TỰ LUẬN HSK1 3.0, tr.7 + đáp án) + chọn phiên âm (biến điệu 不/一 của SBT) + nộp ảnh SBT.
Chạy: python3 tools/soan_hsk1_bai5.py"""
import json, os, itertools, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-1/'
M = 'media/5/'; MC = 'content/hsk-1/media/5/'; M4 = 'content/hsk-1/media/4/'

W = [('今天', 'jīntiān', 'hôm nay', 'jintian', '今天我很忙。'), ('号', 'hào', 'ngày, mùng', 'hao', '今天几号？'),
     ('月', 'yuè', 'tháng', 'yue', '今天几月几号？'), ('日', 'rì', 'ngày (văn viết)', 'ri', '今天九月八日。'),
     ('星期', 'xīngqī', 'thứ, tuần', 'xingqi', '今天星期几？'), ('星期日', 'xīngqīrì', 'Chủ nhật', 'xingqiri', '今天星期日。'),
     ('星期天', 'xīngqītiān', 'Chủ nhật', 'xingqitian', '星期天我不忙。'), ('休息', 'xiūxi', 'nghỉ, nghỉ ngơi', 'xiuxi', '今天我休息。'),
     ('会', 'huì', 'biết, có thể', 'hui', '我会做饭。'), ('做饭', 'zuò fàn', 'nấu ăn, nấu cơm', 'zuofan', '星期天妈妈做饭。'),
     ('做', 'zuò', 'làm, nấu', 'zuo', '你会做什么？'), ('面条儿', 'miàntiáor', 'mì, mì sợi', 'miantiaor', '我会做面条儿。'),
     ('饺子', 'jiǎozi', 'sủi cảo', 'jiaozi', '你会做饺子吗？'), ('一些', 'yìxiē', 'một số, một vài', 'yixie', '我会做一些菜。'),
     ('菜', 'cài', 'món ăn, rau', 'cai', '妈妈会做中国菜。'), ('下班', 'xiàbān', 'tan làm, tan ca', 'xiaban', '同乐，下班吗？'),
     ('新', 'xīn', 'mới', 'xin', '这是我的新电脑。'), ('电脑', 'diànnǎo', 'máy tính, máy vi tính', 'diannao', '这是谁的电脑？'),
     ('真', 'zhēn', 'thật, thực sự', 'zhen', '今天我真忙。'), ('好看', 'hǎokàn', 'đẹp', 'haokan', '你的电脑真好看！'),
     ('喜欢', 'xǐhuan', 'thích', 'xihuan', '我很喜欢做饭。'), ('它', 'tā', 'nó (đồ vật, con vật)', 'ta', '我也很喜欢它。')]

d = {'lesson': '5', 'title': '今天我休息 · Hôm nay anh được nghỉ',
     'giangDuong': {'source': 'Bài 5 (dựng theo sách)', 'slides': 'slides-5.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Cách nói ngày tháng: 年 → 月 → 日/号 → 星期', 'ex': [['今天九月八号。', 'Hôm nay ngày 8 tháng 9.'], ['今天十月一号，星期三。', 'Hôm nay thứ Tư, ngày 1 tháng 10.'],
                                                   ['2025年5月22号', 'ngày 22 tháng 5 năm 2025 (năm đọc từng chữ số)']],
   'q': '“Thứ Bảy, ngày 16 tháng 5” nói thế nào?', 'a': '五月十六号，星期六。 — từ lớn đến nhỏ: tháng → ngày → thứ.'},
  {'t': 'Câu vị ngữ danh từ: S + N (thời gian, ngày tháng, tuổi)', 'ex': [['今天星期日。', 'Hôm nay Chủ nhật.'], ['我妹妹十二岁。', 'Em gái tôi 12 tuổi.'],
                                                                ['今天不是星期日。', 'Hôm nay không phải Chủ nhật.']],
   'q': 'Phủ định “Hôm nay không phải thứ Hai” nói thế nào?', 'a': '今天不是星期一。 — phủ định phải dùng 不是.'},
  {'t': 'Động từ năng nguyện “会”: S + 会 + V · S + 不会 + V', 'ex': [['我会做饭。', 'Tôi biết nấu ăn.'], ['姐姐不会做饭。', 'Chị gái không biết nấu ăn.'],
                                                          ['你会不会做饭？', 'Bạn có biết nấu ăn không?']],
   'q': '“Tôi không biết làm sủi cảo” nói 我会不做饺子 hay 我不会做饺子?', 'a': '我不会做饺子。 — 不 đứng trước 会.'}],
 'keys': ['Ngày tháng nói từ lớn đến nhỏ: 年 → 月 → 日/号 → 星期 (ngược tiếng Việt).',
          '号 dùng khi nói, 日 dùng khi viết; Chủ nhật: 星期日 = 星期天.',
          'Biến điệu 不: trước thanh 4 đọc bú (不是 bú shì, 不会 bú huì).',
          'Biến điệu 一: trước thanh 1, 2, 3 đọc yì (一些 yìxiē); trước thanh 4 đọc yí (一个 yí gè).']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'hoi', 'q': '你家有几口人？', 'p': 'Nǐ jiā yǒu jǐ kǒu rén?', 'a': '我家有……口人。', 'ap': 'Wǒ jiā yǒu …… kǒu rén.'},
    {'k': 'dich', 'q': 'Tôi có hai anh trai.', 'a': '我有两个哥哥。', 'ap': 'Wǒ yǒu liǎng gè gēge.'},
    {'k': 'doc', 'q': '您女儿多大？', 'a': "Nín nǚ'ér duō dà?", 'ap': 'Con gái chị bao nhiêu tuổi?'},
    {'k': 'chon', 'q': '我有一个妹妹，你___？', 'opts': ['吗', '呢', '几'], 'a': 'B 呢 → 我有一个妹妹，你呢？'},
    {'k': 'xep', 'tiles': ['四口人', '我家', '有'], 'q': 'Xếp các thẻ thành câu.', 'a': '我家有四口人。', 'ap': 'Wǒ jiā yǒu sì kǒu rén.'},
    {'k': 'sua', 'q': '我不有姐姐。', 'a': '我没有姐姐。', 'ap': 'Phủ định của 有 là 没有, không dùng 不有.'},
    {'k': 'hoidap', 'q': '他今年五岁。', 'p': 'Tā jīnnián wǔ suì.', 'a': '他今年几岁？', 'ap': 'Tā jīnnián jǐ suì? (trẻ dưới 10 tuổi hỏi 几岁)'},
    {'k': 'hinh', 'img': M4 + '101eb7f71c.webp', 'q': 'Nhìn hình: đây là ai? Nói một câu về người này.', 'a': '这是我爸爸。', 'ap': 'Zhè shì wǒ bàba.'},
    {'k': 'datcau', 'q': '两 + lượng từ', 'p': 'liǎng', 'a': '我有两个孩子。', 'ap': 'Wǒ yǒu liǎng gè háizi.'},
 ]},
 'kantu': [
    {'img': MC + 'h-xiuxi.webp', 'opts': ['下班', '休息', '做饭', '喜欢'], 'ans': 1, 'fb': '休息  xiūxi · nghỉ ngơi'},
    {'img': MC + 'h-jiaozi.webp', 'opts': ['面条儿', '菜', '饺子', '电脑'], 'ans': 2, 'fb': '饺子  jiǎozi · sủi cảo'},
    {'img': MC + 'h-miantiaor.webp', 'opts': ['面条儿', '饺子', '一些', '菜'], 'ans': 0, 'fb': '面条儿  miàntiáor · mì'},
    {'img': MC + 'h-diannao.webp', 'opts': ['好看', '新', '它', '电脑'], 'ans': 3, 'fb': '电脑  diànnǎo · máy tính'},
    {'img': MC + 'h-zuofan.webp', 'opts': ['做饭', '休息', '下班', '喜欢'], 'ans': 0, 'fb': '做饭  zuò fàn · nấu ăn'},
    {'img': MC + 'h-xiaban.webp', 'opts': ['休息', '做饭', '下班', '星期'], 'ans': 2, 'fb': '下班  xiàbān · tan làm'},
    {'img': MC + 'h-xihuan.webp', 'opts': ['喜欢', '好看', '真', '会'], 'ans': 0, 'fb': '喜欢  xǐhuan · thích'},
    {'img': MC + 'h-cai.webp', 'opts': ['饺子', '一些', '面条儿', '菜'], 'ans': 3, 'fb': '菜  cài · món ăn'},
    {'img': MC + 'h-xingqiri.webp', 'opts': ['星期一', '星期日', '今天', '号'], 'ans': 1, 'fb': '星期日  xīngqīrì · Chủ nhật'},
    {'m': 'hôm nay', 'opts': ['今年', '今天', '星期', '月'], 'ans': 1, 'fb': '今天  jīntiān · hôm nay'},
    {'m': 'mới', 'opts': ['真', '它', '新', '会'], 'ans': 2, 'fb': '新  xīn · mới'},
    {'m': 'nó (đồ vật, con vật)', 'opts': ['他', '她', '你', '它'], 'ans': 3, 'fb': '它  tā · nó'},
 ],
 'qieshuiguo': [
    {'prompt': '今天几月几＿＿？', 'fruits': [{'t': '号', 'f': 'cam'}, {'t': '岁', 'f': 'tao'}, {'t': '口', 'f': 'kiwi'}, {'t': '个', 'f': 'chuoi'}], 'ans': 0, 'fb': '今天几月几号？'},
    {'prompt': '今天＿＿几？(thứ mấy)', 'fruits': [{'t': '月', 'f': 'dao'}, {'t': '星期', 'f': 'duahau'}, {'t': '号', 'f': 'cam'}, {'t': '今天', 'f': 'tao'}], 'ans': 1, 'fb': '今天星期几？'},
    {'prompt': '我＿＿做饭。(Tôi biết nấu ăn.)', 'fruits': [{'t': '有', 'f': 'kiwi'}, {'t': '是', 'f': 'chuoi'}, {'t': '会', 'f': 'dao'}, {'t': '很', 'f': 'duahau'}], 'ans': 2, 'fb': '我会做饭。'},
    {'prompt': '姐姐＿＿做饭。(không biết)', 'fruits': [{'t': '会不', 'f': 'tao'}, {'t': '没有', 'f': 'cam'}, {'t': '不是', 'f': 'kiwi'}, {'t': '不会', 'f': 'dao'}], 'ans': 3, 'fb': '姐姐不会做饭。'},
    {'prompt': '你的电脑＿＿好看！(thật)', 'fruits': [{'t': '真', 'f': 'duahau'}, {'t': '新', 'f': 'chuoi'}, {'t': '也', 'f': 'tao'}, {'t': '会', 'f': 'cam'}], 'ans': 0, 'fb': '你的电脑真好看！'},
    {'prompt': '这是我的电脑，我很喜欢＿＿。', 'fruits': [{'t': '他', 'f': 'kiwi'}, {'t': '它', 'f': 'dao'}, {'t': '她', 'f': 'cam'}, {'t': '你', 'f': 'chuoi'}], 'ans': 1, 'fb': '我很喜欢它。'},
    {'prompt': '我会做＿＿菜。(một vài)', 'fruits': [{'t': '一个', 'f': 'tao'}, {'t': '很', 'f': 'duahau'}, {'t': '一些', 'f': 'cam'}, {'t': '几', 'f': 'kiwi'}], 'ans': 2, 'fb': '我会做一些菜。'},
    {'prompt': '今天＿＿星期日。(không phải)', 'fruits': [{'t': '没有', 'f': 'chuoi'}, {'t': '不会', 'f': 'dao'}, {'t': '不', 'f': 'duahau'}, {'t': '不是', 'f': 'tao'}], 'ans': 3, 'fb': '今天不是星期日。'},
 ],
 'guoqiao': [
    {'tiles': ['今天', '九月', '八号'], 'p': 'Jīntiān jiǔ yuè bā hào.', 'vi': 'Hôm nay ngày 8 tháng 9.'},
    {'tiles': ['今天', '我', '休息'], 'p': 'Jīntiān wǒ xiūxi.', 'vi': 'Hôm nay tôi được nghỉ.'},
    {'tiles': ['你', '会', '做饭', '吗'], 'p': 'Nǐ huì zuò fàn ma?', 'vi': 'Bạn có biết nấu ăn không?'},
    {'tiles': ['这是', '你的', '新电脑', '吗'], 'p': 'Zhè shì nǐ de xīn diànnǎo ma?', 'vi': 'Đây là máy tính mới của bạn à?'},
    {'tiles': ['我', '也', '很喜欢', '它'], 'p': 'Wǒ yě hěn xǐhuan tā.', 'vi': 'Tôi cũng rất thích nó.'},
 ],
}
for g in d['loiDai']['qieshuiguo']: assert not kiem(g['fb'], 6), g
for g in d['loiDai']['guoqiao']: assert not kiem(''.join(g['tiles']), 6), g


# ---- BTVN: phiếu tự luận Bài 5 + phiên âm
def lich(thang, ngay, thu, nam):
    """mọi cách viết đúng: có/không 是, 号/日, thứ 星期日/星期天, có/không năm"""
    out = set()
    for shi, hao, xq, yr in itertools.product(('', '是'), ('号', '日'), thu, ['', nam + '年', nam.replace('〇', '零') + '年']):
        out.add(f'今天{shi}{yr}{thang}月{ngay}{hao}{xq}')
    return sorted(out)


hw = {'parts': [
    {'t': 'Phần 1 · Chọn phiên âm đúng (chú ý biến điệu 不, 一)', 'items': [
        {'id': 'q1', 'type': 'mc', 'q': '不会', 'opts': ['bù huì', 'bú huì', 'bǔ huì', 'bū huì'], 'a': 'bú huì', 'ex': '不 + thanh 4 → bú: 不会 bú huì.'},
        {'id': 'q2', 'type': 'mc', 'q': '一些', 'opts': ['yī xiē', 'yí xiē', 'yì xiē', 'yǐ xiē'], 'a': 'yì xiē', 'ex': '一 + thanh 1 → yì: 一些 yìxiē.'},
        {'id': 'q3', 'type': 'mc', 'q': '一个', 'opts': ['yí gè', 'yì gè', 'yī gè', 'yǐ gè'], 'a': 'yí gè', 'ex': '一 + thanh 4 → yí: 一个 yí gè.'},
        {'id': 'q4', 'type': 'mc', 'q': '星期日', 'opts': ['xīngqīrì', 'xīngqìrì', 'xìngqīrì', 'xīngqírì'], 'a': 'xīngqīrì', 'ex': '星 xīng, 期 qī (thanh 1), 日 rì (thanh 4).'}]},
    {'t': 'Phần 2 · Nhìn tờ lịch, trả lời “今天几月几号？星期几？” bằng chữ Hán', 'note': 'Viết đủ tháng, ngày và thứ; có thể thêm năm.', 'items': [
        {'id': 'q5', 'type': 'text', 'q': '(1) 今天：', 'img': M + 'bt/lich-1.webp', 'acc': lich('十', '一', ['星期三', '，星期三'], '二〇二五'),
         'ex': '今天十月一号，星期三。（日 thay 号, có 是, thêm 二〇二五年 đều đúng）'},
        {'id': 'q6', 'type': 'text', 'q': '(2) 今天：', 'img': M + 'bt/lich-2.webp', 'acc': lich('一', '一', ['星期四', '，星期四'], '二〇二六'),
         'ex': '今天一月一号，星期四。'},
        {'id': 'q7', 'type': 'text', 'q': '(3) 今天：', 'img': M + 'bt/lich-3.webp', 'acc': lich('九', '十四', ['星期日', '，星期日', '星期天', '，星期天'], '二〇二五'),
         'ex': '今天九月十四号，星期日（星期天）。'}]},
    {'t': 'Phần 3 · Mỗi câu có một lỗi sai, viết lại câu đúng', 'items': [
        {'id': 'q8', 'type': 'text', 'q': '我会不做饭。', 'acc': ['我不会做饭'], 'ex': '我不会做饭。— 不 đứng trước 会.'},
        {'id': 'q9', 'type': 'text', 'q': '今天是星期五号。', 'acc': ['今天是星期五', '今天星期五'], 'ex': '今天是星期五。— Thứ trong tuần không thêm 号.'},
        {'id': 'q10', 'type': 'text', 'q': '今天是星期天，二〇二五年十月五号。', 'acc': ['今天是二〇二五年十月五号星期天', '今天是二〇二五年十月五号星期日',
                                                                  '今天是二零二五年十月五号星期天', '今天是2025年10月5号星期天', '今天是二〇二五年十月五日星期天'],
         'ex': '今天是二〇二五年十月五号，星期天。— Thứ tự: năm → tháng → ngày → thứ.'},
        {'id': 'q11', 'type': 'text', 'q': '我喜欢很它。', 'acc': ['我很喜欢它'], 'ex': '我很喜欢它。— 很 đứng trước động từ 喜欢.'}]},
    {'t': 'Phần 4 · Viết đoạn văn (khoảng 40 chữ) về ngày nghỉ của em', 'items': [
        {'id': 'q12', 'type': 'essay', 'q': 'Gợi ý: 今天、星期、休息、会、做饭、喜欢、也',
         'ex': 'Tham khảo: 今天星期六，我休息。我会做饭，我会做面条儿，也会做饺子。我很喜欢做饭。我妈妈也会做饭，她会做一些菜。'}]},
    {'t': 'Phần 5 · Nộp trên Google Classroom', 'items': [
        {'id': 'q13', 'type': 'photo', 'q': 'Quay video kể về ngày Chủ nhật của em dựa vào gợi ý: 今天是……月……号，星期……。今天我休息。我会做……，也会做……。我很喜欢……。'},
        {'id': 'q14', 'type': 'photo', 'q': 'BT SBT bài 5 (trang 022–030): làm vào sách, chụp ảnh nộp.'}]}]}
for it in hw['parts'][1]['items']: it['acc'] += [a.replace('，', '') for a in it['acc']]
d['homework'] = hw

for v in d['vocab']: assert os.path.exists(C + v['a']), v['a']
for p in hw['parts']:
    for it in p['items']:
        if it.get('img'): assert os.path.exists(C + it['img']), it['img']
json.dump(d, open(C + '5.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['5'] = {'title': d['title'], 'file': '5.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('5.json + index.json xong')
