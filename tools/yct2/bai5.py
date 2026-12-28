TEN = '你会不会做饭？'; VI = 'Bạn biết nấu ăn không?'; BIA = 'bk1'
TU = '''baozi 包子 bāozi bánh_bao banhbao
yisheng 医生 yīshēng bác_sĩ bacsi
chushi 厨师 chúshī đầu_bếp daubep
zuofan 做饭 zuò_fàn nấu_ăn nau
hui 会 huì biết,_có_thể biet
changge 唱歌 chàng_gē hát hat
tiaowu 跳舞 tiào_wǔ nhảy,_múa mua
hanyu 汉语 Hànyǔ tiếng_Trung hanyu
haochi 好吃 hǎochī ngon ngon'''
THEM = '做=zuò;是不是=shì bu shì;丑小鸭=Chǒuxiǎoyā;难看=nánkàn;冷=lěng;飞=fēi;试试=shìshi;朋友=péngyou;中国菜=Zhōngguó cài;说汉语=shuō Hànyǔ;什么的=shénme de;面条儿=miàntiáor;大不大=dà bu dà;高不高=gāo bu gāo;花=huā'
IMG = {'banhbao': ('22', 2004, 408, 2160, 558), 'bacsi': 'man-health-worker', 'daubep': 'woman-cook', 'nau': 'cooking', 'biet': 'thumbs-up@34,54,64 ; light-bulb@76,40,44', 'hat': 'woman-singer', 'mua': 'woman-dancing', 'hanyu': 'speech-balloon ; t:汉语@50,44,34', 'ngon': 'face-savoring-food',
 'chuabiet': 'person-shrugging', 'cogiao': 'woman-teacher', 'khongngon': 'nauseated-face', 'to': 'elephant@38,50,74 ; mouse@86,76,24', 'cao': 'giraffe',
 'bk1': ('26', 100, 102, 612, 368), 'bk2': ('26', 110, 402, 616, 682), 'tr1': ('26', 1398, 156, 1646, 362), 'tr2': ('26', 1654, 156, 1908, 362), 'tr3': ('26', 1392, 376, 1646, 580), 'tr4': ('26', 1664, 376, 1912, 580), 'tr5': ('26', 1390, 588, 1646, 798), 'tr6': ('26', 1664, 590, 1914, 768),
 'tA': ('26', 2074, 164, 2148, 230), 'tB': ('26', 2202, 164, 2252, 238), 'tC': ('26', 2338, 166, 2376, 240), 'tD': ('26', 2434, 174, 2512, 228)}
