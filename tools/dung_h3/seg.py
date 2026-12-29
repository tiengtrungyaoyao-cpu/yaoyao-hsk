import sys,os
sys.path.insert(0,'/home/claude/yaoyao-hsk/tools'); os.environ['YY_BOOK_DIR']='content/hsk-3'
import chuan_bi_hsk2 as cb; cb.C='/home/claude/yaoyao-hsk/content/hsk-3/'
from cat_am_hsk1 import CatAm
f=sys.argv[1]; gap=float(sys.argv[2]) if len(sys.argv)>2 else .22
c=CatAm(f.split('-')[0],'/home/claude/h3/mp/MP3 GIÁO TRÌNH NEW HSK3 3.0'); x=c.load(f); print(len(x)/16000)
for a,b in c.doan(x,float(sys.argv[3]) if len(sys.argv)>3 else .012,gap): print(f'{a:.2f}-{b:.2f}',c.nghe(x[int(a*16000):int(b*16000)]))
