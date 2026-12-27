#!/usr/bin/env python3
"""Bài ôn tập tổng hợp YCT 1 (复习, Bài 12 sách YCT标准教程1) → content/yct-1/on-tap.json + âm thanh.
  python3 tools/yct1_on_tap.py <thư mục YCT1音频>
- Âm từ/câu cắt từ âm sách theo mốc tools/yct1_moc_am.json (khoá tệp → [[đầu, cuối, máy nghe được]…]).
- Câu soạn mới đọc bằng TTS (skills_audio.synth), kiểm bằng nhận dạng giọng nói.
- Lời hướng dẫn tiếng Việt đọc bằng piper vi_VN-vais1000 (/tmp/tts/vits-piper-vi_VN-vais1000-medium).
- Chỉ dùng từ trong 词语表 YCT 1 (tự chặn chữ lạ); chữ ngoài sách phải khai ở NGOAI.
"""
import hashlib, json, os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/tools')
import skills_audio as S
SRC = sys.argv[1]; M = R + '/content/yct-1/media/'
MOC = json.load(open(R + '/tools/yct1_moc_am.json'))
for d in ('w', 's', 'sk', 'vi'): os.makedirs(M + d, exist_ok=True)

def cat(f, a, b, out):
    if os.path.exists(M + out): return
    d = b - a + .2
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{max(0, a - .08):.2f}', '-t', f'{d:.2f}', '-i', f'{SRC}/{f}.mp3', '-af',
                    f'afade=t=in:d=0.03,afade=t=out:st={d - .06:.2f}:d=0.06,loudnorm=I=-17:TP=-2', '-ac', '1', '-ar', '44100', '-b:a', '64k', M + out], check=True)

