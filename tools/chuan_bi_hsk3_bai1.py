"""Chuẩn bị tư liệu HSK 3 Bài 1 (我们去机场接你们) vào content/hsk-3/media/1. Nguồn chép về /home/claude/b1h3/src: âm sách 01-1…01-8,
sách bản nét `New HSK Course 3 (HSK3.0).pdf` = B.pdf (trang PDF = trang in + 12; Bài 1 tr.001–009). PPT HSK3 trên máy cô không có ảnh từ vựng
→ ảnh PPT bản cam NXB `《新HSK教程3》第1课.pptx` (tách ở /home/claude/b1h3/cam, tên sNNN-k), thiếu thì cắt sách + ảnh sẵn có HSK 1/2; 应该, 重要: ảnh cô gửi (h-yinggai, h-zhongyao, giữ lại)."""
import sys, os, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chuan_bi_hsk2 as cb
from PIL import Image, ImageDraw, ImageFont
H2 = cb.C; H1 = cb.ROOT + 'content/hsk-1/'; cb.C = cb.ROOT + 'content/hsk-3/'
K = '1'; D = cb.C + 'media/1/'; SRC = '/home/claude/b1h3/src'; os.makedirs(D, exist_ok=True)
if '--anh' not in sys.argv:
    from cat_am_hsk1 import CatAm
    c = CatAm(K, SRC)
    c.thoai('01-1', 'k1', ['这是杨同乐吗？他怎么跟白家月在一起？', '他不是杨同乐，他叫李文，是白家月的好朋友。', '我还以为是同乐呢，他们看上去有点儿像。', '是长得有点儿像，但是他比同乐高，身高有一米八。', '看起来也比同乐瘦一点儿。', '下个星期家月和李文要来北京，我去机场接他们。', '他们哪天到北京？我跟你一起去机场接他们吧。'])
    for a, b, n in ((15.19, 20.14, 'k1-4'), (20.30, 22.82, 'k1-5')): cb.cut(K, SRC + '/01-1.mp3', a, b, n, 0.1)  # hai lời liền nhau, tách tay
    c.thoai('01-3', 'k2', ['我的行李怎么还没出来？是不是丢了？', '你的行李箱是什么样的？', '是一个黑色的箱子，上面写着我的名字和电话号码。', '我好像在哪儿看到过这个箱子，是不是有人拿错了？', '我们快找谁问一下吧，箱子里有不少重要的东西。', '别着急，我们拿着护照和机票，去服务台问问吧。'])
    c.thoai('01-5', 'k3', ['飞机早就到了，你看见白家月他们了吗？', '没有，他们应该快出来了。', '我们站到中间去吧，这样他们好找一些。', '你看那个高个子的人是李文吗？', '你说的是哪个？那个穿着黑衣服的短头发的年轻人？', '对，那个人就是李文！你看，家月在他后面呢。'])
    c.thoai('01-7', 'k4', ['昨天我到北京了。', '虽然路上花了十几个小时，但是跟家月坐在一起，我觉得时间过得很快。', '到机场的时候，家月发现行李箱不见了，我带她去服务台，帮助她找到了行李箱。', '走出机场的时候，已经八点多了，我们一出来就看见了王老师的姐姐，她看起来比照片上年轻。', '晚上，一雪姐带我们去吃了一家很好吃的中国菜。'])
    c.tu('01-2', 'tm1', [('以为', 'yiwei'), ('像', 'xiang'), ('长', 'zhang'), ('身高', 'shengao'), ('米', 'mi'), ('瘦', 'shou'), ('接', 'jie')])
    c.tu('01-4', 'tm2', [('行李', 'xingli'), ('丢', 'diu'), ('箱子', 'xiangzi'), ('号码', 'haoma'), ('好像', 'haoxiang'), ('重要', 'zhongyao'), ('着急', 'zhaoji'), ('护照', 'huzhao'), ('服务台', 'fuwutai')])
    c.tu('01-6', 'tm3', [('应该', 'yinggai'), ('站', 'zhan'), ('中间', 'zhongjian'), ('短', 'duan'), ('头发', 'toufa'), ('年轻', 'nianqing')])
    c.tu('01-8', 'tm4', [('发现', 'faxian'), ('不见', 'bujian'), ('带', 'dai'), ('帮助', 'bangzhu'), ('照片', 'zhaopian')])


# ---- ảnh cắt từ sách (toạ độ đo trên trang 110 dpi: 909×1286) ----
_pg = {}
def trang(n):
    if n not in _pg:
        f = f'/home/claude/b1h3/pg/n-{n}'
        if not os.path.exists(f + '.png'): subprocess.run(['pdftoppm', '-r', '240', '-png', '-singlefile', '-f', str(n + 12), '-l', str(n + 12), SRC + '/B.pdf', f], check=True)
        _pg[n] = Image.open(f + '.png').convert('RGB')
    return _pg[n]


