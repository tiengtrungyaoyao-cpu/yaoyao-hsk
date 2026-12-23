"""HSK 3 · Bài 1 · 我们去机场接你们 — dựng Giảng Đường theo FORM CHUẨN HSK 2 (khung tools/hsk2_khung.py, quy định 21–22/12/2026).
Nguồn: sách tr.001–009, PPT bản cam NXB `《新HSK教程3》第1课.pptx` (ảnh, ví dụ, thứ tự từ = sách), âm sách 01-1…01-8. Từ 23/12/2026 Giảng Đường không lấy nội dung SBT (bộ thủ, tập viết, 字词拓展).
Không phiên âm ở ví dụ/bài luyện tập (như HSK 2). Chạy: python3 tools/chuan_bi_hsk3_bai1.py && python3 tools/dung_slides_hsk3_bai1.py && python3 tools/bai_noi.py hsk-3 1"""
import os
os.environ['YY_KEY'] = '1'; os.environ['YY_BOOK_DIR'] = 'content/hsk-3'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hsk2_khung.py')).read())
from tu_hsk3 import kiem
REVIEW_TITLE = 'Ôn tập · 复习 HSK 2'
TAM = 'nv-yaoyao.webp'  # từ chưa có ảnh riêng
NG = ('亻', 'Bộ nhân đứng: người')
V = {
 '以为': ('yǐwéi', 'đgt.', 'tưởng là', 'yiwei', [('人', 'Bộ nhân: người (以)'), ('丶', 'Bộ chủ: nét chấm (为)')], [], ['我以为你今天不来。', '我以为他是中国人。'], 'h-yiwei.webp'),
 '像': ('xiàng', 'đgt.', 'giống', 'xiang', [NG, ('象', 'xiàng (gợi âm)')], [], ['她很像她妈妈。', '你们两个人真像！'], 'h-xiang.webp'),
 '长': ('zhǎng', 'đgt.', 'lớn lên, trông (như)', 'zhang', [('长', 'Bộ trường: dài, lớn'), ('长', 'cũng đọc cháng: dài')], [], ['弟弟长得很像爸爸。', '孩子长大了。'], 'h-zhang.webp'),
 '身高': ('shēngāo', 'dt.', 'chiều cao (người)', 'shengao', [('身', 'Bộ thân: thân thể'), ('高', 'Bộ cao: cao')], [], ['你的身高是多少？', '我不知道他的身高。'], 'h-shengao.webp'),
 '米': ('mǐ', 'lượng.', 'mét', 'mi', [('米', 'Bộ mễ: gạo'), ('米', 'mượn âm chỉ “mét”')], [], ['我哥哥身高一米八。', '学校离我家五百米。'], 'h-mi.webp'),
 '瘦': ('shòu', 'tt.', 'gầy', 'shou', [('疒', 'Bộ nạch: bệnh tật'), ('叟', 'sǒu (gợi âm)')], [], ['她比姐姐瘦一点儿。', '生病以后，他瘦了。'], 'h-shou.webp'),
 '接': ('jiē', 'đgt.', 'đón', 'jie', [('扌', 'Bộ thủ: tay'), ('妾', 'qiè (phần phải)')], [], ['我去机场接朋友。', '爸爸每天去学校接妹妹。'], 'h-jie.webp'),
 '行李': ('xíngli', 'dt.', 'hành lý', 'xingli', [('彳', 'Bộ xích: bước đi (行)'), ('木', 'Bộ mộc: cây (李)')], [], ['你的行李真多！', '这是谁的行李？'], 'h-xingli.webp'),
 '丢': ('diū', 'đgt.', 'mất, làm mất', 'diu', [('丿', 'Nét phẩy'), ('去', 'qù: đi mất')], [], ['我的手机丢了。', '别着急，行李没丢。'], 'h-diu.webp'),
 '箱子': ('xiāngzi', 'dt.', 'vali, thùng, hòm', 'xiangzi', [('⺮', 'Bộ trúc: tre (箱)'), ('相', 'xiāng (gợi âm)')], [], ['这个箱子里有什么？', '那个红色的箱子是我的。'], 'h-xiangzi.webp'),
 '号码': ('hàomǎ', 'dt.', 'số (điện thoại…)', 'haoma', [('口', 'Bộ khẩu: miệng (号)'), ('石', 'Bộ thạch: đá (码)')], [], ['你的电话号码是多少？', '请写一下你的手机号码。'], 'h-haoma.webp'),
 '好像': ('hǎoxiàng', 'phó.', 'hình như', 'haoxiang', [('女', 'Bộ nữ: phụ nữ (好)'), ('亻', 'Bộ nhân đứng: người (像)')], [], ['他好像不在家。', '外面好像下雨了。'], 'h-haoxiang.webp'),
 '重要': ('zhòngyào', 'tt.', 'quan trọng', 'zhongyao', [('里', 'Bộ lý: dặm (重)'), ('女', 'Bộ nữ: phụ nữ (要)')], [], ['这件事很重要。', '学习很重要，身体也很重要。'], 'h-zhongyao.webp'),
 '着急': ('zháojí', 'tt.', 'sốt ruột, lo lắng', 'zhaoji', [('目', 'Bộ mục: mắt (着)'), ('心', 'Bộ tâm: tim (急)')], [], ['别着急，我们还有时间。', '弟弟还没回家，妈妈很着急。'], 'h-zhaoji.webp'),
 '护照': ('hùzhào', 'dt.', 'hộ chiếu', 'huzhao', [('扌', 'Bộ thủ: tay (护)'), ('灬', 'Bộ hỏa: lửa (照)')], [], ['出国的时候要拿着护照。', '我的护照在箱子里。'], 'h-huzhao.webp'),
 '服务台': ('fúwùtái', 'dt.', 'quầy dịch vụ', 'fuwutai', [('月', 'Bộ nguyệt (服)'), ('力', 'Bộ lực: sức (务)')], [], ['请问，服务台在哪儿？', '我们去服务台问问吧。'], 'h-fuwutai.webp'),
 '应该': ('yīnggāi', 'năng nguyện', 'nên; chắc là', 'yinggai', [('广', 'Bộ nghiễm: mái nhà (应)'), ('讠', 'Bộ ngôn: lời nói (该)')], [], ['你太累了，应该休息一下。', '他们应该快到了。'], 'h-yinggai.webp'),
 '站': ('zhàn', 'đgt.', 'đứng', 'zhan', [('立', 'Bộ lập: đứng'), ('占', 'zhàn (gợi âm)')], [], ['他站在门口等朋友。', '前面站着一个人。'], 'h-zhan.webp'),
 '中间': ('zhōngjiān', 'dt.', 'ở giữa', 'zhongjian', [('丨', 'Nét sổ (中)'), ('门', 'Bộ môn: cửa (间)')], [], ['我站在爸爸和妈妈中间。', '中间的那个人是我哥哥。'], 'h-zhongjian.webp'),
 '短': ('duǎn', 'tt.', 'ngắn', 'duan', [('矢', 'Bộ thỉ: mũi tên'), ('豆', 'dòu (phần phải)')], [], ['这条裤子太短了。', '我们的时间很短，快走吧。'], 'h-duan.webp'),
 '头发': ('tóufa', 'dt.', 'tóc', 'toufa', [('大', 'Bộ đại: to (头)'), ('又', 'Bộ hựu: tay (发)')], [], ['她的头发很长。', '我妹妹喜欢短头发。'], 'h-toufa.webp'),
 '年轻': ('niánqīng', 'tt.', 'trẻ', 'nianqing', [('干', 'Bộ can (年)'), ('车', 'Bộ xa: xe (轻)')], [], ['我们的老师很年轻。', '那个年轻人是谁？'], 'h-nianqing.webp'),
 '发现': ('fāxiàn', 'đgt.', 'phát hiện, nhận ra', 'faxian', [('又', 'Bộ hựu: tay (发)'), ('王', 'Bộ ngọc (现)')], [], ['我发现他很喜欢运动。', '你发现了什么问题？'], 'h-faxian.webp'),
 '不见': ('bújiàn', 'đgt.', 'biến mất, không thấy', 'bujian', [('一', 'Bộ nhất (不)'), ('见', 'Bộ kiến: nhìn thấy')], [], ['我的猫不见了！', '护照怎么不见了？'], 'h-bujian.webp'),
 '带': ('dài', 'đgt.', 'mang theo; dẫn, đưa', 'dai', [('巾', 'Bộ cân: khăn'), ('冖', 'Bộ mịch: trùm')], [], ['你带护照了吗？', '爸爸带我去看电影。'], 'h-dai.webp'),
 '帮助': ('bāngzhù', 'đgt./dt.', 'giúp đỡ; sự giúp đỡ', 'bangzhu', [('巾', 'Bộ cân: khăn (帮)'), ('力', 'Bộ lực: sức (助)')], [], ['谢谢你的帮助！', '他帮助我学习中文。'], 'h-bangzhu.webp'),
 '照片': ('zhàopiàn', 'dt.', 'ảnh', 'zhaopian', [('灬', 'Bộ hỏa: lửa (照)'), ('片', 'Bộ phiến: tấm, mảnh')], [], ['这是我们家人的照片。', '照片上的人是谁？'], 'h-zhaopian.webp'),
}
TM1 = ['以为', '像', '长', '身高', '米', '瘦', '接']; TM2 = ['行李', '丢', '箱子', '号码', '好像', '重要', '着急', '护照', '服务台']
TM3 = ['应该', '站', '中间', '短', '头发', '年轻']; TM4 = ['发现', '不见', '带', '帮助', '照片']
ALLW = TM1 + TM2 + TM3 + TM4
# ví dụ theo PPT bản cam NXB, câu nào vượt từ đã học thì sửa
for h, ex in {'以为': ['我以为今天会下雨。', '我以为你不在家。'], '像': ['她很像她妈妈。', '小明和小雪写的字很像。'], '长': ['孩子们都长大了。', '这里的花长得很好。'], '米': ['我哥哥身高一米八。', '往前走300米，就能看见车站。'], '瘦': ['我姐姐很瘦。', '你太瘦了，要多吃点儿。'], '接': ['下午四点，我要去机场接我朋友。', '你等我一会儿，我去接你。'], '行李': ['我帮你拿行李。', '你的行李在哪里？'], '丢': ['我的笔丢了。', '他的手机丢了。'], '箱子': ['这个箱子很大，我帮你拿。', '书在箱子里。'], '号码': ['请写下你的号码。', '我知道姐姐的电话号码。'], '好像': ['小明没去学校，他好像有事。', '外面好像下雨了。'], '重要': ['他告诉我一件很重要的事。', '学习很重要，身体也很重要。'], '着急': ['弟弟还没回家，妈妈很着急。', '别着急，我帮你。'], '护照': ['我的护照丢了。', '我看一下你的护照。'], '服务台': ['服务台在那边。', '你去服务台问问。'], '应该': ['我应该十点睡觉。', '他们应该快到了。'], '站': ['她在教室站了很长时间。', '他站在门口等朋友。'], '中间': ['他站在同学们中间。', '左边的人是我哥哥，中间的人是我姐姐。'], '短': ['我每天的学习时间很短。', '这条裤子有点儿短，我不喜欢。'], '头发': ['妈妈的头发是黑色的。', '她的头发很短，很好看。'], '年轻': ['妈妈年轻的时候很漂亮。', '我们的老师很年轻。'], '发现': ['我发现桌子上有一个黑色的本子。', '我发现小猫在睡觉。'], '不见': ['我的笔不见了。', '他的护照不见了，我帮他找找。'], '带': ['爸爸带我去买水果。', '你带书包了吗？'], '帮助': ['大家一起帮助小明找手表。', '谢谢你帮助我。'], '照片': ['看，照片里的人很漂亮。', '我想看你的照片。']}.items(): V[h][6][:] = ex
for i, h in enumerate(ALLW):
    for z in V[h][6]:
        bad = kiem(z, 1, ALLW[:i + 1])
        if bad: print('!! ví dụ vượt từ:', h, z, bad)
