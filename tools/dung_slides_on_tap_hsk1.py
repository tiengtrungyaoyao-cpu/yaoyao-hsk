"""Giảng Đường các buổi tổng kết / ôn tập HSK 1: x1–x5 (学习小结), r1 (Bài 1–10), r2 (Bài 11–15). Ảnh/âm lấy lại của các bài (chép vào media/<mã>, tên bN-…).
Ôn từ (bảng từ + nối từ + thẻ lật) → ngữ pháp theo trang 学习小结 của sách → tự đánh giá → bài tập tổng hợp → luyện nói → bài nói mẫu → BTVN → tạm biệt.
Chạy: python3 tools/on_tap_hsk1.py x1 && python3 tools/dung_slides_on_tap_hsk1.py x1 && python3 tools/bai_noi.py hsk-1 x1"""
import ast, json, os, shutil, sys
K_ = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from on_tap_hsk1_du_lieu import G as GP, M as TN, NT
BAI_ = {'x1': [1, 2, 3], 'x2': [4, 5, 6], 'x3': [7, 8, 9], 'x4': [10, 11, 12], 'x5': [13, 14, 15], 'r1': list(range(1, 11)), 'r2': list(range(11, 16))}[K_]
XJ = K_[0] == 'x'; SO_ = K_[1]
os.environ.update(YY_KEY=K_, YY_SO=str(max(BAI_)), YY_LABEL=('Tổng kết ' if XJ else 'Ôn tập ') + SO_)
exec(open(os.path.join(HERE, 'hsk1_khung.py')).read())
from bai_noi_du_lieu import NOI
import chuan_bi_hsk2 as cb
cb.C = CB; os.makedirs(CB + M, exist_ok=True)
VB = {}
for n in range(1, max(BAI_) + 1):
    f = os.path.join(HERE, f'dung_slides_hsk1_bai{n}.py')
    if not os.path.exists(f): f = os.path.join(HERE, f'sua_slides_bai{n}.py')
    s_ = open(f).read(); a = s_.index('\nV = {') + 5; VB[n] = ast.literal_eval(s_[a:s_.index('\n}\n', a) + 2])
V = {}
for n in BAI_:
    for h, v in VB[n].items(): V.setdefault(h, tuple(v[:4]) + ([], [], [], ''))
for h in V: V_MEAN[h] = V[h][2]; LEX.setdefault(h, V[h][0])
VOCAB = {n: json.load(open(CB + f'{n}.json'))['vocab'] for n in VB}


def im(tu, n=None):
    """chép ảnh h-… của một từ (bài n; mặc định bài mới nhất có ảnh) → tên trong media của buổi"""
    for b in ([n] if n else sorted(VOCAB, reverse=True)):
        for v in VOCAB[b]:
            f = f'media/{b}/h-' + os.path.basename(v['a'])[2:-4] + '.webp'
            if v['h'] == tu and os.path.exists(CB + f): return anh(b, os.path.basename(f))
    raise SystemExit('thiếu ảnh ' + tu)
def anh(b, f):
    shutil.copy(CB + f'media/{b}/{f}', CB + M + f'b{b}-{f}'); return f'b{b}-{f}'
for f in ('header.webp', 'logo.webp', 'nv-yaoyao.webp', 'nv-hong.webp', 'nv-mac.webp'): shutil.copy(CB + 'media/10/' + f, CB + M + f)

DL = {'x1': ('温故而知新。', 'Ôn điều cũ, biết điều mới.'), 'x2': ('熟能生巧。', 'Trăm hay không bằng tay quen.'), 'x3': ('坚持就是胜利。', 'Kiên trì chính là chiến thắng.'), 'x4': ('不怕慢，只怕站。', 'Không sợ chậm, chỉ sợ đứng yên.'),
      'x5': ('有志者事竟成。', 'Có chí thì nên.'), 'r1': ('日积月累。', 'Tích từng ngày, góp từng tháng.'), 'r2': ('更上一层楼。', 'Bước thêm một tầng cao nữa.')}[K_]
if not os.path.exists(CB + M + 'cau-dong-luc.webp'): cb.cau_dong_luc(K_, *DL)

