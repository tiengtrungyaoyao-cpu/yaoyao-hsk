/* 瑶瑶书院 + 瑶瑶仙门 (dùng chung, giữ hai web giống nhau) · Bài test trên lớp sau mỗi 5 bài (cô yêu cầu 28/12/2026)
   Học viên: #test-<cuốn>-<k>[-MÃLỚP] → điền tên + lớp (không cần đăng nhập) → 10 trắc nghiệm + 10 tự luận → nộp → xem điểm, đáp án.
   Cô: #ket-qua-test → mở/đóng bài test cho lớp, mã QR, theo dõi từng bạn đang làm, câu cả lớp hay sai, sửa điểm tự luận, tải bảng điểm.
   Đề có d.v (HSK 1 từ 31/12/2026): chỉ trắc nghiệm, zr/or = phiên âm trên chữ; đề cũ ở test-<k>-cu.json, bài cũ nhận ra nhờ mã câu m1…, t1….
   Đề: content/<cuốn>/test-<k>.json (tools/soan_test_lop.py). Máy chủ: supabase/10-bai-test-lop.sql. */
(function(){
'use strict';
let C=null,D={},R=null,clock=0,syncT=0,retry=0;
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const $=s=>document.querySelector(s),PT=5,LAB='ABCD';
const KIND={nghe:'Nghe',hinh:'Nhìn hình',py:'Phiên âm',nghia:'Nghĩa của từ',dien:'Điền từ',vitri:'Vị trí từ',dap:'Đáp lời',doc:'Đọc hiểu',xep:'Sắp xếp câu',sua:'Sửa câu sai',dich:'Dịch',tl:'Trả lời câu hỏi',doan:'Viết đoạn'};
const rb=(z,t)=>z?z.map(([w,p])=>p?`<ruby>${esc(w)}<rt>${esc(p)}</rt></ruby>`:esc(w)).join(''):esc(t);const opt=(it,i)=>it.or?rb(it.or[i],it.opts[i]):esc(it.opts[i]);
const cuR=r=>Object.keys(r.ans||{}).some(k=>/^[mt]\d/.test(k));
const load=(b,k)=>{const u=`content/${b}/test-${k}.json`;return D[u]||(D[u]=fetch(u,{cache:'no-cache'}).then(r=>{if(!r.ok)throw new Error('x');return r.json()}).catch(e=>{delete D[u];throw e}))};
const items=d=>[...d.mc,...d.tl];
/* ---------- chấm ---------- */
const NUM='零一二三四五六七八九';
const norm=s=>String(s||'').replace(/\d{1,2}(?!\d)/g,m=>{const n=+m;return n<10?NUM[n]:(n<20?'':NUM[Math.floor(n/10)])+'十'+(n%10?NUM[n%10]:'')}).replace(/[她它]/g,'他').replace(/您/g,'你').replace(/[^一-鿿]/g,'');
const lev=(a,b)=>{let p=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const q=[i];for(let j=1;j<=b.length;j++)q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));p=q}return p[b.length]};
const neg=s=>(s.match(/[不没别]/g)||[]).join('');
function score(it,v){if(v==null||v==='')return 0;if(it.opts)return v===it.ans?1:0;const t=norm(v);if(!t)return 0;
 if(it.mo){const h=it.keys.filter(g=>g.some(k=>t.includes(norm(k)))).length/it.keys.length;return Math.min(t.length<(it.k==='doan'?12:4)?.5:1,Math.round(h*4)/4)}
 let b=0;it.acc.forEach(a=>{const m=norm(a);if(m===t){b=1;return}const d=lev(m,t)/Math.max(m.length,t.length);let s=d<=.2?.5:d<=.4?.25:0;if(neg(m)!==neg(t))s=Math.min(s,.25);b=Math.max(b,s)});return b}
const total=(d,ans,chinh)=>Math.round(items(d).reduce((s,it)=>s+(chinh&&chinh[it.id]!=null?+chinh[it.id]:score(it,(ans||{})[it.id])),0)*PT*100)/100;
/* ---------- máy học viên ---------- */
const LK=(b,k)=>`yy-test-${b}-${k}`;const get=(b,k)=>{try{return JSON.parse(localStorage.getItem(LK(b,k))||'null')}catch(e){return null}};
const put=()=>{if(R&&!R.thu)try{localStorage.setItem(LK(R.b,R.k),JSON.stringify(R))}catch(e){}};
const uid=()=>crypto.randomUUID?crypto.randomUUID():'10000000-1000-4000-8000-100000000000'.replace(/[018]/g,c=>(c^crypto.getRandomValues(new Uint8Array(1))[0]&15>>c/4).toString(16));
const rnd=seed=>{let x=0;for(const c of seed)x=(x*31+c.charCodeAt(0))>>>0;return()=>{x=(x*1664525+1013904223)>>>0;return x/4294967296}};
const shuf=(a,r)=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
function plan(d){const r=rnd(R.id),o={};const f=l=>shuf(l.map(it=>it.id),r);const mc=f(d.mc),tl=[...f(d.tl.filter(x=>x.k!=='doan')),...d.tl.filter(x=>x.k==='doan').map(x=>x.id)];
 items(d).filter(it=>it.opts).forEach(it=>{const ix=it.opts.map((_,i)=>i);o[it.id]=it.giu?ix:shuf(ix,r)});return{mc,tl,o}}
