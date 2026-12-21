"""HSK 1 · Bài 6 (你的手机号是多少？): soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-1/skills-6.json.
Chỉ dùng từ đã học Bài 1–6 (+ số đếm) — tự kiểm bằng tools/tu_hsk1.py. Âm: âm thật của sách (w-*.mp3, k*-*.mp3) khi có;
câu mới đọc máy (tools/skills_audio.py) rồi kiểm ASR. Đáp án đúng đặt ở nhiều vị trí khác nhau.
Chạy: python3 tools/soan_ky_nang_hsk1_bai6.py && python3 tools/skills_audio.py content/hsk-1/skills-6.json && python3 tools/hz_data.py /tmp/hw/package"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-1/')
M = 'media/6/'; M5 = 'media/5/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'li': {'img': 'content/hsk-1/' + M + 'av-liwen.webp', 'zh': '李文', 'p': 'Lǐ Wén', 'vi': 'Lý Văn', 'v': 'M2'},
    'bai': {'img': 'content/hsk-1/' + M + 'av-baijiayue.webp', 'zh': '白家月', 'p': 'Bái Jiāyuè', 'vi': 'Bạch Gia Nguyệt', 'v': 'F2'},
    'chen': {'img': 'content/hsk-1/' + M + 'av-chentianzhong.webp', 'zh': '陈天中', 'p': 'Chén Tiānzhōng', 'vi': 'Trần Thiên Trung', 'v': 'M'},
    'wyx': {'img': 'content/hsk-1/' + M + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'liu': {'img': 'content/hsk-1/' + M + 'av-liuming.webp', 'zh': '刘明', 'p': 'Liú Míng', 'vi': 'Lưu Minh', 'v': 'M'},
    'xx': {'img': 'content/hsk-1/' + M + 'av-liuxiaoxue.webp', 'zh': '刘小雪', 'p': 'Liú Xiǎoxuě', 'vi': 'Lưu Tiểu Tuyết', 'v': 'F2'},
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
van_thanh = {'cast': ['bai', 'chen', 'li', 'wyx', 'liu'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('手机', ['máy tính', 'điện thoại di động', 'đồ đạc', 'siêu thị'], 1, '手机 shǒujī: điện thoại di động.'),
        lw('明天', ['hôm nay', 'năm nay', 'ngày mai', 'Chủ nhật'], 2, '明天 míngtiān: ngày mai.'),
        lw('买', ['mua', 'ăn', 'đi', 'ngồi'], 0, '买 mǎi: mua.'),
        lw('好吃', ['đẹp', 'rất', 'thích', 'ngon'], 3, '好吃 hǎochī: ngon (好看 là đẹp).'),
        lw('出租车', ['xe taxi', 'siêu thị', 'bánh bao', 'bữa tối'], 0, '出租车 chūzūchē: xe taxi.'),
        lw('怎么', ['ở đâu', 'cái gì', 'bằng cách nào', 'bao nhiêu'], 2, '怎么 zěnme: thế nào, bằng cách nào.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('牛奶', IMG('ws-niunai.webp', True), True, '牛奶 niúnǎi: sữa.'),
        ltf('米饭', IMG('h-baozi.webp'), False, 'Câu nghe là 米饭 (cơm); ảnh là 包子 (bánh bao).'),
        ltf('超市', IMG('ws-chaoshi.webp', True), True, '超市 chāoshì: siêu thị.'),
        ltf('电话', IMG('h-shouji.webp'), False, 'Câu nghe là 电话 (điện thoại bàn); ảnh là 手机 (điện thoại di động).'),
        ltf('晚饭', IMG('ws-wanfan.webp', True), True, '晚饭 wǎnfàn: bữa tối.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('bai', '我想买些牛奶。', 'Wǒ xiǎng mǎi xiē niúnǎi.', [IMG('h-mifan.webp'), IMG('ws-niunai.webp', True), IMG('h-shouji.webp')], 1, '牛奶: sữa.'),
        lpic('liu', '我们坐出租车去。', 'Wǒmen zuò chūzūchē qù.', [IMG('ws-chuzuche.webp', True), IMG('ws-chaoshi.webp', True), IMG('h-chi.webp')], 0, '出租车: xe taxi.'),
        lpic('wyx', '我想吃包子。', 'Wǒ xiǎng chī bāozi.', [IMG('h-niunai.webp'), IMG('h-mifan.webp'), IMG('h-baozi.webp')], 2, '包子: bánh bao.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([('chen', '明天你去哪儿？', 'Míngtiān nǐ qù nǎr?'), ('bai', '我想去超市买东西。', 'Wǒ xiǎng qù chāoshì mǎi dōngxi.')],
            ['她明天去老师家。', '她明天想去超市。', '她明天休息。'], ['Tā míngtiān qù lǎoshī jiā.', 'Tā míngtiān xiǎng qù chāoshì.', 'Tā míngtiān xiūxi.'], 1,
            '我想去超市买东西: cô ấy muốn đi siêu thị.'),
        ldq([('li', '你的手机号是多少？', 'Nǐ de shǒujīhào shì duōshao?'), ('bai', '我没有手机，这是我的电话号。', 'Wǒ méiyǒu shǒujī, zhè shì wǒ de diànhuàhào.')],
            ['她没有手机。', '她有两个手机。', '她没有电话。'], ['Tā méiyǒu shǒujī.', 'Tā yǒu liǎng gè shǒujī.', 'Tā méiyǒu diànhuà.'], 0, '我没有手机: không có điện thoại di động.'),
        ldq([('wyx', '你想吃什么？', 'Nǐ xiǎng chī shénme?'), ('liu', '我不想吃米饭，我想吃面条儿。', 'Wǒ bù xiǎng chī mǐfàn, wǒ xiǎng chī miàntiáor.')],
            ['他想吃米饭。', '他想吃包子。', '他想吃面条儿。'], ['Tā xiǎng chī mǐfàn.', 'Tā xiǎng chī bāozi.', 'Tā xiǎng chī miàntiáor.'], 2, '不想吃米饭, 想吃面条儿.'),
        ldq([('bai', '我们怎么去超市？', 'Wǒmen zěnme qù chāoshì?'), ('chen', '坐出租车去。', 'Zuò chūzūchē qù.')],
            ['他们坐出租车去超市。', '他们去超市买牛奶。', '他们不去超市。'], ['Tāmen zuò chūzūchē qù chāoshì.', 'Tāmen qù chāoshì mǎi niúnǎi.', 'Tāmen bú qù chāoshì.'],
            0, '坐出租车去: đi taxi.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['哪儿', '想', '些', '怎么', '坐'],
             tts=[dict(s='chen', t='明天你去哪儿？', p='Míngtiān nǐ qù nǎr?', gap='哪儿'),
                  dict(s='bai', t='我想去超市买东西。', p='Wǒ xiǎng qù chāoshì mǎi dōngxi.', gap='想'),
                  dict(s='chen', t='你想买什么？', p='Nǐ xiǎng mǎi shénme?'),
                  dict(s='bai', t='我想买些牛奶。', p='Wǒ xiǎng mǎi xiē niúnǎi.', gap='些'),
                  dict(s='chen', t='你怎么去？', p='Nǐ zěnme qù?', gap='怎么'),
                  dict(s='bai', t='我坐出租车去。', p='Wǒ zuò chūzūchē qù.', gap='坐')],
             ex={'哪儿': '去哪儿: đi đâu', '想': '想 + V: muốn làm gì', '些': '买些 + N: mua một ít', '怎么': '怎么 + V: bằng cách nào', '坐': '坐 + xe: đi bằng xe'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['bai', 'chen', 'li', 'wyx', 'liu'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('家月，你的手机号是多少？', 'Jiāyuè, nǐ de shǒujīhào shì duōshao?', 'Gia Nguyệt, số điện thoại di động của bạn là bao nhiêu?', K('k1-1')),
        say('家月，明天你去哪儿？', 'Jiāyuè, míngtiān nǐ qù nǎr?', 'Gia Nguyệt, ngày mai bạn đi đâu?', K('k2-1')),
        say('我想去超市买东西。', 'Wǒ xiǎng qù chāoshì mǎi dōngxi.', 'Mình muốn đi siêu thị mua đồ.', K('k2-2')),
        say('我想买些牛奶。', 'Wǒ xiǎng mǎi xiē niúnǎi.', 'Mình muốn mua ít sữa.', K('k2-4')),
        say('我还想去西安饭店。', "Wǒ hái xiǎng qù Xī'ān Fàndiàn.", 'Bố vẫn muốn đến nhà hàng Tây An.', K('k3-2')),
        say('好的。我们怎么去？', 'Hǎo de. Wǒmen zěnme qù?', 'Được thôi. Chúng ta đi thế nào?', K('k3-5')),
        say('坐出租车去。', 'Zuò chūzūchē qù.', 'Đi taxi.', K('k3-6'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình (nói thật về em).', 'items': [
        chat('明天你去哪儿？', 'Míngtiān nǐ qù nǎr?', '明天我去超市。', 'Míngtiān wǒ qù chāoshì.', ['明天我去', '我去', '我想去', '去'],
             ['明天我去超市', '明天我去老师家', '我想去超市'], 'Trả lời: (明天)我去 + nơi chốn。'),
        chat('你想吃什么？', 'Nǐ xiǎng chī shénme?', '我想吃包子。', 'Wǒ xiǎng chī bāozi.', ['我想吃', '想吃'], ['我想吃包子', '我想吃米饭', '我想吃面条儿', '我想吃饺子'],
             'Trả lời: 我想吃 + món ăn。'),
        chat('你去超市买什么？', 'Nǐ qù chāoshì mǎi shénme?', '我想买些牛奶。', 'Wǒ xiǎng mǎi xiē niúnǎi.', ['我想买', '我买', '买'], ['我想买些牛奶', '我想买一些东西', '我买牛奶'],
             'Trả lời: 我想买 + đồ vật。'),
        chat('你怎么去超市？', 'Nǐ zěnme qù chāoshì?', '我坐出租车去。', 'Wǒ zuò chūzūchē qù.', ['我坐', '坐'], ['我坐出租车去', '坐出租车去'],
             'Trả lời: 我坐 + xe + 去。'),
        chat('你想不想去中国？', 'Nǐ xiǎng bu xiǎng qù Zhōngguó?', '我想去中国。/ 我不想去。', 'Wǒ xiǎng qù Zhōngguó. / Wǒ bù xiǎng qù.', ['我想', '我不想', '想', '不想'],
             ['我想去中国', '我不想去'], 'Trả lời: 我想去。/ 我不想去。')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('mt-2.webp', True), model='我想去超市买东西。', mp='Wǒ xiǎng qù chāoshì mǎi dōngxi.', keys=[['超市'], ['买']],
             tts=[L('yy', '我想去超市买东西。', 'Wǒ xiǎng qù chāoshì mǎi dōngxi.')]),
        dict(type='picsay', pic=IMG('mt-3.webp', True), model='王一雪坐出租车去超市。', mp='Wáng Yīxuě zuò chūzūchē qù chāoshì.', keys=[['坐'], ['出租车']],
             tts=[L('yy', '王一雪坐出租车去超市。', 'Wáng Yīxuě zuò chūzūchē qù chāoshì.')]),
        dict(type='picsay', pic=IMG('mt-4.webp', True), model='这些包子非常好吃。', mp='Zhèxiē bāozi fēicháng hǎochī.', keys=[['包子'], ['好吃']],
             tts=[L('yy', '这些包子非常好吃。', 'Zhèxiē bāozi fēicháng hǎochī.')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('明天是星期六，我和姐姐休息。', 'Míngtiān shì xīngqīliù, wǒ hé jiějie xiūxi.', 'Ngày mai là thứ Bảy, tôi và chị gái được nghỉ.'),
       ('我们想去超市买东西。', 'Wǒmen xiǎng qù chāoshì mǎi dōngxi.', 'Chúng tôi muốn đi siêu thị mua đồ.'),
       ('姐姐想买些牛奶，我想买一个新手机。', 'Jiějie xiǎng mǎi xiē niúnǎi, wǒ xiǎng mǎi yí gè xīn shǒujī.', 'Chị gái muốn mua ít sữa, tôi muốn mua một chiếc điện thoại mới.'),
       ('我们坐出租车去超市。', 'Wǒmen zuò chūzūchē qù chāoshì.', 'Chúng tôi đi taxi đến siêu thị.'),
       ('超市那边是西安饭店，', "Chāoshì nàbiān shì Xī'ān Fàndiàn,", 'Bên kia siêu thị là nhà hàng Tây An,'),
       ('那边的包子非常好吃。', 'Nàbiān de bāozi fēicháng hǎochī.', 'bánh bao ở đó rất ngon.'),
       ('姐姐想吃包子，我不想吃包子，我想吃米饭。', 'Jiějie xiǎng chī bāozi, wǒ bù xiǎng chī bāozi, wǒ xiǎng chī mǐfàn.', 'Chị muốn ăn bánh bao, tôi không muốn ăn bánh bao, tôi muốn ăn cơm.')]
tang_thu = {'cast': ['bai'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: shǒujī', ['手机', '电话', '电脑', '东西'], 0, '手机 shǒujī: điện thoại di động.'),
        mcq('Chữ Hán của: chāoshì', ['出租车', '晚饭', '超市', '米饭'], 2, '超市 chāoshì: siêu thị.'),
        mcq('Chữ Hán của: zěnme', ['什么', '怎么', '多少', '哪儿'], 1, '怎么 zěnme: bằng cách nào.'),
        mcq('Chữ Hán của: niúnǎi', ['包子', '面条儿', '饺子', '牛奶'], 3, '牛奶 niúnǎi: sữa.'),
        mcq('Phiên âm của 哪儿', ['nǎ ér', 'nǎr', 'nàr', 'nǎér'], 1, '儿化: 哪儿 nǎr.', zh='哪儿', vi=True),
        mcq('Phiên âm của 东西', ['dōngxi', 'dòngxī', 'dōngxǐ', 'dóngxi'], 0, '东西 dōngxi (đồ đạc), 西 đọc nhẹ.', zh='东西', vi=True),
        mcq('Phiên âm của 西安', ['Xīān', 'Xiān', "Xī'ān", "Xí'ān"], 2, "Dấu cách âm: Xī'ān.", zh='西安', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Bật/tắt phiên âm và nghĩa; nghe mẫu rồi tự đọc từng câu.', 'items': [
        dict(type='passage', title='我们的星期六', lines=[dict(s='bai', t=t, p=p, vi=v) for t, p, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='明天是星期天。', p='Míngtiān shì xīngqītiān.', ans=False, ex='明天是星期六 — thứ Bảy, không phải Chủ nhật.'),
        dict(type='rtf', zh='姐姐想买牛奶。', p='Jiějie xiǎng mǎi niúnǎi.', ans=True, ex='姐姐想买些牛奶.'),
        dict(type='rtf', zh='她们坐出租车去超市。', p='Tāmen zuò chūzūchē qù chāoshì.', ans=True, ex='我们坐出租车去超市.'),
        dict(type='rtf', zh='“我”想吃包子。', p='“Wǒ” xiǎng chī bāozi.', ans=False, ex='我不想吃包子，我想吃米饭.')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='“我”想买什么？', p='“Wǒ” xiǎng mǎi shénme?', model='我想买一个新手机。', mp='Wǒ xiǎng mǎi yí gè xīn shǒujī.', keys=[['手机']], ex='我想买一个新手机.'),
        dict(type='rq', zh='她们怎么去超市？', p='Tāmen zěnme qù chāoshì?', model='她们坐出租车去。', mp='Tāmen zuò chūzūchē qù.', keys=[['出租车']], ex='坐出租车去.'),
        dict(type='rq', zh='那边的什么非常好吃？', p='Nàbiān de shénme fēicháng hǎochī?', model='那边的包子非常好吃。', mp='Nàbiān de bāozi fēicháng hǎochī.', keys=[['包子']], ex='那边的包子非常好吃.')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['你的手机号是多少？', '13552721160。'], ['明天你去哪儿？', '我去超市。'], ['你想吃什么？', '我想吃米饭。'], ['我们怎么去？', '坐出租车去。']],
             pp=[['Nǐ de shǒujīhào shì duōshao?', 'Yāo sān wǔ wǔ èr qī èr yāo yāo liù líng.'], ['Míngtiān nǐ qù nǎr?', 'Wǒ qù chāoshì.'],
                 ['Nǐ xiǎng chī shénme?', 'Wǒ xiǎng chī mǐfàn.'], ['Wǒmen zěnme qù?', 'Zuò chūzūchē qù.']],
             ex='多少 → số; 哪儿 → nơi chốn; 什么 → đồ vật/món; 怎么 → cách thức.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='手', p='shǒu', vi='tay (手机)'), dict(type='stroke', ch='去', p='qù', vi='đi'), dict(type='stroke', ch='买', p='mǎi', vi='mua'),
        dict(type='stroke', ch='吃', p='chī', vi='ăn'), dict(type='stroke', ch='牛', p='niú', vi='bò (牛奶)'), dict(type='stroke', ch='坐', p='zuò', vi='ngồi, đi (xe)')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['去', '你', '哪儿', '明天'], '明天你去哪儿', '明天你去哪儿？', 'Míngtiān nǐ qù nǎr?', 'Thời gian đứng đầu câu hoặc sau chủ ngữ.', alt=['你明天去哪儿']),
        order(['买', '想', '我', '牛奶'], '我想买牛奶', '我想买牛奶。', 'Wǒ xiǎng mǎi niúnǎi.', 'S + 想 + V + O.'),
        order(['超市', '去', '买东西', '我们'], '我们去超市买东西', '我们去超市买东西。', 'Wǒmen qù chāoshì mǎi dōngxi.', 'Câu liên động: 去 + nơi + V + O.'),
        order(['去', '坐', '他', '出租车'], '他坐出租车去', '他坐出租车去。', 'Tā zuò chūzūchē qù.', 'Phương thức (坐出租车) đứng trước 去.'),
        order(['怎么', '去', '我们', '超市'], '我们怎么去超市', '我们怎么去超市？', 'Wǒmen zěnme qù chāoshì?', '怎么 đứng trước động từ.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Ngày mai bạn đi đâu?', '明天你去哪儿？', 'Míngtiān nǐ qù nǎr?', [['明天'], ['去'], ['哪儿']], 'Hỏi nơi chốn: 去哪儿.'),
        tr('Tôi không muốn ăn cơm.', '我不想吃米饭。', 'Wǒ bù xiǎng chī mǐfàn.', [['不想'], ['吃'], ['米饭']], '不 đứng trước 想.', forbid=['想不吃']),
        tr('Chúng tôi đi siêu thị mua sữa.', '我们去超市买牛奶。', 'Wǒmen qù chāoshì mǎi niúnǎi.', [['去超市'], ['买'], ['牛奶']], 'Câu liên động: đi đâu trước, làm gì sau.'),
        tr('Cô ấy đi taxi.', '她坐出租车去。', 'Tā zuò chūzūchē qù.', [['坐'], ['出租车']], '坐 + xe + 去.')]},
    {'t': 'Phần 4 · Nhìn tranh viết câu (gõ chữ Hán)', 'items': [
        dict(type='picw', q='Nhìn tranh, viết một câu dùng 想.', pic=IMG('mt-4.webp', True), model='我想吃包子。', mp='Wǒ xiǎng chī bāozi.', keys=[['想'], ['包子']],
             ex='Ví dụ: 我想吃包子。/ 这些包子非常好吃。'),
        dict(type='picw', q='Nhìn tranh, viết một câu liên động.', pic=IMG('mt-3.webp', True), model='她坐出租车去超市。', mp='Tā zuò chūzūchē qù chāoshì.',
             keys=[['坐'], ['出租车'], ['去']], ex='坐出租车 + 去 + nơi.')]},
]}

# ===================== 温故 · ÔN CỐ =====================
on_co = {'cast': ['bai', 'chen', 'wyx', 'liu'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'k': 'Nghe hiểu từ vựng', 'go': 'Giảng Đường: thẻ Từ mới', 'items': [
        lw('超市', ['siêu thị', 'nhà hàng', 'bữa tối', 'đồ đạc'], 0, '超市 chāoshì: siêu thị.'),
        lw('东西', ['phía Đông', 'đồ, đồ đạc', 'món ăn', 'sữa'], 1, '东西 dōngxi: đồ, đồ đạc.'),
        lw('非常', ['thật', 'cũng', 'rất, vô cùng', 'không'], 2, '非常 fēicháng: rất, vô cùng.'),
        lw('那边', ['chỗ nào', 'bên này', 'ở đây', 'bên kia'], 3, '那边 nàbiān: bên kia.'),
        lw('坐', ['làm', 'ngồi, đi (xe)', 'đi', 'ăn'], 1, '坐 zuò: ngồi, đi (xe) — khác 做 zuò (làm).'),
        lw('想', ['muốn', 'biết', 'thích', 'có'], 0, '想 xiǎng: muốn.')]},
    {'t': 'Phần 2 · Phiên âm: 儿化 và dấu cách âm', 'k': 'Phiên âm', 'go': 'Giảng Đường: slide ngữ âm', 'items': [
        mcq('这儿 đọc là:', ['zhè ér', 'zhèr', 'zhèér'], 1, '这 + 儿 → zhèr.', zh='这儿', vi=True),
        mcq('面条儿 đọc là:', ['miàntiáor', 'miàntiáo ér', 'miàntiào'], 0, '面条儿 miàntiáor.', zh='面条儿', vi=True),
        mcq('十二 viết phiên âm là:', ['shíèr', "shí'èr", 'shí-èr'], 1, "èr bắt đầu bằng e → thêm dấu cách âm: shí'èr.", zh='十二', vi=True),
        mcq('Số điện thoại 110 đọc là:', ['yī yī líng', 'yāo yāo líng', 'yìbǎi yīshí'], 1, 'Số điện thoại đọc từng số, 1 đọc yāo.', zh='110', vi=True)]},
    {'t': 'Phần 3 · Ngữ pháp: chọn từ đúng', 'k': 'Ngữ pháp', 'go': 'Cẩm Nang: 想, 连动句, 怎么', 'items': [
        mcq(None, ['想不', '不想', '没想'], 1, '不 đứng trước 想: 不想 + V.', op=['xiǎng bù', 'bù xiǎng', 'méi xiǎng'], zh='我＿＿吃包子。', qp='Wǒ ＿＿ chī bāozi.'),
        mcq(None, ['怎么', '什么', '哪儿'], 0, '怎么 + V: hỏi cách thức.', op=['zěnme', 'shénme', 'nǎr'], zh='我们＿＿去？', qp='Wǒmen ＿＿ qù?'),
        mcq(None, ['多少', '几', '什么'], 0, 'Hỏi số điện thoại dùng 多少.', op=['duōshao', 'jǐ', 'shénme'], zh='你的手机号是＿＿？', qp='Nǐ de shǒujīhào shì ＿＿?'),
        mcq(None, ['做', '坐', '去'], 1, '坐 + xe: đi bằng xe.', op=['zuò', 'zuò', 'qù'], zh='我们＿＿出租车去。', qp='Wǒmen ＿＿ chūzūchē qù.'),
        mcq('Câu nào đúng?', ['我去买东西超市。', '我买东西去超市。', '我去超市买东西。'], 2, 'Đi đâu trước, làm gì sau: 去超市买东西.')]},
    {'t': 'Phần 4 · Ôn Bài 5: chọn đúng', 'k': 'Ôn Bài 5', 'go': 'Bài 5: Cẩm Nang', 'items': [
        mcq(None, ['不会', '会不', '没有'], 0, '不 đứng trước 会.', op=['bú huì', 'huì bù', 'méiyǒu'], zh='我姐姐＿＿做饭。', qp='Wǒ jiějie ＿＿ zuò fàn.'),
        mcq(None, ['号', '岁', '口'], 0, 'Ngày: số + 号.', op=['hào', 'suì', 'kǒu'], zh='今天几月几＿＿？', qp='Jīntiān jǐ yuè jǐ ＿＿?'),
        mcq('Câu đúng thứ tự:', ['今天星期二，十月一号。', '今天十月一号，星期二。', '今天一号十月，星期二。'], 1, 'Tháng → ngày → thứ.'),
        mcq(None, ['他', '她', '它'], 2, 'Đồ vật dùng 它.', op=['tā', 'tā', 'tā'], zh='这是我的新手机，我很喜欢＿＿。', qp='Zhè shì wǒ de xīn shǒujī, wǒ hěn xǐhuan ＿＿.')]},
    {'t': 'Phần 5 · Nối hai bài: sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['想', '星期天', '我', '休息'], '星期天我想休息', '星期天我想休息。', 'Xīngqītiān wǒ xiǎng xiūxi.', 'Thời gian + S + 想 + V.', alt=['我星期天想休息']),
        order(['会', '饺子', '妈妈', '做'], '妈妈会做饺子', '妈妈会做饺子。', 'Māma huì zuò jiǎozi.', 'S + 会 + V + O.'),
        order(['去', '想', '我', '超市买菜'], '我想去超市买菜', '我想去超市买菜。', 'Wǒ xiǎng qù chāoshì mǎi cài.', '想 + câu liên động.'),
        order(['好吃', '非常', '那边的包子'], '那边的包子非常好吃', '那边的包子非常好吃。', 'Nàbiān de bāozi fēicháng hǎochī.', '非常 + tính từ.')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 1) =====================
khoa_cu = {'cast': ['bai', 'chen', 'li', 'wyx', 'liu'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('手机', IMG('ws-shouji.webp', True), True, '手机 shǒujī: điện thoại di động.'),
        ltf('包子', IMG('h-mifan.webp'), False, 'Câu nghe là 包子 (bánh bao); ảnh là 米饭 (cơm).'),
        ltf('出租车', IMG('h-chuzuche.webp'), True, '出租车 chūzūchē: xe taxi.'),
        ltf('牛奶', IMG('ws-chaoshi.webp', True), False, 'Câu nghe là 牛奶 (sữa); ảnh là 超市 (siêu thị).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('wyx', '星期天我们去吃晚饭。', 'Xīngqītiān wǒmen qù chī wǎnfàn.', [IMG('ws-shouji.webp', True), IMG('ws-wanfan.webp', True), IMG('h-niunai.webp')], 1, '晚饭: bữa tối.'),
        lpic('chen', '这是我的新手机。', 'Zhè shì wǒ de xīn shǒujī.', [IMG('h-dianhua.webp'), IMG('h-baozi.webp'), IMG('h-shouji.webp')], 2, '手机: điện thoại di động.'),
        lpic('bai', '我想吃米饭。', 'Wǒ xiǎng chī mǐfàn.', [IMG('h-mifan.webp'), IMG('h-baozi.webp'), IMG('ws-niunai.webp', True)], 0, '米饭: cơm.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['好的。', '我想去超市买东西。', '坐出租车去。'], 1, '明天你去哪儿？→ 我想去超市买东西。', op=['Hǎo de.', 'Wǒ xiǎng qù chāoshì mǎi dōngxi.', 'Zuò chūzūchē qù.'],
            au=K('k2-1'), al='Nghe câu hỏi'),
        mcq(None, ['我想买些牛奶。', '星期天。', '我想吃包子。'], 0, '你去超市买什么？→ 我想买些牛奶。', op=['Wǒ xiǎng mǎi xiē niúnǎi.', 'Xīngqītiān.', 'Wǒ xiǎng chī bāozi.'],
            au=K('k2-3'), al='Nghe câu hỏi'),
        mcq(None, ['我想吃米饭。', '我们去西安饭店。', '坐出租车去。'], 2, '我们怎么去？→ 坐出租车去。', op=['Wǒ xiǎng chī mǐfàn.', "Wǒmen qù Xī'ān Fàndiàn.", 'Zuò chūzūchē qù.'],
            au=K('k3-5'), al='Nghe câu hỏi'),
        mcq(None, ['我的手机号是13552721160。', '我想去超市。', '好的。'], 0, '你的手机号是多少？→ 我的手机号是……',
            op=['Wǒ de shǒujīhào shì yāo sān wǔ wǔ èr qī èr yāo yāo liù líng.', 'Wǒ xiǎng qù chāoshì.', 'Hǎo de.'], au=K('k1-1'), al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['吃', '买', '坐'], 0, '吃 chī: ăn.', op=['chī', 'mǎi', 'zuò'], pic=IMG('h-chi.webp')),
        mcq('Chọn từ đúng với ảnh:', ['手机', '超市', '电话'], 2, '电话 diànhuà: điện thoại bàn.', op=['shǒujī', 'chāoshì', 'diànhuà'], pic=IMG('h-dianhua.webp')),
        mcq('Chọn từ đúng với ảnh:', ['晚饭', '牛奶', '包子'], 1, '牛奶 niúnǎi: sữa.', op=['wǎnfàn', 'niúnǎi', 'bāozi'], pic=IMG('h-niunai.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['哪儿', '怎么', '多少'], 0, '去 + 哪儿: đi đâu.', op=['nǎr', 'zěnme', 'duōshao'], zh='明天你去＿＿？', qp='Míngtiān nǐ qù ＿＿?'),
        mcq(None, ['坐', '吃', '想'], 2, '想 + V: muốn làm gì.', op=['zuò', 'chī', 'xiǎng'], zh='我＿＿去超市买东西。', qp='Wǒ ＿＿ qù chāoshì mǎi dōngxi.'),
        mcq(None, ['非常', '些', '个'], 1, '买些 + N: mua một ít.', op=['fēicháng', 'xiē', 'gè'], zh='我想买＿＿牛奶。', qp='Wǒ xiǎng mǎi ＿＿ niúnǎi.'),
        mcq(None, ['好看', '好吃', '喜欢'], 1, 'Đồ ăn ngon: 好吃.', op=['hǎokàn', 'hǎochī', 'xǐhuan'], zh='那边的包子非常＿＿。', qp='Nàbiān de bāozi fēicháng ＿＿.')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['星期天我们去哪儿吃晚饭？', '我还想去西安饭店。'], ['你去超市买什么？', '我想买些牛奶。'], ['我们怎么去？', '坐出租车去。'],
                                  ['家月，你的手机号是多少？', '我的手机号是601493190。']],
             pp=[['Xīngqītiān wǒmen qù nǎr chī wǎnfàn?', "Wǒ hái xiǎng qù Xī'ān Fàndiàn."], ['Nǐ qù chāoshì mǎi shénme?', 'Wǒ xiǎng mǎi xiē niúnǎi.'],
                 ['Wǒmen zěnme qù?', 'Zuò chūzūchē qù.'], ['Jiāyuè, nǐ de shǒujīhào shì duōshao?', 'Wǒ de shǒujīhào shì liù líng yāo sì jiǔ sān yāo jiǔ líng.']],
             ex='哪儿 → nơi chốn; 什么 → đồ vật; 怎么 → cách thức; 多少 → con số.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['买', '我们', '去', '超市', '东西'], '我们去超市买东西', '我们去超市买东西。', 'Wǒmen qù chāoshì mǎi dōngxi.', 'Câu liên động.'),
        order(['坐', '出租车', '我', '去'], '我坐出租车去', '我坐出租车去。', 'Wǒ zuò chūzūchē qù.', '坐 + xe + 去.'),
        tr('Tôi muốn ăn bánh bao.', '我想吃包子。', 'Wǒ xiǎng chī bāozi.', [['想'], ['吃'], ['包子']], 'S + 想 + V + O.'),
        tr('Ngày mai bạn đi đâu?', '明天你去哪儿？', 'Míngtiān nǐ qù nǎr?', [['明天'], ['去'], ['哪儿']], 'Hỏi nơi chốn.'),
        dict(type='rq', zh='你想吃什么？', p='Nǐ xiǎng chī shénme?', model='我想吃米饭。', mp='Wǒ xiǎng chī mǐfàn.', keys=[['想吃', '吃']], forbid=['什么'],
             ex='Trả lời thật: 我想吃 + món ăn。')]},
]}

data = {'lesson': '6', 'cast': cast, 'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                                              'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': on_co, 'khoa-cu': khoa_cu}}
bad = []
def chk(t):
    if isinstance(t, str) and re.search('[一-鿿]', t):
        b = kiem(t.replace('“我”', '我').replace('……', ''), 7)
        if b: bad.append((t, b))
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
            if it.get('type') == 'lw': assert os.path.exists(B + M + 'w-' + {'手机': 'shouji', '明天': 'mingtian', '买': 'mai', '好吃': 'haochi', '出租车': 'chuzuche', '怎么': 'zenme',
                                                                         '超市': 'chaoshi', '东西': 'dongxi', '非常': 'feichang', '那边': 'nabian', '坐': 'zuo', '想': 'xiang'}[it['w']] + '.mp3')
if bad: print('!! vượt từ đã học:', bad)
json.dump(data, open(B + 'skills-6.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
