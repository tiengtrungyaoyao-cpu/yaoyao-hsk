"""HSK 1 · Bài 3 · 我是中国人 — Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py, HSK 1 có phiên âm ví dụ).
Theo PPT VÀNG của cô (Bài_3_我是中国人.pptx: ảnh, thứ tự, ví dụ) + sách tr.010–016 (PDF 26–32), quy định 21/12/2026:
KHÔNG slide ngữ âm (bỏ slide 4 绕口令, 9–15 của PPT); ngữ pháp = ví dụ → giải thích; 选词填空, 描述图片, 完成对话 y nguyên sách; không Đến lượt bạn;
trò chơi 12 câu của PPT (slide 87–98) → Lôi Đài. Ví dụ không dùng từ đứng SAU trong bài (câu PPT nào vượt thì thay). Mở rộng theo chủ đề: 家庭成员, 国家 (PPT slide 83–86).
Chạy: python3 tools/chuan_bi_hsk1_bai3.py && python3 tools/dung_slides_hsk1_bai3.py"""
import os
os.environ['YY_KEY'] = '3'
os.environ['YY_BOOK_DIR'] = 'content/hsk-1'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk1 import kiem
NO_PY = False
LEX.update({
 '请问': 'qǐngwèn', '叫': 'jiào', '名字': 'míngzi', '什么名字': 'shénme míngzi', '不是': 'bú shì', '是的': 'shì de', '也': 'yě', '也是': 'yě shì', '认识': 'rènshi', '认识你们': 'rènshi nǐmen',
 '王一飞': 'Wáng Yīfēi', '一飞': 'Yīfēi', '陈天中': 'Chén Tiānzhōng', '安妮': 'Ānnī', '白家月': 'Bái Jiāyuè', '李文': 'Lǐ Wén', '王老师': 'Wáng lǎoshī', '王一雪': 'Wáng Yīxuě',
 '你好': 'nǐ hǎo', '您好': 'nín hǎo', '您': 'nín', '大家好': 'dàjiā hǎo', '中国': 'Zhōngguó', '法国': 'Fǎguó', '泰国': 'Tàiguó', '越南': 'Yuènán', '中文': 'Zhōngwén',
 '人': 'rén', '这': 'zhè', '谁': 'shéi', '女朋友': 'nǚpéngyou', '哪': 'nǎ', '国': 'guó', '哪国人': 'nǎ guó rén', '喂': 'wèi', '工作': 'gōngzuò', '对': 'duì', '不太': 'bú tài', '不忙': 'bù máng',
 '她们': 'tāmen', '阮文安': "Ruǎn Wén'ān", '他': 'tā', '不高兴': 'bù gāoxìng', '朋友': 'péngyou', '不': 'bù', '谢谢': 'xièxie', '没关系': 'méi guānxi', '对不起': 'duìbuqǐ', '你们': 'nǐmen', '再见': 'zàijiàn',
})
REVIEW_TITLE = 'Ôn tập · 复习 Bài 1–2'

