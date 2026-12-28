TEN = '复习'; VI = 'Ôn tập cả cuốn'; BIA = 'sach'
TU = ''
THEM = '复习=fùxí;小黄=Xiǎo Huáng;小黄猫=xiǎo huáng māo;白天=báitiān;奶=nǎi;一个月=yí ge yuè;鞋=xié;两个=liǎng ge;八十块=bāshí kuài;五点=wǔ diǎn;什么=shénme'
IMG = {'sach': 'graduation-cap@50,26,44 ; books@50,64,64', 'meongu': 'cat-face@40,60,62 ; zzz@78,26,40 ; sun@20,20,30', 'meosua': 'cat-face@34,52,62 ; baby-bottle@78,60,46', 'meoca': 'cat-face@34,52,62 ; fish@78,60,46', 'giay': 'running-shoe', 'meogiay': 'cat@34,42,66 ; running-shoe@76,76,38', 'sao': 'glowing-star', 'capsach': 'backpack@36,46,64 ; tien:50@76,66,42'}
MUCTIEU = [('sach', 'Nhớ lại từ của 11 bài'), ('5-hanyu', 'Hỏi và trả lời thật nhanh'), ('sao', 'Làm bài kiểm tra cuối cuốn')]
ON = [('11-hoc', '你学习汉语几年了？', '我学习汉语一年了。'), ('11-caolen', '你比以前高了吗？|Bạn cao hơn trước chưa?', '我比以前高了。')]
KHOI = ['dianshi', 'qianbi', 'fangjian', 'shubao', 'yisheng', 'dadianhua', 'tongxue', 'yizi', 'xiangjiao']
BANG = ''
BAI = [
 ('mr', '身体|shēntǐ|Cơ thể', ['tou', 'shou', 'jiao3', 'yanjing', 'erduo', 'duzi']),
 ('mr', '颜色|yánsè|Màu sắc', ['hongse', 'huangse', 'lvse', 'lanse', 'heise', 'baise']),
 ('mr', '房间 书包||Đồ vật quanh con', ['chuang', 'zhuozi', 'yizi', 'dianshi', 'shu', 'qianbi']),
 ('mr', '吃的 喝的||Đồ ăn, đồ uống', ['baozi', 'bingqilin', 'xigua', 'caomei', 'naicha', 'guozhi', 'cha', 'kele']),
 ('mr', '天气|tiānqì|Thời tiết', ['qingtian', 'yintian', 'xiayu', 'xiaxue', 'guafeng']),
 ('mr', '人||Người quanh con', ['yeye', 'nainai', 'didi', 'pengyou', 'xuesheng', 'yisheng', 'chushi']),
 ('mr', '做什么？||Con làm gì?', ['qichuang', 'shuijiao', 'changge', 'tiaowu', 'huahuar', 'xuexi', 'yundong', 'dadianhua']),
 ('talk', '问答|wèndá|Nhìn tranh, hỏi và trả lời', [('5-nau', '你会做饭吗？|Bạn biết nấu ăn không?', '我会做饭。'), ('~5:00', '他几点起床？|Bạn ấy dậy lúc mấy giờ?', '他五点起床。|Bạn ấy dậy lúc 5 giờ.')]),
 ('talk', '问答|wèndá|Nhìn tranh, hỏi và trả lời', [('8-hon3', '哥哥比妹妹高吗？|Anh cao hơn em gái à?', '哥哥比妹妹高。|Anh cao hơn em gái.'), ('capsach', '书包多少钱？|Cặp sách bao nhiêu tiền?', '书包五十块钱。|Cặp sách 50 đồng.')]),
 ('talk', '问答|wèndá|Nhìn tranh, hỏi và trả lời', [('mao', '她画了什么？|Bạn ấy đã vẽ gì?', '她画了一只猫。|Bạn ấy vẽ một con mèo.'), ('mao', '铅笔在哪儿？|Bút chì ở đâu?', '铅笔在桌子上。|Bút chì ở trên bàn.')]),
 ('truyen', '小黄|Xiǎo Huáng|Đọc truyện: Mèo Tiểu Hoàng', [('mao', '你看，这只小黄猫是我的好朋友，它的名字叫小黄。|Bạn nhìn này, chú mèo vàng này là bạn tốt của mình, tên là Tiểu Hoàng.'), ('meongu', '小黄白天睡觉，晚上不睡觉。|Tiểu Hoàng ban ngày ngủ, buổi tối không ngủ.'), ('meosua', '它不喜欢吃鱼，喜欢喝奶。|Bạn ấy không thích ăn cá, thích uống sữa.'), ('meogiay', '小黄现在一个月了，比我的鞋大了。|Tiểu Hoàng bây giờ được một tháng rồi, to hơn giày của mình rồi.')]),
 ('hoi', '看图||Tranh nào KHÔNG đúng với truyện?', ['它不喜欢吃鱼，喜欢喝奶。'], '小黄喜欢什么？|Tiểu Hoàng thích gì? Con tìm tranh không đúng nhé.', ['meoca', 'meosua', 'meongu'])]
