"""Chuẩn bị tư liệu HSK 2 Bài 4 (你穿红色的很好看): âm sách 4-1…4-8, ảnh PPT vàng của cô (tách ở /home/claude/b4/img), chữ chạy, câu động lực."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chuan_bi_hsk2 import *
K = '4'; I = '/home/claude/b4/img/'
os.makedirs(C + 'media/4', exist_ok=True)
lines(K, 4, {'k1': [(0.70, 4.13), (4.89, 6.94), (8.10, 9.41), (10.42, 12.69), (13.78, 15.12), (16.30, 16.98)],
             'k2': [(0.55, 3.47), (5.12, 8.91), (10.43, 12.06), (13.51, 18.40), (20.51, 24.02), (25.42, 28.43)],
             'k3': [(0.34, 2.53), (3.38, 7.21), (8.33, 9.78), (10.85, 15.57), (16.44, 17.15), (18.07, 20.93)],
             'k4': [(0.75, 7.56), (8.04, 10.59), (11.39, 18.42)]})
words(K, {'w-guo': ('4-2', 0.32, 0.75), 'w-shangchang': ('4-2', 2.71, 3.90), 'w-jinqu': ('4-2', 5.95, 6.67), 'w-tiao': ('4-2', 8.54, 9.10), 'w-kuzi': ('4-2', 10.71, 11.41),
          'w-baise': ('4-4', 0.40, 1.24), 'w-yinwei': ('4-4', 3.84, 4.60), 'w-shi': ('4-4', 6.70, 7.25), 'w-hongse': ('4-4', 10.29, 11.16), 'w-suoyi': ('4-4', 11.53, 12.52),
          'w-shubao': ('4-6', 0.87, 1.88), 'w-guoqu': ('4-6', 3.78, 4.54), 'w-lvse': ('4-6', 6.55, 7.45), 'w-heise': ('4-6', 9.36, 10.36), 'w-geng': ('4-6', 12.48, 12.93),
          'w-yanse': ('4-8', 0.53, 1.41)})
for i, f in enumerate(('4-2', '4-4', '4-6', '4-8'), 1): whole(K, MP3 + f + '.mp3', f'tm{i}')
IM = {'nhom-bia': 's036-0', 'nhom-k1': 's016-0', 'nhom-k2': 's036-0', 'nhom-k3': 's057-0', 'nhom-k4': 's077-0',
      'ws-1': 's008-2', 'ws-2': 's008-3', 'ws-3': 's008-4', 'ws-4': 's008-5',
      'h-guo': 's021-2', 'h-shangchang': 's025-2', 'h-jinqu': 's026-2', 'h-tiao': 's028-2', 'h-kuzi': 's029-2', 'h-baise': 's042-2', 'h-yinwei': 's043-2',
      'h-suoyi': 's044-2', 'h-shi': 's048-2', 'h-hongse': 's049-2', 'h-chuan': 's050-2', 'h-shubao': 's063-2', 'h-guoqu': 's064-2', 'h-lvse': 's065-2',
      'h-heise': 's066-2', 'h-geng': 's067-2', 'h-yanse': 's081-2', 'mt-1': 's087-2', 'mt-2': 's087-3', 'mt-3': 's088-2', 'mt-4': 's088-3',
      'av-liuxiaoxue': 's018-4', 'av-wangyixue': 's018-5'}
for n, k in zip(['hong', 'bai', 'hei', 'lv', 'huang', 'lan', 'fen', 'zi'], range(2, 10)): IM['ys-' + n] = f's090-{k}'
for n, k in zip(['kuzi', 'qunzi', 'chenshan', 'txu', 'waitao', 'xie', 'maozi', 'shubao'], range(2, 10)): IM['yf-' + n] = f's092-{k}'
for name, f in IM.items(): img(K, glob.glob(I + f + '.*')[0], name)
gifs(K, '过商场进去条裤子白色因为所以试红穿书包绿黑更颜场块')
khung(K)
from skills_audio import synth
if not os.path.exists(C + 'media/4/w-chuan.mp3'): synth('穿，', 'F', C + 'media/4/w-chuan.mp3')  # âm sách không có 穿 (từ mở rộng): đọc máy, kiểm ASR
cau_dong_luc(K, '百闻不如一见。', 'Trăm nghe không bằng một thấy.')
print('xong', len(os.listdir(C + 'media/4')))
