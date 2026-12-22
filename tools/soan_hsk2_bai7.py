#!/usr/bin/env python3
"""HSK 2 · Bài 7 (他篮球打得很好): ghi content/hsk-2/7.json (vocab có âm sách, Cẩm Nang, Lôi Đài) và thêm Bài 7 vào index.json.
Lôi Đài: 复习 = hộp quà 4 câu ôn Bài 4–6 (games.js tự thêm 4 hộp đặc biệt → 8 hộp); 新课 = kantu/qieshuiguo/guoqiao, trộn cả câu Bài 5–6.
Chạy: python3 tools/soan_hsk2_bai7.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk2 import kiem
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
M = 'media/7/'; MC = 'content/hsk-2/media/7/'; M6 = 'content/hsk-2/media/6/'

W = [('从', 'cóng', 'từ', 'cong', '他昨天从北京回来了。'),
     ('往', 'wǎng', 'hướng tới, về phía', 'wang', '往前走，学校就在前边。'),
     ('跑', 'pǎo', 'chạy', 'pao', '孩子们高兴地往外跑。'),
     ('打', 'dǎ', 'đánh, chơi (thể thao)', 'da', '我很喜欢打篮球。'),
     ('篮球', 'lánqiú', 'bóng rổ', 'lanqiu', '我们一起去打篮球吧！'),
     ('运动', 'yùndòng', 'thể thao, vận động', 'yundong', '你喜欢什么运动？'),
     ('踢', 'tī', 'đá', 'ti', '我还喜欢踢足球。'),
     ('足球', 'zúqiú', 'bóng đá', 'zuqiu', '弟弟每个星期天都踢足球。'),
     ('球', 'qiú', 'quả bóng', 'qiu', '这个球是谁的？'),
     ('得', 'de', 'trợ từ nối động từ với bổ ngữ', 'de', '哥哥跑得很快。'),
     ('跑步', 'pǎo bù', 'chạy bộ', 'paobu', '我每天早上都在学校跑步。'),
     ('游泳', 'yóu yǒng', 'bơi, bơi lội', 'youyong', '今天很热，我想去游泳。'),
     ('游', 'yóu', 'bơi', 'you', '小鱼在水里游。'),
     ('爱好', 'àihào', 'sở thích', 'aihao', '我的爱好是旅游。'),
     ('开始', 'kāishǐ', 'bắt đầu', 'kaishi', '从今天开始，我要学游泳。')]

d = {'lesson': '7', 'title': '他篮球打得很好 · Bạn ấy chơi bóng rổ rất hay',
     'giangDuong': {'source': '《新HSK教程2》第7课.pptx', 'slides': 'slides-7.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Câu rút gọn “一……就……”: vừa… đã… / hễ… là…', 'ex': [['你怎么一下课就往外跑？', 'Sao vừa tan học bạn đã chạy ra ngoài vậy?'], ['我一到家，妈妈就打来电话了。', 'Tôi vừa về đến nhà thì mẹ gọi điện đến.']],
   'q': '“Hễ có thời gian là tôi đi chơi bóng rổ.” nói thế nào?', 'a': '我一有时间就去打篮球。'},
  {'t': 'Bổ ngữ trạng thái (1): V + 得 + (很 / 不) + tính từ', 'ex': [['我踢得还可以。', 'Mình đá cũng tàm tạm.'], ['白家月跑得不快。', 'Bạch Gia Nguyệt chạy không nhanh.']],
   'q': 'Phủ định của 他跑得很快 là gì?', 'a': '他跑得不快。 (不 đứng trước tính từ, không nói 他不跑得快)'},
  {'t': 'Bổ ngữ trạng thái (2): động từ có tân ngữ', 'ex': [['我游泳游得不快。', 'Mình bơi không nhanh.'], ['你篮球打得怎么样？', 'Bạn chơi bóng rổ thế nào?']],
   'q': 'Sửa câu: 他打篮球得很好。', 'a': '他打篮球打得很好。/ 他篮球打得很好。 (得 đứng ngay sau động từ)'}],
 'keys': ['一……就……', '踢得还可以 · 跑得不快', '游泳游得很快 · 篮球打得很好', '打篮球 (tay) · 踢足球 (chân)', '从……开始 · 往前走']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'dich', 'q': 'Cả nhà vui vẻ đón sinh nhật cùng tôi.', 'a': '一家人高高兴兴地跟我一起过生日。', 'ap': 'Yì jiā rén gāogāoxìngxìng de gēn wǒ yìqǐ guò shēngrì. (Bài 6)'},
    {'k': 'sua', 'q': '上课了，你们快进来教室吧。', 'a': '上课了，你们快进教室来吧。', 'ap': 'Tân ngữ chỉ nơi chốn đặt trước 来. (Bài 5)'},
    {'k': 'hinh', 'img': M6 + 'mt-2.webp', 'q': 'Nhìn hình, nói một câu có “什么的”.', 'a': '桌子上有电脑、杯子什么的。', 'ap': 'Zhuōzi shang yǒu diànnǎo、bēizi shénmede. (Bài 6)'},
    {'k': 'hoidap', 'q': '因为没穿过，所以想试试。', 'p': 'Yīnwèi méi chuānguo, suǒyǐ xiǎng shìshi.', 'a': '你为什么想试这件衣服？', 'ap': 'Đặt câu hỏi cho câu trả lời này. (Bài 4)'},
 ]},
 'kantu': [
    {'img': MC + 'ws-zuqiu.webp', 'opts': ['篮球', '足球', '运动', '爱好'], 'ans': 1, 'fb': '足球  zúqiú · bóng đá'},
    {'img': MC + 'h-youyong.webp', 'opts': ['跑步', '踢球', '游泳', '打车'], 'ans': 2, 'fb': '游泳  yóuyǒng · bơi'},
    {'img': MC + 'h-lanqiu.webp', 'opts': ['篮球', '足球', '礼物', '蛋糕'], 'ans': 0, 'fb': '篮球  lánqiú · bóng rổ'},
    {'img': MC + 'h-paobu.webp', 'opts': ['游泳', '打球', '睡觉', '跑步'], 'ans': 3, 'fb': '跑步  pǎobù · chạy bộ'},
    {'img': MC + 'h-ti.webp', 'opts': ['打', '踢', '游', '往'], 'ans': 1, 'fb': '踢  tī · đá'},
    {'img': MC + 'h-kaishi.webp', 'opts': ['开始', '打开', '爱好', '准备'], 'ans': 0, 'fb': '开始  kāishǐ · bắt đầu'},
    {'m': 'sở thích', 'opts': ['运动', '喜欢', '爱好', '快乐'], 'ans': 2, 'fb': '爱好  àihào · sở thích'},
    {'m': 'về phía, hướng tới', 'opts': ['从', '跟', '在', '往'], 'ans': 3, 'fb': '往  wǎng · về phía'},
    {'m': 'từ (nơi chốn, thời gian)', 'opts': ['从', '往', '到', '就'], 'ans': 0, 'fb': '从  cóng · từ'},
    {'img': M6 + 'h-huabi.webp', 'opts': ['篮球', '画笔', '书包', '礼物'], 'ans': 1, 'fb': '画笔  huàbǐ · bút vẽ (Bài 6)'},
    {'img': 'content/hsk-2/media/5/h-liwu.webp', 'opts': ['蛋糕', '奶茶', '礼物', '足球'], 'ans': 2, 'fb': '礼物  lǐwù · quà (Bài 5)'},
 ],
 'qieshuiguo': [
    {'prompt': '你怎么＿＿下课就往外跑？', 'fruits': [{'t': '也', 'f': 'cam'}, {'t': '一', 'f': 'tao'}, {'t': '都', 'f': 'kiwi'}, {'t': '还', 'f': 'chuoi'}], 'ans': 1, 'fb': '你怎么一下课就往外跑？'},
    {'prompt': '他跑＿＿很快。', 'fruits': [{'t': '的', 'f': 'dao'}, {'t': '地', 'f': 'duahau'}, {'t': '得', 'f': 'cam'}, {'t': '了', 'f': 'tao'}], 'ans': 2, 'fb': '他跑得很快。'},
    {'prompt': '我们下课后去＿＿篮球吧。', 'fruits': [{'t': '打', 'f': 'kiwi'}, {'t': '踢', 'f': 'chuoi'}, {'t': '跑', 'f': 'dao'}, {'t': '游', 'f': 'duahau'}], 'ans': 0, 'fb': '我们下课后去打篮球吧。'},
    {'prompt': '安妮昨天＿＿北京回来了。', 'fruits': [{'t': '往', 'f': 'tao'}, {'t': '跟', 'f': 'cam'}, {'t': '给', 'f': 'kiwi'}, {'t': '从', 'f': 'dao'}], 'ans': 3, 'fb': '安妮昨天从北京回来了。'},
    {'prompt': '我游泳＿＿不快。', 'fruits': [{'t': '得', 'f': 'duahau'}, {'t': '游得', 'f': 'chuoi'}, {'t': '游', 'f': 'tao'}, {'t': '泳得', 'f': 'cam'}], 'ans': 1, 'fb': '我游泳游得不快。'},
    {'prompt': '孩子们高高兴兴＿＿去踢球了。', 'fruits': [{'t': '的', 'f': 'kiwi'}, {'t': '得', 'f': 'dao'}, {'t': '地', 'f': 'duahau'}, {'t': '了', 'f': 'chuoi'}], 'ans': 2, 'fb': '孩子们高高兴兴地去踢球了。(Bài 6: 地)'},
    {'prompt': '我一到星期天＿＿跟朋友去踢球。', 'fruits': [{'t': '就', 'f': 'cam'}, {'t': '都', 'f': 'tao'}, {'t': '还', 'f': 'kiwi'}, {'t': '也', 'f': 'dao'}], 'ans': 0, 'fb': '我一到星期天就跟朋友去踢球。'},
    {'prompt': '＿＿八点了，快起床吧！', 'fruits': [{'t': '也', 'f': 'chuoi'}, {'t': '从', 'f': 'duahau'}, {'t': '往', 'f': 'cam'}, {'t': '都', 'f': 'tao'}], 'ans': 3, 'fb': '都八点了，快起床吧！(Bài 5: 都……了)'},
 ],
 'guoqiao': [
    {'tiles': ['他', '篮球', '打得', '很好'], 'p': 'Tā lánqiú dǎ de hěn hǎo.', 'vi': 'Bạn ấy chơi bóng rổ rất hay.'},
    {'tiles': ['我', '一下课', '就', '回家'], 'p': 'Wǒ yí xiàkè jiù huí jiā.', 'vi': 'Tôi vừa tan học là về nhà.'},
    {'tiles': ['她', '跑步', '跑得', '不快'], 'p': 'Tā pǎobù pǎo de bú kuài.', 'vi': 'Cô ấy chạy bộ không nhanh.'},
    {'tiles': ['我的', '爱好', '是', '运动'], 'p': 'Wǒ de àihào shì yùndòng.', 'vi': 'Sở thích của tôi là thể thao.'},
    {'tiles': ['你', '快', '下来', '吧'], 'p': 'Nǐ kuài xiàlai ba.', 'vi': 'Bạn mau xuống đây đi. (Bài 5)'},
 ],
}


def quet(o, path=''):
    if isinstance(o, dict): [quet(v, path + '.' + k) for k, v in o.items() if k not in ('img', 'a') or k == 'a' and 'hopqua' in path]
    elif isinstance(o, list): [quet(v, path) for v in o]
    elif isinstance(o, str):
        b = kiem(o, 7, None)
        if b: print('!! từ bài sau:', path, o, b)
quet({k: d[k] for k in ('camNang', 'loiDai')})
for q in d['loiDai']['kantu'] + d['loiDai']['onTap']['hopqua']:
    if q.get('img'): assert os.path.exists(ROOT + q['img']), q['img']
if os.path.exists(C + '7.json'):
    old = json.load(open(C + '7.json', encoding='utf-8'))
    if 'homework' in old: d['homework'] = old['homework']  # BTVN do btvn_hsk2_bai7.py ghi
json.dump(d, open(C + '7.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['7'] = {'title': d['title'], 'file': '7.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('7.json + index.json xong')
