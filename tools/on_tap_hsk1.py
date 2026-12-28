"""Soạn nội dung 8 buổi còn lại của HSK 1 (28/12/2026): x1–x5 (学习小结 · Tổng kết), r1, r2 (Ôn tập), kt (Thi cuối khóa) → content/hsk-1/<mã>.json + skills-<mã>.json.
Câu luyện tập lấy chọn lọc từ skills-1…15 (trộn các bài trong chặng); trắc nghiệm ngữ pháp, BTVN, đề thi soạn mới ở tools/on_tap_hsk1_du_lieu.py.
r1 BTVN = bài kiểm tra giữa kỳ Bài 1–10 của cô (y nguyên đề). r1, r2, kt: Khoa Cử = đề thử HSK cấp 1 đủ 40 câu có giờ (nghe 20, đọc 20). kt: Ôn Cố = ngữ pháp cả khóa + thi nói HSKK theo đề cương của cô.
Chạy: python3 tools/on_tap_hsk1.py && for k in x1 x2 x3 x4 x5 r1 r2 kt; do python3 tools/skills_audio.py content/hsk-1/skills-$k.json; done → kiem_am.py → phat_am.py"""
import copy, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ky_nang_hsk1 as KN
from ky_nang_hsk1 import *
from on_tap_hsk1_du_lieu import G, M, B as DICH, DE
from btvn_hsk2 import mc as bmc, W2, reset
C = B   # content/hsk-1/
LS = {n: json.load(open(C + f'{n}.json')) for n in range(1, 16)}
SK = {n: json.load(open(C + f'skills-{n}.json'))['halls'] for n in range(1, 16)}
CASTS = {n: json.load(open(C + f'skills-{n}.json'))['cast'] for n in range(1, 16)}
TEN = {'x1': ('学习小结一', 'Tổng kết 1 · Bài 1–3', [1, 2, 3]), 'x2': ('学习小结二', 'Tổng kết 2 · Bài 4–6', [4, 5, 6]), 'x3': ('学习小结三', 'Tổng kết 3 · Bài 7–9', [7, 8, 9]),
       'x4': ('学习小结四', 'Tổng kết 4 · Bài 10–12', [10, 11, 12]), 'x5': ('学习小结五', 'Tổng kết 5 · Bài 13–15', [13, 14, 15]),
       'r1': ('复习一', 'Ôn tập 1 · Bài 1–10', list(range(1, 11))), 'r2': ('复习二', 'Ôn tập 2 · Bài 11–15', list(range(11, 16))), 'kt': ('结业考试', 'Thi cuối khóa · HSK 1', list(range(1, 16)))}
QUA = ['cam', 'tao', 'kiwi', 'chuoi', 'dao', 'duahau']


def lay(bai, hall, loai, moi, phan=None, loc=None, dau=0):
    """mỗi bài lấy `moi` câu loại `loai` ở gian `hall`; phan = chỉ số phần; loc = điều kiện"""
    r = []
    for n in bai:
        c = [it for i, p in enumerate(SK[n][hall]['parts']) if phan is None or i in phan for it in p['items'] if it['type'] == loai and (not loc or loc(it))]
        c = c[dau:] + c[:dau]
        r += [dict(copy.deepcopy(it), au=VOC[it['w']]['a']) if loai in ('lw', 'ltf') and it.get('w') in VOC and not it.get('au') else copy.deepcopy(it) for it in c[:moi]]
    return r


def xen(items, k):
    """trộn đều các bài: a1 b1 c1 a2 b2 c2"""
    n = len(items) // k if k and len(items) % k == 0 else 0
    return [items[j * n + i] for i in range(n) for j in range(k)] if n else items


def ngu_phap(bai, moi): return [mcq(None, o, e, zh=z) for n in bai for z, o, e in M[n][:moi]]


