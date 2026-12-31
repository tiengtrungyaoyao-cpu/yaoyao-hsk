#!/usr/bin/env python3
"""Tạo âm thanh đọc cho bài luyện kỹ năng (content/<sách>/skills-<N>.json — dùng chung web Boya và web HSK).

Cách dùng:
    python3 tools/skills_audio.py content/boya-1/skills-1.json

Cần mô hình đọc tiếng Trung (Matcha zh-baker của sherpa-onnx + vocoder vocos, không để trong repo):
    pip install --break-system-packages sherpa-onnx soundfile onnx onnxruntime praat-parselmouth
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


# ---- THANH NHẸ (31/12/2026, cô báo 奶奶 弟弟 哥哥 đọc sai) ----
# Từ điển gốc của máy đọc ghi âm tiết sau đủ thanh (弟弟 = di4 di4, 奶奶 = nai3 nai3 nên bị biến điệu thành nái nǎi).
# Từ có thanh nhẹ mới → thêm vào đây; "1" = âm tiết giữ nguyên thanh, "0" = đọc nhẹ. ASR không bắt được lỗi này: kiểm bằng cao độ, độ dài.
THANH_NHE = {
    '10': """爸爸 妈妈 哥哥 姐姐 弟弟 妹妹 爷爷 奶奶 叔叔 姑姑 舅舅 公公 婆婆 太太 宝宝 娃娃 星星 猩猩 月月 明明 豆豆 多多 贝贝 乐乐 圆圆 丽丽
        看看 听听 说说 试试 想想 问问 读读 写写 玩玩 走走 坐坐 尝尝 等等 找找 用用 聊聊 谢谢
        认识 喜欢 朋友 学生 先生 漂亮 眼睛 耳朵 头发 嘴巴 尾巴 早上 晚上 名字 多少 觉得 衣服 舒服 休息 知道 告诉 东西 聪明 便宜 葡萄 咳嗽 客气 关系
        事情 时候 地方 意思 月亮 明白 清楚 干净 热闹 暖和 凉快 麻烦 打算 商量 消息 窗户 钥匙 萝卜 黄瓜 蘑菇 骆驼 狐狸 蛤蟆 包子 个子 肚子
        大夫 师傅 姑娘 孩子 儿子 妻子 丈夫 亲戚 行李 故事 笑话 力气 脾气 运气 福气 胳膊 脑袋 指甲 屁股 眉毛 厉害 马虎 糊涂
        这个 那个 哪个 几个 一个 两个 三个 四个 五个 六个 七个 八个 九个 十个 半个 每个
        上边 下边 左边 右边 里边 外边 前边 后边 里面 外面 上面 下面 前面 后面 里头 外头 上头 下头 前头 后头 石头 木头 舌头 骨头 馒头 枕头
        坐下 回来 回去 进来 进去 出来 出去 上来 上去 下来 下去 过来 过去 起来
        家里 手里 心里 水里 书里 山里 城里 夜里 哪里 那里 这里 包里 碗里
        桌上 床上 书上 地上 头上 身上 路上 手上 车上 树上 山上 脸上 墙上 天上""",
    '100': '朋友们 孩子们 站起来 拿出来 走出去 跑出去 飞起来',
    '110': '没关系 小朋友 好朋友 男朋友 女朋友 大学生 小学生 中学生 留学生 男学生 女学生 洗衣服 穿衣服 买衣服 长头发 短头发 红衣服 新衣服 卖东西 买东西 吃东西 没意思 有意思 不舒服 不认识 不知道 不喜欢 不漂亮 桌子上 椅子上 房子里 屋子里 杯子里 盒子里 学校里 教室里 房间里 冰箱里 商店里 公园里',
    '101': '对不起 毛毛虫 玫瑰花',
}
DOI = {'桌子上': '100', '椅子上': '100', '房子里': '100', '屋子里': '100', '杯子里': '100', '盒子里': '100', '不客气': '110'}


MOI = set(' '.join(THANH_NHE.values()).split())


def them_thanh_nhe(lx):
    """lx = nội dung lexicon.txt gốc → bản có thanh nhẹ (kể cả X不X: 是不是, 好不好…)."""
    import re
    L = {}
    for ln in lx.split('\n'):
        a = ln.split()
        if len(a) > 1: L.setdefault(a[0], a[1:])
    IN = {}
    for mau, ds in THANH_NHE.items():
        for h in ds.split():
            IN[h] = DOI.get(h, mau)
    IN.update(DOI)
    def goc(h):
        if h in L and len(L[h]) == len(h): return list(L[h])
        r = []
        for c in h: r += L[c][:1]
        return r
    RIENG = {'喜欢': ['xi3', 'huan'], '不客气': ['bu2', 'ke4', 'qi'], '不认识': ['bu2', 'ren4', 'shi'], '不漂亮': ['bu2', 'piao4', 'liang'], '一个': ['yi2', 'ge'],
             '觉得': ['jue2', 'de'], '长头发': ['chang2', 'tou2', 'fa'], '好朋友': ['hao3', 'peng2', 'you'], '便宜': ['pian2', 'yi'], '大夫': ['dai4', 'fu'],
             '头发': ['tou2', 'fa'], '漂亮': ['piao4', 'liang'], '尾巴': ['wei3', 'ba'], '嘴巴': ['zui3', 'ba'], '朋友们': ['peng2', 'you', 'men'], '孩子们': ['hai2', 'zi', 'men'],
             '毛毛虫': ['mao2', 'mao', 'chong2'], '对不起': ['dui4', 'bu', 'qi3'], '哪里': ['na2', 'li3'], '好的': ['hao3', 'de'], '在家里': ['zai4', 'jia1', 'li']}
    bo = lambda p: re.sub(r'\d$', '', p)
    for h, m in IN.items(): L[h] = [p if k == '1' else bo(p) for p, k in zip(goc(h), m)]
    L.update(RIENG)
    for c in '是好要去吃喝看听说会能想大小多冷热高长忙累对远近难贵来在买快': L[f'{c}不{c}'] = [goc(c)[0], 'bu', goc(c)[0]]
    L['长不长'] = ['chang2', 'bu', 'chang2']; L['有没有'] = ['you3', 'mei', 'you3']
    # từ dài hơn trong từ điển gốc có chứa từ thanh nhẹ (vd. 老奶奶, 小弟弟) cũng đổi theo
    nhe = [h for h in ('爸爸 妈妈 哥哥 姐姐 弟弟 妹妹 爷爷 奶奶 叔叔 朋友 学生 眼睛 耳朵 头发 喜欢 认识 衣服 名字 漂亮 早上 晚上 尾巴 嘴巴 关系 舒服').split()]
    for w, p in list(L.items()):
        if len(w) > 2 and len(p) == len(w) and w not in IN and w not in RIENG:
            for h in nhe:
                i = w.find(h)
                if i >= 0: p = p[:i + 1] + [bo(p[i + 1])] + p[i + 2:]; L[w] = p
    return '\n'.join(f"{h} {' '.join(p)}" for h, p in L.items()) + '\n'


def am_doc(p, tk):
    """Âm tiết không thanh (nai, huan, di…) máy đọc CHƯA HỌC nên đọc méo chữ → cho đọc thanh 4 (âm rơi, gần thanh nhẹ nhất) rồi doc_nhe ép ngắn, nhẹ.
    Chỉ 的 了 么 子 们 吗 呢 吧 啊 là máy đã học."""
    if p[-1].isdigit() or p in ('de', 'le', 'me', 'zi', 'men', 'ma', 'ne', 'ba', 'a'): return p
    return next((p + k for k in '4123' if p + k in tk), p)


def engine():
    global _tts
    if _tts is None:
        import sherpa_onnx
        d = TTS_DIR.rstrip('/') + '/'
        # từ điển gốc giữ ở lexicon.goc.txt, bản đã sửa (嘚 = děi + thanh nhẹ) ghi lại mỗi lần chạy
        if not os.path.exists(d + 'lexicon.goc.txt'): os.rename(d + 'lexicon.txt', d + 'lexicon.goc.txt')
        lx = open(d + 'lexicon.goc.txt', encoding='utf-8').read().replace('\n嘚 de1', '\n嘚 dei3')
        lx = them_thanh_nhe(lx); open(d + 'lexicon.nhe.txt', 'w', encoding='utf-8').write(lx)
        tk = {l.rsplit(' ', 1)[0] for l in open(d + 'tokens.txt', encoding='utf-8')}
        open(d + 'lexicon.txt', 'w', encoding='utf-8').write('\n'.join(' '.join([a[0]] + [am_doc(p, tk) for p in a[1:]]) for a in (l.split() for l in lx.split('\n')) if a) + '\n')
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


_am = None
def doc_nhe(t, speed=0.85, chi_hoi=False):
    """Đọc câu có từ THANH_NHE rồi ép âm nhẹ cho NGẮN và NHẸ (mô hình học 弟弟 đủ thanh nên bỏ số thanh thôi chưa đủ).
    Lấy độ dài từng âm tiết ngay trong mô hình → Praat rút ngắn, hạ tiếng, đặt cao độ theo thanh đứng trước:
    sau thanh 1, 2 rơi vừa; sau thanh 3 hơi cao; sau thanh 4 thấp. Trả None nếu câu không có từ cần chỉnh hoặc có số/chữ Latinh."""
    global _am
    import re, numpy as np
    if re.search(r'[0-9A-Za-z]', t): return None
    engine(); d = TTS_DIR.rstrip('/') + '/'
    if _am is None:
        import onnx, onnxruntime as ort
        m = onnx.load(d + 'model-steps-3.onnx'); m.graph.output.append(onnx.helper.make_tensor_value_info('/Ceil_output_0', 1, None))
        doc = lambda f: {a[0]: a[1:] for a in (l.split() for l in open(d + f, encoding='utf-8')) if len(a) > 1}
        tk = {}
        for l in open(d + 'tokens.txt', encoding='utf-8'):
            a = l.rstrip('\n').rsplit(' ', 1); tk[a[0]] = int(a[1])
        _am = (ort.InferenceSession(m.SerializeToString()), ort.InferenceSession(VOCODER), doc('lexicon.nhe.txt'), doc('lexicon.goc.txt'), tk)
    am, voc, L, G, tk = _am
    PU = dict(zip('，、：；。！？,.!?', [',', ',', ',', ',', '.', '!', '?', ',', '.', '!', '?']))
    cau, cur, i = [], [], 0      # cur: [(token, cần chỉnh)]
    while i < len(t):
        if t[i] in PU:
            cur.append((PU[t[i]], 0))
            if PU[t[i]] in '.!?': cau.append(cur); cur = []
            i += 1; continue
        for n in range(min(10, len(t) - i), 0, -1):
            h = t[i:i + n]
            if h in L:
                g = G.get(h) or [G[c][0] for c in h if c in G]
                doi = L[h] != g or h in MOI
                cur += [(p, doi and k > 0 and not p[-1].isdigit() and h[k] not in '的了么子们') for k, p in enumerate(L[h])]; i += n; break
        else: i += 1
    if cur: cau.append(cur + [('.', 0)])
    if not any(x[1] for c in cau for x in c): return None
    if chi_hoi: return True
    import parselmouth
    from parselmouth.praat import call
    out = []; SR = 22050; H = 256
    for c in cau:
        ids = [1]
        for p, _ in c: ids += [tk[am_doc(p, tk)], 1]
        mel, du = am.run(None, {'x': np.array([ids]), 'x_length': np.array([len(ids)]), 'noise_scale': np.array([1.], np.float32), 'length_scale': np.array([1 / speed], np.float32)})
        mag, x, y = voc.run(None, {voc.get_inputs()[0].name: mel})
        S = (mag * (x + 1j * y))[0]; N = 1024; w = np.hanning(N + 1)[:-1]; T = S.shape[1]
        a = np.zeros(N + H * (T - 1)); q = np.zeros_like(a)
        for k, f in enumerate(np.fft.irfft(S.T, N)): a[k * H:k * H + N] += f * w; q[k * H:k * H + N] += w * w
        a = (a / np.maximum(q, 1e-6))[N // 2:N // 2 + H * (T - 1)]
        cs = np.concatenate([[0], np.cumsum(du.ravel() / speed)]) * H / SR
        s = parselmouth.Sound(a, SR); it = s.to_intensity(75, 0.005); xs = it.xs(); iv = it.values[0]; mx = iv.max()
        man = call(s, 'To Manipulation', 0.01, 90, 600); pt = call(man, 'Extract pitch tier'); dt = call(man, 'Extract duration tier')
        g = np.ones(len(a)); tt = np.arange(len(a)) / SR
        for j, (p, fix) in enumerate(c):
            if not fix: continue
            b = cs[2 * j + 1] - 0.4 * (cs[2 * j + 1] - cs[2 * j]); e = cs[2 * j + 3] - 0.4 * (cs[2 * j + 3] - cs[2 * j + 2])
            if j + 1 < len(c) and c[j + 1][0] in ',.!?':
                k = [z for z, v in zip(xs, iv) if b < z < e + 0.6 and v > mx - 26 and z < cs[min(2 * j + 4, len(cs) - 1)]]; e = max(k) if k else e
            b0 = cs[max(2 * j - 1, 0)]; k = j - 1
            while k > 0 and not c[k][0][-1].isdigit(): k -= 1
            th = c[k][0][-1]; f0, f1 = {'1': (262, 200), '2': (285, 212), '3': (300, 275), '4': (212, 172)}.get(th, (250, 200))
            if k < j - 1: f0, f1 = f0 * .9, f1 * .92
            call(pt, 'Remove points between', b, e); call(pt, 'Add point', b + 0.02, f0); call(pt, 'Add point', e - 0.01, f1)
            r = min(1, max(0.5, 0.62 * (b - b0) / (e - b), 0.12 / (e - b)))
            for z, v in ((b - .001, 1), (b, r), (e, r), (e + .001, 1)): call(dt, 'Add point', z, v)
            g[(tt >= b) & (tt <= e)] = 0.68
        g = np.convolve(np.pad(g, 330, 'edge'), np.ones(661) / 661, 'valid')
        call([pt, man], 'Replace pitch tier'); call([dt, man], 'Replace duration tier')
        # hạ tiếng trước khi ghép để đúng chỗ
        s2 = parselmouth.Sound(a * g, SR); m2 = call(s2, 'To Manipulation', 0.01, 90, 600); call([pt, m2], 'Replace pitch tier'); call([dt, m2], 'Replace duration tier')
        out.append(call(m2, 'Get resynthesis (overlap-add)').values[0])
    r = np.concatenate(out)
    # im lặng: đầu 0,08s, cuối 0,12s, giữa câu tối đa 0,28s (như bản đọc thường)
    F = 110; n = len(r) // F; e = np.sqrt((r[:n * F].reshape(n, F) ** 2).mean(1)) > np.abs(r).max() * 0.012
    k = np.flatnonzero(e); giu = []
    for u, v in zip(k, np.append(k[1:], -1)):
        giu.append((u, u + 1))
        if v > u + 1: giu.append((u + 1, v if v <= u + 57 else u + 29))
        if v > u + 57: giu.append((v - 28, v))
    giu = [(max(0, k[0] - 16), k[0])] + giu + [(k[-1] + 1, min(n, k[-1] + 25))]
    r = np.concatenate([r[u * F:v * F] for u, v in giu]); return r / max(1, np.abs(r).max() / 0.95)


def synth(text, voice, out_mp3, speed=0.85, lang=0.15):
    """speed nhỏ hơn = đọc chậm hơn (bài test HSK 1 dùng 0.7); lang = im lặng cuối câu (giây)"""
    import soundfile as sf
    # 谁 trong câu bị máy đọc nuốt mất; viết dạng phồn thể 誰 thì đọc rõ (kiểm ASR 12/12/2026)
    t = doc_chu(doc_so(text)).replace('——', '，').replace('谁', '誰')
    r = doc_nhe(t, speed)
    class a: samples = r; sample_rate = 22050
    if r is None: a = engine().generate(t, sid=0, speed=speed)
    wav = out_mp3[:-4] + '.wav'
    sf.write(wav, a.samples, a.sample_rate)
    f = VOICE.get(voice, 1.0)
    sr = a.sample_rate
    af = f'apad=pad_dur={lang}' if f == 1.0 else f'asetrate={int(sr * f)},aresample={sr},atempo={1 / f:.4f},apad=pad_dur={lang}'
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
