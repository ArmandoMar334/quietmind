# L09 · "1915: el barco que se tragó el hielo" · plantilla P4 (la historia real) · estética v2, 30 fps
# Mundo: reconstrucción en silueta del Endurance (1914–1916): mar polar, témpanos, sol bajo y cálido en el horizonte,
# fechas y mapa esquemático en pantalla. Personajes y objetos clave siempre dentro de x 460–1460, y 300–880.
# Fuentes: ver fuentes.md (Shackleton, "South"; PBS NOVA; History.com; Al Jazeera 2022; Australian National Maritime Museum).
import json as _json
_T = _json.load(open('/home/claude/vL09/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, V = window.V2, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const PL = (a, b, c, d) => P(a, b) * (1 - P(c, d));
      const K = (k) => D.keys(k, T), KC = (k) => D.kc(k, T);
      const hsh = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
      // ---- trazos de luz
      const curve = (x0, y0, x1, y1, bend, n) => { const pts = [], mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - bend; n = n || 40;
        for (let i = 0; i <= n; i++) { const q = i / n, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; pts.push([a * x0 + b * mx + c * x1, a * y0 + b * my + c * y1]); } return pts; };
      const glowLine = (pts, w, col, a, upto, dash) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round"; if (dash) ctx.setLineDash(dash);
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); };
      const node = (x, y, r, col, a) => { if (a <= 0.01) return; C.glow(ctx, x, y, r * 6, col, 0.45 * a); C.glow(ctx, x, y, r * 2.2, col, 0.7 * a);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(C.mixc(col, [255, 250, 240], 0.7), 0.95 * a); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); ctx.restore(); };
      const label = (txt, x, y, size, col, a, garamond) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; if (!garamond) ctx.letterSpacing = "0.22em"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      // fecha en pantalla (debajo del título del capítulo)
      const dateTag = (txt, a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); label(txt, 960, 252, 26, [214, 228, 255], 0.85 * a); ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
      // ---- el Endurance (bergantín goleta de 3 palos, silueta). (x, y) = línea de flotación al centro; s = 1 → 330 px de eslora
      const shipE = (x, y, s, o) => { o = o || {}; const tilt = o.tilt || 0, brk = o.brk || 0, fill = o.fill || "#04060b";
        const MS = [[-95, 205, 0.62, 0.5], [-8, 232, 0.35, -0.35], [82, 222, 0.78, 0.9]];
        const draw = (col, dx, dy) => { ctx.fillStyle = col; ctx.strokeStyle = col;
          ctx.beginPath(); ctx.moveTo(-150 + dx, -20 + dy); ctx.lineTo(150 + dx, -24 + dy); ctx.quadraticCurveTo(172 + dx, -28 + dy, 182 + dx, -42 + dy); ctx.lineTo(177 + dx, -14 + dy);
          ctx.quadraticCurveTo(160 + dx, 14 + dy, 120 + dx, 20 + dy); ctx.lineTo(-128 + dx, 18 + dy); ctx.quadraticCurveTo(-152 + dx, 10 + dy, -160 + dx, -32 + dy); ctx.closePath(); ctx.fill();
          ctx.fillRect(-62 + dx, -36 + dy, 74, 16); ctx.fillRect(-124 + dx, -32 + dy, 32, 12); ctx.fillRect(-44 + dx, -64 + dy, 13, 30);
          ctx.lineCap = "round"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(176 + dx, -38 + dy); ctx.lineTo(250 + dx, -64 + dy); ctx.stroke();
          const tops = [];
          MS.forEach(([mx, mh, bk, ln], i) => { const hh = mh * (1 - brk * bk), a = brk * ln * 0.6; const tx = mx + Math.sin(a) * hh, ty = -24 - Math.cos(a) * hh; tops.push([tx, ty]);
            ctx.lineWidth = 6 - i * 0.4; ctx.beginPath(); ctx.moveTo(mx + dx, -22 + dy); ctx.lineTo(tx + dx, ty + dy); ctx.stroke();
            if (i === 2) { ctx.lineWidth = 3; for (const [q, w] of [[0.38, 96], [0.56, 84], [0.72, 70], [0.87, 54]]) { if (q * mh > hh) continue; const yx = mx + Math.sin(a) * mh * q, yy = -24 - Math.cos(a) * mh * q, wa = a * 1.6;
              ctx.beginPath(); ctx.moveTo(yx - Math.cos(wa) * w / 2 + dx, yy - Math.sin(wa) * w / 2 + dy); ctx.lineTo(yx + Math.cos(wa) * w / 2 + dx, yy + Math.sin(wa) * w / 2 + dy); ctx.stroke(); } }
            else { ctx.lineWidth = 2.4; const q = 0.82; if (q * mh < hh) { ctx.beginPath(); ctx.moveTo(mx + Math.sin(a) * mh * 0.3 + dx, -24 - Math.cos(a) * mh * 0.3 + dy); ctx.lineTo(mx - 70 + Math.sin(a) * mh * 0.25 + dx, -24 - Math.cos(a) * mh * 0.22 + dy); ctx.stroke();
              ctx.beginPath(); ctx.moveTo(mx + Math.sin(a) * mh * q + dx, -24 - Math.cos(a) * mh * q + dy); ctx.lineTo(mx - 62 + Math.sin(a) * mh * 0.7 + dx, -24 - Math.cos(a) * mh * 0.62 + dy); ctx.stroke(); } } });
          ctx.lineWidth = 1.1; ctx.beginPath(); ctx.moveTo(-156 + dx, -26 + dy); ctx.lineTo(tops[0][0] + dx, tops[0][1] + dy); ctx.lineTo(tops[1][0] + dx, tops[1][1] + dy); ctx.lineTo(tops[2][0] + dx, tops[2][1] + dy); ctx.lineTo(248 + dx, -63 + dy);
          for (const [tx, ty] of tops) { ctx.moveTo(tx + dx, ty + dy); ctx.lineTo(tx - 34 + dx, -24 + dy); ctx.moveTo(tx + dx, ty + dy); ctx.lineTo(tx + 34 + dx, -24 + dy); } ctx.stroke(); };
        ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s); if (o.alpha != null) ctx.globalAlpha *= o.alpha;
        if ((o.rimA || 0) > 0.01) draw(C.rgba(o.rim || [255, 200, 140], o.rimA), (o.light ?? 1) * 2.2, -1.2);
        draw(fill, 0, 0);
        if ((o.lamp || 0) > 0.01) { ctx.restore(); node(x - 40 * s, y - 30 * s, 2.6 * s, [255, 190, 110], o.lamp); node(x + 30 * s, y - 28 * s, 2.2 * s, [255, 190, 110], o.lamp * 0.8); return; }
        ctx.restore(); };
      // ---- bote ballenero (James Caird y compañía). (x, y) = línea de flotación; s = 1 → 160 px. o.inv: volteado (techo de la choza)
      const boat = (x, y, s, o) => { o = o || {}; ctx.save(); ctx.translate(x, y); ctx.rotate(o.tilt || 0); ctx.scale(s * (o.flip ? -1 : 1), s); if (o.inv) ctx.scale(1, -1);
        const draw = (col, dx, dy) => { ctx.fillStyle = col; ctx.strokeStyle = col;
          ctx.beginPath(); ctx.moveTo(-80 + dx, -26 + dy); ctx.quadraticCurveTo(-74 + dx, 2 + dy, -40 + dx, 10 + dy); ctx.lineTo(40 + dx, 10 + dy); ctx.quadraticCurveTo(74 + dx, 2 + dy, 82 + dx, -28 + dy);
          ctx.lineTo(70 + dx, -18 + dy); ctx.lineTo(-68 + dx, -17 + dy); ctx.closePath(); ctx.fill();
          if (o.mast) { ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(10 + dx, -16 + dy); ctx.lineTo(8 + dx, -150 + dy); ctx.moveTo(-52 + dx, -16 + dy); ctx.lineTo(-54 + dx, -86 + dy); ctx.stroke();
            if (o.sail) { ctx.globalAlpha *= 0.92; ctx.beginPath(); ctx.moveTo(8 + dx, -146 + dy); ctx.quadraticCurveTo(36 + dx, -90 + dy, 40 + dx, -26 + dy); ctx.lineTo(10 + dx, -24 + dy); ctx.closePath(); ctx.fill();
              ctx.beginPath(); ctx.moveTo(8 + dx, -140 + dy); ctx.lineTo(74 + dx, -26 + dy); ctx.lineTo(16 + dx, -30 + dy); ctx.closePath(); ctx.fill(); ctx.globalAlpha /= 0.92; } }
          if (o.men) for (let i = 0; i < o.men; i++) { const hx = -50 + i * (100 / Math.max(1, o.men - 1)), bob = Math.sin(T * 2 + i) * 1.5; ctx.beginPath(); ctx.arc(hx + dx, -27 + bob + dy, 7, 0, 6.283); ctx.fill(); ctx.fillRect(hx - 7 + dx, -24 + bob + dy, 14, 10); }
          if (o.oars) { ctx.lineWidth = 2.2; for (let i = 0; i < 4; i++) { const ox = -40 + i * 26, ph = T * 2.4 + i * 0.2, ang = 0.5 + 0.35 * Math.sin(ph); ctx.beginPath(); ctx.moveTo(ox + dx, -18 + dy); ctx.lineTo(ox - Math.cos(ang) * 70 + dx, -18 + Math.sin(ang) * 46 + dy); ctx.stroke(); } } };
        if (o.alpha != null) ctx.globalAlpha *= o.alpha;
        if ((o.rimA || 0) > 0.01) draw(C.rgba(o.rim || [255, 200, 140], o.rimA), 0, -2);
        draw(o.fill || "#04060b", 0, 0); ctx.restore(); };
      // ---- hielo: plano de hielo desde y0 hacia abajo (juntas entre témpanos en perspectiva)
      const ice = (y0, o) => { o = o || {}; const x0 = o.x0 ?? -800, x1 = o.x1 ?? W + 800, col = o.col || [120, 136, 162], colB = o.colB || [16, 22, 36];
        const yAt = (x) => y0 + (o.amp ?? 4) * V.fbm(x * 0.004, o.seed || 7, 3);
        ctx.save(); ctx.beginPath(); ctx.moveTo(x0, H + 700); for (let x = x0; x <= x1; x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(x1, H + 700); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0, 0, y0 + (o.depth || 280)); g.addColorStop(0, C.rgba(col, 1)); g.addColorStop(1, C.rgba(colB, 1)); ctx.fillStyle = g; ctx.fill();
        const r = C.rng(o.seed || 7); ctx.lineCap = "round";
        for (let i = 0; i < (o.n || 70); i++) { const q = Math.pow(r(), 1.6), y = y0 + 5 + q * (o.span || 240), x = x0 + r() * (x1 - x0), L = 40 + 260 * q * (0.5 + r()), j1 = (r() - 0.5) * 7 * q, j2 = (r() - 0.5) * 5 * q;
          ctx.strokeStyle = C.rgba(colB, 0.45 + 0.35 * q); ctx.lineWidth = 0.8 + 2.2 * q; ctx.beginPath(); ctx.moveTo(x - L / 2, y); ctx.lineTo(x - L / 6, y + j1); ctx.lineTo(x + L / 2, y + j2); ctx.stroke();
          if (o.lit) { ctx.strokeStyle = C.rgba(o.lit, (o.litA ?? 0.3) * (1 - q * 0.5)); ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x - L / 2, y - 1.6); ctx.lineTo(x - L / 6, y + j1 - 1.6); ctx.lineTo(x + L / 2, y + j2 - 1.6); ctx.stroke(); } }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 1.6; ctx.beginPath(); for (let x = x0; x <= x1; x += 10) x === x0 ? ctx.moveTo(x, yAt(x)) : ctx.lineTo(x, yAt(x)); ctx.stroke(); }
        ctx.restore(); return yAt; };
      // bloques de presión (crestas de hielo amontonado). g 0..1 = cuánto se levantan
      const ridge = (x0, x1, y, h, g, o) => { if (g <= 0.01) return; o = o || {}; const r = C.rng(o.seed || 3); ctx.save();
        for (let x = x0; x < x1;) { const w = 26 + r() * 50, hh = h * (0.35 + r() * 0.75) * g, lean = (r() - 0.5) * 0.9, tl = r() * 0.4;
          const pts = [[x, y + 4], [x + w * 0.1 + lean * hh * 0.3, y - hh * (0.7 + tl)], [x + w * 0.55 + lean * hh * 0.5, y - hh], [x + w, y - hh * 0.4], [x + w, y + 4]];
          if ((o.rimA || 0) > 0.01) { ctx.fillStyle = C.rgba(o.rim, o.rimA); ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0] + 2, p[1] - 2) : ctx.moveTo(p[0] + 2, p[1] - 2)); ctx.closePath(); ctx.fill(); }
          ctx.fillStyle = C.rgba(o.col || [40, 50, 70], 1); ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); ctx.fill();
          x += w * (0.55 + r() * 0.3); }
        ctx.restore(); };
      // mar: superficie con oleaje, trazos de luz y espuma. Devuelve yAt(x)
      const sea = (y0, top, bot, o) => { o = o || {}; const x0 = o.x0 ?? -800, x1 = o.x1 ?? W + 800, A = o.amp ?? 3, k = o.k ?? 1;
        const yAt = (x) => y0 + A * Math.sin(x * 0.010 * k + T * 1.0) + A * 0.55 * Math.sin(x * 0.027 * k - T * 1.5) + A * 0.3 * Math.sin(x * 0.061 * k + T * 2.3);
        ctx.save(); ctx.beginPath(); ctx.moveTo(x0, H + 700); for (let x = x0; x <= x1; x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(x1, H + 700); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0 - A, 0, y0 + (o.depth || 300)); g.addColorStop(0, C.rgba(top, 1)); g.addColorStop(1, C.rgba(bot, 1)); ctx.fillStyle = g; ctx.fill();
        const r = C.rng(o.seed || 5), lc = o.line || [255, 200, 150]; ctx.lineCap = "round";
        for (let i = 0; i < (o.n || 180); i++) { const q = Math.pow(r(), 1.5), y = y0 + 6 + q * (o.span || 220), x = x0 + r() * (x1 - x0) + Math.sin(T * 0.6 + i) * 6 * (0.3 + q), L = 10 + 50 * q, a = (o.lineA ?? 0.2) * (0.4 + 0.6 * Math.max(0, Math.sin(T * 1.2 + i * 1.7)));
          ctx.strokeStyle = C.rgba(lc, a); ctx.lineWidth = 0.8 + 1.4 * q; ctx.beginPath(); ctx.moveTo(x - L / 2, y); ctx.quadraticCurveTo(x, y - 2 - 2 * q, x + L / 2, y); ctx.stroke(); }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 1.6; ctx.beginPath(); for (let x = x0; x <= x1; x += 10) x === x0 ? ctx.moveTo(x, yAt(x)) : ctx.lineTo(x, yAt(x)); ctx.stroke(); }
        ctx.restore(); return yAt; };
      // oleaje grande de tormenta (una cresta). Devuelve yAt
      const swell = (y0, A, ph, col, o) => { o = o || {}; const yAt = (x) => y0 - A * (0.5 + 0.5 * Math.sin(x * 0.0042 + ph)) - A * 0.18 * Math.sin(x * 0.017 - ph * 1.7);
        ctx.save(); ctx.beginPath(); ctx.moveTo(-800, H + 700); for (let x = -800; x <= W + 800; x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(W + 800, H + 700); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0 - A, 0, y0 + 260); g.addColorStop(0, C.rgba(col, 1)); g.addColorStop(1, C.rgba(o.bot || [2, 4, 8], 1)); ctx.fillStyle = g; ctx.fill();
        if ((o.foam || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; for (let x = -800; x <= W + 800; x += 7) { const y = yAt(x), sl = yAt(x + 7) - y; if (sl > -0.3) continue; const a = o.foam * C.clamp(-sl / 4) * (0.5 + 0.5 * hsh(Math.floor(x / 7)));
          ctx.fillStyle = C.rgba(o.foamCol || [200, 220, 240], a); ctx.fillRect(x, y - 1, 7, 2 + 6 * hsh(Math.floor(x / 7) + 3)); } }
        ctx.restore(); return yAt; };
      // témpano flotante (cara superior clara + canto oscuro)
      const floe = (x, y, w, h, sd, top, side, rim, rimA) => { const r = C.rng(sd), n = 14, pts = [];
        for (let i = 0; i < n; i++) { const a = i / n * 6.283, rr = 0.75 + 0.3 * r(); pts.push([x + Math.cos(a) * w * rr, y + Math.sin(a) * h * rr]); }
        ctx.save(); ctx.fillStyle = C.rgba(side, 1); ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1] + h * 0.5) : ctx.moveTo(p[0], p[1] + h * 0.5)); ctx.closePath(); ctx.fill();
        ctx.fillStyle = C.rgba(top, 1); ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); ctx.fill();
        if (rimA > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 1.4; ctx.stroke(); } ctx.restore(); };
      // iceberg tabular lejano
      const berg = (x, y, w, h, col, rim, rimA) => { ctx.save(); ctx.fillStyle = C.rgba(col, 1); ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.lineTo(x - w / 2 + w * 0.06, y - h); ctx.lineTo(x + w / 2 - w * 0.1, y - h * 1.04); ctx.lineTo(x + w / 2, y - h * 0.3); ctx.lineTo(x + w / 2, y); ctx.closePath(); ctx.fill();
        if (rimA > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x - w / 2 + w * 0.06, y - h); ctx.lineTo(x + w / 2 - w * 0.1, y - h * 1.04); ctx.lineTo(x + w / 2, y - h * 0.3); ctx.stroke(); } ctx.restore(); };
      // tienda de campaña con luz por dentro
      const tent = (x, y, s, glow, fill) => { if (glow > 0.01) C.glow(ctx, x, y - 30 * s, 110 * s, [255, 170, 90], 0.45 * glow);
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = fill || "#05070c"; ctx.beginPath(); ctx.moveTo(-52, 2); ctx.lineTo(-8, -58); ctx.lineTo(4, -60); ctx.lineTo(50, 2); ctx.closePath(); ctx.fill();
        if (glow > 0.01) { ctx.fillStyle = C.rgba([255, 176, 96], 0.55 * glow); ctx.beginPath(); ctx.moveTo(-10, 2); ctx.lineTo(-2, -36); ctx.lineTo(6, 2); ctx.closePath(); ctx.fill(); } ctx.restore(); };
      // vapor de Yelcho: casco bajo, chimenea y humo
      const steamer = (x, y, s, fill, smoke) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = fill;
        ctx.beginPath(); ctx.moveTo(-120, -14); ctx.lineTo(110, -16); ctx.lineTo(128, -34); ctx.lineTo(120, -6); ctx.quadraticCurveTo(100, 10, 70, 12); ctx.lineTo(-100, 12); ctx.quadraticCurveTo(-120, 6, -126, -20); ctx.closePath(); ctx.fill();
        ctx.fillRect(-30, -40, 70, 26); ctx.fillRect(-2, -78, 16, 40); ctx.fillRect(56, -110, 3, 96); ctx.fillRect(-80, -90, 3, 76); ctx.restore();
        if (smoke > 0.01) for (let i = 0; i < 14; i++) { const q = ((T * 0.25 + i / 14) % 1), px = x + (6 - q * 260) * s, py = y + (-80 - q * 90 - Math.sin(q * 6 + i) * 8) * s;
          C.glow(ctx, px, py, (14 + q * 50) * s, [60, 64, 74], 0.5 * smoke * (1 - q)); } };
      // nieve que cae (determinista)
      const snow = (n, a, wind, sd, cam) => { if (a <= 0.01) return; const r = C.rng(sd || 51); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
        for (let i = 0; i < n; i++) { const z = 0.3 + r() * 1.2, bx = r(), by = r(), ph = r() * 6.28, sp = (0.5 + r()) * z;
          const x = ((bx * (W + 200) + T * wind * 40 * sp + Math.sin(T * 0.9 + ph) * 18 * z - (cam ? cam.x * z * 0.6 : 0)) % (W + 200) + W + 200) % (W + 200) - 100;
          const y = ((by * (H + 200) + T * 60 * sp) % (H + 200) + H + 200) % (H + 200) - 100;
          ctx.fillStyle = C.rgba([230, 238, 255], a * Math.min(1, z) * (0.5 + 0.5 * r())); ctx.beginPath(); ctx.arc(x, y, 0.8 + z * 1.6, 0, 6.283); ctx.fill(); }
        ctx.restore(); };
      // moneda de oro
      const coin = (x, y, r, spin, a) => { if (a <= 0.01) return; ctx.save(); ctx.fillStyle = C.rgba([255, 196, 90], a); ctx.beginPath(); ctx.ellipse(x, y, r * Math.max(0.15, Math.abs(Math.cos(spin))), r, 0, 0, 6.283); ctx.fill();
        C.glow(ctx, x, y, r * 4, [255, 190, 90], 0.5 * a * (0.6 + 0.4 * Math.abs(Math.sin(spin * 2)))); ctx.restore(); };
      // ---- mapa esquemático (ruta aproximada). (mx, my) esquina sup. izq., mw × mh. prog: avance de la ruta (0..1)
      const MAPPTS = { sg: [0.86, 0.16], beset: [0.66, 0.62], sank: [0.52, 0.52], pat: [0.42, 0.42], ele: [0.3, 0.26] };
      const map = (mx, my, mw, mh, a, prog, o) => { if (a <= 0.01) return; o = o || {}; const M = (p) => [mx + p[0] * mw, my + p[1] * mh];
        ctx.save(); ctx.globalAlpha *= a;
        ctx.fillStyle = "rgba(6,10,20,0.72)"; ctx.strokeStyle = "rgba(190,210,240,0.35)"; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.roundRect(mx - 16, my - 16, mw + 32, mh + 32, 10); ctx.fill(); ctx.stroke();
        // continente y península (esquema)
        const land = [[0.0, 1.0], [0.0, 0.8], [0.08, 0.72], [0.15, 0.6], [0.2, 0.5], [0.25, 0.41], [0.28, 0.37], [0.3, 0.39], [0.28, 0.46], [0.25, 0.56], [0.26, 0.68], [0.34, 0.78], [0.48, 0.83], [0.66, 0.86], [0.84, 0.82], [1.0, 0.85], [1.0, 1.0]];
        ctx.fillStyle = "rgba(200,214,236,0.85)"; ctx.beginPath(); land.forEach((p, i) => { const [x, y] = M(p); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }); ctx.closePath(); ctx.fill();
        ctx.fillStyle = "rgba(200,214,236,0.85)"; const [ex, ey] = M(MAPPTS.ele); ctx.beginPath(); ctx.ellipse(ex, ey - 6, 9, 4, -0.3, 0, 6.283); ctx.fill(); const [gx, gy] = M(MAPPTS.sg); ctx.beginPath(); ctx.ellipse(gx, gy - 6, 22, 6, -0.25, 0, 6.283); ctx.fill();
        ctx.restore();
        const lab = (txt, p, dx, dy) => { const [x, y] = M(p); label(txt, x + dx, y + dy, 14, [214, 228, 255], 0.85 * a); };
        lab("GEORGIA DEL SUR", MAPPTS.sg, 0, -26); lab("ISLA ELEFANTE", MAPPTS.ele, -10, -22); lab("MAR DE WEDDELL", [0.66, 0.44], 0, 0); lab("ANTÁRTIDA", [0.55, 0.93], 0, 0);
        if (o.goal) { const [x0, y0] = M([0.62, 0.8]), [x1, y1] = M([0.12, 1.02]); glowLine(curve(x0, y0, x1, y1, -10, 30), 1.6, [255, 190, 120], a * o.goal, 1, [6, 8]); }
        const route = [MAPPTS.sg, [0.8, 0.36], MAPPTS.beset, MAPPTS.sank, MAPPTS.pat, MAPPTS.ele, [0.55, 0.06], MAPPTS.sg].map(M), pts = [];
        for (let i = 0; i < route.length - 1; i++) { const seg = curve(route[i][0], route[i][1], route[i + 1][0], route[i + 1][1], i === 6 ? 20 : 8, 16); seg.forEach((p, j) => { if (j || !i) pts.push(p); }); }
        glowLine(pts, 2.0, [255, 200, 130], a, prog);
        (o.nodes || []).forEach(([k, na]) => { const [x, y] = M(MAPPTS[k]); node(x, y, 4, [255, 214, 150], a * na); });
        label(o.note || "RUTA APROXIMADA", mx + mw / 2, my + mh + 2, 12, [190, 205, 230], 0.6 * a); };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: el barco zarpa, el hielo lo atrapa y lo hunde; solos en el hielo; los 28 vuelven; el mapa
