# Control de qualitat (Revisió A, director d'art, Revisió B)
> **Protocol vell (motor vell). Manen `docs/SHORTS.md`, `docs/LLARGS.md` i `docs/TEMES.md`.**

**Primer, `docs/PROTOCOL.md`** (llista de correccions del Manel, parades i espectador cec). El que hi ha aquí ve després.
(Part del protocol de CLAUDE.md; llegeix-la quan toqui aquest pas.)

## Control de qualitat (OBLIGATORI — «fàbrica tot quality»)
Cap vídeo no passa al pas següent fins que superi la revisió. Revisa, millora i torna a revisar (màxim 2 voltes per revisió; la 2a només sobre el que va suspendre). El que encara quedi per sota de 8 i sigui del motor, apunta-ho a `qualitat.md` com a pendent i passa endavant. Les correccions de guió es fan **abans** de la veu (la veu costa crèdits); les visuals són gratis, així que corregeix-les sempre.

**Revisió A — guió (entre els passos 2 i 3).** Llança un agent separat (eina Agent, `model: "sonnet"`) que no hagi vist com s'ha escrit el guió, passa-li `video.json` i aquesta llista, i demana-li una nota de 0 a 10 per punt i els canvis concrets. No passis a la veu fins que cada punt tingui ≥ 8.
1. Ganxo: els primers 15 s fan impossible no continuar? Hi ha una imatge concreta i una pregunta oberta?
2. Promesa: es promet alguna cosa al principi que es compleix al final?
3. Ritme i retenció: plans de 5–7 s, cap de més de 10 s sense canvi d'escena, res atapeït; cap tram de més de 45 s sense un canvi fort; hi ha el salt endavant d'obertura, 2–4 «¿Tú qué crees?», el risc del Tito visible al medidor i `music_acts` marcats (`docs/2_guio.md`, «Ganxos de retenció»).
4. Rigor: cada xifra té font a `sources`, la font diu exactament això, els estudis en animals estan marcats com a tals, res de consells mèdics personals. Si hi ha dubte, es treu la xifra.
5. Claredat: s'entén sense saber medicina? Cap terme tècnic sense explicar.
6. Llengua i energia: espanyol llatí neutre, sense errors, frases curtes per a veu; el text té ritme i emoció (preguntes, girs, exclamacions, pauses) i no sona a enciclopèdia llegida.
7. Originalitat i marca: no repeteix estructura, frases ni seqüència d'escenes dels vídeos anteriors; respecte als 2 últims vídeos canvia l'arc narratiu, el format del títol i, si ja n'hi ha 2 d'iguals, el desenllaç (secció «Anti-plantilla»); porta ≥ 6 escenes noves pròpies del tema (≥ 60 % del temps), les reutilitzades varien ≥ 2 coses, i inclou els 5 elements fixos de marca (Tito, experimento, medidor, veredicto, endcard).
8. Títol i miniatura: generen curiositat sense enganyar? El títol (≤ 60 caràcters visibles) i la miniatura (≤ 4 paraules) es complementen, no es repeteixen.
9. Durada: 6:30–9:00 sense farciment (cap línia que es pugui treure sense perdre res).
10. **Interès real i retenció prevista (Manel, 6/12/2026)**: el revisor fa de espectador de 18–30 anys que fa scroll. Indica minut a minut (o cada 5 s als Shorts) on es quedaria i on marxaria, i dona una **retenció prevista** (% que arriba al final; llargs: objectiu ≥ 40 %, Shorts: ≥ 70 % i ganes de tornar-lo a veure). Cada punt on «marxaria» es reescriu abans de fer la veu. Nota < 8 si hi ha algun tram avorrit, previsible o massa explicat.

