// Constructors curts de plans (gener 2027). tit = Tito 2D · graf = gràfic 2D (SVG) · tres = 3D · rètols amb mida automàtica.
// txt: [[text, 'paraula'|segons, {st, y, x, rot, n, o, fins, size, tremola}], …]; cada rètol tapa l'anterior de la mateixa alçada.
import * as K from './kit.js';
import * as P from './props.js';
import { buit, vermell, suat, SUOR } from './peces2d.js';
import { MANS } from './gestos.js';
import { lloc } from './llocs.js';
import { MAPA } from './llocs_mapa.js';
import { fons2, cam25, hash } from './v21.js';
const CLAU = MAPA[new URLSearchParams(globalThis.location?.search || '').get('k')];
export const ditsLlocs = [];   // plans que han canviat de fons (per a --redo)
// lloc i enquadrament d'un pla del Tito: tres mides, només si el pla no té res enganxat a la cara
const posaLloc = (name, o) => { if (o.lloc === undefined && CLAU && !o.fons) { const v = CLAU[name] !== undefined ? CLAU[name] : CLAU._; if (v) { o = { ...o, lloc: v }; ditsLlocs.push(name); } } if (o.lloc && !o.post && !o.pre && !o.suat && !o.zoom) { const h = [...name].reduce((a, c) => a + c.charCodeAt(0), 0) % 3; o = { ...o, base: [{}, { s: 1.5, y: 2190 }, { s: 1.18, y: 1935 }][h] }; } return o; };
const { THREE, cl, lerp, prog, eo, eio, back, rnd, tito, tag, mk } = K, S = Math.sin, Co = Math.cos;
export const ST = { b: { bg: '#fff', color: '#0B0F4A' }, y: { bg: '#FFD60A', color: '#0B0F4A' }, r: { bg: '#E8160E', color: '#fff' }, g: { bg: '#19c37d', color: '#fff' }, n: { bg: '#0B0F4A', color: '#fff' }, s: { color: '#fff', stroke: 32 }, sr: { color: '#fff', stroke: 34, ink: '#C4100C' }, sy: { color: '#FFE04A', stroke: 34, ink: '#C4100C' }, sg: { color: '#d8ff9a', stroke: 32, ink: '#14502a' } };
export const mida = s => K.AMPLE ? Math.min(150, 2100 / (s.replace(/<[^>]+>/g, '').length + 1) + 10) : Math.min(230, 1880 / (s.replace(/<[^>]+>/g, '').length + 1) + 12);
export function rets(O, W, L = [], d = 9) {
  const q = L.map(([s, w, o = {}], i) => ({ o, y: o.y ?? (K.AMPLE ? 130 : 270), t: (w == null ? 0 : typeof w === 'number' ? w : W(w, o.n || 0)) + (o.o ?? -.1), g: tag(O, s, { ...(ST[o.st || 'b']), size: o.size ?? mida(s) }), r: o.rot ?? (i % 2 ? 3 : -3) }));
  q.forEach((a, i) => { const nx = q.slice(i + 1).find(b => Math.abs(b.y - a.y) < (K.AMPLE ? 90 : 160) && (b.o.x ?? 0) === (a.o.x ?? 0)); a.f = a.o.fins != null ? (typeof a.o.fins === 'number' ? a.o.fins : W(a.o.fins)) : nx ? nx.t : 99; });
  return lt => q.forEach(a => { const k = lt - a.t, z = a.o.tremola ? S(lt * 60) * a.o.tremola : 0; a.g.set((a.o.x ?? K.W / 2) + z, a.y, lt < a.f ? prog(lt, a.t, .18) : 0, a.r + z * .2, 1 + .03 * Math.max(0, k)); });
}
const base = (l, w, name, o) => ({ l, w, name, o: o.o ?? (w ? -.12 : 0), n: o.n, gest: o.gest, tr: o.tr, flash: o.flash, punch: o.punch ?? .1, snd: o.snd });
// q: objecte o (lt,d,W,talk)=>objecte amb les opcions del Tito (+red, sk = suor)
export const tit = (l, w, name, o0) => { const o = posaLloc(name, o0); return { ...base(l, w, name, o), d2: 1, build({ O, T: W, d, talk }) {
  const sc = buit(), bg = o.lloc ? lloc(O, ...[].concat(o.lloc)) : o.fons ? o.fons(O, W, d) : K.R.v2 ? fons2(O, ...o.bg.slice(0, 2), { sd: hash(name), tipus: o.fons2 }) : P.cartell(O, ...o.bg), pre = o.pre && o.pre(O, W, d), T = tito(O, 900, true), post = o.post && o.post(O, W, d, T), sw = o.suat && suat(O), r = rets(O, W, o.txt, d), alt = K.R.v2 && /^(cap|temples|orelles|galtes|festa)$/.test([].concat(o.gest || '')[0]?.[1] ? (Array.isArray(o.gest) ? o.gest.map(g => g[0]).find(g => /^(cap|temples|orelles|galtes|festa)$/.test(g)) || '' : o.gest) : '');
  return { sc, up(lt) { bg.tick(lt * (bg.cam ? 1 : o.vel ?? 2)); pre && pre(lt); const q = { x: K.W / 2, y: K.AMPLE ? 1150 : 2010, s: K.AMPLE ? .84 : 1.32, mood: 'ok', ...o.base, ...(typeof o.q === 'function' ? o.q(lt, d, W, talk) : o.q) }; if (alt && q.s > 1.06) { q.s = 1.04 + .015 * Math.min(1.5, lt); q.y = 1965 + (q.y - 1965) * .2; } if (o.zoom) { q.s += o.zoom * lt / d; q.y += o.zoom * lt / d * 420; } if (q.talk === true) q.talk = talk(lt); T.set(lt, q); if (q.red != null) vermell(T, q.red); post && post(lt, q); sw && sw(lt, q.sk ?? 1, SUOR); r(lt); } }; } }; };
