"""HSK 2 · Bài 4 · 你穿红色的很好看 — dựng Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py).
Nội dung theo PPT vàng của cô (Bài 4 HSK2 - 你穿红色的很好看.pptx); bộ thủ, tập viết, mở rộng từ theo SBT tr.031–032.
Tư liệu: python3 tools/chuan_bi_hsk2_bai4.py (chạy trước). Ví dụ chỉ dùng từ HSK 1 + Bài 1–3 + từ đứng trước trong bài (kiểm bằng tu_hsk2;
riêng 过 là trợ từ của bài này, bảng từ ghi 过 ở Bài 6 là động từ guò)."""
import os
os.environ['YY_KEY'] = '4'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())

LEX.update({
 '王一雪': 'Wáng Yīxuě', '刘小雪': 'Liú Xiǎoxuě', '小雪': 'Xiǎoxuě', '过': 'guo', '商场': 'shāngchǎng', '进去': 'jìnqu', '条': 'tiáo', '裤子': 'kùzi',
 '白色': 'báisè', '因为': 'yīnwèi', '所以': 'suǒyǐ', '试': 'shì', '红色': 'hóngsè', '穿': 'chuān', '书包': 'shūbāo', '过去': 'guòqu',
 '绿色': 'lǜsè', '黑色': 'hēisè', '更': 'gèng', '颜色': 'yánsè', '去过': 'qùguo', '吃过': 'chīguo', '来过': 'láiguo', '穿过': 'chuānguo',
 '看过': 'kànguo', '买过': 'mǎiguo', '进去吧': 'jìnqu ba', '一条': 'yì tiáo', '这条': 'zhè tiáo', '新开的': 'xīn kāi de', '试试': 'shìshi',
 '红色的': 'hóngsè de', '白色的': 'báisè de', '绿色的': 'lǜsè de', '黑色的': 'hēisè de', '更好看': 'gèng hǎokàn', '什么颜色': 'shénme yánsè',
 '新书包': 'xīn shūbāo', '过去看看': 'guòqu kànkan', '这条路': 'zhè tiáo lù', '路': 'lù',
})
REVIEW_TITLE = 'Ôn tập · 复习 Bài 3'

