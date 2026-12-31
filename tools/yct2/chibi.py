"""Kho nhân vật chibi của cô để ghép tranh YCT (tools/yct2/chibi/*.webp). Chạy một lần: python3 tools/yct2/chibi.py <repo yaoyao-shuyuan>
Trong spec ảnh (hinh.py): 'nv:truc' = cả người, 'nv:truc-d' = nửa người, 'nv:cam-on' = tranh cảnh (bo góc)."""
import os, sys
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = H + '/../../'; O = H + '/chibi/'; T = sys.argv[1] + '/content/boya-1/media/'
def cat(im):
    a = np.array(im)[..., 3] > 12; y, x = np.where(a); return im.crop((x.min(), y.min(), x.max() + 1, y.max() + 1))
def luu(im, n, s=520):
    im = im.copy(); im.thumbnail((s, s)); im.save(O + n + '.webp', quality=88)
def mo(p): return Image.open(p).convert('RGBA')
def nua(im, k=.5, r=1.05):
    """nửa người: phần trên của hình, mờ dần ở mép dưới"""
    w, h = im.size; c = cat(im.crop((0, 0, w, int(h * k)))); a = np.array(c).astype(float); n = int(c.height * .1); a[-n:, :, 3] *= np.linspace(1, 0, n)[:, None]; return Image.fromarray(a.astype('uint8'))
for n in 'dao hong liu mac nguyet truc yaoyao'.split():
    im = cat(mo(R + f'img/nv/{n}.webp')); luu(im, n); luu(nua(im), n + '-d')
z = cat(mo(T + '3/nv-zhongcun.webp') if os.path.exists(T + '3/nv-zhongcun.webp') else mo(sys.argv[1] + '/img/nv/zhongcun.webp')); luu(z, 'zhongcun'); luu(nua(z), 'zhongcun-d')
# ông: 刘老师 tóc bạc
im = cat(mo(R + 'img/nv/liu.webp')); a = np.array(im).astype(float); mx = a[..., :3].max(2); mn = a[..., :3].min(2); h = a.shape[0]
Y = np.arange(h)[:, None] / h; toc = (mx < 120) & (Y < .47) & ~((a[..., 2] - a[..., 0]) > 14); g = 150 + mx * .85
from scipy.ndimage import gaussian_filter, label
m = gaussian_filter(toc.astype(float), .8)[..., None]; k = np.stack([g, g, g * 1.02], -1).clip(0, 250); a[..., :3] = a[..., :3] * (1 - m) + k * m; im = Image.fromarray(a.clip(0, 255).astype('uint8')); luu(im, 'ong'); luu(nua(im), 'ong-d')
luu(cat(mo(R + 'm/fist.webp')), 'yy-toi'); luu(cat(mo(R + 'm/toss.webp')), 'yy-ngac'); luu(cat(mo(T + '5/h-kongr.webp')), 'do')
b = mo(T + '2/tranh/lijun-buon.webp'); luu(cat(b), 'buon-roi'); a = np.array(b); L, _ = label(a[..., 3] > 12); g = np.bincount(L.ravel()); g[0] = 0; a[L != g.argmax(), 3] = 0; luu(cat(Image.fromarray(a)), 'buon'); luu(cat(mo(T + '2/tranh/lijun-vui.webp')), 'vui')
b = cat(mo(T + '2/tranh/bat-tay.webp')); luu(b, 'bat-tay', 640)
b = mo(T + '2/tranh/chao-thay.webp'); luu(cat(b), 'chao-thay', 640); luu(cat(b.crop((b.width // 2, 0, b.width, b.height))), 'cui'); luu(cat(b.crop((0, 0, int(b.width * .42), b.height))), 'thay')
b = mo(T + '2/tranh/gioi-thieu.webp'); luu(cat(b), 'ba-ban', 720)
for n, s in {'2/tranh/cam-on': 'cam-on', '2/tranh/hoc-chung': 'hoc-chung', '2/tranh/thay-giang-bai': 'lop-hoc', '2/tranh/luu-hoc-sinh': 'di', '3/tranh/doc-tap-chi': 'doc', '3/tranh/hoi-sach': 'hoi', '3/tranh/na': 'kia', '3/tranh/tong-wu': 'hoc-doi', '3/tranh/zhe': 'day', '3/tranh/peng-you': 'ban-than'}.items(): luu(mo(T + n + '.webp'), s, 640)
