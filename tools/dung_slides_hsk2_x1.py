"""HSK 2 · Tổng kết 1 (学习小结一, Bài 1–3) — Giảng Đường buổi tổng kết (khung tools/hsk2_khung.py).
Ôn từ (bảng từ + nối từ từng bài), 8 điểm ngữ pháp (theo trang 学习小结 của sách tr.027–028), bảng tự đánh giá,
bài tập tổng hợp, luyện nói. Ảnh/âm lấy lại của Bài 1–3 (chép vào media/x1). Chạy sau dung_slides_hsk2_bai1…3.py."""
import os, ast, shutil
os.environ['YY_KEY'] = 'x1'; os.environ['YY_LABEL'] = 'Tổng kết 1'
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'hsk2_khung.py')).read())
os.makedirs(CB + M, exist_ok=True)

def lesson_V(n):
    src = open(os.path.join(HERE, f'dung_slides_hsk2_bai{n}.py')).read()
    a = src.index('\nV = {') + 5; b = src.index('\n}\n', a) + 2
    return ast.literal_eval(src[a:b])
VS = {n: lesson_V(n) for n in '123'}
V = {}
for n in '123': V.update(VS[n])
for h in V: V_MEAN[h] = V[h][2]
ORDERS = {'1': ['就', '给', '让', '接', '次', '旅游', '帮忙', '不好意思', '已经', '那', '介绍', '有时', '懂', '意思', '北京烤鸭'],
          '2': ['公交车', '但', '车站', '远', '打车', '还是', '北京大学', '啊', '万', '名', '网上', '外国', '间', '教室', '票', '别', '过来'],
          '3': ['回来', '这么', '完', '一起', '出去', '洗', '自己', '拿', '手', '为什么', '不错', '送', '回去', '每', '累', '西安']}
for f, n in (('nhom-k1.webp', '1'), ('nhom-k2.webp', '2'), ('nhom-k3.webp', '3'), ('mt-1.webp', '3'), ('mt-4.webp', '3'), ('mt-2.webp', '2'), ('mt-2.webp', '1'),
             ('nhom-bia.webp', '1'), ('header.webp', '6'), ('logo.webp', '6'), ('nv-yaoyao.webp', '6'), ('nv-hong.webp', '6'), ('nv-mac.webp', '6'),
             ('cau-dong-luc.webp', '1'), ('cau-dong-luc-vi.webp', '1')):
    shutil.copy(CB + f'media/{n}/{f}', CB + M + (f if n in ('6',) or f.startswith(('cau', 'header', 'logo', 'nv-')) else f'b{n}-{f}'))
LEX.update({h: V[h][0] for h in V})

out = []
TEN = ('学习小结一', 'Xuéxí xiǎojié yī', 'Tổng kết 1 · Bài 1–3')
out.append(cover_hsk2('学习小结', '学习小结一', 'Tổng kết 1 · Ôn tập Bài 1–3'))
out.append(banner(B1, '结', TEN[0], TEN[1], TEN[2], M + 'b1-nhom-bia.webp'))
for e in out[1]['els']:
    if text_of(e) == 'Bài': set_text(e, 'Tổng kết'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = 22.0; e.update(w=14.0)
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('48 từ mới', 'Ôn lại từ vựng Bài 1–3'), ('8 điểm ngữ pháp', 'Đã hiểu? Đã biết dùng?'),
                                              ('综合练习', 'Bài tập tổng hợp'), ('说一说', 'Nói về chuyến đi của em')]))
