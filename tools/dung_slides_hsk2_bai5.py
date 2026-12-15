"""HSK 2 · Bài 5 · 第一次去中国朋友家 — dựng Giảng Đường theo FORM CHUẨN (khung tools/hsk2_khung.py).
Nội dung theo PPT vàng của cô (Bài 5 - 第一次去中国朋友家 - Repaired.pptx); bộ thủ, tập viết, mở rộng từ theo SBT tr.041–042.
Tư liệu: python3 tools/chuan_bi_hsk2_bai5.py (chạy trước). Ví dụ chỉ dùng từ HSK 1 + Bài 1–4 + từ đứng trước trong bài (kiểm bằng tu_hsk2)."""
import os
os.environ['YY_KEY'] = '5'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())

LEX.update({
 '王一雪': 'Wáng Yīxuě', '白家月': 'Bái Jiāyuè', '家月': 'Jiāyuè', '安妮': 'Ānnī', '一雪姐': 'Yīxuě jiě', '一飞': 'Yīfēi', '刘爷爷': 'Liú yéye',
 '快': 'kuài', '下来': 'xiàlai', '上来': 'shànglai', '上去': 'shàngqu', '下面': 'xiàmiàn', '面': 'miàn', '等': 'děng', '一会儿': 'yíhuìr',
 '下去': 'xiàqu', '进来': 'jìnlai', '爷爷': 'yéye', '奶奶': 'nǎinai', '礼物': 'lǐwù', '准备': 'zhǔnbèi', '奶茶': 'nǎichá', '跟': 'gēn',
 '走': 'zǒu', '酒店': 'jiǔdiàn', '出来': 'chūlai', '起来': 'qǐlai', '过来': 'guòlai', '买回': 'mǎihuí', '拿出': 'náchū', '走进': 'zǒujìn',
 '送来': 'sònglai', '叫来': 'jiàolai', '走回': 'zǒuhuí', '快点儿': 'kuài diǎnr', '等你': 'děng nǐ', '等车': 'děng chē', '请进': 'qǐng jìn',
 '奶茶店': 'nǎichádiàn', '商店': 'shāngdiàn', '公交车': 'gōngjiāochē', '客气': 'kèqi', '回国': 'huí guó', '饭菜': 'fàncài', '做好': 'zuòhǎo',
})
REVIEW_TITLE = 'Ôn tập · 复习 Bài 4'