V = {
 '过': ('guo', 'trợ từ', 'đã từng', 'guo', [('辶', 'Bộ sước: bước đi'), ('寸', 'thốn (phần chữ)')], ['去过', '吃过'],
       ['我去过中国。', '你吃过饺子吗？'], 'h-guo.webp'),
 '商场': ('shāngchǎng', 'dt.', 'trung tâm thương mại', 'shangchang', [('口', 'Bộ khẩu: miệng (商)'), ('土', 'Bộ thổ: đất (场)')], ['新开的商场'],
         ['这家商场是新开的。', '我和妈妈去商场买衣服。'], 'h-shangchang.webp'),
 '进去': ('jìnqu', 'đgt.', 'đi vào', 'jinqu', [('辶', 'Bộ sước: bước đi (进)'), ('厶', 'Bộ khư (去)')], ['进去吧'],
         ['我们进去看看吧。', '外边很冷，你进去吧。'], 'h-jinqu.webp'),
 '条': ('tiáo', 'lượng từ', 'cái, chiếc (quần, đường…)', 'tiao', [('木', 'Bộ mộc: cây'), ('夂', 'Bộ truy (phần trên)')], ['一条'],
       ['我想买条裤子。'], 'h-tiao.webp'),
 '裤子': ('kùzi', 'dt.', 'quần', 'kuzi', [('衤', 'Bộ y: quần áo (裤)'), ('子', 'Bộ tử: con (子)')], ['一条裤子'],
         ['我想买一条裤子。', '这条裤子很好看。'], 'h-kuzi.webp'),
 '白色': ('báisè', 'dt.', 'màu trắng', 'baise', [('白', 'Bộ bạch: trắng'), ('色', 'Bộ sắc: màu sắc')], ['白色的'],
         ['我喜欢白色。', '你有很多白色的衣服。'], 'h-baise.webp'),
 '因为': ('yīnwèi', 'liên từ', 'bởi vì, vì', 'yinwei', [('囗', 'Bộ vi: vây quanh (因)'), ('丶', 'Bộ chủ: dấu chấm (为)')], [],
         ['因为我喜欢白色啊！', '因为下雨，我们没出去。'], 'h-yinwei.webp'),
 '所以': ('suǒyǐ', 'liên từ', 'cho nên, nên', 'suoyi', [('户', 'Bộ hộ: cửa (所)'), ('人', 'Bộ nhân (以)')], [],
         ['今天很冷，所以我没出去。', '因为下雨，所以我们没去。'], 'h-suoyi.webp'),
 '试': ('shì', 'đgt.', 'thử', 'shi', [('讠', 'Bộ ngôn: lời nói'), ('式', 'thức (gợi âm)')], ['试试'],
       ['你试试这条裤子吧。', '这件衣服我能试一下吗？'], 'h-shi.webp'),
 '红色': ('hóngsè', 'dt.', 'màu đỏ', 'hongse', [('纟', 'Bộ mịch: sợi tơ (红)'), ('色', 'Bộ sắc: màu sắc')], ['红色的'],
         ['我没穿过红色的裤子。', '红色的好看吗？'], 'h-hongse.webp'),
 '穿': ('chuān', 'đgt.', 'mặc, mang (quần áo, giày)', 'chuan', [('穴', 'Bộ huyệt: hang (穿)'), ('牙', 'nha (phần dưới)')], ['穿过'],
       ['我没穿过红色的裤子。', '你穿红色的很好看。'], 'h-chuan.webp'),
 '书包': ('shūbāo', 'dt.', 'cặp sách', 'shubao', [('乙', 'Bộ ất (书)'), ('勹', 'Bộ bao: bao bọc (包)')], ['新书包'],
         ['妈妈，我想买个新书包。', '我的书包是白色的。'], 'h-shubao.webp'),
 '过去': ('guòqu', 'đgt.', 'sang, đi sang (bên kia)', 'guoqu', [('辶', 'Bộ sước: bước đi (过)'), ('厶', 'Bộ khư (去)')], ['过去看看'],
         ['那边卖书包，我们过去看看吧。', '你过去问问老师吧。'], 'h-guoqu.webp'),
 '绿色': ('lǜsè', 'dt.', 'màu xanh lá cây', 'lvse', [('纟', 'Bộ mịch: sợi tơ (绿)'), ('色', 'Bộ sắc: màu sắc')], ['绿色的'],
         ['她有一个绿色的书包。', '我喜欢绿色。'], 'h-lvse.webp'),
 '黑色': ('hēisè', 'dt.', 'màu đen', 'heise', [('黑', 'Bộ hắc: màu đen'), ('色', 'Bộ sắc: màu sắc')], ['黑色的'],
         ['你已经有一条黑色的裤子了。', '我不喜欢黑色。'], 'h-heise.webp'),
 '更': ('gèng', 'phó từ', 'càng, hơn', 'geng', [('曰', 'Bộ viết: nói (更)'), ('一', 'Bộ nhất')], ['更好看'],
       ['我也觉得绿色的更好看。', '这个书包更漂亮。'], 'h-geng.webp'),
 '颜色': ('yánsè', 'dt.', 'màu sắc', 'yanse', [('页', 'Bộ hiệt: đầu (颜)'), ('色', 'Bộ sắc: màu sắc')], ['什么颜色'],
         ['商场里的衣服颜色很多。', '你喜欢什么颜色？'], 'h-yanse.webp'),
}
# thẻ Từ mới / 生词表: thứ tự sách (穿 là từ mở rộng của PPT, không có trong bảng từ sách)
TM1 = ['过', '商场', '进去', '条', '裤子']; TM2 = ['白色', '因为', '试', '红色', '所以']; TM3 = ['书包', '过去', '绿色', '黑色', '更']; TM4 = ['颜色']
ALLW = TM1 + TM2 + TM3 + TM4

