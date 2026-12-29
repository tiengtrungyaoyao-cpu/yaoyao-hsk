#!/usr/bin/env python3
"""万词阁 Vạn Từ Các (29/12/2026): gộp 3 file từ vựng theo chủ đề của cô thành content/tu-vung/tu.json.
Nguồn: tools/tu-vung/hsk1.json, hsk2.json, hsk3.json (chép từ 3 file Excel: python3 tools/tu_vung.py nap <1.xlsx> <2.xlsx> <3.xlsx>).
Câu ví dụ + nghĩa: tools/tu-vung/vd-NN.json (theo chủ đề). Chủ đề nào CÓ tệp vd-NN.json thì mới hiện trên web.
Ngoại lệ âm: 渴 (âm sách Boya), 尝, 咸 làm tay — đừng xóa tệp trong content/tu-vung/a.
Chạy: python3 tools/tu_vung.py        (từ có âm sách dùng âm sách, thiếu thì đọc máy vào content/tu-vung/a/, kiểm bằng nhận dạng giọng nói)
"""
import collections, glob, hashlib, json, os, re, sys, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = R + '/content/tu-vung'; N = R + '/tools/tu-vung'
sys.path.insert(0, R + '/tools')
rd = lambda p: json.load(open(p, encoding='utf-8'))
def nap(files):
    import openpyxl
    for k, p in enumerate(files, 1):
        out = []
        for r in openpyxl.load_workbook(p, data_only=True)['Từ vựng'].iter_rows(min_row=5, values_only=True):
            if r[2]: out.append(dict(cd=r[1][:2], h=str(r[2]).strip(), p=str(r[3]).strip(), tl=(r[4] or '').strip(), m=str(r[5]).strip(), bai=str(r[7]).strip() if str(r[6]).startswith('Sách') else ''))
        json.dump(out, open(f'{N}/hsk{k}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(k, len(out))
CD = [('01','Chào hỏi & giao tiếp','问候与礼貌'),('02','Đại từ & thông tin cá nhân','人称与个人信息'),('03','Gia đình & con người','家庭与人物'),('04','Số đếm & lượng từ','数字与量词'),('05','Thời gian & ngày tháng','时间与日期'),('06','Trường học & học tập','学校与学习'),('07','Công việc & nghề nghiệp','工作与职业'),('08','Ăn uống','饮食'),('09','Mua sắm & tiền bạc','购物与钱'),('10','Địa điểm & phương hướng','地点与方位'),('11','Hoạt động & sở thích','日常活动与爱好'),('12','Thời tiết & sức khỏe','天气与健康'),('13','Đi lại & phương tiện','交通与出行'),('14','Tính từ miêu tả','描写词'),('15','Từ để hỏi & từ chức năng','常用虚词与疑问词'),('16','Nhà cửa & đồ dùng','家居与用品'),('17','Thiên nhiên & động vật','自然与动物'),('18','Cảm xúc & suy nghĩ','情感与想法')]
MK = {'\u0304':1,'\u0301':2,'\u030c':3,'\u0300':4}
def tach(p, h=None):            # phiên âm → [âm tiết có số thanh]; có chữ h thì chọn cách tách khớp âm từng chữ (xiàngǎng = xian+gang, hénèi = he+nei)
    if '/' in p: p = p.split('/')[0 if h == '谁' else -1]      # hai cách đọc: lấy cách đọc đủ thanh
    s = unicodedata.normalize('NFD', p.lower().replace('ü', 'v')).replace('u\u0308', 'v'); s = re.sub(r"\([^)]*\)", '', s)
    from pypinyin.constants import PINYIN_DICT
    from pypinyin.contrib.tone_convert import to_normal
    global OK
    if 'OK' not in globals(): OK = {to_normal(x, v_to_u=False).replace('ü', 'v') for v in PINYIN_DICT.values() for x in v.split(',')}
    out = []
    for w in re.split(r"[\s'’·,…\-]+", s):
        cs = []
        for c in w:
            if c in MK: cs[-1][1] = MK[c]
            elif c.isalpha(): cs.append([c, 0])
        def di(i):
            if i == len(cs): return []
            for n in range(6, 0, -1):
                y = ''.join(c[0] for c in cs[i:i+n])
                if len(cs[i:i+n]) == n and (y in OK or y == 'r') and sum(1 for c in cs[i:i+n] if c[1]) <= 1:
                    r = di(i + n)
                    if r is not None: return [y + str(max(c[1] for c in cs[i:i+n]) or 5)] + r
            return None
        r = di(0)
        if r is None: return None
        out += r
    zh = re.findall(r'[\u4e00-\u9fff]', h or '')
    if zh:
        from pypinyin import pinyin, Style
        A = [set(pinyin(z, style=Style.NORMAL, heteronym=True, v_to_u=False)[0]) | ({'r'} if z == '儿' else set()) for z in zh]
        cs = []
        for c in re.sub(r"[\s'’·,…\-]+", '', s):
            if c in MK: cs[-1][1] = MK[c]
            elif c.isalpha(): cs.append([c, 0])
        def g(i, k):
            if k == len(zh): return [] if i == len(cs) else None
            for y in A[k]:
                y = y.replace('ü', 'v'); q = cs[i:i + len(y)]
                if ''.join(c[0] for c in q) == y:
                    r = g(i + len(y), k + 1)
                    if r is not None: return [y + str(max(c[1] for c in q) or 5)] + r
        r = g(0, 0)
        if r: return r
        print('  tách theo từ điển:', h, p, out)
    return out
def am_sach():
    au = {}
    for b in ('hsk-1', 'hsk-2', 'hsk-3'):
        for f in sorted(glob.glob(f'{R}/content/{b}/*.json')):
            if re.fullmatch(r'\d+\.json', os.path.basename(f)):
                for x in rd(f).get('vocab', []):
                    if x.get('a') and os.path.exists(f'{R}/content/{b}/{x["a"]}'): au.setdefault((x['h'], ''.join(tach(x['p'], x['h']) or [])), f'{b}/{x["a"]}')
    return au
def may(t):
    """đọc máy + kiểm bằng nhận dạng; trả về đường dẫn"""
    import skills_audio as sa
    rel = 'tu-vung/a/' + hashlib.sha1(t.encode()).hexdigest()[:10] + '.mp3'; p = R + '/content/' + rel
    if not os.path.exists(p):
        if len(re.sub(r'[^\u4e00-\u9fff]', '', t)) > 4 or t[-1] in '。？！' and len(t) > 3: cau(t, p, sa)
        else: tu_ngan(re.sub(r'[^\u4e00-\u9fff]', '', t), p, sa)
        MOI.append((t, p))
    return rel
AM = lambda t: __import__('pypinyin').lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]', '', t).replace('儿', ''))
def cau(t, p, sa):
    """câu: đọc tối đa 5 lần tới khi nhận dạng ra đúng âm (không xét thanh); vẫn lệch thì giữ bản gần nhất và báo"""
    import difflib
    best = None
    for i in range(5):
        q = p[:-4] + f'_{i}.mp3'; sa.synth(t if i < 3 else t.replace('，', '。'), 'F' if i != 4 else 'F2', q); x = nghe(q); r = difflib.SequenceMatcher(None, AM(x), AM(t)).ratio()
        if best is None or r > best[0]:
            if best: os.remove(best[1])
            best = (r, q, x)
        else: os.remove(q)
        if r == 1: break
    os.replace(best[1], p)
    if best[0] < 1: print('  ? câu', t, '→', best[2])
def tu_ngan(h, p, sa):
    """từ ngắn máy hay đọc hụt: thử nhiều cách đọc, lấy bản nhận dạng ra đúng âm + thanh"""
    import subprocess; from pypinyin import lazy_pinyin, Style
    am = lambda t: lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]', '', t), style=Style.TONE3, neutral_tone_with_five=True)
    q = p[:-4] + '_.mp3'; giu = None
    for i, v in enumerate((h + ('！' if len(h) == 1 else ''), h + '。', h + '！', h, f'{h}。{h}。', f'{h}，{h}，{h}。', f'这是{h}。')):
        sa.synth(v, 'F', q)
        if i >= 4:       # lấy lần đọc cuối: cắt sau khoảng lặng cuối cùng
            o = subprocess.run(['ffmpeg', '-i', q, '-af', 'silencedetect=n=-38dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
            E = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]; T = float(re.search(r'time=\d+:\d+:([\d.]+)', o).group(1)); E = [x for x in E if x < T - .3]
            if not E: continue
            r = p[:-4] + '__.mp3'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(max(0, E[-1] - .06)), '-i', q, '-c:a', 'libmp3lame', '-b:a', '48k', r], check=True); os.replace(r, q)
        if am(nghe(q)) == am(h): os.replace(q, p); return
        if giu is None: giu = p[:-4] + '_0.mp3'; os.replace(q, giu)
    os.replace(giu, p); print('  ! CHƯA CHẮC:', h)
    if os.path.exists(q): os.remove(q)
