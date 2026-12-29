"""Bài test trên lớp sau mỗi 5 bài (cô yêu cầu 28/12/2026): 10 trắc nghiệm + 10 tự luận gõ chữ, 25 phút, thang 100.
Ghi content/<cuốn>/test-<k>.json (k = 1: Bài 1–5, 2: Bài 6–10, 3: Bài 11–15) + mục "tests" trong index.json. Trang làm bài + bảng kết quả: kiemtra.js.
Chạy: python3 tools/soan_test_lop.py   (cần mô hình đọc như tools/skills_audio.py). Chỉ dùng từ đã học tới bài cuối của mỗi test.
Trắc nghiệm: đáp án ĐÚNG viết đầu tiên, web tự trộn thứ tự câu và đáp án cho từng học viên (giu=1: giữ thứ tự A–D).
Tự luận: acc = các câu trả lời chấp nhận; k = 'doan'/'tl' chấm theo keys (mỗi nhóm có ít nhất một từ), cô sửa điểm được trên bảng kết quả."""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import tu_hsk1, tu_hsk2
from skills_audio import synth, concat
from pypinyin import lazy_pinyin

def N(q, tts, opts, ex): return dict(k='nghe', q=q, tts=tts, opts=opts, ex=ex)
def H(img, opts, ex): return dict(k='hinh', q='Nhìn hình, chọn từ đúng.', img=img, opts=opts, ex=ex)
def P(zh, opts, ex): return dict(k='py', q='Chọn phiên âm đúng.', zh=zh, opts=opts, ex=ex)
def D(zh, opts, ex): return dict(k='dien', q='Chọn từ điền vào chỗ trống.', zh=zh, opts=opts, ex=ex)
def V(tu, zh, ans, ex): return dict(k='vitri', q=f'Đặt “{tu}” vào chỗ nào thì đúng?', zh=zh, opts=['A', 'B', 'C', 'D'], ans='ABCD'.index(ans), giu=1, ex=ex)
def L(zh, opts, ex): return dict(k='dap', q='Chọn câu đáp phù hợp.', zh=zh, opts=opts, ex=ex)
def R(zh, opts, ex): return dict(k='doc', q='Đọc đoạn văn, chọn câu đúng với nội dung.', zh=zh, opts=opts, ex=ex)
def ng(t, s='F', acc=()): return dict(k='nghe', q='Nghe rồi gõ lại câu bằng chữ Hán.', tts=[(s, t)], acc=[t, *acc])
def pv(p, *acc): return dict(k='py', q='Đọc phiên âm, gõ câu bằng chữ Hán.', zh=p, acc=list(acc))
def xe(tu, *acc): return dict(k='xep', q='Sắp xếp các từ thành câu đúng rồi gõ lại cả câu.', zh=tu, acc=list(acc))
def su(sai, *acc, ex=''): return dict(k='sua', q='Câu này sai. Em gõ lại câu đúng.', zh=sai, acc=list(acc), ex=ex)
def di(vi, *acc): return dict(k='dich', q='Dịch sang tiếng Trung.', vi=vi, acc=list(acc))
def tl(zh, model, keys): return dict(k='tl', q='Trả lời câu hỏi bằng một câu đầy đủ.', zh=zh, acc=[model], keys=keys, mo=1)
def do(q, model, keys): return dict(k='doan', q=q, acc=[model], keys=keys, mo=1)