V = {
 '快': ('kuài', 'phó/tt.', 'mau, nhanh', 'kuai', [('忄', 'Bộ tâm đứng: tim, lòng'), ('夬', 'guài (gợi âm)')], ['快点儿'],
       ['你快点儿吧。', '我们快回去吧。'], 'h-kuai.webp'),
 '下来': ('xiàlai', 'đgt.', 'xuống, xuống dưới (đây)', 'xialai', [('一', 'Bộ nhất (下)'), ('木', 'Bộ mộc: cây (来)')], ['快下来'],
         ['家月，快下来吧！', '她已经下来了。'], 'h-xialai.webp'),
 '上来': ('shànglai', 'đgt.', 'lên, lên trên (đây)', 'shanglai', [('一', 'Bộ nhất (上)'), ('木', 'Bộ mộc: cây (来)')], ['上来吧'],
         ['还有时间，你上来吧。', '请你上来一下。'], 'h-shanglai.webp'),
 '上去': ('shàngqu', 'đgt.', 'lên, lên trên (đó)', 'shangqu', [('一', 'Bộ nhất (上)'), ('厶', 'Bộ khư (去)')], ['不上去'],
         ['我不上去了。', '你快上去找他吧。'], 'h-shangqu.webp'),
 '下面': ('xiàmiàn', 'dt.', 'dưới, phía dưới', 'xiamian', [('一', 'Bộ nhất (下)'), ('面', 'Bộ diện: mặt')], ['桌子下面'],
         ['桌子下面有一只猫。', '我在下面，你下来吧。'], 'h-xiamian.webp'),
 '面': ('miàn', 'hậu tố', 'phía, mặt', 'mian', [('面', 'Bộ diện: mặt'), ('一', 'Bộ nhất (nét đầu)')], ['下面'],
       ['桌子下面有什么？', '书包在桌子下面。'], 'h-mian.webp'),
 '等': ('děng', 'đgt.', 'đợi, chờ', 'deng', [('⺮', 'Bộ trúc: tre'), ('寺', 'sì (gợi âm)')], ['等你'],
       ['我就在下面等你。', '你在等谁？'], 'h-deng.webp'),
 '一会儿': ('yíhuìr', 'sl.', 'một lát', 'yihuir', [('人', 'Bộ nhân (会)'), ('儿', 'Bộ nhi (儿)')], [],
          ['我一会儿就上去。', '你等一会儿吧。'], 'h-yihuir.webp'),
 '下去': ('xiàqu', 'đgt.', 'xuống, xuống (đó)', 'xiaqu', [('一', 'Bộ nhất (下)'), ('厶', 'Bộ khư (去)')], [],
         ['那我一会儿就下去。', '你先下去，我马上就来。'], 'h-xiaqu.webp'),
 '进来': ('jìnlai', 'đgt.', 'vào, đi vào (đây)', 'jinlai', [('辶', 'Bộ sước: bước đi (进)'), ('木', 'Bộ mộc: cây (来)')], ['快进来'],
         ['家月、安妮，快进来！', '外边很冷，你进来吧。'], 'h-jinlai.webp'),
 '爷爷': ('yéye', 'dt.', 'ông nội', 'yeye', [('父', 'Bộ phụ: cha (爷)'), ('卩', 'Bộ tiết (爷)')], [],
         ['这是孩子们的爷爷。', '我爷爷很喜欢喝茶。'], 'h-yeye.webp'),
 '奶奶': ('nǎinai', 'dt.', 'bà nội', 'nainai', [('女', 'Bộ nữ: phụ nữ'), ('乃', 'nǎi (gợi âm)')], [],
         ['这是孩子们的奶奶。', '奶奶喜欢红色的衣服。'], 'h-nainai.webp'),
 '礼物': ('lǐwù', 'dt.', 'quà, quà tặng', 'liwu', [('礻', 'Bộ thị: lễ, thần (礼)'), ('牛', 'Bộ ngưu: trâu bò (物)')], ['送礼物'],
         ['这是送你们的礼物。', '我很喜欢你送我的礼物。'], 'h-liwu.webp'),
 '准备': ('zhǔnbèi', 'đgt.', 'chuẩn bị', 'zhunbei', [('冫', 'Bộ băng: nước đá (准)'), ('夂', 'Bộ truy (备)')], ['准备礼物'],
         ['这是给孩子们准备的礼物。', '你准备一下，我们九点去。'], 'h-zhunbei.webp'),
 '奶茶': ('nǎichá', 'dt.', 'trà sữa', 'naicha', [('女', 'Bộ nữ (奶)'), ('艹', 'Bộ thảo: cỏ (茶)')], ['一杯奶茶'],
         ['奶茶也很好喝。', '妈妈给我买了一杯奶茶。'], 'h-naicha.webp'),
 '跟': ('gēn', 'giới/liên.', 'với, và', 'gen', [('⻊', 'Bộ túc: chân'), ('艮', 'gèn (gợi âm)')], ['跟我来'],
       ['你们可以跟我去看看。', '我跟妈妈一起去商场。'], 'h-gen.webp'),
 '走': ('zǒu', 'đgt.', 'đi bộ, đi', 'zou', [('走', 'Bộ tẩu: đi, chạy'), ('土', 'thổ (phần trên)')], ['走回家'],
       ['我们是走回家的。', '快走吧，要下雨了。'], 'h-zou.webp'),
 '酒店': ('jiǔdiàn', 'dt.', 'khách sạn', 'jiudian', [('氵', 'Bộ thủy: nước (酒)'), ('广', 'Bộ nghiễm: mái nhà (店)')], ['回酒店'],
         ['我们走回酒店吧。', '我们打车去酒店吧。'], 'h-jiudian.webp'),
}
TM1 = ['快', '下来', '上来', '上去', '下面', '面', '等', '一会儿', '下去']; TM2 = ['进来', '爷爷', '奶奶', '礼物', '准备']; TM3 = ['奶茶', '跟']; TM4 = ['走', '酒店']
ALLW = TM1 + TM2 + TM3 + TM4