EX = {
 'x1': dict(fill=(['认识', '工作', '谁', '同学', '吗'], [('很高兴', '认识', '你。'), ('我姐姐', '工作', '很忙。'), ('她是', '谁', '？ —— 她是我姐姐。'), ('你是法国人', '吗', '？'), ('', '同学', '们，再见！')]),
   order=[(['名字', '叫', '你', '什么'], '你叫什么名字？', ''), (['我的', '她是', '中文老师'], '她是我的中文老师。', ''), (['很高兴', '也', '我'], '我也很高兴。', ''), (['国人', '哪', '你是'], '你是哪国人？', '')],
   vt=[('不', 'A我B是C老师D。', 'B'), ('也', 'A安妮B是C学生D。', 'B'), ('的', 'A她是B我C中文老师D。', 'C'), ('吗', 'A你B是C中国人D？', 'D')],
   pic=[('忙', '姐姐', '很忙', '。'), ('高兴', '认识你们，我', '很高兴', '。'), ('中国', '我是', '中国', '人。'), ('对不起', 'A：', '对不起', '！　B：没关系。')],
   hoi=[('你叫什么名字？', 'Bạn tên là gì?'), ('你是哪国人？', 'Bạn là người nước nào?'), ('你的老师叫什么名字？', 'Thầy cô của bạn tên là gì?'), ('你工作忙吗？', 'Công việc của bạn có bận không?'), ('她是谁？', 'Cô ấy là ai?')], muc='Giới thiệu bản thân, hỏi quốc tịch'),
 'x2': dict(fill=(['口', '岁', '休息', '想', '怎么'], [('我家有五', '口', '人。'), ('你女儿几', '岁', '？'), ('今天星期天，我们', '休息', '。'), ('我', '想', '买牛奶。'), ('你', '怎么', '去超市？')]),
   order=[(['想', '我', '买菜', '去超市'], '我想去超市买菜。', ''), (['两个', '她', '孩子', '有'], '她有两个孩子。', ''), (['做饺子', '会', '妈妈'], '妈妈会做饺子。', ''), (['去超市', '怎么', '你'], '你怎么去超市？', '')],
   vt=[('会', 'A我姐姐B做C面条儿D。', 'B'), ('呢', 'A我B二十岁，C你D？', 'D'), ('想', 'A我B去C超市D。', 'B'), ('没', 'A我B有C妹妹D。', 'B')],
   pic=[('做饭', '妈妈会', '做饭', '。'), ('出租车', '我们', '坐出租车', '去。'), ('饺子', '', '饺子', '非常好吃！'), ('买', '她想去超市', '买东西', '。')],
   hoi=[('你家有几口人？', 'Nhà bạn có mấy người?'), ('你今年多大？', 'Năm nay bạn bao nhiêu tuổi?'), ('今天几月几号？星期几？', 'Hôm nay ngày mấy, thứ mấy?'), ('你会做什么菜？', 'Bạn biết nấu món gì?'), ('明天你想去哪儿？', 'Ngày mai bạn muốn đi đâu?')], muc='Nói về gia đình, ngày tháng, mua sắm'),
 'x3': dict(fill=(['吧', '有', '第', '在', '能'], [('我们去看电影', '吧', '。'), ('桌子上', '有', '一本书。'), ('这是我的', '第', '一本中文书。'), ('妈妈', '在', '医院工作。'), ('你八点', '能', '到吗？')]),
   order=[(['在学校', '我明天上午', '学习'], '我明天上午在学校学习。', ''), (['在', '桌子下', '小猫'], '小猫在桌子下。', ''), (['见吧', '我们晚上', '七点半'], '我们晚上七点半见吧。', ''), (['去唱歌', '我', '和朋友'], '我和朋友去唱歌。', '')],
   vt=[('在', 'A我爸爸B医院C工作D。', 'B'), ('第', '这是A我的B二C本D书。', 'B'), ('能', 'A你B去C书店D吗？', 'B'), ('吧', 'A我们B上C课D！', 'D')],
   pic=[('电影', '我们去', '看电影', '吧。'), ('上', '小猫', '在椅子上', '。'), ('医生', '他们是', '医生', '。'), ('学习', '他', '在家学习', '。')],
   hoi=[('你几点上课？几点下课？', 'Bạn vào học, tan học lúc mấy giờ?'), ('你爸爸在哪儿工作？', 'Bố bạn làm việc ở đâu?'), ('你的桌子上有什么？', 'Trên bàn của bạn có gì?'), ('你星期六做什么？', 'Thứ Bảy bạn làm gì?'), ('你会唱中文歌吗？', 'Bạn biết hát bài hát tiếng Trung không?')], muc='Nói giờ giấc, vị trí, việc cuối tuần'),
 'x4': dict(fill=(['多少', '怎么样', '正在', '太', '有点儿'], [('这些苹果', '多少', '钱？'), ('今天天气', '怎么样', '？'), ('弟弟', '正在', '睡觉呢。'), ('外边', '太', '冷了！'), ('我今天', '有点儿', '忙。')]),
   order=[(['好看', '衣服', '很', '这件'], '这件衣服很好看。', ''), (['呢', '开车', '爸爸', '正在'], '爸爸正在开车呢。', ''), (['热水', '想', '喝', '我'], '我想喝热水。', ''), (['他的名字', '你', '知不知道'], '你知不知道他的名字？', '')],
   vt=[('了', 'A外边B下C雪D。', 'D'), ('正在', 'A小朋友B睡C觉D呢。', 'B'), ('太', 'A今天B天气C冷D了！', 'C'), ('要', 'A我B去C看病D。', 'B')],
   pic=[('开车', '他正在', '开车', '呢。'), ('生病', '弟弟', '生病了', '。'), ('下雨', '外边', '下雨了', '。'), ('便宜', '这儿的衣服', '真便宜', '！')],
   hoi=[('今天天气怎么样？', 'Hôm nay thời tiết thế nào?'), ('你在做什么呢？', 'Bạn đang làm gì thế?'), ('这个多少钱？', 'Cái này bao nhiêu tiền?'), ('你几点起床？几点睡觉？', 'Bạn dậy lúc mấy giờ, ngủ lúc mấy giờ?'), ('你喜欢吃什么水果？', 'Bạn thích ăn hoa quả gì?')], muc='Mua bán, thời tiết, đang làm gì'),
 'x5': dict(fill=(['给', '一下', '都', '了', '要'], [('请', '给', '我一杯茶。'), ('你看', '一下', '这个汉字。'), ('我们', '都', '是小学生。'), ('昨天我买', '了', '三本书。'), ('坐飞机去北京', '要', '两个小时。')]),
   order=[(['一个面包', '请', '给我'], '请给我一个面包。', ''), (['吗', '坐这儿', '可以', '我'], '我可以坐这儿吗？', ''), (['一个电影', '昨天他', '看了'], '昨天他看了一个电影。', ''), (['接我', '爸爸开车', '去机场'], '爸爸开车去机场接我。', '')],
   vt=[('都', 'A他们B是C中学生D。', 'B'), ('了', 'A我B买C两件D衣服。', 'C'), ('一下', 'A请B你C看D。', 'D'), ('给', 'A请B我C一杯D热水。', 'B')],
   pic=[('打电话', '他正在', '打电话', '呢。'), ('火车', '我们', '坐火车', '去西安。'), ('写', '她', '写了', '两个汉字。'), ('飞机', '他', '坐飞机', '去北京。')],
   hoi=[('你早饭吃了什么？', 'Bữa sáng bạn đã ăn gì?'), ('你会写汉字吗？', 'Bạn biết viết chữ Hán không?'), ('你去年去了哪儿？', 'Năm ngoái bạn đã đi đâu?'), ('去你家要多少时间？', 'Đến nhà bạn mất bao lâu?'), ('你爱做什么？', 'Bạn thích làm gì?')], muc='Gọi món, xin phép, kể việc đã làm'),
 'r1': dict(fill=(['只', '会', '在', '怎么', '多少'], [('她家有两', '只', '小猫。'), ('我不', '会', '做包子。'), ('爸爸', '在', '医院工作。'), ('你', '怎么', '去电影院？'), ('这个杯子', '多少', '钱？')]),
   order=[(['谁的', '这', '是', '手机'], '这是谁的手机？', ''), (['看电影', '想去', '我星期六'], '我星期六想去看电影。', ''), (['两本书', '我的', '有', '桌子上'], '我的桌子上有两本书。', ''), (['真', '衣服', '漂亮', '这件'], '这件衣服真漂亮！', '')],
   vt=[('不', 'A我B是C中国人D。', 'B'), ('在学校', 'A我B上午九点C学习D。', 'C'), ('的', 'A这是B我C中文D书。', 'C'), ('很', 'A这儿的B饺子C好吃D。', 'C')],
   pic=[('苹果', '', '苹果', '多少钱一斤？'), ('医生', '她爸爸是', '医生', '。'), ('电视', '他们晚上在家', '看电视', '。'), ('上课', '学生们', '八点上课', '。')],
   hoi=[('你家有什么人？', 'Nhà bạn có những ai?'), ('你在哪儿学习？学习什么？', 'Bạn học ở đâu, học gì?'), ('你怎么去学校？', 'Bạn đến trường bằng gì?'), ('你几点下课？', 'Bạn tan học lúc mấy giờ?'), ('你喜欢吃什么？', 'Bạn thích ăn gì?')], muc='Trả lời câu hỏi thi nói HSK 1'),
 'r2': dict(fill=(['正在', '可以', '了', '都', '还'], [('妈妈', '正在', '打电话呢。'), ('我', '可以', '喝水吗？'), ('外边下雨', '了', '。'), ('他们', '都', '是大学生。'), ('我会说汉语，', '还', '会写汉字。')]),
   order=[(['了', '太', '昨天', '冷'], '昨天太冷了！', ''), (['一杯', '请给', '热茶', '我'], '请给我一杯热茶。', ''), (['什么时候', '你', '去北京'], '你什么时候去北京？', ''), (['十个小时', '弟弟', '睡了'], '弟弟睡了十个小时。', '')],
   vt=[('都', 'A小朋友们B去C上学D了。', 'B'), ('要', 'A我B去C机场D接家人。', 'B'), ('了', 'A昨天我B读C两本D书。', 'C'), ('呢', 'A她B在C写字D。', 'D')],
   pic=[('飞机', '我们', '坐飞机', '去北京。'), ('冷', '今天', '太冷了', '！'), ('喝', '他正在', '喝水', '呢。'), ('面包', '请给我', '一个面包', '。')],
   hoi=[('你昨天做了什么？', 'Hôm qua bạn đã làm gì?'), ('越南的天气怎么样？', 'Thời tiết Việt Nam thế nào?'), ('你喜欢喝茶吗？', 'Bạn có thích uống trà không?'), ('明年你想去哪儿？', 'Sang năm bạn muốn đi đâu?'), ('你会说汉语，会不会写汉字？', 'Bạn biết nói tiếng Trung, có biết viết chữ Hán không?')], muc='Trả lời câu hỏi thi nói HSK 1'),
}[K_]
for a, w, b in EX['fill'][1]: kiem_noi([a + w + b])
for _, z, _v in EX['order']: kiem_noi([z])
for x in EX['pic']: kiem_noi([''.join(x[1:])])
for z, _v in EX['hoi']: kiem_noi([z], ('越南',))

