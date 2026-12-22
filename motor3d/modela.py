"""Modela els personatges 3D (Tito i Juliane) amb superfícies suaus (SDF) → malla amb esquelet → motor3d/models/<nom>.json
Ús: python3 motor3d/modela.py            Peces: cap, cabell, braços i mans, samarreta, pantalons, sabatilles. Ombra pròpia (AO) i color per vèrtex."""
import numpy as np, json, base64, pathlib, sys
OUT = pathlib.Path(__file__).parent / 'models'; OUT.mkdir(exist_ok=True)
V = lambda *a: np.array(a, float)
def cl(x, a=0., b=1.): return np.clip(x, a, b)
def ss(a, b, x): t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t)
# ---------- SDF ----------
def ell(p, c, r):
    r = np.array(r, float); q = (p - np.array(c)) / r; k = np.linalg.norm(q, axis=-1); k2 = np.linalg.norm(q / r, axis=-1); return k * (k - 1) / np.maximum(k2, 1e-6)
def sph(p, c, r): return np.linalg.norm(p - np.array(c), axis=-1) - r
def cap(p, a, b, ra, rb=None):
    a, b = np.array(a, float), np.array(b, float); rb = ra if rb is None else rb; ab = b - a; t = cl(((p - a) @ ab) / (ab @ ab)); return np.linalg.norm(p - a - t[..., None] * ab, axis=-1) - (ra + (rb - ra) * t)
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def smax(a, b, k): return -smin(-a, -b, k)
def chain(p, pts, rs, k=.0):
    d = None
    for i in range(len(pts) - 1): e = cap(p, pts[i], pts[i + 1], rs[i], rs[i + 1]); d = e if d is None else (np.minimum(d, e) if k == 0 else smin(d, e, k))
    return d
def bez(a, b, c, n=9): t = np.linspace(0, 1, n)[:, None]; a, b, c = map(np.array, (a, b, c)); return (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c
def rbox(p, c, h, r): q = np.abs(p - np.array(c)) - (np.array(h) - r); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
# ---------- malla: surface nets + projecció a la superfície ----------
def mesh(f, lo, hi, h):
    lo, hi = np.array(lo, float), np.array(hi, float); n = np.ceil((hi - lo) / h).astype(int) + 1; ax = [lo[i] + h * np.arange(n[i]) for i in range(3)]
    D = np.empty(n, np.float32)
    for i in range(0, n[0], 24):
        X, Y, Z = np.meshgrid(ax[0][i:i + 24], ax[1], ax[2], indexing='ij'); D[i:i + 24] = f(np.stack([X, Y, Z], -1))
    s = D < 0; c = np.zeros(n - 1, int)
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1): c += s[dx:n[0] - 1 + dx, dy:n[1] - 1 + dy, dz:n[2] - 1 + dz]
    act = (c > 0) & (c < 8); idx = -np.ones(n - 1, int); I = np.argwhere(act); idx[act] = np.arange(len(I)); P = np.zeros((len(I), 3)); W = np.zeros(len(I)); g = D
    for e in [((0,0,0),a) for a in range(3)] + [((0,1,0),0),((0,0,1),0),((0,1,1),0),((1,0,0),1),((0,0,1),1),((1,0,1),1),((1,0,0),2),((0,1,0),2),((1,1,0),2)]:
        o, a = np.array(e[0]), e[1]; A = I + o; B = A.copy(); B[:, a] += 1; da, db = g[tuple(A.T)], g[tuple(B.T)]; m = (da < 0) != (db < 0); t = np.where(m, da / np.where(m, da - db, 1), 0); q = A.astype(float); q[:, a] += t; P[m] += q[m]; W += m
    P = lo + h * P / W[:, None]; F = []
    for a in range(3):
        b, d = (a + 1) % 3, (a + 2) % 3; sl = [slice(None)] * 3; sl[a] = slice(0, -1); sh = [slice(None)] * 3; sh[a] = slice(1, None); s0, s1 = s[tuple(sl)], s[tuple(sh)]; E = np.argwhere(s0 != s1); E = E[(E[:, b] > 0) & (E[:, d] > 0) & (E[:, b] < n[b] - 1) & (E[:, d] < n[d] - 1)]; fl = s0[tuple(E.T)]
        def at(u, v): q = E.copy(); q[:, b] -= u; q[:, d] -= v; return idx[tuple(q.T)]
        q0, q1, q2, q3 = at(1, 1), at(0, 1), at(0, 0), at(1, 0); T = np.stack([q0, q1, q2, q0, q2, q3], 1); T2 = np.stack([q0, q2, q1, q0, q3, q2], 1); F.append(np.where(fl[:, None], T, T2).reshape(-1, 3))
    F = np.concatenate(F); F = F[(F >= 0).all(1)]
    for _ in range(3): N, d = grad(f, P); P = P - N * np.clip(d, -h, h)[:, None] * .8
    # allisat tangencial perquè els triangles siguin regulars
    for _ in range(2):
        S = np.zeros_like(P); C = np.zeros(len(P))
        for u, v in ((0, 1), (1, 2), (2, 0)): np.add.at(S, F[:, u], P[F[:, v]]); np.add.at(S, F[:, v], P[F[:, u]]); np.add.at(C, F[:, u], 1); np.add.at(C, F[:, v], 1)
        L = S / np.maximum(C, 1)[:, None] - P; N, _d = grad(f, P); L -= (L * N).sum(1)[:, None] * N; P = P + .5 * L; N, d = grad(f, P); P = P - N * np.clip(d, -h, h)[:, None]
    return P, F, grad(f, P)[0]
