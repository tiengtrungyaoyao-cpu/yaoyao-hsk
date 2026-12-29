"""HSK 2 · Bài 9 · 我去买杯奶茶 — dựng Giảng Đường theo khung tools/hsk2_khung.py + QUY ƯỚC 24/12 và 28/12/2026 (ngữ pháp ngay sau từ của nó).
Chưa có PPT vàng của cô → theo sách (tr.073–082) + PPT bản cam NXB (thứ tự từ, ảnh, ví dụ; 高 giảng trước 个子, 那么 để ví dụ không vượt từ).
Chạy: python3 tools/chuan_bi_hsk2_bai9.py && python3 tools/dung_slides_hsk2_bai9.py && python3 tools/bai_noi.py hsk-2 9"""
import os
os.environ['YY_KEY'] = '9'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk2 import kiem
from bai_noi_du_lieu import NOI
REVIEW_TITLE = 'Ôn tập · 复习 Bài 7–8'

V = {
 '坏': ('huài', 'tt.', 'hỏng; xấu', 'huai', [('土', 'Bộ thổ: đất'), ('不', 'bù')], [], ['我的手机坏了。', '他不是一个坏人。'], 'h-huai.webp'),
 '旁边': ('pángbiān', 'dt.', 'bên cạnh', 'pangbian', [('方', 'fāng (旁)'), ('辶', 'Bộ sước: bước đi (边)')], [], ['医院旁边有一家超市。', '上课的时候，我坐在他旁边。'], 'h-pangbian.webp'),
 '男孩儿': ('nánháir', 'dt.', 'con trai, cậu bé', 'nanhair', [('田', 'tián: ruộng (男)'), ('子', 'Bộ tử: con (孩)')], [], ['那个男孩儿是谁？', '这个男孩儿喜欢踢足球。'], 'h-nanhair.webp'),
 '这样': ('zhèyàng', 'đt.', 'như thế này', 'zheyang', [('辶', 'Bộ sước: bước đi (这)'), ('木', 'Bộ mộc: cây (样)')], [], ['你这样做不对。', '我喜欢这样的裤子。'], 'h-zheyang.webp'),
 '高': ('gāo', 'tt.', 'cao', 'gao', [('亠', 'Bộ đầu'), ('口', 'Bộ khẩu: miệng')], [], ['哥哥比我高。', '旁边那个男孩儿很高。'], 'h-gao.webp'),
 '个子': ('gèzi', 'dt.', 'vóc dáng, chiều cao', 'gezi', [('人', 'Bộ nhân: người (个)'), ('子', 'Bộ tử')], [], ['爸爸的个子很高。', '他个子高，跑得也快。'], 'h-gezi.webp'),
 '那么': ('nàme', 'đt.', 'như thế, đến thế', 'name', [('阝', 'Bộ ấp (那)'), ('丿', 'nét phẩy (么)')], [], ['他的个子那么高啊！', '昨天没有今天那么热。'], 'h-name.webp'),
 '门口': ('ménkǒu', 'dt.', 'cửa ra vào, cổng', 'menkou', [('门', 'Bộ môn: cửa'), ('口', 'Bộ khẩu: miệng')], [], ['学校门口有很多人。', '我在电影院门口等你。'], 'h-menkou.webp'),
 '咖啡': ('kāfēi', 'dt.', 'cà phê', 'kafei', [('口', 'Bộ khẩu: miệng'), ('加', 'jiā (gợi âm)')], [], ['你喝不喝咖啡？', '他每天早上喝一杯咖啡。'], 'h-kafei.webp'),
 '离': ('lí', 'đgt.', 'cách, cách xa', 'li', [('亠', 'Bộ đầu'), ('禸', 'Bộ nhựu')], [], ['学校离这儿远吗？', '咖啡店离我家有点儿远。'], 'h-li.webp'),
 '近': ('jìn', 'tt.', 'gần', 'jin', [('辶', 'Bộ sước: bước đi'), ('斤', 'jīn (gợi âm)')], [], ['公司离我家很近。', '我们找个近点儿的饭馆吧。'], 'h-jin.webp'),
 '走路': ('zǒu lù', 'đgt.', 'đi bộ', 'zoulu', [('走', 'Bộ tẩu: đi'), ('足', 'Bộ túc: chân (路)')], [], ['我每天走路去学校。', '那儿很近，我们走路去吧。'], 'h-zoulu.webp'),
 '周': ('zhōu', 'dt.', 'tuần', 'zhou', [('冂', 'Bộ quynh'), ('吉', 'jí (bên trong)')], [], ['我一周上五天课。', '他每周都去游泳。'], 'h-zhou.webp'),
}
TM1 = ['坏', '旁边', '男孩儿', '这样', '个子', '那么', '高']; GIANG1 = ['坏', '旁边', '男孩儿', '这样', '高', '个子', '那么']
TM2 = ['门口', '咖啡', '离']; TM3 = ['近', '走路']; TM4 = ['周']
ALLW = TM1 + TM2 + TM3 + TM4; GIANG = GIANG1 + TM2 + TM3 + TM4
def soat(z, i=99):
    b = kiem(z, 9, GIANG[:i + 1])
    if b: print('!! vượt từ:', z, b)
