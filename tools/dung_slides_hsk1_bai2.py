"""HSK 1 · Bài 2 · 我叫李文 — Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py, HSK 1 có phiên âm ví dụ).
Theo PPT VÀNG của cô (Bài_2_我叫李文.pptx: thứ tự từ, ví dụ, ảnh) + sách tr.005–009 (PDF 21–25), áp dụng quy định 21/12/2026:
KHÔNG slide ngữ âm đầu bài (bỏ slide 16–22 PPT: j q x, quy tắc viết phiên âm, 听读练 SBT); bìa → tên bài → Mục tiêu → Ôn tập → Khởi động → bài mới;
ngữ pháp CHỈ slide ví dụ → slide giải thích; trò chơi PPT (切水果 ôn Bài 1, trò chọn từ 75–82) → Lôi Đài; ví dụ chỉ dùng từ Bài 1–2.
Sách Bài 2 không có 选词填空 / 看图说话; phần luyện tập lấy bài tập của PPT (选词填空, 看图选对话 SBT, 大声朗读).
Chạy: python3 tools/chuan_bi_hsk1_bai2.py && python3 tools/dung_slides_hsk1_bai2.py"""
import os
os.environ['YY_KEY'] = '2'
os.environ['YY_BOOK_DIR'] = 'content/hsk-1'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk1 import kiem
NO_PY = False
LEX.update({
 '请问': 'qǐngwèn', '你': 'nǐ', '叫': 'jiào', '什么': 'shénme', '名字': 'míngzi', '我': 'wǒ', '不': 'bù', '不是': 'bú shì', '是': 'shì',
 '对不起': 'duìbuqǐ', '没关系': 'méi guānxi', '没事': 'méishì', '很': 'hěn', '高兴': 'gāoxìng', '认识': 'rènshi', '也': 'yě',
 '王一飞': 'Wáng Yīfēi', '陈天中': 'Chén Tiānzhōng', '安妮': 'Ānní', '白家月': 'Bái Jiāyuè', '李文': 'Lǐ Wén', '王老师': 'Wáng lǎoshī',
 '你好': 'nǐ hǎo', '您好': 'nín hǎo', '大家': 'dàjiā', '大家好': 'dàjiā hǎo', '好': 'hǎo', '学生': 'xuésheng', '老师': 'lǎoshī', '您': 'nín',
 '你们': 'nǐmen', '我们': 'wǒmen', '们': 'men', '谢谢': 'xièxie', '不客气': 'bú kèqi', '同学': 'tóngxué', '同学们': 'tóngxuémen', '再见': 'zàijiàn',
 '很好': 'hěn hǎo', '不好': 'bù hǎo', '不高兴': 'bù gāoxìng', '也是': 'yě shì', '也很': 'yě hěn', '我们好': 'wǒmen hǎo', '老师好': 'lǎoshī hǎo',
 '你们好': 'nǐmen hǎo', '同学们好': 'tóngxuémen hǎo', '叫什么': 'jiào shénme', '是学生': 'shì xuésheng', '很高兴': 'hěn gāoxìng', '认识你': 'rènshi nǐ',
 '小语': 'Xiǎoyǔ', '阮文安': "Ruǎn Wén'ān", '姓': 'xìng', '名': 'míng', '一飞': 'Yīfēi', '天中': 'Tiānzhōng', '家月': 'Jiāyuè', '文': 'Wén',
 '王': 'Wáng', '陈': 'Chén', '白': 'Bái', '李': 'Lǐ',
})
REVIEW_TITLE = 'Ôn tập · 复习 Bài 1'
PROPER = '王一飞 陈天中 安妮 白家月 李文'.split()
V = {
 '王一飞': ('Wáng Yīfēi', 'dt. riêng', 'Vương Nhất Phi', 'wangyifei', [('王', 'Bộ ngọc: ngọc (王)'), ('飞', 'Bộ phi: bay (飞)')], [], [], 'av-wangyifei.webp'),
 '陈天中': ('Chén Tiānzhōng', 'dt. riêng', 'Trần Thiên Trung', 'chentianzhong', [('阝', 'Bộ phụ: gò đất (陈)'), ('大', 'Bộ đại: to lớn (天)')], [], [], 'av-chentianzhong.webp'),
 '安妮': ('Ānní', 'dt. riêng', 'An Ni (Annie)', 'anni', [('宀', 'Bộ miên: mái nhà (安)'), ('女', 'Bộ nữ: phụ nữ (妮)')], [], [], 'av-anni.webp'),
 '白家月': ('Bái Jiāyuè', 'dt. riêng', 'Bạch Gia Nguyệt', 'baijiayue', [('白', 'Bộ bạch: trắng (白)'), ('宀', 'Bộ miên: mái nhà (家)')], [], [], 'av-baijiayue.webp'),
 '李文': ('Lǐ Wén', 'dt. riêng', 'Lý Văn', 'liwen', [('木', 'Bộ mộc: cây (李)'), ('文', 'Bộ văn: chữ viết (文)')], [], [], 'av-liwen.webp'),
 '请问': ('qǐngwèn', 'đgt.', 'xin hỏi', 'qingwen', [('讠', 'Bộ ngôn: lời nói (请)'), ('门', 'Bộ môn: cửa (问)')], ['请问'], ['请问，你叫什么名字？'], 'h-qingwen.webp'),
 '你': ('nǐ', 'đt.', 'bạn, anh, chị, em...', 'ni', [('亻', 'Bộ nhân đứng: người'), ('尔', 'ěr (gợi âm)')], ['你好', '你们'], ['你叫什么名字？', '你好，安妮！'], 'h-ni.webp'),
 '叫': ('jiào', 'đgt.', 'gọi là, tên là', 'jiao', [('口', 'Bộ khẩu: miệng'), ('丩', 'jiū (gợi âm)')], ['叫李文'], ['我叫李文。', '你叫什么名字？'], 'h-jiao.webp'),
 '什么': ('shénme', 'đt.', 'gì, cái gì', 'shenme', [('亻', 'Bộ nhân đứng (什)'), ('丿', 'Bộ phiệt: nét phẩy (么)')], ['叫什么'], ['你叫什么名字？', '老师叫什么名字？'], 'h-shenme.webp'),
 '名字': ('míngzi', 'dt.', 'tên', 'mingzi', [('夕', 'Bộ tịch: buổi tối (名)'), ('宀', 'Bộ miên: mái nhà (字)')], ['什么名字'], ['你叫什么名字？', '老师叫什么名字？'], 'h-mingzi.webp'),
 '我': ('wǒ', 'đt.', 'tôi, mình...', 'wo', [('戈', 'Bộ qua: cây giáo'), ('手', 'Bộ thủ (biến thể)')], ['我们'], ['我叫陈天中。', '我是学生。'], 'h-wo.webp'),
 '不': ('bù', 'phó.', 'không', 'bu', [('一', 'Bộ nhất: số một'), ('丶', 'Bộ chủ: nét chấm')], ['不好', '不客气'], ['我不是安妮。', '我不是老师。'], 'h-bu.webp'),
 '是': ('shì', 'đgt.', 'là', 'shi', [('日', 'Bộ nhật: mặt trời'), ('疋', 'Bộ sơ: chân')], ['是学生', '不是'], ['我是白家月。', '我不是安妮。'], 'h-shi.webp'),
 '对不起': ('duìbuqǐ', 'đgt.', 'xin lỗi', 'duibuqi', [('又', 'Bộ hựu: lại (对)'), ('走', 'Bộ tẩu: đi, chạy (起)')], [], ['对不起！', '老师，对不起！'], 'h-duibuqi.webp'),
 '没关系': ('méi guānxi', 'đgt.', 'không sao', 'meiguanxi', [('氵', 'Bộ thủy: nước (没)'), ('糸', 'Bộ mịch: sợi tơ (系)')], [], ['没关系！', '没关系，没关系！'], 'h-meiguanxi.webp'),
 '没事': ('méishì', 'đgt.', 'không sao', 'meishi', [('氵', 'Bộ thủy: nước (没)'), ('亅', 'Bộ quyết: nét móc (事)')], [], ['没事！', '没事，没事！'], 'h-meishi.webp'),
 '很': ('hěn', 'phó.', 'rất', 'hen', [('彳', 'Bộ xích: bước chân'), ('艮', 'gèn (gợi âm)')], ['很好', '很高兴'], ['很高兴认识你。', '我很好。'], 'h-hen.webp'),
 '高兴': ('gāoxìng', 'tt.', 'vui, vui vẻ', 'gaoxing', [('高', 'Bộ cao: cao'), ('八', 'Bộ bát: số tám (兴)')], ['很高兴'], ['很高兴认识你。', '我也很高兴。'], 'h-gaoxing.webp'),
 '认识': ('rènshi', 'đgt.', 'quen, làm quen', 'renshi', [('讠', 'Bộ ngôn: lời nói'), ('人', 'rén: người (认)')], ['认识你'], ['很高兴认识你。', '认识你我也很高兴。'], 'h-renshi.webp'),
 '也': ('yě', 'phó.', 'cũng', 'ye', [('乙', 'Bộ ất'), ('丨', 'nét sổ')], ['也是', '也很'], ['认识你我也很高兴。', '我也是学生。'], 'h-ye.webp'),
}
SACH1 = ['请问', '你', '叫', '什么', '名字', '我']
SACH2 = ['不', '是', '对不起', '没关系', '没事']
SACH3 = ['很', '高兴', '认识', '也']
ALLW = SACH1 + SACH2 + SACH3
for h in V: V_MEAN[h] = V[h][2]
_da = list(PROPER)
for h in ALLW:
    _da.append(h)
    for t in V[h][5] + V[h][6]:
        bad = kiem(t, 3)   # ví dụ lấy từ PPT vàng của cô (chỉ dùng từ Bài 1–2)
        if bad: print('!! ví dụ vượt từ đã học:', h, t, bad)


