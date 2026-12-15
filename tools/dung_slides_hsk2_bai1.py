"""HSK 2 · Bài 1 · 她请我们吃了北京烤鸭 — dựng Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py).
Nội dung theo PPT vàng của cô (HSK2 BÀI 1_她请我们吃了北京烤鸭.pptx); bộ thủ, tập viết, mở rộng từ theo SBT tr.001–002.
Tư liệu: python3 tools/chuan_bi_hsk2_bai1.py (chạy trước). Ví dụ chỉ dùng từ HSK 1 + từ đứng trước trong bài (kiểm bằng tu_hsk2)."""
import os
os.environ['YY_KEY'] = '1'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())

LEX.update({
 '白家月': 'Bái Jiāyuè', '安妮': 'Ānnī', '王一飞': 'Wáng Yīfēi', '一飞': 'Yīfēi', '陈天中': 'Chén Tiānzhōng', '天中': 'Tiānzhōng', '家月': 'Jiāyuè',
 '李文': 'Lǐ Wén', '北京': 'Běijīng', '北京烤鸭': 'Běijīng Kǎoyā', '就': 'jiù', '给': 'gěi', '让': 'ràng', '接': 'jiē', '次': 'cì', '旅游': 'lǚyóu',
 '帮忙': 'bāngmáng', '帮个忙': 'bāng gè máng', '不好意思': 'bù hǎoyìsi', '已经': 'yǐjīng', '介绍': 'jièshào', '有时': 'yǒushí', '懂': 'dǒng',
 '意思': 'yìsi', '第一次': 'dì-yī cì', '这次': 'zhè cì', '接人': 'jiē rén', '来接': 'lái jiē', '去旅游': 'qù lǚyóu', '来旅游': 'lái lǚyóu',
 '已经到了': 'yǐjīng dào le', '那我们': 'nà wǒmen', '介绍一下': 'jièshào yíxià', '有时候': 'yǒu shíhou', '听懂': 'tīngdǒng', '不懂': 'bù dǒng',
 '什么意思': 'shénme yìsi', '就是': 'jiù shì', '给我': 'gěi wǒ', '给妈妈': 'gěi māma', '让我来': 'ràng wǒ lái', '真不好意思': 'zhēn bù hǎoyìsi',
})
REVIEW_TITLE = 'Ôn tập · 复习 HSK 1'

