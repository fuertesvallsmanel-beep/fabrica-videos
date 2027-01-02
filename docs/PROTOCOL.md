# PROTOCOL: que el Manel no hagi de corregir (1/01/2027, 23:17)
> **Llargs: mana `docs/LLARGS.md`. Shorts: mana `docs/SHORTS.md`.** Aquí hi ha la LLISTA de correccions dels llargs (la llegeix `protocol.py`) i el perquè.
«no pot ser que t'hagi de rectificar tant». Al 010 va fer unes 15 correccions; moltes eren la mateixa dues o tres vegades.
**Per què passava:** (1) li ensenyava coses sense passar-les abans per les seves correccions velles; (2) arreglava el pla que ell assenyalava i no tots els iguals; (3) veia la música, els personatges i la miniatura quan ja estava tot muntat; (4) els jutges només responien el que jo els preguntava.
**Objectiu: 3 correccions seves o menys per vídeo.** Es compten a `porta.json` (`correccions`).

## Les 3 regles
1. **Una correcció = una regla.** El mateix moment: s'arregla, es busca **a tot el vídeo** on més passa, i s'afegeix a la llista de sota. Una correcció repetida és una fallada meva.
2. **Res arriba al Manel sense la llista passada**, mirant la imatge en gran (≥ 640 px per pla) o escoltant/mesurant l'àudio. «Crec que està bé» no és una comprovació.
3. **El que és car es decideix barat.** Cap render sencer abans de la mostra.

## Abans de res: dues preguntes (Manel, 2/01/2027) → `docs/PER_QUE_NOSALTRES.md`
1. **Rival**: quin és el millor vídeo que ja existeix d'aquest tema, què fa al segon 0 i quantes vistes té? (`rival` a `porta.json`)
2. **Per què el nostre?** Una frase que no pugui dir ningú altre (`per_que_nosaltres`). «És més maco» no val. Si no surt, el tema no es fa.

## Per a què serveix cada jutge (corregit el 2/01/2027 a la tarda)
- **Jutge cec**: diu si s'entén, què sobra i què està mal dibuixat. Si 2 de 3 no entenen la miniatura o el segon 0, es canvia la idea.
- **El que no sap fer: predir vistes.** Provat amb 28 llargs reals: 0,07 de correlació. Per tant, quedar 1r al duel no vol dir que la gent hi cliqui, i no es fan 16 versions per pujar una nota.
- **No es demana mai al jutge que pugi la nota, ni se'n busca un altre fins que surti alta.** Per sota de 8 en cap punt no es publica.
- **Manen les dades**: continuen mirant i % vist (Shorts); CTR i segon 30 (llargs). `aprenem.py` diu quines regles s'hi noten.

## Temps: el que ens feia anar lents
| Abans | Ara |
|---|---|
| Cada retoc repintava els 7.520 fotogrames (9 min) | `render.py` guarda trossos de 2 s i només pinta els que canvien |
| Revisió després del render → tornar a renderitzar 2 o 3 cops | **Totes les revisions sobre fotogrames (`plans`, `foto`), abans del render.** Un sol render sencer |
| 16 versions de miniatura, una darrere l'altra | 3 idees diferents de cop i una prova de comprensió |
| Miniatura i títol al final | **Primers**: si 2 de 3 jutges cecs no l'entenen, no s'escriu el guió |
| Comprimir dues vegades per pujar | Un sol x264 `-crf 21 -maxrate 5M`, < 100 MB |
| Pujar, mirar, corregir i tornar a pujar | Es puja un cop, quan `protocol.py final` passa |