const ERR={MA_LOP_SAI:'Mã lớp chưa đúng. Em xem lại mã cô ghi trên bảng nhé.',CHUA_MO:'Cô chưa mở bài test này cho lớp của em. Em đợi cô mở rồi bấm lại nhé.',THIEU_TEN:'Em điền đủ họ và tên nhé.',QUA_NHIEU:'Lớp này đã có quá nhiều bài hôm nay. Em báo cô nhé.'};
const errMsg=e=>{const m=String((e&&(e.message||e.code))||'');for(const k in ERR)if(m.includes(k))return ERR[k];if(/PGRST202|could not find the function|schema cache/i.test(m+((e&&e.code)||'')))return 'Phần lưu bài test chưa được cài trên máy chủ. Em báo cô nhé.';return 'Mạng đang yếu, em thử lại nhé.'};
const wrap=h=>`<section class="band ytest"><div class="wrap">${h}</div></section>`;
const head=(d,s)=>`<div class="yt-h"><span class="cal">测</span><div><h1 class="ser">${esc(d.title)}</h1><p>${s||`${d.mota||'20 câu: 10 trắc nghiệm và 10 tự luận gõ chữ Hán'} · ${d.minutes} phút · 100 điểm`}</p></div></div>`;
const deCua=async r=>{const d=await load(r.b,r.k);return (r.v||1)!==(d.v||1)&&d.cu?load(r.b,r.k+'-cu'):d};
function student(b,k,lop){stop();const root=C.app();root.innerHTML=wrap('<p class="lead">Đang mở bài test…</p>');
 load(b,k).then(d=>{if(!location.hash.startsWith(`#test-${b}-${k}`))return;R=get(b,k);if(R&&(R.v||1)!==(d.v||1)){if(R.sub&&d.cu){if(!R.sent)send(true);const me=R;deCua(me).then(x=>{if(R===me)result(x)});return}R=null}if(R&&R.sub&&!R.sent)send(true);
  if(!R||(R.sub&&R.xong)){R=null;return gate(d,b,k,lop)}R.sub?result(d):paper(d)}).catch(()=>{root.innerHTML=wrap('<p class="lead">Chưa mở được bài test. Em kiểm tra mạng rồi tải lại trang nhé.</p>')})}
function gate(d,b,k,lop){const me=C.me(),staff=C.staff(),old=(()=>{try{return JSON.parse(localStorage.getItem('yy-test-ten')||'{}')}catch(e){return{}}})();
 C.app().innerHTML=wrap(head(d)+`<form id="ktGate" class="yt-gate"><label>Họ và tên<input id="ktTen" maxlength="40" autocomplete="name" required value="${esc(!staff&&me&&me.name||old.ten||'')}"></label>
  <label>Mã lớp<input id="ktLop" maxlength="20" required autocapitalize="characters" value="${esc((lop||(!staff&&me&&me.class_code)||old.lop||'').toUpperCase())}" placeholder="Ví dụ HY01-K01"></label>
  <button class="btn" type="submit">Bắt đầu làm bài</button><p id="ktMsg" role="alert"></p>
  <ul><li>Câu hỏi của mỗi bạn được xáo thứ tự khác nhau.</li><li>Bài tự lưu khi em làm. Hết giờ bài tự nộp.</li><li>Máy ghi lại mỗi lần em rời khỏi trang làm bài.</li>${d.tl.some(x=>!x.opts)?'<li>Phần tự luận gõ bằng bàn phím tiếng Trung.</li>':'<li>Mỗi câu chọn một đáp án, không cần gõ chữ Hán.</li>'}</ul>
  ${staff?'<a class="btn" href="#ket-qua-test" style="text-align:center">Mở bài test cho lớp, xem kết quả</a><button class="btn ghost" type="button" id="ktThu">Cô xem thử (không lưu)</button>':''}</form>`);
 const ma={};const begin=(o)=>{R=Object.assign({b,k,v:d.v||1,ans:{},out:0,start:Date.now()},o);put();paper(d);scrollTo(0,0)};
 $('#ktGate').onsubmit=async e=>{e.preventDefault();const ten=$('#ktTen').value.trim(),l=$('#ktLop').value.trim().toUpperCase(),bt=$('#ktGate .btn'),mk=ten.toLowerCase()+'|'+l,id=ma[mk]||(ma[mk]=uid());if(!C.sb){$('#ktMsg').textContent='Chưa nối được máy chủ. Em tải lại trang nhé.';return}
  bt.disabled=true;$('#ktMsg').textContent='';const{error}=await C.sb.rpc('yy_test_vao',{p_id:id,p_book:b,p_test:k,p_name:ten,p_class:l}).then(r=>r,x=>({error:x}));bt.disabled=false;
  if(error&&!String(error.message||'').includes('DA_CO')){$('#ktMsg').textContent=errMsg(error);return}try{localStorage.setItem('yy-test-ten',JSON.stringify({ten,lop:l}))}catch(x){}try{begin({id,ten,lop:l})}catch(x){$('#ktMsg').textContent='Trang đang mở là bản cũ. Em tải lại trang rồi bấm Bắt đầu nhé.'}};
 const t=$('#ktThu');if(t)t.onclick=()=>begin({id:uid(),ten:'Xem thử',lop:'',thu:1})}
