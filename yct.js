/* Khu YCT Thiếu nhi (小仙童) — tách riêng khỏi web HSK để sửa cho trẻ không ảnh hưởng lớp HSK.
   Nội dung: content/yct-1/index.json (danh sách bài) và content/yct-1/on-tap.json (bài ôn tập; dựng bằng tools/yct1_on_tap.py).
   Tài khoản, cấp quyền cuốn (yct-1) và tiến độ (progress_book) dùng chung với web HSK. */
(()=>{
const BOOK='yct-1',DIR='content/yct-1/',MED=DIR+'media/';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],app=$('#app');
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const shuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
let D,IDX,LOP=null,msg='',ME=null,AUTH='out',KEY='yaoyao-yct-1',S={st:{},vi:true};
const load=()=>{try{S={st:{},vi:true,...JSON.parse(localStorage.getItem(KEY)||'{}')}}catch(e){}};
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}if(ME&&sb){clearTimeout(save.t);const uid=ME.id;save.t=setTimeout(()=>sb.from('progress_book').upsert({user_id:uid,book:BOOK,data:{st:S.st},updated_at:new Date().toISOString()}).then(r=>r.error&&console.warn(r.error)),1000)}};
/* ---------- tài khoản: như web HSK ---------- */
let sb=null;try{sb=window.supabase&&window.supabase.createClient?window.supabase.createClient('https://faukbyxmsroukamtfiyk.supabase.co','sb_publishable_FK8f_hQBIHjab01i14EhUQ_LrdgliEE'):null}catch(e){}
const booksOf=(p,cb)=>{const a=Array.isArray(p.books)?p.books:[],off=a.filter(x=>x[0]==='!').map(x=>x.slice(1));return [...a.filter(x=>x[0]!=='!'),cb].filter(b=>b&&!off.includes(b))};
const staff=p=>p.role==='teacher'||p.role==='admin'||p.class_code==='GIAOVIEN';
/* Bé vào bằng mã lớp, không cần tài khoản (cô chốt 27/12/2026). Hàm yct_vao_lop: supabase/9-yct-ma-lop.sql. Số sao lưu trên máy của bé, theo mã lớp. */
const LK='yct-lop',nho=v=>{try{if(v===undefined)return JSON.parse(localStorage.getItem(LK)||'null');v?localStorage.setItem(LK,JSON.stringify(v)):localStorage.removeItem(LK)}catch(e){return null}};
async function vaoLop(code,tuNho){code=String(code||'').trim().toUpperCase();msg='';if(!/^[A-Z0-9-]{3,20}$/.test(code)){msg='Mã lớp chưa đúng. Con xem lại nhé.';return false}
 let r;try{r=await sb.rpc('yct_vao_lop',{p_code:code})}catch(e){r={error:e}}
 if(r.error){console.warn(r.error);const cu=nho();if(tuNho&&cu&&cu.code===code)r={data:cu.name};else{msg=/yct_vao_lop|PGRST202/.test((r.error.message||'')+(r.error.code||''))?'Cô chưa bật phần mã lớp. Bố mẹ nhắn cô giúp con nhé.':'Mạng đang yếu, con thử lại nhé.';return false}}
 if(!r.data){msg='Không có lớp này. Con xem lại mã nhé.';if(tuNho)nho(null);return false}
 LOP={code,name:r.data};nho(LOP);KEY='yaoyao-yct-1:lop:'+code;load();vb();AUTH='in';return true}
const thuMa=async()=>{const u=new URLSearchParams(location.search).get('lop'),c=u||(nho()||{}).code;if(u)history.replaceState(null,'',location.pathname+location.hash);return c?vaoLop(c,!u):false};
async function boot(ss){
 if(!ss){ME=null;if(LOP)return;AUTH='wait';route();if(!await thuMa())AUTH='out';route();return}
 if(ME&&ME.id===ss.user.id)return;AUTH='wait';route();
 LOP=null;const uid=ss.user.id,{data:p}=await sb.from('profiles').select('*').eq('id',uid).maybeSingle();
 if(!p){AUTH='out';route();return}
 const{data:c}=await sb.from('classes').select('book').eq('code',p.class_code).maybeSingle();
 ME=p;KEY='yaoyao-yct-1:'+uid;load();
 const{data:pr}=await sb.from('progress_book').select('data').eq('user_id',uid).eq('book',BOOK).maybeSingle();
 for(const k in (pr&&pr.data&&pr.data.st)||{})S.st[k]=Math.max(S.st[k]||0,pr.data.st[k]);
 AUTH=p.active===false?'lock':staff(p)||booksOf(p,c&&c.book).includes(BOOK)?'in':'no';if(AUTH==='no'){ME=null;if(!await thuMa())AUTH='no'}route()}
