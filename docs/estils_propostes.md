# Propostes d'estil i de personatge (26/12/2026, demanades pel Manel)
«No sé si m'acaba de convèncer l'estil d'animació… crec que està bé tenir un personatge, però no sé si és fàcil de recordar.» Làmina: `docs/estils_propostes.jpg`. Codi: `motor3d/estils/estils.html?s=2..6` (`seek(t)`), `rend.py` (clip mut), `full.py` (full de fotogrames), `lamina.py`. Mateixa escena i àudio (0–6,9 s de S02 «estornudo»).
1. **Tito d'ara**: silueta genèrica, samarreta que canvia, degradats. Així Reaccionas té gairebé el mateix tipus de personatge.
2. **Tito 2.0**: tupè d'aleta, una sola cella, granota taronja 01, tinta gruixuda i plans de color. Canvi més barat.
3. **Cero, el maniquí** (recomanat): maniquí de proves groc, diana, molla solta al cap. Pot trencar-se sense sang; encaixa amb «Cuerpo al Límite».
4. **Cos de vidre**: sempre es veu a dins. Espectacular; fosc i menys còmic, i hi ha molts vídeos d'esquelets amb IA.
5. **El senyor del manual**: làmina antiga retallada, 2 tintes, 8 fps, de perfil. El més original; gags més limitats.
6. **Una línia**: tinta que bull, un color pla per vídeo, el vermell és el dolor. El més ràpid; dibuix de pal molt vist.
**Resposta del Manel (27/12): «em quedo amb el Tito».** Descartats els altres personatges. Va demanar estils del Tito i maneres d'animar-lo (sota).

**Pendent de la tria del Manel.** No canviïs l'estil de la cua ni en facis cap Short nou en un altre estil fins que ho digui.

## Segona ronda (27/12/2026): el mateix Tito, 6 maneres de dibuixar-lo i de moure'l
Làmina: `docs/estils_tito.jpg`. Codi: `motor3d/estils/titos.html?s=2..7`; clips: `python3 rend.py 2,3 --titos`. Un sol esquelet (`act(t, elasticitat, gir)` + `cap(P)`): gira el cap, s'aixafa i s'estira, arrufa els ulls, obre la mandíbula, el floc té inèrcia.
Trets que no es toquen: cabell fosc, celles separades, ulls ametllats, samarreta **sempre rosa** i cinta groga amb «TITO»; el floc de la dreta, més gran, és el tret de silueta.
2. **Dibuixos animats**: tinta gruixuda, plans de color, molt elàstic. 3. **Paper retallat**: peces amb ombra, 8 fps. 4. **Còmic**: vinyetes, trama, poses clavades i lletres. 5. **Dibuixat a mà**: línia que bull, 12 fps. 6. **Volum suau**: el més semblant a l'actual, amb gir de cap i parpelleig. 7. **Cos sencer**: cap gros, cos petit, actua amb tot el cos.
Recomanació donada: dibuix del 2 + plans de cos sencer del 7 per als gags.

