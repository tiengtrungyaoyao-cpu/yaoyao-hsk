"""HSK 2 · Tổng kết 5 (学习小结五 · Bài 13–15), sách tr.139: 9 điểm ngữ pháp."""
BAI = ['13', '14', '15']; TRANG = 139; BIA = '14/nhom-bia'; ANHNOI = '15/nhom-k2'
CDL = ('学无止境。', 'Sự học không có điểm dừng.')
NPTEN = {'13': 'V + 给, 比 + số lượng / 一点儿', '14': 'V + 着, 多……啊, V + 上来…', '15': 'V + 次, 有 + số lượng'}
KEYS = ['我送给他一本书', '姐姐比我大三岁', '姐姐比我高一点儿', '楼下站着一个人', '我们一起去多好啊！', '她跑上来了 · 他走进教室来了', '我去过一次北京', '我见过他三次', '我有一年没回国了']
HOP = [{'k': 'dich', 'q': 'Tôi tặng cô giáo một ít hoa.', 'a': '我送给老师一些花。', 'ap': 'Wǒ sòng gěi lǎoshī yìxiē huā. (Bài 13)'}, {'k': 'sua', 'q': '哥哥比我有点儿高。', 'a': '哥哥比我高一点儿。', 'ap': 'Adj + 一点儿. (Bài 13)'},
       {'k': 'hinh', 'img': 'media/14/mt-4.webp', 'q': 'Nhìn hình, nói trước nhà có gì.', 'a': '房子前面站着几个人。', 'ap': 'Fángzi qiánmiàn zhànzhe jǐ ge rén. (Bài 14)'}, {'k': 'hoidap', 'q': '我去过两次上海。', 'p': 'Wǒ qùguo liǎng cì Shànghǎi.', 'a': '你去过几次上海？', 'ap': 'Đặt câu hỏi cho câu trả lời này. (Bài 15)'}]
BTVN_MC = [('他送___我一个本子。', ['给', '到', '着'], '送给 + người + vật.'), ('哥哥比我大___。', ['两岁', '有点儿', '很'], 'Adj + số lượng cụ thể.'), ('这件衣服比那件贵___。', ['一点儿', '有点儿', '真'], 'Adj + 一点儿 / 一些.'),
           ('门口站___一个小孩儿。', ['着', '过', '得'], 'Nơi chốn + V + 着 + N.'), ('你看，这个房子___漂亮啊！', ['多', '最', '比'], '多 + Adj + 啊！'), ('他从楼上走___了。', ['下来', '起来', '进来'], 'V + 下来: xuống (về phía người nói).'),
           ('我想再吃___烤鸭。', ['一次', '一点', '一个'], 'V + 一次 + O (đồ vật).'), ('我见过___。', ['她两次', '两次她', '两她次'], 'O là đại từ đứng trước 次.'), ('他___半年没回家了。', ['有', '是', '在'], '有 + thời gian + 没 + V + 了.')]
BTVN_VIET = [('Tôi lớn hơn em trai ba tuổi. (比)', ['我比弟弟大三岁。', '我比我弟弟大三岁。'], 'A 比 B + 大 + số tuổi.'), ('Dưới nhà có một người đang đứng. (V + 着)', ['楼下站着一个人。'], 'Nơi chốn + V + 着 + N.'),
             ('Cùng nhau ăn Tết vui biết mấy! (多……啊)', ['一起过年多好啊！', '一起过年多高兴啊！', '一起过年多快乐啊！', '我们一起过年多好啊！', '我们一起过年多高兴啊！'], '多 + Adj + 啊！'), ('Tôi từng đi Bắc Kinh hai lần. (次)', ['我去过两次北京。', '我去过北京两次。'], 'V + 过 + số + 次.')]
