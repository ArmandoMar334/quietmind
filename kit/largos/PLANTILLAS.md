# Quiet Mind · Plantillas narrativas de los largos (aprobadas por Armando el 2026-12-04)

Motivo: la política de contenido no auténtico de YouTube no monetiza el contenido que "looks like it's made with a template" ni el contenido de IA con "generic or unoriginal templates giving the impression of mass production". Revisan el canal completo: portada, videos más vistos y más recientes. Del L01 al L05 todos usaron el mismo molde, así que a partir del L06 se rota entre estas 6 plantillas.
Documento completo: https://claude.ai/artifact/Rgnic2CGik5YjhqvES1jj6

Todas conservan los **7 capítulos** del flujo (`=== CAP N: TÍTULO ===`):
- CAP 0: intro (gancho).
- CAP 1–5: bloques de unos 40–50 s (90–120 palabras) que funcionan solos como Short y cierran con una frase fuerte.
- CAP 6: cierre con frase citable.

align.py, el render y make_shorts.py no cambian.

## Las 6 plantillas
| Plantilla | Fórmula de título | Cómo avanza | Mundo visual | Fuentes |
|---|---|---|---|---|
| P1 · Lecciones de la naturaleza | Lo que X te enseña | 5 lecciones de un elemento natural; CAP 1–5 abren con "La primera lección: …" | Un paisaje distinto por lección | Al menos 1 dato verificable por lección |
| P2 · La historia de alguien | El [oficio] que [conflicto] | Personaje ficticio con nombre en 5 actos: deseo, obstáculo, caída, ayuda, cambio. CAP 6 vuelve a "ti" | El mismo personaje y lugar en todo el video; el lugar cambia con el tiempo | No aplica (ficción original) |
| P3 · La fábula, otra vez | Lo que nadie te dijo de [fábula o mito] | CAP 0 cuenta la fábula completa (~40 s); CAP 1–5 son cinco lecturas que contradicen la moraleja o la llevan más lejos | Grabado o mural antiguo con luz cálida | Texto original citado (Esopo, Ovidio…); solo dominio público |
| P4 · La historia real | [Lugar o año]: [hecho real] | Caso histórico documentado en 5 momentos, cada uno con su lección | Reconstrucción en silueta, fechas y mapa en pantalla | **Obligatorias**: 2–4 fuentes serias |
| P5 · Cinco cartas | Cinco cartas que nunca enviaste (o variante) | 5 cartas ("Querido/a…") a destinatarios distintos, cada una con su tono | Papel, tinta y una ventana que cambia de luz en cada carta | No aplica |
| P6 · Lo que dice la ciencia | 5 cosas que tu mente hace sin avisarte (o variante) | 5 hallazgos de psicología con autor y año, cada uno con una escena cotidiana y una idea práctica general | Líneas de luz sobre siluetas: el "mapa" de lo que pasa por dentro | **Obligatorias**: el estudio de cada hallazgo |

Primeros temas propuestos:
- P2: El relojero que siempre llegaba tarde.
- P3: Ícaro: no era el sol, era la prisa.
- P4: 1915, el barco atrapado en el hielo (Shackleton y el Endurance).
- P5: Cinco cartas que nunca enviaste.
- P6: efecto reflector, 66 días para un hábito, intenciones de implementación, adaptación hedónica y sesgo de negatividad.

Cuidado por plantilla:
- **P4:** nada inventado ni dramatizado como si fuera real. Si un dato es dudoso o es leyenda, se dice en el guion o se quita.
- **P5:** no usar la carta a tu yo del futuro (ya salió como Short). Sin autolesión ni duelo explotado: la carta a alguien que se fue habla de gratitud.
- **P6:** solo hallazgos con evidencia sólida y replicada. Sin consejos médicos ni psicológicos personales.
- **Todas:** el narrador nunca se presenta como psicólogo, coach, médico ni asesor financiero. Sin fórmulas emocionales manipuladoras (pérdida o tristeza repetidas sin arco).

## Reglas de rotación
1. Nunca dos largos seguidos con la misma plantilla. En cualquier tramo de 6 largos seguidos, al menos 4 plantillas distintas.
2. P1 va como máximo en 1 de cada 4 largos.
3. Cada plantilla usa su fórmula de título y una primera frase nueva. Nunca se reutiliza el gancho de un video anterior.
4. Lo fijo (kicker "QUIET MIND", cierre de marca) dura menos de 10 s por video.
5. Orden a partir del L06: **P2 → P6 → P3 → P4 → P1 → P5**. Después se repite cambiando el orden y respetando la regla 1.
6. La plantilla de cada largo se anota en la columna "Plantilla" de `temas.md`.
7. **Ajuste de la revisión semanal del 2026-12-27 (por números):** en YouTube Shorts, los Shorts de P1 (volcanes, aves) y P5 (cartas) promediaron ~600–700 vistas, y los de P3 (Ícaro) y P4 (Shackleton) ~70–100 (TikTok y Facebook parejos, ~400 y ~220). Las reglas 1 y 2 siguen igual, pero el siguiente ciclo va así: **L18 P2 → L19 P6 → L20 P1 → L21 P5 → L22 P4 → L23 P3**, poniendo P1 y P5 lo antes que dejan las reglas. En P3 y P4 cada bloque debe cerrar con una frase sobre *ti* (lo que sientes o haces hoy), no sobre el hecho histórico.

## Fuentes
1. Todo dato que el guion presente como real (cifra, fecha, estudio, comportamiento de un animal) se verifica **antes de generar la voz**: búscalo en la web y abre la página (no basta el resumen del buscador). Prefiere fuentes primarias o serias.
2. Si no se confirma, quítalo o cuéntalo como leyenda ("se dice que…").
3. Guarda las fuentes en `largos/LNN_slug/fuentes.md` (una línea por fuente: `- [Título](URL) — qué dato respalda`).
4. La descripción del largo termina con una sección "Fuentes:" de 2–4 enlaces. Los Shorts que usan un dato llevan su fuente principal en el texto.

## Aviso educativo
Va al final de la descripción de **cada largo y cada Short**:

> Quiet Mind comparte historias y reflexiones con fines educativos y de inspiración. No es asesoría psicológica, médica, legal ni financiera. Si estás pasando por un momento difícil, busca apoyo de un profesional o de alguien de confianza.

En los largos **P4 y P6** va además 2 s en pantalla al cierre: Inter de 26 px, rgba(255,255,255,0.7), y≈860, fuera de la franja de subtítulos:

> Contenido educativo. No sustituye la orientación de un profesional.

Este aviso **no** es una etiqueta de IA: sigue prohibido poner isAiGeneratedContent / isAigc.