def doan(n):
    """đoạn văn + câu hỏi của gian Tàng Thư bài n"""
    P_ = SK[n]['tang-thu']['parts']; i = next(i for i, p in enumerate(P_) if p['items'][0]['type'] == 'passage')
    return [dict(copy.deepcopy(p), t=t) for p, t in zip(P_[i:i + 2], ('Phần 2 · Đọc đoạn văn', 'Phần 3 · Đọc đoạn văn, chọn đáp án'))]


def de_thi(key, title, phut):
    """đề thử HSK cấp 1 (3.0): nghe 4 phần, đọc 4 phần, mỗi phần 5 câu"""
    if key in ('r2', 'kt'):   # đề thi thử của cô (28/12/2026), y nguyên
        from de_thi_hsk1 import khoa_cu; return khoa_cu(key)
    D = DE[key]; N1 = [('h', x) for x in D]
    A = lambda s, t: [L(s, t)]
    nghe1 = [ltf(w, a) for w, a in D['ltf']]
    for it in nghe1: it['au'] = VOC[it['w']]['a']
    nghe2 = [lpic(s, z, [H(o) for o in ops], e) for s, z, ops, e in D['lpic']]
    def ng(s, z, q, ops, e):
        it = mcq(q, ops, e); it['tts'] = A(s, z); it['al'] = 'Nghe câu'; return it
    nghe3 = [ng(s, z, None, o, e) for s, z, o, e in D['hoi']]
    nghe4 = [ng(s, z, None, o, e) for s, z, q, o, e in D['ngan']]
    for it, (s, z, q, o, e) in zip(nghe4, D['ngan']): it['tts'].append(L('yy', q)); it['al'] = 'Nghe đoạn và câu hỏi'; it['ex'] = f'问：{q} — ' + e
    doc1 = [mcq('Chọn từ đúng với ảnh:', o, f'{w} {VOC[w]["p"]}: {ngh(w)}.', pic=H(w)) for w, o in D['tranh']]
    doc2 = [mcq('Chọn câu đúng với ảnh:', o, o[0] + ' ' + py(o[0]), pic=H(w)) for w, o in D['cau']]
    doc3 = [match(D['noi'], ' · '.join(f'{a} → {b}' for a, b in D['noi']))]
    doc4 = [mcq(None, o, e, zh=z) for z, o, e in D['dien']]
    X = lambda i, t, items, hsk, k, go: P(f'Phần {i} · {t}', items, hsk=hsk, k=k, go=go)
    return dict(cast=['li', 'bai', 'chen', 'an'], test=True, minutes=phut, title=title,
                intro='Đề thử theo dạng đề HSK cấp 1 (3.0): nghe 20 câu, đọc 20 câu, mỗi câu 2,5 điểm. Làm hết rồi bấm Nộp bài; đáp án và điểm hiện sau khi nộp. Em được thi lại nhiều lần, web giữ điểm cao nhất.',
                parts=[X(1, 'Nghe từ, xem ảnh: đúng hay sai?', nghe1, '听力 · 第一部分', 'Nghe: từ và hình', 'Vấn Thanh Đường'), X(2, 'Nghe câu, chọn ảnh', nghe2, '听力 · 第二部分', 'Nghe: câu và hình', 'Vấn Thanh Đường'),
                       X(3, 'Nghe câu hỏi, chọn câu trả lời', nghe3, '听力 · 第三部分', 'Nghe: hỏi – đáp', 'Giảng Đường: bài khóa'), X(4, 'Nghe đoạn ngắn, trả lời câu hỏi', nghe4, '听力 · 第四部分', 'Nghe: đoạn ngắn', 'Vấn Thanh Đường'),
                       X(5, 'Nhìn ảnh, chọn từ', doc1, '阅读 · 第一部分', 'Đọc: từ và hình', 'Giảng Đường: slide từ vựng'), X(6, 'Nhìn ảnh, chọn câu', doc2, '阅读 · 第二部分', 'Đọc: câu và hình', 'Tàng Thư Các'),
                       X(7, 'Nối câu hỏi với câu trả lời', doc3, '阅读 · 第三部分', 'Đọc: hỏi – đáp', 'Tàng Thư Các'), X(8, 'Chọn từ điền vào chỗ trống', doc4, '阅读 · 第四部分', 'Đọc: dùng từ đúng', 'Cẩm Nang')])


