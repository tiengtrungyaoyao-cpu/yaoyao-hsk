"""HSK 2 · Bài 8 · 虽然你忘了，但是我记得 — dựng Giảng Đường theo khung tools/hsk2_khung.py + QUY ƯỚC 24/12/2026.
Chưa có PPT vàng của cô → theo sách (tr.064–071) + PPT bản cam NXB (thứ tự từ, ảnh, ví dụ). Không SBT trên Giảng Đường (không bộ thủ, tập viết, 字词拓展).
Bốn từ 左边 右边 妻子 丈夫 đã làm quen ở 热身 1. Chạy: python3 tools/chuan_bi_hsk2_bai8.py && python3 tools/anh_hsk2_bai8.py && python3 tools/dung_slides_hsk2_bai8.py && python3 tools/bai_noi.py hsk-2 8"""
import os
os.environ['YY_KEY'] = '8'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk2 import kiem
from bai_noi_du_lieu import NOI
REVIEW_TITLE = 'Ôn tập · 复习 Bài 6–7'

V = {
 '手表': ('shǒubiǎo', 'dt.', 'đồng hồ đeo tay', 'shoubiao', [('手', 'Bộ thủ: tay'), ('表', 'biǎo: đồng hồ')], [],
         ['这是我从北京买的手表。', '妈妈送了我一块手表。'], 'h-shoubiao.webp'),
 '左边': ('zuǒbian', 'dt.', 'bên trái', 'zuobian', [('工', 'Bộ công (左)'), ('辶', 'Bộ sước: bước đi (边)')], [],
         ['坐在你左边的人是谁？', '我觉得左边的手表更好看。'], 'h-zuobian.webp'),
 '左': ('zuǒ', 'dt.', 'trái', 'zuo', [('𠂇', 'hình bàn tay'), ('工', 'Bộ công')], [], ['往左走就是学校。', '你左手里有什么？'], 'h-zuo.webp'),
 '比': ('bǐ', 'giới./đgt.', 'so với, hơn', 'bi', [('匕', 'hình một người'), ('匕', 'hai người đứng cạnh nhau')], [], ['这个比那个长。', '今天比昨天冷。'], 'h-bi.webp'),
 '右边': ('yòubian', 'dt.', 'bên phải', 'youbian', [('口', 'Bộ khẩu (右)'), ('辶', 'Bộ sước: bước đi (边)')], [],
         ['坐在右边的是我姐姐。', '床的右边是桌子。'], 'h-youbian.webp'),
 '右': ('yòu', 'dt.', 'phải', 'you', [('𠂇', 'hình bàn tay'), ('口', 'Bộ khẩu: miệng')], [], ['往右走就是车站。', '你右手里有什么？'], 'h-you.webp'),
 '记得': ('jìde', 'đgt.', 'nhớ, nhớ là', 'jide', [('讠', 'Bộ ngôn: lời nói (记)'), ('彳', 'Bộ xích (得)')], [],
         ['我记得你的名字。', '我记得星期天是妈妈的生日。'], 'h-jide.webp'),
 '爱情片': ('àiqíngpiàn', 'dt.', 'phim tình cảm', 'aiqingpian', [('友', 'yǒu: bạn (爱)'), ('忄', 'Bộ tâm: trái tim (情)')], [],
          ['我喜欢看爱情片。', '我们看爱情片吧。'], 'h-aiqingpian.webp'),
 '有意思': ('yǒu yìsi', ' ', 'hay, thú vị', 'youyisi', [('月', 'Bộ nguyệt (有)'), ('心', 'Bộ tâm: trái tim (意, 思)')], [],
          ['这本书很有意思。', '中文课很有意思。'], 'h-youyisi.webp'),
 '点': ('diǎn', 'đgt.', 'gọi, chọn (món)', 'dian', [('占', 'zhān (phần trên)'), ('灬', 'Bộ hỏa: lửa')], [],
       ['您好，现在点菜吗？', '我们点这几个菜，谢谢。'], 'h-dian.webp'),
 '虽然': ('suīrán', 'liên.', 'mặc dù, tuy', 'suiran', [('口', 'Bộ khẩu (虽)'), ('灬', 'Bộ hỏa: lửa (然)')], [],
         ['虽然很晚了，但他还在学习。', '虽然我喜欢踢足球，但踢得不太好。'], 'h-suiran.webp'),
 '但是': ('dànshì', 'liên.', 'nhưng', 'danshi', [('亻', 'Bộ nhân: người (但)'), ('日', 'Bộ nhật: mặt trời (是)')], [],
         ['虽然有点儿累，但是我很喜欢游泳。', '虽然很晚了，但是爸爸还没回来。'], 'h-danshi.webp'),
 '花': ('huā', 'đgt.', 'tiêu, chi tiêu', 'hua', [('艹', 'Bộ thảo: cỏ'), ('化', 'huà (gợi âm)')], [],
       ['妈妈买了很多东西，花了不少钱。', '弟弟花了很多时间学游泳。'], 'h-hua.webp'),
 '妻子': ('qīzi', 'dt.', 'vợ', 'qizi', [('女', 'Bộ nữ: phụ nữ (妻)'), ('子', 'Bộ tử')], [],
         ['这是我的妻子。', '这块手表是送给我妻子的。'], 'h-qizi.webp'),
 '丈夫': ('zhàngfu', 'dt.', 'chồng', 'zhangfu', [('丈', 'zhàng'), ('大', 'Bộ đại (夫)')], [],
         ['这是我丈夫。', '星期天，我和丈夫去看电影。'], 'h-zhangfu.webp'),
 '饭馆': ('fànguǎn', 'dt.', 'nhà hàng, quán ăn', 'fanguan', [('饣', 'Bộ thực: ăn'), ('官', 'guān (gợi âm)')], [],
         ['明天我们要去饭馆吃饭。', '饭馆的烤鸭很好吃。'], 'h-fanguan.webp'),
}
TM1 = ['手表', '左边', '左', '比', '右边', '右']; GIANG1 = ['手表', '左', '左边', '右', '右边', '比']  # thứ tự giảng (cô chốt 28/12/2026)
TM2 = ['记得', '爱情片', '有意思']; TM3 = ['点', '虽然', '但是', '花']; TM4 = ['妻子', '丈夫', '饭馆']
ALLW = TM1 + TM2 + TM3 + TM4
def soat(z, i=99):
    b = kiem(z, 8, ALLW[:i + 1] + ['左边', '右边', '妻子', '丈夫'])
    if b: print('!! vượt từ:', z, b)
