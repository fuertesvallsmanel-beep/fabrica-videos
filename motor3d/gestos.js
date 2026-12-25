// Braços i mans del Tito (bust 2D) + somriure obert. Coordenades de l'SVG del bust (400×600).
// A cada pla: g:'polze' o g:[['dubte'],['polze','paraula',-.1]] (canvia de gest en aquella paraula). El runtime ho passa a R.gest.
const SK = '#EBAA80', SD = '#B9704A', TEE = '#FF3B6B', TD = '#C81E4F', S = Math.sin, cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, x) => a + (b - a) * x;
const back = x => { x = cl(x); return 1 + 2.6 * Math.pow(x - 1, 3) + 1.6 * Math.pow(x - 1, 2); }, eio = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const L_ = (a, w, c) => a.map(([x0, y0, x1, y1]) => `<path d="M${x0} ${y0} L${x1} ${y1}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`).join('');
const PALM = 'M-25 2 C-31 -14 -31 -34 -24 -46 C-14 -54 14 -54 24 -46 C31 -34 31 -14 25 2 C16 10 -16 10 -25 2Z';
const ma = (dits, extra = '') => `${L_(dits, 21.5, SD)}<path d="${PALM}" fill="${SK}" stroke="${SD}" stroke-width="4.5"/>${L_(dits, 15.5, SK)}<path d="M-20 0 C-26 -14 -26 -32 -20 -43 C-10 -49 10 -49 20 -43 C26 -32 26 -14 20 0Z" fill="${SK}"/>${extra}`;
// mà dreta vista de cara: polze cap a l'esquerra (−x)
export const MANS = {
  oberta: ma([[-17, -40, -25, -78], [-6, -44, -8, -89], [7, -44, 9, -88], [18, -40, 26, -75], [-20, -14, -46, -36]], `<path d="M-14 -18 C-6 -12 8 -12 15 -20" stroke="${SD}" stroke-width="3" fill="none" stroke-linecap="round"/>`),
  tresdits: ma([[-17, -40, -25, -78], [-6, -44, -8, -89], [7, -44, 9, -88], [-20, -14, -46, -36]], `<path d="M-14 -18 C-6 -12 8 -12 15 -20" stroke="${SD}" stroke-width="3" fill="none" stroke-linecap="round"/>`),   // com «oberta» sense el dit petit (per estirar-lo a part)
  plana: ma([[-17, -40, -20, -86], [-5.5, -44, -6.5, -95], [6.5, -44, 7, -94], [18, -40, 20, -84], [-22, -10, -33, -44]], `<path d="M-14 -16 C-6 -10 8 -10 15 -18" stroke="${SD}" stroke-width="3" fill="none" stroke-linecap="round"/>`),
  pinca: ma([[-19, -22, -13, -62], [17, -42, 14, -60], [7, -44, 2, -72], [-6, -42, -8, -74]], `<path d="M12 -64 L13 -38 M-1.5 -72 L1 -38" stroke="${SD}" stroke-width="3.4" stroke-linecap="round"/><path d="M-7.5 -62 C-8 -46 -10 -34 -14 -20" stroke="${SD}" stroke-width="3.6" fill="none" stroke-linecap="round"/><path d="M-12 -10 C-4 -4 10 -5 17 -12" stroke="${SD}" stroke-width="3" fill="none" stroke-linecap="round"/>`),
  puny: ma([[-22, -12, -8, -20]], `<path d="M-14 -46 V-30 M-2 -48 V-31 M11 -46 V-31" stroke="${SD}" stroke-width="3.5" stroke-linecap="round"/><path d="M-24 -12 C-14 -24 2 -24 6 -16" stroke="${SD}" stroke-width="3.5" fill="none" stroke-linecap="round"/>`),
  dit: ma([[-14, -40, -16, -96]], `<path d="M0 -47 V-30 M12 -46 V-30" stroke="${SD}" stroke-width="3.5" stroke-linecap="round"/><path d="M-24 -10 C-12 -26 8 -24 14 -14" stroke="${SD}" stroke-width="3.5" fill="none" stroke-linecap="round"/>`),
  polze: ma([[-16, -34, -20, -88]], `<path d="M24 -38 H2 M26 -24 H4 M24 -10 H4" stroke="${SD}" stroke-width="3.5" stroke-linecap="round"/>`) };
