// 미적분Ⅰ 내장 교과서 6쪽 → 단순한 A4 PDF
// 사용: node study/math/tools/make_book.js  (katex·playwright 필요: KATEX_DIR 환경변수로 katex 폴더 지정 가능)
const fs = require('fs'), path = require('path');
const KDIR = process.env.KATEX_DIR || path.dirname(require.resolve('katex/package.json'));
const katex = require(path.join(KDIR, 'dist/katex.js'));
const { chromium } = require('playwright');

// $$...$$ = 가운데 수식, $...$ = 글 속 수식
const M = s => s
  .replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => `<div class="eq">${katex.renderToString(t, { displayMode: true })}</div>`)
  .replace(/\$([^$]+?)\$/g, (_, t) => katex.renderToString(t));

const P = [
 { unit:'Ⅰ. 함수의 극한과 연속', title:'1. 함수의 극한',
   goal:'함수의 극한의 뜻을 알고, 우극한·좌극한과 극한의 성질을 이용하여 극한값을 구할 수 있다.',
   secs:[
   ['함수의 수렴과 발산', `
     <p><b>수렴</b> — $x$가 $a$와 다르면서 $a$에 한없이 가까워질 때 $f(x)$가 일정한 값 $L$에 한없이 가까워지면, $f(x)$는 $L$에 수렴한다고 한다.</p>
     $$\\lim_{x \\to a} f(x) = L$$
     <p><b>발산</b> — $f(x)$가 한없이 커지면 양의 무한대($\\infty$)로, 음수이면서 절댓값이 한없이 커지면 음의 무한대($-\\infty$)로 발산한다.</p>`],
   ['우극한과 좌극한', `
     <table class="t"><tr><th>우극한</th><td>$x$가 $a$보다 크면서 $a$에 가까워질 때</td><td>$\\displaystyle\\lim_{x \\to a+} f(x)$</td></tr>
     <tr><th>좌극한</th><td>$x$가 $a$보다 작으면서 $a$에 가까워질 때</td><td>$\\displaystyle\\lim_{x \\to a-} f(x)$</td></tr></table>
     <div class="key">$\\displaystyle\\lim_{x \\to a} f(x) = L \\iff \\lim_{x \\to a+} f(x) = \\lim_{x \\to a-} f(x) = L$</div>`],
   ['함수의 극한에 대한 성질', `
     <p>$\\displaystyle\\lim_{x \\to a} f(x) = \\alpha,\\ \\lim_{x \\to a} g(x) = \\beta$ ($\\alpha, \\beta$는 실수)일 때</p>
     <ol class="two"><li>$\\displaystyle\\lim_{x \\to a} cf(x) = c\\alpha$ (단, $c$는 상수)</li>
     <li>$\\displaystyle\\lim_{x \\to a} \\{f(x) \\pm g(x)\\} = \\alpha \\pm \\beta$</li>
     <li>$\\displaystyle\\lim_{x \\to a} f(x)g(x) = \\alpha\\beta$</li>
     <li>$\\displaystyle\\lim_{x \\to a} \\frac{f(x)}{g(x)} = \\frac{\\alpha}{\\beta}$ (단, $\\beta \\neq 0$)</li></ol>`]],
   ex:[ ['예제 1','다음 극한값을 구하시오. $$\\lim_{x \\to 2} \\frac{x^2 - 4}{x - 2}$$'],
        ['예제 2','다음 극한이 존재하는지 조사하시오. $$\\lim_{x \\to 0} \\frac{|x|}{x}$$'] ] },
 { unit:'Ⅰ. 함수의 극한과 연속', title:'2. 함수의 연속',
   secs:[
   ['함수의 연속', `
     <p>함수 $f(x)$가 다음 세 조건을 모두 만족시킬 때, $f(x)$는 $x=a$에서 <b>연속</b>이라고 한다.</p>
     <ol><li>$f(a)$가 정의되어 있다.</li><li>극한값 $\\displaystyle\\lim_{x \\to a} f(x)$가 존재한다.</li><li>$\\displaystyle\\lim_{x \\to a} f(x) = f(a)$</li></ol>`],
   ['최대·최소 정리', `<p>함수 $f(x)$가 닫힌구간 $[a, b]$에서 연속이면, $f(x)$는 이 구간에서 반드시 <b>최댓값과 최솟값</b>을 갖는다.</p>`],
   ['사잇값 정리', `
     <p>함수 $f(x)$가 닫힌구간 $[a, b]$에서 연속이고 $f(a) \\neq f(b)$이면, $f(a)$와 $f(b)$ 사이의 임의의 값 $k$에 대하여 $f(c) = k$인 $c$가 열린구간 $(a, b)$에 적어도 하나 존재한다.</p>
     <div class="key">활용 — $[a,b]$에서 연속이고 $f(a)f(b) < 0$이면, 방정식 $f(x)=0$은 $(a, b)$에서 적어도 하나의 실근을 갖는다.</div>`]],
   ex:[ ['예제','방정식 $x^3 - 3x + 1 = 0$이 열린구간 $(0, 1)$에서 적어도 하나의 실근을 가짐을 사잇값 정리를 이용하여 보이시오.'] ] },
 { unit:'Ⅱ. 미분', title:'1. 미분계수와 도함수',
   secs:[
   ['평균변화율과 미분계수', `
     <p><b>평균변화율</b> — $x$의 값이 $a$에서 $b$까지 변할 때</p>
     $$\\frac{\\Delta y}{\\Delta x} = \\frac{f(b) - f(a)}{b - a} = \\frac{f(a + \\Delta x) - f(a)}{\\Delta x}$$
     <p><b>미분계수(순간변화율)</b> — $x=a$에서의 미분계수</p>
     $$f'(a) = \\lim_{\\Delta x \\to 0} \\frac{f(a + \\Delta x) - f(a)}{\\Delta x} = \\lim_{x \\to a} \\frac{f(x) - f(a)}{x - a}$$
     <div class="key">기하적 의미 — $f'(a)$는 곡선 $y=f(x)$ 위의 점 $(a, f(a))$에서의 <b>접선의 기울기</b>이다.</div>`],
   ['미분가능성과 연속성', `
     <p>$f(x)$가 $x=a$에서 미분가능하면 $x=a$에서 연속이다.</p>
     <p class="warn">그 역은 성립하지 않는다. (반례: $f(x) = |x|$는 $x=0$에서 연속이지만 미분가능하지 않다.)</p>`],
   ['도함수와 미분법', `
     <p>$(x^n)' = nx^{n-1}$ ($n$은 자연수) &nbsp;&nbsp;&nbsp; $(c)' = 0$ ($c$는 상수)</p>
     <div class="key">곱의 미분법 — $\\{f(x)g(x)\\}' = f'(x)g(x) + f(x)g'(x)$</div>`]],
   ex:[ ['예제','곱의 미분법을 이용하여 함수 $f(x) = (x^2 + 1)(2x - 3)$의 도함수 $f\'(x)$를 구하고, $f\'(1)$의 값을 구하시오.'] ] },
 { unit:'Ⅱ. 미분', title:'2. 도함수의 활용',
   secs:[
   ['접선의 방정식', `<p>곡선 $y=f(x)$ 위의 점 $(a, f(a))$에서의 접선의 방정식</p>$$y - f(a) = f'(a)(x - a)$$`],
   ['롤의 정리와 평균값 정리', `
     <p>$f(x)$가 $[a, b]$에서 연속이고 $(a, b)$에서 미분가능할 때, 다음을 만족시키는 $c$가 $(a, b)$에 적어도 하나 존재한다.</p>
     <table class="t"><tr><th>롤의 정리</th><td>$f(a)=f(b)$이면</td><td>$f'(c) = 0$</td></tr>
     <tr><th>평균값 정리</th><td>(조건 없음)</td><td>$\\dfrac{f(b) - f(a)}{b - a} = f'(c)$</td></tr></table>`],
   ['함수의 증가·감소와 극대·극소', `
     <p>어떤 구간에서 $f'(x) > 0$이면 <b>증가</b>, $f'(x) < 0$이면 <b>감소</b>한다.</p>
     <p>$f'(a)=0$이고 $x=a$의 좌우에서 $f'(x)$의 부호가 <b>양 → 음</b>이면 <b>극대</b>, <b>음 → 양</b>이면 <b>극소</b>이다.</p>`],
   ['속도와 가속도', `<p>속도 $v(t) = \\dfrac{dx}{dt} = f'(t)$, &nbsp;&nbsp; 가속도 $a(t) = \\dfrac{dv}{dt} = v'(t)$</p>`]],
   ex:[ ['예제','함수 $f(x) = x^3 - 3x^2 - 9x + 2$의 증가와 감소를 조사하고, 극댓값과 극솟값을 구하시오.'] ] },
 { unit:'Ⅲ. 적분', title:'1. 부정적분과 정적분',
   secs:[
   ['부정적분과 미분의 관계', `
     <p>$F'(x) = f(x)$일 때, $F(x)$를 $f(x)$의 부정적분이라 한다. ($C$는 적분상수)</p>
     $$\\int f(x)\\,dx = F(x) + C$$
     <p>$\\dfrac{d}{dx}\\left(\\displaystyle\\int f(x)\\,dx\\right) = f(x)$ &nbsp;&nbsp;&nbsp; $\\displaystyle\\int \\left(\\dfrac{d}{dx} f(x)\\right) dx = f(x) + C$</p>`],
   ['정적분과 미적분의 기본정리', `
     <p>$[a, b]$에서 연속인 $f(x)$의 한 부정적분을 $F(x)$라 할 때</p>
     $$\\int_a^b f(x)\\,dx = \\Big[ F(x) \\Big]_a^b = F(b) - F(a)$$
     <p>$\\displaystyle\\int_a^a f(x)\\,dx = 0$, &nbsp;&nbsp; $\\displaystyle\\int_a^b f(x)\\,dx = -\\int_b^a f(x)\\,dx$</p>`],
   ['정적분의 성질', `
     <ol><li>$\\displaystyle\\int_a^b kf(x)\\,dx = k\\int_a^b f(x)\\,dx$ (단, $k$는 상수)</li>
     <li>$\\displaystyle\\int_a^b \\{f(x) \\pm g(x)\\}\\,dx = \\int_a^b f(x)\\,dx \\pm \\int_a^b g(x)\\,dx$</li>
     <li>$\\displaystyle\\int_a^c f(x)\\,dx + \\int_c^b f(x)\\,dx = \\int_a^b f(x)\\,dx$</li></ol>`]],
   ex:[ ['예제','다음 정적분의 값을 구하시오. $$\\int_1^2 (3x^2 - 2x + 1)\\,dx$$'] ] },
 { unit:'Ⅲ. 적분', title:'2. 정적분의 활용',
   secs:[
   ['곡선과 x축 사이의 넓이', `
     <p>$f(x)$가 $[a, b]$에서 연속일 때, 곡선 $y=f(x)$와 $x$축 및 두 직선 $x=a$, $x=b$로 둘러싸인 도형의 넓이</p>
     $$S = \\int_a^b |f(x)|\\,dx$$`],
   ['두 곡선 사이의 넓이', `
     <p>두 곡선 $y=f(x)$, $y=g(x)$ 및 두 직선 $x=a$, $x=b$로 둘러싸인 도형의 넓이</p>
     $$S = \\int_a^b |f(x) - g(x)|\\,dx$$`],
   ['수직선 위를 움직이는 점의 위치와 거리', `
     <p>시각 $t=0$에서의 위치가 $x_0$, 시각 $t$에서의 속도가 $v(t)$일 때</p>
     <table class="t"><tr><th>시각 $t$에서의 위치</th><td>$x = x_0 + \\displaystyle\\int_0^t v(t)\\,dt$</td></tr>
     <tr><th>위치의 변화량 ($a \\to b$)</th><td>$\\displaystyle\\int_a^b v(t)\\,dt$</td></tr>
     <tr><th>움직인 거리 ($a \\to b$)</th><td>$\\displaystyle s = \\int_a^b |v(t)|\\,dt$</td></tr></table>
     <p class="warn">위치의 변화량과 움직인 거리는 다르다 — 거리는 절댓값을 씌운다.</p>`]],
   ex:[ ['예제','곡선 $y = x^2 - 2x$와 $x$축으로 둘러싸인 도형의 넓이를 구하시오.'] ] },
];

