> **SUPERAT (2/01/2027): mana `docs/LLARGS.md`.** Es guarda per les dades del desembre.

# Vídeos llargs: estratègia (23/12/2026, demanada pel Manel)
## Val la pena? Sí, 1 llarg cada 2 setmanes (prova amb el 005)
- vidIQ, tres mesos, canals petits en espanyol: «14 días sin pan ni azúcar» 2,2 M (canal de 6.100 subs) · «agua en ayunas» 550 K (1.800) · «1 año sin bañarte» 405 K (12.600) · «dejar el alcohol» 261 K (1.200). En anglès, «never shower again»: 711 K (3.700 subs), 254 K (830), 183 K (4.700).
- **Biaix**: només veiem els que han sortit bé. El nostre millor llarg (004) té 55 vistes; el que falla és la impressió i el clic, no la retenció (57 %).
- Fórmula que es repeteix: **hàbit quotidià + durada concreta + dia per dia**, ninot protagonista, títol «¿Qué le pasa a tu cuerpo si…?».
- L'angle nostre: un **experiment real** que els altres no expliquen (al 005, el de 1964–66), amb el Tito fent-lo.
## Clic (miniatura i títol)
- Els guanyadors: 1 cara molt gran, 1 idea, 2–4 paraules, fons pla i viu, contorn blanc o negre. vidIQ (500 vídeos): 69 % amb cara, mediana de 5 paraules.
- La nostra: **abans i després en una sola cara** (DÍA 1 | DÍA 30). El text no repeteix el títol. Res a baix a la dreta (hi va la durada). Mira-la sempre a 168 px (`motor3d/mini.py` ho fa).
- Fes-ne 3 (A, B, C) i que el Manel les posi al Test & Compare de Studio (l'API no ho permet).
## Retenció
1. **La promesa als 5 s** i la imatge més forta al fotograma 1 (Tito al dia 30). El 004 perdia un 33 % als 25 s; un 70 % als 30 s és bo.
2. **Dues sorpreses obertes** al principi i una resposta que només arriba al final («lo único que jamás…»), sembrada al minut 0:45 amb un detall (les tovalloletes).
3. **Comptador «DÍA n de 30»** sempre visible: se sap què falta i es veu el progrés. El Tito i el decorat s'embruten a poc a poc.
4. Gir a cada etapa («No es tu sudor», «Y en la segunda semana… bajó»), analogies quotidianes, pla nou cada 3–4 s, cap pausa ni quiz.
5. 5–6 min sense farciment. S'allarga només si el tema dona.
## Com es fa (Motor 2 en 16:9)
`short.json` amb `w:1920,h:1080` · `motor3d/llarg.js` (`td` = Tito al dia n, `brut`, `capsula`, `hudDies`, `IC`, `COSDRET`, `grafOlor`) · escenes a `motor3d/shorts/<clau>.js` (model: `banarse.js`) · `prova.py videos/<dir> "pla1|pla2"` · `render3d.py` (≈ 60–80 min) · `mini.py`. Veu de 4.700 caràcters: 70 crèdits.
## Després de publicar
A les 48 h i als 7 dies: impressions, CTR i % al segon 30. CTR < 3 % → canvia la miniatura (B o C). Bon CTR i mala retenció → refés l'inici del proper. Si als 14 dies passa de 500 vistes, segueix amb la mateixa fórmula: «si no duermes la siesta…», «30 días sin móvil», «1 semana en la cama» (experiments reals de repòs al llit), «30 días comiendo solo…» (vigilar: res de dietes).
