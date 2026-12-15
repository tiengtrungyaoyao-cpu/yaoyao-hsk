"""HSK 2 · Bài 5 (第一次去中国朋友家): soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-2/skills-3.json.
Khung chép tools/soan_ky_nang_hsk2_bai6.py. HSK 2 KHÔNG phiên âm ở bài luyện tập (`noPy: true`, bỏ mọi trường phiên âm).
Chỉ dùng từ HSK 1 + HSK 2 Bài 1–5 (kiểm bằng tools/tu_hsk2.py, script tự chặn từ bài sau).
Ôn Cố: ôn Bài 4 (âm sách media/4/w-*.mp3) + nối với Bài 5.
Chạy: python3 tools/soan_ky_nang_hsk2_bai5.py && python3 tools/skills_audio.py content/hsk-2/skills-5.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
M = 'media/5/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'wyx': {'img': 'content/hsk-2/' + M + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'bjy': {'img': 'content/hsk-2/' + M + 'av-baijiayue.webp', 'zh': '白家月', 'p': 'Bái Jiāyuè', 'vi': 'Bạch Gia Nguyệt', 'v': 'F'},
    'an': {'img': 'content/hsk-2/' + M + 'av-anni.webp', 'zh': '安妮', 'p': 'Ānnī', 'vi': 'An Ni', 'v': 'F2'},
    'ye': {'img': 'content/hsk-2/' + M + 'av-liuyeye.webp', 'zh': '刘爷爷', 'p': 'Liú yéye', 'vi': 'Ông Lưu', 'v': 'M'},
    'lw': {'img': 'img/nv/mac.webp', 'zh': '李文', 'p': 'Lǐ Wén', 'vi': 'Lý Văn', 'v': 'M2'},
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
van_thanh = {'cast': ['wyx', 'an', 'ye', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('礼物', ['quà, quà tặng', 'trà sữa', 'khách sạn', 'cặp sách'], 0, '礼物: quà.'),
        lw('等', ['đi bộ', 'đợi, chờ', 'mau, nhanh', 'với, và'], 1, '等: đợi.'),
        lw('准备', ['xuống dưới', 'giới thiệu', 'chuẩn bị', 'mua về'], 2, '准备: chuẩn bị.'),
        lw('酒店', ['nhà hàng', 'trung tâm thương mại', 'trường học', 'khách sạn'], 3, '酒店: khách sạn.'),
        lw('一会儿', ['một lát', 'một chút', 'cùng nhau', 'mỗi ngày'], 0, '一会儿: một lát.'),
        lw('奶奶', ['ông nội', 'bà nội', 'mẹ', 'chị gái'], 1, '奶奶: bà nội.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('奶茶', IMG('h-naicha.webp'), True, '奶茶: trà sữa.'),
        ltf('爷爷', IMG('h-nainai.webp'), False, 'Câu nghe là 爷爷 (ông nội); ảnh là 奶奶 (bà nội).'),
        ltf('走', IMG('h-zou.webp'), True, '走: đi bộ.'),
        ltf('礼物', IMG('h-jiudian.webp'), False, 'Câu nghe là 礼物 (quà); ảnh là 酒店 (khách sạn).'),
        ltf('等', IMG('h-deng.webp'), True, '等: đợi (đợi tàu).')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('an', '都八点了，你还不起床吗？', [IMG('mt-2.webp'), IMG('mt-1.webp'), IMG('mt-4.webp')], 1, '都八点了: đã 8 giờ rồi (đồng hồ báo thức).'),
        lpic('wyx', '她拿出来一个苹果。', [IMG('mt-3.webp'), IMG('h-naicha.webp'), IMG('mt-4.webp')], 2, '拿出: lấy ra.'),
        lpic('lw', '他们要看电影，现在已经进去了。', [IMG('mt-2.webp'), IMG('h-jiudian.webp'), IMG('mt-1.webp')], 0, '进去了: đã vào trong rồi.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([L('an', '你快下来吧，我在下面等你。'), L('wyx', '好，我一会儿就下去。')],
            ['安妮在下面。', '安妮在家里。', '她们不想见面。'], 0, '我在下面等你: tôi đợi ở dưới.'),
        ldq([L('ye', '你们太客气了，还拿这么多礼物来！'), L('an', '这是给孩子们准备的。')],
            ['礼物是给爷爷的。', '礼物是给孩子们的。', '她们没拿礼物。'], 1, '给孩子们准备的: chuẩn bị cho các cháu.'),
        ldq([L('lw', '都十二点了，我们吃饭吧。'), L('wyx', '好，菜都做好了。')],
            ['现在十点。', '菜还没做好。', '现在十二点了。'], 2, '都十二点了: đã 12 giờ rồi.'),
        ldq([L('wyx', '奶茶是你自己做的吗？'), L('ye', '不是，是在前边的商场买的。')],
            ['奶茶是买的。', '奶茶是爷爷做的。', '他们没喝奶茶。'], 0, '是在商场买的: mua ở trung tâm thương mại.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['准备', '一会儿', '跟', '走', '奶茶'],
             tts=[dict(s='an', t='明天我们去王老师家，你准备礼物了吗？', gap='准备'),
                  dict(s='lw', t='还没呢，我一会儿去商场看看。', gap='一会儿'),
                  dict(s='an', t='我跟你一起去吧。', gap='跟'),
                  dict(s='lw', t='好啊，商场不远，我们走过去吧。', gap='走'),
                  dict(s='an', t='我想给孩子们买点儿奶茶。', gap='奶茶')],
             ex={'准备': 'chuẩn bị', '一会儿': 'một lát', '跟': 'với, cùng', '走': 'đi bộ', '奶茶': 'trà sữa'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['wyx', 'an', 'ye', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('还有时间，你上来吧。', 'Vẫn còn thời gian, bạn lên đây đi.', K('k1-2')),
        say('我不上去了，就在下面等你。', 'Mình không lên nữa, đợi bạn ở dưới này.', K('k1-3')),
        say('那我一会儿就下去。', 'Vậy một lát nữa mình xuống.', K('k1-4')),
        say('这是送你们的礼物。', 'Đây là quà biếu ông bà ạ.', K('k2-5')),
        say('你们太客气了，还拿这么多礼物来！', 'Các cháu khách sáo quá, còn mang nhiều quà thế!', K('k2-6')),
        say('都12点了，我们吃饭吧。', 'Đã 12 giờ rồi, chúng ta ăn cơm thôi.', K('k3-1')),
        say('不是，奶茶是爷爷买的。', 'Không, trà sữa là ông nội mua.', K('k3-5'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [
        chat('我在下面等你，你什么时候下来？', '我一会儿就下去。', ['下去', '一会儿'], ['我一会儿就下去', '我现在就下去'], 'Người nói ở dưới → em trả lời 下去.'),
        chat('你第一次去朋友家，准备什么礼物？', '我准备了一些水果。', ['准备', '礼物', '水果', '茶'], ['我准备了一些水果', '我准备了礼物'], '准备 + đồ vật.'),
        chat('你喜欢喝奶茶吗？', '我很喜欢喝奶茶。', ['喜欢', '奶茶'], ['我很喜欢喝奶茶', '我不喜欢喝奶茶'], '喜欢喝 + đồ uống.'),
        chat('都十点了，你怎么还不睡觉？', '我还有工作没做完。', ['还', '没', '睡'], ['我还有工作没做完', '我想再看一会儿书'], 'Câu 都……了 mang ý thúc giục.'),
        chat('你今天是怎么来学校的？', '我是走来的。', ['走', '坐', '打车', '开车'], ['我是走来的', '我是坐公交车来的'], 'Dùng 是……的 + 走来 / 坐……来.')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('mt-1.webp'), model='都八点了，你还不起床吗？', keys=[['都', '了']], tts=[L('yy', '都八点了，你还不起床吗？')]),
        dict(type='picsay', pic=IMG('mt-4.webp'), model='她拿出来一个苹果。', keys=[['拿出']], tts=[L('yy', '她拿出来一个苹果。')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('上个星期六，我第一次去中国朋友家。', 'Thứ Bảy tuần trước, tôi lần đầu đến nhà một người bạn Trung Quốc.'),
       ('我给他爷爷和奶奶准备了礼物。', 'Tôi chuẩn bị quà cho ông bà nội của bạn ấy.'),
       ('到他家的时候，他在下面等我。', 'Khi tôi đến, bạn ấy đợi tôi ở dưới nhà.'),
       ('我们一起上去，爷爷说：“快进来！”', 'Chúng tôi cùng lên, ông nói: “Mau vào đi!”'),
       ('都十二点了，饭菜都做好了，都是奶奶做的。', 'Đã 12 giờ rồi, cơm canh đã nấu xong, đều do bà nấu.'),
       ('吃完饭，我跟朋友一起走回学校。', 'Ăn xong, tôi cùng bạn đi bộ về trường.')]
tang_thu = {'cast': ['an'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: lǐwù', ['礼物', '准备', '奶茶', '酒店'], 0, 'lǐwù = 礼物.'),
        mcq('Chữ Hán của: xiàmiàn', ['下来', '下面', '下去', '下午'], 1, 'xiàmiàn = 下面.'),
        mcq('Chữ Hán của: zhǔnbèi', ['奶奶', '一会儿', '准备', '进来'], 2, 'zhǔnbèi = 准备.'),
        mcq('Chữ Hán của: jiǔdiàn', ['商场', '饭店', '奶茶', '酒店'], 3, 'jiǔdiàn = 酒店.'),
        mcq('Phiên âm của 一会儿', ['yíhuìr', 'yìhuìr', 'yīhuìr', 'yíhuǐr'], 0, '一 đứng trước thanh 4 đọc yí: yíhuìr.', zh='一会儿', vi=True),
        mcq('Phiên âm của 跟', ['gěn', 'gēn', 'gèn', 'kēn'], 1, '跟 đọc gēn (thanh 1).', zh='跟', vi=True),
        mcq('Phiên âm của 走', ['zhǒu', 'zóu', 'zǒu', 'zòu'], 2, '走 đọc zǒu (thanh 3).', zh='走', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [
        dict(type='passage', title='第一次去朋友家', lines=[dict(s='an', t=t, vi=v) for t, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='她给朋友的爷爷、奶奶准备了礼物。', ans=True, ex='我给他爷爷和奶奶准备了礼物。'),
        dict(type='rtf', zh='朋友在家里等她。', ans=False, ex='他在下面等我。'),
        dict(type='rtf', zh='饭菜是奶奶做的。', ans=True, ex='都是奶奶做的。'),
        dict(type='rtf', zh='吃完饭，她们是打车回学校的。', ans=False, ex='我跟朋友一起走回学校。')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='她什么时候去朋友家的？', model='上个星期六。', keys=[['星期六']], ex='上个星期六，我第一次去中国朋友家。'),
        dict(type='rq', zh='爷爷说什么了？', model='爷爷说：“快进来！”', keys=[['进来']], ex='爷爷说：“快进来！”'),
        dict(type='rq', zh='吃完饭她们做什么了？', model='她们一起走回学校了。', keys=[['走回']], ex='吃完饭，我跟朋友一起走回学校。')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['你什么时候下来？', '我一会儿就下去。'], ['这是送你们的礼物。', '你们太客气了！'], ['奶茶是你自己做的吗？', '不是，是爷爷买的。'], ['都十二点了。', '我们吃饭吧。']],
             ex='下来 → 下去; 礼物 → 太客气了; 自己做的吗 → 是爷爷买的; 都十二点了 → 吃饭吧.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='等', vi='đợi'), dict(type='stroke', ch='礼', vi='lễ, quà'), dict(type='stroke', ch='备', vi='chuẩn bị'),
        dict(type='stroke', ch='茶', vi='trà'), dict(type='stroke', ch='跟', vi='với'), dict(type='stroke', ch='店', vi='quán, tiệm')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['等你', '我', '在下面'], '我在下面等你', '我在下面等你。', 'Nơi chốn (在下面) trước động từ.'),
        order(['就', '我', '一会儿', '下去'], '我一会儿就下去', '我一会儿就下去。', '一会儿 + 就 + V.'),
        order(['进', '快', '教室来', '你们'], '你们快进教室来', '你们快进教室来。', 'Tân ngữ nơi chốn đặt trước 来.'),
        order(['了', '都', '十点', '快睡觉吧'], '都十点了快睡觉吧', '都十点了，快睡觉吧。', '都……了.'),
        order(['跟', '我', '妈妈', '去商场'], '我跟妈妈去商场', '我跟妈妈去商场。', '跟 + người + V.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Bạn mau xuống đi, mình đợi bạn ở dưới.', '你快下来吧，我在下面等你。', [['下来'], ['等']], 'Người nói ở dưới → 下来.'),
        tr('Đây là quà tặng bạn.', '这是送你的礼物。', [['礼物'], ['送', '给']], '送 + người + 的 + 礼物.'),
        tr('Đã 12 giờ rồi, chúng ta ăn cơm thôi.', '都十二点了，我们吃饭吧。', [['都'], ['了'], ['吃饭']], '都 + thời gian + 了.'),
        tr('Chúng tôi đi bộ về khách sạn.', '我们走回酒店。', [['走'], ['酒店']], '走回 + nơi chốn.')]},
    {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [
        tr('Nhìn tranh, viết một câu có “一会儿”.', '饭菜一会儿就做好了。', [['一会儿']], '一会儿就……了.', pic=IMG('mt-3.webp'))]},
]}

# ===================== 温故 · ÔN CỐ (Bài 4 + Bài 5) =====================
A4 = lambda f: f'media/4/{f}.mp3'
on_co = {'cast': ['wyx', 'an', 'ye', 'lw'], 'parts': [
    {'t': 'Phần 1 · Ôn Bài 4: nghe từ, chọn nghĩa', 'k': 'Từ vựng Bài 4', 'go': 'Cẩm Nang Bài 4', 'items': [
        lw('商场', ['trung tâm thương mại', 'khách sạn', 'trường học', 'nhà hàng'], 0, '商场: trung tâm thương mại.', au=A4('w-shangchang')),
        lw('裤子', ['cặp sách', 'quần', 'quà', 'màu sắc'], 1, '裤子: quần.', au=A4('w-kuzi')),
        lw('试', ['mặc', 'mua', 'thử', 'đợi'], 2, '试: thử.', au=A4('w-shi')),
        lw('颜色', ['màu đỏ', 'màu đen', 'màu trắng', 'màu sắc'], 3, '颜色: màu sắc.', au=A4('w-yanse')),
        lw('因为', ['bởi vì', 'cho nên', 'tại sao', 'với'], 0, '因为: bởi vì.', au=A4('w-yinwei')),
        lw('更', ['rất', 'càng, hơn', 'cũng', 'đều'], 1, '更: càng, hơn.', au=A4('w-geng'))]},
    {'t': 'Phần 2 · Ôn Bài 4: ngữ pháp', 'k': '过, 因为……所以……, cụm chữ 的', 'go': 'Cẩm Nang Bài 4', 'items': [
        mcq('Câu phủ định nào đúng?', ['我不去过北京。', '我没去过北京。'], 1, 'Phủ định: 没 + V + 过.'),
        mcq(None, ['过', '完', '更'], 0, 'V + 过: đã từng.', zh='我吃＿＿北京烤鸭，很好吃。'),
        mcq(None, ['所以', '因为', '更'], 0, '因为……所以…….', zh='因为下雨，＿＿我们没出去。'),
        mcq(None, ['红色的', '红色', '的红色'], 0, 'Cụm chữ 的 thay danh từ đã biết.', zh='这两条裤子，我喜欢＿＿。')]},
    {'t': 'Phần 3 · Ôn Bài 5: ngữ pháp', 'k': 'Bổ ngữ xu hướng, 都……了', 'go': 'Cẩm Nang Bài 5', 'items': [
        mcq('Em ở dưới nhà, gọi bạn ở trên lầu xuống:', ['你快下来吧！', '你快下去吧！'], 0, 'Hướng về phía người nói → 下来.'),
        mcq('Câu nào đúng?', ['你们快进来教室吧。', '你们快进教室来吧。'], 1, 'Tân ngữ nơi chốn đặt trước 来/去.'),
        mcq(None, ['都', '也', '还'], 0, '都……了: đã… rồi.', zh='＿＿十二点了，我们吃饭吧。'),
        mcq(None, ['来', '去', '下'], 0, 'Mang quà đến (về phía người nói) → 拿……来.', zh='你们太客气了，还拿这么多礼物＿＿！')]},
    {'t': 'Phần 4 · Nối Bài 4 với Bài 5', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường Bài 4, Bài 5', 'items': [
        dict(type='match', pairs=[['你来过这家商场吗？', '没来过，我们进去看看吧。'], ['你为什么不上来？', '因为我想在下面等你。'], ['这个礼物你喜欢吗？', '喜欢，我觉得红色的更好看。'], ['都八点了！', '我们快走吧。']],
             ex='来过吗 → 进去看看; 为什么 → 因为; 礼物 → 红色的更好看; 都八点了 → 快走吧.')]},
    {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['红色的裤子', '我', '穿过', '没'], '我没穿过红色的裤子', '我没穿过红色的裤子。', '没 + V + 过.'),
        order(['就', '下去', '我', '一会儿'], '我一会儿就下去', '我一会儿就下去。', '一会儿 + 就 + V.'),
        order(['所以', '因为', '吃了太多东西', '我们走回去'], '因为吃了太多东西所以我们走回去', '因为吃了太多东西，所以我们走回去。', '因为……所以…….')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 2) =====================
khoa_cu = {'cast': ['wyx', 'an', 'ye', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('酒店', IMG('h-jiudian.webp'), True, '酒店: khách sạn.'),
        ltf('奶茶', IMG('h-liwu.webp'), False, 'Câu nghe là 奶茶 (trà sữa); ảnh là 礼物 (quà).'),
        ltf('爷爷', IMG('h-yeye.webp'), True, '爷爷: ông nội.'),
        ltf('走', IMG('h-deng.webp'), False, 'Câu nghe là 走 (đi bộ); ảnh là 等 (đợi).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('wyx', '饭菜一会儿就做好了。', [IMG('mt-3.webp'), IMG('mt-1.webp'), IMG('mt-2.webp')], 0, '饭菜一会儿就做好了: cơm tối lát nữa xong.'),
        lpic('lw', '这是送你们的礼物。', [IMG('h-naicha.webp'), IMG('h-liwu.webp'), IMG('h-jiudian.webp')], 1, '礼物: quà.'),
        lpic('an', '我们打车去酒店吧。', [IMG('h-yeye.webp'), IMG('h-naicha.webp'), IMG('h-jiudian.webp')], 2, '酒店: khách sạn.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['那我一会儿就下去。', '这是送你们的礼物。', '奶茶也很好喝。'], 0, '快下来吧 → 我一会儿就下去。', tts=[L('an', '家月，快下来吧！')], al='Nghe câu hỏi'),
        mcq(None, ['好，我去等车。', '不是，是爷爷买的。', '我们走回去吧。'], 1, '是你自己做的吗？→ 不是，是……买的。', tts=[L('ye', '奶茶是你自己做的吗？')], al='Nghe câu hỏi'),
        mcq(None, ['都十二点了。', '我很喜欢。', '她们都是一飞的学生。'], 2, '她们是谁？→ 都是一飞的学生。', tts=[L('ye', '她们是谁？')], al='Nghe câu hỏi'),
        mcq(None, ['因为吃了太多东西。', '在前边的商场。', '我准备了礼物。'], 0, '为什么走回酒店？→ 因为…….', tts=[L('lw', '你们为什么是走回酒店的？')], al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['奶茶', '礼物', '酒店'], 0, '奶茶: trà sữa.', pic=IMG('h-naicha.webp')),
        mcq('Chọn từ đúng với ảnh:', ['爷爷', '奶奶', '老师'], 1, '奶奶: bà nội.', pic=IMG('h-nainai.webp')),
        mcq('Chọn từ đúng với ảnh:', ['走', '跟', '等'], 2, '等: đợi.', pic=IMG('h-deng.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['下面', '一会儿', '跟'], 0, '在下面等你: đợi ở dưới.', zh='我不上去了，就在＿＿等你。'),
        mcq(None, ['走', '准备', '奶茶'], 1, '准备礼物: chuẩn bị quà.', zh='这是给孩子们＿＿的礼物。'),
        mcq(None, ['走', '等', '跟'], 2, '跟我去: đi cùng tôi.', zh='吃完饭你们可以＿＿我去看看。'),
        mcq(None, ['都', '也', '就'], 0, '都……了: đã… rồi.', zh='＿＿八点半了，你还不起床吗？')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['还有时间，你上来吧。', '我不上去了，就在下面等你。'], ['这么多好吃的！', '都是我自己做的，你们多吃点儿。'], ['你在等谁？', '我在等我朋友。'], ['你们是怎么回酒店的？', '我们是走回去的。']],
             ex='上来吧 → 不上去了; 好吃的 → 多吃点儿; 等谁 → 等朋友; 怎么回 → 走回去.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['礼物', '这是', '送你们的'], '这是送你们的礼物', '这是送你们的礼物。', '送 + người + 的 + danh từ.'),
        order(['买回', '爸爸', '了', '很多水果'], '爸爸买回了很多水果', '爸爸买回了很多水果。', 'V + 回 + tân ngữ.'),
        tr('Mau vào đi!', '快进来吧！', [['进来']], 'Mời vào phía người nói → 进来.'),
        tr('Đã 9 giờ rồi, chúng ta đi nhanh lên thôi.', '都九点了，我们快走吧。', [['都'], ['了'], ['快']], '都……了.'),
        dict(type='rq', zh='你第一次去朋友家的时候，准备了什么礼物？', model='我准备了一些水果。', keys=[['准备']], ex='Trả lời theo ý em.')]},
]}

data = {'lesson': '5', 'noPy': True, 'cast': cast,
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
        b = [x for x in kiem(o, 5, None) if not x.startswith(('意思', '飞(', '帮(', '打(', '站(', '题(', '过(', '进('))]  # 不好意思 / 王一飞 / 帮个忙 là từ bài này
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

json.dump(data, open(B + 'skills-5.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
