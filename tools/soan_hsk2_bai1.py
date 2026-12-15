#!/usr/bin/env python3
"""HSK 2 · Bài 1 (她请我们吃了北京烤鸭): ghi content/hsk-2/1.json (vocab có âm sách, Cẩm Nang, Lôi Đài) và thêm Bài 1 vào index.json.
Lôi Đài: 复习 = hộp quà ôn HSK 1 (bài trước của HSK 2 Bài 1 là HSK 1; chỉ từ HSK 1); 新课 = dữ liệu kantu/qieshuiguo/guoqiao
(theo 12 câu trò chơi trong PPT của cô, slide 88–99). Chạy: python3 tools/soan_hsk2_bai1.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
M = 'media/1/'; MC = 'content/hsk-2/media/1/'

W = [('就', 'jiù', 'chính là (nhấn mạnh)', 'jiu', '你们就是她的学生吧？'),
     ('给', 'gěi', 'cho, tới (ai)', 'gei', '一飞给我打电话了。'),
     ('让', 'ràng', 'bảo, để, nhờ', 'rang', '王老师让我们说中文。'),
     ('接', 'jiē', 'đón', 'jie', '一飞让我来接你们。'),
     ('次', 'cì', 'lần', 'ci', '你们是第一次来北京吗？'),
     ('旅游', 'lǚyóu', 'du lịch', 'lvyou', '我们是来旅游的。'),
     ('帮忙', 'bāngmáng', 'giúp đỡ', 'bangmang', '我想请你帮个忙。'),
     ('不好意思', 'bù hǎoyìsi', 'xin lỗi, ngại quá', 'buhaoyisi', '不好意思，我来晚了。'),
     ('已经', 'yǐjīng', 'đã', 'yijing', '我已经到北京了。'),
     ('那', 'nà', 'vậy thì, thế thì', 'na', '那我给他打个电话。'),
     ('介绍', 'jièshào', 'giới thiệu', 'jieshao', '我给你介绍一下。'),
     ('有时', 'yǒushí', 'có lúc, đôi khi', 'youshi', '我有时开车上班。'),
     ('懂', 'dǒng', 'hiểu', 'dong', '他听不懂中文。'),
     ('意思', 'yìsi', 'ý, ý nghĩa', 'yisi', '这个字是什么意思？'),
     ('北京烤鸭', 'Běijīng Kǎoyā', 'vịt quay Bắc Kinh', 'kaoya', '她请我们吃了北京烤鸭。')]

d = {'lesson': '1', 'title': '她请我们吃了北京烤鸭 · Cô ấy mời chúng tôi ăn vịt quay Bắc Kinh',
     'giangDuong': {'source': 'HSK2 BÀI 1_她请我们吃了北京烤鸭.pptx', 'slides': 'slides-1.json'},
     'vocab': [{'h': h, 'p': p, 'm': m, 'a': M + f'w-{a}.mp3'} for h, p, m, a, _ in W]}
d['camNang'] = {
 'vocab': [[h, p, m, ex] for h, p, m, _, ex in W],
 'gram': [
  {'t': 'Trợ từ “吧” (2): câu hỏi phỏng đoán', 'ex': [['你们就是她的学生吧？', 'Các em chắc là học sinh của cô ấy nhỉ?'],
                                                ['北京现在很冷吧？', 'Bắc Kinh bây giờ chắc lạnh lắm nhỉ?']],
   'q': '吗 và 吧 ở cuối câu hỏi khác nhau thế nào?', 'a': '吗: hỏi thật, chưa biết. 吧: đã đoán trước, hỏi để xác nhận.'},
  {'t': 'Câu “是……的”: nhấn mạnh thời gian, nơi chốn, cách thức, mục đích', 'ex': [['我是今天早上到的。', 'Mình đến vào sáng nay.'],
                                                                         ['我们不是坐出租车去的。', 'Chúng tôi không đi bằng taxi.']],
   'q': 'Câu phủ định của “是……的” có lược “是” được không?', 'a': 'Không. Phủ định phải là 不是……的: 我们不是坐出租车去的。'},
  {'t': 'Câu kiêm ngữ: S + 请 / 让 / 叫 + O + V', 'ex': [['我想请你帮个忙。', 'Mình muốn nhờ cậu giúp một việc.'],
                                                   ['妈妈叫孩子们回家。', 'Mẹ gọi bọn trẻ về nhà.']],
   'q': '“Cô giáo bảo chúng tôi nói tiếng Trung” nói thế nào?', 'a': '老师让我们说中文。'}],
 'keys': ['……吧？', '(是)……的', '请 / 让 / 叫 + O + V', '北京烤鸭']}

d['loiDai'] = {
 'onTap': {'hopqua': [
    {'k': 'hoi', 'q': '你是哪国人？', 'p': 'Nǐ shì nǎ guó rén?', 'a': '我是越南人。', 'ap': 'Wǒ shì Yuènán rén.'},
    {'k': 'dich', 'q': 'Chị gái tôi là giáo viên.', 'a': '我姐姐是老师。', 'ap': 'Wǒ jiějie shì lǎoshī.'},
    {'k': 'doc', 'q': '我每天早上七点起床。', 'a': 'Wǒ měi tiān zǎoshang qī diǎn qǐchuáng.', 'ap': 'Ngày nào tôi cũng dậy lúc 7 giờ sáng.'},
    {'k': 'chon', 'q': '你是学生___？', 'opts': ['吗', '呢', '的'], 'a': 'A 吗 → 你是学生吗？'},
    {'k': 'xep', 'tiles': ['在', '学校', '我', '学中文'], 'q': 'Xếp các thẻ thành câu.', 'a': '我在学校学中文。', 'ap': 'Wǒ zài xuéxiào xué Zhōngwén.'},
    {'k': 'sua', 'q': '我明天去了北京。', 'a': '我明天去北京。', 'ap': 'Việc chưa xảy ra không dùng 了.'},
    {'k': 'hoidap', 'q': '我家有四口人。', 'p': 'Wǒ jiā yǒu sì kǒu rén.', 'a': '你家有几口人？', 'ap': 'Nǐ jiā yǒu jǐ kǒu rén?'},
    {'k': 'hinh', 'img': MC + 'mr-jiaozi.webp', 'q': 'Nhìn hình: đây là gì? Em có thích ăn không?', 'a': '这是饺子。我很喜欢吃饺子。', 'ap': 'Zhè shì jiǎozi. Wǒ hěn xǐhuan chī jiǎozi.'},
    {'k': 'datcau', 'q': '打电话', 'p': 'dǎ diànhuà', 'a': '我给妈妈打电话。', 'ap': 'Wǒ gěi māma dǎ diànhuà.'},
 ]},
 'kantu': [
    {'img': MC + 'h-lvyou.webp', 'opts': ['帮忙', '旅游', '介绍', '接'], 'ans': 1, 'fb': '旅游  lǚyóu · du lịch'},
    {'img': MC + 'h-bangmang.webp', 'opts': ['帮忙', '已经', '懂', '让'], 'ans': 0, 'fb': '帮忙  bāngmáng · giúp đỡ'},
    {'img': MC + 'h-jieshao.webp', 'opts': ['意思', '有时', '介绍', '次'], 'ans': 2, 'fb': '介绍  jièshào · giới thiệu'},
    {'img': MC + 'h-jie.webp', 'opts': ['给', '让', '就', '接'], 'ans': 3, 'fb': '接  jiē · đón'},
    {'img': MC + 'h-kaoya.webp', 'opts': ['饺子', '北京烤鸭', '面条', '包子'], 'ans': 1, 'fb': '北京烤鸭  Běijīng Kǎoyā · vịt quay Bắc Kinh'},
    {'img': MC + 'h-buhaoyisi.webp', 'opts': ['不好意思', '不客气', '没关系', '谢谢'], 'ans': 0, 'fb': '不好意思  bù hǎoyìsi · ngại quá'},
    {'m': 'lần', 'opts': ['个', '天', '次', '年'], 'ans': 2, 'fb': '次  cì · lần'},
    {'m': 'hiểu', 'opts': ['给', '已经', '让', '懂'], 'ans': 3, 'fb': '懂  dǒng · hiểu'},
    {'m': 'có lúc, đôi khi', 'opts': ['有时', '已经', '意思', '就'], 'ans': 0, 'fb': '有时  yǒushí · có lúc'},
 ],
 'qieshuiguo': [
    {'prompt': '你们就是她的学生＿＿？', 'fruits': [{'t': '吗', 'f': 'cam'}, {'t': '吧', 'f': 'tao'}, {'t': '呢', 'f': 'kiwi'}, {'t': '的', 'f': 'chuoi'}], 'ans': 1, 'fb': '你们就是她的学生吧？'},
    {'prompt': '我们是来旅游＿＿。', 'fruits': [{'t': '了', 'f': 'dao'}, {'t': '吧', 'f': 'duahau'}, {'t': '的', 'f': 'cam'}, {'t': '吗', 'f': 'tao'}], 'ans': 2, 'fb': '我们是来旅游的。'},
    {'prompt': '这是我第一＿＿来北京。', 'fruits': [{'t': '次', 'f': 'kiwi'}, {'t': '个', 'f': 'chuoi'}, {'t': '天', 'f': 'dao'}, {'t': '年', 'f': 'duahau'}], 'ans': 0, 'fb': '这是我第一次来北京。'},
    {'prompt': '一飞＿＿我打电话了。', 'fruits': [{'t': '让', 'f': 'tao'}, {'t': '接', 'f': 'cam'}, {'t': '就', 'f': 'kiwi'}, {'t': '给', 'f': 'dao'}], 'ans': 3, 'fb': '一飞给我打电话了。'},
    {'prompt': '王老师＿＿我们说中文。', 'fruits': [{'t': '给', 'f': 'duahau'}, {'t': '让', 'f': 'chuoi'}, {'t': '次', 'f': 'tao'}, {'t': '就', 'f': 'cam'}], 'ans': 1, 'fb': '王老师让我们说中文。'},
    {'prompt': '我们有时不太懂她的＿＿。', 'fruits': [{'t': '介绍', 'f': 'kiwi'}, {'t': '已经', 'f': 'dao'}, {'t': '意思', 'f': 'duahau'}, {'t': '帮忙', 'f': 'chuoi'}], 'ans': 2, 'fb': '我们有时不太懂她的意思。'},
    {'prompt': '我＿＿到北京了。', 'fruits': [{'t': '已经', 'f': 'cam'}, {'t': '有时', 'f': 'tao'}, {'t': '那', 'f': 'kiwi'}, {'t': '懂', 'f': 'dao'}], 'ans': 0, 'fb': '我已经到北京了。'},
    {'prompt': '我想请你帮个＿＿。', 'fruits': [{'t': '帮', 'f': 'chuoi'}, {'t': '意思', 'f': 'duahau'}, {'t': '次', 'f': 'cam'}, {'t': '忙', 'f': 'tao'}], 'ans': 3, 'fb': '我想请你帮个忙。'},
 ],
 'guoqiao': [
    {'tiles': ['一飞', '让我', '来接', '你们'], 'p': 'Yīfēi ràng wǒ lái jiē nǐmen.', 'vi': 'Nhất Phi nhờ chị đến đón các em.'},
    {'tiles': ['我们', '是来', '旅游的'], 'p': 'Wǒmen shì lái lǚyóu de.', 'vi': 'Chúng em đến để du lịch.'},
    {'tiles': ['你是', '什么', '时候', '到的'], 'p': 'Nǐ shì shénme shíhou dào de?', 'vi': 'Cậu đến lúc nào thế?'},
    {'tiles': ['我想', '请你', '帮个忙'], 'p': 'Wǒ xiǎng qǐng nǐ bāng gè máng.', 'vi': 'Mình muốn nhờ cậu giúp một việc.'},
    {'tiles': ['我', '给你', '介绍', '一下'], 'p': 'Wǒ gěi nǐ jièshào yíxià.', 'vi': 'Để mình giới thiệu với bạn.'},
 ],
}
if os.path.exists(C + '1.json'):
    old = json.load(open(C + '1.json', encoding='utf-8'))
    if 'homework' in old: d['homework'] = old['homework']  # BTVN do btvn_hsk2_bai1.py ghi
json.dump(d, open(C + '1.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
idx = json.load(open(C + 'index.json', encoding='utf-8'))
L = idx.setdefault('lessons', {})
L['1'] = {'title': d['title'], 'file': '1.json'}
idx['lessons'] = dict(sorted(L.items(), key=lambda kv: (len(kv[0]), kv[0])))
json.dump(idx, open(C + 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('1.json + index.json xong')
