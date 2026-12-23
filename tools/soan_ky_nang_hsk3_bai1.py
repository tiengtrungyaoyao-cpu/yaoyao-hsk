"""HSK 3 · Bài 1 (我们去机场接你们): các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-3/skills-1.json (khung soan_ky_nang_hsk2_bai7.py).
KHÔNG phiên âm (`noPy`); chỉ từ HSK 1–2 + HSK 3 Bài 1 (tu_hsk3.kiem chặn). Ôn Cố ôn HSK 2 (âm sách HSK 2 chép sang media/1/o-*).
Chạy: python3 tools/soan_ky_nang_hsk3_bai1.py && python3 tools/skills_audio.py content/hsk-3/skills-1.json && YY_BOOK_DIR=content/hsk-3 python3 tools/kiem_am.py 1 && python3 tools/hz_data.py /tmp/hw/package"""
import json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk3 import kiem
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
B = R + 'content/hsk-3/'
M = 'media/1/'
def IMG(f, alt=''): return dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'
def O(n, f):  # từ HSK 2: chép âm sách
    shutil.copy(R + f'content/hsk-2/media/{n}/w-{f}.mp3', B + M + f'o-{f}.mp3'); return M + f'o-{f}.mp3'
AV = 'content/hsk-3/' + M
cast = {
    'lm': {'img': AV + 'av-liuming.webp', 'zh': '刘明', 'vi': 'Lưu Minh', 'v': 'M'},
    'yx': {'img': AV + 'av-wangyixue.webp', 'zh': '王一雪', 'vi': 'Vương Nhất Tuyết', 'v': 'F2'},
    'bj': {'img': AV + 'av-baijiayue.webp', 'zh': '白家月', 'vi': 'Bạch Gia Nguyệt', 'v': 'F'},
    'lw': {'img': AV + 'av-liwen.webp', 'zh': '李文', 'vi': 'Lý Văn', 'v': 'M2'},
    'yy': {'img': 'img/nv/yaoyao.webp', 'zh': '瑶瑶', 'vi': 'YAOYAO', 'v': 'F'}}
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
ALL = ['lm', 'yx', 'bj', 'lw']
def P(t, items, **k): return dict(t=t, items=items, **k)
def match(pairs, ex): return dict(type='match', pairs=pairs, ex=ex)
def rtf(zh, ans, ex): return dict(type='rtf', zh=zh, ans=ans, ex=ex)
def rq(zh, model, keys, ex, forbid=None):
    d = dict(type='rq', zh=zh, model=model, keys=keys, ex=ex)
    if forbid: d['forbid'] = forbid
    return d

