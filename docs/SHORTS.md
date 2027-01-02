# SHORTS: la pàgina que mana (Manel, 2/01/2027, 10:21)
«Hem de tindre unes regles en la fàbrica.» Abans estaven en 8 documents i ningú comprovava que es complissin: 10 de 19 Shorts de la cua no arribaven al 3D que ell havia demanat. **Si un altre document diu una cosa diferent, val aquest.** Com es dibuixa: `motor3d/GUIA.md`. Per què nosaltres i rivals: `docs/PER_QUE_NOSALTRES.md`.

## 1. Estratègia
**Per a què serveixen**: perquè ens coneguin i per portar gent als llargs. No són els diners (≈ 500 $ al mes amb 14 M de vistes, estimació de vidIQ).
**Promesa**: una cosa que t'ha passat avui, vista **des de dins del teu cos en 3D**, amb una dada que no esperes i un gag.
**Què diuen les nostres dades** (17 Shorts, 24–31/12; indicis, no lleis):
- Es disparen els que tenen **≥ 73 % «continuen mirant» i ≥ 76 % vist alhora** (6 de 6; cap dels altres 11). Aquests són els dos números que es miren, per aquest ordre.
- **Tema**: accident o molèstia quotidiana del cos (estornut, insecte a l'orella, pastilla, òrgans que et poden treure). Cauen els abstractes i extrems (ADN, multivers, llamp: 59 %).
- **Segon 0**: els que obren amb el cos o l'objecte en acció fan 73–79 %; els del Tito o una idea abstracta, sovint 59–69 %.
- L'estil d'animació i el format del títol no ho expliquen: tres estils diferents s'han disparat.
**Cada mes (dia 23)**: 60 % temes com els que s'han disparat · 25 % casos reals curts · 15 % prova d'una sola cosa nova. Un tema que falla dues vegades no es repeteix. No es jutja res amb menys de 10 Shorts.

## 2. Recepta (45–55 s, 20–26 plans)
| Segon | Què hi ha |
|---|---|
| **0–2** | Òrgan en 3D o objecte reconeixible **en mig segon**, amb l'acció començada. Rètol que diu el nom de la cosa o porta la contrària. Si l'òrgan no es reconeix o pot semblar una altra cosa (cordes vocals, gola solta), la cara que pateix |
| **2–5** | La pregunta. Reacció del Tito (1–2 s) |
| **5–15** | Primer gir. Aquí perdem la gent: cap definició, cap història de la ciència |
| **15–38** | Un sol procés en 4–6 passos, cada pas a la imatge, amb **≥ 3 temps o xifres amb font** i un gir cada 10–15 s |
| **38–fi** | La resposta a la pregunta del principi, el consell en una frase i l'última imatge = la primera |

## 3. Regles que no es negocien (les comprova `porta_short.py`)
1. **Per fora, dibuix 2D; per dins, 3D** (Manel, 2/01, 10:35): pell, cabell, cara i roba plans, amb el color i el contorn del Tito, també al cap tallat de costat; **tot òrgan, en 3D** (`motor3d/organs3.js` ja ho fa així), també a l'entrada. Mai `TORAX`, `VIES`, `CERV`, `COLL`, `PARK` en 2D. Mínim **3 plans 3D**.
2. El primer pla no és un bust del Tito.
3. El Tito, com a màxim el 35 % del temps (objectiu: 25 %).
4. Cap pla de més de 4,8 s; mitjana de 1,6 a 2,8 s.
5. Cap objecte ni mà surant; cap rètol a sobre de la cosa que s'explica; res del dibuix contradiu l'anatomia (menjar per l'esòfag, aire per la tràquea; fetge a la dreta del cos).
6. Música i sons: efectes ≥ 8 dB sota la veu; alarmes suaus.
7. Descripció amb «Hecho por un estudiante de Medicina» i les fonts.

## 4. La cadena (un sol render)
1. **Tema** (5 min): `rival`, `per_que_nosaltres` i el segon 0 dibuixat. Si no guanya el duel contra el segon 0 del rival, no s'escriu.
2. **Guió** → revisor de guió → veu.
3. **Plans**: primer, mira la làmina de la biblioteca (`motor3d/eines/lamina3d.sh` → `/tmp/organs.jpg`) i reutilitza. Una peça nova s'afegeix a `organs3.js`, no al Short.
4. **Full de plans** (2 min, sense render): `python3 motor3d/eines/plans3d.py <dir>` → `/tmp/p3_<clau>.jpg`. El miro jo i el mira **un revisor independent** (`sonnet`, `docs/criteris_portaB.md` + aquesta pàgina). Es corregeix tot aquí.
5. `python3 porta_short.py <dir> plans` → si passa, **un render** (`motor3d/refa.py <dir> nom,nom` refà només els plans canviats i els empalma; `render3d.py`, tot sencer). Sense porta passada, el render no arrenca.
6. `python3 porta_short.py <dir> final` → pujar, programar i avisar.
**Notes**: cap per sota de 8; objectiu 9. El duel i les dades manen per sobre de la nota. Màxim 2 voltes de revisor; si després encara falla, el problema és la idea i es canvia el pla sencer.

## 5. Correccions del Manel → regla, el mateix dia
| Data | Què va dir | Regla |
|---|---|---|
| 25/12 | la màniga passa per davant del braç | `posaBras` sempre |
| 27/12 | no saturis amb el Tito | regla 3 |
| 28/12 | la resposta, al final | recepta |
| 30/12 | el nas del Tito | mirar-lo en gran a l'estil de l'estornut |
| 2/01 | els òrgans havien de ser 3D | regla 1 |
| 2/01 | el tall de costat, 2D per fora i 3D per dins | regla 1 |
| 2/01 | no vull corregir 50 vegades | porta automàtica i revisor abans del render |

## 6. Què falla sempre a la primera revisió (5 Shorts, 2/01: cap no arribava a 8 a tot)
Mira-ho abans de donar-li res al revisor:
- **Segon 0 quiet**: l'acció i el problema (punxada, estrebada) ja hi són al primer fotograma, i el lloc es mou al darrere.
- **Rètols** tallats per la vora, a sobre de l'objecte o del subtítol (subtítol: y 1.330–1.480; res important per sota de y 1.300).
- **Plans de menys de 0,7 s** que no es llegeixen: fora, o ajuntar-los en un de sol.
- **Coses surants**: barrets, mans, gotes i vapor en boles. Si dubtes, treu-ho.
- **Dos plans seguits amb el mateix enquadrament** o el mateix òrgan quatre cops: canvia l'escala o posa-hi un objecte.
- **El bucle**: l'últim pla és un clon del primer (`{ ...shots0[0], name: 'bucle' }`), no el Tito.
- **Imatge que no diu la frase**: tapa el so i mira si s'entén.