def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=[x.replace('、', ', ') for x in z(py)], vi=z(vi), a=M + a + '.mp3')
K1 = [L('安妮', ['家月，快下来吧，第一次去', '中国朋友家，别晚了。'], ['Jiāyuè, kuài xiàlai ba, dì-yī cì qù', 'Zhōngguó péngyou jiā, bié wǎn le.'],
        ['Gia Nguyệt, mau xuống nhé, lần đầu đến', 'nhà bạn Trung Quốc, đừng đến muộn.'], 'k1-1'),
      L('白家月', '还有时间，你上来吧。', 'Hái yǒu shíjiān, nǐ shànglai ba.', 'Vẫn còn thời gian, bạn lên đây đi.', 'k1-2'),
      L('安妮', '我不上去了，就在下面等你。', 'Wǒ bú shàngqu le, jiù zài xiàmiàn děng nǐ.', 'Mình không lên nữa, đợi bạn ở dưới này thôi.', 'k1-3'),
      L('白家月', '那我一会儿就下去。', 'Nà wǒ yíhuìr jiù xiàqu.', 'Vậy một lát nữa mình xuống.', 'k1-4'),
      L('安妮', '你快点儿吧。', 'Nǐ kuài diǎnr ba.', 'Bạn nhanh lên một chút nhé.', 'k1-5'),
      L('白家月', ['没事，一雪姐说', '11点前到就可以。'], ['Méishì, Yīxuě jiě shuō', 'shíyī diǎn qián dào jiù kěyǐ.'], ['Không sao, chị Nhất Tuyết bảo', 'đến trước 11 giờ là được.'], 'k1-6')]
K2 = [L('王一雪', ['家月、安妮，快进来！', '我给你们介绍一下，', '这是孩子们的爷爷、奶奶。'], ['Jiāyuè、Ānnī, kuài jìnlai!', 'Wǒ gěi nǐmen jièshào yíxià,', 'zhè shì háizimen de yéye、nǎinai.'],
        ['Gia Nguyệt, Annie, mau vào đi!', 'Chị giới thiệu nhé,', 'đây là ông bà nội của các con chị.'], 'k2-1'),
      L('白家月、安妮', '你们好！', 'Nǐmen hǎo!', 'Chúng cháu chào ông bà ạ!', 'k2-2'),
      L('王一雪', ['爸、妈，这是白家月，', '这是安妮。她们都是', '一飞的学生。'], ['Bà、mā, zhè shì Bái Jiāyuè,', 'zhè shì Ānnī. Tāmen dōu shì', 'Yīfēi de xuésheng.'],
        ['Bố mẹ ơi, đây là Bạch Gia Nguyệt,', 'đây là Annie. Các em ấy đều là', 'học sinh của Nhất Phi.'], 'k2-3'),
      L('刘爷爷', '家月、安妮，你们好！', 'Jiāyuè、Ānnī, nǐmen hǎo!', 'Chào Gia Nguyệt, chào Annie!', 'k2-4'),
      L('白家月', '这是送你们的礼物。', 'Zhè shì sòng nǐmen de lǐwù.', 'Đây là quà chúng cháu biếu ông bà ạ.', 'k2-5'),
      L('刘爷爷', ['你们太客气了，', '还拿这么多礼物来！'], ['Nǐmen tài kèqi le,', 'hái ná zhème duō lǐwù lái!'], ['Các cháu khách sáo quá,', 'còn mang nhiều quà thế này!'], 'k2-6'),
      L('白家月', ['一雪姐，这是给孩子们', '准备的礼物。'], ['Yīxuě jiě, zhè shì gěi háizimen', 'zhǔnbèi de lǐwù.'], ['Chị Nhất Tuyết, đây là quà', 'chúng em chuẩn bị cho các bé.'], 'k2-7'),
      L('王一雪', ['谢谢！你们别客气，', '快坐吧！'], ['Xièxie! Nǐmen bié kèqi,', 'kuài zuò ba!'], ['Cảm ơn! Các em đừng khách sáo,', 'mau ngồi đi!'], 'k2-8')]
