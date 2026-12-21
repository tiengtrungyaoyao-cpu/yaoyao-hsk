"""Chuẩn bị tư liệu HSK 1 · Bài 2 (我叫李文) vào content/hsk-1/media/2.
Nguồn (máy cô, thư mục HSK 3.0/HSK1, chép về /home/claude/b2h1/src): âm sách 2-1…2-6, PPT VÀNG của cô
(PPT HSK1 3.0/Bài_2_我叫李文.pptx; ảnh tách ở /home/claude/b2h1/img/sNNN-k.*).
Mốc cắt âm: tách khoảng lặng + nhận dạng giọng nói (paraformer). Tên riêng sách không có âm → đọc máy (kiểm ASR).
Chạy: python3 tools/chuan_bi_hsk1_bai2.py"""
import os, sys, glob, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chuan_bi_hsk2 as cb
cb.C = cb.ROOT + 'content/hsk-1/'
cb.SCR = '/tmp/claude-0/s/284882285377/scratchpad/'
from chuan_bi_hsk2 import Image
import skills_audio as sa
S = '/home/claude/b2h1/src/'; I = '/home/claude/b2h1/img/'
K = '2'; D = cb.C + 'media/2/'
os.makedirs(D, exist_ok=True)

L = {'k1': ('2-1', [(0.45, 2.58), (3.70, 5.38)]),
     'k2': ('2-3', [(0.64, 2.01), (3.24, 8.57), (9.93, 10.79), (12.03, 12.84)]),
     'k3': ('2-5', [(0.41, 2.23), (3.25, 5.57), (6.82, 8.20), (9.05, 11.09)])}
for k, (f, spans) in L.items():
    for j, (a, b) in enumerate(spans, 1): cb.cut(K, S + f + '.mp3', a, b, f'{k}-{j}')
    cb.whole(K, S + f + '.mp3', f'{k}-all')
WD = {'w-qingwen': ('2-2', 0.00, 1.06), 'w-ni': ('2-2', 3.40, 4.00), 'w-jiao': ('2-2', 5.84, 6.35), 'w-shenme': ('2-2', 8.12, 8.76),
      'w-mingzi': ('2-2', 10.61, 11.25), 'w-wo': ('2-2', 13.12, 13.69),
      'w-bu': ('2-4', 0.41, 0.80), 'w-shi': ('2-4', 2.62, 3.16), 'w-duibuqi': ('2-4', 5.08, 6.05), 'w-meiguanxi': ('2-4', 7.99, 8.84),
      'w-meishi': ('2-4', 10.93, 11.58),
      'w-hen': ('2-6', 0.47, 1.13), 'w-gaoxing': ('2-6', 3.08, 3.79), 'w-renshi': ('2-6', 5.81, 6.41), 'w-ye': ('2-6', 8.27, 8.80)}
for name, (f, a, b) in WD.items(): cb.cut(K, S + f + '.mp3', a, b, name, 0.15)
for i, f in enumerate(('2-2', '2-4', '2-6'), 1): cb.whole(K, S + f + '.mp3', f'tm{i}')
# tên riêng: bảng từ sách không có → cắt từ câu bài khóa (giọng sách); 王一飞 đọc máy (kiểm ASR)
for name, (f, a, b) in {'w-anni': ('2-3', 1.45, 2.12), 'w-chentianzhong': ('2-3', 4.06, 5.00), 'w-baijiayue': ('2-3', 7.56, 8.56),
                        'w-liwen': ('2-5', 1.62, 2.32)}.items(): cb.cut(K, S + f + '.mp3', a, b, name, 0)
TEN = ['w-wangyifei', 'w-chentianzhong', 'w-anni', 'w-baijiayue', 'w-liwen']
sa.synth('王一飞。', 'F', D + 'w-wangyifei.mp3')
sa.concat([D + n + '.mp3' for n in TEN], D + 'tm0.mp3', 0.6)
if os.path.exists(D + '_gap.mp3'): os.remove(D + '_gap.mp3')

# hội thoại mở rộng (PPT vàng slide 83–86): sách không có âm → đọc máy, kiểm ASR
MR = {'t1': [('F', '你好！请问，你叫什么名字？'), ('F2', '老师，您好！我叫安妮。'), ('F', '你好，安妮！很高兴认识你。'), ('F2', '认识您，我也很高兴。')],
      't2': [('F', '你好，白家月！'), ('M2', '老师，我不是白家月，我是李文。'), ('F', '对不起！'), ('M2', '没关系！没事，没事！')]}
for k, rows in MR.items():
    for j, (v, t) in enumerate(rows, 1): sa.synth(t, v, D + f'{k}-{j}.mp3')
    sa.concat([D + f'{k}-{j}.mp3' for j in range(1, len(rows) + 1)], D + f'{k}-all.mp3', 0.7)
    if os.path.exists(D + '_gap.mp3'): os.remove(D + '_gap.mp3')

IM = {'nhom-bia': 's023-1', 'nhom-k1': 's023-1', 'nhom-k2': 's038-1', 'nhom-k3': 's056-1',
      'av-wangyifei': 's011-2', 'av-chentianzhong': 's012-2', 'av-anni': 's013-2', 'av-baijiayue': 's014-2', 'av-liwen': 's015-2',
      'h-qingwen': 's026-3', 'h-ni': 's027-3', 'h-jiao': 's028-3', 'h-shenme': 's029-3', 'h-mingzi': 's030-3', 'h-wo': 's031-3',
      'h-bu': 's042-3', 'h-shi': 's044-3', 'h-duibuqi': 's047-3', 'h-meiguanxi': 's048-3', 'h-meishi': 's049-3',
      'h-hen': 's059-3', 'h-gaoxing': 's060-3', 'h-renshi': 's061-3', 'h-ye': 's062-3',
      'sbt-1': 's071-3', 'sbt-2': 's071-4', 'sbt-3': 's071-5', 'sbt-4': 's071-6', 'h-giaovien': 's002-1'}
for name, f in IM.items(): cb.img(K, glob.glob(I + f + '.*')[0], name)
cb.img(K, I + 's008-16.png', 'h-hoithoai')            # hai bạn nhỏ nói chuyện (slide luyện nói)
for k in range(1, 5):   # ảnh SBT: xoá ô số thứ tự góc trái trên
    f = D + f'sbt-{k}.webp'; im = Image.open(f).convert('RGB'); w, h = im.size
    im.paste((255, 255, 255), (0, 0, int(w * .12), int(h * .1))); im.save(f, quality=85)
for f in ('header.webp', 'nv-yaoyao.webp', 'logo.webp', 'nv-hong.webp', 'nv-mac.webp', 'm2-1ba8651059.webp'):
    if os.path.exists(cb.C + 'media/6/' + f): shutil.copy(cb.C + 'media/6/' + f, D + f)
cb.gifs(K, '请问你叫什么名字我不是对起没关系事很高兴认识也王一飞陈天中安妮白家月李文')
cb.cau_dong_luc(K, '一回生，二回熟。', 'Lần đầu còn lạ, lần sau đã quen.')
print('xong', len(os.listdir(D)))
