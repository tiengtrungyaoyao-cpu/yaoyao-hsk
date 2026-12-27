#!/usr/bin/env python3
"""YCT 1 · Bài 11 你吃什么？ → content/yct-1/11.json + media/11/. Chạy: python3 tools/yct1_bai11.py <thư mục YCT1音频>
Mẫu cho các bài YCT sau: chép script này. Ảnh media/img/11-*.webp và video media/11/*.mp4 lấy từ PPT "YCT1 lesson 11".
Từ dùng: từ sách YCT 1 Bài 1–11; mở rộng 冰水 热水 寿司 比萨 (truyện của sách). Đáp án bài Test sách tr.53 theo tr.62: ✓ ✗ ✗ ✓ B D C A."""
import hashlib, json, os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/tools')
import skills_audio as S
SRC = sys.argv[1]; M = R + '/content/yct-1/media/'
OT = json.load(open(R + '/content/yct-1/on-tap.json'))
def cat(f, a, b, out):
    if os.path.exists(M + out): return
    d = b - a + .2
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{max(0, a - .08):.2f}', '-t', f'{d:.2f}', '-i', f'{SRC}/{f}.mp3', '-af',
                    f'afade=t=in:d=0.03,afade=t=out:st={d - .06:.2f}:d=0.06,loudnorm=I=-17:TP=-2', '-ac', '1', '-ar', '44100', '-b:a', '64k', M + out], check=True)
CHU = set(''.join(w['h'] for w in OT['words'].values())) | set('月星明冰热寿司比萨它她他们')
TTS = {}
def noi(zh, py, vi, v='F'):
    la = [c for c in zh if '一' <= c <= '鿿' and c not in CHU]; assert not la, (zh, la)
    k = '11/sk/' + hashlib.md5((v + zh).encode()).hexdigest()[:10] + '.mp3'; TTS[k] = zh
    if not os.path.exists(M + k):
        ps = zh.split('|')
        if len(ps) == 1: S.synth(zh, v, M + k)
        else:
            t = []
            for i, x in enumerate(ps):
                q = M + f'11/sk/_t{i}.mp3'; S.synth(x, 'F' if i == 0 else 'M2', q); t.append(q)
            S.concat(t, M + k)
            for q in t: os.remove(q)
    return {'zh': zh.replace('|', '\n'), 'py': py.replace('|', '\n'), 'vi': vi.replace('|', '\n'), 'au': k}
def sach(k, f, a, b, zh, py, vi):
    cat(f, a, b, f'11/s/{k}.mp3'); return {'zh': zh, 'py': py, 'vi': vi, 'au': f'11/s/{k}.mp3'}
