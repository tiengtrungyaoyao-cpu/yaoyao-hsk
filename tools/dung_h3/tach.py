import sys,re,os,glob
from pptx import Presentation
from pptx.util import Emu
from PIL import Image
import io
n=sys.argv[1]; f=[x for x in glob.glob('/mnt/user-data/uploads/HSK 3.0/HSK3/PPT*/**/*.pptx',recursive=True) if f'》第{n}课' in x][0]
P=Presentation(f); D=f'/home/claude/h3/img/{n}/'; os.makedirs(D,exist_ok=True); T=open(f'/home/claude/h3/txt/ppt{n}.txt','w'); W=P.slide_width
def walk(sh):
    for s in sh:
        if s.shape_type==6: yield from walk(s.shapes)
        else: yield s
for i,s in enumerate(P.slides,1):
    k=0; tx=[]; seen=set()
    for x in walk(s.shapes):
        if x.has_text_frame and x.text_frame.text.strip(): tx.append(x.text_frame.text.strip().replace('\n',' / ').replace('\x0b',' '))
        if getattr(x,'has_table',False) and x.has_table:
            for r in x.table.rows: tx.append(' | '.join(c.text.replace('\n',' ') for c in r.cells))
        if x.shape_type==13:
            try:
                b=x.image.blob; k+=1
                if hash(b) in seen: continue
                seen.add(hash(b)); im=Image.open(io.BytesIO(b)); 
                if min(im.size)<120: continue
                l,t,r,bb=x.crop_left,x.crop_top,x.crop_right,x.crop_bottom; w,h=im.size
                im.seek(0); im=im.convert('RGBA'); im=im.crop((int(max(l,0)*w),int(max(t,0)*h),int(w-max(r,0)*w),int(h-max(bb,0)*h))); im.thumbnail((1400,1400)); im.save(D+f's{i:03d}-{k}.png')
            except Exception as e: pass
    T.write(f'[{i}] '+' ¦ '.join(tx)+'\n')
