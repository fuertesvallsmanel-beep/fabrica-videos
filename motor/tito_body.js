// ⚠ EN DESENVOLUPAMENT: NO es fa servir als vídeos fins que el Manel l'aprovi (6/12/2026). Pendent: articulacions suaus (IK, sense aspecte de joguina) i vistes de perfil i tres quarts.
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
  const arm = (cls) => limb(cls, SD, SK, 50, 42, `<path class="${cls}sl" fill="none" stroke="${TEE}" stroke-width="66" stroke-linecap="round"/><path class="${cls}sl2" fill="none" stroke="${TEE2}" stroke-width="14" stroke-linecap="round" opacity=".45"/>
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
  <g class="headW" transform="translate(0 -22)">${head}</g>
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
      case 'jump': { const p = (t * 1.1) % 1, h = S(p * PI), sq = p < .14 ? 1 - p / .14 : 0; P.y = -h * 150 + sq * 22; const k = h > .2 ? 14 * h : 30 * sq; P.fL = [4, 236 - k]; P.fR = [-4, 236 - k]; P.hF = [-150 * h - 30, 30 - 110 * h]; P.hB = [150 * h + 30, 30 - 110 * h]; P.bF = -1; P.bB = 1; break; }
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
    const { E, T } = ik(A, [A[0] + H[0], A[1] + H[1]], l1, l2, bend), d = qd(A, E, T);
    q(c + 'o').setAttribute('d', d); q(c + 'i').setAttribute('d', d);
    q(c + 'sl').setAttribute('d', sub(A, E, T, 0, .2)); q(c + 'sl2').setAttribute('d', sub(A, E, T, .02, .18));
    const p = along(A, E, T, .97), ang = Math.atan2(T[1] - p[1], T[0] - p[0]) * 180 / PI - 90;
    q(c + 'h').setAttribute('transform', `translate(${(T[0] + (T[0] - p[0]) * 4).toFixed(1)} ${(T[1] + (T[1] - p[1]) * 4).toFixed(1)}) rotate(${ang.toFixed(1)}) scale(${side} 1)`);
  }
  function drawLeg(q, c, A, F, bend, l1, l2) {
    const { E, T } = ik(A, [A[0] + F[0], A[1] + F[1]], l1, l2, bend), d = qd(A, E, T);
    q(c + 'o').setAttribute('d', d); q(c + 'i').setAttribute('d', d); q(c + 'st').setAttribute('d', sub(A, E, T, .05, .9));
    const p = along(A, E, T, .9), ang = Math.atan2(T[1] - p[1], T[0] - p[0]) * 180 / PI - 90;
    q(c + 'p').setAttribute('transform', `translate(${T[0].toFixed(1)} ${(T[1] + 14).toFixed(1)}) rotate(${(ang * .4).toFixed(1)}) scale(${bend > 0 ? -1.2 : 1.2} 1.2)`);
  }
  function render(s, t, o = {}) {
    if (!s) return;
    const q = c => s.querySelector('.' + c), a = o.action || 'stand', P = pose(a, t + (o.a0 || 0));
    const sh = s.querySelector('svg.tito'); if (sh && !sh.dataset.full) { sh.querySelector('.body').style.display = 'none'; sh.querySelector('.arms').style.display = 'none'; sh.dataset.full = 1; }
    const mood = o.mood || (a === 'shiver' ? 'tired' : a === 'celebrate' ? 'happy' : a === 'faint' ? 'sleep' : a === 'fan' ? 'tired' : 'ok');
    if (window.Tito && sh) Tito.render(sh, t, o.f || 0, mood, { sweat: a === 'fan' });
    drawArm(q, 'aFr', SHL, P.hF, P.bF, UA, FA + 14, -1); drawArm(q, 'aBk', SHR, P.hB, P.bB, UA, FA + 14, 1);
    drawLeg(q, 'lL', HPL, P.fL, 1, TH, SH); drawLeg(q, 'lR', HPR, P.fR, -1, TH, SH);
    q('torso').setAttribute('transform', `rotate(${P.lean} 200 616)`);
    q('headW').setAttribute('transform', `translate(0 -22) rotate(${S(t * 1.3) * 1.5 + P.hr} 200 330)`);
    q('all').setAttribute('transform', `translate(${P.x} ${P.y}) rotate(${P.rot} 200 ${a === 'faint' ? 880 : 620})`);
    q('shadow').setAttribute('rx', 118 * (1 - cl(-P.y / 300))); q('shadow').setAttribute('transform', `translate(0 ${-P.y})`);
    q('shiv').setAttribute('opacity', a === 'shiver' ? .5 + .5 * S(t * 20) : 0);
    q('drops').setAttribute('opacity', a === 'fan' ? .9 : 0); q('drops').setAttribute('transform', `translate(0 ${(t * 40) % 30})`);
  }

  // ── VISTA DE PERFIL (pas 2): mira a la dreta; amb flip:true, a l'esquerra. Cap dibuixat de nou en el mateix estil.
  const HR = '#2A1A13', HR2 = '#5B3B29';
  function svgSide(w, o = {}) {
    const fl = o.flip ? 'translate(400 0) scale(-1 1)' : '';
    return `<svg class="titoB titoS" width="${w}" height="${w * 2.4}" viewBox="0 0 400 960" style="overflow:visible"><g transform="${fl}"><g class="all">
 <ellipse class="shadow" cx="200" cy="884" rx="96" ry="14" fill="#000" opacity=".18"/>
 ${limb('lgB', '#0B0F4A', '#10155A', 66, 60, `<g class="lgBp"><path d="M-22,-14 C-22,-30 18,-30 34,-10 C50,4 46,18 30,18 L-22,18 C-30,18 -30,-6 -22,-14Z" fill="#C9CEE8"/><path d="M-24,12 L44,12" stroke="#9FA8D6" stroke-width="10" stroke-linecap="round"/></g>`)}
 ${limb('amB', '#B4704C', '#D69670', 46, 38, `<path class="amBsl" fill="none" stroke="${TEE2}" stroke-width="60" stroke-linecap="round"/><g class="amBh"><ellipse rx="22" ry="25" fill="#D69670"/></g>`)}
 <g class="torso">
  <path d="M150,596 L250,596 L250,650 C222,664 176,664 150,650Z" fill="${JEAN}"/><path d="M150,604 L250,604" stroke="${INK}" stroke-width="10" opacity=".35"/>
  <path d="M188,300 L188,388 L232,388 L232,300Z" fill="${SK}"/><path d="M192,320 C204,338 218,334 228,318 L228,352 C214,362 202,362 192,354Z" fill="${SD}" opacity=".7"/>
  <path d="M152,404 C150,380 170,366 206,364 C240,366 260,382 262,408 L258,566 C256,598 238,616 206,616 C174,616 154,598 152,566Z" fill="${TEE}"/>
  <path d="M152,404 C150,380 168,368 186,366 C170,420 168,520 176,612 C160,604 152,590 152,566Z" fill="${TEE2}" opacity=".5"/>
  <path d="M236,372 C250,380 258,394 260,410" fill="none" stroke="${TEE3}" stroke-width="7" stroke-linecap="round" opacity=".6"/>
  <path d="M206,366 C214,384 236,386 246,370" fill="none" stroke="${TEE2}" stroke-width="10" stroke-linecap="round"/>
  <path d="M238,374 L254,470" stroke="#FFD60A" stroke-width="11" stroke-linecap="round"/>
  <g transform="translate(258 500) rotate(6) scale(.42 .78)"><rect x="-40" y="-30" width="80" height="64" rx="9" fill="#fff"/><rect x="-40" y="-30" width="80" height="20" rx="9" fill="#2B3FE6"/></g>
  <g class="headS" transform="translate(0 -4)">
   <path d="M196,282 C198,318 214,330 236,330 C252,330 264,322 268,312 L270,298Z" fill="${SK}"/>
   <path class="faceS" d="M118,190 C114,116 162,78 214,80 C262,82 292,116 292,168 C292,186 296,200 304,214 C312,228 312,236 300,240 C296,250 298,262 290,270 C288,282 280,292 278,302 C274,320 256,330 230,330 C196,330 168,318 148,296 C128,272 120,230 118,190Z" fill="${SK}"/>
   <path d="M148,296 C168,318 196,330 230,330 C210,322 186,306 172,286Z" fill="${SD}" opacity=".35"/>
   <path d="M292,152 C302,96 262,54 208,52 C148,50 104,96 106,170 C106,210 114,240 134,258 C146,252 154,238 162,222 C172,204 192,192 212,182 C238,170 266,164 292,152Z" fill="${HR}"/>
   <path d="M124,224 C120,190 128,156 150,128" fill="none" stroke="${HR2}" stroke-width="6" stroke-linecap="round" opacity=".7"/>
   <path d="M212,186 C206,196 204,206 205,216" fill="none" stroke="${HR}" stroke-width="10" stroke-linecap="round"/>
   <path d="M286,262 C278,264 270,262 266,256" fill="none" stroke="#9E5B3E" stroke-width="3.5" stroke-linecap="round"/>
   <path d="M290,214 C300,226 304,234 296,240 C290,242 284,238 282,234" fill="none" stroke="${SD}" stroke-width="5" stroke-linecap="round"/>
   <g transform="translate(186 230)"><path d="M-6,-34 C-30,-36 -38,-8 -30,14 C-24,30 -6,32 0,24 C-12,16 -14,-12 -6,-34Z" fill="${SK}"/><path d="M-6,-34 C-30,-36 -38,-8 -30,14 C-24,30 -6,32 0,24" fill="none" stroke="${SD}" stroke-width="5"/><path d="M-14,-12 C-22,-2 -20,10 -12,14" fill="none" stroke="${SD}" stroke-width="4" stroke-linecap="round"/></g>
   <ellipse class="ckS" cx="252" cy="262" rx="16" ry="9" fill="#F08A80" opacity=".3"/>
   <g transform="translate(262 214)"><path d="M-16,0 C-10,-13 12,-13 20,-2 C12,12 -10,12 -16,0Z" fill="#fff"/><g class="irisS"><circle cx="8" r="9.5" fill="#6B3F22"/><circle cx="10" r="5" fill="#140B07"/><circle cx="12" cy="-3" r="2.6" fill="#fff"/></g>
    <path class="lidS" fill="${SK}"/><path class="lashS" fill="none" stroke="#2E1A12" stroke-width="5" stroke-linecap="round"/></g>
   <path class="browS" fill="${HR}"/>
   <path class="mouthS" fill="none" stroke="#8E3B3B" stroke-width="6" stroke-linecap="round"/>
   <ellipse class="openS" cx="280" cy="286" rx="0" ry="0" fill="#6E1E2A"/>
   <path d="M116,196 C98,112 146,58 210,54 C268,52 304,92 296,160 C286,132 262,116 234,114 C222,138 186,152 156,146 C146,166 132,182 116,196Z" fill="${HR}"/>
   <path d="M150,146 C168,100 214,78 262,90 C292,98 304,122 300,146 C288,118 262,104 236,108Z" fill="${HR}"/>
   <path d="M262,90 C292,78 316,92 318,112 C302,100 286,102 276,110Z" fill="${HR}"/>
   <path d="M170,124 C188,98 222,86 256,94" fill="none" stroke="${HR2}" stroke-width="8" stroke-linecap="round"/>
   <path class="sweatS" d="M292,140 C298,158 308,168 296,180 C284,186 274,174 280,160Z" fill="#9EE7FF" stroke="#fff" stroke-width="2.5" opacity="0"/>
  </g>
 </g>
 ${limb('lgF', JEAN2, JEAN, 72, 66, `<g class="lgFp"><path d="M-22,-14 C-22,-30 18,-30 34,-10 C50,4 46,18 30,18 L-22,18 C-30,18 -30,-6 -22,-14Z" fill="${SHOE}"/><path d="M-24,12 L44,12" stroke="${SOLE}" stroke-width="10" stroke-linecap="round"/><path d="M0,-20 L16,-8" stroke="${TEE}" stroke-width="7" stroke-linecap="round"/></g>`)}
 ${limb('amF', SD, SK, 50, 42, `<path class="amFsl" fill="none" stroke="${TEE}" stroke-width="66" stroke-linecap="round"/><g class="amFh"><g transform="translate(0 -6)"><path d="M-6,18 L-6,42 M6,18 L6,44" stroke="${SD}" stroke-width="13" stroke-linecap="round"/><path d="M-6,18 L-6,42 M6,18 L6,44" stroke="${SK}" stroke-width="9" stroke-linecap="round"/><path d="M-18,-8 C-18,-20 18,-20 18,-8 L18,18 C18,26 -18,26 -18,18Z" fill="${SK}"/><path d="M12,2 L22,16" stroke="${SD}" stroke-width="14" stroke-linecap="round"/><path d="M12,2 L22,16" stroke="${SK}" stroke-width="10" stroke-linecap="round"/></g></g>`)}
</g></g></svg>`;
  }
  // de perfil: x positiu = endavant. Espatlla i maluc al mateix x (el cos es veu de costat).
  const SHS = [206, 400], HPS = [204, 612];
  function poseSide(a, t) {
    const P = { y: 0, lean: 0, hF: [10, 200], hB: [-10, 200], fF: [0, 236], fB: [0, 236], mood: null };
    const br = S(t * 2.2);
    if (a === 'walk') { const p = t * 5.2, s = S(p), c = Math.cos(p);
      P.fF = [s * 70, 236 - Math.max(0, c) * 34]; P.fB = [-s * 70, 236 - Math.max(0, -c) * 34]; P.hF = [-s * 66, 190 - Math.abs(s) * 10]; P.hB = [s * 66, 190 - Math.abs(s) * 10]; P.y = -Math.abs(s) * 8 + 4; P.lean = 3; }
    else if (a === 'run') { const p = t * 8.5, s = S(p), c = Math.cos(p);
      P.fF = [s * 110 + 10, 222 - Math.max(0, c) * 90]; P.fB = [-s * 110 + 10, 222 - Math.max(0, -c) * 90]; P.hF = [-s * 90 + 40, 120 - Math.max(0, -s) * 40]; P.hB = [s * 90 + 40, 120 - Math.max(0, s) * 40]; P.y = -Math.abs(c) * 20 + 10; P.lean = 12; }
    else if (a === 'jump') { const p = (t * 1.1) % 1, h = S(p * PI), sq = p < .14 ? 1 - p / .14 : 0; P.y = -h * 150 + sq * 22; P.fF = [20 * h + 10, 236 - 50 * h - 30 * sq]; P.fB = [-10, 236 - 30 * h - 30 * sq]; P.hF = [90 + 40 * h, -60 * h + 40]; P.hB = [60 + 30 * h, -40 * h + 60]; P.lean = 4; }
    else if (a === 'faint') { const e = cl((t % 3.2) / 1.4); P.lean = -e * 80; P.y = e * 220; P.hF = [-40 * e, 200]; P.hB = [-30 * e, 200]; P.mood = 'sleep'; }
    else { P.hF = [8, 200 - br * 1.5]; P.hB = [-8, 200 - br * 1.5]; P.y = br * 1.5; }
    return P;
  }
  function renderSide(s, t, o = {}) {
    const q = c => s.querySelector('.' + c), a = o.action || 'stand', P = poseSide(a, t + (o.a0 || 0));
    const mood = o.mood || P.mood || (a === 'run' ? 'ok' : 'ok'), f = o.f || 0;
    const leg = (c, F, bend, k) => { const { E, T } = ik(HPS, [HPS[0] + F[0], HPS[1] + F[1]], TH, SH, bend), d = qd(HPS, E, T); q(c + 'o').setAttribute('d', d); q(c + 'i').setAttribute('d', d);
      const pz = along(HPS, E, T, .9), ang = Math.atan2(T[1] - pz[1], T[0] - pz[0]) * 180 / PI - 90; q(c + 'p').setAttribute('transform', `translate(${T[0].toFixed(1)} ${(T[1] + 14).toFixed(1)}) rotate(${(ang * .6).toFixed(1)}) scale(1.2)`); };
    const armS = (c, H) => { const { E, T } = ik(SHS, [SHS[0] + H[0], SHS[1] + H[1]], UA, FA + 14, 1), d = qd(SHS, E, T); q(c + 'o').setAttribute('d', d); q(c + 'i').setAttribute('d', d); q(c + 'sl').setAttribute('d', sub(SHS, E, T, 0, .2));
      const pz = along(SHS, E, T, .97), ang = Math.atan2(T[1] - pz[1], T[0] - pz[0]) * 180 / PI - 90; q(c + 'h').setAttribute('transform', `translate(${(T[0] + (T[0] - pz[0]) * 4).toFixed(1)} ${(T[1] + (T[1] - pz[1]) * 4).toFixed(1)}) rotate(${ang.toFixed(1)})`); };
    leg('lgF', P.fF, -1); leg('lgB', P.fB, -1); armS('amF', P.hF); armS('amB', P.hB);
    const tilt = `rotate(${P.lean} 204 612)`; q('torso').setAttribute('transform', tilt); q('amF').setAttribute('transform', tilt); q('amB').setAttribute('transform', tilt);
    q('all').setAttribute('transform', `translate(0 ${P.y})`); q('shadow').setAttribute('transform', `translate(0 ${-P.y})`);
    q('headS').setAttribute('transform', `translate(0 -4) rotate(${S(t * 1.3) * 1.5 - P.lean * .3} 220 330)`);
    // cara de perfil
    const sleep = mood === 'sleep', shock = mood === 'shock', happy = mood === 'happy', angry = mood === 'angry';
    let open = sleep ? 0 : shock ? 1 : happy ? .8 : 1 - f * .6; const bp = (t * .85) % 3.4; if (!sleep && bp < .16) open = Math.min(open, Math.abs(bp - .08) / .08 * open);
    const yb = lerp(12, -13, open); q('lidS').setAttribute('d', `M-18,-16 L22,-16 L22,0 C12,${yb} -10,${yb} -18,0Z`); q('lashS').setAttribute('d', `M-16,0 C-8,${yb} 12,${yb} 20,0`);
    const bo = angry ? 6 : shock ? -10 : f * 4; q('browS').setAttribute('d', `M244,${184 + bo} Q262,${172 + (angry ? 8 : shock ? -6 : 0)} 282,${180 + (angry ? -2 : bo)} L282,${188 + (angry ? -2 : bo)} Q262,${181 + (angry ? 8 : shock ? -6 : 0)} 244,${192 + bo}Z`);
    const cv = happy ? 10 : angry ? -6 : sleep ? 2 : lerp(4, -8, f), oy = shock ? 1 : (a === 'run' ? .35 : 0);
    q('mouthS').setAttribute('d', `M262,286 Q278,${286 + cv} 290,${282 - cv * .3}`); q('mouthS').setAttribute('opacity', oy > .5 ? 0 : 1);
    q('openS').setAttribute('rx', 8 * oy); q('openS').setAttribute('ry', 12 * oy); q('sweatS').setAttribute('opacity', f > .55 ? .95 : 0);
  }
  window.TitoBody = { svg, render, svgSide, renderSide, ACTIONS: ['stand', 'walk', 'run', 'jump', 'wave', 'point', 'celebrate', 'shiver', 'fan', 'faint', 'swim', 'think', 'shrug', 'look'] };
})();