ST0 = """
      const shot = T < 24.0 ? 0 : (T < 32.8 ? 1 : 2);
      if (shot === 0) {
        const icy = P(14.6, 19.5), crush = P(18.6, 21.4), sink = P(21.6, 23.9);
        const cam = { x: K([[-1, -40], [14, 10], [24, 20]]) + Math.sin(T * 0.3) * 3, y: K([[-1, 0], [24, -6]]), z: K([[-1, 1.0], [13, 1.06], [17, 1.0], [23, 1.14]]), fx: 960, fy: 760 };
        const top = KC([[0, [8, 12, 26]], [14, [12, 16, 34]], [20, [6, 8, 18]]]), mid = KC([[0, [40, 48, 78]], [14, [56, 58, 86]], [20, [30, 34, 54]]]), hor = KC([[0, [214, 132, 92]], [14, [236, 150, 98]], [21, [150, 110, 110]]]), hor2 = C.mixc(hor, [255, 214, 160], 0.5);
        V.sky(ctx, [[0, top], [0.5, mid], [0.62, hor], [1, hor2]], 0, 700);
        D.stars(ctx, T, 0.35, 13, 120, 420, 0);
        const [sx, sy] = V.proj(cam, 0.05, 1500, 668); V.sun(ctx, sx, sy, 26, 0.85 - 0.3 * crush);
        V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 300, y1: 600, n: 12, seed: 8, drift: 5, sunX: sx, sunY: sy, warm: 0.8, alpha: 0.3, col: [60, 60, 86] }));
        V.rays(ctx, sx, sy, T, 0.3, { n: 18, col: [255, 196, 140], seed: 3 });
        V.camLayer(ctx, cam, 0.25, () => { const ys = sea(676, C.mixc(hor, [30, 34, 56], 0.6), [8, 10, 20], { span: 80, n: 90, lineA: 0.2, rim: hor2, rimA: 0.3, seed: 3 });
          berg(300, 678, 160, 34, C.mixc(hor, [70, 80, 110], 0.6), hor2, 0.4); berg(1680, 680, 230, 28, C.mixc(hor, [70, 80, 110], 0.6), hor2, 0.4); });
        let yS; V.camLayer(ctx, cam, 0.6, () => { yS = sea(700, C.mixc(hor, [24, 30, 50], 0.62), [4, 6, 12], { span: 320, n: 200, lineA: 0.24, rim: hor2, rimA: 0.35, seed: 9, amp: 3.5 });
          // témpanos que se acercan y se cierran alrededor
          for (let i = 0; i < 26; i++) { const side = i % 2 ? 1 : -1, q = C.clamp(icy * 1.3 - hsh(i) * 0.3), x0 = 960 + side * (500 + hsh(i + 1) * 900), x1 = 960 + side * (60 + hsh(i + 2) * 420), y = 712 + hsh(i + 4) * 90;
            if (q <= 0.01) continue; floe(C.lerp(x0, x1, C.ease(q)), y + Math.sin(T + i) * 1.5, 70 + hsh(i + 5) * 120, 9 + hsh(i + 6) * 10, 60 + i, C.mixc([150, 162, 186], hor2, 0.2), [36, 44, 64], hor2, 0.45); } });
        V.camLayer(ctx, cam, 1.0, () => { const bob = Math.sin(T * 1.2) * 3 * (1 - icy);
          shipE(C.lerp(900, 980, P(-1, 16)), 762 + bob + sink * 150, 1.25, { tilt: -0.012 + Math.sin(T * 0.9) * 0.012 * (1 - icy) + 0.2 * crush + 0.1 * sink, brk: C.clamp(P(19.6, 21.2) + 0.3 * sink), rim: hor2, rimA: 0.6 * (1 - 0.5 * crush), light: 1, lamp: 0.7 * (1 - crush) });
          // el hielo de enfrente: tapa la línea de flotación y se traga el barco
          if (icy > 0.01) { ctx.save(); ctx.globalAlpha = C.clamp(icy * 1.4); ice(778, { col: C.mixc([150, 164, 190], hor2, 0.18), colB: [10, 14, 24], n: 50, span: 120, lit: hor2, litA: 0.35, rim: hor2, rimA: 0.5, amp: 5, seed: 12 });
            ridge(560, 1360, 784, 60, crush, { col: [44, 54, 76], rim: hor2, rimA: 0.4, seed: 4 }); ctx.restore(); } });
        snow(60, 0.5 * P(16, 20), 0.6, 55, cam);
        V.motes(ctx, T, { n: 60, alpha: 0.35, cam: cam, seed: 17, col: [255, 220, 180] });
        V.grade(ctx, { warm: 0.55 * (1 - crush * 0.6), sun: [sx, sy], floorA: 0.6, cool: 0.25 + 0.2 * crush });
        label("DICIEMBRE DE 1914  ·  28 HOMBRES", 960, 360, 26, [214, 228, 255], PL(9.4, 10.2, 13.6, 14.4));
        dip(PL(23.0, 24.0, 24, 25));
      } else if (shot === 1) {
        // solos sobre el mar congelado, de noche
        const cam = { x: K([[24, -30], [33, 30]]), y: 0, z: K([[24, 1.12], [33, 1.0]]), fx: 960, fy: 864 };
        V.sky(ctx, [[0, [3, 5, 12]], [0.6, [12, 18, 34]], [0.8, [40, 46, 70]], [1, [70, 70, 90]]], 0, 860);
        D.stars(ctx, T, 0.9, 21, 260, 700, 0.002);
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 852, amp: 40, freq: 0.002, seed: 3, col: [36, 44, 66], colB: [24, 30, 48], x0: -500, x1: 2500 }); V.haze(ctx, 850, 60, [70, 80, 110], 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { ice(858, { col: [86, 98, 124], colB: [8, 10, 18], n: 70, lit: [170, 190, 230], litA: 0.2, seed: 21 });
          boat(560, 862, 0.75, { fill: "#05070c", rim: [140, 160, 200], rimA: 0.35 }); boat(1360, 864, 0.7, { fill: "#05070c", rim: [140, 160, 200], rimA: 0.35, flip: true });
          tent(1210, 862, 1.0, 0.6, "#04060a");
          const g = [[760, 190, 1], [850, 205, 0], [960, 230, 1], [1060, 200, 0]];
          g.forEach(([x, h, f], i) => V.figure(ctx, x, 864, h, { t: T, flip: !!f, hunch: 0.5, pockets: 0.8, look: i === 2 ? 0.4 * P(27, 29) : 0, coat: "long", build: 1.15, fill: "#030408", rim: [150, 170, 210], rimA: 0.55, light: f ? -1 : 1, glow: 0.12, seed: i * 2.3 })); });
        snow(90, 0.55, 0.9, 61, cam);
        V.grade(ctx, { warm: 0, floorA: 0.6, cool: 0.4 });
        dip(1 - P(24, 25.2)); dip(P(32.0, 32.8));
      } else {
        // amanecer: veintiocho luces vuelven; luego el mapa con los cinco momentos
        const cam = { x: K([[32.8, 0], [46, 30]]), y: 0, z: K([[32.8, 1.0], [46, 1.06]]), fx: 960, fy: 864 }, dawn = P(32.8, 39);
        const hor = C.mixc([120, 90, 100], [250, 160, 96], dawn), hor2 = C.mixc([150, 120, 120], [255, 214, 160], dawn);
        V.sky(ctx, [[0, C.mixc([6, 8, 18], [16, 22, 44], dawn)], [0.55, C.mixc([30, 34, 56], [70, 64, 92], dawn)], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1260, C.lerp(880, 820, dawn)); V.sun(ctx, sx, sy, 28, 0.3 + 0.7 * dawn);
        V.rays(ctx, sx, sy, T, 0.35 * dawn, { n: 22, col: [255, 200, 140], seed: 9 });
        V.camLayer(ctx, cam, 0.3, () => { sea(850, C.mixc(hor, [30, 34, 56], 0.55), [6, 8, 14], { span: 160, n: 120, lineA: 0.25, rim: hor2, rimA: 0.35, seed: 4 }); });
        V.camLayer(ctx, cam, 1.0, () => { ice(866, { col: C.mixc([100, 110, 140], hor2, 0.25), colB: [8, 10, 18], n: 50, lit: hor2, litA: 0.35, seed: 31, rim: hor2, rimA: 0.5 }); });
        // 28 luces: suben del hielo y forman una fila (33.3 – 38.6)
        const lf = PL(33.2, 34.4, 39.4, 40.4);
        for (let i = 0; i < 28; i++) { const q = C.eout(C.clamp((T - 33.3 - i * 0.12) / 2.2)); if (q <= 0) continue; const tx = 560 + (i % 14) * 61.5, ty = i < 14 ? 520 : 600, x0 = 960 + (hsh(i) - 0.5) * 900, y0 = 870;
          node(C.lerp(x0, tx, q), C.lerp(y0, ty, q) - Math.sin(q * 3.14) * 60, 4.2, [255, 214, 160], lf * (0.6 + 0.4 * q)); }
        label("28 DE 28", 960, 680, 30, [255, 226, 190], PL(37.0, 37.8, 39.2, 40.0));
        map(560, 330, 800, 470, PL(39.4, 40.4, 45.6, 46.6), P(40.0, 45.0), { nodes: [["beset", P(40.8, 41.4)], ["sank", P(41.6, 42.2)], ["pat", P(42.4, 43.0)], ["ele", P(43.2, 43.8)], ["sg", P(44.0, 44.6)]] });
        V.motes(ctx, T, { n: 50, alpha: 0.4, cam: cam, seed: 19 });
        V.grade(ctx, { warm: 0.6 * dawn, sun: [sx, sy], floorA: 0.6, cool: 0.2 });
        dip(1 - P(32.8, 33.8));
      }
"""

