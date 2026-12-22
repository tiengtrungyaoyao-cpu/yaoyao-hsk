"""Chuẩn bị tư liệu một bài HSK 2 vào content/hsk-2/media/N: cắt âm sách, chép ảnh PPT, tạo chữ chạy (GIF), ảnh câu động lực.
Dùng trong script soạn từng bài: from chuan_bi_hsk2 import *"""
import os, subprocess, shutil
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
MP3 = '/mnt/user-data/uploads/HSK2/MP3 GIÁO TRÌNH NEW HSK2 3.0/'
SCR = os.environ.get('YY_TMP', '/tmp/yy-hsk2/')  # cần fonts/msz, fonts/ds (npm pack @fontsource/ma-shan-zheng, @fontsource/dancing-script)


def cut(key, src, a, b, name, pad=0.18):
    d = C + f'media/{key}/'; os.makedirs(d, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'quiet', '-y', '-i', src, '-ss', f'{max(0, a - pad):.2f}', '-to', f'{b + pad:.2f}', '-ac', '1', '-ar', '44100', '-b:a', '96k', d + name + '.mp3'], check=True)


def whole(key, src, name):
    subprocess.run(['ffmpeg', '-v', 'quiet', '-y', '-i', src, '-ac', '1', '-ar', '44100', '-b:a', '96k', C + f'media/{key}/{name}.mp3'], check=True)


def lines(key, n, spans):
    """spans: {'k1': [(a,b),…], …} theo file N-1, N-3, N-5, N-7"""
    for i, (k, L) in enumerate(spans.items()):
        src = MP3 + f'{key}-{2 * i + 1}.mp3'
        for j, (a, b) in enumerate(L, 1): cut(key, src, a, b, f'{k}-{j}')
        whole(key, src, f'{k}-all')


def words(key, spans):
    """spans: {'w-ten': (file 'N-2', a, b)}"""
    for name, (f, a, b) in spans.items(): cut(key, MP3 + f + '.mp3', a, b, name, 0.15)


def img(key, src, name, maxs=1200):
    im = Image.open(src); im.seek(0)
    im = im.convert('RGBA') if im.mode in ('RGBA', 'LA', 'P') else im.convert('RGB')
    im.thumbnail((maxs, maxs))
    if im.mode == 'RGBA' and im.getextrema()[3][0] == 255: im = im.convert('RGB')
    im.save(C + f'media/{key}/{name}.webp', quality=82)


def gifs(key, chars):
    for c in sorted(set(chars)):
        if not ('一' <= c <= '鿿'): continue
        out = C + f'media/{key}/bt-{ord(c):x}.gif'
        if os.path.exists(out): continue
        hz = ROOT + f'lib/hz/{c}.json'
        if not os.path.exists(hz): shutil.copy(f'/tmp/hw/package/{c}.json', hz)
        shutil.rmtree('/tmp/btgif', ignore_errors=True)
        subprocess.run(['node', ROOT + 'tools/gif_but_thuan.js', c, out], check=True, capture_output=True)


def khung(key):
    """ảnh khung dùng chung (đầu trang, logo, chibi, hoa đào…) lấy từ media/6"""
    for f in ('header.webp', 'logo.webp', 'nv-yaoyao.webp', 'nv-hong.webp', 'nv-mac.webp'):
        if not os.path.exists(C + f'media/{key}/{f}'): shutil.copy(C + f'media/6/{f}', C + f'media/{key}/{f}')


def cau_dong_luc(key, zh, vi):
    F = SCR + 'fonts'
    subprocess.run(['node', ROOT + 'tools/cau_dong_luc_zh.js', F, zh, SCR + 'cdl.png'], check=True)
    subprocess.run(['node', ROOT + 'tools/cau_dong_luc_vi.js', F, vi, SCR + 'cdlvi.png'], check=True)
    for a, b in (('cdl', 'cau-dong-luc'), ('cdlvi', 'cau-dong-luc-vi')):
        im = Image.open(SCR + f'{a}.png'); im = im.crop(im.getbbox()); im.save(C + f'media/{key}/{b}.webp')
