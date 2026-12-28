"""HSK 2 · Bài 8 (虽然你忘了，但是我记得): các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-2/skills-8.json (khung soan_ky_nang_hsk2_bai6.py).
KHÔNG phiên âm (`noPy`); chỉ từ HSK 1 + HSK 2 Bài 1–8 (tu_hsk2.kiem chặn). Ôn Cố/Khoa Cử trộn kiến thức Bài 5–7 (cô chốt 21/12/2026); từ cũ dùng âm sách media/5–7.
Chạy: python3 tools/soan_ky_nang_hsk2_bai8.py && python3 tools/skills_audio.py content/hsk-2/skills-8.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
M = 'media/8/'
def IMG(f, alt=''): return dict(img=(f if f.startswith('media/') else M + f), alt=alt)
K = lambda f: M + f + '.mp3'
W5 = lambda f: 'media/5/w-' + f + '.mp3'
W6 = lambda f: 'media/6/w-' + f + '.mp3'
W7 = lambda f: 'media/7/w-' + f + '.mp3'
I7 = lambda f: IMG('media/7/' + f + '.webp')
AV = 'content/hsk-2/' + M

cast = {
    'wx': {'img': AV + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'lm': {'img': AV + 'av-liuming.webp', 'zh': '刘明', 'p': 'Liú Míng', 'vi': 'Lưu Minh', 'v': 'M2'},
    'yy': {'img': 'img/nv/yaoyao.webp', 'zh': '瑶瑶', 'p': 'Yáoyao', 'vi': 'YAOYAO', 'v': 'F2'},
}
L = lambda s, t: dict(s=s, t=t)


def lw(w, opts, ans, ex, au=None):
    d = dict(type='lw', w=w, opts=opts, ans=ans, ex=ex)
    if au: d['au'] = au
    return d
def ltf(w, pic, ans, ex): return dict(type='ltf', w=w, pic=pic, ans=ans, ex=ex)
def lpic(s, zh, opts, ans, ex): return dict(type='lpic', tts=[L(s, zh)], zh=zh, opts=opts, ans=ans, ex=ex)
def mcq(q, opts, ans, ex, zh=None, vi=False, pic=None, tts=None, al=None):
    d = dict(type='mcq', opts=opts, ans=ans, ex=ex)
    for k, v in (('q', q), ('zh', zh), ('pic', pic), ('tts', tts), ('al', al)):
        if v: d[k] = v
    if vi: d['vi'] = 1
    return d
def order(tiles, ans, as_, ex, alt=None):
    d = dict(type='order', tiles=tiles, ans=ans, ex=ex); d['as'] = as_
    if alt: d['alt'] = alt
    return d
def say(zh, vi, au): return dict(type='say', zh=zh, p='', vi=vi, au=au)
def chat(zh, model, prefix, acc, ex): return dict(type='chat', zh=zh, tts=[L('yy', zh)], model=model, prefix=prefix, acc=acc, ex=ex)
def tr(vi, model, keys, ex, forbid=None, pic=None):
    d = dict(type='picw', q=('Dịch sang tiếng Trung: ' + vi) if not pic else vi, model=model, keys=keys, ex=ex)
    if forbid: d['forbid'] = forbid
    if pic: d['pic'] = pic
    return d
def ldq(lines, opts, ans, ex): return dict(type='ldq', tts=lines, opts=opts, ans=ans, ex=ex)

# ===================== 闻声 · VẤN THANH (nghe) =====================
van_thanh = {'cast': ['wx', 'lm'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('记得', ['quên', 'nhớ', 'thấy, cảm thấy', 'quen biết'], 1, '记得: nhớ. (Trái nghĩa: 忘)'),
        lw('虽然', ['nhưng', 'vì vậy', 'mặc dù', 'bởi vì'], 2, '虽然: mặc dù, tuy.'),
        lw('手表', ['đồng hồ đeo tay', 'điện thoại', 'cặp sách', 'quà'], 0, '手表: đồng hồ đeo tay.'),
        lw('花', ['vẽ', 'gọi món', 'mua', 'tiêu, chi tiêu'], 3, '花 (huā): tiêu tiền, tốn thời gian.'),
        lw('有意思', ['ngại ngùng', 'hay, thú vị', 'có thời gian', 'vui vẻ'], 1, '有意思: hay, thú vị.'),
        lw('饭馆', ['nhà hàng, quán ăn', 'khách sạn', 'rạp chiếu phim', 'phòng học'], 0, '饭馆: nhà hàng, quán ăn.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('左边', IMG('h-youbian.webp'), False, 'Câu nghe là 左边 (bên trái); mũi tên trong ảnh chỉ sang phải.'),
        ltf('手表', IMG('h-shoubiao.webp'), True, '手表: đồng hồ đeo tay.'),
        ltf('饭馆', IMG('h-fanguan.webp'), True, '饭馆: nhà hàng.'),
        ltf('妻子', IMG('ws-zhangfu.webp'), False, 'Câu nghe là 妻子 (vợ); ảnh là một ông cụ.'),
        ltf('右边', IMG('h-you.webp'), True, '右边: bên phải.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('lm', '我们点几个菜吧。', [IMG('h-dian.webp'), IMG('nhom-k1.webp'), IMG('h-jide.webp')], 0, '点菜: gọi món.'),
        lpic('wx', '虽然很晚了，但是他还在学习。', [IMG('mt-1.webp'), IMG('h-youyisi.webp'), IMG('mt-2.webp')], 2, '还在学习: vẫn đang học.'),
        lpic('lm', '黑色的衣服比白色的更好看。', [IMG('mt-4.webp'), IMG('mt-3.webp'), IMG('nhom-k2.webp')], 1, '黑色的衣服 · 白色的衣服.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([L('wx', '这两条裤子怎么样？'), L('lm', '都不错，但是我觉得右边的更好看。')],
            ['刘明不喜欢这两条裤子。', '刘明觉得右边的更好看。', '刘明想买左边的。'], 1, '我觉得右边的更好看.'),
        ldq([L('lm', '今天你花了多少钱？'), L('wx', '不多，就花了一百块。')],
            ['王一雪花了一百块。', '王一雪没花钱。', '王一雪花了很多钱。'], 0, '就花了一百块.'),
        ldq([L('wx', '你怎么没去打篮球？'), L('lm', '虽然我很想去，但是今天没有时间。')],
            ['刘明去打篮球了。', '刘明不喜欢打篮球。', '刘明今天没有时间。'], 2, '虽然很想去，但是没有时间.'),
        ldq([L('lm', '今天比昨天还冷，你多穿点儿。'), L('wx', '好的，我穿那件红色的。')],
            ['昨天比今天冷。', '今天比昨天冷。', '今天不太冷。'], 1, '今天比昨天还冷.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['记得', '比', '更', '虽然', '饭馆'],
             tts=[dict(s='lm', t='你记得今天是几月几号吗？', gap='记得'),
                  dict(s='wx', t='啊，今天是我的生日！'),
                  dict(s='lm', t='虽然你忘了，但是我没忘。我们去饭馆吃饭吧。', gap='虽然'),
                  dict(s='wx', t='好啊！我想去学校左边的那家饭馆。', gap='饭馆'),
                  dict(s='lm', t='那家的菜比这家的好吃。', gap='比'),
                  dict(s='wx', t='是啊，那家的饺子更好吃！', gap='更')],
             ex={'记得': '你记得……吗？', '虽然': '虽然……，但是……', '饭馆': 'nhà hàng', '比': 'A 比 B + tính từ', '更': '更 + tính từ: càng…, … hơn'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['wx', 'lm'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('你看，这两块手表怎么样？', 'Anh nhìn này, hai chiếc đồng hồ này thế nào?', K('k1-1')),
        say('我也觉得左边的比右边的好看。', 'Anh cũng thấy chiếc bên trái đẹp hơn chiếc bên phải.', K('k1-4')),
        say('今天有不少电影，我们看个电影吧。', 'Hôm nay có rất nhiều phim, chúng ta đi xem phim nhé.', K('k2-1')),
        say('到网上买吧，网上买比在这里买便宜。', 'Mua trên mạng đi, mua trên mạng rẻ hơn mua ở đây.', K('k2-6')),
        say('怎么点这么多菜？', 'Sao anh gọi nhiều món thế?', K('k3-2')),
        say('虽然花了一些钱，但是我们过了一个快乐的生日。', 'Tuy tiêu một ít tiền, nhưng chúng ta đã đón một sinh nhật vui vẻ.', K('k3-7')),
        say('虽然妻子忘了今天是自己的生日，但是丈夫记得。', 'Mặc dù người vợ quên hôm nay là sinh nhật mình, nhưng người chồng vẫn nhớ.', K('k4-1'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [
        chat('你喜欢看什么电影？', '我喜欢看爱情片。', ['我喜欢看', '喜欢看', '我喜欢', '我不喜欢'], ['我喜欢看爱情片', '我喜欢看中国电影'], '我喜欢看 + loại phim。'),
        chat('今天比昨天热吗？', '今天比昨天热。/ 今天比昨天更热。', ['今天比昨天', '昨天比今天', '比昨天'], ['今天比昨天热', '今天比昨天冷', '今天比昨天更热'], '今天比昨天 + tính từ。'),
        chat('你记得妈妈的生日是几月几号吗？', '记得，妈妈的生日是八月二十号。', ['记得', '我记得', '妈妈的生日是', '不记得'], ['我记得', '妈妈的生日是八月二十号'], '记得，…… 是 ……月……号。'),
        chat('你喜欢喝红茶吗？', '喜欢，但是我觉得奶茶更好喝。', ['喜欢', '我喜欢', '不喜欢', '我不喜欢'], ['喜欢', '我喜欢喝红茶', '不喜欢'], '喜欢 / 不喜欢，但是……更好喝。'),
        chat('你昨天花了多少钱？', '我昨天花了一百块钱。', ['我昨天花了', '花了', '我花了', '没花钱'], ['我昨天花了一百块钱', '我昨天没花钱'], '花了 + số tiền。')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('nhom-k3.webp'), model='丈夫送给妻子一个生日礼物。', keys=[['礼物', '生日']], tts=[L('yy', '丈夫送给妻子一个生日礼物。')]),
        dict(type='picsay', pic=IMG('h-bi.webp'), model='左边的比右边的长。', keys=[['比'], ['长']], tts=[L('yy', '左边的比右边的长。')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('大家好！我是刘明。', 'Chào mọi người! Tôi là Lưu Minh.'),
       ('昨天是我妻子的生日，但是她自己忘了。', 'Hôm qua là sinh nhật vợ tôi, nhưng chính cô ấy lại quên.'),
       ('上午，我们去商场看手表。', 'Buổi sáng, chúng tôi đến trung tâm thương mại xem đồng hồ.'),
       ('她喜欢左边的那块，左边的比右边的更漂亮。', 'Cô ấy thích chiếc bên trái, chiếc bên trái còn đẹp hơn chiếc bên phải.'),
       ('下午，我们看了一个很有意思的爱情片。', 'Buổi chiều, chúng tôi xem một bộ phim tình cảm rất hay.'),
       ('晚上，我请她去饭馆吃饭，点了很多她爱吃的菜。', 'Buổi tối, tôi mời cô ấy đi nhà hàng ăn, gọi rất nhiều món cô ấy thích.'),
       ('虽然花了不少钱，但是我们都很快乐。', 'Tuy tốn khá nhiều tiền, nhưng cả hai chúng tôi đều rất vui.')]
tang_thu = {'cast': ['lm'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: suīrán', ['但是', '虽然', '所以', '因为'], 1, 'suīrán = 虽然.'),
        mcq('Chữ Hán của: zuǒbian', ['右边', '外边', '左边', '前边'], 2, 'zuǒbian = 左边.'),
        mcq('Chữ Hán của: jìde', ['记得', '觉得', '认识', '忘了'], 0, 'jìde = 记得.'),
        mcq('Chữ Hán của: qīzi', ['丈夫', '孩子', '桌子', '妻子'], 3, 'qīzi = 妻子.'),
        mcq('Phiên âm của 比', ['bǐ', 'bì', 'běi', 'pǐ'], 0, '比: bǐ.', zh='比', vi=True),
        mcq('Phiên âm của 饭馆', ['fànguǎn', 'fànguān', 'fǎnguǎn', 'fàndiàn'], 0, '饭馆: fànguǎn.', zh='饭馆', vi=True),
        mcq('Phiên âm của 有意思', ['yòu yìsi', 'yǒu yīsi', 'yǒu yìsi', 'yǒu yísi'], 2, '有意思: yǒu yìsi.', zh='有意思', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [
        dict(type='passage', title='妻子的生日', lines=[dict(s='lm', t=t, vi=v) for t, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='刘明忘了妻子的生日。', ans=False, ex='她自己忘了 — người quên là vợ.'),
        dict(type='rtf', zh='妻子喜欢左边的那块手表。', ans=True, ex='她喜欢左边的那块.'),
        dict(type='rtf', zh='他们看的电影很有意思。', ans=True, ex='我们看了一个很有意思的爱情片.'),
        dict(type='rtf', zh='他们晚上在家吃饭。', ans=False, ex='晚上，我请她去饭馆吃饭.')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='上午他们去哪儿看手表？', model='他们去商场看手表。', keys=[['商场']], ex='上午，我们去商场看手表。'),
        dict(type='rq', zh='下午他们做什么了？', model='他们看了一个爱情片。', keys=[['爱情片', '电影']], ex='下午，我们看了一个很有意思的爱情片。'),
        dict(type='rq', zh='左边的手表怎么样？', model='左边的比右边的更漂亮。', keys=[['漂亮', '好看']], ex='左边的比右边的更漂亮。')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['您好，现在点菜吗？', '点，就要这几个吧。'], ['你怎么在网上买东西？', '因为比商场便宜。'], ['坐在你右边的是谁？', '是我妹妹。'], ['那个电影怎么样？', '很有意思，你也去看看。']],
             ex='点菜吗 → 点; 在网上买 → 比商场便宜; 是谁 → 是我妹妹; 怎么样 → 很有意思.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='左', vi='trái'), dict(type='stroke', ch='右', vi='phải'), dict(type='stroke', ch='比', vi='so với'),
        dict(type='stroke', ch='记', vi='nhớ'), dict(type='stroke', ch='花', vi='tiêu'), dict(type='stroke', ch='饭', vi='cơm')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['比昨天', '冷', '今天', '更'], '今天比昨天更冷', '今天比昨天更冷。', 'A + 比 + B + 更 + tính từ.'),
        order(['但是', '虽然', '我记得', '你忘了'], '虽然你忘了但是我记得', '虽然你忘了，但是我记得。', '虽然 A，但是 B.'),
        order(['不少', '她', '钱', '花了'], '她花了不少钱', '她花了不少钱。', '花 + 了 + 不少钱.'),
        order(['去饭馆', '丈夫', '吃饭', '请妻子'], '丈夫请妻子去饭馆吃饭', '丈夫请妻子去饭馆吃饭。', 'A + 请 + B + làm gì.'),
        order(['是', '的', '我姐姐', '坐在左边'], '坐在左边的是我姐姐', '坐在左边的是我姐姐。', '坐在左边的 (人) + 是 + ….', alt=['我姐姐是坐在左边的'])]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Cái bên trái đắt hơn cái bên phải.', '左边的比右边的贵。', [['左边的比右边'], ['贵']], 'A 的 + 比 + B 的 + tính từ.', forbid=['很贵', '非常贵']),
        tr('Bộ phim này còn hay hơn bộ kia.', '这个电影比那个更有意思。', [['比那'], ['更', '还'], ['有意思', '好看']], 'A 比 B 更 + tính từ.'),
        tr('Tuy hơi đắt, nhưng rất đẹp.', '虽然有点儿贵，但是很好看。', [['虽然'], ['贵'], ['但是', '但'], ['好看', '漂亮']], '虽然……，但是…….'),
        tr('Tôi nhớ hôm nay là sinh nhật của bạn.', '我记得今天是你的生日。', [['记得'], ['生日']], '记得 + câu.')]},
    {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [
        tr('Nhìn tranh, viết một câu có “比”.', '左边的比右边的长。', [['比'], ['长']], 'A 比 B + 长.', pic=IMG('h-bi.webp')),
        tr('Nhìn tranh, viết một câu có “虽然……，但是……”.', '虽然很晚了，但是他还在学习。', [['虽然'], ['但是', '但']], '虽然 A，但是 B.', pic=IMG('mt-2.webp'))]},
]}

# ===================== 温故 · ÔN CỐ (Bài 5–7 + Bài 8) =====================
on_co = {'cast': ['wx', 'lm'], 'parts': [
    {'t': 'Phần 1 · Ôn Bài 6–7: nghe từ, chọn nghĩa', 'k': 'Từ vựng Bài 6–7', 'go': 'Cẩm Nang Bài 6, Bài 7', 'items': [
        lw('爱好', ['sở thích', 'thích ăn', 'thể thao', 'bắt đầu'], 0, '爱好: sở thích.', au=W7('aihao')),
        lw('游泳', ['chạy bộ', 'đá bóng', 'bơi', 'đánh bóng'], 2, '游泳: bơi.', au=W7('youyong')),
        lw('忘', ['nhớ', 'quên', 'mở ra', 'vẽ'], 1, '忘: quên. (Trái nghĩa: 记得)', au=W6('wang')),
        lw('礼物', ['bánh kem', 'khách sạn', 'trà sữa', 'quà'], 3, '礼物: quà.', au=W5('liwu')),
        lw('开始', ['bắt đầu', 'mở ra', 'kết thúc', 'chuẩn bị'], 0, '开始: bắt đầu.', au=W7('kaishi'))]},
    {'t': 'Phần 2 · Ôn Bài 5–7: ngữ pháp', 'k': 'Bổ ngữ, 地, 一……就……', 'go': 'Cẩm Nang Bài 5–7', 'items': [
        mcq(None, ['跑得不快', '不跑得快', '跑不得快'], 0, 'Bài 7: 不 đứng trước tính từ.', zh='我＿＿，你等等我吧。'),
        mcq(None, ['都', '也', '就'], 2, 'Bài 7: 一……就…….', zh='我一到家＿＿给你打电话。'),
        mcq(None, ['的', '地', '得'], 1, 'Bài 6: tính từ + 地 + động từ.', zh='她高兴＿＿打开了礼物。'),
        mcq('(Người nói đang ở trên lầu) Chọn từ đúng:', ['上来', '下来', '上去'], 0, 'Bài 5: hướng về phía người nói → 上来.', zh='你快＿＿吧，我在等你。')]},
    {'t': 'Phần 3 · Ôn Bài 8: ngữ pháp', 'k': '比, 虽然……但是……', 'go': 'Cẩm Nang Bài 8', 'items': [
        mcq(None, ['很', '更', '非常'], 1, 'Sau 比 chỉ dùng 更 / 还.', zh='这个比那个＿＿便宜。'),
        mcq(None, ['跟', '从', '比'], 2, 'A 比 B + tính từ.', zh='网上的东西＿＿商场的便宜。'),
        mcq(None, ['但是', '所以', '因为'], 0, '虽然……，但是…….', zh='虽然有点儿累，＿＿我很快乐。'),
        mcq('Câu nào đúng?', ['今天比昨天很热。', '今天热比昨天。', '今天比昨天还热。'], 2, 'A 比 B 还 / 更 + tính từ.')]},
    {'t': 'Phần 4 · Nối bài cũ với bài mới', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường Bài 6–8', 'items': [
        dict(type='match', pairs=[['你怎么不跟我们去跑步？', '虽然我想去，但是今天太累了。'], ['你足球踢得好吗？', '不太好，我篮球打得更好。'], ['生日你想要什么礼物？', '我想要一块新手表。'], ['你一下班就回家吗？', '不，我去饭馆吃饭。']],
             ex='怎么不 → 虽然……但是……; 踢得好吗 → 打得更好; 礼物 → 手表; 一下班就 → 去饭馆.')]},
    {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['比我', '跑得', '他', '快'], '他跑得比我快', '他跑得比我快。', '比 đặt trước tính từ (có thể nói 他比我跑得快).', alt=['他比我跑得快']),
        order(['去踢球', '就', '一有时间', '他'], '他一有时间就去踢球', '他一有时间就去踢球。', '一……就…… (Bài 7).', alt=['一有时间他就去踢球']),
        order(['生日', '过了', '我们', '一个快乐的'], '我们过了一个快乐的生日', '我们过了一个快乐的生日。', '过 + 生日 (Bài 6).'),
        order(['左边的', '好看', '我觉得', '更'], '我觉得左边的更好看', '我觉得左边的更好看。', '更 + tính từ (Bài 8).', alt=['左边的我觉得更好看'])]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 2) =====================
khoa_cu = {'cast': ['wx', 'lm'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('点', IMG('h-dian.webp'), True, '点（菜）: gọi món.'),
        ltf('丈夫', IMG('ws-qizi.webp'), False, 'Câu nghe là 丈夫 (chồng); ảnh là một bà cụ.'),
        ltf('左', IMG('h-zuo.webp'), True, '左: trái.'),
        ltf('爱情片', IMG('h-shoubiao.webp'), False, 'Câu nghe là 爱情片; ảnh là 手表.')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('wx', '你做的菜比饭馆的还好吃。', [IMG('mt-2.webp'), IMG('nhom-k2.webp'), IMG('mt-4.webp')], 2, '你做的菜: món bạn nấu.'),
        lpic('lm', '往右走就是商场。', [IMG('h-zuobian.webp'), IMG('h-you.webp'), IMG('h-fanguan.webp')], 1, '往右走: đi về bên phải.'),
        lpic('wx', '他们点的菜都吃完了。', [IMG('mt-1.webp'), IMG('h-youyisi.webp'), IMG('mt-3.webp')], 0, '都吃完了: ăn hết rồi.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['八月二十七号。', '八千八百块。', '两点半。'], 0, '几月几号 → 八月二十七号。', tts=[L('lm', '你的生日是几月几号？')], al='Nghe câu hỏi'),
        mcq(None, ['我去买票。', '左边的。', '很有意思。'], 1, '哪块 → 左边的。', tts=[L('wx', '你喜欢哪块手表？')], al='Nghe câu hỏi'),
        mcq(None, ['在电影院。', '我记得。', '因为网上便宜。'], 2, '为什么 → 因为…….', tts=[L('lm', '你为什么在网上买票？')], al='Nghe câu hỏi'),
        mcq(None, ['花了三百块。', '点了三个菜。', '去了三次。'], 0, '花了多少钱 → 花了三百块。', tts=[L('wx', '今天你花了多少钱？')], al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['手机', '手表', '书包'], 1, '手表: đồng hồ đeo tay.', pic=IMG('h-shoubiao.webp')),
        mcq('Chọn từ đúng với ảnh:', ['饭馆', '教室', '车站'], 0, '饭馆: nhà hàng.', pic=IMG('h-fanguan.webp')),
        mcq('Chọn từ đúng với ảnh:', ['画', '点', '花'], 2, '花（钱）: tiêu (tiền).', pic=IMG('h-hua.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['记得', '觉得', '准备'], 0, '你还记得我吗: bạn còn nhớ tôi không.', zh='你还＿＿我吗？我是你的小学同学。'),
        mcq(None, ['因为', '虽然', '所以'], 1, '虽然……，但是…….', zh='＿＿外边下雨了，但是他还是去跑步了。'),
        mcq(None, ['更', '太', '真'], 0, '比 … 更 + tính từ.', zh='坐出租车比坐公交车＿＿快。'),
        mcq(None, ['开始', '有时间', '有意思'], 2, '很有意思: rất hay.', zh='这本书很＿＿，我一天就看完了。')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['怎么点这么多菜？', '今天是你的生日啊！'], ['这块手表真漂亮！', '是我丈夫送给我的。'], ['我们看爱情片吧。', '还是看那个吧，那个更有意思。'], ['你记得他家在哪儿吗？', '记得，在学校右边。']],
             ex='点这么多菜 → 生日; 手表 → 丈夫送的; 看爱情片 → 那个更有意思; 在哪儿 → 学校右边.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['便宜', '比在这里买', '网上买'], '网上买比在这里买便宜', '网上买比在这里买便宜。', 'V₁ + 比 + V₂ + tính từ.'),
        order(['给妻子', '一块手表', '丈夫', '买了'], '丈夫给妻子买了一块手表', '丈夫给妻子买了一块手表。', 'A + 给 + B + 买了 + vật.'),
        tr('Hôm nay còn lạnh hơn hôm qua.', '今天比昨天更冷。', [['今天比昨天'], ['更', '还'], ['冷']], 'A 比 B 更 / 还 + tính từ.'),
        tr('Chúng ta gọi món đi.', '我们点菜吧。', [['点'], ['吧']], '点菜: gọi món.'),
        dict(type='rq', zh='你觉得学中文怎么样？', model='虽然有点儿累，但是很有意思。', keys=[['虽然', '但是', '有意思', '喜欢', '不错', '很好']], ex='Trả lời theo ý em: 虽然……，但是……。')]},
]}

data = {'lesson': '8', 'noPy': True, 'cast': cast,
        'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                  'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': on_co, 'khoa-cu': khoa_cu}}

# ---- kiểm: không có từ bài sau; bỏ mọi trường phiên âm; ảnh/âm phải có ----
CJK = re.compile('[一-鿿]')
bad = []
def walk(o, path=''):
    if isinstance(o, dict):
        for k in [k for k in o if k in ('p', 'op', 'qp', 'mp', 'pp', 'ap')]: o.pop(k)
        for k, v in o.items(): walk(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + f'[{i}]')
    elif isinstance(o, str) and CJK.search(o) and not path.endswith(('.img', '.au', '.zh]')):
        if '.cast' in path: return
        b = kiem(o, 8, None)
        if b: bad.append((path, o, b))
walk(data)
if bad:
    for x in bad: print('!! từ bài sau:', x)
    raise SystemExit(1)
for h in data['halls'].values():
    for p in h.get('parts', []):
        for it in p['items']:
            if isinstance(it.get('pic'), dict) and it['pic'].get('img'): assert os.path.exists(B + it['pic']['img']), it['pic']['img']
            for o in it.get('opts', []):
                if isinstance(o, dict): assert os.path.exists(B + o['img']), o['img']

for h in data['halls'].values():
    for p in h.get('parts', []):
        for it in p['items']:
            if it.get('au'): assert os.path.exists(B + it['au']), it['au']
json.dump(data, open(B + 'skills-8.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
