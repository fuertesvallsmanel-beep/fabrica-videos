# Fàbrica de vídeos — «Cuerpo al Límite»

Canal de YouTube en **espanyol llatí neutre**, sense cara, de divulgació científica animada:
*«¿Qué le pasa a tu cuerpo / a tu cerebro si…?»*. Propietari: Manel (estudiant de Medicina, UAB).
Parla-li en **català**. **Publicació automàtica (Manel, 19/12/2026)**: no cal el seu «OK»; el que passa les dues portes de qualitat es programa sol i se li envia un avís informatiu (si diu «para», es desprograma).

**Marca (aprovada el 25/11/2026, guia a `motor/DISSENY.md`):** cada vídeo és un *experimento* que viu el **Tito**, el voluntari (dibuix propi a `motor/tito.js`); paleta «Cobalto pop»; tipografia Bricolage Grotesque; elements fixos: fitxa `experimento` amb número, medidor «Límite», modo escáner, segell `veredicto` (Mito/Ciencia) i final «¿Qué le hacemos a Tito la próxima?». **Nínxol (22/12/2026): «¿Cuánto aguanta tu cuerpo?»**, coses de cada dia i pocs extrems (les dades van desmentir la norma vella de no fer temes quotidians).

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
**Especials de temporada amb humor (Manel, 19/12/2026)**: per a dates assenyalades (Nadal, Cap d'Any, Sant Valentí, Halloween…), 1 Short especial amb el Tito disfressat, humor i flow TikTok, dins dels 3 de la setmana i publicat el dia abans o el mateix dia. Cap d'Any: «Doce uvas» (guió i veu fets), publicat el 31/12, tot de zero amb el Motor 2 (Nochevieja, rellotge de campanades, raïms, confeti, focs artificials; director d'art fins a 2 voltes, tot ≥ 9). Els especials són els Shorts estrella: hi va l'esforç de la setmana.
**PLA VIGENT: «¿CUÁNTO AGUANTA TU CUERPO?» (Manel, OK 22/12/2026; substitueix el PLA DEL CONSELL i la nota de la setmana del 26/12).** Anàlisi i dades: `docs/estrategia_nadal_2026.md`.
- **Què fem**: Shorts verticals de **45–70 s** sobre situacions que **tothom ha viscut** (aguantar el pipí, un estornut, el picant, la pastilla sense aigua…) + pocs extrems que funcionen (caure d'un avió, òrgans que et poden treure). Mateixa marca i mateix Tito. Fets amb el **Motor 2** (`motor3d/`, interior del cos en 3D): **llegeix `motor3d/GUIA.md` abans de res**. El motor vell (`motor/`) només es fa servir per a llargs.
- **Fórmula obligatòria** (`docs/6_shorts.md`): 2a persona, promesa abans del segon 5, **cap quiz, targeta, compte enrere ni pausa**, canvi de pla cada 1,5–2,5 s, un sol fil causa→efecte, analogies quotidianes, un cas real amb font, humor, final en bucle o «mándaselo a ese amigo que…». Una veu (Francisco) + crits curts del Tito (`marca/tito_veu/`, gratis).
- **Tanda del 26–31/12 (`videos/S02-aguanta/`): TOTS 11 fets, revisats i PROGRAMATS** (`esborranys.json`): 26/12 pis i avion · 27/12 chicle i picante · 28/12 caca i estornudo · 29/12 organos i pastilla · 30/12 caida i rayo · 31/12 uvas. **No s'han de tornar a fer.** El dissabte 26 i el diumenge 27 no hi ha res a produir d'aquesta tanda.
- **Tanda de gener (`videos/S04-gener/`): TOTS 21 fets i PROGRAMATS** (`esborranys.json`): 1 al dia, de l'1/01 (15:00 UTC) al 21/01 (18:00 UTC). El 24/12 es va canviar l'ordre per retenció (respirar 3/01, sol 5/01, hipo 11/01, pierna 19/01) i es van refer els segons 6–14 dels més fluixos. **No s'han de tornar a fer.**
- **Especials S05 (`videos/S05-especials/`, demanats pel Manel el 23/12)**: «superpoderes» (doomsday) 24/12 17:00 UTC · «multiverso» 25/12 15:00 UTC · «dos ADN» 25/12 20:00 UTC. Cap personatge, nom de pel·lícula ni logotip. Fets i programats. Serveixen de prova: si passen de la mitjana, repetir la fórmula «ciència contra ficció».
- **Banc de febrer (`videos/S06-febrer/PLA.md`)**: 28 guions escrits i amb fonts, **només text**. Es trien després de les dades del 3/01; cada un necessita una Porta A independent **abans** de pagar la veu (≈ 14 crèdits per Short). Amb data: eclipse 4–5/02, hielo 5–8/02, carnaval 10/02, placaje 13/02, corazon 14/02.
- **Tito corregit (23/12/2026)**: a `esborranys.json`, els que porten `"tito": "corregit"` ja estan substituïts a YouTube, IG i TikTok. **Els que no el porten s'han de refer** (render, puja, `draft_update` ×2, `publish`, `apunta.py`). Mai un objecte surant ni una mà sense braç.
- **Portades dels Shorts** (`motor3d/portada.py` → `portada.jpg`; branca `portades`): YouTube en deixa posar unes 12 al dia (`vidiq_update_video_thumbnail`, 5 crèdits). Les que falten són a `v2.json` (`portada: false`): posa'n fins que digui «temporarily limiting» i continua l'endemà.
- **Després de comprimir o pujar res, compara la durada** amb l'original (`ffprobe`, i `vidiq_user_videos` a YouTube): el 23/12 el llarg es va pujar tallat a 2:52 perquè la compressió va superar el temps límit. Els fitxers > 100 MB no caben a GitHub: HEVC (`libx265 -preset fast -b:v 2150k -tag:v hvc1`), sempre en segon pla.
- **Llargs**: estratègia i fórmula a `docs/estrategia_llargs.md`. El 005 («30 días sin bañarte») està fet i programat (`videos/005-sin-banarse/`). El 006 («30 días en la cama», `videos/006-sin-levantarse/`) és el de gener: estat a `registre.md`. No en facis cap més fins que hi hagi dades d'aquests dos.
- **Estil (23/12/2026, demanat pel Manel)**: el Tito sempre en un **lloc real** (`motor3d/llocs.js`: bany, cuina, dormitori, sala, oficina, carrer, ascensor, consulta, piscina, cotxe), mai més sobre raigs de color tret d'un cop o un ensurt; enquadraments que canvien; els raigs, com a màxim a un 40 % del temps.
- **Dissabte 2/01 i diumenge 3/01**: només dades (vistes, % vist, retenció al segon 3, 10 i 30) i comprovar que la cua de gener està programada; al gener el Manel té exàmens: les tasques gairebé no gasten.
- **Regla de decisió (3/01)**: si 3 dels 10 passen de 5.000 vistes → continuem i més; si cap arriba a 1.500 → el problema és animació, veu o arrencada: canvia-ho **abans** de fer-ne 20 més i digues-ho al Manel.
**Dues nits (Manel, 28/11/2026)**: la feina es parteix en dues tasques programades perquè cap execució s'aturi pel límit d'ús.
- **Dissabte 3:51**: crèdits, revisió de rendiment (i 0b si toca) i la feina de la setmana segons el PLA VIGENT. Missatge al Manel amb el que estigui fet.
- **Diumenge 3:51**: primer, acaba el que el dissabte hagi deixat a mitges (mira `registre.md`). Després, els Shorts que el PLA VIGENT posi al diumenge. Si no falta res, acaba sense fer res i sense avisar el Manel. No repeteixis la revisió de rendiment.
1. Crèdits (`vidiq_balance`) → quants vídeos toquen. 2. Revisió de rendiment (`docs/0_revisio.md`) i, el primer dissabte del mes, exploració (0b).
3. Temes de `temas.md` → guió (`docs/2_guio.md`) `video.json` amb intro divertida de 15–25 s, **la majoria del vídeo fet de zero per al tema** (≥ 6 escenes noves i ≥ 60 % del temps en pantalla; la resta, variades), ritual fix, bafarades del Tito, plans de 5–7 s, 6:30–9:00 (6.000–8.000 caràcters).
4. **Porta A** (`docs/5_qualitat.md`): agent revisor del guió, tots els punts ≥ 8 (abans de gastar crèdits de veu).
5. Escenes noves al motor (GSAP a `fx.js` / llocs a `escenas.js`) → `qa.py` a 0 problemes → fotogrames de prova i full de contactes mirat.
6. Veu → render (`docs/3_produccio.md`) (pauses de 0,5 s automàtiques) → `so.json` ≥ 9,5 dB → miniatura → Shorts.
7. **Porta B**: director d'art (agent separat) ≥ 8 a tot + revisió B (el mateix full de contactes, àudio, Shorts, miniatura a 320×180). El que falla es corregeix al motor, no només al vídeo, i s'apunta a `qualitat.md`.
8. Pujar → esborranys → **programar directament** (`docs/4_publicacio.md`, publicació automàtica) → avís informatiu al Manel → commit.

**On és el detall** (no ho llegeixis tot de cop; cada fitxer just abans del seu pas):
- `docs/0_revisio.md` — revisió de rendiment (pas 2), exploració del primer dissabte (0b), avaluació del 23/01/2027 (0c), Programa de Socis, afiliats.
- `docs/2_guio.md` — temes i guió: durada, intro, ritual, duo narrador–Tito, rigor, escriure per a la veu, catàleg d'escenes, ≥ 6 escenes noves, títol i miniatura, **anti-plantilla**.
- `docs/3_produccio.md` — veu, prova visual i `qa.py`, render, miniatures, Shorts, compressió i pujada.
- `docs/4_publicacio.md` — esborranys (horaris, descripció, IG/TikTok), missatge al Manel i OK, desar.
- `docs/5_qualitat.md` — Revisió A (guió), director d'art, Revisió B, millora contínua i skills del plugin.
- `motor3d/GUIA.md` — **Motor 2 (Shorts en 3D)**: com es fa un Short, peces, errors a evitar.
- `docs/6_shorts.md` — Shorts: fórmula de guió, retenció i portes de qualitat.
- `motor/DISSENY.md` — guia visual, abans de fer escenes.

## Normes de YouTube (resum; el detall és a `docs/2_guio.md`, «Anti-plantilla»)
- Cada vídeo amb guió, escenes i miniatura propis; desenllaç, arc narratiu, format de títol i Shorts que roten (YouTube jutja el canal sencer).
- Res de contingut angoixant, sang ni patiment real; res d'avatars d'IA que facin de metge; dades mèdiques correctes.

## Si alguna cosa falla
- Si `curl` a assets.vidiq.com falla (403): el domini ja no està permès; avisa el Manel (Configuració → Capacitats → afegir `assets.vidiq.com`).
- Si vidIQ diu que no hi ha canal connectat: `vidiq_connect_youtube_channel` i passa-li l'enllaç.
- Si queden pocs crèdits: aplica el «Control de crèdits» de dalt i avisa'l. No et quedis mai sense crèdits per a la veu.
