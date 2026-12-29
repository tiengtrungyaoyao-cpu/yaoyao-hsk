#!/usr/bin/env python3
"""HSK 2 · Bài 9 (我去买杯奶茶): ghi content/hsk-2/9.json (vocab có âm sách, Cẩm Nang, Lôi Đài) và thêm Bài 9 vào index.json. Hộp quà 4 câu ôn Bài 7–8; trò Bài mới trộn cả câu Bài 7–8."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
M = 'media/9/'; MC = 'content/hsk-2/media/9/'; M7 = 'content/hsk-2/media/7/'

W = [('坏', 'huài', 'hỏng; xấu', 'huai', '我的手机坏了。'),
     ('旁边', 'pángbiān', 'bên cạnh', 'pangbian', '医院旁边有一家超市。'),
     ('男孩儿', 'nánháir', 'con trai, cậu bé', 'nanhair', '那个男孩儿是谁？'),
     ('这样', 'zhèyàng', 'như thế này', 'zheyang', '我喜欢这样的裤子。'),
     ('个子', 'gèzi', 'vóc dáng, chiều cao', 'gezi', '爸爸的个子很高。'),
     ('那么', 'nàme', 'như thế, đến thế', 'name', '昨天没有今天那么热。'),
     ('高', 'gāo', 'cao', 'gao', '哥哥比我高。'),
     ('门口', 'ménkǒu', 'cửa ra vào, cổng', 'menkou', '我在电影院门口等你。'),
     ('咖啡', 'kāfēi', 'cà phê', 'kafei', '他每天早上喝一杯咖啡。'),
     ('离', 'lí', 'cách, cách xa', 'li', '学校离这儿远吗？'),
     ('近', 'jìn', 'gần', 'jin', '公司离我家很近。'),
     ('走路', 'zǒu lù', 'đi bộ', 'zoulu', '我每天走路去学校。'),
     ('周', 'zhōu', 'tuần', 'zhou', '他每周都去游泳。')]

d = {'lesson': '9', 'title': '我去买杯奶茶 · Em đi mua một cốc trà sữa',
     'giangDuong': {'source': '《新HSK教程2》第9课.pptx', 'slides': 'slides-9.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Câu so sánh (3): A + 没有 + B + (那么 / 这么) + tính từ', 'ex': [['儿子的个子没有他那么高。', 'Con trai không cao bằng cậu ấy.'], ['昨天没有今天这么冷。', 'Hôm qua không lạnh bằng hôm nay.'], ['妹妹有姐姐高吗？', 'Em gái có cao bằng chị không?']],
   'q': 'Nói “Trà sữa không đắt bằng cà phê” thế nào?', 'a': '奶茶没有咖啡(那么)贵。'},
  {'t': 'Động từ 离: A + 离 + B + 远 / 近 · A + 离 + B + 还有 + bao lâu', 'ex': [['咖啡店离这儿有点儿远。', 'Quán cà phê cách đây hơi xa.'], ['现在离我的生日还有三天。', 'Bây giờ cách sinh nhật tôi còn ba ngày.']],
   'q': 'Hỏi “Nhà bạn có xa trường không?” thế nào?', 'a': '你家离学校远吗？'},
  {'t': 'Bổ ngữ thời lượng (1): S + V + (了) + thời lượng + (O)', 'ex': [['我们休息十分钟。', 'Chúng ta nghỉ mười phút.'], ['我看了一个晚上电视。', 'Tôi xem tivi cả buổi tối.'], ['陈天中跑步跑了两个小时。', 'Trần Thiên Trung chạy bộ hai tiếng.']],
   'q': 'Nói “Tôi đợi cô ấy một tiếng” thế nào?', 'a': '我等了她一个小时。/ 我等她等了一个小时。'}],
 'keys': [
  'So sánh kém không dùng 很, 非常: ✗ 我没有他很高 → ✓ 我没有他那么高。A 比 B 高 = B 没有 A 高。',
  '两点 (hai giờ — lúc nào) khác 两个小时 (hai tiếng — bao lâu); 三号 (ngày mùng 3) khác 三天 (ba ngày).',
  'Tân ngữ là người, đại từ thì đứng trước thời lượng: 我等了她一个小时。Tân ngữ là vật thì đứng sau: 我学了两个小时汉语。',
  '走路, 跑步, 游泳 là động từ li hợp, phải lặp lại động từ: 跑步跑了两个小时 (không nói 跑步了两个小时).',
  'Hai chữ 了: 他写了半个小时汉字了 = cậu ấy vẫn đang viết.']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'dich', 'q': 'Hôm nay còn nóng hơn hôm qua.', 'a': '今天比昨天更热。', 'ap': 'Jīntiān bǐ zuótiān gèng rè. (Bài 8)'},
    {'k': 'sua', 'q': '虽然下雨了，所以他还是去跑步了。', 'a': '虽然下雨了，但是他还是去跑步了。', 'ap': '虽然……，但是……. (Bài 8)'},
    {'k': 'hinh', 'img': M7 + 'ws-lanqiu.webp', 'q': 'Nhìn hình, nói một câu có “V + 得”.', 'a': '他打篮球打得很好。', 'ap': 'Tā dǎ lánqiú dǎ de hěn hǎo. (Bài 7)'},
    {'k': 'hoidap', 'q': '我记得，是八月二十七号。', 'p': 'Wǒ jìde, shì bā yuè èrshíqī hào.', 'a': '你记得我的生日是几月几号吗？', 'ap': 'Đặt câu hỏi cho câu trả lời này. (Bài 8)'},
 ]},
 'kantu': [
    {'img': MC + 'h-kafei.webp', 'opts': ['奶茶', '咖啡', '牛奶', '蛋糕'], 'ans': 1, 'fb': '咖啡  kāfēi · cà phê'},
    {'img': MC + 'h-huai.webp', 'opts': ['新', '贵', '坏', '多'], 'ans': 2, 'fb': '坏  huài · hỏng'},
    {'img': MC + 'h-menkou.webp', 'opts': ['门口', '教室', '车站', '商场'], 'ans': 0, 'fb': '门口  ménkǒu · cửa ra vào'},
    {'img': MC + 'h-zoulu.webp', 'opts': ['跑步', '游泳', '开车', '走路'], 'ans': 3, 'fb': '走路  zǒu lù · đi bộ'},
    {'img': MC + 'h-nanhair.webp', 'opts': ['爷爷', '男孩儿', '丈夫', '妈妈'], 'ans': 1, 'fb': '男孩儿  nánháir · cậu bé'},
    {'img': MC + 'h-gezi.webp', 'opts': ['个子', '眼镜', '手表', '生日'], 'ans': 0, 'fb': '个子  gèzi · chiều cao'},
    {'img': MC + 'h-yuan.webp', 'opts': ['近', '高', '远', '贵'], 'ans': 2, 'fb': '远  yuǎn · xa'},
    {'m': 'tuần', 'opts': ['天', '月', '年', '周'], 'ans': 3, 'fb': '周  zhōu · tuần'},
    {'m': 'bên cạnh', 'opts': ['左边', '旁边', '外边', '里边'], 'ans': 1, 'fb': '旁边  pángbiān · bên cạnh'},
    {'m': 'như thế này', 'opts': ['这样', '什么', '怎么', '那儿'], 'ans': 0, 'fb': '这样  zhèyàng · như thế này'},
    {'img': 'content/hsk-2/media/8/h-shoubiao.webp', 'opts': ['手机', '书包', '手表', '礼物'], 'ans': 2, 'fb': '手表  shǒubiǎo · đồng hồ đeo tay (Bài 8)'},
 ],
 'qieshuiguo': [
    {'prompt': '我家＿＿学校很近。', 'fruits': [{'t': '从', 'f': 'cam'}, {'t': '离', 'f': 'tao'}, {'t': '往', 'f': 'kiwi'}, {'t': '到', 'f': 'chuoi'}], 'ans': 1, 'fb': '我家离学校很近。'},
    {'prompt': '我没有哥哥＿＿高。', 'fruits': [{'t': '很', 'f': 'dao'}, {'t': '非常', 'f': 'duahau'}, {'t': '太', 'f': 'cam'}, {'t': '那么', 'f': 'tao'}], 'ans': 3, 'fb': '我没有哥哥那么高。'},
    {'prompt': '他跑步＿＿一个小时。', 'fruits': [{'t': '跑了', 'f': 'kiwi'}, {'t': '跑得', 'f': 'chuoi'}, {'t': '了跑', 'f': 'dao'}, {'t': '跑过', 'f': 'duahau'}], 'ans': 0, 'fb': '他跑步跑了一个小时。'},
    {'prompt': '我的手机＿＿了，不能打电话。', 'fruits': [{'t': '高', 'f': 'tao'}, {'t': '近', 'f': 'cam'}, {'t': '坏', 'f': 'kiwi'}, {'t': '周', 'f': 'dao'}], 'ans': 2, 'fb': '我的手机坏了，不能打电话。'},
    {'prompt': '现在离下班＿＿十分钟。', 'fruits': [{'t': '还是', 'f': 'duahau'}, {'t': '还有', 'f': 'chuoi'}, {'t': '虽然', 'f': 'tao'}, {'t': '那么', 'f': 'cam'}], 'ans': 1, 'fb': '现在离下班还有十分钟。'},
    {'prompt': '这个比那个＿＿便宜。', 'fruits': [{'t': '很', 'f': 'kiwi'}, {'t': '真', 'f': 'dao'}, {'t': '太', 'f': 'duahau'}, {'t': '更', 'f': 'chuoi'}], 'ans': 3, 'fb': '这个比那个更便宜。(Bài 8: 比)'},
    {'prompt': '下＿＿我们去旅游吧。', 'fruits': [{'t': '周', 'f': 'cam'}, {'t': '天', 'f': 'tao'}, {'t': '年', 'f': 'kiwi'}, {'t': '号', 'f': 'dao'}], 'ans': 0, 'fb': '下周我们去旅游吧。'},
    {'prompt': '他游泳游＿＿很快。', 'fruits': [{'t': '的', 'f': 'chuoi'}, {'t': '地', 'f': 'duahau'}, {'t': '得', 'f': 'cam'}, {'t': '了', 'f': 'tao'}], 'ans': 2, 'fb': '他游泳游得很快。(Bài 7: 得)'},
 ],
 'guoqiao': [
    {'tiles': ['咖啡店', '离这儿', '有点儿', '远'], 'p': 'Kāfēidiàn lí zhèr yǒudiǎnr yuǎn.', 'vi': 'Quán cà phê cách đây hơi xa.'},
    {'tiles': ['弟弟', '没有我', '那么', '高'], 'p': 'Dìdi méiyǒu wǒ nàme gāo.', 'vi': 'Em trai không cao bằng tôi.'},
    {'tiles': ['我们', '学了', '两年', '汉语'], 'p': 'Wǒmen xuéle liǎng nián Hànyǔ.', 'vi': 'Chúng tôi đã học tiếng Hán hai năm.'},
    {'tiles': ['我', '每天', '走路', '去学校'], 'p': 'Wǒ měi tiān zǒu lù qù xuéxiào.', 'vi': 'Mỗi ngày tôi đi bộ đến trường.'},
    {'tiles': ['虽然', '很累', '但是', '很快乐'], 'p': 'Suīrán hěn lèi, dànshì hěn kuàilè.', 'vi': 'Tuy rất mệt nhưng rất vui. (Bài 8)'},
 ],
}


def quet(o, path=''):
    if isinstance(o, dict): [quet(v, path + '.' + k) for k, v in o.items() if k not in ('img', 'a') or k == 'a' and 'hopqua' in path]
    elif isinstance(o, list): [quet(v, path) for v in o]
    elif isinstance(o, str):
        b = kiem(o, 9, None)
        if b: print('!! từ bài sau:', path, o, b)
quet({k: d[k] for k in ('camNang', 'loiDai')})
for q in d['loiDai']['kantu'] + d['loiDai']['onTap']['hopqua']:
    if q.get('img'): assert os.path.exists(ROOT + q['img']), q['img']
if os.path.exists(C + '9.json'):
    old = json.load(open(C + '9.json', encoding='utf-8'))
    if 'homework' in old: d['homework'] = old['homework']  # BTVN do btvn_hsk2_bai9.py ghi
json.dump(d, open(C + '9.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['9'] = {'title': d['title'], 'file': '9.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('9.json + index.json xong')