MUCTIEU = [('nau', 'Nói mình biết làm gì'), ('bacsi', 'Hỏi nghề của bố mẹ'), ('ngon', 'Khen món ăn ngon')]
ON = [('4-mau', '你喜欢什么颜色？', '我喜欢绿色。|Mình thích màu xanh lá.'), ('4-haimeo', '这儿有几只猫？', '有两只猫。')]
KHOI = ['mifan', 'mian', 'dangao', 'pingguo', 'baozi', 'laoshi']
BANG = '''2 0.71 3.53 姐姐，你会不会做饭？|Chị ơi, chị biết nấu ăn không?
2 4.41 6.73 会。你要吃什么？|Biết. Em muốn ăn gì?
2 7.70 9.39 我要吃包子。|Em muốn ăn bánh bao.
2 10.44 12.33 我不会做包子。|Chị không biết làm bánh bao.
2 14.62 16.96 这个包子真好吃！|Cái bánh bao này ngon thật!
2 18.04 20.11 这是我妈妈做的。|Đây là mẹ mình làm đấy.
2 20.58 22.94 你妈妈是不是厨师？|Mẹ bạn có phải là đầu bếp không?
2 23.80 26.79 不是，我妈妈是医生。|Không phải, mẹ mình là bác sĩ.
3 6.21 10.90 妹妹漂亮不漂亮？/她不漂亮。|Em gái có xinh không?/Em không xinh.
3 13.15 19.78 你喜欢不喜欢妹妹？/我不喜欢她，她太难看了。|Bạn có thích em không?/Mình không thích, em xấu quá.
3 21.10 26.32 妈妈，你爱不爱我？/妈妈爱你。|Mẹ ơi, mẹ có yêu con không?/Mẹ yêu con.
3 28.02 30.95 妈妈，我没有朋友。|Mẹ ơi, con không có bạn.
3 33.09 35.48 太冷了，太冷了！|Lạnh quá, lạnh quá!
3 36.42 40.77 你会不会飞？/我试试……|Bạn biết bay không?/Để mình thử…
4 8.05 11.10 妈妈，你的个子真高！|Mẹ ơi, mẹ cao thật!
4 13.84 16.35 今天的饭不好吃。|Cơm hôm nay không ngon.
4 18.96 20.69 我爱做饭。|Mình thích nấu ăn.
4 23.92 26.85 你看，这个苹果大不大？|Bạn nhìn này, quả táo này có to không?'''
BAI = [
 ('tu', 'baozi', '我喜欢吃包子。|Mình thích ăn bánh bao.', '你要吃几个包子？|Bạn muốn ăn mấy cái bánh bao?'),
 ('tu', 'yisheng', '我妈妈是医生。|Mẹ mình là bác sĩ.', '他是医生。|Chú ấy là bác sĩ.'),
 ('tu', 'chushi', '我爸爸是厨师。|Bố mình là đầu bếp.', '你爸爸是厨师吗？|Bố bạn là đầu bếp à?'),
 ('mr', '医生 厨师 老师||Bố mẹ con làm nghề gì?', ['yisheng', 'chushi', 'laoshi']),
 ('thay', '你妈妈是不是……？||Bấm tranh rồi trả lời', '你妈妈是不是老师？|Mẹ bạn có phải là cô giáo không?', '不是，我妈妈是{}。|Không phải, mẹ mình là {}.', [('yisheng', '医生', 'bác sĩ'), ('chushi', '厨师', 'đầu bếp')]),
 ('tu', 'zuofan', '妈妈在做饭。|Mẹ đang nấu ăn.', '我们喜欢做饭。|Chúng mình thích nấu ăn.'),
 ('tu', 'hui', '我会做饭。|Mình biết nấu ăn.', '弟弟不会做饭。|Em trai không biết nấu ăn.|chuabiet'),
 ('mr', '会唱歌 会跳舞 会说汉语||Mở rộng: con biết làm gì?', ['changge', 'tiaowu', 'hanyu']),
 ('thay', '你会不会……？||Hỏi bạn xem', '你会不会说汉语？|Bạn biết nói tiếng Trung không?', '我会{}。|Mình biết {}.', [('hanyu', '说汉语', 'nói tiếng Trung'), ('changge', '唱歌', 'hát'), ('tiaowu', '跳舞', 'múa'), ('zuofan', '做饭', 'nấu ăn')]),
 ('bk', 1, 'bk1', ['姐姐，你会不会做饭？', '会。你要吃什么？', '我要吃包子。', '我不会做包子。'], '弟弟要吃什么？|Em trai muốn ăn gì?', ['banhbao', 'mian', 'dangao'], '姐姐会不会做包子？|Chị có biết làm bánh bao không?', ['chuabiet', 'biet', 'mian']),
 ('tu', 'haochi', '包子很好吃。|Bánh bao rất ngon.', '这个不好吃。|Món này không ngon.|khongngon'),
 ('thay', '真好吃！||Khen món ăn nào', '好吃不好吃？|Ngon không?', '这个{}真好吃！|{} này ngon thật!', [('baozi', '包子', 'Bánh bao'), ('dangao', '蛋糕', 'Bánh ga-tô'), ('pingguo', '苹果', 'Quả táo')]),
 ('mr', '是不是 会不会 要不要||Hỏi kiểu “có… không?”', ['chushi', 'hui', 'yao']),
 ('bk', 2, 'bk2', ['这个包子真好吃！', '这是我妈妈做的。', '你妈妈是不是厨师？', '不是，我妈妈是医生。'], '他妈妈是不是医生？|Mẹ bạn ấy có phải là bác sĩ không?', ['bacsi', 'daubep', 'cogiao']),
 ('truyen', '丑小鸭|Chǒuxiǎoyā|Truyện nhỏ: Vịt con xấu xí', [('tr1', '妹妹漂亮不漂亮？/她不漂亮。'), ('tr2', '你喜欢不喜欢妹妹？/我不喜欢她，她太难看了。'), ('tr3', '妈妈，你爱不爱我？/妈妈爱你。'), ('tr4', '妈妈，我没有朋友。'), ('tr5', '太冷了，太冷了！'), ('tr6', '你会不会飞？/我试试……')])]
