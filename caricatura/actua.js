// caricatura/actua.js — ACTUACIÓ (1/01/2027): postures clau amb anticipació, rebot i retard del cap i els braços. Cap personatge quieto més de ~0,6 s.
import { S, C, PI, cl, lerp } from './caric.js';
export const BASE = { yaw: 0, px: 0, py: 0, hr: 0, hx: 0, hy: 0, sq: 0, incl: 0, enc: 0, lid: 0, obl: 0, pr: .25, ulls: 1, ces: [0, 0], ce: [0, 0], E: [-190, 250, 40, 'puny', 0], D: [190, 250, -40, 'puny', 0], peus: [[-64, 372], [64, 372]], dx: 0, dy: 0, doblec: 0, baix: 0, mira: 0, sua: 0, b: { t: 'linia' } };
// agafa impuls (se'n va una mica enrere), passa de llarg i torna
export const salta = (u, k = 1.9) => { u = cl(u); const c = k * 1.3; return u < .5 ? ((2 * u) ** 2 * ((c + 1) * 2 * u - c)) / 2 : ((2 * u - 2) ** 2 * ((c + 1) * (2 * u - 2) + c) + 2) / 2; };
const mescla = (a, b, u) => { if (typeof b === 'number') return lerp(a ?? 0, b, u); if (Array.isArray(b)) return b.map((v, i) => mescla(a?.[i], v, u)); return u > .45 ? b : a ?? b; };
// K = [[t, {canvis}, durada?], …]: cada postura hereta l'anterior
export function postura(t, K, lag = 0) { let q = { ...BASE, ...K[0][1] }; const r = { ...q }; for (const k in q) { const T = t - (k === 'hr' || k === 'hx' || k === 'yaw' ? .05 : k === 'E' || k === 'D' ? .035 : 0) - lag; let v = q[k]; for (let i = 1; i < K.length; i++) { const [t0, P, d = .3] = K[i]; if (!(k in P) || T < t0) continue; v = mescla(v, P[k], k === 'b' ? (T > t0 + .06 ? 1 : 0) : k === 'px' || k === 'py' ? cl((T - t0) / .09) : salta((T - t0) / d)); } r[k] = v; }
  // abans de cada postura, s'ajup una mica i es torna a estirar; el tronc hi va primer i el cap arriba tard
  for (let i = 1; i < K.length; i++) { const u = (t - lag - K[i][0] + .05) / .3; if (u > 0 && u < 1) { r.baix += 20 * S(u * PI) * (1 - u); r.sq += .05 * S(u * 2 * PI); } } r.hr -= .35 * r.doblec; r.lag = 2 * S(t * 4);
  for (const [, P] of K) for (const k in P) if (!(k in r)) r[k] = P[k]; return r; }
// vida: respira, balanceja, parpelleja, i si parla mou el cap i les mans
export function vida(t, q, o = {}) { const s = o.s || 0, n = o.n ?? 1, r = { ...q }; r.resp = .014 * S(t * 3.3 + s) * n; r.hr = q.hr + 1.6 * S(t * 2.3 + s) * n; r.incl = q.incl + .5 * S(t * 1.7 + s * 2) * n; r.doblec = q.doblec + 2.2 * S(t * 1.9 + s * 2) * n; r.ik = 1; const B = (t + s * 1.37) % 2.3; if (B < .14 && q.lid < .6) r.lid = Math.max(q.lid, S(B / .14 * PI));
  const a = [q.E, q.D].map((e, i) => { const z = [...e]; z[0] += 5 * S(t * 2.9 + i * 2 + s); z[1] += 7 * S(t * 3.3 + i + s); return z; }); r.E = a[0]; r.D = a[1];
  if (o.parla) { const v = Math.abs(S(t * 15)) * (.55 + .45 * S(t * 5.3)); r.b = { t: o.crit ? 'crit' : 'parla', o: .15 + .85 * v, w: o.w || 58 }; r.hy = q.hy - 12 * v; r.sq = q.sq - .045 * v; r.hr += 3.2 * S(t * 7.5); r.doblec += 3.4 * S(t * 5.1 + .6); r.baix += 7 * v; r.ces = q.ces.map(c => c + 9 * v); r.D[1] -= 26 * v; r.D[0] += 12 * S(t * 7.5); } return r; }