def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=[x.replace('、', ', ') for x in z(py)], vi=z(vi), a=M + a + '.mp3')
K1 = [L('刘小雪', ['妈妈，我们来过', '这家商场吗？'], ['Māma, wǒmen láiguo', 'zhè jiā shāngchǎng ma?'], ['Mẹ ơi, mình đã từng đến', 'trung tâm này chưa ạ?'], 'k1-1'),
      L('王一雪', '没来过，这是新开的。', 'Méi láiguo, zhè shì xīn kāi de.', 'Chưa con ạ, đây là trung tâm mới mở.', 'k1-2'),
      L('刘小雪', '我们进去看看吧。', 'Wǒmen jìnqu kànkan ba.', 'Mình vào xem một chút nhé.', 'k1-3'),
      L('王一雪', '好啊！你想买点儿什么？', 'Hǎo a! Nǐ xiǎng mǎi diǎnr shénme?', 'Được! Con muốn mua gì nào?', 'k1-4'),
      L('刘小雪', '我想买条裤子。', 'Wǒ xiǎng mǎi tiáo kùzi.', 'Con muốn mua một cái quần.', 'k1-5'),
      L('王一雪', '没问题。', 'Méi wèntí.', 'Được nhé.', 'k1-6')]
K2 = [L('刘小雪', ['妈妈，我想买这条', '白色的裤子。'], ['Māma, wǒ xiǎng mǎi zhè tiáo', 'báisè de kùzi.'], ['Mẹ ơi, con muốn mua', 'chiếc quần trắng này.'], 'k2-1'),
      L('王一雪', ['你有很多白色的衣服，', '为什么还买白色的？'], ['Nǐ yǒu hěn duō báisè de yīfu,', 'wèi shénme hái mǎi báisè de?'], ['Con có nhiều đồ trắng rồi,', 'sao còn mua màu trắng nữa?'], 'k2-2'),
      L('刘小雪', '因为我喜欢白色啊！', 'Yīnwèi wǒ xǐhuan báisè a!', 'Vì con thích màu trắng mà!', 'k2-3'),
      L('王一雪', ['我觉得这条白色的不太好看，', '你试试那条红色的吧。'], ['Wǒ juéde zhè tiáo báisè de bú tài hǎokàn,', 'nǐ shìshi nà tiáo hóngsè de ba.'],
        ['Mẹ thấy chiếc trắng này không đẹp lắm,', 'con thử chiếc màu đỏ kia đi.'], 'k2-4'),
      L('刘小雪', ['我没穿过红色的，', '红色的好看吗？'], ['Wǒ méi chuānguo hóngsè de,', 'hóngsè de hǎokàn ma?'], ['Con chưa từng mặc màu đỏ,', 'màu đỏ có đẹp không ạ?'], 'k2-5'),
      L('王一雪', ['就是因为没穿过，', '所以要试试啊！'], ['Jiù shì yīnwèi méi chuānguo,', 'suǒyǐ yào shìshi a!'], ['Chính vì chưa từng mặc', 'nên mới phải thử chứ!'], 'k2-6')]
K3 = [L('刘小雪', '妈妈，我想买个新书包。', 'Māma, wǒ xiǎng mǎi ge xīn shūbāo.', 'Mẹ ơi, con muốn mua cặp sách mới.', 'k3-1'),
      L('王一雪', ['好，那边卖书包，', '我们过去看看吧。'], ['Hǎo, nàbiān mài shūbāo,', 'wǒmen guòqu kànkan ba.'], ['Được, đằng kia bán cặp sách,', 'mình sang đó xem nhé.'], 'k3-2'),
      L('刘小雪', '这么多漂亮的书包！', 'Zhème duō piàoliang de shūbāo!', 'Bao nhiêu là cặp sách đẹp!', 'k3-3'),
      L('王一雪', ['红色的、绿色的、黑色的，', '你想买哪个？'], ['Hóngsè de、lǜsè de、hēisè de,', 'nǐ xiǎng mǎi nǎge?'], ['Màu đỏ, màu xanh lá, màu đen,', 'con muốn mua cái nào?'], 'k3-4'),
      L('刘小雪', '绿色的吧。', 'Lǜsè de ba.', 'Cái màu xanh lá ạ.', 'k3-5'),
      L('王一雪', ['不错，我也觉得', '绿色的更好看。'], ['Búcuò, wǒ yě juéde', 'lǜsè de gèng hǎokàn.'], ['Đẹp đấy, mẹ cũng thấy', 'màu xanh lá đẹp hơn.'], 'k3-6')]