for i, h in enumerate(ALLW):
    for z in V[h][6]: soat(z, i)

def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=z(py), vi=z(vi), a=M + a + '.mp3')
W_, Lm = '王一雪', '刘明'
K1 = [L(W_, ['你看，这两块手表', '怎么样？'], ['Nǐ kàn, zhè liǎng kuài shǒubiǎo', 'zěnmeyàng?'], ['Anh nhìn này, hai chiếc đồng hồ', 'này thế nào?'], 'k1-1'),
      L(Lm, '都不错！', 'Dōu búcuò!', 'Đều rất đẹp!', 'k1-2'),
      L(W_, '我喜欢左边这个。', 'Wǒ xǐhuan zuǒbian zhège.', 'Em thích chiếc bên trái này.', 'k1-3'),
      L(Lm, ['我也觉得左边的', '比右边的好看。'], ['Wǒ yě juéde zuǒbian de', 'bǐ yòubian de hǎokàn.'], ['Anh cũng thấy chiếc bên trái', 'đẹp hơn chiếc bên phải.'], 'k1-4'),
      L(W_, '你看看要多少钱！', 'Nǐ kànkan yào duōshao qián!', 'Anh nhìn xem bao nhiêu tiền!', 'k1-5'),
      L(Lm, '真不便宜！八千八！', 'Zhēn bù piányi! Bāqiān bā!', 'Thật không rẻ! 8800 tệ!', 'k1-6')]
K2 = [L(Lm, ['今天有不少电影，', '我们看个电影吧。'], ['Jīntiān yǒu bù shǎo diànyǐng,', 'wǒmen kàn ge diànyǐng ba.'], ['Hôm nay có rất nhiều phim,', 'chúng ta đi xem phim nhé.'], 'k2-1'),
      L(W_, '好啊！我们看哪个？', "Hǎo a! Wǒmen kàn nǎge?", 'Hay quá! Chúng ta xem phim nào?', 'k2-2'),
      L(Lm, ['我记得你喜欢看爱情片，', '我们看那个爱情片，', '怎么样？'], ['Wǒ jìde nǐ xǐhuan kàn àiqíngpiàn,', 'wǒmen kàn nàge àiqíngpiàn,', 'zěnmeyàng?'], ['Anh nhớ là em thích xem phim tình cảm,', 'chúng ta xem bộ phim tình cảm kia,', 'được không?'], 'k2-3'),
      L(W_, ['还是看这个吧，我看', '网上说这个电影比', '那个爱情片更有意思。'], ['Háishi kàn zhège ba, wǒ kàn', 'wǎngshang shuō zhège diànyǐng bǐ', 'nàge àiqíngpiàn gèng yǒu yìsi.'], ['Xem bộ phim này đi, em thấy', 'trên mạng nói bộ phim này hay hơn', 'bộ phim tình cảm kia.'], 'k2-4'),
      L(Lm, '好。我去买票。', 'Hǎo. Wǒ qù mǎi piào.', 'Được, anh đi mua vé.', 'k2-5'),
      L(W_, ['到网上买吧，网上买', '比在这里买便宜。'], ['Dào wǎngshang mǎi ba, wǎngshang mǎi', 'bǐ zài zhèlǐ mǎi piányi.'], ['Mua trên mạng đi ạ, mua trên mạng', 'rẻ hơn mua ở đây.'], 'k2-6')]
