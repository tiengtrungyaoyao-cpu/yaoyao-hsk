/* 瑶瑶书院 + 瑶瑶仙门 (dùng chung, giữ hai web giống nhau) · Chấm phát âm ngay trên máy học viên (28/12/2026)
   Không dùng bộ nghe của trình duyệt (bộ đó tự đoán câu đúng nên nói sai vẫn báo đúng, và nhiều điện thoại không có).
   1. Ghi âm bằng Web Audio (iPhone, Android, máy tính đều chạy) → 16 kHz.
   2. Mô hình âm vị nhỏ (lib/phatam, ~5 MB, Apache 2.0) nghe ra từng thanh mẫu, vận mẫu CÓ thanh điệu.
   3. Đo cao độ giọng (F0) và một mạng nhỏ (thanh.json) kiểm lại thanh điệu, để đọc ngang hết thanh không được tính đúng.
   Giọng học viên chỉ xử lý trong máy, không gửi đi đâu. */
(function(root){
'use strict';
const SR=16000,DIR=root.YY_PHATAM_DIR||'lib/phatam/';
let ort=null,enc=null,dec=null,joi=null,TOK=[],TN=null,LOADP=null;
const INI=['zh','ch','sh','b','p','m','f','d','t','n','l','g','k','h','j','q','x','r','z','c','s','y','w'];
const iId={},fId={},isIni=[],info=[];           // fId['an'][1..5]
const MK={'\u0304':1,'\u0301':2,'\u030c':3,'\u0300':4};
const split=t=>{let tone=5,o='';for(const c of t.normalize('NFD')){if(MK[c])tone=MK[c];else o+=c}return[o.normalize('NFC'),tone]};
function setTokens(T){TOK=T;T.forEach((t,i)=>{if(i<3||/^[A-Z○]/.test(t))return;if(INI.includes(t)){iId[t]=i;info[i]={i:t};return}const[f,n]=split(t);(fId[f]=fId[f]||{})[n]=i;info[i]={f,n}})}

/* ---------- tải ---------- */
const script=src=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=()=>no(new Error('tai'));document.head.append(s)});
function load(io){if(LOADP)return LOADP;LOADP=(async()=>{
  if(io){ort=io.ort}else{if(!root.ort)await script(DIR+'ort.wasm.min.js');ort=root.ort;ort.env.wasm.numThreads=1;ort.env.wasm.wasmPaths=new URL(DIR,location.href).href}
  ort.env.logLevel='error';
  const get=io?io.get:async f=>{const r=await fetch(DIR+f);if(!r.ok)throw new Error('tai');return /json$/.test(f)?r.json():r.arrayBuffer()};
  const[T,a,b,c,t]=await Promise.all([get('tokens.json'),get('encoder.onnx'),get('decoder.onnx'),get('joiner.onnx'),get('thanh.json').catch(()=>null)]);
  setTokens(T);TN=t;const o={executionProviders:['wasm'],logSeverityLevel:3};
  enc=await ort.InferenceSession.create(a,o);dec=await ort.InferenceSession.create(b,o);joi=await ort.InferenceSession.create(c,o);return true})();
 LOADP.catch(()=>{LOADP=null});return LOADP}

/* ---------- đặc trưng âm (fbank 80, giống Kaldi) ---------- */
const N=400,HOP=160,FFT=512,NM=80;let WIN=null,MEL=null,COS,SIN,REV;
function prep(){if(WIN)return;WIN=new Float32Array(N);for(let i=0;i<N;i++)WIN[i]=Math.pow(.5-.5*Math.cos(2*Math.PI*i/(N-1)),.85);
 COS=new Float32Array(FFT/2);SIN=new Float32Array(FFT/2);for(let i=0;i<FFT/2;i++){COS[i]=Math.cos(2*Math.PI*i/FFT);SIN[i]=-Math.sin(2*Math.PI*i/FFT)}
 REV=new Uint16Array(FFT);for(let i=0;i<FFT;i++){let r=0;for(let b=0;b<9;b++)if(i>>b&1)r|=1<<(8-b);REV[i]=r}
 const m=f=>1127*Math.log(1+f/700),lo=m(20),hi=m(SR/2-400),d=(hi-lo)/(NM+1);MEL=[];
 for(let b=0;b<NM;b++){const l=lo+b*d,c=l+d,r=c+d,w=[];let s=-1;for(let i=0;i<FFT/2;i++){const x=m(i*SR/FFT);if(x>l&&x<r){if(s<0)s=i;w.push(x<=c?(x-l)/(c-l):(r-x)/(r-c))}}MEL.push([s,w])}}
function fbank(x){prep();const T=Math.floor((x.length+HOP/2)/HOP),out=new Float32Array(T*NM),re=new Float32Array(FFT),im=new Float32Array(FFT),fr=new Float32Array(N),L=x.length;
 for(let t=0;t<T;t++){const st=t*HOP+HOP/2-N/2;let mean=0;
  for(let i=0;i<N;i++){let k=st+i;while(k<0||k>=L)k=k<0?-k-1:2*L-1-k;fr[i]=x[k];mean+=x[k]}mean/=N;
  for(let i=0;i<N;i++)fr[i]-=mean;for(let i=N-1;i>0;i--)fr[i]-=.97*fr[i-1];fr[0]-=.97*fr[0];
  re.fill(0);im.fill(0);for(let i=0;i<N;i++)re[REV[i]]=fr[i]*WIN[i];
  for(let s=2;s<=FFT;s<<=1){const h=s>>1,q=FFT/s;for(let i=0;i<FFT;i+=s)for(let j=0;j<h;j++){const c=COS[j*q],n=SIN[j*q],a=i+j,b=a+h,tr=re[b]*c-im[b]*n,ti=re[b]*n+im[b]*c;re[b]=re[a]-tr;im[b]=im[a]-ti;re[a]+=tr;im[a]+=ti}}
  for(let b=0;b<NM;b++){const[s,w]=MEL[b];let e=0;for(let i=0;i<w.length;i++){const k=s+i;e+=w[i]*(re[k]*re[k]+im[k]*im[k])}out[t*NM+b]=Math.log(Math.max(e,1.1920929e-7))}}
 return[out,T]}

