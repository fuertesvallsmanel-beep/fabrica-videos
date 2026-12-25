// Miniatures del llarg 007 (un pla = una variant). Es fotografien amb motor3d/mini.py
import * as K from '../kit.js';
import * as P from '../props.js';
import { esc, cap, N, st } from './cama_peces.js';
import { titoE, mig, blau, CASC, BLAU, PIZZA, terra3, estels, solL, helix, posaA } from './gemelos_peces.js';
const S = Math.sin, Co = Math.cos, { rnd } = K;
const vora = 'drop-shadow(7px 0 0 #fff) drop-shadow(-7px 0 0 #fff) drop-shadow(0 -7px 0 #fff) drop-shadow(0 18px 30px rgba(0,0,0,.45))';
const txt = (O, t, x, y, s, c = '#fff', r = 0, ink = N) => { const v = K.tag(O, t, { size: s, color: c, stroke: s * .2, ink }); v.set(x, y, 1, r); return v; };
const espai = O => P.svg(O, `<rect width="1920" height="1080" fill="#0b1250"/>${[...Array(90)].map((_, i) => `<circle cx="${1000 * rnd(i, 1)}" cy="${1080 * rnd(i, 2)}" r="${2 + 6 * rnd(i, 3)}" fill="#fff" opacity="${.5 + .5 * rnd(i, 4)}"/>`).join('')}<circle cx="60" cy="1120" r="500" fill="#7fd6ff" opacity=".25"/><circle cx="60" cy="1120" r="455" fill="#2a8ee6"/><path d="M-60 760 C40 690 120 760 220 730 C330 740 300 860 210 880 C120 920 60 860 -20 890 C-120 900 -130 800 -60 760Z M300 900 C360 880 420 930 440 1000 C400 1060 330 1040 300 1000Z" fill="#5cbf6a"/><path d="M-100 980 C40 940 160 1000 420 950" stroke="#fff" stroke-width="34" fill="none" stroke-linecap="round" opacity=".7"/>`);
const llar = O => P.svg(O, `<rect width="1920" height="1080" fill="#ff9a2e"/>${[...Array(40)].map((_, i) => `<path d="M1440 560 L${1440 + 1600 * Co(i * .157)} ${560 + 1600 * S(i * .157)} L${1440 + 1600 * Co(i * .157 + .078)} ${560 + 1600 * S(i * .157 + .078)}Z" fill="#ffb84a"/>`).join('')}`);
const parts = (O, f) => { const m = mig(O); espai(m.a); llar(m.b); const a = titoE(m.a), b = K.tito(m.b, 900, true); a.el.style.filter = b.el.style.filter = vora; f(O, m); return { m, a, b }; };
export const shots = [
  // A · les dues cares: 340 dies | a casa
  esc(0, null, 'A', { punch: 0, fes(O) { const { m, a, b } = parts(O, () => { txt(O, '340 DÍAS', 470, 150, 215, '#FFE04A', -4); txt(O, 'EN CASA', 1480, 150, 215, '#fff', 4, '#C4100C'); }); return lt => { m.set(960, 70); a.set(lt, { x: 500, y: 1330, s: .98, sx: 1.12, mood: 'shock', wide: 1.5, gaze: [8, 0], blush: 1, g: null }); b.set(lt, { x: 1450, y: 1330, s: .98, mood: 'happy', gaze: [-8, 0], g: null }); }; } }),
  // B · la pregunta
  esc(0, 'b', 'B', { punch: 0, fes(O) { const { m, a, b } = parts(O, () => { }); const v = P.svg(O, `<g transform="translate(960,560) scale(1.25)"><path d="M0 -130 L-120 -10 H-50 V130 H50 V-10 H120Z" transform="rotate(-90)" fill="#E8160E" stroke="#fff" stroke-width="20" stroke-linejoin="round"/></g>`); v.style.filter = 'drop-shadow(0 12px 10px rgba(0,0,0,.4))'; txt(O, '¿MÁS JOVEN?', 960, 150, 250, '#FFE04A', -2); return lt => { m.set(960, 70); a.set(lt, { x: 450, y: 1350, s: .96, mood: 'shock', wide: 1.6, gaze: [8, -2], g: null }); b.set(lt, { x: 1480, y: 1350, s: .96, mood: 'angry', gaze: [-9, 0], g: null }); }; } }),
  // C · una sola cara partida per la meitat
  esc(0, 'c', 'C', { punch: 0, fes(O) { const m = mig(O); espai(m.a); llar(m.b); const a = titoE(m.a), b = K.tito(m.b, 900, true); a.el.style.filter = b.el.style.filter = vora; txt(O, 'ESPACIO', 330, 170, 190, '#FFE04A', -5); txt(O, 'TIERRA', 1610, 170, 190, '#fff', 5, '#C4100C'); return lt => { m.set(960, 0); const q = { x: 963, y: 1420, s: 1.12, mood: 'shock', wide: 1.4, g: null }; a.set(0, { ...q, blush: 1 }); b.set(0, q); }; } }),
  esc(0, 'd', 'D', { punch: 0, fes(O) { cap(O, 'background:#fff'); return () => { }; } }),
];
export const hud = 0, sfx = [];