def grad(f, P, e=.0012):
    d = f(P); G = np.stack([f(P + e * np.eye(3)[i]) - f(P - e * np.eye(3)[i]) for i in range(3)], 1); l = np.linalg.norm(G, axis=1); return G / np.maximum(l, 1e-9)[:, None], d / np.maximum(l / (2 * e), .3)
def ao(fall, P, N, k=2.6):
    o = np.zeros(len(P)); w = 1.
    for i in range(1, 7): h = .018 * i; o += w * np.maximum(0, h - fall(P + N * (h + .002))); w *= .78
    return cl(1 - k * o * 1.5, .5, 1)
def noise(P, s, seed=0):
    r = np.random.default_rng(seed); o = 0
    for _ in range(6): d = r.normal(size=3); d /= np.linalg.norm(d); o = o + np.sin(P @ d * s * r.uniform(.7, 1.4) + r.uniform(0, 6.3))
    return o / 6

# ---------- estil «joguina» (22/12/2026: el semirealista va quedar descartat pel Manel, «una abominació»; no hi tornis) ----------
SH, EL, WR = V(.235, 1.16, 0), V(.375, .985, .0), V(.49, .83, .02); HP, KN, AN = V(.125, .66, 0), V(.13, .43, 0), V(.135, .20, 0)
mir = lambda p: np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1)
def sup(p, c, r, e=2.7): q = np.abs((p - np.array(c)) / np.array(r)); k = (q ** e).sum(-1) ** (1 / e); return (k - 1) * min(r) * .92
def f_head(p, fem=False):
    q = mir(p); d = sup(p, (0, 1.72, 0), (.405, .415, .36), 2.55); d = smin(d, ell(p, (0, 1.55, .03), (.33, .22, .30)), .12)
    d = smin(d, smax(ell(q, (.405, 1.66, -.01), (.06, .095, .075)), -ell(q, (.452, 1.66, .012), (.03, .05, .042)), .025), .03)
    d = smin(d, ell(p, (0, 1.625, .365), (.05, .042, .045)), .02); return smin(d, cap(p, (0, 1.2, 0), (0, 1.4, 0), .11), .05)
def f_arm(p):
    d = chain(p, [SH, EL, WR], [.078, .072, .064], .02); ax = (WR - EL) / np.linalg.norm(WR - EL); c = WR + ax * .06; d = smin(d, ell(p, c, (.083, .083, .07)), .03); return smin(d, cap(p, c + V(-.045, .0, .045), c + V(-.075, -.03, .085), .032, .028), .03)
