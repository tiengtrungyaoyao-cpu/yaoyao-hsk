"""HSK 2 · Tổng kết 3 (学习小结三, Bài 7–9) — Giảng Đường buổi tổng kết (khung tools/hsk2_khung.py), cùng kiểu Tổng kết 2.
Ôn từ (bảng từ + nối từ từng bài), 9 điểm ngữ pháp (theo trang 学习小结 của sách tr.083), bảng tự đánh giá,
bài tập tổng hợp, luyện nói. Ảnh/âm lấy lại của Bài 7–9 (chép vào media/x3). Chạy sau dung_slides_hsk2_bai7…9.py."""
import os, ast, shutil
os.environ['YY_KEY'] = 'x3'; os.environ['YY_LABEL'] = 'Tổng kết 3'
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'hsk2_khung.py')).read())
os.makedirs(CB + M, exist_ok=True)

def lesson_V(n):
    src = open(os.path.join(HERE, f'dung_slides_hsk2_bai{n}.py')).read()
    a = src.index('\nV = {') + 5; b = src.index('\n}\n', a) + 2
    return ast.literal_eval(src[a:b])
VS = {n: lesson_V(n) for n in '789'}
ORDERS = {'7': ['从', '往', '跑', '打', '篮球', '运动', '踢', '足球', '球', '得', '跑步', '游泳', '游', '爱好', '开始'],
          '8': ['手表', '左边', '左', '比', '右边', '右', '记得', '爱情片', '有意思', '点', '虽然', '但是', '花', '妻子', '丈夫', '饭馆'],
          '9': ['坏', '旁边', '男孩儿', '这样', '个子', '那么', '高', '门口', '咖啡', '离', '近', '走路', '周']}
for n in '789': assert set(ORDERS[n]) == set(VS[n]), set(ORDERS[n]) ^ set(VS[n])
for f, n in (('nhom-k2.webp', '9'), ('nhom-k3.webp', '8'), ('mt-2.webp', '7'), ('mt-4.webp', '8'), ('mt-2.webp', '9'), ('mt-4.webp', '9'), ('nhom-bia.webp', '9'),
             ('header.webp', '9'), ('logo.webp', '9'), ('nv-yaoyao.webp', '9'), ('nv-hong.webp', '9'), ('nv-mac.webp', '9'), ('cau-dong-luc.webp', '7'), ('cau-dong-luc-vi.webp', '7')):
    shutil.copy(CB + f'media/{n}/{f}', CB + M + (f if f.startswith(('cau', 'header', 'logo', 'nv-')) else f'b{n}-{f}'))
def useV(n):
    global V
    V = VS[n]
    for h in V: V_MEAN[h] = V[h][2]; LEX[h] = V[h][0]

out = []
TEN = ('学习小结三', 'Xuéxí xiǎojié sān', 'Tổng kết 3 · Bài 7–9')
useV('8')
out.append(cover_hsk2('学习小结', '学习小结三', 'Tổng kết 3 · Ôn tập Bài 7–9'))
out.append(banner(B1, '结', TEN[0], TEN[1], TEN[2], M + 'b9-nhom-bia.webp'))
for e in out[1]['els']:
    if text_of(e) == 'Bài': set_text(e, 'Tổng kết'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = 22.0; e.update(w=14.0)
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('44 từ mới', 'Ôn lại từ vựng Bài 7–9'), ('9 điểm ngữ pháp', 'Đã hiểu? Đã biết dùng?'),
                                              ('综合练习', 'Bài tập tổng hợp'), ('说一说', 'Kể về sở thích của em')]))
for e in out[-1]['els']:
    if text_of(e) == KEY: set_text(e, '结')
    if text_of(e) == 'Bài': set_text(e, 'Tổng kết'); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = 20.0; e.update(w=13.0)
# 1. ôn từ từng bài
NT = {'7': (['运动', '往', '开始', '爱好', '跑步'], ['bắt đầu', 'chạy bộ', 'thể thao, vận động', 'hướng tới, về phía', 'sở thích']),
      '8': (['记得', '虽然', '饭馆', '花', '丈夫'], ['tiêu, chi tiêu', 'nhớ, nhớ là', 'chồng', 'mặc dù, tuy', 'nhà hàng, quán ăn']),
      '9': (['离', '走路', '个子', '旁边', '坏'], ['vóc dáng, chiều cao', 'hỏng; xấu', 'cách, cách xa', 'đi bộ', 'bên cạnh'])}