van_thanh = {'cast': ALL, 'parts': [
    P('Phần 1 · Nghe từ, chọn nghĩa', [
        lw('以为', ['phát hiện', 'tưởng là', 'nên', 'hình như'], 1, '以为: tưởng là (thực tế không phải vậy).'),
        lw('行李', ['hành lý', 'hộ chiếu', 'vé máy bay', 'ảnh'], 0, '行李: hành lý.'),
        lw('重要', ['sốt ruột', 'trẻ', 'giúp đỡ', 'quan trọng'], 3, '重要: quan trọng.'),
        lw('号码', ['cái vali', 'chiều cao', 'số (điện thoại…)', 'mét'], 2, '号码: số.'),
        lw('着急', ['sốt ruột', 'thoải mái', 'vui vẻ', 'mệt'], 0, '着急: sốt ruột, lo lắng.'),
        lw('帮助', ['phát hiện', 'giúp đỡ', 'mang theo', 'đón'], 1, '帮助: giúp đỡ.')], note='Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.'),
    P('Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', [
        ltf('护照', IMG('ws-huzhao.webp'), True, '护照: hộ chiếu.'), ltf('头发', IMG('ws-shengao.webp'), False, 'Từ nghe là 头发 (tóc); ảnh là 身高 (chiều cao).'),
        ltf('服务台', IMG('h-fuwutai.webp'), True, '服务台: quầy dịch vụ.'), ltf('照片', IMG('ws-xinglixiang.webp'), False, 'Từ nghe là 照片 (ảnh); hình là 行李箱 (vali).'),
        ltf('中间', IMG('h-zhongjian.webp'), True, '中间: ở giữa.')]),
    P('Phần 3 · Nghe câu, chọn ảnh', [
        lpic('bj', '我的头发很长。', [IMG('h-nianqing.webp'), IMG('ws-toufa.webp'), IMG('mt-3.webp')], 1, '头发很长: tóc rất dài.'),
        lpic('lw', '我带了两个箱子。', [IMG('ws-xinglixiang.webp'), IMG('nhom-k2.webp'), IMG('h-bujian.webp')], 0, '两个箱子: hai cái vali.'),
        lpic('lm', '前面站着好几个人。', [IMG('ws-jieren.webp'), IMG('nhom-k1.webp'), IMG('mt-3.webp')], 2, '好几个人: mấy người liền.')]),
    P('Phần 4 · Nghe hội thoại, chọn câu đúng', [
        ldq([L('yx', '那个人是你弟弟吗？你们长得真像！'), L('lm', '不是，他是我的同学。')], ['他是刘明的弟弟。', '他是刘明的同学。', '他是王一雪的同学。'], 1, '不是，他是我的同学。'),
        ldq([L('bj', '我的手机好像丢了。'), L('lw', '别着急，你看看是不是在书包里？')], ['李文的手机丢了。', '手机在桌子上。', '白家月找不到手机了。'], 2, '我的手机好像丢了.'),
        ldq([L('lm', '你哥哥身高多少？'), L('yx', '他有一米八，比我高很多。')], ['她哥哥很高。', '她比哥哥高。', '哥哥身高一米七。'], 0, '一米八，比我高很多.'),
        ldq([L('lw', '你明天去机场做什么？'), L('bj', '我姐姐要来，我去接她。')], ['她要坐飞机。', '她要去接姐姐。', '她要送姐姐。'], 1, '我去接她 → đón chị gái.')]),
    P('Phần 5 · Nghe hội thoại, điền từ', [dict(type='lfill', bank=['照片', '年轻', '以为', '像', '中间'],
        tts=[dict(s='bj', t='你看，这是我们家人的照片。', gap='照片'), dict(s='lw', t='站在中间的这个人是你姐姐吗？', gap='中间'), dict(s='bj', t='不是，她是我妈妈。我跟她长得很像。', gap='像'),
             dict(s='lw', t='她看起来真年轻！', gap='年轻'), dict(s='bj', t='是啊，很多人都以为她是我姐姐。', gap='以为')],
        ex={'照片': 'ảnh', '中间': 'đứng ở giữa', '像': '长得很像: trông rất giống', '年轻': '看起来 + 年轻', '以为': 'tưởng là'})], note='Nghe cả đoạn, chạm chỗ trống rồi chọn từ.')]}