// una mà que ha d'agafar un punt fix (x,y del personatge) encara que el tronc es corbi
export const agafa = (x, y, q) => { const a = -(q.doblec || 0) * PI / 180, X = x, Y = y - (q.baix || 0) - 210; return [X * C(a) - Y * S(a), 210 + X * S(a) + Y * C(a)]; };
// i on és de veritat una mà del tronc corbat (per penjar-hi un objecte)
export const punt = (x, y, q) => { const a = (q.doblec || 0) * PI / 180, Y = y - 210; return [x * C(a) - Y * S(a), 210 + x * S(a) + Y * C(a) + (q.baix || 0)]; };
// caminar de perfil. f = voltes. El peu de terra va enrere a velocitat constant (no patina si el cos avança 4·llarg·escala per volta); l'altre s'aixeca i passa endavant
export function camina(f, q, o = {}) { const { dir = 1, llarg = 74, alt = 58, bot = 15, br = 105, corre = 0 } = o, r = { ...q, mira: dir, yaw: dir * (o.yaw ?? .95), ik: 1 }, fr = x => x - Math.floor(x); r.peus = []; r.gp = [];
  [0, .5].forEach((d, i) => { const u = fr(f + d); let x, y = 372, a = 0; if (u < .5) { x = llarg * (1 - 4 * u); a = u < .09 ? -20 * (1 - u / .09) : u > .36 ? 34 * (u - .36) / .14 : 0; } else { const v = (u - .5) * 2, e = v * v * (3 - 2 * v); x = llarg * (2 * e - 1); y -= alt * S(Math.min(1, v * 1.08) * PI) ** .9; a = v < .5 ? lerp(34, 12, v * 2) : lerp(12, -20, v * 2 - 1); } y -= Math.abs(S(a * PI / 180)) * (a > 0 ? 58 : 34) * (u < .5 ? 1 : .6); r.peus.push([dir * x, y]); r.gp.push(dir * a); });
  const w = f * 4 * PI, s = S(f * 2 * PI); r.baix = (q.baix || 0) + 8 + bot * C(w); r.dy = q.dy - (corre ? 34 * Math.max(0, -C(w)) : 0); r.doblec = q.doblec + dir * (7 + 13 * corre) + 2.4 * S(w + .6); r.hr = q.hr + dir * 2 + 3 * S(w - .5); r.hx = q.hx + dir * 12; r.sq = q.sq + .03 * C(w - .4);
  const A = br * C(f * 2 * PI), cz = 44 + 50 * corre, h = m => [dir * (18 + m * A), 196 - 52 * corre - 34 * Math.abs(C(f * 2 * PI)) * (m * C(f * 2 * PI) > 0 ? 1 : .2), -dir * cz]; const eE = h(-1), eD = h(1); r.E = [...eE, q.E[3], 0]; r.D = [...eD, q.D[3], 0]; return r; }
// pedalejar de perfil: peus als pedals, mans al manillar, esquena corbada
export function pedals(f, q, o = {}) { const { cx = 74, cy = 338, r: R = 46, mx = 206, my = 62, dir = 1 } = o, a = f * 2 * PI, r = { ...q, mira: dir, ik: 1 }; r.peus = [0, 1].map(i => [cx + R * C(a + i * PI), cy + 6 + R * S(a + i * PI)]); r.gp = [0, 1].map(i => 12 * S(a + i * PI)); r.yaw = Math.max(.55, q.yaw); r.doblec = q.doblec + 13 + 4 * S(a); r.hx = q.hx + 10 + 9 * S(a); r.hr = q.hr + 4 * S(a - .5); r.baix = -4 * Math.abs(C(a)); r.dy = q.dy; r.incl = 0;
  const [x, y] = agafa(mx, my, r); r.E = [x - 12, y + 4, 36, 'puny', 0]; r.D = [x + 10, y - 4, 30, 'puny', 0]; return r; }
// un cop que s'esmorteeix (per a la càmera o un objecte)
export const sacseja = (t, t0, a = 18, f = 30, d = 7) => t < t0 ? 0 : a * Math.exp(-(t - t0) * d) * S((t - t0) * f);
