"""Đề thi thử HSK cấp 1 của cô (中文水平考试 HSK（一级）全真模拟题 1, 2 — cô chốt 28/12/2026 thay đề tự soạn): Đề 1 → Khoa Cử r2, Đề 2 → Khoa Cử kt. Y NGUYÊN đề: câu, tranh, băng nghe.
Tệp "(ĐA)" của cô chỉ có LỜI NGHE, không có đáp án → đáp án do Claude giải theo lời nghe và tranh.
Cắt tranh + âm: python3 tools/de_thi_hsk1.py <thư mục có d1.pdf d1.mp3 seg1.json, d2…>  → media/r2/de, media/kt/de. on_tap_hsk1.py gọi de(k)."""
import json, os, subprocess, sys
C = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-1/')
MA = {1: 'r2', 2: 'kt'}
A3 = lambda x, y: [(x0, a, x1, b) for (a, b) in y for (x0, x1) in x]
# khung cắt tranh theo lưới 620×877/trang: (trang, [tên], [ô])
O = {1: [(3, [f'{i}' for i in range(1, 6)], A3([(134, 312)], [(360, 424), (432, 495), (502, 566), (573, 637), (644, 716)])),
         (4, [f'{q}{c}' for q in (6, 7, 8) for c in 'abc'], A3([(132, 258), (265, 391), (398, 545)], [(330, 445), (472, 587), (613, 730)])),
         (5, [f'{q}{c}' for q in (9, 10) for c in 'abc'], A3([(128, 253), (260, 386), (393, 540)], [(115, 229), (256, 375)])),
         (6, ['11a', '11b', '11c', '11d', '11e', '11f'], [(110, 211, 240, 304), (350, 211, 470, 300), (110, 308, 240, 389), (350, 301, 470, 385), (110, 398, 240, 473), (350, 391, 470, 486)]),
         (8, [f'{i}' for i in range(21, 26)], A3([(133, 264)], [(349, 418), (423, 491), (497, 566), (571, 645), (650, 718)])),
         (9, ['26a', '26b', '26c', '26d', '26e', '26f'], [(110, 224, 215, 299), (365, 222, 470, 301), (110, 311, 215, 382), (365, 302, 470, 382), (110, 383, 215, 461), (365, 389, 470, 452)])],
     2: [(3, [f'{i}' for i in range(1, 6)], A3([(134, 318)], [(341, 404), (411, 476), (482, 556), (562, 645), (651, 737)])),
         (4, [f'{q}{c}' for q in (6, 7) for c in 'abc'], A3([(133, 268), (275, 410), (417, 547)], [(368, 483), (518, 631)])),
         (5, [f'{q}{c}' for q in (8, 9, 10) for c in 'abc'], A3([(124, 260), (267, 402), (409, 538)], [(117, 235), (268, 385), (418, 535)])),
         (6, ['11a', '11b', '11c', '11d', '11e', '11f'], [(115, 226, 240, 294), (355, 212, 470, 308), (115, 309, 240, 380), (355, 309, 470, 380), (115, 391, 240, 465), (355, 391, 470, 465)]),
         (8, [f'{i}' for i in range(21, 26)], A3([(136, 266)], [(361, 428), (434, 500), (506, 570), (577, 650), (657, 730)])),
         (9, ['26a', '26b', '26c', '26d', '26e', '26f'], [(105, 212, 215, 296), (350, 212, 455, 298), (105, 297, 215, 378), (350, 304, 455, 376), (105, 379, 215, 463), (350, 374, 455, 463)])]}

