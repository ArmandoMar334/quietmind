# 2026-12-04 · Prueba de estética v2 (antes vs después) · L05 tramo 0–24 s

## Qué se hizo
- Montado L05 en /home/claude/vL05 (TOTAL 314.625), voz.mp3 y musica_larga.mp3 regenerados con align.py; timing.json original repuesto (sin cambios, verificado con diff). Sin generar voz en ElevenLabs.
- **ANTES:** render 0–24 s con el sistema actual (24 fps, cine_h.js + gen_h.py) y export libx264 2200k + audio (voz + música ×0.2, loudnorm, recortado a 24 s).
- **DESPUÉS:** copia aparte /home/claude/vL05b con `kit/largos/cine_v2.js` (nuevo, `window.V2`), `kit/largos/gen_h_v2.py` (copia de gen_h.py: carga cine_v2.js, grano a 30 fps, corte limpio del último subtítulo) y `pruebas/estetica_v2/scenes.py`. Render a 30 fps, export libx264 -preset slow 12M/14M, mismo audio.
- Mejoras: personaje y transeúntes con proporciones reales (perfil, respiración, caminata sin patinar, chamarra con vuelo, cabello, manos al bolsillo), 5 capas con neblina atmosférica y parallax, cámara con acercamiento/paneo continuo, rayos volumétricos + polvo iluminado + rim light cálido + gradación con negros profundos, bordes orgánicos (suelo, montañas, árboles, pasto, postes), aves con ala de 2 segmentos y desenfoque de movimiento. Detalle en pruebas/estetica_v2/NOTAS.md.
- Revisión: snapshots en 1, 4, 7, 10, 12, 14, 16, 18, 20, 23 s + recortes a 2× del personaje; 4 cuadros del archivo final.
- No se tocaron cine_h.js, gen_h.py, align.py, make_shorts.py ni PIPELINE*.md. Nada publicado en Metricool ni redes.

## Problemas encontrados y resueltos
- `ctx.filter = "blur()"` aplicado a muchos trazos (pasto del primer plano) costaba ~9 s por cuadro en el render por software. Se quitó; el blur de los rayos se hace en el lienzo de 1/4 de resolución. Quedó en ~0.1 s de dibujo por cuadro.
- Línea fantasma sobre los transeúntes: drawImage muestreaba píxeles vecinos del lienzo auxiliar; se limpia con margen.

## Tiempos de render (0–24 s, máquina de 2 núcleos)
| | cuadros | render hyperframes | export final |
|---|---|---|---|
| ANTES (24 fps) | 576 | 173 s | ~5 s (veryfast 2200k) |
| DESPUÉS (30 fps) | 720 | 328 s | 134 s (slow 12M) |
DESPUÉS ≈ 1.9× el render (≈1.25× por los cuadros extra de 30 fps, ≈1.5× por el dibujo más rico) + el export lento. Para un largo de 5:15 eso son ~72 min de render (hoy ~38) + ~30 min de export con -preset slow: las tareas 2/4 y 3/4 tendrían que partir en trozos de ≤30 s.

## Tamaños
- ANTES 24 s: 7.2 MB · DESPUÉS 24 s: 36.3 MB (12 Mbps) · comparación 49 s: 76.2 MB.
- A 12 Mbps un largo de 5:15 pesaría ~480 MB → no cabe en el repo (100 MB por archivo); habría que usar releases.

## Acceso al repo
- En la tarea programada original, `git push` y la API de GitHub (releases) dieron 403 ("ArmandoMar334/quietmind is not in this session's authorized repository set"); los videos se mandaron por la sesión y los commits quedaron solo locales.
- **Resuelto el mismo día:** los dos commits (estética v2 y render rápido) se subieron a `main` desde otra sesión con permiso de push, aplicados como parche.
- **Sigue pendiente:** crear el release `prueba-estetica-v2` y probar subidas >100 MB por releases.

## Seguimiento: reducir tiempos de render
- Nuevo render sin capturas: `kit/largos/gen_flat.py` + `kit/largos/render_flat.cjs` (+ fuentes en kit/assets/fonts). Detalle en pruebas/estetica_v2/RENDER_RAPIDO.md.
- Prueba v2 24 s: 462 s → 74 s. L05 completo (estética actual, 24 fps): ~38 min → 8.7 min, 7551 cuadros, revisado en 4 cuadros.
