import asyncio,sys,glob,os
from playwright.async_api import async_playwright
from PIL import Image
K,O=sys.argv[1],sys.argv[2]; only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1000,'height':900})
        await pg.add_init_script("localStorage.setItem('yy-hsk-book','hsk-3')"); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('response',lambda r: r.status>=400 and errs.append(r.url))
        await pg.route('**/*supabase*', lambda r: r.abort()); await pg.route('**/fonts.g*/**', lambda r: r.abort())
        await pg.goto(f'http://localhost:8123/index.html#bai-{K}-giang-duong'); await pg.wait_for_function("()=>!!window.__pz",timeout=20000)
        n=await pg.evaluate("__pz.data.slides.length"); fr=await pg.query_selector('#pz')
        ti=await pg.evaluate("__pz.data.slides.map(s=>s.title||s.t||(s.els||[]).filter(e=>e.tx).map(e=>e.tx.p.map(p=>p.runs.map(r=>r.t).join('')).join('')).slice(0,3).join('¦'))"); import re as _r
        bo=[i+1 for i,t in enumerate(ti) if _r.search(r'Đọc phân vai|Đọc to|Bài khóa \d( · Đoạn văn| \(\d/\d\))|Nối từ|Nghĩa tiếng Việt|^Bài khóa \d(¦|$)|Từ mới \(|生词表|Bài nói mẫu · Phần',t or '') and not _r.search('听后|读后',t or '')] if not only else []
        for i in (only or [k for k in range(1,n+1) if k not in bo]):
            await pg.evaluate(f"__pz.go({i-1},0,true)"); await pg.wait_for_timeout(350)
            await fr.screenshot(path=f'{O}/{i:03d}.png')
        print(n,errs[:8]); await b.close()
for f in glob.glob(O+'/*'): os.remove(f)
asyncio.run(main())
fs=sorted(glob.glob(O+'/*.png'))
for k in range(0,len(fs),30):
    im=[(lambda z: z.crop((0,0,z.width,int(z.height*.90))))(Image.open(f).convert('RGB')) for f in fs[k:k+30]]; w=400; h=int(im[0].height*w/im[0].width)
    S=Image.new('RGB',(w*5,h*6),'white')
    for j,x in enumerate(im): S.paste(x.resize((w,h)),((j%5)*w,(j//5)*h))
    S.save(f'{O}/sheet{k//30:02d}.jpg',quality=85)
