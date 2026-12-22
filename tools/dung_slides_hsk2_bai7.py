"""HSK 2 · Bài 7 · 他篮球打得很好 — dựng Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py).
Chưa có PPT vàng của cô → theo sách (tr.056–063) + PPT bản cam NXB (thứ tự từ, ảnh, ví dụ); bộ thủ, tập viết, mở rộng từ theo SBT tr.061–062.
Quy định 21/12/2026: ngữ pháp = slide VÍ DỤ → slide giải thích (không slide câu hỏi); 选词填空, 看图说话, 完成对话 y nguyên sách; không Đến lượt bạn;
không phiên âm ở ví dụ/bài luyện tập; từ mở rộng liên quan đặt ngay sau từ; ôn tập trộn Bài 5–6.
Bốn danh từ môn thể thao (跑步 篮球 游泳 足球) đã làm quen ở 热身 1 nên ví dụ của 打/踢 được dùng 篮球/足球.
Chạy: python3 tools/chuan_bi_hsk2_bai7.py && python3 tools/dung_slides_hsk2_bai7.py"""
import os
os.environ['YY_KEY'] = '7'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk2 import kiem
REVIEW_TITLE = 'Ôn tập · 复习 Bài 5–6'

V = {
 '从': ('cóng', 'giới.', 'từ', 'cong', [('人', 'Bộ nhân: người'), ('人', 'hai người nối nhau')], ['从北京来'],
       ['他昨天从北京回来了。', '你是从哪儿来的？'], 'h-cong.webp'),
 '往': ('wǎng', 'giới/đgt.', 'hướng tới, về phía', 'wang', [('彳', 'Bộ xích: bước đi'), ('主', 'zhǔ (phần phải)')], ['往前走', '往外看'],
       ['往前走，学校就在前边。', '往外看，那是谁？'], 'h-wang.webp'),
 '跑': ('pǎo', 'đgt.', 'chạy', 'pao', [('⻊', 'Bộ túc: chân'), ('包', 'bāo (gợi âm)')], ['往外跑', '跑回家'],
       ['孩子们高兴地往外跑。', '下雨了，我们快跑吧！'], 'h-pao.webp'),
 '打': ('dǎ', 'đgt.', 'đánh, chơi (thể thao)', 'da', [('扌', 'Bộ thủ: tay'), ('丁', 'dīng (phần phải)')], ['打篮球'],
       ['我很喜欢打篮球。', '你想和我一起打篮球吗？'], 'h-da.webp'),
 '篮球': ('lánqiú', 'dt.', 'bóng rổ', 'lanqiu', [('⺮', 'Bộ trúc: tre (篮)'), ('王', 'Bộ ngọc (球)')], ['一个篮球'],
         ['走，我们一起去打篮球吧！', '这个篮球是我哥哥的。'], 'h-lanqiu.webp'),
 '运动': ('yùndòng', 'dt./đgt.', 'thể thao, vận động', 'yundong', [('辶', 'Bộ sước: bước đi (运)'), ('力', 'Bộ lực: sức (动)')], ['喜欢运动', '去运动'],
         ['你喜欢什么运动？', '爸爸每天早上都去运动。'], 'h-yundong.webp'),
 '踢': ('tī', 'đgt.', 'đá', 'ti', [('⻊', 'Bộ túc: chân'), ('易', 'yì (phần phải)')], ['踢足球'],
       ['我还喜欢踢足球。', '请不要踢桌子。'], 'h-ti.webp'),
 '足球': ('zúqiú', 'dt.', 'bóng đá', 'zuqiu', [('足', 'Bộ túc: chân'), ('王', 'Bộ ngọc (球)')], [],
         ['你喜欢足球吗？'], 'h-zuqiu.webp'),
 '球': ('qiú', 'dt.', 'quả bóng', 'qiu', [('王', 'Bộ ngọc'), ('求', 'qiú (gợi âm)')], ['打球'],
       ['这个球是谁的？', '下课后我们去打球吧。'], 'h-qiu.webp'),
 '得': ('de', 'trợ.', 'trợ từ nối bổ ngữ', 'de', [('彳', 'Bộ xích: bước đi'), ('日', 'Bộ nhật: mặt trời')], ['跑得很快', '踢得不错'],
       ['哥哥跑得很快。', '他踢得很好。'], 'nv-yaoyao.webp'),
 '跑步': ('pǎo bù', 'đgt.', 'chạy bộ', 'paobu', [('⻊', 'Bộ túc: chân (跑)'), ('止', 'Bộ chỉ: dừng (步)')], ['去跑步'],
         ['姐姐喜欢跑步。', '我每天早上都在学校跑步。'], 'h-paobu.webp'),
 '游泳': ('yóu yǒng', 'đgt.', 'bơi, bơi lội', 'youyong', [('氵', 'Bộ thủy: nước'), ('永', 'yǒng (gợi âm)')], ['学游泳'],
         ['今天很热，我想去游泳。', '你喜欢游泳吗？'], 'h-youyong.webp'),
 '游': ('yóu', 'đgt.', 'bơi', 'you', [('氵', 'Bộ thủy: nước'), ('子', 'Bộ tử: con')], ['游得很快'],
       ['小鱼在水里游。', '他游得不快。'], 'h-you.webp'),
 '爱好': ('àihào', 'dt./đgt.', 'sở thích', 'aihao', [('友', 'yǒu: bạn (phần dưới 爱)'), ('女', 'Bộ nữ: phụ nữ (好)')], ['我的爱好'],
         ['你的爱好是什么？', '我的爱好是旅游。'], 'h-aihao.webp'),
 '开始': ('kāishǐ', 'đgt./dt.', 'bắt đầu', 'kaishi', [('廾', 'Bộ củng: hai tay (开)'), ('女', 'Bộ nữ: phụ nữ (始)')], ['开始上课'],
         ['他每天九点开始工作。', '从今天开始，我要学游泳。'], 'h-kaishi.webp'),
}
TM1 = ['从', '往', '跑', '打', '篮球']; TM2 = ['运动', '踢', '足球', '球', '得']; TM3 = ['跑步', '游泳', '游']; TM4 = ['爱好', '开始']
ALLW = TM1 + ['运动', '足球', '球', '踢', '得'] + TM3 + TM4
for i, h in enumerate(ALLW):  # ví dụ không vượt từ đã học
    for z in V[h][5] + V[h][6]:
        bad = kiem(z, 7, ALLW[:i + 1] + ['篮球', '足球', '跑步', '游泳'])
        if bad: print('!! ví dụ vượt từ:', h, z, bad)

