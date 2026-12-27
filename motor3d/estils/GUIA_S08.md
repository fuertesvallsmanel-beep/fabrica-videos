# Fer un Short nou en l'estil de l'estornut (S08)
1. Guió curt (510–570 caràcters → 34–36 s) a `videos/S08-estil/guions.json`; Porta A; veu (≈ 14 crèdits) i `baixa_veu.py S08-estil <clau> …`; `render3d.prep()` fa `tl.json`.
2. `v_<clau>.js`: `EXTRA()` = plans 2D (`pla_`), `EXTRA3D(H)` = plans 3D `{a,b,build}`. `v_comu.js`: subtítols, `et()` (etiqueta), `flaix()`. Copia'n un d'existent.
3. Fulls: `TINTA_Q="&prova=v_<clau>" python3 graella.py "0,1,2" 200 10 --tinta`.
4. So: `sfx.json` + `python3 so_s08.py <clau>`. Render: `TINTA_Q=… TINTA_D=/tmp/s8/<clau>/trams python3 rend.py /tmp/s8/<clau>/vid.mp4 0 <dur> --tinta [--nomes t1,t2]` (≈ 5 min; `--tinta` és obligatori).
5. Portada: `portada_tinta.py t "L1" "L2" sortida.jpg --tinta` (treu sola les etiquetes).
**Lliçons**: primer fotograma = primer pla 3D que s'entén sol · un color per peça i sempre el mateix · cap comptador que passi per xifres falses · la càmera no ha d'anar a la mateixa velocitat que el que es mou · la mà amb el dit: punta a (0,−190) d'`amunt()` · posicions repartides amb `rnd`, no amb l'angle auri a tot arreu · fonts comprovades, mai de memòria.
**Notes**: a cegues (1 jutge, 1 fotograma per segon) la nova guanya 4 de 4: ungles 8,0/7,2 · mosquit 8,4/7,0 · bastonet 7,9/7,5 · ceba 7,9/7,3. Cap arriba al 9.