PROPER = ['中国', '法国', '中文', '泰国']
V = {
 '中国': ('Zhōngguó', 'dt. riêng', 'Trung Quốc', 'zhongguo', [('丨', 'Bộ cổn: nét sổ (中)'), ('囗', 'Bộ vi: vây quanh (国)')], [], [], 'h-zhongguo.webp'),
 '法国': ('Fǎguó', 'dt. riêng', 'nước Pháp', 'faguo', [('氵', 'Bộ thủy: nước (法)'), ('囗', 'Bộ vi: vây quanh (国)')], [], [], 'h-faguo.webp'),
 '中文': ('Zhōngwén', 'dt. riêng', 'tiếng Trung', 'zhongwen', [('丨', 'Bộ cổn: nét sổ (中)'), ('文', 'Bộ văn: chữ viết')], [], [], 'h-zhongwen.webp'),
 '泰国': ('Tàiguó', 'dt. riêng', 'Thái Lan', 'taiguo', [('氺', 'Bộ thủy: nước (泰)'), ('囗', 'Bộ vi: vây quanh (国)')], [], [], 'h-taiguo.webp'),
 '人': ('rén', 'dt.', 'người', 'ren', [('人', 'Bộ nhân: người'), ('丿', 'nét phẩy')], ['中国人', '法国人'], ['我是中国人。', '白家月是法国人。'], 'h-ren.webp'),
 '的': ('de', 'trợ.', 'của', 'de', [('白', 'Bộ bạch: trắng'), ('勺', 'Bộ chước: cái muôi')], ['我的老师'], ['我的中文老师是中国人。', '王老师是我的中文老师。'], 'h-de.webp'),
 '这': ('zhè', 'đt.', 'này, đây', 'zhe', [('辶', 'Bộ sước: bước đi'), ('文', 'wén: chữ văn')], ['这是'], ['这是王老师。', '这是我的中文老师。'], 'h-zhe.webp'),
 '谁': ('shéi', 'đt.', 'ai', 'shei', [('讠', 'Bộ ngôn: lời nói'), ('隹', 'Bộ chuy: chim')], ['谁的'], ['这是谁？', '谁是你的老师？'], 'h-shei.webp'),
 '女朋友': ('nǚpéngyou', 'dt.', 'bạn gái', 'nvpengyou', [('女', 'Bộ nữ: phụ nữ'), ('月', 'Bộ nguyệt: trăng (朋)')], ['我女朋友'], ['这是我女朋友。', '谁是你女朋友？'], 'h-nvpengyou.webp'),
 '哪': ('nǎ', 'đt.', 'nào', 'na', [('口', 'Bộ khẩu: miệng'), ('那', 'nà (gợi âm)')], ['哪国人'], ['你是哪国人？', '你女朋友是哪国人？'], 'h-na.webp'),
 '国': ('guó', 'dt.', 'nước, quốc gia', 'guo', [('囗', 'Bộ vi: vây quanh'), ('玉', 'Bộ ngọc: ngọc')], ['中国', '哪国'], ['你是哪国人？', '我是中国人。'], 'h-guo.webp'),
 '她': ('tā', 'đt.', 'cô ấy, chị ấy', 'ta', [('女', 'Bộ nữ: phụ nữ'), ('也', 'yě: cũng')], ['她们'], ['她是中文老师。', '她也是泰国人。'], 'h-ta.webp'),
 '喂': ('wèi', 'ct.', 'a lô', 'wei', [('口', 'Bộ khẩu: miệng'), ('畏', 'wèi (gợi âm)')], ['喂，你好！'], ['喂，一飞！', '喂，你是谁？'], 'h-wei.webp'),
 '姐姐': ('jiějie', 'dt.', 'chị gái', 'jiejie', [('女', 'Bộ nữ: phụ nữ'), ('且', 'qiě (gợi âm)')], ['我姐姐'], ['姐姐，你好！', '她是我姐姐。'], 'h-jiejie.webp'),
 '工作': ('gōngzuò', 'dt.', 'công việc', 'gongzuo', [('工', 'Bộ công: người thợ'), ('亻', 'Bộ nhân đứng: người (作)')], ['我的工作'], ['这是我的工作。', '姐姐的工作很好。'], 'h-gongzuo.webp'),
 '还': ('hái', 'phó.', 'vẫn, còn', 'hai', [('辶', 'Bộ sước: bước đi'), ('不', 'bù: không')], ['还是学生'], ['我还是学生。', '姐姐还不高兴。'], 'h-hai.webp'),
 '忙': ('máng', 'tt.', 'bận, bận rộn', 'mang', [('忄', 'Bộ tâm đứng: tim'), ('亡', 'wáng (gợi âm)')], ['很忙', '不忙'], ['我很忙。', '姐姐工作还很忙。'], 'h-mang.webp'),
 '吗': ('ma', 'trợ.', '… không? (hỏi)', 'ma', [('口', 'Bộ khẩu: miệng'), ('马', 'Bộ mã: ngựa (âm mǎ)')], ['忙吗？'], ['你工作忙吗？', '你是中国人吗？'], 'h-ma.webp'),
 '对': ('duì', 'tt.', 'đúng', 'dui', [('又', 'Bộ hựu: lại'), ('寸', 'Bộ thốn: tấc')], ['不对'], ['对，还很忙。', '对，我是中国人。'], 'h-dui.webp'),
 '太': ('tài', 'phó.', 'quá, lắm', 'tai', [('大', 'Bộ đại: to lớn'), ('丶', 'Bộ chủ: nét chấm')], ['不太忙'], ['我不太忙。', '姐姐工作不太忙。'], 'h-tai.webp'),
 '我们': ('wǒmen', 'đt.', 'chúng tôi, chúng ta', 'women', [('戈', 'Bộ qua: cây giáo (我)'), ('亻', 'Bộ nhân đứng: người (们)')], ['我们老师'], ['我们是同学。', '我们工作不太忙。'], 'h-women.webp'),
 '想': ('xiǎng', 'đgt.', 'nhớ', 'xiang', [('心', 'Bộ tâm: trái tim'), ('相', 'xiāng (gợi âm)')], ['很想你'], ['我们很想你。', '我也想你们。'], 'h-xiang.webp'),
}
SACH1 = ['人', '的']; SACH2 = ['这', '谁', '女朋友', '哪', '国', '她']; SACH3 = ['喂', '姐姐', '工作', '还', '忙', '吗', '对', '太', '我们', '想']
ALLW = SACH1 + SACH2 + SACH3
for h in V: V_MEAN[h] = V[h][2]
for i, h in enumerate(ALLW):
    for t in V[h][5] + V[h][6]:
        bad = kiem(t, 3, PROPER + ALLW[:i + 1] + (['国'] if h == '哪' else []))
        if bad: print('!! ví dụ vượt từ đã học:', h, t, bad)


