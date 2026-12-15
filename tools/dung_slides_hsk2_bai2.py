"""HSK 2 · Bài 2 · 还是打车去北大吧 — dựng Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py).
Nội dung theo PPT vàng của cô (第二课_还是打车去北大吧_.pptx); bộ thủ, tập viết, mở rộng từ theo SBT tr.011–012.
Tư liệu: python3 tools/chuan_bi_hsk2_bai2.py (chạy trước). Ví dụ chỉ dùng từ HSK 1 + Bài 1 + từ đứng trước trong bài (kiểm bằng tu_hsk2)."""
import os
os.environ['YY_KEY'] = '2'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())

LEX.update({
 '白家月': 'Bái Jiāyuè', '安妮': 'Ānnī', '家月': 'Jiāyuè', '服务员': 'fúwùyuán', '李文': 'Lǐ Wén', '天中': 'Tiānzhōng',
 '北京大学': 'Běijīng Dàxué', '北大': 'Běidà', '公交车': 'gōngjiāochē', '但': 'dàn', '车站': 'chēzhàn', '远': 'yuǎn', '打车': 'dǎchē',
 '还是': 'háishi', '啊': 'a', '万': 'wàn', '名': 'míng', '网上': 'wǎngshang', '外国': 'wàiguó', '间': 'jiān', '教室': 'jiàoshì',
 '票': 'piào', '别': 'bié', '过来': 'guòlai', '坐公交车': 'zuò gōngjiāochē', '到车站': 'dào chēzhàn', '很远': 'hěn yuǎn', '不远': 'bù yuǎn',
 '打车去': 'dǎchē qù', '还是……吧': 'háishi……ba', '真多啊': 'zhēn duō a', '一万': 'yíwàn', '四万多': 'sìwàn duō', '三名': 'sān míng',
 '在网上': 'zài wǎngshang', '外国人': 'wàiguó rén', '一间': 'yì jiān', '去教室': 'qù jiàoshì', '电影票': 'diànyǐngpiào', '买票': 'mǎi piào',
 '别走': 'bié zǒu', '别看': 'bié kàn', '过来吧': 'guòlai ba', '过来一下': 'guòlai yíxià',
})
REVIEW_TITLE = 'Ôn tập · 复习 Bài 1'