# ---------- từ vựng: chữ, phiên âm, nghĩa, bài, tệp âm, thứ tự đoạn (lần đọc thứ hai), ảnh ----------
W = '''yi 一 yī một 1 01-01 6 #1
er 二 èr hai 1 01-01 8 #2
san 三 sān ba 1 01-01 10 #3
si 四 sì bốn 1 01-01 12 #4
wu 五 wǔ năm 1 01-01 14 #5
liu 六 liù sáu 1 01-01 16 #6
qi 七 qī bảy 1 01-01 18 #7
ba 八 bā tám 1 01-01 20 #8
jiu 九 jiǔ chín 1 01-01 22 #9
shi 十 shí mười 1 01-01 24 #10
ni 你 nǐ bạn 1 01-01 26 -
hao 好 hǎo tốt,_khỏe 1 01-01 28 -
laoshi 老师 lǎoshī thầy/cô_giáo 1 01-01 30 laoshi
zaijian 再见 zàijiàn tạm_biệt 1 01-01 32 zaijian
wo 我 wǒ tôi,_mình 2 02-01 5 -
jiao 叫 jiào tên_là 2 02-01 7 -
shenme 什么 shénme cái_gì 2 02-01 9 -
renshi 认识 rènshi quen_biết 2 02-01 11 -
hen 很 hěn rất 2 02-01 13 -
gaoxing 高兴 gāoxìng vui 2 02-01 15 -
ta1 她 tā chị_ấy,_bạn_ấy_(nữ) 2 02-01 17 -
ma 吗 ma …không? 2 02-01 19 -
bu 不 bù không 2 02-01 21 -
ta 他 tā anh_ấy,_bạn_ấy_(nam) 3 03-01 5 -
shi4 是 shì là 3 03-01 7 -
shei 谁 shéi ai 3 03-01 9 -
na3 哪 nǎ nào 3 03-01 11 -
guo 国 guó nước 3 03-01 13 -
ren 人 rén người 3 03-01 15 -
zhongguoren 中国人 Zhōngguó_rén người_Trung_Quốc 3 03-01 17 -
baba 爸爸 bàba bố 4 04-01 5 baba
mama 妈妈 māma mẹ 4 04-01 7 mama
jia 家 jiā nhà 4 04-01 9 jia
gege 哥哥 gēge anh_trai 4 04-01 11 gege
jiejie 姐姐 jiějie chị_gái 4 04-01 13 jiejie
meimei 妹妹 mèimei em_gái 4 04-01 15 meimei
you 有 yǒu có 4 04-01 17 -
ji 几 jǐ mấy 4 04-01 19 -
kou 口 kǒu (đếm_người_trong_nhà) 4 04-01 21 -
he2 和 hé và 4 04-01 23 -
meiyou 没有 méiyǒu không_có 4 04-01 25 -
ge 个 gè cái,_người 4 04-01 27 -
sui 岁 suì tuổi 5 05-01 5 -
duoda 多大 duō_dà bao_nhiêu_tuổi 5 05-01 7 -
ye 也 yě cũng 5 05-01 9 -
toufa 头发 tóufa tóc 6 06-01 5 toufa
bizi 鼻子 bízi mũi 6 06-01 7 bizi
shou 手 shǒu tay 6 06-01 9 shou
yanjing 眼睛 yǎnjing mắt 6 06-01 11 yanjing
erduo 耳朵 ěrduo tai 6 06-01 13 erduo
de 的 de của 6 06-01 14 -
xiao 小 xiǎo nhỏ 6 06-01 16 -
da 大 dà to 6 06-01 18 -
chang 长 cháng dài 6 06-01 20 -
gezi 个子 gèzi vóc_dáng 6 06-01 22 -
zhen 真 zhēn thật_là 6 06-01 24 -
gao 高 gāo cao 6 06-01 26 -
mao 猫 māo mèo 7 07-01 5 mao
gou 狗 gǒu chó 7 07-01 7 gou
yu 鱼 yú cá 7 07-01 9 yu
niao 鸟 niǎo chim 7 07-01 11 niao
zhe 这 zhè đây,_này 7 07-01 13 -
na4 那 nà kia,_đó 7 07-01 15 -
kan 看 kàn nhìn,_xem 7 07-01 17 -
zher 这儿 zhèr ở_đây 7 07-01 19 -
duo 多 duō nhiều 7 07-01 21 -
nar4 那儿 nàr ở_kia 7 07-01 23 -
xuexiao 学校 xuéxiào trường_học 8 08-01 5 xuexiao
shangdian 商店 shāngdiàn cửa_hàng 8 08-01 7 shangdian
zai 在 zài ở 8 08-01 9 -
xiexie 谢谢 xièxie cảm_ơn 8 08-01 11 -
qu 去 qù đi 8 08-01 13 -
nimen 你们 nǐmen các_bạn 8 08-01 15 -
women 我们 wǒmen chúng_mình 8 08-01 17 -
nar3 哪儿 nǎr ở_đâu 8 08-01 19 -
x1 星期一 Xīngqīyī thứ_Hai 9 09-01 5 @一
x2 星期二 Xīngqī'èr thứ_Ba 9 09-01 7 @二
x3 星期三 Xīngqīsān thứ_Tư 9 09-01 9 @三
x4 星期四 Xīngqīsì thứ_Năm 9 09-01 11 @四
x5 星期五 Xīngqīwǔ thứ_Sáu 9 09-01 13 @五
x6 星期六 Xīngqīliù thứ_Bảy 9 09-01 14 @六
x7 星期天 Xīngqītiān Chủ_nhật 9 09-01 17 @天
shengri 生日 shēngrì sinh_nhật 9 09-01 19 shengri
yue 月 yuè tháng 9 09-01 21 -
hao4 号 hào ngày 9 09-01 23 -
jintian 今天 jīntiān hôm_nay 9 09-01 25 -
xingqi 星期 xīngqī tuần,_thứ 9 09-01 27 -
mingtian 明天 míngtiān ngày_mai 9 09-01 29 -
xihuan 喜欢 xǐhuan thích 9 09-01 31 -
xianzai 现在 xiànzài bây_giờ 10 10-01 5 -
dian 点 diǎn giờ 10 10-01 7 -
fen 分 fēn phút 10 10-01 9 -
jian 见 jiàn gặp 10 10-01 11 -
zaoshang 早上 zǎoshang buổi_sáng 10 10-01 13 -
taizaole 太早了 tài_zǎo_le sớm_quá 10 10-01 15 -
mifan 米饭 mǐfàn cơm 11 11-01 5 mifan
mian 面条 miàntiáo mì 11 11-01 7 mian
pingguo 苹果 píngguǒ táo 11 11-01 8 pingguo
niunai 牛奶 niúnǎi sữa 11 11-01 11 niunai
shui 水 shuǐ nước 11 11-01 13 shui
chi 吃 chī ăn 11 11-01 15 -
he 喝 hē uống 11 11-01 17 -
ai 爱 ài yêu,_thích 11 11-01 19 -
dangao 蛋糕 dàngāo bánh_ga-tô 11 11-01 21 dangao'''
words = {}
for ln in W.split('\n'):
    k, h, p, m, b, f, i, im = ln.split(' ')
    a, z, _ = MOC[f][int(i)]; cat(f, a, z, f'w/{k}.mp3')
    words[k] = {'h': h, 'p': p.replace('_', ' '), 'm': m.replace('_', ' '), 'b': int(b), 'img': '' if im == '-' else im}

# ---------- câu của sách: âm sách ----------
def cau(k, f, i, j, zh, py, vi):
    cat(f, MOC[f][i][0], MOC[f][j][1], f's/{k}.mp3'); return {'zh': zh, 'py': py, 'vi': vi, 'au': f's/{k}.mp3'}
