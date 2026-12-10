#!/usr/bin/env python3
"""Chép dữ liệu nét chữ (hanzi-writer-data) cho mọi chữ Hán xuất hiện trong content/ vào lib/hz/.
Cách dùng: npm pack hanzi-writer-data@2.0.1 && tar xzf hanzi-writer-data-2.0.1.tgz
           python3 tools/hz_data.py package"""
import glob, json, os, re, shutil, sys
src = sys.argv[1] if len(sys.argv) > 1 else '/tmp/hw/hanzi-writer-data-2.0.1'
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
chars = set()
for f in glob.glob(os.path.join(root, 'content', '**', '*.json'), recursive=True):
    chars |= set(re.findall(r'[一-鿿]', open(f, encoding='utf-8').read()))
os.makedirs(os.path.join(root, 'lib', 'hz'), exist_ok=True)
n = 0
for c in sorted(chars):
    s = os.path.join(src, c + '.json')
    d = os.path.join(root, 'lib', 'hz', c + '.json')
    if os.path.exists(s) and not os.path.exists(d):
        shutil.copy(s, d); n += 1
print('Đã chép', n, 'chữ mới; tổng', len(chars), 'chữ trong nội dung.')
