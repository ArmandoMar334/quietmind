# Quiet Mind: videos largos + Shorts cortados de ellos (sesiones automáticas)

Desde el 2026-11-26 ya **no se generan voces para Shorts sueltos**. Cada 2 días se hace **un video largo** (YouTube horizontal) y de sus mismos audios salen **6 Shorts** (lección 1–5 + cierre) para YouTube Shorts, TikTok, Facebook e Instagram (Reels).
Horarios de Shorts: **10:00, 16:00 y 18:00** (America/Chihuahua; desde el 2026-12-22, por los datos de Metricool: en YouTube 16:00 rinde más y 20:00 menos; en TikTok 10:00 y 18:00). El largo se publica a las **12:00** del día en que se arma.

El trabajo está partido en 4 tareas programadas para que ninguna sesión se haga eterna. Cada una lee este archivo, hace SU paso y deja constancia en `largos/LNN_slug/estado.txt` (una línea por paso terminado). Si al empezar ves que el paso anterior no quedó (falta la línea en estado.txt), **hazlo tú primero** y luego el tuyo, si te alcanza; si no, déjalo anotado.

**Desde L15 (2026-12-22): Shorts v3, aprobados por Armando.** Cada Short se dibuja en **vertical nativo** (1080×1920) desde el mismo `scenes.py` (`kit/largos/gen_vert.py`), ya no se recorta del largo. Abre con un **gancho**: la frase más fuerte del capítulo en grande, con su misma voz (sin créditos extra), y luego el capítulo sin "La primera lección: …". Cierra con "Envíaselo a quien lo necesite". Gancho, inicio y encuadre de cada Short van en `largos/LNN_slug/shorts.json` (paso 1); el video vertical se renderiza en la tarea 3/4 y el 4/4 solo le pone audio. Prueba: `pruebas/shorts_v3/`. Si algo falla, `make_shorts.py` vuelve solo al recorte viejo (anótalo en el log).

**Desde L07 (2026-12-05): estética v2 + render rápido.** Escenas con los ayudantes de `kit/largos/cine_v2.js` (`window.V2`: personaje con proporciones reales, 3–5 capas con neblina y parallax, cámara viva, rayos de luz, bordes orgánicos, aves con ala de 2 segmentos), **30 fps**, render con `gen_flat.py` + `render_flat.cjs` (sin capturas, ~4× más rápido que hyperframes). Detalle de los ayudantes: `pruebas/estetica_v2/NOTAS.md`; plantilla de escena: `pruebas/estetica_v2/scenes.py`. Peso: trozos y Shorts en calidad completa (12 Mbps / CRF 18); el largo se codifica en 2 pasadas para quedar < 95 MB (límite de GitHub 100 MB por archivo; los releases están bloqueados en estas sesiones, no los intentes). Prueba del 2026-12-05: largo de 5:17 a 2100k = 88.8 MB, subió en 8 s y la URL raw dio 200.

Reglas fijas (igual que PIPELINE.md): Armando autorizó todo, no preguntes nada; calidad primero; **nunca** etiquetas de IA (ni isAiGeneratedContent ni isAigc); nada en la PC de Armando; una generación de voz por capítulo (solo repite si sale rota).