def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=z(py), vi=z(vi), a=M + a + '.mp3')
K1 = [L('陈天中', ['安妮，你是什么时候', '从北京回来的？'], ['Ānnī, nǐ shì shénme shíhou', 'cóng Běijīng huílai de?'], ['Annie, bạn từ Bắc Kinh về', 'khi nào vậy?'], 'k1-1'),
      L('安妮', ['昨天下午。天中，你怎么', '一下课就往外跑？'], ['Zuótiān xiàwǔ. Tiānzhōng, nǐ zěnme', 'yí xiàkè jiù wǎng wài pǎo?'], ['Chiều hôm qua. Thiên Trung, sao vừa', 'tan học bạn đã chạy ra ngoài vậy?'], 'k1-2'),
      L('陈天中', ['我跟同学说好了，', '一起去打篮球。'], ['Wǒ gēn tóngxué shuōhǎo le,', 'yìqǐ qù dǎ lánqiú.'], ['Mình hẹn với các bạn rồi,', 'cùng đi chơi bóng rổ.'], 'k1-3'),
      L('安妮', '我也想跟你们一起玩。', 'Wǒ yě xiǎng gēn nǐmen yìqǐ wán.', 'Mình cũng muốn chơi cùng các bạn.', 'k1-4'),
      L('陈天中', '没问题，走吧。', 'Méi wèntí, zǒu ba.', 'Không vấn đề gì, đi thôi!', 'k1-5')]
K2 = [L('安妮', ['天中，你是不是很', '喜欢打篮球？'], ['Tiānzhōng, nǐ shì bu shì hěn', 'xǐhuan dǎ lánqiú?'], ['Thiên Trung, có phải bạn rất', 'thích chơi bóng rổ không?'], 'k2-1'),
      L('陈天中', '没错。', 'Méi cuò.', 'Đúng vậy.', 'k2-2'),
      L('安妮', '你还喜欢什么运动？', 'Nǐ hái xǐhuan shénme yùndòng?', 'Bạn còn thích môn thể thao nào khác?', 'k2-3'),
      L('陈天中', ['我还喜欢踢足球，', '一到星期天就跟', '朋友们去踢球。'], ['Wǒ hái xǐhuan tī zúqiú,', 'yí dào Xīngqītiān jiù gēn', 'péngyoumen qù tī qiú.'], ['Mình còn thích đá bóng nữa,', 'cứ đến Chủ nhật là đi', 'đá bóng với bạn bè.'], 'k2-4'),
      L('安妮', '你踢得怎么样？', 'Nǐ tī de zěnmeyàng?', 'Bạn đá thế nào?', 'k2-5'),
      L('陈天中', '我踢得还可以。', 'Wǒ tī de hái kěyǐ.', 'Mình đá cũng tàm tạm.', 'k2-6')]
