# TEMES: com es tria de què va un vídeo (Manel, 2/01/2027, 12:40: «perquè han de ser de menjar? necessitem un protocol per triar temes també»)
**Mana per a Shorts i llargs.** Cap guió no comença sense un tema que hagi passat per aquí. Les dades són a `docs/temes.json`; `python3 tema.py` les comprova i les ordena.

## 1. Han de ser de menjar? No
Ho havia dit mirant un sol canal petit. Amb 103 casos del Chubbyemu en anglès i 31 del seu canal en espanyol (títols i vistes, 2/01/2027; les etiquetes les he posat jo llegint el títol):
| Tipus de cas | Anglès: mediana (n) | Espanyol: mediana (n) |
|---|---|---|
| **Excés d'una cosa quotidiana** (12 begudes energètiques, 150 llaminadures) | 4,5 M (27) | **290 k** (9) |
| Menjar passat o contaminat | 4,2 M (15) | 176 k (6) |
| Hàbit, esforç o accident, sense menjar | 3,8 M (13) | 118 k (7) |
| Malaltia o misteri | 3,8 M (18) | 50 k (1) |
| Producte, fàrmac o químic | 3,0 M (30) | 190 k (8) |
- La diferència entre menjar i no menjar **no és clara** (4,5 contra 3,6 M; p ≈ 0,14: pot ser atzar). Els dos més vistos en anglès (15 M) i el més vist en espanyol (2 M) **no són de menjar**.
- El que tenen en comú (descripció, no prova: els que fallen també en tenen): **cosa quotidiana + se'n passa o fa una cosa «normal» + un òrgan que falla**.
- Els nostres Shorts disparats (estornut, òrgans, insecte a l'orella, pastilla): cap és de menjar.
- **Què pronostica i què no** (provat el 2/01):
  - **Sembla que sí: la demanda provada.** Els mateixos 25 casos en anglès i en espanyol van junts: correlació 0,60 (p 0,002). Els que triomfaven en anglès fan una mediana de 259 k en espanyol; els altres, 97 k. Per això val doble. És una hipòtesi: és el mateix autor traduint-se; que un tema d'altri ens funcioni a nosaltres encara no ho sabem.
  - **No: un jutge d'IA mirant títols.** Dos jutges cecs van ordenar 28 llargs d'aquell canal: correlació 0,07, com tirar una moneda. Amb els nostres 17 Shorts, 0,36 (encerten 3 dels 5 millors). Serveixen per saber si un títol **s'entén**, mai per triar tema.
- **Onada de còpies**: l'estornut que trenca la gola tenia 12 Shorts en espanyol de l'últim mes, tots d'1 a 5 k vistes. Un cas famós a la premsa pot estar cremat: es mira sempre abans.
- Límits: és un sol autor, amb la seva gent; no compta la miniatura; les vistes velles han tingut més temps.

## 2. D'on surten les idees (mínim 10 per ronda, de 3 tipus o més)
1. **Els nostres Shorts que s'han disparat**: el cas real més fort del mateix tema (demanda ja provada amb el nostre públic).
2. **Casos publicats i oberts**: PMC, BMJ Case Reports, NEJM («case report» + una cosa de casa: sneeze, jeans, licorice).
3. **Rivals**: els seus vídeos ≥ 3 vegades per sobre de la seva pròpia mediana.
4. **Comentaris i cerques**: el que la gent pregunta.
5. **Coses que fa tothom i creu segures**: aguantar, tapar, prémer, barrejar, allargar.

## 3. Filtre: un sol NO i el tema cau
| Llarg | Short |
|---|---|
| Cas real publicat, i **he llegit la font** | Dada sorprenent amb font |
| El detonant és una cosa que l'espectador fa o té a casa | Li ha passat a gairebé tothom |
| ≥ 5 girs escrits en una frase cadascun | Un sol procés en 4–6 passos |
| (Una **APOSTA**, gesta espectacular triada pel Manel, no ha de ser quotidiana ni tenir demanda provada, però sí 5 girs. Màxim 1 de cada 4 llargs) | |
| La pregunta aguanta fins al final | La imatge del segon 0 es reconeix en mig segon |
| ≥ 4 llocs o òrgans per veure per dins | ≥ 3 plans dins del cos |
| Es pot explicar amb respecte: ningú reconeixible, sense nens que moren, autolesions, sexe ni instruccions perilloses | El mateix |
| Cerca a YouTube en espanyol: menys de 3 vídeos del mateix cas amb > 10.000 vistes i cap onada de còpies dels últims 60 dies (8 o més) | No l'hem fet ja, i cap onada de còpies |

## 4. Punts (0, 1 o 2 cadascun; la demanda val doble; passa amb ≥ 10 de 14)
1. **«Em podria passar a mi»** · 2. **Contradicció al títol** (una cosa innocent i una conseqüència enorme) · 3. **Dany o misteri que es VEU** · 4. **Girs** (llarg) o **dada que capgira el que creies** (Short) · 5. **Demanda provada, ×2** (2: el mateix cas o tema ha fet ≥ 3 vegades la mediana d'un canal, o és un nostre > 5.000; 1: se'n parla però no s'ha disparat; 0: cap indici). S'escriu el vídeo i les vistes · 6. **Només nosaltres**: per dins, amb humor i font.
Cada 2 porta la prova escrita. Un 2 sense prova val 1; la demanda, sense xifra de vistes, val 0. Una **aposta** passa amb 6.
**Què no pot comprovar `tema.py`**: si la prova és certa. Les xifres de vistes i la font les ha d'obrir qui omple la fitxa.

## 5. Títol i tria
1. 3 títols per tema: **persona normal + cosa quotidiana + xifra o termini + conseqüència**. Cap promesa que el cas no compleixi.
2. **El tema el trio jo** (Manel, 2/01/2027, 14:12: «no podem fer que ho triis tu directament?»). Dels que passen, el de més punts; si empaten, el de més demanda. A `tria` s'escriu per què guanya i quin risc té. Ell el veu amb la miniatura i el guió, i allà el pot tombar. Una **aposta** sí que la tria ell.
3. Miniatura: pas 2 de `docs/LLARGS.md`.
4. Com es busca la demanda, gratis: navegador integrat, cerca del cas en anglès i en espanyol, primeres 12 files; s'obre la cerca en una crida i es llegeix a la següent (la pàgina triga).

## 6. Mai apostar-ho tot a un tipus
- No es fan dos llargs seguits del mateix tipus fins que n'haguem publicat de 3 tipus (ho mira `tema.py`). Així ho diran les nostres dades i no les d'un altre canal.
- Shorts, cada mes: 60 % com els que s'han disparat · 25 % casos reals curts · 15 % prova d'una sola cosa.
- Als 30 dies, el resultat s'escriu a `docs/temes.json` (`publicat`: la data; `resultat`: vistes, clics i retenció). Un tipus que falla dues vegades, fora; un que funciona, el doble.