def khoa_x(bai):
    k = len(bai)
    return gian(['li', 'bai', 'an', 'chen'],
      P('Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', xen(lay(bai, 'khoa-cu', 'ltf', 2), k), hsk='HSK · Nghe phần 1', k='Nghe: từ và hình', go='Vấn Thanh Đường'),
      P('Phần 2 · Nghe câu, chọn ảnh', lay(bai, 'khoa-cu', 'lpic', 2), hsk='HSK · Nghe phần 2', k='Nghe: câu và hình', go='Vấn Thanh Đường'),
      P('Phần 3 · Nghe câu, chọn câu đáp lại', xen(lay(bai, 'khoa-cu', 'mcq', 2, [2]), k), hsk='HSK · Nghe phần 3', k='Nghe: hỏi – đáp', go='Giảng Đường: bài khóa'),
      P('Phần 4 · Nhìn ảnh, chọn từ', lay(bai, 'khoa-cu', 'mcq', 2, [3]), hsk='HSK · Đọc phần 1', k='Đọc: từ và hình', go='Giảng Đường: slide từ vựng'),
      P('Phần 5 · Chọn từ điền vào chỗ trống', xen(lay(bai, 'khoa-cu', 'mcq', 2, [4]), k), hsk='HSK · Đọc phần 2', k='Đọc: dùng từ đúng', go='Cẩm Nang'),
      P('Phần 6 · Nối câu với câu đáp', lay(bai[-1:], 'khoa-cu', 'match', 1), hsk='HSK · Đọc phần 3', k='Đọc: hỏi – đáp', go='Tàng Thư Các'),
      P('Phần 7 · Viết', lay(bai, 'khoa-cu', 'order', 1), note='Sắp xếp thẻ thành câu.', hsk='HSK · Viết', k='Viết câu', go='Hàn Mặc Hiên'))


# câu hỏi thi nói (đề cương ôn thi nói HSK 1 của cô): (câu hỏi, câu mẫu, mở đầu chấp nhận, câu chấp nhận, gợi ý)
NOI_ = {
 'r1': [('你叫什么名字？', '我叫阮文安。', ['我叫', '我是'], ['我叫'], '我叫 + tên.'), ('你是哪国人？', '我是越南人。', ['我是'], ['我是越南人'], '我是……人。'), ('你今年多大？', '我今年二十岁。', ['我今年', '我', '今年'], ['我今年二十岁', '我二十岁'], '……岁。'),
        ('你家有几口人？', '我家有四口人。', ['我家有', '有', '四口人', '五口人', '三口人'], ['我家有四口人', '我家有五口人'], '我家有……口人。'), ('今天星期几？', '今天星期六。', ['今天', '星期'], ['今天星期六', '今天是星期一'], '今天星期……。'),
        ('你想去哪儿？', '我想去中国。', ['我想去', '想去'], ['我想去中国', '我想去北京'], '我想去……。'), ('你几点上课？', '我上午八点上课。', ['我', '上午', '下午', '八点', '九点'], ['我八点上课', '上午八点'], '……点上课。'), ('你爸爸在哪儿工作？', '我爸爸在医院工作。', ['我爸爸在', '他在', '爸爸在', '在'], ['我爸爸在医院工作'], '在……工作。')],
 'r2': [('你什么时候起床？', '我早上六点起床。', ['我', '早上', '六点', '七点'], ['我早上六点起床', '我七点起床'], '……点起床。'), ('今天天气怎么样？', '今天很冷。', ['今天', '很', '不', '天气', '下雨', '有点儿'], ['今天很热', '今天下雨了'], '今天很冷 / 很热 / 下雨了。'), ('你会写汉字吗？', '我会写一些汉字。', ['会', '我会', '不会', '我不会'], ['我会写汉字', '会'], '会 / 不会。'),
        ('你早饭吃什么？', '我早饭吃面包和鸡蛋。', ['我', '早饭', '吃', '面包', '鸡蛋'], ['我吃面包', '我早饭吃鸡蛋'], '早饭吃……。'), ('你喜欢喝茶吗？', '我喜欢喝茶。', ['喜欢', '我喜欢', '不喜欢', '我不喜欢', '我不太喜欢'], ['我喜欢喝茶', '喜欢'], '喜欢 / 不喜欢。'), ('你昨天做了什么？', '我昨天看了一个电影。', ['我昨天', '昨天', '我'], ['我昨天看了一个电影', '我昨天在家休息'], '我昨天 + V + 了……。'),
        ('你怎么去北京？', '我坐飞机去北京。', ['我坐', '坐', '我'], ['我坐飞机去北京', '我坐火车去北京'], '坐飞机 / 坐火车。'), ('你家住在哪儿？', '我家住在河内。', ['我家', '我住', '我', '住在', '在'], ['我家在', '我住在'], '我家住在……。')],
}
NOI_['kt'] = NOI_['r1'][1:2] + NOI_['r1'][3:4] + NOI_['r2'][0:1] + NOI_['r2'][5:7]


