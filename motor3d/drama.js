// Peces dels Shorts «petit drama» (26/12/2026): el Tito i l'àvia parlen i actuen. Subtítols: narrador blanc, Tito blau cel, àvia lila.
import * as K from './kit.js'; import * as P from './props.js';
import { tit, graf, tf, surt, bras, maPx, posaBras } from './facil.js';
import { GENT, mouGent } from './peces21.js'; import { lloc } from './llocs.js';
const { cl, eo, eio, back, lerp } = K, S = Math.sin, Co = Math.cos;
export const N = '#0B0F4A', SK = '#EBAA80', SD = '#A9653F', SO = '#C98058', SL = '#F7C9A6', AK = '#D6925F', AD = '#9A5B32';
export const st = (w, c = N) => `stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
export const fonsSvg = dins => O => { const v = P.svg(O, dins); return { tick() { }, v }; };
export const tenyeix = (v, a, b, c) => v.querySelectorAll('*').forEach(e => ['fill', 'stroke'].forEach(k => { if (e.closest('.blush,.badge')) return; const q = (e.getAttribute(k) || '').toLowerCase(), M = { '#ff3b6b': a, '#c81e4f': b, '#ff6e8f': c }; if (M[q]) e.setAttribute(k, M[q]); }));
const pellAvia = v => v.querySelectorAll('[id^=br_] *,[id^=ma_] *').forEach(e => ['fill', 'stroke'].forEach(k => { const q = (e.getAttribute(k) || '').toLowerCase(), M = { '#ebaa80': AK, '#b9704a': AD, '#a9653f': AD, '#f7c9a6': '#E8B48A', '#c98058': '#B0703F' }; if (M[q]) e.setAttribute(k, M[q]); }));
export const ROBA = { verd: ['#1f8f5a', '#13663f', '#4fbf86'], pijama: ['#5a7bd8', '#3b57a8', '#8aa5ee'], taronja: ['#f08a24', '#b85f0c', '#ffb163'], lila: ['#7a4fb0', '#54307f', '#9a74cc'] };
export const zoom = (v, z, x = 540, y = 960) => (v._zz ??= v.q('svg')).setAttribute('viewBox', `${x - 540 / z} ${y - 960 / z} ${1080 / z} ${1920 / z}`);
const mans = (v, L, T, lt, d) => L.forEach(m => { const [x, y, r = 0] = m.at(lt, d); posaBras(v, m.id, x, y, r, { T, colze: typeof m.colze === 'function' ? m.colze(lt, d) : m.colze, costat: m.costat ?? 1 }); });
// Tito amb roba pròpia i mans que agafen coses. mans: [{id, m:'pinca', at:(lt,d)=>[x,y,r], colze, costat}] · dins = SVG entre braços i mans · mou(v,lt,d,W)
export const titoD = (l, w, n, o) => { const T = { x: 540, y: 2010, s: 1.26, ...o.T }; return tit(l, w, n, { cam: 0, punch: o.punch ?? .06, ...o, base: 0, q: (lt, d, W, talk) => ({ ...T, mood: 'ok', talk: true, ...(typeof o.q === 'function' ? o.q(lt, d, W, talk) : o.q) }), post(O, W, d, A) { if (o.roba) tenyeix(A.svg, ...ROBA[o.roba]); const M = o.mans || [], v = P.svg(O, `${M.map(m => bras(m.id)).join('')}${o.dins || ''}${M.map(m => maPx(m.id, m.m)).join('')}${o.davant || ''}`); if (o.roba) tenyeix(v, ...ROBA[o.roba]); return lt => { mans(v, M, T, lt, d); o.mou && o.mou(v, lt, d, W); }; } }); };
// l'àvia (serrell gris, monyo, ulleres, jersei lila)
export const AVIA = (cls = 'gent', extra = {}) => GENT({ pell: 'mitja', cabell: 'monyo', color: '#d3d8e2', ulleres: 1, roba: '#7a4fb0', cls, ...extra });
export const avia = (l, w, n, o) => { const T = { x: 560, y: 1990, s: 1.29, ...o.T }; return graf(l, w, n, { cam: 0, punch: o.punch ?? .06, ...o, fons: o.fons || (O => lloc(O, ...[].concat(o.lloc || 'cuina'))), svg: `${o.darrere || ''}<g id="ab">${AVIA()}</g>${(o.mans || []).map(m => bras(m.id)).join('')}${o.dins || ''}${(o.mans || []).map(m => maPx(m.id, m.m)).join('')}${o.davant || ''}`, up(v, W, d, O, talk) { tenyeix(v, ...ROBA.lila); pellAvia(v); return lt => { const q = typeof o.q === 'function' ? o.q(lt, d, W) : o.q || {}; mouGent(v, lt, { mood: 'angry', ...q, talk: q.talk ?? (talk(lt) > .08 ? talk(lt) : 0) }); tf(v.q('#ab'), T.x + (q.dx || 0), T.y + (q.dy || 0), T.s * 2.25, (q.rot || 0) + 1.2 * S(lt * 5)); mans(v, o.mans || [], T, lt, d); o.mou && o.mou(v, lt, d, W); }; } }); };
// marca de «malament» i «bé» que piquen
export const CREU = id => `<g id="${id}"><circle r="150" fill="#E8160E" ${st(18, '#fff')}/><path d="M-62 -62 L62 62 M62 -62 L-62 62" ${st(42, '#fff')}/></g>`;
export const OK = id => `<g id="${id}"><circle r="150" fill="#19c37d" ${st(18, '#fff')}/><path d="M-70 4 L-18 58 L76 -52" fill="none" ${st(42, '#fff')}/></g>`;
export const pica = (v, id, x, y, lt, t, s = 1, r = 0) => tf(v.q('#' + id), x, y, lt < t ? 0 : s * (1 + .9 * Math.exp(-(lt - t) * 14)), r);
export const GOTA = (c = '#d9202e', b = '#7a0c18') => `<path d="M0 -46 C30 -8 34 12 26 28 C14 48 -14 48 -26 28 C-34 12 -30 -8 0 -46Z" fill="${c}" stroke="${b}" stroke-width="7"/><path d="M-12 14 q2 14 14 18" ${st(6, '#fff')} fill="none" opacity=".7"/>`;
export const METGE = `<g id="metge"><rect x="-330" y="-190" width="660" height="380" rx="46" fill="#fff" ${st(18)}/><rect x="-290" y="-150" width="220" height="300" rx="30" fill="#E8160E"/><path d="M-180 -92 V92 M-272 0 H-88" ${st(58, '#fff')}/><text x="140" y="46" font-family="Brico" font-weight="800" font-size="128" text-anchor="middle" fill="${N}">AL</text><text x="140" y="46" /></g>`;
export { tit, graf, tf, surt, bras, maPx, posaBras, lloc, GENT, mouGent, K, P };