D_ = json.load(open(CB + f'{K_}.json')); zh, ten1, ten2 = D_['title'].split(' · ')
LOAI = 'Tổng kết' if XJ else 'Ôn tập'; CHU = '结' if XJ else '复'
PYT = {'学习小结': 'Xuéxí xiǎojié', '复习': 'Fùxí'}[zh[:-1]] + ' ' + dict(zip('一二三四五', ['yī', 'èr', 'sān', 'sì', 'wǔ']))[zh[-1]]
out = [cover_hsk1(zh[:-1], zh, f'{ten1} · {ten2}'), banner(B1, CHU, zh, PYT, f'{ten1} · {ten2}', M + anh(BAI_[-1] if K_ != 'x1' else 3, 'nhom-bia.webp'))]
def doi_nhan(s, sz, w):
    for e in s['els']:
        if text_of(e) == 'Bài': set_text(e, LOAI); e['tx']['wrap'] = False; e['tx']['p'][0]['runs'][0]['sz'] = sz; e.update(w=w)
        if text_of(e) == KEY: set_text(e, CHU)
doi_nhan(out[1], 22.0, 14.0)
fit_titles(*out)
ntu = sum(len(VOCAB[n]) for n in BAI_); npp = sum(len(GP[n]) for n in BAI_)
out.append(objectives(zh, f'{ten1} · {ten2}', PYT, [(f'{ntu} từ mới', f'Ôn lại từ vựng {ten2}'), (f'{npp} điểm ngữ pháp', 'Đã hiểu? Đã biết dùng?'), ('综合练习', 'Bài tập tổng hợp'), ('说一说', EX['muc'])]))
doi_nhan(out[-1], 20.0, 13.0)
# 1. ôn từ
if XJ:
    for i, n in enumerate(BAI_):
        out.append(vocab_table(f'Ôn từ · Bài {n}', [v['h'] for v in VOCAB[n]], 1)); out.append(noi5(f'Ôn từ · Bài {n} · Nối từ', NT[n], 700 + n))
    the = [h for n in BAI_ for h in NT[n][:3]]