K3 = [L('王一雪', ['都12点了，', '我们吃饭吧。'], ["Dōu shí'èr diǎn le,", 'wǒmen chī fàn ba.'], ['Đã 12 giờ rồi,', 'chúng ta ăn cơm thôi.'], 'k3-1'),
      L('白家月', ['这么多好吃的，', '您太客气了！'], ['Zhème duō hǎochī de,', 'nín tài kèqi le!'], ['Nhiều món ngon quá,', 'chị chu đáo quá!'], 'k3-2'),
      L('王一雪', ['都是我自己做的，', '你们多吃点儿。'], ['Dōu shì wǒ zìjǐ zuò de,', 'nǐmen duō chī diǎnr.'], ['Đều do chị tự nấu,', 'các em ăn nhiều vào nhé.'], 'k3-3'),
      L('白家月', ['奶茶也很好喝，', '是您自己做的吗？'], ['Nǎichá yě hěn hǎohē,', 'shì nín zìjǐ zuò de ma?'], ['Trà sữa cũng rất ngon,', 'chị tự làm ạ?'], 'k3-4'),
      L('王一雪', '不是，奶茶是爷爷买的。', 'Bú shì, nǎichá shì yéye mǎi de.', 'Không, trà sữa là ông nội các bé mua.', 'k3-5'),
      L('白家月', ['在哪儿买的？我还没', '喝过这么好喝的奶茶。'], ['Zài nǎr mǎi de? Wǒ hái méi', 'hēguo zhème hǎohē de nǎichá.'], ['Mua ở đâu vậy ạ? Em chưa từng', 'uống trà sữa ngon thế này.'], 'k3-6'),
      L('王一雪', ['就在前边的商场，吃完饭', '你们可以跟我去看看。'], ['Jiù zài qiánbian de shāngchǎng, chīwán fàn', 'nǐmen kěyǐ gēn wǒ qù kànkan.'],
        ['Ở trung tâm thương mại phía trước, ăn xong', 'các em có thể đi xem cùng chị.'], 'k3-7')]
P4 = [('回国前一天，我们去一雪姐家了。', 'Một ngày trước khi về nước, chúng tôi đến nhà chị Nhất Tuyết.', M + 'k4-1.mp3'),
      ('到她家的时候，饭菜都做好了。刘爷爷还准备了奶茶。', 'Khi chúng tôi đến, cơm canh đã nấu xong. Ông Lưu còn chuẩn bị cả trà sữa.', M + 'k4-2.mp3'),
      ('因为吃了太多东西，我们吃完饭是走回酒店的。', 'Vì ăn quá nhiều nên ăn xong chúng tôi đi bộ về khách sạn.', M + 'k4-3.mp3')]
BK1 = ('在宾馆楼下', 'Annie gọi điện cho Bạch Gia Nguyệt ở dưới sảnh khách sạn.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在王一雪家', 'Bạch Gia Nguyệt và Annie đến chơi nhà Vương Nhất Tuyết.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在王一雪家', 'Bạch Gia Nguyệt và Annie ăn cơm ở nhà Vương Nhất Tuyết.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('在宾馆', 'Ở khách sạn, Bạch Gia Nguyệt nhắn tin cho Lý Văn.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
out = []
TEN = ('第一次去中国朋友家', 'Dì-yī cì qù Zhōngguó péngyou jiā', 'Lần đầu đến nhà bạn người Trung Quốc')
out.append(cover_hsk2('第五课', TEN[0], 'Bài 5 · ' + TEN[2]))
out.append(banner(B1, 5, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('上来 · 下去 · 进来', 'Bổ ngữ xu hướng đơn: V + 来 / 去'), ('拿礼物来 · 进教室来', 'Bổ ngữ xu hướng có tân ngữ'),
                                              ('都12点了', 'Cấu trúc “都……了”: đã… rồi'), ('爷爷 · 奶奶 · 礼物', 'Chào hỏi, xưng hô khi đến nhà bạn')]))
# 2. ôn tập Bài 4
V_MEAN.update({'商场': 'trung tâm thương mại', '裤子': 'quần', '试': 'thử', '颜色': 'màu sắc', '书包': 'cặp sách'})
out.append(noi_tu('Ôn tập · 复习 Bài 4 · Nối từ', [('shāngchǎng', '商场'), ('kùzi', '裤子'), ('shì', '试'), ('yánsè', '颜色'), ('shūbāo', '书包')],
                  ['thử', 'cặp sách', 'trung tâm thương mại', 'màu sắc', 'quần'], tab='sc'))
