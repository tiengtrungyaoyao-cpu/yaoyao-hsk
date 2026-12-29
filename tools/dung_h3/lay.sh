cd /home/claude/h3; python3 tach.py $1; python3 contact.py $1; python3 trang.py $1 $2 $3
python3 - $1 <<'P'
import re,sys
for l in open(f'/home/claude/h3/txt/ppt{sys.argv[1]}.txt'):
    n,t=l.split('] ',1); p=[x.strip() for x in t.split(' ¦ ') if x.strip() not in ('生 词','New Words','新       教程','热 身','Warm-Up')]
    z=[x for x in p if re.search('[一-鿿].*[。？！]',x)]
    if '生 词' in t and z and not re.search('n\.|v\.',''.join(z)): print(n[1:],' '.join(x for x in p if len(x)<14 and x not in z)[:40],'|',' '.join(z)[:120])
    elif '热 身' in t: print(n[1:],re.sub('[A-Za-z ]{14,}','',t.strip())[:500])
P