for i, h in enumerate(GIANG):
    for z in V[h][6]: soat(z, i)

def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=z(py), vi=z(vi), a=M + a + '.mp3')
W_, Lm = '王一雪', '刘明'
K1 = [L(W_, ['儿子的裤子坏了，', '我们给他买条新的吧。'], ['Érzi de kùzi huài le,', 'wǒmen gěi tā mǎi tiáo xīn de ba.'], ['Quần của con trai hỏng rồi,', 'chúng ta mua cho con cái mới đi.'], 'k1-1'),
      L(Lm, '好啊。', 'Hǎo a.', 'Được đấy.', 'k1-2'),
      L(W_, '你看这条黑色的怎么样？', 'Nǐ kàn zhè tiáo hēisè de zěnmeyàng?', 'Anh xem chiếc màu đen này thế nào?', 'k1-3'),
      L(Lm, '没有你上次买的那条好看。', 'Méiyǒu nǐ shàng cì mǎi de nà tiáo hǎokàn.', 'Không đẹp bằng chiếc em mua lần trước.', 'k1-4'),
      L(W_, ['旁边那个男孩儿就穿了', '这样的裤子，', '我觉得很好看啊！'], ['Pángbiān nàge nánháir jiù chuānle', 'zhèyàng de kùzi,', 'wǒ juéde hěn hǎokàn a!'], ['Cậu bé bên cạnh đang mặc', 'kiểu quần này đấy,', 'em thấy rất đẹp mà!'], 'k1-5'),
      L(Lm, ['儿子的个子没有他那么高，', '穿上就不会太好看。'], ['Érzi de gèzi méiyǒu tā nàme gāo,', 'chuānshang jiù bú huì tài hǎokàn.'], ['Con trai mình không cao bằng cậu bé đó,', 'mặc vào sẽ không đẹp lắm.'], 'k1-6'),
      L(W_, ['好吧，我们再去', '那边看看。'], ['Hǎo ba, wǒmen zài qù', 'nàbiān kànkan.'], ['Vâng, chúng ta sang', 'bên kia xem tiếp.'], 'k1-7')]
K2 = [L(W_, ['门口有家奶茶店。', '你想喝杯奶茶吗？'], ['Ménkǒu yǒu jiā nǎichádiàn.', 'Nǐ xiǎng hē bēi nǎichá ma?'], ['Trước cửa có quán trà sữa.', 'Anh có muốn uống trà sữa không?'], 'k2-1'),
      L(Lm, ['我想喝咖啡，', '还是去咖啡店吧。'], ['Wǒ xiǎng hē kāfēi,', 'háishi qù kāfēidiàn ba.'], ['Anh muốn uống cà phê,', 'hay là đến quán cà phê đi.'], 'k2-2'),
      L(W_, '咖啡店离这儿有点儿远。', 'Kāfēidiàn lí zhèr yǒudiǎnr yuǎn.', 'Quán cà phê cách đây hơi xa.', 'k2-3'),
      L(Lm, ['没关系，那家店的', '咖啡很好喝。'], ['Méi guānxi, nà jiā diàn de', 'kāfēi hěn hǎohē.'], ['Không sao, cà phê của', 'quán đó rất ngon.'], 'k2-4'),
      L(W_, ['那你等一下，', '我去买杯奶茶。'], ['Nà nǐ děng yíxià,', 'wǒ qù mǎi bēi nǎichá.'], ['Vậy anh đợi một lát,', 'em đi mua cốc trà sữa.'], 'k2-5'),
      L(Lm, '你不想喝咖啡吗？', 'Nǐ bù xiǎng hē kāfēi ma?', 'Em không muốn uống cà phê sao?', 'k2-6'),
      L(W_, ['喝了咖啡，', '晚上就别想睡觉了。'], ['Hēle kāfēi,', 'wǎnshang jiù bié xiǎng shuì jiào le.'], ['Uống cà phê thì', 'buổi tối khỏi ngủ luôn.'], 'k2-7')]
K3 = [L(Lm, '我们打车回去吧。', 'Wǒmen dǎ chē huíqu ba.', 'Chúng ta bắt taxi về nhé.', 'k3-1'),
      L(W_, ['这里离家很近，', '还是走路吧。'], ['Zhèlǐ lí jiā hěn jìn,', 'háishi zǒu lù ba.'], ['Chỗ này cách nhà rất gần,', 'hay là đi bộ đi.'], 'k3-2'),
      L(Lm, '要走多长时间？', 'Yào zǒu duō cháng shíjiān?', 'Đi bộ mất bao lâu?', 'k3-3'),
      L(W_, '走半个多小时就到了。', 'Zǒu bàn ge duō xiǎoshí jiù dào le.', 'Đi hơn nửa tiếng là tới.', 'k3-4'),
      L(Lm, ['好的。每天上下班', '都坐车，今天', '运动运动吧。'], ['Hǎo de. Měi tiān shàng-xià bān', 'dōu zuò chē, jīntiān', 'yùndòng yùndòng ba.'], ['Được. Ngày nào đi làm về', 'cũng ngồi xe, hôm nay', 'vận động một chút vậy.'], 'k3-5')]
