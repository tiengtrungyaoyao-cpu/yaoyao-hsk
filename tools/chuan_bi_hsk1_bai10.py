"""HSK 1 · Bài 10 (这儿的苹果真便宜！): âm 10-1…10-6 + ảnh PPT NXB. Chạy: python3 tools/chuan_bi_hsk1_bai10.py [--anh]"""
import sys
from chuan_bi_hsk1 import chuan_bi, ghep
I = '/home/claude/b10h1/img/'
T1 = [('杯子', 'beizi'), ('售货员', 'shouhuoyuan'), ('这边', 'zhebian'), ('钱', 'qian'), ('这些', 'zhexie'), ('块', 'kuai'), ('那些', 'naxie')]
T2 = [('这儿', 'zher'), ('水果', 'shuiguo'), ('少', 'shao'), ('斤', 'jin'), ('苹果', 'pingguo'), ('便宜', 'pianyi')]
T3 = [('商店', 'shangdian'), ('衣服', 'yifu'), ('件', 'jian'), ('元', 'yuan'), ('怎么样', 'zenmeyang'), ('贵', 'gui'), ('穿', 'chuan'), ('女', 'nv'), ('男', 'nan'), ('那儿', 'nar')]
if __name__ == '__main__':
    chuan_bi('10', [('k1', ['请问，有杯子吗？', '有，杯子在这边。', '多少钱一个？', '这些五块钱一个，那些十块钱一个。', '我买这个吧。']),
                    ('k2', ['这儿的水果真不少！', '您想买什么？', '我想买两斤苹果。', '苹果三块五一斤。这些七块二，七块钱吧。', '好的，这儿的苹果真便宜！']),
                    ('k3', ['这家商店衣服真多！这件一百元，怎么样？', '好看，也不贵。', '小雪能穿，买一件吧。', '好的。小明能穿吗？', '不能。这些是女孩子穿的衣服，男孩子的衣服在那儿。', '好的。'])],
             [T1, T2, T3],
             {'nhom-bia': 's032-7', 'nhom-k1': 's018-7', 'nhom-k2': 's032-7', 'nhom-k3': 's053-4',
              'av-wangyixue': 's018-3', 'av-shouhuoyuan': 's018-2', 'av-shouhuoyuan2': 's032-2', 'av-liuming': 's053-2',
              'ws-1': 's002-1', 'ws-2': 's002-2', 'ws-3': 's002-3', 'ws-4': 's002-4', 'ws-5': 's002-5', 'ws-6': 's002-6',
              'h-beizi': 's005-2', 'h-shouhuoyuan': 's006-2', 'h-zhebian': 's007-4', 'h-qian': 's008-3', 'h-zhexie': 's060-2', 'h-kuai': 's011-3', 'h-naxie': 's009-7',
              'h-zher': 's023-4', 'h-shuiguo': 's024-4', 'h-shao': 's025-3', 'h-jin': 's026-5', 'h-pingguo': 's026-6', 'h-pianyi': 's002-6',
              'h-shangdian': 's038-4', 'h-yifu': 's039-4', 'h-jian': 's039-6', 'h-yuan': 's012-4', 'h-zenmeyang': 's041-5', 'h-gui': 's042-3', 'h-chuan': 's044-3', 'h-nv': 's045-4', 'h-nan': 's045-5', 'h-nar': 's046-4',
              't-1': 's010-4', 't-5': 's010-2', 't-10': 's010-3', 't-20': 's012-2', 't-50': 's012-3', 't-100': 's012-4',
              'mt-1': 's058-2', 'mt-2': 's059-2', 'mt-3': 's060-2', 'mt-4': 's061-2'},
             ('一分钱，一分货。', 'Tiền nào của nấy.'), am='--anh' not in sys.argv)