def f_shirt(p):
    q = mir(p); d = sup(p, (0, .99, 0), (.265, .285, .20), 2.5); d = smin(d, ell(p, (0, .86, .01), (.272, .2, .21)), .1); ax = (EL - SH) / np.linalg.norm(EL - SH); e = SH + ax * .13; sl = cap(q, SH - ax * .06, e + ax * .03, .108, .122); t = (q - e) @ ax; sl = smax(sl, t, .022); sl = smax(sl, -np.maximum(cap(q, e - ax * .03, e + ax * .1, .096), -(t + .022)), .01); d = smin(d, sl, .07); d = smax(d, .715 - p[..., 1], .03)
    d = smin(d, np.sqrt((np.hypot(p[..., 0], p[..., 2] * 1.1) - .165) ** 2 + (p[..., 1] - 1.262 + p[..., 2] * .12) ** 2) - .022, .02); return d
def f_pants(p):
    q = mir(p); d = sup(p, (0, .70, 0), (.245, .13, .188), 2.4); d = smin(d, chain(q, [HP, KN, AN], [.118, .112, .108], .03), .06); d = smax(d, .165 - p[..., 1], .015); return smin(d, smax(cap(q, AN, AN + V(0, .06, 0), .12), np.abs(p[..., 1] - .205) - .036, .016), .006)
def f_shoe(p):
    q = mir(p); u = q - V(.142, 0, 0); d = ell(u, (0, .085, .055), (.112, .088, .165)); d = smin(d, cap(u, (0, .1, -.02), (0, .17, -.02), .092), .05); d = smax(d, .03 - p[..., 1], .012); so = smax(np.hypot(u[..., 0] / .125, (u[..., 2] - .045) / .19) * .14 - .14, np.abs(p[..., 1] - .03) - .03, .018); return smin(d, so, .006)