P4 = [('这周刘明休息，我下班后跟他去了一家商店。', 'Tuần này Lưu Minh được nghỉ, sau giờ làm tôi cùng anh ấy đến một cửa hàng.', M + 'k4-1.mp3'),
      ('商店里边的衣服没有大商场里的好看。', 'Quần áo trong cửa hàng không đẹp bằng ở trung tâm thương mại lớn.', M + 'k4-2.mp3'),
      ('我们没有买到喜欢的衣服，从商店出来就到咖啡店坐了坐。', 'Chúng tôi không mua được quần áo ưng ý, ra khỏi cửa hàng thì đến quán cà phê ngồi một lát.', M + 'k4-3.mp3'),
      ('因为想运动运动，所以喝完东西，我们就走回家了。', 'Vì muốn vận động một chút nên uống xong, chúng tôi đi bộ về nhà.', M + 'k4-4.mp3')]
BK1 = ('在商店', 'Vương Nhất Tuyết và Lưu Minh đang xem quần trong cửa hàng.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在商店门口', 'Vương Nhất Tuyết và Lưu Minh từ cửa hàng bước ra ngoài.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在咖啡店门口', 'Vương Nhất Tuyết và Lưu Minh trò chuyện trước cửa quán cà phê.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('王一雪的日记', 'Trong phòng, Vương Nhất Tuyết đang viết nhật ký.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
out = []
TEN = ('我去买杯奶茶', 'Wǒ qù mǎi bēi nǎichá', 'Em đi mua một cốc trà sữa')
out.append(cover_hsk2('第九课', TEN[0], 'Bài 9 · ' + TEN[2]))
out.append(banner(B1, 9, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('儿子没有他那么高。', 'So sánh kém: A 没有 B (那么) + tính từ'), ('咖啡店离这儿有点儿远。', 'Khoảng cách về nơi chốn, thời gian với 离'),
                                              ('走半个多小时就到了。', 'Bổ ngữ thời lượng: làm việc gì trong bao lâu'), ('我想喝咖啡。', 'Nói về mua sắm, đồ uống, cách đi lại')]))
# ôn tập (Bài 7–8)
V_MEAN.update({'手表': 'đồng hồ đeo tay', '记得': 'nhớ, nhớ là', '有意思': 'hay, thú vị', '游泳': 'bơi', '运动': 'thể thao, vận động'})
out.append(noi_tu('Ôn tập · 复习 Bài 7–8 · Nối từ', [('jìde', '记得'), ('yóu yǒng', '游泳'), ('shǒubiǎo', '手表'), ('yùndòng', '运动'), ('yǒu yìsi', '有意思')],
                  ['đồng hồ đeo tay', 'hay, thú vị', 'nhớ, nhớ là', 'thể thao, vận động', 'bơi'], tab='sc'))
out.append(review_qa('今天比昨天冷吗？', '今天比昨天……。', ('hong', 'yaoyao')))
out.append(review_qa('你汉语说得怎么样？', '虽然……，但是……。', ('mac', 'yaoyao')))
# khởi động: 热身 1, 2 của sách
out.append(guess([('个子', 'gèzi'), ('走路', 'zǒu lù'), ('咖啡', 'kāfēi'), ('门口', 'ménkǒu')], [(2, M + 'ws-kafei.webp'), (3, M + 'ws-menkou.webp'), (0, M + 'ws-gezi.webp'), (1, M + 'ws-zoulu.webp')]))
s = table_slide('Khởi động · 热身 2', '完成表格', 'Căn cứ vào tình hình thực tế, hoàn thành bảng rồi so sánh.', ['So sánh', 'A', 'B'],
                [('Nhiệt độ', '今天 ______ ℃', '昨天 ______ ℃'), ('Giá cả', '咖啡 ______ /杯', '奶茶 ______ /杯'), ('Hương vị', '包子（非常、很、不）好吃', '饺子（非常、很、不）好吃'), ('Sở thích', '看电视（非常、很、没）有意思', '看电影（非常、很、没）有意思')], tab='kw')
for e in s['els']: e.pop('hid', None)
s['steps'] = []; out.append(s)

# bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (3, 5))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
MR = []
def mr(t, img, rows, note):
    for r in rows: MR.append(r[3])
    return mr_slide(t, img, rows, note)