## Les 3 parades (llargs)
| Parada | Què veu ell | Abans, jo |
|---|---|---|
| **1. Idea** | tema, títol i **la miniatura en esbós**, i el guió | si no surt una miniatura que s'entengui sola, el tema no és bo. Llista GUIÓ |
| **2. Mostra** (abans d'animar-ho tot) | 20–30 s amb veu i música reals + full de tots els personatges (dret, assegut, saltant) + un trosset de cada música i de cada so fort | llistes COS, PERSONATGES i SO + espectador cec |
| **3. Acabat** | el vídeo ja programat | totes les llistes + `protocol.py` + espectador cec + director d'art ≥ 8 a tot |

- A la parada 2 s'espera la seva resposta. Dos llargs seguits amb ≤ 3 correccions: la parada 2 es treu.
- **Shorts**: no hi ha parades (publicació automàtica, com sempre); sí la porta i el revisor (`docs/SHORTS.md`). Un estil, personatge o música nous sí que passen per la parada 2.

## Espectador cec (1 agent `sonnet`, abans de les parades 2 i 3)
No sap res del projecte ni llegeix el guió: només fotogrames en ordre i el text que se sent. Ha de dir, per escena: **on som, qui és cadascú, què passa i per què**; on s'ha perdut; què li sembla lleig o estrany. A la miniatura, a 168 px i sense el títol: què hi veu. Si no ho encerta, es canvia; no se li explica.

## LLISTA (cada punt és una correcció seva)
**GUIÓ** · al segon 0 es veu la cosa (cos o objecte amb l'acció començada), no un bust sobre color · mínim 3 temps o xifres amb font · els consells van abans del desenllaç, mai 30 s seguits al final · cap lloc més de 20 s seguits fent el mateix · el narrador fa de pont a cada canvi de lloc (qui són, on som, per què) · humor que surt de la situació, no acudits enganxats · tema que dona per a un llarg (cas real, 5 girs) · res d'avorrit: cap tram de 20 s sense gir · to respectuós en casos reals
**COS** · cames: assegut, saltant, en bici i de costat (maluc, genoll i peu al seu lloc, cul al seient) · cada braç surt d'una espatlla, amb colze; la màniga no passa per davant · **tothom qui seu té un seient que es veu, i cap moble li tapa el maluc** · cap mà ni objecte surant (un paper s'agafa amb la mà a sobre) · nas i boca del Tito com a l'original · el cos del Tito no es toca
**PERSONATGES** · cada secundari amb cara, ulls, cabell, cos i gest propis; mai la cara del Tito aixafada o allargada · barba i ulleres encaixades a la cara, mirades en gran i de costat · cap que pugui semblar una burla · res kawaii ni de joguina
**IMATGE** · **llargs: tot en 2D, dins i fora** (els Shorts tenen la seva regla a `docs/SHORTS.md`) · cap rètol tapa un altre text que s'ha de llegir (sobretot símptomes i xifres) · el que es veu és el que es diu (pasta ≠ arròs) · cap pla sobre color pla; detall al fons · res quiet més de 2–3 s · sense soroll visual · res que sembli barat (2D i 3D barrejats als llargs)
**SO** · música de cool jazz o ambient suau; res de sintetitzador estrident, metall, marimba ni pizzicato · la música canvia amb l'escena · **alarmes, sirenes i pitades sempre suaus** · veus: mai Andrea, mai to modificat, sense crits ni accent equivocat, sense paraules tallades
**MINIATURA** · s'entén en mig segon a 168 px sense llegir el títol · una persona, l'objecte i el dolent · text curt que **no repeteix** el títol · cap òrgan amb ulls si no es reconeix · mans amb braç, res tallat, res sota el rellotge (baix a la dreta) · mínim 3 idees diferents, i la triada l'entenen 2 de 3 jutges cecs **abans** d'ensenyar-la

## Com es fa servir
Ordres i passos: `docs/LLARGS.md`, punt 3. Cada punt de la LLISTA es marca a `porta.json` amb **la prova** (què s'ha mirat i on), mai «ok» ni «sí». Les respostes del Manel, amb data i les seves paraules.

## Primera passada real (010, 1–2/01/2027)
Tres revisors `sonnet`, ≈ 2 min: el cec (fotogrames + text), el de dibuix (tots els plans en gran, amb la LLISTA) i el de títol i miniatura. Van trobar 7 errors que ni jo ni el director d'art havíem vist (bici sense seient, butaca tapant el cos, full sense mà, símptomes tapats, arròs on tocava pasta…). Després, comparació a cegues vella/nova: 5 → 7 de dibuix. **El que no es pot arreglar sense veu nova i cal evitar al guió**: 40 s seguits amb els mateixos dos al mateix lloc (fetge, 1:55–2:32) i 30 s de consells després que la història ja s'ha acabat (3:12–3:40); els consells van abans del desenllaç.