K3 = [L(Lm, ['您好！就要这几个菜吧，', '谢谢！'], ['Nín hǎo! Jiù yào zhè jǐ ge cài ba,', 'xièxie!'], ['Chào chị! Chúng tôi gọi những món', 'này nhé, cảm ơn!'], 'k3-1'),
      L(W_, '怎么点这么多菜？', 'Zěnme diǎn zhème duō cài?', 'Sao anh gọi nhiều món thế?', 'k3-2'),
      L(Lm, ['你想想，', '今天是几月几号？'], ['Nǐ xiǎngxiang,', 'jīntiān shì jǐ yuè jǐ hào?'], ['Em thử nghĩ xem, hôm nay là', 'ngày mấy tháng mấy?'], 'k3-3'),
      L(W_, ['8月27号。', '啊！我的生日！'], ['Bā yuè èrshíqī hào.', 'À! Wǒ de shēngrì!'], ['Ngày 27 tháng 8.', 'A! Là sinh nhật của em!'], 'k3-4'),
      L(Lm, ['生日快乐！虽然你忘了，', '但是我记得。', '看看这是什么？'], ['Shēngrì kuàilè! Suīrán nǐ wàng le,', 'dànshì wǒ jìde.', 'Kànkan zhè shì shénme?'], ['Chúc mừng sinh nhật! Mặc dù em quên,', 'nhưng anh vẫn nhớ.', 'Em nhìn xem, đây là cái gì nào?'], 'k3-5'),
      L(W_, ['手表！吃饭、看电影、', '买手表，今天花了', '不少钱吧？'], ['Shǒubiǎo! Chī fàn, kàn diànyǐng,', 'mǎi shǒubiǎo, jīntiān huāle', 'bù shǎo qián ba?'], ['Đồng hồ đeo tay! Ăn cơm, xem phim,', 'mua đồng hồ, hôm nay tiêu', 'không ít tiền nhỉ?'], 'k3-6'),
      L(Lm, ['虽然花了一些钱，', '但是我们过了一个', '快乐的生日。'], ['Suīrán huāle yìxiē qián,', 'dànshì wǒmen guòle yí ge', 'kuàilè de shēngrì.'], ['Mặc dù đã tiêu một ít tiền,', 'nhưng chúng ta đã đón một', 'sinh nhật vui vẻ.'], 'k3-7')]
P4 = [('虽然妻子忘了今天是自己的生日，但是丈夫记得。', 'Mặc dù người vợ quên mất hôm nay là sinh nhật của mình, nhưng người chồng vẫn nhớ.', M + 'k4-1.mp3'),
      ('丈夫请妻子去饭馆吃饭、去电影院看电影，还给妻子买了一块非常漂亮的手表。', 'Anh ấy mời vợ đi ăn ở nhà hàng, đi xem phim ở rạp chiếu phim, còn mua cho cô ấy một chiếc đồng hồ rất đẹp.', M + 'k4-2.mp3'),
      ('妻子觉得今天很快乐。', 'Người vợ cảm thấy hôm nay rất vui.', M + 'k4-3.mp3')]
BK1 = ('在商场', 'Vương Nhất Tuyết và Lưu Minh đang mua sắm ở trung tâm thương mại.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在电影院外面', 'Vương Nhất Tuyết và Lưu Minh trò chuyện bên ngoài rạp chiếu phim.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在饭馆', 'Vương Nhất Tuyết và Lưu Minh đang gọi món trong nhà hàng.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('王一雪和刘明的一天', 'Tiểu Ngữ kể lại một ngày của Vương Nhất Tuyết và Lưu Minh.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
out = []
TEN = ('虽然你忘了，但是我记得', 'Suīrán nǐ wàng le, dànshì wǒ jìde', 'Mặc dù em quên, nhưng anh vẫn nhớ')
out.append(cover_hsk2('第八课', TEN[0], 'Bài 8 · ' + TEN[2]))
out.append(banner(B1, 8, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp'))
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('左边的比右边的好看。', 'So sánh hơn với 比, so sánh kém với 没有'), ('这个电影更有意思。', 'So sánh có 更 / 还: “còn… hơn nữa”'),
                                              ('虽然……，但是……', 'Mặc dù… nhưng…'), ('生日快乐！', 'Nói về việc tổ chức sinh nhật')]))
# ôn tập (Bài 6–7)
V_MEAN.update({'礼物': 'quà', '生日': 'sinh nhật', '忘': 'quên', '爱好': 'sở thích', '开始': 'bắt đầu', '运动': 'thể thao, vận động', '舒服': 'thoải mái'})
out.append(noi_tu('Ôn tập · 复习 Bài 6–7 · Nối từ', [('wàng', '忘'), ('shūfu', '舒服'), ('àihào', '爱好'), ('kāishǐ', '开始'), ('yùndòng', '运动')],
                  ['bắt đầu', 'quên', 'thể thao, vận động', 'thoải mái', 'sở thích'], tab='sc'))