C = {
 'nihao': cau('nihao', '01-02', 1, 1, '你好！', 'Nǐ hǎo!', 'Xin chào!'),
 'laoshihao': cau('laoshihao', '01-02', 4, 4, '老师好！', 'Lǎoshī hǎo!', 'Em chào cô ạ!'),
 'nihao2': cau('nihao2', '01-02', 5, 5, '你好！', 'Nǐ hǎo!', 'Chào em!'),
 'zaijian': cau('zaijian', '01-02', 7, 7, '再见！', 'Zàijiàn!', 'Tạm biệt!'),
 'jiaoshenme': cau('jiaoshenme', '02-02', 3, 3, '你叫什么？', 'Nǐ jiào shénme?', 'Bạn tên là gì?'),
 'yueyue': cau('yueyue', '02-02', 4, 5, '我叫月月。', 'Wǒ jiào Yuèyue.', 'Mình tên là Nguyệt Nguyệt.'),
 'renshini': cau('renshini', '02-02', 6, 6, '认识你很高兴！', 'Rènshi nǐ hěn gāoxìng!', 'Rất vui được quen bạn!'),
 'jikou': cau('jikou', '04-02', 1, 1, '你家有几口人？', 'Nǐ jiā yǒu jǐ kǒu rén?', 'Nhà bạn có mấy người?'),
 'sikou': cau('sikou', '04-02', 2, 6, '四口人，爸爸、妈妈、哥哥和我。', 'Sì kǒu rén, bàba, māma, gēge hé wǒ.', 'Bốn người: bố, mẹ, anh trai và mình.'),
 'jisui': cau('jisui', '05-02', 2, 2, '你几岁？', 'Nǐ jǐ suì?', 'Bạn mấy tuổi?'),
 'liusui': cau('liusui', '05-02', 3, 4, '我六岁。', 'Wǒ liù suì.', 'Mình 6 tuổi.'),
 'gaozhen': cau('gaozhen', '06-02', 6, 6, '你的个子真高！', 'Nǐ de gèzi zhēn gāo!', 'Bạn cao thật đấy!'),
 'bizichang': cau('bizichang', '06-02', 7, 7, '你的鼻子真长！', 'Nǐ de bízi zhēn cháng!', 'Mũi bạn dài thật đấy!'),
 'sheidegou': cau('sheidegou', '07-02', 1, 1, '这是谁的狗？', 'Zhè shì shéi de gǒu?', 'Đây là chó của ai?'),
 'wodegou': cau('wodegou', '07-02', 2, 2, '这是我的狗。', 'Zhè shì wǒ de gǒu.', 'Đây là chó của mình.'),
 'xiaoniao': cau('xiaoniao', '07-02', 9, 9, '那儿有很多小鸟。', 'Nàr yǒu hěn duō xiǎo niǎo.', 'Ở kia có rất nhiều chim nhỏ.'),
 'jiejiezaijia': cau('jiejiezaijia', '08-02', 1, 1, '你姐姐在家吗？', 'Nǐ jiějie zài jiā ma?', 'Chị bạn có ở nhà không?'),
 'buzai': cau('buzai', '08-02', 2, 3, '不在，她在学校。', 'Bú zài, tā zài xuéxiào.', 'Không, chị ấy ở trường.'),
 'qushangdian': cau('qushangdian', '08-02', 8, 8, '我去商店。', 'Wǒ qù shāngdiàn.', 'Mẹ đi cửa hàng.'),
 'shengrijihao': cau('shengrijihao', '09-02', 1, 1, '你的生日是几月几号？', 'Nǐ de shēngrì shì jǐ yuè jǐ hào?', 'Sinh nhật bạn là ngày mấy tháng mấy?'),
 'yiyue': cau('yiyue', '09-02', 2, 2, '一月一号。', 'Yī yuè yī hào.', 'Ngày 1 tháng 1.'),
 'xingqiji': cau('xingqiji', '09-02', 4, 4, '今天星期几？', 'Jīntiān xīngqī jǐ?', 'Hôm nay thứ mấy?'),
 'xingqiwu': cau('xingqiwu', '09-02', 5, 5, '今天星期五。', 'Jīntiān Xīngqīwǔ.', 'Hôm nay thứ Sáu.'),
 'jidian': cau('jidian', '10-02', 1, 2, '妈妈，现在几点？', 'Māma, xiànzài jǐ diǎn?', 'Mẹ ơi, bây giờ mấy giờ rồi?'),
 'shiyidian': cau('shiyidian', '10-02', 3, 3, '十一点十分。', 'Shíyī diǎn shí fēn.', '11 giờ 10 phút.'),
 'chishenme': cau('chishenme', '11-02', 1, 1, '你吃什么？', 'Nǐ chī shénme?', 'Con ăn gì?'),
 'chipingguo': cau('chipingguo', '11-02', 2, 2, '我吃苹果。', 'Wǒ chī píngguǒ.', 'Con ăn táo.'),
 'jintianchi': cau('jintianchi', '11-02', 7, 7, '今天吃什么？', 'Jīntiān chī shénme?', 'Hôm nay ăn gì ạ?'),
 'chimian': cau('chimian', '11-02', 8, 8, '今天是爸爸的生日，吃面条。', 'Jīntiān shì bàba de shēngrì, chī miàntiáo.', 'Hôm nay là sinh nhật bố, ăn mì.'),
 'aidangao': cau('aidangao', '11-02', 9, 9, '我爱吃蛋糕。', 'Wǒ ài chī dàngāo.', 'Con thích ăn bánh ga-tô.'),
}