C = {
 'c1': sach('c1', '11-02', 3.61, 5.35, '你吃什么？', 'Nǐ chī shénme?', 'Con ăn gì?'),
 'c2': sach('c2', '11-02', 6.72, 8.95, '我吃苹果。', 'Wǒ chī píngguǒ.', 'Con ăn táo.'),
 'c3': sach('c3', '11-02', 10.45, 14.99, '牛奶和水，你喝哪个？', 'Niúnǎi hé shuǐ, nǐ hē nǎge?', 'Sữa và nước, con uống cái nào?'),
 'c4': sach('c4', '11-02', 16.47, 18.80, '我喝牛奶。', 'Wǒ hē niúnǎi.', 'Con uống sữa.'),
 'd1': sach('d1', '11-02', 22.41, 24.62, '今天吃什么？', 'Jīntiān chī shénme?', 'Hôm nay ăn gì ạ?'),
 'd2': sach('d2', '11-02', 26.11, 31.93, '今天是爸爸的生日，吃面条。', 'Jīntiān shì bàba de shēngrì, chī miàntiáo.', 'Hôm nay là sinh nhật bố, ăn mì.'),
 'd3': sach('d3', '11-02', 33.04, 35.75, '我爱吃蛋糕。', 'Wǒ ài chī dàngāo.', 'Con thích ăn bánh ga-tô.'),
 'g0': sach('g0', '11-03', 3.33, 5.74, '你喜欢吃什么？', 'Nǐ xǐhuan chī shénme?', 'Bạn thích ăn gì?'),
 'g1': sach('g1', '11-03', 7.86, 10.85, '我喜欢吃寿司。', 'Wǒ xǐhuan chī shòusī.', 'Mình thích ăn sushi.'),
 'g2': sach('g2', '11-03', 12.55, 16.12, '我喜欢吃比萨。', 'Wǒ xǐhuan chī bǐsà.', 'Mình thích ăn pizza.'),
 'g3': sach('g3', '11-03', 18.70, 21.92, '我们爱喝冰水。', 'Wǒmen ài hē bīngshuǐ.', 'Chúng mình thích uống nước đá.'),
 'g4': sach('g4', '11-03', 23.33, 26.79, '我们爱喝热水。', 'Wǒmen ài hē rèshuǐ.', 'Chúng mình thích uống nước nóng.'),
 't1': sach('t1', '11-05', 12.27, 14.99, '他爱吃米饭。', 'Tā ài chī mǐfàn.', 'Bạn ấy thích ăn cơm.'),
 't2': sach('t2', '11-05', 24.50, 27.31, '牛奶在这儿，你喝吗？', 'Niúnǎi zài zhèr, nǐ hē ma?', 'Sữa ở đây, bạn uống không?'),
 't3': sach('t3', '11-05', 34.26, 36.26, '她不爱吃这个。', 'Tā bú ài chī zhège.', 'Bạn ấy không thích ăn cái này.'),
 't4': sach('t4', '11-05', 45.99, 48.49, '这是谁的苹果？', 'Zhè shì shéi de píngguǒ?', 'Đây là táo của ai?'),
}
cat('11-04', 2.47, 48.50, '11/s/vande.mp3')
# từ: ảnh của bài + từ mở rộng (âm đọc máy)
words = {k: {**OT['words'][k], 'img': '11-' + i} for k, i in [('chi', 'chi'), ('he', 'he'), ('ai', 'ai'), ('mian', 'mian'), ('pingguo', 'pingguo'), ('dangao', 'dangao'), ('niunai', 'niunai'), ('shui', 'shui')]}
mr = {}
for k, h, p, m in [('bingshui', '冰水', 'bīngshuǐ', 'nước đá'), ('reshui', '热水', 'rèshuǐ', 'nước nóng'), ('shousi', '寿司', 'shòusī', 'sushi'), ('bisa', '比萨', 'bǐsà', 'pizza')]:
    a = noi(h + '。', p, m); words[k] = {'h': h, 'p': p, 'm': m, 'b': 11, 'img': '11-' + k, 'au': a['au']}
