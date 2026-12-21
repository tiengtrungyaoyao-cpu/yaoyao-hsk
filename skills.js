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
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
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
function speechScore(it,heard){const hs=[].concat(heard).filter(Boolean);if(!hs.length)return 0;let best=0;
 hs.forEach(h=>{let s=0;
  if(it.type==='say')s=bump(sim(h,it.zh),.88);
  else if(it.type==='passage-line')s=bump(sim(h,it.t),.85);
  else if(it.type==='ask')s=bump(Math.max(0,...(it.acc||[it.model]).map(a=>sim(h,a))),.8);
  else if(it.type==='chat'){if(it.prefix&&it.prefix.some(p=>norm(h).startsWith(norm(p))&&norm(h).length>norm(p).length))s=1;
   else s=bump(Math.max(0,...(it.acc||[it.model]).map(a=>sim(h,a))),.8)}
  else if(it.type==='picsay')s=Math.max(keyScore(h,it.keys),bump(sim(h,it.model),.8));
  best=Math.max(best,s)});return best}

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
const starN=sc=>sc>=.9?3:sc>=.7?2:sc>0?1:0;
const STARMSG=['Chưa nghe rõ, em nghe mẫu rồi nói lại nhé.','Cố thêm chút nữa: nghe mẫu rồi nói lại nhé.','Tốt lắm! Chữ đỏ: bấm vào để nghe rồi đọc lại.','Tuyệt vời! 太棒了！'];
const stars=(sc,cap)=>{const k=Math.min(starN(sc),cap?2:3);return `<div class="sk-stars" role="img" aria-label="${k} sao">${[0,1,2].map(i=>`<span class="${i<k?'on':''}">★</span>`).join('')}</div><div class="sk-smsg">${STARMSG[k]}</div>`};
function marks(t,h){const T=[...String(t||'')],H=[...norm(h)],idx=[],tn=[];T.forEach((c,i)=>{const x=norm(c);if(x){idx.push(i);tn.push(x)}});
 const m=tn.length,n=H.length,D=Array.from({length:m+1},()=>new Array(n+1).fill(0));
 for(let i=m-1;i>=0;i--)for(let j=n-1;j>=0;j--)D[i][j]=tn[i]===H[j]?D[i+1][j+1]+1:Math.max(D[i+1][j],D[i][j+1]);
 const ok=new Set();let i=0,j=0;while(i<m&&j<n){if(tn[i]===H[j]){ok.add(idx[i]);i++;j++}else if(D[i+1][j]>=D[i][j+1])i++;else j++}
 return T.map((c,k)=>!norm(c)?`<span class="ch p">${esc(c)}</span>`:ok.has(k)?`<span class="ch ok">${esc(c)}</span>`:`<button type="button" class="ch no" data-sk-say="${esc(c)}" aria-label="Nghe chữ ${esc(c)}">${esc(c)}</button>`).join('')}