def L(s, zh, py, vi, a):
    z = lambda x: x if isinstance(x, list) else [x]
    return dict(s=s, zh=z(zh), py=z(py), vi=z(vi), a=M + a + '.mp3')
LM, YX, BJ, LW = '刘明', '王一雪', '白家月', '李文'
K1 = [L(LM, ['这是杨同乐吗？', '他怎么跟白家月在一起？'], ['Zhè shì Yáng Tónglè ma?', 'Tā zěnme gēn Bái Jiāyuè zài yìqǐ?'], ['Đây là Dương Đồng Lạc à?', 'Sao anh ấy lại ở cùng Bạch Gia Nguyệt?'], 'k1-1'),
      L(YX, ['他不是杨同乐，他叫李文，', '是白家月的好朋友。'], ['Tā bú shì Yáng Tónglè, tā jiào Lǐ Wén,', 'shì Bái Jiāyuè de hǎo péngyou.'], ['Không phải Dương Đồng Lạc, cậu ấy tên Lý Văn,', 'là bạn thân của Bạch Gia Nguyệt.'], 'k1-2'),
      L(LM, ['我还以为是同乐呢，', '他们看上去有点儿像。'], ['Wǒ hái yǐwéi shì Tónglè ne,', 'tāmen kàn shàngqu yǒudiǎnr xiàng.'], ['Anh còn tưởng là Đồng Lạc,', 'họ trông hơi giống nhau.'], 'k1-3'),
      L(YX, ['是长得有点儿像，但是他', '比同乐高，身高有一米八。'], ['Shì zhǎng de yǒudiǎnr xiàng, dànshì tā', 'bǐ Tónglè gāo, shēngāo yǒu yì mǐ bā.'], ['Đúng là trông hơi giống, nhưng cậu ấy', 'cao hơn Đồng Lạc, cao tới 1m8.'], 'k1-4'),
      L(LM, '看起来也比同乐瘦一点儿。', 'Kàn qǐlai yě bǐ Tónglè shòu yìdiǎnr.', 'Trông cũng gầy hơn Đồng Lạc một chút.', 'k1-5'),
      L(YX, ['下个星期家月和李文要来北京，', '我去机场接他们。'], ['Xià ge xīngqī Jiāyuè hé Lǐ Wén yào lái Běijīng,', 'wǒ qù jīchǎng jiē tāmen.'], ['Tuần sau Gia Nguyệt và Lý Văn đến Bắc Kinh,', 'em ra sân bay đón họ.'], 'k1-6'),
      L(LM, ['他们哪天到北京？我跟你', '一起去机场接他们吧。'], ['Tāmen nǎ tiān dào Běijīng? Wǒ gēn nǐ', 'yìqǐ qù jīchǎng jiē tāmen ba.'], ['Hôm nào họ đến Bắc Kinh? Anh cùng em', 'ra sân bay đón họ nhé.'], 'k1-7')]
