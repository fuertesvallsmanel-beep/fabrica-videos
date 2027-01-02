# LLARGS: la pàgina que mana (Manel, 2/01/2027, 12:33: «tenim un protocol així de ben fet?»)
**Si un altre document diu una cosa diferent, val aquest.** Com es dibuixa: `caricatura/GUIA.md`. Rivals i diners: `docs/PER_QUE_NOSALTRES.md`. Correccions del Manel: LLISTA de `docs/PROTOCOL.md` (la llegeix `protocol.py`).

## 1. Estratègia
**Per a què serveixen**: són els que poden donar diners (hores de llargs), i els que avui no mira ningú (007: 1,7 % de clics, ≈ 60 vistes). El primer problema és el **clic**, després el minut 1.
**Promesa**: un cas mèdic real d'una persona normal, viscut des de dins del cos, amb humor i una pregunta que no es respon fins al final.
**Només casos reals.** No cal que siguin de menjar: una cosa quotidiana que acaba malament. Fora les explicacions generals i els casos ja cremats. Mai dos del mateix tipus seguits fins a tenir dades pròpies (`docs/TEMES.md`).
**Examen**: l'arròs (17/01), a 30 dies: ≥ 2.000 vistes, CTR ≥ 4 %, mitjana ≥ 45 %. Falla el CTR → miniatura i títol; falla la retenció → guió; fallen tots dos dos llargs seguits → es replanteja el format.
**Durada**: 4–6 min. Fins a 8 només si l'anterior reté ≥ 45 %.

## 2. Recepta [hipòtesi: surt d'altres canals; nosaltres encara no tenim cap llarg que hagi funcionat]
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
`D=videos/0NN-nom`. Model complet per copiar: `videos/010-arroz/` (guió, `munta.py`, `musica.py`, `so.py`) i `caricatura/arros*.js`.
| # | Pas | Qui decideix | Ordre |
|---|---|---|---|
| 1 | **Tema**: ronda de ≥ 10 idees (`docs/TEMES.md`); **3 finalistes de 3 tipus** | **el Manel en tria un** (`ok_manel`) | `tema.py <id>` |
| 2 | Carpeta i **3 miniatures en esbós** de 3 idees diferents + títol. Comprensió a cegues a 168 px: què hi veus, què ha passat? Passa si ho encerten 2 de 3 (`comprensio`) | 3 jutges | `protocol.py $D nou` |
| 3 | **Font** rellegida: `xifres` = cada dada del guió amb la frase de l'article | jo | |
| 4 | **Guió** segons la recepta → lector cec (`cec_guio`) + revisor | tots ≥ 8 | `anota guio "…"` → `protocol.py $D guio` |
| 5 | **Parada 1**: miniatura, títol i guió | **el Manel** (`ok_guio`) | |
| 6 | **Veu** (1 crèdit per 100 caràcters; personatges: `docs/PUBLICAR.md`) → `transcribe_media` sencera a `veu/transcripcio.txt` | | `protocol.py $D veu` **abans de pagar** |
| 7 | **Muntatge** (sense render): `munta.py` (talla la veu → `seq.json`, `voice.npy`) → plans al `.js` → `MOD=x render.py plans 0 99 8 320` i copia `/tmp/foto/plans_x.json` a `$D/plans.json` → `musica.py` → `so.py` (→ `mix_n.wav`) | | `MOD=x render.py mira` (errors) |
| 8 | **Mostra de 20–30 s** (`$D/mostra.mp4`) + full de personatges (dret, assegut, saltant) + un tros de cada música i so fort | revisor, i **parada 2: el Manel** (`ok_mostra`) | `PORTA=prova RANG=12-38 MOD=x AUD=$D/mix_n.wav render.py video $D/mostra.mp4` → `anota mostra "…"` → `protocol.py $D mostra` |
| 8b | **Tots els plans** en fotogrames → espectador cec (`cec_plans`) + revisor de dibuix; es corregeix aquí | tots ≥ 8 | `anota plans "…"` → `protocol.py $D plans` |
| 9 | **Un sol render** | | `PORTA=$D MOD=x AUD=$D/mix_n.wav render.py video <sortida>` |
| 10 | Mirar-lo sencer un cop en un full → pujar, programar, pantalla final, avisar | | `protocol.py $D final <video.mp4>` |
| 11 | 48 h, 7 i 30 dies: impressions, CTR, segon 30, mitjana → `docs/resultats.json` i la fitxa del tema | dades | |
Màxim 2 voltes de revisor; si encara falla, el problema és la idea. Objectiu: ≤ 3 correccions del Manel per vídeo.
**Els jutges d'IA troben errors; no endevinen clics** (`docs/TEMES.md`). La prova de veritat de títol i miniatura és el CTR, i el «Test & Compare» de Studio quan passem de ≈ 5.000 impressions.

## 4. Què comprova la porta sola i què no
- **Sola**: durada 3,5–8 min · ≥ 8 escenes · narrador 40–60 % i ≤ 3 frases seguides · una xifra als primers 12 s · cada dada amb la seva frase de font · la veu diu el guió (≥ 93 %) · mostra de 18–45 s · cap pla > 7 s, mitjana ≤ 4 s · 5 plans estrella que existeixen · el vídeo final és el del codi aprovat (un fotograma per pla) · volum, pics, silencis > 1,2 s i imatge quieta > 3 s · cada punt de la LLISTA amb prova escrita · totes les notes ≥ 8. **L'aprovació caduca** si canvia el guió, la veu, els plans o qualsevol codi que faci servir el vídeo.
- **Avisa**: > 6 min, escena > 40 s, escena sense narrador, pla > 5 s, > 20 s al mateix lloc.
- **No pot**: saber si la prova escrita és certa, si fa gràcia, si el moviment és bo o si la gent hi clicarà. Tampoc pot aturar el pagament de la veu: el pas 6 és una norma.

## 5. Errors que ja hem comès
| Vídeo | Què va passar | Ara |
|---|---|---|
| 007 | miniatura canviada 4 cops després de fer el vídeo; 1,7 % de clics | miniatura i comprensió, pas 2 |
| 008 | tema que no donava per a un llarg | 3 temes i prova dels 5 girs, pas 1 |
| 2/01 | «de menjar» com a regla, tret d'un canal de 10 vídeos | cap regla de tema sense comptar (`docs/TEMES.md`) |
| 010 | poc narrador: no s'entenia | 40–60 % i pont a cada lloc |
| 010 | música, personatges i cames, vistos quan ja estava muntat (≈ 15 correccions) | mostra, pas 8 |
| 010 | plans de 8–9 s i consells al final | porta; consells abans del desenllaç |
| 009 | guió amb 79 % de narrador i 5 frases seguides (detectat per la porta el 2/01) | refer el guió abans de pagar-ne la veu |
