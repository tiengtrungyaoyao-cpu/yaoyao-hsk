"""HSK 1 · Bài 15 (大兴机场见！): âm 15-1…15-6 + ảnh PPT NXB. Chạy: python3 tools/chuan_bi_hsk1_bai15.py [--anh]"""
import sys
from chuan_bi_hsk1 import chuan_bi, Image
G = '/home/claude/b15h1/img/'
def pho(f):
    """ảnh thành phố: bỏ dòng chú thích dưới ảnh"""
    im = Image.open(G + f).convert('RGBA'); w, h = im.size; im = im.crop((0, 0, w, int(h * .755))); return im.crop(im.getbbox())
def cat(f): return lambda out: pho(f).save(out, quality=90)
def hai(out):
    a, b = pho('s025-6.png'), pho('s025-7.png'); W = 800; a = a.resize((W, int(a.height * W / a.width))); b = b.resize((W, int(b.height * W / b.width)))
    S = Image.new('RGBA', (W, a.height + b.height + 16), (0, 0, 0, 0)); S.paste(a, (0, 0)); S.paste(b, (0, a.height + 16)); S.save(out, quality=88)
T1 = [('爱', 'ai'), ('哪个', 'nage')]
T2 = [('去年', 'qunian'), ('男朋友', 'nanpengyou'), ('几', 'ji'), ('年', 'nian'), ('好玩儿', 'haowanr'), ('西安', 'xian'), ('北京', 'beijing')]
T3 = [('飞机', 'feiji'), ('要', 'yao'), ('小时', 'xiaoshi'), ('家人', 'jiaren'), ('时间', 'shijian'), ('机场', 'jichang'), ('接', 'jie'), ('住', 'zhu'), ('早', 'zao'), ('那', 'na'), ('大兴机场', 'daxing')]
if __name__ == '__main__':
    chuan_bi('15', [('k1', ['你们爱吃哪个菜？', '我喜欢这个，也喜欢那个。', '这些菜都好吃，还很好看。', '我爱吃中国菜，也喜欢做。大家多吃点儿。']),
                    ('k2', ['你们都想去哪儿？', '去年我和男朋友去了西安，今年我想去北京。', '前几年我去了西安，非常好玩儿。今年我也想去北京。', '我和王老师都是北京人，北京非常漂亮。']),
                    ('k3', ['你们的飞机到北京要几个小时？', '九个小时。', '我家人都在北京，星期天我姐姐也有时间，她可以去机场接你们，你们也可以住我家。', '我们星期日早上八点到大兴机场，早不早？', '不早。', '谢谢老师！那我们和您姐姐在大兴机场见！'])],
             [T1, T2, T3],
             {'nhom-bia': 's042-2', 'nhom-k1': 's014-6', 'nhom-k2': hai, 'nhom-k3': 's042-2',
              'av-baijiayue': 's014-2', 'av-liwen': 's014-3', 'av-chentianzhong': 's014-5', 'av-anni': 's025-4', 'av-wangyifei': 's042-4',
              'ws-1': 's002-1', 'ws-2': 's002-2', 'ws-3': 's002-3', 'ws-4': 's002-4', 'ws-5': 's002-5', 'ws-6': 's002-6',
              'h-ai': 's005-3', 'h-nage': 's006-5', 'h-qunian': 's019-4', 'h-nanpengyou': 's002-6', 'h-ji': 's021-4', 'h-nian': 's022-4', 'h-haowanr': 's002-1', 'h-xian': cat('s025-6.png'), 'h-beijing': cat('s025-7.png'),
              'h-feiji': 's002-5', 'h-yao': 's033-3', 'h-xiaoshi': 's032-4', 'h-jiaren': 's034-4', 'h-shijian': 's035-4', 'h-jichang': 's036-4', 'h-jie': 's037-3', 'h-zhu': 's038-3', 'h-zao': 's002-4', 'h-na': 's040-3', 'h-daxing': 's042-2',
              'mt-1': 's048-2', 'mt-2': 's049-2', 'mt-3': 's050-2', 'mt-4': 's051-2'},
             ('千里之行，始于足下。', 'Hành trình vạn dặm bắt đầu từ một bước chân.'), am='--anh' not in sys.argv)
