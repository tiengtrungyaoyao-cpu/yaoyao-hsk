"""Đảo bí mật khu YCT: từ mở rộng theo chủ đề → content/yct-N/mo-rong.json, âm media/mr/*.mp3, ảnh media/img/mr-*.webp, lời hướng dẫn tiếng Việt của game.
  python3 tools/yct_mo_rong.py <thư mục có fe/package/icons.json>
Mỗi dòng: chữ | phiên âm | nghĩa | khoá ảnh=biểu tượng | câu | phiên âm câu | nghĩa câu (câu chỉ dùng từ đã học tới bài đó)."""
import hashlib, json, os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [R + '/tools', R + '/tools/yct2']
import skills_audio as S, hinh, yct_game_anh as G
from PIL import Image
TL = sys.argv[1]
MR = {1: {4: ('家人', 'Gia đình', '''外公|wàigōng|ông ngoại|waigong=old-man|我有外公。|Wǒ yǒu wàigōng.|Mình có ông ngoại.
外婆|wàipó|bà ngoại|waipo=old-woman|她是我外婆。|Tā shì wǒ wàipó.|Bà ấy là bà ngoại mình.
叔叔|shūshu|chú|shushu=man|我有两个叔叔。|Wǒ yǒu liǎng ge shūshu.|Mình có hai chú.
阿姨|āyí|cô, dì|ayi=woman|阿姨，你好！|Āyí, nǐ hǎo!|Cháu chào cô ạ!'''),
 7: ('动物', 'Con vật quen thuộc', '''鸭子|yāzi|con vịt|yazi=duck|这是鸭子。|Zhè shì yāzi.|Đây là con vịt.
青蛙|qīngwā|con ếch|qingwa=frog|那是青蛙。|Nà shì qīngwā.|Kia là con ếch.
蝴蝶|húdié|con bướm|hudie=butterfly|你看，蝴蝶！|Nǐ kàn, húdié!|Bạn nhìn kìa, con bướm!
蜜蜂|mìfēng|con ong|mifeng=honeybee|蜜蜂很小。|Mìfēng hěn xiǎo.|Con ong rất nhỏ.'''),
 8: ('地方', 'Nơi chốn', '''超市|chāoshì|siêu thị|chaoshi=shopping-cart|妈妈去超市。|Māma qù chāoshì.|Mẹ đi siêu thị.
动物园|dòngwùyuán|vườn thú|dongwuyuan=elephant@30,62,52 ; giraffe@70,46,66|我们去动物园。|Wǒmen qù dòngwùyuán.|Chúng mình đi vườn thú.
图书馆|túshūguǎn|thư viện|tushuguan=books|哥哥在图书馆。|Gēge zài túshūguǎn.|Anh ở thư viện.
电影院|diànyǐngyuàn|rạp chiếu phim|dianyingyuan=clapper-board@36,56,60 ; popcorn@74,52,52|你去电影院吗？|Nǐ qù diànyǐngyuàn ma?|Bạn đi rạp chiếu phim không?'''),
 11: ('好吃的', 'Món ăn', '''面包|miànbāo|bánh mì|mianbao=bread|我吃面包。|Wǒ chī miànbāo.|Mình ăn bánh mì.
鸡蛋|jīdàn|trứng gà|jidan=egg|你吃鸡蛋吗？|Nǐ chī jīdàn ma?|Bạn ăn trứng gà không?
饼干|bǐnggān|bánh quy|binggan=cookie|我爱吃饼干。|Wǒ ài chī bǐnggān.|Mình thích ăn bánh quy.
糖|táng|kẹo|tang=candy|我喜欢吃糖。|Wǒ xǐhuan chī táng.|Mình thích ăn kẹo.''')},
 2: {3: ('学习用品', 'Đồ dùng học tập', '''橡皮|xiàngpí|cục tẩy|xiangpi=x-tay|我的橡皮呢？|Wǒ de xiàngpí ne?|Cục tẩy của mình đâu?
尺子|chǐzi|cái thước|chizi=straight-ruler|尺子在书包里面。|Chǐzi zài shūbāo lǐmiàn.|Cái thước ở trong cặp sách.
本子|běnzi|quyển vở|benzi=notebook|本子在桌子上边。|Běnzi zài zhuōzi shàngbian.|Quyển vở ở trên bàn.
彩笔|cǎibǐ|bút màu|caibi=crayon|彩笔在哪儿？|Cǎibǐ zài nǎr?|Bút màu ở đâu?'''),
 4: ('颜色', 'Màu sắc', '''粉色|fěnsè|màu hồng|fense=mau:#f58ab4|我喜欢粉色。|Wǒ xǐhuan fěnsè.|Mình thích màu hồng.
紫色|zǐsè|màu tím|zise=mau:#8d55c9|紫色很漂亮。|Zǐsè hěn piàoliang.|Màu tím rất đẹp.
橙色|chéngsè|màu cam|chengse=mau:#f58b1f|这个书包是橙色的。|Zhège shūbāo shì chéngsè de.|Cái cặp sách này màu cam.
灰色|huīsè|màu xám|huise=mau:#8f959e|小猫是灰色的。|Xiǎo māo shì huīsè de.|Mèo con màu xám.'''),
 5: ('工作', 'Nghề nghiệp', '''警察|jǐngchá|cảnh sát|jingcha=police-officer|我爸爸是警察。|Wǒ bàba shì jǐngchá.|Bố mình là cảnh sát.
护士|hùshi|y tá|hushi=woman-health-worker|我妈妈是护士。|Wǒ māma shì hùshi.|Mẹ mình là y tá.
司机|sījī|tài xế|siji=man@34,46,62 ; taxi@66,68,60|他是司机。|Tā shì sījī.|Chú ấy là tài xế.
消防员|xiāofángyuán|lính cứu hỏa|xiaofangyuan=firefighter|哥哥是消防员。|Gēge shì xiāofángyuán.|Anh là lính cứu hỏa.''')}}
VI = {'g-c1': 'Con xem thẻ, rồi bấm đúng để nhặt thẻ nhé!', 'g-c4': 'Con đọc thật to để gọi linh thú nhé!', 'g-ngu': 'Linh thú buồn ngủ rồi. Con đứng dậy, nhìn ra xa và nghỉ một chút nhé!', 'g-no': 'Trứng nở rồi! Chúc mừng con!',
      'g-cuu': 'Con đã cứu được bạn rồi! Con giỏi quá!', 'g-mat': 'Chào mừng con đến đảo bí mật!', 'g-lon': 'Linh thú của con lớn rồi này!'}