## Preparación (cada sesión)
```bash
# add_repo(owner ArmandoMar334, repo quietmind, access push) y clona como te indique; luego:
cd /home/claude/quietmind && git config user.name ArmandoMar334 && git config user.email ArmandoMar334@users.noreply.github.com
npx --yes hyperframes@0.9.43 --version
export NODE_PATH=$(npm root -g)   # playwright para render_flat.cjs
# Si no hay /usr/bin/google-chrome (render_flat.cjs y snap.cjs lo usan): mkdir -p /home/claude/chr && cd /home/claude/chr && npm init -y >/dev/null && npm i @sparticuz/chromium && printf "import c from '@sparticuz/chromium'; console.log(await c.executablePath())" > p.mjs && export CHROME=$(node p.mjs) && cd -
```
El proyecto de trabajo vive en el repo: `largos/LNN_slug/` (en git), y para renderizar se copia a `/home/claude/vLNN` (fuera de git):
```bash
L=largos/LNN_slug; P=/home/claude/vLNN; mkdir -p $P/assets $P/renders/parts
mkdir -p $P/assets/fonts ; cp $L/assets/* $P/assets/ ; cp $L/scenes.py $L/timing.json $P/ ; [ -f $L/shorts.json ] && cp $L/shorts.json $P/ ; [ -d $L/vshorts ] && mkdir -p $P/vshorts && cp $L/vshorts/v*.mp4 $P/vshorts/ ; cp kit/largos/cine_h.js $P/assets/cine.js ; cp kit/largos/cine_v2.js $P/assets/ ; cp kit/assets/fonts/* $P/assets/fonts/ ; cp kit/assets/gsap.min.js $P/assets/ ; cp kit/package.json kit/hyperframes.json $P/
sed -i "s#^_T = .*#_T = _json.load(open('$P/timing.json'))#" $P/scenes.py
python3 kit/largos/align.py $P guiones/LNN_slug.txt   # solo si faltan voz.mp3/musica_larga.mp3 (no cambia timing.json: verifica con diff)
# para revisar (snapshots, paso 1):
python3 kit/largos/gen_h_v2.py $P $P/scenes.py TOTAL quiet-mind-slug 30 && (cd $P && npx --yes hyperframes@0.9.43 lint)
# para renderizar (pasos 2–4):
python3 kit/largos/gen_flat.py $P $P/scenes.py TOTAL 30
```
(TOTAL = `total` de timing.json.) Los largos L01–L06 (estética vieja, 24 fps) se renderizaban con gen_h.py + hyperframes; si alguna vez hay que rehacer uno, usa `--fps 24` y no copies cine_v2.js. No subas al repo: index.html, compositions/, renders/ (salvo los trozos en el paso 2–3), ni musica_larga.mp3/voz.mp3 si se pueden regenerar (sí sube c0..c6.mp3).

## Paso 1 · Guion, voz y escenas (tarea "largo 1/4")
1. Créditos: `account_get_usage`. Si quedan menos de 4,800 caracteres, no generes nada: anótalo en `log/AAAA-MM-DD_largo.md` y termina.
2. Número: siguiente LNN libre (mira `largos/` y la sección "Videos largos" de `temas.md`). **Plantilla:** elige la que toca según las reglas de rotación de `kit/largos/PLANTILLAS.md` (mira la columna "Plantilla" de `temas.md`; nunca la misma que el largo anterior; P1 máximo 1 de cada 4). Título con la fórmula de esa plantilla. Tema NUEVO: no repitas nada de la lista de usados/rechazados de `kit/GUIA.md` ni de `temas.md` (ni Shorts ni largos).
3. Guion `guiones/LNN_slug.txt` con 7 capítulos separados por `=== CAP N: TÍTULO ===` (ver `guiones/L01_lo_que_el_desierto_te_ensena.txt`): CAP 0 intro (gancho), CAP 1–5 cinco bloques según la plantilla (lecciones, actos, lecturas, momentos, cartas o hallazgos), CAP 6 cierre con frase citable. **Cada bloque debe funcionar solo como Short** (~40–50 s, 90–120 palabras, cierra con una frase fuerte; solo P1 abre con "La primera lección: …"). **Fuentes:** verifica en la web, antes de generar la voz, todo dato que se presente como real, y guárdalas en `largos/LNN_slug/fuentes.md` (ver PLANTILLAS.md; obligatorias en P4 y P6). Etiquetas v3 al inicio de cada línea como en PIPELINE.md. Total 5–6 min.
4. Voz: 7 llamadas `creative_generate_speech` (una por capítulo, sin las líneas `===`), model_id `eleven_v3`, voice_id `HIGUfNOdjuWQwwapnTRW`, generations_count 1, todas con el mismo flow_id (la primera crea el flow). Luego `creative_get_flow_run_status` con todos los session_ids hasta `all_completed`, y descarga cada `content_url` a `$P/assets/cN.mp3` con `curl -sS -f -o`.
5. `python3 kit/largos/align.py $P guiones/LNN_slug.txt` → timing.json, voz.mp3, musica_larga.mp3. Revisa los cues impresos (que cada texto caiga en su frase; los "¿" iniciales se pierden: corrígelos en el scenes con `_fix` como en el ejemplo).
6. Escenas: escribe `$P/scenes.py` siguiendo la estructura de `kit/largos/ejemplo_scenes_desierto.py` (una escena por capítulo con cruce de 1 s, títulos por capítulo, `CUES`) y **el dibujo con la estética v2** como en `pruebas/estetica_v2/scenes.py`: en el `PRE` agrega `const V = window.V2;`, arma cada escena con `cam` (con `K([...])`) + `V.camLayer` por capas de profundidad, personaje con `V.figure` (proporciones reales, respiración, caminata sin patinar con `walk`), capas lejanas con `V.range`/`V.treeline`/`V.haze`, luz con `V.sun`/`V.rays`/`V.motes`/rim light y `V.grade` al final, bordes orgánicos (`V.ground`, `V.grass`…), aves con `V.bird`. Lee la tabla de `pruebas/estetica_v2/NOTAS.md` antes de empezar. Los ayudantes viejos de `cine_h.js` (CINE, DES, MAR, BOS, EST, AVE, REL…) siguen disponibles para objetos del tema, pero el personaje, las capas, la cámara y la luz van con V2. Se conserva la identidad: mundo oscuro con luz cálida de amanecer, títulos EB Garamond itálica, grano, viñeta. El mundo visual sigue la plantilla (PLANTILLAS.md). En P4 y P6 agrega 2 s al cierre con el aviso en pantalla ("Contenido educativo. No sustituye la orientación de un profesional."). Mundo y metáforas **nuevas** en cada largo. Lienzo 1920×1080.
   - **Rendimiento:** no uses `ctx.filter = "blur()"` en muchos trazos (cuesta segundos por cuadro); los blurs van en lienzos de 1/4 de resolución como en `V.rays`.
   - **Zona segura para Shorts:** todo lo importante (personaje, objeto clave) dentro de x 460–1460. Los títulos y subtítulos ya quedan centrados ahí (gen_h.py). Fuera de esa franja solo paisaje.
   - Nada importante debajo de y=880 (subtítulos 905–1035) ni encima de y=300 cuando hay título.
