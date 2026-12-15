"""HSK 2 · Bài 2 (还是打车去北大吧): soạn các gian luyện kỹ năng + Ôn Cố + Khoa Cử → content/hsk-2/skills-2.json.
Khung chép tools/soan_ky_nang_hsk2_bai6.py. HSK 2 KHÔNG phiên âm ở bài luyện tập (`noPy: true`, bỏ mọi trường phiên âm).
Chỉ dùng từ HSK 1 + HSK 2 Bài 1–2 (kiểm bằng tools/tu_hsk2.py, script tự chặn từ bài sau).
Ôn Cố: ôn Bài 1 (âm sách media/1/w-*.mp3) + nối với Bài 2.
Chạy: python3 tools/soan_ky_nang_hsk2_bai1.py && python3 tools/skills_audio.py content/hsk-2/skills-2.json && python3 tools/hz_data.py /tmp/hw/package
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
M = 'media/2/'
IMG = lambda f, fit=False, alt='': dict(img=M + f, fit=1, alt=alt) if fit else dict(img=M + f, alt=alt)
K = lambda f: M + f + '.mp3'

cast = {
    'bjy': {'img': 'content/hsk-2/' + M + 'av-baijiayue.webp', 'zh': '白家月', 'p': 'Bái Jiāyuè', 'vi': 'Bạch Gia Nguyệt', 'v': 'F2'},
    'an': {'img': 'content/hsk-2/' + M + 'av-anni.webp', 'zh': '安妮', 'p': 'Ānnī', 'vi': 'An Ni', 'v': 'F2'},
    'fwy': {'img': 'content/hsk-2/' + M + 'av-fuwuyuan.webp', 'zh': '服务员', 'p': 'fúwùyuán', 'vi': 'Nhân viên', 'v': 'F'},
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
van_thanh = {'cast': ['bjy', 'an', 'fwy', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, chọn nghĩa', 'note': 'Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.', 'items': [
        lw('公交车', ['xe buýt', 'taxi', 'tàu hỏa', 'xe đạp'], 0, '公交车: xe buýt.'),
        lw('远', ['gần', 'xa', 'to', 'nhỏ'], 1, '远: xa.'),
        lw('还是', ['nhưng', 'đừng', 'tốt hơn là, thôi thì', 'đã'], 2, '还是: tốt hơn là, thôi thì.'),
        lw('网上', ['nước ngoài', 'phòng học', 'trạm xe', 'trên mạng'], 3, '网上: trên mạng.'),
        lw('外国', ['nước ngoài', 'trong nước', 'trên mạng', 'trường học'], 0, '外国: nước ngoài.'),
        lw('别', ['vé', 'đừng', 'nhưng', 'qua đây'], 1, '别: đừng.')]},
    {'t': 'Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', 'items': [
        ltf('打车', IMG('h-dache.webp'), True, '打车: bắt taxi.'),
        ltf('教室', IMG('h-piao.webp'), False, 'Câu nghe là 教室 (phòng học); ảnh là 票 (vé).'),
        ltf('车站', IMG('h-chezhan.webp'), True, '车站: trạm xe.'),
        ltf('公交车', IMG('h-jiaoshi.webp'), False, 'Câu nghe là 公交车 (xe buýt); ảnh là 教室 (phòng học).'),
        ltf('票', IMG('h-piao.webp'), True, '票: vé.')]},
    {'t': 'Phần 3 · Nghe câu, chọn ảnh', 'items': [
        lpic('bjy', '我们还是打车去吧。', [IMG('h-jiaoshi.webp'), IMG('h-dache.webp'), IMG('h-piao.webp')], 1, '打车: bắt taxi.'),
        lpic('an', '老师在教室里。', [IMG('h-jiaoshi.webp'), IMG('h-gongjiaoche.webp'), IMG('h-yuan.webp')], 0, '教室: phòng học.'),
        lpic('an', '你买电影票了吗？', [IMG('h-chezhan.webp'), IMG('h-wangshang.webp'), IMG('h-piao.webp')], 2, '电影票: vé xem phim.')]},
    {'t': 'Phần 4 · Nghe hội thoại, chọn câu đúng', 'items': [
        ldq([L('bjy', '请问，这儿有到北京大学的公交车吗？'), L('fwy', '有，但车站有点儿远。')],
            ['车站有点儿远。', '车站不远。', '没有公交车。'], 0, '但车站有点儿远: nhưng trạm hơi xa.'),
        ldq([L('an', '北京大学有多少学生？'), L('bjy', '有四万多名学生，外国学生有三千多名。')],
            ['北京大学有三千多名学生。', '北京大学有四万多名学生。', '北京大学有四万多名外国学生。'], 1, '四万多名学生: hơn 40.000 sinh viên.'),
        ldq([L('lw', '我们去看电影吧。'), L('an', '电影票有点儿贵，我们还是别看了。')],
            ['安妮想看电影。', '电影票很便宜。', '安妮不想看电影了。'], 2, '还是别看了: thôi đừng xem nữa.'),
        ldq([L('bjy', '你是怎么知道的？'), L('an', '是网上说的。')],
            ['安妮是在网上看的。', '安妮是听老师说的。', '安妮不知道。'], 0, '是网上说的: trên mạng nói.')]},
    {'t': 'Phần 5 · Nghe hội thoại, điền từ', 'note': 'Nghe cả đoạn, chạm chỗ trống rồi chọn từ.', 'items': [
        dict(type='lfill', bank=['远', '还是', '名', '间', '过来'],
             tts=[dict(s='lw', t='你们学校远吗？', gap='远'),
                  dict(s='an', t='有点儿远，你还是打车来吧。', gap='还是'),
                  dict(s='lw', t='你们学校有多少学生？', gap=None),
                  dict(s='an', t='有一万多名学生，还有二十多间教室。', gap='名'),
                  dict(s='lw', t='那我明天过来看看。', gap='过来')],
             ex={'远': '远: xa', '还是': '还是……吧: thôi thì… đi', '名': 'lượng từ chỉ người', '间': 'lượng từ của phòng', '过来': 'qua đây'})]},
]}

# ===================== 论道 · LUẬN ĐẠO (nói) =====================
luan_dao = {'cast': ['bjy', 'an', 'fwy', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nói theo bài khóa', 'note': 'Nghe giọng mẫu rồi bấm 🎤 nói theo.', 'items': [
        say('有，但车站有点儿远。', 'Có, nhưng trạm xe hơi xa.', K('k1-2')),
        say('这儿好打车吗？', 'Ở đây có dễ bắt taxi không?', K('k1-3')),
        say('学校里人真多啊！', 'Trong trường đông người thật!', K('k2-1')),
        say('你是怎么知道的？', 'Sao cậu biết?', K('k2-3')),
        say('我也想来这儿学习。', 'Mình cũng muốn đến đây học.', K('k2-5')),
        say('他们卖的电影票也很便宜。', 'Vé xem phim họ bán cũng rẻ lắm.', K('k3-3')),
        say('那你想不想去看个电影？', 'Vậy cậu có muốn đi xem phim không?', K('k3-5'))]},
    {'t': 'Phần 2 · Trò chuyện cùng YAOYAO', 'note': 'YAOYAO hỏi, em trả lời bằng câu của mình.', 'items': [
        chat('你们学校有多少学生？', '我们学校有两万多名学生。', ['我们学校有', '学校有', '有'], ['我们学校有两万多名学生'], 'Dùng số + 多 + 名学生.'),
        chat('你家远不远？', '我家有点儿远。/ 我家不远。', ['有点儿远', '不远', '很远', '我家'], ['我家有点儿远', '我家不远'], '远 / 不远 / 有点儿远.'),
        chat('你怎么去学校？', '我坐公交车去学校。', ['我坐', '坐', '打车', '我'], ['我坐公交车去学校', '我打车去学校'], '坐公交车 / 打车 + 去.'),
        chat('今天下雨，我们还去吗？', '我们还是明天去吧。', ['还是', '别去', '我们'], ['我们还是明天去吧', '还是别去了'], 'Dùng 还是……吧 / 还是别……了.'),
        chat('你喜欢在网上买东西吗？', '我很喜欢在网上买东西。', ['喜欢', '不喜欢', '网上'], ['我很喜欢在网上买东西', '我不喜欢在网上买东西'], '在网上 + 买东西.')]},
    {'t': 'Phần 3 · Nhìn ảnh, nói một câu', 'items': [
        dict(type='picsay', pic=IMG('mt-2.webp'), model='这件衣服两百多块钱。', keys=[['多'], ['钱', '块']], tts=[L('yy', '这件衣服两百多块钱。')]),
        dict(type='picsay', pic=IMG('mt-3.webp'), model='他在学习，我们还是别去找他玩了。', keys=[['还是'], ['别']], tts=[L('yy', '他在学习，我们还是别去找他玩了。')])]},
]}

# ===================== 藏书 · TÀNG THƯ (đọc) =====================
PSG = [('我的学校在河内，有点儿远。', 'Trường tôi ở Hà Nội, hơi xa.'),
       ('学校有到我家的公交车，但车站有点儿远，', 'Trường có xe buýt đến nhà tôi, nhưng trạm xe hơi xa,'),
       ('我还是打车去学校。', 'tôi bắt taxi đến trường thì hơn.'),
       ('我们学校有一万多名学生，还有五百多名外国学生。', 'Trường tôi có hơn 10.000 sinh viên, còn có hơn 500 sinh viên nước ngoài.'),
       ('学校里有三十多间教室，还有一家电影院。', 'Trong trường có hơn 30 phòng học, còn có một rạp chiếu phim.'),
       ('学校卖的电影票很便宜，有的还不到十块钱。', 'Vé xem phim trường bán rất rẻ, có vé chưa tới 10 tệ.')]
tang_thu = {'cast': ['an'], 'parts': [
    {'t': 'Phần 1 · Nhận mặt chữ', 'note': 'Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.', 'items': [
        mcq('Chữ Hán của: chēzhàn', ['车站', '打车', '教室', '公交车'], 0, 'chēzhàn = 车站.'),
        mcq('Chữ Hán của: wàiguó', ['网上', '外国', '万', '过来'], 1, 'wàiguó = 外国.'),
        mcq('Chữ Hán của: piào', ['别', '间', '票', '名'], 2, 'piào = 票.'),
        mcq('Chữ Hán của: háishi', ['远', '但', '别', '还是'], 3, 'háishi = 还是.'),
        mcq('Phiên âm của 网上', ['wǎngshang', 'wǎngshàng', 'wàngshang', 'wángshang'], 0, '上 trong 网上 đọc thanh nhẹ: wǎngshang.', zh='网上', vi=True),
        mcq('Phiên âm của 间', ['jiàn', 'jiān', 'jiǎn', 'qiān'], 1, '间 (lượng từ) đọc jiān.', zh='间', vi=True),
        mcq('Phiên âm của 一万', ['yīwàn', 'yìwàn', 'yíwàn', 'yǐwàn'], 2, '一 đứng trước thanh 4 đọc yí: yíwàn.', zh='一万', vi=True)]},
    {'t': 'Phần 2 · Đọc đoạn văn', 'note': 'Nghe mẫu rồi tự đọc từng câu; bật nghĩa khi cần.', 'items': [
        dict(type='passage', title='我的学校', lines=[dict(s='an', t=t, vi=v) for t, v in PSG])]},
    {'t': 'Phần 3 · Đọc đoạn văn, chọn Đúng / Sai', 'items': [
        dict(type='rtf', zh='她的学校不远。', ans=False, ex='我的学校在河内，有点儿远。'),
        dict(type='rtf', zh='她打车去学校。', ans=True, ex='我还是打车去学校。'),
        dict(type='rtf', zh='学校有一万多名外国学生。', ans=False, ex='Hơn 10.000 là tổng số sinh viên; sinh viên nước ngoài hơn 500.'),
        dict(type='rtf', zh='学校里有电影院。', ans=True, ex='学校里有三十多间教室，还有一家电影院。')]},
    {'t': 'Phần 4 · Đọc đoạn văn, trả lời câu hỏi (gõ chữ Hán)', 'items': [
        dict(type='rq', zh='她怎么去学校？', model='她打车去学校。', keys=[['打车']], ex='我还是打车去学校。'),
        dict(type='rq', zh='学校里有多少间教室？', model='有三十多间教室。', keys=[['三十多']], ex='学校里有三十多间教室。'),
        dict(type='rq', zh='学校的电影票贵不贵？', model='不贵，很便宜。', keys=[['便宜', '不贵']], ex='学校卖的电影票很便宜。')]},
    {'t': 'Phần 5 · Nối câu hỏi với câu trả lời', 'items': [
        dict(type='match', pairs=[['这儿好打车吗？', '好打车。'], ['你们学校有多少学生？', '一万多名。'], ['你是怎么知道的？', '是网上说的。'], ['你想不想去看电影？', '还是别看了。']],
             ex='好打车吗 → 好打车; 多少学生 → 一万多名; 怎么知道 → 网上说的; 想不想 → 还是别……了.')]},
]}

# ===================== 翰墨 · HÀN MẶC (viết) =====================
han_mac = {'parts': [
    {'t': 'Phần 1 · Viết chữ theo nét', 'note': 'Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.', 'items': [
        dict(type='stroke', ch='远', vi='xa'), dict(type='stroke', ch='站', vi='trạm (车站)'), dict(type='stroke', ch='万', vi='vạn'),
        dict(type='stroke', ch='间', vi='gian, phòng'), dict(type='stroke', ch='票', vi='vé'), dict(type='stroke', ch='别', vi='đừng')]},
    {'t': 'Phần 2 · Sắp xếp thành câu', 'items': [
        order(['还是', '我们', '打车去', '吧'], '我们还是打车去吧', '我们还是打车去吧。', '还是 + cách tốt hơn + 吧.'),
        order(['有', '四万多', '学校', '名学生'], '学校有四万多名学生', '学校有四万多名学生。', 'Số + 多 + lượng từ.'),
        order(['卖的', '电影票', '他们', '很便宜'], '他们卖的电影票很便宜', '他们卖的电影票很便宜。', 'Định ngữ (S+V+的) đứng trước danh từ.'),
        order(['别', '还是', '去了'], '还是别去了', '还是别去了。', 'Phủ định: 还是别……了.'),
        order(['有点儿', '车站', '远'], '车站有点儿远', '车站有点儿远。', '有点儿 + tính từ.')]},
    {'t': 'Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [
        tr('Trạm xe hơi xa.', '车站有点儿远。', [['车站'], ['远']], '有点儿 + 远.'),
        tr('Mình bắt taxi đi thôi.', '我们还是打车去吧。', [['还是'], ['打车']], '还是……吧.'),
        tr('Trường có hơn 3.000 sinh viên nước ngoài.', '学校有三千多名外国学生。', [['三千多'], ['外国']], 'Số tròn + 多 + 名.'),
        tr('Món mẹ nấu rất ngon.', '妈妈做的菜很好吃。', [['妈妈做的'], ['好吃']], 'Định ngữ: 妈妈做的 + 菜.')]},
    {'t': 'Phần 4 · Nhìn tranh, viết câu', 'items': [
        tr('Nhìn tranh, viết một câu có “还是……吧”.', '你还是在家吃早饭吧。', [['还是'], ['吧']], '还是……吧: khuyên chọn cách tốt hơn.', pic=IMG('mt-1.webp'))]},
]}

# ===================== 温故 · ÔN CỐ (Bài 1 + Bài 2) =====================
A1 = lambda f: f'media/1/{f}.mp3'
on_co = {'cast': ['bjy', 'an', 'fwy', 'lw'], 'parts': [
    {'t': 'Phần 1 · Ôn Bài 1: nghe từ, chọn nghĩa', 'k': 'Từ vựng Bài 1', 'go': 'Cẩm Nang Bài 1', 'items': [
        lw('接', ['đón', 'cho', 'gửi', 'gọi'], 0, '接: đón.', au=A1('w-jie')),
        lw('旅游', ['học', 'du lịch', 'làm việc', 'giúp đỡ'], 1, '旅游: du lịch.', au=A1('w-lvyou')),
        lw('已经', ['có lúc', 'chính là', 'đã', 'lần'], 2, '已经: đã.', au=A1('w-yijing')),
        lw('介绍', ['hiểu', 'đón', 'du lịch', 'giới thiệu'], 3, '介绍: giới thiệu.', au=A1('w-jieshao')),
        lw('懂', ['hiểu', 'ý nghĩa', 'nhờ', 'cho'], 0, '懂: hiểu.', au=A1('w-dong')),
        lw('帮忙', ['ngại quá', 'giúp đỡ', 'gọi điện', 'đón'], 1, '帮忙: giúp đỡ.', au=A1('w-bangmang'))]},
    {'t': 'Phần 2 · Ôn Bài 1: ngữ pháp', 'k': '吧, 是……的, 请/让/叫', 'go': 'Cẩm Nang Bài 1', 'items': [
        mcq('Người hỏi đã đoán trước, chọn từ đúng:', ['吧', '吗'], 0, 'Câu hỏi phỏng đoán dùng 吧.', zh='你就是李文＿＿？'),
        mcq(None, ['是', '在', '有'], 0, 'Câu 是……的 nhấn mạnh cách thức.', zh='我＿＿坐公交车来的。'),
        mcq(None, ['让', '给', '次'], 0, 'S + 让 + O + V.', zh='妈妈＿＿我去买东西。'),
        mcq(None, ['次', '个', '名'], 0, '第一次: lần đầu.', zh='这是我第一＿＿来北京。')]},
    {'t': 'Phần 3 · Ôn Bài 2: ngữ pháp', 'k': '还是……吧, 多, định ngữ', 'go': 'Cẩm Nang Bài 2', 'items': [
        mcq(None, ['还是', '但', '别'], 0, '还是……吧: thôi thì… đi.', zh='车站太远了，我们＿＿打车去吧。'),
        mcq('“Hơn 20 học sinh” viết thế nào?', ['二十多个学生', '二十个多学生'], 0, 'Số tròn chục + 多 + lượng từ.'),
        mcq('“Hơn 5 tệ” viết thế nào?', ['五多块钱', '五块多钱'], 1, 'Số 1–9: số + lượng từ + 多.'),
        mcq(None, ['的', '了', '吧'], 0, 'Định ngữ + 的 + danh từ.', zh='他们卖＿＿电影票很便宜。')]},
    {'t': 'Phần 4 · Nối Bài 1 với Bài 2', 'k': 'Hỏi – đáp', 'go': 'Giảng Đường Bài 1, Bài 2', 'items': [
        dict(type='match', pairs=[['你们是来旅游的吗？', '是的，我们想去北京大学。'], ['这儿好打车吗？', '好打车。'], ['谁来接你们？', '王老师的姐姐。'], ['你们学校有多少学生？', '有两万多名。']],
             ex='来旅游 → 去北京大学; 好打车吗 → 好打车; 谁来接 → người; 多少 → 两万多.')]},
    {'t': 'Phần 5 · Sắp xếp thành câu', 'k': 'Trật tự câu', 'go': 'Hàn Mặc Hiên', 'items': [
        order(['是', '的', '我们', '打车来'], '我们是打车来的', '我们是打车来的。', '是 + cách thức + V + 的.'),
        order(['让', '老师', '我们', '去教室'], '老师让我们去教室', '老师让我们去教室。', 'S + 让 + O + V.'),
        order(['还是', '你', '明天来', '吧'], '你还是明天来吧', '你还是明天来吧。', '还是……吧.')]},
]}

# ===================== 科举 · KHOA CỬ (dạng đề HSK 3.0 cấp 2) =====================
khoa_cu = {'cast': ['bjy', 'an', 'fwy', 'lw'], 'parts': [
    {'t': 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'hsk': 'HSK · Nghe phần 1', 'k': 'Nghe: từ và hình', 'go': 'Vấn Thanh Đường', 'items': [
        ltf('公交车', IMG('h-gongjiaoche.webp'), True, '公交车: xe buýt.'),
        ltf('票', IMG('h-dache.webp'), False, 'Câu nghe là 票 (vé); ảnh là 打车 (bắt taxi).'),
        ltf('教室', IMG('h-jiaoshi.webp'), True, '教室: phòng học.'),
        ltf('远', IMG('h-chezhan.webp'), False, 'Câu nghe là 远 (xa); ảnh là 车站 (trạm xe).')]},
    {'t': 'Phần 2 · Nghe câu, chọn ảnh', 'hsk': 'HSK · Nghe phần 2', 'k': 'Nghe: câu và hình', 'go': 'Vấn Thanh Đường', 'items': [
        lpic('an', '这件衣服两百多块钱。', [IMG('mt-2.webp'), IMG('mt-4.webp'), IMG('h-piao.webp')], 0, '衣服两百多块钱.'),
        lpic('lw', '新来的这个老师二十多岁。', [IMG('mt-3.webp'), IMG('mt-4.webp'), IMG('h-gongjiaoche.webp')], 1, '老师二十多岁: thầy/cô hơn 20 tuổi.'),
        lpic('bjy', '他在学习，我们还是别去找他了。', [IMG('mt-1.webp'), IMG('h-dache.webp'), IMG('mt-3.webp')], 2, '他在学习: cậu ấy đang học.')]},
    {'t': 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'hsk': 'HSK · Nghe phần 3', 'k': 'Nghe: hỏi – đáp', 'go': 'Giảng Đường: bài khóa', 'items': [
        mcq(None, ['有，但车站有点儿远。', '我是打车来的。', '四万多名。'], 0, '有……公交车吗？→ 有，但……', tts=[L('bjy', '请问，这儿有到北京大学的公交车吗？')], al='Nghe câu hỏi'),
        mcq(None, ['好打车。', '有四万多名学生。', '是网上说的。'], 1, '多少学生？→ 四万多名学生。', tts=[L('an', '北京大学有多少学生？')], al='Nghe câu hỏi'),
        mcq(None, ['好，没问题。', '电影院不小。', '是网上说的。'], 2, '怎么知道的？→ 是网上说的。', tts=[L('bjy', '你是怎么知道的？')], al='Nghe câu hỏi'),
        mcq(None, ['还是别看了。', '有一间教室。', '车站不远。'], 0, '想不想去看电影？→ 还是别看了。', tts=[L('an', '你想不想去看个电影？')], al='Nghe câu hỏi')]},
    {'t': 'Phần 4 · Nhìn ảnh, chọn từ', 'hsk': 'HSK · Đọc phần 1', 'k': 'Đọc: từ và hình', 'go': 'Giảng Đường: slide từ vựng', 'items': [
        mcq('Chọn từ đúng với ảnh:', ['打车', '车站', '票'], 0, '打车: bắt taxi.', pic=IMG('h-dache.webp')),
        mcq('Chọn từ đúng với ảnh:', ['教室', '票', '外国'], 1, '票: vé.', pic=IMG('h-piao.webp')),
        mcq('Chọn từ đúng với ảnh:', ['公交车', '网上', '教室'], 2, '教室: phòng học.', pic=IMG('h-jiaoshi.webp'))]},
    {'t': 'Phần 5 · Chọn từ điền vào chỗ trống', 'hsk': 'HSK · Đọc phần 2', 'k': 'Đọc: dùng từ đúng', 'go': 'Cẩm Nang', 'items': [
        mcq(None, ['但', '还是', '别'], 0, '有，但……: có, nhưng…', zh='有，＿＿车站有点儿远。'),
        mcq(None, ['间', '名', '万'], 1, '名: lượng từ chỉ người.', zh='北京大学有四万多＿＿学生。'),
        mcq(None, ['名', '万', '间'], 2, '一间教室: một phòng học.', zh='那边就有一＿＿教室。'),
        mcq(None, ['网上', '外国', '教室'], 0, '在网上买: mua trên mạng.', zh='妈妈喜欢在＿＿买东西。')]},
    {'t': 'Phần 6 · Nối câu với câu đáp', 'hsk': 'HSK · Đọc phần 3', 'k': 'Đọc: hỏi – đáp', 'go': 'Tàng Thư Các', 'items': [
        dict(type='match', pairs=[['学校里人真多啊！', '是啊，有四万多名学生呢！'], ['我们怎么去？', '还是打车去吧。'], ['电影票贵吗？', '不贵，有的还不到二十块钱。'], ['你家远不远？', '不远，十多分钟就到了。']],
             ex='人真多啊 → 四万多名学生; 怎么去 → 打车; 贵吗 → 不贵; 远不远 → 不远.')]},
    {'t': 'Phần 7 · Viết', 'hsk': 'HSK · Viết', 'k': 'Viết câu', 'go': 'Hàn Mặc Hiên', 'note': 'Sắp xếp thẻ thành câu; gõ chữ Hán.', 'items': [
        order(['外国学生', '有', '学校', '三千多名'], '学校有三千多名外国学生', '学校有三千多名外国学生。', 'Số + 多 + 名 + danh từ.'),
        order(['还是', '别', '看电影', '了'], '还是别看电影了', '还是别看电影了。', '还是别……了.'),
        tr('Ở đây có dễ bắt taxi không?', '这儿好打车吗？', [['好打车']], '好 + 打车: dễ bắt taxi.'),
        tr('Vé xem phim họ bán rất rẻ.', '他们卖的电影票很便宜。', [['卖的'], ['电影票'], ['便宜']], 'Định ngữ: 他们卖的 + 电影票.'),
        dict(type='rq', zh='你们学校有多少学生？', model='我们学校有两万多名学生。', keys=[['多']], ex='Trả lời theo ý em, dùng số + 多.')]},
]}

data = {'lesson': '2', 'noPy': True, 'cast': cast,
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
        b = [x for x in kiem(o, 2, None) if not x.startswith(('意思', '飞(', '帮(', '打(', '站(', '题('))]  # 不好意思 / 王一飞 / 帮个忙 là từ bài này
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

json.dump(data, open(B + 'skills-2.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in data['halls'].items()})