for h in GIANG1:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '坏':
        out.append(mr('Mở rộng · 坏', 'h-huai.webp', [('坏了', 'huài le', 'hỏng rồi', '我的手表坏了。'), ('坏人', 'huàirén', 'người xấu', '他不是坏人。'), ('吃坏了', 'chīhuài le', 'ăn bị đau bụng', '他昨天吃坏了，今天没来上课。')], 'vật + 坏了　·　坏 + 人'))
    if h == '旁边':
        out.append(mr('Mở rộng · 旁边', 'h-pangbian.webp', [('在……旁边', 'zài…… pángbiān', 'ở bên cạnh…', '超市在医院旁边。'), ('……旁边有……', '…… pángbiān yǒu……', 'bên cạnh… có…', '我家旁边有一个超市。'), ('旁边的 + N', 'pángbiān de', '… bên cạnh', '旁边的那个人是我哥哥。')], 'A + 在 + B + 旁边　·　B + 旁边 + 有 + A'))
    if h == '男孩儿':
        out.append(trai_nghia('Mở rộng · Từ trái nghĩa', [('男孩儿', 'nánháir', 'con trai', 'h-nanhair.webp', 'nanhair', '他是男孩儿。', 'Cậu ấy là con trai.'), ('女孩儿', 'nǚháir', 'con gái', 'nv-yaoyao.webp', 'nvhair', '她是女孩儿。', 'Cô ấy là con gái.')], '男 ↔ 女　·　男孩儿 ↔ 女孩儿　·　男朋友 ↔ 女朋友'))
    if h == '这样':
        out.append(mr('Mở rộng · 这样', 'h-zheyang.webp', [('这样的 + N', 'zhèyàng de', '… như thế này', '我想买一条这样的裤子。'), ('这样 + V', 'zhèyàng', 'làm… như thế này', '这个字这样写。'), ('这样好不好？', 'zhèyàng hǎo bu hǎo?', 'như vậy được không?', '我去接你，这样好不好？')], '这样的 + N　·　这样 + V'))
    if h == '高':
        out.append(trai_nghia('Mở rộng · Từ trái nghĩa', [('高', 'gāo', 'cao', 'h-gao2.webp', 'gao', '他很高。', 'Cậu ấy cao.'), ('矮', 'ǎi', 'thấp', 'h-ai.webp', 'ai', '他有点儿矮。', 'Cậu ấy hơi thấp.')], '高 ↔ 矮'))
    if h == '个子':
        out.append(mr('Mở rộng · 个子', 'h-gezi.webp', [('个子高', 'gèzi gāo', 'dáng cao', '他们家的人个子都很高。'), ('多高？', 'duō gāo?', 'cao bao nhiêu?', '你多高？'), ('一米七', 'yì mǐ qī', '1 mét 7', '我一米七，哥哥比我高。')], 'A + 的 + 个子 + 很高'))
    if h == '那么':   # ngữ pháp đặt ngay sau từ của nó
        out.append(np_('Câu so sánh (3)', [('儿子的个子没有他那么高。', ['没有', '那么', '高'], 'Con trai không cao bằng cậu ấy.'), ('昨天没有今天这么冷。', ['没有', '这么', '冷'], 'Hôm qua không lạnh bằng hôm nay.'),
                                           ('这块手表没有那块好看。', ['没有', '好看'], 'Chiếc đồng hồ này không đẹp bằng chiếc kia.'), ('妹妹有姐姐高吗？', ['有', '高', '吗'], 'Em gái có cao bằng chị không?')]))
        out.append(dung_khong('我没有他很高。'))
        out.append(boxes('Ngữ pháp · 比较句 (3)', 'So sánh kém: A không bằng B.',
                 [{'h': '没有', 'f': 'A + 没有 + B + Adj', 'm': 'A không … bằng B', 'ex': ['这块手表没有那块好看。', '奶茶没有牛奶便宜。'], 'hl': ['没有']},
                  {'h': '这么 · 那么', 'f': 'A + 没有 + B + 这么 / 那么 + Adj', 'm': 'nhấn mạnh B rất …', 'ex': ['昨天没有今天这么冷。', '我没有他那么高。'], 'hl': ['没有', '这么', '那么']},
                  {'h': '有……吗？', 'f': 'A + 有 + B + (那么) + Adj + 吗？', 'm': 'A có … bằng B không?', 'ex': ['妹妹有姐姐高吗？', '那件衣服有这件好看吗？'], 'hl': ['有', '吗']}],
                 '✗ 我没有他很高。　→　✓ 我没有他那么高。'))
        out.append(mr('Mở rộng · 比 ↔ 没有', 'h-name.webp', [('A 比 B 高', 'A bǐ B gāo', 'A cao hơn B', '右边的男孩儿比左边的高。'), ('B 没有 A 高', 'B méiyǒu A gāo', 'B không cao bằng A', '左边的男孩儿没有右边的高。'), ('B 没有 A 那么高', 'B méiyǒu A nàme gāo', 'B không cao bằng A', '左边的没有右边的那么高。')], 'A 比 B 高　=　B 没有 A 高'))
        out.append(mr('Mở rộng · 会 (có khả năng)', 'nhom-k1.webp', [('会', 'huì', 'sẽ, có thể', '明天会下雨吗？'), ('不会', 'bú huì', 'sẽ không', '穿上就不会太好看。'), ('会……的', 'huì…… de', 'nhất định sẽ', '他会来的。')], '会 / 不会 + V / Adj'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in ['坏', '旁边', '这样', '个子', '高']], ['cao', 'bên cạnh', 'hỏng; xấu', 'vóc dáng, chiều cao', 'như thế này']))
