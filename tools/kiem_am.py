#!/usr/bin/env python3
"""Kiểm âm câu luyện tập bằng nhận dạng giọng nói, câu nào máy nghe sai thì đọc lại (tối đa 8 lần).
Dùng sau skills_audio.py:  python3 tools/kiem_am.py 4
Cần mô hình nhận dạng paraformer-zh-small trong /tmp/tts (xem đầu skills_audio.py, tải thêm
sherpa-onnx-paraformer-zh-small-2024-03-09.tar.bz2 cùng chỗ). Đồng âm 他/她, 卫/伟 coi là đúng.
Câu còn "VẪN SAI" thì đổi nhân vật/giọng hoặc tách câu trong baiNN.py.
"""
import glob, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, sherpa_onnx
import skills_audio as S

ASR = os.environ.get('ASR_DIR', '/tmp/tts/sherpa-onnx-paraformer-zh-small-2024-03-09/')
rec = sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=ASR + 'model.int8.onnx', tokens=ASR + 'tokens.txt', num_threads=2)


def hear(p):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
    s = rec.create_stream(); s.accept_waveform(16000, np.frombuffer(raw, np.int16).astype(np.float32) / 32768); rec.decode_stream(s)
    return s.result.text


NUM = {'0': '零', '1': '一', '2': '二', '3': '三', '4': '四', '5': '五', '6': '六', '7': '七', '8': '八', '9': '九'}


def norm(t):
    t = S.doc_so(t)  # dãy số → từng chữ số (như khi đọc)
    def so(m):  # số ngắn (5号楼, 21路) đọc như số đếm
        x = m.group(); n = int(x)
        if n < 10: return NUM[x]
        return (NUM[str(n // 10)] if n >= 20 else '') + '十' + (NUM[str(n % 10)] if n % 10 else '')
    t = re.sub(r'\d{1,2}', so, t)
    return re.sub(r'[^一-鿿]', '', t).replace('她', '他').replace('伟', '卫').replace('幺', '一').replace('儿', '')


def main(n):
    base = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.environ.get('YY_BOOK_DIR', 'content/boya-1')) + '/'  # web HSK: YY_BOOK_DIR=content/hsk-1
    path = base + f'skills-{n}.json'
    d = json.load(open(path, encoding='utf-8')); cast = d['cast']
    seen, fixed, still = set(), 0, []
    for h in d['halls'].values():
        for p in h.get('parts', []):
            for it in p['items']:
                ls = list(it.get('tts', [])) + ([it['q']] if isinstance(it.get('q'), dict) else []) + (it.get('lines', []) if it.get('type') == 'passage' else [])
                for l in ls:
                    if 'au' not in l or l['au'] in seen: continue
                    seen.add(l['au'])
                    if norm(hear(base + l['au'])) == norm(l['t']): continue
                    v = cast.get(l['s'], {}).get('v', 'F'); ok = False
                    for _ in range(8):
                        S.synth(l['t'], v, base + l['au'])
                        r = hear(base + l['au'])
                        if norm(r) == norm(l['t']): ok = True; break
                    if ok: fixed += 1
                    else: still.append((l['s'], l['t'], r))
    # ghép lại các tệp hội thoại (d + 10 ký tự) để nhận câu vừa đọc lại
    for f in glob.glob(base + f'media/{n}/sk/d??????????.mp3'): os.remove(f)
    S.main(path)
    print('Đã đọc lại', fixed, 'câu; còn sai:', len(still))
    for x in still: print('  VẪN SAI', *x)


if __name__ == '__main__':
    main(sys.argv[1])