export const graf = (l, w, name, o) => ({ ...base(l, w, name, o), d2: 1, build({ O, T: W, d, talk }) {
  const sc = buit(), v2 = K.R.v2 && !o.fons, bg = o.fons ? o.fons(O, W, d) : v2 ? fons2(O, ...o.bg.slice(0, 2), { sd: hash(name), tipus: o.fons2 }) : P.cartell(O, ...o.bg), v = P.svg(O, typeof o.svg === 'function' ? o.svg(W, d) : o.svg || ''), up = o.up && o.up(v, W, d, O), r = rets(O, W, o.txt, d); if (v2) { bg.vel = 1; if (o.vol !== 0) v.style.filter = 'url(#vol)'; }
  return { sc, up(lt) { bg.tick(lt * (v2 ? 1 : o.vel ?? 1.5)); if (v2 && o.cam !== 0) cam25(v, bg, lt, o.cam ?? 1, o.z ?? 1.03); up && up(lt); r(lt); } }; } });
export const tres = (l, w, name, o) => ({ ...base(l, w, name, o), build({ O, T: W, d, talk }) {
  const sc = mk({ soft: o.soft ?? true, bg: o.bg, light: o.light || 'cos', cam: o.cam || [0, 0, 8], fov: o.fov ?? 40, fog: o.fog && [new THREE.Color(o.bg[1]), ...o.fog] }); if (o.llum !== 0) { const p = new THREE.PointLight(0xfff6ee, o.llum ?? 22, 16); p.position.set(2, 3, 5); sc.add(p); }
  const up = o.fes(sc, O, W, d), r = rets(O, W, o.txt, d); return { sc, up(lt) { up(lt); r(lt); } }; } });
