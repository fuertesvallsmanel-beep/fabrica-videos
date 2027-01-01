# Música dels llargs (1/01/2027)
Queixa del Manel (19:37): la música «avorrida i com d'anunci de tele de supermercat»; vol que ens fixem en altres canals.
## Què s'ha mesurat (so analitzat en directe, 18–24 s per vídeo: mostra petita)
| Canal | Entre frases, respecte de la veu | Crèdit de música |
|---|---|---|
| Organ Drama (Ud15iIe7xbE, s 41–65) | ≈ −30 dB: gairebé silenci; veus i efectes | cap |
| Ink Explainer (dp3jYZXKOos) | ≈ −29 dB | cap |
| Chubbyemu (yftBiNu0ZNU) | ≈ −15 dB: música contínua | Lifeformed (i versions pròpies) |
| Nosaltres, 007 | ≈ −17 dB: música contínua | musica_fondo_v2 |
Les nostres pistes varien 1–3 dB per sobre de la mediana: són planes. Kurzgesagt encarrega una banda sonora pròpia per a cada vídeo.
## Regla proposada (pendent del veredicte del Manel)
1. La música explica la història: s'atura, cau, torna. Silenci abans i durant cada gag i cada dada greu.
2. Cap pista contínua de fons tot el vídeo.
3. Prova: `caricatura/prova_fetge_musica.py` A (contrabaix, escombretes, piano elèctric, metalls) i B (sintetitzador), fetes per codi, 0 crèdits. La llum marxa → la cinta s'atura; la bici arrenca → la música accelera amb ella; «Desde ayer.» → tall en sec.
4. Si els instruments sonen artificials: pista de vidIQ (25 crèdits) o biblioteca gratuïta d'àudio de YouTube Studio, tallada amb el mateix esquema.

## Resultat (1/01/2027)
El Manel tria l'enfocament A (contrabaix de robatori) per a l'acció i vol «un altre to i estil» als altres moments. Fet a `videos/010-arroz/musica.py`: 68 trossos lligats als plans, silenci als gags, 0 crèdits.

## v2 (1/01/2027, 21:24)
La v1 li sona estrident («aquests synths»). Vol «cool jazz d'ambient» i passatges ambient als moments tranquils. `musica.py` v2: contrabaix, escombretes, Rhodes, vibràfon, guitarra de niló i piano; energia per sobre de 2 kHz del 5,4 % al 0,1 %.