def cat(n, x0, y0, x1, y1, name, goc=None):
    """goc: 'tren' / 'trai' = bỏ dải có ô số thứ tự ở góc; 'trang' = tô trắng góc"""
    im = trang(n); r = im.width / 909.5
    if goc == 'tren': y0 += (y1 - y0) * .155
    if goc == 'trai': x0 += (x1 - x0) * .155
    a = im.crop([int(v * r) for v in (x0 + 3, y0 + 3, x1 - 3, y1 - 3)])
    if goc == 'trang': ImageDraw.Draw(a).rectangle([0, 0, a.width * .15, a.height * .15], fill=a.getpixel((int(a.width * .22), int(a.height * .1))))
    if a.width < 700: a = a.resize((a.width * 2, a.height * 2), Image.LANCZOS)
    a.save(D + name + '.webp', quality=88)


X = (240, 435, 630); Y = (682, 810)
for k, (name, g) in enumerate((('ws-toufa', 'trang'), ('ws-zhaopian', 'trai'), ('ws-jieren', 'tren'), ('ws-shengao', 'trai'), ('ws-xinglixiang', 'tren'), ('ws-huzhao', 'tren'))):
    x, y = X[k % 3], Y[k // 3]; cat(1, x, y, x + 126, y + 112, name, g)
cat(2, 1377 - 910, 456, 1670 - 910, 620, 'nhom-k1')
cat(3, 285, 961, 679, 1151, 'nhom-k2')
cat(5, 145, 768, 817, 1155, 'nhom-k3')
cat(7, 551, 756, 791, 1055, 'nhom-k4')
cat(9, 179, 184, 319, 337, 'mt-1'); cat(9, 179, 521, 319, 642, 'mt-3')
shutil.copy(D + 'nhom-k3.webp', D + 'nhom-bia.webp')
im = Image.open(D + 'nhom-k2.webp'); w, h = im.size; im.crop((int(w * .13), int(h * .33), int(w * .58), int(h * .98))).save(D + 'h-xiangzi.webp', quality=88)
im = Image.open(D + 'nhom-k3.webp'); w, h = im.size; im.crop((int(w * .47), int(h * .08), w - 4, int(h * .9))).save(D + 'h-nianqing.webp', quality=88)

CHEP = {H1 + 'media/11/h-wen': ('mt-2', 'h-fuwutai'), H2 + 'media/6/h-chang': ('h-duan',), H1 + 'media/11/h-didi': ('h-zhang',), H1 + 'media/11/h-zhao': ('h-diu',), H2 + 'media/6/h-wang': ('h-zhaoji',),
        H1 + 'media/6/h-hao': ('h-haoma',), H2 + 'media/1/h-bangmang': ('h-bangzhu',), H2 + 'media/5/h-deng': ('h-zhan',), H2 + 'media/3/h-weishenme': ('h-haoxiang',), H1 + 'media/8/h-kanjian': ('h-faxian',),
        H1 + 'media/12/h-juede': ('h-yiwei',), H2 + 'media/3/av-liuming': ('av-liuming',), H2 + 'media/3/av-wangyixue': ('av-wangyixue',), H2 + 'media/5/av-baijiayue': ('av-baijiayue',), H1 + 'media/15/av-liwen': ('av-liwen',)}
for s, ds in CHEP.items():
    for d in ds: shutil.copy(s + '.webp', D + d + '.webp')
for s, d in (('nhom-k2', 'h-xingli'), ('ws-shengao', 'h-shengao'), ('ws-jieren', 'h-jie'), ('ws-huzhao', 'h-huzhao'), ('ws-toufa', 'h-toufa'), ('ws-xinglixiang', 'h-dai'), ('ws-zhaopian', 'h-zhaopian')):
    shutil.copy(D + s + '.webp', D + d + '.webp')


# ---- ảnh PPT bản cam (nét hơn, ghi đè ảnh cắt sách) ----
import glob
CAM = '/home/claude/b1h3/cam/'
def cam(f, name, khung=None):
    im = Image.open(glob.glob(CAM + f + '.*')[0]); im.draft('RGB', (1600, 1600)) if im.format == 'JPEG' and im.mode == 'RGB' else None
    im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
    if im.mode == 'RGBA': im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox())
    if khung: w, h = im.size; im = im.crop((int(w * khung[0]), int(h * khung[1]), int(w * khung[2]), int(h * khung[3])))
    im.thumbnail((1200, 1200)); im.save(D + name + '.webp', quality=84)
