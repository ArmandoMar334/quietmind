# Prueba Shorts v3 (2026-12-22) · aprobada por Armando el 2026-12-22

Armando dijo que sí: desde L15 la automatización usa esto (ver PIPELINE_LARGOS.md). `gen_vert.py` y `snap.cjs` se movieron a `kit/largos/`, y `make_shorts.py` ya hace todo (gancho, cuerpo, render vertical y audio).

## Qué cambia frente a make_shorts.py
1. **Vertical nativo.** Hoy el Short es un cuadro de 1080×1080 recortado del largo horizontal, encima de una copia borrosa (el 44 % de la pantalla es relleno). `gen_vert.py` dibuja la misma escena (mismo `scenes.py`) directo en 1080×1920: una ventana 9:16 del mundo, ampliada ×1.78 y dibujada a resolución completa (no se reescala un video). La ventana sigue al personaje con `cx` (claves de tiempo absoluto → x del mundo).
2. **Gancho en el primer segundo.** El Short empieza con la frase más fuerte del capítulo (tramo `hook`, misma voz, sin gastar créditos) en letra grande, y luego el capítulo sin "La primera lección: …".
3. Subtítulos más grandes (58 px) en la franja 1430–1580, marca arriba, cierre "Envíaselo a quien lo necesite" en vez de "Video completo en el canal".

## Uso
```bash
python3 kit/largos/gen_vert.py $P $P/scenes.py pruebas/shorts_v3/short_L10-1.json   # escribe $P/flat.html (vertical)
node kit/largos/snap.cjs $P $P/snaps 0.2,5,20,40                                      # cuadros sueltos para revisar
node kit/largos/render_flat.cjs $P 0 DURACION_SHORT renders/v_raw.mp4 --fps 30 --workers 3 --bitrate 14M
# audio: voz del tramo hook + voz del cuerpo (concat), música desde el inicio del capítulo a 0.2, loudnorm -14
```
Render de la prueba: 55.5 s en ~72 s (3 procesos). Archivo: `quietmind_prueba_L10-1_vertical.mp4` (L10, capítulo 1, La presión).
