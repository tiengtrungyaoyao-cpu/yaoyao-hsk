"""HSK 2 · Tổng kết 2 (学习小结二 · Bài 4–6, mã x2): ghi content/hsk-2/x2.json (vocab, Cẩm Nang, Lôi Đài, BTVN) + skills-x2.json.
Sách chỉ có trang tự đánh giá (tr.055: từ ngữ đã nhớ / 9 điểm ngữ pháp đã hiểu, đã biết dùng) → buổi tổng kết ôn lại Bài 4–6:
các gian luyện tập lấy câu đã soạn của Bài 4–6 (chọn lọc, trộn), Ôn Cố + Khoa Cử dạng đề HSK cấp 2 gom cả ba bài, BTVN tự luận ngắn.
Chạy: python3 tools/soan_hsk2_x2.py (sau khi đã có 4.json…6.json, skills-4…6.json)."""
import json, os, sys, copy, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from btvn_hsk2 import mc, W2, reset
C = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
L = {n: json.load(open(C + f'{n}.json')) for n in '456'}
S = {n: json.load(open(C + f'skills-{n}.json')) for n in '456'}
rnd = random.Random(11)

def part(n, hall, i, k=None, t=None):
    p = copy.deepcopy(S[n]['halls'][hall]['parts'][i])
    if k is not None: p['items'] = p['items'][:k]
    p['t'] = t or p['t'].replace('Phần', f'Bài {n} ·', 1)
    return p
def renum(parts):
    for i, p in enumerate(parts, 1):
        t = p['t']; p['t'] = f'Phần {i} · ' + (t.split(' · ', 1)[1] if t.startswith(('Phần', 'Bài')) else t)
    return parts
def merge(title, srcs, **kw):
    items = []
    for n, hall, i, k in srcs: items += copy.deepcopy(S[n]['halls'][hall]['parts'][i]['items'][:k])
    d = dict(t=title, items=items); d.update(kw); return d

cast = {}
for n in '456': cast.update(S[n]['cast'])
CAST = ['bjy', 'wyx', 'an', 'liu']

van_thanh = {'cast': CAST, 'parts': [
    merge('Phần 1 · Nghe từ, chọn nghĩa (Bài 4–6)', [('4', 'van-thanh', 0, 2), ('5', 'van-thanh', 0, 2), ('6', 'van-thanh', 0, 2)],
          note='Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.'),
    merge('Phần 2 · Nghe câu, chọn ảnh', [('4', 'van-thanh', 2, 1), ('5', 'van-thanh', 2, 1), ('6', 'van-thanh', 2, 1)]),
    merge('Phần 3 · Nghe hội thoại, chọn câu đúng', [('4', 'van-thanh', 3, 2), ('5', 'van-thanh', 3, 2), ('6', 'van-thanh', 3, 2)]),
    part('5', 'van-thanh', 4, t='Phần 4 · Nghe hội thoại, điền từ')]}
luan_dao = {'cast': CAST, 'parts': [
    merge('Phần 1 · Nói theo bài khóa', [('4', 'luan-dao', 0, 2), ('5', 'luan-dao', 0, 2), ('6', 'luan-dao', 0, 2)], note='Nghe giọng mẫu rồi bấm 🎤 nói theo.'),
    merge('Phần 2 · Trò chuyện cùng YAOYAO', [('4', 'luan-dao', 1, 2), ('5', 'luan-dao', 1, 2), ('6', 'luan-dao', 1, 2)], note='YAOYAO hỏi, em trả lời bằng câu của mình.'),
    merge('Phần 3 · Nhìn ảnh, nói một câu', [('4', 'luan-dao', 2, 1), ('5', 'luan-dao', 2, 1), ('6', 'luan-dao', 2, 1)])]}
tang_thu = {'cast': ['xx'], 'parts': [
    merge('Phần 1 · Nhận mặt chữ (Bài 4–6)', [('4', 'tang-thu', 0, 3), ('5', 'tang-thu', 0, 3), ('6', 'tang-thu', 0, 3)],
          note='Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.'),
    part('4', 'tang-thu', 1, t='Phần 2 · Đọc đoạn văn'), part('4', 'tang-thu', 2, t='Phần 3 · Đọc đoạn văn, chọn Đúng / Sai'),
    merge('Phần 4 · Nối câu hỏi với câu trả lời', [('5', 'tang-thu', 4, 1), ('6', 'tang-thu', 4, 1)])]}
