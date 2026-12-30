#!/usr/bin/env python3
"""Tạo âm thanh đọc cho bài luyện kỹ năng (content/<sách>/skills-<N>.json — dùng chung web Boya và web HSK).

Cách dùng:
    python3 tools/skills_audio.py content/boya-1/skills-1.json

Cần mô hình đọc tiếng Trung (Matcha zh-baker của sherpa-onnx + vocoder vocos, không để trong repo):
    pip install --break-system-packages sherpa-onnx soundfile
    mkdir -p /tmp/tts && cd /tmp/tts
    curl -L -o mb.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/matcha-icefall-zh-baker.tar.bz2 && tar xjf mb.tar.bz2
    curl -L -O https://github.com/k2-fsa/sherpa-onnx/releases/download/vocoder-models/vocos-22khz-univ.onnx
Đặt biến TTS_DIR nếu để mô hình chỗ khác (mặc định /tmp/tts/matcha-icefall-zh-baker).
(Đã thử MeloTTS: đọc sai 谢谢 và nuốt 不是 đầu câu, nên không dùng.)
Kiểm tra lại bằng nhận dạng giọng nói (paraformer-zh-small) trước khi đẩy lên.

Mỗi câu thoại ("tts": [{"s": nhân vật, "t": câu}]) thành một tệp mp3 trong media/<bài>/sk/,
tên tệp là mã băm của giọng + câu nên chạy lại không tạo trùng. Giọng lấy từ cast[nhân vật].v:
F (nữ), F2 (nữ cao hơn), F3 (nữ trẻ, 中村), M (nam), M2 (nam trẻ). Kết quả ghi "au" vào JSON.
"""
import hashlib, json, os, subprocess, sys

TTS_DIR = os.environ.get('TTS_DIR', '/tmp/tts/matcha-icefall-zh-baker/')
VOCODER = os.environ.get('TTS_VOCODER', '/tmp/tts/vocos-22khz-univ.onnx')
VOICE = {'F': 1.0, 'F2': 1.07, 'F3': 1.04, 'M': 0.80, 'M2': 0.87}
_tts = None


def engine():
    global _tts
    if _tts is None:
        import sherpa_onnx
        d = TTS_DIR.rstrip('/') + '/'
        lx = open(d + 'lexicon.txt', encoding='utf-8').read()
        if '\n嘚 de1' in lx: open(d + 'lexicon.txt', 'w', encoding='utf-8').write(lx.replace('\n嘚 de1', '\n嘚 dei3'))
        cfg = sherpa_onnx.OfflineTtsConfig(
            model=sherpa_onnx.OfflineTtsModelConfig(
                matcha=sherpa_onnx.OfflineTtsMatchaModelConfig(acoustic_model=d + 'model-steps-3.onnx', vocoder=VOCODER,
                                                              lexicon=d + 'lexicon.txt', tokens=d + 'tokens.txt', dict_dir=d + 'dict'),
                num_threads=2),
            rule_fsts=d + 'phone.fst,' + d + 'date.fst,' + d + 'number.fst')
        _tts = sherpa_onnx.OfflineTts(cfg)
    return _tts


DIG = dict(zip('0123456789', '零幺二三四五六七八九'))


def doc_so(text):
    """Dãy số (số phòng, số điện thoại, tuyến xe 3 chữ số trở lên) đọc TỪNG chữ số, 1 = 幺 yāo (Bài 8, 19/12/2026);
    số 1–2 chữ số (21路, 5号楼) để máy đọc như số đếm."""
    import re
    return re.sub(r'\d{3,}', lambda m: ''.join(DIG[c] for c in m.group()), text)


def doc_chu(t):
    """Chữ đa âm (28/12/2026): máy đọc 得 (děi, phải) thành dé, 吐 tù thành tǔ, 地 (de) thành dì → đổi sang chữ cùng âm.
    得 sau động từ + mức độ (跑得很快) = 的; 觉得, 记得… giữ nguyên; còn lại là děi → 嘚 (từ điển máy đọc được sửa thành dei3 trong engine())."""
    import re
    t = re.sub(r'(不停|兴|服|热情|慢慢|好好儿?|认真|很快|开心|着急|客气|生气)地', r'\1的', t).replace('吐', '兔').replace('OK', '欧开')
    t = re.sub(r'教(?![室学师材育练授程])', '交', t)   # 教 (jiāo) dạy: máy đọc thành jiào
    t = re.sub(r'得多(?=[。，！？了呢吧啊”]|$)', '的多', t)   # 冷得多
    # 长 đứng riêng máy đọc thành zhǎng; nghĩa "dài" (cháng) → 尝 cùng âm. Giữ zhǎng: 长大, 长得, 长什么样, 校长, 班长… (30/12/2026)
    t = re.sub(r'(?<=[很真太最更挺多好比不这那])长(?![大得高什])', '尝', t)
    t = re.sub(r'(?<=[发子间路条])长(?=[吗呢吧啊了。，！？”]|$)|(?<=的)长(?=[吗。，！？”]|$)|(?<!长)长(?=头发|耳朵|鼻子|裙|裤|时间)', '尝', t)
    t = re.sub(r'(?<=[跑打游踢唱说睡学写做吃看玩儿来开考长走听过起住病累美忙交下穿喝画读买卖骑拿坐笑跳])得(?=[很太不真非怎特比挺好快慢多累晚早漂清最更大小高远近对少有没一干那这越])', '的', t)
    return re.sub(r'(?<![觉记认舍懂显])得(?![了到])|(?<=[还就都也我你他们])得', '嘚', t)