def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=z(py), vi=z(vi), a=M + a + '.mp3')


K1 = [L('王一飞', '请问，你叫什么名字？', 'Qǐngwèn, nǐ jiào shénme míngzi?', 'Xin hỏi, em tên là gì?', 'k1-1'),
      L('陈天中', '我叫陈天中。', 'Wǒ jiào Chén Tiānzhōng.', 'Em tên là Trần Thiên Trung ạ.', 'k1-2')]
K2 = [L('陈天中', '你好，安妮！', 'Nǐ hǎo, Ānní!', 'Chào Annie!', 'k2-1'),
      L('白家月', ['你好，陈天中！', '我不是安妮，我是白家月。'], ['Nǐ hǎo, Chén Tiānzhōng!', 'Wǒ bú shì Ānní, wǒ shì Bái Jiāyuè.'],
        ['Chào Trần Thiên Trung!', 'Mình không phải là Annie, mình là Bạch Gia Nguyệt.'], 'k2-2'),
      L('陈天中', '对不起！', 'Duìbuqǐ!', 'Xin lỗi bạn!', 'k2-3'),
      L('白家月', '没关系！', 'Méi guānxi!', 'Không sao đâu!', 'k2-4')]
K3 = [L('李文', '你好！我叫李文。', 'Nǐ hǎo! Wǒ jiào Lǐ Wén.', 'Chào bạn! Mình tên là Lý Văn.', 'k3-1'),
      L('白家月', '你好！我叫白家月。', 'Nǐ hǎo! Wǒ jiào Bái Jiāyuè.', 'Xin chào! Mình tên là Bạch Gia Nguyệt.', 'k3-2'),
      L('李文', '很高兴认识你。', 'Hěn gāoxìng rènshi nǐ.', 'Rất vui được làm quen với bạn.', 'k3-3'),
      L('白家月', '认识你我也很高兴。', 'Rènshi nǐ wǒ yě hěn gāoxìng.', 'Mình cũng rất vui được làm quen với bạn.', 'k3-4')]
