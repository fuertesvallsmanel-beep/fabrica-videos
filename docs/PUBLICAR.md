# PUBLICAR: pujar, programar i substituir (2/01/2027; substitueix `4_publicacio.md`)
Només es publica el que passa `porta_short.py <dir> final` o `protocol.py <dir> final`. No cal l'OK del Manel (19/12/2026); se li envia un avís curt. Si diu «para», es desprograma.

## Dades
| Xarxa | platformAccountId | Opcions |
|---|---|---|
| YOUTUBE | `UCBW01NZn4nRgxc_-gKPTY2Q` | `privacyStatus: public`, `categoryId: 27` |
| INSTAGRAM | `40152129084402422` | |
| TIKTOK | `_000JHie2bTBaugdZ0FUGo0FqsRC32tg5395` | `privacyLevel: PUBLIC_TO_EVERYONE`, `allowComment`, `musicUsageConfirmed` i `isAiGenerated` a `true` |
**Hores**: Shorts, 1 al dia a les **18:00 UTC**, mateixa hora a les 3 xarxes. Llargs, **diumenge 20:00 UTC**, només YouTube.
**Veus** (vidIQ, `dialogue` als llargs): narrador Francisco `EK54is7sa3aPFLD9BwCC` · Tito Antonio `9iaRiYAiGlZImkI1Ruyh` · cap d'obra Brian `nPczCjzI2devNBz1zQrb` · el nou Roger `CwhRBWXzGAHq8TQ4Fs17` · operari, control i òrgans Chris `iP95p4xoKVk53GoZ742B` · àvia Carolina `UOIqAnmS11Reiei1Ytkc`. Mai Andrea, mai to modificat, mai clonar ningú.

## Short nou
1. `motor3d/puja.sh <dir> …` → URL amb nom nou i md5 comprovat. Mai reutilitzis un nom de fitxer el mateix dia.
2. `vidiq_video_upload` → `uploadId` → un esborrany de YouTube i un altre d'Instagram + TikTok (`vidiq_social_post_draft_create`), mateix `publishAt` → `vidiq_social_post_publish`.
3. Text: pregunta o situació curta · 1–2 frases amb la dada · «Hecho por un estudiante de Medicina» (sense nom ni universitat) · «Fuentes:» · «Contenido divulgativo; no sustituye el consejo médico.» · 3–5 etiquetes.
4. Comprova durada, hora i que hi ha **un sol** vídeo per data. Desa `uploadId`, `postId` i ID a `esborranys.json` i a `videos/youtube_ids.json`.

## Llarg nou
Un sol x264 (`-crf 21 -maxrate 5M`), < 100 MB (més no hi cap a GitHub). Descripció amb capítols (el primer, 00:00). Miniatura abans de programar. A Studio: pantalla final dins dels requadres de l'últim pla i, quan un Short passi de 5.000 vistes, «Vídeo relacionat» cap al llarg (`/video/<id>/edit?authuser=1`).

## Substituir un vídeo ja programat
Instagram i TikTok: `vidiq_social_post_draft_update` amb el vídeo nou i `replaceScheduled`; a YouTube es crea un esborrany nou (en canviar el vídeo es perd el `publishAt`) i el vell es posa en **privat i sense data** a Studio, amb «VIEJO» al títol. No s'esborra mai res. Al final, torna a mirar que no n'hi hagi dos el mateix dia.

## Desar
Commit a `main` (sense `.mp4`) i una línia a `registre.md`. Avís al Manel: què, quan i crèdits que queden.