DU = {1: dict(
  dung=[('在睡觉', 'zài shuì jiào', 1, 'Đang ngủ; tranh em bé đang ngủ.'), ('看书', 'kàn shū', 0, 'Đọc sách; tranh là chơi bóng rổ.'), ('猫和狗', 'māo hé gǒu', 1, 'Mèo và chó.'), ('两个椅子', 'liǎng ge yǐzi', 1, 'Hai cái ghế.'), ('吃米饭', 'chī mǐfàn', 0, 'Ăn cơm; tranh là mì (面条).')],
  tranh=[('你看，小狗在吃东西呢。', 'Nǐ kàn, xiǎo gǒu zài chī dōngxi ne.', 'A', 'Chú chó con đang ăn.'), ('这是爸爸的电脑。', 'Zhè shì bàba de diànnǎo.', 'C', '电脑: máy tính.'), ('李先生，请喝茶。', 'Lǐ xiānsheng, qǐng hē chá.', 'B', '喝茶: uống trà.'), ('我会做中国菜。', 'Wǒ huì zuò Zhōngguócài.', 'B', '中国菜: món Trung Quốc.'), ('她在打电话。', 'Tā zài dǎ diànhuà.', 'A', '打电话: gọi điện thoại.')],
  thoai=[('女：你上午几点钟去学校？ 男：九点钟。', 'Nǐ shàngwǔ jǐ diǎnzhōng qù xuéxiào? — Jiǔ diǎnzhōng.', 'B', '九点钟: 9 giờ.'), ('男：你认识她吗？ 女：认识，她是我的汉语老师。', 'Nǐ rènshi tā ma? — Rènshi, tā shì wǒ de Hànyǔ lǎoshī.', 'A', 'Cô giáo tiếng Trung.'), ('女：你会写汉字吗？ 男：会。我学汉语两年多了。', 'Nǐ huì xiě Hànzì ma? — Huì. Wǒ xué Hànyǔ liǎng nián duō le.', 'D', '写汉字: viết chữ Hán.'), ('男：你的茶杯在哪儿买的？ 女：我家后边的商店里。', 'Nǐ de chábēi zài nǎr mǎi de? — Wǒ jiā hòubian de shāngdiàn li.', 'E', '茶杯: tách trà.'), ('女：你儿子在哪儿工作？ 男：我儿子在医院工作。', 'Nǐ érzi zài nǎr gōngzuò? — Wǒ érzi zài yīyuàn gōngzuò.', 'F', 'Làm việc ở bệnh viện.')],
  doan=[('今天太冷了，我不想去看电影。', '今天天气怎么样？', ['很冷', '很热', '很好'], ['hěn lěng', 'hěn rè', 'hěn hǎo'], 0), ('中午妈妈没有做饭，我们去饭店吃吧。', '他们中午去哪里？', ['学校', '饭店', '商店'], ['xuéxiào', 'fàndiàn', 'shāngdiàn'], 1), ('这本书是我朋友买的，我很喜欢。', '书是谁买的？', ['我', '朋友', '老师'], ['wǒ', 'péngyou', 'lǎoshī'], 1), ('明天下午我想和爸爸去看电影。', '明天下午他想去哪里？', ['医院', '水果店', '电影院'], ['yīyuàn', 'shuǐguǒdiàn', 'diànyǐngyuàn'], 2), ('我朋友是一个老师，今年三十岁了。', '她朋友在哪儿工作？', ['饭店', '学校', '书店'], ['fàndiàn', 'xuéxiào', 'shūdiàn'], 1)],
  tu=[('听', 'tīng', 1, 'Nghe; tranh đang nghe nhạc.'), ('苹果', 'píngguǒ', 0, 'Táo; tranh là dâu tây.'), ('茶', 'chá', 0, 'Trà; tranh là rượu vang.'), ('再见', 'zàijiàn', 1, 'Tạm biệt; tranh đang vẫy tay chào.'), ('书', 'shū', 1, 'Quyển sách.')],
  cau=[('爸爸在工作呢。', 'Bàba zài gōngzuò ne.', 'D', 'Bố đang làm việc.'), ('她去商店买了一点儿水果。', 'Tā qù shāngdiàn mǎile yìdiǎnr shuǐguǒ.', 'B', 'Mua một ít hoa quả.'), ('李小姐爱喝茶。', 'Lǐ xiǎojiě ài hē chá.', 'A', 'Thích uống trà.'), ('下雨了，天气很冷。', 'Xià yǔ le, tiānqì hěn lěng.', 'C', 'Trời mưa, che ô.'), ('我很爱吃中国菜。', 'Wǒ hěn ài chī Zhōngguócài.', 'F', 'Món Trung Quốc.')], vd6='E',
  noi=[('这个学校有多少老师？', '30个。', 'Zhège xuéxiào yǒu duōshao lǎoshī?', 'Sānshí ge.'), ('你怎么去火车站？', '开车。', 'Nǐ zěnme qù huǒchēzhàn?', 'Kāi chē.'), ('你去商店买什么？', '衣服。', 'Nǐ qù shāngdiàn mǎi shénme?', 'Yīfu.'), ('你们这儿有这本书吗？', '对不起，没有。', 'Nǐmen zhèr yǒu zhè běn shū ma?', 'Duìbuqǐ, méiyǒu.'), ('她来中国几年了？', '5年多了。', 'Tā lái Zhōngguó jǐ nián le?', 'Wǔ nián duō le.')],
  kho=[('开', 'kāi'), ('都', 'dōu'), ('不客气', 'bú kèqi'), ('名字', 'míngzi'), ('哪', 'nǎ'), ('学习', 'xuéxí')],
  dien=[('爸爸妈妈（　）很爱我。', 'Bàba māma （　） hěn ài wǒ.', '都', 'Bố mẹ đều rất yêu tôi.'), ('雨太大了，车不能（　）了。', 'Yǔ tài dà le, chē bù néng （　） le.', '开', 'Mưa to quá, xe không chạy được nữa.'), ('上午我女儿在学校（　）。', 'Shàngwǔ wǒ nǚ’ér zài xuéxiào （　）.', '学习', 'Buổi sáng con gái tôi học ở trường.'), ('女：谢谢你请我吃饭。 男：（　）。', 'Xièxie nǐ qǐng wǒ chī fàn. — （　）.', '不客气', 'Đáp lại lời cảm ơn.'), ('男：你是（　）国人？ 女：我是中国人。', 'Nǐ shì （　） guó rén? — Wǒ shì Zhōngguórén.', '哪', '哪国人: người nước nào.')]),
 2: dict(
  dung=[('下雨', 'xià yǔ', 0, 'Trời mưa; tranh là trời nắng.'), ('买衣服', 'mǎi yīfu', 0, 'Mua quần áo; tranh là đôi giày.'), ('吃苹果', 'chī píngguǒ', 1, 'Ăn táo.'), ('看电视', 'kàn diànshì', 0, 'Xem ti vi; tranh đang múa.'), ('去学校', 'qù xuéxiào', 1, 'Đi học; bạn nhỏ đeo cặp sách.')],
  tranh=[('现在是五点。', 'Xiànzài shì wǔ diǎn.', 'C', 'Đồng hồ chỉ 5 giờ.'), ('他是坐飞机去北京的。', 'Tā shì zuò fēijī qù Běijīng de.', 'A', '坐飞机: đi máy bay.'), ('他家有五个人。', 'Tā jiā yǒu wǔ ge rén.', 'A', 'Gia đình 5 người.'), ('今天天气很热。', 'Jīntiān tiānqì hěn rè.', 'B', 'Trời nóng, đang lau mồ hôi.'), ('我朋友是医生。', 'Wǒ péngyou shì yīshēng.', 'B', '医生: bác sĩ.')],
  thoai=[('男：你是中国人吗？ 女：是，我爱中国。', 'Nǐ shì Zhōngguórén ma? — Shì, wǒ ài Zhōngguó.', 'B', 'Bạn nữ người Trung Quốc.'), ('女：你看见我的杯子了吗？ 男：在桌子上。', 'Nǐ kànjiàn wǒ de bēizi le ma? — Zài zhuōzi shang.', 'A', '杯子: cái cốc.'), ('女：这是你的书吗？ 男：不是，这是我朋友的书。', 'Zhè shì nǐ de shū ma? — Bú shì, zhè shì wǒ péngyou de shū.', 'F', '书: sách.'), ('女：你是怎么来北京的？ 男：我是坐火车来的。', 'Nǐ shì zěnme lái Běijīng de? — Wǒ shì zuò huǒchē lái de.', 'D', '坐火车: đi tàu hỏa.'), ('女：你女儿在哪儿工作？ 男：她在饭店工作。', 'Nǐ nǚ’ér zài nǎr gōngzuò? — Tā zài fàndiàn gōngzuò.', 'E', 'Làm việc ở nhà hàng.')],
  doan=[('今天雨太大了，我是坐出租车去学校的。', '她是怎么去学校的？', ['开车', '坐飞机', '坐出租车'], ['kāi chē', 'zuò fēijī', 'zuò chūzūchē'], 2), ('我不会开车，我爸爸会开。', '谁会开车？', ['我', '我爸爸', '我和爸爸'], ['wǒ', 'wǒ bàba', 'wǒ hé bàba'], 1), ('她来中国四年多了，她很喜欢中国。', '她来中国几年了？', ['四年多', '七年多', '十年多'], ['sì nián duō', 'qī nián duō', 'shí nián duō'], 0), ('我会写很多汉字，汉语老师很高兴。', '她会什么？', ['做饭', '说汉语', '写汉字'], ['zuò fàn', 'shuō Hànyǔ', 'xiě Hànzì'], 2), ('我的电脑是八月二十号买的，买了九天了。', '电脑是什么时候买的？', ['8月11号', '8月20号', '8月29号'], ['bā yuè shíyī hào', 'bā yuè èrshí hào', 'bā yuè èrshíjiǔ hào'], 1)],
  tu=[('狗', 'gǒu', 0, 'Chó; tranh là con mèo.'), ('睡觉', 'shuì jiào', 1, 'Ngủ.'), ('米饭', 'mǐfàn', 0, 'Cơm; tranh là sủi cảo (饺子).'), ('学习', 'xuéxí', 0, 'Học tập; tranh đang tập đấm bốc.'), ('高兴', 'gāoxìng', 1, 'Vui.')],
  cau=[('你看，小猫在喝水呢。', 'Nǐ kàn, xiǎo māo zài hē shuǐ ne.', 'F', 'Mèo con đang uống nước.'), ('老师，这个字我会读。', 'Lǎoshī, zhège zì wǒ huì dú.', 'A', 'Bạn học sinh giơ tay phát biểu.'), ('我朋友在饭店工作。', 'Wǒ péngyou zài fàndiàn gōngzuò.', 'C', 'Người phục vụ nhà hàng.'), ('中国在这儿。', 'Zhōngguó zài zhèr.', 'B', 'Chỉ trên quả địa cầu.'), ('妈妈很爱我。', 'Māma hěn ài wǒ.', 'D', 'Mẹ và em bé.')], vd6='E',
  noi=[('今天星期几？', '星期五。', 'Jīntiān xīngqī jǐ?', 'Xīngqīwǔ.'), ('那个医院在哪儿？', '我家后面。', 'Nàge yīyuàn zài nǎr?', 'Wǒ jiā hòumiàn.'), ('这本书怎么样？', '我很喜欢。', 'Zhè běn shū zěnmeyàng?', 'Wǒ hěn xǐhuan.'), ('你女儿今年几岁了？', '10岁。', 'Nǐ nǚ’ér jīnnián jǐ suì le?', 'Shí suì.'), ('你喜欢吃什么？', '中国菜。', 'Nǐ xǐhuan chī shénme?', 'Zhōngguócài.')],
  kho=[('学校', 'xuéxiào'), ('米饭', 'mǐfàn'), ('几', 'jǐ'), ('名字', 'míngzi'), ('认识', 'rènshi'), ('同学', 'tóngxué')],
  dien=[('我不爱吃（　）。', 'Wǒ bú ài chī （　）.', '米饭', 'Tôi không thích ăn cơm.'), ('我不（　）这个人。', 'Wǒ bù （　） zhège rén.', '认识', 'Tôi không quen người này.'), ('王老师住在（　）里。', 'Wáng lǎoshī zhù zài （　） li.', '学校', 'Thầy Vương sống trong trường.'), ('男：他们是谁？ 女：他们都是我的（　）。', 'Tāmen shì shéi? — Tāmen dōu shì wǒ de （　）.', '同学', 'Họ đều là bạn học của tôi.'), ('男：你来北京（　）年了？ 女：五年多了。', 'Nǐ lái Běijīng （　） nián le? — Wǔ nián duō le.', '几', 'Hỏi số năm: 几年.')])}