const spoke=(a,t)=>!a?'':`<div class="sk-res">${stars(a.sc,t&&a.heard!=null&&/class="ch no"/.test(marks(t,a.heard)))}${a.self!=null&&a.rec?`<audio controls src="${esc(a.rec)}"></audio>`:''}</div>`;
const mineBtn=id=>MINE[id]?`<button type="button" class="sk-play" data-sk-play="${esc(MINE[id])}"><span aria-hidden="true">▶</span> Giọng em</button>`:'';
const nextBtn=id=>`<button type="button" class="sk-next" data-sk-next="${esc(id)}">Câu tiếp ›</button>`;
function heardBox(a){if(!a)return '';if(a.self!=null)return `<div class="fb ${a.sc>=.9?'ok':a.sc>=.6?'mid':'no'}"><b>Em tự chấm: ${pct(a.sc)}/100</b>${a.rec?`<audio controls src="${esc(a.rec)}"></audio>`:''}</div>`;
 return `<div class="fb ${a.sc>=.9?'ok':a.sc>=.6?'mid':'no'}"><b>${pct(a.sc)}/100</b> · Máy nghe được: <span class="zh">${esc(a.heard||'(không rõ)')}</span>${a.sc<.9?'<br><small>Bấm 🎤 nói lại để cải thiện điểm.</small>':''}</div>`}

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
 case 'lpic':return `<div class="q">${head(playBtn(au,'Nghe câu'))}<div class="sk-pics">${it.opts.map((p,i)=>{let c='';if(a){if(i===it.ans)c=' ok';else if(a.v===i)c=' no'}return `<button type="button" class="sk-pbtn${c}" ${a?'disabled':''} data-sk-pick="${id}|${i}" aria-label="Tranh ${'ABC'[i]}"><span class="lt">${'ABC'[i]}</span>${pic(n,p)}</button>`}).join('')}</div>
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
 case 'say':return `<div class="q sk-sp">${head()}<div class="sk-say">${PY?`<div class="py">${esc(it.p)}</div>`:''}<div class="zh big">${a&&a.heard!=null?marks(it.zh,a.heard):esc(it.zh)}</div><div class="vi">${esc(it.vi||'')}</div></div>
  ${spoke(a,it.zh)}<div class="row sk-acts">${playBtn(au,'Giọng mẫu')}${mineBtn(id)}${micBtns(id,a?'Nói lại':'Nói')}${a?nextBtn(id):''}</div></div>`;
 case 'chat':return `<div class="q sk-chat">${head()}<div class="bub yy"><img src="img/nv/av/yaoyao.webp" alt=""><div><div class="zh">${esc(it.zh)}</div>${PY?`<small class="py">${esc(it.p)}</small>`:''}<div>${playBtn(au,'Nghe')}</div></div></div>
  ${it.pic?pic(n,it.pic,'sm'):''}<div class="bub me">${a?`<div class="zh">${esc(a.heard||'🎙')}</div>`:'<div class="hint">Đến lượt em trả lời…</div>'}<div class="row">${micBtns(id,'Trả lời')}</div></div>
  ${a?heardBox(a)+`<div class="sk-model">Câu trả lời mẫu: <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small>${it.ex?`<br><small>${esc(it.ex)}</small>`:''}</div>`:''}</div>`;
 case 'mcq':{const long=it.opts.some(o=>String(o).length>6);
  return `<div class="q">${head((it.au?playBtn(au,it.al||'Nghe'):'')+(it.zh?`<span class="zh big">${esc(it.zh)}</span>`:'')+(it.q?`<span>${esc(it.q)}</span>`:''))}${it.zh&&PY&&it.qp?`<div class="py">${esc(it.qp)}</div>`:''}${it.pic?pic(n,it.pic,'sm'):''}
  <div class="${long?'sk-list':'opts'}">${it.opts.map((o,i)=>{let c='';if(a){if(i===it.ans)c=' ok';else if(a.v===i)c=' no'}return `<button type="button" class="opt${long?' left':''}${c}" ${a?'disabled':''} data-sk-pick="${id}|${i}">${long?`<b>${'ABCD'[i]}</b> `:''}<span class="${it.vi?'':'zh'}">${esc(o)}</span>${PY&&it.op?`<small class="py">${esc(it.op[i])}</small>`:''}</button>`}).join('')}</div>
  ${a?fb(a.sc===1,esc(it.ex||'')):''}</div>`}
 case 'ask':return `<div class="q sk-chat">${head()}<div class="bub yy"><img src="img/nv/av/${esc((castOf(n)[it.s]||{}).av||'yaoyao')}.webp" alt=""><div><div class="zh">${esc(it.zh)}</div>${PY?`<small class="py">${esc(it.p)}</small>`:''}<div>${playBtn(au,'Nghe',it.zh)}</div></div></div>
  ${a?heardBox(a)+`<div class="sk-model">Câu hỏi mẫu: <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small></div>`:''}<div class="row sk-acts">${mineBtn(id)}${micBtns(id,a?'Hỏi lại':'Nói câu hỏi')}${a?nextBtn(id):''}</div></div>`;
 case 'picsay':return `<div class="q sk-sp">${head(it.q?`<span class="sk-task">${esc(it.q)}</span>`:'')}${pic(n,it.pic)}${spoke(a)}
  ${a?`<div class="sk-model">Câu mẫu: <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small></div>`:''}<div class="row sk-acts">${it.au?playBtn(C.CONTENT+it.au,'Giọng mẫu'):''}${mineBtn(id)}${micBtns(id,a?'Nói lại':'Nói')}${a?nextBtn(id):''}</div></div>`;
 case 'passage':{const show=VI[id],multi=new Set(it.lines.map(l=>l.s)).size>1;
  return `<div class="q sk-psg"><div class="qh"><span class="qn">${num}</span><span class="zh big">${esc(it.title||'')}</span></div>
  <div class="row">${playBtn(au,'Đọc mẫu cả đoạn')}${DATA[n]&&DATA[n].noPy?'':`<button type="button" class="sk-tog${PY?' on':''}" data-sk-py="1">Phiên âm: ${PY?'bật':'tắt'}</button>`}<button type="button" class="sk-tog${show?' on':''}" data-sk-vi="${id}">Nghĩa: ${show?'bật':'tắt'}</button></div>
  <ol class="sk-lines">${it.lines.map((l,g)=>{const u=id+'-'+g,x=s.a[u];return `<li>${PY?`<div class="py">${esc(l.p)}</div>`:''}<div class="zh txt">${multi?`<span class="who">${esc(who(n,l.s))}：</span>`:''}${x&&x.heard!=null?marks(l.t,x.heard):esc(l.t)}</div>${show?`<div class="vi">${esc(l.vi)}</div>`:''}
   <div class="row">${playBtn(l.au?C.CONTENT+l.au:'','Mẫu')}${mineBtn(u)}${micBtns(u,x?'Đọc lại':'Em đọc')}</div>${x?`<div class="sk-res sm">${stars(x.sc,x.heard!=null&&/class="ch no"/.test(marks(l.t,x.heard)))}</div>`:''}</li>`}).join('')}</ol>
  ${CAN_REC?`<div class="sk-whole"><b>Ghi âm cả đoạn</b> để tự nghe lại: ${RECW===id?`<button type="button" class="sk-mic on" data-sk-recw="${id}">■ Dừng</button>`:`<button type="button" class="sk-mic" data-sk-recw="${id}">⏺ Ghi âm</button>`}${WHOLE[id]?`<audio controls src="${esc(WHOLE[id])}"></audio>`:''}</div>`:''}</div>`}
 case 'rtf':return `<div class="q">${head(`<span class="zh big">${esc(it.zh)}</span>`)}${PY?`<div class="py">${esc(it.p)}</div>`:''}
  <div class="tfb">${[true,false].map(b=>{let c='';if(a){if(b===it.ans)c=' ok';else if(a.v===b)c=' no'}return `<button type="button" class="opt${c}" ${a?'disabled':''} data-sk-pick="${id}|${b}">${b?'✓ Đúng':'✗ Sai'}</button>`}).join('')}</div>${a?fb(a.sc===1,esc(it.ex||'')):''}</div>`;
 case 'rq':case 'picw':case 'tr':case 'rw':{const hd=it.type==='rq'?`<span class="zh big">${esc(it.zh)}</span>`:it.type==='tr'?`<span class="sk-vi">${esc(it.vi)}</span>`:it.type==='rw'?`<span class="zh big">${esc(it.zh)}</span>`:esc(it.q||'');
  return `<div class="q">${head(hd)}${(it.type==='rq'||it.type==='rw')&&PY&&it.p?`<div class="py">${esc(it.p)}</div>`:''}${it.type==='rw'?`<p class="sk-ask">${esc(it.task||'')}</p>`:''}${it.pic?pic(n,it.pic):''}
  <textarea class="zh" rows="2" data-sk-txt="${id}" ${a?'disabled':''} placeholder="Gõ chữ Hán ở đây">${esc(a?a.v:(s.draft||{})[id]||'')}</textarea>
  ${a?fb(a.sc===1,`Đáp án tham khảo: <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small>${it.ex?'<br>'+esc(it.ex):''}`,a.sc>0):HIDE?'':`<button type="button" class="btn ghost" data-sk-check="${id}">Kiểm tra</button>`}</div>`}
 case 'card':{const f=castOf(n)[it.from]||{},show=VI[id];
  return `<div class="sk-card"><div class="sk-card-h">${f.av?`<img src="img/nv/av/${esc(f.av)}.webp" alt="">`:''}<span>Tin nhắn · <b class="zh">${esc(f.zh||'')}</b> → <b class="zh">${esc(it.to||'')}</b></span></div>${PY&&it.p?`<div class="py">${esc(it.p)}</div>`:''}<div class="zh sk-card-t">${esc(it.zh)}</div>${show?`<div class="vi">${esc(it.vi||'')}</div>`:''}<div class="row"><button type="button" class="sk-tog${show?' on':''}" data-sk-vi="${id}">Nghĩa: ${show?'bật':'tắt'}</button></div></div>`}
 case 'mc':{const zq=it.zh?(PY&&it.p?`<div class="py">${esc(it.p)}</div>`:'')+`<div class="zh big sk-mq-t">${esc(it.zh).replace(/___/g,'<span class="blank">&nbsp;</span>')}</div>`:'';const A='ABCD';
  return `<div class="q">${head((it.au?playBtn(C.CONTENT+it.au,it.listen||'Nghe'):'')+(it.q?`<span class="sk-task">${esc(it.q)}</span>`:''))}${it.pic?pic(n,it.pic):''}${zq}
  <div class="${it.opts.some(o=>String(o).length>8)?'sk-list':'opts'}">${it.opts.map((o,i)=>{let c='';if(a){if(i===it.ans)c=' ok';else if(a.v===i)c=' no'}return `<button type="button" class="opt${it.opts.some(o=>String(o).length>8)?' left':''}${c}" ${a?'disabled':''} data-sk-pick="${id}|${i}">${it.opts.some(o=>String(o).length>8)?`<b>${A[i]}</b> `:''}<span class="${CJK.test(o)?'zh':''}">${esc(o)}</span>${PY&&it.op&&it.op[i]?`<small class="py">${esc(it.op[i])}</small>`:''}</button>`}).join('')}</div>
  ${a?fb(a.sc===1,(it.full?`<span class="zh">${esc(it.full)}</span> ${it.fp?`<small>${esc(it.fp)}</small>`:''}${it.ex?' · ':''}`:'')+esc(it.ex||'')):''}</div>`}
 case 'seq':{const pick=(s.ord||{})[id]||[];const ord=shuffle(it.lines.map((_,i)=>i),id.length*3+it.lines.length*11);
  return `<div class="q">${head('<span class="sk-task">Chạm các câu theo đúng thứ tự hội thoại</span>')}
  <div class="sk-seq">${a&&!HIDE?it.lines.map(l=>lineHTML(n,l,true)).join(''):pick.length?pick.map(i=>lineHTML(n,it.lines[i],false)).join(''):'<span class="hint">Chọn câu thứ nhất…</span>'}</div>
  ${a&&!HIDE?fb(a.sc===1,esc(it.ex||'')):`<div class="sk-list">${ord.map(i=>`<button type="button" class="opt left" ${pick.includes(i)?'disabled':''} data-sk-tile="${id}|${i}"><span class="zh">${esc(who(n,it.lines[i].s))}：${esc(it.lines[i].t)}</span></button>`).join('')}<button type="button" class="tile undo" data-sk-untile="${id}">Xoá câu cuối</button></div>`}</div>`}
 case 'match':{const L='ABCD'.slice(0,it.pairs.length).split(''),ord=shuffle(it.pairs.map((_,i)=>i),id.length+it.pairs.length*7);
  return `<div class="q">${head('Chọn câu trả lời (A–D) cho mỗi câu hỏi')}<div class="sk-ans">${ord.map((pi,j)=>`<div><b>${L[j]}</b> <span class="zh">${esc(it.pairs[pi][1])}</span>${PY&&it.pp?`<small class="py">${esc(it.pp[pi][1])}</small>`:''}</div>`).join('')}</div>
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
function micBtns(id,label,big){if(SR)return mic(id,label,big);
 if(CAN_REC)return REC===id?`<button type="button" class="sk-mic on" data-sk-rec="${esc(id)}">■ Dừng</button>`:`<button type="button" class="sk-mic" data-sk-rec="${esc(id)}">⏺ Ghi âm ${label?'· '+label:''}</button>`;
 return '<small>Máy này chưa hỗ trợ micro trên web. Em mở bằng Chrome hoặc Safari mới nhất nhé.</small>'}
