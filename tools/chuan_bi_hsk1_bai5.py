"""Chuẩn bị tư liệu HSK 1 · Bài 5 (今天我休息) vào content/hsk-1/media/5.
Nguồn (máy cô, thư mục HSK 3.0/HSK1, chép về /home/claude/b5h1/src): âm sách 5-1…5-6, âm SBT “AUDIO BÀI 5.m4a” (ngữ âm + 听读练),
PPT bài 5 có sẵn (5.今天我休息.pptx — chưa có PPT vàng của cô; ảnh tách ở /home/claude/b5h1/img/sNNN-k.*).
Mốc cắt âm lấy bằng tách khoảng lặng + nhận dạng giọng nói (paraformer), đã nghe kiểm.
Chạy: python3 tools/chuan_bi_hsk1_bai5.py"""
import os, sys, glob, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chuan_bi_hsk2 as cb
cb.C = cb.ROOT + 'content/hsk-1/'
cb.SCR = '/tmp/claude-0/s/490152559302/scratchpad/'
from chuan_bi_hsk2 import Image
S = '/home/claude/b5h1/src/'; I = '/home/claude/b5h1/img/'
K = '5'; D = cb.C + 'media/5/'
os.makedirs(D, exist_ok=True)

# ---- âm bài khóa (5-1, 5-3, 5-5) từng lời + cả bài
L = {'k1': ('5-1', [(0.60, 1.62), (2.32, 3.80), (4.66, 5.68), (6.48, 9.42)]),
     'k2': ('5-3', [(0.40, 1.56), (2.56, 3.30), (4.16, 5.28), (6.22, 12.18)]),
     'k3': ('5-5', [(0.76, 2.30), (2.82, 3.36), (4.36, 5.84), (6.38, 8.56), (9.36, 10.08), (10.58, 11.78)])}
for k, (f, spans) in L.items():
    for j, (a, b) in enumerate(spans, 1): cb.cut(K, S + f + '.mp3', a, b, f'{k}-{j}')
    cb.whole(K, S + f + '.mp3', f'{k}-all')
# ---- âm từ (lần đọc thứ nhất của bảng 生词 5-2, 5-4, 5-6)
WD = {'w-jintian': ('5-2', 0.60, 1.50), 'w-hao': ('5-2', 3.34, 3.86), 'w-yue': ('5-2', 5.58, 6.14), 'w-ri': ('5-2', 7.98, 8.46),
      'w-xingqi': ('5-2', 10.42, 11.32), 'w-xingqiri': ('5-2', 13.24, 14.62), 'w-xingqitian': ('5-2', 16.94, 18.40), 'w-xiuxi': ('5-2', 20.84, 21.62),
      'w-hui': ('5-4', 0.50, 0.90), 'w-zuofan': ('5-4', 2.92, 3.82), 'w-zuo': ('5-4', 5.88, 6.38), 'w-miantiaor': ('5-4', 8.36, 9.42),
      'w-jiaozi': ('5-4', 11.68, 12.38), 'w-yixie': ('5-4', 14.42, 15.28), 'w-cai': ('5-4', 17.28, 17.78),
      'w-xiaban': ('5-6', 0.26, 1.14), 'w-xin': ('5-6', 3.30, 3.84), 'w-diannao': ('5-6', 5.54, 6.46), 'w-zhen': ('5-6', 8.48, 9.00),
      'w-haokan': ('5-6', 10.70, 11.52), 'w-xihuan': ('5-6', 13.40, 14.10), 'w-ta': ('5-6', 16.36, 16.80)}
for name, (f, a, b) in WD.items(): cb.cut(K, S + f + '.mp3', a, b, name, 0.15)
for i, f in enumerate(('5-2', '5-4', '5-6'), 1): cb.whole(K, S + f + '.mp3', f'tm{i}')
# ---- âm SBT: ngữ âm (不 / 一 biến điệu) + 听读练 1–3
SBT = S + 'sbt5.m4a'
for name, a, b in (('nam-bu', 0.0, 18.4), ('nam-yi1', 18.6, 36.4), ('nam-yi2', 36.6, 51.6),
                   ('lt-1', 51.8, 83.4), ('lt-2', 83.6, 127.6), ('lt-3', 127.8, 166.0)):
    cb.cut(K, SBT, a, b, name, 0.0)

# ---- ảnh (PPT bài 5)
IM = {'nhom-bia': 's054-5', 'nhom-k1': 's023-5', 'nhom-k2': 's041-5', 'nhom-k3': 's054-5',
      'av-wangyixue': 's023-2', 'av-liuming': 's023-3', 'av-yangtongle': 's041-3',
      'ws-riqi': 's003-2', 'ws-xiuxi': 's003-3', 'ws-jiaozi': 's003-4', 'ws-diannao': 's003-5', 'ws-zuofan': 's003-6', 'ws-xingqiyi': 's003-7',
      'h-jintian': 's005-4', 'h-hao': 's023-5', 'h-yue': 's003-2', 'h-ri': 's006-2', 'h-xingqi': 's007-4', 'h-xingqiri': 's008-2',
      'h-xiuxi': 's009-4', 'h-zuo': 's028-4', 'h-zuofan': 's003-6', 'h-hui': 's041-5', 'h-miantiaor': 's030-5', 'h-jiaozi': 's031-4',
      'h-yixie': 's032-4', 'h-cai': 's033-3', 'h-xiaban': 's046-4', 'h-xin': 's047-3', 'h-diannao': 's003-5', 'h-haokan': 's049-5',
      'h-xihuan': 's050-4', 'h-ta': 's051-3', 'h-mianbao': 's032-5',
      'mt-1': 's060-2', 'mt-2': 's062-2', 'mt-3': 's063-2', 'mt-4': 's061-2'}
for name, f in IM.items(): cb.img(K, glob.glob(I + f + '.*')[0], name)
for f in ('av-wangyixue', 'av-liuming', 'av-yangtongle'):  # ảnh đại diện: cắt sát vòng tròn
    p = D + f + '.webp'; im = Image.open(p); im.crop(im.getbbox()).save(p, quality=85)
for f in glob.glob(D + 'ws-*.webp'):  # 热身: 6 ảnh một hàng → cắt cùng tỉ lệ 4:3, không méo
    im = Image.open(f); w, h = im.size; tw_ = min(w, int(h * 4 / 3)); th = int(tw_ * 3 / 4)
    im.crop(((w - tw_) // 2, (h - th) // 2, (w - tw_) // 2 + tw_, (h - th) // 2 + th)).save(f, quality=85)
# ảnh chung lấy từ HSK 1 Bài 4 (đầu trang, logo, YAOYAO)
for f in ('header.webp', 'nv-yaoyao.webp'): shutil.copy(cb.C + 'media/4/' + f, D + f)
shutil.copy(cb.C + 'media/4/aa43a37f0b.webp', D + 'logo.webp')
for f in ('nv-hong.webp', 'nv-mac.webp'):
    if os.path.exists(cb.ROOT + 'content/hsk-2/media/6/' + f): shutil.copy(cb.ROOT + 'content/hsk-2/media/6/' + f, D + f)
# chữ chạy (GIF bút thuận vàng)
os.makedirs('/tmp/hw/package', exist_ok=True)
cb.gifs(K, '今天号月日星期休息会做饭面条儿饺子一些菜下班新电脑真好看喜欢它')
cb.cau_dong_luc(K, '劳逸结合。', 'Làm việc chăm chỉ, nghỉ ngơi hợp lý.')
print('xong', len(os.listdir(D)))