T = {}
T['hsk-1', 1] = (1, 5, [
 N('Nghe rồi chọn ngày đúng.', [('F', '今天九月八号，星期一。')], ['Thứ Hai, ngày 8 tháng 9', 'Thứ Hai, ngày 9 tháng 8', 'Thứ Ba, ngày 8 tháng 9', 'Chủ nhật, ngày 9 tháng 8'], '九月八号 = ngày 8 tháng 9; 星期一 = thứ Hai.'),
 N('Nhà bạn nam có những ai?', [('F', '你家有几口人？'), ('M', '四口人，爸爸、妈妈、妹妹和我。')], ['Bố, mẹ, em gái và bạn ấy', 'Bố, mẹ, chị gái và bạn ấy', 'Bố, mẹ, anh trai và bạn ấy', 'Mẹ, chị gái, em gái và bạn ấy'], '四口人，爸爸、妈妈、妹妹和我。'),
 H('media/5/h-jiaozi.webp', ['饺子', '面条儿', '电脑', '学生'], '饺子 jiǎozi: sủi cảo'), H('media/5/h-xiuxi.webp', ['休息', '工作', '做饭', '认识'], '休息 xiūxi: nghỉ ngơi'),
 P('喜欢', ['xǐhuan', 'xìhuan', 'shǐhuan', 'xǐhan'], '喜欢 xǐhuan: thích'),
 D('我姐姐___做饭，我不会。', ['会', '是', '有', '叫'], '会 + V: biết làm gì'), D('我有两___妹妹。', ['个', '岁', '口', '号'], 'số + 个 + người'),
 V('也', '姐姐喜欢做饭，A我B喜欢C做饭D。', 'B', 'S + 也 + V: 我也喜欢做饭。'),
 L('对不起！', ['没关系。', '不客气。', '谢谢你。', '再见！'], '对不起 — 没关系; 谢谢 — 不客气.'),
 R('我叫李文，是中国人。我有女朋友，她叫安妮，是法国人。安妮很喜欢中国菜，也会做饺子。', ['安妮会做饺子。', '安妮是中国人。', '李文是法国人。', '安妮不喜欢中国菜。'], '安妮……也会做饺子。')],
 [ng('你今年多大？'), ng('这是我的新电脑。', 'M'), pv('Jīntiān xīngqī jǐ?', '今天星期几？'), pv('Wǒ hěn gāoxìng rènshi nǐ.', '我很高兴认识你。'),
  xe('妈妈 / 做 / 不 / 面条儿 / 会', '妈妈不会做面条儿。', '妈妈不会做面条。'), su('他不有哥哥。', '他没有哥哥。', '他没哥哥。', ex='Phủ định của 有 là 没有.'),
  di('Đây là máy tính của ai?', '这是谁的电脑？'), di('Hôm nay tôi không bận, tôi được nghỉ.', '今天我不忙，我休息。', '我今天不忙，我休息。', '今天我不忙，今天我休息。', '我今天不忙，休息。', '今天我不忙，休息。'),
  tl('你家有几口人？', '我家有四口人。', [['我家', '有'], ['口人', '个人']]),
  do('Viết 3 câu giới thiệu bản thân: tên, tuổi, người nước nào.', '我叫安妮。我今年二十岁。我是法国人。', [['我叫', '名字'], ['岁'], ['人']])])

T['hsk-1', 2] = (6, 10, [
 N('Bây giờ là mấy giờ?', [('F', '现在下午四点半。')], ['4 giờ rưỡi chiều', '4 giờ chiều', '2 giờ rưỡi chiều', '10 giờ rưỡi sáng'], '下午四点半 = 4 giờ rưỡi chiều.'),
 N('Bạn nữ đi siêu thị làm gì?', [('M', '你去哪儿？'), ('F', '我去超市买牛奶。')], ['Mua sữa', 'Mua hoa quả', 'Ăn cơm', 'Mua quần áo'], '去超市买牛奶: đi siêu thị mua sữa.'),
 H('media/10/h-pingguo.webp', ['苹果', '面条儿', '杯子', '包子'], '苹果 píngguǒ: quả táo'), H('media/8/h-yisheng.webp', ['医生', '病人', '售货员', '学生'], '医生 yīshēng: bác sĩ'),
 P('便宜', ['piányi', 'biànyi', 'piānyì', 'pángyi'], '便宜 piányi: rẻ'),
 D('小猫___桌子下边。', ['在', '有', '是', '会'], 'người / vật + 在 + nơi chốn'), D('这___衣服多少钱？', ['件', '块', '口', '只'], '件 là lượng từ của 衣服'),
 V('怎么', 'A你B去C超市D？', 'B', 'S + 怎么 + V: 你怎么去超市？'),
 L('你怎么去学校？', ['我坐出租车去。', '我去学校学习。', '我七点半去。', '学校在那边。'], '怎么去 hỏi đi bằng gì.'),
 R('我家前边有一家商店，那儿的水果很好吃，也很便宜，苹果三块钱一斤。星期天上午，我和妈妈去那儿买水果。', ['那儿的苹果三块钱一斤。', '商店在我家后边。', '那儿的水果很贵。', '我星期天下午去商店。'], '苹果三块钱一斤。')],
 [ng('我想看电影。'), ng('你的手机号是多少？', 'M'), pv('Wǒ zài yīyuàn gōngzuò.', '我在医院工作。'), pv('Zhèr de píngguǒ zhēn piányi!', '这儿的苹果真便宜！'),
  xe('在 / 我 / 明天上午 / 学习 / 学校', '我明天上午在学校学习。', '明天上午我在学校学习。'), su('我学习在学校。', '我在学校学习。', ex='在 + nơi chốn đứng trước động từ.'),
  di('Quần áo ở đây rất đẹp, cũng không đắt.', '这儿的衣服很好看，也不贵。', '这儿的衣服很漂亮，也不贵。', '这儿的衣服好看，也不贵。', '这里的衣服很好看，也不贵。', '这里的衣服很漂亮，也不贵。'),
  di('Buổi tối bạn muốn ăn gì?', '晚上你想吃什么？', '你晚上想吃什么？', '你晚饭想吃什么？', '晚饭你想吃什么？'),
  tl('你几点上课？', '我上午八点上课。', [['点'], ['上课']]),
  do('Viết 3 câu về căn phòng của em: có những gì, đồ vật ở đâu.', '我的房间不大。房间里有桌子和椅子。电脑在桌子上。', [['房间', '我家'], ['有'], ['在']])])

