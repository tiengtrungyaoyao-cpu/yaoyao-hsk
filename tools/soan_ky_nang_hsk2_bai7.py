"""HSK 2 · Bài 7 (他篮球打得很好): các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-2/skills-7.json (khung soan_ky_nang_hsk2_bai6.py).
KHÔNG phiên âm (`noPy`); chỉ từ HSK 1 + HSK 2 Bài 1–7 (tu_hsk2.kiem chặn). Ôn Cố/Khoa Cử trộn kiến thức Bài 4–6 (cô chốt 21/12/2026); từ cũ dùng âm sách media/5, media/6.
Chạy: python3 tools/soan_ky_nang_hsk2_bai7.py && python3 tools/skills_audio.py content/hsk-2/skills-7.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
M = 'media/7/'
def IMG(f, alt=''): return dict(img=(f if f.startswith('media/') else M + f), alt=alt)
K = lambda f: M + f + '.mp3'
W5 = lambda f: 'media/5/w-' + f + '.mp3'
W6 = lambda f: 'media/6/w-' + f + '.mp3'
AV = 'content/hsk-2/' + M

cast = {
    'tz': {'img': AV + 'av-chentianzhong.webp', 'zh': '陈天中', 'p': 'Chén Tiānzhōng', 'vi': 'Trần Thiên Trung', 'v': 'M2'},
    'an': {'img': AV + 'av-anni.webp', 'zh': '安妮', 'p': 'Ānnī', 'vi': 'Annie', 'v': 'F'},
    'bj': {'img': AV + 'av-baijiayue.webp', 'zh': '白家月', 'p': 'Bái Jiāyuè', 'vi': 'Bạch Gia Nguyệt', 'v': 'F2'},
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
van_thanh = {'cast': ['tz', 'an', 'bj'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('运动', ['sở thích', 'bắt đầu', 'thể thao, vận động', 'bơi'], 2, '运动: thể thao, vận động.'),
        lw('开始', ['bắt đầu', 'mở ra', 'chạy', 'kết thúc'], 0, '开始: bắt đầu.'),
        lw('爱好', ['yêu', 'sở thích', 'vui vẻ', 'bóng rổ'], 1, '爱好 (àihào): sở thích.'),
        lw('足球', ['bóng rổ', 'chạy bộ', 'quả bóng', 'bóng đá'], 3, '足球: bóng đá.'),
        lw('往', ['về phía', 'từ', 'cùng', 'đến'], 0, '往: hướng tới, về phía.'),
        lw('踢', ['đánh', 'đá', 'chạy', 'bơi'], 1, '踢: đá.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('篮球', IMG('ws-lanqiu.webp'), True, '篮球: bóng rổ.'),
        ltf('游泳', IMG('ws-paobu.webp'), False, 'Câu nghe là 游泳 (bơi); ảnh là 跑步 (chạy bộ).'),
        ltf('跑步', IMG('h-pao.webp'), True, '跑步: chạy bộ.'),
        ltf('足球', IMG('h-lanqiu.webp'), False, 'Câu nghe là 足球 (bóng đá); ảnh là 篮球 (bóng rổ).'),
        ltf('踢', IMG('h-ti.webp'), True, '踢: đá.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('bj', '今天很热，我们去游泳吧。', [IMG('h-da.webp'), IMG('h-youyong.webp'), IMG('h-pao.webp')], 1, '游泳: bơi.'),
        lpic('tz', '他一有时间就去踢球。', [IMG('h-ti.webp'), IMG('mt-2.webp'), IMG('ws-paobu.webp')], 0, '踢球: đá bóng.'),
        lpic('an', '她画画画得很好。', [IMG('mt-3.webp'), IMG('nhom-k4.webp'), IMG('mt-1.webp')], 2, '画得很好: vẽ rất đẹp.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([L('an', '天中，你是从哪儿回来的？'), L('tz', '我是从学校回来的，今天没去打球。')],
            ['天中去打球了。', '天中是从学校回来的。', '天中要去学校。'], 1, '我是从学校回来的.'),
        ldq([L('tz', '家月，你跑得快不快？'), L('bj', '我跑得不快，但我喜欢跑步。')],
            ['家月跑得很快。', '家月不喜欢跑步。', '家月喜欢跑步。'], 2, '跑得不快，但喜欢跑步.'),
        ldq([L('bj', '你的爱好是什么？'), L('tz', '我喜欢运动，足球、篮球什么的都喜欢。')],
            ['他的爱好是运动。', '他不喜欢足球。', '他想去买篮球。'], 0, '我喜欢运动: sở thích là thể thao.'),
        ldq([L('an', '我们什么时候开始上课？'), L('tz', '九点开始，你别来晚了。')],
            ['他们九点下课。', '他们九点开始上课。', '他们现在上课。'], 1, '九点开始.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['一', '从', '游得', '爱好', '开始'],
             tts=[dict(s='an', t='天中，你的爱好是什么？', gap='爱好'),
                  dict(s='tz', t='我喜欢游泳，我一有时间就去游泳。', gap='一'),
                  dict(s='an', t='你游泳游得怎么样？', gap='游得'),
                  dict(s='tz', t='还可以。我是从小学开始学游泳的。', gap='从'),
                  dict(s='an', t='我也想学，今天就开始吧！', gap='开始')],
             ex={'爱好': '你的爱好是什么？', '一': '一……就……: hễ… là…', '游得': '游泳游得 + tính từ', '从': '从小学开始: từ hồi tiểu học', '开始': 'bắt đầu'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['tz', 'an', 'bj'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('安妮，你是什么时候从北京回来的？', 'Annie, bạn từ Bắc Kinh về khi nào vậy?', K('k1-1')),
        say('我跟同学说好了，一起去打篮球。', 'Mình hẹn với các bạn rồi, cùng đi chơi bóng rổ.', K('k1-3')),
        say('你还喜欢什么运动？', 'Bạn còn thích môn thể thao nào khác?', K('k2-3')),
        say('我还喜欢踢足球，一到星期天就跟朋友们去踢球。', 'Mình còn thích đá bóng, cứ đến Chủ nhật là đi đá bóng với bạn bè.', K('k2-4')),
        say('我踢得还可以。', 'Mình đá cũng tàm tạm.', K('k2-6')),
        say('我跑得不快，也不太喜欢跑步。', 'Mình chạy không nhanh, cũng không thích chạy bộ lắm.', K('k3-4')),
        say('我一有时间就去运动。', 'Hễ có thời gian là tôi đi chơi thể thao.', K('k4-4'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [
        chat('你的爱好是什么？', '我的爱好是运动。', ['我的爱好是', '我的爱好', '我喜欢', '我爱'], ['我的爱好是运动', '我喜欢旅游'], '我的爱好是 + sở thích。'),
        chat('你喜欢什么运动？', '我喜欢游泳。', ['我喜欢', '喜欢', '我不喜欢'], ['我喜欢游泳', '我喜欢打篮球', '我喜欢踢足球', '我喜欢跑步'], '我喜欢 + 打篮球 / 踢足球 / 游泳 / 跑步。'),
        chat('你跑步跑得快不快？', '我跑得很快。/ 我跑得不快。', ['跑得', '我跑步跑得', '我跑得'], ['我跑得很快', '我跑得不快', '不太快'], '跑得 + 很快 / 不快 / 还可以。'),
        chat('你一下课就做什么？', '我一下课就回家。', ['我一下课就', '一下课就', '我一下课'], ['我一下课就回家', '我一下课就去打球'], '我一下课就 + động từ。'),
        chat('你中文说得怎么样？', '我中文说得还可以。', ['我中文说得', '说得', '我说得', '还可以'], ['我中文说得还可以', '我中文说得不太好', '我说得很好'], '中文说得 + 很好 / 还可以 / 不太好。')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('h-da.webp'), model='孩子们在打篮球，他们打得很高兴。', keys=[['篮球', '打球']], tts=[L('yy', '孩子们在打篮球，他们打得很高兴。')]),
        dict(type='picsay', pic=IMG('mt-2.webp'), model='她一有时间就去游泳。', keys=[['游泳', '游']], tts=[L('yy', '她一有时间就去游泳。')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('大家好！我是白家月。', 'Chào mọi người! Mình là Bạch Gia Nguyệt.'),
       ('我的爱好是游泳。', 'Sở thích của mình là bơi.'),
       ('从八岁开始，妈妈就让我去学游泳。', 'Từ năm 8 tuổi, mẹ đã cho mình đi học bơi.'),
       ('现在我游泳游得很快。', 'Bây giờ mình bơi rất nhanh.'),
       ('我哥哥不喜欢游泳，他一下班就去打篮球。', 'Anh trai mình không thích bơi, anh ấy vừa tan làm là đi chơi bóng rổ.'),
       ('他篮球打得不错，足球踢得还可以。', 'Anh ấy chơi bóng rổ khá tốt, đá bóng cũng tàm tạm.'),
       ('一到星期天，我们一家人就一起出去运动。', 'Cứ đến Chủ nhật là cả nhà mình cùng ra ngoài tập thể thao.')]
tang_thu = {'cast': ['bj'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: yùndòng', ['开始', '爱好', '跑步', '运动'], 3, 'yùndòng = 运动.'),
        mcq('Chữ Hán của: lánqiú', ['篮球', '足球', '踢球', '打球'], 0, 'lánqiú = 篮球.'),
        mcq('Chữ Hán của: cóng', ['往', '从', '跟', '得'], 1, 'cóng = 从.'),
        mcq('Chữ Hán của: pǎo', ['踢', '走', '跑', '很'], 2, 'pǎo = 跑.'),
        mcq('Phiên âm của 爱好', ['àihǎo', 'àihào', 'áihào', 'āihǎo'], 1, '好 trong 爱好 đọc hào (thanh 4).', zh='爱好', vi=True),
        mcq('Phiên âm của 得 trong 跑得很快', ['dé', 'děi', 'de', 'dì'], 2, '得 là trợ từ thì đọc de (thanh nhẹ).', zh='得', vi=True),
        mcq('Phiên âm của 游泳', ['yóuyǒng', 'yǒuyǒng', 'yóuyòng', 'yòuyǒng'], 0, '游泳: yóuyǒng.', zh='游泳', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [
        dict(type='passage', title='我的爱好', lines=[dict(s='bj', t=t, vi=v) for t, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='白家月从八岁开始学游泳。', ans=True, ex='从八岁开始，妈妈就让我去学游泳。'),
        dict(type='rtf', zh='她哥哥也喜欢游泳。', ans=False, ex='我哥哥不喜欢游泳.'),
        dict(type='rtf', zh='她哥哥足球踢得很好。', ans=False, ex='他篮球打得不错，足球踢得还可以。'),
        dict(type='rtf', zh='星期天，他们一家人一起去运动。', ans=True, ex='一到星期天，我们一家人就一起出去运动。')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='白家月的爱好是什么？', model='她的爱好是游泳。', keys=[['游泳']], ex='我的爱好是游泳。'),
        dict(type='rq', zh='她游泳游得怎么样？', model='她游泳游得很快。', keys=[['快']], forbid=['不快'], ex='现在我游泳游得很快。'),
        dict(type='rq', zh='哥哥一下班就去做什么？', model='他一下班就去打篮球。', keys=[['篮球']], ex='他一下班就去打篮球。')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['你会踢足球吗？', '会，但踢得不太好。'], ['你是从哪儿来的？', '我是从法国来的。'], ['电影几点开始？', '晚上七点。'], ['她唱歌唱得怎么样？', '唱得很好听。']],
             ex='会……吗 → 会; 从哪儿来 → 从……来; 几点 → 七点; 怎么样 → 唱得很好听.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='跑', vi='chạy'), dict(type='stroke', ch='踢', vi='đá'), dict(type='stroke', ch='往', vi='về phía'),
        dict(type='stroke', ch='从', vi='từ'), dict(type='stroke', ch='球', vi='bóng'), dict(type='stroke', ch='得', vi='trợ từ de')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['就', '我', '回家', '一下课'], '我一下课就回家', '我一下课就回家。', 'S + 一 + V₁ + 就 + V₂.'),
        order(['打得', '他', '很好', '篮球'], '他篮球打得很好', '他篮球打得很好。', 'O + V + 得 + tính từ.', alt=['篮球他打得很好']),
        order(['不快', '她', '游得', '游泳'], '她游泳游得不快', '她游泳游得不快。', '游泳 là từ li hợp: lặp lại 游.'),
        order(['北京', '从', '回来了', '安妮'], '安妮从北京回来了', '安妮从北京回来了。', '从 + nơi chốn + động từ.'),
        order(['走', '前', '往', '你'], '你往前走', '你往前走。', '往 + phương hướng + động từ.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Sở thích của tôi là chạy bộ.', '我的爱好是跑步。', [['爱好'], ['跑步']], '我的爱好是 + ….'),
        tr('Anh ấy chạy rất nhanh.', '他跑得很快。', [['跑得'], ['快']], 'V + 得 + 很 + tính từ.', forbid=['跑的', '跑地', '不快']),
        tr('Hễ có thời gian là tôi đi bơi.', '我一有时间就去游泳。', [['一有时间'], ['就'], ['游泳']], '一……就……: hễ… là….'),
        tr('Bạn chơi bóng rổ thế nào?', '你篮球打得怎么样？', [['篮球'], ['打得'], ['怎么样']], '篮球打得 / 打篮球打得 + 怎么样？', forbid=['打的'])]},
    {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [
        tr('Nhìn tranh, viết một câu có “V + 得”.', '她画画画得很漂亮。', [['画'], ['得']], '画画画得 + tính từ, hoặc 画得 + tính từ.', pic=IMG('mt-1.webp')),
        tr('Nhìn tranh, viết một câu có “从” hoặc “往”.', '你们往前走，那边很漂亮。', [['往', '从']], '往前走 / 从这里往前走.', pic=IMG('mt-4.webp'))]},
]}

# ===================== 温故 · ÔN CỐ (Bài 4–6 + Bài 7) =====================
on_co = {'cast': ['tz', 'an', 'bj'], 'parts': [
    {'t': 'Phần 1 · Ôn Bài 5–6: nghe từ, chọn nghĩa', 'k': 'Từ vựng Bài 5–6', 'go': 'Cẩm Nang Bài 5, Bài 6', 'items': [
        lw('舒服', ['vui vẻ', 'thoải mái', 'dài', 'quên'], 1, '舒服: thoải mái.', au=W6('shufu')),
        lw('礼物', ['quà', 'bánh kem', 'trà sữa', 'khách sạn'], 0, '礼物: quà.', au=W5('liwu')),
        lw('忘', ['vẽ', 'đợi', 'chuẩn bị', 'quên'], 3, '忘: quên.', au=W6('wang')),
        lw('一会儿', ['một lần', 'một chút', 'một lát', 'cùng nhau'], 2, '一会儿: một lát.', au=W5('yihuir')),
        lw('打开', ['mở ra', 'bắt đầu', 'gọi xe', 'chơi bóng'], 0, '打开: mở ra. (So với 开始: bắt đầu)', au=W6('dakai'))]},
    {'t': 'Phần 2 · Ôn Bài 4–6: ngữ pháp', 'k': '过, bổ ngữ xu hướng, 地', 'go': 'Cẩm Nang Bài 4–6', 'items': [
        mcq(None, ['过', '了', '的'], 0, 'V + 过: đã từng. 没 + V + 过: chưa từng.', zh='我没去＿＿西安，很想去看看。'),
        mcq('(Người nói ở trong phòng) Chọn từ đúng:', ['进去', '进来', '出来'], 1, 'Hướng về phía người nói → 进来.', zh='外边很冷，你快＿＿吧。'),
        mcq(None, ['得', '的', '地'], 2, 'Tính từ + 地 + động từ.', zh='孩子们高高兴兴＿＿去学校了。'),
        mcq(None, ['都', '就', '一'], 0, '都……了: đã… rồi.', zh='＿＿十一点了，你怎么还不睡觉？')]},
    {'t': 'Phần 3 · Ôn Bài 7: ngữ pháp', 'k': '一……就……, bổ ngữ trạng thái', 'go': 'Cẩm Nang Bài 7', 'items': [
        mcq(None, ['都', '就', '也'], 1, '一……就……: vừa… đã….', zh='他一到家＿＿开始做饭。'),
        mcq(None, ['不跑得快', '跑不得快', '跑得不快'], 2, '不 đứng trước tính từ: 跑得不快.', zh='我＿＿，你等等我。'),
        mcq(None, ['打篮球打得很好', '打篮球得很好', '打得篮球很好'], 0, '得 đứng ngay sau động từ: lặp lại 打.', zh='我哥哥＿＿。'),
        mcq(None, ['从', '往', '跟'], 1, '往 + phương hướng: 往前走.', zh='你＿＿前走，车站就在那边。')]},
    {'t': 'Phần 4 · Nối bài cũ với bài mới', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường Bài 5–7', 'items': [
        dict(type='match', pairs=[['你生日的时候想要什么礼物？', '我想要一个篮球。'], ['他们玩得怎么样？', '玩得很高兴。'], ['你怎么还不下来？', '我一会儿就下去。'], ['你为什么不喜欢跑步？', '因为我跑得不快。']],
             ex='礼物 → 篮球; 玩得怎么样 → 玩得很高兴; 下来 → 下去; 为什么 → 因为.')]},
    {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['快', '你们', '来吧', '进教室'], '你们快进教室来吧', '你们快进教室来吧。', 'V + nơi chốn + 来 (Bài 5).'),
        order(['地', '她', '高兴', '打开礼物'], '她高兴地打开礼物', '她高兴地打开礼物。', 'Tính từ + 地 + động từ (Bài 6).'),
        order(['星期天', '就', '我', '一到', '去踢球'], '我一到星期天就去踢球', '我一到星期天就去踢球。', '一到……就…… (Bài 7).', alt=['一到星期天我就去踢球']),
        order(['得', '说', '她', '很好', '中文'], '她中文说得很好', '她中文说得很好。', 'O + V + 得 + tính từ (Bài 7).', alt=['中文她说得很好'])]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 2) =====================
khoa_cu = {'cast': ['tz', 'an', 'bj'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('打', IMG('h-da.webp'), True, '打（篮球）: chơi (bóng rổ).'),
        ltf('篮球', IMG('h-zuqiu.webp'), False, 'Câu nghe là 篮球; ảnh là 足球.'),
        ltf('跑步', IMG('ws-youyong.webp'), False, 'Câu nghe là 跑步; ảnh là 游泳.'),
        ltf('运动', IMG('h-yundong.webp'), True, '运动: vận động, thể thao.')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('bj', '爷爷、奶奶的爱好是唱歌。', [IMG('mt-1.webp'), IMG('mt-3.webp'), IMG('h-aihao.webp')], 1, '唱歌: hát.'),
        lpic('tz', '他每天早上都去跑步。', [IMG('h-ti.webp'), IMG('h-youyong.webp'), IMG('ws-paobu.webp')], 2, '跑步: chạy bộ.'),
        lpic('an', '他开始写汉字了。', [IMG('nhom-k4.webp'), IMG('h-da.webp'), IMG('mt-4.webp')], 0, '写汉字: viết chữ Hán.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['昨天下午。', '从北京。', '去打篮球。'], 0, '什么时候？→ 昨天下午。', tts=[L('tz', '你是什么时候回来的？')], al='Nghe câu hỏi'),
        mcq(None, ['我喜欢足球。', '还可以。', '星期天踢。'], 1, '踢得怎么样？→ 还可以。', tts=[L('an', '你足球踢得怎么样？')], al='Nghe câu hỏi'),
        mcq(None, ['我是从家里来的。', '我八点来的。', '我跟朋友来的。'], 0, '从哪儿来？→ 从家里来。', tts=[L('bj', '你是从哪儿来的？')], al='Nghe câu hỏi'),
        mcq(None, ['很快。', '在学校。', '打篮球、游泳什么的。'], 2, '什么运动？→ 打篮球、游泳什么的。', tts=[L('an', '你还喜欢什么运动？')], al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['篮球', '画笔', '足球'], 2, '足球: bóng đá.', pic=IMG('ws-zuqiu.webp')),
        mcq('Chọn từ đúng với ảnh:', ['游泳', '睡觉', '跑步'], 0, '游泳: bơi.', pic=IMG('h-youyong.webp')),
        mcq('Chọn từ đúng với ảnh:', ['快乐', '开始', '舒服'], 1, '开始: bắt đầu (vạch xuất phát).', pic=IMG('h-kaishi.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['开始', '爱好', '运动'], 1, '他的爱好是……: sở thích của anh ấy là….', zh='他的＿＿是旅游，他去过北京和西安。'),
        mcq(None, ['从', '往', '给'], 0, '从……开始: bắt đầu từ….', zh='＿＿明天开始，我每天跑步。'),
        mcq(None, ['地', '的', '得'], 2, 'V + 得 + tính từ.', zh='昨天晚上我睡＿＿不太好。'),
        mcq(None, ['还', '一', '都'], 1, '一……就……: vừa… đã….', zh='小猫＿＿看见鱼就跑过来了。')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['我们一起去打篮球吧！', '没问题，走吧。'], ['车站在哪儿？', '往前走就是。'], ['妹妹会写汉字吗？', '会，写得很漂亮。'], ['你每天什么时候开始工作？', '早上八点半。']],
             ex='……吧 → 没问题; 在哪儿 → 往前走; 会……吗 → 会; 什么时候 → 八点半.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['怎么', '往外跑', '你', '一下课就'], '你怎么一下课就往外跑', '你怎么一下课就往外跑？', '怎么 đứng trước 一……就…….'),
        order(['跑步', '很快', '我弟弟', '跑得'], '我弟弟跑步跑得很快', '我弟弟跑步跑得很快。', '跑步跑得 + tính từ.'),
        tr('Tôi bơi không nhanh.', '我游泳游得不快。', [['游得'], ['不快', '不太快']], '游泳游得 + 不快.', forbid=['游的']),
        tr('Bạn thích môn thể thao nào?', '你喜欢什么运动？', [['喜欢'], ['什么运动']], '什么 + danh từ.'),
        dict(type='rq', zh='你一有时间就做什么？', model='我一有时间就去踢足球。', keys=[['就'], ['一有时间', '一']], ex='Trả lời theo ý em: 我一有时间就……。')]},
]}

data = {'lesson': '7', 'noPy': True, 'cast': cast,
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
        b = kiem(o, 7, None)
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
json.dump(data, open(B + 'skills-7.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