else:
    cap = [(a, b) for a, b in zip(BAI_[::2], BAI_[1::2])] if K_ == 'r1' else [(n, n) for n in BAI_]
    for a, b in cap:
        out.append(noi5(f'Ôn từ · Bài {a}' + (f'–{b}' if b != a else '') + ' · Nối từ', (NT[a][:3] + NT[b][3:]) if a != b else NT[a], 800 + a))
    the = [NT[n][1] for n in BAI_][:9] if K_ == 'r1' else [h for n in BAI_ for h in NT[n][2:4]][:9]
out += flash_slides(the, f'Ôn từ · {ten2}', 90 + len(BAI_))
# 2. ngữ pháp
def gp_slide(title, rs):
    """mỗi điểm một dòng: câu ví dụ → bấm hiện công thức (đỏ, đậm) + nghĩa"""
    s = base(title, 'yf'); s['steps'] = []; n = len(rs); step = min(26.0, 73.0 / n)
    for k, (ten, f, z, hl, vi) in enumerate(rs):
        y = 17.0 + k * step
        s['els'].append(BOX(4.0, y, 92.0, step - 1.6, CREAM if k % 2 == 0 else '#ffffff', '#e6d3a6', 0.1, n='Khung ' + ten))
        s['els'].append(T(5.4, y + 0.6, 50.0, 4.6, [[run(ten, 17.0, BROWN2, 'Calibri', b=1)]], wrap=False, n='Tên điểm ngữ pháp'))
        sz = fit_sz(z, 34.0, 50.0, 24); e, pys = sent(s, 5.4, y + step - 10.6, 51.0, z, sz=sz, hl=hl, hlc=RED, pysz=17.0)
        fs = fit_sz(f, 26.0, 37.0, 16); my = y + (step - 1.6) / 2
        a = T(57.0, my - 6.4, 38.0, 6.4, [[run(x, fs, RED, 'KaiTi' if re.search('[一-鿿…]', x) else 'Calibri', b=1) for x in re.split('([一-鿿…]+)', f) if x]], hid=True, wrap=False, n='Công thức')
        b = T(57.0, my + 0.2, 38.0, 5.6, [[run(vi, fit_sz(vi, 19.0, 37.5, 14), BROWN, 'Calibri')]], hid=True, wrap=False, n='Nghĩa')
        s['els'] += [a, b]; s['steps'].append(show(a['id'], b['id']))
    return s