BK1 = ('在教室里', 'Vương Nhất Phi đang làm quen với học sinh trong lớp học.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在校园里', 'Trần Thiên Trung nhận nhầm Bạch Gia Nguyệt khi chào hỏi trong sân trường.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在校园里', 'Lý Văn và Bạch Gia Nguyệt lần đầu gặp nhau trong sân trường.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
for l in K1 + K2 + K3:
    for z in l['zh']:
        b = kiem(z, 3)
        if b: print('!! bài khóa', z, b)


# ================= slide riêng của bài (chép từ Bài 5/6) =================
# ================= slide riêng của bài =================
def mixruns(t, sz, c=INK):
    out = []
    for part in re.split(r'([一-鿿……，。？！、“”]+)', t):
        if part: out.append(run(part, sz, c, 'KaiTi' if re.search(r'[一-鿿]', part) else 'Calibri'))
    return out


def vd_slide(title, rows):
    """Ngữ pháp bước 1 — ví dụ dẫn dắt: câu + pinyin hiện sẵn, trọng điểm tô đỏ; bấm hiện nghĩa từng câu."""
    s = base(title, 'yf')
    instr(s, '看一看', 'Đọc và quan sát các ví dụ.')
    n = len(rows); top = 27.0; step = (88.0 - top) / n
    for k, (zh, hl, vi) in enumerate(rows):
        y = top + k * step
        sz = fit_sz(zh, 36.0, 57.0, 24)
        e, pys = sent(s, 7.4, y + step / 2 - 3.2, 57.0, zh, sz=sz, hl=hl, hlc=RED, pysz=19.0)
        v = T(65.0, y + step / 2 - 3.2, 31.0, Y(sz * 1.3), vi, 19.0, BROWN, 'Calibri', 'r', hid=True, n='Nghĩa')
        s['els'].append(v); s['steps'].append(show(v['id']))
        if k < n - 1: s['els'].append(LINE(4.5, y + step - 0.6, 91.0))
    return s


def hoi_slide(title, qs):
    """Ngữ pháp bước 2 — giáo viên đặt câu hỏi để học viên tự tìm quy luật (không đáp án)."""
    s = base(title, 'yf')
    instr(s, '想一想', 'Trả lời câu hỏi để tự tìm ra quy luật.')
    s['els'].append(IMG(M + 'nv-yaoyao.webp', 2.0, 30.0, 21.0, 62.0, valign='b', n='YAOYAO'))
    n = len(qs); step = min(17.0, 62.0 / n)
    for k, q in enumerate(qs):
        y = 28.0 + k * step
        b = BOX(25.0, y, 70.5, step - 3.0, '#ffffff', GOLD, 0.3, hid=True, n='Câu hỏi')
        t = T(27.0, y, 67.0, step - 3.0, [[run(f'{k + 1}.  ', 25.0, GOLD, 'Calibri', b=1)] + mixruns(q, 25.0)], hid=True, n='Câu hỏi chữ')
        s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id']))
    return s


def ngu_phap(name, vd_rows, qs):
    q = f'Ngữ pháp · {name} · Em phát hiện gì?'
    if len(q) > 38: q = f'{name} · Em phát hiện gì?'
    return [vd_slide(f'Ngữ pháp · {name} · Ví dụ', vd_rows), hoi_slide(q, qs)]


def mr_slide(title, img, rows, note=None):
    """Mở rộng ngay sau từ: ảnh bên trái, mỗi dòng (chữ, pinyin, nghĩa, ví dụ) bấm hiện lần lượt."""
    s = base(title, 'sc')
    s['els'].append(IMG(M + img, 4.5, 20.0, 34.0, 62.0, n='Ảnh'))
    y = 20.5; rh = min(16.0, 64.0 / len(rows))
    for h, p, m, ex in rows:
        s['els'] += [BOX(41.0, y, 55.0, rh - 2.0, CREAM, '#e6d3a6', 0.15, n='Khung ' + h)]
        t = T(42.5, y, 53.0, rh - 2.0, [[run(h, 34.0, INK, 'KaiTi'), run('  ' + p, 20.0, BROWN2, 'Calibri'), run('  ' + m, 20.0, INK, 'Calibri')],
                                         [run(ex, 22.0, GOLD, 'KaiTi')]], hid=True, n='Từ ' + h)
        s['els'].append(t); s['steps'].append(show(t['id'])); y += rh
    if note: s['els'].append(T(4.5, 84.0, 91.5, 6.0, note, 18, BROWN, 'Calibri', 'ctr', n='Ghi chú'))
    return s


def grid_slide(title, cells, cols, note=None, zsz=34.0):
    """Lưới từ (tháng, thứ): chữ Hán + pinyin hiện sẵn, bấm hiện nghĩa tiếng Việt."""
    s = base(title, 'sc')
    rows_ = (len(cells) + cols - 1) // cols; G = 1.6
    W = (91.0 - (cols - 1) * G) / cols; H = min(19.0, (66.0 - (rows_ - 1) * G) / rows_)
    ids = []
    for k, (zh, py, vi) in enumerate(cells):
        r, c = divmod(k, cols); x = 4.5 + c * (W + G); y = 19.0 + r * (H + G)
        s['els'].append(BOX(x, y, W, H, CREAM if (r + c) % 2 == 0 else '#ffffff', '#e6d3a6', 0.12, n='Ô ' + zh))
        s['els'].append(T(x, y + 0.6, W, H * 0.28, [[run(py, 18.0, BROWN2, 'Calibri')]], al='ctr', wrap=False, n='Pinyin'))
        s['els'].append(T(x, y + H * 0.28, W, H * 0.42, [[run(zh, fit_sz(zh, zsz, W - 1.5, 20), INK, 'KaiTi')]], al='ctr', wrap=False, n='Chữ'))
        v = T(x, y + H * 0.70, W, H * 0.28, [[run(vi, 17.0, BROWN, 'Calibri')]], al='ctr', hid=True, wrap=False, n='Nghĩa')
        s['els'].append(v); ids.append(v['id'])
    s['steps'] = [show(*ids)]
    if note:
        b = BOX(4.5, 86.0, 91.0, 7.0, LGOLD, None, 0.3, hid=True, n='Ghi nhớ')
        t = T(6.0, 86.0, 88.0, 7.0, [[run(x, 22.0, BROWN2, 'KaiTi' if re.search('[一-鿿]', x) else 'Calibri') for x in re.split(r'(\S*[一-鿿]\S*)', note) if x]], al='ctr', hid=True)
        s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id']))
    return s


def audio_btn(s, audio, label='SBT'):
    """nút loa góc phải trên (âm SBT), bấm phát"""
    s['els'].append({'id': 'au_sbt', 'n': 'Audio SBT', 'x': 84.5, 'y': 4.4, 'w': 4.0, 'h': 7.1, 'img': M + 'loa.webp', 'audio': audio})
    s['els'].append(T(89.1, 4.4, 10.0, 7.1, [[run(label, 20.0, BROWN, 'Calibri', b=1)]], n='Nhãn SBT'))
    s.setdefault('trg', {})['au_sbt'] = [{'id': 'au_sbt', 'a': 'play'}]


def nghe_btn(s, audio):
    b = copy.deepcopy([e for e in B1[55]['els'] if e['n'] == 'Nghe bài khóa'][0]); b['id'] = 'ngbk'; b['audio'] = audio
    s['els'].append(b); s.setdefault('trg', {})['ngbk'] = [{'id': 'ngbk', 'a': 'play'}]


def bien_dieu(title, rule_zh, rows, q, rule, audio):
    """语音: biến điệu 不/一 — mỗi dòng: chữ + phiên âm gốc (hiện sẵn) → phiên âm đọc thật (bấm hiện); câu hỏi + quy tắc bấm hiện."""
    s = base(title, 'sc', tabs=False)
    s['els'].append(T(4.5, 16.5, 91.0, 7.0, [[run(rule_zh, 24.0, BROWN2, 'KaiTi')]], n='Đề'))
    n = len(rows); top = 25.5; rh = min(11.5, 47.0 / n)
    for k, (zh, a, b) in enumerate(rows):
        y = top + k * rh
        s['els'].append(T(7.0, y, 16.0, rh, [[run(zh, 36.0, INK, 'KaiTi')]], wrap=False, n='Chữ'))
        s['els'].append(T(23.0, y, 24.0, rh, [[run(a, 27.0, INK, 'Calibri')]], wrap=False, n='Gốc'))
        e = T(47.0, y, 26.0, rh, [[run('→ ', 24.0, BROWN, 'Calibri'), run(b, 28.0, RED, 'Calibri', b=1)]], hid=True, wrap=False, n='Đọc thật')
        s['els'].append(e); s['steps'].append(show(e['id']))
    s['els'].append(LINE(4.5, 74.0, 91.0))
    qq = T(4.5, 75.0, 91.0, 6.5, [[run('?  ', 22.0, GOLD, 'Calibri', b=1), run(q, 21.0, INK, 'Calibri')]], hid=True, n='Câu hỏi')
    b = BOX(4.5, 82.5, 91.0, 9.0, LGOLD, None, 0.3, hid=True, n='Quy tắc')
    t = T(6.0, 82.5, 88.0, 9.0, [mixruns(rule, 22.0, BROWN2)], al='ctr', hid=True, n='Quy tắc chữ')
    s['els'] += [qq, b, t]; s['steps'] += [show(qq['id']), show(b['id'], t['id'])]
    audio_btn(s, audio)
    return s


def khoanh_slide(title, de_zh, de_vi, pairs, audio):
    """听读练 1: mỗi câu hai âm tiết, bấm vào âm tiết để khoanh (không đáp án sẵn — cô cho lớp nghe rồi khoanh)."""
    s = base(title, 'sc', tabs=False)
    s['els'].append(T(5.25, 17.3, 90.0, 7.3, [[run('1  ', 26.0, BROWN2, 'Calibri', b=1), run(de_zh, 26.0, INK, 'KaiTi', b=1)]], n='Đề'))
    s['els'].append(T(8.6, 24.7, 86.3, 6.0, [[run(de_vi, 20.0, BROWN, 'Calibri', i=1)]], n='Đề Việt'))
    trg = s.setdefault('trg', {})
    for k, (a, b) in enumerate(pairs):
        r, c = divmod(k, 4); x = 3.0 + c * 24.0; y = 36.7 + r * 22.0
        s['els'].append(T(x, y, 3.6, 12.0, [[run(f'({k + 1})', 20.0, BROWN, 'Calibri')]], n='Số'))
        for j, syl in enumerate((a, b)):
            xx = x + 3.8 + j * 10.2
            ov = {'id': nid('o'), 'n': 'Khoanh', 'x': xx - 0.15, 'y': y + 0.93, 'w': 9.675, 'h': 10.133, 'g': 'ellipse',
                  'ln': {'c': GOLD, 'w': 0.5555555555555556, 'd': None}, 'hid': 1}
            tt = T(xx, y, 9.375, 12.0, [[run(syl, 30.0, INK, 'Calibri')]], al='ctr', wrap=False, n='Âm tiết')
            tt['trg'] = 1
            s['els'] += [ov, tt]; trg[tt['id']] = [{'id': ov['id'], 'a': 'show'}]
    audio_btn(s, audio)
    return s


def doc_list(title, so, de_zh, de_vi, items, audio):
    """听读练 2–3: danh sách âm tiết (đã ghi biến điệu) — nghe, đọc theo."""
    s = base(title, 'sc', tabs=False)
    s['els'].append(T(5.25, 17.3, 90.0, 7.3, [[run(f'{so}  ', 26.0, BROWN2, 'Calibri', b=1), run(de_zh, 26.0, INK, 'KaiTi', b=1)]], n='Đề'))
    s['els'].append(T(8.6, 24.7, 86.3, 6.0, [[run(de_vi, 20.0, BROWN, 'Calibri', i=1)]], n='Đề Việt'))
    for k, (py, zh) in enumerate(items):
        r, c = divmod(k, 2); x = 8.0 + c * 45.0; y = 34.0 + r * 13.5
        s['els'].append(BOX(x, y, 41.0, 11.5, CREAM if (r + c) % 2 == 0 else '#ffffff', '#e6d3a6', 0.2, n='Ô'))
        s['els'].append(T(x + 1.5, y, 38.0, 11.5, [[run(f'({k + 1})  ', 22.0, BROWN, 'Calibri'), run(py, 32.0, INK, 'Calibri'),
                                                    run('   ' + zh, 26.0, GOLD, 'KaiTi')]], wrap=False, n='Âm tiết'))
    audio_btn(s, audio)
    return s


def cover_hsk1(so_zh, ten_zh, ten_vi):
    s = cover(B1, so_zh, ten_zh, ten_vi)
    for e in s['els']:
        if e['n'] == 'Tên sách': set_text(e, '新HSK教程')
        elif e['n'] == 'Tên tập': set_text(e, '一级 · HSK 1')
        elif e['n'] == 'Tên sách tiếng Việt': set_text(e, 'Giáo trình New HSK 1')
    return s

def fill_multi(title, label, ins, opts, items, grammar=False):
    """Điền từ nhiều chỗ trống: items = [[chữ, đáp án, chữ, đáp án, chữ…]]; đáp án hiện trong chỗ trống theo cú bấm (mỗi câu một bấm)."""
    s = base(title, 'sc', tabs=False)
    instr(s, label, ins)
    x = 6.8
    for k, o in enumerate(opts):
        lab = f'{"ABCDEFG"[k]}  {o}'; w = X(tw(lab, 27.0) + 26)
        s['els'] += [BOX(x, 27.6, w, 8.2, CREAM, GOLD, 0.5, n='Lựa chọn'), T(x, 27.6, w, 8.2, [[run(lab, 27.0, GOLD, 'KaiTi')]], al='ctr')]
        x += w + 1.8
    nl = sum(1 + segs.count('|') for segs in items); top = 39.5; step = min(12.5, (93.0 - top) / nl); sz = 32.0
    y = top - step
    for k, segs in enumerate(items):
        y += step
        s['els'].append(T(6.8, y, 5.3, 9.0, f'{k + 1}.', sz, GOLD, 'Calibri', n='Số'))
        xa = 12.1; ids = []
        for j, t in enumerate(segs):
            if t == '|': y += step; xa = 12.1; continue  # xuống dòng (ở vị trí chữ)
            if j % 2 == 0:
                if t: s['els'].append(T(xa, y, X(tw(t, sz)) + 0.4, 9.0, [[run(t, sz, INK, 'KaiTi')]], wrap=False)); xa += X(tw(t, sz)) + 0.4
            else:
                bw = max(X(tw(t, sz)) + 3.0, 7.0)
                s['els'].append(LINE(xa, y + 7.7, bw, BROWN, 'Chỗ trống'))
                e = T(xa, y, bw, 9.0, [[run(t, sz, RED, 'KaiTi')]], al='ctr', hid=True, wrap=False, n='Đáp án')
                s['els'].append(e); ids.append(e['id']); xa += bw
        s['steps'].append(show(*ids))
    if grammar: corner_label(s)
    return s




def np_(name, rows):
    """Ngữ pháp (cô chốt 21/12/2026): CHỈ slide ví dụ, không slide câu hỏi."""
    return vd_slide(f'Ngữ pháp · {name} · Ví dụ', rows)



def tranh_hoi_thoai(title, label, ins, imgs, lines, ans):
    """Nhìn tranh chọn hội thoại (SBT): 4 tranh A–D ở trên, 4 hội thoại ở dưới; bấm hiện số hội thoại dưới mỗi tranh."""
    s = base(title, 'sc', tabs=False)
    instr(s, label, ins)
    W, G = 21.0, 2.3; x0 = (100 - 4 * W - 3 * G) / 2
    for k, img in enumerate(imgs):
        x = x0 + k * (W + G)
        s['els'].append(BOX(x, 26.5, W, 27.0, '#ffffff', '#e6d3a6', 0.06, n='Khung tranh'))
        s['els'].append(IMG(M + img, x + 0.6, 27.2, W - 1.2, 21.0, n='Tranh ' + 'ABCD'[k]))
        s['els'].append(T(x, 48.0, 7.0, 5.4, 'ABCD'[k], 24.0, GOLD, 'Calibri', 'ctr', b=True, n='Chữ tranh'))
        e = T(x + 7.0, 48.0, W - 7.5, 5.4, [[run('→ ' + str(ans[k]), 24.0, RED, 'Calibri', b=1)]], al='ctr', hid=True, n='Đáp án')
        s['els'].append(e); s['steps'].append(show(e['id']))
    for k, (a, b) in enumerate(lines):
        x = 4.5 + (k % 2) * 46.0; y = 57.0 + (k // 2) * 17.5
        s['els'].append(BOX(x, y, 45.0, 16.0, CREAM, '#e6d3a6', 0.08, n='Khung hội thoại'))
        s['els'].append(T(x + 1.0, y + 0.6, 45.0 - 2, 15.0, [[run(f'{k + 1}.  ', 22.0, GOLD, 'Calibri', b=1), run('A：' + a, 24.0, INK, 'KaiTi')],
                                                         [run('      ', 22.0, INK, 'Calibri'), run('B：' + b, 24.0, INK, 'KaiTi')]], n='Hội thoại'))
    return s


def proper2(h):
    """Tên 3 chữ: chữ chạy xuống hàng dưới bên phải để ô nghĩa đủ rộng."""
    s = proper_slide(h)
    if len(h) != 3: return s
    E = {e['id']: e for e in s['els']}
    x = E['19']['x']; E['19']['w'] = 96.0 - x; E['12']['w'] = 96.0 - E['12']['x']
    E['19']['tx']['p'][0]['runs'][0]['sz'] = fit_sz(V[h][2], 33.0, 96.0 - x - 2, 18)
    gs = [e for e in s['els'] if e['n'].startswith('Bút thuận')]
    for k, g in enumerate(gs): g.update(x=71.0 + k * 8.6, y=36.0, w=8.2, h=14.6)
    return s


def svo_slide(title, rows):
    """Bảng S + V + O chữ to: S và V hiện sẵn, bấm hiện tân ngữ từng dòng."""
    s = base(title, 'yf')
    instr(s, '语序', 'Trật tự cơ bản: Chủ ngữ + Vị ngữ + Tân ngữ. Bấm để hiện tân ngữ.')
    ws = [22.0, 22.0, 38.0]; x0 = (100 - sum(ws)) / 2; y = 27.0
    for j, hd in enumerate(['主语 · Chủ ngữ (S)', '谓语 · Vị ngữ (V)', '宾语 · Tân ngữ (O)']):
        xx = x0 + sum(ws[:j])
        s['els'] += [BOX(xx, y, ws[j], 8.5, LGOLD, '#d9c08a', 0.0, lw=0.1), T(xx, y, ws[j], 8.5, [[run(hd, 19.0, BROWN2, 'Calibri', b=1)]], al='ctr', wrap=False)]
    rh = 13.0
    for i, r in enumerate(rows):
        yy = y + 8.5 + i * rh
        for j, c in enumerate(r):
            xx = x0 + sum(ws[:j])
            s['els'].append(BOX(xx, yy, ws[j], rh, '#ffffff' if i % 2 else CREAM, '#d9c08a', 0.0, lw=0.1))
            e = T(xx, yy, ws[j], rh, [[run(c, 40.0, RED if j == 1 else INK, 'KaiTi')]], al='ctr', hid=(j == 2), wrap=False)
            s['els'].append(e)
            if j == 2: s['steps'].append(show(e['id']))
    return s


out = []
TEN = ('我叫李文', 'Wǒ jiào Lǐ Wén', 'Mình tên là Lý Văn')
out.append(cover_hsk1('第二课', TEN[0], 'Bài 2 · ' + TEN[2]))
out.append(banner(B1, 2, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('我叫李文。', 'Nghe hiểu và dùng tên tiếng Trung để tự giới thiệu'),
                                              ('对不起！——没关系！', 'Xin lỗi bằng “对不起”, đáp lại bằng “没关系”'),
                                              ('我是白家月。', 'Nắm vững trật tự cơ bản của câu: S + V + O'),
                                              ('王一飞 = 王 + 一飞', 'Hiểu cấu trúc họ tên của người Trung Quốc')]))
# 1. ôn tập Bài 1
V_MEAN.update({'老师': 'thầy giáo, cô giáo', '同学': 'bạn học', '谢谢': 'cảm ơn', '再见': 'tạm biệt', '大家': 'mọi người'})
out.append(noi_tu('Ôn tập · 复习 · Nối từ (Bài 1)', [('lǎoshī', '老师'), ('tóngxué', '同学'), ('xièxie', '谢谢'), ('zàijiàn', '再见'), ('dàjiā', '大家')],
                  ['tạm biệt', 'mọi người', 'thầy giáo, cô giáo', 'cảm ơn', 'bạn học'], tab='sc'))
out.append(review_qa('谢谢！', '不客气！', ('hong', 'yaoyao')))
out.append(review_qa('同学们，再见！', '老师，再见！', ('mac', 'yaoyao')))
# 2. khởi động: làm quen nhân vật (danh từ riêng)
out.append(guess([('王一飞', 'Wáng Yīfēi'), ('陈天中', 'Chén Tiānzhōng'), ('安妮', 'Ānní'), ('白家月', 'Bái Jiāyuè'), ('李文', 'Lǐ Wén')],
                 [(3, M + 'av-baijiayue.webp'), (0, M + 'av-wangyifei.webp'), (4, M + 'av-liwen.webp'), (2, M + 'av-anni.webp'), (1, M + 'av-chentianzhong.webp')]))
for e in out[-1]['els']:
    if e['id'] == '20': e['tx']['p'][0]['runs'][0]['t'] = 'Làm quen nhân vật: đoán xem mỗi bạn tên là gì?'
out.append(word_cards_n('Danh từ riêng · 专有名词', PROPER, M + 'tm0.mp3'))
for h in PROPER: out.append(proper2(h))
# 3. BÀI KHÓA 1
out += bk('Bài khóa 1', BK1, K1, ())
out.append(word_cards_n('Từ mới (1)', SACH1, M + 'tm1.mp3'))
for h in SACH1:
    out.append(vocab_slide(h, 'Bài khóa 1 · 生词'))
    if h == '你':
        out.append(mr_slide('Mở rộng · 你 · 您 · 你们', 'h-ni.webp', [('你', 'nǐ', 'bạn (ngang hàng)', '你好！'), ('您', 'nín', 'ngài, thầy, cô (kính trọng)', '老师，您好！'),
                                                               ('你们', 'nǐmen', 'các bạn', '你们好！')], note='Bài 1: 您 lịch sự hơn 你 · 你 + 们 → 你们'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in ['请问', '叫', '什么', '名字', '我']],
                  ['tôi, mình...', 'tên', 'xin hỏi', 'gì, cái gì', 'gọi là, tên là']))
