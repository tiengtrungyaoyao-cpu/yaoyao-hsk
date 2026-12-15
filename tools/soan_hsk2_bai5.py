#!/usr/bin/env python3
"""HSK 2 · Bài 5 (第一次去中国朋友家): ghi content/hsk-2/5.json (vocab có âm sách, Cẩm Nang, Lôi Đài) và thêm Bài 5 vào index.json.
Lôi Đài: 复习 = hộp quà ôn Bài 4 (chỉ từ HSK 1 + Bài 1–4); 新课 = kantu/qieshuiguo/guoqiao (theo trò chơi trong PPT của cô, slide 93–104).
Chạy: python3 tools/soan_hsk2_bai5.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
M = 'media/5/'; MC = 'content/hsk-2/media/5/'

W = [('快', 'kuài', 'mau, nhanh', 'kuai', '你快点儿吧。'),
     ('下来', 'xiàlai', 'xuống, xuống dưới (đây)', 'xialai', '家月，快下来吧！'),
     ('上来', 'shànglai', 'lên, lên trên (đây)', 'shanglai', '还有时间，你上来吧。'),
     ('上去', 'shàngqu', 'lên, lên trên (đó)', 'shangqu', '我不上去了。'),
     ('下面', 'xiàmiàn', 'dưới, phía dưới', 'xiamian', '桌子下面有一只猫。'),
     ('面', 'miàn', 'phía, mặt (hậu tố)', 'mian', '书包在桌子下面。'),
     ('等', 'děng', 'đợi, chờ', 'deng', '我就在下面等你。'),
     ('一会儿', 'yíhuìr', 'một lát', 'yihuir', '你等一会儿吧。'),
     ('下去', 'xiàqu', 'xuống, xuống (đó)', 'xiaqu', '那我一会儿就下去。'),
     ('进来', 'jìnlai', 'vào, đi vào (đây)', 'jinlai', '外边很冷，你进来吧。'),
     ('爷爷', 'yéye', 'ông nội', 'yeye', '这是孩子们的爷爷。'),
     ('奶奶', 'nǎinai', 'bà nội', 'nainai', '奶奶喜欢红色的衣服。'),
     ('礼物', 'lǐwù', 'quà, quà tặng', 'liwu', '这是送你们的礼物。'),
     ('准备', 'zhǔnbèi', 'chuẩn bị', 'zhunbei', '这是给孩子们准备的礼物。'),
     ('奶茶', 'nǎichá', 'trà sữa', 'naicha', '奶茶也很好喝。'),
     ('跟', 'gēn', 'với, và', 'gen', '我跟妈妈一起去商场。'),
     ('走', 'zǒu', 'đi bộ, đi', 'zou', '我们是走回酒店的。'),
     ('酒店', 'jiǔdiàn', 'khách sạn', 'jiudian', '我们打车去酒店吧。')]

d = {'lesson': '5', 'title': '第一次去中国朋友家 · Lần đầu đến nhà bạn người Trung Quốc',
     'giangDuong': {'source': 'Bài 5 - 第一次去中国朋友家.pptx', 'slides': 'slides-5.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Bổ ngữ xu hướng đơn: V + 来 / 去', 'ex': [['还有时间，你上来吧。', 'Vẫn còn thời gian, bạn lên đây đi.'], ['我不上去了，就在下面等你。', 'Mình không lên nữa, đợi bạn ở dưới.']],
   'q': 'Người nói ở dưới nhà, gọi bạn ở trên xuống: dùng 下来 hay 下去?', 'a': '下来 (động tác hướng về phía người nói) → 你快下来吧！'},
  {'t': 'Bổ ngữ xu hướng + tân ngữ', 'ex': [['上课了，你们快进教室来吧。', 'Vào học rồi, các em mau vào lớp đi.'], ['你们太客气了，还拿这么多礼物来！', 'Các cháu khách sáo quá, còn mang nhiều quà thế!']],
   'q': '“进来教室” hay “进教室来”?', 'a': '进教室来 (tân ngữ chỉ nơi chốn đặt trước 来/去)'},
  {'t': 'Cấu trúc “都……了”: đã… rồi', 'ex': [['都12点了，我们吃饭吧。', 'Đã 12 giờ rồi, chúng ta ăn cơm thôi.'], ['我都去过北京了，不想再去了。', 'Tôi đi Bắc Kinh rồi, không muốn đi nữa.']],
   'q': '“Đã 8 giờ rồi, dậy thôi!” nói thế nào?', 'a': '都八点了，起床吧！'}],
 'keys': ['上来 · 下去 · 进来', '进教室来 · 拿礼物来', '都……了', '爷爷 · 奶奶 · 礼物']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'hoi', 'q': '你去过中国吗？', 'p': 'Nǐ qùguo Zhōngguó ma?', 'a': '我去过中国。/ 我没去过中国。', 'ap': 'Wǒ qùguo Zhōngguó. / Wǒ méi qùguo Zhōngguó.'},
    {'k': 'dich', 'q': 'Tôi muốn mua một cái quần.', 'a': '我想买一条裤子。', 'ap': 'Wǒ xiǎng mǎi yì tiáo kùzi.'},
    {'k': 'doc', 'q': '就是因为没穿过，所以要试试啊！', 'a': 'Jiù shì yīnwèi méi chuānguo, suǒyǐ yào shìshi a!', 'ap': 'Chính vì chưa từng mặc nên mới phải thử chứ!'},
    {'k': 'chon', 'q': '我觉得绿色的___好看。', 'opts': ['更', '过', '条'], 'a': 'A 更 → 我觉得绿色的更好看。'},
    {'k': 'xep', 'tiles': ['红色的', '我', '没穿过'], 'q': 'Xếp các thẻ thành câu.', 'a': '我没穿过红色的。', 'ap': 'Wǒ méi chuānguo hóngsè de.'},
    {'k': 'sua', 'q': '我不去过北京。', 'a': '我没去过北京。', 'ap': 'Phủ định của V + 过 dùng 没, không dùng 不.'},
    {'k': 'hoidap', 'q': '因为我喜欢白色啊！', 'p': 'Yīnwèi wǒ xǐhuan báisè a!', 'a': '你为什么买白色的？', 'ap': 'Nǐ wèi shénme mǎi báisè de?'},
    {'k': 'hinh', 'img': 'content/hsk-2/media/4/h-shubao.webp', 'q': 'Nhìn hình: đây là gì? màu gì?', 'a': '这是一个绿色的书包。', 'ap': 'Zhè shì yí ge lǜsè de shūbāo.'},
    {'k': 'datcau', 'q': '因为……所以……', 'p': 'yīnwèi……suǒyǐ……', 'a': '因为下雨，所以我们没出去。', 'ap': 'Yīnwèi xià yǔ, suǒyǐ wǒmen méi chūqu.'},
 ]},
 'kantu': [
    {'img': MC + 'h-naicha.webp', 'opts': ['牛奶', '奶茶', '绿茶', '红茶'], 'ans': 1, 'fb': '奶茶  nǎichá · trà sữa'},
    {'img': MC + 'h-jiudian.webp', 'opts': ['商场', '学校', '酒店', '饭店'], 'ans': 2, 'fb': '酒店  jiǔdiàn · khách sạn'},
    {'img': MC + 'h-liwu.webp', 'opts': ['礼物', '书包', '衣服', '奶茶'], 'ans': 0, 'fb': '礼物  lǐwù · quà'},
    {'img': MC + 'h-deng.webp', 'opts': ['走', '跟', '快', '等'], 'ans': 3, 'fb': '等  děng · đợi'},
    {'img': MC + 'h-yeye.webp', 'opts': ['奶奶', '爷爷', '爸爸', '老师'], 'ans': 1, 'fb': '爷爷  yéye · ông nội'},
    {'img': MC + 'h-zou.webp', 'opts': ['走', '等', '跟', '下去'], 'ans': 0, 'fb': '走  zǒu · đi bộ'},
    {'m': 'chuẩn bị', 'opts': ['礼物', '准备', '一会儿', '酒店'], 'ans': 1, 'fb': '准备  zhǔnbèi · chuẩn bị'},
    {'m': 'một lát', 'opts': ['一下', '一点儿', '一会儿', '一起'], 'ans': 2, 'fb': '一会儿  yíhuìr · một lát'},
    {'m': 'dưới, phía dưới', 'opts': ['前边', '里边', '后边', '下面'], 'ans': 3, 'fb': '下面  xiàmiàn · phía dưới'},
 ],
 'qieshuiguo': [
    {'prompt': '我不上去了，就在＿＿等你。', 'fruits': [{'t': '后边', 'f': 'cam'}, {'t': '下面', 'f': 'tao'}, {'t': '里边', 'f': 'kiwi'}, {'t': '前边', 'f': 'chuoi'}], 'ans': 1, 'fb': '我不上去了，就在下面等你。'},
    {'prompt': '＿＿12点了，我们吃饭吧。', 'fruits': [{'t': '也', 'f': 'dao'}, {'t': '还', 'f': 'duahau'}, {'t': '都', 'f': 'cam'}, {'t': '就', 'f': 'tao'}], 'ans': 2, 'fb': '都12点了，我们吃饭吧。'},
    {'prompt': '你们太客气了，还拿这么多礼物＿＿！', 'fruits': [{'t': '来', 'f': 'kiwi'}, {'t': '去', 'f': 'chuoi'}, {'t': '上', 'f': 'dao'}, {'t': '下', 'f': 'duahau'}], 'ans': 0, 'fb': '你们太客气了，还拿这么多礼物来！'},
    {'prompt': '我在下面等你，快＿＿吧！', 'fruits': [{'t': '上去', 'f': 'tao'}, {'t': '进去', 'f': 'cam'}, {'t': '下去', 'f': 'kiwi'}, {'t': '下来', 'f': 'dao'}], 'ans': 3, 'fb': '我在下面等你，快下来吧！'},
    {'prompt': '爸爸买＿＿了很多水果。', 'fruits': [{'t': '进', 'f': 'duahau'}, {'t': '回', 'f': 'chuoi'}, {'t': '去', 'f': 'tao'}, {'t': '来', 'f': 'cam'}], 'ans': 1, 'fb': '爸爸今天买回了很多水果。'},
    {'prompt': '吃完饭你们可以＿＿我去看看。', 'fruits': [{'t': '和', 'f': 'kiwi'}, {'t': '给', 'f': 'dao'}, {'t': '跟', 'f': 'duahau'}, {'t': '让', 'f': 'chuoi'}], 'ans': 2, 'fb': '吃完饭你们可以跟我去看看。'},
    {'prompt': '这是给孩子们＿＿的礼物。', 'fruits': [{'t': '准备', 'f': 'cam'}, {'t': '奶茶', 'f': 'tao'}, {'t': '一会儿', 'f': 'kiwi'}, {'t': '酒店', 'f': 'dao'}], 'ans': 0, 'fb': '这是给孩子们准备的礼物。'},
    {'prompt': '我们吃完饭是＿＿回酒店的。', 'fruits': [{'t': '等', 'f': 'chuoi'}, {'t': '跟', 'f': 'duahau'}, {'t': '快', 'f': 'cam'}, {'t': '走', 'f': 'tao'}], 'ans': 3, 'fb': '我们吃完饭是走回酒店的。'},
 ],
 'guoqiao': [
    {'tiles': ['家月', '快', '下来吧'], 'p': 'Jiāyuè, kuài xiàlai ba!', 'vi': 'Gia Nguyệt, mau xuống đi!'},
    {'tiles': ['我', '就在下面', '等你'], 'p': 'Wǒ jiù zài xiàmiàn děng nǐ.', 'vi': 'Mình đợi bạn ở ngay dưới này.'},
    {'tiles': ['都', '十二点', '了'], 'p': "Dōu shí'èr diǎn le.", 'vi': 'Đã 12 giờ rồi.'},
    {'tiles': ['你们', '快', '进来'], 'p': 'Nǐmen kuài jìnlai!', 'vi': 'Các em mau vào đi!'},
    {'tiles': ['我', '一会儿', '就下去'], 'p': 'Wǒ yíhuìr jiù xiàqu.', 'vi': 'Một lát nữa mình xuống.'},
 ],
}
if os.path.exists(C + '5.json'):
    old = json.load(open(C + '5.json', encoding='utf-8'))
    if 'homework' in old: d['homework'] = old['homework']  # BTVN do btvn_hsk2_bai5.py ghi
json.dump(d, open(C + '5.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['5'] = {'title': d['title'], 'file': '5.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('5.json + index.json xong')