# (pinyin, từ loại, nghĩa, âm, [bộ thủ], [cụm từ], [ví dụ], hình) — thứ tự giảng = thứ tự PPT của cô = thứ tự sách
V = {
 '就': ('jiù', 'phó từ', 'chính là (nhấn mạnh)', 'jiu', [('京', 'kinh: kinh đô (phần trái)'), ('尤', 'vưu (phần phải)')], ['就是'],
       ['你们就是她的学生吧？', '她就是我的姐姐。'], 'h-jiu.webp'),
 '给': ('gěi', 'giới từ', 'cho, tới (ai)', 'gei', [('纟', 'Bộ mịch: sợi tơ'), ('合', 'hợp: hợp lại')], ['给我', '给妈妈'],
       ['一飞给我打电话了。', '妈妈给孩子们做饭。'], 'h-gei.webp'),
 '让': ('ràng', 'đgt.', 'bảo, để, nhờ', 'rang', [('讠', 'Bộ ngôn: lời nói'), ('上', 'thượng: trên')], ['让我来'],
       ['医生让我多休息。', '王老师让我们说中文。'], 'h-rang.webp'),
 '接': ('jiē', 'đgt.', 'đón', 'jie', [('扌', 'Bộ thủ: tay'), ('妾', 'thiếp (gợi âm)')], ['接人', '来接'],
       ['一飞让我来接你们。', '爸爸来学校接女儿。'], 'h-jie.webp'),
 '次': ('cì', 'lượng từ', 'lần', 'ci', [('冫', 'Bộ băng: lạnh'), ('欠', 'Bộ khiếm: thiếu')], ['第一次', '这次'],
       ['你们是第一次来北京吗？', '这是我第三次来中国。'], 'h-ci.webp'),
 '旅游': ('lǚyóu', 'đgt.', 'du lịch', 'lvyou', [('方', 'Bộ phương (旅)'), ('氵', 'Bộ thủy: nước (游)')], ['去旅游', '来旅游'],
         ['我们是来旅游的。', '你想去哪儿旅游？'], 'h-lvyou.webp'),
 '帮忙': ('bāngmáng', 'đgt.', 'giúp đỡ', 'bangmang', [('巾', 'Bộ cân: khăn (帮)'), ('忄', 'Bộ tâm đứng: lòng (忙)')], ['帮个忙'],
         ['我想请你帮个忙。', '你可以叫李文帮忙。'], 'h-bangmang.webp'),
 '不好意思': ('bù hǎoyìsi', 'cụm từ', 'xin lỗi, ngại quá', 'buhaoyisi', [('女', 'Bộ nữ (好)'), ('心', 'Bộ tâm: lòng (意, 思)')], ['真不好意思'],
           ['不好意思，请让一下。', '不好意思，我来晚了。'], 'h-buhaoyisi.webp'),
 '已经': ('yǐjīng', 'phó từ', 'đã', 'yijing', [('己', 'Bộ kỷ (已)'), ('纟', 'Bộ mịch: sợi tơ (经)')], ['已经到了'],
         ['我已经到北京了。', '妈妈已经睡觉了。'], 'h-yijing.webp'),
 '那': ('nà', 'liên từ', 'vậy thì, thế thì', 'na', [('阝', 'Bộ ấp: vùng đất (bên phải)'), ('冄', 'nhiễm (phần trái)')], ['那我们'],
       ['那我给他打个电话。', 'A：明天下雨。B：那我们不去了。'], 'h-na.webp'),
 '介绍': ('jièshào', 'đgt.', 'giới thiệu', 'jieshao', [('人', 'Bộ nhân (介)'), ('纟', 'Bộ mịch: tơ (绍)')], ['介绍一下'],
         ['我给你介绍一下。', '她给我们介绍了很多东西。'], 'h-jieshao.webp'),
 '有时': ('yǒushí', 'phó từ', 'có lúc, đôi khi', 'youshi', [('月', 'Bộ nguyệt (有)'), ('日', 'Bộ nhật: mặt trời (时)')], ['有时候'],
         ['我有时开车上班。', '他有时在家吃饭。'], 'h-youshi.webp'),
 '懂': ('dǒng', 'đgt.', 'hiểu', 'dong', [('忄', 'Bộ tâm đứng: lòng'), ('董', 'đổng (gợi âm)')], ['听懂', '不懂'],
       ['你懂了吗？', '他听不懂中文。'], 'h-dong.webp'),
 '意思': ('yìsi', 'dt.', 'ý, ý nghĩa', 'yisi', [('音', 'âm: âm thanh (意)'), ('心', 'Bộ tâm: lòng (意, 思)')], ['什么意思'],
         ['我不懂你的意思。', '这个字是什么意思？'], 'h-yisi.webp'),
 '北京烤鸭': ('Běijīng Kǎoyā', 'dt. riêng', 'vịt quay Bắc Kinh', 'kaoya', [('火', 'Bộ hỏa: lửa (烤)'), ('鸟', 'Bộ điểu: chim (鸭)')], [], [], 'h-kaoya.webp'),
}
TM1 = ['就', '给', '让', '接']; TM2 = ['次', '旅游']; TM3 = ['帮忙', '不好意思', '已经', '那']; TM4 = ['介绍', '有时', '懂', '意思', '北京烤鸭']
ALLW = TM1 + TM2 + TM3 + TM4