for n in '789':
    useV(n)
    out.append(vocab_table(f'Ôn từ · Bài {n}', ORDERS[n], 1))
    ws, ms = NT[n]
    out.append(noi_tu(f'Ôn từ · Bài {n} · Nối từ', [(V[h][0], h) for h in ws], ms))
V = {}; V.update(VS['7']); V.update(VS['8']); V.update(VS['9'])
for h in V: V_MEAN[h] = V[h][2]
out += flash_slides(['虽然', '走路', '爱好', '记得', '开始', '旁边'], 'Ôn từ · Bài 7–9', 42)
# 2. 9 điểm ngữ pháp (theo trang 学习小结 của sách tr.083)
out.append(gram_list('Ngữ pháp Bài 7 · 一……就…… · V + 得', 'Ôn lại ba điểm ngữ pháp Bài 7.',
                     [('我一下课就回家。', ['一', '就'], 'Tôi vừa tan học là về nhà.'),
                      ('哥哥跑得很快。', ['跑得'], 'Anh trai chạy rất nhanh.'),
                      ('他打篮球打得很好。', ['打得'], 'Anh ấy chơi bóng rổ rất giỏi.')],
                     note='一 + V1 + 就 + V2 · V + 得 + (很 / 不) + Adj · V + O + V + 得 + Adj'))
out.append(gram_list('Ngữ pháp Bài 8 · 比 · 虽然……但是……', 'Ôn lại ba điểm ngữ pháp Bài 8.',
                     [('左边的比右边的好看。', ['比'], 'Cái bên trái đẹp hơn cái bên phải.'),
                      ('今天比昨天更热。', ['比', '更'], 'Hôm nay còn nóng hơn hôm qua.'),
                      ('虽然有点儿贵，但是很好看。', ['虽然', '但是'], 'Tuy hơi đắt nhưng rất đẹp.')],
                     note='A + 比 + B + (更 / 还) + Adj · 虽然……，但是……'))
out.append(gram_list('Ngữ pháp Bài 9 · 没有 · 离 · thời lượng', 'Ôn lại ba điểm ngữ pháp Bài 9.',
                     [('我没有哥哥那么高。', ['没有', '那么'], 'Tôi không cao bằng anh trai.'),
                      ('学校离我家很近。', ['离'], 'Trường học cách nhà tôi rất gần.'),
                      ('我们学了两年汉语。', ['两年'], 'Chúng tôi đã học tiếng Hán hai năm.')],
                     note='A + 没有 + B + (那么) + Adj · A + 离 + B + 远 / 近 · V + 了 + thời lượng + O'))
HD = ['Điểm ngữ pháp', 'Đã hiểu / Đã biết dùng', 'Ví dụ']; OK_ = '☐ 理解　☐ 会用'
out.append(table_slide('学习小结 · Tự đánh giá (1/2)', '理解 · 会用', 'Em đã hiểu và đã biết dùng chưa?', HD,
                       [('一……就……', OK_, '我一下课就回家。'), ('Bổ ngữ trạng thái (1)', OK_, '哥哥跑得很快。'), ('Bổ ngữ trạng thái (2)', OK_, '他打篮球打得很好。'),
                        ('Câu so sánh (1)', OK_, '左边的比右边的好看。'), ('Câu so sánh (2)', OK_, '今天比昨天更热。')], tab='yf'))
out.append(table_slide('学习小结 · Tự đánh giá (2/2)', '理解 · 会用', 'Em đã hiểu và đã biết dùng chưa?', HD,
                       [('虽然……，但是……', OK_, '虽然有点儿贵，但是很好看。'), ('Câu so sánh (3)', OK_, '我没有哥哥那么高。'),
                        ('Động từ 离', OK_, '学校离我家很近。'), ('Bổ ngữ thời lượng (1)', OK_, '我们学了两年汉语。')], tab='yf'))
