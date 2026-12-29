"""Chuẩn bị tư liệu HSK 2 Bài 9 (我去买杯奶茶): âm sách 9-1…9-8 (tự cắt), ảnh PPT bản cam NXB (tách ở /home/claude/b9/img, tên sNNN-k), tranh 看图说话 cắt từ sách bản nét tr.081,
ảnh đồ uống (mượn web 瑶瑶书院 + ly nước tự vẽ), chữ chạy, câu động lực. Chưa có PPT vàng của cô cho Bài 9. Thêm --anh = chỉ làm ảnh."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chuan_bi_hsk2 import *
from PIL import ImageOps
K = '9'; I = '/home/claude/b9/img/'; O = C + 'media/9/'
os.makedirs(O, exist_ok=True)
if '--anh' not in sys.argv:
    from cat_am_hsk1 import CatAm
    c = CatAm(K, MP3.rstrip('/'))
    c.thoai('9-1', 'k1', ['儿子的裤子坏了，我们给他买条新的吧。', '好啊。', '你看这条黑色的怎么样？', '没有你上次买的那条好看。', '旁边那个男孩儿就穿了这样的裤子，我觉得很好看啊！', '儿子的个子没有他那么高，穿上就不会太好看。', '好吧，我们再去那边看看。'])
    c.thoai('9-3', 'k2', ['门口有家奶茶店。你想喝杯奶茶吗？', '我想喝咖啡，还是去咖啡店吧。', '咖啡店离这儿有点儿远。', '没关系，那家店的咖啡很好喝。', '那你等一下，我去买杯奶茶。', '你不想喝咖啡吗？', '喝了咖啡，晚上就别想睡觉了。'])
    c.thoai('9-5', 'k3', ['我们打车回去吧。', '这里离家很近，还是走路吧。', '要走多长时间？', '走半个多小时就到了。', '好的。每天上下班都坐车，今天运动运动吧。'])
    c.thoai('9-7', 'k4', ['这周刘明休息，我下班后跟他去了一家商店。', '商店里边的衣服没有大商场里的好看。', '我们没有买到喜欢的衣服，从商店出来就到咖啡店坐了坐。', '因为想运动运动，所以喝完东西，我们就走回家了。'])
    c.tu('9-2', 'tm1', [('坏', 'huai'), ('旁边', 'pangbian'), ('男孩儿', 'nanhair'), ('这样', 'zheyang'), ('个子', 'gezi'), ('那么', 'name'), ('高', 'gao')])
    c.tu('9-4', 'tm2', [('门口', 'menkou'), ('咖啡', 'kafei'), ('离', 'li')])
    c.tu('9-6', 'tm3', [('近', 'jin'), ('走路', 'zoulu')])
    c.tu('9-8', 'tm4', [('周', 'zhou')])
IM = {'nhom-bia': 's032-3', 'nhom-k1': 's006-3', 'nhom-k3': 's032-3', 'nhom-k4': 's042-3', 'h-huai': 's009-2', 'h-pangbian': 's010-3', 'h-nanhair': 's011-4', 'h-gezi': 's013-3', 'h-gao': 's015-2',
      'h-menkou': 's025-3', 'h-kafei': 's026-3', 'h-li': 's027-2', 'h-zhou': 's045-2'}
for name, f in IM.items(): img(K, glob.glob(I + f + '.*')[0], name)
im = Image.open(I + 's022-3.jpg').convert('RGB'); w, h = im.size; im.crop((0, int(h * .30), w, int(h * .98))).save(O + 'nhom-k2.webp', quality=88)
shutil.copy(C + 'media/2/w-yuan.mp3', O)      # w-nvhair, w-ai: chép từ content/tu-vung/a (女孩儿, 矮)
# 热身 1: bỏ ô số thứ tự ở góc trái trên
for n, f, x in (('ws-zoulu', 's004-1', .20), ('ws-gezi', 's004-2', .20), ('ws-menkou', 's004-3', .20), ('ws-kafei', 's004-4', .20)):
    im = Image.open(I + f + '.png').convert('RGB'); w, h = im.size; im.crop((int(w * x), 4, w - 3, h - 4)).resize((int((w * (1 - x) - 3) * 3), (h - 8) * 3), Image.LANCZOS).save(O + n + '.webp', quality=88)
shutil.copy(O + 'ws-zoulu.webp', O + 'h-zoulu.webp')
im = Image.open(I + 's051-2.png').convert('RGB'); w, h = im.size; im.crop((0, 0, int(w * .64), int(h * .86))).save(O + 'vh-tra.webp', quality=88)
im = Image.open(C + 'media/4/h-tiao.webp').convert('RGB'); w, h = im.size; im.crop((int(w * .20), 0, w, h)).save(O + 'h-zheyang.webp', quality=88)
BY = ROOT + '../yaoyao-shuyuan/content/boya-1/media/'
for s, d in (('17/h-jin', 'h-jin'), ('17/h-yuan', 'h-yuan'), ('9/mr-cha', 'mr-lvcha'), ('9/mr-guozhi', 'mr-guozhi'), ('9/mr-kele', 'mr-kele'), ('9/h-pijiu', 'mr-pijiu')): shutil.copy(BY + s + '.webp', O + d + '.webp')
for s in ('av-wangyixue', 'av-liuming'): shutil.copy(C + f'media/8/{s}.webp', O)
from btvn_hsk2 import crop_net
for i, (a, b, c_, d) in enumerate(((.1975, .4475, .5205, .5865), (.5595, .4475, .8835, .5865), (.1975, .6425, .5205, .7800), (.5595, .6425, .8835, .7800)), 1):
    crop_net(K, 81, (a, b, c_, d), f'mt-{i}', pdf='/mnt/user-data/uploads/HSK2/PPT NEW HSK2/新HSK2教程.pdf', lech=16, xoay=180, thu_muc='')
shutil.copy(O + 'mt-4.webp', O + 'h-name.webp')
im = Image.open(O + 'mt-4.webp'); w, h = im.size; im.crop((int(w * .18), 0, int(w * .52), h)).save(O + 'h-ai.webp', quality=88); im.crop((int(w * .5), 0, int(w * .84), h)).save(O + 'h-gao2.webp', quality=88)
# ly nước tự vẽ (cô gửi ảnh thật thì lưu tools/anh-mo-rong/do-uong/<hongcha|doujiang|suannai|ningmengcha>.*)
from playwright.sync_api import sync_playwright
bong = '<ellipse cx="300" cy="505" rx="150" ry="22" fill="#00000018"/>'
LY = {'hongcha': ('#fdf1e3', bong + '<ellipse cx="300" cy="490" rx="190" ry="34" fill="#fff" stroke="#d9c3a0" stroke-width="6"/><path d="M150 230 Q155 470 300 474 Q445 470 450 230Z" fill="#fff" stroke="#d9c3a0" stroke-width="6"/><path d="M448 270 q92 -8 74 74 q-14 62 -92 66" fill="none" stroke="#d9c3a0" stroke-width="20"/><ellipse cx="300" cy="230" rx="150" ry="42" fill="#a4391a" stroke="#d9c3a0" stroke-width="6"/><ellipse cx="280" cy="222" rx="80" ry="14" fill="#d9683a" opacity=".6"/><g fill="none" stroke="#c9b79a" stroke-width="9" stroke-linecap="round"><path d="M240 160 q-22 -34 0 -62 t0 -58"/><path d="M310 160 q-22 -34 0 -62 t0 -58"/></g>'),
      'doujiang': ('#eef5e4', bong + '<path d="M185 130 L215 500 H385 L415 130Z" fill="#fff" stroke="#cbbf9c" stroke-width="6"/><path d="M192 200 L217 494 H383 L408 200Z" fill="#f3e5bf"/><ellipse cx="300" cy="200" rx="108" ry="22" fill="#fbf2d6"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="19" fill="#e2b656" stroke="#b98a2e" stroke-width="4" transform="rotate({r} {x} {y})"/><path d="M{x-8} {y} h12" stroke="#8a5a2b" stroke-width="4"/>' for x, y, r in ((110, 470, 20), (150, 500, -15), (92, 510, 5), (470, 480, 10), (505, 505, -20), (450, 512, 0)))),
      'suannai': ('#eaf1fb', bong + '<path d="M190 190 L220 500 H380 L410 190Z" fill="#fff" stroke="#a9bfe0" stroke-width="6"/><path d="M200 290 L214 420 H386 L400 290Z" fill="#7fa8e0"/><rect x="176" y="164" width="248" height="34" rx="14" fill="#5b87c9"/><path d="M250 164 Q230 110 300 92 Q310 60 345 78 Q330 110 372 130 Q380 164 350 164Z" fill="#fffdf6" stroke="#d8d2c2" stroke-width="5"/><circle cx="262" cy="355" r="24" fill="#e2474b"/><circle cx="300" cy="372" r="24" fill="#c92f3c"/><circle cx="338" cy="352" r="24" fill="#e2474b"/>'),
      'ningmengcha': ('#fff8dc', bong + '<path d="M180 120 L212 500 H388 L420 120Z" fill="#fff" stroke="#d8c48a" stroke-width="6"/><path d="M188 200 L214 494 H386 L412 200Z" fill="#e39b2d" opacity=".85"/><path d="M340 60 L300 440" stroke="#d6423b" stroke-width="16" stroke-linecap="round"/><rect x="230" y="240" width="62" height="62" rx="10" fill="#ffffff88" transform="rotate(12 260 270)"/><rect x="320" y="300" width="58" height="58" rx="10" fill="#ffffff88" transform="rotate(-14 350 330)"/><circle cx="412" cy="150" r="74" fill="#ffd93b" stroke="#f0b400" stroke-width="10"/><circle cx="412" cy="150" r="56" fill="#fff3a8"/><g stroke="#ffd93b" stroke-width="8"><path d="M412 94v112M356 150h112M372 110l80 80M452 110l-80 80"/></g>')}
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': 600, 'height': 560})
    for k, (nen, s) in LY.items():
        that = glob.glob(ROOT + f'tools/anh-mo-rong/do-uong/{k}.*')
        if that: ImageOps.fit(Image.open(that[0]).convert('RGB'), (900, 840)).save(O + f'mr-{k}.webp', quality=88); continue
        g.set_content(f'<body style="margin:0"><svg width="600" height="560" viewBox="0 0 600 560" style="background:{nen};display:block">{s}</svg>'); g.screenshot(path='/tmp/ly.png'); Image.open('/tmp/ly.png').convert('RGB').save(O + f'mr-{k}.webp', quality=90)
    b.close()
gifs(K, '坏旁边男孩儿这样个子那么高门口咖啡离近走路周矮女远')
khung(K)
cau_dong_luc(K, '千里之行，始于足下。', 'Đường xa ngàn dặm bắt đầu từ một bước chân.')
print('xong', len(os.listdir(O)))