def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=z(py), vi=z(vi), a=M + a + '.mp3')


K1 = [L('李文', '我是中国人。', 'Wǒ shì Zhōngguó rén.', 'Mình là người Trung Quốc.', 'k1-1'),
      L('白家月', ['我是法国人。我的中文老师', '也是中国人。'], ['Wǒ shì Fǎguó rén. Wǒ de Zhōngwén lǎoshī', 'yě shì Zhōngguó rén.'],
        ['Mình là người Pháp. Giáo viên tiếng Trung', 'của mình cũng là người Trung Quốc.'], 'k1-2')]
K2 = [L('安妮', '这是谁？', 'Zhè shì shéi?', 'Đây là ai vậy?', 'k2-1'),
      L('陈天中', '这是我女朋友。', 'Zhè shì wǒ nǚpéngyou.', 'Đây là bạn gái mình.', 'k2-2'),
      L('安妮', '你女朋友是哪国人？', 'Nǐ nǚpéngyou shì nǎ guó rén?', 'Bạn gái của bạn là người nước nào?', 'k2-3'),
      L('陈天中', '她也是泰国人。', 'Tā yě shì Tàiguó rén.', 'Cô ấy cũng là người Thái Lan.', 'k2-4')]
K3 = [L('王一雪', '喂，一飞！', 'Wèi, Yīfēi!', 'A lô, Nhất Phi à!', 'k3-1'),
      L('王一飞', '姐姐！', 'Jiějie!', 'Vâng, chị!', 'k3-2'),
      L('王一雪', '你工作还忙吗？', 'Nǐ gōngzuò hái máng ma?', 'Công việc của em vẫn bận à?', 'k3-3'),
      L('王一飞', ['对，还很忙。', '你也很忙吗？'], ['Duì, hái hěn máng.', 'Nǐ yě hěn máng ma?'], ['Vâng, vẫn rất bận.', 'Chị cũng bận lắm phải không?'], 'k3-4'),
      L('王一雪', ['我不太忙。', '我们很想你。'], ['Wǒ bú tài máng.', 'Wǒmen hěn xiǎng nǐ.'], ['Chị không bận lắm.', 'Mọi người rất nhớ em.'], 'k3-5'),
      L('王一飞', '我也想你们。', 'Wǒ yě xiǎng nǐmen.', 'Em cũng nhớ mọi người.', 'k3-6')]
BK1 = ('在校园里', 'Lý Văn và Bạch Gia Nguyệt trò chuyện trong sân trường.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在教室里', 'Sau giờ học, Annie đang xem ảnh trong điện thoại của Trần Thiên Trung.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在家里', 'Vương Nhất Tuyết gọi video cho Vương Nhất Phi.', M + 'nhom-k3.webp', M + 'k3-all.mp3')

out = []
TEN = ('我是中国人', 'Wǒ shì Zhōngguó rén', 'Mình là người Trung Quốc')
out.append(cover_hsk1('第三课', TEN[0], 'Bài 3 · ' + TEN[2]))
out.append(banner(B1, 3, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('我是中国人。', 'Câu chữ “是”: nói ai / cái gì là gì'), ('我的中文老师', 'Trợ từ kết cấu “的”: quan hệ sở hữu'),
                                              ('你工作忙吗？', 'Câu hỏi có … không dùng “吗”'), ('你是哪国人？', 'Hỏi và nói về quốc tịch')]))