out.append(review_qa('你跑步跑得快不快？', '我跑步跑得……。', ('hong', 'yaoyao')))
out.append(review_qa('你一下课就做什么？', '我一下课就……。', ('mac', 'yaoyao')))
# khởi động: 热身 1, 2 của sách
out.append(guess([('左边', 'zuǒbian'), ('右边', 'yòubian'), ('妻子', 'qīzi'), ('丈夫', 'zhàngfu')],
                 [(3, M + 'ws-zhangfu.webp'), (1, M + 'h-youbian.webp'), (0, M + 'h-zuobian.webp'), (2, M + 'ws-qizi.webp')]))
out.append(table_slide('Khởi động · 热身 2', '反义词', 'Nói từ trái nghĩa của những từ sau.', ['', 'Từ', 'Từ trái nghĩa'],
                       [('1', '贵', '便宜'), ('2', '大', '小'), ('3', '热', '冷'), ('4', '多', '少'), ('5', '早', '晚')], tab='kw'))

# bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (3,))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
MR = []
def mr(t, img, rows, note):
    for r in rows: MR.append(r[3])
    return mr_slide(t, img, rows, note)
for h in GIANG1:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '手表':
        out.append(mr('Mở rộng · 块', 'h-shoubiao.webp', [('一块手表', 'yí kuài shǒubiǎo', 'một chiếc đồng hồ', '他有一块新手表。'), ('一块蛋糕', 'yí kuài dàngāo', 'một miếng bánh kem', '我想吃一块蛋糕。'),
                            ('一块钱', 'yí kuài qián', 'một tệ', '这个苹果一块钱。')], 'số + 块 + 手表 / 蛋糕 / 钱'))
    if h == '右边':
        out.append(trai_nghia('Mở rộng · Từ trái nghĩa', [('左', 'zuǒ', 'trái', 'h-zuo.webp', 'zuo', '往左走。', 'Đi về bên trái.'), ('右', 'yòu', 'phải', 'h-you.webp', 'you', '往右走。', 'Đi về bên phải.')], '左边 ↔ 右边　·　左手 ↔ 右手'))
        out.append(mr('Mở rộng · 左 / 右 + …', 'h-youbian.webp', [('左手 · 右手', 'zuǒshǒu · yòushǒu', 'tay trái · tay phải', '他用左手写字。'), ('往左走 · 往右走', 'wǎng zuǒ zǒu · wǎng yòu zǒu', 'đi về bên trái · phải', '你往右走，一会儿就到。'),
                            ('在……左边 · 右边', 'zài…… zuǒbian · yòubian', 'ở bên trái · phải…', '超市在饭店的左边。')], 'A + 在 + B + (的) 左边 / 右边'))
        out.append(phuong_huong('Tổng kết · Vị trí và phương hướng', [('pv-shang.webp', '上边', 'shàngbian', 'bên trên'), ('pv-xia.webp', '下边', 'xiàbian', 'bên dưới'), ('pv-qian.webp', '前边', 'qiánbian', 'phía trước'), ('pv-hou.webp', '后边', 'hòubian', 'phía sau'),
                                ('pv-zuo.webp', '左边', 'zuǒbian', 'bên trái'), ('pv-you.webp', '右边', 'yòubian', 'bên phải'), ('pv-li.webp', '里边', 'lǐbian', 'bên trong'), ('pv-wai.webp', '外边', 'wàibian', 'bên ngoài'),
                                ('pv-zhong.webp', '中间', 'zhōngjiān', 'ở giữa'), ('pv-dui.webp', '对面', 'duìmiàn', 'đối diện'), ('pv-pang.webp', '旁边', 'pángbiān', 'bên cạnh'), ('pv-laban.webp', '东 西|南 北', 'dōng xī|nán běi', 'bốn phương')]))
    if h == '比':   # ngữ pháp đặt ngay sau từ của nó
        out.append(np_('Câu so sánh (1)', [('我也觉得左边的比右边的好看。', ['比', '好看'], 'Tôi cũng thấy cái bên trái đẹp hơn cái bên phải.'), ('今天比昨天冷。', ['比', '冷'], 'Hôm nay lạnh hơn hôm qua.'),
                                 ('他觉得踢足球比打篮球有意思。', ['比', '有意思'], 'Anh ấy thấy đá bóng thú vị hơn chơi bóng rổ.'), ('昨天没有今天冷。', ['没有', '冷'], 'Hôm qua không lạnh bằng hôm nay.')]))
        out.append(boxes('Ngữ pháp · 比较句 (1)', 'So sánh hai người, hai vật khác nhau về tính chất, trạng thái.',
                 [{'h': '比', 'f': 'A + 比 + B + Adj', 'm': 'A … hơn B', 'ex': ['今天比昨天冷。', '这个比那个贵。'], 'hl': ['比']},
                  {'h': '没有', 'f': 'A + 没有 + B + Adj', 'm': 'So sánh kém: A không … bằng B', 'ex': ['昨天没有今天冷。', '那个没有这个贵。'], 'hl': ['没有']},
                  {'h': '吗？', 'f': 'A + 比 + B + Adj + 吗？', 'm': 'A có … hơn B không?', 'ex': ['今天比昨天冷吗？', '这个比那个贵吗？'], 'hl': ['比', '吗']}], ''))
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in ['手表', '左边', '比', '右边', '左']], ['so với, hơn', 'bên phải', 'đồng hồ đeo tay', 'trái', 'bên trái']))
out += flash_slides(TM1, 'Bài khóa 1', 81)
out.append(nghe_chon('Bài khóa 1', [('王一雪和刘明在看什么？', ['钱', '手表', '裤子'], 1), ('王一雪和刘明看的东西多少钱？', ['5800元', '6800元', '8800元'], 2)], BK1[3]))
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('王一雪和刘明觉得哪块手表好看？', '他们觉得左边的手表好看。'), ('王一雪和刘明觉得手表贵不贵？', '他们觉得手表很贵，真不便宜。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (3,))

# bài khóa 2
out += bk('Bài khóa 2', BK2, K2, (3,))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
for h in TM2:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '记得':
        out.append(mr('Mở rộng · 记得 ↔ 忘', 'h-jide.webp', [('记得 + N', 'jìde', 'nhớ (ai, cái gì)', '你还记得我吗？'), ('记得 + V', 'jìde', 'nhớ (làm gì)', '明天记得早点儿来。'),
                            ('不记得了', 'bú jìde le', 'không nhớ nữa', '她的电话号码我不记得了。')], '记得 ↔ 不记得 / 忘了'))
    if h == '有意思':
        out.append(mr('Mở rộng · 有意思', 'h-youyisi.webp', [('很有意思', 'hěn yǒu yìsi', 'rất hay', '他说话很有意思。'), ('有意思的书', 'yǒu yìsi de shū', 'cuốn sách hay', '我买了一本有意思的书。'),
                            ('有没有意思？', 'yǒu méiyǒu yìsi?', 'có hay không?', '那个电影有没有意思？')], '很 / 真 / 更 + 有意思'))
out.append(np_('Câu so sánh (2)', [('这个电影比那个爱情片更有意思。', ['比', '更'], 'Bộ phim này còn hay hơn bộ phim tình cảm kia.'), ('今天比昨天更热。', ['比', '更'], 'Hôm nay còn nóng hơn hôm qua.'),
                                 ('我觉得奶茶比牛奶还好喝。', ['比', '还'], 'Tôi thấy trà sữa còn ngon hơn sữa.')]))
out.append(dung_khong('他比我很高。'))
out.append(boxes('Ngữ pháp · 比较句 (2)', 'B đã rất…, A còn … hơn nữa → thêm 更 / 还 trước tính từ.',
                 [{'h': '更', 'f': 'A + 比 + B + 更 + Adj', 'm': 'A còn … hơn B', 'ex': ['今天比昨天更热。', '(昨天很热，今天更热)'], 'hl': ['比', '更']},
                  {'h': '还', 'f': 'A + 比 + B + 还 + Adj', 'm': 'A còn … hơn cả B', 'ex': ['奶茶比牛奶还好喝。', '(牛奶很好喝，奶茶更好喝)'], 'hl': ['比', '还']},
                  {'h': '✗ 很 · 非常', 'f': 'A + 比 + B + 很 + Adj', 'm': 'Không dùng 很, 非常, 真, 太', 'ex': ['✗ 今天比昨天很热。', '✓ 今天比昨天更热。'], 'hl': ['很', '更']}],
                 '✗ 这个比那个非常贵。　→　✓ 这个比那个更贵。'))
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in ['记得', '爱情片', '有意思', '手表', '右边']], ['bên phải', 'phim tình cảm', 'đồng hồ đeo tay', 'nhớ, nhớ là', 'hay, thú vị']))
out += flash_slides(TM2 + ['手表', '比', '左边'], 'Bài khóa 2', 82)
out.append(nghe_chon('Bài khóa 2', [('王一雪和刘明要去做什么？', ['去吃饭', '看电影', '买东西'], 1), ('王一雪要在哪儿买票？', ['网上', '电影院', '商场里'], 0)], BK2[3]))
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('王一雪喜欢看什么电影？', '她喜欢看爱情片。'), ('王一雪为什么要到网上买票？', '因为网上买比在电影院买便宜。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (3,))

# bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (4,))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
for h in TM3:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '点':
        out.append(mr('Mở rộng · 点', 'h-dian.webp', [('点菜', 'diǎn cài', 'gọi món', '我们点菜吧。'), ('点好了', 'diǎnhǎo le', 'gọi xong rồi', '菜点好了，你看看。'), ('多点几个', 'duō diǎn jǐ ge', 'gọi thêm vài món', '今天人多，多点几个菜。')], '点 + 菜 / 饮料'.replace('饮料', '奶茶')))
    if h == '但是':   # ngữ pháp đặt ngay sau từ của nó
        out.append(np_('虽然……，但是……', [('虽然你忘了，但是我记得。', ['虽然', '但是'], 'Mặc dù em quên, nhưng anh vẫn nhớ.'), ('外边下雪了，但是不太冷。', ['但是'], 'Bên ngoài tuyết rơi rồi, nhưng không lạnh lắm.'),
                                            ('虽然觉得有点儿累，我还是走回家了。', ['虽然', '还是'], 'Mặc dù thấy hơi mệt, tôi vẫn đi bộ về nhà.')]))
        out.append(boxes('Ngữ pháp · 虽然……，但是……', 'Vế trước nêu một sự thật, vế sau nói điều trái với suy nghĩ thông thường.',
                         [{'h': 'Dùng cả cặp', 'f': '虽然 A，但是 B', 'm': 'Mặc dù A nhưng B', 'ex': ['虽然你忘了，但是我记得。', '虽然很贵，但是很好看。'], 'hl': ['虽然', '但是']},
                          {'h': 'Chỉ dùng 但是', 'f': 'A，但是 B', 'm': 'A nhưng B', 'ex': ['外边下雪了，但是不太冷。', '我喜欢跑步，但是跑得不快。'], 'hl': ['但是']},
                          {'h': 'Chỉ dùng 虽然', 'f': '虽然 A，还是 B', 'm': 'Mặc dù A, vẫn B', 'ex': ['虽然很累，我还是去了。', '虽然下雨，他还是来了。'], 'hl': ['虽然', '还是']}],
                         '但是 đứng ở đầu vế 2, trước chủ ngữ：✓ 虽然下雨了，但是我不冷。　✗ 我但是不冷'))
    if h == '花':
        out.append(mr('Mở rộng · 花 + …', 'h-hua.webp', [('花钱', 'huā qián', 'tiêu tiền', '你今天花了多少钱？'), ('花时间', 'huā shíjiān', 'tốn thời gian', '学汉语要花很多时间。'), ('花在……上', 'huā zài…… shang', 'tiêu vào…', '我的钱都花在书上了。')], '花 + 了 + 钱 / 时间'))
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in TM3 + ['记得']], ['nhưng', 'tiêu, chi tiêu', 'nhớ, nhớ là', 'gọi, chọn (món)', 'mặc dù, tuy']))
out += flash_slides(TM3 + ['有意思', '记得'], 'Bài khóa 3', 83)
out.append(nghe_chon('Bài khóa 3', [('今天是几月几号？', ['1月21号', '1月27号', '8月27号'], 2), ('刘明给王一雪买了什么礼物？', ['手表', '电影票', '好吃的'], 0)], BK3[3]))
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.',
                    [('刘明为什么点很多菜？', '因为今天是王一雪的生日。'), ('王一雪记得今天是自己的生日吗？', '她不记得，她忘了。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (4,))

# bài khóa 4 (đoạn văn)
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
for h in TM4:
    out.append(vocab_slide(h, '生词 · Từ mới'))
    if h == '饭馆':
        out.append(mr('Mở rộng · 请 (mời khách)', 'h-fanguan.webp', [('请我吃饭', 'qǐng wǒ chī fàn', 'mời tôi ăn cơm', '丈夫请妻子去饭馆吃饭。'), ('请我看电影', 'qǐng wǒ kàn diànyǐng', 'mời tôi xem phim', '昨天朋友请我看电影了。'),
                            ('我请你', 'wǒ qǐng nǐ', 'mình mời bạn', '今天的奶茶我请你。')], 'A + 请 + B + V + O'))
out.append(noi_tu('Bài khóa 4 · Nối từ', [(V[h][0], h) for h in TM4 + ['虽然', '花']], ['chồng', 'tiêu, chi tiêu', 'nhà hàng, quán ăn', 'vợ', 'mặc dù, tuy']))
out += flash_slides(TM4 + ['点', '但是', '爱情片'], 'Ôn từ · Cả bài', 84)
out.append(qa_slide('Bài khóa 4', '听后判断', 'Nghe bài khóa, câu sau đúng hay sai?',
                    [('丈夫忘了妻子的生日。', '✗ 不对。丈夫记得妻子的生日。'), ('妻子给丈夫买了一块手表。', '✗ 不对。丈夫给妻子买了一块手表。')], audio=BK4[3]))
out.append(nghe_chon('Bài khóa 4', [('妻子忘了什么？', ['自己的生日', '丈夫的生日', '孩子的生日'], 0), ('丈夫没请妻子做什么？', ['去吃饭', '看电影', '去唱歌'], 2)], BK4[3], label='读后选择', ins='Đọc to bài khóa, sau đó chọn đáp án đúng.'))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))