def noi_thi(k): return [chat(*x) for x in NOI_[k]]


# ---------- BTVN ----------
def btvn_x(k, bai, trang):
    ps = [{'t': '1. Chọn đáp án đúng', 'items': [bmc(z, doi(o)[0], o[0], e) for n in bai for z, o, e in [M[n][-1]] + ([M[n][-2]] if len(bai) <= 5 else [])]},
          {'t': '2. Dịch sang tiếng Trung (gõ chữ Hán)', 'note': 'Bật bàn phím tiếng Trung (pinyin) để gõ.', 'items': [W2(v, a + [x.rstrip('。？！') for x in a], e) for n in bai for v, a, e in DICH[n]]}]
    if trang: ps.append({'t': f'3. Tự đánh giá (学习小结 · sách tr.{trang})', 'items': [{'id': f'{k}-tdg', 'type': 'photo', 'q': 'Chép vào vở bảng tự đánh giá của sách: những từ em đã nhớ / chưa nhớ; đánh dấu “Đã hiểu”, “Đã biết dùng” ở từng điểm ngữ pháp; ghi những điểm em cần cố gắng. Nộp ảnh trên Google Classroom.'}]})
    return ps


def btvn_r1():
    """Bài kiểm tra giữa kỳ Bài 1–10 của cô, y nguyên đề; nối từ → chọn nghĩa"""
    N8 = ['rạp chiếu phim', 'cái ghế', 'đắt', 'sủi cảo, bánh chẻo', 'nghỉ ngơi', 'mua', 'quần áo', 'xinh đẹp']
    PY = lambda q, acc, ex: dict(W2(q, acc, ex))
    nd = {}
    parts = [
     {'t': 'Phần 1 · Từ vựng: chọn nghĩa đúng', 'note': 'Có 2 nghĩa thừa.', 'items': [bmc(w, N8, m, f'{w} {VOC[w]["p"]}: {m}.') for w, m in (('饺子', N8[3]), ('衣服', N8[6]), ('电影院', N8[0]), ('漂亮', N8[7]), ('休息', N8[4]), ('椅子', N8[1]))]},
     {'t': 'Phần 2 · Nhìn chữ Hán, viết pinyin (có dấu thanh hoặc số)', 'note': 'Ví dụ: lǎoshī hoặc lao3shi1.', 'items': [
        {'id': '', 'type': 'py', 'q': w, 'acc': a, 'ex': a[0]} for w, a in (('老师', ['lǎoshī', 'lao3shi1']), ('中国', ['Zhōngguó', 'zhōngguó', 'zhong1guo2']), ('手机', ['shǒujī', 'shou3ji1']), ('医院', ['yīyuàn', 'yi1yuan4']), ('苹果', ['píngguǒ', 'ping2guo3']))]},
     {'t': 'Phần 3 · Ngữ pháp: chọn đáp án đúng', 'items': [
        bmc('——她是哪国人？ ——她（　）泰国人。', ['是', '有', '在', '叫'], '是', 'Câu chữ 是.'), bmc('——我是学生，你（　）？ ——我也是学生。', ['吗', '呢', '吧', '的'], '呢', 'Trợ từ 呢.'),
        bmc('我家有一（　）猫。', ['本', '口', '只', '件'], '只', 'Lượng từ của 猫 là 只.'), bmc('——这儿的饺子（　）？ ——很好吃！', ['什么', '怎么样', '哪儿', '几'], '怎么样', 'Hỏi nhận xét: 怎么样.'),
        bmc('Câu nào dưới đây có trật tự từ đúng?', ['我在学校明天上午学习。', '我明天上午在学校学习。', '我学习明天上午在学校。', '明天上午我学习在学校。'], '我明天上午在学校学习。', 'Thời gian + nơi chốn đứng trước động từ.')]},
     {'t': 'Phần 4A · Sắp xếp các từ thành câu hoàn chỉnh (gõ chữ Hán)', 'items': [
        W2('认识 / 很 / 你 / 高兴', ['认识你很高兴。', '认识你很高兴', '很高兴认识你。', '很高兴认识你'], '认识你很高兴。'), W2('星期天 / 想 / 我 / 去 / 看电影', ['我星期天想去看电影。', '星期天我想去看电影。', '我星期天想去看电影', '星期天我想去看电影'], '我星期天想去看电影。'),
        W2('桌子上 / 书 / 我的 / 有 / 一本', ['我的桌子上有一本书。', '我的桌子上有一本书'], '我的桌子上有一本书。')]},
     {'t': 'Phần 4B · Chọn từ điền vào chỗ trống', 'note': 'Có 1 từ thừa.', 'items': [
        bmc('你今年（　）岁？', ['吧', '吗', '几', '多少'], '几', '几岁.'), bmc('这些杯子（　）钱一个？', ['吧', '吗', '几', '多少'], '多少', '多少钱.'), bmc('今天星期六，我们去看电影（　）。', ['吧', '吗', '几', '多少'], '吧', '……吧: rủ rê.')]},
     {'t': 'Phần 5 · Đọc hiểu', 'ex': '', 'items': [
        dict(bmc(q, o, a, e), zh='我叫李文，今年二十岁。我家有四口人：爸爸、妈妈、姐姐和我。我爸爸是医生，我妈妈在书店工作。今天是星期六，我不上课。上午我在家休息，下午我和朋友去超市买东西。晚上我们去看电影。') for q, o, a, e in
        (('李文家有几口人？', ['三口', '四口', '五口'], '四口', '我家有四口人。'), ('李文的妈妈在哪儿工作？', ['商店', '书店', '超市'], '书店', '我妈妈在书店工作。'), ('今天下午李文做什么？', ['在家休息', '去看电影', '去超市买东西'], '去超市买东西', '下午我和朋友去超市买东西。'))]},
     {'t': 'Phần 6 · Nộp trên Google Classroom', 'items': [{'id': 'r1-video', 'type': 'photo', 'q': 'Quay video 1 phút: nói về gia đình và ngày thứ Bảy của em (xem Bài nói mẫu ở Giảng Đường).'}]}]
    for p in parts:
        if p.get('ex') == '': p.pop('ex')
    return parts


