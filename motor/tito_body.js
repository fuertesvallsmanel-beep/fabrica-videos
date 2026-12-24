// ✅ APROVAT pel Manel (6/12/2026) NOMÉS DE CARA (vista frontal). Res de perfil ni tres quarts (descartats: no quedaven professionals). Accions permeses: stand, jump, wave, point, celebrate, shiver, fan, swim, think, shrug, look, faint. NO facis servir walk ni run (de cara queden estranys).
// Tito de cos sencer (6/12/2026): mateix cap i cara que tito.js, amb un cos articulat
// (espatlles, colzes, malucs, genolls) i una biblioteca d'accions animades amb temps determinista.
// TitoBody.svg(w, {organ}) → SVG (viewBox 400×960) · TitoBody.render(svg, t, {action, mood, f, a0}) l'anima.
// Accions: stand · walk · run · jump · wave · point · celebrate · shiver · fan · faint · swim · think · shrug · look
(function () {
  const SK = '#EBAA80', SD = '#C98058', TEE = '#FF3B6B', TEE2 = '#C81E4F', TEE3 = '#FF6E8F';
  const JEAN = '#141A5E', JEAN2 = '#2B3FE6', SHOE = '#F4F6FF', SOLE = '#C7D0FF', INK = '#0B0F4A';
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, x) => a + (b - a) * x;
  const S = Math.sin, PI = Math.PI;
  // longituds dels ossos
  const UA = 100, FA = 90, TH = 124, SH = 112;
  const SHL = [132, 398], SHR = [268, 398], HPL = [172, 612], HPR = [228, 612];

  // Extremitats «de goma» amb IK de dos ossos (v2, 6/12/2026): la mà o el peu guia el moviment i el colze o el genoll
  // es calcula sol; l'extremitat és una sola corba que passa pel colze (sense segments rígids de joguina).
  const limb = (cls, outer, inner, wO, wI, extra = '') => `<g class="${cls}"><path class="${cls}o" fill="none" stroke="${outer}" stroke-width="${wO}" stroke-linecap="round" stroke-linejoin="round"/>
   <path class="${cls}i" fill="none" stroke="${inner}" stroke-width="${wI}" stroke-linecap="round" stroke-linejoin="round"/>${extra}</g>`;
  const arm = (cls) => limb(cls, SD, SK, 50, 42, `<path class="${cls}ms" fill="none" stroke="#7a3a1c" stroke-opacity=".34" stroke-width="13"/><path class="${cls}mf" fill="${TEE}"/><path class="${cls}mz" fill="${TEE2}" fill-opacity="${cls === 'aBk' ? .55 : 0}"/><path class="${cls}mh" fill="none" stroke="${TEE2}" stroke-opacity=".75" stroke-width="3.2"/><path class="${cls}mk" fill="none" stroke="${TEE2}" stroke-opacity=".6" stroke-width="4" stroke-linecap="round"/><path class="${cls}ml" fill="none" stroke="${TEE2}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/><path class="${cls}fo" fill="none" stroke="${SD}" stroke-width="50" stroke-linecap="round"/><path class="${cls}pt" fill="none" stroke="${SK}" stroke-width="42"/><path class="${cls}fi" fill="none" stroke="${SK}" stroke-width="42" stroke-linecap="round"/>
   <g class="${cls}h"><g transform="translate(0 -6)">
    <path d="M-15,18 L-15,40 M-5,20 L-5,45 M5,20 L5,45 M15,18 L15,40" stroke="${SD}" stroke-width="13" stroke-linecap="round"/>
    <path d="M-15,18 L-15,40 M-5,20 L-5,45 M5,20 L5,45 M15,18 L15,40" stroke="${SK}" stroke-width="9" stroke-linecap="round"/>
    <path d="M-21,-8 C-22,-20 20,-20 21,-8 L22,18 C22,26 -22,26 -22,18Z" fill="${SK}"/>
    <path d="M-17,2 L-29,18" stroke="${SD}" stroke-width="15" stroke-linecap="round"/>
    <path class="${cls}th" d="M-17,2 L-29,18" stroke="${SK}" stroke-width="11" stroke-linecap="round"/>
    <path d="M-12,14 Q0,18 12,14" stroke="${SD}" stroke-width="2.5" fill="none" opacity=".7"/></g></g>`);
  const leg = (cls) => limb(cls, JEAN2, JEAN, 72, 66, `<path class="${cls}st" fill="none" stroke="${JEAN2}" stroke-width="5" stroke-linecap="round" opacity=".4"/>
   <g class="${cls}p"><path d="M-30,-14 C-30,-32 24,-32 30,-8 C38,8 30,18 16,18 L-28,18 C-36,18 -36,-6 -30,-14Z" fill="${SHOE}"/><path d="M-32,12 L32,12" stroke="${SOLE}" stroke-width="10" stroke-linecap="round"/><path d="M-10,-18 L10,-4" stroke="${TEE}" stroke-width="7" stroke-linecap="round"/></g>`);
  // IK: arrel A, objectiu B (es limita a l'abast), longituds l1 l2, costat del colze (+1/-1) → colze
  function ik(A, B, l1, l2, bend) {
    let dx = B[0] - A[0], dy = B[1] - A[1], d = Math.hypot(dx, dy) || 1e-6; const m = Math.min(d, l1 + l2 - .5);
    const ux = dx / d, uy = dy / d, T = [A[0] + ux * m, A[1] + uy * m];
    const a = (l1 * l1 - l2 * l2 + m * m) / (2 * m), h = Math.sqrt(Math.max(0, l1 * l1 - a * a));
    return { E: [A[0] + ux * a - uy * h * bend, A[1] + uy * a + ux * h * bend], T };
  }
  // ossos rectes amb una articulació arrodonida (filet curt al colze/genoll): ni de joguina ni de goma
  const P2 = (A, B, u) => [A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u], f1 = p => p[0].toFixed(1) + ',' + p[1].toFixed(1);
  const qd = (A, E, T) => { const a = P2(E, A, .2), b = P2(E, T, .2); return `M${f1(A)} L${f1(a)} Q${f1(E)} ${f1(b)} L${f1(T)}`; };
  const along = (A, E, T, u) => { const l1 = Math.hypot(E[0] - A[0], E[1] - A[1]), l2 = Math.hypot(T[0] - E[0], T[1] - E[1]), d = u * (l1 + l2); return d <= l1 ? P2(A, E, d / (l1 || 1)) : P2(E, T, (d - l1) / (l2 || 1)); };
  const sub = (A, E, T, u0, u1, n = 8) => { let s = ''; for (let k = 0; k <= n; k++) { const p = along(A, E, T, u0 + (u1 - u0) * k / n); s += (k ? 'L' : 'M') + p[0].toFixed(1) + ',' + p[1].toFixed(1); } return s; };
  function svg(w, o = {}) {
    const head = window.Tito ? Tito.svg(400, { organ: o.organ }) : '';
    return `<svg class="titoB" width="${w}" height="${w * 2.4}" viewBox="0 0 400 960" style="overflow:visible">
<g class="all">
 <ellipse class="shadow" cx="200" cy="884" rx="118" ry="16" fill="#000" opacity=".18"/>
 ${leg('lL')}${leg('lR')}
 <g class="torso">
  <path d="M134,592 L266,592 L268,648 C236,662 164,662 132,648Z" fill="${JEAN}"/><path d="M146,604 L254,604" stroke="${INK}" stroke-width="10" opacity=".35"/>
  <path d="M180,300 L180,388 L222,388 L222,300Z" fill="${SK}"/><path d="M180,318 C192,338 210,338 222,318 L222,352 C208,364 194,364 180,352Z" fill="${SD}" opacity=".7"/>
  <path d="M108,410 C110,384 146,366 200,364 C254,366 290,384 292,410 L272,566 C268,598 244,616 200,616 C156,616 132,598 128,566Z" fill="${TEE}"/>
  <path d="M250,378 C272,392 278,410 276,430 L262,566 C258,592 244,606 226,610 C244,560 252,470 250,378Z" fill="${TEE2}" opacity=".55"/>
  <path d="M146,430 C150,404 166,386 184,378" fill="none" stroke="${TEE3}" stroke-width="7" stroke-linecap="round" opacity=".6"/>
  <path d="M168,372 C176,398 224,398 232,372 L222,366 C214,384 186,384 178,366Z" fill="${TEE2}"/>
  <path d="M162,378 L190,486 M238,378 L210,486" stroke="#FFD60A" stroke-width="11" stroke-linecap="round"/>
  <g class="badge" transform="translate(200 510) rotate(-4) scale(.78)"><rect x="-54" y="-30" width="108" height="64" rx="9" fill="#fff"/><rect x="-54" y="-30" width="108" height="20" rx="9" fill="#2B3FE6"/><rect x="-54" y="-18" width="108" height="8" fill="#2B3FE6"/>
   <text x="0" y="-15" text-anchor="middle" font-family="Brico" font-weight="800" font-size="13" fill="#fff">VOLUNTARIO</text><text x="0" y="22" text-anchor="middle" font-family="Brico" font-weight="800" font-stretch="75%" font-size="34" fill="${INK}">TITO</text></g>
  <g class="headW" transform="translate(0 9)">${head}</g>
  ${arm('aBk')}${arm('aFr')}
 </g>
 <g class="fx"><path class="shiv" d="M96,470 l-14,8 l14,8 M304,470 l14,8 l-14,8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity="0"/>
  <g class="drops" opacity="0"><path d="M120,300 c-6,10 -6,18 0,18 c6,0 6,-8 0,-18Z M286,280 c-6,10 -6,18 0,18 c6,0 6,-8 0,-18Z" fill="#9FE8FF"/></g></g>
</g></svg>`;
  }
  // Postura = posició de mans i peus (relativa a espatlla/maluc), no angles. Mans: [dx, dy]; peus: [dx, dy].
  const REST = { hF: [-8, 201], hB: [8, 201], fL: [-4, 236], fR: [4, 236] };
  function pose(a, t) {
    const P = { y: 0, x: 0, lean: 0, rot: 0, hF: [...REST.hF], hB: [...REST.hB], fL: [...REST.fL], fR: [...REST.fR], bF: 1, bB: -1, hr: 0 };
    const br = S(t * 2.2), ease = x => x * x * (3 - 2 * x);
    switch (a) {
      case 'walk': { const p = t * 5.2, s = S(p), c = Math.cos(p); P.fL = [-6, 236 - Math.max(0, s) * 34]; P.fR = [6, 236 - Math.max(0, -s) * 34]; P.hF = [-22 + c * 10, 186 - Math.max(0, -s) * 22]; P.hB = [22 - c * 10, 186 - Math.max(0, s) * 22]; P.y = -Math.abs(c) * 7; P.rot = s * 1.6; break; }
      case 'run': { const p = t * 9, s = S(p); P.fL = [-10, 228 - Math.max(0, s) * 80]; P.fR = [10, 228 - Math.max(0, -s) * 80]; P.hF = [8, 108 - Math.max(0, -s) * 50]; P.hB = [-8, 108 - Math.max(0, s) * 50]; P.y = -Math.abs(Math.cos(p)) * 18; P.lean = 3; P.rot = s * 2.5; break; }
      case 'jump': { // preparació (s'ajup) → enlairament estirat → aterratge aixafat
        const p = (t * .95) % 1, cr = p < .2 ? S(p / .2 * PI) : 0, air = p >= .2 && p < .8 ? (p - .2) / .6 : -1, h = air >= 0 ? S(air * PI) : 0, ld = p >= .8 ? S((p - .8) / .2 * PI) : 0;
        const v = air >= 0 ? Math.cos(air * PI) : 0; P.y = -h * 160 + (cr + ld * .8) * 26; P.sy = 1 - .09 * (cr + ld) + .07 * Math.abs(v) * (air >= 0 ? 1 : 0);
        const k = 30 * (cr + ld) + 26 * h; P.fL = [2, 236 - k]; P.fR = [-2, 236 - k]; P.bF = 1; P.bB = -1;
        P.hF = [-60 - 110 * h + 30 * cr, 150 - 260 * h + 40 * cr]; P.hB = [60 + 110 * h - 30 * cr, 150 - 260 * h + 40 * cr]; break; }
      case 'wave': P.hB = [96 + S(t * 8) * 28, -96]; P.bB = 1; P.hF = [-8, 201]; P.rot = S(t * 1.5) * 1.5; break;
      case 'point': P.hB = [210, -10]; P.lean = -1.5; break;
      case 'celebrate': { const h = Math.abs(S(t * 4.5)); P.hF = [-70, -170 - h * 10]; P.hB = [70, -170 - h * 10]; P.bF = -1; P.bB = 1; P.y = -h * 42; P.fL = [-8, 236 - h * 22]; P.fR = [8, 236 - h * 22]; break; }
      case 'shiver': { const j = S(t * 55) * 2.5; P.hF = [150 + j, 58]; P.hB = [-150 - j, 66]; P.bF = 1; P.bB = -1; P.x = j; P.fL = [10, 230]; P.fR = [-10, 230]; P.y = 6; P.lean = 2; break; }
      case 'fan': P.hB = [64 + S(t * 14) * 16, -150 + S(t * 14) * 10]; P.bB = 1; P.lean = 1.5; break;
      case 'swim': { const p = t * 4; P.hF = [-120 * Math.cos(p) - 40, -100 * S(p) + 20]; P.hB = [120 * Math.cos(p + PI) + 40, -100 * S(p + PI) + 20]; P.fL = [-14, 226 + S(p * 2) * 14]; P.fR = [14, 226 - S(p * 2) * 14]; P.rot = S(p) * 2; break; }
      case 'think': P.hB = [-56, -86]; P.bB = 1; P.hF = [76, 60]; P.bF = 1; P.lean = 2; P.rot = 1.5; P.hr = 6; break;
      case 'shrug': { const h = cl(S(t * 3) * 1.4); P.hF = [-86 - h * 30, 120 - h * 40]; P.hB = [86 + h * 30, 120 - h * 40]; P.bF = -1; P.bB = 1; P.y = -h * 5; break; }
      case 'look': P.hB = [-58, -168]; P.bB = 1; P.lean = -2; break;
      case 'faint': { const e = ease(cl((t % 3.2) / 1.4)); P.rot = e * 82; P.y = e * 250; P.hF = [-60 * e - 14, 196 - 40 * e]; P.hB = [60 * e + 14, 196 - 40 * e]; break; }
      default: P.hF = [-8, 201 - br * 1.5]; P.hB = [8, 201 - br * 1.5]; P.y = br * 1.5;
    }
    return P;
  }
  function drawArm(q, c, A, H, bend, l1, l2, side) {
    const { E, T } = ik(A, [A[0] + H[0], A[1] + H[1]], l1, l2, bend), d = qd(P2(A, E, .4), E, T);   // la pell comença a dins de la màniga
    q(c + 'o').setAttribute('d', d); q(c + 'i').setAttribute('d', d);
    // màniga amb vora plana i avantbraç per davant (24/12/2026; mateixa idea que posa3 de motor3d/gestos.js)
    { const l = Math.hypot(E[0] - A[0], E[1] - A[1]) || 1, ux = (E[0] - A[0]) / l, uy = (E[1] - A[1]) / l, L = l * .56, w0 = 24, w1 = 31, A0 = [A[0] + side * -3, A[1] + 7], P = (a, s) => { const k = Math.min(1, Math.max(0, a / L)), X = A0[0] + (A[0] - A0[0]) * k, Y = A0[1] + (A[1] - A0[1]) * k; return `${(X + ux * a - uy * s).toFixed(1)} ${(Y + uy * a + ux * s).toFixed(1)}`; }, hem = (a, w) => `Q${P(a + 7, 0)} ${P(a, w)}`;
      const dm = `M${P(0, -w0)} L${P(L, -w1)} ${hem(L, w1)} L${P(0, w0)} A${w0} ${w0} 0 0 1 ${P(0, -w0)}Z`; q(c + 'mf').setAttribute('d', dm); q(c + 'mz').setAttribute('d', dm); q(c + 'ml').setAttribute('d', `M${P(L, -w1)} ${hem(L, w1)}`); q(c + 'mk').setAttribute('d', `M${P(L * .5, -(w0 + w1) / 2)} L${P(L, -w1)} M${P(L, w1)} L${P(L * .5, (w0 + w1) / 2)}`);
      q(c + 'mh').setAttribute('d', `M${P(L - 9, -w1)} ${hem(L - 9, w1)}`); q(c + 'ms').setAttribute('d', `M${P(L + 5, -21)} ${hem(L + 5, 21)}`);
      const a = P2(E, A, .2), b = P2(E, T, .2), m = [(a[0] + 2 * E[0] + b[0]) / 4, (a[1] + 2 * E[1] + b[1]) / 4], c1 = P2(a, E, .5), c2 = P2(E, b, .5), fo = `M${f1(m)} Q${f1(c2)} ${f1(b)} L${f1(T)}`; q(c + 'fo').setAttribute('d', fo); q(c + 'fi').setAttribute('d', fo); q(c + 'pt').setAttribute('d', `M${f1(a)} Q${f1(c1)} ${f1(m)}`); }
    const p = along(A, E, T, .97), ang = Math.atan2(T[1] - p[1], T[0] - p[0]) * 180 / PI - 90;
    q(c + 'h').setAttribute('transform', `translate(${(T[0] + (T[0] - p[0]) * 4).toFixed(1)} ${(T[1] + (T[1] - p[1]) * 4).toFixed(1)}) rotate(${ang.toFixed(1)}) scale(${side} 1)`);
  }
  function drawLeg(q, c, A, F, bend, l1, l2) {
    // de cara, el genoll que es doblega va cap a la càmera: la cama s'escurça (escorç) en lloc d'obrir-se cap als costats
    const r = ik(A, [A[0] + F[0], A[1] + F[1]], l1, l2, bend), T = r.T, Mi = [(A[0] + T[0]) / 2, (A[1] + T[1]) / 2], E = [Mi[0] + (r.E[0] - Mi[0]) * .18, Mi[1] + (r.E[1] - Mi[1]) * .18], d = qd(A, E, T);
    q(c + 'o').setAttribute('d', d); q(c + 'i').setAttribute('d', d); q(c + 'st').setAttribute('d', sub(A, E, T, .05, .9));
    const p = along(A, E, T, .9), ang = Math.atan2(T[1] - p[1], T[0] - p[0]) * 180 / PI - 90;
    q(c + 'p').setAttribute('transform', `translate(${T[0].toFixed(1)} ${(T[1] + 14).toFixed(1)}) rotate(${(ang * .4).toFixed(1)}) scale(${bend > 0 ? -1.2 : 1.2} 1.2)`);
  }
  function render(s, t, o = {}) {
    if (!s) return;
    const q = c => s.querySelector('.' + c), a = o.action || 'stand', P = Object.assign(pose(a, t + (o.a0 || 0)), o.pose || {}); // o.pose: postura lliure (motor3d)
    const sh = s.querySelector('svg.tito'); if (sh && !sh.dataset.full) { sh.querySelector('.body').style.display = 'none'; sh.querySelector('.arms').style.display = 'none'; sh.dataset.full = 1; }
    const mood = o.mood || (a === 'shiver' ? 'tired' : a === 'celebrate' ? 'happy' : a === 'faint' ? 'sleep' : a === 'fan' ? 'tired' : 'ok');
    if (window.Tito && sh) Tito.render(sh, t, o.f || 0, mood, { sweat: a === 'fan' });
    drawArm(q, 'aFr', SHL, P.hF, P.bF, UA, FA + 14, -1); drawArm(q, 'aBk', SHR, P.hB, P.bB, UA, FA + 14, 1);
    drawLeg(q, 'lL', HPL, P.fL, 1, TH, SH); drawLeg(q, 'lR', HPR, P.fR, -1, TH, SH);
    q('torso').setAttribute('transform', `rotate(${P.lean} 200 616)`);
    q('headW').setAttribute('transform', `translate(0 9) rotate(${S(t * 1.3) * 1.5 + P.hr} 200 330)`);
    const sy = P.sy || 1; q('all').setAttribute('transform', `translate(${P.x} ${P.y}) rotate(${P.rot} 200 ${a === 'faint' ? 880 : 620}) translate(200 880) scale(${(1 / sy) ** .5} ${sy}) translate(-200 -880)`);
    q('shadow').setAttribute('rx', 118 * (1 - cl(-P.y / 300))); q('shadow').setAttribute('transform', `translate(0 ${-P.y})`);
    q('shiv').setAttribute('opacity', a === 'shiver' ? .5 + .5 * S(t * 20) : 0);
    q('drops').setAttribute('opacity', a === 'fan' ? .9 : 0); q('drops').setAttribute('transform', `translate(0 ${(t * 40) % 30})`);
  }

  window.TitoBody = { svg, render, ACTIONS: ['stand', 'walk', 'run', 'jump', 'wave', 'point', 'celebrate', 'shiver', 'fan', 'faint', 'swim', 'think', 'shrug', 'look'] };
})();
