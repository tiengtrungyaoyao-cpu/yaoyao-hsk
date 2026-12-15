"""HSK 2 · Bài 1 (她请我们吃了北京烤鸭): soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-2/skills-1.json.
Khung chép tools/soan_ky_nang_hsk2_bai6.py. HSK 2 KHÔNG phiên âm ở bài luyện tập (`noPy: true`, bỏ mọi trường phiên âm).
Chỉ dùng từ HSK 1 + HSK 2 Bài 1 (kiểm bằng tools/tu_hsk2.py, script tự chặn từ bài sau).
Ôn Cố: bài trước là HSK 1 → ôn từ, ngữ pháp HSK 1 hay dùng lại ở bài này (âm đọc máy o0-*.mp3) + nối với Bài 1.
Chạy: python3 tools/soan_ky_nang_hsk2_bai1.py && python3 tools/skills_audio.py content/hsk-2/skills-1.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
M = 'media/1/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'bjy': {'img': 'content/hsk-2/' + M + 'av-baijiayue.webp', 'zh': '白家月', 'p': 'Bái Jiāyuè', 'vi': 'Bạch Gia Nguyệt', 'v': 'F2'},
    'wyx': {'img': 'content/hsk-2/' + M + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'an': {'img': 'content/hsk-2/' + M + 'av-anni.webp', 'zh': '安妮', 'p': 'Ānnī', 'vi': 'An Ni', 'v': 'F2'},
    'ctz': {'img': 'content/hsk-2/' + M + 'av-chentianzhong.webp', 'zh': '陈天中', 'p': 'Chén Tiānzhōng', 'vi': 'Trần Thiên Trung', 'v': 'M'},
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
van_thanh = {'cast': ['bjy', 'wyx', 'an', 'ctz'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('接', ['đón', 'cho', 'bảo, nhờ', 'lần'], 0, '接: đón.'),
        lw('旅游', ['giúp đỡ', 'du lịch', 'giới thiệu', 'hiểu'], 1, '旅游: du lịch.'),
        lw('已经', ['có lúc', 'ý nghĩa', 'đã', 'chính là'], 2, '已经: đã.'),
        lw('懂', ['đón', 'lần', 'giới thiệu', 'hiểu'], 3, '懂: hiểu.'),
        lw('不好意思', ['ngại quá, xin lỗi', 'không có gì', 'cảm ơn', 'không sao'], 0, '不好意思: ngại quá, xin lỗi.'),
        lw('介绍', ['du lịch', 'giới thiệu', 'giúp đỡ', 'đã'], 1, '介绍: giới thiệu.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('旅游', IMG('h-lvyou.webp'), True, '旅游: du lịch.'),
        ltf('帮忙', IMG('h-jieshao.webp'), False, 'Câu nghe là 帮忙 (giúp đỡ); ảnh là 介绍 (giới thiệu).'),
        ltf('北京烤鸭', IMG('h-kaoya.webp'), True, '北京烤鸭: vịt quay Bắc Kinh.'),
        ltf('接', IMG('h-buhaoyisi.webp'), False, 'Câu nghe là 接 (đón); ảnh là 不好意思 (ngại quá).'),
        ltf('懂', IMG('h-dong.webp'), True, '懂: hiểu.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('wyx', '我们是来旅游的。', [IMG('h-bangmang.webp'), IMG('h-lvyou.webp'), IMG('h-jie.webp')], 1, '旅游: du lịch.'),
        lpic('ctz', '我给你介绍一下，这是我朋友。', [IMG('h-jieshao.webp'), IMG('h-kaoya.webp'), IMG('h-dong.webp')], 0, '介绍: giới thiệu.'),
        lpic('bjy', '她请我们吃了北京烤鸭。', [IMG('h-lvyou.webp'), IMG('h-bangmang.webp'), IMG('h-kaoya.webp')], 2, '北京烤鸭: vịt quay Bắc Kinh.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([L('wyx', '你是第几次来北京？'), L('an', '我是第一次来，我是来旅游的。')],
            ['安妮是第一次来北京。', '安妮是来学中文的。', '安妮是来学中文的。'], 0, '我是第一次来: lần đầu đến.'),
        ldq([L('ctz', '你是什么时候到的？'), L('bjy', '我是今天早上到的。')],
            ['白家月是昨天到的。', '白家月是今天早上到的。', '白家月今天下午到。'], 1, '是今天早上到的: đến vào sáng nay.'),
        ldq([L('bjy', '谁来接你们？'), L('an', '王老师让她姐姐来接我们。')],
            ['王老师来接她们。', '安妮去接王老师。', '王老师的姐姐来接她们。'], 2, '让她姐姐来接我们: nhờ chị gái đến đón.'),
        ldq([L('ctz', '你明天有时间吗？我想请你帮个忙。'), L('bjy', '不好意思，我明天很忙。')],
            ['白家月明天很忙。', '白家月明天有时间。', '陈天中明天很忙。'], 0, '我明天很忙: mai mình rất bận.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['次', '吧', '已经', '给', '意思'],
             tts=[dict(s='wyx', t='你们是第一次来中国吧？', gap='吧'),
                  dict(s='an', t='不是，这是我第二次来。', gap='次'),
                  dict(s='wyx', t='你们今天去哪儿了？', gap=None),
                  dict(s='an', t='我们已经吃了北京烤鸭，王老师的姐姐还给我们介绍了很多东西。', gap='已经'),
                  dict(s='wyx', t='她说的你们都懂吗？', gap=None),
                  dict(s='an', t='有时不太懂她的意思。', gap='意思')],
             ex={'吧': 'câu hỏi phỏng đoán + 吧', '次': '第二次: lần thứ hai', '已经': '已经 + V + 了: đã…',
                 '意思': '懂……的意思: hiểu ý ai', '给': '给 + người + V'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['bjy', 'wyx', 'an', 'ctz'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('是的，你们就是她的学生吧？', 'Đúng rồi. Các em chắc là học sinh của cô ấy nhỉ?', K('k1-2')),
        say('对。我是白家月，她是安妮。', 'Vâng. Em là Bạch Gia Nguyệt, bạn ấy là An Ni.', K('k1-3')),
        say('你们是第一次来北京吗？', 'Các em đến Bắc Kinh lần đầu à?', K('k2-1')),
        say('不是，我们是来旅游的。', 'Không ạ, chúng em đến để du lịch.', K('k2-4')),
        say('你是什么时候到的？', 'Cậu đến lúc nào thế?', K('k3-3')),
        say('好的，那我给他打个电话。', 'Được, vậy mình gọi cho cậu ấy.', K('k3-5')),
        say('我们的中文不太好，有时不太懂她的意思。', 'Tiếng Trung của chúng em chưa tốt, có lúc không hiểu lắm ý chị ấy.', K('k4-3'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [
        chat('你是第几次来河内？', '我是第一次来河内。', ['我是第', '第一次', '第二次', '我是'], ['我是第一次来河内'], 'Trả lời: 我是第……次来……。'),
        chat('你是来做什么的？', '我是来旅游的。', ['我是来', '是来', '我来'], ['我是来旅游的', '我是来学中文的'], 'Dùng 是……的 nói mục đích: 我是来……的。'),
        chat('你是怎么来学校的？', '我是坐车来的。', ['我是', '坐', '开车'], ['我是坐车来的', '我是开车来的'], 'Dùng 是……的 nói cách thức: 我是坐……来的。'),
        chat('你今天是几点起床的？', '我是七点起床的。', ['我是', '点起床'], ['我是七点起床的'], 'Dùng 是……的 nói thời gian.'),
        chat('你懂我的意思吗？', '我懂你的意思。/ 不好意思，我不太懂。', ['我懂', '懂', '不太懂', '不懂', '不好意思'], ['我懂你的意思', '我不太懂'], '懂 + 意思.')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('mt-2.webp'), model='爸爸来学校接女儿。', keys=[['接'], ['爸爸', '女儿']], tts=[L('yy', '爸爸来学校接女儿。')]),
        dict(type='picsay', pic=IMG('h-bangmang.webp'), model='孩子们给爸爸帮忙。', keys=[['帮忙']], tts=[L('yy', '孩子们给爸爸帮忙。')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('这是我第一次来北京。', 'Đây là lần đầu tôi đến Bắc Kinh.'),
       ('我是昨天晚上到的，是我的中国朋友李文来接的我。', 'Tôi đến tối hôm qua, là bạn Trung Quốc của tôi Lý Văn ra đón tôi.'),
       ('今天中午，他请我吃了北京烤鸭，非常好吃！', 'Trưa nay, Lý Văn mời tôi ăn vịt quay Bắc Kinh, ngon lắm!'),
       ('他还给我介绍了很多北京的东西。', 'Bạn ấy còn giới thiệu cho tôi nhiều thứ ở Bắc Kinh.'),
       ('我的中文不太好，有时不懂他的意思，', 'Tiếng Trung của tôi chưa tốt, có lúc không hiểu ý bạn ấy,'),
       ('他就再说一次。', 'bạn ấy liền nói lại một lần nữa.'),
       ('明天我想请他帮个忙，和我去买东西。', 'Ngày mai tôi muốn nhờ bạn ấy giúp, đi mua đồ với tôi.')]
tang_thu = {'cast': ['an'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: lǚyóu', ['旅游', '帮忙', '介绍', '已经'], 0, 'lǚyóu = 旅游.'),
        mcq('Chữ Hán của: jièshào', ['意思', '介绍', '有时', '不好意思'], 1, 'jièshào = 介绍.'),
        mcq('Chữ Hán của: jiē', ['给', '让', '接', '就'], 2, 'jiē = 接.'),
        mcq('Chữ Hán của: yǐjīng', ['有时', '意思', '旅游', '已经'], 3, 'yǐjīng = 已经.'),
        mcq('Phiên âm của 意思', ['yìsi', 'yìsī', 'yísi', 'yǐsi'], 0, 'Chữ thứ hai đọc thanh nhẹ: yìsi.', zh='意思', vi=True),
        mcq('Phiên âm của 不好意思', ['bú hǎoyìsi', 'bù hǎoyìsi', 'bù hǎoyìsī', 'bú hǎoyísi'], 1, '不 đứng trước thanh 3 (好) vẫn đọc bù.', zh='不好意思', vi=True),
        mcq('Phiên âm của 给', ['jǐ', 'gēi', 'gěi', 'gèi'], 2, '给 đọc gěi (thanh 3).', zh='给', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [
        dict(type='passage', title='我第一次来北京', lines=[dict(s='an', t=t, vi=v) for t, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='她是第二次来北京。', ans=False, ex='这是我第一次来北京。'),
        dict(type='rtf', zh='李文去接了她。', ans=True, ex='是我的中国朋友李文来接的我。'),
        dict(type='rtf', zh='她请李文吃了北京烤鸭。', ans=False, ex='Là Lý Văn mời cô ấy ăn: 李文请我吃了北京烤鸭。'),
        dict(type='rtf', zh='她有时不懂李文的意思。', ans=True, ex='我的中文不太好，有时不懂他的意思。')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='她是什么时候到北京的？', model='她是昨天晚上到的。', keys=[['昨天晚上']], ex='我是昨天晚上到的。'),
        dict(type='rq', zh='谁请她吃了北京烤鸭？', model='李文请她吃了北京烤鸭。', keys=[['李文']], ex='李文请我吃了北京烤鸭。'),
        dict(type='rq', zh='明天她想请李文做什么？', model='她想请李文帮个忙，和她去买东西。', keys=[['买东西', '帮']], ex='明天我想请他帮个忙，和我去买东西。')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['你是第几次来北京？', '第一次。'], ['你们是来做什么的？', '我们是来旅游的。'], ['谁来接你们？', '王老师的姐姐。'], ['你懂我的意思吗？', '不好意思，我不太懂。']],
             ex='第几次 → 第一次; 来做什么 → 是来……的; 谁来接 → người; 懂吗 → 懂 / 不太懂.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='接', vi='đón'), dict(type='stroke', ch='次', vi='lần'), dict(type='stroke', ch='让', vi='bảo, nhờ'),
        dict(type='stroke', ch='忙', vi='bận (帮忙)'), dict(type='stroke', ch='已', vi='đã (已经)'), dict(type='stroke', ch='懂', vi='hiểu')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['我们', '旅游的', '是来'], '我们是来旅游的', '我们是来旅游的。', 'Câu 是……的 nói mục đích.'),
        order(['让', '我', '来接', '你们', '王老师'], '王老师让我来接你们', '王老师让我来接你们。', 'S + 让 + O + V.'),
        order(['吧', '学生', '你们', '是'], '你们是学生吧', '你们是学生吧？', 'Câu hỏi phỏng đoán + 吧.'),
        order(['已经', '我', '到北京', '了'], '我已经到北京了', '我已经到北京了。', '已经 + V + 了.'),
        order(['介绍', '我', '一下', '给你'], '我给你介绍一下', '我给你介绍一下。', '给 + người + 介绍一下.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Đây là lần đầu tôi đến Trung Quốc.', '这是我第一次来中国。', [['第一次'], ['中国']], '第一次 + V.'),
        tr('Tôi đến vào sáng nay.', '我是今天早上到的。', [['今天早上'], ['到的']], 'Câu 是……的 nhấn mạnh thời gian.'),
        tr('Ngại quá, tôi không hiểu ý bạn.', '不好意思，我不懂你的意思。', [['不好意思'], ['懂'], ['意思']], '不懂 + 你的意思.'),
        tr('Mẹ bảo tôi về nhà.', '妈妈让我回家。', [['让', '叫'], ['回家']], 'S + 让/叫 + O + V.')]},
    {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [
        tr('Nhìn tranh, viết một câu có “是……的”.', '她是开车来的。', [['是'], ['开车'], ['的']], '是 + cách thức + V + 的.', pic=IMG('mt-1.webp'))]},
]}

# ===================== 温故 · ÔN CỐ (HSK 1 + Bài 1) =====================
O0 = [('朋友', 'o0-pengyou'), ('学校', 'o0-xuexiao'), ('打电话', 'o0-dadianhua'), ('早上', 'o0-zaoshang'), ('认识', 'o0-renshi'), ('东西', 'o0-dongxi')]
on_co = {'cast': ['bjy', 'wyx', 'an', 'ctz'], 'parts': [
    {'t': 'Phần 1 · Ôn HSK 1: nghe từ, chọn nghĩa', 'k': 'Từ vựng HSK 1', 'go': 'Cẩm Nang HSK 1', 'items': [
        lw('朋友', ['bạn học', 'bạn bè', 'thầy giáo', 'chị gái'], 1, '朋友: bạn bè.', au=K('o0-pengyou')),
        lw('学校', ['trường học', 'học sinh', 'lớp học', 'bệnh viện'], 0, '学校: trường học.', au=K('o0-xuexiao')),
        lw('打电话', ['xem điện thoại', 'nhắn tin', 'gọi điện thoại', 'xem TV'], 2, '打电话: gọi điện thoại.', au=K('o0-dadianhua')),
        lw('早上', ['buổi tối', 'buổi trưa', 'hôm qua', 'buổi sáng'], 3, '早上: buổi sáng.', au=K('o0-zaoshang')),
        lw('认识', ['quen biết', 'nói', 'nhìn thấy', 'hiểu'], 0, '认识: quen biết.', au=K('o0-renshi')),
        lw('东西', ['phía đông', 'đồ, thứ', 'món ăn', 'phía tây'], 1, '东西: đồ vật, thứ.', au=K('o0-dongxi'))]},
    {'t': 'Phần 2 · Ôn HSK 1: ngữ pháp', 'k': 'Câu hỏi 吗/呢, 了, 在', 'go': 'Cẩm Nang HSK 1', 'items': [
        mcq(None, ['吗', '呢', '的'], 0, 'Câu hỏi có/không dùng 吗.', zh='你是王老师的学生＿＿？'),
        mcq(None, ['吗', '呢', '了'], 1, '……，你呢？: còn bạn thì sao?', zh='我是越南人，你＿＿？'),
        mcq(None, ['了', '吗', '的'], 0, 'Việc đã xảy ra: V + 了.', zh='昨天我给妈妈打电话＿＿。'),
        mcq(None, ['在', '是', '有'], 0, 'Nơi chốn: 在 + nơi.', zh='他还＿＿学校呢。')]},
    {'t': 'Phần 3 · Ôn Bài 1: ngữ pháp', 'k': '吧, 是……的, 请/让/叫', 'go': 'Cẩm Nang Bài 1', 'items': [
        mcq('Người hỏi đã đoán trước, chọn từ đúng:', ['吗', '吧'], 1, 'Câu hỏi phỏng đoán dùng 吧.', zh='你们就是她的学生＿＿？'),
        mcq(None, ['是', '在', '有'], 0, 'Câu 是……的 nhấn mạnh thời gian.', zh='我＿＿今天早上到的。'),
        mcq('Câu phủ định nào đúng?', ['我们不坐出租车去的。', '我们不是坐出租车去的。'], 1, 'Phủ định 是……的: không được lược 是.'),
        mcq(None, ['让', '给', '接'], 0, 'S + 让 + O + V: bảo ai làm gì.', zh='王老师＿＿我们说中文。')]},
    {'t': 'Phần 4 · Nối HSK 1 với Bài 1', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường Bài 1', 'items': [
        dict(type='match', pairs=[['你是哪国人？', '我是越南人。'], ['你是什么时候到的？', '今天早上。'], ['你认识他吗？', '认识，他是我朋友。'], ['谁来接你？', '我姐姐。']],
             ex='哪国人 → 国家; 什么时候 → thời gian; 认识吗 → 认识; 谁 → người.')]},
    {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['我', '打电话', '给妈妈'], '我给妈妈打电话', '我给妈妈打电话。', '给 + người + 打电话.'),
        order(['是', '的', '我', '坐车来'], '我是坐车来的', '我是坐车来的。', '是 + cách thức + V + 的.'),
        order(['叫', '妈妈', '回家', '我'], '妈妈叫我回家', '妈妈叫我回家。', 'S + 叫 + O + V.')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 2) =====================
khoa_cu = {'cast': ['bjy', 'wyx', 'an', 'ctz'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('介绍', IMG('h-jieshao.webp'), True, '介绍: giới thiệu.'),
        ltf('旅游', IMG('h-bangmang.webp'), False, 'Câu nghe là 旅游 (du lịch); ảnh là 帮忙 (giúp đỡ).'),
        ltf('接', IMG('h-jie.webp'), True, '接: đón.'),
        ltf('北京烤鸭', IMG('h-lvyou.webp'), False, 'Câu nghe là 北京烤鸭; ảnh là 旅游 (du lịch).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('wyx', '她是开车来的。', [IMG('mt-1.webp'), IMG('mt-4.webp'), IMG('h-lvyou.webp')], 0, '开车来的: lái xe đến.'),
        lpic('ctz', '他们是去旅游的。', [IMG('h-jie.webp'), IMG('mt-3.webp'), IMG('h-kaoya.webp')], 1, '去旅游: đi du lịch.'),
        lpic('bjy', '她已经起床了。', [IMG('h-jieshao.webp'), IMG('h-dong.webp'), IMG('mt-4.webp')], 2, '已经起床了: đã dậy rồi.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['我是今天早上到的。', '我是来旅游的。', '我是白家月。'], 0, '什么时候到的？→ thời gian.', tts=[L('ctz', '你是什么时候到的？')], al='Nghe câu hỏi'),
        mcq(None, ['是王一雪。', '我们是来旅游的。', '第一次。'], 1, '来做什么？→ 是来……的。', tts=[L('wyx', '你们是来北京做什么的？')], al='Nghe câu hỏi'),
        mcq(None, ['不客气。', '我已经到了。', '第一次来。'], 2, '第几次来？→ 第一次来。', tts=[L('wyx', '你是第几次来北京？')], al='Nghe câu hỏi'),
        mcq(None, ['好，我给他打电话。', '是她的学生。', '北京烤鸭。'], 0, '你可以叫李文帮忙 → 好，我给他打电话。', tts=[L('bjy', '你有事可以叫李文帮忙。')], al='Nghe câu')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['旅游', '介绍', '帮忙'], 0, '旅游: du lịch.', pic=IMG('h-lvyou.webp')),
        mcq('Chọn từ đúng với ảnh:', ['接', '帮忙', '懂'], 1, '帮忙: giúp đỡ.', pic=IMG('h-bangmang.webp')),
        mcq('Chọn từ đúng với ảnh:', ['已经', '旅游', '介绍'], 2, '介绍: giới thiệu.', pic=IMG('h-jieshao.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['次', '个', '天'], 0, '第一次: lần thứ nhất.', zh='这是我第一＿＿来北京。'),
        mcq(None, ['让', '给', '就'], 1, '给 + người + 打电话.', zh='一飞＿＿我打电话了。'),
        mcq(None, ['有时', '已经', '意思'], 1, '已经……了: đã… rồi.', zh='我＿＿到北京了。'),
        mcq(None, ['介绍', '意思', '帮忙'], 1, '懂……的意思: hiểu ý.', zh='我们有时不太懂她的＿＿。')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['你们就是她的学生吧？', '对，我是白家月。'], ['谢谢您来接我们。', '不客气。'], ['我想请你帮个忙。', '不好意思，我很忙。'], ['你是怎么来的？', '我是开车来的。']],
             ex='……吧？→ 对; 谢谢 → 不客气; 请你帮忙 → 不好意思; 怎么来的 → cách thức.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['请', '我们', '她', '吃了', '北京烤鸭'], '她请我们吃了北京烤鸭', '她请我们吃了北京烤鸭。', 'S + 请 + O + V.'),
        order(['不太懂', '有时', '我', '她的意思'], '我有时不太懂她的意思', '我有时不太懂她的意思。', '有时 đứng sau chủ ngữ.'),
        tr('Các bạn đến để du lịch à?', '你们是来旅游的吗？', [['是来'], ['旅游'], ['的']], 'Câu 是……的 hỏi mục đích.'),
        tr('Tôi muốn nhờ bạn giúp một việc.', '我想请你帮个忙。', [['请你'], ['帮个忙', '帮忙']], '请 + người + 帮个忙.'),
        dict(type='rq', zh='你是第几次学中文？', model='我是第一次学中文。', keys=[['第']], ex='Trả lời theo ý em: 我是第……次……。')]},
]}

data = {'lesson': '1', 'noPy': True, 'cast': cast,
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
        b = [x for x in kiem(o, 1, None) if not x.startswith(('意思', '飞(', '帮(', '打('))]  # 不好意思 / 王一飞 / 帮个忙 là từ bài này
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

# âm từ HSK 1 (ôn): đọc máy
from skills_audio import synth
for w, f in O0:
    if not os.path.exists(B + K(f)): synth(w + '。', 'F', B + K(f))
json.dump(data, open(B + 'skills-1.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
