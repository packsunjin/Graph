/* 사이트용 학습지 스크립트 — 부모 페이지(index.html)와 postMessage로 대화한다.
 * 모드: notes(필기 보기) / quiz(필기 자리 빈칸 채우기) / clean(깨끗한 원본)
 * 쪽:   both(펼침) / 1 / 2
 */
(function () {
  var SHEET = document.body.getAttribute('data-sheet') || location.pathname;
  var spread = document.querySelector('.spread');
  var pages = Array.prototype.slice.call(spread.querySelectorAll('.pg'));   // 첫 펼침면의 쪽만 넘김 대상 (뒤에 붙은 정리표는 늘 보임)
  var state = { mode: 'notes', page: 'both', zoom: 1 };
  var built = false, items = [];
  var MMPX = 96 / 25.4;

  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  var A4 = document.body.classList.contains('a4');
  function fit() {
    var w = (A4 || state.page !== 'both' ? 210 : 420) * MMPX;
    document.documentElement.style.zoom = (window.innerWidth / w).toFixed(4);
    // 부모가 iframe 높이를 맞추도록 실제 세로/가로 비율을 알린다 (A4 여러 쪽 대응)
    parent.postMessage({ type: 'sheet-size', sheet: SHEET, ratio: Array.prototype.reduce.call(document.querySelectorAll('.spread'), function (t, sp) { return t + sp.offsetHeight; }, 0) / spread.offsetWidth }, '*');
  }
  function applyPage() {
    if (A4) { fit(); return; }
    if (state.page === 'both') {
      spread.style.width = '420mm'; spread.style.gridTemplateColumns = '210mm 210mm';
      pages.forEach(function (p) { p.style.display = ''; });
    } else {
      spread.style.width = '210mm'; spread.style.gridTemplateColumns = '210mm';
      pages.forEach(function (p, i) { p.style.display = String(i + 1) === state.page ? '' : 'none'; });
    }
    fit();
  }

  function norm(s) { return (s || '').replace(/[\s#()\[\]{}·,.\/→←↔=!?'"‘’“”~\-:;…<>*★✔]/g, '').toLowerCase(); }
  function textOf(el) { return el.classList.contains('ov') ? el.getAttribute('data-o') || '' : el.textContent; }

  function build() {
    if (built) return; built = true;
    var els = document.querySelectorAll('.n, .lm, .fill, .ov');
    var idx = 0;
    els.forEach(function (el) {
      if (el.closest('.legend')) return;
      if (el.classList.contains('def')) return;   // 개념어 뜻 풀이는 카드로 만들지 않음
      if (el.parentElement && el.parentElement.closest('.n, .fill')) return;   // 바깥 필기 하나로 처리
      var ans = textOf(el).trim();
      if (!/[가-힣A-Za-z0-9ㄱ-ㅎ○×]/.test(ans)) return;
      var key = 'blank:' + SHEET + ':' + (idx++);
      var isOv = el.classList.contains('ov');
      var short = norm(ans).length <= 14 && !el.querySelector('s, .bx, .ci');
      if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
      var item = { el: el, ans: ans, key: key, ok: false, input: null, cover: null, ov: isOv };
      if (short) {
        var inp = document.createElement('input');
        inp.className = 'qin' + (isOv ? ' qin-ov' : '');
        inp.setAttribute('aria-label', '필기 빈칸');
        inp.autocomplete = 'off';
        if (isOv) inp.style.width = Math.max(3, ans.length * 0.75 + 1.2) + 'em';
        var saved = store(key); if (saved) inp.value = saved;
        inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') { check(item, true); inp.blur(); } });
        inp.addEventListener('change', function () { store(key, inp.value); check(item, true); });
        item.input = inp; el.appendChild(inp);
        if (saved) check(item, false);
      } else {
        var cv = document.createElement('button');
        cv.type = 'button'; cv.className = 'qcover' + (isOv ? ' qcover-ov' : '');
        cv.textContent = '눌러서 확인';
        if (isOv) cv.style.width = Math.max(3, ans.length * 0.7 + 1) + 'em';
        cv.addEventListener('click', function () { item.el.classList.add('qrev'); cv.remove(); report(); });
        item.cover = cv; el.appendChild(cv);
      }
      items.push(item);
    });
  }

  /* 빈칸 목록: 학습지를 건드리지 않고 (문맥, 정답)만 뽑아 부모 화면에 세로 카드로 보낸다 */
  function listBlanks() {
    var out = [], idx = 0;
    document.querySelectorAll('.n, .lm, .fill, .ov').forEach(function (el) {
      if (el.closest('.legend')) return;
      if (el.closest('.opt, .q, .bogi, .r2, .note-only, .qs, .tq, .right-top')) return;   // 문제·선지 쪽 필기는 빼기
      var pg = el.closest('.pg'), fq = pg && pg.querySelector('.q, .qs');
      if (fq && (fq.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING)) return;   // 그 쪽의 첫 문제 아래는 모두 문제 영역
      if (el.parentElement && el.parentElement.closest('.n, .fill')) return;
      var ans = textOf(el).replace(/\s+/g, ' ').trim();
      // 문제 번호 연결 메모(예: '3번④', '(1번① 적절)', '정답')는 외울 내용이 아니라서 지운다
      ans = ans.replace(/[(\[]?\s*(→\s*)?\d+\s*번\s*(정답)?\s*[①-⑤]?\s*(적절|O|X|✔)?\s*[)\]]?/g, '')
               .replace(/정답|✔|수업 필기 확인|\(추가\)|\(확인 필요\)/g, '').replace(/[→\-·,\s]+$/,'').replace(/^[→\-·,\s]+/,'').trim();
      if (!/[가-힣A-Za-z○×]/.test(ans) || ans.replace(/\s/g,'').length < 2) return;
      var cls = el.className + ' ' + (el.closest('[class*="c-"]') || el).className;
      var cat = /c-g|ov-g/.test(cls) ? '표현법·개념어' : /c-p|ov-p/.test(cls) ? '구조·흐름' : /c-r|ov-r/.test(cls) ? '함정·핵심' : el.classList.contains('fill') ? '빈칸 답' : '뜻 풀이';
      var shortOf = function (t) { return t.replace(/＿＿/g, '').replace(/[\s\d.①-⑤㉠-㉤()\[\]\-·]/g, '').length < 4; };
      var cands = [el.closest('.r, tr, .ln, .p, .opt, .sub, .hang, .row, li, td, .tx, div') || el.parentElement];
      var tr = el.closest('tr'); if (tr) cands.push(tr, tr.closest('table'));
      var box = cands[0], c, me, ctx;
      for (var ci = 0; ci < cands.length; ci++) {
        box = cands[ci]; if (!box) continue;
        c = box.cloneNode(true); me = null;
      var all = box.querySelectorAll('.n, .lm, .fill, .ov'), cl = c.querySelectorAll('.n, .lm, .fill, .ov');
      for (var i = 0; i < all.length; i++) if (all[i] === el) me = cl[i];
      var isOv = el.classList.contains('ov');
      if (me) {
        if (isOv) me.textContent = '[' + me.textContent + ']';
        else me.textContent = ' ＿＿ ';
      }
      c.querySelectorAll('.n, .lm, .fill').forEach(function (x) { if (x !== me) x.remove(); });
      ctx = c.textContent.replace(/\s+/g, ' ').trim();
        if (isOv || !shortOf(ctx)) break;
      }
      if (!isOv && shortOf(ctx)) {   // 표 칸이 빈칸 하나뿐이면 앞 제목을 붙인다
        var hd = null, n = (el.closest('table') || box);
        while (n && !hd) { var pv = n.previousElementSibling; while (pv && !(/\b(sec|sec2|ttl|ptitle|jeol|h|h1|h2)\b/.test(pv.className) || /^H[1-3]$/.test(pv.tagName))) pv = pv.previousElementSibling; hd = pv; n = n.parentElement; }
        if (!hd) return;   // 문맥 없는 정리 필기는 카드로 만들지 않는다
        ctx = hd.textContent.replace(/\s+/g, ' ').trim() + ' — ' + ctx;
      }
      if (!isOv && shortOf(ctx)) return;   // 그래도 문맥이 없으면 빼기
      if (ctx.length > 90) { var k = ctx.indexOf(isOv ? '[' : '＿＿'); ctx = (k > 40 ? '…' + ctx.slice(k - 40) : ctx).slice(0, 90) + '…'; }
      out.push({ key: SHEET + ':' + (idx++), ans: ans, ctx: ctx, ov: isOv, cat: cat, kind: el.classList.contains('fill') ? 'fill' : 'note' });
    });
    // 답 앞뒤 기호 정리 (← ▼ ★ !!! #)
    // '#영탄법(감탄하는 말투…)'처럼 개념어 뒤에 붙인 뜻 풀이 괄호는 정답에서 뺀다
    function stripDefs(t) { var o = '', i = 0; while (i < t.length) { var m = /#[가-힣 ]+$/.exec(o); if (t[i] === '(' && m) { var d = 0; do { if (t[i] === '(') d++; else if (t[i] === ')') d--; i++; } while (i < t.length && d > 0); continue; } o += t[i++]; } return o; }
    out.forEach(function (it) { it.ans = stripDefs(it.ans); });
    out.forEach(function (it) { it.ans = it.ans.replace(/^[←→▼★!\s]+/, '').replace(/[!\s]+$/, '').trim(); });
    // 같은 줄·같은 종류 필기는 한 카드로 합치기
    var merged = [];
    out.forEach(function (it) {
      var prev = merged[merged.length - 1];
      if (prev && !it.ov && !prev.ov && prev.ctx === it.ctx && prev.cat === it.cat) prev.ans += ' / ' + it.ans;
      else merged.push(it);
    });
    // 같은 줄에 종류가 다른 필기가 여러 개면 몇 번째인지 표시
    merged.forEach(function (it, i) {
      if (it.ov) return;
      var same = merged.filter(function (x) { return !x.ov && x.ctx === it.ctx; });
      if (same.length > 1) { it.nth = same.indexOf(it) + 1; it.of = same.length; }
    });
    parent.postMessage({ type: 'sheet-blanks', sheet: SHEET, items: merged }, '*');
  }

  function check(item, rep) {
    var v = norm(item.input.value), a = norm(item.ans);
    item.ok = v.length > 0 && (v === a || (a.length > 3 && v.length >= a.length * 0.8 && a.indexOf(v) >= 0));
    item.input.classList.toggle('ok', item.ok);
    item.input.classList.toggle('bad', !!v && !item.ok);
    if (rep) report();
  }
  function report() {
    var total = 0, ok = 0, covers = 0, opened = 0;
    items.forEach(function (it) {
      if (it.input) { total++; if (it.ok) ok++; } else { covers++; if (it.el.classList.contains('qrev')) opened++; }
    });
    parent.postMessage({ type: 'sheet-score', sheet: SHEET, ok: ok, total: total, covers: covers, opened: opened }, '*');
  }
  function reveal() {
    items.forEach(function (it) {
      if (it.input && !it.ok) { it.input.classList.add('shown'); it.input.value = it.ans; it.input.classList.remove('bad'); }
      if (it.cover) { it.el.classList.add('qrev'); it.cover.remove(); }
    });
  }
  function reset() {
    items.forEach(function (it) {
      if (it.input) { it.input.value = ''; it.ok = false; it.input.className = 'qin' + (it.ov ? ' qin-ov' : ''); store(it.key, ''); }
      if (it.el.classList.contains('qrev')) { it.el.classList.remove('qrev'); if (it.cover) it.el.appendChild(it.cover); }
    });
    report();
  }

  function setMode(m) {
    state.mode = m;
    document.body.classList.toggle('mode-blank', m === 'clean');
    document.body.classList.toggle('mode-quiz', m === 'quiz');
    if (m === 'quiz') { build(); report(); }
  }

  window.addEventListener('message', function (e) {
    var d = e.data || {};
    if (d.cmd === 'mode') setMode(d.mode);
    if (d.cmd === 'page') { state.page = d.page; applyPage(); }
    if (d.cmd === 'reveal') { reveal(); report(); }
    if (d.cmd === 'reset') reset();
    if (d.cmd === 'blanks') listBlanks();
  });
  window.addEventListener('resize', fit);
  applyPage();
  parent.postMessage({ type: 'sheet-ready', sheet: SHEET }, '*');
})();
