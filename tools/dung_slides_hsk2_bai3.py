"""HSK 2 · Bài 3 · 我想去西安旅游 — dựng Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py).
Nội dung theo PPT vàng của cô (Bài_3_我想去西安旅游.pptx); bộ thủ, tập viết, mở rộng từ theo SBT tr.021–022.
Tư liệu: python3 tools/chuan_bi_hsk2_bai3.py (chạy trước). Ví dụ chỉ dùng từ HSK 1 + Bài 1–2 + từ đứng trước trong bài (kiểm bằng tu_hsk2)."""
import os
os.environ['YY_KEY'] = '3'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())

LEX.update({
 '王一雪': 'Wáng Yīxuě', '刘明': 'Liú Míng', '家月': 'Jiāyuè', '西安': "Xī'ān", '回来': 'huílai', '这么': 'zhème', '完': 'wán',
 '一起': 'yìqǐ', '出去': 'chūqu', '洗': 'xǐ', '自己': 'zìjǐ', '拿': 'ná', '手': 'shǒu', '为什么': 'wèi shénme', '不错': 'búcuò',
 '送': 'sòng', '回去': 'huíqu', '每': 'měi', '累': 'lèi', '吃完': 'chīwán', '做完': 'zuòwán', '这么晚': 'zhème wǎn', '一起去': 'yìqǐ qù',
 '出去玩': 'chūqu wán', '洗手': 'xǐ shǒu', '洗衣服': 'xǐ yīfu', '自己拿': 'zìjǐ ná', '拿来': 'nálai', '很不错': 'hěn búcuò', '送孩子': 'sòng háizi',
 '回去吧': 'huíqu ba', '每天': 'měi tiān', '很累': 'hěn lèi', '回家': 'huí jiā', '做好': 'zuòhǎo', '洗好': 'xǐhǎo', '想好': 'xiǎnghǎo',
 '看懂': 'kàndǒng', '听懂': 'tīngdǒng', '写对': 'xiěduì', '说对': 'shuōduì', '写错': 'xiěcuò', '说错': 'shuōcuò', '找到': 'zhǎodào', '买到': 'mǎidào',
})
REVIEW_TITLE = 'Ôn tập · 复习 Bài 2'