# 1. ôn tập
V_MEAN.update({'请问': 'xin hỏi', '名字': 'tên', '高兴': 'vui, vui vẻ', '认识': 'quen, làm quen', '同学': 'bạn học'})
out.append(noi_tu('Ôn tập · 复习 · Nối từ (Bài 1–2)', [('qǐngwèn', '请问'), ('míngzi', '名字'), ('tóngxué', '同学'), ('gāoxìng', '高兴'), ('rènshi', '认识')],
                  ['bạn học', 'quen, làm quen', 'xin hỏi', 'tên', 'vui, vui vẻ'], tab='sc'))
out.append(review_qa('请问，你叫什么名字？', '我叫……。', ('hong', 'yaoyao')))
out.append(review_qa('很高兴认识你。', '认识你我也很高兴。', ('mac', 'yaoyao')))
# 2. khởi động
out.append(guess([('中国', 'Zhōngguó'), ('法国', 'Fǎguó'), ('中文', 'Zhōngwén'), ('泰国', 'Tàiguó')],
                 [(2, M + 'h-zhongwen.webp'), (0, M + 'h-zhongguo.webp'), (3, M + 'h-taiguo.webp'), (1, M + 'h-faguo.webp')]))
out.append(word_cards_n('Danh từ riêng · 专有名词', PROPER, M + 'tm0.mp3'))
for h in PROPER: out.append(proper_slide(h))
# 3. bài khóa 1
out += bk('Bài khóa 1', BK1, K1, ())
out.append(word_cards_n('Từ mới (1)', SACH1, M + 'tm1.mp3'))
for h in SACH1:
    out.append(vocab_slide(h, 'Bài khóa 1 · 生词'))
    if h == '人':
        out.append(mr_slide('Mở rộng · Tên nước + 人', 'h-guo.webp', [('中国人', 'Zhōngguó rén', 'người Trung Quốc', '李文是中国人。'), ('法国人', 'Fǎguó rén', 'người Pháp', '白家月是法国人。'),
                                                               ('泰国人', 'Tàiguó rén', 'người Thái Lan', '陈天中是泰国人。'), ('越南人', 'Yuènán rén', 'người Việt Nam', '我是越南人。')], note='Tên nước + 人 → người nước nào'))
out.append(np_('Câu chữ “是”', [('我是法国人。', ['是'], 'Mình là người Pháp.'), ('她是中文老师。', ['是'], 'Cô ấy là giáo viên tiếng Trung.'), ('我老师不是法国人。', ['不是'], 'Cô giáo mình không phải người Pháp.')]))
out.append(boxes('Ngữ pháp · “是”字句', 'Câu chữ “是” nói ai / cái gì LÀ gì.',
                 [{'h': '是 shì', 'f': 'A 是 B', 'm': 'A là B', 'ex': ['我是中国人。', '她是中文老师。'], 'hl': ['是']},
                  {'h': '不是 bú shì', 'f': 'A 不是 B', 'm': 'A không phải là B', 'ex': ['我不是法国人。', '她不是学生。'], 'hl': ['不是']}],
                 '“是” không đứng trước tính từ:　✗ 我是高兴。　✓ 我很高兴。'))
out.append(np_('Trợ từ “的”', [('白家月的中文老师', ['的'], 'giáo viên tiếng Trung của Bạch Gia Nguyệt'), ('你的名字', ['的'], 'tên của bạn'), ('我的中文老师也是中国人。', ['的'], 'Cô giáo tiếng Trung của mình cũng là người Trung Quốc.')]))
out.append(boxes('Ngữ pháp · 结构助词“的”', 'Người / vật sở hữu + 的 + danh từ (ngược với tiếng Việt).',
                 [{'h': '的 de', 'f': 'A + 的 + N', 'm': 'Giữ 的: sau tên người, trước đồ vật', 'ex': ['白家月的老师', '你的名字'], 'hl': ['的']},
                  {'h': '(的)', 'f': 'Đại từ + người thân / người quen', 'm': 'Có thể bỏ 的', 'ex': ['我老师', '你同学'], 'hl': ['我', '你']}],
                 '我(的)老师 = cô giáo của tôi　·　✗ 老师的我'))
