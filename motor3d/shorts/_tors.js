import * as K from '../kit.js';
import * as P from '../props.js';
import { buit, ORG, pinces2d } from '../peces2d.js';
import { torsObert } from '../peces21.js';
export const estil = 2, volSvg = 1, escala = .75;
export const shots = [
  { l: 0, name: 'a', build({ O }) { const sc = buit(), bg = P.cartell(O, '#FF7A1A', '#ff8b2b'), T = K.tito(O, 560), tb = torsObert(T, ORG), v = P.svg(O, `<g id="p">${pinces2d}</g>`); return { sc, up(lt) { bg.tick(lt); T.set(lt, { x: 540, y: 1960, s: 1.42, mood: 'shock', air: 1, pose: { y: 0, bF: 1, bB: -1, hF: [-74, 60], hB: [74, 60] } }); v.q('#p').setAttribute('transform', 'translate(620,1200) rotate(20)'); } }; } },
];
export const sfx = [];