const ask=it=>`<p class="yt-q">${esc(it.q)}</p>${it.au?`<button type="button" class="abtn" data-yt-au="${esc(it.au)}">▶ Nghe</button>`:''}${it.img?`<img class="yt-img" src="content/${R?R.b:''}/${esc(it.img)}" alt="Hình câu hỏi">`:''}${it.vi?`<p class="yt-vi">${esc(it.vi)}</p>`:''}${it.zh?`<p class="${/[一-鿿]/.test(it.zh)?'zh':'py'} yt-zh">${rb(it.zr,it.zh).replace('___','<span class="blank">&nbsp;</span>')}</p>`:''}`;
const mins=ms=>{const t=Math.max(0,Math.ceil(ms/1000));return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};
const doneN=d=>items(d).filter(it=>{const v=R.ans[it.id];return v!=null&&v!==''}).length;
function paper(d){stop();const P=plan(d),by={};items(d).forEach(x=>by[x.id]=x);const end=R.start+d.minutes*60000;if(!R.thu&&Date.now()>=end)return submit(d,true);
 const one=(id,n)=>{const it=by[id],v=R.ans[id];return `<div class="q yt-c" id="yt-${id}"><div class="qh"><span class="qn">${n}</span><small>${KIND[it.k]}</small></div>${ask(it)}${it.opts?`<div class="yt-o${it.opts.some(o=>o.length>(it.or?5:9))?' dai':''}">${P.o[id].map((oi,j)=>`<button type="button" class="opt${v===oi?' sel':''}" aria-pressed="${v===oi}" data-yt-pick="${id}|${oi}">${it.giu?'':`<b>${LAB[j]}</b> `}<span class="${/[一-鿿]/.test(it.opts[oi])?'zh':''}">${opt(it,oi)}</span></button>`).join('')}</div>`:`<textarea class="zh" rows="${it.k==='doan'?4:2}" maxlength="300" data-yt-tx="${id}" lang="zh-CN" autocomplete="off" autocorrect="off" spellcheck="false" aria-label="Trả lời câu ${n}" placeholder="Gõ chữ Hán ở đây">${esc(v||'')}</textarea>`}</div>`};
 C.app().innerHTML=wrap(head(d,`${esc(R.ten)}${R.lop?' · Lớp '+esc(R.lop):''}`)+`<div class="yt-bar"><span>⏳ <b id="ktClock">${mins(end-Date.now())}</b></span><span id="ktN">${doneN(d)}/20 câu</span><span id="ktS" aria-live="polite"></span></div>
  <div class="part"><h3>${d.phan?d.phan[0]:'Phần 1 · Trắc nghiệm'}</h3>${P.mc.map((x,i)=>one(x,i+1)).join('')}</div><div class="part"><h3>${d.phan?d.phan[1]:'Phần 2 · Tự luận'}</h3>${d.phan?'':'<p class="yt-nt">Gõ bằng chữ Hán, không cần dấu câu.</p>'}${P.tl.map((x,i)=>one(x,i+11)).join('')}</div>
  <div class="submitbar"><span id="ktN2">Đã làm ${doneN(d)}/20 câu</span><button class="btn" type="button" id="ktNop">Nộp bài</button></div>`);
 const root=C.app().querySelector('.ytest');const upd=()=>{const n=doneN(d);$('#ktN').textContent=n+'/20 câu';$('#ktN2').textContent=`Đã làm ${n}/20 câu`;put();soon(d)};
 root.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.ytAu)return nghe(b);if(b.id==='ktNop'){const m=20-doneN(d);if(confirm(m?`Còn ${m} câu chưa làm. Em vẫn nộp bài chứ?`:'Em nộp bài nhé? Nộp rồi thì không sửa được nữa.'))submit(d);return}
  if(b.dataset.ytPick){const[id,v]=b.dataset.ytPick.split('|');R.ans[id]=+v;b.parentNode.querySelectorAll('.opt').forEach(x=>{const on=x===b;x.classList.toggle('sel',on);x.setAttribute('aria-pressed',on)});upd()}};
 root.oninput=e=>{const id=e.target.dataset.ytTx;if(id){R.ans[id]=e.target.value;upd()}};
 clock=setInterval(()=>{const c=$('#ktClock');if(!c){stop();return}const l=end-Date.now();c.textContent=mins(l);c.classList.toggle('gap',l<180000);if(l<=0&&!R.thu)submit(d,true)},1000)}
document.addEventListener('visibilitychange',()=>{if(document.hidden&&R&&!R.sub&&$('#ktClock')){R.out=(R.out||0)+1;put();clearTimeout(syncT);send(false)}});
let AU=null;function nghe(b){try{if(AU)AU.pause();AU=new Audio(`content/${b.dataset.b||(R&&R.b)}/${b.dataset.ytAu}`);b.classList.add('on');AU.onended=AU.onpause=()=>b.classList.remove('on');AU.play()}catch(e){}}
const soon=()=>{if(R.thu)return;clearTimeout(syncT);syncT=setTimeout(()=>send(false),2500)};
const pay=()=>Object.assign({},R.ans,{_ra:R.out||0});
async function send(nop){if(!R||R.thu||!C.sb)return;const me=R,s=$('#ktS');const d=await deCua(R);const{data,error}=await C.sb.rpc('yy_test_luu',{p_id:me.id,p_ans:Object.assign({},me.ans,{_ra:me.out||0}),p_score:total(d,me.ans),p_nop:!!nop}).then(r=>r,x=>({error:x}));
 if(error){if(s)s.textContent='Chưa lưu được, máy sẽ thử lại';if(nop){clearTimeout(retry);retry=setTimeout(()=>send(true),5000)}else{clearTimeout(syncT);syncT=setTimeout(()=>send(false),6000)}return}
 if(s)s.textContent='Đã lưu';if(nop){me.sent=1;try{localStorage.setItem(LK(me.b,me.k),JSON.stringify(me))}catch(e){}const m=$('#ktGui');if(m){m.textContent='Bài đã gửi tới cô.';m.className='ok'}}}
