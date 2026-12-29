// Prova del cos del Tito (29/12): esquerra, com ara; dreta, proposta. No toca el motor.
import * as K from './caric.js'; import * as X from './espai.js'; const { g, p, dins, cer, peca, tub, txt, marc, mix, corba, PELL, PELLO, TEE, TEEO, INK, LW } = K;
export const INI = 0, FI = 1;
const f = x => (+x).toFixed(1);
const bamba = (x, y, m, r, c, co) => g(peca('M-46 -44C-46 -66 -6 -70 6 -52C24 -36 74 -34 84 -8C90 8 86 14 78 14H-46C-58 14 -56 -18 -46 -44Z', c, co, 8, -8) + peca('M-56 8H90Q94 34 78 36H-46Q-60 34 -56 8Z', '#fff', '#d5def2', 0, -8) + p('M2 -44L18 -30M20 -36L34 -22', 'none', 9, '#fff'), x, y, r, m, 1);
// cama: maluc → genoll → turmell. mitjó amb ratlla
const cama = (X, F, k, c) => { const [x, y, r = 0] = F, Y = 214, mx = (X + x) / 2 + k, my = (Y + y) / 2, d = `M${X} ${Y}Q${f(mx)} ${f(my)} ${x} ${y - 30}`, a = Math.atan2(y - 30 - my, x - mx), sx = x - 46 * Math.cos(a), sy = y - 30 - 46 * Math.sin(a); return p(d, 'none', 42 + 2 * LW) + p(d, 'none', 42, PELL) + p(`M${f(sx)} ${f(sy)}L${x} ${y - 18}`, 'none', 50 + 2 * LW) + p(`M${f(sx)} ${f(sy)}L${x} ${y - 18}`, 'none', 50, '#fff') + p(`M${f(sx + 8 * Math.cos(a) - 22 * Math.sin(a))} ${f(sy + 8 * Math.sin(a) + 22 * Math.cos(a))}L${f(sx + 8 * Math.cos(a) + 22 * Math.sin(a))} ${f(sy + 8 * Math.sin(a) - 22 * Math.cos(a))}`, 'none', 11, c); };
const brac = (m, H, c, co, mn, r) => K.brac(m * 92, 34, H[0], H[1], H[2], mn, r, 1, { pell: 1, tee: c, k: .72 });
export function cos2(q) { const c = q.tee || TEE, co = q.teeo || TEEO, F = q.peus || [[-62, 412], [62, 412]], ge = q.genoll || [-8, 8], incl = q.incl || 0; let s = '';
  s += cama(-50, F[0], ge[0], c) + bamba(F[0][0], F[0][1] - 14, -1, F[0][2] || 0, c, co) + cama(50, F[1], ge[1], c) + bamba(F[1][0], F[1][1] - 14, 1, F[1][2] || 0, c, co);
  s += peca('M-100 168H100C108 210 108 238 104 262Q60 276 12 262L0 232L-12 262Q-60 276 -104 262C-108 238 -108 210 -100 168Z', '#2b3a67', '#1f2b50', 10, -10);
  s += peca('M-40 -90V-6C-30 24 30 24 40 -6V-90Z', PELL, null, 0, 0, LW, p('M-50 -70C-20 -20 40 -30 50 -80V-110H-50Z', PELLO, 0));
  s += peca('M-46 -26C-86 -20 -104 8 -106 60C-108 110 -112 150 -108 192Q0 216 108 192C112 150 108 110 106 60C104 8 86 -20 46 -26C30 14 -30 14 -46 -26Z', c, co, 18, -8) + p('M-46 -26C-30 14 30 14 46 -26', 'none', 20) + p('M-46 -26C-30 14 30 14 46 -26', 'none', 8, mix(c, '#ffffff', .45));
  s += tub('M-56 -18L0 92L56 -18', 10, '#ffd02b', 7) + peca('M-28 86H28V134H-28Z', '#fff', null, 0, 0, 9, p('M-40 80H40V100H-40Z', '#3167ff', 0));
  const cap = dins('M-700 -900H700V-74H126C94 -34 54 -14 0 -14C-54 -14 -94 -34 -126 -74H-700Z', K.tito({ mini: 1, placa: 0, ...q, E: null, D: null, peus: undefined, incl: 0 }));
  s += brac(-1, q.E, c, co, q.E[3] || 'puny', q.E[4] || 0) + cap + brac(1, q.D, c, co, q.D[3] || 'puny', q.D[4] || 0); return g(s, 0, 0, incl, 1, 1, 0, 370); }
const L = (c, w, d = 0) => ({ t: 'linia', c, w, d }), E = { tee: '#2f7bff', teeo: '#1f57c9', guants: 0 };
const P = [ // tres poses: quiet, saluda, corre
  { q: { guants: 0, lid: .3, ce: [-4, -10], ces: [6, 18], b: L(16, 62, -8) }, a: { E: [-190, 130, 40], D: [190, 130, -40] }, b: { E: [-158, 150, 22], D: [158, 150, -22] } },
  { q: { ...E, ulls: 1.06, ces: [12, 12], ce: [-6, -6], b: { t: 'parla', riu: 1, o: .6, w: 64 } }, a: { E: [-190, 130, 40], D: [230, -110, 50, 'oberta', 10] }, b: { E: [-150, 160, 20], D: [226, -120, 46, 'oberta', 10], incl: -3, peus: [[-70, 412], [80, 412]] } },
  { q: { ...E, lid: .15, ces: [-4, -4], ce: [12, 12], b: { t: 'dents', o: .4, w: 54 } }, a: { E: [-200, 20, 60], D: [190, 60, -60], peus: [[-170, 300], [120, 372]], genoll: [40, 40], incl: 6 }, b: { E: [-176, 96, 62], D: [170, 20, -66], peus: [[-196, 300, 58], [132, 404, -14]], genoll: [70, 40], incl: 9 } }];
export const quadre = () => { K.reinicia(); let s = p('M-100 -100H960V1200H-100Z', '#dfe6f5', 0) + p('M960 -100H2100V1200H960Z', '#ffe39a', 0) + p('M960 -100V1200', 'none', 14); P.forEach((o, i) => { const x = [160, 450, 770][i]; s += g(K.tito({ mini: 1, ...o.q, ...o.a }), x, 700, 0, .56) + g(cos2({ ...o.q, ...o.b }), x + 975 - (i === 2 ? 20 : 0), 680, 0, .56); }); return marc(s + txt('ARA', 480, 120, 110, '#fff', 0, 1) + txt('PROPOSTA', 1440, 120, 110, '#ffd60a', 0, 1), {}); };
