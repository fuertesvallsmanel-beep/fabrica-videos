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
**Pendent de l'OK del Manel** per fer-ne un Short sencer i passar-hi els nous.