function submit(d,auto){stop();R.sub=1;R.subAt=Date.now();put();clearTimeout(syncT);result(d);scrollTo(0,0);send(true);if(auto)C.toast('Hết giờ, bài đã tự nộp.')}
const khen=s=>s>=90?'Xuất sắc! 太棒了！':s>=75?'Tốt lắm! 很好！':s>=50?'Đạt. Em ôn thêm các câu sai nhé.':'Em ôn lại 5 bài này rồi nhờ cô cho làm lại nhé. 加油！';
const ansOf=it=>it.opts?(it.giu?'':'')+it.opts[it.ans]:it.acc[0];
const rev=(it,n,v,sc,edit)=>`<div class="q yt-c ${sc>=1?'dung':sc>0?'gan':'sai'}"><div class="qh"><span class="qn">${n}</span><small>${KIND[it.k]}</small><b class="yt-d">${+(sc*PT).toFixed(2)}/${PT}</b></div>${ask(it)}<p>Trả lời: <span class="zh yt-tl">${v==null||v===''?'<i>bỏ trống</i>':it.opts?opt(it,v):esc(v)}</span></p>${sc<1||it.mo?`<p>${it.mo?'Bài mẫu':'Đáp án'}: <span class="zh yt-da">${it.opts?opt(it,it.ans):esc(ansOf(it))}</span></p>`:''}${it.loi?`<p class="yt-nt">Lời nghe: <span class="zh">${it.loi.map(l=>(l[0]?l[0]+'：':'')+esc(l[1])).join(' ')}</span></p>`:''}${it.ex?`<p class="yt-nt">${esc(it.ex)}</p>`:''}${edit||''}</div>`;
const coChua=t=>t?`<p class="yt-cc"><b>Cô chữa:</b> ${esc(t).replace(/\n/g,'<br>')}</p>`:'';
const diem=(it,v,ch)=>ch&&ch[it.id]!=null?+ch[it.id]:score(it,v);
async function xemChua(d){if(!R||R.thu||!R.sent||!C.sb)return;const me=R;const{data,error}=await C.sb.rpc('yy_test_xem',{p_id:me.id}).then(r=>r,x=>({error:x}));if(error||!data||R!==me||!$('.yt-kq'))return;
 if(JSON.stringify(data)!==JSON.stringify(me.ch||{})){me.ch=data;put();result(d,1)}}
function result(d,lai){const ch=R.ch||{},cc=ch._c||{},s=total(d,R.ans,ch),mc=d.mc.filter(it=>score(it,R.ans[it.id])===1).length;if(!lai)setTimeout(()=>xemChua(d),R.sent?0:4000);
 C.app().innerHTML=wrap(head(d,`${esc(R.ten)}${R.lop?' · Lớp '+esc(R.lop):''}`)+`<div class="yt-kq"><b class="cal">${String(s).replace('.',',')}</b><div><strong>${khen(s)}</strong><p>${d.ten?`${d.ten[0]}: đúng ${mc}/10 · ${d.ten[1]}: đúng ${d.tl.filter(it=>score(it,R.ans[it.id])===1).length}/10`:`Trắc nghiệm đúng ${mc}/10 · Tự luận ${String(+(d.tl.reduce((a,it)=>a+diem(it,R.ans[it.id],ch),0)*PT).toFixed(2)).replace('.',',')}/50 điểm`}</p><p id="ktGui" class="${R.sent?'ok':'cho'}">${R.thu?'Bài xem thử, không lưu.':R.sent?'Bài đã gửi tới cô.':'Đang gửi bài tới cô, em đừng đóng trang…'}</p>${d.tl.some(x=>!x.opts)?'<small>Câu tự luận máy chấm trước, cô có thể sửa điểm sau.</small>':''}</div></div>
  ${Object.keys(cc).length?`<div class="note">Cô đã chữa ${Object.keys(cc).length} câu cho em. Em xem dòng “Cô chữa” ở từng câu bên dưới nhé.</div>`:''}<div class="part"><h3>Xem lại bài</h3>${items(d).map((it,i)=>rev(it,i+1,R.ans[it.id],diem(it,R.ans[it.id],ch),coChua(cc[it.id]))).join('')}</div><button class="btn ghost" type="button" id="ktMoi">Làm lại từ đầu</button>`);
 C.app().querySelector('.ytest').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.ytAu)nghe(b);if(b.id==='ktMoi'){if(!R.sent&&!R.thu){C.toast('Bài đang gửi, em đợi một chút nhé.');return}const{b:bb,k,lop}=R;try{localStorage.removeItem(LK(bb,k))}catch(x){}R=null;student(bb,k,lop)}}}
function stop(){clearInterval(clock);clock=0;clearInterval(poll);poll=0}