out += flash_slides(SACH1, 'Bài khóa 1', 21)
c1 = choice_slide('听后选择 · Bài khóa 1', '听两遍', 'Nghe hội thoại hai lượt và chọn đáp án đúng.',
                  [('王一飞说：“请问，你叫什么___？”', ['名字', '老师', '学生'], 0, None), ('学生叫___。', ['李文', '陈天中', '白家月'], 1, None)], opt_w=16.0, below=True)
nghe_btn(c1, BK1[3]); out.append(c1)
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, ())
# 4. BÀI KHÓA 2
out += bk('Bài khóa 2', BK2, K2, ())
out.append(word_cards_n('Từ mới (2)', SACH2, M + 'tm2.mp3'))
for h in SACH2:
    out.append(vocab_slide(h, 'Bài khóa 2 · 生词'))
    if h == '不':
        out.append(np_('Biến điệu của “不”', [('不好', ['不'], 'bù hǎo · không tốt'), ('不高兴', ['不'], 'bù gāoxìng · không vui'),
                                             ('不是', ['不'], 'bú shì · không phải'), ('不客气', ['不'], 'bú kèqi · đừng khách sáo')]))
        out.append(boxes('Ngữ pháp · Biến điệu của “不”', '“不” đứng TRƯỚC động từ / tính từ để phủ định. Thanh điệu thay đổi theo âm tiết đứng sau.',
                         [{'h': '不 bù', 'f': 'trước thanh 1, 2, 3', 'm': 'giữ nguyên thanh 4: bù', 'ex': ['不好', '不高兴'], 'hl': ['不']},
                          {'h': '不 bú', 'f': 'trước thanh 4', 'm': 'đổi thành thanh 2: bú', 'ex': ['不是', '不客气'], 'hl': ['不']}],
                         'bù + thanh 4 → bú: 不是 bú shì'))
    if h == '是':
        out.append(np_('Trật tự từ trong câu', [('我叫陈天中。', ['叫'], 'Em tên là Trần Thiên Trung.'), ('我是白家月。', ['是'], 'Mình là Bạch Gia Nguyệt.'),
                                              ('我不是安妮。', ['不是'], 'Mình không phải là Annie.')]))
        out.append(svo_slide('Ngữ pháp · 汉语的基本语序 · S + V + O', [['我', '叫', '陈天中。'], ['我', '是', '白家月。'], ['我', '不是', '安妮。'], ['你', '叫', '什么名字？']]))
        out.append(fill_slide('Ngữ pháp · 大声朗读', '大声朗读', 'Điền từ thích hợp vào chỗ trống, sau đó đọc to cả câu.', ['叫', '是', '不是'],
                              [('你', '叫', '什么名字？'), ('我', '叫', '白家月。'), ('我', '是', '学生。'), ('我', '不是', '安妮。')], grammar=True))
    if h == '没事':
        out.append(mr_slide('Mở rộng · 没关系 = 没事', 'h-meiguanxi.webp', [('没关系', 'méi guānxi', 'không sao', '对不起！——没关系！'),
                                                                     ('没事', 'méishì', 'không sao (khẩu ngữ)', '对不起！——没事，没事！')],
                            note='Khẩu ngữ hay nói “没事” hoặc “没事没事”'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in SACH2], ['không sao', 'là', 'xin lỗi', 'không', 'không sao']))
