/* 瑶瑶书院 + 瑶瑶仙门 (dùng chung, giữ hai web giống nhau) · Luyện kỹ năng (Văn Thanh, Luận Đạo, Tàng Thư, Hàn Mặc, Luyện Công) + Ôn Cố, Khoa Cử
   Khoa Cử (halls['khoa-cu'].test=true): có giờ, đáp án hiện sau khi nộp cả bài, làm lại được, giữ điểm cao nhất.
   Nội dung: content/<sách>/skills-<bài>.json. Chấm thang 100, đáp án và giải thích hiện ngay sau mỗi câu. */
(function(){
'use strict';
let C=null;               // ngữ cảnh từ page.html
const DATA={},LOADING={};
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const SKH=['van-thanh','luan-dao','tang-thu','han-mac','luyen-cong','on-co','khoa-cu'];
const CJK=/[\u3400-\u9fff]/;
/* Chấm nói bằng phatam.js (28/12/2026): nghe từng âm, từng thanh ngay trên máy, không dùng bộ nghe của trình duyệt */
const PA=window.YaoPhatAm,VOICE=!!(PA&&PA.can()),INAPP=/Zalo|FBAN|FBAV|FB_IAB|Instagram|Line\/|MicroMessenger|TikTok|musical_ly/i.test(navigator.userAgent);
const CAN_REC=!!(navigator.mediaDevices&&window.MediaRecorder);
let PY=true,SLOW=false,VI={};
try{PY=localStorage.getItem('yy-sk-py')!=='0'}catch(e){}

/* ---------- trạng thái ---------- */
const st=(n,k)=>{const S=C.S();S.sk=S.sk||{};const L=S.sk[n]=S.sk[n]||{};return L[k]=L[k]||{a:{}}};
const saveSoon=()=>C.save();

/* ---------- âm thanh ---------- */
let AU=null,AUbtn=null;
function play(src,btn){try{if(AU){AU.pause();if(AUbtn)AUbtn.classList.remove('on')}
 if(AUbtn===btn&&btn&&btn.dataset.playing){delete btn.dataset.playing;AUbtn=null;return}
 AU=new Audio(src);AU.playbackRate=SLOW?.75:1;AUbtn=btn||null;if(btn){btn.classList.add('on');btn.dataset.playing='1'}
 AU.onended=AU.onpause=()=>{if(btn){btn.classList.remove('on');delete btn.dataset.playing}};
 AU.play().catch(()=>{if(btn){btn.classList.remove('on');delete btn.dataset.playing}})}catch(e){}}
function speak(t){try{const u=new SpeechSynthesisUtterance(t);u.lang='zh-CN';u.rate=SLOW?.6:.8;speechSynthesis.cancel();speechSynthesis.speak(u)}catch(e){}}
const wordAudio=(n,w)=>{const v=(C.vocab(n)||[]).find(x=>x.h===w);return v&&v.a?C.CONTENT+v.a:''};
const playBtn=(src,label,txt)=>src?`<button type="button" class="sk-play" data-sk-play="${esc(src)}"><span aria-hidden="true">▶</span> ${label||'Nghe'}</button>`:(txt?`<button type="button" class="sk-play" data-sk-say="${esc(txt)}"><span aria-hidden="true">▶</span> ${label||'Nghe'}</button>`:'');

/* ---------- chế độ thi (Khoa Cử) ---------- */
const isTest=(n,k)=>{const H=hallData(n,k);return !!(H&&H.test)};
const hidden=(n,k)=>isTest(n,k)&&!st(n,k).sub;   // đang làm bài thi: chưa hiện đúng/sai
let HIDE=false;
const TXT=['rq','picw','tr','rw'];

/* ---------- chấm ---------- */
const norm=s=>String(s||'').replace(/[她它]/g,'他').replace(/您/g,'你').replace(/[嘛么](?=$|[^一-鿿])/g,'吗').replace(/[^一-鿿A-Za-z0-9]/g,'');
function lcs(a,b){const m=a.length,n=b.length;if(!m||!n)return 0;let prev=new Array(n+1).fill(0);for(let i=1;i<=m;i++){const cur=new Array(n+1).fill(0);for(let j=1;j<=n;j++)cur[j]=a[i-1]===b[j-1]?prev[j-1]+1:Math.max(prev[j],cur[j-1]);prev=cur}return prev[n]}
const sim=(a,b)=>{a=norm(a);b=norm(b);if(!a||!b)return 0;return 2*lcs(a,b)/(a.length+b.length)};
const keyScore=(txt,keys,forbid)=>{const t=norm(txt);if(!t)return 0;if(forbid&&forbid.some(f=>t.includes(norm(f))))return 0;if(!keys||!keys.length)return 0;return keys.filter(g=>g.some(k=>t.includes(norm(k)))).length/keys.length};
const bump=(x,hi)=>x>=hi?1:Math.round(x*100)/100;
/* câu gõ chữ: theo nhóm từ khoá (keys) hoặc độ giống với câu mẫu/câu chấp nhận (acc) */
function typedScore(it,v){const ks=it.keys&&it.keys.length?keyScore(v,it.keys,it.forbid):0;
 const acc=[].concat(it.acc||[],it.model||[]);const ss=acc.length?Math.max(...acc.map(a=>bump(sim(v,a),.92))):0;
 if(it.forbid&&it.forbid.some(f=>norm(v).includes(norm(f))))return 0;return Math.round(Math.max(ks,ss)*100)/100}
/* ---------- đơn vị chấm của từng câu ---------- */
function units(it,id){switch(it.type){
 case 'lfill':return it.tts.map((l,g)=>l.gap?id+'-'+g:null).filter(Boolean);
 case 'match':return it.pairs.map((_,g)=>id+'-'+g);
 case 'passage':return it.lines.map((_,g)=>id+'-'+g);
 case 'card':return [];
 default:return [id]}}
function hallUnits(n,k){const H=hallData(n,k);if(!H)return [];if(k==='luyen-cong')return mixItems(n).map(x=>x.id);
 const out=[];H.parts.forEach((p,pi)=>p.items.forEach((it,ii)=>out.push(...units(it,pi+'-'+ii))));return out}
function scoreOf(n,k){const s=st(n,k),U=hallUnits(n,k);if(!U.length)return{done:0,total:0,score:0};
 const got=U.filter(u=>s.a[u]&&s.a[u].sc!=null);const sum=got.reduce((t,u)=>t+s.a[u].sc,0);
 return{done:got.length,total:U.length,score:Math.round(sum/U.length*100)}}
function record(n,k,u,obj){const s=st(n,k);s.a[u]=Object.assign(s.a[u]||{},obj);if(hidden(n,k)){saveSoon();return null}const r=scoreOf(n,k);
 if(r.done===r.total&&r.total){s.last=r.score;s.best=Math.max(s.best||0,r.score);s.at=new Date().toISOString();
  if(!s.fin){s.fin=1;C.markDone(n,k,r.score)}}
 saveSoon();return r}

/* ---------- dữ liệu ---------- */
const hallData=(n,k)=>{const D=DATA[n];if(!D)return null;return D.halls[k]||null};
function load(n){if(DATA[n]||LOADING[n])return LOADING[n]||Promise.resolve(DATA[n]);
 LOADING[n]=fetch(C.CONTENT+'skills-'+n+'.json',{cache:'no-cache'}).then(r=>r.ok?r.json():null).then(d=>{DATA[n]=d||false;delete LOADING[n];return d}).catch(()=>{DATA[n]=false;delete LOADING[n]});
 return LOADING[n]}
const castOf=n=>(DATA[n]&&DATA[n].cast)||{};

/* ---------- tranh ---------- */
function pic(n,p,cls){if(!p)return '';const cast=castOf(n);
 if(p.img&&!p.c&&!p.i)return `<div class="sk-pic ph${p.fit?' fit':''}${cls?' '+cls:''}"><img src="${esc(C.CONTENT+p.img)}" alt="${esc(p.alt||'')}">${p.tag?`<span class="tag zh">${esc(p.tag)}</span>`:''}</div>`;
 if(p.scene)return `<div class="sk-pic scene${cls?' '+cls:''}"><img class="sc" src="${esc(C.CONTENT+p.scene)}" alt="">${p.tag?`<span class="tag zh">${esc(p.tag)}</span>`:''}</div>`;
 return `<div class="sk-pic${p.bg?' bg-'+esc(p.bg):''}${cls?' '+cls:''}"><div class="ppl">${(p.c||[]).map(id=>cast[id]?`<img src="${esc(cast[id].img)}" alt="${esc(cast[id].vi||cast[id].zh)}">`:'').join('')}</div>${p.img?`<img class="obj" src="${esc(C.CONTENT+p.img)}" alt="">`:''}${p.i?`<span class="ico" aria-hidden="true">${p.i}</span>`:''}${p.tag?`<span class="tag zh">${esc(p.tag)}</span>`:''}</div>`}
function castStrip(n,ids){const cast=castOf(n);if(!ids||!ids.length)return '';
 return `<div class="sk-cast"><b>Nhân vật</b>${ids.map(id=>cast[id]?`<div><img src="${esc(cast[id].img)}" alt=""><span class="zh">${esc(cast[id].zh)}</span><small>${esc(cast[id].p)}</small><small>${esc(cast[id].vi)}</small></div>`:'').join('')}</div>`}
const who=(n,s)=>{const c=castOf(n)[s];return c?c.zh:''};
const lineHTML=(n,l,withP)=>`<div class="sk-line"><span class="who zh">${esc(who(n,l.s))}</span><span><span class="zh">${esc(l.t)}</span>${withP&&l.p?`<small class="py">${esc(l.p)}</small>`:''}</span></div>`;

/* ---------- phản hồi ---------- */
const fb=(ok,body,partial)=>`<div class="fb ${ok?'ok':partial?'mid':'no'}"><b>${ok?'Đúng rồi':partial?'Gần đúng':'Chưa đúng'}</b>${body?' · '+body:''}</div>`;
const pct=sc=>Math.round((sc||0)*100);
const mic=(id,label,big)=>big?`<button type="button" class="sk-mic big" data-sk-mic="${esc(id)}" aria-label="${esc(label||'Nói')}"><span aria-hidden="true">🎤</span></button>`:`<button type="button" class="sk-mic" data-sk-mic="${esc(id)}"><span aria-hidden="true">🎤</span> ${label||'Nói'}</button>`;
/* Luyện nói kiểu mới (cô duyệt 10/12/2026): câu mẫu tô màu từng chữ, sao 1–3, Giọng mẫu / Giọng em, Nói lại, Câu tiếp.
   Giọng em chỉ giữ trong máy (không lưu lên máy chủ); ghi song song chỉ trên máy tính vì điện thoại dễ tranh micro với bộ nhận giọng. */
const MINE={};
const starN=sc=>sc>=.88?3:sc>=.72?2:sc>=.45?1:0;
const STARMSG=['Chưa đúng câu mẫu. Em bấm Giọng mẫu nghe lại rồi nói lại nhé.','Cố thêm chút nữa. Em xem các chữ đỏ rồi nói lại nhé.','Tốt lắm! Sửa các chữ đỏ để được 3 sao.','Phát âm rất chuẩn! 太棒了！'];
const stars=sc=>{const k=starN(sc);return `<div class="sk-stars" role="img" aria-label="${k} sao">${[0,1,2].map(i=>`<span class="${i<k?'on':''}">★</span>`).join('')}</div>`};
/* a: {sc: điểm cao nhất, ls: điểm lần vừa nói, m: chữ đúng/sai, hd: máy nghe được, pt: [âm đầu, vần, thanh]} */
const marks=(t,a)=>a&&a.m&&a.m.length?a.m.map(([c,v])=>v<0?`<span class="ch p">${esc(c)}</span>`:v?`<span class="ch ok">${esc(c)}</span>`:`<button type="button" class="ch no" data-sk-say="${esc(c)}" aria-label="Nghe chữ ${esc(c)}">${esc(c)}</button>`).join(''):esc(t);
const hints=a=>{if(a.ls<.4)return '';const L=(a.m||[]).filter(x=>x[1]===0&&x[2]);return L.length?`<ul class="sk-hint">${L.slice(0,6).map(x=>`<li><b class="zh">${esc(x[0])}</b> ${esc(x[2])}</li>`).join('')}</ul>`:''};
const spoke=(a,sm)=>{if(!a)return '';if(a.ls==null)return `<div class="sk-res sm">${stars(a.sc)}<div class="sk-smsg">Điểm cũ. Em nói lại để máy chấm từng âm nhé.</div></div>`;const P=a.pt;
 return `<div class="sk-res${sm?' sm':''}"><div class="sk-pc"><b>${pct(a.ls)}<small>%</small></b>${stars(a.ls)}</div><div class="sk-smsg">${STARMSG[starN(a.ls)]}${a.sc>a.ls?` Cao nhất: ${pct(a.sc)}%.`:''}</div>${P?`<div class="sk-pt">${['Âm đầu','Vần','Thanh điệu'].map((l,i)=>P[i]==null?'':`<span class="${P[i]>=80?'ok':P[i]>=55?'mid':'no'}">${l} <b>${P[i]}%</b></span>`).join('')}</div>`:''}${hints(a)}</div>`};
const mineBtn=id=>MINE[id]?`<button type="button" class="sk-play" data-sk-play="${esc(MINE[id])}"><span aria-hidden="true">▶</span> Giọng em</button>`:'';
const nextBtn=id=>`<button type="button" class="sk-next" data-sk-next="${esc(id)}">Câu tiếp ›</button>`;
const heardBox=a=>a?(a.ls!=null?`<div class="sk-said">${a.txt?'<small>Câu em vừa nói:</small><br>':''}${a.m&&a.m.length?`<span class="zh">${marks('',a)}</span>`:''}<small class="py">Máy nghe được: ${esc(a.hd||'(không rõ)')}</small></div>`:'')+spoke(a):'';

/* ---------- từng dạng câu ---------- */
function item(n,k,it,id,num){const s=st(n,k),a=s.a[id];const head=t=>`<div class="qh"><span class="qn">${num}</span>${t||''}</div>`;
 const au=it.au?C.CONTENT+it.au:'';
 switch(it.type){
 case 'lw':{const src=it.au?C.CONTENT+it.au:wordAudio(n,it.w);const v=(C.vocab(n)||[]).find(x=>x.h===it.w)||{};
  return `<div class="q">${head(playBtn(src,'Nghe từ',it.w))}<div class="opts">${it.opts.map((o,i)=>{let c='';if(a){if(i===it.ans)c=' ok';else if(a.v===i)c=' no'}return `<button type="button" class="opt${c}" ${a?'disabled':''} data-sk-pick="${id}|${i}">${esc(o)}</button>`}).join('')}</div>
  ${a?fb(a.sc===1,esc(it.ex||'')):''}</div>`}
 case 'ltf':{const src=it.au?C.CONTENT+it.au:wordAudio(n,it.w);const v=(C.vocab(n)||[]).find(x=>x.h===it.w)||{};
  return `<div class="q">${head(playBtn(src,'Nghe',it.w))}<div class="sk-tf">${pic(n,it.pic)}<div class="tfb">${[true,false].map(b=>{let c='';if(a){if(b===it.ans)c=' ok';else if(a.v===b)c=' no'}return `<button type="button" class="opt${c}" ${a?'disabled':''} data-sk-pick="${id}|${b}">${b?'✓ Đúng':'✗ Sai'}</button>`}).join('')}</div></div>
  ${a?fb(a.sc===1,`Câu nghe: <span class="zh">${esc(it.w)}</span> ${esc(v.p||'')} · ${esc(it.ex||'')}`):''}</div>`}
 case 'lpic':return `<div class="q">${head(it.doc?`<span class="zh big">${esc(it.zh)}</span>`:playBtn(au,'Nghe câu'))}${it.doc&&PY&&it.p?`<div class="py">${esc(it.p)}</div>`:''}<div class="sk-pics">${it.opts.map((p,i)=>{let c='';if(a){if(i===it.ans)c=' ok';else if(a.v===i)c=' no'}return `<button type="button" class="sk-pbtn${c}" ${a?'disabled':''} data-sk-pick="${id}|${i}" aria-label="Tranh ${'ABCDEF'[i]}"><span class="lt">${'ABCDEF'[i]}</span>${pic(n,p)}</button>`}).join('')}</div>
  ${a?fb(a.sc===1,`<span class="zh">${esc(it.zh)}</span> <small>${esc(it.p||'')}</small> · ${esc(it.ex||'')}`):''}</div>`;
 case 'ldq':return `<div class="q">${head(playBtn(au,'Nghe hội thoại')+(it.q&&it.q.au?playBtn(C.CONTENT+it.q.au,'Nghe câu hỏi'):''))}
  <p class="sk-ask">${it.q?'Nghe câu hỏi, chọn câu trả lời đúng.':'Chọn câu đúng với hội thoại.'}</p>
  <div class="sk-list">${it.opts.map((o,i)=>{let c='';if(a){if(i===it.ans)c=' ok';else if(a.v===i)c=' no'}return `<button type="button" class="opt left${c}" ${a?'disabled':''} data-sk-pick="${id}|${i}"><b>${'ABC'[i]}</b> <span class="zh">${esc(o)}</span>${PY&&it.op?`<small class="py">${esc(it.op[i])}</small>`:''}</button>`}).join('')}</div>
  ${a?fb(a.sc===1,esc(it.ex||''))+`<details class="sk-tr" open><summary>Lời hội thoại</summary>${it.tts.map(l=>lineHTML(n,l,true)).join('')}${it.q?lineHTML(n,it.q,true):''}</details>`:''}</div>`;
 case 'lfill':{const sel=s.cur&&s.cur.id===id?s.cur.g:null;
  return `<div class="q">${head(playBtn(au,'Nghe hội thoại'))}<div class="bank"><span>Từ cho sẵn:</span>${it.bank.map(b=>`<span class="zh">${esc(b)}</span>`).join('')}<small>Chạm chỗ trống rồi chọn từ</small></div>
  ${it.tts.map((l,g)=>{const u=id+'-'+g,x=s.a[u];let t=esc(l.t);
   if(l.gap){const i=l.t.indexOf(l.gap);const bl=x?`<span class="blank ${x.sc?'ok':'no'}">${esc(x.v)}</span>${x.sc?'':`<span class="blank ok">${esc(l.gap)}</span>`}`:`<button type="button" class="blank${sel===g?' on':''}" data-sk-gap="${id}|${g}" aria-label="Chỗ trống">${sel===g?'?':'&nbsp;'}</button>`;
    t=esc(l.t.slice(0,i))+bl+esc(l.t.slice(i+l.gap.length))}
   return `<div class="sk-line"><span class="who zh">${esc(who(n,l.s))}</span><span><span class="zh sent">${t}</span>${x&&l.p?`<small class="py">${esc(l.p)}</small>`:''}${x&&it.ex&&it.ex[l.gap]?`<small class="ex">${esc(it.ex[l.gap])}</small>`:''}</span></div>`}).join('')}
  ${sel!=null?`<div class="tiles">${it.bank.map(b=>`<button type="button" class="tile zh" data-sk-fill="${id}|${sel}|${esc(b)}">${esc(b)}</button>`).join('')}</div>`:''}</div>`}
 case 'say':return `<div class="q sk-sp">${head()}<div class="sk-say">${PY?`<div class="py">${esc(it.p)}</div>`:''}<div class="zh big">${marks(it.zh,a)}</div><div class="vi">${esc(it.vi||'')}</div></div>
  ${spoke(a)}<div class="row sk-acts">${playBtn(au,'Giọng mẫu')}${mineBtn(id)}${micBtns(id,a?'Nói lại':'Nói')}${a?nextBtn(id):''}</div></div>`;
 case 'chat':return `<div class="q sk-chat">${head()}<div class="bub yy"><img src="img/nv/av/yaoyao.webp" alt=""><div><div class="zh">${esc(it.zh)}</div>${PY?`<small class="py">${esc(it.p)}</small>`:''}<div>${playBtn(au,'Nghe')}</div></div></div>
  ${it.pic?pic(n,it.pic,'sm'):''}<div class="bub me">${a?'<div class="hint">Em đã trả lời</div>':'<div class="hint">Đến lượt em trả lời…</div>'}<div class="row">${micBtns(id,'Trả lời')}</div></div>
  ${a?heardBox(a)+`<div class="sk-model">Gợi ý một cách trả lời (em không cần nói giống): <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small>${it.ex?`<br><small>${esc(it.ex)}</small>`:''}</div>`:''}</div>`;
 case 'mcq':{const long=it.opts.some(o=>String(o).length>6);
  return `<div class="q">${head((it.au?playBtn(au,it.al||'Nghe'):'')+(it.zh?`<span class="zh big">${esc(it.zh)}</span>`:'')+(it.q?`<span>${esc(it.q)}</span>`:''))}${it.zh&&PY&&it.qp?`<div class="py">${esc(it.qp)}</div>`:''}${it.pic?pic(n,it.pic,'sm'):''}
  <div class="${long?'sk-list':'opts'}">${it.opts.map((o,i)=>{let c='';if(a){if(i===it.ans)c=' ok';else if(a.v===i)c=' no'}return `<button type="button" class="opt${long?' left':''}${c}" ${a?'disabled':''} data-sk-pick="${id}|${i}">${long?`<b>${'ABCDEF'[i]}</b> `:''}<span class="${it.vi?'':'zh'}">${esc(o)}</span>${PY&&it.op?`<small class="py">${esc(it.op[i])}</small>`:''}</button>`}).join('')}</div>
  ${a?fb(a.sc===1,esc(it.ex||'')):''}</div>`}
 case 'ask':return `<div class="q sk-chat">${head()}<div class="bub yy"><img src="img/nv/av/${esc((castOf(n)[it.s]||{}).av||'yaoyao')}.webp" alt=""><div><div class="zh">${esc(it.zh)}</div>${PY?`<small class="py">${esc(it.p)}</small>`:''}<div>${playBtn(au,'Nghe',it.zh)}</div></div></div>
  ${a?heardBox(a)+`<div class="sk-model">Câu hỏi mẫu: <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small></div>`:''}<div class="row sk-acts">${mineBtn(id)}${micBtns(id,a?'Hỏi lại':'Nói câu hỏi')}${a?nextBtn(id):''}</div></div>`;
 case 'picsay':return `<div class="q sk-sp">${head(it.q?`<span class="sk-task">${esc(it.q)}</span>`:'')}${pic(n,it.pic)}${spoke(a)}
  ${a?`<div class="sk-model">Câu mẫu: <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small></div>`:''}<div class="row sk-acts">${it.au?playBtn(C.CONTENT+it.au,'Giọng mẫu'):''}${mineBtn(id)}${micBtns(id,a?'Nói lại':'Nói')}${a?nextBtn(id):''}</div></div>`;
 case 'passage':{const show=VI[id],multi=new Set(it.lines.map(l=>l.s)).size>1;
  return `<div class="q sk-psg"><div class="qh"><span class="qn">${num}</span><span class="zh big">${esc(it.title||'')}</span></div>
  <div class="row">${playBtn(au,'Đọc mẫu cả đoạn')}${DATA[n]&&DATA[n].noPy?'':`<button type="button" class="sk-tog${PY?' on':''}" data-sk-py="1">Phiên âm: ${PY?'bật':'tắt'}</button>`}<button type="button" class="sk-tog${show?' on':''}" data-sk-vi="${id}">Nghĩa: ${show?'bật':'tắt'}</button></div>
  <ol class="sk-lines">${it.lines.map((l,g)=>{const u=id+'-'+g,x=s.a[u];return `<li>${PY?`<div class="py">${esc(l.p)}</div>`:''}<div class="zh txt">${multi?`<span class="who">${esc(who(n,l.s))}：</span>`:''}${marks(l.t,x)}</div>${show?`<div class="vi">${esc(l.vi)}</div>`:''}
   <div class="row">${playBtn(l.au?C.CONTENT+l.au:'','Mẫu')}${mineBtn(u)}${micBtns(u,x?'Đọc lại':'Em đọc')}</div>${spoke(x,1)}</li>`}).join('')}</ol>
  ${CAN_REC?`<div class="sk-whole"><b>Ghi âm cả đoạn</b> để tự nghe lại: ${RECW===id?`<button type="button" class="sk-mic on" data-sk-recw="${id}">■ Dừng</button>`:`<button type="button" class="sk-mic" data-sk-recw="${id}">⏺ Ghi âm</button>`}${WHOLE[id]?`<audio controls src="${esc(WHOLE[id])}"></audio>`:''}</div>`:''}</div>`}
 case 'rtf':return `<div class="q">${head(`<span class="zh big">${esc(it.zh)}</span>`)}${PY?`<div class="py">${esc(it.p)}</div>`:''}
  <div class="tfb">${[true,false].map(b=>{let c='';if(a){if(b===it.ans)c=' ok';else if(a.v===b)c=' no'}return `<button type="button" class="opt${c}" ${a?'disabled':''} data-sk-pick="${id}|${b}">${b?'✓ Đúng':'✗ Sai'}</button>`}).join('')}</div>${a?fb(a.sc===1,esc(it.ex||'')):''}</div>`;
 case 'rq':case 'picw':case 'tr':case 'rw':{const hd=it.type==='rq'?`<span class="zh big">${esc(it.zh)}</span>`:it.type==='tr'?`<span class="sk-vi">${esc(it.vi)}</span>`:it.type==='rw'?`<span class="zh big">${esc(it.zh)}</span>`:esc(it.q||'');
  return `<div class="q">${head(hd)}${(it.type==='rq'||it.type==='rw')&&PY&&it.p?`<div class="py">${esc(it.p)}</div>`:''}${it.type==='rw'?`<p class="sk-ask">${esc(it.task||'')}</p>`:''}${it.pic?pic(n,it.pic):''}
  <textarea class="zh" rows="2" data-sk-txt="${id}" ${a?'disabled':''} placeholder="Gõ chữ Hán ở đây">${esc(a?a.v:(s.draft||{})[id]||'')}</textarea>
  ${a?fb(a.sc===1,`Đáp án tham khảo: <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small>${it.ex?'<br>'+esc(it.ex):''}`,a.sc>0):HIDE?'':`<button type="button" class="btn ghost" data-sk-check="${id}">Kiểm tra</button>`}</div>`}
 case 'card':{const f=castOf(n)[it.from]||{},show=VI[id];
  if(it.kind==='doc')return `<div class="sk-card"><div class="sk-card-h"><b class="zh">${esc(it.title||'')}</b></div><div class="zh sk-card-t">${esc(it.zh)}</div></div>`;
  return `<div class="sk-card"><div class="sk-card-h">${f.av?`<img src="img/nv/av/${esc(f.av)}.webp" alt="">`:''}<span>Tin nhắn · <b class="zh">${esc(f.zh||'')}</b> → <b class="zh">${esc(it.to||'')}</b></span></div>${PY&&it.p?`<div class="py">${esc(it.p)}</div>`:''}<div class="zh sk-card-t">${esc(it.zh)}</div>${show?`<div class="vi">${esc(it.vi||'')}</div>`:''}<div class="row"><button type="button" class="sk-tog${show?' on':''}" data-sk-vi="${id}">Nghĩa: ${show?'bật':'tắt'}</button></div></div>`}
 case 'mc':{const zq=it.zh?(PY&&it.p?`<div class="py">${esc(it.p)}</div>`:'')+`<div class="zh big sk-mq-t">${esc(it.zh).replace(/___/g,'<span class="blank">&nbsp;</span>')}</div>`:'';const A='ABCD';
  return `<div class="q">${head((it.au?playBtn(C.CONTENT+it.au,it.listen||'Nghe'):'')+(it.q?`<span class="sk-task">${esc(it.q)}</span>`:''))}${it.pic?pic(n,it.pic):''}${zq}
  <div class="${it.opts.some(o=>String(o).length>8)?'sk-list':'opts'}">${it.opts.map((o,i)=>{let c='';if(a){if(i===it.ans)c=' ok';else if(a.v===i)c=' no'}return `<button type="button" class="opt${it.opts.some(o=>String(o).length>8)?' left':''}${c}" ${a?'disabled':''} data-sk-pick="${id}|${i}">${it.opts.some(o=>String(o).length>8)?`<b>${A[i]}</b> `:''}<span class="${CJK.test(o)?'zh':''}">${esc(o)}</span>${PY&&it.op&&it.op[i]?`<small class="py">${esc(it.op[i])}</small>`:''}</button>`}).join('')}</div>
  ${a?fb(a.sc===1,(it.full?`<span class="zh">${esc(it.full)}</span> ${it.fp?`<small>${esc(it.fp)}</small>`:''}${it.ex?' · ':''}`:'')+esc(it.ex||'')):''}</div>`}
 case 'seq':{const pick=(s.ord||{})[id]||[];const ord=shuffle(it.lines.map((_,i)=>i),id.length*3+it.lines.length*11);
  return `<div class="q">${head('<span class="sk-task">Chạm các câu theo đúng thứ tự hội thoại</span>')}
  <div class="sk-seq">${a&&!HIDE?it.lines.map(l=>lineHTML(n,l,true)).join(''):pick.length?pick.map(i=>lineHTML(n,it.lines[i],false)).join(''):'<span class="hint">Chọn câu thứ nhất…</span>'}</div>
  ${a&&!HIDE?fb(a.sc===1,esc(it.ex||'')):`<div class="sk-list">${ord.map(i=>`<button type="button" class="opt left" ${pick.includes(i)?'disabled':''} data-sk-tile="${id}|${i}"><span class="zh">${esc(who(n,it.lines[i].s))}：${esc(it.lines[i].t)}</span></button>`).join('')}<button type="button" class="tile undo" data-sk-untile="${id}">Xoá câu cuối</button></div>`}</div>`}
 case 'match':{const L='ABCDEFGH'.slice(0,it.pairs.length).split(''),ord=shuffle(it.pairs.map((_,i)=>i),id.length+it.pairs.length*7);
  return `<div class="q">${head(`Chọn câu trả lời (A–${L[L.length-1]}) cho mỗi câu hỏi`)}<div class="sk-ans">${ord.map((pi,j)=>`<div><b>${L[j]}</b> <span class="zh">${esc(it.pairs[pi][1])}</span>${PY&&it.pp?`<small class="py">${esc(it.pp[pi][1])}</small>`:''}</div>`).join('')}</div>
  ${it.pairs.map((p,qi)=>{const u=id+'-'+qi,x=s.a[u];return `<div class="sk-mq"><div><span class="zh">${qi+1}. ${esc(p[0])}</span>${PY&&it.pp?`<small class="py">${esc(it.pp[qi][0])}</small>`:''}</div><div class="sk-abc">${ord.map((pi,j)=>{let c='';if(x){if(pi===qi)c=' ok';else if(x.v===pi)c=' no'}return `<button type="button" class="opt${c}" ${x?'disabled':''} data-sk-pick="${u}|${pi}">${L[j]}</button>`}).join('')}</div></div>`}).join('')}
  ${it.pairs.every((_,qi)=>s.a[id+'-'+qi])?fb(it.pairs.every((_,qi)=>s.a[id+'-'+qi].sc===1),esc(it.ex||'')):''}</div>`}
 case 'stroke':return `<div class="q">${head(`<span class="zh big">${esc(it.ch)}</span> <span>${it.p?esc(it.p)+' · ':''}${esc(it.vi||'')}</span>`)}
  <div class="sk-hz"><div class="sk-grid" id="hz-${esc(id)}" data-ch="${esc(it.ch)}"></div><div class="col"><button type="button" class="btn ghost" data-sk-anim="${id}">Xem nét</button><button type="button" class="btn" data-sk-quiz="${id}">Tự viết</button>
  ${a?fb(a.sc===1,`Sai ${a.v} nét · ${pct(a.sc)}/100${a.sc<1?'. Bấm “Tự viết” để luyện lại.':''}`,a.sc>=.6):'<small>Viết đúng thứ tự nét; nét sai sẽ được nhắc.</small>'}</div></div></div>`;
 case 'order':{const pick=(s.ord||{})[id]||[];
  return `<div class="q">${head(it.q?`<span class="sk-task">${esc(it.q)}</span>`:'')}<div class="sent zh ans">${a&&!HIDE?esc(a.v):pick.length?pick.map(i=>esc(it.tiles[i])).join(''):'<span class="hint">Chạm các thẻ theo thứ tự</span>'}</div>
  ${a&&!HIDE?fb(a.sc===1,`<span class="zh">${esc(it.as||it.ans+'。')}</span> <small>${esc(it.ap||'')}</small> · ${esc(it.ex||'')}`):`<div class="tiles">${it.tiles.map((t,j)=>`<button type="button" class="tile zh" ${pick.includes(j)?'disabled':''} data-sk-tile="${id}|${j}">${esc(t)}</button>`).join('')}<button type="button" class="tile undo" data-sk-untile="${id}">Xoá</button></div>`}</div>`}
 }
 return ''}
const NOMIC=()=>`<div class="sk-nomic"><b>${INAPP?'Em đang mở web trong Zalo/Facebook nên không dùng được micro.':'Trình duyệt này không dùng được micro.'}</b> Em mở bằng <b>${IOS?'Safari':'Chrome'}</b> rồi luyện nói nhé. <button type="button" class="opt" data-sk-link="1">Chép địa chỉ trang</button></div>`;
function micBtns(id,label,big){return VOICE?mic(id,label,big):NOMIC()}
function shuffle(arr,seed){const a=arr.slice();let x=seed||1;for(let i=a.length-1;i>0;i--){x=(x*9301+49297)%233280;const j=Math.floor(x/233280*(i+1));[a[i],a[j]]=[a[j],a[i]]}
 if(a.every((v,i)=>v===arr[i])&&a.length>1)a.push(a.shift());return a}

/* Trò chuyện cùng YAOYAO: hiện như nhắn tin, trả lời xong câu này mới hiện câu hỏi sau; chấm đúng ý (prefix/acc) */
function chatThread(n,k,p,pi){const s=st(n,k);let out='',open=true;
 p.items.forEach((it,ii)=>{if(!open)return;const id=pi+'-'+ii,a=s.a[id],au=it.au?C.CONTENT+it.au:'';
  out+=(it.q?`<div class="sk-task">${esc(it.q)}</div>`:'')+`<div class="bub yy"><img src="img/nv/av/yaoyao.webp" alt=""><div><div class="zh">${esc(it.zh)}</div>${PY?`<small class="py">${esc(it.p)}</small>`:''}<div>${playBtn(au,'Nghe',it.zh)}</div></div></div>${it.pic?pic(n,it.pic,'sm'):''}`;
  if(a){const g=a.ls==null?a.sc:a.ls,v=a.ok===false||g<.45?['no',a.txt&&a.ok===false?'Máy chưa chắc câu này trả lời đúng câu hỏi. Em nói rõ hơn nhé':'Chưa rõ, em nói lại nhé']:g>=.72?['ok','Trả lời đúng ý ✓']:['mid','Đúng ý, phát âm cần rõ hơn'];
   out+=`<div class="bub me ${v[0]}"><div class="vd">${v[1]}</div>${heardBox(a)}<div class="row">${mineBtn(id)}${micBtns(id,'Nói lại')}</div>
    <div class="sk-model">Gợi ý một cách trả lời (em không cần nói giống): <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small>${it.ex?`<br><small>${esc(it.ex)}</small>`:''}</div></div>`}
  else{out+=`<div class="sk-turn">${micBtns(id,'Trả lời',true)}${VOICE?'<small>Bấm rồi trả lời · tự dừng khi em im lặng</small>':''}</div>`;open=false}});
 return `<div class="q sk-chat sk-thread">${out}</div>`}

/* ---------- Luyện Công: trộn câu tự chấm ---------- */
const MIXT=['lw','ltf','lpic','ldq','rtf','order','mc','seq','mcq'];
function mixItems(n){const s=st(n,'luyen-cong'),D=DATA[n];if(!D)return [];const pool=[];
 ['van-thanh','tang-thu','han-mac'].forEach(k=>{const H=D.halls[k];if(H&&H.parts)H.parts.forEach((p,pi)=>p.items.forEach((it,ii)=>{if(MIXT.includes(it.type))pool.push({id:'m'+k[0]+pi+'-'+ii,it,k})}))});
 const cfg=D.halls['luyen-cong']||{};const seed=s.seed||1;return shuffle(pool,seed).slice(0,cfg.count||12)}

/* ---------- trang sảnh ---------- */
function body(n,k){const H=hallData(n,k);
 if(DATA[n]===undefined){load(n).then(()=>refresh());return '<div class="sk-load">Đang mở bài luyện…</div>'}
 if(!H)return null;
 const s=st(n,k),r=scoreOf(n,k);
 const top=`<div class="sk-top"><div class="sk-score"><span class="cal">${r.done?r.score:'–'}</span><small>/100</small></div><div class="sk-prog"><div><b>${r.done}/${r.total}</b> câu đã làm${s.best!=null?` · Cao nhất: <b>${s.best}</b>`:''}</div><div class="bar"><i style="width:${r.total?r.done/r.total*100:0}%"></i></div></div>
  <div class="sk-tools"><button type="button" class="sk-tog${SLOW?' on':''}" data-sk-slow="1">🐢 Nghe chậm</button>${k!=='han-mac'&&!(DATA[n]&&DATA[n].noPy)?`<button type="button" class="sk-tog${PY?' on':''}" data-sk-py="1">Phiên âm</button>`:''}${r.done?`<button type="button" class="sk-tog" data-sk-reset="${k}">↺ Làm lại</button>`:''}</div></div>`;
 if(k==='luyen-cong')return `<div id="sk" data-n="${esc(n)}" data-k="${k}">${top}${mixBody(n)}</div>`;
 if(H.test)return `<div id="sk" data-n="${esc(n)}" data-k="${k}">${testBody(n,k,H)}</div>`;
 let num=0;if(k==='luan-dao')setTimeout(warm,600);
 return `<div id="sk" data-n="${esc(n)}" data-k="${k}">${top}${H.cast?castStrip(n,H.cast):''}
 ${k==='luan-dao'?(VOICE?`<div class="note sk-howto">Máy nghe <b>từng âm đầu, vần và thanh điệu</b> rồi chấm theo phần trăm: từ 88% được 3 sao, 72% được 2 sao, 45% được 1 sao. Chữ đỏ là chữ cần sửa. Em nói gần micro, ở chỗ bớt ồn nhé.</div>`:NOMIC()):''}
 ${H.parts.map((p,pi)=>`<div class="part"><h3>${esc(p.t)}</h3>${p.hsk?`<span class="sk-hsk">${esc(p.hsk)}</span>`:''}${p.note?`<p class="sk-note">${esc(p.note)}</p>`:''}${p.items.length&&p.items.every(it=>it.type==='chat')?(num+=p.items.length,chatThread(n,k,p,pi)):p.items.map((it,ii)=>{if(it.type!=='card')num++;return item(n,k,it,pi+'-'+ii,num)}).join('')}</div>`).join('')}
 ${r.done===r.total&&r.total?doneBox(n,k,r):''}</div>`}
function partScores(n,k){const H=hallData(n,k),s=st(n,k);if(!H||!H.parts)return [];
 return H.parts.map((p,pi)=>{const U=[];p.items.forEach((it,ii)=>U.push(...units(it,pi+'-'+ii)));const sum=U.reduce((t,u)=>t+((s.a[u]&&s.a[u].sc)||0),0);
  return{t:p.k||p.t.replace(/^Phần \d+ · /,''),pc:U.length?Math.round(sum/U.length*100):0,go:p.go||''}})}
function testBox(n,k,r){const P=partScores(n,k);
 const lv=r.score>=85?['Giỏi','Em nắm rất chắc bài này.','g']:r.score>=70?['Đạt','Em đã nắm được bài, ôn thêm phần còn yếu nhé.','d']:r.score>=50?['Chưa vững','Em cần ôn lại các phần dưới 70% rồi làm lại.','m']:['Chưa đạt','Em xem lại slide bài giảng và Cẩm Nang, rồi làm lại bài nhé.','c'];
 const weak=P.filter(x=>x.pc<70);
 return `<div class="sk-done sk-test"><div class="cal">${r.score}</div><div><b>${k==='khoa-cu'?'Kết quả kiểm tra':'Kết quả ôn tập'}: <span class="sk-lv ${lv[2]}">${lv[0]}</span></b><br>${lv[1]}
  <table class="sk-parts">${P.map(x=>`<tr class="${x.pc>=70?'ok':'no'}"><td>${esc(x.t)}</td><td><div class="bar"><i style="width:${x.pc}%"></i></div></td><td>${x.pc}%</td></tr>`).join('')}</table>
  ${weak.length?`<small>Nên ôn lại: ${weak.map(x=>esc(x.t)+(x.go?' → '+esc(x.go):'')).join(' · ')}</small>`:''}</div><button type="button" class="btn ghost" data-sk-reset="${k}">↺ Làm lại</button></div>`}
function doneBox(n,k,r){const _H=hallData(n,k);if((k==='khoa-cu'||k==='on-co')&&_H&&_H.parts&&_H.parts.some(p=>p.k))return testBox(n,k,r);const msg=r.score>=90?'Xuất sắc! 太棒了！':r.score>=70?'Tốt lắm! 很好！':r.score>=50?'Khá rồi, luyện thêm chút nữa nhé. 加油！':'Em làm lại để nhớ bài hơn nhé. 加油！';
 return `<div class="sk-done"><div class="cal">${r.score}</div><div><b>${msg}</b><br>Hoàn thành ${C.hallName(k)}. Điểm cao nhất được lưu lại.</div><button type="button" class="btn ghost" data-sk-reset="${k}">↺ Làm lại</button></div>`}
let TICK=0;
function mixBody(n){const s=st(n,'luyen-cong'),cfg=(DATA[n].halls['luyen-cong'])||{},M=mixItems(n);
 if(!M.length)return '<div class="note">Cần có bài ở Văn Thanh, Tàng Thư, Hàn Mặc trước.</div>';
 if(!s.start)return `<div class="part sk-intro"><h3>Luyện Công · ${M.length} câu · ${cfg.minutes||6} phút</h3><p>Câu hỏi trộn từ nghe, đọc và viết của bài này. Hết giờ thì bài tự kết thúc. Mỗi lần luyện lại, câu hỏi được xáo trộn.</p><button type="button" class="btn" data-sk-start="1">Bắt đầu</button></div>`;
 const end=new Date(s.start).getTime()+(cfg.minutes||6)*60000,left=Math.max(0,end-Date.now()),r=scoreOf(n,'luyen-cong');
 if(left>0&&r.done<r.total){clearInterval(TICK);TICK=setInterval(()=>{const el=document.getElementById('sk-clock');if(!el){clearInterval(TICK);return}const l=Math.max(0,end-Date.now());el.textContent=fmt(l);if(!l){clearInterval(TICK);timeUp(n)}},1000)}
 return `<div class="sk-clockbar">${left>0&&r.done<r.total?`⏳ Còn <b id="sk-clock">${fmt(left)}</b>`:'Đã kết thúc'}</div><div class="part">${M.map((x,i)=>item(n,'luyen-cong',x.it,x.id,i+1)).join('')}</div>${r.done===r.total?doneBox(n,'luyen-cong',r):''}`}
/* ---------- Khoa Cử: làm cả đề rồi nộp ---------- */
function testBody(n,k,H){const s=st(n,k),U=hallUnits(n,k),mins=H.minutes||20;
 const head=`<div class="sk-top"><div class="sk-score"><span class="cal">${s.sub?scoreOf(n,k).score:'–'}</span><small>/100</small></div><div class="sk-prog"><div>Đề ${U.length} câu · ${mins} phút${s.best!=null?` · Điểm cao nhất: <b>${s.best}</b>`:''}${s.tries?` · Đã thi ${s.tries} lần`:''}</div></div>
  <div class="sk-tools"><button type="button" class="sk-tog${SLOW?' on':''}" data-sk-slow="1">🐢 Nghe chậm</button><button type="button" class="sk-tog${PY?' on':''}" data-sk-py="1">Phiên âm</button></div></div>`;
 if(!s.start)return head+`<div class="part sk-intro"><h3>${esc(H.title||'Bài kiểm tra')} · ${U.length} câu · ${mins} phút</h3><p>${esc(H.intro||'Làm hết các câu rồi bấm Nộp bài. Đáp án và điểm hiện sau khi nộp. Hết giờ bài tự nộp. Em được thi lại nhiều lần, web giữ điểm cao nhất.')}</p><button type="button" class="btn" data-sk-start="1">Bắt đầu làm bài</button></div>`;
 const end=new Date(s.start).getTime()+mins*60000,left=Math.max(0,end-Date.now());
 if(!s.sub&&!left){setTimeout(()=>submitTest(n,k,true),0)}
 if(!s.sub&&left){clearInterval(TICK);TICK=setInterval(()=>{const el=document.getElementById('sk-clock');if(!el){clearInterval(TICK);return}const l=Math.max(0,end-Date.now());el.textContent=fmt(l);if(!l){clearInterval(TICK);submitTest(n,k,true)}},1000)}
 const answered=U.filter(u=>{const b=u.split('-').slice(0,2).join('-');const it=find(n,k,b);if(!it)return false;return TXT.includes(it.type)?((s.draft||{})[b]||'').trim():s.a[u]}).length;
 let num=0;HIDE=!s.sub;
 const parts=H.parts.map((p,pi)=>`<div class="part"><h3>${esc(p.t)}</h3>${p.hsk?`<span class="sk-hsk">${esc(p.hsk)}</span>`:''}${p.note?`<p class="sk-note">${esc(p.note)}</p>`:''}${p.items.map((it,ii)=>{if(it.type!=='card')num++;const nn=num;if(it.type==='match')num+=it.pairs.length-1;return item(n,k,it,pi+'-'+ii,nn)}).join('')}</div>`).join('');
 HIDE=false;
 const r=scoreOf(n,k);
 return head+(s.sub?doneBox(n,k,r):`<div class="sk-clockbar">⏳ Còn <b id="sk-clock">${fmt(left)}</b> · Đã làm ${answered}/${U.length} câu</div>`)+parts+
  (s.sub?'':`<div class="submitbar"><span>Đã làm ${answered}/${U.length} câu</span><button class="btn" type="button" data-sk-submit="1">Nộp bài</button></div>`)}
function submitTest(n,k,auto){const s=st(n,k);if(s.sub)return;
 if(!auto){const U=hallUnits(n,k),miss=U.filter(u=>{const b=u.split('-').slice(0,2).join('-'),it=find(n,k,b);return it&&(TXT.includes(it.type)?!((s.draft||{})[b]||'').trim():!s.a[u])}).length;
  if(miss&&!confirm(`Còn ${miss} câu chưa làm. Em vẫn nộp bài chứ?`))return}
 const H=hallData(n,k);H.parts.forEach((p,pi)=>p.items.forEach((it,ii)=>{const id=pi+'-'+ii;
  if(TXT.includes(it.type)){const v=((s.draft||{})[id]||'').trim();s.a[id]={v,sc:v?typedScore(it,v):0}}
  else units(it,id).forEach(u=>{if(!s.a[u])s.a[u]={v:null,sc:0}})}));
 s.sub=1;s.tries=(s.tries||0)+1;delete s.ord;clearInterval(TICK);
 const r=scoreOf(n,k);s.last=r.score;s.best=Math.max(s.best||0,r.score);s.at=new Date().toISOString();
 if(!s.fin){s.fin=1;C.markDone(n,k,r.score)}saveSoon();refresh();scrollTo(0,(document.getElementById('sk')||{offsetTop:0}).offsetTop-80);
 C.toast(auto?'Hết giờ, bài đã tự nộp. Xem điểm của em nhé.':'Đã nộp bài! Xem đáp án và điểm bên dưới.')}
const fmt=ms=>{const t=Math.ceil(ms/1000);return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};
function timeUp(n){mixItems(n).forEach(x=>{const s=st(n,'luyen-cong');if(!s.a[x.id])record(n,'luyen-cong',x.id,{v:null,sc:0})});refresh();C.toast('Hết giờ! Xem điểm của em nhé.')}

/* ---------- tìm câu theo id ---------- */
function find(n,k,id){if(k==='luyen-cong'){const base=id.replace(/-\d+$/,'');const x=mixItems(n).find(m=>m.id===id||m.id===base);return x?x.it:null}
 const H=hallData(n,k),[pi,ii]=id.split('-').map(Number);return H&&H.parts[pi]?H.parts[pi].items[ii]:null}

function refresh(){const el=document.getElementById('sk');if(!el){if(location.hash.match(/^#bai-/))C.rerender();return}
 const y=scrollY;const n=el.dataset.n,k=el.dataset.k;const html=body(n,k);if(html==null)return;el.outerHTML=html;scrollTo(0,y);mount()}

/* ---------- ghi âm + chấm phát âm (phatam.js) ---------- */
const IOS=/iP(hone|ad|od)/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
let LISTEN=null,WARM=0;
const warm=()=>{if(WARM||!VOICE)return;WARM=1;PA.loadMap(C.CONTENT+'phat-am.json');PA.load().catch(()=>{WARM=0})};
const MICERR={mic:'Em cho phép web dùng micro rồi thử lại nhé (bấm biểu tượng ổ khoá cạnh địa chỉ web).',none:'Máy này không thấy micro.',busy:'Micro đang bận. Em đóng ứng dụng khác đang dùng micro rồi thử lại nhé.',tai:'Chưa tải được bộ chấm phát âm. Em kiểm tra mạng rồi thử lại nhé.'};
function listen(n,k,id,btn){
 if(LISTEN){const same=LISTEN.id===id;if(LISTEN.wait)return;LISTEN.r[same?'stop':'cancel']();if(same)return}
 const it=find(n,k,id.split('-').length>2&&k!=='luyen-cong'?id.split('-').slice(0,2).join('-'):id);if(!it)return;
 let tg;if(it.type==='passage')tg={kind:'say',acc:[it.lines[+id.split('-')[2]].t]};else if(it.type==='say')tg={kind:'say',acc:[it.zh]};
 else tg={kind:'free',acc:[].concat(it.acc||[],String(it.model||'').split(/\s*\/\s*/)).filter(Boolean),prefix:it.prefix,keys:it.keys,forbid:it.forbid,q:it.type==='chat'?it.zh:''};
 const len=Math.max(...tg.acc.map(t=>norm(t).length));
 try{if(AU)AU.pause();speechSynthesis.cancel()}catch(e){}
 const box=document.createElement('div');box.className='sk-live';box.innerHTML='<b class="lv"><i></i></b> <span>Đang mở micro…</span>';btn.parentNode.after(box);const say=t=>{const e=box.querySelector('span');if(e)e.textContent=t};
 btn.classList.add('on');btn.innerHTML=btn.classList.contains('big')?'<span aria-hidden="true">■</span>':'<span aria-hidden="true">■</span> Nói xong bấm để dừng';
 const L={id,wait:false};LISTEN=L;
 /* gọi ghi âm ngay trong lúc bấm nút: iPhone bắt buộc */
 L.r=PA.record({limit:Math.min(40000,7000+len*700),quiet:len>12?1.9:1.5,onstart:()=>say('Máy đang nghe em…'),onlevel:v=>{const i=box.querySelector('i');if(i)i.style.width=Math.round(Math.sqrt(v)*100)+'%'}});
 warm();
 L.r.done.then(async v=>{if(!v){if(LISTEN===L)LISTEN=null;refresh();return}
  if(!v.voice){LISTEN=null;C.toast(v.im?'Micro của máy đang không có tiếng. Em tắt hẳn ứng dụng khác đang dùng micro (Zalo, cuộc gọi) rồi mở lại trang nhé.':'Chưa nghe thấy tiếng, em bấm 🎤 nói to và gần micro hơn nhé.');refresh();return}
  L.wait=true;btn.disabled=true;say(PA.ready()?'Đang chấm…':'Đang tải bộ chấm phát âm (chỉ lần đầu)…');
  if(MINE[id])URL.revokeObjectURL(MINE[id]);MINE[id]=v.url;
  try{const M=await PA.loadMap(C.CONTENT+'phat-am.json');await PA.load();say('Đang chấm…');await new Promise(r=>setTimeout(r,30));
   const r=await PA.judge(v.x,tg,M),prev=st(n,k).a[id],old=prev&&prev.ls!=null?prev.sc:0;
   const o={sc:Math.max(old||0,r.sc),ls:r.sc,m:r.m,hd:r.hd,pt:r.pt,ok:r.ok,txt:r.txt};if(r.echo)C.toast('Em đang nhắc lại câu hỏi. Em trả lời câu hỏi đó nhé.');if(prev){delete prev.heard;delete prev.self;delete prev.rec}
   record(n,k,id,o);
   if(it.type==='chat'&&!prev){const[pi,ii]=id.split('-').map(Number),nx=find(n,k,pi+'-'+(ii+1));if(nx&&nx.type==='chat'&&nx.au)setTimeout(()=>play(C.CONTENT+nx.au),700)}
  }catch(e){WARM=0;C.toast(MICERR.tai)}
  LISTEN=null;refresh()}).catch(e=>{if(LISTEN===L)LISTEN=null;C.toast(MICERR[PA.errMsg(e)]||MICERR.mic);refresh()})}

/* ---------- ghi âm cả đoạn để tự nghe lại ---------- */
let REC=null,RECW=null,MR=null;const WHOLE={};
async function recToggle(id,whole,done){if(MR&&MR.state==='recording'){MR.stop();return}
 try{const stream=await navigator.mediaDevices.getUserMedia({audio:true});const chunks=[];MR=new MediaRecorder(stream);
  MR.ondataavailable=e=>chunks.push(e.data);MR.onstop=()=>{stream.getTracks().forEach(t=>t.stop());const url=URL.createObjectURL(new Blob(chunks,{type:MR.mimeType||'audio/webm'}));MR=null;if(whole){RECW=null}else REC=null;done(url);refresh()};
  MR.start();if(whole)RECW=id;else REC=id;refresh()}catch(e){C.toast('Em cho phép web dùng micro rồi thử lại nhé.')}}

/* ---------- Hanzi Writer ---------- */
let HWL=null;const WR={};
function needHW(){if(window.HanziWriter)return Promise.resolve();if(HWL)return HWL;HWL=new Promise((res,rej)=>{const s=document.createElement('script');s.src='lib/hanzi-writer.min.js';s.onload=res;s.onerror=rej;document.head.append(s)});return HWL}
function mount(){const els=document.querySelectorAll('.sk-grid[data-ch]');if(!els.length)return;
 needHW().then(()=>{els.forEach(el=>{if(el.dataset.ready)return;el.dataset.ready='1';const sz=Math.min(220,el.clientWidth||220);
  const dark=matchMedia('(prefers-color-scheme: dark)').matches&&document.documentElement.dataset.theme!=='light'||document.documentElement.dataset.theme==='dark';
  WR[el.id]=HanziWriter.create(el,el.dataset.ch,{width:sz,height:sz,padding:12,showOutline:true,strokeColor:dark?'#f5e7c8':'#33230f',outlineColor:dark?'#4a3a22':'#e6d3a6',highlightColor:'#2f7d70',drawingColor:'#b02a22',radicalColor:'#b02a22',strokeAnimationSpeed:1,delayBetweenStrokes:250,
   charDataLoader:(ch,ok,bad)=>fetch('lib/hz/'+encodeURIComponent(ch)+'.json').then(r=>r.json()).then(ok).catch(bad)})})}).catch(()=>{els.forEach(el=>el.textContent=el.dataset.ch)})}

/* ---------- sự kiện ---------- */
function ctxOf(el){const sk=el.closest('#sk');return sk?[sk.dataset.n,sk.dataset.k]:[null,null]}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!b.closest('#sk'))return;const[n,k]=ctxOf(b);const s=st(n,k);const D=b.dataset;
 if(D.skPlay){play(D.skPlay,b);return}
 if(D.skSay){speak(D.skSay);return}
 if(D.skSlow){SLOW=!SLOW;refresh();return}
 if(D.skPy){PY=!PY;try{localStorage.setItem('yy-sk-py',PY?'1':'0')}catch(err){}refresh();return}
 if(D.skVi){VI[D.skVi]=!VI[D.skVi];refresh();return}
 if(D.skReset){const L=C.S().sk[n];const keep=L[k]?{best:L[k].best,fin:L[k].fin,tries:L[k].tries}:{};L[k]=Object.assign({a:{}},keep);if(k==='luyen-cong'){L[k].fin=keep.fin;delete L[k].start}clearInterval(TICK);saveSoon();refresh();scrollTo(0,document.getElementById('sk').offsetTop-80);return}
 if(D.skStart){s.seed=Math.floor(Math.random()*1e6)+1;s.start=new Date().toISOString();s.a={};delete s.sub;delete s.draft;delete s.ord;saveSoon();refresh();return}
 if(D.skPick){const[id,v]=D.skPick.split('|');const base=k==='luyen-cong'?id:(id.split('-').length>2?id.split('-').slice(0,2).join('-'):id);const it=find(n,k,base);if(!it||(s.a[id]&&!hidden(n,k)))return;
  let val=v==='true'?true:v==='false'?false:+v,ok;
  if(it.type==='match'){ok=val===+id.split('-').pop()}else ok=val===it.ans;
  record(n,k,id,{v:val,sc:ok?1:0});refresh();return}
 if(D.skSubmit){submitTest(n,k);return}
 if(D.skGap){const[id,g]=D.skGap.split('|');s.cur={id,g:+g};refresh();return}
 if(D.skFill){const[id,g,w]=D.skFill.split('|');const it=find(n,k,id);const l=it.tts[+g];record(n,k,id+'-'+g,{v:w,sc:w===l.gap?1:0});
  const nx=it.tts.findIndex((x,j)=>x.gap&&!s.a[id+'-'+j]);s.cur=nx>=0?{id,g:nx}:null;refresh();return}
 if(D.skTile){const[id,j]=D.skTile.split('|');s.ord=s.ord||{};const p=s.ord[id]=s.ord[id]||[];if(p.includes(+j))return;p.push(+j);const it=find(n,k,id);
  const T=it.type==='seq'?it.lines.map(l=>l.t):it.tiles;
  if(p.length===T.length){const v=p.map(i=>T[i]).join(it.type==='seq'?'|':'');const good=it.type==='seq'?p.every((x,i)=>x===i):(v===it.ans||(it.alt||[]).includes(v));record(n,k,id,{v,sc:good?1:0});if(!hidden(n,k))delete s.ord[id]}else saveSoon();refresh();return}
 if(D.skUntile){s.ord=s.ord||{};(s.ord[D.skUntile]||[]).pop();if(hidden(n,k))delete s.a[D.skUntile];saveSoon();refresh();return}
 if(D.skCheck){const id=D.skCheck,it=find(n,k,id);const ta=document.querySelector(`[data-sk-txt="${id}"]`);const v=(ta&&ta.value||'').trim();if(!v){C.toast('Em gõ câu trả lời trước nhé.');return}
  record(n,k,id,{v,sc:typedScore(it,v)});refresh();return}
 if(D.skMic){listen(n,k,D.skMic,b);return}
 if(D.skLink){(navigator.clipboard?navigator.clipboard.writeText(location.href):Promise.reject()).then(()=>C.toast('Đã chép địa chỉ. Em dán vào '+(IOS?'Safari':'Chrome')+' nhé.')).catch(()=>prompt('Em chép địa chỉ này:',location.href));return}
 if(D.skNext){const all=[...document.querySelectorAll('#sk .q')],cur=b.closest('.q'),nx=all[all.indexOf(cur)+1];if(nx){nx.scrollIntoView({behavior:'smooth',block:'center'});nx.classList.add('flash');setTimeout(()=>nx.classList.remove('flash'),1400)}else C.toast('Đây là câu cuối rồi.');return}
 if(D.skRecw){recToggle(D.skRecw,true,url=>{WHOLE[D.skRecw]=url});return}
 if(D.skAnim){const w=WR['hz-'+D.skAnim];if(w){w.cancelQuiz&&w.cancelQuiz();w.animateCharacter()}return}
 if(D.skQuiz){const id=D.skQuiz,w=WR['hz-'+id];if(!w)return;w.showOutline();w.hideCharacter();
  w.quiz({showHintAfterMisses:2,onComplete:({totalMistakes})=>{const sc=Math.max(.4,Math.round((1-totalMistakes*.15)*100)/100);const prev=s.a[id];
   if(!prev||sc>=prev.sc)record(n,k,id,{v:totalMistakes,sc});C.toast(totalMistakes?`Xong! Sai ${totalMistakes} nét.`:'Tuyệt! Đúng hết các nét.');setTimeout(refresh,900)}});return}
});
document.addEventListener('input',e=>{const t=e.target;if(!t.dataset||!t.dataset.skTxt)return;const[n,k]=ctxOf(t);const s=st(n,k);s.draft=s.draft||{};s.draft[t.dataset.skTxt]=t.value.slice(0,200);saveSoon()});

const _item=item;
item=function(n,k,it,id,num){
 if(HIDE){const S0=st(n,k),U=units(it,id),keep={};U.forEach(u=>{keep[u]=S0.a[u];delete S0.a[u]});let h;try{h=_item(n,k,it,id,num)}finally{U.forEach(u=>{if(keep[u])S0.a[u]=keep[u]})}
  if(!TXT.includes(it.type))U.forEach(u=>{const x=keep[u];if(x&&x.v!=null)h=h.replace(new RegExp(`class="([^"]*)"((?:(?!<button)[^>])*data-sk-pick="${u.replace(/[-]/g,'\\-')}\\|${String(x.v)}")`),'class="$1 sel"$2')});
  return h}
 let h=_item(n,k,it,id,num);
 return h};

window.YaoSkills={
 init(ctx){C=ctx},
 HALLS:SKH,
 load,
 has:(n,k)=>SKH.includes(k)&&!!(DATA[n]&&DATA[n].halls&&DATA[n].halls[k]),
 known:n=>DATA[n]!==undefined,
 render:(n,k)=>{const h=body(n,k);if(h!=null)setTimeout(mount,0);return h},
 score:(n,k)=>{const s=(C.S().sk||{})[n];return s&&s[k]?{best:s[k].best,last:s[k].last}:null},
 mount
};
})();