# luyện tập (y nguyên sách tr.071)
out.append(fill_multi('Bài tập tổng hợp · 综合练习', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['左边', '记得', '手表', '有意思', '花'],
                      [['我的', '手表', '在哪儿？你看见了吗？'], ['我', '记得', '那个超市卖画笔，我们过去看看。'], ['我们在商场买了很多东西，', '花', '了很多钱。'],
                       ['A：我昨天看的那个电影很', '有意思', '。', '|', 'B：有时间我也去看看。'], ['A：', '左边', '这个人是你妹妹吗？', '|', 'B：是我姐姐，她比我大。']]))
out.append(pic_fill_ngang('Bài tập tổng hợp · 综合练习', '看图说话', 'Dùng từ và điểm ngữ pháp của bài, miêu tả các tranh.',
                    [('mt-1.webp', '虽然他', '点了很多菜', '，', '|', '但是都吃完了。'), ('mt-2.webp', '', '虽然', '很晚了，', '但是', '他', '|', '还在教室里学习。'),
                     ('mt-3.webp', '这两件衣服都不错，但是我觉得', '|', '黑色的', '比', '白色的', '更', '好看。'), ('mt-4.webp', '我觉得你做的菜', '比', '饭馆', '|', '的菜还好吃。')]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 王一雪 · B 刘明',
                      'Hai người một nhóm, so sánh hai đồ vật của mình (bút, sách, túi…):', '我觉得左边的比右边的好看。', 'Mình thấy cái bên trái đẹp hơn cái bên phải.'))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Rủ bạn đi xem phim: xem phim gì, mua vé ở đâu?',
                      'So sánh hai bộ phim, hai cách mua vé rồi cùng quyết định:', '这个电影比那个更有意思。', 'Bộ phim này còn hay hơn bộ kia.'))
