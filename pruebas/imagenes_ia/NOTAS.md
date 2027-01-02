# Prueba: Shorts con imágenes IA con movimiento + voz latina (2027-01-02)

Pedido de Armando (1 ene 2027): diseñar una mejor manera de hacer los videos de Quiet Mind y ver si conviene otra IA.
Nada de la producción diaria, las tareas programadas ni Metricool cambió con esta prueba.

## Qué es la muestra
`quietmind_prueba_luciernaga_imagenes_ia.mp4` (50.5 s, 1080×1920, 30 fps, −14.7 LUFS, 71 MB).
Mismo texto del capítulo 2 de L19 ("La luciérnaga"), pero:
- **Imágenes:** 5 fotos fotorrealistas generadas con Seedream 5 Lite en ElevenLabs (9:16, 2K), `img1..img5.jpg`.
- **Movimiento:** empuje lento de cámara distinto por imagen, golpe de zoom en el gancho, cruces de 0.6 s,
  luciérnagas de luz dibujadas por código, grano y viñeta (`imgshort.py`, Python + PIL + ffmpeg, sin Chrome).
- **Voz:** "Brian - Calm & Reflective Narrator" (voice_id `PyiXdGfy8z7Qvqtx4ruL`, español latino), eleven_v3,
  en lugar de Chuck Miller (voz estadounidense). ElevenLabs devuelve los tiempos de cada palabra, así que los
  subtítulos salen exactos sin align.py (`words.txt`).
- **Subtítulos:** bloques de 3 palabras grandes, la palabra que suena en ámbar; gancho en EB Garamond itálica.
- Costo real: 5 imágenes × 212 + voz 597 = **1,657 créditos (~$0.30)**. Render: 5 min en 4 núcleos.

Para rehacerla: `python3 imgshort.py DIR salida.mp4` con img1..5.png, voz.mp3, words.txt y musica.mp3 en DIR,
y luego re-codificar con `-crf 20 -maxrate 11M -bufsize 22M` para que quede < 95 MB (el grano infla el peso).

## Propuestas comparadas (precios revisados el 1 ene 2027)
Plan actual: ElevenLabs Creator anual ($220/año ≈ $18/mes), 131,566 créditos al mes; ~72,000 se van en voz
(un largo de ~4,800 caracteres cada 2 días).

| Opción | Calidad | Costo extra al mes | Automatizable |
|---|---|---|---|
| A. Imágenes IA con movimiento (esta prueba) | Alta, estilo propio | $0 con 3 o 4 imágenes por Short: 90 Shorts × ~650 caracteres de voz (≈58k) + 90 × 3.5 imágenes (≈67k) ≈ 125k de 131k. Con 5 por Short haría falta subir de plan | Sí, igual que hoy |
| B. Video de archivo real (Pexels, gratis) | Alta pero genérica: los mismos clips los usan muchos canales | $0 (requiere cuenta y clave gratis de Pexels; crédito a Pexels) | Sí |
| C. Clips de video IA (Kling 2.5 Turbo en ElevenLabs, ~2,121 créditos / 5 s) | La mejor | 1 clip por Short ≈ 191k créditos → plan Pro $99/mes; video completo ≈ $3.50 por Short | Sí, pero caro |
| D. Mejorar lo actual (animación v4 por código del 28 dic + voz latina) | Media | $0 | Sí |

Notas:
- YouTube aclaró en julio 2026 que no monetiza contenido "repetitivo o con plantilla", incluidas las presentaciones
  de imágenes sin movimiento. Por eso A lleva cámara, luz animada y escenas nuevas en cada Short.
- Higgsfield Starter ($19/mes) trae imágenes Seedream 5 Lite ilimitadas, pero su conector aquí es de solo lectura;
  no está probado que las sesiones automáticas puedan generar con él.