// gest: {L|R: [x, y, rotació, mà, moviment(t) → [dx,dy,dr]]}
const w = (ax, ay, ar, f, p = 0) => t => [ax * S(t * f + p), ay * S(t * f * 1.1 + p + 1), ar * S(t * f + p + .5)];
const G = {
  tapull: { L: [150, 292, 24, 'plana', w(1, 1, 2, 4)] },
  plora: { L: [122, 306, 34, 'puny', w(5, 4, 7, 9)], R: [280, 306, -34, 'puny', w(5, 4, 7, 9, 1.5)] },
  galtes: { L: [102, 350, 14, 'oberta', w(2, 2, 2, 22)], R: [302, 350, -14, 'oberta', w(2, 2, 2, 22, 1)] },
  cap: { L: [70, 214, 30, 'oberta', w(3, 3, 3, 18)], R: [332, 214, -30, 'oberta', w(3, 3, 3, 18, 1)] },
  dubte: { R: [250, 396, -30, 'dit', w(1, 2, 3, 3)] },
  polze: { R: [338, 440, 6, 'polze', w(0, 7, 5, 7)] },
  polzes: { R: [340, 440, 8, 'polze', w(0, 7, 5, 7)], L: [62, 440, -8, 'polze', w(0, 7, 5, 7)] },
  idea: { R: [322, 366, 8, 'dit', w(2, 6, 7, 6)] },
  salut: { R: [328, 372, 4, 'oberta', w(8, 2, 16, 9)] },
  festa: { L: [66, 322, -10, 'oberta', w(8, 14, 12, 9)], R: [336, 322, 10, 'oberta', w(8, 14, 12, 9, 1.5)] },
  espatlles: { L: [72, 462, -30, 'oberta', w(2, 6, 4, 4)], R: [328, 462, 30, 'oberta', w(2, 6, 4, 4)] },
  panxa: { L: [128, 572, 74, 'oberta', w(4, 2, 4, 9), 1], R: [276, 572, -74, 'oberta', w(4, 2, 4, 9, 1), 1] },
  pit: { R: [276, 500, -66, 'oberta', w(3, 2, 3, 4), 1] },
  coll: { L: [112, 390, 74, 'oberta', w(2, 2, 3, 12), 1], R: [290, 390, -74, 'oberta', w(2, 2, 3, 12, 1), 1] },
  punys: { L: [72, 470, 16, 'puny', w(3, 3, 3, 40)], R: [330, 470, -16, 'puny', w(3, 3, 3, 43)] },
  corre: { L: [96, 440, 18, 'puny', t => [10 * S(t * 9), 66 * S(t * 9), 12 * S(t * 9)]], R: [304, 440, -18, 'puny', t => [10 * S(t * 9), -66 * S(t * 9), 12 * S(t * 9)]] },
  no: { L: [92, 470, -4, 'oberta', w(20, 0, 10, 12)], R: [310, 470, 4, 'oberta', w(20, 0, 10, 12)] },
  front: { R: [272, 184, -68, 'oberta', w(1, 2, 1, 3)] },
  silenci: { R: [230, 408, -6, 'dit', w(1, 1, 2, 5)] },
  nas: { R: [212, 330, -24, 'puny', w(1, 2, 2, 9)] },
  temples: { L: [56, 252, 50, 'dit', w(2, 2, 3, 14)], R: [346, 252, -50, 'dit', w(2, 2, 3, 14, 1)] },
  orelles: { L: [66, 304, 13, 'oberta', w(2, 2, 2, 14)], R: [334, 304, -13, 'oberta', w(2, 2, 2, 14, 1)] },
  abrac: { L: [262, 484, 62, 'oberta', w(3, 3, 2, 60), 1], R: [140, 522, -62, 'oberta', w(3, 3, 2, 63), 1], avall: 1 },
  tapaor: { L: [76, 280, 12, 'oberta', w(2, 2, 2, 14)], R: [326, 280, -12, 'oberta', w(2, 2, 2, 14, 1)] },
  estreny: { R: [246, 520, -56, 'puny', w(3, 4, 3, 9), 1] },
  copa: { L: [112, 92, 16, 'puny', w(2, 6, 3, 9)], R: [290, 92, -16, 'puny', w(2, 6, 3, 9)] },
  repos: { R: [352, 640, 176, 'oberta', w(1, 1, 1, 2)], avall: 1 },
  panxell: { L: [350, 588, 60, 'oberta', w(12, 9, 8, 14), 1], R: [404, 512, -84, 'puny', w(3, 4, 3, 8, 1)] },
  estira: { L: [262, 452, 66, 'puny', w(2, 2, 2, 9)], R: [346, 398, 50, 'puny', w(2, 2, 2, 9, .5)] },
  ull: { L: [138, 322, 14, 'dit', w(5, 3, 3, 11)] },
  dreta: { R: [262, 474, 60, 'dit', w(7, 0, 0, 7)], avall: 1 },
  nasp: { R: [231, 352, -20, 'pinca', w(1, 2, 2, 9)] },
  coll1: { R: [282, 392, -74, 'plana', w(2, 2, 3, 10), 1] },
  mossega: { R: [236, 404, -26, 'dit', w(3, 5, 4, 17)] },
  barbeta: { R: [246, 408, -34, 'puny', w(1, 2, 2, 3)] },
  resar: { L: [180, 512, 6, 'oberta', w(0, 5, 0, 9)], R: [222, 512, -6, 'oberta', w(0, 5, 0, 9)] } };
