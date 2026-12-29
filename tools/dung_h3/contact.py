import sys,glob,os
from PIL import Image,ImageDraw
n=sys.argv[1]; fs=sorted(glob.glob(f'/home/claude/h3/img/{n}/*.png')); fs=[f for f in fs if Image.open(f).size not in ((357,357),(256,256),(1024,1024),(1320,1365),(153,121),(567,592)) and 's074' not in f]; w,h=190,140; c=9
S=Image.new('RGB',(w*c,h*((len(fs)+c-1)//c)),'white'); d=ImageDraw.Draw(S)
for i,f in enumerate(fs):
    im=Image.open(f); im.load(); bg=Image.new('RGB',im.size,'#ddd'); bg.paste(im,mask=im.split()[3]); bg.thumbnail((w-6,h-22)); x,y=(i%c)*w,(i//c)*h; S.paste(bg,(x,y+16)); d.text((x+2,y+2),os.path.basename(f)[:-4]+f' {im.width}x{im.height}',fill='red')
S.save(f'/home/claude/h3/img/c{n}.jpg',quality=85); print(n,len(fs),S.size)