/* ---------- mô hình ---------- */
const PRE=4800,POST=12800;
async function encode(x){const y=new Float32Array(PRE+x.length+POST);y.set(x,PRE);const[F,T]=fbank(y);let stt={};
 const Z=S=>{const n=S.reduce((a,b)=>a*b,1);return new ort.Tensor('float32',new Float32Array(n),S)};
 const D=[128,128,128,256,128,128],A=[64,32,16,8,16,32],K=[15,15,7,7,7,15];
 for(let i=0;i<6;i++){stt['cached_key_'+i]=Z([A[i],1,D[i]]);stt['cached_nonlin_attn_'+i]=Z([1,1,A[i],96]);const v=i===3?96:48;stt['cached_val1_'+i]=Z([A[i],1,v]);stt['cached_val2_'+i]=Z([A[i],1,v]);stt['cached_conv1_'+i]=Z([1,128,K[i]]);stt['cached_conv2_'+i]=Z([1,128,K[i]])}
 stt.embed_states=Z([1,128,3,19]);stt.processed_lens=new ort.Tensor('int64',new BigInt64Array(1),[1]);
 const outs=[];let tot=0;
 for(let p=0;p+45<=T;p+=32){const r=await enc.run(Object.assign({x:new ort.Tensor('float32',F.slice(p*NM,(p+45)*NM),[1,45,NM])},stt));const o=r.encoder_out.data;outs.push(o);tot+=o.length;stt={};for(const k in r)if(k!=='encoder_out')stt[k.replace('new_','')]=r[k]}
 const E=new Float32Array(tot);let q=0;outs.forEach(o=>{E.set(o,q);q+=o.length});return{E,T:tot/320}}
const DC={};
async function ctx(a,b){const k=a+','+b;if(!DC[k])DC[k]=(await dec.run({y:new ort.Tensor('int64',BigInt64Array.from([BigInt(a),BigInt(b)]),[1,2])})).decoder_out.data;return DC[k]}
async function logp(E,T,d){const R=new Float32Array(T*320);for(let t=0;t<T;t++)R.set(d,t*320);
 const l=(await joi.run({encoder_out:new ort.Tensor('float32',E,[T,320]),decoder_out:new ort.Tensor('float32',R,[T,320])})).logit.data,V=TOK.length,o=new Float32Array(l.length);
 for(let t=0;t<T;t++){let m=-1e9,s=0;for(let v=0;v<V;v++)m=Math.max(m,l[t*V+v]);for(let v=0;v<V;v++)s+=Math.exp(l[t*V+v]-m);s=Math.log(s);for(let v=0;v<V;v++)o[t*V+v]=l[t*V+v]-m-s}return o}
/* nghe tự do: trả về dãy âm tiết máy nghe được [{i,f,n,t}] */
async function greedy(E,T){let c=[0,0];const out=[];const V=TOK.length;for(let t=0;t<T;t++){const l=await logp(E.subarray(t*320,(t+1)*320),1,await ctx(c[0],c[1]));let b=0;for(let v=1;v<V;v++)if(l[v]>l[b])b=v;if(b>2){out.push([b,t,Math.exp(l[b]),l]);c=[c[1],b]}}
 const S=[];let cur=null;out.forEach(([v,t,p,l])=>{const x=info[v];if(!x)return;if(x.i){cur={i:x.i,f:'',n:0,t,p,li:l};S.push(cur)}else{if(!cur||cur.f){cur={i:'',f:'',n:0,t,p};S.push(cur)}cur.f=x.f;cur.n=x.n;cur.t=t;cur.lf=l;cur.p=Math.min(cur.p,p)}});return S.filter(s=>s.f)}

/* ---------- cao độ giọng (F0), bước 10 ms ---------- */
function pitch(x){const n=x.length>>1,y=new Float32Array(n);for(let i=1;i<n;i++)y[i]=(x[2*i-1]+2*x[2*i]+(x[2*i+1]||0))/4;   // 8 kHz
 const W=320,L0=14,L1=115,H=80,T=Math.floor((n-W-L1)/H);if(T<=0)return{T:0,f:[]};
 let mx=0;const E=new Float32Array(T);for(let t=0;t<T;t++){let e=0;for(let i=0;i<W;i++)e+=y[t*H+i]*y[t*H+i];E[t]=e;mx=Math.max(mx,e)}
 const C=[];const r=new Float32Array(L1+2);
 for(let t=0;t<T;t++){const c=[[0,.42]];if(E[t]>mx*.0008){const s=t*H;for(let l=L0-1;l<=L1;l++){let a=0,b=0;for(let i=0;i<W;i+=1){a+=y[s+i]*y[s+i+l];b+=y[s+i+l]*y[s+i+l]}r[l]=a/Math.sqrt(E[t]*b+1e-9)}
   for(let l=L0;l<L1;l++)if(r[l]>.35&&r[l]>=r[l-1]&&r[l]>r[l+1]){const d=(r[l-1]-r[l+1])/(2*(r[l-1]-2*r[l]+r[l+1])||1);c.push([Math.log2(8000/(l+d))*12,r[l]-.0012*l])}}
  C.push(c)}
 let P=C[0].map(c=>c[1]);const B=[];
 for(let t=1;t<T;t++){const q=[],bk=[];C[t].forEach(c=>{let b=-1e9,bi=0;C[t-1].forEach((p,i)=>{const j=c[0]&&p[0]?Math.min(.6,Math.abs(c[0]-p[0])*.06):c[0]||p[0]?.14:0;if(P[i]-j>b){b=P[i]-j;bi=i}});q.push(b+c[1]);bk.push(bi)});P=q;B.push(bk)}
 let k=P.indexOf(Math.max(...P));const f=new Float32Array(T);for(let t=T-1;t>=0;t--){f[t]=C[t][k][0];if(t)k=B[t-1][k]}return{T,f}}
