/* 游艺苑 · Du Nghệ Uyển — trò chơi học viên tự chơi để ôn tập (cô chốt 14/12/2026).
   31/12/2026: cô muốn thú vị hơn → 7 trò hành động toàn màn hình ở tro.js (YaoTro) + lật thẻ ghép đôi.
   Mỗi bài chọn 4 trò khác nhau từ kho 8 trò (xoay vòng theo số bài, hoặc `duNghe: [...]` trong <bài>.json; tên trò cũ tự đổi sang trò mới, xem CU).
   Dữ liệu: từ vựng bài này + từ các bài đã học (ôn tổng hợp), và trò của Lôi Đài (kantu, qieshuiguo, guoqiao).
   Chơi xong tất cả các trò của bài (mỗi trò ít nhất 1 lần) thì gian tự đánh dấu hoàn thành, điểm = trung bình điểm cao nhất. */
(function () {
  var C = null, G = null; // G: ván đang chơi
  var POOL = ['ghepdoi', 'dapchuot', 'banga', 'cauca', 'banvit', 'chemqua', 'duaxe', 'rong'];
  // [chữ Hán, tên, lời giới thiệu, nền ô, hình]
  var INFO = {
    ghepdoi: ['翻牌配对', 'Lật thẻ ghép đôi', 'Lật hai thẻ, ghép chữ Hán với nghĩa của nó.', 'linear-gradient(135deg,#f6e4b0,#e7c46a)', ['img/nv/hong.webp', 'img/nv/mac.webp']],
    dapchuot: ['打地鼠', 'Đập chuột', 'Con vật mang chữ đúng nhô lên là đập ngay!', 'linear-gradient(180deg,#bfe6f5,#8cc96a)', ['g/tro/hamster.webp', 'g/tro/hammer.webp']],
    banga: ['打小鸡', 'Bắn gà', 'Cưỡi mây né trứng, bắn đàn gà và gà trùm.', 'linear-gradient(180deg,#1c2256,#7b4a92)', ['g/tro/chicken.webp', 'g/tro/egg.webp']],
    cauca: ['钓鱼', 'Câu cá', 'Chèo thuyền, thả câu trúng con cá mang chữ đúng.', 'linear-gradient(180deg,#5cc6e2,#1d78b0)', ['g/tro/tropical-fish.webp', 'g/tro/hook.webp']],
    banvit: ['打鸭子', 'Bắn vịt', 'Đàn vịt bay qua ao, bắn nước trúng con mang chữ đúng.', 'linear-gradient(180deg,#8bd0f3,#dff3df)', ['g/tro/duck.webp', 'g/tro/water-pistol.webp']],
    chemqua: ['切水果', 'Chém hoa quả', 'Hoa quả bay tung tóe, vuốt để chém quả có đáp án đúng.', 'linear-gradient(180deg,#ffb07f,#ffe3b3)', ['g/fruit/duahau.webp', 'g/fruit/cam.webp']],
    duaxe: ['赛车', 'Đua xe', 'Lái xe vào biển đúng để tăng tốc, vượt các bạn về đích.', 'linear-gradient(180deg,#7cc6ee,#7cc55c)', ['g/tro/xe.webp', 'g/tro/trophy.webp']],
    rong: ['神龙戏珠', 'Rồng săn ngọc', 'Điều khiển rồng ăn ngọc theo thứ tự để thành câu.', 'linear-gradient(180deg,#10314f,#e79a6c)', ['g/tro/dragon-face.webp', 'g/tro/full-moon.webp']]
  };
  var CU = { bongbay: 'dapchuot', vuotai: 'banga', nhinhinh: 'cauca', nghechon: 'banvit', dientu: 'chemqua', dungsai: 'duaxe', xepcau: 'rong' }, NGUOC = {};
  Object.keys(CU).forEach(function (k) { NGUOC[CU[k]] = k; });
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var shuffle = function (a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; };
  var AC = null;
  function beep(ok) { try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); var o = AC.createOscillator(), g = AC.createGain(); o.type = 'sine'; o.frequency.value = ok ? 880 : 220; g.gain.setValueAtTime(.15, AC.currentTime); g.gain.exponentialRampToValueAtTime(.001, AC.currentTime + (ok ? .25 : .4)); o.connect(g); g.connect(AC.destination); o.start(); o.stop(AC.currentTime + .45); if (ok) { var o2 = AC.createOscillator(), g2 = AC.createGain(); o2.frequency.value = 1320; g2.gain.setValueAtTime(.12, AC.currentTime + .12); g2.gain.exponentialRampToValueAtTime(.001, AC.currentTime + .4); o2.connect(g2); g2.connect(AC.destination); o2.start(AC.currentTime + .12); o2.stop(AC.currentTime + .45); } } catch (e) { } }
  var AU = null;
  function play(src) { try { if (AU) AU.pause(); AU = new Audio(src); AU.play().catch(function () { }); } catch (e) { } }

  /* ---------- dữ liệu ---------- */
  function words(n) { // từ bài này trước, thêm tối đa 8 từ các bài đã học để ôn tổng hợp
    var cur = (C.vocab(n) || []).filter(function (w) { return w.h && w.m; }), seen = {};
    cur.forEach(function (w) { seen[w.h] = 1; });
    var old = shuffle((C.learned(n) || []).filter(function (w) { return w.h && w.m && !seen[w.h] && (seen[w.h] = 1); })).slice(0, 8);
    return cur.concat(old);
  }
  function X(n) { return C.loiDai(n) || {}; }
  function has(n, g) {
    var W = words(n), x = X(n);
    if (g === 'ghepdoi') return W.length >= 6;
    if (g === 'rong') return (x.guoqiao || []).length >= 2;
    if (INFO[g]) return W.length >= 4 || (x.qieshuiguo || []).length >= 4;
    return false;
  }
  // Cô chốt 15/12/2026: mỗi bài 4 trò, nối tiếp bài trước trong kho 8 trò (hết kho mới lặp, vòng sau đổi thứ tự),
  // tránh trùng dạng với 2 trò Lôi Đài của chính bài đó (切水果~chém quả, 过桥~rồng săn ngọc xếp câu…).
  var TWIN = { chuangguan: 'banga', duicuo: 'duaxe', kantu: 'cauca', qieshuiguo: 'chemqua', guoqiao: 'rong' };
  function moi(a) { return a && a.map(function (g) { return CU[g] || g; }).filter(function (g, i, b) { return b.indexOf(g) === i; }); }
  function list(n) {
    var own = moi(C.list(n)); if (own && own.length) return own.filter(function (g) { return INFO[g] && has(n, g); });
    var G = window.YaoGames;
    if (G && G.seqPlan && C.keys) {
      var LD = G.ldPlan ? G.ldPlan() : {};
      var P = G.seqPlan(POOL, C.keys(), 4, function (k, g) { return has(k, g); },
        function (k) { return (LD[k] || []).map(function (g) { return TWIN[g]; }).filter(Boolean); },
        function (k) { var o = moi(C.list(k)); return o && o.length ? o : null; });
      return P[String(n)] || [];
    }
    var i = Math.max(0, C.index(n)), out = [];
    for (var k = 0; k < POOL.length && out.length < 4; k++) { var g = POOL[(i * 4 + k) % POOL.length]; if (has(n, g)) out.push(g); }
    return out;
  }
  function st(n) { var S = C.S(); S.play = S.play || {}; S.play[n] = S.play[n] || {}; return S.play[n]; }

  /* ---------- trang gian ---------- */
  function render(n) {
    var L = list(n);
    if (!L.length) return '<div class="note">Bài này chưa có đủ từ vựng để chơi. Trò chơi sẽ có khi cô soạn xong bài.</div>';
    if (G && G.n === n) setTimeout(draw, 0);   // trang vẽ lại giữa chừng thì giữ ván đang chơi
    var s = st(n), done = L.filter(function (g) { return s[g] && s[g].best != null; }).length;
    return '<div id="yp" data-n="' + esc(n) + '">' +
      '<div class="yp-top"><b>' + done + '/' + L.length + '</b> trò đã chơi · chơi hết các trò để hoàn thành gian. Trò ôn cả từ của bài này và các bài đã học.</div>' +
      '<div class="yp-cards">' + L.map(function (g) {
        var I = INFO[g], b = s[g] && s[g].best;
        return '<button type="button" class="yp-card' + (b != null ? ' done' : '') + '" data-yp-start="' + g + '"><span class="yp-hinh" style="background:' + I[3] + '">' + I[4].map(function (h) { return '<img src="' + h + '" alt="" loading="lazy">'; }).join('') + '</span><span class="zh">' + I[0] + '</span><b>' + I[1] + '</b><small>' + I[2] + '</small>' +
          (b != null ? '<span class="yp-best">Cao nhất ' + b + '</span>' : '<span class="yp-go">Chơi ›</span>') + '</button>';
      }).join('') + '</div><div id="yp-stage"></div></div>';
  }
  function stage() { return document.getElementById('yp-stage'); }
  function head(title, extra) { return '<div class="yp-head"><b>' + esc(title) + '</b><span>' + (extra || '') + '</span><button type="button" class="yp-x" data-yp-close="1" aria-label="Đóng trò chơi">✕</button></div>'; }
  function draw() { var el = stage(); if (!el || !G) return; el.innerHTML = '<div class="yp-game">' + G.view() + '</div>'; }
  function start(n, g) {
    G = null;
    if (g !== 'ghepdoi') {
      var qs = cauHoi(n, g), s0 = st(n)[g] || {}; if (!qs.length || !window.YaoTro) return;
      return YaoTro.start({ g: g, ten: INFO[g][1], zh: INFO[g][0], qs: qs, best: s0.pts, done: function (score, pts) { return luu(n, g, score, pts); }, lai: function () { start(n, g); }, dong: function () { C.rerender(); } });
    }
    G = ghepdoi(shuffle(words(n))); G.n = n; G.g = g; draw();
    var el = stage(); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function luu(n, g, score, pts) { // ghi điểm; pts = điểm trong trò (kỷ lục)
    var s = st(n), o = s[g] = s[g] || {}, r = { moi: pts != null && o.pts != null && pts > o.pts };
    o.last = score; o.best = Math.max(o.best || 0, score); o.tries = (o.tries || 0) + 1; if (pts != null) o.pts = Math.max(o.pts || 0, pts);
    C.save(); var sc = diem(n); if (sc != null) C.markDone(n, 'du-nghe', sc);
    return r;
  }
  function diem(n) { // bài đã chơi bằng bộ trò cũ thì vẫn giữ điểm
    var s = st(n), L = list(n), t = 0; if (!L.length) return null;
    for (var i = 0; i < L.length; i++) { var a = s[L[i]], b = s[NGUOC[L[i]]], v = a && a.best != null ? a.best : b && b.best != null ? b.best : null; if (v == null) return null; t += v; }
    return Math.round(t / L.length);
  }
  function finish(score) {
    score = Math.max(0, Math.min(100, Math.round(score))); var g = G.g; luu(G.n, g, score);
    var k = score >= 90 ? 3 : score >= 70 ? 2 : score > 0 ? 1 : 0;
    G.view = function () {
      return head(INFO[g][1]) + '<div class="yp-end"><img src="m/' + (k >= 2 ? 'toss' : k ? 'fist' : 'sad') + '.webp" alt=""><div class="cal">' + score + '</div><div class="yp-stars">' + [0, 1, 2].map(function (i) { return '<span class="' + (i < k ? 'on' : '') + '">★</span>'; }).join('') + '</div>' +
        '<p>' + (k === 3 ? 'Tuyệt vời! 太棒了！' : k === 2 ? 'Tốt lắm! 很好！' : 'Chơi lại để nhớ bài hơn nhé. 加油！') + '</p>' +
        '<div class="row"><button type="button" class="btn" data-yp-start="' + g + '">Chơi lại</button><button type="button" class="btn ghost" data-yp-close="1">Chọn trò khác</button></div></div>';
    };
    draw();
  }

  /* ---------- soạn câu cho trò hành động ----------
     Mỗi trò một cách hỏi trộn khác nhau; đáp án luôn là chữ Hán (đua xe có cả chữ → nghĩa). */
  var KIEU = { dapchuot: ['m', 'au', 'm', 'p'], banga: ['p', 'm', 'au', 'm'], cauca: ['hinh', 'm', 'hinh', 'p'], banvit: ['au', 'm', 'au', 'hinh'], chemqua: ['dien', 'm', 'dien', 'au'], duaxe: ['hm', 'm', 'hm', 'p'] };
  var gon = function (p) { return String(p || '').toLowerCase().replace(/[\s'’·-]/g, ''); };
  function nhieu(W, w, key, n) { // đáp án nhiễu: không trùng chữ, nghĩa, âm với từ đúng; ưu tiên cùng độ dài
    var A = W.filter(function (x) { return x[key] && x.h !== w.h && x.m !== w.m && gon(x.p) !== gon(w.p); }), seen = {}, out = []; seen[w[key]] = 1;
    shuffle(A).sort(function (a, b) { return Math.abs(a[key].length - w[key].length) - Math.abs(b[key].length - w[key].length) + (Math.random() - .5) * 3; }).forEach(function (x) { if (out.length < n && !seen[x[key]]) { seen[x[key]] = 1; out.push(x[key]); } });
    return out;
  }
  function cauHoi(n, g) {
    var x = X(n), W = words(n), cur = {}, N = 10;
    if (g === 'rong') return shuffle(x.guoqiao || []).slice(0, 6).map(function (q) { return { k: 'xep', p: q.vi || 'Ăn ngọc theo thứ tự để thành câu', o: q.tiles, a: 0, full: q.tiles.join(''), vi: q.vi || q.p || '' }; });
    (C.vocab(n) || []).forEach(function (w) { cur[w.h] = 1; });
    var R1 = shuffle(W.filter(function (w) { return cur[w.h]; })), R2 = shuffle(W.filter(function (w) { return !cur[w.h]; })), L = shuffle(R1.slice(0, 7).concat(R2.slice(0, 3))), du = shuffle(R1.slice(7).concat(R2.slice(3)));
    while (L.length < N && du.length) L.push(du.pop());
    var dien = shuffle((x.qieshuiguo || []).filter(function (q) { return q.fruits && q.fruits.length > 1; })), hinh = shuffle((x.kantu || []).filter(function (q) { return q.img && q.opts.length > 1; })), by = {}, out = [], da = {};
    W.forEach(function (w) { by[w.h] = w; });
    for (var i = 0; out.length < N && i < 40; i++) {
      var k = KIEU[g][i % 4], q, w, o;
      if (k === 'dien' && dien.length) { q = dien.pop(); out.push({ k: 'dien', p: q.prompt, o: q.fruits.map(function (f) { return f.t; }), a: q.ans, full: (q.fb || q.prompt.replace(/[＿_]+/, q.fruits[q.ans].t)).split('·')[0].trim() }); continue; }
      if (k === 'hinh' && hinh.length) { q = hinh.pop(); w = by[q.opts[q.ans]]; if (!da[q.opts[q.ans]]) { da[q.opts[q.ans]] = 1; out.push({ k: 'hinh', img: q.img, o: q.opts, a: q.ans, w: w, full: q.fb || q.opts[q.ans] }); continue; } }
      do { w = L.pop(); } while (w && da[w.h]);
      if (!w) { if (dien.length) { k = 'dien'; q = dien.pop(); out.push({ k: 'dien', p: q.prompt, o: q.fruits.map(function (f) { return f.t; }), a: q.ans, full: (q.fb || q.prompt).split('·')[0].trim() }); continue; } break; }
      if ((k === 'au' && !w.a) || (k === 'p' && !w.p) || k === 'dien' || k === 'hinh') k = 'm';
      if (k === 'hm' && w.m.length > 26) k = 'm';
      o = nhieu(W, w, k === 'hm' ? 'm' : 'h', k === 'hm' || g === 'duaxe' ? 2 : 3); if (!o.length) continue; da[w.h] = 1; o.unshift(k === 'hm' ? w.m : w.h); if (k === 'hm') o = o.map(function (t) { return t.replace(/\s*[（(][^）)]*[）)]/g, '').trim() || t; }).filter(function (t, i, b) { return b.indexOf(t) === i; }); if (o.length < 2) { L.push(w); da[w.h] = 0; continue; }
      out.push({ k: k === 'au' ? 'nghe' : 'chu', p: k === 'm' ? w.m : k === 'p' ? w.p : w.h, au: w.a, o: o, a: 0, w: w });
    }
    return out.map(function (q) { if (q.k === 'dien') { q.p = q.p.replace(/^[（(][^）)]*[）)]\s*/, ''); q.full = q.full.replace(/^[（(][^）)]*[）)]\s*/, ''); } if (q.w) q.w = Object.assign({}, q.w, { a: q.w.a ? C.CONTENT + q.w.a : '' }); if (q.au) q.au = C.CONTENT + q.au; return q; });
  }

  /* ---------- Lật thẻ ghép đôi ---------- */
  function ghepdoi(W) {
    var P = W.slice(0, 6), cards = shuffle([].concat(P.map(function (w, i) { return { k: i, t: w.h, zh: 1 }; }), P.map(function (w, i) { return { k: i, t: w.m }; })));
    var S = { open: [], got: {}, moves: 0, lock: false };
    return {
      view: function () {
        return head('Lật thẻ ghép đôi', 'Số lượt: ' + S.moves) + '<div class="yp-mem">' + cards.map(function (c, i) {
          var up = S.got[c.k] || S.open.indexOf(i) >= 0;
          return '<button type="button" class="yp-mc' + (up ? ' up' : '') + (S.got[c.k] ? ' got' : '') + '" data-yp-card="' + i + '" ' + (S.got[c.k] ? 'disabled' : '') + '><span class="' + (c.zh ? 'zh' : '') + '">' + (up ? esc(c.t) : '瑶') + '</span></button>';
        }).join('') + '</div>';
      },
      card: function (i) {
        if (S.lock || S.open.indexOf(i) >= 0 || S.got[cards[i].k]) return;
        S.open.push(i); draw();
        if (S.open.length < 2) return;
        S.moves++; var a = cards[S.open[0]], b = cards[S.open[1]];
        if (a.k === b.k) { S.got[a.k] = 1; S.open = []; beep(true); draw(); if (Object.keys(S.got).length === P.length) setTimeout(function () { finish(100 - Math.max(0, S.moves - P.length) * 6); }, 500); }
        else { S.lock = true; beep(false); setTimeout(function () { S.open = []; S.lock = false; draw(); }, 800); }
      }
    };
  }

  /* ---------- sự kiện ---------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-yp-start],[data-yp-close],[data-yp-card]');
    if (!b || !document.getElementById('yp')) return;
    var d = b.dataset, n = document.getElementById('yp').dataset.n;
    if (d.ypStart) return start(n, d.ypStart);
    if (d.ypClose) { G = null; C.rerender(); return; }
    if (G && d.ypCard != null && G.card) G.card(+d.ypCard);
  });

  window.YaoPlay = {
    init: function (ctx) { C = ctx; },
    render: render,
    has: function (n) { return list(n).length > 0; },
    score: diem,
    _cauHoi: cauHoi,
    busy: function () { return !!G; }
  };
})();
