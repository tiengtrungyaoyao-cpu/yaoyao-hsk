"""HSK 2 · Tổng kết 1 (学习小结一 · Bài 1–3, mã x1): ghi content/hsk-2/x1.json (vocab, Cẩm Nang, Lôi Đài, BTVN) + skills-x1.json.
Sách chỉ có trang tự đánh giá (tr.027–028: từ ngữ đã nhớ / 8 điểm ngữ pháp đã hiểu, đã biết dùng) → buổi tổng kết ôn lại Bài 1–3:
các gian luyện tập lấy câu đã soạn của Bài 1–3 (chọn lọc, trộn), Ôn Cố + Khoa Cử dạng đề HSK cấp 2 gom cả ba bài, BTVN tự luận ngắn.
Chạy: python3 tools/soan_hsk2_x1.py (sau khi đã có 1.json…3.json, skills-1…3.json)."""
import json, os, sys, copy, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from btvn_hsk2 import mc, W2, reset
C = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content/hsk-2/')
L = {n: json.load(open(C + f'{n}.json')) for n in '123'}
S = {n: json.load(open(C + f'skills-{n}.json')) for n in '123'}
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
for n in '123': cast.update(S[n]['cast'])
CAST = ['bjy', 'wyx', 'an', 'liu']

van_thanh = {'cast': CAST, 'parts': [
    merge('Phần 1 · Nghe từ, chọn nghĩa (Bài 1–3)', [('1', 'van-thanh', 0, 2), ('2', 'van-thanh', 0, 2), ('3', 'van-thanh', 0, 2)],
          note='Bấm ▶ nghe từ (không nhìn chữ), chọn nghĩa đúng.'),
    merge('Phần 2 · Nghe câu, chọn ảnh', [('1', 'van-thanh', 2, 1), ('2', 'van-thanh', 2, 1), ('3', 'van-thanh', 2, 1)]),
    merge('Phần 3 · Nghe hội thoại, chọn câu đúng', [('1', 'van-thanh', 3, 2), ('2', 'van-thanh', 3, 2), ('3', 'van-thanh', 3, 2)]),
    part('2', 'van-thanh', 4, t='Phần 4 · Nghe hội thoại, điền từ')]}
luan_dao = {'cast': CAST, 'parts': [
    merge('Phần 1 · Nói theo bài khóa', [('1', 'luan-dao', 0, 2), ('2', 'luan-dao', 0, 2), ('3', 'luan-dao', 0, 2)], note='Nghe giọng mẫu rồi bấm 🎤 nói theo.'),
    merge('Phần 2 · Trò chuyện cùng YAOYAO', [('1', 'luan-dao', 1, 2), ('2', 'luan-dao', 1, 2), ('3', 'luan-dao', 1, 2)], note='YAOYAO hỏi, em trả lời bằng câu của mình.'),
    merge('Phần 3 · Nhìn ảnh, nói một câu', [('1', 'luan-dao', 2, 1), ('2', 'luan-dao', 2, 1), ('3', 'luan-dao', 2, 1)])]}
tang_thu = {'cast': ['an'], 'parts': [
    merge('Phần 1 · Nhận mặt chữ (Bài 1–3)', [('1', 'tang-thu', 0, 3), ('2', 'tang-thu', 0, 3), ('3', 'tang-thu', 0, 3)],
          note='Chọn chữ Hán đúng với phiên âm, hoặc phiên âm đúng với chữ Hán.'),
    part('1', 'tang-thu', 1, t='Phần 2 · Đọc đoạn văn'), part('1', 'tang-thu', 2, t='Phần 3 · Đọc đoạn văn, chọn Đúng / Sai'),
    merge('Phần 4 · Nối câu hỏi với câu trả lời', [('2', 'tang-thu', 4, 1), ('3', 'tang-thu', 4, 1)])]}
han_mac = {'parts': [
    merge('Phần 1 · Viết chữ theo nét', [('1', 'han-mac', 0, 2), ('2', 'han-mac', 0, 2), ('3', 'han-mac', 0, 2)], note='Bấm “Xem nét” để xem thứ tự nét, rồi “Tự viết”.'),
    merge('Phần 2 · Sắp xếp thành câu', [('1', 'han-mac', 1, 2), ('2', 'han-mac', 1, 2), ('3', 'han-mac', 1, 2)]),
    merge('Phần 3 · Dịch sang tiếng Trung (gõ chữ Hán)', [('1', 'han-mac', 2, 2), ('2', 'han-mac', 2, 2), ('3', 'han-mac', 2, 2)], note='Bật bàn phím tiếng Trung (pinyin) để gõ.')]}