K2 = [L(BJ, ['我的行李怎么还没出来？', '是不是丢了？'], ['Wǒ de xíngli zěnme hái méi chūlai?', 'Shì bu shì diū le?'], ['Sao hành lý của em vẫn chưa ra?', 'Có phải mất rồi không?'], 'k2-1'),
      L(LW, '你的行李箱是什么样的？', 'Nǐ de xínglixiāng shì shénme yàng de?', 'Vali của em trông như thế nào?', 'k2-2'),
      L(BJ, ['是一个黑色的箱子，上面写着', '我的名字和电话号码。'], ['Shì yí gè hēisè de xiāngzi, shàngmian xiězhe', 'wǒ de míngzi hé diànhuà hàomǎ.'], ['Là một chiếc vali màu đen, trên đó có ghi', 'tên và số điện thoại của em.'], 'k2-3'),
      L(LW, ['我好像在哪儿看到过这个箱子，', '是不是有人拿错了？'], ['Wǒ hǎoxiàng zài nǎr kàndàoguo zhège xiāngzi,', 'shì bu shì yǒu rén nácuò le?'], ['Hình như anh đã thấy cái vali này ở đâu đó,', 'có phải ai cầm nhầm rồi không?'], 'k2-4'),
      L(BJ, ['我们快找谁问一下吧，', '箱子里有不少重要的东西。'], ['Wǒmen kuài zhǎo shéi wèn yíxià ba,', 'xiāngzi li yǒu bù shǎo zhòngyào de dōngxi.'], ['Mình mau tìm ai đó hỏi đi,', 'trong vali có khá nhiều đồ quan trọng.'], 'k2-5'),
      L(LW, ['别着急，我们拿着护照', '和机票，去服务台问问吧。'], ['Bié zháojí, wǒmen názhe hùzhào', 'hé jīpiào, qù fúwùtái wènwen ba.'], ['Đừng lo, mình cầm hộ chiếu', 'và vé máy bay ra quầy dịch vụ hỏi nhé.'], 'k2-6')]
K3 = [L(LM, ['飞机早就到了，你看见', '白家月他们了吗？'], ['Fēijī zǎo jiù dào le, nǐ kànjiàn', 'Bái Jiāyuè tāmen le ma?'], ['Máy bay đến lâu rồi, em có thấy', 'nhóm Bạch Gia Nguyệt không?'], 'k3-1'),
      L(YX, '没有，他们应该快出来了。', 'Méiyǒu, tāmen yīnggāi kuài chūlai le.', 'Chưa, chắc họ sắp ra rồi.', 'k3-2'),
      L(LM, ['我们站到中间去吧，', '这样他们好找一些。'], ['Wǒmen zhàndào zhōngjiān qù ba,', 'zhèyàng tāmen hǎo zhǎo yìxiē.'], ['Mình ra đứng ở giữa đi,', 'như vậy họ dễ tìm hơn.'], 'k3-3'),
      L(YX, '你看那个高个子的人是李文吗？', 'Nǐ kàn nàge gāo gèzi de rén shì Lǐ Wén ma?', 'Anh xem người cao cao kia có phải Lý Văn không?', 'k3-4'),
      L(LM, ['你说的是哪个？那个穿着', '黑衣服的短头发的年轻人？'], ['Nǐ shuō de shì nǎge? Nàge chuānzhe', 'hēi yīfu de duǎn tóufa de niánqīngrén?'], ['Em nói người nào? Cậu thanh niên', 'tóc ngắn mặc áo đen kia à?'], 'k3-5'),
      L(YX, ['对，那个人就是李文！', '你看，家月在他后面呢。'], ['Duì, nàge rén jiù shì Lǐ Wén!', 'Nǐ kàn, Jiāyuè zài tā hòumian ne.'], ['Đúng, người đó chính là Lý Văn!', 'Anh xem, Gia Nguyệt ở phía sau cậu ấy kìa.'], 'k3-6')]
P4 = [('昨天我到北京了。', 'Hôm qua tôi đã đến Bắc Kinh.', M + 'k4-1.mp3'),
      ('虽然路上花了十几个小时，但是跟家月坐在一起，我觉得时间过得很快。', 'Tuy đi đường mất mười mấy tiếng, nhưng được ngồi cùng Gia Nguyệt nên tôi thấy thời gian trôi rất nhanh.', M + 'k4-2.mp3'),
      ('到机场的时候，家月发现行李箱不见了，我带她去服务台，帮助她找到了行李箱。', 'Lúc đến sân bay, Gia Nguyệt phát hiện vali biến mất, tôi đưa cô ấy ra quầy dịch vụ, giúp cô ấy tìm lại được vali.', M + 'k4-3.mp3'),
      ('走出机场的时候，已经八点多了，我们一出来就看见了王老师的姐姐，她看起来比照片上年轻。', 'Lúc ra khỏi sân bay đã hơn 8 giờ, vừa ra là chúng tôi thấy ngay chị gái cô Vương, chị ấy trông trẻ hơn trong ảnh.', M + 'k4-4.mp3'),
      ('晚上，一雪姐带我们去吃了一家很好吃的中国菜。', 'Buổi tối, chị Nhất Tuyết đưa chúng tôi đi ăn một quán đồ ăn Trung Quốc rất ngon.', M + 'k4-5.mp3')]
BK1 = ('在家里', 'Lưu Minh và Vương Nhất Tuyết trò chuyện trên ghế sofa.', M + 'nhom-k1.webp', M + 'k1-all.mp3')
BK2 = ('在机场', 'Lý Văn và Bạch Gia Nguyệt ở khu lấy hành lý.', M + 'nhom-k2.webp', M + 'k2-all.mp3')
BK3 = ('在机场大厅', 'Lưu Minh và Vương Nhất Tuyết đón người ở sảnh sân bay.', M + 'nhom-k3.webp', M + 'k3-all.mp3')
BK4 = ('在宾馆房间', 'Lý Văn viết nhật ký trong phòng khách sạn.', M + 'nhom-k4.webp', M + 'k4-all.mp3')

