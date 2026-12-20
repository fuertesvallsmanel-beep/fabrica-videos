// Cuerpo al Límite — escenes pròpies dels Shorts S01 (20/12/2026). Pensades en vertical natiu (1080×1920; contingut entre y 380 i 1530);
// en horitzontal es veuen, però sense provar. Regles de moviment: preparació (anticipació), rebot (back.out) i seguiment (oscil·lació que s'apaga).
// teclea (POV del mòbil: els dits freds no encerten «ayuda»; fase ganxo | bucle) · vasos (el cos tanca les «claus de pas» de mans i peus)
// pelicula (com ho pinten les pel·lícules: es congela en 1 s) · oxigeno (anell d'O₂ al cap i línia 0–15 s fins al desmai)
// despierto (24 h despert al pàrquing, amb les claus; fase ganxo | llaves) · alcoholimetro (rendímetre 0,05 → 0,10 «¡El doble!»)
(function () {
  const M = window.Motor, S = M.S, { E, eo, eio, prog, lerp, clamp } = M.h;
  const { P, FD, SHD, VERT, px, hash, beatsOf, headTimes, heads, headsTL, blk, svg, mk2, grid, titoBox, LAY, titoAnim } = window.FRIO;
  const INK = '#0B0F4A', SK = '#EBAA80', SD = '#C98058', ICE = '#CFE6FF';
  const organ = (n, x, y, w, h) => window.OrganArt && OrganArt.has(n) ? OrganArt.svg(n, w, h, `x="${x}" y="${y}"`) : '';
  const H3 = (sc, d) => headTimes(sc, (sc.heads || []).length, d);
  const hexa = h => [1, 3, 5].map(i => parseInt(h.substr(i, 2), 16));
  const mix = (a, b, u) => { const A = hexa(a), Bc = hexa(b); return '#' + A.map((x, i) => Math.round(lerp(x, Bc[i], clamp(u))).toString(16).padStart(2, '0')).join(''); };
  const bk = (u, s = 1.9) => { u = clamp(u); const c = s + 1; return 1 + c * Math.pow(u - 1, 3) + s * Math.pow(u - 1, 2); }; // back.out determinista
  const settle = (lt, t0, amp, f = 9, k = 4) => lt < t0 ? 0 : amp * Math.exp(-(lt - t0) * k) * Math.sin((lt - t0) * f); // seguiment que s'apaga
  const stars = (W, H, n, seed) => [...Array(n)].map((_, i) => `<circle class="st" cx="${px(hash(i, seed) * W)}" cy="${px(hash(seed, i + 1) * H)}" r="${px(1.6 + hash(i, i + seed) * 3)}" fill="#fff" opacity="${px(.25 + .6 * hash(i * 3, seed))}"/>`).join('');
  function spaceBG(el, W, H, V) { el.style.background = `radial-gradient(${W}px ${H}px at 40% 35%,#1A2399,#070B45 75%)`;
    const ex = W / 2, ey = V ? H + 560 : H + 760, er = V ? 960 : 1150, g = E('div', 'position:absolute;inset:0');
    g.innerHTML = svg(W, H, `${stars(W, H, V ? 90 : 120, 7)}<defs><radialGradient id="s1eg" cx="50%" cy="20%" r="80%"><stop offset="0" stop-color="#5B8CFF"/><stop offset=".55" stop-color="#2B3FE6"/><stop offset="1" stop-color="#0C1170"/></radialGradient></defs>
      <circle cx="${ex}" cy="${ey}" r="${er + 30}" fill="${P.cyan}" opacity=".16"/><circle cx="${ex}" cy="${ey}" r="${er}" fill="url(#s1eg)"/>
      <path d="M${ex - 420},${ey - er + 120} q130,-46 270,-8 q90,26 210,-6" stroke="#fff" stroke-width="26" fill="none" opacity=".3" stroke-linecap="round"/><path d="M${ex + 60},${ey - er + 40} q110,-24 230,14" stroke="#fff" stroke-width="20" fill="none" opacity=".26" stroke-linecap="round"/>`);
    el.appendChild(g); return g; }
  const twinkle = (g, lt) => g.querySelectorAll('.st').forEach((s, i) => { if (i % 4 === 0) s.setAttribute('opacity', px(.25 + .55 * (.5 + .5 * Math.sin(lt * (2 + hash(i, 2) * 3) + i)))); });

  // =============================================================================================
  // TECLEA: POV del Tito. El mòbil (xat amb el Laboratorio), els dos polzes freds que tremolen i no encerten les tecles,
  // gebre que creix a les cantonades i neu. fase ganxo: «a» → «ayuno» (corrector) · fase bucle: esborra fins a «a» (enllaça amb el principi)
  const KB = ['QWERTYUIOP', 'ASDFGHJKLÑ', 'ZXCVBNM'];
  const KEYS = (() => { const o = {}; KB.forEach((row, r) => row.split('').forEach((ch, c) => { o[ch] = [38.5 + (r === 2 ? 1.5 * 69 : 0) + c * 69 + 31, 846 + r * 90 + 39, 62]; })); o['⌫'] = [38.5 + 8.5 * 69 + 8 + 45, 1026 + 39, 90]; return o; })();
  const SUG = { 'a': ['al', 'a', 'ay'], 'ay': ['ayer', 'ay', 'aya'], 'ayi': ['ayer', 'ayi', 'ají'], 'ayt': ['ayer', 'ayt', 'aya'], 'ayu': ['ayunas', 'ayuno', 'ayu'], 'ayus': ['ayunas', 'ayuno', 'ayus'], 'ayun': ['ayunas', 'ayuno', 'ayun'], 'ayuno': ['ayunas', 'ayuno', 'ayunar'] };
  const SCRIPT = {
    ganxo: { init: 'a', n: 4.4, ev: [[.3, 'Y', 'ay'], [.75, 'I', 'ayi', 'err'], [1.2, '⌫', 'ay'], [1.65, 'T', 'ayt', 'err'], [2.1, '⌫', 'ay'], [2.55, 'U', 'ayu'], [3.0, 'S', 'ayus', 'err'], [3.45, '', 'ayuno', 'ac']] },
    bucle: { init: 'ayuno', n: 4.8, ev: [[.3, '⌫', 'ayun'], [.62, '⌫', 'ayu'], [.94, '⌫', 'ay'], [1.26, '⌫', 'a'], [2.0, 'Y', 'ay'], [2.55, 'I', 'ayi', 'err'], [3.1, '⌫', 'ay'], [3.65, '⌫', 'a']] } };
  const frostCorner = (x, y, sx, sy, seed) => `<g class="fc" data-x="${x}" data-y="${y}">${[...Array(8)].map((_, i) => { const a = (i / 7) * Math.PI / 2, L = 90 + 150 * hash(i, seed), ex = x + sx * Math.cos(a) * L, ey = y + sy * Math.sin(a) * L;
      const br = [.45, .7].map(f => { const bx = x + sx * Math.cos(a) * L * f, by = y + sy * Math.sin(a) * L * f, b = a + (hash(i, f * 10) > .5 ? .6 : -.6), l2 = L * .28; return `M${px(bx)},${px(by)} L${px(bx + sx * Math.cos(b) * l2)},${px(by + sy * Math.sin(b) * l2)}`; }).join(' ');
      return `<path d="M${x},${y} L${px(ex)},${px(ey)} ${br}" stroke="#fff" stroke-width="${i % 2 ? 4 : 6}" stroke-linecap="round" fill="none" opacity=".85"/>`; }).join('')}<path d="M${x},${y} m${sx * 8},${sy * 8} l${sx * 46},0 l${-sx * 46},${sy * 46}Z" fill="#fff" opacity=".7"/></g>`;
  S.teclea = (sc) => { const fase = sc.fase === 'bucle' ? 'bucle' : 'ganxo', SCR = SCRIPT[fase];
    return mk2(sc, {
      dom: (el, W, H, V) => { el.style.background = `radial-gradient(${W}px ${H * .7}px at 50% 42%,#2B3FE6,#0C1170 72%,#070B45)`;
        const back = E('div', 'position:absolute;inset:0'); back.innerHTML = svg(W, H, [...Array(40)].map((_, i) => `<circle class="fb" r="${px(3 + hash(i, 4) * 4)}" fill="#fff" opacity="${px(.25 + .3 * hash(i, 5))}"/>`).join('')); el.appendChild(back);
        const keys = Object.entries(KEYS).map(([ch, [x, y, w]]) => `<g class="ky" data-c="${ch}"><rect x="${px(x - w / 2)}" y="${y - 39}" width="${w}" height="78" rx="12" fill="#fff" stroke="#B9C3E6" stroke-width="3"/><text x="${px(x)}" y="${y + 14}" text-anchor="middle" font-family="Brico" font-weight="700" font-size="${ch === '⌫' ? 40 : 38}" fill="${INK}">${ch}</text></g>`).join('');
        const thumb = (k) => `<g class="th${k}"><ellipse class="palm" rx="230" ry="190" fill="${SK}" stroke="${SD}" stroke-width="8"/><path class="tbo" stroke="${SD}" stroke-width="128" stroke-linecap="round" fill="none"/><path class="tbi" stroke="${SK}" stroke-width="112" stroke-linecap="round" fill="none"/>
          <g class="nail"><ellipse rx="30" ry="36" fill="#F6D2C0" stroke="${SD}" stroke-width="4"/>${[0, 1, 2].map(j => `<circle class="fr" cx="${-14 + j * 14}" cy="${-30 + (j % 2) * 8}" r="${7 + j * 2}" fill="#fff" opacity="0"/>`).join('')}</g></g>`;
        const ph = blk(el, 760, 1150, [580, -10, .86], [160, 392, 1], svg(760, 1150, `<rect width="760" height="1150" rx="84" fill="${INK}"/><rect x="24" y="24" width="712" height="1102" rx="62" fill="#EEF1FF"/>
          <path d="M24,86 A62,62 0 0 1 86,24 H674 A62,62 0 0 1 736,86 V186 H24Z" fill="#fff"/><rect x="300" y="40" width="160" height="34" rx="17" fill="${INK}"/>
          <circle cx="112" cy="128" r="44" fill="${P.deep}"/><path d="M100,104 h24 M106,104 v22 l-18,30 h48 l-18,-30 v-22" stroke="#fff" stroke-width="6" fill="none" stroke-linejoin="round"/>
          <text x="176" y="122" font-family="Brico" font-weight="800" font-size="42" fill="${INK}">Laboratorio</text><text x="176" y="160" font-family="Brico" font-weight="600" font-size="28" fill="#6B78C4">en línea</text>
          <rect x="56" y="236" width="500" height="112" rx="38" fill="#fff" stroke="#D5DBFF" stroke-width="3"/><text x="92" y="306" font-family="Brico" font-weight="700" font-size="44" fill="${INK}">Tito, ¿todo bien?</text>
          <text x="70" y="390" font-family="Brico" font-weight="600" font-size="26" fill="#8A94CC">02:41</text>
          <g class="fld"><rect class="fr0" x="48" y="590" width="664" height="124" rx="62" fill="#fff" stroke="${P.blue}" stroke-width="6"/><text class="tx" x="96" y="676" font-family="Brico" font-weight="800" font-size="74" fill="${INK}"></text><rect class="cur" x="100" y="612" width="7" height="80" fill="${P.blue}"/></g>
          <rect x="24" y="740" width="712" height="88" fill="#E3E7FA"/><path d="M262,756 v56 M498,756 v56" stroke="#C3CAEE" stroke-width="3"/>
          ${[0, 1, 2].map(k => `<rect class="sb${k}" x="${36 + k * 236}" y="752" width="214" height="64" rx="20" fill="none"/><text class="sg${k}" x="${143 + k * 236}" y="798" text-anchor="middle" font-family="Brico" font-weight="${k === 1 ? 800 : 600}" font-size="38" fill="${INK}"></text>`).join('')}
          <path d="M24,828 H736 V1064 A62,62 0 0 1 674,1126 H86 A62,62 0 0 1 24,1064Z" fill="#D9DEF7"/>${keys}
          <g class="frost">${frostCorner(24, 24, 1, 1, 1)}${frostCorner(736, 24, -1, 1, 2)}${frostCorner(24, 1126, 1, -1, 3)}${frostCorner(736, 1126, -1, -1, 4)}</g>
          <g class="hands">${thumb('L')}${thumb('R')}</g>`));
        ph.style.transformOrigin = '380px 1100px';
        const vig = E('div', `position:absolute;inset:0;background:radial-gradient(ellipse ${W * .62}px ${H * .55}px at 50% 46%,transparent 62%,rgba(214,236,255,.5) 100%);pointer-events:none`); el.appendChild(vig);
        const front = E('div', 'position:absolute;inset:0'); front.innerHTML = svg(W, H, [...Array(7)].map((_, i) => `<circle class="fb" r="${px(14 + hash(i, 9) * 12)}" fill="#fff" opacity=".22"/>`).join('')); el.appendChild(front);
        return { ph, back, front, vig, V }; },
      plan: d => { const k = clamp(d / SCR.n, .85, 1.25); return { k, ev: SCR.ev.map(([t, key, txt, f]) => [t * k, key, txt, f]) }; },
      build: () => {},
      tick: (lt, d, T, r) => { const q = c => r.ph.querySelector('.' + c);
        // neu: darrere (petita) i davant (flocs grans desenfocats), de biaix pel vent
        [[r.back, 1], [r.front, 2.2]].forEach(([g, z]) => g.querySelectorAll('.fb').forEach((f, i) => { const x = ((hash(i, z * 7) * 1300 + lt * (60 + 70 * hash(i, 2)) * z) % 1300) - 110, y = ((hash(z * 3, i) * 2100 + lt * (150 + 110 * hash(i, 4)) * z) % 2100) - 90;
          f.setAttribute('cx', px(x + Math.sin(lt * 1.3 + i) * 20)); f.setAttribute('cy', px(y)); }));
        // text i esdeveniments
        let txt = SCR.init, last = null; for (const e of T.ev) if (lt >= e[0]) { txt = e[2]; last = e; }
        const tx = q('tx'); tx.textContent = txt; let w = txt.length * 41; try { w = tx.getComputedTextLength(); } catch (e) {} q('cur').setAttribute('x', px(100 + w + 4)); q('cur').setAttribute('opacity', Math.floor(lt * 3.2) % 2 ? .2 : 1);
        const sg = SUG[txt] || [txt, '', '']; [0, 1, 2].forEach(k => { q('sg' + k).textContent = sg[k] || ''; });
        const acT = T.ev.find(e => e[3] === 'ac'), acU = acT ? prog(lt, acT[0] - .25, .2) - prog(lt, acT[0] + .35, .25) : 0;
        q('sb1').setAttribute('fill', acU > 0 ? `rgba(127,178,255,${px(.6 * acU)})` : 'none');
        const err = last && (last[3] === 'err' || last[3] === 'ac') ? clamp(1 - (lt - last[0]) / .45) : 0;
        q('fr0').setAttribute('stroke', err > 0 ? P.pink : P.blue); q('fr0').setAttribute('stroke-width', px(6 + 6 * err)); tx.setAttribute('fill', err > .5 ? P.pink : INK);
        q('fld').setAttribute('transform', `translate(${px(Math.sin(lt * 70) * 14 * err)} 0)`);
        r.ph.querySelectorAll('.ky').forEach(g => { const c = g.dataset.c, hit = T.ev.find(e => e[1] === c && lt >= e[0] - .02 && lt < e[0] + .16); g.querySelector('rect').setAttribute('fill', hit ? (hit[3] === 'err' ? '#FFC2D1' : P.blue) : '#fff'); });
        // polzes: cada un va a la seva tecla (s'hi prepara 0,3 s abans, rebota en arribar, prem) i tremola de fred
        const cold = fase === 'bucle' ? .9 : .7, skin = mix(SK, '#D8C6D9', cold), side = c => (KEYS[c] || [0])[0] < 380 ? 'L' : 'R';
        const REST = { L: [210, 1010], R: [560, 1020] }, BASE = { L: [-70, 1290], R: [830, 1290] };
        ['L', 'R'].forEach(s => { const mine = T.ev.filter(e => e[1] && side(e[1]) === s); let from = REST[s], to = REST[s], t0 = -1;
          for (const e of mine) { if (lt >= e[0] - .3) { from = to; const kk = KEYS[e[1]]; to = [kk[0], kk[1] + 26]; t0 = e[0] - .3; } }
          const u = t0 < 0 ? 1 : bk(prog(lt, t0, .27), 1.6), press = mine.some(e => lt > e[0] - .05 && lt < e[0] + .1) ? 1 : 0;
          const tip = [lerp(from[0], to[0], u) + Math.sin(lt * 47 + (s === 'L' ? 0 : 2)) * 7 * cold, lerp(from[1], to[1], u) + Math.cos(lt * 41 + (s === 'L' ? 1 : 3)) * 6 * cold + press * 10 - (1 - press) * 6];
          const b = BASE[s], ang = Math.atan2(tip[1] - b[1], tip[0] - b[0]), nx = tip[0] - Math.cos(ang) * 22, ny = tip[1] - Math.sin(ang) * 22, mid = [lerp(b[0], tip[0], .5) + (s === 'L' ? -30 : 30), lerp(b[1], tip[1], .5) + 20];
          const g = q('th' + s); const dd = `M${px(b[0])},${px(b[1])} Q${px(mid[0])},${px(mid[1])} ${px(tip[0])},${px(tip[1])}`; g.querySelector('.tbo').setAttribute('d', dd); g.querySelector('.tbi').setAttribute('d', dd);
          g.querySelector('.tbi').setAttribute('stroke', skin); const pm = g.querySelector('.palm'); pm.setAttribute('cx', px(b[0] + (s === 'L' ? -40 : 40))); pm.setAttribute('cy', px(b[1] + 120)); pm.setAttribute('fill', skin);
          g.querySelector('.nail').setAttribute('transform', `translate(${px(nx)} ${px(ny)}) rotate(${px(ang * 180 / Math.PI + 90)})`);
          g.querySelectorAll('.fr').forEach(f => f.setAttribute('opacity', px(.55 + .3 * cold))); });
        // gebre de les cantonades: creix a poc a poc i respira
        const gr = (fase === 'bucle' ? .85 : .55) + .25 * eio(prog(lt, 0, d)); r.ph.querySelectorAll('.fc').forEach((g, i) => { const x = +g.dataset.x, y = +g.dataset.y, s = gr * (1 + .03 * Math.sin(lt * 2 + i)); g.setAttribute('transform', `translate(${x} ${y}) scale(${px(s)}) translate(${-x} ${-y})`); });
        r.vig.style.opacity = px(.75 + .2 * Math.sin(lt * 1.7));
        r.ph.style.transform = `translate(${px(Math.sin(lt * 53) * 3 * cold)}px,${px(Math.cos(lt * 47) * 3 * cold)}px) rotate(${px(Math.sin(lt * 1.4) * 1.2)}deg)`; },
      sfx: (T, d) => { const s = [['wind:' + d.toFixed(2), 0]]; T.ev.forEach(([t, key, txt, f]) => { if (key) s.push(['click', t]); if (f === 'err') s.push(['err', t + .06]); if (f === 'ac') { s.push(['pop', t - .15]); s.push(['err', t + .05]); } }); return s; }
    }); };

  // =============================================================================================
  // VASOS: el cos com una instal·lació d'aigua. El cor (bomba) envia sang per 4 tubs a mans i peus; a la paraula «cierra» les 4 claus de pas
  // giren (una darrere l'altra), la sang de les puntes s'atura i torna al centre, les mans i els peus es tornen blau gel amb gebre i el nucli brilla (37 °C).
  S.vasos = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { el.innerHTML = grid();
      const PIPES = ['M386,346 C300,346 222,388 178,520', 'M694,346 C780,346 858,388 902,520', 'M470,606 C462,676 446,740 432,800', 'M610,606 C618,676 634,740 648,800'];
      const ext = (k) => k < 2 ? `<g class="ex" data-k="${k}" transform="translate(${k ? 902 : 178} 560)"><g class="exs"><rect x="-62" y="-34" width="124" height="104" rx="40"/>${[-42, -14, 14, 42].map((x, j) => `<rect x="${x - 12}" y="50" width="24" height="${j === 1 || j === 2 ? 80 : 66}" rx="12"/>`).join('')}<rect x="${k ? -96 : 50}" y="-6" width="46" height="26" rx="13"/></g>${[-42, -14, 14, 42].map((x, j) => `<circle class="fr" cx="${x}" cy="${j === 1 || j === 2 ? 120 : 106}" r="10" fill="#fff" opacity="0"/>`).join('')}</g>`
        : `<g class="ex" data-k="${k}" transform="translate(${k === 3 ? 648 : 432} 832)"><g class="exs"><path d="M-34,-40 h60 v52 c${k === 3 ? '46,0 70,18 70,38' : '-10,0 -10,0 -10,0'} v6 h${k === 3 ? '-120' : '-50'} v-96z" transform="${k === 2 ? 'scale(-1 1)' : ''}"/></g>${[0, 1, 2].map(j => `<circle class="fr" cx="${(k === 3 ? 1 : -1) * (40 + j * 18)}" cy="${30 - j * 4}" r="9" fill="#fff" opacity="0"/>`).join('')}</g>`;
      const b = blk(el, 1080, 960, [420, 60, .92], [0, 392, 1], svg(1080, 960, `<defs><radialGradient id="s1vg"><stop offset="0" stop-color="#FFE9A8" stop-opacity=".8"/><stop offset=".55" stop-color="#FFE9A8" stop-opacity=".25"/><stop offset="1" stop-color="#FFE9A8" stop-opacity="0"/></radialGradient></defs>
        <circle class="glow" cx="540" cy="430" r="330" fill="url(#s1vg)" opacity=".4"/>
        ${PIPES.map((d, k) => `<path class="po p${k}" d="${d}" stroke="${INK}" stroke-width="54" stroke-linecap="round" fill="none"/><path class="up" d="${d}" pathLength="100" stroke="${P.pink}" stroke-width="28" stroke-linecap="round" fill="none" stroke-dasharray="56 100"/><path class="dn" d="${d}" pathLength="100" stroke="${P.pink}" stroke-width="28" stroke-linecap="round" fill="none" stroke-dasharray="0 56 44 100"/>`).join('')}
        <g class="pt">${[...Array(24)].map(() => `<circle r="8" fill="#fff" opacity=".9"/>`).join('')}</g>
        <rect x="505" y="214" width="70" height="56" fill="#141C8A" stroke="#fff" stroke-width="8"/><circle cx="540" cy="126" r="108" fill="#141C8A" stroke="#fff" stroke-width="8"/>${organ('cerebro', 458, 64, 164, 126)}
        <rect x="372" y="262" width="336" height="352" rx="92" fill="#141C8A" stroke="#fff" stroke-width="8"/>
        <g class="hrt">${organ('corazon', 478, 300, 124, 146)}</g>
        <rect x="452" y="500" width="176" height="72" rx="36" fill="${P.yellow}"/><text x="540" y="552" text-anchor="middle" style="${FD}" font-size="50" fill="${INK}">37 °C</text>
        ${[0, 1, 2, 3].map(k => ext(k)).join('')}
        ${[0, 1, 2, 3].map(k => `<g class="vv" data-k="${k}"><g class="vw"><circle r="40" fill="${P.pink}" stroke="#fff" stroke-width="7"/>${[0, 45, 90, 135].map(a => `<path d="M0,-30 V30" stroke="#fff" stroke-width="8" stroke-linecap="round" transform="rotate(${a})"/>`).join('')}<circle r="12" fill="#fff"/></g></g>`).join('')}`));
      const hd = heads(el, sc.heads || [], [1100, 300, 660, 80], [60, 1340, 960, 76, 'center'], [P.ice2, P.cream]);
      return { b, hd, V }; },
    plan: d => { const bt = beatsOf(sc, d), h = H3(sc, d); return { h, tc: clamp(Math.max(.9, (bt[0] || 0) + 1.0), .6, d * .4), t2: Math.max(h[1] || d * .55, 1.6) }; },
    build: (tl, T, d, r) => { headsTL(tl, r.hd, (sc.heads || []).length, T.h); },
    tick: (lt, d, T, r) => { const q = s => r.b.querySelectorAll(s);
      if (!r.L) { r.L = [...q('.po')].map(p => { const L = p.getTotalLength(); return { p, L }; }); }
      const cl = [0, 1, 2, 3].map(k => eio(prog(lt, T.tc + k * .12, .45))); // tancament de cada clau
      r.L.forEach(({ p, L }, k) => { const pt = p.getPointAtLength(L * .56), u = cl[k];
        const vv = q('.vv')[k]; vv.setAttribute('transform', `translate(${px(pt.x)} ${px(pt.y)}) scale(${px(1 + .18 * Math.sin(Math.PI * u))})`);
        vv.querySelector('.vw').setAttribute('transform', `rotate(${px(-30 * prog(lt, T.tc + k * .12 - .2, .2) * (1 - u) + 225 * u + settle(lt, T.tc + k * .12 + .45, 14))})`);
        q('.dn')[k].setAttribute('stroke', mix(P.pink, '#5E7BD6', prog(lt, T.tc + k * .12 + .2, .8)));
        const ex = q('.ex')[k], cold = prog(lt, T.tc + k * .12 + .4, 1.0); ex.querySelector('.exs').setAttribute('fill', mix(SK, ICE, cold)); ex.querySelector('.exs').setAttribute('stroke', mix(SD, '#7FB2FF', cold)); ex.querySelector('.exs').setAttribute('stroke-width', 6);
        ex.querySelectorAll('.fr').forEach((f, j) => f.setAttribute('opacity', px(.9 * prog(lt, T.tc + .9 + k * .12 + j * .1, .3))));
        // glòbuls: abans surten cap a les puntes; amb la clau tancada, només circulen pel tram de dalt i tornen cap al centre
        [...q('.pt circle')].slice(k * 6, k * 6 + 6).forEach((c, i) => { const v = (lt * .42 + i / 6) % 1, sOut = v, sBack = .54 * (1 - ((lt * .6 + i / 6) % 1));
          const s = lerp(sOut, sBack, u), P0 = p.getPointAtLength(L * s), vis = u > .05 && u < .95 ? .4 : 1; c.setAttribute('cx', px(P0.x)); c.setAttribute('cy', px(P0.y)); c.setAttribute('opacity', px(.9 * vis)); }); });
      const hot = eio(prog(lt, T.t2 - .2, .8)), bpm = lerp(1.2, 1.7, hot), beat = Math.pow(Math.max(0, Math.sin(lt * Math.PI * 2 * bpm)), 6);
      r.b.querySelector('.hrt').setAttribute('transform', `translate(540 373) scale(${px(1 + .07 * beat)}) translate(-540 -373)`);
      const gl = r.b.querySelector('.glow'); gl.setAttribute('opacity', px(.35 + .5 * hot + .08 * beat)); gl.setAttribute('r', px(300 + 60 * hot + 10 * beat)); },
    sfx: (T, d) => { const s = []; for (let t = .1; t < d - .2; t += 1 / 1.4) s.push(['lub', t]); [0, 1, 2, 3].forEach(k => s.push(['click', T.tc + k * .12 + .1])); s.push(['fall', T.tc + .2]); s.push(['crack', T.tc + 1.0]); return s; }
  });

  // =============================================================================================
  // PELICULA: «así lo pintan las películas». Tira de cinema vertical (perforacions que corren), claqueta «Toma 1» que pica al segon 0,
  // el Tito sense vestit surant i girant… i en 1 s queda tancat en un bloc de gel (el tòpic). Segell final «¿De verdad?».
  S.pelicula = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { const bg = spaceBG(el, W, H, V);
      const TW = V ? 450 : 380, X = V ? 315 : 770, Y = V ? 480 : 150, tb = titoBox(TW, LAY.legs + LAY.frost); tb.style.left = X + 'px'; tb.style.top = Y + 'px'; el.appendChild(tb); // peus a y ≈ 1425, per sobre de la Terra
      const ice = E('div', `position:absolute;left:${X - 54}px;top:${Y - 30}px;width:${TW + 108}px;height:${px(840 * TW / 400 + 64)}px;border-radius:64px;box-sizing:border-box;border:8px solid rgba(255,255,255,.85);background:linear-gradient(160deg,rgba(230,244,255,.72),rgba(150,205,255,.42) 55%,rgba(230,244,255,.6));box-shadow:inset 0 0 60px rgba(255,255,255,.7);overflow:hidden`);
      ice.innerHTML = `<div style="position:absolute;left:12%;top:-10%;width:60px;height:130%;background:rgba(255,255,255,.55);transform:rotate(18deg)"></div><div style="position:absolute;left:30%;top:-10%;width:22px;height:130%;background:rgba(255,255,255,.45);transform:rotate(18deg)"></div>` + svg(TW + 108, 840 * TW / 400 + 64, [...Array(9)].map((_, i) => `<path d="M${40 + i * 62},${30 + (i % 3) * 20} l${(i % 2 ? 1 : -1) * 34},${50 + (i % 4) * 22}" stroke="#fff" stroke-width="5" opacity=".7" stroke-linecap="round"/>`).join('')); el.appendChild(ice);
      const strip = E('div', 'position:absolute;inset:0;pointer-events:none'); strip.innerHTML = svg(W, H, `<rect x="0" y="0" width="${V ? 84 : 120}" height="${H}" fill="#060936"/><rect x="${W - (V ? 84 : 120)}" y="0" width="${V ? 84 : 120}" height="${H}" fill="#060936"/>
        <g class="spr">${[...Array(Math.ceil(H / 120) + 2)].map((_, i) => `<rect x="${V ? 20 : 34}" y="${i * 120 - 120}" width="44" height="64" rx="10" fill="#D3DAFF" opacity=".75"/><rect x="${W - (V ? 64 : 78)}" y="${i * 120 - 120}" width="44" height="64" rx="10" fill="#D3DAFF" opacity=".75"/>`).join('')}</g>
        <rect x="${V ? 84 : 120}" y="0" width="5" height="${H}" fill="#fff" opacity=".25"/><rect x="${W - (V ? 89 : 125)}" y="0" width="5" height="${H}" fill="#fff" opacity=".25"/>`); el.appendChild(strip);
      const fl = E('div', 'position:absolute;inset:0;background:#000;opacity:0;pointer-events:none'); el.appendChild(fl);
      const cl = blk(el, 340, 260, [170, 250, .9], [118, 404, 1], svg(340, 260, `<g class="arm"><rect x="0" y="0" width="340" height="56" rx="10" fill="#fff"/>${[0, 1, 2, 3, 4].map(i => `<path d="M${16 + i * 68},0 l40,0 l-30,56 l-40,0z" fill="${INK}"/>`).join('')}</g>
        <rect x="0" y="66" width="340" height="190" rx="18" fill="${INK}" stroke="#fff" stroke-width="6"/><path d="M0,130 H340 M170,130 V256" stroke="#fff" stroke-width="5" opacity=".6"/>
        <text x="20" y="114" font-family="Brico" font-weight="800" font-size="38" fill="#fff">Tito en el espacio</text><text x="85" y="210" text-anchor="middle" font-family="Brico" font-weight="700" font-size="34" fill="${P.soft}">Toma</text><text x="85" y="246" text-anchor="middle" style="${FD}" font-size="40" fill="#fff">1</text>
        <text x="255" y="210" text-anchor="middle" font-family="Brico" font-weight="700" font-size="34" fill="${P.soft}">Escena</text><text x="255" y="246" text-anchor="middle" style="${FD}" font-size="40" fill="#fff">1</text>`));
      const arm = cl.querySelector('.arm'); cl.style.transformOrigin = '0 260px';
      const pill = E('div', `position:absolute;left:0;right:0;top:${V ? 1398 : 900}px;text-align:center;opacity:0`); pill.innerHTML = `<span style="display:inline-flex;align-items:center;gap:18px;padding:14px 34px 18px;border-radius:999px;background:#fff;color:${INK};font-size:${V ? 48 : 42}px;font-weight:800;box-shadow:10px 10px 0 rgba(7,11,69,.5)"><svg width="54" height="46" viewBox="0 0 54 46"><rect y="14" width="54" height="32" rx="6" fill="${INK}"/><path d="M0,10 L50,0 L52,9 L2,19Z" fill="${INK}"/></svg>Así lo pintan las películas</span>`; el.appendChild(pill);
      const stamp = E('div', `position:absolute;left:${V ? 520 : 1180}px;top:${V ? 500 : 230}px;padding:8px 30px 16px;border:10px solid ${P.pink};border-radius:24px;color:${P.pink};background:rgba(12,17,112,.9);font-size:${V ? 78 : 64}px;${FD};white-space:nowrap;opacity:0;transform:rotate(-9deg)`, '¿De verdad?'); el.appendChild(stamp);
      return { bg, tb, ice, strip, fl, cl, arm, pill, stamp, V }; },
    plan: d => { const b = beatsOf(sc, d); const tf = clamp(Math.max(b[2] != null ? b[2] + .35 : d * .55, 2.2), 1.6, d - 1.9); return { b, tf, ts: Math.max(tf + 1.0, d - 1.15) }; },
    build: (tl, T, d, r) => { tl.set(r.arm, { rotation: -24, svgOrigin: '0 56' }, 0).to(r.arm, { rotation: 0, duration: .12, ease: 'power3.in' }, .16).to(r.arm, { rotation: -3, duration: .1, yoyo: true, repeat: 1 }, .28);
      tl.to(r.cl, { x: -520, rotation: -16, duration: .45, ease: 'back.in(1.6)' }, 1.0);
      tl.fromTo(r.pill, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .35, ease: 'back.out(2.2)' }, T.tf + .25);
      tl.fromTo(r.stamp, { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .26, ease: 'power3.in' }, T.ts); },
    tick: (lt, d, T, r) => { twinkle(r.bg, lt); r.strip.querySelector('.spr').setAttribute('transform', `translate(0 ${px((lt * 260) % 120)})`);
      r.fl.style.opacity = px(.05 * hash(Math.floor(lt * 12), 3));
      const u = eio(prog(lt, T.tf, .8)), tt = Math.min(lt, T.tf + .1), ang = Math.sin(tt * 1.15) * 10 + tt * 3, dy = Math.sin(tt * 1.4) * 16;
      titoAnim(r.tb, lt < T.tf ? lt : T.tf, { mood: 'shock', fatigue: .15, puffs: false, escarcha: lt > T.tf + .3, base: `translateY(${px(dy)}px) rotate(${px(ang)}deg)` });
      r.ice.style.clipPath = `inset(${px((1 - u) * 100)}% 0 0 0 round 64px)`; r.ice.style.opacity = u > 0 ? 1 : 0;
      r.ice.style.transform = `translateY(${px(dy)}px) rotate(${px(ang)}deg) scale(${px(1 + settle(lt, T.tf + .8, .04, 16, 5))})`; r.ice.style.transformOrigin = '50% 60%'; },
    sfx: (T, d) => [['space:' + d.toFixed(2), 0], ['click', .27], ['clink', .28], ['whoosh', 1.05], ['crack', T.tf], ['crack', T.tf + .35], ['shimmer', T.tf + .5], ['stamp', T.ts + .24]]
  });

  // =============================================================================================
  // OXIGENO: el Tito sura sense vestit; un anell d'O₂ al voltant del cap es buida mentre una línia de temps 0–15 s avança
  // (zona rosa 10–15 s «desmayo»). Els ulls pesen, a la zona rosa tanca els ulls i s'inclina a poc a poc (sense res angoixant).
  S.oxigeno = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { const bg = spaceBG(el, W, H, V);
      const TW = V ? 400 : 340, X = V ? 340 : 330, Y = V ? 400 : 200, tb = titoBox(TW, LAY.legs); tb.style.left = X + 'px'; tb.style.top = Y + 'px'; el.appendChild(tb);
      const hc = [X + 201 * TW / 400, Y + 182 * TW / 400], R = TW * .44;
      const ring = E('div', 'position:absolute;inset:0;pointer-events:none'); ring.innerHTML = svg(W, H, `<g class="rg"><circle cx="${px(hc[0])}" cy="${px(hc[1])}" r="${px(R)}" fill="none" stroke="rgba(211,218,255,.2)" stroke-width="24"/>
        <circle class="ra" cx="${px(hc[0])}" cy="${px(hc[1])}" r="${px(R)}" fill="none" stroke="${P.cyan}" stroke-width="24" stroke-linecap="round" pathLength="100" stroke-dasharray="100 100" transform="rotate(-90 ${px(hc[0])} ${px(hc[1])})"/>
        <g transform="translate(${px(hc[0] + R * .72)} ${px(hc[1] - R * .72)})"><circle class="rb" r="54" fill="${P.deep}" stroke="${P.cyan}" stroke-width="8"/><text x="-4" y="16" text-anchor="middle" style="${FD}" font-size="46" fill="#fff">O</text><text x="22" y="28" text-anchor="middle" font-family="Brico" font-weight="800" font-size="26" fill="#fff">2</text></g></g>`); el.appendChild(ring);
      const BX = V ? 140 : 560, BW = V ? 800 : 800, BY = V ? 1330 : 900, x10 = BX + BW * 10 / 15;
      const bar = E('div', 'position:absolute;inset:0;pointer-events:none'); bar.innerHTML = svg(W, H, `<rect x="${BX}" y="${BY}" width="${BW}" height="64" rx="32" fill="rgba(211,218,255,.18)"/>
        <path d="M${x10},${BY} H${BX + BW - 32} A32,32 0 0 1 ${BX + BW - 32},${BY + 64} H${x10}Z" fill="${P.pink}" opacity=".9"/><text x="${px((x10 + BX + BW) / 2)}" y="${BY + 45}" text-anchor="middle" font-family="Brico" font-weight="800" font-size="36" fill="#fff">desmayo</text>
        <rect class="fill" x="${BX}" y="${BY}" width="64" height="64" rx="32" fill="${P.cyan}" opacity=".85"/>
        ${[0, 5, 10, 15].map(s => `<path d="M${BX + BW * s / 15},${BY + 76} v16" stroke="${P.soft}" stroke-width="5"/><text x="${BX + BW * s / 15}" y="${BY + 132}" text-anchor="middle" font-family="Brico" font-weight="700" font-size="40" fill="${P.soft}">${s} s</text>`).join('')}
        <g class="mk"><circle r="30" fill="${P.yellow}" stroke="${INK}" stroke-width="6"/><text class="nm" y="-52" text-anchor="middle" style="${FD}" font-size="96" fill="${P.yellow}" stroke="${INK}" stroke-width="10" paint-order="stroke">0 s</text></g>`); el.appendChild(bar);
      return { bg, tb, ring, bar, BX, BW, BY, base: [X, Y], V }; },
    plan: d => ({ t0: .25, t1: Math.max(1.5, d - .55) }),
    build: () => {},
    tick: (lt, d, T, r) => { twinkle(r.bg, lt); const u = prog(lt, T.t0, T.t1 - T.t0), s = 15 * eio(u) * .2 + 15 * u * .8, k = s / 15;
      const ra = r.ring.querySelector('.ra'), left = 100 * (1 - k); ra.setAttribute('stroke-dasharray', `${px(Math.max(.01, left))} 100`); const warn = s > 9.5;
      ra.setAttribute('stroke', warn ? P.pink : P.cyan); r.ring.querySelector('.rb').setAttribute('stroke', warn ? P.pink : P.cyan);
      r.ring.querySelector('.rg').setAttribute('opacity', warn ? px(.75 + .25 * Math.sin(lt * 14)) : 1);
      const x = r.BX + r.BW * k; r.bar.querySelector('.fill').setAttribute('width', px(Math.max(64, r.BW * Math.min(k, 10 / 15) + (k > 0 ? 32 : 0)))); r.bar.querySelector('.mk').setAttribute('transform', `translate(${px(clamp(x, r.BX + 30, r.BX + r.BW - 30))} ${r.BY + 32})`);
      r.bar.querySelector('.nm').textContent = Math.floor(s) + ' s';
      const faint = eio(prog(s, 10.5, 3.5)), mood = s < 4 ? 'shock' : s < 10.5 ? 'tired' : 'sleep';
      titoAnim(r.tb, lt, { mood, fatigue: lerp(.1, .5, prog(s, 3, 7)), puffs: false, noZ: true, base: `translateY(${px(Math.sin(lt * 1.3) * 14 + faint * 30)}px) rotate(${px(Math.sin(lt * 1.1) * 3 - 14 * faint)}deg)` });
      if (mood === 'sleep') { const sv = r.tb.querySelector('svg.tito'); M.personRender(sv, lt, .5, 'sleep', { seed: .6, noZ: true }); }
      r.ring.style.transform = `translateY(${px(Math.sin(lt * 1.3) * 14 + faint * 30)}px)`; },
    sfx: (T, d) => { const s = [['space:' + d.toFixed(2), 0]]; for (let q = 1; q <= 15; q++) { const u = q / 15; s.push(['tick', T.t0 + (T.t1 - T.t0) * u]); } s.push(['fall', T.t0 + (T.t1 - T.t0) * .66]); return s; }
  });

  // =============================================================================================
  // DESPIERTO: pàrquing de nit. Rellotge «Despierto 23:59:58 → 24:00:00» que salta (flaix rosa i bip), el Tito amb ulleres de son
  // fent dringar les claus del cotxe, fanal que parpelleja, gots de cafè buits. fase llaves: bafarada «¡Estoy perfecto!» (bucle amb el principi)
  S.despierto = (sc) => { const fase = sc.fase === 'llaves' ? 'llaves' : 'ganxo';
    return mk2(sc, {
      dom: (el, W, H, V) => { el.style.background = `linear-gradient(180deg,#070B45 0%,#0C1170 60%,#141C8A 100%)`; const GY = V ? 1330 : 880;
        const bgs = E('div', 'position:absolute;inset:0'); bgs.innerHTML = svg(W, H, `${stars(W, GY - 200, 50, 3)}<circle cx="${V ? 940 : 1700}" cy="${V ? 730 : 150}" r="58" fill="${P.cream}"/><circle cx="${V ? 964 : 1728}" cy="${V ? 712 : 130}" r="52" fill="#0C1170"/>
          <rect x="0" y="${GY}" width="${W}" height="${H - GY}" fill="#18208F"/>${[...Array(7)].map((_, i) => `<path d="M${px(W / 2 + (i - 3) * 90)},${GY} L${px(W / 2 + (i - 3) * 420)},${H}" stroke="#fff" stroke-width="7" opacity=".28"/>`).join('')}
          <path class="cone" d="M${V ? 170 : 260},${V ? 640 : 260} L${V ? -120 : -60},${GY + 40} L${V ? 470 : 620},${GY + 40}Z" fill="${P.cream}" opacity=".16"/><rect x="${V ? 160 : 250}" y="${V ? 640 : 260}" width="16" height="${GY - (V ? 640 : 260)}" fill="#3A49C8"/><rect class="lamp" x="${V ? 120 : 210}" y="${V ? 620 : 240}" width="100" height="34" rx="14" fill="${P.cream}"/>
          ${[0, 1, 2].map(i => `<g transform="translate(${(V ? 850 : 1500) + i * 52} ${GY + 120 - (i === 2 ? 0 : 0)})"><path d="M-22,-96 L22,-96 L16,0 L-16,0Z" fill="#fff" stroke="${INK}" stroke-width="4"/><rect x="-26" y="-112" width="52" height="18" rx="6" fill="${P.blue}"/><rect x="-20" y="-64" width="40" height="22" fill="#E3D2C0"/></g>`).join('')}`); el.appendChild(bgs);
        const TW = V ? 560 : 420, X = V ? 230 : 760, Y = V ? 650 : 260, tb = titoBox(TW, LAY.legs); tb.style.left = X + 'px'; tb.style.top = Y + 'px'; el.appendChild(tb);
        const keys = blk(el, 220, 320, [0, 0, 1], [0, 0, 1], svg(220, 320, `<g class="kk"><circle cx="110" cy="40" r="30" fill="none" stroke="#D3DAFF" stroke-width="10"/>
          <g transform="translate(110 68)"><rect x="-38" y="0" width="76" height="120" rx="26" fill="#1B1F3A" stroke="#fff" stroke-width="5"/><circle cy="40" r="15" fill="${P.pink}"/><rect x="-18" y="74" width="36" height="12" rx="6" fill="#5B66A8"/></g>
          <g transform="translate(78 64) rotate(18)"><rect x="-14" y="0" width="28" height="44" rx="10" fill="#D3DAFF"/><path d="M-6,44 V140 l10,0 l0,-14 l10,0 l0,-12 l-10,0 V44" fill="#D3DAFF"/></g></g>`));
        const panel = blk(el, 760, 210, [560, 40, .9], [160, 400, 1], `<div style="position:absolute;inset:0;border-radius:40px;background:${INK};border:6px solid rgba(211,218,255,.45);box-shadow:12px 12px 0 rgba(7,11,69,.55)"></div>
          <div style="position:absolute;left:0;right:0;top:18px;text-align:center;color:${P.soft};font-size:40px;font-weight:800">Tito, despierto desde hace</div><div class="dg" style="position:absolute;left:0;right:0;top:62px;text-align:center;color:${P.yellow};font-size:132px;line-height:1;${FD};letter-spacing:4px;font-variant-numeric:tabular-nums">23:59:58</div>`);
        const fl = E('div', `position:absolute;inset:0;background:${P.pink};opacity:0;pointer-events:none;mix-blend-mode:screen`); el.appendChild(fl);
        const bub = E('div', `position:absolute;left:${V ? 470 : 1100}px;top:${V ? 560 : 200}px;padding:20px 34px 26px;border-radius:40px;background:#fff;color:${INK};font-size:${V ? 62 : 52}px;${FD};white-space:nowrap;opacity:0;box-shadow:10px 10px 0 rgba(7,11,69,.45)`, '¡Estoy perfecto!'); bub.innerHTML += `<div style="position:absolute;left:70px;bottom:-26px;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-top:30px solid #fff"></div>`; el.appendChild(bub);
        if (fase === 'llaves') panel.outer.style.display = 'none';
        return { bgs, tb, keys, panel, fl, bub, X, Y, TW, V }; },
      plan: d => ({ tflip: fase === 'ganxo' ? .95 : -1, tb: Math.min(1.0, d * .3) }),
      build: (tl, T, d, r) => { if (fase === 'ganxo') { tl.to(r.panel, { scale: .94, duration: .12, ease: 'power2.in' }, T.tflip - .12).to(r.panel, { scale: 1, duration: .5, ease: 'elastic.out(1.2,.4)' }, T.tflip); }
        else tl.fromTo(r.bub, { opacity: 0, scale: .4, transformOrigin: '20% 100%' }, { opacity: 1, scale: 1, duration: .4, ease: 'back.out(2.6)' }, T.tb); },
      tick: (lt, d, T, r) => { const sec = fase === 'ganxo' ? 86398 + Math.floor(lt / (T.tflip / 2)) : 86400;
        const hh = Math.floor(Math.min(sec, 86400) / 3600), mm = Math.floor((Math.min(sec, 86400) % 3600) / 60), ss = Math.min(sec, 86400) % 60, f2 = n => String(n).padStart(2, '0');
        if (fase === 'ganxo') r.panel.querySelector('.dg').textContent = `${f2(hh)}:${f2(mm)}:${f2(ss)}`;
        const fl = fase === 'ganxo' ? clamp(1 - (lt - T.tflip) / .35) * (lt >= T.tflip ? 1 : 0) : 0; r.fl.style.opacity = px(.28 * fl);
        r.panel.querySelector('.dg').style.color = lt >= T.tflip && fase === 'ganxo' && Math.floor((lt - T.tflip) * 4) % 2 === 0 && lt < T.tflip + 1 ? P.pink : P.yellow;
        const lamp = .14 + .05 * (hash(Math.floor(lt * 9), 1) > .85 ? -1 : 1); r.bgs.querySelector('.cone').setAttribute('opacity', px(lamp));
        const happy = fase === 'llaves' && lt > T.tb, sway = Math.sin(lt * 1.6) * 2.4;
        titoAnim(r.tb, lt, { mood: happy ? 'happy' : 'tired', fatigue: .5, puffs: false, pose: 'wave', base: `rotate(${px(sway)}deg)` });
        // claus: pengen de la mà dreta (postura wave), amb pèndol i seguiment
        const k = r.TW / 400, hx = r.X + (356 + Math.sin(lt * 7) * 26) * k, hy = r.Y + 270 * k, a = Math.sin(lt * 7 - .9) * 22 + sway;
        r.keys.outer.style.transform = `translate(${px(hx - 110)}px,${px(hy - 30)}px)`; r.keys.style.transformOrigin = '110px 30px'; r.keys.style.transform = `rotate(${px(a)}deg)`; },
      sfx: (T, d) => { const s = [['night:' + d.toFixed(2), 0]]; for (let t = .2; t < d - .3; t += Math.PI / 7 * 2) s.push(['jingle', t]); if (fase === 'ganxo') { s.push(['tick', T.tflip / 2]); s.push(['beep', T.tflip]); } else s.push(['pop', T.tb]); return s; }
    }); };

  // =============================================================================================
  // ALCOHOLIMETRO: el «rendímetro» del laboratori. Marca 0,05 % (17 h); a «cero coma diez» l'agulla salta (preparació, rebot) i el
  // número compta fins a 0,10 %; segell «¡El doble!» i pastilla «Tito no bebió ni una gota» amb el Tito petit de xoc.
  S.alcoholimetro = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { el.innerHTML = grid();
      const dv = blk(el, 640, 860, [640, 150, .85], [180, 400, 1], svg(640, 860, `<rect width="640" height="860" rx="90" fill="${INK}" stroke="rgba(211,218,255,.5)" stroke-width="6"/><rect x="40" y="40" width="560" height="330" rx="40" fill="#060A3D"/>
        <text x="320" y="110" text-anchor="middle" font-family="Brico" font-weight="800" font-size="40" fill="${P.soft}">Rinde como con…</text>
        <text class="dg" x="320" y="262" text-anchor="middle" style="${FD}" font-size="170" fill="${P.yellow}">0,05 %</text>
        <text x="320" y="330" text-anchor="middle" font-family="Brico" font-weight="700" font-size="34" fill="${P.soft}">de alcohol en sangre</text>
        <path d="M110,700 A210,210 0 0 1 530,700" stroke="rgba(211,218,255,.2)" stroke-width="46" fill="none" stroke-linecap="round"/>
        <path class="arc" d="M110,700 A210,210 0 0 1 530,700" pathLength="100" stroke="${P.orange || '#FF8A3D'}" stroke-width="46" fill="none" stroke-linecap="round" stroke-dasharray="40 100"/>
        ${[['17 h', .05], ['24 h', .10]].map(([l, v]) => { const a = Math.PI * (1 - v / .125), x = 320 + Math.cos(a) * 262, y = 700 - Math.sin(a) * 262, x2 = 320 + Math.cos(a) * 236, y2 = 700 - Math.sin(a) * 236; return `<path d="M${px(x2)},${px(y2)} L${px(320 + Math.cos(a) * 184)},${px(700 - Math.sin(a) * 184)}" stroke="#fff" stroke-width="6" stroke-dasharray="10 8"/><rect x="${px(x - 62)}" y="${px(y - 50)}" width="124" height="56" rx="28" fill="#fff"/><text x="${px(x)}" y="${px(y - 10)}" text-anchor="middle" font-family="Brico" font-weight="800" font-size="36" fill="${INK}">${l}</text>`; }).join('')}
        <g class="ndl"><path d="M-12,0 L0,-196 L12,0Z" fill="#fff"/><circle r="30" fill="#fff"/><circle r="12" fill="${INK}"/></g>`));
      const stamp = E('div', `position:absolute;left:${V ? 690 : 1180}px;top:${V ? 392 : 200}px;padding:8px 30px 16px;border:10px solid #fff;border-radius:26px;color:#fff;background:${P.pink};font-size:${V ? 84 : 70}px;${FD};white-space:nowrap;opacity:0;transform:rotate(-10deg);box-shadow:10px 10px 0 rgba(7,11,69,.5)`, '¡El doble!'); el.appendChild(stamp);
      const pill = E('div', `position:absolute;left:${V ? 70 : 220}px;top:${V ? 1324 : 900}px;padding:16px 30px 20px;border-radius:999px;background:#fff;color:${INK};font-size:${V ? 48 : 42}px;font-weight:800;opacity:0;box-shadow:10px 10px 0 rgba(7,11,69,.45)`, 'Y Tito no bebió ni una gota'); el.appendChild(pill);
      const TW = V ? 230 : 230, tb = titoBox(TW); tb.style.left = (V ? 820 : 1500) + 'px'; tb.style.top = (V ? 1090 : 640) + 'px'; el.appendChild(tb);
      return { dv, stamp, pill, tb, V }; },
    plan: d => { const b = beatsOf(sc, d); const tj = clamp(b[1] != null ? b[1] - .1 : d * .35, .8, d - 1.8), ts = clamp(b[2] != null ? b[2] - .05 : tj + 1.1, tj + .7, d - .9); return { tj, ts, tp: Math.min(d - .7, ts + .45) }; },
    build: (tl, T, d, r) => { tl.fromTo(r.dv, { y: 0 }, { y: 18, duration: .14, ease: 'power2.in' }, T.tj - .14).to(r.dv, { y: 0, duration: .5, ease: 'elastic.out(1.1,.35)' }, T.tj);
      tl.fromTo(r.stamp, { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: .26, ease: 'power3.in' }, T.ts);
      tl.fromTo(r.pill, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .35, ease: 'back.out(2.2)' }, T.tp); },
    tick: (lt, d, T, r) => { const u = prog(lt, T.tj, .55), pre = prog(lt, T.tj - .25, .25) * (1 - prog(lt, T.tj, .05)), v = .05 + .05 * bk(u, 2.2) - .006 * pre + (lt < T.tj ? .002 * Math.sin(lt * 30) : 0) + settle(lt, T.tj + .55, .004, 18, 5);
      const shown = .05 + .05 * eo(u), a = 180 * (1 - clamp(v, 0, .125) / .125);
      r.dv.querySelector('.ndl').setAttribute('transform', `translate(320 700) rotate(${px(-90 + (180 - a))})`);
      r.dv.querySelector('.arc').setAttribute('stroke-dasharray', `${px(100 * clamp(v, 0, .125) / .125)} 100`);
      r.dv.querySelector('.dg').textContent = shown.toFixed(2).replace('.', ',') + ' %';
      titoAnim(r.tb, lt, { mood: lt > T.ts ? 'shock' : 'tired', fatigue: .45, puffs: false, base: `translateY(${px(-30 * bk(prog(lt, T.ts, .35)))}px)` }); },
    sfx: (T, d) => [['rise', T.tj - .05], ['stamp', T.ts + .24], ['pop', T.tp]]
  });
})();
