# Prueba animación v4 (2026-12-28) · L16 "Lo que las abejas te enseñan", capítulo 2 (La gota)

Pedido de Armando: "mejorar las animaciones de Quiet Mind, evolucionarlas". Mismo guion, misma voz (sin gastar créditos),
mismas escenas (`largos/L16_.../scenes.py`). Solo cambia el kit del Short vertical, así que **todo Short futuro lo
recibe solo**, sin que la tarea 1/4 escriba nada distinto. **Esperando el sí de Armando: main no se tocó.**

Archivos: `quietmind_L16-2_la_gota_nuevo.mp4` (Short completo, 52.8 s), `comparacion_antes_nuevo.mp4` (22 s, antes y
nuevo lado a lado), `comparacion.jpg` (gancho, flor y frasco: antes / nuevo).

## Qué cambió (kit/largos/vert_v4.js, gen_vert.py, cine_v2.js)
| # | Antes (v3) | Nuevo (v4) |
|---|---|---|
| 1 | Encuadre fijo: en el teléfono casi no se mueve (la cámara de la escena hace 1.0→1.1 en 20 s) | Cámara vertical propia encima de la de la escena: empuje lento continuo, acento de zoom suave (±5 %) en cada frase, acercamiento extra en la última frase (la más fuerte), pulso de mano muy leve |
| 2 | Gancho: imagen quieta con la frase encima | La escena se acerca durante el gancho; la frase se ve completa desde el primer cuadro (tenue) y cada palabra se enciende cuando la voz la dice |
| 3 | Gancho → cuerpo: corte a negro | Empuje rápido + destello cálido del color de la escena, y el cuerpo "llega" con un zoom que se asienta |
| 4 | Subtítulos de hasta 4 líneas (la frase entera) | Bloques cortos (≤ 5 palabras, ≤ 2 líneas), la palabra que se dice crece un poco y se calienta, contorno oscuro para leer sobre cielos claros |
| 5 | Luz plana | Brillo cinematográfico (bloom a 1/4 y 1/8 de resolución: solo las luces) |
| 6 | — | Bokeh en primer plano (discos desenfocados cerca de la cámara, con parallax) que toma el color medio de la escena |
| 7 | Personaje quieto = estatua; dibujado a la resolución del mundo y estirado ×1.78 (se veía suave) | `V.figure`: el peso, la cabeza y los brazos se mueven un poco cuando está quieto (`still: true` lo apaga) y se dibuja a la resolución real del Short (más nítido) |

Costo: render del Short 2 min 47 s contra 2 min 22 s (+18 %). Mismo peso (~64 MB).
Apagar v4 en un Short: `QM_V3=1 python3 kit/largos/make_shorts.py …` (o `"v4": false` en el json de gen_vert) → sale idéntico al v3.

## Si Armando dice que sí
1. Merge de la rama a main (kit/largos/gen_vert.py, vert_v4.js, cine_v2.js). Las tareas 3/4 y 4/4 no cambian de comando.
2. Agregar en PIPELINE_LARGOS.md una línea "Desde L18: Shorts v4" con el enlace a esta nota.