def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=[x.replace('、', ', ') for x in z(py)], vi=z(vi), a=M + a + '.mp3')
K1 = [L('白家月', ['请问，您是王一飞老师的', '姐姐吗？'], ['Qǐngwèn, nín shì Wáng Yīfēi lǎoshī de', 'jiějie ma?'],
        ['Xin hỏi, chị là chị gái', 'của cô Vương Nhất Phi phải không ạ?'], 'k1-1'),
      L('王一雪', '是的，你们就是她的学生吧？', 'Shì de, nǐmen jiù shì tā de xuésheng ba?', 'Đúng rồi. Các em chắc là học sinh của cô ấy nhỉ?', 'k1-2'),
      L('白家月', '对。我是白家月，她是安妮。', 'Duì. Wǒ shì Bái Jiāyuè, tā shì Ānnī.', 'Vâng. Em là Bạch Gia Nguyệt, bạn ấy là An Ni.', 'k1-3'),
      L('王一雪', ['你们好，我叫王一雪。', '一飞给我打电话了，', '让我来接你们。'], ['Nǐmen hǎo, wǒ jiào Wáng Yīxuě.', 'Yīfēi gěi wǒ dǎ diànhuà le,', 'ràng wǒ lái jiē nǐmen.'],
        ['Chào các em, chị là Vương Nhất Tuyết.', 'Nhất Phi gọi điện cho chị,', 'nhờ chị đến đón các em.'], 'k1-4'),
      L('家月、安妮', '谢谢您。', 'Xièxie nín.', 'Cảm ơn chị ạ.', 'k1-5'),
      L('王一雪', '不客气。', 'Bú kèqi.', 'Không có gì.', 'k1-6')]
K2 = [L('王一雪', '你们是第一次来北京吗？', 'Nǐmen shì dì-yī cì lái Běijīng ma?', 'Các em đến Bắc Kinh lần đầu à?', 'k2-1'),
      L('白家月', '是的，我们都是第一次来。', 'Shì de, wǒmen dōu shì dì-yī cì lái.', 'Vâng, cả hai chúng em đều là lần đầu đến.', 'k2-2'),
      L('王一雪', '你们是来学中文的吗？', 'Nǐmen shì lái xué Zhōngwén de ma?', 'Các em đến để học tiếng Trung à?', 'k2-3'),
      L('安妮', '不是，我们是来旅游的。', 'Bú shì, wǒmen shì lái lǚyóu de.', 'Không ạ, chúng em đến để du lịch.', 'k2-4'),
      L('王一雪', ['我这几天都不忙，', '你们有事就找我。'], ['Wǒ zhè jǐ tiān dōu bù máng,', 'nǐmen yǒu shì jiù zhǎo wǒ.'],
        ['Mấy hôm nay chị đều không bận,', 'các em có việc gì cứ tìm chị.'], 'k2-5'),
      L('白家月', '好的，谢谢您。', 'Hǎo de, xièxie nín.', 'Vâng, cảm ơn chị.', 'k2-6')]
K3 = [L('陈天中', ['喂，家月，你明天有时间吗？', '我想请你帮个忙。'], ['Wèi, Jiāyuè, nǐ míngtiān yǒu shíjiān ma?', 'Wǒ xiǎng qǐng nǐ bāng gè máng.'],
        ['Alô, Gia Nguyệt, mai cậu có thời gian không?', 'Mình muốn nhờ cậu giúp một việc.'], 'k3-1'),
      L('白家月', ['不好意思，天中，', '我已经到北京了。'], ['Bù hǎoyìsi, Tiānzhōng,', 'wǒ yǐjīng dào Běijīng le.'], ['Ngại quá, Thiên Trung,', 'mình đến Bắc Kinh rồi.'], 'k3-2'),
      L('陈天中', '你是什么时候到的？', 'Nǐ shì shénme shíhou dào de?', 'Cậu đến lúc nào thế?', 'k3-3'),
      L('白家月', ['我是今天早上到的。', '你有事可以叫李文帮忙，', '他还在学校呢。'], ['Wǒ shì jīntiān zǎoshang dào de.', 'Nǐ yǒu shì kěyǐ jiào Lǐ Wén bāngmáng,', 'tā hái zài xuéxiào ne.'],
        ['Mình đến sáng nay.', 'Có việc thì cậu nhờ Lý Văn giúp nhé,', 'cậu ấy vẫn ở trường đấy.'], 'k3-4'),
      L('陈天中', '好的，那我给他打个电话。', 'Hǎo de, nà wǒ gěi tā dǎ gè diànhuà.', 'Được, vậy mình gọi cho cậu ấy.', 'k3-5'),
      L('白家月', '好，再见！', 'Hǎo, zàijiàn!', 'Ừ, tạm biệt!', 'k3-6')]