/* ---------- âm ---------- */
let AU=null,CTX=null,run=0;
const play=p=>new Promise(r=>{if(AU){AU.pause();AU._r&&AU._r()}if(!p)return r();const a=AU=new Audio(MED+p);a._r=r;a.onended=a.onerror=()=>r();a.play().catch(()=>r())});
const vi=k=>S.vi?play('vi/'+k+'.mp3'):Promise.resolve();
const tone=(f,t,d,ty='sine')=>{try{CTX=CTX||new(window.AudioContext||window.webkitAudioContext)();const o=CTX.createOscillator(),g=CTX.createGain(),n=CTX.currentTime+t;o.type=ty;o.frequency.value=f;g.gain.setValueAtTime(.16,n);g.gain.exponentialRampToValueAtTime(.001,n+d);o.connect(g).connect(CTX.destination);o.start(n);o.stop(n+d)}catch(e){}};
const ding=()=>{tone(784,0,.18);tone(1047,.12,.3)},bup=()=>tone(210,0,.25,'triangle'),tada=()=>[523,659,784,1047].forEach((f,i)=>tone(f,i*.13,.4));
/* ---------- hình ---------- */
const NC=['#c8345c','#1c6f96','#a86a00','#1f8a5b','#7a4bb5'];
const HM={一:'thứ Hai',二:'thứ Ba',三:'thứ Tư',四:'thứ Năm',五:'thứ Sáu',六:'thứ Bảy',天:'Chủ nhật'};
const pic=(x,alt='')=>{const c=x[0],v=x.slice(1);
 if(c==='#')return `<span class="pic"><span class="num" style="color:${NC[v%5]}">${v}</span></span>`;
 if(c==='@')return `<span class="pic"><span class="cal"><i class="zh">星期</i><b class="zh">${v}</b></span></span>`;
 if(c==='%'){const[m,d]=v.split('/');return `<span class="pic"><span class="cal"><i><span class="zh">${m}月</span></i><b>${d}</b></span></span>`}
 if(c==='~'){const[h,m]=v.split(':').map(Number),L=(a,r,w,col)=>`<line x1="50" y1="50" x2="${50+Math.sin(a)*r}" y2="${50-Math.cos(a)*r}" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/>`,P=Math.PI*2;
  return `<span class="pic"><svg class="clock" viewBox="0 0 100 100" role="img" aria-label="Đồng hồ"><circle cx="50" cy="50" r="46" fill="#fff" stroke="#1c6f96" stroke-width="5"/>${Array.from({length:12},(_,i)=>`<text x="${50+Math.sin((i+1)/12*P)*35}" y="${50-Math.cos((i+1)/12*P)*35+3.8}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2c2a4a" font-family="Baloo">${i+1}</text>`).join('')}${L((h%12+m/60)/12*P,19,5.5,'#c8345c')}${L(m/60*P,28,3.6,'#2c2a4a')}<circle cx="50" cy="50" r="4" fill="#2c2a4a"/></svg></span>`}
 return `<span class="pic"><img src="${MED}img/${x}.webp" alt="${esc(alt)}"></span>`};
const SPK='<svg viewBox="0 0 24 24" fill="#402a00" aria-hidden="true"><path d="M3 9v6h4l6 5V4L7 9z"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" stroke="#402a00" stroke-width="2" fill="none" stroke-linecap="round"/></svg>';
const MIC='<svg viewBox="0 0 24 24" fill="#4a0a1e" aria-hidden="true"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v4" stroke="#4a0a1e" stroke-width="2" fill="none" stroke-linecap="round"/></svg>';
const stars=n=>`<span class="stars" role="img" aria-label="${n} trên 3 sao">${'★'.repeat(n)}<i>${'★'.repeat(3-n)}</i></span>`;
const txt=(s,o={})=>`${o.nozh?'':`<div class="zh">${esc(s.zh)}</div>`}<div class="py">${esc(s.py)}</div><div class="vi">${esc(s.vi)}</div>`;
const W=k=>{const w=D.words[k];return{zh:w.h,py:w.p,vi:w.m,au:'w/'+k+'.mp3',img:w.img||'',k}};
const setStar=(k,n)=>{if(n>(S.st[k]||0)){S.st[k]=n;save()}};
const GAMES=[['nghe','听一听','Nghe chọn tranh','<img src="'+MED+'img/erduo.webp" alt="">'],['chem','切水果','Chém hoa quả','<img src="g/fruit/duahau.webp" alt="">'],['cau','过河','Xếp câu qua sông','<img src="img/nv/yaoyao.webp" alt="">'],['the','翻卡片','Lật thẻ tìm đôi','<img src="'+MED+'img/mao.webp" alt="">'],['nha','回家','Về đúng nhà','<img src="'+MED+'img/jia.webp" alt="">']];
const hallStar=h=>h==='choi'?Math.floor(GAMES.reduce((a,g)=>a+(S.st['g-'+g[0]]||0),0)/GAMES.length):h==='noi'?Math.floor(['n-nghe','n-theo','n-tl'].reduce((a,k)=>a+(S.st[k]||0),0)/3):S.st[h]||0;
/* ---------- trang ---------- */
const HALLS=[['lop','课堂','Giảng Đường','Ôn từ và câu cùng cô','h/giang-duong.webp'],['choi','游戏','Trò chơi','5 trò, chơi được nhiều lần','h/du-nghe.webp'],['noi','听说','Nghe và nói','Nghe chọn tranh, nói vào mic','h/luan-dao.webp'],['thi','小考','Kiểm tra','20 câu, làm lại được','h/khoa-cu.webp']];
const total=()=>HALLS.reduce((a,h)=>a+hallStar(h[0]),0);
const home=()=>`<section class="hero"><img class="yy" src="img/chibi.webp" alt="YAOYAO"><div class="say"><h1><span class="zh">小仙童</span>YCT Thiếu nhi</h1><p>${ME?`Chào ${esc(ME.name)}! `:LOP?`Lớp ${esc(LOP.name)}. `:''}Học vui cùng cô YAOYAO.</p><a class="btn" href="#on-tap">Vào ôn tập</a></div></section>
<div class="wrap"><ol class="path">${IDX.lessons.map((l,i)=>`<li><div class="isle off"><span class="p"><img src="${MED}img/${l[2]}.webp" alt=""></span><div class="zh">${l[0]}</div><small>Bài ${i+1} · Sắp mở</small></div></li>`).join('')}<li><a class="isle on" href="#on-tap"><span class="p"><img src="h/tong-hop.webp" alt=""></span><div class="zh">复习</div><b>Ôn tập YCT 1</b><div>${stars(Math.floor(total()/4))}</div></a></li></ol>${LOP?`<p style="text-align:center"><button class="tg" type="button" data-doilop style="background:#fff">Đổi lớp khác</button></p>`:ME&&staff(ME)?'<div class="note" id="lopYct">Đang tải lớp YCT…</div>':''}</div>`;
/* Bảng lớp YCT của cô: tạo lớp, chép đường vào lớp, đổi mã */
async function bangLop(){const el=$('#lopYct');if(!el)return;const{data,error}=await sb.from('classes').select('code,name,teacher_id').eq('book',BOOK).order('created_at');if(!el.isConnected)return;
 const L=(data||[]).filter(c=>ME.role==='admin'||c.teacher_id===ME.id);
 el.innerHTML=`<h2 style="font-size:26px">Lớp YCT của cô</h2><p>Các con vào học bằng mã lớp, không cần tài khoản. Gửi đường vào lớp cho phụ huynh thì bấm là vào luôn, khỏi gõ mã.</p>${error?'<p>Chưa tải được danh sách lớp. Cô mở lại trang nhé.</p>':''}${L.map(c=>`<div class="lp"><b>${esc(c.code)}</b><span>${esc(c.name)}</span><button class="tg" type="button" data-chep="${esc(c.code)}">Chép đường vào lớp</button><button class="tg" type="button" data-doima="${esc(c.code)}">Đổi mã</button></div>`).join('')||'<p>Chưa có lớp nào.</p>'}
 <form class="ml" id="taoLop"><input name="code" placeholder="Mã lớp, ví dụ YCT1-K01" aria-label="Mã lớp" maxlength="20" pattern="[A-Za-z0-9\\-]{3,20}" required><input name="ten" placeholder="Tên lớp" aria-label="Tên lớp" maxlength="60"><button class="btn g">Tạo lớp</button></form><div id="lopMsg" role="status"></div>`}
