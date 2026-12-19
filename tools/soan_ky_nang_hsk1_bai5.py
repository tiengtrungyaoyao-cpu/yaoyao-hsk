"""HSK 1 · Bài 5 (今天我休息): soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-1/skills-5.json.
Chỉ dùng từ đã học Bài 1–5 (+ số đếm) — tự kiểm bằng tools/tu_hsk1.py. Âm: âm thật của sách (w-*.mp3, k*-*.mp3) khi có;
câu mới đọc máy (tools/skills_audio.py) rồi kiểm ASR. Đáp án đúng đặt ở nhiều vị trí khác nhau.
Chạy: python3 tools/soan_ky_nang_hsk1_bai5.py && python3 tools/skills_audio.py content/hsk-1/skills-5.json && python3 tools/hz_data.py /tmp/hw/package"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-1/')
M = 'media/5/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'liu': {'img': 'content/hsk-1/' + M + 'av-liuming.webp', 'zh': '刘明', 'p': 'Liú Míng', 'vi': 'Lưu Minh', 'v': 'M'},
    'wyx': {'img': 'content/hsk-1/' + M + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'yang': {'img': 'content/hsk-1/' + M + 'av-yangtongle.webp', 'zh': '杨同乐', 'p': 'Yáng Tónglè', 'vi': 'Dương Đồng Lạc', 'v': 'M2'},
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
van_thanh = {'cast': ['liu', 'wyx', 'yang'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('今天', ['ngày mai', 'năm nay', 'hôm nay', 'tháng'], 2, '今天 jīntiān: hôm nay (今年 là năm nay).'),
        lw('休息', ['nghỉ, nghỉ ngơi', 'tan làm', 'nấu ăn', 'thích'], 0, '休息 xiūxi: nghỉ ngơi.'),
        lw('会', ['có', 'biết, có thể', 'làm, nấu', 'là'], 1, '会 huì: biết (làm gì).'),
        lw('下班', ['đi làm', 'nghỉ ngơi', 'công việc', 'tan làm'], 3, '下班 xiàbān: tan làm.'),
        lw('好看', ['ngon', 'tốt', 'đẹp', 'mới'], 2, '好看 hǎokàn: đẹp.'),
        lw('电脑', ['máy tính', 'điện thoại', 'sách', 'món ăn'], 0, '电脑 diànnǎo: máy tính.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('饺子', IMG('ws-jiaozi.webp', True), True, '饺子 jiǎozi: sủi cảo.'),
        ltf('电脑', IMG('h-xin.webp'), False, 'Câu nghe là 电脑 (máy tính); ảnh là sách.'),
        ltf('休息', IMG('ws-xiuxi.webp', True), True, '休息 xiūxi: nghỉ ngơi.'),
        ltf('面条儿', IMG('h-jiaozi.webp'), False, 'Câu nghe là 面条儿 (mì); ảnh là 饺子 (sủi cảo).'),
        ltf('做饭', IMG('ws-zuofan.webp', True), True, '做饭 zuò fàn: nấu ăn.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('wyx', '我会做面条儿。', 'Wǒ huì zuò miàntiáor.', [IMG('h-jiaozi.webp'), IMG('h-cai.webp'), IMG('h-miantiaor.webp')], 2, '面条儿 miàntiáor: mì.'),
        lpic('liu', '今天我休息。', 'Jīntiān wǒ xiūxi.', [IMG('ws-xiuxi.webp', True), IMG('h-xiaban.webp'), IMG('ws-diannao.webp', True)], 0, '休息: nghỉ ngơi.'),
        lpic('yang', '这是我的新电脑。', 'Zhè shì wǒ de xīn diànnǎo.', [IMG('h-xin.webp'), IMG('ws-diannao.webp', True), IMG('h-ta.webp')], 1, '电脑: máy tính.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([('wyx', '今天几号？', 'Jīntiān jǐ hào?'), ('liu', '今天十月一号，星期三。', 'Jīntiān shí yuè yī hào, xīngqīsān.')],
            ['今天十一号。', '今天星期三。', '今天星期日。'], ['Jīntiān shíyī hào.', 'Jīntiān xīngqīsān.', 'Jīntiān xīngqīrì.'], 1, '十月一号 (1/10), 星期三 (thứ Tư).'),
        ldq([('liu', '你会做饺子吗？', 'Nǐ huì zuò jiǎozi ma?'), ('yang', '我不会做饺子，我会做面条儿。', 'Wǒ bú huì zuò jiǎozi, wǒ huì zuò miàntiáor.')],
            ['杨同乐会做面条儿。', '杨同乐会做饺子。', '杨同乐不会做饭。'], ['Yáng Tónglè huì zuò miàntiáor.', 'Yáng Tónglè huì zuò jiǎozi.', 'Yáng Tónglè bú huì zuò fàn.'],
            0, '不会做饺子, 会做面条儿.'),
        ldq([('yang', '今天星期六，你休息吗？', 'Jīntiān xīngqīliù, nǐ xiūxi ma?'), ('wyx', '我不休息，我星期天休息。', 'Wǒ bù xiūxi, wǒ xīngqītiān xiūxi.')],
            ['王一雪今天休息。', '王一雪星期六休息。', '王一雪星期天休息。'], ['Wáng Yīxuě jīntiān xiūxi.', 'Wáng Yīxuě xīngqīliù xiūxi.', 'Wáng Yīxuě xīngqītiān xiūxi.'],
            2, 'Hôm nay thứ Bảy cô ấy không nghỉ; Chủ nhật mới nghỉ.'),
        ldq([('wyx', '这是你的电脑吗？', 'Zhè shì nǐ de diànnǎo ma?'), ('liu', '不是，这是我女儿的电脑。', "Bú shì, zhè shì wǒ nǚ'ér de diànnǎo.")],
            ['这是刘明的电脑。', '这是刘明女儿的电脑。', '这是王一雪的电脑。'], ['Zhè shì Liú Míng de diànnǎo.', "Zhè shì Liú Míng nǚ'ér de diànnǎo.", 'Zhè shì Wáng Yīxuě de diànnǎo.'],
            1, '我女儿的电脑: máy tính của con gái tôi.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['号', '星期', '会', '一些', '喜欢'],
             tts=[dict(s='yang', t='今天几号？', p='Jīntiān jǐ hào?', gap='号'),
                  dict(s='wyx', t='今天九月八号，星期日。', p='Jīntiān jiǔ yuè bā hào, xīngqīrì.', gap='星期'),
                  dict(s='yang', t='你会做饭吗？', p='Nǐ huì zuò fàn ma?', gap='会'),
                  dict(s='wyx', t='我会做一些菜。', p='Wǒ huì zuò yìxiē cài.', gap='一些'),
                  dict(s='yang', t='我很喜欢做饭。', p='Wǒ hěn xǐhuan zuò fàn.', gap='喜欢')],
             ex={'号': '几号: ngày mấy', '星期': '星期日: Chủ nhật', '会': '会 + V: biết làm gì', '一些': '一些 + danh từ: một vài', '喜欢': '喜欢 + V/N: thích'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['liu', 'wyx', 'yang'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('今天几号？', 'Jīntiān jǐ hào?', 'Hôm nay ngày mấy?', K('k1-1')),
        say('今天9月8号。', 'Jīntiān jiǔ yuè bā hào.', 'Hôm nay ngày 8 tháng 9.', K('k1-2')),
        say('星期日。今天我休息。', 'Xīngqīrì. Jīntiān wǒ xiūxi.', 'Chủ nhật. Hôm nay tôi được nghỉ.', K('k1-4')),
        say('你会做饭吗？', 'Nǐ huì zuò fàn ma?', 'Bạn có biết nấu ăn không?', K('k2-1')),
        say('你会做什么？', 'Nǐ huì zuò shénme?', 'Bạn biết nấu món gì?', K('k2-3')),
        say('这是你的新电脑吗？', 'Zhè shì nǐ de xīn diànnǎo ma?', 'Đây là máy tính mới của bạn à?', K('k3-3')),
        say('我也很喜欢它。', 'Wǒ yě hěn xǐhuan tā.', 'Tôi cũng rất thích nó.', K('k3-6'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình (nói thật về em).', 'items': [
        chat('今天几月几号？', 'Jīntiān jǐ yuè jǐ hào?', '今天十二月十九号。', "Jīntiān shí'èr yuè shíjiǔ hào.", ['今天'], ['今天十二月十九号', '今天十二月二十号'],
             'Trả lời: 今天 + … 月 + … 号。'),
        chat('今天星期几？', 'Jīntiān xīngqī jǐ?', '今天星期六。', 'Jīntiān xīngqīliù.', ['今天星期', '星期'], ['今天星期六', '今天星期五', '今天星期日'],
             'Trả lời: 今天星期 + số (日/天 cho Chủ nhật).'),
        chat('你会做饭吗？', 'Nǐ huì zuò fàn ma?', '我会做饭。/ 我不会做饭。', 'Wǒ huì zuò fàn. / Wǒ bú huì zuò fàn.', ['我会', '我不会', '会', '不会'], ['我会做饭', '我不会做饭'],
             'Biết: 我会做饭。Không biết: 我不会做饭。'),
        chat('你会做什么？', 'Nǐ huì zuò shénme?', '我会做面条儿。', 'Wǒ huì zuò miàntiáor.', ['我会做', '会做'], ['我会做面条儿', '我会做饺子', '我会做一些菜'],
             'Trả lời: 我会做 + món ăn。'),
        chat('星期天你休息吗？', 'Xīngqītiān nǐ xiūxi ma?', '我休息。/ 我不休息。', 'Wǒ xiūxi. / Wǒ bù xiūxi.', ['我休息', '我不休息', '休息'], ['我休息', '我不休息'],
             'Trả lời: 我休息。/ 我不休息。')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('mt-2.webp', True), model='杨同乐会做饭。', mp='Yáng Tónglè huì zuò fàn.', keys=[['会'], ['做饭', '做菜']],
             tts=[L('yy', '杨同乐会做饭。', 'Yáng Tónglè huì zuò fàn.')]),
        dict(type='picsay', pic=IMG('mt-1.webp', True), model='今天九月七号，星期日。', mp='Jīntiān jiǔ yuè qī hào, xīngqīrì.', keys=[['九月'], ['七号', '七日'], ['星期日', '星期天']],
             tts=[L('yy', '今天九月七号，星期日。', 'Jīntiān jiǔ yuè qī hào, xīngqīrì.')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('今天是十月五号，星期天。', 'Jīntiān shì shí yuè wǔ hào, xīngqītiān.', 'Hôm nay là Chủ nhật, ngày 5 tháng 10.'),
       ('我和姐姐今天休息。', 'Wǒ hé jiějie jīntiān xiūxi.', 'Hôm nay tôi và chị gái được nghỉ.'),
       ('我姐姐很会做饭。', 'Wǒ jiějie hěn huì zuò fàn.', 'Chị gái tôi nấu ăn rất giỏi.'),
       ('她会做面条儿，也会做饺子。', 'Tā huì zuò miàntiáor, yě huì zuò jiǎozi.', 'Chị ấy biết nấu mì, cũng biết làm sủi cảo.'),
       ('我不会做饺子，我会做一些菜。', 'Wǒ bú huì zuò jiǎozi, wǒ huì zuò yìxiē cài.', 'Tôi không biết làm sủi cảo, tôi biết nấu một vài món.'),
       ('她有一个新电脑，它真好看。', 'Tā yǒu yí gè xīn diànnǎo, tā zhēn hǎokàn.', 'Chị ấy có một chiếc máy tính mới, nó đẹp thật.'),
       ('我也很喜欢它。', 'Wǒ yě hěn xǐhuan tā.', 'Tôi cũng rất thích nó.')]
tang_thu = {'cast': ['wyx'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: xiūxi', ['休息', '下班', '喜欢', '星期'], 0, '休息 xiūxi: nghỉ ngơi.'),
        mcq('Chữ Hán của: jiǎozi', ['孩子', '面条儿', '饺子', '儿子'], 2, '饺子 jiǎozi: sủi cảo.'),
        mcq('Chữ Hán của: xǐhuan', ['休息', '喜欢', '好看', '下班'], 1, '喜欢 xǐhuan: thích.'),
        mcq('Chữ Hán của: diànnǎo', ['电脑', '今天', '一些', '星期'], 0, '电脑 diànnǎo: máy tính.'),
        mcq('Phiên âm của 星期天', ['xīngqītiān', 'xīngqìtiān', 'xìngqītiān', 'xīngqītián'], 0, '星 xīng, 期 qī, 天 tiān — đều thanh 1.', zh='星期天', vi=True),
        mcq('Phiên âm của 不会', ['bù huì', 'bú huì', 'bǔ huì', 'bū huì'], 1, '不 trước thanh 4 đọc bú.', zh='不会', vi=True),
        mcq('Phiên âm của 一些', ['yī xiē', 'yí xiē', 'yǐ xiē', 'yìxiē'], 3, '一 trước thanh 1 đọc yì: yìxiē.', zh='一些', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Bật/tắt phiên âm và nghĩa; nghe mẫu rồi tự đọc từng câu.', 'items': [
        dict(type='passage', title='我们的星期天', lines=[dict(s='wyx', t=t, p=p, vi=v, **({'au': K('k3-6')} if t == '我也很喜欢它。' else {})) for t, p, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='今天是星期六。', p='Jīntiān shì xīngqīliù.', ans=False, ex='今天是……星期天 — Chủ nhật, không phải thứ Bảy.'),
        dict(type='rtf', zh='“我”的姐姐会做饺子。', p='“Wǒ” de jiějie huì zuò jiǎozi.', ans=True, ex='她……也会做饺子.'),
        dict(type='rtf', zh='“我”会做饺子。', p='“Wǒ” huì zuò jiǎozi.', ans=False, ex='我不会做饺子.'),
        dict(type='rtf', zh='姐姐的电脑是新的。', p='Jiějie de diànnǎo shì xīn de.', ans=True, ex='姐姐有一个新电脑.')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='今天几月几号？', p='Jīntiān jǐ yuè jǐ hào?', model='今天十月五号。', mp='Jīntiān shí yuè wǔ hào.', keys=[['十月', '10月'], ['五号', '五日', '5号']], ex='今天是十月五号.'),
        dict(type='rq', zh='姐姐会做什么？', p='Jiějie huì zuò shénme?', model='她会做面条儿和饺子。', mp='Tā huì zuò miàntiáor hé jiǎozi.', keys=[['面条', '饺子']], ex='她会做面条儿，也会做饺子.'),
        dict(type='rq', zh='姐姐的新电脑好看吗？', p='Jiějie de xīn diànnǎo hǎokàn ma?', model='它真好看。', mp='Tā zhēn hǎokàn.', keys=[['好看']], ex='它真好看.')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['今天几号？', '今天八号。'], ['今天星期几？', '今天星期一。'], ['你会做饭吗？', '我不会。'], ['这是你的新电脑吗？', '是的。']],
             pp=[['Jīntiān jǐ hào?', 'Jīntiān bā hào.'], ['Jīntiān xīngqī jǐ?', 'Jīntiān xīngqīyī.'], ['Nǐ huì zuò fàn ma?', 'Wǒ bú huì.'], ['Zhè shì nǐ de xīn diànnǎo ma?', 'Shì de.']],
             ex='几号 → số + 号; 星期几 → 星期 + số; 会……吗 → 会/不会; 是……吗 → 是的.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='月', p='yuè', vi='tháng'), dict(type='stroke', ch='日', p='rì', vi='ngày'), dict(type='stroke', ch='休', p='xiū', vi='nghỉ (休息)'),
        dict(type='stroke', ch='会', p='huì', vi='biết'), dict(type='stroke', ch='菜', p='cài', vi='món ăn'), dict(type='stroke', ch='新', p='xīn', vi='mới')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['今天', '九月', '八号'], '今天九月八号', '今天九月八号。', 'Jīntiān jiǔ yuè bā hào.', 'Tháng trước, ngày sau.'),
        order(['会', '我', '做饭', '不'], '我不会做饭', '我不会做饭。', 'Wǒ bú huì zuò fàn.', '不 đứng trước 会.'),
        order(['做', '你', '什么', '会'], '你会做什么', '你会做什么？', 'Nǐ huì zuò shénme?', 'S + 会 + V + 什么？'),
        order(['它', '很喜欢', '我', '也'], '我也很喜欢它', '我也很喜欢它。', 'Wǒ yě hěn xǐhuan tā.', '也 + 很 + 喜欢 + tân ngữ.'),
        order(['星期天', '我', '休息'], '星期天我休息', '星期天我休息。', 'Xīngqītiān wǒ xiūxi.', 'Thời gian có thể đứng đầu câu hoặc sau chủ ngữ.', alt=['我星期天休息'])]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Hôm nay là thứ Hai.', '今天星期一。', 'Jīntiān xīngqīyī.', [['今天'], ['星期一']], 'Câu vị ngữ danh từ: 今天(是)星期一。'),
        tr('Hôm nay ngày 1 tháng 10.', '今天十月一号。', 'Jīntiān shí yuè yī hào.', [['今天'], ['十月', '10月'], ['一号', '1号', '一日', '1日']], 'Tháng trước, ngày sau.'),
        tr('Tôi không biết nấu ăn.', '我不会做饭。', 'Wǒ bú huì zuò fàn.', [['不会'], ['做饭']], '不 đứng trước 会.', forbid=['会不做']),
        tr('Máy tính của bạn đẹp thật!', '你的电脑真好看！', 'Nǐ de diànnǎo zhēn hǎokàn!', [['电脑'], ['真'], ['好看']], '真 + tính từ: thật là….')]},
]}

# ===================== 温故 · ÔN CỐ =====================
on_co = {'cast': ['liu', 'wyx', 'yang'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'k': 'Nghe hiểu từ vựng', 'go': 'Giảng Đường: thẻ Từ mới', 'items': [
        lw('月', ['ngày', 'tháng', 'tuần', 'năm'], 1, '月 yuè: tháng.'),
        lw('星期', ['tháng', 'hôm nay', 'thứ, tuần', 'ngày'], 2, '星期 xīngqī: thứ, tuần.'),
        lw('菜', ['món ăn, rau', 'mì', 'sủi cảo', 'cơm'], 0, '菜 cài: món ăn, rau.'),
        lw('新', ['đẹp', 'cũ', 'thật', 'mới'], 3, '新 xīn: mới.'),
        lw('它', ['anh ấy', 'nó (đồ vật, con vật)', 'cô ấy', 'bạn'], 1, '它 tā: nó (đồ vật, con vật).'),
        lw('一些', ['một cái', 'mấy', 'một vài', 'rất nhiều'], 2, '一些 yìxiē: một vài, một số.')]},
    {'t': 'Phần 2 · Biến điệu 不 và 一', 'k': 'Phiên âm, biến điệu', 'go': 'Giảng Đường: slide ngữ âm', 'items': [
        mcq('不是 đọc là:', ['bù shì', 'bú shì', 'bǔ shì'], 1, '不 + thanh 4 → bú.', zh='不是', vi=True),
        mcq('不忙 đọc là:', ['bù máng', 'bú máng', 'bū máng'], 0, '不 trước thanh 2 giữ nguyên bù.', zh='不忙', vi=True),
        mcq('一个 đọc là:', ['yī gè', 'yì gè', 'yí gè'], 2, '一 + thanh 4 → yí.', zh='一个', vi=True),
        mcq('一年 đọc là:', ['yì nián', 'yí nián', 'yī nián'], 0, '一 + thanh 2 → yì.', zh='一年', vi=True)]},
    {'t': 'Phần 3 · Ngày tháng', 'k': 'Cách nói ngày tháng', 'go': 'Cẩm Nang: 时间的表达', 'items': [
        mcq('“Thứ Tư” là:', ['星期四', '星期三', '星期五'], 1, '星期三: thứ Tư (星期 + 三).'),
        mcq('“Chủ nhật” là:', ['星期七', '星期一', '星期天'], 2, 'Chủ nhật: 星期天 / 星期日 (không nói 星期七).'),
        mcq('“Ngày 8 tháng 9” là:', ['九月八号', '八月九号', '八号九月'], 0, 'Tháng trước, ngày sau: 九月八号.'),
        mcq('Câu đúng thứ tự:', ['今天星期二，十月一号。', '今天十月一号，星期二。', '今天一号十月，星期二。'], 1, 'Tháng → ngày → thứ.')]},
    {'t': 'Phần 4 · Ngữ pháp: chọn từ đúng', 'k': 'Ngữ pháp', 'go': 'Cẩm Nang: 名词谓语句, 会', 'items': [
        mcq(None, ['不会', '会不', '没有'], 0, '不 đứng trước 会: 不会 + V.', op=['bú huì', 'huì bù', 'méiyǒu'], zh='我姐姐＿＿做饭。', qp='Wǒ jiějie ＿＿ zuò fàn.'),
        mcq(None, ['不', '没', '不是'], 2, 'Phủ định câu vị ngữ danh từ dùng 不是.', op=['bù', 'méi', 'bú shì'], zh='今天＿＿星期日。', qp='Jīntiān ＿＿ xīngqīrì.'),
        mcq(None, ['号', '岁', '口'], 0, 'Ngày: số + 号.', op=['hào', 'suì', 'kǒu'], zh='今天几＿＿？', qp='Jīntiān jǐ ＿＿?'),
        mcq(None, ['他', '她', '它'], 2, 'Đồ vật dùng 它.', op=['tā', 'tā', 'tā'], zh='这是我的电脑，我很喜欢＿＿。', qp='Zhè shì wǒ de diànnǎo, wǒ hěn xǐhuan ＿＿.'),
        mcq(None, ['很', '真', '会'], 1, '真 + tính từ: thật là….', op=['hěn', 'zhēn', 'huì'], zh='你的电脑＿＿好看！（đẹp thật!）', qp='Nǐ de diànnǎo ＿＿ hǎokàn!')]},
    {'t': 'Phần 5 · Ôn Bài 4: chọn đúng', 'k': 'Ôn Bài 4', 'go': 'Bài 4: Cẩm Nang', 'items': [
        mcq(None, ['没有', '不有', '不是'], 0, 'Phủ định của 有 là 没有.', op=['méiyǒu', 'bù yǒu', 'bú shì'], zh='我＿＿哥哥。', qp='Wǒ ＿＿ gēge.'),
        mcq(None, ['个', '口', '岁'], 1, 'Người trong nhà dùng 口.', op=['gè', 'kǒu', 'suì'], zh='我家有四＿＿人。', qp='Wǒ jiā yǒu sì ＿＿ rén.'),
        mcq(None, ['几岁', '多少', '多大'], 2, 'Người lớn hỏi 多大.', op=['jǐ suì', 'duōshao', 'duō dà'], zh='你妈妈今年＿＿？', qp='Nǐ māma jīnnián ＿＿?')]},
    {'t': 'Phần 6 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['星期三', '今天', '十月一号'], '今天十月一号星期三', '今天十月一号，星期三。', 'Jīntiān shí yuè yī hào, xīngqīsān.', 'Tháng → ngày → thứ.'),
        order(['会', '她', '饺子', '做'], '她会做饺子', '她会做饺子。', 'Tā huì zuò jiǎozi.', 'S + 会 + V + O.'),
        order(['好看', '真', '你的电脑'], '你的电脑真好看', '你的电脑真好看！', 'Nǐ de diànnǎo zhēn hǎokàn!', '真 + tính từ.'),
        order(['我', '两个', '有', '孩子'], '我有两个孩子', '我有两个孩子。', 'Wǒ yǒu liǎng gè háizi.', 'Ôn Bài 4: 有 + số + 个 + N.')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 1) =====================
khoa_cu = {'cast': ['liu', 'wyx', 'yang'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('电脑', IMG('ws-diannao.webp', True), True, '电脑 diànnǎo: máy tính.'),
        ltf('饺子', IMG('h-miantiaor.webp'), False, 'Câu nghe là 饺子 (sủi cảo); ảnh là 面条儿 (mì).'),
        ltf('喜欢', IMG('h-xihuan.webp'), True, '喜欢 xǐhuan: thích.'),
        ltf('休息', IMG('ws-zuofan.webp', True), False, 'Câu nghe là 休息 (nghỉ); ảnh là 做饭 (nấu ăn).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('yang', '我会做一些菜。', 'Wǒ huì zuò yìxiē cài.', [IMG('h-diannao.webp', True), IMG('h-cai.webp'), IMG('h-xiuxi.webp')], 1, '菜 cài: món ăn.'),
        lpic('wyx', '今天星期日。', 'Jīntiān xīngqīrì.', [IMG('h-xingqiri.webp'), IMG('ws-xingqiyi.webp', True), IMG('h-xiaban.webp')], 0, '星期日: Chủ nhật (SUNDAY).'),
        lpic('liu', '这是我的新电脑。', 'Zhè shì wǒ de xīn diànnǎo.', [IMG('h-jiaozi.webp'), IMG('h-xin.webp'), IMG('ws-diannao.webp', True)], 2, '电脑: máy tính.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['我会做。', '今天9月8号。', '下班。'], 1, '今天几号？→ 今天9月8号。', op=['Wǒ huì zuò.', 'Jīntiān jiǔ yuè bā hào.', 'Xiàbān.'], au=K('k1-1'), al='Nghe câu hỏi'),
        mcq(None, ['星期日。', '是的。', '我会做。'], 2, '你会做饭吗？→ 我会做。', op=['Xīngqīrì.', 'Shì de.', 'Wǒ huì zuò.'], au=K('k2-1'), al='Nghe câu hỏi'),
        mcq(None, ['星期日。', '9月8号。', '我会做面条儿。'], 0, '星期几？→ 星期日。', op=['Xīngqīrì.', 'Jiǔ yuè bā hào.', 'Wǒ huì zuò miàntiáor.'], au=K('k1-3'), al='Nghe câu hỏi'),
        mcq(None, ['今天我休息。', '是的，是我的新电脑。', '我会做一些菜。'], 1, '这是你的新电脑吗？→ 是的，是我的新电脑。',
            op=['Jīntiān wǒ xiūxi.', 'Shì de, shì wǒ de xīn diànnǎo.', 'Wǒ huì zuò yìxiē cài.'], au=K('k3-3'), al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['下班', '休息', '做饭'], 0, '下班 xiàbān: tan làm.', op=['xiàbān', 'xiūxi', 'zuò fàn'], pic=IMG('h-xiaban.webp')),
        mcq('Chọn từ đúng với ảnh:', ['菜', '饺子', '面条儿'], 2, '面条儿 miàntiáor: mì.', op=['cài', 'jiǎozi', 'miàntiáor'], pic=IMG('h-miantiaor.webp')),
        mcq('Chọn từ đúng với ảnh:', ['新', '它', '好看'], 1, '它 tā: nó (con chó).', op=['xīn', 'tā', 'hǎokàn'], pic=IMG('h-ta.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['几', '号', '星期'], 2, '星期 + 几: thứ mấy.', op=['jǐ', 'hào', 'xīngqī'], zh='今天＿＿几？', qp='Jīntiān ＿＿ jǐ?'),
        mcq(None, ['会', '是', '有'], 0, '会 + V: biết làm gì.', op=['huì', 'shì', 'yǒu'], zh='你＿＿做饺子吗？', qp='Nǐ ＿＿ zuò jiǎozi ma?'),
        mcq(None, ['一些', '一个', '几'], 0, '一些 + 菜: một vài món.', op=['yìxiē', 'yí gè', 'jǐ'], zh='我会做＿＿菜。', qp='Wǒ huì zuò ＿＿ cài.'),
        mcq(None, ['好看', '新', '喜欢'], 2, '很 + 喜欢 + O.', op=['hǎokàn', 'xīn', 'xǐhuan'], zh='我很＿＿做饭。', qp='Wǒ hěn ＿＿ zuò fàn.')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['今天几月几号？', '十月一号。'], ['你会做什么？', '我会做面条儿。'], ['同乐，下班吗？', '下班。'], ['你的电脑真好看！', '我也很喜欢它。']],
             pp=[['Jīntiān jǐ yuè jǐ hào?', 'Shí yuè yī hào.'], ['Nǐ huì zuò shénme?', 'Wǒ huì zuò miàntiáor.'], ['Tónglè, xiàbān ma?', 'Xiàbān.'],
                 ['Nǐ de diànnǎo zhēn hǎokàn!', 'Wǒ yě hěn xǐhuan tā.']],
             ex='几月几号 / 会做什么 / 下班吗 / khen → đáp.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['休息', '今天', '我'], '今天我休息', '今天我休息。', 'Jīntiān wǒ xiūxi.', 'Thời gian + chủ ngữ + động từ.', alt=['我今天休息']),
        order(['做', '会', '你', '饭吗'], '你会做饭吗', '你会做饭吗？', 'Nǐ huì zuò fàn ma?', 'S + 会 + V + 吗？'),
        tr('Hôm nay là Chủ nhật.', '今天星期天。', 'Jīntiān xīngqītiān.', [['今天'], ['星期天', '星期日']], 'Câu vị ngữ danh từ.'),
        tr('Mẹ tôi biết làm sủi cảo.', '我妈妈会做饺子。', 'Wǒ māma huì zuò jiǎozi.', [['妈妈'], ['会'], ['饺子']], 'S + 会 + V + O.'),
        dict(type='rq', zh='你会做饭吗？', p='Nǐ huì zuò fàn ma?', model='我会做饭。', mp='Wǒ huì zuò fàn.', keys=[['会']], forbid=['吗'], ex='Trả lời thật: 我会做饭。/ 我不会做饭。')]},
]}

data = {'lesson': '5', 'cast': cast, 'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                                              'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': on_co, 'khoa-cu': khoa_cu}}
bad = []
def chk(t):
    if isinstance(t, str) and re.search('[一-鿿]', t):
        b = kiem(t.replace('“我”', '我').replace('……', ''), 6)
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
if bad: print('!! vượt từ đã học:', bad)
json.dump(data, open(B + 'skills-5.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
