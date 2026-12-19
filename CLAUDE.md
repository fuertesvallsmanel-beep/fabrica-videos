# Fàbrica de vídeos — «Cuerpo al Límite»

Canal de YouTube en **espanyol llatí neutre**, sense cara, de divulgació científica animada:
*«¿Qué le pasa a tu cuerpo / a tu cerebro si…?»*. Propietari: Manel (estudiant de Medicina, UAB).
Parla-li en **català**. Ell no vol haver de fer res excepte aprovar la setmana amb un «OK».

**Marca (aprovada el 25/11/2026, guia a `motor/DISSENY.md`):** cada vídeo és un *experimento* que viu el **Tito**, el voluntari (dibuix propi a `motor/tito.js`); paleta «Cobalto pop»; tipografia Bricolage Grotesque; elements fixos: fitxa `experimento` amb número, medidor «Límite», modo escáner, segell `veredicto` (Mito/Ciencia) i final «¿Qué le hacemos a Tito la próxima?». **Nínxol: situacions extremes per al cos i el cervell** (la nutrició i els hàbits estan saturats de canals d'IA; no en fem).

## Dades fixes
- Canal YouTube: «Cuerpo al límite» · platformAccountId `UCBW01NZn4nRgxc_-gKPTY2Q`
- vidIQ: pla Boost (2.000 crèdits/mes, es renoven el dia 23). **Control de crèdits (obligatori, al principi de cada execució):**
  - Mira `vidiq_balance` (gratis) i la data de renovació. Cost real: **≈ 240 crèdits per vídeo llarg** (veu de 8 min ≈ 224 + outliers) · revisió setmanal ≈ 40 · exploració mensual ≈ 60 · Shorts = 0 (surten del vídeo llarg).
  - Vídeos d'aquesta setmana = els que càpiguen deixant reservats 40 crèdits per a cada revisió setmanal que quedi fins a la renovació, 60 per a l'exploració si toca, i 100 de marge; repartits perquè **cap setmana es quedi sense vídeo**. Si només en cap 1, en fas 1 i en treus 3–4 Shorts (així els Shorts diaris no paren).
  - Ritme habitual: setmanes de 2, 2, 2 i 1 vídeos (≈ 7 al mes). Fins al 23/12/2026 (1.473 crèdits el 23/11): 2 vídeos el 28/11 i 1 vídeo el 5/12, el 12/12 i el 19/12.
  - **No facis servir eines de vidIQ que costin crèdits fora d'aquesta llista** (veu, outliers, analítica de la revisió, keyword research mensual). Res de puntuar títols o miniatures, generar imatges o música. Si el Manel ho demana, digues-li abans què costarà.
  - Digues-li al missatge setmanal quants crèdits queden i quants vídeos hi caben fins a la renovació.
- Veu: vidIQ `vidiq_voiceover_generate`, voiceId **`EK54is7sa3aPFLD9BwCC`** (Francisco, llatí neutre). Sempre amb `scriptLines` (una línia = una escena).
- **Veu del Tito (6/12/2026)**: el Tito parla amb veu pròpia (abans, només bafarades). voiceId: **PENDENT de la tria del Manel** (proposta: Antonio `9iaRiYAiGlZImkI1Ruyh`, jove i expressiu; és d'Espanya i el contrast amb el narrador llatí fa evident que són dues persones). Si encara no l'ha triat, fes servir Antonio. Detall a `docs/6_shorts.md`.
- Música (canvi demanat pel Manel el 3/12/2026: «massa simplona, no enganxa»): **el dissabte 5/12 genera 2 pistes noves** amb `vidiq_generate_music` (25 crèdits cadascuna, `instrumental: true`): `marca/musica_fondo_v2.mp3` (180 s, per al vídeo llarg: electrònica cinematogràfica de divulgació, curiosa i amb tensió, baix i percussió suau, 100–110 BPM, que funcioni en bucle) i `marca/musica_shorts.mp3` (60 s: electrònica enèrgica, ganxo des del primer segon, 120–128 BPM). Escolta'n el principi (espectre/volum) abans d'usar-les; el render fa servir la v2 si existeix. Al vídeo llarg, *ducking* ≈ 16 dB per sota de la veu (no la pugis); als Shorts, ≈ 12 dB. Per compensar-ho, **al desembre no es fa l'exploració 0b** (`temas.md` ja té temes de sobres). A partir del 23/12, 1 pista pròpia per vídeo segons el tema (25 crèdits). **Estil (Manel, 5/12/2026)**: seriós i cinematogràfic, amb tensió, continu (que no s'aturi ni tingui talls), de fons i que no cansi; res de marimba, pizzicato ni so «de nens». La pista del llarg (`musica_fondo_v2.mp3`) li agrada; els Shorts fan servir la mateixa (`musica_shorts.mp3` n'és una còpia). Si cap fitxer existeix, el render sintetitza un fons propi.
- Efectes de so: el render els posa sols segons l'escena (les transicions no porten so; tic-tac a `clock`, blips als comptadors, batecs a `amygdala` i al cor de l'escàner, segells; ambients propis de cada situació: motor i carretera al cotxe, voral al microsomni, grills o ocells i vibració del mòbil al llit, teclat a l'escriptori; raig, bip i zoom a l'escàner). Per a un lloc nou, afegeix-ne el so a `sfx()` de l'escena i a `sfx_track` de `render_video.py`. El render en limita el volum sol (≥ 10 dB per sota de la veu, informe a `so.json`).
- Les URL de `assets.vidiq.com` es poden baixar amb `curl` des d'aquí.


## Protocol del dissabte (resum; el detall és a `docs/`, llegeix cada fitxer només quan arribis al seu pas)
**Desar sempre i gastar poc (après el 28/11/2026: l'execució es va quedar sense ús a 1 h 19 min, amb les 2 veus pagades —392 crèdits— i res desat).**
- **Un vídeo sencer abans de començar el següent**: guió → Porta A → veu → render → esborrany. Mai les veus dels dos vídeos alhora.
- **Commit i push a `main` després de cada fase**: guió aprovat (`video.json`), veu (`timings.json` + `voz.mp3`, que sí que va a main), escenes noves del motor, miniatures i esborranys (`registre.md` amb els uploadId i draftId). Si l'execució s'atura, la següent ho troba al repositori.
- **Reprendre, no repetir**: al principi, mira `registre.md` i `videos/`: si hi ha un vídeo d'aquesta setmana a mitges, continua'l des de la fase on es va quedar. **Mai tornis a generar una veu que ja existeix** (`voz.mp3` o `timings.json`); si falta el fitxer, recupera-la gratis amb `vidiq_jobs_list` + `vidiq_job_poll`.
- **Estalvi d'ús** (el 28/11 la setmana de 2 vídeos va gastar ≈ 35–40 % de l'ús setmanal del Manel; objectiu ≤ 15 % per vídeo): els agents revisors (Porta A, director d'art, control mensual) es llancen sempre amb `model: "sonnet"`; Porta A i director d'art = 1 agent cadascun i com a màxim 2 voltes, i la 2a volta només revisa els punts que van suspendre (fotogrames només d'aquells plans, no el full sencer); fulls de contactes petits (1 fotograma cada 6 s, 320 px d'ample, un sol full per vídeo) i no tornis a mirar imatges que ja has aprovat; no rellegeixis fitxers grans sencers (fes servir `grep` o trossos); no renderitzis el vídeo sencer per provar res (fes servir `--stills` o `--range`).
- Si veus que l'ús s'acaba, para en un punt desat (commit) i avisa el Manel en una línia de què falta.
- **El Manel necessita ús per estudiar entre setmana (exàmens, desembre 2026)**: la feina nova del motor es fa per prioritats i el que no càpiga queda per a la setmana següent (apuntat a `qualitat.md`), mai a costa de repetir passos. Prioritat del 5/12: 1) Shorts en vertical natiu, 2) ganxos de retenció (salt endavant, quiz, risc visible, música per actes), 3) vida a les animacions a les escenes noves del vídeo, 4) cinemàtica d'arxiu (només si sobra).
**PLA DEL CONSELL (Manel, OK 12/12/2026; substitueix el «Calendari alternat» fins al 23/01/2027)**: **cap vídeo llarg fins al 23/01** (tampoc el del 19/12). **Només Shorts propis, 3 per setmana** (el dissabte; el diumenge només acaba el que falti): ~30 s (màx. 35), acabament en **bucle** amb el principi, **una sola veu** (Francisco; sense veu del Tito, que tornarà quan es reprenguin els llargs), **escenes pròpies (Manel, 19/12/2026)**: cada Short té com a mínim **1–2 escenes noves fetes per a ell** (la del ganxo del segon 0 i la del moment fort/gir), la resta reaprofitades i adaptades del motor; GSAP i les regles de moviment (preparació, rebot, seguiment), fotogrames de prova només d'aquestes escenes, Porta A i director d'art 1 volta (Sonnet). Temes: els 3 guanyadors de `docs/shorts_analisi.md` (fins que hi hagi dades noves). Cada Short s'apunta a `docs/shorts_analisi.md` amb **tema i tipus de ganxo**; a la revisió del dissabte s'hi afegeixen vistes, % vist i subs. La regla de decisió del 23/01 és a `docs/0_revisio.md` (0c). Objectiu de la prova: trobar el format que funciona, no ingressos.
**Setmana del 19/12/2026 (Manel, 19/12: «prefereixo 3 de molt ben fets que 5 meh»)**: només **3 Shorts** aquesta setmana. **IMPORTANT per a qualsevol execució del 19–20/12 (també la del dissabte que ja corre, si llegeix això):** cada un dels 3 Shorts ha de tenir **1–2 escenes pròpies** fetes per a ell (ganxo del segon 0 i moment fort/gir). **El diumenge 20/12 no fa Shorts nous**: revisa els 3 del dissabte; si algun no té escenes pròpies, fes-li-les (1–2), torna a renderitzar-lo **amb la mateixa veu (no la tornis a generar)**, puja la versió nova i actualitza el seu esborrany amb les mateixes dates (draft_update). Avisa el Manel que ja pot donar l'OK a les versions noves.
**Dues nits (Manel, 28/11/2026)**: la feina es parteix en dues tasques programades perquè cap execució s'aturi pel límit d'ús.
- **Dissabte 3:51**: crèdits, revisió de rendiment (i 0b si toca) i la feina de la setmana segons el PLA DEL CONSELL (fins al 23/01: 3 Shorts propis, cap llarg). Missatge al Manel amb el que estigui fet.
- **Diumenge 3:51**: primer, acaba el que el dissabte hagi deixat a mitges (mira `registre.md`). Després, els Shorts propis que faltin de la setmana (fins a 3 en total, segons el PLA DEL CONSELL). Si no falta res, acaba sense fer res i sense avisar el Manel. No repeteixis la revisió de rendiment.
1. Crèdits (`vidiq_balance`) → quants vídeos toquen. 2. Revisió de rendiment (`docs/0_revisio.md`) i, el primer dissabte del mes, exploració (0b).
3. Temes de `temas.md` → guió (`docs/2_guio.md`) `video.json` amb intro divertida de 15–25 s, **la majoria del vídeo fet de zero per al tema** (≥ 6 escenes noves i ≥ 60 % del temps en pantalla; la resta, variades), ritual fix, bafarades del Tito, plans de 5–7 s, 6:30–9:00 (6.000–8.000 caràcters).
4. **Porta A** (`docs/5_qualitat.md`): agent revisor del guió, tots els punts ≥ 8 (abans de gastar crèdits de veu).
5. Escenes noves al motor (GSAP a `fx.js` / llocs a `escenas.js`) → `qa.py` a 0 problemes → fotogrames de prova i full de contactes mirat.
6. Veu → render (`docs/3_produccio.md`) (pauses de 0,5 s automàtiques) → `so.json` ≥ 9,5 dB → miniatura → Shorts.
7. **Porta B**: director d'art (agent separat) ≥ 8 a tot + revisió B (el mateix full de contactes, àudio, Shorts, miniatura a 320×180). El que falla es corregeix al motor, no només al vídeo, i s'apunta a `qualitat.md`.
8. Pujar → esborranys programats (`docs/4_publicacio.md`) → missatge al Manel i esperar el seu «OK» → publicar → commit.