out += flash_slides(SACH2, 'Bài khóa 2', 22)
c2 = choice_slide('听后选择 · Bài khóa 2', '听两遍', 'Nghe hội thoại hai lượt và chọn đáp án đúng.',
                  [('陈天中说：“你好，___！”', ['安妮', '白家月', '李文'], 0, None), ('白家月说：“我___安妮。”', ['是', '不是', '叫'], 1, None)], opt_w=16.0, below=True)
nghe_btn(c2, BK2[3]); out.append(c2)
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, ())
# 5. BÀI KHÓA 3
out += bk('Bài khóa 3', BK3, K3, ())
out.append(word_cards_n('Từ mới (3)', SACH3, M + 'tm3.mp3'))
for h in SACH3:
    out.append(vocab_slide(h, 'Bài khóa 3 · 生词'))
    if h == '也':
        out.append(np_('Phó từ “也”', [('我也是学生。', ['也'], 'Tôi cũng là học sinh.'), ('认识你我也很高兴。', ['也'], 'Mình cũng rất vui được làm quen với bạn.'),
                                      ('李文是学生，白家月也是学生。', ['也'], 'Lý Văn là học sinh, Bạch Gia Nguyệt cũng là học sinh.')]))
        out.append(right_wrong('Ngữ pháp · Phó từ “也”', '“也” đứng sau chủ ngữ, trước động từ / tính từ; đứng trước “很”.',
                               [('我也是学生。', True, ['也']), ('也我是学生。', False, ['也']), ('我很也高兴。', False, ['也'])], 'S + 也 + V · S + 也 + 很 + tính từ'))
