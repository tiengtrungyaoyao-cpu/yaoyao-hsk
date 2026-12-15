"""HSK 2 · Tổng kết 2 (学习小结二, Bài 4–6) — Giảng Đường buổi tổng kết (khung tools/hsk2_khung.py), cùng kiểu Tổng kết 1.
Ôn từ (bảng từ + nối từ từng bài), 9 điểm ngữ pháp (theo trang 学习小结 của sách tr.055), bảng tự đánh giá,
bài tập tổng hợp, luyện nói. Ảnh/âm lấy lại của Bài 4–6 (chép vào media/x2). Chạy sau dung_slides_hsk2_bai4…6.py."""
import os, ast, shutil
os.environ['YY_KEY'] = 'x2'; os.environ['YY_LABEL'] = 'Tổng kết 2'
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'hsk2_khung.py')).read())
os.makedirs(CB + M, exist_ok=True)

def lesson_V(n):
    src = open(os.path.join(HERE, f'dung_slides_hsk2_bai{n}.py')).read()
    a = src.index('\nV = {') + 5; b = src.index('\n}\n', a) + 2
    return ast.literal_eval(src[a:b])
VS = {n: lesson_V(n) for n in '456'}
ORDERS = {'4': ['过', '商场', '进去', '条', '裤子', '白色', '因为', '试', '红色', '所以', '书包', '过去', '绿色', '黑色', '更', '颜色'],
          '5': ['快', '下来', '上来', '上去', '下面', '面', '等', '一会儿', '下去', '进来', '爷爷', '奶奶', '礼物', '准备', '奶茶', '跟', '走', '酒店'],
          '6': ['生日', '忘', '画', '画笔', '蛋糕', '快乐', '打开', '长', '鱼', '肉', '过', '地', '床', '舒服']}
for f, n in (('nhom-k2.webp', '4'), ('nhom-k3.webp', '5'), ('nhom-k2.webp', '6'), ('mt-1.webp', '4'), ('mt-1.webp', '5'), ('mt-4.webp', '5'),
             ('nhom-bia.webp', '5'), ('header.webp', '6'), ('logo.webp', '6'), ('nv-yaoyao.webp', '6'), ('nv-hong.webp', '6'), ('nv-mac.webp', '6'),
             ('cau-dong-luc.webp', '5'), ('cau-dong-luc-vi.webp', '5')):
    shutil.copy(CB + f'media/{n}/{f}', CB + M + (f if f.startswith(('cau', 'header', 'logo', 'nv-')) else f'b{n}-{f}'))
shutil.copy(CB + 'media/6/mt-1.webp', CB + M + 'b6-mt-1.webp')
def useV(n):
    global V
    V = VS[n]
    for h in V: V_MEAN[h] = V[h][2]; LEX[h] = V[h][0]

out = []
TEN = ('学习小结二', 'Xuéxí xiǎojié èr', 'Tổng kết 2 · Bài 4–6')
useV('5')
out.append(cover_hsk2('学习小结', '学习小结二', 'Tổng kết 2 · Ôn tập Bài 4–6'))
out.append(banner(B1, '结', TEN[0], TEN[1], TEN[2], M + 'b5-nhom-bia.webp'))
for e in out[1]['els']:
    if text_of(e) == 'Bài': set_text(e, 'Tổng kết'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = 22.0; e.update(w=14.0)
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('48 từ mới', 'Ôn lại từ vựng Bài 4–6'), ('9 điểm ngữ pháp', 'Đã hiểu? Đã biết dùng?'),
                                              ('综合练习', 'Bài tập tổng hợp'), ('说一说', 'Kể về một ngày đặc biệt của em')]))
