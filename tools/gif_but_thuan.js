/* GIF bút thuận kiểu GIF của cô: ô gạo viền vàng, chữ vàng hiện 0,9 giây, rồi tô đen từng nét (80 ms/khung), giữ 2 giây.
   Dữ liệu nét: lib/hz/<chữ>.json (hanzi-writer-data, phông Kai).  Chạy:  node tools/gif_but_thuan.js 越 content/boya-1/media/2/bt-8d8a.gif
   (tên tệp: bt-<mã unicode thường>.gif; cần Playwright + Pillow) */
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
 const ch=process.argv[2], out=process.argv[3], TMP=require('os').tmpdir()+'/btgif';fs.mkdirSync(TMP,{recursive:true});
 const d=JSON.parse(fs.readFileSync(__dirname+'/../lib/hz/'+ch+'.json'));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:300,height:300}});
 const grid=`<rect x="1.5" y="1.5" width="297" height="297" fill="#fff" stroke="#b8923f" stroke-width="3"/>
 <g stroke="#e3d3ad" stroke-width="1.5" stroke-dasharray="7 6"><line x1="0" y1="0" x2="300" y2="300"/><line x1="300" y1="0" x2="0" y2="300"/><line x1="150" y1="0" x2="150" y2="300"/><line x1="0" y1="150" x2="300" y2="150"/></g>`;
 const len=m=>{let L=0;for(let i=1;i<m.length;i++)L+=Math.hypot(m[i][0]-m[i-1][0],m[i][1]-m[i-1][1]);return L};
 const svg=(k,f)=>{ // strokes <k black full, stroke k partial fraction f
  let s=`<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300">${grid}<g transform="translate(22,251) scale(0.25,-0.25)"><defs>`;
  d.strokes.forEach((st,i)=>{s+=`<clipPath id="c${i}"><path d="${st}"/></clipPath>`});s+='</defs>';
  d.strokes.forEach((st,i)=>{
   const col=k<0?'#b8923f':(i<k?'#000':'#b8923f');
   s+=`<path d="${st}" fill="${col}"/>`;
   if(i===k){const m=d.medians[i];const L=len(m);
    s+=`<g clip-path="url(#c${i})"><polyline points="${m.map(q=>q.join(',')).join(' ')}" fill="none" stroke="#000" stroke-width="140" stroke-linecap="round" stroke-dasharray="${L+300}" stroke-dashoffset="${(L+300)*(1-f)}"/></g>`}
  });return s+'</g></svg>'};
 const frames=[];let n=0;
 const shot=async(html,dur)=>{await p.setContent(`<body style="margin:0">${html}</body>`);const f=TMP+`/f${String(n++).padStart(3,'0')}.png`;await p.screenshot({path:f});frames.push([f,dur])};
 await shot(svg(-1,0),900);
 for(let i=0;i<d.strokes.length;i++){for(const f of [0.25,0.5,0.75,1])await shot(svg(i,f),80)}
 await shot(svg(d.strokes.length,0),2000);
 const py=`import json,sys\nfrom PIL import Image\nL=json.loads(sys.argv[1])\nims=[Image.open(f).convert('RGB').quantize(64) for f,_ in L]\nims[0].save(sys.argv[2],save_all=True,append_images=ims[1:],duration=[d for _,d in L],loop=0)`;
 require('child_process').execFileSync('python3',['-c',py,JSON.stringify(frames),out]);console.log('→',out);
 await b.close();
})();
