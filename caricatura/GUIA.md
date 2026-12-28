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
