# Llargs en caricatura 2D — «Dentro de Tito»

**Estil aprovat pel Manel el 28/12/2026 (21:59: «crec que l'estil està perfecte»). No se'n proven més.** Família visual del canal Organ Drama (línia negra gruixuda, ulls enormes, colors plans), amb personatges nostres; mai copiar-ne els seus. Només per als llargs: els Shorts segueixen l'«Estil congelat».

## Fitxers
- `caric.js`: peces. Tot és SVG i cada funció torna un tros de text. `tito({...})`, `xiclet({...})`, `llanta`, `cargol`, `estomac(t,{pal})`, `pilor`, `esofag`, `oficina`, `escriptori`, `podi`, `diposit`, `rellotge`, `onada`, `cinta`, `txt`, `fletxa`, `nuvol`, `marc` (càmera).
- `escena.js`: l'escena sencera (67,6 s), un pla = una funció del segon absolut; llista a `PLANS`. `xiclet.js`: els plans de la primera prova (`ques`, `goma`, `cosi`, `fora`) i el raig.
- `render.py`: `foto 1.2,3.4 4 640` → `/tmp/foto/caric.jpg` · `video <sortida.mp4>` (≈ 2 min per minut de vídeo). `MOD` = escena que es pinta. Veus i boques: `videos/S10-dins/xiclet/` (`mix_n.wav`, `env.json`).

## Tito
- Operari: samarreta vermella, cinta groga i guants. Porter: samarreta blau fosc, ulleres fosques (`fosques` 0 = posades, 1 = abaixades) i auricular. El de fora: sense guants, a l'oficina.
- Cara: `ce` (graus; + = enfadat, − = espantat), `ces` (alçada), `lid`, `obl`, `px/py`, `pr` (pupil·la), `ulls` (mida). Al xiclet, `ce` va al revés: − = enfadat, + = espantat.
- Cos: `incl` (s'inclina), `enc` (espatlles amunt), `resp`. Mans `E`/`D`: `[x, y, colze, 'puny'|'dit'|'oberta'|'polze', gir]`.

## Regles
- Celles sempre sobre la pell, mai dins del cabell. Res davant de la cara.
- **Cada lloc, el seu color** (`PAL`): estómac rosa, cabina de l'àcid lila, porta taronja, alarma lila fosc, oficina groga.
- Cap pla quiet de més de 2–3 s: es talla a un primer pla amb la càmera (`marc` amb `z`), sense redibuixar res.
- `g()` amb pivot (`oy: -330`): el centre queda a `y − 330` sigui quina sigui l'escala.

## Un llarg sencer (007, bessons, 29/12/2026)
1. `munta.py`: talla el narrador per frases, treu pauses (≈ 0,1 s dins de línia, 0,2 s entre línies; més només abans d'un gag) i hi col·loca el diàleg. Surt `seq.json` (hora de cada frase).
2. `bessons.js`: `PL['4.4']` = pla que comença amb la frase 4.4; `PL['4.4+1.8']` = tall 1,8 s després. Cap pla de més de ≈ 3 s. Si es canvia una veu, els plans la segueixen sols.
3. `MOD=bessons python3 caricatura/render.py mira` (errors a tot el vídeo, 10 s) → `plans <de> <a> <cols> <ample>` (un fotograma per pla) → `so.py` (necessita `plans.json`, copiat de `/tmp/foto/plans_bessons.json`) → `MOD=bessons AUD=<mix_n.wav> … video <sortida>` (≈ 10 min, en segon pla).
4. Noves peces a `caric.js`: `tito({mini:1})` cos petit amb cames (`peus`, `ocell`, `globus`, `panxa`), `gros` galtes inflades, `casc`, `calb`, `cab`/`pe` per a altres persones.
- Rètols: 1–3 paraules, mai tapant ulls ni tallats per la vora; si la xifra és d'un senyal, dir-ho («SEÑALES DE DESGASTE»).

## Versió 2 (29/12, matí): el que va fer millorar el vídeo
- **Algú de dins vol una cosa i li surt malament**: cap d'obra (`J` a `bessons.js`: casc blanc `cc`, bigoti `BIG`, `by: 22`) amb un full (`Y.full`) que es va omplint i es tanca al final. No el deixis fora més de 40 s: si no té frase, fes-li una inserció muda.
- Frases que tornen: «ya no hay abajo» → «ya hay abajo»; «¿igual, igual?» → «casi».
- `llocs.js`: `sala` (les dues finestres són els ulls; `terra:1`, la del bessó de casa), `taula`, `passadis`, `cupula`, `cuina`, `full`, `telefon`.
- El diàleg s'escriu a `dialeg.py` amb la frase on va; `munta.py` el col·loca sol. Per treure un pla n'hi ha prou de posar la frase a `FORA`: els plans i els sons desapareixen amb ella.

### Tallar el diàleg (après el 29/12: el Manel va sentir veus tallades i trepitjades)
`vidiq_voiceover_generate` en mode `dialogue` torna `startSeconds` desviats fins a 1 s. Cal: 1) trobar els silencis (> 80 ms per sota de 0,004), 2) `vidiq_edit_media transcribe_media` del fitxer (1 crèdit) per saber quina frase hi ha a cada tros, 3) apuntar els trossos a `TROS` (`dialeg.py`). Al final, transcriure `voice.npy` muntada (mp4 negre + `motor/publish_media.sh` + `vidiq_video_upload`) i comparar-la amb el guió; si el transcriptor se salta un tros, es torna a passar només aquell.