K3 = [L('陈天中', '你篮球打得怎么样？', 'Nǐ lánqiú dǎ de zěnmeyàng?', 'Bạn chơi bóng rổ thế nào?', 'k3-1'),
      L('安妮', '打得还可以。', 'Dǎ de hái kěyǐ.', 'Chơi cũng tàm tạm thôi.', 'k3-2'),
      L('陈天中', ['跑步呢？', '你跑得快不快？'], ['Pǎobù ne?', 'Nǐ pǎo de kuài bu kuài?'], ['Còn chạy bộ thì sao?', 'Bạn chạy có nhanh không?'], 'k3-3'),
      L('安妮', ['我跑得不快，', '也不太喜欢跑步。'], ['Wǒ pǎo de bú kuài,', 'yě bú tài xǐhuan pǎobù.'], ['Mình chạy không nhanh,', 'cũng không thích chạy bộ lắm.'], 'k3-4'),
      L('陈天中', '那你喜欢游泳吗？', 'Nà nǐ xǐhuan yóuyǒng ma?', 'Vậy bạn có thích bơi không?', 'k3-5'),
      L('安妮', ['喜欢，但我游泳', '游得不快。'], ['Xǐhuan, dàn wǒ yóuyǒng', 'yóu de bú kuài.'], ['Thích, nhưng mình bơi', 'không nhanh.'], 'k3-6')]
P4 = [('我的爱好是运动。', 'Sở thích của tôi là thể thao.', M + 'k4-1.mp3'),
      ('从上小学开始，我每天都跟爸爸去运动。', 'Từ khi học tiểu học, ngày nào tôi cũng đi tập thể thao cùng bố.', M + 'k4-2.mp3'),
      ('现在我篮球打得很好，足球踢得不错，游泳游得也很快。', 'Bây giờ tôi chơi bóng rổ rất giỏi, đá bóng khá tốt, bơi cũng rất nhanh.', M + 'k4-3.mp3'),
      ('我一有时间就去运动。', 'Hễ có thời gian là tôi đi chơi thể thao.', M + 'k4-4.mp3')]
BK1 = ('在教室', 'Annie và Trần Thiên Trung trò chuyện trong lớp học.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在校园', 'Annie và Trần Thiên Trung vừa đi vừa trò chuyện trong trường.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在校园', 'Annie và Trần Thiên Trung vừa đi vừa trò chuyện trong trường.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('在房间', 'Trần Thiên Trung viết nhật ký trong phòng.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
out = []
TEN = ('他篮球打得很好', 'Tā lánqiú dǎ de hěn hǎo', 'Bạn ấy chơi bóng rổ rất hay')
out.append(cover_hsk2('第七课', TEN[0], 'Bài 7 · ' + TEN[2]))
out.append(banner(B1, 7, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('一……就……', 'Hai việc nối tiếp nhau: vừa… đã… / hễ… là…'), ('我踢得还可以。', 'Bổ ngữ trạng thái (1): V + 得 + tính từ'),
                                              ('我游泳游得不快。', 'Bổ ngữ trạng thái (2): khi động từ có tân ngữ'), ('你喜欢什么运动？', 'Nói về môn thể thao em thường chơi')]))
# 2. ôn tập (Bài 5–6)
V_MEAN.update({'礼物': 'quà', '准备': 'chuẩn bị', '生日': 'sinh nhật', '画': 'vẽ', '舒服': 'thoải mái'})
out.append(noi_tu('Ôn tập · 复习 Bài 5–6 · Nối từ', [('lǐwù', '礼物'), ('shēngrì', '生日'), ('zhǔnbèi', '准备'), ('huà', '画'), ('shūfu', '舒服')],
                  ['vẽ', 'thoải mái', 'quà', 'chuẩn bị', 'sinh nhật'], tab='sc'))
out.append(review_qa('过生日的时候，你喜欢吃什么？', '我喜欢吃……什么的。', ('hong', 'yaoyao')))
out.append(review_qa('你现在在哪儿？快下来吧！', '我一会儿就……。', ('mac', 'yaoyao')))
# 3. khởi động: 热身 1, 2 của sách
out.append(guess([('跑步', 'pǎobù'), ('篮球', 'lánqiú'), ('游泳', 'yóuyǒng'), ('足球', 'zúqiú')],
                 [(1, M + 'ws-lanqiu.webp'), (0, M + 'ws-paobu.webp'), (2, M + 'ws-youyong.webp'), (3, M + 'ws-zuqiu.webp')]))