# ---------- câu đọc máy ----------
NGOAI = set('名字今年怎么样起床越南乌龟睡觉它她们明天')
CHU = set(''.join(w['h'] for w in words.values())) | set('月星明百零两')
TTS = {}
def noi(zh, py, vi, v='F'):
    """zh có thể gồm 2 lời: 'A|B' → hai giọng."""
    la = [c for c in zh if '一' <= c <= '鿿' and c not in CHU | NGOAI]
    assert not la, (zh, la)
    k = 'sk/' + hashlib.md5((v + zh).encode()).hexdigest()[:10] + '.mp3'; TTS[k] = zh
    if not os.path.exists(M + k):
        ps = zh.split('|')
        if len(ps) == 1: S.synth(zh, v, M + k)
        else:
            t = []
            for i, x in enumerate(ps):
                q = M + f'sk/_t{i}.mp3'; S.synth(x, 'F' if i == 0 else 'M2' if v == 'F' else 'F2', q); t.append(q)
            S.concat(t, M + k)
            for q in t: os.remove(q)
    return {'zh': zh.replace('|', '\n'), 'py': py.replace('|', '\n'), 'vi': vi.replace('|', '\n'), 'au': k}
W_ = lambda k: {'zh': words[k]['h'], 'py': words[k]['p'], 'vi': words[k]['m'], 'au': f'w/{k}.mp3'}

# hình đặc biệt: '#7' số, '@五' tờ lịch thứ, '%6/21' tờ lịch ngày, '~3:00' đồng hồ, còn lại là ảnh
islands = [
 {'id': 'so', 'zh': '数字', 'py': 'shùzì', 'vi': 'Số đếm', 'w': 'yi er san si wu liu qi ba jiu shi'.split(),
  'talk': [('sansui2', C['jisui'], C['liusui'], 'shengri'), None]},
 {'id': 'chao', 'zh': '你好', 'py': 'nǐ hǎo', 'vi': 'Chào hỏi', 'w': ['laoshi', 'zaijian'],
  'talk': [('', C['laoshihao'], C['nihao2'], 'laoshihao'), ('', C['jiaoshenme'], C['yueyue'], 'nihao')]},
 {'id': 'nha', 'zh': '我的家', 'py': 'wǒ de jiā', 'vi': 'Gia đình', 'w': 'baba mama gege jiejie meimei'.split(),
  'talk': [('', C['jikou'], C['sikou'], 'jia4'), ('', C['jisui'], C['liusui'], 'shengri')]},
 {'id': 'nguoi', 'zh': '身体', 'py': 'shēntǐ', 'vi': 'Cơ thể', 'w': 'toufa yanjing bizi erduo shou'.split(),
  'talk': [('', None, C['gaozhen'], 'changjinglu'), ('', None, C['bizichang'], 'daxiang')]},
 {'id': 'vat', 'zh': '动物', 'py': 'dòngwù', 'vi': 'Con vật', 'w': 'mao gou yu niao'.split(),
  'talk': [('', C['sheidegou'], C['wodegou'], 'gou'), ('', noi('那儿有什么？', 'Nàr yǒu shénme?', 'Ở kia có gì?'), C['xiaoniao'], 'niao')]},
 {'id': 'noi', 'zh': '地方', 'py': 'dìfang', 'vi': 'Nơi chốn', 'w': 'jia xuexiao shangdian'.split(),
  'talk': [('', C['jiejiezaijia'], C['buzai'], 'xuexiao'), ('', noi('你去哪儿？', 'Nǐ qù nǎr?', 'Mẹ đi đâu ạ?', 'F2'), C['qushangdian'], 'shangdian')]},
 {'id': 'gio', 'zh': '时间', 'py': 'shíjiān', 'vi': 'Thời gian', 'w': 'x1 x2 x3 x4 x5 x6 x7'.split(),
  'talk': [('', C['xingqiji'], C['xingqiwu'], 'rili'), ('', C['jidian'], C['shiyidian'], 'shoubiao'), ('', C['shengrijihao'], C['yiyue'], 'shengri')]},
 {'id': 'an', 'zh': '吃喝', 'py': 'chī hē', 'vi': 'Ăn uống', 'w': 'mifan mian pingguo dangao niunai shui'.split(),
  'talk': [('', C['chishenme'], C['chipingguo'], 'chipingguo'), ('', C['jintianchi'], C['chimian'], 'chimian')]},
]
for d in islands:
    d['talk'] = [{'q': t[1], 'a': t[2], 'img': t[3]} for t in d['talk'] if t]
islands[0]['talk'] = []
gio = [('~1:00', '一点', 'yī diǎn', '1 giờ'), ('~3:00', '三点', 'sān diǎn', '3 giờ'), ('~5:00', '五点', 'wǔ diǎn', '5 giờ'), ('~12:00', '十二点', "shí'èr diǎn", '12 giờ'), ('~1:10', '一点十分', 'yī diǎn shí fēn', '1 giờ 10 phút'), ('~11:10', '十一点十分', 'shíyī diǎn shí fēn', '11 giờ 10 phút')]
clocks = [{**noi('现在' + h + '。', 'Xiànzài ' + p + '.', 'Bây giờ ' + m), 'zh': h, 'py': p, 'vi': m, 'img': i} for i, h, p, m in gio]
pairs = [['da', 'xiao'], ['chi', 'he'], ['qu', 'zai'], ['you', 'meiyou'], ['zhe', 'na4'], ['zher', 'nar4'], ['jintian', 'mingtian'], ['yue', 'hao4']]
ask = [['shenme', '你叫什么？'], ['shei', '他是谁？'], ['nar3', '你去哪儿？'], ['ji', '你几岁？'], ['duoda', '你哥哥多大？'], ['ma', '你认识她吗？']]
ASKPY = {'shenme': ('Nǐ jiào shénme?', 'Bạn tên là gì?'), 'shei': ('Tā shì shéi?', 'Bạn ấy là ai?'), 'nar3': ('Nǐ qù nǎr?', 'Bạn đi đâu?'), 'ji': ('Nǐ jǐ suì?', 'Bạn mấy tuổi?'), 'duoda': ('Nǐ gēge duō dà?', 'Anh trai bạn bao nhiêu tuổi?'), 'ma': ('Nǐ rènshi tā ma?', 'Bạn có quen bạn ấy không?')}
ask = [{'k': k, 's': noi(z, *ASKPY[k])} for k, z in ask]