const NP=16;
/* đặc trưng thanh của một âm tiết: cao độ quanh lúc máy nhận ra vận mẫu, so với giọng trung bình cả câu */
function toneFeat(F,med,tf,prev,next){const c=tf*4*1+0,out=[];     // khung mô hình 40 ms = 4 khung 10 ms
 const at=i=>{i=Math.round(i);return i>=0&&i<F.T?F.f[i]:0};
 for(let j=0;j<NP;j++){const k=c-PRE/160-34+j*3.2;let v=0,w=0;for(let u=-1;u<=1;u++){const z=at(k+u);if(z){v+=z;w++}}out.push(w?Math.max(-1.6,Math.min(1.6,(v/w-med)/8)):0,w?1:0)}
 out.push(Math.min(1.5,prev/10),Math.min(1.5,next/10));return out}
function toneNet(v){if(!TN)return null;let x=v;TN.W.forEach((W,l)=>{const b=TN.b[l],o=new Array(b.length);for(let j=0;j<b.length;j++){let s=b[j];for(let i=0;i<x.length;i++)s+=x[i]*W[i][j];o[j]=l<TN.W.length-1?Math.max(0,s):s}x=o});
 const m=Math.max(...x),e=x.map(a=>Math.exp(a-m)),s=e.reduce((a,b)=>a+b,0);return e.map(a=>a/s)}

/* ---------- chấm theo câu mẫu ----------
   syl: [{h:'chữ', i:'n', f:'i', n:[3,2]}] — n[0] là thanh chính, các thanh sau cũng được chấp nhận (biến điệu, thanh nhẹ) */
const finTok=s=>{const F=fId[s.f];if(!F)return 0;for(const n of s.n)if(F[n])return F[n];return F[1]||F[2]||F[3]||F[4]||F[5]};
async function align(E,T,syl){const seq=[];syl.forEach((s,k)=>{if(s.i&&iId[s.i])seq.push([iId[s.i],k,0]);const x=finTok(s);if(x)seq.push([x,k,1])});
 const U=seq.length,V=TOK.length,L=[],c=[0,0].concat(seq.map(s=>s[0]));for(let u=0;u<=U;u++)L.push(await logp(E,T,await ctx(c[u],c[u+1])));
 let P=new Float64Array(U+1).fill(-1e9);P[0]=0;const B=[];
 for(let t=0;t<T;t++){const Q=new Float64Array(U+1),b=new Uint8Array(U+1);for(let u=0;u<=U;u++){const a=P[u]+L[u][t*V],d=u?P[u-1]+L[u-1][t*V+seq[u-1][0]]:-1e9;Q[u]=Math.max(a,d);b[u]=d>a?1:0}P=Q;B.push(b)}
 const fr=new Array(U).fill(0);let u=U;for(let t=T-1;t>=0&&u>0;t--)if(B[t][u]){u--;fr[u]=t}
 return{seq,L,fr}}
async function analyse(x,syl,pre){const{E,T}=pre||await encode(x),V=TOK.length,{seq,L,fr}=await align(E,T,syl),F=pitch(x);
 const vo=[];for(let i=0;i<F.T;i++)if(F.f[i])vo.push(F.f[i]);vo.sort((a,b)=>a-b);const med=vo.length?vo[vo.length>>1]:0;
 const q=syl.map(s=>({h:s.h,s,i:null,f:0,t:0,pr:0,tf:0}));const fins=[];
 seq.forEach(([id,k,isF],u)=>{const l=L[u];let bt=fr[u],bn=-1;for(let t=Math.max(0,fr[u]-1);t<=Math.min(T-1,fr[u]+1);t++){let s=0;for(let v=3;v<V;v++)s+=Math.exp(l[t*V+v]);if(s>bn){bn=s;bt=t}}
  const p=v=>Math.exp(l[bt*V+v])/(bn+1e-9);
  if(!isF){q[k].i=p(id);let b=0;for(const n in iId)if(!b||p(iId[n])>p(b))b=iId[n];q[k].hi=info[b].i;q[k].pi=bn}
  else{const S=fId[syl[k].f];let s=0;const tp={};for(const n in S){tp[n]=p(S[n]);s+=tp[n]}q[k].f=s;q[k].tp=tp;q[k].ts=s;q[k].pr=bn;q[k].tf=fr[u];fins.push(k);
   let b=0;for(let v=3;v<V;v++)if(info[v]&&info[v].f&&(!b||p(v)>p(b)))b=v;q[k].hf=info[b].f}});
 fins.forEach((k,j)=>{const a=q[k],pv=j?a.tf-q[fins[j-1]].tf:15,nx=j<fins.length-1?q[fins[j+1]].tf-a.tf:15;a.ft=toneFeat(F,med,a.tf,pv,nx);a.vo=a.ft.reduce((s,v,i)=>s+(i%2&&i<NP*2?v:0),0)});
 return{q,E,T,F,med}}