han_mac = {'parts': [
    merge('Phần 1 · Viết chữ theo nét', [('4', 'han-mac', 0, 2), ('5', 'han-mac', 0, 2), ('6', 'han-mac', 0, 2)], note='Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.'),
    merge('Phần 2 · Sắp xếp thành câu', [('4', 'han-mac', 1, 2), ('5', 'han-mac', 1, 2), ('6', 'han-mac', 1, 2)]),
    merge('Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', [('4', 'han-mac', 2, 2), ('5', 'han-mac', 2, 2), ('6', 'han-mac', 2, 2)], note='Bật bàn phím tiếng Trung (pinyin) để gõ.')]}
on_co = {'cast': CAST, 'parts': [
    dict(part('5', 'on-co', 1), t='Phần 1 · Ngữ pháp Bài 4: 过, 因为……所以……, cụm chữ 的'),
    dict(part('6', 'on-co', 1), t='Phần 2 · Ngữ pháp Bài 5: bổ ngữ xu hướng, 都……了'),
    dict(part('6', 'on-co', 2), t='Phần 3 · Ngữ pháp Bài 6: tính từ lặp lại, 什么的, 地'),
    merge('Phần 4 · Nối câu hỏi – câu trả lời', [('5', 'on-co', 3, 1), ('6', 'on-co', 3, 1)], k='Hỏi – đáp', go='Giảng Đường Bài 4–6'),
    merge('Phần 5 · Sắp xếp thành câu', [('5', 'on-co', 4, 2), ('6', 'on-co', 4, 2)], k='Trật tự câu', go='Hàn Mặc Hiên')]}

def kc(i, title, hsk, k, go, per):
    items = []
    for n in '456': items += copy.deepcopy(S[n]['halls']['khoa-cu']['parts'][i]['items'][:per])
    return dict(t=title, hsk=hsk, k=k, go=go, items=items)
khoa_cu = {'cast': CAST, 'parts': [
    kc(0, 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'HSK · Nghe phần 1', 'Nghe: từ và hình', 'Vấn Thanh Đường', 2),
    kc(1, 'Phần 2 · Nghe câu, chọn ảnh', 'HSK · Nghe phần 2', 'Nghe: câu và hình', 'Vấn Thanh Đường', 1),
    kc(2, 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'HSK · Nghe phần 3', 'Nghe: hỏi – đáp', 'Giảng Đường: bài khóa', 2),
    kc(3, 'Phần 4 · Nhìn ảnh, chọn từ', 'HSK · Đọc phần 1', 'Đọc: từ và hình', 'Giảng Đường: slide từ vựng', 1),
    kc(4, 'Phần 5 · Chọn từ điền vào chỗ trống', 'HSK · Đọc phần 2', 'Đọc: dùng từ đúng', 'Cẩm Nang', 2),
    kc(6, 'Phần 6 · Viết', 'HSK · Viết', 'Viết câu', 'Hàn Mặc Hiên', 1)]}