// ── BRAÇ (24/12/2026): braç de dalt → màniga amb vora plana (el braç en surt de dins) → avantbraç PER DAVANT de la màniga, i colze arrodonit.
// Mai una màniga amb la punta rodona pintada sobre el braç. bracSVG(): marques; posa3(g, S espatlla, E colze, H canell, k escala)
const unit = (a, b) => { const x = b[0] - a[0], y = b[1] - a[1], d = Math.hypot(x, y) || 1; return [x / d, y / d, d]; }, n1 = p => p.map(v => v.toFixed(1)).join(' ');
export const maniga = (g, A, dx, dy, L, k, wa = 19, rb = 13) => { const P = (a, s) => n1([A[0] + dx * a - dy * s, A[1] + dy * a + dx * s]), w0 = 31 * k, w1 = 32.5 * k, b = 7 * k, q = c => g.querySelector('.' + c);
  const dm = `M${P(0, -w0)} L${P(L, -w1)} Q${P(L + b, 0)} ${P(L, w1)} L${P(0, w0)} Q${P(-rb * k, 0)} ${P(0, -w0)}Z`; q('mf').setAttribute('d', dm); q('mz').setAttribute('d', dm);
  q('ml').setAttribute('d', `M${P(L, -w1)} Q${P(L + b, 0)} ${P(L, w1)}`); q('ml').setAttribute('stroke-width', 5 * k); q('mk').setAttribute('d', `M${P(L * .4, -w0)} L${P(L, -w1)} M${P(L, w1)} L${P(L * .4, w0)}`); q('mk').setAttribute('stroke-width', 4.4 * k);
  q('mh').setAttribute('d', `M${P(L - 9 * k, -w1)} Q${P(L - 9 * k + b, 0)} ${P(L - 9 * k, w1)}`); q('mh').setAttribute('stroke-width', 3.2 * k);
  q('ms').setAttribute('d', `M${P(L + 5 * k, -wa * k)} Q${P(L + 5 * k + b, 0)} ${P(L + 5 * k, wa * k)}`); q('ms').setAttribute('stroke-width', 13 * k); };