const sg=(p,a,b)=>Math.max(0,Math.min(1,(p-a)/(b-a)));
async function grade(x,syl,pre,hg){const A=await analyse(x,syl,pre),g=hg||await greedy(A.E,A.T);
 /* so dãy máy nghe tự do với câu mẫu: nói câu khác hẳn thì không được điểm "khớp ép" */
 const key=s=>s.i+s.f,a=syl.map(key),b=g.map(key),m=a.length,n=b.length,D=Array.from({length:m+1},()=>new Array(n+1).fill(0));
 for(let i=m-1;i>=0;i--)for(let j=n-1;j>=0;j--){const same=a[i]===b[j]?1:syl[i].f===g[j].f||(syl[i].i===g[j].i&&syl[i].i)?.5:0;D[i][j]=Math.max(D[i+1][j],D[i][j+1],same?D[i+1][j+1]+same:0)}
 const cover=m?D[0][0]/m:0;
 const out=A.q.map(r=>{const s=r.s,pres=sg(r.pr,.1,.5);const I=r.i==null?null:sg(r.i,.08,.45)*sg(r.pi,.1,.4),Fi=sg(r.f,.1,.5)*pres;
  let tm=0;s.n.forEach(k=>{tm+=(r.tp&&r.tp[k])||0});tm=r.ts>1e-6?tm/r.ts:0;let Tn=sg(tm,.1,.55),heard=r.tp?+Object.keys(r.tp).sort((a,b)=>r.tp[b]-r.tp[a])[0]:0;
  const nn=r.vo>=5?toneNet(r.ft):null;
  if(nn){const pf=s.n.reduce((t,k)=>t+nn[k-1],0)+(s.n.includes(5)?0:.3*nn[4]),n4=nn.slice(0,4),top=n4.indexOf(Math.max(...n4))+1;const Tp=sg(pf,CFG.a,CFG.b);
   if(s.n[0]!==5){const old=Tn;Tn=old>.5?Math.min(old,Tp<1?CFG.k+(1-CFG.k)*Tp:1):Math.min(old,.5+.5*Tp);if(old>.5&&Tn<=.5)heard=top}r.nn=nn}
  Tn*=Math.min(1,Fi*1.5);
  const sc=(I==null?.55*Fi:.28*I+.27*Fi)+.45*Tn;
  return{h:s.h,s:sc,i:I,f:Fi,t:Tn,need:s,hi:r.hi,hf:r.hf,ht:heard,pr:pres}});
 let sc=out.length?out.reduce((t,r)=>t+r.s,0)/out.length:0;sc*=Math.min(1,.25+cover*1.05);
 /* nói thêm nhiều chữ ngoài câu mẫu: trừ nhẹ */
 const extra=Math.max(0,n-m-1);sc*=1-Math.min(.25,extra*.05);
 return{sc:Math.round(sc*100)/100,q:out,heard:g,cover,A}}
const CFG={a:.02,b:.18,k:.08};

/* ---------- bảng phiên âm (tools/phat_am.py tạo) ---------- */
const MAPS={};let CHU={};const bo=t=>String(t||'').replace(/\s/g,'');
const loadMap=url=>MAPS[url]||(MAPS[url]=Promise.all([fetch(url,{cache:'no-cache'}).then(r=>r.ok?r.json():{}).catch(()=>({})),Object.keys(CHU).length?CHU:fetch(DIR+'chu.json').then(r=>r.json()).then(d=>CHU=d).catch(()=>({}))]).then(a=>{const M={};for(const k in a[0])M[bo(k)]=a[0][k];return M}));
const syl1=(x,h)=>{const m=x.match(/^([a-zü]+)(\d+)$/);if(!m)return null;const i=INI.find(z=>m[1].startsWith(z))||'';return{h,i,f:m[1].slice(i.length),n:[...m[2]].map(Number)}};
/* câu → [[chữ hiện, [vị trí âm tiết…]]…] + danh sách âm tiết */
function parse(t,M){t=bo(t);const T=(M&&M[t])||[...t].map(c=>[c,CHU[c]||'']);const S=[],D=T.map(([d,p])=>{const ix=[];p.split(' ').forEach(x=>{const y=x&&syl1(x,d);if(y&&(fId[y.f])){ix.push(S.length);S.push(y)}});return[d,ix]});return{T:D,S}}
const TEN=['','ngang (thanh 1)','lên (thanh 2)','thanh 3','xuống (thanh 4)','nhẹ'],PYM='āáǎà',TM={a:'āáǎà',o:'ōóǒò',e:'ēéěè',i:'īíǐì',u:'ūúǔù','ü':'ǖǘǚǜ'};
const viet=(i,f,n)=>{let s=i+f;if(!i&&f==='ü')s='yu';if(n<1||n>4)return s;const k=/a/.test(f)?'a':/e/.test(f)?'e':/ou/.test(f)?'o':[...f].reverse().find(c=>TM[c]);return i+f.replace(k,TM[k]?TM[k][n-1]:k)};
/* lời nhắc cho một chữ chưa đúng */
function loi(r){const w=viet(r.need.i,r.need.f,r.need.n[0]);if(r.pr<.25)return`${w}: máy chưa nghe rõ chữ này`;const e=[];
 if(r.i!=null&&r.i<.5)e.push(r.hi&&r.hi!==r.need.i?`âm đầu nghe như “${r.hi}”, cần “${r.need.i}”`:`âm đầu “${r.need.i}” chưa rõ`);
 if(r.f<.5)e.push(r.hf&&r.hf!==r.need.f?`vần nghe như “${r.hf}”, cần “${r.need.f}”`:`vần “${r.need.f}” chưa rõ`);
 if(!e.length&&r.t<.5)e.push(r.ht&&!r.need.n.includes(r.ht)?`em đọc thanh ${r.ht===5?'nhẹ':r.ht}, cần thanh ${r.need.n[0]===5?'nhẹ':r.need.n[0]}`:`thanh ${r.need.n[0]} chưa rõ`);
 return e.length?w+': '+e.join('; '):''}