def synth(text, voice, out_mp3):
    import soundfile as sf
    # 谁 trong câu bị máy đọc nuốt mất; viết dạng phồn thể 誰 thì đọc rõ (kiểm ASR 12/12/2026)
    a = engine().generate(doc_chu(doc_so(text)).replace('——', '，').replace('谁', '誰'), sid=0, speed=0.85)
    wav = out_mp3[:-4] + '.wav'
    sf.write(wav, a.samples, a.sample_rate)
    f = VOICE.get(voice, 1.0)
    sr = a.sample_rate
    af = 'apad=pad_dur=0.15' if f == 1.0 else f'asetrate={int(sr * f)},aresample={sr},atempo={1 / f:.4f},apad=pad_dur=0.15'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wav, '-af', af, '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '48k', out_mp3], check=True)
    os.remove(wav)


def concat(parts, out_mp3, gap=0.45):
    lst = out_mp3 + '.txt'
    sil = os.path.join(os.path.dirname(out_mp3), '_gap.mp3')
    if not os.path.exists(sil):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=44100:cl=mono', '-t', str(gap), '-c:a', 'libmp3lame', '-b:a', '48k', sil], check=True)
    with open(lst, 'w') as fh:
        for i, p in enumerate(parts):
            if i:
                fh.write(f"file '{os.path.abspath(sil)}'\n")
            fh.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-ac', '1', '-ar', '44100', '-c:a', 'libmp3lame', '-b:a', '48k', out_mp3], check=True)
    os.remove(lst)


def main(path):
    base = os.path.dirname(path)
    data = json.load(open(path, encoding='utf-8'))
    n = data['lesson']
    cast = data.get('cast', {})
    outdir = os.path.join(base, 'media', n, 'sk')
    os.makedirs(outdir, exist_ok=True)
    made = 0

    def line_file(line):
        nonlocal made
        if line.get('au') and ('/sk/' not in line['au'] or not line['au'].startswith(f'media/{n}/')) and os.path.exists(os.path.join(base, line['au'])):
            return line['au']          # âm thật của sách (k1-1.mp3, w-*.mp3…) thì giữ nguyên (web HSK, 14/12/2026)
        v = cast.get(line.get('s'), {}).get('v', 'F')
        h = hashlib.sha1((v + '|' + line['t']).encode()).hexdigest()[:10]
        rel = f'media/{n}/sk/{h}.mp3'
        if not os.path.exists(os.path.join(base, rel)):
            synth(line['t'], v, os.path.join(base, rel))
            made += 1
        line['au'] = rel
        return rel

    def group(lines):
        rels = [line_file(l) for l in lines]
        if len(rels) == 1:
            return rels[0]
        h = hashlib.sha1('+'.join(rels).encode()).hexdigest()[:10]
        rel = f'media/{n}/sk/d{h}.mp3'
        if not os.path.exists(os.path.join(base, rel)):
            concat([os.path.join(base, r) for r in rels], os.path.join(base, rel))
        return rel

    for hall in data['halls'].values():
        for part in hall.get('parts', []):
            for it in part['items']:
                if it.get('au', '').startswith('media/') and not it['au'].startswith(f'media/{n}/') and os.path.exists(os.path.join(base, it['au'])) and all(l.get('au') for l in it.get('tts', []) + (it.get('lines', []) if it.get('type') != 'seq' else [])): continue   # câu ôn tập lấy lại từ bài khác: giữ âm đã có (28/12/2026)
                if 'tts' in it:
                    it['au'] = group(it['tts'])
                if 'lines' in it and it.get('type') != 'seq':
                    it['au'] = group(it['lines'])
                if isinstance(it.get('q'), dict):
                    it['q']['au'] = line_file(it['q'])
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('Đã tạo', made, 'tệp âm thanh mới →', outdir)


if __name__ == '__main__':
    main(sys.argv[1])