T['hsk-1', 3] = (11, 15, [
 N('Thời tiết thế nào?', [('F', '外边下雪了，太冷了！')], ['Có tuyết, rất lạnh', 'Có mưa, rất lạnh', 'Có mưa, không lạnh', 'Rất nóng'], '下雪了: tuyết rơi rồi; 太冷了: lạnh quá.'),
 N('Người nam muốn uống gì?', [('F', '先生，您喝什么？'), ('M', '请给我一杯茶。')], ['Một cốc trà', 'Một cốc nước nóng', 'Một cốc sữa', 'Hai cốc trà'], '一杯茶 = một cốc trà.'),
 H('media/15/h-feiji.webp', ['飞机', '火车', '出租车', '手机'], '飞机 fēijī: máy bay'), H('media/11/h-shuijiao.webp', ['睡觉', '起床', '开车', '上课'], '睡觉 shuìjiào: ngủ'),
 P('觉得', ['juéde', 'jiàode', 'quéde', 'juédé'], '觉得 juéde: cảm thấy'),
 D('他___看电视呢。', ['正在', '可以', '觉得', '太'], '正在 + V + 呢: đang làm gì'), D('我昨天买___两本书。', ['了', '吗', '的', '呢'], 'V + 了 + số lượng + N'),
 V('都', '我们A是B中国C人D。', 'A', '都 đứng trước động từ: 我们都是中国人。'),
 L('我可以坐这儿吗？', ['可以，请坐。', '我坐火车去。', '他在这儿。', '我会坐。'], '可以……吗？ hỏi xin phép.'),
 R('去年我和男朋友去北京玩了三天。我们坐飞机去，坐了三个小时。我觉得北京很大，也很好玩儿。', ['他们坐飞机去北京。', '他们今年去北京。', '他们在北京玩了三个小时。', '她觉得北京不好玩儿。'], '我们坐飞机去。')],
 [ng('你什么时候起床？'), ng('请给我打电话。'), pv('Tiānqì tài lěng le!', '天气太冷了！'), pv('Wǒ yào qù jīchǎng jiē péngyou.', '我要去机场接朋友。'),
  xe('看 / 昨天 / 我 / 电影 / 了 / 一个', '我昨天看了一个电影。', '昨天我看了一个电影。'), su('你去不去吗？', '你去不去？', '你去吗？', ex='Câu hỏi V不V không thêm 吗.'),
  di('Tôi bị ốm rồi, tôi muốn đi khám bệnh.', '我生病了，我要去看病。', '我生病了，我想去看病。', '我生病了，要去看病。', '我生病了，想去看病。', '我病了，我想去看病。', '我病了，我要去看病。'),
  di('Chúng tôi đều thích uống trà.', '我们都喜欢喝茶。', '我们都爱喝茶。'),
  tl('你昨天做什么了？', '昨天我在家看书了。', [['我'], ['了']]),
  do('Viết 3 câu về ngày Chủ nhật của em: mấy giờ dậy, làm gì, thấy thế nào.', '星期天我八点起床。下午我和朋友去看电影了。我觉得电影很好看。', [['起床'], ['上午', '下午', '晚上', '中午'], ['觉得', '喜欢']])])