out.append(review_qa('你去过中国吗？', '我去过。/ 我没去过。', ('hong', 'yaoyao')))
out.append(review_qa('你为什么还买白色的？', '因为我喜欢白色啊！', ('mac', 'yaoyao')))
# 3. khởi động: 热身 1 (danh từ) + 热身 2 (bổ ngữ xu hướng)
out.append(guess([('爷爷', 'yéye'), ('奶奶', 'nǎinai'), ('礼物', 'lǐwù'), ('酒店', 'jiǔdiàn')],
                 [(2, M + 'ws-liwu.webp'), (1, M + 'ws-nainai.webp'), (3, M + 'ws-jiudian.webp'), (0, M + 'ws-yeye.webp')]))
g2 = guess([('过来', 'guòlai'), ('过去', 'guòqu'), ('进来', 'jìnlai'), ('进去', 'jìnqu'), ('下来', 'xiàlai'), ('下去', 'xiàqu')],
           [(2, M + 'wq-jinlai.webp'), (0, M + 'wq-guolai.webp'), (3, M + 'wq-jinqu.webp'), (4, M + 'wq-xialai.webp'), (1, M + 'wq-guoqu.webp'), (5, M + 'wq-xiaqu.webp')])
set_title(g2, 'Khởi động · 热身 2')
for e in g2['els']:
    if text_of(e) == '热身 1': set_text(e, '热身 2')
out.append(g2)
# 4. bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (3,))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
for h in TM1: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Bổ ngữ xu hướng đơn (1)', 'V + 来: động tác hướng VỀ PHÍA người nói · V + 去: động tác RỜI XA người nói.',
                     [('我不上去了，就在下面等你。', ['上去'], 'Mình không lên nữa, đợi bạn ở dưới này.'),
                      ('家月到下边了，你下去接她吧。', ['下去'], 'Gia Nguyệt đến dưới rồi, bạn xuống đón cô ấy đi.'),
                      ('我在外边呢，你出来吧。', ['出来'], 'Mình ở ngoài này, bạn ra đây đi.'),
                      ('今天早上5点她就起来了。', ['起来'], 'Sáng nay 5 giờ cô ấy đã dậy rồi.')],
                     note='你上来吧。(người nói ở trên) · 我不上去了。(người nghe ở trên) · 起来: dậy, đứng dậy'))
out.append(table_slide('Ngữ pháp · 趋向补语 · Bảng tổng hợp', 'Hướng', '来 → về phía người nói · 去 → rời xa người nói.',
                       ['', '+ 来', '+ 去'],
                       [('上 · lên', '上来', '上去'), ('下 · xuống', '下来', '下去'), ('进 · vào', '进来', '进去'),
                        ('出 · ra', '出来', '出去'), ('回 · về', '回来', '回去'), ('过 · qua', '过来', '过去')], tab='yf'))
out.append(fill_slide('Ngữ pháp · 语法 · Bổ ngữ xu hướng', '完成对话', 'Dùng bổ ngữ xu hướng hoàn thành hội thoại.', [],
                      [('A：这就是我家，', '进来', '看看吧。'), ('A：这些人都是你', '叫来', '的吗？'),
                       ('A：你什么时候', '下来', '？　B：我现在就下去。')], grammar=True))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in ['快', '下面', '等', '一会儿', '上来']],
                  ['một lát', 'mau, nhanh', 'lên, lên trên (đây)', 'đợi, chờ', 'dưới, phía dưới']))
out += flash_slides(TM1, 'Bài khóa 1', 51)
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('白家月要去哪儿？', '她要去中国朋友家。'), ('王一雪让她们什么时候到？', '11点前到。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (3,))
out.append(den_luot2('Một bạn rủ bạn kia xuống, bạn kia trả lời.',
                     [('anni', '___，快下来吧！'), ('baijiayue', '我一会儿就___。')], '小雪，快下来吧！——我一会儿就下去。',
                     ['___ ơi, mau xuống đi!', 'Một lát nữa mình ___.'], 'Tiểu Tuyết ơi, mau xuống đi! — Một lát nữa mình xuống.'))
# 5. bài khóa 2 (thứ tự PPT: 进来 → ngữ pháp (2) → 爷爷 奶奶 礼物 准备)
out += bk('Bài khóa 2', BK2, K2, (2, 4, 6))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
out.append(vocab_slide('进来', '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Bổ ngữ xu hướng đơn (2)', 'V + (O) + 来/去: tân ngữ chỉ NƠI CHỐN đặt trước 来/去; tân ngữ chỉ SỰ VẬT đặt trước hoặc sau.',
                     [('上课了，你们快进教室来吧。', ['进教室来'], 'Vào học rồi, các em mau vào lớp đi.'),
                      ('他回家去了。', ['回家去'], 'Anh ấy về nhà rồi.'),
                      ('爸爸今天买回了很多水果。', ['买回'], 'Hôm nay bố mua về rất nhiều hoa quả.'),
                      ('妈妈拿出了二十块钱。', ['拿出'], 'Mẹ lấy ra hai mươi đồng.')],
                     note='✓ 进教室来　✗ 进来教室　·　Cũng dùng: 买回、拿出、走进 + tân ngữ'))
for h in ['爷爷', '奶奶', '礼物', '准备']: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(fill_slide('Ngữ pháp · 语法 · V + O + 来/去', '完成对话', 'Dùng từ trong ngoặc hoàn thành hội thoại.', [],
                      [('B：他吃完了，已经', '回公司去', '了。（回）'), ('A：这么多水果是谁', '送来', '的？（送）'),
                       ('B：我看见他', '走进', '书店了。（走）')], grammar=True))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in TM2], ['quà, quà tặng', 'vào, đi vào (đây)', 'chuẩn bị', 'bà nội', 'ông nội']))
