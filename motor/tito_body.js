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

  const arm = (cls, side) => `<g class="${cls}" transform="translate(${side < 0 ? SHL[0] : SHR[0]} ${SHL[1]})">
   <path d="M0,0 L0,${UA}" stroke="${SD}" stroke-width="52" stroke-linecap="round"/>
   <path d="M0,0 L0,${UA}" stroke="${SK}" stroke-width="44" stroke-linecap="round"/>
   <g class="${cls}f" transform="translate(0 ${UA})">
    <path d="M0,0 L0,${FA}" stroke="${SD}" stroke-width="48" stroke-linecap="round"/>
    <path d="M0,0 L0,${FA}" stroke="${SK}" stroke-width="40" stroke-linecap="round"/>
    <g transform="translate(0 ${FA + 16})"><ellipse rx="28" ry="30" fill="${SK}"/><ellipse cx="${-side * 18}" cy="-8" rx="9" ry="14" fill="${SK}" transform="rotate(${side * 25} ${-side * 18} -8)"/>
     <path d="M-14,10 Q0,18 14,10" stroke="${SD}" stroke-width="3" fill="none"/></g>
   </g>
   <path d="M0,-4 L0,40" stroke="${TEE}" stroke-width="68" stroke-linecap="round"/><path d="M${side * 16},0 L${side * 16},38" stroke="${TEE2}" stroke-width="14" stroke-linecap="round" opacity=".5"/>
  </g>`;
  const leg = (cls, side) => `<g class="${cls}" transform="translate(${side < 0 ? HPL[0] : HPR[0]} ${HPL[1]})">
   <path d="M0,0 L0,${TH}" stroke="${JEAN}" stroke-width="74" stroke-linecap="round"/>
   <path d="M${side * 16},10 L${side * 12},${TH - 10}" stroke="${JEAN2}" stroke-width="6" stroke-linecap="round" opacity=".35"/>
   <g class="${cls}s" transform="translate(0 ${TH})">
    <path d="M0,0 L0,${SH}" stroke="${JEAN}" stroke-width="64" stroke-linecap="round"/>
    <path d="M${side * 14},6 L${side * 10},${SH - 18}" stroke="${JEAN2}" stroke-width="6" stroke-linecap="round" opacity=".35"/>
    <g class="${cls}p" transform="translate(0 ${SH + 8}) scale(1.25)"><path d="M${-28 + side * 4},-14 C${-28 + side * 4},-30 ${26 + side * 6},-30 ${30 + side * 18},-6 C${36 + side * 20},8 ${30 + side * 18},16 ${18 + side * 12},16 L${-26 + side * 4},16 C${-34 + side * 4},16 ${-34 + side * 4},-6 ${-28 + side * 4},-14Z" fill="${SHOE}"/>
     <path d="M${-30 + side * 4},10 L${30 + side * 16},10" stroke="${SOLE}" stroke-width="9" stroke-linecap="round"/><path d="M${-10 + side * 6},-16 L${8 + side * 8},-4" stroke="${TEE}" stroke-width="7" stroke-linecap="round"/></g>
   </g></g>`;

  function svg(w, o = {}) {
    const head = window.Tito ? Tito.svg(400, { organ: o.organ }) : '';
    return `<svg class="titoB" width="${w}" height="${w * 2.4}" viewBox="0 0 400 960" style="overflow:visible">
<g class="all">
 <ellipse class="shadow" cx="200" cy="884" rx="118" ry="16" fill="#000" opacity=".18"/>
 ${leg('lL', -1)}${leg('lR', 1)}
 <g class="torso">
  ${arm('aBk', 1)}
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
  ${arm('aFr', -1)}
 </g>
 <g class="fx"><path class="shiv" d="M96,470 l-14,8 l14,8 M304,470 l14,8 l-14,8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity="0"/>
  <g class="drops" opacity="0"><path d="M120,300 c-6,10 -6,18 0,18 c6,0 6,-8 0,-18Z M286,280 c-6,10 -6,18 0,18 c6,0 6,-8 0,-18Z" fill="#9FE8FF"/></g></g>
</g></svg>`;
  }
  // postura per acció i temps: angles en graus (+ = gir horari). Braç a 0 = penja avall.
  function pose(a, t) {
    const P = { y: 0, lean: 0, x: 0, aF: [10, -8], aB: [-10, 8], lL: [0, 0], lR: [0, 0], fL: 0, fR: 0, rot: 0 };
    const br = S(t * 2.2);
    switch (a) {
      case 'walk': { const p = t * 5.2, s = S(p), c = Math.cos(p); P.lL = [s * 22, Math.max(0, -c) * 30 + 4]; P.lR = [-s * 22, Math.max(0, c) * 30 + 4]; P.aF = [-s * 20, -18]; P.aB = [-s * 20, 18]; P.y = -Math.abs(Math.cos(p)) * 8; P.lean = 2; break; }
      case 'run': { const p = t * 9, s = S(p), c = Math.cos(p); P.lL = [s * 42, 30 + Math.max(0, -c) * 55]; P.lR = [-s * 42, 30 + Math.max(0, c) * 55]; P.aF = [-s * 40, -85]; P.aB = [-s * 40, 85]; P.y = -Math.abs(Math.cos(p)) * 22 + 10; P.lean = 9; break; }
      case 'jump': { const p = (t * 1.1) % 1, h = S(p * PI); P.y = -h * 150 + (p < .15 ? (1 - p / .15) * 20 : 0); const k = 1 - h; P.lL = [8, 50 * k + 12]; P.lR = [-8, 50 * k + 12]; P.aF = [70 + 60 * h, -20]; P.aB = [-70 - 60 * h, 20]; break; }
      case 'wave': P.aB = [-150, -25 + S(t * 9) * 25]; P.aF = [12, -10]; P.rot = S(t * 1.5) * 2; break;
      case 'point': P.aB = [-92, -4]; P.aF = [14, -12]; P.lean = -2; break;
      case 'celebrate': { const h = Math.abs(S(t * 4.5)); P.aF = [155, 18]; P.aB = [-155, -18]; P.y = -h * 45; P.lL = [10, 20 * h]; P.lR = [-10, 20 * h]; break; }
      case 'shiver': { const j = S(t * 55) * 3; P.aF = [-28, -118]; P.aB = [28, 118]; P.x = j; P.lL = [4, 6]; P.lR = [-4, 6]; P.y = 6; P.lean = 3; break; }
      case 'fan': P.aB = [-128, -112 + S(t * 14) * 18]; P.aF = [18, -14]; P.lean = 2; break;
      case 'swim': { const p = t * 4; P.aF = [S(p) * 150, -20]; P.aB = [-S(p + PI) * 150, 20]; P.lL = [S(p * 2) * 15, 10]; P.lR = [-S(p * 2) * 15, 10]; P.rot = S(p) * 3; break; }
      case 'think': P.aB = [-28, -150]; P.aF = [-30, -100]; P.lean = 3; P.rot = 2; break;
      case 'shrug': { const h = cl(S(t * 3) * 1.4); P.aF = [40 + h * 20, -70]; P.aB = [-40 - h * 20, 70]; P.y = -h * 6; break; }
      case 'look': P.aB = [-160, -150]; P.aF = [10, -8]; P.lean = -3; break; // mà a la visera
      case 'faint': { const p = cl((t % 3.2) / 1.4), e = p * p * (3 - 2 * p); P.rot = e * 82; P.y = e * 250; P.aF = [20 + e * 60, -10]; P.aB = [-20 - e * 60, 10]; P.lL = [e * 10, e * 25]; P.lR = [-e * 6, e * 15]; break; }
      default: P.aF = [10 + br * 2, -8]; P.aB = [-10 - br * 2, 8]; P.y = br * 2;
    }
    return P;
  }
  function render(s, t, o = {}) {
    if (!s) return;
    const q = c => s.querySelector('.' + c), a = o.action || 'stand', P = pose(a, t + (o.a0 || 0));
    const sh = s.querySelector('svg.tito'); if (sh && !sh.dataset.full) { sh.querySelector('.body').style.display = 'none'; sh.querySelector('.arms').style.display = 'none'; sh.dataset.full = 1; }
    const mood = o.mood || (a === 'shiver' ? 'tired' : a === 'celebrate' ? 'happy' : a === 'faint' ? 'sleep' : a === 'fan' ? 'tired' : 'ok');
    if (window.Tito && sh) Tito.render(sh, t, o.f || 0, mood, { sweat: a === 'fan' });
    const R = (c, xy, ang) => q(c).setAttribute('transform', `translate(${xy[0]} ${xy[1]}) rotate(${ang})`);
    R('aFr', SHL, P.aF[0]); q('aFrf').setAttribute('transform', `translate(0 ${UA}) rotate(${P.aF[1]})`);
    R('aBk', SHR, P.aB[0]); q('aBkf').setAttribute('transform', `translate(0 ${UA}) rotate(${P.aB[1]})`);
    R('lL', HPL, P.lL[0]); q('lLs').setAttribute('transform', `translate(0 ${TH}) rotate(${-P.lL[1]})`); q('lLp').setAttribute('transform', `translate(0 ${SH + 8}) scale(1.25) rotate(${P.lL[1] * .5 - P.lL[0] * .6})`);
    R('lR', HPR, P.lR[0]); q('lRs').setAttribute('transform', `translate(0 ${TH}) rotate(${P.lR[1]})`); q('lRp').setAttribute('transform', `translate(0 ${SH + 8}) scale(1.25) rotate(${-P.lR[1] * .5 - P.lR[0] * .6})`);
    q('torso').setAttribute('transform', `rotate(${P.lean} 200 616)`);
    q('headW').setAttribute('transform', `translate(0 -22) rotate(${S(t * 1.3) * 1.5 + (a === 'think' ? 6 : 0)} 200 330)`);
    q('all').setAttribute('transform', `translate(${P.x} ${P.y}) rotate(${P.rot} 200 ${a === 'faint' ? 900 : 620})`);
    q('shadow').setAttribute('rx', 118 * (1 - cl(-P.y / 300)) ); q('shadow').setAttribute('transform', `translate(0 ${-P.y})`);
    q('shiv').setAttribute('opacity', a === 'shiver' ? .5 + .5 * S(t * 20) : 0);
    q('drops').setAttribute('opacity', a === 'fan' ? .9 : 0); q('drops').setAttribute('transform', `translate(0 ${(t * 40) % 30})`);
  }
  window.TitoBody = { svg, render, ACTIONS: ['stand', 'walk', 'run', 'jump', 'wave', 'point', 'celebrate', 'shiver', 'fan', 'faint', 'swim', 'think', 'shrug', 'look'] };
})();
