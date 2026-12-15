"""Chuẩn bị tư liệu HSK 2 Bài 3 (我想去西安旅游): âm sách 3-1…3-8, ảnh PPT vàng của cô (tách ở /home/claude/b3/img), chữ chạy, câu động lực."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chuan_bi_hsk2 import *
K = '3'; I = '/home/claude/b3/img/'
os.makedirs(C + 'media/3', exist_ok=True)
lines(K, 3, {'k1': [(1.02, 2.52), (3.48, 7.50), (8.29, 10.98), (11.62, 14.95), (15.33, 15.82)],
             'k2': [(0.94, 3.66), (5.16, 8.22), (9.85, 10.87), (12.43, 13.64), (15.26, 19.08)],
             'k3': [(1.34, 3.91), (5.37, 5.83), (7.31, 9.69), (11.31, 17.00), (18.78, 20.37), (22.20, 26.67)],
             'k4': [(0.84, 3.94), (4.71, 9.69), (10.91, 15.31)]})
words(K, {'w-huilai': ('3-2', 0.85, 1.56), 'w-zhème': ('3-2', 3.95, 4.48), 'w-wan': ('3-2', 6.49, 6.98),
          'w-yiqi': ('3-4', 0.65, 1.58), 'w-chuqu': ('3-4', 3.98, 5.15),
          'w-xi': ('3-6', 0.80, 1.47), 'w-ziji': ('3-6', 3.34, 4.21), 'w-na': ('3-6', 6.14, 6.62), 'w-shou': ('3-6', 8.19, 8.75),
          'w-weishenme': ('3-6', 11.92, 12.92), 'w-bucuo': ('3-6', 13.52, 14.29),
          'w-song': ('3-8', 0.54, 1.11), 'w-huiqu': ('3-8', 2.97, 3.67), 'w-mei': ('3-8', 5.61, 6.27), 'w-lei': ('3-8', 7.75, 8.46)})
os.rename(C + 'media/3/w-zhème.mp3', C + 'media/3/w-zheme.mp3')
for i, f in enumerate(('3-2', '3-4', '3-6', '3-8'), 1): whole(K, MP3 + f + '.mp3', f'tm{i}')
IM = {'nhom-bia': 's085-3', 'nhom-k1': 's014-0', 'nhom-k2': 's030-0', 'nhom-k3': 's044-0', 'nhom-k4': 's066-0',
      'ws-1': 's006-2', 'ws-2': 's006-3', 'ws-3': 's006-4', 'ws-4': 's006-5', 'h-xian': 's008-1',
      'h-huilai': 's019-2', 'h-zheme': 's020-2', 'h-wan': 's021-2', 'h-yiqi': 's035-2', 'h-chuqu': 's036-2',
      'h-xi': 's050-2', 'h-ziji': 's051-2', 'h-na': 's052-2', 'h-shou': 's053-2', 'h-weishenme': 's054-2', 'h-bucuo': 's055-2',
      'h-song': 's070-2', 'h-huiqu': 's071-2', 'h-mei': 's072-2', 'h-lei': 's073-2',
      'mt-1': 's082-2', 'mt-2': 's082-3', 'mt-3': 's083-2', 'mt-4': 's083-3', 'vh-xian': 's085-2',
      'av-wangyixue': 's016-1', 'av-liuming': 's016-2'}
for name, f in IM.items(): img(K, glob.glob(I + f + '.*')[0], name)
gifs(K, '西安回来这么完一起出去洗自己拿手为什么不错送回去每累汉家')
khung(K)
import shutil
if not os.path.exists(C + 'media/3/w-xian.mp3'): cut(K, MP3 + '3-5.mp3', 19.85, 20.37, 'w-xian', 0.03)
cau_dong_luc(K, '世界那么大，我想去看看。', 'Thế giới rộng lớn như vậy, tôi muốn đi xem thử.')
print('xong', len(os.listdir(C + 'media/3')))