out += flash_slides(TM2, 'Bài khóa 2', 52)
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('王一雪给她们介绍了谁？', '孩子们的爷爷和奶奶。'), ('白家月和安妮准备什么了？', '她们准备了礼物。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (2, 4, 6))
out.append(den_luot2('Tặng quà cho bạn, bạn kia đáp lại.',
                     [('baijiayue', '这是送你的___。'), ('liuyeye', '你太客气了，还拿___来！')], '这是送你的礼物。——你太客气了，还拿礼物来！',
                     ['Đây là ___ tặng bạn.', 'Bạn khách sáo quá, còn mang ___ đến!'], 'Đây là quà tặng bạn. — Bạn khách sáo quá, còn mang quà đến!'))
# 6. bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (2, 5))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
for h in TM3: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(gram_list('Ngữ pháp · 语法 · Cấu trúc “都……了”', '都……了: đã… rồi — nhấn mạnh (thời gian đã muộn, việc đã làm rồi), thường kèm ý thúc giục.',
                     [('都12点了，我们吃饭吧。', ['都', '了'], 'Đã 12 giờ rồi, chúng ta ăn cơm thôi.'),
                      ('都8点半了，你还不起床吗？', ['都', '了'], 'Đã 8 rưỡi rồi, con còn chưa dậy à?'),
                      ('我都去过北京了，不想再去了。', ['都', '了'], 'Tôi đi Bắc Kinh rồi, không muốn đi nữa.')],
                     note='都 + thời gian + 了: đã muộn · 都 + V(过) + 了: đã làm rồi'))
out.append(fill_slide('Ngữ pháp · 语法 · 都……了', '完成对话', 'Dùng “都……了” hoàn thành hội thoại.', [],
                      [('A：', '都八点了', '，我们快走吧。'), ('A：你这么晚回来，我们', '都吃完饭了', '。'),
                       ('A：你的病', '都好了', '，为什么还不去上班？')], grammar=True))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in ['奶茶', '跟', '礼物', '准备', '一会儿']], ['chuẩn bị', 'trà sữa', 'một lát', 'với, và', 'quà, quà tặng']))
out += flash_slides(TM3 + ['礼物', '准备', '等', '快'], 'Bài khóa 3', 53)
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('今天的菜是谁做的？', '是王一雪自己做的。'), ('奶茶是谁买的？在哪儿买的？', '是爷爷在前边的商场买的。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (2, 5))
out.append(den_luot2('Khen đồ ăn / đồ uống, bạn kia trả lời.',
                     [('baijiayue', '___也很好喝，是你自己做的吗？'), ('wangyixue', '不是，___是___买的。')], '奶茶也很好喝，是你自己做的吗？——不是，奶茶是爸爸买的。',
                     ['___ cũng rất ngon, bạn tự làm à?', 'Không, ___ là ___ mua.'], 'Trà sữa cũng ngon, bạn tự làm à? — Không, trà sữa là bố mua.'))
# 7. bài khóa 4 (đoạn văn)
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
for h in TM4: out.append(vocab_slide(h, '生词 · Từ mới'))
out.append(noi_tu('Bài khóa 4 · Nối từ', [(V[h][0], h) for h in ['走', '酒店', '奶茶', '爷爷', '下去']], ['ông nội', 'khách sạn', 'xuống, xuống (đó)', 'đi bộ, đi', 'trà sữa']))
out += flash_slides(['走', '酒店', '进来', '奶奶', '跟', '下面'], 'Ôn từ · Cả bài', 54)
out.append(qa_slide('Bài khóa 4', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?',
                    [('回国前，白家月请王一雪到饭店吃饭。', '✗ 不对。她们去一雪姐家了。'), ('因为吃了太多东西，所以她们是走回酒店的。', '✓ 对。')], audio=BK4[3]))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))