def loi_dai(bai):
    """hộp quà 4 dạng khác nhau (câu ôn của các bài trong chặng) + trò Bài mới lấy đều các bài"""
    hop, dang = [], set()
    for n in [x + 1 for x in bai if x < 15]:
        for h in LS[n]['loiDai'].get('onTap', {}).get('hopqua', []):
            if h.get('k') and h['k'] not in dang and len(hop) < 4 and h['k'] != 'hinh': hop.append(copy.deepcopy(h)); dang.add(h['k']); break
    for n in bai[::-1]:   # chưa đủ 4 → thêm câu khác dạng nhìn hình / dạng đã có
        for h in LS[n]['loiDai'].get('onTap', {}).get('hopqua', []):
            if h.get('k') and len(hop) < 4 and h['q'] not in [x['q'] for x in hop]: hop.append(copy.deepcopy(h)); break
    def deu(k, tong, cap):
        r = []; i = 0
        while len(r) < tong and i < 12:
            for n in bai:
                c = [q for q in LS[n]['loiDai'].get(k, []) if not str(q.get('fb', '')).startswith('Ôn Bài') and '(Bài' not in str(q.get('m', ''))]
                if i < len(c) and len(r) < tong: r.append(copy.deepcopy(c[i]))
            i += 1
        return r
    return {'onTap': {'hopqua': hop}, 'kantu': deu('kantu', 12, 0), 'qieshuiguo': deu('qieshuiguo', 8, 0), 'guoqiao': deu('guoqiao', 5, 0)}