for f, *ns in (('s004-1', 'ws-toufa'), ('s004-2', 'ws-zhaopian'), ('s004-3', 'ws-jieren', 'h-jie'), ('s004-4', 'ws-shengao'), ('s002-1', 'nhom-bia', 'nhom-k4'), ('s006-3', 'nhom-k1'), ('s022-2', 'nhom-k2'), ('s041-2', 'nhom-k3'),
               ('s011-2', 'h-xiang'), ('s012-2', 'h-zhang'), ('s013-3', 'h-shengao'), ('s015-2', 'h-shou'), ('s026-3', 'h-xingli'), ('s028-3', 'h-xiangzi'), ('s029-3', 'h-haoma'), ('s032-3', 'h-zhaoji'), ('s033-3', 'h-huzhao'), ('s034-4', 'h-fuwutai'),
               ('s046-2', 'h-zhan'), ('s047-3', 'h-zhongjian'), ('s049-3', 'h-toufa'), ('s062-3', 'h-bujian'), ('s064-3', 'h-bangzhu'), ('s065-3', 'h-zhaopian')):
    for n in ns: cam(f, n)
cam('s004-5', 'ws-xinglixiang', (0, .33, 1, 1)); cam('s004-5', 'h-dai', (0, .33, 1, 1)); cam('s004-6', 'ws-huzhao', (0, .2, 1, 1)); cam('s041-2', 'h-nianqing', (.47, .05, 1, .95)); cam('s022-2', 'h-vali', (.13, .3, .6, 1))
# từ vựng mở rộng ngoại hình (胖: PPT bản cam Bài 8 slide 14, tách ở b1h3/cam8)
for f, n, k in (('s004-4', 'gezigao', (.48, .15, .8, 1)), ('s004-4', 'geziai', (.2, .15, .52, 1)), ('s041-2', 'shuai', (.5, .06, .86, .7)), ('s006-3', 'changfa', (.52, .05, .86, .8)), ('s004-1', 'juanfa', (0, .05, 1, .85)), ('s015-2', 'yanjing', (.2, 0, .85, .42)), ('../cam8/s014-2', 'pang', (0, 0, .8, 1))): cam(f, 'mr-' + n, k)
shutil.copy(H1 + 'media/6/h-hao.webp', D + 'mr-duanfa.webp')
# slide 猜一猜: 8 người để miêu tả và đoán
for f, n, k in (('s015-2', 1, None), ('s062-3', 2, None), ('s046-2', 3, (.33, .1, .69, 1)), ('s041-2', 5, (.47, .05, .86, 1)), ('s006-3', 6, (.5, .05, .86, .95)), ('s016-2', 7, None)): cam(f, f'ng-{n}', k)
shutil.copy(H1 + 'media/10/h-chuan.webp', D + 'ng-4.webp'); shutil.copy(H1 + 'media/8/h-mei.webp', D + 'ng-8.webp')


# ---- hình vẽ đơn giản: thước 1 mét ----
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
im = Image.new('RGB', (900, 700), 'white'); d = ImageDraw.Draw(im)
d.rounded_rectangle((50, 280, 850, 430), 16, fill='#f6d774', outline='#8a5a2b', width=5)
for i in range(101):
    x = 70 + i * 7.6; d.line((x, 283, x, 283 + (70 if i % 10 == 0 else 45 if i % 5 == 0 else 26)), fill='#33230f', width=4 if i % 10 == 0 else 2)
    if i % 20 == 0: d.text((x, 385), str(i), font=F(30), fill='#33230f', anchor='mm')
d.line((70, 200, 830, 200), fill='#b02a22', width=7)
for x, s in ((70, 1), (830, -1)): d.polygon([(x, 200), (x + 28 * s, 184), (x + 28 * s, 216)], fill='#b02a22')
d.text((450, 145), '1 m = 100 cm', font=F(56), fill='#b02a22', anchor='mm'); im.save(D + 'h-mi.webp', quality=90)

cb.gifs(K, '以为像长身高米瘦接行李丢箱子号码好重要着急护照服务台应该站中间短头发年轻现不见带帮助片')
for f in ('header.webp', 'logo.webp', 'nv-yaoyao.webp', 'nv-hong.webp', 'nv-mac.webp'): shutil.copy(H2 + 'media/6/' + f, D + f)
cb.cau_dong_luc(K, '在家靠父母，出门靠朋友。', 'Ở nhà nhờ cha mẹ, ra ngoài nhờ bạn bè.')
print('xong', len(os.listdir(D)))
