// Cuerpo al Límite — escenes del 004 (hipotèrmia), 2a part. Doble format (horitzontal / vertical natiu), vegeu fx_frio.js.
// capsula · termomapa (mapa tèrmic del cos, mà, tornada, mite del cap) · tiritona (piel, musculo, grasa) · nucleo (termòmetre del nucli)
// manos (dedos, celular) · holograma (simulador: 30 °C, espejismo, corazon, cerebro) · archivo (cinemàtica d'arxiu il·lustrada: rio, maquina, traje)
(function () {
  const M = window.Motor, S = M.S, { E, eo, eio, prog, lerp, clamp } = M.h;
  const { P, FD, SHD, VERT, px, hash, beatsOf, headTimes, heads, headsTL, blk, svg, mk2, grid, titoBox, LAY, titoAnim } = window.FRIO;
  const INK = '#0B0F4A', SK = '#EBAA80';
  const organ = (n, x, y, w, h) => window.OrganArt && OrganArt.has(n) ? OrganArt.svg(n, w, h, `x="${x}" y="${y}"`) : '';
  // silueta humana de front (caixa 400×900; cap a part)
  const BODY = 'M200,170 C240,170 285,178 300,200 C318,230 322,300 326,360 C330,420 336,470 340,520 C342,545 336,560 326,560 C316,560 312,545 310,520 C304,470 296,420 290,370 L288,330 C286,380 284,430 282,470 C280,520 278,560 272,600 C268,680 262,760 256,840 C254,866 236,872 226,860 C222,780 214,700 206,620 L194,620 C186,700 178,780 174,860 C164,872 146,866 144,840 C138,760 132,680 128,600 C122,560 120,520 118,470 C116,430 114,380 112,330 L110,370 C104,420 96,470 90,520 C88,545 84,560 74,560 C64,560 58,545 60,520 C64,470 70,420 74,360 C78,300 82,230 100,200 C115,178 160,170 200,170Z';
  const HEAD = '<circle cx="200" cy="96" r="64"/><rect x="184" y="150" width="32" height="28"/>';
  const H3 = (sc, d) => headTimes(sc, (sc.heads || []).length, d);
  const hd0 = (el, sc, H, V, cols) => heads(el, sc.heads || [], H, V, cols || [P.cyan, P.yellow]);

  // =============================================================================================
  // CAPSULA: el Tito s'empassa una càpsula termòmetre; baixa pel cos i envia la temperatura per ràdio a una tauleta.
  S.capsula = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { el.innerHTML = grid();
      const TW = V ? 400 : 420, tb = titoBox(TW, LAY.jacket); tb.style.left = (V ? 340 : 230) + 'px'; tb.style.top = (V ? 560 : 280) + 'px'; el.appendChild(tb);
      const ov = blk(el, 1920, 1920, [0, 0, 1], [0, 0, 1], svg(1920, 1920, `<path class="pth" d="" stroke="#fff" stroke-width="6" stroke-dasharray="14 14" fill="none" opacity="0"/>
        <g class="cap"><g class="capi"><rect x="-80" y="-32" width="160" height="64" rx="32" fill="#fff"/><path d="M0,-32 H48 A32,32 0 0 1 48,32 H0Z" fill="${P.blue}"/><path d="M-56,-14 h40" stroke="${P.soft}" stroke-width="8" stroke-linecap="round"/></g></g>
        ${[0, 1, 2].map(k => `<path class="rw" d="M-60,-40 A70,70 0 0 1 -60,40" stroke="${P.cyan}" stroke-width="10" fill="none" stroke-linecap="round" opacity="0"/>`).join('')}`));
      const tab = blk(el, 480, 330, [1240, 600, 1], [300, 1150, 1], svg(480, 330, `<rect width="480" height="330" rx="36" fill="${INK}"/><rect x="24" y="24" width="432" height="282" rx="22" fill="#141C8A"/><text x="240" y="92" text-anchor="middle" font-family="Brico" font-weight="700" font-size="34" fill="${P.soft}">Temperatura del núcleo</text><text class="rd" x="240" y="220" text-anchor="middle" style="${FD}" font-size="120" fill="${P.yellow}">37,0°</text><circle class="dot" cx="420" cy="62" r="12" fill="${P.pink}"/>`));
      const hd = hd0(el, sc, [1060, 300, 660, 84], [60, 410, 960, 76, 'center']); return { tb, ov, tab, hd, V, TW }; },
    plan: d => ({ h: H3(sc, d), b: beatsOf(sc, d) }),
    build: (tl, T, d, r) => { headsTL(tl, r.hd, (sc.heads || []).length, T.h); tl.fromTo(r.tab, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .4, ease: 'back.out(2)' }, (T.h[1] || 3) - .3); },
    tick: (lt, d, T, r) => { const V = r.V, TW = r.TW, tx = (V ? 340 : 230) + TW * .5, ty = (V ? 560 : 280) + TW * .74, mouth = [tx, ty]; // boca del Tito
      const c0 = V ? [540, 470] : [820, 520], tIn = 1.5, u = eio(prog(lt, tIn - .7, .7)), t1 = (T.h[1] || 3.2);
      const cap = r.ov.querySelector('.cap'), capi = r.ov.querySelector('.capi');
      let x, y, s, rot = lt * 40;
      if (lt < tIn) { x = lerp(c0[0], mouth[0], u); y = lerp(c0[1], mouth[1], u) - Math.sin(u * Math.PI) * 120; s = lerp(1.6, .25, u); }
      else { const v = eio(prog(lt, t1 - .4, 1.6)); x = mouth[0]; y = lerp(mouth[1], mouth[1] + TW * .55, v); s = .32; rot = 90; }
      cap.setAttribute('transform', `translate(${px(x)} ${px(y)}) scale(${px(s)})`); capi.setAttribute('transform', `rotate(${px(rot)})`); cap.setAttribute('opacity', lt < .15 ? 0 : 1);
      const pth = r.ov.querySelector('.pth'); pth.setAttribute('d', `M${mouth[0]},${mouth[1]} V${mouth[1] + TW * .55}`); pth.setAttribute('opacity', lt > t1 - .4 ? .6 : 0);
      r.ov.querySelectorAll('.rw').forEach((w, k) => { const on = lt > t1 + .6, uu = ((lt * .9 + k / 3) % 1), tgt = V ? [540, 1150] : [1240, 760]; const sx = lerp(x, tgt[0], uu), sy = lerp(y, tgt[1], uu);
        w.setAttribute('transform', `translate(${px(sx)} ${px(sy)}) rotate(${V ? 90 : 0}) scale(${px(.6 + uu)})`); w.setAttribute('opacity', on ? (Math.sin(uu * Math.PI) * .9).toFixed(2) : 0); });
      r.tab.querySelector('.dot').setAttribute('opacity', Math.floor(lt * 2) % 2 ? 1 : .3);
      titoAnim(r.tb, lt, { mood: lt > tIn - .2 && lt < tIn + 1.4 ? 'shock' : 'happy', fatigue: .05, puffs: false }); },
    sfx: (T) => [['pop', .2], ['click', 1.5], ['blip', (T.h[1] || 3) + .3], ['blip', (T.h[1] || 3) + .6]]
  });

  // =============================================================================================
  // TERMOMAPA: mapa tèrmic del cos (càmera tèrmica). nivel 0..1 = com de fred (la calor es retira al centre);
  // plano mano = una mà que es refreda des dels dits · modo vuelta = el camí al revés (34→35→36) · modo cabeza (fase 1 «¿50 %?» / fase 2 «≈ 10 %»)
  S.termomapa = (sc) => { const modo = sc.modo || (sc.plano === 'mano' ? 'mano' : 'mapa'), u = 't' + Math.random().toString(36).slice(2, 7);
    return mk2(sc, {
      dom: (el, W, H, V) => { el.innerHTML = grid();
        const grad = `<radialGradient id="${u}g" gradientUnits="userSpaceOnUse" cx="200" cy="330" r="600"><stop offset="0" stop-color="${P.pink}"/><stop offset=".3" stop-color="#FF7A9A"/><stop offset=".55" stop-color="${P.lilac}"/><stop offset=".78" stop-color="${P.blue}"/><stop offset="1" stop-color="${P.ice}"/></radialGradient>`;
        let fig;
        if (modo === 'mano') { const fing = [[150, 70, 200], [212, 40, 230], [274, 52, 215], [334, 96, 180]];
          fig = blk(el, 500, 640, [280, 185, 1.22], [290, 470, 1.0], svg(500, 640, `<defs><linearGradient id="${u}h" gradientUnits="userSpaceOnUse" x1="0" y1="620" x2="0" y2="40"><stop class="s0" offset="0" stop-color="${P.pink}"/><stop class="s1" offset=".45" stop-color="#FF7A9A"/><stop class="s2" offset=".7" stop-color="${P.lilac}"/><stop offset="1" stop-color="${P.ice}"/></linearGradient></defs>
            <g fill="url(#${u}h)" stroke="#fff" stroke-width="6">${fing.map(([x, y, h]) => `<rect x="${x - 28}" y="${y}" width="56" height="${h + 60}" rx="28"/>`).join('')}<rect x="112" y="250" width="260" height="280" rx="80"/><rect x="88" y="300" width="56" height="190" rx="28" transform="rotate(-38 116 470)"/><rect x="172" y="500" width="150" height="140" rx="20"/></g>
            <g class="ic">${[0, 1, 2, 3, 4].map(k => `<path d="M0,-10 L6,0 L0,10 M-6,-10 L0,0 L-6,10" stroke="#fff" stroke-width="5" fill="none" opacity="0" data-k="${k}"/>`).join('')}</g>`));
        } else {
          fig = blk(el, 400, 900, [410, 200, .93], [376, 440, .82], svg(400, 900, `<defs>${grad}</defs><path class="bd" d="${BODY}" fill="url(#${u}g)" stroke="#fff" stroke-width="7"/><g class="hdg" fill="#FF6E8F" stroke="#fff" stroke-width="7">${HEAD}</g>
            <g class="vs">${[[300, 210, 330, 540], [100, 210, 70, 540], [250, 600, 240, 850], [150, 600, 160, 850]].map(([x1, y1, x2, y2]) => `<path d="M${x1},${y1} L${x2},${y2}" stroke="${P.pink}" stroke-width="12" stroke-linecap="round" opacity=".9"/>`).join('')}</g>
            <g class="ar">${[...Array(8)].map(() => `<path d="M-12,-8 L0,6 L12,-8" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity="0"/>`).join('')}</g>
            <g class="wvs" opacity="0">${[...Array(16)].map((_, i) => { const a = i / 16 * Math.PI * 2, x = 200 + Math.cos(a) * 230, y = 480 + Math.sin(a) * 430; return `<path d="M${px(x)},${px(y)} q10,-14 0,-28 q-10,-14 0,-28" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".5"/>`; }).join('')}</g>
            <g class="hw" opacity="0">${[0, 1, 2, 3, 4].map(k => `<path d="M${130 + k * 35},20 q12,-18 0,-36 q-12,-18 0,-36" stroke="${P.pink}" stroke-width="8" fill="none" stroke-linecap="round"/>`).join('')}</g>
            <circle class="ring" cx="200" cy="96" r="80" fill="none" stroke="${P.yellow}" stroke-width="10" opacity="0"/>`));
        }
        const big = E('div', `position:absolute;left:${V ? 90 : 1000}px;width:${V ? 900 : 760}px;top:${V ? 1190 : 640}px;text-align:${V ? 'center' : 'left'};font-size:${V ? 110 : 150}px;${FD};${SHD};color:${P.yellow};opacity:0`); el.appendChild(big);
        const scale = blk(el, 420, 70, [1000, 870, 1], [330, modo === 'mapa' ? 1200 : 1300, 1], svg(420, 70, `<defs><linearGradient id="${u}s"><stop offset="0" stop-color="${P.ice}"/><stop offset=".4" stop-color="${P.blue}"/><stop offset=".7" stop-color="${P.lilac}"/><stop offset="1" stop-color="${P.pink}"/></linearGradient></defs><rect width="420" height="26" rx="13" fill="url(#${u}s)"/><text x="0" y="70" font-family="Brico" font-weight="700" font-size="36" fill="${P.soft}">frío</text><text x="420" y="70" text-anchor="end" font-family="Brico" font-weight="700" font-size="36" fill="${P.soft}">caliente</text>`));
        if (modo === 'cabeza' || modo === 'vuelta') scale.style.display = 'none';
        const hd = hd0(el, sc, [1000, 300, 720, 86], [60, V && modo !== 'mano' ? 1330 : 1180, 960, 72, 'center'], modo === 'cabeza' ? [P.pink, P.yellow] : [P.blue, P.pink]);
        return { fig, big, hd, V }; },
      plan: d => ({ h: H3(sc, d), b: beatsOf(sc, d) }),
      build: (tl, T, d, r) => { headsTL(tl, r.hd, (sc.heads || []).length, T.h); tl.fromTo(r.fig, { opacity: 0, scale: .92 }, { opacity: 1, scale: 1, duration: .5, ease: 'back.out(1.8)' }, 0);
        if (modo === 'cabeza') { const f2 = sc.fase === 2; r.big.innerHTML = f2 ? '≈ 10 %' : '¿50 %?'; r.big.style.color = f2 ? P.yellow : P.pink; tl.fromTo(r.big, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .4, ease: 'back.out(2.5)' }, f2 ? (T.h[0] || 0) + .5 : 1.4); }
        if (modo === 'vuelta') tl.set(r.big, { opacity: 1 }, .3); },
      tick: (lt, d, T, r) => { const f = r.fig;
        if (modo === 'mano') { const k = clamp((sc.nivel || .6) * eio(prog(lt, .3, Math.min(4, d - .5)))); f.querySelector('.s0').setAttribute('offset', '0'); f.querySelector('.s1').setAttribute('offset', px(.45 - .4 * k)); f.querySelector('.s2').setAttribute('offset', px(.7 - .55 * k));
          f.querySelectorAll('.ic path').forEach((p, i) => { const uu = ((lt * .7 + i / 5) % 1); p.setAttribute('transform', `translate(${242 + (i - 2) * 40} ${px(120 + uu * 420)}) rotate(90)`); p.setAttribute('opacity', (Math.sin(uu * Math.PI) * .8).toFixed(2)); }); return; }
        const g = f.querySelector('radialGradient'); let lev = 0;
        if (modo === 'mapa') lev = (sc.nivel || .4) * eio(prog(lt, .3, Math.min(4.5, d - .5)));
        if (modo === 'vuelta') { lev = .75 * (1 - eio(prog(lt, .3, d - 1))); const tv = 34 + Math.min(2, Math.floor(prog(lt, .8, d - 1.6) * 3)); r.big.textContent = tv + ' °C'; r.big.style.transform = `scale(${(1 + .1 * Math.max(0, 1 - ((lt - .8) % ((d - 1.6) / 3)) * 4)).toFixed(3)})`; }
        if (modo === 'cabeza') lev = .15;
        g.setAttribute('r', px(lerp(640, 230, lev)));
        f.querySelectorAll('.vs path').forEach(p => p.setAttribute('stroke-width', px(lerp(12, 3, modo === 'mapa' ? lev / Math.max(.01, sc.nivel || .4) : 0))));
        f.querySelector('.vs').setAttribute('opacity', modo === 'mapa' ? 1 : 0);
        f.querySelectorAll('.ar path').forEach((p, i) => { const arm = i % 4, uu = ((lt * .6 + Math.floor(i / 4) * .5) % 1), L = [[330, 540, 300, 230], [70, 540, 100, 230], [240, 850, 220, 560], [160, 850, 180, 560]][arm];
          p.setAttribute('transform', `translate(${px(lerp(L[0], L[2], uu))} ${px(lerp(L[1], L[3], uu))}) rotate(180)`); p.setAttribute('opacity', modo === 'mapa' ? (Math.sin(uu * Math.PI) * .9).toFixed(2) : 0); });
        if (modo === 'cabeza') { const f2 = sc.fase === 2; f.querySelector('.hw').setAttribute('opacity', f2 ? .25 : .9); f.querySelector('.wvs').setAttribute('opacity', f2 ? eo(prog(lt, (T.h[1] || 2) - .2, .6)) : 0);
          f.querySelector('.ring').setAttribute('opacity', f2 ? 1 : 0); f.querySelector('.hw').setAttribute('transform', `translate(0 ${px(-((lt * 30) % 20))})`);
          f.querySelector('.hdg').setAttribute('fill', f2 ? '#B79CFF' : '#FF6E8F'); }
        else { f.querySelector('.hw').setAttribute('opacity', 0); }
      },
      sfx: (T) => modo === 'cabeza' && sc.fase === 2 ? [['pop', (T.h[0] || 0) + .5]] : modo === 'cabeza' ? [['pop', 1.4]] : []
    }); };

  // =============================================================================================
  // TIRITONA: modo piel (pell de gallina: el muscle erector aixeca el pèl) · musculo (fibres que vibren, calor ×N, combustible) · grasa (nadó amb greix marró)
  S.tiritona = (sc) => { const modo = sc.modo || 'musculo';
    return mk2(sc, {
      dom: (el, W, H, V) => { el.innerHTML = grid(); let fig;
        if (modo === 'piel') {
          fig = blk(el, 820, 600, [180, 300, 1], [130, 520, 1.0], svg(820, 600, `<rect x="0" y="160" width="820" height="440" rx="40" fill="#F4C2A0"/><path class="sf" d="" fill="#F2B894" stroke="#E09A72" stroke-width="6"/>
            ${[150, 410, 670].map((x, k) => `<g class="fol" data-x="${x}"><path d="M${x},240 l-60,220" stroke="#B5704C" stroke-width="22" stroke-linecap="round"/><ellipse class="mu" cx="${x + 20}" cy="360" rx="58" ry="16" fill="${P.pink}" transform="rotate(-50 ${x + 20} 360)"/><path class="hr" d="M${x},240 L${x - 120},130" stroke="#3A2416" stroke-width="12" stroke-linecap="round"/></g>`).join('')}
            <g class="fur" opacity="0">${[...Array(26)].map((_, i) => `<path d="M${30 + i * 30},215 l${(i % 2 ? 6 : -6)},-150" stroke="${P.lilac}" stroke-width="7" stroke-linecap="round"/>`).join('')}${[...Array(16)].map((_, i) => `<circle cx="${60 + i * 46}" cy="${120 + (i % 3) * 30}" r="10" fill="#fff" opacity=".7"/>`).join('')}</g>
            <path class="x" d="M200,40 L620,320 M620,40 L200,320" stroke="${P.pink}" stroke-width="30" stroke-linecap="round" opacity="0"/><text x="40" y="560" font-family="Brico" font-weight="700" font-size="34" fill="#B5704C">Piel (corte)</text>`));
        } else if (modo === 'grasa') {
          fig = blk(el, 700, 700, [200, 260, 1], [190, 470, 1.0], svg(700, 700, `<ellipse cx="350" cy="640" rx="260" ry="40" fill="${P.deep}" opacity=".6"/>
            <g class="glow">${[0, 1, 2].map(k => `<circle cx="350" cy="330" r="${150 + k * 60}" fill="none" stroke="${P.pink}" stroke-width="10" opacity=".3"/>`).join('')}</g>
            <path d="M200,640 C190,520 230,420 350,410 C470,420 510,520 500,640Z" fill="#FFD9C2"/><path d="M220,640 C230,580 260,560 350,560 C440,560 470,580 480,640Z" fill="#fff"/>
            <path d="M232,470 C190,500 180,560 200,590 M468,470 C510,500 520,560 500,590" stroke="#FFD9C2" stroke-width="44" stroke-linecap="round" fill="none"/>
            <circle cx="350" cy="290" r="140" fill="#FFD9C2"/><path d="M280,180 C320,150 390,150 420,186" stroke="#8A5A3A" stroke-width="12" fill="none" stroke-linecap="round"/>
            <path d="M296,290 q16,12 32,0 M372,290 q16,12 32,0" stroke="${INK}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M326,340 q24,18 48,0" stroke="${INK}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="270" cy="330" r="20" fill="#FF9AA8" opacity=".6"/><circle cx="430" cy="330" r="20" fill="#FF9AA8" opacity=".6"/>
            <g class="bat"><ellipse cx="262" cy="492" rx="44" ry="22" fill="#B5652F" stroke="#fff" stroke-width="4" stroke-dasharray="8 6"/><ellipse cx="438" cy="492" rx="44" ry="22" fill="#B5652F" stroke="#fff" stroke-width="4" stroke-dasharray="8 6"/></g>
            <g class="fl">${[0, 1, 2].map(k => `<path d="M0,0 C-18,-20 -10,-44 0,-60 C10,-44 18,-20 0,0Z" fill="${P.pink}" transform="translate(${290 + k * 60} 470)"/>`).join('')}</g>
            <rect x="430" y="540" width="250" height="64" rx="32" fill="#fff"/><text x="555" y="584" text-anchor="middle" font-family="Brico" font-weight="800" font-size="34" fill="#8A4A1E">grasa parda</text>`));
        } else {
          fig = blk(el, 760, 640, [160, 280, 1], [160, 470, 1.0], svg(760, 640, `<g class="mus">${[0, 1, 2, 3, 4].map(k => `<rect class="fb" x="80" y="${150 + k * 62}" width="560" height="50" rx="25" fill="${k % 2 ? '#E8456F' : P.pink}"/>`).join('')}<path d="M80,150 C40,250 40,400 80,460 M640,150 C680,250 680,400 640,460" stroke="#fff" stroke-width="10" fill="none" opacity=".7"/></g>
            <g class="hw">${[0, 1, 2, 3, 4, 5].map(k => `<path d="M${130 + k * 90},120 q16,-22 0,-44 q-16,-22 0,-44" stroke="${P.pink}" stroke-width="9" fill="none" stroke-linecap="round"/>`).join('')}</g>
            <g class="fuel" opacity="0"><g class="cube"><rect x="-36" y="-36" width="72" height="72" rx="14" fill="#fff"/><path d="M-14,-14 l8,8 M10,6 l8,8" stroke="${P.soft}" stroke-width="6" stroke-linecap="round"/></g><g class="drop"><path d="M0,-44 C24,-12 34,6 34,20 A34,34 0 0 1 -34,20 C-34,6 -24,-12 0,-44Z" fill="${P.cream}"/></g></g>
            <text x="80" y="600" font-family="Brico" font-weight="700" font-size="34" fill="${P.soft}">Músculo tiritando</text>`));
        }
        const big = E('div', `position:absolute;left:${V ? 0 : 1040}px;width:${V ? 1080 : 700}px;top:${V ? 1150 : 640}px;text-align:${V ? 'center' : 'left'};font-size:${V ? 150 : 190}px;line-height:1;${FD};${SHD};color:${P.yellow};opacity:0`, sc.big || ''); el.appendChild(big);
        const hd = hd0(el, sc, [1040, 300, 680, 86], [60, 1330, 960, 72, 'center'], modo === 'grasa' ? [P.pink, '#FF9A6A'] : [P.pink, P.yellow]);
        return { fig, big, hd, V }; },
      plan: d => ({ h: H3(sc, d) }),
      build: (tl, T, d, r) => { headsTL(tl, r.hd, (sc.heads || []).length, T.h); tl.fromTo(r.fig, { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: .5, ease: 'back.out(1.8)' }, 0);
        if (sc.big) tl.fromTo(r.big, { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .45, ease: 'back.out(3)' }, (T.h[0] || 0) + .9);
        if (modo === 'piel') tl.to(r.fig.querySelector('.fur'), { opacity: 1, duration: .4 }, (T.h[1] || 3) - .1).to(r.fig.querySelector('.x'), { opacity: 1, duration: .25 }, (T.h[1] || 3) + 1.1);
        if (modo === 'musculo') tl.to(r.fig.querySelector('.fuel'), { opacity: 1, duration: .3 }, (T.h[1] || 3) - .1); },
      tick: (lt, d, T, r) => { const f = r.fig;
        if (modo === 'piel') { const k = eio(prog(lt, .5, .9)), surf = [...Array(42)].map((_, i) => { const x = i * 20, bump = [150, 410, 670].reduce((a, c) => a + Math.exp(-((x - c) ** 2) / 900), 0); return `${x},${px(200 - bump * 34 * k)}`; });
          f.querySelector('.sf').setAttribute('d', `M0,600 L0,200 L${surf.join(' L')} L820,200 L820,600Z`);
          f.querySelectorAll('.fol').forEach((g, i) => { const x = +g.dataset.x, a = lerp(0, 1, k); g.querySelector('.hr').setAttribute('d', `M${x},${px(200 - 34 * k)} L${px(x - lerp(120, 20, a))},${px(lerp(130, 40, a) - 34 * k)}`); g.querySelector('.mu').setAttribute('rx', px(lerp(58, 40, k))); g.querySelector('.mu').setAttribute('ry', px(lerp(16, 24, k))); }); }
        if (modo === 'musculo') { f.querySelectorAll('.fb').forEach((b, i) => { const s = 1 + .025 * Math.sin(lt * 70 + i * 1.3); b.setAttribute('transform', `translate(360 ${175 + i * 62}) scale(${px(s)} 1) translate(-360 ${-175 - i * 62})`); });
          f.querySelector('.hw').setAttribute('transform', `translate(0 ${px(-((lt * 40) % 44))})`); f.querySelector('.hw').setAttribute('opacity', (.5 + .4 * Math.sin(lt * 3)).toFixed(2));
          const u2 = ((lt - (T.h[1] || 3)) % 2) / 2, on = lt > (T.h[1] || 3); f.querySelector('.cube').setAttribute('transform', `translate(${px(lerp(-60, 300, on ? u2 : 0))} ${px(250 + Math.sin(u2 * 6) * 10)}) scale(${px(1 - .7 * u2)})`); f.querySelector('.drop').setAttribute('transform', `translate(${px(lerp(800, 420, on ? (u2 + .5) % 1 : 0))} 330) scale(${px(1 - .7 * ((u2 + .5) % 1))})`);
          if (sc.big) r.big.textContent = lt < (T.h[0] || 0) + .9 ? '×1' : '×' + Math.min(5, 1 + Math.floor((lt - (T.h[0] || 0) - .9) * 4)); }
        if (modo === 'grasa') { f.querySelector('.glow').setAttribute('opacity', (.5 + .5 * Math.sin(lt * 2.5)).toFixed(2)); f.querySelectorAll('.fl path').forEach((p, i) => { const uu = ((lt * .8 + i / 3) % 1); p.setAttribute('transform', `translate(${[262, 350, 438][i]} ${px(470 - uu * 120)}) scale(${px(.5 + .5 * Math.sin(uu * Math.PI))})`); p.setAttribute('opacity', (Math.sin(uu * Math.PI)).toFixed(2)); });
          f.querySelector('.bat').setAttribute('opacity', (.75 + .25 * Math.sin(lt * 4)).toFixed(2)); } },
      sfx: (T) => modo === 'musculo' ? [['blip', (T.h[0] || 0) + 1.0], ['blip', (T.h[0] || 0) + 1.25], ['blip', (T.h[0] || 0) + 1.5], ['blip', (T.h[0] || 0) + 1.75]] : modo === 'piel' ? [['pop', .6]] : []
    }); };

  // =============================================================================================
  // NUCLEO: termòmetre gran de la temperatura del nucli (38 → 26 °C) amb zones; marca (35, 32…) · modo teaser · modo resumen
  S.nucleo = (sc) => { const modo = sc.modo || 'marca', mk = sc.marca || 35;
    const ZON = [[37, 35, 'rgba(211,218,255,.25)', 'Normal'], [35, 32, 'rgba(183,156,255,.55)', 'Leve'], [32, 28, 'rgba(255,59,107,.45)', 'Moderada'], [28, 26, 'rgba(255,59,107,.85)', 'Grave']];
    const RES = [[36, 'Sangre al centro'], [35, 'Hipotermia'], [32, 'La tiritona puede apagarse'], [28, 'Peligra el corazón']];
    return mk2(sc, {
      dom: (el, W, H, V) => { el.innerHTML = grid();
        const y0 = V ? 520 : 300, y1 = V ? 1230 : 870, X = V ? 400 : (modo === 'resumen' ? 480 : 560), yT = T => y0 + (38 - T) * (y1 - y0) / 12;
        const ticks = [...Array(13)].map((_, k) => { const T = 38 - k, y = yT(T); return `<path d="M${X + 46},${px(y)} h${T % 2 ? 18 : 30}" stroke="${P.soft}" stroke-width="5"/>${T % 2 ? '' : `<text x="${X + 92}" y="${px(y + 13)}" font-family="Brico" font-weight="700" font-size="36" fill="${P.soft}">${T}°</text>`}`; }).join('');
        const zones = ZON.map(([a, b, c, n]) => `<rect x="${X - 120}" y="${px(yT(a))}" width="60" height="${px(yT(b) - yT(a))}" rx="10" fill="${c}"/><text x="${X - 136}" y="${px((yT(a) + yT(b)) / 2 + 12)}" text-anchor="end" font-family="Brico" font-weight="700" font-size="36" fill="${P.soft}">${n}</text>`).join('');
        const LY = k => V ? 640 + k * 160 : 330 + k * 150, LX = V ? X + 230 : X + 330;
        const lines = (modo === 'teaser' ? [35, 32, 28] : modo === 'resumen' ? RES.map(r => r[0]) : [mk]).map((T, k) => { if (modo === 'resumen') { const y = yT(T), ly = LY(k), lbl = RES[k][1], hot = T === 28;
            return `<g class="tl" data-k="${k}" opacity="0"><path d="M${X + 50},${px(y)} H${X + 150} L${LX - 30},${ly} H${LX}" stroke="#fff" stroke-width="5" stroke-dasharray="12 10" fill="none"/><circle cx="${X + 50}" cy="${px(y)}" r="10" fill="#fff"/><rect x="${LX}" y="${ly - 46}" width="${V ? 640 : 700}" height="84" rx="22" fill="${hot ? P.pink : '#fff'}"/><text x="${LX + 26}" y="${ly + 12}" font-family="Brico" font-weight="800" font-size="${V ? 40 : 44}" fill="${hot ? '#fff' : INK}">${T}° · ${lbl}</text></g>`; }
          const y = yT(T), lbl = modo === 'teaser' ? '?' : modo === 'resumen' ? RES[k][1] : T === 35 ? 'Hipotermia' : T === 32 ? 'Tiritona' : T + ' °C';
          return `<g class="tl" data-k="${k}" opacity="0"><path d="M${X + 140},${px(y)} H${V ? 1000 : X + 560}" stroke="#fff" stroke-width="5" stroke-dasharray="14 12"/><rect x="${X + 170}" y="${px(y - (modo === 'teaser' ? 50 : 40))}" width="${modo === 'teaser' ? 110 : lbl.length * 24 + 50}" height="${modo === 'teaser' ? 92 : 70}" rx="20" fill="${modo === 'resumen' && T === 28 ? P.pink : '#fff'}"/><text x="${X + (modo === 'teaser' ? 205 : 195)}" y="${px(y + (modo === 'teaser' ? 22 : 10))}" font-family="Brico" font-weight="800" font-size="${modo === 'teaser' ? 64 : 40}" fill="${modo === 'resumen' && T === 28 ? '#fff' : INK}">${lbl}</text></g>`; }).join('');
        const th = E('div', 'position:absolute;inset:0'); th.innerHTML = svg(W, H, `${zones}<rect x="${X - 40}" y="${y0 - 40}" width="80" height="${y1 - y0 + 60}" rx="40" fill="${P.deep}" stroke="#fff" stroke-width="8"/><circle cx="${X}" cy="${y1 + 70}" r="74" fill="${P.blue}" stroke="#fff" stroke-width="8"/><rect class="hg" x="${X - 20}" y="0" width="40" height="0" rx="20" fill="${P.blue}"/>${ticks}${lines}`);
        el.appendChild(th);
        const rd = E('div', `position:absolute;left:${V ? 560 : X + 130}px;top:${V ? 1420 : y1 - 20}px;color:${P.yellow};font-size:${V ? 96 : 110}px;${FD};${SHD};white-space:nowrap`); el.appendChild(rd);
        if (V) { rd.style.left = '0'; rd.style.right = '0'; rd.style.textAlign = 'center'; rd.style.top = '470px'; }
        const hd = hd0(el, sc, [X + 560 < 1300 ? 1180 : 1240, 300, X + 560 < 1300 ? 540 : 480, 86], [60, 1370, 960, 64, 'center'], [P.ice2, P.pink]);
        if (modo !== 'teaser' && !V) hd.style.top = '360px';
        return { th, rd, hd, yT, y1, X, V }; },
      plan: d => { const b = beatsOf(sc, d), h = H3(sc, d); return { b, h }; },
      build: (tl, T, d, r) => { headsTL(tl, r.hd, (sc.heads || []).length, T.h);
        r.th.querySelectorAll('.tl').forEach((g, k) => { const at = modo === 'teaser' ? (T.h[1] || 2) + k * .35 : modo === 'resumen' ? (T.b[k] != null ? T.b[k] : k * 2.4) + .2 : .9; tl.fromTo(g, { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: .4, ease: 'back.out(2)' }, at); }); },
      tick: (lt, d, T, r) => { let tv;
        if (modo === 'teaser') tv = 37 - .05 * Math.sin(lt * 2);
        else if (modo === 'resumen') { const st = [37, 36, 35, 32, 28]; let k = 0; T.b.forEach((b, i) => { if (lt >= b && i < 4) k = i + 1; }); const prevB = T.b[k - 1] || 0; tv = lerp(st[Math.max(0, k - 1)], st[k], eio(prog(lt, prevB, .9))); if (k === 0) tv = 37; }
        else tv = lerp(mk + (mk === 35 ? 1 : 1), mk, eio(prog(lt, .2, 1.4)));
        const y = r.yT(tv); const hg = r.th.querySelector('.hg'); hg.setAttribute('y', px(y)); hg.setAttribute('height', px(r.y1 + 40 - y));
        r.rd.textContent = tv.toFixed(1).replace('.', ',') + ' °C'; },
      sfx: (T) => modo === 'resumen' ? T.b.slice(0, 4).flatMap(b => [['fall', b], ['tick', b + .9]]) : modo === 'teaser' ? [['shimmer', .3]] : [['fall', .2], ['stamp', 1.6]]
    }); };

  // =============================================================================================
  // MANOS: modo dedos (la mà freda no encerta el botó; fuerza i precisión baixen) · modo celular (el Tito intenta escriure «AYUDA»)
  const HAND = (c) => `<g fill="${c}" stroke="#C98058" stroke-width="5"><rect x="122" y="50" width="54" height="230" rx="27"/><rect x="182" y="20" width="56" height="250" rx="28"/><rect x="244" y="34" width="54" height="236" rx="27"/><rect x="304" y="80" width="50" height="200" rx="25"/><rect x="100" y="230" width="270" height="270" rx="80"/><rect x="92" y="268" width="58" height="192" rx="29" transform="rotate(-35 121 440)"/><rect x="140" y="470" width="190" height="130" rx="44"/></g><rect x="118" y="566" width="234" height="104" rx="30" fill="${P.blue}" stroke="#0A1A8C" stroke-width="5"/>`; // 19/12: polze enganxat al palmell, canell ample i màniga (abans semblava un cinquè dit)
  S.manos = (sc) => { const modo = sc.modo || 'dedos';
    return mk2(sc, {
      dom: (el, W, H, V) => { el.innerHTML = grid(); let r = { V };
        if (modo === 'dedos') {
          r.pan = blk(el, 520, 300, [230, 640, 1], [280, 1020, 1], svg(520, 300, `<rect width="520" height="300" rx="40" fill="${INK}"/><circle class="btn" cx="260" cy="150" r="70" fill="${P.blue}" stroke="#fff" stroke-width="10"/><text x="260" y="166" text-anchor="middle" font-family="Brico" font-weight="800" font-size="46" fill="${INK}">OK</text>`));
          r.hand = blk(el, 470, 660, [260, 120, .9], [310, 400, .9], svg(470, 660, HAND(SK))); r.hand.style.transformOrigin = '235px 330px';
          r.tag = blk(el, 200, 80, [700, 300, 1], [720, 520, 1], svg(200, 80, `<rect width="190" height="74" rx="22" fill="${P.yellow}"/><text x="95" y="52" text-anchor="middle" font-family="Brico" font-weight="800" font-size="46" fill="${INK}">15 °C</text>`));
          r.met = blk(el, 640, 300, [1060, 620, 1], [220, 1340, .95], svg(640, 300, `<text x="0" y="40" font-family="Brico" font-weight="800" font-size="44" fill="#fff">Fuerza</text><rect x="0" y="62" width="600" height="44" rx="22" fill="rgba(211,218,255,.2)"/><rect class="f1" x="0" y="62" width="600" height="44" rx="22" fill="${P.pink}"/>
            <text x="0" y="190" font-family="Brico" font-weight="800" font-size="44" fill="#fff">Precisión</text><rect x="0" y="212" width="600" height="44" rx="22" fill="rgba(211,218,255,.2)"/><rect class="f2" x="0" y="212" width="600" height="44" rx="22" fill="${P.pink}"/>`));
          if (V) r.met.style.display = 'none';
        } else {
          r.ph = blk(el, 460, 880, [440, 150, .95], [230, 400, 1.02], svg(460, 880, `<rect width="460" height="880" rx="64" fill="${INK}"/><rect x="22" y="22" width="416" height="836" rx="46" fill="#EEF1FF"/><rect x="170" y="38" width="120" height="26" rx="13" fill="${INK}"/>
            <rect x="50" y="110" width="360" height="90" rx="26" fill="#fff" stroke="${P.blue}" stroke-width="6"/><text class="tx" x="80" y="172" font-family="Brico" font-weight="800" font-size="54" fill="${INK}"></text><rect class="cur" x="0" y="128" width="6" height="56" fill="${P.blue}"/>
            <g class="no" opacity="0"><circle cx="230" cy="330" r="70" fill="${P.pink}"/><path d="M200,300 L260,360 M260,300 L200,360" stroke="#fff" stroke-width="16" stroke-linecap="round"/></g>
            <text class="at" x="230" y="460" text-anchor="middle" font-family="Brico" font-weight="700" font-size="36" fill="${INK}">Intento 1</text>
            <g class="deco" transform="translate(40 520)">${'QWERTYUIOPASDFGHJKLÑZXCVBNM'.split('').map((ch, i) => { const row = i < 10 ? 0 : i < 20 ? 1 : 2, col = i < 10 ? i : i < 20 ? i - 10 : i - 20, x = col * 38 + row * 16, y = row * 78; return `<g class="ky" data-c="${ch}"><rect x="${x}" y="${y}" width="32" height="64" rx="8" fill="#fff" stroke="#C7D0FF" stroke-width="3"/><text x="${x + 16}" y="${y + 44}" text-anchor="middle" font-family="Brico" font-weight="700" font-size="26" fill="${INK}">${ch}</text></g>`; }).join('')}</g>`));
          const TW = V ? 300 : 380; r.tb = titoBox(TW, LAY.jacket); r.tb.style.left = (V ? 730 : 1240) + 'px'; r.tb.style.top = (V ? 1000 : 340) + 'px'; el.appendChild(r.tb);
          r.sc = E('div', `position:absolute;left:${V ? 60 : 1100}px;top:${V ? 1180 : 940}px;color:#fff;font-size:${V ? 54 : 50}px;${FD};${SHD}`, `Éxitos: <span style="color:${P.yellow}">0</span>`); el.appendChild(r.sc);
          if (V) { r.sc.style.display = 'none'; } // 19/12: al Short, el comptador era il·legible
        }
        r.hd = hd0(el, sc, [1060, 300, 660, 86], [60, modo === 'dedos' ? 1350 : 1200, 960, 72, 'center'], [P.yellow, P.pink]); return r; },
      plan: d => ({ h: H3(sc, d), b: beatsOf(sc, d) }),
      build: (tl, T, d, r) => { headsTL(tl, r.hd, (sc.heads || []).length, T.h); if (r.sc) tl.fromTo(r.sc, { opacity: 0 }, { opacity: 1, duration: .3 }, Math.max(.5, d - 2.6)); },
      tick: (lt, d, T, r) => {
        if (modo === 'dedos') { const k = eio(prog(lt, .4, Math.min(4, d - 1))); r.met.querySelector('.f1').setAttribute('width', px(600 * (1 - .45 * k))); r.met.querySelector('.f2').setAttribute('width', px(600 * (1 - .55 * k)));
          const ph = (lt % 1.6) / 1.6, press = Math.sin(ph * Math.PI), miss = (Math.floor(lt / 1.6) % 2 ? 1 : -1) * (40 + 60 * k);
          r.hand.style.transform = `translate(${px(miss * press)}px,${px(130 * press + Math.sin(lt * 40) * 4 * k)}px) rotate(180deg)`; r.tag.style.transform = `translate(${px(miss * press * .9)}px,${px(120 * press)}px)`;
          r.pan.querySelector('.btn').setAttribute('fill', press > .95 && Math.abs(miss) < 30 ? P.cyan : P.blue); return; }
        const tries = ['AUYDA', 'AYDUA', 'AUDYA'], seg = Math.max(1.6, (d - .6) / 3), i = Math.min(2, Math.floor(lt / seg)), u = (lt - i * seg) / seg, word = tries[i], n = Math.min(word.length, Math.floor(u * 1.5 * word.length));
        r.ph.querySelector('.tx').textContent = word.slice(0, n); r.ph.querySelector('.cur').setAttribute('x', px(80 + n * 34 + 4)); r.ph.querySelector('.cur').setAttribute('opacity', Math.floor(lt * 3) % 2 ? 1 : 0);
        r.ph.querySelector('.no').setAttribute('opacity', u > .72 ? 1 : 0); r.ph.querySelector('.at').textContent = 'Intento ' + (i + 1);
        r.ph.querySelectorAll('.ky').forEach(k => k.querySelector('rect').setAttribute('fill', n > 0 && u < .7 && k.dataset.c === word[n - 1] ? P.blue : '#fff'));
        r.ph.style.transform = r.ph.style.transform.replace(/ rotate\([^)]*\)/, '') + ` rotate(${px(Math.sin(lt * 31) * .8)}deg)`;
        titoAnim(r.tb, lt, { mood: u > .72 ? 'angry' : 'tired', tirita: .6, fatigue: .4, puffs: false }); },
      sfx: (T, d) => { if (modo === 'dedos') return []; const seg = Math.max(1.6, (d - .6) / 3), s = []; for (let i = 0; i < 3; i++) { for (let k = 0; k < 5; k++) s.push(['click', i * seg + (k + .5) * seg * .7 / 5 / 1.05]); s.push(['press', i * seg + seg * .72]); } return s; }
    }); };

  // =============================================================================================
  // HOLOGRAMA: el simulador del laboratori (sense el Tito). temp · modo (normal | espejismo | corazon | cerebro)
  S.holograma = (sc) => { const modo = sc.modo || 'normal', u = 'h' + Math.random().toString(36).slice(2, 7), tLbl = sc.temp === 14 ? '13,7 °C' : (sc.temp || 30) + ' °C';
    return mk2(sc, {
      dom: (el, W, H, V) => { el.style.background = `linear-gradient(180deg,#070B45 0%,#0C1170 70%,#141C8A 100%)`;
        const fl = E('div', 'position:absolute;inset:0'); const GY = V ? 1440 : 960; fl.innerHTML = svg(W, H, [...Array(9)].map((_, k) => `<path d="M${W / 2},${GY - 120} L${px(W / 2 + (k - 4) * W * .32)},${H}" stroke="rgba(127,178,255,.18)" stroke-width="3"/>`).join('') + [...Array(5)].map((_, k) => `<path d="M0,${GY - 60 + k * k * 18} H${W}" stroke="rgba(127,178,255,.14)" stroke-width="3"/>`).join('') +
          `<ellipse cx="${V ? 540 : 620}" cy="${GY}" rx="${V ? 300 : 280}" ry="60" fill="none" stroke="${P.blue}" stroke-width="10" opacity=".8"/><ellipse class="pl" cx="${V ? 540 : 620}" cy="${GY}" rx="${V ? 260 : 240}" ry="44" fill="${P.blue}" opacity=".25"/>`); el.appendChild(fl);
        const zoomC = modo === 'corazon', zoomB = modo === 'cerebro';
        const fig = blk(el, 400, 900, zoomC ? [200, 120, 1.75] : zoomB ? [100, 290, 2.6] : [450, 210, .84], zoomC ? [96, 420, 2.0] : zoomB ? [20, 420, 2.6] : [370, 640, .84], svg(400, 900, `<defs><pattern id="${u}p" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="3" fill="${P.blue}" opacity=".35"/></pattern></defs>
          <g class="hf"><path d="${BODY}" fill="url(#${u}p)" stroke="${P.blue}" stroke-width="4"/><g class="hh" fill="url(#${u}p)" stroke="${P.blue}" stroke-width="4">${HEAD}</g>
          <g class="jk" opacity="0"><path d="M100,200 C120,180 170,172 196,172 L196,470 L112,470 C112,380 104,280 100,200Z M300,200 C280,180 230,172 204,172 L204,470 L288,470 C288,380 296,280 300,200Z" fill="#4A5BE8" stroke="#fff" stroke-width="4"/></g>
          ${zoomC ? `<circle cx="222" cy="300" r="62" fill="${P.deep}" stroke="#fff" stroke-width="4"/><g class="ht">${organ('corazon', 180, 252, 84, 96)}</g>` : ''}${zoomB ? `<g class="br">${organ('cerebro', 152, 50, 96, 78)}</g><path class="sh" d="M200,10 L250,28 L250,70 C250,100 228,118 200,128 C172,118 150,100 150,70 L150,28Z" fill="none" stroke="${P.cyan}" stroke-width="5" opacity="0"/>` : ''}</g>
          <rect class="scan" x="40" y="0" width="320" height="10" fill="${P.cyan}" opacity=".35"/>
          ${modo === 'espejismo' ? `<g class="mir" opacity="0" transform="translate(70 110)"><path d="M230,20 C230,-30 300,-60 340,-30 C380,-70 450,-30 430,20 C470,40 450,90 400,86 L250,86 C210,86 200,40 230,20Z" fill="#fff"/><circle cx="335" cy="30" r="30" fill="#FF9A6A"/>${[...Array(8)].map((_, i) => `<path d="M335,-12 v-12" stroke="#FF9A6A" stroke-width="6" stroke-linecap="round" transform="rotate(${i * 45} 335 30)"/>`).join('')}</g><g class="sw">${[0, 1, 2].map(k => `<path d="M${150 + k * 50},40 q10,-14 0,-28 q-10,-14 0,-28" stroke="${P.pink}" stroke-width="6" fill="none" stroke-linecap="round"/>`).join('')}</g>` : ''}`));
        const mon = blk(el, 600, 300, [1110, 250, 1], [140, 400, 1.33], svg(600, 300, `<rect width="600" height="300" rx="30" fill="#0A0F5C" stroke="${P.blue}" stroke-width="5"/><text x="30" y="56" font-family="Brico" font-weight="800" font-size="34" fill="${P.blue}">SIMULADOR</text><text x="570" y="128" text-anchor="end" style="${FD}" font-size="96" fill="${P.yellow}">${tLbl}</text>
          <clipPath id="${u}c"><rect x="20" y="170" width="560" height="110"/></clipPath><polyline class="ecg" clip-path="url(#${u}c)" points="" fill="none" stroke="${P.cyan}" stroke-width="5"/>
          <path class="hrt" d="M50,110 C50,90 80,86 86,104 C92,86 122,90 122,110 C122,130 86,150 86,150 C86,150 50,130 50,110Z" fill="${P.pink}"/>${modo === 'cerebro' ? `<text x="140" y="130" font-family="Brico" font-weight="700" font-size="36" fill="${P.soft}">Oxígeno</text><rect x="140" y="140" width="200" height="20" rx="10" fill="rgba(211,218,255,.2)"/><rect class="o2" x="140" y="140" width="200" height="20" rx="10" fill="${P.cyan}"/>` : ''}`));
        const warn = E('div', `position:absolute;left:${V ? 140 : 1110}px;top:${V ? 1100 : 600}px;padding:14px 28px 18px;border-radius:22px;background:#fff;color:${INK};font-size:${V ? 50 : 44}px;font-weight:800;opacity:0`, 'Moverlo con cuidado'); el.appendChild(warn);
        const hd = hd0(el, sc, [1110, 640, 600, 80], [60, 1250, 960, 70, 'center'], [P.yellow, P.blue]);
        if (modo === 'corazon' && !V) hd.style.top = '720px';
        return { fig, mon, warn, hd, V }; },
      plan: d => ({ h: H3(sc, d), b: beatsOf(sc, d) }),
      build: (tl, T, d, r) => { headsTL(tl, r.hd, (sc.heads || []).length, T.h); tl.fromTo(r.fig, { opacity: 0 }, { opacity: 1, duration: .6 }, 0).fromTo(r.mon, { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: .45, ease: 'back.out(2)' }, .3);
        if (modo === 'espejismo') { tl.to(r.fig.querySelector('.mir'), { opacity: 1, duration: .4 }, .8); const jk = r.fig.querySelector('.jk'); tl.set(jk, { opacity: 1 }, 0).to(jk, { y: 460, opacity: 0, duration: 1.4, ease: 'power2.in' }, (T.b[1] || 3) + .4); }
        if (modo === 'corazon') tl.fromTo(r.warn, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .35, ease: 'back.out(2.5)' }, (T.h[2] || T.b[2] || 5) - .1);
        if (modo === 'cerebro') tl.to(r.fig.querySelector('.sh'), { opacity: 1, duration: .5 }, (T.h[1] || 2.5)); },
      tick: (lt, d, T, r) => { const f = r.fig;
        f.querySelector('.hf').setAttribute('opacity', (.82 + .18 * Math.sin(lt * 23) * Math.sin(lt * 7)).toFixed(2)); f.querySelector('.scan').setAttribute('y', px((lt * 260) % 900));
        if (modo === 'normal') f.querySelector('.hh').setAttribute('transform', `rotate(${px(10 * eio(prog(lt, .8, 2)))} 200 170)`);
        if (modo === 'espejismo') f.querySelector('.sw').setAttribute('transform', `translate(0 ${px(-((lt * 30) % 28))})`);
        // ECG: lent (normal), irregular (corazon), molt lent (cerebro)
        const per = modo === 'corazon' ? null : modo === 'cerebro' ? 2.6 : 1.5, pts = [];
        for (let x = 0; x <= 560; x += 4) { const tt = lt - (560 - x) / 220; let y = 0; if (per) { const ph = ((tt % per) + per) % per; y = ph < .12 ? -Math.sin(ph / .12 * Math.PI) * 50 : 0; } else { const k = Math.floor(tt * 2.2), ph = tt * 2.2 - k; y = hash(k, 3) > .45 && ph < .2 ? -Math.sin(ph / .2 * Math.PI) * (20 + 40 * hash(k, 5)) : Math.sin(tt * 40) * 3 * hash(k, 7); } pts.push(`${20 + x},${px(230 + y)}`); }
        r.mon.querySelector('.ecg').setAttribute('points', pts.join(' '));
        const bt = per ? ((lt % per) < .2 ? 1.15 : 1) : 1 + .12 * Math.max(0, Math.sin(lt * 9 + Math.sin(lt * 3) * 2)); r.mon.querySelector('.hrt').setAttribute('transform', `translate(86 118) scale(${px(bt)}) translate(-86 -118)`);
        if (modo === 'corazon') { const ht = f.querySelector('.ht'); if (ht) ht.setAttribute('transform', `translate(222 300) scale(${px(bt)}) translate(-222 -300)`); }
        if (modo === 'cerebro') { r.mon.querySelector('.o2').setAttribute('width', px(200 * (1 - .78 * eio(prog(lt, .6, 2.4))))); const br = f.querySelector('.br'); if (br) br.setAttribute('opacity', (.8 + .2 * Math.sin(lt * 2)).toFixed(2)); } },
      sfx: (T, d) => { const s = []; const per = modo === 'corazon' ? .7 : modo === 'cerebro' ? 2.6 : 1.5; for (let t = .6; t < d - .3; t += per * (modo === 'corazon' ? (.7 + hash(Math.floor(t * 10), 2) * .9) : 1)) s.push(['blip', t]); return s.slice(0, 12); }
    }); };

  // =============================================================================================
  // ARCHIVO: «cinemàtica d'arxiu» il·lustrada (sèpia, gra, perforacions de pel·lícula, Ken Burns, rètol d'any i lloc).
  // Sense persones identificables. modo rio (riu gelat, helicòpter) · maquina (esquema de la màquina que escalfa la sang) · traje (prova militar dels anys 50)
  S.archivo = (sc) => { const modo = sc.modo || 'rio', SE = ['#F1E3C4', '#D9C29A', '#B89A6E', '#8A6C46', '#5C4428', '#3A2A18'];
    return mk2(sc, {
      dom: (el, W, H, V) => { el.style.background = '#1E150C';
        const fw = V ? 960 : 1600, fh = V ? 1060 : 740, fx = (W - fw) / 2, fy = V ? 420 : 250;
        let art = '';
        if (modo === 'rio') art = `<rect width="1600" height="740" fill="${SE[0]}"/><path d="M0,330 L200,200 L380,300 L560,170 L760,290 L980,160 L1200,280 L1400,190 L1600,300 L1600,420 L0,420Z" fill="${SE[1]}"/>
          ${[...Array(12)].map((_, i) => `<path d="M${60 + i * 130},${430 - (i % 3) * 10} l38,-120 l38,120Z M${70 + i * 130},${400 - (i % 3) * 10} l28,-80 l28,80Z" fill="${SE[4]}"/>`).join('')}<path d="M0,430 C400,470 1200,400 1600,450 L1600,740 L0,740Z" fill="#FBF4E4"/><path d="M200,560 C600,520 1000,620 1500,560 L1500,640 C1000,690 600,600 200,640Z" fill="${SE[1]}"/>
          <ellipse cx="820" cy="600" rx="120" ry="30" fill="${SE[5]}"/><ellipse class="rp" cx="820" cy="600" rx="150" ry="40" fill="none" stroke="${SE[4]}" stroke-width="5"/>
          <g class="heli"><path d="M0,0 C30,-30 120,-30 150,0 C140,24 40,30 0,0Z" fill="${SE[5]}"/><path d="M150,-6 L260,-14 L262,0 L150,8Z" fill="${SE[5]}"/><path class="rot" d="M-60,-34 H210" stroke="${SE[5]}" stroke-width="8"/><path d="M30,26 h90 M50,18 v8 M100,18 v8" stroke="${SE[5]}" stroke-width="6"/></g><path class="beam" d="" fill="#FFF8E4" opacity=".55"/>`;
        if (modo === 'maquina') art = `<rect width="1600" height="740" fill="${SE[0]}"/>${[...Array(16)].map((_, i) => `<path d="M${i * 100},0 V740" stroke="${SE[1]}" stroke-width="2"/>`).join('')}
          <g transform="translate(560 160)"><rect width="480" height="420" rx="30" fill="${SE[2]}" stroke="${SE[5]}" stroke-width="8"/>${[0, 1, 2].map(k => `<circle cx="${100 + k * 140}" cy="110" r="52" fill="${SE[0]}" stroke="${SE[5]}" stroke-width="6"/><path class="dl" data-k="${k}" d="M${100 + k * 140},110 v-38" stroke="${SE[5]}" stroke-width="7" stroke-linecap="round"/>`).join('')}
            <rect x="60" y="220" width="360" height="140" rx="20" fill="${SE[0]}" stroke="${SE[5]}" stroke-width="6"/><path class="coil" d="M90,290 q30,-50 60,0 q30,50 60,0 q30,-50 60,0 q30,50 60,0 q30,-50 60,0" stroke="${P.pink}" stroke-width="10" fill="none"/><text x="240" y="400" text-anchor="middle" font-family="Brico" font-weight="800" font-size="36" fill="${SE[5]}">CALIENTA LA SANGRE</text></g>
          <path class="tb1" d="M120,520 C300,520 380,330 560,330" stroke="${SE[4]}" stroke-width="30" fill="none" stroke-linecap="round"/><path class="tb2" d="M1040,430 C1240,430 1300,560 1480,560" stroke="${SE[4]}" stroke-width="30" fill="none" stroke-linecap="round"/>
          <text x="120" y="600" font-family="Brico" font-weight="800" font-size="34" fill="${SE[5]}">sangre fría</text><text x="1480" y="640" text-anchor="end" font-family="Brico" font-weight="800" font-size="34" fill="${SE[5]}">sangre tibia</text>
          ${[...Array(10)].map(() => `<circle class="bd" r="11" fill="${P.pink}"/>`).join('')}<g class="hrt" transform="translate(1480 380)"><path d="M-60,-10 C-60,-50 -10,-56 0,-24 C10,-56 60,-50 60,-10 C60,30 0,70 0,70 C0,70 -60,30 -60,-10Z" fill="${P.pink}" stroke="${SE[5]}" stroke-width="6"/></g>
          <polyline class="ecg" points="" fill="none" stroke="${SE[5]}" stroke-width="6" opacity="0"/>`;
        if (modo === 'traje') art = `<rect width="1600" height="740" fill="${SE[0]}"/><rect y="560" width="1600" height="180" fill="${SE[1]}"/>${[...Array(30)].map((_, i) => `<circle cx="${(i * 97) % 1600}" cy="${(i * 53) % 520}" r="6" fill="#fff" opacity=".8" class="sn"/>`).join('')}
          <g transform="translate(1180 140)"><rect width="90" height="300" rx="45" fill="${SE[0]}" stroke="${SE[5]}" stroke-width="6"/><circle cx="45" cy="300" r="50" fill="${SE[3]}" stroke="${SE[5]}" stroke-width="6"/><rect x="33" y="160" width="24" height="140" fill="${SE[3]}"/></g>
          <g transform="translate(560 120)"><path d="M60,250 C40,170 90,130 170,126 C250,130 300,170 280,250 L300,560 L40,560Z" fill="${SE[3]}" stroke="${SE[5]}" stroke-width="7"/><path d="M60,250 C0,320 -10,420 10,470 M280,250 C340,320 350,420 330,470" stroke="${SE[3]}" stroke-width="58" stroke-linecap="round" fill="none"/><circle cx="10" cy="480" r="38" fill="${SE[4]}"/><circle cx="330" cy="480" r="38" fill="${SE[4]}"/>
            <path d="M80,560 h80 v40 h-90Z M180,560 h80 v40 h-90Z" fill="${SE[5]}"/><path d="M110,150 C130,190 210,190 230,150" stroke="${SE[2]}" stroke-width="30" fill="none"/>${[0, 1, 2, 3].map(k => `<path d="M${90 + k * 50},300 v200" stroke="${SE[4]}" stroke-width="5" opacity=".5"/>`).join('')}
            <circle class="hd" cx="170" cy="70" r="62" fill="${SE[1]}" stroke="${SE[5]}" stroke-width="7"/><path d="M114,52 C130,10 210,10 226,52" fill="${SE[4]}"/>
            <g class="hw">${[0, 1, 2, 3].map(k => `<path d="M${125 + k * 30},-10 q12,-16 0,-32 q-12,-16 0,-32" stroke="${P.pink}" stroke-width="8" fill="none" stroke-linecap="round"/>`).join('')}</g><circle class="glo" cx="170" cy="70" r="90" fill="${P.pink}" opacity="0"/></g>`;
        const kb = E('div', `position:absolute;left:${fx}px;top:${fy}px;width:${fw}px;height:${fh}px;overflow:hidden;border-radius:10px`); el.appendChild(kb);
        const inner = E('div', `position:absolute;left:0;top:0;width:1600px;height:740px;transform-origin:50% 50%`); inner.innerHTML = svg(1600, 740, art) + `<div style="position:absolute;inset:0;mix-blend-mode:multiply;background:radial-gradient(ellipse at center,transparent 50%,rgba(58,42,24,.6) 100%)"></div>`; kb.appendChild(inner);
        const sk = V ? Math.max(fw / 1600, fh / 740) : 1; inner.dataset.k = sk; if (V) { inner.style.left = ((fw - 1600) / 2) + 'px'; inner.style.top = ((fh - 740) / 2) + 'px'; }
        const gr = E('div', `position:absolute;left:${fx}px;top:${fy}px;width:${fw}px;height:${fh}px;pointer-events:none`); gr.innerHTML = svg(fw, fh, [...Array(40)].map(() => `<circle class="gn" r="2" fill="${SE[5]}" opacity="0"/>`).join('') + `<path class="scr" d="M0,0 V${fh}" stroke="${SE[5]}" stroke-width="2" opacity=".3"/>`); el.appendChild(gr);
        const holes = E('div', 'position:absolute;inset:0;pointer-events:none'); holes.innerHTML = svg(W, H, [...Array(V ? 14 : 10)].map((_, i) => { const y = fy + 20 + i * (fh - 40) / (V ? 13 : 9); return `<rect x="${fx - 46}" y="${px(y - 14)}" width="30" height="28" rx="6" fill="#3A2A18"/><rect x="${fx + fw + 16}" y="${px(y - 14)}" width="30" height="28" rx="6" fill="#3A2A18"/>`; }).join('')); el.appendChild(holes);
        const rt = E('div', `position:absolute;left:${fx + 30}px;top:${fy + fh - 96}px;padding:10px 26px 14px;background:${SE[5]};color:${SE[0]};border-radius:12px;font-size:${V ? 46 : 42}px;font-weight:800;letter-spacing:1px`, sc.rotulo || ''); el.appendChild(rt);
        return { kb, inner, gr, rt, fw, fh, sk, V }; },
      plan: d => ({ b: beatsOf(sc, d) }),
      build: (tl, T, d, r) => { tl.fromTo(r.rt, { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: .5 }, .4); },
      tick: (lt, d, T, r) => { const k = +r.inner.dataset.k * (1.02 + .07 * eio(prog(lt, 0, d))); r.inner.style.transform = `scale(${k.toFixed(4)}) translate(${px(-10 * eio(prog(lt, 0, d)))}px,0)`;
        r.kb.style.filter = `brightness(${(.95 + .06 * Math.sin(lt * 31) * Math.sin(lt * 7)).toFixed(3)}) sepia(.25)`;
        r.gr.querySelectorAll('.gn').forEach((g, i) => { const f = Math.floor(lt * 12); g.setAttribute('cx', px(hash(i, f) * r.fw)); g.setAttribute('cy', px(hash(i + 50, f) * r.fh)); g.setAttribute('opacity', (hash(i, f + 3) * .5).toFixed(2)); });
        r.gr.querySelector('.scr').setAttribute('transform', `translate(${px(hash(Math.floor(lt * 4), 9) * r.fw)} 0)`);
        const q = c => r.inner.querySelector(c), qa = c => r.inner.querySelectorAll(c);
        if (modo === 'rio') { const hx = lerp(1300, 900, eio(prog(lt, 0, d))), hy = 120 + Math.sin(lt * 1.3) * 10; q('.heli').setAttribute('transform', `translate(${px(hx)} ${px(hy)})`); q('.rot').setAttribute('transform', `translate(75 0) scale(${px(Math.cos(lt * 30))} 1) translate(-75 0)`);
          q('.beam').setAttribute('d', `M${px(hx + 70)},${px(hy + 20)} L${px(820 - 160 + Math.sin(lt) * 30)},610 L${px(820 + 160 + Math.sin(lt) * 30)},610Z`); q('.rp').setAttribute('rx', px(150 + ((lt * 40) % 60))); q('.rp').setAttribute('opacity', (1 - ((lt * 40) % 60) / 60).toFixed(2)); }
        if (modo === 'maquina') { const b2 = T.b[1] != null ? T.b[1] : 3, P1 = q('.tb1'), P2 = q('.tb2'), L1 = P1.getTotalLength(), L2 = P2.getTotalLength();
          qa('.bd').forEach((c, i) => { const uu = ((lt * .35 + i / 10) % 1); let pt, col; if (uu < .45) { pt = P1.getPointAtLength(L1 * uu / .45); col = '#9AA8E8'; } else if (uu < .55) { pt = { x: 560 + 480 * (uu - .45) / .1, y: 450 }; col = '#C98AA0'; } else { pt = P2.getPointAtLength(L2 * (uu - .55) / .45); col = P.pink; } c.setAttribute('cx', px(pt.x)); c.setAttribute('cy', px(pt.y)); c.setAttribute('fill', col); c.setAttribute('opacity', uu > .45 && uu < .55 ? 0 : 1); });
          qa('.dl').forEach((g, i) => g.setAttribute('transform', `rotate(${px(Math.sin(lt * (1 + i * .4) + i) * 40)} ${660 + i * 140} 270)`)); q('.coil').setAttribute('opacity', (.6 + .4 * Math.sin(lt * 6)).toFixed(2));
          const beat = lt > b2 + .5, ph = (lt % .9) / .9; q('.hrt').setAttribute('transform', `translate(1480 380) scale(${beat ? px(1 + (ph < .15 ? .18 : 0)) : 1})`); q('.hrt').setAttribute('opacity', beat ? 1 : .45);
          const pts = []; for (let x = 0; x <= 300; x += 5) { const tt = lt - (300 - x) / 200, p2 = ((tt % .9) + .9) % .9; pts.push(`${1330 + x},${px(500 + (tt > b2 + .5 && p2 < .12 ? -Math.sin(p2 / .12 * Math.PI) * 40 : 0))}`); } q('.ecg').setAttribute('points', pts.join(' ')); q('.ecg').setAttribute('opacity', beat ? 1 : 0); }
        if (modo === 'traje') { q('.hw').setAttribute('transform', `translate(0 ${px(-((lt * 30) % 32))})`); q('.glo').setAttribute('opacity', (lt > (T.b[1] || 3) ? .25 + .1 * Math.sin(lt * 4) : 0).toFixed(2)); qa('.sn').forEach((s, i) => s.setAttribute('transform', `translate(0 ${px((lt * (30 + i % 5 * 8)) % 560)})`)); } },
      sfx: () => [['click', .1], ['click', .6]]
    }); };
})();
