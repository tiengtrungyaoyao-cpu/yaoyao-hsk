"""Vẽ lại các ảnh ghi trong chibi_anh.json (không dựng lại bài): python3 tools/yct2/ve_chibi.py"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import hinh
D = json.load(open(H + '/chibi_anh.json'))
for b, d in D.items(): print('YCT', b, hinh.ve(d, '/tmp', H + f'/../../content/yct-{b}/media/img/'), 'ảnh')