P4 = [('王老师，我们已经到北京了，是您姐姐来接的我们。', 'Cô Vương ơi, chúng em đã đến Bắc Kinh rồi, là chị của cô ra đón chúng em.', M + 'k4-1.mp3'),
      ('她请我们吃了北京烤鸭，还给我们介绍了很多东西。', 'Chị ấy mời chúng em ăn vịt quay Bắc Kinh, còn giới thiệu cho chúng em rất nhiều thứ.', M + 'k4-2.mp3'),
      ('我们的中文不太好，有时不太懂她的意思。', 'Tiếng Trung của chúng em chưa tốt lắm, có lúc không hiểu lắm ý chị ấy.', M + 'k4-3.mp3')]
BK1 = ('在机场', 'Ở sân bay, Vương Nhất Tuyết đón Bạch Gia Nguyệt và An Ni.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在王一雪的车里', 'Trên xe của Vương Nhất Tuyết, ba người đang trò chuyện.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在王一雪的车上', 'Trên xe, Bạch Gia Nguyệt nghe một cuộc điện thoại.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('在酒店', 'Ở khách sạn, Bạch Gia Nguyệt nhắn tin cho cô Vương Nhất Phi.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
out = []
TEN = ('她请我们吃了北京烤鸭', 'Tā qǐng wǒmen chīle Běijīng Kǎoyā', 'Cô ấy mời chúng tôi ăn vịt quay Bắc Kinh')
out.append(cover_hsk2('第一课', TEN[0], 'Bài 1 · ' + TEN[2]))
out.append(banner(B1, 1, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('请 · 让 · 叫', 'Dùng 请, 让, 叫 để mời, nhờ, bảo ai làm gì'), ('……吧？', 'Trợ từ “吧” (2): phỏng đoán'),
                                              ('是……的', 'Câu “是……的”: nhấn mạnh thời gian, nơi chốn, cách thức'), ('北京烤鸭', 'Vịt quay Bắc Kinh và cách ăn')]))
# 2. ôn tập HSK 1
V_MEAN.update({'姐姐': 'chị gái', '学生': 'học sinh', '打电话': 'gọi điện thoại', '学校': 'trường học', '早上': 'buổi sáng'})
out.append(noi_tu('Ôn tập · 复习 HSK 1 · Nối từ', [('jiějie', '姐姐'), ('xuésheng', '学生'), ('dǎ diànhuà', '打电话'), ('xuéxiào', '学校'), ('zǎoshang', '早上')],
                  ['buổi sáng', 'gọi điện thoại', 'chị gái', 'trường học', 'học sinh'], tab='sc'))
out.append(review_qa('你是哪国人？', '我是越南人。', ('hong', 'yaoyao')))
out.append(review_qa('你在哪儿学中文？', '我在学校学中文。', ('mac', 'yaoyao')))
# 3. khởi động: 热身 1 (nối từ với hình) + 热身 2 (bảng điều tra) → danh từ riêng 北京烤鸭
G = [('不好意思', 'bù hǎoyìsi'), ('旅游', 'lǚyóu'), ('介绍', 'jièshào'), ('帮忙', 'bāngmáng')]
out.append(guess(G, [(3, M + 'ws-1.webp'), (0, M + 'ws-2.webp'), (1, M + 'ws-3.webp'), (2, M + 'ws-4.webp')]))
out.append(table_slide('Khởi động · 热身', '热身 2', 'Nhớ lại chuyến đi gần nhất của em, trả lời các câu hỏi.',
                       ['Hạng mục', 'Câu hỏi', 'Trả lời (gợi ý)'],
                       [('Thời gian đi', '什么时候去的？', '我是去年夏天去的。'), ('Đi cùng ai', '和谁去的？', '我是和朋友去的。'),
                        ('Phương tiện', '怎么去的？', '我是坐火车去的。')], tab='kw'))