// ajudes SVG
export const tf = (e, x, y, s = 1, r = 0) => e.setAttribute('transform', `translate(${x},${y}) rotate(${r}) scale(${Math.max(.001, s)})`);
export const surt = (lt, t, k = .22) => Math.max(.001, back(cl((lt - t) / k)));
export const traca = (e, k) => { if (!e._n) { e.setAttribute('pathLength', 1); e._n = 1; e.style.strokeDasharray = '1 2'; } e.style.strokeDashoffset = 1 - cl(k); e.style.opacity = k > .002 ? 1 : 0; };
export const ma2d = (m, s = 6) => `<g transform="scale(${s})">${MANS[m]}</g>`;
// Braç del Tito en píxels, per agafar objectes: `${bras('b')} objecte ${maPx('b')}` i a cada fotograma posaBras(v,'b',x,y,rot,{costat,colze:[x,y],T:{x,y,s}}). (x,y)=canell.
export const bras = id => `<g id="br_${id}" fill="none" stroke-linecap="round" stroke-linejoin="round"><path class="b1" stroke="#B9704A" stroke-width="137"/><path class="b2" stroke="#EBAA80" stroke-width="113"/><path class="b3" stroke="#C81E4F" stroke-width="205" stroke-opacity=".85"/><path class="b4" stroke="#FF3B6B" stroke-width="181"/></g>`;
export const maPx = (id, m = 'puny') => `<g id="ma_${id}">${MANS[m]}</g>`;
export const posaBras = (v, id, x, y, r = 0, o = {}) => { const c = o.costat ?? 1, T = o.T || {}, k = (T.s ?? 1.32) * 2.25, X = (T.x ?? 540) + c * 112 * k, Y = (T.y ?? 2010) - 122 * k, [ex, ey] = o.colze || [X + c * 100, Math.min(Y + 320, y + 640)], a = `M${X} ${Y} L${ex} ${ey} L${x} ${y}`, m = `M${X} ${Y} L${lerp(X, ex, .42)} ${lerp(Y, ey, .42)}`, g = v.q('#br_' + id); g.querySelector('.b1').setAttribute('d', a); g.querySelector('.b2').setAttribute('d', a); g.querySelector('.b3').setAttribute('d', m); g.querySelector('.b4').setAttribute('d', m); const h = v.q('#ma_' + id); if (h) h.setAttribute('transform', `translate(${x},${y}) rotate(${r}) scale(${c * 3.33 * (o.e ?? 1)},${3.33 * (o.e ?? 1)})`); };
export const nuvol = (c = '#9fdc4a', b = '#5f9a1e') => `<path d="M-120 60 C-190 60 -200 -30 -130 -40 C-130 -110 -40 -130 -10 -80 C30 -130 120 -110 120 -40 C190 -40 190 60 120 60Z" fill="${c}" stroke="${b}" stroke-width="12" stroke-linejoin="round"/><path d="M-90 -20 C-80 -60 -50 -76 -24 -66" stroke="#fff" stroke-opacity=".7" stroke-width="13" fill="none" stroke-linecap="round"/>`;
export const microbi = (c = '#7ed321', b = '#3f7d10') => `<g stroke="${b}" stroke-width="11" stroke-linecap="round">${[...Array(9)].map((_, i) => { const a = i * 6.283 / 9; return `<path d="M${Co(a) * 60} ${S(a) * 60} L${Co(a) * 92} ${S(a) * 92}"/>`; }).join('')}</g><circle r="64" fill="${c}" stroke="${b}" stroke-width="10"/><circle cx="-20" cy="-16" r="15" fill="${b}" opacity=".5"/><circle cx="24" cy="14" r="11" fill="${b}" opacity=".5"/><path d="M-38 -30 C-30 -44 -14 -50 0 -48" stroke="#fff" stroke-width="10" stroke-linecap="round" fill="none" opacity=".8"/>`;
export const bacil = (c = '#7ed321', b = '#3f7d10') => `<g stroke="${b}" stroke-width="9" stroke-linecap="round">${[-60, -20, 20, 60].map(x => `<path d="M${x} -40 l-8 -26 M${x} 40 l8 26"/>`).join('')}</g><rect x="-100" y="-44" width="200" height="88" rx="44" fill="${c}" stroke="${b}" stroke-width="10"/><path d="M-66 -18 H20" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".7"/>`;
export const llamp2d = '<path d="M30 -150 L-70 20 H-6 L-34 150 L76 -36 H8Z" fill="#FFD60A" stroke="#0B0F4A" stroke-width="13" stroke-linejoin="round"/>';
export const globusVidre = (r = .1, col = 0xe8fbff) => K.mesh(K.G.sph(r, 24, 18), new THREE.MeshPhysicalMaterial({ color: col, transparent: true, opacity: .62, roughness: .04, clearcoat: 1, envMap: K.R.env, envMapIntensity: 1.5 }));
export const zzz = (x = 800, y = 640) => O => { const v = P.svg(O, [0, 1, 2].map(() => '<text class="zz" font-family="Brico" font-weight="800" font-size="130" fill="#fff">Z</text>').join('')); return lt => v.qa('.zz').forEach((e, i) => { const u = (lt * .5 + i / 3) % 1; tf(e, x + 130 * u + 16 * S(u * 9), y - 330 * u, .4 + .7 * u, 12 * S(u * 7)); e.setAttribute('opacity', S(u * Math.PI)); }); };
export const ones = (y, col = '#1a8ae0', op = .55) => `<path d="M-60 ${y} C120 ${y - 50} 260 ${y + 50} 440 ${y} C620 ${y - 50} 760 ${y + 50} 940 ${y} C1060 ${y - 34} 1100 ${y} 1140 ${y} V${y + 2200} H-60Z" fill="${col}" opacity="${op}"/><path d="M-60 ${y} C120 ${y - 50} 260 ${y + 50} 440 ${y} C620 ${y - 50} 760 ${y + 50} 940 ${y} C1060 ${y - 34} 1100 ${y} 1140 ${y}" stroke="#dff6ff" stroke-width="16" fill="none"/>`;

// punt de la pantalla d'una coordenada de l'SVG del bust (400×600: ulls y 218, nas 282, boca 318, barbeta 370, galtes x 135/265 y 290, orelles x 95/305 y 250)
export const cp = (s, y, x = 540) => (ux, uy) => [x + (ux - 200) * 2.25 * s, y - (600 - uy) * 2.25 * s];
