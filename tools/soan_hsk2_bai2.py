#!/usr/bin/env python3
"""HSK 2 · Bài 2 (还是打车去北大吧): ghi content/hsk-2/2.json (vocab có âm sách, Cẩm Nang, Lôi Đài) và thêm Bài 1 vào index.json.
Lôi Đài: 复习 = hộp quà ôn Bài 1 (chỉ từ HSK 1 + Bài 1); 新课 = dữ liệu kantu/qieshuiguo/guoqiao
(theo 12 câu trò chơi trong PPT của cô, slide 91–102). Chạy: python3 tools/soan_hsk2_bai2.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
M = 'media/2/'; MC = 'content/hsk-2/media/2/'

W = [('公交车', 'gōngjiāochē', 'xe buýt', 'gongjiaoche', '这儿有到北京大学的公交车吗？'),
     ('但', 'dàn', 'nhưng', 'dan', '有，但车站有点儿远。'),
     ('车站', 'chēzhàn', 'trạm xe, bến xe', 'chezhan', '我在车站接你。'),
     ('远', 'yuǎn', 'xa', 'yuan', '你家远不远？'),
     ('打车', 'dǎchē', 'gọi taxi, bắt taxi', 'dache', '这儿好打车吗？'),
     ('还是', 'háishi', 'tốt hơn là, thôi thì', 'haishi', '我们还是打车去吧。'),
     ('北京大学', 'Běijīng Dàxué', 'Đại học Bắc Kinh (北大)', 'beida', '北京大学有四万多名学生。'),
     ('啊', 'a', 'quá, thật (cảm thán)', 'a', '学校里人真多啊！'),
     ('万', 'wàn', 'vạn, mười nghìn', 'wan', '这个电脑一万多块钱。'),
     ('名', 'míng', '(lượng từ chỉ người)', 'ming', '我们学校有二十名老师。'),
     ('网上', 'wǎngshang', 'trên mạng', 'wangshang', '妈妈喜欢在网上买东西。'),
     ('外国', 'wàiguó', 'nước ngoài', 'waiguo', '学校里有很多外国学生。'),
     ('间', 'jiān', 'gian, phòng (lượng từ)', 'jian', '那边就有一间教室。'),
     ('教室', 'jiàoshì', 'phòng học', 'jiaoshi', '老师在教室里。'),
     ('票', 'piào', 'vé', 'piao', '他们卖的电影票很便宜。'),
     ('别', 'bié', 'đừng', 'bie', '还是别看电影了。'),
     ('过来', 'guòlai', 'qua đây, lại đây', 'guolai', '你过来一下。')]

d = {'lesson': '2', 'title': '还是打车去北大吧 · Thôi thì bắt taxi đến Bắc Đại đi',
     'giangDuong': {'source': '第二课_还是打车去北大吧_.pptx', 'slides': 'slides-2.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Mẫu “还是……吧”: chọn cách tốt hơn', 'ex': [['车站有点儿远，我们还是打车去吧。', 'Trạm xe hơi xa, mình bắt taxi đi thôi.'],
                                              ['明天有雨，我们还是今天去吧。', 'Mai có mưa, mình đi hôm nay thôi.']],
   'q': 'Phủ định của “还是……吧” nói thế nào?', 'a': '还是别……了: 还是别看电影了。'},
  {'t': 'Số ước lượng “多” (hơn…)', 'ex': [['北京大学有四万多名学生。', 'Bắc Đại có hơn 40.000 sinh viên.'],
                                        ['这两个苹果五块多钱。', 'Hai quả táo này hơn 5 tệ.']],
   'q': '“Hơn 20 học sinh” nói thế nào?', 'a': '二十多个学生 (số tròn chục + 多 + lượng từ). Không nói 二十个多学生.'},
  {'t': 'Định ngữ: cụm động từ / chủ vị + 的 + danh từ', 'ex': [['他们卖的电影票很便宜。', 'Vé xem phim họ bán rất rẻ.'],
                                                       ['妈妈做的菜很好吃。', 'Món mẹ nấu rất ngon.']],
   'q': '“Cái cốc bạn tặng tôi” nói thế nào?', 'a': '朋友给我的杯子 (định ngữ đứng trước danh từ).'}],
 'keys': ['还是……吧', '四万多 · 五块多', '他们卖的电影票', '北京大学']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'hoi', 'q': '你是第几次来北京？', 'p': 'Nǐ shì dì-jǐ cì lái Běijīng?', 'a': '我是第一次来北京。', 'ap': 'Wǒ shì dì-yī cì lái Běijīng.'},
    {'k': 'dich', 'q': 'Chúng tôi đến để du lịch.', 'a': '我们是来旅游的。', 'ap': 'Wǒmen shì lái lǚyóu de.'},
    {'k': 'doc', 'q': '她请我们吃了北京烤鸭。', 'a': 'Tā qǐng wǒmen chīle Běijīng Kǎoyā.', 'ap': 'Cô ấy mời chúng tôi ăn vịt quay Bắc Kinh.'},
    {'k': 'chon', 'q': '你们就是她的学生___？（người hỏi đã đoán trước）', 'opts': ['吧', '吗', '呢'], 'a': 'A 吧 → 你们就是她的学生吧？'},
    {'k': 'xep', 'tiles': ['让', '王老师', '来接你们', '我'], 'q': 'Xếp các thẻ thành câu.', 'a': '王老师让我来接你们。', 'ap': 'Wáng lǎoshī ràng wǒ lái jiē nǐmen.'},
    {'k': 'sua', 'q': '我们不坐出租车去的。', 'a': '我们不是坐出租车去的。', 'ap': 'Phủ định 是……的 không được lược 是.'},
    {'k': 'hoidap', 'q': '我是今天早上到的。', 'p': 'Wǒ shì jīntiān zǎoshang dào de.', 'a': '你是什么时候到的？', 'ap': 'Nǐ shì shénme shíhou dào de?'},
    {'k': 'hinh', 'img': 'content/hsk-2/media/1/h-kaoya.webp', 'q': 'Nhìn hình: đây là gì? Ai mời em ăn?', 'a': '这是北京烤鸭。朋友请我吃了北京烤鸭。', 'ap': 'Zhè shì Běijīng Kǎoyā.'},
    {'k': 'datcau', 'q': '不好意思', 'p': 'bù hǎoyìsi', 'a': '不好意思，我来晚了。', 'ap': 'Bù hǎoyìsi, wǒ lái wǎn le.'},
 ]},
 'kantu': [
    {'img': MC + 'h-gongjiaoche.webp', 'opts': ['公交车', '车站', '打车', '教室'], 'ans': 0, 'fb': '公交车  gōngjiāochē · xe buýt'},
    {'img': MC + 'h-dache.webp', 'opts': ['车站', '打车', '过来', '别'], 'ans': 1, 'fb': '打车  dǎchē · bắt taxi'},
    {'img': MC + 'h-jiaoshi.webp', 'opts': ['外国', '网上', '教室', '车站'], 'ans': 2, 'fb': '教室  jiàoshì · phòng học'},
    {'img': MC + 'h-piao.webp', 'opts': ['名', '间', '万', '票'], 'ans': 3, 'fb': '票  piào · vé'},
    {'img': MC + 'h-chezhan.webp', 'opts': ['车站', '教室', '外国', '公交车'], 'ans': 0, 'fb': '车站  chēzhàn · trạm xe'},
    {'img': MC + 'h-bie.webp', 'opts': ['还是', '别', '但', '过来'], 'ans': 1, 'fb': '别  bié · đừng'},
    {'m': 'trên mạng', 'opts': ['外国', '教室', '网上', '过来'], 'ans': 2, 'fb': '网上  wǎngshang · trên mạng'},
    {'m': '40.000', 'opts': ['四千', '四十万', '四百', '四万'], 'ans': 3, 'fb': '四万  sìwàn · 40.000'},
    {'m': 'xa', 'opts': ['远', '但', '啊', '间'], 'ans': 0, 'fb': '远  yuǎn · xa'},
 ],
 'qieshuiguo': [
    {'prompt': '北京大学有四万＿＿名学生。', 'fruits': [{'t': '少', 'f': 'cam'}, {'t': '多', 'f': 'tao'}, {'t': '个', 'f': 'kiwi'}, {'t': '间', 'f': 'chuoi'}], 'ans': 1, 'fb': '北京大学有四万多名学生。'},
    {'prompt': '那边有一＿＿教室。', 'fruits': [{'t': '名', 'f': 'dao'}, {'t': '万', 'f': 'duahau'}, {'t': '间', 'f': 'cam'}, {'t': '票', 'f': 'tao'}], 'ans': 2, 'fb': '那边有一间教室。'},
    {'prompt': '车站太远了，我们＿＿打车去吧。', 'fruits': [{'t': '还是', 'f': 'kiwi'}, {'t': '但', 'f': 'chuoi'}, {'t': '别', 'f': 'dao'}, {'t': '啊', 'f': 'duahau'}], 'ans': 0, 'fb': '车站太远了，我们还是打车去吧。'},
    {'prompt': '学校里人真多＿＿！', 'fruits': [{'t': '吧', 'f': 'tao'}, {'t': '吗', 'f': 'cam'}, {'t': '的', 'f': 'kiwi'}, {'t': '啊', 'f': 'dao'}], 'ans': 3, 'fb': '学校里人真多啊！'},
    {'prompt': '有，＿＿车站有点儿远。', 'fruits': [{'t': '还是', 'f': 'duahau'}, {'t': '但', 'f': 'chuoi'}, {'t': '别', 'f': 'tao'}, {'t': '过来', 'f': 'cam'}], 'ans': 1, 'fb': '有，但车站有点儿远。'},
    {'prompt': '还是＿＿看电影了。', 'fruits': [{'t': '不', 'f': 'kiwi'}, {'t': '没', 'f': 'dao'}, {'t': '别', 'f': 'duahau'}, {'t': '还', 'f': 'chuoi'}], 'ans': 2, 'fb': '还是别看电影了。'},
    {'prompt': '他们卖＿＿电影票很便宜。', 'fruits': [{'t': '的', 'f': 'cam'}, {'t': '了', 'f': 'tao'}, {'t': '地', 'f': 'kiwi'}, {'t': '吧', 'f': 'dao'}], 'ans': 0, 'fb': '他们卖的电影票很便宜。'},
    {'prompt': '是＿＿说的。', 'fruits': [{'t': '外国', 'f': 'chuoi'}, {'t': '教室', 'f': 'duahau'}, {'t': '车站', 'f': 'cam'}, {'t': '网上', 'f': 'tao'}], 'ans': 3, 'fb': '是网上说的。'},
 ],
 'guoqiao': [
    {'tiles': ['我们', '还是', '打车', '去吧'], 'p': 'Wǒmen háishi dǎchē qù ba.', 'vi': 'Mình bắt taxi đi thôi.'},
    {'tiles': ['车站', '有点儿', '远'], 'p': 'Chēzhàn yǒudiǎnr yuǎn.', 'vi': 'Trạm xe hơi xa.'},
    {'tiles': ['学校', '有', '四万多', '名学生'], 'p': 'Xuéxiào yǒu sìwàn duō míng xuésheng.', 'vi': 'Trường có hơn 40.000 sinh viên.'},
    {'tiles': ['他们', '卖的', '电影票', '很便宜'], 'p': 'Tāmen mài de diànyǐngpiào hěn piányi.', 'vi': 'Vé xem phim họ bán rất rẻ.'},
    {'tiles': ['还是', '别', '看电影', '了'], 'p': 'Háishi bié kàn diànyǐng le.', 'vi': 'Thôi đừng xem phim nữa.'},
 ],
}
if os.path.exists(C + '2.json'):
    old = json.load(open(C + '2.json', encoding='utf-8'))
    if 'homework' in old: d['homework'] = old['homework']  # BTVN do btvn_hsk2_bai2.py ghi
json.dump(d, open(C + '2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['2'] = {'title': d['title'], 'file': '2.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('2.json + index.json xong')