out.append(fill_multi('Ngữ pháp · 大声朗读 · 完成对话', '完成对话', 'Hoàn thành hội thoại (theo sách), rồi đọc to.', [],
                      [['A：这是我', '老师', '。', '|', 'B：老师，您好！'], ['李　文：请问，你', '老师', '叫什么名字？', '|', '白家月：我', '老师', '叫王一飞。']], grammar=True))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in ['人', '的', '中国', '法国', '中文']], ['của', 'nước Pháp', 'người', 'tiếng Trung', 'Trung Quốc']))
out += flash_slides(PROPER[:3] + SACH1, 'Bài khóa 1', 31)
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.', [('李文是哪国人？', '李文是中国人。'), ('白家月是中国人吗？', '不是，她是法国人。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, ())
# 4. bài khóa 2
out += bk('Bài khóa 2', BK2, K2, ())
out.append(word_cards_n('Từ mới (2)', SACH2, M + 'tm2.mp3'))
for h in SACH2:
    out.append(vocab_slide(h, 'Bài khóa 2 · 生词'))
    if h == '谁':
        out.append(mr_slide('Mở rộng · 谁 · 谁的', 'h-shei.webp', [('谁', 'shéi / shuí', 'ai', '这是谁？'), ('谁的', 'shéi de', 'của ai', '这是谁的名字？')], note='“谁” cũng có thể đọc là “shuí”'))
    if h == '国':
        out.append(mr_slide('Mở rộng · 哪国人？', 'h-guo.webp', [('哪国', 'nǎ guó', 'nước nào', '泰国、法国……你是哪国人？'), ('哪国人', 'nǎ guó rén', 'người nước nào', '你女朋友是哪国人？')],
                            note='Hỏi: 你是哪国人？　Trả lời: 我是 + tên nước + 人。'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ['谁', '女朋友', '哪', '她', '这']], ['nào', 'này, đây', 'ai', 'bạn gái', 'cô ấy, chị ấy']))
out += flash_slides(SACH2, 'Bài khóa 2', 32)
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.', [('这是谁的女朋友？', '这是陈天中的女朋友。'), ('陈天中的女朋友是哪国人？', '她是泰国人。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, ())
# 5. bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', SACH3, M + 'tm3.mp3'))
for h in SACH3:
    out.append(vocab_slide(h, 'Bài khóa 3 · 生词'))
    if h == '吗':
        out.append(np_('Câu hỏi dùng “吗”', [('你也很忙吗？', ['吗'], 'Bạn cũng bận lắm à?'), ('你是他的中文老师吗？', ['吗'], 'Bạn là giáo viên tiếng Trung của anh ấy à?'), ('你有姐姐吗？', ['吗'], 'Bạn có chị gái không? (有 yǒu: có)')]))
        out.append(boxes('Ngữ pháp · 用“吗”的是非问句', 'Câu trần thuật + 吗？ → câu hỏi “… không? / … phải không?”. Trật tự câu giữ nguyên.',
                         [{'h': '……吗？', 'f': 'S + V / tính từ + 吗？', 'm': 'Thêm 吗 vào cuối câu', 'ex': ['你忙吗？', '你是学生吗？'], 'hl': ['吗']},
                          {'h': 'Trả lời', 'f': '✓ / ✗', 'm': 'Lặp lại động từ, tính từ', 'ex': ['我很忙。', '我不是学生。'], 'hl': ['很', '不是']}],
                         'Câu đã có 谁, 哪, 什么 thì KHÔNG thêm 吗:　✗ 你是哪国人吗？'))
    if h == '太':
        out.append(mr_slide('Mở rộng · 不 · 不太 · 很', 'h-mang.webp', [('很忙', 'hěn máng', 'rất bận', '姐姐工作很忙。'), ('不太忙', 'bú tài máng', 'không bận lắm', '我不太忙。'), ('不忙', 'bù máng', 'không bận', '我工作不忙。')]))
    if h == '我们':
        out.append(mr_slide('Mở rộng · Đại từ + 们', 'h-women.webp', [('我们', 'wǒmen', 'chúng tôi, chúng ta', '我们是同学。'), ('你们', 'nǐmen', 'các bạn', '你们是哪国人？'), ('她们', 'tāmen', 'các cô ấy', '她们是法国人。')]))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in ['姐姐', '工作', '忙', '对', '想']], ['đúng', 'bận, bận rộn', 'nhớ', 'chị gái', 'công việc']))
