"""HSK 1 · Bài 13 (请给我一杯茶): âm 13-1…13-6 + ảnh PPT NXB. Chạy: python3 tools/chuan_bi_hsk1_bai13.py [--anh]"""
import sys
from chuan_bi_hsk1 import chuan_bi
T1 = [('可以', 'keyi'), ('再', 'zai'), ('问题', 'wenti'), ('卖', 'mai'), ('打电话', 'dadianhua'), ('一下', 'yixia')]
T2 = [('服务员', 'fuwuyuan'), ('女士', 'nvshi'), ('请', 'qing'), ('坐', 'zuo'), ('给', 'gei'), ('杯', 'bei'), ('要', 'yao'), ('早饭', 'zaofan'), ('这个', 'zhege'), ('面包', 'mianbao'), ('鸡蛋', 'jidan')]
T3 = [('先生', 'xiansheng'), ('一半', 'yiban'), ('茶', 'cha')]
if __name__ == '__main__':
    chuan_bi('13', [('k1', ['王老师，我可以再问您一个问题吗？', '可以。你有什么问题？', '那个小店卖不卖手机？', '我不知道。你可以打电话问一下。']),
                    ('k2', ['女士，请坐！您喝什么？', '我看一下。请给我一杯牛奶。', '好的。您还要什么？', '我还没吃早饭，再要这个面包和鸡蛋吧。']),
                    ('k3', ['先生，请坐！您要什么？', '我要一斤饺子。', '好的。一斤饺子四十个。', '四十个太多了，我要一半吧。', '半斤二十个。您想喝什么？', '请给我一杯茶吧。'])],
             [T1, T2, T3],
             {'nhom-bia': 's039-6', 'nhom-k1': 's018-6', 'nhom-k2': 's039-6', 'nhom-k3': 's051-8',
              'av-wangyifei': 's018-2', 'av-baijiayue': 's018-3', 'av-wangyixue': 's039-2', 'av-fuwuyuan': 's039-3', 'av-liuming': 's051-2', 'av-fuwuyuan2': 's051-3',
              'ws-1': 's002-1', 'ws-2': 's002-2', 'ws-3': 's002-3', 'ws-4': 's002-4', 'ws-5': 's002-5', 'ws-6': 's002-6',
              'h-keyi': 's005-4', 'h-zai': 's006-4', 'h-wenti': 's007-4', 'h-mai': 's008-4', 'h-dadianhua': 's009-5', 'h-yixia': 's010-4',
              'h-fuwuyuan': 's030-5', 'h-nvshi': 's029-4', 'h-qing': 's002-3', 'h-zuo': 's025-3', 'h-gei': 's002-1', 'h-bei': 's027-3', 'h-yao': 's028-3', 'h-zaofan': 's031-4', 'h-zhege': 's035-3', 'h-mianbao': 's002-2', 'h-jidan': 's034-4',
              'h-xiansheng': 's044-4', 'h-yiban': 's002-6', 'h-cha': 's002-5',
              'mt-1': 's055-2', 'mt-2': 's056-2', 'mt-3': 's057-2', 'mt-4': 's058-2'},
             ('礼多人不怪。', 'Lời chào cao hơn mâm cỗ.'), am='--anh' not in sys.argv)
