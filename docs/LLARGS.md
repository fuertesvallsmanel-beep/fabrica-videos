# LLARGS: la pàgina que mana (Manel, 2/01/2027, 12:33: «tenim un protocol així de ben fet?»)
**Si un altre document diu una cosa diferent, val aquest.** Com es dibuixa: `caricatura/GUIA.md`. Rivals i diners: `docs/PER_QUE_NOSALTRES.md`. Correccions del Manel: LLISTA de `docs/PROTOCOL.md` (la llegeix `protocol.py`).

## 1. Estratègia
**Per a què serveixen**: són els que poden donar diners (hores de llargs), i els que avui no mira ningú (007: 1,7 % de clics, ≈ 60 vistes). El primer problema és el **clic**, després el minut 1.
**Promesa**: un cas mèdic real d'una persona normal, viscut des de dins del cos, amb humor i una pregunta que no es respon fins al final.
**Només casos reals.** Menjar o accident quotidià primer. Fora les explicacions generals i els casos que ja tinguin tres canals.
**Examen**: l'arròs (17/01), a 30 dies: ≥ 2.000 vistes, CTR ≥ 4 %, mitjana ≥ 45 %. Falla el CTR → miniatura i títol; falla la retenció → guió; fallen tots dos dos llargs seguits → es replanteja el format.
**Durada**: 4–6 min. Fins a 8 només si l'anterior reté ≥ 45 %.

## 2. Recepta (excepte els llindars, són pistes d'altres canals, no lleis nostres)
| Moment | Què hi ha |
|---|---|
| **Títol** | persona normal + cosa quotidiana + termini + conseqüència al cos |
| **Miniatura** | una persona, l'objecte i el dany; 1–3 paraules que no repeteixen el títol; s'entén a 168 px |
| **0–10 s** | el títol dit en veu alta: qui és, què va fer, què té, amb una xifra. Ja hi ha l'acció. Cap salutació |
| **10–15 s** | entrem al cos; el narrador diu on som i qui hi treballa |
| **Fins al 45 s** | la **pista** que ho resol tot, a la vista, sense dir que ho és. El públic sap una mica més que el personatge |
| **Cada 15–20 s** | lloc, òrgan o problema nou |
| **60–70 %** | el cop fort: el pla més gran i el moment més seriós |
| **75–90 %** | consells curts, dits pels personatges, **abans** del desenllaç; mai 30 s seguits |
| **Final** | la resposta lligada amb la pista, un gag i pantalla final amb lloc per a dos requadres |
Narrador: 40–60 % del text, fa de pont a cada canvi de lloc i mai més de 3 frases seguides. 5–7 plans estrella. Humor de la situació.

## 3. La cadena (cada pas bloqueja el següent)
| # | Pas | Qui decideix | Porta |
|---|---|---|---|
| 1 | **3 temes** amb cas publicat, rival, per què nosaltres i títol | **el Manel en tria un** | — |
| 2 | **3 miniatures en esbós** + títol, duel a cegues contra 5 de reals (1a o 2a per a la majoria) | jutges | `duel` |
| 3 | **Guió** segons la recepta → lector cec + revisor (ganxo, claredat, girs, humor, rigor) | revisors, tots ≥ 8 | `protocol.py <dir> guio` **abans de pagar la veu** |
| 4 | Parada 1: tema, miniatura i guió | **el Manel** | — |
| 5 | Veu (≈ 1 crèdit per 100 caràcters) | | |
| 6 | **Mostra de 20–30 s** + full de personatges (dret, assegut, saltant) + un tros de cada música i so fort; revisor (dibuix, moviment, personatges, so, claredat) | **el Manel** | `protocol.py <dir> mostra` |
| 7 | Tots els plans en fotogrames → espectador cec + revisor de dibuix; es corregeix aquí | revisors, tots ≥ 8 | |
| 8 | **Un sol render** (`PORTA=<dir> render.py video`; no arrenca sense la mostra i el teu sí) | | automàtica |
| 9 | `protocol.py <dir> final video.mp4` → pujar, programar, pantalla final, avisar | | automàtica |
| 10 | 48 h, 7 i 30 dies: impressions, CTR, % al segon 30, mitjana; s'apunta a `metriques.md` i es compara amb les notes | dades | |
Màxim 2 voltes de revisor. Si encara falla, el problema és la idea. Objectiu: ≤ 3 correccions del Manel per vídeo.

## 4. Què comprova la porta sola (`protocol.py`)
Durada 3,5–8 min · ≥ 8 escenes · narrador 40–60 % i ≤ 3 frases seguides · cap pla > 7 s, mitjana ≤ 4 s · avisos: > 30 s al mateix lloc, escena de > 40 s, cap xifra als primers 12 s · volum, pics, silencis > 1,2 s i imatge quieta > 3 s · rival, per què nosaltres i duel escrits · cada punt de la LLISTA amb la seva prova · revisor amb ≥ 5 notes, totes ≥ 8; **l'aprovació caduca si canvia el guió, els plans o els fitxers de `moduls`** (a `porta.json`, els `.js` del vídeo).
**Què NO pot comprovar**: si fa gràcia, si el moviment és bo i si la gent hi clicarà. La veu tampoc la pot bloquejar cap programa: és una norma.

## 5. Errors que ja hem comès
| Vídeo | Què va passar | Ara |
|---|---|---|
| 007 | miniatura canviada 4 cops després de fer el vídeo; 1,7 % de clics | miniatura i duel, pas 2 |
| 008 | tema que no donava per a un llarg | 3 temes i prova dels 5 girs, pas 1 |
| 010 | poc narrador: no s'entenia | 40–60 % i pont a cada lloc |
| 010 | música, personatges i cames, vistos quan ja estava muntat (≈ 15 correccions) | mostra, pas 6 |
| 010 | plans de 8–9 s i consells al final | porta; consells abans del desenllaç |
| 009 | guió amb 79 % de narrador i 5 frases seguides (detectat per la porta el 2/01) | refer el guió abans de pagar-ne la veu |
