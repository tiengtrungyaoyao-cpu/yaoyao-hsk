"""HSK 2 · Tổng kết 3 (学习小结三 · Bài 7–9, mã x3): ghi content/hsk-2/x3.json (vocab, Cẩm Nang, Lôi Đài, BTVN) + skills-x3.json.
Sách chỉ có trang tự đánh giá (tr.083: từ ngữ đã nhớ / 9 điểm ngữ pháp đã hiểu, đã biết dùng) → buổi tổng kết ôn lại Bài 7–9:
các gian luyện tập lấy câu đã soạn của Bài 7–9 (chọn lọc, trộn), Ôn Cố + Khoa Cử dạng đề HSK cấp 2 gom cả ba bài, BTVN tự luận ngắn.
Chạy: python3 tools/soan_hsk2_x3.py (sau khi đã có 7.json…9.json, skills-7…9.json)."""
import json, os, sys, copy, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from btvn_hsk2 import mc, W2, reset
C = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
L = {n: json.load(open(C + f'{n}.json')) for n in '789'}
S = {n: json.load(open(C + f'skills-{n}.json')) for n in '789'}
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
for n in '789': cast.update(S[n]['cast'])
CAST = ['tz', 'an', 'wx', 'lm']

van_thanh = {'cast': CAST, 'parts': [
    merge('Phần 1 · Nghe từ, chọn nghĩa (Bài 7–9)', [('7', 'van-thanh', 0, 2), ('8', 'van-thanh', 0, 2), ('9', 'van-thanh', 0, 2)],
          note='Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.'),
    merge('Phần 2 · Nghe câu, chọn ảnh', [('7', 'van-thanh', 2, 1), ('8', 'van-thanh', 2, 1), ('9', 'van-thanh', 2, 1)]),
    merge('Phần 3 · Nghe hội thoại, chọn câu đúng', [('7', 'van-thanh', 3, 2), ('8', 'van-thanh', 3, 2), ('9', 'van-thanh', 3, 2)]),
    part('8', 'van-thanh', 4, t='Phần 4 · Nghe hội thoại, điền từ')]}
luan_dao = {'cast': CAST, 'parts': [
    merge('Phần 1 · Nói theo bài khóa', [('7', 'luan-dao', 0, 2), ('8', 'luan-dao', 0, 2), ('9', 'luan-dao', 0, 2)], note='Nghe giọng mẫu rồi bấm 🎤 nói theo.'),
    merge('Phần 2 · Trò chuyện cùng YAOYAO', [('7', 'luan-dao', 1, 2), ('8', 'luan-dao', 1, 2), ('9', 'luan-dao', 1, 2)], note='YAOYAO hỏi, em trả lời bằng câu của mình.'),
    merge('Phần 3 · Nhìn ảnh, nói một câu', [('7', 'luan-dao', 2, 1), ('8', 'luan-dao', 2, 1), ('9', 'luan-dao', 2, 1)])]}
tang_thu = {'cast': ['lm'], 'parts': [
    merge('Phần 1 · Nhận mặt chữ (Bài 7–9)', [('7', 'tang-thu', 0, 3), ('8', 'tang-thu', 0, 3), ('9', 'tang-thu', 0, 3)],
          note='Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.'),
    part('9', 'tang-thu', 1, t='Phần 2 · Đọc đoạn văn'), part('9', 'tang-thu', 2, t='Phần 3 · Đọc đoạn văn, chọn Đúng / Sai'),
    merge('Phần 4 · Nối câu hỏi với câu trả lời', [('8', 'tang-thu', 4, 1), ('9', 'tang-thu', 4, 1)])]}
han_mac = {'parts': [
    merge('Phần 1 · Viết chữ theo nét', [('7', 'han-mac', 0, 2), ('8', 'han-mac', 0, 2), ('9', 'han-mac', 0, 2)], note='Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.'),
    merge('Phần 2 · Sắp xếp thành câu', [('7', 'han-mac', 1, 2), ('8', 'han-mac', 1, 2), ('9', 'han-mac', 1, 2)]),
    merge('Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', [('7', 'han-mac', 2, 2), ('8', 'han-mac', 2, 2), ('9', 'han-mac', 2, 2)], note='Bật bàn phím tiếng Trung (pinyin) để gõ.')]}
