/* 万词阁 · Vạn Từ Các (cô duyệt 29/12/2026): ôn từ vựng theo chủ đề / theo bài, HSK 1–3 chung một kho.
   Dữ liệu content/tu-vung/tu.json (tools/tu_vung.py). Tiến độ riêng, không theo cuốn: progress_book book='tu-vung',
   data {w:{id:[mức 0–5, ngày ôn lại, ngày ôn gần nhất, số lần đúng, số lần sai]}, c:{id:câu em đặt}, o:{lựa chọn}}. Mức ≥3 = đã thuộc.
   KHÔNG tính vào điều kiện 3 gian mở bài. */
(()=>{
const HEN=[1,3,7,14,30],THUOC=3,LUOT=10,DIR='content/';
let X,T=null,st={w:{},c:{},o:{}},K='yy-tv',UID=null,nap=null,tm,RUN=null,AU=null,GV={},REC=null;
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
const homnay=()=>{const d=new Date();return Math.floor((d-d.getTimezoneOffset()*6e4)/864e5)};
const tron=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const SPK='<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16 8a5 5 0 010 8M18.5 5.5a8.5 8.5 0 010 13" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
const loa=(a,l,c)=>`<button class="icon${c||''}" type="button" data-vau="${esc(a)}" aria-label="Nghe ${esc(l)}">${SPK}</button>`;
const phat=a=>{try{AU&&AU.pause();AU=new Audio(DIR+a);AU.play().catch(()=>{})}catch(e){}};
const $=s=>X.app().querySelector(s);
/* ---------- tiến độ ---------- */
const doc=k=>{try{return JSON.parse(localStorage.getItem(k)||'null')}catch(e){return null}};
const gop=(a,b)=>{const o={w:{...(a.w||{})},c:{...(b.c||{}),...(a.c||{})},k:{...(b.k||{}),...(a.k||{})},o:{...(b.o||{}),...(a.o||{})}};for(const i in b.w||{}){const p=o.w[i],q=b.w[i];if(!p||q[2]>p[2]||(q[2]===p[2]&&q[3]+q[4]>p[3]+p[4]))o.w[i]=q}return o};
function luu(ngay){try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}if(!UID||!X.sb)return;clearTimeout(tm);const u=UID,day=async()=>{if(UID!==u)return;const{error}=await X.sb.from('progress_book').upsert({user_id:u,book:'tu-vung',data:st,updated_at:new Date().toISOString()});if(error)console.warn(error)};tm=setTimeout(day,ngay?0:1500)}
async function mo(me){const u=me?me.id:null;if(nap&&u===UID)return nap;UID=u;K='yy-tv'+(u?':'+u:'');st={w:{},c:{},o:{},...(doc(K)||{})};
 nap=(async()=>{if(!u||!X.sb)return;const{data,error}=await X.sb.from('progress_book').select('data').eq('user_id',u).eq('book','tu-vung').maybeSingle();if(UID!==u)return;if(error){nap=null;console.warn(error);return}if(data&&data.data)st=gop(st,data.data);try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}})();return nap}
