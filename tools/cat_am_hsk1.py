"""Tự cắt âm sách HSK 1 (từ Bài 8): thoại theo từng lời, bảng 生词 theo từng từ — tách khoảng lặng rồi so với văn bản bằng nhận dạng giọng nói (paraformer).
from cat_am_hsk1 import CatAm; c = CatAm('8', thư mục âm); c.thoai('8-1','k1',[lời…]); c.tu('8-2','tm1',[(chữ, khoá)…]); in bảng kết quả để soát."""
import difflib, subprocess, sys
import numpy as np
from pypinyin import lazy_pinyin
import chuan_bi_hsk2 as cb
A = '/tmp/tts/sherpa-onnx-paraformer-zh-small-2024-03-09/'


def khoa(t): return lazy_pinyin(''.join(c for c in t if '一' <= c <= '鿿'))
def giong(a, b): return difflib.SequenceMatcher(None, khoa(a), khoa(b)).ratio()


class CatAm:
    def __init__(self, n, src):
        import sherpa_onnx
        self.n, self.src = n, src
        self.rec = sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=A + 'model.int8.onnx', tokens=A + 'tokens.txt', num_threads=2)

    def load(self, f):
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'{self.src}/{f}.mp3', '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
        return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

    def nghe(self, x):
        z = np.zeros(3200, np.float32); s = self.rec.create_stream(); s.accept_waveform(16000, np.concatenate([z, x, z])); self.rec.decode_stream(s); return s.result.text

    @staticmethod
    def doan(x, thr, gap):
        f = 160; n = len(x) // f; on = np.array([np.sqrt((x[i * f:(i + 1) * f] ** 2).mean()) for i in range(n)]) > thr
        out = []; st = last = None
        for i, o in enumerate(on):
            if o:
                if st is None: st = i
                last = i
            elif st is not None and i - last > gap * 100: out.append((st / 100, (last + 1) / 100)); st = None
        if st is not None: out.append((st / 100, (last + 1) / 100))
        return [s for s in out if s[1] - s[0] > 0.09]

    def thoai(self, f, k, loi):
        x = self.load(f); S = self.doan(x, 0.010, 0.22); i = 0; T = [self.nghe(x[int(a * 16000):int(b * 16000)]) for a, b in S]
        # quy hoạch động: chia dãy đoạn S thành len(loi) nhóm liên tiếp giống nhất
        m, n = len(loi), len(S); sc = {}
        def s(a, b, j): return giong(''.join(T[a:b]), loi[j]) * (len(khoa(loi[j])) + 2)
        best = [[-1e9] * (n + 1) for _ in range(m + 1)]; bk = [[0] * (n + 1) for _ in range(m + 1)]; best[0][0] = 0
        for j in range(1, m + 1):
            for b in range(j, n + 1):
                for a in range(max(j - 1, b - 8), b):
                    v = best[j - 1][a] + s(a, b, j - 1)
                    if v > best[j][b]: best[j][b] = v; bk[j][b] = a
        b = n; cuts = []
        for j in range(m, 0, -1): a = bk[j][b]; cuts.append((a, b)); b = a
        for j, ((a, b), l) in enumerate(zip(cuts[::-1], loi), 1):
            t0, t1 = S[a][0], S[b - 1][1]; cb.cut(self.n, f'{self.src}/{f}.mp3', t0, t1, f'{k}-{j}')
            got = self.nghe(x[int(max(0, t0 - .05) * 16000):int((t1 + .1) * 16000)]); g = giong(got, l)
            print(f'  {k}-{j} {t0:.2f}-{t1:.2f}', 'OK' if g > .92 else f'?? {l} ← {got}')
        cb.whole(self.n, f'{self.src}/{f}.mp3', f'{k}-all')

    def tu(self, f, k, words, thu=None):
        """bảng 生词: mỗi từ đọc 2 lần; chọn lần đọc nhận dạng đúng (ưu tiên lần 2)"""
        x = self.load(f); n = len(words); S = None
        for thr in (0.010, 0.014, 0.02, 0.007, 0.03):
            for gap in (0.45, 0.4, 0.35, 0.3, 0.26, 0.22, 0.18, 0.15, 0.12, 0.1):
                c = self.doan(x, thr, gap)
                if len(c) == 2 * n: S = c; break
            if S: break
        if not S: print(f'!! {f}: không tách được {2 * n} đoạn', [len(self.doan(x, 0.012, g)) for g in (.45, .35, .25, .15)]); return
        for j, (w, key) in enumerate(words):
            c = []
            for (a, b), uu in ((S[2 * j + 1], .05), (S[2 * j], 0)):
                t = self.nghe(x[int(a * 16000):int(b * 16000)]); c.append((giong(t, w) + uu, a, b, t))
            g, a, b, t = max(c); cb.cut(self.n, f'{self.src}/{f}.mp3', a, b, 'w-' + key, 0.12)
            print(f'  w-{key} {w} {a:.2f}-{b:.2f}', 'OK' if g > .9 else f'? nghe: {[q[3] for q in c]}')
        cb.whole(self.n, f'{self.src}/{f}.mp3', k)
