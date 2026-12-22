"""Hàm chung chuẩn bị tư liệu HSK 1 (từ Bài 8): ảnh PPT đã tách ở /home/claude/b<N>h1/img, âm sách ở /home/claude/b<N>h1/src."""
import glob, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chuan_bi_hsk2 as cb
cb.C = cb.ROOT + 'content/hsk-1/'
from chuan_bi_hsk2 import Image


def chuan_bi(N, thoai, tu, anh, dong_luc, chep=(), them_chu='', am=True):
    """thoai: [(khoá k1.., [lời…])] theo tệp N-1, N-3, N-5; tu: [[(chữ, khoá)…]…] theo tệp N-2, N-4, N-6; anh: {tên: tệp ảnh PPT}"""
    G = f'/home/claude/b{N}h1/'; D = cb.C + f'media/{N}/'; os.makedirs(D, exist_ok=True)
    if am:
        from cat_am_hsk1 import CatAm
        c = CatAm(N, G + 'src')
        for i, (k, loi) in enumerate(thoai): print(f'{N}-{2 * i + 1}'); c.thoai(f'{N}-{2 * i + 1}', k, loi)
        for i, ws in enumerate(tu): print(f'{N}-{2 * i + 2}'); c.tu(f'{N}-{2 * i + 2}', f'tm{i + 1}', ws)
    for name, f in anh.items():
        if callable(f): f(D + name + '.webp')
        else:
            g = glob.glob(G + 'img/' + f + '.*') if not f.startswith('/') else [f]
            if not g: print('!! thiếu ảnh', name, f); continue
            cb.img(N, g[0], name)
        if name.startswith('av-'): im = Image.open(D + name + '.webp'); im.crop(im.getbbox()).save(D + name + '.webp', quality=85)
    for a, b in chep: shutil.copy(cb.C + 'media/' + a, D + b)
    for f in ('header.webp', 'nv-yaoyao.webp', 'logo.webp', 'nv-hong.webp', 'nv-mac.webp', 'm2-1ba8651059.webp'):
        if os.path.exists(cb.C + 'media/6/' + f): shutil.copy(cb.C + 'media/6/' + f, D + f)
    cb.gifs(N, ''.join(w for ws in tu for w, _ in ws) + them_chu)
    cb.cau_dong_luc(N, *dong_luc)
    print('xong', len(os.listdir(D)))


def ghep(w, h, lop, nen=None):
    """ghép ảnh PPT: lop = [(tệp, x, y, rộng)] theo tỉ lệ khung w×h → trả hàm lưu"""
    def f(out):
        S = Image.new('RGBA', (w, h), nen or (0, 0, 0, 0))
        for p, x, y, r in lop:
            im = Image.open(glob.glob(p)[0]).convert('RGBA'); W = int(w * r); im = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS)
            S.alpha_composite(im, (int(x * w), int(y * h)))
        S.save(out, quality=88)
    return f