V = {
 '北京大学': ('Běijīng Dàxué', 'dt. riêng', 'Đại học Bắc Kinh (北大)', 'beida', [('大', 'Bộ đại: to lớn (大)'), ('子', 'Bộ tử: con (学)')], [], [], 'h-beida.webp'),
 '公交车': ('gōngjiāochē', 'dt.', 'xe buýt', 'gongjiaoche', [('八', 'Bộ bát (公)'), ('车', 'Bộ xa: xe (车)')], ['坐公交车'],
          ['我坐公交车去学校。', '这儿有到北京大学的公交车吗？'], 'h-gongjiaoche.webp'),
 '但': ('dàn', 'liên từ', 'nhưng', 'dan', [('亻', 'Bộ nhân đứng: người'), ('旦', 'đán (gợi âm)')], [],
       ['我想去，但我没有时间。', '这件衣服很好看，但太贵了。'], 'h-dan.webp'),
 '车站': ('chēzhàn', 'dt.', 'trạm xe, bến xe', 'chezhan', [('车', 'Bộ xa: xe (车)'), ('立', 'Bộ lập: đứng (站)')], ['到车站'],
         ['车站就在那儿。', '我在车站接你。'], 'h-chezhan.webp'),
 '远': ('yuǎn', 'tt.', 'xa', 'yuan', [('辶', 'Bộ sước: bước đi'), ('元', 'nguyên (gợi âm)')], ['很远', '不远'],
       ['你家远不远？', '车站不远，十多分钟就到了。'], 'h-yuan.webp'),
 '打车': ('dǎchē', 'đgt.', 'gọi taxi, bắt taxi', 'dache', [('扌', 'Bộ thủ: tay (打)'), ('车', 'Bộ xa: xe (车)')], ['打车去'],
         ['这儿好打车吗？', '我们打车去学校吧。'], 'h-dache.webp'),
 '还是': ('háishi', 'phó từ', 'tốt hơn là, thôi thì', 'haishi', [('辶', 'Bộ sước: bước đi (还)'), ('日', 'Bộ nhật: mặt trời (是)')], ['还是……吧'],
         ['我们还是打车去吧。', '太晚了，你还是明天去吧。'], 'h-haishi.webp'),
 '啊': ('a', 'trợ từ', 'quá, thật (cảm thán)', 'a', [('口', 'Bộ khẩu: miệng'), ('阿', 'a (gợi âm)')], ['真多啊'],
       ['学校里人真多啊！', '是啊，今天真冷！'], 'h-a.webp'),
 '万': ('wàn', 'số từ', 'vạn, mười nghìn', 'wan', [('一', 'Bộ nhất: một'), ('丿', 'Bộ phiệt: nét phẩy')], ['一万', '四万多'],
       ['这个电脑一万多块钱。', '我们学校有一万多个学生。'], 'h-wan.webp'),
 '名': ('míng', 'lượng từ', '(lượng từ chỉ người)', 'ming', [('夕', 'Bộ tịch: buổi tối'), ('口', 'Bộ khẩu: miệng')], ['三名'],
       ['我们学校有二十名老师。', '北京大学有四万多名学生。'], 'h-ming.webp'),
 '网上': ('wǎngshang', 'dt.', 'trên mạng', 'wangshang', [('冂', 'Bộ quynh (网)'), ('一', 'Bộ nhất (上)')], ['在网上'],
         ['妈妈喜欢在网上买东西。', '是网上说的。'], 'h-wangshang.webp'),
 '外国': ('wàiguó', 'dt.', 'nước ngoài', 'waiguo', [('夕', 'Bộ tịch: buổi tối (外)'), ('囗', 'Bộ vi: vây quanh (国)')], ['外国人'],
         ['学校里有很多外国学生。', '白家月是外国人。'], 'h-waiguo.webp'),
 '间': ('jiān', 'lượng từ', 'gian, phòng', 'jian', [('门', 'Bộ môn: cửa'), ('日', 'Bộ nhật: mặt trời')], ['一间'],
       ['这儿有二十多间房间。', '我们去看看那间房间吧。'], 'h-jian.webp'),
 '教室': ('jiàoshì', 'dt.', 'phòng học', 'jiaoshi', [('攵', 'Bộ phộc (教)'), ('宀', 'Bộ miên: mái nhà (室)')], ['去教室'],
         ['那边就有一间教室。', '老师在教室里。'], 'h-jiaoshi.webp'),
 '票': ('piào', 'dt.', 'vé', 'piao', [('西', 'Bộ á (西)'), ('示', 'Bộ thị: bày tỏ')], ['电影票', '买票'],
       ['他们卖的电影票很便宜。', '你买票了吗？'], 'h-piao.webp'),
 '别': ('bié', 'phó từ', 'đừng', 'bie', [('口', 'Bộ khẩu: miệng'), ('刂', 'Bộ đao đứng: dao')], ['别看'],
       ['别看电视了。', '还是别看电影了。'], 'h-bie.webp'),
 '过来': ('guòlai', 'đgt.', 'qua đây, lại đây', 'guolai', [('辶', 'Bộ sước: bước đi (过)'), ('来', 'lai: đến')], ['过来吧', '过来一下'],
         ['你过来一下。', '我们有时间还想再过来。'], 'h-guolai.webp'),
}
# thẻ Từ mới / nối từ / thẻ lật / 生词表 / tổng kết: thứ tự sách (北京大学 ở bảng từ 1); slide giảng từng từ: thứ tự PPT của cô
TM1 = ['公交车', '但', '车站', '远', '打车', '还是', '北京大学']; TM2 = ['啊', '万', '名', '网上', '外国', '间', '教室']; TM3 = ['票', '别']; TM4 = ['过来']
ALLW = TM1 + TM2 + TM3 + TM4

