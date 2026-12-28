"""Chuẩn bị tư liệu HSK 2 Bài 8 (虽然你忘了，但是我记得): âm sách 8-1…8-8 (tự cắt bằng cat_am_hsk1), ảnh PPT bản cam NXB (tách ở /home/claude/b8/img, tên sNNN-k),
tranh 看图说话 cắt từ sách bản nét tr.071 (mt-1…4), chữ chạy, câu động lực. Chưa có PPT vàng của cô cho Bài 8. Thêm --anh = chỉ làm ảnh."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chuan_bi_hsk2 import *
K = '8'; I = '/home/claude/b8/img/'
os.makedirs(C + 'media/8', exist_ok=True)
if '--anh' not in sys.argv:
    from cat_am_hsk1 import CatAm
    c = CatAm(K, MP3.rstrip('/'))
    c.thoai('8-1', 'k1', ['你看，这两块手表怎么样？', '都不错！', '我喜欢左边这个。', '我也觉得左边的比右边的好看。', '你看看要多少钱！', '真不便宜！八千八！'])
    c.thoai('8-3', 'k2', ['今天有不少电影，我们看个电影吧。', '好啊！我们看哪个？', '我记得你喜欢看爱情片，我们看那个爱情片，怎么样？', '还是看这个吧，我看网上说这个电影比那个爱情片更有意思。', '好。我去买票。', '到网上买吧，网上买比在这里买便宜。'])
    c.thoai('8-5', 'k3', ['您好！就要这几个菜吧，谢谢！', '怎么点这么多菜？', '你想想，今天是几月几号？', '八月二十七号。啊！我的生日！', '生日快乐！虽然你忘了，但是我记得。看看这是什么？', '手表！吃饭、看电影、买手表，今天花了不少钱吧？', '虽然花了一些钱，但是我们过了一个快乐的生日。'])
    c.thoai('8-7', 'k4', ['虽然妻子忘了今天是自己的生日，但是丈夫记得。', '丈夫请妻子去饭馆吃饭、去电影院看电影，还给妻子买了一块非常漂亮的手表。', '妻子觉得今天很快乐。'])
    c.tu('8-2', 'tm1', [('手表', 'shoubiao'), ('左边', 'zuobian'), ('左', 'zuo'), ('比', 'bi'), ('右边', 'youbian'), ('右', 'you')])
    c.tu('8-4', 'tm2', [('记得', 'jide'), ('爱情片', 'aiqingpian'), ('有意思', 'youyisi')])
    c.tu('8-6', 'tm3', [('点', 'dian'), ('虽然', 'suiran'), ('但是', 'danshi'), ('花', 'hua')])
    c.tu('8-8', 'tm4', [('妻子', 'qizi'), ('丈夫', 'zhangfu'), ('饭馆', 'fanguan')])
IM = {'nhom-bia': 's031-1', 'nhom-k1': 's006-2', 'nhom-k2': 's021-1', 'nhom-k3': 's047-3', 'nhom-k4': 's043-1', 'h-shoubiao': 's010-3', 'h-zuobian': 's011-3', 'h-zuo': 's012-2', 'h-bi': 's013-2',
      'h-youbian': 's014-3', 'h-you': 's015-2', 'h-jide': 's025-3', 'h-aiqingpian': 's026-4', 'h-youyisi': 's027-4', 'h-dian': 's035-2', 'h-fanguan': 's048-3'}
for name, f in IM.items(): img(K, glob.glob(I + f + '.*')[0], name)
# 妻子 / 丈夫: cắt riêng từng người từ ảnh bài khóa để không lẫn hai từ
im = Image.open(glob.glob(I + 's021-1.*')[0]).convert('RGB'); w, h = im.size
im.crop((int(w * .28), int(h * .10), int(w * .56), h)).save(C + 'media/8/h-qizi.webp', quality=88)
im = Image.open(glob.glob(I + 's031-1.*')[0]).convert('RGB'); w, h = im.size
im.crop((int(w * .44), int(h * .06), int(w * .97), int(h * .96))).save(C + 'media/8/h-zhangfu.webp', quality=88)
# 热身 1: ông (丈夫) và bà (妻子) cắt từ ảnh trang sách trong PPT, bỏ ô số thứ tự ở góc
im = Image.open(I + 's004-1.png').convert('RGB'); q = 2550 / 1300
for n, x0, x1 in (('ws-zhangfu', 147, 351), ('ws-qizi', 1031, 1234)):
    im.crop((int(250 + x0 * q), int(650 + 92 * q), int(250 + x1 * q), int(650 + 406 * q))).save(C + f'media/8/{n}.webp', quality=88)
H1 = ROOT + 'content/hsk-1/media/'
for src, name in ((C + 'media/7/ws-youyong', 'h-danshi'), (H1 + '10/h-qian', 'h-hua'), (C + 'media/6/av-wangyixue', 'av-wangyixue'), (C + 'media/6/av-liuming', 'av-liuming')):
    shutil.copy(src + '.webp', C + f'media/{K}/{name}.webp')
from btvn_hsk2 import crop_net
for i, (a, b, c_, d) in enumerate(((.2005, .5495, .5490, .661), (.5890, .5495, .8870, .661), (.2005, .7440, .5490, .854), (.5890, .7440, .8870, .854)), 1):
    crop_net(K, 71, (a, b, c_, d), f'mt-{i}', pdf='/mnt/user-data/uploads/HSK2/PPT NEW HSK2/新HSK2教程.pdf', lech=16, xoay=180, thu_muc='')
shutil.copy(C + 'media/8/mt-2.webp', C + 'media/8/h-suiran.webp')
gifs(K, '手表左边比右记得爱情片有意思点虽然但是花妻子丈夫饭馆贵便宜')
khung(K)
cau_dong_luc(K, '没有最好，只有更好。', 'Không có tốt nhất, chỉ có tốt hơn.')
print('xong', len(os.listdir(C + 'media/8')))