def de(k):
    """k = 'r2' | 'kt' → các phần của Khoa Cử"""
    n = {v: a for a, v in MA.items()}[k]; d = DU[n]; D = f'media/{k}/de/'; im = lambda t: {'img': D + t + '.webp', 'alt': '', 'fit': 1}; au = lambda q: D + f'q{q}.mp3'; L = 'ABCDEF'
    P = lambda t, hsk, kn, go, its, **x: dict({'t': t, 'hsk': hsk, 'k': kn, 'go': go, 'items': its}, **x)
    return [
     P('Phần 1 · Câu 1–5 · Nghe từ, xem ảnh: đúng hay sai?', '听力 · 第一部分', 'Nghe: từ và hình', 'Vấn Thanh Đường', [dict(type='ltf', w=z, pic=im(f'{i + 1}'), ans=bool(a), ex=p + '. ' + e, au=au(i + 1)) for i, (z, p, a, e) in enumerate(d['dung'])]),
     P('Phần 2 · Câu 6–10 · Nghe câu, chọn ảnh', '听力 · 第二部分', 'Nghe: câu và hình', 'Vấn Thanh Đường', [dict(type='lpic', zh=z, p=p, opts=[im(f'{i + 6}{c}') for c in 'abc'], ans=L.index(a), ex=e, au=au(i + 6)) for i, (z, p, a, e) in enumerate(d['tranh'])]),
     P('Phần 3 · Câu 11–15 · Nghe hội thoại, chọn ảnh', '听力 · 第三部分', 'Nghe: hội thoại và hình', 'Giảng Đường: bài khóa', [dict(type='lpic', zh=z, p=p, opts=[im(f'11{c}') for c in 'abcdef'], ans=L.index(a), ex=e, au=au(i + 11)) for i, (z, p, a, e) in enumerate(d['thoai'])], note='Năm câu dùng chung sáu ảnh. Ảnh C là ví dụ của đề nên không dùng cho câu nào.'),
     P('Phần 4 · Câu 16–20 · Nghe đoạn ngắn, trả lời câu hỏi', '听力 · 第四部分', 'Nghe: đoạn ngắn', 'Vấn Thanh Đường', [dict(type='mcq', opts=o, op=op, ans=a, ex=f'{z} 问：{q} → {o[a]}', al='Nghe đoạn và câu hỏi', au=au(i + 16)) for i, (z, q, o, op, a) in enumerate(d['doan'])]),
     P('Phần 5 · Câu 21–25 · Từ và ảnh: đúng hay sai?', '阅读 · 第一部分', 'Đọc: từ và hình', 'Giảng Đường: slide từ vựng', [dict(type='mcq', zh=z, qp=p, pic=im(f'{i + 21}'), opts=['✓ Đúng', '✗ Sai'], vi=1, ans=0 if a else 1, ex=e) for i, (z, p, a, e) in enumerate(d['tu'])]),
     P('Phần 6 · Câu 26–30 · Đọc câu, chọn ảnh', '阅读 · 第二部分', 'Đọc: câu và hình', 'Tàng Thư Các', [dict(type='lpic', doc=1, zh=z, p=p, opts=[im(f'26{c}') for c in 'abcdef'], ans=L.index(a), ex=e) for i, (z, p, a, e) in enumerate(d['cau'])], note=f'Năm câu dùng chung sáu ảnh. Ảnh {d["vd6"]} là ví dụ của đề nên không dùng cho câu nào.'),
     P('Phần 7 · Nối câu hỏi với câu trả lời', '阅读 · 第三部分', 'Đọc: hỏi – đáp', 'Tàng Thư Các', [dict(type='match', pairs=[[a, b] for a, b, _, _ in d['noi']], pp=[[a, b] for _, _, a, b in d['noi']], ex=' · '.join(f'{a} → {b}' for a, b, _, _ in d['noi']))]),
     P('Phần 8 · Chọn từ điền vào chỗ trống', '阅读 · 第四部分', 'Đọc: dùng từ đúng', 'Cẩm Nang', [dict(type='mcq', zh=z, qp=p, opts=[x for x, _ in d['kho']], op=[x for _, x in d['kho']], ans=[x for x, _ in d['kho']].index(a), ex=e) for z, p, a, e in d['dien']], note='Từ 名字 là ví dụ của đề nên không dùng cho câu nào.')]