V = {
 '西安': ("Xī'ān", 'dt. riêng', 'Tây An (cố đô Trung Quốc)', 'xian', [('襾', 'Bộ á: che phủ (西)'), ('宀', 'Bộ miên: mái nhà (安)')], [], [], 'h-xian.webp'),
 '回来': ('huílai', 'đgt.', 'quay về, quay lại', 'huilai', [('囗', 'Bộ vi: vây quanh (回)'), ('木', 'Bộ mộc: cây (来)')], ['回来吧'],
         ['你什么时候回来？', '妈妈晚上七点回来。'], 'h-huilai.webp'),
 '这么': ('zhème', 'đt.', 'như vậy, thế này', 'zheme', [('辶', 'Bộ sước: bước đi (这)'), ('厶', 'Bộ khư (么)')], ['这么晚'],
         ['今天这么冷啊！', '你家这么远啊！'], 'h-zheme.webp'),
 '完': ('wán', 'đgt.', 'xong, hết', 'wan', [('宀', 'Bộ miên: mái nhà'), ('元', 'nguyên (gợi âm)')], ['吃完', '做完'],
       ['我吃完饭了。', '这本书我看完了。'], 'h-wan.webp'),
 '一起': ('yìqǐ', 'phó từ', 'cùng, cùng nhau', 'yiqi', [('一', 'Bộ nhất: một (一)'), ('走', 'Bộ tẩu: đi, chạy (起)')], ['一起去'],
         ['我们一起去吃饭吧。', '我和朋友一起看电影。'], 'h-yiqi.webp'),
 '出去': ('chūqu', 'đgt.', 'đi ra, ra ngoài', 'chuqu', [('凵', 'Bộ khảm (出)'), ('厶', 'Bộ khư (去)')], ['出去玩'],
         ['天气很好，我们出去玩吧。', '他出去了，一会儿就回来。'], 'h-chuqu.webp'),
 '洗': ('xǐ', 'đgt.', 'rửa, giặt', 'xi', [('氵', 'Bộ thủy: nước'), ('先', 'tiên (gợi âm)')], ['洗衣服'],
       ['妈妈在洗衣服。', '你去洗一下杯子吧。'], 'h-xi.webp'),
 '自己': ('zìjǐ', 'đt.', 'tự, tự mình, bản thân', 'ziji', [('自', 'Bộ tự: tự mình'), ('己', 'Bộ kỷ: bản thân')], [],
         ['这件衣服是我自己买的。', '你自己去吧。'], 'h-ziji.webp'),
 '拿': ('ná', 'đgt.', 'cầm, lấy', 'na', [('合', 'hợp: hợp lại'), ('手', 'Bộ thủ: tay')], ['自己拿'],
       ['我去拿水果。', '你拿的是什么书？'], 'h-na.webp'),
 '手': ('shǒu', 'dt.', 'tay', 'shou', [('手', 'Bộ thủ: tay'), ('扌', 'Bộ thủ (viết bên trái chữ)')], ['洗手'],
       ['吃饭前要洗手。', '你手里是什么？'], 'h-shou.webp'),
 '为什么': ('wèi shénme', 'đt.', 'tại sao', 'weishenme', [('丶', 'Bộ chủ: dấu chấm (为)'), ('亻', 'Bộ nhân đứng (什)')], [],
          ['你为什么不去？', '你为什么想去西安？'], 'h-weishenme.webp'),
 '不错': ('búcuò', 'tt.', 'không tồi, hay', 'bucuo', [('一', 'Bộ nhất (不)'), ('钅', 'Bộ kim: kim loại (错)')], ['很不错'],
         ['这家饭店的菜很不错。', '今天天气不错，我们出去玩吧。'], 'h-bucuo.webp'),
 '送': ('sòng', 'đgt.', 'đưa, tiễn, tặng', 'song', [('辶', 'Bộ sước: bước đi'), ('关', 'quan (phần chữ)')], ['送孩子'],
       ['爸爸开车送我去学校。', '这本书是朋友送我的。'], 'h-song.webp'),
 '回去': ('huíqu', 'đgt.', 'quay về, về', 'huiqu', [('囗', 'Bộ vi: vây quanh (回)'), ('厶', 'Bộ khư (去)')], ['回去吧'],
         ['太晚了，我们回去吧。', '你什么时候回去？'], 'h-huiqu.webp'),
 '每': ('měi', 'đt.', 'mỗi, hằng (ngày…)', 'mei', [('母', 'Bộ mẫu: mẹ (每)'), ('丿', 'Bộ phiệt: nét phẩy')], ['每天'],
       ['我每天早上七点起床。', '他每天都很忙。'], 'h-mei.webp'),
 '累': ('lèi', 'tt.', 'mệt', 'lei', [('田', 'Bộ điền: ruộng'), ('糸', 'Bộ mịch: sợi tơ')], ['很累'],
       ['工作太多了，我很累。', '你累不累？休息一下吧。'], 'h-lei.webp'),
}
TM1 = ['回来', '这么', '完']; TM2 = ['一起', '出去']; TM3 = ['洗', '自己', '拿', '手', '为什么', '不错']; TM4 = ['送', '回去', '每', '累', '西安']
ALLW = TM1 + TM2 + TM3 + TM4

def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=[x.replace('、', ', ') for x in z(py)], vi=z(vi), a=M + a + '.mp3')
K1 = [L('王一雪', '今天回来这么晚啊！', 'Jīntiān huílai zhème wǎn a!', 'Hôm nay anh về muộn thế!', 'k1-1'),
      L('刘明', ['工作太多了，', '下班的时候没做完。'], ['Gōngzuò tài duō le,', 'xiàbān de shíhou méi zuòwán.'], ['Nhiều việc quá,', 'đến giờ tan làm vẫn chưa làm xong.'], 'k1-2'),
      L('王一雪', ['菜都做好了，', '过来吃饭吧。'], ['Cài dōu zuòhǎo le,', 'guòlai chī fàn ba.'], ['Cơm nấu xong rồi,', 'anh ra ăn cơm đi.'], 'k1-3'),
      L('刘明', '我想休息一下，喝杯水。', 'Wǒ xiǎng xiūxi yíxià, hē bēi shuǐ.', 'Anh muốn nghỉ một lát, uống cốc nước đã.', 'k1-4'),
      L('王一雪', '好的。', 'Hǎo de.', 'Vâng ạ.', 'k1-5')]