function shuffle(arr,seed){const a=arr.slice();let x=seed||1;for(let i=a.length-1;i>0;i--){x=(x*9301+49297)%233280;const j=Math.floor(x/233280*(i+1));[a[i],a[j]]=[a[j],a[i]]}
 if(a.every((v,i)=>v===arr[i])&&a.length>1)a.push(a.shift());return a}

/* Trò chuyện cùng YAOYAO: hiện như nhắn tin, trả lời xong câu này mới hiện câu hỏi sau; chấm đúng ý (prefix/acc) */
function chatThread(n,k,p,pi){const s=st(n,k);let out='',open=true;
 p.items.forEach((it,ii)=>{if(!open)return;const id=pi+'-'+ii,a=s.a[id],au=it.au?C.CONTENT+it.au:'';
  out+=(it.q?`<div class="sk-task">${esc(it.q)}</div>`:'')+`<div class="bub yy"><img src="img/nv/av/yaoyao.webp" alt=""><div><div class="zh">${esc(it.zh)}</div>${PY?`<small class="py">${esc(it.p)}</small>`:''}<div>${playBtn(au,'Nghe',it.zh)}</div></div></div>${it.pic?pic(n,it.pic,'sm'):''}`;
  if(a){const v=a.sc>=.8?['ok','Trả lời đúng ý ✓']:a.sc>=.5?['mid','Gần đúng ý']:['no','Chưa đúng ý, em xem câu mẫu rồi nói lại nhé'];
   out+=`<div class="bub me ${v[0]}"><div class="zh">${esc(a.heard||'🎙')}</div><div class="vd">${v[1]}</div>${a.self!=null&&a.rec?`<audio controls src="${esc(a.rec)}"></audio>`:''}<div class="row">${mineBtn(id)}${micBtns(id,'Nói lại')}</div>
    <div class="sk-model">Mẫu: <span class="zh">${esc(it.model)}</span> <small>${esc(it.mp||'')}</small>${it.ex?`<br><small>${esc(it.ex)}</small>`:''}</div></div>`}
  else{out+=`<div class="sk-turn">${micBtns(id,'Trả lời',true)}<small>${SR?'Bấm rồi trả lời · tự dừng khi em im lặng':'Bấm để ghi âm câu trả lời'}</small>${!SR&&SELF[id]?rateBox(id):''}</div>`;open=false}});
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
 let num=0;
 return `<div id="sk" data-n="${esc(n)}" data-k="${k}">${top}${H.cast?castStrip(n,H.cast):''}
 ${(k==='luan-dao'||k==='tang-thu')&&!SR?`<div class="note">${CAN_REC?'Máy này không chấm giọng nói tự động được: em ghi âm, nghe lại rồi tự chấm. Chấm tự động chạy trên Chrome (Android, máy tính) và Safari (iPhone).':'Máy này chưa dùng được micro trên web.'}</div>`:''}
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
 const parts=H.parts.map((p,pi)=>`<div class="part"><h3>${esc(p.t)}</h3>${p.hsk?`<span class="sk-hsk">${esc(p.hsk)}</span>`:''}${p.note?`<p class="sk-note">${esc(p.note)}</p>`:''}${p.items.map((it,ii)=>{if(it.type!=='card')num++;return item(n,k,it,pi+'-'+ii,num)}).join('')}</div>`).join('');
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

/* ---------- nhận dạng giọng nói ---------- */
/* Sửa 10/12/2026: câu thứ hai trở đi không nhận. Nguyên nhân: lượt nghe trước chưa đóng hẳn (LISTEN còn giữ)
   thì mọi lần bấm mic sau chỉ tắt nó; Safari iPhone kẹt micro với kiểu nghe liên tục.
   Cách làm mới: mỗi lượt một bộ nghe riêng; bấm mic câu khác thì huỷ lượt cũ và mở lượt mới ngay;
   có hẹn giờ cứu nếu trình duyệt không báo kết thúc; Safari nghe từng đoạn rồi tự mở lại để câu dài không bị cắt. */
const IOS=/iP(hone|ad|od)/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
const SAFARI=IOS||(/Safari/.test(navigator.userAgent)&&!/Chrome|Chromium|Android|Edg/.test(navigator.userAgent));
let LISTEN=null;
/* iPhone: bộ nghe trước phải tắt hẳn mới mở được bộ nghe mới (câu thứ hai không nhận) — 18/12/2026 */
let LASTREC=null,LASTEND=0;
function listen(n,k,id,btn){
 if(LISTEN){const same=LISTEN.id===id;LISTEN.end(!same);if(same)return}
 const it=find(n,k,id.split('-').length>2&&k!=='luyen-cong'?id.split('-').slice(0,2).join('-'):id);if(!it)return;
 let target=it;if(it.type==='passage'){const g=+id.split('-')[2];target={type:'passage-line',t:it.lines[g].t}}
 /* tự dừng khi im lặng ~2,2 giây hoặc hết thời gian theo độ dài câu (8 giây + 0,7 giây mỗi chữ, tối đa 40 giây) */
 const tl=norm(target.zh||target.t||target.model||((target.acc||[])[0])||'').length;
 const LIMIT=Math.min(40000,8000+tl*700),t0=Date.now();
 /* Safari iPhone đôi khi trả đoạn sau đã gồm cả đoạn trước: ghép mà không lặp */
 const join=a=>a.reduce((o,t)=>o&&t.startsWith(o)?t:o+t,'');
 let done=[],finals=[],interim='',quiet=0,over=false,rec=null,stopping=false,tries=0;
 try{if(AU)AU.pause();speechSynthesis.cancel()}catch(e){}
 btn.classList.add('on');btn.innerHTML=btn.classList.contains('big')?'<span aria-hidden="true">■</span>':'<span aria-hidden="true">●</span> Đang nghe… nói xong bấm để dừng';
 const live=()=>{if(btn.parentNode.parentNode.querySelector('.sk-live'))return;const h=document.createElement('div');h.className='sk-live';h.innerHTML='<i></i><i></i><i></i> <span>Máy đang nghe em…</span>';btn.parentNode.after(h)};live();
 const DUAL=CAN_REC&&!IOS&&!/Android|Mobi/i.test(navigator.userAgent);let mr=null,chunks=[];
 if(DUAL)navigator.mediaDevices.getUserMedia({audio:true}).then(sm=>{if(over){sm.getTracks().forEach(t=>t.stop());return}mr=new MediaRecorder(sm);mr.ondataavailable=e=>{if(e.data&&e.data.size)chunks.push(e.data)};
  mr.onstop=()=>{sm.getTracks().forEach(t=>t.stop());if(chunks.length&&!mr._cancel){if(MINE[id])URL.revokeObjectURL(MINE[id]);MINE[id]=URL.createObjectURL(new Blob(chunks,{type:mr.mimeType||'audio/webm'}));refresh()}};mr.start()}).catch(()=>{});
 const S={id,end:null};LISTEN=S;
 const finish=(cancel)=>{if(over)return;
  /* iPhone thường chỉ trả chữ khi đã dừng nghe: dừng rồi chờ tối đa 1,5 giây lấy kết quả cuối (18/12/2026) */
  if(!cancel&&rec&&!stopping){stopping=true;clearTimeout(quiet);rec.onend=()=>finish(false);rec.onerror=null;try{rec.stop()}catch(e){}setTimeout(()=>finish(false),1500);return}
  over=true;clearTimeout(to);clearTimeout(quiet);clearTimeout(rescue);
  if(mr&&mr.state==='recording'){mr._cancel=!!cancel;try{mr.stop()}catch(e){}}
  if(rec){rec.onresult=rec.onerror=rec.onend=null;try{cancel?rec.abort():rec.stop()}catch(e){}}
  if(LISTEN===S)LISTEN=null;
  if(cancel){refresh();return}
  const segs=done.concat(finals);const best=segs.map(a=>a[0]);let all=[];
  if(best.length){all.push(join(best)+interim);segs.forEach((a,i)=>a.slice(1).forEach(alt=>{const c=best.slice();c[i]=alt;all.push(join(c)+interim)}))}
  else if(interim)all=[interim];
  all=[...new Set(all.map(x=>x.trim()).filter(Boolean))];
  if(all.length){const sc=speechScore(target,all);const heard=all.reduce((b,x)=>speechScore(target,[x])>speechScore(target,[b])?x:b,all[0]);const prev=st(n,k).a[id];
   if(!prev||prev.sc==null||sc>=prev.sc)record(n,k,id,{heard,sc});else C.toast('Lần này '+starN(sc)+' sao, giữ lần tốt hơn ('+starN(prev.sc)+' sao).');
   if(it.type==='chat'&&!prev){const[pi,ii]=id.split('-').map(Number),nx=find(n,k,pi+'-'+(ii+1));if(nx&&nx.type==='chat'&&nx.au)setTimeout(()=>play(C.CONTENT+nx.au),400)}}
  else C.toast('Chưa nghe thấy tiếng, em bấm 🎤 nói lại to và rõ hơn nhé.');
  refresh()};
 S.end=cancel=>finish(cancel);
 const to=setTimeout(()=>finish(false),LIMIT);
 const rescue=setTimeout(()=>finish(false),LIMIT+4000);
 const start=()=>{
  rec=new SR();const me=rec;LASTREC=me;me.addEventListener('end',()=>{LASTEND=Date.now();if(LASTREC===me)LASTREC=null});rec.lang='zh-CN';rec.interimResults=true;rec.maxAlternatives=3;rec.continuous=!SAFARI;
  rec.onresult=e=>{finals=[];interim='';
   for(let i=0;i<e.results.length;i++){const R=e.results[i];if(R.isFinal){const alts=[];for(let j=0;j<R.length;j++)alts.push(R[j].transcript);finals.push(alts)}else interim+=R[0].transcript}
   
   clearTimeout(quiet);quiet=setTimeout(()=>finish(false),interim?3500:2200)};
  rec.onerror=e=>{if(e.error==='not-allowed'||e.error==='service-not-allowed'){C.toast('Em cho phép web dùng micro rồi thử lại nhé.');finish(true)}
   else if(e.error==='network'){C.toast('Chấm giọng nói cần mạng, em kiểm tra kết nối nhé.');finish(true)}
   else if(e.error==='audio-capture'){C.toast('Micro đang bận. Em đóng ứng dụng khác đang dùng micro rồi thử lại nhé.');finish(true)}};
  rec.onend=()=>{if(over)return;
   /* Safari dừng sau mỗi đoạn: giữ đoạn đã nghe, mở lại nếu còn thời gian và chưa im lặng đủ lâu */
   done=done.concat(finals);finals=[];
   if(SAFARI&&Date.now()-t0<LIMIT-1000&&(done.length||interim||tries<25)){tries++;const keep=interim;interim='';if(keep)done.push([keep]);setTimeout(()=>{if(over)return;try{start()}catch(e){finish(false)}},IOS?300:0)}
   else finish(false)};
  rec.start()};
 const go=()=>{if(over||rec)return;try{start()}catch(e){finish(true)}};
 const wait=LASTREC?700:Math.max(0,400-(Date.now()-LASTEND));
 if(LASTREC){const old=LASTREC;old.addEventListener('end',()=>setTimeout(go,150),{once:true});try{old.abort()}catch(e){}setTimeout(()=>{if(!rec)go()},wait)}
 else if(IOS&&wait>0)setTimeout(go,wait);else go()}

/* ---------- ghi âm (máy không có nhận dạng) ---------- */
let REC=null,RECW=null,MR=null;const WHOLE={};
async function recToggle(id,whole,done){if(MR&&MR.state==='recording'){MR.stop();return}
 try{const stream=await navigator.mediaDevices.getUserMedia({audio:true});const chunks=[];MR=new MediaRecorder(stream);
  MR.ondataavailable=e=>chunks.push(e.data);MR.onstop=()=>{stream.getTracks().forEach(t=>t.stop());const url=URL.createObjectURL(new Blob(chunks,{type:MR.mimeType||'audio/webm'}));MR=null;if(whole){RECW=null}else REC=null;done(url);refresh()};
  MR.start();if(whole)RECW=id;else REC=id;refresh()}catch(e){C.toast('Em cho phép web dùng micro rồi thử lại nhé.')}}
const SELF={};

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
 if(D.skNext){const all=[...document.querySelectorAll('#sk .q')],cur=b.closest('.q'),nx=all[all.indexOf(cur)+1];if(nx){nx.scrollIntoView({behavior:'smooth',block:'center'});nx.classList.add('flash');setTimeout(()=>nx.classList.remove('flash'),1400)}else C.toast('Đây là câu cuối rồi.');return}
 if(D.skRec){const id=D.skRec;recToggle(id,false,url=>{SELF[id]=url;st(n,k).rate=id});return}
 if(D.skRate){const[id,v]=D.skRate.split('|');record(n,k,id,{self:1,sc:+v,rec:SELF[id]||''});refresh();return}
 if(D.skRecw){recToggle(D.skRecw,true,url=>{WHOLE[D.skRecw]=url});return}
 if(D.skAnim){const w=WR['hz-'+D.skAnim];if(w){w.cancelQuiz&&w.cancelQuiz();w.animateCharacter()}return}
 if(D.skQuiz){const id=D.skQuiz,w=WR['hz-'+id];if(!w)return;w.showOutline();w.hideCharacter();
  w.quiz({showHintAfterMisses:2,onComplete:({totalMistakes})=>{const sc=Math.max(.4,Math.round((1-totalMistakes*.15)*100)/100);const prev=s.a[id];
   if(!prev||sc>=prev.sc)record(n,k,id,{v:totalMistakes,sc});C.toast(totalMistakes?`Xong! Sai ${totalMistakes} nét.`:'Tuyệt! Đúng hết các nét.');setTimeout(refresh,900)}});return}
});
document.addEventListener('input',e=>{const t=e.target;if(!t.dataset||!t.dataset.skTxt)return;const[n,k]=ctxOf(t);const s=st(n,k);s.draft=s.draft||{};s.draft[t.dataset.skTxt]=t.value.slice(0,200);saveSoon()});

/* tự chấm khi không có nhận dạng: chèn nút sau khi ghi âm */
const _item=item;
item=function(n,k,it,id,num){
 if(HIDE){const S0=st(n,k),U=units(it,id),keep={};U.forEach(u=>{keep[u]=S0.a[u];delete S0.a[u]});let h;try{h=_item(n,k,it,id,num)}finally{U.forEach(u=>{if(keep[u])S0.a[u]=keep[u]})}
  if(!TXT.includes(it.type))U.forEach(u=>{const x=keep[u];if(x&&x.v!=null)h=h.replace(new RegExp(`class="([^"]*)"((?:(?!<button)[^>])*data-sk-pick="${u.replace(/[-]/g,'\\-')}\\|${String(x.v)}")`),'class="$1 sel"$2')});
  return h}
 let h=_item(n,k,it,id,num);
 if(!SR&&['say','chat','picsay','ask'].includes(it.type)&&SELF[id]&&!st(n,k).a[id])h=h.replace(/<\/div>$/,rateBox(id)+'</div>');
 if(!SR&&it.type==='passage')it.lines.forEach((_,g)=>{const u=id+'-'+g;if(SELF[u]&&!st(n,k).a[u])h=h.replace(`data-sk-rec="${u}"`,`data-sk-rec="${u}"`).replace(new RegExp(`(<button[^>]*data-sk-rec="${u}"[^>]*>[^<]*</button>)`),`$1${rateBox(u)}`)});
 return h};
function rateBox(id){return `<div class="sk-rate"><audio controls src="${esc(SELF[id])}"></audio><span>Em nghe lại và tự chấm:</span><button type="button" class="opt" data-sk-rate="${id}|1">Tốt</button><button type="button" class="opt" data-sk-rate="${id}|0.7">Khá</button><button type="button" class="opt" data-sk-rate="${id}|0.4">Chưa tốt</button></div>`}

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
