// AVANÇ (28/12/2026): torna a fer servir un pla del final com a promesa a la línia 0 («la resposta, al final», docs/6_shorts.md).
// avanc(shots, [{ de:'nom del pla del final', rere:'nom', treu:'pla que se'n va', w:'paraula de la línia 0', o, off, k: rètols a treure, txt:[…] }])
import { rets } from './facil.js';
export const avanc = (S, L) => { let R = [...S]; for (const a of L) { const s = S.find(x => x.name === a.de), nx = S[S.indexOf(s) + 1]; if (!s) throw Error('avanc: ' + a.de);
  const g = a.gest !== undefined ? a.gest : typeof s.gest === 'string' ? s.gest : s.gest && s.gest.slice(0, 1).map(x => [x[0]]);
  const c = { ...s, l: 0, w: a.w, n: a.n, o: a.o ?? -.15, name: 'avanc ' + s.name, tr: a.tr, flash: a.flash, snd: a.snd, gest: g, build(ctx) {
    const ini = q => ctx.T(q.w ?? null, q.n || 0, q.l) - (q.w?.length ? .06 : .02) + (q.o || 0), T0 = ini(s), n0 = ctx.O.children.length, W = (w, n = 0, l = s.l) => ctx.T(w, n, l) - T0;
    const r = s.build({ ...ctx, T: W, d: nx ? ini(nx) - T0 : ctx.d }); for (let i = 0; i < (a.k ?? 1); i++) if (ctx.O.children.length > n0) ctx.O.lastElementChild.remove();
    const t = rets(ctx.O, ctx.T, a.txt, ctx.d); return { ...r, up(lt, d) { r.up((a.off || 0) + lt * (a.v || 1), d); t(lt); } }; } };
  const i = R.findIndex(x => x.name === (a.treu || a.rere)); if (i < 0) throw Error('avanc lloc'); R.splice(a.treu ? i : i + 1, a.treu ? 1 : 0, c); } return R; };
