"""HSK 1 · Bài 12 (昨天下雪了): âm 12-1…12-6 + ảnh PPT NXB. Chạy: python3 tools/chuan_bi_hsk1_bai12.py [--anh]"""
import sys
from chuan_bi_hsk1 import chuan_bi
T1 = [('天气', 'tianqi'), ('这里', 'zheli'), ('天', 'tian'), ('下雨', 'xiayu'), ('了', 'le'), ('雨', 'yu'), ('有点儿', 'youdianr'), ('觉得', 'juede'), ('冷', 'leng')]
T2 = [('下', 'xia'), ('雪', 'xue'), ('来', 'lai'), ('公司', 'gongsi'), ('生病', 'shengbing'), ('看病', 'kanbing')]
T3 = [('病', 'bing'), ('一点儿', 'yidianr'), ('药', 'yao'), ('天', 'tian2'), ('回', 'hui'), ('再', 'zai'), ('喝', 'he'), ('热', 're'), ('水', 'shui')]
if __name__ == '__main__':
    chuan_bi('12', [('k1', ['今天天气怎么样？', '这里的天不太好，下雨了。', '雨大吗？', '有点儿大，我觉得很冷。']),
                    ('k2', ['昨天下雪了。', '是的，太冷了。', '你昨天没来公司，生病了？', '对，我昨天去医院看病了。']),
                    ('k3', ['医生，我病了。', '我看看。你觉得怎么样？', '我很冷。', '好的，吃一点儿药，今天休息半天吧。', '好的。', '回家后再喝些热水。'])],
             [T1, T2, T3],
             {'nhom-bia': 's034-6', 'nhom-k1': 's021-6', 'nhom-k2': 's034-6', 'nhom-k3': 's051-8',
              'av-wangyixue': 's021-2', 'av-wangyifei': 's021-3', 'av-yangtongle': 's034-3', 'av-huyisheng': 's051-3',
              'ws-1': 's002-1', 'ws-2': 's002-2', 'ws-3': 's002-3', 'ws-4': 's002-4', 'ws-5': 's002-5', 'ws-6': 's002-6',
              'h-tianqi': 's006-4', 'h-zheli': 's007-4', 'h-tian': 's056-2', 'h-xiayu': 's002-6', 'h-le': 's015-3', 'h-yu': 's009-4', 'h-youdianr': 's010-5', 'h-juede': 's011-4', 'h-leng': 's002-3',
              'h-xia': 's026-4', 'h-xue': 's002-4', 'h-lai': 's027-3', 'h-gongsi': 's029-4', 'h-shengbing': 's028-4', 'h-kanbing': 's002-2',
              'h-bing': 's002-5', 'h-yidianr': 's050-3', 'h-yao': 's043-3', 'h-hui': 's045-3', 'h-zai': 's046-3', 'h-he': 's047-3', 'h-re': 's048-3', 'h-shui': 's002-1',
              'mr-chiyao': 's043-4', 'mt-1': 's055-2', 'mt-2': 's056-2', 'mt-3': 's057-2', 'mt-4': 's058-2'},
             ('良药苦口利于病。', 'Thuốc đắng dã tật.'), am='--anh' not in sys.argv)