const muc=w=>(st.w[w.id]||[0])[0],han=w=>{const s=st.w[w.id];return !!s&&s[1]<=homnay()};
const canOn=()=>T?T.tu.filter(han).length:Object.values(st.w).filter(s=>s[1]<=homnay()).length;
const thuoc=()=>Object.values(st.w).filter(s=>s[0]>=THUOC).length;
/* đúng hết trong lượt: lên một mức (chỉ khi tới hẹn, ôn sớm thì giữ nguyên lịch); có câu sai: về mức 1, mai gặp lại */
function chot(id,ok){const h=homnay(),s=st.w[id]||[0,0,0,0,0];if(ok){if(!s[0]||s[1]<=h){s[0]=Math.min(5,s[0]+1);s[1]=h+HEN[s[0]-1]}s[3]++}else{s[0]=1;s[1]=h+1;s[4]++}s[2]=h;st.w[id]=s;luu()}
/* ---------- chọn từ ---------- */
const capMax=()=>X.cap();
const cap=()=>{const m=capMax();let a=(st.o.cap||[]).filter(c=>c<=m);return a.length?a:[Math.min(m,X.muc())]};
const hop=w=>cap().some(c=>String(c) in w.v&&(w.v[c]||st.o.mr));
const baiCua=w=>cap().flatMap(c=>w.v[c]?w.v[c].split(',').map(b=>[c,b.trim()]):[]);
const nhan=w=>{const b=['1','2','3'].filter(c=>w.v[c]).map(c=>`HSK ${c} · Bài ${w.v[c]}`);return b[0]||'Mở rộng'};
const nhom=g=>T.tu.filter(w=>hop(w)&&(g.cd?w.cd===g.cd:baiCua(w).some(([c,b])=>c===+g.c&&b===g.b)));
const chonLuot=L=>{const on=tron(L.filter(han)),moi=L.filter(w=>!st.w[w.id]);let a=[...on,...moi];if(!a.length)a=tron(L);return a.slice(0,LUOT)};
/* ---------- trang ---------- */
const khung=(crumb,in_)=>{X.app().innerHTML=`<section class="band vtc"><div class="wrap"><div class="crumb">${crumb}</div>${in_}</div></section>`};
const o_=(L)=>{const t=L.filter(w=>muc(w)>=THUOC).length,d=L.filter(w=>muc(w)>0&&muc(w)<THUOC).length;return{t,d,n:L.length}};
const thanh=k=>`<span class="v-bar" role="img" aria-label="Đã thuộc ${k.t}, đang ôn ${k.d}, trên ${k.n} từ"><i style="width:${k.n?k.t/k.n*100:0}%"></i><u style="width:${k.n?k.d/k.n*100:0}%"></u></span>`;
function chinh(){const n=canOn(),m=capMax(),theo=st.o.theo||'cd';
 let o='';if(theo==='cd')o=[...T.cd].sort((a,b)=>b.mo-a.mo).map(c=>{const L=nhom({cd:c.id}),k=o_(L);if(!c.mo)return `<div class="v-cd khoa"><b>${c.vi}</b><span class="zh">${c.zh}</span><small>Sắp mở</small></div>`;return `<a class="v-cd" href="#van-tu-cac-cd-${c.id}"><b>${c.vi}</b><span class="zh">${c.zh}</span>${thanh(k)}<small>Thuộc ${k.t}/${k.n} từ</small></a>`}).join('');
 else{const B={};T.tu.filter(hop).forEach(w=>baiCua(w).forEach(([c,b])=>{(B[c+'-'+b]=B[c+'-'+b]||[]).push(w)}));o=Object.entries(B).sort(([a],[b])=>{const[p,q]=a.split('-'),[r,s]=b.split('-');return p-r||q-s}).map(([i,L])=>{const[c,b]=i.split('-'),k=o_(L);return `<a class="v-cd" href="#van-tu-cac-bai-${c}-${b}"><b>HSK ${c} · Bài ${b}</b>${thanh(k)}<small>Thuộc ${k.t}/${k.n} từ</small></a>`}).join('')}
 khung('<a href="#">‹ Trang chủ</a>'+(X.staff()?' <a href="#van-tu-cac-lop">Bảng theo dõi lớp</a>':''),`<div class="hp"><img src="h/tong-hop.webp" alt=""><div><h1 class="cal">万词阁</h1><div class="vi">Vạn Từ Các</div><p class="q">Kho từ vựng để ôn mỗi ngày.</p></div></div>
 ${n?`<button type="button" class="v-on" data-v="homnay"><span><b>Hôm nay ôn lại ${n} từ</b>${n>LUOT?`Mỗi lượt ${LUOT} từ`:'Khoảng vài phút'}</span><span class="btn">Ôn ngay</span></button>`:Object.keys(st.w).length?`<div class="v-on xong"><span><b>Hôm nay không có từ nào đến hẹn ôn</b>Em chọn chủ đề bên dưới để học thêm từ mới nhé.</span></div>`:''}
 <div class="v-loc"><div class="v-seg" role="group" aria-label="Cách chọn từ">${[['cd','Theo chủ đề'],['bai','Theo bài']].map(([k,l])=>`<button type="button" data-vtheo="${k}" aria-pressed="${theo===k}">${l}</button>`).join('')}</div>
 <div class="v-seg" role="group" aria-label="Cấp HSK">${[1,2,3].map(c=>`<button type="button" data-vcap="${c}" aria-pressed="${cap().includes(c)}" ${c>m?'disabled title="Em chưa học tới cuốn này"':''}>HSK ${c}</button>`).join('')}</div>
 ${theo==='cd'?`<label class="v-mr"><input type="checkbox" id="vMr" ${st.o.mr?'checked':''}> Thêm từ mở rộng</label>`:''}</div>
 <div class="v-luoi">${o||'<p class="lead">Chưa có từ nào.</p>'}</div>`)}