/* ---------- trang của cô ---------- */
let poll=0,G={cls:null,L:null,t:null,rows:[],mo:false,xem:null,qr:false,err:''};
async function board(){stop();const root=C.app();if(!C.staff()){root.innerHTML=wrap('<p class="lead">Trang này dành cho giáo viên.</p>');return}
 if(!G.L){root.innerHTML=wrap('<p class="lead">Đang tải…</p>');const{data}=await C.sb.from('classes').select('code,name,book,teacher_id').order('code');const me=C.me();G.L=(data||[]).filter(c=>c.code!=='GIAOVIEN'&&C.books.includes(c.book)&&(me.role==='admin'||c.teacher_id===me.id));
  G.T=[];for(const b of C.books){const ix=await fetch(`content/${b}/index.json`,{cache:'no-cache'}).then(r=>r.json()).catch(()=>({}));(ix.tests||[]).forEach(t=>G.T.push({b,...t}))}
  let s={};try{s=JSON.parse(localStorage.getItem('yy-test-gv')||'{}')}catch(e){}G.cls=G.L.some(c=>c.code===s.cls)?s.cls:(G.L[0]||{}).code;pickT(s.t)}
 if(!location.hash.startsWith('#ket-qua-test'))return;await pull();draw();poll=setInterval(async()=>{if(!location.hash.startsWith('#ket-qua-test')){stop();return}if(document.hidden||(G.xem&&document.activeElement&&/SELECT|TEXTAREA/.test(document.activeElement.tagName)))return;const y=JSON.stringify([G.rows,(G.tr||[]).length])+G.err;await pull();if(y!==JSON.stringify([G.rows,(G.tr||[]).length])+G.err)draw()},4000)}
const ofB=()=>{const c=G.L.find(x=>x.code===G.cls);return c?G.T.filter(t=>t.b===c.book):[]};
const pickT=w=>{const L=ofB();G.t=(L.find(t=>t.b+'-'+t.k===w)||L[0]||null)};
const nAns=r=>Object.keys(r.ans||{}).filter(k=>k!=='_ra'&&r.ans[k]!=null&&r.ans[k]!=='').length;
/* lượt trống: chưa trả lời câu nào, chưa nộp, và bạn đó đã có lượt MỚI HƠN, hoặc bỏ quá 30 phút (lượt mới nhất của mỗi bạn luôn giữ) */
const trong=(r,L)=>!r.submitted_at&&!nAns(r)&&(Date.now()-new Date(r.started_at)>18e5||L.some(x=>x!==r&&x.name.trim().toLowerCase()===r.name.trim().toLowerCase()&&new Date(x.started_at)>new Date(r.started_at)));
/* câu gõ chữ máy chấm chưa trọn điểm hoặc câu mở, cô chưa quyết điểm */
const canCham=(r,it)=>!!r.submitted_at&&!it.opts&&(r.chinh||{})[it.id]==null&&(r.ans||{})[it.id]!=null&&(r.ans||{})[it.id]!==''&&(it.mo||score(it,r.ans[it.id])<1);
async function pull(){if(!G.cls||!G.t)return;const q={class_code:G.cls,book:G.t.b,test:G.t.k};G.d=await load(G.t.b,G.t.k);const moi=G.d;if(!moi.cu)G.cu=0;else if(G.cu)G.d=await load(G.t.b,G.t.k+'-cu');
 const[a,b]=await Promise.all([C.sb.from('yy_test_mo').select('mo').match(q).maybeSingle(),C.sb.from('yy_test_bai').select('*').match(q).order('started_at')]).catch(e=>[{error:e},{error:e}]);
 G.err=a.error||b.error?(/PGRST205|does not exist|schema cache/i.test(JSON.stringify(a.error||b.error))?'sql':'net'):'';if(G.err)return;G.mo=!!(a.data&&a.data.mo);const all=b.data||[];G.nCu=moi.cu?all.filter(cuR).length:0;if(!G.nCu&&G.cu){G.cu=0;G.d=moi}G.rows=moi.cu?all.filter(r=>cuR(r)===!!G.cu):all;const L=G.rows;G.tr=L.filter(r=>trong(r,L));G.rows=L.filter(r=>!G.tr.includes(r))}