# ---------- ba bài của sách tr.54–55 ----------
houses = [['地方', 'dìfang', 'Nơi chốn'], ['食物和饮料', 'shíwù hé yǐnliào', 'Đồ ăn, đồ uống'], ['人', 'rén', 'Người'], ['动物', 'dòngwù', 'Con vật']]
sort = [['baba', 2], ['gou', 3], ['mama', 2], ['pingguo', 1], ['jia', 0], ['laoshi', 2], ['mifan', 1], ['mao', 3], ['yu', 3], ['niunai', 1], ['mian', 1], ['niao', 3], ['shui', 1], ['xuexiao', 0]]
hoidap = [
 ('hao21', '号', 'hào', noi('今天几月几号？', 'Jīntiān jǐ yuè jǐ hào?', 'Hôm nay ngày mấy tháng mấy?'), noi('今天六月二十一号。', 'Jīntiān liù yuè èrshíyī hào.', 'Hôm nay ngày 21 tháng 6.', 'M2')),
 ('xiangbi', '长', 'cháng', noi('它的鼻子长吗？', 'Tā de bízi cháng ma?', 'Mũi nó có dài không?'), noi('它的鼻子很长。', 'Tā de bízi hěn cháng.', 'Mũi nó rất dài.', 'M2')),
 ('zaixuexiao', '在', 'zài', noi('他们在哪儿？', 'Tāmen zài nǎr?', 'Các bạn ấy ở đâu?'), noi('他们在学校。', 'Tāmen zài xuéxiào.', 'Các bạn ấy ở trường.', 'M2')),
 ('yikou4', '有', 'yǒu', C['jikou'], noi('我家有四口人。', 'Wǒ jiā yǒu sì kǒu rén.', 'Nhà mình có 4 người.', 'M2')),
 ('sansui', '岁', 'suì', noi('她几岁？', 'Tā jǐ suì?', 'Bạn ấy mấy tuổi?'), noi('她三岁。', 'Tā sān suì.', 'Bạn ấy 3 tuổi.', 'M2')),
 ('maoyu', '喜欢', 'xǐhuan', noi('小猫喜欢什么？', 'Xiǎo māo xǐhuan shénme?', 'Mèo con thích gì?'), noi('小猫喜欢鱼。', 'Xiǎo māo xǐhuan yú.', 'Mèo con thích cá.', 'M2'))]
hoidap = [{'img': a, 'h': b, 'p': c, 'q': q, 'a': r} for a, b, c, q, r in hoidap]
gui = [noi('我家有一个小乌龟，叫小小。', 'Wǒ jiā yǒu yí ge xiǎo wūguī, jiào Xiǎoxiǎo.', 'Nhà mình có một chú rùa nhỏ, tên là Tiểu Tiểu.'),
 noi('小小的个子很小，眼睛很小，爱睡觉。', 'Xiǎoxiǎo de gèzi hěn xiǎo, yǎnjing hěn xiǎo, ài shuìjiào.', 'Tiểu Tiểu người nhỏ xíu, mắt nhỏ xíu, thích ngủ.'),
 noi('我也爱睡觉。', 'Wǒ yě ài shuìjiào.', 'Mình cũng thích ngủ.'),
 noi('我很喜欢小小，小小也很喜欢我。', 'Wǒ hěn xǐhuan Xiǎoxiǎo, Xiǎoxiǎo yě hěn xǐhuan wǒ.', 'Mình rất thích Tiểu Tiểu, Tiểu Tiểu cũng rất thích mình.')]

# ---------- trò xếp câu ----------
cauqua = [(['你', '叫', '什么？'], C['jiaoshenme']), (['我家', '有', '四口人。'], hoidap[3]['a']), (['这是', '谁的', '狗？'], C['sheidegou']), (['我', '去', '商店。'], {**C['qushangdian'], 'vi': 'Mình đi cửa hàng.'}),
 (['今天', '星期', '五。'], C['xingqiwu']), (['你的', '个子', '真高！'], C['gaozhen']), (['我', '爱', '吃', '蛋糕。'], {**C['aidangao'], 'vi': 'Mình thích ăn bánh ga-tô.'}), (['那儿', '有', '很多', '小鸟。'], C['xiaoniao'])]
cauqua = [{'t': a, 's': b} for a, b in cauqua]