export const MANIGA = (t, td, z = 0) => `<path class="ms" fill="none" stroke="#7a3a1c" stroke-opacity=".34"/><path class="mf" fill="${t}"/><path class="mz" fill="${td}" fill-opacity="${z}"/><path class="mh" fill="none" stroke="${td}" stroke-opacity=".75"/><path class="mk" fill="none" stroke="${td}" stroke-opacity=".6" stroke-linecap="round"/><path class="ml" fill="none" stroke="${td}" stroke-linecap="round" stroke-linejoin="round"/>`;
export const bracSVG = (z = 0, sk = SK, sd = SD, t = TEE, td = TD) => `<path class="uo" fill="none" stroke="${sd}" stroke-linecap="round"/><path class="ui" fill="none" stroke="${sk}" stroke-linecap="round"/>${MANIGA(t, td, z)}<path class="fo" fill="none" stroke="${sd}" stroke-linecap="round"/><path class="pt" fill="none" stroke="${sk}"/><path class="fi" fill="none" stroke="${sk}" stroke-linecap="round"/><path class="cc" fill="none" stroke="${sd}" stroke-linecap="round" stroke-opacity=".85"/>`;
export const posa3 = (g, A, E, H, k = 1, o = {}) => { const wi = (o.wi ?? 38) * k, wo = (o.wo ?? 46) * k, [ax, ay, l1] = unit(A, E), [bx, by, l2] = unit(E, H), r = Math.min(l1 * .42, l2 * .42, 46 * k), p = [E[0] - ax * r, E[1] - ay * r], q = [E[0] + bx * r, E[1] + by * r], m = [(p[0] + 2 * E[0] + q[0]) / 4, (p[1] + 2 * E[1] + q[1]) / 4], c1 = [(p[0] + E[0]) / 2, (p[1] + E[1]) / 2], c2 = [(E[0] + q[0]) / 2, (E[1] + q[1]) / 2];
  const L_m = Math.min(l1 * .56, 76 * k), up = `M${n1([A[0] + ax * L_m * .6, A[1] + ay * L_m * .6])} L${n1(p)} Q${n1(c1)} ${n1(m)}`, fo = `M${n1(m)} Q${n1(c2)} ${n1(q)} L${n1(H)}`; for (const [c, d, w] of [['uo', up, wo], ['ui', up, wi], ['fo', fo, wo], ['pt', `M${n1(p)} Q${n1(c1)} ${n1(m)}`, wi], ['fi', fo, wi]]) { const e = g._r?.[c] || g.querySelector('.' + c); e.setAttribute('d', d); e.setAttribute('stroke-width', w); }
  { const e = g._r?.cc || g.querySelector('.cc'), gi = ax * bx + ay * by, h = [(A[0] + H[0]) / 2 - m[0], (A[1] + H[1]) / 2 - m[1]], N = Math.hypot(...h) || 1, i_ = [h[0] / N, h[1] / N], s_ = [-i_[1], i_[0]], w = wi / 2, at = (a, b) => n1([m[0] + i_[0] * a + s_[0] * b, m[1] + i_[1] * a + s_[1] * b]); if (gi < .75) { /* plec a dins del colze i la punta de l'os a fora */ e.setAttribute('d', `M${at(w * .98, 0)} Q${at(w * .5, 5 * k)} ${at(w * .12, 3 * k)} M${at(-w * .5, -9 * k)} Q${at(-w * .74, 0)} ${at(-w * .5, 9 * k)}`); e.setAttribute('stroke-width', 3.6 * k); } else e.setAttribute('d', ''); }
  maniga(g, A, ax, ay, Math.min(l1 * .56, 76 * k), k * (o.m ?? 1), (o.wi ?? 38) / 2 / (o.m ?? 1)); };