**Revisió de disseny — director d'art (dins la Revisió B).** Llança un agent separat (eina Agent) que no hagi fet el vídeo. Llança'l amb `model: "sonnet"`. Dona-li el full de contactes (un fotograma cada 6 s, 320 px d'ample), la miniatura a 1280×720 i a 320×180, i `motor/DISSENY.md`; demana-li que carregui les skills `anthropic-skills:frontend-design` i `anthropic-skills:video-making` si hi són, i que puntuï de 0 a 10: llegibilitat al mòbil, jerarquia (un element protagonista per escena), ús de l'espai, coherència de color amb el significat, tipografia, **vida i varietat** (passen coses cada 1,5–2 s, res repetit, un moment «uau» per minut; Shorts verticals que omplen la pantalla), i miniatura. Tot el que tingui < 8 es corregeix (al vídeo o al motor, perquè no torni a passar) abans de pujar.

**Animacions estranyes (Manel, 6/12/2026)**: el director d'art suspèn qualsevol pla on el Tito (o una persona) tingui mans, dits, braços o cames rars, articulacions trencades, membres que s'obren cap als costats, o moviments robòtics/geomètrics. El moviment del Tito i dels objectes s'ajusta **per a cada vídeo** amb les eines del motor (preparació, rebot, seguiment, aixafar/estirar a `tito.js` i `tito_body.js`), no amb sessions a part. Coneguts: les mans de `celebrate` i `shrug` de `tito_body.js` queden rares; arregla-les el primer cop que facis servir aquestes accions.

**Revisió B — vídeo acabat (després del pas 6, abans de pujar).** Fes servir el mateix full de contactes del director d'art (1 fotograma cada 6 s) i un full per a tots els Shorts junts; no en generis d'altres. Comprova:
- res tallat, cap text sobreposat ni fora de pantalla, res tapant el comptador d'hores;
- cap escena buida o «morta» més de 4 s; el protagonista surt on toca;
- àudio: veu clara, música ≈ 16 dB per sota (`ebur128`), sonoritat final ≈ −14 LUFS, cap tall ni silenci estrany;
- efectes de so discrets: `so.json` amb `marge_pic_dB` ≥ 9,5 (el Manel no els vol forts); torna a passar `motor/qa.py`, que també ho comprova;
- Shorts: el ganxo s'entén sense el vídeo llarg, subtítols sense paraules enganxades, durada 25–35 s;
- miniatura llegible a mida mòbil (redueix-la a 320×180 i mira-la).
Si alguna cosa falla: corregeix (guió visual, `lib.js`, escena) i torna a renderitzar el tros o el vídeo.

**Millora contínua.** Cada error que trobis i corregeixis, afegeix-lo en una línia a `qualitat.md` (data, error, solució) i, si és d'una causa repetible, corregeix-ne la causa al motor o a aquestes instruccions perquè no torni a passar. Al missatge setmanal al Manel, inclou una línia: «Revisió: X millores aplicades (les principals: …)».

## Plugin «Social Media Skills» (instal·lat el 23/11/2026)
Si les skills `social-media-skills:*` surten a la llista, carrega-les amb l'eina Skill **just abans** del pas on toquen (no totes de cop) i aplica-ho als vídeos. Si no hi són, continua igual. Les seves parts sobre WoopSocial no ens afecten: publiquem amb vidIQ.
- Pas 0 (revisió): `analytics-and-reporting` per llegir les dades i `experimentation-and-ab-testing` per triar i avaluar la variable de la setmana.
- Pas 0b (nínxols): `viral-reverse-engineering` sobre 1–2 outliers de vidIQ (estructura, ganxo, ritme; mai copiar contingut).
- Pas 2 (guió): `youtube-long-form` i `hook-writer` (primers 30 s i títol); `content-research-and-sourcing` per verificar cada xifra abans de la veu.
- Pas 6 (miniatura): `thumbnail-design`.
- Escenes noves o canvis al motor: `anthropic-skills:frontend-design`, `anthropic-skills:video-making` i `dataviz` (per a gràfics de dades).
- Pas 7 (Shorts): `youtube-shorts` per triar trams i ganxos.
- Pas 9 (metadades): `youtube-publishing-and-metadata` (títol, descripció, capítols, tags).