out.append(proper_slide('北京烤鸭'))
# 4. bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (3,))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
for h in TM1: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Trợ từ “吧” (2)', 'Câu hỏi + 吧？: người hỏi đã đoán trước, hỏi để xác nhận (≈ “chắc là… nhỉ?”).',
                     [('你们就是她的学生吧？', ['吧'], 'Các em chắc là học sinh của cô ấy nhỉ?'),
                      ('她唱歌很好听吧？', ['吧'], 'Cô ấy hát chắc là hay lắm nhỉ?'),
                      ('陈天中是泰国人吧？', ['吧'], 'Trần Thiên Trung là người Thái Lan phải không?'),
                      ('北京现在很冷吧？', ['吧'], 'Bắc Kinh bây giờ chắc lạnh lắm nhỉ?')],
                     note='吗: hỏi thật, chưa biết　·　吧: đã đoán trước, hỏi để xác nhận'))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in TM1 + ['北京烤鸭']], ['đón', 'vịt quay Bắc Kinh', 'cho, tới (ai)', 'bảo, để, nhờ', 'chính là (nhấn mạnh)']))
out += flash_slides(TM1, 'Bài khóa 1', 1)
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('谁来接白家月了？', '王一雪来接白家月了。'), ('王一飞给谁打电话了？', '她给王一雪打电话了。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (3,))
out.append(den_luot2('Hai bạn một nhóm: một bạn ra đón, một bạn vừa đến.',
                     [('wangyixue', '请问，你是___吗？'), ('wangyixue', '___让我来接你。')], '请问，你是李文吗？王老师让我来接你。',
                     ['Xin hỏi, bạn là ___ phải không?', '___ nhờ mình đến đón bạn.'], 'Xin hỏi, bạn là Lý Văn phải không? Cô Vương nhờ mình đến đón bạn.'))
# 5. bài khóa 2
out += bk('Bài khóa 2', BK2, K2, (4,))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
for h in TM2: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Câu “是……的”', '(是) + thời gian / nơi chốn / cách thức / mục đích + V + 的: nhấn mạnh một việc ĐÃ xảy ra.',
                     [('我们是来旅游的。', ['是', '的'], 'Chúng em đến để du lịch.'),
                      ('我是今天早上到的。', ['是', '的'], 'Mình đến vào sáng nay.'),
                      ('苹果是在哪儿买的？', ['是', '的'], 'Táo mua ở đâu thế?'),
                      ('我们不是坐出租车去的。', ['不是', '的'], 'Chúng tôi không đi bằng taxi.')],
                     note='Khẳng định, câu hỏi: có thể lược 是　·　Phủ định: 不是……的 (không lược 是)'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ('次', '旅游', '给', '接', '就')],
                  ['đón', 'du lịch', 'chính là (nhấn mạnh)', 'lần', 'cho, tới (ai)']))
out += flash_slides(TM2 + ['让'], 'Bài khóa 2', 2)
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('白家月是第几次来北京？', '她是第一次来北京。'), ('白家月和安妮是来北京做什么的？', '她们是来旅游的。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (4,))
out.append(den_luot2('Hai bạn một nhóm: hỏi nhau lần thứ mấy đến thành phố này, đến để làm gì.',
                     [('wangyixue', '你是第几次来___？'), ('anni', '你是来___的吗？')], '我是第一次来河内。我是来旅游的。',
                     ['Bạn đến ___ lần thứ mấy?', 'Bạn đến để ___ à?'], 'Mình đến Hà Nội lần đầu. Mình đến để du lịch.'))
# 6. bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
for h in TM3: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · 请 / 让 / 叫', 'S + 请 / 让 / 叫 + O + V: tân ngữ của 请/让/叫 cũng là người làm hành động sau.',
                     [('我想请你帮个忙。', ['请'], 'Mình muốn nhờ cậu giúp một việc.'),
                      ('王老师让我们说中文。', ['让'], 'Cô Vương bảo chúng em nói tiếng Trung.'),
                      ('妈妈叫孩子们回家。', ['叫'], 'Mẹ gọi bọn trẻ về nhà.'),
                      ('一飞让我来接你们。', ['让'], 'Nhất Phi nhờ chị đến đón các em.')],
                     note='请: mời, nhờ (lịch sự)　·　让 / 叫: bảo, để　·　Phủ định: 不/没 + 请/让/叫'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in TM3 + ['旅游']], ['đã', 'du lịch', 'vậy thì, thế thì', 'giúp đỡ', 'xin lỗi, ngại quá']))
