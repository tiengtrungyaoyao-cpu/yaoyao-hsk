/* 瑶瑶仙门 · Máy chiếu bài giảng
   Đọc dữ liệu slide do tools/pptx2web.py tạo ra từ file PowerPoint của cô và trình chiếu trên web:
   hiện từng bước theo cú click, trigger (bấm để lật, che lời), âm thanh, GIF, video, toàn màn hình. */
(function () {
  'use strict';
  var FONT = {
    /* Chữ Latin/Việt/pinyin trong ô chữ Kai hiện bằng Calibri (như PowerPoint), chữ Hán rơi về Kai */
    'KaiTi': '"Calibri","Carlito","KaiTi","楷体","YaoKai",serif',
    '楷体': '"Calibri","Carlito","KaiTi","楷体","YaoKai",serif',
    'Calibri': '"Calibri","Carlito","KaiTi","YaoKai",Arial,sans-serif',
    'Arial': 'Arial,"Helvetica Neue",sans-serif',
    'Rokkitt': '"Rokkitt","Noto Serif",serif',
    '微软雅黑': '"Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif',
    'Microsoft YaHei': '"Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif',
    'Times New Roman': '"Times New Roman",Times,serif'
  };
  var DEF_FONT = '"Calibri","Carlito","KaiTi","YaoKai",sans-serif';
  function fam(f) { return f ? (FONT[f] || ('"' + f.replace(/"/g, '') + '",' + DEF_FONT)) : DEF_FONT; }
  function h(tag, cls) { var e = document.createElement(tag); if (cls) e.className = cls; return e; }
  function safeUrl(u) { return typeof u === 'string' && /^(media\/|content\/|https:\/\/)/.test(u) ? u : ''; }

  function Presenter(root, data, base, opt) {
    opt = opt || {};
    var self = this;
    this.data = data; this.base = base || ''; this.i = 0; this.step = 0;
    this.ptH = 540;
    root.innerHTML = '';
    root.classList.add('pz');
    var box = h('div', 'pz-box'); root.appendChild(box);
    var stage = h('div', 'pz-stage'); stage.tabIndex = 0; stage.setAttribute('role', 'region');
    stage.setAttribute('aria-label', 'Bài giảng, bấm hoặc dùng phím mũi tên để chuyển');
    stage.style.aspectRatio = String(data.ratio || 16 / 9);
    box.appendChild(stage);
    var cv = h('div', 'pz-canvas');
    var CW = Math.round(540 * (data.ratio || 16 / 9));
    cv.style.width = CW + 'px'; cv.style.height = '540px';
    stage.appendChild(cv);
    var fit = function () { var w = stage.clientWidth || CW; cv.style.transform = 'scale(' + (w / CW) + ')'; };
    this.ro = new ResizeObserver(fit); this.ro.observe(stage); fit();
    this.canvas = cv;
    var bar = h('div', 'pz-bar');
    bar.innerHTML = '<button type="button" class="pz-b" data-pz="prev" aria-label="Lùi lại">‹</button>' +
      '<label class="pz-go"><span class="pz-cnt"></span><select aria-label="Chuyển tới slide"></select></label>' +
      '<button type="button" class="pz-b pz-next" data-pz="next" aria-label="Tiếp theo">›</button>' +
      '<span class="pz-sp"></span>' +
      '<button type="button" class="pz-b pz-penbtn" data-pz="pen" aria-label="Bút viết lên slide" aria-pressed="false">✎</button>' +
      '<button type="button" class="pz-b pz-wbbtn" data-pz="wb" aria-label="Bảng trắng" aria-pressed="false" title="Bảng trắng (phím B)">▭</button>' +
      '<button type="button" class="pz-b" data-pz="fs" aria-label="Toàn màn hình">⛶</button>' +
      '<span class="pz-rot">Xoay ngang điện thoại để xem to hơn</span>';
    box.appendChild(bar);
    this.root = root; this.box = box; this.stage = stage; this.bar = bar;
    var sel = bar.querySelector('select');
    data.slides.forEach(function (s, k) {
      var o = document.createElement('option'); o.value = k;
      var t = ''; for (var j = 0; j < s.els.length && !t; j++) { var e = s.els[j]; if (/Header title/i.test(e.n) && e.tx) t = e.tx.p.map(function (p) { return p.runs.map(function (r) { return r.t; }).join(''); }).join(' '); }
      o.textContent = (k + 1) + (t ? ' · ' + t.slice(0, 40) : '');
      sel.appendChild(o);
    });
    sel.addEventListener('change', function () { self.go(+sel.value, 0); stage.focus(); });
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('[data-pz]'); if (!b) return;
      var a = b.getAttribute('data-pz');
      if (a === 'prev') self.prev(); else if (a === 'next') self.next(); else if (a === 'fs') self.fullscreen(); else if (a === 'pen') self.togglePen(); else if (a === 'wb') self.board();
      stage.focus();
    });
    stage.addEventListener('click', function (e) { self.onClick(e); });
    this.key = function (e) {
      if (!self.active()) return;
      var k = e.key, tg = e.target;
      if (tg && (tg.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(tg.tagName))) return;
      if (self.wb) {
        if (k === 'Escape' || k === 'b' || k === 'B') self.board(false);
        else if ((k === 'z' || k === 'Z') && (e.ctrlKey || e.metaKey)) { var W0 = self.ink[self.i]; if (W0 && W0.length) W0.pop(); self.redraw(); }
        return;
      }
      if (k === 'b' || k === 'B') { self.board(true); return; }
      if (k === 'ArrowRight' || k === 'PageDown' || k === ' ' || k === 'Enter' || k === 'ArrowDown') { e.preventDefault(); self.next(); }
      else if (k === 'ArrowLeft' || k === 'PageUp' || k === 'Backspace' || k === 'ArrowUp') { e.preventDefault(); self.prev(); }
      else if (k === 'Home') { e.preventDefault(); self.go(0, 0); }
      else if (k === 'End') { e.preventDefault(); self.go(self.data.slides.length - 1, 0); }
      else if (k === 'f' || k === 'F') { self.fullscreen(); }
      else if (k === 'p' || k === 'P') { self.togglePen(); }
      else if (k === 'Escape' && self.penOn) { self.togglePen(false); }
      else if ((k === 'z' || k === 'Z') && (e.ctrlKey || e.metaKey) && self.penOn) { var L = self.ink[self.i]; if (L && L.length) L.pop(); self.redraw(); }
    };
    document.addEventListener('keydown', this.key);
    this.audio = new Audio();
    this.ink = {}; this.pen = null; this.penCol = '#d0021b'; this.penW = 4; this.penMode = 'pen';
    var ink = h('canvas', 'pz-ink'); stage.appendChild(ink); this.inkCv = ink;
    var tools = h('div', 'pz-tools'); tools.hidden = true;
    tools.innerHTML = ['#d0021b', '#1a1a1a', '#1f5fd1', '#1b8a3a'].map(function (c, k) {
      return '<button type="button" class="pz-t pz-col' + (k ? '' : ' on') + '" data-col="' + c + '" style="--c:' + c + '" aria-label="Màu bút"></button>';
    }).join('') +
      [[2, 'Nét mảnh'], [4, 'Nét vừa'], [8, 'Nét đậm']].map(function (w) {
        return '<button type="button" class="pz-t pz-w' + (w[0] === 4 ? ' on' : '') + '" data-w="' + w[0] + '" aria-label="' + w[1] + '" title="' + w[1] + '"><i style="height:' + (w[0] + 1) + 'px"></i></button>';
      }).join('') +
      '<button type="button" class="pz-t pz-hl" data-mode="hl" aria-label="Bút dạ quang">▮</button>' +
      '<button type="button" class="pz-t pz-wbo" data-mode="tx" aria-label="Gõ chữ" title="Gõ chữ: bấm vào bảng rồi gõ">T</button>' +
      '<button type="button" class="pz-t" data-mode="er" aria-label="Tẩy">⌫</button>' +
      '<button type="button" class="pz-t" data-ink="undo" aria-label="Hoàn tác nét vừa vẽ">↶</button>' +
      '<button type="button" class="pz-t pz-clr" data-ink="clear">Xoá hết</button>' +
      '<button type="button" class="pz-t pz-wbo" data-wb="prev" aria-label="Bảng trước">‹</button>' +
      '<span class="pz-wbo pz-wbn"></span>' +
      '<button type="button" class="pz-t pz-wbo" data-wb="next" aria-label="Bảng sau">›</button>' +
      '<button type="button" class="pz-t pz-wbo" data-wb="new">＋ Bảng mới</button>' +
      '<button type="button" class="pz-t pz-wbo" data-wb="save">⤓ Lưu ảnh</button>' +
      '<button type="button" class="pz-t pz-done" data-pz="pen">Xong</button>';
    box.insertBefore(tools, bar); this.tools = tools;
    tools.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.dataset.pz === 'pen') { if (self.wb) self.board(false); else self.togglePen(false); return; }
      if (b.dataset.wb) { self.boardAct(b.dataset.wb); return; }
      if (b.dataset.col) { self.penCol = b.dataset.col; self.penMode = 'pen'; }
      if (b.dataset.mode) self.penMode = b.dataset.mode;
      if (b.dataset.w) { self.penW = +b.dataset.w; if (self.penMode !== 'pen') self.penMode = 'pen'; }
      if (b.dataset.ink === 'undo') { var L = self.ink[self.i]; if (L && L.length) L.pop(); self.redraw(); }
      if (b.dataset.ink === 'clear') { self.ink[self.i] = []; if (self.wb) { self.wbTxt[self.i] = []; self.drawBoard(); } self.redraw(); }
      tools.querySelectorAll('.pz-t').forEach(function (x) { x.classList.toggle('on', !!((x.dataset.col && self.penMode === 'pen' && x.dataset.col === self.penCol) || (x.dataset.mode && x.dataset.mode === self.penMode) || (x.dataset.w && +x.dataset.w === self.penW))); });
    });
    var pt = function (e) { var r = ink.getBoundingClientRect(); return [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height]; };
    ink.addEventListener('pointerdown', function (e) {
      if (!self.penOn) return; e.preventDefault(); ink.setPointerCapture(e.pointerId);
      var L = self.ink[self.i] = self.ink[self.i] || [];
      if (self.penMode === 'tx') { if (self.wb) self.addText(pt(e)); return; }
      if (self.penMode === 'er') { self.erase(pt(e)); self.erasing = true; return; }
      self.cur = { c: self.penMode === 'hl' ? 'rgba(255,214,0,.45)' : self.penCol, w: self.penMode === 'hl' ? 22 : self.penW, p: [pt(e)] };
      L.push(self.cur); self.redraw();
    });
    ink.addEventListener('pointermove', function (e) {
      if (!self.penOn) return;
      if (self.erasing) { self.erase(pt(e)); return; }
      if (!self.cur) return; e.preventDefault();
      var evs = e.getCoalescedEvents ? e.getCoalescedEvents() : [e];
      evs.forEach(function (ev) { self.cur.p.push(pt(ev)); });
      self.redraw();
    });
    var up = function () { self.cur = null; self.erasing = false; };
    ink.addEventListener('pointerup', up); ink.addEventListener('pointercancel', up);
    new ResizeObserver(function () { self.sizeInk(); }).observe(stage);
    this.go(opt.start || 0, 0);
  }

  Presenter.prototype.active = function () {
    var a = document.activeElement;
    return document.fullscreenElement === this.box || (a && this.box.contains(a));
  };
  Presenter.prototype.destroy = function () { document.removeEventListener('keydown', this.key); try { this.ro.disconnect(); } catch (e) {} try { this.audio.pause(); } catch (e) {} };
  Presenter.prototype.fullscreen = function () {
    var b = this.box, self = this;
    if (b.classList.contains('pz-max')) { b.classList.remove('pz-max'); document.documentElement.classList.remove('pz-lock'); return; }
    if (document.fullscreenElement || document.webkitFullscreenElement) {
      try { (document.exitFullscreen || document.webkitExitFullscreen).call(document); } catch (e) {} return;
    }
    var req = b.requestFullscreen || b.webkitRequestFullscreen;
    var fallback = function () { b.classList.add('pz-max'); document.documentElement.classList.add('pz-lock'); self.stage.focus(); };
    if (!req) { fallback(); return; }
    try { var r = req.call(b); if (r && r.catch) r.catch(fallback); } catch (e) { fallback(); }
  };

  Presenter.prototype.togglePen = function (on) {
    this.penOn = on == null ? !this.penOn : on;
    this.box.classList.toggle('pz-penon', this.penOn);
    this.tools.hidden = !this.penOn;
    var b = this.bar.querySelector('.pz-penbtn'); b.setAttribute('aria-pressed', String(this.penOn));
    this.sizeInk();
  };
  /* ---------- Bảng trắng: viết tay hoặc gõ chữ, nhiều bảng, lưu ảnh gửi học viên ---------- */
  Presenter.prototype.board = function (on) {
    on = on == null ? !this.wb : on;
    if (on === !!this.wb) return;
    this.wbTxt = this.wbTxt || {}; this.wbCount = this.wbCount || 1; this.wbN = this.wbN || 1;
    if (on) {
      this.wb = true; this.wbBack = [this.i, this.step];
      this.stopAudio();
      this.i = 'wb' + this.wbN;
      this.box.classList.add('pz-wbon');
      this.bar.querySelector('.pz-wbbtn').setAttribute('aria-pressed', 'true');
      this.togglePen(true);
      this.drawBoard();
    } else {
      this.saveText();
      this.wb = false;
      this.box.classList.remove('pz-wbon');
      this.bar.querySelector('.pz-wbbtn').setAttribute('aria-pressed', 'false');
      if (this.penMode === 'tx') this.penMode = 'pen';
      this.togglePen(false);
      this.go(this.wbBack[0], this.wbBack[1]);
    }
    this.stage.focus();
  };
  Presenter.prototype.boardAct = function (a) {
    this.saveText();
    if (a === 'new') { this.wbCount++; this.wbN = this.wbCount; }
    else if (a === 'prev' && this.wbN > 1) this.wbN--;
    else if (a === 'next' && this.wbN < this.wbCount) this.wbN++;
    else if (a === 'save') { this.saveBoard(); return; }
    this.i = 'wb' + this.wbN; this.drawBoard(); this.redraw();
  };
  Presenter.prototype.drawBoard = function () {
    var self = this, cv = this.canvas;
    cv.innerHTML = ''; cv.style.background = '';
    var lay = h('div', 'pz-wbtx'); cv.appendChild(lay); this.wbLayer = lay;
    (this.wbTxt[this.i] || []).forEach(function (t) { self.textEl(t); });
    var n = this.tools.querySelector('.pz-wbn'); if (n) n.textContent = 'Bảng ' + this.wbN + '/' + this.wbCount;
    this.bar.querySelector('.pz-cnt').textContent = 'Bảng trắng ' + this.wbN;
  };
  Presenter.prototype.textEl = function (t) {
    var self = this, d = h('div', 'pz-wbt');
    d.contentEditable = 'true'; d.spellcheck = false; d.textContent = t.t || '';
    d.style.left = (t.x * 100) + '%'; d.style.top = (t.y * 100) + '%';
    d.style.color = t.c; d.style.fontSize = (t.sz / 5.4) + 'cqh';
    d._t = t;
    d.addEventListener('pointerdown', function (e) { e.stopPropagation(); if (self.penMode === 'er') { self.wbTxt[self.i] = (self.wbTxt[self.i] || []).filter(function (x) { return x !== t; }); d.remove(); e.preventDefault(); } });
    d.addEventListener('input', function () { t.t = d.innerText; });
    d.addEventListener('blur', function () { t.t = d.innerText.replace(/\s+$/, ''); if (!t.t.trim()) { self.wbTxt[self.i] = (self.wbTxt[self.i] || []).filter(function (x) { return x !== t; }); d.remove(); } });
    this.wbLayer.appendChild(d);
    return d;
  };
  Presenter.prototype.addText = function (q) {
    var L = this.wbTxt[this.i] = this.wbTxt[this.i] || [];
    var t = { x: q[0], y: q[1], t: '', c: this.penCol, sz: { 2: 26, 4: 36, 8: 52 }[this.penW] || 36 };
    L.push(t);
    var a = document.activeElement; if (a && a.classList && a.classList.contains('pz-wbt')) a.blur();
    var d = this.textEl(t);
    d.focus();
  };
  Presenter.prototype.saveText = function () {
    if (!this.wbLayer) return;
    this.wbLayer.querySelectorAll('.pz-wbt').forEach(function (d) { d._t.t = d.innerText.replace(/\s+$/, ''); });
    if (document.activeElement && document.activeElement.classList && document.activeElement.classList.contains('pz-wbt')) document.activeElement.blur();
  };
  Presenter.prototype.saveBoard = function () {
    this.saveText();
    var W = 1920, H = Math.round(1920 / (this.data.ratio || 16 / 9)), k = H / 540;
    var c = document.createElement('canvas'); c.width = W; c.height = H;
    var x = c.getContext('2d');
    x.fillStyle = '#ffffff'; x.fillRect(0, 0, W, H);
    x.lineCap = 'round'; x.lineJoin = 'round';
    (this.ink[this.i] || []).forEach(function (s) {
      x.strokeStyle = s.c; x.lineWidth = s.w * k; x.beginPath();
      s.p.forEach(function (q, n) { var px = q[0] * W, py = q[1] * H; if (n) x.lineTo(px, py); else { x.moveTo(px, py); x.lineTo(px + 0.01, py); } });
      x.stroke();
    });
    x.textBaseline = 'top';
    (this.wbTxt[this.i] || []).forEach(function (t) {
      var sz = t.sz * k; x.fillStyle = t.c; x.font = sz + 'px "KaiTi","楷体","YaoKai","Calibri","Carlito",serif';
      String(t.t || '').split('\n').forEach(function (line, n) { x.fillText(line, t.x * W + 4 * k, t.y * H + n * sz * 1.25 + 2 * k); });
    });
    var name = 'bang-trang-' + this.wbN + '.png';
    c.toBlob(function (blob) {
      if (!blob) return;
      var file = null; try { file = new File([blob], name, { type: 'image/png' }); } catch (e) {}
      if (file && navigator.canShare && navigator.canShare({ files: [file] }) && /iPhone|iPad|Android/i.test(navigator.userAgent)) {
        navigator.share({ files: [file], title: 'Bảng trắng' }).catch(function () {});
        return;
      }
      var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name;
      document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
    }, 'image/png');
  };
  Presenter.prototype.sizeInk = function () {
    var c = this.inkCv, r = this.stage.getBoundingClientRect(), d = window.devicePixelRatio || 1;
    var w = Math.round(r.width * d), hh = Math.round(r.height * d);
    if (c.width !== w || c.height !== hh) { c.width = w; c.height = hh; }
    this.redraw();
  };
  Presenter.prototype.redraw = function () {
    var c = this.inkCv, x = c.getContext('2d'), W = c.width, H = c.height, k = H / 540;
    x.clearRect(0, 0, W, H); x.lineCap = 'round'; x.lineJoin = 'round';
    (this.ink[this.i] || []).forEach(function (s) {
      x.strokeStyle = s.c; x.lineWidth = s.w * k; x.beginPath();
      s.p.forEach(function (q, n) { var px = q[0] * W, py = q[1] * H; if (n) x.lineTo(px, py); else { x.moveTo(px, py); x.lineTo(px + 0.01, py); } });
      x.stroke();
    });
  };
  Presenter.prototype.erase = function (q) {
    var L = this.ink[this.i]; if (!L) return; var r = 0.025, ar = this.inkCv.width / this.inkCv.height || 1.78;
    this.ink[this.i] = L.filter(function (s) { return !s.p.some(function (p) { var dx = (p[0] - q[0]) * ar, dy = p[1] - q[1]; return dx * dx + dy * dy < r * r; }); });
    this.redraw();
  };

  Presenter.prototype.go = function (i, step, toEnd) {
    var S = this.data.slides; if (i < 0 || i >= S.length) return;
    if (this.wb) { this.wb = false; this.box.classList.remove('pz-wbon'); this.bar.querySelector('.pz-wbbtn').setAttribute('aria-pressed', 'false'); }
    this.canvas.style.background = '';
    this.i = i; var s = S[i];
    this.stopAudio();
    this.render(s);
    if (this.inkCv) this.redraw();
    var n = (s.steps || []).length;
    var target = toEnd ? n : Math.min(step || 0, n);
    this.step = 0;
    for (var k = 0; k < target; k++) this.apply(s.steps[k], true);
    this.step = target;
    var sel = this.bar.querySelector('select'); sel.value = i;
    this.bar.querySelector('.pz-cnt').textContent = (i + 1) + ' / ' + S.length;
    if (this.onchange) this.onchange(i);
  };
  Presenter.prototype.next = function () {
    if (this.wb) return;
    var s = this.data.slides[this.i], n = (s.steps || []).length;
    if (this.step < n) { this.apply(s.steps[this.step], false); this.step++; }
    else if (this.i < this.data.slides.length - 1) this.go(this.i + 1, 0);
  };
  Presenter.prototype.prev = function () {
    if (this.wb) return;
    if (this.step > 0) this.go(this.i, this.step - 1);
    else if (this.i > 0) this.go(this.i - 1, 0, true);
  };

  Presenter.prototype.stopAudio = function () {
    try { this.audio.pause(); } catch (e) {}
    if (this.playing) { this.playing.classList.remove('pz-on'); this.playing = null; }
  };
  Presenter.prototype.play = function (node, url) {
    var self = this;
    if (!url) return;
    if (this.playing === node && !this.audio.paused) { this.stopAudio(); return; }
    this.stopAudio();
    this.audio.src = this.base + url; this.playing = node;
    if (node) node.classList.add('pz-on');
    this.audio.onended = function () { if (self.playing) self.playing.classList.remove('pz-on'); self.playing = null; };
    var p = this.audio.play(); if (p && p.catch) p.catch(function () { if (node) node.classList.remove('pz-on'); });
  };

  Presenter.prototype.apply = function (effects, instant) {
    var self = this;
    effects.forEach(function (ef) {
      var node = self.nodes[ef.id]; if (!node) return;
      if (ef.a === 'show') {
        node.classList.remove('pz-hid');
        if (!instant) { node.classList.add('pz-in'); setTimeout(function () { node.classList.remove('pz-in'); }, 400); }
        var g = node.querySelector('img[data-gif]'); if (g && !instant) { var src = g.src; g.src = ''; g.src = src; }
      } else if (ef.a === 'hide') {
        node.classList.add('pz-hid');
      } else if (ef.a === 'play' && !instant) {
        self.play(node, node.getAttribute('data-audio'));
      } else if (ef.a === 'stop') {
        self.stopAudio();
      } else if (ef.a === 'pulse' && !instant) {
        node.classList.remove('pz-pulse'); void node.offsetWidth; node.classList.add('pz-pulse');
      }
    });
  };

  Presenter.prototype.onClick = function (e) {
    if (this.penOn) return;
    var s = this.data.slides[this.i];
    var el = e.target.closest('.pz-el');
    if (e.target.closest('video')) return;
    while (el) {
      var id = el.getAttribute('data-id');
      if (s.trg && s.trg[id] && !el.classList.contains('pz-hid')) { this.apply(s.trg[id], false); return; }
      if (el.hasAttribute('data-audio')) { this.play(el, el.getAttribute('data-audio')); return; }
      if (el.hasAttribute('data-jump')) {
        var j = el.getAttribute('data-jump');
        if (j === 'next') this.go(this.i + 1, 0); else if (j === 'prev') this.go(this.i - 1, 0); else this.go(+j, 0);
        return;
      }
      if (el.hasAttribute('data-href')) { window.open(el.getAttribute('data-href'), '_blank', 'noopener'); return; }
      el = el.parentElement && el.parentElement.closest('.pz-el');
    }
    this.next();
  };

  Presenter.prototype.paras = function (t, host) {
    var ptH = this.ptH;
    t.p.forEach(function (p) {
      var pd = h('div', 'pz-p');
      if (p.al) pd.style.textAlign = { ctr: 'center', r: 'right', just: 'justify', dist: 'justify' }[p.al] || 'left';
      if (!p.runs.length) { pd.innerHTML = '&nbsp;'; pd.style.fontSize = ((p.esz || 18) / ptH * 100) + 'cqh'; }
      p.runs.forEach(function (r) {
        if (r.t === '\n') { pd.appendChild(document.createElement('br')); return; }
        var sp = h('span'); sp.textContent = r.t;
        var sz = r.sz || 18;
        sp.style.fontSize = (sz / ptH * 100) + 'cqh';
        sp.style.fontFamily = fam(r.f);
        sp.style.color = r.c || t.dc || '#000';
        if (r.b) sp.style.fontWeight = '700';
        if (r.i) sp.style.fontStyle = 'italic';
        if (r.u) sp.style.textDecoration = 'underline';
        if (r.bl) { sp.style.verticalAlign = r.bl > 0 ? 'super' : 'sub'; sp.style.fontSize = (sz * 0.7 / ptH * 100) + 'cqh'; }
        pd.appendChild(sp);
      });
      if (p.lh) pd.style.lineHeight = (1.2 * p.lh).toFixed(2);
      host.appendChild(pd);
    });
  };
  Presenter.prototype.table = function (T) {
    var self = this, tb = h('table', 'pz-tbl'), cg = h('colgroup');
    T.cols.forEach(function (w) { var c = h('col'); c.style.width = w + '%'; cg.appendChild(c); });
    tb.appendChild(cg);
    T.rows.forEach(function (r) {
      var tr = h('tr'); tr.style.height = r.h + '%';
      r.c.forEach(function (c) {
        if (!c) return;
        var td = h('td');
        if (c.cs) td.colSpan = c.cs; if (c.rs) td.rowSpan = c.rs;
        if (c.f) td.style.background = c.f;
        td.style.verticalAlign = c.an === 'ctr' ? 'middle' : c.an === 'b' ? 'bottom' : 'top';
        if (c.bd) ['L', 'R', 'T', 'B'].forEach(function (k) { var b = c.bd[k]; if (b) td.style['border' + { L: 'Left', R: 'Right', T: 'Top', B: 'Bottom' }[k]] = 'max(1px,' + b[1] + 'cqh) solid ' + b[0]; });
        if (c.tx) self.paras(c.tx, td);
        tr.appendChild(td);
      });
      tb.appendChild(tr);
    });
    return tb;
  };

  /* Vòng quay may mắn (Ôn tập 3, cô yêu cầu 19/12/2026): {wheel:{n:20, music:'…mp3', ding:'…mp3'}}.
     Bấm QUAY: vòng quay kèm nhạc, dừng ở một số chưa gọi; số đã gọi mờ đi (nhớ trong lúc mở bài). "Làm lại" xoá danh sách. */
  Presenter.prototype.wheel = function (W, id) {
    var self = this, n = W.n || 20, R = 100, NS = 'http://www.w3.org/2000/svg';
    this.wheelUsed = this.wheelUsed || {}; var used = this.wheelUsed[id] = this.wheelUsed[id] || [];
    var box = h('div', 'pz-wheel'); box.style.cssText = 'position:absolute;inset:0;display:flex;align-items:center;justify-content:center';
    var wrap = h('div'); wrap.style.cssText = 'position:relative;height:100%;aspect-ratio:1/1';
    var cols = ['#f6e4b0', '#fff9ec', '#e8c879', '#fdf1d3'];
    var svg = '<svg viewBox="-104 -104 208 208" width="100%" height="100%" style="display:block;transition:transform 5.2s cubic-bezier(.12,.67,.12,1);filter:drop-shadow(0 .6cqh 1.2cqh rgba(110,85,52,.35))">';
    svg += '<circle r="103" fill="#b8862a"/>';
    for (var k = 0; k < n; k++) {
      var a0 = (k / n) * 2 * Math.PI - Math.PI / 2 - Math.PI / n, a1 = a0 + 2 * Math.PI / n, am = (a0 + a1) / 2;
      var x0 = R * Math.cos(a0), y0 = R * Math.sin(a0), x1 = R * Math.cos(a1), y1 = R * Math.sin(a1);
      var off = used.indexOf(k + 1) >= 0;
      svg += '<path data-k="' + (k + 1) + '" d="M0,0 L' + x0.toFixed(2) + ',' + y0.toFixed(2) + ' A' + R + ',' + R + ' 0 0,1 ' + x1.toFixed(2) + ',' + y1.toFixed(2) + ' Z" fill="' + (off ? '#d9d2c3' : cols[k % cols.length]) + '" stroke="#b8862a" stroke-width=".8"/>';
      var tx = 76 * Math.cos(am), ty = 76 * Math.sin(am);
      svg += '<text data-t="' + (k + 1) + '" x="' + tx.toFixed(2) + '" y="' + ty.toFixed(2) + '" fill="' + (off ? '#a59c8c' : '#6e3b17') + '" font-family="Arial" font-weight="700" font-size="14" text-anchor="middle" dominant-baseline="central" transform="rotate(' + (am * 180 / Math.PI + 90).toFixed(1) + ' ' + tx.toFixed(2) + ' ' + ty.toFixed(2) + ')">' + (k + 1) + '</text>';
    }
    for (k = 0; k < n; k++) { var aa = (k / n) * 2 * Math.PI - Math.PI / 2 - Math.PI / n; svg += '<circle cx="' + (101 * Math.cos(aa)).toFixed(1) + '" cy="' + (101 * Math.sin(aa)).toFixed(1) + '" r="2.2" fill="#fff4d6"/>'; }
    svg += '</svg>';
    var rot = h('div'); rot.style.cssText = 'position:absolute;inset:0'; rot.innerHTML = svg; wrap.appendChild(rot);
    var ptr = h('div'); ptr.style.cssText = 'position:absolute;left:50%;top:-3%;width:9%;height:12%;transform:translateX(-50%);background:#b02a22;clip-path:polygon(0 0,100% 0,50% 100%);filter:drop-shadow(0 .4cqh .6cqh rgba(0,0,0,.35))';
    wrap.appendChild(ptr);
    var btn = h('button', 'pz-wheel-btn'); btn.type = 'button'; btn.textContent = '转 · QUAY';
    btn.style.cssText = 'position:absolute;left:50%;top:50%;width:26%;height:26%;transform:translate(-50%,-50%);border-radius:50%;border:.7cqh solid #fff4d6;background:radial-gradient(circle at 35% 30%,#d64a3c,#a32422);color:#fff;font:700 3.4cqh Calibri,Carlito,sans-serif;cursor:pointer;box-shadow:0 .6cqh 1.4cqh rgba(0,0,0,.3)';
    wrap.appendChild(btn);
    var pop = h('div'); pop.style.cssText = 'position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) scale(.3);opacity:0;transition:all .35s;min-width:46%;padding:3cqh 2cqw;border-radius:3cqh;background:#fff9ec;border:.6cqh solid #b8862a;text-align:center;pointer-events:none;box-shadow:0 1cqh 3cqh rgba(0,0,0,.3)';
    wrap.appendChild(pop);
    box.appendChild(wrap);
    var reset = h('button'); reset.type = 'button'; reset.textContent = '↺ Làm lại';
    reset.style.cssText = 'position:absolute;right:0;bottom:0;padding:.8cqh 1.6cqw;border-radius:2cqh;border:.25cqh solid #b8862a;background:#fff;color:#6e5534;font:600 2.4cqh Calibri,Carlito,sans-serif;cursor:pointer';
    box.appendChild(reset);
    var angle = 0, busy = false, music = null;
    var svgEl = rot.querySelector('svg');
    var stopMusic = function () { if (music) { try { music.pause(); } catch (e) {} music = null; } };
    var play = function (u, loop) { if (!u) return null; var a = new Audio(self.base + u); a.loop = !!loop; var p = a.play(); if (p && p.catch) p.catch(function () {}); return a; };
    btn.addEventListener('click', function (ev) {
      ev.stopPropagation(); if (busy) return;
      var free = []; for (var i = 1; i <= n; i++) if (used.indexOf(i) < 0) free.push(i);
      if (!free.length) { used.length = 0; self.go(self.i, self.step); return; }
      var pick = free[Math.floor(Math.random() * free.length)];
      busy = true; pop.style.opacity = 0; pop.style.transform = 'translate(-50%,-50%) scale(.3)';
      self.stopAudio(); stopMusic(); music = play(W.music, true);
      var target = -((pick - 1) / n) * 360, cur = ((angle % 360) + 360) % 360;
      angle = angle - cur + 360 * 6 + ((target % 360) + 360) % 360 + (Math.random() - 0.5) * (300 / n);
      svgEl.style.transform = 'rotate(' + angle + 'deg)';
      setTimeout(function () {
        stopMusic(); play(W.ding, false); used.push(pick); busy = false;
        var p = svgEl.querySelector('path[data-k="' + pick + '"]'), t = svgEl.querySelector('text[data-t="' + pick + '"]');
        if (p) p.setAttribute('fill', '#d9d2c3'); if (t) t.setAttribute('fill', '#a59c8c');
        pop.innerHTML = '<div style="font:600 3cqh Calibri,Carlito,sans-serif;color:#6e5534">Mời bạn số</div><div style="font:700 16cqh Arial;color:#b02a22;line-height:1.1">' + pick + '</div><div style="font:600 2.6cqh KaiTi,serif;color:#6e5534">请回答！</div>';
        pop.style.opacity = 1; pop.style.transform = 'translate(-50%,-50%) scale(1)';
      }, 5300);
    });
    reset.addEventListener('click', function (ev) { ev.stopPropagation(); if (busy) return; used.length = 0; self.go(self.i, self.step); });
    box.addEventListener('click', function (ev) { if (ev.target === box) return; ev.stopPropagation(); });
    return box;
  };

  /* Đồng hồ đếm ngược (Ôn tập 3, cô yêu cầu 19/12/2026): {timer:{sec:300, label:'Chuẩn bị', ding:'…mp3'}}.
     Bấm ▶ Bắt đầu / ❚❚ Dừng / ↺ Đặt lại; hết giờ đổi màu đỏ + chuông. */
  Presenter.prototype.timer = function (T) {
    var self = this, total = T.sec || 300, left = total, iv = null;
    var box = h('div'); box.style.cssText = 'position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2cqh';
    box.addEventListener('click', function (ev) { ev.stopPropagation(); });
    var lab = h('div'); lab.textContent = T.label || ''; lab.style.cssText = 'font:700 4.4cqh Calibri,Carlito,sans-serif;color:#6e5534';
    var face = h('div'); face.style.cssText = 'font:700 17cqh Arial;color:#b8862a;letter-spacing:.3cqw;line-height:1';
    var bar = h('div'); bar.style.cssText = 'width:80%;height:1.6cqh;border-radius:1cqh;background:#f6e4b0;overflow:hidden';
    var fill = h('div'); fill.style.cssText = 'height:100%;width:100%;background:#b8862a;transition:width .9s linear'; bar.appendChild(fill);
    var row = h('div'); row.style.cssText = 'display:flex;gap:1.2cqw';
    var mk = function (t, bg, fg) { var b = h('button'); b.type = 'button'; b.textContent = t; b.style.cssText = 'padding:1cqh 2cqw;border-radius:3cqh;border:.3cqh solid #b8862a;background:' + bg + ';color:' + fg + ';font:700 3.8cqh Calibri,Carlito,sans-serif;cursor:pointer'; return b; };
    var go = mk('▶ Bắt đầu', '#b8862a', '#fff'), rs = mk('↺ Đặt lại', '#fff', '#6e5534');
    row.appendChild(go); row.appendChild(rs);
    var draw = function () {
      var m = Math.floor(left / 60), ss = left % 60; face.textContent = m + ':' + (ss < 10 ? '0' : '') + ss;
      fill.style.width = (left / total * 100) + '%';
      face.style.color = left === 0 ? '#b02a22' : left <= 30 ? '#c0582a' : '#b8862a';
    };
    var stop = function () { if (iv) { clearInterval(iv); iv = null; } go.textContent = left ? '▶ Tiếp tục' : '▶ Bắt đầu'; };
    go.addEventListener('click', function () {
      if (iv) { stop(); return; }
      if (!left) left = total;
      go.textContent = '❚❚ Dừng';
      iv = setInterval(function () {
        if (!document.body.contains(box)) { clearInterval(iv); return; }
        left = Math.max(0, left - 1); draw();
        if (!left) { stop(); go.textContent = '▶ Bắt đầu'; if (T.ding) { var a = new Audio(self.base + T.ding); var p = a.play(); if (p && p.catch) p.catch(function () {}); } }
      }, 1000);
    });
    rs.addEventListener('click', function () { stop(); left = total; go.textContent = '▶ Bắt đầu'; draw(); });
    draw(); box.appendChild(lab); box.appendChild(face); box.appendChild(bar); box.appendChild(row);
    return box;
  };

  /* Giấy ô viết văn kiểu Trung Quốc (稿纸): {gz:{cols:20, rows:['  我是……', …]}} — mỗi ô một chữ/dấu câu. */
  Presenter.prototype.gaozhi = function (G) {
    var cols = G.cols || 20, rows = G.cells || (G.rows || []).map(function (r) { return Array.from(r); });
    var box = h('div'); box.style.cssText = 'position:absolute;inset:0;display:grid;grid-template-columns:repeat(' + cols + ',1fr);grid-auto-rows:1fr;row-gap:' + (G.gap || 1.2) + 'cqh;border-left:.25cqh solid #c99a3a;border-right:.25cqh solid #c99a3a';
    rows.forEach(function (r) {
      var cells = r;
      for (var k = 0; k < cols; k++) {
        var c = h('div'), ch = cells[k] || '';
        if (ch === ' ') ch = '';
        c.textContent = ch;
        var punct = ch.length === 1 && /[，。、；：？！“”‘’（）《》…—]/.test(ch);
        c.style.cssText = 'display:flex;align-items:' + (punct ? 'flex-start' : 'center') + ';justify-content:' + (punct ? 'flex-start' : 'center') + ';padding:' + (punct ? '.3cqh 0 0 .5cqw' : '0') + ';border:.18cqh solid #d9b46a;margin-left:-.18cqh;font:' + (G.sz || 4.6) + 'cqh KaiTi,STKaiti,YaoKai,serif;color:#33230f;background:#fffdf7;line-height:1';
        box.appendChild(c);
      }
    });
    return box;
  };

  /* Câu hỏi trắc nghiệm A B C D (cô yêu cầu 19/12/2026, xem video rồi trả lời):
     {mcq:{q:'câu hỏi', vi:'nghĩa (tùy)', opts:[4 đáp án], ans:0..3, sz:4}}. Bấm đáp án: đúng → xanh + ✓, sai → đỏ + lắc. */
  Presenter.prototype.mcq = function (Q) {
    var sz = Q.sz || 4;
    var box = h('div'); box.style.cssText = 'position:absolute;inset:0;display:flex;flex-direction:column;gap:1.2cqh';
    box.addEventListener('click', function (ev) { ev.stopPropagation(); });
    var q = h('div'); q.style.cssText = 'font:' + sz * 1.1 + 'cqh KaiTi,STKaiti,YaoKai,Calibri,Carlito,serif;color:#33230f;line-height:1.2';
    q.textContent = Q.q; box.appendChild(q);
    if (Q.vi) { var v = h('div'); v.style.cssText = 'font:italic ' + sz * 0.55 + 'cqh Calibri,Carlito,sans-serif;color:#8a5a2b;margin-top:-.8cqh'; v.textContent = Q.vi; box.appendChild(v); }
    var grid = h('div'); grid.style.cssText = 'display:grid;grid-template-columns:repeat(' + (Q.cols || 4) + ',1fr);gap:1cqh 1.2cqw;flex:1;align-content:start';
    Q.opts.forEach(function (o, i) {
      var b = h('button'); b.type = 'button';
      b.style.cssText = 'display:flex;align-items:center;gap:.8cqw;padding:.9cqh 1cqw;border-radius:1.4cqh;border:.3cqh solid #f0a59c;background:#fff;color:#33230f;cursor:pointer;text-align:left;box-shadow:0 .4cqh .8cqh rgba(176,42,34,.12);transition:background .25s,border-color .25s';
      var L = h('span'); L.textContent = 'ABCD'[i]; L.style.cssText = 'flex:none;width:' + sz * 1.15 + 'cqh;height:' + sz * 1.15 + 'cqh;border-radius:50%;background:#c8322b;color:#fff;display:flex;align-items:center;justify-content:center;font:700 ' + sz * 0.62 + 'cqh Calibri,Carlito,sans-serif';
      var T = h('span'); T.textContent = o; T.style.cssText = 'font:' + sz * 0.95 + 'cqh KaiTi,STKaiti,YaoKai,serif;line-height:1.15';
      b.appendChild(L); b.appendChild(T);
      b.addEventListener('click', function () {
        if (i === Q.ans) {
          b.style.background = '#e3f4e8'; b.style.borderColor = '#2f8a4a'; L.style.background = '#2f8a4a'; L.textContent = '✓';
          if (b.animate) b.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.08)' }, { transform: 'scale(1)' }], { duration: 380 });
        } else {
          b.style.background = '#fbe3e0'; b.style.borderColor = '#b02a22'; b.style.opacity = '.7'; L.textContent = '✗';
          if (b.animate) b.animate([{ transform: 'translateX(0)' }, { transform: 'translateX(-1cqw)' }, { transform: 'translateX(1cqw)' }, { transform: 'translateX(-.6cqw)' }, { transform: 'translateX(.6cqw)' }, { transform: 'translateX(0)' }], { duration: 400 });
        }
      });
      grid.appendChild(b);
    });
    box.appendChild(grid);
    return box;
  };

  /* Sắp xếp thành câu bằng cách bấm (cô yêu cầu 19/12/2026): {ord:{tiles:[…đã trộn], ans:[…thứ tự đúng], vi:'nghĩa', sz:4.2}}.
     Bấm đúng thứ tự → mảnh nhảy xuống dòng câu; bấm sai → mảnh lắc, không nhảy. Xong câu: hiện ✓ + nghĩa. */
  Presenter.prototype.ordTiles = function (O) {
    var self = this, sz = O.sz || 4.4;
    var box = h('div'); box.style.cssText = 'position:absolute;inset:0;display:flex;flex-direction:column;gap:1.6cqh';
    box.addEventListener('click', function (ev) { ev.stopPropagation(); });
    var pool = h('div'); pool.style.cssText = 'display:flex;flex-wrap:wrap;gap:1cqh .8cqw;min-height:' + (sz * 1.9) + 'cqh;align-items:center';
    var line = h('div'); line.style.cssText = 'display:flex;flex-wrap:wrap;gap:.6cqh .4cqw;align-items:center;min-height:' + (sz * 2) + 'cqh;padding:.8cqh 1cqw;border:.25cqh dashed #c99a3a;border-radius:1.4cqh;background:#fffdf7';
    var foot = h('div'); foot.style.cssText = 'display:flex;align-items:center;gap:1.2cqw;min-height:' + (sz * 1.2) + 'cqh';
    var vi = h('div'); vi.style.cssText = 'flex:1;font:italic 2.6cqh Calibri,Carlito,sans-serif;color:#6e5534;opacity:0;transition:opacity .4s'; vi.textContent = O.vi ? '✓ ' + O.vi : '✓';
    var rs = h('button'); rs.type = 'button'; rs.textContent = '↺'; rs.title = 'Làm lại';
    rs.style.cssText = 'width:' + (sz * 1.1) + 'cqh;height:' + (sz * 1.1) + 'cqh;border-radius:50%;border:.25cqh solid #b8862a;background:#fff;color:#6e5534;font:700 ' + (sz * 0.6) + 'cqh Calibri,Carlito,sans-serif;cursor:pointer';
    foot.appendChild(vi); foot.appendChild(rs);
    var done = 0;
    var tileCss = 'padding:.7cqh 1cqw;border-radius:1cqh;border:.25cqh solid #b8862a;background:#fff9ec;color:#33230f;font:' + sz + 'cqh KaiTi,STKaiti,YaoKai,serif;cursor:pointer;line-height:1.15;box-shadow:0 .4cqh .8cqh rgba(110,85,52,.18)';
    var build = function () {
      pool.innerHTML = ''; line.innerHTML = ''; done = 0; vi.style.opacity = 0;
      O.tiles.forEach(function (t) {
        var b = h('button'); b.type = 'button'; b.textContent = t; b.style.cssText = tileCss;
        b.addEventListener('click', function () {
          if (b.disabled) return;
          if (t === O.ans[done]) {
            b.disabled = true; b.style.visibility = 'hidden';
            var c = h('span'); c.textContent = t; c.style.cssText = 'font:' + (sz * 1.05) + 'cqh KaiTi,STKaiti,YaoKai,serif;color:#b02a22;padding:0 .2cqw';
            line.appendChild(c); done++;
            if (c.animate) c.animate([{ transform: 'translateY(-4cqh) scale(1.3)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 320, easing: 'cubic-bezier(.3,1.6,.6,1)' });
            if (done === O.ans.length) { vi.style.opacity = 1; line.style.borderColor = '#2f7d70'; line.style.borderStyle = 'solid'; }
          } else if (b.animate) {
            b.animate([{ transform: 'translateX(0)' }, { transform: 'translateX(-1cqw) rotate(-4deg)' }, { transform: 'translateX(1cqw) rotate(4deg)' },
                       { transform: 'translateX(-.7cqw) rotate(-3deg)' }, { transform: 'translateX(.7cqw) rotate(3deg)' }, { transform: 'translateX(0)' }], { duration: 420 });
            b.style.borderColor = '#b02a22'; setTimeout(function () { b.style.borderColor = '#b8862a'; }, 450);
          }
        });
        pool.appendChild(b);
      });
      line.style.borderColor = '#c99a3a'; line.style.borderStyle = 'dashed';
    };
    rs.addEventListener('click', build);
    build(); box.appendChild(pool); box.appendChild(line); box.appendChild(foot);
    return box;
  };

  Presenter.prototype.render = function (s) {
    var self = this, st = this.canvas, ptH = this.ptH;
    st.innerHTML = ''; this.nodes = {};
    st.style.background = '#fff';
    if (s.bg) {
      if (s.bg.c) st.style.background = s.bg.c;
      if (s.bg.g) st.style.background = s.bg.g;
      if (s.bg.img) st.style.background = '#fff url("' + this.base + safeUrl(s.bg.img) + '") center/cover no-repeat';
    }
    s.els.forEach(function (e) {
      var d = h('div', 'pz-el');
      d.setAttribute('data-id', e.id);
      var css = d.style;
      css.left = e.x + '%'; css.top = e.y + '%'; css.width = e.w + '%'; css.height = e.h + '%';
      var tr = [];
      if (e.rot) tr.push('rotate(' + e.rot + 'deg)');
      if (e.fh) tr.push('scaleX(-1)');
      if (e.fv) tr.push('scaleY(-1)');
      if (tr.length) css.transform = tr.join(' ');
      if (e.hid) d.classList.add('pz-hid');
      var g = e.g;
      var isLine = g && /line|connector/i.test(g);
      if (isLine && (e.w < 0.05 || e.h < 0.05)) {
        var lc = (e.ln && e.ln.c) || '#000', lw = 'max(1px,' + ((e.ln && e.ln.w) || 0.2) + 'cqh)';
        if (e.h < 0.05) { css.height = '0'; css.borderTop = lw + ' solid ' + lc; }
        else { css.width = '0'; css.borderLeft = lw + ' solid ' + lc; }
        if (e.ln && e.ln.d) css.borderStyle = /dot/.test(e.ln.d) ? 'dotted' : 'dashed';
      } else if (isLine || (g && /Arrow$|^triangle$|^rtTriangle$|^chevron$/.test(g))) {
        var svg = '<svg viewBox="0 0 100 100" preserveAspectRatio="none" width="100%" height="100%" style="overflow:visible">';
        var col = (e.ln && e.ln.c) || (e.fill && e.fill.c) || '#000';
        var sw = e.ln ? Math.max(0.3, e.ln.w) : 0.3;
        if (isLine) svg += '<line x1="0" y1="0" x2="100" y2="100" stroke="' + col + '" stroke-width="' + sw + '" vector-effect="non-scaling-stroke" style="stroke-width:' + (sw) + 'cqh"/>';
        else {
          var pts = { rightArrow: '0,30 65,30 65,0 100,50 65,100 65,70 0,70', leftArrow: '100,30 35,30 35,0 0,50 35,100 35,70 100,70', triangle: '50,0 100,100 0,100', rtTriangle: '0,0 100,100 0,100', chevron: '0,0 70,0 100,50 70,100 0,100 30,50', upArrow: '30,100 30,35 0,35 50,0 100,35 70,35 70,100', downArrow: '30,0 30,65 0,65 50,100 100,65 70,65 70,0' }[g] || '0,0 100,0 100,100 0,100';
          svg += '<polygon points="' + pts + '" fill="' + ((e.fill && e.fill.c) || 'none') + '"' + (e.ln ? ' stroke="' + e.ln.c + '" vector-effect="non-scaling-stroke"' : '') + '/>';
        }
        d.innerHTML = svg + '</svg>';
      } else {
        if (e.fill) {
          if (e.fill.c) css.background = e.fill.c;
          if (e.fill.g) css.background = e.fill.g;
          if (e.fill.img) css.background = 'url("' + self.base + safeUrl(e.fill.img) + '") center/100% 100% no-repeat';
        }
        if (e.ln) {
          css.border = 'solid ' + e.ln.c; css.borderWidth = 'max(1px,' + e.ln.w + 'cqh)';
          if (e.ln.d) css.borderStyle = /dot/.test(e.ln.d) ? 'dotted' : 'dashed';
        }
        if (g === 'ellipse' || g === 'flowChartConnector') css.borderRadius = '50%';
        else if (g === 'roundRect' || g === 'flowChartAlternateProcess' || /RoundRect|roundRect/.test(g || '')) css.borderRadius = 'calc(' + (e.rad == null ? 0.16667 : e.rad) + ' * min(' + e.w + 'cqw,' + e.h + 'cqh))';
      }
      if (e.img) {
        var url = self.base + safeUrl(e.img);
        var im = h('img', 'pz-img'); im.alt = ''; im.draggable = false; im.decoding = 'async';
        if (/\.gif$/i.test(e.img)) im.setAttribute('data-gif', '1');
        if (e.crop) {
          var c = e.crop, sw2 = 1 - c[0] - c[2], sh2 = 1 - c[1] - c[3];
          var wrap = h('div', 'pz-crop');
          im.style.width = (100 / sw2) + '%'; im.style.height = (100 / sh2) + '%';
          im.style.left = (-c[0] / sw2 * 100) + '%'; im.style.top = (-c[1] / sh2 * 100) + '%';
          wrap.appendChild(im); d.appendChild(wrap);
        } else d.appendChild(im);
        im.src = url;
      }
      if (e.video) {
        var v = h('video', 'pz-video'); v.controls = true; v.preload = 'metadata'; v.playsInline = true; v.src = self.base + safeUrl(e.video);
        d.appendChild(v);
      }
      if (e.audio) { d.setAttribute('data-audio', safeUrl(e.audio)); d.classList.add('pz-aud'); }
      if (e.jump != null) { d.setAttribute('data-jump', e.jump); d.classList.add('pz-link'); }
      if (e.href) { d.setAttribute('data-href', e.href); d.classList.add('pz-link'); }
      if (e.trg) d.classList.add('pz-trg');
      if (e.tbl) d.appendChild(self.table(e.tbl));
      if (e.wheel) d.appendChild(self.wheel(e.wheel, e.id));
      if (e.timer) d.appendChild(self.timer(e.timer));
      if (e.gz) d.appendChild(self.gaozhi(e.gz));
      if (e.ord) d.appendChild(self.ordTiles(e.ord));
      if (e.mcq) d.appendChild(self.mcq(e.mcq));
      if (e.tx) {
        var t = e.tx, tb = h('div', 'pz-tx');
        var ins = t.ins || [0.67, 0.75, 0.67, 0.75];
        tb.style.padding = ins[0] + 'cqh ' + ins[1] + 'cqw ' + ins[2] + 'cqh ' + ins[3] + 'cqw';
        tb.style.justifyContent = t.anchor === 'ctr' ? 'center' : t.anchor === 'b' ? 'flex-end' : 'flex-start';
        if (t.wrap === false) tb.style.whiteSpace = 'pre';
        if (t.vert) tb.style.writingMode = 'vertical-rl';
        t.p.forEach(function (p) {
          var pd = h('div', 'pz-p');
          if (p.al) pd.style.textAlign = { ctr: 'center', r: 'right', just: 'justify', dist: 'justify' }[p.al] || 'left';
          var maxsz = 0;
          if (!p.runs.length) { pd.innerHTML = '&nbsp;'; pd.style.fontSize = ((p.esz || 18) / ptH * 100) + 'cqh'; }
          p.runs.forEach(function (r) {
            if (r.t === '\n') { pd.appendChild(document.createElement('br')); return; }
            var sp = h('span'); sp.textContent = r.t;
            var sz = r.sz || 18; maxsz = Math.max(maxsz, sz);
            sp.style.fontSize = (sz / ptH * 100) + 'cqh';
            sp.style.fontFamily = fam(r.f);
            sp.style.color = r.c || t.dc || '#000';
            if (r.b) sp.style.fontWeight = '700';
            if (r.i) sp.style.fontStyle = 'italic';
            if (r.u) sp.style.textDecoration = 'underline';
            if (r.bl) { sp.style.verticalAlign = r.bl > 0 ? 'super' : 'sub'; sp.style.fontSize = (sz * 0.7 / ptH * 100) + 'cqh'; }
            pd.appendChild(sp);
          });
          if (p.lh) pd.style.lineHeight = (1.2 * p.lh).toFixed(2);
          tb.appendChild(pd);
        });
        d.appendChild(tb);
      }
      self.nodes[e.id] = d;
      st.appendChild(d);
    });
  };

  window.YaoPresenter = Presenter;
})();
