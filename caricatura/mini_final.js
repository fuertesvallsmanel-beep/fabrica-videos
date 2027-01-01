// Miniatura del 007, versió millorada de l'A (1/01/2027)
import * as K from './caric.js';
const { g, p, dins, txt, marc, cer, rnd } = K; export const INI = 0, FI = 2;
const EE = { tee: '#2f7bff', teeo: '#1f57c9', guants: 0, placa: 0 };
const DEF = `<defs><filter id="st" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="12" result="a"/><feFlood flood-color="#fff"/><feComposite in2="a" operator="in" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter><radialGradient id="esp" cx=".62" cy=".36" r=".62"><stop offset="0" stop-color="#ff3d7f"/><stop offset=".38" stop-color="#8a1fb0"/><stop offset=".75" stop-color="#2a1278"/><stop offset="1" stop-color="#0b0630"/></radialGradient><linearGradient id="cel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e9dff"/><stop offset="1" stop-color="#8fe0ff"/></linearGradient></defs>`;
const st = s => `<g filter="url(#st)">${s}</g>`;
const estels = [...Array(60)].map((_, i) => p(cer(780 + rnd(i, 1) * 1160, rnd(i, 2) * 1100, 3 + 7 * rnd(i, 3) ** 2), '#fff', 0)).join('');
const gota = (x, y, r, a) => g(p('M0 -34C16 -8 24 4 24 16A24 24 0 0 1 -24 16C-24 4 -16 -8 0 -34Z', '#7fdcff', 12), x, y, a, r);
const v = fletxa => p('M-100 -100H2100V1200H-100Z', 'url(#cel)', 0) + p('M-100 900C200 850 500 930 900 880V1200H-100Z', '#4fce5e', 18)
  + g(K.tito({ ...EE, mini: 1, px: .55, py: 0, ces: [14, 14], b: { t: 'parla', riu: 1, o: .8, w: 84 }, E: [-196, 196, -20], D: [196, 196, 20] }), 350, 560, 0, 1.06)
  + dins('M800 -100H2100V1200H700Z', p('M600 -100H2100V1200H600Z', 'url(#esp)', 0) + estels + st(g(K.tito({ ...EE, pe: '#ff806c', peo: '#cf4a3e', mini: 1, ocell: 1, gros: 1.9, ulls: 1.34, pr: .12, px: -.25, py: .1, ces: [24, 32], ce: [-26, -26], b: { t: 'dents', o: 1, w: 92 }, E: [-250, -40, 60], D: [250, -40, -60], peus: [[-78, 400], [78, 400]] }), 1470, 572, 5, 1.12)) + gota(1130, 170, 1.5, -40) + gota(1815, 150, 1.5, 40)
  + (fletxa ? `<g filter="url(#st)">${p('M1870 690Q1840 850 1680 880', 'none', 66) + p('M1752 806L1655 884L1766 940', 'none', 66) + p('M1870 690Q1840 850 1680 880', 'none', 40, '#ffe100') + p('M1752 806L1655 884L1766 940', 'none', 40, '#ffe100')}</g>` : ''))
  + p('M800 -100L700 1200', 'none', 30, '#fff') + txt('TIERRA', 350, 1000, 150, '#fff', -2, 1, .2) + txt('ESPACIO', 1010, 1000, 138, '#ffe100', -2, 1, .2);
export const quadre = t => { K.reinicia(); return marc(DEF + v(Math.floor(t) % 2), {}); };