const BAD=r=>r.pr<.25||r.f<.5||(r.i!=null&&r.i<.5)||r.t<.5;
/* ---------- nghe câu trả lời tự do (28/12/2026) ----------
   Trò chuyện, nhìn tranh nói: em nói câu nào thì viết ra đúng câu đó bằng chữ Hán rồi chấm phát âm theo câu ấy, KHÔNG ép theo câu mẫu.
   Từ điển + thói quen ghép chữ lấy từ mọi câu của cuốn (phat-am.json) và các câu gợi ý của chính câu hỏi. */
const THEM='河内:he2 nei4;胡志明市:hu2 zhi4 ming2 shi4;岘港:xian4 gang3;海防:hai3 fang2;顺化:shun4 hua4;北京:bei3 jing1;上海:shang4 hai3;越南:yue4 nan2;中国:zhong1 guo2;医生:yi1 sheng1;老师:lao3 shi1;学生:xue2 sheng51;工人:gong1 ren2;会计:kuai4 ji4;公司:gong1 si1;汉语:han4 yu3;中文:zhong1 wen2;英语:ying1 yu3;音乐:yin1 yue4;电影:dian4 ying3;电视:dian4 shi4;跑步:pao3 bu4;游泳:you2 yong3;唱歌:chang4 ge1;看书:kan4 shu1;睡觉:shui4 jiao4;咖啡:ka1 fei1;奶茶:nai3 cha2;米饭:mi3 fan4;面条:mian4 tiao2;饺子:jiao3 zi5;苹果:ping2 guo3;自行车:zi4 xing2 che1;摩托车:mo2 tuo1 che1;出租车:chu1 zu1 che1;火车:huo3 che1;飞机:fei1 ji1;红色:hong2 se4;白色:bai2 se4;黑色:hei1 se4;蓝色:lan2 se4;二十八:er4 shi2 ba1;三十一:san1 shi2 yi1';
const SO=new Set('零一二三四五六七八九十'),lop=c=>SO.has(c)?'#':c,NNG=new WeakMap();
function hocCau(L,seq,w){let a='^';const ad=c=>{const k=lop(c),m=L.b.get(a)||new Map();m.set(k,(m.get(k)||0)+w);L.b.set(a,m);L.n.set(a,(L.n.get(a)||0)+w);L.u.set(k,(L.u.get(k)||0)+w);L.N+=w;a=k};seq.forEach(ad);ad('$')}
const tach=(t,M,C)=>{const seq=[];parse(t,M).T.length;const T=(M&&M[bo(t)])||[...bo(t)].map(c=>[c,CHU[c]||'']);const ra=[];let cur=[];T.forEach(([d,p])=>{const S=(p||'').split(' ').map(x=>x&&syl1(x,d)).filter(y=>y&&fId[y.f]);if(!S.length){if(cur.length)ra.push(cur);cur=[];return}
  const k=d+'|'+p;if(C&&!C.has(k))C.set(k,{d,S});cur.push(d)});if(cur.length)ra.push(cur);return ra};
function ngonNgu(M){if(M&&NNG.has(M))return NNG.get(M);const L={b:new Map(),n:new Map(),u:new Map(),N:0},C=new Map();
 for(const t in M||{})tach(t,M,C).forEach(q=>hocCau(L,q,1));
 const X={};THEM.split(';').forEach(z=>{const[w,p]=z.split(':'),a=p.split(' ');X[w]=[...w].map((c,i)=>[c,a[i]])});for(const w in X)tach(w,X,C).forEach(q=>{let a=null;q.forEach(c=>{const k=lop(c);L.u.set(k,(L.u.get(k)||0)+1);L.N++;if(a){const m=L.b.get(a)||new Map();m.set(k,(m.get(k)||0)+1);L.b.set(a,m);L.n.set(a,(L.n.get(a)||0)+1)}a=k})});
 '零:ling2;一:yi124;二:er4;三:san1;四:si4;五:wu3;六:liu4;七:qi1;八:ba1;九:jiu3;十:shi2;百:bai3'.split(';').forEach(z=>{const[d,p]=z.split(':');C.set(d+'|'+p,{d,S:[syl1(p,d)]})});
 const r={L,C:[...C.values()].filter(c=>c.S[0])};if(M)NNG.set(M,r);return r}
async function likeli(E,T,S){const V=TOK.length,seq=[];S.forEach(s=>{if(s.i&&iId[s.i])seq.push([iId[s.i]]);const F=fId[s.f];if(F)seq.push([finTok(s),Object.values(F)])});
 const U=seq.length,L=[],c=[0,0].concat(seq.map(q=>q[0]));for(let u=0;u<=U;u++)L.push(await logp(E,T,await ctx(c[u],c[u+1])));
 const em=(u,t)=>{const[id,all]=seq[u];if(!all)return L[u][t*V+id];let m=-1e9,e=0;all.forEach(v=>{const z=L[u][t*V+v];e+=Math.exp(z)});m=Math.log(e+1e-12);return .75*m+.25*L[u][t*V+id]};
 let P=new Float64Array(U+1).fill(-1e9);P[0]=0;for(let t=0;t<T;t++){const Q=new Float64Array(U+1);for(let u=0;u<=U;u++)Q[u]=Math.max(P[u]+L[u][t*V],u?P[u-1]+em(u-1,t):-1e9);P=Q}return P[U]}