# ---------------------------------------------------------------- CH1 el hielo se cierra: atrapado, meses, presión, la orden; la meta que se rompe y la nueva meta
ST1 = """
      const shot = T < 18.8 ? 0 : 1;
      if (shot === 0) {
        const night = PL(9.0, 12.0, 14.6, 16.2), press = P(15.8, 18.4);
        const cam = { x: K([[-1, -30], [18.8, 30]]) + Math.sin(T * 0.27) * 3, y: 0, z: K([[-1, 1.0], [15, 1.08], [18.8, 1.16]]), fx: 960, fy: 800 };
        const hor = C.mixc([236, 156, 104], [60, 70, 110], night), hor2 = C.mixc([255, 214, 160], [110, 120, 160], night);
        V.sky(ctx, [[0, C.mixc([14, 20, 40], [2, 4, 10], night)], [0.5, C.mixc([60, 62, 92], [10, 14, 30], night)], [0.78, hor], [1, hor2]], 0, 790);
        D.stars(ctx, T, 0.2 + 0.8 * night, 31, 240, 700, 0.003);
        const sunY = K([[-1, 742], [9, 772], [12, 860], [15.5, 820], [18.8, 770]]), [sx, sy] = V.proj(cam, 0.05, 1440, sunY); V.sun(ctx, sx, sy, 24, 0.8 * (1 - night));
        V.rays(ctx, sx, sy, T, 0.25 * (1 - night), { n: 16, col: [255, 200, 140], seed: 2 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 786, amp: 22, freq: 0.003, seed: 9, col: C.mixc(hor, [70, 80, 110], 0.6), colB: C.mixc(hor, [40, 48, 70], 0.7), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 786, 50, hor, 0.35); });
        V.camLayer(ctx, cam, 0.5, () => { ice(792, { col: C.mixc([150, 162, 190], hor2, 0.25), colB: [14, 18, 30], n: 60, span: 120, lit: hor2, litA: 0.3, seed: 41, rim: hor2, rimA: 0.4 }); });
        V.camLayer(ctx, cam, 1.0, () => { const sh = press * Math.sin(T * 23) * 1.2;
          shipE(960 + sh, 812, 1.15, { tilt: -0.02 + 0.16 * press, brk: 0, rim: hor2, rimA: 0.65, light: 1, lamp: 0.7 * night + 0.3 });
          ice(822, { col: C.mixc([150, 164, 190], hor2, 0.22), colB: [8, 10, 18], n: 60, span: 160, lit: hor2, litA: 0.35, seed: 44, rim: hor2, rimA: 0.5, amp: 6 });
          ridge(520, 860, 830, 70, P(15.4, 17.6), { col: [40, 50, 72], rim: hor2, rimA: 0.45, seed: 9 }); ridge(1100, 1440, 830, 80, P(15.8, 18.0), { col: [40, 50, 72], rim: hor2, rimA: 0.45, seed: 13 });
          // crujidos: grietas de luz en el hielo
          for (let i = 0; i < 5; i++) { const g = PL(16.2 + i * 0.3, 16.6 + i * 0.3, 18.4, 18.8); if (g <= 0.01) continue; const x0 = 980 + (i - 2) * 120;
            glowLine([[x0, 840], [x0 + 30, 856], [x0 - 10, 870], [x0 + 40, 878]], 1.2, [190, 220, 255], 0.7 * g, g); } });
        label("10 MESES A LA DERIVA", 960, 360, 28, [214, 228, 255], PL(12.2, 13.0, 15.0, 15.8));
        snow(70, 0.3 + 0.4 * night, 0.7, 71, cam);
        V.grade(ctx, { warm: 0.5 * (1 - night), sun: [sx, sy], floorA: 0.6, cool: 0.25 + 0.25 * night });
        dateTag("ENERO DE 1915  ·  MAR DE WEDDELL", PL(0.2, 1.0, 7.0, 7.8));
        dip(PL(18.2, 18.8, 18.8, 19.6));
      } else {
        // la orden, la meta rota y la meta nueva
        const dawn = P(33, 42), cam = { x: K([[18.8, -20], [30, 10], [45.5, 40]]) + Math.sin(T * 0.3) * 2, y: 0, z: K([[18.8, 1.1], [26, 1.0], [45.5, 1.06]]), fx: 960, fy: 864 };
        const hor = C.mixc([90, 90, 120], [246, 156, 98], dawn), hor2 = C.mixc([150, 160, 200], [255, 214, 160], dawn);
        V.sky(ctx, [[0, C.mixc([4, 6, 14], [14, 20, 40], dawn)], [0.55, C.mixc([20, 26, 46], [62, 60, 90], dawn)], [0.8, hor], [1, hor2]], 0, 860);
        D.stars(ctx, T, 0.8 * (1 - dawn), 33, 200, 640, 0.002);
        // la vieja meta: una línea punteada que cruza el continente, se rompe (25–28)
        const old = PL(19.5, 20.5, 25.6, 27.8), brkO = P(25.6, 27.6);
        if (old > 0.01) { for (let i = 0; i < 9; i++) { const x = 1000 + i * 55 - brkO * 30 * (i % 2 ? 1 : -1), y = 620 + Math.sin(i * 0.7) * 10 + brkO * brkO * 160 * hsh(i); node(x, y, 3, [255, 180, 110], old * (1 - brkO * hsh(i + 2))); } }
        // la meta nueva: un punto cálido sobre el horizonte, a la izquierda (casa)
        const nw = P(30.4, 32.4), [hx, hy] = [600, 640];
        const [sx, sy] = V.proj(cam, 0.05, 560, C.lerp(900, 800, dawn)); V.sun(ctx, sx, sy, 24, 0.9 * dawn);
        V.rays(ctx, sx, sy, T, 0.3 * dawn, { n: 18, col: [255, 200, 140], seed: 6 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 30, freq: 0.0025, seed: 19, col: C.mixc(hor, [50, 60, 90], 0.6), colB: C.mixc(hor, [30, 36, 56], 0.7), rim: hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, 846, 50, hor, 0.35); });
        V.camLayer(ctx, cam, 0.55, () => { ice(852, { col: C.mixc([110, 120, 150], hor2, 0.2), colB: [10, 14, 24], n: 40, span: 100, seed: 51 });
          shipE(1330, 860, 0.62, { tilt: 0.3, brk: 0.7, fill: C.rgba(C.mixc(hor, [6, 8, 14], 0.85), 1), rim: hor2, rimA: 0.35 });
          // hombres bajando del barco con cajas (19–25)
          for (let k = 0; k < 5; k++) { const x0 = 1240 - k * 40, x = x0 - Math.max(0, T - 19.4 - k * 0.6) * 38; if (T < 19.4 + k * 0.6 || x < 780) continue;
            V.figure(ctx, x, 858, 112, { t: T, walk: (x0 - x) / (112 / 180 * 22.3), flip: true, hunch: 0.4, fill: C.rgba(C.mixc(hor, [6, 8, 12], 0.8), 1), rim: hor2, rimA: 0.35, light: 1, coat: "long", build: 1.1, bag: true, seed: k * 1.9 }); } });
        V.camLayer(ctx, cam, 1.0, () => { ice(866, { col: C.mixc([120, 132, 160], hor2, 0.25), colB: [6, 8, 14], n: 60, lit: hor2, litA: 0.3, seed: 52, rim: hor2, rimA: 0.45 });
          // Shackleton: da la orden, ve romperse la meta y se voltea hacia la nueva
          const turn = T > 30.6; const fx = 980 - P(36.4, 45.5) * 160;
          V.longShadow(ctx, fx, 866, 260, 0.45 * dawn, 1);
          V.figure(ctx, fx, 866, 300, { t: T, flip: turn, walk: T > 36.4 ? (P(36.4, 45.5) * 160) / (300 / 180 * 22.3) : null, look: 0.25 * PL(26, 27, 29, 30) + 0.3 * PL(31, 32, 35, 36), hunch: 0.35 * PL(25.6, 26.6, 29.8, 30.8),
            coat: "long", build: 1.15, fill: "#030408", rim: C.mixc([150, 170, 210], [255, 200, 140], dawn), rimA: 0.8, light: turn ? -1 : 1, glow: 0.2 + 0.3 * dawn, seed: 3.3 });
          glowLine(curve(fx - 40, 866 - 250, 600, 700, 50, 40), 1.3, [255, 200, 130], 0.6 * nw * (1 - P(41, 43)), nw);
          // los que lo siguen (37–45)
          for (let k = 0; k < 4; k++) { const x = 1260 + k * 120 - P(37 + k * 0.4, 45.5) * 300; if (T < 37 + k * 0.4) continue;
            V.figure(ctx, x, 866, 230 - k * 12, { t: T, walk: (P(37 + k * 0.4, 45.5) * 300) / ((230 - k * 12) / 180 * 22.3) + k, flip: true, coat: k % 2 ? "jacket" : "long", build: 1.1, fill: "#040509", rim: hor2, rimA: 0.5, light: -1, seed: 7 + k }); } });
        label("LA META: CRUZAR LA ANTÁRTIDA", 1040, 560, 22, [255, 214, 170], old * (1 - brkO) * PL(20.5, 21.3, 25, 26));
        label("NUEVA META: TODOS A CASA", 960, 360, 28, [255, 226, 190], PL(37.0, 37.8, 41.4, 42.0));
        snow(60, 0.4 * (1 - dawn), 0.6, 73, cam);
        V.motes(ctx, T, { n: 60, alpha: 0.4 * dawn, cam: cam, seed: 23 });
        V.grade(ctx, { warm: 0.55 * dawn, sun: [sx, sy], floorA: 0.6, cool: 0.3 - 0.15 * dawn });
        dateTag("27 DE OCTUBRE DE 1915", PL(19.6, 20.4, 24.2, 25.0));
        dip(1 - P(18.8, 19.6));
      }
"""

