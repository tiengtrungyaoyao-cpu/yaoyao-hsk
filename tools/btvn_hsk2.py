"""BTVN (Thanh Đăng) HSK 2 = bài tập SBT 新HSK教程2 学练手册 (Sổ tay học và luyện tập) Y NGUYÊN.
Hàm chung cho mọi bài:
  - render(pdf, trang) → ảnh trang 150 dpi; crop(trang, hộp, tên) → ảnh câu hỏi trong media/N/bt/
  - cat_am(mp3, cau_dau, ...) → cắt âm từng câu nghe (từ lúc đọc số câu tới hết lần đọc thứ hai) từ file nghe SBT, dò bằng ASR
  - các hàm tạo câu: L1 (nghe chọn tranh theo hàng), L2 (nghe hội thoại chọn tranh A–F), L3 (nghe chọn đáp án chữ),
    R1 (đọc chọn tranh), R2 (chọn từ điền chỗ trống), R3 (nối câu), R4 (đọc đoạn chọn đáp án), W1 (ghép bộ kiện), W2 (viết chữ theo pinyin)
Không phiên âm ở câu hỏi (cô chốt 15/12/2026), trừ chỗ đề cho pinyin để viết chữ.
SBT tiếng Việt (HSK2 SỔ TAY HỌC VÀ LUYỆN TẬP.pdf): trang PDF = trang in + 10; mỗi bài 10 trang, Bài N bắt đầu trang in 10(N−1)+1.
Đáp án: 02.新HSK教程2 学练手册 习题答案.pdf; lời nghe: 02.新HSK教程2 学练手册 听力材料.pdf; âm: SBT H2 BÀI N.mp3."""
import os, re, subprocess, difflib, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = ROOT + 'content/hsk-2/'
SBT = next((p for p in ('/mnt/user-data/uploads/HSK2/FILE SÁCH HSK2/HSK2 SỔ TAY HỌC VÀ LUYỆN TẬP.pdf',) if os.path.exists(p)), '/mnt/user-data/uploads/HSK2_SỔ_TAY_HỌC_VÀ_LUYỆN_TẬP.pdf')
TMP = '/tmp/sbt-hsk2/'


def page_png(page):
    os.makedirs(TMP, exist_ok=True)
    out = TMP + f'p{page:03d}.png'
    if not os.path.exists(out):
        subprocess.run(['pdftoppm', '-r', '150', '-png', '-f', str(page), '-l', str(page), '-singlefile', SBT, out[:-4]], check=True)
    return out


def crop(key, page, box, name):
    d = C + f'media/{key}/bt/'; os.makedirs(d, exist_ok=True)
    Image.open(page_png(page)).convert('RGB').crop(box).save(d + name + '.webp', quality=82)
    return f'media/{key}/bt/{name}.webp'


WB = '/mnt/user-data/uploads/HSK2/FILE SÁCH HSK2/New HSK Course Workbook 2 (HSK3.0).pdf'  # bản tiếng Anh: cùng câu, cùng tranh, NÉT và tươi màu hơn bản Việt


def crop_net(key, trang_in, box, name, pdf=WB, lech=2, xoay=0, thu_muc='bt/'):
    """cắt tranh từ ảnh gốc nhúng trong bản SBT/sách nét nhất (cô chốt 22/12/2026: lấy ảnh nét nhất nhưng phải đúng với sách).
    box theo tỉ lệ 0–1 của trang; trang PDF = trang in + lech (SBT tiếng Anh +2; sách 新HSK2教程.pdf +16, xoay 180 khi trang bị ngược)."""
    os.makedirs(TMP, exist_ok=True); d = C + f'media/{key}/{thu_muc}'; os.makedirs(d, exist_ok=True)
    pre = TMP + f'net-{os.path.basename(pdf)[:6]}-{trang_in}'
    if not os.path.exists(pre + '-000.jpg'): subprocess.run(['pdfimages', '-all', '-f', str(trang_in + lech), '-l', str(trang_in + lech), pdf, pre], check=True)
    im = Image.open(pre + '-000.jpg').convert('RGB')
    if xoay: im = im.rotate(xoay)
    w, h = im.size
    im = im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h))); im.thumbnail((1500, 1500))
    im.save(d + name + '.webp', quality=88)
    return f'media/{key}/{thu_muc}{name}.webp'

# ---------------- âm ----------------
_rec = None
def _asr():
    global _rec
    if _rec is None:
        import sherpa_onnx
        A = '/tmp/tts/sherpa-onnx-paraformer-zh-small-2024-03-09/'
        _rec = sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=A + 'model.int8.onnx', tokens=A + 'tokens.txt', num_threads=4)
    return _rec