out.append(table_slide('Khởi động · 热身 2', '说一说', 'Làm xong các việc sau, em làm gì ngay? (bấm xem gợi ý)', ['', 'Cụm động từ 1', 'Cụm động từ 2'],
                       [('1', '吃完早饭', '去上班'), ('2', '下课', '回家'), ('3', '回家', '做饭')], tab='kw'))

# 4. bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (2,))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
for h in TM1:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '从':
        out.append(mr_slide('Mở rộng · 从……到……', 'h-cong.webp', [('从家到学校', 'cóng jiā dào xuéxiào', 'từ nhà đến trường', '从我家到学校很远。'),
                            ('从八点到十点', 'cóng bā diǎn dào shí diǎn', 'từ 8 đến 10 giờ', '我从八点到十点上课。'), ('从早到晚', 'cóng zǎo dào wǎn', 'từ sáng đến tối', '妈妈从早到晚都很忙。')],
                            note='从 + A + 到 + B'))
    if h == '往':
        out.append(mr_slide('Mở rộng · 往 + phương hướng + V', 'h-wang.webp', [('往前走', 'wǎng qián zǒu', 'đi về phía trước', '你往前走，车站就在那边。'),
                            ('往里走', 'wǎng lǐ zǒu', 'đi vào trong', '往里走就是我们的教室。'), ('往下看', 'wǎng xià kàn', 'nhìn xuống dưới', '你往下看，我在下面呢。')], note='往 + 前 / 后 / 里 / 外 / 上 / 下 + V'))
    if h == '打':
        out.append(mr_slide('Mở rộng · 打 + …', 'h-da.webp', [('打篮球', 'dǎ lánqiú', 'chơi bóng rổ', '我们去打篮球吧。'), ('打电话', 'dǎ diànhuà', 'gọi điện thoại', '我在给妈妈打电话呢。'),
                            ('打车', 'dǎchē', 'gọi / bắt taxi', '下雨了，我们打车回家吧。')], note='打 + 篮球 / 电话 / 车'))
out.append(np_('一……就……', [('你怎么一下课就往外跑？', ['一', '就'], 'Sao vừa tan học bạn đã chạy ra ngoài vậy?'), ('我一到家，妈妈就打来电话了。', ['一', '就'], 'Tôi vừa về đến nhà thì mẹ gọi điện đến.'),
                            ('一到星期六，陈天中就跟同学去打篮球。', ['一', '就'], 'Cứ đến thứ Bảy là Trần Thiên Trung đi chơi bóng rổ với bạn.'),
                            ('他一累就想睡觉。', ['一', '就'], 'Cứ mệt là anh ấy muốn ngủ.')]))
out.append(boxes('Ngữ pháp · 一……就……', 'Hai động tác / hai việc nối liền nhau, việc sau xảy ra ngay sau việc trước.',
                 [{'h': 'Cùng chủ ngữ', 'f': 'S + 一 A 就 B', 'm': 'Vừa A đã B', 'ex': ['他一下课就往外跑。', '我一回家就做饭。'], 'hl': ['一', '就']},
                  {'h': 'Khác chủ ngữ', 'f': 'S₁ + 一 A，S₂ + 就 B', 'm': 'Chủ ngữ 2 đứng trước 就', 'ex': ['我一到家，妈妈就来了。', '你一叫，它就过来。'], 'hl': ['一', '就']},
                  {'h': 'Điều kiện', 'f': 'A: điều kiện → B: kết quả', 'm': 'Hễ A là B', 'ex': ['他一累就想睡觉。', '一有时间就去玩。'], 'hl': ['一', '就']}],
                 'Chủ ngữ luôn đứng TRƯỚC 就：✓ 我一到家，妈妈就打来电话了。　✗ 就妈妈打来电话了'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in TM1], ['bóng rổ', 'chạy', 'từ', 'đánh, chơi (thể thao)', 'hướng tới, về phía']))