T['hsk-2', 1] = (1, 5, [
 N('Vì sao bạn ấy không muốn nấu cơm?', [('F', '因为今天太累了，所以我不想做饭。')], ['Vì hôm nay quá mệt', 'Vì hôm nay quá bận', 'Vì không biết nấu', 'Vì đã ăn rồi'], '因为今天太累了。'),
 N('Họ sẽ đi bằng gì?', [('F', '我们怎么去车站？'), ('M', '公交车上人太多了，还是打车去吧。')], ['Taxi', 'Xe buýt', 'Xe đạp', 'Đi bộ'], '还是打车去吧: hay là bắt taxi đi.'),
 H('media/5/h-naicha.webp', ['奶茶', '礼物', '书包', '面包'], '奶茶 nǎichá: trà sữa'), H('media/4/h-kuzi.webp', ['裤子', '书包', '杯子', '桌子'], '裤子 kùzi: quần'),
 P('介绍', ['jièshào', 'jiěshào', 'jièxiào', 'jiēsháo'], '介绍 jièshào: giới thiệu'),
 D('我是坐飞机来___。', ['的', '了', '过', '吧'], 'Câu 是……的 nhấn mạnh cách thức'), D('这本书我看___了。', ['完', '来', '去', '给'], 'V + 完: làm xong'),
 V('过', '我A去B西安C，那儿D很好玩儿。', 'B', 'V + 过: 我去过西安。'),
 L('你去过北京吗？', ['没去过，我很想去。', '我在车站。', '他去北京了。', '我不去学校。'], 'Phủ định của V + 过 là 没 + V + 过.'),
 R('昨天是安妮第一次去中国朋友家。她给爷爷、奶奶准备了礼物，爷爷很高兴，请安妮吃饺子。安妮觉得饺子非常好吃。', ['安妮给爷爷、奶奶准备了礼物。', '安妮去过很多次中国朋友家。', '爷爷请安妮吃烤鸭。', '安妮不喜欢吃饺子。'], '她给爷爷、奶奶准备了礼物。')],
 [ng('你给我们介绍一下吧。'), ng('因为下雨，所以我没去。', 'M'), pv('Wǒmen yìqǐ qù lǚyóu ba!', '我们一起去旅游吧！'), pv('Qǐng jìnlái zuò yíhuìr.', '请进来坐一会儿。', '请进来坐一会。'),
  xe('让 / 去 / 妈妈 / 买 / 我 / 东西', '妈妈让我去买东西。', '我让妈妈去买东西。'), su('他进去教室了。', '他进教室去了。', '他进教室了。', ex='Tân ngữ nơi chốn đứng trước 来 / 去.'),
  di('Tôi đến Trung Quốc vào năm ngoái. (dùng 是……的)', '我是去年来中国的。', '我是去年到中国的。', '我是去年去中国的。'),
  di('Bố tôi đã đến Bắc Kinh hai lần.', '我爸爸去过两次北京。', '我爸爸去过北京两次。', '爸爸去过两次北京。', '我爸爸来过两次北京。'),
  tl('你为什么学习中文？', '因为我喜欢中国，所以我学习中文。', [['因为', '想', '喜欢'], ['中国', '中文', '汉语', '工作']]),
  do('Viết 4 câu về một chuyến đi chơi: đi đâu, đi với ai, đi bằng gì, thấy thế nào.', '我去过西安。我是和朋友一起去的。我们是坐火车去的。我觉得西安很好玩儿。', [['去'], ['和', '跟', '一起'], ['坐', '打车', '开车'], ['觉得', '喜欢', '好玩']])])