const css = `
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin:0; font-family:'Noto Sans CJK KR','Noto Sans KR',sans-serif; color:#111; }
.pg { width:210mm; height:297mm; padding:18mm 20mm 14mm; display:flex; flex-direction:column; page-break-after:always; }
.hd { display:flex; justify-content:space-between; align-items:baseline; border-bottom:1.5px solid #111; padding-bottom:3mm; margin-bottom:6mm; }
.hd .u { font-size:9pt; color:#555; }
.hd h1 { font-size:18pt; margin:1mm 0 0; font-weight:800; }
.hd .bk { font-size:9pt; color:#555; }
.goal { font-size:9.5pt; color:#444; margin:-2mm 0 5mm; }
.goal b { margin-right:2mm; }
h2 { font-size:12pt; margin:0 0 2mm; font-weight:700; }
h2 .no { color:#1d4ed8; margin-right:2mm; }
section { margin-bottom:6mm; font-size:10.5pt; line-height:1.7; }
p { margin:0 0 1.5mm; }
ol { margin:0; padding-left:6mm; } ol.two { display:grid; grid-template-columns:1fr 1fr; column-gap:6mm; }
.eq { margin:1mm 0 2mm; } .eq .katex-display { margin:0; }
.key { border-left:3px solid #1d4ed8; padding:1.5mm 3mm; margin-top:2mm; background:#f3f6fd; }
.warn { color:#b91c1c; font-size:10pt; }
.t { border-collapse:collapse; width:100%; margin:1mm 0; }
.t th, .t td { border:1px solid #bbb; padding:1.5mm 3mm; text-align:left; font-weight:400; }
.t th { background:#f4f4f4; font-weight:700; white-space:nowrap; width:1%; }
.ex { border:1px solid #111; padding:3mm 4mm; margin-bottom:4mm; font-size:10.5pt; line-height:1.7; flex:1; display:flex; flex-direction:column; }
.ex b { display:inline-block; margin-right:2mm; }
.exs { flex:1; display:flex; flex-direction:column; }
.ft { display:flex; justify-content:space-between; font-size:8.5pt; color:#777; border-top:1px solid #ccc; padding-top:2mm; margin-top:auto; }
`;

