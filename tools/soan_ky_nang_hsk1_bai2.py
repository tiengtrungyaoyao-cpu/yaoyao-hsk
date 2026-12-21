"""HSK 1 · Bài 2 (我叫李文): các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-1/skills-2.json.
Chỉ dùng từ đã học Bài 1–2, kiểm bằng tools/tu_hsk1.py. Cô chốt 21/12/2026: trộn cả kiến thức CŨ (Bài 1) vào các gian.
Âm: âm sách (w-*.mp3, k*-*.mp3 của Bài 1, 2) khi có; câu mới đọc máy (tools/skills_audio.py) rồi kiểm ASR.
Chạy: python3 tools/soan_ky_nang_hsk1_bai2.py && python3 tools/skills_audio.py content/hsk-1/skills-2.json && python3 tools/hz_data.py /tmp/hw/package"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk1 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-1/')
M = 'media/2/'; M1 = 'media/1/'
IMG = lambda f, fit=False, alt='', m=M: dict(img=m + f, fit=1, alt=alt) if fit else dict(img=m + f, alt=alt)
K = lambda f: M + f + '.mp3'
cast = {
    'wang': {'img': 'content/hsk-1/' + M + 'av-wangyifei.webp', 'zh': '王一飞', 'p': 'Wáng Yīfēi', 'vi': 'cô Vương Nhất Phi', 'v': 'F'},
    'chen': {'img': 'content/hsk-1/' + M + 'av-chentianzhong.webp', 'zh': '陈天中', 'p': 'Chén Tiānzhōng', 'vi': 'Trần Thiên Trung', 'v': 'M'},
    'an': {'img': 'content/hsk-1/' + M + 'av-anni.webp', 'zh': '安妮', 'p': 'Ānní', 'vi': 'Annie', 'v': 'F3'},
    'bai': {'img': 'content/hsk-1/' + M + 'av-baijiayue.webp', 'zh': '白家月', 'p': 'Bái Jiāyuè', 'vi': 'Bạch Gia Nguyệt', 'v': 'F2'},
    'li': {'img': 'content/hsk-1/' + M + 'av-liwen.webp', 'zh': '李文', 'p': 'Lǐ Wén', 'vi': 'Lý Văn', 'v': 'M2'},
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
AV = lambda k: IMG(f'av-{k}.webp', True)

# ===================== 闻声 · VẤN THANH (nghe) =====================
van_thanh = {'cast': ['wang', 'chen', 'an', 'bai', 'li'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('请问', ['xin hỏi', 'xin lỗi', 'cảm ơn', 'tạm biệt'], 0, '请问 qǐngwèn: xin hỏi.'),
        lw('名字', ['bạn học', 'tên', 'học sinh', 'gì, cái gì'], 1, '名字 míngzi: tên.'),
        lw('对不起', ['không sao', 'đừng khách sáo', 'xin lỗi', 'xin hỏi'], 2, '对不起 duìbuqǐ: xin lỗi.'),
        lw('高兴', ['rất', 'quen', 'cũng', 'vui, vui vẻ'], 3, '高兴 gāoxìng: vui.'),
        lw('认识', ['quen, làm quen', 'gọi là', 'là', 'không'], 0, '认识 rènshi: quen, làm quen.'),
        lw('也', ['rất', 'cũng', 'không', 'là'], 1, '也 yě: cũng.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('高兴', IMG('h-gaoxing.webp', True), True, '高兴 gāoxìng: vui vẻ.'),
        ltf('对不起', IMG('h-renshi.webp', True), False, 'Câu nghe là 对不起 (xin lỗi); ảnh là 认识 (làm quen).'),
        ltf('名字', IMG('h-mingzi.webp', True), True, '名字 míngzi: tên (danh thiếp có tên).'),
        ltf('认识', IMG('h-duibuqi.webp', True), False, 'Câu nghe là 认识 (làm quen); ảnh là 对不起 (xin lỗi).'),
        ltf('老师', AV('wangyifei'), True, 'Ôn Bài 1 · 老师 lǎoshī: cô giáo (王一飞).')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('chen', '我叫陈天中。', 'Wǒ jiào Chén Tiānzhōng.', [AV('chentianzhong'), AV('liwen'), AV('baijiayue')], 0, 'Người nói tên là 陈天中.'),
        lpic('bai', '我不是安妮，我是白家月。', 'Wǒ bú shì Ānní, wǒ shì Bái Jiāyuè.', [AV('anni'), AV('baijiayue'), AV('wangyifei')], 1, '我是白家月 — không phải 安妮.'),
        lpic('li', '对不起！', 'Duìbuqǐ!', [IMG('h-gaoxing.webp', True), IMG('h-mingzi.webp', True), IMG('h-duibuqi.webp', True)], 2, '对不起: xin lỗi.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([('wang', '请问，你叫什么名字？', 'Qǐngwèn, nǐ jiào shénme míngzi?'), ('li', '我叫李文。', 'Wǒ jiào Lǐ Wén.')],
            ['学生叫李文。', '学生叫陈天中。', '老师叫李文。'], ['Xuésheng jiào Lǐ Wén.', 'Xuésheng jiào Chén Tiānzhōng.', 'Lǎoshī jiào Lǐ Wén.'], 0, '我叫李文.'),
        ldq([('chen', '你好，白家月！', 'Nǐ hǎo, Bái Jiāyuè!'), ('an', '我不是白家月，我是安妮。', 'Wǒ bú shì Bái Jiāyuè, wǒ shì Ānní.')],
            ['安妮叫白家月。', '安妮不是白家月。', '陈天中是安妮。'], ['Ānní jiào Bái Jiāyuè.', 'Ānní bú shì Bái Jiāyuè.', 'Chén Tiānzhōng shì Ānní.'], 1, '我不是白家月，我是安妮.'),
        ldq([('li', '对不起！', 'Duìbuqǐ!'), ('bai', '没事，没事！', 'Méishì, méishì!')],
            ['谢谢 — 不客气', '你好 — 你好', '对不起 — 没事'], ['xièxie — bú kèqi', 'nǐ hǎo — nǐ hǎo', 'duìbuqǐ — méishì'], 2, '对不起 → 没事 / 没关系.'),
        ldq([('an', '很高兴认识你。', 'Hěn gāoxìng rènshi nǐ.'), ('chen', '认识你我也很高兴。', 'Rènshi nǐ wǒ yě hěn gāoxìng.')],
            ['陈天中也很高兴。', '陈天中不高兴。', '安妮不高兴。'], ['Chén Tiānzhōng yě hěn gāoxìng.', 'Chén Tiānzhōng bù gāoxìng.', 'Ānní bù gāoxìng.'], 0, '我也很高兴.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['请问', '叫', '认识', '也'],
             tts=[dict(s='li', t='请问，你叫什么名字？', p='Qǐngwèn, nǐ jiào shénme míngzi?', gap='请问'),
                  dict(s='an', t='我叫安妮。', p='Wǒ jiào Ānní.', gap='叫'),
                  dict(s='li', t='安妮，很高兴认识你。', p='Ānní, hěn gāoxìng rènshi nǐ.', gap='认识'),
                  dict(s='an', t='认识你我也很高兴。', p='Rènshi nǐ wǒ yě hěn gāoxìng.', gap='也')],
             ex={'请问': '请问: xin hỏi', '叫': '我叫……: tôi tên là…', '认识': '很高兴认识你: rất vui được làm quen', '也': '我也很高兴: tôi cũng rất vui'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['wang', 'chen', 'bai', 'li'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('请问，你叫什么名字？', 'Qǐngwèn, nǐ jiào shénme míngzi?', 'Xin hỏi, em tên là gì?', K('k1-1')),
        say('我叫陈天中。', 'Wǒ jiào Chén Tiānzhōng.', 'Em tên là Trần Thiên Trung.', K('k1-2')),
        say('你好，安妮！', 'Nǐ hǎo, Ānní!', 'Chào Annie!', K('k2-1')),
        say('对不起！', 'Duìbuqǐ!', 'Xin lỗi bạn!', K('k2-3')),
        say('没关系！', 'Méi guānxi!', 'Không sao đâu!', K('k2-4')),
        say('很高兴认识你。', 'Hěn gāoxìng rènshi nǐ.', 'Rất vui được làm quen với bạn.', K('k3-3')),
        say('认识你我也很高兴。', 'Rènshi nǐ wǒ yě hěn gāoxìng.', 'Mình cũng rất vui được làm quen với bạn.', K('k3-4'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO nói, em đáp lại bằng câu của mình (dùng tên thật của em).', 'items': [
        chat('请问，你叫什么名字？', 'Qǐngwèn, nǐ jiào shénme míngzi?', '我叫阮文安。', "Wǒ jiào Ruǎn Wén'ān.", ['我叫', '叫'], ['我叫李文'], 'Trả lời: 我叫 + tên của em。'),
        chat('你好，安妮！', 'Nǐ hǎo, Ānní!', '我不是安妮，我是……。', 'Wǒ bú shì Ānní, wǒ shì …', ['我不是安妮', '我不是', '不是'], ['我不是安妮'],
             'Em không phải Annie: 我不是安妮，我是 + tên em。'),
        chat('对不起！', 'Duìbuqǐ!', '没关系！', 'Méi guānxi!', ['没关系', '没事'], ['没关系', '没事', '没事没事'], 'Đáp: 没关系！/ 没事！'),
        chat('很高兴认识你。', 'Hěn gāoxìng rènshi nǐ.', '认识你我也很高兴。', 'Rènshi nǐ wǒ yě hěn gāoxìng.', ['认识你', '我也很高兴', '也很高兴'], ['认识你我也很高兴', '我也很高兴'],
             'Đáp: 认识你我也很高兴。'),
        dict(q='Ôn Bài 1', **chat('谢谢！', 'Xièxie!', '不客气！', 'Bú kèqi!', ['不客气'], ['不客气'], 'Ôn Bài 1: 谢谢 → 不客气。'))]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('sbt-1.webp', True), model='很高兴认识你。', mp='Hěn gāoxìng rènshi nǐ.', keys=[['认识'], ['高兴']],
             tts=[L('yy', '很高兴认识你。', 'Hěn gāoxìng rènshi nǐ.')]),
        dict(type='picsay', pic=IMG('sbt-4.webp', True), model='对不起！', mp='Duìbuqǐ!', keys=[['对不起']], tts=[L('yy', '对不起！', 'Duìbuqǐ!')]),
        dict(type='picsay', pic=IMG('sbt-2.webp', True), model='老师，再见！', mp='Lǎoshī, zàijiàn!', keys=[['再见']], tts=[L('yy', '老师，再见！', 'Lǎoshī, zàijiàn!')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('大家好！我叫白家月。', 'Dàjiā hǎo! Wǒ jiào Bái Jiāyuè.', 'Chào mọi người! Mình tên là Bạch Gia Nguyệt.'),
       ('我是学生，我不是老师。', 'Wǒ shì xuésheng, wǒ bú shì lǎoshī.', 'Mình là học sinh, mình không phải giáo viên.'),
       ('王一飞是老师。', 'Wáng Yīfēi shì lǎoshī.', 'Vương Nhất Phi là cô giáo.'),
       ('李文是学生，陈天中也是学生。', 'Lǐ Wén shì xuésheng, Chén Tiānzhōng yě shì xuésheng.', 'Lý Văn là học sinh, Trần Thiên Trung cũng là học sinh.'),
       ('我们是同学。', 'Wǒmen shì tóngxué.', 'Chúng mình là bạn học.'),
       ('认识你们，我很高兴！', 'Rènshi nǐmen, wǒ hěn gāoxìng!', 'Được làm quen với các bạn, mình rất vui!')]
tang_thu = {'cast': ['bai'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: qǐngwèn', ['请问', '认识', '名字', '什么'], 0, '请问 qǐngwèn: xin hỏi.'),
        mcq('Chữ Hán của: duìbuqǐ', ['没关系', '不客气', '对不起', '没事'], 2, '对不起 duìbuqǐ: xin lỗi.'),
        mcq('Chữ Hán của: gāoxìng', ['认识', '高兴', '很', '也'], 1, '高兴 gāoxìng: vui.'),
        mcq('Chữ Hán của: jiào', ['是', '叫', '也', '不'], 1, '叫 jiào: gọi là, tên là.'),
        mcq('Phiên âm của 名字', ['míngzi', 'míngzì', 'mínzi', 'mǐngzi'], 0, '名字 míngzi (字 đọc nhẹ).', zh='名字', vi=True),
        mcq('Phiên âm của 不是', ['bù shì', 'bú shì', 'bǔ shì', 'bū shì'], 1, '不 trước thanh 4 → bú: bú shì.', zh='不是', vi=True),
        mcq('Phiên âm của 认识', ['rénshi', 'rènshí', 'rènshi', 'lènshi'], 2, '认识 rènshi.', zh='认识', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Bật/tắt phiên âm và nghĩa; nghe mẫu rồi tự đọc từng câu.', 'items': [
        dict(type='passage', title='自我介绍', lines=[dict(s='bai', t=t, p=p, vi=v) for t, p, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='白家月是老师。', p='Bái Jiāyuè shì lǎoshī.', ans=False, ex='我是学生，我不是老师.'),
        dict(type='rtf', zh='王一飞是老师。', p='Wáng Yīfēi shì lǎoshī.', ans=True, ex='王一飞是老师.'),
        dict(type='rtf', zh='陈天中也是学生。', p='Chén Tiānzhōng yě shì xuésheng.', ans=True, ex='陈天中也是学生.'),
        dict(type='rtf', zh='白家月不高兴。', p='Bái Jiāyuè bù gāoxìng.', ans=False, ex='我很高兴.')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='请问，老师叫什么名字？', p='Qǐngwèn, lǎoshī jiào shénme míngzi?', model='老师叫王一飞。', mp='Lǎoshī jiào Wáng Yīfēi.', keys=[['王一飞']], ex='王一飞是老师.'),
        dict(type='rq', zh='请问，你叫什么名字？', p='Qǐngwèn, nǐ jiào shénme míngzi?', model='我叫白家月。', mp='Wǒ jiào Bái Jiāyuè.', keys=[['我叫']], forbid=['什么'],
             ex='Trả lời theo đoạn văn: 我叫白家月。 (hoặc tên của em)')]},
    {'t': 'Phần 5 · Nối câu với câu đáp', 'items': [
        dict(type='match', pairs=[['你叫什么名字？', '我叫安妮。'], ['对不起！', '没关系！'], ['很高兴认识你。', '认识你我也很高兴。'], ['谢谢！', '不客气！']],
             pp=[['Nǐ jiào shénme míngzi?', 'Wǒ jiào Ānní.'], ['Duìbuqǐ!', 'Méi guānxi!'], ['Hěn gāoxìng rènshi nǐ.', 'Rènshi nǐ wǒ yě hěn gāoxìng.'],
                 ['Xièxie!', 'Bú kèqi!']],
             ex='Hỏi tên → 我叫……; 对不起 → 没关系; làm quen → 我也很高兴; 谢谢 (Bài 1) → 不客气.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='叫', p='jiào', vi='gọi là, tên là'), dict(type='stroke', ch='我', p='wǒ', vi='tôi'), dict(type='stroke', ch='是', p='shì', vi='là'),
        dict(type='stroke', ch='不', p='bù', vi='không'), dict(type='stroke', ch='也', p='yě', vi='cũng'), dict(type='stroke', ch='名', p='míng', vi='tên (名字)')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['叫', '李文', '我'], '我叫李文', '我叫李文。', 'Wǒ jiào Lǐ Wén.', 'S + 叫 + tên.'),
        order(['什么', '叫', '你', '名字'], '你叫什么名字', '你叫什么名字？', 'Nǐ jiào shénme míngzi?', '什么名字 đứng sau 叫.'),
        order(['不是', '我', '安妮'], '我不是安妮', '我不是安妮。', 'Wǒ bú shì Ānní.', '不 đứng trước 是.'),
        order(['高兴', '也', '我', '很'], '我也很高兴', '我也很高兴。', 'Wǒ yě hěn gāoxìng.', '也 đứng trước 很.'),
        order(['同学', '是', '我们', '也'], '我们也是同学', '我们也是同学。', 'Wǒmen yě shì tóngxué.', 'Ôn Bài 1 (们, 同学) + 也.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Xin hỏi, bạn tên là gì?', '请问，你叫什么名字？', 'Qǐngwèn, nǐ jiào shénme míngzi?', [['请问'], ['叫'], ['什么名字']], 'Hỏi tên: 请问，你叫什么名字？'),
        tr('Mình không phải là Annie.', '我不是安妮。', 'Wǒ bú shì Ānní.', [['不是'], ['安妮']], '不 đứng trước 是.', forbid=['是不']),
        tr('Rất vui được làm quen với bạn.', '很高兴认识你。', 'Hěn gāoxìng rènshi nǐ.', [['高兴'], ['认识']], '很高兴认识你。'),
        tr('Mình cũng là học sinh.', '我也是学生。', 'Wǒ yě shì xuésheng.', [['也是'], ['学生']], '也 đứng sau chủ ngữ, trước 是.', forbid=['也我'])]},
    {'t': 'Phần 4 · Nhìn tranh viết câu (gõ chữ Hán)', 'items': [
        dict(type='picw', q='Bạn này tự giới thiệu với cả lớp. Viết câu bạn ấy nói (tên: 白家月).', pic=IMG('sbt-3.webp', True), model='大家好，我叫白家月。',
             mp='Dàjiā hǎo, wǒ jiào Bái Jiāyuè.', keys=[['叫', '是'], ['白家月']], ex='Ví dụ: 大家好，我叫白家月。'),
        dict(type='picw', q='Bạn nhỏ làm rơi đồ của bạn. Bạn ấy nói gì?', pic=IMG('h-duibuqi.webp', True), model='对不起！', mp='Duìbuqǐ!', keys=[['对不起']],
             ex='对不起！ — đáp lại: 没关系！')]},
]}

# ===================== 温故 · ÔN CỐ (ôn Bài 1 + nối với Bài 2) =====================
on_co = {'cast': ['wang', 'an', 'li'], 'parts': [
    {'t': 'Phần 1 · Ôn Bài 1: nghe từ, chọn nghĩa', 'k': 'Ôn từ vựng Bài 1', 'go': 'Bài 1: Cẩm Nang', 'items': [
        lw('老师', ['học sinh', 'thầy giáo, cô giáo', 'bạn học', 'mọi người'], 1, '老师 lǎoshī: thầy giáo, cô giáo.'),
        lw('同学', ['bạn học', 'cảm ơn', 'tạm biệt', 'học sinh'], 0, '同学 tóngxué: bạn học.'),
        lw('不客气', ['xin lỗi', 'không sao', 'đừng khách sáo', 'cảm ơn'], 2, '不客气 bú kèqi: đừng khách sáo.'),
        lw('大家', ['các bạn', 'ông, bà (kính trọng)', 'học sinh', 'mọi người'], 3, '大家 dàjiā: mọi người.')]},
    {'t': 'Phần 2 · Ôn Bài 1: chào hỏi', 'k': 'Ôn Bài 1', 'go': 'Bài 1: Giảng Đường', 'items': [
        mcq(None, ['您', '你们', '大家'], 0, 'Chào thầy cô dùng 您: 老师，您好！', op=['nín', 'nǐmen', 'dàjiā'], zh='老师，＿＿好！', qp='Lǎoshī, ＿＿ hǎo!'),
        mcq('Bạn nói “谢谢！”, em đáp:', ['再见！', '不客气！', '你好！'], 1, '谢谢 → 不客气.', op=['Zàijiàn!', 'Bú kèqi!', 'Nǐ hǎo!']),
        mcq('Cô giáo chào: “同学们好！”. Cả lớp đáp:', ['老师好！', '大家好！', '谢谢！'], 0, 'Học sinh chào cô: 老师好！', op=['Lǎoshī hǎo!', 'Dàjiā hǎo!', 'Xièxie!']),
        mcq(None, ['们', '你', '好'], 0, '同学 + 们 = các bạn học.', op=['men', 'nǐ', 'hǎo'], zh='同学＿＿，再见！', qp='Tóngxué＿＿, zàijiàn!')]},
    {'t': 'Phần 3 · Bài 2: chọn đúng', 'k': 'Ngữ pháp Bài 2', 'go': 'Cẩm Nang Bài 2', 'items': [
        mcq(None, ['不', '也', '很'], 0, '不 phủ định, đứng trước 是.', op=['bù', 'yě', 'hěn'], zh='我＿＿是安妮，我是白家月。', qp='Wǒ ＿＿ shì Ānní, wǒ shì Bái Jiāyuè.'),
        mcq(None, ['也', '很', '不'], 1, '也 + 很 + tính từ.', op=['yě', 'hěn', 'bù'], zh='认识你我也＿＿高兴。', qp='Rènshi nǐ wǒ yě ＿＿ gāoxìng.'),
        mcq('Câu nào đúng?', ['也我是学生。', '我是也学生。', '我也是学生。'], 2, '也 đứng sau chủ ngữ, trước động từ.'),
        mcq('不是 đọc là:', ['bù shì', 'bú shì', 'bǔ shì'], 1, '不 trước thanh 4 đổi thành bú.', vi=True)]},
    {'t': 'Phần 4 · Nối hai bài: sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['你们', '高兴', '认识', '很'], '很高兴认识你们', '很高兴认识你们。', 'Hěn gāoxìng rènshi nǐmen.', 'Bài 1 (你们) + Bài 2.'),
        order(['老师', '我', '不是'], '我不是老师', '我不是老师。', 'Wǒ bú shì lǎoshī.', 'S + 不是 + O.'),
        order(['也', '学生', '我们', '是'], '我们也是学生', '我们也是学生。', 'Wǒmen yě shì xuésheng.', '也 trước 是.')]},
]}

# ===================== 科举 · KHOA CỬ (dạng HSK 3.0 cấp 1, trộn Bài 1) =====================
khoa_cu = {'cast': ['wang', 'chen', 'an', 'bai', 'li'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('名字', IMG('h-mingzi.webp', True), True, '名字 míngzi: tên.'),
        ltf('高兴', IMG('h-renshi.webp', True), False, 'Câu nghe là 高兴 (vui); ảnh là 认识 (làm quen).'),
        ltf('对不起', IMG('h-duibuqi.webp', True), True, '对不起 duìbuqǐ: xin lỗi.'),
        ltf('认识', IMG('h-gaoxing.webp', True), False, 'Câu nghe là 认识; ảnh là 高兴 (vui).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('an', '我叫安妮。', 'Wǒ jiào Ānní.', [AV('baijiayue'), AV('anni'), AV('chentianzhong')], 1, '我叫安妮.'),
        lpic('wang', '同学们，再见！', 'Tóngxuémen, zàijiàn!', [IMG('sbt-2.webp', True), IMG('sbt-1.webp', True), IMG('sbt-4.webp', True)], 0, 'Ôn Bài 1: 再见 — chào tạm biệt.'),
        lpic('li', '很高兴认识你。', 'Hěn gāoxìng rènshi nǐ.', [IMG('sbt-4.webp', True), IMG('sbt-3.webp', True), IMG('sbt-1.webp', True)], 2, 'Bắt tay làm quen: 很高兴认识你.')]},
    {'t': 'Phần 3 · Nghe câu, chọn câu đáp lại', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['我叫陈天中。', '没关系！', '不客气！'], 0, '请问，你叫什么名字？→ 我叫陈天中。', op=['Wǒ jiào Chén Tiānzhōng.', 'Méi guānxi!', 'Bú kèqi!'], au=K('k1-1'), al='Nghe câu'),
        mcq(None, ['谢谢！', '没关系！', '你好！'], 1, '对不起！→ 没关系！', op=['Xièxie!', 'Méi guānxi!', 'Nǐ hǎo!'], au=K('k2-3'), al='Nghe câu'),
        mcq(None, ['再见！', '我不是安妮。', '认识你我也很高兴。'], 2, '很高兴认识你。→ 认识你我也很高兴。', op=['Zàijiàn!', 'Wǒ bú shì Ānní.', 'Rènshi nǐ wǒ yě hěn gāoxìng.'],
            au=K('k3-3'), al='Nghe câu'),
        mcq(None, ['不客气！', '对不起！', '我叫李文。'], 0, 'Ôn Bài 1: 谢谢！→ 不客气！', op=['Bú kèqi!', 'Duìbuqǐ!', 'Wǒ jiào Lǐ Wén.'], au=M1 + 'k3-1.mp3', al='Nghe câu')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['请问', '谢谢', '再见'], 0, '请问 qǐngwèn: xin hỏi (giơ tay hỏi).', op=['qǐngwèn', 'xièxie', 'zàijiàn'], pic=IMG('h-qingwen.webp', True)),
        mcq('Chọn từ đúng với ảnh:', ['对不起', '高兴', '名字'], 1, '高兴 gāoxìng: vui.', op=['duìbuqǐ', 'gāoxìng', 'míngzi'], pic=IMG('h-gaoxing.webp', True)),
        mcq('Chọn từ đúng với ảnh:', ['认识', '叫', '没关系'], 2, '没关系 méi guānxi: không sao.', op=['rènshi', 'jiào', 'méi guānxi'], pic=IMG('h-meiguanxi.webp', True))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['名字', '老师', '学生'], 0, '你叫什么名字？', op=['míngzi', 'lǎoshī', 'xuésheng'], zh='你叫什么＿＿？', qp='Nǐ jiào shénme ＿＿?'),
        mcq(None, ['不', '也', '很'], 0, '我不是老师，我是学生。', op=['bù', 'yě', 'hěn'], zh='我＿＿是老师，我是学生。', qp='Wǒ ＿＿ shì lǎoshī, wǒ shì xuésheng.'),
        mcq(None, ['很', '也', '不'], 1, '也: cũng.', op=['hěn', 'yě', 'bù'], zh='李文是学生，白家月＿＿是学生。', qp='Lǐ Wén shì xuésheng, Bái Jiāyuè ＿＿ shì xuésheng.'),
        mcq(None, ['好', '是', '叫'], 0, 'Ôn Bài 1: 老师，您好！', op=['hǎo', 'shì', 'jiào'], zh='老师，您＿＿！', qp='Lǎoshī, nín ＿＿!')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['请问，你叫什么名字？', '我叫白家月。'], ['你好，安妮！', '我不是安妮，我是白家月。'], ['对不起！', '没事，没事！'], ['同学们，再见！', '老师，再见！']],
             pp=[['Qǐngwèn, nǐ jiào shénme míngzi?', 'Wǒ jiào Bái Jiāyuè.'], ['Nǐ hǎo, Ānní!', 'Wǒ bú shì Ānní, wǒ shì Bái Jiāyuè.'], ['Duìbuqǐ!', 'Méishì, méishì!'],
                 ['Tóngxuémen, zàijiàn!', 'Lǎoshī, zàijiàn!']],
             ex='Hỏi tên → 我叫……; gọi nhầm → 我不是……; 对不起 → 没事; 再见 → 再见.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['认识', '高兴', '你', '很'], '很高兴认识你', '很高兴认识你。', 'Hěn gāoxìng rènshi nǐ.', 'Câu làm quen.'),
        order(['是', '也', '王老师', '我'], '我也是王老师', '我也是王老师。', 'Wǒ yě shì Wáng lǎoshī.', '也 trước 是.'),
        tr('Mình tên là Lý Văn.', '我叫李文。', 'Wǒ jiào Lǐ Wén.', [['叫'], ['李文']], 'S + 叫 + tên.'),
        tr('Mình không phải là giáo viên.', '我不是老师。', 'Wǒ bú shì lǎoshī.', [['不是'], ['老师']], '不 trước 是.'),
        dict(type='rq', zh='请问，你叫什么名字？', p='Qǐngwèn, nǐ jiào shénme míngzi?', model='我叫阮文安。', mp="Wǒ jiào Ruǎn Wén'ān.", keys=[['我叫']], forbid=['什么'],
             ex='Trả lời thật: 我叫 + tên của em。')]},
]}
khoa_cu['parts'][6]['items'][1] = order(['是', '也', '学生', '我'], '我也是学生', '我也是学生。', 'Wǒ yě shì xuésheng.', '也 trước 是.')

data = {'lesson': '2', 'cast': cast, 'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                                              'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': on_co, 'khoa-cu': khoa_cu}}
bad = []
def chk(t):
    if isinstance(t, str) and re.search('[一-鿿]', t):
        b = kiem(re.sub(r'阮文安|……', '', t), 3)
        if b: bad.append((t, b))
VOC = {v['h']: v['a'] for v in json.load(open(B + '2.json'))['vocab']}
VOC1 = {v['h']: v['a'] for v in json.load(open(B + '1.json'))['vocab']}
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
            if it.get('type') in ('lw', 'ltf') and it['w'] not in VOC:  # từ Bài 1: dùng âm sách Bài 1
                it['au'] = VOC1[it['w']]
if bad: print('!! vượt từ đã học:', bad)
json.dump(data, open(B + 'skills-2.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