def au(b, z, v):
    k = 'mr/' + hashlib.md5((v + z).encode()).hexdigest()[:10] + '.mp3'; o = f'{R}/content/yct-{b}/media/{k}'
    if not os.path.exists(o): os.makedirs(os.path.dirname(o), exist_ok=True); S.synth(z, v, o)
    DOC.append((o, z)); return k
DOC = []; I = hinh.tam(TL)
I['icons']['x-tay'] = {'body': '<g transform="rotate(-28 16 16)"><rect x="4" y="10" width="24" height="12" rx="2.6" fill="#f6a3b8"/><rect x="15" y="10" width="13" height="12" rx="2.6" fill="#4f8fd6"/><rect x="13.5" y="10" width="3.4" height="12" fill="#fff"/></g>'}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 480, 'height': 480})
    for c, B in MR.items():
        out = {}
        for n, (zh, vi, L) in B.items():
            W = []
            for d in L.split('\n'):
                h, py, m, im, z, zp, zv = d.split('|'); k, e = im.split('=', 1); f = f'@{c}:mr-{k}'
                if f not in G.THAT:
                    if e.startswith('mau:'): x = f'<div style="position:absolute;inset:12%;border-radius:46% 54% 52% 48%/54% 46% 56% 44%;background:{e[4:]}"></div>'
                    else: x = hinh.html(e, TL)
                    pg.set_content(f'<body style="margin:0;background:transparent"><div style="position:relative;width:480px;height:480px">{x}</div>'); pg.screenshot(path='/tmp/_g.png', omit_background=True); Image.open('/tmp/_g.png').save(G.noi(f), quality=86)
                W.append({'zh': h, 'py': py, 'vi': m, 'img': 'mr-' + k, 'au': au(c, h + '。', 'F'), 'cau': {'zh': z, 'py': zp, 'vi': zv, 'au': au(c, z, 'F')}})
            out[n] = {'zh': zh, 'vi': vi, 'w': W}
        json.dump(out, open(f'{R}/content/yct-{c}/mo-rong.json', 'w'), ensure_ascii=False, indent=1)
    b.close()
for k, s in VI.items():
    o = f'{R}/content/yct-1/media/vi/{k}.mp3'
    if os.path.exists(o): continue
    subprocess.run([sys.executable, '-m', 'piper', '-m', '/tmp/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx', '-f', '/tmp/_v.wav', '--length-scale', '1.1'], input=s, text=True, check=True, env={**os.environ, 'PYTHONPATH': '/tmp/piper'})
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', '/tmp/_v.wav', '-af', 'loudnorm=I=-17:TP=-2', '-ac', '1', '-ar', '44100', '-b:a', '64k', o], check=True)
# kiểm bằng nhận dạng giọng nói (so theo phiên âm); sai thì đọc lại bằng cách viết khác
import sherpa_onnx, soundfile as sf, re; from pypinyin import lazy_pinyin
a = '/tmp/tts/sherpa-onnx-paraformer-zh-small-2024-03-09/'; r = sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=a + 'model.int8.onnx', tokens=a + 'tokens.txt', num_threads=2)
def nghe(o):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', o, '-ar', '16000', '-ac', '1', '/tmp/_a.wav'], check=True); x, sr = sf.read('/tmp/_a.wav', dtype='float32'); s = r.create_stream(); s.accept_waveform(sr, x); r.decode_stream(s)
    return re.sub('[^一-鿿]', '', s.result.text)
for o, z in DOC:
    t = re.sub('[^一-鿿]', '', z); g = nghe(o); w = z.rstrip('。')
    for v in [w, w + '！', w + '，', '，' + w + '。', w + '？', '、'.join(w) + '。', ' ' + w]:
        if lazy_pinyin(g) == lazy_pinyin(t): break
        S.synth(v, 'F', o); g = nghe(o)
    if lazy_pinyin(g) != lazy_pinyin(t): print('VẪN KHÁC', o[-20:], t, '→', g)
for c in MR:
    J = open(f'{R}/content/yct-{c}/mo-rong.json').read(); d = f'{R}/content/yct-{c}/media/mr/'
    for f in os.listdir(d):
        if f not in J: os.remove(d + f)
print(len(DOC), 'âm')
