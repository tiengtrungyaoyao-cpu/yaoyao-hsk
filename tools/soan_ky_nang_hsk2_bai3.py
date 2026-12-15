"""HSK 2 · Bài 3 (我想去西安旅游): soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-2/skills-3.json.
Khung chép tools/soan_ky_nang_hsk2_bai6.py. HSK 2 KHÔNG phiên âm ở bài luyện tập (`noPy: true`, bỏ mọi trường phiên âm).
Chỉ dùng từ HSK 1 + HSK 2 Bài 1–3 (kiểm bằng tools/tu_hsk2.py, script tự chặn từ bài sau).
Ôn Cố: ôn Bài 2 (âm sách media/2/w-*.mp3) + nối với Bài 3.
Chạy: python3 tools/soan_ky_nang_hsk2_bai1.py && python3 tools/skills_audio.py content/hsk-2/skills-3.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
M = 'media/3/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'wyx': {'img': 'content/hsk-2/' + M + 'av-wangyixue.webp', 'zh': '王一雪', 'p': 'Wáng Yīxuě', 'vi': 'Vương Nhất Tuyết', 'v': 'F'},
    'liu': {'img': 'content/hsk-2/' + M + 'av-liuming.webp', 'zh': '刘明', 'p': 'Liú Míng', 'vi': 'Lưu Minh', 'v': 'M'},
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
van_thanh = {'cast': ['wyx', 'liu', 'an', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('回来', ['quay về', 'ra ngoài', 'cùng nhau', 'đưa'], 0, '回来: quay về.'),
        lw('累', ['vui', 'mệt', 'bận', 'đói'], 1, '累: mệt.'),
        lw('自己', ['cùng nhau', 'mỗi', 'tự mình', 'tại sao'], 2, '自己: tự mình.'),
        lw('不错', ['rất mệt', 'xong rồi', 'như thế này', 'không tồi, hay'], 3, '不错: không tồi.'),
        lw('洗', ['rửa, giặt', 'cầm, lấy', 'đưa', 'xong'], 0, '洗: rửa, giặt.'),
        lw('为什么', ['thế nào', 'tại sao', 'cái gì', 'ở đâu'], 1, '为什么: tại sao.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('洗', IMG('h-xi.webp'), True, '洗: rửa (rửa tay).'),
        ltf('送', IMG('h-lei.webp'), False, 'Câu nghe là 送 (đưa, tặng); ảnh là 累 (mệt).'),
        ltf('拿', IMG('h-na.webp'), True, '拿: cầm, lấy.'),
        ltf('一起', IMG('h-wan.webp'), False, 'Câu nghe là 一起 (cùng nhau); ảnh là 完 (đọc xong sách).'),
        ltf('累', IMG('h-lei.webp'), True, '累: mệt.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('wyx', '我去洗洗手。', [IMG('h-na.webp'), IMG('h-xi.webp'), IMG('h-song.webp')], 1, '洗手: rửa tay.'),
        lpic('liu', '工作太多了，我很累。', [IMG('h-lei.webp'), IMG('h-bucuo.webp'), IMG('h-yiqi.webp')], 0, '很累: rất mệt.'),
        lpic('an', '我们一起出去玩吧。', [IMG('h-shou.webp'), IMG('h-lei.webp'), IMG('h-yiqi.webp')], 2, '一起出去玩: cùng ra ngoài chơi.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([L('wyx', '今天回来这么晚啊！'), L('liu', '工作太多了，还没做完。')],
            ['刘明今天工作很多。', '刘明今天回来很早。', '刘明今天没上班。'], 0, '工作太多了: nhiều việc quá.'),
        ldq([L('liu', '你想好去哪儿了吗？'), L('wyx', '我还没想好呢。')],
            ['她想好了。', '她还没想好。', '她不想去。'], 1, '还没想好: vẫn chưa nghĩ xong.'),
        ldq([L('lw', '你为什么想去西安？'), L('an', '我看了看网上的介绍，西安很不错。')],
            ['安妮不想去西安。', '李文想去西安。', '安妮觉得西安很不错。'], 2, '西安很不错: Tây An rất hay.'),
        ldq([L('wyx', '苹果在哪儿？'), L('liu', '就在桌子上，你自己拿。')],
            ['苹果在桌子上。', '苹果在手里。', '刘明去拿苹果。'], 0, '就在桌子上: ở ngay trên bàn.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['送', '回去', '每', '累', '完'],
             tts=[dict(s='an', t='你每天几点下班？', gap='每'),
                  dict(s='lw', t='六点。但今天的工作没做完。', gap='完'),
                  dict(s='an', t='你今天很累吧？', gap='累'),
                  dict(s='lw', t='是啊，我想早点儿回去休息。', gap='回去'),
                  dict(s='an', t='那我开车送你吧。', gap='送')],
             ex={'每': '每天: mỗi ngày', '完': 'V + 完: xong', '累': 'mệt', '回去': 'quay về', '送': 'đưa (ai đi đâu)'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['wyx', 'liu', 'an', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('今天回来这么晚啊！', 'Hôm nay anh về muộn thế!', K('k1-1')),
        say('我想休息一下，喝杯水。', 'Anh muốn nghỉ một lát, uống cốc nước.', K('k1-4')),
        say('你想去哪儿？', 'Em muốn đi đâu?', K('k2-3')),
        say('我还没想好呢。', 'Em vẫn chưa nghĩ ra.', K('k2-4')),
        say('就在桌子上，你自己拿。', 'Ở trên bàn đấy, em tự lấy nhé.', K('k3-3')),
        say('为什么想去西安？', 'Sao em muốn đi Tây An?', K('k3-5')),
        say('我看了看网上的介绍，这个时候去西安很不错！', 'Em xem qua giới thiệu trên mạng, thời điểm này đi Tây An rất tuyệt!', K('k3-6'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [
        chat('你吃完饭了吗？', '我吃完饭了。/ 我还没吃完。', ['吃完', '没吃完', '还没'], ['我吃完饭了', '我还没吃完'], 'Dùng bổ ngữ kết quả 吃完.'),
        chat('你每天几点起床？', '我每天早上七点起床。', ['每天', '点起床', '我'], ['我每天早上七点起床'], '每天 + thời gian + 起床.'),
        chat('你想去哪儿旅游？为什么？', '我想去西安，网上说西安很不错。', ['我想去', '想去'], ['我想去西安', '我想去北京'], 'Trả lời: 我想去…….'),
        chat('今天你累不累？', '我有点儿累，想休息休息。', ['累', '不累', '休息'], ['我有点儿累', '我不累'], 'Có thể dùng 休息休息.'),
        chat('星期六你想和谁一起出去玩？', '我想和朋友一起出去玩。', ['和', '一起'], ['我想和朋友一起出去玩'], '和 + người + 一起 + V.')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('mt-3.webp'), model='这本书她还没看完。', keys=[['看完'], ['书']], tts=[L('yy', '这本书她还没看完。')]),
        dict(type='picsay', pic=IMG('mt-2.webp'), model='他很累，想休息休息。', keys=[['累', '休息']], tts=[L('yy', '他很累，想休息休息。')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('我爸爸每天都很忙。', 'Bố tôi ngày nào cũng rất bận.'),
       ('早上，他开车送我去学校，然后去上班。', 'Buổi sáng, bố lái xe đưa tôi đến trường, rồi đi làm.'),
       ('晚上，他很晚才回来，有时工作还没做完。', 'Buổi tối, bố rất muộn mới về, có khi công việc vẫn chưa làm xong.'),
       ('我觉得爸爸太累了。', 'Tôi thấy bố mệt quá.'),
       ('昨天，我和妈妈想了想，', 'Hôm qua, tôi và mẹ suy nghĩ một chút,'),
       ('我们想和爸爸一起出去旅游，让他好好休息休息。', 'chúng tôi muốn cùng bố đi du lịch, để bố nghỉ ngơi cho tốt.')]
tang_thu = {'cast': ['an'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: huílai', ['回来', '回去', '出去', '一起'], 0, 'huílai = 回来.'),
        mcq('Chữ Hán của: zìjǐ', ['这么', '自己', '每', '不错'], 1, 'zìjǐ = 自己.'),
        mcq('Chữ Hán của: lèi', ['送', '拿', '累', '洗'], 2, 'lèi = 累.'),
        mcq('Chữ Hán của: búcuò', ['为什么', '一起', '回去', '不错'], 3, 'búcuò = 不错.'),
        mcq('Phiên âm của 一起', ['yìqǐ', 'yīqǐ', 'yíqǐ', 'yìqì'], 0, '一 đứng trước thanh 3 đọc yì: yìqǐ.', zh='一起', vi=True),
        mcq('Phiên âm của 拿', ['nà', 'ná', 'nǎ', 'nā'], 1, '拿 đọc ná (thanh 2).', zh='拿', vi=True),
        mcq('Phiên âm của 不错', ['bùcuò', 'bùcuǒ', 'búcuò', 'bucuō'], 2, '不 đứng trước thanh 4 đọc bú: búcuò.', zh='不错', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [
        dict(type='passage', title='我的爸爸', lines=[dict(s='an', t=t, vi=v) for t, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='爸爸每天开车送她去学校。', ans=True, ex='早上，他开车送我去学校。'),
        dict(type='rtf', zh='爸爸每天很早就回来了。', ans=False, ex='晚上，他很晚才回来。'),
        dict(type='rtf', zh='她觉得爸爸太累了。', ans=True, ex='我觉得爸爸太累了。'),
        dict(type='rtf', zh='爸爸想一个人去旅游。', ans=False, ex='Là cô ấy và mẹ muốn cùng bố đi du lịch.')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='爸爸早上做什么？', model='他开车送她去学校，然后去上班。', keys=[['送', '上班']], ex='早上，他开车送我去学校，然后去上班。'),
        dict(type='rq', zh='她觉得爸爸怎么样？', model='她觉得爸爸太累了。', keys=[['累']], ex='我觉得爸爸太累了。'),
        dict(type='rq', zh='她们为什么想和爸爸一起去旅游？', model='她们想让爸爸休息休息。', keys=[['休息']], ex='让他好好休息休息。')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['你为什么回来这么晚？', '工作太多了。'], ['你想好去哪儿了吗？', '还没想好呢。'], ['苹果洗好了吗？', '洗好了，你自己拿。'], ['你累不累？', '有点儿累。']],
             ex='为什么 → nguyên nhân; 想好了吗 → 还没想好; 洗好了吗 → 洗好了; 累不累 → 有点儿累.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='完', vi='xong'), dict(type='stroke', ch='洗', vi='rửa'), dict(type='stroke', ch='拿', vi='cầm, lấy'),
        dict(type='stroke', ch='手', vi='tay'), dict(type='stroke', ch='送', vi='đưa, tặng'), dict(type='stroke', ch='累', vi='mệt')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['做好了', '菜', '都'], '菜都做好了', '菜都做好了。', 'Bổ ngữ kết quả: 做好.'),
        order(['再', '想一想', '你', '吧'], '你再想一想吧', '你再想一想吧。', 'Động từ lặp lại A一A.'),
        order(['看了看', '我', '网上的', '介绍'], '我看了看网上的介绍', '我看了看网上的介绍。', 'A了A: việc đã xảy ra.'),
        order(['送', '每天', '妈妈', '我去学校'], '妈妈每天送我去学校', '妈妈每天送我去学校。', '每天 đứng sau chủ ngữ.'),
        order(['没', '我', '吃完饭', '还'], '我还没吃完饭', '我还没吃完饭。', 'Phủ định: 没 + V + bổ ngữ (không có 了).')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Tôi ăn cơm xong rồi.', '我吃完饭了。', [['吃完'], ['了']], 'V + 完 + 了.'),
        tr('Sao bạn muốn đi Tây An?', '你为什么想去西安？', [['为什么'], ['西安']], '为什么 đứng trước động từ.'),
        tr('Tôi hơi mệt, muốn nghỉ ngơi một chút.', '我有点儿累，想休息休息。', [['累'], ['休息']], 'Động từ 2 âm tiết lặp lại ABAB.'),
        tr('Chúng mình cùng ra ngoài chơi đi.', '我们一起出去玩吧。', [['一起'], ['出去']], '一起 + 出去 + 玩.')]},
    {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [
        tr('Nhìn tranh, viết một câu có bổ ngữ kết quả.', '饭菜做好了。', [['做好', '好了']], 'V + 好: làm xong.', pic=IMG('mt-4.webp'))]},
]}

# ===================== 温故 · ÔN CỐ (Bài 2 + Bài 3) =====================
A2 = lambda f: f'media/2/{f}.mp3'
on_co = {'cast': ['wyx', 'liu', 'an', 'lw'], 'parts': [
    {'t': 'Phần 1 · Ôn Bài 2: nghe từ, chọn nghĩa', 'k': 'Từ vựng Bài 2', 'go': 'Cẩm Nang Bài 2', 'items': [
        lw('车站', ['trạm xe', 'xe buýt', 'phòng học', 'vé'], 0, '车站: trạm xe.', au=A2('w-chezhan')),
        lw('远', ['gần', 'xa', 'rẻ', 'đắt'], 1, '远: xa.', au=A2('w-yuan')),
        lw('网上', ['nước ngoài', 'phòng học', 'trên mạng', 'trường học'], 2, '网上: trên mạng.', au=A2('w-wangshang')),
        lw('别', ['vé', 'nhưng', 'qua đây', 'đừng'], 3, '别: đừng.', au=A2('w-bie')),
        lw('打车', ['bắt taxi', 'xe buýt', 'lái xe', 'đi bộ'], 0, '打车: bắt taxi.', au=A2('w-dache')),
        lw('外国', ['trong nước', 'nước ngoài', 'trên mạng', 'thành phố'], 1, '外国: nước ngoài.', au=A2('w-waiguo'))]},
    {'t': 'Phần 2 · Ôn Bài 2: ngữ pháp', 'k': '还是……吧, 多, định ngữ', 'go': 'Cẩm Nang Bài 2', 'items': [
        mcq(None, ['还是', '但', '别'], 0, '还是……吧: thôi thì… đi.', zh='太晚了，你＿＿明天去吧。'),
        mcq('“Hơn 10 quả táo” viết thế nào?', ['十多个苹果', '十个多苹果'], 0, 'Số tròn chục + 多 + lượng từ.'),
        mcq(None, ['的', '了', '吧'], 0, 'Định ngữ + 的 + danh từ.', zh='妈妈做＿＿菜很好吃。'),
        mcq(None, ['名', '间', '万'], 0, '名: lượng từ chỉ người.', zh='我们学校有二十＿＿老师。')]},
    {'t': 'Phần 3 · Ôn Bài 3: ngữ pháp', 'k': 'Bổ ngữ kết quả, động từ lặp lại', 'go': 'Cẩm Nang Bài 3', 'items': [
        mcq('Câu phủ định nào đúng?', ['我没吃完饭了。', '我没吃完饭。'], 1, 'Phủ định bổ ngữ kết quả: 没 + V + bổ ngữ, không có 了.'),
        mcq(None, ['一', '了', '的'], 0, 'A一A: 想一想.', zh='你再想＿＿想吧。'),
        mcq(None, ['看', '一', '完'], 0, 'A了A: 看了看 (việc đã xảy ra).', zh='我看了＿＿网上的介绍。'),
        mcq(None, ['休息休息', '休一休息', '休休息'], 0, 'Động từ 2 âm tiết: ABAB.', zh='你累了，＿＿吧。')]},
    {'t': 'Phần 4 · Nối Bài 2 với Bài 3', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường Bài 2, Bài 3', 'items': [
        dict(type='match', pairs=[['车站远不远？', '有点儿远，我们还是打车去吧。'], ['你为什么想去西安？', '网上说那儿很不错。'], ['你是怎么知道的？', '是网上说的。'], ['你吃完饭了吗？', '吃完了。']],
             ex='远不远 → 还是打车; 为什么 → nguyên nhân; 怎么知道 → 网上; 吃完了吗 → 吃完了.')]},
    {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['还是', '我们', '一起', '去吧'], '我们还是一起去吧', '我们还是一起去吧。', '还是……吧.'),
        order(['做完', '工作', '没', '我'], '我没做完工作', '我没做完工作。', '没 + V + bổ ngữ.'),
        order(['送', '我', '朋友', '的', '这本书是'], '这本书是朋友送我的', '这本书是朋友送我的。', '是……的 nhấn mạnh người làm.')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 2) =====================
khoa_cu = {'cast': ['wyx', 'liu', 'an', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('手', IMG('h-shou.webp'), True, '手: tay.'),
        ltf('洗', IMG('h-song.webp'), False, 'Câu nghe là 洗 (rửa); ảnh là 送 (đưa, giao hàng).'),
        ltf('每', IMG('h-mei.webp'), True, '每: mỗi (mỗi ngày đều đánh dấu).'),
        ltf('拿', IMG('h-bucuo.webp'), False, 'Câu nghe là 拿 (cầm, lấy); ảnh là 不错 (tuyệt).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('wyx', '菜都做好了，你们来吃饭吧。', [IMG('mt-4.webp'), IMG('mt-3.webp'), IMG('h-lei.webp')], 0, '饭菜做好了: cơm nấu xong rồi.'),
        lpic('liu', '你吃苹果吗？我去给你洗洗。', [IMG('mt-2.webp'), IMG('mt-1.webp'), IMG('h-mei.webp')], 1, '洗洗苹果: rửa táo.'),
        lpic('an', '这本书她还没看完。', [IMG('h-shou.webp'), IMG('mt-2.webp'), IMG('mt-3.webp')], 2, '还没看完: vẫn chưa đọc xong.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['工作太多了，没做完。', '我想去西安。', '就在桌子上。'], 0, '为什么回来这么晚？→ 工作太多了。', tts=[L('wyx', '今天为什么回来这么晚？')], al='Nghe câu hỏi'),
        mcq(None, ['好的。', '我还没想好呢。', '我很累。'], 1, '想好去哪儿了吗？→ 还没想好呢。', tts=[L('liu', '你想好去哪儿了吗？')], al='Nghe câu hỏi'),
        mcq(None, ['我吃完了。', '我很喜欢西安。', '就在桌子上。'], 2, '苹果在哪儿？→ 就在桌子上。', tts=[L('wyx', '苹果在哪儿？')], al='Nghe câu hỏi'),
        mcq(None, ['网上说那儿很不错。', '我每天七点起床。', '我去洗洗手。'], 0, '为什么想去？→ nguyên nhân.', tts=[L('liu', '你为什么想去西安？')], al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['累', '洗', '送'], 0, '累: mệt.', pic=IMG('h-lei.webp')),
        mcq('Chọn từ đúng với ảnh:', ['拿', '一起', '手'], 1, '一起: cùng nhau.', pic=IMG('h-yiqi.webp')),
        mcq('Chọn từ đúng với ảnh:', ['回来', '不错', '送'], 2, '送: đưa, giao.', pic=IMG('h-song.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['这么', '为什么', '一起'], 0, '这么晚: muộn thế.', zh='今天回来＿＿晚啊！'),
        mcq(None, ['送', '自己', '每'], 1, '你自己拿: em tự lấy.', zh='就在桌子上，你＿＿拿。'),
        mcq(None, ['回来', '一起', '回去'], 2, '回去上班: quay về làm việc.', zh='医院来电话了，让他＿＿上班。'),
        mcq(None, ['完', '好', '懂'], 0, '没做完: chưa làm xong.', zh='工作太多了，下班的时候没做＿＿。')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['我们找个时间去旅游，怎么样？', '好啊，我也很想一起出去玩。'], ['菜都做好了。', '好，我洗洗手就来。'], ['你累不累？', '有点儿累，想休息休息。'], ['你每天怎么去学校？', '妈妈开车送我去。']],
             ex='去旅游怎么样 → 好啊; 菜做好了 → 洗洗手; 累不累 → 有点儿累; 怎么去 → 送我去.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['一起', '我们', '去旅游吧', '找个时间'], '我们找个时间一起去旅游吧', '我们找个时间一起去旅游吧。', '一起 đứng trước động từ.'),
        order(['了', '我', '休息', '一下'], '我休息了一下', '我休息了一下。', 'AB了一下: việc đã xảy ra.'),
        tr('Cơm nấu xong rồi, ra ăn đi.', '饭做好了，过来吃饭吧。', [['做好'], ['吃饭']], '做好: làm xong.'),
        tr('Ngày nào mẹ tôi cũng rất mệt.', '我妈妈每天都很累。', [['每天'], ['累']], '每天 + 都.'),
        dict(type='rq', zh='你想去哪儿旅游？为什么？', model='我想去西安，网上说那儿很不错。', keys=[['想去']], ex='Trả lời theo ý em.')]},
]}

data = {'lesson': '3', 'noPy': True, 'cast': cast,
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
        b = [x for x in kiem(o, 3, None) if not x.startswith(('意思', '飞(', '帮(', '打(', '站(', '题('))]  # 不好意思 / 王一飞 / 帮个忙 là từ bài này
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

json.dump(data, open(B + 'skills-3.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
