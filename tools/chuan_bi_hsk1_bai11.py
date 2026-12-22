"""HSK 1 · Bài 11 (我读大学呢): âm 11-1…11-6 + ảnh PPT NXB. Chạy: python3 tools/chuan_bi_hsk1_bai11.py [--anh]"""
import sys
from chuan_bi_hsk1 import chuan_bi, Image
def tuyet(out):
    im = Image.open('/home/claude/b11h1/img/s055-3.png').convert('RGBA'); w, h = im.size; im = im.crop((0, 0, w, int(h * .32))); im.crop(im.getbbox()).save(out, quality=90)
T1 = [('时候', 'shihou'), ('饭店', 'fandian'), ('知道', 'zhidao'), ('正在', 'zhengzai'), ('找', 'zhao'), ('开车', 'kaiche'), ('车', 'che')]
T2 = [('在', 'zai'), ('读', 'du'), ('大学', 'daxue'), ('大学生', 'daxuesheng'), ('学', 'xue'), ('医', 'yi')]
T3 = [('弟弟', 'didi'), ('起床', 'qichuang'), ('睡觉', 'shuijiao'), ('睡', 'shui'), ('那里', 'nali'), ('哪里', 'nali3'), ('昨天', 'zuotian'), ('问', 'wen'), ('对', 'dui'), ('说', 'shuo'), ('要', 'yao'), ('小朋友', 'xiaopengyou')]
if __name__ == '__main__':
    chuan_bi('11', [('k1', ['喂，李文，你什么时候能到饭店？', '还不知道，正在找呢。它是不是在超市后边？', '是的。你开车没开车？', '我没开车，坐车呢。']),
                    ('k2', ['你还在读大学吗？', '对，我读大学呢，还是大学生。', '你们学习忙不忙？', '非常忙，我学医，我们的课很多。']),
                    ('k3', ['弟弟起床没起床呢？', '没起床呢，还在睡觉。', '还睡呢？他今天去不去那里？', '去哪里？', '去超市。', '我昨天问他，他对我说，他不去，他今天要和小朋友玩。'])],
             [T1, T2, T3],
             {'nhom-bia': 's033-2', 'nhom-k1': 's016-2', 'nhom-k2': 's033-2', 'nhom-k3': 's055-8',
              'av-wangyifei': 's016-3', 'av-liwen': 's016-5', 'av-liuming': 's055-2', 'av-liuxiaoxue': tuyet,
              'ws-1': 's002-2', 'ws-2': 's002-3', 'ws-3': 's002-4', 'ws-4': 's002-5', 'ws-5': 's002-6', 'ws-6': 's002-7',
              'h-shihou': 's005-4', 'h-fandian': 's002-2', 'h-zhidao': 's007-4', 'h-zhengzai': 's008-4', 'h-zhao': 's002-5', 'h-kaiche': 's010-4', 'h-che': 's011-3',
              'h-zai': 's021-3', 'h-du': 's023-3', 'h-daxue': 's022-4', 'h-daxuesheng': 's024-5', 'h-xue': 's025-3', 'h-yi': 's026-3',
              'h-didi': 's039-4', 'h-qichuang': 's040-4', 'h-shuijiao': 's002-7', 'h-shui': 's042-3', 'h-nali': 's043-4', 'h-nali3': 's044-4', 'h-zuotian': 's045-4', 'h-wen': 's002-6', 'h-dui': 's047-3', 'h-shuo': 's048-3', 'h-yao': 's051-3', 'h-xiaopengyou': 's050-5',
              'mt-1': 's059-2', 'mt-2': 's060-2', 'mt-3': 's061-2', 'mt-4': 's062-2'},
             ('学无止境。', 'Sự học là vô bờ.'), chep=[('8/w-zai.mp3', 'w-zai.mp3')], am='--anh' not in sys.argv)
