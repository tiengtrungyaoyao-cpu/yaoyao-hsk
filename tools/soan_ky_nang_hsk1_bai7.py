"""HSK 1 · Bài 7 (我晚上六点半下班): các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-1/skills-7.json.
Chỉ dùng từ đã học Bài 1–7 (+ số đếm), kiểm bằng tools/tu_hsk1.py. Cô chốt 21/12/2026: trộn cả kiến thức CŨ (Bài 4–6) vào các gian, không chỉ bài đang học.
Âm: âm sách (w-*.mp3, k*-*.mp3) khi có; câu mới đọc máy (tools/skills_audio.py) rồi kiểm ASR.
Chạy: python3 tools/soan_ky_nang_hsk1_bai7.py && python3 tools/skills_audio.py content/hsk-1/skills-7.json && python3 tools/hz_data.py /tmp/hw/package"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-1/')
M = 'media/7/'; M6 = 'media/6/'; M5 = 'media/5/'
IMG = lambda f, fit=False, alt='', m=M: dict(img=m + f, fit=1, alt=alt) if fit else dict(img=m + f, alt=alt)
K = lambda f: M + f + '.mp3'
cast = {
    'bai': {'img': 'content/hsk-1/' + M + 'av-baijiayue.webp', 'zh': '白家月', 'p': 'Bái Jiāyuè', 'vi': 'Bạch Gia Nguyệt', 'v': 'F2'},
    'an': {'img': 'content/hsk-1/' + M + 'av-anni.webp', 'zh': '安妮', 'p': 'Ānnī', 'vi': 'Annie', 'v': 'F'},
    'li': {'img': 'content/hsk-1/' + M + 'av-liwen.webp', 'zh': '李文', 'p': 'Lǐ Wén', 'vi': 'Lý Văn', 'v': 'M2'},
    'wyx': {'img': 'content/hsk-1/' + M + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'liu': {'img': 'content/hsk-1/' + M + 'av-liuming.webp', 'zh': '刘明', 'p': 'Liú Míng', 'vi': 'Lưu Minh', 'v': 'M'},
    'yy': {'img': 'img/nv/yaoyao.webp', 'zh': '瑶瑶', 'p': 'Yáoyao', 'vi': 'YAOYAO', 'v': 'F2'},
}
L = lambda s, t, p: dict(s=s, t=t, p=p)


def lw(w, opts, ans, ex): return dict(type='lw', w=w, opts=opts, ans=ans, ex=ex)
def ltf(w, pic, ans, ex): return dict(type='ltf', w=w, pic=pic, ans=ans, ex=ex)
def lpic(s, zh, p, opts, ans, ex): return dict(type='lpic', tts=[L(s, zh, p)], zh=zh, p=p, opts=opts, ans=ans, ex=ex)
def mcq(q, opts, ans, ex, op=None, zh=None, qp=None, vi=False, pic=None, au=None, al=None):
    d = dict(type='mcq', opts=opts, ans=ans, ex=ex)
    for k, v in (('q', q), ('op', op), ('zh', zh), ('qp', qp), ('pic', pic), ('au', au), ('al', al)):
        if v: d[k] = v
    if vi: d['vi'] = 1
    return d
def order(tiles, ans, as_, ap, ex, alt=None):
    d = dict(type='order', tiles=tiles, ans=ans, ap=ap, ex=ex); d['as'] = as_
    if alt: d['alt'] = alt
    return d
def say(zh, p, vi, au): return dict(type='say', zh=zh, p=p, vi=vi, au=au)
def chat(zh, p, model, mp, prefix, acc, ex): return dict(type='chat', zh=zh, p=p, tts=[L('yy', zh, p)], model=model, mp=mp, prefix=prefix, acc=acc, ex=ex)
def tr(vi, model, mp, keys, ex, forbid=None):
    d = dict(type='picw', q='Dịch sang tiếng Trung: ' + vi, model=model, mp=mp, keys=keys, ex=ex)
    if forbid: d['forbid'] = forbid
    return d
def ldq(lines, opts, op, ans, ex): return dict(type='ldq', tts=[L(*x) for x in lines], opts=opts, op=op, ans=ans, ex=ex)

# ===================== 闻声 · VẤN THANH (nghe) =====================
van_thanh = {'cast': ['bai', 'an', 'li', 'wyx', 'liu'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('现在', ['bây giờ', 'ngày mai', 'buổi tối', 'hôm nay'], 0, '现在 xiànzài: bây giờ.'),
        lw('下午', ['buổi sáng', 'buổi chiều', 'buổi tối', 'sáng sớm'], 1, '下午 xiàwǔ: buổi chiều.'),
        lw('电影', ['điện thoại', 'máy tính', 'phim', 'rạp chiếu phim'], 2, '电影 diànyǐng: phim (电影院: rạp).'),
        lw('医院', ['siêu thị', 'cửa hàng', 'trường học', 'bệnh viện'], 3, '医院 yīyuàn: bệnh viện.'),
        lw('上班', ['đi làm', 'tan làm', 'tan học', 'lên lớp'], 0, '上班 shàngbān: đi làm (下班: tan làm).'),
        lw('分钟', ['giờ', 'phút (khoảng thời gian)', 'rưỡi', 'sau'], 1, '分钟 fēnzhōng: phút.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('晚上', IMG('h-wanshang.webp', True), True, '晚上 wǎnshang: buổi tối.'),
        ltf('家', IMG('h-yiyuan.webp', True), False, 'Câu nghe là 家 (nhà); ảnh là 医院 (bệnh viện).'),
        ltf('菜', IMG('h-cai.webp', True), True, '菜 cài: rau, thức ăn.'),
        ltf('看', IMG('h-dianying.webp', True), False, 'Câu nghe là 看 (xem); ảnh là 电影 (phim).'),
        ltf('出租车', IMG('h-chuzuche.webp', m=M6), True, 'Ôn Bài 6 · 出租车 chūzūchē: xe taxi.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('liu', '我八点去医院上班。', 'Wǒ bā diǎn qù yīyuàn shàngbān.', [IMG('h-jia.webp', True), IMG('h-dianying.webp', True), IMG('h-yiyuan.webp', True)], 2, '医院: bệnh viện.'),
        lpic('bai', '下午我想去看电影。', 'Xiàwǔ wǒ xiǎng qù kàn diànyǐng.', [IMG('h-dianying.webp', True), IMG('h-cai.webp', True), IMG('h-shangke.webp', True)], 0, '看电影: xem phim.'),
        lpic('wyx', '你去店里买些菜吧。', 'Nǐ qù diàn li mǎi xiē cài ba.', [IMG('h-niunai.webp', m=M6), IMG('h-cai.webp', True), IMG('h-wanshang.webp', True)], 1, '菜: rau, thức ăn.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([('an', '现在几点？', 'Xiànzài jǐ diǎn?'), ('bai', '现在九点半。', 'Xiànzài jiǔ diǎn bàn.')],
            ['现在九点。', '现在九点半。', '现在十点半。'], ['Xiànzài jiǔ diǎn.', 'Xiànzài jiǔ diǎn bàn.', 'Xiànzài shí diǎn bàn.'], 1, '九点半 = 9:30.'),
        ldq([('li', '明天下午你有课吗？', 'Míngtiān xiàwǔ nǐ yǒu kè ma?'), ('bai', '有，我下午两点上课，四点下课。', 'Yǒu, wǒ xiàwǔ liǎng diǎn shàngkè, sì diǎn xiàkè.')],
            ['她明天下午没有课。', '她下午四点上课。', '她下午四点下课。'], ['Tā míngtiān xiàwǔ méiyǒu kè.', 'Tā xiàwǔ sì diǎn shàngkè.', 'Tā xiàwǔ sì diǎn xiàkè.'], 2,
            '两点上课，四点下课.'),
        ldq([('wyx', '喂，你在哪儿呢？', 'Wèi, nǐ zài nǎr ne?'), ('liu', '我在超市里呢，我想买些牛奶。', 'Wǒ zài chāoshì li ne, wǒ xiǎng mǎi xiē niúnǎi.')],
            ['他在家里。', '他在超市里。', '他在医院。'], ['Tā zài jiā li.', 'Tā zài chāoshì li.', 'Tā zài yīyuàn.'], 1, '我在超市里呢.'),
        ldq([('an', '我们几点去看电影？', 'Wǒmen jǐ diǎn qù kàn diànyǐng?'), ('bai', '晚上七点吧，我们坐出租车去。', 'Wǎnshang qī diǎn ba, wǒmen zuò chūzūchē qù.')],
            ['她们晚上七点去看电影。', '她们七点去吃晚饭。', '她们坐出租车去医院。'], ['Tāmen wǎnshang qī diǎn qù kàn diànyǐng.', 'Tāmen qī diǎn qù chī wǎnfàn.', 'Tāmen zuò chūzūchē qù yīyuàn.'],
            0, '晚上七点 + 看电影; 坐出租车去 (Bài 6).')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['现在', '半', '吧', '呢', '后'],
             tts=[dict(s='an', t='现在几点？', p='Xiànzài jǐ diǎn?', gap='现在'),
                  dict(s='bai', t='八点半。', p='Bā diǎn bàn.', gap='半'),
                  dict(s='an', t='我们九点去超市吧。', p='Wǒmen jiǔ diǎn qù chāoshì ba.', gap='吧'),
                  dict(s='bai', t='我九点还有课呢。', p='Wǒ jiǔ diǎn hái yǒu kè ne.', gap='呢'),
                  dict(s='an', t='好的，下课后见。', p='Hǎo de, xiàkè hòu jiàn.', gap='后')],
             ex={'现在': '现在几点: bây giờ mấy giờ', '半': '八点半: 8:30', '吧': '……吧: đề nghị', '呢': '……呢: xác nhận', '后': '下课后: sau khi tan học'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['bai', 'an', 'li', 'wyx', 'liu'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('现在几点？', 'Xiànzài jǐ diǎn?', 'Bây giờ là mấy giờ?', K('k1-1')),
        say('我上午十点十分有课。', 'Wǒ shàngwǔ shí diǎn shí fēn yǒu kè.', 'Mình có tiết lúc 10 giờ 10 sáng.', K('k1-3')),
        say('我不想去，下午还有事。', 'Wǒ bù xiǎng qù, xiàwǔ hái yǒu shì.', 'Mình không muốn đi, chiều nay còn có việc.', K('k2-2')),
        say('我在家里呢。', 'Wǒ zài jiā li ne.', 'Anh đang ở nhà.', K('k3-2')),
        say('我晚上六点半下班。', 'Wǒ wǎnshang liù diǎn bàn xiàbān.', 'Em tan làm lúc 6 rưỡi tối.', K('k3-3')),
        say('我八点去医院上班。', 'Wǒ bā diǎn qù yīyuàn shàngbān.', '8 giờ anh đến bệnh viện làm việc.', K('k3-4')),
        say('好，我十分钟后去。', 'Hǎo, wǒ shí fēnzhōng hòu qù.', 'Ừ, 10 phút nữa anh đi.', K('k3-6'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình (nói thật về em).', 'items': [
        chat('现在几点？', 'Xiànzài jǐ diǎn?', '现在八点半。', 'Xiànzài bā diǎn bàn.', ['现在', '点'], ['现在八点半', '现在九点'], 'Trả lời: 现在 + giờ。'),
        chat('你几点上课？', 'Nǐ jǐ diǎn shàngkè?', '我上午八点上课。', 'Wǒ shàngwǔ bā diǎn shàngkè.', ['我', '上午', '下午', '晚上'], ['我上午八点上课', '我下午两点上课'],
             'Trả lời: 我 + thời gian + 上课。'),
        chat('你在哪儿呢？', 'Nǐ zài nǎr ne?', '我在家里呢。', 'Wǒ zài jiā li ne.', ['我在', '在'], ['我在家里呢', '我在超市里呢'], 'Trả lời: 我在 + nơi chốn + 呢。'),
        chat('我们明天去看电影吧？', 'Wǒmen míngtiān qù kàn diànyǐng ba?', '好的，我们明天下午见吧。', 'Hǎo de, wǒmen míngtiān xiàwǔ jiàn ba.', ['好的', '好', '对不起', '我'],
             ['好的', '对不起，我明天有事'], 'Đồng ý: 好的…… / từ chối: 对不起，我……有事。'),
        dict(q='Ôn Bài 6', **chat('你想吃什么？', 'Nǐ xiǎng chī shénme?', '我想吃米饭。', 'Wǒ xiǎng chī mǐfàn.', ['我想吃', '想吃'], ['我想吃米饭', '我想吃包子'], 'Ôn Bài 6: 我想吃 + món ăn。'))]},
    {'t': 'Phần 3 · Nhìn ảnh, nói giờ', 'items': [
        dict(type='picsay', pic=IMG('mt-2.webp', True), model='现在上午十点十分。', mp='Xiànzài shàngwǔ shí diǎn shí fēn.', keys=[['十点'], ['十分']],
             tts=[L('yy', '现在上午十点十分。', 'Xiànzài shàngwǔ shí diǎn shí fēn.')]),
        dict(type='picsay', pic=IMG('mt-3.webp', True), model='现在晚上九点。', mp='Xiànzài wǎnshang jiǔ diǎn.', keys=[['九点']],
             tts=[L('yy', '现在晚上九点。', 'Xiànzài wǎnshang jiǔ diǎn.')]),
        dict(type='picsay', pic=IMG('mt-4.webp', True), model='现在下午两点。', mp='Xiànzài xiàwǔ liǎng diǎn.', keys=[['两点']],
             tts=[L('yy', '现在下午两点。', 'Xiànzài xiàwǔ liǎng diǎn.')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('我是王一雪，我在医院工作。', 'Wǒ shì Wáng Yīxuě, wǒ zài yīyuàn gōngzuò.', 'Tôi là Vương Nhất Tuyết, tôi làm việc ở bệnh viện.'),
       ('我早上八点上班，晚上六点半下班。', 'Wǒ zǎoshang bā diǎn shàngbān, wǎnshang liù diǎn bàn xiàbān.', 'Tôi đi làm lúc 8 giờ sáng, tan làm lúc 6 rưỡi tối.'),
       ('我女儿是学生，她上午八点上课。', 'Wǒ nǚ\'ér shì xuésheng, tā shàngwǔ bā diǎn shàngkè.', 'Con gái tôi là học sinh, buổi sáng 8 giờ vào học.'),
       ('她下午四点半下课。', 'Tā xiàwǔ sì diǎn bàn xiàkè.', 'Chiều 4 rưỡi cháu tan học.'),
       ('下课后，她在家里看书。', 'Xiàkè hòu, tā zài jiā li kàn shū.', 'Tan học xong, cháu ở nhà đọc sách.'),
       ('我先生下午去店里买菜，', 'Wǒ xiānsheng xiàwǔ qù diàn li mǎi cài,', 'Chiều chồng tôi ra cửa hàng mua thức ăn,'),
       ('晚上七点，我们在家里吃晚饭。', 'Wǎnshang qī diǎn, wǒmen zài jiā li chī wǎnfàn.', '7 giờ tối, cả nhà ăn tối ở nhà.')]
PSG[4] = ('下课后，她在家里休息。', 'Xiàkè hòu, tā zài jiā li xiūxi.', 'Tan học xong, cháu nghỉ ngơi ở nhà.')
PSG[5] = ('我爸爸下午去店里买菜，', 'Wǒ bàba xiàwǔ qù diàn li mǎi cài,', 'Chiều bố tôi ra cửa hàng mua thức ăn,')
tang_thu = {'cast': ['wyx'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: xiànzài', ['现在', '下午', '晚上', '明天'], 0, '现在 xiànzài: bây giờ.'),
        mcq('Chữ Hán của: yīyuàn', ['电影院', '超市', '医院', '店里'], 2, '医院 yīyuàn: bệnh viện.'),
        mcq('Chữ Hán của: shàngbān', ['上课', '上班', '下班', '下课'], 1, '上班 shàngbān: đi làm.'),
        mcq('Chữ Hán của: fēnzhōng', ['分', '点', '半', '分钟'], 3, '分钟 fēnzhōng: phút.'),
        mcq('Phiên âm của 晚上', ['wǎnshang', 'wánshàng', 'wǎnshǎng', 'wānshang'], 0, '晚上 wǎnshang (上 đọc nhẹ).', zh='晚上', vi=True),
        mcq('Phiên âm của 家里', ['jiālǐ', 'jiā li', 'jiǎ li', 'jià lǐ'], 1, 'Sau 家, 里 đọc thanh nhẹ: jiā li.', zh='家里', vi=True),
        mcq('Phiên âm của 电影', ['diànyīng', 'diǎnyǐng', 'diànyǐng', 'tiànyǐng'], 2, '电影 diànyǐng.', zh='电影', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Bật/tắt phiên âm và nghĩa; nghe mẫu rồi tự đọc từng câu.', 'items': [
        dict(type='passage', title='我的一天', lines=[dict(s='wyx', t=t, p=p, vi=v) for t, p, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='王一雪在医院工作。', p='Wáng Yīxuě zài yīyuàn gōngzuò.', ans=True, ex='我在医院工作.'),
        dict(type='rtf', zh='王一雪晚上六点下班。', p='Wáng Yīxuě wǎnshang liù diǎn xiàbān.', ans=False, ex='六点半下班 — 6 rưỡi, không phải 6 giờ.'),
        dict(type='rtf', zh='她女儿下午四点半下课。', p='Tā nǚ\'ér xiàwǔ sì diǎn bàn xiàkè.', ans=True, ex='她下午四点半下课.'),
        dict(type='rtf', zh='她们晚上七点去超市买东西。', p='Tāmen wǎnshang qī diǎn qù chāoshì mǎi dōngxi.', ans=False, ex='晚上七点在家里吃晚饭.')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='王一雪几点上班？', p='Wáng Yīxuě jǐ diǎn shàngbān?', model='她早上八点上班。', mp='Tā zǎoshang bā diǎn shàngbān.', keys=[['八点']], ex='早上八点上班.'),
        dict(type='rq', zh='她女儿下课后在哪儿？', p='Tā nǚ\'ér xiàkè hòu zài nǎr?', model='她在家里。', mp='Tā zài jiā li.', keys=[['家']], ex='在家里休息.'),
        dict(type='rq', zh='谁去店里买菜？', p='Shéi qù diàn li mǎi cài?', model='她爸爸去店里买菜。', mp='Tā bàba qù diàn li mǎi cài.', keys=[['爸爸']], ex='我爸爸下午去店里买菜.')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['现在几点？', '现在九点半。'], ['你在哪儿呢？', '我在家里呢。'], ['我们明天见吧？', '好的，明天见。'], ['你怎么去医院？', '我坐出租车去。']],
             pp=[['Xiànzài jǐ diǎn?', 'Xiànzài jiǔ diǎn bàn.'], ['Nǐ zài nǎr ne?', 'Wǒ zài jiā li ne.'], ['Wǒmen míngtiān jiàn ba?', 'Hǎo de, míngtiān jiàn.'],
                 ['Nǐ zěnme qù yīyuàn?', 'Wǒ zuò chūzūchē qù.']],
             ex='几点 → giờ; 哪儿 → nơi chốn; ……吧 → đồng ý; 怎么 (Bài 6) → cách đi.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='点', p='diǎn', vi='giờ'), dict(type='stroke', ch='午', p='wǔ', vi='trưa (上午, 下午)'), dict(type='stroke', ch='见', p='jiàn', vi='gặp'),
        dict(type='stroke', ch='在', p='zài', vi='ở'), dict(type='stroke', ch='家', p='jiā', vi='nhà'), dict(type='stroke', ch='半', p='bàn', vi='rưỡi')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['上课', '她', '十点半', '上午'], '她上午十点半上课', '她上午十点半上课。', 'Tā shàngwǔ shí diǎn bàn shàngkè.', 'Thời gian đứng trước động từ.', alt=['上午她十点半上课']),
        order(['见', '下午', '我们', '吧'], '我们下午见吧', '我们下午见吧。', 'Wǒmen xiàwǔ jiàn ba.', '……吧: đề nghị.', alt=['下午我们见吧']),
        order(['家里', '在', '我', '呢'], '我在家里呢', '我在家里呢。', 'Wǒ zài jiā li ne.', '在 + nơi chốn + 呢.'),
        order(['去', '后', '我', '十分钟'], '我十分钟后去', '我十分钟后去。', 'Wǒ shí fēnzhōng hòu qù.', '十分钟后 đứng trước động từ.'),
        order(['买', '去', '我', '超市', '牛奶'], '我去超市买牛奶', '我去超市买牛奶。', 'Wǒ qù chāoshì mǎi niúnǎi.', 'Ôn Bài 6: câu liên động.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Bây giờ là mấy giờ?', '现在几点？', 'Xiànzài jǐ diǎn?', [['现在'], ['几点']], 'Hỏi giờ: 现在几点？'),
        tr('Tôi tan làm lúc 6 rưỡi tối.', '我晚上六点半下班。', 'Wǒ wǎnshang liù diǎn bàn xiàbān.', [['晚上'], ['六点半'], ['下班']], 'Thời gian đứng trước động từ.', forbid=['下班晚上']),
        tr('Chiều nay tôi còn có việc đấy.', '我下午还有事呢。', 'Wǒ xiàwǔ hái yǒu shì ne.', [['下午'], ['有事'], ['呢']], '……呢: xác nhận.'),
        tr('Chúng ta gặp nhau lúc 2 giờ chiều nhé.', '我们下午两点见吧。', 'Wǒmen xiàwǔ liǎng diǎn jiàn ba.', [['下午两点'], ['见'], ['吧']], '2 giờ: 两点.', forbid=['二点'])]},
    {'t': 'Phần 4 · Nhìn tranh viết câu (gõ chữ Hán)', 'items': [
        dict(type='picw', q='Nhìn đồng hồ, viết bây giờ là mấy giờ.', pic=IMG('mt-1.webp', True), model='现在七点二十分。', mp='Xiànzài qī diǎn èrshí fēn.', keys=[['七点'], ['二十']],
             ex='现在七点二十（分）。'),
        dict(type='picw', q='Nhìn tranh, viết một câu với 在……呢.', pic=IMG('h-jia.webp', True), model='我在家里呢。', mp='Wǒ zài jiā li ne.', keys=[['在'], ['家']],
             ex='Ví dụ: 我在家里呢。')]},
]}

# ===================== 温故 · ÔN CỐ (ôn Bài 6 + Bài 4–5 + nối với Bài 7) =====================
on_co = {'cast': ['bai', 'li', 'wyx', 'liu'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'k': 'Nghe hiểu từ vựng', 'go': 'Giảng Đường: thẻ Từ mới', 'items': [
        lw('上午', ['buổi sáng', 'buổi chiều', 'buổi trưa', 'buổi tối'], 0, '上午 shàngwǔ: buổi sáng.'),
        lw('事', ['tiết học', 'việc', 'phim', 'cửa hàng'], 1, '事 shì: việc (有事: có việc).'),
        lw('后', ['trước', 'trong', 'sau', 'nửa'], 2, '后 hòu: sau.'),
        lw('店', ['nhà', 'bệnh viện', 'siêu thị', 'cửa hàng'], 3, '店 diàn: cửa hàng.')]},
    {'t': 'Phần 2 · Ôn Bài 6: chọn từ đúng', 'k': 'Ôn Bài 6', 'go': 'Bài 6: Cẩm Nang', 'items': [
        mcq(None, ['想', '会', '是'], 0, '想 + V: muốn.', op=['xiǎng', 'huì', 'shì'], zh='我＿＿去超市买东西。', qp='Wǒ ＿＿ qù chāoshì mǎi dōngxi.'),
        mcq(None, ['什么', '怎么', '哪儿'], 1, '怎么 + V: bằng cách nào.', op=['shénme', 'zěnme', 'nǎr'], zh='你＿＿去医院？', qp='Nǐ ＿＿ qù yīyuàn?'),
        mcq(None, ['几', '多少', '什么'], 1, 'Hỏi số điện thoại: 多少.', op=['jǐ', 'duōshao', 'shénme'], zh='你的手机号是＿＿？', qp='Nǐ de shǒujīhào shì ＿＿?'),
        mcq('Câu nào đúng?', ['我坐出租车去超市。', '我去超市坐出租车。', '我出租车坐去超市。'], 0, 'Phương thức (坐出租车) trước 去.')]},
    {'t': 'Phần 3 · Ôn Bài 4–5', 'k': 'Ôn Bài 4–5', 'go': 'Bài 4, 5: Cẩm Nang', 'items': [
        mcq(None, ['号', '点', '岁'], 0, 'Ngày: 几号.', op=['hào', 'diǎn', 'suì'], zh='今天几月几＿＿？', qp='Jīntiān jǐ yuè jǐ ＿＿?'),
        mcq(None, ['不会', '会不', '没会'], 0, '不 đứng trước 会.', op=['bú huì', 'huì bù', 'méi huì'], zh='我＿＿做饭。', qp='Wǒ ＿＿ zuò fàn.'),
        mcq(None, ['几', '多', '个'], 0, 'Hỏi số người trong nhà: 几口人.', op=['jǐ', 'duō', 'gè'], zh='你家有＿＿口人？', qp='Nǐ jiā yǒu ＿＿ kǒu rén?')]},
    {'t': 'Phần 4 · Bài 7: chọn đúng', 'k': 'Ngữ pháp Bài 7', 'go': 'Cẩm Nang Bài 7', 'items': [
        mcq(None, ['吧', '呢', '吗'], 0, '……吧: đề nghị.', op=['ba', 'ne', 'ma'], zh='我们明天见＿＿。', qp='Wǒmen míngtiān jiàn ＿＿.'),
        mcq(None, ['吧', '呢', '吗'], 1, '在哪儿呢？', op=['ba', 'ne', 'ma'], zh='你在哪儿＿＿？', qp='Nǐ zài nǎr ＿＿?'),
        mcq('9:05 đọc là:', ['九点五', '九点零五分', '九零五点'], 1, 'Dưới 10 phút thêm 零: 九点零五（分）.', vi=True),
        mcq('Câu nào đúng?', ['她上课上午十点。', '她上午十点上课。', '上课她上午十点。'], 1, 'Thời gian đứng trước động từ.')]},
    {'t': 'Phần 5 · Nối các bài: sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['想', '晚上', '我', '看电影'], '晚上我想看电影', '晚上我想看电影。', 'Wǎnshang wǒ xiǎng kàn diànyǐng.', 'Thời gian + S + 想 + V.', alt=['我晚上想看电影']),
        order(['坐', '去', '我', '出租车', '医院'], '我坐出租车去医院', '我坐出租车去医院。', 'Wǒ zuò chūzūchē qù yīyuàn.', 'Bài 6 + Bài 7.'),
        order(['会', '妈妈', '饺子', '做'], '妈妈会做饺子', '妈妈会做饺子。', 'Māma huì zuò jiǎozi.', 'Ôn Bài 5: 会 + V.')]},
]}

# ===================== 科举 · KHOA CỬ (dạng HSK 3.0 cấp 1, trộn bài cũ) =====================
khoa_cu = {'cast': ['bai', 'an', 'li', 'wyx', 'liu'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('医院', IMG('h-yiyuan.webp', True), True, '医院 yīyuàn: bệnh viện.'),
        ltf('晚上', IMG('h-zaoshang.webp', True), False, 'Câu nghe là 晚上 (buổi tối); ảnh là buổi sáng.'),
        ltf('家', IMG('h-jia.webp', True), True, '家 jiā: nhà.'),
        ltf('菜', IMG('h-baozi.webp', m=M6), False, 'Câu nghe là 菜; ảnh là 包子 (Bài 6).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('li', '我想去看电影。', 'Wǒ xiǎng qù kàn diànyǐng.', [IMG('h-cai.webp', True), IMG('h-yiyuan.webp', True), IMG('h-dianying.webp', True)], 2, '看电影: xem phim.'),
        lpic('wyx', '我在家里呢。', 'Wǒ zài jiā li ne.', [IMG('h-jia.webp', True), IMG('h-shangke.webp', True), IMG('h-chaoshi.webp', m=M6)], 0, '家里: trong nhà.'),
        lpic('bai', '现在晚上九点。', 'Xiànzài wǎnshang jiǔ diǎn.', [IMG('mt-4.webp', True), IMG('mt-3.webp', True), IMG('mt-2.webp', True)], 1, '晚上九点: 9 giờ tối.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['早上八点四十。', '我在家里呢。', '好的。'], 0, '现在几点？→ 早上八点四十。', op=['Zǎoshang bā diǎn sìshí.', 'Wǒ zài jiā li ne.', 'Hǎo de.'], au=K('k1-1'), al='Nghe câu hỏi'),
        mcq(None, ['我坐出租车去。', '我在家里呢。', '四点半下课。'], 1, '你在哪儿呢？→ 我在家里呢。', op=['Wǒ zuò chūzūchē qù.', 'Wǒ zài jiā li ne.', 'Sì diǎn bàn xiàkè.'], au=K('k3-1'), al='Nghe câu hỏi'),
        mcq(None, ['我想买些牛奶。', '她的手机号是多少？', '我不想去，下午还有事。'], 2, 'Rủ đi xem phim → 我不想去，下午还有事。',
            op=['Wǒ xiǎng mǎi xiē niúnǎi.', 'Tā de shǒujīhào shì duōshao?', 'Wǒ bù xiǎng qù, xiàwǔ hái yǒu shì.'], au=K('k2-1'), al='Nghe câu hỏi'),
        mcq(None, ['坐出租车去。', '我想吃包子。', '十分钟。'], 0, 'Ôn Bài 6: 我们怎么去？→ 坐出租车去。', op=['Zuò chūzūchē qù.', 'Wǒ xiǎng chī bāozi.', 'Shí fēnzhōng.'],
            au=M6 + 'k3-5.mp3', al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['电影', '电话', '电脑'], 0, '电影 diànyǐng: phim.', op=['diànyǐng', 'diànhuà', 'diànnǎo'], pic=IMG('h-dianying.webp', True)),
        mcq('Chọn từ đúng với ảnh:', ['上班', '晚上', '早上'], 1, '晚上 wǎnshang: buổi tối.', op=['shàngbān', 'wǎnshang', 'zǎoshang'], pic=IMG('h-wanshang.webp', True)),
        mcq('Chọn từ đúng với ảnh:', ['米饭', '牛奶', '菜'], 2, '菜 cài: rau.', op=['mǐfàn', 'niúnǎi', 'cài'], pic=IMG('h-cai.webp', True))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['半', '分', '后'], 0, '六点半: 6:30.', op=['bàn', 'fēn', 'hòu'], zh='我晚上六点＿＿下班。', qp='Wǒ wǎnshang liù diǎn ＿＿ xiàbān.'),
        mcq(None, ['在', '有', '是'], 0, '在 + nơi chốn: ở.', op=['zài', 'yǒu', 'shì'], zh='妈妈＿＿医院工作。', qp='Māma ＿＿ yīyuàn gōngzuò.'),
        mcq(None, ['点', '分钟', '半'], 1, '十分钟后: 10 phút sau.', op=['diǎn', 'fēnzhōng', 'bàn'], zh='我十＿＿后去。', qp='Wǒ shí ＿＿ hòu qù.'),
        mcq(None, ['怎么', '想', '吧'], 1, 'Ôn Bài 6: 想 + V.', op=['zěnme', 'xiǎng', 'ba'], zh='晚上我＿＿去看电影。', qp='Wǎnshang wǒ ＿＿ qù kàn diànyǐng.')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['下午我想去电影院看电影，你去吗？', '我不想去，下午还有事。'], ['现在几点？', '早上八点四十。'], ['喂，你在哪儿呢？', '我在家里呢。'],
                                  ['你去店里买些菜吧。', '好，我十分钟后去。']],
             pp=[['Xiàwǔ wǒ xiǎng qù diànyǐngyuàn kàn diànyǐng, nǐ qù ma?', 'Wǒ bù xiǎng qù, xiàwǔ hái yǒu shì.'], ['Xiànzài jǐ diǎn?', 'Zǎoshang bā diǎn sìshí.'],
                 ['Wèi, nǐ zài nǎr ne?', 'Wǒ zài jiā li ne.'], ['Nǐ qù diàn li mǎi xiē cài ba.', 'Hǎo, wǒ shí fēnzhōng hòu qù.']],
             ex='Rủ → đồng ý / từ chối; 几点 → giờ; 哪儿 → nơi chốn; ……吧 → 好.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['上班', '我', '八点', '早上'], '我早上八点上班', '我早上八点上班。', 'Wǒ zǎoshang bā diǎn shàngbān.', 'Thời gian trước động từ.', alt=['早上我八点上班', '早上八点我上班']),
        order(['吧', '我们', '去', '看电影'], '我们去看电影吧', '我们去看电影吧。', 'Wǒmen qù kàn diànyǐng ba.', '……吧: đề nghị.'),
        tr('Bây giờ là 3 giờ rưỡi chiều.', '现在下午三点半。', 'Xiànzài xiàwǔ sān diǎn bàn.', [['下午'], ['三点半']], 'Buổi + giờ + 半.'),
        tr('Tôi đang ở bệnh viện.', '我在医院呢。', 'Wǒ zài yīyuàn ne.', [['在'], ['医院']], '在 + nơi chốn (+ 呢).'),
        dict(type='rq', zh='你几点下课？', p='Nǐ jǐ diǎn xiàkè?', model='我下午四点半下课。', mp='Wǒ xiàwǔ sì diǎn bàn xiàkè.', keys=[['点'], ['下课']], forbid=['几'],
             ex='Trả lời thật: 我 + thời gian + 下课。')]},
]}

data = {'lesson': '7', 'cast': cast, 'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                                              'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': on_co, 'khoa-cu': khoa_cu}}
bad = []
def chk(t):
    if isinstance(t, str) and re.search('[一-鿿]', t):
        b = kiem(re.sub(r'^\(Bài \d\) ', '', t).replace('……', ''), 8)
        if b: bad.append((t, b))
VOC = {v['h']: v['a'] for v in json.load(open(B + '7.json'))['vocab']}
VOC6 = {v['h']: v['a'] for v in json.load(open(B + '6.json'))['vocab']}
for h in data['halls'].values():
    for p in h.get('parts', []):
        for it in p['items']:
            for k in ('zh', 'model', 'w'): chk(it.get(k))
            for o in it.get('opts', []): chk(o)
            for x in it.get('tts', []): chk(x['t'])
            for x in it.get('lines', []): chk(x['t'])
            for pr in it.get('pairs', []): [chk(x) for x in pr]
            if isinstance(it.get('pic'), dict) and it['pic'].get('img'): assert os.path.exists(B + it['pic']['img']), it['pic']['img']
            for o in it.get('opts', []):
                if isinstance(o, dict): assert os.path.exists(B + o['img']), o['img']
            if it.get('au'): assert os.path.exists(B + it['au']), it['au']
            if it.get('type') in ('lw', 'ltf') and it['w'] not in VOC:  # từ bài cũ: dùng âm sách của bài đó
                it['au'] = VOC6[it['w']]
if bad: print('!! vượt từ đã học:', bad)
json.dump(data, open(B + 'skills-7.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