# ---------------------------------------------------------------- CH2 menos de un kilo: arrastrando los botes; dos libras; las monedas y la Biblia; las fotografías se quedan
ST2 = """
      const shot = T < 10.2 ? 0 : 1;
      if (shot === 0) {
        const cam = { x: K([[-1, -60], [10.2, 40]]), y: 0, z: 1.02, fx: 960, fy: 864 };
        const hor = [200, 150, 130], hor2 = [250, 206, 170];
        V.sky(ctx, [[0, [16, 22, 40]], [0.5, [60, 66, 96]], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1500, 800); V.sun(ctx, sx, sy, 22, 0.6);
        V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 250, y1: 640, n: 12, seed: 18, drift: 8, sunX: sx, sunY: sy, warm: 0.6, alpha: 0.35, col: [70, 76, 104] }));
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 26, freq: 0.003, seed: 29, col: C.mixc(hor, [60, 70, 100], 0.6), colB: C.mixc(hor, [40, 46, 70], 0.7), rim: hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, 846, 60, hor, 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { ice(866, { col: [140, 150, 176], colB: [10, 12, 22], n: 70, lit: hor2, litA: 0.3, seed: 61, rim: hor2, rimA: 0.4 });
          // la fila: hombres jalando un bote sobre un trineo
          const adv = (T + 1) * 34, bx = 560 + adv;
          ctx.save(); ctx.strokeStyle = "#05060a"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(bx + 100, 846); ctx.lineTo(bx + 190, 790); ctx.lineTo(bx + 448, 790); ctx.stroke(); ctx.restore();
          ctx.fillStyle = "#05060a"; ctx.fillRect(bx - 110, 858, 230, 5);
          boat(bx, 846, 1.25, { fill: "#05060a", rim: hor2, rimA: 0.5 });
          for (let k = 0; k < 5; k++) { const x = bx + 200 + k * 62; V.figure(ctx, x, 866, 190, { t: T, walk: adv / (190 / 180 * 22.3) + k * 0.9, lean: 0.32, hunch: 0.6, coat: "long", build: 1.12, fill: "#04050a", rim: hor2, rimA: 0.5, light: 1, seed: k * 2.1 }); } });
        snow(110, 0.55, 2.2, 81, cam);
        V.grade(ctx, { warm: 0.35, sun: [sx, sy], floorA: 0.6, cool: 0.35 });
        dateTag("OCTUBRE DE 1915  ·  SOBRE EL HIELO", PL(0.2, 1.0, 7.0, 7.8));
        dip(PL(9.6, 10.2, 10.2, 10.9));
      } else {
        const cam = { x: K([[10.2, 0], [34, 20], [44, 60]]) + Math.sin(T * 0.3) * 2, y: 0, z: K([[10.2, 1.0], [24, 1.1], [33, 1.14], [44, 1.04]]), fx: 960, fy: 866 }, warm = P(28, 40);
        const hor = C.mixc([180, 140, 130], [246, 160, 100], warm), hor2 = C.mixc([230, 200, 180], [255, 214, 160], warm);
        V.sky(ctx, [[0, [12, 16, 32]], [0.5, [50, 54, 82]], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1480, 790); V.sun(ctx, sx, sy, 24, 0.55 + 0.4 * warm);
        V.rays(ctx, sx, sy, T, 0.2 + 0.25 * warm, { n: 18, col: [255, 200, 140], seed: 12 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 24, freq: 0.003, seed: 33, col: C.mixc(hor, [60, 70, 100], 0.6), colB: C.mixc(hor, [40, 46, 70], 0.7), rim: hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, 846, 50, hor, 0.35); });
        V.camLayer(ctx, cam, 1.0, () => { ice(866, { col: [150, 160, 186], colB: [10, 12, 22], n: 60, lit: hor2, litA: 0.3, seed: 62, rim: hor2, rimA: 0.45 });
          const walkA = P(35.0, 43.5), fx = 820 + walkA * 260;
          // lo que no se puede llevar: el montón de cosas que se desvanece (10.6–18)
          const pile = PL(10.6, 11.6, 16.2, 18.4);
          if (pile > 0.01) { ctx.save(); ctx.globalAlpha = pile; ctx.fillStyle = "#05060b";
            ctx.fillRect(1040, 790, 120, 76); ctx.fillRect(1170, 820, 80, 46); ctx.fillRect(1060, 750, 60, 40); ctx.beginPath(); ctx.arc(1210, 800, 20, 0, 6.283); ctx.fill(); ctx.fillRect(1130, 770, 50, 20);
            ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.4); ctx.lineWidth = 1.5; ctx.strokeRect(1040, 790, 120, 76); ctx.strokeRect(1170, 820, 80, 46); ctx.restore(); }
          // el atado chico (lo que sí se lleva)
          const bundle = P(15.6, 17.0); if (bundle > 0.01 && walkA < 0.05) { ctx.save(); ctx.globalAlpha = bundle; ctx.fillStyle = "#05060b"; ctx.beginPath(); ctx.roundRect(1060, 838, 46, 26, 8); ctx.fill(); ctx.restore(); C.glow(ctx, 1083, 850, 50, hor2, 0.3 * bundle); }
          // monedas: salen de su mano y caen en la nieve (19.8–23.4)
          for (let i = 0; i < 7; i++) { const t0 = 19.9 + i * 0.22, q = C.clamp((T - t0) / 1.2); if (q <= 0) continue; const tx = 1020 + i * 34 + hsh(i) * 20, ty = 858 + hsh(i + 1) * 8;
            const x = C.lerp(fx + 70, tx, q), y = C.lerp(866 - 175, ty, q) - Math.sin(q * 3.14) * 90; const fade = 1 - 0.75 * P(30.5, 36) - 0.25 * P(40, 44);
            coin(x, y, 6, T * 9 * (1 - q) + i, fade); }
          // hojas de la Biblia: se desprenden como luz y van a su pecho (24–27.5)
          for (let i = 0; i < 3; i++) { const q = C.clamp((T - 24.2 - i * 0.5) / 2.4); if (q <= 0 || q >= 1) continue; const x = C.lerp(fx + 80, fx + 8, q) + Math.sin(q * 6) * 20, y = C.lerp(866 - 170, 866 - 220, q) - Math.sin(q * 3.14) * 70;
            ctx.save(); ctx.translate(x, y); ctx.rotate(Math.sin(T * 3 + i) * 0.6); ctx.fillStyle = C.rgba([255, 236, 200], 0.85 * (1 - q * 0.5)); ctx.fillRect(-12, -16, 24, 32); ctx.restore(); C.glow(ctx, x, y, 40, [255, 220, 170], 0.4 * (1 - q)); }
          // la fotografía que se queda (29–36): una luz en su pecho
          const ph = PL(28.8, 30.0, 42, 44); if (ph > 0.01) { C.glow(ctx, fx + 14, 866 - 205, 60, [255, 214, 160], 0.6 * ph); node(fx + 14, 866 - 205, 3.5, [255, 220, 170], ph); }
          V.longShadow(ctx, fx, 866, 260, 0.45, -1);
          V.figure(ctx, fx, 866, 310, { t: T, walk: walkA > 0 ? (walkA * 260) / (310 / 180 * 22.3) : null, look: -0.2 * PL(19.6, 20.2, 23, 24) + 0.2 * PL(30, 31, 34, 35), hunch: 0.2 * PL(24, 25, 27, 28),
            coat: "long", build: 1.15, fill: "#030408", rim: hor2, rimA: 0.8, light: 1, glow: 0.25 + 0.2 * warm, seed: 3.3 });
          if (walkA > 0.01) { ctx.save(); ctx.fillStyle = "#030408"; ctx.beginPath(); ctx.roundRect(fx - 40, 866 - 150, 30, 22, 7); ctx.fill(); ctx.restore(); } });
        label("2 LIBRAS  ≈  0,9 KG POR HOMBRE", 960, 360, 28, [214, 228, 255], PL(12.4, 13.2, 18.4, 19.2));
        label("«LAS MONEDAS SE TIRARON, LAS FOTOGRAFÍAS SE QUEDARON»", 960, 360, 22, [255, 226, 190], PL(30.2, 31.0, 34.6, 35.4));
        label("— SHACKLETON, SOUTH (1919)", 960, 400, 16, [214, 220, 236], PL(30.6, 31.4, 34.6, 35.4));
        snow(70, 0.35, 1.0, 83, cam);
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 29 });
        V.grade(ctx, { warm: 0.3 + 0.35 * warm, sun: [sx, sy], floorA: 0.6, cool: 0.25 });
        dip(1 - P(10.2, 10.9));
      }
"""