out += flash_slides(SACH3, 'Bài khóa 3', 33)
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.', [('王一雪是王一飞的谁？', '她是王一飞的姐姐。'), ('王一飞工作还忙吗？', '对，她工作还很忙。'), ('王一雪忙吗？', '她不太忙。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))
# 6. luyện tập
out.append(fill_multi('Bài tập tổng hợp · 综合练习', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['哪', '吗', '谁', '中国人', '想'],
                      [['你工作忙', '吗', '？'], ['我很', '想', '你们。'], ['白家月：你是', '哪', '国人？　李文：我是', '中国人', '。'], ['白家月：她是', '谁', '？　安妮：她是陈天中的女朋友。']]))
out.append(pic_fill_ngang('Bài tập tổng hợp · 综合练习', '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh.',
                          [('mt-1.webp', '他', '是', '陈天中，是泰国人，', '|', '他', '女朋友', '也', '是', '泰国人。'), ('mt-2.webp', '王一飞是', '我的', '中文老师，', '|', '她', '工作', '很', '忙', '。')]))
out.append(tranh_hoi_thoai('Bài tập tổng hợp · 综合练习', '看图选对话', 'Nhìn tranh, chọn hội thoại đúng (bấm để xem đáp án).', ['sbt-1.webp', 'sbt-2.webp', 'sbt-3.webp', 'sbt-4.webp'],
                           [('我是法国人。', '我也是法国人。'), ('这是我女朋友。', '你好，很高兴认识你。'), ('王老师是你的中文老师吗？', '是的。'), ('喂，你工作忙吗？', '我工作不忙。')], [3, 4, 1, 2]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hội thoại theo tình huống thực tế của mình:', 'Nói về quốc tịch của em và cô giáo:',
                      '我是越南人。我的中文老师也是越南人。', 'Mình là người Việt Nam. Cô giáo tiếng Trung của mình cũng là người Việt Nam.'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, nhìn hình cô đưa ra, hỏi đáp theo mẫu bài khóa:', 'Hỏi: đây là ai, là người nước nào?',
                      '这是谁？——这是……。她是……人。', 'Đây là ai? — Đây là … Cô ấy là người …'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Hai người một nhóm, hỏi thăm công việc của nhau:', 'Hỏi và trả lời bằng 很 / 不太 / 不:',
                      '你工作忙吗？——我工作不太忙。', 'Công việc của bạn bận không? — Công việc của mình không bận lắm.'))
TALK = [('大家好！我叫阮文安。', 'Chào mọi người! Mình tên là Nguyễn Văn An.'), ('我是越南人，我是学生。', 'Mình là người Việt Nam, mình là học sinh.'),
        ('这是我的中文老师，王老师。', 'Đây là cô giáo tiếng Trung của mình, cô Vương.'), ('王老师是中国人。', 'Cô Vương là người Trung Quốc.'),
        ('她工作很忙。', 'Công việc của cô rất bận.'), ('这是白家月，她是我同学。', 'Đây là Bạch Gia Nguyệt, bạn ấy là bạn học của mình.'),
        ('白家月是法国人。', 'Bạch Gia Nguyệt là người Pháp.'), ('她的中文老师也是王老师。', 'Cô giáo tiếng Trung của bạn ấy cũng là cô Vương.'),
        ('这是我姐姐。', 'Đây là chị gái mình.'), ('姐姐工作不太忙。', 'Công việc của chị không bận lắm.'), ('我很想她。', 'Mình rất nhớ chị.'), ('认识你们，我很高兴！', 'Được làm quen với các bạn, mình rất vui!')]
for k in range(3):
    out.append(speak_slide(f'Luyện nói · 课堂活动 ({k + 1}/3)', 'Bài nói mẫu', 'Nhóm 3–4 người: giới thiệu bản thân và các bạn, rồi trình bày trước lớp.', TALK[k * 4:(k + 1) * 4],
                           box_title='介绍朋友 · Giới thiệu bản thân và bạn bè', rh=12.4, y0=26.0, zsz=30))
for zh, _ in TALK:
    b = kiem(re.sub('阮文安|越南', '', zh), 4)
    if b: print('!! bài nói mẫu:', zh, b)
