import sys,subprocess,glob
from PIL import Image
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); D='/home/claude/h3/sach/'
subprocess.run(['pdftoppm','-r','110','-jpeg','-f',str(a+12),'-l',str(b+12),'/home/claude/h3/sach.pdf',D+f'b{n}'],check=True)
fs=sorted(glob.glob(D+f'b{n}-*.jpg'))
for k in range(0,len(fs),3):
    im=[Image.open(f) for f in fs[k:k+3]]; w=660; h=int(im[0].height*w/im[0].width); S=Image.new('RGB',(w*3,h),'white')
    for i,x in enumerate(im): S.paste(x.resize((w,h),Image.LANCZOS),(i*w,0))
    S.save(D+f'B{n}_{k//3}.jpg',quality=88)
print(len(fs))
