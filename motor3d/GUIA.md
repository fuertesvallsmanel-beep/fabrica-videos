# Motor 2 — Shorts amb interior del cos en 3D (22/12/2026)
three.js dins de Chromium (sense GPU) + el Tito 2D de sempre a sobre + so sintetitzat. 1080×1920 a 30 fps. Render ≈ 15 min per Short amb 2 nuclis.

## Fer un Short nou
1. `videos/<tanda>/<clau>/short.json` (el fa `fes_json.py`: afegeix-hi la clau): `key`, `lines`, `musica`, `tito` {"línia":[["clip",guany,durada màx]]}, opcional `tempo` (1.06), `gap`, `mus_db`. Veus a `veu/N.mp3` (una per línia).
2. `python3 motor3d/render3d.py videos/<tanda>/<clau> --prep` → `tl.json` amb el temps de cada paraula (alineat amb els silencis de la veu).
3. `motor3d/shorts/<clau>.js`: `shots` i `sfx`. Copia l'estructura de `pis.js` (interior) o `avion.js` (exterior i ninots).
   - Cada pla: `{l: línia, w: 'paraula' (inici; sense accents), n: repetició, o: desfasament, name, tr: 'down'|'up'|{iris:[x,y]}, flash, punch, build({O, T, d, talk})}` → `{sc, up(lt, d)}`. `T('paraula')` = segon dins del pla en què sona. Tot depèn de `lt` (res d'estat acumulat).
   - `sfx`: `[tipus, línia, paraula, desfasament, guany]`; tipus a `so3d.py` (KIND). Si falta un so, afegeix-l'hi.
4. `--mids 0-12` (2 fotogrames per pla → `/tmp/st3/<clau>/full.jpg`) i `--stills 1.2,5`. Mira'ls TOTS abans del render.
5. Sense opcions = render sencer → `short.mp4`. `--audio` = només refà el so. Llança'l en segon pla i continua treballant.

## Peces de `kit.js`
`mk` (escena, llums cos/dia/nit/neon/calid) · `flesh` (teixit humit amb vora de llum) · `plastic` · `glow` · `tube`, `softTube` (peristalsi: `.setR(u=>radi)`), `cavern` (volar per dins d'un conducte) · `bladder`, `brain`, `kidney`, `heart`, `lungs`, `stomach` · `cells` (partícules), `drop` · `tito(O, w, bust)`, `tag` (rètol), `pin` (etiqueta amb fletxa) · a `avion.js`: `doll` (ninot 3D), `cloud`, `plane`, `pine`, `jungle`, `tile`.
Un òrgan nou: esfera deformada amb `deform` + `noise`, material `flesh`. Afegeix-lo a `kit.js` perquè serveixi per als següents.

## Personatges 3D (`persona.js`, models de `modela.py`)
Estil **joguina** aprovat pel Manel el 22/12/2026 («m'encanta») (cap gros, ulls de punt, cabell en un bloc). `persona('tito'|'juliane')`: `.pose(braços, cames, {bend,knee})`, `.walk(t)`, `.sit()`, `.cara({obert, boca, cella, pena, enfado, somriu, mira, t})`. **Prohibit l'estil semirealista** (el Manel: «una abominació»). El **Tito 2D es queda** als primers plans («té molt carisma»); el 3D, només de lluny, girant o en acció. Un personatge nou = una funció de cabell i colors a `build(...)`.

## Refer només uns plans
`--redo "nom1,nom2"` torna a dibuixar només aquests plans (1–4 min en lloc de 15). Fes-ho sempre després d'una correcció.

## Regles apreses
- **Llum** (el Manel: «es veu amb una llum rara»): llum principal blanca + contrallum del color del fons; res de reflexos liles o blaus, ni vores fosques, ni resplendor lletosa. Fons amb `soft: true`.
- No repetir la mateixa vista del mateix òrgan: màxim 2 cops; la resta, una altra càmera, un objecte (rellotge, caixes, got) o el Tito.
- Un cop o una caiguda s'ha de veure sencer: abans, contacte, deformació i rebot.
- Una paraula de `w` es busca pel principi: `w: 'a'` troba «Así». Fes servir paraules llargues.
- **Color diferent a cada pla** (groc, violeta, blau, verd, coral…): mai tres plans seguits iguals.
- Tito: bust amb `y ≈ 1980, s ≈ 1.25` (el tall de baix ha de quedar fora de pantalla); cos sencer només de cara; `mood:'shock'` obre els ulls; `talk(lt)` mou la boca amb la veu. Mai perfil, caminar ni córrer. De lluny o girant: `doll`.
- Els caps de vidre amb ulls flotants fan por: no en facis. El cervell sol, en una esfera de vidre, funciona.
- `sc.aim(...)` abans de `sc.at(...)` (les etiquetes depenen de la càmera). Subtítols a y ≈ 1.340–1.500: no hi posis res important.
- Pla de 1–2,5 s; si dura més, que hi passi una segona cosa.

## Estil (Manel, 22/12/2026, després dels pilots)
- **Res de kawaii**: cap cara, ullets ni galtes a objectes, menjar o òrgans. L'únic personatge és el Tito (i persones).
- **Mix 2D + 3D**: 3D només on llueix (dins del cos, líquids, materials reals); la resta, 2D gràfic: Tito 2D, xat (`P.bafarada`), cartells (`P.cartell`), SVG animat (`P.svg`: esquema del cos, calendari, fitxa de cas real) i tipografia gran. Alterna'ls cada 1–3 plans. Model: `shorts/chicle.js`. Objectes a `props.js`.
- **Objectes icònics**: formes simples, llises i de color viu que es reconeguin a l'instant (el xiclet hiperrealista amb plecs li va agradar menys: semblava un cervell).
- **Peces compartides** a `peces2d.js`: `fitxa` (cas real), `mano` (manòmetre), `explosio`, `vermell` (cara vermella), `suat` (gotes), `cos` (silueta), `ORG` (icones d'òrgans). A `props.js`: `chicle, chile, got, llet, vater, calendari, llengua, caca, porta, capsula, higado…`, `cartell`, `svg`, `bafarada`, `chile2d`, `capsula2d`.
- **Buits dels crits del Tito** (clip sense narrador, 1,5–3 s): posa-hi sempre un pla propi del Tito cridant (`talk(lt)`), mai deixis el pla anterior quiet.
- `w:'no'` o `'si'` agafen la primera paraula que comença així («noche», «sin»): fes servir `n` o una altra paraula.
- `--redo` refà també el pla següent (n'ensenya l'últim fotograma de l'anterior).
- Abans de programar: director d'art (1 agent Sonnet per 2–3 Shorts) i mirar el full `fps=2` sencer; vigila plans buits al principi i cartells sobre la cara.

## Via ràpida: `facil.js` (23/12/2026; la tanda S04-gener està tota feta així, copia'n l'estructura)
- `tit(l,w,nom,{bg,q,gest,pre,post,suat,zoom,punch,flash,tr,o,n,txt})` = Tito 2D · `graf(...,{bg|fons,svg,up:(v,W,d,O)=>lt=>…,txt})` = 2D SVG · `tres(...,{bg,cam,light,fes:(sc,O,W,d)=>lt=>…,txt})` = 3D. `txt: [['TEXT','paraula'|segons,{st:'b|y|r|g|n|s|sr|sy|sg',y,size,o,fins,tremola}]]`. Ajudes: `tf, surt, traca, ma2d, nuvol, microbi, bacil, llamp2d, globusVidre, zzz, ones`.
- Gestos (`gestos.js`): cap, galtes, panxa, pit, front, temples, nas, dubte, dreta, polze, no, espatlles, punys, salut. `coll` sembla que s'escanyi: no el facis servir. Varia'ls.
- **Provar abans de pagar la veu**: `python3 motor3d/tl_fals.py <clau>` (temps inventat) i `python3 motor3d/prova.py videos/<tanda>/<clau> [i-j]` → full a `/tmp/pr/<clau>.jpg`. Amb la veu: `baixa_veu.py`, `--prep`, i `prova.py` una altra vegada.
- Una veu de 700 caràcters gasta **14 crèdits**.
- Lliçons del director d'art: res per sota de y≈1300; la imatge ha de dir el mateix que la frase; una xifra d'un estudi mai s'exagera amb el dibuix (10 contra 5 quan la millora és del 12 %); una llengua, una mà d'un altre o un nervi s'han d'entendre en 1 segon (etiqueta curta si cal); la mà d'una altra persona, amb màniga i to de pell diferents; cap plànol 3D sense contrast.
- **Publicar**: `bash motor3d/puja.sh "<clau>" <tanda>` (comprimeix, mesura LUFS i puja a la branca `media`) → `vidiq_video_upload(url)` → `draft_create` (YouTube + Instagram + TikTok; títol i text a `videos/<tanda>/textos.json`) → `publish` → `motor3d/registra.py`.

## Decorats, portades i 16:9 (23/12/2026)
- **`llocs.js` + `llocs_mapa.js`**: a cada Short nou, afegeix la clau a `MAPA` (`_` = lloc per defecte; per pla: `'bany'`, `['dormitori',{nit:1}]`, `['sala',{tint:'#ff6a5a',op:.5}]`, `0` = raigs). O bé `lloc:` directament al pla. Un lloc nou = una entrada a `L` amb [fons, davant].
- `--redo LLOCS` refà només els plans amb decorat. `prova.py <dir> "pla1|pla2"` prova plans pel nom.
- **`portada.py`**: afegeix-hi (pla, fracció, línia blanca, línia groga). 2 línies curtes, promesa o pregunta, mai el títol repetit.
- Llargs 16:9: vegeu `docs/estrategia_llargs.md`.

## Motor 2.1 (24/12/2026; tanda S06-febrer: copia'n l'estructura)
S'activa amb `export const estil = 2, escala = 1;` al mòdul del Short. Els Shorts vells no canvien.
- **Fons i volum (`v21.js`)**: `fons2` (paper retallat amb profunditat; opcions del pla `fons2: 'cova'|'turons'|'disc'`), càmera 2.5D (`cam`, 0 = quieta), volum i ombra a tot el 2D (`#vol`; `vol: 0` per treure'l), icones 3D brillants `ico3(svg)`. Els números i «¡JA!» grans van en un `P.svg` a part, **sense** `#vol` (si no, el groc surt brut).
- **Gent (`peces21.js`)**: `GENT({pell,cabell,color,roba,bata,barret…})` + `mouGent`: secundaris amb l'acabat del Tito. Mai ninots-icona si la frase parla de persones. Que el tall de baix del bust no es vegi (més avall de y 1920 o darrere d'una `TAULA`).
- **Cos (`cos21.js`)**: `CAMA2`/`mouCama2` (cama amb bessó i peu), `CAMAB` (doblegada, del maluc al peu), `LLITC`+`PELVIS`+`MANTAC` (llit de dalt amb el cos sencer i zoom; vegeu `llit()` a `calambre.js`), `TALL`/`mouTall` (cap en tall amb cordes, crani i còclea), `AURIC`, `BRAC`/`mouBrac` (braç amb mà que surt de la vora del pla).
- **Cares**: `dents(T, lt, k)` (dents que petaquen), gestos nous `abrac`, `coll`, `estreny`, `copa`, `ull`, `panxell`, `estira`. Les galtes vermelles de `GENT` ja no agafen el color de la roba.
- **Zoom d'un SVG**: `v.q('svg').setAttribute('viewBox', …)` (el que retorna `P.svg` és un `div`: posar-ho a `v` no fa res i no avisa).
- **Prèvia ràpida**: `python3 motor3d/previa.py videos/<tanda>/<clau>` → `/tmp/W_<clau>.mp4` (540×960, 10 fps, amb so) i `/tmp/F_<clau>.jpg`; ≈ 2 min si l'ordinador està lliure. Fotogrames grans: `motor3d/eines/gran.py <dir> "pla:.5" …`. Render final en tanda: `motor3d/eines/tanda.sh`.
- **Porta B amb nota**: agent `sonnet` nou amb `docs/criteris_portaB.md`; es torna a cridar el mateix agent (SendMessage) fins que tot és ≥ 9. Què demanen sempre: (1) que s'entengui **sense so** en 1 s, (2) que **cap part del cos** (cama, mà) sembli solta: ha de néixer del cos o de la vora, (3) que la imatge digui **la mateixa frase** que la veu, (4) res quiet més de 2 s, (5) que el ganxo sigui l'acció, no la preparació, (6) final que enllaci amb el segon 0.

## Motor 2.2 (24/12/2026, tarda: tot S02 i S04 refets a ≥ 9)
- **Braços (el Manel: «la màniga es posa per davant del braç i queda malament»)**: tots surten de `gestos.js` → `bracSVG(z)` + `posa3(g, S, E, H, k)`: braç de dalt → màniga amb **vora plana** (el braç en surt de dins) → avantbraç **per davant** → colze marcat. Ho fan servir els `gest`, `bras/posaBras`, `COLZE`, `BRAC/mouBrac` (`MANIGA`+`maniga`) i, amb la mateixa idea, `motor/tito_body.js`. **Mai dibuixis una màniga amb un traç de punta rodona (`stroke-linecap="round"`)** ni un braç a mà: fes servir aquestes peces. Full de prova de tots els braços: `motor3d/shorts/_brac.js` (`gran.py videos/_v21/_brac g_cap:.6 …`); mira'l en gran cada cop que toquis un braç.
- **Gest nou `corre`** (punys que alternen). `badall(T, k)`: badall de debò.
- **Peces noves a `peces21.js`**: `BOCAG` (boca gegant), `ORELLAG` (orella gran), `TORAX/mouTorax` (pulmons + diafragma que puja i baixa), `CERV` (cervell de perfil), `VIES(id, {dins})` (cap de perfil en secció: `dins` hi posa el que vulguis, coordenades de la secció), `CALEN`, `CO2`, `VAPOR`, `TERMO`. Abans d'afegir-hi un `export`, `grep` del nom: un nom repetit trenca totes les pàgines, també les que s'estan renderitzant.
- **Recepta per pujar un Short vell de nivell**: `export const estil = 2, volSvg = 1, escala = .75` → llegir `docs/revisions/<clau>.md` → refer els plans marcats: el Tito en un lloc (`lloc:`), fons `fons2: 'cova'` als gràfics, rètols a y = 215, una acció que passa de debò a cada pla (no una icona quieta), primer fotograma amb rètol, i un últim pla de 0,5 s igual que el primer (bucle).
- **Plans que funcionen**: aparcament dins del cervell (`cafe`), avantbraç gegant amb pèls que s'aixequen (`gallina`: `AB/mouAB`), persona asseguda en secció amb el nervi (`pierna`: `SEU/mouSeu`), amic que surt de darrere el sofà (`cosquillas`: `amicPre/amicMans`), Tito de cos sencer amb la mà al flanc (`flato`: `mal`).

## Motor 2.3 (25/12/2026: braços, mans i torsos; tot S02, S05 i S04 refets)
El Manel ho va dir clar: «els braços continuen buguejats, la màniga es posa per davant del braç». Regles:
- **Els braços del Tito, sempre amb `bras` + `maPx` + `posaBras`** (`{ T: q, colze: [x, y], costat: -1 }` per a l'esquerra de la pantalla): la màniga curta surt de l'espatlla i el braç queda sota. **Mai `BRAC(..., { roba: '#FF3B6B' })` si es veu el Tito**: dibuixa una màniga llarga a mig avantbraç. `BRAC` és per a mans soltes en un primer pla (la màniga, a la vora del quadre) i per a altres persones.
- **Posa sempre `colze`** i que es vegi dins del quadre (y ≤ 1850): sense colze visible, l'avantbraç sembla un pal que surt del no-res. Un avantbraç gegant en primer pla necessita l'espatlla i el braç darrere (exemple: `gallina`, plans `canço` i `final`).
- **La mà ha d'agafar l'objecte**: bolígraf, bastonet o canica entre els dits (l'objecte dibuixat *abans* que la mà, o a la punta dels dits), mai surant davant del palmell. El que va dins d'una orella o una boca ha d'entrar-hi.
- **`GENT` ja allarga el tors per sota** del bust: cap persona no pot quedar tallada dins del quadre. Si el Tito és a `y < 1920`, abaixa'l o apuja `s`.
- Gent que toca el Tito: els dos braços surten del costat on és la persona.
- Els rètols no tapen el cap (en plans de cos sencer, `s` ≤ 1.48) i els cartells amb text han de quedar **sencers** dins del quadre quan s'aturen.
- Gest nou `plora` (dos punys sota els ulls); `ull` només per assenyalar o tapar un ull.
- **Abans de renderitzar**: `python3 motor3d/prerevisio.py videos/<tanda>/<clau>` fa un full amb 1 fotograma per pla; mira'l i passa'l al revisor. Estalvia la meitat de les voltes: gairebé tots els errors greus (braços, talls, textos) ja s'hi veuen.
- Mentre renderitza, no facis proves: cada full de proves alenteix la cua (un Short triga 9–10 min sol i fins a 19 amb proves).

## Llargs 16:9: lliçons del 007 (25/12/2026)
- **Dos protagonistes = pantalla partida** (`dosTitos`): un color per personatge (`titoE` = blau) i rètols ESPACIO | TIERRA. Funciona per a qualsevol comparació.
- **Els `id` de l'SVG no poden ser `st`, `vg`, `gr`, `fl`, `sub`, `hud`, `v` ni la classe `gl`**: `short.html` ja els fa servir i els amaga sense avisar (la flama del coet no es veia).
- `W('es')` troba la primera paraula que **comença** així («espacio»): comprova el número d'aparició (`n`).
- `pose: { hF: [x, y], hB: [x, y], bF, bB }` del Tito de cos sencer = **posició de la mà** respecte de l'espatlla (x 150 = braç obert), i `bF: -1, bB: 1` = colze avall.
- Full ràpid de tots els plans: un script que fa 2 fotogrames per pla amb 2 processos triga 1 minut per a 101 plans. Fes-lo sempre abans del render (58 min).
- Cap pla no pot començar buit: el primer objecte entra abans de 0,1 s.

## Petits drames amb diàleg (26/12/2026; tanda S07-prova: copia'n l'estructura)
- `drama.js`: `titoD` (Tito amb roba pròpia i `mans` que agafen coses), `avia`, `duo` (l'àvia i el Tito al mateix pla), `CREU/OK/pica`, `GOTA`, `zoom`, `tenyeix`/`ROBA`. Cada línia de `short.json` porta `qui` (N narrador, T Tito, A àvia): la boca i el color del subtítol surten sols.
- Errors que ha caçat la Porta B: mans que tapen la cara o la boca de qui parla (deixa-les a x < 200 o x > 940, o per sota de y 1.370); objecte sense mà que l'agafi; rètol que tapa la cosa que salta; tres targetes seguides sense cap persona (intercala un pla del Tito); zoom que talla una comparació; fletxa que surt abans que el cos sigui al seu lloc.
- El primer fotograma s'ha d'entendre **sense so**: la part del cos sencera i reconeixible (genoll amb pantaló, no un monyó), l'objecte culpable a la vista i moviment ja en marxa.