def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=[x.replace('、', ', ') for x in z(py)], vi=z(vi), a=M + a + '.mp3')
K1 = [L('白家月', ['请问，这儿有到北京大学的', '公交车吗？'], ['Qǐngwèn, zhèr yǒu dào Běijīng Dàxué de', 'gōngjiāochē ma?'],
        ['Xin hỏi, ở đây có xe buýt đến', 'Đại học Bắc Kinh không ạ?'], 'k1-1'),
      L('服务员', '有，但车站有点儿远。', 'Yǒu, dàn chēzhàn yǒudiǎnr yuǎn.', 'Có, nhưng trạm xe hơi xa.', 'k1-2'),
      L('白家月', '这儿好打车吗？', 'Zhèr hǎo dǎchē ma?', 'Ở đây có dễ bắt taxi không ạ?', 'k1-3'),
      L('服务员', '好打车。', 'Hǎo dǎchē.', 'Dễ bắt lắm.', 'k1-4'),
      L('白家月', ['谢谢。安妮，', '我们还是打车去吧。'], ['Xièxie. Ānnī,', 'wǒmen háishi dǎchē qù ba.'], ['Cảm ơn chị. An Ni,', 'mình bắt taxi đi thôi.'], 'k1-5'),
      L('安妮', '好，没问题。', 'Hǎo, méi wèntí.', 'Ừ, không vấn đề gì.', 'k1-6')]
K2 = [L('白家月', '学校里人真多啊！', 'Xuéxiào li rén zhēn duō a!', 'Trong trường đông người thật!', 'k2-1'),
      L('安妮', ['是啊，北京大学有', '四万多名学生呢！'], ['Shì a, Běijīng Dàxué yǒu', 'sìwàn duō míng xuésheng ne!'], ['Đúng vậy, Bắc Đại có', 'hơn 40.000 sinh viên đấy!'], 'k2-2'),
      L('白家月', '你是怎么知道的？', 'Nǐ shì zěnme zhīdào de?', 'Sao cậu biết?', 'k2-3'),
      L('安妮', ['是网上说的，网上还说北京大学', '有三千多名外国学生。'], ['Shì wǎngshang shuō de, wǎngshang hái shuō Běijīng Dàxué', 'yǒu sānqiān duō míng wàiguó xuésheng.'],
        ['Trên mạng nói thế, còn nói Bắc Đại', 'có hơn 3.000 sinh viên nước ngoài.'], 'k2-4'),
      L('白家月', '我也想来这儿学习。', 'Wǒ yě xiǎng lái zhèr xuéxí.', 'Mình cũng muốn đến đây học.', 'k2-5'),
      L('安妮', ['那边就有一间教室，', '我们去看一下吧。'], ['Nàbiān jiù yǒu yì jiān jiàoshì,', 'wǒmen qù kàn yíxià ba.'], ['Bên kia có một phòng học,', 'chúng mình đi xem thử đi.'], 'k2-6')]
K3 = [L('安妮', ['家月，你看，', '学校里有家电影院！'], ['Jiāyuè, nǐ kàn,', 'xuéxiào li yǒu jiā diànyǐngyuàn!'], ['Gia Nguyệt, cậu xem,', 'trong trường có rạp chiếu phim!'], 'k3-1'),
      L('白家月', '是啊，电影院还不小。', 'Shì a, diànyǐngyuàn hái bù xiǎo.', 'Ừ, rạp cũng không nhỏ đâu.', 'k3-2'),
      L('安妮', '他们卖的电影票也很便宜。', 'Tāmen mài de diànyǐngpiào yě hěn piányi.', 'Vé xem phim họ bán cũng rẻ lắm.', 'k3-3'),
      L('白家月', '天啊！有的还不到二十块钱。', 'Tiān a! Yǒude hái bú dào èrshí kuài qián.', 'Trời ơi! Có vé còn chưa tới 20 tệ.', 'k3-4'),
      L('安妮', '那你想不想去看个电影？', 'Nà nǐ xiǎng bu xiǎng qù kàn ge diànyǐng?', 'Vậy cậu có muốn đi xem phim không?', 'k3-5'),
      L('白家月', ['还是别看电影了，', '北京大学就很好看！'], ['Háishi bié kàn diànyǐng le,', 'Běijīng Dàxué jiù hěn hǎokàn!'], ['Thôi đừng xem phim nữa,', 'Bắc Đại đã đẹp lắm rồi!'], 'k3-6')]