on_co = {'cast': CAST, 'parts': [
    dict(part('2', 'on-co', 1), t='Phần 1 · Ngữ pháp Bài 1: 吧, 是……的, 请/让/叫'),
    dict(part('3', 'on-co', 1), t='Phần 2 · Ngữ pháp Bài 2: 还是……吧, 多, định ngữ'),
    dict(part('3', 'on-co', 2), t='Phần 3 · Ngữ pháp Bài 3: bổ ngữ kết quả, động từ lặp lại'),
    merge('Phần 4 · Nối câu hỏi – câu trả lời', [('3', 'on-co', 3, 1)], k='Hỏi – đáp', go='Giảng Đường Bài 1–3'),
    merge('Phần 5 · Sắp xếp thành câu', [('2', 'on-co', 4, 2), ('3', 'on-co', 4, 2)], k='Trật tự câu', go='Hàn Mặc Hiên')]}

def kc(i, title, hsk, k, go, per):
    items = []
    for n in '123': items += copy.deepcopy(S[n]['halls']['khoa-cu']['parts'][i]['items'][:per])
    return dict(t=title, hsk=hsk, k=k, go=go, items=items)
khoa_cu = {'cast': CAST, 'parts': [
    kc(0, 'Phần 1 · Nghe từ, xem ảnh: đúng hay sai?', 'HSK · Nghe phần 1', 'Nghe: từ và hình', 'Vấn Thanh Đường', 2),
    kc(1, 'Phần 2 · Nghe câu, chọn ảnh', 'HSK · Nghe phần 2', 'Nghe: câu và hình', 'Vấn Thanh Đường', 1),
    kc(2, 'Phần 3 · Nghe câu hỏi, chọn câu trả lời', 'HSK · Nghe phần 3', 'Nghe: hỏi – đáp', 'Giảng Đường: bài khóa', 2),
    kc(3, 'Phần 4 · Nhìn ảnh, chọn từ', 'HSK · Đọc phần 1', 'Đọc: từ và hình', 'Giảng Đường: slide từ vựng', 1),
    kc(4, 'Phần 5 · Chọn từ điền vào chỗ trống', 'HSK · Đọc phần 2', 'Đọc: dùng từ đúng', 'Cẩm Nang', 2),
    kc(6, 'Phần 6 · Viết', 'HSK · Viết', 'Viết câu', 'Hàn Mặc Hiên', 1)]}
khoa_cu['parts'][5]['note'] = 'Sắp xếp thẻ thành câu.'
sk = {'lesson': 'x1', 'noPy': True, 'cast': cast,
      'halls': {'van-thanh': van_thanh, 'luan-dao': luan_dao, 'tang-thu': tang_thu, 'han-mac': han_mac,
                'luyen-cong': {'count': 15, 'minutes': 8}, 'on-co': on_co, 'khoa-cu': khoa_cu}}
json.dump(sk, open(C + 'skills-x1.json', 'w'), ensure_ascii=False, indent=1)

# ---------- x1.json ----------
vocab = [v for n in '123' for v in L[n]['vocab']]
d = {'lesson': 'x1', 'title': '学习小结一 · Tổng kết 1 · Bài 1–3',
     'giangDuong': {'source': 'tổng hợp Bài 1–3', 'slides': 'slides-x1.json'}, 'vocab': vocab}
d['camNang'] = {'vocab': [x for n in '123' for x in L[n]['camNang']['vocab']],
                'gram': [g for n in '123' for g in L[n]['camNang']['gram']],
                'keys': ['……吧？', '(是)……的', '请/让/叫', '还是……吧', '四万多', '……的 + N', '吃完 · 做好', '想一想 · 看了看']}