khoa_cu['parts'][5]['note'] = 'Sắp xếp thẻ thành câu.'
sk = {'lesson': 'x2', 'noPy': True, 'cast': cast,
      'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                'luyen-cong': {'count': 15, 'minutes': 8}, 'on-co': on_co, 'khoa-cu': khoa_cu}}
json.dump(sk, open(C + 'skills-x2.json', 'w'), ensure_ascii=False, indent=1)

# ---------- x2.json ----------
vocab = [v for n in '456' for v in L[n]['vocab']]
d = {'lesson': 'x2', 'title': '学习小结二 · Tổng kết 2 · Bài 4–6',
     'giangDuong': {'source': 'tổng hợp Bài 4–6', 'slides': 'slides-x2.json'}, 'vocab': vocab}
d['camNang'] = {'vocab': [x for n in '456' for x in L[n]['camNang']['vocab']],
                'gram': [g for n in '456' for g in L[n]['camNang']['gram']],
                'keys': ['去过 · 没吃过', '因为……，所以……', '红色的', '上来 · 下去', '进教室来', '都……了', '高高兴兴', '……什么的', '早早地']}
pick = lambda n, k, c: copy.deepcopy(L[n]['loiDai'][k][:c])
d['loiDai'] = {
 'onTap': {'hopqua': [h for n in '56' for h in copy.deepcopy(L[n]['loiDai']['onTap']['hopqua'][:4])] + [
    {'k': 'hoi', 'q': '你过生日的时候，妈妈做了什么？', 'p': 'Nǐ guò shēngrì de shíhou, māma zuòle shénme?', 'a': '妈妈做了鱼啊肉啊什么的。', 'ap': 'Māma zuòle yú a ròu a shénme de.'},
    {'k': 'sua', 'q': '他高兴高兴地回家了。', 'a': '他高高兴兴地回家了。', 'ap': 'Tính từ hai âm tiết lặp lại theo kiểu AABB.'}]},
 'kantu': pick('4', 'kantu', 3) + pick('5', 'kantu', 3) + pick('6', 'kantu', 3),
 'qieshuiguo': pick('4', 'qieshuiguo', 3) + pick('5', 'qieshuiguo', 3) + pick('6', 'qieshuiguo', 2),
 'guoqiao': pick('4', 'guoqiao', 2) + pick('5', 'guoqiao', 2) + pick('6', 'guoqiao', 1)}


# ---------- BTVN: ôn 9 điểm ngữ pháp + tự đánh giá (theo trang 学习小结 của sách tr.055) ----------
reset()
d['homework'] = {'parts': [
 {'t': '1. Chọn đáp án đúng', 'items': [
    mc('我___吃过北京烤鸭。', ['不', '没', '别'], '没', 'Phủ định V + 过: 没 + V + 过.'),
    mc('___下雨，所以我们没出去。', ['因为', '所以', '还是'], '因为', '因为……，所以…….'),
    mc('这两个书包，我喜欢红色___。', ['的', '了', '地'], '的', 'Cụm chữ 的: 红色的.'),
    mc('我在下面等你，你快___吧！', ['下来', '下去', '上去'], '下来', 'Hướng về phía người nói → 下来.'),
    mc('上课了，你们快进___来吧。', ['教室', '去', '了'], '教室', 'Tân ngữ nơi chốn đặt trước 来/去.'),
    mc('___十一点了，你快睡觉吧。', ['都', '也', '就'], '都', '都……了: đã… rồi.'),
    mc('孩子们每天都___的。', ['高高兴兴', '高兴高兴', '高高兴'], '高高兴兴', 'Tính từ AB → AABB.'),
    mc('桌子上有苹果、面包___。', ['什么的', '的什么', '什么'], '什么的', '……什么的: vân vân, các thứ.'),
    mc('她早早___到了学校。', ['地', '的', '得'], '地', 'Tính từ + 地 + động từ.')]},
 {'t': '2. Viết câu tiếng Trung (gõ chữ Hán)', 'note': 'Mỗi câu dùng đúng điểm ngữ pháp trong ngoặc.', 'items': [
    W2('Tôi chưa từng đến Thượng Hải. (过)', ['我没去过上海。', '我没去过上海', '我没有去过上海。'], '没 + V + 过.'),
    W2('Vì hôm nay rất lạnh nên tôi không ra ngoài. (因为……所以……)', ['因为今天很冷，所以我没出去。', '因为今天很冷，所以我没有出去。', '因为今天很冷所以我没出去。'], '因为……，所以…….'),
    W2('Đã 8 giờ rồi, chúng ta đi thôi. (都……了)', ['都八点了，我们走吧。', '都8点了，我们走吧。', '都八点了，我们走吧'], '都 + thời gian + 了.'),
    W2('Mẹ mua về rất nhiều hoa quả. (bổ ngữ xu hướng)', ['妈妈买回来很多水果。', '妈妈买回了很多水果。', '妈妈买回来了很多水果。'], 'V + 回(来) + tân ngữ.')]},
 {'t': '3. Tự đánh giá (学习小结 · sách tr.055)', 'items': [
    {'id': 'x2-tdg', 'type': 'photo', 'q': 'Chép vào vở bảng tự đánh giá của sách: những từ em đã nhớ / chưa nhớ; 9 điểm ngữ pháp — đánh dấu “Đã hiểu”, “Đã biết dùng”; ghi những điểm em cần cố gắng. Nộp ảnh trên Google Classroom.'}]}]}
json.dump(d, open(C + 'x2.json', 'w'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
Lx = idx.setdefault('lessons', {}); Lx['x2'] = {'title': d['title'], 'file': 'x2.json'}
idx['lessons'] = dict(sorted(Lx.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('x2:', {k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in sk['halls'].items()}, 'BTVN', sum(len(p['items']) for p in d['homework']['parts']))