K2 = [L('刘明', ['我们找个时间去旅游，', '怎么样？'], ['Wǒmen zhǎo ge shíjiān qù lǚyóu,', 'zěnmeyàng?'], ['Mình sắp xếp thời gian đi du lịch,', 'em thấy thế nào?'], 'k2-1'),
      L('王一雪', ['好啊，我也很想', '一起出去玩。'], ['Hǎo a, wǒ yě hěn xiǎng', 'yìqǐ chūqu wán.'], ['Hay quá, em cũng rất muốn', 'cùng đi chơi.'], 'k2-2'),
      L('刘明', '你想去哪儿？', 'Nǐ xiǎng qù nǎr?', 'Em muốn đi đâu?', 'k2-3'),
      L('王一雪', '我还没想好呢。', 'Wǒ hái méi xiǎnghǎo ne.', 'Em vẫn chưa nghĩ ra.', 'k2-4'),
      L('刘明', ['那你再想一想，', '你想好了，我来买票。'], ['Nà nǐ zài xiǎng yi xiǎng,', 'nǐ xiǎnghǎo le, wǒ lái mǎi piào.'], ['Vậy em nghĩ thêm đi,', 'em nghĩ xong thì anh mua vé.'], 'k2-5')]
K3 = [L('刘明', ['吃个苹果吧，', '我都洗好了。'], ['Chī ge píngguǒ ba,', 'wǒ dōu xǐhǎo le.'], ['Ăn quả táo đi,', 'anh rửa sạch rồi.'], 'k3-1'),
      L('王一雪', '好的。', 'Hǎo de.', 'Vâng ạ.', 'k3-2'),
      L('刘明', '就在桌子上，你自己拿。', 'Jiù zài zhuōzi shang, nǐ zìjǐ ná.', 'Ở trên bàn đấy, em tự lấy nhé.', 'k3-3'),
      L('王一雪', ['我去洗洗手。对了，', '我们去西安旅游，怎么样？'], ['Wǒ qù xǐxi shǒu. Duìle,', "wǒmen qù Xī'ān lǚyóu, zěnmeyàng?"],
        ['Em đi rửa tay đã. À đúng rồi,', 'mình đi Tây An du lịch, anh thấy thế nào?'], 'k3-4'),
      L('刘明', '为什么想去西安？', "Wèi shénme xiǎng qù Xī'ān?", 'Sao em muốn đi Tây An?', 'k3-5'),
      L('王一雪', ['我看了看网上的介绍，', '这个时候去西安很不错！'], ['Wǒ kànle kàn wǎngshang de jièshào,', "zhège shíhou qù Xī'ān hěn búcuò!"],
        ['Em xem qua giới thiệu trên mạng,', 'thời điểm này đi Tây An rất tuyệt!'], 'k3-6')]
P4 = [('早上，刘明开车送孩子去学校，', 'Buổi sáng, Lưu Minh lái xe đưa con đến trường,', M + 'k4-1.mp3'),
      ('送完孩子回家后，医院就来电话了，让他回去上班。', 'đưa con xong về nhà thì bệnh viện gọi điện đến, bảo anh ấy quay lại làm việc.', M + 'k4-2.mp3'),
      ('我觉得他这个月每天都很累，真想让他休息休息。', 'Tôi thấy tháng này ngày nào anh ấy cũng rất mệt, thật muốn để anh ấy nghỉ ngơi một chút.', M + 'k4-3.mp3')]
BK1 = ('在家门口', 'Ở cửa nhà, Lưu Minh mở cửa đi vào.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在客厅', 'Lưu Minh và Vương Nhất Tuyết trò chuyện trong phòng khách.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在客厅', 'Lưu Minh mời Nhất Tuyết ăn táo, hai người bàn chuyện đi du lịch.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('在家里', 'Ở nhà, Vương Nhất Tuyết gọi điện cho bạn thân.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
out = []
TEN = ('我想去西安旅游', "Wǒ xiǎng qù Xī'ān lǚyóu", 'Em muốn đi Tây An du lịch')
out.append(cover_hsk2('第三课', TEN[0], 'Bài 3 · ' + TEN[2]))
out.append(banner(B1, 3, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('为什么？', 'Hỏi và nói nguyên nhân của sự việc'), ('吃完 · 做好 · 看懂', 'Bổ ngữ kết quả'),
                                              ('想一想 · 看了看', 'Động từ lặp lại (1)(2): làm thử, làm một chút'), ('西安', 'Các điểm du lịch ở Tây An')]))
