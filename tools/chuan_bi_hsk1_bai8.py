"""HSK 1 · Bài 8 (我爸爸也在医院工作): âm sách 8-1…8-6 + ảnh PPT 8.我爸爸也在医院工作.pptx (NXB; chưa có PPT vàng). Chạy: python3 tools/chuan_bi_hsk1_bai8.py"""
import sys
from chuan_bi_hsk1 import chuan_bi, ghep
I = '/home/claude/b8h1/img/'
T1 = [('房间', 'fangjian'), ('外', 'wai'), ('只', 'zhi'), ('小', 'xiao'), ('猫', 'mao'), ('没', 'mei'), ('看见', 'kanjian'), ('桌子', 'zhuozi'), ('下', 'xia'), ('漂亮', 'piaoliang')]
T2 = [('在', 'zai'), ('学校', 'xuexiao'), ('书店', 'shudian'), ('前', 'qian'), ('能', 'neng'), ('到', 'dao'), ('午饭', 'wufan')]
T3 = [('饭', 'fan'), ('大', 'da'), ('病人', 'bingren'), ('多', 'duo'), ('医生', 'yisheng'), ('工作', 'gongzuo'), ('胡医生', 'huyisheng')]
if __name__ == '__main__':
    chuan_bi('8', [('k1', ['房间外有一只小猫。', '我没看见，它在哪儿呢？', '它在桌子下呢。', '这只小猫真漂亮！']),
                   ('k2', ['我们在哪儿见呢？', '在学校书店前见吧。', '好的。下午两点你能到吗？', '我能到。我在学校吃午饭。']),
                   ('k3', ['小胡，还没吃饭呢？', '没吃呢。', '大医院病人多，医生非常忙。', '是的。我爸爸也在医院工作，他也非常忙。', '你家有两个医生？', '对。'])],
             [T1, T2, T3],
             {'nhom-bia': 's053-8', 'nhom-k1': 's022-6', 'nhom-k2': 's042-6', 'nhom-k3': 's053-8',
              'av-baijiayue': 's022-2', 'av-chentianzhong': 's022-3', 'av-liwen': 's042-3', 'av-liuming': 's053-2', 'av-huyisheng': 's053-3',
              'ws-1': 's002-2', 'ws-2': 's002-3', 'ws-3': 's002-4', 'ws-4': 's002-5', 'ws-5': 's002-6', 'ws-6': 's002-7',
              'h-fangjian': 's006-4', 'h-wai': 's007-3', 'h-zhi': 's008-3', 'h-mao': 's009-3', 'h-mei': 's010-3', 'h-kanjian': 's011-4', 'h-zhuozi': 's012-4', 'h-piaoliang': 's002-5',
              'h-xiao': ghep(900, 700, [(I + 's009-4.png', 0, 0, .55), (I + 's009-3.png', .62, .62, .26)]),
              'h-xia': ghep(900, 760, [(I + 's013-3.png', 0, .22, 1), (I + 's013-5.png', .4, 0, .2), (I + 's009-3.png', .36, .52, .32)]),
              'h-zai': 's027-3', 'h-xuexiao': 's028-4', 'h-shudian': 's028-5', 'h-qian': 's015-6', 'h-neng': 's030-3', 'h-dao': 's031-3', 'h-wufan': 's032-4',
              'h-fan': 's047-3', 'h-da': 's009-4', 'h-bingren': 's049-6', 'h-duo': 's050-3', 'h-yisheng': 's002-6', 'h-gongzuo': 's051-4',
              'mt-1': 's057-2', 'mt-2': 's058-2', 'mt-3': 's059-2', 'mt-4': 's060-2'},
             ('一分耕耘，一分收获。', 'Gieo bao nhiêu, gặt bấy nhiêu.'), them_chu='上后里胡', am='--anh' not in sys.argv)
