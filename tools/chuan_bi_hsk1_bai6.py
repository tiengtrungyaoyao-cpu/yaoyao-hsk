"""Chuẩn bị tư liệu HSK 1 · Bài 6 (你的手机号是多少？) vào content/hsk-1/media/6.
Nguồn (máy cô, thư mục HSK 3.0/HSK1, chép về /home/claude/b6h1/src): âm sách 6-1…6-6,
PPT bài 6 có sẵn (6.你的手机号是多少.pptx — chưa có PPT vàng của cô; ảnh tách ở /home/claude/b6h1/img/sNNN-k.*).
(“Bài 6.pptx” ở thư mục HSK1 là bài Boya 6, không phải HSK.) SBT Bài 6 phần ngữ âm (儿化, 听读练) CHƯA có âm trên máy cô
(chỉ có “AUDIO BÀI 6 LUYỆN ĐỀ”) → khi cô gửi “AUDIO BÀI 6” thì đặt vào src/sbt6.mp3 và thêm mốc cắt ở cuối file này.
Mốc cắt âm lấy bằng tách khoảng lặng + nhận dạng giọng nói (paraformer).
Chạy: python3 tools/chuan_bi_hsk1_bai6.py"""
import os, sys, glob, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chuan_bi_hsk2 as cb
cb.C = cb.ROOT + 'content/hsk-1/'
cb.SCR = '/tmp/claude-0/s/284882285377/scratchpad/'
from chuan_bi_hsk2 import Image
S = '/home/claude/b6h1/src/'; I = '/home/claude/b6h1/img/'
K = '6'; D = cb.C + 'media/6/'
os.makedirs(D, exist_ok=True)

# ---- âm bài khóa (6-1, 6-3, 6-5) từng lời + cả bài
L = {'k1': ('6-1', [(0.67, 3.43), (4.65, 10.89), (12.38, 19.37), (19.97, 20.39)]),
     'k2': ('6-3', [(0.53, 2.89), (4.11, 6.13), (7.51, 9.33), (10.75, 12.85)]),
     'k3': ('6-5', [(0.69, 2.89), (3.69, 5.63), (6.57, 10.42), (11.32, 14.73), (15.72, 17.59), (18.39, 19.66)])}
for k, (f, spans) in L.items():
    for j, (a, b) in enumerate(spans, 1): cb.cut(K, S + f + '.mp3', a, b, f'{k}-{j}')
    cb.whole(K, S + f + '.mp3', f'{k}-all')
# ---- âm từ (lần đọc thứ nhất của bảng 生词 6-2, 6-4, 6-6)
WD = {'w-shouji': ('6-2', 0.05, 1.20), 'w-dianhua': ('6-2', 3.15, 3.95), 'w-hao': ('6-2', 6.06, 6.50),
      'w-mingtian': ('6-4', 0.05, 1.05), 'w-qu': ('6-4', 3.04, 3.48), 'w-nar': ('6-4', 5.28, 5.96), 'w-xiang': ('6-4', 7.59, 8.43),
      'w-chaoshi': ('6-4', 10.35, 11.26), 'w-mai': ('6-4', 13.38, 14.08), 'w-dongxi': ('6-4', 15.99, 16.58), 'w-xie': ('6-4', 18.58, 19.18),
      'w-niunai': ('6-4', 20.98, 22.04),
      'w-chi': ('6-6', 0.47, 1.06), 'w-wanfan': ('6-6', 3.02, 3.83), 'w-nabian': ('6-6', 6.14, 6.95), 'w-baozi': ('6-6', 9.11, 9.72),
      'w-feichang': ('6-6', 11.91, 12.86), 'w-haochi': ('6-6', 14.84, 15.81), 'w-mifan': ('6-6', 18.10, 18.96), 'w-zenme': ('6-6', 21.08, 21.71),
      'w-zuo': ('6-6', 23.88, 24.40), 'w-chuzuche': ('6-6', 26.17, 27.36), 'w-xianfandian': ('6-6', 29.66, 31.21)}
for name, (f, a, b) in WD.items(): cb.cut(K, S + f + '.mp3', a, b, name, 0.15)
for i, f in enumerate(('6-2', '6-4', '6-6'), 1): cb.whole(K, S + f + '.mp3', f'tm{i}')
# âm SBT ngữ âm (khi cô gửi): src/sbt6.mp3 → nam-er, lt-1, lt-2
if os.path.exists(S + 'sbt6.mp3'):
    for name, a, b in ():  # điền mốc khi có file
        cb.cut(K, S + 'sbt6.mp3', a, b, name, 0.0)

# ---- ảnh (PPT bài 6)
IM = {'nhom-bia': 's052-8', 'nhom-k1': 's007-6', 'nhom-k2': 's029-6', 'nhom-k3': 's052-8',
      'av-liwen': 's007-3', 'av-baijiayue': 's007-2', 'av-chentianzhong': 's029-2', 'av-wangyixue': 's052-2', 'av-liuming': 's052-4',
      'av-liuxiaoxue': 's052-6',
      'ws-chaoshi': 's002-2', 'ws-shouji': 's002-3', 'ws-niunai': 's002-4', 'ws-mifan': 's002-5', 'ws-chuzuche': 's002-6', 'ws-wanfan': 's002-7',
      'h-shouji': 's005-2', 'h-dianhua': 's005-3', 'h-hao': 's005-4', 'h-mingtian': 's013-3', 'h-qu': 's014-3', 'h-nar': 's015-4',
      'h-xiang': 's016-3', 'h-chaoshi': 's017-4', 'h-mai': 's018-3', 'h-dongxi': 's019-4', 'h-xie': 's020-3', 'h-niunai': 's022-4',
      'h-chi': 's035-2', 'h-wanfan': 's036-6', 'h-nabian': 's037-4', 'h-baozi': 's039-6', 'h-feichang': 's038-4', 'h-haochi': 's040-4',
      'h-mifan': 's039-7', 'h-zenme': 's041-4', 'h-zuo': 's042-3', 'h-chuzuche': 's043-5',
      'mr-shui': 's026-7',
      'mt-1': 's057-2', 'mt-2': 's057-3', 'mt-3': 's057-4', 'mt-4': 's057-5'}
for name, f in IM.items(): cb.img(K, glob.glob(I + f + '.*')[0], name)
for f in glob.glob(D + 'av-*.webp'):  # ảnh đại diện: cắt sát vòng tròn
    im = Image.open(f); im.crop(im.getbbox()).save(f, quality=85)
for f in glob.glob(D + 'ws-*.webp'):  # 热身: 6 ảnh → cắt cùng tỉ lệ 4:3, không méo
    im = Image.open(f); w, h = im.size; tw_ = min(w, int(h * 4 / 3)); th = int(tw_ * 3 / 4)
    im.crop(((w - tw_) // 2, (h - th) // 2, (w - tw_) // 2 + tw_, (h - th) // 2 + th)).save(f, quality=85)
# ảnh chung lấy từ HSK 1 Bài 5 (đầu trang, logo, YAOYAO, chibi)
for f in ('header.webp', 'nv-yaoyao.webp', 'logo.webp', 'nv-hong.webp', 'nv-mac.webp'):
    if os.path.exists(cb.C + 'media/5/' + f): shutil.copy(cb.C + 'media/5/' + f, D + f)
# chữ chạy (GIF bút thuận vàng)
cb.gifs(K, '手机电话号明天去哪儿想超市买东西些牛奶吃晚饭那边包子非常好米怎么坐出租车西安店')
cb.cau_dong_luc(K, '民以食为天。', 'Có thực mới vực được đạo.')
print('xong', len(os.listdir(D)))