const loiLop=e=>/duplicate|23505/.test((e.message||'')+(e.code||''))?'Mã này đã có rồi, cô chọn mã khác nhé.':'Chưa lưu được: '+(e.message||'lỗi mạng');
const review=()=>`<div class="wrap"><div class="crumb"><a href="#">‹ Bản đồ YCT 1</a></div><h2><span class="zh">复习</span>Ôn tập tổng hợp YCT 1</h2><div>Bài 1–11 · ${total()}/12 sao</div>
<div class="halls">${HALLS.map(h=>`<a class="hall" href="#on-tap-${h[0]}"><img ${h[0]==='lop'||h[0]==='thi'?'class="cl"':''} src="${h[4]}" alt=""><span class="zh">${h[1]}</span><b>${h[2]}</b><small>${h[3]}</small>${stars(hallStar(h[0]))}</a>`).join('')}</div>
<div class="note"><b>Bài tập về nhà:</b> con trả lời 10 câu ở gian Nghe và nói, quay video rồi nộp lên Google Classroom.</div></div>`;
const choi=()=>`<div class="wrap"><div class="crumb"><a href="#on-tap">‹ Ôn tập YCT 1</a></div><h2><span class="zh">游戏</span>Trò chơi</h2><div class="games">${GAMES.map(g=>`<button class="gcard" type="button" data-go="${g[0]}"><span class="ph">${g[3]}</span><span class="zh">${g[1]}</span>${g[2]}${stars(S.st['g-'+g[0]]||0)}</button>`).join('')}</div></div>`;
const NOI=[['n-nghe','听一听','Nghe chọn đáp án','12 câu','shoubiao'],['n-theo','跟我说','Nói theo mẫu','6 câu','nihao'],['n-tl','回答问题','Trả lời câu hỏi','10 câu khẩu ngữ YCT 1','laoshi']];
const noi=()=>`<div class="wrap"><div class="crumb"><a href="#on-tap">‹ Ôn tập YCT 1</a></div><h2><span class="zh">听说</span>Nghe và nói</h2><div class="games" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr))">${NOI.map(g=>`<button class="gcard" type="button" data-go="${g[0]}"><span class="ph"><img src="${MED}img/${g[4]}.webp" alt=""></span><span class="zh">${g[1]}</span>${g[2]}<small>${g[3]}</small>${stars(S.st[g[0]]||0)}</button>`).join('')}</div></div>`;
const gate=t=>`<div class="wrap" style="padding-block:40px;text-align:center"><img src="m/fist.webp" alt="" style="height:220px;margin:auto"><h2>${t[0]}</h2><p>${t[1]}</p>${t[2]?`<a class="btn" href="${t[2]}">${t[3]}</a>`:''}</div>`;
const cong=()=>`<section class="hero"><img class="yy" src="img/chibi.webp" alt="YAOYAO"><div class="say"><h1><span class="zh">小仙童</span>YCT Thiếu nhi</h1><form class="ml" id="maLop"><label for="ma">Con nhập mã lớp để vào học</label><input id="ma" name="ma" placeholder="Mã lớp" maxlength="20" autocomplete="off" autocapitalize="characters" spellcheck="false" required><button class="btn">Vào lớp</button><div role="alert" class="er">${esc(msg)}</div></form></div></section><p style="text-align:center"><a href="./">Cô giáo đăng nhập</a></p>`;
const route=()=>{closeStage();const h=location.hash.slice(1);
 if(!D)return;
 if(sb&&AUTH!=='in'){app.innerHTML=AUTH==='wait'?gate(['Đợi một chút nhé…','']):AUTH==='lock'?gate(['Tài khoản đang tạm khóa','Con nhờ bố mẹ nhắn cô nhé.']):cong();return}
 app.innerHTML=h==='on-tap'?review():h==='on-tap-choi'?choi():h==='on-tap-noi'?noi():h==='on-tap-lop'||h==='on-tap-thi'?review():home();scrollTo(0,0);bangLop();
 if(h==='on-tap-lop')lop();if(h==='on-tap-thi')thi()};
/* ---------- sân khấu toàn màn hình ---------- */
let ST=null,keyH=null;
const back=()=>{const h=location.hash;if(h==='#on-tap-lop'||h==='#on-tap-thi')location.hash='on-tap';else route()};
function closeStage(){run++;if(AU){AU.pause();AU=null}if(REC)REC(true);if(ST){ST.remove();ST=null;document.body.style.overflow=''}if(keyH){removeEventListener('keydown',keyH);keyH=null}}
function stage(title,tools=''){closeStage();ST=document.createElement('section');ST.className='stage';ST.innerHTML=`<div class="sbar"><button class="tg" type="button" data-x>✕ Thoát</button><b>${title}</b><span class="sp"></span>${tools}<button class="tg" type="button" data-fs>Toàn màn hình</button></div><div class="sbody"></div><div class="sfoot" hidden></div>`;document.body.append(ST);document.body.style.overflow='hidden';
 $('[data-x]',ST).onclick=()=>{if(document.fullscreenElement)document.exitFullscreen();back()};$('[data-fs]',ST).onclick=()=>document.fullscreenElement?document.exitFullscreen():(document.documentElement.requestFullscreen||(()=>{})).call(document.documentElement);
 return $('.sbody',ST)}