out += flash_slides(TM1, 'Bài khóa 1', 71)
out.append(nghe_chon('Bài khóa 1', [('安妮是什么时候回来的？', ['昨天早上', '昨天上午', '昨天下午'], 2), ('安妮想跟陈天中去做什么？', ['去教室', '打篮球', '去北京'], 1)], BK1[3]))
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('陈天中为什么一下课就往外跑？', '因为他跟同学说好了，一起去打篮球。'), ('安妮想去做什么？', '她想跟他们一起去打篮球。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (2,))

# 5. bài khóa 2
out += bk('Bài khóa 2', BK2, K2, (3,))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
for h in ['运动', '足球', '球', '踢', '得']:  # cô chốt 22/12/2026: 足球, 球 giảng trước 踢
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '运动':
        out.append(mr_slide('Mở rộng · 运动', 'h-yundong.webp', [('去运动', 'qù yùndòng', 'đi tập thể thao', '我们一起去运动吧。'), ('做运动', 'zuò yùndòng', 'tập thể dục', '爷爷每天都做运动。'),
                            ('运动运动', 'yùndong yùndong', 'vận động một chút', '别睡了，出去运动运动吧。')], note='去 / 做 + 运动'))
    if h == '踢':
        out.append(mr_slide('Mở rộng · 球', 'h-qiu.webp', [('打球', 'dǎ qiú', 'chơi bóng (bằng tay)', '下课后我们去打球吧。'), ('踢球', 'tī qiú', 'đá bóng (bằng chân)', '他们在外边踢球呢。'),
                            ('看球', 'kàn qiú', 'xem bóng', '我爸爸很爱看球。')], note='打 + 篮球　·　踢 + 足球'))
out.append(np_('Bổ ngữ trạng thái (1)', [('我踢得还可以。', ['得', '还可以'], 'Tôi đá cũng tàm tạm.'), ('他们玩得很高兴。', ['得', '很高兴'], 'Họ chơi rất vui.'), ('白家月跑得不快。', ['得', '不快'], 'Bạch Gia Nguyệt chạy không nhanh.')]))
out.append(vd_slide('Ngữ pháp · Bổ ngữ trạng thái (1) · Câu hỏi', [('你跑得快吗？', ['快吗'], 'Bạn chạy có nhanh không?'), ('他来得早不早？', ['早不早'], 'Anh ấy đến có sớm không?'), ('他们玩得怎么样？', ['怎么样'], 'Họ chơi thế nào?')]))
out.append(boxes('Ngữ pháp · 状态补语 (1)', 'Đứng sau động từ, nói rõ động tác diễn ra NHƯ THẾ NÀO.',
                 [{'h': '肯定 ＋', 'f': 'V + 得 + (很) + Adj', 'm': 'Khẳng định', 'ex': ['他跑得很快。', '他们玩得很高兴。'], 'hl': ['得']},
                  {'h': '否定 －', 'f': 'V + 得 + 不 + Adj', 'm': 'Phủ định: 不 đứng trước tính từ', 'ex': ['他跑得不快。', '我踢得不太好。'], 'hl': ['得', '不']},
                  {'h': '疑问 ？', 'f': 'V + 得 + Adj + 吗？', 'm': 'Adj + 不 + Adj？ / 怎么样？', 'ex': ['他跑得快吗？', '他跑得快不快？'], 'hl': ['得']}],
                 '✓ 他跑得不快。　✗ 他不跑得快。'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in TM2], ['quả bóng', 'thể thao, vận động', 'trợ từ nối bổ ngữ', 'bóng đá', 'đá']))
out += flash_slides(TM2, 'Bài khóa 2', 72)
out.append(nghe_chon('Bài khóa 2', [('星期天陈天中做什么？', ['学中文', '踢足球', '打篮球'], 1), ('星期天陈天中跟谁去玩？', ['李文', '同学们', '朋友们'], 2)], BK2[3]))
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('陈天中喜欢什么运动？', '他喜欢打篮球，还喜欢踢足球。'), ('陈天中踢球踢得怎么样？', '他踢得还可以。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (3,))

# 6. bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
for h in TM3: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(np_('Bổ ngữ trạng thái (2)', [('我游泳游得不快。', ['游泳游得'], 'Tôi bơi không nhanh.'), ('你篮球打得怎么样？', ['篮球打得'], 'Bạn chơi bóng rổ thế nào?'),
                                      ('白家月写汉字写得很好看。', ['写汉字写得'], 'Bạch Gia Nguyệt viết chữ Hán rất đẹp.')]))
out.append(boxes('Ngữ pháp · 状态补语 (2)', 'Khi động từ có tân ngữ hoặc là từ li hợp: 得 phải đứng NGAY SAU động từ.',
                 [{'h': '游泳 → 游', 'f': 'V + O + V + 得 + Adj', 'm': 'Từ li hợp: lặp lại động từ', 'ex': ['我游泳游得不快。', '他跑步跑得很快。'], 'hl': ['游得', '跑得']},
                  {'h': '写汉字写', 'f': 'V + O + V + 得 + Adj', 'm': 'Có tân ngữ: lặp lại động từ', 'ex': ['她写汉字写得很好。', '他打篮球打得不错。'], 'hl': ['写得', '打得']},
                  {'h': '汉字写', 'f': 'O + V + 得 + Adj', 'm': 'Hoặc đưa tân ngữ lên trước', 'ex': ['她汉字写得很好。', '他篮球打得不错。'], 'hl': ['写得', '打得']}],
                 '✗ 他游泳得很快。　✗ 他打篮球得很好。　→　✓ 他篮球打得很好。'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in ['跑步', '运动', '游泳', '踢', '篮球']], ['đá', 'bóng rổ', 'chạy bộ', 'bơi, bơi lội', 'thể thao, vận động']))
