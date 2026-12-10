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