out += flash_slides(TM3, 'Bài khóa 3', 3)
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('陈天中为什么给白家月打电话？', '他想请白家月帮个忙。'), ('白家月是什么时候到北京的？', '她是今天早上到的。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))
out.append(den_luot2('Gọi điện nhờ bạn giúp một việc — bạn kia từ chối khéo.',
                     [('chentianzhong', '我想请你___。'), ('baijiayue', '不好意思，我___。')], '我想请你帮个忙。——不好意思，我很忙。',
                     ['Mình muốn nhờ bạn ___.', 'Ngại quá, mình ___.'], 'Mình muốn nhờ bạn giúp một việc. — Ngại quá, mình bận lắm.'))
# 7. bài khóa 4 (tin nhắn, đoạn văn)
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
for h in TM4[:-1]: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(noi_tu('Bài khóa 4 · Nối từ', [(V[h][0], h) for h in TM4], ['ý, ý nghĩa', 'giới thiệu', 'vịt quay Bắc Kinh', 'hiểu', 'có lúc, đôi khi']))
out += flash_slides(TM4, 'Bài khóa 4', 4)
out.append(qa_slide('Bài khóa 4', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?',
                    [('王老师到北京了，是她姐姐来接的她。', '✗ 不对。是王老师的姐姐来接的白家月和安妮。'), ('白家月现在要去饭店吃北京烤鸭。', '✗ 不对。她们已经吃了北京烤鸭。')], audio=BK4[3]))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))
out.append(den_luot2('Kể về một chuyến đi: em đến lúc nào, ai mời em ăn gì.',
                     [('baijiayue', '我是___到___的。'), ('anni', '___请我吃了___。')], '我是昨天到北京的。朋友请我吃了北京烤鸭。',
                     ['Mình đến ___ vào ___.', '___ mời mình ăn ___.'], 'Mình đến Bắc Kinh hôm qua. Bạn mời mình ăn vịt quay Bắc Kinh.'))
# 8. luyện tập
out.append(fill_slide('Bài tập tổng hợp · 练习', '选词填空 · Điền từ', 'Chọn từ điền vào chỗ trống.', ['帮忙', '已经', '意思', '介绍', '有时'],
                      [('我', '有时', '去电影院看个电影。'), ('上课要多听、多说，你懂我的', '意思', '吗？'), ('我很喜欢北京，这', '已经', '是我第三次来北京了。'),
                       ('安妮，我给你', '介绍', '一下，这是我的中国朋友李文。'), ('今天的工作太多了！你找个人来', '帮忙', '吧。')]))
