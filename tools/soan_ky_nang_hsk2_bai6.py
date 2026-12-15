"""HSK 2 · Bài 6 (小雪，生日快乐！): soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-2/skills-6.json.
Khung chép tools/soan_ky_nang_bai4.py (HSK 1). Cô chốt 15/12/2026 cho HSK 2: KHÔNG phiên âm ở bài luyện tập → dữ liệu ghi `noPy: true`
và bỏ mọi trường phiên âm (p, op, qp, mp, pp, ap) trước khi lưu; skills.js ẩn nút Phiên âm khi có noPy.
Chỉ dùng từ đã học: HSK 1 + HSK 2 Bài 1–6 (kiểm bằng tools/tu_hsk2.py, script tự chặn từ bài sau).
Âm: âm sách (w-*.mp3, k*-*.mp3 của media/6) khi có; câu mới đọc máy (skills_audio.py) rồi kiểm ASR; từ Bài 5 (chưa có âm sách) đọc máy → o5-*.mp3.
Chạy: python3 tools/soan_ky_nang_hsk2_bai6.py && python3 tools/skills_audio.py content/hsk-2/skills-6.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
M = 'media/6/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'liu': {'img': 'content/hsk-2/' + M + 'av-liuming.webp', 'zh': '刘明', 'p': 'Liú Míng', 'vi': 'Lưu Minh', 'v': 'M'},
    'wyx': {'img': 'content/hsk-2/' + M + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'xx': {'img': 'content/hsk-2/' + M + 'av-liuxiaoxue.webp', 'zh': '刘小雪', 'p': 'Liú Xiǎoxuě', 'vi': 'Lưu Tiểu Tuyết', 'v': 'F2'},
    'xm': {'img': 'content/hsk-2/' + M + 'av-liuxiaoming.webp', 'zh': '刘小明', 'p': 'Liú Xiǎomíng', 'vi': 'Lưu Tiểu Minh', 'v': 'M2'},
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
van_thanh = {'cast': ['liu', 'wyx', 'xx', 'xm'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('生日', ['quà', 'sinh nhật', 'bánh kem', 'vui vẻ'], 1, '生日: sinh nhật.'),
        lw('忘', ['quên', 'vẽ', 'mở ra', 'đón'], 0, '忘: quên.'),
        lw('快乐', ['thoải mái', 'nhanh', 'vui vẻ', 'dài'], 2, '快乐: vui vẻ.'),
        lw('舒服', ['vui vẻ', 'mệt', 'giường', 'thoải mái, dễ chịu'], 3, '舒服: thoải mái, dễ chịu.'),
        lw('打开', ['mở ra', 'mua', 'vẽ', 'quên'], 0, '打开: mở ra, bóc ra.'),
        lw('长', ['to', 'dài', 'nhỏ', 'nhiều'], 1, '长: dài.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('蛋糕', IMG('h-dangao.webp'), True, '蛋糕: bánh kem.'),
        ltf('鱼', IMG('h-rou.webp'), False, 'Câu nghe là 鱼 (cá); ảnh là 肉 (thịt).'),
        ltf('床', IMG('h-chuang.webp'), True, '床: giường.'),
        ltf('画笔', IMG('h-shengri.webp'), False, 'Câu nghe là 画笔 (bút vẽ); ảnh là bánh sinh nhật.'),
        ltf('打开', IMG('h-dakai.webp'), True, '打开: mở ra (mở hộp quà).')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('wyx', '我喜欢吃鱼。', [IMG('h-hua.webp'), IMG('h-yu.webp'), IMG('h-wang.webp')], 1, '鱼: cá.'),
        lpic('liu', '她今天很快乐。', [IMG('h-kuaile.webp'), IMG('h-shufu.webp'), IMG('h-huabi.webp')], 0, '快乐: vui vẻ.'),
        lpic('xx', '我们一起过生日。', [IMG('h-chang.webp'), IMG('h-de.webp'), IMG('mt-4.webp')], 1, '过生日: đón sinh nhật.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([L('wyx', '明天是谁的生日？'), L('liu', '明天是女儿的生日，我们给她买个蛋糕吧。')],
            ['明天是女儿的生日。', '明天是妈妈的生日。', '今天是女儿的生日。'], 0, '明天是女儿的生日。'),
        ldq([L('xm', '姐姐，你喜欢这个礼物吗？'), L('xx', '喜欢！我很喜欢画画。')],
            ['姐姐不喜欢这个礼物。', '姐姐喜欢画画。', '姐姐想去买礼物。'], 1, '我很喜欢画画: chị rất thích vẽ.'),
        ldq([L('liu', '今天你想吃什么？'), L('xx', '我想吃鱼啊肉啊什么的。')],
            ['小雪想吃面条儿。', '小雪想吃蛋糕。', '小雪想吃鱼和肉。'], 2, '鱼啊肉啊什么的: cá, thịt…'),
        ldq([L('wyx', '孩子们呢？'), L('liu', '他们早早地上床了，明天不上学。')],
            ['孩子们上床了。', '孩子们出去玩了。', '孩子们在吃饭。'], 0, '早早地上床了: lên giường từ sớm.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['忘', '什么的', '地', '舒舒服服', '打开'],
             tts=[dict(s='xm', t='姐姐，明天是妈妈的生日，你没忘吧？', gap='忘'),
                  dict(s='xx', t='没忘。我给她买了蛋糕、苹果什么的。', gap='什么的'),
                  dict(s='xm', t='我画了一张画，我妈妈会高高兴兴地看。', gap='地'),
                  dict(s='xx', t='妈妈工作很累，明天让她舒舒服服休息一天吧。', gap='舒舒服服'),
                  dict(s='xm', t='好！明天早上让妈妈打开礼物。', gap='打开')],
             ex={'忘': '没忘吧？: không quên chứ?', '什么的': 'liệt kê: A、B + 什么的', '地': 'tính từ lặp lại + 地 + động từ',
                 '舒舒服服': '舒服 lặp lại: AABB', '打开': '打开礼物: mở quà'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['liu', 'wyx', 'xx', 'xm'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('明天就是女儿的生日了。', 'Ngày mai là sinh nhật con gái rồi.', K('k1-1')),
        say('就送画笔吧！', 'Thế thì tặng bút vẽ nhé!', K('k1-4')),
        say('小雪，生日快乐！', 'Chúc mừng sinh nhật Tiểu Tuyết!', K('k2-1')),
        say('你打开看看喜欢不喜欢。', 'Con mở ra xem có thích không.', K('k2-4')),
        say('画笔！我很喜欢！', 'Bút vẽ ạ! Con rất thích!', K('k2-5')),
        say('长长的面条儿，大大的蛋糕。', 'Mì sợi dài dài, bánh kem to to.', K('k3-2')),
        say('过生日真好啊！', 'Sinh nhật thật tuyệt!', K('k3-6'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [
        chat('你的生日是什么时候？', '我的生日是五月八号。', ['我的生日是', '我的生日'], ['我的生日是五月八号'], 'Trả lời: 我的生日是 + tháng + ngày。'),
        chat('过生日的时候，你喜欢吃什么？', '我喜欢吃蛋糕、面条儿什么的。', ['我喜欢吃', '喜欢吃', '我想吃'], ['我喜欢吃蛋糕', '我喜欢吃鱼'], 'Có thể dùng 什么的 để liệt kê.'),
        chat('你喜欢画画吗？', '我很喜欢画画。/ 我不喜欢画画。', ['我很喜欢', '我喜欢', '我不喜欢', '喜欢'], ['我很喜欢画画', '我不喜欢画画'], '喜欢 + 画画.'),
        chat('朋友过生日，你送他什么礼物？', '我送他一本书。', ['我送他', '送他', '我送', '我给他'], ['我送他一本书', '我送他画笔'], '送 + người + quà.'),
        chat('你家的床舒服吗？', '我家的床很舒服。', ['很舒服', '不舒服', '我家的床', '舒服'], ['我家的床很舒服', '很舒服'], '很舒服 / 不太舒服.')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('mt-1.webp'), model='大家高高兴兴地给他过生日。', keys=[['生日'], ['高兴']], tts=[L('yy', '大家高高兴兴地给他过生日。')]),
        dict(type='picsay', pic=IMG('mt-3.webp'), model='奶奶做了长长的面条儿。', keys=[['面条'], ['长']], tts=[L('yy', '奶奶做了长长的面条儿。')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('今天是我的生日。', 'Hôm nay là sinh nhật tôi.'),
       ('早上，我姐姐送了我一些画笔。', 'Buổi sáng, chị gái tôi tặng tôi mấy chiếc bút vẽ.'),
       ('中午，妈妈做了长长的面条儿，还有鱼啊肉啊什么的。', 'Buổi trưa, mẹ nấu mì sợi dài, còn có cá, thịt…'),
       ('晚上，爸爸买回来一个大大的蛋糕。', 'Buổi tối, bố mua về một chiếc bánh kem thật to.'),
       ('吃完蛋糕，我们一家人高高兴兴地出去玩了。', 'Ăn bánh xong, cả nhà vui vẻ đi chơi.'),
       ('回家后，我累了，舒舒服服地睡了一觉。', 'Về nhà, tôi mệt, ngủ một giấc thật thoải mái.'),
       ('今天我很快乐！', 'Hôm nay tôi rất vui!')]
tang_thu = {'cast': ['xm'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: shēngrì', ['生日', '快乐', '蛋糕', '舒服'], 0, 'shēngrì = 生日.'),
        mcq('Chữ Hán của: dàngāo', ['画笔', '蛋糕', '打开', '生日'], 1, 'dàngāo = 蛋糕.'),
        mcq('Chữ Hán của: chuáng', ['长', '肉', '床', '鱼'], 2, 'chuáng = 床.'),
        mcq('Chữ Hán của: wàng', ['画', '过', '地', '忘'], 3, 'wàng = 忘.'),
        mcq('Phiên âm của 舒服', ['shūfú', 'shūfu', 'shǔfu', 'shūfū'], 1, 'Chữ thứ hai đọc thanh nhẹ: shūfu.', zh='舒服', vi=True),
        mcq('Phiên âm của 长 (dài)', ['cháng', 'zhǎng', 'chǎng', 'chàng'], 0, '长 (dài) đọc cháng.', zh='长', vi=True),
        mcq('Phiên âm của 地 trong 高兴地', ['dì', 'de', 'dí', 'dē'], 1, '地 là trợ từ kết cấu thì đọc de (thanh nhẹ).', zh='地', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [
        dict(type='passage', title='我的生日', lines=[dict(s='xm', t=t, vi=v) for t, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='姐姐送了他一些画笔。', ans=True, ex='早上，我姐姐送了我一些画笔。'),
        dict(type='rtf', zh='中午妈妈做了蛋糕。', ans=False, ex='Buổi trưa mẹ nấu mì; bánh kem là bố mua buổi tối.'),
        dict(type='rtf', zh='吃完蛋糕，他们出去玩了。', ans=True, ex='吃完蛋糕，我们一家人高高兴兴地出去玩了。'),
        dict(type='rtf', zh='回家后，他不想睡觉。', ans=False, ex='他舒舒服服地睡了一觉。')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='晚上谁买了蛋糕？', model='爸爸买了蛋糕。', keys=[['爸爸']], ex='晚上，爸爸买回来一个大大的蛋糕。'),
        dict(type='rq', zh='中午妈妈做了什么？', model='妈妈做了长长的面条儿。', keys=[['面条']], ex='妈妈做了长长的面条儿，还有鱼啊肉啊什么的。'),
        dict(type='rq', zh='他今天快乐吗？', model='他今天很快乐。', keys=[['快乐']], forbid=['不快乐'], ex='今天我很快乐！')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['今天是谁的生日？', '是我妹妹的生日。'], ['你想吃什么？', '鱼啊肉啊什么的。'], ['这个礼物你喜欢吗？', '很喜欢，谢谢！'], ['这张床怎么样？', '很舒服。']],
             ex='谁的生日 → 是……的生日; 吃什么 → 什么的; 喜欢吗 → 很喜欢; 怎么样 → 很舒服.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='忘', vi='quên'), dict(type='stroke', ch='画', vi='vẽ'), dict(type='stroke', ch='糕', vi='bánh (蛋糕)'),
        dict(type='stroke', ch='乐', vi='vui (快乐)'), dict(type='stroke', ch='鱼', vi='cá'), dict(type='stroke', ch='床', vi='giường')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['生日', '明天', '女儿的', '是'], '明天是女儿的生日', '明天是女儿的生日。', 'Thời gian + 是 + ……的生日.'),
        order(['我', '买了', '大大的', '蛋糕'], '我买了大大的蛋糕', '我买了大大的蛋糕。', 'Tính từ lặp lại 大大的 đứng trước danh từ.'),
        order(['地', '高高兴兴', '玩', '我们'], '我们高高兴兴地玩', '我们高高兴兴地玩。', 'Tính từ + 地 + động từ.'),
        order(['桌子上', '有', '书和', '画笔', '什么的'], '桌子上有书和画笔什么的', '桌子上有书和画笔什么的。', '什么的 đứng cuối chuỗi liệt kê.'),
        order(['快', '打开', '看看', '你'], '你快打开看看', '你快打开看看。', '快 + động từ: mau làm gì.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Chúc mừng sinh nhật!', '生日快乐！', [['生日快乐']], '生日快乐！'),
        tr('Tôi quên rồi.', '我忘了。', [['忘']], '忘 + 了.'),
        tr('Cái giường này rất thoải mái.', '这张床很舒服。', [['床'], ['舒服']], 'Lượng từ của 床 là 张.'),
        tr('Họ vui vẻ đi chơi.', '他们高高兴兴地出去玩。', [['高兴'], ['地'], ['玩']], 'Tính từ lặp lại + 地 + động từ.', forbid=['高兴的玩'])]},
    {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [
        tr('Nhìn tranh, viết một câu có “什么的”.', '桌子上有电脑、杯子什么的。', [['什么的'], ['桌子', '电脑', '杯子']], 'A、B + 什么的.', pic=IMG('mt-2.webp'))]},
]}

# ===================== 温故 · ÔN CỐ (Bài 5 + Bài 6) =====================
O5 = [('下来', 'o5-xialai'), ('等', 'o5-deng'), ('礼物', 'o5-liwu'), ('准备', 'o5-zhunbei'), ('奶茶', 'o5-naicha'), ('一会儿', 'o5-yihuir')]
on_co = {'cast': ['liu', 'wyx', 'xx', 'xm'], 'parts': [
    {'t': 'Phần 1 · Ôn Bài 5: nghe từ, chọn nghĩa', 'k': 'Từ vựng Bài 5', 'go': 'Cẩm Nang Bài 5', 'items': [
        lw('下来', ['lên', 'xuống (về phía người nói)', 'vào', 'về'], 1, '下来: xuống (hướng về phía người nói).', au=K('o5-xialai')),
        lw('等', ['đợi', 'đi bộ', 'chuẩn bị', 'mua'], 0, '等: đợi.', au=K('o5-deng')),
        lw('礼物', ['bánh kem', 'trà sữa', 'quà', 'sinh nhật'], 2, '礼物: quà.', au=K('o5-liwu')),
        lw('准备', ['đợi', 'mở ra', 'quên', 'chuẩn bị'], 3, '准备: chuẩn bị.', au=K('o5-zhunbei')),
        lw('奶茶', ['trà sữa', 'cà phê', 'nước', 'mì'], 0, '奶茶: trà sữa.', au=K('o5-naicha')),
        lw('一会儿', ['một ngày', 'một lát', 'một lần', 'một chút'], 1, '一会儿: một lát.', au=K('o5-yihuir'))]},
    {'t': 'Phần 2 · Ôn Bài 5: ngữ pháp', 'k': 'Bổ ngữ xu hướng, 都……了', 'go': 'Cẩm Nang Bài 5', 'items': [
        mcq('(Người nói ở dưới) Chọn từ đúng:', ['来', '去'], 0, 'Hướng về phía người nói dùng 来: 下来.', zh='你快下＿＿吧，我在下面等你。'),
        mcq('(Người nói ở dưới, người nghe ở trên) Chọn từ đúng:', ['来', '去'], 1, 'Rời xa người nghe đang ở trên → 上去: 我不上去了.', zh='我不上＿＿了，就在下面等你。'),
        mcq(None, ['了', '的', '吗'], 0, 'Cấu trúc 都……了: đã… rồi.', zh='都十二点＿＿，你快睡觉吧。'),
        mcq(None, ['回家去', '回去家', '去回家'], 0, 'Tân ngữ chỉ nơi chốn đặt trước 来/去: 回家去.', zh='我们＿＿吧。')]},
    {'t': 'Phần 3 · Ôn Bài 6: ngữ pháp', 'k': 'Tính từ lặp lại, 什么的, 地', 'go': 'Cẩm Nang Bài 6', 'items': [
        mcq(None, ['小小', '小小小', '很小小'], 0, 'Tính từ một âm tiết lặp lại: AA → 小小的.', zh='这只猫＿＿的，真让人喜欢。'),
        mcq(None, ['地', '的', '了'], 0, 'Tính từ + 地 + động từ.', zh='我们高高兴兴＿＿玩。'),
        mcq(None, ['什么的', '什么', '怎么样'], 0, 'Liệt kê chưa hết: ……什么的.', zh='桌子上有电脑、杯子＿＿。'),
        mcq(None, ['舒服舒服', '舒舒服服', '舒服服'], 1, 'Tính từ hai âm tiết AB lặp lại thành AABB.', zh='明天不上学，我想＿＿地睡一觉。')]},
    {'t': 'Phần 4 · Nối Bài 5 với Bài 6', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường Bài 5, Bài 6', 'items': [
        dict(type='match', pairs=[['你给妈妈准备了什么礼物？', '画笔、书什么的。'], ['你在哪儿等我？', '我在下面等你。'], ['蛋糕呢？', '都吃完了。'], ['我们什么时候出去玩？', '一会儿就去。']],
             ex='准备礼物 → 什么的; 在哪儿等 → 在下面等; 呢 → 都……了; 什么时候 → 一会儿.')]},
    {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['下来', '你', '吧', '快'], '你快下来吧', '你快下来吧。', '快 + động từ + 来 + 吧.'),
        order(['都', '十点', '了', '睡觉吧', '你快'], '都十点了你快睡觉吧', '都十点了，你快睡觉吧。', '都……了，……'),
        order(['地', '早早', '上床了', '孩子们'], '孩子们早早地上床了', '孩子们早早地上床了。', 'Tính từ lặp lại + 地 + động từ.')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 2) =====================
khoa_cu = {'cast': ['liu', 'wyx', 'xx', 'xm'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('鱼', IMG('h-yu.webp'), True, '鱼: cá.'),
        ltf('蛋糕', IMG('h-chuang.webp'), False, 'Câu nghe là 蛋糕 (bánh kem); ảnh là 床 (giường).'),
        ltf('画', IMG('h-hua.webp'), True, '画: vẽ.'),
        ltf('快乐', IMG('h-wang.webp'), False, 'Câu nghe là 快乐 (vui vẻ); ảnh là 忘 (quên).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('xx', '妹妹在画画。', [IMG('ws-huahua.webp'), IMG('h-dakai.webp'), IMG('h-chang.webp')], 0, '画画: vẽ tranh.'),
        lpic('liu', '我太累了，想舒舒服服地睡一觉。', [IMG('h-kuaile.webp'), IMG('h-shufu.webp'), IMG('h-huabi.webp')], 1, '舒舒服服地睡一觉: ngủ một giấc thoải mái.'),
        lpic('wyx', '你看，这个礼物怎么样？', [IMG('h-rou.webp'), IMG('mt-2.webp'), IMG('ws-dakai.webp')], 2, '礼物: quà.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['是我女儿的生日。', '我很喜欢。', '我们去买礼物。'], 0, '谁的生日？→ 是……的生日。', tts=[L('wyx', '明天是谁的生日？')], al='Nghe câu hỏi'),
        mcq(None, ['明天上午。', '很好，我很喜欢。', '在床上。'], 1, '怎么样？→ 很好。', tts=[L('liu', '你觉得这个礼物怎么样？')], al='Nghe câu hỏi'),
        mcq(None, ['吃蛋糕。', '很快乐。', '出去玩。'], 2, '要做什么？→ 出去玩。', tts=[L('xm', '他们吃完饭要做什么？')], al='Nghe câu hỏi'),
        mcq(None, ['画我们的家。', '我忘了。', '鱼和肉。'], 0, '想画什么？→ 画我们的家。', tts=[L('wyx', '你想画什么？')], al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['蛋糕', '面条儿', '肉'], 0, '蛋糕: bánh kem.', pic=IMG('h-dangao.webp')),
        mcq('Chọn từ đúng với ảnh:', ['床', '画笔', '鱼'], 1, '画笔: bút vẽ.', pic=IMG('h-huabi.webp')),
        mcq('Chọn từ đúng với ảnh:', ['忘', '过', '打开'], 2, '打开: mở ra.', pic=IMG('h-dakai.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['快乐', '舒服', '长'], 0, '生日快乐！', zh='小雪，生日＿＿！'),
        mcq(None, ['画', '忘', '过'], 1, '我还真忘了: tôi quên thật rồi.', zh='你不说，我还真＿＿了。'),
        mcq(None, ['大', '长', '快乐'], 1, '裤子太长了: quần dài quá.', zh='这条裤子太＿＿了，他不能穿。'),
        mcq(None, ['的', '地', '了'], 1, 'Tính từ + 地 + động từ (说).', zh='孩子们高兴＿＿说：“谢谢！”')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['明天是谁的生日？', '是我妈妈的生日。'], ['你想画点儿什么？', '画我们的家。'], ['桌子上有什么？', '有电脑、书什么的。'], ['孩子们呢？', '他们早早地上床了。']],
             ex='谁的生日 / 画什么 / 有什么 / ……呢.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['送', '我们', '画笔', '她', '吧'], '我们送她画笔吧', '我们送她画笔吧。', '送 + người + quà.'),
        order(['长长的', '面条儿', '妈妈', '做了'], '妈妈做了长长的面条儿', '妈妈做了长长的面条儿。', '长长的 + danh từ.'),
        tr('Bạn mở ra xem đi.', '你打开看看吧。', [['打开'], ['看看', '看']], '打开 + 看看.'),
        tr('Hôm qua tôi đón sinh nhật rất vui.', '昨天我过了一个很快乐的生日。', [['过'], ['生日'], ['快乐']], '过生日: đón sinh nhật.'),
        dict(type='rq', zh='过生日的时候，你想吃什么？', model='我想吃蛋糕、面条儿什么的。', keys=[['吃']], ex='Trả lời theo ý em, có thể dùng 什么的.')]},
]}

data = {'lesson': '6', 'noPy': True, 'cast': cast,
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
        b = kiem(o, 6, None)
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

# âm từ Bài 5 (chưa có âm sách): đọc máy
from skills_audio import synth
for w, f in O5:
    if not os.path.exists(B + K(f)): synth(w + '。', 'F', B + K(f))
json.dump(data, open(B + 'skills-6.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