NOI = [('你会不会做饭？|Bạn biết nấu ăn không?', '我不会做饭。|Mình không biết nấu ăn.'), ('你妈妈是不是厨师？', '不是，我妈妈是医生。'), ('你要吃什么？', '我要吃包子。')]
XEP = ['你 会不会 做饭？|Bạn biết nấu ăn không?', '我 不会 做 包子。|Mình không biết làm bánh bao.', '这个 包子 真 好吃！|Cái bánh bao này ngon thật!', '你 妈妈 是不是 医生？|Mẹ bạn có phải là bác sĩ không?', '我 会 说 汉语。|Mình biết nói tiếng Trung.', '爸爸 在 做饭。|Bố đang nấu ăn.']
NOUN = ['baozi', 'yisheng', 'chushi', 'zuofan', 'changge', 'tiaowu', 'haochi', 'mian', 'mifan', 'dangao', 'pingguo', 'qianbi', 'shubao', 'shuijiao']
TV = ['baozi', 'yisheng', 'chushi', 'zuofan', 'hui', 'haochi', 'piaoliang', 'yanse', 'mingzi', 'yao', 'zhen', 'laoshi', 'changge']
GAMES = ['goimon', 'nghe', 'the', 'khac']; DAI = ['hop', 'lohinh', 'dapnhanh']; MAT = ['baozi', 'mian', 'dangao', 'mifan', 'pingguo']
GOI = [('我要吃包子。', 'baozi', '1:11-be1'), ('我要吃面条。|Mình muốn ăn mì.', 'mian', '1:11-be2'), ('我要一个苹果。|Mình muốn một quả táo.', 'pingguo', '1:11-be1'), ('我爱吃蛋糕。', 'dangao', '1:11-be2'), ('我要吃米饭。', 'mifan', '1:11-be1'), ('这个包子真好吃！', 'baozi', '1:11-be2')]
KHAC = [(['yisheng', 'laoshi', 'chushi', 'baozi'], 3), (['changge', 'zhuozi', 'tiaowu', 'zuofan'], 1), (['baozi', 'mian', 'hongse', 'dangao'], 2), (['haochi', 'piaoliang', 'gao', 'shu'], 3), (['mao', 'gou', 'yu', 'yisheng'], 3)]
VIET = '会包医'
NGHE = [('你爸爸是医生吗？/不是，他是厨师。|Bố bạn là bác sĩ à?/Không, bố mình là đầu bếp.', ['daubep', 'bacsi', 'cogiao']), ('你要吃什么？/我要吃包子。', ['banhbao', 'mian', 'pingguo']), ('你姐姐会做什么？/她会唱歌。|Chị bạn biết làm gì?/Chị ấy biết hát.', ['hat', 'mua', 'nau']), ('妈妈在做什么？/妈妈在做饭。|Mẹ đang làm gì?/Mẹ đang nấu ăn.', ['nau', '2-ngu', 'hat'])]
THEO = [('bk1', '姐姐，你会不会做饭？'), ('banhbao', '我要吃包子。'), ('chuabiet', '我不会做包子。'), ('ngon', '这个包子真好吃！'), ('daubep', '你妈妈是不是厨师？'), ('bacsi', '不是，我妈妈是医生。')]
KHAU = [('hanyu', '你会不会说汉语？', '我会说汉语。', '会'), ('nau', '你会不会做饭？', '我不会做饭。', '会'), ('bacsi', '你爸爸是不是医生？|Bố bạn có phải là bác sĩ không?', '不是，我爸爸是老师。|Không, bố mình là thầy giáo.', '是'), ('banhbao', '包子好吃不好吃？|Bánh bao có ngon không?', '包子很好吃。', '好吃'), ('mian', '你妈妈会做什么？|Mẹ bạn biết nấu món gì?', '我妈妈会做面条。|Mẹ mình biết nấu mì.', '会|做')]
TEST = {'nghe': [('妈妈，你的个子真高！', ['tA', 'tB', 'tC', 'tD'], 2), ('今天的饭不好吃。', ['tA', 'tB', 'tC', 'tD'], 0), ('我爱做饭。', ['tA', 'tB', 'tC', 'tD'], 1), ('你看，这个苹果大不大？', ['tA', 'tB', 'tC', 'tD'], 3)],
 'dap': (['包子。', '她不会。', '我要。', '医生。'], [('你妈妈是做什么的？|Mẹ bạn làm nghề gì?', 3), ('这个你要不要？|Cái này bạn có lấy không?', 2), ('你姐姐会不会做面条儿？|Chị bạn có biết nấu mì không?', 1), ('明天早上我们吃什么？|Sáng mai mình ăn gì?', 0)])}
THEMNGHE = [('你会不会跳舞？/我会跳舞，不会唱歌。|Bạn biết múa không?/Mình biết múa, không biết hát.', ['mua', 'hat', 'nau']), ('这个好吃吗？/不好吃。|Món này ngon không?/Không ngon.', ['khongngon', 'ngon', 'biet']), ('他是谁？/他是我爸爸，他是医生。|Chú ấy là ai?/Là bố mình, bố mình là bác sĩ.', ['bacsi', 'daubep', 'hat'])]
HOP = [('Trả lời thật', 'hanyu', '你会不会说汉语？', '我会说汉语。', ''), ('Làm động tác', '', '请唱歌！', 'Hát một câu', 'cả lớp vỗ tay'), ('Nói tiếng Trung', 'ngon', 'Bánh bao này ngon thật!', '这个包子真好吃！', ''), ('Ôn Bài 4', '4-xanhla', '这是什么颜色？', '这是绿色。', '')]
BTVN = 'làm Bài tập YCT 2 – Bài 5 và Bài test 5, quay video giới thiệu gia đình (bố mẹ làm nghề gì, biết nấu món gì) rồi nộp lên Google Classroom.'
