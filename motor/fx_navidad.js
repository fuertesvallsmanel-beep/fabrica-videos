// Cuerpo al Límite — ESPECIAL DE NADAL (20/12/2026, publicat el 24/12). Tot fet de zero, vertical natiu (1080×1920; contingut y 380–1530).
// El Tito de Papá Noel (cos sencer de cara, TitoBody + vestit, gorro i barba postissa amb goma), trineu i rens, poble nevat de nit,
// la Terra amb el recorregut, efectes de velocitat (estels que s'estiren, línies), escalfor del trineu, neu i purpurina.
// Escenes: trineo (despega) · globo · casas · velocidad · calor · frenazo · galleta · veredicto_navidad
// Sons: cascavells (bells:d), vent, xiulet de velocitat (whistle), bang sònic (boom), espurneig de foc (fire:d), frenada (screech), molla (boing).
(function () {
  const M = window.Motor, S = M.S, { E, eo, eio, prog, lerp, clamp } = M.h;
  const { P, FD, SHD, VERT, px, hash, beatsOf, blk, svg, mk2 } = window.FRIO;
  const INK = '#0B0F4A', SK = '#EBAA80', FUR = '#F4F6FF', RED = '#FF3B6B', RED2 = '#C81E4F', BROWN = '#9A6A45', BROWN2 = '#7A5134', BELLY = '#C9A07A';
  const bk = (u, s = 1.9) => { u = clamp(u); const c = s + 1; return 1 + c * Math.pow(u - 1, 3) + s * Math.pow(u - 1, 2); };
  const settle = (lt, t0, amp, f = 9, k = 4) => lt < t0 ? 0 : amp * Math.exp(-(lt - t0) * k) * Math.sin((lt - t0) * f);
  const B = (T, i, def) => (T.b[i] != null ? T.b[i] : def);
  let UID = 0;

  // ---------------------------------------------------------------------------------------------
  // EL TITO DE PAPÁ NOEL: TitoBody amb vestit (pantalons i botes, pell blanca, cinturó), gorro i barba postissa (amb goma: és un disfressat)
  const SantaB = {
    svg(w) { let s = TitoBody.svg(w);
      s = s.replace(/stroke="#2B3FE6"/g, `stroke="${RED2}"`).replace(/stroke="#141A5E"/g, `stroke="${RED}"`).replace('<path d="M134,592 L266,592 L268,648 C236,662 164,662 132,648Z" fill="#141A5E"/>', `<path d="M134,592 L266,592 L268,648 C236,662 164,662 132,648Z" fill="${RED2}"/>`)
        .replace(/fill="#F4F6FF"\/><path d="M-32,12 L32,12" stroke="#C7D0FF"/g, `fill="#1B1F3A"/><path d="M-32,12 L32,12" stroke="#3A3F66"`)
        .replace(/<g class="(aFr|aBk)h">/g, (m, c) => `<g class="${c}h"><rect x="-27" y="-36" width="54" height="24" rx="12" fill="${FUR}"/>`);
      const suit = `<path d="M128,566 C132,598 156,616 200,616 C244,616 268,598 272,566" stroke="${FUR}" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M200,396 V600" stroke="${FUR}" stroke-width="24"/>
        <rect x="124" y="540" width="152" height="30" fill="#1B1F3A"/><rect x="183" y="535" width="34" height="40" rx="6" fill="none" stroke="${P.cream}" stroke-width="7"/><path d="M152,382 C170,402 230,402 248,382" stroke="${FUR}" stroke-width="24" fill="none" stroke-linecap="round"/>`;
      s = s.replace('<g class="badge"', suit + '<g class="badge"');
      const hat = `<g class="hat"><path class="hc" d="M118,104 C126,30 176,-8 236,4 C282,14 318,40 336,92 C322,78 300,70 284,78 C286,92 288,100 284,108Z" fill="${RED}"/><path d="M236,4 C282,14 318,40 336,92 C322,78 300,70 284,78" fill="${RED2}" opacity=".5"/>
        <circle class="pom" cx="334" cy="98" r="26" fill="${FUR}"/><path d="M110,112 C150,88 254,88 292,112" stroke="${FUR}" stroke-width="36" fill="none" stroke-linecap="round"/></g>`;
      const beard = `<g class="beard"><path d="M128,222 L118,160 M274,222 L284,160" stroke="#C7D0FF" stroke-width="3" opacity=".8"/>
        <path d="M128,222 C126,300 158,372 201,394 C244,372 276,300 274,222 C266,276 242,312 201,314 C160,312 136,276 128,222Z" fill="${FUR}"/>
        ${[[152, 318], [180, 352], [222, 352], [250, 318], [201, 376]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="20" fill="${FUR}"/>`).join('')}
        <path d="M162,292 C176,274 196,280 201,286 C206,280 226,274 240,292 C228,310 208,306 201,298 C194,306 174,310 162,292Z" fill="${FUR}"/>
        <g class="smoke" opacity="0">${[0, 1, 2].map(k => `<circle class="sm" r="18" fill="#D3DAFF"/>`).join('')}</g></g>`;
      const j = s.indexOf('<g class="aBk">'), k = s.lastIndexOf('</g>', j); return s.slice(0, k) + hat + beard + s.slice(k); }, // dins de headW (el cap porta svgs niats)
    render(s, t, o = {}) { TitoBody.render(s, t, o); const hc = s.querySelector('.hat'); if (hc) hc.setAttribute('transform', `rotate(${px((o.hatW || 0) + Math.sin(t * 2.2) * 2)} 210 100)`);
      const sm = s.querySelector('.smoke'); if (sm) { sm.setAttribute('opacity', o.smoke ? 1 : 0); sm.querySelectorAll('.sm').forEach((c, i) => { const u = ((t * .9 + i / 3) % 1); c.setAttribute('cx', px(170 + i * 30 + Math.sin(t * 3 + i) * 12)); c.setAttribute('cy', px(330 - u * 200)); c.setAttribute('r', px(12 + 30 * u)); c.setAttribute('opacity', px(.7 * (1 - u))); }); } }
  };
  window.SantaB = SantaB;

  // ---------------------------------------------------------------------------------------------
  // ESCENARI: cel de nit, lluna, estrelles, poble nevat amb xemeneies i finestres enceses; neu i purpurina
  const stars = (W, H, n, seed) => [...Array(n)].map((_, i) => `<circle class="st" cx="${px(hash(i, seed) * W)}" cy="${px(hash(seed, i + 1) * H)}" r="${px(1.6 + hash(i, i + seed) * 3)}" fill="#fff" opacity="${px(.25 + .6 * hash(i * 3, seed))}"/>`).join('');
  function sky(el, W, H, moon) { el.style.background = `linear-gradient(180deg,#060A3D 0%,#0C1170 55%,#1A2399 100%)`;
    const g = E('div', 'position:absolute;inset:0'); g.innerHTML = svg(W, H, stars(W, H * .8, 110, 5) + (moon ? `<circle cx="${moon[0]}" cy="${moon[1]}" r="${moon[2] + 40}" fill="${P.cream}" opacity=".08"/><circle cx="${moon[0]}" cy="${moon[1]}" r="${moon[2]}" fill="${P.cream}"/>
      <circle cx="${moon[0] - moon[2] * .35}" cy="${moon[1] - moon[2] * .2}" r="${moon[2] * .16}" fill="#EAD58F" opacity=".7"/><circle cx="${moon[0] + moon[2] * .3}" cy="${moon[1] + moon[2] * .3}" r="${moon[2] * .22}" fill="#EAD58F" opacity=".6"/><circle cx="${moon[0] + moon[2] * .4}" cy="${moon[1] - moon[2] * .4}" r="${moon[2] * .1}" fill="#EAD58F" opacity=".6"/>` : ''));
    el.appendChild(g); return g; }
  const twinkle = (g, lt) => g.querySelectorAll('.st').forEach((s, i) => { if (i % 3 === 0) s.setAttribute('opacity', px(.2 + .6 * (.5 + .5 * Math.sin(lt * (2 + hash(i, 2) * 3) + i)))); });
  const house = (x, y, w, h, k, lit = true) => { const wall = ['#2433C4', '#1724B0', '#3A49C8'][k % 3], roof = k % 2 ? RED2 : '#0C1170', cx = x + w / 2;
    return `<g class="hs"><rect x="${x + w * .62}" y="${y - h * .62}" width="${w * .14}" height="${h * .4}" fill="${RED2}"/><rect x="${x + w * .6}" y="${y - h * .66}" width="${w * .18}" height="${h * .08}" rx="4" fill="${FUR}"/>
      <rect x="${x}" y="${y - h * .5}" width="${w}" height="${h * .5}" fill="${wall}"/><path d="M${x - 14},${y - h * .48} L${cx},${y - h} L${x + w + 14},${y - h * .48}Z" fill="${roof}"/>
      <path d="M${x - 18},${y - h * .46} L${cx},${y - h - 6} L${x + w + 18},${y - h * .46}" stroke="${FUR}" stroke-width="14" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
      ${[0, 1].map(j => `<rect class="win" x="${x + w * (.18 + j * .44)}" y="${y - h * .4}" width="${w * .2}" height="${h * .18}" rx="5" fill="${lit ? P.cream : '#0A0F5C'}"/>`).join('')}<rect x="${cx - w * .09}" y="${y - h * .2}" width="${w * .18}" height="${h * .2}" fill="#0A0F5C"/></g>`; };
  const village = (W, GY, seed, n = 7) => { let x = -40, s = ''; for (let i = 0; i < n; i++) { const w = 150 + hash(i, seed) * 90, h = 230 + hash(seed, i) * 120; s += house(x, GY + 10, w, h, i + seed, hash(i, seed + 3) > .25); x += w + 18; } return s + `<path d="M0,${GY} C${W * .3},${GY - 26} ${W * .7},${GY + 20} ${W},${GY - 8} V${GY + 900} H0Z" fill="#E6F4FF"/><path d="M0,${GY + 40} C${W * .4},${GY + 20} ${W * .6},${GY + 60} ${W},${GY + 36}" stroke="#BFE9FF" stroke-width="10" fill="none"/>`; };
  function snowLayer(el, W, H, n, z) { const g = E('div', 'position:absolute;inset:0;pointer-events:none'); g.innerHTML = svg(W, H, [...Array(n)].map((_, i) => `<circle class="fl" r="${px((z > 1 ? 9 : 3) + hash(i, z * 5) * (z > 1 ? 10 : 4))}" fill="#fff" opacity="${px(z > 1 ? .28 : .35 + .35 * hash(i, 7))}"/>`).join('')); el.appendChild(g); return g; }
  const snowTick = (g, lt, z, wind = 1) => g.querySelectorAll('.fl').forEach((f, i) => { const x = ((hash(i, z * 7) * 1300 + lt * (40 + 70 * hash(i, 2)) * z * wind) % 1300) - 110, y = ((hash(z * 3, i) * 2100 + lt * (110 + 90 * hash(i, 4)) * z) % 2100) - 90; f.setAttribute('cx', px(x + Math.sin(lt * 1.2 + i) * 18)); f.setAttribute('cy', px(y)); });
  const spark = (cls, r, c) => `<path class="${cls}" d="M0,${-r} C${r * .12},${-r * .12} ${r * .12},${-r * .12} ${r},0 C${r * .12},${r * .12} ${r * .12},${r * .12} 0,${r} C${-r * .12},${r * .12} ${-r * .12},${r * .12} ${-r},0 C${-r * .12},${-r * .12} ${-r * .12},${-r * .12} 0,${-r}Z" fill="${c}"/>`;

  // TRINEU amb el Tito i 2 rens (de costat, va cap a la dreta; el Tito, de cara, saluda). Coordenades locals: trineu x 0–430, y -80–260; rens fins a x ≈ 900.
  const reindeer = (k) => `<g class="rd rd${k}"><g class="rdb">
      ${[[-62, 26, 0], [-36, 30, 1], [44, 26, 2], [70, 30, 3]].map(([x, y, j]) => { const L = j < 2 ? 78 : 90; return `<g class="lg" data-x="${x}" data-y="${y}" data-j="${j}"><path d="M0,0 L0,${L}" stroke="${j % 2 ? BROWN2 : BROWN}" stroke-width="18" stroke-linecap="round"/><path d="M-9,${L} h18 v10 h-18z" fill="#2A1D14"/></g>`; }).join('')}
      <ellipse cx="0" cy="0" rx="102" ry="48" fill="${BROWN}"/><ellipse cx="6" cy="18" rx="74" ry="24" fill="${BELLY}"/><path d="M-98,-18 c-22,-6 -30,8 -16,16" fill="${FUR}"/>
      <path d="M64,-14 C84,-50 100,-74 124,-92" stroke="${BROWN}" stroke-width="48" stroke-linecap="round" fill="none"/><path d="M56,-28 C76,-44 96,-58 110,-66" stroke="${RED}" stroke-width="12" fill="none" stroke-linecap="round"/>
      ${[0, 1, 2].map(j => `<circle cx="${70 + j * 16}" cy="${-30 - j * 13}" r="8" fill="${P.cream}" stroke="${INK}" stroke-width="2"/>`).join('')}
      <g class="hd" transform="translate(128 -100)"><path d="M-6,-24 C-18,-64 -6,-94 14,-112 M-10,-56 L-34,-74 M2,-86 L22,-98 M10,-30 C14,-70 32,-90 52,-100 M22,-66 L44,-60" stroke="${P.cream}" stroke-width="9" fill="none" stroke-linecap="round"/>
        <ellipse cx="14" cy="0" rx="42" ry="28" fill="${BROWN}" transform="rotate(18)"/><ellipse cx="46" cy="14" rx="20" ry="16" fill="${BELLY}"/><circle cx="58" cy="10" r="10" fill="#1B1F3A"/>
        <circle cx="8" cy="-8" r="7" fill="#1B1F3A"/><circle cx="10" cy="-10" r="2.5" fill="#fff"/><path d="M-16,-16 C-34,-30 -40,-14 -26,-6Z" fill="${BELLY}"/></g></g></g>`;
  function sleighSVG(uid) { return `<g class="rein"><path d="M430,44 Q515,104 600,90" stroke="${P.cream}" stroke-width="5" fill="none" opacity=".9"/><path d="M430,34 Q600,84 763,49" stroke="${P.cream}" stroke-width="5" fill="none" opacity=".9"/></g>
    <g class="rds"><g class="rdB" transform="translate(700 80) scale(.85)">${reindeer(1)}</g><g class="rdA" transform="translate(520 130)">${reindeer(0)}</g></g>
    <g class="sack"><path d="M-30,40 C-60,-60 30,-120 90,-80 C120,-60 110,10 96,40Z" fill="#E9DCC6"/><path d="M8,-70 C30,-50 50,-50 70,-76" stroke="#C9B89C" stroke-width="10" fill="none"/>
      <rect x="-14" y="-118" width="70" height="60" rx="8" fill="${P.cyan}" transform="rotate(-14 20 -88)"/><path d="M20,-120 V-56 M-14,-88 H56" stroke="${RED}" stroke-width="12" transform="rotate(-14 20 -88)"/>
      <rect x="44" y="-104" width="56" height="48" rx="8" fill="${P.mid}" transform="rotate(10 72 -80)"/><path d="M72,-104 V-56 M44,-80 H100" stroke="${P.cream}" stroke-width="10" transform="rotate(10 72 -80)"/></g>
    <g class="tito"></g>
    <g class="body"><path d="M10,250 H392 C440,250 470,228 468,198 C466,176 446,170 436,184" stroke="${P.cream}" stroke-width="15" fill="none" stroke-linecap="round"/>${[70, 200, 330].map(x => `<path d="M${x},212 V250" stroke="${P.cream}" stroke-width="12"/>`).join('')}
      <path class="bm" d="M-20,-70 C-34,-70 -40,-48 -28,-36 C-20,-28 -6,-34 -8,-46 L0,40 C10,120 30,210 80,218 H330 C380,218 400,180 410,130 L424,64 C430,34 452,30 458,44" stroke="none" fill="${RED}"/>
      <path d="M-8,-46 L0,40 C10,120 30,210 80,218 H330 C380,218 400,180 410,130 L424,64 C428,48 436,40 446,40 L440,64 L430,140 C418,196 390,234 330,234 H80 C20,234 -4,140 -14,40Z" fill="${RED2}"/>
      <path d="M8,70 C40,92 360,92 414,70" stroke="${P.cream}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M60,140 c30,-34 60,34 90,0 c30,-34 60,34 90,0 c30,-34 60,34 90,0" stroke="${P.cream}" stroke-width="7" fill="none" opacity=".7"/></g>`; }
  // munta el trineu en un div: { box, tb (svg del Tito) }; scale = mida
  function sleigh(el, scale) { const box = E('div', `position:absolute;left:0;top:0;width:900px;height:420px;transform-origin:220px 180px`); box.innerHTML = svg(900, 420, `<g transform="translate(40 150)">${sleighSVG()}</g>`); el.appendChild(box);
    const holder = E('div', 'position:absolute;left:40px;top:-229px;width:300px;height:720px'); holder.innerHTML = SantaB.svg(300); box.appendChild(holder); // el Tito, entre el sac (darrere) i el cos del trineu (davant)
    const front = E('div', 'position:absolute;left:0;top:0;width:900px;height:420px'); front.innerHTML = svg(900, 420, `<g transform="translate(40 150)"><g class="body2">${sleighSVG().split('<g class="body">')[1]}</g>`); box.appendChild(front);
    box.querySelector('svg').querySelector('.body').setAttribute('opacity', 0);
    return { box, tb: holder.querySelector('svg.titoB'), scale }; }
  function sleighTick(r, lt, o = {}) { const sv = r.box.querySelector('svg'), sp = o.speed || 1;
    r.box.querySelectorAll('.rd').forEach((rd, k) => { const ph = lt * 11 * sp + k * 1.3; rd.querySelector('.rdb').setAttribute('transform', `translate(0 ${px(Math.sin(ph * 2) * 5)})`);
      rd.querySelectorAll('.lg').forEach(l => { const j = +l.dataset.j, a = Math.sin(ph + (j < 2 ? 0 : Math.PI) + (j % 2) * .6) * 32; l.setAttribute('transform', `translate(${l.dataset.x} ${l.dataset.y}) rotate(${px(a)})`); });
      rd.querySelector('.hd').setAttribute('transform', `translate(128 -100) rotate(${px(9 + Math.sin(ph) * 5)})`); });
    SantaB.render(r.tb, lt, { action: o.action || 'wave', mood: o.mood || 'happy', f: o.f || 0, hatW: o.hatW || 0, smoke: o.smoke }); }

  // bafarada blanca del Tito
  const bubble = (el, txt, x, y, fs) => { const b = E('div', `position:absolute;left:${x}px;top:${y}px;padding:18px 32px 24px;border-radius:40px;background:#fff;color:${INK};font-size:${fs}px;${FD};white-space:nowrap;opacity:0;box-shadow:10px 10px 0 rgba(7,11,69,.45);transform-origin:15% 100%`, txt);
    b.innerHTML += `<div style="position:absolute;left:60px;bottom:-26px;width:0;height:0;border-left:20px solid transparent;border-right:20px solid transparent;border-top:30px solid #fff"></div>`; el.appendChild(b); return b; };
  const pill = (el, html, y, fs, extra = '') => { const p = E('div', `position:absolute;left:0;right:0;top:${y}px;text-align:center;opacity:0;${extra}`); p.innerHTML = `<span style="display:inline-block;padding:14px 34px 18px;border-radius:999px;background:#fff;color:${INK};font-size:${fs}px;font-weight:800;box-shadow:10px 10px 0 rgba(7,11,69,.45)">${html}</span>`; el.appendChild(p); return p; };
  const bigTxt = (el, txt, y, fs, col, extra = '') => { const d = E('div', `position:absolute;left:40px;right:40px;top:${y}px;text-align:center;color:${col};font-size:${fs}px;line-height:1;${FD};${SHD};${extra}`, txt); el.appendChild(d); return d; };
  const fmt = n => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');

  // purpurina (estela del trineu): partícules que neixen a l'emissor i cauen girant
  function glitter(el, n) { const g = E('div', 'position:absolute;inset:0;pointer-events:none'); g.innerHTML = svg(1080, 1920, [...Array(n)].map((_, i) => `<g class="gl">${spark('gp', 10 + hash(i, 3) * 14, [FUR, P.cream, P.cyan, '#FFB3C6'][i % 4])}</g>`).join('')); el.appendChild(g); return g; }
  function glitterTick(g, lt, emit, life = 1.6) { const n = g.querySelectorAll('.gl').length; g.querySelectorAll('.gl').forEach((p, i) => { const per = life, b = lt - ((lt + i * per / n) % per), age = lt - b, u = age / per, e = emit(b);
      const x = e[0] - age * (60 + 80 * hash(i, 1)) + Math.sin(age * 6 + i) * 18, y = e[1] + age * age * 120 + (hash(i, 2) - .5) * 60;
      p.setAttribute('transform', `translate(${px(x)} ${px(y)}) rotate(${px(age * 200 + i * 40)}) scale(${px((1 - u) * (.6 + .6 * Math.abs(Math.sin(age * 9 + i))))})`); p.setAttribute('opacity', b < 0 ? 0 : px(1 - u)); }); }

  // =============================================================================================
  // TRINEO: s'enlairen des de la teulada davant la lluna; el poble baixa, purpurina, neu, «¡Jo, jo, jo!»
  S.trineo = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { const g = sky(el, W, H, [700, 760, 230]);
      const vil = E('div', 'position:absolute;inset:0'); vil.innerHTML = svg(W, H, village(W, 1470, 2, 7)); el.appendChild(vil);
      const back = snowLayer(el, W, H, 40, 1);
      const lines = E('div', 'position:absolute;inset:0;pointer-events:none'); lines.innerHTML = svg(W, H, [...Array(7)].map(() => `<path class="ml" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".35"/>`).join('')); el.appendChild(lines);
      const gl = glitter(el, 46); const sl = sleigh(el, 1); const bub = bubble(el, sc.bub || '¡Jo, jo, jo!', 120, 520, 62); const front = snowLayer(el, W, H, 7, 2.2);
      return { g, vil, back, lines, gl, sl, bub, front }; },
    plan: d => ({ d }),
    build: (tl, T, d, r) => { tl.fromTo(r.bub, { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .38, ease: 'back.out(2.8)' }, .25).to(r.bub, { opacity: 0, scale: .8, duration: .2 }, Math.max(1.6, d - .4)); },
    tick: (lt, d, T, r) => { twinkle(r.g, lt); snowTick(r.back, lt, 1); snowTick(r.front, lt, 2.2);
      const u = eo(clamp(lt / 3.2)), x = lerp(44, 76, u) + Math.sin(lt * 2.4) * 8, y = lerp(930, 760, u) + Math.sin(lt * 3.1) * 14, rot = -12 + Math.sin(lt * 2.4) * 2 + settle(lt, 0, 6, 8, 3);
      r.sl.box.style.transform = `translate(${px(x)}px,${px(y)}px) rotate(${px(rot)}deg) scale(1.0)`;
      r.vil.style.transform = `translateY(${px(lt * 70)}px)`;
      sleighTick(r.sl, lt, { action: 'wave', mood: 'happy', hatW: -6 });
      const emit = b => { const uu = eo(clamp(b / 3.2)), xx = lerp(44, 76, uu), yy = lerp(930, 760, uu); return [xx + 30, yy + 370]; }; glitterTick(r.gl, lt, emit);
      r.lines.querySelectorAll('.ml').forEach((l, i) => { const yy = 700 + i * 110 + ((lt * 300 + i * 90) % 220) - 110, xx = ((lt * 900 + i * 260) % 1400) - 200; l.setAttribute('d', `M${px(1080 - xx)},${px(yy + 300 - (1080 - xx) * .2)} l-160,32`); });
      r.bub.style.left = px(x + 330) + 'px'; r.bub.style.top = px(y - 170) + 'px'; },
    sfx: (T, d) => [['bells:' + d.toFixed(2), 0], ['wind:' + d.toFixed(2), 0], ['whoosh', .02], ['shimmer', .3]]
  });

  // =============================================================================================
  // GLOBO: la Terra de nit (continents que giren, llums de ciutats), el recorregut del trineu en òrbita i el comptador de nens
  S.globo = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { const g = sky(el, W, H, null); const cx = 540, cy = 930, R = 360, u = 'gl' + (UID++);
      const blobs = [...Array(14)].map((_, i) => { const x = hash(i, 11) * 1400, y = cy - R + 60 + hash(11, i) * (2 * R - 120), w = 120 + hash(i, 12) * 220, h = 60 + hash(i, 13) * 140;
        const d = `M${px(x)},${px(y)} c${px(w * .3)},${px(-h * .6)} ${px(w * .8)},${px(-h * .4)} ${px(w)},${px(h * .1)} c${px(w * .1)},${px(h * .5)} ${px(-w * .3)},${px(h * .8)} ${px(-w * .6)},${px(h * .6)} c${px(-w * .3)},${px(-h * .1)} ${px(-w * .5)},${px(-h * .4)} ${px(-w * .4)},${px(-h * .7)}Z`;
        const lights = [...Array(6)].map((_, j) => `<circle cx="${px(x + w * (.2 + .6 * hash(i, j + 20)))}" cy="${px(y + h * (-.1 + .5 * hash(j + 20, i)))}" r="${px(3 + 3 * hash(i, j))}" fill="${P.cream}"/>`).join('');
        return `<path d="${d}" fill="#4C6BFF"/>${lights}`; }).join('');
      const earth = E('div', 'position:absolute;inset:0'); earth.innerHTML = svg(W, H, `<defs><clipPath id="${u}c"><circle cx="${cx}" cy="${cy}" r="${R}"/></clipPath><radialGradient id="${u}s" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient></defs>
        <path class="orbB" fill="none" stroke="${P.cream}" stroke-width="6" stroke-dasharray="4 18" stroke-linecap="round" opacity=".5"/>
        <circle cx="${cx}" cy="${cy}" r="${R + 22}" fill="${P.cyan}" opacity=".14"/><circle cx="${cx}" cy="${cy}" r="${R}" fill="#1F33C8"/>
        <g clip-path="url(#${u}c)"><g class="land">${blobs}<g transform="translate(1400 0)">${blobs}</g></g></g><circle cx="${cx}" cy="${cy}" r="${R}" fill="url(#${u}s)"/>
        <path class="orbF" fill="none" stroke="${P.cream}" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round"/><path class="trl" fill="none" stroke="${P.cream}" stroke-width="12" stroke-linecap="round" opacity=".9"/>
        <g class="ico"><g class="icoi"><path d="M-46,10 H30 C44,10 50,0 48,-10 M-40,10 L-44,-22 L-30,-22 C-26,0 -10,0 20,-4 L36,-18" stroke="${RED}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-36,-6 C-20,2 10,0 34,-14 L24,4 H-34Z" fill="${RED}"/><circle cx="-18" cy="-30" r="14" fill="${SK}"/><path d="M-32,-36 C-26,-56 -8,-56 -2,-40Z" fill="${RED}"/>
          <ellipse cx="80" cy="-14" rx="22" ry="11" fill="${BROWN}"/><path d="M96,-22 L106,-36 M100,-28 L112,-30" stroke="${P.cream}" stroke-width="4" stroke-linecap="round"/><path d="M48,-10 L64,-14" stroke="${P.cream}" stroke-width="3"/></g></g>`); el.appendChild(earth);
      const clock = blk(el, 200, 200, [1500, 300, 1], [826, 420, 1], svg(200, 200, `<circle cx="100" cy="106" r="76" fill="${INK}" stroke="#fff" stroke-width="10"/><path d="M44,40 l22,-18 M156,40 l-22,-18" stroke="#fff" stroke-width="14" stroke-linecap="round"/>${[...Array(12)].map((_, i) => `<path d="M100,40 v12" stroke="${P.soft}" stroke-width="6" transform="rotate(${i * 30} 100 106)"/>`).join('')}<path class="hh" d="M100,106 V66" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path class="hm" d="M100,106 V50" stroke="${P.pink}" stroke-width="6" stroke-linecap="round"/><circle cx="100" cy="106" r="8" fill="#fff"/>`));
      const cl = pill(el, '1 noche', 630, 44, 'left:auto;right:56px;width:260px');
      const num = bigTxt(el, '0', 1330, 132, P.yellow); const lab = bigTxt(el, 'niños esperando regalo', 1462, 50, '#fff', 'font-weight:800;font-stretch:100%;letter-spacing:0');
      const bub = sc.bub ? bubble(el, sc.bub, 80, 470, 60) : null;
      return { g, earth, clock, cl, num, lab, cx, cy, R, bub }; },
    plan: d => ({ b: beatsOf(sc, d) }),
    build: (tl, T, d, r) => { tl.fromTo(r.earth, { scale: .86, opacity: 0, transformOrigin: '540px 930px' }, { scale: 1, opacity: 1, duration: .45, ease: 'back.out(1.8)' }, 0).fromTo(r.num, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .3, ease: 'back.out(2.5)' }, .15)
      .fromTo(r.lab, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .3 }, .35).fromTo(r.clock, { opacity: 0, scale: .4, transformOrigin: '100px 106px' }, { opacity: 1, scale: 1, duration: .35, ease: 'back.out(2.6)' }, B(T, 1, d * .55) - .1).fromTo(r.cl, { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: .3 }, B(T, 1, d * .55) + .1);
      tl.to(r.num, { scale: 1.12, duration: .12, yoyo: true, repeat: 1 }, 1.9);
      if (r.bub) tl.fromTo(r.bub, { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .35, ease: 'back.out(2.8)' }, Math.max(2.2, d - 1.75)); },
    tick: (lt, d, T, r) => { twinkle(r.g, lt); const q = s => r.earth.querySelector(s);
      q('.land').setAttribute('transform', `translate(${px(-((lt * 120) % 1400))} 0)`);
      const rx = 470, ry = 140, rot = -16 * Math.PI / 180, pt = a => { const x = rx * Math.cos(a), y = ry * Math.sin(a); return [r.cx + x * Math.cos(rot) - y * Math.sin(rot), r.cy + x * Math.sin(rot) + y * Math.cos(rot)]; };
      const arc = (a0, a1) => { let s = ''; for (let k = 0; k <= 40; k++) { const p = pt(a0 + (a1 - a0) * k / 40); s += (k ? 'L' : 'M') + px(p[0]) + ',' + px(p[1]); } return s; };
      q('.orbB').setAttribute('d', arc(Math.PI, 2 * Math.PI)); q('.orbF').setAttribute('d', arc(0, Math.PI));
      const a = (lt * 2.1) % (2 * Math.PI), p = pt(a), front = Math.sin(a) > 0; q('.trl').setAttribute('d', arc(a - .7, a)); q('.trl').setAttribute('opacity', front ? .9 : .25); q('.ico').setAttribute('transform', `translate(${px(p[0])} ${px(p[1])}) scale(${front ? 1.25 : .8})`); q('.ico').setAttribute('opacity', front ? 1 : .35);
      q('.icoi').setAttribute('transform', `scale(${Math.cos(a) > 0 ? -1 : 1} 1)`);
      const n = 2e9 * eo(prog(lt, .15, 1.7)); r.num.textContent = (n >= 1.999e9 ? '+' : '') + fmt(n);
      r.clock.querySelector('.hm').setAttribute('transform', `rotate(${px(lt * 720)} 100 106)`); r.clock.querySelector('.hh').setAttribute('transform', `rotate(${px(lt * 60)} 100 106)`); },
    sfx: (T, d) => { const s = [['whoosh', .02]]; for (let k = 0; k < 12; k++) s.push(['blip', .2 + k * .13]); s.push(['stamp', 1.9]); for (let k = 0; k < 6; k++) s.push(['tick', B(T, 1, d * .55) + k * .18]); return s; }
  });

  // =============================================================================================
  // CASAS: graella de cases nevades; un regal cau a cada xemeneia i la finestra s'encén, cada cop més de pressa; comptador que s'embala
  S.casas = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { const g = sky(el, W, H, null); const back = snowLayer(el, W, H, 30, 1);
      const cells = []; let hs = ''; for (let rI = 0; rI < 3; rI++) for (let c = 0; c < 3; c++) { const x = 105 + c * 300, y = 892 + rI * 290; cells.push([x + 14 + 166, y - 178]); hs += `<g class="cell" data-k="${cells.length - 1}">${house(x + 14, y, 240, 250, rI * 3 + c, false)}<g class="gift" opacity="0"><rect x="-26" y="-26" width="52" height="46" rx="8" fill="${[P.cyan, P.mid, FUR][(rI + c) % 3]}"/><path d="M0,-26 V20 M-26,-4 H26" stroke="${RED}" stroke-width="9"/><path d="M0,-26 c-16,-18 -30,-4 -14,4 M0,-26 c16,-18 30,-4 14,4" stroke="${RED}" stroke-width="7" fill="none"/></g></g>`; }
      const grid = E('div', 'position:absolute;inset:0'); grid.innerHTML = svg(W, H, hs + `<path d="M0,1500 H1080 V1920 H0Z" fill="#E6F4FF"/>`); el.appendChild(grid);
      const streak = E('div', 'position:absolute;inset:0;pointer-events:none'); streak.innerHTML = svg(W, H, `<g class="sk"><path d="M-260,0 H0" stroke="${RED}" stroke-width="22" stroke-linecap="round" opacity=".55"/><path d="M-200,-18 H-20 M-220,18 H-30" stroke="${FUR}" stroke-width="8" stroke-linecap="round" opacity=".7"/><circle r="22" fill="${RED}"/><circle cx="6" cy="-8" r="9" fill="${SK}"/></g>`); el.appendChild(streak);
      const num = bigTxt(el, '0', 388, 124, P.yellow); const lab = pill(el, 'casas… ¡y sube!', 518, 46);
      return { g, back, grid, streak, num, lab, cells }; },
    plan: d => { const ev = []; let t = .2, k = 0, dt = .32; while (t < d - .3) { ev.push([t, k % 9]); t += dt; dt = Math.max(.07, dt * .86); k++; } return { ev }; },
    build: (tl, T, d, r) => { tl.fromTo(r.num, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .3, ease: 'back.out(2.5)' }, 0).fromTo(r.lab, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .3 }, .4); },
    tick: (lt, d, T, r) => { twinkle(r.g, lt); snowTick(r.back, lt, 1);
      const cells = r.grid.querySelectorAll('.cell'); const lastOf = new Array(9).fill(-9); T.ev.forEach(([t, k]) => { if (lt >= t) lastOf[k] = t; });
      cells.forEach((c, k) => { const t0 = lastOf[k], age = lt - t0, [gx, gy] = r.cells[k], gi = c.querySelector('.gift');
        const fall = clamp(age / .22); gi.setAttribute('opacity', age >= 0 && age < .24 ? 1 : 0); gi.setAttribute('transform', `translate(${px(gx)} ${px(gy - 130 + fall * 130)}) rotate(${px(age * 300)}) scale(${px(1 - .6 * clamp((age - .18) / .1))})`);
        const lit = age >= .2; c.querySelectorAll('.win').forEach(w => w.setAttribute('fill', lit ? P.cream : '#0A0F5C'));
        c.setAttribute('transform', age >= .2 && age < .5 ? `translate(${px(gx)} ${px(gy + 250)}) scale(${px(1 + .06 * Math.sin((age - .2) / .3 * Math.PI))}) translate(${px(-gx)} ${px(-gy - 250)})` : ''); });
      const ph = (lt * 1.7) % 1, row = Math.floor(lt * 1.7) % 3; r.streak.querySelector('.sk').setAttribute('transform', `translate(${px(-200 + ph * 1500)} ${px(640 + row * 290)})`);
      const n = T.ev.filter(e => lt >= e[0]).length, val = Math.round(lt * lt * 1450); r.num.textContent = fmt(val); r.num.style.transform = `scale(${px(1 + .05 * Math.sin(lt * 30) * prog(lt, 1, 2))})`; },
    sfx: (T, d) => T.ev.map(([t]) => ['pop', t + .2]).concat([['whoosh', .5], ['whoosh', 1.1], ['whoosh', 1.7], ['whoosh', 2.3]])
  });

  // =============================================================================================
  // VELOCIDAD: estels que s'estiren (salt a l'hiperespai), el trineu tremola estirat, velocímetre que s'embala fins a ≈ 400 km/s
  S.velocidad = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { el.style.background = `radial-gradient(900px 1200px at 50% 45%,#1724B0,#060A3D 70%)`; const C0 = [540, 860];
      const st = E('div', 'position:absolute;inset:0'); st.innerHTML = svg(W, H, [...Array(80)].map((_, i) => `<path class="sk" stroke="${[FUR, P.cyan, P.cream, '#fff'][i % 4]}" stroke-width="${px(3 + hash(i, 3) * 5)}" stroke-linecap="round"/>`).join('')); el.appendChild(st);
      const sl = sleigh(el, 1);
      const tag = pill(el, `<svg width="160" height="56" viewBox="0 0 160 56" style="vertical-align:-14px;margin-right:12px"><path d="M6,50 V24 L26,8 L46,24 V50Z M114,50 V24 L134,8 L154,24 V50Z" fill="${P.mid}"/><path d="M52,30 H108 M52,30 l10,-8 M52,30 l10,8 M108,30 l-10,-8 M108,30 l-10,8" stroke="${INK}" stroke-width="5" fill="none" stroke-linecap="round"/></svg>100 m entre casas`, 404, 46);
      const gauge = blk(el, 760, 400, [580, 640, .9], [160, 1100, 1], (V ? '' : '') + svg(760, 400, `<path d="M90,340 A290,290 0 0 1 670,340" stroke="rgba(211,218,255,.2)" stroke-width="44" fill="none" stroke-linecap="round"/><path class="ga" d="M90,340 A290,290 0 0 1 670,340" pathLength="100" stroke="${P.pink}" stroke-width="44" fill="none" stroke-linecap="round" stroke-dasharray="0 100"/>
        ${[0, 100, 200, 300, 400, 500].map(v => { const a = Math.PI * (1 - v / 500), x = 380 + Math.cos(a) * 214, y = 340 - Math.sin(a) * 214; return `<text x="${px(x)}" y="${px(y + 14)}" text-anchor="middle" font-family="Brico" font-weight="800" font-size="38" fill="${P.soft}">${v}</text>`; }).join('')}
        <g class="nd"><path d="M-12,0 L0,-250 L12,0Z" fill="#fff"/><circle r="34" fill="#fff"/><circle r="14" fill="${INK}"/></g>`));
      const ring = E('div', 'position:absolute;inset:0;pointer-events:none'); ring.innerHTML = svg(W, H, `<ellipse class="rg1" cx="700" cy="1000" rx="10" ry="10" fill="none" stroke="#fff" stroke-width="16" opacity="0"/><ellipse class="rg2" cx="700" cy="1000" rx="10" ry="10" fill="none" stroke="${P.cyan}" stroke-width="10" opacity="0"/>`); el.appendChild(ring); const fl = E('div', 'position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none'); el.appendChild(fl);
      gauge.outer.style.display = 'none'; const rd = bigTxt(el, '0 km/s', 1250, 136, P.yellow); const rl = bigTxt(el, 'por segundo, no por hora', 1400, 50, '#fff', 'font-weight:800;font-stretch:100%;letter-spacing:0;opacity:0');
      return { st, sl, tag, gauge, rd, rl, C0, ring, fl }; },
    plan: d => { const b = beatsOf(sc, d); return { tv: clamp(B({ b }, 1, d * .45) - .2, .8, d - 1.6) }; },
    build: (tl, T, d, r) => { tl.fromTo(r.tag, { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: .3, ease: 'back.out(2)' }, .1).fromTo(r.rl, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .3 }, T.tv + .9); },
    tick: (lt, d, T, r) => { const sp = .4 + 2.6 * eio(prog(lt, T.tv - .4, 1.2));
      r.st.querySelectorAll('.sk').forEach((s, i) => { const a = hash(i, 9) * Math.PI * 2, z = ((hash(i, 4) + lt * .35 * sp) % 1), d0 = 40 + z * z * 1100, L = 10 + sp * 60 * z * (1 + hash(i, 1));
        const x0 = r.C0[0] + Math.cos(a) * d0, y0 = r.C0[1] + Math.sin(a) * d0 * 1.3; s.setAttribute('d', `M${px(x0)},${px(y0)} L${px(x0 + Math.cos(a) * L)},${px(y0 + Math.sin(a) * L * 1.3)}`); const yy = y0, inTxt = (yy > 330 && yy < 480) || (yy > 1230 && yy < 1720); s.setAttribute('opacity', px(clamp(z * 2) * (inTxt ? .22 : .9))); });
      const sh = sp > 1.5 ? 6 : 2; r.sl.box.style.transform = `translate(${px(70 + Math.sin(lt * 61) * sh)}px,${px(760 + Math.cos(lt * 53) * sh)}px) rotate(${px(-6 + Math.sin(lt * 37) * .8)}deg) scale(${px(.95 + .05 * prog(lt, T.tv, .6))},${px(.95 - .03 * prog(lt, T.tv, .6))})`;
      sleighTick(r.sl, lt, { action: 'stand', mood: lt > T.tv ? 'shock' : 'ok', speed: 1.6, hatW: -10 - 18 * prog(lt, T.tv, .5) + Math.sin(lt * 40) * 3 * prog(lt, T.tv, .5) });
      const v = 410 * bk(prog(lt, T.tv, .9), 1.4) + settle(lt, T.tv + .9, 12, 14, 4), a = Math.PI * (1 - clamp(v, 0, 500) / 500);
      r.gauge.querySelector('.nd').setAttribute('transform', `translate(380 340) rotate(${px(90 - a * 180 / Math.PI)})`); r.gauge.querySelector('.ga').setAttribute('stroke-dasharray', `${px(100 * clamp(v, 0, 500) / 500)} 100`);
      r.rd.textContent = '≈ ' + Math.round(Math.max(0, v) / 10) * 10 + ' km/s';
      const bu = prog(lt, T.tv + .7, .7); ['rg1', 'rg2'].forEach((c, i) => { const e = r.ring.querySelector('.' + c), uu = clamp(bu - i * .12); e.setAttribute('rx', px(40 + 900 * eo(uu))); e.setAttribute('ry', px(30 + 520 * eo(uu))); e.setAttribute('opacity', bu > 0 && uu < 1 ? px(1 - uu) : 0); }); r.fl.style.opacity = px(.45 * clamp(1 - Math.abs(lt - T.tv - .72) / .18)); },
    sfx: (T, d) => [['wind:' + d.toFixed(2), 0], ['whistle', T.tv - .5], ['boom', T.tv + .7], ['bells:' + Math.min(1.5, d).toFixed(2), 0]]
  });

  // =============================================================================================
  // CALOR: el trineu s'encén pel fregament (rosa → crema → blanc), ona de xoc al davant, cua de plasma, barba que fumeja;
  // a dalt, la comparació: cápsula «2.760 °C» vs trineu «¡mucho más!»
  S.calor = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { el.style.background = `radial-gradient(1000px 1300px at 50% 55%,#2433C4,#070B45 72%)`;
      const st = E('div', 'position:absolute;inset:0'); st.innerHTML = svg(W, H, [...Array(40)].map((_, i) => `<path class="sk" stroke="#fff" stroke-width="${px(3 + hash(i, 3) * 4)}" stroke-linecap="round" opacity=".5"/>`).join('')); el.appendChild(st);
      const fx = E('div', 'position:absolute;inset:0;pointer-events:none'); fx.innerHTML = svg(W, H, `<defs><radialGradient id="cgl"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".35" stop-color="${P.cream}" stop-opacity=".7"/><stop offset=".7" stop-color="${RED}" stop-opacity=".35"/><stop offset="1" stop-color="${RED}" stop-opacity="0"/></radialGradient></defs>
        <ellipse class="aura" cx="560" cy="1090" rx="520" ry="300" fill="url(#cgl)" opacity="0"/>
        <radialGradient id="cfb"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="${P.cream}"/><stop offset=".68" stop-color="${RED}"/><stop offset="1" stop-color="${RED}" stop-opacity="0"/></radialGradient>
        <g class="tail">${[...Array(18)].map((_, i) => `<circle class="fl" fill="url(#cfb)"/>`).join('')}</g>
        <path class="shock0" d="" fill="none" stroke="${RED}" stroke-width="32" stroke-linecap="round" opacity="0"/><path class="shock" d="" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity="0"/><path class="shock2" d="" fill="none" stroke="${P.cream}" stroke-width="10" stroke-linecap="round" opacity="0"/>`); el.appendChild(fx);
      const sl = sleigh(el, 1); const tint = E('div', 'position:absolute;inset:0;pointer-events:none;mix-blend-mode:screen;opacity:0;background:radial-gradient(520px 340px at 52% 58%,rgba(255,59,107,.55),rgba(255,59,107,0))'); el.appendChild(tint);
      const cmp = blk(el, 940, 230, [490, 230, .9], [155, 402, .82], `<div style="position:absolute;left:0;top:0;width:440px;height:230px;border-radius:36px;background:${INK};border:5px solid rgba(211,218,255,.4)"></div>
        <svg style="position:absolute;left:24px;top:40px" width="130" height="150" viewBox="0 0 130 150"><ellipse cx="66" cy="132" rx="62" ry="16" fill="${P.cream}" opacity=".7"/><path d="M30,20 H100 L124,128 H6Z" fill="#D3DAFF"/><path d="M6,128 H124 C118,144 12,144 6,128Z" fill="${RED}"/><circle cx="65" cy="70" r="14" fill="#0A0F5C"/></svg>
        <div style="position:absolute;left:160px;top:34px;color:${P.soft};font-size:40px;font-weight:800">Cápsula</div><div style="position:absolute;left:160px;top:92px;color:${P.yellow};font-size:92px;line-height:1;${FD}">2.760 °C</div>
        <div class="tr" style="position:absolute;left:470px;top:0;width:470px;height:230px;border-radius:36px;background:${RED};border:5px solid #fff;box-sizing:border-box"></div>
        <div class="tr" style="position:absolute;left:500px;top:30px;color:#fff;font-size:42px;font-weight:800">Trineo de Tito</div><div class="tr" style="position:absolute;left:500px;top:88px;color:#fff;font-size:84px;line-height:1;${FD}">¡mucho más!</div>`);
      const bub = bubble(el, sc.bub || '¡Mi barba!', 560, 690, 62);
      return { st, fx, sl, tint, cmp, bub }; },
    plan: d => { const b = beatsOf(sc, d); return { th: clamp(B({ b }, 1, d * .35) - .3, .6, d - 2.2) }; },
    build: (tl, T, d, r) => { const trs = r.cmp.querySelectorAll('.tr'); tl.fromTo(r.cmp, { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: .35, ease: 'back.out(2)' }, T.th + .2); tl.set(trs, { opacity: 0 }, 0).fromTo(trs, { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, duration: .3, ease: 'back.out(2.6)' }, T.th + .9);
      tl.fromTo(r.bub, { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .35, ease: 'back.out(2.8)' }, T.th + 1.4); },
    tick: (lt, d, T, r) => { const h = eio(prog(lt, T.th - .4, 1.4)), fl = .85 + .15 * Math.sin(lt * 31) * Math.sin(lt * 17);
      r.st.querySelectorAll('.sk').forEach((s, i) => { const y = 380 + hash(i, 2) * 1200, x = 1180 - ((hash(i, 5) * 1400 + lt * (1600 + 900 * hash(i, 1))) % 1500), L = 120 + 220 * hash(i, 7); s.setAttribute('d', `M${px(x)},${px(y)} l${px(L)},${px(-L * .18)}`); });
      const X = 110, Y = 900; r.sl.box.style.transform = `translate(${px(X + Math.sin(lt * 47) * 3 * h)}px,${px(Y + Math.cos(lt * 41) * 3 * h)}px) rotate(-8deg) scale(.9)`;
      sleighTick(r.sl, lt, { action: 'fan', mood: 'tired', f: .7 * h, speed: 1.6, hatW: -14, smoke: h > .5 });
      const bm = r.sl.box.querySelector('.body2 .bm'); if (bm) bm.setAttribute('fill', `rgb(255,${Math.round(lerp(59, 196, h * fl))},${Math.round(lerp(107, 170, h * fl))})`);
      const q = s => r.fx.querySelector(s); q('.aura').setAttribute('opacity', px(h * .85 * fl)); r.tint.style.opacity = px(h * .7 * fl);
      const sx = 900, sy = 1060; const shk = `M${sx - 40},${sy - 300} C${sx + 120},${sy - 200} ${sx + 140},${sy + 40} ${sx - 20},${sy + 220}`; q('.shock').setAttribute('d', shk); q('.shock').setAttribute('opacity', px(h * fl)); q('.shock0').setAttribute('d', shk); q('.shock0').setAttribute('opacity', px(h * .9 * fl)); q('.shock2').setAttribute('d', `M${sx - 90},${sy - 330} C${sx + 80},${sy - 220} ${sx + 100},${sy + 60} ${sx - 70},${sy + 250}`); q('.shock2').setAttribute('opacity', px(h * .6));
      q('.tail').querySelectorAll('.fl').forEach((f, i) => { const u = ((lt * 2.2 + i / 18) % 1), x = 230 - u * 380, y = 1110 + (hash(i, 3) - .5) * 160 * (1 - u * .3) + Math.sin(lt * 9 + i) * 16, s = (1 - u * .7) * (48 + 52 * hash(i, 8)) * h;
        f.setAttribute('cx', px(x)); f.setAttribute('cy', px(y)); f.setAttribute('r', px(s)); f.setAttribute('opacity', px(.95 * (1 - u) * h)); });
      r.bub.style.left = '590px'; r.bub.style.top = px(700 + Math.sin(lt * 3) * 6) + 'px'; },
    sfx: (T, d) => [['fire:' + Math.max(.5, d - T.th + .4).toFixed(2), T.th - .4], ['wind:' + d.toFixed(2), 0], ['whoosh', T.th], ['pop', T.th + .9], ['pop', T.th + 1.4]]
  });

  // =============================================================================================
  // FRENAZO: el trineu arriba disparat a una xemeneia i frena en sec (aixafar/estirar, espurnes, neu), el Tito surt endavant;
  // a dalt, el medidor de G («1 G = tu peso»): la marca de 9 G (piloto de combate) i l'agulla que surt del medidor → «¡Millones de G!»
  S.frenazo = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { const g = sky(el, W, H, null); const back = snowLayer(el, W, H, 30, 1);
      const roof = E('div', 'position:absolute;inset:0'); roof.innerHTML = svg(W, H, `<path d="M-40,1470 L1120,1330 V1920 H-40Z" fill="#1724B0"/>${[...Array(9)].map((_, i) => `<path d="M-40,${1530 + i * 60 - 0} L1120,${1390 + i * 60}" stroke="#0C1170" stroke-width="6"/>`).join('')}<path d="M-40,1462 L1120,1322" stroke="${FUR}" stroke-width="34" stroke-linecap="round"/>
        <g transform="translate(880 1040)"><rect x="0" y="0" width="190" height="300" fill="#C81E4F"/>${[...Array(7)].map((_, i) => `<path d="M0,${20 + i * 40} H190" stroke="#8E1236" stroke-width="5"/>${[0, 1, 2].map(j => `<path d="M${(i % 2 ? 30 : 60) + j * 60},${20 + i * 40} v40" stroke="#8E1236" stroke-width="5"/>`).join('')}`).join('')}<rect x="-18" y="-30" width="226" height="44" rx="10" fill="${FUR}"/><path d="M-10,-30 c20,-26 50,-26 70,-4 c20,-22 60,-22 80,0 c20,-18 50,-14 60,4" fill="${FUR}"/></g>
        <g class="skid" opacity="0"><path d="M-40,1462 L560,1392" stroke="#D3DAFF" stroke-width="14" stroke-dasharray="40 24" opacity=".8"/><path d="M-40,1478 L560,1408" stroke="#fff" stroke-width="6" opacity=".6"/></g>`); el.appendChild(roof);
      const sparks = E('div', 'position:absolute;inset:0;pointer-events:none'); sparks.innerHTML = svg(W, H, [...Array(22)].map((_, i) => `<path class="sp" stroke="${i % 2 ? P.cream : '#fff'}" stroke-width="7" stroke-linecap="round"/>`).join('') + [...Array(14)].map(() => `<circle class="sn" r="18" fill="#fff"/>`).join(''));
      const sl = sleigh(el, 1); el.appendChild(sparks);
      const mt = blk(el, 960, 300, [480, 230, .9], [60, 392, 1], `<div style="position:absolute;left:0;top:0;width:960px;height:300px;border-radius:40px;background:rgba(6,10,61,.88);border:5px solid rgba(211,218,255,.35)"></div>
        <div style="position:absolute;left:40px;top:26px;color:#fff;font-size:46px;font-weight:800">Fuerza G</div><div style="position:absolute;right:40px;top:30px;padding:6px 20px 10px;border-radius:999px;background:#fff;color:${INK};font-size:38px;font-weight:800">1 G = tu peso</div>
        <div style="position:absolute;left:40px;top:120px;width:880px;height:56px;border-radius:28px;background:linear-gradient(90deg,${P.cyan},${P.yellow} 55%,${P.pink})"></div><div class="bar" style="position:absolute;left:40px;top:120px;width:880px;height:56px;border-radius:28px;background:rgba(6,10,61,.75);transform-origin:100% 50%"></div>
        <div class="pil" style="position:absolute;left:300px;top:96px;width:0;height:104px;border-left:6px dashed #fff"></div><div class="pil" style="position:absolute;left:150px;top:206px;padding:6px 18px 10px;border-radius:999px;background:#fff;color:${INK};font-size:38px;font-weight:800;white-space:nowrap">Piloto de combate: 9 G</div>
        <div class="arw" style="position:absolute;left:0;top:96px;width:0;height:0;border-left:30px solid transparent;border-right:30px solid transparent;border-top:44px solid #fff"></div>`);
      const big = bigTxt(el, '¡Millones de G!', 712, 112, P.yellow); big.style.opacity = 0; const fl = E('div', 'position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none'); el.appendChild(fl);
      return { g, back, roof, sparks, sl, mt, big, fl, el }; },
    plan: d => { const b = beatsOf(sc, d); const ts = clamp(B({ b }, 0, 0) + .9, .7, 1.4), tg = clamp(B({ b }, 1, ts + 1) - .1, ts + .4, d - 2), tp = clamp(B({ b }, 2, tg + 1.3) - .1, tg + .8, d - .8); return { ts, tg, tp }; },
    build: (tl, T, d, r) => { const pil = r.mt.querySelectorAll('.pil'); tl.set(pil, { opacity: 0 }, 0).fromTo(pil, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .3, ease: 'back.out(2)' }, T.tp);
      tl.fromTo(r.mt, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: .3 }, T.ts - .2).fromTo(r.big, { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: .26, ease: 'power3.in' }, T.tg + .35); },
    tick: (lt, d, T, r) => { twinkle(r.g, lt); snowTick(r.back, lt, 1);
      const a = prog(lt, 0, T.ts), x = lerp(-900, 150, eo(a) * .2 + a * .8), stop = lt >= T.ts, sq = stop ? settle(lt, T.ts, .22, 16, 5) : 0;
      r.sl.box.style.transformOrigin = '700px 400px'; r.sl.box.style.transform = `translate(${px(x)}px,${px(1086 + (stop ? 0 : Math.sin(lt * 9) * 6))}px) rotate(${px(-7 + (stop ? -6 * Math.exp(-(lt - T.ts) * 5) : 0))}deg) scale(${px(.86 * (1 + sq))},${px(.86 * (1 - sq))})`; r.fl.style.opacity = stop ? px(.55 * clamp(1 - (lt - T.ts) / .25)) : 0;
      const kk = stop ? 14 * Math.exp(-(lt - T.ts) * 6) : 0; r.roof.style.transform = r.back.style.transform = `translate(${px(Math.sin(lt * 70) * kk)}px,${px(Math.cos(lt * 63) * kk)}px)`;
      sleighTick(r.sl, lt, { action: 'stand', mood: stop ? 'shock' : 'ok', speed: stop ? .15 : 1.4, hatW: stop ? 26 * Math.exp(-(lt - T.ts) * 3) : -12 });
      const tb = r.sl.box.querySelector('svg.titoB'); if (tb) tb.style.transform = stop ? `translate(${px(70 * Math.exp(-(lt - T.ts) * 4))}px,0) rotate(${px(16 * Math.exp(-(lt - T.ts) * 4))}deg)` : ''; tb.style.transformOrigin = '50% 70%';
      r.roof.querySelector('.skid').setAttribute('opacity', stop ? .9 : px(clamp((a - .6) * 3)));
      r.sparks.querySelectorAll('.sp').forEach((s, i) => { const age = lt - T.ts + .25 - (i % 5) * .03, u = clamp(age / .6), ang = -Math.PI * (.15 + .7 * hash(i, 2)), L = 30 + 60 * hash(i, 4), d0 = 40 + 320 * u * (.6 + .6 * hash(i, 5));
        const x0 = 560 + Math.cos(ang) * d0, y0 = 1405 + Math.sin(ang) * d0 + u * u * 200; s.setAttribute('d', `M${px(x0)},${px(y0)} l${px(Math.cos(ang) * L)},${px(Math.sin(ang) * L)}`); s.setAttribute('opacity', age > 0 && u < 1 ? px(1 - u) : 0); });
      r.sparks.querySelectorAll('.sn').forEach((s, i) => { const age = lt - T.ts, u = clamp(age / .9), ang = -Math.PI * (.05 + .9 * hash(i, 7)), d0 = 60 + 380 * eo(u) * (.5 + .5 * hash(i, 8));
        s.setAttribute('cx', px(600 + Math.cos(ang) * d0)); s.setAttribute('cy', px(1395 + Math.sin(ang) * d0 * .7 + u * u * 160)); s.setAttribute('r', px(10 + 20 * hash(i, 9))); s.setAttribute('opacity', age > 0 && u < 1 ? px(.9 * (1 - u)) : 0); });
      // medidor de G: abans del frenazo, 1 G; a «Millones de G» l'agulla passa del final i el medidor tremola
      const gU = lt < T.tg ? .04 : clamp(bk(prog(lt, T.tg, .45), 1.2) * 1.12), xa = 40 + 880 * Math.min(gU, 1.06);
      r.mt.querySelector('.bar').style.transform = `scaleX(${px(1 - clamp(gU))})`; r.mt.querySelector('.arw').style.left = px(xa - 30) + 'px';
      const sh = lt > T.tg + .4 ? 4 : 0; r.mt.style.transform = `translate(${px(Math.sin(lt * 60) * sh)}px,${px(Math.cos(lt * 50) * sh)}px)`; },
    sfx: (T, d) => [['whoosh', Math.max(0, T.ts - .45)], ['screech', T.ts - .1], ['boom', T.ts], ['rise', T.tg - .1], ['stamp', T.tg + .6], ['pop', T.tp], ['bells:' + T.ts.toFixed(2), 0]]
  });

  // =============================================================================================
  // GALLETA: el Tito aixafat com una galeta a la teulada (cartoon, amb estrelles que giren), al costat d'una galeta de gingebre igual;
  // al final fa «boing» i torna a la seva forma (aixafar → estirar → assentar)
  S.galleta = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { const g = sky(el, W, H, [880, 520, 70]); const back = snowLayer(el, W, H, 30, 1);
      const roof = E('div', 'position:absolute;inset:0'); roof.innerHTML = svg(W, H, `<path d="M-40,1236 H1120 V1920 H-40Z" fill="${RED2}"/><path d="M-40,1230 H1120" stroke="${FUR}" stroke-width="40"/><path d="M-40,1266 H1120" stroke="#E6F4FF" stroke-width="14" opacity=".6"/>`);
      const plaf = blk(el, 520, 300, [700, 200, .8], [150, 470, 1], svg(520, 300, `<path d="M260,10 L300,90 L390,40 L370,130 L500,120 L410,190 L480,270 L360,240 L320,300 L260,230 L190,295 L170,220 L40,260 L110,180 L20,110 L150,120 L130,30 L220,90Z" fill="${P.pink}" stroke="#fff" stroke-width="10" stroke-linejoin="round"/><text x="260" y="190" text-anchor="middle" style="${FD}" font-size="104" fill="#fff">¡Plaf!</text>`)); el.appendChild(roof);
      const ck = blk(el, 380, 520, [1300, 330, .9], [712, 814, .8], svg(380, 520, `<path d="M190,20 C250,20 280,64 280,112 C280,150 262,170 246,182 L352,218 C384,230 380,284 344,282 L268,272 L300,470 C306,508 256,520 240,484 L190,372 L140,484 C124,520 74,508 80,470 L112,272 L36,282 C0,284 -4,230 28,218 L134,182 C118,170 100,150 100,112 C100,64 130,20 190,20Z" fill="#C47A3D" stroke="#9A5A26" stroke-width="8"/>
        <circle cx="160" cy="106" r="12" fill="#3B220F"/><circle cx="220" cy="106" r="12" fill="#3B220F"/><path d="M152,140 C170,160 210,160 228,140" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>${[230, 280, 330].map(y => `<circle cx="190" cy="${y}" r="13" fill="${RED}"/>`).join('')}
        <path d="M44,236 c12,-10 24,10 36,0 M300,236 c12,-10 24,10 36,0 M98,456 c12,-10 24,10 36,0 M246,456 c12,-10 24,10 36,0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>`));
      const tHold = E('div', 'position:absolute;left:190px;top:394px;width:380px;height:912px;transform-origin:190px 836px'); tHold.innerHTML = SantaB.svg(380); el.appendChild(tHold);
      const stars = E('div', 'position:absolute;inset:0;pointer-events:none'); stars.innerHTML = svg(W, H, [...Array(5)].map((_, i) => `<g class="ds">${spark('', 42, i % 2 ? P.cream : '#fff')}</g>`).join('')); el.appendChild(stars);
      const l1 = pill(el, 'Tito', 1306, 46, 'left:100px;right:auto;width:420px'), l2 = pill(el, 'Galleta de jengibre', 1306, 42, 'left:auto;right:60px;width:500px');
      const bub = sc.bub ? bubble(el, sc.bub, 540, 470, 58) : null;
      return { g, back, ck, tHold, stars, l1, l2, plaf, bub, tb: tHold.querySelector('svg.titoB') }; },
    plan: d => ({ tb: Math.max(1.4, d - (sc.bub ? 2.6 : 1.2)) }),
    build: (tl, T, d, r) => { tl.fromTo(r.ck, { opacity: 0, y: -80, rotation: -12 }, { opacity: 1, y: 0, rotation: 0, duration: .45, ease: 'back.out(2.2)' }, .15).fromTo([r.l1, r.l2], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .3, stagger: .15 }, .55)
      .fromTo(r.plaf, { opacity: 0, scale: .3, rotation: -12, transformOrigin: '260px 150px' }, { opacity: 1, scale: 1, rotation: -4, duration: .3, ease: 'back.out(3)' }, .02).to(r.plaf, { opacity: 0, scale: .7, duration: .2 }, T.tb - .1);
      if (r.bub) tl.fromTo(r.bub, { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .35, ease: 'back.out(2.8)' }, T.tb + .35); },
    tick: (lt, d, T, r) => { twinkle(r.g, lt); snowTick(r.back, lt, 1);
      // aixafat (amb un petit rebot a l'entrada), i a T.tb: boing (preparació, estirar, assentar)
      const land = settle(lt, 0, .12, 14, 6), pre = prog(lt, T.tb - .25, .25), up = prog(lt, T.tb, .5);
      let sy = .26 + land - .06 * pre, sx = 1.6 - land * 1.1 + .08 * pre; if (lt >= T.tb) { const s = bk(up, 2.6); sy = lerp(.2, 1, s) + settle(lt, T.tb + .5, .1, 18, 6); sx = lerp(1.68, 1, s) - settle(lt, T.tb + .5, .06, 18, 6); }
      r.tHold.style.transform = `scale(${px(sx)},${px(sy)})`;
      SantaB.render(r.tb, lt, { action: lt >= T.tb + .3 ? 'wave' : 'stand', mood: lt >= T.tb + .3 ? 'happy' : 'sleep', f: 0, hatW: 10 }); const zz = r.tb.querySelector('.zzz'); if (zz) zz.setAttribute('opacity', 0);
      const flat = lt < T.tb; r.stars.querySelectorAll('.ds').forEach((s, i) => { const a = lt * 3 + i * Math.PI * 2 / 5; s.setAttribute('transform', `translate(${px(380 + Math.cos(a) * 220)} ${px(926 + Math.sin(a) * 50)}) scale(${px(.8 + .3 * Math.sin(lt * 5 + i))})`); s.setAttribute('opacity', flat ? .95 : 0); }); },
    sfx: (T, d) => [['boom', .02], ['tick', .4], ['tick', .9], ['boing', T.tb], ['shimmer', T.tb + .3]]
  });

  // =============================================================================================
  // VEREDICTO DE NADAL: garlanda de llums, targeta amb la pregunta i segell «Imposible»; «…sin magia» amb una vareta i purpurina
  S.veredicto_navidad = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { const g = sky(el, W, H, null); const back = snowLayer(el, W, H, 40, 1);
      const lights = E('div', 'position:absolute;inset:0'); lights.innerHTML = svg(W, H, `<path d="M-20,410 Q270,500 540,420 T1100,410" stroke="#0A0F5C" stroke-width="6" fill="none"/>${[...Array(11)].map((_, i) => { const t = i / 10, x = -20 + t * 1120, y = 410 + Math.sin(t * Math.PI * 2) * -10 + (i % 2 ? 46 : 40); return `<g transform="translate(${px(x)} ${px(y + 10)})"><rect x="-8" y="-14" width="16" height="16" fill="#3A49C8"/><ellipse class="bl" data-i="${i}" cx="0" cy="18" rx="16" ry="24" fill="${[RED, P.cyan, P.cream][i % 3]}"/></g>`; }).join('')}`); el.appendChild(lights);
      const card = E('div', `position:absolute;left:90px;top:560px;width:900px;box-sizing:border-box;padding:44px 50px 50px;border-radius:40px;background:#fff;color:${INK};box-shadow:14px 14px 0 rgba(7,11,69,.5);font-size:68px;line-height:1.08;${FD};text-align:center`, '¿Papá Noel puede repartirlo todo en una noche?'); el.appendChild(card);
      const st = E('div', 'position:absolute;left:0;right:0;top:1010px;text-align:center'); st.innerHTML = `<span style="display:inline-block;padding:10px 54px 22px;border:16px solid ${P.pink};border-radius:36px;color:${P.pink};font-size:140px;${FD};background:rgba(12,17,112,.88);transform:rotate(-7deg)">Imposible</span>`; el.appendChild(st);
      const note = E('div', `position:absolute;left:90px;right:90px;top:1290px;text-align:center;color:#fff;font-size:92px;line-height:1.1;${FD};${SHD}`, '…sin magia'); el.appendChild(note);
      const wand = E('div', 'position:absolute;inset:0;pointer-events:none'); wand.innerHTML = svg(W, H, `<g class="wd"><path d="M0,0 L170,-120" stroke="#fff" stroke-width="14" stroke-linecap="round"/><path d="M0,0 L40,-28" stroke="${INK}" stroke-width="16" stroke-linecap="round"/>${spark('', 40, P.cream).replace('<path', '<path transform="translate(180 -128)"')}</g>` + [...Array(14)].map((_, i) => `<g class="wg">${spark('', 12 + hash(i, 2) * 10, [FUR, P.cream, P.cyan][i % 3])}</g>`).join('')); el.appendChild(wand);
      return { g, back, lights, card, st, note, wand }; },
    plan: d => ({ ts: Math.min(1.0, d * .35), tn: Math.min(1.7, d * .6) }),
    build: (tl, T, d, r) => { tl.fromTo(r.card, { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: .4, ease: 'back.out(2)' }, .02).fromTo(r.st, { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .28, ease: 'power3.in' }, T.ts)
      .fromTo(r.note, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .35, ease: 'back.out(2)' }, T.tn); },
    tick: (lt, d, T, r) => { twinkle(r.g, lt); snowTick(r.back, lt, 1); r.lights.querySelectorAll('.bl').forEach(b => { const i = +b.dataset.i; b.setAttribute('opacity', (Math.floor(lt * 4) + i) % 3 === 0 ? 1 : .55); });
      const wu = prog(lt, T.tn - .1, .5), wx = lerp(1200, 760, eo(wu)), wy = 1380 + Math.sin(lt * 6) * 10; r.wand.querySelector('.wd').setAttribute('transform', `translate(${px(wx)} ${px(wy)}) rotate(${px(-10 + Math.sin(lt * 7) * 8)})`);
      r.wand.querySelectorAll('.wg').forEach((p, i) => { const u = ((lt * 1.2 + i / 14) % 1), x = wx + 180 - u * 260 + Math.sin(i * 3) * 60, y = wy - 128 + u * 160 - Math.cos(i * 2) * 40; p.setAttribute('transform', `translate(${px(x)} ${px(y)}) rotate(${px(u * 180)}) scale(${px(1 - u)})`); p.setAttribute('opacity', wu > .5 ? px(1 - u) : 0); }); },
    sfx: (T, d) => [['stamp', T.ts + .25], ['shimmer', T.tn], ['jingle', T.tn + .1]]
  });
})();