N = noi
# ví dụ mỗi từ: chỉ từ bài trước + từ đứng trước
tu = [
 ('chi', [N('你吃什么？', 'Nǐ chī shénme?', 'Bạn ăn gì?'), N('小猫吃鱼。', 'Xiǎo māo chī yú.', 'Mèo con ăn cá.')]),
 ('mifan', [N('我吃米饭。', 'Wǒ chī mǐfàn.', 'Mình ăn cơm.', 'F2')]),
 ('mian', [N('今天吃面条。', 'Jīntiān chī miàntiáo.', 'Hôm nay ăn mì.')]),
 ('pingguo', [N('你吃苹果吗？', 'Nǐ chī píngguǒ ma?', 'Bạn ăn táo không?'), N('我不吃苹果。', 'Wǒ bù chī píngguǒ.', 'Mình không ăn táo.', 'M2')]),
 ('dangao', [N('今天是我的生日，我吃蛋糕。', 'Jīntiān shì wǒ de shēngrì, wǒ chī dàngāo.', 'Hôm nay là sinh nhật mình, mình ăn bánh ga-tô.', 'F2')]),
 ('niunai', [N('小猫喜欢牛奶。', 'Xiǎo māo xǐhuan niúnǎi.', 'Mèo con thích sữa.')]),
 ('shui', [N('水在这儿。', 'Shuǐ zài zhèr.', 'Nước ở đây.', 'M2')]),
 ('MR', ['bingshui', 'reshui']),
 ('he', [N('你喝什么？', 'Nǐ hē shénme?', 'Bạn uống gì?'), N('我喝水。', 'Wǒ hē shuǐ.', 'Mình uống nước.', 'M2')]),
 ('ai', [N('我爱爸爸妈妈。', 'Wǒ ài bàba māma.', 'Con yêu bố mẹ.', 'F2'), N('我爱喝牛奶。', 'Wǒ ài hē niúnǎi.', 'Mình thích uống sữa.', 'M2')]),
]
MON = [('mifan', '米饭', 'mǐfàn', 'cơm'), ('mian', '面条', 'miàntiáo', 'mì'), ('pingguo', '苹果', 'píngguǒ', 'táo'), ('dangao', '蛋糕', 'dàngāo', 'bánh ga-tô')]
UONG = [('niunai', '牛奶', 'niúnǎi', 'sữa'), ('shui', '水', 'shuǐ', 'nước'), ('bingshui', '冰水', 'bīngshuǐ', 'nước đá'), ('reshui', '热水', 'rèshuǐ', 'nước nóng')]
def thay(t, q, d, zh, py, vi, v): return {'k': 'thay', 't': t, 'q': q, 'o': [{'img': k, 's': N(zh.format(h), py.format(p), vi.format(m), v)} for k, h, p, m in d], 'mau': [zh.format('＿＿'), py.format('…')]}
T = lambda z, p, v: [z, p, v]
qa = OT['islands'][6]['talk']
slides = [
 {'k': 'bia', 'zh': '你吃什么？', 'py': 'Nǐ chī shénme?', 'vi': 'Bạn ăn gì?', 'so': '第十一课', 'img': '11-banan'},
 {'k': 'muctieu', 'o': [['11-mian', 'Gọi tên 6 món ăn, đồ uống'], ['11-chi', 'Hỏi và trả lời: ăn gì, uống gì'], ['11-ai', 'Nói món mình thích']]},
 {'k': 'talk', 't': T('复习', 'fùxí', 'Ôn bài cũ'), 'o': [qa[1], qa[2]]},
 {'k': 'cards', 't': T('热身', 'rèshēn', 'Đây là món gì?'), 'w': ['pingguo', 'mifan', 'dangao', 'shui', 'mian', 'niunai'], 'n': 6, 'nghia': 1},
 *[{'k': 'cards', 't': T('冰水 — 热水', 'bīngshuǐ — rèshuǐ', 'Mở rộng'), 'w': e, 'n': 2} if w == 'MR' else {'k': 'tu', 'w': w, 'vd': e} for w, e in tu],
 {'k': 'cards', 't': T('生词', 'shēngcí', 'Nhìn tranh đọc từ'), 'w': ['niunai', 'chi', 'dangao', 'he', 'mifan', 'ai', 'shui', 'pingguo', 'mian'], 'n': 5},
 thay(T('你吃什么？', '', 'Chọn món rồi nói cả câu'), C['c1'], MON, '我吃{}。', 'Wǒ chī {}.', 'Mình ăn {}.', 'F2'),
 thay(T('你喝什么？', '', 'Chọn đồ uống rồi nói cả câu'), N('你喝什么？', 'Nǐ hē shénme?', 'Bạn uống gì?'), UONG, '我喝{}。', 'Wǒ hē {}.', 'Mình uống {}.', 'M2'),
 {'k': 'doan', 't': T('课文一', 'kèwén yī', 'Bài khóa 1'), 'img': 'chipingguo', 'o': [C['c1'], C['c2'], C['c3'], C['c4']]},
 {'k': 'hoi', 't': T('听后回答', '', 'Nghe bài khóa rồi trả lời'), 'nghe': [C[x]['au'] for x in ('c1', 'c2', 'c3', 'c4')], 's': N('她喝什么？', 'Tā hē shénme?', 'Bạn ấy uống gì?'), 'opts': ['11-shui', '11-pingguo', '11-niunai'], 'ok': 2},
 {'k': 'doan', 't': T('课文二', 'kèwén èr', 'Bài khóa 2'), 'img': 'chimian', 'o': [C['d1'], C['d2'], C['d3']]},
 {'k': 'hoi', 't': T('听后回答', '', 'Nghe bài khóa rồi trả lời'), 'nghe': [C[x]['au'] for x in ('d1', 'd2', 'd3')], 's': N('他爱吃什么？', 'Tā ài chī shénme?', 'Bạn ấy thích ăn gì?'), 'opts': ['11-dangao', '11-mian', 'mifan'], 'ok': 0},
 thay(T('你爱吃什么？', '', 'Chọn món con thích'), N('你爱吃什么？', 'Nǐ ài chī shénme?', 'Bạn thích ăn gì?'), MON + [('shousi', '寿司', 'shòusī', 'sushi'), ('bisa', '比萨', 'bǐsà', 'pizza')], '我爱吃{}。', 'Wǒ ài chī {}.', 'Mình thích ăn {}.', 'F2'),
 {'k': 'noi', 't': T('连一连', 'lián yi lián', 'Nối câu hỏi với câu trả lời'), 'o': [
   [N('你爱喝什么？', 'Nǐ ài hē shénme?', 'Bạn thích uống gì?'), tu[-1][1][1]],
   [N('你妈妈喜欢吃什么？', 'Nǐ māma xǐhuan chī shénme?', 'Mẹ bạn thích ăn gì?'), N('她喜欢吃面条。', 'Tā xǐhuan chī miàntiáo.', 'Mẹ thích ăn mì.', 'M2')],
   [tu[3][1][0], tu[3][1][1]]], 'tt': [2, 1, 0]},
 {'k': 'video', 't': T('小故事', 'xiǎo gùshi', 'Truyện nhỏ: 你喜欢吃什么？'), 'src': '11/truyen.mp4'},
 {'k': 'truyen', 't': T('你喜欢吃什么？', 'Nǐ xǐhuan chī shénme?', 'Bấm tranh để nghe'), 'o': [['11-gs1', C['g1']], ['11-gs2', C['g2']], ['11-gs3', C['g3']], ['11-gs4', C['g4']]]},
 {'k': 'video', 't': T('你爱吃什么？', 'Nǐ ài chī shénme?', 'Hát theo'), 'src': '11/vande.mp4'},
 {'k': 'loi', 't': T('你爱吃什么？', '', 'Đọc theo nhịp'), 'au': '11/s/vande.mp3', 'o': [['11-xiongmao', '熊猫爱吃竹子，', 'Xióngmāo ài chī zhúzi,', 'Gấu trúc thích ăn tre,'], ['11-houzi', '猴子爱吃香蕉。', 'hóuzi ài chī xiāngjiāo.', 'Khỉ thích ăn chuối.'], ['', '你爱吃什么？', 'Nǐ ài chī shénme?', 'Bạn thích ăn gì?'], ['11-nanhai', '我爱吃苹果，果果果果果。', 'Wǒ ài chī píngguǒ, guǒ guǒ guǒ guǒ guǒ.', 'Mình thích ăn táo, táo táo táo táo táo.']]},
 {'k': 'xep', 't': T('连词成句', '', 'Bấm chữ theo đúng thứ tự'), 'o': [{'t': ['你', '吃', '什么？'], 's': C['c1']}, {'t': ['我', '爱', '吃', '蛋糕。'], 's': C['d3']}, {'t': ['今天', '吃', '面条。'], 's': tu[2][1][0]}, {'t': ['牛奶和水，', '你', '喝', '哪个？'], 's': C['c3']}]},
 {'k': 'cards', 't': T('总结', 'zǒngjié', 'Hôm nay con đã học'), 'w': ['mifan', 'mian', 'pingguo', 'niunai', 'shui', 'dangao', 'chi', 'he', 'ai'], 'n': 5, 'mo': 1},
 {'k': 'ket'},
]
tf = lambda s, img, ok: {'k': 'tf', 's': s, 'img': img, 'ok': ok}
ch = lambda s, o, ok: {'k': 'pic', 's': s, 'opts': o, 'ok': ok}
w = lambda k: {'zh': words.get(k, OT['words'][k] if k in OT['words'] else 0)['h'], 'py': words.get(k, OT['words'].get(k))['p'], 'vi': words.get(k, OT['words'].get(k))['m'], 'au': words.get(k, {}).get('au', f'w/{k}.mp3')}
nghe = [tf(w('niunai'), '11-niunai', 1), tf(w('mifan'), '11-mian', 0), tf(N('我爱吃蛋糕，不爱吃米饭。', 'Wǒ ài chī dàngāo, bú ài chī mǐfàn.', 'Mình thích bánh ga-tô, không thích cơm.', 'M2'), '11-dangao', 1), tf(C['g4'], '11-bingshui', 0),
 ch(N('你吃什么？|我吃米饭。', 'Nǐ chī shénme?|Wǒ chī mǐfàn.', 'Bạn ăn gì?|Mình ăn cơm.'), ['11-mian', 'mifan', '11-pingguo'], 1),
 ch(N('你喝牛奶吗？|我不喝牛奶，我喝水。', 'Nǐ hē niúnǎi ma?|Wǒ bù hē niúnǎi, wǒ hē shuǐ.', 'Bạn uống sữa không?|Mình không uống sữa, mình uống nước.'), ['11-niunai', '11-reshui', '11-shui'], 2),
 ch(N('妹妹喜欢吃什么？|她喜欢吃苹果。', 'Mèimei xǐhuan chī shénme?|Tā xǐhuan chī píngguǒ.', 'Em gái thích ăn gì?|Em thích ăn táo.'), ['11-pingguo', '11-dangao', 'yu'], 0),
 ch(N('今天几号？|今天八号，是妈妈的生日。', 'Jīntiān jǐ hào?|Jīntiān bā hào, shì māma de shēngrì.', 'Hôm nay ngày mấy?|Hôm nay ngày 8, là sinh nhật mẹ.'), ['%5/6', '%5/8', '%5/18'], 1)]
