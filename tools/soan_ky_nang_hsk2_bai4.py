"""HSK 2 · Bài 4 (你穿红色的很好看): soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-2/skills-3.json.
Khung chép tools/soan_ky_nang_hsk2_bai6.py. HSK 2 KHÔNG phiên âm ở bài luyện tập (`noPy: true`, bỏ mọi trường phiên âm).
Chỉ dùng từ HSK 1 + HSK 2 Bài 1–4 (kiểm bằng tools/tu_hsk2.py, script tự chặn từ bài sau).
Ôn Cố: ôn Bài 3 (âm sách media/3/w-*.mp3) + nối với Bài 4.
Chạy: python3 tools/soan_ky_nang_hsk2_bai4.py && python3 tools/skills_audio.py content/hsk-2/skills-4.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
M = 'media/4/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'wyx': {'img': 'content/hsk-2/' + M + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'xx': {'img': 'content/hsk-2/' + M + 'av-liuxiaoxue.webp', 'zh': '刘小雪', 'p': 'Liú Xiǎoxuě', 'vi': 'Lưu Tiểu Tuyết', 'v': 'F2'},
    'liu': {'img': 'content/hsk-2/media/3/av-liuming.webp', 'zh': '刘明', 'p': 'Liú Míng', 'vi': 'Lưu Minh', 'v': 'M'},
    'an': {'img': 'content/hsk-2/media/2/av-anni.webp', 'zh': '安妮', 'p': 'Ānnī', 'vi': 'An Ni', 'v': 'F2'},
    'lw': {'img': 'img/nv/mac.webp', 'zh': '李文', 'p': 'Lǐ Wén', 'vi': 'Lý Văn', 'v': 'M'},
    'yy': {'img': 'img/nv/yaoyao.webp', 'zh': '瑶瑶', 'p': 'Yáoyao', 'vi': 'YAOYAO', 'v': 'F'},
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
van_thanh = {'cast': ['wyx', 'xx', 'liu', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('商场', ['trung tâm thương mại', 'trường học', 'bệnh viện', 'nhà ga'], 0, '商场: trung tâm thương mại.'),
        lw('裤子', ['cặp sách', 'quần', 'quần áo', 'màu sắc'], 1, '裤子: quần.'),
        lw('试', ['mặc', 'mua', 'thử', 'bán'], 2, '试: thử.'),
        lw('颜色', ['màu đỏ', 'màu đen', 'màu trắng', 'màu sắc'], 3, '颜色: màu sắc.'),
        lw('因为', ['bởi vì', 'cho nên', 'tại sao', 'nhưng'], 0, '因为: bởi vì.'),
        lw('更', ['rất', 'càng, hơn', 'cũng', 'đều'], 1, '更: càng, hơn.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('书包', IMG('h-shubao.webp'), True, '书包: cặp sách.'),
        ltf('裤子', IMG('h-shangchang.webp'), False, 'Câu nghe là 裤子 (quần); ảnh là 商场 (trung tâm thương mại).'),
        ltf('绿色', IMG('h-lvse.webp'), True, '绿色: màu xanh lá.'),
        ltf('黑色', IMG('h-baise.webp'), False, 'Câu nghe là 黑色 (màu đen); ảnh là 白色 (màu trắng).'),
        ltf('试', IMG('h-shi.webp'), True, '试: thử (thử quần áo).')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('xx', '我想买一条裤子。', [IMG('h-shubao.webp'), IMG('h-kuzi.webp'), IMG('h-yanse.webp')], 1, '一条裤子: một cái quần.'),
        lpic('wyx', '我们过去看看吧。', [IMG('h-guoqu.webp'), IMG('h-shi.webp'), IMG('h-lvse.webp')], 0, '过去: đi sang (bên kia).'),
        lpic('liu', '这个书包是黑色的。', [IMG('h-hongse.webp'), IMG('h-baise.webp'), IMG('h-heise.webp')], 2, '黑色的: màu đen.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([L('xx', '妈妈，你来过这个商场吗？'), L('wyx', '没来过，我们进去看看吧。')],
            ['妈妈没来过这个商场。', '妈妈来过这个商场。', '她们不想进去。'], 0, '没来过: chưa từng đến.'),
        ldq([L('lw', '你为什么晚上不喝茶？'), L('liu', '因为我晚上想早点儿睡觉。')],
            ['刘明晚上很喜欢喝茶。', '刘明晚上想早点儿睡觉。', '刘明不想睡觉。'], 1, '因为……: nói nguyên nhân.'),
        ldq([L('wyx', '红色的、白色的，你想买哪个？'), L('xx', '白色的吧，我觉得白色的更好看。')],
            ['她想买红色的。', '她两个都想买。', '她觉得白色的更好看。'], 2, '白色的更好看: màu trắng đẹp hơn.'),
        ldq([L('liu', '你去过西安吗？'), L('lw', '去过，所以我知道那儿很不错。')],
            ['李文去过西安。', '李文没去过西安。', '李文不喜欢西安。'], 0, '去过: đã từng đi.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['过', '颜色', '试', '更', '所以'],
             tts=[dict(s='wyx', t='这条裤子的颜色很好看。', gap='颜色'),
                  dict(s='xx', t='我没穿过红色的裤子。', gap='过'),
                  dict(s='wyx', t='那你试试吧。', gap='试'),
                  dict(s='xx', t='妈妈，我觉得这条更好看。', gap='更'),
                  dict(s='wyx', t='因为这几天东西很便宜，所以我们买两条吧。', gap='所以')],
             ex={'颜色': 'màu sắc', '过': 'V + 过: đã từng', '试': 'thử', '更': 'càng, hơn', '所以': '因为……所以……'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['wyx', 'xx', 'liu', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('妈妈，我们来过这家商场吗？', 'Mẹ ơi, mình đã từng đến trung tâm này chưa ạ?', K('k1-1')),
        say('我们进去看看吧。', 'Mình vào xem một chút nhé.', K('k1-3')),
        say('我想买条裤子。', 'Con muốn mua một cái quần.', K('k1-5')),
        say('因为我喜欢白色啊！', 'Vì con thích màu trắng mà!', K('k2-3')),
        say('就是因为没穿过，所以要试试啊！', 'Chính vì chưa từng mặc nên mới phải thử chứ!', K('k2-6')),
        say('好，那边卖书包，我们过去看看吧。', 'Được, đằng kia bán cặp sách, mình sang đó xem nhé.', K('k3-2')),
        say('不错，我也觉得绿色的更好看。', 'Đẹp đấy, mẹ cũng thấy màu xanh lá đẹp hơn.', K('k3-6'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [
        chat('你去过中国吗？', '我去过中国。/ 我没去过中国。', ['去过', '没去过'], ['我去过中国', '我没去过中国'], 'Dùng V + 过; phủ định 没 + V + 过.'),
        chat('你喜欢什么颜色？', '我喜欢红色。', ['喜欢', '色'], ['我喜欢红色', '我喜欢白色'], '我喜欢 + màu.'),
        chat('你为什么学习汉语？', '因为我喜欢中国，所以学习汉语。', ['因为', '喜欢'], ['因为我喜欢中国'], 'Trả lời bằng 因为……(所以……).'),
        chat('红色的和黑色的，你觉得哪个更好看？', '我觉得红色的更好看。', ['更好看', '的'], ['我觉得红色的更好看', '我觉得黑色的更好看'], 'Cụm chữ 的 + 更好看.'),
        chat('你吃过北京烤鸭吗？', '我吃过，很好吃。', ['吃过', '没吃过'], ['我吃过', '我没吃过'], 'V + 过.')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('mt-2.webp'), model='我喜欢红色的。', keys=[['红色']], tts=[L('yy', '我喜欢红色的。')]),
        dict(type='picsay', pic=IMG('mt-3.webp'), model='因为她生病了，所以没去上班。', keys=[['因为', '所以']], tts=[L('yy', '因为她生病了，所以没去上班。')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('星期六，我和朋友去了一家新开的商场。', 'Thứ Bảy, tôi và bạn đi một trung tâm thương mại mới mở.'),
       ('因为是新开的，所以东西都很便宜。', 'Vì mới mở nên đồ đều rất rẻ.'),
       ('我想买一个书包，朋友想买一条裤子。', 'Tôi muốn mua một chiếc cặp, bạn tôi muốn mua một chiếc quần.'),
       ('书包有红色的、黑色的、绿色的，', 'Cặp có màu đỏ, màu đen, màu xanh lá,'),
       ('我觉得绿色的更好看。', 'tôi thấy màu xanh lá đẹp hơn.'),
       ('朋友没穿过白色的裤子，她试了试，', 'Bạn tôi chưa từng mặc quần trắng, bạn ấy thử một chút,'),
       ('我们都觉得很好看。', 'chúng tôi đều thấy rất đẹp.')]
tang_thu = {'cast': ['xx'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: shāngchǎng', ['商场', '书包', '颜色', '所以'], 0, 'shāngchǎng = 商场.'),
        mcq('Chữ Hán của: jìnqu', ['过去', '进去', '出去', '回去'], 1, 'jìnqu = 进去.'),
        mcq('Chữ Hán của: suǒyǐ', ['因为', '颜色', '所以', '裤子'], 2, 'suǒyǐ = 所以.'),
        mcq('Chữ Hán của: hēisè', ['红色', '白色', '绿色', '黑色'], 3, 'hēisè = 黑色.'),
        mcq('Phiên âm của 绿色', ['lǜsè', 'lùsè', 'lǚsè', 'lǜshè'], 0, '绿 đọc lǜ (có hai chấm trên u).', zh='绿色', vi=True),
        mcq('Phiên âm của 条', ['diáo', 'tiáo', 'tiǎo', 'qiáo'], 1, '条 đọc tiáo (thanh 2).', zh='条', vi=True),
        mcq('Phiên âm của 更', ['gēng', 'gěng', 'gèng', 'kèng'], 2, '更 (càng) đọc gèng (thanh 4).', zh='更', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [
        dict(type='passage', title='去商场', lines=[dict(s='xx', t=t, vi=v) for t, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='她们星期六去了商场。', ans=True, ex='星期六，我和朋友去了一家新开的商场。'),
        dict(type='rtf', zh='商场的东西很贵。', ans=False, ex='因为是新开的，所以东西都很便宜。'),
        dict(type='rtf', zh='她觉得绿色的书包更好看。', ans=True, ex='我觉得绿色的更好看。'),
        dict(type='rtf', zh='朋友穿过很多白色的裤子。', ans=False, ex='朋友没穿过白色的裤子。')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='商场的东西为什么很便宜？', model='因为商场是新开的。', keys=[['新开']], ex='因为是新开的，所以东西都很便宜。'),
        dict(type='rq', zh='朋友想买什么？', model='她想买一条裤子。', keys=[['裤子']], ex='朋友想买一条裤子。'),
        dict(type='rq', zh='书包有什么颜色的？', model='有红色的、黑色的、绿色的。', keys=[['红色'], ['黑色'], ['绿色']], ex='书包有红色的、黑色的、绿色的。')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['你来过这家商场吗？', '没来过，这是新开的。'], ['你为什么还买白色的？', '因为我喜欢白色啊！'], ['你想买哪个书包？', '绿色的吧。'], ['红色的好看吗？', '你试试就知道了。']],
             ex='来过吗 → 没来过; 为什么 → 因为; 哪个 → 绿色的; 好看吗 → 试试.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='红', vi='đỏ'), dict(type='stroke', ch='白', vi='trắng'), dict(type='stroke', ch='色', vi='màu'),
        dict(type='stroke', ch='绿', vi='xanh lá'), dict(type='stroke', ch='试', vi='thử'), dict(type='stroke', ch='更', vi='càng, hơn')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['中国', '我', '去过'], '我去过中国', '我去过中国。', 'S + V + 过 + O.'),
        order(['没', '我', '红色的裤子', '穿过'], '我没穿过红色的裤子', '我没穿过红色的裤子。', 'Phủ định: 没 + V + 过 (vẫn giữ 过).'),
        order(['所以', '因为', '下雨了', '我们没出去'], '因为下雨了所以我们没出去', '因为下雨了，所以我们没出去。', '因为 + nguyên nhân, 所以 + kết quả.'),
        order(['更好看', '我觉得', '绿色的'], '我觉得绿色的更好看', '我觉得绿色的更好看。', 'Cụm chữ 的 + 更 + tính từ.'),
        order(['看看', '我们', '进去', '吧'], '我们进去看看吧', '我们进去看看吧。', '进去 + V lặp lại.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Tôi đã từng ăn sủi cảo.', '我吃过饺子。', [['吃过'], ['饺子']], 'V + 过: đã từng.'),
        tr('Tôi muốn mua một cái quần.', '我想买一条裤子。', [['条'], ['裤子']], 'Lượng từ của quần: 条.'),
        tr('Vì tôi thích màu trắng nên tôi mua cái màu trắng.', '因为我喜欢白色，所以我买白色的。', [['因为'], ['所以'], ['白色']], '因为……所以…….'),
        tr('Bạn thử cái màu đỏ kia đi.', '你试试那个红色的吧。', [['试'], ['红色的']], '试试 + cụm chữ 的.')]},
    {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [
        tr('Nhìn tranh, viết một câu có “过”.', '她们去过北京。', [['过'], ['北京']], 'V + 过: đã từng đi Bắc Kinh.', pic=IMG('mt-1.webp'))]},
]}

# ===================== 温故 · ÔN CỐ (Bài 3 + Bài 4) =====================
A3 = lambda f: f'media/3/{f}.mp3'
on_co = {'cast': ['wyx', 'xx', 'liu', 'lw'], 'parts': [
    {'t': 'Phần 1 · Ôn Bài 3: nghe từ, chọn nghĩa', 'k': 'Từ vựng Bài 3', 'go': 'Cẩm Nang Bài 3', 'items': [
        lw('回来', ['quay về', 'đi ra', 'đi vào', 'sang bên kia'], 0, '回来: quay về.', au=A3('w-huilai')),
        lw('累', ['vui', 'mệt', 'bận', 'rẻ'], 1, '累: mệt.', au=A3('w-lei')),
        lw('自己', ['cùng nhau', 'mỗi', 'tự mình', 'tại sao'], 2, '自己: tự mình.', au=A3('w-ziji')),
        lw('送', ['cầm, lấy', 'rửa', 'thử', 'đưa, tặng'], 3, '送: đưa, tặng.', au=A3('w-song')),
        lw('完', ['xong', 'càng', 'thử', 'tay'], 0, '完: xong.', au=A3('w-wan')),
        lw('为什么', ['thế nào', 'tại sao', 'cái gì', 'ở đâu'], 1, '为什么: tại sao.', au=A3('w-weishenme'))]},
    {'t': 'Phần 2 · Ôn Bài 3: ngữ pháp', 'k': 'Bổ ngữ kết quả, động từ lặp lại', 'go': 'Cẩm Nang Bài 3', 'items': [
        mcq('Câu phủ định nào đúng?', ['我没做完工作了。', '我没做完工作。'], 1, 'Phủ định bổ ngữ kết quả: 没 + V + bổ ngữ, không có 了.'),
        mcq(None, ['一', '了', '过'], 0, 'A一A: 想一想.', zh='你再想＿＿想吧。'),
        mcq(None, ['休息休息', '休一休息', '休休息'], 0, 'Động từ 2 âm tiết: ABAB.', zh='你累了，＿＿吧。'),
        mcq(None, ['完', '过', '更'], 0, '吃完: ăn xong.', zh='我吃＿＿饭了，我们出去玩吧。')]},
    {'t': 'Phần 3 · Ôn Bài 4: ngữ pháp', 'k': '过, 因为……所以……, cụm chữ 的', 'go': 'Cẩm Nang Bài 4', 'items': [
        mcq('Câu phủ định nào đúng?', ['我没去过北京。', '我不去过北京。', '我没去北京过。'], 0, 'Phủ định: 没 + V + 过.'),
        mcq(None, ['过', '完', '了'], 0, 'V + 过: kinh nghiệm đã từng.', zh='我吃＿＿北京烤鸭，很好吃。'),
        mcq(None, ['所以', '因为', '但'], 0, '因为……所以…….', zh='因为今天下雨，＿＿我没出去。'),
        mcq('“Cái màu đỏ” (đã biết là nói về cái quần) nói thế nào?', ['红色的', '红色', '的红色'], 0, 'Tính từ + 的 = cụm chữ 的, thay danh từ đã biết.')]},
    {'t': 'Phần 4 · Nối Bài 3 với Bài 4', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường Bài 3, Bài 4', 'items': [
        dict(type='match', pairs=[['你为什么回来这么晚？', '因为工作太多了。'], ['你去过西安吗？', '没去过，我很想去。'], ['你吃完饭了吗？', '吃完了，我们进去看看吧。'], ['你想买哪条裤子？', '我想试试黑色的。']],
             ex='为什么 → 因为; 去过吗 → 没去过; 吃完了吗 → 吃完了; 哪条 → cụm chữ 的.')]},
    {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['送', '我', '妈妈', '去学校', '每天'], '妈妈每天送我去学校', '妈妈每天送我去学校。', '每天 đứng sau chủ ngữ.'),
        order(['过', '我', '没', '那家商场', '去'], '我没去过那家商场', '我没去过那家商场。', '没 + V + 过.'),
        order(['所以', '我很累', '因为', '没休息'], '因为没休息所以我很累', '因为没休息，所以我很累。', '因为 + nguyên nhân, 所以 + kết quả.')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 2) =====================
khoa_cu = {'cast': ['wyx', 'xx', 'liu', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('商场', IMG('h-shangchang.webp'), True, '商场: trung tâm thương mại.'),
        ltf('红色', IMG('h-lvse.webp'), False, 'Câu nghe là 红色 (màu đỏ); ảnh là 绿色 (màu xanh lá).'),
        ltf('进去', IMG('h-jinqu.webp'), True, '进去: đi vào.'),
        ltf('书包', IMG('h-kuzi.webp'), False, 'Câu nghe là 书包 (cặp sách); ảnh là 裤子 (quần).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('wyx', '她们去过北京。', [IMG('mt-1.webp'), IMG('mt-3.webp'), IMG('mt-4.webp')], 0, '去过北京: đã từng đi Bắc Kinh.'),
        lpic('liu', '因为她生病了，所以没去上班。', [IMG('mt-2.webp'), IMG('mt-3.webp'), IMG('mt-1.webp')], 1, '生病了: bị ốm.'),
        lpic('xx', '这里有很多颜色。', [IMG('h-shubao.webp'), IMG('h-kuzi.webp'), IMG('h-yanse.webp')], 2, '很多颜色: nhiều màu.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['没来过，这是新开的。', '我想买条裤子。', '绿色的吧。'], 0, '来过吗？→ 没来过。', tts=[L('xx', '我们来过这家商场吗？')], al='Nghe câu hỏi'),
        mcq(None, ['好啊！', '因为我喜欢白色啊！', '没问题。'], 1, '为什么？→ 因为…….', tts=[L('wyx', '你为什么还买白色的？')], al='Nghe câu hỏi'),
        mcq(None, ['我没穿过。', '那边卖书包。', '我想买红色的。'], 2, '想买哪个？→ 红色的.', tts=[L('wyx', '红色的和黑色的，你想买哪个？')], al='Nghe câu hỏi'),
        mcq(None, ['我想买个新书包。', '我去过北京。', '我不喜欢黑色。'], 0, '想买点儿什么？→ 想买…….', tts=[L('liu', '你想买点儿什么？')], al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['试', '过去', '书包'], 0, '试: thử.', pic=IMG('h-shi.webp')),
        mcq('Chọn từ đúng với ảnh:', ['红色', '黑色', '白色'], 1, '黑色: màu đen.', pic=IMG('h-heise.webp')),
        mcq('Chọn từ đúng với ảnh:', ['进去', '商场', '过去'], 2, '过去: đi sang bên kia.', pic=IMG('h-guoqu.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['条', '个', '本'], 0, '一条裤子: lượng từ 条.', zh='我想买一＿＿裤子。'),
        mcq(None, ['过', '更', '所以'], 1, '更好看: đẹp hơn.', zh='我觉得绿色的＿＿好看。'),
        mcq(None, ['因为', '颜色', '所以'], 2, '因为……所以…….', zh='因为是新开的，＿＿东西很便宜。'),
        mcq(None, ['过', '完', '的'], 0, '没穿过: chưa từng mặc.', zh='我没穿＿＿红色的衣服。')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['那边卖书包。', '我们过去看看吧。'], ['这条红色的好看吗？', '你试试就知道了。'], ['你喜欢什么颜色？', '我喜欢绿色。'], ['你为什么没去上班？', '因为我生病了。']],
             ex='卖书包 → 过去看看; 好看吗 → 试试; 什么颜色 → màu; 为什么 → 因为.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['过', '这家商场', '我们', '来'], '我们来过这家商场', '我们来过这家商场。', 'V + 过 + O.'),
        order(['的', '这个书包', '是', '红色'], '这个书包是红色的', '这个书包是红色的。', '是 + cụm chữ 的.'),
        tr('Tôi chưa từng mặc quần màu trắng.', '我没穿过白色的裤子。', [['没'], ['穿过'], ['白色']], '没 + V + 过.'),
        tr('Vì hôm nay rất lạnh nên tôi không ra ngoài.', '因为今天很冷，所以我没出去。', [['因为'], ['所以'], ['冷']], '因为……所以…….'),
        dict(type='rq', zh='你喜欢什么颜色？为什么？', model='我喜欢绿色，因为绿色很好看。', keys=[['喜欢'], ['色']], ex='Trả lời theo ý em.')]},
]}

data = {'lesson': '4', 'noPy': True, 'cast': cast,
        'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                  'luyen-cong': {'count': 12, 'minutes': 6}, 'on-co': on_co, 'khoa-cu': khoa_cu}}

# ---- kiểm: không có từ bài sau; bỏ mọi trường phiên âm (trừ phần nhận mặt chữ); ảnh/âm phải có ----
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
        b = [x for x in kiem(o, 4, None) if not x.startswith(('意思', '飞(', '帮(', '打(', '站(', '题(', '过('))]  # 不好意思 / 王一飞 / 帮个忙 là từ bài này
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

json.dump(data, open(B + 'skills-4.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
