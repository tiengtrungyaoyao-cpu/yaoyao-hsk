"""Chuẩn bị tư liệu HSK 2 Bài 1 (她请我们吃了北京烤鸭): âm sách 1-1…1-8, ảnh PPT vàng của cô (đã tách ở /home/claude/b1/img), chữ chạy, câu động lực."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chuan_bi_hsk2 import *
K = '1'; I = '/home/claude/b1/img/'
lines(K, 1, {'k1': [(0.74, 4.28), (5.74, 8.64), (10.01, 14.22), (15.77, 22.37), (23.89, 24.76), (25.97, 26.60)],
             'k2': [(0.53, 2.53), (3.25, 6.41), (7.82, 9.52), (10.97, 13.49), (14.98, 18.48), (20.35, 21.97)],
             'k3': [(0.16, 6.45), (7.62, 11.41), (12.97, 14.57), (16.12, 22.98), (24.29, 26.87), (28.40, 29.90)],
             'k4': [(0.52, 5.88), (6.74, 11.70), (12.55, 16.89)]})
words(K, {'w-jiu': ('1-2', 1.77, 2.27), 'w-gei': ('1-2', 2.82, 3.38), 'w-rang': ('1-2', 5.07, 5.58), 'w-jie': ('1-2', 8.33, 8.89),
          'w-ci': ('1-4', 0.67, 1.23), 'w-lvyou': ('1-4', 2.86, 3.66),
          'w-bangmang': ('1-6', 0.49, 1.29), 'w-buhaoyisi': ('1-6', 3.73, 4.67), 'w-yijing': ('1-6', 7.18, 7.94), 'w-na': ('1-6', 9.97, 10.38),
          'w-jieshao': ('1-8', 0.42, 1.17), 'w-youshi': ('1-8', 3.04, 3.96), 'w-dong': ('1-8', 5.86, 6.56), 'w-yisi': ('1-8', 8.19, 8.84),
          'w-kaoya': ('1-8', 10.77, 12.02)})
for i, f in enumerate(('1-2', '1-4', '1-6', '1-8'), 1): whole(K, MP3 + f + '.mp3', f'tm{i}')
IM = {'nhom-bia': 's002-0.jpg', 'nhom-k1': 's012-0.jpg', 'nhom-k2': 's030-0.jpg', 'nhom-k3': 's045-0.jpg', 'nhom-k4': 's063-0.jpg',
      'ws-1': 's004-2.png', 'ws-2': 's004-3.png', 'ws-3': 's004-4.png', 'ws-4': 's004-5.png', 'h-kaoya': 's006-1.jpg',
      'h-jiu': 's017-2.png', 'h-gei': 's018-2.png', 'h-rang': 's019-2.jpg', 'h-jie': 's020-2.jpg', 'h-ci': 's035-2.png', 'h-lvyou': 's036-2.jpg',
      'h-bangmang': 's050-2.jpg', 'h-buhaoyisi': 's051-2.jpg', 'h-yijing': 's052-2.png', 'h-na': 's053-2.png', 'h-jieshao': 's067-2.jpg',
      'h-youshi': 's068-2.png', 'h-dong': 's069-2', 'h-yisi': 's070-2.png', 'mt-1': 's079-2.jpg', 'mt-2': 's079-3.jpg', 'mt-3': 's080-2.jpg', 'mt-4': 's080-3.png',
      'av-baijiayue': 's014-1.png', 'av-wangyixue': 's014-2.png', 'av-anni': 's032-4.png', 'av-chentianzhong': 's047-1.png'}
for k, (n, f) in enumerate(zip(['feiji', 'huoche', 'ditie', 'chuzuche', 'gongjiaoche', 'zixingche', 'motuoche'], range(2, 9))): IM['mr-' + n] = f's086-{f}'
for n, f in zip(['jiaozi', 'baozi', 'miantiao', 'huoguo', 'xiaolongbao'], range(3, 8)): IM['mr-' + n] = f's087-{f}'
import glob
for name, f in IM.items():
    src = glob.glob(I + f + ('*' if '.' not in f else ''))[0]
    img(K, src, name)
gifs(K, '就给让接次旅游帮忙不好意思已经那介绍有时懂意思北京烤鸭打冷')
khung(K)
cau_dong_luc(K, '有朋自远方来，不亦乐乎？', 'Có bạn từ phương xa đến, chẳng phải vui lắm sao?')
print('xong', len(os.listdir(C + 'media/1')))