P4 = [('北京大学很大，有四万多名学生。', 'Bắc Đại rất rộng, có hơn 40.000 sinh viên.', M + 'k4-1.mp3'),
      ('学校很漂亮，里边还有家电影院，电影票也不贵，', 'Trường rất đẹp, bên trong còn có rạp chiếu phim, vé cũng không đắt,', M + 'k4-2.mp3'),
      ('我们有时间还想再过来看个电影。', 'có thời gian bọn mình còn muốn quay lại xem phim.', M + 'k4-3.mp3')]
BK1 = ('在宾馆前台', 'Ở quầy lễ tân khách sạn, Bạch Gia Nguyệt và An Ni hỏi nhân viên phục vụ.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在北京大学', 'Ở Đại học Bắc Kinh, Gia Nguyệt và An Ni đang tham quan trường.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在北京大学', 'Gia Nguyệt và An Ni thấy một rạp chiếu phim trong trường.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('在北京大学门口', 'Ở cổng Đại học Bắc Kinh, Bạch Gia Nguyệt nhắn tin cho Trần Thiên Trung.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
out = []
TEN = ('还是打车去北大吧', 'Háishi dǎchē qù Běidà ba', 'Thôi thì bắt taxi đến Bắc Đại đi')
out.append(cover_hsk2('第二课', TEN[0], 'Bài 2 · ' + TEN[2]))
out.append(banner(B1, 2, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('还是……吧', 'Mẫu “还是……吧”: chọn cách tốt hơn'), ('四万多 · 五块多', 'Dùng “多” nói số ước lượng (hơn…)'),
                                              ('他们卖的电影票', 'Cụm động từ / chủ vị làm định ngữ'), ('北京大学', 'Giới thiệu trường học · Đại học Bắc Kinh')]))
# 2. ôn tập Bài 1
V_MEAN.update({'接': 'đón', '旅游': 'du lịch', '帮忙': 'giúp đỡ', '已经': 'đã', '介绍': 'giới thiệu'})
out.append(noi_tu('Ôn tập · 复习 Bài 1 · Nối từ', [('jiē', '接'), ('lǚyóu', '旅游'), ('bāngmáng', '帮忙'), ('yǐjīng', '已经'), ('jièshào', '介绍')],
                  ['giới thiệu', 'đã', 'đón', 'giúp đỡ', 'du lịch'], tab='sc'))
out.append(review_qa('你是第一次来河内吗？', '不是，这是我第二次来。', ('hong', 'yaoyao')))
out.append(review_qa('你是什么时候到的？', '我是今天早上到的。', ('mac', 'yaoyao')))
# 3. khởi động: 热身 1 + 热身 2 → danh từ riêng 北京大学
G = [('票', 'piào'), ('教室', 'jiàoshì'), ('打车', 'dǎchē'), ('公交车', 'gōngjiāochē')]
out.append(guess(G, [(3, M + 'ws-1.webp'), (2, M + 'ws-2.webp'), (1, M + 'ws-3.webp'), (0, M + 'ws-4.webp')]))
out.append(table_slide('Khởi động · 热身', '热身 2', 'Trong các tình huống sau, em thích cách nào hơn?',
                       ['Tình huống', 'Cách 1 / Cách 2', 'Em chọn (gợi ý)'],
                       [('去旅游的时候', '坐火车去|坐公交车去', '我还是坐火车去吧。'), ('很晚下班的时候', '回家做饭|去饭店吃饭', '我还是去饭店吃饭吧。'),
                        ('星期六的晚上', '在家休息|去看电影', '我还是在家休息吧。')], tab='kw'))
