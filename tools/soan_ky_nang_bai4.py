"""HSK 1 · Bài 4 (我有两个孩子): soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-1/skills-4.json.
Chỉ dùng từ đã học Bài 1–4 (+ số đếm). Âm: âm thật của sách (w-*.mp3, k*-*.mp3) khi có; câu mới đọc máy rồi kiểm ASR.
Chạy: python3 tools/soan_ky_nang_bai4.py && python3 tools/skills_audio.py content/hsk-1/skills-4.json
      && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-1/')
M = 'media/4/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'liu': {'img': 'content/hsk-1/' + M + 'ab4f9a4abd.webp', 'zh': '刘明', 'p': 'Liú Míng', 'vi': 'Lưu Minh', 'v': 'M'},
    'wyx': {'img': 'content/hsk-1/' + M + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'yang': {'img': 'content/hsk-1/' + M + '2f31c44a4e.webp', 'zh': '杨同乐', 'p': 'Yáng Tónglè', 'vi': 'Dương Đồng Lạc', 'v': 'M2'},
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

# ===================== 闻声 · VẤN THANH (nghe) =====================
van_thanh = {'cast': ['liu', 'wyx', 'yang'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('哥哥', ['em trai', 'anh trai', 'bố', 'con trai'], 1, '哥哥 gēge: anh trai.'),
        lw('女儿', ['con gái', 'em gái', 'mẹ', 'bạn gái'], 0, "女儿 nǚ'ér: con gái."),
        lw('孩子', ['con trai', 'học sinh', 'con, đứa trẻ', 'em gái'], 2, '孩子 háizi: con, đứa trẻ.'),
        lw('今年', ['năm nay', 'tuổi', 'mấy', 'bao nhiêu'], 0, '今年 jīnnián: năm nay.'),
        lw('没有', ['không phải', 'không có', 'có', 'không sao'], 1, '没有 méiyǒu: không có (phủ định của 有).'),
        lw('多少', ['mấy', 'bao nhiêu', 'tuổi', 'lớn'], 1, '多少 duōshao: bao nhiêu (thường hỏi số lớn).')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('爸爸', IMG('101eb7f71c.webp', True), True, '爸爸 bàba: bố.'),
        ltf('妹妹', IMG('b3dcceaf6c.webp', True), False, 'Câu nghe là 妹妹 (em gái); ảnh là 哥哥 (anh trai).'),
        ltf('岁', IMG('1b57103f1b.webp'), True, '岁 suì: tuổi — bánh sinh nhật 10 tuổi.'),
        ltf('儿子', IMG('5f69daa337.webp'), False, "Câu nghe là 儿子 (con trai); ảnh là 女儿 (con gái)."),
        ltf('家', IMG('92616ef86b.webp'), True, '家 jiā: nhà, gia đình.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('wyx', '我有一个妹妹。', 'Wǒ yǒu yí gè mèimei.', [IMG('22273fd41d.webp', True), IMG('b3dcceaf6c.webp', True), IMG('101eb7f71c.webp', True)], 0,
             '妹妹 mèimei: em gái.'),
        lpic('liu', '她有一个女儿。', "Tā yǒu yí gè nǚ'ér.", [IMG('f710577f9a.webp'), IMG('9fe90f377f.webp'), IMG('5f69daa337.webp')], 2,
             "女儿 nǚ'ér: con gái."),
        lpic('yang', '这是我妈妈。', 'Zhè shì wǒ māma.', [IMG('101eb7f71c.webp', True), IMG('58f8ae0928.webp', True), IMG('8da7ef9a8f.webp', True)], 1,
             '妈妈 māma: mẹ.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        dict(type='ldq', tts=[L('wyx', '你家有几口人？', 'Nǐ jiā yǒu jǐ kǒu rén?'), L('yang', '五口人：爸爸、妈妈、两个哥哥和我。', 'Wǔ kǒu rén: bàba, māma, liǎng gè gēge hé wǒ.')],
             opts=['杨同乐家有五口人。', '杨同乐有一个哥哥。', '杨同乐有一个妹妹。'], op=['Yáng Tónglè jiā yǒu wǔ kǒu rén.', 'Yáng Tónglè yǒu yí gè gēge.', 'Yáng Tónglè yǒu yí gè mèimei.'],
             ans=0, ex='Nhà có 5 người: bố, mẹ, hai anh trai và tôi.'),
        dict(type='ldq', tts=[L('liu', '你有姐姐吗？', 'Nǐ yǒu jiějie ma?'), L('wyx', '我没有姐姐，我有一个妹妹。', 'Wǒ méiyǒu jiějie, wǒ yǒu yí gè mèimei.')],
             opts=['王一雪有一个姐姐。', '王一雪有一个妹妹。', '王一雪有两个妹妹。'], op=['Wáng Yīxuě yǒu yí gè jiějie.', 'Wáng Yīxuě yǒu yí gè mèimei.', 'Wáng Yīxuě yǒu liǎng gè mèimei.'],
             ans=1, ex='没有姐姐 (không có chị gái), 有一个妹妹 (có một em gái).'),
        dict(type='ldq', tts=[L('yang', '王老师，您女儿多大？', "Wáng lǎoshī, nín nǚ'ér duō dà?"), L('wyx', '她今年十二岁。', "Tā jīnnián shí'èr suì.")],
             opts=['王老师的女儿二十岁。', '王老师的女儿十二岁。', '王老师有两个女儿。'], op=["Wáng lǎoshī de nǚ'ér èrshí suì.", "Wáng lǎoshī de nǚ'ér shí'èr suì.", "Wáng lǎoshī yǒu liǎng gè nǚ'ér."],
             ans=1, ex='十二岁: 12 tuổi (二十 là 20).'),
        dict(type='ldq', tts=[L('liu', '你们老师有多少个学生？', 'Nǐmen lǎoshī yǒu duōshao gè xuésheng?'), L('yang', '她有三十五个学生。', 'Tā yǒu sānshíwǔ gè xuésheng.')],
             opts=['老师有三十个学生。', '老师有五十三个学生。', '老师有三十五个学生。'], op=['Lǎoshī yǒu sānshí gè xuésheng.', 'Lǎoshī yǒu wǔshísān gè xuésheng.', 'Lǎoshī yǒu sānshíwǔ gè xuésheng.'],
             ans=2, ex='三十五 = 35 (三十 + 五).')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['呢', '没有', '几', '和', '多'],
             tts=[dict(s='wyx', t='我有一个哥哥，你呢？', p='Wǒ yǒu yí gè gēge, nǐ ne?', gap='呢'),
                  dict(s='yang', t='我没有哥哥。', p='Wǒ méiyǒu gēge.', gap='没有'),
                  dict(s='wyx', t='你家有几口人？', p='Nǐ jiā yǒu jǐ kǒu rén?', gap='几'),
                  dict(s='yang', t='三口人：爸爸、妈妈和我。', p='Sān kǒu rén: bàba, māma hé wǒ.', gap='和'),
                  dict(s='wyx', t='你今年多大？', p='Nǐ jīnnián duō dà?', gap='多'),
                  dict(s='yang', t='我今年二十岁。', p='Wǒ jīnnián èrshí suì.')],
             ex={'呢': 'A……，你呢？ hỏi lại', '没有': 'phủ định của 有', '几': '几 + lượng từ (số nhỏ)', '和': 'nối hai danh từ cuối cùng', '多': '多大: hỏi tuổi (từ 10 tuổi trở lên)'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['liu', 'wyx', 'yang'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('她有多少个学生？', 'Tā yǒu duōshao gè xuésheng?', 'Cô ấy có bao nhiêu học sinh?', K('k1-3')),
        say('她有二十个学生。', 'Tā yǒu èrshí gè xuésheng.', 'Cô ấy có hai mươi học sinh.', K('k1-4')),
        say('我有两个哥哥，你呢？', 'Wǒ yǒu liǎng gè gēge, nǐ ne?', 'Tôi có hai anh trai, còn bạn?', K('k2-1')),
        say('我没有哥哥。', 'Wǒ méiyǒu gēge.', 'Tôi không có anh trai.', K('k2-2')),
        say('你家有几口人？', 'Nǐ jiā yǒu jǐ kǒu rén?', 'Nhà bạn có mấy người?', K('k2-3')),
        say('您儿子几岁？', 'Nín érzi jǐ suì?', 'Con trai chị mấy tuổi?', K('k3-3')),
        say('您女儿多大？', "Nín nǚ'ér duō dà?", 'Con gái chị bao nhiêu tuổi?', K('k3-5'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình (nói thật về gia đình em).', 'items': [
        chat('你家有几口人？', 'Nǐ jiā yǒu jǐ kǒu rén?', '我家有四口人。', 'Wǒ jiā yǒu sì kǒu rén.', ['我家有', '我家'], ['我家有三口人', '我家有四口人', '我家有五口人'],
             'Trả lời: 我家有 + số + 口人。'),
        chat('你有哥哥吗？', 'Nǐ yǒu gēge ma?', '我有一个哥哥。/ 我没有哥哥。', 'Wǒ yǒu yí gè gēge. / Wǒ méiyǒu gēge.', ['我有', '我没有', '有', '没有'], ['我有一个哥哥', '我没有哥哥'],
             'Có: 我有……个哥哥。Không có: 我没有哥哥。(không nói 不有)'),
        chat('我有一个妹妹，你呢？', 'Wǒ yǒu yí gè mèimei, nǐ ne?', '我也有一个妹妹。/ 我没有妹妹。', 'Wǒ yě yǒu yí gè mèimei. / Wǒ méiyǒu mèimei.', ['我也有', '我有', '我没有'], ['我也有一个妹妹', '我没有妹妹'],
             '……，你呢？: hỏi lại câu vừa nói.'),
        chat('你今年多大？', 'Nǐ jīnnián duō dà?', '我今年二十岁。', 'Wǒ jīnnián èrshí suì.', ['我今年', '今年'], ['我今年二十岁', '我今年十八岁'],
             'Trả lời: 我今年 + số + 岁。'),
        chat('你妈妈工作忙吗？', 'Nǐ māma gōngzuò máng ma?', '她很忙。/ 她不太忙。', 'Tā hěn máng. / Tā bú tài máng.', ['她很忙', '她不太忙', '很忙', '不太忙', '她不忙', '我妈妈'], ['她很忙', '她不太忙'],
             'Ôn Bài 3: 很忙 / 不太忙.')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('eb9b424c21.webp'), model='他们家有三口人。', mp='Tāmen jiā yǒu sān kǒu rén.', keys=[['三口人', '三个人']], tts=[L('yy', '他们家有三口人。', 'Tāmen jiā yǒu sān kǒu rén.')]),
        dict(type='picsay', pic=IMG('5531139785.webp'), model='这是五个孩子。', mp='Zhè shì wǔ gè háizi.', keys=[['五个', '五'], ['孩子']], tts=[L('yy', '这是五个孩子。', 'Zhè shì wǔ gè háizi.')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('大家好！我叫杨同乐。', 'Dàjiā hǎo! Wǒ jiào Yáng Tónglè.', 'Chào mọi người! Tôi tên là Dương Đồng Lạc.'),
       ('我家有四口人：爸爸、妈妈、妹妹和我。', 'Wǒ jiā yǒu sì kǒu rén: bàba, māma, mèimei hé wǒ.', 'Nhà tôi có bốn người: bố, mẹ, em gái và tôi.'),
       ('我爸爸今年五十岁，我妈妈今年四十八岁。', 'Wǒ bàba jīnnián wǔshí suì, wǒ māma jīnnián sìshíbā suì.', 'Bố tôi năm nay năm mươi tuổi, mẹ tôi năm nay bốn mươi tám tuổi.'),
       ('他们是老师，工作很忙。', 'Tāmen shì lǎoshī, gōngzuò hěn máng.', 'Bố mẹ tôi là giáo viên, công việc rất bận.'),
       ('我妹妹今年十二岁，她是学生。', "Wǒ mèimei jīnnián shí'èr suì, tā shì xuésheng.", 'Em gái tôi năm nay mười hai tuổi, em ấy là học sinh.'),
       ('我没有哥哥，也没有姐姐。', 'Wǒ méiyǒu gēge, yě méiyǒu jiějie.', 'Tôi không có anh trai, cũng không có chị gái.')]
tang_thu = {'cast': ['yang'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: háizi', ['儿子', '孩子', '女儿', '妹妹'], 1, '孩子 háizi: con, đứa trẻ.'),
        mcq("Chữ Hán của: nǚ'ér", ['女儿', '妈妈', '儿子', '姐姐'], 0, "女儿 nǚ'ér: con gái."),
        mcq('Chữ Hán của: jǐ', ['口', '个', '几', '岁'], 2, '几 jǐ: mấy.'),
        mcq('Chữ Hán của: jīnnián', ['今年', '多少', '没有', '家'], 0, '今年 jīnnián: năm nay.'),
        mcq('Phiên âm của 多少', ['duōshǎo', 'duōshao', 'duóshao', 'dōushao'], 1, '少 trong 多少 đọc thanh nhẹ: duōshao.', zh='多少', vi=True),
        mcq('Phiên âm của 妹妹', ['mèimei', 'měimei', 'mèimèi', 'mēimei'], 0, '妹 thanh 4, chữ thứ hai đọc thanh nhẹ.', zh='妹妹', vi=True),
        mcq('Phiên âm của 岁', ['shuì', 'suí', 'suì', 'sùi'], 2, '岁 suì: tuổi.', zh='岁', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Bật/tắt phiên âm và nghĩa; nghe mẫu rồi tự đọc từng câu.', 'items': [
        dict(type='passage', title='我的家', lines=[dict(s='yang', t=t, p=p, vi=v) for t, p, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='杨同乐家有四口人。', p='Yáng Tónglè jiā yǒu sì kǒu rén.', ans=True, ex='我家有四口人.'),
        dict(type='rtf', zh='杨同乐有一个哥哥。', p='Yáng Tónglè yǒu yí gè gēge.', ans=False, ex='我没有哥哥 — không có anh trai.'),
        dict(type='rtf', zh='杨同乐的爸爸妈妈是老师。', p='Yáng Tónglè de bàba māma shì lǎoshī.', ans=True, ex='他们是老师.'),
        dict(type='rtf', zh='杨同乐的妹妹今年二十岁。', p='Yáng Tónglè de mèimei jīnnián èrshí suì.', ans=False, ex="妹妹今年十二岁 (12, không phải 20).")]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='杨同乐的妈妈今年多大？', p='Yáng Tónglè de māma jīnnián duō dà?', model='她今年四十八岁。', mp='Tā jīnnián sìshíbā suì.', keys=[['四十八']], ex='我妈妈今年四十八岁.'),
        dict(type='rq', zh='杨同乐的妹妹是学生吗？', p='Yáng Tónglè de mèimei shì xuésheng ma?', model='是，她是学生。', mp='Shì, tā shì xuésheng.', keys=[['是']], forbid=['不是'], ex='她是学生.'),
        dict(type='rq', zh='杨同乐有姐姐吗？', p='Yáng Tónglè yǒu jiějie ma?', model='他没有姐姐。', mp='Tā méiyǒu jiějie.', keys=[['没有', '没']], ex='也没有姐姐.')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['你家有几口人？', '我家有三口人。'], ['你有哥哥吗？', '我没有哥哥。'], ['您儿子几岁？', '他今年五岁。'], ['她有多少个学生？', '她有二十个学生。']],
             pp=[['Nǐ jiā yǒu jǐ kǒu rén?', 'Wǒ jiā yǒu sān kǒu rén.'], ['Nǐ yǒu gēge ma?', 'Wǒ méiyǒu gēge.'], ['Nín érzi jǐ suì?', 'Tā jīnnián wǔ suì.'], ['Tā yǒu duōshao gè xuésheng?', 'Tā yǒu èrshí gè xuésheng.']],
             ex='几口人 → 口人; 有……吗 → 有/没有; 几岁 → 岁; 多少个 → 个.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='有', p='yǒu', vi='có'), dict(type='stroke', ch='几', p='jǐ', vi='mấy'), dict(type='stroke', ch='口', p='kǒu', vi='khẩu (người)'),
        dict(type='stroke', ch='儿', p='ér', vi='con (儿子, 女儿)'), dict(type='stroke', ch='岁', p='suì', vi='tuổi'), dict(type='stroke', ch='家', p='jiā', vi='nhà')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['有', '我', '两个', '哥哥'], '我有两个哥哥', '我有两个哥哥。', 'Wǒ yǒu liǎng gè gēge.', 'Chủ ngữ + 有 + số + lượng từ + danh từ.'),
        order(['家', '你', '几口人', '有'], '你家有几口人', '你家有几口人？', 'Nǐ jiā yǒu jǐ kǒu rén?', 'Hỏi số người trong nhà: 几口人.'),
        order(['没有', '我', '妹妹'], '我没有妹妹', '我没有妹妹。', 'Wǒ méiyǒu mèimei.', 'Phủ định của 有 là 没有.'),
        order(['今年', '他', '五岁'], '他今年五岁', '他今年五岁。', 'Tā jīnnián wǔ suì.', 'Thời gian (今年) đứng sau chủ ngữ, trước số tuổi.', alt=['今年他五岁']),
        order(['多', '大', '您女儿'], '您女儿多大', '您女儿多大？', "Nín nǚ'ér duō dà?", 'Hỏi tuổi người từ 10 tuổi trở lên: 多大.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Nhà tôi có năm người.', '我家有五口人。', 'Wǒ jiā yǒu wǔ kǒu rén.', [['我家'], ['五口人']], 'Dùng lượng từ 口 cho người trong nhà.'),
        tr('Tôi không có em gái.', '我没有妹妹。', 'Wǒ méiyǒu mèimei.', [['没有', '没'], ['妹妹']], 'Không nói 不有.', forbid=['不有']),
        tr('Con trai chị mấy tuổi?', '您儿子几岁？', 'Nín érzi jǐ suì?', [['儿子'], ['几岁']], 'Trẻ dưới 10 tuổi hỏi 几岁.'),
        tr('Cô ấy có hai đứa con.', '她有两个孩子。', 'Tā yǒu liǎng gè háizi.', [['两个'], ['孩子']], 'Trước lượng từ dùng 两, không dùng 二.', forbid=['二个'])]},
]}

# ===================== 温故 · ÔN CỐ =====================
on_co = {'cast': ['liu', 'wyx', 'yang'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'k': 'Nghe hiểu từ vựng', 'go': 'Giảng Đường: thẻ Từ mới', 'items': [
        lw('爸爸', ['mẹ', 'bố', 'anh trai', 'con trai'], 1, '爸爸 bàba: bố.'),
        lw('妈妈', ['mẹ', 'em gái', 'chị gái', 'con gái'], 0, '妈妈 māma: mẹ.'),
        lw('妹妹', ['chị gái', 'mẹ', 'em gái', 'con gái'], 2, '妹妹 mèimei: em gái.'),
        lw('岁', ['mấy', 'tuổi', 'năm nay', 'lớn'], 1, '岁 suì: tuổi.'),
        lw('口', ['nhà', 'người', 'khẩu (lượng từ chỉ người trong nhà)', 'cái'], 2, '口 kǒu: lượng từ đếm người trong gia đình: 四口人.'),
        lw('和', ['và', 'có', 'không có', 'còn… thì sao'], 0, '和 hé: và.')]},
    {'t': 'Phần 2 · Nghe, chọn phiên âm đúng', 'k': 'Phiên âm, thanh điệu', 'go': 'Giảng Đường: slide ngữ âm', 'items': [
        lw('女儿', ["nǚ'ér", "nǔ'ér", "nǚ'ěr", "nǜ'ér"], 0, "女 thanh 3, 儿 thanh 2: nǚ'ér."),
        lw('多少', ['duōshǎo', 'duóshao', 'duōshao', 'duǒshao'], 2, '少 đọc thanh nhẹ: duōshao.'),
        lw('孩子', ['háizǐ', 'háizi', 'hāizi', 'hǎizi'], 1, '子 đọc thanh nhẹ: háizi.'),
        lw('今年', ['jīnnián', 'jìnnián', 'jīnniǎn', 'jǐnnián'], 0, '今 thanh 1, 年 thanh 2.'),
        lw('有', ['yóu', 'yǒu', 'yòu', 'yōu'], 1, '有 yǒu thanh 3.')]},
    {'t': 'Phần 3 · Số đếm', 'k': 'Số đếm', 'go': 'Cẩm Nang: Số đếm 0 – 9999', 'items': [
        mcq('Số 28 viết là:', ['八十二', '二十八', '二八', '十二八'], 1, '二十八 = 2 × 10 + 8.'),
        mcq('Số 105 viết là:', ['一百五', '一百零五', '一零五', '十五'], 1, 'Hàng chục khuyết phải đọc 零: 一百零五.'),
        mcq('九十九 là số mấy?', ['19', '90', '99', '909'], 2, '九十九 = 9 × 10 + 9 = 99.', vi=True),
        mcq('“hai người” nói thế nào?', ['二个人', '两个人', '二人个', '两人'], 1, 'Trước lượng từ dùng 两: 两个人.'),
        mcq('Số 12 viết là:', ['二十', '十二', '一二', '两十'], 1, '十二 = 10 + 2. 二十 = 20.')]},
    {'t': 'Phần 4 · Ngữ pháp: chọn từ đúng', 'k': 'Ngữ pháp', 'go': 'Cẩm Nang: 有/没有, 呢, 几/多少, 几岁/多大', 'items': [
        mcq(None, ['不有', '没有', '不是'], 1, 'Phủ định của 有 là 没有.', op=['bù yǒu', 'méiyǒu', 'bú shì'], zh='我＿＿姐姐。', qp='Wǒ ＿＿ jiějie.'),
        mcq(None, ['吗', '呢', '几'], 1, 'Hỏi lại “còn bạn?”: 你呢？', op=['ma', 'ne', 'jǐ'], zh='我是老师，你＿＿？', qp='Wǒ shì lǎoshī, nǐ ＿＿?'),
        mcq(None, ['个', '口', '岁'], 1, 'Người trong gia đình dùng 口: 几口人.', op=['gè', 'kǒu', 'suì'], zh='你家有几＿＿人？', qp='Nǐ jiā yǒu jǐ ＿＿ rén?'),
        mcq(None, ['几', '多少', '多大'], 1, 'Số lớn (20 học sinh) hỏi 多少.', op=['jǐ', 'duōshao', 'duō dà'], zh='王老师有＿＿个学生？', qp='Wáng lǎoshī yǒu ＿＿ gè xuésheng?'),
        mcq(None, ['几岁', '多大', '多少'], 0, 'Trẻ nhỏ (dưới 10 tuổi) hỏi 几岁.', op=['jǐ suì', 'duō dà', 'duōshao'], zh='（hỏi em bé 5 tuổi）你今年＿＿？', qp='Nǐ jīnnián ＿＿?'),
        mcq(None, ['和', '也', '呢'], 0, 'Nối các danh từ: 爸爸、妈妈和我.', op=['hé', 'yě', 'ne'], zh='爸爸、妈妈＿＿我。', qp='Bàba, māma ＿＿ wǒ.')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường: bài khóa 1–3', 'items': [
        dict(type='match', pairs=[['你女儿多大？', '她今年十二岁。'], ['你家有几口人？', '四口人。'], ['你有妹妹吗？', '有，我有一个妹妹。'], ['这是您儿子吗？', '是的。']],
             pp=[["Nǐ nǚ'ér duō dà?", "Tā jīnnián shí'èr suì."], ['Nǐ jiā yǒu jǐ kǒu rén?', 'Sì kǒu rén.'], ['Nǐ yǒu mèimei ma?', 'Yǒu, wǒ yǒu yí gè mèimei.'], ['Zhè shì nín érzi ma?', 'Shì de.']],
             ex='Đọc kỹ từ để hỏi: 多大, 几口人, 有……吗, 是……吗.')]},
    {'t': 'Phần 6 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['有', '她', '二十个', '学生'], '她有二十个学生', '她有二十个学生。', 'Tā yǒu èrshí gè xuésheng.', 'Chủ ngữ + 有 + số + 个 + danh từ.'),
        order(['孩子', '我', '两个', '有'], '我有两个孩子', '我有两个孩子。', 'Wǒ yǒu liǎng gè háizi.', '两个孩子: hai đứa con.'),
        order(['哥哥', '没有', '他'], '他没有哥哥', '他没有哥哥。', 'Tā méiyǒu gēge.', '没有 + danh từ.'),
        order(['几岁', '儿子', '您'], '您儿子几岁', '您儿子几岁？', 'Nín érzi jǐ suì?', 'Hỏi tuổi trẻ nhỏ: ……几岁？')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 1) =====================
khoa_cu = {'cast': ['liu', 'wyx', 'yang'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('妈妈', IMG('58f8ae0928.webp', True), True, '妈妈 māma: mẹ.'),
        ltf('哥哥', IMG('22273fd41d.webp', True), False, 'Câu nghe là 哥哥 (anh trai); ảnh là 妹妹 (em gái).'),
        ltf('孩子', IMG('5531139785.webp'), True, '孩子 háizi: con, đứa trẻ.'),
        ltf('爸爸', IMG('8da7ef9a8f.webp', True), False, 'Câu nghe là 爸爸 (bố); ảnh là 儿子 (con trai).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('yang', '我有一个哥哥。', 'Wǒ yǒu yí gè gēge.', [IMG('8da7ef9a8f.webp', True), IMG('22273fd41d.webp', True), IMG('b3dcceaf6c.webp', True)], 2, '哥哥 gēge: anh trai.'),
        lpic('wyx', '这是我女儿。', "Zhè shì wǒ nǚ'ér.", [IMG('5f69daa337.webp'), IMG('9fe90f377f.webp'), IMG('7b49bcfac7.webp')], 0, "女儿 nǚ'ér: con gái."),
        lpic('liu', '我爸爸很忙。', 'Wǒ bàba hěn máng.', [IMG('58f8ae0928.webp', True), IMG('101eb7f71c.webp', True), IMG('22273fd41d.webp', True)], 1, '爸爸 bàba: bố.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['我家有四口人。', '我有两个哥哥。', '他今年五岁。'], 0, '你家有几口人？→ 我家有……口人。', op=['Wǒ jiā yǒu sì kǒu rén.', 'Wǒ yǒu liǎng gè gēge.', 'Tā jīnnián wǔ suì.'], au=K('k2-3'), al='Nghe câu hỏi'),
        mcq(None, ['她有二十个学生。', '他今年五岁。', '我没有哥哥。'], 1, '您儿子几岁？→ 他今年五岁。', op=['Tā yǒu èrshí gè xuésheng.', 'Tā jīnnián wǔ suì.', 'Wǒ méiyǒu gēge.'], au=K('k3-3'), al='Nghe câu hỏi'),
        mcq(None, ['她很忙。', '我家有三口人。', '她有二十个学生。'], 2, '她有多少个学生？→ 她有二十个学生。', op=['Tā hěn máng.', 'Wǒ jiā yǒu sān kǒu rén.', 'Tā yǒu èrshí gè xuésheng.'], au=K('k1-3'), al='Nghe câu hỏi'),
        mcq(None, ["她今年十二。", '是的。', '我有一个妹妹。'], 0, '您女儿多大？→ 她今年十二。', op=["Tā jīnnián shí'èr.", 'Shì de.', 'Wǒ yǒu yí gè mèimei.'], au=K('k3-5'), al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['岁', '家', '口'], 0, '岁 suì: tuổi (bánh sinh nhật).', op=['suì', 'jiā', 'kǒu'], pic=IMG('1b57103f1b.webp')),
        mcq('Chọn từ đúng với ảnh:', ['妈妈', '爸爸', '女儿'], 1, '爸爸 bàba: bố.', op=['māma', 'bàba', "nǚ'ér"], pic=IMG('66ab44e809.webp')),
        mcq('Chọn từ đúng với ảnh:', ['孩子', '哥哥', '家'], 2, '家 jiā: nhà, gia đình.', op=['háizi', 'gēge', 'jiā'], pic=IMG('92616ef86b.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['两', '二', '几'], 0, 'Trước lượng từ 个 dùng 两.', op=['liǎng', 'èr', 'jǐ'], zh='我有＿＿个孩子。', qp='Wǒ yǒu ＿＿ gè háizi.'),
        mcq(None, ['多', '几', '呢'], 0, 'Hỏi tuổi người lớn: 多大.', op=['duō', 'jǐ', 'ne'], zh='你妈妈今年＿＿大？', qp='Nǐ māma jīnnián ＿＿ dà?'),
        mcq(None, ['没有', '不', '也'], 0, '没有 + danh từ.', op=['méiyǒu', 'bù', 'yě'], zh='我＿＿妹妹。', qp='Wǒ ＿＿ mèimei.'),
        mcq(None, ['口', '个', '岁'], 2, 'Số + 岁: tuổi.', op=['kǒu', 'gè', 'suì'], zh='他儿子今年三＿＿。', qp='Tā érzi jīnnián sān ＿＿.')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['你有几个孩子？', '两个，一个儿子，一个女儿。'], ['你哥哥多大？', '他今年二十五岁。'], ['我没有姐姐，你呢？', '我也没有。'], ['王老师有多少个学生？', '三十个。']],
             pp=[['Nǐ yǒu jǐ gè háizi?', "Liǎng gè, yí gè érzi, yí gè nǚ'ér."], ['Nǐ gēge duō dà?', 'Tā jīnnián èrshíwǔ suì.'], ['Wǒ méiyǒu jiějie, nǐ ne?', 'Wǒ yě méiyǒu.'], ['Wáng lǎoshī yǒu duōshao gè xuésheng?', 'Sānshí gè.']],
             ex='几个 / 多大 / 你呢 / 多少个.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['口人', '我家', '五', '有'], '我家有五口人', '我家有五口人。', 'Wǒ jiā yǒu wǔ kǒu rén.', 'Nhà + 有 + số + 口人.'),
        order(['女儿', '今年', '十岁', '我'], '我女儿今年十岁', '我女儿今年十岁。', "Wǒ nǚ'ér jīnnián shí suì.", '我女儿 (con gái tôi) + 今年 + tuổi.', alt=['今年我女儿十岁']),
        tr('Bạn có anh trai không?', '你有哥哥吗？', 'Nǐ yǒu gēge ma?', [['有'], ['哥哥'], ['吗']], 'Câu hỏi có/không: ……吗？'),
        tr('Năm nay mẹ bạn bao nhiêu tuổi?', '你妈妈今年多大？', 'Nǐ māma jīnnián duō dà?', [['妈妈'], ['多大']], 'Người lớn hỏi 多大.'),
        dict(type='rq', zh='你家有几口人？', p='Nǐ jiā yǒu jǐ kǒu rén?', model='我家有四口人。', mp='Wǒ jiā yǒu sì kǒu rén.', keys=[['口人', '口']], forbid=['几'], ex='Trả lời theo gia đình em: 我家有……口人。')]},
]}

data = {'lesson': '4', 'cast': cast, 'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                                              'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': on_co, 'khoa-cu': khoa_cu}}
for h in data['halls'].values():
    for p in h.get('parts', []):
        for it in p['items']:
            for k in ('pic',):
                if isinstance(it.get(k), dict) and it[k].get('img'): assert os.path.exists(B + it[k]['img']), it[k]['img']
            for o in it.get('opts', []):
                if isinstance(o, dict): assert os.path.exists(B + o['img']), o['img']
            if it.get('au'): assert os.path.exists(B + it['au']), it['au']
json.dump(data, open(B + 'skills-4.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