const html = `<!doctype html><html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://${KDIR}/dist/katex.min.css"><style>${css}</style></head><body>
${P.map((p, i) => `<div class="pg">
 <div class="hd"><div><div class="u">${p.unit}</div><h1>${p.title}</h1></div><div class="bk">미래엔 미적분Ⅰ</div></div>
 ${p.goal ? `<div class="goal"><b>학습 목표</b>${p.goal}</div>` : ''}
 ${p.secs.map((s, j) => `<section><h2><span class="no">${j + 1}</span>${M(s[0].replace(/x축/, '$x$축'))}</h2>${M(s[1])}</section>`).join('')}
 <div class="exs">${p.ex.map(e => `<div class="ex"><div><b>${e[0]}</b>${M(e[1])}</div></div>`).join('')}</div>
 <div class="ft"><span>${p.unit}</span><span>${i + 1}</span></div>
</div>`).join('')}
</body></html>`;

(async () => {
  const out = process.argv[2] || path.join(__dirname, '..', '미적분1_교과서.pdf');
  const tmp = out.replace(/\.pdf$/, '.html');
  fs.writeFileSync(tmp, html);
  const b = await chromium.launch(); const pg = await b.newPage();
  await pg.goto('file://' + tmp); await pg.evaluate(() => document.fonts.ready);
  await pg.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  await b.close(); console.log(out);
})();
