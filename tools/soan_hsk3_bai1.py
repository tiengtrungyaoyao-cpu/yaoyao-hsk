#!/usr/bin/env python3
"""HSK 3 · Bài 1: ghi content/hsk-3/1.json (vocab âm sách, Cẩm Nang, Lôi Đài) + index.json. BTVN: chờ SBT (cô hoãn 23/12/2026).
Lôi Đài 复习 = 4 câu ôn HSK 2 (games.js thêm 4 hộp đặc biệt). Chạy: python3 tools/soan_hsk3_bai1.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tu_hsk3 import kiem
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-3/'; M = 'media/1/'; MC = 'content/hsk-3/media/1/'
W = [('以为', 'yǐwéi', 'tưởng là', 'yiwei', '我以为你今天不来。'), ('像', 'xiàng', 'giống', 'xiang', '她很像她妈妈。'), ('长', 'zhǎng', 'lớn lên, trông (như)', 'zhang', '弟弟长得很像爸爸。'),
 ('身高', 'shēngāo', 'chiều cao (người)', 'shengao', '你的身高是多少？'), ('米', 'mǐ', 'mét', 'mi', '我哥哥身高一米八。'), ('瘦', 'shòu', 'gầy', 'shou', '她比姐姐瘦一点儿。'), ('接', 'jiē', 'đón', 'jie', '我去机场接朋友。'),
 ('行李', 'xíngli', 'hành lý', 'xingli', '你的行李真多！'), ('丢', 'diū', 'mất, làm mất', 'diu', '我的手机丢了。'), ('箱子', 'xiāngzi', 'vali, thùng, hòm', 'xiangzi', '这个箱子里有什么？'), ('号码', 'hàomǎ', 'số (điện thoại…)', 'haoma', '你的电话号码是多少？'),
 ('好像', 'hǎoxiàng', 'hình như', 'haoxiang', '他好像不在家。'), ('重要', 'zhòngyào', 'quan trọng', 'zhongyao', '这件事很重要。'), ('着急', 'zháojí', 'sốt ruột, lo lắng', 'zhaoji', '别着急，我们还有时间。'), ('护照', 'hùzhào', 'hộ chiếu', 'huzhao', '我的护照在箱子里。'), ('服务台', 'fúwùtái', 'quầy dịch vụ', 'fuwutai', '我们去服务台问问吧。'),
 ('应该', 'yīnggāi', 'nên; chắc là', 'yinggai', '你太累了，应该休息一下。'), ('站', 'zhàn', 'đứng', 'zhan', '他站在门口等朋友。'), ('中间', 'zhōngjiān', 'ở giữa', 'zhongjian', '中间的那个人是我哥哥。'), ('短', 'duǎn', 'ngắn', 'duan', '这条裤子太短了。'), ('头发', 'tóufa', 'tóc', 'toufa', '她的头发很长。'), ('年轻', 'niánqīng', 'trẻ', 'nianqing', '我们的老师很年轻。'),
 ('发现', 'fāxiàn', 'phát hiện, nhận ra', 'faxian', '我发现他很喜欢运动。'), ('不见', 'bújiàn', 'biến mất, không thấy', 'bujian', '护照怎么不见了？'), ('带', 'dài', 'mang theo; dẫn, đưa', 'dai', '你带护照了吗？'), ('帮助', 'bāngzhù', 'giúp đỡ; sự giúp đỡ', 'bangzhu', '谢谢你的帮助！'), ('照片', 'zhàopiàn', 'ảnh', 'zhaopian', '这是我们家人的照片。')]
d = {'lesson': '1', 'title': '我们去机场接你们 · Chúng tôi ra sân bay đón các bạn',
     'giangDuong': {'source': '新HSK教程 3 · Bài 1', 'slides': 'slides-1.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {'vocab': [[h, p, m, ex] for h, p, m, _, ex in W], 'gram': [
  {'t': '看上去 / 看起来 + tính từ: trông có vẻ…', 'ex': [['他们看上去有点儿像。', 'Họ trông hơi giống nhau.'], ['这些菜看起来都很好吃。', 'Mấy món này trông đều rất ngon.']],
   'q': '“Bạn trông rất mệt.” nói thế nào?', 'a': '你看起来很累。/ 你看上去很累。'},
  {'t': 'Đại từ nghi vấn không dùng để hỏi (1): 哪儿、什么、谁、哪', 'ex': [['我好像在哪儿看到过这个箱子。', 'Hình như tôi đã thấy cái vali này ở đâu đó.'], ['你吃点儿什么再走吧。', 'Bạn ăn chút gì rồi hãy đi.']],
   'q': '“Mình tìm ai đó hỏi đi.” nói thế nào?', 'a': '我们找谁问一下吧。(谁 = ai đó, câu không có dấu hỏi)'},
  {'t': 'Nhiều định ngữ: thời gian / nơi chốn → động tác / trạng thái → đặc điểm + danh từ', 'ex': [['李文是那个穿着黑衣服的短头发的年轻人吗？', 'Lý Văn có phải cậu thanh niên tóc ngắn mặc áo đen kia không?'], ['我那件新买的白色的衣服在哪儿？', 'Cái áo trắng mới mua của tôi ở đâu?']],
   'q': 'Sắp xếp: 白色的 / 新买的 / 我 / 衣服 / 那件', 'a': '我那件新买的白色的衣服'}],
 'keys': ['长 zhǎng (lớn lên) ⟷ 长 cháng (dài)', '像 (giống) ⟷ 好像 (hình như)', '身高有一米八 · 比他高', '去机场接人 · 接电话', '帮助他 ✓ · 帮忙他 ✗']}
def ct(q, opts, a, fb):
    F = ['cam', 'tao', 'kiwi', 'chuoi', 'dao', 'duahau']; k = len(q)
    return {'prompt': q, 'fruits': [{'t': t, 'f': F[(k + j) % 6]} for j, t in enumerate(opts)], 'ans': a, 'fb': fb}
def kt(img, opts, a, fb): return {('img' if img.endswith('.webp') else 'm'): (MC + img if img.endswith('.webp') else img), 'opts': opts, 'ans': a, 'fb': fb}
d['loiDai'] = {'onTap': {'hopqua': [
    {'k': 'dich', 'q': 'Tuy trời rất lạnh nhưng anh ấy vẫn đi chạy bộ.', 'a': '虽然天气很冷，但是他还去跑步。', 'ap': 'Suīrán tiānqì hěn lěng, dànshì tā hái qù pǎobù. (虽然……但是……)'},
    {'k': 'sua', 'q': '我游泳得不快。', 'a': '我游泳游得不快。', 'ap': '游泳 là từ li hợp: lặp lại động từ 游 rồi mới + 得.'},
    {'k': 'hinh', 'img': MC + 'h-duan.webp', 'q': 'Nhìn hình, so sánh hai cây bút, dùng 比.', 'a': '左边的笔比右边的长。', 'ap': 'Zuǒbian de bǐ bǐ yòubian de cháng.'},
    {'k': 'hoidap', 'q': '我去过两次北京。', 'p': 'Wǒ qùguo liǎng cì Běijīng.', 'a': '你去过几次北京？', 'ap': 'Đặt câu hỏi cho câu trả lời này.'}]},
 'kantu': [kt('ws-huzhao.webp', ['照片', '护照', '机票', '号码'], 1, '护照  hùzhào · hộ chiếu'), kt('ws-xinglixiang.webp', ['行李箱', '服务台', '书包', '衣服'], 0, '行李箱  xínglixiāng · vali'),
    kt('ws-toufa.webp', ['眼睛', '身高', '头发', '年轻'], 2, '头发  tóufa · tóc'), kt('h-fuwutai.webp', ['商场', '教室', '酒店', '服务台'], 3, '服务台  fúwùtái · quầy dịch vụ'),
    kt('ws-jieren.webp', ['接人', '送人', '找人', '等车'], 0, '接人  jiē rén · đón người'), kt('h-duan.webp', ['重要', '年轻', '短', '瘦'], 2, '短  duǎn · ngắn (cây bút bên phải)'),
    kt('h-zhongjian.webp', ['旁边', '中间', '后面', '前面'], 1, '中间  zhōngjiān · ở giữa'), kt('sốt ruột, lo lắng', ['高兴', '重要', '舒服', '着急'], 3, '着急  zháojí · sốt ruột'),
    kt('tưởng là', ['以为', '发现', '好像', '应该'], 0, '以为  yǐwéi · tưởng là'), kt('hình như', ['像', '应该', '好像', '看见'], 2, '好像  hǎoxiàng · hình như'),
    kt('phát hiện', ['不见', '发现', '开始', '帮助'], 1, '发现  fāxiàn · phát hiện')],
 'qieshuiguo': [ct('你＿＿很累，休息一下吧。', ['以为', '看起来', '发现', '帮助'], 1, '你看起来很累，休息一下吧。'), ct('他＿＿有一米八。', ['头发', '号码', '身高', '年轻'], 2, '他身高有一米八。'),
    ct('我＿＿你是中国人呢！', ['以为', '好像', '应该', '带'], 0, '我以为你是中国人呢！'), ct('我的护照怎么＿＿了？', ['帮助', '接', '站', '不见'], 3, '我的护照怎么不见了？'),
    ct('我们找＿＿问一下吧。', ['哪儿', '谁', '什么', '哪天'], 1, '我们找谁问一下吧。(谁 = ai đó)'), ct('那个短头发＿＿年轻人是李文。', ['的', '得', '地', '了'], 0, '那个短头发的年轻人是李文。'),
    ct('飞机早就到了，他们＿＿快出来了。', ['以为', '像', '重要', '应该'], 3, '他们应该快出来了。(chắc là)'), ct('弟弟长＿＿很像爸爸。', ['的', '地', '得', '着'], 2, '弟弟长得很像爸爸。(HSK 2: V + 得)')],
 'guoqiao': [{'tiles': ['我', '去机场', '接', '朋友'], 'p': 'Wǒ qù jīchǎng jiē péngyou.', 'vi': 'Tôi ra sân bay đón bạn.'}, {'tiles': ['她', '看起来', '很', '年轻'], 'p': 'Tā kàn qǐlai hěn niánqīng.', 'vi': 'Cô ấy trông rất trẻ.'},
    {'tiles': ['我好像', '在哪儿', '见过', '你'], 'p': 'Wǒ hǎoxiàng zài nǎr jiànguo nǐ.', 'vi': 'Hình như tôi đã gặp bạn ở đâu đó.'}, {'tiles': ['那个', '短头发的', '人', '是李文'], 'p': 'Nàge duǎn tóufa de rén shì Lǐ Wén.', 'vi': 'Người tóc ngắn kia là Lý Văn.'},
    {'tiles': ['我的', '行李箱', '不见', '了'], 'p': 'Wǒ de xínglixiāng bújiàn le.', 'vi': 'Vali của tôi biến mất rồi.'}]}

def quet(o):
    if isinstance(o, dict): [quet(v) for k, v in o.items() if k != 'img']
    elif isinstance(o, list): [quet(v) for v in o]
    elif isinstance(o, str) and kiem(o, 1, None): print('!! vượt từ:', o, kiem(o, 1, None))
quet({k: d[k] for k in ('camNang', 'loiDai')})
for q in d['loiDai']['kantu'] + d['loiDai']['onTap']['hopqua']:
    if q.get('img'): assert os.path.exists(ROOT + q['img']), q['img']
for v in d['vocab']: assert os.path.exists(C + v['a']), v['a']
if os.path.exists(C + '1.json'):
    old = json.load(open(C + '1.json'))
    if 'homework' in old: d['homework'] = old['homework']
json.dump(d, open(C + '1.json', 'w'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json')); idx['lessons']['1'] = {'title': d['title'], 'file': '1.json'}
json.dump(idx, open(C + 'index.json', 'w'), ensure_ascii=False, indent=1); print('1.json + index.json xong')