out += flash_slides(TM3 + ['篮球', '踢', '往'], 'Bài khóa 3', 73)
out.append(nghe_chon('Bài khóa 3', [('安妮打篮球打得怎么样？', ['很好', '不好', '还可以'], 2), ('安妮喜欢做什么？', ['游泳', '跑步', '踢球'], 0)], BK3[3]))
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('安妮跑步跑得怎么样？', '她跑得不快。'), ('安妮游泳游得怎么样？', '她游泳游得不快。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))

# 7. bài khóa 4 (đoạn văn)
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
for h in TM4:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '开始':
        out.append(mr_slide('Mở rộng · 开始', 'h-kaishi.webp', [('开始上课', 'kāishǐ shàngkè', 'bắt đầu vào học', '我们八点开始上课。'), ('从……开始', 'cóng…… kāishǐ', 'bắt đầu từ…', '从明天开始，我每天跑步。'),
                            ('什么时候开始', 'shénme shíhou kāishǐ', 'bắt đầu khi nào', '电影什么时候开始？')]))
out.append(noi_tu('Bài khóa 4 · Nối từ', [(V[h][0], h) for h in ['爱好', '开始', '从', '足球', '跑']], ['từ', 'bóng đá', 'sở thích', 'chạy', 'bắt đầu']))
out += flash_slides(['爱好', '开始', '运动', '跑步', '得', '打'], 'Ôn từ · Cả bài', 74)
out.append(qa_slide('Bài khóa 4', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?',
                    [('陈天中非常喜欢运动。', '✓ 对。他的爱好是运动。'), ('陈天中游泳游得不快。', '✗ 不对。他游泳游得很快。')], audio=BK4[3]))
out.append(nghe_chon('Bài khóa 4', [('陈天中篮球打得怎么样？', ['很好', '不好', '还可以'], 0), ('陈天中一有时间就做什么？', ['运动', '休息', '跟爸爸出去'], 0)], BK4[3], ins='Nghe bài khóa, chọn đáp án đúng.'))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))

# 8. luyện tập
out.append(fill_multi('Bài tập tổng hợp · 综合练习', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['跑步', '运动', '从', '开始', '游泳'],
                      [['你看过她', '游泳', '吗？游得怎么样？'], ['我们9点', '开始', '上课，你别来晚了。'], ['你', '跑步', '跑得快不快？我想跟你一起去运动。'],
                       ['A：你喜欢什么', '运动', '？　B：足球、篮球什么的都喜欢。'], ['A：你喜欢学中文吗？', '|', 'B：喜欢，我', '从', '8岁就开始学中文了。']]))
