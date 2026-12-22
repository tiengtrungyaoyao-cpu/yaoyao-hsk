"""Chuẩn bị tư liệu HSK 2 Bài 7 (他篮球打得很好): âm sách 7-1…7-8, ảnh PPT bản cam NXB (tách ở /home/claude/b7/img, tên sNNN-k),
tranh 看图说话 cắt từ sách bản nét tr.063 (mt-1…4), chữ chạy, câu động lực. Chưa có PPT vàng của cô cho Bài 7."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chuan_bi_hsk2 import *
K = '7'; I = '/home/claude/b7/img/'
os.makedirs(C + 'media/7', exist_ok=True)
lines(K, 7, {'k1': [(0.61, 4.25), (5.99, 11.17), (12.77, 16.28), (18.07, 20.23), (21.13, 22.89)],
             'k2': [(0.54, 4.03), (4.76, 5.43), (6.42, 8.04), (9.25, 15.32), (16.04, 17.43), (18.09, 19.70)],
             'k3': [(0.80, 2.48), (3.31, 4.60), (5.40, 8.00), (8.72, 11.55), (12.95, 14.69), (15.55, 18.36)],
             'k4': [(0.63, 2.30), (3.22, 7.38), (8.53, 15.48), (16.49, 18.88)]})
words(K, {'w-cong': ('7-2', 0.58, 1.23), 'w-wang': ('7-2', 2.89, 3.64), 'w-pao': ('7-2', 5.55, 6.28), 'w-da': ('7-2', 7.89, 8.53), 'w-lanqiu': ('7-2', 10.05, 11.08),
          'w-yundong': ('7-4', 0.29, 1.23), 'w-ti': ('7-4', 3.09, 3.67), 'w-zuqiu': ('7-4', 5.26, 6.30), 'w-qiu': ('7-4', 8.17, 8.86), 'w-de': ('7-4', 10.55, 10.78),
          'w-paobu': ('7-6', 0.56, 1.42), 'w-youyong': ('7-6', 3.26, 4.38), 'w-you': ('7-6', 6.40, 6.99),
          'w-aihao': ('7-8', 0.40, 1.28), 'w-kaishi': ('7-8', 3.60, 4.69)})
for i, f in enumerate(('7-2', '7-4', '7-6', '7-8'), 1): whole(K, MP3 + f + '.mp3', f'tm{i}')


def cat_goc(src, name, trai=False):
    """ảnh 热身 của PPT bị khoét góc trên trái (ô số thứ tự): cắt bỏ dải trên (hoặc dải trái) + viền trong suốt, không kéo méo"""
    im = Image.open(src).convert('RGBA'); w, h = im.size
    im = im.crop((int(w * .21), 5, w - 5, h - 6) if trai else (5, int(h * .24), w - 5, h - 6)); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, (0, 0), im)
    bg.save(C + f'media/{K}/{name}.webp', quality=88)


for f, n in (('s004-1', 'ws-lanqiu'), ('s004-2', 'ws-paobu'), ('s004-3', 'ws-youyong'), ('s004-4', 'ws-zuqiu')): cat_goc(I + f + '.png', n, n in ('ws-paobu', 'ws-youyong'))
IM = {'nhom-bia': 's002-1', 'nhom-k1': 's006-3', 'nhom-k2': 's020-2', 'nhom-k3': 's034-1', 'nhom-k4': 's044-1',
      'h-wang': 's011-2', 'h-pao': 's012-2', 'h-da': 's013-2', 'h-lanqiu': 's014-3', 'h-yundong': 's024-3', 'h-ti': 's025-2', 'h-zuqiu': 's026-3',
      'h-youyong': 's039-3', 'h-kaishi': 's048-3'}
for name, f in IM.items(): img(K, glob.glob(I + f + '.*')[0], name)
for src, name in (('3/h-huiqu', 'h-cong'), ('1/h-lvyou', 'h-aihao'), ('1/av-chentianzhong', 'av-chentianzhong'), ('5/av-anni', 'av-anni'), ('5/av-baijiayue', 'av-baijiayue')):
    shutil.copy(C + f'media/{src}.webp', C + f'media/{K}/{name}.webp')
for a, b in (('ws-zuqiu', 'h-qiu'), ('ws-paobu', 'h-paobu'), ('ws-youyong', 'h-you')): shutil.copy(C + f'media/{K}/{a}.webp', C + f'media/{K}/{b}.webp')
# tranh 看图说话 sách tr.063: bản 新HSK2教程.pdf nét nhất (đã đối chiếu đúng 4 tranh của bản Việt)
from btvn_hsk2 import crop_net
for i, (x, y) in enumerate(((139, 145), (393, 145), (139, 310), (393, 310)), 1):
    crop_net(K, 63, ((x + 3) / 700, (y + 3) / 990, (x + 224) / 700, (y + 108) / 990), f'mt-{i}', pdf='/mnt/user-data/uploads/HSK2/PPT NEW HSK2/新HSK2教程.pdf', lech=16, xoay=180, thu_muc='')
# từ vựng mở rộng theo chủ đề MÔN BÓNG: tranh chibi trong PPT Boya Bài 24 của cô (slide 20–22, tách ở /home/claude/b24/img; cô gửi 22/12/2026)
B24 = '/home/claude/b24/img/'
for name, f in {'zuqiu': 's020-1', 'lanqiu': 's020-2', 'yumaoqiu': 's020-3', 'wangqiu': 's021-1', 'pingpangqiu': 's021-2', 'paiqiu': 's021-3', 'gaoerfuqiu': 's022-1', 'pikeqiu': 's022-2'}.items():
    if os.path.exists(B24 + f + '.png'):
        im = Image.open(B24 + f + '.png').convert('RGBA'); im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox())
        im.thumbnail((900, 900)); im.save(C + f'media/{K}/mr-{name}.webp', quality=88)
gifs(K, '从往跑打篮球运动踢足得步游泳爱好开始')
khung(K)
cau_dong_luc(K, '生命在于运动。', 'Sức sống nằm ở sự vận động.')
print('xong', len(os.listdir(C + 'media/7')))
