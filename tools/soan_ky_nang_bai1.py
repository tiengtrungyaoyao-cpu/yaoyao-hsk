"""HSK 1 · Bài 1 (AI小语，你好！): soạn các gian luyện kỹ năng (Vấn Thanh, Luận Đạo, Tàng Thư, Hàn Mặc, Luyện Công)
và dọn Cẩm Nang cho đúng từ vựng Bài 1. Chạy SAU tools/soan_on_tap_bai1.py (tệp đó ghi Ôn Cố, Khoa Cử, BTVN).

Cô chốt 14/12/2026: nội dung chỉ dùng từ của Bài 1 (sách tr.001–004):
你好 大家 好 学生 们 老师 您 你们 谢谢 不客气 同学 再见 · tên riêng 王老师 (王一飞), 小语.
你/我 đứng riêng là từ Bài 2 → không dùng. Âm: âm thật của sách (k1-1…k3-4, w-*) khi câu trùng; câu mới đọc máy rồi kiểm ASR.

Chạy: python3 tools/soan_on_tap_bai1.py && python3 tools/soan_ky_nang_bai1.py
      && python3 tools/skills_audio.py content/hsk-1/skills-1.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-1/')
M = 'media/1/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'
# Ảnh của bài (từ PPT cô): biểu tượng từ vựng + ảnh bài khóa
HAND, PEOPLE, STAR, HEART, CHECK, DOOR = '0b24db9afa.webp', '9852a5b3d6.webp', '7a3cb8da9f.webp', '3c943f12da.webp', '015d1431ab.webp', 'c45d02c11e.webp'
OFFICE, WAVE1, WAVE2, CLASS3 = '31e02b9631.webp', 'bc902f1253.webp', '8af955b53a.webp', 'e0c901e63c.webp'
STUDENTS, TONGXUE, WANG, XIAOYU = '675b18146f.webp', '397229c7f9.webp', '53ab4f4d3d.webp', 'a5ee276501.webp'

L = lambda s, t, p, au=None: dict(s=s, t=t, p=p, **({'au': K(au)} if au else {}))


def lw(w, opts, ans, ex): return dict(type='lw', w=w, opts=opts, ans=ans, ex=ex)
def ltf(w, pic, ans, ex): return dict(type='ltf', w=w, pic=pic, ans=ans, ex=ex)
def lpic(au, zh, p, opts, ans, ex): return dict(type='lpic', au=K(au), zh=zh, p=p, opts=opts, ans=ans, ex=ex)
def mcq(q, opts, ans, ex, op=None, zh=None, qp=None, vi=False, pic=None, tts=None, al=None):
    d = dict(type='mcq', opts=opts, ans=ans, ex=ex)
    for k, v in (('q', q), ('op', op), ('zh', zh), ('qp', qp), ('pic', pic), ('tts', tts), ('al', al)):
        if v: d[k] = v
    if vi: d['vi'] = 1
    return d
def order(tiles, ans, as_, ap, ex, alt=None):
    d = dict(type='order', tiles=tiles, ans=ans, ap=ap, ex=ex); d['as'] = as_
    if alt: d['alt'] = alt
    return d
def say(zh, p, vi, au): return dict(type='say', zh=zh, p=p, vi=vi, au=K(au))
def chat(q, zh, p, model, mp, acc, ex, prefix=None):
    d = dict(type='chat', q=q, zh=zh, p=p, tts=[L('yy', zh, p)], model=model, mp=mp, acc=acc, ex=ex)
    if prefix: d['prefix'] = prefix
    return d
def tr(vi, model, mp, keys, ex, forbid=None, pic=None):
    d = dict(type='picw', q=vi, model=model, mp=mp, keys=keys, ex=ex)
    if forbid: d['forbid'] = forbid
    if pic: d['pic'] = pic
    return d
def rq(zh, p, model, mp, keys, ex): return dict(type='rq', zh=zh, p=p, model=model, mp=mp, keys=keys, ex=ex)

# ===================== 闻声 · VẤN THANH (nghe) =====================
van_thanh = {'cast': ['wang', 'xiaoyu', 'xs'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('你好', ['xin chào', 'cảm ơn', 'tạm biệt', 'không có gì'], 0, '你好 nǐ hǎo: xin chào, chào bạn.'),
        lw('老师', ['học sinh', 'thầy giáo, cô giáo', 'bạn học', 'mọi người'], 1, '老师 lǎoshī: thầy giáo, cô giáo.'),
        lw('谢谢', ['tạm biệt', 'không có gì', 'cảm ơn', 'xin chào'], 2, '谢谢 xièxie: cảm ơn.'),
        lw('好', ['cảm ơn', 'mọi người', 'tạm biệt', 'tốt, khỏe'], 3, '好 hǎo: tốt, khỏe.'),
        lw('你们', ['các bạn', 'mọi người', 'ông, bà, thầy, cô (kính trọng)', 'bạn học'], 0, '你们 nǐmen: các bạn (số nhiều).'),
        lw('王老师', ['Tiểu Ngữ', 'học sinh', 'cô Vương', 'các bạn'], 2, '王老师 Wáng lǎoshī: cô Vương.')]},
    {'t': 'Phần 2 · Nghe từ, xem hình: đúng hay sai?', 'items': [
        ltf('再见', IMG(DOOR, True, 'cánh cửa'), True, '再见 zàijiàn: tạm biệt (ra về).'),
        ltf('谢谢', IMG(PEOPLE, True, 'nhiều người'), False, 'Nghe 谢谢 (cảm ơn); hình nhiều người là 大家 (mọi người).'),
        ltf('学生', IMG(STUDENTS, alt='các học sinh'), True, '学生 xuéshēng: học sinh, sinh viên.'),
        ltf('老师', IMG(TONGXUE, alt='các bạn học'), False, 'Nghe 老师 (cô giáo); ảnh là các bạn học 同学.'),
        ltf('你好', IMG(HAND, True, 'vẫy tay chào'), True, '你好 nǐ hǎo: xin chào.')]},
    {'t': 'Phần 3 · Nghe câu, chọn hình', 'items': [
        lpic('k1-2', '王老师，你好！', 'Wáng lǎoshī, nǐ hǎo!', [IMG(WAVE1), IMG(OFFICE), IMG(CLASS3)], 1,
             'Tiểu Ngữ chào cô Vương trong văn phòng.'),
        lpic('k3-4', '老师，再见！', 'Lǎoshī, zàijiàn!', [IMG(HAND, True), IMG(DOOR, True), IMG(STAR, True)], 1,
             '再见: tạm biệt (cánh cửa: ra về).'),
        lpic('k2-3', '你们好！', 'Nǐmen hǎo!', [IMG(WANG), IMG(WAVE2), IMG(XIAOYU, True)], 1,
             '你们 = các bạn (nhiều người) → ảnh các bạn học sinh.'),
        lpic('k3-1', '谢谢！', 'Xièxie!', [IMG(CHECK, True), IMG(PEOPLE, True), IMG(HEART, True)], 2,
             '谢谢: cảm ơn (trái tim).')]},
    {'t': 'Phần 4 · Nghe hội thoại, trả lời câu hỏi', 'note': 'Bấm ▶ nghe hội thoại (không nhìn chữ), rồi chọn câu trả lời.', 'items': [
        mcq('Hai người đang làm gì?', ['Chào hỏi nhau', 'Cảm ơn nhau', 'Tạm biệt nhau'], 0,
            'AI小语，你好！— 王老师，你好！: cô Vương và Tiểu Ngữ chào nhau.', vi=True, al='Nghe hội thoại',
            tts=[L('wang', 'AI小语，你好！', 'AI Xiǎoyǔ, nǐ hǎo!', 'k1-1'), L('xiaoyu', '王老师，你好！', 'Wáng lǎoshī, nǐ hǎo!', 'k1-2')]),
        mcq('Người nói câu thứ hai là ai?', ['Tiểu Ngữ', 'Các học sinh', 'Cô Vương'], 1,
            '大家好！(cô giáo) — 老师，您好！(các học sinh chào cô, dùng 您 kính trọng).', vi=True, al='Nghe hội thoại',
            tts=[L('wang', '大家好！', 'Dàjiā hǎo!', 'k2-1'), L('xs', '老师，您好！', 'Lǎoshī, nín hǎo!', 'k2-2')]),
        mcq('Người thứ hai trả lời thế nào?', ['Tạm biệt', 'Không có gì, đừng khách sáo', 'Xin chào'], 1,
            '谢谢！— 不客气！(không có gì).', vi=True, al='Nghe hội thoại',
            tts=[L('xs', '谢谢！', 'Xièxie!', 'k3-1'), L('xiaoyu', '不客气！', 'Bú kèqi!', 'k3-2')]),
        mcq('Hội thoại diễn ra lúc nào?', ['Đầu giờ học', 'Khi được giúp đỡ', 'Cuối giờ học'], 2,
            '同学们，再见！— 老师，再见！: chào tạm biệt khi hết giờ.', vi=True, al='Nghe hội thoại',
            tts=[L('wang', '同学们，再见！', 'Tóngxuémen, zàijiàn!', 'k3-3'), L('xs', '老师，再见！', 'Lǎoshī, zàijiàn!', 'k3-4')])]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['您', '们', '大家', '不客气', '再见'],
             tts=[dict(s='xs', t='王老师，您好！', p='Wáng lǎoshī, nín hǎo!', gap='您'),
                  dict(s='wang', t='同学们好！', p='Tóngxuémen hǎo!', gap='们'),
                  dict(s='wang', t='谢谢大家！', p='Xièxie dàjiā!', gap='大家'),
                  dict(s='xs', t='不客气！', p='Bú kèqi!', gap='不客气'),
                  dict(s='wang', t='同学们，再见！', p='Tóngxuémen, zàijiàn!', gap='再见', au=K('k3-3')),
                  dict(s='xs', t='老师，再见！', p='Lǎoshī, zàijiàn!', au=K('k3-4'))],
             ex={'您': 'chào thầy cô dùng 您 (kính trọng)', '们': '同学 + 们: các em, các bạn học', '大家': 'mọi người',
                 '不客气': 'đáp lại lời cảm ơn', '再见': 'tạm biệt'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['wang', 'xiaoyu', 'xs'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu (âm của sách) rồi bấm 🎤 nói theo.', 'items': [
        say('王老师，你好！', 'Wáng lǎoshī, nǐ hǎo!', 'Chào cô Vương!', 'k1-2'),
        say('大家好！', 'Dàjiā hǎo!', 'Chào cả lớp!', 'k2-1'),
        say('老师，您好！', 'Lǎoshī, nín hǎo!', 'Chào cô ạ!', 'k2-2'),
        say('你们好！', 'Nǐmen hǎo!', 'Chào các bạn!', 'k2-3'),
        say('你好，小语！', 'Nǐ hǎo, Xiǎoyǔ!', 'Chào Tiểu Ngữ!', 'k2-4'),
        say('谢谢！', 'Xièxie!', 'Cảm ơn!', 'k3-1'),
        say('不客气！', 'Bú kèqi!', 'Không có gì!', 'k3-2'),
        say('同学们，再见！', 'Tóngxuémen, zàijiàn!', 'Tạm biệt các em!', 'k3-3'),
        say('老师，再见！', 'Lǎoshī, zàijiàn!', 'Chào cô ạ! (ra về)', 'k3-4')]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO đóng vai, em nghe rồi bấm 🎤 đáp lại.', 'items': [
        chat('YAOYAO đóng vai cô giáo, chào cả lớp. Em chào lại cô.', '同学们好！', 'Tóngxuémen hǎo!', '老师好！/ 老师，您好！', 'Lǎoshī hǎo! / Lǎoshī, nín hǎo!',
             ['老师好', '老师您好', '王老师好', '王老师您好', '您好'], 'Chào thầy cô: 老师好！ hoặc 老师，您好！'),
        chat('YAOYAO cảm ơn em. Em đáp lại.', '谢谢！', 'Xièxie!', '不客气！', 'Bú kèqi!', ['不客气'], '谢谢！— 不客气！'),
        chat('YAOYAO là bạn học, chào em. Em chào lại.', '你好！', 'Nǐ hǎo!', '你好！', 'Nǐ hǎo!', ['你好'], 'Bạn chào 你好 thì em đáp 你好.'),
        chat('YAOYAO đóng vai cô giáo, hết giờ học. Em chào tạm biệt cô.', '同学们，再见！', 'Tóngxuémen, zàijiàn!', '老师，再见！', 'Lǎoshī, zàijiàn!',
             ['老师再见', '王老师再见', '再见'], 'Gọi người trước, rồi 再见: 老师，再见！'),
        chat('YAOYAO đóng vai cô giáo, cảm ơn cả lớp. Em đáp lại.', '谢谢大家！', 'Xièxie dàjiā!', '不客气！', 'Bú kèqi!', ['不客气', '老师不客气'],
             '谢谢大家！— 不客气！')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', q='Em là Tiểu Ngữ. Em chào cô Vương.', pic=IMG(OFFICE), model='王老师，你好！', mp='Wáng lǎoshī, nǐ hǎo!',
             keys=[['王老师', '老师'], ['你好', '您好', '好']], au=K('k1-2')),
        dict(type='picsay', q='Em là cô giáo, bước vào lớp. Em chào cả lớp.', pic=IMG(WAVE1), model='大家好！', mp='Dàjiā hǎo!',
             keys=[['大家好', '同学们好', '你们好']], au=K('k2-1')),
        dict(type='picsay', q='Hết giờ học, em chào tạm biệt cô giáo.', pic=IMG(CLASS3), model='老师，再见！', mp='Lǎoshī, zàijiàn!',
             keys=[['老师'], ['再见']], au=K('k3-4'))]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('wang', '同学们好！', 'Tóngxuémen hǎo!', 'Chào các em!', None),
       ('xs', '王老师，您好！', 'Wáng lǎoshī, nín hǎo!', 'Chúng em chào cô Vương ạ!', None),
       ('wang', '小语，你好！', 'Xiǎoyǔ, nǐ hǎo!', 'Chào Tiểu Ngữ!', None),
       ('xiaoyu', '王老师好！大家好！', 'Wáng lǎoshī hǎo! Dàjiā hǎo!', 'Em chào cô Vương! Chào mọi người!', None),
       ('wang', '谢谢小语！', 'Xièxie Xiǎoyǔ!', 'Cảm ơn Tiểu Ngữ!', None),
       ('xiaoyu', '不客气！', 'Bú kèqi!', 'Không có gì ạ!', 'k3-2'),
       ('wang', '同学们，再见！', 'Tóngxuémen, zàijiàn!', 'Tạm biệt các em!', 'k3-3'),
       ('xs', '老师，再见！小语，再见！', 'Lǎoshī, zàijiàn! Xiǎoyǔ, zàijiàn!', 'Chào cô ạ! Tạm biệt Tiểu Ngữ!', None)]
WHO = ['王老师', '学生们', '小语']; WHOP = ['Wáng lǎoshī', 'xuéshēngmen', 'Xiǎoyǔ']
tang_thu = {'cast': ['wang', 'xiaoyu', 'xs'], 'parts': [
    {'t': 'Phần 1 · Ôn mặt chữ: chữ Hán ↔ phiên âm', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: lǎoshī', ['学生', '老师', '同学', '大家'], 1, '老师 lǎoshī: thầy giáo, cô giáo.'),
        mcq('Chữ Hán của: zàijiàn', ['再见', '谢谢', '你好', '不客气'], 0, '再见 zàijiàn: tạm biệt.'),
        mcq('Chữ Hán của: nín', ['你们', '大家', '您', '你好'], 2, '您 nín: ông, bà, thầy, cô (kính trọng).'),
        mcq('Chữ Hán của: dàjiā', ['你们', '同学', '学生', '大家'], 3, '大家 dàjiā: mọi người.'),
        mcq('Chữ Hán của: tóngxué', ['同学', '学生', '老师', '谢谢'], 0, '同学 tóngxué: bạn học.'),
        mcq('Phiên âm của 学生', ['xuěshēng', 'xuéshēng', 'xuéshèng', 'xuēshēng'], 1, '学 thanh 2, 生 thanh 1.', zh='学生', vi=True),
        mcq('Phiên âm của 不客气', ['bù kèqi', 'bū kèqi', 'bú kèqi', 'bú kéqi'], 2, '不 đứng trước thanh 4 đọc thành bú; 气 thanh nhẹ.', zh='不客气', vi=True),
        mcq('Phiên âm của 谢谢', ['xièxiè', 'xiéxie', 'xiēxie', 'xièxie'], 3, '谢 thanh 4, chữ thứ hai đọc thanh nhẹ.', zh='谢谢', vi=True)]},
    {'t': 'Phần 2 · Đọc hội thoại', 'note': 'Bật/tắt phiên âm và nghĩa; nghe mẫu rồi tự đọc từng câu.', 'items': [
        dict(type='passage', title='同学们好！', lines=[dict(s=s, t=t, p=p, vi=v, **({'au': K(a)} if a else {})) for s, t, p, v, a in PSG])]},
    {'t': 'Phần 3 · Đọc hội thoại, chọn câu trả lời', 'items': [
        mcq('Ai nói 不客气？', WHO, 2, 'Cô Vương cảm ơn Tiểu Ngữ, Tiểu Ngữ đáp: 不客气！', op=WHOP),
        mcq('Cô Vương cảm ơn ai?', ['大家', '小语', '学生们'], 1, '谢谢小语！', op=['dàjiā', 'Xiǎoyǔ', 'xuéshēngmen']),
        mcq('Các học sinh chào cô Vương bằng câu nào?', L1 := ['同学们好！', '王老师，您好！', '不客气！'], 1, '王老师，您好！(dùng 您 để kính trọng).',
            op=['Tóngxuémen hǎo!', 'Wáng lǎoshī, nín hǎo!', 'Bú kèqi!']),
        mcq('Câu cuối cùng, các học sinh nói gì?', ['谢谢', '你好', '再见'], 2, '老师，再见！小语，再见！', op=['xièxie', 'nǐ hǎo', 'zàijiàn'])]},
    {'t': 'Phần 4 · Đọc câu, chọn tình huống', 'items': [
        mcq('Câu này dùng khi nào?', ['Chào thầy cô', 'Cảm ơn bạn', 'Tạm biệt bạn'], 0, '老师，您好！: chào thầy cô (kính trọng).', zh='老师，您好！', qp='Lǎoshī, nín hǎo!', vi=True),
        mcq('Câu này có nghĩa là gì?', ['Chào mọi người', 'Cảm ơn mọi người', 'Tạm biệt mọi người'], 1, '谢谢 + 大家: cảm ơn mọi người.', zh='谢谢大家！', qp='Xièxie dàjiā!', vi=True),
        mcq('Ai nói câu này?', ['Học sinh nói với cô giáo', 'Cô giáo nói lúc đầu giờ', 'Cô giáo nói lúc hết giờ'], 2, '同学们，再见！: cô giáo chào tạm biệt các em.', zh='同学们，再见！', qp='Tóngxuémen, zàijiàn!', vi=True),
        mcq('Câu này dùng khi nào?', ['Đáp lại lời cảm ơn', 'Chào hỏi', 'Tạm biệt'], 0, '不客气！: không có gì, đáp lại 谢谢.', zh='不客气！', qp='Bú kèqi!', vi=True)]},
    {'t': 'Phần 5 · Đọc câu, gõ câu đáp lại (chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        rq('谢谢你们！', 'Xièxie nǐmen!', '不客气！', 'Bú kèqi!', [['不客气']], 'Đáp lời cảm ơn: 不客气！'),
        rq('同学们好！', 'Tóngxuémen hǎo!', '老师好！', 'Lǎoshī hǎo!', [['老师好', '您好', '老师，您好']], 'Học sinh chào lại cô giáo: 老师好！/ 老师，您好！'),
        rq('老师，再见！', 'Lǎoshī, zàijiàn!', '同学们，再见！', 'Tóngxuémen, zàijiàn!', [['再见']], 'Cô giáo đáp: 同学们，再见！/ 再见！')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”. Nhớ quy tắc: phẩy trước mác sau, trên trước dưới sau.', 'items': [
        dict(type='stroke', ch='大', p='dà', vi='to (大家) · nét phẩy 撇 trước, nét mác 捺 sau'),
        dict(type='stroke', ch='好', p='hǎo', vi='tốt, khỏe · bộ 女 có nét hất 提'),
        dict(type='stroke', ch='不', p='bù', vi='không (不客气) · có nét chấm 点'),
        dict(type='stroke', ch='学', p='xué', vi='học (学生, 同学) · viết từ trên xuống dưới'),
        dict(type='stroke', ch='老', p='lǎo', vi='già (老师)'),
        dict(type='stroke', ch='见', p='jiàn', vi='gặp (再见)')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['好', '们', '学生'], '学生们好', '学生们好！', 'Xuéshēngmen hǎo!', '学生 + 们 = các học sinh; rồi 好.'),
        order(['谢谢', '老师', '您'], '老师谢谢您', '老师，谢谢您！', 'Lǎoshī, xièxie nín!', 'Gọi người trước, rồi 谢谢 + 您.', alt=['谢谢您老师']),
        order(['再见', '小语'], '小语再见', '小语，再见！', 'Xiǎoyǔ, zàijiàn!', 'Gọi tên + 再见.', alt=['再见小语']),
        order(['们', '好', '你'], '你们好', '你们好！', 'Nǐmen hǎo!', '你 + 们 = các bạn; rồi 好.'),
        order(['再见', '大家'], '大家再见', '大家，再见！', 'Dàjiā, zàijiàn!', 'Chào tạm biệt mọi người.', alt=['再见大家'])]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Dịch sang tiếng Trung: Chào mọi người!', '大家好！', 'Dàjiā hǎo!', [['大家好']], '大家 + 好.'),
        tr('Dịch sang tiếng Trung: Cảm ơn cô Vương!', '谢谢王老师！', 'Xièxie Wáng lǎoshī!', [['谢谢'], ['王老师']], '谢谢 + người được cảm ơn.'),
        tr('Dịch sang tiếng Trung: Tạm biệt các em! (cô giáo nói)', '同学们，再见！', 'Tóngxuémen, zàijiàn!', [['同学们', '学生们', '大家'], ['再见']], 'Cô giáo gọi các em: 同学们.'),
        tr('Dịch sang tiếng Trung: Không có gì!', '不客气！', 'Bú kèqi!', [['不客气']], 'Đáp lời cảm ơn.'),
        tr('Dịch sang tiếng Trung: Em chào cô ạ! (kính trọng)', '老师，您好！', 'Lǎoshī, nín hǎo!', [['老师'], ['您好']], 'Kính trọng dùng 您.')]},
    {'t': 'Phần 4 · Nhìn ảnh, viết câu', 'items': [
        tr('Em là Tiểu Ngữ. Viết câu chào các bạn học sinh.', '你们好！', 'Nǐmen hǎo!', [['你们好', '大家好', '同学们好']], 'Chào nhiều người: 你们好！/ 大家好！', pic=IMG(WAVE2)),
        tr('Tiểu Ngữ giúp em. Viết câu cảm ơn Tiểu Ngữ.', '谢谢小语！', 'Xièxie Xiǎoyǔ!', [['谢谢'], ['小语']], '谢谢小语！/ 小语，谢谢！', pic=IMG(XIAOYU, True))]},
]}

# ===================== ghi vào skills-1.json =====================
p = B + 'skills-1.json'
data = json.load(open(p))
data['halls'] = {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                 'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': data['halls']['on-co'], 'khoa-cu': data['halls']['khoa-cu']}
data['cast']['yy'] = dict(data['cast']['yy'], v='F2')

# Kiểm: ảnh, âm có thật; không có chữ ngoài Bài 1
OK = set('你好王老师大家学生们您谢不客气同再见一飞小语')
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('ex', 'vi', 'q'): continue          # lời giải thích tiếng Việt được nhắc tên nét, bộ
            yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
    elif isinstance(o, str): yield o
bad = set()
for k, h in data['halls'].items():
    if k in ('han-mac',): src = [it for pt in h['parts'] for it in pt['items'] if it['type'] != 'stroke']
    else: src = h.get('parts', [])
    for s in walk(src):
        bad |= {c for c in s if '一' <= c <= '鿿' and c not in OK}
    for pt in h.get('parts', []):
        for it in pt['items']:
            for x in [it.get('pic')] + [o for o in it.get('opts', []) if isinstance(o, dict)]:
                if isinstance(x, dict) and x.get('img'): assert os.path.exists(B + x['img']), x['img']
            for a in [it.get('au')] + [l.get('au') for l in it.get('tts', []) + it.get('lines', [])]:
                if a and '/sk/' not in a: assert os.path.exists(B + a), a
assert not bad, 'Chữ ngoài Bài 1: ' + ''.join(sorted(bad))
json.dump(data, open(p, 'w'), ensure_ascii=False, indent=1)

# Cẩm Nang: bỏ phần mở rộng 我/我们 (từ Bài 2), ví dụ thanh nhẹ chỉ dùng từ Bài 1
q = B + '1.json'; d = json.load(open(q)); cn = d['camNang']
cn['vocab'] = [v for v in cn['vocab'] if v[0] not in ('我', '我们')]
cn['keys'] = [k.replace('谢谢 xièxie, 妈妈 māma.', '谢谢 xièxie, 你们 nǐmen.') for k in cn['keys']]
for g in cn['gram']:
    g['a'] = g['a'].replace('您 = 你 + 心 (trái tim)', '您 = 你 + bộ tâm 心 (trái tim)')
json.dump(d, open(q, 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