# ---------- Nghe ----------
tf = lambda s, img, ok: {'k': 'tf', 's': s, 'img': img, 'ok': ok}
ch = lambda s, imgs, ok: {'k': 'pic', 's': s, 'opts': imgs, 'ok': ok}
nghe = [tf(W_('pingguo'), 'pingguo', 1), tf(noi('我喝牛奶。', 'Wǒ hē niúnǎi.', 'Mình uống sữa.', 'M2'), 'shui', 0), tf(C['bizichang'], 'daxiang', 1), tf(C['qushangdian'], 'xuexiao', 0), tf(C['xingqiwu'], '@五', 1), tf(noi('现在八点。', 'Xiànzài bā diǎn.', 'Bây giờ 8 giờ.'), '~3:00', 0),
 ch(noi('你吃什么？|我吃面条。', 'Nǐ chī shénme?|Wǒ chī miàntiáo.', 'Bạn ăn gì?|Mình ăn mì.'), ['mifan', 'mian', 'dangao'], 1),
 ch(noi('你去哪儿？|我去学校。', 'Nǐ qù nǎr?|Wǒ qù xuéxiào.', 'Bạn đi đâu?|Mình đi học.'), ['xuexiao', 'shangdian', 'jia'], 0),
 ch(noi('这是谁的猫？|这是我的猫。', 'Zhè shì shéi de māo?|Zhè shì wǒ de māo.', 'Đây là mèo của ai?|Đây là mèo của mình.'), ['gou', 'niao', 'mao'], 2),
 ch(noi('现在几点？|现在九点。', 'Xiànzài jǐ diǎn?|Xiànzài jiǔ diǎn.', 'Bây giờ mấy giờ?|Bây giờ 9 giờ.'), ['~6:00', '~9:00', '~12:00'], 1),
 ch(noi('你的生日是几月几号？|三月八号。', 'Nǐ de shēngrì shì jǐ yuè jǐ hào?|Sān yuè bā hào.', 'Sinh nhật bạn ngày mấy?|Ngày 8 tháng 3.'), ['%3/8', '%8/3', '%5/8'], 0),
 ch(noi('他是谁？|他是我哥哥。', 'Tā shì shéi?|Tā shì wǒ gēge.', 'Anh ấy là ai?|Anh ấy là anh trai mình.'), ['baba2', 'laoshi', 'gege'], 2)]

# ---------- Nói: nói theo + 10 câu Bài test khẩu ngữ YCT 1 của cô ----------
theo = [{'s': C[k], 'img': i} for k, i in [('nihao', 'nihao'), ('renshini', 'nihao'), ('wodegou', 'gou'), ('gaozhen', 'changjinglu'), ('aidangao', 'dangao'), ('zaijian', 'zaijian')]]
N = lambda q, a, keys: {'q': q, 'a': a, 'keys': keys}
khaungu = [
 N(noi('你叫什么名字？', 'Nǐ jiào shénme míngzi?', 'Con tên là gì?'), noi('我叫月月。', 'Wǒ jiào Yuèyue.', 'Con tên là Nguyệt Nguyệt.', 'F2'), '我叫|我是'),
 N(noi('你今年几岁？', 'Nǐ jīnnián jǐ suì?', 'Năm nay con mấy tuổi?'), noi('我今年八岁。', 'Wǒ jīnnián bā suì.', 'Năm nay con 8 tuổi.', 'F2'), '岁'),
 N(noi('你是哪国人？', 'Nǐ shì nǎ guó rén?', 'Con là người nước nào?'), noi('我是越南人。', 'Wǒ shì Yuènán rén.', 'Con là người Việt Nam.', 'F2'), '人'),
 N(noi('你的个子怎么样？高吗？', 'Nǐ de gèzi zěnmeyàng? Gāo ma?', 'Vóc dáng con thế nào? Có cao không?'), noi('我的个子很高。', 'Wǒ de gèzi hěn gāo.', 'Con rất cao.', 'F2'), '高|小|大'),
 N(noi('你的生日是几月几号？', 'Nǐ de shēngrì shì jǐ yuè jǐ hào?', 'Sinh nhật con ngày mấy tháng mấy?'), noi('我的生日是五月六号。', 'Wǒ de shēngrì shì wǔ yuè liù hào.', 'Sinh nhật con là ngày 6 tháng 5.', 'F2'), '月'),
 N(noi('你家有几口人？有谁和谁？他们多大？', 'Nǐ jiā yǒu jǐ kǒu rén? Yǒu shéi hé shéi? Tāmen duō dà?', 'Nhà con có mấy người? Có những ai? Mọi người bao nhiêu tuổi?'), noi('我家有四口人，爸爸、妈妈、姐姐和我。姐姐十岁，我八岁。', 'Wǒ jiā yǒu sì kǒu rén, bàba, māma, jiějie hé wǒ. Jiějie shí suì, wǒ bā suì.', 'Nhà con có 4 người: bố, mẹ, chị và con. Chị 10 tuổi, con 8 tuổi.', 'F2'), '口人|爸|妈'),
 N(noi('你喜欢吃什么？你的家喜欢吃什么？', 'Nǐ xǐhuan chī shénme? Nǐ de jiā xǐhuan chī shénme?', 'Con thích ăn gì? Nhà con thích ăn gì?'), noi('我喜欢吃蛋糕，爸爸妈妈喜欢吃面条。', 'Wǒ xǐhuan chī dàngāo, bàba māma xǐhuan chī miàntiáo.', 'Con thích ăn bánh ga-tô, bố mẹ thích ăn mì.', 'F2'), '吃'),
 N(noi('你家有小狗吗？', 'Nǐ jiā yǒu xiǎo gǒu ma?', 'Nhà con có chó con không?'), noi('有，我很喜欢小狗。', 'Yǒu, wǒ hěn xǐhuan xiǎo gǒu.', 'Có ạ, con rất thích chó con.', 'F2'), '有'),
 N(noi('今天早上你几点起床？', 'Jīntiān zǎoshang nǐ jǐ diǎn qǐchuáng?', 'Sáng nay con dậy lúc mấy giờ?'), noi('我六点起床。', 'Wǒ liù diǎn qǐchuáng.', 'Con dậy lúc 6 giờ.', 'F2'), '点'),
 N(noi('你几点去学校？', 'Nǐ jǐ diǎn qù xuéxiào?', 'Con đi học lúc mấy giờ?'), noi('我七点去学校。', 'Wǒ qī diǎn qù xuéxiào.', 'Con đi học lúc 7 giờ.', 'F2'), '点')]