pick = lambda n, k, c: copy.deepcopy(L[n]['loiDai'][k][:c])
d['loiDai'] = {
 'onTap': {'hopqua': [h for n in '23' for h in copy.deepcopy(L[n]['loiDai']['onTap']['hopqua'][:4])] + [
    {'k': 'hoi', 'q': '你为什么想去西安？', 'p': "Nǐ wèi shénme xiǎng qù Xī'ān?", 'a': '我看了看网上的介绍，西安很不错。', 'ap': "Wǒ kànle kàn wǎngshang de jièshào, Xī'ān hěn búcuò."},
    {'k': 'sua', 'q': '我没吃完饭了。', 'a': '我没吃完饭。', 'ap': 'Phủ định bổ ngữ kết quả không có 了.'}]},
 'kantu': pick('1', 'kantu', 3) + pick('2', 'kantu', 3) + pick('3', 'kantu', 3),
 'qieshuiguo': pick('1', 'qieshuiguo', 3) + pick('2', 'qieshuiguo', 3) + pick('3', 'qieshuiguo', 2),
 'guoqiao': pick('1', 'guoqiao', 2) + pick('2', 'guoqiao', 2) + pick('3', 'guoqiao', 1)}

# ---------- BTVN: tự luận ngắn ôn 8 điểm ngữ pháp + tự đánh giá (theo trang 学习小结 của sách) ----------
reset()
d['homework'] = {'parts': [
 {'t': '1. Chọn đáp án đúng', 'items': [
    mc('你们就是王老师的学生___？（đã đoán trước）', ['吗', '吧', '呢'], '吧', '吧 (2): câu hỏi phỏng đoán.'),
    mc('我们不___坐出租车来的。', ['是', '在', '有'], '是', 'Phủ định 是……的: 不是……的.'),
    mc('妈妈___我去买菜。', ['给', '让', '次'], '让', 'S + 让 + O + V.'),
    mc('车站太远了，我们___打车去吧。', ['但', '还是', '别'], '还是', '还是……吧: thôi thì… đi.'),
    mc('“Hơn 20 học sinh” là:', ['二十多个学生', '二十个多学生'], '二十多个学生', 'Số tròn chục + 多 + lượng từ.'),
    mc('他们卖___电影票很便宜。', ['的', '了', '吧'], '的', 'Định ngữ + 的 + danh từ.'),
    mc('我还没吃___饭。', ['完', '每', '送'], '完', 'Bổ ngữ kết quả 吃完.'),
    mc('我看了___网上的介绍。', ['看', '一', '完'], '看', 'A了A: 看了看.')]},
 {'t': '2. Viết câu tiếng Trung (gõ chữ Hán)', 'note': 'Mỗi câu dùng đúng điểm ngữ pháp trong ngoặc.', 'items': [
    W2('Tôi đến vào sáng nay. (是……的)', ['我是今天早上到的。', '我是今天早上到的', '我今天早上到的。'], '是 + thời gian + V + 的.'),
    W2('Mình muốn nhờ bạn giúp một việc. (请)', ['我想请你帮个忙。', '我想请你帮忙。', '我想请你帮个忙'], 'S + 请 + O + V.'),
    W2('Trường có hơn 3.000 sinh viên nước ngoài. (多)', ['学校有三千多名外国学生。', '学校有三千多个外国学生。'], 'Số + 多 + 名.'),
    W2('Tôi hơi mệt, muốn nghỉ ngơi một chút. (ABAB)', ['我有点儿累，想休息休息。', '我有点累，想休息休息。', '我有点儿累，我想休息休息。'], '休息休息.')]},
 {'t': '3. Tự đánh giá (学习小结 · sách tr.028)', 'items': [
    {'id': 'x1-tdg', 'type': 'photo', 'q': 'Chép vào vở bảng tự đánh giá của sách: những từ em đã nhớ / chưa nhớ; 8 điểm ngữ pháp — đánh dấu “Đã hiểu”, “Đã biết dùng”; ghi những điểm em cần cố gắng. Nộp ảnh trên Google Classroom.'}]}]}
json.dump(d, open(C + 'x1.json', 'w'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
Lx = idx.setdefault('lessons', {}); Lx['x1'] = {'title': d['title'], 'file': 'x1.json'}
idx['lessons'] = dict(sorted(Lx.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('x1:', {k: sum(len(p['items']) for p in v.get('parts', [])) for k, v in sk['halls'].items()}, 'BTVN', sum(len(p['items']) for p in d['homework']['parts']))