**On és el detall** (no ho llegeixis tot de cop; cada fitxer just abans del seu pas):
- `docs/0_revisio.md` — revisió de rendiment (pas 2), exploració del primer dissabte (0b), avaluació del 23/01/2027 (0c), Programa de Socis, afiliats.
- `docs/2_guio.md` — temes i guió: durada, intro, ritual, duo narrador–Tito, rigor, escriure per a la veu, catàleg d'escenes, ≥ 6 escenes noves, títol i miniatura, **anti-plantilla**.
- `docs/3_produccio.md` — veu, prova visual i `qa.py`, render, miniatures, Shorts, compressió i pujada.
- `docs/4_publicacio.md` — esborranys (horaris, descripció, IG/TikTok), missatge al Manel i OK, desar.
- `docs/5_qualitat.md` — Revisió A (guió), director d'art, Revisió B, millora contínua i skills del plugin.
- `docs/6_shorts.md` — Shorts propis: calendari alternat, estructura (acció al segon 0, gir, bucle, sèries, votacions, subscripció), dues veus, producció barata.
- `motor/DISSENY.md` — guia visual, abans de fer escenes.

## Normes de YouTube (resum; el detall és a `docs/2_guio.md`, «Anti-plantilla»)
- Cada vídeo amb guió, escenes i miniatura propis; desenllaç, arc narratiu, format de títol i Shorts que roten (YouTube jutja el canal sencer).
- Res de contingut angoixant, sang ni patiment real; res d'avatars d'IA que facin de metge; dades mèdiques correctes.

## Si alguna cosa falla
- Si `curl` a assets.vidiq.com falla (403): el domini ja no està permès; avisa el Manel (Configuració → Capacitats → afegir `assets.vidiq.com`).
- Si vidIQ diu que no hi ha canal connectat: `vidiq_connect_youtube_channel` i passa-li l'enllaç.
- Si queden pocs crèdits: aplica el «Control de crèdits» de dalt i avisa'l. No et quedis mai sense crèdits per a la veu.