P4 = [('我和妈妈去了一家商场。因为是新开的，所以这几天东西很便宜。', 'Mình và mẹ đi một trung tâm thương mại. Vì mới mở nên mấy hôm nay đồ rất rẻ.', M + 'k4-1.mp3'),
      ('商场里的衣服颜色很多。', 'Quần áo trong trung tâm có rất nhiều màu.', M + 'k4-2.mp3'),
      ('我没穿过红色的裤子，妈妈让我试了试，我觉得我穿红色的也很好看。', 'Mình chưa từng mặc quần đỏ, mẹ bảo mình thử, mình thấy mình mặc màu đỏ cũng rất đẹp.', M + 'k4-3.mp3')]
BK1 = ('在商场门口', 'Trước cửa trung tâm thương mại, Nhất Tuyết và Tiểu Tuyết trò chuyện.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在商场', 'Trong trung tâm thương mại, hai mẹ con đang xem quần áo.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在商场', 'Hai mẹ con đang xem cặp sách.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('在房间', 'Trong phòng, Lưu Tiểu Tuyết đang viết nhật ký.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
out = []
TEN = ('你穿红色的很好看', 'Nǐ chuān hóngsè de hěn hǎokàn', 'Con mặc màu đỏ rất đẹp')
out.append(cover_hsk2('第四课', TEN[0], 'Bài 4 · ' + TEN[2]))
out.append(banner(B1, 4, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('去过 · 没吃过', 'Trợ từ động thái “过”: kể trải nghiệm đã từng'), ('红色的 · 妈妈做的', 'Cụm chữ “的”: chỉ sự vật'),
                                              ('因为……，所以……', 'Nói nguyên nhân – kết quả'), ('颜色 · 衣服', 'Nói về màu sắc và quần áo')]))
# 2. ôn tập Bài 3
V_MEAN.update({'回来': 'quay về, quay lại', '洗': 'rửa, giặt', '自己': 'tự, tự mình', '每': 'mỗi, hằng', '累': 'mệt'})
out.append(noi_tu('Ôn tập · 复习 Bài 3 · Nối từ', [('huílai', '回来'), ('xǐ', '洗'), ('zìjǐ', '自己'), ('měi', '每'), ('lèi', '累')],
                  ['mệt', 'mỗi, hằng', 'quay về, quay lại', 'rửa, giặt', 'tự, tự mình'], tab='sc'))
out.append(review_qa('你吃完饭了吗？', '我吃完饭了。', ('hong', 'yaoyao')))
out.append(review_qa('你为什么想去西安？', '我看了看网上的介绍，西安很不错。', ('mac', 'yaoyao')))
# 3. khởi động
G = [('裤子', 'kùzi'), ('书包', 'shūbāo'), ('过去', 'guòqu'), ('颜色', 'yánsè')]
out.append(guess(G, [(0, M + 'ws-1.webp'), (2, M + 'ws-2.webp'), (3, M + 'ws-3.webp'), (1, M + 'ws-4.webp')]))
out.append(table_slide('Khởi động · 热身', '热身 2', 'Em đã từng ăn, uống, đi những gì? (A：你吃过饺子吗？ B：我吃过。/ 我没吃过。)',
                       ['Động từ', 'Gợi ý', 'Câu mẫu'],
                       [('吃', '包子 · 饺子 · 面条儿', '我吃过饺子。'), ('喝', '绿茶 · 红茶 · 花茶', '我没喝过红茶。'), ('去', '中国 · 法国 · 泰国', '我去过中国。')], tab='kw'))