out.append(speak_slide('Luyện nói · 课堂活动', '角色扮演', 'Nhóm 3 người: một nhân viên phục vụ, hai khách gọi món.',
                       [('A：您好，现在点菜吗？', 'Xin chào, bây giờ anh chị gọi món chưa ạ?'), ('B：点。这个鱼和那个鱼，哪个好吃？', 'Gọi luôn. Cá này với cá kia, món nào ngon?'),
                        ('A：这个鱼比那个鱼更好吃。', 'Món cá này còn ngon hơn món kia ạ.'), ('C：虽然有点儿贵，但是我想吃。', 'Tuy hơi đắt nhưng mình muốn ăn.'), ('B：好，就要这几个菜吧，谢谢！', 'Được, lấy mấy món này nhé, cảm ơn!')], rh=11.6, y0=26.0))
tieu, de, tab_, DOAN = NOI['hsk-2', '8']
out += bai_noi(tieu, de, DOAN)   # tools/bai_noi.py dựng lại kiểu mới (câu hỏi → từng phần) + file nghe
for zh, _ in DOAN: soat(zh)
# bài tập ngữ pháp (完成对话 của 小语讲堂, y nguyên sách)
out.append(fill_multi('Ngữ pháp · 语法 · 比较句 (1)', '完成对话', 'Hoàn thành hội thoại.', [],
                      [['A：这家饭店有包子、饺子和面条儿。你想吃什么？', '|', 'B：饺子吧，我觉得', '饺子比包子好吃', '。'], ['A：这家书店', '比前边那家大', '。', '|', 'B：对，前边那家书店太小了。'],
                       ['A：这条黑色的裤子', '比那条白色的长', '。', '|', 'B：是，我也觉得有点儿长，还是买那条白色的吧。']], grammar=True))
