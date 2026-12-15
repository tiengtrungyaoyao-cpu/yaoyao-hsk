#!/usr/bin/env python3
"""HSK 2 · Bài 3 (我想去西安旅游): ghi content/hsk-2/3.json (vocab có âm sách, Cẩm Nang, Lôi Đài) và thêm Bài 1 vào index.json.
Lôi Đài: 复习 = hộp quà ôn Bài 2 (chỉ từ HSK 1 + Bài 1–2); 新课 = dữ liệu kantu/qieshuiguo/guoqiao
(theo 12 câu trò chơi trong PPT của cô, slide 87–98). Chạy: python3 tools/soan_hsk2_bai3.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
M = 'media/3/'; MC = 'content/hsk-2/media/3/'

W = [('回来', 'huílai', 'quay về, quay lại', 'huilai', '你什么时候回来？'),
     ('这么', 'zhème', 'như vậy, thế này', 'zheme', '今天这么冷啊！'),
     ('完', 'wán', 'xong, hết', 'wan', '我吃完饭了。'),
     ('一起', 'yìqǐ', 'cùng, cùng nhau', 'yiqi', '我们一起去吃饭吧。'),
     ('出去', 'chūqu', 'đi ra, ra ngoài', 'chuqu', '天气很好，我们出去玩吧。'),
     ('洗', 'xǐ', 'rửa, giặt', 'xi', '妈妈在洗衣服。'),
     ('自己', 'zìjǐ', 'tự, tự mình, bản thân', 'ziji', '这件衣服是我自己买的。'),
     ('拿', 'ná', 'cầm, lấy', 'na', '就在桌子上，你自己拿。'),
     ('手', 'shǒu', 'tay', 'shou', '吃饭前要洗手。'),
     ('为什么', 'wèi shénme', 'tại sao', 'weishenme', '你为什么想去西安？'),
     ('不错', 'búcuò', 'không tồi, hay', 'bucuo', '这家饭店的菜很不错。'),
     ('送', 'sòng', 'đưa, tiễn, tặng', 'song', '爸爸开车送我去学校。'),
     ('回去', 'huíqu', 'quay về, về', 'huiqu', '太晚了，我们回去吧。'),
     ('每', 'měi', 'mỗi, hằng (ngày…)', 'mei', '我每天早上七点起床。'),
     ('累', 'lèi', 'mệt', 'lei', '工作太多了，我很累。'),
     ('西安', "Xī'ān", 'Tây An (cố đô Trung Quốc)', 'xian', '我想去西安旅游。')]

d = {'lesson': '3', 'title': '我想去西安旅游 · Em muốn đi Tây An du lịch',
     'giangDuong': {'source': 'Bài_3_我想去西安旅游.pptx', 'slides': 'slides-3.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Bổ ngữ kết quả: V + 完 / 好 / 懂 / 对 / 晚', 'ex': [['菜都做好了。', 'Cơm nấu xong rồi.'], ['这几个字都写对了。', 'Mấy chữ này đều viết đúng.']],
   'q': 'Phủ định “Tôi chưa ăn xong” nói thế nào?', 'a': '我没吃完饭。 (没 + V + bổ ngữ, bỏ 了)'},
  {'t': 'Động từ lặp lại (1): A(一)A · ABAB · AAB', 'ex': [['那你再想一想。', 'Vậy em nghĩ thêm chút nữa.'], ['我想休息休息。', 'Tôi muốn nghỉ ngơi một chút.']],
   'q': '帮忙 lặp lại thế nào?', 'a': '帮帮忙 (từ li hợp: AAB).'},
  {'t': 'Động từ lặp lại (2): việc đã xảy ra A了A · AB了一下', 'ex': [['我看了看网上的介绍。', 'Em đã xem qua giới thiệu trên mạng.'], ['我休息了一下。', 'Tôi đã nghỉ một lát.']],
   'q': '“看看了” đúng hay sai?', 'a': 'Sai. 了 đứng giữa: 看了看.'}],
 'keys': ['吃完 · 做好 · 看懂', '想一想 · 休息休息', '看了看 · 休息了一下', '西安']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'hoi', 'q': '你们学校有多少学生？', 'p': 'Nǐmen xuéxiào yǒu duōshao xuésheng?', 'a': '我们学校有两万多名学生。', 'ap': 'Wǒmen xuéxiào yǒu liǎngwàn duō míng xuésheng.'},
    {'k': 'dich', 'q': 'Trạm xe hơi xa, mình bắt taxi đi thôi.', 'a': '车站有点儿远，我们还是打车去吧。', 'ap': 'Chēzhàn yǒudiǎnr yuǎn, wǒmen háishi dǎchē qù ba.'},
    {'k': 'doc', 'q': '他们卖的电影票也很便宜。', 'a': 'Tāmen mài de diànyǐngpiào yě hěn piányi.', 'ap': 'Vé xem phim họ bán cũng rất rẻ.'},
    {'k': 'chon', 'q': '那边有一___教室。', 'opts': ['间', '名', '万'], 'a': 'A 间 → 那边有一间教室。'},
    {'k': 'xep', 'tiles': ['还是', '别', '看电影', '了'], 'q': 'Xếp các thẻ thành câu.', 'a': '还是别看电影了。', 'ap': 'Háishi bié kàn diànyǐng le.'},
    {'k': 'sua', 'q': '教室里有二十个多学生。', 'a': '教室里有二十多个学生。', 'ap': 'Số tròn chục + 多 + lượng từ.'},
    {'k': 'hoidap', 'q': '是网上说的。', 'p': 'Shì wǎngshang shuō de.', 'a': '你是怎么知道的？', 'ap': 'Nǐ shì zěnme zhīdào de?'},
    {'k': 'hinh', 'img': 'content/hsk-2/media/2/h-dache.webp', 'q': 'Nhìn hình: cô ấy đang làm gì?', 'a': '她在打车。', 'ap': 'Tā zài dǎchē.'},
    {'k': 'datcau', 'q': '外国', 'p': 'wàiguó', 'a': '我们学校有很多外国学生。', 'ap': 'Wǒmen xuéxiào yǒu hěn duō wàiguó xuésheng.'},
 ]},
 'kantu': [
    {'img': MC + 'h-xi.webp', 'opts': ['洗', '拿', '送', '累'], 'ans': 0, 'fb': '洗  xǐ · rửa'},
    {'img': MC + 'h-lei.webp', 'opts': ['不错', '累', '回来', '手'], 'ans': 1, 'fb': '累  lèi · mệt'},
    {'img': MC + 'h-na.webp', 'opts': ['手', '洗', '拿', '送'], 'ans': 2, 'fb': '拿  ná · cầm, lấy'},
    {'img': MC + 'h-song.webp', 'opts': ['回去', '一起', '拿', '送'], 'ans': 3, 'fb': '送  sòng · đưa, tặng'},
    {'img': MC + 'h-shou.webp', 'opts': ['手', '每', '自己', '完'], 'ans': 0, 'fb': '手  shǒu · tay'},
    {'img': MC + 'h-bucuo.webp', 'opts': ['为什么', '不错', '这么', '累'], 'ans': 1, 'fb': '不错  búcuò · không tồi'},
    {'m': 'cùng, cùng nhau', 'opts': ['出去', '回来', '一起', '自己'], 'ans': 2, 'fb': '一起  yìqǐ · cùng nhau'},
    {'m': 'tại sao', 'opts': ['怎么样', '什么', '这么', '为什么'], 'ans': 3, 'fb': '为什么  wèi shénme · tại sao'},
    {'m': 'xong, hết', 'opts': ['完', '每', '送', '拿'], 'ans': 0, 'fb': '完  wán · xong'},
 ],
 'qieshuiguo': [
    {'prompt': '我吃＿＿饭了。', 'fruits': [{'t': '每', 'f': 'cam'}, {'t': '完', 'f': 'tao'}, {'t': '送', 'f': 'kiwi'}, {'t': '拿', 'f': 'chuoi'}], 'ans': 1, 'fb': '我吃完饭了。'},
    {'prompt': '你再想＿＿想吧。', 'fruits': [{'t': '了', 'f': 'dao'}, {'t': '的', 'f': 'duahau'}, {'t': '一', 'f': 'cam'}, {'t': '吧', 'f': 'tao'}], 'ans': 2, 'fb': '你再想一想吧。'},
    {'prompt': '我看了＿＿网上的介绍。', 'fruits': [{'t': '看', 'f': 'kiwi'}, {'t': '一', 'f': 'chuoi'}, {'t': '下', 'f': 'dao'}, {'t': '完', 'f': 'duahau'}], 'ans': 0, 'fb': '我看了看网上的介绍。'},
    {'prompt': '我＿＿天早上七点起床。', 'fruits': [{'t': '这么', 'f': 'tao'}, {'t': '一起', 'f': 'cam'}, {'t': '自己', 'f': 'kiwi'}, {'t': '每', 'f': 'dao'}], 'ans': 3, 'fb': '我每天早上七点起床。'},
    {'prompt': '今天回来＿＿晚啊！', 'fruits': [{'t': '为什么', 'f': 'duahau'}, {'t': '这么', 'f': 'chuoi'}, {'t': '不错', 'f': 'tao'}, {'t': '一起', 'f': 'cam'}], 'ans': 1, 'fb': '今天回来这么晚啊！'},
    {'prompt': '就在桌子上，你＿＿拿。', 'fruits': [{'t': '每', 'f': 'kiwi'}, {'t': '一起', 'f': 'dao'}, {'t': '自己', 'f': 'duahau'}, {'t': '回去', 'f': 'chuoi'}], 'ans': 2, 'fb': '就在桌子上，你自己拿。'},
    {'prompt': '我去洗洗＿＿。', 'fruits': [{'t': '手', 'f': 'cam'}, {'t': '拿', 'f': 'tao'}, {'t': '累', 'f': 'kiwi'}, {'t': '送', 'f': 'dao'}], 'ans': 0, 'fb': '我去洗洗手。'},
    {'prompt': '这个时候去西安很＿＿！', 'fruits': [{'t': '累', 'f': 'chuoi'}, {'t': '这么', 'f': 'duahau'}, {'t': '完', 'f': 'cam'}, {'t': '不错', 'f': 'tao'}], 'ans': 3, 'fb': '这个时候去西安很不错！'},
 ],
 'guoqiao': [
    {'tiles': ['菜', '都', '做好了'], 'p': 'Cài dōu zuòhǎo le.', 'vi': 'Cơm nấu xong rồi.'},
    {'tiles': ['我们', '一起', '出去', '玩吧'], 'p': 'Wǒmen yìqǐ chūqu wán ba.', 'vi': 'Chúng mình cùng ra ngoài chơi đi.'},
    {'tiles': ['你', '再', '想一想'], 'p': 'Nǐ zài xiǎng yi xiǎng.', 'vi': 'Bạn nghĩ thêm chút nữa.'},
    {'tiles': ['为什么', '想去', '西安'], 'p': "Wèi shénme xiǎng qù Xī'ān?", 'vi': 'Sao bạn muốn đi Tây An?'},
    {'tiles': ['他', '每天', '都', '很累'], 'p': 'Tā měi tiān dōu hěn lèi.', 'vi': 'Ngày nào anh ấy cũng rất mệt.'},
 ],
}
if os.path.exists(C + '3.json'):
    old = json.load(open(C + '3.json', encoding='utf-8'))
    if 'homework' in old: d['homework'] = old['homework']  # BTVN do btvn_hsk2_bai3.py ghi
json.dump(d, open(C + '3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['3'] = {'title': d['title'], 'file': '3.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('3.json + index.json xong')