luan_dao = {'cast': ALL, 'parts': [
    P('Phần 1 · Nói theo bài khóa', [
        say('我还以为是同乐呢，他们看上去有点儿像。', 'Anh còn tưởng là Đồng Lạc, họ trông hơi giống nhau.', K('k1-3')),
        say('看起来也比同乐瘦一点儿。', 'Trông cũng gầy hơn Đồng Lạc một chút.', K('k1-5')),
        say('下个星期家月和李文要来北京，我去机场接他们。', 'Tuần sau Gia Nguyệt và Lý Văn đến Bắc Kinh, em ra sân bay đón họ.', K('k1-6')),
        say('我的行李怎么还没出来？是不是丢了？', 'Sao hành lý của em vẫn chưa ra? Có phải mất rồi không?', K('k2-1')),
        say('我好像在哪儿看到过这个箱子，是不是有人拿错了？', 'Hình như anh đã thấy cái vali này ở đâu đó, có phải ai cầm nhầm rồi không?', K('k2-4')),
        say('别着急，我们拿着护照和机票，去服务台问问吧。', 'Đừng lo, mình cầm hộ chiếu và vé máy bay ra quầy dịch vụ hỏi nhé.', K('k2-6')),
        say('你说的是哪个？那个穿着黑衣服的短头发的年轻人？', 'Em nói người nào? Cậu thanh niên tóc ngắn mặc áo đen kia à?', K('k3-5'))], note='Nghe giọng mẫu rồi bấm 🎤 nói theo.'),
    P('Phần 2 · Trò chuyện cùng YAOYAO', [
        chat('你身高多少？', '我身高一米六。', ['我身高', '身高', '我有', '一米', '我的身高'], ['我身高一米六', '一米七', '我有一米六五'], '我身高 + 一米……。'),
        chat('你长得像爸爸还是像妈妈？', '我长得像妈妈。', ['我长得像', '像', '我像', '我长得'], ['我长得像妈妈', '我长得像爸爸', '我像爸爸'], '我长得像 + 爸爸 / 妈妈。'),
        chat('你的行李丢了，你会怎么做？', '我会去服务台问问。', ['我会', '我去', '去服务台', '我找'], ['我会去服务台问问', '我去服务台'], '我会去服务台 + 问问。'),
        chat('你喜欢长头发还是短头发？', '我喜欢短头发。', ['我喜欢', '喜欢'], ['我喜欢短头发', '我喜欢长头发'], '我喜欢 + 长 / 短头发。'),
        chat('去机场要带什么？', '要带护照和机票。', ['要带', '带', '我要带', '应该带'], ['要带护照和机票', '带护照'], '要带 + 护照、机票、行李。')], note='YAOYAO hỏi, em trả lời bằng câu của mình.'),
    P('Phần 3 · Nhìn ảnh, nói một câu', [
        dict(type='picsay', pic=IMG('h-zhaoji.webp'), model='她看起来很着急。', keys=[['着急', '看起来', '看上去']], tts=[L('yy', '她看起来很着急。')]),
        dict(type='picsay', pic=IMG('ws-shengao.webp'), model='右边的孩子比左边的高。', keys=[['高']], tts=[L('yy', '右边的孩子比左边的高。')])])]}

PSG = [('上个星期六，我的好朋友安妮来北京了。', 'Thứ Bảy tuần trước, bạn thân của mình là Annie đến Bắc Kinh.'), ('我和李文一起去机场接她。', 'Mình và Lý Văn cùng ra sân bay đón bạn ấy.'),
       ('李文没见过安妮，他问我安妮长什么样。', 'Lý Văn chưa gặp Annie, cậu ấy hỏi mình Annie trông thế nào.'), ('我说：“她个子很高，头发很长，看起来很年轻。”', 'Mình nói: “Bạn ấy cao, tóc dài, trông rất trẻ.”'),
       ('等了半个小时，李文发现了一个穿着红衣服的长头发的女孩儿，她站在门口中间。', 'Đợi nửa tiếng, Lý Văn phát hiện một cô gái tóc dài mặc áo đỏ đứng ở giữa cửa.'), ('我一看，她就是安妮！', 'Mình vừa nhìn thì đúng là Annie!'), ('我们帮她拿着行李，高高兴兴地回家了。', 'Bọn mình giúp bạn ấy cầm hành lý, vui vẻ về nhà.')]