# 3. bài tập tổng hợp
out.append(fill_multi('Bài tập tổng hợp · 练习', '选词填空', 'Chọn từ điền vào chỗ trống.', ['开始', '记得', '旁边', '爱好', '走路'],
                      [['你的', '爱好', '是什么？'], ['电影几点', '开始', '？'], ['你还', '记得', '我吗？'], ['咖啡店就在学校', '旁边', '。'], ['那儿很近，我们', '走路', '去吧。']]))
out.append(choice_slide('Bài tập tổng hợp · 练习', '选择', 'Chọn đáp án đúng.',
                        [('他足球踢___很好。', ['得', '地'], 0, None), ('这个比那个___贵。', ['很', '更'], 1, None),
                         ('我跑步___一个小时。', ['跑了', '了'], 0, None)], below=True))
out.append(dat_vi_tri('Bài tập tổng hợp · Đặt từ vào chỗ đúng', [('就', '他一A到家B开始C做饭D。', 'B'), ('比', 'A坐飞机B坐火车C快D。', 'B'), ('那么', '我A没有他B跑得C快D。', 'C'), ('两个小时', '她A昨天B看了C电视D。', 'C')]))
out.append(order_slide('Bài tập tổng hợp · 连词成句', [(['就', '他', '去踢球', '一下课'], '他一下课就去踢球。', 'Cậu ấy vừa tan học là đi đá bóng.'),
                                                  (['更', '比昨天', '热', '今天'], '今天比昨天更热。', 'Hôm nay còn nóng hơn hôm qua.'),
                                                  (['但是', '虽然', '很快乐', '很累'], '虽然很累但是很快乐。', 'Tuy rất mệt nhưng rất vui.'),
                                                  (['游泳', '安妮', '一个小时', '游了'], '安妮游泳游了一个小时。', 'An Ni bơi một tiếng.')], grammar=False))
out.append(pic_fill_ngang('Bài tập tổng hợp · 练习', '看图说话', 'Nhìn tranh, nói một câu.',
                    [('b7-mt-2.webp', '她', '一', '有时间就', '去游泳', '。'), ('b8-mt-4.webp', '你做的菜', '比', '饭馆的', '还好吃', '。'),
                     ('b9-mt-2.webp', '超市', '离', '我家', '很近', '。'), ('b9-mt-4.webp', '左边的孩子', '没有', '右边的', '那么高', '。')]))
# 4. luyện nói
out.append(speak_slide('Luyện nói · 课堂活动', 'Hỏi đáp', 'Hai bạn một nhóm, hỏi nhau.',
                       [('你有什么爱好？你……得怎么样？', 'Bạn có sở thích gì? Bạn … thế nào?'), ('你一下课就做什么？', 'Vừa tan học bạn làm gì?'),
                        ('你家离学校远吗？要走多长时间？', 'Nhà bạn xa trường không? Đi mất bao lâu?'), ('你有爸爸那么高吗？', 'Bạn có cao bằng bố không?'),
                        ('咖啡和奶茶，你觉得哪个更好喝？', 'Cà phê và trà sữa, bạn thấy cái nào ngon hơn?')],
                       side=M + 'b9-nhom-k2.webp', box_title='Câu hỏi gợi ý', rh=10.6, y0=26.0))
from bai_noi_du_lieu import NOI
tieu, de, tab_, DOAN = NOI['hsk-2', 'x3']
out += bai_noi(tieu, de, DOAN)
from tu_hsk2 import kiem
for z, _ in DOAN:
    if kiem(z, 9, None): print('!!', kiem(z, 9, None))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Làm đề ở gian Khoa Cử (Bài 7–9)',
                       '3.  Chép bảng tự đánh giá, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Ôn lại từ ở Cẩm Nang và các gian luyện tập', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
for e in out[-1]['els']:
    if text_of(e) == f'BTVN · BÀI {KEY}': set_text(e, 'BTVN · TỔNG KẾT 3')
    if text_of(e) == f'BTVN · Bài {KEY}': set_text(e, 'BTVN · Tổng kết 3')
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 10'))
finish(out)