out.append(pic_fill_ngang('Bài tập tổng hợp · 综合练习', '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '她喜欢画画，', '画得很好', '。'), ('mt-2.webp', '她', '一', '有时间就', '去游泳', '。'),
                     ('mt-3.webp', '我的', '爱好', '是唱歌，一有时间', '|', '我就去唱歌。'), ('mt-4.webp', '你们', '从', '这里', '往', '前', '|', '走，那边更漂亮。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 陈天中 · B 安妮',
                      'Hai người một nhóm, nói xem tan học xong các em làm gì:', '我一下课就去打篮球。', 'Mình vừa tan học là đi chơi bóng rổ.'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 安妮 · B 陈天中',
                      'Hỏi bạn thích môn thể thao nào, chơi thế nào:', '你足球踢得怎么样？', 'Bạn đá bóng thế nào?'))
out.append(survey_slide('Luyện nói · 课堂活动', '小组调查', 'Nhóm 3 người hỏi nhau, điền bảng rồi báo cáo trước lớp.', ['', '姓名', '喜欢的运动', '星期天做什么', '做得怎么样'],
                        [6.0, 16.0, 23.0, 23.0, 23.0], 2, ['A：天中，你有什么爱好？', 'B：我喜欢打篮球。　……']))
DOAN = [
 ('大家好！今天我想跟大家说说我的爱好。我的爱好是运动。从上小学开始，我就很喜欢跑步。我家前边有一个学校，我每天早上六点起床，一起床就去学校跑步。我跑步跑得不太快，但我觉得很快乐。跑完步，我就回家吃早饭，再去上课。',
  'Chào cả lớp! Hôm nay mình muốn nói với mọi người về sở thích của mình. Sở thích của mình là thể thao. Từ hồi tiểu học mình đã rất thích chạy bộ. Trước nhà mình có một ngôi trường, mỗi sáng mình dậy lúc 6 giờ, vừa ngủ dậy là đến trường chạy bộ. Mình chạy không nhanh lắm nhưng thấy rất vui. Chạy xong mình về nhà ăn sáng rồi đi học.'),
 ('我还喜欢打篮球。下午一下课，我就跟同学们一起去打篮球。我篮球打得还可以，我的朋友小明打得非常好，我们都喜欢跟他一起打。',
  'Mình còn thích chơi bóng rổ. Buổi chiều vừa tan học là mình cùng các bạn đi chơi bóng rổ. Mình chơi cũng tàm tạm, bạn Tiểu Minh của mình chơi cực hay, bọn mình ai cũng thích chơi cùng bạn ấy.'),
 ('一到星期天，我们就去踢足球。踢完球，大家一起去吃面条儿、喝奶茶，高高兴兴地回家。',
  'Cứ đến Chủ nhật, bọn mình đi đá bóng. Đá xong, cả nhóm cùng đi ăn mì, uống trà sữa, rồi vui vẻ về nhà.'),
 ('天气热的时候，我不想跑步，就去游泳。游泳是我哥哥让我学的。我去年还不会游，今年已经游得很快了。',
  'Khi trời nóng, mình không muốn chạy bộ thì đi bơi. Anh trai bảo mình học bơi. Năm ngoái mình còn chưa biết bơi, năm nay đã bơi rất nhanh rồi.'),
 ('因为每天都运动，所以我很少生病，学习的时候也不累。运动让我很快乐，还让我认识了很多新朋友。这就是我的爱好。你们的爱好是什么？你们喜欢什么运动？有时间的时候，我们一起去运动吧！谢谢大家！',
  'Vì ngày nào cũng vận động nên mình rất ít khi ốm, lúc học cũng không mệt. Thể thao làm mình rất vui, còn giúp mình quen được nhiều bạn mới. Đó là sở thích của mình. Sở thích của các bạn là gì? Các bạn thích môn thể thao nào? Khi nào có thời gian, chúng mình cùng đi chơi thể thao nhé! Cảm ơn mọi người!')]
out += bai_noi('我的爱好 · Sở thích của mình', 'Nói về sở thích của em trong 1,5–2 phút.', DOAN)
for zh, _ in DOAN:
    if kiem(zh, 7, None): print('!! bài nói mẫu vượt từ:', kiem(zh, 7, None))
# bài tập ngữ pháp (完成对话 của 小语讲堂, y nguyên sách)
out.append(fill_multi('Ngữ pháp · 语法 · 一……就……', '完成对话', 'Hoàn thành hội thoại (bấm để xem gợi ý).', [],
                      [['A：你今天早点儿回来。　B：好的，我', '一下班', '就回来。'], ['A：我一下飞机，', '她就来接我了', '。', '|', 'B：因为我给她打电话了，让她去接你。'],
                       ['A：你看，小猫', '一看见鱼', '就过来了。', '|', 'B：是啊，因为它爱吃鱼。']], grammar=True))
out.append(fill_multi('Ngữ pháp · 语法 · 状态补语 (1)', '完成对话', 'Hoàn thành hội thoại (bấm để xem gợi ý).', [],
                      [['A：你听，她唱得怎么样？　B：', '她唱得很好', '。'], ['A：妹妹喜欢吃这个菜吗？　B：不太喜欢，她', '吃得不多', '。'],
                       ['A：你昨天晚上', '睡得怎么样', '？（睡）　B：', '我睡得很好', '。']], grammar=True))
out.append(fill_multi('Ngữ pháp · 语法 · 状态补语 (2)', '完成对话', 'Hoàn thành hội thoại (bấm để xem gợi ý).', [],
                      [['A：安妮唱歌唱得好听吗？　B：', '她唱歌唱得很好听', '。'], ['A：你足球踢得', '怎么样', '？　B：', '我足球踢得还可以', '。'],
                       ['A：家月中文说得', '好不好', '？　B：', '她中文说得很好', '。']], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['就', '他', '往外跑', '一下课'], '他一下课就往外跑。', 'Anh ấy vừa tan học đã chạy ra ngoài.'),
                                                   (['得', '篮球', '打', '他', '很好'], '他篮球打得很好。', 'Bạn ấy chơi bóng rổ rất hay.'),
                                                   (['开始', '从', '我要', '今天', '学游泳'], '从今天开始，我要学游泳。', 'Bắt đầu từ hôm nay, tôi sẽ học bơi.'),
                                                   (['游得', '游泳', '不太快', '我'], '我游泳游得不太快。', 'Tôi bơi không nhanh lắm.')]))