IMG['r-but'] = 'x-table@50,64,90 ; pencil@50,34,36'
BAI[9][2][1] = ('r-but',) + BAI[9][2][1][1:]
ONTU = ['keyi', 'qichuang', 'shubao', 'piaoliang', 'hui', 'mai', 'tianqi', 'pengyou', 'huahuar', 'yiyuan', 'xuexi', 'dadianhua']
NOI = [('你怎么了？', '我脚疼！|Mình đau chân!'), ('书包里有什么？', '有两本书。|Có hai quyển sách.'), ('你今天做什么了？', '我画画儿了。|Mình vẽ tranh.')]
XEP = ['我 吃了 两个 大 苹果。|Mình đã ăn hai quả táo to.', '哥哥 比 我 高 很多。|Anh cao hơn mình nhiều.', '请 不要 说话。|Xin đừng nói chuyện.', '今天 天气 真 热！|Hôm nay thời tiết nóng thật!', '书包 里 有 两本 书。|Trong cặp có hai quyển sách.', '我 会 用 汉语 打电话。|Mình biết gọi điện thoại bằng tiếng Trung.']
NOUN = ['qichuang', 'shuijiao', 'zhuozi', 'yizi', 'dianshi', 'qianbi', 'shubao', 'baozi', 'yisheng', 'chushi', 'naicha', 'xiayu', 'xiaxue', 'pengyou', 'didi', 'xiangjiao', 'xiongmao', 'yiyuan', 'jiao3', 'dadianhua', 'yundong', 'hongse', 'lvse']
TV = NOUN + ['keyi', 'zuo', 'yao', 'ne', 'liang', 'hui', 'zuofan', 'mai', 'duoshao', 'leng', 're', 'bi', 'zuotian', 'juede', 'tongxue', 'xuesheng', 'le', 'teng', 'lai', 'xuexi', 'hanyu']
GAMES = ['nghe', 'bong', 'nha', 'cau']; DAI = ['hop', 'lohinh', 'dapnhanh']; MAT = ['xiangjiao', 'baozi', 'naicha', 'xigua', 'bingqilin']
NHA = ([['房间', 'fángjiān', 'Đồ trong phòng'], ['吃喝', 'chī hē', 'Đồ ăn, đồ uống'], ['人', 'rén', 'Người'], ['天气', 'tiānqì', 'Thời tiết']], [['chuang', 'zhuozi', 'yizi', 'dianshi'], ['baozi', 'naicha', 'xiangjiao', 'cha'], ['yisheng', 'didi', 'xuesheng', 'yeye'], ['xiayu', 'xiaxue', 'qingtian']])
KHAC = [(['hongse', 'huangse', 'lvse', 'yizi'], 3), (['zuotian', 'yisheng', 'jintian', 'mingtian'], 1), (['tou', 'shou', 'jiao3', 'qian'], 3), (['ben', 'zhi', 'bei', 'xiaxue'], 3), (['shangbian', 'limian', 'naicha', 'xiabian'], 2)]
VIET = '学生们'
NGHE = [('你怎么了？/我头疼。', ['10-daudau', '10-dauran', '10-dauchan']), ('你买什么？/我买一杯奶茶。', ['6-trasua', '6-coca', '6-tra']), ('我的书包呢？/在椅子上。', ['yizi', 'zhuozi', 'chuang']), ('你昨天做什么了？/我画画儿了。', ['9-vetranh', '3-tv', '11-goi'])]
THEO = [('mao', '你看，这只小黄猫是我的好朋友，它的名字叫小黄。'), ('5-hanyu', '我会说汉语。'), ('8-caohon', '我比以前高了。'), ('6-dat', '太贵了！|Đắt quá!'), ('10-saothe', '你怎么了？'), ('11-goi', '我会用汉语打电话。')]
KHAU = [('5-hanyu', '你会不会说汉语？', '我会说汉语。', '会'), ('3-cap', '你的书包是什么颜色的？', '红色的。', '色'), ('7-nang', '今天天气怎么样？', '今天天气很好。', '天气|热|冷|晴|雨|好'), ('9-xong', '你今天吃什么了？', '我吃了两个包子。', '吃'), ('11-hoc', '你学习汉语几年了？', '我学习汉语一年了。', '年'), ('8-ban', '你有几个好朋友？', '我有三个好朋友。', '个|朋友')]
TEST = {'tf': [('我脚疼。', '10-dauchan', 1), ('昨天下雪，很冷。', '7-nang', 0), ('爸爸在做饭。', '5-nau', 1), ('小猫在下边。|Mèo con ở dưới.', '3-tren', 0)],
 'dien': (['真', '了', '比', '不', '没有'], [('我吃（　）两个大苹果。|Mình đã ăn hai quả táo to.', 1), ('哥哥（　）我高很多。|Anh cao hơn mình nhiều.', 2), ('昨天是星期六，我（　）去学校。|Hôm qua là thứ Bảy, mình không đi học.', 4), ('姐姐的头发长（　）。|Tóc chị dài ra rồi.', 1), ('请（　）要说话。|Xin đừng nói chuyện.', 3), ('今天天气（　）热！|Hôm nay thời tiết nóng thật!', 0)])}
