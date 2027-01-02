// làmina de la biblioteca d'òrgans (organs3.js)
import * as K from '../kit.js'; import { tres } from '../facil.js'; import * as Q from '../organs3.js'; const S = Math.sin;
export const estil = 2, volSvg = 1, escala = .75;
const B = (b, a = '#4ab8ff') => ({ bg: [a, '#123c8a'], light: 'dia', fov: 40, cam: [0, 0, 11] });
export const shots = [
  tres(0, null, 'tors0', { ...B(), fes(sc) { const t = Q.tors3(); sc.add(t); return lt => { t.set(0); sc.aim(.6, .1, 11, 0, -.1, 0); }; } }),
  tres(0, 'dos', 'tors1', { ...B(), fes(sc) { const t = Q.tors3(); sc.add(t); return lt => { t.set(1.2); sc.aim(-1, .1, 11, 0, -.1, 0); }; } }),
  tres(0, 'tres', 'panxa', { ...B(), fes(sc) { const t = Q.panxa3(), b = Q.budells3(); b.scale.setScalar(.92); b.position.z = -.75; t.add(b); sc.add(t); return lt => { b.irrita(.0, lt); sc.aim(.8, .2, 11, 0, 0, 0); }; } }),
  tres(0, 'cuatro', 'cap', { ...B(), fes(sc) { const t = Q.cap3(); sc.add(t); return lt => { sc.aim(.9, .2, 11.5, 0, 0, 0); }; } }),
  tres(0, 'cinco', 'estomac', { ...B(), fes(sc) { const t = Q.estomac3(); sc.add(t); return lt => { t.nivell(-.6, lt); sc.aim(.6, .2, 13, 0, 0, 0); }; } }),
  tres(0, 'seis', 'moc', { ...B(), fes(sc) { const t = Q.moc3(), q = [...Array(9)].map((_, i) => { const m = Q.brut3(i); t.add(m); m.position.set((i - 4) * .8, .75 + .1 * (i % 2), 1.2 - (i % 3)); return m; }); sc.add(t); return lt => { t.mou(lt); sc.aim(1.2, 1.9, 8.2, 0, -.5, 0); }; } }),
  tres(0, 'siete', 'cel', { ...B(), fes(sc) { const t = Q.cel3(); sc.add(t); return lt => { t.mou(lt); sc.aim(0, 0, 8, 0, 0, 0); }; } }),
  tres(0, 'ocho', 'parq', { ...B(), fes(sc) { const t = Q.parq3(), c = [0, 1, 2].map(i => { const a = Q.cotxe3(i ? 0x2b9bff : 0x9a5a2a, i ? 'ADENOSINA' : 'CAFEÍNA'); t.add(a); return a; }); sc.add(t); return lt => { [[0, 1], [1, .75], [2, .35]].forEach(([i, k]) => { const [x, z, r] = Q.camP(i, k); c[i].position.set(x, 0, z); c[i].rotation.y = r; }); sc.aim(0, 17, 10, 0, 0, 1.6); }; } }),
];
export const sfx = [];
