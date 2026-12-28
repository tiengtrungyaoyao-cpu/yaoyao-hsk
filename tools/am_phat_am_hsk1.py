"""Âm phát âm chuẩn cho 4 buổi nhập môn HSK 1 (p1–p4): cắt từ AUDIO BÀI 1–3 của sách bài tập (giọng người đọc), theo đúng thứ tự trang ngữ âm SBT tr.001–012.
Nguồn chép ở /home/claude/h1/au/{1,2,3}.mp3. Kết quả: content/hsk-1/media/pa/<tên>.mp3 (một kho dùng chung cho p1–p4).
Tên: c-<thanh mẫu>, v-<vận mẫu>, <âm tiết + số thanh> (ma1, zhuang4), t-<từ>. Đáp án phần nghe (NGHE) suy từ âm bằng mô hình phát âm của web + cao độ (28/12/2026)."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
OUT = ROOT + 'content/hsk-1/media/pa/'
AU = '/home/claude/h1/au/'
def bon(*ss): return [s + str(t) for s in ss for t in (1, 2, 3, 4)]
# (bài, giây bắt đầu, số lần đọc mỗi mục, [tên])
CAT = [
 (1, 10.7, 2, ['t-cha', 't-gou', 't-mao', 't-cai', 't-beizi', 't-xuesheng', 't-laoshi', 't-jidan']),
 (1, 67.2, 2, ['c-' + x for x in 'b p m f d t n l g k h'.split()]),
 (1, 158.4, 2, ['v-' + x for x in 'a o e i u er ai ei ao ou an en ang eng ong'.split()]),
 (1, 323.7, 1, bon('a', 'e') + ['er2', 'er3', 'er4'] + bon('da', 'ke')),
 (1, 378.8, 1, ['t-kou', 't-fan', 't-he', 't-er', 't-nihao', 't-pengyou', 't-mianbao', 't-meimei', 't-fangjian', 't-baitian', 't-fandian', 't-diannao']),
 (1, 423.8, 1, bon('mo', 'fu', 'di', 'tao', 'lou', 'han', 'pang', 'gen')),
 (2, 4.1, 1, ['c-j', 'c-q', 'c-x'] + ['v-' + x for x in 'i2 ü ia ie iao iou ian in iang ing iong üe üan ün'.split()]),
 (2, 55.9, 1, bon('ji', 'qu', 'xu') + ['jia1', 'jian4', 'quan2', 'qing3', 'xiang3', 'xin1']),
 (2, 109.1, 1, ['t-ji', 't-qi', 't-xie', 't-qing', 't-zaijian', 't-xiexie', 't-xingqi', 't-gaoxing']),
 (2, 134.4, 1, bon('yi', 'wu', 'yu') + ['t-yu', 't-wu', 't-yi', 't-yizi'] + bon('ju', 'qu', 'xu', 'you') + ['t-youyong', 't-lvyou', None, 'miu4', 'diu1', 'niu2', 'liu3', 'jiu4', 'qiu1', 'qiu2', 'xiu3', 't-jiu', None, 't-niunai', 't-xiuxi']),
 (3, 6.1, 1, ['c-' + x for x in 'zh ch sh r z c s'.split()] + ['v-ii', 'v-ua', 'v-uo', 'v-uai', 'v-uei', 'v-uan', 'v-uen', 'v-uang', 'v-ueng']),
 (3, 46.0, 1, bon('zha', 'she', 'chuang', 'zuo') + ['t-ren', 't-zuo', None, 't-shu', 't-shouji', 't-yisheng', 't-zhuozi', 't-chuzuche'] + bon('wa', 'wei') + ['t-chun', 't-cun', 't-shui', 't-zui']),
]
# 听读练 của SBT: (phần, [(đề hiện, đáp án)]) — ＿ là chỗ học viên điền
NGHE = {
 1: [('i', 507.3, 'dà gěi pán bù mǎi lěng fó hǎo tóng hěn bān dōu kè nǐ máng'), ('f', 550.4, 'tā hěn māo dì fáng dōng hàn gǒu páng gē kāi fēi nǚ láng bù'), ('t', 591.7, 'lǎo néng gè bā fēn kàn bái lǐ gōng máng gǒu hòu')],
 2: [('i', 261.5, 'qián jīn xiǎng jiào xiè qǐng jǐ qù xià'), ('f', 284.9, 'jiàn xiě qù jiào qǐng xuě jiǎo xīng jiě qián xiàn qǐ jiā xiōng quǎn'), ('t', 328.7, 'xué jiào qún jiǔ xīn qǐng xià jiā qù jī xiǎo jiě')],
 3: [('i', 155.1, 'sān chī zǒu zhèng zì chàng rén suì cài shuǐ rì zhōng'), ('f', 197.0, 'zū zhī cài zì chāo rèn shàng zěn rì sān chuān rè zhū cóng shuí'), ('t', 251.2, 'chē rén chàng zǎo shǒu zhēn suì shēng rì zhōng shuǐ zuò chuáng shū sì')],
}


def doan_():
    f = AU + 'seg.json'
    if os.path.exists(f): return {int(k): v for k, v in json.load(open(f)).items()}
    from cat_am_hsk1 import CatAm
    c = CatAm('pa', AU); S = {n: c.doan(c.load(str(n)), .012, .45) for n in (1, 2, 3)}; json.dump(S, open(f, 'w')); return S


def cat(n, a, b, ten):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{max(0, a - .1):.2f}', '-to', f'{b + .16:.2f}', '-i', f'{AU}{n}.mp3', '-ac', '1', '-ar', '44100', '-b:a', '80k', OUT + ten + '.mp3'], check=True)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); S = doan_(); dem = 0
    for n, st, lan, ten in CAT:
        L = [s for s in S[n] if s[0] >= st - .06]
        assert abs(L[0][0] - st) < .08, (n, st, L[0])
        for k, t in enumerate(ten):
            if t: cat(n, L[k * lan][0], L[k * lan + lan - 1][1], t); dem += 1
    for n, phs in NGHE.items():
        for loai, st, da in phs:
            L = [s for s in S[n] if s[0] >= st - .06]
            for k, _ in enumerate(da.split()): cat(n, *L[k], f'n{n}{loai}{k + 1}'); dem += 1
    print('đã cắt', dem, 'tệp')