# 2. ôn tập Bài 2
V_MEAN.update({'公交车': 'xe buýt', '远': 'xa', '还是': 'tốt hơn là, thôi thì', '票': 'vé', '教室': 'phòng học'})
out.append(noi_tu('Ôn tập · 复习 Bài 2 · Nối từ', [('gōngjiāochē', '公交车'), ('yuǎn', '远'), ('háishi', '还是'), ('piào', '票'), ('jiàoshì', '教室')],
                  ['vé', 'phòng học', 'xe buýt', 'tốt hơn là, thôi thì', 'xa'], tab='sc'))
out.append(review_qa('车站有点儿远，我们怎么去？', '我们还是打车去吧。', ('hong', 'yaoyao')))
out.append(review_qa('你们学校有多少学生？', '有两万多名学生。', ('mac', 'yaoyao')))
# 3. khởi động: 热身 1 + 热身 2 → danh từ riêng 西安
G = [('洗', 'xǐ'), ('累', 'lèi'), ('拿', 'ná'), ('不错', 'búcuò')]
out.append(guess(G, [(3, M + 'ws-1.webp'), (0, M + 'ws-2.webp'), (1, M + 'ws-3.webp'), (2, M + 'ws-4.webp')]))
out.append(table_slide('Khởi động · 热身', '热身 2', 'Thêm danh từ thích hợp cho động từ (bấm để xem gợi ý).',
                       ['Động từ', 'Danh từ (gợi ý)', 'Cụm từ'],
                       [('送', '孩子', '送孩子'), ('拿', '手机', '拿手机'), ('做', '饭', '做饭'), ('吃', '苹果', '吃苹果'), ('洗', '手', '洗手'), ('看', '电影', '看电影')], tab='kw'))
out.append(proper_slide('西安'))
# 4. bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (3,))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
for h in TM1: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Bổ ngữ kết quả', 'V + 完 / 好 / 晚 / 对 / 懂: cho biết kết quả của hành động. Phủ định: 没(有) + V + bổ ngữ (bỏ 了).',
                     [('菜都做好了。', ['做好'], 'Cơm nấu xong rồi.'),
                      ('我吃完饭了。', ['吃完'], 'Tôi ăn cơm xong rồi.'),
                      ('小雪今天来晚了。', ['来晚'], 'Hôm nay Tiểu Tuyết đến muộn.'),
                      ('这几个字都写对了。', ['写对'], 'Mấy chữ này đều viết đúng.')],
                     note='✓ 我没吃完饭。　✗ 我没吃完饭了。　·　Hỏi: 你吃完饭了吗？'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in TM1 + ['西安']] + [('háishi', '还是')],
                  ['Tây An (cố đô Trung Quốc)', 'xong, hết', 'tốt hơn là, thôi thì', 'quay về, quay lại', 'như vậy, thế này']))
out += flash_slides(TM1, 'Bài khóa 1', 31)
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('刘明为什么回来晚了？', '工作太多了，下班的时候没做完。'), ('刘明现在想做什么？', '他想休息一下，喝杯水。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (3,))
out.append(den_luot2('Một bạn hỏi vì sao về muộn, một bạn trả lời.',
                     [('wangyixue', '今天回来这么晚啊！'), ('liuming', '___太多了，___没做完。')], '今天的事太多了，下班的时候没做完。',
                     ['Hôm nay về muộn thế!', '___ nhiều quá, ___ chưa làm xong.'], 'Hôm nay nhiều việc quá, đến giờ tan làm chưa làm xong.'))
# 5. bài khóa 2
out += bk('Bài khóa 2', BK2, K2, (3,))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
for h in TM2: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Động từ lặp lại (1)', 'A(一)A · ABAB · AAB: làm thử, làm một chút, giọng nhẹ nhàng (hay dùng trong khẩu ngữ).',
                     [('那你再想一想。', ['想一想'], 'Vậy em nghĩ thêm chút nữa.'),
                      ('我有点儿累，现在想休息休息。', ['休息休息'], 'Tôi hơi mệt, giờ muốn nghỉ ngơi một chút.'),
                      ('你能过来帮帮忙吗？', ['帮帮忙'], 'Bạn qua giúp một tay được không?'),
                      ('你去问问老师吧。', ['问问'], 'Bạn đi hỏi thầy giáo xem.')],
                     note='1 âm tiết: A(一)A 想一想 · 2 âm tiết: ABAB 休息休息 · li hợp: AAB 帮帮忙'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ('一起', '出去', '回来', '完', '这么')],
                  ['như vậy, thế này', 'cùng, cùng nhau', 'xong, hết', 'đi ra, ra ngoài', 'quay về, quay lại']))