out.append(boxes('Mở rộng · 中国人的姓名', 'Họ tên người Trung Quốc = 姓 (họ) + 名 (tên). Họ đứng trước, tên đứng sau.',
                 [{'h': '姓 xìng', 'f': 'Họ — đứng trước', 'm': '王 · 陈 · 白 · 李', 'ex': ['王一飞', '陈天中'], 'hl': ['王', '陈']},
                  {'h': '名 míng', 'f': 'Tên — đứng sau', 'm': '一飞 · 天中 · 家月 · 文', 'ex': ['白家月', '李文'], 'hl': ['家月', '文']}],
                 'Người Việt cũng vậy: Nguyễn Văn An → 阮文安 Ruǎn Wén’ān', tab='sc'))
out.append(grid_slide('Mở rộng · Họ người Việt bằng tiếng Trung', [('阮', 'Ruǎn', 'Nguyễn'), ('陈', 'Chén', 'Trần'), ('黎', 'Lí', 'Lê'), ('范', 'Fàn', 'Phạm'),
                                                              ('黄', 'Huáng', 'Hoàng / Huỳnh'), ('潘', 'Pān', 'Phan'), ('武', 'Wǔ', 'Vũ / Võ'), ('吴', 'Wú', 'Ngô')], 4,
                      note='Em họ gì? Tên tiếng Trung của em là gì?', zsz=40.0))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in ['很', '高兴', '认识', '也', '名字']], ['cũng', 'tên', 'rất', 'quen, làm quen', 'vui, vui vẻ']))
