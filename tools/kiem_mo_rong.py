"""Kiểm TỪ VỰNG MỞ RỘNG THEO CHỦ ĐỀ không trùng giữa các bài trong một cuốn (cô chốt 22/12/2026).
Chạy: python3 tools/kiem_mo_rong.py content/<cuốn> [từ định thêm…] — in danh sách đã dùng, từ trùng, từ trùng từ mới của sách."""
import collections, glob, json, os, re, sys
C = sys.argv[1].rstrip('/'); W = collections.defaultdict(list); voc = {}
for f in glob.glob(C + '/*.json'):
    k = os.path.basename(f)[:-5]
    if k.isdigit():
        for v in json.load(open(f)).get('vocab', []): voc.setdefault(v['h'], k)
for f in sorted(glob.glob(C + '/slides-*.json'), key=lambda x: (len(x), x)):
    k = re.search('slides-(.*).json', f)[1]; ds = []
    for s in json.load(open(f))['slides']:
        T = lambda e: [''.join(r.get('t', '') for r in p['runs']) for p in e['tx']['p']] if e.get('tx') else []
        ti = next((''.join(T(e)) for e in s['els'] if e['n'] == 'Header title' and e.get('tx')), '')
        if 'ừ vựng mở rộng' not in ti: continue
        ds += [t.strip() for e in s['els'] for t in T(e) if re.fullmatch('[一-鿿]{1,6}', t.strip()) and t.strip() not in ('生词', '语法', '课文')]
    for h in dict.fromkeys(ds): W[h].append(k)
    if ds: print(f'Bài {k}:', ' '.join(dict.fromkeys(ds)))
print('TRÙNG GIỮA CÁC BÀI:', {h: b for h, b in W.items() if len(b) > 1} or 'không')
for h in sys.argv[2:]: print(h, '→ đã mở rộng ở bài', W[h] if h in W else '—', '· từ mới của sách ở bài', voc.get(h, '—'))