on_co = {'cast': CAST, 'parts': [
    dict(part('7', 'on-co', 2), t='Phần 1 · Ngữ pháp Bài 7: 一……就……, V + 得'),
    dict(part('8', 'on-co', 2), t='Phần 2 · Ngữ pháp Bài 8: 比, 虽然……但是……'),
    dict(part('9', 'on-co', 2), t='Phần 3 · Ngữ pháp Bài 9: 没有……那么……, 离, thời lượng'),
    merge('Phần 4 · Nối câu hỏi – câu trả lời', [('8', 'on-co', 3, 1), ('9', 'on-co', 3, 1)], k='Hỏi – đáp', go='Giảng Đường Bài 7–9'),
    merge('Phần 5 · Sắp xếp thành câu', [('8', 'on-co', 4, 2), ('9', 'on-co', 4, 2)], k='Trật tự câu', go='Hàn Mặc Hiên')]}

def kc(i, title, hsk, k, go, per):
    items = []
    for n in '789': items += copy.deepcopy(S[n]['halls']['khoa-cu']['parts'][i]['items'][:per])
    return dict(t=title, hsk=hsk, k=k, go=go, items=items)
khoa_cu = {'cast': CAST, 'parts': [
    kc(0, 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'HSK · Nghe phần 1', 'Nghe: từ và hình', 'Vấn Thanh Đường', 2),
    kc(1, 'Phần 2 · Nghe câu, chọn ảnh', 'HSK · Nghe phần 2', 'Nghe: câu và hình', 'Vấn Thanh Đường', 1),
    kc(2, 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'HSK · Nghe phần 3', 'Nghe: hỏi – đáp', 'Giảng Đường: bài khóa', 2),
    kc(3, 'Phần 4 · Nhìn ảnh, chọn từ', 'HSK · Đọc phần 1', 'Đọc: từ và hình', 'Giảng Đường: slide từ vựng', 1),
    kc(4, 'Phần 5 · Chọn từ điền vào chỗ trống', 'HSK · Đọc phần 2', 'Đọc: dùng từ đúng', 'Cẩm Nang', 2),
    kc(6, 'Phần 6 · Viết', 'HSK · Viết', 'Viết câu', 'Hàn Mặc Hiên', 1)]}