nhom = [[n] for n in BAI_] if K_ != 'r1' else [[a, b] for a, b in zip(BAI_[::2], BAI_[1::2])]
for g in nhom:
    rs = [r for n in g for r in (GP[n] if len(g) == 1 else GP[n][:2])]
    out.append(gp_slide('Ngữ pháp · Bài ' + '–'.join(map(str, g)), rs))
if XJ:
    rs = [r for n in BAI_ for r in GP[n]]; ks = [rs[i:i + 5] for i in range(0, len(rs), 5)]
    for i, k in enumerate(ks):
        out.append(table_slide(f'学习小结 · Tự đánh giá ({i + 1}/{len(ks)})', '理解 · 会用', 'Em đã hiểu và đã biết dùng chưa? Tự kiểm tra rồi bấm để xem ví dụ.', ['Điểm ngữ pháp', 'Đã hiểu / Đã biết dùng', 'Ví dụ'],
                               [(r[0], '☐ 理解　☐ 会用', r[2]) for r in k], tab='yf'))
# 3. bài tập tổng hợp
BT = 'Bài tập tổng hợp · 综合练习'
out.append(fill_slide(BT, '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', *EX['fill']))
tn = [(z.replace('＿＿', '___'), o) for n in BAI_ for z, o, _e in (TN[n][1:2] if len(BAI_) > 5 else TN[n][:2]) if '　' not in z]
import random as _r
for i in range(0, len(tn) - len(tn) % 3 or len(tn), 3):
    its = []
    for j, (z, o) in enumerate(tn[i:i + 3]):
        k = (i + j * 2 + 1) % 3; p = [x for x in o if x != o[0]]; p.insert(k, o[0]); its.append((z, p, k, None))
    out.append(choice_slide(BT, '选择', 'Chọn đáp án đúng.', its, below=True))