def load(f):
    import numpy as np
    out = subprocess.run(['ffmpeg', '-v', 'quiet', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(out, np.float32)


def segments(f, minsil=0.45):
    import numpy as np
    a = load(f); hop = 160
    e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    thr = max(0.008, np.percentile(e, 30) * 2)
    v = e > thr; segs = []; st = None; sil = 0; ms = int(minsil * 100)
    for i, x in enumerate(v):
        if x:
            if st is None: st = i
            sil = 0
        elif st is not None:
            sil += 1
            if sil >= ms: segs.append((st, i - sil + 1)); st = None; sil = 0
    if st is not None: segs.append((st, len(v)))
    out = []
    for s0, s1 in segs:
        if s1 - s0 < 12: continue
        t0, t1 = s0 / 100, s1 / 100
        s = _asr().create_stream(); s.accept_waveform(16000, a[int(t0 * 16000):int(t1 * 16000)]); _asr().decode_stream(s)
        out.append((t0, t1, s.result.text))
    return out


HZ = lambda s: re.sub(r'[^一-鿿]', '', s).replace('地', '的').replace('她', '他').replace('呀', '啊')


def sim(a, b):
    a, b = HZ(a), HZ(b)
    if not a or not b: return 0
    if b[:6] in a or a[:6] in b: return 1
    return difflib.SequenceMatcher(None, a, b).ratio()


def cat_am(key, mp3, firsts, prefix='sbt', parts=None, verbose=True):
    """firsts: câu đầu của mỗi câu nghe theo thứ tự (lời nghe SBT). parts: số câu mỗi phần (để cắt câu cuối phần trước đầu đề phần sau).
    Trả về [đường dẫn âm]. Mỗi đoạn: từ lúc đọc số câu tới hết lần đọc thứ hai."""
    segs = segments(mp3)
    idx = []; j = 0
    prev = None
    for t in firsts:
        # bỏ qua lần đọc thứ hai của câu trước (giống câu trước hơn câu đang tìm)
        while j < len(segs) and (sim(segs[j][2], t) < 0.5 or (prev and sim(segs[j][2], prev) > sim(segs[j][2], t))): j += 1
        prev = t
        if j >= len(segs): raise SystemExit(f'!! không thấy câu nghe: {t}')
        i0 = j
        while i0 > (idx[-1] + 1 if idx else 0) and segs[i0][0] - segs[i0 - 1][1] < 0.8: i0 -= 1   # đầu câu bị máy nghe sai → lùi về đầu câu
        idx.append(i0); j += 1
    heads = [k for k, s in enumerate(segs) if '部分' in s[2] or '现在开始' in s[2] or '例如' in s[2]]
    out = []
    d = C + f'media/{key}/bt/'; os.makedirs(d, exist_ok=True)
    for q, k in enumerate(idx):
        start = segs[k][0] - 0.25
        if k > 0 and segs[k][0] - segs[k - 1][1] < 2.6 and segs[k - 1][1] - segs[k - 1][0] < 1.2:   # số câu đọc ngay trước
            start = segs[k - 1][0] - 0.25
        nxt = idx[q + 1] if q + 1 < len(idx) else len(segs)
        stop = min([h for h in heads if h > k] + [nxt])
        if stop == nxt and q + 1 < len(idx):
            kk = nxt
            if kk - 1 > k and segs[kk][0] - segs[kk - 1][1] < 2.6 and segs[kk - 1][1] - segs[kk - 1][0] < 1.2: kk -= 1
            stop = kk
        end = segs[stop - 1][1] + 0.4
        f = f'{prefix}-{q + 1}.mp3'
        subprocess.run(['ffmpeg', '-v', 'quiet', '-y', '-i', mp3, '-ss', f'{start:.2f}', '-to', f'{end:.2f}', '-ac', '1', '-b:a', '64k', d + f], check=True)
        if verbose: print(f'  câu {q + 1}: {start:.1f}–{end:.1f}s  {" / ".join(s[2] for s in segs[k:stop])[:90]}')
        out.append(f'media/{key}/bt/{f}')
    return out


# ---------------- câu hỏi ----------------
_n = [0]
def _id():
    _n[0] += 1; return f'q{_n[0]}'
def reset(): _n[0] = 0
LET = 'ABCDEF'


def mc(q, opts, a, ex='', **kw):
    d = dict(id=_id(), type='mc', q=q, opts=opts, a=a, ex=ex); d.update({k: v for k, v in kw.items() if v}); return d


def L1(au, img, ans, ex):            # nghe câu, chọn tranh A/B/C (ảnh cả hàng)
    return mc('', ['A', 'B', 'C'], ans, ex, au=au, img=img)
def L2(au, ans, ex, n=4):            # nghe hội thoại, chọn tranh (ảnh chung của phần)
    return mc('', list(LET[:n]), ans, ex, au=au)
def L3(au, opts, ans, ex):           # nghe hội thoại + câu hỏi, chọn đáp án chữ
    o = [f'{LET[i]} {x}' for i, x in enumerate(opts)]
    return mc('', o, o[LET.index(ans)], ex, au=au)
def R1(zh, ans, ex, n=4):            # đọc câu, chọn tranh (ảnh chung)
    return mc(zh, list(LET[:n]), ans, ex)
def R2(q, ans, ex):                  # điền từ (bank ở phần)
    return dict(id=_id(), type='fill', q=q, a=ans, ex=ex)
def R3(zh, opts, ans, ex):           # nối câu: opts = các câu A–E của phần
    o = [f'{LET[i]} {x}' for i, x in enumerate(opts)]
    return mc(zh, o, o[LET.index(ans)], ex)
def R4(passage, ques, opts, ans, ex):
    o = [f'{LET[i]} {x}' for i, x in enumerate(opts)]
    return mc('★ ' + ques, o, o[LET.index(ans)], ex, zh=passage)
def W1(word, shown, py, opts, ans, ex):  # ghép bộ kiện: shown = chữ còn thiếu bộ kiện, vd '＿夬乐'
    o = [f'{LET[i]} {x}' for i, x in enumerate(opts)]
    return mc(f'{shown}（{py}）', o, o[LET.index(ans)], ex)
def W2(q, acc, ex):                  # viết chữ Hán theo pinyin trong ngoặc
    return dict(id=_id(), type='text', q=q, acc=acc if isinstance(acc, list) else [acc], a=acc[0] if isinstance(acc, list) else acc, ex=ex)
def PHOTO(q):
    return dict(id=_id(), type='photo', q=q)