THE = ['希望', '告诉', '房子', '眼睛', '机票', '好像']
NP = [('Ngữ pháp Bài 13 · V + 给 · 比', [('他卖给我一本中文书。', ['卖给我'], 'Anh ấy bán cho tôi một cuốn sách tiếng Trung.'), ('姐姐比我大三岁。', ['比', '三岁'], 'Chị lớn hơn tôi ba tuổi.'), ('姐姐比我高一点儿。', ['比', '一点儿'], 'Chị cao hơn tôi một chút.')], 'V + 给 + người + vật · A + 比 + B + Adj + số lượng / 一点儿'),
      ('Ngữ pháp Bài 14 · V + 着 · 多……啊', [('你家楼下站着一个人。', ['站着'], 'Dưới nhà bạn có một người đang đứng.'), ('我们一起去多好啊！', ['多好啊'], 'Chúng mình cùng đi thì hay biết mấy!'), ('她经常跑上来找我玩。', ['跑上来'], 'Bé thường chạy lên tìm tôi chơi.')], 'Nơi chốn + V + 着 + N · 多 + Adj + 啊！ · V + 上 / 下 / 进… + 来 / 去'),
      ('Ngữ pháp Bài 15 · 次 · 有', [('安妮去过一次北京。', ['一次'], 'An Ni từng đi Bắc Kinh một lần.'), ('我想找他一次。', ['他一次'], 'Tôi muốn tìm anh ấy một lần.'), ('你有一年没回国了吧？', ['有一年'], 'Bạn có đến một năm chưa về nước rồi nhỉ?')], 'V + số + 次 + O · V + đại từ + số + 次 · 有 + số lượng')]
