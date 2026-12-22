"""HSK 1 · Bài 9 (我明天上午在学校学习): âm 9-1…9-6 + ảnh PPT NXB. Chạy: python3 tools/chuan_bi_hsk1_bai9.py [--anh]"""
import sys
from chuan_bi_hsk1 import chuan_bi, ghep
I = '/home/claude/b9h1/img/'
T1 = [('前边', 'qianbian'), ('边', 'bian'), ('家', 'jia'), ('那个', 'nage'), ('外边', 'waibian')]
T2 = [('椅子', 'yizi'), ('上', 'shang'), ('本', 'ben'), ('书', 'shu'), ('那', 'na'), ('第', 'di'), ('学习', 'xuexi')]
T3 = [('做', 'zuo'), ('白天', 'baitian'), ('读书', 'dushu'), ('和', 'he'), ('朋友', 'pengyou'), ('唱', 'chang'), ('歌', 'ge'), ('好听', 'haoting'), ('电视', 'dianshi'), ('狗', 'gou'), ('玩', 'wan')]
if __name__ == '__main__':
    chuan_bi('9', [('k1', ['学校前边有一家电影院。', '对。我们晚上去那个电影院看电影吧。', '好！我们七点在电影院外边见，好吗？', '好的，晚上七点见！']),
                   ('k2', ['椅子上有一本中文书，那是谁的书？', '是我的书，谢谢。这是我的第二本中文书。', '不客气。你明天上午在哪儿？', '我明天上午在学校学习。']),
                   ('k3', ['明天星期六，你做什么？', '我白天在家里读书，晚上和朋友们去外边唱歌。', '你唱歌很好听。', '谢谢！您星期六做什么？', '我在家里做饭、看电视，和孩子们、小狗玩。', '我也有一只小狗。'])],
             [T1, T2, T3],
             {'nhom-bia': 's002-3', 'nhom-k1': 's021-6', 'nhom-k2': 's037-6', 'nhom-k3': 's057-6',
              'av-baijiayue': 's021-2', 'av-liwen': 's021-4', 'av-chentianzhong': 's037-3', 'av-wangyixue': 's057-2', 'av-yangtongle': 's057-4',
              'ws-1': 's002-2', 'ws-2': 's002-3', 'ws-3': 's002-4', 'ws-4': 's002-5', 'ws-5': 's002-6', 'ws-6': 's002-7',
              'h-qianbian': 's005-4', 'h-bian': ghep(900, 420, [(I + 's006-4.png', 0, .2, .46), (I + 's006-3.png', .52, .1, .46)]), 'h-jia': 's010-4', 'h-nage': 's008-4', 'h-waibian': 's009-4',
              'h-yizi': 's002-7', 'h-shang': 's010-3', 'h-ben': 's029-4', 'h-shu': 's002-6', 'h-na': 's030-3', 'h-di': 's033-2', 'h-xuexi': 's002-3',
              'h-zuo': 's044-3', 'h-baitian': 's045-4', 'h-dushu': 's046-4', 'h-he': 's047-5', 'h-pengyou': 's048-4', 'h-chang': 's050-3', 'h-ge': 's049-3', 'h-haoting': 's051-4', 'h-dianshi': 's002-5', 'h-gou': 's053-3', 'h-wan': 's002-2',
              'mt-1': 's063-2', 'mt-2': 's064-2', 'mt-3': 's065-2', 'mt-4': 's066-2'},
             ('书山有路勤为径。', 'Núi sách có đường, siêng năng là lối.'), am='--anh' not in sys.argv)