out += flash_slides(SACH3, 'Bài khóa 3', 23)
c3 = choice_slide('听后选择 · Bài khóa 3', '听两遍', 'Nghe hội thoại hai lượt và chọn đáp án đúng.',
                  [('李文很高兴认识___。', ['安妮', '白家月', '王一飞'], 1, None), ('白家月___很高兴。', ['也', '不', '是'], 0, None)], opt_w=16.0, below=True)
nghe_btn(c3, BK3[3]); out.append(c3)
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, ())
# 6. LUYỆN TẬP (sách Bài 2 không có 选词填空/看图说话 → bài tập của PPT vàng + SBT)
out.append(fill_multi('Bài tập tổng hợp · 综合练习', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['什么', '不', '对不起', '认识', '也'],
                      [['请问，你叫', '什么', '名字？'], ['我', '不', '是安妮，我是白家月。'], ['A：', '对不起', '！　B：没关系！'], ['很高兴', '认识', '你。'],
                       ['认识你我', '也', '很高兴。']]))
out.append(tranh_hoi_thoai('Bài tập tổng hợp · 综合练习', '看图选对话', 'Nhìn tranh, chọn hội thoại đúng (bấm để xem đáp án).',
                           ['sbt-1.webp', 'sbt-2.webp', 'sbt-3.webp', 'sbt-4.webp'],
                           [('老师，再见！', '再见！'), ('对不起。', '没关系。'), ('很高兴认识你。', '认识你我也很高兴。'), ('大家好，我叫白家月。', '白家月，你好。')], [3, 1, 4, 2]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hỏi và trả lời bằng tên thật của mình:',
                      'Hỏi tên nhau:', '请问，你叫什么名字？——我叫……。', 'Xin hỏi, bạn tên là gì? — Mình tên là …'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hội thoại với nhau bằng tên thật:',
                      'Gọi nhầm tên → xin lỗi (对不起！) → đáp (没关系！/ 没事！):', '你好，……！——我不是……，我是……。', 'Chào … ! — Mình không phải …, mình là …'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, tự giới thiệu bằng tên thật:',
                      'Làm quen:', '你好！我叫……。很高兴认识你。——认识你我也很高兴。', 'Chào bạn! Mình tên là … Rất vui được làm quen. — Mình cũng rất vui.'))