# ================= DỰNG =================
for h in V: V_MEAN[h] = V[h][2]
nghia = lambda ws, thu: [V[ws[i]][2] for i in thu]
out = []
TEN = ('我们去机场接你们', 'Wǒmen qù jīchǎng jiē nǐmen', 'Chúng tôi ra sân bay đón các bạn')
out += [cover_hsk3('第一课', TEN[0], 'Bài 1 · ' + TEN[2]), banner(B1, 1, TEN[0], TEN[1], TEN[2], M + 'nhom-bia.webp')]
fit_titles(out[0], out[1])
out.append(objectives(TEN[0], TEN[2], TEN[1], [('他们看上去有点儿像。', 'Tả vẻ ngoài: 看上去 / 看起来'), ('我好像在哪儿看到过。', 'Đại từ nghi vấn không dùng để hỏi (1)'),
                                              ('那个短头发的年轻人', 'Nhiều định ngữ trước danh từ'), ('我的行李丢了！', 'Xử lý khi bị mất đồ ở sân bay')]))
# ôn tập HSK 2
V_MEAN.update({'机票': 'vé máy bay', '记得': 'nhớ', '旁边': 'bên cạnh', '眼睛': 'mắt', '准备': 'chuẩn bị'})
out.append(noi_tu('Ôn tập · 复习 HSK 2 · Nối từ', [('jīpiào', '机票'), ('jìde', '记得'), ('pángbiān', '旁边'), ('yǎnjing', '眼睛'), ('zhǔnbèi', '准备')], ['mắt', 'chuẩn bị', 'vé máy bay', 'bên cạnh', 'nhớ'], tab='sc'))
out.append(review_qa('你坐过飞机吗？', '我坐过…… / 没坐过……', ('hong', 'yaoyao')))
out.append(review_qa('你比你的好朋友高吗？', '我比他（她）……', ('mac', 'yaoyao')))
# 热身
out.append(guess([('照片', 'zhàopiàn'), ('行李箱', 'xínglixiāng'), ('头发', 'tóufa'), ('身高', 'shēngāo'), ('护照', 'hùzhào'), ('接人', 'jiē rén')],
                 [(2, M + 'ws-toufa.webp'), (0, M + 'ws-zhaopian.webp'), (5, M + 'ws-jieren.webp'), (3, M + 'ws-shengao.webp'), (1, M + 'ws-xinglixiang.webp'), (4, M + 'ws-huzhao.webp')]))
out.append(culture('Khởi động · 热身 2', ['1. 在机场，你的护照 / 机票 / 行李丢了，', '　 你会怎么做？', '2. 公司让你去机场接人，你没见过这个人，', '　 你会怎么做？'],
                   '1. Ở sân bay, em bị mất hộ chiếu / vé máy bay / hành lý, em sẽ làm thế nào?|2. Công ty cử em ra sân bay đón người, em chưa từng gặp người đó, em sẽ làm thế nào?'))

for e in out[-1]['els']:
    if e['n'] == 'Nghĩa': e.update(y=73.0, h=15.0); [r.update(sz=19.0) for q in e['tx']['p'] for r in q['runs']]

def tu(ws, mr):
    for h in ws:
        out.append(vocab_slide(h, '生词 · Từ mới'))
        if h in mr:
            t, img, rows, note = mr[h]; out.append(mr_slide('Mở rộng · ' + t, img, rows, note=note))
            for *_, z in rows:
                if kiem(z, 1, ALLW[:ALLW.index(h) + 1]): print('!! mở rộng vượt từ:', z, kiem(z, 1, ALLW[:ALLW.index(h) + 1]))
# ---- bài khóa 1
out += bk('Bài khóa 1', BK1, K1, (2, 5))
out.append(word_cards_n('Từ mới (1)', TM1, M + 'tm1.mp3'))
tu(TM1, {'长': ('长 zhǎng ⟷ cháng', 'h-zhang.webp', [('长大', 'zhǎngdà', 'lớn lên', '弟弟长大了。'), ('长得……', 'zhǎng de……', 'trông…', '他长得很高。'), ('很长', 'hěn cháng', 'rất dài', '这条裤子很长。')], 'S + 长得 + (很) + Adj'),
         '米': ('Nói chiều cao', 'ws-shengao.webp', [('一米七', 'yì mǐ qī', '1m7', '她身高一米七。'), ('一米七五', 'yì mǐ qī wǔ', '1m75', '我爸爸身高一米七五。'), ('有一米八', 'yǒu yì mǐ bā', 'cao tới 1m8', '他身高有一米八。')], 'S + 身高 + (有) + 一米……'),
         '接': ('接 + …', 'h-jie.webp', [('接人', 'jiē rén', 'đón người', '他去机场接人了。'), ('接孩子', 'jiē háizi', 'đón con', '妈妈下班后去接孩子。'), ('接电话', 'jiē diànhuà', 'nghe điện thoại', '你怎么不接电话？')], '去 + nơi chốn + 接 + người')})
out.append(np_('看上去 / 看起来', [('他们看上去有点儿像。', ['看上去'], 'Họ trông hơi giống nhau.'), ('这些菜看起来都很好吃。', ['看起来'], 'Mấy món này trông đều rất ngon.'), ('那个新来的老师看上去很年轻。', ['看上去'], 'Thầy giáo mới đến trông rất trẻ.')]))
out.append(boxes('Ngữ pháp · 看上去 / 看起来', 'Nói cảm nhận về vẻ ngoài hoặc trạng thái của người, vật.',
                 [{'h': '人', 'f': 'S + 看上去 / 看起来 + (很) + Adj', 'm': 'Tả người', 'ex': ['她看上去很高兴。', '你看起来很累。'], 'hl': ['看上去', '看起来']},
                  {'h': '东西', 'f': 'S + 看上去 / 看起来 + (很) + Adj', 'm': 'Tả vật', 'ex': ['这个菜看起来很好吃。', '这件衣服看上去很贵。'], 'hl': ['看上去', '看起来']},
                  {'h': '看起来，……', 'f': '看起来 / 看上去 + câu', 'm': 'Đứng đầu câu', 'ex': ['看起来他很忙。', '看上去要下雨了。'], 'hl': ['看上去', '看起来']}],
                 '看上去 = 看起来, đều có nghĩa “trông có vẻ”.'))