## Tercera ronda (27/12/2026): el 2 «portat més enllà» → estil TINTA
El Manel: «m'agrada més el segon, però sense [fer servir] el cos sencer perquè és una mica raro… portar-lo més enllà, a veure com es veuria». **Mai plans de cos sencer.**
Mostra: 0–30 s de «estornudo» amb la veu ja pagada (0 crèdits). Fotogrames: `docs/estil_tinta.jpg`. Codi: `motor3d/estils/tinta.html` (20 plans), so a `tinta_so.py`, render `python3 rend.py 0 30.12 --tinta`, graella `python3 graella.py "0,1,2" 246 8 --tinta`.
Peces reutilitzables: `GENT` (tito, dona, vell, avia, angles) amb `cap/cos/bust`; `maNas`; `sec` (secció del cap: cervell, vèrtebres, vies, dents), `aire`, `porta`; `tunel`, `pollen`, `fum`; llocs `cine`, `sala`, `londres`; `lletra`, `iris`, `rat`, filtre `imp` (fotograma d'impacte) i `sil` (contorn exterior més gruixut que les línies interiors).
Regles de l'estil: ombra dura d'un sol to, contorn exterior gruixut i interior fi, anticipació abans de cada cop i rebot després, fotograma en blanc i negre al cop, vermell que puja per la cara, lletres només als cops forts.

## Quarta ronda (27/12/2026): Short sencer, tinta + 3D
OK del Manel per acabar «estornudo» sencer, amb una condició: **«si hi ha escenes 3D no les treguis, és el que em crida més atenció»**. Regla de l'estil: **per fora, dibuix de tinta; per dins del cos, 3D amb contorn de tinta**.
- **Motor**: `tinta.html` (2D, SVG repintat a cada fotograma) + `t3d.js` (escenes 3D al canvas `#c3`, amb contorn de tinta: `ink`/`inkT`) + `mans.js` (mans). Un pla torna un text (tot SVG) o `{b: fons, m: matriu del canvas, clip: retall, f: davant}`, i així el 3D pot anar a pantalla completa o dins d'una finestra al pit del Tito.
- **Render**: `python3 rend.py /tmp/tinta/vid.mp4 0 55.3667 [--nomes 9.5,48]` (per plans, en paral·lel, ≈ 7 min; `--nomes` refà només els plans que contenen aquells segons) → `tinta_so.py` → `ffmpeg` per ajuntar. Portada: `portada_tinta.py`. Prova de mans: `prova_mans.py`.
- **3D fet**: nas amb pol·len, caixa toràcica, porta amb pressió, forat a la gola (malla polar), tràquea → pit, plàstic de bombolles.
- **Veredicte a cegues (dos jutges sonnet, ordre canviat, 27/12)**: guanya el nou les dues vegades, «amb marge clar» (interior del cos 8 contra 4,5–5; animació 7–7,5 contra 4,5–5; atractiu 8–8,5 contra 6). El vell feia millor: rètols que s'entenen sense so i el colze. Per això el nou porta lletres als moments clau («Ah… ¡AH…!», «¡SHHH!», «¿OÍDOS?», «¿NARIZ?», «¿GARGANTA?») i el braç es va redibuixar.
- **Mans (queixa del Manel: «les mans estan mal fetes»)**: sempre amb `mans.js`: dits separats, polze a part i creuat, ungles; mai un monyó amb ratlles. L'índex amunt, amb el polze creuat per davant (si no, sembla una botifarra). El braç ha d'arribar fins a fora del quadre o fins a una màniga. Colze en V, amb la boca al plec.
- **Cabell (Manel, 27/12)**: «simplement com l'original». Són els mateixos traços que `motor/tito.js` (massa, serrell, dues brillantors i floc petit a la dreta) amb contorn de tinta. Es van provar un tupè gros («massa exagerat»), un de pla («sin más») i tres punts mig: **no el tornis a redissenyar**.

## Cinquena ronda (27/12/2026): línia al punt mig i menys soroll
- **Línia**: es van comparar quatre gruixos a cegues. Guanya `gl=.82, vol=.6` (línia una mica més prima que la tinta original i volum suau). La ultrafina (`gl=.52`) «perd una mica d'essència» (Manel) i al jutge també li va agradar menys. Són els valors per defecte de `tinta.html` i `t3d.js`: no els canviïs. El contorn exterior sempre més gruixut que les línies de dins.
- **Regla del soroll (Manel: «si mola i al revisor li agrada, deixa-ho; si és soroll visual, fora»)**: res de trames de punts, pols, espurnes ni molles de decoració; a les escenes 3D, poques boles (12–34) i mai davant de l'anatomia; un sol objecte per gag (un full d'examen, no sis); cap rètol repetit.
- **Anatomia que s'entén sense so**: la gola s'infla de dins cap enfora (els anells s'eixamplen), no amb una pilota al davant; abans d'un 3D difícil (timpà), un pla 2D que situï on som; la porta porta el rètol «NARIZ CERRADA».
- **Estornudar al colze**: el nas ha de quedar al plec del colze, no a l'avantbraç.
- **Índex amunt**: el polze i els dits plegats, cap enfora del cos (`scale(-1 1)`); si no, es llegeix com el menovell.
- **Notes**: cinc jutges nous, cadascun sense saber res de l'anterior. Mitjana 8,5; Tito 9 sempre, ganxo 8,6–9, final 8,7–9; claredat, secundaris, humor i netedat, 8–8,5. Al final cada jutge ja demanava coses diferents: aquí s'atura.

## Sisena ronda (27/12/2026, tarda): Tito original + plans nets (PENDENT de l'OK del Manel)
- **Queixa**: la versió plena és «potser massa»; el Tito d'abans era «més senzill però més entenedor»; «pots mantenir l'essència del Tito original?».
- **`ess=1` (per defecte)**: sense contorn negre (vora del propi color i ombra suau), ulls d'ametlla amb només la pestanya de dalt, celles fines, nas suau, pell i cabell de `motor/tito.js`. `?ess=0` torna a la tinta.
- **`clar=1` (per defecte)**: quan s'explica una cosa, fons llis i una sola idea per pla: cap de perfil només amb la via de l'aire, etiquetes planes, cercle vermell que diu on som i després el 3D. `?clar=0` torna a la versió plena.
- A cegues, plans nets amb tinta 8,3 contra plena 8,2 i vella 6,4 (guanya en claredat i netedat). La versió amb el Tito original encara no l'ha puntuada ningú.
- Substituïda per la setena ronda.

## Setena ronda (27/12/2026, tarda): càmera i llum. ESTIL VIGENT
OK del Manel (13:24): «ara de locos sí, posa aquesta versió». Després (13:34): «falta algo que no sé què és». Diagnòstic: vist en miniatura, tots els plans 2D eren el mateix bust centrat i la llum era plana.
- **Enquadrament (obligatori als pròxims)**: abans de renderitzar, mira el full a 70 px d'ample; si dos plans 2D seguits tenen el cap al mateix lloc i a la mateixa mida, canvia'n un. Barreja: pla obert amb butaques davant (`davant()`), primeríssim pla (zoom 2–2,5), càmera inclinada 3–9°, personatge descentrat.
- **Llum per lloc**: `LLOCS` i `LLUM` a `tinta.html` (cinema, sala, pluja, hospital…). Ha de ser **suau** (el Manel ja va dir un cop que una llum «es veu rara»). Els rètols van per sobre (`TOP`). Els plans d'explicar, gairebé sense.
- **Gest propi del Tito**: polze amunt i ullet (`polze()`), amb «no pasa nada».
- **Detalls corregits**: el nas s'envermelleix amb la cara; extrems d'ossos i músculs tancats; portes que entren de costat; hamburguesa amb colze; dit del «¡SHHH!» als llavis; cap sencer al pla del pit.
- **Notes** (tres jutges nous): 8,6 · 8,25 · i a cegues guanya la versió amb càmera i llum per poc (7,5 contra 7,3). Un 9 a tot no surt: cada jutge puntua diferent i demana coses diferents. Els retocs finals no els ha puntuat ningú.
