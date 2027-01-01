// caricatura/actua.js — ACTUACIÓ (1/01/2027): postures clau amb anticipació, rebot i retard del cap i els braços. Cap personatge quieto més de ~0,6 s.
import { S, C, PI, cl, lerp } from './caric.js';
export const BASE = { yaw: 0, px: 0, py: 0, hr: 0, hx: 0, hy: 0, sq: 0, incl: 0, enc: 0, lid: 0, obl: 0, pr: .25, ulls: 1, ces: [0, 0], ce: [0, 0], E: [-190, 250, 40, 'puny', 0], D: [190, 250, -40, 'puny', 0], peus: [[-64, 372], [64, 372]], dx: 0, dy: 0, sua: 0, b: { t: 'linia' } };
// agafa impuls (se'n va una mica enrere), passa de llarg i torna
export const salta = (u, k = 1.9) => { u = cl(u); const c = k * 1.3; return u < .5 ? ((2 * u) ** 2 * ((c + 1) * 2 * u - c)) / 2 : ((2 * u - 2) ** 2 * ((c + 1) * (2 * u - 2) + c) + 2) / 2; };
const mescla = (a, b, u) => { if (typeof b === 'number') return lerp(a ?? 0, b, u); if (Array.isArray(b)) return b.map((v, i) => mescla(a?.[i], v, u)); return u > .45 ? b : a ?? b; };
// K = [[t, {canvis}, durada?], …]: cada postura hereta l'anterior
export function postura(t, K, lag = 0) { let q = { ...BASE, ...K[0][1] }; const r = { ...q }; for (const k in q) { const T = t - (k === 'hr' || k === 'hx' || k === 'yaw' ? .05 : k === 'E' || k === 'D' ? .035 : 0) - lag; let v = q[k]; for (let i = 1; i < K.length; i++) { const [t0, P, d = .3] = K[i]; if (!(k in P) || T < t0) continue; v = mescla(v, P[k], k === 'b' ? (T > t0 + .06 ? 1 : 0) : k === 'px' || k === 'py' ? cl((T - t0) / .09) : salta((T - t0) / d)); } r[k] = v; }
  for (const [, P] of K) for (const k in P) if (!(k in r)) r[k] = P[k]; return r; }
// vida: respira, balanceja, parpelleja, i si parla mou el cap i les mans
export function vida(t, q, o = {}) { const s = o.s || 0, n = o.n ?? 1, r = { ...q }; r.resp = .014 * S(t * 3.3 + s) * n; r.hr = q.hr + 1.6 * S(t * 2.3 + s) * n; r.incl = q.incl + .9 * S(t * 1.7 + s * 2) * n; const B = (t + s * 1.37) % 2.3; if (B < .14 && q.lid < .6) r.lid = Math.max(q.lid, S(B / .14 * PI));
  const a = [q.E, q.D].map((e, i) => { const z = [...e]; z[0] += 5 * S(t * 2.9 + i * 2 + s); z[1] += 7 * S(t * 3.3 + i + s); return z; }); r.E = a[0]; r.D = a[1];
  if (o.parla) { const v = Math.abs(S(t * 15)) * (.55 + .45 * S(t * 5.3)); r.b = { t: o.crit ? 'crit' : 'parla', o: .15 + .85 * v, w: o.w || 58 }; r.hy = q.hy - 12 * v; r.sq = q.sq - .045 * v; r.hr += 3.2 * S(t * 7.5); r.ces = q.ces.map(c => c + 9 * v); r.D[1] -= 26 * v; r.D[0] += 12 * S(t * 7.5); } return r; }
// caminar / córrer: fase f (voltes). llarg = gambada
export function camina(f, q, o = {}) { const { dir = 1, llarg = 92, alt = 74, bot = 26, br = 110 } = o, a = f * 2 * PI, r = { ...q }; r.peus = [0, 1].map(i => { const b = a + i * PI; return [dir * llarg * C(b), 372 - Math.max(0, S(b)) * alt]; }); r.gp = [0, 1].map(i => -dir * 22 * Math.max(0, S(a + i * PI))); r.dy = q.dy - bot * Math.abs(S(a)); r.sq = q.sq + .05 * Math.cos(2 * a); r.incl = q.incl + dir * 5; r.hr = q.hr + 4 * S(2 * a - .6);
  r.E = [-150 + dir * br * S(a), 210 - 40 * Math.abs(S(a)), 50, q.E[3], 0]; r.D = [150 - dir * br * S(a), 210 - 40 * Math.abs(S(a)), -50, q.D[3], 0]; return r; }
// pedalejar: centre dels pedals (cx,cy) en coordenades del personatge
export function pedals(f, q, o = {}) { const { cx = 30, cy = 330, r: R = 62 } = o, a = f * 2 * PI, r = { ...q }; r.peus = [0, 1].map(i => [cx + R * C(a + i * PI), cy + R * S(a + i * PI)]); r.genoll = [40 + 30 * S(a), 40 - 30 * S(a)]; r.hx = q.hx + 16 * S(a); r.hr = q.hr + 5 * S(a - .5); r.incl = q.incl + 4 * S(a); r.dy = q.dy - 9 * Math.abs(C(a)); return r; }
// un cop que s'esmorteeix (per a la càmera o un objecte)
export const sacseja = (t, t0, a = 18, f = 30, d = 7) => t < t0 ? 0 : a * Math.exp(-(t - t0) * d) * S((t - t0) * f);