const TT=w=>{const m=muc(w);return m>=THUOC?['thuoc','Đã thuộc']:m?['dang',han(w)?'Cần ôn':'Đang ôn']:['','Chưa học']};
const tenNhom=g=>g.cd?T.cd.find(c=>c.id===g.cd):{vi:`HSK ${g.c} · Bài ${g.b}`,zh:''};
function trangNhom(g){const L=nhom(g),t=tenNhom(g),k=o_(L),on=L.filter(han).length,moi=L.filter(w=>!st.w[w.id]).length;
 khung('<a href="#van-tu-cac">‹ 万词阁</a>',`<div class="v-dau"><div><h2>${t.vi}</h2><p class="lead">${t.zh?`<span class="zh">${t.zh}</span> · `:''}${cap().map(c=>'HSK '+c).join(', ')}${st.o.mr&&g.cd?', có từ mở rộng':''}</p></div>
 ${L.length?`<button type="button" class="btn" data-v="luot">${on?`Ôn ${Math.min(LUOT,on+moi)} từ`:moi?`Luyện ${Math.min(LUOT,moi)} từ`:'Luyện thêm'}</button>`:''}</div>
 ${thanh(k)}<p class="v-chu"><b>${k.t}</b> đã thuộc · <b>${k.d}</b> đang ôn · <b>${k.n-k.t-k.d}</b> chưa học</p>
 <ul class="v-ds">${L.map(w=>{const[c,l]=TT(w);return `<li data-id="${esc(w.id)}"><div class="v-tu"><span class="zh">${esc(w.h)}</span>${loa(w.a,w.h)}</div><div class="v-ng"><b>${esc(w.p)}</b><span>${esc(w.m)}</span><small>${esc(w.tl)} · ${nhan(w)}</small></div><span class="v-tt ${c}">${l}</span>
 <div class="v-vd"><span class="zh">${esc(w.e)}</span>${loa(w.ea,'câu ví dụ')}<small>${esc(w.ev)}</small></div>${datCau(w)}</li>`}).join('')||'<li>Không có từ nào ở cấp em chọn. Em thử bật “Thêm từ mở rộng” hoặc chọn thêm cấp.</li>'}</ul>`)}
/* đặt câu: AI chấm ngay (functions/api/cham-cau.js). st.c[id]=câu, st.k[id]={v:câu đã chấm,d:đúng 1/0,s:câu sửa,n:nhận xét} */
const kqCau=id=>{const c=st.c[id],k=(st.k||{})[id];if(!c)return '';if(!k||k.v!==c)return '';return k.d?`<p class="ok">✓ Đúng rồi!</p><p>${esc(k.n)}</p>`:`<p class="no">Câu này chưa đúng.</p><p class="v-sua"><small>Sửa lại:</small> <span class="zh">${esc(k.s)}</span></p><p>${esc(k.n)}</p>`};
const datCau=w=>`<form class="v-dat" data-dat="${esc(w.id)}"><input class="zh" lang="zh-CN" autocomplete="off" spellcheck="false" maxlength="60" aria-label="Đặt câu với ${esc(w.h)}" placeholder="Đặt câu của em với ${esc(w.h)}" value="${esc(st.c[w.id]||'')}"><button class="btn ghost" type="submit">Kiểm tra</button><div class="v-cham" aria-live="polite">${kqCau(w.id)}</div></form>`;
const LC={'dang-nhap':'Em đăng nhập lại rồi bấm Kiểm tra nhé.','het-luot':'Hôm nay em đã kiểm tra nhiều câu rồi, mai em thử tiếp nhé.'};
async function chamCau(f,w,v){const o=f.querySelector('.v-cham'),b=f.querySelector('button');if(b.disabled)return;st.c[w.id]=v;luu();if(kqCau(w.id)){o.innerHTML=kqCau(w.id);return}
 b.disabled=true;o.innerHTML='<p>Đang kiểm tra câu của em…</p>';let loi='';const u=UID,hen=new AbortController(),t=setTimeout(()=>hen.abort(),30000);
 try{const s=X.sb&&(await X.sb.auth.getSession()).data.session;if(!s)loi='dang-nhap';else{const r=await fetch('/api/cham-cau',{method:'POST',signal:hen.signal,headers:{'content-type':'application/json',authorization:'Bearer '+s.access_token},body:JSON.stringify({tu:w.h,nghia:w.m,cau:v})}),d=await r.json();
  if(!r.ok||typeof d.dung!=='boolean')loi=d.loi||'ban';else if(UID===u&&st.c[w.id]===v){st.k={...(st.k||{}),[w.id]:{v,d:d.dung?1:0,s:d.sua||'',n:d.nx||''}};luu()}}}catch(e){console.warn(e);loi='ban'}
 clearTimeout(t);b.disabled=false;o.innerHTML=loi?`<p>${LC[loi]||'Chưa kiểm tra được câu này. Câu của em đã được lưu, em bấm Kiểm tra lại sau ít phút nhé.'}</p>`:kqCau(w.id)}