7. Genera con `gen_h_v2.py … 30`, lint y snapshots (14–20 tiempos repartidos en todos los capítulos; `HYPERFRAMES_BROWSER_PATH=/usr/bin/google-chrome npx --yes hyperframes@0.9.43 snapshot --at t1,t2,… -o snaps`). Además genera `gen_flat.py … 30` y renderiza 2 s de prueba con render_flat (`node kit/largos/render_flat.cjs $P 10 12 /tmp/prueba.mp4 --fps 30 --workers 1 --bitrate 12M`) para confirmar que el render rápido dibuja igual (1 cuadro). Mira las hojas con Read; corrige hasta que todo se vea bien (personaje visible y grande, metáfora clara, sin encimados).
8. **Shorts v3 (`shorts.json`):** para cada capítulo 1–6 elige: `hook` = [inicio, fin] en segundos absolutos de la frase más fuerte (casi siempre la última del capítulo, 2–7 s; ve los cues de timing.json); `hook_text` = esa frase con `\n` donde quieras cortar líneas (2–3 líneas); `body` = inicio del cuerpo (primer cue con contenido, −0.3 s; en P1 salta "La primera lección:" y el nombre de la lección); `cx` = lista `[[t_abs, x], …]` con la x del mundo (0–1920) que va al centro del Short en cada momento, para que el personaje u objeto clave quede dentro (la ventana vertical ve ~600 px de ancho del mundo: x±300). Ejemplo en `pruebas/shorts_v3/short_L10-1.json` (formato de gen_vert; en shorts.json usa las claves de arriba, por capítulo: `{"1": {"hook": [90.85, 95.2], "hook_text": "…", "body": 44.4, "cx": [[44, 965], …]}, …}`). Revisa cada uno con
```bash
python3 kit/largos/make_shorts.py $P - - N --fps 30 --solo-html                      # N = capítulo; escribe $P/vertN.html con lo de shorts.json
node kit/largos/snap.cjs $P $P/vsnaps_N 0.3,3,8,15,25,35,45 vertN.html               # tiempos del Short (0 = inicio del gancho)
```
   y mira los cuadros: personaje/objeto dentro de la pantalla, nada importante cortado, el gancho legible. Si un capítulo no tiene entrada en shorts.json, make_shorts.py calcula gancho y cuerpo solo y centra en x=960.
9. Sube al repo `largos/LNN_slug/`: `scenes.py`, `timing.json`, `shorts.json`, `fuentes.md` (si hay datos reales), `assets/c0..c6.mp3`, y `chunks.txt` con los trozos de render de **40 s** que cubren 0→TOTAL (ej. `0 40` / `40 80` / … / `280 TOTAL`; cortes en segundos enteros; el último termina en TOTAL). A 12 Mbps cada trozo pesa ~60 MB (cabe en el repo). Agrega la fila a `temas.md` (sección Videos largos, con su columna Plantilla) con estado `en proceso` y escribe `estado.txt` con `1 escenas listas`. Commit y push.