tang_thu = {'cast': ['bj'], 'parts': [
    P('Phần 1 · Nhận mặt chữ', [mcq('Chữ Hán của: hùzhào', ['照片', '护照', '着急', '号码'], 1, 'hùzhào = 护照.'), mcq('Chữ Hán của: zhàn', ['站', '丢', '短', '接'], 0, 'zhàn = 站.'),
        mcq('Chữ Hán của: xíngli', ['箱子', '重要', '行李', '身高'], 2, 'xíngli = 行李.'), mcq('Chữ Hán của: shòu', ['像', '带', '米', '瘦'], 3, 'shòu = 瘦.'),
        mcq('Phiên âm của 长 trong 他长得很高', ['cháng', 'zhǎng', 'zhàng', 'chǎng'], 1, '长 nghĩa “lớn lên, trông” đọc zhǎng.', zh='长', vi=True), mcq('Phiên âm của 着急', ['zháojí', 'zhejí', 'zhāojí', 'zhuójí'], 0, '着急: zháojí.', zh='着急', vi=True),
        mcq('Phiên âm của 头发', ['tóufà', 'tōufa', 'tóufa', 'tǒufa'], 2, 'Âm tiết sau của 头发 đọc thanh nhẹ: fa.', zh='头发', vi=True)], note='Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.'),
    P('Phần 2 · Đọc đoạn văn', [dict(type='passage', title='去机场接安妮', lines=[dict(s='bj', t=t, vi=v) for t, v in PSG])], note='Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.'),
    P('Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', [rtf('白家月和李文一起去机场接人。', True, '我和李文一起去机场接她。'), rtf('李文早就认识安妮。', False, '李文没见过安妮.'), rtf('安妮的头发很短。', False, '她头发很长.'), rtf('他们等了半个小时。', True, '等了半个小时.')]),
    P('Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', [rq('安妮长什么样？', '她个子很高，头发很长，看起来很年轻。', [['高', '长', '年轻']], '她个子很高，头发很长，看起来很年轻.'),
        rq('安妮那天穿着什么颜色的衣服？', '她穿着红色的衣服。', [['红']], '穿着红衣服.'), rq('安妮站在哪儿？', '她站在门口中间。', [['门口', '中间']], '她站在门口中间.')]),
    P('Phần 5 · Nối câu hỏi với câu trả lời', [match([['你的箱子是什么样的？', '黑色的，不太大。'], ['你怎么了？', '我的护照不见了。'], ['谁去机场接你？', '我姐姐。'], ['他有多高？', '有一米八。']], '什么样 → 黑色的; 怎么了 → 护照不见了; 谁 → 我姐姐; 多高 → 一米八.')])]}

han_mac = {'parts': [
    P('Phần 1 · Viết chữ theo nét', [dict(type='stroke', ch=c, vi=v) for c, v in (('接', 'đón'), ('护', 'bảo vệ (护照)'), ('急', 'gấp (着急)'), ('重', 'nặng, quan trọng'), ('短', 'ngắn'), ('像', 'giống'))], note='Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.'),
    P('Phần 2 · Sắp xếp thành câu', [
        order(['看起来', '你', '很累', '今天'], '你今天看起来很累', '你今天看起来很累。', '看起来 + 很 + tính từ.', alt=['今天你看起来很累']),
        order(['接', '去机场', '我', '他们'], '我去机场接他们', '我去机场接他们。', '去 + nơi chốn + 接 + người.'),
        order(['喝点儿', '吧', '你', '什么'], '你喝点儿什么吧', '你喝点儿什么吧。', '什么 = thứ gì đó, không phải câu hỏi.'),
        order(['黑衣服的', '那个', '是李文', '穿着', '年轻人'], '那个穿着黑衣服的年轻人是李文', '那个穿着黑衣服的年轻人是李文。', '那个 + động tác / trạng thái + 的 + danh từ.'),
        order(['妈妈', '像', '她', '长得'], '她长得像妈妈', '她长得像妈妈。', '长得 + 像 + người.', alt=['妈妈长得像她'])]),
    P('Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', [
        tr('Tôi tưởng hôm nay bạn không đến.', '我以为你今天不来。', [['以为'], ['不来']], '以为 + câu.'), tr('Hộ chiếu của tôi mất rồi.', '我的护照丢了。/ 我的护照不见了。', [['护照'], ['丢了', '不见了']], '护照 + 丢了 / 不见了.'),
        tr('Hình như tôi đã gặp bạn ở đâu đó.', '我好像在哪儿见过你。', [['好像'], ['哪儿', '哪里'], ['见过']], '在哪儿 = ở đâu đó.'), tr('Cảm ơn sự giúp đỡ của bạn.', '谢谢你的帮助。', [['谢谢'], ['帮助']], '……的帮助.', forbid=['帮忙'])], note='Bật bàn phím tiếng Trung (pinyin) để gõ.'),
    P('Phần 4 · Nhìn tranh, viết câu', [tr('Nhìn tranh, viết một câu có “带”.', '他们带了两个行李箱。', [['带']], '带 + đồ vật.', pic=IMG('ws-xinglixiang.webp')), tr('Nhìn tranh, viết một câu có “站”.', '他们站在中间。/ 前面站着四个人。', [['站']], '站在…… / 站着…….', pic=IMG('mt-3.webp'))])]}

