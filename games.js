/* 瑶瑶仙门 · 擂台 Lôi Đài — trò chơi trên lớp
   Màn chiếu: 抢答 Giành quyền trả lời (chia đội, cô chấm điểm)
   Điện thoại (phòng chơi, Supabase Realtime): 闯关 Vượt ải · 对错 Đúng hay sai · 拔河 Kéo co */
(function () {
  'use strict';
  var C = null; // ngữ cảnh do trang truyền vào
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var shuffle = function (a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; };
  var TEAMS = [['青龙', 'Thanh Long', '#2f7d70'], ['朱雀', 'Chu Tước', '#b02a22'], ['白虎', 'Bạch Hổ', '#6b7a8f'], ['玄武', 'Huyền Vũ', '#3d3a8c']];
  var GAMES = {
    hopqua: { zh: '开礼物', vi: 'Mở hộp quà', mode: 'screen', need: 'hopqua', d: 'Chọn một hộp quà, trả lời câu hỏi ôn bài cũ. Có hộp 1 sao, hộp 2 sao ⭐, hộp Qua lượt và hộp Gọi bạn khác.' },
    qieshuiguo: { zh: '切水果', vi: 'Chém hoa quả', mode: 'screen', need: 'qieshuiguo', d: 'Đọc yêu cầu, chém đúng quả có từ đúng. Chém sai thì thử lại.' },
    kantu: { zh: '看图选词', vi: 'Nhìn hình chọn từ', mode: 'screen', need: 'kantu', d: 'Nhìn hình hoặc đọc nghĩa, chọn từ đúng trong 4 đáp án A B C D.' },
    guoqiao: { zh: '过桥', vi: 'Qua cầu', mode: 'screen', need: 'guoqiao', d: 'Chọn hòn đá theo đúng thứ tự câu để YAOYAO bước qua cầu. Sai thì YAOYAO rơi về đầu cầu.' },
    qiangda: { zh: '抢答', vi: 'Giành quyền trả lời', mode: 'screen', d: 'Các đội giơ tay giành lượt trả lời, cô bấm cộng điểm cho đội đúng.' },
    chuangguan: { zh: '闯关', vi: 'Vượt ải', mode: 'phone', d: 'Câu hỏi hiện trên màn chiếu, học viên chọn đáp án trên điện thoại. Đúng và nhanh được điểm cao.' },
    duicuo: { zh: '对错', vi: 'Đúng hay sai', mode: 'phone', d: 'Chữ Hán và nghĩa hiện lên, bấm Đúng hoặc Sai thật nhanh.' },
    bahe: { zh: '拔河', vi: 'Kéo co', mode: 'phone', d: 'Lớp chia 2 đội. Mỗi câu đúng kéo dây về phía đội mình, kéo qua vạch là thắng.' },
    zhaocuo: { zh: '找错', vi: 'Bắt lỗi sai', mode: 'screen', need: 'zhaocuo', d: 'Mỗi câu có một chỗ sai. Bấm đúng chỗ sai, rồi sửa lại cả câu.' },
    fenlei: { zh: '分类', vi: 'Phân loại vào giỏ', mode: 'screen', need: 'fenlei', d: 'Đưa từng thẻ vào đúng giỏ ngữ pháp: 不 hay 没, 的 hay 得, 又 hay 再…' },
    lianlian: { zh: '连连看', vi: 'Nối cặp', mode: 'screen', need: 'lianlian', d: 'Nối hai nửa phù hợp thành câu, nối cấu trúc với nghĩa.' },
    longzhou: { zh: '赛龙舟', vi: 'Đua thuyền rồng', mode: 'screen', need: 'cauHoi', d: 'Chia 2–4 đội, lần lượt chọn đáp án. Đúng thì thuyền tiến một nhịp, về đích trước là thắng.' },
    tiaozhan: { zh: '大挑战', vi: 'Bảng thử thách', mode: 'screen', need: 'tiaozhan', d: 'Các đội chọn chủ đề và số sao. Ô càng nhiều sao, câu càng khó.' }
  };

  /* ---------- âm thanh tự tạo ---------- */
  var AC = null;
  function snd(kind) {
    try {
      AC = AC || new (window.AudioContext || window.webkitAudioContext)();
      var t = AC.currentTime, o, g, i;
      var tone = function (f, d, type, v, at) { o = AC.createOscillator(); g = AC.createGain(); o.type = type || 'sine'; o.frequency.value = f; g.gain.setValueAtTime(v || 0.3, t + (at || 0)); g.gain.exponentialRampToValueAtTime(0.001, t + (at || 0) + d); o.connect(g); g.connect(AC.destination); o.start(t + (at || 0)); o.stop(t + (at || 0) + d); return o; };
      if (kind === 'ok') { tone(880, 0.15, 'triangle', 0.25); tone(1320, 0.25, 'triangle', 0.25, 0.1); }
      else if (kind === 'no') { tone(180, 0.35, 'sawtooth', 0.15); }
      else if (kind === 'drum') { o = tone(120, 0.4, 'sine', 0.8); o.frequency.exponentialRampToValueAtTime(50, t + 0.35); }
      else if (kind === 'gong') { for (i = 0; i < 4; i++) tone([196, 247, 294, 392][i], 2.4, 'sine', 0.18); }
      else if (kind === 'tick') { tone(1000, 0.05, 'square', 0.05); }
    } catch (e) {}
  }
  function play(url) { if (!url) return; try { var a = new Audio(C.CONTENT + url); a.play().catch(function () {}); } catch (e) {} }

  /* ---------- câu hỏi ---------- */
  var KINDS = { hm: 'Chữ Hán → Nghĩa', hp: 'Chữ Hán → Pinyin', mh: 'Nghĩa → Chữ Hán', ah: 'Nghe → Chữ Hán', gr: 'Chọn đáp án đúng' };
  var ZHO = function (k) { return k === 'mh' || k === 'ah' || k === 'gr'; }; // đáp án là chữ Hán
  function makeQ(words, kind, w) {
    var key = { hm: 'm', hp: 'p', mh: 'h', ah: 'h' }[kind];
    var others = shuffle(words.filter(function (x) { return x !== w && x[key] !== w[key]; }));
    var seen = {}; seen[w[key]] = 1; var opts = [w[key]];
    for (var i = 0; i < others.length && opts.length < 4; i++) if (!seen[others[i][key]]) { seen[others[i][key]] = 1; opts.push(others[i][key]); }
    opts = shuffle(opts);
    var prompt = kind === 'mh' ? w.m : kind === 'ah' ? '🔊' : w.h;
    return { kind: kind, prompt: prompt, opts: opts, ans: opts.indexOf(w[key]), a: kind === 'ah' ? (w.a || null) : null, w: w };
  }
  function makeSet(words, n, game) {
    var pool = shuffle(words), out = [], kinds = ['hm', 'mh', 'hp', 'hm', 'ah'];
    for (var i = 0; i < n; i++) {
      var w = pool[i % pool.length];
      if (game === 'duicuo') {
        var truth = Math.random() < 0.5, other = shuffle(words.filter(function (x) { return x.m !== w.m; }))[0] || w;
        out.push({ kind: 'tf', prompt: w.h, sub: truth ? w.m : other.m, opts: ['Đúng', 'Sai'], ans: truth ? 0 : 1, a: null, w: w });
      } else {
        var k = kinds[i % kinds.length]; if (k === 'ah' && (!w.a || game === 'bahe')) k = 'hm';
        out.push(makeQ(words, k, w));
      }
    }
    return out;
  }
  function promptHTML(q, big) {
    var gr = q.kind === 'gr' || q.kind === 'gs', zh = gr || q.kind === 'hm' || q.kind === 'hp' || q.kind === 'tf';
    var p = q.kind === 'ah' ? (big ? '<button type="button" class="gm-spk" data-gplay="1" aria-label="Nghe lại">🔊</button>' : '<div class="gm-vi">🔊 Nghe cô phát âm</div>') : '<div class="' + (zh ? 'gm-zh' : 'gm-vi') + (gr ? ' sent' : '') + (big ? ' big' : '') + '">' + esc(q.prompt) + '</div>';
    if (q.kind === 'tf') p += '<div class="gm-sub">= ' + esc(q.sub) + ' ?</div>';
    return '<div class="gm-kind">' + esc(q.kind === 'gs' ? 'Câu này đúng hay sai?' : q.kind === 'tf' ? 'Đúng hay sai?' : KINDS[q.kind]) + '</div>' + p;
  }
  var OPT_COL = ['#b02a22', '#2f7d70', '#c9982e', '#3d3a8c'];
  var OPT_ICO = ['▲', '◆', '●', '■'];

  /* ---------- khung đấu trường ---------- */
  var arena = null;
  function openArena(title) {
    closeArena();
    arena = document.createElement('div'); arena.className = 'gm-arena';
    arena.innerHTML = '<div class="gm-top"><span class="gm-title">' + title + '</span><span class="gm-sp"></span><button type="button" class="gm-x" data-gfs="1" aria-label="Toàn màn hình">⛶</button><button type="button" class="gm-x" data-gclose="1" aria-label="Đóng trò chơi">✕</button></div><div class="gm-body"></div>';
    document.body.appendChild(arena); document.documentElement.classList.add('pz-lock');
    arena.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.dataset.gclose) { closeArena(); return; }
      if (b.dataset.gfs) { try { if (document.fullscreenElement) document.exitFullscreen(); else (arena.requestFullscreen || arena.webkitRequestFullscreen).call(arena); } catch (er) {} return; }
      if (arena.onbtn) arena.onbtn(b, e);
    });
    return arena.querySelector('.gm-body');
  }
  function closeArena() {
    if (!arena) return;
    if (arena.cleanup) try { arena.cleanup(); } catch (e) {}
    try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) {}
    arena.remove(); arena = null; document.documentElement.classList.remove('pz-lock');
  }


  /* ---------- 过桥 Qua cầu (màn chiếu) ---------- */
  function guoqiao(list, label) {
    var body = openArena('过桥 · Qua cầu · ' + esc(label));
    var S = { i: 0, pick: [], order: [], fall: false, done: false };
    var STONES = [[18, 74], [39, 75], [58, 75], [75, 74]];
    var deal = function () { var it = list[S.i]; S.order = shuffle(it.tiles.map(function (_, k) { return k; })); if (S.order.every(function (v, k) { return v === k; }) && S.order.length > 1) S.order.push(S.order.shift()); S.pick = []; S.done = false; };
    var draw = function () {
      var it = list[S.i], n = it.tiles.length, pos = S.pick.length;
      var yy = pos === 0 ? [4, 40] : S.done ? [86, 30] : [STONES[S.order.indexOf(S.pick[pos - 1])][0] + 2, 50];
      body.innerHTML = '<div class="gq-wrap"><div class="gq-stage">' +
        '<img class="gq-bg" src="g/qiao-bg.webp" alt="">' +
        '<div class="gq-head"><b>Câu ' + (S.i + 1) + '/' + list.length + '</b> · Chọn đá theo đúng thứ tự câu để YAOYAO qua cầu!</div>' +
        '<div class="gq-sent">' + it.tiles.map(function (t, k) { return '<span class="' + (k < pos ? 'on' : '') + '">' + (k < pos ? esc(t) : '＿') + '</span>'; }).join('') + (S.done ? '<span class="on">？</span>' : '') + '</div>' +
        (S.done ? '<div class="gq-py">' + esc(it.p || '') + '<small>' + esc(it.vi || '') + '</small></div>' : '') +
        S.order.map(function (k, j) { var used = S.pick.indexOf(k) >= 0; return '<button type="button" class="gq-stone' + (used ? ' used' : '') + '" style="left:' + STONES[j % 4][0] + '%;top:' + STONES[j % 4][1] + '%" data-qs="' + k + '" ' + (used || S.done ? 'disabled' : '') + '><img src="g/qiao-stone.webp" alt=""><span>' + esc(it.tiles[k]) + '</span></button>'; }).join('') +
        '<img class="gq-yy' + (S.fall ? ' fall' : '') + (S.done ? ' win' : '') + '" src="img/nv/yaoyao.webp" alt="YAOYAO" style="left:' + yy[0] + '%;top:' + yy[1] + '%">' +
        '</div><div class="gm-row gm-ctl">' + (S.done ? (S.i + 1 < list.length ? '<button type="button" class="gm-go" data-qn="1">Câu tiếp ›</button>' : '<button type="button" class="gm-go" data-qa="1">Chơi lại</button>') : '<button type="button" class="gm-opt" data-qr="1">↺ Làm lại câu này</button>') + '</div></div>';
    };
    arena.onbtn = function (b) {
      var d = b.dataset, it = list[S.i];
      if (d.qs != null) {
        var k = +d.qs;
        if (k === S.pick.length) { S.pick.push(k); snd('ok'); if (S.pick.length === it.tiles.length) { S.done = true; setTimeout(function () { snd('gong'); }, 300); } draw(); }
        else { snd('no'); S.fall = true; draw(); setTimeout(function () { S.fall = false; S.pick = []; draw(); }, 900); }
      } else if (d.qr) { S.pick = []; draw(); }
      else if (d.qn) { S.i++; deal(); draw(); }
      else if (d.qa) { S.i = 0; deal(); draw(); }
    };
    if (!list.length) { body.innerHTML = '<div class="gm-card">Bài này chưa có câu cho trò Qua cầu.</div>'; return; }
    deal(); draw();
  }

  /* ---------- 开礼物 Mở hộp quà (màn chiếu) ---------- */
  /* Hộp quà: mỗi hộp một dạng nhiệm vụ (cô chốt 15/12/2026) — k: hoi (trả lời câu hỏi), dich (dịch sang tiếng Trung),
     doc (đọc to / đọc phiên âm), dien (điền chỗ trống), xep (sắp xếp thành câu: tiles), chon (chọn đáp án: opts),
     sua (tìm và sửa lỗi sai), datcau (đặt câu với từ), hinh (nhìn hình nói: img), hoidap (đặt câu hỏi cho câu trả lời). */
  var HQK = { hoi: '❓ Trả lời câu hỏi', dich: '🔁 Dịch sang tiếng Trung', doc: '📖 Đọc to', dien: '✏️ Điền vào chỗ trống', xep: '🧩 Sắp xếp thành câu',
    chon: '🔠 Chọn đáp án đúng', sua: '🔍 Tìm và sửa lỗi sai', datcau: '💬 Đặt câu với từ', hinh: '🖼️ Nhìn hình nói', hoidap: '🙋 Đặt câu hỏi' };
  function qbody(it) {
    var k = it.k || 'hoi', h = '<div class="hq-kind">' + (HQK[k] || HQK.hoi) + '</div>';
    if (it.img) h += '<img class="hq-img" src="' + esc((C && C.CONTENT && it.img.indexOf('content/') !== 0 && it.img.indexOf('img/') !== 0 && it.img.indexOf('g/') !== 0 ? C.CONTENT : '') + it.img) + '" alt="">';
    if (it.tiles) h += '<div class="hq-tiles">' + it.tiles.map(function (t) { return '<span class="zh">' + esc(t) + '</span>'; }).join('') + '</div>';
    h += '<div class="hq-q' + (/[\u4e00-\u9fff]/.test(it.q || '') ? '' : ' vi') + '">' + esc(it.q) + '</div>' + (it.p ? '<div class="hq-p">' + esc(it.p) + '</div>' : '');
    if (it.opts) h += '<div class="hq-opts">' + it.opts.map(function (o, i) { return '<span><b>' + 'ABCD'[i] + '</b> ' + esc(o) + '</span>'; }).join('') + '</div>';
    return h;
  }
  function hopqua(raw, label) {
    // Cô chốt 14/12/2026: chỉ giữ 2 hộp sao (một hộp 1 sao, một hộp 2 sao), thêm 1 hộp Qua lượt và 1 hộp Gọi bạn khác
    var qs = (raw || []).filter(function (x) { return x && x.q; }), list = qs.slice();
    if (qs.length) {
      var sp = [{ star: 1 }, { skip: 1 }, { star: 2 }, { call: 1 }], L = qs.length + sp.length;
      sp.forEach(function (x, i) { list.splice(Math.min(list.length, Math.round((i + 1) * L / (sp.length + 1)) - 1), 0, x); });
    }
    var body = openArena('开礼物 · Mở hộp quà · ' + esc(label));
    var S = { open: {}, cur: -1, show: false };
    var stars = function (n) { return new Array(n + 1).join('⭐'); };
    var draw = function () {
      var it = S.cur >= 0 ? list[S.cur] : null;
      body.innerHTML = '<div class="gq-wrap"><div class="gq-stage hq-stage">' +
        '<div class="gq-head"><b>Mở hộp quà</b> · Chọn một hộp, làm nhiệm vụ bên trong. Hộp may mắn được thưởng sao!</div>' +
        '<div class="hq-grid" style="' + (function () { var r = list.length <= 6 ? 2 : list.length <= 8 ? 2 : 3, c = Math.max(3, Math.ceil(list.length / r)); return 'grid-template-columns:repeat(' + c + ',1fr);grid-template-rows:repeat(' + r + ',1fr)'; })() + '">' + list.map(function (x, k) {
          var o = S.open[k];
          return '<button type="button" class="hq-box' + (o ? ' done' : '') + '" data-hq="' + k + '"><img src="g/hopqua.webp" alt=""><span>' + (k + 1) + '</span>' + (o ? '<i>' + (x.star ? stars(x.star) : x.skip ? '⏭' : x.call ? '📣' : '✓') + '</i>' : '') + '</button>';
        }).join('') + '</div>' +
        (it ? '<div class="hq-pop' + (it.star ? ' win' : '') + '">' + (it.star
          ? '<img src="g/phao-giay.webp" alt="" class="hq-conf"><img src="m/toss.webp" alt="" class="hq-yy"><div class="hq-star">🎉 +' + it.star + ' ⭐</div><div class="hq-sub">Hộp may mắn! Được cộng ' + it.star + ' ngôi sao.</div>'
          : it.skip ? '<img src="m/sad.webp" alt="" class="hq-yy"><div class="hq-star">⏭ Qua lượt</div><div class="hq-sub">Ôi, mất lượt rồi! Mời bạn tiếp theo chọn hộp.</div>'
          : it.call ? '<img src="m/fist.webp" alt="" class="hq-yy"><div class="hq-star">📣 Gọi bạn khác</div><div class="hq-sub">Em được chọn một bạn khác trả lời thay. Bạn ấy trả lời đúng thì cả hai cùng được khen!</div>'
          : qbody(it) +
            (S.show ? '<div class="hq-a">' + esc(it.a) + (it.ap ? '<small>' + esc(it.ap) + '</small>' : '') + '</div>' : '<button type="button" class="gm-opt" data-hqa="1">' + (it.k && it.k !== 'hoi' ? 'Xem đáp án' : 'Xem gợi ý trả lời') + '</button>')) +
          '<button type="button" class="gm-go" data-hqc="1">Chọn hộp khác</button></div>' : '') +
        '</div>' + (Object.keys(S.open).length === list.length ? '<div class="gm-row gm-ctl"><button type="button" class="gm-go" data-hqr="1">Chơi lại</button></div>' : '') + '</div>';
    };
    arena.onbtn = function (b) {
      var d = b.dataset;
      if (d.hq != null) { var k = +d.hq; if (S.open[k]) return; S.open[k] = 1; S.cur = k; S.show = false; if (list[k].star) { snd('gong'); } else if (list[k].skip) snd('no'); else snd('drum'); draw(); }
      else if (d.hqa) { S.show = true; snd('ok'); draw(); }
      else if (d.hqc) { S.cur = -1; draw(); }
      else if (d.hqr) { S.open = {}; S.cur = -1; draw(); }
    };
    if (!list.length) { body.innerHTML = '<div class="gm-card">Bài này chưa có hộp quà.</div>'; return; }
    draw();
  }

  /* ---------- 切水果 Chém hoa quả (màn chiếu) ---------- */
  function qieshuiguo(list, label) {
    var body = openArena('切水果 · Chém hoa quả · ' + esc(label));
    var S = { i: 0, cut: {}, ok: false, bad: false };
    var draw = function () {
      var it = list[S.i];
      body.innerHTML = '<div class="gq-wrap"><div class="gq-stage qs-stage">' +
        '<div class="gq-head"><b>Câu ' + (S.i + 1) + '/' + list.length + '</b> · Chém quả có từ đúng!</div>' +
        '<div class="qs-prompt' + (/[一-鿿]/.test(it.prompt) ? ' zh' : '') + '">' + esc(it.prompt) + '</div>' +
        '<div class="qs-row">' + it.fruits.map(function (f, k) {
          var c = S.cut[k];
          return '<button type="button" class="qs-fruit' + (c ? ' cut' : '') + (c && k === it.ans ? ' good' : '') + '" style="--d:' + (k * 0.35) + 's" data-qf="' + k + '"' + (c || S.ok ? ' disabled' : '') + '>' +
            '<img class="qs-l" src="g/fruit/' + f.f + '-l.webp" alt=""><img class="qs-r" src="g/fruit/' + f.f + '-r.webp" alt="">' +
            '<img class="qs-w" src="g/fruit/' + f.f + '.webp" alt=""><span class="qs-t">' + esc(f.t) + '</span><img class="qs-slash" src="g/fruit/chem.webp" alt=""></button>';
        }).join('') + '</div>' +
        (S.ok ? '<img src="g/phao-giay.webp" alt="" class="hq-conf"><div class="qs-fb ok"><b>CHÍNH XÁC! 太棒了！</b><span>' + esc(it.fb || it.fruits[it.ans].t) + '</span></div>' : S.bad ? '<div class="qs-fb no"><b>再试一次！</b><span>Thử lại nhé!</span></div>' : '') +
        '</div><div class="gm-row gm-ctl">' + (S.ok ? (S.i + 1 < list.length ? '<button type="button" class="gm-go" data-qn="1">Câu tiếp ›</button>' : '<button type="button" class="gm-go" data-qa="1">Chơi lại</button>') : '') + '</div></div>';
    };
    arena.onbtn = function (b) {
      var d = b.dataset, it = list[S.i];
      if (d.qf != null) { var k = +d.qf; S.cut[k] = 1; if (k === it.ans) { S.ok = true; S.bad = false; snd('ok'); setTimeout(function () { snd('gong'); }, 250); } else { S.bad = true; snd('no'); } draw(); }
      else if (d.qn) { S.i++; S.cut = {}; S.ok = S.bad = false; draw(); }
      else if (d.qa) { S.i = 0; S.cut = {}; S.ok = S.bad = false; draw(); }
    };
    if (!list.length) { body.innerHTML = '<div class="gm-card">Bài này chưa có câu chém hoa quả.</div>'; return; }
    draw();
  }

  /* ---------- 看图选词 Nhìn hình chọn từ (màn chiếu) ---------- */
  function kantu(list, label) {
    var body = openArena('看图选词 · Nhìn hình chọn từ · ' + esc(label));
    var S = { i: 0, tried: {}, ok: false };
    var draw = function () {
      var it = list[S.i];
      body.innerHTML = '<div class="gq-wrap"><div class="gq-stage kt-stage">' +
        '<div class="gq-head"><b>Câu ' + (S.i + 1) + '/' + list.length + '</b> · ' + esc(it.ask || (it.img ? 'Nhìn hình, chọn từ đúng' : 'Chọn chữ Hán đúng với nghĩa')) + '</div>' +
        '<div class="kt-pic">' + (it.img ? '<img src="' + esc(it.img) + '" alt="">' : '<div class="kt-m">' + esc(it.m) + '</div>') + '</div>' +
        '<div class="kt-opts">' + it.opts.map(function (o, k) {
          var t = S.tried[k], good = S.ok && k === it.ans;
          return '<button type="button" class="kt-o' + (good ? ' good' : t ? ' bad' : '') + '" data-ko="' + k + '"' + (S.ok || t ? ' disabled' : '') + '><em>' + 'ABCD'[k] + '.</em><b>' + esc(o) + '</b>' + (good ? '<i>✓</i>' : t ? '<i>✗</i>' : '') + '</button>';
        }).join('') +
        (S.ok ? '<div class="kt-fb ok"><b>CHÍNH XÁC! 太棒了！</b><span>' + esc(it.fb || it.opts[it.ans]) + '</span></div>' : Object.keys(S.tried).length ? '<div class="kt-fb no"><b>再试一次！</b><span>Thử lại nhé!</span></div>' : '') + '</div>' +
        (S.ok ? '<img src="g/phao-giay.webp" alt="" class="hq-conf">' : '') +
        '</div><div class="gm-row gm-ctl">' + (S.ok ? (S.i + 1 < list.length ? '<button type="button" class="gm-go" data-kn="1">Câu tiếp ›</button>' : '<button type="button" class="gm-go" data-ka="1">Chơi lại</button>') : '') + '</div></div>';
    };
    arena.onbtn = function (b) {
      var d = b.dataset, it = list[S.i];
      if (d.ko != null) { var k = +d.ko; if (k === it.ans) { S.ok = true; snd('ok'); setTimeout(function () { snd('gong'); }, 250); } else { S.tried[k] = 1; snd('no'); } draw(); }
      else if (d.kn) { S.i++; S.tried = {}; S.ok = false; draw(); }
      else if (d.ka) { S.i = 0; S.tried = {}; S.ok = false; draw(); }
    };
    if (!list.length) { body.innerHTML = '<div class="gm-card">Bài này chưa có câu nhìn hình.</div>'; return; }
    draw();
  }

  /* ---------- 抢答 Giành quyền trả lời (màn chiếu) ---------- */
  function qiangda(words, label) {
    var body = openArena('抢答 · Giành quyền trả lời · ' + esc(label));
    var S = { teams: 2, kind: 'hm', i: 0, qs: [], score: [], open: false };
    var setup = function () {
      body.innerHTML = '<div class="gm-card gm-setup"><h3>Chia đội</h3><div class="gm-row">' + [2, 3, 4].map(function (n) { return '<button type="button" class="gm-opt' + (S.teams === n ? ' on' : '') + '" data-teams="' + n + '">' + n + ' đội</button>'; }).join('') + '</div>' +
        '<h3>Dạng câu hỏi</h3><div class="gm-row">' + ['hm', 'hp', 'mh', 'ah'].map(function (k) { return '<button type="button" class="gm-opt' + (S.kind === k ? ' on' : '') + '" data-kind="' + k + '">' + KINDS[k] + '</button>'; }).join('') + '<button type="button" class="gm-opt' + (S.kind === 'mix' ? ' on' : '') + '" data-kind="mix">Trộn</button></div>' +
        '<div class="gm-teams">' + TEAMS.slice(0, S.teams).map(function (t) { return '<span class="gm-team" style="--c:' + t[2] + '"><b>' + t[0] + '</b> ' + t[1] + '</span>'; }).join('') + '</div>' +
        '<button type="button" class="gm-go" data-start="1">Bắt đầu · ' + words.length + ' câu</button></div>';
    };
    var board = function () { return '<div class="gm-board">' + TEAMS.slice(0, S.teams).map(function (t, k) { return '<div class="gm-tscore" style="--c:' + t[2] + '"><div class="gm-tname"><b>' + t[0] + '</b> ' + t[1] + '</div><div class="gm-pts">' + S.score[k] + '</div><div class="gm-row"><button type="button" class="gm-plus" data-pt="' + k + '|1">+1</button><button type="button" class="gm-minus" data-pt="' + k + '|-1">−1</button></div></div>'; }).join('') + '</div>'; };
    var round = function () {
      if (S.i >= S.qs.length) return finish();
      var q = S.qs[S.i];
      body.innerHTML = '<div class="gm-prog">Câu ' + (S.i + 1) + ' / ' + S.qs.length + '</div><div class="gm-card gm-q">' + promptHTML(q, true) +
        (S.open ? '<div class="gm-ans"><div class="gm-zh">' + esc(q.w.h) + '</div><div class="gm-py">' + esc(q.w.p) + '</div><div class="gm-vi">' + esc(q.w.m) + '</div></div>' : '') +
        '<div class="gm-row gm-ctl">' + (S.open ? '' : '<button type="button" class="gm-go" data-reveal="1">🔔 Hiện đáp án</button>') + (q.kind === 'ah' && q.a ? '<button type="button" class="gm-opt" data-gplay="1">🔊 Nghe lại</button>' : '') + '<button type="button" class="gm-opt" data-next="1">Câu tiếp ›</button></div></div>' + board();
      if (q.kind === 'ah' && !S.open) play(q.a);
    };
    var finish = function () {
      var max = Math.max.apply(null, S.score), win = S.score.map(function (s, k) { return s === max ? k : -1; }).filter(function (k) { return k >= 0; });
      snd('gong');
      body.innerHTML = '<div class="gm-card gm-end"><img src="m/toss.webp" alt="" class="gm-mascot"><h3>' + (win.length > 1 ? 'Hoà! ' : 'Đội thắng: ') + win.map(function (k) { return '<b style="color:' + TEAMS[k][2] + '">' + TEAMS[k][0] + ' ' + TEAMS[k][1] + '</b>'; }).join(' · ') + '</h3>' + board() + '<div class="gm-row gm-ctl"><button type="button" class="gm-go" data-again="1">Chơi lại</button></div></div>';
    };
    arena.onbtn = function (b) {
      var d = b.dataset;
      if (d.teams) { S.teams = +d.teams; setup(); }
      else if (d.kind) { S.kind = d.kind; setup(); }
      else if (d.start || d.again) {
        S.score = TEAMS.slice(0, S.teams).map(function () { return 0; }); S.i = 0; S.open = false;
        var ks = ['hm', 'mh', 'hp', 'ah'];
        S.qs = shuffle(words).map(function (w, i) { var k = S.kind === 'mix' ? ks[i % 4] : S.kind; if (k === 'ah' && !w.a) k = 'hm'; return makeQ(words, k, w); });
        snd('drum'); round();
      }
      else if (d.reveal) { S.open = true; snd('tick'); round(); }
      else if (d.next) { S.i++; S.open = false; round(); }
      else if (d.pt) { var p = d.pt.split('|'); S.score[+p[0]] = Math.max(0, S.score[+p[0]] + (+p[1])); if (+p[1] > 0) snd('ok'); round(); }
      else if (d.gplay) { var q = S.qs[S.i]; if (q) play(q.a); }
    };
    setup();
  }

  /* ========== Trò ngữ pháp tổng hợp (Tổng kết ngữ pháp r4, cô yêu cầu 27/12/2026) — đều chơi trên màn chiếu ==========
     zhaocuo:  [{t:['他','睡觉得','很晚。'], bad:1, a:'他睡觉睡得很晚。', fb:'có tân ngữ thì lặp lại động từ'}]
     fenlei:   [{ask:'…', bs:['有点儿','一点儿'], items:[['___贵',0], …]}]
     lianlian: [{ask:'…', pairs:[['快要……了','快要考试了。'], …]}]
     cauHoi:   [{q:'câu có ___', opts:[…], ans:0, a:'câu đầy đủ', fb:'ghi chú'}]  → longzhou, tiepsuc; điện thoại 闯关, 拔河
     dungSai:  [{q:'câu', ok:true|false, a:'câu đúng', fb:'ghi chú'}] → điện thoại 对错
     tiaozhan: [{c:'tên chủ đề', qs:[{q, a, ap}, … 4 câu khó dần]}] */
  var nextBtn = function (more) { return more ? '<button type="button" class="gm-go" data-qn="1">Câu tiếp ›</button>' : '<button type="button" class="gm-go" data-qa="1">Chơi lại</button>'; };
  var stage = function (cls, head, inner, ctl) { return '<div class="gq-wrap"><div class="gq-stage np-stage ' + cls + '"><div class="gq-head">' + head + '</div>' + inner + '</div><div class="gm-row gm-ctl">' + (ctl || '') + '</div></div>'; };
  var shake = function (b) { if (b && b.animate) b.animate([{ transform: 'translateX(0)' }, { transform: 'translateX(-8px)' }, { transform: 'translateX(8px)' }, { transform: 'translateX(-5px)' }, { transform: 'translateX(0)' }], { duration: 380 }); };
  var CONF = '<img src="g/phao-giay.webp" alt="" class="hq-conf">';

  /* ---------- 找错 Bắt lỗi sai ---------- */
  function zhaocuo(raw, label) {
    var body = openArena('找错 · Bắt lỗi sai · ' + esc(label)), list = shuffle(raw), S = { i: 0, ok: false, miss: {} };
    var draw = function () {
      var it = list[S.i];
      body.innerHTML = stage('zc', '<b>Câu ' + (S.i + 1) + '/' + list.length + '</b> · Câu này sai ở đâu? Bấm vào chỗ sai, rồi sửa lại cả câu!',
        '<div class="zc-row">' + it.t.map(function (t, k) { return '<button type="button" class="zc-t' + (S.ok && k === it.bad ? ' bad' : S.miss[k] ? ' miss' : '') + '" data-zc="' + k + '"' + (S.ok || S.miss[k] ? ' disabled' : '') + '>' + esc(t) + '</button>'; }).join('') + '</div>' +
        (S.ok ? '<div class="np-a">' + (S.show ? '<b>✓ ' + esc(it.a) + '</b><span>' + esc(it.fb || '') + '</span>' : '<button type="button" class="gm-go" data-zs="1">Xem câu đúng</button>') + '</div>' + (S.show ? '' : CONF) : '<img src="g/yaoyao-think.webp" alt="" class="np-yy">'),
        S.ok && S.show ? nextBtn(S.i + 1 < list.length) : '');
    };
    arena.onbtn = function (b) {
      var d = b.dataset, it = list[S.i];
      if (d.zc != null) { if (+d.zc === it.bad) { S.ok = true; S.show = false; snd('gong'); draw(); } else { snd('no'); S.miss[+d.zc] = 1; draw(); shake(body.querySelector('[data-zc="' + d.zc + '"]')); } }
      else if (d.zs) { S.show = true; snd('ok'); draw(); }
      else if (d.qn) { S = { i: S.i + 1, ok: false, miss: {} }; draw(); }
      else if (d.qa) { list = shuffle(raw); S = { i: 0, ok: false, miss: {} }; draw(); }
    };
    draw();
  }

  /* ---------- 分类 Phân loại vào giỏ ---------- */
  function fenlei(list, label) {
    var body = openArena('分类 · Phân loại vào giỏ · ' + esc(label)), S = {};
    var deal = function (i) { S = { i: i, ord: shuffle(list[i].items.map(function (_, k) { return k; })), sel: null, put: {} }; };
    var draw = function () {
      var it = list[S.i], left = S.ord.filter(function (k) { return S.put[k] == null; }), done = !left.length;
      body.innerHTML = stage('fl', '<b>Vòng ' + (S.i + 1) + '/' + list.length + '</b> · ' + esc(it.ask),
        '<div class="fl-pool">' + (done ? '<div class="np-win">CHÍNH XÁC! 太棒了！</div>' : left.map(function (k) { return '<button type="button" class="fl-t' + (S.sel === k ? ' on' : '') + '" data-ft="' + k + '">' + esc(it.items[k][0]) + '</button>'; }).join('')) + '</div>' +
        '<div class="fl-bs" style="grid-template-columns:repeat(' + it.bs.length + ',1fr)">' + it.bs.map(function (b, j) {
          return '<button type="button" class="fl-b" data-fb="' + j + '" style="--c:' + OPT_COL[j] + '"><em>' + esc(b) + '</em><span>' + S.ord.filter(function (k) { return S.put[k] === j; }).map(function (k) { return '<i>' + esc(it.items[k][0].replace('___', b.replace(/ .*/, ''))) + '</i>'; }).join('') + '</span></button>';
        }).join('') + '</div>' + (done ? CONF : ''), done ? nextBtn(S.i + 1 < list.length) : '<span class="gm-note">Bấm một thẻ, rồi bấm vào giỏ của nó.</span>');
    };
    arena.onbtn = function (b) {
      var d = b.dataset, it = list[S.i];
      if (d.ft != null) { S.sel = +d.ft; snd('tick'); draw(); }
      else if (d.fb != null) {
        if (S.sel == null) return;
        if (it.items[S.sel][1] === +d.fb) { S.put[S.sel] = +d.fb; S.sel = null; draw(); snd(S.ord.every(function (k) { return S.put[k] != null; }) ? 'gong' : 'ok'); }
        else { snd('no'); shake(body.querySelector('.fl-t.on')); }
      }
      else if (d.qn) { deal(S.i + 1); draw(); } else if (d.qa) { deal(0); draw(); }
    };
    deal(0); draw();
  }

  /* ---------- 连连看 Nối cặp ---------- */
  function lianlian(list, label) {
    var body = openArena('连连看 · Nối cặp · ' + esc(label)), S = {};
    var deal = function (i) { var n = list[i].pairs.map(function (_, k) { return k; }), r = shuffle(n); if (r.every(function (v, k) { return v === k; })) r.push(r.shift()); S = { i: i, r: r, a: null, b: null, ok: {}, c: 0 }; };
    var draw = function () {
      var it = list[S.i], n = it.pairs.length, done = Object.keys(S.ok).length === n;
      var btn = function (side, k) { var o = S.ok[k]; return '<button type="button" class="ll-t ' + side + (S[side] === k ? ' on' : '') + (o != null ? ' ok' : '') + '" data-l' + side + '="' + k + '"' + (o != null ? ' disabled style="--c:' + LLC[o % LLC.length] + '"' : '') + '>' + esc(it.pairs[k][side === 'a' ? 0 : 1]) + '</button>'; };
      body.innerHTML = stage('ll', '<b>Vòng ' + (S.i + 1) + '/' + list.length + '</b> · ' + esc(it.ask),
        '<div class="ll-g">' + it.pairs.map(function (_, k) { return btn('a', k) + btn('b', S.r[k]); }).join('') + '</div>' + (done ? CONF : ''), done ? nextBtn(S.i + 1 < list.length) : '<span class="gm-note">Bấm một ô bên trái, rồi bấm ô phù hợp bên phải. Cặp đúng sẽ cùng màu.</span>');
    };
    var LLC = ['#b02a22', '#2f7d70', '#c9982e', '#3d3a8c', '#8a4b9c', '#3f7f3a'];
    arena.onbtn = function (b) {
      var d = b.dataset;
      if (d.la != null) S.a = +d.la; else if (d.lb != null) S.b = +d.lb;
      else if (d.qn) { deal(S.i + 1); draw(); return; } else if (d.qa) { deal(0); draw(); return; } else return;
      if (S.a != null && S.b != null) {
        if (S.a === S.b) { S.ok[S.a] = S.c++; S.a = S.b = null; draw(); snd(S.c === list[S.i].pairs.length ? 'gong' : 'ok'); }
        else { snd('no'); draw(); body.querySelectorAll('.ll-t.on').forEach(shake); S.a = S.b = null; setTimeout(draw, 420); }
      } else { snd('tick'); draw(); }
    };
    deal(0); draw();
  }

  /* ---------- 赛龙舟 Đua thuyền rồng: các đội lần lượt trả lời, đúng thì tiến 1 nhịp ---------- */
  function longzhou(raw, label) {
    var body = openArena('赛龙舟 · Đua thuyền rồng · ' + esc(label)), GOAL = 5, AV = ['yaoyao', 'mac', 'hong', 'truc'];
    var S = { n: 2, pos: null };
    var mix = function (q) { var o = shuffle(q.opts.map(function (t, k) { return [t, k === q.ans]; })); return { q: q.q, a: q.a, fb: q.fb, opts: o }; };
    var setup = function () { body.innerHTML = '<div class="gm-card gm-setup"><h3>Chia đội</h3><div class="gm-row">' + [2, 3, 4].map(function (n) { return '<button type="button" class="gm-opt' + (S.n === n ? ' on' : '') + '" data-teams="' + n + '">' + n + ' đội</button>'; }).join('') + '</div><p>Các đội lần lượt trả lời. Đúng thì thuyền tiến một nhịp, sai thì đứng yên. Thuyền nào về đích trước là thắng.</p><button type="button" class="gm-go" data-start="1">Xuất phát</button></div>'; };
    var draw = function () {
      var q = S.cur, T = TEAMS[S.turn], win = S.win != null;
      body.innerHTML = stage('lz', win ? '<b>Đội ' + TEAMS[S.win][0] + ' ' + TEAMS[S.win][1] + ' về đích!</b>' : 'Lượt của đội <b style="color:' + T[2] + '">' + T[0] + ' ' + T[1] + '</b>',
        '<div class="lz-w">' + S.pos.map(function (p, k) { return '<div class="lz-l' + (!win && k === S.turn ? ' on' : '') + '" style="--c:' + TEAMS[k][2] + '"><span class="lz-b" style="left:' + (p / GOAL * 86) + '%"><img src="img/nv/av/' + AV[k] + '.webp" alt=""><i>🛶</i></span><u>' + TEAMS[k][0] + '</u></div>'; }).join('') + '<div class="lz-f">🏁</div></div>' +
        (win ? '<div class="np-win big">🏆 ' + TEAMS[S.win][0] + ' ' + TEAMS[S.win][1] + '</div>' + CONF :
          '<div class="lz-q">' + esc(S.pick != null ? q.a : q.q) + (S.pick != null && q.fb ? '<small>' + esc(q.fb) + '</small>' : '') + '</div><div class="lz-o">' + q.opts.map(function (o, k) { return '<button type="button" class="np-o' + (S.pick != null ? (o[1] ? ' good' : S.pick === k ? ' bad' : '') : '') + '" data-lo="' + k + '"' + (S.pick != null ? ' disabled' : '') + '><em>' + 'ABCD'[k] + '</em>' + esc(o[0]) + '</button>'; }).join('') + '</div>'),
        win ? '<button type="button" class="gm-go" data-again="1">Chơi lại</button>' : S.pick != null ? '<button type="button" class="gm-go" data-ln="1">Đội tiếp theo ›</button>' : '');
    };
    var deal = function () { if (!S.q.length) S.q = shuffle(raw); S.cur = mix(S.q.shift()); S.pick = null; };
    arena.onbtn = function (b) {
      var d = b.dataset;
      if (d.teams) { S.n = +d.teams; setup(); }
      else if (d.start) { S.pos = TEAMS.slice(0, S.n).map(function () { return 0; }); S.turn = 0; S.win = null; S.q = shuffle(raw); deal(); snd('drum'); draw(); }
      else if (d.again) { S.pos = null; setup(); }
      else if (d.lo != null) { S.pick = +d.lo; if (S.cur.opts[S.pick][1]) { S.pos[S.turn]++; snd('ok'); } else snd('no'); draw(); if (S.pos[S.turn] >= GOAL) setTimeout(function () { if (!arena) return; S.win = S.turn; snd('gong'); draw(); }, 1400); }
      else if (d.ln) { if (S.pos[S.turn] >= GOAL) return; S.turn = (S.turn + 1) % S.n; deal(); draw(); }
    };
    setup();
  }

  /* ---------- 大挑战 Bảng thử thách: chọn chủ đề × số sao, trả lời đúng thì đội được sao ---------- */
  function tiaozhan(list, label) {
    var body = openArena('大挑战 · Bảng thử thách · ' + esc(label)), S = { n: 2, st: null };
    var setup = function () { body.innerHTML = '<div class="gm-card gm-setup"><h3>Chia đội</h3><div class="gm-row">' + [2, 3, 4].map(function (n) { return '<button type="button" class="gm-opt' + (S.n === n ? ' on' : '') + '" data-teams="' + n + '">' + n + ' đội</button>'; }).join('') + '</div><p>Đội tới lượt chọn chủ đề và số sao. Ô càng nhiều sao, câu càng khó. Trả lời đúng thì cô cộng sao cho đội.</p><button type="button" class="gm-go" data-start="1">Bắt đầu</button></div>'; };
    var draw = function () {
      var c = S.cur, q = c && list[c[0]].qs[c[1]], all = list.reduce(function (n, x) { return n + x.qs.length; }, 0), end = Object.keys(S.open).length === all && !c, mx = Math.max.apply(null, S.st);
      body.innerHTML = stage('tz', 'Chọn chủ đề và số sao',
        '<div class="tz-g" style="grid-template-columns:repeat(' + list.length + ',1fr)">' + list.map(function (x) { return '<b>' + esc(x.c) + '</b>'; }).join('') +
        [0, 1, 2, 3].map(function (r) { return list.map(function (x, k) { var o = S.open[k + '-' + r]; return x.qs[r] ? '<button type="button" data-tz="' + k + '-' + r + '"' + (o ? ' disabled' : '') + '>' + (o ? '✓' : new Array(r + 2).join('⭐')) + '</button>' : '<span></span>'; }).join(''); }).join('') + '</div>' +
        (q ? '<div class="hq-pop np-pop"><div class="hq-kind">' + esc(list[c[0]].c) + ' · ' + (c[1] + 1) + ' ⭐</div><div class="hq-q">' + esc(q.q) + '</div>' + (S.show ? '<div class="hq-a">' + esc(q.a) + (q.ap ? '<small>' + esc(q.ap) + '</small>' : '') + '</div><div class="gm-row" style="margin:0">' + S.st.map(function (_, k) { return '<button type="button" class="tz-p" style="--c:' + TEAMS[k][2] + '" data-tp="' + k + '">' + TEAMS[k][0] + ' +' + (c[1] + 1) + '⭐</button>'; }).join('') + '<button type="button" class="gm-opt" data-tp="x">Không đội nào</button></div>' : '<button type="button" class="gm-go" data-ts="1">Xem đáp án</button>') + '</div>' : '') +
        (end ? '<div class="np-win big">🏆 ' + S.st.map(function (v, k) { return v === mx ? TEAMS[k][0] + ' ' + TEAMS[k][1] : ''; }).filter(Boolean).join(' · ') + '</div>' + CONF : ''),
        S.st.map(function (v, k) { return '<span class="gm-team" style="--c:' + TEAMS[k][2] + '"><b>' + TEAMS[k][0] + '</b> ' + v + ' ⭐</span>'; }).join('') + (end ? '<button type="button" class="gm-go" data-again="1">Chơi lại</button>' : ''));
    };
    arena.onbtn = function (b) {
      var d = b.dataset;
      if (d.teams) { S.n = +d.teams; setup(); }
      else if (d.start) { S.st = TEAMS.slice(0, S.n).map(function () { return 0; }); S.open = {}; S.cur = null; snd('drum'); draw(); }
      else if (d.again) setup();
      else if (d.tz) { S.cur = d.tz.split('-').map(Number); S.show = false; snd('drum'); draw(); }
      else if (d.ts) { S.show = true; snd('ok'); draw(); }
      else if (d.tp) { if (d.tp !== 'x') { S.st[+d.tp] += S.cur[1] + 1; } S.open[S.cur.join('-')] = 1; S.cur = null; draw(); snd(d.tp === 'x' ? 'tick' : 'gong'); }
    };
    setup();
  }

  /* câu hỏi ngữ pháp cho trò điện thoại (闯关, 拔河, 对错) */
  function gramSet(X, n, game) {
    var tf = game === 'duicuo', src = tf ? X.dungSai : X.cauHoi, out = [];
    if (!src || !src.length) return null;
    while (out.length < n) out = out.concat(shuffle(src).map(function (q) {
      if (tf) return { kind: 'gs', prompt: q.q, opts: ['Đúng', 'Sai'], ans: q.ok ? 0 : 1, a: null, w: { h: q.a || q.q, p: '', m: q.fb || '' } };
      var o = shuffle(q.opts); return { kind: 'gr', prompt: q.q, opts: o, ans: o.indexOf(q.opts[q.ans]), a: null, w: { h: q.a, p: '', m: q.fb || '' } };
    }));
    return out.slice(0, n);
  }

  /* ---------- phòng chơi (Supabase Realtime) ---------- */
  function roomCode() { return String(1000 + Math.floor(Math.random() * 9000)); }
  function chan(code, key) { return C.sb.channel('yy-ld-' + code, { config: { broadcast: { self: false, ack: false }, presence: { key: key } } }); }

  function host(game, words, label, X) {
    var G = GAMES[game];
    var body = openArena(G.zh + ' · ' + G.vi + ' · ' + esc(label));
    if (!C.sb || !C.ME) { body.innerHTML = '<div class="gm-card"><h3>Trò này cần học viên dùng điện thoại</h3><p>Chỉ mở được trên web chính thức khi đã đăng nhập.</p></div>'; return; }
    var code = roomCode(), ch = chan(code, 'host-' + C.ME.id);
    var S = { phase: 'lobby', players: {}, scores: {}, qs: [], i: -1, n: game === 'bahe' ? 40 : 10, dur: game === 'duicuo' ? 10 : 20, ans: {}, t0: 0, timer: null, team: {}, rope: 0, ropeEnd: 0, prog: {} };
    var plist = function () { return Object.keys(S.players).map(function (k) { return S.players[k]; }); };
    var send = function (ev, p) { ch.send({ type: 'broadcast', event: ev, payload: p }); };
    var stateFor = function () {
      var st = { phase: S.phase, game: game, label: label };
      if (game === 'bahe') { st.team = S.team; st.rope = S.rope; if (S.phase === 'q') { st.qs = S.qs.map(function (q) { return { kind: q.kind, prompt: q.prompt, sub: q.sub, opts: q.opts }; }); st.end = S.ropeEnd; } }
      else if (S.phase === 'q') { var q = S.qs[S.i]; st.q = { i: S.i, n: S.qs.length, kind: q.kind, prompt: q.prompt, sub: q.sub, opts: q.opts, end: S.t0 + S.dur * 1000 }; }
      return st;
    };
    var rank = function () { return plist().map(function (p) { return { id: p.id, name: p.name, s: S.scores[p.id] || 0 }; }).sort(function (a, b) { return b.s - a.s; }); };
    var assignTeams = function () { var i = 0; plist().sort(function (a, b) { return a.t - b.t; }).forEach(function (p) { if (S.team[p.id] == null) S.team[p.id] = (i++) % 2; else i++; }); };

    var lobby = function () {
      var ps = plist();
      body.innerHTML = '<div class="gm-lobby"><div class="gm-card gm-code"><div class="gm-kind">Mã phòng</div><div class="gm-big">' + code + '</div><p>Học viên mở <b>' + esc(location.host) + '</b> → <b>Lôi Đài</b> → nhập mã phòng</p></div>' +
        '<div class="gm-card"><h3>' + ps.length + ' học viên đã vào</h3><div class="gm-chips">' + (ps.length ? ps.map(function (p) { return '<span class="gm-chip"' + (game === 'bahe' && S.team[p.id] != null ? ' style="--c:' + TEAMS[S.team[p.id]][2] + '"' : '') + '>' + esc(p.name) + '</span>'; }).join('') : '<i>Đang chờ…</i>') + '</div>' +
        '<p class="gm-note">' + esc(G.d) + '</p><button type="button" class="gm-go" data-hstart="1"' + (ps.length ? '' : ' disabled') + '>Bắt đầu</button></div></div>';
    };
    var showQ = function () {
      var q = S.qs[S.i], n = Object.keys(S.ans).length, tot = plist().length;
      body.innerHTML = '<div class="gm-prog">Câu ' + (S.i + 1) + ' / ' + S.qs.length + ' · <span id="gmT"></span></div><div class="gm-card gm-q">' + promptHTML(q, true) + '</div>' +
        '<div class="gm-opts">' + q.opts.map(function (o, k) { return '<div class="gm-o" style="--c:' + OPT_COL[k] + '"><span>' + OPT_ICO[k] + '</span><b class="' + (ZHO(q.kind) ? 'gm-zh' : '') + '">' + esc(o) + '</b></div>'; }).join('') + '</div>' +
        '<div class="gm-row gm-ctl"><span class="gm-cnt">' + n + ' / ' + tot + ' đã trả lời</span>' + (q.kind === 'ah' && q.a ? '<button type="button" class="gm-opt" data-gplay="1">🔊 Nghe lại</button>' : '') + '<button type="button" class="gm-opt" data-hreveal="1">Hiện đáp án</button></div>';
    };
    var tick = function () {
      var left = Math.max(0, Math.ceil((S.t0 + S.dur * 1000 - Date.now()) / 1000)), el = document.getElementById('gmT');
      if (el) el.textContent = left + ' giây';
      if (left <= 0) reveal();
    };
    var ask = function () {
      S.i++; if (S.i >= S.qs.length) return podium();
      S.phase = 'q'; S.ans = {}; S.t0 = Date.now(); send('state', stateFor()); showQ(); snd('drum');
      var q = S.qs[S.i]; if (q.kind === 'ah') play(q.a);
      clearInterval(S.timer); S.timer = setInterval(tick, 250);
    };
    var reveal = function () {
      if (S.phase !== 'q') return; clearInterval(S.timer); S.phase = 'r';
      var q = S.qs[S.i], cnt = q.opts.map(function () { return 0; }), res = {};
      Object.keys(S.ans).forEach(function (id) { var a = S.ans[id]; cnt[a.c] = (cnt[a.c] || 0) + 1; var ok = a.c === q.ans, pts = ok ? Math.round(500 + 500 * Math.max(0, 1 - a.ms / (S.dur * 1000))) : 0; S.scores[id] = (S.scores[id] || 0) + pts; res[id] = { ok: ok, pts: pts }; });
      var r = rank(); r.forEach(function (x, k) { res[x.id] = res[x.id] || { ok: false, pts: 0 }; res[x.id].total = x.s; res[x.id].rank = k + 1; });
      send('state', { phase: 'r', game: game, ans: q.ans, correct: q.opts[q.ans], res: res });
      snd('gong');
      var mx = Math.max(1, Math.max.apply(null, cnt));
      body.innerHTML = '<div class="gm-prog">Câu ' + (S.i + 1) + ' / ' + S.qs.length + '</div><div class="gm-card gm-q">' + promptHTML(q, false) + '<div class="gm-ans"><div class="gm-zh">' + esc(q.w.h) + '</div><div class="gm-py">' + esc(q.w.p) + '</div><div class="gm-vi">' + esc(q.w.m) + '</div></div></div>' +
        '<div class="gm-bars">' + q.opts.map(function (o, k) { return '<div class="gm-bar' + (k === q.ans ? ' ok' : '') + '" style="--c:' + OPT_COL[k] + ';--h:' + (cnt[k] / mx * 100) + '%"><i></i><span>' + cnt[k] + '</span><b class="' + (ZHO(q.kind) ? 'gm-zh' : '') + '">' + OPT_ICO[k] + ' ' + esc(o) + (k === q.ans ? ' ✓' : '') + '</b></div>'; }).join('') + '</div>' +
        '<div class="gm-card gm-lb"><h3>Bảng xếp hạng</h3>' + r.slice(0, 5).map(function (x, k) { return '<div class="gm-lr"><span>' + (k + 1) + '</span><b>' + esc(x.name) + '</b><i>' + x.s + '</i></div>'; }).join('') + '</div>' +
        '<div class="gm-row gm-ctl"><button type="button" class="gm-go" data-hnext="1">' + (S.i + 1 < S.qs.length ? 'Câu tiếp ›' : 'Xem kết quả') + '</button></div>';
    };
    var podium = function () {
      S.phase = 'end'; clearInterval(S.timer); var r = rank();
      send('state', { phase: 'end', game: game, top: r.slice(0, 3).map(function (x) { return { name: x.name, s: x.s }; }), res: r.reduce(function (o, x, k) { o[x.id] = { total: x.s, rank: k + 1 }; return o; }, {}) });
      snd('gong');
      body.innerHTML = '<div class="gm-card gm-end"><img src="m/toss.webp" alt="" class="gm-mascot"><h3>Bảng vàng</h3><div class="gm-podium">' + [1, 0, 2].map(function (k) { var x = r[k]; return x ? '<div class="gm-pod p' + (k + 1) + '"><b>' + esc(x.name) + '</b><span>' + x.s + '</span><i>' + ['状元', '榜眼', '探花'][k] + '</i></div>' : ''; }).join('') + '</div>' +
        r.slice(3, 10).map(function (x, k) { return '<div class="gm-lr"><span>' + (k + 4) + '</span><b>' + esc(x.name) + '</b><i>' + x.s + '</i></div>'; }).join('') +
        '<div class="gm-row gm-ctl"><button type="button" class="gm-go" data-hagain="1">Chơi ván mới</button></div></div>';
    };
    /* kéo co */
    var ropeView = function () {
      var c = plist().reduce(function (o, p) { o[S.team[p.id] || 0]++; return o; }, [0, 0]);
      var left = Math.max(0, Math.ceil((S.ropeEnd - Date.now()) / 1000));
      body.innerHTML = '<div class="gm-prog"><span id="gmT">' + left + ' giây</span></div><div class="gm-rope"><div class="gm-side" style="--c:' + TEAMS[0][2] + '"><b>' + TEAMS[0][0] + '</b> ' + TEAMS[0][1] + '<span>' + c[0] + ' người</span></div>' +
        '<div class="gm-track"><div class="gm-mid"></div><div class="gm-line" style="--x:' + (-S.rope * 4) + '%"><span class="gm-knot"></span></div><div class="gm-goal l"></div><div class="gm-goal r"></div></div>' +
        '<div class="gm-side" style="--c:' + TEAMS[1][2] + '"><b>' + TEAMS[1][0] + '</b> ' + TEAMS[1][1] + '<span>' + c[1] + ' người</span></div></div>' +
        '<p class="gm-note">Mỗi câu đúng kéo dây về phía đội mình. Kéo qua vạch hoặc dẫn trước khi hết giờ là thắng.</p>';
    };
    var ropeTick = function () {
      var left = Math.max(0, Math.ceil((S.ropeEnd - Date.now()) / 1000)), el = document.getElementById('gmT'); if (el) el.textContent = left + ' giây';
      if (left <= 0 || Math.abs(S.rope) >= 10) ropeEnd();
    };
    var ropeEnd = function () {
      if (S.phase !== 'q') return; S.phase = 'end'; clearInterval(S.timer);
      var w = S.rope > 0 ? 0 : S.rope < 0 ? 1 : -1;
      send('state', { phase: 'end', game: game, win: w, rope: S.rope, team: S.team }); snd('gong');
      body.innerHTML = '<div class="gm-card gm-end"><img src="m/toss.webp" alt="" class="gm-mascot"><h3>' + (w < 0 ? 'Hoà!' : 'Đội thắng: <b style="color:' + TEAMS[w][2] + '">' + TEAMS[w][0] + ' ' + TEAMS[w][1] + '</b>') + '</h3><div class="gm-row gm-ctl"><button type="button" class="gm-go" data-hagain="1">Chơi ván mới</button></div></div>';
    };

    ch.on('presence', { event: 'sync' }, function () {
      var st = ch.presenceState(), np = {};
      Object.keys(st).forEach(function (k) { if (k.indexOf('host-') === 0) return; var m = st[k][0]; if (m) np[k] = { id: k, name: String(m.name || 'Học viên').slice(0, 24), t: m.t || 0 }; });
      S.players = np;
      if (game === 'bahe') assignTeams();
      if (S.phase === 'lobby') lobby(); else if (S.phase === 'q' && game !== 'bahe') { var c = document.querySelector('.gm-cnt'); if (c) c.textContent = Object.keys(S.ans).length + ' / ' + plist().length + ' đã trả lời'; }
    });
    ch.on('presence', { event: 'join' }, function () { setTimeout(function () { send('state', stateFor()); }, 300); });
    ch.on('broadcast', { event: 'a' }, function (m) {
      var p = m.payload || {}; if (!S.players[p.id]) return;
      if (game === 'bahe') {
        if (S.phase !== 'q') return; var q = S.qs[p.k]; if (!q) return;
        var key = p.id + ':' + p.k; if (S.prog[key]) return; S.prog[key] = 1;
        var ok = p.c === q.ans, tm = S.team[p.id] || 0;
        if (ok) { S.rope += tm === 0 ? 1 : -1; S.scores[p.id] = (S.scores[p.id] || 0) + 1; }
        send('ok', { id: p.id, k: p.k, ok: ok, ans: q.ans }); send('rope', { rope: S.rope });
        var ln = document.querySelector('.gm-line'); if (ln) ln.style.setProperty('--x', (-S.rope * 4) + '%');
        if (Math.abs(S.rope) >= 10) ropeEnd();
        return;
      }
      if (S.phase !== 'q' || p.i !== S.i || S.ans[p.id]) return;
      S.ans[p.id] = { c: +p.c, ms: Math.max(0, Date.now() - S.t0) };
      var c = document.querySelector('.gm-cnt'); if (c) c.textContent = Object.keys(S.ans).length + ' / ' + plist().length + ' đã trả lời';
      if (Object.keys(S.ans).length >= plist().length) setTimeout(reveal, 600);
    });
    ch.subscribe(function (st) {
      if (st === 'SUBSCRIBED') { ch.track({ role: 'host', name: C.ME.name }); lobby(); }
      else if (st === 'CHANNEL_ERROR' || st === 'TIMED_OUT') body.innerHTML = '<div class="gm-card"><h3>Chưa mở được phòng</h3><p>Kiểm tra mạng rồi thử lại.</p></div>';
    });
    body.innerHTML = '<div class="gm-card"><h3>Đang mở phòng…</h3></div>';
    arena.cleanup = function () { clearInterval(S.timer); try { send('state', { phase: 'closed' }); C.sb.removeChannel(ch); } catch (e) {} };
    arena.onbtn = function (b) {
      var d = b.dataset;
      if (d.hstart || d.hagain) {
        S.scores = {}; S.i = -1; S.prog = {};
        S.qs = gramSet(X || {}, S.n, game) || makeSet(words, S.n, game);
        if (game === 'bahe') { S.team = {}; assignTeams(); S.rope = 0; S.phase = 'q'; S.ropeEnd = Date.now() + 90000; send('state', stateFor()); ropeView(); snd('drum'); clearInterval(S.timer); S.timer = setInterval(ropeTick, 250); }
        else ask();
      }
      else if (d.hreveal) reveal();
      else if (d.hnext) ask();
      else if (d.gplay) { var q = S.qs[S.i]; if (q) play(q.a); }
    };
  }

  /* ---------- học viên vào phòng ---------- */
  function join(code) {
    var body = openArena('擂台 · Phòng ' + esc(code));
    if (!C.sb || !C.ME) { body.innerHTML = '<div class="gm-card"><h3>Cần đăng nhập</h3><p>Em đăng nhập trên web chính thức rồi vào phòng nhé.</p></div>'; return; }
    var ch = chan(code, C.ME.id), S = { st: null, picked: null, k: 0, qs: null, okk: {}, wait: null };
    var send = function (ev, p) { ch.send({ type: 'broadcast', event: ev, payload: p }); };
    var me = C.ME.id;
    var view = function () {
      var st = S.st;
      if (!st) { body.innerHTML = '<div class="gm-card"><h3>Đang vào phòng…</h3></div>'; return; }
      if (st.phase === 'closed') { body.innerHTML = '<div class="gm-card"><h3>Cô đã đóng phòng</h3></div>'; return; }
      if (st.phase === 'lobby') {
        body.innerHTML = '<div class="gm-card gm-wait"><img src="img/chibi.webp" alt="" class="gm-mascot"><h3>Đã vào phòng ' + esc(code) + '</h3><p>' + esc(C.ME.name) + ', chờ cô bắt đầu nhé!</p>' + (st.game === 'bahe' && st.team && st.team[me] != null ? '<div class="gm-team" style="--c:' + TEAMS[st.team[me]][2] + '">Đội <b>' + TEAMS[st.team[me]][0] + '</b> ' + TEAMS[st.team[me]][1] + '</div>' : '') + '</div>'; return;
      }
      if (st.game === 'bahe') {
        if (st.phase === 'q') {
          var tm = st.team && st.team[me]; if (tm == null) tm = 0;
          var q = st.qs[S.k % st.qs.length], fb = S.okk[S.k - 1];
          body.innerHTML = '<div class="gm-pteam" style="--c:' + TEAMS[tm][2] + '">Đội <b>' + TEAMS[tm][0] + '</b> · kéo dây ' + (st.rope > 0 ? (tm === 0 ? 'đang thắng' : 'đang thua') : st.rope < 0 ? (tm === 1 ? 'đang thắng' : 'đang thua') : 'cân bằng') + '</div>' +
            (fb != null ? '<div class="gm-fb ' + (fb ? 'ok' : 'no') + '">' + (fb ? 'Đúng! Kéo!' : 'Sai rồi') + '</div>' : '') +
            '<div class="gm-card gm-q small">' + promptHTML(q, false) + '</div><div class="gm-popts">' + q.opts.map(function (o, k) { return '<button type="button" class="gm-po" style="--c:' + OPT_COL[k] + '" data-pk="' + k + '"' + (S.wait != null ? ' disabled' : '') + '><span>' + OPT_ICO[k] + '</span><b class="' + (ZHO(q.kind) ? 'gm-zh' : '') + '">' + esc(o) + '</b></button>'; }).join('') + '</div>';
          return;
        }
        if (st.phase === 'end') { var t2 = st.team && st.team[me]; body.innerHTML = '<div class="gm-card gm-end"><img src="' + (st.win === t2 ? 'm/toss.webp' : 'm/sad.webp') + '" alt="" class="gm-mascot"><h3>' + (st.win < 0 ? 'Hoà!' : st.win === t2 ? 'Đội em thắng rồi!' : 'Đội em thua mất rồi') + '</h3><p>Em trả lời đúng ' + Object.keys(S.okk).filter(function (k) { return S.okk[k]; }).length + ' câu.</p></div>'; return; }
      }
      if (st.phase === 'q') {
        var Q = st.q;
        if (S.picked != null && S.picked.i === Q.i) { body.innerHTML = '<div class="gm-card gm-wait"><img src="g/yaoyao-think.webp" alt="" class="gm-mascot"><h3>Đã chọn!</h3><p>Chờ các bạn khác nhé…</p></div>'; return; }
        body.innerHTML = '<div class="gm-prog">Câu ' + (Q.i + 1) + ' / ' + Q.n + '</div><div class="gm-card gm-q small">' + promptHTML(Q, false) + '</div><div class="gm-popts">' + Q.opts.map(function (o, k) { return '<button type="button" class="gm-po" style="--c:' + OPT_COL[k] + '" data-pc="' + k + '"><span>' + OPT_ICO[k] + '</span><b class="' + (ZHO(Q.kind) ? 'gm-zh' : '') + '">' + esc(o) + '</b></button>'; }).join('') + '</div>';
        return;
      }
      if (st.phase === 'r') {
        var r = (st.res || {})[me] || { ok: false, pts: 0 };
        body.innerHTML = '<div class="gm-card gm-end"><img src="' + (r.ok ? 'm/fist.webp' : 'm/sad.webp') + '" alt="" class="gm-mascot"><h3 class="' + (r.ok ? 'gm-okt' : 'gm-not') + '">' + (r.ok ? 'Chính xác! +' + r.pts : 'Chưa đúng') + '</h3><p>Đáp án: <b class="gm-zh">' + esc(st.correct) + '</b></p><p>Tổng điểm ' + (r.total || 0) + (r.rank ? ' · Hạng ' + r.rank : '') + '</p></div>';
        if (r.ok) snd('ok'); else snd('no');
        return;
      }
      if (st.phase === 'end') {
        var e = (st.res || {})[me] || {};
        body.innerHTML = '<div class="gm-card gm-end"><img src="m/toss.webp" alt="" class="gm-mascot"><h3>Kết thúc!</h3><p>Em được <b>' + (e.total || 0) + '</b> điểm' + (e.rank ? ', hạng <b>' + e.rank + '</b>' : '') + '.</p><div class="gm-podium">' + [1, 0, 2].map(function (k) { var x = (st.top || [])[k]; return x ? '<div class="gm-pod p' + (k + 1) + '"><b>' + esc(x.name) + '</b><span>' + x.s + '</span><i>' + ['状元', '榜眼', '探花'][k] + '</i></div>' : ''; }).join('') + '</div></div>';
      }
    };
    var to = setTimeout(function () { if (!S.st) body.innerHTML = '<div class="gm-card"><h3>Không tìm thấy phòng ' + esc(code) + '</h3><p>Em kiểm tra lại mã phòng trên màn chiếu nhé.</p><button type="button" class="gm-go" data-gclose="1">Nhập lại mã</button></div>'; }, 6000);
    ch.on('broadcast', { event: 'state' }, function (m) {
      var p = m.payload || {}; clearTimeout(to);
      if (p.phase === 'q' && p.game === 'bahe' && (!S.st || S.st.phase !== 'q')) { S.k = 0; S.okk = {}; S.wait = null; }
      if (p.phase === 'r' || p.phase === 'end') S.picked = S.picked;
      S.st = Object.assign({}, S.st && S.st.phase === p.phase ? S.st : {}, p);
      if (p.game === 'bahe' && p.team) S.st.team = p.team;
      view();
    });
    ch.on('broadcast', { event: 'rope' }, function (m) { if (S.st) { S.st.rope = (m.payload || {}).rope; } });
    ch.on('broadcast', { event: 'ok' }, function (m) {
      var p = m.payload || {}; if (p.id !== me) return;
      S.okk[p.k] = !!p.ok; S.wait = null; S.k = p.k + 1; snd(p.ok ? 'ok' : 'no'); view();
    });
    ch.subscribe(function (st) {
      if (st === 'SUBSCRIBED') ch.track({ role: 'player', name: C.ME.name, t: Date.now() });
      else if (st === 'CHANNEL_ERROR' || st === 'TIMED_OUT') body.innerHTML = '<div class="gm-card"><h3>Không kết nối được</h3><p>Kiểm tra mạng rồi thử lại.</p></div>';
    });
    view();
    arena.cleanup = function () { clearTimeout(to); try { C.sb.removeChannel(ch); } catch (e) {} };
    arena.onbtn = function (b) {
      var d = b.dataset;
      if (d.pc != null && S.st && S.st.phase === 'q') { S.picked = { i: S.st.q.i, c: +d.pc }; send('a', { id: me, i: S.st.q.i, c: +d.pc }); view(); }
      if (d.pk != null && S.wait == null) { S.wait = S.k; send('a', { id: me, k: S.k, c: +d.pk }); b.classList.add('on'); body.querySelectorAll('.gm-po').forEach(function (x) { x.disabled = true; }); setTimeout(function () { if (S.wait != null) { S.wait = null; view(); } }, 4000); }
    };
  }

  /* ---------- trang Lôi Đài ----------
     Cô chốt 15/12/2026 (cả 2 web): mỗi bài Lôi Đài chỉ có 1 trò ôn tập (开礼物 Mở hộp quà) + 2 trò trên lớp cho bài mới.
     2 trò bài mới lấy lần lượt từ kho 7 trò, bài sau tiếp nối bài trước → chưa dùng hết kho thì không lặp; hết vòng thì
     xếp lại thứ tự khác (để các cặp cũng khác). Đặt riêng một bài: `loiDai.lopHoc: ["kantu", "bahe"]`. */
  var NEW_POOL = ['kantu', 'chuangguan', 'qieshuiguo', 'duicuo', 'guoqiao', 'bahe', 'qiangda'];
  function cycle(pool, c) { // vòng 0 giữ thứ tự gốc; các vòng sau trộn cố định theo số vòng
    var a = pool.slice(); if (!c) return a; var x = c * 9301 + 49297;
    for (var i = a.length - 1; i > 0; i--) { x = (x * 9301 + 49297) % 233280; var j = Math.floor(x / 233280 * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  /* Xếp trò lần lượt qua các bài (theo thứ tự buổi học): mỗi bài lấy k trò chưa dùng trong vòng hiện tại;
     dùng hết kho mới sang vòng mới (thứ tự khác). Bài chưa có nội dung thì không "tiêu" trò. */
  function seqPlan(pool, keys, k, okFor, avoidFor, fixedFor) {
    var res = {}, used = {}, round = 0;
    keys.forEach(function (key) {
      var fixed = fixedFor && fixedFor(key);
      if (fixed && fixed.length) { res[key] = fixed.slice(); fixed.forEach(function (g) { used[g] = 1; }); return; }
      var cand = pool.filter(function (g) { return okFor(key, g); }), out = [], av = (avoidFor && avoidFor(key)) || [];
      if (!cand.length) { res[key] = []; return; }
      var take = function (strictUsed, strictAvoid) {
        cycle(pool, round).forEach(function (g) {
          if (out.length >= k || out.indexOf(g) >= 0 || cand.indexOf(g) < 0) return;
          if (strictUsed && used[g]) return; if (strictAvoid && av.indexOf(g) >= 0) return;
          out.push(g);
        });
      };
      take(true, true);
      if (out.length < k && cand.some(function (g) { return used[g]; })) { // hết trò mới → vòng mới
        if (pool.every(function (g) { return used[g] || cand.indexOf(g) < 0; })) { used = {}; round++; }
        take(true, true);
      }
      take(true, false); take(false, true); take(false, false);
      out.forEach(function (g) { used[g] = 1; });
      res[key] = out;
    });
    return res;
  }
  function okLD(key, g) {
    var X = merge(C.ld ? C.ld(key) : {}, { hopqua: [] }), W = C.words ? C.words(key) : [];
    return GAMES[g].need ? !!(X[GAMES[g].need] && X[GAMES[g].need].length) : !!(W && W.length >= 4);
  }
  function ldPlan() {
    var keys = C.keys ? C.keys() : [];
    return seqPlan(NEW_POOL, keys, 2, okLD, null, function (key) { return (C.ld && C.ld(key) || {}).lopHoc; });
  }
  function newSet(n, ok, X) { if (X && X.lopHoc) return X.lopHoc; var P = ldPlan(); return P[String(n)] || []; }
  function merge(a, b) { var o = {}; [a || {}, b || {}].forEach(function (x) { Object.keys(x).forEach(function (k) { o[k] = x[k]; }); }); return o; }
  function hubHTML(n, cur, prev, prevLabel, curX, prevX) {
    var card = function (g, key) {
      var G = GAMES[g], phone = G.mode === 'phone', can = !phone || C.STAFF();
      return '<div class="gm-gc"><div class="gm-gzh">' + G.zh + '</div><div class="gm-gvi">' + G.vi + '</div><span class="tag" style="background:' + (phone ? 'var(--jade)' : 'var(--red)') + '">' + (phone ? 'Điện thoại' : 'Màn chiếu') + '</span><p>' + G.d + '</p>' +
        (can ? '<button type="button" class="btn' + (phone ? ' jade' : '') + '" data-game="' + g + '|' + key + '">' + (phone ? 'Mở phòng chơi' : 'Chơi') + '</button>' : '<span class="small">Cô mở phòng trên lớp</span>') + '</div>';
    };
    var grp = function (title, sub, inner) { return '<div class="grp"><b>' + title + '</b><span>' + sub + '</span></div>' + inner; };
    var none = '<div class="note">Chưa có nội dung để chơi. Trò sẽ có khi cô soạn xong bài.</div>';
    // 复习: chỉ Mở hộp quà — câu hỏi ôn bài trước; bài trước chưa có thì lấy câu của bài này
    var PX = merge(prevX, (curX || {}).onTap);
    if (!(PX.hopqua && PX.hopqua.length) && curX && curX.hopqua && curX.hopqua.length) PX = merge(PX, { hopqua: curX.hopqua });
    var rev = PX.hopqua && PX.hopqua.length ? '<div class="gm-cards">' + card('hopqua', 'prev') + '</div>' : none;
    // 新课: 2 trò
    var CX = merge(curX, { hopqua: [] });
    var ok = function (g) { return GAMES[g].need ? !!(CX[GAMES[g].need] && CX[GAMES[g].need].length) : !!(cur && cur.length >= 4); };
    var L = newSet(n, ok, curX).filter(function (g) { return GAMES[g]; });
    var nw = L.length ? '<div class="gm-cards">' + L.map(function (g) { return card(g, 'cur'); }).join('') + '</div>' : none;
    return '<form class="gm-join" id="gmJoin"><div><b>Vào phòng chơi</b><span>Nhập mã phòng cô đưa trên màn chiếu</span></div><input id="gmCode" inputmode="numeric" pattern="[0-9]{4}" maxlength="4" placeholder="Mã 4 số" aria-label="Mã phòng" required><button class="btn jade" type="submit">Vào phòng</button></form>' +
      grp('复习 · Ôn tập', (/^r\d$/.test(String(n)) ? 'Ôn ngữ pháp cả chặng' : (prevLabel || 'bài trước')) + ' · 1 trò', rev) + grp(/^r\d$/.test(String(n)) ? '复习 · Ôn tổng hợp' : '新课 · Bài mới', C.LS(n) + ' · ' + (L.length || 2) + ' trò', nw);
  }

  var NP = { zhaocuo: zhaocuo, fenlei: fenlei, lianlian: lianlian, longzhou: longzhou, tiaozhan: tiaozhan };
  window.YaoGames = {
    init: function (ctx) { C = ctx; },
    hub: hubHTML,
    seqPlan: seqPlan, ldPlan: function () { return ldPlan(); },
    start: function (game, words, label, extra) { var X = extra || {}; if (game === 'qiangda') qiangda(words, label); else if (game === 'guoqiao') guoqiao(X.guoqiao || [], label); else if (game === 'hopqua') hopqua(X.hopqua || [], label); else if (game === 'qieshuiguo') qieshuiguo(X.qieshuiguo || [], label); else if (game === 'kantu') kantu(X.kantu || [], label); else if (NP[game]) NP[game](X[GAMES[game].need] || [], label); else host(game, words, label, X); },
    join: join,
    close: closeArena
  };
})();
