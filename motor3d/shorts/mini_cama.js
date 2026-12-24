// Miniatures del llarg 006 (un pla = una variant). Es fotografien amb motor3d/mini.py
import * as K from '../kit.js';
import * as P from '../props.js';
import { esc, cap, lab, llitC, llitD, fideus, bitllet, N, st, T } from './cama_peces.js';
const S = Math.sin, Co = Math.cos, { rnd } = K;
const vora = 'drop-shadow(8px 0 0 #fff) drop-shadow(-8px 0 0 #fff) drop-shadow(0 8px 0 #fff) drop-shadow(0 -8px 0 #fff) drop-shadow(0 18px 30px rgba(0,0,0,.45))';
const txt = (O, t, x, y, s, c = '#fff', r = 0, ink = N) => { const v = K.tag(O, t, { size: s, color: c, stroke: s * .2, ink }); v.set(x, y, 1, r); return v; };
const bill = (O, pts) => { const v = P.svg(O, pts.map(([x, y, s, r]) => `<g transform="translate(${x},${y}) rotate(${r}) scale(${s})"><g transform="scale(1,2.3)">${bitllet}</g><circle r="40" fill="none" stroke="#0d4a2c" stroke-width="7"/></g>`).join('')); v.style.filter = 'drop-shadow(0 10px 8px rgba(0,0,0,.35))'; return v; };
export const shots = [
  // A · cara enorme al coixí, pluja de bitllets
  esc(0, null, 'A', { punch: 0, fes(O) { const b = llitD(O, { nit: 0 }); b.t.el.style.filter = vora; bill(O, [[180, 700, 1.25, -18], [420, 930, 1.3, 12], [150, 960, 1.25, -8], [1130, 1040, 1.3, -14], [1690, 1040, 1.35, 10], [1850, 860, 1.2, -22], [1790, 130, 1.1, 24], [760, 1010, 1.2, 6]]); txt(O, '18.000 $', 440, 270, 270, '#FFE04A', -5, '#0d4a2c'); txt(O, '¿ACEPTAS?', 420, 530, 170, '#fff', -5, '#C4100C'); return lt => b.set(lt, { z: 1.62, dx: 390, dy: 30, mood: 'shock', wide: 1.5, gaze: [-7, 0], g: null }); } }),
  // B · no es pot aguantar dret
  esc(0, 'b', 'B', { punch: 0, fes(O) { const w = cap(O, 'background:radial-gradient(75% 95% at 62% 45%,#ff8f5a,#c4181e)'), b = llitC(O, { buit: 1, manta: 0 }), t = K.tito(O, 420); t.el.style.filter = vora; txt(O, 'DÍA 30', 480, 250, 280, '#FFE04A', -5, '#7a0a10'); txt(O, 'NO PUEDE', 470, 510, 185, '#fff', -5); return lt => { b.set(lt, { x: 560, y: 830, z: .8 }); t.set(lt, { x: 1400, y: 1030, s: 1.12, rot: 6, mood: 'shock', wide: 1.6, pose: { hF: [-130, -30], hB: [130, -30], bF: 1, bB: -1, y: 0 } }); fideus(t, lt + .3, 1.5, 26); const sh = t.svg.querySelector('.shadow'); if (sh) sh.style.display = 'none'; }; } }),
  esc(0, 'd', 'D', { punch: 0, fes(O) { cap(O, 'background:#fff'); return () => { }; } }),
];
export const hud = 0, sfx = [];