/* ---------- một lượt ---------- */
const nghiaT=w=>w.m.replace(/\([^)]*\)/g,'').split(/[;,]/).map(x=>x.trim().toLowerCase()).filter(Boolean);
const gan=(a,b)=>{const p=nghiaT(a),q=nghiaT(b);return a.h===b.h||p.some(x=>q.some(y=>x===y||x.startsWith(y+' ')||y.startsWith(x+' ')))||a.h.includes(b.h)&&b.h.length>1||b.h.includes(a.h)&&a.h.length>1};
const nhieu=(w,k)=>{const am=x=>x.p.toLowerCase().replace(/\s/g,''),D=tron(T.tu.filter(x=>x.id!==w.id&&(k==='nghe'?am(x)!==am(w):!gan(x,w)))),c=Math.max(...cap());
 D.sort((a,b)=>diem(b)-diem(a));function diem(x){return(x.cd===w.cd?2:0)+(x.tl===w.tl?2:0)+(Object.keys(x.v).some(v=>+v<=c)?1:0)+(k==='nghe'&&x.h.length===w.h.length?2:0)}
 const o=[];for(const x of D){if(o.length===3)break;if(o.some(y=>k==='nghe'?am(x)===am(y):x.m===y.m))continue;o.push(x)}return tron([w,...o])};
function batDau(L,ve,on){if(!L.length)return;const moi=L.filter(w=>!st.w[w.id]),q=(A,k)=>tron(A).map(w=>({w,k}));
 RUN={ve,on,L,Q:[...q(moi,'nghia'),...q(L,'nghe'),...q(L,'viet')],i:0,sai:new Set(),lan:{},con:{},xong:[]};RUN.Q.forEach(x=>{RUN.con[x.w.id]=(RUN.con[x.w.id]||0)+1});RUN.buoc=BUOC.filter(([k])=>RUN.Q.some(x=>x.k===k));RUN.n=RUN.Q.length;cau()}
const thoat=()=>{if(REC){REC.cancel();REC=null}AU&&AU.pause();const v=RUN&&RUN.ve;RUN=null;luu(1);v?trangNhom(v):chinh();scrollTo(0,0)};
const TEN={nghia:'Chọn nghĩa đúng',nghe:'Nghe và chọn chữ',viet:'Viết hoặc nói từ này'},BUOC=[['nghia','Chọn nghĩa'],['nghe','Nghe'],['viet','Viết / nói']];
const viDu=w=>`<div class="v-vd lon"><span class="zh">${esc(w.e)}</span>${loa(w.ea,'câu ví dụ')}<small>${esc(w.ev)}</small></div>`;
function cau(){const R=RUN;if(!R)return;if(R.i>=R.Q.length)return ket();const{w,k}=R.Q[R.i];R.xl=false;R.goi=false;let b='';
 if(k==='nghia')b=`<div class="v-lon zh">${esc(w.h)}</div><div class="v-py">${loa(w.a,w.h)}</div><div class="v-pa">${nhieu(w,k).map(x=>`<button type="button" data-chon="${esc(x.id)}">${esc(x.m)}</button>`).join('')}</div>`;
 if(k==='nghe')b=`<div class="v-py">${loa(w.a,'từ',' v-loa')}</div><div class="v-pa chu">${nhieu(w,k).map(x=>`<button type="button" class="zh" data-chon="${esc(x.id)}">${esc(x.h)}</button>`).join('')}</div>`;
 if(k==='viet')b=`<div class="v-m lon">${esc(w.m)}</div><small class="v-tl">${esc(w.tl)} · ${w.h.length} chữ</small><div class="v-goi" aria-live="polite"><button type="button" class="link" data-v="goi">Gợi ý phiên âm</button></div>
 <form class="v-go" id="vGo"><input class="zh" lang="zh-CN" autocomplete="off" autocorrect="off" spellcheck="false" maxlength="12" aria-label="Gõ chữ Hán" placeholder="Gõ chữ Hán"><button class="btn" type="submit">Kiểm tra</button></form>
 <div class="v-hoac">${X.noi()?`<button type="button" class="btn jade" data-v="noi">🎤 Nói từ này</button>`:''}<button type="button" class="link" data-v="quen">Em không nhớ</button></div>`;
 X.app().innerHTML=`<section class="band vtc"><div class="wrap v-choi"><div class="v-tren"><button type="button" class="link" data-v="thoat">‹ Dừng</button><span class="v-tien"><i style="width:${Math.round(R.i/R.Q.length*100)}%"></i></span><small>${R.i+1}/${R.Q.length}</small></div><ol class="v-buoc">${R.buoc.map(([q,t])=>`<li${q===k?' aria-current="step"':''}>${t}</li>`).join('')}</ol><p class="v-ten">${TEN[k]}</p><div class="v-the">${b}<div class="v-kq" aria-live="polite"></div></div></div></section>`;
 scrollTo(0,0);if(k!=='viet')phat(w.a)}