out.append(fill_multi('Ngữ pháp · 语法 · 比较句 (2)', '完成对话', 'Hoàn thành hội thoại.', [],
                      [['A：你想不想喝红茶？我家的红茶很好喝。', '|', 'B：我喜欢绿茶，', '绿茶比红茶更好喝', '。'], ['A：今天晚上真冷啊！', '|', 'B：', '明天比今天更冷', '，你明天早上起床后多穿点儿。'],
                       ['A：妈妈，您的床', '比我的床还舒服', '。', '|', 'B：你觉得我的床更舒服，那你就在这儿睡吧。']], grammar=True))
out.append(fill_multi('Ngữ pháp · 语法 · 虽然……，但是……', '完成对话', 'Hoàn thành hội thoại.', [],
                      [['A：这儿有到学校的公交车吗？', '|', 'B：虽然有，但是', '很少', '。'], ['A：你喜欢打篮球吗？', '|', 'B：', '虽然喜欢', '，但是打得不太好。'],
                       ['A：你觉得这条白色的裤子怎么样？', '|', 'B：', '虽然有点儿贵，但是很好看', '。']], grammar=True))
out.append(dat_vi_tri('Ngữ pháp · 语法 · Đặt từ vào chỗ đúng', [('比', 'A这块手表B那块C手表D贵。', 'B'), ('更', '今天A比B昨天C冷D。', 'C'), ('但是', '虽然A很晚了，B他C还没D回来。', 'B'), ('还', 'A我觉得B奶茶C比牛奶D好喝。', 'D')]))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['比右边的', '好看', '左边的', '我觉得'], '我觉得左边的比右边的好看。', 'Tôi thấy cái bên trái đẹp hơn cái bên phải.'),
                                                   (['更', '今天', '比昨天', '热'], '今天比昨天更热。', 'Hôm nay còn nóng hơn hôm qua.'),
                                                   (['但是', '虽然你', '忘了', '我记得'], '虽然你忘了，但是我记得。', 'Mặc dù em quên nhưng anh vẫn nhớ.'),
                                                   (['妻子', '丈夫请', '吃饭', '去饭馆'], '丈夫请妻子去饭馆吃饭。', 'Chồng mời vợ đi nhà hàng ăn cơm.')]))
