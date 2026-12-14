"""HSK 1 · Bài 1: soạn nội dung Ôn Cố, Khoa Cử (skills-1.json) và Thanh Đăng (homework trong 1.json).
Chỉ dùng từ của Bài 1 (không dùng 你/我 đứng riêng — từ Bài 2), tên 王一飞, 小语. Âm thanh: âm thật của sách (k*-*.mp3, w-*.mp3).
Chạy: python3 tools/soan_on_tap_bai1.py && python3 tools/soan_ky_nang_bai1.py && python3 tools/skills_audio.py content/hsk-1/skills-1.json
"""
import json, os
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-1/')
M = 'media/1/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'wang': {'img': 'content/hsk-1/' + M + 'e93c061579.webp', 'zh': '王一飞', 'p': 'Wáng Yīfēi', 'vi': 'cô Vương, giáo viên', 'v': 'F'},
    'xiaoyu': {'img': 'content/hsk-1/' + M + 'a5ee276501.webp', 'zh': '小语', 'p': 'Xiǎoyǔ', 'vi': 'Tiểu Ngữ, trợ giảng AI', 'v': 'F2'},
    'xs': {'img': 'content/hsk-1/' + M + 'a55d31cc9d.webp', 'zh': '学生们', 'p': 'xuéshēngmen', 'vi': 'các bạn học sinh', 'v': 'M2'},
    'yy': {'img': 'img/nv/yaoyao.webp', 'zh': '瑶瑶', 'p': 'Yáoyao', 'vi': 'YAOYAO', 'v': 'F'},
}

def lw(w, opts, ans, ex): return dict(type='lw', w=w, opts=opts, ans=ans, ex=ex)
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

PY = {'你好！': 'Nǐ hǎo!', '王老师，您好！': 'Wáng lǎoshī, nín hǎo!', '王老师，不客气！': 'Wáng lǎoshī, bú kèqi!', '王老师，再见！': 'Wáng lǎoshī, zàijiàn!',
      '谢谢大家！': 'Xièxie dàjiā!', '大家好！': 'Dàjiā hǎo!', '老师好！': 'Lǎoshī hǎo!', '再见！': 'Zàijiàn!', '不客气！': 'Bú kèqi!',
      '同学们，再见！': 'Tóngxuémen, zàijiàn!', '同学们，谢谢！': 'Tóngxuémen, xièxie!', '你们好！': 'Nǐmen hǎo!', '您好！': 'Nín hǎo!',
      '你好，小语！': 'Nǐ hǎo, Xiǎoyǔ!', '老师，再见！': 'Lǎoshī, zàijiàn!', '老师，您好！': 'Lǎoshī, nín hǎo!', '谢谢！': 'Xièxie!'}
op = lambda L: [PY.get(x, '') for x in L]