theo = [{'s': s, 'img': i} for s, i in [(C['c1'], '11-banan'), (C['c2'], '11-pingguo'), (C['c4'], '11-niunai'), (C['d3'], '11-dangao'), (C['g1'], '11-shousi'), (C['c3'], '')]]
K = lambda q, a, keys: {'q': q, 'a': a, 'keys': keys}
th = {s['q']['zh']: s for s in slides if s['k'] == 'thay'}
kn = [K(C['c1'], th['你吃什么？']['o'][1]['s'], '吃'), K(th['你喝什么？']['q'], th['你喝什么？']['o'][0]['s'], '喝'), K(th['你爱吃什么？']['q'], th['你爱吃什么？']['o'][3]['s'], '吃'),
 K(C['c3'], C['c4'], '喝|水|牛奶'), K(N('你妈妈喜欢吃什么？', 'Nǐ māma xǐhuan chī shénme?', 'Mẹ con thích ăn gì?'), N('我妈妈喜欢吃面条。', 'Wǒ māma xǐhuan chī miàntiáo.', 'Mẹ con thích ăn mì.', 'F2'), '吃')]
rd = lambda s, img, ok: {'k': 'rtf', 's': {x: s[x] for x in ('zh', 'py', 'vi')}, 'img': img, 'ok': ok}
kho = [['牛奶', 'niúnǎi'], ['谁', 'shéi'], ['谢谢', 'xièxie'], ['什么', 'shénme']]
fl = lambda img, zh, py, vi, ok: {'k': 'fill', 'img': img, 's': {'zh': zh, 'py': py, 'vi': vi}, 'opts': kho, 'ok': ok}
thi = [
 {'t': 'Nghe · Đúng hay sai', 'vi': 'dungsai', 'items': [tf(C['t1'], '11-t1', 1), tf(C['t2'], '11-t2', 0), tf(C['t3'], '11-t3', 0), tf(C['t4'], '11-t4', 1)]},
 {'t': 'Nghe · Chọn tranh', 'vi': 'chontranh', 'items': [
  ch(N('我爱喝热水。', 'Wǒ ài hē rèshuǐ.', 'Mình thích uống nước nóng.'), ['11-reshui', '11-bingshui', '11-niunai'], 0),
  ch(N('你吃苹果吗？|不吃，我吃面条。', 'Nǐ chī píngguǒ ma?|Bù chī, wǒ chī miàntiáo.', 'Bạn ăn táo không?|Không, mình ăn mì.'), ['11-pingguo', 'mifan', '11-mian'], 2),
  ch(N('爸爸喝什么？|爸爸喝牛奶。', 'Bàba hē shénme?|Bàba hē niúnǎi.', 'Bố uống gì?|Bố uống sữa.'), ['11-shui', '11-niunai', '11-dangao'], 1)]},
 {'t': 'Đọc · Đúng hay sai', 'vi': 'docdungsai', 'items': [rd(w('dangao'), '11-dangao', 1), rd(C['c2'], '11-mian', 0), rd(w('he'), '11-chi', 0), rd(C['g2'], '11-gs2', 1)]},
 {'t': 'Đọc · Chọn từ điền vào chỗ trống', 'vi': 'dientu', 'items': [
  fl('11-t5', '（　）吃米饭？\n我吃米饭。', '(　) chī mǐfàn?\nWǒ chī mǐfàn.', 'Ai ăn cơm?\nMình ăn cơm.', 1),
  fl('11-t6', '她们爱吃（　）？\n面条。', 'Tāmen ài chī (　)?\nMiàntiáo.', 'Các bạn ấy thích ăn gì?\nMì.', 3),
  fl('11-t7', '你喝什么？\n水，（　）。', 'Nǐ hē shénme?\nShuǐ, (　).', 'Bạn uống gì?\nNước, cảm ơn.', 2),
  fl('11-t8', '你爱喝（　）吗？\n爱喝。', 'Nǐ ài hē (　) ma?\nÀi hē.', 'Bạn thích uống sữa không?\nThích.', 0)]}]