for e in out[-1]['els']:
    if text_of(e) == KEY: set_text(e, '结')
    if text_of(e) == 'Bài': set_text(e, 'Tổng kết'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = 20.0; e.update(w=13.0)
# 1. ôn từ từng bài
NT = {'4': (['商场', '裤子', '试', '颜色', '更'], ['màu sắc', 'thử', 'càng, hơn', 'trung tâm thương mại', 'quần']),
      '5': (['等', '一会儿', '礼物', '准备', '酒店'], ['khách sạn', 'quà, quà tặng', 'đợi, chờ', 'chuẩn bị', 'một lát']),
      '6': (['忘', '画', '蛋糕', '长', '舒服'], ['dài', 'thoải mái, dễ chịu', 'quên', 'bánh kem', 'vẽ; tranh'])}
for n in '456':
    useV(n)
    out.append(vocab_table(f'Ôn từ · Bài {n}', ORDERS[n], 1))
    ws, ms = NT[n]
    out.append(noi_tu(f'Ôn từ · Bài {n} · Nối từ', [(V[h][0], h) for h in ws], ms))
V = {}; V.update(VS['4']); V.update(VS['5']); V.update({k: v for k, v in VS['6'].items() if k != '过'})
for h in V: V_MEAN[h] = V[h][2]
out += flash_slides(['因为', '一会儿', '舒服', '颜色', '准备', '忘'], 'Ôn từ · Bài 4–6', 42)
# 2. 9 điểm ngữ pháp (theo trang 学习小结 của sách tr.055)
out.append(gram_list('Ngữ pháp Bài 4 · 过 · 因为……所以…… · 的', 'Ôn lại ba điểm ngữ pháp Bài 4 (bấm để xem ví dụ).',
                     [('我去过北京。', ['去过'], 'Tôi đã từng đi Bắc Kinh.  (V + 过)'),
                      ('因为我生病了，所以没去上班。', ['因为', '所以'], 'Vì tôi ốm nên không đi làm.  (因为……所以……)'),
                      ('红色的好看。', ['红色的'], 'Cái màu đỏ đẹp.  (cụm chữ 的)')],
                     note='没 + V + 过 · 因为 + nguyên nhân, 所以 + kết quả · tính từ / động từ + 的'))
out.append(gram_list('Ngữ pháp Bài 5 · xu hướng · 都……了', 'Ôn lại ba điểm ngữ pháp Bài 5 (bấm để xem ví dụ).',
                     [('你过来吧。', ['过来'], 'Bạn qua đây đi.  (V + 来/去)'),
                      ('王老师进教室去了。', ['进教室去'], 'Cô Vương vào lớp rồi.  (V + nơi chốn + 来/去)'),
                      ('都12点了，你快睡觉吧。', ['都', '了'], 'Đã 12 giờ rồi, con mau ngủ đi.  (都……了)')],
                     note='来: về phía người nói · 去: rời xa người nói · 都 + thời gian + 了'))
out.append(gram_list('Ngữ pháp Bài 6 · tính từ lặp lại · 什么的 · 地', 'Ôn lại ba điểm ngữ pháp Bài 6 (bấm để xem ví dụ).',
                     [('他每天都高高兴兴的。', ['高高兴兴'], 'Ngày nào anh ấy cũng vui vui vẻ vẻ.  (AABB)'),
                      ('妈妈做了鱼啊肉啊什么的。', ['什么的'], 'Mẹ nấu cá này thịt này các thứ.  (……什么的)'),
                      ('他早早地到了教室。', ['早早地'], 'Anh ấy đến lớp từ rất sớm.  (tính từ + 地 + động từ)')],
                     note='A → AA · AB → AABB · ……什么的: vân vân · tính từ + 地 + V'))
out.append(table_slide('学习小结 · Tự đánh giá (1/2)', '理解 · 会用', 'Em đã hiểu và đã biết dùng chưa? Tự kiểm tra rồi bấm để xem ví dụ.',
                       ['Điểm ngữ pháp', 'Đã hiểu / Đã biết dùng', 'Ví dụ'],
                       [('Trợ từ động thái 过', '☐ 理解　☐ 会用', '我去过北京。'), ('因为……，所以……', '☐ 理解　☐ 会用', '因为我生病了，所以没去上班。'),
                        ('Cụm chữ 的', '☐ 理解　☐ 会用', '红色的好看。'), ('Bổ ngữ xu hướng (1)', '☐ 理解　☐ 会用', '你过来吧。'),
                        ('Bổ ngữ xu hướng (2)', '☐ 理解　☐ 会用', '王老师进教室去了。')], tab='yf'))
out.append(table_slide('学习小结 · Tự đánh giá (2/2)', '理解 · 会用', 'Em đã hiểu và đã biết dùng chưa? Tự kiểm tra rồi bấm để xem ví dụ.',
                       ['Điểm ngữ pháp', 'Đã hiểu / Đã biết dùng', 'Ví dụ'],
                       [('都……了', '☐ 理解　☐ 会用', '都12点了，你快睡觉吧。'), ('Tính từ lặp lại', '☐ 理解　☐ 会用', '他每天都高高兴兴的。'),
                        ('……什么的', '☐ 理解　☐ 会用', '妈妈做了鱼啊肉啊什么的。'), ('Trợ từ kết cấu 地', '☐ 理解　☐ 会用', '他早早地到了教室。')], tab='yf'))
# 3. bài tập tổng hợp
out.append(fill_slide('Bài tập tổng hợp · 练习', '选词填空 · Điền từ', 'Chọn từ điền vào chỗ trống.', ['颜色', '准备', '一会儿', '忘', '舒服'],
                      [('你喜欢什么', '颜色', '？'), ('这是给孩子们', '准备', '的礼物。'), ('我', '一会儿', '就下去，你等我一下。'),
                       ('对不起，我', '忘', '了你的生日。'), ('这张床很', '舒服', '。')]))
out.append(choice_slide('Bài tập tổng hợp · 练习', '选择 · Chọn đáp án', 'Chọn đáp án đúng.',
                        [('我___去过北京。', ['不', '没'], 1, None),
                         ('上课了，你们快进教室___吧。', ['来', '去来'], 0, None),
                         ('他___地吃了一碗面。', ['高高兴兴', '高兴高兴'], 0, None)], below=True))
out.append(order_slide('Bài tập tổng hợp · 连词成句', [(['所以', '因为', '下雨', '我们没出去'], '因为下雨，所以我们没出去。', 'Vì trời mưa nên chúng tôi không ra ngoài.'),
                                                  (['了', '都', '十点', '快睡觉吧'], '都十点了，快睡觉吧。', 'Đã 10 giờ rồi, mau ngủ đi.'),
                                                  (['地', '她', '回家了', '高高兴兴'], '她高高兴兴地回家了。', 'Cô ấy vui vẻ về nhà.')], grammar=False))
out.append(pic_fill('Bài tập tổng hợp · 练习', '看图说话', 'Nhìn tranh, nói một câu (bấm để xem gợi ý).',
                    [('b4-mt-1.webp', '她们', '去过', '北京。'), ('b5-mt-1.webp', '', '都八点了', '，你还不起来？'),
                     ('b5-mt-4.webp', '她', '拿出来', '一个苹果。'), ('b6-mt-1.webp', '大家', '高高兴兴', '地过生日。')]))
# 4. luyện nói
out.append(speak_slide('Luyện nói · 说一说', 'Bài nói mẫu', 'Kể về một ngày đặc biệt của em (dùng 过, 都……了, 什么的, 地).',
                       [('上个星期六是我的生日。', 'Thứ Bảy tuần trước là sinh nhật tôi.'), ('朋友们都来我家了。', 'Các bạn đều đến nhà tôi.'),
                        ('妈妈做了鱼啊肉啊什么的。', 'Mẹ nấu cá này thịt này các thứ.'), ('我们高高兴兴地吃了饭。', 'Chúng tôi vui vẻ ăn cơm.'),
                        ('都十点了，他们才回去。', 'Đã 10 giờ rồi họ mới về.')],
                       side=M + 'b6-nhom-k2.webp', box_title='Bài nói mẫu', rh=10.6, y0=26.0, zsz=26))
out.append(speak_slide('Luyện nói · 课堂活动', 'Hỏi đáp', 'Hai bạn một nhóm, hỏi nhau (dùng ngữ pháp Bài 4–6).',
                       [('你去过中国吗？', 'Bạn đã từng đi Trung Quốc chưa?'), ('你喜欢什么颜色？为什么？', 'Bạn thích màu gì? Vì sao?'),
                        ('你第一次去朋友家，准备了什么？', 'Lần đầu đến nhà bạn, bạn chuẩn bị gì?'), ('你过生日的时候，吃什么？', 'Sinh nhật bạn ăn gì?'),
                        ('都几点了？我们走吧！', 'Mấy giờ rồi? Chúng ta đi thôi!')],
                       side=M + 'b5-nhom-k3.webp', box_title='Câu hỏi gợi ý', rh=10.6, y0=26.0))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Làm đề ở gian Khoa Cử (Bài 4–6)',
                       '3.  Chép bảng tự đánh giá, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Ôn lại từ ở Cẩm Nang và các gian luyện tập', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
for e in out[-1]['els']:
    if text_of(e) == f'BTVN · BÀI {KEY}': set_text(e, 'BTVN · TỔNG KẾT 2')
    if text_of(e) == f'BTVN · Bài {KEY}': set_text(e, 'BTVN · Tổng kết 2')
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 7'))
finish(out)