out += flash_slides(TM2 + ['完', '这么', '回来', '西安'], 'Bài khóa 2', 32)
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('刘明想找时间做什么？', '他想找时间去旅游。'), ('王一雪想好去哪儿了吗？', '她还没想好呢。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (3,))
out.append(den_luot2('Rủ bạn đi chơi, bạn kia trả lời.',
                     [('liuming', '我们找个时间去___，怎么样？'), ('wangyixue', '好啊，我也很想一起___。')], '我们找个时间去看电影，怎么样？',
                     ['Mình sắp xếp thời gian đi ___, thế nào?', 'Hay quá, mình cũng rất muốn cùng ___.'], 'Mình sắp xếp thời gian đi xem phim, thế nào?'))
# 6. bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
for h in TM3: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Động từ lặp lại (2)', 'Việc đã xảy ra: A了A · AB了一下 · A了AB (了 đứng giữa).',
                     [('我看了看网上的介绍。', ['看了看'], 'Em đã xem qua giới thiệu trên mạng.'),
                      ('我休息了一下，现在觉得不累了。', ['休息了一下'], 'Tôi nghỉ một lát, giờ thấy không mệt nữa.'),
                      ('他昨天来帮了帮忙。', ['帮了帮忙'], 'Hôm qua anh ấy đến giúp một tay.'),
                      ('我在桌子上找了找，但没有。', ['找了找'], 'Tôi tìm trên bàn rồi, nhưng không có.')],
                     note='✓ 看了看　✗ 看看了　·　Động từ 2 âm tiết: 休息了一下 (không nói 休息了休息)'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in ('洗', '自己', '拿', '手', '不错')],
                  ['tay', 'không tồi, hay', 'rửa, giặt', 'cầm, lấy', 'tự, tự mình, bản thân']))
out += flash_slides(TM3, 'Bài khóa 3', 33)
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('苹果在哪儿？', '就在桌子上。'), ('王一雪为什么想去西安？', '她看了看网上的介绍，这个时候去西安很不错。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))
out.append(den_luot2('Hỏi vì sao bạn muốn đi một nơi, bạn kia trả lời.',
                     [('liuming', '你为什么想去___？'), ('wangyixue', '我看了看网上的介绍，___很不错！')], '你为什么想去北京？——我看了看网上的介绍，北京很不错！',
                     ['Sao bạn muốn đi ___?', 'Mình xem qua giới thiệu trên mạng, ___ rất hay!'], 'Sao bạn muốn đi Bắc Kinh? — Mình xem giới thiệu trên mạng, Bắc Kinh rất hay!'))
# 7. bài khóa 4 (đoạn văn)
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
for h in TM4[:-1]: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(noi_tu('Bài khóa 4 · Nối từ', [(V[h][0], h) for h in ('送', '回去', '每', '累', '为什么')],
                  ['mệt', 'tại sao', 'đưa, tiễn, tặng', 'mỗi, hằng (ngày…)', 'quay về, về']))
out += flash_slides(TM4, 'Bài khóa 4', 34)
out.append(qa_slide('Bài khóa 4', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?',
                    [('刘明今天没去医院上班。', '✗ 不对。医院来电话，让他回去上班了。'), ('今天早上是刘明送孩子去学校的。', '✓ 对。')], audio=BK4[3]))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))
out.append(den_luot2('Kể về một người thân trong gia đình em.',
                     [('wangyixue', '早上，___送___去___。'), ('liuming', '我觉得___每天都很累。')], '早上，妈妈开车送我去学校。我觉得妈妈每天都很累。',
                     ['Buổi sáng, ___ đưa ___ đến ___.', 'Tôi thấy ___ ngày nào cũng rất mệt.'], 'Buổi sáng mẹ lái xe đưa tôi đến trường. Tôi thấy ngày nào mẹ cũng rất mệt.'))
# 8. luyện tập
out.append(fill_slide('Bài tập tổng hợp · 练习', '选词填空 · Điền từ', 'Chọn từ điền vào chỗ trống.', ['一起', '送', '回去', '拿', '累'],
                      [('已经下班了，你为什么还不', '回去', '？'), ('他每天早上都', '送', '女朋友去上班。'), ('爸爸', '拿', '了一些水果给孩子。'),
                       ('我昨天晚上没睡好，今天觉得很', '累', '。'), ('我们每天', '一起', '坐公交车来学校。')]))