# trò học sinh tự chơi
goimon = [{'s': s, 'ok': k, 'be': b} for s, k, b in [(th['你爱吃什么？']['o'][1]['s'], 'mian', '11-be2'), (th['你喝什么？']['o'][2]['s'], 'bingshui', '11-be1'), (C['c2'], 'pingguo', '11-be2'), (C['g2'], 'bisa', '11-be1'), (th['你喝什么？']['o'][3]['s'], 'reshui', '11-be1'), (th['你爱吃什么？']['o'][0]['s'], 'mifan', '11-be2'), (C['d3'], 'dangao', '11-be1'), (C['c4'], 'niunai', '11-be2')]]
cauqua = [{'t': a, 's': s} for a, s in [(['我', '吃', '苹果。'], {**C['c2'], 'vi': 'Mình ăn táo.'}), (['我', '爱', '吃', '蛋糕。'], {**C['d3'], 'vi': 'Mình thích ăn bánh ga-tô.'}), (['今天', '吃', '面条。'], tu[2][1][0]), (['小猫', '喜欢', '牛奶。'], tu[5][1][0]), (['我', '不吃', '苹果。'], tu[3][1][1]), (['我们', '爱', '喝', '热水。'], C['g4'])]]
khac = [[['mian', 'mifan', 'shangdian', 'dangao'], 2], [['xihuan', 'yanjing', 'bizi', 'erduo'], 0], [['niao', 'yu', 'mao', 'shui'], 3], [['da', 'chang', 'gao', 'chi'], 3], [['kan', 'bu', 'qu', 'he'], 1]]
# Lôi Đài
hop = [
 {'k': 'Nhìn tranh, trả lời', 'img': '~3:00', 'q': '现在几点？', 'qp': 'Xiànzài jǐ diǎn?', 'a': '现在三点。', 'ap': 'Xiànzài sān diǎn.'},
 {'k': 'Nói tiếng Trung', 'q': 'Hôm nay thứ Sáu.', 'a': '今天星期五。', 'ap': 'Jīntiān Xīngqīwǔ.'},
 {'k': 'Làm động tác', 'q': '我的鼻子在这儿。', 'qp': 'Wǒ de bízi zài zhèr.', 'a': 'Chỉ vào mũi của mình', 'ap': 'và đọc lại cả câu'},
 {'k': 'Hỏi bạn một câu', 'img': 'gou', 'q': 'Dùng từ 谁', 'a': '这是谁的狗？', 'ap': 'Zhè shì shéi de gǒu?'}]