def f_hair_m(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; d = sup(p, (0, 1.765, -.03), (.445, .43, .40), 2.5); line = 1.90 + .10 * x - .36 * ss(.16, -.04, z) - .12 * ss(-.1, -.3, z); d = smax(d, line - y, .05)
    for a, m, c, r0 in [((-.33, 1.96, .25), (-.10, 2.17, .38), (.30, 2.07, .29), .105), ((-.30, 2.05, .10), (.0, 2.27, .20), (.34, 2.12, .12), .115), ((-.24, 2.08, -.10), (.02, 2.22, -.10), (.30, 2.08, -.10), .11)]: d = smin(d, chain(p, bez(a, m, c, 30), r0 * np.sin(np.linspace(.55, 2.75, 30)) ** .6 + .006), .085)
    d = smin(d, chain(p, bez((.16, 2.12, .22), (.40, 2.27, .29), (.50, 2.13, .25), 30), .068 * np.linspace(1, .12, 30) ** .7), .06); return d
def f_hair_f(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; q = mir(p); d = sup(p, (0, 1.76, -.03), (.45, .435, .405), 2.5); line = 1.955 - .42 * ss(.17, -.02, z); d = smax(d, line - y, .05); bk = smax(sup(p, (0, 1.52, -.10), (.44, .40, .30), 2.6), z - .03, .08); bk = smax(bk, 1.21 + .02 * np.cos(x * 22) - y, .06); d = smin(d, bk, .06)
    for s in (-1, 1): d = smin(d, chain(p, bez((.09, 2.11, .22), ((.30 if s > 0 else -.16), 2.12, .38), (.385 * s, 1.80, .22), 30), .085 * np.sin(np.linspace(.7, 2.8, 30)) ** .7 + .01), .10); d = smin(d, chain(p, bez((.385 * s, 1.84, .10), (.44 * s, 1.55, .13), (.36 * s, 1.27, .07), 30), .088 * np.sin(np.linspace(1.0, 2.75, 30)) ** .7 + .01), .13)
    return d

J = ['hips', 'chest', 'head', 'armR', 'foreR', 'handR', 'armL', 'foreL', 'handL', 'legR', 'shinR', 'footR', 'legL', 'shinL', 'footL']
def wts(P, kind):
    W = np.zeros((len(P), len(J))); L = P[:, 0] < 0; q = mir(P)
    def limb(a, b, c, i0):   # pesos al llarg d'una extremitat
        u = (b - a) / np.linalg.norm(b - a); v = (c - b) / np.linalg.norm(c - b); bis = (u + v) / np.linalg.norm(u + v); s1 = ss(-.06, .06, (q - b) @ bis); s2 = ss(-.02, .035, (q - c) @ v); w = np.stack([1 - s1, s1 * (1 - s2), s1 * s2], 1); return w
    def put(w, i, side):
        for k in range(3): W[side, i + k] += w[side, k]
    if kind == 'head': h = ss(1.18, 1.32, P[:, 1]); W[:, 2] = h; W[:, 1] = 1 - h
    elif kind == 'arm': w = limb(SH, EL, WR, 3); put(w, 3, ~L); put(w, 6, L)
    elif kind == 'shirt':
        c = ss(.78, 1.0, P[:, 1]); ax = (EL - SH) / np.linalg.norm(EL - SH); tor = smin(sup(q, (0, .99, 0), (.255, .285, .20), 2.5), ell(q, (0, .86, .01), (.272, .2, .21)), .1); a = ss(-.02, .06, tor) * ss(-.10, .04, (q - SH) @ ax); W[:, 1] = c * (1 - a); W[:, 0] = (1 - c) * (1 - a); W[~L, 3] = a[~L]; W[L, 6] = a[L]
    elif kind == 'pants': w = limb(HP, KN, AN, 9); w[:, 1] += w[:, 2]; w[:, 2] = 0; g = ss(.74, .60, P[:, 1]) ; w = w * g[:, None]; W[:, 0] = 1 - g; put(w, 9, ~L); put(w, 12, L);
    elif kind == 'shoe': W[~L, 11] = 1; W[L, 14] = 1
    return W
def pack(P, F, N, C, W):
    i = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, i, 1); w /= w.sum(1, keepdims=True); b = lambda a, t: base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode(); return {'p': b(P, 'f4'), 'n': b(N, 'f4'), 'c': b(cl(C) * 255, 'u1'), 'f': b(F, 'u4'), 'j': b(i, 'u1'), 'w': b(w, 'f4')}
hexc = lambda h: (np.array([(h >> 16) & 255, (h >> 8) & 255, h & 255]) / 255.)
def build(name, fem, skin, hair, shirt, pants, shoe):
    fh = (lambda p: f_head(p, fem)); fhair = f_hair_f if fem else f_hair_m; allf = lambda p: np.minimum.reduce([fh(p), fhair(p), f_arm(mir(p)), f_shirt(p), f_pants(p), f_shoe(p)]); parts = {}
    def add(k, f, lo, hi, h, col, kind, mirror=False):
        P, F, N = mesh(f, lo, hi, h)
        if mirror: n = len(P); P = np.concatenate([P, P * V(-1, 1, 1)]); N = np.concatenate([N, N * V(-1, 1, 1)]); F = np.concatenate([F, F[:, ::-1] + n])
        if k == 'hair':   # allisat final (sense anells de les càpsules)
            for it in range(16):
                S_ = np.zeros_like(P); c_ = np.zeros(len(P))
                for u, v in ((0, 1), (1, 2), (2, 0)): np.add.at(S_, F[:, u], P[F[:, v]]); np.add.at(c_, F[:, u], 1)
                P = P + (.55 if it % 2 == 0 else -.50) * (S_ / np.maximum(c_, 1)[:, None] - P)
            fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); N = np.zeros_like(P); [np.add.at(N, F[:, i], fn) for i in range(3)]; N /= np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None]
            for it in range(6):
                S_ = N.copy()
                for u, v in ((0, 1), (1, 2), (2, 0)): np.add.at(S_, F[:, u], N[F[:, v]])
                N = S_ / np.linalg.norm(S_, axis=1)[:, None]
        a = ao(allf, P, N); C = col(P, N); tint = 1 - (1 - a)[:, None] * V(.75, .95, .85); parts[k] = pack(P, F, N, C * tint, wts(P, kind)); print(name, k, len(P), len(F), round(float(a.min()), 2))
    S = hexc(skin); red = hexc(0xE8705F)
    def cs(P, N): q = mir(P); b = .5 * np.exp(-(((q[:, 0] - .235) / 1.25) ** 2 + (P[:, 1] - 1.575) ** 2) * 330) * (P[:, 2] > .1); return S + (red - S) * b[:, None]
    H = hexc(hair)
    def ch(P, N): v = noise(P * V(1, .5, 1), 26, 3); g = cl(.5 + .8 * v)[:, None]; return np.tile(H, (len(P), 1))
    T = hexc(shirt); Q = hexc(pants); Z = hexc(shoe)
    def cp(P, N): c = np.tile(Q, (len(P), 1)); return np.where((P[:, 1] < .243)[:, None], Q * 1.45 + .04, c)
    def co(P, N): c = np.tile(Z, (len(P), 1)); m = (1 - ss(.058, .066, P[:, 1]))[:, None]; return c + (hexc(0xFF3B6B if not fem else 0xC9D2FF) - c) * m
    add('head', fh, (-.52, 1.06, -.42), (.52, 2.2, .46), .0125, cs, 'head'); add('arm', f_arm, (.1, .62, -.13), (.68, 1.28, .16), .0095, cs, 'arm', True); add('hair', fhair, (-.56, 1.1, -.5), (.6, 2.36, .52), .014, ch, 'head')
    add('shirt', f_shirt, (-.52, .66, -.26), (.52, 1.34, .26), .0115, lambda P, N: np.tile(T, (len(P), 1)), 'shirt'); add('pants', f_pants, (-.3, .12, -.24), (.3, .9, .24), .0115, cp, 'pants'); add('shoe', f_shoe, (-.31, -.03, -.2), (.31, .31, .28), .010, co, 'shoe')
    # relleu de la cara (per enganxar-hi la boca) i del pit (cordó i targeta)
    def relief(f, X, Y, z0):
        g = np.stack(np.meshgrid(X, Y, indexing='xy'), -1); p = np.concatenate([g, np.full(g.shape[:2] + (1,), z0)], -1)
        for _ in range(60): p[..., 2] -= np.clip(f(p), -.02, .02) * .8
        return [[round(float(v), 4) for v in r] for r in p[..., 2]]
    X, Y = np.linspace(-.3, .3, 31), np.linspace(1.4, 1.95, 28); X2, Y2 = np.linspace(-.2, .2, 17), np.linspace(.74, 1.26, 23)
    json.dump({'joints': J, 'pos': {'SH': SH.tolist(), 'EL': EL.tolist(), 'WR': WR.tolist(), 'HP': HP.tolist(), 'KN': KN.tolist(), 'AN': AN.tolist()}, 'parts': parts, 'face': {'x': [-.3, .3], 'y': [1.4, 1.95], 'z': relief(lambda p: smin(sup(p, (0, 1.72, 0), (.405, .415, .36), 2.55), ell(p, (0, 1.55, .03), (.33, .22, .30)), .12), X, Y, .42)}, 'chest': {'x': [-.2, .2], 'y': [.74, 1.26], 'z': relief(f_shirt, X2, Y2, .3)}}, open(OUT / (name + '.json'), 'w'))
if __name__ == '__main__':
    build('tito', False, 0xFFC79E, 0x4A2C1C, 0xFF3B6B, 0x2A3AA8, 0xF7F8FF)
    build('juliane', True, 0xFFD6B8, 0xF0BC55, 0x35B6A0, 0x3F5BB8, 0xF7F8FF)