out.append(den_luot2('Kể về một lần đến chơi nhà bạn.',
                     [('baijiayue', '到他家的时候，___都___了。'), ('anni', '我们吃完饭是___回___的。')], '到他家的时候，饭菜都做好了。我们吃完饭是走回家的。',
                     ['Khi đến nhà bạn ấy, ___ đã ___ rồi.', 'Ăn xong chúng mình ___ về ___.'], 'Khi đến nhà bạn ấy, cơm canh đã nấu xong. Ăn xong chúng mình đi bộ về nhà.'))
# 8. luyện tập
out.append(fill_slide('Bài tập tổng hợp · 练习', '选词填空 · Điền từ', 'Chọn từ điền vào chỗ trống.', ['奶茶', '下面', '等', '走', '跟'],
                      [('你喝过', '奶茶', '吗？好不好喝？'), ('桌子', '下面', '有一个绿色的书包。'), ('同学们，', '跟', '我来。看，这是我们的新教室。'),
                       ('A：我不想打车，想', '走', '回学校。　B：好啊。'), ('A：公交车还没来。　B：再', '等', '一下吧。')]))
out.append(pic_fill('Bài tập tổng hợp · 练习', '看图说话', 'Dùng từ và ngữ pháp của bài, nói về các tranh (bấm để xem gợi ý).',
                    [('mt-1.webp', '', '都八点了', '，你还不起来？'), ('mt-2.webp', '他们要看电影，现在已经', '进去了', '。'),
                     ('mt-3.webp', '晚饭', '一会儿', '就做好了。'), ('mt-4.webp', '她', '拿出来', '一个苹果。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 安妮 · B 白家月',
                      'Một người ở tầng trên, một người ở dưới, gọi điện hẹn gặp:', '我不上去了，就在下面等你。', 'Mình không lên nữa, đợi bạn ở dưới này.'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo nhóm', 'Phân vai: 王一雪 · 白家月 · 刘爷爷',
                      'Ba người một nhóm, giới thiệu người nhà và tặng quà:', '这是送你们的礼物。', 'Đây là quà tặng ông bà ạ.'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai: A 王一雪 · B 白家月',
                      'Nói em thích uống gì, mua ở đâu:', '奶茶是爷爷买的。', 'Trà sữa là ông nội mua.'))
out.append(speak_slide('Luyện nói · 课堂活动', 'Đóng vai', 'Nhóm 4 người: chủ nhà, 2 người nhà, 1 khách.',
                       [('天中，快进来！', 'Thiên Trung, mau vào đi!'), ('这是我爷爷、奶奶。', 'Đây là ông bà nội mình.'),
                        ('爷爷、奶奶，你们好！', 'Cháu chào ông bà ạ!'), ('这是送你们的礼物。', 'Đây là quà tặng ông bà ạ.'),
                        ('你太客气了，快坐吧！', 'Cháu khách sáo quá, mau ngồi đi!')],
                       side=M + 'nhom-k2.webp', box_title='Hội thoại mẫu', rh=10.6, y0=26.0, zsz=28))
out.append(speak_slide('Luyện nói · 说一说', 'Bài nói mẫu', 'Kể về lần đầu em đến nhà một người bạn.',
                       [('我第一次去中国朋友家的时候，', 'Lần đầu đến nhà bạn Trung Quốc,'), ('给他的爷爷、奶奶准备了礼物。', 'tôi chuẩn bị quà cho ông bà bạn ấy.'),
                        ('到他家的时候，饭菜都做好了。', 'Khi đến nơi, cơm canh đã nấu xong.'), ('我们吃了很多好吃的，', 'Chúng tôi ăn rất nhiều món ngon,'),
                        ('吃完饭我们是走回酒店的。', 'ăn xong chúng tôi đi bộ về khách sạn.')],
                       side=M + 'nhom-k3.webp', box_title='Bài nói mẫu', rh=10.6, y0=26.0))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['就', '在下面', '我', '等你'], '我就在下面等你。', 'Mình đợi bạn ở ngay dưới này.'),
                                                   (['进', '你们', '教室来吧', '快'], '你们快进教室来吧。', 'Các em mau vào lớp đi.'),
                                                   (['了', '都', '十二点', '我们吃饭吧'], '都十二点了，我们吃饭吧。', 'Đã 12 giờ rồi, chúng ta ăn cơm thôi.')]))