const PYV=`<button class="tg" type="button" data-py aria-pressed="true">Pinyin</button><button class="tg" type="button" data-vn aria-pressed="true">Nghĩa</button>`;
const wirePV=()=>{[['[data-py]','nopy'],['[data-vn]','novi']].forEach(([s,c])=>{const b=$(s,ST);b.onclick=()=>b.setAttribute('aria-pressed',!ST.classList.toggle(c))})};
function finish(box,key,n,again,extra=''){setStar(key,n);tada();vi('xong');box.innerHTML=`<div class="end"><img src="m/toss.webp" alt="YAOYAO chúc mừng"><h2>${['Con cố thêm chút nữa nhé!','Con làm được rồi!','Con giỏi quá!','Tuyệt vời! Trọn 3 sao!'][n]}</h2>${stars(n)}<div class="acts"><button class="btn w" type="button" data-a>Chơi lại</button><button class="btn" type="button" data-b>Xong</button></div>${extra}</div>`;$('[data-a]',box).onclick=again;$('[data-b]',box).onclick=back;box.scrollTop=0}
const rate=(first,all)=>{const r=first/all;return r>=.9?3:r>=.6?2:1};
const prog=(i,n)=>`<div class="prog" role="progressbar" aria-valuemin="0" aria-valuemax="${n}" aria-valuenow="${i}"><i style="width:${i/n*100}%"></i></div>`;
/* ---------- Giảng Đường ---------- */
const tit=(z,p,v)=>`<div class="st"><span class="zh">${z}</span><small>${p?p+' · ':''}${v}</small></div>`;
function cardSlide(t,list,n,cls=''){return{h:`${t}<div class="cards ${cls} ${list.length>n?'r2':''}" style="--c:${n}">${list.map((w,i)=>`<button class="card ${w.img?'':'tx'}" type="button" data-c="${i}">${w.img?`<span class="ph">${pic(w.img)}</span>`:''}<span class="t"><span class="q0">?</span></span></button>`).join('')}</div>`,
 acts:`<button class="btn g" type="button" data-all>Nghe hết</button>`,
 on(b){const cs=$$('.card',b),open=i=>{const c=cs[i],w=list[i];$('.t',c).innerHTML=txt(w);cs.forEach(x=>x.classList.toggle('now',x===c));return play(w.au)};
  cs.forEach((c,i)=>c.onclick=()=>{run++;open(i)});$('[data-all]',ST).onclick=async()=>{const r=++run;for(let i=0;i<cs.length&&r===run;i++){await open(i);await wait(450)}}}}}
const bub=(s,a,i)=>s?`<button class="bub ${a?'a hid':''}" type="button" data-b="${i}">${a?'Xem câu trả lời':txt(s)}</button>`:'';
const wireB=(b,list)=>$$('.bub',b).forEach(x=>x.onclick=()=>{const s=list[x.dataset.b];x.classList.remove('hid');x.innerHTML=txt(s);play(s.au)});
function talkSlide(d){const L=[];return{h:`${tit(d.zh,d.py,'Mẫu câu')}<div class="row2 ${d.talk.length===3?'r3':''} ${d.talk[0].q?'':'solo'}">${d.talk.map(t=>`<div class="talk"><span class="ph">${pic(t.img)}</span>${t.q?bub(t.q,0,L.push(t.q)-1):''}${bub(t.a,1,L.push(t.a)-1)}</div>`).join('')}</div>`,on:b=>wireB(b,L)}}
const slides=()=>{const L=[];
 L.push({h:`<div class="end"><img src="img/chibi.webp" alt="YAOYAO" style="height:min(46vh,400px)"><h2 style="font-size:clamp(40px,7vw,80px)"><span class="zh">复习</span></h2><p style="font-size:26px;margin:0">Ôn tập tổng hợp YCT 1</p></div>`,on(){}});
 D.islands.forEach(d=>{let w=d.w.map(W);
  if(d.id==='chao')w=[{...D.theo[0].s,img:'nihao'},W('laoshi'),{...D.theo[5].s,img:'zaijian'}];
  const n=w.length;L.push(cardSlide(tit(d.zh,d.py,d.vi),w,n>6?(n===10?5:4):n===6?3:n,n===10?'c10':''));
  if(d.id==='gio')L.push(cardSlide(tit('几点？','jǐ diǎn?','Mấy giờ?'),D.clocks,3));
  if(d.talk.length)L.push(talkSlide(d))});
 L.push(cardSlide(tit('我 你 他','wǒ nǐ tā','Từ chỉ người'),['wo','ni','ta','ta1','women','nimen'].map(W),3));
 L.push(cardSlide(tit('大 — 小','dà — xiǎo','Từ đi thành đôi'),[0,4].flatMap(z=>D.pairs.slice(z,z+4).flat()).map(W),8));
 {const Q=D.ask;L.push({h:`${tit('问一问','wèn yi wèn','Từ để hỏi')}<div class="cards r2" style="--c:3">${Q.map((q,i)=>`<button class="card" type="button" data-c="${i}"><span class="t"><span class="zh">${D.words[q.k].h}</span><span class="py">${D.words[q.k].p}</span><span class="vi">${D.words[q.k].m}</span></span><span class="t" data-s><span class="vi" style="visibility:visible">Bấm để nghe câu hỏi</span></span></button>`).join('')}</div>`,on(b){$$('.card',b).forEach((c,i)=>c.onclick=()=>{$('[data-s]',c).innerHTML=`<span class="zh" style="font-size:clamp(22px,2.4vw,34px)">${Q[i].s.zh}</span><span class="py">${Q[i].s.py}</span>`;play(Q[i].s.au)})}})}
 L.push({h:`${tit('分一分','fēn yi fēn','Các bạn này ở nhà nào?')}<div data-sort></div>`,on(b){sortGame($('[data-sort]',b),D.sort,()=>{ding()})}});
 {const A=D.hoidap,T=[];L.push({h:`${tit('问答','wèndá','Nhìn tranh, hỏi và trả lời')}<div class="pw">${A.map(x=>`<div class="talk"><div><span class="ph">${pic(x.img)}</span><div class="key"><span class="zh">${x.h}</span><span class="py">${x.p}</span></div></div><div class="bs">${bub(x.q,1,T.push(x.q)-1).replace('câu trả lời','câu hỏi').replace('bub a','bub')}${bub(x.a,1,T.push(x.a)-1)}</div></div>`).join('')}</div>`,on:b=>wireB(b,T)})}
 {const G=D.gui;L.push({h:`${tit('小乌龟','xiǎo wūguī','Đọc truyện, tìm bức tranh KHÔNG đúng')}<div class="gui"><div>${G.lines.map((s,i)=>bub(s,0,i)).join('')}<div class="vi" style="visibility:visible">${G.gloss.map(g=>`<span class="zh" style="font-size:24px">${g[0]}</span> ${g[1]}: ${g[2]}`).join(' · ')}</div></div><div class="four">${G.imgs.map((m,i)=>`<button class="opt" type="button" data-o="${i}" aria-label="Tranh ${i+1}">${pic(m)}</button>`).join('')}</div></div>`,acts:`<button class="btn g" type="button" data-all>Nghe hết</button>`,
  on(b){wireB(b,G.lines);$('[data-all]',ST).onclick=async()=>{const r=++run;for(const s of G.lines){if(r!==run)return;await play(s.au);await wait(350)}};$$('.opt',b).forEach((o,i)=>o.onclick=()=>{o.classList.remove('no');void o.offsetWidth;if(i===G.ok){o.classList.add('ok');ding()}else{o.classList.add('no');bup()}})}})}
 L.push({h:`<div class="end"><img src="m/toss.webp" alt="YAOYAO"><h2><span class="zh">再见！</span>Hẹn gặp lại con!</h2><p>Bây giờ con sang gian Trò chơi nhé.</p><div class="acts"><button class="btn" type="button" data-e>Xong bài</button></div></div>`,on(b){setStar('lop',3);tada();$('[data-e]',b).onclick=back}});
 return L};