# =============== ÔN CỐ ĐÌNH · ôn tập Bài 1 ===============
on_co = {'cast': ['wang', 'xiaoyu', 'xs'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'k': 'Nghe hiểu từ vựng', 'go': 'Giảng Đường: thẻ Từ mới', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('大家', ['mọi người', 'các bạn', 'bạn học', 'học sinh'], 0, '大家 dàjiā: mọi người. 大家好！= Chào mọi người!'),
        lw('您', ['bạn', 'các bạn', 'ông, bà, thầy, cô (kính trọng)', 'cô Vương'], 2, '您 nín: ngôi thứ hai, kính trọng. 你 nǐ: bạn (ngang hàng).'),
        lw('同学', ['học sinh', 'bạn học', 'thầy giáo', 'mọi người'], 1, '同学 tóngxué: bạn học. 同学们: các bạn học / các em.'),
        lw('不客气', ['cảm ơn', 'tạm biệt', 'không có gì, đừng khách sáo', 'xin chào'], 2, '不客气 bú kèqi: đáp lại lời cảm ơn 谢谢.'),
        lw('再见', ['xin chào', 'tạm biệt', 'cảm ơn', 'không có gì'], 1, '再见 zàijiàn: tạm biệt.'),
        lw('学生', ['bạn học', 'giáo viên', 'học sinh, sinh viên', 'mọi người'], 2, '学生 xuéshēng: học sinh, sinh viên. 学生们: các học sinh.')]},
    {'t': 'Phần 2 · Nghe, chọn phiên âm đúng', 'k': 'Phiên âm, thanh điệu', 'go': 'Giảng Đường: slide ngữ âm', 'note': 'Nghe kỹ thanh điệu của từng âm tiết.', 'items': [
        lw('老师', ['lǎoshī', 'láoshī', 'lǎoshí', 'lāoshī'], 0, '老 thanh 3, 师 thanh 1: lǎoshī.'),
        lw('谢谢', ['xiéxie', 'xièxie', 'xièxiè', 'xiēxie'], 1, '谢 thanh 4, chữ 谢 thứ hai đọc thanh nhẹ, không ghi dấu: xièxie.'),
        lw('再见', ['zàijiān', 'zǎijiàn', 'zàijiàn', 'zāijiàn'], 2, '再 thanh 4, 见 thanh 4: zàijiàn.'),
        lw('同学', ['tóngxué', 'tōngxué', 'tóngxuè', 'tǒngxué'], 0, '同 thanh 2, 学 thanh 2: tóngxué.'),
        lw('你们', ['nǐmén', 'nǐmen', 'nímen', 'nìmen'], 1, '们 đọc thanh nhẹ, không ghi dấu: nǐmen.'),
        lw('大家', ['dǎjiā', 'dàjiá', 'dàjiā', 'dājiā'], 2, '大 thanh 4, 家 thanh 1: dàjiā.')]},
    {'t': 'Phần 3 · Biến điệu thanh 3 và thanh nhẹ', 'k': 'Biến điệu, thanh nhẹ', 'go': 'Giảng Đường: slide 4–8', 'items': [
        mcq('你好 viết là nǐ hǎo. Khi đọc, chữ 你 đọc thành thanh mấy?', ['Thanh 1', 'Thanh 2', 'Thanh 3', 'Thanh 4'], 1,
            'Hai thanh 3 đi liền nhau: thanh 3 thứ nhất đọc thành thanh 2 → ní hǎo. Phiên âm vẫn viết nǐ hǎo.', vi=True),
        mcq('Từ nào gồm hai chữ đều thanh 3, khi đọc chữ đầu đổi thành thanh 2?', ['你好', '你们', '老师', '您好'], 0,
            '你好 nǐ + hǎo (3 + 3) → ní hǎo. 你们 nǐmen (们 thanh nhẹ), 老师 lǎoshī (3 + 1), 您好 nín hǎo (2 + 3).',
            op=['nǐ hǎo', 'nǐmen', 'lǎoshī', 'nín hǎo']),
        mcq('Từ nào có chữ thứ hai đọc thanh nhẹ?', ['老师', '谢谢', '再见', '同学'], 1,
            '谢谢 xièxie: chữ thứ hai đọc nhẹ và ngắn, không ghi dấu thanh.', op=['lǎoshī', 'xièxie', 'zàijiàn', 'tóngxué']),
        mcq('Thanh nhẹ là gì?', ['Âm tiết đọc nhẹ, ngắn, không ghi dấu thanh', 'Âm tiết đọc kéo dài', 'Âm tiết luôn đọc thanh 1', 'Âm tiết đọc thật mạnh'], 0,
            'Thanh nhẹ: một số âm tiết mất thanh điệu, đọc nhẹ và ngắn, phiên âm không ghi dấu: xièxie, nǐmen.', vi=True)]},
    {'t': 'Phần 4 · Tình huống: chọn câu nói phù hợp', 'k': 'Giao tiếp theo tình huống', 'go': 'Giảng Đường: bài khóa 1–3', 'items': [
        mcq('Sáng đến lớp, em gặp cô Vương. Em chào cô:', L := ['王老师，您好！', '王老师，不客气！', '王老师，再见！'], 0,
            'Chào người lớn, người mình kính trọng: 王老师，您好！', op=op(L)),
        mcq('Cô giáo bước vào lớp, chào cả lớp:', L := ['谢谢大家！', '大家好！', '老师好！'], 1, '大家好！= Chào mọi người / chào cả lớp.', op=op(L)),
        mcq('Bạn nói với em: 谢谢！ Em đáp lại:', L := ['你好！', '再见！', '不客气！'], 2, '谢谢！— 不客气！', op=op(L)),
        mcq('Hết giờ học, cô giáo chào cả lớp:', L := ['同学们，再见！', '同学们，谢谢！', '你们好！'], 0, '同学们，再见！= Tạm biệt các em!', op=op(L)),
        mcq('Chào một người lớn tuổi, em dùng từ nào cho lịch sự?', ['你', '您', '你们'], 1, '您 nín: kính trọng. 您 = 你 + 心.', op=['nǐ', 'nín', 'nǐmen']),
        mcq('Em chào nhiều bạn cùng lúc:', L := ['你好！', '您好！', '你们好！'], 2, '你们 = các bạn → 你们好！', op=op(L))]},
    {'t': 'Phần 5 · Nối câu với câu đáp', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường: bài khóa 1–3', 'items': [
        dict(type='match', pairs=[['大家好！', '老师好！'], ['谢谢！', '不客气！'], ['同学们，再见！', '老师，再见！'], ['你们好！', '你好，小语！']],
             pp=[['Dàjiā hǎo!', 'Lǎoshī hǎo!'], ['Xièxie!', 'Bú kèqi!'], ['Tóngxuémen, zàijiàn!', 'Lǎoshī, zàijiàn!'], ['Nǐmen hǎo!', 'Nǐ hǎo, Xiǎoyǔ!']],
             ex='Chào → chào lại; cảm ơn → 不客气; tạm biệt → 再见.')]},
    {'t': 'Phần 6 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Cẩm Nang: ngữ pháp', 'items': [
        order(['您', '老师', '好'], '老师您好', '老师，您好！', 'Lǎoshī, nín hǎo!', 'Gọi người trước + 您好.'),
        order(['再见', '们', '同学'], '同学们再见', '同学们，再见！', 'Tóngxuémen, zàijiàn!', '同学 + 们 = các bạn học; rồi 再见.', alt=['再见同学们']),
        order(['大家', '谢谢'], '谢谢大家', '谢谢大家！', 'Xièxie dàjiā!', '谢谢 + người được cảm ơn.'),
        order(['小语', '你好'], '你好小语', '你好，小语！', 'Nǐ hǎo, Xiǎoyǔ!', 'Chào + tên người.', alt=['小语你好'])]},
]}

