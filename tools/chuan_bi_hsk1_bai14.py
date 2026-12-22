"""HSK 1 · Bài 14 (我看了一个电影): âm 14-1…14-6 + ảnh PPT NXB. Chạy: python3 tools/chuan_bi_hsk1_bai14.py [--anh]"""
import sys
from chuan_bi_hsk1 import chuan_bi
T1 = [('上', 'shang'), ('火车', 'huoche'), ('中午', 'zhongwu'), ('开', 'kai'), ('有些', 'youxie'), ('有的', 'youde'), ('了', 'le')]
T2 = [('写', 'xie'), ('都', 'dou'), ('听见', 'tingjian'), ('不要', 'buyao'), ('说话', 'shuohua'), ('听', 'ting'), ('哪些', 'naxie'), ('字', 'zi'), ('汉语', 'hanyu'), ('汉字', 'hanzi')]
T3 = [('明年', 'mingnian'), ('上', 'shang2'), ('中学', 'zhongxue'), ('小学', 'xiaoxue'), ('中学生', 'zhongxuesheng'), ('小学生', 'xiaoxuesheng'), ('上学', 'shangxue'), ('他们', 'tamen'), ('她们', 'tamen2'), ('它们', 'tamen3'), ('晚', 'wan')]
if __name__ == '__main__':
    chuan_bi('14', [('k1', ['你们上火车后看见王老师了吗？', '没看见。中午车开后，有些人在看书，有些人睡觉了。', '你呢？', '我看了一个电影。']),
                    ('k2', ['你们会说汉语了，也会写汉字了吗？', '我们都会写了。', '老师，我听不见。', '请大家不要说话！请听老师的问题：你们都会写哪些汉字了？', '我会写这些字了，您看！']),
                    ('k3', ['明年女儿上中学。', '对。儿子也上小学了。', '我们家有了一个中学生。', '还有了一个小学生。', '上学后，他们都忙了。', '是的。太晚了，睡觉吧。'])],
             [T1, T2, T3],
             {'nhom-bia': 's019-6', 'nhom-k1': 's019-6', 'nhom-k2': 's039-5', 'nhom-k3': 's052-8',
              'av-baijiayue': 's019-2', 'av-chentianzhong': 's019-3', 'av-wangyifei': 's039-2', 'av-wangyixue': 's052-2', 'av-liuming': 's052-3',
              'ws-1': 's002-1', 'ws-2': 's002-2', 'ws-3': 's002-3', 'ws-4': 's002-4', 'ws-5': 's002-5', 'ws-6': 's002-6',
              'h-shang': 's005-3', 'h-huoche': 's002-6', 'h-zhongwu': 's007-4', 'h-kai': 's006-4', 'h-youxie': 's035-2', 'h-youde': 's034-2', 'h-le': 's010-3',
              'h-xie': 's025-3', 'h-dou': 's026-3', 'h-tingjian': 's027-4', 'h-buyao': 's028-4', 'h-shuohua': 's002-4', 'h-ting': 's002-3', 'h-naxie': 's031-4', 'h-zi': 's033-4', 'h-hanyu': 's029-4', 'h-hanzi': 's002-2',
              'h-mingnian': 's045-4', 'h-zhongxue': 's047-4', 'h-xiaoxue': 's047-5', 'h-zhongxuesheng': 's048-3', 'h-xiaoxuesheng': 's002-5', 'h-shangxue': 's046-4', 'h-tamen': 's049-6', 'h-tamen2': 's049-7', 'h-tamen3': 's049-8', 'h-wan': 's050-3',
              'mt-1': 's056-2', 'mt-2': 's057-2', 'mt-3': 's058-2', 'mt-4': 's059-2'},
             ('温故而知新。', 'Ôn cũ biết mới.'), am='--anh' not in sys.argv)