function lop(){const body=stage('Giảng Đường · Ôn tập YCT 1',PYV),L=slides(),f=$('.sfoot',ST);wirePV();f.hidden=false;let i=0;
 const go=k=>{if(k<0||k>=L.length)return;run++;if(AU)AU.pause();i=k;const s=L[i];body.innerHTML=s.h;body.scrollTop=0;f.innerHTML=`<button class="btn w" type="button" data-p ${i?'':'disabled'} aria-label="Trang trước">‹</button><span>${i+1} / ${L.length}</span><button class="btn" type="button" data-n ${i<L.length-1?'':'disabled'} aria-label="Trang sau">›</button>${s.acts||''}`;$('[data-p]',f).onclick=()=>go(i-1);$('[data-n]',f).onclick=()=>go(i+1);s.on(body)};
 keyH=e=>{if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();go(i+1)}else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();go(i-1)}};addEventListener('keydown',keyH);window.__yct={go,n:L.length};go(0)}
/* ---------- trò: về đúng nhà ---------- */
function sortGame(el,items,done){let q=shuf(items),i=0,first=0,miss=false;const kept=[[],[],[],[]];
 const draw=()=>{const it=q[i];el.innerHTML=`<div class="qz" style="max-width:1180px">${prog(i,q.length)}${it?`<div class="one" style="height:clamp(120px,24vh,210px);max-width:300px;margin-bottom:6px">${pic(D.words[it[0]].img)}</div><div><button class="spk sm" type="button" data-s aria-label="Nghe">${SPK}</button></div>`:`<div class="task">Các bạn đã về đúng nhà rồi!</div>`}<div class="hs">${D.houses.map((h,k)=>`<button class="hse" type="button" data-h="${k}"><span class="zh">${h[0]}</span><span class="py">${h[1]}</span><span class="vi">${h[2]}</span><span class="in">${kept[k].map(w=>`<span>${pic(D.words[w].img)}</span>`).join('')}</span></button>`).join('')}</div></div>`;
  if(!it)return done(first,q.length);$('[data-s]',el).onclick=()=>play('w/'+it[0]+'.mp3');
  $$('.hse',el).forEach(b=>b.onclick=()=>{if(+b.dataset.h===it[1]){if(!miss)first++;miss=false;kept[it[1]].push(it[0]);i++;ding();play('w/'+it[0]+'.mp3');draw()}else{miss=true;bup();b.classList.remove('no');void b.offsetWidth;b.classList.add('no')}})};draw()}
