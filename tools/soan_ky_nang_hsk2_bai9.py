"""HSK 2 · Bài 9 (我去买杯奶茶): các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-2/skills-9.json (khung soan_ky_nang_hsk2_bai6.py).
KHÔNG phiên âm (`noPy`); chỉ từ HSK 1 + HSK 2 Bài 1–9 (tu_hsk2.kiem chặn). Ôn Cố/Khoa Cử trộn kiến thức Bài 6–8 (cô chốt 21/12/2026); từ cũ dùng âm sách media/7–8.
Chạy: python3 tools/soan_ky_nang_hsk2_bai9.py && python3 tools/skills_audio.py content/hsk-2/skills-9.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
M = 'media/9/'
def IMG(f, alt=''): return dict(img=(f if f.startswith('media/') else M + f), alt=alt)
K = lambda f: M + f + '.mp3'
W5 = lambda f: 'media/5/w-' + f + '.mp3'
W6 = lambda f: 'media/6/w-' + f + '.mp3'
W7 = lambda f: 'media/7/w-' + f + '.mp3'
W8 = lambda f: 'media/8/w-' + f + '.mp3'
I7 = lambda f: IMG('media/7/' + f + '.webp')
AV = 'content/hsk-2/' + M

cast = {
    'wx': {'img': AV + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'lm': {'img': AV + 'av-liuming.webp', 'zh': '刘明', 'p': 'Liú Míng', 'vi': 'Lưu Minh', 'v': 'M2'},
    'yy': {'img': 'img/nv/yaoyao.webp', 'zh': '瑶瑶', 'p': 'Yáoyao', 'vi': 'YAOYAO', 'v': 'F2'},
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
van_thanh = {'cast': ['wx', 'lm'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('旁边', ['bên trong', 'bên phải', 'bên cạnh', 'cửa ra vào'], 2, '旁边: bên cạnh.'),
        lw('走路', ['đi bộ', 'chạy bộ', 'bơi', 'bắt taxi'], 0, '走路: đi bộ.'),
        lw('个子', ['cậu bé', 'chiều cao', 'điện thoại', 'cái bàn'], 1, '个子: vóc dáng, chiều cao.'),
        lw('近', ['xa', 'cao', 'nhanh', 'gần'], 3, '近: gần. (Trái nghĩa: 远)'),
        lw('门口', ['phòng học', 'cửa ra vào', 'bến xe', 'bên ngoài'], 1, '门口: cửa ra vào, cổng.'),
        lw('周', ['tuần', 'tháng', 'năm', 'ngày'], 0, '周: tuần.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('咖啡', IMG('h-kafei.webp'), True, '咖啡: cà phê.'),
        ltf('走路', IMG('media/7/h-paobu.webp'), False, 'Câu nghe là 走路 (đi bộ); trong ảnh là chạy bộ 跑步.'),
        ltf('高', IMG('h-ai.webp'), False, 'Câu nghe là 高 (cao); cậu bé trong ảnh thấp 矮.'),
        ltf('男孩儿', IMG('h-nanhair.webp'), True, '男孩儿: cậu bé.'),
        ltf('坏', IMG('h-huai.webp'), True, '坏: hỏng. Điện thoại trong ảnh bị hỏng.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('lm', '我在门口等你。', [IMG('h-menkou.webp'), IMG('h-kafei.webp'), IMG('h-gezi.webp')], 0, '门口: cửa ra vào.'),
        lpic('wx', '左边的男孩儿没有右边的那么高。', [IMG('h-nanhair.webp'), IMG('mt-3.webp'), IMG('mt-4.webp')], 2, '没有……那么高: không cao bằng.'),
        lpic('lm', '公司离我家很近，我每天走路上班。', [IMG('h-huai.webp'), IMG('h-zoulu.webp'), IMG('h-zhou.webp')], 1, '走路上班: đi bộ đi làm.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([L('wx', '你家离公司远吗？'), L('lm', '不远，走十分钟就到了。')],
            ['刘明家离公司很远。', '刘明家离公司很近。', '刘明开车去公司。'], 1, '走十分钟就到了 → 很近.'),
        ldq([L('lm', '你想喝咖啡吗？'), L('wx', '不想，我觉得咖啡没有奶茶好喝。')],
            ['王一雪觉得奶茶更好喝。', '王一雪觉得咖啡更好喝。', '王一雪什么都不想喝。'], 0, '咖啡没有奶茶好喝 = 奶茶比咖啡好喝.'),
        ldq([L('wx', '你昨天做什么了？'), L('lm', '我踢了两个小时足球，看了一个小时电视。')],
            ['刘明看了两个小时电视。', '刘明昨天没有运动。', '刘明踢了两个小时足球。'], 2, '踢了两个小时足球.'),
        ldq([L('lm', '你的手机怎么了？'), L('wx', '坏了，我想买个新的。')],
            ['王一雪买了新手机。', '王一雪的手机坏了。', '王一雪没有手机。'], 1, '手机坏了，想买个新的.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['旁边', '离', '走路', '那么', '近'],
             tts=[dict(s='lm', t='那家咖啡店离这儿远吗？', gap='离'),
                  dict(s='wx', t='不远，就在医院旁边。', gap='旁边'),
                  dict(s='lm', t='我们打车去吧。'),
                  dict(s='wx', t='这么近，还是走路去吧。', gap='走路'),
                  dict(s='lm', t='好吧。那家的咖啡好喝吗？'),
                  dict(s='wx', t='好喝，但是没有你做的那么好喝。', gap='那么')],
             ex={'离': 'A 离 B + 远 / 近', '旁边': 'bên cạnh', '走路': 'đi bộ', '那么': 'A 没有 B 那么 + tính từ', '近': 'gần'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['wx', 'lm'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('儿子的裤子坏了，我们给他买条新的吧。', 'Quần của con trai hỏng rồi, chúng ta mua cho con cái mới đi.', K('k1-1')),
        say('没有你上次买的那条好看。', 'Không đẹp bằng chiếc em mua lần trước.', K('k1-4')),
        say('儿子的个子没有他那么高，穿上就不会太好看。', 'Con trai mình không cao bằng cậu bé đó, mặc vào sẽ không đẹp lắm.', K('k1-6')),
        say('咖啡店离这儿有点儿远。', 'Quán cà phê cách đây hơi xa.', K('k2-3')),
        say('那你等一下，我去买杯奶茶。', 'Vậy anh đợi một lát, em đi mua cốc trà sữa.', K('k2-5')),
        say('这里离家很近，还是走路吧。', 'Chỗ này cách nhà rất gần, hay là đi bộ đi.', K('k3-2')),
        say('走半个多小时就到了。', 'Đi hơn nửa tiếng là tới.', K('k3-4'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [
        chat('你家离学校远吗？', '不远，我家离学校很近。', ['不远', '远', '很远', '很近', '我家离'], ['我家离学校很近', '我家离学校有点儿远', '不远'], '我家离学校 + 很近 / 很远。'),
        chat('你每天怎么去学校？', '我每天走路去学校。', ['我每天', '走路', '坐', '我走路', '我坐', '开车'], ['我每天走路去学校', '我坐公交车去学校'], '走路去 / 坐公交车去 / 开车去。'),
        chat('你喜欢喝咖啡还是喝奶茶？', '我喜欢喝奶茶，我觉得咖啡没有奶茶好喝。', ['我喜欢', '喜欢喝', '奶茶', '咖啡', '都'], ['我喜欢喝奶茶', '我喜欢喝咖啡', '都喜欢'], '我喜欢喝……，……没有……好喝。'),
        chat('你昨天学习了多长时间？', '我昨天学习了两个小时。', ['我昨天', '学习了', '我学习了', '学了', '我学了', '昨天'], ['我昨天学习了两个小时', '我学了一个小时'], '学习了 + thời lượng。'),
        chat('你有爸爸高吗？', '没有，我没有爸爸那么高。', ['没有', '有', '我没有', '我比', '我有'], ['没有', '我没有爸爸高', '我比爸爸高'], '我没有爸爸那么高。/ 我比爸爸高。')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('mt-4.webp'), model='左边的孩子没有右边的那么高。', keys=[['没有', '比'], ['高']], tts=[L('yy', '左边的孩子没有右边的那么高。')]),
        dict(type='picsay', pic=IMG('h-huai.webp'), model='这个手机坏了。', keys=[['手机'], ['坏']], tts=[L('yy', '这个手机坏了。')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('这周我休息，今天跟妻子去买东西。', 'Tuần này tôi được nghỉ, hôm nay cùng vợ đi mua đồ.'),
       ('商场离我们家很近，走十多分钟就到了。', 'Trung tâm thương mại cách nhà chúng tôi rất gần, đi hơn mười phút là tới.'),
       ('妻子的手机坏了，她想买个新的。', 'Điện thoại của vợ hỏng rồi, cô ấy muốn mua cái mới.'),
       ('她看了一个小时手机，觉得白色的比黑色的好看。', 'Cô ấy xem điện thoại một tiếng, thấy cái trắng đẹp hơn cái đen.'),
       ('但是白色的没有黑色的那么便宜，她就没买。', 'Nhưng cái trắng không rẻ bằng cái đen nên cô ấy không mua.'),
       ('商场旁边有家咖啡店，我们坐了一会儿，喝了杯咖啡。', 'Bên cạnh trung tâm thương mại có quán cà phê, chúng tôi ngồi một lát, uống cốc cà phê.'),
       ('晚上，我在网上给她买了那个白色的手机。', 'Buổi tối, tôi mua chiếc điện thoại trắng đó cho cô ấy trên mạng.')]
tang_thu = {'cast': ['lm'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: pángbiān', ['左边', '旁边', '外边', '右边'], 1, 'pángbiān = 旁边.'),
        mcq('Chữ Hán của: zǒu lù', ['跑步', '走路', '坐车', '上课'], 1, 'zǒu lù = 走路.'),
        mcq('Chữ Hán của: kāfēi', ['奶茶', '牛奶', '咖啡', '蛋糕'], 2, 'kāfēi = 咖啡.'),
        mcq('Chữ Hán của: nàme', ['那么', '什么', '怎么', '这么'], 0, 'nàme = 那么.'),
        mcq('Phiên âm của 离', ['lǐ', 'lì', 'nǐ', 'lí'], 3, '离: lí.', zh='离', vi=True),
        mcq('Phiên âm của 门口', ['ménkōu', 'ménkǒu', 'mènkǒu', 'mínkǒu'], 1, '门口: ménkǒu.', zh='门口', vi=True),
        mcq('Phiên âm của 这样', ['zhèyàng', 'zhēyàng', 'zhèyáng', 'zèyàng'], 0, '这样: zhèyàng.', zh='这样', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [
        dict(type='passage', title='去商场', lines=[dict(s='lm', t=t, vi=v) for t, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='商场离他们家很远。', ans=False, ex='商场离我们家很近.'),
        dict(type='rtf', zh='他们是走路去商场的。', ans=True, ex='走十多分钟就到了.'),
        dict(type='rtf', zh='黑色的手机比白色的便宜。', ans=True, ex='白色的没有黑色的那么便宜 = 黑色的比白色的便宜.'),
        dict(type='rtf', zh='咖啡店在他们家旁边。', ans=False, ex='商场旁边有家咖啡店.')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='妻子为什么想买新手机？', model='因为她的手机坏了。', keys=[['坏']], ex='妻子的手机坏了。'),
        dict(type='rq', zh='妻子看手机看了多长时间？', model='她看了一个小时。', keys=[['一个小时', '1个小时', '一小时']], ex='她看了一个小时手机。'),
        dict(type='rq', zh='那个白色的手机是在哪儿买的？', model='是在网上买的。', keys=[['网上']], ex='晚上，我在网上给她买了那个白色的手机。')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['咖啡店离这儿远吗？', '不远，就在学校门口。'], ['你等了多长时间？', '等了二十分钟。'], ['弟弟有你高吗？', '没有，我比他高。'], ['你想喝点儿什么？', '来杯咖啡吧。']],
             ex='离这儿远吗 → 不远; 多长时间 → 二十分钟; 有你高吗 → 没有; 喝什么 → 咖啡.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='坏', vi='hỏng'), dict(type='stroke', ch='高', vi='cao'), dict(type='stroke', ch='离', vi='cách'),
        dict(type='stroke', ch='近', vi='gần'), dict(type='stroke', ch='旁', vi='bên cạnh'), dict(type='stroke', ch='周', vi='tuần')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['那么高', '我', '没有', '哥哥'], '我没有哥哥那么高', '我没有哥哥那么高。', 'A + 没有 + B + 那么 + tính từ.', alt=['哥哥没有我那么高']),
        order(['离这儿', '远', '咖啡店', '有点儿'], '咖啡店离这儿有点儿远', '咖啡店离这儿有点儿远。', 'A + 离 + B + 有点儿远.'),
        order(['电视', '看了', '她', '一个晚上'], '她看了一个晚上电视', '她看了一个晚上电视。', 'V + 了 + thời lượng + O.'),
        order(['两个小时', '跑步', '他', '跑了'], '他跑步跑了两个小时', '他跑步跑了两个小时。', '跑步 là động từ li hợp → lặp lại 跑.'),
        order(['每天', '去学校', '走路', '我'], '我每天走路去学校', '我每天走路去学校。', '走路 + 去 + nơi chốn.', alt=['每天我走路去学校'])]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Trà sữa không đắt bằng cà phê.', '奶茶没有咖啡贵。', [['奶茶没有咖啡', '咖啡比奶茶'], ['贵']], 'A 没有 B (那么) + tính từ.', forbid=['很贵', '非常贵']),
        tr('Nhà tôi cách công ty rất gần.', '我家离公司很近。', [['离公司', '离我家'], ['近']], 'A 离 B + 很近.'),
        tr('Chúng tôi đã đợi hai mươi phút.', '我们等了二十分钟。', [['等了'], ['二十分钟', '20分钟']], 'V + 了 + thời lượng.'),
        tr('Tuần sau tôi nghỉ.', '下周我休息。', [['下周', '下个星期', '下星期'], ['休息']], '下周: tuần sau.')]},
    {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [
        tr('Nhìn tranh, viết một câu có “没有”.', '左边的孩子没有右边的那么高。', [['没有'], ['高']], 'A 没有 B 那么高.', pic=IMG('mt-4.webp')),
        tr('Nhìn tranh, viết một câu có “走路”.', '他每天走路去公司。', [['走路']], '走路去 + nơi chốn.', pic=IMG('h-zoulu.webp'))]},
]}

# ===================== 温故 · ÔN CỐ (Bài 6–8 + Bài 9) =====================
on_co = {'cast': ['wx', 'lm'], 'parts': [
    {'t': 'Phần 1 · Ôn Bài 7–8: nghe từ, chọn nghĩa', 'k': 'Từ vựng Bài 7–8', 'go': 'Cẩm Nang Bài 7, Bài 8', 'items': [
        lw('手表', ['điện thoại', 'đồng hồ đeo tay', 'món quà', 'cặp sách'], 1, '手表: đồng hồ đeo tay.', au=W8('shoubiao')),
        lw('记得', ['quên', 'cảm thấy', 'quen biết', 'nhớ'], 3, '记得: nhớ.', au=W8('jide')),
        lw('虽然', ['mặc dù', 'nhưng', 'vì vậy', 'bởi vì'], 0, '虽然: mặc dù.', au=W8('suiran')),
        lw('游泳', ['chạy bộ', 'đá bóng', 'bơi', 'đi bộ'], 2, '游泳: bơi.', au=W7('youyong')),
        lw('爱好', ['thể thao', 'sở thích', 'bắt đầu', 'thích ăn'], 1, '爱好: sở thích.', au=W7('aihao'))]},
    {'t': 'Phần 2 · Ôn Bài 6–8: ngữ pháp', 'k': '比, 得, 虽然……但是……', 'go': 'Cẩm Nang Bài 6–8', 'items': [
        mcq(None, ['更', '很', '真'], 0, 'Bài 8: sau 比 chỉ dùng 更 / 还.', zh='今天比昨天＿＿冷。'),
        mcq(None, ['的', '地', '得'], 2, 'Bài 7: V + 得 + tính từ.', zh='他足球踢＿＿很好。'),
        mcq(None, ['所以', '但是', '因为'], 1, 'Bài 8: 虽然……，但是…….', zh='虽然很累，＿＿我很快乐。'),
        mcq(None, ['得', '的', '地'], 2, 'Bài 6: tính từ + 地 + động từ.', zh='他们高高兴兴＿＿回家了。')]},
    {'t': 'Phần 3 · Ôn Bài 9: ngữ pháp', 'k': '没有, 离, thời lượng', 'go': 'Cẩm Nang Bài 9', 'items': [
        mcq(None, ['从', '离', '往'], 1, 'A 离 B + 远 / 近.', zh='学校＿＿我家不远。'),
        mcq(None, ['那么', '很', '非常'], 0, 'Câu 没有 không dùng 很, 非常.', zh='我的汉语没有他＿＿好。'),
        mcq('Câu nào đúng?', ['我跑步了一个小时。', '我一个小时跑步了。', '我跑步跑了一个小时。'], 2, '跑步 là động từ li hợp → 跑步跑了…….'),
        mcq('Câu nào đúng?', ['我等了一个小时他。', '我等了他一个小时。', '我一个小时等了他。'], 1, 'Tân ngữ là người đứng trước thời lượng.')]},
    {'t': 'Phần 4 · Nối bài cũ với bài mới', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường Bài 7–9', 'items': [
        dict(type='match', pairs=[['你怎么不打车去？', '因为那儿离这儿很近。'], ['这块手表比那块贵吗？', '不，它没有那块贵。'], ['你的爱好是什么？', '我喜欢运动，每天跑一个小时步。'], ['你怎么没去看电影？', '虽然想去，但是没有时间。']],
             ex='不打车 → 离这儿很近; 比那块贵吗 → 没有那块贵; 爱好 → 运动; 没去 → 虽然……但是…….')]},
    {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['就', '走路回家', '一下班', '他'], '他一下班就走路回家', '他一下班就走路回家。', '一……就…… (Bài 7).', alt=['一下班他就走路回家']),
        order(['现在', '还有三天', '离', '我的生日'], '现在离我的生日还有三天', '现在离我的生日还有三天。', '离 + thời điểm + 还有 + thời lượng (Bài 9).'),
        order(['更', '左边的', '比右边的', '好看'], '左边的比右边的更好看', '左边的比右边的更好看。', 'A 比 B 更 + tính từ (Bài 8).'),
        order(['汉语', '我们', '学了', '两年'], '我们学了两年汉语', '我们学了两年汉语。', 'V + 了 + thời lượng + O (Bài 9).')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 2) =====================
khoa_cu = {'cast': ['wx', 'lm'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('门口', IMG('ws-menkou.webp'), True, '门口: cửa ra vào.'),
        ltf('近', IMG('h-yuan.webp'), False, 'Câu nghe là 近 (gần); người trong ảnh ở rất xa.'),
        ltf('咖啡', IMG('vh-tra.webp'), False, 'Câu nghe là 咖啡; ảnh là 奶茶.'),
        ltf('走路', IMG('ws-zoulu.webp'), True, '走路: đi bộ.')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('wx', '你在咖啡店等我一会儿吧。', [IMG('h-zhou.webp'), IMG('nhom-k2.webp'), IMG('mt-1.webp')], 1, '咖啡店: quán cà phê.'),
        lpic('lm', '儿子的个子都这么高了！', [IMG('ws-gezi.webp'), IMG('h-nanhair.webp'), IMG('mt-3.webp')], 0, '个子这么高: cao thế này.'),
        lpic('wx', '超市离我家很近。', [IMG('nhom-k4.webp'), IMG('h-huai.webp'), IMG('mt-2.webp')], 2, '超市: siêu thị.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['我是走路去的。', '走半个多小时。', '两点半去。'], 1, '多长时间 → 半个多小时。', tts=[L('lm', '走路去要多长时间？')], al='Nghe câu hỏi'),
        mcq(None, ['不远，就在旁边。', '我没去过。', '我坐公交车。'], 0, '远不远 → 不远。', tts=[L('wx', '电影院离这儿远不远？')], al='Nghe câu hỏi'),
        mcq(None, ['他是男孩儿。', '他今年八岁。', '没有，他没有姐姐高。'], 2, '有……高吗 → 没有。', tts=[L('lm', '弟弟有姐姐高吗？')], al='Nghe câu hỏi'),
        mcq(None, ['我的手机坏了。', '手机在桌子上。', '这个手机不贵。'], 0, '为什么没打电话 → 手机坏了。', tts=[L('wx', '你怎么没给我打电话？')], al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['奶茶', '牛奶', '咖啡'], 2, '咖啡: cà phê.', pic=IMG('ws-kafei.webp')),
        mcq('Chọn từ đúng với ảnh:', ['坏了', '高了', '近了'], 0, '坏了: hỏng rồi.', pic=IMG('h-huai.webp')),
        mcq('Chọn từ đúng với ảnh:', ['跑步', '走路', '游泳'], 1, '走路: đi bộ.', pic=IMG('h-zoulu.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['离', '从', '跟'], 0, '现在离…还有…: còn bao lâu nữa.', zh='现在＿＿上课还有十分钟。'),
        mcq(None, ['旁边', '这样', '个子'], 1, '这样 + V: làm như thế này.', zh='你看，这个字＿＿写，对吗？'),
        mcq(None, ['个月', '天', '周'], 2, '上周: tuần trước.', zh='上＿＿他很忙，一天都没休息。'),
        mcq(None, ['比', '没有', '还是'], 1, '没有……那么……: không … bằng.', zh='那个电影＿＿这个那么有意思。')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['我们打车回去吧。', '这么近，还是走路吧。'], ['你旁边的那个男孩儿是谁？', '是我弟弟。'], ['你怎么不喝咖啡？', '喝了咖啡，晚上就别想睡觉了。'], ['你学汉语学了多长时间？', '学了一年多了。']],
             ex='打车 → 还是走路吧; 男孩儿 → 弟弟; 不喝咖啡 → 别想睡觉; 多长时间 → 一年多.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['那么贵', '这条裤子', '没有那条'], '这条裤子没有那条那么贵', '这条裤子没有那条那么贵。', 'A + 没有 + B + 那么 + tính từ.'),
        order(['一个小时', '李文', '等了她'], '李文等了她一个小时', '李文等了她一个小时。', 'V + 了 + người + thời lượng.'),
        tr('Trường học cách nhà tôi không xa.', '学校离我家不远。', [['离'], ['不远', '近']], 'A 离 B 不远.'),
        tr('Mỗi ngày tôi đi bộ đến công ty.', '我每天走路去公司。', [['每天'], ['走路'], ['公司']], '走路去 + nơi chốn.'),
        dict(type='rq', zh='你每天看手机看多长时间？', model='我每天看两个小时手机。', keys=[['小时', '分钟']], ex='Trả lời theo ý em: 我每天看……个小时。')]},
]}

data = {'lesson': '9', 'noPy': True, 'cast': cast,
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
        b = kiem(o, 9, None)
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
json.dump(data, open(B + 'skills-9.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