# 4. bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (3,))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
for h in TM1:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '过':
        out.append(gram_list('Ngữ pháp · 语法 · Trợ từ động thái “过”', 'S + V + 过 + O: đã từng làm gì. Phủ định: 没(有) + V + 过 (vẫn giữ 过).',
                             [('她去过中国。', ['去过'], 'Cô ấy đã từng đến Trung Quốc.'),
                              ('我吃过饺子，很好吃。', ['吃过'], 'Tôi từng ăn sủi cảo, ngon lắm.'),
                              ('她没去过中国。', ['没去过'], 'Cô ấy chưa từng đến Trung Quốc.'),
                              ('你看没看过那个电影？', ['看没看过'], 'Bạn đã xem bộ phim đó chưa?')],
                             note='✓ 她没去过中国。　✗ 她不去过中国。　·　Hỏi: V过……吗 / 没有？ / V没V过？'))
    if h == '进去':
        out.append(table_slide('Mở rộng · 进去 · 出去 · 回来 · 回去', 'Hướng', '来: về phía người nói · 去: rời xa người nói (bấm để xem ví dụ).',
                               ['Từ', 'Nghĩa', 'Ví dụ'],
                               [('进去', 'đi vào (rời xa người nói)', '我们进去看看吧。'), ('出去', 'đi ra (rời xa người nói)', '他出去了。'),
                                ('回来', 'quay về (về phía người nói)', '你什么时候回来？'), ('回去', 'quay về (rời xa người nói)', '太晚了，我们回去吧。')], tab='sc'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in TM1], ['quần', 'đã từng', 'cái, chiếc (quần, đường…)', 'đi vào', 'trung tâm thương mại']))
out += flash_slides(TM1, 'Bài khóa 1', 41)
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('王一雪和刘小雪要去哪儿看看？', '她们要去商场看看。'), ('刘小雪为什么要进去看看？', '她想买条裤子。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (3,))
out.append(den_luot2('Hỏi bạn đã từng đến một nơi chưa, bạn kia trả lời.',
                     [('liuxiaoxue', '我们来过这家___吗？'), ('wangyixue', '没来过，这是___的。')], '我们来过这家饭店吗？——没来过，这是新开的。',
                     ['Mình đã từng đến ___ này chưa?', 'Chưa, đây là ___.'], 'Mình đã đến nhà hàng này chưa? — Chưa, đây là chỗ mới mở.'))
# 5. bài khóa 2 (thứ tự giảng theo PPT: 白色 因为 所以 · ngữ pháp · 试 红色 穿)
out += bk('Bài khóa 2', BK2, K2, (3,))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
for h in ['白色', '因为', '所以']: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · 因为……，所以……', 'Nguyên nhân (因为) trước, kết quả (所以) sau. Có thể chỉ dùng một trong hai từ.',
                     [('因为下雨，所以我们没去。', ['因为', '所以'], 'Vì trời mưa nên chúng tôi không đi.'),
                      ('因为我生病了，今天没去上班。', ['因为'], 'Vì tôi ốm nên hôm nay không đi làm.'),
                      ('今天很冷，所以我没出去。', ['所以'], 'Hôm nay rất lạnh nên tôi không ra ngoài.')],
                     note='Hỏi 为什么？ → trả lời bằng 因为……'))
for h in ['试', '红色']: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(vocab_slide('穿', '生词 · Từ mở rộng', extra=True))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in TM2], ['thử', 'màu trắng', 'cho nên, nên', 'màu đỏ', 'bởi vì, vì']))
out += flash_slides(TM2 + ['穿'], 'Bài khóa 2', 42)
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('刘小雪想买什么？', '她想买白色的裤子。'), ('王一雪让刘小雪试试什么？', '她让刘小雪试试红色的裤子。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (3,))
out.append(den_luot2('Hỏi vì sao bạn chọn một màu, bạn kia trả lời bằng “因为”.',
                     [('wangyixue', '你为什么还买___的？'), ('liuxiaoxue', '因为我喜欢___啊！')], '你为什么还买黑色的？——因为我喜欢黑色啊！',
                     ['Sao bạn còn mua màu ___?', 'Vì mình thích màu ___ mà!'], 'Sao bạn còn mua màu đen? — Vì mình thích màu đen mà!'))
# 6. bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
for h in TM3: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Cụm chữ “的”', '…… + 的 thay cho danh từ người nghe đã biết (khỏi nhắc lại danh từ).',
                     [('红色的、绿色的、黑色的，你想买哪个？', ['红色的', '绿色的', '黑色的'], 'Màu đỏ, màu xanh, màu đen, con muốn mua cái nào?'),
                      ('这个面包是爸爸买的，妈妈买的在那儿。', ['妈妈买的'], 'Bánh mì này bố mua, cái mẹ mua ở kia.'),
                      ('这件衣服太贵了，还是买那件便宜的吧。', ['便宜的'], 'Áo này đắt quá, mua cái rẻ kia thôi.')],
                     note='Tính từ + 的: 红色的 · Động từ / đại từ + 的: 妈妈做的 · 我的'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in TM3], ['màu đen', 'cặp sách', 'càng, hơn', 'màu xanh lá cây', 'sang, đi sang (bên kia)']))
