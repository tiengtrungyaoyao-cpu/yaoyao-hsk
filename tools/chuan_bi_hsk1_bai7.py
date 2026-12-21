"""Chuẩn bị tư liệu HSK 1 · Bài 7 (我晚上六点半下班) vào content/hsk-1/media/7.
Nguồn (máy cô, thư mục HSK 3.0/HSK1, chép về /home/claude/b7h1/src): âm sách 7-1…7-6, PPT bài 7 có sẵn
(7.我晚上六点半下班.pptx — chưa có PPT vàng của cô; ảnh tách ở /home/claude/b7h1/img/sNNN-k.*).
Mốc cắt âm: tách khoảng lặng + nhận dạng giọng nói (paraformer). Cô chốt 21/12/2026: không có slide ngữ âm đầu bài.
Chạy: python3 tools/chuan_bi_hsk1_bai7.py"""
import os, sys, glob, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chuan_bi_hsk2 as cb
cb.C = cb.ROOT + 'content/hsk-1/'
cb.SCR = '/tmp/claude-0/s/284882285377/scratchpad/'
from chuan_bi_hsk2 import Image
S = '/home/claude/b7h1/src/'; I = '/home/claude/b7h1/img/'
K = '7'; D = cb.C + 'media/7/'
os.makedirs(D, exist_ok=True)

L = {'k1': ('7-1', [(0.84, 2.02), (3.68, 5.34), (6.57, 9.07), (10.59, 13.26)]),
     'k2': ('7-3', [(0.81, 5.04), (6.47, 9.06), (10.71, 12.39), (13.63, 17.83)]),
     'k3': ('7-5', [(0.64, 1.95), (2.98, 4.00), (5.07, 6.96), (7.97, 9.98), (11.10, 13.63), (14.64, 17.11)])}
for k, (f, spans) in L.items():
    for j, (a, b) in enumerate(spans, 1): cb.cut(K, S + f + '.mp3', a, b, f'{k}-{j}')
    cb.whole(K, S + f + '.mp3', f'{k}-all')
WD = {'w-xianzai': ('7-2', 0.40, 1.43), 'w-dian': ('7-2', 3.46, 4.13), 'w-zaoshang': ('7-2', 5.76, 6.38), 'w-shangwu': ('7-2', 8.44, 9.39),
      'w-fen': ('7-2', 11.52, 12.04), 'w-ke': ('7-2', 13.49, 14.05), 'w-xiawu': ('7-2', 15.47, 16.46), 'w-jian': ('7-2', 18.48, 18.90),
      'w-ba': ('7-2', 20.55, 20.95),
      'w-dianyingyuan': ('7-4', 0.40, 1.45), 'w-kan': ('7-4', 3.93, 4.41), 'w-dianying': ('7-4', 6.28, 7.24), 'w-shi': ('7-4', 9.25, 9.80),
      'w-shangke': ('7-4', 11.63, 12.65), 'w-ne': ('7-4', 14.80, 15.10), 'w-ban': ('7-4', 18.10, 18.54), 'w-xiake': ('7-4', 19.21, 20.18),
      'w-zai': ('7-6', 0.47, 0.96), 'w-jia': ('7-6', 2.84, 3.36), 'w-li': ('7-6', 6.88, 7.42), 'w-wanshang': ('7-6', 10.88, 11.52),
      'w-yiyuan': ('7-6', 13.88, 14.61), 'w-shangban': ('7-6', 16.85, 17.73), 'w-dian4': ('7-6', 20.13, 20.65), 'w-cai': ('7-6', 22.46, 23.09),
      'w-fenzhong': ('7-6', 24.77, 25.67), 'w-hou': ('7-6', 28.39, 29.03)}
for name, (f, a, b) in WD.items(): cb.cut(K, S + f + '.mp3', a, b, name, 0.15)
for i, f in enumerate(('7-2', '7-4', '7-6'), 1): cb.whole(K, S + f + '.mp3', f'tm{i}')

IM = {'nhom-bia': 's060-4', 'nhom-k1': 's022-2', 'nhom-k2': 's043-2', 'nhom-k3': 's060-4',
      'av-baijiayue': 's022-3', 'av-anni': 's022-4', 'av-liwen': 's043-5', 'av-wangyixue': 's060-2', 'av-liuming': 's060-5',
      'ws-1': 's002-4', 'ws-2': 's002-1', 'ws-3': 's002-5', 'ws-4': 's002-6', 'ws-5': 's002-2', 'ws-6': 's002-7',
      'h-xianzai': 's007-4', 'h-dian': 's006-4', 'h-zaoshang': 's008-5', 'h-shangwu': 's008-6', 'h-fen': 's017-1', 'h-ke': 's011-3',
      'h-xiawu': 's008-7', 'h-jian': 's012-3', 'h-ba': 's013-3', 'h-kan': 's027-3', 'h-dianying': 's028-5', 'h-shi': 's029-3',
      'h-shangke': 's030-5', 'h-ne': 's031-3', 'h-ban': 's032-3', 'h-xiake': 's024-2', 'h-zai': 's050-2', 'h-jia': 's048-3',
      'h-li': 's051-2', 'h-wanshang': 's052-4', 'h-yiyuan': 's053-4', 'h-shangban': 's054-4', 'h-dian4': 's055-3', 'h-cai': 's056-3',
      'h-fenzhong': 's057-4', 'h-hou': 's058-3',
      'mt-1': 's067-2', 'mt-2': 's066-2', 'mt-3': 's068-2', 'mt-4': 's069-2'}
for name, f in IM.items(): cb.img(K, glob.glob(I + f + '.*')[0], name)
for f in glob.glob(D + 'av-*.webp'):
    im = Image.open(f); im.crop(im.getbbox()).save(f, quality=85)
for k in range(1, 7):  # đồng hồ 热身: xoá số thứ tự in ở góc trái trên của ảnh PPT
    f = D + f'ws-{k}.webp'; im = Image.open(f).convert('RGBA'); w, h = im.size
    im.paste((0, 0, 0, 0), (0, 0, int(w * .09), int(h * .1))); im.crop(im.getbbox()).save(f, quality=90)
for f in ('header.webp', 'nv-yaoyao.webp', 'logo.webp', 'nv-hong.webp', 'nv-mac.webp', 'm2-1ba8651059.webp'):
    if os.path.exists(cb.C + 'media/6/' + f): shutil.copy(cb.C + 'media/6/' + f, D + f)
shutil.copy(D + 'nv-yaoyao.webp', D + 'h-dianyingyuan.webp')   # 电影院: PPT không có ảnh riêng → YAOYAO
cb.gifs(K, '现在点早上午分课下见吧电影院看事呢半在家里晚医班店菜钟后')
cb.cau_dong_luc(K, '一寸光阴一寸金。', 'Một tấc thời gian là một tấc vàng.')
print('xong', len(os.listdir(D)))