# ---------- Kiểm tra 20 câu, theo dạng trang Test của sách ----------
rd = lambda s, img, ok: {'k': 'rtf', 's': {x: s[x] for x in ('zh', 'py', 'vi')}, 'img': img, 'ok': ok}
fl = lambda zh, py, vi, o, ok: {'k': 'fill', 's': {'zh': zh, 'py': py, 'vi': vi}, 'opts': [[words[x]['h'], words[x]['p']] for x in o], 'ok': ok}
T = lambda zh, py, vi: {'zh': zh, 'py': py, 'vi': vi}
thi = [
 {'t': 'Nghe · Đúng hay sai', 'vi': 'dungsai', 'items': [tf(W_('yu'), 'niao', 0), tf(C['laoshihao'], 'laoshihao', 1), tf(W_('qi'), '#7', 1), tf(W_('erduo'), 'yanjing', 0), tf(C['aidangao'], 'dangao', 1)]},
 {'t': 'Nghe · Chọn tranh', 'vi': 'chontranh', 'items': [
  ch(noi('妈妈在家。', 'Māma zài jiā.', 'Mẹ ở nhà.', 'M2'), ['shangdian', 'xuexiao', 'jia'], 2),
  ch(noi('她的头发很长。', 'Tā de tóufa hěn cháng.', 'Tóc bạn ấy rất dài.', 'M2'), ['jiejie', 'gege', 'baba2'], 0),
  ch(noi('明天星期几？|明天星期二。', "Míngtiān xīngqī jǐ?|Míngtiān Xīngqī'èr.", 'Ngày mai thứ mấy?|Ngày mai thứ Ba.'), ['@六', '@二', '@三'], 1),
  ch(noi('你喝什么？|我喝水。', 'Nǐ hē shénme?|Wǒ hē shuǐ.', 'Bạn uống gì?|Mình uống nước.'), ['niunai', 'pingguo', 'shui'], 2),
  ch(noi('现在几点？|现在十二点。', "Xiànzài jǐ diǎn?|Xiànzài shí'èr diǎn.", 'Bây giờ mấy giờ?|Bây giờ 12 giờ.'), ['~12:00', '~2:00', '~10:00'], 0)]},
 {'t': 'Đọc · Đúng hay sai', 'vi': 'docdungsai', 'items': [rd(W_('gou'), 'gou', 1), rd(W_('shangdian'), 'xuexiao', 0), rd(W_('shi'), '#8', 0), rd(T('它的个子很高。', 'Tā de gèzi hěn gāo.', 'Nó rất cao.'), 'changjinglu', 1), rd(W_('niunai'), 'mian', 0)]},
 {'t': 'Đọc · Chọn từ điền vào chỗ trống', 'vi': 'dientu', 'items': [
  fl('他是（　）？\n他是我哥哥。', 'Tā shì (　)?\nTā shì wǒ gēge.', 'Anh ấy là ai?\nAnh ấy là anh trai mình.', ['nar3', 'shei', 'ji'], 1),
  fl('你去（　）？\n我去商店。', 'Nǐ qù (　)?\nWǒ qù shāngdiàn.', 'Bạn đi đâu?\nMình đi cửa hàng.', ['nar3', 'shei', 'duoda'], 0),
  fl('你（　）岁？\n我七岁。', 'Nǐ (　) suì?\nWǒ qī suì.', 'Bạn mấy tuổi?\nMình 7 tuổi.', ['shenme', 'na4', 'ji'], 2),
  fl('你（　）小猫吗？\n我很喜欢。', 'Nǐ (　) xiǎo māo ma?\nWǒ hěn xǐhuan.', 'Bạn có thích mèo con không?\nMình rất thích.', ['xihuan', 'he', 'jiao'], 0),
  fl('这是你的苹果。\n（　）！', 'Zhè shì nǐ de píngguǒ.\n(　)!', 'Đây là táo của bạn.\nCảm ơn!', ['zaijian', 'xiexie', 'gaoxing'], 1)]}]