out += flash_slides(TM1, 'Bài khóa 1', 91)
out.append(nghe_chon('Bài khóa 1', [('王一雪为什么想给儿子买裤子？', ['儿子的裤子坏了', '儿子喜欢新裤子', '儿子明天过生日'], 0), ('刘明觉得哪条裤子好看？', ['黑色的裤子', '白色的裤子', '上次买的裤子'], 2)], BK1[3]))
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('刘明觉得儿子穿这条裤子好看吗？为什么？', '不好看，因为儿子没有那个男孩儿那么高。'), ('王一雪和刘明给儿子买裤子了吗？', '没买，他们再去那边看看。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (3, 5))

# bài khóa 2
out += bk('Bài khóa 2', BK2, K2, (3, 5))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
for h in TM2:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '门口':
        out.append(mr('Mở rộng · 门口', 'h-menkou.webp', [('学校门口', 'xuéxiào ménkǒu', 'cổng trường', '学校门口有一家书店。'), ('在门口等', 'zài ménkǒu děng', 'đợi ở cửa', '我在门口等你。'), ('到门口了', 'dào ménkǒu le', 'đến cửa rồi', '我到你家门口了。')], 'nơi chốn + 门口'))
    if h == '咖啡':
        out.append(mr('Mở rộng · 咖啡', 'h-kafei.webp', [('一杯咖啡', 'yì bēi kāfēi', 'một cốc cà phê', '请给我一杯咖啡。'), ('咖啡店', 'kāfēidiàn', 'quán cà phê', '那家咖啡店很有名。'), ('别想 + V + 了', 'bié xiǎng…… le', 'khỏi… luôn', '喝了咖啡，晚上就别想睡觉了。')], '一杯 + 咖啡 / 奶茶 / 茶'))
    if h == '离':   # ngữ pháp ngay sau từ
        out.append(np_('Động từ 离', [('咖啡店离这儿有点儿远。', ['离'], 'Quán cà phê cách đây hơi xa.'), ('学校离医院不远。', ['离'], 'Trường học cách bệnh viện không xa.'), ('现在离我的生日还有三天。', ['离', '还有'], 'Bây giờ cách sinh nhật tôi còn ba ngày.')]))
        out.append(boxes('Ngữ pháp · 离', 'Nói khoảng cách giữa hai nơi, hai thời điểm.',
                 [{'h': 'Nơi chốn', 'f': 'A + 离 + B + 远 / 不远', 'm': 'A cách B xa / không xa', 'ex': ['公司离我家很远。', '学校离医院不远。'], 'hl': ['离']},
                  {'h': 'Thời gian', 'f': 'A + 离 + B + 还有 + bao lâu', 'm': 'Từ A đến B còn bao lâu', 'ex': ['现在离下班还有一个小时。', '今天离我的生日还有三天。'], 'hl': ['离', '还有']},
                  {'h': 'Câu hỏi', 'f': 'A + 离 + B + 远吗？', 'm': 'A cách B có xa không?', 'ex': ['你家离学校远吗？', '超市离这儿远不远？'], 'hl': ['离']}],
                 '✗ 我家很远从学校。　→　✓ 我家离学校很远。'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ['门口', '咖啡', '离', '坏', '那么']], ['cách, cách xa', 'như thế, đến thế', 'cửa ra vào, cổng', 'hỏng; xấu', 'cà phê']))