TDG = [('Câu có hai tân ngữ (2)', '他卖给我一本中文书。'), ('Câu so sánh (7)', '姐姐比我大三岁。'), ('Câu so sánh (8)', '姐姐比我高一点儿。'), ('Câu tồn hiện (2)', '楼下站着一个人。'), ('Phó từ 多', '我们一起去多好啊！'), ('Bổ ngữ xu hướng kép', '她经常跑上来找我玩。'), ('Bổ ngữ động lượng (1)', '安妮去过一次北京。'), ('Bổ ngữ động lượng (2)', '我想找他一次。'), ('Câu chữ 有 (2)', '你有一年没回国了吧？')]
DIEN = (['告诉', '机场', '姓', '可能', '前面'], [['我', '姓', '陈，叫陈明。'], ['超市就在学校', '前面', '。'], ['他没来，', '可能', '生病了。'], ['你别', '告诉', '他这件事情。'], ['爸爸去', '机场', '接妈妈了。']])
CHON = [('这个包比那个贵___。', ['五十块', '有点儿'], 0, None), ('他从书包里拿___一本书。', ['起来', '出来'], 1, None), ('我找过___。', ['他三次', '三次他'], 0, None)]
VITRI = [('给', '他A卖B我C一本书D。', 'B'), ('着', '车里A坐B三个C人D。', 'B'), ('多', '这儿A的花B漂亮C啊D！', 'B'), ('有', '我A两个月B没看C电影D了。', 'A')]
XEP = [(['大两岁', '我', '比', '弟弟'], '我比弟弟大两岁。', ''), (['教室里', '几个学生', '坐着'], '教室里坐着几个学生。', ''), (['再', '去一次', '我想', '颐和园'], '我想再去一次颐和园。', ''), (['跳舞', '她', '真好看', '跳得'], '她跳舞跳得真好看。', '')]
XEP[0] = (['姐姐', '比我', '大', '两岁'], '姐姐比我大两岁。', '')
TRANH = [('13/mt-1', '老师', '教', '我们写汉字。'), ('13/mt-2', '哥哥', '比', '弟弟', '高多了', '。'), ('14/mt-3', '他的本子上', '画着', '一个房子。'), ('15/mt-4', '他们每个星期踢', '两次', '球。')]
HOI = [('新年你想送给谁礼物？送什么？', 'Năm mới bạn muốn tặng quà cho ai? Tặng gì?'), ('你比你的朋友大还是小？大几岁？', 'Bạn lớn hay nhỏ hơn bạn mình? Mấy tuổi?'), ('你家的房子怎么样？房间里有什么？', 'Nhà bạn thế nào? Trong phòng có gì?'), ('过年时，你们家做什么？', 'Tết nhà bạn làm gì?'), ('你出过几次国？还想再去哪儿？', 'Bạn ra nước ngoài mấy lần? Còn muốn đi đâu nữa?')]
NOI_ = {'chu': 'Tết và lời hẹn với bạn', 'tieu': '我的中国朋友 · Bạn Trung Quốc của mình', 'de': 'Kể về một người bạn của em và dịp Tết hai người gặp nhau, trong 1,5–2 phút.', 'doan': [
 ('大家好！我有一个中国朋友，她姓李，叫李小花。她比我大两岁，个子比我高一点儿，眼睛大大的，很爱笑。我们是上网认识的，她教我汉语，我教她越南语。', 'Chào cả lớp! Mình có một người bạn Trung Quốc, bạn ấy họ Lý, tên là Lý Tiểu Hoa. Bạn ấy lớn hơn mình hai tuổi, cao hơn mình một chút, mắt to tròn, rất hay cười. Bọn mình quen nhau trên mạng, bạn ấy dạy mình tiếng Trung, mình dạy bạn ấy tiếng Việt.'),
 ('去年新年，我坐飞机去北京找她玩。她去机场接我，手里拿着很多花，多漂亮啊！她家的房子不大，房间里坐着她爸妈和奶奶。奶奶站起来说：“快进来，外面冷！”她拿出来很多吃的给我。', 'Năm mới năm ngoái, mình đi máy bay đến Bắc Kinh chơi với bạn ấy. Bạn ấy ra sân bay đón mình, tay cầm rất nhiều hoa, đẹp biết bao! Nhà bạn ấy không rộng, trong phòng có bố mẹ và bà đang ngồi. Bà đứng dậy nói: “Mau vào đi, ngoài kia lạnh!” Bà lấy ra rất nhiều đồ ăn cho mình.'),
 ('我们一起包饺子、唱歌、跳舞，还去了两次颐和园。我送给奶奶一个越南的礼物，她高兴地说：“好孩子，希望你明年再来！”那几天我好像在自己家里过年，一点儿也不想回来。'.replace('自己家里', '我家').replace('一点儿也不想回来', '真不想回来'), 'Bọn mình cùng gói sủi cảo, hát, múa, còn đi Di Hòa Viên hai lần. Mình tặng bà một món quà Việt Nam, bà vui vẻ nói: “Cháu ngoan, mong sang năm cháu lại đến!” Mấy ngày đó mình cứ như đang ăn Tết ở nhà mình vậy, thật chẳng muốn về.'),
 ('现在我们有一年没见了，但是经常上网说话。她告诉我，今年她可能会来越南旅游，机票比去年便宜一些。我想带她去吃好吃的，去看我们学校。有这样的朋友，多好啊！谢谢大家！'.replace('带她', '请她'), 'Bây giờ bọn mình đã một năm chưa gặp, nhưng thường nói chuyện trên mạng. Bạn ấy nói năm nay có thể sẽ sang Việt Nam du lịch, vé máy bay rẻ hơn năm ngoái một chút. Mình muốn mời bạn ấy đi ăn món ngon, đi thăm trường mình. Có một người bạn như vậy thật là tuyệt! Cảm ơn mọi người!')],
 'hoi': [('他的中国朋友姓什么？', '姓李。'), ('朋友比他大几岁？', '大两岁。'), ('朋友去机场时，手里拿着什么？', '拿着很多花。'), ('他们去了几次颐和园？', '去了两次。'), ('他们有多长时间没见了？', '有一年没见了。')]}
HEN = 'Chúc mừng cả lớp học xong 15 bài! Hẹn gặp ở buổi Ôn tập'
