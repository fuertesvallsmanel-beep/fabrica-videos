> **Superada (28/12/2026, 21:40)**: el Manel vol els llargs en caricatura tot en 2D. Fes servir `caricatura/` (vegeu CLAUDE.md, «Llargs»). Això queda de referència.

# «Dentro de Tito» — com es fa una escena de llarg amb història

Prova feta el 28/12/2026: `videos/S10-dins/xiclet/` (67,6 s, no publicada). **Cap llarg sencer fins que el Manel digui que sí**; amb crèdits, a partir del 23/01.

## L'estil (Manel, 28/12: «no m'agraden els humans que semblin de joguina», «una barreja… si fas el 3D fes-lo molt bé»)
- **Personatges dibuixats (2D), món en 3D.** Sense excepcions: el Tito és l'original (`motor/tito.js`), i l'intrús i qualsevol cosa amb cara també són 2D. En 3D es veien rars (cervell, joguina).
- **Contorn blau fosc, net i només per fora** dels personatges (`TINTA`, el mateix gruix per a tots). El món no porta contorn.
- **Món 3D**: plecs suaus com seda, plàstic brillant net, colors que canvien (magenta → lila → blau), llum de bombetes. Res de brillants dentats ni ombres negres sota els mobles.
- **Mai cossos sencers**: el Tito és un bust i sempre va darrere d'alguna cosa (taula de control, faristol, el xiclet) o tallat pel quadre.
- Descartat el 28/12: ninots 3D (`mini.js`), tinta sobre 3D (`cartoon.js`), òrgans amb cara.

## El format
- Dins del Tito hi treballen **més Titos**: només canvien l'uniforme i la credencial (`placa: ['ESTÓMAGO','TITO 07']`). A cada episodi hi arriba un **intrús** (avui, el xiclet). Episodi nou = 1 intrús + 1 lloc + 1 uniforme.
- Cada pla canvia la situació i s'ha d'entendre sense so. Mentre algú parla, fa alguna cosa.

## Ordre de feina
1. **Guió** amb frases curtes i cada dada amb font.
2. **Veus**: vidIQ `vidiq_voiceover_generate` amb `dialogue` (1 crèdit per 100 caràcters i torna l'hora exacta de cada frase; molt més barat que `scriptLines`). N Francisco · A Antonio · C (intrús) Roger · P (porter) Brian.
3. `veus.py` (talla) → `munta.py` (hora de cada frase `T`, `tl.json`, `env.json` amb el volum per moure la boca).
4. **Plans** a `motor3d/shorts/<clau>.js`: `{l:0, w:<segon absolut>, name, build()→{sc, up(lt,d)}}`, tot amb el temps absolut i `kf(t,[t0,v0],[t1,v1,corba])`.
5. **Fotos** abans de res: `python3 motor3d/eines/foto.py <dir> 1.0,2.9,17 4 640` → `/tmp/foto/<clau>.jpg`. **Ensenya-les al Manel abans de renderitzar un estil o un personatge nou.**
6. `python3 motor3d/render_llarg.py <dir> --baix` (prèvia a 10 fps, ≈ 6 min per minut) i mirar-la a 3 fotogrames per segon.
7. `python3 motor3d/render_llarg.py <dir>` (sencer, ≈ 25 min per minut; `--redo nom1,nom2` refà només aquells plans).

## Peces
- `titopla.js`: `titopla({placa, roba:'peto'|'negre', guants, ulleres, fosques, seed})`. `a.set(t,{p, s, yaw, pitch, hx, hy, hr, uo, iris, gaze, bl, br, boca, E, D, gog, neg, sua, gola, blush, mood, llum})`: cara com a `viu.js`; `E`/`D` = mans `[x, y, gir, 'puny'|'dit'|'oberta'|'plana'|'polze', invers, colze]` en coordenades del bust 400×600. `punt(a,x,y)` = punt del dibuix en el món. `pinta3(sc)` un cop per escena.
- `xicletpla.js`: `xiclet()`, `llanta()`, `cara()` (ulls de mandra, per a intrusos nous) i `pla()` (qualsevol dibuix en un pla que mira la càmera). `davant`: quant s'avança perquè el terra no el talli.
- `llocs3.js`: `estomac()`, `consola()` (canó: `apunta`, `palanca`, `agulla`, `nivell`), `faristol()`, `porta()`, `rellotge()`, `onada()`, `esofag()`, `oficina()`, `metre()`… i `ric(sc)` = acabat del 3D.

## El que va demanar el director d'art (28/12) i ja és norma
- **El fet clau, en primer pla i sencer** (la bombolla, el xiclet volant, glup). Si cal explicar-ho amb la veu, el pla està malament.
- **Cap pla de diàleg de més de ≈ 2 s sense tallar o sense acció.** Una frase es pot il·lustrar amb un gag (la llanta).
- **La regla es demostra amb el cos**: 2 cm al costat del forat de 2 mm, xoc, rebot.
- Rètols dibuixats (`rotul`, `fletxa`): pocs i només per a xifres o sorolls.
- Res davant de la cara. L'escuma tapa el personatge, no la pantalla.

## Errors ja comesos
- Un pla dibuixat davant d'un terra corbat queda tallat per baix → `davant`. · L'estat d'una peça (porta oberta) passa d'un pla a l'altre → posar-ho a zero a `comu`. · Dues frases no es poden trepitjar (`munta.py` ho comprova). · Els efectes de so de vidIQ no es poden baixar des d'aquí: se sintetitzen a `so.py`.