out += flash_slides(TM2 + ['旁边', '男孩儿', '高'], 'Bài khóa 2', 92)
out.append(nghe_chon('Bài khóa 2', [('王一雪想喝什么？', ['牛奶', '奶茶', '咖啡'], 1), ('刘明现在想去哪儿？', ['家里', '奶茶店', '咖啡店'], 2)], BK2[3]))
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('咖啡店离这儿远不远？', '咖啡店离这儿有点儿远。'), ('王一雪为什么不想喝咖啡？', '因为喝了咖啡，晚上就别想睡觉了。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (3, 5))

# bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
for h in TM3:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '近':
        out.append(trai_nghia('Mở rộng · Từ trái nghĩa', [('近', 'jìn', 'gần', 'h-jin.webp', 'jin', '学校离我家很近。', 'Trường học cách nhà tôi rất gần.'), ('远', 'yuǎn', 'xa', 'h-yuan.webp', 'yuan', '公司离我家很远。', 'Công ty cách nhà tôi rất xa.')], 'A + 离 + B + 很近 ↔ 很远'))
    if h == '走路':
        out.append(mr('Mở rộng · 走 / 走路', 'h-zoulu.webp', [('走路去 + nơi', 'zǒu lù qù', 'đi bộ đến…', '我们走路去学校。'), ('走回家', 'zǒuhuí jiā', 'đi bộ về nhà', '他们是走回家的。'), ('走十分钟', 'zǒu shí fēnzhōng', 'đi bộ mười phút', '走十分钟就到了。')], '走路去 + nơi　·　走 + 十分钟'))
        out.append(np_('Bổ ngữ thời lượng (1)', [('走半个多小时就到了。', ['走', '半个多小时'], 'Đi bộ hơn nửa tiếng là tới.'), ('他们学了两年。', ['学了', '两年'], 'Họ đã học hai năm.'), ('我们休息十分钟。', ['休息', '十分钟'], 'Chúng ta nghỉ mười phút.'),
                                                 ('我学了两个小时汉语。', ['两个小时'], 'Tôi đã học tiếng Hán hai tiếng đồng hồ.')]))
        s = table_slide('Mở rộng · Thời điểm ↔ thời lượng', '几点 ↔ 多长时间', 'Đọc cột trái, đổi sang khoảng thời gian.', ['', 'Thời điểm (lúc nào)', 'Thời lượng (bao lâu)'],
                        [('giờ', '两点', '两个小时'), ('phút', '两点十分', '十分钟'), ('ngày', '三号', '三天'), ('tháng', '五月', '五个月'), ('năm', '去年', '一年')], tab='yf'); out.append(s)
        out.append(boxes('Ngữ pháp · 时量补语 (1)', 'Khoảng thời gian đứng SAU động từ: làm việc gì trong bao lâu.',
                 [{'h': 'Không có O', 'f': 'S + V + (了) + thời lượng', 'm': '…bao lâu', 'ex': ['我们休息十分钟。', '他们学了两年。'], 'hl': ['十分钟', '两年']},
                  {'h': 'O là vật', 'f': 'S + V + (了) + thời lượng + O', 'm': 'xem tivi, học tiếng Hán…', 'ex': ['我看了一个晚上电视。', '我学了两个小时汉语。'], 'hl': ['一个晚上', '两个小时']},
                  {'h': 'O là người', 'f': 'S + V + (了) + O + thời lượng', 'm': 'đợi ai, tìm ai…', 'ex': ['李文等了她一个小时。', '我找了他二十多分钟。'], 'hl': ['一个小时', '二十多分钟']}], ''))
        out.append(np_('Lặp lại động từ', [('他们学中文学了两年。', ['学', '学了'], 'Họ học tiếng Trung đã được hai năm.'), ('李文等她等了一个小时。', ['等', '等了'], 'Lý Văn đợi cô ấy một tiếng.'),
                                           ('安妮游泳游了一个下午。', ['游泳', '游了'], 'An Ni bơi cả buổi chiều.'), ('他写了半个小时汉字了。', ['写了', '了。'], 'Cậu ấy viết chữ Hán được nửa tiếng rồi (vẫn đang viết).')]))
        out.append(dung_khong('我跑步了两个小时。'))
        out.append(boxes('Ngữ pháp · 时量补语 (1)', 'Lặp lại động từ; hai chữ 了 nghĩa là việc vẫn đang tiếp diễn.',
                 [{'h': 'Lặp lại V', 'f': 'S + V + O + V + 了 + thời lượng', 'm': 'nhấn mạnh việc làm', 'ex': ['他们学中文学了两年。', '李文等她等了一个小时。'], 'hl': ['学了', '等了']},
                  {'h': 'Động từ li hợp', 'f': '跑步跑了 · 游泳游了 + thời lượng', 'm': '跑步, 游泳, 走路, 睡觉…', 'ex': ['陈天中跑步跑了两个小时。', '安妮游泳游了一个下午。'], 'hl': ['跑了', '游了']},
                  {'h': 'Hai chữ 了', 'f': 'S + V + 了 + thời lượng + (O) + 了', 'm': 'đến nay vẫn đang làm', 'ex': ['他写了半个小时汉字了。', '陈天中跑步跑了两个小时了。'], 'hl': ['了']}],
                 '✗ 我跑步了两个小时。　→　✓ 我跑步跑了两个小时。'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in TM3 + ['离', '旁边', '个子']], ['bên cạnh', 'đi bộ', 'vóc dáng, chiều cao', 'gần', 'cách, cách xa']))
out += flash_slides(TM3 + ['离', '门口', '咖啡', '这样'], 'Bài khóa 3', 93)
out.append(nghe_chon('Bài khóa 3', [('刘明想怎么回家？', ['打车', '走路', '跑步'], 0), ('走路回家要多长时间？', ['半个多小时', '一个多小时', '一个半小时'], 0)], BK3[3]))
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('王一雪为什么想走路回家？', '因为这里离家很近。'), ('刘明每天怎么上下班？', '他每天坐车上下班。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))

# bài khóa 4 (đoạn văn)
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
for h in TM4:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    out.append(mr('Mở rộng · 周 (1)', 'h-zhou.webp', [('上周', 'shàng zhōu', 'tuần trước', '上周我很忙。'), ('这周', 'zhè zhōu', 'tuần này', '这周刘明休息。'), ('下周', 'xià zhōu', 'tuần sau', '下周我们去旅游吧。')], '上 / 这 / 下 / 每 + 周'))
    out.append(mr('Mở rộng · 周 (2)', 'h-zhou.webp', [('周一', 'zhōuyī', 'thứ Hai', '周一我有中文课。'), ('周日', 'zhōurì', 'Chủ nhật', '周日我在家休息。'), ('周末', 'zhōumò', 'cuối tuần', '周末你想做什么？')], '周一 = 星期一　·　一周 / 两周 (thời lượng)'))
    out.append(mr('Mở rộng · V + 到', 'nhom-k4.webp', [('买到', 'mǎidào', 'mua được', '我们没有买到喜欢的衣服。'), ('找到', 'zhǎodào', 'tìm thấy', '你的手机找到了吗？'), ('看到', 'kàndào', 'nhìn thấy', '我在门口看到他了。')], 'V + 到 (đạt được mục đích)　·　没 + V + 到'))
out.append(noi_tu('Cả bài · Nối từ', [(V[h][0], h) for h in TM4 + ['近', '那么', '走路', '男孩儿']], ['gần', 'con trai, cậu bé', 'tuần', 'như thế, đến thế', 'đi bộ']))
out += flash_slides(TM4 + ['坏', '近', '走路', '个子', '离'], 'Ôn từ · Cả bài', 94)
out.append(qa_slide('Bài khóa 4', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?',
                    [('王一雪和刘明给儿子买了几件衣服。', '✗ 不对。他们没有买到喜欢的衣服。'), ('因为想运动，所以王一雪和刘明是走回家的。', '✓ 对。')], audio=BK4[3]))
out.append(nghe_chon('Bài khóa 4', [('王一雪和刘明没有买到什么？', ['衣服', '水果', '咖啡'], 0), ('王一雪和刘明去哪儿坐了坐？', ['商店', '商场', '咖啡店'], 2)], BK4[3], label='读后选择', ins='Đọc to bài khóa, sau đó chọn đáp án đúng.'))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))