for e in out[-1]['els']:
    if text_of(e) == KEY: set_text(e, '结')
    if text_of(e) == 'Bài': set_text(e, 'Tổng kết'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = 20.0; e.update(w=13.0)
# 1. ôn từ từng bài
NT = {'1': (['接', '旅游', '帮忙', '已经', '介绍'], ['giới thiệu', 'đã', 'đón', 'du lịch', 'giúp đỡ']),
      '2': (['车站', '远', '还是', '外国', '票'], ['vé', 'xa', 'nước ngoài', 'trạm xe, bến xe', 'tốt hơn là, thôi thì']),
      '3': (['完', '一起', '自己', '为什么', '累'], ['mệt', 'tại sao', 'xong, hết', 'tự, tự mình, bản thân', 'cùng, cùng nhau'])}
for n in '123':
    s = vocab_table(f'Ôn từ · Bài {n}', ORDERS[n], 1); out.append(s)
    ws, ms = NT[n]
    out.append(noi_tu(f'Ôn từ · Bài {n} · Nối từ', [(V[h][0], h) for h in ws], ms))
out += flash_slides(['已经', '还是', '自己', '介绍', '别', '为什么'], 'Ôn từ · Bài 1–3', 41)
# 2. 8 điểm ngữ pháp (theo trang 学习小结 của sách)
out.append(gram_list('Ngữ pháp Bài 1 · 吧 (2) · 是……的 · 兼语句', 'Ôn lại ba điểm ngữ pháp Bài 1 (bấm để xem ví dụ).',
                     [('你是老师吧？', ['吧'], 'Bạn là giáo viên phải không?  (吧: phỏng đoán)'),
                      ('我是昨天到的。', ['是', '的'], 'Tôi đến vào hôm qua.  (是……的: nhấn mạnh thời gian)'),
                      ('我想请你帮个忙。', ['请'], 'Tôi muốn nhờ bạn giúp một việc.  (S + 请/让/叫 + O + V)')],
                     note='吧 (2) · (是)……的 · S + 请/让/叫 + O + V'))
out.append(gram_list('Ngữ pháp Bài 2 · 还是……吧 · 多 · định ngữ', 'Ôn lại ba điểm ngữ pháp Bài 2 (bấm để xem ví dụ).',
                     [('我们还是打车去吧。', ['还是', '吧'], 'Mình bắt taxi đi thôi.  (还是……吧)'),
                      ('我有二十多本中文书。', ['多'], 'Tôi có hơn 20 quyển sách tiếng Trung.  (số + 多 + LT)'),
                      ('你认识那个唱歌的人吗？', ['唱歌的'], 'Bạn có quen người đang hát kia không?  (V + 的 + N)')],
                     note='还是……吧 · số + 多 + LT / số + LT + 多 · (S +) V + 的 + N'))
out.append(gram_list('Ngữ pháp Bài 3 · bổ ngữ kết quả · động từ lặp lại', 'Ôn lại ba điểm ngữ pháp Bài 3 (bấm để xem ví dụ).',
                     [('我吃完饭了。', ['吃完'], 'Tôi ăn cơm xong rồi.  (bổ ngữ kết quả)'),
                      ('我想休息休息。', ['休息休息'], 'Tôi muốn nghỉ ngơi một chút.  (động từ lặp lại 1)'),
                      ('我看了看这本书。', ['看了看'], 'Tôi đã xem qua quyển sách này.  (động từ lặp lại 2)')],
                     note='V + 完/好/懂 · A(一)A / ABAB / AAB · A了A / AB了一下'))
out.append(table_slide('学习小结 · Tự đánh giá (1/2)', '理解 · 会用', 'Em đã hiểu và đã biết dùng chưa? Tự kiểm tra rồi bấm để xem ví dụ.',
                       ['Điểm ngữ pháp', 'Đã hiểu / Đã biết dùng', 'Ví dụ'],
                       [('吧 (2)', '☐ 理解　☐ 会用', '你是老师吧？'), ('是……的', '☐ 理解　☐ 会用', '我是昨天到的。'), ('兼语句 请/让/叫', '☐ 理解　☐ 会用', '我想请你帮个忙。'),
                        ('还是……吧', '☐ 理解　☐ 会用', '我们还是打车去吧。')], tab='yf'))
out.append(table_slide('学习小结 · Tự đánh giá (2/2)', '理解 · 会用', 'Em đã hiểu và đã biết dùng chưa? Tự kiểm tra rồi bấm để xem ví dụ.',
                       ['Điểm ngữ pháp', 'Đã hiểu / Đã biết dùng', 'Ví dụ'],
                       [('多 (số ước lượng)', '☐ 理解　☐ 会用', '我有二十多本中文书。'), ('V/cụm chủ vị + 的 + N', '☐ 理解　☐ 会用', '你认识那个唱歌的人吗？'),
                        ('Bổ ngữ kết quả', '☐ 理解　☐ 会用', '我吃完饭了。'), ('Động từ lặp lại', '☐ 理解　☐ 会用', '我想休息休息。')], tab='yf'))
# 3. bài tập tổng hợp
out.append(fill_slide('Bài tập tổng hợp · 练习', '选词填空 · Điền từ', 'Chọn từ điền vào chỗ trống.', ['已经', '还是', '自己', '介绍', '远'],
                      [('我给你', '介绍', '一下，这是我的朋友李文。'), ('不好意思，我', '已经', '到北京了。'), ('车站有点儿', '远', '，我们打车去吧。'),
                       ('太晚了，你', '还是', '明天去吧。'), ('就在桌子上，你', '自己', '拿。')]))
out.append(choice_slide('Bài tập tổng hợp · 练习', '选择 · Chọn đáp án', 'Chọn đáp án đúng.',
                        [('你们就是她的学生___？', ['吗', '吧'], 1, '你们就是她的学生吧？'),
                         ('我们不___坐出租车去的。', ['是', '在'], 0, '我们不是坐出租车去的。'),
                         ('教室里有二十___学生。', ['多个', '个多'], 0, '教室里有二十多个学生。')], below=True))
out.append(order_slide('Bài tập tổng hợp · 连词成句', [(['让', '王老师', '来接你们', '我'], '王老师让我来接你们。', 'Cô Vương nhờ tôi đến đón các bạn.'),
                                                  (['卖的', '他们', '电影票', '很便宜'], '他们卖的电影票很便宜。', 'Vé xem phim họ bán rất rẻ.'),
                                                  (['想一想', '你', '再', '吧'], '你再想一想吧。', 'Bạn nghĩ thêm chút nữa đi.')], grammar=False))
out.append(pic_fill('Bài tập tổng hợp · 练习', '看图说话', 'Nhìn tranh, nói một câu (bấm để xem gợi ý).',
                    [('b1-mt-2.webp', '爸爸来学校', '接', '女儿。'), ('b2-mt-2.webp', '这件衣服', '两百多', '块钱。'),
                     ('b3-mt-1.webp', '我去给你', '洗洗', '苹果。'), ('b3-mt-4.webp', '饭菜', '做好了', '。')]))
# 4. luyện nói
out.append(speak_slide('Luyện nói · 说一说', 'Bài nói mẫu', 'Kể về một chuyến đi của em (dùng 是……的, 还是……吧, 看了看).',
                       [('我是上个月去北京的。', 'Tôi đi Bắc Kinh vào tháng trước.'), ('朋友请我吃了北京烤鸭。', 'Bạn mời tôi ăn vịt quay Bắc Kinh.'),
                        ('我们是打车去北大的。', 'Chúng tôi bắt taxi đến Bắc Đại.'), ('北大有四万多名学生。', 'Bắc Đại có hơn 40.000 sinh viên.'),
                        ('我看了看，觉得北京很不错！', 'Tôi xem qua, thấy Bắc Kinh rất tuyệt!')],
                       side=M + 'b2-nhom-k2.webp', box_title='Bài nói mẫu', rh=10.6, y0=26.0, zsz=26))
out.append(speak_slide('Luyện nói · 课堂活动', 'Hỏi đáp', 'Hai bạn một nhóm, hỏi nhau về chuyến đi (dùng ngữ pháp Bài 1–3).',
                       [('你是什么时候去的？', 'Bạn đi khi nào?'), ('你们是怎么去的？', 'Các bạn đi bằng gì?'),
                        ('你为什么想去那儿？', 'Sao bạn muốn đi đến đó?'), ('那儿有多少学生？', 'Ở đó có bao nhiêu học sinh?'),
                        ('你还想再去吗？', 'Bạn còn muốn đi nữa không?')],
                       side=M + 'b3-nhom-k3.webp', box_title='Câu hỏi gợi ý', rh=10.6, y0=26.0))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Làm đề ở gian Khoa Cử (Bài 1–3)',
                       '3.  Chép bảng tự đánh giá, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Ôn lại từ ở Cẩm Nang và các gian luyện tập', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
for e in out[-1]['els']:
    if text_of(e) == f'BTVN · BÀI {KEY}': set_text(e, 'BTVN · TỔNG KẾT 1')
    if text_of(e) == f'BTVN · Bài {KEY}': set_text(e, 'BTVN · Tổng kết 1')
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 4'))
finish(out)