MOI = []
def main():
    W = collections.OrderedDict(); dem = {}
    for k in (1, 2, 3):
        for r in rd(f'{N}/hsk{k}.json'):
            key = (r['h'] + ('.dei' if r['h'] == '得' and r['p'] == 'děi' else ''), r['cd'])     # 得 děi tách khỏi 得 de
            if key not in W:
                dem[key[0]] = dem.get(key[0], 0) + 1
                W[key] = dict(id=key[0] if dem[key[0]] == 1 else r['h'] + '.' + r['cd'], cd=r['cd'], h=r['h'], p=r['p'], tl=re.sub(r'[\u4e00-\u9fff]+ – ', '', r['tl']).replace(';', ','), m=r['m'], v={})
            W[key]['v'][str(k)] = r['bai']
    au = am_sach(); ph = {}; out = []; coi = [c for c, *_ in CD if os.path.exists(f'{N}/vd-{c}.json')]
    ph_ = os.environ.get('YY_AM')
    if ph_:
        k, n = map(int, ph_.split('/')); L = sorted({t for c in coi for h, (e, _) in rd(f'{N}/vd-{c}.json').items() for t in [e]} | {(h if len(h) > 1 else h + '！') for (h_, cd), w in W.items() if cd in coi for h in [w['h']] if not au.get((h, ''.join(tach(w['p'], w['h']) or [])))})
        for t in L[k::n]: may(t)
        print('xong phần', k); return
    for c in coi:
        V = rd(f'{N}/vd-{c}.json')
        for (h, cd), w in W.items():
            if cd != c: continue
            if h not in V: raise SystemExit(f'thiếu câu ví dụ: {h} (chủ đề {c})')
            w['e'], w['ev'] = V[h]
            h = w['h']; assert h.replace('儿', '') in w['e'].replace('儿', ''), (h, w['e'])
            t = tach(w['p'], h); assert t, w['p']
            w['a'] = au.get((h, ''.join(t))) or may(h if len(h) > 1 else h + '！'); w['ea'] = may(w['e'])
            zh = re.findall(r'[\u4e00-\u9fff]', h)
            if len(t) == len(zh): ph[h] = [[z, y if not (y[-1] == '3' and i + 1 < len(t) and t[i+1][-1] == '3') else y + '2'] for i, (z, y) in enumerate(zip(zh, t))]
            elif t[-1] == 'r5' and len(t) == len(zh): pass
            else: print('  không ghép được âm:', h, t)
            out.append(w)
    json.dump(dict(cd=[dict(id=c, vi=v, zh=z, n=sum(1 for k in W.values() if k['cd'] == c), mo=c in coi) for c, v, z in CD], tu=out), open(D + '/tu.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(ph, open(D + '/phat-am.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(out), 'từ ·', len(MOI), 'âm mới'); dung = {x for w in out for x in (w['a'], w['ea'])}
    for f in glob.glob(D + '/a/*'):
        if 'tu-vung/a/' + os.path.basename(f) not in dung: os.remove(f)
    if MOI:
        json.dump([t for t, p in MOI], open('/tmp/am_moi.json', 'w'), ensure_ascii=False)
def nghe(p):
    import subprocess, numpy as np, sherpa_onnx
    global RE
    if 'RE' not in globals():
        d = '/tmp/tts/sherpa-onnx-paraformer-zh-small-2024-03-09/'
        RE = sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=d + 'model.int8.onnx', tokens=d + 'tokens.txt', num_threads=2)
    x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-ar', '16000', '-ac', '1', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype('float32') / 32768
    s = RE.create_stream(); s.accept_waveform(16000, x); RE.decode_stream(s); return s.result.text
if __name__ == '__main__':
    nap(sys.argv[2:]) if sys.argv[1:2] == ['nap'] else main()
