/* 游艺苑 · Trò hành động cho học viên chơi ở nhà (cô yêu cầu 31/12/2026: thú vị hơn, không như bài tập).
   7 trò toàn màn hình: chemqua (切水果), duaxe (赛车), banvit (打鸭子), banga (打小鸡), cauca (钓鱼), dapchuot (打地鼠), rong (神龙戏珠, xếp câu).
   play.js gọi YaoTro.start({g, ten, qs, n, done}). Câu hỏi: {k:'chu'|'nghe'|'hinh'|'dien'|'xep', p, img, au, o:[đáp án], a:vị trí đúng, w:{h,p,m,a}}.
   Biểu tượng g/tro/*.webp: Fluent Emoji (MIT). Tệp dùng chung hai web, giữ giống hệt nhau. */
(function () {
  var KAI = '"KaiTi","STKaiti","YaoKai",serif', SANS = 'Carlito,Calibri,system-ui,sans-serif';
  var E = null, IM = {}, AC = null, MUS = null, AU = null;
  var R = Math.random, PI = Math.PI, rnd = function (a, b) { return a + R() * (b - a); }, pick = function (a) { return a[Math.floor(R() * a.length)]; };
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var shuffle = function (a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(R() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; };
  var isZh = function (s) { return /[\u3400-\u9fff]/.test(s || ''); };
  function img(n) { if (!IM[n]) { IM[n] = new Image(); IM[n].src = n.indexOf('/') < 0 ? 'g/tro/' + n + '.webp' : n; } return IM[n]; }

  /* ---------- âm thanh: tự tạo, không cần tệp ---------- */
  function ac() { if (!AC) { try { AC = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { } } if (AC && AC.state === 'suspended') AC.resume(); return AC; }
  function tone(f, d, o) { o = o || {}; if (!AC) return; try { var t = AC.currentTime + (o.at || 0), a = AC.createOscillator(), g = AC.createGain(); a.type = o.type || 'sine'; a.frequency.setValueAtTime(f, t); if (o.to) a.frequency.exponentialRampToValueAtTime(o.to, t + d); g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(o.v || .12, t + .01); g.gain.exponentialRampToValueAtTime(.0001, t + d); a.connect(g); g.connect(AC.destination); a.start(t); a.stop(t + d + .02); } catch (e) { } }
  var NB = null;
  function noise(d, f, o) { o = o || {}; if (!AC) return; try { if (!NB) { NB = AC.createBuffer(1, AC.sampleRate, AC.sampleRate); var x = NB.getChannelData(0); for (var i = 0; i < x.length; i++) x[i] = R() * 2 - 1; } var t = AC.currentTime + (o.at || 0), s = AC.createBufferSource(), b = AC.createBiquadFilter(), g = AC.createGain(); s.buffer = NB; b.type = o.type || 'bandpass'; b.frequency.setValueAtTime(f, t); if (o.to) b.frequency.exponentialRampToValueAtTime(o.to, t + d); g.gain.setValueAtTime(o.v || .2, t); g.gain.exponentialRampToValueAtTime(.0001, t + d); s.connect(b); b.connect(g); g.connect(AC.destination); s.start(t); s.stop(t + d); } catch (e) { } }
  var fx = {
    ok: function () { tone(784, .14); tone(1047, .16, { at: .08 }); tone(1319, .28, { at: .16 }); },
    no: function () { tone(220, .3, { type: 'sawtooth', to: 110, v: .08 }); },
    chem: function () { noise(.18, 1200, { to: 5000, v: .25 }); noise(.16, 500, { at: .05, v: .3 }); },
    bum: function () { noise(.5, 400, { type: 'lowpass', to: 60, v: .6 }); tone(90, .4, { to: 40, v: .3 }); },
    nuoc: function () { noise(.2, 2200, { to: 900, v: .16 }); },
    tom: function () { noise(.35, 900, { to: 300, v: .25 }); },
    quac: function () { [0, .16].forEach(function (a) { tone(420, .12, { type: 'sawtooth', to: 260, at: a, v: .09 }); }); },
    cuc: function () { [0, .1, .2].forEach(function (a, i) { tone(i === 2 ? 900 : 620, i === 2 ? .2 : .07, { type: 'square', to: i === 2 ? 500 : 480, at: a, v: .04 }); }); },
    ban: function () { tone(900, .14, { type: 'square', to: 200, v: .05 }); },
    xu: function () { tone(988, .08, { type: 'square', v: .04 }); tone(1319, .2, { type: 'square', at: .07, v: .04 }); },
    bua: function () { tone(180, .12, { to: 70, v: .35 }); noise(.08, 1500, { v: .2 }); },
    vu: function () { noise(.9, 300, { to: 2600, v: .3 }); tone(120, .8, { type: 'sawtooth', to: 420, v: .06 }); },
    ngoc: function () { tone(1175, .1, { v: .1 }); tone(1760, .3, { at: .06, v: .08 }); },
    dem: function (last) { tone(last ? 1047 : 523, last ? .4 : .15, { type: 'triangle', v: .2 }); },
    thang: function () { [523, 659, 784, 1047, 784, 1047, 1319].forEach(function (f, i) { tone(f, .25, { at: i * .12, type: 'triangle', v: .16 }); }); }
  };
  function pref(k, v) { try { if (v == null) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { } return null; }
  // nhạc nền ngũ cung
  function music(on, bpm) {
    clearInterval(MUS); MUS = null; if (!on || !AC) return;
    var S = [392, 440, 523, 587, 659, 784, 880], i = 0, nx = AC.currentTime + .1, p = 2, st = 60 / bpm / 2;
    MUS = setInterval(function () {
      if (!E || E.pause || !AC) { if (AC) nx = AC.currentTime + .1; return; }
      if (nx < AC.currentTime - .5) nx = AC.currentTime + .05;
      while (nx < AC.currentTime + .25) {
        var at = nx - AC.currentTime, v = E.yen > 0 ? .3 : 1;
        if (i % 4 === 0) tone([131, 98, 110, 98][(i >> 3) % 4], st * 1.8, { type: 'triangle', at: at, v: .07 * v });
        if (i % 2 === 1) noise(.03, 6000, { at: at, v: .025 * v });
        if (i % 8 !== 7 && R() > .22) { p = clamp(p + pick([-1, -1, 1, 1, 2, -2, 0]), 0, 6); tone(S[p], st * 1.3, { type: 'triangle', at: at, v: .035 * v }); }
        nx += st; i++;
      }
    }, 80);
  }
  function word(src) { if (!src) return; try { if (!AU) AU = new Audio(); AU.src = src; if (E) E.yen = 1.8; AU.play().catch(function () { }); } catch (e) { } }

  /* ---------- vẽ ---------- */
  function rr(c, x, y, w, h, r) { r = Math.min(r, w / 2, h / 2); c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
  function spr(c, n, x, y, s, rot, flip, al) { var m = img(n); if (!m.complete || !m.naturalWidth) return; var k = s / Math.max(m.naturalWidth, m.naturalHeight), w = m.naturalWidth * k, h = m.naturalHeight * k; c.save(); if (al != null) c.globalAlpha *= al; c.translate(x, y); if (rot) c.rotate(rot); if (flip) c.scale(-1, 1); c.drawImage(m, -w / 2, -h / 2, w, h); c.restore(); }
  function label(c, x, y, t, sz, o) {
    o = o || {}; var zh = isZh(t), f = function (s) { return (zh ? '' : '700 ') + s + 'px ' + (zh ? KAI : SANS); };
    if (!zh) sz = Math.round(sz * .74);
    c.font = f(sz); var w = c.measureText(t).width, mx = o.max || 150; if (w > mx) { sz = Math.max(13, Math.floor(sz * mx / w)); c.font = f(sz); w = c.measureText(t).width; }
    var pw = Math.max(w + sz * .6, sz * 1.5), ph = sz * 1.36;
    c.save(); c.shadowColor = 'rgba(40,20,0,.35)'; c.shadowBlur = 6; c.shadowOffsetY = 2; rr(c, x - pw / 2, y - ph / 2, pw, ph, ph * .32); c.fillStyle = o.bg || '#fffaf0'; c.fill(); c.restore();
    c.lineWidth = 2; c.strokeStyle = o.bd || '#b8862a'; c.stroke();
    c.fillStyle = o.fg || '#33230f'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(t, x, y + sz * .04); return { w: pw, h: ph };
  }
  function burst(x, y, cols, n, o) { o = o || {}; for (var i = 0; i < n && E.P.length < 260; i++) { var a = rnd(0, 2 * PI), v = rnd(.3, 1) * (o.v || 320); E.P.push({ x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v - (o.up || 60), g: o.g == null ? 700 : o.g, r: rnd(2.5, o.r || 7), c: pick(cols), t: 0, d: rnd(.45, o.d || .95), s: o.s, rot: rnd(0, 6), vr: rnd(-6, 6) }); } }
  function chu(x, y, t, col, sz) { E.F.push({ x: x, y: y, t: 0, s: t, c: col || '#fff', z: sz || 28 }); }
  function grad(c, h, st) { var g = c.createLinearGradient(0, 0, 0, h); st.forEach(function (s) { g.addColorStop(s[0], s[1]); }); return g; }
  function hills(c, W, y, amp, col, sd) { c.fillStyle = col; c.beginPath(); c.moveTo(0, y + 400); for (var x = 0; x <= W + 8; x += 8) c.lineTo(x, y - amp * (Math.sin(x / 90 + sd) * .5 + Math.sin(x / 41 + sd * 2.3) * .22 + .5)); c.lineTo(W + 8, y + 400); c.fill(); }
  function bg(paint) { // vẽ nền một lần, dùng lại
    if (E.bg && E.bg._w === E.W && E.bg._h === E.H) return E.c.drawImage(E.bg, 0, 0, E.W, E.H);
    var b = document.createElement('canvas'); b.width = E.W * E.dpr; b.height = E.H * E.dpr; var c = b.getContext('2d'); c.scale(E.dpr, E.dpr); paint(c, E.W, E.H); b._w = E.W; b._h = E.H; E.bg = b; E.c.drawImage(b, 0, 0, E.W, E.H);
  }

  /* ---------- luật chung ---------- */
  function q() { return E.qs[E.i]; }
  function addPts(p, x, y) { E.pts += p; chu(x, y, '+' + p, '#ffe27a', 26); hud(); }
  function info(o) { return o ? [o.h, o.p, o.m].filter(Boolean).join(' · ') : ''; }
  function fb(ok, html) { var e = E.el.querySelector('.tr-fb'); e.className = 'tr-fb on ' + (ok ? 'ok' : 'no'); e.innerHTML = html; E.fbT = ok ? 1.9 : 2.3; }
  function right(x, y) {
    if (E.khoa) return; E.khoa = true; E.combo++; if (!E.sai) E.ok++; var Q = q();
    fx.ok(); burst(x, y, ['#ffd54a', '#ff8a65', '#fff', '#7fd1b9'], 26); addPts(10 * Math.min(5, E.combo), x, y - 30);
    if (E.combo > 1) chu(x, y - 66, 'Liên tiếp ' + E.combo + '!', '#fff', 24);
    if (E.combo % 3 === 0 && E.tim < 5 && !E.G.khongTim) { E.tim++; hud(); chu(x, y - 100, '+1 ❤️', '#fff', 26); }
    fb(true, '✓ <b>' + esc(Q.w ? info(Q.w) : (Q.full || Q.o[Q.a])) + '</b>'); if (Q.w && Q.w.a) setTimeout(function () { if (E) word(Q.w.a); }, 260);
  }
  function wrong(x, y, skip) {
    E.combo = 0; E.sh = .35; fx.no(); burst(x, y, ['#8d99a6', '#5b6570', '#c0392b'], 12, { v: 200 });
    var Q = q(); if (!E.sai) { E.sai = true; if (Q.w || Q.full) E.on.push(Q); }
    if (skip) { E.khoa = true; fb(false, 'Đáp án: <b>' + esc(Q.w ? info(Q.w) : (Q.full || Q.o[Q.a])) + '</b>'); if (Q.w && Q.w.a) setTimeout(function () { if (E) word(Q.w.a); }, 260); }
    else { E.tim--; chu(x, y - 40, 'Chưa đúng!', '#ffb4a8', 24); hud(); if (E.tim <= 0) { E.khoa = true; fb(false, 'Hết tim rồi! Đáp án: <b>' + esc(Q.w ? info(Q.w) : (Q.full || (Q.o ? Q.o[Q.a] : ''))) + '</b>'); hen(1.8, end); } }
  }
  function hen(s, f) { E.H8.push({ t: s, f: f }); }
  function next(s) { hen(s == null ? 1.2 : s, function () { if (E.tim <= 0) return; if (E.i + 1 >= E.qs.length) { if (E.G.cuoi) return E.G.cuoi(); return end(); } E.i++; hoi(); }); }
  function hoi() {
    E.khoa = false; E.sai = false; E.qt = 0; var Q = q(), e = E.el.querySelector('.tr-q'), z = isZh(Q.p);
    e.innerHTML = Q.k === 'nghe' ? '<button type="button" class="tr-loa" data-tr="loa" aria-label="Nghe lại">🔊</button><span>Nghe và tìm chữ đúng</span>'
      : Q.k === 'hinh' ? '<img src="' + esc(Q.img) + '" alt="">'
        : Q.k === 'xep' ? '<span class="vi">' + esc(Q.p) + '</span><span class="xep"></span>'
          : '<span class="' + (z ? 'zh' : '') + (String(Q.p).length > (z ? 13 : 34) ? ' dai' : '') + '">' + esc(Q.p) + '</span>';
    e.classList.remove('pop'); void e.offsetWidth; e.classList.add('pop'); hud(); do_(); if (Q.k === 'hinh') { var m = e.querySelector('img'); m.onload = do_; }
    if (Q.k === 'nghe') word(Q.au);
    E.G.hoi(Q);
  }
  function do_() { if (!E) return; var a = E.el.querySelector('.tr-top').getBoundingClientRect(); E.T = Math.round(a.bottom + 8); }
  function hud() { E.el.querySelector('.tr-tim').textContent = E.G.khongTim ? '' : '❤️'.repeat(Math.max(0, E.tim)) + '🤍'.repeat(5 - Math.max(0, E.tim)); E.el.querySelector('.tr-dem').textContent = (E.i + 1) + '/' + E.qs.length; E.el.querySelector('.tr-pts').textContent = '⭐ ' + E.pts; }

  /* ================= 1. 切水果 Chém hoa quả ================= */
  var QUA = { cam: '#ff9d2e', dao: '#ff9aa8', tao: '#e8403a', kiwi: '#8bc34a', duahau: '#f0424f', chuoi: '#ffd84a' };
  function chemqua() {
    var A = [], N = [], V = [], hoitho = 0, cho = 0, vui = 0;
    function tung(o) { // tung một vật từ dưới lên, đỉnh ở khoảng giữa màn hình
      var r = clamp(Math.min(E.W, E.H) * .115, 42, 62), x = o.x != null ? o.x : rnd(.14, .86) * E.W, dinh = rnd(E.T + r + 10, E.T + (E.H - E.T) * .42), g = 620, vy = -Math.sqrt(2 * g * (E.H + r - dinh)), T = 2 * -vy / g, dx = clamp(x + rnd(-.3, .3) * E.W, r, E.W - r);
      A.push(Object.assign({ x: x, y: E.H + r, vx: (dx - x) / T, vy: vy, g: g, r: r, rot: rnd(0, 6), vr: rnd(-2.2, 2.2), f: pick(Object.keys(QUA)) }, o));
    }
    function dot() { var Q = q(), n = Q.o.length, L = shuffle(Q.o.map(function (_, i) { return i; })); L.forEach(function (i, k) { hen(k * .28, function () { if (!E.khoa) tung({ i: i, x: (k + .5) / n * E.W + rnd(-20, 20) }); }); }); if (E.i > 2 && R() < .45) hen(.7, function () { if (!E.khoa) tung({ bom: 1 }); }); cho = 3.5 - Math.min(.6, E.i * .06); }
    function cat(o, vx, vy) {
      if (o.cut) return;
      if (o.bom) { o.cut = 1; E.sh = .6; fx.bum(); burst(o.x, o.y, ['#444', '#ff7043', '#ffca28'], 40, { v: 480 }); A = A.filter(function (z) { return z !== o; }); if (!E.khoa) { E.tim--; E.combo = 0; hud(); chu(o.x, o.y, 'Bom!', '#ffb4a8', 34); if (E.tim <= 0) { E.khoa = true; hen(1.2, end); } } return; }
      if (o.i != null && !E.khoa) { if (hoitho > 0) return; if (o.i !== q().a) { hoitho = .6; o.vy = -260; o.vr = 12; o.mo = 1; wrong(o.x, o.y); return; } }
      else if (o.mo) return;
      o.cut = 1; fx.chem(); var a = Math.atan2(vy || -1, vx || .2);
      N.push({ x: o.x, y: o.y, vx: o.vx - 110, vy: -160, rot: o.rot, vr: -3, r: o.r, f: o.f + '-l' }, { x: o.x, y: o.y, vx: o.vx + 110, vy: -160, rot: o.rot, vr: 3, r: o.r, f: o.f + '-r' });
      burst(o.x, o.y, [QUA[o.f], QUA[o.f], '#fff'], 22, { v: 380, r: 9 }); V.push({ x: o.x, y: o.y, c: QUA[o.f], t: 0, r: o.r * 1.5, a: a });
      A = A.filter(function (z) { return z !== o; });
      if (o.i != null && !E.khoa) { right(o.x, o.y); A.forEach(function (z) { z.i = null; z.mo = 0; }); vui = 0; chu(E.W / 2, E.T + (E.H - E.T) * .3, 'Chém thoải mái!', '#fff', 34); for (var k = 0; k < 6; k++) hen(.15 + k * .16, function () { tung({}); }); next(2.9); }
      else { vui++; addPts(2, o.x, o.y - 20); if (vui === 5) { chu(E.W / 2, E.H * .5, 'Chuỗi ' + vui + ' quả!', '#ffe27a', 38); addPts(15, E.W / 2, E.H * .56); } }
    }
    function quet(x0, y0, x1, y1, cham) {
      A.slice().forEach(function (o) { var dx = x1 - x0, dy = y1 - y0, l = dx * dx + dy * dy, t = l ? clamp(((o.x - x0) * dx + (o.y - y0) * dy) / l, 0, 1) : 0, d = Math.hypot(o.x - x0 - t * dx, o.y - y0 - t * dy); if (d < o.r * (cham ? 1 : .8)) cat(o, dx, dy); });
    }
    return {
      ten: 'Vuốt ngang quả có đáp án đúng để chém. Đừng chạm vào bom!', nhip: 118, tai: ['bomb'].concat([].concat.apply([], Object.keys(QUA).map(function (f) { return ['g/fruit/' + f + '.webp', 'g/fruit/' + f + '-l.webp', 'g/fruit/' + f + '-r.webp']; }))),
      _dich: function () { return A.filter(function (o) { return o.i === q().a && !E.khoa && o.y < E.H - 10; })[0]; },
      hoi: function () { A = A.filter(function (o) { return !(o.i != null); }); cho = .2; },
      up: function (dt) { hoitho -= dt; cho -= dt; if (!E.khoa && cho <= 0) dot();
        [A, N].forEach(function (L) { L.forEach(function (o) { o.vy += (o.g || 900) * dt; o.x += o.vx * dt; o.y += o.vy * dt; o.rot += o.vr * dt; if (o.mo && o.i != null) o.vx *= .99; }); });
        A = A.filter(function (o) { return o.y < E.H + 90 || o.vy < 0; }); N = N.filter(function (o) { return o.y < E.H + 100; }); V.forEach(function (v) { v.t += dt; }); V = V.filter(function (v) { return v.t < 2; }); E.vet.forEach(function (p) { p.t += dt; }); E.vet = E.vet.filter(function (p) { return p.t < .16; }); },
      ve: function (c) {
        bg(function (c, W, H) { c.fillStyle = grad(c, H, [[0, '#ff9e6d'], [.45, '#ffd19a'], [1, '#fff0cf']]); c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,248,220,.75)'; c.beginPath(); c.arc(W * .74, H * .34, 62, 0, 7); c.fill(); hills(c, W, H * .66, 90, 'rgba(196,110,110,.35)', 1); hills(c, W, H * .78, 80, 'rgba(150,90,110,.45)', 3); hills(c, W, H * .9, 60, 'rgba(96,66,92,.6)', 5); for (var i = 0; i < 9; i++) { c.fillStyle = 'rgba(96,66,92,.75)'; var x = W * (i + .3) / 9, h = rnd(40, 90); c.fillRect(x, H - 40 - h, 5, h + 40); c.beginPath(); c.ellipse(x + 2, H - 40 - h, 26, 20, 0, 0, 7); c.fill(); } });
        V.forEach(function (v) { c.save(); c.globalAlpha = .45 * (1 - v.t / 2); c.fillStyle = v.c; for (var i = 0; i < 6; i++) { c.beginPath(); c.arc(v.x + Math.cos(i * 1.1 + v.a) * v.r * .6, v.y + Math.sin(i * 1.7 + v.a) * v.r * .5 + v.t * 14, v.r * (.25 + (i % 3) * .12), 0, 7); c.fill(); } c.restore(); });
        N.forEach(function (o) { spr(c, 'g/fruit/' + o.f + '.webp', o.x, o.y, o.r * 1.7, o.rot); });
        A.forEach(function (o) { if (o.bom) { spr(c, 'bomb', o.x, o.y, o.r * 2, o.rot); c.fillStyle = 'rgba(255,200,60,' + (.4 + .4 * Math.sin(E.t * 30)) + ')'; c.beginPath(); c.arc(o.x + Math.cos(o.rot - .8) * o.r, o.y + Math.sin(o.rot - .8) * o.r, 9, 0, 7); c.fill(); return; } spr(c, 'g/fruit/' + o.f + '.webp', o.x, o.y, o.r * 2.1, o.rot, 0, o.mo ? .55 : 1); });
        A.forEach(function (o) { if (o.i != null && !E.khoa) label(c, o.x, o.y, q().o[o.i], o.r * .72, { max: o.r * 2.5, bg: o.mo ? '#ddd' : null }); });
        if (E.vet.length > 1) { c.lineCap = 'round'; for (var i = 1; i < E.vet.length; i++) { var a = E.vet[i - 1], b = E.vet[i], k = i / E.vet.length; c.strokeStyle = 'rgba(190,235,255,' + k * .7 + ')'; c.lineWidth = 16 * k; c.beginPath(); c.moveTo(a.x, a.y); c.lineTo(b.x, b.y); c.stroke(); c.strokeStyle = 'rgba(255,255,255,' + k + ')'; c.lineWidth = 6 * k; c.stroke(); } }
      },
      xuong: function (x, y) { E.vet = [{ x: x, y: y, t: 0 }]; quet(x, y, x, y, 1); },
      keo: function (x, y, px, py) { E.vet.push({ x: x, y: y, t: 0 }); quet(px, py, x, y); }
    };
  }

  /* ================= 2. 赛车 Đua xe ================= */
  function duaxe() {
    var L = 1, X = 0, tilt = 0, pos = 0, sp = 1, nitro = 0, xoay = 0, u = -1, B = [], C = [], DO = [], cong = 0, dich = null, P = 0, chay = 0, hang = 1, sc = 0;
    var DT = [{ n: '大卫', t: 1.22, c: '#3f7fd6', h: '#3a2a20', x: -.55 }, { n: '玛丽', t: 1.08, c: '#8e5bc7', h: '#d9a441', x: .55 }, { n: '李军', t: .92, c: '#2f9e6e', h: '#22201f', x: -.2 }];
    if (!/shuyuan/.test(location.host)) { DT[0].n = '王一飞'; DT[1].n = '安妮'; DT[2].n = '刘明'; }
    DT.forEach(function (d) { d.p = 0; });
    var hy, ba, LW;
    function dat() { hy = E.T + (E.H - E.T) * .15; ba = E.H - Math.max(66, E.H * .1); LW = Math.min(E.W * .315, 190); }
    function pj(l, k) { return { x: E.W / 2 + l * LW * k + cong * E.W * .5 * (1 - k) * (1 - k), y: hy + (ba - hy) * k }; }
    function kart(c, x, y, s, mau, toc, ng, lua, no, ten) {
      c.save(); c.translate(x, y); c.scale(s, s); c.rotate(ng);
      c.fillStyle = 'rgba(0,0,0,.28)'; c.beginPath(); c.ellipse(0, 8, 52, 12, 0, 0, 7); c.fill();
      if (lua) [-20, 20].forEach(function (a) { var h = rnd(26, 48); c.fillStyle = '#ff7a1a'; c.beginPath(); c.moveTo(a - 9, -4); c.quadraticCurveTo(a, h, a + 9, -4); c.fill(); c.fillStyle = '#ffe36b'; c.beginPath(); c.moveTo(a - 5, -4); c.quadraticCurveTo(a, h * .55, a + 5, -4); c.fill(); });
      c.fillStyle = '#23211f'; [[-50, -24, 20, 32], [30, -24, 20, 32], [-42, -44, 13, 20], [29, -44, 13, 20]].forEach(function (r) { rr(c, r[0], r[1], r[2], r[3], 6); c.fill(); });
      c.fillStyle = '#4b4744'; c.fillRect(-46, -14, 12, 3); c.fillRect(34, -14, 12, 3);
      // người lái nhìn từ sau lưng: áo, tóc búi, trâm cài
      c.fillStyle = mau; rr(c, -17, -58, 34, 34, 10); c.fill(); c.fillStyle = toc; c.beginPath(); c.arc(0, -70, 19, 0, 7); c.fill(); if (no) { c.beginPath(); c.ellipse(0, -94, 13, 11, 0, 0, 7); c.fill(); rr(c, -15, -72, 30, 40, 13); c.fill(); var w = Math.sin(E.t * 14) * 4; c.fillStyle = '#8fc0f5'; [-1, 1].forEach(function (z) { c.beginPath(); c.moveTo(0, -84); c.quadraticCurveTo(z * 20, -98 + w, z * 30, -86); c.quadraticCurveTo(z * 16, -78, 0, -84); c.moveTo(z * 2, -83); c.quadraticCurveTo(z * 22, -70, z * (26 + w), -48); c.quadraticCurveTo(z * 12, -66, z * 2, -83); c.fill(); }); c.fillStyle = '#ffd54a'; c.beginPath(); c.arc(0, -84, 4, 0, 7); c.fill(); } else { c.beginPath(); c.arc(0, -90, 8, 0, 7); c.fill(); }
      c.fillStyle = mau; rr(c, -34, -40, 68, 36, 12); c.fill(); c.fillStyle = 'rgba(255,255,255,.35)'; rr(c, -28, -37, 56, 8, 4); c.fill();
      c.fillStyle = '#fff3cf'; rr(c, -15, -28, 30, 18, 4); c.fill(); c.fillStyle = '#b02a22'; c.font = '16px ' + KAI; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(no ? '瑶' : ten[0], 0, -18);
      c.fillStyle = '#e8403a'; c.fillRect(-32, -24, 9, 6); c.fillRect(23, -24, 9, 6); c.fillStyle = '#777'; c.beginPath(); c.arc(-20, -4, 5, 0, 7); c.arc(20, -4, 5, 0, 7); c.fill();
      c.restore(); if (!no) label(c, x, y - 118 * s, ten, Math.max(12, 20 * s), { bg: 'rgba(255,255,255,.85)', bd: mau });
    }
    function re(d) { var n = clamp(L + d, 0, 2); if (n !== L) { L = n; noise(.12, 1400, { v: .06 }); } }
    function qua() { // xe chạm hàng biển
      var Q = q(), p = pj(L - 1, 1), dung = B[L] === Q.a; chay += dung ? 1.3 : .75; u = -1;
      if (dung) { nitro = 1.7; fx.vu(); right(p.x, p.y - 70); } else { xoay = 1; wrong(p.x, p.y - 60, 1); } next(1.9);
    }
    return {
      ten: 'Chạm bên trái, bên phải (hoặc vuốt) để đổi làn, lao vào biển có đáp án đúng.', nhip: 138, khongTim: 1, tai: ['evergreen-tree', 'deciduous-tree', 'cherry-blossom', 'red-paper-lantern', 'coin', 'trophy'],
      _dich: function () { return u >= 0 ? { L: L, d: B.indexOf(q().a), u: u } : null; },
      hoi: function (Q) { B = shuffle([Q.a].concat(shuffle(Q.o.map(function (_, i) { return i; }).filter(function (i) { return i !== Q.a; })).slice(0, 2))); while (B.length < 3) B.push(null); u = 0; },
      cuoi: function () { dich = 0; nitro = 2.5; fx.vu(); },
      up: function (dt) {
        dat(); nitro -= dt; xoay = Math.max(0, xoay - dt * 1.1); var v = nitro > 0 ? 2.1 : xoay > 0 ? .35 : 1; sp += (v - sp) * Math.min(1, dt * 5); pos += sp * dt * 7; cong = Math.sin(pos * .045) * .55 * Math.min(1, pos / 20);
        var tx = L - 1; tilt += ((tx - X) * .5 - tilt) * Math.min(1, dt * 10); X += (tx - X) * Math.min(1, dt * 9);
        if (u >= 0) { u += dt / (E.i < 2 ? 5.2 : 4.4); if (u >= 1) qua(); }
        P += (chay + (u > 0 ? u * .9 * 0 : 0) - P) * Math.min(1, dt * 1.4); var f = Math.max(0, (E.i + Math.max(0, u)));
        DT.forEach(function (d, j) { d.p += (d.t * f + Math.sin(E.t * .6 + j * 2) * .12 * Math.min(1, f) - d.p) * Math.min(1, dt * 2); });
        hang = 1 + DT.filter(function (d) { return d.p > P + (u > 0 ? u : 0); }).length;
        if (R() < dt * 1.1 && dich == null) { var l = Math.floor(R() * 3) - 1; for (var i = 0; i < 3; i++) C.push({ l: l, z: 1 + i * .1 }); }
        sc -= dt * sp; if (sc <= 0) { sc = .3; [-1, 1].forEach(function (s) { DO.push({ s: s, l: s * rnd(2.05, 3.2), z: 1.3, n: pick(['evergreen-tree', 'deciduous-tree', 'cherry', 'cherry', 'red-paper-lantern']) }); }); }
        [C, DO].forEach(function (A) { A.forEach(function (o) { o.z -= dt * sp * .42; }); }); DO = DO.filter(function (o) { return o.z > -.07; });
        C = C.filter(function (o) { if (o.z < .02 && o.z > -.04 && Math.abs(o.l - X) < .4) { fx.xu(); E.pts += 1; hud(); var p = pj(o.l, 1); burst(p.x, p.y - 30, ['#ffd54a', '#fff'], 5, { v: 160 }); return false; } return o.z > -.07; });
        if (dich != null) { dich += dt / 1.6; if (dich >= 1 && dich < 9) { dich = 9; E.hang = hang; fx.thang(); for (var i = 0; i < 5; i++) hen(i * .25, function () { burst(rnd(.1, .9) * E.W, rnd(E.T, E.H * .5), ['#ffd54a', '#ff5a5a', '#5ac8ff', '#7be07b', '#ff9ae0'], 40, { v: 420, d: 1.5 }); }); hen(2, end); } }
      },
      ve: function (c) {
        dat(); var W = E.W, H = E.H; c.fillStyle = grad(c, hy + 30, [[0, '#5fb9ee'], [1, '#d9f1fb']]); c.fillRect(0, 0, W, hy + 4); [0, 1, 2].forEach(function (i) { var x = ((i * 190 + 60 - cong * 60 + E.t * 5) % (W + 160)) - 80; spr(c, 'cloud', x, hy - 58 + (i % 2) * 24, 74); });
        c.save(); c.beginPath(); c.rect(0, 0, W, hy + 2); c.clip(); c.translate(-60 - cong * 60, 0); hills(c, W + 160, hy + 6, 48, '#8fc3a4', 2); hills(c, W + 160, hy + 10, 26, '#6fae84', 4); c.restore();
        for (var y = Math.ceil(hy); y < H; y += 2) { var k = (y + 1 - hy) / (ba - hy), z = (1 / Math.max(k, .01) - 1) / 9, b = Math.floor(z * 16 + pos * .42 * 16 / 7) & 1, m = pj(0, k).x, w = LW * 1.62 * k; c.fillStyle = b ? '#7cc55c' : '#72b953'; c.fillRect(0, y, W, 2); c.fillStyle = b ? '#f4f1ea' : '#d6483f'; c.fillRect(m - w * 1.07, y, w * 2.14, 2); c.fillStyle = b ? '#5d6068' : '#585b63'; c.fillRect(m - w, y, w * 2, 2); if (b) { c.fillStyle = '#f7f3e6'; [-.5, .5].forEach(function (l) { c.fillRect(m + l * LW * k * 1.0 - 2.5 * k, y, 5 * k, 2); }); } }
        var D = []; DO.forEach(function (o) { D.push([o.z, function () { var k = 1 / (1 + o.z * 9), p = pj(o.l, k), s = 170 * k; if (o.n === 'cherry') { c.fillStyle = '#7a4a34'; c.fillRect(p.x - 5 * k, p.y - 70 * k, 10 * k, 70 * k); c.fillStyle = '#f8b6cb'; [[-26, -88, 30], [24, -92, 32], [0, -118, 34]].forEach(function (a) { c.beginPath(); c.arc(p.x + a[0] * k, p.y + a[1] * k, a[2] * k, 0, 7); c.fill(); }); c.fillStyle = '#fbd3df'; c.beginPath(); c.arc(p.x - 6 * k, p.y - 112 * k, 18 * k, 0, 7); c.fill(); } else spr(c, o.n, p.x, p.y - s * .46, o.n === 'red-paper-lantern' ? s * .55 : s); }]); });
        C.forEach(function (o) { if (o.z > 1) return; D.push([o.z, function () { var k = 1 / (1 + o.z * 9), p = pj(o.l, k); c.save(); c.translate(p.x, p.y - 26 * k); c.scale(Math.abs(Math.cos(E.t * 5 + o.z * 9)) * .85 + .15, 1); spr(c, 'coin', 0, 0, 40 * k); c.restore(); }]); });
        DT.forEach(function (d) { var r = d.p - P - (u > 0 ? u : 0), z = .05 + r * .22; if (z > .03 && z < 1) D.push([z, function () { var k = 1 / (1 + z * 9), p = pj(d.x + Math.sin(E.t + d.t * 9) * .15, k); kart(c, p.x, p.y, k * 1.02, d.c, d.h, 0, 0, 0, d.n); }]); });
        if (dich != null && dich < 1.3) D.push([1 - dich, function () { var k = 1 / (1 + Math.max(0, 1 - dich) * 9), p = pj(0, k), w = LW * 1.75 * k; c.fillStyle = '#c0392b'; c.fillRect(p.x - w, p.y - 250 * k, 12 * k, 250 * k); c.fillRect(p.x + w - 12 * k, p.y - 250 * k, 12 * k, 250 * k); for (var i = 0; i < 16; i++) for (var j = 0; j < 3; j++) { c.fillStyle = (i + j) & 1 ? '#222' : '#fff'; c.fillRect(p.x - w + i * w / 8, p.y - (290 - j * 20) * k, w / 8 + 1, 20 * k + 1); } label(c, p.x, p.y - 320 * k, '终点 ĐÍCH', 50 * k + 6); }]);
        D.sort(function (a, b) { return b[0] - a[0]; }).forEach(function (d) { d[1](); });
        if (u >= 0) { var k = .5 + .5 * Math.pow(u, 1.8), Q = q(); B.forEach(function (i, l) { if (i == null) return; var p = pj(l - 1, k), w = LW * .94 * k, s = Math.min(1, u * 12), al = l === L; c.save(); c.translate(p.x, p.y); c.scale(1, s); c.fillStyle = 'rgba(0,0,0,.25)'; c.beginPath(); c.ellipse(0, 2, w * .5, 7 * k, 0, 0, 7); c.fill(); c.fillStyle = '#23211f'; rr(c, -w * .42, -14 * k, 14 * k, 18 * k, 4); c.fill(); rr(c, w * .42 - 14 * k, -14 * k, 14 * k, 18 * k, 4); c.fill(); var bh = 96 * k; rr(c, -w / 2, -bh - 6 * k, w, bh, 10 * k); c.fillStyle = al ? '#fff6d6' : '#fffaf0'; c.fill(); c.lineWidth = (al ? 6 : 4) * k; c.strokeStyle = al ? '#e0a521' : '#b02a22'; c.stroke(); c.restore();
          var t = Q.o[i], zh = isZh(t), z = (zh ? 56 : 32) * k; c.fillStyle = '#33230f'; c.textAlign = 'center'; c.textBaseline = 'middle'; vua(c, t, p.x, p.y - 54 * k * s, w * .9, z, zh); }); }
        var x = pj(X, 1).x; kart(c, x, ba, Math.min(1.12, LW / 104), '#d9a32f', '#2c2320', tilt * .5 + (xoay > 0 ? Math.sin(xoay * 14) * .5 : 0) + Math.sin(E.t * 40) * .006 * sp, nitro > 0, 1, '');
        if (nitro > 0) { c.strokeStyle = 'rgba(255,255,255,.5)'; c.lineWidth = 2; for (var i = 0; i < 16; i++) { var a = rnd(0, 7), r0 = rnd(.35, .5) * H; c.beginPath(); c.moveTo(W / 2 + Math.cos(a) * r0, hy + Math.sin(a) * r0); c.lineTo(W / 2 + Math.cos(a) * r0 * 1.35, hy + Math.sin(a) * r0 * 1.35); c.stroke(); } }
        label(c, 48, E.T + 18, 'Hạng ' + hang + '/4', 24, { bg: hang === 1 ? '#ffe27a' : '#fff', bd: '#b02a22' });
      },
      xuong: function (x) { E.vx = x; E.daRe = 0; },
      keo: function (x) { if (!E.daRe && Math.abs(x - E.vx) > 34) { re(x > E.vx ? 1 : -1); E.daRe = 1; } },
      len: function (x) { if (E.daRe) return; var me = pj(X, 1).x; re(x > me ? 1 : -1); },
      phim: function (k) { if (k === 'ArrowLeft') re(-1); if (k === 'ArrowRight') re(1); }
    };
  }
  function vua(c, t, x, y, mw, z, zh) { // chữ vừa khung, dài thì xuống 2 dòng
    var f = function (s) { return (zh ? '' : '700 ') + s + 'px ' + (zh ? KAI : SANS); }; c.font = f(z); var w = c.measureText(t).width;
    if (w <= mw) return c.fillText(t, x, y);
    var sp = t.indexOf(' ') > 0, a = [t]; if (w > mw * 1.25) { if (sp) { var W = t.split(' '), tot = 1e9, i, m0; for (i = 1; i < W.length; i++) { m0 = Math.max(c.measureText(W.slice(0, i).join(' ')).width, c.measureText(W.slice(i).join(' ')).width); if (m0 < tot) { tot = m0; a = [W.slice(0, i).join(' '), W.slice(i).join(' ')]; } } } else if (zh) { var n = Math.ceil(t.length / 2); a = [t.slice(0, n), t.slice(n)]; } }
    var m = Math.max.apply(null, a.map(function (s) { return c.measureText(s).width; })); if (m > mw) z = z * mw / m; if (a.length > 1) z = Math.min(z, 40); c.font = f(z); a.forEach(function (s, i) { c.fillText(s, x, y + (i - (a.length - 1) / 2) * z * 1.1); });
  }

  /* ================= 3. 打鸭子 Bắn vịt ================= */
  function banvit() {
    var A = [], T = [], sung = 0, vang = 0, J = [];
    var s0 = 1; function vit(i, k, n) { var s, ao = E.H * .74, d = clamp(Math.min(E.W * .26, (ao - E.T - 118) / n * 1.05), 78, 128); s = k % 2 ? s0 : -s0; return { i: i, s: s, x: s > 0 ? -d * (.6 + Math.floor(k / 2) * 1.1) : E.W + d * (.6 + Math.floor(k / 2) * 1.1), y0: E.T + 58 + (ao - E.T - 118) * (k + .5) / n, d: d, v: rnd(62, 92) + E.i * 5, f: rnd(0, 6), a: rnd(10, 26) }; }
    return {
      ten: 'Chạm vào con vịt mang chữ đúng để bắn nước cho nó rơi xuống ao.', nhip: 112, tai: ['duck', 'goose', 'water-pistol', 'lotus', 'sheaf-of-rice', 'cloud', 'feather'],
      _dich: function () { return A.filter(function (o) { return o.i === q().a && !o.roi && o.x > 0 && o.x < E.W; })[0]; },
      hoi: function (Q) { A = A.filter(function (o) { return o.roi || o.di; }); s0 *= -1; shuffle(Q.o.map(function (_, i) { return i; })).forEach(function (i, k) { A.push(vit(i, k, Q.o.length)); }); if (E.i % 3 === 2) hen(1.5, function () { var v = vit(null, 0, 3); v.vang = 1; v.v = 230; A.push(v); }); },
      up: function (dt) { A.forEach(function (o) { o.f += dt * (o.di ? 22 : 11); if (o.roi) { o.vy += 900 * dt; o.y += o.vy * dt; o.x += o.s * 30 * dt; o.rot += 7 * dt; if (o.y > E.H * .8 && !o.tom) { o.tom = 1; fx.tom(); burst(o.x, E.H * .8, ['#bfe8ff', '#fff', '#6cc3ee'], 24, { v: 300, up: 220 }); } } else { o.x += o.s * o.v * (o.di ? 4 : 1) * dt; o.y = o.y0 + Math.sin(E.t * 1.7 + o.y0) * o.a - (o.di ? 60 : 0); if (!o.di && !o.vang) { if (o.x > E.W + o.d * .7 && o.s > 0) o.x = -o.d * .7; if (o.x < -o.d * .7 && o.s < 0) o.x = E.W + o.d * .7; } } });
        A = A.filter(function (o) { return o.roi ? !o.tom : (o.di || o.vang) ? o.x > -200 && o.x < E.W + 200 : 1; }); J.forEach(function (j) { j.t += dt; }); J = J.filter(function (j) { return j.t < .28; }); },
      ve: function (c) {
        bg(function (c, W, H) { c.fillStyle = grad(c, H * .75, [[0, '#7cc9f2'], [1, '#e9f7e4']]); c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,244,190,.9)'; c.beginPath(); c.arc(W * .16, H * .28, 34, 0, 7); c.fill(); hills(c, W, H * .7, 90, '#a9d3a0', 1); hills(c, W, H * .75, 46, '#7fbb78', 4); c.fillStyle = grad(c, H, [[.72, '#58b4d8'], [1, '#2a7fae']]); c.fillRect(0, H * .755, W, H); c.fillStyle = '#5d9f55'; c.beginPath(); c.ellipse(W / 2, H * .757, W * .7, 9, 0, 0, 7); c.fill(); });
        [0, 1, 2].forEach(function (i) { spr(c, 'cloud', ((i * 210 + E.t * 9) % (E.W + 200)) - 100, E.T + 40 + i * 46, 90, 0, 0, .75); });
        A.forEach(function (o) { var fl = o.s > 0, fy = Math.sin(o.f); if (o.vang) { c.fillStyle = 'rgba(255,220,80,.45)'; c.beginPath(); c.arc(o.x, o.y, o.d * .55 + fy * 3, 0, 7); c.fill(); }
          c.save(); c.translate(o.x, o.y); if (o.rot) c.rotate(o.rot); if (fl) c.scale(-1, 1); spr(c, o.vang ? 'goose' : 'duck', 0, 0, o.d * .8, .12); c.fillStyle = o.vang ? '#c98a5a' : '#e4e0ea'; c.strokeStyle = 'rgba(80,60,90,.3)'; c.lineWidth = 1.5; c.translate(o.d * .1, o.d * .02); c.rotate(-.5 + fy * .85); c.beginPath(); c.ellipse(o.d * .2, -o.d * .02, o.d * .27, o.d * .11, 0, 0, 7); c.fill(); c.stroke(); c.restore();
        }); A.forEach(function (o) { if (o.i != null && !o.roi && !o.di) { c.strokeStyle = '#7a5a2b'; c.lineWidth = 2; c.beginPath(); c.moveTo(o.x - 14, o.y + o.d * .22); c.lineTo(o.x - 14, o.y + o.d * .42); c.moveTo(o.x + 14, o.y + o.d * .22); c.lineTo(o.x + 14, o.y + o.d * .42); c.stroke(); label(c, o.x, o.y + o.d * .55, q().o[o.i], o.d * .34, { max: o.d * 1.25 }); } });
        c.fillStyle = 'rgba(255,255,255,.25)'; for (var i = 0; i < 10; i++) c.fillRect((i * 97 + E.t * 14) % (E.W + 60) - 60, E.H * (.79 + (i % 5) * .04), 46, 2.5);
        [[.12, .84], [.86, .82], [.7, .93]].forEach(function (p, i) { spr(c, 'lotus', p[0] * E.W, p[1] * E.H + Math.sin(E.t + i) * 3, 54); }); [.03, .1, .93, .99].forEach(function (p, i) { spr(c, 'sheaf-of-rice', p * E.W, E.H * .755 - 14, 78, Math.sin(E.t * 1.3 + i) * .06, i > 1); });
        var gx = E.W / 2, gy = E.H - 34; J.forEach(function (j) { var k = 1 - j.t / .28; c.strokeStyle = 'rgba(190,235,255,' + k + ')'; c.lineCap = 'round'; c.lineWidth = 12 * k; c.beginPath(); c.moveTo(gx, gy - 20); c.lineTo(j.x, j.y); c.stroke(); c.strokeStyle = 'rgba(255,255,255,' + k + ')'; c.lineWidth = 4 * k; c.stroke(); });
        spr(c, 'water-pistol', gx, gy, 96, sung > -PI / 2 ? sung : sung + PI, sung > -PI / 2);
      },
      xuong: function (x, y) {
        sung = Math.atan2(Math.min(y, E.H - 90) - E.H + 34, x - E.W / 2); J.push({ x: x, y: y, t: 0 }); fx.nuoc(); burst(x, y, ['#bfe8ff', '#fff'], 9, { v: 170 });
        var b = null, bd = 1e9; A.forEach(function (o) { if (o.roi || o.di) return; var d = Math.hypot(o.x - x, (o.y + (o.i != null ? o.d * .2 : 0)) - y); if (d < o.d * .62 && d < bd) { b = o; bd = d; } }); if (!b) return;
        if (b.vang) { b.roi = 1; b.vy = -200; b.rot = 0; fx.xu(); addPts(30, b.x, b.y); return; } if (E.khoa) return;
        if (b.i === q().a) { b.roi = 1; b.vy = -260; b.rot = 0; burst(b.x, b.y, ['#fff', '#e4e0ea', '#2f7d3b'], 14, { g: 120, v: 200, d: 1.4 }); right(b.x, b.y); A.forEach(function (o) { if (!o.roi) { o.di = 1; } }); fx.quac(); next(1.7); }
        else { fx.quac(); b.v *= 1.5; b.s *= -1; wrong(b.x, b.y); }
      }
    };
  }

  /* ================= 4. 打小鸡 Bắn gà không gian ================= */
  function banga() {
    var A = [], D = [], G = [], M = [], x = 0, tx = null, bat = 0, trung = 0, ST = [], trum = null, cho = 0;
    function xep(Q) { var n = Q.o.length, w = E.W, tr = E.i >= E.qs.length - 3 && E.qs.length >= 6; if (tr && !trum) { trum = { hp: 3, y: -140, x: w / 2, j: 0 }; chu(w / 2, E.H * .45, 'GÀ TRÙM XUẤT HIỆN!', '#ff8a80', 32); fx.bum(); E.sh = .5; } var L = shuffle(Q.o.map(function (_, i) { return i; })); A = L.map(function (i, k) { return { i: i, k: k, n: n, t: -k * .12, hit: 0 }; }); }
    function vt(o) { var n = o.n, s = clamp(E.W * .2, 72, 108); if (trum) { var a = E.t * .7 + o.k * 2 * PI / n; return { x: trum.x + Math.cos(a) * Math.min(E.W * .34, 210), y: trum.y + 22 + Math.sin(a) * 96, s: s * .82 }; }
      var c = E.W > 620 ? n : 2, h = Math.floor(o.k / c), cot = o.k % c, day = Math.min(n - h * c, c), g = Math.min(E.W / (c + .5), 190), lac = Math.sin(E.t * .9 + h * 1.4) * Math.min(E.W * .12, 90), vao = Math.pow(1 - clamp(o.t, 0, 1), 3); return { x: E.W / 2 + (cot - (day - 1) / 2) * g + lac, y: E.T + 62 + h * s * 1.5 + Math.sin(E.t * 2 + o.k) * 7 - vao * 420, s: s }; }
    return {
      ten: 'Chạm vào con gà mang chữ đúng để bắn. Kéo ngón tay sang hai bên để né trứng.', nhip: 126, tai: ['chicken', 'front-facing-baby-chick', 'rooster', 'egg', 'poultry-leg', 'full-moon', 'cloud', 'crown', 'img/nv/yaoyao.webp'],
      _dich: function () { return (function () { var o = A.filter(function (o) { return o.i === q().a && o.t >= 1; })[0]; return o && vt(o); })(); },
      hoi: function (Q) { xep(Q); },
      up: function (dt) {
        if (!x) x = E.W / 2; cho -= dt; if (tx != null) x += clamp(tx - x, -E.W * 2.6 * dt, E.W * 2.6 * dt); x = clamp(x, 34, E.W - 34);
        if (trum) { trum.y += (E.T + 110 - trum.y) * Math.min(1, dt * 1.5); trum.x = E.W / 2 + Math.sin(E.t * .5) * E.W * .08; trum.j = Math.max(0, trum.j - dt); }
        A.forEach(function (o) { o.t += dt * 1.4; o.hit = Math.max(0, o.hit - dt); }); D.forEach(function (d) { if (d.o) { var p = vt(d.o), a = Math.atan2(p.y - d.y, p.x - d.x); d.vx = Math.cos(a) * 1000; d.vy = Math.sin(a) * 1000; } d.x += d.vx * dt; d.y += d.vy * dt; });
        trung -= dt; if (trung <= 0 && !E.khoa && A.length && E.qt > 1.2) { trung = Math.max(1.1, 2.2 - E.i * .1); var p = vt(pick(A)); G.push({ x: p.x, y: p.y + 20, r: rnd(-2, 2), v: rnd(150, 190) + E.i * 7 }); fx.cuc(); }
        G.forEach(function (g) { g.y += g.v * dt; if (!g.vo && Math.abs(g.x - x) < 34 && Math.abs(g.y - (E.H - 74)) < 40) { g.vo = 1; bat = 1.2; E.sh = .3; fx.no(); burst(g.x, g.y, ['#ffd54a', '#fff6d6'], 16); if (!E.khoa) { E.tim--; E.combo = 0; hud(); chu(x, E.H - 140, 'Dính trứng!', '#ffb4a8', 22); if (E.tim <= 0) { E.khoa = true; hen(1.2, end); } } } if (!g.vo && g.y > E.H - 14) { g.vo = 1; burst(g.x, E.H - 14, ['#ffd54a', '#fff6d6'], 7, { v: 140 }); } }); G = G.filter(function (g) { return !g.vo; }); bat -= dt;
        M.forEach(function (m) { m.vy += 420 * dt; m.y += m.vy * dt; m.x += m.vx * dt; m.r += 4 * dt; if (!m.x0 && Math.abs(m.x - x) < 46 && Math.abs(m.y - (E.H - 74)) < 50) { m.x0 = 1; fx.xu(); addPts(5, m.x, m.y - 20); } }); M = M.filter(function (m) { return !m.x0 && m.y < E.H + 40; });
        D = D.filter(function (d) { if (d.y < E.T - 20 || d.x < -20 || d.x > E.W + 20) return false; if (d.o && A.indexOf(d.o) < 0) return false; for (var j = 0; j < A.length; j++) { var o = A[j], p = vt(o); if (d.trat || (d.o && d.o !== o)) continue; if (Math.abs(p.x - d.x) < p.s * .5 && Math.abs(p.y + 8 - d.y) < p.s * .55) { trungga(o, p); return false; } } return true; });
      },
      ve: function (c) {
        bg(function (c, W, H) { c.fillStyle = grad(c, H, [[0, '#141a4a'], [.6, '#3b2a78'], [1, '#8a4a92']]); c.fillRect(0, 0, W, H); var g = c.createRadialGradient(W * .8, H * .5, 0, W * .8, H * .5, W * .6); g.addColorStop(0, 'rgba(255,130,190,.25)'); g.addColorStop(1, 'rgba(255,130,190,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); });
        if (!ST.length) for (var i = 0; i < 70; i++) ST.push([R(), R(), rnd(.6, 2.4)]); ST.forEach(function (s) { c.fillStyle = 'rgba(255,255,255,' + (.35 + .5 * Math.abs(Math.sin(E.t * s[2] + s[0] * 9))) + ')'; c.fillRect(s[0] * E.W, (s[1] * E.H + E.t * s[2] * 24) % E.H, s[2], s[2] * 1.6); }); spr(c, 'full-moon', E.W * .87, E.H * .6, 60, 0, 0, .55);
        if (trum) { var b = trum.j > 0 ? rnd(-6, 6) : 0; spr(c, 'rooster', trum.x + b, trum.y, 170, Math.sin(E.t * 3) * .05); spr(c, 'crown', trum.x - 34 + b, trum.y - 92, 52, -.15); rr(c, trum.x - 60, trum.y + 86, 120, 12, 6); c.fillStyle = 'rgba(0,0,0,.5)'; c.fill(); if (trum.hp > 0) { rr(c, trum.x - 58, trum.y + 88, 116 * trum.hp / 3, 8, 4); c.fillStyle = '#ff5a5a'; c.fill(); } }
        A.forEach(function (o) { var p = vt(o), fl = Math.sin(E.t * 12 + o.k); c.fillStyle = '#efeaf6'; [-1, 1].forEach(function (s) { c.save(); c.translate(p.x + s * p.s * .3, p.y + 4); c.scale(s, 1); c.rotate(-.35 + fl * .5); c.beginPath(); c.ellipse(p.s * .2, 0, p.s * .27, p.s * .12, 0, 0, 7); c.fill(); c.restore(); }); spr(c, 'chicken', p.x + (o.hit > 0 ? rnd(-5, 5) : 0), p.y - 4, p.s * .92); });
        A.forEach(function (o) { var p = vt(o); if (!E.khoa) label(c, p.x, p.y + p.s * .42, q().o[o.i], p.s * .4, { max: p.s * 1.5, bg: o.hit > 0 ? '#ffd0c8' : null }); });
        D.forEach(function (d) { c.strokeStyle = 'rgba(120,230,255,.5)'; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(d.x, d.y); c.lineTo(d.x - d.vx * .026, d.y - d.vy * .026); c.stroke(); c.strokeStyle = '#fff'; c.lineWidth = 3; c.stroke(); });
        G.forEach(function (g) { spr(c, 'egg', g.x, g.y, 34, Math.sin(g.y / 40) * .3); }); M.forEach(function (m) { spr(c, 'poultry-leg', m.x, m.y, 42, m.r); });
        if (!(bat > 0 && Math.sin(E.t * 40) > 0)) { var y = E.H - 58 + Math.sin(E.t * 3) * 4; spr(c, 'cloud', x, y + 18, 104); spr(c, 'img/nv/yaoyao.webp', x, y - 32, 98, clamp(((tx == null ? x : tx) - x) / 500, -.2, .2)); spr(c, 'cloud', x + 6, y + 30, 84, 0, 1, .95); }
      },
      xuong: function (px) { E.x0 = px; E.dx = 0; },
      keo: function (px) { if (Math.abs(px - E.x0) > 10) E.dx = 1; if (E.dx) tx = px; },
      len: function (px, py) { if (!E.dx) { var b = null, bd = 1e9; A.forEach(function (o) { var p = vt(o), d = Math.hypot(p.x - px, p.y + p.s * .2 - py); if (d < p.s * .75 && d < bd) { b = o; bd = d; } }); bandan(b, px, py); } },
      phim: function (k) { if (k === 'ArrowLeft') tx = x - 90; if (k === 'ArrowRight') tx = x + 90; if (k === ' ') bandan(); }
    };
    function bandan(o, px, py) { if (cho > 0) return; cho = .18; var a = py == null ? -PI / 2 : Math.atan2(Math.min(py, E.H - 160) - E.H + 120, px - x); D.push({ x: x, y: E.H - 120, o: o, trat: py != null && !o, vx: Math.cos(a) * 1000, vy: Math.sin(a) * 1000 }); fx.ban(); }
    function trungga(o, p) {
      if (E.khoa) return; if (o.i !== q().a) { if (o.hit > 0) return; o.hit = .8; fx.cuc(); G.push({ x: p.x, y: p.y + 20, v: 230 }); wrong(p.x, p.y); return; }
      A = A.filter(function (z) { return z !== o; }); fx.bum(); burst(p.x, p.y, ['#fff', '#efeaf6', '#ffd54a'], 24, { g: 150, v: 260, d: 1.4 }); M.push({ x: p.x, y: p.y, vx: 0, vy: -160, r: 0 }); right(p.x, p.y); A.forEach(function (z, i) { hen(.25 + i * .12, function () { var v = vt(z); burst(v.x, v.y, ['#fff', '#efeaf6'], 10, { g: 100 }); M.push({ x: v.x, y: v.y, vx: 0, vy: -100, r: 1 }); A = A.filter(function (y) { return y !== z; }); }); });
      if (trum) { trum.hp--; trum.j = .6; if (trum.hp <= 0) { var t = trum; hen(.5, function () { fx.bum(); E.sh = .7; burst(t.x, t.y, ['#ff7043', '#ffca28', '#fff', '#8d3b2a'], 70, { v: 560, d: 1.6 }); for (var i = 0; i < 9; i++) M.push({ x: t.x, y: t.y, vx: rnd(-160, 160), vy: rnd(-320, -80), r: 0 }); trum = null; addPts(50, t.x, t.y); }); return next(3.2); } } next(1.8);
    }
  }

  /* ================= 5. 钓鱼 Câu cá ================= */
  function cauca() {
    var A = [], x = 0, tx = null, H = null, hen1 = null, BO = [], my;
    function ca(i, k, n) { var s = R() < .5 ? 1 : -1; return { i: i, s: s, x: rnd(.1, .9) * E.W, y: 0, k: (k + .55) / n, v: rnd(28, 54) + E.i * 3, d: clamp(E.W * .27, 96, 132), n: pick(['fish', 'tropical-fish']), f: rnd(0, 6) }; }
    return {
      ten: 'Chạm vào chỗ muốn câu: thuyền chèo tới đó rồi thả câu. Nhắm trúng con cá mang chữ đúng!', nhip: 100, tai: ['fish', 'tropical-fish', 'blowfish', 'shark', 'crab', 'spiral-shell', 'hook', 'canoe', 'cloud', 'img/nv/yaoyao.webp'],
      _dich: function () { return (function () { if (H) return null; var o = A.filter(function (o) { return o.i === q().a && !o.bat; })[0]; if (!o) return null; var tt = (o.y - my) / 560, f = function (z) { return z.x + z.s * z.v * tt; }, X = f(o); return Math.abs(X - x) < 12 && !A.some(function (z) { return z !== o && z.y < o.y && Math.abs(f(z) - X) < z.d * .45; }) ? { x: x, y: o.y } : null; })(); },
      hoi: function (Q) { A = A.filter(function (o) { return o.bat; }).concat(shuffle(Q.o.map(function (_, i) { return i; })).map(function (i, k) { return ca(i, k, Q.o.length); })); },
      up: function (dt) {
        my = E.T + 96; if (!x) x = E.W / 2; if (tx != null && !H) { x += clamp(tx - x, -420 * dt, 420 * dt); if (hen1 && Math.abs(x - tx) < 6) { H = { y: my, v: 1 }; hen1 = null; fx.nuoc(); } }
        A.forEach(function (o) { o.f += dt * 7; if (o.bat) { o.x = x; o.y = H ? H.y + 22 : my; return; } o.x += o.s * o.v * dt * (o.so > 0 ? 3 : 1); o.so = (o.so || 0) - dt; if (o.x > E.W - o.d * .35) o.s = -1; if (o.x < o.d * .35) o.s = 1; o.y = my + 62 + (E.H - my - 150) * o.k + Math.sin(E.t * 1.3 + o.f * .1 + o.k * 9) * 8; });
        if (H) { H.y += H.v * (H.v > 0 ? 560 : 640) * dt; if (H.v > 0) { for (var j = 0; j < A.length; j++) { var o = A[j]; if (!o.bat && !E.khoa && Math.abs(o.x - x) < o.d * (o.i === q().a ? .5 : .3) && Math.abs(o.y - H.y) < o.d * .26) { H.v = -1; if (o.i === q().a) { o.bat = 1; right(o.x, o.y); } else { o.so = 1.5; o.phong = 1.4; o.s *= -1; wrong(o.x, o.y); } break; } } if (H.y > E.H - 40) H.v = -1; } else if (H.y <= my) { var b = A.filter(function (o) { return o.bat; })[0]; H = null; if (b) { A = []; fx.tom(); burst(x, my, ['#bfe8ff', '#fff'], 26, { up: 240 }); burst(x, my - 40, ['#ffd54a', '#fff'], 14); next(.7); } } }
        A.forEach(function (o) { if (o.phong > 0) o.phong -= dt; }); if (R() < dt * 3) BO.push({ x: rnd(0, 1) * E.W, y: E.H, r: rnd(2, 7) }); BO.forEach(function (b) { b.y -= 60 * dt; b.x += Math.sin(b.y / 20) * .4; }); BO = BO.filter(function (b) { return b.y > my + 8; });
      },
      ve: function (c) {
        my = E.T + 96; if (!x) x = E.W / 2; var W = E.W, Ho = E.H; c.fillStyle = grad(c, my, [[0, '#ffd9a0'], [1, '#fff2d6']]); c.fillRect(0, 0, W, my); [0, 1].forEach(function (i) { spr(c, 'cloud', ((i * 260 + E.t * 8) % (W + 160)) - 80, E.T + 22, 70, 0, 0, .8); });
        c.fillStyle = grad(c, Ho, [[my / Ho, '#4fc0df'], [.7, '#1d78b0'], [1, '#114a80']]); c.fillRect(0, my, W, Ho - my); c.save(); c.globalAlpha = .12; c.fillStyle = '#fff'; for (var i = 0; i < 5; i++) { var a = W * (i + .2) / 5 + Math.sin(E.t * .4 + i) * 20; c.beginPath(); c.moveTo(a, my); c.lineTo(a + 34, my); c.lineTo(a + 130, Ho); c.lineTo(a + 20, Ho); c.fill(); } c.restore();
        c.fillStyle = '#e6cf98'; c.beginPath(); c.moveTo(0, Ho); for (var z = 0; z <= W; z += 12) c.lineTo(z, Ho - 24 - Math.sin(z / 60) * 7); c.lineTo(W, Ho); c.fill(); c.lineCap = 'round'; for (var i = 0; i < 9; i++) { var b = W * (i + .4) / 9; c.strokeStyle = i % 2 ? '#2f9e6e' : '#e0697b'; c.lineWidth = 7; c.beginPath(); c.moveTo(b, Ho - 18); c.quadraticCurveTo(b + 10, Ho - 46, b + Math.sin(E.t * 1.4 + i) * 14, Ho - 64 - (i % 3) * 12); c.stroke(); } spr(c, 'crab', (E.t * 18) % (W + 80) - 40, Ho - 28, 38); spr(c, 'spiral-shell', W * .78, Ho - 24, 34); spr(c, 'shark', W + 120 - (E.t * 34) % (W + 900), Ho * .6, 150, 0, 0, .28);
        BO.forEach(function (b) { c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = 1.5; c.beginPath(); c.arc(b.x, b.y, b.r, 0, 7); c.stroke(); });
        A.forEach(function (o) { if (o.bat) return spr(c, o.n, o.x, o.y, o.d * .8, PI / 2); spr(c, o.phong > 0 ? 'blowfish' : o.n, o.x, o.y, o.d * (o.phong > 0 ? 1.05 : .95), Math.sin(o.f) * .07, o.s > 0); }); A.forEach(function (o) { if (!E.khoa && !o.bat) label(c, o.x, o.y + o.d * .38, q().o[o.i], o.d * .3, { max: o.d * 1.2 }); });
        var by = my - 6 + Math.sin(E.t * 2) * 3; if (H) { c.strokeStyle = '#fff'; c.lineWidth = 2; c.beginPath(); c.moveTo(x, by - 30); c.lineTo(x, H.y); c.stroke(); spr(c, 'hook', x + 4, H.y + 10, 34); }
        c.strokeStyle = '#7a4a24'; c.lineWidth = 4; c.beginPath(); c.moveTo(x - 38, by - 20); c.quadraticCurveTo(x - 16, by - 62, x, by - 32); c.stroke(); spr(c, 'img/nv/yaoyao.webp', x - 44, by - 34, 84); c.fillStyle = '#a5562c'; c.beginPath(); c.moveTo(x - 104, by - 8); c.quadraticCurveTo(x - 44, by + 8, x + 18, by - 8); c.quadraticCurveTo(x - 4, by + 24, x - 44, by + 24); c.quadraticCurveTo(x - 86, by + 24, x - 104, by - 8); c.fill(); c.fillStyle = '#c9743d'; c.fillRect(x - 88, by + 4, 86, 4);
        c.fillStyle = 'rgba(255,255,255,.55)'; c.beginPath(); c.moveTo(0, my + 5); for (var z = 0; z <= W; z += 10) c.lineTo(z, my + Math.sin(z / 24 + E.t * 2.4) * 4); for (z = W; z >= 0; z -= 10) c.lineTo(z, my + 6 + Math.sin(z / 24 + E.t * 2.4) * 4); c.fill();
      },
      xuong: function (px) { if (H) return; tx = clamp(px, 100 > E.W * .3 ? E.W * .1 : 60, E.W - 20); hen1 = 1; },
      phim: function (k) { if (H) return; if (k === 'ArrowLeft') tx = clamp(x - 70, 40, E.W); if (k === 'ArrowRight') tx = clamp(x + 70, 0, E.W - 20); if (k === ' ') { tx = x; hen1 = 1; } }
    };
  }

  /* ================= 6. 打地鼠 Đập chuột ================= */
  function dapchuot() {
    var O = [], B = [], cho = 0, o0 = 0;
    function lo() { var c = E.W > 700 ? 4 : 3, r = E.W > 700 ? 2 : 3, w = Math.min(E.W, 980), h = E.H - E.T - 30, L = []; for (var i = 0; i < c * r; i++) L.push({ x: (E.W - w) / 2 + w * (i % c + .5) / c, y: E.T + 24 + h * (Math.floor(i / c) + .78) / r, w: Math.min(w / c * .82, h / r * .95, 170) }); return L; }
    function troi() { var Q = q(), L = lo(), v = shuffle(L.map(function (_, i) { return i; })); O = shuffle(Q.o.map(function (_, i) { return i; })).map(function (i, k) { return { i: i, l: v[k], t: -k * .14, d: Math.max(2.3, 3.6 - E.i * .12), n: pick(['hamster', 'mouse-face', 'rabbit-face']) }; }); if (R() < .4 && v.length > O.length) O.push({ i: null, l: v[Q.o.length], t: -.5, d: 1.5, n: 'glowing-star' }); cho = O[0].d + .9; }
    return {
      ten: 'Con vật mang chữ đúng nhô lên thì đập thật nhanh! Đập trúng ngôi sao được thêm điểm.', nhip: 130, tai: ['hamster', 'mouse-face', 'rabbit-face', 'glowing-star', 'hammer', 'collision', 'cherry-blossom'],
      _dich: function () { return (function () { var o = O.filter(function (o) { return o.i === q().a && !o.dap && o.t > .3 && o.t < o.d - .3; })[0], l = o && lo()[o.l]; return l && { x: l.x, y: l.y - l.w * .3 }; })(); },
      hoi: function () { cho = .15; O = []; },
      up: function (dt) { cho -= dt; if (cho <= 0 && !E.khoa) troi(); O.forEach(function (o) { o.t += dt; if (o.dap) o.dap += dt; }); O = O.filter(function (o) { return o.dap ? o.dap < .6 : o.t < o.d; }); B.forEach(function (b) { b.t += dt; }); B = B.filter(function (b) { return b.t < .28; }); },
      ve: function (c) {
        bg(function (c, W, H) { c.fillStyle = grad(c, H, [[0, '#aee0f7'], [.24, '#d9f3d0'], [.3, '#93cf6d'], [1, '#5fa548']]); c.fillRect(0, 0, W, H); for (var i = 0; i < 140; i++) { c.strokeStyle = R() < .5 ? 'rgba(60,120,40,.35)' : 'rgba(200,240,150,.4)'; c.lineWidth = 2; var x = R() * W, y = H * .3 + R() * H * .7; c.beginPath(); c.moveTo(x, y); c.lineTo(x + rnd(-4, 4), y - rnd(5, 12)); c.stroke(); } for (i = 0; i < 16; i++) { var a = R() * W, b = H * .32 + R() * H * .66; c.fillStyle = pick(['#fff', '#ffd1e0', '#ffe27a']); for (var k = 0; k < 5; k++) { c.beginPath(); c.arc(a + Math.cos(k * 1.257) * 4, b + Math.sin(k * 1.257) * 4, 3, 0, 7); c.fill(); } } });
        var L = lo(); L.forEach(function (l, j) { var w = l.w, o = O.filter(function (z) { return z.l === j; })[0]; c.fillStyle = '#8a5a33'; c.beginPath(); c.ellipse(l.x, l.y, w * .56, w * .2, 0, 0, 7); c.fill(); c.fillStyle = '#3b2413'; c.beginPath(); c.ellipse(l.x, l.y, w * .47, w * .145, 0, 0, 7); c.fill();
          if (o && o.t > 0) { var h = clamp(Math.min(o.t / .18, (o.d - o.t) / .2), 0, 1); if (o.dap) h = Math.max(0, 1 - o.dap / .5); h = h * (2 - h); c.save(); c.beginPath(); c.rect(l.x - w, l.y - w * 2, w * 2, w * 2); c.ellipse(l.x, l.y, w * .47, w * .145, 0, 0, PI); c.clip(); var s = w * .92, y = l.y + s * .55 - h * s * 1.06; c.save(); c.translate(l.x, y + s * .5); if (o.dap) c.scale(1.18, .7); spr(c, o.n, 0, -s * .5, s, Math.sin(E.t * 9 + j) * .05); c.restore(); if (o.i != null && !o.dap) label(c, l.x, y + s * .3, q().o[o.i], w * .3, { max: w * 1.05 }); c.restore(); if (o.dap) [0, 1, 2].forEach(function (k) { var a = E.t * 7 + k * 2.1; spr(c, 'glowing-star', l.x + Math.cos(a) * w * .34, y - s * .4 + Math.sin(a) * 8, 20); }); }
          c.fillStyle = '#a36d40'; c.beginPath(); c.ellipse(l.x, l.y, w * .56, w * .2, 0, .12, PI - .12); c.ellipse(l.x, l.y, w * .47, w * .13, 0, PI - .1, .1, true); c.fill(); });
        B.forEach(function (b) { var k = Math.min(1, b.t / .09); spr(c, 'hammer', b.x + 34, b.y - 34, 96, .9 - k * 1.5); if (b.ok && b.t > .08) spr(c, 'collision', b.x, b.y, 90 * Math.min(1, b.t * 7), 0, 0, 1 - b.t / .3); });
      },
      xuong: function (x, y) {
        var L = lo(), h = null; O.forEach(function (o) { var l = L[o.l]; if (!o.dap && o.t > .06 && Math.abs(x - l.x) < l.w * .52 && y > l.y - l.w * .85 && y < l.y + l.w * .25) h = o; }); B.push({ x: x, y: y, t: 0, ok: !!h }); fx.bua(); if (!h) return;
        if (h.i == null) { h.dap = .01; fx.xu(); return addPts(15, x, y); } if (E.khoa) return; if (h.i === q().a) { h.dap = .01; right(x, y - 20); O.forEach(function (o) { if (o !== h) o.t = Math.max(o.t, o.d - .2); }); next(1.35); } else { h.t = Math.max(h.t, h.d - .2); wrong(x, y); }
      }
    };
  }

  /* ================= 7. 神龙戏珠 Rồng săn ngọc (xếp câu) ================= */
  function rong() {
    var V = [], N = [], x = 0, y = 0, tx, ty, k = 0, an = 0, ng = 0, sao = [];
    function dat() { var Q = q(), n = Q.o.length, c = E.W > 700 ? 5 : E.W > 480 ? 4 : 3, top = E.T + 30, h = E.H - top - 40, r = Math.max(3, Math.min(5, Math.floor(h / 104))), O = []; for (var i = 0; i < c * r; i++) O.push({ x: E.W * (i % c + .5) / c, y: top + h * (Math.floor(i / c) + .5) / r }); O = shuffle(O).sort(function (a, b) { return (Math.hypot(a.x - x, a.y - y) < 95 ? 1 : 0) - (Math.hypot(b.x - x, b.y - y) < 95 ? 1 : 0); }); N = Q.o.map(function (t, i) { return { t: t, x: O[i % O.length].x + rnd(-8, 8), y: O[i % O.length].y + rnd(-10, 10), b: rnd(0, 6), s: 0 }; }); k = 0; cau(); }
    function cau() { var e = E.el.querySelector('.xep'); if (e) e.innerHTML = q().o.map(function (t, i) { return '<i class="' + (i < k ? 'on' : '') + '">' + (i < k ? esc(t) : '&nbsp;') + '</i>'; }).join(''); do_(); }
    return {
      ten: 'Kéo ngón tay để rồng bay. Ăn các viên ngọc theo đúng thứ tự để thành câu.', nhip: 108, tai: ['dragon-face', 'cloud', 'full-moon'],
      _dich: function () { return N.filter(function (o) { return o.t === q().o[k]; })[0]; },
      hoi: function () { if (!x) { x = E.W / 2; y = E.H * .8; tx = x; ty = y; } cau(); dat(); },
      up: function (dt) {
        var d = Math.hypot(tx - x, ty - y), v = Math.min(E.W > 700 ? 430 : 300, d * 5); if (d > 3) { x += (tx - x) / d * v * dt; y += (ty - y) / d * v * dt; if (d > 14) ng = tx > x ? 1 : -1; }
        var l = V[0]; if (!l || Math.hypot(l.x - x, l.y - y) > 7) V.unshift({ x: x, y: y }); V.length = Math.min(V.length, 34 + E.i * 6); an -= dt;
        N.forEach(function (o) { o.s = Math.min(1, o.s + dt * 3); if (o.chan > 0) o.chan -= dt; });
        if (!E.khoa) for (var j = 0; j < N.length; j++) { var o = N[j]; if (o.s < 1 || o.chan > 0 || Math.hypot(o.x - x, o.y - y) > 44) continue; var Q = q(); if (o.t === Q.o[k]) { k++; N.splice(j, 1); fx.ngoc(); burst(o.x, o.y, ['#fff6c8', '#ffd54a', '#8ff0ff'], 16); addPts(3, o.x, o.y - 26); cau(); if (k >= Q.o.length) { right(x, y); an = 1.6; next(2); } } else { o.chan = 1.3; wrong(o.x, o.y); var f = N.length > 1; tx = x += (x - o.x) * .9; ty = y += (y - o.y) * .9; } break; }
        if (R() < dt * 26 && d > 12) E.P.push({ x: x + rnd(-8, 8), y: y + rnd(-8, 8), vx: 0, vy: 20, g: 0, r: rnd(1.5, 4), c: pick(['#ffe27a', '#fff']), t: 0, d: .7, rot: 0, vr: 0 });
      },
      ve: function (c) {
        bg(function (c, W, H) { c.fillStyle = grad(c, H, [[0, '#10314f'], [.55, '#2b5f86'], [1, '#e79a6c']]); c.fillRect(0, 0, W, H); for (var i = 0; i < 60; i++) { c.fillStyle = 'rgba(255,255,255,' + rnd(.2, .8) + ')'; c.fillRect(R() * W, R() * H * .6, 2, 2); } hills(c, W, H * .88, 110, 'rgba(24,50,78,.55)', 2); hills(c, W, H * .97, 80, 'rgba(18,36,60,.8)', 5); });
        spr(c, 'full-moon', E.W * .84, E.T + 60, 74, 0, 0, .8); [0, 1, 2, 3].forEach(function (i) { spr(c, 'cloud', ((i * 170 + E.t * (8 + i * 4)) % (E.W + 200)) - 100, E.T + (E.H - E.T) * (.2 + i * .22), 120, 0, i & 1, .22); });
        for (var i = V.length - 1; i > 2; i--) { var p = V[i], a = V[i - 1], r = 17 * Math.sin(Math.min(1, (V.length - i) / 12) * PI / 2) + 2; c.fillStyle = i % 4 < 2 ? '#e8b93a' : '#2f9e7e'; if (an > 0) c.fillStyle = 'hsl(' + ((i * 14 + E.t * 400) % 360) + ',85%,62%)'; c.beginPath(); c.arc(p.x, p.y, r, 0, 7); c.fill(); if (i % 4 === 0) { var g = Math.atan2(a.y - p.y, a.x - p.x) - PI / 2; c.fillStyle = '#e4574f'; c.beginPath(); c.moveTo(p.x + Math.cos(g) * r * 1.8, p.y + Math.sin(g) * r * 1.8); c.lineTo(p.x + Math.cos(g + .7) * r, p.y + Math.sin(g + .7) * r); c.lineTo(p.x + Math.cos(g - .7) * r, p.y + Math.sin(g - .7) * r); c.fill(); } }
        N.forEach(function (o) { var y0 = o.y + Math.sin(E.t * 2 + o.b) * 5, zh = isZh(o.t), R0 = 40 * o.s, g = c.createRadialGradient(o.x - 12, y0 - 14, 3, o.x, y0, R0 + 1); g.addColorStop(0, '#fff'); g.addColorStop(.55, o.chan > 0 ? '#ffc2b8' : '#fff1c4'); g.addColorStop(1, o.chan > 0 ? '#d9534f' : '#e6b04a'); c.save(); c.shadowColor = '#ffe9a0'; c.shadowBlur = 16; c.fillStyle = g; c.beginPath(); c.arc(o.x, y0, R0, 0, 7); c.fill(); c.restore(); c.fillStyle = '#3a2508'; c.textAlign = 'center'; c.textBaseline = 'middle'; vua(c, o.t, o.x, y0 + 1, 66 * o.s, 34 * o.s, zh); });
        spr(c, 'dragon-face', x, y - 4, 66, 0, ng > 0);
      },
      xuong: function (a, b, t) { tx = a; ty = clamp(b - (t ? 34 : 0), E.T + 20, E.H - 20); },
      keo: function (a, b, pa, pb, t) { tx = a; ty = clamp(b - (t ? 34 : 0), E.T + 20, E.H - 20); }, luon: 1
    };
  }
  var KHO = { chemqua: chemqua, duaxe: duaxe, banvit: banvit, banga: banga, cauca: cauca, dapchuot: dapchuot, rong: rong };

  /* ---------- khung chạy ---------- */
  function size() { if (!E) return; E.W = E.el.clientWidth; E.H = E.el.clientHeight; E.dpr = Math.min(2, window.devicePixelRatio || 1); E.cv.width = E.W * E.dpr; E.cv.height = E.H * E.dpr; do_(); var x = E.H < 430 && E.W > E.H; E.el.classList.toggle('xoay', x); if (x) dung(true); }
  function frame(ts) {
    if (!E) return; E.raf = requestAnimationFrame(frame); var dt = Math.min(.04, (ts - (E.ts || ts)) / 1000); E.ts = ts; if (E.pause) return; tick(dt); draw();
  }
  function tick(dt) {
    E.t += dt; if (!E.chay) return; E.qt += dt; E.yen -= dt; E.sh = Math.max(0, E.sh - dt); if (E.fbT > 0 && (E.fbT -= dt) <= 0) E.el.querySelector('.tr-fb').classList.remove('on');
    var h = E.H8; E.H8 = []; h.forEach(function (x) { x.t -= dt; if (x.t > 0) E.H8.push(x); else if (E) x.f(); }); if (!E || !E.chay) return;
    if (q().k === 'nghe' && !E.khoa && E.qt > 6) { E.qt = 0; word(q().au); }
    E.G.up(dt);
    E.P.forEach(function (p) { p.t += dt; p.vy += p.g * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.rot += p.vr * dt; }); E.P = E.P.filter(function (p) { return p.t < p.d; });
    E.F.forEach(function (f) { f.t += dt; f.y -= 46 * dt; }); E.F = E.F.filter(function (f) { return f.t < 1.2; });
  }
  function draw() {
    var c = E.c; c.setTransform(E.dpr, 0, 0, E.dpr, 0, 0); c.save(); if (E.sh > 0) c.translate(rnd(-1, 1) * E.sh * 22, rnd(-1, 1) * E.sh * 22); E.G.ve(c);
    E.P.forEach(function (p) { c.save(); c.globalAlpha = 1 - p.t / p.d; c.translate(p.x, p.y); c.rotate(p.rot); c.fillStyle = p.c; c.beginPath(); c.ellipse(0, 0, p.r, p.r * .7, 0, 0, 7); c.fill(); c.restore(); });
    c.textAlign = 'center'; c.textBaseline = 'middle'; E.F.forEach(function (f) { var k = Math.min(1, f.t * 6), z = f.z * (k < 1 ? .6 + k * .5 : 1); c.save(); c.globalAlpha = Math.min(1, (1.2 - f.t) * 2.2); c.font = '800 ' + z + 'px ' + SANS; var w = c.measureText(f.s).width, x = clamp(f.x, w / 2 + 8, Math.max(w / 2 + 8, E.W - w / 2 - 8)); if (w > E.W - 16) { c.font = '800 ' + z * (E.W - 24) / w + 'px ' + SANS; x = E.W / 2; } c.lineWidth = 6; c.lineJoin = 'round'; c.strokeStyle = 'rgba(60,25,10,.75)'; c.strokeText(f.s, x, f.y); c.fillStyle = f.c; c.fillText(f.s, x, f.y); c.restore(); }); c.restore();
  }
  function start(o) {
    close(true); ac(); var el = document.createElement('div'); el.className = 'tr-ov'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', o.ten);
    el.innerHTML = '<canvas></canvas><div class="tr-top"><div class="tr-bar"><button type="button" data-tr="x" aria-label="Thoát">✕</button><span class="tr-tim"></span><span class="tr-dem"></span><span class="tr-pts"></span><button type="button" data-tr="nhac" aria-label="Bật tắt nhạc">♫</button><button type="button" data-tr="dung" aria-label="Tạm dừng">❚❚</button></div><div class="tr-q"></div></div><div class="tr-fb" aria-live="polite"></div><div class="tr-man"></div><div class="tr-xoay"><b>↻</b>Em xoay dọc điện thoại để chơi nhé<button type="button" class="tr-nut phu" data-tr="x2">Thoát</button></div>';
    document.body.appendChild(el); document.documentElement.classList.add('tr-khoa');
    E = { el: el, cv: el.querySelector('canvas'), o: o, qs: o.qs, i: 0, tim: 5, pts: 0, combo: 0, ok: 0, on: [], P: [], F: [], H8: [], vet: [], t: 0, qt: 0, sh: 0, yen: 0, T: 120 };
    E.c = E.cv.getContext('2d'); E.nhac = pref('yy-tro-nhac') !== '0'; E.G = KHO[o.g](); (E.G.tai || []).forEach(img); el.querySelector('[data-tr=nhac]').classList.toggle('tat', !E.nhac);
    try { var all = o.qs.map(function (z) { return z.o.join(''); }).join('') + '瑶终点'; if (document.fonts) document.fonts.load('40px YaoKai', all); } catch (e) { }
    hud(); el.querySelector('.tr-q').innerHTML = '<span>' + esc(o.ten) + '</span>'; size();
    var P = E.cv, dn = false, lx = 0, ly = 0;
    P.addEventListener('pointerdown', function (e) { if (!E || !E.chay || E.pause) return; dn = true; lx = e.clientX; ly = e.clientY; try { P.setPointerCapture(e.pointerId); } catch (x) { } if (E.G.xuong) E.G.xuong(lx, ly, e.pointerType === 'touch'); });
    P.addEventListener('pointermove', function (e) { if (!E || !E.chay || E.pause || (!dn && !(E.G.luon && e.pointerType === 'mouse'))) return; if (E.G.keo) E.G.keo(e.clientX, e.clientY, lx, ly, e.pointerType === 'touch'); lx = e.clientX; ly = e.clientY; });
    ['pointerup', 'pointercancel'].forEach(function (t) { P.addEventListener(t, function (e) { if (!dn) return; dn = false; if (E && E.chay && !E.pause && E.G.len && t === 'pointerup') E.G.len(e.clientX, e.clientY); }); });
    el.addEventListener('click', bam); E.raf = requestAnimationFrame(frame);
    man('<div class="zh">' + esc(o.zh || '') + '</div><h3>' + esc(o.ten) + '</h3><p>' + E.G.ten + '</p><button type="button" class="tr-nut" data-tr="di">Bắt đầu</button><button type="button" class="tr-nut phu" data-tr="x2">Chọn trò khác</button>' + (o.best != null ? '<small>Kỷ lục của em: ' + o.best + ' điểm</small>' : ''));
    var g = E; g.nen = 1; try { E.G.hoi0 && E.G.hoi0(); } catch (e) { }
  }
  function man(h) { var m = E.el.querySelector('.tr-man'); m.innerHTML = h ? '<div class="tr-hop">' + h + '</div>' : ''; m.classList.toggle('on', !!h); }
  function dem(k) { var g = E; if (!g) return; if (k === 0) { man(''); fx.dem(1); E.chay = true; music(E.nhac, E.G.nhip || 110); hoi(); return; } var m = E.el.querySelector('.tr-man'); m.classList.add('on'); m.innerHTML = '<div class="tr-so">' + ['', '一', '二', '三'][k] + '</div>'; fx.dem(); setTimeout(function () { if (E === g) dem(k - 1); }, 620); }
  function dung(v) { if (!E || !E.chay) return; E.pause = v; if (v) { if (AU) AU.pause(); man('<h3>Tạm dừng</h3><button type="button" class="tr-nut" data-tr="tiep">Chơi tiếp</button><button type="button" class="tr-nut phu" data-tr="x2">Thoát</button>'); } else man(''); }
  function end() {
    if (!E || E.xong) return; E.xong = true; E.chay = false; music(false); var sc = Math.round(E.ok / E.qs.length * 100), r = E.o.done(sc, E.pts) || {}, k = sc >= 90 ? 3 : sc >= 70 ? 2 : sc > 0 ? 1 : 0; if (k > 1) fx.thang(); else tone(392, .4);
    var seen = {}, L = E.on.filter(function (Q) { var t = Q.w ? Q.w.h : Q.full; if (seen[t]) return false; return seen[t] = 1; });
    man('<img class="tr-lv" src="m/' + (k >= 2 ? 'toss' : k ? 'fist' : 'sad') + '.webp" alt=""><div class="tr-saos">' + [0, 1, 2].map(function (i) { return '<span style="animation-delay:' + (.2 + i * .25) + 's" class="' + (i < k ? 'on' : '') + '">★</span>'; }).join('') + '</div>' +
      '<h3>' + (E.hang ? 'Em về đích thứ ' + E.hang + '!' : k === 3 ? 'Tuyệt vời! 太棒了！' : k === 2 ? 'Tốt lắm! 很好！' : 'Cố lên nhé! 加油！') + '</h3><p>Đúng ngay lần đầu <b>' + E.ok + '/' + E.qs.length + '</b> câu · <b>' + E.pts + '</b> điểm' + (r.moi ? ' · <b class="moi">Kỷ lục mới!</b>' : '') + '</p>' +
      (L.length ? '<div class="tr-on"><small>Từ cần xem lại</small>' + L.map(function (Q) { return '<div>' + (Q.w && Q.w.a ? '<button type="button" data-tr-au="' + esc(Q.w.a) + '" aria-label="Nghe">🔊</button>' : '') + '<span class="zh">' + esc(Q.w ? Q.w.h : Q.full) + '</span> ' + esc(Q.w ? (Q.w.p || '') + ' · ' + Q.w.m : Q.vi || '') + '</div>'; }).join('') + '</div>' : '') +
      '<button type="button" class="tr-nut" data-tr="lai">Chơi lại</button><button type="button" class="tr-nut phu" data-tr="x2">Chọn trò khác</button>');
  }
  function bam(e) {
    var a = e.target.closest('[data-tr-au]'); if (a) return word(a.dataset.trAu); var b = e.target.closest('[data-tr]'); if (!b || !E) return; var k = b.dataset.tr;
    if (k === 'di') { ac(); dem(3); } else if (k === 'loa') word(q().au); else if (k === 'dung') dung(true); else if (k === 'tiep') dung(false);
    else if (k === 'nhac') { E.nhac = !E.nhac; pref('yy-tro-nhac', E.nhac ? '1' : '0'); b.classList.toggle('tat', !E.nhac); if (E.chay) music(E.nhac, E.G.nhip || 110); }
    else if (k === 'x') { if (E.chay) dung(true); else close(); } else if (k === 'x2') close(); else if (k === 'lai') { var o = E.o; o.lai(); }
  }
  function close(im) { if (!E) return; var o = E.o; cancelAnimationFrame(E.raf); music(false); if (AU) AU.pause(); E.el.remove(); E = null; document.documentElement.classList.remove('tr-khoa'); if (!im && o.dong) o.dong(); }
  addEventListener('resize', size); addEventListener('hashchange', function () { close(true); });
  document.addEventListener('visibilitychange', function () { if (document.hidden) dung(true); });
  addEventListener('keydown', function (e) { if (!E) return; if (e.key === 'Escape') { if (E.chay) dung(!E.pause); else close(); return; } if (E.chay && !E.pause && E.G.phim && /^(Arrow|\s)/.test(e.key)) { e.preventDefault(); E.G.phim(e.key); } });
  window.YaoTro = { start: start, close: close, KHO: Object.keys(KHO), _E: function () { return E; }, _tick: tick, _draw: draw };
})();
