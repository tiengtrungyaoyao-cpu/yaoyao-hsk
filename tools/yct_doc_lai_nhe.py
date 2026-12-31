"""Đọc lại mọi câu máy đọc của khu YCT có từ thanh nhẹ (skills_audio.THANH_NHE), giữ nguyên tên tệp:
  python3 tools/yct_doc_lai_nhe.py          (cần mô hình đọc + nhận dạng trong /tmp/tts, xem skills_audio.py, kiem_am.py)
Âm cắt từ băng sách (w/, s/) không đụng tới."""
import glob, hashlib, json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0, R + '/tools')
import skills_audio as S, kiem_am as A
CAU = {}
def di(x, c):
    if isinstance(x, dict):
        a, z = x.get('au'), x.get('zh') or x.get('h')
        if isinstance(a, str) and z and '/sk/' in '/' + a: CAU[f'content/yct-{1 if a[:2] == "1:" else c}/media/' + a.removeprefix('1:')] = z
        for v in x.values(): di(v, c)
    elif isinstance(x, list):
        for v in x: di(v, c)
for c in (1, 2):
    for f in sorted(glob.glob(f'content/yct-{c}/*.json')):
        if 'phat-am' not in f: di(json.load(open(f)), c)
def giong(p, z):
    h = os.path.basename(p)[:-4]
    for v in ('F', 'M2', 'F2', 'F3', 'M'):
        for t in (z, z + '。', z.replace('\n', '/'), z.replace('\n', '|')):
            if hashlib.md5((v + t).encode()).hexdigest()[:10] == h: return v, t
def tieng(p, v, t):
    ps = t.replace('|', '/').split('/')
    if len(ps) == 1: return S.synth(t, v, p)
    q = [p[:-4] + f'_t{i}.mp3' for i in range(len(ps))]
    for i, x in enumerate(ps): S.synth(x, 'F' if i % 2 == 0 else 'F2' if '|' in t and v != 'F' else 'M2', q[i])
    S.concat(q, p); [os.remove(x) for x in q]
def chuan(t): return S.doc_chu(S.doc_so(t)).replace('——', '，').replace('谁', '誰')
if __name__ == '__main__':
    n = 0; la = []; sai = []
    I, N = map(int, (sys.argv[1:] + ['0', '1'])[:2])  # chia phần để chạy song song: 0 4, 1 4…
    for p, z in sorted(CAU.items())[I::N]:
        g = giong(p, z)
        if not any(S.doc_nhe(chuan(x), chi_hoi=True) for x in z.split('\n')): continue
        if not g: la.append((p, z)); continue
        dich = A.norm(z); cu = A.norm(A.hear(p))
        for lan in range(5):
            tieng(p, *g); r = A.norm(A.hear(p))
            if r == dich: break
        else: sai.append((p, z.replace('\n', '/'), r, cu))
        n += 1
    print('Đã đọc lại', n, '\nkhông rõ giọng', len(la), la, '\nmáy nghe chưa khớp', len(sai)); [print(*x) for x in sai]