KEYS = {'x1': ['你好 · 谢谢 · 再见', '我叫…… · 我是……', '我的中文老师', '你是学生吗？'], 'x2': ['有 · 没有', '几岁 · 多大', '今天星期四', '会 + V · 想 + V', '去超市买东西', '怎么去？'], 'x3': ['上午十点', '……吧 · 还……呢', '在桌子上', '在学校学习', '桌子上有一本书', '第一个'],
        'x4': ['多少钱？', '很好吃 · 怎么样？', '好不好？', '在……呢', '下雨了', '太冷了！'], 'x5': ['可以……吗？', '看一下', '给我一杯水', '读了一本书', '都来了', '……，也 / 还……'],
        'r1': ['是 · 有 · 在', 'Thời gian → nơi chốn → V', '会 · 想 · 能', '吗 · 呢 · 吧', '多少钱？ · 怎么样？'], 'r2': ['在 / 正在……呢', '了 (1) · 了 (2)', '太……了', '可以 · 要', '给我一杯茶', '都 · 也 · 还'],
        'kt': ['S + thời gian + 在 + nơi chốn + V', '是 · 有 · 在', '会 · 想 · 能 · 可以 · 要', '了 (1) · 了 (2)', '在 / 正在……呢', '……吗？ · ……不……？ · ……怎么样？']}
TRANG = {'x1': '016–017', 'x2': '043–044', 'x3': '068–069', 'x4': '093–094', 'x5': '120–121'}