out.append(pic_fill('Bài tập tổng hợp · 练习', '看图说话', 'Dùng từ và ngữ pháp của bài, nói về các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '她是', '开车', '来的。'), ('mt-2.webp', '爸爸来', '接', '女儿。'),
                     ('mt-3.webp', '他们是去', '旅游', '的。'), ('mt-4.webp', '她', '已经', '起床了。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 王一雪 · B 白家月',
                      'Một bạn ra đón, một bạn vừa đến:', '请问，您是王一飞老师的姐姐吗？', 'Xin hỏi, chị là chị gái của cô Vương Nhất Phi phải không ạ?'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 陈天中 · B 白家月',
                      'Gọi điện nhờ bạn giúp một việc:', '你明天有时间吗？我想请你帮个忙。', 'Mai cậu có thời gian không? Mình muốn nhờ cậu giúp một việc.'))
out.append(speak_slide('Luyện nói · 课堂活动', 'Đóng vai', 'Một bạn ra ga đón bạn, một bạn vừa đến: hỏi lần thứ mấy, đến làm gì.',
                       [('你是第一次来北京吗？', 'Bạn đến Bắc Kinh lần đầu à?'), ('不是，已经是第二次来北京了。', 'Không, đây đã là lần thứ hai rồi.'),
                        ('你是来做什么的？', 'Bạn đến để làm gì?'), ('我是来旅游的。', 'Mình đến để du lịch.'),
                        ('那我们现在去吃北京烤鸭吧！', 'Vậy bây giờ chúng mình đi ăn vịt quay Bắc Kinh nhé!')],
                       side=M + 'nhom-k1.webp', box_title='Hội thoại mẫu', rh=10.6, y0=26.0, zsz=28))
out.append(speak_slide('Luyện nói · 说一说', 'Tin nhắn mẫu', 'Nhắn tin cho thầy/cô, kể về chuyến đi của em.',
                       [('王老师，我已经到北京了。', 'Cô Vương ơi, em đến Bắc Kinh rồi.'), ('我是昨天晚上到的。', 'Em đến tối hôm qua.'),
                        ('是我朋友来接的我。', 'Là bạn em ra đón em.'), ('他请我吃了北京烤鸭。', 'Bạn ấy mời em ăn vịt quay Bắc Kinh.'),
                        ('我有时不太懂他的意思。', 'Có lúc em không hiểu lắm ý bạn ấy.')],
                       side=M + 'nhom-k4.webp', box_title='Tin nhắn mẫu', rh=10.6, y0=26.0))
# bài tập ngữ pháp (完成对话 của 小语讲堂)
out.append(fill_slide('Ngữ pháp · 语法 · 吧', '完成对话', 'Dùng “吧” hoàn thành hội thoại (đáp án gợi ý).', [],
                      [('A：这是', '你的书吧', '？　B：对，谢谢你！'), ('A：你', '是李文吧', '？认识你很高兴。'),
                       ('A：很晚了，老师', '不在学校了吧', '？')], grammar=True))
out.append(fill_slide('Ngữ pháp · 语法 · 是……的', '完成对话', 'Dùng “是……的” hoàn thành hội thoại (đáp án gợi ý).', [],
                      [('A：你是坐车来学校的吗？　B：', '是的，我是坐车来的', '。'), ('A：你今天是几点到学校的？　B：', '我是八点到的', '。'),
                       ('A：你是在哪儿看见她的？　B：', '我是在书店看见的', '。')], grammar=True))
out.append(fill_slide('Ngữ pháp · 语法 · 请 / 让 / 叫', '完成对话', 'Dùng 请 / 让 / 叫 hoàn thành hội thoại (đáp án gợi ý).', [],
                      [('A：明天我想请', '朋友来我家吃饭', '。'), ('A：家月，王老师让', '你去教室', '。'),
                       ('B：我去超市。妈妈叫', '我去买东西', '。')], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['让', '我们', '老师', '说中文'], '老师让我们说中文。', 'Cô giáo bảo chúng tôi nói tiếng Trung.'),
                                                   (['的', '我', '今天早上', '是', '到'], '我是今天早上到的。', 'Tôi đến vào sáng nay.'),
                                                   (['吧', '学生', '你', '是'], '你是学生吧？', 'Bạn là học sinh phải không?')]))
# bộ thủ + tập viết (SBT tr.001: 提手旁 扌 · 两点水 冫)
out.append(bo_thu([('打', '扌 + 丁', '→ dǎ'), ('接', '扌 + 妾', '→ jiē'), ('冷', '冫 + 令', '→ lěng'), ('次', '冫 + 欠', '→ cì')],
                  '扌  冫', 'tíshǒupáng · liǎngdiǎnshuǐ', 'Các chữ có 扌 / 冫 liên quan đến gì?',
                  '扌 (提手旁): động tác của tay — 打, 接 · 冫 (两点水): lạnh, băng — 冷, 次.'))
out.append(tap_viet([('打', 'dǎ', '打电话', '请你给她打个电话。'), ('接', 'jiē', '接人', '他让我去接一个人。'),
                     ('冷', 'lěng', '很冷', '北京现在很冷吧？'), ('次', 'cì', '这次', '我这次是一个人来的。')]))