on_co = {'cast': ALL, 'parts': [
    P('Phần 1 · Ôn HSK 2: nghe từ, chọn nghĩa', [lw('准备', ['bắt đầu', 'chuẩn bị', 'giới thiệu', 'đợi'], 1, '准备: chuẩn bị.', au=O(5, 'zhunbei')), lw('舒服', ['thoải mái', 'vui vẻ', 'mệt', 'dài'], 0, '舒服: thoải mái.', au=O(6, 'shufu')),
        lw('忘', ['nhớ', 'thử', 'quên', 'tặng'], 2, '忘: quên.', au=O(6, 'wang')), lw('介绍', ['giúp', 'hiểu', 'ý nghĩa', 'giới thiệu'], 3, '介绍: giới thiệu.', au=O(1, 'jieshao'))], k='Từ vựng HSK 2', go='Cẩm Nang HSK 2'),
    P('Phần 2 · Ôn HSK 2: ngữ pháp', [mcq(None, ['过', '着', '得'], 0, 'V + 过: đã từng.', zh='我没坐＿＿飞机，很想坐一次。'), mcq(None, ['给', '跟', '比'], 2, 'A + 比 + B + tính từ.', zh='今天＿＿昨天冷。'),
        mcq(None, ['都', '就', '还'], 1, '一……就……: vừa… đã….', zh='他一下飞机＿＿给妈妈打电话。'), mcq(None, ['的', '地', '得'], 2, 'V + 得 + tính từ.', zh='你中文说＿＿真好！')], k='过, 比, 一……就……, 得', go='Cẩm Nang HSK 2'),
    P('Phần 3 · Ôn Bài 1: ngữ pháp', [mcq(None, ['看起来', '看见', '看过'], 0, '看起来 + tính từ: trông có vẻ.', zh='这个蛋糕＿＿很好吃。'), mcq(None, ['怎么', '什么', '多少'], 1, '什么 = thứ gì đó.', zh='我们去吃点儿＿＿吧。'),
        mcq('Chọn cụm đúng thứ tự:', ['白色的那件新买的衣服', '那件新买的白色的衣服', '新买的衣服那件白色的'], 1, '那件 → 新买的 (động tác) → 白色的 (đặc điểm) → 衣服.'), mcq(None, ['像', '以为', '好像'], 2, '好像 + động từ: hình như.', zh='他＿＿去上班了，不在家。')], k='看起来, đại từ nghi vấn, định ngữ', go='Cẩm Nang Bài 1'),
    P('Phần 4 · Nối bài cũ với bài mới', [match([['你为什么这么着急？', '因为我的机票不见了。'], ['妹妹长得怎么样？', '很漂亮，像妈妈。'], ['你一到北京就做什么了？', '一到就去吃烤鸭了。'], ['你跟哥哥谁高？', '哥哥比我高一点儿。']], '为什么 → 因为; 长得怎么样 → 很漂亮; 一到……就; 谁高 → 比.')], k='Hỏi – đáp', go='Giảng Đường Bài 1'),
    P('Phần 5 · Sắp xếp thành câu', [order(['下雪了', '虽然', '但是', '不太冷'], '虽然下雪了但是不太冷', '虽然下雪了，但是不太冷。', '虽然……，但是…… (HSK 2).'), order(['他', '一点儿', '比我', '瘦'], '他比我瘦一点儿', '他比我瘦一点儿。', 'A 比 B + tính từ + 一点儿.'),
        order(['带我', '去看电影', '爸爸', '昨天'], '爸爸昨天带我去看电影', '爸爸昨天带我去看电影。', '带 + người + 去 + V.', alt=['昨天爸爸带我去看电影'])], k='Trật tự câu', go='Hàn Mặc Hiên')]}

