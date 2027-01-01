// «Un cocinero comió arroz de 3 días» — llarg 010. Plans a arros_a.js (0–3), arros_b.js (4–7), arros_c.js (8–10)
import * as K from './caric.js'; import { PL, R, SEQ } from './arros_base.js'; import './arros_a.js';
for (const m of ['b', 'c']) { try { await import(`./arros_${m}.js`); } catch (e) { if (!/Failed to fetch|404/.test(e.message)) throw e; } }
export const INI = 0, FI = SEQ.dur; PL.sort((a, b) => a.t - b.t); PL.forEach((l, i) => l.d = (PL[i + 1]?.t ?? FI) - l.t);
export const PLANS = PL.map(l => [l.n, +l.t.toFixed(2), +l.d.toFixed(2), l.l]);
export const quadre = t => { K.reinicia(); R.T = t; let q = PL[0]; for (const l of PL) if (t >= l.t - 1e-6) q = l; const e = t - q.t; return q.f(e, q.d, K.cl(e / q.d)); };