T['hsk-2', 2] = (6, 10, [
 N('Quán cà phê ở đâu?', [('F', '咖啡店离这儿远吗？'), ('M', '不远，就在商场旁边，走五分钟就到了。')], ['Ngay cạnh trung tâm thương mại', 'Trong trung tâm thương mại', 'Cạnh trường học', 'Cách đây năm cây số'], '就在商场旁边: ngay bên cạnh trung tâm thương mại.'),
 N('Bạn nam chơi bóng rổ thế nào?', [('F', '你篮球打得怎么样？'), ('M', '打得不太好，但是我很喜欢打。')], ['Không giỏi lắm nhưng rất thích', 'Rất giỏi', 'Không biết chơi', 'Giỏi nhưng không thích'], '打得不太好，但是很喜欢.'),
 H('media/7/h-youyong.webp', ['游泳', '跑步', '篮球', '足球'], '游泳 yóuyǒng: bơi'), H('media/6/h-dangao.webp', ['蛋糕', '面包', '鱼', '肉'], '蛋糕 dàngāo: bánh ga-tô'),
 P('舒服', ['shūfu', 'shūfǔ', 'xūfu', 'shùfu'], '舒服 shūfu: dễ chịu'),
 D('弟弟跑___很快。', ['得', '地', '的', '过'], 'V + 得 + tính từ'), D('今天比昨天___冷。', ['更', '很', '太', '真'], 'Sau 比 dùng 更 / 还, không dùng 很.'),
 V('就', '我一A下课B去C打球D。', 'B', '一……就……: 我一下课就去打球。'),
 L('你喝茶还是喝咖啡？', ['咖啡吧。', '是的，我喝。', '我不去。', '茶在桌子上。'], 'Câu hỏi A 还是 B: chọn một trong hai.'),
 R('明天是妈妈的生日。她工作很忙，常常忘了自己的生日。我和爸爸给她买了一条红色的裤子，还准备了一个大大的蛋糕。', ['妈妈常常忘了自己的生日。', '今天是妈妈的生日。', '他们给妈妈买了一个书包。', '妈妈自己买了蛋糕。'], '常常忘了自己的生日.')],
 [ng('我们快要考试了。'), ng('他高兴地打开了礼物。', 'M'), pv('Wǒ jiā lí xuéxiào hěn jìn.', '我家离学校很近。'), pv('Shēngrì kuàilè!', '生日快乐！'),
  xe('没有 / 我的 / 高 / 哥哥 / 个子 / 那么', '我的个子没有哥哥那么高。'), su('他踢足球得很好。', '他踢足球踢得很好。', '他足球踢得很好。', ex='V + O + V + 得 + Adj.'),
  di('Mặc dù trời mưa, nhưng anh ấy vẫn đi chạy bộ.', '虽然下雨，但是他还是去跑步了。', '虽然下雨了，但是他还是去跑步了。', '虽然下雨，但是他还去跑步。', '虽然下雨，但是他还是去跑步。', '虽然下雨，但他还是去跑步了。'),
  di('Tôi đợi anh ấy một tiếng rồi.', '我等他一个小时了。', '我等了他一个小时了。', '我等他等了一个小时了。', '我等了他一个小时。'),
  tl('你有什么爱好？', '我的爱好是游泳，我每个星期都去游泳。', [['爱好', '喜欢', '爱']]),
  do('Viết 4 câu về một người bạn của em: vóc dáng, sở thích, làm giỏi việc gì, so với em thế nào.', '我朋友个子很高。他的爱好是打篮球。他篮球打得非常好。他比我跑得快。', [['朋友', '同学'], ['爱好', '喜欢'], ['得'], ['比', '没有']])])

T['hsk-2', 3] = (11, 15, [
 N('Hôm nay thời tiết thế nào?', [('M', '外面还下着雨吗？'), ('F', '没有，现在晴了，比昨天热多了。')], ['Trời nắng, nóng hơn hôm qua', 'Đang mưa, lạnh hơn hôm qua', 'Trời âm u', 'Trời nắng, lạnh hơn hôm qua'], '晴了，比昨天热多了.'),
 N('Bạn nữ đã đến Di Hòa Viên mấy lần?', [('M', '你去过颐和园吗？'), ('F', '去过两次，但是我还想再去一次。')], ['Hai lần', 'Một lần', 'Ba lần', 'Chưa lần nào'], '去过两次.'),
 H('media/14/h-tiaowu.webp', ['跳舞', '跑步', '画画', '上网'], '跳舞 tiào wǔ: nhảy múa'), H('media/12/h-ditie.webp', ['地铁', '飞机', '公交车', '出租车'], '地铁 dìtiě: tàu điện ngầm'),
 P('希望', ['xīwàng', 'xǐwàng', 'shīwàng', 'xīwāng'], '希望 xīwàng: hy vọng'),
 D('门口站___一个小孩儿。', ['着', '过', '得', '地'], 'Nơi chốn + V + 着 + N'), D('姐姐比我高___。', ['一点儿', '有点儿', '非常', '很'], 'A 比 B + Adj + 一点儿'),
 V('最', '在我们班，A李文B跑C得D快。', 'D', '最 đứng trước tính từ: 跑得最快.'),
 L('你去过几次北京？', ['去过一次。', '去了三天。', '我去过上海。', '坐飞机去。'], '几次 → số lần.'),
 R('今年我不能回国过年，因为机票太贵了。李文知道后，请我去他家过年。他的奶奶送给我一个礼物，还教我包饺子。', ['他在李文家过年。', '他今年回国过年。', '机票很便宜。', '奶奶教他画画。'], '李文请我去他家过年.')],
 [ng('他穿着一条黑色的裤子。'), ng('我们一起过年多好啊！'), pv('Tā hǎoxiàng shēngbìng le.', '他好像生病了。', '她好像生病了。'), pv('Qǐng gàosu wǒ nǐ de xìngmíng.', '请告诉我你的姓名。'),
  xe('送给 / 朋友 / 一本书 / 我', '朋友送给我一本书。', '我送给朋友一本书。'), su('我见过三次他。', '我见过他三次。', ex='Tân ngữ là đại từ đứng trước 次.'),
  di('Anh trai lớn hơn tôi hai tuổi.', '哥哥比我大两岁。', '我哥哥比我大两岁。'),
  di('Tôi có đến nửa năm chưa về nhà rồi.', '我有半年没回家了。', '我有半年没有回家了。', '我都有半年没回家了。'),
  tl('你家谁最高？', '我爸爸最高，他比我高多了。', [['最高', '最', '高']]),
  do('Viết 4 câu về một dịp Tết của em: ở đâu, thời tiết, làm gì, cảm thấy thế nào.', '去年我在奶奶家过年。那天天气很晴，不太冷。我们一起包饺子、唱歌。一起过年多高兴啊！', [['过年', '新年'], ['冷', '热', '晴', '阴', '雨', '天气'], ['一起', '和'], ['高兴', '快乐', '有意思', '好', '喜欢']])])