const el = (n, c) => { const e = document.createElementNS('http://www.w3.org/2000/svg', n); if (c) e.setAttribute('class', c); return e; };
export function gest(svg, lt, llista) {
  let g = svg._g; if (!llista || !llista.length || (llista[0][1] > .1 && lt < llista[0][1])) { if (g) g.style.display = 'none'; return; }
  if (!g) { g = svg._g = el('g', 'gest'); g.innerHTML = ['L', 'R'].map(k => `<g class="b${k}">${bracSVG(k === 'R' ? .55 : 0)}<g class="h"></g></g>`).join(''); svg.appendChild(g); { /* els dos avantbraços, per davant de les dues mànigues */ const b = g.querySelector('.bL'), f = el('g', 'bF'); b._r = {}; ['fo', 'pt', 'fi', 'cc', 'h'].forEach(c => { b._r[c] = b.querySelector('.' + c); f.appendChild(b._r[c]); }); g.appendChild(f); b._f = f; const d = g.querySelector('.bR'); d._r = {}; ['fo', 'pt', 'fi', 'cc', 'h'].forEach(c => { d._r[c] = d.querySelector('.' + c); }); const f2 = el('g', 'bF'); ['fo', 'pt', 'fi', 'cc', 'h'].forEach(c => f2.appendChild(d._r[c])); g.appendChild(f2); d._f = f2; } }
  g.style.display = ''; let i = 0; while (i + 1 < llista.length && lt >= llista[i + 1][1]) i++; const [nom, t0] = llista[i], P = G[nom], ant = i ? G[llista[i - 1][0]] : null; if (nom && !P) throw Error('gest desconegut ' + nom);
  for (const k of ['L', 'R']) { const b = g.querySelector('.b' + k), s = k === 'L' ? -1 : 1, rep = [200 + s * 150, 690, s * 20], q = P && P[k], a = ant && ant[k]; const u = cl((lt - t0) / .3), v = q ? back(u) : eio(u); const A = a || rep, B = q || rep; if (!q && (!a || u >= 1)) { b.style.display = b._f.style.display = 'none'; continue; } b.style.display = b._f.style.display = '';
    const m = q ? q[4](lt) : [0, 0, 0], x = lerp(A[0], B[0], v) + m[0], y = lerp(A[1], B[1], v) + m[1], r = lerp(A[2], B[2], v) + m[2];
    // espatlla → colze (dues barres) → canell
    const X = 200 + s * 112, Y = 478, dx = x - X, dy = y - Y, D = Math.max(1, Math.hypot(dx, dy)), la = Math.max(118, D * .54), h = Math.sqrt(Math.max(0, la * la - D * D / 4)); let ex = (X + x) / 2 + s * Math.abs(dy) / D * h, ey = (Y + y) / 2 + Math.abs(dx) / D * h * .9 + (Math.abs(dy) < 60 ? 20 : 0); ex = s > 0 ? Math.min(ex, 432) : Math.max(ex, -32); { /* mà a l'alçada de la cara o del pit: colze avall i una mica enfora (la màniga es veu i l'avantbraç puja per davant) */ const fo_ = s * (x - 200) > 120, w = eio(fo_ ? (y - 341) / 14 : (y - 296) / 30) * eio((508 - y) / 26); ex = lerp(ex, X + s * lerp(18, 60, cl((s * (x - 200) - 40) / 80)), w); ey = lerp(ey, Y + 123, w); } if (P && P.avall && u > .5) { ex = X + s * 40; ey = Y + 104; }
    posa3(b, [X, Y], [ex, ey], [x, y]);
    const H = b._r.h, t = (q || a)[3]; if (H.dataset.t !== t) { H.innerHTML = MANS[t]; H.dataset.t = t; } H.setAttribute('transform', `translate(${x} ${y}) rotate(${r}) scale(${s * ((q || a)[5] ? -1 : 1) * 1.12} 1.12)`); }
}
// somriure obert amb dents (mood happy sense parlar)
export function riu(svg, k) { let e = svg._r; if (!e) { if (k <= 0) return; e = svg._r = el('g'); e.innerHTML = '<path d="M168 280 C184 288 218 288 234 280 C232 310 218 324 201 324 C184 324 170 310 168 280Z" fill="#6E1E2A"/><path d="M173 284 C188 290 214 290 229 284 L226 296 C212 300 190 300 176 296Z" fill="#fff"/><path d="M182 315 C190 306 212 306 220 315 C214 322 208 324 201 324 C194 324 188 322 182 315Z" fill="#F0707E"/><path d="M164 277 C162 280 162 283 165 285 M238 277 C240 280 240 283 237 285" stroke="#8E3B3B" stroke-width="4" fill="none" stroke-linecap="round"/>'; svg.querySelector('.head').appendChild(e); }
  e.style.display = k > 0 ? '' : 'none'; if (k > 0) { e.setAttribute('transform', `translate(201 289) scale(${.68 + .2 * k} ${.76 * k}) translate(-201 -296)`); svg.querySelectorAll('.mouth,.lip').forEach(m => m.setAttribute('opacity', 0)); } }