const url=()=>`${location.origin}${location.pathname}#test-${G.t.b}-${G.t.k}-${G.cls}`;
const qrSVG=t=>{try{const q=qrcode(0,'M');q.addData(t);q.make();return q.createSvgTag({cellSize:6,margin:12,scalable:true})}catch(e){return ''}};
function draw(){const root=C.app(),c=G.L.find(x=>x.code===G.cls),d=G.d;const y=scrollY;
 const pickers=`<div class="yt-pk"><label>Lớp<select id="ktCls">${G.L.map(x=>`<option value="${esc(x.code)}"${x.code===G.cls?' selected':''}>${esc(x.code)}${x.name?' · '+esc(x.name):''}</option>`).join('')}</select></label><label>Bài test<select id="ktT">${ofB().map(t=>`<option value="${t.b}-${t.k}"${G.t&&t.b===G.t.b&&t.k===G.t.k?' selected':''}>Bài test ${t.k} · Bài ${t.tu}–${t.den}</option>`).join('')}</select></label></div>`;
 let h=`<div class="crumb"><a href="#giao-vien">‹ Trang giáo viên</a></div><h2><span class="cal">测</span>Bài test trên lớp</h2>`;
 if(!G.L.length)h+='<p class="lead">Chưa có lớp nào. Cô tạo lớp ở Trang giáo viên trước nhé.</p>';
 else if(!G.t)h+=pickers+'<p class="lead">Cuốn của lớp này chưa có bài test.</p>';
 else if(G.err==='sql')h+=pickers+'<div class="note">Cần cài phần lưu bài test trên máy chủ: cô mở Supabase, vào SQL Editor, dán nội dung tệp <b>10-bai-test-lop.sql</b> rồi bấm Run. Chỉ làm một lần.</div>';
 else{const N=20,IT=items(d),A=G.rows.map(r=>{const an=r.ans||{},sc=IT.map(it=>{const v=an[it.id];return r.chinh&&r.chinh[it.id]!=null?+r.chinh[it.id]:(v==null||v===''?null:score(it,v))});return{r,sc,n:IT.filter(it=>an[it.id]!=null&&an[it.id]!=='').length,t:total(d,an,r.chinh)}}),dn=A.filter(x=>x.r.submitted_at);
  const seen={};A.forEach(x=>{const k=x.r.name.toLowerCase();x.lan=seen[k]=(seen[k]||0)+1});
  const pc=IT.map((_,i)=>{const v=dn.map(x=>x.sc[i]||0);return v.length?Math.round(v.reduce((a,b)=>a+b,0)/v.length*100):null});
  h+=pickers+`<div class="yt-mo ${G.mo?'on':''}"><div><b>${G.mo?'Đang mở cho lớp '+esc(G.cls):'Đang đóng'}</b><span>${G.mo?'Học viên quét mã hoặc mở đường dẫn, điền tên rồi làm bài.':'Học viên chưa vào làm được. Cô bấm Mở khi bắt đầu kiểm tra.'}</span></div><button class="btn${G.mo?' ghost':''}" type="button" data-g="mo">${G.mo?'Đóng bài test':'Mở bài test'}</button><button class="btn jade" type="button" data-g="qr">${G.qr?'Ẩn mã QR':'Hiện mã QR'}</button><button class="btn ghost" type="button" data-g="link">Chép đường dẫn</button><a class="btn ghost" href="#test-${G.t.b}-${G.t.k}">Xem đề</a>${G.nCu?`<button class="btn ghost" type="button" data-g="cu">${G.cu?'Về đề mới':`Kết quả đề cũ (${G.nCu} bài)`}</button>`:''}</div>${G.cu?'<div class="note">Đang xem bài lớp đã làm theo đề cũ (có phần gõ chữ).</div>':''}
  ${G.qr?`<div class="yt-qr">${qrSVG(url())}<div><b>Quét mã để làm bài test</b><p>Hoặc mở <span class="yt-u">${esc(location.host)}</span>, bấm ô <b>Bài test ${G.t.k}</b> trong danh sách bài.</p><p>Mã lớp: <b class="yt-ma">${esc(G.cls)}</b></p></div></div>`:''}`;
  if(G.tr&&G.tr.length)h+=`<div class="note yt-tr">Đang ẩn ${G.tr.length} lượt trống (bấm Bắt đầu nhưng chưa trả lời câu nào). <button class="btn ghost" type="button" data-g="xoatrong">Xoá các lượt trống</button></div>`;
  if(!A.length)h+='<p class="lead">Chưa có bạn nào vào làm. Bảng này tự cập nhật khi học viên bắt đầu.</p>';
  else{const avg=dn.length?Math.round(dn.reduce((a,x)=>a+x.t,0)/dn.length*10)/10:null,yeu=dn.filter(x=>x.t<60),gioi=dn.filter(x=>x.t>=85),sai=pc.map((p,i)=>[p,i]).filter(x=>x[0]!=null&&x[0]<60).sort((a,b)=>a[0]-b[0]).slice(0,6);
   h+=`<div class="yt-st"><div><b>${dn.length}/${A.length}</b>đã nộp</div><div><b>${avg==null?'–':avg}</b>điểm trung bình</div><div><b>${yeu.length}</b>dưới 60 điểm</div><div><b>${gioi.length}</b>từ 85 điểm</div></div>
   <div class="scroll"><table class="yt-b"><thead><tr><th>Học viên</th><th>Điểm</th>${IT.map((it,i)=>`<th title="${esc(KIND[it.k])}">${i+1}</th>`).join('')}<th>Rời trang</th></tr></thead><tbody>
   ${dn.length?`<tr class="ca"><td>Cả lớp đúng</td><td></td>${pc.map(p=>`<td class="${p>=80?'d':p>=50?'g':'s'}">${p}</td>`).join('')}<td></td></tr>`:''}
   ${A.map(x=>`<tr><td><button type="button" class="link" data-xem="${x.r.id}">${esc(x.r.name)}</button>${x.lan>1?` <small>lần ${x.lan}</small>`:''}</td><td><b>${x.r.submitted_at?x.t+(k=>k?` <small class="yt-cx">cần chấm ${k}</small>`:'')(IT.filter(it=>canCham(x.r,it)).length):`<small>đang làm ${x.n}/${N}</small>`}</b></td>${x.sc.map(s=>`<td class="${s==null?(x.r.submitted_at?'s':'t'):s>=1?'d':s>0?'g':'s'}">${s==null?(x.r.submitted_at?'–':''):s>=1?'✓':s>0?'½':'✗'}</td>`).join('')}<td>${(x.r.ans||{})._ra||''}</td></tr>`).join('')}</tbody></table></div>
   <p class="yt-nt">✓ đúng · ½ đúng một phần · ✗ sai · số ở dòng Cả lớp là phần trăm. Bấm tên để chấm lại và chữa bài.</p>
   ${dn.length?`<div class="yt-2"><div class="tpanel"><h3 class="ser">Câu cả lớp hay sai, cần chữa trên bảng</h3>${sai.length?`<ol>${sai.map(([p,i])=>`<li><b>Câu ${i+1}</b> · đúng ${p}% · ${KIND[IT[i].k]}: <span class="${IT[i].vi?'':'zh'}">${esc(IT[i].vi||(IT[i].loi?IT[i].loi.map(l=>l[1]).join(' '):IT[i].zh)||IT[i].q)}</span> → <span class="zh">${esc(ansOf(IT[i]))}</span></li>`).join('')}</ol>`:'<p>Không có câu nào dưới 60%.</p>'}</div>
   <div class="tpanel"><h3 class="ser">Cần kèm thêm (dưới 60 điểm)</h3><p>${yeu.length?yeu.map(x=>`${esc(x.r.name)} (${x.t})`).join(', '):'Không có bạn nào.'}</p><h3 class="ser">Nắm chắc (từ 85 điểm)</h3><p>${gioi.length?gioi.map(x=>`${esc(x.r.name)} (${x.t})`).join(', '):'Chưa có bạn nào.'}</p></div></div><button class="btn ghost" type="button" data-g="csv">Tải bảng điểm (Excel)</button>`:''}`;
   const X=A.find(x=>x.r.id===G.xem);if(X){R={b:G.t.b};const cc=(X.r.chinh||{})._c||{},ct=IT.map((it,i)=>({it,i,n:canCham(X.r,it)})),loc=G.loc||'chua',L=ct.filter(o=>loc==='het'||o.n||(X.sc[o.i]||0)<1||cc[o.it.id]),nc=ct.filter(o=>o.n).length;
    h+=`<div class="part yt-x" id="ktX"><h3>${esc(X.r.name)} · ${X.t} điểm</h3><p>${!X.r.submitted_at?'Bạn này đang làm bài, cô chờ nộp rồi hãy chấm.':nc?`Còn <b>${nc} câu cần cô chấm lại</b> (đánh dấu vàng).`:'Không còn câu nào chờ cô chấm lại.'}</p>
    <div class="row"><button class="btn${loc==='chua'?'':' ghost'}" type="button" data-g="loc-chua">Câu cần chữa (${ct.filter(o=>o.n||(X.sc[o.i]||0)<1||cc[o.it.id]).length})</button><button class="btn${loc==='het'?'':' ghost'}" type="button" data-g="loc-het">Cả bài (${IT.length})</button><button class="btn ghost" type="button" data-g="chep">Chép bài chữa để gửi</button><button class="btn ghost" type="button" data-g="dong">Đóng bài này</button><button class="btn ghost" type="button" data-g="xoa">Xoá bài này</button></div>
    ${L.length?L.map(({it,i,n})=>rev(it,i+1,(X.r.ans||{})[it.id],X.sc[i]||0,X.r.submitted_at?`<div class="yt-ch${n?' can':''}"><div class="row"><label class="yt-sd">${n?'Cần cô chấm lại':'Điểm'} <select data-ch="${it.id}">${[0,1.25,2.5,3.75,5].map(p=>`<option value="${p/PT}"${Math.abs((X.sc[i]||0)*PT-p)<.01?' selected':''}>${String(p).replace('.',',')}</option>`).join('')}</select></label>${n?`<button class="btn ghost" type="button" data-giu="${it.id}">Giữ điểm này</button>`:''}</div><label class="yt-lc">Cô chữa <textarea rows="2" maxlength="600" data-cc="${it.id}" placeholder="Câu đúng, chỗ sai, lời dặn…">${esc(cc[it.id]||'')}</textarea></label><small data-luu="${it.id}" role="status"></small></div>`:'')).join(''):'<p>Bạn này làm đúng hết.</p>'}</div>`;R=null}}}
 root.innerHTML=wrap(h);scrollTo(0,y);const w=root.querySelector('.ytest');
 const sv=()=>{try{localStorage.setItem('yy-test-gv',JSON.stringify({cls:G.cls,t:G.t&&G.t.b+'-'+G.t.k}))}catch(e){}G.xem=null;G.cu=0;G.rows=[];pull().then(draw)};
 const a=$('#ktCls'),b=$('#ktT');if(a)a.onchange=()=>{G.cls=a.value;pickT();sv()};if(b)b.onchange=()=>{pickT(b.value);sv()};
 w.onclick=async e=>{const t=e.target.closest('button');if(!t)return;if(t.dataset.ytAu){t.dataset.b=G.t.b;nghe(t);return}if(t.dataset.xem){G.xem=t.dataset.xem;draw();const x=$('#ktX');x&&x.scrollIntoView({behavior:'smooth'});return}
  const g=t.dataset.g;if(g==='mo'){t.disabled=true;const{error}=await C.sb.from('yy_test_mo').upsert({class_code:G.cls,book:G.t.b,test:G.t.k,mo:!G.mo,updated_at:new Date().toISOString()});if(error)C.toast('Chưa đổi được, cô thử lại nhé.');else if(!G.mo)G.qr=true;else G.qr=false;await pull();draw()}
  if(g==='xoatrong'){const ds=G.tr.map(r=>r.id);if(ds.length&&confirm(`Xoá ${ds.length} lượt trống? Các bài đã có câu trả lời vẫn giữ nguyên.`)){t.disabled=true;const{error}=await C.sb.from('yy_test_bai').delete().in('id',ds).is('submitted_at',null);C.toast(error?'Chưa xoá được, cô thử lại nhé.':'Đã xoá các lượt trống.');await pull();draw()}}if(g==='cu'){G.cu=G.cu?0:1;G.xem=null;await pull();draw()}if(g==='qr'){G.qr=!G.qr;draw()}if(g==='link'){navigator.clipboard.writeText(url()).then(()=>C.toast('Đã chép đường dẫn, cô dán vào nhóm lớp nhé.')).catch(()=>prompt('Đường dẫn:',url()))}
  if(t.dataset.giu){const X=G.rows.find(x=>x.id===G.xem),it=items(G.d).find(x=>x.id===t.dataset.giu);t.disabled=true;if(await luu(X,{[it.id]:score(it,(X.ans||{})[it.id])}))draw();return}
  if(g==='loc-chua'||g==='loc-het'){G.loc=g.slice(4);draw()}if(g==='chep')chepChua();
  if(g==='dong'){G.xem=null;draw()}if(g==='xoa'){const r=G.rows.find(x=>x.id===G.xem);if(r&&confirm(`Xoá bài của ${r.name}? Xoá rồi không lấy lại được.`)){const{error}=await C.sb.from('yy_test_bai').delete().eq('id',r.id);if(error)C.toast('Chưa xoá được.');G.xem=null;await pull();draw()}}
  if(g==='csv')csv()};
 w.onchange=async e=>{const r=G.rows.find(x=>x.id===G.xem),{ch,cc}=e.target.dataset;if(!r)return;
  if(ch){if(await luu(r,{[ch]:+e.target.value})){draw();C.toast('Đã lưu điểm.')}}
  if(cc){const c={...((r.chinh||{})._c||{})},v=e.target.value.trim();if(v)c[cc]=v;else delete c[cc];const ok=await luu(r,{_c:c}),o=root.querySelector(`[data-luu="${cc}"]`);if(o)o.textContent=ok?'Đã lưu lời chữa.':''}}}