out.append(proper_slide('北京大学'))
# 4. bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (3,))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
for h in TM1[:-1]: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · 还是……吧', 'Tình huống → 还是 + cách tốt hơn + 吧: khuyên, đề nghị chọn cách tốt hơn.',
                     [('车站有点儿远，我们还是打车去吧。', ['还是', '吧'], 'Trạm xe hơi xa, mình bắt taxi đi thôi.'),
                      ('那件衣服很好看，还是买那件吧。', ['还是', '吧'], 'Cái áo kia đẹp hơn, mua cái đó đi.'),
                      ('你第一次去北京，还是找个人接你吧。', ['还是', '吧'], 'Lần đầu bạn đi Bắc Kinh, nên tìm người đón đi.'),
                      ('明天有雨，我们还是今天去吧。', ['还是', '吧'], 'Mai có mưa, mình đi hôm nay thôi.')],
                     note='还是……吧: thôi thì… đi　·　A 还是 B？: A hay B? (câu hỏi lựa chọn)'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in ('公交车', '但', '车站', '远', '打车')],
                  ['xa', 'gọi taxi, bắt taxi', 'xe buýt', 'trạm xe, bến xe', 'nhưng']))
out += flash_slides(TM1, 'Bài khóa 1', 21)
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('白家月和安妮想去哪儿？', '她们想去北京大学。'), ('她们怎么去那儿？', '她们打车去。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (3,))
out.append(den_luot2('Hai bạn một nhóm: hỏi đường đến một nơi rồi chọn cách đi.',
                     [('baijiayue', '请问，这儿有到___的公交车吗？'), ('fuwuyuan', '有，但___。')], '请问，这儿有到学校的公交车吗？——有，但车站有点儿远。',
                     ['Xin hỏi, ở đây có xe buýt đến ___ không?', 'Có, nhưng ___.'], 'Xin hỏi, ở đây có xe buýt đến trường không? — Có, nhưng trạm hơi xa.'))
# 5. bài khóa 2
out += bk('Bài khóa 2', BK2, K2, (3,))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
for h in TM2: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Số ước lượng “多”', '多 = hơn, có lẻ. Số tròn chục: số + 多 + lượng từ · Số 1–9: số + lượng từ + 多.',
                     [('北京大学有四万多名学生呢！', ['多'], 'Bắc Đại có hơn 40.000 sinh viên đấy!'),
                      ('教室里有二十多个学生。', ['多'], 'Trong lớp có hơn 20 học sinh.'),
                      ('这两个苹果五块多钱。', ['多'], 'Hai quả táo này hơn 5 tệ.'),
                      ('小狗一岁多了。', ['多'], 'Chú chó con hơn một tuổi rồi.')],
                     note='✓ 二十多个学生　✗ 二十个多学生　·　✓ 五块多钱　✗ 五多块钱'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ('万', '名', '网上', '外国', '教室')],
                  ['phòng học', 'nước ngoài', 'vạn, mười nghìn', 'trên mạng', '(lượng từ chỉ người)']))
out += flash_slides(TM2 + ['还是', '远'], 'Bài khóa 2', 22)
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('北京大学有多少学生？', '北京大学有四万多名学生。'), ('白家月想在北京大学做什么？', '她想在北京大学学习。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (3,))
out.append(den_luot2('Giới thiệu trường của em có bao nhiêu học sinh.',
                     [('baijiayue', '你们学校有多少学生？'), ('anni', '我们学校有___多名学生。')], '我们学校有两万多名学生，还有一千多名外国学生。',
                     ['Trường các bạn có bao nhiêu học sinh?', 'Trường mình có hơn ___ học sinh.'], 'Trường mình có hơn 20.000 sinh viên, còn có hơn 1.000 sinh viên nước ngoài.'))
# 6. bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
for h in TM3: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Định ngữ “……的”', 'Cụm động từ / cụm chủ vị + 的 + danh từ. Định ngữ luôn đứng TRƯỚC danh từ (ngược tiếng Việt).',
                     [('他们卖的电影票很便宜。', ['他们卖的'], 'Vé xem phim họ bán rất rẻ.'),
                      ('学中文的学生很多。', ['学中文的'], 'Học sinh học tiếng Trung rất đông.'),
                      ('这是朋友给我的杯子。', ['朋友给我的'], 'Đây là cái cốc bạn tặng tôi.'),
                      ('妈妈做的菜很好吃。', ['妈妈做的'], 'Món mẹ nấu rất ngon.')],
                     note='(S +) V + 的 + N　·　“vé xem phim họ bán” → 他们卖的电影票'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in ('票', '别', '间', '啊', '还是')],
                  ['quá, thật (cảm thán)', 'vé', 'tốt hơn là, thôi thì', 'đừng', 'gian, phòng']))