def main():
    han = lambda t: ''.join(re.findall('[一-鿿]', t)); tts = 0
    for (b, k), (a, z, mc, tl_) in T.items():
        assert len(mc) == 10 and len(tl_) == 10, (b, k, len(mc), len(tl_))
        base = f'{ROOT}/content/{b}/'; os.makedirs(base + 'media/test', exist_ok=True)
        for i, it in enumerate(mc + tl_):
            zs = [it.get('zh', '')] + ([] if it['k'] == 'py' and 'opts' in it else [o for o in it.get('opts', [])]) + it.get('acc', []) + [t for _, t in it.get('tts', [])]
            if it['k'] == 'sua' : zs = zs[1:]
            for t in zs:
                if not han(t): continue
                t2 = re.sub('[A-D]|___|/', '|' if it['k'] in ('xep', 'dien') else '', t)
                bad = tu_hsk1.kiem(t2, z + 1, ('有', '不会', '不', '会', '坐', '做什么', '面条')) if b == 'hsk-1' else [x for x in tu_hsk2.kiem(t2, z + 1) if x[0] not in '过飞']
                if bad: print('!! từ chưa học', b, k, i + 1, t, bad)
            if it.get('img'): assert os.path.exists(base + it['img']), it['img']
            if it.get('tts'):
                ps = []
                for v, t in it['tts']:
                    rel = 'media/test/' + hashlib.sha1((v + '|' + t).encode()).hexdigest()[:10] + '.mp3'; ps.append(rel)
                    if not os.path.exists(base + rel): synth(t, v, base + rel); tts += 1
                if len(ps) > 1:
                    rel = 'media/test/d' + hashlib.sha1('+'.join(ps).encode()).hexdigest()[:10] + '.mp3'
                    if not os.path.exists(base + rel): concat([base + p for p in ps], base + rel)
                    ps = [rel]
                it['au'] = ps[0]; it['loi'] = [[('Nam' if v[0] == 'M' else 'Nữ') if len(it['tts']) > 1 else '', t] for v, t in it['tts']]; del it['tts']
            it['id'] = ('m' if i < 10 else 't') + str(i % 10 + 1)
            if 'opts' in it: it.setdefault('ans', 0)
        d = dict(book=b, test=k, title=f'Bài test {k} · Bài {a}–{z}', tu=a, den=z, minutes=25, mc=mc, tl=tl_)
        json.dump(d, open(f'{base}test-{k}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        ix = json.load(open(base + 'index.json', encoding='utf-8')); tt = [x for x in ix.get('tests', []) if x['k'] != k] + [dict(k=k, tu=a, den=z)]
        ix['tests'] = sorted(tt, key=lambda x: x['k']); json.dump(ix, open(base + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('xong', len(T), 'bài test, tạo', tts, 'âm mới')
if __name__ == '__main__': main()