function dung(loi){const R=RUN,{w,k}=R.Q[R.i];if(R.xl)return;R.xl=true;const kq=$('.v-kq');
 if(!loi){kq.innerHTML=`<p class="ok">✓ Đúng rồi!${k==='viet'?` <span class="zh">${esc(w.h)}</span> ${esc(w.p)}`:''}</p>`;R.con[w.id]--;if(!R.con[w.id]){const ok=!R.sai.has(w.id);chot(w.id,ok);R.xong.push([w,ok])}if(k==='viet')phat(w.a);const i=R.i;setTimeout(()=>{if(RUN===R&&R.i===i){R.i++;cau()}},k==='viet'?1300:750);return}
 R.sai.add(w.id);R.Q.splice(Math.min(R.Q.length,R.i+4),0,{w,k});if(k!=='nghe')phat(w.a);
 kq.innerHTML=`<p class="no">Đáp án: <span class="zh">${esc(w.h)}</span> <b>${esc(w.p)}</b><br>${esc(w.m)}</p>${viDu(w)}<button type="button" class="btn" data-v="tiep">Tiếp</button>`;const t=kq.querySelector('.btn');t.focus();t.scrollIntoView({block:'nearest'})}
function ket(){const R=RUN,d=R.xong.filter(x=>x[1]).length,sai=R.xong.filter(x=>!x[1]),con=R.on?T.tu.filter(han):nhom(R.ve).filter(w=>han(w)||!st.w[w.id]);luu(1);R.i=1e9;
 khung('<a href="#van-tu-cac" data-v="xong">‹ 万词阁</a>',`<div class="v-ket"><img src="m/${d===R.L.length?'toss':'fist'}.webp" alt=""><div><h2>Xong lượt này!</h2><p class="lead">Nhớ ngay <b>${d}/${R.L.length}</b> từ. ${sai.length?'Các từ dưới đây ngày mai em ôn lại nhé.':'Web sẽ nhắc em ôn lại đúng lúc.'}</p>${sai.length?`<p class="v-sai zh">${sai.map(([w])=>`<button type="button" data-vau="${esc(w.a)}">${esc(w.h)}<small>${esc(w.p)}</small></button>`).join('')}</p>`:''}
 <div class="row">${con.length?`<button type="button" class="btn" data-v="nua">Lượt tiếp theo</button>`:''}<button type="button" class="btn ghost" data-v="thoat">Dừng ở đây</button></div></div></div>
 <h3 class="v-h3">Đặt câu với từ vừa ôn</h3><ul class="v-ds">${tron([...R.L].sort((a,b)=>!!st.c[a.id]-!!st.c[b.id]).slice(0,5)).slice(0,3).map(w=>`<li><div class="v-tu"><span class="zh">${esc(w.h)}</span></div><div class="v-ng"><b>${esc(w.p)}</b><span>${esc(w.m)}</span></div>${datCau(w)}</li>`).join('')}</ul>`);scrollTo(0,0)}
