# Shorts propis (decidit amb el Manel el 6/12/2026)
(Part del protocol de CLAUDE.md; llegeix-la quan facis Shorts.)

**Per què**: a les 2 primeres setmanes els Shorts fan ≈ 1.000 vistes cadascun i els vídeos llargs ≈ 5; però els Shorts retallats del llarg no tenen ganxo propi i converteixen 1 subscriptor per cada 1.000 vistes. A partir d'ara **cada Short és un mini-episodi propi**: guió, veu, ganxo i animació fets per a ell, en vertical natiu, amb ritme de TikTok.

## Calendari alternat
- **Setmana de Shorts** (la primera: dissabte 12/12): **5–7 Shorts propis**, cap vídeo llarg. Cobreixen un Short cada dia a les 22:00 UTC (de diumenge a dissabte).
- **Setmana de llarg** (la primera: dissabte 19/12, publicat el dimarts 22/12): 1 vídeo llarg + **3–4 Shorts propis** del mateix tema (poden reaprofitar escenes del llarg, però amb guió, veu i muntatge propis; mai un retall).
- Si una nit no acaba, la de diumenge continua els Shorts que faltin (`registre.md`).

## Com és un Short propi (35–60 s; 1 de cada setmana pot provar 60–90 s)
1. **Segon 0 = acció**: comença al mig de l'acció, mai amb una presentació. El Tito ja està caient, cremant-se, flotant, congelant-se… i un text gran de ganxo amb el seu nom («Tito lleva 3 minutos sin respirar»). Cop de so a l'entrada.
2. **Segons 1–4: la pregunta o el risc** que obliga a quedar-se («¿Cuánto aguanta?», «A los 15 segundos… se apaga»).
3. **Cos**: plans de 2–4 s, un canvi de pla o d'acció cada 2 s, zoom a cada xifra, el Tito reaccionant (cara, gest, so) a cada gir. Res de pantalles quietes.
4. **Gir final + bucle**: un gir o un *cliffhanger* que torna al primer fotograma («…y eso que solo era el minuto 1»), o el final d'una sèrie («Parte 1/3 · mañana, la 2»).
5. **Subscripció**: l'últim segon, l'adhesiu «Experimento N · Suscríbete para ver si Tito sobrevive» (1 s, sense veu).
6. **Comunitat**: 1 de cada 2 Shorts acaba amb una votació a pantalla i a la descripció («Comenta FRÍO o FUEGO: el más votado se lo hacemos a Tito») i el resultat es compleix de veritat més endavant (dir-ho en pantalla: «Lo pidieron ustedes»).
7. **Sèries**: almenys 1 sèrie de 2–3 parts per setmana (p. ex. «Tito sin aire · parte 1/3»), publicades en dies seguits, perquè la gent torni i se subscrigui.

## Duo amb dues veus (el Tito parla de debò)
- **Narrador** (el científic, humor sec): Francisco `EK54is7sa3aPFLD9BwCC`.
- **Tito**: la veu triada pel Manel (vegeu CLAUDE.md, «Veu del Tito»). Frases curtes i reaccions («¿Seguro que esto es legal?», «¡Hace frío, eh!»), 2–4 per Short, mai res mèdic.
- Cada línia de `video.json` porta `speaker: "narrador" | "tito"`. Fes **una sola crida de veu per a cada veu i per a tota la setmana** (totes les línies del narrador de tots els Shorts en una crida; totes les del Tito en una altra; ≤ 50 línies per crida), així l'arrodoniment als 1.000 caràcters gairebé no costa. vidIQ retorna l'`audioUrl` de **cada línia**: el motor munta `voz.mp3` de cada Short concatenant les línies en ordre amb les pauses (feina única al motor el 12/12: `render_video.py` ha d'acceptar `speaker` i `line_audio` per línia).
- Al vídeo llarg també: el Tito diu en veu les seves 3–5 frases (abans eren només bafarades).

## Producció (per gastar poc)
- Guions de tots els Shorts de la setmana en un sol fitxer `videos/SNN-setmana/shorts.json` (un objecte per Short amb les seves línies i escenes), revisats per **una sola** Porta A (Sonnet) per a tota la tanda.
- Escenes **verticals natives** (vegeu `docs/3_produccio.md`), GSAP, moviment cada 2 s. Reaprofita la biblioteca d'escenes, però cada Short ha de tenir com a mínim **1 escena o pla nou** i la seqüència no es pot repetir entre Shorts.
- Música: `marca/musica_shorts.mp3`; efectes de so a cada acció (són la meitat del ritme a TikTok).
- Revisió visual: un sol full de contactes per a tots els Shorts (1 fotograma cada 3 s, 180 px).
- Crèdits: ≈ 28 per cada 1.000 caràcters de veu; una setmana de 7 Shorts ≈ 150–200 crèdits.