khoa_cu = {'cast': ALL, 'parts': [
    P('Phần 1 · Nghe câu, chọn ảnh', [lpic('lm', '请问，服务台在哪儿？我的行李丢了。', [IMG('mt-1.webp'), IMG('ws-jieren.webp'), IMG('mt-2.webp')], 2, '服务台: quầy dịch vụ.'), lpic('yx', '你看，这是他们的照片。', [IMG('nhom-k1.webp'), IMG('h-zhan.webp'), IMG('h-bujian.webp')], 0, 'Hai người cùng xem ảnh trên điện thoại.'),
        lpic('bj', '我在包里找护照，怎么不见了？', [IMG('h-haoma.webp'), IMG('h-diu.webp'), IMG('ws-toufa.webp')], 1, '在包里找: tìm trong túi.')], hsk='HSK · Nghe phần 1', k='Nghe: câu và hình', go='Vấn Thanh Đường'),
    P('Phần 2 · Nghe câu hỏi, chọn câu trả lời', [mcq(None, ['我去接朋友。', '八点的飞机。', '坐出租车。'], 0, '去做什么 → 接朋友.', tts=[L('yx', '你去机场做什么？')], al='Nghe câu hỏi'), mcq(None, ['在服务台。', '是红色的，不太大。', '两个。'], 1, '什么样 → 红色的.', tts=[L('lm', '你的行李箱是什么样的？')], al='Nghe câu hỏi'),
        mcq(None, ['他二十岁。', '他很着急。', '一米七八。'], 2, '身高多少 → 一米七八.', tts=[L('bj', '他身高多少？')], al='Nghe câu hỏi')], hsk='HSK · Nghe phần 2', k='Nghe: hỏi – đáp', go='Giảng Đường: bài khóa'),
    P('Phần 3 · Nghe hội thoại, chọn đáp án', [ldq([L('lm', '你看，那个高个子的人是李文吗？'), L('yx', '不是，李文头发很短，那个人头发太长了。')], ['李文个子不高。', '李文头发很短。', '那个人是李文。'], 1, '李文头发很短.'),
        ldq([L('bj', '你看起来很累，昨天没睡好吗？'), L('lw', '是啊，我坐了十几个小时的飞机。')], ['李文坐了很长时间的飞机。', '李文昨天睡得很好。', '白家月很累。'], 0, '坐了十几个小时的飞机.'),
        ldq([L('lw', '您好，这个箱子好像不是我的。'), L('yx', '别着急，可能有人拿错了，我帮您找找。')], ['箱子是他的。', '他要买箱子。', '箱子拿错了。'], 2, '可能有人拿错了.')], hsk='HSK · Nghe phần 3', k='Nghe: hội thoại', go='Vấn Thanh Đường'),
    P('Phần 4 · Nối câu với câu đáp', [match([['请问，这是你的箱子吗？', '对，上面写着我的名字。'], ['你怎么知道他是李文？', '我看过他的照片。'], ['我们站在哪儿等他？', '站到中间去吧。'], ['你弟弟长得真高！', '是啊，他有一米八五。']], '箱子 → 写着名字; 怎么知道 → 看过照片; 站在哪儿 → 中间; 高 → 一米八五.')], hsk='HSK · Đọc phần 1', k='Đọc: hỏi – đáp', go='Tàng Thư Các'),
    P('Phần 5 · Chọn từ điền vào chỗ trống', [mcq(None, ['应该', '以为', '发现'], 0, '应该……了: chắc là… rồi.', zh='都九点了，他＿＿到公司了。'), mcq(None, ['号码', '身高', '照片'], 2, '手机里有照片: trong điện thoại có ảnh.', zh='我的手机里有很多家人的＿＿。'),
        mcq(None, ['像', '带', '站'], 1, '带 + đồ vật: mang theo.', zh='今天可能会下雪，你多＿＿一件衣服。'), mcq(None, ['重要', '年轻', '瘦'], 0, '重要的东西: đồ quan trọng.', zh='这里面有很＿＿的东西，别丢了。')], hsk='HSK · Đọc phần 2', k='Đọc: dùng từ đúng', go='Cẩm Nang'),
    P('Phần 6 · Đọc đoạn ngắn, chọn đáp án', [mcq('Theo đoạn văn, vì sao anh ấy vui?', ['他买了新箱子。', '他找到了护照。', '他要出国了。'], 1, '在书包里找到了护照.', zh='昨天李文的护照不见了，他非常着急。晚上，家月帮助他一起找，在书包里找到了。李文高兴地笑了。'),
        mcq('Cô gái đó thế nào?', ['很像她姐姐。', '是老师。', '头发很短。'], 0, '跟她姐姐长得很像.', zh='我以为前面那个长头发的女孩儿是王老师，走过去一看，是王老师的妹妹。她们两个人长得太像了！')], hsk='HSK · Đọc phần 3', k='Đọc hiểu', go='Tàng Thư Các'),
    P('Phần 7 · Viết', [order(['短头发的', '那个', '是我弟弟', '年轻人'], '那个短头发的年轻人是我弟弟', '那个短头发的年轻人是我弟弟。', '那个 + 短头发的 + 年轻人.'), order(['玩玩', '想去', '哪儿', '我们'], '我们想去哪儿玩玩', '我们想去哪儿玩玩。', '哪儿 = nơi nào đó.'),
        tr('Anh ấy trông rất trẻ.', '他看起来很年轻。', [['看起来', '看上去'], ['年轻']], '看起来 / 看上去 + 很 + tính từ.'), tr('Tôi phát hiện vali không thấy đâu nữa.', '我发现行李箱不见了。', [['发现'], ['箱'], ['不见了', '丢了']], '发现 + N + 不见了.'),
        rq('你的好朋友长什么样？', '他个子很高，头发很短，看起来很年轻。', [['高', '头发', '看起来', '看上去', '长得', '瘦', '像', '漂亮', '好看', '眼睛']], 'Trả lời theo ý em: 个子……，头发……，看起来…….')], hsk='HSK · Viết', k='Viết câu', go='Hàn Mặc Hiên', note='Sắp xếp thẻ thành câu; gõ chữ Hán.')]}

data = {'lesson': '1', 'noPy': True, 'cast': cast, 'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac, 'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': on_co, 'khoa-cu': khoa_cu}}
# ---- kiểm: không có từ bài sau; bỏ mọi trường phiên âm; ảnh/âm phải có ----
CJK = re.compile('[一-鿿]')
bad = []
def walk(o, path=''):
    if isinstance(o, dict):
        for k in [k for k in o if k in ('p', 'op', 'qp', 'mp', 'pp', 'ap')]: o.pop(k)
        for k, v in o.items(): walk(v, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + f'[{i}]')
    elif isinstance(o, str) and CJK.search(o) and not path.endswith(('.img', '.au', '.zh]', '.ch')) and '.keys' not in path:
        if '.cast' in path: return
        b = kiem(o, 1, None)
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
json.dump(data, open(B + 'skills-1.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