out += flash_slides(TM3 + ['间', '啊', '打车'], 'Bài khóa 3', 23)
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('安妮说北京大学里有什么？', '北京大学里有家电影院。'), ('电影票贵不贵？', '不贵，有的还不到二十块钱。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))
out.append(den_luot2('Bạn rủ đi xem phim — em từ chối nhẹ nhàng.',
                     [('anni', '你想不想去看个电影？'), ('baijiayue', '还是别___了，___。')], '还是别看电影了，我们去吃饭吧。',
                     ['Bạn có muốn đi xem phim không?', 'Thôi đừng ___ nữa, ___.'], 'Thôi đừng xem phim nữa, chúng mình đi ăn đi.'))
# 7. bài khóa 4 (tin nhắn, đoạn văn)
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
for h in TM4: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(noi_tu('Bài khóa 4 · Nối từ', [(V[h][0], h) for h in ('过来', '北京大学', '票', '外国', '网上')],
                  ['trên mạng', 'vé', 'qua đây, lại đây', 'nước ngoài', 'Đại học Bắc Kinh (北大)']))
out += flash_slides(['过来', '北京大学', '别', '名', '万', '但'], 'Ôn từ · Cả bài', 24)
out.append(qa_slide('Bài khóa 4', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?',
                    [('北京大学有四万多名外国学生。', '✗ 不对。北京大学有三千多名外国学生。'), ('白家月和安妮现在要在北京大学看电影。', '✗ 不对。她们有时间还想再过来看个电影。')], audio=BK4[3]))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))
out.append(den_luot2('Nhắn tin kể về một trường đại học em biết.',
                     [('baijiayue', '___很大，有___多名学生。'), ('anni', '我们有时间还想再过来___。')], '河内大学很大，有两万多名学生。',
                     ['___ rất rộng, có hơn ___ sinh viên.', 'Có thời gian bọn mình còn muốn quay lại ___.'], 'ĐH Hà Nội rất rộng, có hơn 20.000 sinh viên.'))
# 8. luyện tập
out.append(fill_slide('Bài tập tổng hợp · 练习', '选词填空 · Điền từ', 'Chọn từ điền vào chỗ trống.', ['但', '间', '车站', '打车', '过来'],
                      [('你家太远了，我们是', '打车', '过来的。'), ('那是一', '间', '大教室，我们明天要去那儿上课。'), ('李文让我去接他的朋友，', '但', '我太忙了，没时间。'),
                       ('请问，去北京大学的', '车站', '在哪儿？'), ('家月，我想请你', '过来', '帮个忙，你有时间吗？')]))