## Cos del Tito: proposta DESCARTADA (29/12, el Manel: «deixem el tito com estava»)
El Manel pregunta si el cos «mola» o es redissenya una mica. Proposta a `prova_cos.js` i `docs/mostres_caricatura/cos-tito-proposta.jpg`: mateix cap; tors més petit i arrodonit, cames més llargues amb pell, mitjons amb ratlla i bambes grosses del color de la samarreta. Si diu que sí, entra al motor per al pròxim llarg (xiclet, febrer); el 007 no es torna a renderitzar.

## Versió 4 (29/12): llocs i plans estrella (`plato.js`)
- `amb('clau1 clau2', () => lloc)` a `bessons.js` canvia el fons d'un pla que feia servir `pis()` sense redibuixar-lo. Llocs: `concurs` (4 colors), `arxiu`, `alarma`, `teatre`, `control`, `escaner`, `nadons`, `pista`, `bany`, `sabata`, `adnFons`, `mobil`.
- Plans estrella: `edifici` (persiana que puja + càmera), `zoom` (capes ×7), `alba`, `reentrada`, `velocitat`, `marte`, `enlairament`. Un pla sense veu es fa allargant la pausa a `munta.py` (`P['jefe']=3.5`) i posant-lo a la cua de la frase d'abans (`PL['pizza+1.62']`).
- Pujar: x265 a 1950k (≈ 11 min per 6 min de vídeo) perquè càpiga a GitHub (< 99 MB).

## ACTUACIÓ (Manel, 1/01/2027: «els personatges no tenen gaire moviment… necessito que estigui tot molt més viu»)
Mesurat fotograma a fotograma: el 007 canviava **més** píxels que Organ Drama (sobretot càmera i talls), però els personatges es quedaven ~2 s en la mateixa postura. El moviment que compta és **fer coses**.
- Motor: `caricatura/actua.js` (`postura` = postures clau amb impuls, rebot i retard · `vida` = respira, parpelleja, parla amb el cos · `camina` · `pedals` · `sacseja`). Mostra: `caricatura/prova_fetge.js`.
- **Postura nova cada 0,4–0,8 s; ningú quiet més d'1 s**, tret d'un silenci còmic volgut. El que escolta també reacciona.
- A cada pla **passa una acció** (entra, agafa, cau, s'apaga), no només un zoom. El fons també viu (bombetes, espurnes, cables).
- Els personatges entren i surten caminant o derrapant; els objectes cauen i reboten.
- Subtítols i rètols sempre fora de la càmera (`sobre`). Dos caps no es tapen mai. El casc no es talla.
- **Caminar i córrer (1/01, queixa del Manel: «sembla que camini de costat»)**: sempre amb `camina()` de perfil (`mira: ±1`): els dos peus apunten cap on va, genolls amb dos segments, cama de darrere més fosca, un braç al davant i l'altre al darrere. Perquè no patini, `f = distància / (4 · llarg · escala)`.
- **Tronc que es doblega**: `doblec` (graus, −25..25) i `baix` (s'ajup, 0..70). `incl` inclina tot el cos com un tauló: només per caure. Cada reacció forta porta `doblec` o `baix`. Objectes a la mà: posició amb `punt()`; mans en un punt fix: `agafa()`.
- Prova del cicle: `caricatura/prova_camina.js`.
- **Salt** (1/01): sempre `bot(u, q)`; a l'aire, cames juntes i gairebé estirades. **Assegut**: de perfil (`mira: ±1`) amb `gen` (posició dels genolls) i braç de la cadira per davant; mai de cara. **Bici**: el seient, just sota el cul (y ≈ 255).
- **Música**: `docs/estudi_musica.md`.

## SECUNDARIS (Manel, 1/01/2027)
«Que no tinguin tots el mateix cabell, gesticulació ni cos»; «són les mateixes cares però aixafades o allargades».
- **Mai** fer un personatge estirant o aixafant la cara del Tito: cara pròpia amb `fa` a `K.tito` (contorn, radi i separació dels ulls, nas, celles, orelles, pestanyes). Models: `FACES` i `DONES` a `arros_llocs.js`.
- Cadascú amb cabell (`cabell`), cos (`amp`, `panxa`, `sz`), roba (`roba`) i **gest propi a cada escena** (`festa`, `MAL`): mai tots el mateix gest alhora.
- Tot això és opcional: sense aquests paràmetres el Tito no canvia.