# ---------- lời hướng dẫn tiếng Việt ----------
VI = {
 'chao': 'Chào con! Con chọn một gian để bắt đầu nhé.',
 'theghe': 'Con bấm vào tranh để nghe và đọc theo nhé.',
 'nghechon': 'Con nghe, rồi bấm vào tranh đúng nhé.',
 'chemqua': 'Con nhìn tranh, rồi chém quả có chữ đúng nhé.',
 'quacau': 'Con bấm các hòn đá theo đúng thứ tự, để đưa bạn Dao Dao qua sông nhé.',
 'lathe': 'Con lật hai thẻ, tìm tranh và chữ giống nhau nhé.',
 'venha': 'Con đưa các bạn về đúng nhà nhé.',
 'dungsai': 'Con nghe và nhìn tranh. Giống nhau thì bấm đúng, khác nhau thì bấm sai nhé.',
 'chontranh': 'Con nghe, rồi chọn một bức tranh đúng nhé.',
 'docdungsai': 'Con đọc chữ và nhìn tranh. Giống nhau thì bấm đúng, khác nhau thì bấm sai nhé.',
 'dientu': 'Con chọn từ đúng để điền vào chỗ trống nhé.',
 'noitheo': 'Con nghe mẫu, rồi bấm vào chiếc mic và nói theo nhé.',
 'traloi': 'Con nghe câu hỏi, rồi bấm vào chiếc mic để trả lời nhé.',
 'rua': 'Con đọc truyện chú rùa nhỏ, rồi tìm bức tranh sai nhé.',
 'gioi': 'Con giỏi quá!',
 'thulai': 'Gần đúng rồi, con thử lại nhé.',
 'xong': 'Chúc mừng con đã làm xong!',
}
def viet():
    # pip install --target /tmp/piper piper-tts (bản sherpa-onnx mới không đọc được giọng piper)
    d = '/tmp/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx'
    for k, s in VI.items():
        o = M + f'vi/{k}.mp3'
        if os.path.exists(o): continue
        subprocess.run([sys.executable, '-m', 'piper', '-m', d, '-f', '/tmp/_v.wav', '--length-scale', '1.1'], input=s, text=True, check=True, env={**os.environ, 'PYTHONPATH': '/tmp/piper'})
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', '/tmp/_v.wav', '-af', 'loudnorm=I=-17:TP=-2', '-ac', '1', '-ar', '44100', '-b:a', '56k', o], check=True)
viet()

hop = [
 {'k': 'Nhìn tranh, trả lời', 'img': 'hao21', 'q': '今天几号？', 'qp': 'Jīntiān jǐ hào?', 'a': '今天二十一号。', 'ap': 'Jīntiān èrshíyī hào.'},
 {'k': 'Nói tiếng Trung', 'q': 'Nhà mình có 4 người.', 'a': '我家有四口人。', 'ap': 'Wǒ jiā yǒu sì kǒu rén.'},
 {'k': 'Làm động tác', 'q': '我的耳朵在这儿。', 'qp': 'Wǒ de ěrduo zài zhèr.', 'a': 'Chỉ vào tai của mình', 'ap': 'và đọc lại cả câu'},
 {'k': 'Hỏi bạn một câu', 'img': 'shangdian', 'q': 'Dùng từ 哪儿', 'a': '你去哪儿？', 'ap': 'Nǐ qù nǎr?'}]
dai = {'games': ['hop', 'lohinh', 'dapnhanh'], 'hop': hop}
json.dump({'games': ['nghe', 'chem', 'cau', 'the', 'nha'], 'viet': list('一二三人大小口手水'), 'btvn': 'trả lời 10 câu ở gian Nghe và nói, quay video rồi nộp lên Google Classroom.', 'dai': dai, 'title': '复习', 'vi': 'Ôn tập tổng hợp YCT 1', 'words': words, 'islands': islands, 'clocks': clocks, 'pairs': pairs, 'ask': ask, 'houses': houses, 'sort': sort, 'hoidap': hoidap,
           'gui': {'lines': gui, 'imgs': ['gui1', 'gui2', 'gui3', 'gui4'], 'ok': 0, 'why': 'Truyện không nói chú rùa bơi dưới biển.', 'gloss': [['乌龟', 'wūguī', 'con rùa'], ['睡觉', 'shuìjiào', 'ngủ']]},
           'cauqua': cauqua, 'nghe': nghe, 'theo': theo, 'khaungu': khaungu, 'thi': thi, 'viNoi': VI}, open(R + '/content/yct-1/on-tap.json', 'w'), ensure_ascii=False, indent=1)
json.dump(TTS, open('/tmp/yct_tts.json', 'w'), ensure_ascii=False)
for f in os.listdir(M + 'sk'):  # bỏ âm không còn dùng
    if 'sk/' + f not in TTS: os.remove(M + 'sk/' + f)
print(len(words), 'từ;', len(TTS), 'câu đọc máy')
