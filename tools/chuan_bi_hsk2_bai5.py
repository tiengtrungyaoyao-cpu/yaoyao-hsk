"""Chuẩn bị tư liệu HSK 2 Bài 5 (第一次去中国朋友家): âm sách 5-1…5-8, ảnh PPT vàng của cô (tách ở /home/claude/b5/img), chữ chạy, câu động lực."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chuan_bi_hsk2 import *
K = '5'; I = '/home/claude/b5/img/'
os.makedirs(C + 'media/5', exist_ok=True)
lines(K, 5, {'k1': [(0.90, 6.20), (7.50, 9.90), (10.80, 13.50), (14.55, 16.15), (17.45, 18.60), (19.95, 23.75)],
             'k2': [(0.50, 8.55), (8.90, 10.25), (10.70, 17.65), (18.85, 21.95), (22.95, 24.65), (25.50, 28.95), (29.85, 33.70), (34.75, 38.15)],
             'k3': [(0.60, 3.20), (4.40, 7.15), (8.30, 12.40), (12.85, 16.50), (17.95, 20.40), (22.20, 27.05), (28.40, 33.00)],
             'k4': [(0.40, 4.15), (4.75, 10.65), (11.50, 16.20)]})
words(K, {'w-kuai': ('5-2', 0.78, 1.32), 'w-xialai': ('5-2', 3.31, 4.26), 'w-shanglai': ('5-2', 6.07, 7.06), 'w-shangqu': ('5-2', 9.42, 10.31),
          'w-xiamian': ('5-2', 12.39, 13.07), 'w-mian': ('5-2', 16.61, 17.57), 'w-deng': ('5-2', 17.85, 18.47), 'w-yihuir': ('5-2', 20.55, 21.46),
          'w-xiaqu': ('5-2', 23.85, 24.80), 'w-jinlai': ('5-4', 0.59, 1.48), 'w-yeye': ('5-4', 3.62, 4.34), 'w-nainai': ('5-4', 6.19, 6.91),
          'w-liwu': ('5-4', 8.61, 9.48), 'w-zhunbei': ('5-4', 11.82, 12.71), 'w-naicha': ('5-6', 0.42, 1.37), 'w-gen': ('5-6', 3.41, 3.90),
          'w-zou': ('5-8', 0.58, 1.27), 'w-jiudian': ('5-8', 2.89, 3.84)})
for i, f in enumerate(('5-2', '5-4', '5-6', '5-8'), 1): whole(K, MP3 + f + '.mp3', f'tm{i}')
IM = {'nhom-bia': 's002-1', 'nhom-k1': 's013-1', 'nhom-k2': 's040-1', 'nhom-k3': 's061-1', 'nhom-k4': 's077-1',
      'ws-liwu': 's006-3', 'ws-nainai': 's006-4', 'ws-jiudian': 's006-5', 'ws-yeye': 's006-6',
      'wq-jinlai': 's007-3', 'wq-guolai': 's007-4', 'wq-jinqu': 's007-5', 'wq-xialai': 's007-6', 'wq-guoqu': 's007-7', 'wq-xiaqu': 's007-8',
      'h-kuai': 's019-3', 'h-xialai': 's020-3', 'h-shanglai': 's021-3', 'h-shangqu': 's022-3', 'h-xiamian': 's023-3', 'h-mian': 's024-3',
      'h-deng': 's025-3', 'h-yihuir': 's026-3', 'h-xiaqu': 's027-3', 'h-jinlai': 's047-3', 'h-yeye': 's051-3', 'h-nainai': 's052-3',
      'h-liwu': 's053-3', 'h-zhunbei': 's054-3', 'h-naicha': 's068-3', 'h-gen': 's069-3', 'h-zou': 's081-3', 'h-jiudian': 's082-3',
      'mt-1': 's089-3', 'mt-2': 's089-4', 'mt-3': 's090-3', 'mt-4': 's090-4',
      'av-anni': 's015-5', 'av-baijiayue': 's015-6', 'av-wangyixue': 's042-5', 'av-liuyeye': 's043-6',
      'ch-yeye': 's092-3', 'ch-nainai': 's092-4', 'ch-waigong': 's092-5', 'ch-waipo': 's092-6', 'ch-gege': 's092-9', 'ch-jiejie': 's092-10'}
for name, f in IM.items(): img(K, glob.glob(I + f + '.*')[0], name)
from PIL import Image
for f in glob.glob(C + 'media/5/wq-*.webp'):  # 热身 2: 6 ảnh một hàng → cắt vuông cho ảnh to, không méo
    im = Image.open(f); w, h = im.size; q = min(w, h)
    if w != h: im.crop(((w - q) // 2, (h - q) // 2, (w - q) // 2 + q, (h - q) // 2 + q)).save(f, quality=85)
img(K, ROOT + 'img/nv/liu.webp', 'ch-shushu'); img(K, ROOT + 'img/nv/dao.webp', 'ch-ayi')
gifs(K, '快下来上去面等一会儿进爷奶礼物准备茶跟走酒店')
khung(K)
cau_dong_luc(K, '礼轻情意重。', 'Quà nhẹ mà tình nặng.')
print('xong', len(os.listdir(C + 'media/5')))