## Pasos 2 y 3 · Render (tareas "largo 2/4" y "largo 3/4")
Toma el LNN más reciente cuyo estado.txt tenga `1 escenas listas` y no tenga `4 publicado`. Monta $P (Preparación). La tarea 2/4 renderiza la **primera mitad** de las líneas de chunks.txt; la 3/4 la **segunda mitad** (y cualquier trozo que falte de la primera). Por cada trozo, en primer plano (timeout 600000):
```bash
cd $P && node /home/claude/quietmind/kit/largos/render_flat.cjs $P A B renders/parts/pNN.tmp.mp4 --fps 30 --workers 1 --bitrate 12M && mv renders/parts/pNN.tmp.mp4 renders/parts/pNN.mp4
```
(pNN = número de línea de chunks.txt con 2 dígitos, desde 00). `--workers 1`: en 2 núcleos es más rápido que 2. Cada trozo de 40 s tarda ~2–3 min (más si la escena es pesada). Revisa que pese < 95 MB; si no, vuelve a renderizarlo con `--bitrate 10M`. Si te sobra tiempo en la tarea 2/4, sigue con los trozos de la segunda mitad (la 3/4 salta los que ya estén). Saca 1 cuadro de cada trozo y míralo. Sube los trozos a `largos/LNN_slug/parts/` (commit por trozo, push con `-c push.negotiate=true`; si falla, `pull --rebase` y reintenta). Al final agrega `2 render A` o `3 render B` a estado.txt.

**Tarea 3/4, además: los 6 Shorts verticales (v3, sin audio).** Después de los trozos, por cada capítulo N de 1 a 6 que no esté en `largos/LNN_slug/vshorts/`, en primer plano (timeout 600000, uno por llamada):
```bash
python3 /home/claude/quietmind/kit/largos/make_shorts.py $P - - N --fps 30 --solo-video   # deja $P/vshorts/vN.mp4 (~70 MB, 1080×1920)
```
Cada uno tarda ~2–4 min. Saca 2 cuadros (uno en el gancho, uno a la mitad), míralos, y súbelo a `largos/LNN_slug/vshorts/vN.mp4` (commit por Short). Si no alcanza el tiempo, la tarea 4/4 renderiza los que falten. Agrega `3 shorts v3` a estado.txt cuando estén los 6.

## Paso 4 · Armar, publicar y cortar Shorts (tarea "largo 4/4")
1. Toma el LNN con `3 render B` y sin `4 publicado`. Si faltan trozos, renderízalos tú. Monta $P y copia `parts/*.mp4` a `$P/renders/parts/`.
2. Largo:
```bash
cd $P/renders && ls parts/p*.mp4 | sort | sed "s/.*/file '&'/" > list.txt
ffmpeg -y -v error -f concat -safe 0 -i list.txt -map 0:v -c copy full_5m.mp4
ffmpeg -y -v error -i $P/assets/voz.mp3 -i $P/assets/musica_larga.mp3 -filter_complex "[1]atrim=0:TOTAL,volume=0.2,afade=t=in:d=1.5,afade=t=out:st=TOTAL-4:d=4[m];[0][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[o]" -map "[o]" -c:a aac -b:a 160k audio.m4a
ffmpeg -v error -i audio.m4a -f null -   # no debe imprimir errores
# 2 pasadas, para la mejor calidad dentro de 95 MB. BR = int(730000 / TOTAL) - 170 (en k; 317 s → 2130k)
ffmpeg -y -v error -i full_5m.mp4 -c:v libx264 -preset medium -b:v ${BR}k -maxrate 3000k -bufsize 6000k -pass 1 -passlogfile $P/renders/lg -an -f null /dev/null
nohup ffmpeg -y -v error -i full_5m.mp4 -i audio.m4a -map 0:v -map 1:a -fps_mode passthrough -c:v libx264 -preset medium -b:v ${BR}k -maxrate 3000k -bufsize 6000k -pass 2 -passlogfile $P/renders/lg -c:a copy -shortest -movflags +faststart quietmind_LNN_slug.mp4 > pass2.log 2>&1 &
```
   (`full_5m.mp4` es el nombre histórico: ahora es el máster de los trozos a 12 Mbps.) La pasada 1 tarda ~3 min; la 2 tarda ~7–9 min, por eso va en segundo plano: mientras corre, haz los Shorts (punto 3) y luego espera con `while pgrep -f "pass 2" >/dev/null; do sleep 30; done` (en llamadas de ≤9 min). Debe pesar < 95 MB (si no, repite con BR más bajo). Revisa duración, número de cuadros (TOTAL×30) y 5 cuadros.