async function luu(r,doi){const cu=r.chinh,ch=r.chinh={...(cu||{}),...doi};const{error}=await C.sb.from('yy_test_bai').update({chinh:ch}).eq('id',r.id);if(error){if(r.chinh===ch)r.chinh=cu;C.toast('Chưa lưu được, cô thử lại nhé.');return false}return true}
function chepChua(){const r=G.rows.find(x=>x.id===G.xem);if(!r)return;const cc=(r.chinh||{})._c||{},n=v=>String(+(v*PT).toFixed(2)).replace('.',','),L=[`${r.name} · Bài test ${G.t.k} · ${String(total(G.d,r.ans,r.chinh)).replace('.',',')} điểm`];
 items(G.d).forEach((it,i)=>{const v=(r.ans||{})[it.id],sc=diem(it,v,r.chinh);if(sc>=1&&!cc[it.id])return;const de=it.vi||it.zh||(it.loi||[]).map(l=>l[1]).join(' ');
  L.push('',`Câu ${i+1} (${n(sc)}/${PT}): ${it.q}${de?' '+de:''}`,`Em trả lời: ${v==null||v===''?'bỏ trống':it.opts?it.opts[v]:v}`,`${it.mo?'Bài mẫu':'Đáp án'}: ${ansOf(it)}`);if(cc[it.id])L.push('Cô chữa: '+cc[it.id])});
 const T=L.join('\n');navigator.clipboard.writeText(T).then(()=>C.toast('Đã chép, cô dán vào Zalo gửi em nhé.')).catch(()=>prompt('Bài chữa:',T))}