out.append(fill_multi('Ngữ pháp · 语法 · 是 · 的 · 吗 · 谁', '选词填空', 'Chọn 是, 的, 吗 hoặc 谁 điền vào chỗ trống.', ['是', '的', '吗', '谁'],
                      [['她', '是', '我姐姐。'], ['这是陈天中', '的', '女朋友。'], ['A：这是', '谁', '？　B：这是我同学。'], ['A：你是中国人', '吗', '？　B：不是，我是法国人。']], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['哪', '是', '国人', '你'], '你是哪国人？', 'Bạn là người nước nào?'), (['的', '这', '中文老师', '我', '是'], '这是我的中文老师。', 'Đây là cô giáo tiếng Trung của mình.'),
                                                   (['吗', '还', '你', '忙', '工作'], '你工作还忙吗？', 'Công việc của bạn vẫn bận à?'), (['不太', '我', '忙', '工作'], '我工作不太忙。', 'Công việc của mình không bận lắm.')]))
out.append(bo_thu([('她', '女 + 也', '→ tā'), ('姐', '女 + 且', '→ jiě'), ('吗', '口 + 马', '→ ma'), ('喂', '口 + 畏', '→ wèi')], '女  口', 'nǚzìpáng · kǒuzìpáng',
                  'Các chữ có 女 / 口 liên quan đến gì?', '女: phụ nữ (她, 姐, 好, 妮) · 口: miệng, lời nói (吗, 喂, 哪, 叫)'))
out.append(tap_viet([('人', 'rén', '中国人', '我是中国人。'), ('国', 'guó', '哪国', '你是哪国人？'), ('她', 'tā', '她们', '她是我姐姐。'), ('忙', 'máng', '很忙', '我工作不太忙。')]))
g = lambda n: f'gd-{n}.webp'; c = lambda n: f'co-{n}.webp'
out.append(ext_grid('Từ vựng mở rộng · 家庭成员 (1)', [('爷爷', 'yéye', 'ông nội', g('yeye')), ('奶奶', 'nǎinai', 'bà nội', g('nainai')), ('爸爸', 'bàba', 'bố', g('baba')),
                                                 ('外公', 'wàigōng', 'ông ngoại', g('waigong')), ('外婆', 'wàipó', 'bà ngoại', g('waipo')), ('妈妈', 'māma', 'mẹ', g('mama'))]))
out.append(ext_grid('Từ vựng mở rộng · 家庭成员 (2)', [('哥哥', 'gēge', 'anh trai', g('gege')), ('弟弟', 'dìdi', 'em trai', g('didi')), ('儿子', 'érzi', 'con trai', g('erzi')),
                                                 ('姐姐', 'jiějie', 'chị gái', g('jiejie')), ('妹妹', 'mèimei', 'em gái', g('meimei')), ('女儿', "nǚ'ér", 'con gái', g('nver'))]))
out.append(ext_grid('Từ vựng mở rộng · 国家 (1)', [('中国', 'Zhōngguó', 'Trung Quốc', c('zhongguo')), ('越南', 'Yuènán', 'Việt Nam', c('yuenan')), ('美国', 'Měiguó', 'Mỹ', c('meiguo')),
                                             ('英国', 'Yīngguó', 'Anh', c('yingguo')), ('日本', 'Rìběn', 'Nhật Bản', c('riben')), ('韩国', 'Hánguó', 'Hàn Quốc', c('hanguo'))]))
out.append(ext_grid('Từ vựng mở rộng · 国家 (2)', [('法国', 'Fǎguó', 'Pháp', c('faguo')), ('德国', 'Déguó', 'Đức', c('deguo')), ('俄罗斯', 'Éluósī', 'Nga', c('eluosi')),
                                             ('泰国', 'Tàiguó', 'Thái Lan', c('taiguo')), ('新加坡', 'Xīnjiāpō', 'Singapore', c('xinjiapo')), ('澳大利亚', 'Àodàlìyà', 'Úc', c('aodaliya'))]))
out.append(tong_ket(SACH1 + SACH2, SACH3, [('A 是 B · A 不是 B', '我是中国人。'), ('A + 的 + N', '我的中文老师是中国人。'), ('……吗？', '你工作还忙吗？')], 'Bài khóa 1–2', 'Bài khóa 3', ' · '.join(PROPER)))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (1/2)', PROPER + SACH1 + SACH2, 1))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (2/2)', SACH3, 13))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Làm SBT Bài 3, chụp ảnh nộp Google Classroom',
                       '3.  Quay video giới thiệu bản thân và một người bạn (tên, người nước nào)', '☆ Bài tập khuyến khích', '1.  Chơi các trò ở gian Du Nghệ Uyển', '2.  Học thuộc tên 6 nước bằng tiếng Trung']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 4'))
print('MISS pinyin:', sorted(MISS))
finish(out)