# ---------------------------------------------------------------- CH3 el Campamento Paciencia: el hielo roto; las tiendas; esperar despiertos; el agua se abre; tres botes
ST3 = """
      const shot = T < 11.6 ? 0 : 1;
      if (shot === 0) {
        const cam = { x: K([[-1, -20], [11.6, 30]]), y: 0, z: K([[-1, 1.0], [11.6, 1.08]]), fx: 960, fy: 866 }, crack = P(6.4, 9.6);
        const hor = [190, 150, 140], hor2 = [246, 206, 176];
        V.sky(ctx, [[0, [12, 16, 32]], [0.5, [54, 58, 86]], [0.8, hor], [1, hor2]], 0, 830);
        const [sx, sy] = V.proj(cam, 0.05, 1380, 790); V.sun(ctx, sx, sy, 22, 0.6);
        V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: 800, amp: 70, freq: 0.0024, seed: 37, col: C.mixc(hor, [80, 90, 120], 0.55), colB: C.mixc(hor, [50, 56, 80], 0.7), rim: hor2, rimA: 0.3, sunX: sx, x0: 1100, x1: 2600 }); V.haze(ctx, 800, 70, hor, 0.4); });
        V.camLayer(ctx, cam, 0.4, () => { ice(806, { col: [150, 160, 186], colB: [20, 24, 36], n: 40, span: 70, seed: 71 }); });
        V.camLayer(ctx, cam, 1.0, () => { ice(866, { col: [150, 160, 186], colB: [10, 12, 22], n: 60, lit: hor2, litA: 0.3, seed: 72, rim: hor2, rimA: 0.4 });
          // la grieta que se abre enfrente
          if (crack > 0.01) { ctx.save(); ctx.fillStyle = "#020309"; ctx.beginPath(); ctx.moveTo(-400, 840); for (let x = -400; x <= 2300; x += 40) ctx.lineTo(x, 840 + V.fbm(x * 0.01, 3, 3) * 6 - crack * 7); for (let x = 2300; x >= -400; x -= 40) ctx.lineTo(x, 846 + V.fbm(x * 0.01, 5, 3) * 6 + crack * 9); ctx.closePath(); ctx.fill();
            ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.4 * crack); ctx.lineWidth = 1.2; ctx.stroke(); ctx.restore(); ridge(-200, 2200, 836, 30, crack, { col: [56, 64, 88], rim: hor2, rimA: 0.35, seed: 15 }); }
          const stop = P(6.2, 8.6);
          for (let k = 0; k < 4; k++) { const x0 = 620 + k * 120, x = x0 + Math.min(T + 1, 7.4 + k * 0.2) * 22; const h = 220 - k * 8;
            V.figure(ctx, x, 868, h, { t: T, walk: T < 7.4 + k * 0.2 ? (x - x0) / (h / 180 * 22.3) : null, look: 0.2 * stop, hunch: 0.4 * P(9, 10.6), coat: "long", build: 1.12, fill: "#04050a", rim: hor2, rimA: 0.5, light: 1, bag: k % 2 === 0, seed: k * 3.1 }); } });
        snow(60, 0.35, 0.8, 91, cam);
        V.grade(ctx, { warm: 0.35, sun: [sx, sy], floorA: 0.6, cool: 0.3 });
        dateTag("DICIEMBRE DE 1915", PL(0.2, 1.0, 7.0, 7.8));
        dip(PL(11.0, 11.6, 11.6, 12.3));
      } else {
        // el campamento: el tiempo pasa (sol que gira bajo); despiertos; el agua se abre; tres botes al mar
        const cyc = C.clamp((T - 19.6) / 5.0), sunA = -1.0 + cyc * 6.283 * 2, open = P(32.6, 38.0), dawn = P(36, 46);
        const cam = { x: K([[11.6, -20], [32, 0], [47.5, 80]]) + Math.sin(T * 0.3) * 2, y: K([[11.6, 0], [40, 0], [47.5, -10]]), z: K([[11.6, 1.15], [24, 1.22], [33, 1.15], [47.5, 1.2]]), fx: 960, fy: 866 };
        const day = 0.5 + 0.5 * Math.sin(sunA), hor = C.mixc(C.mixc([80, 90, 130], [236, 160, 110], day), [250, 160, 96], dawn), hor2 = C.mixc(hor, [255, 220, 170], 0.5);
        V.sky(ctx, [[0, C.mixc([4, 6, 16], [18, 24, 46], Math.max(day, dawn))], [0.55, C.mixc([20, 24, 44], [64, 64, 96], Math.max(day, dawn))], [0.8, hor], [1, hor2]], 0, 840);
        D.stars(ctx, T, 0.6 * (1 - Math.max(day, dawn)), 41, 200, 600, 0.002);
        const sxw = T < 19.6 ? 1420 : (T < 30 ? 960 + Math.cos(sunA) * 560 : 1320), syw = T < 19.6 ? 780 : (T < 30 ? 800 - Math.sin(sunA) * 70 : C.lerp(840, 780, dawn));
        const [sx, sy] = V.proj(cam, 0.05, sxw, syw); V.sun(ctx, sx, sy, 22, T < 30 ? 0.3 + 0.6 * day : 0.5 + 0.5 * dawn);
        V.rays(ctx, sx, sy, T, 0.3 * dawn, { n: 18, col: [255, 200, 140], seed: 14 });
        V.camLayer(ctx, cam, 0.25, () => { sea(836, C.mixc(hor, [24, 30, 50], 0.6), [6, 8, 14], { span: 60, n: 60, lineA: 0.2, seed: 6 }); for (let i = 0; i < 7; i++) floe(-200 + i * 380 + hsh(i) * 120, 846, 120 + hsh(i + 1) * 100, 8, 80 + i, C.mixc([130, 140, 170], hor2, 0.2), [30, 36, 56], hor2, 0.3); });
        V.camLayer(ctx, cam, 1.0, () => {
          // el canal de agua que se abre delante del campamento (32.6–38)
          ice(866, { col: C.mixc([136, 146, 172], hor2, 0.2), colB: [8, 10, 18], n: 60, lit: hor2, litA: 0.3, seed: 81, rim: hor2, rimA: 0.4 });
          if (open > 0.01) { ctx.save(); const y0 = 872, y1 = 872 + 60 * open; ctx.beginPath(); ctx.moveTo(-400, y0); for (let x = -400; x <= 2300; x += 30) ctx.lineTo(x, y0 + V.fbm(x * 0.008, 7, 3) * 4); ctx.lineTo(2300, y1); for (let x = 2300; x >= -400; x -= 30) ctx.lineTo(x, y1 + V.fbm(x * 0.008, 9, 3) * 5); ctx.closePath();
            const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, C.rgba(C.mixc(hor, [20, 26, 44], 0.5), 1)); g.addColorStop(1, "rgba(4,6,12,1)"); ctx.fillStyle = g; ctx.fill(); ctx.restore();
            sunPath(sx, y0 + 4, y0 + 60 * open, [255, 200, 140], 0.5 * open); }
          // tiendas
          [[700, 1.1], [860, 0.95], [1120, 1.05], [1300, 0.9]].forEach(([x, s], i) => tent(x, 862, s, 0.35 + 0.5 * (1 - day) * (T < 30 ? 1 : 0.5), "#04060b"));
          // los tres botes: junto al campamento, luego al agua y hacia el amanecer (38–47.5)
          for (let i = 0; i < 3; i++) { const go = P(38.2 + i * 0.5, 47.5), x = C.lerp(560 + i * 380, 640 + i * 250, P(37.6, 38.6)) + go * 160, y = C.lerp(864, 900, P(38.0, 39.2)), onW = T > 38.6;
            if (y > 880 && onW) { boat(x, Math.min(y, 892) - 6 + Math.sin(T * 1.5 + i) * 2, 1.0, { fill: "#04060b", rim: hor2, rimA: 0.55, men: 5, oars: true }); }
            else boat(x, 862, 0.85, { fill: "#04060b", rim: hor2, rimA: 0.45 }); }
          // gente: cuida los botes, cuenta la comida, vigila el hielo (24–31.5)
          const act = PL(23.6, 24.6, 36.6, 37.6);
          if (act > 0.01) { ctx.save(); ctx.globalAlpha = act;
            V.figure(ctx, 600, 866, 230, { t: T, hunch: 0.8, coat: "long", build: 1.12, fill: "#03040a", rim: hor2, rimA: 0.6, light: 1, seed: 1.1 });
            ctx.fillStyle = "#03040a"; for (let b = 0; b < 4; b++) ctx.fillRect(920 + (b % 2) * 46, 866 - 34 - Math.floor(b / 2) * 34, 42, 32);
            for (let b = 0; b < 4; b++) node(941 + (b % 2) * 46, 866 - 18 - Math.floor(b / 2) * 34, 2.4, [255, 210, 150], PL(26.2 + b * 0.35, 26.5 + b * 0.35, 36, 37));
            V.figure(ctx, 1040, 866, 236, { t: T, flip: true, hunch: 0.3, look: -0.3, coat: "jacket", build: 1.08, fill: "#03040a", rim: hor2, rimA: 0.6, light: -1, seed: 4.4 });
            ctx.fillStyle = "#03040a"; ctx.beginPath(); ctx.moveTo(1240, 866); ctx.lineTo(1262, 800); ctx.lineTo(1330, 796); ctx.lineTo(1352, 866); ctx.closePath(); ctx.fill();
            V.figure(ctx, 1296, 798, 220, { t: T, look: 0.5, coat: "long", build: 1.1, fill: "#03040a", rim: hor2, rimA: 0.7, light: 1, glow: 0.2, seed: 6.2 }); ctx.restore(); } });
        label("CAMPAMENTO PACIENCIA", 960, 360, 30, [255, 226, 190], PL(17.2, 18.0, 22.4, 23.2));
        label("«PATIENCE CAMP»  ·  29 DE DICIEMBRE DE 1915", 960, 402, 16, [214, 228, 255], PL(17.6, 18.4, 22.4, 23.2));
        label("ABRIL DE 1916", 960, 360, 26, [214, 228, 255], PL(32.6, 33.4, 36.6, 37.4));
        snow(50, 0.3 * (1 - dawn), 0.7, 93, cam);
        V.motes(ctx, T, { n: 60, alpha: 0.4 * dawn, cam: cam, seed: 39 });
        V.grade(ctx, { warm: 0.6 * Math.max(dawn, day * 0.5), sun: [sx, sy], floorA: 0.55, cool: 0.25 });
        dip(1 - P(11.6, 12.3));
      }
      function sunPath(sx, y0, y1, col, a) { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; const r = C.rng(41);
        for (let i = 0; i < 60; i++) { const q = Math.pow(r(), 1.3), y = y0 + q * (y1 - y0), w = (6 + 30 * q) * (0.4 + r()), x = sx + (r() - 0.5) * (40 + 200 * q) + Math.sin(T + i) * 5, tw = Math.max(0, Math.sin(T * 2.3 + i * 2.1));
          ctx.fillStyle = C.rgba(col, a * tw * (0.5 + 0.5 * q)); ctx.fillRect(x - w / 2, y, w, 1.2 + 1.4 * q); } ctx.restore(); }
"""

