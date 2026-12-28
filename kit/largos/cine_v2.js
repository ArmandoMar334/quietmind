/* Quiet Mind · ayudantes v2 (prueba de estética 2026-12-04).
   Se carga DESPUÉS de cine.js (usa window.CINE). No reemplaza nada: agrega window.V2.
   Todo es función pura del tiempo (determinista), igual que cine.js.
   Contenido:
     V2.n1 / V2.fbm ........ ruido 1D suave (bordes orgánicos)
     V2.camLayer ........... cámara con parallax por profundidad (z, paneo, foco)
     V2.proj ............... posición en pantalla de un punto de una capa
     V2.sky / V2.sun ....... cielo por paradas y sol con bloom + destello anamórfico
     V2.streaks ............ nubes estratos alargadas, iluminadas según el sol
     V2.range .............. cordillera/colinas con borde fractal y neblina por distancia
     V2.haze ............... banda de neblina atmosférica
     V2.treeline ........... árboles y casas lejanos (silueta orgánica)
     V2.ground ............. suelo con borde irregular + luz de contorno hacia el sol
     V2.grass .............. matas de pasto con viento
     V2.pole / V2.wires .... postes de madera y cables con catenaria
     V2.rays ............... rayos volumétricos suaves (render a 1/4 y escalado)
     V2.motes .............. polvo flotando, más brillante dentro de los rayos
     V2.figure ............. persona de perfil con proporciones reales, respiración,
                             ciclo de caminata sin patinar, chamarra con vuelo, cabello,
                             rim light del lado del sol
     V2.longShadow ......... sombra alargada en el suelo
     V2.bird ............... ave en vuelo: ala de 2 segmentos, golpe asimétrico, cuerpo
                             que sube y baja, desenfoque de movimiento por velocidad
     V2.perch .............. ave posada con gestos (cabeza, cola)
     V2.grade .............. gradación final: negros profundos abajo, calidez cerca del sol
*/
(function () {
  const C = window.CINE, W = C.W, H = C.H, V = {};
  const mix = C.mixc, rgba = C.rgba;

  // ---------------------------------------------------------------- ruido
  const hash = (i, s) => { let h = (i * 374761393 + s * 668265263) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
  V.n1 = (x, s = 1) => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return C.lerp(hash(i, s), hash(i + 1, s), u) * 2 - 1; };
  V.fbm = (x, s = 1, oct = 4) => { let a = 0, amp = 1, fr = 1, n = 0; for (let k = 0; k < oct; k++) { a += V.n1(x * fr, s + k * 17) * amp; n += amp; amp *= 0.5; fr *= 2.03; } return a / n; };

  // ---------------------------------------------------------------- cámara
  // cam = {x, y, z, fx, fy}. depth 0 = infinito (no se mueve), 1 = plano del personaje, >1 primer plano
  V.camLayer = (ctx, cam, d, fn) => { const z = 1 + (cam.z - 1) * d;
    ctx.save(); ctx.translate(cam.fx, cam.fy); ctx.scale(z, z); ctx.translate(-cam.fx - cam.x * d, -cam.fy - cam.y * d); fn(); ctx.restore(); };
  V.proj = (cam, d, x, y) => { const z = 1 + (cam.z - 1) * d; return [cam.fx + (x - cam.x * d - cam.fx) * z, cam.fy + (y - cam.y * d - cam.fy) * z]; };

  // ---------------------------------------------------------------- cielo y sol
  V.sky = (ctx, stops, y0 = 0, y1 = H) => { const g = ctx.createLinearGradient(0, y0, 0, y1);
    for (const [p, c] of stops) g.addColorStop(p, rgba(c, 1)); ctx.fillStyle = g; ctx.fillRect(-400, -400, W + 800, H + 800); };
  V.sun = (ctx, x, y, r, a, o = {}) => { if (a <= 0.01) return;
    C.glow(ctx, x, y, r * 16, o.outer || [255, 120, 60], 0.32 * a);
    C.glow(ctx, x, y, r * 6, [255, 170, 100], 0.55 * a);
    C.glow(ctx, x, y, r * 2.2, [255, 225, 170], 0.85 * a);
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = rgba([255, 244, 220], a); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill();
    // destello anamórfico horizontal muy sutil
    const g = ctx.createLinearGradient(x - r * 30, 0, x + r * 30, 0);
    g.addColorStop(0, rgba([255, 170, 110], 0)); g.addColorStop(0.5, rgba([255, 200, 150], 0.22 * a)); g.addColorStop(1, rgba([255, 170, 110], 0));
    ctx.fillStyle = g; ctx.fillRect(x - r * 30, y - 2.2, r * 60, 4.4); ctx.restore(); };

  // nubes estratos: elipses largas, más cálidas cerca del sol
  V.streaks = (ctx, t, o) => { const r = C.rng(o.seed || 4), n = o.n || 10, sx = o.sunX ?? 1500, sy = o.sunY ?? 800;
    for (let i = 0; i < n; i++) { const bx = r() * (W + 900) - 450, by = C.lerp(o.y0, o.y1, r()), rw = 260 + r() * 520, rh = 22 + r() * 30;
      const x = bx + t * (o.drift ?? 5) * (0.6 + r()), d = Math.hypot(x - sx, (by - sy) * 2) / 1400, lit = C.clamp(1 - d) * (o.warm ?? 1);
      const col = mix(o.col || [70, 66, 92], o.lit || [255, 170, 120], lit * 0.85);
      C.soft(ctx, x, by, rw, rh, col, (o.alpha ?? 0.35) * (0.5 + 0.5 * r()));
      C.soft(ctx, x + rw * 0.1, by + rh * 0.35, rw * 0.6, rh * 0.45, mix(col, [255, 220, 180], lit * 0.7), (o.alpha ?? 0.35) * 0.5 * lit); } };

  // ---------------------------------------------------------------- paisaje por capas
  // o: base, amp, freq, seed, col, colB (abajo), rim, rimA, sunX, x0, x1, detail
  V.range = (ctx, o) => { const x0 = o.x0 ?? -500, x1 = o.x1 ?? W + 500, st = o.step || 8, det = o.detail ?? 0.18;
    const yAt = (x) => o.base - o.amp * (0.5 + 0.5 * V.fbm(x * o.freq, o.seed, 5)) - o.amp * det * V.fbm(x * o.freq * 9, o.seed + 3, 3);
    let minY = 1e9; const pts = []; for (let x = x0; x <= x1; x += st) { const y = yAt(x); pts.push([x, y]); minY = Math.min(minY, y); }
    ctx.save(); ctx.beginPath(); ctx.moveTo(x0, H + 300); for (const [x, y] of pts) ctx.lineTo(x, y); ctx.lineTo(x1, H + 300); ctx.closePath();
    const g = ctx.createLinearGradient(0, minY, 0, o.base + (o.depth || 160));
    g.addColorStop(0, rgba(o.col, 1)); g.addColorStop(1, rgba(o.colB || o.col, 1)); ctx.fillStyle = g; ctx.fill();
    if ((o.rimA || 0) > 0.01) { ctx.clip(); ctx.globalCompositeOperation = "lighter";
      const sx = o.sunX ?? 1500, gr = ctx.createLinearGradient(sx - 1100, 0, sx + 400, 0);
      gr.addColorStop(0, rgba(o.rim, 0)); gr.addColorStop(0.75, rgba(o.rim, o.rimA)); gr.addColorStop(1, rgba(o.rim, o.rimA * 0.6));
      ctx.strokeStyle = gr; ctx.lineWidth = o.rimW || 3; ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y + 1) : ctx.moveTo(x, y + 1)); ctx.stroke(); }
    ctx.restore(); return yAt; };
  V.haze = (ctx, y, h, col, a) => { if (a <= 0.01) return; const g = ctx.createLinearGradient(0, y - h, 0, y + h * 0.6);
    g.addColorStop(0, rgba(col, 0)); g.addColorStop(0.65, rgba(col, a)); g.addColorStop(1, rgba(col, 0)); ctx.fillStyle = g; ctx.fillRect(-500, y - h, W + 1000, h * 1.6); };

  // árboles y casas lejanos: una sola silueta (unión de formas)
  V.treeline = (ctx, o) => { const r = C.rng(o.seed || 9), base = o.base, x0 = o.x0 ?? -400, x1 = o.x1 ?? W + 400;
    ctx.save(); ctx.fillStyle = rgba(o.col, 1);
    ctx.beginPath(); ctx.moveTo(x0, H + 300); for (let x = x0; x <= x1; x += 10) ctx.lineTo(x, base + 4 * V.fbm(x * 0.01, o.seed)); ctx.lineTo(x1, H + 300); ctx.closePath(); ctx.fill();
    let x = x0; while (x < x1) { const k = r();
      if (k < 0.16 && !(o.noHouseIn && x > o.noHouseIn[0] && x < o.noHouseIn[1])) { // casa
        const w = 46 + r() * 50, h = 26 + r() * 22, rf = 14 + r() * 12; ctx.beginPath(); ctx.rect(x, base - h, w, h + 6); ctx.moveTo(x - 5, base - h); ctx.lineTo(x + w * 0.5, base - h - rf); ctx.lineTo(x + w + 5, base - h); ctx.closePath(); ctx.fill();
        if (r() < 0.6) ctx.fillRect(x + w * 0.72, base - h - rf * 0.9, 6, rf * 0.7);
        if (o.win && r() < 0.5) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = rgba([255, 190, 120], o.win); ctx.fillRect(x + w * 0.3, base - h * 0.62, 5, 6); ctx.restore(); }
        x += w + 8 + r() * 30; }
      else { // árbol: copa con borde fractal (ancha, álamo o pino)
        const kind = r(), th = (o.h || 60) * (0.5 + r() * 0.75) * (kind > 0.82 ? 1.45 : 1), cw = th * (kind > 0.82 ? 0.16 : kind > 0.66 ? 0.22 : 0.34 + r() * 0.2), tx = x + cw, sd = Math.floor(r() * 999);
        ctx.fillRect(tx - 1.2, base - th * 0.4, 2.4, th * 0.4 + 4);
        ctx.beginPath(); const cy = base - th * (kind > 0.66 && kind <= 0.82 ? 0.45 : 0.58), ry = th * (kind > 0.66 && kind <= 0.82 ? 0.55 : 0.42);
        for (let i = 0; i <= 48; i++) { const a = i / 48 * 6.283, pine = kind > 0.66 && kind <= 0.82, rr = 1 + 0.22 * V.fbm(a * 2.2 + sd, sd, 3) + (pine ? 0.25 * Math.abs(Math.sin(a * 6)) : 0);
          let px = tx + Math.cos(a) * cw * rr * (pine ? (0.25 + 0.75 * (Math.sin(a) + 1) / 2) : 1), py = cy + Math.sin(a) * ry * rr * (Math.sin(a) > 0 ? 0.7 : 1);
          i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); } ctx.closePath();
        ctx.fill(); x += cw * (0.8 + r() * 1.8) + (r() < 0.25 ? 40 + r() * 80 : 0); } }
    ctx.restore(); };

  // suelo cercano con borde irregular, gradiente y contorno cálido hacia el sol
  V.ground = (ctx, o) => { const x0 = -500, x1 = W + 500, st = 6;
    const yAt = (x) => o.y + (o.amp ?? 6) * V.fbm(x * 0.006, o.seed || 3, 4) + (o.amp ?? 6) * 0.35 * V.fbm(x * 0.05, (o.seed || 3) + 9, 2);
    ctx.save(); ctx.beginPath(); ctx.moveTo(x0, H + 400); const pts = [];
    for (let x = x0; x <= x1; x += st) { const y = yAt(x); pts.push([x, y]); ctx.lineTo(x, y); } ctx.lineTo(x1, H + 400); ctx.closePath();
    const g = ctx.createLinearGradient(0, o.y - 10, 0, o.y + 220); g.addColorStop(0, rgba(o.col, 1)); g.addColorStop(1, rgba(o.colB || [0, 0, 0], 1));
    ctx.fillStyle = g; ctx.fill();
    if ((o.rimA || 0) > 0.01) { ctx.clip(); ctx.globalCompositeOperation = "lighter"; const sx = o.sunX ?? 1500;
      const gr = ctx.createLinearGradient(sx - 1300, 0, sx + 300, 0); gr.addColorStop(0, rgba(o.rim, 0)); gr.addColorStop(0.8, rgba(o.rim, o.rimA)); gr.addColorStop(1, rgba(o.rim, o.rimA * 0.7));
      ctx.strokeStyle = gr; ctx.lineWidth = 2.4; ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y + 1.2) : ctx.moveTo(x, y + 1.2)); ctx.stroke(); }
    ctx.restore(); return yAt; };

  // matas de pasto (curvas finas) a lo largo de yAt
  V.grass = (ctx, t, yAt, x0, x1, o = {}) => { const r = C.rng(o.seed || 21), n = o.n || 120, col = o.col || "#040406", hgt = o.h || 18, wind = o.wind ?? 1;
    ctx.save(); ctx.strokeStyle = col; ctx.lineCap = "round";
    for (let i = 0; i < n; i++) { const x = C.lerp(x0, x1, r()), y = yAt(x) + 2, nb = 2 + Math.floor(r() * 4), hh = hgt * (0.4 + r() * 0.9);
      if (o.skip && o.skip(x)) { r(); continue; }
      for (let b = 0; b < nb; b++) { const lean = (r() - 0.5) * 0.9, sw = wind * (Math.sin(t * 1.3 + x * 0.013 + b) * 0.18 + V.n1(t * 0.6 + x * 0.004, 5) * 0.12), L = hh * (0.6 + r() * 0.5);
        const tx = x + Math.sin(lean + sw) * L, ty = y - Math.cos(lean + sw) * L; ctx.lineWidth = (o.w || 1.6) * (0.7 + r() * 0.6);
        ctx.beginPath(); ctx.moveTo(x + (b - nb / 2) * 1.5, y); ctx.quadraticCurveTo(x + Math.sin(lean) * L * 0.4, y - L * 0.55, tx, ty); ctx.stroke(); } }
    ctx.restore(); };

  // poste de madera: base (x,y), alto h, o.lean, o.rim/rimA (lado del sol = +1)
  V.pole = (ctx, x, y, h, o = {}) => { const fill = o.fill || "#050407", ln = o.lean || 0;
    ctx.save(); ctx.translate(x, y); ctx.rotate(ln);
    const body = () => { ctx.beginPath(); ctx.moveTo(-8, 0); ctx.lineTo(-5, -h); ctx.lineTo(5, -h); ctx.lineTo(8, 0); ctx.closePath();
      ctx.rect(-74, -h + 22, 148, 9); ctx.rect(-52, -h + 60, 104, 7);
      for (const ix of [-62, -24, 24, 62]) { ctx.rect(ix - 3, -h + 10, 6, 13); }
      ctx.moveTo(-40, -h + 31); ctx.lineTo(-4, -h + 70); ctx.lineTo(-4, -h + 62); ctx.lineTo(-32, -h + 31); ctx.closePath(); };
    if (o.rim && o.rimA > 0.01) { ctx.save(); ctx.fillStyle = rgba(o.rim, o.rimA); ctx.translate(1.6 * (o.side || 1), -0.6); body(); ctx.fill(); ctx.restore(); }
    ctx.fillStyle = fill; body(); ctx.fill(); ctx.restore(); };
  // cables con catenaria entre dos puntos; devuelve y(x) del primero
  V.wires = (ctx, t, xa, xb, ya, sag, o = {}) => { const n = o.n || 3, gap = o.gap || 22, sw = Math.sin(t * 0.7) * 1.5;
    const yAt = (x, k = 0) => { const q = (x - xa) / (xb - xa); return ya + k * gap + (sag + k * 4) * 4 * q * (1 - q) + sw * 4 * q * (1 - q); };
    ctx.save(); ctx.strokeStyle = o.col || "#050407"; ctx.lineWidth = o.w || 2.2;
    for (let k = 0; k < n; k++) { ctx.beginPath(); for (let x = xa; x <= xb; x += 16) { const y = yAt(x, k); x === xa ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.lineTo(xb, yAt(xb, k)); ctx.stroke(); }
    ctx.restore(); return yAt; };

  // ---------------------------------------------------------------- luz
  const rc = document.createElement("canvas"); rc.width = 480; rc.height = 270; const rx = rc.getContext("2d");
  const rc2 = document.createElement("canvas"); rc2.width = 480; rc2.height = 270; const rx2 = rc2.getContext("2d");
  V._rays = [];
  // rayos volumétricos desde (sx,sy) en pantalla. o: n, col, a0/a1 (abanico en rad), len, seed
  V.rays = (ctx, sx, sy, t, a, o = {}) => { V._rays = []; V._sun = [sx, sy]; if (a <= 0.01) return;
    const n = o.n || 16, col = o.col || [255, 196, 140], len = o.len || 2600, r = C.rng(o.seed || 3), a0 = o.a0 ?? -Math.PI + 0.12, a1 = o.a1 ?? -0.05;
    rx.setTransform(1, 0, 0, 1, 0, 0); rx.clearRect(0, 0, 480, 270); rx.setTransform(0.25, 0, 0, 0.25, 0, 0); rx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) { const ph = r() * 6.28, ang = C.lerp(a0, a1, (i + 0.5 + (r() - 0.5) * 0.8) / n) + Math.sin(t * 0.06 + ph) * 0.025, w = 0.02 + 0.05 * r() * r();
      const k = (0.35 + 0.65 * r()) * (0.65 + 0.35 * Math.sin(t * 0.35 + ph));
      V._rays.push([ang, w, k * a]);
      const g = rx.createRadialGradient(sx, sy, 0, sx, sy, len); g.addColorStop(0, rgba(col, 0.55 * k * a)); g.addColorStop(0.18, rgba(col, 0.3 * k * a)); g.addColorStop(0.6, rgba(col, 0.08 * k * a)); g.addColorStop(1, rgba(col, 0));
      rx.fillStyle = g; rx.beginPath(); rx.moveTo(sx, sy); rx.lineTo(sx + Math.cos(ang - w) * len, sy + Math.sin(ang - w) * len); rx.lineTo(sx + Math.cos(ang + w) * len, sy + Math.sin(ang + w) * len); rx.closePath(); rx.fill(); }
    rx2.setTransform(1, 0, 0, 1, 0, 0); rx2.clearRect(0, 0, 480, 270); rx2.filter = "blur(4px)"; rx2.drawImage(rc, 0, 0); rx2.filter = "none"; // blur a 1/4: barato
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = "screen"; ctx.imageSmoothingQuality = "high"; ctx.drawImage(rc2, 0, 0, W, H); ctx.restore(); };
  // intensidad de los rayos en un punto de pantalla (para el polvo)
  V.rayI = (x, y) => { if (!V._rays.length) return 0; const [sx, sy] = V._sun, an = Math.atan2(y - sy, x - sx); let s = 0;
    for (const [a, w, k] of V._rays) { const d = (an - a) / (w * 1.3); s += k * Math.exp(-d * d); } return s; };
  // polvo flotando (en pantalla); o.cam para parallax suave
  V.motes = (ctx, t, o = {}) => { const r = C.rng(o.seed || 31), n = o.n || 90, a = o.alpha ?? 0.5, col = o.col || [255, 214, 170];
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) { const z = 0.25 + r() * r() * 1.2, bx = r(), by = r(), ph = r() * 6.28, sp = 0.4 + r();
      const px = (o.cam ? -o.cam.x * z * 0.8 : 0), py = (o.cam ? -o.cam.y * z * 0.8 : 0);
      const x = ((bx * (W + 200) + t * 9 * sp * z + Math.sin(t * 0.4 * sp + ph) * 26 * z + px) % (W + 200) + W + 200) % (W + 200) - 100;
      const y = ((by * (H + 200) - t * 6 * sp * z + Math.cos(t * 0.33 * sp + ph) * 18 * z + py) % (H + 200) + H + 200) % (H + 200) - 100;
      if (o.mask && !o.mask(x, y)) continue;
      const lit = 0.18 + 1.6 * V.rayI(x, y), tw = 0.6 + 0.4 * Math.sin(t * 1.3 * sp + ph), al = a * lit * tw * Math.min(1, z);
      if (al < 0.01) continue; const s = 0.7 + z * 2.2;
      if (z > 0.9) { const g = ctx.createRadialGradient(x, y, 0, x, y, s * 2.6); g.addColorStop(0, rgba(col, al * 0.55)); g.addColorStop(1, rgba(col, 0)); ctx.fillStyle = g; ctx.fillRect(x - s * 3, y - s * 3, s * 6, s * 6); }
      else { ctx.fillStyle = rgba(col, al); ctx.beginPath(); ctx.arc(x, y, s * 0.6, 0, 6.283); ctx.fill(); } }
    ctx.restore(); };

  // ---------------------------------------------------------------- persona
  const fc = document.createElement("canvas"); fc.width = 1100; fc.height = 1100; const fx = fc.getContext("2d");
  const OX = 550, OY = 1000;
  // cápsula cónica de (ax,ay,ra) a (bx,by,rb), rellena
  const capF = (c, ax, ay, ra, bx, by, rb) => { c.beginPath(); c.moveTo(ax + ra, ay); c.arc(ax, ay, ra, 0, 6.283); c.moveTo(bx + rb, by); c.arc(bx, by, rb, 0, 6.283); c.fill();
    const dx = bx - ax, dy = by - ay, L = Math.hypot(dx, dy) || 1e-3, nx = -dy / L, ny = dx / L;
    c.beginPath(); c.moveTo(ax + nx * ra, ay + ny * ra); c.lineTo(bx + nx * rb, by + ny * rb); c.lineTo(bx - nx * rb, by - ny * rb); c.lineTo(ax - nx * ra, ay - ny * ra); c.closePath(); c.fill(); };
  // curva suave cerrada por puntos
  const smooth = (c, pts) => { const n = pts.length, m = (i) => [(pts[i % n][0] + pts[(i + 1) % n][0]) / 2, (pts[i % n][1] + pts[(i + 1) % n][1]) / 2];
    c.beginPath(); const s = m(n - 1); c.moveTo(s[0], s[1]); for (let i = 0; i < n; i++) { const e = m(i); c.quadraticCurveTo(pts[i][0], pts[i][1], e[0], e[1]); } c.closePath(); c.fill(); };

  /* Persona de perfil mirando a +x. Pies en (x,y), altura h.
     o.t (tiempo, respiración y viento) · o.walk (fase o null = de pie) · o.hunch 0..1 · o.look 0..1 (mira arriba)
     o.pockets 0..1 (manos en bolsillos) · o.hair "short"|"long"|"bun" · o.coat "jacket"|"long" · o.build (ancho)
     o.reach 0..1 (brazos al frente, empujar; o.reachA ángulo, 1.57 = horizontal) · o.lean (inclinación del tronco)
     o.bag (mochila) · o.flip · o.fill · o.rim, o.rimA, o.light (+1 sol a la derecha, -1 izquierda) · o.glow (halo) · o.seed */
  V.figure = (ctx, x, y, h, o = {}) => {
    const s = h / 180, t = o.t || 0, walking = o.walk != null, p = walking ? o.walk : 0, hun = o.hunch || 0, look = o.look || 0, pk = o.pockets || 0;
    const sd = o.seed || 0, wind = o.wind ?? 1, bw = o.build || 1, flip = o.flip ? -1 : 1;
    const breath = Math.sin(t * 1.55 + sd) * (walking ? 0.25 : 1);
    // v4: quieto nunca es estatua: el peso se mueve un poco, la cabeza y los brazos respiran (o.still = sin esto)
    const idle = walking || o.still ? 0 : 1, iw = idle * V.n1(t * 0.32 + sd * 3.1, 61), ih = idle * V.n1(t * 0.45 + sd * 1.7, 67);
    const L1 = 45, L2 = 44;
    // piernas
    const legs = [0, 1].map((i) => { const pi = p + i * Math.PI;
      let th, bend; if (walking) { th = 0.4 * Math.sin(pi); bend = 0.06 + 0.95 * Math.pow(Math.max(0, Math.sin(pi + 1.2)), 2); }
      else { th = (i ? -0.075 : 0.05) * (o.stance ?? 1); bend = i ? 0.12 : 0.03; }
      const sh = th - bend, ext = L1 * Math.cos(th) + L2 * Math.cos(sh) + 5; return { pi, th, bend, sh, ext }; });
    const hipY = -Math.max(legs[0].ext, legs[1].ext) + (walking ? 0 : hun * 1.5);
    const Hx = 0, Hy = hipY;
    // tronco
    const rU = (o.lean || 0) + hun * 0.1 + (walking ? 0.07 : 0) - look * 0.05 + 0.025 * iw;
    const U = (lx, ly) => [Hx + lx * Math.cos(rU) + ly * Math.sin(rU), Hy - ly * Math.cos(rU) + lx * Math.sin(rU)];
    const fl = wind * (Math.sin(t * 2.7 + sd) * 0.6 + Math.sin(t * 4.9 + sd * 2) * 0.4) + (walking ? Math.sin(p * 2) * 0.6 : 0);
    const longC = o.coat === "long", hem = longC ? -36 : -11, sb = breath * 0.7;
    const hf = hun * 4; // hombros y cuello hacia adelante cuando se encorva
    const torso = [U(-5 + hf, 58 + sb - hun * 3), U(-12 - 6 * hun, 48 + sb), U(-13 * bw - 2 * hun, 33), U(-11 * bw, 16), U(-12 * bw, 0),
      U(-16.5 * bw - (longC ? 5 : 3) - fl * (longC ? 3.2 : 1.8), hem - 2), U(-2, hem + 1.5), U(14.5 * bw + fl * (longC ? 1.2 : 0.6), hem - 1), U(11.5 * bw, 6), U(11 * bw, 20), U(14 * bw + hf * 0.3, 35 + sb * 0.5), U(11 * bw + hf, 48 + sb), U(5 + hf, 57 + sb - hun * 3)];
    const ops = [];
    // piernas: muslo, pantorrilla, zapato
    legs.forEach((lg) => { const kx = Hx + L1 * Math.sin(lg.th), ky = Hy + L1 * Math.cos(lg.th), ax = kx + L2 * Math.sin(lg.sh), ay = ky + L2 * Math.cos(lg.sh);
      const lift = C.clamp((-ay - 4) / 10), fr = lg.sh * 0.55 * lift;
      const tx = ax + Math.cos(fr) * 12.5, ty = ay + Math.sin(fr) * 12.5 + 2.2;
      ops.push((c) => { capF(c, Hx, Hy, 9 * bw, kx, ky, 5.8); capF(c, kx, ky, 5.6, ax, ay, 3.4);
        const cx = kx + (ax - kx) * 0.3 - Math.cos(lg.sh) * 2.2, cy = ky + (ay - ky) * 0.3 + Math.sin(lg.sh) * 2.2; c.beginPath(); c.ellipse(cx, cy, 5.6, 9, -lg.sh, 0, 6.283); c.fill();
        capF(c, ax - Math.cos(fr) * 3.5, ay + 1.8 - Math.sin(fr) * 3.5, 3.4, tx, ty, 2.5); }); });
    // torso + chamarra
    ops.push((c) => { smooth(c, torso); const [hx, hy] = U(0, 4); c.beginPath(); c.ellipse(hx, hy, 11 * bw, 9, rU, 0, 6.283); c.fill();
      const q1 = U(-8 + hf, 57 - hun * 3), q2 = U(-3 + hf * 1.3, 64 - hun * 4), q3 = U(2 + hf, 56 - hun * 3); c.beginPath(); c.moveTo(q1[0], q1[1]); c.lineTo(q2[0], q2[1]); c.lineTo(q3[0], q3[1]); c.closePath(); c.fill(); }); // cuello de la chamarra
    if (o.bag) ops.push((c) => { const [bx, by] = U(-15.5, 34); c.save(); c.translate(bx, by); c.rotate(rU); c.beginPath(); c.roundRect(-6, -14, 12, 30, 5); c.fill(); c.restore(); });
    // brazos
    [0, 1].forEach((i) => { const sw = walking ? -0.42 * Math.sin(legs[i].pi) : (i ? -0.06 : 0.16) + 0.02 * breath * (i ? 1 : -1) + 0.05 * idle * V.n1(t * 0.5 + i * 4.3 + sd, 71);
      let a = sw, b = walking ? 0.22 + 0.35 * Math.max(0, sw) : (i ? 0.12 : 0.3);
      a = C.lerp(a, -0.16, pk); b = C.lerp(b, 0.95, pk);
      const rc = o.reach || 0; if (rc > 0.001) { a = C.lerp(a, (o.reachA ?? 1.68) - rU + (i ? -0.1 : 0.05), rc); b = C.lerp(b, i ? 0.32 : 0.2, rc); } // brazos al frente (empujar), desde L12
      const [sx, sy] = U(-1 + hf * 0.8, 47 + sb - hun * 2), ua = a + rU, fa = ua + b, la = 29, lb = 26;
      let ex = sx + la * Math.sin(ua), ey = sy + la * Math.cos(ua), wx = ex + lb * Math.sin(fa), wy = ey + lb * Math.cos(fa);
      if (pk > 0.01) { // manos al bolsillo: IK de dos huesos hacia el bolsillo delantero, codo hacia atrás
        const [px, py] = U(9.5 - i * 2, 2 - i), dx = px - sx, dy = py - sy, d = Math.min(Math.hypot(dx, dy), la + 20 - 0.5), lb2 = 20;
        const ca = C.clamp((la * la + d * d - lb2 * lb2) / (2 * la * d), -1, 1), base = Math.atan2(dy, dx), ea = base + Math.acos(ca);
        const iex = sx + la * Math.cos(ea), iey = sy + la * Math.sin(ea);
        ex = C.lerp(ex, iex, pk); ey = C.lerp(ey, iey, pk); wx = C.lerp(wx, px, pk); wy = C.lerp(wy, py, pk); }
      ops.push((c) => { c.beginPath(); c.arc(sx, sy + 1, 7.8, 0, 6.283); c.fill(); capF(c, sx, sy + 2, 6.2, ex, ey, 4.4); capF(c, ex, ey, 4.3, wx, wy, 3.3);
        if (pk < 0.6) { c.save(); c.globalAlpha = c.globalAlpha * (1 - pk / 0.6); c.beginPath(); c.ellipse(wx + 1.5 * Math.sin(fa), wy + 3.2 * Math.cos(fa), 3.2, 5, -fa, 0, 6.283); c.fill(); c.restore(); } }); });
    // cuello + cabeza
    const [nx, ny] = U(1.2 + hf * 1.6, 60 + sb - hun * 4), hA = rU * 0.5 + hun * 0.5 - look * 0.62 + 0.07 * ih;
    ops.push((c) => { const [n0x, n0y] = U(0.5 + hf * 0.7, 52 + sb - hun * 2); capF(c, n0x, n0y, 5.2, nx, ny, 4.4);
      c.save(); c.translate(nx, ny); c.rotate(hA);
      c.beginPath(); c.ellipse(1.5, -11.5, 9.8, 11.6, 0.12, 0, 6.283); c.fill();  // cráneo
      c.beginPath(); c.moveTo(-3, -2); c.quadraticCurveTo(4, 2.5, 8.8, -1.2); c.lineTo(10.6, -5.5); c.lineTo(11.2, -8.6); c.lineTo(13.6, -11); c.lineTo(11.4, -13.2); c.lineTo(11.2, -16); c.lineTo(4, -12); c.closePath(); c.fill(); // cara, nariz, barbilla
      const hs = o.hair || "short", wv = wind * Math.sin(t * 3.3 + sd) * 1.2;
      c.beginPath(); c.moveTo(10.8, -17.5); c.quadraticCurveTo(9, -25.5, 0, -24.2); c.quadraticCurveTo(-10.5, -23, -11.8, -13);
      if (hs === "long") { c.quadraticCurveTo(-13.5, 0, -15 - wv * 2, 12); c.quadraticCurveTo(-9, 13, -5.5, 3); }
      else { c.quadraticCurveTo(-13.5 - wv, -9 , -14.5 - wv * 1.6, -8.5); c.lineTo(-10.5, -6.5); c.quadraticCurveTo(-8, -3, -6, -2.5); }
      c.lineTo(-2, -12); c.quadraticCurveTo(4, -19, 10.8, -17.5); c.closePath(); c.fill();
      if (hs === "bun") { c.beginPath(); c.arc(-10, -21, 5.2, 0, 6.283); c.fill(); }
      c.restore(); });
    // ---- composición: rim (lado del sol) + relleno
    const k = Math.max(0.5, Math.min(3, Math.abs((ctx.realTransform ? ctx.realTransform() : ctx.getTransform()).a))), sc = s * k, bwPx = Math.ceil((o.reach ? 120 : 80) * sc), top = Math.ceil(205 * sc);
    const bx0 = Math.max(6, OX - bwPx), by0 = Math.max(6, OY - top), bww = Math.min(fc.width - bx0, bwPx * 2), bhh = Math.min(fc.height - by0, top + Math.ceil(12 * sc));
    fx.setTransform(1, 0, 0, 1, 0, 0); fx.globalCompositeOperation = "source-over"; fx.globalAlpha = 1; fx.clearRect(bx0 - 6, by0 - 6, bww + 12, bhh + 12); // margen: drawImage muestrea píxeles vecinos
    const light = (o.light ?? 1) * flip, rimW = o.rimW ?? 1.7;
    const run = (style, dx, dy) => { fx.setTransform(sc * flip, 0, 0, sc, OX + dx * sc * flip, OY + dy * sc); fx.fillStyle = style; for (const f of ops) f(fx); };
    const fill = o.fill || "#050507";
    if (o.rim && (o.rimA ?? 1) > 0.01) { run(rgba(mix(o.rimBase || [12, 12, 16], o.rim, C.clamp(o.rimA ?? 1)), 1), 0, 0); fx.globalCompositeOperation = "source-atop"; run(fill, -light * rimW, 0.7); fx.globalCompositeOperation = "source-over"; }
    else run(fill, 0, 0);
    ctx.save();
    if (o.glow && o.rim) { ctx.shadowColor = rgba(o.rim, o.glow); ctx.shadowBlur = 16 * s * k; ctx.shadowOffsetX = (o.light ?? 1) * 3 * s * k; }
    ctx.drawImage(fc, bx0, by0, bww, bhh, x + (bx0 - OX) / k, y + (by0 - OY) / k, bww / k, bhh / k);
    ctx.restore(); };
  // sombra alargada (sol bajo del lado opuesto)
  V.longShadow = (ctx, x, y, len, a, dir = -1) => { ctx.save(); const g = ctx.createLinearGradient(x, 0, x + dir * len, 0); g.addColorStop(0, `rgba(0,0,0,${a})`); g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(x + dir * len * 0.5, y + 2, len * 0.5, 7, 0, 0, 6.283); ctx.fill(); ctx.restore(); };

  // ---------------------------------------------------------------- aves
  const birdOne = (ctx, x, y, s, ph, o) => { const g = o.glide ?? 0, span = o.span || 1;
    const w0 = Math.sin(ph + 0.45 * Math.sin(ph)); // golpe hacia abajo más rápido que la subida
    const w = C.lerp(w0, o.hold ?? 0.15, g), w2 = w + 0.6 * Math.sin(ph - 1.1) * (1 - g); // la punta va con retraso
    const bob = 2.2 * Math.cos(ph) * (1 - g);
    ctx.save(); ctx.translate(x, y + bob * s); if (o.rot) ctx.rotate(o.rot); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s);
    const wing = (sc, dx, dy) => { const shx = 4 + dx, shy = -3 + dy, ex = shx - 4 - 4 * (1 - Math.cos(w)), ey = shy - 23 * span * sc * Math.sin(w * 1.05);
      const tx = ex - 13 - 6 * (1 - Math.cos(w2)), ty = ey - 25 * span * sc * Math.sin(w2 * 1.05), sg = ty < shy ? 1 : -1;
      ctx.beginPath(); ctx.moveTo(shx + 5, shy + 1); ctx.quadraticCurveTo(shx + 3, (shy + ey) / 2, ex + 1, ey); ctx.quadraticCurveTo((ex + tx) / 2 + 1, (ey + ty) / 2 - 1.5 * sg, tx, ty);
      ctx.lineTo(tx - 4, ty + 3.5 * sg); ctx.quadraticCurveTo(ex - 9, ey + 6 * sg, -13 + dx, 1 + dy); ctx.closePath(); ctx.fill(); };
    ctx.fillStyle = o.far || o.fill || "#08080b"; ctx.globalAlpha *= 0.8; wing(0.82, -3, -1.5); ctx.globalAlpha /= 0.8;
    ctx.fillStyle = o.fill || "#08080b";
    ctx.beginPath(); ctx.ellipse(0, 0, 21, 6.2, -0.04, 0, 6.283); ctx.moveTo(29, -3); ctx.arc(24, -3, 5.4, 0, 6.283);
    ctx.moveTo(28, -5); ctx.lineTo(35.5, -2.5); ctx.lineTo(28, -0.6); ctx.closePath();
    ctx.moveTo(-17, -2.5); ctx.lineTo(-33, -6.5 - bob * 0.5); ctx.lineTo(-29, 0); ctx.lineTo(-33, 6 - bob * 0.5); ctx.lineTo(-17, 3); ctx.closePath(); ctx.fill();
    wing(1, 0, 0); ctx.restore(); };
  // o.vx/o.vy: velocidad en px por cuadro → estelas de desenfoque de movimiento
  V.bird = (ctx, x, y, s, ph, o = {}) => { const vx = o.vx || 0, vy = o.vy || 0, sp = Math.hypot(vx, vy), n = sp > 2.5 ? Math.min(4, Math.ceil(sp / 3)) : 0;
    if (n) { ctx.save(); for (let k = n; k >= 1; k--) { ctx.globalAlpha = (o.alpha ?? 1) * 0.16 * (1 - k / (n + 1)); birdOne(ctx, x - vx * k / n * 0.9, y - vy * k / n * 0.9, s, ph - k * 0.05, o); } ctx.restore(); }
    ctx.save(); ctx.globalAlpha = (o.alpha ?? 1) * (n ? 0.9 : 1); birdOne(ctx, x, y, s, ph, o); ctx.restore(); };
  // ave posada (pies en x,y) con gestos: gira la cabeza a ratos, mueve la cola
  V.perch = (ctx, x, y, s, t, o = {}) => { const r = C.rng(o.seed || 3), off = r() * 10, look = V.n1(t * 0.35 + off, o.seed || 3) > 0.2 ? -1 : 1, tail = Math.max(0, Math.sin(t * 2.1 + off * 3)) ** 8 * 0.25;
    const crouch = o.crouch || 0;
    ctx.save(); ctx.translate(x, y); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s); ctx.fillStyle = o.fill || "#060508";
    ctx.beginPath(); ctx.ellipse(0, -11 + crouch * 3, 10, 6.5, -0.45 + crouch * 0.3, 0, 6.283); ctx.fill();
    ctx.beginPath(); ctx.moveTo(-6, -7); ctx.lineTo(-18, 1 + tail * 10); ctx.lineTo(-15, 3 + tail * 10); ctx.lineTo(-3, -4); ctx.closePath(); ctx.fill();
    const hx = 7, hy = -19 + crouch * 5 + Math.sin(t * 0.9 + off) * 0.6; ctx.beginPath(); ctx.arc(hx, hy, 4.6, 0, 6.283); ctx.fill();
    ctx.beginPath(); ctx.moveTo(hx + 3 * look, hy - 1.5); ctx.lineTo(hx + 8.5 * look, hy + 0.3); ctx.lineTo(hx + 3 * look, hy + 1.6); ctx.closePath(); ctx.fill();
    ctx.lineWidth = 1.3; ctx.strokeStyle = o.fill || "#060508"; ctx.beginPath(); ctx.moveTo(-1, -6); ctx.lineTo(-1.5, 0); ctx.moveTo(2.5, -6); ctx.lineTo(2.5, 0); ctx.stroke();
    ctx.restore(); };

  // ---------------------------------------------------------------- gradación final
  V.grade = (ctx, o = {}) => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    const g = ctx.createLinearGradient(0, o.floor ?? 870, 0, H); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, `rgba(0,0,0,${o.floorA ?? 0.55})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    if ((o.warm || 0) > 0.01 && o.sun) { ctx.globalCompositeOperation = "soft-light"; const r = ctx.createRadialGradient(o.sun[0], o.sun[1], 0, o.sun[0], o.sun[1], 1300);
      r.addColorStop(0, rgba([255, 170, 90], 0.55 * o.warm)); r.addColorStop(1, rgba([255, 170, 90], 0)); ctx.fillStyle = r; ctx.fillRect(0, 0, W, H); }
    if ((o.cool ?? 0.25) > 0.01) { ctx.globalCompositeOperation = "soft-light"; const c2 = ctx.createLinearGradient(0, 0, 0, H * 0.6); c2.addColorStop(0, rgba([40, 60, 120], o.cool ?? 0.25)); c2.addColorStop(1, rgba([40, 60, 120], 0)); ctx.fillStyle = c2; ctx.fillRect(0, 0, W, H); }
    ctx.restore(); };

  window.V2 = V;
})();
