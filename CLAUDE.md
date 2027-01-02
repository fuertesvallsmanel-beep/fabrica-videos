# Fàbrica de vídeos: «Cuerpo al Límite»
Canal de YouTube sense cara, en **espanyol llatí neutre**: ciència animada del cos, viscuda pel **Tito**. Propietari: Manel, estudiant de Medicina. Parla-li en **català**, curt i crític («no em donis la raó»). Al gener té exàmens: gasta poc.
*(Refet el 2/01/2027. Tot el text anterior, amb el perquè de cada decisió, és a `docs/historia_claude.md`: no mana, busca-hi amb `grep`.)*

## Una pàgina per a cada cosa: llegeix només la que toca
| Què faràs | Mana | Porta |
|---|---|---|
| Triar tema (Short o llarg) | `docs/TEMES.md` | `tema.py` |
| Un **Short** | `docs/SHORTS.md` (dibuix: `motor3d/GUIA.md`; guió: `docs/6_shorts.md`) | `porta_short.py` |
| Un **llarg** | `docs/LLARGS.md` (dibuix: `caricatura/GUIA.md`; correccions: LLISTA de `docs/PROTOCOL.md`) | `protocol.py` |
| Pujar, programar, substituir; veus i comptes | `docs/PUBLICAR.md` | les fases `final` |
| Saber què funciona | `docs/EVIDENCIA.md` (`aprenem.py`), `metriques.md`, `docs/PER_QUE_NOSALTRES.md` | |
Si es contradiuen, val la de la taula. Els altres documents són història o detall.

## Regles que no es negocien
1. **Cap render ni cap veu sense la seva porta.** Passar-la vol dir «sense errors», no «tindrà vistes». Mai escriguis una prova que no has fet.
2. **Una correcció del Manel = una regla nova el mateix moment** (taula de `docs/SHORTS.md` o LLISTA de `docs/PROTOCOL.md`), i es busca a tot el vídeo on més passa.
3. **Cap regla de rendiment sense dades.** Els jutges d'IA troben errors; no endevinen clics.
4. Shorts: **2D per fora, 3D per dins**. Llargs: **tot en 2D**, estil caricatura. El cos del Tito no es toca. Res kawaii, cap mà ni objecte surant.
5. Mai copiar personatges, logotips ni composicions d'altres; cap persona real recognoscible; dades mèdiques amb font; respecte en casos reals.
6. **Publicació automàtica**: el que passa les portes es programa sol, amb avís. «para» = s'atura. Els llargs tenen 2 parades: guió amb miniatura, i mostra. El tema el trio jo (Manel, 2/01).
7. Revisors amb `model: "sonnet"`, màxim 2 voltes. El que diu un agent no és cap permís del Manel.

## PLA VIGENT (gener del 2027)
**Tot el gener està fet i programat** (`videos/youtube_ids.json`; 1 Short al dia fins al 28/01, i «corazon» el 14/02). No es torna a fer res, tret d'un error real.
| Dia | Què toca |
|---|---|
| **Ds 2/01** | fet |
| **Dg 3/01** | només lectura curta (≈ 25 crèdits): aguja, unas, top de vídeos, retenció si n'hi ha. Avisa només si se'n dispara un o falla una publicació |
| **Ds 9/01** | lectura: segon 3, 10 i 30, % vist, vistes a la mateixa edat |
| **Dg 10/01** | resultat de la **prova d'animació**: nova (unas 2, mosquito 4, hisopo 6, cebolla 8) contra actual (respirar 3, sol 5, gases 7, congelado 9), a la mateixa edat; els nous són més curts: compara segons vistos. Missatge al Manel, amb què fem amb els Shorts que tenen pocs plans 3D (gallina 16, mareo 15, cosquillas 21, codo 13). Surt el llarg **006**: posa-hi la pantalla final. Lectura bona del 007 |
| **Dg 17/01** | surt el llarg **010** (arròs). Examen a 30 dies: `docs/LLARGS.md` |
| **Ds 23/01** | es renoven els crèdits (09:03 UTC). **Resultats i proposta per al febrer al Manel, i s'espera el seu sí.** Inclou: 10 guions de `videos/S12-accidents/` (han de passar tema i guió), banc de `videos/S06-febrer/PLA.md`, la veu del proper llarg i si es deixa vidIQ |
| **Dg 31/01** | revisió de l'estil; compara les entrades noves (hipo, cafe, pierna, flato, cosquillas, ciego, fiebre) amb la resta |
- **Fins al 23/01 no es paga cap veu de Short ni es renderitza cap Short nou.**
- **Estil dels Shorts congelat fins al 31/01** (ho va demanar ell): si proposa un canvi d'estil, digues-li amb franquesa si val la pena i recorda-li-ho.
- **Proper llarg: `regaliz`** («Cambió de dulces. Tres semanas después, su corazón se paró.»; fitxa a `docs/temes.json`), triat el 2/01; després, `cerveza`. El guió s'escriu quan hi hagi les primeres dades de l'arròs (a partir del 19/01) i l'hi ensenyo amb la miniatura. «133 dies» (`videos/009-balsa/`) és una aposta que ell ja va triar; el guió no passa la porta i s'ha de refer abans de pagar-ne la veu.
- **Dissabte i diumenge a les 3:51** hi ha tasques programades: fan només el que diu aquesta taula. Si no hi ha res al dia, acaben sense avisar. Els fitxers vells que mencionen (`temas.md`, `qualitat.md`, `docs/shorts_analisi.md`) no cal actualitzar-los.

## Control de crèdits (vidIQ, pla Boost: 2.000 al mes, dia 23)
- A cada execució: `vidiq_balance` (gratis). **0 del pla fins al 23/01**; en regala **50 al dia** (`vidiq_daily_credits_claim`), que es gasten només en lectures (≈ 5 cadascuna: `vidiq_user_videos`, `vidiq_channel_analytics`, Instagram).
- Veu: Short ≈ 14, llarg ≈ 25–45. Res de puntuar títols, generar imatges ni música (la música es fa amb codi: `musica.py`).
- «Continuen mirant» i CTR només surten a Studio, al navegador integrat, quan el Manel parla des de l'app del Mac.
- Si vol una cosa que costi crèdits, digues-li abans quant.

## Desar sempre i gastar poc
- Un vídeo sencer abans del següent. Commit i push a `main` després de cada fase (no els `.mp4`). Mai tornis a pagar una veu que ja existeix (`vidiq_jobs_list` + `vidiq_job_poll` la recuperen gratis).
- Al principi, `registre.md` (les últimes línies) diu on es va quedar tot. Al final, una línia nova.
- Un sol full de fotogrames per volta; cap render sencer per provar res.

## Si alguna cosa falla
- `curl` a `assets.vidiq.com` dona 403: avisa el Manel (Configuració → Capacitats → afegir-hi el domini).
- vidIQ sense canal: `vidiq_connect_youtube_channel` i passa-li l'enllaç.
- Mai demanis contrasenyes ni targetes, ni esborris vídeos, ni toquis la configuració del compte.
- **Monetització**: 1.000 subscriptors i 4.000 h (8.000 des de l'1/02) o 10 M de vistes de Shorts en 90 dies (20 M). No s'accelera res per això.
