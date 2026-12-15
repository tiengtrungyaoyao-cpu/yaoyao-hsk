"""Chuẩn bị tư liệu HSK 2 Bài 2 (还是打车去北大吧): âm sách 2-1…2-8, ảnh PPT vàng của cô (tách ở /home/claude/b2/img), chữ chạy, câu động lực."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chuan_bi_hsk2 import *
K = '2'; I = '/home/claude/b2/img/'
os.makedirs(C + 'media/2', exist_ok=True)
lines(K, 2, {'k1': [(0.57, 4.55), (5.11, 7.72), (8.83, 10.17), (11.17, 11.96), (12.81, 16.55), (17.60, 19.09)],
             'k2': [(0.92, 2.82), (3.85, 7.81), (9.19, 10.70), (11.44, 18.34), (19.53, 21.30), (22.83, 26.30)],
             'k3': [(0.58, 4.51), (5.42, 8.38), (9.45, 12.16), (13.00, 16.95), (17.61, 20.20), (21.97, 25.89)],
             'k4': [(0.69, 4.12), (4.96, 10.76), (11.52, 14.55)]})
words(K, {'w-gongjiaoche': ('2-2', 0.68, 1.69), 'w-dan': ('2-2', 3.90, 4.27), 'w-chezhan': ('2-2', 5.84, 6.58), 'w-yuan': ('2-2', 8.45, 9.08),
          'w-dache': ('2-2', 10.81, 11.55), 'w-haishi': ('2-2', 13.79, 14.44), 'w-beida': ('2-2', 16.54, 17.76),
          'w-a': ('2-4', 0.42, 0.69), 'w-wan': ('2-4', 3.02, 3.52), 'w-ming': ('2-4', 5.31, 5.90), 'w-wangshang': ('2-4', 7.69, 8.33),
          'w-waiguo': ('2-4', 10.37, 11.20), 'w-jian': ('2-4', 13.16, 13.64), 'w-jiaoshi': ('2-4', 15.29, 16.08),
          'w-piao': ('2-6', 0.95, 1.49), 'w-bie': ('2-6', 4.43, 4.94), 'w-guolai': ('2-8', 0.83, 1.61)})
for i, f in enumerate(('2-2', '2-4', '2-6', '2-8'), 1): whole(K, MP3 + f + '.mp3', f'tm{i}')
IM = {'nhom-bia': 's008-1', 'nhom-k1': 's014-0', 'nhom-k2': 's034-0', 'nhom-k3': 's058-0', 'nhom-k4': 's073-0',
      'ws-1': 's006-2', 'ws-2': 's006-3', 'ws-3': 's006-4', 'ws-4': 's006-5', 'h-beida': 's008-1',
      'h-gongjiaoche': 's019-2', 'h-dan': 's020-2', 'h-chezhan': 's021-2', 'h-yuan': 's022-2', 'h-dache': 's023-2', 'h-haishi': 's024-2',
      'h-a': 's040-2', 'h-wan': 's041-2', 'h-ming': 's042-2', 'h-wangshang': 's043-2', 'h-waiguo': 's044-2', 'h-jian': 's045-2', 'h-jiaoshi': 's046-2',
      'h-piao': 's063-2', 'h-bie': 's064-2', 'h-guolai': 's077-2', 'mt-1': 's085-2', 'mt-2': 's085-3', 'mt-3': 's086-2', 'mt-4': 's086-3',
      'mr-ditu': 's089-2', 'vh-beida': 's088-2', 'av-baijiayue': 's016-1', 'av-fuwuyuan': 's016-2', 'av-anni': 's036-2'}
for name, f in IM.items(): img(K, glob.glob(I + f + '.*')[0], name, 1600 if name == 'mr-ditu' else 1200)
gifs(K, '北京大学公交车但站远打还是啊万名网上外国间教室票别过来门问')
khung(K)
cau_dong_luc(K, '读万卷书，行万里路。', 'Đọc vạn quyển sách, đi vạn dặm đường.')
print('xong', len(os.listdir(C + 'media/2')))