out.append(pic_fill('Bài tập tổng hợp · 练习', '看图说话', 'Dùng từ và ngữ pháp của bài, nói về các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '你', '还是', '在家吃早饭吧。'), ('mt-2.webp', '这件衣服', '两百多', '块钱。'),
                     ('mt-3.webp', '我们', '还是别', '去找他玩了。'), ('mt-4.webp', '这个老师', '二十多', '岁。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 白家月 · B 服务员',
                      'Một bạn hỏi đường, một bạn trả lời:', '请问，这儿有到北京大学的公交车吗？', 'Xin hỏi, ở đây có xe buýt đến Đại học Bắc Kinh không ạ?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 白家月 · B 安妮',
                      'Giới thiệu trường mình: có bao nhiêu học sinh?', '我们学校有两万多名学生。', 'Trường mình có hơn 20.000 sinh viên.'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 安妮 · B 白家月',
                      'Bàn xem cuối tuần làm gì (还是……吧 / 还是别……了):', '还是别看电影了，我们去吃饭吧。', 'Thôi đừng xem phim nữa, chúng mình đi ăn đi.'))
out.append(speak_slide('Luyện nói · 课堂活动', 'Đóng vai', 'Một bạn hỏi đường đến rạp chiếu phim, một bạn trả lời.',
                       [('这儿有到电影院的公交车吗？', 'Ở đây có xe buýt đến rạp phim không?'), ('有，但车站有点儿远。', 'Có, nhưng trạm hơi xa.'),
                        ('这儿好打车吗？', 'Ở đây dễ bắt taxi không?'), ('好打车，十多分钟就到了。', 'Dễ lắm, hơn mười phút là tới.'),
                        ('那我还是打车去吧。', 'Vậy tôi bắt taxi đi thôi.')],
                       side=M + 'nhom-k1.webp', box_title='Hội thoại mẫu', rh=10.6, y0=26.0, zsz=27))
out.append(speak_slide('Luyện nói · 说一说', 'Bài nói mẫu', 'Giới thiệu về trường của em (ở đâu, có bao nhiêu học sinh, có gì).',
                       [('我的学校在河内，很大。', 'Trường em ở Hà Nội, rất rộng.'), ('有两万多名学生。', 'Có hơn 20.000 sinh viên.'),
                        ('学校里有很多教室。', 'Trường có nhiều phòng học.'), ('我坐公交车去学校。', 'Em đi xe buýt đến trường.'),
                        ('我很喜欢我的学校。', 'Em rất thích trường của em.')],
                       side=M + 'nhom-k2.webp', box_title='Bài nói mẫu', rh=10.6, y0=26.0, zsz=27))
# bài tập ngữ pháp (完成对话 của 小语讲堂)
out.append(fill_slide('Ngữ pháp · 语法 · 还是……吧', '完成对话', 'Dùng “还是……吧” hoàn thành hội thoại (đáp án gợi ý).', [],
                      [('B：打车太贵了，', '我还是坐公交车去吧', '。'), ('A：我今天太忙了，你', '还是找天中帮忙吧', '。'),
                       ('A：明天有雨，我们', '还是今天去吧', '。')], grammar=True))
out.append(fill_slide('Ngữ pháp · 语法 · 多', '完成对话', 'Dùng “多” hoàn thành hội thoại (đáp án gợi ý).', [],
                      [('A：你这件衣服多少钱？　B：', '两百多块钱', '。'), ('A：家里还有苹果吗？　B：还有', '十多个', '。'),
                       ('A：你家的小狗几岁了？　B：', '一岁多了', '。')], grammar=True))
out.append(fill_slide('Ngữ pháp · 语法 · ……的 + N', '完成对话', 'Dùng định ngữ “……的” hoàn thành hội thoại (đáp án gợi ý).', [],
                      [('A：这是谁', '买', '的苹果？　B：我买的，很好吃。'), ('A：我觉得', '你买的衣服', '很好看。'),
                       ('A：', '你觉得我做的菜好吃吗', '？　B：很好吃。')], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['还是', '我们', '打车去', '吧'], '我们还是打车去吧。', 'Mình bắt taxi đi thôi.'),
                                                   (['多', '有', '学校', '一万', '名学生'], '学校有一万多名学生。', 'Trường có hơn 10.000 học sinh.'),
                                                   (['卖的', '他们', '很便宜', '电影票'], '他们卖的电影票很便宜。', 'Vé xem phim họ bán rất rẻ.')]))
# bộ thủ + tập viết (SBT tr.011: 门字框 门 · 走之旁 辶)
out.append(bo_thu([('间', '门 + 日', '→ jiān'), ('问', '门 + 口', '→ wèn'), ('过', '辶 + 寸', '→ guò'), ('远', '辶 + 元', '→ yuǎn')],
                  '门  辶', 'ménzìkuàng · zǒuzhīpáng', 'Các chữ có 门 / 辶 liên quan đến gì?',
                  '门 (门字框): cửa, gian phòng — 间, 问 · 辶 (走之旁): đi lại, khoảng cách — 过, 远.'))