/* ---------- các trò ---------- */
const NOUN=()=>['laoshi','baba','mama','gege','jiejie','meimei','toufa','bizi','shou','yanjing','erduo','mao','gou','yu','niao','xuexiao','shangdian','jia','mifan','mian','pingguo','niunai','shui','dangao','yi','er','san','si','wu','liu','qi','ba','jiu','shi'];
const pickQ=(n,m)=>{const all=NOUN();return shuf(all).slice(0,n).map(k=>{const num=D.words[k].img[0]==='#',same=all.filter(x=>x!==k&&(D.words[x].img[0]==='#')===num);return{k,o:shuf([k,...shuf(same).slice(0,m-1)])}})};
const PLAY={
 nghe(){const b=stage('Nghe chọn tranh'),Q=pickQ(10,4);let i=0,f=0;vi('nghechon').then(()=>i===0&&ST&&b.isConnected&&au());const au=()=>play('w/'+Q[i].k+'.mp3');
  const draw=()=>{if(i>=Q.length)return finish(b,'g-nghe',rate(f,Q.length),PLAY.nghe);let miss=0,ok=0;const q=Q[i];b.innerHTML=`<div class="qz">${prog(i,Q.length)}<button class="spk" type="button" data-s aria-label="Nghe lại">${SPK}</button><div class="opts" style="--n:4">${q.o.map((k,j)=>`<button class="opt" type="button" aria-label="Tranh ${j+1}">${pic(D.words[k].img)}</button>`).join('')}</div><div class="say2"></div></div>`;if(matchMedia('(max-width:640px)').matches)$('.opts',b).style.setProperty('--n',2);
   $('[data-s]',b).onclick=au;if(i)au();$$('.opt',b).forEach((o,j)=>o.onclick=async()=>{if(ok)return;if(q.o[j]===q.k){ok=1;if(!miss)f++;o.classList.add('ok');ding();$('.say2',b).innerHTML=txt(W(q.k));const r=run;await wait(1700);if(r===run&&b.isConnected){i++;draw()}}else{miss=1;bup();o.classList.remove('no');void o.offsetWidth;o.classList.add('no');wait(400).then(au)}})};draw()},
 chem(){const b=stage('Chém hoa quả'),Q=pickQ(10,4),FR=['tao','cam','dao','duahau','kiwi','chuoi'];let i=0,f=0;vi('chemqua');
  const draw=()=>{if(i>=Q.length)return finish(b,'g-chem',rate(f,Q.length),PLAY.chem);let miss=0,ok=0;const q=Q[i],fr=shuf(FR);b.innerHTML=`<div class="orch qz">${prog(i,Q.length)}<div class="one">${pic(D.words[q.k].img)}</div><div class="fruits">${q.o.map((k,j)=>`<button class="fr" type="button"><img src="g/fruit/${fr[j]}.webp" alt=""><span><span class="zh">${D.words[k].h}</span><span class="py">${D.words[k].p}</span></span></button>`).join('')}</div></div>`;
   $$('.fr',b).forEach((o,j)=>o.onclick=async()=>{if(ok)return;if(q.o[j]===q.k){ok=1;if(!miss)f++;$('img',o).remove();o.insertAdjacentHTML('afterbegin',`<img class="l" src="g/fruit/${fr[j]}-l.webp" alt=""><img class="r" src="g/fruit/${fr[j]}-r.webp" alt="">`);void o.offsetWidth;o.classList.add('cut');ding();play('w/'+q.k+'.mp3');const r=run;await wait(1500);if(r===run&&b.isConnected){i++;draw()}}else{miss=1;bup();o.classList.remove('no');void o.offsetWidth;o.classList.add('no')}})};draw()},
 cau(){const b=stage('Xếp câu qua sông'),Q=shuf(D.cauqua).slice(0,6);let i=0,f=0;vi('quacau');
  const draw=()=>{if(i>=Q.length)return finish(b,'g-cau',rate(f,Q.length),PLAY.cau);let miss=0,k=0;const q=Q[i],n=q.t.length;let o=shuf(q.t.map((t,j)=>[t,j]));while(o.every((x,j)=>x[1]===j))o=shuf(o);
   b.innerHTML=`<div>${prog(i,Q.length)}<div class="task" style="text-align:center">${esc(q.s.vi)}</div><div class="river"><div class="bk"></div><div class="sts">${o.map(x=>`<button class="stn" type="button"><span class="zh">${x[0]}</span></button>`).join('')}</div><img class="yy2" src="img/nv/yaoyao.webp" alt=""></div><div class="built"></div></div>`;
   const bt=$('.built',b),yy=$('.yy2',b),ss=$$('.stn',b);
   ss.forEach((s,j)=>s.onclick=async()=>{if(k>=n||s.classList.contains('ok'))return;if(o[j][1]===k){k++;s.classList.add('ok');ding();const R=$('.river',b).getBoundingClientRect(),r=s.getBoundingClientRect();yy.style.left=((r.left+r.width/2-R.left)/R.width*100-yy.getBoundingClientRect().width/R.width*50)+'%';bt.innerHTML=`<div class="zh">${q.t.slice(0,k).join(' ')}</div>`;
     if(k===n){if(!miss)f++;bt.innerHTML=`<div class="zh">${esc(q.s.zh)}</div><div class="py">${esc(q.s.py)}</div>`;const z=run;await wait(600);if(z!==run)return;yy.style.left='80%';await play(q.s.au);await wait(700);if(z===run&&b.isConnected){i++;draw()}}}
    else{miss=1;bup();s.classList.remove('no');void s.offsetWidth;s.classList.add('no')}})};draw()},
 the(){const b=stage('Lật thẻ tìm đôi'),ks=shuf(NOUN().filter(k=>D.words[k].img[0]!=='#')).slice(0,6),C=shuf(ks.flatMap(k=>[[k,0],[k,1]]));let up=[],left=6,t=0,busy=0;vi('lathe');
  b.innerHTML=`<div class="mem">${C.map(([k,z],j)=>`<button class="mc" type="button" aria-label="Thẻ ${j+1}">${z?`<span><span class="zh" style="display:block">${D.words[k].h}</span><span class="py">${D.words[k].p}</span></span>`:pic(D.words[k].img)}</button>`).join('')}</div>`;
  $$('.mc',b).forEach((c,j)=>c.onclick=async()=>{if(busy||c.classList.contains('up'))return;c.classList.add('up');play('w/'+C[j][0]+'.mp3');up.push([c,j]);if(up.length<2)return;t++;busy=1;const[x,y]=up;up=[];const r=run;if(C[x[1]][0]===C[y[1]][0]){await wait(350);ding();x[0].classList.add('done');y[0].classList.add('done');left--;busy=0;if(!left){await wait(900);if(r===run)finish(b,'g-the',t<=11?3:t<=16?2:1,PLAY.the)}}else{await wait(1100);x[0].classList.remove('up');y[0].classList.remove('up');busy=0}})},
 nha(){const b=stage('Về đúng nhà');vi('venha');b.innerHTML='<div data-g></div>';sortGame($('[data-g]',b),D.sort,async(f,n)=>{const r=run;await wait(1300);if(r===run)finish(b,'g-nha',rate(f,n),PLAY.nha)})},
 'n-nghe'(){quiz('Nghe chọn đáp án',D.nghe.map((q,i)=>({...q,g:q.k==='tf'?'dungsai':'chontranh'})),true,(b,f,n)=>finish(b,'n-nghe',rate(f,n),PLAY['n-nghe']))},
 'n-theo'(){speak('Nói theo mẫu','n-theo',D.theo.map(x=>({q:null,a:x.s,img:x.img})),'noitheo')},
 'n-tl'(){speak('Trả lời câu hỏi','n-tl',D.khaungu,'traloi')}};