function csv(){const IT=items(G.d),q=v=>'"'+String(v==null?'':v).replace(/"/g,'""').replace(/^([=+\-@])/,"'$1")+'"',n=v=>String(v).replace('.',',');const L=[['Họ tên','Lớp','Điểm','Nộp lúc','Rời trang',...IT.map((_,i)=>'Câu '+(i+1))].map(q).join(';')];
 G.rows.forEach(r=>L.push([q(r.name),q(r.class_code),r.submitted_at?n(total(G.d,r.ans,r.chinh)):q('đang làm'),q(r.submitted_at?new Date(r.submitted_at).toLocaleString('vi-VN'):''),(r.ans||{})._ra||0,...IT.map(it=>n((r.chinh&&r.chinh[it.id]!=null?+r.chinh[it.id]:score(it,(r.ans||{})[it.id]))*PT))].join(';')));
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+L.join('\r\n')],{type:'text/csv;charset=utf-8'}));a.download=`Bai-test-${G.t.k}-${G.cls}.csv`;document.body.append(a);a.click();setTimeout(()=>a.remove(),500)}

const RX=/^test-((?:hsk|boya)-\d)-(\d)(?:-([A-Za-z0-9-]+))?$/;
window.YaoTest={init(c){C=c},match:h=>RX.test(h)||h==='ket-qua-test',open(h){const m=h.match(RX);if(m)student(m[1],+m[2],m[3]);else board()},leave:stop,reset(){G.L=null},score,total};
})();