# ---------------------------------------------------------------- CH4 un rayo de sol: isla Elefante; el James Caird; Worsley y el sol; las montañas de Georgia del Sur
ST4 = """
      const shot = T < 11.6 ? 0 : (T < 24.6 ? 1 : (T < 39.8 ? 2 : 3));
      if (shot === 0) {
        const cam = { x: K([[-1, -30], [11.6, 20]]), y: 0, z: K([[-1, 1.0], [11.6, 1.08]]), fx: 960, fy: 866 };
        const hor = [120, 120, 150], hor2 = [200, 200, 220];
        V.sky(ctx, [[0, [10, 14, 26]], [0.5, [44, 50, 74]], [0.8, hor], [1, hor2]], 0, 860);
        V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 200, y1: 560, n: 14, seed: 28, drift: 10, sunX: 1500, sunY: 600, warm: 0.2, alpha: 0.45, col: [60, 64, 86] }));
        V.camLayer(ctx, cam, 0.35, () => { const yA = V.range(ctx, { base: 840, amp: 280, freq: 0.0018, seed: 43, col: [30, 34, 50], colB: [16, 18, 30], detail: 0.12, x0: -500, x1: 2500 });
          ctx.save(); for (let x = -500; x < 2500; x += 5) { const y = yA(x), L = 10 + 50 * hsh(Math.floor(x / 5)); ctx.strokeStyle = `rgba(200,212,236,${0.18 * hsh(Math.floor(x / 5) + 9)})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x, y + 2); ctx.lineTo(x + 6, y + L); ctx.stroke(); } ctx.restore();
          V.haze(ctx, 840, 90, hor, 0.45); });
        V.camLayer(ctx, cam, 0.7, () => { sea(850, [40, 46, 66], [4, 6, 12], { span: 200, n: 160, lineA: 0.25, line: [200, 220, 240], seed: 12, amp: 4 }); });
        V.camLayer(ctx, cam, 1.0, () => { ctx.fillStyle = "#04060b"; ctx.beginPath(); ctx.moveTo(-300, 900); ctx.quadraticCurveTo(600, 852, 1000, 860); ctx.quadraticCurveTo(1300, 866, 2300, 920); ctx.lineTo(2300, 1300); ctx.lineTo(-300, 1300); ctx.closePath(); ctx.fill();
          boat(600, 858, 0.7, { fill: "#04060b", rim: hor2, rimA: 0.3 }); boat(1320, 864, 0.65, { fill: "#04060b", rim: hor2, rimA: 0.3, flip: true });
          for (let k = 0; k < 9; k++) { const x = 700 + k * 66, h = 150 + hsh(k) * 30; V.figure(ctx, x, 862, h, { t: T, flip: k % 3 === 0, hunch: 0.5, pockets: 0.6, coat: "long", build: 1.12, fill: "#03040a", rim: hor2, rimA: 0.4, light: 1, seed: k * 1.7 }); } });
        snow(120, 0.55, 2.4, 101, cam);
        V.grade(ctx, { warm: 0, floorA: 0.6, cool: 0.45 });
        dateTag("ABRIL DE 1916  ·  ISLA ELEFANTE", PL(0.2, 1.0, 7.0, 7.8));
        dip(PL(11.0, 11.6, 11.6, 12.3));
      } else if (shot === 1) {
        // el James Caird en el oleaje de la tormenta
        const cam = { x: Math.sin(T * 0.4) * 10, y: Math.sin(T * 0.7) * 8, z: K([[11.6, 1.0], [24.6, 1.12]]), fx: 960, fy: 760 };
        V.sky(ctx, [[0, [12, 16, 28]], [0.5, [44, 50, 70]], [0.8, [92, 98, 120]], [1, [112, 118, 134]]], 0, 760);
        V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 120, y1: 640, n: 18, seed: 38, drift: 30, sunX: 1500, sunY: 500, warm: 0.1, alpha: 0.55, col: [40, 44, 62] }));
        V.camLayer(ctx, cam, 0.4, () => swell(730, 60, T * 0.9, [30, 36, 54], { foam: 0.35, bot: [6, 8, 14] }));
        let yB; V.camLayer(ctx, cam, 1.0, () => { const ph = T * 1.1; const yW = (x) => 800 - 90 * (0.5 + 0.5 * Math.sin(x * 0.0042 + ph)) - 16 * Math.sin(x * 0.017 - ph * 1.7);
          const bx = 960, by = yW(bx), ang = Math.atan2(yW(bx + 40) - yW(bx - 40), 80);
          boat(bx, by + 4, 2.0, { tilt: ang * 0.7, mast: true, sail: true, fill: "#03050a", rim: [190, 210, 235], rimA: 0.7, men: 4 });
          swell(800, 90, ph, [22, 28, 44], { foam: 0.6, bot: [3, 4, 8] });
          // primer plano: otra ola que pasa abajo, fuera de la franja de subtítulos
          swell(1010, 70, ph * 1.2 + 2, [8, 10, 18], { foam: 0.35, bot: [0, 0, 0] }); });
        map(1500, 60, 340, 200, PL(17.6, 18.4, 23.6, 24.4), 1, { nodes: [["ele", 1], ["sg", 1]], note: "≈ 1.300 KM" });
        snow(160, 0.5, 4.0, 111, cam);
        V.grade(ctx, { warm: 0, floorA: 0.5, cool: 0.5 });
        dip(1 - P(11.6, 12.3)); dip(P(24.0, 24.6));
      } else if (shot === 2) {
        // Worsley de pie, agarrado del mástil, mide el sol cuando las nubes se abren
        const gap = PL(33.4, 35.0, 38.6, 39.8), cam = { x: Math.sin(T * 0.4) * 6, y: Math.sin(T * 0.8) * 5, z: K([[24.6, 1.0], [33, 1.08], [39.8, 1.14]]), fx: 960, fy: 820 };
        V.sky(ctx, [[0, C.mixc([6, 8, 16], [30, 30, 50], gap)], [0.5, C.mixc([24, 28, 44], [80, 70, 90], gap)], [0.85, C.mixc([56, 60, 80], [220, 160, 110], gap)], [1, [80, 84, 100]]], 0, 800);
        const [sx, sy] = V.proj(cam, 0.05, 1240, 380); V.sun(ctx, sx, sy, 30, 0.1 + 0.9 * gap);
        // nubes que se abren alrededor del sol
        V.camLayer(ctx, cam, 0.05, () => { const r = C.rng(5); for (let i = 0; i < 26; i++) { const bx = r() * 2200 - 140, by = 140 + r() * 520, w = 300 + r() * 500, hh = 40 + r() * 70, dxs = bx - 1240, push = gap * Math.sign(dxs || 1) * 260 * Math.exp(-Math.abs(by - 380) / 260);
          const x = bx + push + T * 6, col = C.mixc([30, 34, 50], [200, 130, 90], gap * Math.exp(-Math.hypot(x - 1240, by - 380) / 500));
          const g = ctx.createRadialGradient(x, by, 0, x, by, w / 2); g.addColorStop(0, C.rgba(col, 0.85)); g.addColorStop(1, C.rgba(col, 0)); ctx.save(); ctx.fillStyle = g; ctx.translate(x, by); ctx.scale(1, hh / (w / 2)); ctx.beginPath(); ctx.arc(0, 0, w / 2, 0, 6.283); ctx.fill(); ctx.restore(); } });
        V.rays(ctx, sx, sy, T, 0.7 * gap, { n: 14, col: [255, 210, 150], seed: 21, a0: 1.6, a1: 2.6, len: 1400 });
        V.camLayer(ctx, cam, 0.4, () => swell(760, 50, T * 0.9, [28, 34, 52], { foam: 0.3, bot: [6, 8, 14] }));
        V.camLayer(ctx, cam, 1.0, () => { const ph = T * 0.9, yW = (x) => 900 - 60 * (0.5 + 0.5 * Math.sin(x * 0.0035 + ph)) - 10 * Math.sin(x * 0.015 - ph * 1.6);
          const bx = 900, by = yW(bx), ang = Math.atan2(yW(bx + 60) - yW(bx - 60), 120) * 0.8;
          ctx.save(); ctx.translate(bx, by); ctx.rotate(ang);
          boat(0, 0, 2.2, { mast: true, sail: false, fill: "#03040a", rim: C.mixc([150, 170, 200], [255, 200, 140], gap), rimA: 0.55 });
          // Worsley: de pie en la borda, una mano al mástil, la otra con el sextante hacia el sol
          V.figure(ctx, 60, -36, 250, { t: T, look: 0.7 * P(30, 32) + 0.3 * gap, coat: "long", build: 1.1, fill: "#02030a", rim: C.mixc([150, 170, 210], [255, 200, 140], gap), rimA: 0.85, light: 1, glow: 0.3 * gap, seed: 9.1 });
          const hx = 60 + 70, hy = -36 - 230; ctx.strokeStyle = "#02030a"; ctx.lineCap = "round"; ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(60 + 8, -36 - 205); ctx.lineTo(60 + 44, -36 - 232); ctx.lineTo(hx, hy); ctx.stroke();
          ctx.fillStyle = "#02030a"; ctx.beginPath(); ctx.moveTo(hx - 4, hy - 4); ctx.lineTo(hx + 26, hy - 22); ctx.arc(hx, hy, 34, -0.65, -0.05); ctx.closePath(); ctx.fill();
          ctx.restore();
          const gx = bx + Math.cos(ang) * 130 - Math.sin(ang) * -266, gy = by + Math.sin(ang) * 130 + Math.cos(ang) * -266; node(gx + 14, gy - 10, 4, [255, 220, 160], gap);
          swell(1000, 50, ph * 1.3 + 1.5, [6, 8, 14], { foam: 0.3, bot: [0, 0, 0] }); });
        snow(80, 0.4 * (1 - gap), 3.0, 121, cam);
        V.motes(ctx, T, { n: 50, alpha: 0.5 * gap, cam: cam, seed: 49 });
        V.grade(ctx, { warm: 0.6 * gap, sun: [sx, sy], floorA: 0.5, cool: 0.4 - 0.2 * gap });
        dip(1 - P(24.6, 25.3)); dip(P(39.2, 39.8));
      } else {
        // Georgia del Sur: tres hombres atados con una cuerda cruzan las montañas (36 horas)
        const dawn = P(39.8, 50), cam = { x: K([[39.8, -40], [53, 60]]), y: 0, z: K([[39.8, 1.0], [53, 1.08]]), fx: 960, fy: 866 };
        const hor = C.mixc([150, 120, 130], [250, 160, 96], dawn), hor2 = C.mixc([200, 180, 190], [255, 216, 160], dawn);
        V.sky(ctx, [[0, [10, 14, 30]], [0.5, C.mixc([40, 44, 70], [70, 64, 96], dawn)], [0.8, hor], [1, hor2]], 0, 760);
        const [sx, sy] = V.proj(cam, 0.05, 1400, C.lerp(780, 660, dawn)); V.sun(ctx, sx, sy, 26, 0.4 + 0.6 * dawn);
        V.rays(ctx, sx, sy, T, 0.4 * dawn, { n: 22, col: [255, 200, 140], seed: 23 });
        V.camLayer(ctx, cam, 0.15, () => { const yA = V.range(ctx, { base: 760, amp: 260, freq: 0.0017, seed: 53, col: C.mixc(hor, [90, 100, 130], 0.5), colB: C.mixc(hor, [50, 56, 80], 0.65), rim: hor2, rimA: 0.4, sunX: sx, detail: 0.12 });
          V.haze(ctx, 760, 80, hor, 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { const yR = (x) => 866 - 120 * Math.exp(-Math.pow((x - 900) / 520, 2)) + 8 * V.fbm(x * 0.01, 4, 3);
          ctx.save(); ctx.beginPath(); ctx.moveTo(-400, 1300); for (let x = -400; x <= 2400; x += 10) ctx.lineTo(x, yR(x)); ctx.lineTo(2400, 1300); ctx.closePath(); const g = ctx.createLinearGradient(0, 740, 0, 1000); g.addColorStop(0, C.rgba(C.mixc([170, 180, 205], hor2, 0.3), 1)); g.addColorStop(1, "rgba(8,10,18,1)"); ctx.fillStyle = g; ctx.fill();
          ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.5); ctx.lineWidth = 1.6; ctx.stroke(); ctx.restore();
          const adv = (T - 39.8) * 26, pos = [];
          for (let k = 0; k < 3; k++) { const x = 760 + adv - k * 96, y = yR(x); pos.push([x, y]); V.figure(ctx, x, y + 2, 200, { t: T, walk: adv / (200 / 180 * 22.3) + k * 1.4, lean: 0.12, hunch: 0.3, coat: "long", build: 1.12, fill: "#03040a", rim: hor2, rimA: 0.7, light: 1, glow: 0.2 * dawn, seed: k * 2.9 }); }
          ctx.save(); ctx.strokeStyle = "#03040a"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(pos[0][0] - 10, pos[0][1] - 110); ctx.quadraticCurveTo((pos[0][0] + pos[1][0]) / 2, pos[0][1] - 70, pos[1][0] + 6, pos[1][1] - 110);
          ctx.moveTo(pos[1][0] - 10, pos[1][1] - 110); ctx.quadraticCurveTo((pos[1][0] + pos[2][0]) / 2, pos[1][1] - 70, pos[2][0] + 6, pos[2][1] - 110); ctx.stroke(); ctx.restore(); });
        label("36 HORAS", 960, 360, 30, [255, 226, 190], PL(44.0, 44.8, 47.0, 47.6));
        label("MAYO DE 1916  ·  GEORGIA DEL SUR", 960, 360, 24, [214, 228, 255], PL(40.2, 41.0, 43.4, 44.0));
        V.motes(ctx, T, { n: 70, alpha: 0.5 * dawn, cam: cam, seed: 59 });
        V.grade(ctx, { warm: 0.7 * dawn, sun: [sx, sy], floorA: 0.55, cool: 0.2 });
        dip(1 - P(39.8, 40.5));
      }
"""