khoa_cu['parts'][5]['note'] = 'Sắp xếp thẻ thành câu.'
sk = {'lesson': 'x3', 'noPy': True, 'cast': cast,
      'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                'luyen-cong': {'count': 15, 'minutes': 8}, 'on-co': on_co, 'khoa-cu': khoa_cu}}
json.dump(sk, open(C + 'skills-x3.json', 'w'), ensure_ascii=False, indent=1)

# ---------- x3.json ----------
vocab = [v for n in '789' for v in L[n]['vocab']]
d = {'lesson': 'x3', 'title': '学习小结三 · Tổng kết 3 · Bài 7–9',
     'giangDuong': {'source': 'tổng hợp Bài 7–9', 'slides': 'slides-x3.json'}, 'vocab': vocab}
d['camNang'] = {'vocab': [x for n in '789' for x in L[n]['camNang']['vocab']],
                'gram': [g for n in '789' for g in L[n]['camNang']['gram']],
                'keys': ['一下班就回家', '跑得很快', '打篮球打得很好', 'A 比 B 高', 'A 比 B 更高', '虽然……，但是……', 'A 没有 B 那么高', 'A 离 B 很近', '学了两年汉语 · 跑步跑了一个小时']}
pick = lambda n, k, c: copy.deepcopy(L[n]['loiDai'][k][:c])
d['loiDai'] = {
 'onTap': {'hopqua': [   # cô chốt: 4 câu hỏi, mỗi hộp một dạng
    {'k': 'dich', 'q': 'Anh ấy bơi rất nhanh.', 'a': '他游泳游得很快。', 'ap': 'Tā yóu yǒng yóu de hěn kuài. (Bài 7)'},
    {'k': 'sua', 'q': '今天比昨天很冷。', 'a': '今天比昨天更冷。', 'ap': 'Sau 比 chỉ dùng 更 / 还. (Bài 8)'},
    {'k': 'xep', 'q': 'Xếp thành câu đúng:', 'tiles': ['学校', '离', '很近', '我家'], 'a': '学校离我家很近。/ 我家离学校很近。', 'ap': 'A 离 B 很近. (Bài 9)'},
    {'k': 'hoidap', 'q': '我学了两个小时。', 'p': 'Wǒ xuéle liǎng ge xiǎoshí.', 'a': '你学了多长时间？', 'ap': 'Đặt câu hỏi cho câu trả lời này. (Bài 9)'}]},
 'kantu': pick('7', 'kantu', 3) + pick('8', 'kantu', 3) + pick('9', 'kantu', 3),
 'qieshuiguo': pick('7', 'qieshuiguo', 3) + pick('8', 'qieshuiguo', 3) + pick('9', 'qieshuiguo', 2),
 'guoqiao': pick('7', 'guoqiao', 2) + pick('8', 'guoqiao', 2) + pick('9', 'guoqiao', 1)}


# ---------- BTVN: ôn 9 điểm ngữ pháp + tự đánh giá (theo trang 学习小结 của sách tr.083) ----------
reset()
d['homework'] = {'parts': [
 {'t': '1. Chọn đáp án đúng', 'items': [
    mc('他一到家___给妈妈打电话。', ['就', '都', '也'], '就', '一……就……: vừa … đã ….'),
    mc('姐姐跑___很快。', ['得', '的', '地'], '得', 'V + 得 + tính từ.'),
    mc('他汉语___得很好。', ['说', '说了', '说说'], '说', 'O + V + 得 + tính từ: 汉语说得很好.'),
    mc('网上的东西___商场的便宜。', ['比', '跟', '从'], '比', 'A 比 B + tính từ.'),
    mc('今天比昨天___热。', ['更', '很', '非常'], '更', 'Sau 比 chỉ dùng 更 / 还.'),
    mc('___他很忙，但是他每天都运动。', ['虽然', '因为', '所以'], '虽然', '虽然……，但是…….'),
    mc('弟弟没有哥哥___高。', ['那么', '很', '更'], '那么', 'A 没有 B (那么) + tính từ.'),
    mc('公司___我家很近。', ['离', '往', '从'], '离', 'A 离 B + 远 / 近.'),
    mc('我们跑步跑了___。', ['一个小时', '一点', '八点'], '一个小时', 'V + 了 + thời lượng (bao lâu).')]},
 {'t': '2. Viết câu tiếng Trung (gõ chữ Hán)', 'note': 'Mỗi câu dùng đúng điểm ngữ pháp trong ngoặc.', 'items': [
    W2('Tôi vừa tan làm là về nhà. (一……就……)', ['我一下班就回家。', '我一下班就回家', '我一下班就回家了。'], '一 + V1 + 就 + V2.'),
    W2('Tuy hơi mệt nhưng tôi rất vui. (虽然……但是……)', ['虽然有点儿累，但是我很快乐。', '虽然有点儿累，但是我很高兴。', '虽然我有点儿累，但是我很快乐。', '虽然我有点儿累，但是很快乐。'], '虽然……，但是…….'),
    W2('Tôi không cao bằng anh trai. (没有)', ['我没有哥哥高。', '我没有哥哥那么高。', '我没有我哥哥高。', '我没有我哥哥那么高。'], 'A 没有 B (那么) + tính từ.'),
    W2('Chúng tôi đã học tiếng Hán hai năm. (thời lượng)', ['我们学了两年汉语。', '我们学汉语学了两年。', '我们学了两年中文。', '我们学中文学了两年。'], 'V + 了 + thời lượng + O.')]},
 {'t': '3. Tự đánh giá (学习小结 · sách tr.083)', 'items': [
    {'id': 'x3-tdg', 'type': 'photo', 'q': 'Chép vào vở bảng tự đánh giá của sách: những từ em đã nhớ / chưa nhớ; 9 điểm ngữ pháp — đánh dấu “Đã hiểu”, “Đã biết dùng”; ghi những điểm em cần cố gắng. Nộp ảnh trên Google Classroom.'}]}]}
json.dump(d, open(C + 'x3.json', 'w'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
Lx = idx.setdefault('lessons', {}); Lx['x3'] = {'title': d['title'], 'file': 'x3.json'}
idx['lessons'] = dict(sorted(Lx.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('x3:', {k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in sk['halls'].items()}, 'BTVN', sum(len(p['items']) for p in d['homework']['parts']))