out.append(pic_fill(BT, '看图说话', 'Nhìn tranh, nói một câu (bấm để xem gợi ý).', [(im(x[0]),) + tuple(x[1:]) for x in EX['pic']]))
out.append(dat_vi_tri('Ngữ pháp · 语法 · Đặt từ vào chỗ đúng', EX['vt']))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', EX['order']))
# 4. luyện nói
out.append(speak_slide('Luyện nói · 问一问，答一答', 'Hỏi đáp', 'Hai bạn một nhóm, lần lượt hỏi và trả lời.', EX['hoi'], rh=12.6, y0=26.0, zsz=32))
tieu, de, tab_, DOAN = NOI['hsk-1', K_]
out += bai_noi(tieu, de, DOAN)
if not XJ:
    out.append(table_slide('Đề thử HSK cấp 1 · Khoa Cử', 'HSK 一级', 'Đề 40 câu làm ở gian Khoa Cử, 40 phút (bấm xem từng phần).', ['', 'Phần', 'Nội dung'],
                           [('听力 1–2', 'Nghe từ, câu', 'Chọn đúng / sai, chọn ảnh'), ('听力 3–4', 'Nghe hỏi, đoạn ngắn', 'Chọn câu trả lời'), ('阅读 1–2', 'Đọc từ, câu', 'Chọn từ, câu đúng với ảnh'), ('阅读 3–4', 'Đọc hỏi – đáp', 'Nối câu, điền từ')], tab='kw'))
bt = {'x': ['2.  Làm bài ở gian Khoa Cử (' + ten2 + ')', '3.  Chép bảng tự đánh giá, nộp ảnh trên Google Classroom'], 'r': ['2.  Làm đề thử HSK 40 câu ở gian Khoa Cử', '3.  Quay video 1 phút theo bài nói mẫu, nộp Google Classroom']}[K_[0]]
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', *bt, '☆ Bài tập khuyến khích', '1.  Ôn lại từ ở Cẩm Nang và các gian luyện tập', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
for e in out[-1]['els']:
    if text_of(e) == f'BTVN · BÀI {KEY}': set_text(e, 'BTVN · ' + ten1.upper())
    if text_of(e) == f'BTVN · Bài {KEY}': set_text(e, 'BTVN · ' + ten1)
KE = {'x1': 'Bài 4', 'x2': 'Bài 7', 'x3': 'Bài 10', 'x4': 'Bài 13', 'x5': 'buổi Ôn tập 2', 'r1': 'Bài 11', 'r2': 'buổi Tổng hợp ngữ pháp'}[K_]
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở ' + KE))
xong(out)