# luyện tập (y nguyên sách tr.081)
BANK = ['旁边', '走路', '那么', '个子', '这样']
for CAU, n0 in (([['你女儿十多岁，', '个子', '这么高啊！'], ['咖啡店不远，我们是', '走路', '过去的。'], ['我们住的酒店', '旁边', '有个公交站，', '|', '那儿有到火车站的公交车。']], 1),
                ([['A：我也喜欢', '这样', '的茶杯，你是在哪儿买的？', '|', 'B：我是在公司门口那家商店买的。'], ['A：虽然今天的工作也不少，', '|', '但是我觉得没有昨天', '那么', '累。', '|', 'B：那我们出去走一走吧。']], 4)):
    out.append(fill_multi('Bài tập tổng hợp · 综合练习', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', BANK, CAU, bd=n0))
out.append(pic_fill_ngang('Bài tập tổng hợp · 综合练习', '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh.',
                    [('mt-1.webp', '我的桌子', '离', '教室门口很近。'), ('mt-2.webp', '你看，超市', '离', '这儿', '很近', '。'),
                     ('mt-3.webp', '她觉得那件衣服', '没有', '这件衣服好看。'), ('mt-4.webp', '左边的孩子', '没有', '右边的孩子', '那么高', '。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 王一雪 · B 刘明',
                      'Hai người một nhóm, hỏi nhau: nhà cách trường bao xa, đi bằng gì, mất bao lâu?', '我家离学校很近，走十分钟就到了。', 'Nhà mình cách trường rất gần, đi bộ mười phút là tới.'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Rủ bạn đi uống: 咖啡 hay 奶茶? Quán nào gần hơn?',
                      'So sánh hai loại đồ uống, hai quán rồi cùng quyết định:', '我觉得咖啡没有奶茶那么好喝。', 'Mình thấy cà phê không ngon bằng trà sữa.'))
out.append(speak_slide('Luyện nói · 课堂活动', '双人活动', 'Hai người bàn cách đi du lịch, so sánh từng cách.',
                       [('A：你想怎么去上海？', 'Bạn muốn đi Thượng Hải bằng gì?'), ('B：我们都会开车，开车去吧。', 'Chúng mình đều biết lái xe, lái xe đi nhé.'),
                        ('A：上海离这儿很远，开车没有坐火车快。', 'Thượng Hải cách đây rất xa, lái xe không nhanh bằng đi tàu.'), ('B：坐火车要坐多长时间？', 'Đi tàu mất bao lâu?'), ('A：坐四个多小时就到了，也没有飞机那么贵。', 'Hơn bốn tiếng là tới, lại không đắt bằng máy bay.')], rh=11.6, y0=26.0))
tieu, de, tab_, DOAN = NOI['hsk-2', '9']
out += bai_noi(tieu, de, DOAN)   # tools/bai_noi.py dựng lại kiểu mới + file nghe
for zh, _ in DOAN: soat(zh)
# bài tập ngữ pháp (完成对话 của 小语讲堂, y nguyên sách)
out.append(fill_multi('Ngữ pháp · 语法 · 比较句 (3)', '完成对话', 'Hoàn thành hội thoại.', [],
                      [['A：我女儿今年六岁多了，你儿子几岁了？', '|', 'B：四岁多，没有', '你女儿大', '。'], ['A：这件黑色的衣服好看吗？', '|', 'B：好看，但', '没有那件白色的好看', '，', '|', '还是买那件白色的吧。'],
                       ['A：今天', '有', '昨天那么', '热', '吗？', '|', 'B：没有，我觉得昨天更热。']], grammar=True))
out.append(fill_multi('Ngữ pháp · 语法 · 离', '完成对话', 'Hoàn thành hội thoại.', [],
                      [['A：你每天都开车去上班吗？', '|', 'B：是啊，公司', '离我家很远', '。'], ['A：我们酒店', '离商场很近', '。', '|', 'B：太好了，我很想去商场看看。'],
                       ['A：现在', '离下班', '还有一个小时。', '|', 'B：那想想下班后我们去哪儿吃饭吧。']], grammar=True))
out.append(fill_multi('Ngữ pháp · 语法 · 时量补语 (1)', '完成对话', 'Dùng từ trong ngoặc, hoàn thành hội thoại.', [],
                      [['A：儿子今天出去打了', '一下午球', '。（一下午）', '|', 'B：这是他的爱好，一有时间就去打球。'], ['A：你', '坐一会儿', '，我去给你拿杯水来。（一会儿）', '|', 'B：你别忙了，我说完话就回去了。'],
                       ['A：你的小猫找到了吗？', '|', 'B：没有，我都找', '了一天了', '。（一天）']], grammar=True))
out.append(dat_vi_tri('Ngữ pháp · 语法 · Đặt từ vào chỗ đúng', [('离', '公司A我家B很C远D。', 'A'), ('那么', '今天A没有B昨天C热D。', 'C'), ('一个小时', '他A每天B看C电视D。', 'C'), ('没有', 'A这条裤子B那条C好看D。', 'B')]))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['没有他', '我的个子', '高', '那么'], '我的个子没有他那么高。', 'Tôi không cao bằng anh ấy.'),
                                                   (['离我家', '有点儿远', '那家', '咖啡店'], '那家咖啡店离我家有点儿远。', 'Quán cà phê đó cách nhà tôi hơi xa.'),
                                                   (['两个小时', '看了', '电视', '他昨天'], '他昨天看了两个小时电视。', 'Hôm qua anh ấy xem tivi hai tiếng.'),
                                                   (['游了', '安妮', '一个下午', '游泳'], '安妮游泳游了一个下午。', 'An Ni bơi cả buổi chiều.')]))