out.append(pic_fill('Bài tập tổng hợp · 练习', '看图说话', 'Dùng từ và ngữ pháp của bài, nói về các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '我去给你', '洗洗', '苹果。'), ('mt-2.webp', '他想', '休息休息', '。'),
                     ('mt-3.webp', '这本书她还没', '看完', '。'), ('mt-4.webp', '饭菜', '做好了', '。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 王一雪 · B 刘明',
                      'Nói vì sao hôm nay mình về muộn:', '工作太多了，下班的时候没做完。', 'Nhiều việc quá, đến giờ tan làm vẫn chưa làm xong.'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 刘明 · B 王一雪',
                      'Bàn nhau cùng đi chơi ở đâu:', '我们找个时间去旅游，怎么样？', 'Mình sắp xếp thời gian đi du lịch, thế nào?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 刘明 · B 王一雪',
                      'Dùng “为什么” hỏi bạn muốn đi du lịch ở đâu:', '为什么想去西安？', 'Sao bạn muốn đi Tây An?'))
out.append(speak_slide('Luyện nói · 课堂活动', 'Hỏi đáp', 'Hai bạn một nhóm hỏi nhau: có muốn đi du lịch không, muốn đi đâu, vì sao.',
                       [('你想去旅游吗？', 'Bạn có muốn đi du lịch không?'), ('我很想去旅游。', 'Mình rất muốn đi du lịch.'),
                        ('你想好去哪儿了吗？', 'Bạn nghĩ xong muốn đi đâu chưa?'), ('想好了，我想去西安。', 'Nghĩ xong rồi, mình muốn đi Tây An.'),
                        ('为什么想去西安？', 'Sao bạn muốn đi Tây An?')],
                       side=M + 'nhom-k3.webp', box_title='Hội thoại mẫu', rh=10.6, y0=26.0, zsz=28))
out.append(speak_slide('Luyện nói · 说一说', 'Bài nói mẫu', 'Em muốn đi du lịch ở đâu? Vì sao?',
                       [('我想和朋友一起去西安旅游。', 'Tôi muốn cùng bạn đi Tây An du lịch.'), ('我看了看网上的介绍，', 'Tôi đã xem qua giới thiệu trên mạng,'),
                        ('西安的菜很不错。', 'đồ ăn ở Tây An rất ngon.'), ('我们想坐火车去，', 'Chúng tôi muốn đi tàu hỏa,'),
                        ('玩五天再回来。', 'chơi năm ngày rồi về.')],
                       side=M + 'nhom-bia.webp', box_title='Bài nói mẫu', rh=10.6, y0=26.0))
# bài tập ngữ pháp
out.append(fill_slide('Ngữ pháp · 语法 · Bổ ngữ kết quả', '完成对话', 'Dùng bổ ngữ kết quả hoàn thành hội thoại.', [],
                      [('A：小明，你', '穿好', '衣服没有？　B：我穿好了。'), ('B：很好，这几个字都', '写对', '了。'),
                       ('A：这本书你', '看懂了吗', '？　B：没看懂。')], grammar=True))
out.append(fill_slide('Ngữ pháp · 语法 · Động từ lặp lại (1)', '完成对话', 'Dùng động từ lặp lại hoàn thành hội thoại.', [],
                      [('B：我也不知道，你去', '问问', '老师吧。'), ('B：你不认识？那我给你', '介绍介绍', '。'),
                       ('A：他的歌真好听！　B：是吗？让我', '听听', '。')], grammar=True))
out.append(fill_slide('Ngữ pháp · 语法 · Động từ lặp lại (2)', '完成对话', 'Dùng động từ lặp lại (việc đã xảy ra) hoàn thành hội thoại.', [],
                      [('B：我有点儿事，', '出去', '了一下。'), ('B：我在桌子上', '找了找', '，但没有。'),
                       ('B：我在房间', '看了看', '书。')], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['吃完', '我', '了', '饭'], '我吃完饭了。', 'Tôi ăn cơm xong rồi.'),
                                                   (['想一想', '你', '再', '吧'], '你再想一想吧。', 'Bạn nghĩ thêm chút nữa đi.'),
                                                   (['看了看', '我', '介绍', '网上的'], '我看了看网上的介绍。', 'Tôi đã xem qua giới thiệu trên mạng.')]))
