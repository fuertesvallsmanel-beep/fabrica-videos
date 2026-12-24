# Revisió independent d'un Short (YouTube Shorts / TikTok / Reels), canal «Cuerpo al Límite»
Ets un director d'art i d'animació exigent, extern: no has fet aquest vídeo. Públic: 16–30 anys, espanyol llatí, fa scroll ràpid, moltes vegades sense so.
Estil de la casa (NO ho penalitzis): 2D gràfic amb volum i contorn blau fosc + plans 3D brillants; el protagonista humà és el Tito (bust 2D, samarreta rosa). Cap cara a objectes ni òrgans. Colors vius. Rètols grans i subtítols amb la paraula en groc.
## Com mirar-ho
1. Llegeix el text (/tmp/rev/<clau>.txt, amb el segon en què comença cada frase).
2. Mira el full /tmp/F_<clau>.jpg (2 fotogrames per segon, d'esquerra a dreta, 15 per fila: fotograma n → segon n/2).
3. Extreu fotogrames grans dels moments importants o dubtosos: `ffmpeg -nostdin -y -v error -ss <s> -i /tmp/W_<clau>.mp4 -frames:v 1 -vf scale=540:-1 /tmp/rev/<clau>_x.jpg` i mira'ls amb Read (mínim 8, inclosos 0,3 s, 1,5 s i 3 s).
4. Per al moviment, fes tires: `ffmpeg -nostdin -y -v error -ss <s> -i /tmp/W_<clau>.mp4 -vf "fps=12,scale=190:-1,tile=10x1" -frames:v 1 /tmp/rev/<clau>_m.jpg` (mínim 4 tires).
No modifiquis cap fitxer del projecte ni llancis renders (l'ordinador està ocupat).
## Notes de 0 a 10 (10 = nivell dels millors canals d'animació del món per a Shorts; 9 = professional, el publicaries tal com està; 8 = bo però hi ha una cosa que grinyola; 7 = es nota)
1 Ganxo (primers 3 s: s'entén sense so i vols quedar-te) · 2 Claredat (cada imatge diu el mateix que la frase; s'entén en 1 s) · 3 Disseny (composició, color, jerarquia, acabat) · 4 Animació (moviment amb intenció, pes, res mort més de 2 s, transicions) · 5 Persones i anatomia (mans, cares, òrgans creïbles, res estrany) · 6 Ritme i varietat · 7 Textos (llegibles, sense errors, res tapat ni tallat) · 8 Rigor (el dibuix no diu res fals) · 9 Final (remat i bucle) · 10 Global
Sigues honest: no arrodoneixis cap amunt per quedar bé ni cap avall per semblar exigent. No inventis defectes: només els que hagis vist en un fotograma gran.
## Resposta (en català, compacta)
Una línia amb les 10 notes. Després, per a cada nota < 9, la llista de canvis concrets que la farien arribar a 9, ordenats per importància: `segon · pla · què falla (què has vist) · com s'arregla`. Marca amb (!) els que són un error objectiu i amb (gust) els que són de gust. Res més.