MR1 = [L('王一飞', '你好！请问，你叫什么名字？', 'Nǐ hǎo! Qǐngwèn, nǐ jiào shénme míngzi?', 'Chào em! Xin hỏi, em tên là gì?', 't1-1'),
      L('安妮', '老师，您好！我叫安妮。', 'Lǎoshī, nín hǎo! Wǒ jiào Ānní.', 'Em chào cô ạ! Em tên là Annie.', 't1-2'),
      L('王一飞', '你好，安妮！很高兴认识你。', 'Nǐ hǎo, Ānní! Hěn gāoxìng rènshi nǐ.', 'Chào Annie! Rất vui được làm quen với em.', 't1-3'),
      L('安妮', '认识您，我也很高兴。', 'Rènshi nín, wǒ yě hěn gāoxìng.', 'Em cũng rất vui được làm quen với cô.', 't1-4')]
MR2 = [L('王一飞', '你好，白家月！', 'Nǐ hǎo, Bái Jiāyuè!', 'Chào Bạch Gia Nguyệt!', 't2-1'),
      L('李文', '老师，我不是白家月，我是李文。', 'Lǎoshī, wǒ bú shì Bái Jiāyuè, wǒ shì Lǐ Wén.', 'Thưa cô, em không phải Bạch Gia Nguyệt, em là Lý Văn.', 't2-2'),
      L('王一飞', '对不起！', 'Duìbuqǐ!', 'Cô xin lỗi!', 't2-3'),
      L('李文', '没关系！没事，没事！', 'Méi guānxi! Méishì, méishì!', 'Không sao ạ! Không sao đâu cô!', 't2-4')]
out += bk('Hội thoại mở rộng (1)', ('拓展对话', 'Cô Vương làm quen với Annie.', M + 'nhom-k1.webp', M + "t1-all.mp3"), MR1, ())
out += bk('Hội thoại mở rộng (2)', ('拓展对话', 'Cô Vương gọi nhầm tên Lý Văn.', M + 'nhom-k1.webp', M + "t2-all.mp3"), MR2, ())
TALK = [('老师好！同学们好！', 'Em chào cô! Chào các bạn!'), ('我叫阮文安。', 'Mình tên là Nguyễn Văn An.'), ('我是学生，我不是老师。', 'Mình là học sinh, mình không phải giáo viên.'),
        ('王一飞是老师。', 'Vương Nhất Phi là cô giáo.'), ('陈天中是学生，安妮也是学生。', 'Trần Thiên Trung là học sinh, Annie cũng là học sinh.'),
        ('很高兴认识你们！', 'Rất vui được làm quen với các bạn!'), ('认识你们，我也很高兴。', 'Được làm quen với các bạn, mình cũng rất vui.'), ('谢谢大家！', 'Cảm ơn mọi người!')]
TALK[6] = ('同学们，我们再见！', 'Các bạn ơi, chúng ta tạm biệt nhé!')
for k in range(2):
    out.append(speak_slide(f'Luyện nói · 自我介绍 ({k + 1}/2)', 'Bài nói mẫu', 'Tự giới thiệu bản thân với cả lớp (thay tên của em).',
                           TALK[k * 4:(k + 1) * 4], box_title='自我介绍 · Tự giới thiệu', rh=12.4, y0=26.0, zsz=30))
for zh, _ in TALK:
    bad = kiem(zh.replace('阮文安', ''), 3)
    if bad: print('!! bài nói mẫu vượt từ đã học:', zh, bad)
out.append(fill_multi('Ngữ pháp · 语法 · 不 · 也 · 很', '选词填空', 'Chọn 不, 也 hoặc 很 điền vào chỗ trống.', ['不', '也', '很'],
                      [['我', '不', '是老师，我是学生。'], ['安妮是学生，李文', '也', '是学生。'], ['认识你我', '很', '高兴。'], ['我', '也', '很高兴。']], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['名字', '老师', '什么', '叫'], '老师叫什么名字？', 'Cô giáo tên là gì?'),
                                                   (['安妮', '不是', '我'], '我不是安妮。', 'Mình không phải là Annie.'),
                                                   (['很', '我', '高兴', '也'], '我也很高兴。', 'Mình cũng rất vui.'),
                                                   (['请问', '你', '什么', '叫', '名字'], '请问，你叫什么名字？', 'Xin hỏi, bạn tên là gì?')]))
out.append(bo_thu([('请', '讠 + 青', '→ qǐng'), ('认', '讠 + 人', '→ rèn'), ('你', '亻 + 尔', '→ nǐ'), ('什', '亻 + 十', '→ shén')],
                  '讠  亻', 'yánzìpáng · dānrénpáng', 'Các chữ có 讠 / 亻 liên quan đến gì?', '讠: lời nói (请, 认, 识, 谢) · 亻: con người (你, 什, 们)'))
out.append(tap_viet([('叫', 'jiào', '叫什么', '我叫李文。'), ('我', 'wǒ', '我们', '我是学生。'), ('是', 'shì', '不是', '我不是老师。'), ('也', 'yě', '也是', '我也很高兴。')]))
out.append(tong_ket(SACH1 + SACH2, SACH3, [('S + V + O', '我叫陈天中。我是白家月。'), ('不 bù → bú (trước thanh 4)', '我不是安妮。'),
                                         ('S + 也 + (很) + V / tính từ', '认识你我也很高兴。')], 'Bài khóa 1–2', 'Bài khóa 3', ' · '.join(PROPER)))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (1/2)', SACH1 + SACH2[:2], 1))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (2/2)', SACH2[2:] + SACH3, 9))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Làm SBT Bài 2, chụp ảnh nộp Google Classroom',
                       '3.  Quay video tự giới thiệu (tên, là học sinh, rất vui được làm quen)', '☆ Bài tập khuyến khích',
                       '1.  Chơi các trò ở gian Du Nghệ Uyển', '2.  Hỏi tên tiếng Trung của 3 bạn trong lớp']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 3'))
print('MISS pinyin:', sorted(MISS))
finish(out)
