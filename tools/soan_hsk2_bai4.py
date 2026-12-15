#!/usr/bin/env python3
"""HSK 2 · Bài 4 (你穿红色的很好看): ghi content/hsk-2/4.json (vocab có âm sách, Cẩm Nang, Lôi Đài) và thêm Bài 1 vào index.json.
Lôi Đài: 复习 = hộp quà ôn Bài 3 (chỉ từ HSK 1 + Bài 1–3); 新课 = dữ liệu kantu/qieshuiguo/guoqiao
(theo 12 câu trò chơi trong PPT của cô, slide 93–104). Chạy: python3 tools/soan_hsk2_bai4.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
M = 'media/4/'; MC = 'content/hsk-2/media/4/'

W = [('过', 'guo', 'đã từng (trợ từ)', 'guo', '我去过中国。'),
     ('商场', 'shāngchǎng', 'trung tâm thương mại', 'shangchang', '这家商场是新开的。'),
     ('进去', 'jìnqu', 'đi vào', 'jinqu', '我们进去看看吧。'),
     ('条', 'tiáo', 'cái, chiếc (lượng từ: quần, đường…)', 'tiao', '我想买条裤子。'),
     ('裤子', 'kùzi', 'quần', 'kuzi', '这条裤子很好看。'),
     ('白色', 'báisè', 'màu trắng', 'baise', '我喜欢白色。'),
     ('因为', 'yīnwèi', 'bởi vì, vì', 'yinwei', '因为下雨，我们没出去。'),
     ('试', 'shì', 'thử', 'shi', '你试试这条裤子吧。'),
     ('红色', 'hóngsè', 'màu đỏ', 'hongse', '红色的好看吗？'),
     ('所以', 'suǒyǐ', 'cho nên, nên', 'suoyi', '今天很冷，所以我没出去。'),
     ('书包', 'shūbāo', 'cặp sách', 'shubao', '妈妈，我想买个新书包。'),
     ('过去', 'guòqu', 'sang, đi sang (bên kia)', 'guoqu', '那边卖书包，我们过去看看吧。'),
     ('绿色', 'lǜsè', 'màu xanh lá cây', 'lvse', '她有一个绿色的书包。'),
     ('黑色', 'hēisè', 'màu đen', 'heise', '我不喜欢黑色。'),
     ('更', 'gèng', 'càng, hơn', 'geng', '我也觉得绿色的更好看。'),
     ('颜色', 'yánsè', 'màu sắc', 'yanse', '你喜欢什么颜色？'),
     ('穿', 'chuān', 'mặc, mang (từ mở rộng)', 'chuan', '你穿红色的很好看。')]

d = {'lesson': '4', 'title': '你穿红色的很好看 · Con mặc màu đỏ rất đẹp',
     'giangDuong': {'source': 'Bài 4 HSK2 - 你穿红色的很好看.pptx', 'slides': 'slides-4.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Trợ từ động thái “过”: S + V + 过 + O (đã từng)', 'ex': [['她去过中国。', 'Cô ấy đã từng đến Trung Quốc.'], ['我没吃过饺子。', 'Tôi chưa từng ăn sủi cảo.']],
   'q': 'Phủ định của “我去过北京” nói thế nào?', 'a': '我没去过北京。 (没 + V + 过, không dùng 不)'},
  {'t': '因为……，所以……: nguyên nhân – kết quả', 'ex': [['因为下雨，所以我们没去。', 'Vì trời mưa nên chúng tôi không đi.'], ['因为我喜欢白色啊！', 'Vì con thích màu trắng mà!']],
   'q': 'Trả lời câu hỏi 为什么 bằng từ nào?', 'a': '因为…… (Vì…)'},
  {'t': 'Cụm chữ “的”: thay cho danh từ đã biết', 'ex': [['红色的、绿色的，你想买哪个？', 'Màu đỏ, màu xanh, bạn muốn mua cái nào?'], ['这个面包是爸爸买的，妈妈买的在那儿。', 'Bánh này bố mua, cái mẹ mua ở kia.']],
   'q': '“Cái này là của tôi” nói thế nào?', 'a': '这个是我的。'}],
 'keys': ['去过 · 没吃过', '因为……，所以……', '红色的 · 妈妈做的', '颜色']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'hoi', 'q': '你每天几点起床？', 'p': 'Nǐ měi tiān jǐ diǎn qǐchuáng?', 'a': '我每天早上七点起床。', 'ap': 'Wǒ měi tiān zǎoshang qī diǎn qǐchuáng.'},
    {'k': 'dich', 'q': 'Tôi ăn cơm xong rồi.', 'a': '我吃完饭了。', 'ap': 'Wǒ chīwán fàn le.'},
    {'k': 'doc', 'q': '我看了看网上的介绍，这个时候去西安很不错！', 'a': "Wǒ kànle kàn wǎngshang de jièshào, zhège shíhou qù Xī'ān hěn búcuò!", 'ap': 'Em xem qua giới thiệu trên mạng, giờ này đi Tây An rất tuyệt!'},
    {'k': 'chon', 'q': '你再想___想吧。', 'opts': ['一', '了', '的'], 'a': 'A 一 → 你再想一想吧。'},
    {'k': 'xep', 'tiles': ['做好了', '菜', '都'], 'q': 'Xếp các thẻ thành câu.', 'a': '菜都做好了。', 'ap': 'Cài dōu zuòhǎo le.'},
    {'k': 'sua', 'q': '我没吃完饭了。', 'a': '我没吃完饭。', 'ap': 'Phủ định bổ ngữ kết quả không dùng 了.'},
    {'k': 'hoidap', 'q': '我想去西安，网上说那儿很不错。', 'p': "Wǒ xiǎng qù Xī'ān, wǎngshang shuō nàr hěn búcuò.", 'a': '你为什么想去西安？', 'ap': "Nǐ wèi shénme xiǎng qù Xī'ān?"},
    {'k': 'hinh', 'img': 'content/hsk-2/media/3/h-lei.webp', 'q': 'Nhìn hình: anh ấy thế nào? Nên làm gì?', 'a': '他很累，想休息休息。', 'ap': 'Tā hěn lèi, xiǎng xiūxi xiūxi.'},
    {'k': 'datcau', 'q': '一起', 'p': 'yìqǐ', 'a': '我们一起出去玩吧。', 'ap': 'Wǒmen yìqǐ chūqu wán ba.'},
 ]},
 'kantu': [
    {'img': MC + 'h-shubao.webp', 'opts': ['裤子', '书包', '商场', '颜色'], 'ans': 1, 'fb': '书包  shūbāo · cặp sách'},
    {'img': MC + 'h-shangchang.webp', 'opts': ['超市', '学校', '商场', '饭店'], 'ans': 2, 'fb': '商场  shāngchǎng · trung tâm thương mại'},
    {'img': MC + 'h-kuzi.webp', 'opts': ['裤子', '衣服', '书包', '颜色'], 'ans': 0, 'fb': '裤子  kùzi · quần'},
    {'img': MC + 'h-hongse.webp', 'opts': ['白色', '黑色', '绿色', '红色'], 'ans': 3, 'fb': '红色  hóngsè · màu đỏ'},
    {'img': MC + 'h-lvse.webp', 'opts': ['绿色', '红色', '黑色', '白色'], 'ans': 0, 'fb': '绿色  lǜsè · màu xanh lá'},
    {'img': MC + 'h-shi.webp', 'opts': ['穿', '试', '买', '洗'], 'ans': 1, 'fb': '试  shì · thử'},
    {'m': 'đi vào', 'opts': ['过去', '回去', '进去', '出去'], 'ans': 2, 'fb': '进去  jìnqu · đi vào'},
    {'m': 'càng, hơn', 'opts': ['很', '太', '都', '更'], 'ans': 3, 'fb': '更  gèng · càng, hơn'},
    {'m': 'màu sắc', 'opts': ['颜色', '白色', '书包', '商场'], 'ans': 0, 'fb': '颜色  yánsè · màu sắc'},
 ],
 'qieshuiguo': [
    {'prompt': '我没穿＿＿红色的裤子。', 'fruits': [{'t': '了', 'f': 'cam'}, {'t': '过', 'f': 'tao'}, {'t': '吗', 'f': 'kiwi'}, {'t': '更', 'f': 'chuoi'}], 'ans': 1, 'fb': '我没穿过红色的裤子。'},
    {'prompt': '＿＿我喜欢白色，所以我买白色的。', 'fruits': [{'t': '所以', 'f': 'dao'}, {'t': '还是', 'f': 'duahau'}, {'t': '因为', 'f': 'cam'}, {'t': '但', 'f': 'tao'}], 'ans': 2, 'fb': '因为我喜欢白色，所以我买白色的。'},
    {'prompt': '红色的、绿色的，你想买＿＿？', 'fruits': [{'t': '哪个', 'f': 'kiwi'}, {'t': '谁', 'f': 'chuoi'}, {'t': '什么', 'f': 'dao'}, {'t': '几', 'f': 'duahau'}], 'ans': 0, 'fb': '红色的、绿色的，你想买哪个？'},
    {'prompt': '我想买一＿＿裤子。', 'fruits': [{'t': '个', 'f': 'tao'}, {'t': '本', 'f': 'cam'}, {'t': '件', 'f': 'kiwi'}, {'t': '条', 'f': 'dao'}], 'ans': 3, 'fb': '我想买一条裤子。'},
    {'prompt': '就是因为没穿过，＿＿要试试啊！', 'fruits': [{'t': '因为', 'f': 'duahau'}, {'t': '所以', 'f': 'chuoi'}, {'t': '还是', 'f': 'tao'}, {'t': '但', 'f': 'cam'}], 'ans': 1, 'fb': '就是因为没穿过，所以要试试啊！'},
    {'prompt': '我也觉得绿色的＿＿好看。', 'fruits': [{'t': '太', 'f': 'kiwi'}, {'t': '都', 'f': 'dao'}, {'t': '更', 'f': 'duahau'}, {'t': '很多', 'f': 'chuoi'}], 'ans': 2, 'fb': '我也觉得绿色的更好看。'},
    {'prompt': '我们＿＿看看吧。（vào trong）', 'fruits': [{'t': '进去', 'f': 'cam'}, {'t': '回来', 'f': 'tao'}, {'t': '出去', 'f': 'kiwi'}, {'t': '过来', 'f': 'dao'}], 'ans': 0, 'fb': '我们进去看看吧。'},
    {'prompt': '商场里的衣服＿＿很多。', 'fruits': [{'t': '书包', 'f': 'chuoi'}, {'t': '裤子', 'f': 'duahau'}, {'t': '商场', 'f': 'cam'}, {'t': '颜色', 'f': 'tao'}], 'ans': 3, 'fb': '商场里的衣服颜色很多。'},
 ],
 'guoqiao': [
    {'tiles': ['我们', '来过', '这家', '商场吗'], 'p': 'Wǒmen láiguo zhè jiā shāngchǎng ma?', 'vi': 'Mình đã từng đến trung tâm này chưa?'},
    {'tiles': ['你', '试试', '红色的', '吧'], 'p': 'Nǐ shìshi hóngsè de ba.', 'vi': 'Con thử cái màu đỏ đi.'},
    {'tiles': ['我', '没穿过', '红色的'], 'p': 'Wǒ méi chuānguo hóngsè de.', 'vi': 'Con chưa từng mặc màu đỏ.'},
    {'tiles': ['我们', '过去', '看看吧'], 'p': 'Wǒmen guòqu kànkan ba.', 'vi': 'Mình sang đó xem nhé.'},
    {'tiles': ['绿色的', '更', '好看'], 'p': 'Lǜsè de gèng hǎokàn.', 'vi': 'Màu xanh lá đẹp hơn.'},
 ],
}
if os.path.exists(C + '4.json'):
    old = json.load(open(C + '4.json', encoding='utf-8'))
    if 'homework' in old: d['homework'] = old['homework']  # BTVN do btvn_hsk2_bai4.py ghi
json.dump(d, open(C + '4.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['4'] = {'title': d['title'], 'file': '4.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('4.json + index.json xong')