const sach=t=>String(t||'').replace(/[^\u4e00-\u9fff]/g,'');
function kiemGo(v){const{w}=RUN.Q[RUN.i],kq=$('.v-kq'),a=sach(v),nh=t=>t.replace(/儿$/,'');if(!a){kq.innerHTML='<p class="nh">Em gõ bằng chữ Hán nhé.</p>';return}
 if(nh(a)===nh(w.h)){dung();return}const x=T.tu.find(z=>z.h===a);if(x&&gan(x,w)&&!(x.h.includes(w.h)||w.h.includes(x.h))){kq.innerHTML='<p class="nh">Từ này cũng gần nghĩa, nhưng ở đây là một từ khác. Em bấm “Gợi ý phiên âm” rồi thử lại nhé.</p>';return}dung(1)}
/* nói: chấm bằng phatam.js; chưa đạt thì cho nói lại, không tính là sai */
const LM={mic:'Em cho phép trang web dùng micro rồi thử lại nhé.',none:'Máy này không có micro, em gõ chữ nhé.',busy:'Micro đang bận, em thử lại nhé.',tai:'Mạng yếu nên chưa chấm được, em thử lại hoặc gõ chữ nhé.'};
const lien=t=>String(t||'').normalize('NFC').toLowerCase().replace(/[\s'’]/g,'');
function noi(b){const P=window.YaoPhatAm,R=RUN,i=R.i,{w}=R.Q[i],bao=h=>{if(RUN===R&&R.i===i&&!R.xl)$('.v-kq').innerHTML=h},het=()=>{if(b.isConnected){b.disabled=false;b.textContent='🎤 Nói lại'}};if(REC){REC.stop();return}
 AU&&AU.pause();REC=P.record({limit:8000,quiet:1.2});b.textContent='● Đang nghe, bấm để dừng';bao('');P.load().catch(()=>{});
 REC.done.then(async v=>{REC=null;if(!v)return;if(!v.voice){het();bao('<p class="nh">Chưa nghe thấy tiếng, em nói to hơn nhé.</p>');return}b.disabled=true;b.textContent='Đang chấm…';
  try{const M=await P.loadMap(DIR+'tu-vung/phat-am.json');await P.load();let r=null,dat=false;
   /* từ 1–2 chữ rất ngắn: thêm khoảng lặng hai đầu rồi chấm lại, lấy lần tốt nhất (thử 77 từ: đọc từ khác không lần nào lọt) */
   for(const n of[0,3200,8000]){const y=new Float32Array(v.x.length+2*n);if(n)for(let k=0;k<y.length;k++)y[k]=(Math.random()-.5)*6e-4;y.set(v.x,n);const q=await P.judge(y,{kind:'say',acc:[w.h]},M);if(!r||q.sc>r.sc)r=q;dat=r.sc>=.6||lien(q.hd)===lien(w.p);if(dat)break}
   if(RUN!==R||R.i!==i||R.xl)return;if(dat)dung();else{het();bao(`<p class="nh">Máy nghe được “${esc(r.hd||'…')}”, chưa khớp. Em nói lại hoặc gõ chữ nhé.</p>`)}}catch(e){het();bao(`<p class="nh">${LM.tai}</p>`)}}).catch(e=>{REC=null;het();bao(`<p class="nh">${LM[P.errMsg(e)]||LM.mic}</p>`)})}
/* ---------- bảng theo dõi lớp (giáo viên) ---------- */
async function lop(){khung('<a href="#van-tu-cac">‹ 万词阁</a>','<h2>Bảng theo dõi lớp</h2><p class="lead">Đang tải…</p>');const h=location.hash;
 try{const me=X.me(),{data:cl,error:e1}=await X.sb.from('classes').select('*').order('code');if(e1)throw e1;const C=(cl||[]).filter(c=>String(c.book||'').startsWith('hsk-')&&c.code!=='GIAOVIEN'&&(me.role==='admin'||c.teacher_id===me.id));
  if(!C.find(c=>c.code===GV.lop))GV.lop=(C[0]||{}).code;let S=[],D={};
  if(GV.lop){const{data:s,error:e2}=await X.sb.from('profiles').select('id,name,role').eq('class_code',GV.lop).order('name');if(e2)throw e2;S=(s||[]).filter(x=>x.role==='student');if(S.length){const{data:p,error:e3}=await X.sb.from('progress_book').select('user_id,data').eq('book','tu-vung').in('user_id',S.map(x=>x.id));if(e3)throw e3;(p||[]).forEach(x=>D[x.user_id]=x.data||{})}}
  if(location.hash!==h)return;const ID=Object.fromEntries(T.tu.map(w=>[w.id,w])),hn=homnay(),sai={};
  const R=S.map(s=>{const d=D[s.id]||{},W=Object.entries(d.w||{}),v=W.map(x=>x[1]),l=v.length?Math.max(...v.map(x=>x[2])):null;W.forEach(([i,x])=>{if(x[4]&&ID[i])(sai[i]=sai[i]||[]).push(s.name)});return{s,t:v.filter(x=>x[0]>=THUOC).length,d:v.filter(x=>x[0]&&x[0]<THUOC).length,q:v.filter(x=>x[1]<=hn).length,l:l==null?null:hn-l,c:Object.entries(d.c||{}).filter(([i,c])=>c&&ID[i]).map(([i,c])=>[i,c,(d.k||{})[i]])}});
  const H=Object.entries(sai).sort((a,b)=>b[1].length-a[1].length).slice(0,12),ngay=n=>n==null?'Chưa ôn':n<=0?'Hôm nay':n===1?'Hôm qua':n+' ngày trước',cau=R.flatMap(r=>r.c.map(([i,c,k])=>[r.s.name,ID[i],c,k&&k.v===c?k:null]));
  khung('<a href="#van-tu-cac">‹ 万词阁</a>',`<h2>Bảng theo dõi lớp</h2>${C.length?`<div class="row" style="margin:8px 0 14px"><select id="vLop" aria-label="Chọn lớp">${C.map(c=>`<option value="${esc(c.code)}" ${c.code===GV.lop?'selected':''}>${esc(c.code)}${c.name?' · '+esc(c.name):''}</option>`).join('')}</select></div>`:'<p class="lead">Chưa có lớp HSK nào.</p>'}
  ${S.length?`<div class="scroll"><table class="vocab tt"><thead><tr><th>Học viên</th><th>Đã thuộc</th><th>Đang ôn</th><th>Đến hẹn chưa ôn</th><th>Ôn gần nhất</th><th>Câu đã đặt</th></tr></thead><tbody>${R.map(r=>`<tr><td>${esc(r.s.name)}</td><td><b>${r.t}</b></td><td>${r.d}</td><td>${r.q}</td><td class="${r.l==null||r.l>=7?'v-lau':''}">${ngay(r.l)}</td><td>${r.c.length}</td></tr>`).join('')}</tbody></table></div>
  <h3 class="v-h3">Từ cả lớp hay sai</h3>${H.length?`<div class="v-hs">${H.map(([i,n])=>`<div title="${esc(n.join(', '))}"><span class="zh">${esc(ID[i].h)}</span><small>${esc(ID[i].p)} · ${n.length} bạn sai</small></div>`).join('')}</div>`:'<p class="lead">Chưa có từ nào.</p>'}
  <h3 class="v-h3">Câu học viên đặt</h3>${cau.length?`<div class="scroll"><table class="vocab tt"><thead><tr><th>Học viên</th><th>Từ</th><th>Câu</th><th>Kết quả</th></tr></thead><tbody>${cau.map(([n,w,c,k])=>`<tr><td>${esc(n)}</td><td class="zh">${esc(w.h)}</td><td class="zh" style="font-size:19px">${esc(c)}</td><td>${!k?'Chưa kiểm tra':k.d?'✓ Đúng':`Sửa: <span class="zh" style="font-size:19px">${esc(k.s)}</span><br><small>${esc(k.n)}</small>`}</td></tr>`).join('')}</tbody></table></div>`:'<p class="lead">Chưa có câu nào.</p>'}`:C.length?'<p class="lead">Lớp này chưa có học viên.</p>':''}`)}
 catch(e){console.warn(e);if(location.hash===h)khung('<a href="#van-tu-cac">‹ 万词阁</a>','<h2>Bảng theo dõi lớp</h2><p class="lead">Chưa tải được dữ liệu lớp. Cô kiểm tra mạng rồi mở lại trang nhé.</p>')}}
/* ---------- điều hướng ---------- */
const doi=h=>{let m;if(m=h.match(/^van-tu-cac-cd-(\d\d)$/))return{cd:m[1]};if(m=h.match(/^van-tu-cac-bai-(\d)-(\d+)$/))return{c:m[1],b:m[2]};return null};
async function open(h){RUN=null;if(!T)khung('','<p class="lead">Đang mở kho từ…</p>');
 try{if(!T){const r=await fetch(DIR+'tu-vung/tu.json',{cache:'no-cache'});if(!r.ok)throw new Error(r.status);T=await r.json()}await mo(X.me())}catch(e){console.warn(e);if(!T){if(location.hash.slice(1)===h)khung('<a href="#">‹ Trang chủ</a>','<p class="lead">Chưa tải được kho từ. Em kiểm tra mạng rồi mở lại nhé.</p>');return}}
 if(location.hash.slice(1)!==h)return;if(h==='van-tu-cac-lop'&&X.staff()&&X.sb)return lop();const g=doi(h);
 if(g&&g.c&&+g.c<=capMax()&&!cap().includes(+g.c))st.o.cap=[...cap(),+g.c];if(g&&(g.c||T.cd.some(c=>c.id===g.cd&&c.mo)))trangNhom(g);else chinh()}
function leave(){if(REC){REC.cancel();REC=null}if(RUN){RUN=null;AU&&AU.pause();luu(1)}}
document.addEventListener('click',e=>{const b=e.target.closest('.vtc button, .vtc [data-v]');if(!b)return;const d=b.dataset;
 if(d.vau){phat(d.vau);return}
 if(d.vtheo){st.o.theo=d.vtheo;luu();chinh();return}
 if(d.vcap){const c=+d.vcap;let a=cap();a=a.includes(c)?a.filter(x=>x!==c):[...a,c].sort();if(!a.length)return;st.o.cap=a;luu();chinh();return}
 if(d.chon&&RUN&&!RUN.xl){const{w}=RUN.Q[RUN.i],ok=d.chon===w.id;X.app().querySelectorAll('[data-chon]').forEach(x=>{if(x.dataset.chon===w.id)x.classList.add('dung');x.disabled=true});if(!ok)b.classList.add('sai');dung(!ok);return}
 switch(d.v){case'homnay':batDau(chonLuot(T.tu.filter(han)),null,1);break;case'luot':{const g=doi(location.hash.slice(1));batDau(chonLuot(nhom(g)),g);break}
  case'nua':{const R=RUN;batDau(chonLuot(R.on?T.tu.filter(han):nhom(R.ve)),R.ve,R.on);break}
  case'tiep':RUN.i++;cau();break;case'thoat':thoat();break;case'xong':RUN=null;if(location.hash==='#van-tu-cac'){e.preventDefault();chinh()}break;
  case'quen':dung(1);break;case'noi':noi(b);break;case'goi':$('.v-goi').innerHTML=`<b>${esc(RUN.Q[RUN.i].w.p)}</b>`;break}});
document.addEventListener('change',e=>{if(e.target.id==='vMr'){st.o.mr=e.target.checked;luu();chinh()}if(e.target.id==='vLop'){GV.lop=e.target.value;lop()}});
document.addEventListener('submit',e=>{const f=e.target;if(f.id==='vGo'){e.preventDefault();if(RUN&&!RUN.xl)kiemGo(f.querySelector('input').value);return}
 if(f.dataset&&f.dataset.dat){e.preventDefault();const id=f.dataset.dat,w=T.tu.find(x=>x.id===id),v=f.querySelector('input').value.trim(),o=f.querySelector('.v-cham');
  if(!v){delete st.c[id];st.c[id]='';luu();o.textContent='';return}if(!v.includes(w.h.replace(/儿$/,''))){o.textContent=`Câu cần có từ ${w.h}.`;return}if(sach(v)===sach(w.e)){o.textContent='Câu này giống câu ví dụ, em thử đặt câu khác nhé.';return}if(sach(v).length<w.h.length+2){o.textContent='Câu hơi ngắn, em viết thêm nhé.';return}chamCau(f,w,v)}});
window.YaoTuVung={init:x=>{X=x},match:h=>/^van-tu-cac(-|$)/.test(h),open,leave,
 /* thẻ ở trang chủ + Cẩm Nang */
 the:()=>{mo(X.me()).then(()=>{const c=document.querySelector('[data-vthe]');if(c)c.innerHTML=tomTat()});return `<a class="card v-cua" href="#van-tu-cac"><span class="lab">万词阁 · Vạn Từ Các</span><span data-vthe>${tomTat()}</span></a>`}};
const tomTat=()=>{const n=canOn(),t=thuoc();return `<span class="big">${n?`Hôm nay ôn lại ${n} từ`:'Ôn từ vựng mỗi ngày'}</span><span>${t?`Em đã thuộc ${t} từ. `:''}Theo chủ đề hoặc theo bài, mỗi lượt ${LUOT} từ.</span>`};
})();