THEMNGHE = [('包子多少钱一个？/两块钱一个。', ['6-g2', '6-g5', '6-g20']), ('你早上几点起床？/七点。', ['~7:00', '~9:00', '~6:00']), ('你哥哥是学生吗？/他是医生。|Anh bạn là học sinh à?/Anh mình là bác sĩ.', ['5-bacsi', '8-sinhvien', '5-daubep']), ('他画了什么？/他画了一只大熊猫。|Bạn ấy vẽ gì?/Bạn ấy vẽ một con gấu trúc lớn.', ['9-gautruc', 'gou', 'niao'])]
HOP = [('Nói tiếng Trung', '', 'Hôm nay nóng hơn hôm qua.', '今天比昨天热。', ''), ('Hỏi giá', '5-banhbao', 'Dùng 多少钱', '包子多少钱一个？', ''), ('Kể 3 món đồ', '3-phong', '房间里有什么？', '有床、桌子和椅子。', ''), ('Trả lời thật', '11-hoc', '你学习汉语几年了？', '我学习汉语一年了。', '')]
BTVN = 'quay video 1 phút giới thiệu bản thân bằng tiếng Trung (tên, tuổi, gia đình, món con thích, con biết làm gì) rồi nộp lên Google Classroom.'
VD = ['妈妈在做饭。|Mẹ đang nấu ăn.|5-nau', '今天下雨。|Hôm nay trời mưa.|7-mua', '我牙疼。|Mình đau răng.|10-dauran', '熊猫很可爱。|Gấu trúc rất đáng yêu.|xiongmao', '我爱吃香蕉。|Mình thích ăn chuối.|xiangjiao', '小猫在上边。|Mèo con ở trên.|3-tren', '姐姐在打电话。|Chị đang gọi điện thoại.|11-goi']