# từ vựng mở rộng theo chủ đề: CÁC LOẠI PHIM (đề xuất, chờ cô duyệt)
PHIM = [('动作片', 'dòngzuòpiàn', 'phim hành động', 'ph-dongzuo.webp'), ('喜剧片', 'xǐjùpiàn', 'phim hài', 'ph-xiju.webp'), ('动画片', 'dònghuàpiàn', 'phim hoạt hình', 'ph-donghua.webp'), ('科幻片', 'kēhuànpiàn', 'phim viễn tưởng', 'ph-kehuan.webp'),
        ('恐怖片', 'kǒngbùpiàn', 'phim kinh dị', 'ph-kongbu.webp'), ('武侠片', 'wǔxiápiàn', 'phim kiếm hiệp', 'ph-wuxia.webp'), ('纪录片', 'jìlùpiàn', 'phim tài liệu', 'ph-jilu.webp'), ('电视剧', 'diànshìjù', 'phim truyền hình', 'ph-dianshiju.webp')]
for k in (0, 4): out.append(ext_cards(f'Từ vựng mở rộng · 电影 ({k // 4 + 1})', PHIM[k:k + 4]))
out.append(speak_slide('Từ vựng mở rộng · 说一说', 'Câu mẫu', 'Dùng tên các loại phim vừa học, hỏi đáp với bạn.',
                       [('你喜欢看什么电影？', 'Bạn thích xem phim gì?'), ('我喜欢看动作片，我觉得动作片比爱情片更有意思。', 'Mình thích phim hành động, thấy hay hơn phim tình cảm.'),
                        ('你为什么不看恐怖片？', 'Sao bạn không xem phim kinh dị?'), ('虽然很有意思，但是我不想一个人看。', 'Tuy rất hay nhưng mình không muốn xem một mình.')], rh=13.0, y0=27.0))
# văn hóa: 小语的彩蛋 – người Trung Quốc thích số nào
out.append(con_so('Văn hóa · 中国人喜欢的数字', [('so-8.webp', '很多中国人|都喜欢8。', '8 (bā) gần âm 发 (fā): phát tài'), ('so-6.webp', '六六大顺', '6: mọi việc suôn sẻ'), ('so-9.webp', '长长久久', '9 (jiǔ) = 久: lâu dài'), ('so-4.webp', '很多人|不喜欢4。', '4 (sì) gần âm 死 (sǐ): chết')]))
# tổng kết
out.append(tong_ket(TM1 + TM2, TM3 + TM4, [('A + 比 / 没有 + B + Adj', '昨天没有今天冷。'), ('A + 比 + B + 更 / 还 + Adj', '今天比昨天更热。'), ('虽然……，但是……', '虽然你忘了，但是我记得。')], 'Phần 1', 'Phần 2', ' '))
out.append(vocab_table('生词表 · Tổng hợp từ vựng', ALLW, 1))
out.append(btvn_slide(['★ Bài tập bắt buộc', '1.  Làm bài ở gian Thanh Đăng (BTVN) trên web', '2.  Quay video đọc phân vai một bài khóa của bài 8',
                       '3.  Chép mỗi chữ mới một dòng, nộp ảnh trên Google Classroom', '☆ Bài tập khuyến khích',
                       '1.  Viết 5 câu so sánh hai đồ vật (dùng 比, 更) và 2 câu 虽然……，但是……', '2.  Chơi các trò ở gian Du Nghệ Uyển']))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 9'))
for z in MR: soat(z)
finish(out)