async function ngheTuDo(E,T,g,it,M){const G=ngonNgu(M),L=G.L,R={b:new Map(),n:new Map(),u:new Map(),N:0},Cx=new Map();
 [].concat(it.acc||[],it.prefix||[],[].concat(...(it.keys||[]).map(k=>[].concat(k)))).forEach(t=>tach(t,M,Cx).forEach(q=>hocCau(R,q,1)));if(it.q)tach(it.q,M,Cx).forEach(q=>hocCau(R,q,.5));
 const co=new Set(G.C.map(c=>c.d+c.S.map(s=>s.i+s.f).join())),CH=G.C.concat([...Cx.values()].filter(c=>!co.has(c.d+c.S.map(s=>s.i+s.f).join())));
 const pr=(a,c)=>{const x=lop(a),y=lop(c),f=(D,l)=>{const m=D.b.get(x);return m?(m.get(y)||0)/(D.n.get(x)+l):0},u=((L.u.get(y)||0)+.2)/(L.N+400),n=L.n.get(x)||0,l1=n/(n+3),p1=l1*f(L,0)+(1-l1)*u;const nr=R.n.get(x)||0,l2=nr?.35:0;return Math.log((1-l2)*p1+l2*f(R,0)+1e-6)+(y==='#'?-1.6:0)};
 const n=g.length,mI=(s,i)=>{const z=s.li&&iId[i]?s.li[iId[i]]:-3.2;return Math.max(-7,z)},mF=(s,y)=>{const F=fId[y.f];let e=0;for(const k in F)e+=Math.exp(s.lf[F[k]]);let t=0;y.n.forEach(k=>{if(F[k])t+=Math.exp(s.lf[F[k]])});return Math.max(-7,Math.log(e+1e-9))+.35*Math.max(-3,Math.log((t+1e-4)/(e+1e-4)))};
 const am=(s,y)=>(y.i?mI(s,y.i):s.i?-2.6:0)+mF(s,y);
 /* mỗi âm tiết giữ các chữ khớp nhất */
 const K=[];for(let j=0;j<n;j++){const q=[];CH.forEach(c=>{if(j+c.S.length>n)return;let v=0;for(let k=0;k<c.S.length&&v>-9*c.S.length;k++)v+=am(g[j+k],c.S[k]);if(v>-9*c.S.length)q.push([v,c])});q.sort((a,b)=>b[0]-a[0]);K.push(q.slice(0,45))}
 const LM=.55,them=CH.filter(c=>c.S.length===1&&(SO.has(c.d)||/[的了是我在有很不]/.test(c.d)));
 let B=Array.from({length:n+1},()=>new Map());const put=(j,h)=>{const k=h.a+'|'+(h.w.length?h.w[h.w.length-1].d:'');const o=B[j].get(k)||[];o.push(h);o.sort((x,y)=>y.v-x.v);B[j].set(k,o.slice(0,3))};put(0,{v:0,a:'^',w:[],x:0});
 for(let j=0;j<=n;j++){let H=[].concat(...B[j].values()).sort((a,b)=>b.v-a.v).slice(0,60);
  if(j&&j<n)H.slice(0,12).forEach(h=>{if(h.x)return;them.forEach(c=>{H.push({v:h.v-3.6+LM*pr(h.a,c.d),a:c.d,w:h.w.concat(c),x:1})})});
  if(j===n){B[n]=H;break}
  H.forEach(h=>{K[j].forEach(([v,c])=>put(j+c.S.length,{v:h.v+v+LM*pr(h.a,c.d),a:c.d,w:h.w.concat(c),x:0}));put(j+1,{v:h.v-8.5,a:h.a,w:h.w,x:0})})}
 const seen=new Set(),top=[];B[n].map(h=>Object.assign(h,{v:h.v+LM*pr(h.a,'$')})).sort((a,b)=>b.v-a.v).forEach(h=>{const t=h.w.map(c=>c.d).join('');if(h.w.length&&!seen.has(t)&&top.length<7){seen.add(t);top.push(h)}});
 let best=null;for(const h of top){const S=[].concat(...h.w.map(c=>c.S)),am_=await likeli(E,T,S);let a='^',l=0;h.w.forEach(c=>{l+=pr(a,c.d);a=c.d});l+=pr(a,'$');h.z=am_+.7*l;if(!best||h.z>best.z)best=h}
 if(!best)return null;const S=[],D=[];best.w.forEach(c=>{D.push([c.d,c.S.map(s=>{S.push(Object.assign({},s,{h:c.d}));return S.length-1})])});return{T:D,S,t:best.w.map(c=>c.d).join(''),top}}