out += flash_slides(TM3, 'Bài khóa 3', 43)
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('刘小雪想买什么？', '她想买个新书包。'), ('她们觉得哪个书包好看？', '她们觉得绿色的更好看。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))
out.append(den_luot2('Hỏi bạn muốn mua cái nào, bạn kia chọn và nói lý do.',
                     [('wangyixue', '___的、___的，你想买哪个？'), ('liuxiaoxue', '___的吧，我觉得___的更好看。')], '红色的、黑色的，你想买哪个？——红色的吧。',
                     ['Màu ___, màu ___, bạn muốn mua cái nào?', 'Màu ___ đi, mình thấy màu ___ đẹp hơn.'], 'Màu đỏ, màu đen, bạn muốn mua cái nào? — Màu đỏ đi.'))
# 7. bài khóa 4 (nhật ký)
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
for h in TM4: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(noi_tu('Bài khóa 4 · Nối từ', [(V[h][0], h) for h in ('颜色', '红色', '绿色', '白色', '黑色')], ['màu đen', 'màu sắc', 'màu trắng', 'màu đỏ', 'màu xanh lá cây']))
out += flash_slides(['颜色', '因为', '所以', '更', '过', '进去'], 'Ôn từ · Cả bài', 44)
out.append(qa_slide('Bài khóa 4', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?',
                    [('商场里的东西不便宜。', '✗ 不对。因为是新开的，所以这几天东西很便宜。'), ('刘小雪穿红色的裤子很好看。', '✓ 对。')], audio=BK4[3]))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))
out.append(den_luot2('Kể về một lần em thử quần áo màu mới.',
                     [('liuxiaoxue', '我没穿过___的___。'), ('wangyixue', '我觉得我穿___的也很好看。')], '我没穿过黑色的裤子。我觉得我穿黑色的也很好看。',
                     ['Mình chưa từng mặc ___ màu ___.', 'Mình thấy mình mặc màu ___ cũng đẹp.'], 'Mình chưa từng mặc quần đen. Mình thấy mình mặc màu đen cũng đẹp.'))
# 8. luyện tập
out.append(fill_slide('Bài tập tổng hợp · 练习', '选词填空 · Điền từ', 'Chọn từ điền vào chỗ trống.', ['进去', '书包', '颜色', '条', '商场'],
                      [('我看见老师在教室里，你', '进去', '找她吧。'), ('你已经有一', '条', '黑色的裤子了，别买了。'), ('我来过这家', '商场', '，它是新开的。'),
                       ('妈妈，你看见我的', '书包', '了吗？'), ('你想买件什么', '颜色', '的衣服？')]))