3. Shorts (del máster a 12 Mbps, calidad completa, 30 fps):
```bash
for N in 1 2 3 4 5 6; do python3 /home/claude/quietmind/kit/largos/make_shorts.py $P full_5m.mp4 shorts $N --fps 30; done
```
   (v3: usa `$P/vshorts/vN.mp4` de la tarea 3/4 y solo le pone audio, segundos por Short. Si falta alguno, lo renderiza: entonces corre **un capítulo por llamada**, timeout 600000. Si imprime "uso el recorte viejo", anótalo en el log.) Cada Short pesa ~1.4 MB por segundo (≈75 MB): cabe en el repo.
   Mira 2 cuadros de 2 Shorts (uno en el gancho del inicio, otro al final con "Envíaselo a quien lo necesite").
3b. **Portadas (pedido de Armando, 2026-12-24):** miniatura 16:9 del largo y portada vertical de cada Short, dibujadas desde las mismas escenas sin subtítulos ni títulos, con un texto corto en EB Garamond itálica grande (legible en el teléfono) y el kicker "QUIET MIND". Con `flat.html` (gen_flat) y `vertN.html` (`make_shorts.py … N --solo-html`) en $P:
```bash
node kit/largos/portadas/cover.cjs $P flat.html T "Línea 1|Línea 2" 170 300 th.png    # luego ffmpeg -vf scale=1280:720 -q:v 2 → miniatura_largo.jpg
node kit/largos/portadas/cover.cjs $P vertN.html T "Línea 1|Línea 2" 140 600 vcN.png # T = segundo absoluto del largo; luego → portada_shortN.jpg
```
   Elige T con personaje u objeto claro y sin letreros de la escena arriba (mira los PNG). Guárdalas en `largos/LNN_slug/portadas/` (se quedan en el repo) y pásalas a Metricool como `videoThumbnailUrl` (URL raw fijada al commit; aplica a YouTube video/Short y TikTok Business).
4. Sube a `videos/` el largo y los 6 Shorts y haz push. **Usa URLs fijadas al commit** (`https://raw.githubusercontent.com/ArmandoMar334/quietmind/$(git rev-parse HEAD)/videos/ARCHIVO.mp4`): la URL con `main` puede quedar cacheada en 404 unos minutos. Verifica cada una con curl (200 y tamaño) y pásale esa misma URL a Metricool.
5. Metricool (blogId 8320706, ver plantilla en PIPELINE.md):
   - Largo: YouTube y Facebook, no Instagram (es horizontal y largo) (`facebookData: {"type": "POST", "title": "<mismo título que YouTube>"}`, mismo texto). YouTube `type: "video"`, categoría `PEOPLE_BLOGS`, a las **12:00** de hoy (si ya pasó, en 5 minutos). Descripción con capítulos `MM:SS` (inicio de cada capítulo de timing.json, el primero 00:00) y 8–10 hashtags sin #shorts/#fyp/#parati. Al final: sección "Fuentes:" con los enlaces de `fuentes.md` (si hay) y el **aviso educativo** de PLANTILLAS.md.
   - Shorts: YouTube `type: "short"` + TikTok + Facebook (`facebookData: {"type": "REEL", "title": "<título de TikTok>"}`) + Instagram (`instagramData: {"type": "REEL", "showReelOnFeed": true, "isAiGenerated": false}`), en los **siguientes 6 horarios libres** (10:00, 16:00, 18:00) a partir de ahora, en orden de lección. "Libre" = no hay ningún post en Metricool a esa hora (consulta getScheduledPosts de los próximos 10 días). Título = gancho de la lección + emoji; texto con los 10 hashtags fijos + 1–2 del tema; menciona "Video completo en el canal"; si el Short usa un dato, su fuente principal; al final el **aviso educativo**.
   - Confirma que cada respuesta trae `media` en static.metricool.com.
6. Limpieza: `git rm` de los videos, de `largos/LNN_slug/parts/` y de `largos/LNN_slug/vshorts/`, estado.txt `4 publicado`, fila del largo en temas.md → `programado (planner)` y una fila por Short en la tabla principal (número LNN-1…LNN-6, publicación, `programado (planner)`), tema a la lista de usados de kit/GUIA.md, log en `log/AAAA-MM-DD_largo.md` (créditos restantes incluidos). Commit y push.
7. Si no queda ninguna fila "pendiente"/"en proceso" en temas.md y `videos/` está vacía, reinicia el historial del repo (rama huérfana con el contenido actual, commit, `git push -f origin HEAD:main`) para que no crezca.