/* it: {kind:'say'|'free', acc:[câu…], prefix, keys, forbid} → {sc, m:[[chữ,1|0|-1,lời nhắc]…], hd:'phiên âm máy nghe', pt:[âm đầu,vần,thanh], ok} */
async function judge(x,it,M){const pre=await encode(x),g=await greedy(pre.E,pre.T),hd=g.map(s=>viet(s.i,s.f,s.n)).join(' ');
 const near=(a,b)=>a.i===b.i&&a.f===b.f?1:a.f===b.f||(a.i&&a.i===b.i)?.45:0;
 const cov=S=>{const m=S.length,n=g.length;let P=new Array(n+1).fill(0);for(let i=0;i<m;i++){const Q=[0];for(let j=0;j<n;j++){const v=near(S[i],g[j]);Q[j+1]=Math.max(P[j+1],Q[j],v?P[j]+v:0)}P=Q}return m+n?2*P[n]/(m+n):0};
 const C=it.acc.map(t=>parse(t,M)).filter(c=>c.S.length);if(!C.length||!g.length)return{sc:0,m:[],hd,pt:null};
 let b=C[0],bv=-1;C.forEach(c=>{const v=cov(c.S);if(v>bv){bv=v;b=c}});
 const pack=(r,T)=>{const m=T.map(([d,ix])=>{if(!ix.length)return[d,-1];const q=ix.map(i=>r.q[i]),e=q.filter(BAD);return e.length?[d,0,e.map(loi).filter(Boolean).join('; ')]:[d,1]});
  const av=f=>{const v=r.q.map(f).filter(z=>z!=null);return v.length?Math.round(v.reduce((a,c)=>a+c,0)/v.length*100):null};return{sc:r.sc,m,hd,pt:[av(q=>q.i),av(q=>q.f),av(q=>q.t)]}};
 const r=pack(await grade(x,b.S,pre,g),b.T);if(it.kind==='say')return Object.assign(r,{ok:r.sc>=.5});if(b.S.length===g.length&&b.S.every((s,k)=>s.i===g[k].i&&s.f===g[k].f))return Object.assign(r,{ok:true});
 const has=(S,from)=>{for(let k=from||0;k+S.length<=g.length;k++)if(S.every((s,j)=>near(s,g[k+j])>=.45)&&S.reduce((a,s,j)=>a+near(s,g[k+j]),0)/S.length>=.7)return k;return-1};
 if(it.forbid&&it.forbid.some(f=>{const S=parse(f,M).S;return S.length&&has(S)>=0}))return Object.assign(r,{sc:Math.min(r.sc,.3)});
 /* nhắc lại nguyên câu hỏi thì không tính là trả lời */
 if(it.q){const S=parse(it.q,M).S;if(S.length&&cov(S)>=.75&&cov(S)>bv)return Object.assign(r,{sc:Math.min(r.sc,.3),ok:false,echo:1})}
 /* trả lời tự do: viết ra câu em vừa nói rồi chấm phát âm theo chính câu đó; đúng ý = có mở đầu / từ khóa hợp với câu hỏi */
 if(!(it.prefix||[]).length&&bv>=.9)return Object.assign(r,{ok:true});   // nói câu hỏi, nhìn tranh: gần trùng câu mẫu thì chấm theo mẫu
 const N=await ngheTuDo(pre.E,pre.T,g,it,M);if(!N||!N.S.length)return Object.assign(r,{ok:false});
 const q=pack(await grade(x,N.S,pre,g),N.T),co=w=>{const t=bo(w).replace(/[^\u4e00-\u9fff]/g,'');return t&&N.t.includes(t)};
 const kh=(it.keys||[]).length?it.keys.filter(k=>[].concat(k).some(co)).length/it.keys.length:0,ok=it.keys&&it.keys.length?kh===1:(it.prefix||[]).some(co)||it.acc.some(co)||bv>=.8;
 if(r.sc>=q.sc&&r.sc>=.6&&N.t===b.T.filter(a=>a[1].length).map(a=>a[0]).join(''))return Object.assign(r,{ok:true,txt:N.t});
 q.txt=N.t;q.free=1;q.ok=!!ok;if(!ok)q.sc=Math.min(q.sc,.6);return q}

/* ---------- ghi âm (mọi máy) ---------- */
function resample(b,from){if(from===SR)return b;const r=from/SR,n=Math.floor(b.length/r),o=new Float32Array(n),h=Math.ceil(r*8);
 for(let i=0;i<n;i++){const c=i*r;let s=0,w=0;for(let k=Math.max(0,Math.ceil(c-h));k<=Math.min(b.length-1,c+h);k++){const d=(k-c)/r,q=d===0?1:Math.sin(Math.PI*d*.94)/(Math.PI*d*.94),g=.5+.5*Math.cos(Math.PI*(k-c)/(h+1));s+=b[k]*q*g;w+=q*g}o[i]=s/(w||1)}return o}
function wavURL(x){const b=new ArrayBuffer(44+x.length*2),v=new DataView(b),W=(o,s)=>[...s].forEach((c,i)=>v.setUint8(o+i,c.charCodeAt(0)));W(0,'RIFF');v.setUint32(4,36+x.length*2,true);W(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,SR,true);v.setUint32(28,SR*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);W(36,'data');v.setUint32(40,x.length*2,true);
 let m=0;for(let i=0;i<x.length;i++)m=Math.max(m,Math.abs(x[i]));const g=m>0?Math.min(8,.9/m):1;for(let i=0;i<x.length;i++)v.setInt16(44+i*2,Math.max(-1,Math.min(1,x[i]*g))*32767,true);return URL.createObjectURL(new Blob([b],{type:'audio/wav'}))}
const AC=root.AudioContext||root.webkitAudioContext;
const can=()=>!!(AC&&root.navigator&&navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&root.WebAssembly);
/* record({limit,quiet,onlevel}) → {stop(),cancel(),done:Promise<{x,url,voice,im}|null>} — GỌI NGAY trong lúc bấm nút (iPhone đòi vậy)
   31/12/2026: điện thoại có lúc mở micro mà không trả tiếng nào (bộ âm thanh bị treo sau khi phát âm, app khác giữ micro) →
   tự dựng lại bộ thu sau 1 giây, ghi song song bằng MediaRecorder để cứu; vẫn trống thì trả im=true để báo đúng nguyên nhân. */