dai = {'games': ['hop', 'matthan', 'nhahang'], 'hop': hop,
 'matthan': {'w': ['mifan', 'mian', 'dangao', 'pingguo', 'niunai']},
 'nhahang': {'an': ['mifan', 'mian', 'pingguo', 'dangao', 'shousi', 'bisa'], 'uong': ['niunai', 'shui', 'bingshui', 'reshui'], 'gia': {'mifan': 3, 'mian': 16, 'pingguo': 6, 'dangao': 18, 'shousi': 20, 'bisa': 25, 'niunai': 10, 'shui': 2, 'bingshui': 3, 'reshui': 1},
   'loi': [C['c1'], th['你喝什么？']['q'], {'zh': '谢谢！', 'py': 'Xièxie!', 'vi': 'Cảm ơn!', 'au': 'w/xiexie.mp3'}]}}
VI = {'goimon': 'Con nghe xem bạn gọi món gì, rồi bấm vào món đó nhé.', 'bong': 'Con nhìn tranh, rồi bấm vào quả bóng có chữ đúng nhé.', 'khac': 'Con tìm một từ khác với các từ còn lại nhé.', 'viet': 'Con tô chữ theo đúng thứ tự nét nhé.'}
for k, s in VI.items():
    o = M + f'vi/{k}.mp3'
    if os.path.exists(o): continue
    subprocess.run([sys.executable, '-m', 'piper', '-m', '/tmp/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx', '-f', '/tmp/_v.wav', '--length-scale', '1.1'], input=s, text=True, check=True, env={**os.environ, 'PYTHONPATH': '/tmp/piper'})
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', '/tmp/_v.wav', '-af', 'loudnorm=I=-17:TP=-2', '-ac', '1', '-ar', '44100', '-b:a', '56k', o], check=True)
json.dump({'title': '你吃什么？', 'vi': 'Bài 11 · Bạn ăn gì?', 'words': words, 'slides': slides, 'games': ['goimon', 'bong', 'cau', 'khac'], 'tv': ['chi', 'mifan', 'mian', 'pingguo', 'dangao', 'niunai', 'shui', 'he', 'ai', 'bingshui', 'reshui', 'shousi', 'bisa', 'xihuan', 'shenme'], 'noun': ['mifan', 'mian', 'pingguo', 'dangao', 'niunai', 'shui', 'bingshui', 'reshui', 'shousi', 'bisa'],
           'goimon': goimon, 'cauqua': cauqua, 'khac': khac, 'viet': ['牛', '米', '水'], 'nghe': nghe, 'theo': theo, 'khaungu': kn, 'thi': thi, 'dai': dai,
           'btvn': 'làm phiếu Bài tập YCT 1 – Bài 11, quay video đọc hai bài khóa rồi nộp lên Google Classroom.'}, open(R + '/content/yct-1/11.json', 'w'), ensure_ascii=False, indent=1)
json.dump(TTS, open('/tmp/yct_tts.json', 'w'), ensure_ascii=False)
for f in os.listdir(M + '11/sk'):
    if '11/sk/' + f not in TTS: os.remove(M + '11/sk/' + f)
print(len(slides), 'slide;', len(TTS), 'câu đọc máy')
