# Prueba de estética v2 (2026-12-04) · L05, tramo 0–24 s

Comparación ANTES (sistema actual) vs DESPUÉS (ayudantes nuevos de `kit/largos/cine_v2.js`), mismo guion, voz, música, títulos y subtítulos.
Archivos: `scenes.py` (escena del DESPUÉS), `kit/largos/cine_v2.js` (ayudantes `window.V2`), `kit/largos/gen_h_v2.py` (generador). **El flujo actual (cine_h.js, gen_h.py, align.py, make_shorts.py, PIPELINE*.md) no se tocó.**

## Qué cambió y cómo usarlo

| # | Mejora | Ayudante | Notas de uso |
|---|---|---|---|
| 1 | Personaje con proporciones reales | `V.figure(ctx, x, y, h, o)` | Perfil mirando a +x (`flip` para la izquierda). Hombros, cuello, cabello (`hair: short/long/bun`), chamarra con vuelo al viento (`coat: jacket/long`), muslos/pantorrillas/zapatos con forma, `build` (ancho), `bag`. Postura: `hunch` (encorvado: hombros y cabeza hacia adelante), `look` (mira arriba), `pockets` (manos al bolsillo con IK). Respiración automática con `t`. **Caminata sin patinar:** pasa `walk = distancia_recorrida / (h/180 * 22.3)`. |
| 1b | Gente que pasa | mismo `V.figure` | Varía `hair/coat/build/bag/seed`. Los lejanos van en una capa con profundidad <1 y con relleno teñido del color del horizonte (se ven más lejos). |
| 2 | Profundidad 3–5 capas | `V.range`, `V.treeline`, `V.haze` | Cordillera lejana (más clara, más bruma) → colinas → árboles/casas → suelo → primer plano desenfocado. Cada capa mezcla su color con el del horizonte: más lejos = más mezcla. Bandas de neblina (`V.haze`) entre capas. |
| 3 | Cámara viva | `V.camLayer(ctx, cam, depth, fn)` | `cam = {x, y, z, fx, fy}` con `K([...])` (easing). Cada capa se dibuja con su profundidad → parallax automático (0 = cielo fijo, 1 = plano del personaje, 1.35 = primer plano). Foco del zoom en los pies (`fy` = suelo) para que nada baje a la zona de subtítulos. `V.proj` da la posición en pantalla de algo de una capa (p. ej. el sol para los rayos). |
| 4 | Luz | `V.sun`, `V.rays`, `V.motes`, `rim` de `V.figure`, `V.grade` | Rayos volumétricos dibujados a 1/4 de resolución, escalados y con blur (baratos). El polvo (`V.motes`) brilla más donde pasan los rayos. Rim light cálido sólo del lado del sol (`light: +1/-1`) + halo suave (`glow`). `V.grade` al final: negros profundos abajo, calidez cerca del sol y frío arriba (sin velos grises). |
| 5 | Bordes orgánicos | `V.ground`, `V.range`, `V.treeline`, `V.grass`, `V.pole`, `V.wires` | Bordes con ruido fractal (`V.fbm`), pasto con viento, postes de madera con travesaño e aisladores, cables con catenaria y leve vaivén. Nada de trapecios planos. |
| 6 | Aves | `V.bird`, `V.perch` | Ala de dos segmentos (brazo + mano con retraso), golpe hacia abajo más rápido que la subida, cuerpo que sube y baja. Desenfoque de movimiento: pasa `vx, vy` = desplazamiento en px por cuadro (posición(T) − posición(T − 1/30)). `V.perch`: ave posada que gira la cabeza y mueve la cola; `crouch` antes de despegar. |
| 7 | Fluidez | `gen_h_v2.py … 30` + `render --fps 30` | Grano a 30 cuadros/s. Export final: `-c:v libx264 -preset slow -b:v 12M -maxrate 14M -bufsize 24M`. |

Se conservan: mundo oscuro con luz cálida de amanecer, títulos EB Garamond itálica, grano, viñeta, subtítulos palabra por palabra, zona segura de Shorts (personaje en x 960, pies en y≈864; nada importante abajo de 880).

## Cómo aplicarlo a un largo futuro
1. Montaje igual que en PIPELINE_LARGOS.md, y además: `cp kit/largos/cine_v2.js $P/assets/`.
2. Generar con `python3 kit/largos/gen_h_v2.py $P $P/scenes.py TOTAL nombre 30` (en vez de gen_h.py).
3. En el `PRE` del scenes agregar `const V = window.V2;` y armar cada escena con `cam` + `V.camLayer` por capas (ver `scenes.py` de aquí como plantilla). Los ayudantes viejos (DES, MAR, BOS, EST, AVE) siguen disponibles y se pueden mezclar.
4. Render con `--fps 30` y chunks.txt con cortes en múltiplos de 1/30 s (o de 0.1 s, que es múltiplo de 1/30 y de 1/24 cada 0.5 s… lo más simple: cortes en segundos enteros y el último en TOTAL redondeado hacia arriba a 1/30).
5. Export final del largo con el bitrate alto (12 Mbps) → un largo de 5 min pesa ~450 MB: ya **no cabe en el repo** (límite 100 MB por archivo); hay que pasarlo a Metricool por un release de GitHub o bajar el bitrate (ver log de la prueba).
6. Shorts: `make_shorts.py` funciona igual sobre los trozos a 30 fps.

## Costo de render (ver log/2026-12-04_prueba_estetica.md)
Ver tiempos medidos en el log. Fuentes del costo extra: 30 fps (+25 % de cuadros) y el dibujo más pesado (siluetas en lienzo auxiliar, rayos con blur, 150 aves con estelas). Las tareas 2/4 y 3/4 deberían partir el render en trozos más cortos (≤30 s) para no pasar el límite de tiempo de cada comando.
