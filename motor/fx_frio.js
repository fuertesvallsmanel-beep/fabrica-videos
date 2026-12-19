// Cuerpo al Límite — escenes del 004 (hipotèrmia), 5/12/2026. Totes en DOBLE FORMAT: horitzontal (1920×1080) i
// vertical natiu per als Shorts (1080×1920, o.vnative = true → van a #vstage). En vertical: res a y < 380 (ganxo) ni a y > 1530 (subtítols).
// Generals i reutilitzables: rotulo (salt endavant), quiz (pregunta amb compte enrere / resposta / votació), veredicto i quote en vertical.
// Llocs (situacion): nieve (muntanya de nit, tenda del laboratori) i hielo (tanc de gel del laboratori).
(function () {
  const M = window.Motor, S = M.S, { E, eo, eio, prog, back, lerp, clamp, C, lab } = M.h;
  const P = { pink: '#FF3B6B', cyan: '#3EF0FF', yellow: '#FFD60A', soft: '#D3DAFF', ink: '#0A1A8C', deep: '#0C1170', mid: '#2433C4', blue: '#7FB2FF', ice: '#E6F4FF', ice2: '#BFE9FF', lilac: '#B79CFF', cream: '#FFE9A8', white: '#FFFFFF' };
  const FD = "font-family:'Brico',sans-serif;font-weight:800;font-stretch:76%;letter-spacing:-1px", SHD = `text-shadow:8px 8px 0 ${P.ink}`;
  const VERT = () => !!(window.VIDEO && window.VIDEO.vertical), px = n => (+n).toFixed(1);
  const hash = (a, b) => { const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x); };
  const SK = '#EBAA80', INK = '#0B0F4A';
  let uid = 0;
  // ---------- titulars sincronitzats amb les frases (mateix estil que fx.js) ----------
  function beatsOf(sc, d) { const b = (sc._beats || []).filter(x => x < d - .6).slice(); if (!b.length || b[0] > .3) b.unshift(0); return b; }
  function headTimes(sc, n, d) { const b = beatsOf(sc, d); if (sc.at && sc.at.length >= n) return sc.at.slice(0, n);
    return [...Array(n)].map((_, i) => { if (i < b.length) return b[i]; const last = b[b.length - 1] || 0; return last + (d - last) * ((i - b.length + 1) / (n - b.length + 1)); }); }
  function hHTML(txt, c) { const t = txt.replace(/\*([^*]+)\*/g, (m, g) => '\u0001' + g.replace(/ /g, '\u0002') + '\u0001');
    return t.split(/\s+/).filter(Boolean).map(w => `<span class="w" style="display:inline-block;margin-right:.22em;color:#fff">${w.replace(/\u0001([^\u0001]*)\u0001/g, (m, g) => `<span style="color:${c}">${g.replace(/\u0002/g, ' ')}</span>`)}</span>`).join(''); }
  // H/V = [x, y, ample, mida, alineació]
  function heads(el, list, H, V, cols) { const [x, y, w, fs, al] = VERT() ? V : H;
    const hd = E('div', `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${fs * 2.4}px;text-align:${al || 'left'}`);
    (list || []).forEach((h, i) => { const d = E('div', `position:absolute;left:0;right:0;top:0;font-size:${fs}px;line-height:1.04;${FD};${SHD}`); d.innerHTML = hHTML(h, cols[i % cols.length]); d.className = 'h' + i; hd.appendChild(d); });
    el.appendChild(hd); return hd; }
  function headsTL(tl, hd, n, T) { for (let i = 0; i < n; i++) { const ws = hd.querySelectorAll('.h' + i + ' .w');
    tl.set(ws, { opacity: 0 }, 0).fromTo(ws, { opacity: 0, y: 60, rotation: 5 }, { opacity: 1, y: 0, rotation: 0, duration: .42, stagger: .06, ease: 'back.out(2.2)' }, T[i]);
    if (i + 1 < n) tl.to(ws, { opacity: 0, y: -36, duration: .2, stagger: .025, ease: 'power2.in' }, T[i + 1] - .22); } }
  // bloc posicionat: mateix dibuix, posició i escala pròpies en horitzontal (H) i vertical (V) = [x, y, escala]
  function blk(el, w, h, H, V, html) { const [x, y, s] = VERT() ? V : H; const o = E('div', `position:absolute;left:0;top:0;width:${w}px;height:${h}px;transform-origin:0 0;transform:translate(${x}px,${y}px) scale(${s})`), d = E('div', `position:absolute;left:0;top:0;width:${w}px;height:${h}px`); if (html != null) d.innerHTML = html; o.appendChild(d); el.appendChild(o); d.outer = o; return d; }
  const svg = (w, h, inner, extra = '') => `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" style="position:absolute;left:0;top:0;overflow:visible" ${extra}>${inner}</svg>`;
  // fàbrica GSAP (com mk de fx.js): opts.dom(el, W, H) → refs; opts.plan(d) → T; opts.build(tl, T, d, r); opts.tick(lt, d, T, r); opts.sfx(T, d)
  function mk2(sc, opts) {
    const el = E('div', 'position:absolute;inset:0;overflow:hidden'), V = VERT(), W = V ? 1080 : 1920, H = V ? 1920 : 1080;
    const r = opts.dom(el, W, H, V) || {}; const o = { el, sfx: [], vnative: true }; let tl = null, T = null;
    o.plan = d => { T = opts.plan ? opts.plan(d) : {}; o.sfx = opts.sfx ? opts.sfx(T, d) : []; };
    o.render = (lt, d) => { if (!T) o.plan(d); if (!tl) { tl = gsap.timeline({ paused: true }); opts.build(tl, T, d, r); } tl.time(lt, false); if (opts.tick) opts.tick(lt, d, T, r); };
    return o; }
  const grid = (W, H) => `<div style="position:absolute;inset:-80px;background-image:linear-gradient(rgba(150,168,255,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(150,168,255,.05) 2px,transparent 2px);background-size:60px 60px"></div>`;
  window.FRIO = { P, FD, SHD, VERT, px, hash, beatsOf, headTimes, heads, headsTL, blk, svg, mk2, grid };

  // =============================================================================================
  // ROTULO: salt endavant → rètol a pantalla completa («Una hora antes…») amb rellotge que rebobina.  { text }
  S.rotulo = (sc) => mk2(sc, {
    dom: (el, W, H, V) => { el.style.background = `radial-gradient(${W}px ${H}px at 50% 50%,#1724B0,#070B45)`;
      el.innerHTML += [...Array(9)].map((_, i) => `<div class="ln" style="position:absolute;left:0;right:0;top:${(i + .5) * H / 9}px;height:3px;background:rgba(211,218,255,.08)"></div>`).join('');
      const c = blk(el, 300, 300, [W / 2 - 150, 210, 1], [W / 2 - 150, 560, 1.1], svg(300, 300, `<circle cx="150" cy="150" r="130" fill="${P.deep}" stroke="#fff" stroke-width="14"/>${[...Array(12)].map((_, i) => `<path d="M150,32 v22" stroke="${P.soft}" stroke-width="8" stroke-linecap="round" transform="rotate(${i * 30} 150 150)"/>`).join('')}<path class="hm" d="M150,150 V86" stroke="#fff" stroke-width="14" stroke-linecap="round"/><path class="hh" d="M150,150 V48" stroke="${P.yellow}" stroke-width="9" stroke-linecap="round"/><circle cx="150" cy="150" r="12" fill="#fff"/><path d="M60,268 l-36,-22 l36,-22Z M108,268 l-36,-22 l36,-22Z" fill="${P.yellow}" transform="translate(-30 30)"/>`));
      const t = E('div', `position:absolute;left:0;right:0;top:${V ? 960 : 560}px;text-align:center;color:#fff;font-size:${V ? 120 : 132}px;line-height:1;${FD};${SHD}`, sc.text || 'Una hora antes…'); el.appendChild(t); return { c, t }; },
    build: (tl, T, d, r) => { tl.fromTo(r.t, { scale: .7, opacity: 0 }, { scale: 1, opacity: 1, duration: .35, ease: 'back.out(2.4)' }, .05).fromTo(r.c, { opacity: 0 }, { opacity: 1, duration: .2 }, 0); },
    tick: (lt, d, T, r) => { const a = -lt * 900; r.c.querySelector('.hh').setAttribute('transform', `rotate(${px(a)} 150 150)`); r.c.querySelector('.hm').setAttribute('transform', `rotate(${px(a / 12)} 150 150)`); },
    sfx: () => [['tick', .05], ['tick', .2], ['tick', .35], ['tick', .5]]
  });

  // =============================================================================================
  // QUIZ «¿Tú qué crees?»: pregunta + 2–3 opcions; durant el silenci final (wait) compte enrere 3-2-1; fase respuesta = la
  // correcta s'encén (groc) amb segell; fase vota = sense resposta, «Vota en los comentarios».
  // { q, opts:[…], ok: índex, fase: pregunta|respuesta|vota, icon: agua|termo|tito }
  const ICON = {
    agua: (k) => `<path d="M0,-58 C26,-20 40,4 40,22 A40,40 0 0 1 -40,22 C-40,4 -26,-20 0,-58Z" fill="${P.ice2}"/><path d="M-18,20 A20,20 0 0 0 4,40" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>${k ? `<g transform="translate(34 -40) scale(.42)"><circle r="40" fill="${P.deep}" stroke="#fff" stroke-width="8"/><path d="M0,0 V-26 M0,0 L${k === 1 ? 14 : 22},${k === 1 ? 6 : 12}" stroke="#fff" stroke-width="8" stroke-linecap="round"/></g>` : ''}`,
    termo: (k) => `<rect x="-14" y="-62" width="28" height="92" rx="14" fill="${P.deep}" stroke="#fff" stroke-width="6"/><circle cy="40" r="24" fill="${P.blue}" stroke="#fff" stroke-width="6"/><rect x="-6" y="${-20 + k * 16}" width="12" height="${60 - k * 16}" rx="6" fill="${P.blue}"/>`,
    vm: (k) => k ? `<circle r="52" fill="${P.pink}"/><path d="M-22,-22 L22,22 M22,-22 L-22,22" stroke="#fff" stroke-width="14" stroke-linecap="round"/>` : `<circle r="52" fill="${P.cyan}"/><path d="M-24,2 L-6,20 L26,-18" stroke="${P.ink}" stroke-width="14" fill="none" stroke-linecap="round"/>`,
    tito: (k) => [`<circle r="44" fill="${P.yellow}" opacity=".9"/>${[...Array(8)].map((_, i) => `<path d="M0,-58 v-14" stroke="${P.yellow}" stroke-width="8" stroke-linecap="round" transform="rotate(${i * 45})"/>`).join('')}`,
      `<path d="M10,-60 L-26,6 L2,6 L-12,60 L30,-14 L4,-14 L20,-60Z" fill="${P.yellow}"/>`,
      `<path d="M-60,44 L-14,-40 L6,-10 L20,-30 L60,44Z" fill="#fff"/><path d="M-14,-40 L-2,-18 L-24,-6Z M20,-30 L30,-12 L12,-10Z" fill="${P.ice2}"/>`][k] };
  S.quiz = (sc) => { const ops = sc.opts || [], n = ops.length, fase = sc.fase || 'pregunta', ok = sc.ok != null ? sc.ok : -1, ic = ICON[sc.icon] || ICON.agua;
    return mk2(sc, {
      dom: (el, W, H, V) => { el.innerHTML = grid(W, H);
        const pill = E('div', `position:absolute;left:0;right:0;top:${V ? 410 : 236}px;text-align:center`); pill.innerHTML = `<span style="display:inline-block;padding:10px 30px;border-radius:999px;background:${P.pink};color:#fff;font-size:${V ? 40 : 36}px;font-weight:800">${fase === 'vota' ? '¡Tú decides!' : '¿Tú qué crees?'}</span>`; el.appendChild(pill);
        const q = E('div', `position:absolute;left:${V ? 70 : 220}px;right:${V ? 70 : 220}px;top:${V ? 500 : 310}px;text-align:center;color:#fff;font-size:${V ? 76 : 70}px;line-height:1.06;${FD};${SHD};text-wrap:balance`, sc.q || ''); el.appendChild(q);
        const cards = ops.map((t, k) => { const cw = V ? 900 : Math.min(440, 1400 / n - 40), ch = V ? 170 : 300, x = V ? 90 : 960 - (n * (cw + 40) - 40) / 2 + k * (cw + 40), y = V ? 760 + k * 200 : 480;
          const c = E('div', `position:absolute;left:${x}px;top:${y}px;width:${cw}px;height:${ch}px;box-sizing:border-box;border-radius:34px;background:#fff;color:${INK};box-shadow:12px 12px 0 rgba(7,11,69,.5);display:flex;${V ? 'flex-direction:row;padding:0 40px;gap:36px' : 'flex-direction:column;justify-content:center;gap:18px'};align-items:center;transform-origin:50% 50%`);
          c.innerHTML = `<div style="position:absolute;left:${V ? 'auto' : '22px'};right:${V ? '28px' : 'auto'};top:20px;width:52px;height:52px;border-radius:50%;background:${P.deep};color:#fff;font-size:34px;font-weight:800;display:flex;align-items:center;justify-content:center">${'ABC'[k]}</div>
            <svg width="130" height="130" viewBox="-70 -70 140 140" style="flex:none;overflow:visible">${ic(k)}</svg><div class="tx" style="font-size:${V ? 62 : 54}px;line-height:1;${FD};text-align:center">${t}</div>`;
          el.appendChild(c); return c; });
        const ring = blk(el, 220, 220, [850, 820, .9], [430, 1330, 1], svg(220, 220, `<circle cx="110" cy="110" r="96" fill="${P.deep}" stroke="rgba(211,218,255,.25)" stroke-width="16"/><circle class="rg" cx="110" cy="110" r="96" fill="none" stroke="${P.yellow}" stroke-width="16" stroke-linecap="round" transform="rotate(-90 110 110)" pathLength="100" stroke-dasharray="100 100"/><text class="nm" x="110" y="146" text-anchor="middle" fill="#fff" style="${FD}" font-size="110">3</text>`));
        const vote = E('div', `position:absolute;left:0;right:0;top:${V ? 1360 : 850}px;text-align:center;color:${P.cyan};font-size:${V ? 64 : 58}px;${FD};${SHD};opacity:0`, 'Vota en los comentarios ▶'); el.appendChild(vote);
        const stamp = E('div', `position:absolute;left:0;top:0;padding:8px 26px 12px;border:8px solid ${P.yellow};border-radius:20px;color:${P.yellow};font-size:${V ? 54 : 50}px;${FD};background:rgba(12,17,112,.92);opacity:0;white-space:nowrap`, '¡Correcto!'); el.appendChild(stamp);
        return { pill, q, cards, ring, vote, stamp, V }; },
      plan: d => { const b = beatsOf(sc, d), cd = fase === 'pregunta' ? Math.max(1.2, d - 3.55) : 1e9; return { b, cd }; },
      build: (tl, T, d, r) => {
        if (fase === 'respuesta') { tl.set([r.pill, r.q, ...r.cards], { opacity: 1 }, 0); tl.set(r.ring, { opacity: 0 }, 0);
          r.cards.forEach((c, k) => { if (k === ok) { tl.to(c, { scale: 1.08, duration: .3, ease: 'back.out(3)' }, .25); tl.set(c, { background: P.yellow }, .25); } else tl.to(c, { opacity: .35, scale: .94, duration: .3 }, .25); });
          const c = r.cards[ok]; if (c) { const x = parseFloat(c.style.left) + parseFloat(c.style.width) - (r.V ? 330 : 250), y = parseFloat(c.style.top) - 44; tl.set(r.stamp, { left: x, top: y, rotation: -8 }, 0).fromTo(r.stamp, { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: .28, ease: 'power3.in' }, .45); }
          return; }
        tl.fromTo(r.pill, { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: .3, ease: 'back.out(2)' }, 0).fromTo(r.q, { opacity: 0, scale: .9 }, { opacity: 1, scale: 1, duration: .4, ease: 'back.out(2)' }, .1);
        const t0 = r.V ? .6 : Math.max(1.0, T.b[1] != null ? T.b[1] - .2 : 1.4); // 19/12: al Short, les opcions surten de seguida (el pla quedava buit)
        r.cards.forEach((c, k) => tl.fromTo(c, { opacity: 0, y: 80, rotation: k % 2 ? 4 : -4 }, { opacity: 1, y: 0, rotation: 0, duration: .45, ease: 'back.out(2.2)' }, t0 + k * .45));
        tl.set(r.ring, { opacity: 0 }, 0);
        if (fase === 'pregunta') { tl.fromTo(r.ring, { opacity: 0, scale: .5, transformOrigin: '110px 110px' }, { opacity: 1, scale: r.V ? 1 : .9, duration: .3, ease: 'back.out(2)' }, T.cd - .2);
          r.cards.forEach((c, k) => tl.to(c, { rotation: k % 2 ? 1.5 : -1.5, duration: .12, yoyo: true, repeat: 5 }, T.cd + 2.2)); }
        if (fase === 'vota') tl.fromTo(r.vote, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .4, ease: 'back.out(2)' }, Math.min(d - 1.2, t0 + n * .45 + .4));
      },
      tick: (lt, d, T, r) => { if (fase !== 'pregunta') { if (fase === 'vota') r.vote.style.transform = `scale(${(1 + .04 * Math.sin(lt * 6)).toFixed(3)})`; return; }
        const u = clamp((lt - T.cd) / 3), k = Math.min(3, Math.floor((lt - T.cd))); r.ring.querySelector('.rg').setAttribute('stroke-dasharray', `${px(100 * (1 - u))} 100`);
        r.ring.querySelector('.nm').textContent = lt < T.cd ? '3' : String(Math.max(1, 3 - k)); },
      sfx: (T, d) => { const s = []; if (fase === 'respuesta') s.push(['stamp', .45]); else { (sc.opts || []).forEach((_, k) => s.push(['pop', Math.max(1.0, T.b[1] != null ? T.b[1] - .2 : 1.4) + k * .45]));
        if (fase === 'pregunta') for (let k = 0; k < 3; k++) s.push(['tick', T.cd + k]); } return s; }
    }); };

  // =============================================================================================
  // VEREDICTO i QUOTE en vertical natiu (als Shorts). En horitzontal es fan servir els de lib.js tal com eren.
  const VER0 = S.veredicto, QUO0 = S.quote;
  S.veredicto = (sc) => { if (!VERT()) return VER0(sc); const v = sc.verdict || 'mito', col = v === 'mito' ? P.pink : v === 'ciencia' ? P.cyan : P.yellow, txt = v === 'mito' ? 'Mito' : v === 'ciencia' ? 'Ciencia' : 'A medias';
    return mk2(sc, { dom: (el) => { el.innerHTML = grid();
        const card = E('div', `position:absolute;left:90px;top:520px;width:900px;box-sizing:border-box;padding:46px 50px 54px;border-radius:40px;background:#fff;color:${INK};box-shadow:14px 14px 0 rgba(7,11,69,.5);font-size:72px;line-height:1.08;${FD};text-align:center`, '«' + (sc.claim || '') + '»'); el.appendChild(card);
        const st = E('div', `position:absolute;left:0;right:0;top:1010px;text-align:center`); st.innerHTML = `<span style="display:inline-block;padding:10px 60px 22px;border:16px solid ${col};border-radius:36px;color:${col};font-size:146px;${FD};background:rgba(12,17,112,.85);transform:rotate(-8deg)">${txt}</span>`; el.appendChild(st);
        const nt = E('div', `position:absolute;left:90px;right:90px;top:1330px;text-align:center;color:#fff;font-size:64px;font-weight:800;line-height:1.12;text-wrap:balance;${SHD}`, sc.note || ''); el.appendChild(nt); return { card, st, nt }; },
      build: (tl, T, d, r) => { tl.fromTo(r.card, { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: .4, ease: 'back.out(2)' }, .05).fromTo(r.st, { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .3, ease: 'power3.in' }, 1.3).fromTo(r.nt, { opacity: 0 }, { opacity: 1, duration: .4 }, 1.9); } }); };
  S.quote = (sc) => { if (!VERT()) return QUO0(sc);
    return mk2(sc, { dom: (el) => { const q = E('div', `position:absolute;left:90px;right:90px;top:540px;color:#fff;font-size:106px;font-weight:800;line-height:1.1;text-wrap:balance;text-align:center`); q.innerHTML = `<div style="color:${P.pink};font-size:300px;${FD};line-height:.6;height:140px">“</div>` + (sc.text || '').split(' ').map(w => `<span class="w" style="opacity:0">${w} </span>`).join('');
        const a = E('div', `position:absolute;left:90px;right:90px;top:1380px;color:${P.soft};font-size:52px;font-weight:700;text-align:center`, '— ' + (sc.author || '')); el.appendChild(q); el.appendChild(a); return { q, a }; },
      build: (tl, T, d, r) => { const ws = r.q.querySelectorAll('.w'); tl.to(ws, { opacity: 1, duration: .25, stagger: .12 }, .3).fromTo(r.a, { opacity: 0 }, { opacity: 1, duration: .4 }, .5 + ws.length * .12); } }); };

  // =============================================================================================
  // EL TITO AMB ROBA I CAPES (mateix viewBox 400×600 del bust). data-into: head (segueix el cap) · body (sobre la samarreta) · legs (darrere)
  function titoBox(TW, extra = '') { const d = E('div', `position:absolute;width:${TW}px;height:${TW * 1.5}px;transform-origin:50% 90%`); d.innerHTML = M.personSVG(TW);
    const t = d.querySelector('svg.tito'), tmp = document.createElementNS('http://www.w3.org/2000/svg', 'g'); tmp.innerHTML = extra;
    [...tmp.children].forEach(g => { const w = g.getAttribute('data-into'); if (w === 'legs') t.querySelector('.body').prepend(g); else if (w === 'body') t.querySelector('.body').appendChild(g); else t.querySelector('.head').appendChild(g); });
    return d; }
  const LAY = {
    legs: `<g class="legs" data-into="legs"><path d="M100,560 C96,640 106,720 124,800 L190,800 C182,720 186,650 196,590Z" fill="#23308F"/><path d="M302,560 C314,630 326,700 310,786 L246,780 C252,710 236,650 206,590Z" fill="#1E2A84"/><path d="M112,790 C108,824 128,840 172,840 L210,836 C214,816 200,798 190,796Z M246,774 C238,808 252,824 294,826 L330,820 C336,800 324,782 312,780Z" fill="#EEF1FF"/><path d="M114,822 H208 M248,810 H330" stroke="${P.pink}" stroke-width="8"/></g>`,
    pack: `<g class="pack" data-into="legs" opacity="0"><rect x="26" y="380" width="348" height="210" rx="40" fill="#E4E9F8"/><rect x="26" y="380" width="348" height="40" rx="20" fill="#B9C3E6"/></g>`,
    straps: `<g class="straps" data-into="body" opacity="0"><path d="M118,390 C112,460 112,540 122,600 M282,390 C288,460 288,540 278,600" stroke="#8E9AC8" stroke-width="26" fill="none" stroke-linecap="round"/></g>`,
    jacket: `<g class="jacket" data-into="body"><path d="M30,600 C34,470 84,400 168,382 L176,600Z" fill="#4A5BE8"/><path d="M370,600 C366,470 316,400 232,382 L224,600Z" fill="#3F50DC"/><path d="M168,382 L150,460 L176,600 M232,382 L250,460 L224,600" stroke="#2A39B8" stroke-width="8" fill="none"/><path d="M60,520 C70,500 90,492 110,494 M340,520 C330,500 310,492 290,494" stroke="#6F7EF5" stroke-width="7" fill="none" stroke-linecap="round"/></g>`,
    frost: `<g class="frost" data-into="head" opacity="0">${[[120, 92], [160, 66], [205, 56], [250, 64], [290, 90], [140, 78], [270, 76], [186, 60], [228, 58]].map(([x, y], i) => `<ellipse cx="${x}" cy="${y}" rx="${14 + (i % 3) * 5}" ry="${8 + (i % 2) * 3}" fill="#fff" opacity=".9"/>`).join('')}${[[150, 182], [252, 182]].map(([x, y]) => `<path d="M${x - 26},${y} q26,-12 52,0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('')}</g>`,
    manta: `<g class="manta" data-into="body" opacity="0"><path d="M20,600 C30,452 100,372 200,364 C300,372 370,452 380,600Z" fill="#DDE3F2"/><path d="M200,364 L172,600 M200,364 L254,600 M100,440 L140,600 M300,440 L304,600" stroke="#B9C3E6" stroke-width="7" fill="none"/><path d="M56,560 L118,430 M332,540 L292,446" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".85"/><path d="M118,380 C150,420 250,420 282,380" stroke="#B9C3E6" stroke-width="9" fill="none"/></g>`,
    towel: `<g class="towel" data-into="body" opacity="0"><path d="M40,600 C46,470 110,396 200,390 C290,396 354,470 360,600Z" fill="#fff"/>${[0, 1, 2, 3].map(k => `<path d="M${60 + k * 4},${470 + k * 40} H${340 - k * 4}" stroke="${P.pink}" stroke-width="12" opacity=".75"/>`).join('')}</g>`,
    puffs: `<g class="puffs" data-into="head">${[0, 1, 2].map(k => `<circle class="pf" r="22" fill="#fff" opacity="0"/>`).join('')}</g>`,
    drops: `<g class="drops" data-into="head">${[...Array(6)].map(() => `<path class="dp" d="M0,-10 C6,-2 8,4 0,10 C-8,4 -6,-2 0,-10Z" fill="${P.ice2}" opacity="0"/>`).join('')}</g>`
  };
  // anima el Tito i les seves capes: o = {tirita 0..1, escarcha, manta, towel, pack, jadeo, drops, mood, pose, cup, fatigue}
  function titoAnim(box, lt, o) { const q = c => box.querySelector('.' + c), svgT = box.querySelector('svg.tito');
    M.personRender(svgT, lt, o.fatigue != null ? o.fatigue : .3, o.mood || 'ok', { seed: .6, pose: o.pose, cup: o.cup });
    if (q('frost')) q('frost').setAttribute('opacity', o.escarcha ? .95 : 0);
    if (q('manta')) q('manta').setAttribute('opacity', o.manta ? 1 : 0); if (q('towel')) q('towel').setAttribute('opacity', o.towel ? 1 : 0);
    if (q('jacket')) q('jacket').setAttribute('opacity', o.manta || o.towel || o.nojacket ? 0 : 1);
    if (q('pack')) { q('pack').setAttribute('opacity', o.pack ? 1 : 0); q('straps').setAttribute('opacity', o.pack ? 1 : 0); }
    if (q('legs')) q('legs').setAttribute('opacity', o.nolegs ? 0 : 1);
    const per = o.jadeo ? .7 : 2.4; box.querySelectorAll('.pf').forEach((c, i) => { const u = ((lt + i * per / 3) % per) / per; c.setAttribute('cx', px(214 + u * 70)); c.setAttribute('cy', px(300 - u * 60)); c.setAttribute('r', px(10 + 34 * u)); c.setAttribute('opacity', o.puffs === false ? 0 : (u < .9 ? .55 * (1 - u) : 0).toFixed(2)); });
    box.querySelectorAll('.dp').forEach((c, i) => { const u = ((lt * .8 + i / 6) % 1); c.setAttribute('transform', `translate(${px(120 + i * 32)} ${px(110 + u * 260)})`); c.setAttribute('opacity', o.drops ? (1 - u).toFixed(2) : 0); });
    const tr = o.tirita || 0, j = tr * 6; box.style.transform = (o.base || '') + ` translate(${px(Math.sin(lt * 97) * j)}px,${px(Math.cos(lt * 83) * j * .5)}px)`;
  }
  window.FRIO.titoBox = titoBox; window.FRIO.LAY = LAY; window.FRIO.titoAnim = titoAnim;

  const LUG = S.situacion.LUG, { sticker } = S.situacion.kit;
  // adhesiu: horitzontal a la caixa de sempre; vertical a dalt, sota el ganxo
  const stick = (el, sc, alarm) => VERT() ? sticker(el, sc, 70, 400, 560, alarm) : sticker(el, sc, 1300, 640, 470, alarm);

  // ================= NIEVE: muntanya nevada (nit o alba), tenda del laboratori, el Tito amb jaqueta fina =================
  // sc.plano abierto|cerca|lejos|tienda · noche · amanecer · viento 0..1 · tirita 0..1 · escarcha · llegada (arriba caminant amb motxilla)
  //   tropieza · sentado · rescate (llanternes de rescat) · manta · taza (beu, dins la tenda) · saluda · mood
  LUG.nieve = (sc, f) => {
    const V = VERT(), W = V ? 1080 : 1920, H = V ? 1920 : 1080, dawn = !!sc.amanecer, tienda = sc.plano === 'tienda';
    const el = E('div', 'position:absolute;inset:0;overflow:hidden'), wd = E('div', 'position:absolute;inset:0'); el.appendChild(wd);
    const GY = V ? 1430 : 900;  // línia de terra on trepitja el Tito
    const TX = V ? 540 : (sc.plano === 'lejos' ? 1180 : 1080), TW = V ? 400 : (sc.plano === 'lejos' ? 230 : 330);
    const sky = dawn ? `<linearGradient id="nsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B3FE6"/><stop offset=".55" stop-color="#B79CFF"/><stop offset="1" stop-color="#FFB8A8"/></linearGradient>` : `<linearGradient id="nsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070B45"/><stop offset=".7" stop-color="#1724B0"/><stop offset="1" stop-color="#2B3FE6"/></linearGradient>`;
    const mtn = (y0, amp, seed, col, cap) => { let d = `M0,${H} L0,${y0}`; const n = 7; for (let i = 0; i <= n; i++) { const x = i * W / n, y = y0 - amp * (.4 + .6 * hash(i, seed)); d += ` L${px(x - W / n / 2)},${px(y0 - amp * .15 * hash(i, seed + 3))} L${px(x)},${px(y)}`; } d += ` L${W},${H}Z`;
      let caps = ''; for (let i = 0; i <= n; i++) { const x = i * W / n, y = y0 - amp * (.4 + .6 * hash(i, seed)); caps += `<path d="M${px(x)},${px(y)} l-48,58 l18,-6 l14,16 l16,-14 l14,10 l14,-8 l16,10Z" fill="${cap}"/>`; } return `<path d="${d}" fill="${col}"/>${caps}`; };
    const stars = dawn ? '' : [...Array(70)].map((_, i) => `<circle class="st" cx="${px(hash(i, 1) * W)}" cy="${px(hash(i, 2) * GY * .55)}" r="${px(1.5 + hash(i, 3) * 2.5)}" fill="#fff" opacity="${px(.3 + hash(i, 4) * .6)}"/>`).join('');
    const tent = (x, y, s) => `<g class="deco" transform="translate(${x} ${y}) scale(${s})"><path d="M-170,0 L0,-210 L170,0Z" fill="${P.pink}"/><path d="M0,-210 L60,0 L-60,0Z" fill="#C81E4F"/><path d="M0,-210 L0,0" stroke="#fff" stroke-width="6"/><path d="M-170,0 L0,-210 L170,0" stroke="#FF6E8F" stroke-width="8" fill="none"/><rect x="-110" y="-70" width="70" height="34" rx="8" fill="#fff"/><text x="-75" y="-44" text-anchor="middle" font-family="Brico" font-weight="800" font-size="26" fill="${INK}">LAB</text><circle class="lamp" cx="0" cy="-40" r="16" fill="${P.cream}" opacity=".9"/></g>`;
    const sign = (x, y) => `<g class="deco sign" transform="translate(${x} ${y})"><rect x="-6" y="-170" width="12" height="170" fill="#C7D0FF"/><rect x="-92" y="-238" width="184" height="86" rx="16" fill="#fff"/><text x="0" y="-180" text-anchor="middle" font-family="Brico" font-weight="800" font-size="54" fill="${INK}">−10 °C</text></g>`;
    let scene;
    if (tienda) { // dins la tenda: llum càlida, el Tito embolicat, tassa
      scene = `<rect width="${W}" height="${H}" fill="#7A1838"/><path d="M0,0 L${W / 2},${H * .1} L${W},0 L${W},${H} L0,${H}Z" fill="#9B2048"/><path d="M${W / 2},${H * .1} L${W / 2 - 40},${H} M${W / 2},${H * .1} L${W / 2 + 40},${H}" stroke="#C83A62" stroke-width="10"/>
        <circle class="lamp" cx="${W * .5}" cy="${H * .2}" r="${V ? 60 : 50}" fill="${P.cream}"/><circle cx="${W * .5}" cy="${H * .2}" r="${V ? 300 : 360}" fill="${P.cream}" opacity=".12"/><rect x="0" y="${GY - 20}" width="${W}" height="${H - GY + 20}" fill="#3A1030"/><rect x="${V ? 60 : 300}" y="${GY - 40}" width="${V ? 960 : 1320}" height="70" rx="30" fill="#4A5BE8"/>`;
    } else {
      scene = `<rect width="${W}" height="${H}" fill="url(#nsk)"/>${stars}${dawn ? `<circle cx="${W * .78}" cy="${GY * .62}" r="${V ? 120 : 110}" fill="#FFD6A8"/>` : `<circle cx="${W * .8}" cy="${GY * .22}" r="${V ? 70 : 60}" fill="#FFF3D6"/><circle cx="${W * .8 + 24}" cy="${GY * .22 - 12}" r="${V ? 62 : 54}" fill="#121C8E"/>`}
        ${mtn(GY * .62, GY * .32, 11, dawn ? '#6B6FE0' : '#2433C4', dawn ? '#FFE6EE' : '#C7D6FF')}${mtn(GY * .8, GY * .26, 23, dawn ? '#5A5ED4' : '#1E2CB6', '#EEF4FF')}
        <path d="M0,${GY - 30} C${W * .3},${GY - 80} ${W * .6},${GY - 10} ${W},${GY - 60} L${W},${H} L0,${H}Z" fill="#EEF4FF"/><path d="M0,${GY + 60} C${W * .35},${GY + 20} ${W * .65},${GY + 90} ${W},${GY + 40} L${W},${H} L0,${H}Z" fill="#DCE6FF"/>
        ${[...Array(V ? 5 : 8)].map((_, i) => { const x = (i + .3 + hash(i, 9) * .4) * W / (V ? 5 : 8), y = GY - 40 + hash(i, 8) * 30, s = .6 + hash(i, 7) * .5; return Math.abs(x - TX) < TW * .9 ? '' : `<g transform="translate(${px(x)} ${px(y)}) scale(${px(s)})"><rect x="-10" y="-30" width="20" height="40" fill="#121C8E"/><path d="M0,-210 L60,-90 L30,-96 L80,-30 L-80,-30 L-30,-96 L-60,-90Z" fill="#16219C"/><path d="M0,-210 L30,-150 L-30,-150Z M-40,-100 L40,-100 L50,-80 L-50,-80Z" fill="#EEF4FF" opacity=".9"/></g>`; }).join('')}
        ${tent(V ? 230 : 430, GY + 10, V ? .9 : 1)}${V ? "" : sign(720, GY + 20)}`;
    }
    wd.innerHTML = `<svg width="${W}" height="${H}" style="position:absolute;inset:0;overflow:visible"><defs>${sky}</defs>${scene}</svg>`;
    // el Tito
    const tb = titoBox(TW, LAY.legs + LAY.pack + LAY.straps + LAY.jacket + LAY.frost + LAY.manta + LAY.puffs); wd.appendChild(tb);
    const ty = GY - TW * 2.08 + (sc.sentado ? TW * .5 : 0); tb.style.left = (TX - TW / 2) + 'px'; tb.style.top = ty + 'px';
    if (sc.sentado) { const sm = E('div', `position:absolute;left:${TX - TW * .7}px;top:${GY - TW * .55}px;width:${TW * 1.4}px;height:${TW * .7}px`); sm.innerHTML = svg(TW * 1.4, TW * .7, `<ellipse cx="${TW * .7}" cy="${TW * .5}" rx="${TW * .7}" ry="${TW * .3}" fill="#EEF4FF"/><ellipse cx="${TW * .5}" cy="${TW * .42}" rx="${TW * .3}" ry="${TW * .12}" fill="#fff"/>`); wd.appendChild(sm); }
    // neu que cau i vent (partícules deterministes)
    const fx = E('div', 'position:absolute;inset:0;pointer-events:none'); const NF = tienda ? 0 : (V ? 70 : 90);
    fx.innerHTML = svg(W, H, [...Array(NF)].map(() => `<circle class="fl" r="5" fill="#fff"/>`).join('') + [...Array(sc.viento ? 14 : 0)].map(() => `<path class="wn" d="M0,0 h140" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0"/>`).join('') +
      (sc.rescate ? `<path class="bm1" d="M${W * .05},${H * .1} L${TX - 60},${GY} L${TX + 120},${GY}Z" fill="#FFF3D6" opacity="0"/><path class="bm2" d="M${W * .95},${H * .12} L${TX - 120},${GY} L${TX + 60},${GY}Z" fill="#FFF3D6" opacity="0"/>` : ''));
    wd.appendChild(fx); const fl = [...fx.querySelectorAll('.fl')], wn = [...fx.querySelectorAll('.wn')];
    const stk = stick(el, sc, /roja/.test(sc.label || ''));
    const pose = sc.taza ? 'mug' : sc.saluda ? 'wave' : sc.rescate ? 'none' : undefined;
    const HY = ty + TW * .515, aimX = V ? 540 : 860, aimY = V ? 900 : 560;
    return { el, vnative: true, render(lt, d) {
      const cerca = sc.plano === 'cerca', lejos = sc.plano === 'lejos';
      const z = cerca ? (V ? 1.55 : 1.85) + .08 * eio(prog(lt, 0, d)) : lejos ? 1.0 + .04 * eio(prog(lt, 0, d)) : 1.02 + .05 * eio(prog(lt, 0, d));
      wd.style.transformOrigin = `${TX}px ${HY}px`; wd.style.transform = cerca ? `translate(${px(aimX - TX)}px,${px(aimY - HY)}px) scale(${z.toFixed(4)})` : `scale(${z.toFixed(4)})`;
      let base = '';
      if (sc.llegada) { const u = eo(prog(lt, 0, 2.2)); base = `translate(${px(-(1 - u) * (V ? 700 : 900))}px,${px(-Math.abs(Math.sin(lt * 7)) * 14 * (1 - u))}px)`; }
      if (sc.tropieza) { const k = Math.max(0, Math.sin(lt * 1.6)); base = `rotate(${px(-10 * k * k)}deg) translate(${px(Math.sin(lt * 1.6) * 30)}px,0)`; }
      if (sc.sentado) base += ` rotate(${px(Math.sin(lt * .8) * 2)}deg)`;
      if (sc.viento) base += ` skewX(${px(-3 - 2 * Math.sin(lt * 2))}deg)`;
      const mood = sc.mood || (sc.tirita > .6 ? 'angry' : 'ok');
      titoAnim(tb, lt, { base, tirita: sc.tirita || 0, escarcha: sc.escarcha, manta: sc.manta, pack: sc.llegada, nolegs: sc.sentado, mood, pose, cup: 'mug', fatigue: sc.calm ? .15 : clamp(f, .1, .9) });
      const wv = sc.viento || 0, fall = (i) => { const sp = 120 + hash(i, 5) * 160, x0 = hash(i, 6) * (W + 400) - 200, y = ((hash(i, 7) * (H + 100) + lt * sp) % (H + 100)) - 50, x = x0 + Math.sin(lt * 1.3 + i) * 30 - wv * lt * 420 % (W + 400); return [((x % (W + 400)) + W + 400) % (W + 400) - 200, y]; };
      fl.forEach((c, i) => { const [x, y] = fall(i); c.setAttribute('cx', px(x)); c.setAttribute('cy', px(y)); c.setAttribute('r', px(3 + hash(i, 4) * 5)); c.setAttribute('opacity', (.5 + hash(i, 3) * .5).toFixed(2)); });
      wn.forEach((p, i) => { const u = ((lt * .9 + i / 14) % 1), y = hash(i, 2) * GY; p.setAttribute('transform', `translate(${px(W * (1.1 - 1.4 * u))} ${px(y)})`); p.setAttribute('opacity', (Math.sin(u * Math.PI) * .45).toFixed(2)); });
      if (sc.rescate) { const a = .16 + .06 * Math.sin(lt * 5); fx.querySelector('.bm1').setAttribute('opacity', (a * eo(prog(lt, .4, .5))).toFixed(2)); fx.querySelector('.bm2').setAttribute('opacity', (a * eo(prog(lt, 1.0, .5))).toFixed(2)); }
      wd.querySelectorAll('.lamp').forEach(l => l.setAttribute('opacity', (.75 + .2 * Math.sin(lt * 3)).toFixed(2)));
      wd.querySelectorAll('.st').forEach((s, i) => { if (i % 5 === 0) s.setAttribute('opacity', (.3 + .5 * Math.abs(Math.sin(lt * 1.5 + i))).toFixed(2)); });
      stk(lt);
    }, sfx(a, b) { const ev = [{ t: a, d: b - a, k: tienda ? 'hum' : 'wind' }, ...(tienda ? [] : [{ t: a + .4, k: 'shimmer' }])]; if ((sc.tirita || 0) > .6) ev.push({ t: a + .3, d: Math.min(4, b - a - .5), k: 'chatter' }); if (sc.rescate) ev.push({ t: a + .4, k: 'beep' }, { t: a + 1.0, k: 'beep' }); return ev; } };
  };

  // ================= HIELO: tanc d'aigua gelada del laboratori (rajoles, pantalla «4 °C», glaçons) =================
  // sc.plano abierto|cerca · jadeo (cop de fred: boca oberta, alè ràpid, bombolles) · flota (calmat, ones suaus) · sale (fora, amb tovallola i gotes)
  LUG.hielo = (sc, f) => {
    const V = VERT(), W = V ? 1080 : 1920, H = V ? 1920 : 1080, out = !!sc.sale;
    const el = E('div', 'position:absolute;inset:0;overflow:hidden'), wd = E('div', 'position:absolute;inset:0'); el.appendChild(wd);
    const TK = V ? { x: 140, y: 820, w: 800, h: 640 } : { x: 560, y: 470, w: 800, h: 470 };  // el tanc
    const WL = TK.y + (V ? 150 : 110); // nivell de l'aigua
    let tiles = ''; for (let x = 0; x < W; x += 120) for (let y = 0; y < H; y += 120) tiles += `<rect x="${x + 4}" y="${y + 4}" width="112" height="112" rx="8" fill="${(x / 120 + y / 120) % 2 ? '#DDE6FF' : '#CFDBFF'}"/>`;
    const TX = TK.x + TK.w / 2, TW = V ? 380 : 300;
    wd.innerHTML = svg(W, H, `<rect width="${W}" height="${H}" fill="#B9C8F5"/>${tiles}<rect y="${TK.y + TK.h - 10}" width="${W}" height="${H}" fill="#2433C4"/><rect y="${TK.y + TK.h - 14}" width="${W}" height="12" fill="#4553C8"/>
      <g class="deco" opacity="${V && sc.plano === 'cerca' ? 0 : 1}" transform="translate(${V ? 700 : 160} ${V ? 640 : 250})"><rect width="${V ? 320 : 300}" height="170" rx="22" fill="${INK}"/><text x="${V ? 160 : 150}" y="70" text-anchor="middle" font-family="Brico" font-weight="700" font-size="34" fill="${P.soft}">Agua</text><text x="${V ? 160 : 150}" y="142" text-anchor="middle" font-family="Brico" font-weight="800" font-size="76" fill="#fff">4 °C</text></g>
      <g transform="translate(${V ? 2000 : 1560} ${V ? 470 : 260})"><rect width="${V ? 240 : 220}" height="300" rx="20" fill="#fff"/><rect x="20" y="20" width="${V ? 200 : 180}" height="40" rx="10" fill="${P.blue}"/>${[0, 1, 2, 3].map(k => `<rect x="20" y="${80 + k * 50}" width="${(V ? 200 : 180) * (.4 + .15 * k)}" height="22" rx="8" fill="#C7D0FF"/>`).join('')}</g>`);
    const tb = titoBox(TW, LAY.legs + LAY.jacket + LAY.towel + LAY.puffs + LAY.drops); tb.querySelector('.jacket').setAttribute('opacity', 0);
    const tyIn = WL - TW * .95, tyOut = TK.y + TK.h - 10 - TW * 2.08; tb.style.left = (TX - TW / 2) + 'px'; tb.style.top = (out ? tyOut : tyIn) + 'px';
    const back = E('div', 'position:absolute;inset:0'); back.innerHTML = svg(W, H, `<rect x="${TK.x - 30}" y="${TK.y - 22}" width="${TK.w + 60}" height="36" rx="14" fill="#C7D0FF"/><rect x="${TK.x}" y="${TK.y}" width="${TK.w}" height="${TK.h}" rx="26" fill="#9FD8FF" opacity=".35"/><rect x="${TK.x}" y="${WL}" width="${TK.w}" height="${TK.y + TK.h - WL}" fill="#5FB4FF" opacity=".35"/>`);
    const front = E('div', 'position:absolute;inset:0'); front.innerHTML = svg(W, H, `<rect x="${TK.x}" y="${WL}" width="${TK.w}" height="${TK.y + TK.h - WL}" fill="#4FA8F5" opacity=".55"/><path class="wv" d="" fill="#BFE9FF" opacity=".8"/>
      ${[...Array(7)].map((_, i) => `<g class="ice" data-i="${i}"><rect x="-34" y="-26" width="68" height="52" rx="12" fill="#fff" opacity=".85"/><path d="M-20,-12 h22" stroke="#DDF2FF" stroke-width="7" stroke-linecap="round"/></g>`).join('')}
      ${[...Array(10)].map(() => `<circle class="bb" r="8" fill="none" stroke="#fff" stroke-width="3" opacity="0"/>`).join('')}
      <path d="M${TK.x},${WL} V${TK.y + TK.h - 26} Q${TK.x},${TK.y + TK.h} ${TK.x + 26},${TK.y + TK.h} H${TK.x + TK.w - 26} Q${TK.x + TK.w},${TK.y + TK.h} ${TK.x + TK.w},${TK.y + TK.h - 26} V${WL}" fill="none" stroke="#fff" stroke-width="14" opacity=".9"/><path d="M${TK.x + 40},${TK.y + 40} L${TK.x + 40},${TK.y + TK.h - 60}" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".55"/>
`);
    wd.appendChild(back); if (out) { wd.appendChild(front); wd.appendChild(tb); } else { wd.appendChild(tb); wd.appendChild(front); }
    const wv = front.querySelector('.wv'), ices = [...front.querySelectorAll('.ice')], bbs = [...front.querySelectorAll('.bb')];
    const stk = stick(el, sc, false);
    return { el, vnative: true, render(lt, d) {
      const cerca = sc.plano === 'cerca', z = cerca ? (V ? 1.5 : 1.8) + .08 * eio(prog(lt, 0, d)) : 1.02 + .05 * eio(prog(lt, 0, d));
      const HY = (out ? tyOut : tyIn) + TW * .515; wd.style.transformOrigin = `${TX}px ${HY}px`; wd.style.transform = cerca ? `translate(${px((V ? 540 : 860) - TX)}px,${px((V ? 900 : 580) - HY)}px) scale(${z.toFixed(4)})` : `scale(${z.toFixed(4)})`;
      const amp = sc.jadeo ? 16 : 6; let dP = `M${TK.x},${WL}`; for (let x = 0; x <= TK.w; x += 20) dP += ` L${TK.x + x},${px(WL + Math.sin(x / 50 + lt * (sc.jadeo ? 7 : 2.5)) * amp * .5)}`; dP += ` L${TK.x + TK.w},${WL + 18} L${TK.x},${WL + 18}Z`; wv.setAttribute('d', dP);
      ices.forEach((g, i) => { const x = TK.x + 70 + (i * 113 + Math.sin(lt * .6 + i) * 18) % (TK.w - 140), y = WL + Math.sin(lt * 2 + i * 1.7) * (sc.jadeo ? 8 : 4); g.setAttribute('transform', `translate(${px(x)} ${px(y)}) rotate(${px(Math.sin(lt + i) * 10)})`); });
      bbs.forEach((c, i) => { const on = sc.jadeo && !out, u = ((lt * 1.2 + i / 10) % 1); c.setAttribute('cx', px(TX - 120 + hash(i, 2) * 240)); c.setAttribute('cy', px(TK.y + TK.h - 40 - u * (TK.y + TK.h - 40 - WL))); c.setAttribute('r', px(4 + 8 * hash(i, 3))); c.setAttribute('opacity', on ? (u < .92 ? .8 : 0) : 0); });
      const base = out ? '' : `translate(0px,${px(Math.sin(lt * (sc.flota ? 1.2 : 3)) * (sc.flota ? 8 : 4))}px)`;
      titoAnim(tb, lt, { base, tirita: out ? .7 : sc.jadeo ? .5 : 0, jadeo: sc.jadeo, towel: out, drops: out, nojacket: true, nolegs: !out, mood: sc.mood || (sc.flota ? 'ok' : 'shock'), fatigue: .3 });
      stk(lt);
    }, sfx(a, b) { const ev = [{ t: a, d: b - a, k: 'water' }, { t: a + .5, k: 'crack' }, { t: a + 1.6, k: 'crack' }]; if (sc.jadeo) ev.push({ t: a + .1, k: 'splash' }); if (out) ev.push({ t: a + .3, d: Math.min(3, b - a - .5), k: 'chatter' }); return ev; } };
  };
})();