out.append(tap_viet([('间', 'jiān', '二十间', '这儿有二十多间教室。'), ('问', 'wèn', '问一下', '你还是问一下老师吧。'),
                     ('过', 'guò', '过来', '你还是过来吧。'), ('远', 'yuǎn', '不远', '不远，十多分钟就到了。')]))
# mở rộng từ (字词拓展 SBT tr.012): 公交车+车站→公交站 · 火车+车站→火车站 · 下+次→下次
out.append(compound_slide('Mở rộng từ · 字词拓展', '“公交车”中的“公交”、“车站”中的“站” nghĩa là gì?',
                          [(('公交车', 'gōngjiāochē'), ('车站', 'chēzhàn'), ('公交站', 'gōngjiāozhàn', 'trạm xe buýt')),
                           (('火车', 'huǒchē'), ('车站', 'chēzhàn'), ('火车站', 'huǒchēzhàn', 'ga tàu hỏa')),
                           (('下', 'xià'), ('次', 'cì'), ('下次', 'xià cì', 'lần sau'))]))
out.append(fill_slide('Mở rộng từ · 字词拓展', '做一做', 'Dùng từ mới vừa học hoàn thành câu.', ['公交站', '火车站', '下次'],
                      [('我们还是', '下次', '再去饭店吃饭吧。'), ('前边有个', '公交站', '，我们去看一下有没有到学校的车。'),
                       ('现在九点多了，打车去', '火车站', '吧。')]))
# từ vựng mở rộng: bản đồ trường + số lớn
s = base('Từ vựng mở rộng · 校园里有什么？', 'sc')
s['els'].append(IMG(M + 'mr-ditu.webp', 6.0, 16.5, 88.0, 74.0, n='Bản đồ trường'))
out.append(s)
out.append(table_slide('Từ vựng mở rộng · 大数字怎么说？', 'Số lớn', 'Đọc các số sau bằng tiếng Trung (bấm để hiện).',
                       ['Số', 'Chữ Hán', 'Phiên âm · nghĩa'],
                       [('1.000', '一千', 'yìqiān · một nghìn'), ('10.000', '一万', 'yíwàn · mười nghìn'), ('40.000', '四万', 'sìwàn · bốn mươi nghìn'),
                        ('3.000+', '三千多', 'sānqiān duō · hơn ba nghìn'), ('40.000+', '四万多', 'sìwàn duō · hơn bốn vạn')], tab='sc'))
out.append(speak_slide('Văn hóa · 中国著名学府——北京大学', 'Bắc Đại', 'Đại học Bắc Kinh — ngôi trường danh tiếng của Trung Quốc.',
                       [('1. 简称“北大”', 'Gọi tắt là “Bắc Đại”'), ('2. 1898年建校', 'Thành lập năm 1898'),
                        ('3. 四万多名学生', 'Hơn 40.000 sinh viên, hơn 3.000 SV nước ngoài'), ('4. 未名湖 · 博雅塔', 'Hồ Vị Danh, tháp Bác Nhã — cảnh đẹp nổi tiếng')],
                       side=M + 'vh-beida.webp', box_title='北京大学', rh=12.0, y0=27.0))
# 9. tổng kết, 生词表, BTVN, tạm biệt
out.append(tong_ket(TM1, TM2 + TM3 + TM4, [('还是……吧', '我们还是打车去吧。'), ('số + 多 + LT / số + LT + 多', '四万多名学生 · 五块多钱'),
                                             ('(S +) V + 的 + N', '他们卖的电影票很便宜。')], 'Phần 1', 'Phần 2', '北京大学'))
out.append(vocab_table('生词表 · Tổng hợp từ vựng', ALLW, 1))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Quay video đọc phân vai một bài khóa của bài 2',
                       '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Viết 5 câu giới thiệu trường của em (dùng 多, 还是……吧)', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 3'))
finish(out)