# bộ thủ + tập viết (SBT tr.021: 三点水 氵 · 宝盖头 宀)
out.append(bo_thu([('汉', '氵 + 又', '→ hàn'), ('洗', '氵 + 先', '→ xǐ'), ('家', '宀 + 豕', '→ jiā'), ('完', '宀 + 元', '→ wán')],
                  '氵  宀', 'sāndiǎnshuǐ · bǎogàitóu', 'Các chữ có 氵 / 宀 liên quan đến gì?',
                  '氵 (三点水): nước — 汉, 洗 · 宀 (宝盖头): mái nhà, nhà cửa — 家, 完.'))
out.append(tap_viet([('汉', 'hàn', '汉字', '我每天都会写写汉字。'), ('洗', 'xǐ', '洗手', '饭前要洗洗手。'),
                     ('家', 'jiā', '在家', '你在家休息休息吧。'), ('完', 'wán', '做完', '我的工作做完了。')]))
# mở rộng từ (字词拓展 SBT tr.022): 书+桌子→书桌 · 洗+公交车→洗车 · 回来+中国→回国
out.append(compound_slide('Mở rộng từ · 字词拓展', '“桌子”中的“桌”、“公交车”中的“车”、“回来”中的“回”、“中国”中的“国” nghĩa là gì?',
                          [(('书', 'shū'), ('桌子', 'zhuōzi'), ('书桌', 'shūzhuō', 'bàn học')),
                           (('洗', 'xǐ'), ('公交车', 'gōngjiāochē'), ('洗车', 'xǐchē', 'rửa xe')),
                           (('回来', 'huílai'), ('中国', 'Zhōngguó'), ('回国', 'huí guó', 'về nước'))]))
out.append(fill_slide('Mở rộng từ · 字词拓展', '做一做', 'Dùng từ mới vừa học hoàn thành câu.', ['书桌', '洗车', '回国'],
                      [('明天有雨，你别去', '洗车', '了。'), ('我的', '书桌', '是在网上买的。'), ('安妮有点儿事，她明天要', '回国', '。')]))
# từ vựng mở rộng: bổ ngữ kết quả thường gặp
out.append(table_slide('Từ vựng mở rộng · 结果补语', 'V + bổ ngữ', 'Các bổ ngữ kết quả thường gặp (bấm để xem ví dụ).',
                       ['Bổ ngữ', 'Nghĩa', 'Ví dụ'],
                       [('完 wán', 'xong', '做完 · 吃完 · 看完'), ('好 hǎo', 'xong, tốt', '做好 · 洗好 · 想好'), ('懂 dǒng', 'hiểu', '看懂 · 听懂'),
                        ('对 duì', 'đúng', '写对 · 说对'), ('错 cuò', 'sai', '写错 · 说错'), ('到 dào', 'được, tới', '找到 · 买到')], tab='sc'))
out.append(speak_slide('Văn hóa · 西安的旅游景点', 'Tây An', 'Các điểm du lịch nổi tiếng ở Tây An.',
                       [('1. 十三朝古都', 'Cố đô của 13 triều đại, hơn 3.000 năm lịch sử'), ('2. 兵马俑', 'Tượng binh mã thời Tần — di sản thế giới'),
                        ('3. 钟楼', 'Tháp Chuông ở trung tâm thành phố'), ('4. 古城墙', 'Tường thành cổ, có thể đạp xe vòng quanh')],
                       side=M + 'vh-xian.webp', box_title='西安', rh=12.0, y0=27.0))
# 9. tổng kết, 生词表, BTVN, tạm biệt
out.append(tong_ket(TM1 + TM2 + TM3, TM4[:-1], [('V + 完/好/懂 (bổ ngữ kết quả)', '我吃完饭了。'), ('A(一)A · ABAB · AAB', '我想休息休息。'),
                                              ('A了A · AB了一下', '我看了看网上的介绍。')], 'Phần 1', 'Phần 2', '西安'))
out.append(vocab_table('生词表 · Tổng hợp từ vựng', ALLW, 1))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Quay video đọc phân vai một bài khóa của bài 3',
                       '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Viết 5 câu: em muốn đi du lịch ở đâu, vì sao (dùng 为什么, 看了看)', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở buổi Tổng kết 1'))
finish(out)
