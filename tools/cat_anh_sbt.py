"""Tìm các ảnh chụp (khối ảnh màu/xám đặc) trên một trang SBT đã render, trả về hộp [x0,y0,x1,y1] theo thứ tự đọc."""
import numpy as np
from PIL import Image
from scipy import ndimage

def boxes(path, min_w=120, min_h=90):
    im = np.asarray(Image.open(path).convert('RGB')).astype(int)
    diff = (255 - im.min(axis=2))           # độ "đậm" so với nền trắng
    mask = diff > 28
    # bỏ nét mảnh (đường kẻ bảng, chữ): mở hình học
    mask = ndimage.binary_opening(mask, structure=np.ones((7, 7)))
    lab, n = ndimage.label(mask)
    out = []
    for sl in ndimage.find_objects(lab):
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        w, h = x1 - x0, y1 - y0
        if w < min_w or h < min_h: continue
        fill = mask[y0:y1, x0:x1].mean()
        if fill < 0.45: continue
        out.append([x0, y0, x1, y1])
    # gộp hộp chồng nhau
    out.sort(key=lambda b: (b[1] // 60, b[0]))
    return out


def hlines(path, frac=0.45):
    """Toạ độ y các đường kẻ ngang dài (bảng)."""
    im = np.asarray(Image.open(path).convert('L')).astype(int)
    dark = im < 150
    W = im.shape[1]
    ys = [y for y in range(im.shape[0]) if dark[y].sum() > frac * W]
    out = []
    for y in ys:
        if not out or y - out[-1][-1] > 3: out.append([y])
        else: out[-1].append(y)
    return [int(sum(g) / len(g)) for g in out]


def vlines(path, y0, y1, frac=0.8):
    im = np.asarray(Image.open(path).convert('L')).astype(int)
    dark = im[y0:y1] < 150
    xs = [x for x in range(im.shape[1]) if dark[:, x].mean() > frac]
    out = []
    for x in xs:
        if not out or x - out[-1][-1] > 3: out.append([x])
        else: out[-1].append(x)
    return [int(sum(g) / len(g)) for g in out]


def bands(path, thr=10, min_gap=18):
    """Các dải ngang có nội dung (giữa các khoảng trắng ≥ min_gap px)."""
    im = np.asarray(Image.open(path).convert('L')).astype(int)
    W = im.shape[1]
    ink = ((im[:, int(W * 0.06):int(W * 0.94)] < 200).sum(axis=1)) > thr
    out, start, gap = [], None, 0
    for y, v in enumerate(ink):
        if v:
            if start is None: start = y
            gap = 0
        elif start is not None:
            gap += 1
            if gap >= min_gap: out.append([start, y - gap]); start = None; gap = 0
    if start is not None: out.append([start, len(ink)])
    return out
