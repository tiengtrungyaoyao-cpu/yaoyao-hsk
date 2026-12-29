# gộp các .replace() trong tệp dữ liệu thành chữ đã sửa
import sys,re
for f in sys.argv[1:]:
    s=open(f).read(); pat=re.compile(r"'((?:[^'\\\n])*)'((?:\.replace\('[^'\n]*', '[^'\n]*'\))+)")
    # replace lồng nhau: lặp từ trong ra
    for _ in range(4):
        s=pat.sub(lambda m: repr(eval(m.group(0))), s)
    open(f,'w').write(s); print(f, s.count('.replace('))