out.append(pic_fill('Bài tập tổng hợp · 练习', '看图说话', 'Dùng từ và ngữ pháp của bài, nói về các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '她们', '去过', '北京。'), ('mt-2.webp', '我喜欢', '红色的', '。'),
                     ('mt-3.webp', '因为她生病了，', '所以', '没去上班。'), ('mt-4.webp', '学校在那儿，我们', '过去', '吧。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 刘小雪 · B 王一雪',
                      'Nói xem các em muốn mua gì ở trung tâm thương mại:', '我想买条裤子。', 'Con muốn mua một cái quần.'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 王一雪 · B 刘小雪',
                      'Nói vì sao em thích một màu:', '因为我喜欢白色啊！', 'Vì con thích màu trắng mà!'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 刘小雪 · B 王一雪',
                      'Nói em muốn mua cặp sách màu gì, vì sao:', '我觉得绿色的更好看。', 'Mình thấy màu xanh lá đẹp hơn.'))
out.append(speak_slide('Luyện nói · 课堂活动', 'Đóng vai', 'Một bạn bán hàng, một bạn mua quần: hỏi màu, thử, giá tiền.',
                       [('请问，你们有白色的裤子吗？', 'Xin hỏi, ở đây có quần trắng không?'), ('有，您看看。', 'Có, anh/chị xem ạ.'),
                        ('我能试试吗？', 'Tôi thử được không?'), ('可以。您穿红色的更好看。', 'Được ạ. Anh/chị mặc màu đỏ đẹp hơn.'),
                        ('这条多少钱？', 'Chiếc này bao nhiêu tiền?')],
                       side=M + 'nhom-k2.webp', box_title='Hội thoại mẫu', rh=10.6, y0=26.0, zsz=28))
out.append(speak_slide('Luyện nói · 说一说', 'Bài nói mẫu', 'Em thích mặc quần áo màu gì? Vì sao?',
                       [('我喜欢绿色，因为绿色很漂亮。', 'Tôi thích màu xanh lá, vì nó rất đẹp.'), ('我有很多绿色的衣服，', 'Tôi có nhiều quần áo màu xanh lá,'),
                        ('也有一个绿色的书包。', 'cũng có một cái cặp màu xanh lá.'), ('我没穿过红色的裤子，', 'Tôi chưa từng mặc quần đỏ,'),
                        ('所以我想试试。', 'nên tôi muốn thử.')],
                       side=M + 'nhom-k3.webp', box_title='Bài nói mẫu', rh=10.6, y0=26.0))
# bài tập ngữ pháp
out.append(fill_slide('Ngữ pháp · 语法 · 过', '完成对话', 'Dùng “过” hoàn thành hội thoại.', [],
                      [('B：这个电影不错，', '我看过', '，你也看看吧。'), ('A：这家超市的苹果好吃吗？　B：', '我没吃过', '。'),
                       ('A：你', '去过', '北京没有？　B：去过。')], grammar=True))
out.append(fill_slide('Ngữ pháp · 语法 · 因为……', '完成对话', 'Dùng “因为……” trả lời (đáp án gợi ý).', [],
                      [('A：你今天回来这么早啊！　B：', '因为今天工作不多', '。'), ('A：你为什么想去西安？　B：', '因为我想看看西安', '。'),
                       ('A：你为什么不出去玩？　B：', '因为我有点儿累', '。')], grammar=True))
out.append(fill_slide('Ngữ pháp · 语法 · Cụm chữ “的”', '完成对话', 'Dùng cụm chữ “的” hoàn thành hội thoại.', [],
                      [('A：你看见我的书了吗？　B：桌子上那本是', '你的', '吗？'), ('A：你吃哪个苹果？　B：我要这个', '红色的', '。'),
                       ('B：好吃，但我更喜欢吃妈妈', '做的', '。')], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['去过', '她', '中国', '没'], '她没去过中国。', 'Cô ấy chưa từng đến Trung Quốc.'),
                                                   (['因为', '所以', '下雨', '我们没去'], '因为下雨，所以我们没去。', 'Vì trời mưa nên chúng tôi không đi.'),
                                                   (['更好看', '绿色的', '我觉得'], '我觉得绿色的更好看。', 'Tôi thấy màu xanh lá đẹp hơn.')]))
# bộ thủ + tập viết (SBT tr.031: 绞丝旁 纟 · 提土旁 土)
out.append(bo_thu([('红', '纟 + 工', '→ hóng'), ('绿', '纟 + 录', '→ lǜ'), ('场', '土 + 昜', '→ chǎng'), ('块', '土 + 夬', '→ kuài')],
                  '纟  土', 'jiǎosīpáng · títǔpáng', 'Các chữ có 纟 / 土 liên quan đến gì?',
                  '纟 (绞丝旁): sợi tơ, màu sắc — 红, 绿 · 土 (提土旁): đất — 场, 块.'))