# =============== KHOA CỬ ĐIỆN · kiểm tra Bài 1 (dạng HSK 3.0 cấp 1) ===============
khoa_cu = {'cast': ['wang', 'xiaoyu', 'xs'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'thẻ Từ mới ở Giảng Đường', 'note': 'Bài kiểm tra Bài 1 theo dạng đề HSK 1 (Nghe – Đọc – Viết), 27 điểm câu. Em làm một mạch, không mở lại slide. Từ 70 điểm trở lên là Đạt; cuối bài có bảng điểm từng phần để biết phần nào cần ôn.', 'items': [
        dict(type='ltf', w='老师', pic=IMG('53ab4f4d3d.webp', alt='cô Vương'), ans=True, ex='Ảnh là cô Vương, nghe 老师 lǎoshī (giáo viên). Đúng.'),
        dict(type='ltf', w='大家', pic=IMG('e93c061579.webp', alt='một người'), ans=False, ex='大家 dàjiā là mọi người; ảnh chỉ có một người. Sai.'),
        dict(type='ltf', w='同学', pic=IMG('397229c7f9.webp', alt='các bạn học'), ans=True, ex='同学 tóngxué: bạn học. Đúng.'),
        dict(type='ltf', w='你好', pic=IMG('c45d02c11e.webp', True, 'cánh cửa'), ans=False, ex='Nghe 你好 (xin chào); hình cánh cửa là 再见 (tạm biệt) ở slide từ vựng. Sai.')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và tình huống', 'go': 'Giảng Đường: bài khóa', 'items': [
        dict(type='lpic', au=K('k1-1'), zh='AI小语，你好！', p='AI Xiǎoyǔ, nǐ hǎo!', opts=[IMG('31e02b9631.webp'), IMG('7cb74fc16e.webp'), IMG('8af955b53a.webp')], ans=0,
             ex='Cô Vương chào trợ giảng AI Tiểu Ngữ trong văn phòng.'),
        dict(type='lpic', au=K('k3-3'), zh='同学们，再见！', p='Tóngxuémen, zàijiàn!', opts=[IMG('8af955b53a.webp'), IMG('31e02b9631.webp'), IMG('7cb74fc16e.webp')], ans=2,
             ex='Cô giáo đứng trước lớp chào tạm biệt các em.'),
        dict(type='lpic', au=K('k3-1'), zh='谢谢！', p='Xièxie!', opts=[IMG('c45d02c11e.webp', True), IMG('3c943f12da.webp', True), IMG('7a3cb8da9f.webp', True)], ans=1,
             ex='谢谢: cảm ơn — trái tim (biểu tượng ở slide 谢谢).')]},
    {'t': 'Phần 3 · Nghe câu, chọn câu đáp lại', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: phản xạ hội thoại', 'go': 'Luận Đạo / đọc phân vai', 'items': [
        mcq('Nghe câu nói, chọn câu đáp lại phù hợp:', L := ['不客气！', '你好！', '再见！'], 0, 'Nghe: 谢谢！→ đáp: 不客气！', op=op(L), au=K('k3-1'), al='Nghe câu'),
        mcq('Nghe câu nói, chọn câu đáp lại phù hợp:', L := ['你好，小语！', '不客气！', '老师，再见！'], 0, 'Nghe: 你们好！(Tiểu Ngữ chào) → 你好，小语！', op=op(L), au=K('k2-3'), al='Nghe câu'),
        mcq('Nghe câu nói, chọn câu đáp lại phù hợp:', L := ['老师，您好！', '老师，再见！', '谢谢！'], 1, 'Nghe: 同学们，再见！→ 老师，再见！', op=op(L), au=K('k3-3'), al='Nghe câu'),
        mcq('Nghe câu nói, chọn câu đáp lại phù hợp:', L := ['老师好！', '不客气！', '再见！'], 0, 'Nghe: 大家好！(cô chào lớp) → 老师好！', op=op(L), au=K('k2-1'), al='Nghe câu')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: khởi động, Danh từ riêng', 'items': [
        mcq('Người trong ảnh là ai?', ['王老师', '小语', '同学们'], 0, '王老师 Wáng lǎoshī: cô Vương.', op=['Wáng lǎoshī', 'Xiǎoyǔ', 'tóngxuémen'], pic=IMG('53ab4f4d3d.webp')),
        mcq('Đây là ai?', ['王老师', '小语', '学生'], 1, '小语 Xiǎoyǔ: trợ giảng AI của lớp cô Vương.', op=['Wáng lǎoshī', 'Xiǎoyǔ', 'xuéshēng'], pic=IMG('a5ee276501.webp', True)),
        mcq('Chọn từ đúng với ảnh:', ['老师', '学生', '您'], 1, '学生 xuéshēng: học sinh, sinh viên.', op=['lǎoshī', 'xuéshēng', 'nín'], pic=IMG('675b18146f.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang: ngữ pháp 你/您, 们', 'items': [
        mcq(None, ['你', '您', '们'], 1, 'Chào thầy cô dùng 您 (kính trọng): 老师，您好！', op=['nǐ', 'nín', 'men'], zh='老师，___好！', qp='Lǎoshī, ___ hǎo!'),
        mcq(None, ['您', '们', '好'], 1, '同学 + 们 = 同学们 (các bạn học, các em).', op=['nín', 'men', 'hǎo'], zh='同学___，再见！', qp='Tóngxué___, zàijiàn!'),
        mcq(None, ['不客气', '再见', '你好'], 0, 'Đáp lời cảm ơn: 不客气！', op=['bú kèqi', 'zàijiàn', 'nǐ hǎo'], zh='A：谢谢！　B：___！', qp='A: Xièxie!  B: ___!'),
        mcq(None, ['大家', '您', '谢谢'], 0, 'Cô giáo chào cả lớp: 大家好！(您 chỉ một người).', op=['dàjiā', 'nín', 'xièxie'], zh='王老师（chào cả lớp）：___好！', qp='___ hǎo!')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Giảng Đường: bài khóa 1–3', 'items': [
        dict(type='match', pairs=[['老师，您好！', '同学们好！'], ['谢谢你们！', '不客气！'], ['王老师，再见！', '再见！'], ['AI小语，你好！', '王老师，你好！']],
             pp=[['Lǎoshī, nín hǎo!', 'Tóngxuémen hǎo!'], ['Xièxie nǐmen!', 'Bú kèqi!'], ['Wáng lǎoshī, zàijiàn!', 'Zàijiàn!'], ['AI Xiǎoyǔ, nǐ hǎo!', 'Wáng lǎoshī, nǐ hǎo!']],
             ex='Chào → chào lại; cảm ơn → 不客气; tạm biệt → 再见.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Trai / Cẩm Nang', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán (bật bàn phím tiếng Trung pinyin).', 'items': [
        order(['好', '您', '王老师'], '王老师您好', '王老师，您好！', 'Wáng lǎoshī, nín hǎo!', 'Gọi người trước + 您好.', alt=['您好王老师']),
        order(['们', '谢谢', '你'], '谢谢你们', '谢谢你们！', 'Xièxie nǐmen!', '谢谢 + 你们 (các bạn).'),
        dict(type='picw', pic=IMG('31e02b9631.webp'), q='Em là 小语. Viết câu chào cô Vương.', model='王老师，你好！', mp='Wáng lǎoshī, nǐ hǎo!',
             keys=[['王老师', '老师'], ['你好', '您好']], ex='Gọi người + 你好 / 您好.'),
        dict(type='picw', pic=IMG('7cb74fc16e.webp'), q='Hết giờ học, em chào tạm biệt cô giáo.', model='老师，再见！', mp='Lǎoshī, zàijiàn!',
             keys=[['老师'], ['再见']], ex='Gọi người + 再见.'),
        dict(type='rq', zh='谢谢！', p='Xièxie!', q='Gõ câu đáp lại.', model='不客气！', mp='Bú kèqi!', keys=[['不客气']], ex='Đáp lời cảm ơn: 不客气！')]},
]}

data = {'lesson': '1', 'cast': cast, 'halls': {'on-co': on_co, 'khoa-cu': khoa_cu}}
json.dump(data, open(B + 'skills-1.json', 'w'), ensure_ascii=False, indent=1)

# =============== THANH ĐĂNG · BTVN Buổi 5 (Bài 1) ===============
# Theo "Phân phối chương trình HSK1 28 buổi" (BTVN BUỔI 5_BÀI 1) + Phiếu bài tập tự luận Bài 1 của cô (đáp án theo phiếu đáp án).
MC2 = ['A. 老师，再见！', 'B. 不客气！', 'C. 你好！', 'D. 同学们好！']
hw = {'parts': [
    {'t': 'BT tự luận · 1. Viết phiên âm cho các từ sau (gõ dấu thanh hoặc số: lao3shi1)', 'items': [
        dict(id='q1', type='py', q='老师', acc=['lǎoshī'], a='lǎoshī', ex='老 thanh 3, 师 thanh 1.'),
        dict(id='q2', type='py', q='同学', acc=['tóngxué'], a='tóngxué', ex='同 thanh 2, 学 thanh 2.'),
        dict(id='q3', type='py', q='谢谢', acc=['xièxie'], a='xièxie', ex='谢谢 đọc nhẹ âm tiết sau (thanh nhẹ, không ghi dấu).'),
        dict(id='q4', type='py', q='再见', acc=['zàijiàn'], a='zàijiàn', ex='再 thanh 4, 见 thanh 4.'),
        dict(id='q5', type='py', q='大家', acc=['dàjiā'], a='dàjiā', ex='大 thanh 4, 家 thanh 1.'),
        dict(id='q6', type='py', q='不客气', acc=['bú kèqi'], a='bú kèqi', ex='不 biến điệu thành bú trước thanh 4 (客 kè); 气 thanh nhẹ.')]},
    {'t': 'BT tự luận · 2. Ghép câu ở cột trái với câu đáp lời phù hợp ở cột phải', 'items': [
        dict(id='q7', type='mc', q='谢谢！', opts=MC2, a=MC2[1], ex='谢谢！— 不客气！'),
        dict(id='q8', type='mc', q='老师好！', opts=MC2, a=MC2[3], ex='老师好！— 同学们好！'),
        dict(id='q9', type='mc', q='同学们，再见！', opts=MC2, a=MC2[0], ex='同学们，再见！— 老师，再见！'),
        dict(id='q10', type='mc', q='小语，你好！', opts=MC2, a=MC2[2], ex='小语，你好！— 你好！')]},
    {'t': 'BT tự luận · 3. Hoàn thành đoạn hội thoại sau (gõ chữ Hán)', 'items': [
        dict(id='q11', type='text', q='（Trên lớp）王老师：大家好！　学生们：(1) ______！', acc=['老师好', '王老师好', '老师，您好', '王老师，您好', '老师您好', '王老师您好'], a='老师好', ex='老师好！(chấp nhận: 王老师好！/ 老师，您好！)'),
        dict(id='q12', type='text', q='（Hết giờ học）王老师：同学们，(2) ______！', acc=['再见'], a='再见', ex='同学们，再见！'),
        dict(id='q13', type='text', q='（Hết giờ học）学生们：(3) ______！', acc=['老师，再见', '王老师，再见', '老师再见', '王老师再见'], a='老师，再见', ex='老师，再见！(chấp nhận: 王老师，再见！)'),
        dict(id='q14', type='text', q='（Sau giờ học, Annie cảm ơn trợ giảng AI Tiểu Ngữ）安妮：小语，(4) ______！', acc=['谢谢'], a='谢谢', ex='小语，谢谢！'),
        dict(id='q15', type='text', q='小语：(5) ______！', acc=['不客气'], a='不客气', ex='不客气！')]},
    {'t': 'Bài tập khuyến khích · Gõ lại ba bài khóa bài 1', 'items': [
        dict(id='q16', type='essay', q='Gõ lại ba bài khóa bài 1 (chữ Hán).',
             ex='课文1：AI小语，你好！ 王老师，你好！ 课文2：大家好！ 老师，您好！ 你们好！ 你好，小语！ 课文3：谢谢！ 不客气！ 同学们，再见！ 老师，再见！')]},
    {'t': 'Nộp trên Google Classroom', 'items': [
        dict(id='q17', type='photo', q='Bắt buộc: Quay video đọc lại ba bài khóa bài 1.'),
        dict(id='q18', type='photo', q='Bắt buộc: Luyện viết và học thuộc từ mới bài 1 (luyện viết trong vở tập viết).'),
        dict(id='q19', type='photo', q='Khuyến khích: Chép trước từ vựng bài 2.')]},
]}
p = B + '1.json'; d = json.load(open(p)); d['homework'] = hw
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('Ôn Cố', sum(len(x['items']) for x in on_co['parts']), 'câu · Khoa Cử', sum(len(x['items']) for x in khoa_cu['parts']), 'câu · BTVN', sum(len(x['items']) for x in hw['parts']), 'câu')
