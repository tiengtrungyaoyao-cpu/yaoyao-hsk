#!/usr/bin/env python3
"""HSK 2 · Bài 6 (小雪，生日快乐！): ghi content/hsk-2/6.json (vocab có âm sách, Cẩm Nang, Lôi Đài) và thêm Bài 6 vào index.json.
Lôi Đài (cô chốt 15/12/2026): 复习 = hộp quà ôn Bài 5 (mỗi hộp một dạng nhiệm vụ, chỉ từ đã học tới Bài 5, ở loiDai.onTap);
新课 = dữ liệu cho các trò bài mới (看图选词, 切水果, 过桥) — games.js tự chọn 2 trò theo seqPlan, Du Nghệ Uyển lấy 4 trò khác.
Chạy: python3 tools/soan_hsk2_bai6.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
M = 'media/6/'; MC = 'content/hsk-2/media/6/'

W = [('生日', 'shēngrì', 'sinh nhật', 'shengri', '爸爸给小雪买了个生日礼物。'),
     ('忘', 'wàng', 'quên', 'wang', '小明的生日是什么时候？我忘了。'),
     ('画', 'huà', 'vẽ; tranh', 'hua', '我喜欢画画。'),
     ('画笔', 'huàbǐ', 'bút màu, bút vẽ', 'huabi', '谢谢你送我画笔。'),
     ('蛋糕', 'dàngāo', 'bánh kem', 'dangao', '我喜欢吃蛋糕。'),
     ('快乐', 'kuàilè', 'vui vẻ', 'kuaile', '生日快乐！'),
     ('打开', 'dǎkāi', 'mở ra, bóc ra', 'dakai', '打开看看，你喜欢这个礼物吗？'),
     ('长', 'cháng', 'dài', 'chang', '这条裤子太长了，他不能穿。'),
     ('鱼', 'yú', 'cá', 'yu', '哥哥非常喜欢吃鱼。'),
     ('肉', 'ròu', 'thịt', 'rou', '我喜欢吃肉。'),
     ('过', 'guò', 'trải qua, đón (sinh nhật)', 'guo', '我很喜欢过生日。'),
     ('地', 'de', 'trợ từ kết cấu (tính từ + 地 + động từ)', 'de', '孩子们高兴地说：“谢谢！”'),
     ('床', 'chuáng', 'giường', 'chuang', '我家的床很大。'),
     ('舒服', 'shūfu', 'thoải mái, dễ chịu', 'shufu', '这张床很舒服。')]

d = {'lesson': '6', 'title': '小雪，生日快乐！ · Chúc mừng sinh nhật Tiểu Tuyết!',
     'giangDuong': {'source': '_新HSK教程2_第6课.pptx', 'slides': 'slides-6.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Tính từ lặp lại: A → AA, AB → AABB', 'ex': [['我再给她买个大大的生日蛋糕。', 'Anh mua thêm cho con chiếc bánh sinh nhật thật to.'],
                                                  ['他每天都高高兴兴的。', 'Ngày nào anh ấy cũng vui vẻ.']],
   'q': 'Lặp lại tính từ 舒服 thế nào?', 'a': '舒舒服服 (AB → AABB), ví dụ: 舒舒服服地睡一觉。'},
  {'t': 'Cụm từ cố định “……什么的” (… vân vân)', 'ex': [['还有鱼啊肉啊什么的。', 'Còn có cá, thịt…'],
                                                     ['桌子上有电脑、杯子、书什么的。', 'Trên bàn có máy tính, cốc, sách…']],
   'q': '“什么的” đặt ở đâu trong câu?', 'a': 'Đặt sau chuỗi liệt kê: A、B、C + 什么的.'},
  {'t': 'Trợ từ kết cấu “地”: tính từ + 地 + động từ', 'ex': [['过生日要高高兴兴地玩。', 'Sinh nhật phải vui vẻ đi chơi.'],
                                                         ['孩子们早早地就上床了。', 'Bọn trẻ lên giường từ sớm.']],
   'q': '“Anh ấy vui vẻ nói” nói thế nào?', 'a': '他高兴地说。 (高兴 + 地 + 说)'}],
 'keys': ['生日快乐！', '大大的 · 高高兴兴', '……什么的', '高兴地玩']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'hoi', 'q': '你第一次去朋友家，给他们准备了什么礼物？', 'p': 'Nǐ dì-yī cì qù péngyou jiā, gěi tāmen zhǔnbèi le shénme lǐwù?', 'a': '我给他们准备了……', 'ap': 'Wǒ gěi tāmen zhǔnbèi le……'},
    {'k': 'dich', 'q': 'Bạn xuống đi, mình đợi bạn ở dưới.', 'a': '你下来吧，我在下面等你。', 'ap': 'Nǐ xiàlai ba, wǒ zài xiàmian děng nǐ.'},
    {'k': 'doc', 'q': '爷爷、奶奶，这是我们给您准备的礼物。', 'a': 'Yéye、nǎinai, zhè shì wǒmen gěi nín zhǔnbèi de lǐwù.', 'ap': 'Ông bà ơi, đây là quà chúng cháu chuẩn bị cho ông bà.'},
    {'k': 'chon', 'q': '你快上___吧，我等你。（người nói ở trên）', 'opts': ['来', '去', '下'], 'a': 'A 来 → 你快上来吧。'},
    {'k': 'xep', 'tiles': ['了', '都', '十二点', '睡觉吧', '你快'], 'q': 'Xếp các thẻ thành câu.', 'a': '都十二点了，你快睡觉吧。', 'ap': 'Dōu shí\'èr diǎn le, nǐ kuài shuìjiào ba.'},
    {'k': 'sua', 'q': '我们回去家吧。', 'a': '我们回家去吧。', 'ap': 'Tân ngữ chỉ nơi chốn đặt trước 来/去.'},
    {'k': 'hoidap', 'q': '奶茶是爷爷买的。', 'p': 'Nǎichá shì yéye mǎi de.', 'a': '奶茶是谁买的？', 'ap': 'Nǎichá shì shéi mǎi de?'},
    {'k': 'hinh', 'img': 'content/hsk-2/media/6/nhom-k2.webp', 'q': 'Nhìn hình: cả nhà đang làm gì? Nói một câu có 礼物.', 'a': '爸爸、妈妈送小雪礼物。', 'ap': 'Bàba、māma sòng Xiǎoxuě lǐwù.'},
    {'k': 'datcau', 'q': '一会儿', 'p': 'yíhuìr', 'a': '我一会儿就下去。', 'ap': 'Wǒ yíhuìr jiù xiàqu.'},
 ]},
 'kantu': [
    {'img': MC + 'h-dangao.webp', 'opts': ['蛋糕', '面条儿', '肉', '鱼'], 'ans': 0, 'fb': '蛋糕  dàngāo · bánh kem'},
    {'img': MC + 'h-huabi.webp', 'opts': ['画', '画笔', '床', '礼物'], 'ans': 1, 'fb': '画笔  huàbǐ · bút vẽ'},
    {'img': MC + 'h-yu.webp', 'opts': ['肉', '狗', '鱼', '猫'], 'ans': 2, 'fb': '鱼  yú · cá'},
    {'img': MC + 'h-chuang.webp', 'opts': ['桌子', '电脑', '房间', '床'], 'ans': 3, 'fb': '床  chuáng · giường'},
    {'img': MC + 'h-rou.webp', 'opts': ['肉', '鱼', '蛋糕', '苹果'], 'ans': 0, 'fb': '肉  ròu · thịt'},
    {'img': MC + 'h-dakai.webp', 'opts': ['画画', '打开', '准备', '快乐'], 'ans': 1, 'fb': '打开  dǎkāi · mở ra'},
    {'m': 'quên', 'opts': ['过', '快乐', '忘', '画'], 'ans': 2, 'fb': '忘  wàng · quên'},
    {'m': 'thoải mái, dễ chịu', 'opts': ['快乐', '长', '生日', '舒服'], 'ans': 3, 'fb': '舒服  shūfu · thoải mái'},
    {'m': 'dài', 'opts': ['长', '大', '快', '多'], 'ans': 0, 'fb': '长  cháng · dài'},
 ],
 'qieshuiguo': [
    {'prompt': '小雪，生日＿＿！', 'fruits': [{'t': '舒服', 'f': 'cam'}, {'t': '快乐', 'f': 'tao'}, {'t': '打开', 'f': 'kiwi'}, {'t': '忘', 'f': 'chuoi'}], 'ans': 1, 'fb': '小雪，生日快乐！'},
    {'prompt': '你不说，我还真＿＿了。', 'fruits': [{'t': '画', 'f': 'dao'}, {'t': '过', 'f': 'duahau'}, {'t': '忘', 'f': 'cam'}, {'t': '长', 'f': 'tao'}], 'ans': 2, 'fb': '你不说，我还真忘了。'},
    {'prompt': '你＿＿看看喜欢不喜欢。', 'fruits': [{'t': '打开', 'f': 'kiwi'}, {'t': '快乐', 'f': 'chuoi'}, {'t': '舒服', 'f': 'dao'}, {'t': '准备', 'f': 'duahau'}], 'ans': 0, 'fb': '你打开看看喜欢不喜欢。'},
    {'prompt': '还有鱼啊肉啊＿＿。', 'fruits': [{'t': '什么', 'f': 'tao'}, {'t': '的', 'f': 'cam'}, {'t': '吧', 'f': 'kiwi'}, {'t': '什么的', 'f': 'dao'}], 'ans': 3, 'fb': '还有鱼啊肉啊什么的。'},
    {'prompt': '还要高高兴兴＿＿玩。', 'fruits': [{'t': '的', 'f': 'duahau'}, {'t': '地', 'f': 'chuoi'}, {'t': '们', 'f': 'tao'}, {'t': '了', 'f': 'cam'}], 'ans': 1, 'fb': '还要高高兴兴地玩。'},
    {'prompt': '我们一起给小雪＿＿生日。', 'fruits': [{'t': '打开', 'f': 'kiwi'}, {'t': '忘', 'f': 'dao'}, {'t': '过', 'f': 'duahau'}, {'t': '画', 'f': 'chuoi'}], 'ans': 2, 'fb': '我们一起给小雪过生日。'},
    {'prompt': '他们说要＿＿地睡一觉。', 'fruits': [{'t': '舒舒服服', 'f': 'cam'}, {'t': '快乐', 'f': 'tao'}, {'t': '长长', 'f': 'kiwi'}, {'t': '大大', 'f': 'dao'}], 'ans': 0, 'fb': '他们说要舒舒服服地睡一觉。'},
    {'prompt': '她喜欢画画，你觉得＿＿怎么样？', 'fruits': [{'t': '床', 'f': 'chuoi'}, {'t': '鱼', 'f': 'duahau'}, {'t': '肉', 'f': 'cam'}, {'t': '画笔', 'f': 'tao'}], 'ans': 3, 'fb': '她喜欢画画，你觉得画笔怎么样？'},
 ],
 'guoqiao': [
    {'tiles': ['明天', '是', '女儿的', '生日'], 'p': "Míngtiān shì nǚ'ér de shēngrì.", 'vi': 'Ngày mai là sinh nhật con gái.'},
    {'tiles': ['我们', '送她', '画笔', '吧'], 'p': 'Wǒmen sòng tā huàbǐ ba.', 'vi': 'Chúng ta tặng con bút vẽ nhé.'},
    {'tiles': ['长长的', '面条儿'], 'p': 'Chángcháng de miàntiáor.', 'vi': 'Mì sợi dài dài.'},
    {'tiles': ['孩子们', '早早地', '上床', '了'], 'p': 'Háizimen zǎozǎo de shàng chuáng le.', 'vi': 'Bọn trẻ lên giường từ sớm.'},
    {'tiles': ['这张床', '很', '舒服'], 'p': 'Zhè zhāng chuáng hěn shūfu.', 'vi': 'Cái giường này rất thoải mái.'},
 ],
}
if os.path.exists(C + '6.json'):
    old = json.load(open(C + '6.json', encoding='utf-8'))
    if 'homework' in old: d['homework'] = old['homework']  # BTVN do btvn_hsk2_bai6.py ghi
json.dump(d, open(C + '6.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['6'] = {'title': d['title'], 'file': '6.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('6.json + index.json xong')
