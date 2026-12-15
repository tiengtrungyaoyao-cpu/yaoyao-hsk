/* 游艺苑 · Du Nghệ Uyển — trò chơi học viên tự chơi để ôn tập (cô chốt 14/12/2026).
   Mỗi bài chọn 4 trò khác nhau từ kho 8 trò (xoay vòng theo số bài, hoặc `duNghe: [...]` trong <bài>.json).
   Dữ liệu: từ vựng bài này + từ các bài đã học (ôn tổng hợp), và trò của Lôi Đài (kantu, qieshuiguo, guoqiao).
   Chơi xong tất cả các trò của bài (mỗi trò ít nhất 1 lần) thì gian tự đánh dấu hoàn thành, điểm = trung bình điểm cao nhất. */
(function () {
  var C = null, G = null; // G: ván đang chơi
  var POOL = ['ghepdoi', 'bongbay', 'vuotai', 'nhinhinh', 'nghechon', 'dientu', 'dungsai', 'xepcau'];
  var INFO = {
    ghepdoi: ['翻牌配对', 'Lật thẻ ghép đôi', 'Lật hai thẻ, ghép chữ Hán với nghĩa của nó. Càng ít lượt càng nhiều điểm.'],
    bongbay: ['射气球', 'Bắn bóng bay', 'Đọc nghĩa, bấm vào bóng bay có chữ Hán đúng trước khi bóng bay mất.'],
    vuotai: ['闯关', 'Vượt ải', '10 câu hỏi chữ – nghĩa – phiên âm – nghe. Em có 3 mạng, sai mất 1 mạng.'],
    nhinhinh: ['看图选词', 'Nhìn hình chọn từ', 'Nhìn hình hoặc đọc nghĩa, chọn từ đúng.'],
    nghechon: ['听音选字', 'Nghe chọn chữ', 'Nghe từ, chọn chữ Hán đúng. Bấm loa để nghe lại.'],
    dientu: ['填空', 'Điền từ vào câu', 'Chọn từ đúng điền vào chỗ trống trong câu.'],
    dungsai: ['对错', 'Đúng hay sai', 'Chữ Hán và nghĩa đi cùng nhau có đúng không? Trả lời thật nhanh trong 60 giây.'],
    xepcau: ['连词成句', 'Xếp câu', 'Chạm các thẻ theo đúng thứ tự để thành câu.']
  };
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
    if (g === 'bongbay' || g === 'vuotai' || g === 'dungsai') return W.length >= 4;
    if (g === 'nghechon') return W.filter(function (w) { return w.a; }).length >= 4;
    if (g === 'nhinhinh') return (x.kantu || []).length >= 3;
    if (g === 'dientu') return (x.qieshuiguo || []).length >= 3;
    if (g === 'xepcau') return (x.guoqiao || []).length >= 2;
    return false;
  }
  // Cô chốt 15/12/2026: mỗi bài 4 trò, nối tiếp bài trước trong kho 8 trò (hết kho mới lặp, vòng sau đổi thứ tự),
  // tránh trùng dạng với 2 trò Lôi Đài của chính bài đó (闯关~vượt ải, 对错~đúng sai, 看图~nhìn hình, 切水果~điền từ, 过桥~xếp câu).
  var TWIN = { chuangguan: 'vuotai', duicuo: 'dungsai', kantu: 'nhinhinh', qieshuiguo: 'dientu', guoqiao: 'xepcau' };
  function list(n) {
    var own = C.list(n); if (own && own.length) return own.filter(function (g) { return INFO[g] && has(n, g); });
    var G = window.YaoGames;
    if (G && G.seqPlan && C.keys) {
      var LD = G.ldPlan ? G.ldPlan() : {};
      var P = G.seqPlan(POOL, C.keys(), 4, function (k, g) { return has(k, g); },
        function (k) { return (LD[k] || []).map(function (g) { return TWIN[g]; }).filter(Boolean); },
        function (k) { var o = C.list(k); return o && o.length ? o : null; });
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
        return '<button type="button" class="yp-card' + (b != null ? ' done' : '') + '" data-yp-start="' + g + '"><span class="zh">' + I[0] + '</span><b>' + I[1] + '</b><small>' + I[2] + '</small>' +
          (b != null ? '<span class="yp-best">Cao nhất ' + b + '</span>' : '<span class="yp-go">Chơi ›</span>') + '</button>';
      }).join('') + '</div><div id="yp-stage"></div></div>';
  }
  function stage() { return document.getElementById('yp-stage'); }
  function head(title, extra) { return '<div class="yp-head"><b>' + esc(title) + '</b><span>' + (extra || '') + '</span><button type="button" class="yp-x" data-yp-close="1" aria-label="Đóng trò chơi">✕</button></div>'; }
  function draw() { var el = stage(); if (!el || !G) return; el.innerHTML = '<div class="yp-game">' + G.view() + '</div>'; }
  function start(n, g) {
    clearInterval(window.__ypT); G = null;
    var W = shuffle(words(n)), x = X(n);
    var mk = { ghepdoi: ghepdoi, bongbay: bongbay, vuotai: vuotai, nhinhinh: nhinhinh, nghechon: nghechon, dientu: dientu, dungsai: dungsai, xepcau: xepcau }[g];
    G = mk(W, x); G.n = n; G.g = g; draw();
    var el = stage(); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    if (G.onStart) G.onStart();
  }
  function finish(score) {
    clearInterval(window.__ypT);
    score = Math.max(0, Math.min(100, Math.round(score)));
    var n = G.n, g = G.g, s = st(n); s[g] = s[g] || {}; s[g].last = score; s[g].best = Math.max(s[g].best || 0, score); s[g].tries = (s[g].tries || 0) + 1;
    C.save();
    var L = list(n), all = L.every(function (k) { return s[k] && s[k].best != null; });
    if (all) { var avg = Math.round(L.reduce(function (t, k) { return t + s[k].best; }, 0) / L.length); C.markDone(n, 'du-nghe', avg); }
    var k = score >= 90 ? 3 : score >= 70 ? 2 : score > 0 ? 1 : 0;
    G.view = function () {
      return head(INFO[g][1]) + '<div class="yp-end"><img src="m/' + (k >= 2 ? 'toss' : k ? 'fist' : 'sad') + '.webp" alt=""><div class="cal">' + score + '</div><div class="yp-stars">' + [0, 1, 2].map(function (i) { return '<span class="' + (i < k ? 'on' : '') + '">★</span>'; }).join('') + '</div>' +
        '<p>' + (k === 3 ? 'Tuyệt vời! 太棒了！' : k === 2 ? 'Tốt lắm! 很好！' : 'Chơi lại để nhớ bài hơn nhé. 加油！') + '</p>' +
        '<div class="row"><button type="button" class="btn" data-yp-start="' + g + '">Chơi lại</button><button type="button" class="btn ghost" data-yp-close="1">Chọn trò khác</button></div></div>';
    };
    draw();
  }

  /* ---------- trò hỏi – đáp chung ---------- */
  function quiz(title, qs, opt) {
    opt = opt || {};
    var S = { i: 0, ok: 0, pick: null, hearts: opt.hearts || 0, first: true };
    var g = {
      view: function () {
        var q = qs[S.i];
        return head(title, (S.i + 1) + '/' + qs.length + (opt.hearts ? ' · ' + new Array(S.hearts + 1).join('❤️') + new Array(opt.hearts - S.hearts + 1).join('🤍') : '')) +
          '<div class="yp-q">' + (q.au ? '<button type="button" class="yp-au" data-yp-au="' + esc(q.au) + '">🔊</button>' : '') + (q.img ? '<img class="yp-img" src="' + esc(q.img) + '" alt="">' : '') + (q.p ? '<div class="yp-prompt ' + (q.zh ? 'zh' : '') + '">' + esc(q.p) + '</div>' : '') + '</div>' +
          '<div class="yp-opts">' + q.o.map(function (o, i) {
            var c = S.pick == null ? '' : i === q.a ? ' ok' : i === S.pick ? ' no' : '';
            return '<button type="button" class="yp-opt' + (q.oz ? ' zh' : '') + c + '" ' + (S.pick != null ? 'disabled' : '') + ' data-yp-pick="' + i + '">' + esc(o) + '</button>';
          }).join('') + '</div>' +
          (S.pick != null ? '<div class="yp-fb ' + (S.pick === q.a ? 'ok' : 'no') + '">' + (S.pick === q.a ? 'Đúng rồi! ' : 'Chưa đúng. ') + esc(q.fb || '') + '</div><div class="row"><button type="button" class="btn" data-yp-next="1">' + (S.i + 1 < qs.length && (!opt.hearts || S.hearts > 0) ? 'Câu tiếp ›' : 'Xem kết quả') + '</button></div>' : '');
      },
      onStart: function () { var q = qs[0]; if (q.au && q.auto) play(q.au); },
      pick: function (i) { if (S.pick != null) return; S.pick = i; var q = qs[S.i]; if (i === q.a) { S.ok++; beep(true); } else { beep(false); if (opt.hearts) S.hearts--; } draw(); },
      next: function () { if (S.i + 1 >= qs.length || (opt.hearts && S.hearts <= 0)) return finish(S.ok / qs.length * 100); S.i++; S.pick = null; draw(); var q = qs[S.i]; if (q.au && q.auto) play(q.au); }
    };
    return g;
  }
  function opts4(W, w, key) { var o = [w[key]], seen = {}; seen[w[key]] = 1; shuffle(W).forEach(function (x) { if (o.length < 4 && x[key] && !seen[x[key]]) { seen[x[key]] = 1; o.push(x[key]); } }); return shuffle(o); }
  function mkq(W, w, kind) {
    if (kind === 'mh') { var o = opts4(W, w, 'h'); return { p: w.m, o: o, a: o.indexOf(w.h), oz: 1, fb: w.h + ' ' + (w.p || '') }; }
    if (kind === 'hp') { var o2 = opts4(W, w, 'p'); return { p: w.h, zh: 1, o: o2, a: o2.indexOf(w.p), fb: w.h + ' ' + w.p + ' · ' + w.m }; }
    if (kind === 'ah') { var o3 = opts4(W, w, 'h'); return { au: C.CONTENT + w.a, auto: 1, o: o3, a: o3.indexOf(w.h), oz: 1, fb: w.h + ' ' + (w.p || '') + ' · ' + w.m }; }
    var o4 = opts4(W, w, 'm'); return { p: w.h, zh: 1, o: o4, a: o4.indexOf(w.m), fb: w.h + ' ' + (w.p || '') };
  }
  function vuotai(W) {
    var kinds = ['hm', 'mh', 'hp', 'ah', 'hm', 'mh', 'ah', 'hp', 'mh', 'hm'];
    var qs = W.slice(0, 10).map(function (w, i) { var k = kinds[i % kinds.length]; if (k === 'ah' && !w.a) k = 'mh'; if (k === 'hp' && !w.p) k = 'hm'; return mkq(W, w, k); });
    while (qs.length < 10 && W.length) qs.push(mkq(W, W[qs.length % W.length], 'mh'));
    return quiz('Vượt ải', qs, { hearts: 3 });
  }
  function nghechon(W) { var A = W.filter(function (w) { return w.a; }); return quiz('Nghe chọn chữ', A.slice(0, 8).map(function (w) { return mkq(A, w, 'ah'); })); }
  function nhinhinh(W, x) {
    return quiz('Nhìn hình chọn từ', shuffle(x.kantu || []).slice(0, 8).map(function (it) {
      var idx = shuffle(it.opts.map(function (_, i) { return i; }));
      return { img: it.img || '', p: it.img ? '' : it.m, o: idx.map(function (i) { return it.opts[i]; }), a: idx.indexOf(it.ans), oz: 1, fb: it.fb || '' };
    }));
  }
  function dientu(W, x) {
    return quiz('Điền từ vào câu', shuffle(x.qieshuiguo || []).slice(0, 8).map(function (it) {
      var idx = shuffle(it.fruits.map(function (_, i) { return i; }));
      return { p: it.prompt, zh: 1, o: idx.map(function (i) { return it.fruits[i].t; }), a: idx.indexOf(it.ans), oz: 1, fb: it.fb || '' };
    }));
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

  /* ---------- Bắn bóng bay ---------- */
  function bongbay(W) {
    var R = W.slice(0, 8), S = { i: 0, ok: 0, miss: false, shot: {}, done: false };
    var round = function () { var w = R[S.i]; return { w: w, o: opts4(W, w, 'h') }; }, cur = round();
    var nextRound = function () { if (S.i + 1 >= R.length) return finish(S.ok / R.length * 100); S.i++; S.miss = false; S.shot = {}; S.done = false; S.t0 = Date.now(); S.tEnd = null; cur = round(); draw(); arm(); };
    var arm = function () { S.t0 = S.t0 || Date.now(); clearTimeout(window.__ypB); window.__ypB = setTimeout(function () { if (G && G.g === 'bongbay' && !S.done) { S.done = true; S.tEnd = Date.now(); beep(false); draw(); } }, 9000); };
    var colors = ['#e4574f', '#3d9a8b', '#d9a32f', '#7b6cc4'];
    return {
      onStart: arm,
      view: function () {
        return head('Bắn bóng bay', (S.i + 1) + '/' + R.length + ' · ' + S.ok + ' ⭐') + '<div class="yp-prompt">' + esc(cur.w.m) + '</div>' +
          '<div class="yp-sky">' + cur.o.map(function (h, i) {
            var c = S.shot[i] ? (h === cur.w.h ? ' pop' : ' bad') : '';
            return '<button type="button" class="yp-ball' + c + (S.done ? ' stop' : '') + '" style="left:' + (6 + i * 23) + '%;animation-delay:' + (i * .35 - (((S.tEnd || Date.now()) - S.t0) / 1000)).toFixed(2) + 's;--c:' + colors[i] + '" data-yp-ball="' + i + '" ' + (S.done ? 'disabled' : '') + '><span class="zh">' + esc(h) + '</span></button>';
          }).join('') + '</div>' +
          (S.done ? '<div class="yp-fb ' + (S.shot.win ? 'ok' : 'no') + '">' + (S.shot.win ? 'Trúng rồi! ' : 'Đáp án: ') + esc(cur.w.h + ' ' + (cur.w.p || '')) + '</div><div class="row"><button type="button" class="btn" data-yp-next="1">' + (S.i + 1 < R.length ? 'Bóng tiếp ›' : 'Xem kết quả') + '</button></div>' : '');
      },
      ball: function (i) {
        if (S.done || S.shot[i]) return; S.shot[i] = 1;
        if (cur.o[i] === cur.w.h) { if (!S.miss) S.ok++; S.shot.win = 1; S.done = true; S.tEnd = Date.now(); clearTimeout(window.__ypB); beep(true); } else { S.miss = true; beep(false); }
        draw();
      },
      next: nextRound
    };
  }

  /* ---------- Đúng hay sai (60 giây) ---------- */
  function dungsai(W) {
    var items = W.slice(0, 12).map(function (w, i) { var t = i % 2 === 0 || W.length < 2; var m = w.m; if (!t) { var o = shuffle(W.filter(function (x) { return x.m !== w.m; }))[0]; m = o ? o.m : w.m; t = !o; } return { h: w.h, p: w.p, m: m, real: w.m, t: t }; });
    items = shuffle(items);
    var S = { i: 0, ok: 0, left: 60, last: null };
    return {
      onStart: function () { window.__ypT = setInterval(function () { if (!G || G.g !== 'dungsai') return clearInterval(window.__ypT); S.left--; var el = document.getElementById('yp-clock'); if (el) el.textContent = S.left + ' giây'; if (S.left <= 0) finish(S.ok / items.length * 100); }, 1000); },
      view: function () {
        var it = items[S.i];
        return head('Đúng hay sai', '<span id="yp-clock">' + S.left + ' giây</span> · ' + (S.i + 1) + '/' + items.length) +
          '<div class="yp-ds"><div class="zh">' + esc(it.h) + '</div><div class="m">' + esc(it.m) + '</div></div>' +
          '<div class="yp-tf"><button type="button" class="btn jade" data-yp-tf="1">✓ Đúng</button><button type="button" class="btn" data-yp-tf="0">✗ Sai</button></div>' +
          (S.last ? '<div class="yp-fb ' + (S.last.ok ? 'ok' : 'no') + '">' + (S.last.ok ? 'Đúng rồi! ' : 'Chưa đúng. ') + esc(S.last.h + ' ' + (S.last.p || '') + ' = ' + S.last.real) + '</div>' : '');
      },
      tf: function (v) { var it = items[S.i], ok = (v === 1) === it.t; if (ok) S.ok++; beep(ok); S.last = { ok: ok, h: it.h, p: it.p, real: it.real }; if (S.i + 1 >= items.length) return finish(S.ok / items.length * 100); S.i++; draw(); }
    };
  }

  /* ---------- Xếp câu ---------- */
  function xepcau(W, x) {
    var Q = shuffle(x.guoqiao || []).slice(0, 5), S = { i: 0, ok: 0, pick: [], miss: false, res: null };
    var order = function () { var t = Q[S.i].tiles.map(function (_, i) { return i; }); var s = shuffle(t); if (s.join() === t.join() && t.length > 1) s.push(s.shift()); return s; }, ord = order();
    return {
      view: function () {
        var q = Q[S.i];
        return head('Xếp câu', (S.i + 1) + '/' + Q.length) + (q.vi ? '<div class="yp-hint">' + esc(q.vi) + '</div>' : '') +
          '<div class="yp-ans zh">' + (S.pick.length ? S.pick.map(function (i) { return esc(q.tiles[i]); }).join('') : '<span class="hint">Chạm các thẻ theo thứ tự</span>') + '</div>' +
          (S.res ? '<div class="yp-fb ' + (S.res === 'ok' ? 'ok' : 'no') + '">' + (S.res === 'ok' ? 'Đúng rồi! ' : 'Câu đúng: ') + '<span class="zh">' + esc(q.tiles.join('')) + '</span> ' + esc(q.p || '') + '</div><div class="row"><button type="button" class="btn" data-yp-next="1">' + (S.i + 1 < Q.length ? 'Câu tiếp ›' : 'Xem kết quả') + '</button></div>'
            : '<div class="yp-tiles">' + ord.map(function (i) { return '<button type="button" class="yp-tile zh" ' + (S.pick.indexOf(i) >= 0 ? 'disabled' : '') + ' data-yp-tile="' + i + '">' + esc(q.tiles[i]) + '</button>'; }).join('') + '<button type="button" class="yp-tile undo" data-yp-undo="1">Xoá</button></div>');
      },
      tile: function (i) {
        var q = Q[S.i]; if (S.res || S.pick.indexOf(i) >= 0) return; S.pick.push(i); beep(true);
        if (S.pick.length === q.tiles.length) {
          var got = S.pick.map(function (k) { return q.tiles[k]; }).join(''), want = q.tiles.join('');
          if (got === want) { if (!S.miss) S.ok++; S.res = 'ok'; } else { beep(false); S.miss = true; if (S.tries = (S.tries || 0) + 1, S.tries >= 2) S.res = 'no'; else { draw(); setTimeout(function () { S.pick = []; draw(); }, 700); return; } }
        }
        draw();
      },
      undo: function () { S.pick.pop(); draw(); },
      next: function () { if (S.i + 1 >= Q.length) return finish(S.ok / Q.length * 100); S.i++; S.pick = []; S.res = null; S.miss = false; S.tries = 0; ord = order(); draw(); }
    };
  }

  /* ---------- sự kiện ---------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-yp-start],[data-yp-close],[data-yp-pick],[data-yp-next],[data-yp-card],[data-yp-ball],[data-yp-tf],[data-yp-tile],[data-yp-undo],[data-yp-au]');
    if (!b || !document.getElementById('yp')) return;
    var d = b.dataset, n = document.getElementById('yp').dataset.n;
    if (d.ypStart) return start(n, d.ypStart);
    if (d.ypClose) { clearInterval(window.__ypT); clearTimeout(window.__ypB); G = null; C.rerender(); return; }
    if (d.ypAu) return play(d.ypAu);
    if (!G) return;
    if (d.ypPick != null && G.pick) G.pick(+d.ypPick);
    else if (d.ypNext && G.next) G.next();
    else if (d.ypCard != null && G.card) G.card(+d.ypCard);
    else if (d.ypBall != null && G.ball) G.ball(+d.ypBall);
    else if (d.ypTf != null && G.tf) G.tf(+d.ypTf);
    else if (d.ypTile != null && G.tile) G.tile(+d.ypTile);
    else if (d.ypUndo && G.undo) G.undo();
  });

  window.YaoPlay = {
    init: function (ctx) { C = ctx; },
    render: render,
    has: function (n) { return list(n).length > 0; },
    score: function (n) { var s = st(n), L = list(n); if (!L.length || !L.every(function (k) { return s[k] && s[k].best != null; })) return null; return Math.round(L.reduce(function (t, k) { return t + s[k].best; }, 0) / L.length); },
    busy: function () { return !!G; }
  };
})();
