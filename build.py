# Đóng gói web 瑶瑶仙门 (HSK) thành thư mục dist/ cho Cloudflare Pages
import shutil, os, re
root=os.path.dirname(os.path.abspath(__file__)); dist=os.path.join(root,'dist')
if os.path.isdir(dist): shutil.rmtree(dist)
os.makedirs(dist)
body=open(os.path.join(root,'page.html'),encoding='utf-8').read()
title=re.search(r'<title>(.*?)</title>',body).group(1)
body=re.sub(r'<title>.*?</title>\n?','',body,count=1)
head=f'''<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="theme-color" content="#b02a22">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="瑶瑶仙门">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<style>html{{-webkit-text-size-adjust:100%}}:root{{padding:env(safe-area-inset-top,0) env(safe-area-inset-right,0) 0 env(safe-area-inset-left,0)}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
</head><body>
<script src="supabase.js"></script>
<script>window.supabase||document.write('<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.119.2/dist/umd/supabase.js"><\\/script>')</script>
'''
open(os.path.join(dist,'index.html'),'w',encoding='utf-8').write(head+body+'\n</body></html>\n')
import datetime, subprocess
ref=(os.environ.get('COMMIT_REF') or os.environ.get('CF_PAGES_COMMIT_SHA') or '')[:7]
if not ref:
    try: ref=subprocess.check_output(['git','-C',root,'rev-parse','--short','HEAD'],text=True).strip()
    except Exception: ref='local'
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))
build=stamp.strftime('%d/%m %H:%M')+' · '+ref
p=os.path.join(dist,'index.html');html=open(p,encoding='utf-8').read().replace('__BUILD__',build)
# chống trình duyệt giữ bản cũ: gắn mã phiên bản vào tệp js/css
for f in ['presenter.js','games.js','phatam.js','skills.js','games.css','skills.css','play.js','play.css','kiemtra.js','kiemtra.css','luyentu.js','luyentu.css']:
    html=html.replace('"'+f+'"','"'+f+'?v='+(ref or 'x')+stamp.strftime('%m%d%H%M')+'"')
open(p,'w',encoding='utf-8').write(html)
for d in ['img','h','m','icons','content','fonts','g','lib']: shutil.copytree(os.path.join(root,d),os.path.join(dist,d))
for f in ['supabase.js','manifest.webmanifest','phatam.js','presenter.js','games.js','games.css','skills.js','skills.css','play.js','play.css','kiemtra.js','kiemtra.css','luyentu.js','luyentu.css']: shutil.copy(os.path.join(root,f),dist)
# gộp ảnh, chữ chạy, âm TRÙNG NHAU trong cùng một cuốn (Cloudflare giới hạn 20.000 tệp): giữ một bản, sửa đường dẫn trong các tệp json
import hashlib, glob
def gop(b):
    co,doi={},{}
    for f in sorted(glob.glob(b+'/media/*/**/*',recursive=True)):
        if not os.path.isfile(f) or f.endswith('.json'): continue
        k=hashlib.md5(open(f,'rb').read()).hexdigest()+f[-5:]; r=os.path.relpath(f,b)
        if k in co: doi[r]=co[k]; os.remove(f)
        else: co[k]=r
    return doi
DOI={b:gop(os.path.join(dist,'content',b)) for b in sorted(os.listdir(os.path.join(dist,'content'))) if b.startswith('hsk-')}
def thay(o,b):
    if isinstance(o,dict): return {k:thay(v,b) for k,v in o.items()}
    if isinstance(o,list): return [thay(v,b) for v in o]
    if isinstance(o,str) and 'media/' in o:
        if o in DOI.get(b,{}): return DOI[b][o]
        m=re.match(r'(?:content/)?(hsk-\d)/(media/.*)$',o)
        if m and m[2] in DOI.get(m[1],{}): return o[:-len(m[2])]+DOI[m[1]][m[2]]
    return o
import json
for f in glob.glob(dist+'/content/*/*.json'):
    b=os.path.basename(os.path.dirname(f)); t=open(f,encoding='utf-8').read()
    if 'media/' in t: open(f,'w',encoding='utf-8').write(json.dumps(thay(json.loads(t),b),ensure_ascii=False,separators=(',',':')))
print('gộp',sum(len(x) for x in DOI.values()),'tệp trùng')
# khu YCT Thiếu nhi (trang riêng yct.html)
for f in ['yct.css','yct.js','yct-game.js','yct-game.css']: shutil.copy(os.path.join(root,f),dist)
y=open(os.path.join(root,'yct.html'),encoding='utf-8').read().replace('__BUILD__',build)
for f in ['yct.css','yct.js','yct-game.js','yct-game.css','phatam.js']: y=y.replace('"'+f+'"','"'+f+'?v='+(ref or 'x')+stamp.strftime('%m%d%H%M')+'"')
open(os.path.join(dist,'yct.html'),'w',encoding='utf-8').write(y)
# tiêu đề cache cho Cloudflare Pages
open(os.path.join(dist,'_headers'),'w').write('''/lib/phatam/*
  Cache-Control: public, max-age=2592000
/index.html
  Cache-Control: no-cache
/yct*
  Cache-Control: no-cache
/
  Cache-Control: no-cache
/content/*
  Cache-Control: no-cache
/*.js
  Cache-Control: no-cache
/*.css
  Cache-Control: no-cache
''')
print('dist ready')