# mở rộng từ (字词拓展 SBT tr.002): 好吃+喝→好喝 · 茶+杯子→茶杯 · 雨+衣服→雨衣
out.append(compound_slide('Mở rộng từ · 字词拓展', '“好吃”中的“好”、“杯子”中的“杯”、“衣服”中的“衣” nghĩa là gì?',
                          [(('好吃', 'hǎochī'), ('喝', 'hē'), ('好喝', 'hǎohē', 'ngon (đồ uống)')),
                           (('茶', 'chá'), ('杯子', 'bēizi'), ('茶杯', 'chábēi', 'tách trà')),
                           (('雨', 'yǔ'), ('衣服', 'yīfu'), ('雨衣', 'yǔyī', 'áo mưa'))]))
out.append(fill_slide('Mở rộng từ · 字词拓展', '做一做', 'Dùng từ mới vừa học hoàn thành câu.', ['好喝', '茶杯', '雨衣'],
                      [('他喜欢喝茶，我就给他买了个', '茶杯', '。'), ('下雨了，她穿了一件', '雨衣', '。'), ('牛奶很', '好喝', '，你是在哪儿买的？')]))
# từ vựng mở rộng
out.append(ext_cards('Từ vựng mở rộng · 交通工具 (1)', [('飞机', 'fēijī', 'máy bay', 'mr-feiji.webp'), ('火车', 'huǒchē', 'tàu hỏa', 'mr-huoche.webp'),
                                                   ('地铁', 'dìtiě', 'tàu điện ngầm', 'mr-ditie.webp'), ('出租车', 'chūzūchē', 'taxi', 'mr-chuzuche.webp')]))
out.append(ext_cards('Từ vựng mở rộng · 交通工具 (2)', [('公交车', 'gōngjiāochē', 'xe buýt', 'mr-gongjiaoche.webp'), ('自行车', 'zìxíngchē', 'xe đạp', 'mr-zixingche.webp'),
                                                   ('摩托车', 'mótuōchē', 'xe máy', 'mr-motuoche.webp')]))
out.append(ext_cards('Từ vựng mở rộng · 中国美食', [('饺子', 'jiǎozi', 'sủi cảo', 'mr-jiaozi.webp'), ('包子', 'bāozi', 'bánh bao', 'mr-baozi.webp'),
                                               ('面条', 'miàntiáo', 'mì sợi', 'mr-miantiao.webp')]))
out.append(ext_cards('Từ vựng mở rộng · 中国美食', [('火锅', 'huǒguō', 'lẩu', 'mr-huoguo.webp'), ('小笼包', 'xiǎolóngbāo', 'tiểu long bao', 'mr-xiaolongbao.webp')]))
out.append(speak_slide('Văn hóa · 北京烤鸭的吃法', 'Cách ăn', 'Ăn vịt quay Bắc Kinh thế nào cho đúng?',
                       [('1. 拿一张薄饼', 'Lấy một chiếc bánh tráng mỏng'), ('2. 蘸一点儿甜面酱', 'Chấm một chút tương ngọt'),
                        ('3. 放上鸭肉、葱丝、黄瓜条', 'Thêm thịt vịt, hành, dưa chuột'), ('4. 卷起来吃', 'Cuộn lại rồi ăn')],
                       side=M + 'h-kaoya.webp', box_title='北京烤鸭', rh=12.0, y0=27.0))
# 9. tổng kết, 生词表, BTVN, tạm biệt
out.append(tong_ket(TM1 + TM2, TM3 + TM4[:-1], [('……吧？ (phỏng đoán)', '你们就是她的学生吧？'), ('(是)……的', '我是今天早上到的。'),
                                                 ('S + 请/让/叫 + O + V', '她请我们吃了北京烤鸭。')], 'Phần 1', 'Phần 2', '北京烤鸭'))
out.append(vocab_table('生词表 · Tổng hợp từ vựng', ALLW, 1))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Quay video đọc phân vai một bài khóa của bài 1',
                       '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Viết một tin nhắn kể về chuyến đi của em (dùng 是……的, 请)', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 2'))
finish(out)