/* ---------- câu hỏi nghe / đọc ---------- */
const TASK={dungsai:'Nghe và nhìn tranh: đúng hay sai?',chontranh:'Nghe rồi chọn tranh đúng',docdungsai:'Đọc chữ và nhìn tranh: đúng hay sai?',dientu:'Chọn từ đúng để điền vào chỗ trống'};
function quiz(title,Q,fb,end){const b=stage(title);let i=0,f=0,last='';const log=[];
 const draw=async()=>{if(i>=Q.length)return end(b,f,Q.length,log);const q=Q[i],hear=q.k==='tf'||q.k==='pic';let done=0,miss=0;
  b.innerHTML=`<div class="qz">${prog(i,Q.length)}<p class="task">${TASK[q.g]}</p>${hear?`<button class="spk" type="button" data-s aria-label="Nghe lại">${SPK}</button>`:`<div class="rd novi">${txt(q.s)}</div>`}${q.k==='tf'||q.k==='rtf'?`<div class="one">${pic(q.img)}</div><div class="tfb"><button type="button" data-v="1">✓ Đúng</button><button type="button" data-v="0">✗ Sai</button></div>`:q.k==='pic'?`<div class="opts">${q.opts.map((o,j)=>`<button class="opt" type="button" data-v="${j}" aria-label="Tranh ${j+1}">${pic(o)}</button>`).join('')}</div>`:`<div class="opts">${q.opts.map((o,j)=>`<button class="wopt" type="button" data-v="${j}"><span class="zh">${o[0]}</span><span class="py">${o[1]}</span></button>`).join('')}</div>`}${fb?'<div class="say2"></div>':''}</div>`;
  if(hear)$('[data-s]',b).onclick=()=>play(q.s.au);
  $$('[data-v]',b).forEach(x=>x.onclick=async()=>{if(done)return;const v=+x.dataset.v,ok=v===q.ok;
   if(!fb){done=1;x.classList.add('pick');tone(520,0,.12);log.push([q,v,ok]);if(ok)f++;const r=run;await wait(550);if(r===run&&b.isConnected){i++;draw()}return}
   if(ok){done=1;if(!miss)f++;x.classList.add('ok');ding();$('.say2',b).innerHTML=txt(q.s);const r=run;await play(q.s.au);await wait(1200);if(r===run&&b.isConnected){i++;draw()}}
   else{miss=1;bup();x.classList.remove('no');void x.offsetWidth;x.classList.add('no');if(q.k==='tf'){done=1;$('.say2',b).innerHTML=txt(q.s);$$('[data-v]',b).forEach(y=>+y.dataset.v===q.ok&&y.classList.add('pick'));const r=run;await wait(400);await play(q.s.au);await wait(1800);if(r===run&&b.isConnected){i++;draw()}}}});
  const r=run;if(last!==q.g){last=q.g;await vi(q.g)}if(r===run&&hear&&b.isConnected&&!done)play(q.s.au)};draw()}
function thi(){const Q=D.thi.flatMap(p=>p.items.map(x=>({...x,g:p.vi,part:p.t})));quiz('Kiểm tra YCT 1',Q,false,(b,f,n,log)=>{const pt=f*5,parts=D.thi.map(p=>{const l=log.filter(x=>x[0].part===p.t);return `${p.t}: ${l.filter(x=>x[2]).length}/${l.length}`}),bad=log.filter(x=>!x[2]);
 const img=q=>q.k==='pic'?q.opts[q.ok]:q.img,ans=q=>q.k==='fill'?q.opts[q.ok][0]:q.k==='pic'?'Tranh bên cạnh':q.ok?'Đúng':'Sai';
 finish(b,'thi',pt>=90?3:pt>=70?2:1,()=>thi(),`<h2 style="margin-top:22px">${pt} điểm · đúng ${f}/${n} câu</h2><p>${parts.join('<br>')}</p>${bad.length?`<b>Con xem lại các câu này nhé</b><div class="rev">${bad.map(([q])=>`<div><span class="ph">${img(q)?pic(img(q)):''}</span><span><span class="zh">${esc(q.s.zh).replace('\n',' ')}</span><br><span class="py">${esc(q.s.py).replace('\n',' ')}</span><br>Đáp án: <span class="zh">${ans(q)}</span></span></div>`).join('')}</div>`:''}`);$('[data-a]',b).textContent='Làm lại'})}
/* ---------- nói: trình duyệt nghe giúp; máy không có thì ghi âm để nghe lại ---------- */
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;let REC=null;
const DG={0:'零',1:'一',2:'二',3:'三',4:'四',5:'五',6:'六',7:'七',8:'八',9:'九',10:'十'},norm=t=>t.replace(/10|\d/g,m=>DG[m]).replace(/[她它]/g,'他').replace(/[^\u4e00-\u9fff]/g,'');
const lcs=(a,b)=>{const m=Array(b.length+1).fill(0);for(const c of a){let p=0;for(let j=1;j<=b.length;j++){const t=m[j];m[j]=c===b[j-1]?p+1:Math.max(m[j],m[j-1]);p=t}}return m[b.length]};
function hear(btn,cb){if(REC){REC();return}let over=0,got=[],q;if(AU)AU.pause();btn.classList.add('on');
 if(!SR){let mr;REC=()=>{if(mr&&mr.state==='recording')mr.stop();else{REC=null;btn.classList.remove('on')}};
  (navigator.mediaDevices?navigator.mediaDevices.getUserMedia({audio:true}):Promise.reject()).then(s=>{const c=[];mr=new MediaRecorder(s);mr.ondataavailable=e=>c.push(e.data);mr.onstop=()=>{s.getTracks().forEach(t=>t.stop());REC=null;btn.classList.remove('on');cb({url:URL.createObjectURL(new Blob(c,{type:mr.mimeType}))})};mr.start();setTimeout(()=>mr.state==='recording'&&mr.stop(),15000)}).catch(()=>{REC=null;btn.classList.remove('on');cb({err:'Con nhờ bố mẹ cho phép dùng micro nhé.'})});return}
 const r=new SR();r.lang='zh-CN';r.interimResults=true;r.maxAlternatives=3;r.continuous=!/iP(hone|ad)|Macintosh/.test(navigator.userAgent);
 const stop=x=>{if(over)return;over=1;clearTimeout(q);clearTimeout(to);REC=null;btn.classList.remove('on');try{r.abort()}catch(e){}if(x!==true)cb(got.length?{alts:got}:{err:x||'Cô chưa nghe thấy. Con nói to hơn nhé.'})};
 let to=setTimeout(()=>stop(),18000);REC=c=>{if(c===true)return stop(true);try{r.stop()}catch(e){}setTimeout(stop,1300)};
 r.onresult=e=>{const R=[...e.results],best=R.map(x=>x[0].transcript).join('');got=[best,...R.flatMap((x,i)=>[...x].slice(1).map(a=>R.map((y,j)=>j===i?a.transcript:y[0].transcript).join('')))];clearTimeout(q);q=setTimeout(stop,2200)};
 r.onerror=e=>{if(e.error==='not-allowed'||e.error==='service-not-allowed')stop('Con nhờ bố mẹ cho phép dùng micro nhé.');else if(e.error==='network')stop('Mạng đang yếu, con thử lại nhé.')};r.onend=()=>stop();try{r.start()}catch(e){stop('Micro đang bận, con thử lại nhé.')}}