# ---------------------------------------------------------------- CH5 puede que venga hoy: la choza de botes volteados; el saco enrollado cada día; el Yelcho; "¿están todos bien?"
ST5 = """
      const cyc = (T > 9 && T < 22.4) ? ((T - 9) % 4.4) / 4.4 : 0, nightK = (T > 9 && T < 22.4) ? Math.pow(Math.sin(cyc * 3.14), 2) : 0;
      const ship = P(25.6, 33.0), dawn = P(36, 46), shot = T < 30.2 ? 0 : 1;
      const cam = shot === 0 ? { x: K([[-1, -20], [22, 10], [30.2, 40]]) + Math.sin(T * 0.3) * 2, y: 0, z: K([[-1, 1.0], [9, 1.08], [22, 1.12], [30.2, 1.0]]), fx: 960, fy: 866 }
                             : { x: K([[30.2, 0], [49.5, 40]]), y: 0, z: K([[30.2, 1.04], [49.5, 1.12]]), fx: 960, fy: 866 };
      const lit = Math.max(1 - nightK, dawn), hor = C.mixc(C.mixc([60, 66, 96], [210, 150, 120], lit), [250, 164, 100], dawn), hor2 = C.mixc(hor, [255, 220, 170], 0.5);
      V.sky(ctx, [[0, C.mixc([4, 6, 14], [16, 22, 42], lit)], [0.5, C.mixc([16, 20, 36], [56, 58, 86], lit)], [0.8, hor], [1, hor2]], 0, 830);
      D.stars(ctx, T, 0.7 * nightK, 61, 200, 620, 0.002);
      const [sx, sy] = V.proj(cam, 0.05, 1400, C.lerp(830, 720, Math.max(dawn, 0.4 * (1 - nightK)))); V.sun(ctx, sx, sy, 24, 0.25 + 0.4 * (1 - nightK) + 0.5 * dawn);
      V.rays(ctx, sx, sy, T, 0.35 * dawn, { n: 20, col: [255, 200, 140], seed: 31 });
      V.camLayer(ctx, cam, 0.3, () => { const ys = sea(832, C.mixc(hor, [24, 30, 50], 0.6), [6, 8, 14], { span: 80, n: 80, lineA: 0.2, rim: hor2, rimA: 0.3, seed: 15 });
        // hielo en el mar que viene y se va cada "día"
        const icyS = (T > 9 && T < 22.4) ? 0.5 + 0.5 * Math.sin(cyc * 6.283 * 1 + 1) : 0.2;
        for (let i = 0; i < 9; i++) { const a = C.clamp(icyS * 1.4 - hsh(i) * 0.5); if (a > 0.05) { ctx.save(); ctx.globalAlpha = a; floe(-100 + i * 260 + hsh(i) * 80, 842 + hsh(i + 2) * 10, 60 + hsh(i + 1) * 70, 5, 120 + i, C.mixc([140, 150, 180], hor2, 0.2), [30, 36, 56], hor2, 0.3); ctx.restore(); } }
        // el Yelcho en el horizonte (25.6–33)
        if (ship > 0.01) { ctx.save(); ctx.globalAlpha = ship; steamer(C.lerp(1640, 1180, ship), 836, 0.9, C.rgba(C.mixc(hor, [6, 8, 14], 0.85), 1), ship); ctx.restore(); } });
      V.camLayer(ctx, cam, 0.15, () => {});
      // acantilado detrás (izquierda) y la lengua de tierra
      V.camLayer(ctx, cam, 0.6, () => { ctx.save(); ctx.beginPath(); ctx.moveTo(-500, 900); for (let x = -500; x <= 640; x += 8) { const k = C.clamp((640 - x) / 1000); ctx.lineTo(x, 866 - 470 * Math.pow(k, 0.7) * (0.85 + 0.3 * V.fbm(x * 0.006, 63, 4)) - 14 * V.fbm(x * 0.04, 64, 2)); } ctx.lineTo(640, 900); ctx.closePath();
        ctx.fillStyle = C.rgba(C.mixc(hor, [12, 14, 22], 0.84), 1); ctx.fill(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.18); ctx.lineWidth = 1.4; ctx.stroke(); ctx.restore(); V.haze(ctx, 860, 40, hor, 0.25); });
      V.camLayer(ctx, cam, 1.0, () => { ctx.fillStyle = "#04060b"; ctx.beginPath(); ctx.moveTo(-400, 866); for (let x = -400; x <= 2400; x += 12) ctx.lineTo(x, 866 + 6 * V.fbm(x * 0.01, 8, 3) + (x > 1500 ? (x - 1500) * 0.06 : 0)); ctx.lineTo(2400, 1300); ctx.lineTo(-400, 1300); ctx.closePath(); ctx.fill();
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.4); ctx.lineWidth = 1.4; ctx.stroke(); ctx.restore();
        if (shot === 0) {
          // la choza: dos botes volteados sobre muros de piedra, con luz por dentro
          C.glow(ctx, 640, 830, 160, [255, 170, 90], 0.35 + 0.35 * nightK);
          ctx.fillStyle = "#03050a"; ctx.fillRect(500, 842, 280, 26);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([255, 176, 96], 0.35 + 0.4 * nightK); ctx.fillRect(560, 848, 22, 14); ctx.fillRect(690, 850, 16, 12); ctx.restore();
          boat(574, 844, 1.15, { inv: true, fill: "#03050a", rim: hor2, rimA: 0.55 }); boat(712, 846, 1.1, { inv: true, fill: "#03050a", rim: hor2, rimA: 0.55, flip: true });
          for (let i = 0; i < 10; i++) { const q = ((T * 0.12 + i / 10) % 1); C.glow(ctx, 660 + q * 120 + Math.sin(q * 5 + i) * 14, 790 - q * 220, 16 + q * 40, [70, 72, 84], 0.4 * (1 - q)); }
          // Wild y el saco que se enrolla cada día
          const roll = (T > 9 && T < 22.4) ? C.clamp((cyc - 0.15) / 0.35) : (T >= 22.4 ? 1 : 0);
          const L = 130 * (1 - roll), r = 12 + 14 * roll; ctx.fillStyle = "#04060c"; ctx.beginPath(); ctx.roundRect(1060, 866 - 22, L + r, 22, 10); ctx.fill(); ctx.beginPath(); ctx.arc(1060 + L + r * 0.5, 866 - r, r, 0, 6.283); ctx.fill();
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.5); ctx.lineWidth = 1.4; ctx.beginPath(); ctx.arc(1060 + L + r * 0.5, 866 - r, r, -2.6, -0.4); ctx.stroke(); ctx.restore();
          const up = P(23.4, 25.4);
          V.longShadow(ctx, 960, 866, 240, 0.4, -1);
          V.figure(ctx, 960, 866, 300, { t: T, hunch: 0.55 * (1 - up) * (roll < 1 && T > 9 ? 1 : 0.3), look: 0.2 * up + 0.2 * P(17.4, 18.4) * (1 - up), coat: "long", build: 1.15, fill: "#02030a", rim: hor2, rimA: 0.75, light: 1, glow: 0.2, seed: 5.5 });
          // los demás: se levantan y saludan al ver el barco (26–30)
          for (let k = 0; k < 4; k++) { const x = 1180 + k * 70; V.figure(ctx, x, 866, 190 - k * 8, { t: T, look: 0.4 * up, coat: k % 2 ? "jacket" : "long", build: 1.1, fill: "#03040a", rim: hor2, rimA: 0.5, light: 1, seed: 8 + k }); }
          for (let k = 0; k < 3; k++) { const x = 820 - k * 80; V.figure(ctx, x, 866, 180 - k * 6, { t: T, hunch: 0.4 * (1 - up), look: 0.3 * up, coat: "long", build: 1.12, fill: "#03040a", rim: hor2, rimA: 0.45, light: 1, seed: 13 + k }); }
        } else {
          // el bote del Yelcho llega a la orilla; Shackleton de pie; Wild en la orilla
          const come = P(30.2, 37.0), bx = C.lerp(1360, 1110, come);
          boat(bx, 872 + Math.sin(T * 1.4) * 2, 1.0, { fill: "#03040a", rim: hor2, rimA: 0.55, oars: come < 1 && T < 36.8, men: 3, flip: true });
          V.figure(ctx, bx - 30, 852 + Math.sin(T * 1.4) * 2, 210, { t: T, flip: true, look: 0.1, coat: "long", build: 1.12, fill: "#02030a", rim: hor2, rimA: 0.75, light: 1, glow: 0.3 * dawn, seed: 3.3 });
          V.figure(ctx, 860, 866, 290, { t: T, look: 0.05, coat: "long", build: 1.15, fill: "#02030a", rim: hor2, rimA: 0.75, light: 1, glow: 0.25 + 0.3 * dawn, seed: 5.5 });
          for (let k = 0; k < 5; k++) V.figure(ctx, 560 + k * 56, 866, 180 - (k % 2) * 10, { t: T, look: 0.1, coat: k % 2 ? "jacket" : "long", build: 1.1, fill: "#03040a", rim: hor2, rimA: 0.5, light: 1, seed: 20 + k });
          // el saco enrollado, en primer plano, con luz
          const bg = P(39, 42); C.glow(ctx, 700, 852, 70, [255, 200, 140], 0.4 * bg); ctx.fillStyle = "#04060c"; ctx.beginPath(); ctx.arc(700, 852, 16, 0, 6.283); ctx.fill(); ctx.fillRect(700, 836, 40, 32);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 210, 150], 0.3 + 0.5 * bg); ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(700, 852, 16, -2.6, 0.4); ctx.stroke(); ctx.restore();
          label("«¿ESTÁN TODOS BIEN?»", 960, 360, 26, [255, 226, 190], PL(33.0, 33.6, 35.6, 36.2));
          label("«TODOS ESTAMOS BIEN, JEFE»", 960, 360, 26, [255, 226, 190], PL(36.4, 37.0, 38.8, 39.4)); } });
      label("30 DE AGOSTO DE 1916  ·  YELCHO", 960, 360, 24, [214, 228, 255], PL(23.4, 24.2, 29.4, 30.0));
      snow(60, 0.4 * (1 - dawn), 1.2, 131, cam);
      V.motes(ctx, T, { n: 60, alpha: 0.45 * dawn, cam: cam, seed: 69 });
      V.grade(ctx, { warm: 0.65 * Math.max(dawn, 0.4 * lit), sun: [sx, sy], floorA: 0.55, cool: 0.25 + 0.2 * nightK });
      dateTag("ABRIL – AGOSTO DE 1916  ·  ISLA ELEFANTE", PL(0.2, 1.0, 7.0, 7.8));
      dip(PL(29.6, 30.2, 30.2, 30.9));
"""

