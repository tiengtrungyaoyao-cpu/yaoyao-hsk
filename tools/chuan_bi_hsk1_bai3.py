"""Chuẩn bị tư liệu HSK 1 · Bài 3 (我是中国人) vào content/hsk-1/media/3.
Nguồn (máy cô, HSK 3.0/HSK1, chép về /home/claude/b3h1): âm sách 3-1…3-6; PPT VÀNG của cô PPT HSK1 3.0/Bài_3_我是中国人.pptx (ảnh tách ở b3h1/img/sNNN-k.*).
Âm từng từ = o3-*.mp3 đã cắt + kiểm ở Bài 4 (media/4). Chạy: python3 tools/chuan_bi_hsk1_bai3.py"""
import os, sys, glob, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chuan_bi_hsk2 as cb
cb.C = cb.ROOT + 'content/hsk-1/'
from chuan_bi_hsk2 import Image
S = '/home/claude/b3h1/src/'; I = '/home/claude/b3h1/img/'
K = '3'; D = cb.C + 'media/3/'
os.makedirs(D, exist_ok=True)
L = {'k1': ('3-1', [(0.81, 2.06), (2.74, 7.92)]),
     'k2': ('3-3', [(0.60, 1.29), (2.12, 3.27), (4.53, 6.59), (7.88, 9.51)]),
     'k3': ('3-5', [(0.61, 1.90), (3.27, 3.74), (5.15, 6.50), (7.72, 10.67), (11.90, 14.56), (15.61, 16.61)])}
for k, (f, spans) in L.items():
    for j, (a, b) in enumerate(spans, 1): cb.cut(K, S + f + '.mp3', a, b, f'{k}-{j}')
    cb.whole(K, S + f + '.mp3', f'{k}-all')
for i, f in enumerate(('3-2', '3-4', '3-6'), 1): cb.whole(K, S + f + '.mp3', f'tm{i}')
for f in glob.glob(cb.C + 'media/4/o3-*.mp3'): shutil.copy(f, D + 'w-' + os.path.basename(f)[3:])
import skills_audio as sa
sa.concat([D + f'w-{n}.mp3' for n in ('zhongguo', 'faguo', 'zhongwen', 'taiguo')], D + 'tm0.mp3', 0.6)
if os.path.exists(D + '_gap.mp3'): os.remove(D + '_gap.mp3')
IM = {'nhom-bia': 's016-1', 'nhom-k1': 's016-1', 'nhom-k2': 's032-1', 'nhom-k3': 's050-1',
      'av-liwen': 's017-2', 'av-baijiayue': 's017-3', 'av-anni': 's033-2', 'av-chentianzhong': 's033-3', 'av-wangyixue': 's051-2', 'av-wangyifei': 's051-3',
      'h-zhongguo': 's005-2', 'h-faguo': 's006-2', 'h-zhongwen': 's007-2', 'h-taiguo': 's008-2',
      'h-ren': 's019-3', 'h-de': 's020-3', 'h-zhe': 's035-3', 'h-shei': 's036-3', 'h-nvpengyou': 's037-3', 'h-na': 's038-3', 'h-guo': 's039-3', 'h-ta': 's040-3',
      'h-wei': 's055-3', 'h-jiejie': 's056-3', 'h-gongzuo': 's057-3', 'h-hai': 's058-3', 'h-mang': 's059-3', 'h-ma': 's060-3', 'h-dui': 's061-3', 'h-tai': 's062-3',
      'h-women': 's063-3', 'h-xiang': 's064-3', 'mt-1': 's077-3', 'mt-2': 's077-4', 'sbt-1': 's078-3', 'sbt-2': 's078-4', 'sbt-3': 's078-5', 'sbt-4': 's078-6',
      'gd-yeye': 's083-3', 'gd-nainai': 's083-4', 'gd-baba': 's083-5', 'gd-waigong': 's083-6', 'gd-waipo': 's083-7', 'gd-mama': 's083-8',
      'gd-gege': 's084-3', 'gd-didi': 's084-4', 'gd-erzi': 's084-5', 'gd-jiejie': 's084-6', 'gd-meimei': 's084-7', 'gd-nver': 's084-8',
      'co-zhongguo': 's085-3', 'co-yuenan': 's085-4', 'co-meiguo': 's085-5', 'co-yingguo': 's085-6', 'co-riben': 's085-7', 'co-hanguo': 's085-8',
      'co-faguo': 's086-3', 'co-deguo': 's086-4', 'co-eluosi': 's086-5', 'co-taiguo': 's086-6', 'co-xinjiapo': 's086-7', 'co-aodaliya': 's086-8'}
for name, f in IM.items(): cb.img(K, glob.glob(I + f + '.*')[0], name)
for k in range(1, 5):   # ảnh SBT: xoá ô số thứ tự góc trái trên
    f = D + f'sbt-{k}.webp'; im = Image.open(f).convert('RGB'); w, h = im.size
    im.paste((255, 255, 255), (0, 0, int(w * .2), int(h * .18))); im.save(f, quality=85)
from PIL import ImageDraw
for n in ('riben', 'hanguo', 'eluosi'):  # cờ nền trắng: thêm viền mảnh
    f = D + f'co-{n}.webp'; im = Image.open(f).convert('RGB'); ImageDraw.Draw(im).rectangle((0, 0, im.width - 1, im.height - 1), outline='#c9c9c9', width=3); im.save(f, quality=88)
for f in ('header.webp', 'nv-yaoyao.webp', 'logo.webp', 'nv-hong.webp', 'nv-mac.webp', 'm2-1ba8651059.webp'):
    if os.path.exists(cb.C + 'media/6/' + f): shutil.copy(cb.C + 'media/6/' + f, D + f)
cb.gifs(K, '人的中国法文泰这谁女朋友哪她喂姐工作还忙吗对太我们想')
cb.cau_dong_luc(K, '四海之内皆兄弟。', 'Bốn biển đều là anh em.')
print('xong', len(os.listdir(D)))