function speak(title,key,Q,v){const b=stage(title,PYV);wirePV();let i=0;const sc=[];
 const draw=async()=>{if(i>=Q.length)return finish(b,key,Math.max(1,Math.round(sc.reduce((a,x)=>a+(x||0),0)/Q.length)),()=>speak(title,key,Q,v));const x=Q[i],s=x.q||x.a;
  b.innerHTML=`<div class="qz">${prog(i,Q.length)}${x.img?`<div class="one" style="height:clamp(120px,26vh,230px)">${pic(x.img)}</div>`:''}<div class="rd">${txt(s)}</div>${x.q?`<div data-m><button class="btn w" type="button" data-mau>Xem câu mẫu</button></div>`:''}<div class="sayb"><button class="spk sm" type="button" data-s aria-label="Nghe">${SPK}</button><button class="mic" type="button" data-mic aria-label="Bấm rồi nói">${MIC}</button></div><div class="fbk" aria-live="polite">Bấm mic rồi nói</div><button class="btn" type="button" data-nx>Câu tiếp</button></div>`;
  const fk=$('.fbk',b);$('[data-s]',b).onclick=()=>play(s.au);$('[data-nx]',b).onclick=()=>{if(REC)REC(true);run++;i++;draw()};
  if(x.q)$('[data-mau]',b).onclick=()=>{$('[data-m]',b).innerHTML=`<div class="rd" style="background:var(--pinkbg)">${txt(x.a)}</div>`;play(x.a.au)};
  $('[data-mic]',b).onclick=e=>{fk.textContent='Cô đang nghe con nói…';hear(e.currentTarget,o=>{if(!fk.isConnected)return;if(o.err){fk.textContent=o.err;return}
   if(o.url){sc[i]=Math.max(sc[i]||0,2);fk.innerHTML='Con nghe lại giọng mình nhé: <audio controls src="'+o.url+'"></audio>';return}
   let n;if(x.q){const t=o.alts.map(norm),re=new RegExp(x.keys);n=t.some(a=>re.test(a)&&a.length>=3)?3:t.some(a=>re.test(a)||a.length>=3)?2:1}else{const T=norm(x.a.zh),r=Math.max(...o.alts.map(a=>lcs(norm(a),T)/T.length));n=r>=.8?3:r>=.5?2:1}
   sc[i]=Math.max(sc[i]||0,n);n>1?ding():bup();fk.innerHTML=`${stars(n)}<br>Cô nghe được: <span class="zh" style="font-size:24px">${esc(o.alts[0])}</span>`;if(S.vi)vi(n>1?'gioi':'thulai')})};
  const r=run;if(!i)await vi(v);if(r===run&&fk.isConnected)play(s.au)};draw()}
/* ---------- khởi động ---------- */
app.addEventListener('submit',async e=>{e.preventDefault();const f=e.target,b=$('button',f);b.disabled=true;
 if(f.id==='maLop'){await vaoLop(f.ma.value);const v=f.ma.value;route();const n=$('#ma');if(n){n.value=v;n.focus()}return}
 if(f.id==='taoLop'){const code=f.code.value.trim().toUpperCase(),{error}=await sb.from('classes').insert({code,name:f.ten.value.trim(),book:BOOK,teacher_id:ME.id});if(!error)await bangLop();else b.disabled=false;$('#lopMsg').textContent=error?loiLop(error):'Đã tạo lớp '+code+'.'}});
app.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;
 if('doilop' in b.dataset){nho(null);LOP=null;msg='';KEY='yaoyao-yct-1';S.st={};AUTH='out';location.hash='';route()}
 if(b.dataset.chep){const u=location.origin+location.pathname+'?lop='+b.dataset.chep;try{await navigator.clipboard.writeText(u);$('#lopMsg').textContent='Đã chép: '+u}catch(x){$('#lopMsg').textContent=u}}
 if(b.dataset.doima){const m=(prompt('Mã mới cho lớp '+b.dataset.doima+'. Mã cũ sẽ không vào được nữa.')||'').trim().toUpperCase();if(!m)return;if(!/^[A-Z0-9-]{3,20}$/.test(m)){$('#lopMsg').textContent='Mã chỉ gồm chữ không dấu, số và dấu gạch, từ 3 đến 20 ký tự.';return}const{error}=await sb.from('classes').update({code:m}).eq('code',b.dataset.doima);if(!error)await bangLop();$('#lopMsg').textContent=error?loiLop(error):'Đã đổi sang mã '+m+'.'}});
app.addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g)PLAY[g.dataset.go]()});
$('#vi').onclick=()=>{S.vi=!S.vi;save();vb()};const vb=()=>$('#vi').setAttribute('aria-pressed',S.vi);
addEventListener('hashchange',route);load();vb();
Promise.all(['index','on-tap'].map(f=>fetch(DIR+f+'.json').then(r=>r.json()))).then(([a,b])=>{IDX=a;D=b;
 if(sb){AUTH='wait';route();sb.auth.onAuthStateChange((ev,s)=>{if(ev==='TOKEN_REFRESHED'||ev==='USER_UPDATED')return;setTimeout(()=>boot(s),0)})}else route()}).catch(()=>{app.innerHTML=gate(['Chưa tải được bài','Con kiểm tra mạng rồi mở lại nhé.'])});
})();