# ---------------------------------------------------------------- CH6 cierre: el mapa con las cinco ideas; el pecio a 3,008 m (2022); la gente en la orilla al amanecer
ST6 = """
      const shot = T < 14.9 ? 0 : (T < 32.2 ? 1 : 2);
      if (shot === 0) {
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [14.9, 1.06]]), fx: 960, fy: 560 };
        V.sky(ctx, [[0, [4, 6, 14]], [0.6, [14, 20, 38]], [1, [40, 44, 66]]], 0, 1080);
        D.stars(ctx, T, 0.7, 71, 260, 1000, 0.001);
        V.camLayer(ctx, cam, 1.0, () => { map(560, 330, 800, 470, PL(-1, 0, 14, 14.9), 1, { nodes: [["beset", P(0.2, 0.8)], ["sank", P(2.6, 3.2)], ["pat", P(4.8, 5.4)], ["ele", P(7.4, 8.0)], ["sg", P(10.8, 11.4)]] });
          const words = [["CAMBIA LA META", "beset", 0.2, 30, 0], ["CARGA LO QUE IMPORTA", "sank", 2.6, 30, 0], ["ESPERA, PERO LISTO", "pat", 4.8, -26, 0], ["EL SIGUIENTE RAYO DE SOL", "ele", 7.4, -50, 0], ["HOY PUEDE SER EL DÍA", "sg", 10.8, 30, 0]];
          words.forEach(([w, k, t0, dy]) => { const [x, y] = [560 + MAPPTS[k][0] * 800, 330 + MAPPTS[k][1] * 470]; label(w, Math.min(1300, Math.max(620, x)), y + dy, 15, [255, 222, 176], PL(t0, t0 + 0.6, 14, 14.9)); }); });
        V.grade(ctx, { warm: 0, floorA: 0.4, cool: 0.2 });
        dip(P(14.3, 14.9));
      } else if (shot === 1) {
        // el fondo del mar de Weddell: el pecio; la luz del robot lo recorre
        const cam = { x: K([[14.9, -40], [32.2, 40]]), y: K([[14.9, -20], [29, 0], [32.2, -120]]), z: K([[14.9, 1.0], [26, 1.12], [32.2, 1.2]]), fx: 960, fy: 820 }, rise = P(28.6, 32.2);
        V.sky(ctx, [[0, C.mixc([2, 6, 14], [10, 30, 50], rise)], [0.5, [4, 12, 24]], [1, [1, 3, 8]]], 0, 1080);
        V.camLayer(ctx, cam, 1.0, () => { ctx.fillStyle = "#03070c"; ctx.beginPath(); ctx.moveTo(-400, 850); for (let x = -400; x <= 2400; x += 14) ctx.lineTo(x, 846 + 10 * V.fbm(x * 0.006, 12, 3)); ctx.lineTo(2400, 1300); ctx.lineTo(-400, 1300); ctx.closePath(); ctx.fill();
          const sweep = K([[15, 760], [20, 1180], [24, 980], [28, 1000]]), on = PL(15.4, 16.4, 30, 31.4);
          // cono de luz del robot (desde arriba a la izquierda)
          if (on > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createRadialGradient(sweep, 760, 0, sweep, 760, 420); g.addColorStop(0, `rgba(170,220,255,${0.35 * on})`); g.addColorStop(1, "rgba(170,220,255,0)");
            ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(400, 300); ctx.lineTo(sweep - 260, 900); ctx.lineTo(sweep + 260, 900); ctx.closePath(); ctx.fill(); ctx.restore(); node(400, 300, 4, [190, 230, 255], on); }
          const rv = (x) => Math.exp(-Math.pow((x - sweep) / 260, 2)) * on;
          shipE(960, 820, 1.25, { tilt: 0.03, brk: 0.85, fill: "#050a12", rim: [150, 200, 240], rimA: 0.15 + 0.6 * rv(1100), light: -1 });
          label("ENDURANCE", 960 + 140 * 1.25, 820 - 12, 13, [220, 200, 140], 0.9 * rv(1140)); });
        label("2022  ·  3.008 METROS", 960, 360, 26, [190, 220, 255], PL(16.0, 16.8, 22.6, 23.4));
        V.motes(ctx, T, { n: 140, alpha: 0.6, cam: cam, seed: 79, col: [180, 210, 240] });
        // luz que sube desde el pecio (29–32)
        for (let i = 0; i < 12; i++) { const q = C.clamp((T - 28.8 - i * 0.12) / 3.0); if (q > 0 && q < 1) node(960 + (hsh(i) - 0.5) * 300, 760 - q * 600, 3, [255, 220, 170], 1 - q); }
        V.grade(ctx, { warm: 0, floorA: 0.6, cool: 0.5 });
        dip(1 - P(14.9, 15.6)); dip(P(31.4, 32.2));
      } else {
        // la gente en la orilla al amanecer: veintiocho siluetas
        const dawn = P(32.2, 38), cam = { x: K([[32.2, -20], [43, 20]]), y: 0, z: K([[32.2, 1.06], [43, 1.0]]), fx: 960, fy: 866 };
        const hor = [250, 164, 100], hor2 = [255, 220, 170];
        V.sky(ctx, [[0, [14, 20, 40]], [0.5, [70, 64, 96]], [0.8, hor], [1, hor2]], 0, 840);
        const [sx, sy] = V.proj(cam, 0.05, 960, C.lerp(850, 700, dawn)); V.sun(ctx, sx, sy, 32, 1);
        V.rays(ctx, sx, sy, T, 0.55, { n: 26, col: [255, 204, 146], seed: 41 });
        V.camLayer(ctx, cam, 0.3, () => { sea(836, C.mixc(hor, [30, 34, 56], 0.5), [6, 8, 14], { span: 90, n: 100, lineA: 0.3, rim: hor2, rimA: 0.4, seed: 22 }); });
        V.camLayer(ctx, cam, 1.0, () => { ice(866, { col: C.mixc([70, 76, 100], hor2, 0.25), colB: [6, 8, 14], n: 50, lit: hor2, litA: 0.25, seed: 91, rim: hor2, rimA: 0.55 });
          for (let i = 0; i < 28; i++) { const x = 500 + i * 34 + (hsh(i) - 0.5) * 10, h = 150 + hsh(i + 3) * 40, far = i % 2;
            V.figure(ctx, x, 866 - far * 6, h - far * 14, { t: T, flip: i > 13, coat: i % 3 ? "long" : "jacket", build: 1.05 + hsh(i) * 0.15, fill: far ? "#0a0b12" : "#03040a", rim: hor2, rimA: 0.6, light: i > 13 ? -1 : 1, glow: 0.15, seed: i * 1.3 }); } });
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 89 });
        V.grade(ctx, { warm: 0.75, sun: [sx, sy], floorA: 0.55, cool: 0.12 });
        // aviso educativo en pantalla (P4), cuando ya terminó la voz
        const av = PL(38.2, 38.9, 41.0, 41.5);
        if (av > 0.01) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const bd = ctx.createLinearGradient(0, 800, 0, 920); bd.addColorStop(0, "rgba(0,0,0,0)"); bd.addColorStop(0.5, `rgba(0,0,0,${0.6 * av})`); bd.addColorStop(1, "rgba(0,0,0,0)"); ctx.fillStyle = bd; ctx.fillRect(0, 800, W, 120); ctx.font = "400 26px Inter, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.shadowColor = "rgba(0,0,0,0.95)"; ctx.shadowBlur = 12;
          ctx.fillStyle = C.rgba([255, 255, 255], 0.7 * av); ctx.fillText("Contenido educativo. No sustituye la orientación de un profesional.", 960, 860); ctx.restore(); }
        dip(1 - P(32.2, 32.9));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("1915: el barco que<br>se tragó el hielo", 1.0, 8.6, "font-size:96px", "kick", "QUIET MIND")],
    1: [("I · El hielo se cierra", 0.0, 7.0, "font-size:84px; color:#e3ecff", None, None),
        ("Cuando el plan se hunde,<br>cambia la meta.", 41.8, None, "font-size:88px; color:#fff0d8", None, None)],
    2: [("II · Menos de un kilo", 0.0, 7.0, "font-size:84px; color:#e3ecff", None, None),
        ("Lo que te mantiene vivo<br>casi nunca es lo que brilla.", 40.0, None, "font-size:82px; color:#fff0d8", None, None)],
    3: [("III · El Campamento Paciencia", 0.0, 7.0, "font-size:80px; color:#e3ecff", None, None),
        ("La paciencia no es quedarte quieto.<br>Es estar listo.", 41.8, None, "font-size:78px; color:#fff0d8", None, None)],
    4: [("IV · Un rayo de sol", 0.0, 7.0, "font-size:84px; color:#e3ecff", None, None),
        ("No necesitas ver todo el camino.<br>Solo el siguiente rayo de sol.", 47.2, None, "font-size:78px; color:#fff0d8", None, None)],
    5: [("V · Puede que venga hoy", 0.0, 7.0, "font-size:84px; color:#e3ecff", None, None),
        ("Prepárate como si<br>hoy fuera el día.", 45.8, None, "font-size:92px; color:#fff0d8", None, None)],
    6: [("Puedes perder el barco.", 32.8, 34.6, "font-size:92px; color:#fff1de", None, None),
        ("Lo que no puedes perder<br>es a tu gente.", 34.8, None, "font-size:92px; color:#fff1de", "kick", "QUIET MIND")],
}
END_T = 38.0   # en el cierre, los títulos se van antes del aviso educativo

n = len(_CH)
for i, ch in enumerate(_CH):
    start = 0.0 if i == 0 else round(ch['start'] - LEAD, 3)
    end = TOTAL_S if i == n - 1 else round(_CH[i + 1]['start'] - LEAD + 1.0, 3)
    dur = round(end - start, 3)
    off = round(ch['start'] - start, 3)
    cid = f"c{i}"
    stage = PRE.replace("__OFF__", str(off)) + STAGES[i]
    markup, js = "", f'    gsap.set("#{cid}-wrap .hbt", {{ opacity: 0 }});\n'
    for j, (txt, a, b, sty, kk, ktxt) in enumerate(TITLES[i]):
        markup += f'    <div id="{cid}-t{j}" class="title hbt" style="top:110px; {sty}">{txt}</div>\n'
        js += f'    tl.fromTo("#{cid}-t{j}", {{ {TT}, {a + off:.2f});\n'
        if b is not None: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.5 }}, {b + off:.2f});\n'
        else: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {max(a + off + 3.0, dur - 1.4):.2f});\n' if i < n - 1 else f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {END_T + off:.2f});\n'
        if kk:
            markup += f'    <div id="{cid}-k{j}" class="kick hbt" style="top:62px;">{ktxt}</div>\n'
            js += f'    tl.fromTo("#{cid}-k{j}", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "none" }}, {a + off + 0.6:.2f});\n'
            if b is not None: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {b + off:.2f});\n'
            elif i == n - 1: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {END_T + off:.2f});\n'
    if i == n - 1:
        js += f'    tl.to(S("#{cid}-wrap"), {{ opacity: 0, duration: 1.2, ease: "none" }}, {dur - 1.4:.2f});\n'
    S.append((cid, start, dur, 0.0 if i == 0 else 1.0, markup, stage, js))

# align.py partió mal el inicio de los cap. II y IV y pierde el "¿" del cap. V; aquí se corrige (por tiempo de inicio).
_fixT = {
    95.17: "Octubre de 1915.",
    98.22: "Con el barco perdido,",
    99.65: "la tripulación del Endurance tenía que caminar sobre el hielo,",
    103.26: "arrastrando los botes.",
    189.16: "Abril de 1916.",
    192.46: "Después de una semana en el mar, los hombres del Endurance llegaron a la isla Elefante.",
}
_fix = {"están todos bien?": "¿están todos bien?"}
CUES = [(a, b, _fixT.get(round(a, 2), _fix.get(t, t))) for a, b, t in _T['cues']]