def khoa_cu(k):
    return {'cast': ['an', 'li', 'bai', 'chen'], 'test': True, 'minutes': 40, 'title': 'Đề thi thử HSK cấp 1 · ' + {'r2': 'Đề 1', 'kt': 'Đề 2'}[k],
            'intro': 'Đề 40 câu: nghe 20 câu, đọc 20 câu. Băng nghe đọc mỗi câu hai lần như khi thi thật. Mỗi câu 2,5 điểm. Làm hết rồi bấm Nộp bài; đáp án và điểm hiện sau khi nộp. Em được thi lại nhiều lần, web giữ điểm cao nhất.', 'parts': de(k)}


if __name__ == '__main__':
    import numpy as np
    from PIL import Image, ImageOps
    S = sys.argv[1].rstrip('/') + '/'
    for n, k in MA.items():
        D = C + f'media/{k}/de/'; os.makedirs(D, exist_ok=True)
        for tr, ten, oo in O[n]:
            subprocess.run(['pdftoppm', '-r', '300', '-gray', '-singlefile', '-png', '-f', str(tr), '-l', str(tr), S + f'd{n}.pdf', S + 'p'], check=True); im = Image.open(S + 'p.png').convert('L'); fx = im.width / 620
            for t, (x0, y0, x1, y1) in zip(ten, oo):
                a = im.crop([int(v * fx) for v in (x0, y0, x1, y1)]); z = np.array(a) < 215; r = np.where(z.mean(1) > .012)[0]; c = np.where(z.mean(0) > .012)[0]
                a = a.crop((max(0, c[0] - 6), max(0, r[0] - 6), min(a.width, c[-1] + 7), min(a.height, r[-1] + 7))); a = a.point(lambda v: 255 if v > 246 else v); a.thumbnail((560, 560)); a.save(D + t + '.webp', quality=86)
        sg = json.load(open(S + f'seg{n}.json')); i0 = next(i for i, x in enumerate(sg) if '开始第一题' in x[2]); nh, cur = [], []
        for x in sg[i0:]:
            if cur and x[0] - cur[-1][1] > 7: nh.append(cur); cur = []
            cur.append(x)
        assert len(nh) == 20, len(nh)
        for q, g in enumerate(nh, 1):
            v = [i for i, x in enumerate(g) if '开始第' in x[2]]; g = g[v[-1] + 1:] if v else g; a, b = g[0][0] - .25, g[-1][1] + .35
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{a:.2f}', '-t', f'{b - a:.2f}', '-i', S + f'd{n}.mp3', '-ac', '1', '-b:a', '64k', D + f'q{q}.mp3'], check=True); print(n, q, ''.join(x[2] for x in g)[:46])
    for k in MA.values():   # ghi thẳng vào skills-r2.json, skills-kt.json
        f = C + f'skills-{k}.json'; J = json.load(open(f)); J['halls']['khoa-cu'] = khoa_cu(k); json.dump(J, open(f, 'w'), ensure_ascii=False, indent=1)
