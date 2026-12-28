"""Đọc lại các câu máy đọc sai chữ đa âm sau khi sửa skills_audio.doc_chu: python3 tools/doc_lai.py <thư mục cuốn>…"""
import glob, json, os, sys
import skills_audio as S
for C in sys.argv[1:]:
    for f in sorted(glob.glob(C + '/skills-*.json')):
        d = json.load(open(f)); base = C.rstrip('/') + '/'; n = 0; seen = set()
        def di(x):
            global n
            if isinstance(x, dict):
                if 'au' in x and '/sk/' in str(x['au']) and 't' in x and S.doc_chu(x['t']) != x['t'] and x['au'] not in seen:
                    seen.add(x['au']); S.synth(x['t'], d['cast'].get(x.get('s'), {}).get('v', 'F'), base + x['au']); n += 1
                for v in x.values(): di(v)
            elif isinstance(x, list):
                for v in x: di(v)
        di(d['halls'])
        if n:
            K = os.path.basename(f)[7:-5]
            for g in glob.glob(base + f'media/{K}/sk/d??????????.mp3'): os.remove(g)
            S.main(f); print(K, n, 'câu:', [x for x in list(seen)[:0]])