out.append(tap_viet([('红', 'hóng', '红色', '我没买过红色的。'), ('绿', 'lǜ', '绿色', '绿色的书包很好看。'),
                     ('场', 'chǎng', '商场', '你去没去过那家商场？'), ('块', 'kuài', '十块钱', '还是买那个十块钱的吧。')]))
# mở rộng từ (字词拓展 SBT tr.032): 休息+教室→休息室 · 米饭+菜→饭菜 · 白色+猫→白猫
out.append(compound_slide('Mở rộng từ · 字词拓展', '“教室”中的“室”、“米饭”中的“饭”和“白色”中的“白” nghĩa là gì?',
                          [(('休息', 'xiūxi'), ('教室', 'jiàoshì'), ('休息室', 'xiūxishì', 'phòng nghỉ')),
                           (('米饭', 'mǐfàn'), ('菜', 'cài'), ('饭菜', 'fàncài', 'cơm canh, đồ ăn')),
                           (('白色', 'báisè'), ('猫', 'māo'), ('白猫', 'bái māo', 'mèo trắng'))]))
out.append(fill_slide('Mở rộng từ · 字词拓展', '做一做', 'Dùng từ mới vừa học hoàn thành câu.', ['饭菜', '白猫', '休息室'],
                      [('我很喜欢吃你做的', '饭菜', '。'), ('小明家有一只黑猫，我家的那只是', '白猫', '。'), ('这是一间', '休息室', '，累了可以来休息休息。')]))
# từ vựng mở rộng: màu sắc, quần áo
out.append(ext_cards('Từ vựng mở rộng · 颜色 (1)', [('红色', 'hóngsè', 'đỏ', 'ys-hong.webp'), ('白色', 'báisè', 'trắng', 'ys-bai.webp'),
                                               ('黑色', 'hēisè', 'đen', 'ys-hei.webp'), ('绿色', 'lǜsè', 'xanh lá', 'ys-lv.webp')]))
out.append(ext_cards('Từ vựng mở rộng · 颜色 (2)', [('黄色', 'huángsè', 'vàng', 'ys-huang.webp'), ('蓝色', 'lánsè', 'xanh lam', 'ys-lan.webp'),
                                               ('粉色', 'fěnsè', 'hồng', 'ys-fen.webp'), ('紫色', 'zǐsè', 'tím', 'ys-zi.webp')]))
out.append(ext_cards('Từ vựng mở rộng · 衣服 (1)', [('裤子', 'kùzi', 'quần', 'yf-kuzi.webp'), ('裙子', 'qúnzi', 'váy', 'yf-qunzi.webp'),
                                               ('衬衫', 'chènshān', 'áo sơ mi', 'yf-chenshan.webp'), ('T恤', 'T xù', 'áo phông', 'yf-txu.webp')]))
out.append(ext_cards('Từ vựng mở rộng · 衣服 (2)', [('外套', 'wàitào', 'áo khoác', 'yf-waitao.webp'), ('鞋', 'xié', 'giày', 'yf-xie.webp'),
                                               ('帽子', 'màozi', 'mũ', 'yf-maozi.webp'), ('书包', 'shūbāo', 'cặp sách', 'yf-shubao.webp')]))
# 9. tổng kết, 生词表, BTVN, tạm biệt
out.append(tong_ket(TM1 + TM2, TM3 + TM4, [('V + 过 (đã từng)', '她去过中国。'), ('因为……，所以……', '因为没穿过，所以要试试。'),
                                          ('Cụm chữ “的”', '红色的、绿色的，你想买哪个？')], 'Phần 1', 'Phần 2', ' '))
out.append(vocab_table('生词表 · Tổng hợp từ vựng', ALLW, 1))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Quay video đọc phân vai một bài khóa của bài 4',
                       '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Viết 5 câu: em thích mặc màu gì, vì sao (dùng 过, 因为……所以……)', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 5'))
finish(out)
