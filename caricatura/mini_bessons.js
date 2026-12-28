// Miniatures del 007 (t=0 A, t=1 B). 1920×1080 → es redueix a 1280×720
import * as K from './caric.js'; import * as X from './espai.js'; const { g, p, dins, txt, marc, cer, peca } = K;
export const INI = 0, FI = 2; const EE = { tee: '#2f7bff', teeo: '#1f57c9', guants: 0 }, L = (c, w, d = 0) => ({ t: 'linia', c, w, d });
const tall = (a, b, x0, x1) => dins(`M-100 -100H${x0}L${x1} 1200H-100Z`, a) + dins(`M${x0} -100H2100V1200H${x1}Z`, b) + p(`M${x0} -100L${x1} 1200`, 'none', 50) + p(`M${x0} -100L${x1} 1200`, 'none', 24, '#fff');
const pecera = p(cer(0, -230, 320), 'none', 48) + p(cer(0, -230, 320), '#cfeeff', 24, '#fff', 'fill-opacity=".1"') + p('M-220 -390Q-160 -480 -60 -506', 'none', 24, '#fff');
export const quadre = t => { K.reinicia(); const A = t < 1;
  const e = g(K.tito({ ...EE, gros: 1.25, pe: '#ffb096', pr: .13, ulls: 1.2, ces: [16, 16], ce: [-18, -18], px: 0, b: { t: 'dents', o: .5, w: 58 }, placa: 0, E: [-250, 260, 40], D: [250, 260, -40], cara: A ? '' : pecera }), 500, A ? 1010 : 1060, A ? -4 : 0, A ? 1.72 : 1.45);
  const r = g(K.tito({ guants: 0, gros: .35, lid: .36, px: A ? -.75 : 0, ces: [4, 16], ce: [-4, -10], b: L(16, 64, -8), placa: 0, E: [-250, 260, 40], D: [262, 62, -90, 'puny'] }), 1400, 1010, A ? 3 : 0, A ? 1.55 : 1.45) + g(X.pizza(.35), 1400 + 262 * 1.5, 1010 + 62 * 1.5 - 90, 8, 1.55) + g(K.ma(0, 0, 'puny', 0, K.PELL, K.PELLO), 1400 + 262 * 1.55, 1010 + 62 * 1.55, 0, 1.55);
  const s = tall(X.cel(2, { n: 70 }) + X.terra(1, 170, 1150, 520) + e, p('M-100 -100H2100V1200H-100Z', '#ffb02e', 0) + p([...Array(12)].map((_, i) => `M${900 + i * 130} -100V1200`).join(''), 'none', 50, '#ffa31a') + r, 1010, 880);
  return marc(s + (A ? txt('340 DÍAS', 470, 130, 210, '#ffd60a', -4, 1, .22) + txt('EN CASA', 1460, 130, 190, '#fff', 3, 1, .22) : txt('¿QUIÉN ES MÁS JOVEN?', 960, 960, 170, '#ffd60a', -2, 1, .24)), {}); };