const phien=t=>{try{if(navigator.audioSession)navigator.audioSession.type=t}catch(e){}};
const cho=(p,ms)=>Promise.race([Promise.resolve(p).catch(()=>{}),new Promise(r=>setTimeout(r,ms))]);
function record(o){o=o||{};let ac,st,node,src,mr,ph=[],over=false,res,rej,dog,lan=0,mx=0;let ch=[],len=0,floor=.004,said=0,sil=0,t=0,t0=0;const done=new Promise((a,b)=>{res=a;rej=b});
 const thao=()=>{try{node&&(node.onaudioprocess=null,node.disconnect())}catch(e){}try{src&&src.disconnect()}catch(e){}try{ac&&ac.close()}catch(e){}node=src=null};
 const close=()=>{clearTimeout(to);clearInterval(dog);thao();try{st&&st.getTracks().forEach(t=>t.stop())}catch(e){}phien('auto')};
 const cuu=async()=>{ // bộ thu chính trống, hoặc rơi mất đoạn do máy đang bận tải → lấy tiếng từ MediaRecorder
  if(!mr)return null;try{if(mr.state!=='inactive')await cho(new Promise(r=>{mr.onstop=r;mr.stop()}),1500);const b=new Blob(ph,{type:mr.mimeType});if(b.size<800)return null;
   const O=root.OfflineAudioContext||root.webkitOfflineAudioContext,A=await b.arrayBuffer(),d=await new Promise((a,z)=>{const p=new O(1,1,44100).decodeAudioData(A,a,z);p&&p.then&&p.then(a,z)});return resample(d.getChannelData(0),d.sampleRate)}catch(e){return null}};
 const end=async ok=>{if(over)return;over=true;const rate=ac?ac.sampleRate:SR;let x=null;if(ok&&(mx<1e-4||t0&&(Date.now()-t0)/1000-t>.3))x=await cho(cuu(),4000);close();if(!ok){res(null);return}
  if(!x){const b=new Float32Array(len);let p=0;ch.forEach(c=>{b.set(c,p);p+=c.length});x=resample(b,rate)}let m=0;for(let i=0;i<x.length;i+=3)m=Math.max(m,Math.abs(x[i]));const r=trim(x);r.im=m<1e-4;res(r)};
 const to=setTimeout(()=>end(true),o.limit||15000);phien('play-and-record');
 try{ac=new AC();if(ac.resume)ac.resume().catch(()=>{})}catch(e){over=true;clearTimeout(to);rej(e);return{stop(){},cancel(){},done}}
 const noi=()=>{src=ac.createMediaStreamSource(st);node=ac.createScriptProcessor(4096,1,1);
  node.onaudioprocess=e=>{if(over)return;if(!t0)t0=Date.now()-e.inputBuffer.duration*1000;const d=new Float32Array(e.inputBuffer.getChannelData(0));ch.push(d);len+=d.length;let q=0;for(let i=0;i<d.length;i++){q+=d[i]*d[i];mx=Math.max(mx,Math.abs(d[i]))}q=Math.sqrt(q/d.length);const dt=d.length/ac.sampleRate;t+=dt;
   if(t<.35)floor=Math.max(.0008,Math.min(.006,q));else if(q<floor*1.5)floor=Math.max(.0008,floor*.95+q*.05);
   const on=q>Math.max(.003,floor*3);if(on){said+=dt;sil=0}else sil+=dt;o.onlevel&&o.onlevel(Math.min(1,q*9),on);
   if(said>.25&&sil>(o.quiet||1.6))end(true)};
  src.connect(node);node.connect(ac.destination)};
 navigator.mediaDevices.getUserMedia({audio:{channelCount:1,echoCancellation:false,noiseSuppression:true,autoGainControl:true}}).catch(e=>{if(e&&(e.name==='OverconstrainedError'||e.name==='TypeError'))return navigator.mediaDevices.getUserMedia({audio:true});throw e}).then(async s=>{st=s;if(over){close();return}
  try{if(root.MediaRecorder){mr=new MediaRecorder(s);mr.ondataavailable=e=>e.data&&e.data.size&&ph.push(e.data);mr.start(500)}}catch(e){mr=null}
  if(ac.state!=='running'&&ac.resume)await cho(ac.resume(),700);if(over)return;noi();o.onstart&&o.onstart();
  dog=setInterval(async()=>{if(over||mx>1e-4||lan>=2)return clearInterval(dog);lan++;thao();ch=[];len=0;t=0;t0=0;try{ac=new AC();if(ac.resume)await cho(ac.resume(),500);if(!over)noi()}catch(e){}},1300)
 }).catch(e=>{if(over)return;over=true;close();rej(e)});
 return{stop:()=>end(true),cancel:()=>end(false),done}}
/* cắt im lặng hai đầu; không có tiếng nói thì voice=0 */
function trim(x){const H=160,n=Math.floor(x.length/H),e=new Float32Array(n);let mx=0;for(let i=0;i<n;i++){let s=0;for(let j=0;j<H;j++)s+=x[i*H+j]*x[i*H+j];e[i]=Math.sqrt(s/H);mx=Math.max(mx,e[i])}
 const srt=[...e].sort((a,b)=>a-b),fl=srt[Math.floor(n*.1)]||0,th=Math.max(.0012,Math.min(fl*2.5,mx*.3),mx*.06);let a=-1,b=-1,v=0;for(let i=0;i<n;i++)if(e[i]>th){if(a<0)a=i;b=i;v++}
 if(v<12||mx<.0025||mx<fl*2.5)return{x:x.slice(0,0),url:'',voice:0};a=Math.max(0,a-20);b=Math.min(n,b+25);const y=x.slice(a*H,b*H);return{x:y,url:root.URL&&URL.createObjectURL?wavURL(y):'',voice:v/100}}
const errMsg=e=>{const n=e&&e.name;return n==='NotAllowedError'||n==='SecurityError'?'mic':n==='NotFoundError'?'none':n==='NotReadableError'||n==='AbortError'?'busy':'tai'};

root.YaoPhatAm={ngheTuDo,load,loadMap,judge,parse,can,record,grade,analyse,greedy,encode,resample,trim,errMsg,ready:()=>!!enc,_:{fbank,pitch,toneFeat,CFG,fId,iId}};
})(typeof window!=='undefined'?window:globalThis);
if(typeof module!=='undefined')module.exports=globalThis.YaoPhatAm;