# từ vựng mở rộng theo chủ đề: ĐỒ UỐNG (đề xuất, chờ cô duyệt)
UONG = [('果汁', 'guǒzhī', 'nước ép trái cây', 'mr-guozhi.webp'), ('可乐', 'kělè', 'cô-ca', 'mr-kele.webp'), ('绿茶', 'lǜchá', 'trà xanh', 'mr-lvcha.webp'), ('红茶', 'hóngchá', 'hồng trà', 'mr-hongcha.webp'),
        ('柠檬茶', 'níngméngchá', 'trà chanh', 'mr-ningmengcha.webp'), ('豆浆', 'dòujiāng', 'sữa đậu nành', 'mr-doujiang.webp'), ('酸奶', 'suānnǎi', 'sữa chua', 'mr-suannai.webp'), ('啤酒', 'píjiǔ', 'bia', 'mr-pijiu.webp')]
for k in (0, 4): out.append(ext_cards(f'Từ vựng mở rộng · 饮料 ({k // 4 + 1})', UONG[k:k + 4]))
out.append(speak_slide('Từ vựng mở rộng · 说一说', 'Câu mẫu', 'Dùng tên các loại đồ uống vừa học, hỏi đáp với bạn.',
                       [('您好，您想喝什么？', 'Xin chào, anh chị muốn uống gì ạ?'), ('我要一杯柠檬茶，她要一杯果汁。', 'Cho tôi một cốc trà chanh, cô ấy một cốc nước ép.'),
                        ('你觉得可乐好喝还是果汁好喝？', 'Bạn thấy cô-ca ngon hay nước ép ngon?'), ('我觉得可乐没有果汁那么好喝。', 'Mình thấy cô-ca không ngon bằng nước ép.')], rh=13.0, y0=27.0))
# văn hóa: 小语的彩蛋 – 新中式茶饮
out.append(mr_slide('Văn hóa · 新中式茶饮', 'vh-tra.webp', [('新中式茶饮', 'xīn Zhōngshì cháyǐn', '', 'Trà kiểu Trung Quốc mới'), ('茶 + 牛奶 / 水果', 'chá + niúnǎi / shuǐguǒ', '', '茶里有牛奶、水果，很好喝。'), ('奶茶店', 'nǎichádiàn', '', '在中国，很多商场里都有奶茶店。')], '中国人喜欢喝茶，现在也喜欢喝奶茶。'))
# tổng kết
out.append(tong_ket(TM1, TM2 + TM3 + TM4, [('A + 没有 + B + (那么) + Adj', '我没有他那么高。'), ('A + 离 + B + 远 / 近', '咖啡店离这儿有点儿远。'), ('S + V + 了 + thời lượng + (O)', '我学了两个小时汉语。')], 'Phần 1', 'Phần 2', ' '))
out.append(vocab_table('生词表 · Tổng hợp từ vựng', ALLW, 1))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Quay video đọc phân vai một bài khóa của bài 9',
                       '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Viết 3 câu với 没有……那么……, 2 câu với 离, 3 câu nói em làm việc gì trong bao lâu', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 10'))
for z in MR: soat(z)
finish(out)
