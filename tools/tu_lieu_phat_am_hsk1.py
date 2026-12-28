"""Tư liệu chung cho p1–p4 (nhập môn HSK 1): từ có tranh (cắt từ sách bài tập bản nét, trang in + 2), âm đọc máy cho phần sách không có, tranh chữ tượng hình.
Chạy: python3 tools/am_phat_am_hsk1.py && python3 tools/tu_lieu_phat_am_hsk1.py  → content/hsk-1/media/pa/*"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
PA_ = ROOT + 'content/hsk-1/media/pa/'
WB = '/mnt/user-data/uploads/HSK 3.0/HSK1/FILE SÁCH HSK1/New HSK Course Workbook 1 (HSK3.0).pdf'
# khoá: (chữ, phiên âm, nghĩa) — âm t-<khoá>.mp3, ảnh a-<khoá>.webp
TU = {
 'cha': ('茶', 'chá', 'trà'), 'gou': ('狗', 'gǒu', 'con chó'), 'mao': ('猫', 'māo', 'con mèo'), 'cai': ('菜', 'cài', 'rau, món ăn'), 'beizi': ('杯子', 'bēizi', 'cái cốc'), 'xuesheng': ('学生', 'xuéshēng', 'học sinh'), 'laoshi': ('老师', 'lǎoshī', 'thầy, cô giáo'), 'jidan': ('鸡蛋', 'jīdàn', 'trứng gà'),
 'kou': ('口', 'kǒu', 'miệng'), 'fan': ('饭', 'fàn', 'cơm'), 'he': ('喝', 'hē', 'uống'), 'er': ('二', 'èr', 'số 2'), 'nihao': ('你好', 'nǐ hǎo', 'xin chào'), 'pengyou': ('朋友', 'péngyou', 'bạn bè'), 'mianbao': ('面包', 'miànbāo', 'bánh mì'), 'meimei': ('妹妹', 'mèimei', 'em gái'),
 'fangjian': ('房间', 'fángjiān', 'căn phòng'), 'baitian': ('白天', 'báitiān', 'ban ngày'), 'fandian': ('饭店', 'fàndiàn', 'nhà hàng'), 'diannao': ('电脑', 'diànnǎo', 'máy tính'),
 'ji': ('鸡', 'jī', 'con gà'), 'qi': ('七', 'qī', 'số 7'), 'xie': ('写', 'xiě', 'viết'), 'qing': ('请', 'qǐng', 'mời'), 'zaijian': ('再见', 'zàijiàn', 'tạm biệt'), 'xiexie': ('谢谢', 'xièxie', 'cảm ơn'), 'xingqi': ('星期', 'xīngqī', 'tuần, thứ'), 'gaoxing': ('高兴', 'gāoxìng', 'vui'),
 'yu': ('雨', 'yǔ', 'mưa'), 'wu': ('五', 'wǔ', 'số 5'), 'yi': ('一', 'yī', 'số 1'), 'yizi': ('椅子', 'yǐzi', 'cái ghế'), 'jiu': ('九', 'jiǔ', 'số 9'), 'niunai': ('牛奶', 'niúnǎi', 'sữa bò'), 'xiuxi': ('休息', 'xiūxi', 'nghỉ ngơi'),
 'ren': ('人', 'rén', 'người'), 'zuo': ('坐', 'zuò', 'ngồi'), 'shu': ('书', 'shū', 'sách'), 'shouji': ('手机', 'shǒujī', 'điện thoại di động'), 'yisheng': ('医生', 'yīshēng', 'bác sĩ'), 'zhuozi': ('桌子', 'zhuōzi', 'cái bàn'), 'chuzuche': ('出租车', 'chūzūchē', 'xe taxi'),
 'chun': ('春', 'chūn', 'mùa xuân'), 'cun': ('村', 'cūn', 'làng'), 'shui': ('睡', 'shuì', 'ngủ'), 'zui': ('嘴', 'zuǐ', 'miệng, môi'),
}
X = lambda a, off: [(p[0] - off, p[1] - off) for p in a]
c1, c2, c3 = X([(61, 130), (138, 206), (213, 282), (290, 358)], 0), X([(465, 534), (541, 609), (617, 685), (693, 761)], 399), X([(860, 927), (935, 1003), (1011, 1079), (1087, 1154)], 798)
c6 = X([(474, 543), (549, 617), (625, 693), (700, 768)], 399); c7 = X([(864, 932), (940, 1008), (1015, 1083), (1091, 1159)], 798); c10 = X([(471, 540), (546, 614), (622, 689), (697, 765)], 399); c11 = X([(862, 930), (937, 1005), (1013, 1080), (1088, 1156)], 798)
H_ = 578.5
CAT = [(1, c1, 463, 513, ['cha', 'gou', 'mao', 'cai']), (2, c2, 39, 94, ['beizi', 'xuesheng', 'laoshi', 'jidan']), (3, c3, 279, 333, ['kou', 'fan', 'he', 'er']), (3, c3, 372, 426, ['nihao', 'pengyou', 'mianbao', 'meimei']), (3, c3, 464, 518, ['fangjian', 'baitian', 'fandian', 'diannao']),
       (6, c6, 653 - H_, 705 - H_, ['ji', 'qi', 'xie', 'qing']), (6, c6, 744 - H_, 798 - H_, ['zaijian', 'xiexie', 'xingqi', 'gaoxing']), (6, c6, 1047 - H_, 1101 - H_, ['yu', 'wu', 'yi', 'yizi']), (7, c7, 1063 - H_, 1096 - H_, ['jiu', None, 'niunai', 'xiuxi']),
       (10, c10, 1345 - 2 * H_, 1399 - 2 * H_, ['ren', 'zuo', None, 'shu']), (10, c10, 1437 - 2 * H_, 1491 - 2 * H_, ['shouji', 'yisheng', 'zhuozi', 'chuzuche']), (11, c11, 1384 - 2 * H_, 1438 - 2 * H_, ['chun', 'cun', 'shui', 'zui'])]
# âm đọc máy: khoá tệp → chữ đọc
TTS = {'m-henhao': '很好', 'm-keyi': '可以', 'm-shuiguo': '水果', 'm-shoubiao': '手表', 'm-buchi': '不吃', 'm-bumang': '不忙', 'm-buhao': '不好', 'm-bushi': '不是', 'm-buqu': '不去', 'm-yitian': '一天', 'm-yinian': '一年', 'm-yiben': '一本', 'm-yige': '一个', 'm-yihao': '一号',
       'm-mama': '妈妈', 'm-baba': '爸爸', 'm-jiaozi': '饺子', 'm-piaoliang': '漂亮', 'm-huar': '花儿', 'm-wanr': '玩儿', 'm-nar': '哪儿', 'm-dongxi': '东西', 'm-xingqiyi': '星期一',
       's-0': '零', 's-1': '一', 's-2': '二', 's-3': '三', 's-4': '四', 's-5': '五', 's-6': '六', 's-7': '七', 's-8': '八', 's-9': '九', 's-10': '十', 's-11': '十一', 's-12': '十二', 's-20': '二十', 's-21': '二十一', 's-35': '三十五', 's-48': '四十八', 's-66': '六十六', 's-79': '七十九', 's-99': '九十九', 's-100': '一百',
       'h-ri': '日', 'h-yue': '月', 'h-shan': '山', 'h-shui': '水', 'h-huo': '火', 'h-mu': '木', 'h-ren': '人', 'h-kou': '口',
       'l-1': '现在上课。', 'l-2': '请打开书。', 'l-3': '请跟我读。', 'l-4': '请你，读。', 'l-5': '请再读一遍。', 'l-6': '请坐。', 'l-7': '下课。', 'l-8': '请再说一遍。', 'l-9': '老师，请慢点儿说。', 'l-10': '这个是什么意思？', 'l-11': '你好！', 'l-12': '老师，再见！'}
EMO = {'ri': '☀️', 'yue': '🌙', 'shan': '⛰️', 'shui': '💧', 'huo': '🔥', 'mu': '🌳', 'ren': '🧍', 'kou': '👄'}


if __name__ == '__main__':
    from PIL import Image
    pg = {}
    for trang, cs, y0, y1, ten in CAT:
        if trang not in pg:
            subprocess.run(['pdftoppm', '-r', '210', '-png', '-singlefile', '-f', str(trang + 2), '-l', str(trang + 2), WB, '/tmp/wb'], check=True); pg[trang] = Image.open('/tmp/wb.png').convert('RGB')
        im = pg[trang]; k = im.width / 399; ky = im.height / H_
        for (a, b), t in zip(cs, ten):
            if t: im.crop((int((a + 1.6) * k), int((y0 + 1.6) * ky), int((b - 1.2) * k), int((y1 - .8) * ky))).save(PA_ + f'a-{t}.webp', quality=86)
    import numpy as np, skills_audio as S, kiem_am as A
    for k, t in TTS.items():
        f = PA_ + k + '.mp3'
        if os.path.exists(f): continue
        for lan in range(8):
            z = t if len(t) > 1 else t + ('！' if lan < 4 else '。')
            S.synth(S.doc_so(z) if hasattr(S, 'doc_so') else z, 'F', f); r = A.hear(f)
            from pypinyin import lazy_pinyin
            if lazy_pinyin(A.norm(r).replace('。', '')) == lazy_pinyin(A.norm(t).replace('。', '')): break
        else: print('MÁY NGHE KHÁC', k, t, r)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': 400, 'height': 400})
        for k, e in EMO.items():
            g.set_content(f'<body style="margin:0;background:transparent"><div style="font-size:300px;line-height:400px;text-align:center;font-family:Noto Color Emoji">{e}</div>'); g.screenshot(path='/tmp/e.png', omit_background=True)
            im = Image.open('/tmp/e.png'); im.crop(im.getbbox()).save(PA_ + f'e-{k}.webp')
        b.close()
    print(len(os.listdir(PA_)))