o1 = ['以为', '像', '身高', '瘦', '接']
out.append(noi_tu('Bài khóa 1 · Nối từ', [(V[h][0], h) for h in o1], nghia(o1, (4, 2, 0, 3, 1))))
out += flash_slides(TM1, 'Bài khóa 1', 11)
out.append(nghe_chon('Bài khóa 1', [('刘明和王一雪在做什么？', ['看电视', '看手机', '去机场'], 1), ('刘明跟王一雪一起去机场做什么？', ['坐飞机', '找朋友', '接白家月'], 2)], BK1[3]))
out.append(qa_slide('Bài khóa 1', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.', [('刘明为什么以为李文是杨同乐？', '因为他们长得有点儿像。'), ('李文长什么样？', '他很高，身高有一米八，也有点儿瘦。'), ('白家月什么时候来中国？', '她下个星期来中国。')], audio=BK1[3]))
out += bk('Đọc phân vai · Bài khóa 1', BK1, K1, (2, 5))

# ---- bài khóa 2
out += bk('Bài khóa 2', BK2, K2, (2, 4))
out.append(word_cards_n('Từ mới (2)', TM2, M + 'tm2.mp3'))
tu(TM2, {'箱子': ('箱子', 'h-vali.webp', [('行李箱', 'xínglixiāng', 'vali', '你的行李箱是什么样的？'), ('一个箱子', 'yí gè xiāngzi', 'một cái vali / thùng', '门口有一个箱子。'), ('打开箱子', 'dǎkāi xiāngzi', 'mở vali', '请打开你的箱子。')], '行李 + 箱子 → 行李箱'),
         '好像': ('像 ⟷ 好像', 'h-haoxiang.webp', [('A 像 B', 'A xiàng B', 'A giống B', '他很像他哥哥。'), ('好像 + V', 'hǎoxiàng', 'hình như…', '她好像去上班了。'), ('好像 + Adj', 'hǎoxiàng', 'hình như…', '你好像不太高兴。')], '像: giống　·　好像: hình như'),
         '着急': ('着急', 'h-zhaoji.webp', [('别着急', 'bié zháojí', 'đừng lo', '别着急，车一会儿就来。'), ('很着急', 'hěn zháojí', 'rất sốt ruột', '找不到手机，他很着急。'), ('着急地问', 'zháojí de wèn', 'sốt ruột hỏi', '她着急地问我：“几点了？”')], '别 + 着急')})
out.append(np_('疑问代词 (1)', [('我好像在哪儿看到过这个箱子。', ['哪儿'], 'Hình như tôi đã thấy cái vali này ở đâu đó.'), ('你吃点儿什么再走吧。', ['什么'], 'Bạn ăn chút gì rồi hãy đi.'), ('我们哪天一起去踢足球吧。', ['哪天'], 'Hôm nào chúng mình cùng đi đá bóng đi.')]))
out.append(boxes('Ngữ pháp · 哪儿、什么、谁、哪 (1)', 'Dùng trong câu trần thuật, chỉ nơi chốn / sự vật / người chưa biết hoặc không cần nói rõ.',
                 [{'h': '哪儿', 'f': '哪儿 = nơi nào đó', 'm': 'đâu đó', 'ex': ['我在哪儿见过他。', '我想去哪儿玩玩。'], 'hl': ['哪儿']},
                  {'h': '什么', 'f': '什么 = thứ gì đó', 'm': 'cái gì đó', 'ex': ['我想喝点儿什么。', '他好像在找什么。'], 'hl': ['什么']},
                  {'h': '谁 / 哪天', 'f': '谁 = ai đó · 哪天 = hôm nào', 'm': 'ai đó / hôm nào đó', 'ex': ['我们找谁问一下吧。', '哪天我们一起吃饭。'], 'hl': ['谁', '哪天']}],
                 '你想吃什么？ (hỏi)　⟷　你吃点儿什么吧。 (không hỏi)'))
o2 = ['行李', '丢', '号码', '重要', '着急']
out.append(noi_tu('Bài khóa 2 · Nối từ', [(V[h][0], h) for h in o2], nghia(o2, (3, 0, 4, 1, 2))))
out += flash_slides(TM2, 'Bài khóa 2', 12)
out.append(nghe_chon('Bài khóa 2', [('李文和白家月在机场做什么？', ['等箱子', '等同学', '等王一雪'], 0), ('白家月为什么很着急？', ['护照丢了', '行李箱丢了', '拿错行李箱了'], 1)], BK2[3]))
out.append(qa_slide('Bài khóa 2', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.', [('白家月的箱子是什么样的？', '是黑色的，上面写着她的名字和电话号码。'), ('李文看到过白家月的箱子吗？', '他好像在哪儿看到过。'), ('他们现在要做什么？', '他们要去服务台问问。')], audio=BK2[3]))
out += bk('Đọc phân vai · Bài khóa 2', BK2, K2, (2, 4))

# ---- bài khóa 3
out += bk('Bài khóa 3', BK3, K3, (3,))
out.append(word_cards_n('Từ mới (3)', TM3, M + 'tm3.mp3'))
tu(TM3, {'应该': ('应该', 'h-yinggai.webp', [('应该 + V', 'yīnggāi', 'nên (khuyên)', '你应该早一点儿睡觉。'), ('不应该 + V', 'bù yīnggāi', 'không nên', '上课的时候不应该看手机。'), ('应该……了', 'yīnggāi…… le', 'chắc là (đoán)', '飞机应该已经到了。')], '应该: nên (khuyên)　·　chắc là (đoán)'),
         '站': ('站 + …', 'h-zhan.webp', [('站在……', 'zhàn zài……', 'đứng ở…', '老师站在教室前面。'), ('站着', 'zhànzhe', 'đang đứng', '门口站着很多人。'), ('站到……去', 'zhàndào…… qù', 'ra đứng ở…', '你站到他旁边去吧。')], '站 + 在 / 到 + nơi chốn'),
         '头发': ('头发', 'h-toufa.webp', [('短头发', 'duǎn tóufa', 'tóc ngắn', '那个短头发的人是我姐姐。'), ('长头发', 'cháng tóufa', 'tóc dài', '长头发的那个人是我妹妹。'), ('黑头发', 'hēi tóufa', 'tóc đen', '我们家的人都是黑头发。')], '短 / 长 / 黑 + 头发'),
         '年轻': ('年轻', 'h-nianqing.webp', [('年轻人', 'niánqīngrén', 'người trẻ', '很多年轻人喜欢喝奶茶。'), ('年轻的时候', 'niánqīng de shíhou', 'hồi còn trẻ', '爷爷年轻的时候很喜欢运动。'), ('比……年轻', 'bǐ…… niánqīng', 'trẻ hơn…', '她看上去比我年轻。')], '年轻 + 人 → 年轻人')})
out.append(np_('多项定语', [('李文是那个穿着黑衣服的短头发的年轻人吗？', ['穿着黑衣服的', '短头发的'], 'Lý Văn có phải cậu thanh niên tóc ngắn mặc áo đen kia không?'),
                          ('昨天和家月一起看电影的两个人是我的朋友。', ['昨天', '和家月一起看电影的', '两个'], 'Hai người hôm qua xem phim cùng Gia Nguyệt là bạn tôi.'),
                          ('我那件新买的白色的衣服在哪儿？', ['我', '那件', '新买的', '白色的'], 'Cái áo trắng mới mua của tôi ở đâu?')]))
s = base('Ngữ pháp · 多项定语 (nhiều định ngữ)', 'yf')
s['els'].append(T(4.5, 16.2, 91.0, 8.0, [[run('Nhiều định ngữ cùng đứng trước một danh từ thì xếp theo thứ tự:', 25.0, BROWN2, 'Calibri')]], n='Giải thích'))
COT = [('时间 / 处所', 'thời gian / nơi chốn'), ('动作 / 状态', 'động tác / trạng thái'), ('特点', 'đặc điểm'), ('名词', 'danh từ')]
HANG = [('', '那个|穿着黑衣服的', '短头发的', '年轻人'), ('昨天', '和家月一起看电影的|两个', '', '人'), ('我', '那件|新买的', '白色的', '衣服')]
ws = [16.0, 41.0, 18.0, 16.0]
for j, (a, b) in enumerate(COT):
    x = 4.5 + sum(ws[:j]); s['els'] += [BOX(x, 26.0, ws[j] - 1.0, 12.5, LGOLD, None, 0.15, n='Đầu cột'), T(x, 26.0, ws[j] - 1.0, 12.5, [[run(a, 27.0, RED, 'KaiTi', b=1)], [run(b, 18.0, BROWN2, 'Calibri')]], al='ctr')]
for i, r in enumerate(HANG):
    y = 41.0 + i * 13.0; ids = []
    for j, t in enumerate(r):
        x = 4.5 + sum(ws[:j]); s['els'].append(BOX(x, y, ws[j] - 1.0, 11.0, CREAM if i % 2 == 0 else '#ffffff', '#e6d3a6', 0.12, n='Ô'))
        if t:
            t = t.replace('|', ' '); e = T(x, y, ws[j] - 1.0, 11.0, [[run(t, fit_sz(t, 31.0, ws[j] - 2.5, 20), GOLD if j < 3 else INK, 'KaiTi')]], al='ctr', hid=True, wrap=False); s['els'].append(e); ids.append(e['id'])
    s['steps'].append(show(*ids))
b = BOX(4.5, 82.0, 90.0, 9.0, LGOLD, None, 0.3, hid=True, n='Ghi nhớ')
t = T(5.5, 82.0, 88.0, 9.0, [mixruns('Số lượng từ (那个, 两个, 那件…) linh hoạt: đứng trước hoặc sau định ngữ chỉ động tác / trạng thái.', 21.0, BROWN2)], al='ctr', hid=True)
s['els'] += [b, t]; s['steps'].append(show(b['id'], t['id'])); out.append(s)
o3 = ['应该', '站', '中间', '短', '年轻']
out.append(noi_tu('Bài khóa 3 · Nối từ', [(V[h][0], h) for h in o3], nghia(o3, (2, 4, 0, 1, 3))))
out += flash_slides(TM3, 'Bài khóa 3', 13)
out.append(nghe_chon('Bài khóa 3', [('刘明和王一雪在机场做什么？', ['接人', '坐飞机', '找行李箱'], 0), ('刘明为什么要站到中间？', ['旁边人太多了', '他看见白家月了', '白家月好找他们'], 2)], BK3[3]))
out.append(qa_slide('Bài khóa 3', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.', [('王一雪为什么说白家月他们应该快出来了？', '因为飞机早就到了。'), ('刘明看见的年轻人长什么样？', '他个子很高，头发很短，穿着黑衣服。'), ('王一雪怎么知道那个年轻人就是李文？', '因为她看见家月在他后面。')], audio=BK3[3]))
out += bk('Đọc phân vai · Bài khóa 3', BK3, K3, (3,))

# ---- bài khóa 4
out.append(passage('Bài khóa 4 · Đoạn văn', *BK4[:2], BK4[2], BK4[3], P4))
out.append(word_cards_n('Từ mới (4)', TM4, M + 'tm4.mp3'))
tu(TM4, {'不见': ('不见了', 'h-bujian.webp', [('N + 不见了', 'bújiàn le', '… biến mất rồi', '我的手机不见了。'), ('发现……不见了', 'fāxiàn…… bújiàn le', 'phát hiện … mất', '他发现行李箱不见了。'), ('丢了', 'diū le', 'mất rồi', '我的机票丢了。')], '发现 + N + 不见了'),
         '带': ('带', 'h-dai.webp', [('带护照', 'dài hùzhào', 'mang hộ chiếu', '去机场别忘了带护照。'), ('带孩子', 'dài háizi', 'đưa con theo', '她带孩子去商场了。'), ('带……来', 'dài…… lái', 'đưa … đến', '你可以带朋友来我家玩。')], '带 + người + 去 / 来 + nơi chốn + V'),
         '帮助': ('帮 · 帮忙 · 帮助', 'h-bangzhu.webp', [('帮 + người + V', 'bāng', 'giúp ai làm gì', '我帮你拿行李吧。'), ('请……帮忙', 'qǐng…… bāngmáng', 'nhờ … giúp', '我想请你帮忙。'), ('……的帮助', '…… de bāngzhù', 'sự giúp đỡ của…', '谢谢老师的帮助。')], '✓ 帮助他　✗ 帮忙他')})
o4 = ['发现', '不见', '带', '帮助', '照片']
out.append(noi_tu('Bài khóa 4 · Nối từ', [(V[h][0], h) for h in o4], nghia(o4, (4, 2, 1, 3, 0))))
out += flash_slides(TM4 + ['丢', '接', '以为', '好像'], 'Ôn từ · Cả bài', 14)
out.append(nghe_chon('Bài khóa 4', [('李文回北京的路上花了多长时间？', ['几个小时', '十几个小时', '几十个小时'], 1), ('李文觉得王老师的姐姐看起来怎么样？', ['很累', '很年轻', '很像王老师'], 1)], BK4[3], ins='Nghe bài khóa hai lần, chọn đáp án đúng.'))
out.append(qa_slide('Bài khóa 4', '听后回答', 'Nghe bài khóa và trả lời câu hỏi.', [('李文为什么觉得时间过得很快？', '因为他跟家月坐在一起。'), ('到机场的时候，白家月发现了什么问题？', '她发现行李箱不见了。'), ('王一雪带他们去做什么了？', '她带他们去吃中国菜了。')], audio=BK4[3]))
out.append(passage('Đọc to · Bài khóa 4', *BK4[:2], BK4[2], BK4[3], P4))

# ---- luyện tập (y nguyên sách tr.008–009)
out.append(fill_multi('Bài tập tổng hợp · 综合练习 (1)', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', ['带', '接', '丢', '重要', '应该'],
                      [['服务台', '应该', '在前面，我们过去问问吧。'], ['他已经到了，我们快出去', '接', '他吧。'], ['我的护照不见了，是不是在机场', '丢', '了？'], ['行李票很', '重要', '，你们出机场的时候有人看。'], ['我', '带', '了两个行李箱和一个大包，所以走得非常慢。']]))
OP = ['发现', '以为', '好像', '年轻', '帮助']
out.append(fill_multi('Bài tập tổng hợp · 综合练习 (2)', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', OP,
                      [['A：这个头发很短的男孩儿是我弟弟。', '|', 'B：我', '以为', '这个是你，你们长得太像了。'], ['A：我', '发现', '坐飞机来北京的人非常多。', '|', 'B：对，很多人这个时候来北京旅游。']]))
out.append(fill_multi('Bài tập tổng hợp · 综合练习 (3)', '选词填空', 'Chọn từ thích hợp điền vào chỗ trống.', OP,
                      [['A：这是我和哥哥的照片，你看我们像吗？', '|', 'B：你们很像，你哥哥看起来也很', '年轻', '。'], ['A：你的行李箱找到了，你看看是不是这个？', '|', 'B：对，太好了！谢谢您的', '帮助', '。'],
                       ['A：那个穿着黑衣服的高个子的人是王老师吗？', '|', 'B：', '好像', '是吧，我也不知道。']]))
for i, s in enumerate(out[-2:]):  # đánh số tiếp như sách (6)–(10)
    k = 6 if i == 0 else 8
    for e in s['els']:
        if e['n'] == 'Số': set_text(e, f'{k}.'); k += 1
IN = 'Nhìn tranh, hoàn thành hội thoại (bấm xem gợi ý).'
out.append(tranh_thoai('Bài tập tổng hợp · 综合练习', '看图说话 1', IN, 'mt-1.webp', [('A', ['照片上的这个人是你男朋友吗？']), ('B', ['不是，他是我同学。']), ('A', ['我', '以为', '他是你男朋友。', '|', '我好像', '在哪儿见过他', '。']), ('B', ['你应该没见过。他今天来', '|', '北京，下午我去机场', '接他', '。'])]))
out.append(tranh_thoai('Bài tập tổng hợp · 综合练习', '看图说话 2', IN, 'mt-2.webp', [('A', ['我的行李箱', '不见了', '，', '|', '里面有很多重要的东西。']), ('B', ['你', '去服务台', '问一问。']), ('A', ['请问，我的行李丢了，', '|', '可以帮我找找吗？']), ('C', ['好的，给我看一下您的', '护照', '。'])]))
out.append(tranh_thoai('Bài tập tổng hợp · 综合练习', '看图说话 3', IN, 'mt-3.webp', [('A', ['', '站在前面', '的那个人是小文吗？']), ('B', ['前面站着好几个人，', '|', '你说的是哪个？']), ('A', ['那个', '穿着白衣服的长头发的人', '。']), ('B', ['不是，小文比她高，', '|', '头发也', '比她短一些', '。'])]))
out.append(pair_slide('Luyện tập bài khóa', 'Luyện nói theo cặp', 'Phân vai đọc to hội thoại: A 刘明 · B 王一雪', 'Hai người một nhóm, tả một bạn trong lớp cho bạn mình đoán:', '他看上去很年轻，头发很短，身高有一米七。', 'Cậu ấy trông rất trẻ, tóc ngắn, cao 1m7.'))
out.append(speak_slide('Luyện nói · 课堂活动 1', '双人活动', '场景一：在机场接人。A đến đón B, chưa biết mặt B.', [('喂，我到机场了。你现在在哪儿？', 'A lô, tôi đến sân bay rồi. Bạn đang ở đâu?'), ('我已经拿到行李箱了，一会儿就出来。', 'Tôi lấy được vali rồi, lát nữa ra ngay.'), ('你长什么样？穿着什么衣服？', 'Bạn trông thế nào? Mặc đồ gì?'),
                       ('我个子很高，穿着白色的衣服，带着一个红色的箱子。', 'Tôi cao, mặc đồ trắng, mang vali đỏ.'), ('我好像看见你了，你站在那儿等我吧。', 'Hình như tôi thấy bạn rồi, đứng đó đợi tôi nhé.')], rh=11.5))
out.append(speak_slide('Luyện nói · 课堂活动 2', '双人活动', '场景二：护照丢了。A mất hộ chiếu, B giúp tìm.', [('你怎么了？看起来很着急。', 'Bạn sao thế? Trông lo lắng quá.'), ('我发现我的护照不见了！', 'Mình phát hiện mất hộ chiếu rồi!'), ('别着急，你好好儿想想，是不是在箱子里？', 'Đừng lo, nghĩ kỹ xem, có trong vali không?'),
                       ('箱子里没有，应该是丢在哪儿了。', 'Trong vali không có, chắc rơi ở đâu rồi.'), ('我帮你问问，我们去服务台吧。', 'Mình hỏi giúp bạn, ta ra quầy dịch vụ đi.')], rh=11.5))
DOAN = [
 ('大家好！今天我想说说上个星期天的事。我有一个中国朋友，叫小文，我们是在网上认识的。上个星期天，他坐飞机来我这儿旅游，我去机场接他。',
  'Chào cả lớp! Hôm nay mình muốn kể chuyện Chủ nhật tuần trước. Mình có một người bạn Trung Quốc tên Tiểu Văn, bọn mình quen nhau trên mạng. Chủ nhật tuần trước, cậu ấy đi máy bay đến chỗ mình du lịch, mình ra sân bay đón.'),
 ('我没见过小文，就看过他的照片，所以有点儿着急。照片上的小文看起来很年轻，个子很高，头发很短，长得有点儿像我哥哥。他告诉我，他身高一米八，那天穿一件白色的衣服，带一个黑色的行李箱。',
  'Mình chưa gặp Tiểu Văn bao giờ, mới xem ảnh thôi nên hơi lo. Tiểu Văn trong ảnh trông rất trẻ, dáng cao, tóc ngắn, hơi giống anh trai mình. Cậu ấy bảo cậu ấy cao 1m8, hôm đó mặc áo trắng, mang một chiếc vali đen.'),
 ('飞机下午三点就到了。我站在门口中间等他，这样他好找一些。等了二十分钟，我看见一个穿着白衣服的高个子的年轻人走出来了。我以为他是小文，就走过去问他：“你是小文吗？”他笑着说：“不是，你找错人了。”我真不好意思！',
  'Ba giờ chiều máy bay đã đến. Mình đứng giữa cửa ra đợi cho cậu ấy dễ tìm. Đợi 20 phút, mình thấy một thanh niên cao cao mặc áo trắng đi ra. Mình tưởng là Tiểu Văn nên đi tới hỏi: “Bạn là Tiểu Văn à?” Anh ấy cười nói: “Không phải, bạn nhầm người rồi.” Mình ngại quá!'),
 ('过了一会儿，小文给我打电话了。他说他的行李箱不见了，里面有护照，还有不少重要的东西。我让他别着急，带他一起去服务台。服务台的人看了他的机票，问了他的姓名和电话号码。他们发现，有人拿错了小文的箱子。一个小时后，我们找到了行李箱。小文高兴地说：“谢谢你的帮助！”',
  'Một lát sau, Tiểu Văn gọi điện cho mình. Cậu ấy nói vali biến mất rồi, bên trong có hộ chiếu và khá nhiều đồ quan trọng. Mình bảo cậu ấy đừng lo, rồi đưa cậu ấy ra quầy dịch vụ. Nhân viên xem vé máy bay, hỏi họ tên và số điện thoại. Họ phát hiện có người cầm nhầm vali của Tiểu Văn. Một tiếng sau, bọn mình tìm được vali. Tiểu Văn vui mừng nói: “Cảm ơn cậu đã giúp đỡ!”'),
 ('晚上，我带小文去一家饭馆吃了面条儿。虽然那天很累，但是我们都很快乐。你们去机场接过朋友吗？谢谢大家！',
  'Buổi tối, mình đưa Tiểu Văn đi ăn mì ở một quán ăn. Tuy hôm đó rất mệt nhưng bọn mình đều vui. Các bạn đã bao giờ ra sân bay đón bạn chưa? Cảm ơn mọi người!')]
for zh, _ in DOAN:
    if kiem(zh, 1, None): print('!! bài nói mẫu vượt từ:', kiem(zh, 1, None))
out += bai_noi('去机场接朋友 · Ra sân bay đón bạn', 'Kể về một lần em đi đón bạn, trong khoảng 2 phút.', DOAN)
# bài tập ngữ pháp (完成句子 / 完成对话 của 小语讲堂, y nguyên sách)
out.append(fill_multi('Ngữ pháp · 语法 · 看上去 / 看起来', '完成句子', 'Hoàn thành câu (bấm để xem gợi ý).', [], [['你', '看上去', '长得更像你妈妈。'], ['你', '看起来很累', '，好好休息一下吧。'], ['你怎么了？今天', '看起来不太高兴', '。']], grammar=True))
out.append(fill_multi('Ngữ pháp · 语法 · 疑问代词 (1)', '完成对话', 'Hoàn thành hội thoại, dùng từ trong ngoặc (bấm để xem gợi ý).', [],
                      [['A：我们是不是走错了？', '|', 'B：我也不知道，我去', '找谁问一下', '。（谁）'], ['A：你有时间了来我家，我', '做点儿什么', '给你吃。（什么）', '|', 'B：好的，谢谢你。'], ['A：这几天太累了，我想', '去哪儿玩玩', '。（哪儿）', '|', 'B：那你去西安吧。']], grammar=True))
out.append(fill_multi('Ngữ pháp · 语法 · 多项定语', '完成句子', 'Hoàn thành câu (bấm để xem gợi ý).', [],
                      [['那本', '我昨天新买', '的书是我最喜欢的。'], ['A：哪个人是你男朋友？', '|', 'B：', '那个穿着白衣服的高个子的人', '。'], ['A：你们上课的楼在哪儿？', '|', 'B：在', '前面那个很高的白色', '的楼后面。']], grammar=True))
out.append(order_slide('Ngữ pháp · 语法 · 连词成句', [(['看起来', '很', '王老师的姐姐', '年轻'], '王老师的姐姐看起来很年轻。'), (['在哪儿', '我', '见过你', '好像'], '我好像在哪儿见过你。'),
                                                   (['短头发的', '那个', '年轻人', '是李文'], '那个短头发的年轻人是李文。'), (['找谁', '吧', '我们', '问一下'], '我们找谁问一下吧。')]))
# từ vựng mở rộng theo chủ đề NGOẠI HÌNH (cô chọn 23/12/2026); không còn slide bộ thủ, tập viết theo SBT
out.append(ext_cards('Từ vựng mở rộng · 外貌 (1)', [('个子高', 'gèzi gāo', 'dáng cao', 'mr-gezigao.webp'), ('个子矮', 'gèzi ǎi', 'dáng thấp', 'mr-geziai.webp'), ('胖', 'pàng', 'béo', 'mr-pang.webp'), ('帅', 'shuài', 'đẹp trai', 'mr-shuai.webp')]))
out.append(ext_cards('Từ vựng mở rộng · 外貌 (2)', [('长发', 'chángfà', 'tóc dài', 'mr-changfa.webp'), ('短发', 'duǎnfà', 'tóc ngắn', 'mr-duanfa.webp'), ('卷发', 'juǎnfà', 'tóc xoăn', 'mr-juanfa.webp'), ('戴眼镜', 'dài yǎnjìng', 'đeo kính', 'mr-yanjing.webp')]))
out.append(speak_slide('Từ vựng mở rộng · 说一说', 'Câu mẫu', 'Dùng từ vừa học, tả một bạn trong lớp cho cả nhóm đoán.',
                       [('他长什么样？', 'Bạn ấy trông thế nào?'), ('他个子很高，短发，戴着眼镜，很帅。', 'Bạn ấy cao, tóc ngắn, đeo kính, rất đẹp trai.'), ('你喜欢长发还是短发？', 'Bạn thích tóc dài hay tóc ngắn?'), ('我觉得卷发更好看。', 'Mình thấy tóc xoăn đẹp hơn.')], rh=13.0, y0=27.0))
# 猜一猜: nhiều người, học viên miêu tả – cả lớp đoán số (cô yêu cầu 23/12/2026)
s = base('Luyện nói · 猜一猜', 'kw', tabs=False)
instr(s, '猜一猜', 'Miêu tả một người (không nói số), cả lớp đoán đó là ai.')
for k in range(8):
    x = 3.6 + k * 11.7
    s['els'] += [BOX(x, 26.5, 11.0, 43.0, CREAM, '#e6d3a6', 0.08, n='Khung người'), IMG(M + f'ng-{k + 1}.webp', x + 0.6, 27.5, 9.8, 33.5, valign='b', n=f'Người {k + 1}'),
                 T(x, 61.8, 11.0, 7.0, str(k + 1), 30.0, RED, 'Calibri', 'ctr', b=True, n='Số')]
s['els'] += [BOX(3.6, 72.0, 87.0, 19.0, '#ffffff', GOLD, 0.12, n='Khung mẫu'),
             T(5.2, 72.8, 84.0, 8.7, [[run('A：', 27.0, GOLD, 'KaiTi'), run('这个人个子……，头发……，穿着……，看起来……', 27.0, INK, 'KaiTi')]], wrap=False),
             T(5.2, 81.4, 84.0, 8.7, [[run('B：', 27.0, GOLD, 'KaiTi'), run('我知道了！你说的是……号，那个……的人，对吗？', 27.0, INK, 'KaiTi')]], wrap=False)]
out.append(s)
out.append(tong_ket(TM1 + TM2, TM3 + TM4, [('看上去 / 看起来 + Adj', '她看起来很年轻。'), ('哪儿、什么、谁、哪 (không hỏi)', '我好像在哪儿见过他。'), ('Thời gian → động tác → đặc điểm + N', '那个穿着黑衣服的短头发的年轻人')], 'Phần 1', 'Phần 2', ' '))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (1)', ALLW[:14], 1))
out.append(vocab_table('生词表 · Tổng hợp từ vựng (2)', ALLW[14:], 15))
out.append(tam_biet('Tan học! Hẹn gặp lại cả lớp ở Bài 2'))
finish(out)
