/* Luyện trộn từ (cô yêu cầu 29/12/2026): nằm trong Cẩm Nang · Tổng hợp từ vựng (#tui-tong-hop), lượt luyện ở #tui-luyen-tu.
   Từ lấy từ vocab của các bài trong cuốn đang học (allWords), mỗi từ một câu, ba dạng trộn lẫn: chọn nghĩa, nghe chọn chữ, gõ chữ Hán.
   Trả lời sai thì lát sau hỏi lại. Lượt sau không lặp từ của lượt trước cho tới khi hết từ. */
(()=>{
let X,O=null,R=null,AU=null;
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
const tron=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const SPK='<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16 8a5 5 0 010 8M18.5 5.5a8.5 8.5 0 010 13" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
const phat=w=>{try{AU&&AU.pause();AU=null;if(w.a){AU=new Audio(X.dir+w.a);AU.play().catch(()=>{})}else X.say(w.h)}catch(e){}};
const $=s=>X.app().querySelector(s),kho=()=>X.words().filter(w=>/^\d+$/.test(w.k)),key=()=>'yy-lt-'+X.book;
const opt=()=>{const D=[...new Set(kho().map(w=>+w.k))].sort((a,b)=>a-b);if(!O){try{O=JSON.parse(localStorage.getItem(key()))||{}}catch(e){O={}}}
 const l=+X.bai(),b=D.includes(O.b)?O.b:D.includes(l)?l:D[D.length-1],a=D.includes(O.a)?O.a:D[0];return{a:Math.min(a,b),b:Math.max(a,b),n:[10,20,30].includes(O.n)?O.n:20,D}};
const chon=()=>{const{a,b}=opt();return kho().filter(w=>+w.k>=a&&+w.k<=b)};
const luot=bo=>{const L=chon(),{n}=opt(),A=tron(L.filter(w=>!bo.has(w.h)));return[...A,...tron(L.filter(w=>bo.has(w.h)))].slice(0,n)};
/* khung chọn trên trang Tổng hợp từ vựng */
const hop=()=>{const{a,b,n,D}=opt();if(!D.length)return '';const op=v=>D.map(x=>`<option value="${x}"${x===v?' selected':''}>Bài ${x}</option>`).join(''),k=chon().length;
 return `<div class="v-th"><h2>Luyện tổng hợp</h2><p>Trộn từ của nhiều bài: chọn nghĩa, nghe và gõ chữ.</p>
 <div class="v-thc"><label>Từ <select data-lt="a">${op(a)}</select></label><label>Đến <select data-lt="b">${op(b)}</select></label><label>Số từ <select data-lt="n">${[10,20,30].map(x=>`<option${x===n?' selected':''}>${x}</option>`).join('')}</select></label></div>
 <a class="btn" href="#tui-luyen-tu" data-ltgo="1">Trộn và luyện ${Math.min(n,k)} từ</a> <small>Có ${k} từ trong các bài này</small></div>`};
/* đáp án nhiễu: không lấy từ gần nghĩa hoặc cùng âm */
const nghiaT=w=>w.m.replace(/\([^)]*\)/g,'').split(/[;,]/).map(x=>x.trim().toLowerCase()).filter(Boolean),am=x=>x.p.toLowerCase().replace(/[\s'’]/g,'');
const gan=(a,b)=>{const p=nghiaT(a),q=nghiaT(b);return a.h===b.h||p.some(x=>q.some(y=>x===y||x.startsWith(y+' ')||y.startsWith(x+' ')))||a.h.includes(b.h)&&b.h.length>1||b.h.includes(a.h)&&a.h.length>1};
const nhieu=(w,k)=>{const o=[],V=chon(),D=[...tron(V),...tron(kho())].filter(x=>k==='nghe'?am(x)!==am(w):!gan(x,w));if(k==='nghe')D.sort((a,b)=>(b.h.length===w.h.length)-(a.h.length===w.h.length));
 for(const x of D){if(o.length===3)break;if(o.some(y=>x.h===y.h||(k==='nghe'?am(x)===am(y):x.m===y.m)))continue;o.push(x)}return tron([w,...o])};
const DANG=['nghia','nghe','viet'],TEN={nghia:'Chọn nghĩa đúng',nghe:'Nghe và chọn chữ',viet:'Gõ chữ Hán'};
function batDau(bo){const L=luot(bo);if(!L.length)return false;R={L,bo,i:0,sai:new Set(),Q:tron(L.map((w,i)=>({w,k:DANG[i%3]})))};cau();return true}
const vo=h=>{X.app().innerHTML=`<section class="band vlt"><div class="wrap">${h}</div></section>`;scrollTo(0,0)};
function cau(){if(R.i>=R.Q.length)return ket();const{w,k}=R.Q[R.i];R.xl=false;let b='';const nut=c=>`<button class="icon${c||''}" type="button" data-lnghe="1" aria-label="Nghe từ">${SPK}</button>`;
 if(k==='nghia')b=`<div class="v-lon zh">${esc(w.h)}</div>${nut()}<div class="v-pa">${nhieu(w,k).map(x=>`<button type="button" data-lchon="${esc(x.h)}">${esc(x.m)}</button>`).join('')}</div>`;
 if(k==='nghe')b=`${nut(' v-loa')}<div class="v-pa chu">${nhieu(w,k).map(x=>`<button type="button" class="zh" data-lchon="${esc(x.h)}">${esc(x.h)}</button>`).join('')}</div>`;
 if(k==='viet')b=`<div class="v-m lon">${esc(w.m)}</div><div class="v-goi" aria-live="polite"><button type="button" class="link" data-lv="goi">Gợi ý phiên âm</button></div>
 <form class="v-go" id="ltGo"><input class="zh" lang="zh-CN" autocomplete="off" autocorrect="off" spellcheck="false" maxlength="12" aria-label="Gõ chữ Hán" placeholder="Gõ chữ Hán"><button class="btn" type="submit">Kiểm tra</button></form><button type="button" class="link" data-lv="quen" style="min-height:44px">Em không nhớ</button>`;
 vo(`<div class="v-choi"><div class="v-tren"><a class="link" href="#tui-tong-hop">‹ Dừng</a><span class="v-tien"><i style="width:${Math.round(R.i/R.Q.length*100)}%"></i></span><small>${R.i+1}/${R.Q.length}</small></div><p class="v-ten">${TEN[k]}</p><div class="v-the">${b}<div class="v-kq" aria-live="polite"></div></div></div>`);if(k!=='viet')phat(w)}
function dung(loi){const r=R,{w,k}=r.Q[r.i];if(r.xl)return;r.xl=true;const kq=$('.v-kq');
 if(!loi){kq.innerHTML=`<p class="ok">✓ Đúng rồi!${k==='viet'?` <span class="zh">${esc(w.h)}</span> ${esc(w.p)}`:''}</p>`;if(k==='viet')phat(w);const i=r.i;setTimeout(()=>{if(R===r&&r.i===i){r.i++;cau()}},k==='viet'?1300:800);return}
 r.sai.add(w);r.Q.splice(Math.min(r.Q.length,r.i+4),0,{w,k});if(k!=='nghe')phat(w);
 kq.innerHTML=`<p class="no">Đáp án: <span class="zh">${esc(w.h)}</span> <b>${esc(w.p)}</b><br>${esc(w.m)}</p><button type="button" class="btn" data-lv="tiep">Tiếp</button>`;const t=kq.querySelector('.btn');t.focus();t.scrollIntoView({block:'nearest'})}
function ket(){const d=R.L.length-R.sai.size;R.L.forEach(w=>R.bo.add(w.h));if(chon().every(w=>R.bo.has(w.h)))R.bo.clear();
 vo(`<div class="v-ket"><img src="m/${R.sai.size?'fist':'toss'}.webp" alt=""><div><h2>Xong lượt này!</h2><p class="lead">Đúng ngay <b>${d}/${R.L.length}</b> từ.${R.sai.size?' Em xem lại các từ dưới đây nhé.':''}</p>${R.sai.size?`<p class="v-sai zh">${[...R.sai].map(w=>`<button type="button" data-ltu="${esc(w.h)}">${esc(w.h)}<small>${esc(w.p)} · ${esc(w.m)}</small></button>`).join('')}</p>`:''}
 <div class="row"><button type="button" class="btn" data-lv="nua">Lượt tiếp theo</button><a class="btn ghost" href="#tui-tong-hop">Dừng ở đây</a></div></div></div>`)}
const sach=t=>String(t||'').replace(/[^\u4e00-\u9fff]/g,'');
function kiem(v){const{w}=R.Q[R.i],a=sach(v),nh=t=>sach(t).replace(/儿$/,''),nhac=t=>{$('.v-kq').innerHTML=`<p class="nh">${t}</p>`};if(!a)return nhac('Em gõ bằng chữ Hán nhé.');if(nh(a)===nh(w.h))return dung();
 const x=kho().find(z=>sach(z.h)===a);if(x&&gan(x,w)&&!(x.h.includes(w.h)||w.h.includes(x.h)))return nhac('Từ này cũng gần nghĩa, nhưng ở đây là một từ khác. Em bấm “Gợi ý phiên âm” rồi thử lại nhé.');dung(1)}
document.addEventListener('click',e=>{const b=e.target.closest('.vlt button');if(!b||!R)return;const d=b.dataset,q=R.Q[R.i];
 if(d.lnghe)return phat(q.w);if(d.ltu)return phat(R.L.find(w=>w.h===d.ltu));
 if(d.lchon){if(R.xl)return;const ok=d.lchon===q.w.h;X.app().querySelectorAll('[data-lchon]').forEach(x=>{if(x.dataset.lchon===q.w.h)x.classList.add('dung');x.disabled=true});if(!ok)b.classList.add('sai');return dung(!ok)}
 if(d.lv==='tiep'){R.i++;cau()}else if(d.lv==='quen')dung(1);else if(d.lv==='nua')batDau(R.bo);else if(d.lv==='goi')$('.v-goi').innerHTML=`<b>${esc(q.w.p)}</b>`});
document.addEventListener('submit',e=>{if(e.target.id==='ltGo'){e.preventDefault();if(R&&!R.xl)kiem(e.target.querySelector('input').value)}});
document.addEventListener('change',e=>{const k=e.target.dataset&&e.target.dataset.lt;if(!k)return;const o=opt();o[k]=+e.target.value;if(o.a>o.b)o[k==='a'?'b':'a']=o[k];O={a:o.a,b:o.b,n:o.n};try{localStorage.setItem(key(),JSON.stringify(O))}catch(x){}
 document.querySelector('.v-th').outerHTML=hop();document.querySelector(`[data-lt=${k}]`).focus()});
window.YaoLuyenTu={init:x=>{X=x},hop,open:()=>{if(!R)return batDau(new Set())},dang:()=>!!R,leave:()=>{if(R){R=null;try{AU&&AU.pause()}catch(e){}}}};
})();
