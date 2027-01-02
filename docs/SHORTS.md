# SHORTS: la pàgina que mana (2/01/2027, versió 2)
Si un altre document diu una cosa diferent, val aquest. Tema: `docs/TEMES.md` · Com es dibuixa: `motor3d/GUIA.md` · Com s'escriu: `docs/6_shorts.md` · Què diuen les dades: `docs/EVIDENCIA.md`.

## 0. Dues menes de regla (no les barregis)
- **[Q] Qualitat i marca**: el que el Manel vol i el que evita errors. No es negocia, però **no fa pujar vistes** per si sol.
- **[H] Hipòtesi**: creiem que ajuda i s'està provant. Es canvia si les dades diuen que no.
- El 2/01 es van mesurar 16 Shorts publicats: ni el 3D, ni el Tito, ni la durada dels plans, ni el primer segon tenen relació demostrable amb les vistes (són pocs vídeos: només es veurien efectes enormes). L'«oreja» i el «chicle» haurien suspès aquesta porta i van anar bé. **Passar la porta vol dir «sense errors», no «es dispararà».** El que mana a les vistes és el tema i si la gent es queda.

## 1. Estratègia
Serveixen perquè ens coneguin i per portar gent als llargs; no són els diners. **Promesa**: una cosa que t'ha passat avui, vista des de dins del cos, amb una dada que no esperes i un gag.
Els dos números que es miren: **«continuen mirant» ≥ 73 % i % vist ≥ 76 %** [H: els 6 que ho compleixen passen de 3.500 vistes i 4 de 5.000; cap dels altres 11, però trobat mirant les mateixes dades].

## 2. Recepta (45–55 s) [H]
| Segon | Què hi ha |
|---|---|
| **0–2** | La cosa reconeixible en mig segon, amb l'acció ja començada; es mou des del primer fotograma. El rètol en diu el nom o porta la contrària. Cara que pateix només si l'òrgan no es reconeix |
| **2–5** | La pregunta o l'avís |
| **5–15** | Primer gir. Aquí perdem la gent (segons 6–8): cap definició |
| **15–38** | Un sol procés en 4–6 passos, temps o xifres amb font, un gir cada 10–15 s |
| **38–fi** | La resposta, el consell en una frase, i l'última imatge = la primera |

## 3. Regles
| Regla | Mena | Qui la comprova |
|---|---|---|
| Per fora 2D, per dins 3D; cap òrgan pla; ≥ 3 plans 3D | Q (Manel) | porta |
| El primer pla no és un bust del Tito | Q + H | porta |
| El Tito, ≤ 35 % del temps | Q (Manel) | avís |
| Cap rètol tallat per la vora ni a sobre del subtítol | Q | porta |
| Cap pla quiet més de 2,5 s; compte amb els de menys de 0,55 s | Q | porta / avís |
| Durada 30–62 s, millor < 55; guió de 500–890 caràcters | H | porta / avís |
| L'aprovació caduca si canvia el codi, i el vídeo ha de ser el del codi aprovat | Q | porta |
| Cap mà, barret, gota ni objecte surant; anatomia correcta; cada imatge diu la frase | Q | **revisor** |
| No repetir enquadrament seguit ni el mateix òrgan 4 cops igual | Q | **revisor** |
| Efectes ≥ 8 dB sota la veu, -14 LUFS, alarmes suaus | Q | porta |
| «Hecho por un estudiante de Medicina» i fonts a la descripció | Q | en publicar |

## 4. La cadena
`D=videos/S13-nom/clau`. Model per copiar: `videos/S04-gener/hipo/` + `motor3d/shorts/hipo.js`. **Fins al sí del Manel del 23/01 no es paga cap veu ni es renderitza cap Short nou.**
1. **Tema**: `python3 tema.py <id>` (`docs/TEMES.md`) → `porta_short.py $D nou` i omple `tema`, `rival` i `per_que_nosaltres` a `porta.json`.
2. **Guió** a `$D/guio.txt`, una línia per frase (`docs/6_shorts.md`) → revisor independent (ganxo, claredat, gir, rigor, final) → `porta_short.py $D anota guio "…"` → `porta_short.py $D guio`. **Només llavors es paga la veu** (≈ 14 crèdits, `scriptLines`).
3. Veu a `$D/veu/N.mp3` i `short.json` (copia el de l'hipo).
4. **Plans**: òrgans de `motor3d/organs3.js` (`motor3d/eines/lamina3d.sh`). Repassa tu la secció 5.
5. `python3 motor3d/eines/mesura.py $D` (≈ 1 min, sense render): mesura cada pla i fa el full `/tmp/p3_<clau>.jpg`. Mira'l. Cares i mans, en gran: `motor3d/eines/gran.py`.
6. **Dos agents** (`sonnet`): un **cec** que només veu els plans sense subtítol (`motor3d/eines/cec.py $D`) i diu què passa a cada un (si no ho encerta, la imatge no explica la frase); i un **revisor** amb full + frases + aquesta pàgina: ganxo, claredat, disseny, anatomia, ritme, textos, rigor i final. Màxim 2 voltes; si no, es canvia la idea.
7. `porta_short.py $D anota plans "ganxo 8 · claredat 8 · …"` → `porta_short.py $D plans` → **un sol render** (`render3d.py $D`; si només canvien plans, `refa.py $D git`; en una sessió nova no hi ha `silent.mp4` i cal el render sencer). Sense porta, no arrenca.
8. `porta_short.py $D final` → mira el full del vídeo acabat → `docs/PUBLICAR.md`.
9. **Aprendre**: a cada lectura, una fila a `docs/resultats.json` i `python3 aprenem.py`.
Els 10 guions de S12 també passen per aquí (3 són massa llargs: diente, anillo i paralisis).
**Què no pot comprovar la porta**: que el 3D sigui l'òrgan correcte (només compta que hi ha volum), que res suri i que la nota del revisor sigui honesta.

## 5. Què falla sempre a la primera revisió
Segon 0 quiet · rètols tallats o a sobre de l'objecte (res important per sota de y 1.300) · plans massa curts · coses surants (si dubtes, treu-ho) · dos plans seguits iguals · l'últim pla no és el clon del primer · la imatge no diu la frase (tapa el so i mira si s'entén).

## 6. Correccions del Manel → regla, el mateix dia
| Data | Què va dir | Regla |
|---|---|---|
| 25/12 | la màniga passa per davant del braç | `posaBras` sempre |
| 27/12 | no saturis amb el Tito | ≤ 35 % |
| 28/12 | la resposta, al final | recepta |
| 30/12 | el nas del Tito | mirar-lo en gran a l'estil de l'estornut |
| 2/01 | els òrgans havien de ser 3D; el tall de costat, 2D per fora | 2D fora, 3D dins |
| 2/01 | no vull corregir 50 vegades | porta i revisor abans del render |
| 2/01 | per què han de ser de menjar? | `docs/TEMES.md`: cap regla de tema sense dades |