# bộ thủ + tập viết (SBT tr.061: 足字旁 ⻊ · 双人旁 彳)
out.append(bo_thu([('跑', '⻊ + 包', '→ pǎo'), ('踢', '⻊ + 易', '→ tī'), ('往', '彳 + 主', '→ wǎng'), ('很', '彳 + 艮', '→ hěn')],
                  '⻊  彳', 'zúzìpáng · shuāngrénpáng', 'Các chữ có ⻊ / 彳 liên quan đến gì?',
                  '⻊ (足字旁): bàn chân — 跑, 踢 · 彳 (双人旁): đi lại, đường đi — 往, 很.'))
out.append(tap_viet([('跑', 'pǎo', '跑步', '他跑步跑得很快。'), ('踢', 'tī', '踢球', '他一到星期天就去踢球。'),
                     ('往', 'wǎng', '往外', '你怎么一下课就往外跑？'), ('很', 'hěn', '很好', '我写汉字写得很好。')]))
# mở rộng từ (字词拓展 SBT tr.062)
out.append(compound_slide('Mở rộng từ · 字词拓展', '“衣服”中的“服”和“老师”中的“师” nghĩa là gì?',
                          [(('鱼', 'yú'), ('肉', 'ròu'), ('鱼肉', 'yúròu', 'thịt cá')), (('运动', 'yùndòng'), ('衣服', 'yīfu'), ('运动服', 'yùndòngfú', 'quần áo thể thao')),
                           (('画', 'huà'), ('老师', 'lǎoshī'), ('画师', 'huàshī', 'hoạ sĩ'))]))
out.append(fill_slide('Mở rộng từ · 字词拓展', '做一做', 'Dùng từ mới vừa học hoàn thành câu.', ['鱼肉', '运动服', '画师'],
                      [('今天吃', '鱼肉', '饺子，好不好？'), ('我认识那个', '画师', '。'), ('这是姐姐新买的', '运动服', '。')]))
# từ vựng mở rộng theo chủ đề: các môn bóng (danh sách + tranh theo PPT Boya Bài 24 slide 20–22 của cô)
out.append(ext_cards('Từ vựng mở rộng · 球类运动 (1)', [('踢足球', 'tī zúqiú', 'đá bóng', 'mr-zuqiu.webp'), ('打篮球', 'dǎ lánqiú', 'chơi bóng rổ', 'mr-lanqiu.webp'),
                                                  ('打羽毛球', 'dǎ yǔmáoqiú', 'chơi cầu lông', 'mr-yumaoqiu.webp'), ('打网球', 'dǎ wǎngqiú', 'chơi quần vợt', 'mr-wangqiu.webp')]))
out.append(ext_cards('Từ vựng mở rộng · 球类运动 (2)', [('打乒乓球', 'dǎ pīngpāngqiú', 'chơi bóng bàn', 'mr-pingpangqiu.webp'), ('打排球', 'dǎ páiqiú', 'chơi bóng chuyền', 'mr-paiqiu.webp'),
                                                  ('打高尔夫球', "dǎ gāo'ěrfūqiú", 'chơi gôn', 'mr-gaoerfuqiu.webp'), ('打匹克球', 'dǎ pǐkèqiú', 'chơi pickleball', 'mr-pikeqiu.webp')]))
out.append(speak_slide('Từ vựng mở rộng · 说一说', 'Câu mẫu', 'Dùng các môn bóng vừa học, hỏi đáp với bạn.',
                       [('你会打羽毛球吗？', 'Bạn biết chơi cầu lông không?'), ('会，但我打得不太好。', 'Biết, nhưng mình chơi không giỏi lắm.'),
                        ('你乒乓球打得怎么样？', 'Bạn chơi bóng bàn thế nào?'), ('打得还可以，我一有时间就去打。', 'Cũng tàm tạm, hễ có thời gian là mình đi chơi.')], rh=13.0, y0=27.0))
# 9. tổng kết, 生词表, BTVN, tạm biệt
out.append(tong_ket(TM1 + TM2, TM3 + TM4, [('一……就……', '你怎么一下课就往外跑？'), ('V + 得 + Adj', '我踢得还可以。'),
                                          ('(V) + O + V + 得 + Adj', '他篮球打得很好。')], 'Phần 1', 'Phần 2', ' '))
out.append(vocab_table('生词表 · Tổng hợp từ vựng', ALLW, 1))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Quay video đọc phân vai một bài khóa của bài 7',
                       '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Viết 5 câu về sở thích của em (dùng 一……就……, V + 得)', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 8'))
finish(out)
