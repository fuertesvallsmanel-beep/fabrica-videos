// Miniatures del 007 (t=0 A dos bessons · 1 B una cara partida · 2 C cara partida, sense rètol dret). 1920×1080 → es redueix a 1280×720
import * as K from './caric.js'; import * as X from './espai.js'; const { g, p, dins, txt, marc, cer, peca, S, C, PI } = K;
export const INI = 0, FI = 4; const EE = { tee: '#2f7bff', teeo: '#1f57c9', guants: 0 }, L = (c, w, d = 0) => ({ t: 'linia', c, w, d });
const tall = (a, b, x0, x1) => dins(`M-100 -100H${x0}L${x1} 1200H-100Z`, a) + dins(`M${x0} -100H2100V1200H${x1}Z`, b) + p(`M${x0} -100L${x1} 1200`, 'none', 50) + p(`M${x0} -100L${x1} 1200`, 'none', 24, '#fff');
const taronja = p('M-100 -100H2100V1200H-100Z', '#ffb02e', 0) + p([...Array(16)].map((_, i) => `M${-40 + i * 130} -100V1200`).join(''), 'none', 50, '#ffa31a');
const RIU = { guants: 0, gros: .35, lid: .36, ces: [4, 16], ce: [-4, -10], b: L(16, 64, -8), placa: 0 };
const POR = { ...EE, gros: 1.25, pe: '#ffb096', pr: .13, ulls: 1.2, ces: [14, 14], ce: [-18, -18], px: 0, b: { t: 'dents', o: .5, w: 58 }, placa: 0 };
export const quadre = t => { K.reinicia(); const m = Math.floor(t);
  if (m === 0 || m === 3) { const e = X.iss(820, 330, .34, -30, 1) + g(K.tito({ ...POR, gros: 1.35, cara: p(cer(12, -246, 330, 318), 'none', 50) + p(cer(12, -246, 330, 318), '#dff4ff', 26, '#fff', 'fill-opacity=".12"') + p('M-250 -350Q-210 -450 -120 -500', 'none', 24, '#fff') + peca('M-250 34Q0 100 250 34L262 110Q0 180 -262 110Z', '#fff', '#c3cdec', 0, -14) }), 470, 1040, -4, 1.42), r = g(K.tito({ ...RIU, px: -.75, E: [-226, 10, 90, 'puny'], D: [250, 260, -40] }), 1478, 1090, 3, 1.62) + g(X.pizza(.35), 1098, 926, -14, 1.5) + g(K.ma(0, 0, 'puny', 0, K.PELL, K.PELLO), 1106, 1056, 0, 1.6);
    return marc(tall(X.cel(2, { n: 70 }) + X.terra(1, 170, 1150, 520) + e, taronja + r, 1010, 880) + (m === 3 ? txt('¿QUIÉN ES', 450, 116, 172, '#ffd60a', -3, 1, .25) + txt('MÁS JOVEN?', 1455, 112, 150, '#ffd60a', 2, 1, .25) : txt('340 DÍAS', 440, 120, 200, '#ffd60a', -4, 1, .22) + txt('EN CASA', 1470, 112, 180, '#fff', 3, 1, .27)), {}); }
  // una sola cara, partida pel mig
  const z = 1.95, cx = 960, cy = 1130; const a = X.cel(2, { n: 70 }) + X.terra(1, 60, 1150, 470) + g(K.tito({ ...POR, gros: 1.5, sua: 1, t: .35 }), cx, cy, 0, z), b = taronja + g(K.tito({ ...RIU, gros: 0, lid: .4, ulls: 1.04, px: -.3, b: L(26, 70, -10) }), cx, cy, 0, z) + g(X.pizza(.35), 1700, 900, 14, 1.7);
  return marc(tall(a, b, 985, 945) + txt('340 DÍAS', 330, 150, 190, '#ffd60a', -5, 1, .22) + (m === 1 ? txt('EN CASA', 1610, 150, 165, '#fff', 5, 1, .22) : txt('0', 1640, 170, 300, '#fff', 5, 1, .2)), {}); };
