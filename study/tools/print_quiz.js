// 사이트 문제(data.js)를 종이로 푸는 문제지 + 정답·해설 PDF로 만든다 (태블릿 없이 자습용)
// 사용법: node study/tools/print_quiz.js 출력.pdf 작품id...
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const src = fs.readFileSync(path.join(__dirname, '../site/data.js'), 'utf8');
eval(src.replace(/^const /gm, 'var '));
const [out, ...ids] = process.argv.slice(2);
const esc = s => String(s).replace(/[&<>]/g, c => ({ '&':'&amp;','<':'&lt;','>':'&gt;' }[c]));
const C = ['①','②','③','④','⑤'], G = 'ㄱㄴㄷㄹㅁㅂㅅ';
let q = '', a = '', n = 0;
for (const id of ids) {
  const w = WORKS[id];
  q += `<h2>${esc(w.title)}</h2>`; a += `<h3>${esc(w.title)}</h3>`;
  for (const kind of ['concept', 'practice']) for (const it of w[kind]) {
    n++;
    q += `<div class="q"><b>${n}.</b> ${esc(it.q).replace(/\n/g, '<br>')}`;
    if (it.bogi) q += `<div class="bogi">&lt;보기&gt; ${esc(it.bogi)}</div>`;
    if (it.t === 'mc') q += `<div class="o">${it.o.map((o, k) => `<span>${C[k]} ${esc(o)}</span>`).join('')}</div>`;
    if (it.t === 'ox') q += ` <span class="box">( ○ / × )</span>`;
    if (it.t === 'short') q += `<div class="line"></div>`;
    if (it.t === 'multi') q += `<div class="m">${it.items.map((x, k) => `<div>${G[k]}. ${esc(x.s)} <span class="box">( ○ / × )</span></div>`).join('')}</div>`;
    q += `</div>`;
    let ans = it.t === 'mc' ? C[it.a - 1] : it.t === 'ox' ? (it.a ? '○' : '×') : it.t === 'short' ? it.a[0]
      : it.items.map((x, k) => G[k] + (x.a ? '○' : '×')).join(' ');
    let ex = it.t === 'multi' ? it.items.filter(x => !x.a).map(x => `${esc(x.s)} → ${esc(x.ex || '')}`).join(' / ') : esc(it.ex || '');
    a += `<div class="a"><b>${n}. ${esc(ans)}</b> <span>${ex}</span></div>`;
  }
}
const html = `<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>
@page { size:A4; margin:12mm 12mm; }
body { font-family:"Noto Sans CJK KR","Nanum Gothic",sans-serif; font-size:9.6pt; line-height:1.5; color:#111; }
.cols { column-count:2; column-gap:8mm; column-rule:1px solid #ccc; }
h1 { font-size:14pt; margin:0 0 3mm; } h2 { font-size:11pt; margin:3mm 0 1.5mm; padding:1mm 2mm; background:#eee; break-after:avoid; }
h3 { font-size:10pt; margin:2.5mm 0 1mm; border-bottom:1px solid #999; }
.q { margin:0 0 3mm; break-inside:avoid; }
.o span { display:block; margin-left:3mm; }
.m div { margin-left:3mm; } .box { white-space:nowrap; color:#555; }
.bogi { border:1px solid #888; padding:1mm 2mm; margin:1mm 0; font-size:9pt; }
.line { border-bottom:1px solid #555; height:6mm; width:60%; }
.a { margin:0 0 1.6mm; break-inside:avoid; font-size:9pt; } .a span { color:#333; }
.ans { break-before:page; }
</style></head><body>
<h1>국어 기말 문제지 (${n}문제) <small style="font-weight:400;font-size:9pt">— 다 풀고 맨 뒤 정답·해설로 채점, 틀린 번호에 ★</small></h1>
<div class="cols">${q}</div>
<div class="ans"><h1>정답·해설</h1><div class="cols">${a}</div></div></body></html>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.setContent(html, { waitUntil: 'load' });
  await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true });
  await b.close(); console.log('saved', out, n + '문제');
})();