# bộ thủ + tập viết (SBT tr.041: 草字头 艹 · 广字头 广)
out.append(bo_thu([('茶', '艹 + 余', '→ chá'), ('菜', '艹 + 采', '→ cài'), ('店', '广 + 占', '→ diàn'), ('床', '广 + 木', '→ chuáng')],
                  '艹  广', 'cǎozìtóu · guǎngzìtóu', 'Các chữ có 艹 / 广 liên quan đến gì?',
                  '艹 (草字头): cây cỏ — 茶, 菜 · 广 (广字头): nhà cửa — 店, 床.'))
out.append(tap_viet([('茶', 'chá', '红茶', '红茶是朋友送来的。'), ('菜', 'cài', '中国菜', '我喜欢吃中国菜。'),
                     ('店', 'diàn', '酒店', '我们走回酒店吧。'), ('床', 'chuáng', '起床', '都八点了，起床吧。')]))
# mở rộng từ (字词拓展 SBT tr.042): 等+公交车→等车 · 请+进来→请进 · 奶茶+商店→奶茶店
out.append(compound_slide('Mở rộng từ · 字词拓展', '“公交车”中的“车”、“进来”中的“进”和“商店”中的“店” nghĩa là gì?',
                          [(('等', 'děng'), ('公交车', 'gōngjiāochē'), ('等车', 'děng chē', 'đợi xe')),
                           (('请', 'qǐng'), ('进来', 'jìnlai'), ('请进', 'qǐng jìn', 'mời vào')),
                           (('奶茶', 'nǎichá'), ('商店', 'shāngdiàn'), ('奶茶店', 'nǎichádiàn', 'quán trà sữa'))]))
out.append(fill_slide('Mở rộng từ · 字词拓展', '做一做', 'Dùng từ mới vừa học hoàn thành câu.', ['等车', '请进', '奶茶店'],
                      [('这就是我的家，', '请进', '。'), ('前边有一家', '奶茶店', '，你去过吗？'), ('你到了吗？我', '等车', '呢，公交车还没来。')]))
# từ vựng mở rộng: cách xưng hô
out.append(ext_cards('Từ vựng mở rộng · 称呼 (1)', [('爷爷', 'yéye', 'ông nội', 'ch-yeye.webp'), ('奶奶', 'nǎinai', 'bà nội', 'ch-nainai.webp'),
                                               ('外公', 'wàigōng', 'ông ngoại', 'ch-waigong.webp'), ('外婆', 'wàipó', 'bà ngoại', 'ch-waipo.webp')]))
out.append(ext_cards('Từ vựng mở rộng · 称呼 (2)', [('叔叔', 'shūshu', 'chú (bố của bạn)', 'ch-shushu.webp'), ('阿姨', 'āyí', 'cô, dì (mẹ của bạn)', 'ch-ayi.webp'),
                                               ('哥哥', 'gēge', 'anh trai', 'ch-gege.webp'), ('姐姐', 'jiějie', 'chị gái', 'ch-jiejie.webp')]))
# 9. tổng kết, 生词表, BTVN, tạm biệt
out.append(tong_ket(TM1, TM2 + TM3 + TM4, [('V + 来 / 去', '我不上去了，就在下面等你。'), ('V + (O) + 来 / 去', '你们快进教室来吧。'),
                                          ('都……了', '都12点了，我们吃饭吧。')], 'Phần 1', 'Phần 2', ' '))
out.append(vocab_table('生词表 · Tổng hợp từ vựng', ALLW, 1))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Quay video đọc phân vai một bài khóa của bài 5',
                       '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Viết 5 câu kể lần đầu em đến nhà bạn (dùng 上来/下去, 都……了)', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 6'))
finish(out)