def lam(k):
    zh, ten, bai = TEN[k]; nb = len(bai); reset()
    KN._n.clear(); CAST.clear(); VOC.clear(); bat_dau(max(bai), {})
    KN.LA.clear()
    cast = {}
    for n in range(max(bai), 0, -1):
        for a, b in CASTS[n].items(): cast.setdefault(a, b)
    CAST.update(cast)
    LA.clear() if hasattr(LA, 'clear') else None
    m = max(1, 6 // nb)
    if k == 'kt':
        H_ = {'on-co': gian(['li', 'bai'],
                P('Phần 1 · Ngữ pháp Bài 1–8', ngu_phap(range(1, 9), 1), k='Ngữ pháp Bài 1–8', go='Cẩm Nang · Tra ngữ pháp'),
                P('Phần 2 · Ngữ pháp Bài 9–15', ngu_phap(range(9, 16), 1), k='Ngữ pháp Bài 9–15', go='Cẩm Nang · Tra ngữ pháp'),
                P('Phần 3 · Sắp xếp thành câu', [x for n in (3, 6, 9, 12, 15) for x in lay([n], 'han-mac', 'order', 1, dau=1)], k='Trật tự câu', go='Hàn Mặc Hiên'),
                P('Phần 4 · Thi nói HSKK · Nghe rồi nhắc lại', [x for n in (3, 5, 7, 9, 10, 12, 13, 15) for x in lay([n], 'luan-dao', 'say', 1, dau=2)], note='Bấm ▶ nghe câu mẫu, rồi bấm 🎤 nhắc lại cả câu.', k='Nói: nhắc lại', go='Luận Đạo'),
                P('Phần 5 · Thi nói HSKK · Trả lời câu hỏi', noi_thi('kt'), note='Câu hỏi theo đề cương ôn thi nói HSK 1. Nghe câu hỏi, trả lời bằng câu của em.', k='Nói: trả lời', go='Luận Đạo')),
              'khoa-cu': de_thi('kt', 'Đề thi thử HSK cấp 1 · Thi cuối khóa', 40)}
    else:
        dv = doan(bai[-1])
        H_ = {'van-thanh': gian(['li', 'bai', 'chen', 'an'],
                P('Phần 1 · Nghe từ, chọn nghĩa', xen(lay(bai, 'van-thanh', 'lw', max(1, 6 // nb), dau=3), nb)[:10], note='Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.'),
                P('Phần 2 · Nghe từ, xem ảnh: đúng hay sai?', lay(bai, 'van-thanh', 'ltf', 2 if nb == 3 else 1)[:10]),
                P('Phần 3 · Nghe câu, chọn ảnh', lay(bai, 'van-thanh', 'lpic', 1)[-6:]),
                P('Phần 4 · Nghe hội thoại, chọn câu đúng', (lay(bai, 'van-thanh', 'ldq', 2 if nb == 3 else 1) or [])[-6:]),
                *([P('Phần 5 · Nghe hội thoại, điền từ', lay(bai[-1:], 'van-thanh', 'lfill', 1), note='Nghe cả đoạn, chạm chỗ trống rồi chọn từ.')])),
              'luan-dao': gian(['li', 'bai', 'chen', 'an'],
                P('Phần 1 · Nói theo bài khóa', lay(bai, 'luan-dao', 'say', 2 if nb == 3 else 1, dau=1), note='Nghe giọng mẫu rồi bấm 🎤 nói theo.'),
                P('Phần 2 · ' + ('Ôn thi nói cùng YAOYAO' if k in NOI_ else 'Trò chuyện cùng YAOYAO'), noi_thi(k) if k in NOI_ else xen(lay(bai, 'luan-dao', 'chat', 2, dau=1), nb), note='YAOYAO hỏi, em trả lời bằng câu của mình.'),
                P('Phần 3 · Nhìn ảnh, nói một câu', lay(bai, 'luan-dao', 'picsay', 1)[-4:])),
              'tang-thu': gian(['li', 'bai'],
                P('Phần 1 · Nhận mặt chữ', xen(lay(bai, 'tang-thu', 'mcq', 3 if nb == 3 else 1, [0]), nb)[:10], note='Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.'), *dv,
                P('Phần 4 · Nối câu hỏi với câu trả lời', lay(bai[-2:], 'tang-thu', 'match', 1))),
              'han-mac': gian(None,
                P('Phần 1 · Viết chữ theo nét', lay(bai, 'han-mac', 'stroke', 2 if nb == 3 else 1, dau=1)[-8:], note='Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.'),
                P('Phần 2 · Sắp xếp thành câu', lay(bai, 'han-mac', 'order', 2 if nb == 3 else 1)[-8:]),
                P('Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', lay(bai, 'han-mac', 'picw', 2 if nb == 3 else 1, loc=lambda it: 'Dịch' in it['q'])[-7:], note='Bật bàn phím tiếng Trung (pinyin) để gõ.')),
              'luyen-cong': {'count': 15, 'minutes': 8},
              'on-co': gian(['li', 'bai', 'an'],
                *[P(f'Phần {i + 1} · Ngữ pháp Bài {g[0]}' + (f'–{g[-1]}' if len(g) > 1 else ''), ngu_phap(g, 9 if nb == 3 else 2 if nb == 5 else 1), k=f'Ngữ pháp Bài {g[0]}' + (f'–{g[-1]}' if len(g) > 1 else ''), go=f'Cẩm Nang Bài {g[0]}' + (f'–{g[-1]}' if len(g) > 1 else ''))
                  for i, g in enumerate([[n] for n in bai] if nb == 3 else [bai[:3], bai[3:]] if nb == 5 else [bai[:3], bai[3:6], bai[6:]])],
                P('Phần 4 · Sắp xếp thành câu', lay(bai[-5:], 'on-co', 'order', 2 if nb == 3 else 1), k='Trật tự câu', go='Hàn Mặc Hiên'),
                P('Phần 5 · Nối câu hỏi với câu trả lời', lay(bai, 'khoa-cu', 'match', 1)[-2:-1] or lay(bai, 'khoa-cu', 'match', 1)[:1], k='Hỏi – đáp', go='Tàng Thư Các')),
              'khoa-cu': de_thi(k, f'Đề thử HSK cấp 1 · {ten}', 40) if k in DE else khoa_x(bai)}
        for i, p in enumerate(H_['on-co']['parts'], 1): p['t'] = re.sub(r'^Phần \d+', f'Phần {i}', p['t'])
    # nhân vật dùng trong gian + kiểm ảnh, âm
    dung = set()
    for h in H_.values():
        if not h.get('parts'): continue
        u = [x['s'] for p in h['parts'] for it in p['items'] for x in it.get('tts', []) + it.get('lines', [])]; dung |= set(u)
        for x in u: assert x in cast, (k, x)
        if h.get('cast'): h['cast'] = [x for x in dict.fromkeys(u) if x != 'yy'][:5] or ['li']
        h['parts'] = [p for p in h['parts'] if p['items']]
        for p in h['parts']:
            for it in p['items']:
                if it['type'] == 'lw' or it['type'] == 'ltf': assert it.get('au') or it['w'] in VOC, it
                for f in [it.get('au'), (it.get('pic') or {}).get('img')] + [o.get('img') for o in it.get('opts', []) if isinstance(o, dict)]:
                    if f and '/sk/' not in f: assert os.path.exists(C + f), f
    sk = {'lesson': k, 'cast': {a: b for a, b in cast.items() if a in dung or a in ('yy', 'li')}, 'halls': H_}
    json.dump(sk, open(C + f'skills-{k}.json', 'w'), ensure_ascii=False, indent=1)
    vocab, co = [], set()
    for n in bai:
        for v in LS[n]['vocab']:
            if v['h'] not in co: co.add(v['h']); vocab.append(v)
    d = {'lesson': k, 'title': f'{zh} · {ten}'}
    if k != 'kt': d['giangDuong'] = {'source': 'tổng hợp ' + ten.split(' · ')[1], 'slides': f'slides-{k}.json'}
    d['vocab'] = vocab
    d['camNang'] = {'vocab': [x for n in bai for x in LS[n]['camNang']['vocab']], 'gram': [g for n in bai for g in LS[n]['camNang']['gram']], 'keys': KEYS[k]}
    if k != 'kt':
        d['loiDai'] = loi_dai(bai)
        ps = btvn_r1() if k == 'r1' else btvn_x(k, bai, TRANG.get(k))
        i = 0
        for p in ps:
            for it in p['items']: i += 1; it['id'] = it.get('id') or f'q{i}'
        d['homework'] = {'parts': ps}
    json.dump(d, open(C + f'{k}.json', 'w'), ensure_ascii=False, indent=1)
    idx = json.load(open(C + 'index.json', encoding='utf-8')); Lx = idx['lessons']; Lx[k] = {'title': d['title'], 'file': f'{k}.json'}
    idx['lessons'] = dict(sorted(Lx.items(), key=lambda kv: (len(kv[0]), kv[0]))); json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(k, {a: sum(len(p['items']) for p in b.get('parts', [])) for a, b in H_.items()}, 'từ', len(vocab), 'BTVN', sum(len(p['items']) for p in d.get('homework', {}).get('parts', [])), 'hộp quà', len(d.get('loiDai', {}).get('onTap', {}).get('hopqua', [])))


for k in (sys.argv[1:] or TEN): lam(k)
if LA: print('Chữ đọc bằng pypinyin (kiểm tay):', ' '.join(sorted(LA)))
