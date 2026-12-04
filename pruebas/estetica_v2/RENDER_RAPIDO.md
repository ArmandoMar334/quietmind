# Render rápido (gen_flat.py + render_flat.cjs) · prueba 2026-12-04

## Por qué tardaba
hyperframes toma una **captura de pantalla por cuadro** de la página completa (Chrome sin GPU) y luego codifica. Medido en la nube (2 núcleos):
- Dibujo de la escena v2: ~0.1 s por cuadro. Captura y codificación: ~0.35–0.9 s por cuadro. El dibujo **no** era el cuello de botella.
- Con 1 proceso fue más rápido que con 2 (69 s contra 82 s para 4 s de video): los dos procesos se estorban en 2 núcleos.

## Qué hace el render nuevo
- `kit/largos/gen_flat.py PROYECTO scenes.py TOTAL FPS` → `flat.html`: lee el **mismo scenes.py** (S, CUES, títulos) y dibuja todo en un solo lienzo: escenas con sus cruces, títulos EB Garamond itálica (entrada con blur/subida/opacidad), kicker, grano, viñeta y subtítulos palabra por palabra (con salto de línea).
- `node kit/largos/render_flat.cjs PROYECTO INICIO FIN salida.mp4 --fps 30 --workers N --bitrate 12M`: abre N Chromes, cada uno dibuja su parte y la **codifica dentro del navegador** (WebCodecs H.264). Sin capturas. Une las partes con ffmpeg (sin recodificar).
- Fuentes locales en `kit/assets/fonts/` (copiar a `$P/assets/fonts/`). Necesita `NODE_PATH=$(npm root -g)` para playwright.
- El audio se mezcla igual que hoy; al final `ffmpeg -i video.mp4 -i audio.m4a -c:v copy -c:a copy`.

## Resultados
| caso | hyperframes | render rápido |
|---|---|---|
| Prueba v2, 24 s a 30 fps (render + export 12 Mbps) | 328 s + 134 s = **462 s** | **74 s** (ya a 12 Mbps, sin export) |
| L05 completo 5:15 a 24 fps, estética actual | ~38 min (6 trozos de 6–7 min) | **8.7 min** (520 s) |
- Se ve igual: PSNR 37–38 dB contra el render de hyperframes en cuadros normales; la única diferencia visible es el desvanecido del título (unas décimas).
- Calidad del codificador del navegador a 12 Mbps: SSIM 0.985 contra 0.989 de x264; a simple vista no se distingue. Si se quiere el máximo, re-codificar con x264 `-preset medium` (no `slow`: misma calidad, 30 % menos tiempo).
- Estimado para un largo con la estética v2 a 30 fps: ~16 min en la nube (contra ~100 min con hyperframes).

## Límites
- Solo soporta lo que usan los largos: escenas en canvas, títulos/kicker de gen_h, subtítulos, grano. Si una escena agrega HTML/animaciones GSAP propias en `extra`, hay que portarlas.
- Cada sesión en la nube tiene 2 núcleos. En una PC con más núcleos, `--workers` = núcleos − 1 escala casi lineal.
