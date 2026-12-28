#!/usr/bin/env python3
"""HSK 2 · Bài 8 (虽然你忘了，但是我记得): ghi content/hsk-2/8.json (vocab có âm sách, Cẩm Nang, Lôi Đài) và thêm Bài 8 vào index.json. Hộp quà 4 câu ôn Bài 5–7; trò Bài mới trộn cả câu Bài 6–7."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
M = 'media/8/'; MC = 'content/hsk-2/media/8/'; M7 = 'content/hsk-2/media/7/'

W = [('手表', 'shǒubiǎo', 'đồng hồ đeo tay', 'shoubiao', '妈妈送了我一块手表。'),
     ('左边', 'zuǒbian', 'bên trái', 'zuobian', '我觉得左边的手表更好看。'),
     ('左', 'zuǒ', 'trái', 'zuo', '你左手里有什么？'),
     ('比', 'bǐ', 'so với, hơn', 'bi', '今天比昨天冷。'),
     ('右边', 'yòubian', 'bên phải', 'youbian', '坐在右边的是我姐姐。'),
     ('右', 'yòu', 'phải', 'you', '往右走就是车站。'),
     ('记得', 'jìde', 'nhớ, nhớ là', 'jide', '我记得你的名字。'),
     ('爱情片', 'àiqíngpiàn', 'phim tình cảm', 'aiqingpian', '我喜欢看爱情片。'),
     ('有意思', 'yǒu yìsi', 'hay, thú vị', 'youyisi', '这本书很有意思。'),
     ('点', 'diǎn', 'gọi, chọn (món)', 'dian', '您好，现在点菜吗？'),
     ('虽然', 'suīrán', 'mặc dù, tuy', 'suiran', '虽然很贵，但是很好看。'),
     ('但是', 'dànshì', 'nhưng', 'danshi', '外边下雪了，但是不太冷。'),
     ('花', 'huā', 'tiêu, chi tiêu', 'hua', '妈妈买了很多东西，花了不少钱。'),
     ('妻子', 'qīzi', 'vợ', 'qizi', '这块手表是送给我妻子的。'),
     ('丈夫', 'zhàngfu', 'chồng', 'zhangfu', '星期天，我和丈夫去看电影。'),
     ('饭馆', 'fànguǎn', 'nhà hàng, quán ăn', 'fanguan', '明天我们要去饭馆吃饭。')]

d = {'lesson': '8', 'title': '虽然你忘了，但是我记得 · Mặc dù em quên, nhưng anh vẫn nhớ',
     'giangDuong': {'source': '《新HSK教程2》第8课.pptx', 'slides': 'slides-8.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Câu so sánh (1): A + 比 + B + tính từ', 'ex': [['左边的比右边的好看。', 'Cái bên trái đẹp hơn cái bên phải.'], ['他觉得踢足球比打篮球有意思。', 'Anh ấy thấy đá bóng thú vị hơn chơi bóng rổ.']],
   'q': '“Mua trên mạng rẻ hơn mua ở đây.” nói thế nào?', 'a': '网上买比在这里买便宜。'},
  {'t': 'So sánh kém: A + 没有 + B + tính từ', 'ex': [['昨天没有今天冷。', 'Hôm qua không lạnh bằng hôm nay.'], ['那个没有这个贵。', 'Cái kia không đắt bằng cái này.']],
   'q': 'Đổi sang câu dùng 没有: 左边的比右边的好看。', 'a': '右边的没有左边的好看。'},
  {'t': 'Câu so sánh (2): A + 比 + B + 更 / 还 + tính từ', 'ex': [['今天比昨天更热。', 'Hôm nay còn nóng hơn hôm qua. (hôm qua đã rất nóng)'], ['奶茶比牛奶还好喝。', 'Trà sữa còn ngon hơn sữa.']],
   'q': 'Sửa câu: 这个比那个很贵。', 'a': '这个比那个更贵。 (sau 比 không dùng 很, 非常, 真, 太)'},
  {'t': '虽然……，但是……: mặc dù… nhưng…', 'ex': [['虽然你忘了，但是我记得。', 'Mặc dù em quên, nhưng anh vẫn nhớ.'], ['外边下雪了，但是不太冷。', 'Bên ngoài tuyết rơi rồi, nhưng không lạnh lắm.']],
   'q': 'Hoàn thành câu: 虽然有点儿贵，＿＿＿。', 'a': '虽然有点儿贵，但是很好看。 (có thể chỉ dùng 虽然 hoặc chỉ dùng 但是)'}],
 'keys': ['A 比 B + tính từ · A 没有 B + tính từ (kém) · A 比 B 更 / 还 + tính từ', '虽然……，但是……', '左边 ↔ 右边 · 往左走 ↔ 往右走', '点菜 · 花钱 · 花时间', '记得 ↔ 忘了 · 请 + ai + 吃饭 / 看电影']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'dich', 'q': 'Cậu ấy chơi bóng rổ rất hay, đá bóng cũng tàm tạm.', 'a': '他篮球打得很好，足球踢得还可以。', 'ap': 'Tā lánqiú dǎ de hěn hǎo, zúqiú tī de hái kěyǐ. (Bài 7)'},
    {'k': 'sua', 'q': '孩子们高兴得打开了礼物。', 'a': '孩子们高兴地打开了礼物。', 'ap': 'Tính từ + 地 + động từ. (Bài 6)'},
    {'k': 'hinh', 'img': M7 + 'h-youyong.webp', 'q': 'Nhìn hình, nói một câu có “一……就……”.', 'a': '他一有时间就去游泳。', 'ap': 'Tā yì yǒu shíjiān jiù qù yóuyǒng. (Bài 7)'},
    {'k': 'hoidap', 'q': '我一会儿就下去。', 'p': 'Wǒ yíhuìr jiù xiàqu.', 'a': '你怎么还不下来？', 'ap': 'Đặt câu hỏi cho câu trả lời này. (Bài 5)'},
 ]},
 'kantu': [
    {'img': MC + 'h-shoubiao.webp', 'opts': ['手机', '手表', '礼物', '画笔'], 'ans': 1, 'fb': '手表  shǒubiǎo · đồng hồ đeo tay'},
    {'img': MC + 'h-zuobian.webp', 'opts': ['右边', '上边', '左边', '里边'], 'ans': 2, 'fb': '左边  zuǒbian · bên trái'},
    {'img': MC + 'h-youbian.webp', 'opts': ['右边', '左边', '前边', '外边'], 'ans': 0, 'fb': '右边  yòubian · bên phải'},
    {'img': MC + 'h-aiqingpian.webp', 'opts': ['照片', '生日', '爱好', '爱情片'], 'ans': 3, 'fb': '爱情片  àiqíngpiàn · phim tình cảm'},
    {'img': MC + 'h-dian.webp', 'opts': ['做菜', '点菜', '买菜', '画画'], 'ans': 1, 'fb': '点菜  diǎn cài · gọi món'},
    {'img': MC + 'h-fanguan.webp', 'opts': ['饭馆', '教室', '商场', '学校'], 'ans': 0, 'fb': '饭馆  fànguǎn · nhà hàng'},
    {'img': MC + 'ws-zhangfu.webp', 'opts': ['妻子', '奶奶', '丈夫', '弟弟'], 'ans': 2, 'fb': '丈夫  zhàngfu · chồng'},
    {'img': MC + 'h-jide.webp', 'opts': ['忘', '记得', '觉得', '认识'], 'ans': 1, 'fb': '记得  jìde · nhớ'},
    {'m': 'mặc dù, tuy', 'opts': ['但是', '所以', '因为', '虽然'], 'ans': 3, 'fb': '虽然  suīrán · mặc dù'},
    {'m': 'tiêu, chi tiêu', 'opts': ['花', '画', '买', '送'], 'ans': 0, 'fb': '花  huā · tiêu (tiền, thời gian)'},
    {'img': M7 + 'ws-lanqiu.webp', 'opts': ['足球', '蛋糕', '篮球', '手表'], 'ans': 2, 'fb': '篮球  lánqiú · bóng rổ (Bài 7)'},
 ],
 'qieshuiguo': [
    {'prompt': '今天＿＿昨天冷。', 'fruits': [{'t': '跟', 'f': 'cam'}, {'t': '比', 'f': 'tao'}, {'t': '和', 'f': 'kiwi'}, {'t': '从', 'f': 'chuoi'}], 'ans': 1, 'fb': '今天比昨天冷。'},
    {'prompt': '这个电影比那个＿＿有意思。', 'fruits': [{'t': '很', 'f': 'dao'}, {'t': '非常', 'f': 'duahau'}, {'t': '更', 'f': 'cam'}, {'t': '太', 'f': 'tao'}], 'ans': 2, 'fb': '这个电影比那个更有意思。'},
    {'prompt': '＿＿你忘了，但是我记得。', 'fruits': [{'t': '虽然', 'f': 'kiwi'}, {'t': '因为', 'f': 'chuoi'}, {'t': '所以', 'f': 'dao'}, {'t': '但是', 'f': 'duahau'}], 'ans': 0, 'fb': '虽然你忘了，但是我记得。'},
    {'prompt': '今天买东西＿＿了不少钱。', 'fruits': [{'t': '点', 'f': 'tao'}, {'t': '画', 'f': 'cam'}, {'t': '送', 'f': 'kiwi'}, {'t': '花', 'f': 'dao'}], 'ans': 3, 'fb': '今天买东西花了不少钱。'},
    {'prompt': '我们＿＿了几个菜。', 'fruits': [{'t': '打', 'f': 'duahau'}, {'t': '点', 'f': 'chuoi'}, {'t': '花', 'f': 'tao'}, {'t': '跑', 'f': 'cam'}], 'ans': 1, 'fb': '我们点了几个菜。'},
    {'prompt': '哥哥跑＿＿很快。', 'fruits': [{'t': '的', 'f': 'kiwi'}, {'t': '地', 'f': 'dao'}, {'t': '得', 'f': 'duahau'}, {'t': '了', 'f': 'chuoi'}], 'ans': 2, 'fb': '哥哥跑得很快。(Bài 7: 得)'},
    {'prompt': '你往＿＿走，车站就在那边。', 'fruits': [{'t': '左', 'f': 'cam'}, {'t': '比', 'f': 'tao'}, {'t': '从', 'f': 'kiwi'}, {'t': '边', 'f': 'dao'}], 'ans': 0, 'fb': '你往左走，车站就在那边。'},
    {'prompt': '他一到家＿＿开始做饭。', 'fruits': [{'t': '也', 'f': 'chuoi'}, {'t': '比', 'f': 'duahau'}, {'t': '都', 'f': 'cam'}, {'t': '就', 'f': 'tao'}], 'ans': 3, 'fb': '他一到家就开始做饭。(Bài 7: 一……就……)'},
 ],
 'guoqiao': [
    {'tiles': ['今天', '比昨天', '更', '冷'], 'p': 'Jīntiān bǐ zuótiān gèng lěng.', 'vi': 'Hôm nay còn lạnh hơn hôm qua.'},
    {'tiles': ['虽然', '你忘了', '但是', '我记得'], 'p': 'Suīrán nǐ wàng le, dànshì wǒ jìde.', 'vi': 'Mặc dù bạn quên nhưng tôi vẫn nhớ.'},
    {'tiles': ['丈夫', '请妻子', '去饭馆', '吃饭'], 'p': 'Zhàngfu qǐng qīzi qù fànguǎn chī fàn.', 'vi': 'Chồng mời vợ đi ăn nhà hàng.'},
    {'tiles': ['今天', '花了', '不少', '钱'], 'p': 'Jīntiān huāle bù shǎo qián.', 'vi': 'Hôm nay tiêu không ít tiền.'},
    {'tiles': ['我', '足球', '踢得', '还可以'], 'p': 'Wǒ zúqiú tī de hái kěyǐ.', 'vi': 'Mình đá bóng cũng tàm tạm. (Bài 7)'},
 ],
}


def quet(o, path=''):
    if isinstance(o, dict): [quet(v, path + '.' + k) for k, v in o.items() if k not in ('img', 'a') or k == 'a' and 'hopqua' in path]
    elif isinstance(o, list): [quet(v, path) for v in o]
    elif isinstance(o, str):
        b = kiem(o, 8, None)
        if b: print('!! từ bài sau:', path, o, b)
quet({k: d[k] for k in ('camNang', 'loiDai')})
for q in d['loiDai']['kantu'] + d['loiDai']['onTap']['hopqua']:
    if q.get('img'): assert os.path.exists(ROOT + q['img']), q['img']
if os.path.exists(C + '8.json'):
    old = json.load(open(C + '8.json', encoding='utf-8'))
    if 'homework' in old: d['homework'] = old['homework']  # BTVN do btvn_hsk2_bai8.py ghi
json.dump(d, open(C + '8.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['8'] = {'title': d['title'], 'file': '8.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('8.json + index.json xong')
