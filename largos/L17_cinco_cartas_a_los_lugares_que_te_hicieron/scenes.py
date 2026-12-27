# L17 · "Cinco cartas a los lugares que te hicieron" · plantilla P5 (cinco cartas) · estética v2, 30 fps
# Mundo: papel, tinta y una ventana que cambia de luz en cada carta (antes del alba, mañana rosa, alba fría, noche de
# invierno, atardecer, mañana de hoy). Cada carta abre en el escritorio ("Querida casa:") y luego visita su lugar:
# la casa donde creciste, el camino de todos los días, el primer cuarto, la banca del parque, el lugar de hoy.
# Personaje y objeto clave dentro de x 460–1460, y 300–880. Ficción original: sin fuentes.
import json as _json
_T = _json.load(open('/home/claude/vL17/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, V = window.V2, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const PL = (a, b, c, d) => P(a, b) * (1 - P(c, d));
      const K = (k) => D.keys(k, T);
      const hsh = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
      const AMB = [255, 176, 90], AMB2 = [255, 222, 170], INK = [38, 24, 16], PAPER = [214, 190, 150];
      const glowLine = (pts, w, col, a, upto) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round";
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); };
      const inkLine = (pts, w, col, a, upto) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.strokeStyle = C.rgba(col, a); ctx.lineWidth = w; ctx.beginPath();
        for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); ctx.restore(); };
      const label = (txt, x, y, size, col, a, garamond) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; if (!garamond) ctx.letterSpacing = "0.22em"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${Math.min(1, a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
      const fig = (x, y, h, o) => V.figure(ctx, x, y, h, Object.assign({ t: T }, o));
      const figA = (a, x, y, h, o) => { if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; fig(x, y, h, o); ctx.restore(); };
      const wk = (x, x0, h) => (x - x0) / (h / 180 * 22.3);
      // ---- suelo con borde orgánico. Devuelve yAt
      const field = (y0, colTop, colBot, o) => { o = o || {}; const yAt = (x) => y0 + (o.amp ?? 4) * V.fbm(x * 0.004, o.seed || 5, 3);
        ctx.save(); ctx.beginPath(); ctx.moveTo(-900, H + 700); for (let x = -900; x <= W + (o.x1 || 900); x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(W + (o.x1 || 900), H + 700); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0, 0, y0 + (o.depth || 260)); g.addColorStop(0, C.rgba(colTop, 1)); g.addColorStop(1, C.rgba(colBot, 1)); ctx.fillStyle = g; ctx.fill();
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 1.6; ctx.beginPath(); for (let x = -900; x <= W + (o.x1 || 900); x += 10) x === -900 ? ctx.moveTo(x, yAt(x)) : ctx.lineTo(x, yAt(x)); ctx.stroke(); }
        ctx.restore(); return yAt; };
      // ---- íconos en tinta (unidades −1..1): 0 casa, 1 camino, 2 cuarto, 3 banca, 4 ventana con sol
      const ICONS = [
        [[[-0.8, 0.8], [-0.8, -0.1], [0, -0.8], [0.8, -0.1], [0.8, 0.8], [-0.8, 0.8]], [[-0.45, 0.8], [-0.45, 0.25], [-0.15, 0.25], [-0.15, 0.8]], [[0.25, 0.0], [0.55, 0.0], [0.55, 0.3], [0.25, 0.3], [0.25, 0.0]], [[0.45, -0.45], [0.45, -0.8], [0.62, -0.8], [0.62, -0.3]]],
        [[[-1, -0.55], [1, -0.55]], [[-0.95, 0.85], [-0.08, -0.55]], [[0.95, 0.85], [0.08, -0.55]], [[0, 0.75], [0, 0.5]], [[0, 0.28], [0, 0.1]], [[0, -0.08], [0, -0.22]], [[0.5, -0.55], [0.5, -0.95], [0.35, -0.95]]],
        [[[-0.35, -0.75], [0.35, -0.75], [0.35, -0.1], [-0.35, -0.1], [-0.35, -0.75]], [[0, -0.75], [0, -0.1]], [[-0.35, -0.42], [0.35, -0.42]], [[-1, 0.65], [1, 0.65]], [[-0.85, 0.65], [-0.85, 0.42], [0.1, 0.42], [0.1, 0.65]], [[0.6, 0.65], [0.6, 0.12]], [[0.45, 0.12], [0.75, 0.12], [0.68, -0.12], [0.52, -0.12], [0.45, 0.12]]],
        [[[-0.9, 0.15], [0.9, 0.15]], [[-0.9, -0.2], [0.9, -0.2]], [[-0.9, -0.45], [0.9, -0.45]], [[-0.7, 0.15], [-0.78, 0.7]], [[0.7, 0.15], [0.78, 0.7]], [[-0.7, -0.55], [-0.7, 0.15]], [[0.7, -0.55], [0.7, 0.15]]],
        [[[-0.7, -0.7], [0.7, -0.7], [0.7, 0.7], [-0.7, 0.7], [-0.7, -0.7]], [[0, -0.7], [0, 0.7]], [[-0.7, 0], [0.7, 0]], Array.from({ length: 17 }, (_, k) => [0.35 + 0.2 * Math.cos(k / 16 * 6.283), -0.35 + 0.2 * Math.sin(k / 16 * 6.283)])]];
      const icon = (k, x, y, s, a, upto, o) => { o = o || {}; if (a <= 0.01) return; const segs = ICONS[k], n = segs.length; upto = upto ?? 1;
        segs.forEach((sg, i) => { const u = C.clamp(upto * n - i); if (u <= 0) return; const pts = sg.map(([px, py]) => [x + px * s, y + py * s]);
          const dense = []; for (let j = 0; j < pts.length - 1; j++) for (let q = 0; q < 8; q++) dense.push([C.lerp(pts[j][0], pts[j + 1][0], q / 8) + Math.sin((j * 8 + q) * 1.7 + i) * 0.8, C.lerp(pts[j][1], pts[j + 1][1], q / 8) + Math.cos((j * 8 + q) * 1.3 + i) * 0.8]);
          dense.push(pts[pts.length - 1]); (o.glow ? glowLine : inkLine)(dense, o.w || 3, o.col || INK, a, u); }); };
      // ---- carta: papel con el saludo (wr = cuánto se ha escrito) y renglones (ln)
      const letter = (x, y, w, h, txt, wr, ln, o) => { o = o || {}; ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot ?? -0.025);
        ctx.fillStyle = "rgba(0,0,0,0.45)"; ctx.beginPath(); ctx.roundRect(-w / 2 + 10, -h / 2 + 14, w, h, 4); ctx.fill();
        const lc = o.light || [255, 214, 160], g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2);
        g.addColorStop(0, C.rgba(C.mixc(PAPER, lc, 0.25), 1)); g.addColorStop(1, C.rgba(C.mixc(PAPER, [60, 44, 34], 0.35), 1)); ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 4); ctx.fill();
        ctx.strokeStyle = "rgba(120,90,60,0.25)"; ctx.lineWidth = 1; for (let i = 0; i < 7; i++) { const yy = -h / 2 + 96 + i * 30; if (yy > h / 2 - 20) break; ctx.beginPath(); ctx.moveTo(-w / 2 + 30, yy); ctx.lineTo(w / 2 - 30, yy); ctx.stroke(); }
        let px = -w / 2 + 40, py = -h / 2 + 62;
        if (txt) { ctx.font = `italic 400 ${o.size || 50}px "EB Garamond", serif`; ctx.textBaseline = "alphabetic"; const tw = ctx.measureText(txt).width;
          ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 + 30, -h / 2, 10 + tw * C.clamp(wr), 90); ctx.clip(); ctx.fillStyle = C.rgba(INK, 0.92); ctx.fillText(txt, -w / 2 + 40, -h / 2 + 66); ctx.restore();
          px = -w / 2 + 40 + tw * C.clamp(wr); py = -h / 2 + 60; }
        const NL = o.nl || 5; for (let i = 0; i < NL; i++) { const u = C.clamp(ln * NL - i); if (u <= 0) break; const yy = -h / 2 + 92 + i * 30, xe = (i === NL - 1 ? 0.55 : 0.92 - 0.06 * hsh(i + 3));
          const pts = []; for (let q = 0; q <= 60; q++) { const xx = -w / 2 + 40 + (w - 80) * xe * q / 60; pts.push([xx, yy + Math.sin(xx * 0.19 + i * 2) * 2.2 + Math.sin(xx * 0.05 + i) * 1.4]); }
          ctx.save(); ctx.lineCap = "round"; ctx.strokeStyle = C.rgba(INK, 0.75); ctx.lineWidth = 2.2; const m = Math.round(u * 60);
          for (let q = 0; q < m; q++) { if (hsh(i * 97 + q) < 0.12) continue; ctx.beginPath(); ctx.moveTo(pts[q][0], pts[q][1]); ctx.lineTo(pts[q + 1][0], pts[q + 1][1]); ctx.stroke(); } ctx.restore();
          if (u < 1) { px = pts[m][0]; py = pts[m][1]; } }
        if (o.icon != null) icon(o.icon, o.ix || 0, o.iy || 30, o.is || 70, o.ia ?? 1, o.iu ?? 1, { w: 2.6 });
        if (o.icons) o.icons.forEach(([k, ix, iy, is, iu]) => icon(k, ix, iy, is, 0.9, iu, { w: 2.6 }));
        if (o.pen) { const qx = o.penX ?? px, qy = o.penY ?? py; ctx.strokeStyle = "#0b0705"; ctx.lineCap = "round"; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(qx + 4, qy - 6); ctx.lineTo(qx + 110, qy - 170); ctx.stroke();
          ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(AMB2, 0.35); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(qx + 12, qy - 16); ctx.lineTo(qx + 112, qy - 172); ctx.stroke(); }
        ctx.restore(); };
      // ---- sobre cerrado (centro x, y)
      const envelope = (x, y, w, a, lit, k) => { if (a <= 0.01) return; const h = w * 0.62; ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate((hsh(k + 1) - 0.5) * 0.1);
        ctx.fillStyle = "rgba(0,0,0,0.4)"; ctx.fillRect(-w / 2 + 6, -h / 2 + 8, w, h);
        ctx.fillStyle = C.rgba(C.mixc([150, 128, 98], [236, 206, 160], lit), 1); ctx.fillRect(-w / 2, -h / 2, w, h);
        ctx.strokeStyle = "rgba(70,50,30,0.6)"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(0, h * 0.08); ctx.lineTo(w / 2, -h / 2); ctx.moveTo(-w / 2, h / 2); ctx.lineTo(-w * 0.12, -h * 0.02); ctx.moveTo(w / 2, h / 2); ctx.lineTo(w * 0.12, -h * 0.02); ctx.stroke();
        ctx.restore(); if (k != null) icon(k, x, y + h * 0.2, w * 0.17, a, 1, { w: 2.2, col: [70, 46, 28] }); if (lit > 0.01) C.glow(ctx, x, y, w * 0.9, AMB, 0.35 * lit * a); };
      // ---- escritorio junto a la ventana (sky = paradas del cielo de la ventana)
      const desk = (cam, sky, o) => { o = o || {}; ctx.fillStyle = "#070504"; ctx.fillRect(0, 0, W, H);
        V.camLayer(ctx, cam, 1.0, () => {
          const wg = ctx.createRadialGradient(960, 420, 0, 960, 420, 1100); wg.addColorStop(0, C.rgba(C.mixc([22, 16, 12], o.wl || [120, 100, 120], 0.25), 1)); wg.addColorStop(1, "#050403"); ctx.fillStyle = wg; ctx.fillRect(-300, -300, W + 600, H + 600);
          const x0 = 690, y0 = 130, ww = 540, hh = 450;
          ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, ww, hh); ctx.clip(); const g = ctx.createLinearGradient(0, y0, 0, y0 + hh); sky.forEach(([p, c]) => g.addColorStop(p, C.rgba(c, 1))); ctx.fillStyle = g; ctx.fillRect(x0, y0, ww, hh);
          if (o.stars) D.stars(ctx, T, o.stars, 7, y0 + 10, y0 + 260, 0.002);
          if (o.sun) { V.sun(ctx, o.sun[0], o.sun[1], 16, o.sun[2]); }
          V.treeline(ctx, { base: y0 + hh + 4, col: o.roof || [10, 9, 14], h: 70, seed: o.seed || 3, win: o.win ?? 0.5 });
          if (o.snow) { const r = C.rng(5); for (let i = 0; i < 60; i++) { const sx = x0 + r() * ww, sy = y0 + ((r() * hh + T * 30 * (0.5 + r())) % hh); ctx.fillStyle = `rgba(230,236,250,${0.5 * o.snow})`; ctx.beginPath(); ctx.arc(sx + Math.sin(T + i) * 6, sy, 1.5 + r() * 1.5, 0, 6.283); ctx.fill(); } }
          if (o.frost) { const fg = ctx.createRadialGradient(960, y0 + hh / 2, 120, 960, y0 + hh / 2, 380); fg.addColorStop(0, "rgba(200,220,250,0)"); fg.addColorStop(1, `rgba(200,220,250,${0.45 * o.frost})`); ctx.fillStyle = fg; ctx.fillRect(x0, y0, ww, hh); }
          ctx.restore();
          ctx.fillStyle = "#0d0907"; ctx.fillRect(x0 - 26, y0 - 26, ww + 52, 26); ctx.fillRect(x0 - 26, y0 + hh, ww + 52, 30); ctx.fillRect(x0 - 26, y0, 26, hh); ctx.fillRect(x0 + ww, y0, 26, hh); ctx.fillRect(x0 + ww / 2 - 7, y0, 14, hh); ctx.fillRect(x0, y0 + hh * 0.48, ww, 12);
          // luz de la ventana sobre la mesa
          const lc = o.lc || sky[sky.length - 1][1]; ctx.save(); ctx.globalCompositeOperation = "lighter"; const lg = ctx.createLinearGradient(0, 640, 0, 900); lg.addColorStop(0, C.rgba(lc, 0.16 * (o.spill ?? 1))); lg.addColorStop(1, C.rgba(lc, 0));
          ctx.fillStyle = lg; ctx.beginPath(); ctx.moveTo(x0 - 20, 650); ctx.lineTo(x0 + ww + 20, 650); ctx.lineTo(x0 + ww + 240, 960); ctx.lineTo(x0 - 240, 960); ctx.closePath(); ctx.fill(); ctx.restore();
          // mesa
          const tg = ctx.createLinearGradient(0, 640, 0, 1080); tg.addColorStop(0, "#21150d"); tg.addColorStop(1, "#060403"); ctx.fillStyle = tg; ctx.fillRect(-300, 640, W + 600, 700);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(C.mixc(lc, AMB2, 0.5), 0.3); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-300, 641); ctx.lineTo(W + 300, 641); ctx.stroke(); ctx.restore();
          const la = o.lamp ?? 0.6; if (la > 0.01) { C.glow(ctx, 420, 700, 520, AMB, 0.4 * la); ctx.fillStyle = "#0a0705"; ctx.beginPath(); ctx.moveTo(360, 640); ctx.lineTo(480, 640); ctx.lineTo(450, 560); ctx.lineTo(390, 560); ctx.closePath(); ctx.fill(); ctx.fillRect(415, 640, 10, 30); C.glow(ctx, 420, 650, 90, AMB2, 0.5 * la); }
          if (o.draw) o.draw(); });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: o.seed || 3, col: [255, 214, 170] }); };
      // ---- casa (pie al centro en x, yb). o.win = [ventana abajo, ventana arriba, puerta]
      const house = (x, yb, w, h, o) => { o = o || {}; const fill = o.fill || "#08070a", wn = o.win || [0, 0, 0], wc = o.wc || AMB;
        ctx.save(); ctx.fillStyle = fill; ctx.fillRect(x - w / 2, yb - h, w, h); ctx.beginPath(); ctx.moveTo(x - w / 2 - 22, yb - h + 2); ctx.lineTo(x, yb - h - h * 0.55); ctx.lineTo(x + w / 2 + 22, yb - h + 2); ctx.closePath(); ctx.fill();
        ctx.fillRect(x + w * 0.22, yb - h - h * 0.5, w * 0.1, h * 0.36);
        if ((o.paintA || 0) > 0.01) { ctx.fillStyle = C.rgba(o.paint, o.paintA); ctx.fillRect(x - w / 2, yb - h, w, h); }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x - w / 2 - 22, yb - h + 2); ctx.lineTo(x, yb - h - h * 0.55); ctx.lineTo(x + w / 2 + 22, yb - h + 2); ctx.moveTo(x + w / 2, yb - h); ctx.lineTo(x + w / 2, yb); ctx.stroke(); ctx.globalCompositeOperation = "source-over"; }
        const win = (wx, wy, ww, wh, a, cur) => { ctx.fillStyle = C.rgba(C.mixc([14, 12, 16], wc, a), 1); ctx.fillRect(wx - ww / 2, wy - wh / 2, ww, wh);
          if ((cur || 0) > 0.01) { ctx.fillStyle = C.rgba([250, 236, 220], 0.55 * cur); for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(wx + sd * ww / 2, wy - wh / 2); ctx.quadraticCurveTo(wx + sd * ww * 0.15, wy, wx + sd * ww * 0.32, wy + wh / 2); ctx.lineTo(wx + sd * ww / 2, wy + wh / 2); ctx.closePath(); ctx.fill(); }
            ctx.fillStyle = C.rgba([180, 120, 150], 0.5 * cur); for (let k = 0; k < 10; k++) { ctx.beginPath(); ctx.arc(wx + (k % 2 ? 1 : -1) * ww * (0.36 + 0.04 * (k % 3)), wy - wh * 0.4 + k * wh * 0.085, 2.4, 0, 6.283); ctx.fill(); } }
          ctx.fillStyle = fill; ctx.fillRect(wx - 2, wy - wh / 2, 4, wh); ctx.fillRect(wx - ww / 2, wy - 2, ww, 4); if (a > 0.01) C.glow(ctx, wx, wy, ww * 1.5, wc, 0.35 * a); };
        win(x - w * 0.24, yb - h * 0.55, w * 0.22, h * 0.3, wn[0]); win(x, yb - h - h * 0.2, w * 0.16, h * 0.2, wn[1], o.curtain);
        const dw = w * 0.15, dh = h * 0.45, dx = x + w * 0.16; ctx.fillStyle = C.rgba(C.mixc([16, 12, 12], o.door || [16, 12, 12], 1), 1); ctx.fillRect(dx - dw / 2, yb - dh, dw, dh);
        if (wn[2] > 0.01) { ctx.fillStyle = C.rgba(wc, wn[2]); ctx.fillRect(dx - dw / 2 + 4, yb - dh + 4, dw - 8, dh - 4); C.glow(ctx, dx, yb - dh / 2, dw * 2, wc, 0.4 * wn[2]); }
        if ((o.doorA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || AMB2, o.doorA); ctx.lineWidth = 2.5; ctx.strokeRect(dx - dw / 2, yb - dh, dw, dh); }
        ctx.restore(); if ((o.smoke || 0) > 0.01) smoke(x + w * 0.27, yb - h - h * 0.5, o.smoke); };
      const smoke = (x, y, a) => { const r = C.rng(9); for (let i = 0; i < 9; i++) { const q = ((T * 0.18 + i / 9) % 1); C.glow(ctx, x + q * 60 + Math.sin(T + i) * 8, y - q * 170, 14 + q * 40, [200, 196, 200], a * 0.35 * Math.sin(q * 3.14)); } };
      // ---- farol (pie en x, yb)
      const lamp = (x, yb, h, lit, o) => { o = o || {}; ctx.save(); ctx.fillStyle = o.fill || "#060508"; ctx.fillRect(x - 4, yb - h, 8, h); ctx.fillRect(x - 12, yb - 10, 24, 10);
        ctx.strokeStyle = o.fill || "#060508"; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x, yb - h); ctx.quadraticCurveTo(x, yb - h - 30, x + 30, yb - h - 30); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(x + 18, yb - h - 30); ctx.lineTo(x + 42, yb - h - 30); ctx.lineTo(x + 38, yb - h - 14); ctx.lineTo(x + 22, yb - h - 14); ctx.closePath(); ctx.fill(); ctx.restore();
        if (lit > 0.01) { const lx = x + 30, ly = yb - h - 12; C.glow(ctx, lx, ly, 90, AMB, 0.6 * lit); C.glow(ctx, lx, ly, 26, [255, 240, 210], 0.9 * lit);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createLinearGradient(0, ly, 0, yb); g.addColorStop(0, C.rgba(AMB, 0.16 * lit)); g.addColorStop(1, C.rgba(AMB, 0.02 * lit)); ctx.fillStyle = g;
          ctx.beginPath(); ctx.moveTo(lx - 14, ly); ctx.lineTo(lx + 14, ly); ctx.lineTo(lx + 150, yb); ctx.lineTo(lx - 150, yb); ctx.closePath(); ctx.fill();
          const pg = ctx.createRadialGradient(lx, yb, 0, lx, yb, 190); pg.addColorStop(0, C.rgba(AMB, 0.18 * lit)); pg.addColorStop(1, C.rgba(AMB, 0)); ctx.fillStyle = pg; ctx.fillRect(lx - 200, yb - 40, 400, 80); ctx.restore(); } };
      // ---- banca de lado (pie delantero en x, yb), asiento a 0.25·h del personaje
      const bench = (x, yb, s, o) => { o = o || {}; const sy = yb - 75 * s, ox = 46 * s, oy = -16 * s; ctx.save();
        // el otro extremo, más atrás, y las tablas que los unen (se lee como banca larga)
        ctx.fillStyle = "#0f0e13"; ctx.strokeStyle = "#0f0e13"; ctx.lineCap = "round"; ctx.lineWidth = 6 * s; ctx.beginPath(); ctx.moveTo(x - 4 * s + ox, sy + oy); ctx.lineTo(x - 1 * s + ox, yb + oy); ctx.moveTo(x - 52 * s + ox, sy + oy); ctx.lineTo(x - 56 * s + ox, yb + oy); ctx.moveTo(x - 57 * s + ox, sy + oy); ctx.lineTo(x - 66 * s + ox, sy - 82 * s + oy); ctx.stroke();
        ctx.fillStyle = "#0b0a0e"; for (const [a0, a1, b0] of [[-60, 2, 0], [-63, -61, -44], [-66, -64, -70]]) { ctx.beginPath(); ctx.moveTo(x + a0 * s, sy + b0 * s - 5 * s); ctx.lineTo(x + a1 * s, sy + b0 * s - 5 * s); ctx.lineTo(x + a1 * s + ox, sy + b0 * s - 5 * s + oy); ctx.lineTo(x + a0 * s + ox, sy + b0 * s - 5 * s + oy); ctx.closePath(); ctx.fill();
          ctx.beginPath(); ctx.moveTo(x + a0 * s, sy + b0 * s + 5 * s); ctx.lineTo(x + a1 * s, sy + b0 * s + 5 * s); ctx.lineTo(x + a1 * s + ox, sy + b0 * s + 5 * s + oy); ctx.lineTo(x + a0 * s + ox, sy + b0 * s + 5 * s + oy); ctx.closePath(); ctx.fill(); }
        ctx.lineWidth = 12 * s; ctx.strokeStyle = "#0b0a0e"; ctx.beginPath(); ctx.moveTo(x - 62 * s, sy - 44 * s); ctx.lineTo(x - 62 * s + ox, sy - 44 * s + oy); ctx.moveTo(x - 65 * s, sy - 70 * s); ctx.lineTo(x - 65 * s + ox, sy - 70 * s + oy); ctx.moveTo(x - 30 * s, sy); ctx.lineTo(x - 30 * s + ox, sy + oy); ctx.stroke(); ctx.fillStyle = o.fill || "#070608"; ctx.strokeStyle = o.fill || "#070608"; ctx.lineCap = "round";
        ctx.fillRect(x - 60 * s, sy - 5 * s, 62 * s, 10 * s); ctx.lineWidth = 7 * s; ctx.beginPath(); ctx.moveTo(x - 4 * s, sy); ctx.lineTo(x - 1 * s, yb); ctx.moveTo(x - 52 * s, sy); ctx.lineTo(x - 56 * s, yb);
        ctx.moveTo(x - 57 * s, sy); ctx.lineTo(x - 66 * s, sy - 82 * s); ctx.stroke(); ctx.lineWidth = 11 * s; ctx.beginPath(); ctx.moveTo(x - 61 * s, sy - 36 * s); ctx.lineTo(x - 63 * s, sy - 50 * s); ctx.moveTo(x - 64 * s, sy - 62 * s); ctx.lineTo(x - 66 * s, sy - 78 * s); ctx.stroke();
        ctx.lineWidth = 5 * s; ctx.beginPath(); ctx.moveTo(x - 60 * s, sy - 30 * s); ctx.lineTo(x - 6 * s, sy - 30 * s); ctx.lineTo(x - 3 * s, sy); ctx.stroke();
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x - 60 * s, sy - 5 * s); ctx.lineTo(x + 2 * s, sy - 5 * s); ctx.moveTo(x - 60 * s, sy - 32 * s); ctx.lineTo(x - 6 * s, sy - 32 * s); ctx.moveTo(x - 57 * s, sy - 2 * s); ctx.lineTo(x - 66 * s, sy - 82 * s); ctx.stroke(); }
        ctx.restore(); return [x - 38 * s, sy - 4 * s]; };
      // ---- persona sentada de perfil mirando a +x; (x, y) = cadera sobre el asiento
      const cap = (ax, ay, ra, bx, by, rb) => { const dx = bx - ax, dy = by - ay, L = Math.hypot(dx, dy) || 1e-3, nx = -dy / L, ny = dx / L;
        ctx.beginPath(); ctx.moveTo(ax + nx * ra, ay + ny * ra); ctx.lineTo(bx + nx * rb, by + ny * rb); ctx.lineTo(bx - nx * rb, by - ny * rb); ctx.lineTo(ax - nx * ra, ay - ny * ra); ctx.closePath(); ctx.fill();
        ctx.beginPath(); ctx.arc(ax, ay, ra, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.arc(bx, by, rb, 0, 6.283); ctx.fill(); };
      const sitter = (x, y, h, o) => { o = o || {}; const s = h / 180, hun = o.hunch || 0, lk = o.look || 0, br = Math.sin(T * 1.55 + (o.seed || 0)) * 1.0;
        const draw = (dx, dy) => { ctx.save(); ctx.translate(x + dx, y + dy); ctx.scale(s, s);
          cap(-2, -6, 12, 40, -8, 9.5); cap(40, -8, 8.5, 45, 40, 6); ctx.beginPath(); ctx.ellipse(51, 44, 11, 5, 0, 0, 6.283); ctx.fill();
          const a = 0.08 + 0.55 * hun - 0.1 * lk, sx = Math.sin(a) * 60, sy = -Math.cos(a) * 60 - 8 + br * 0.3;
          cap(-4, -10, 14, sx - 1, sy + 6, 13.5); cap(sx, sy, 6, sx + Math.sin(a + 0.15) * 14, sy - Math.cos(a + 0.15) * 14 + 2, 5.5);
          const hx = sx + Math.sin(a + 0.35 * hun - 0.25 * lk) * 22 + 2, hy = sy - Math.cos(a) * 20 - 4; ctx.beginPath(); ctx.ellipse(hx, hy, 10.5, 12, -0.2 + 0.4 * hun - 0.3 * lk, 0, 6.283); ctx.fill();
          ctx.beginPath(); ctx.moveTo(hx + 7, hy - 3); ctx.lineTo(hx + 13 - 2 * hun, hy + 2); ctx.lineTo(hx + 8, hy + 5); ctx.closePath(); ctx.fill();
          const ex = 28 + 10 * hun, ey = -14 - 12 * (1 - hun); cap(sx + 2, sy + 6, 6, ex, ey, 5); cap(ex, ey, 5, 46 - 4 * hun, -22 + 6 * hun - 20 * (1 - hun) * 0.3, 4.3);
          ctx.restore(); };
        if (o.rim && (o.rimA ?? 1) > 0.01) { ctx.fillStyle = C.rgba(C.mixc([12, 12, 16], o.rim, C.clamp(o.rimA)), 1); draw(0, 0); }
        ctx.fillStyle = o.fill || "#050507"; draw(-(o.light ?? 1) * 1.8, 0.7);
        if (o.glow && o.rim) C.glow(ctx, x + 10 * s, y - 60 * s, 90 * s, o.rim, o.glow * 0.6); };
      // ---- perro (pie en x, yb) mirando a −x
      const dog = (x, yb, s, bark) => { ctx.save(); ctx.translate(x, yb); ctx.scale(-s, s); ctx.fillStyle = "#060507"; const j = Math.sin(T * 9) * 2 * bark;
        ctx.beginPath(); ctx.ellipse(0, -34, 30, 13, 0, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.ellipse(32, -48 - j, 12, 10, 0.3, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.ellipse(44, -44 - j, 9, 5, 0.2, 0, 6.283); ctx.fill();
        ctx.beginPath(); ctx.moveTo(26, -56 - j); ctx.lineTo(30, -70 - j); ctx.lineTo(36, -56 - j); ctx.closePath(); ctx.fill();
        ctx.lineWidth = 6; ctx.strokeStyle = "#060507"; ctx.lineCap = "round"; ctx.beginPath(); for (const lx of [-22, -12, 14, 24]) { ctx.moveTo(lx, -30); ctx.lineTo(lx + 2, 0); } ctx.moveTo(-28, -38); ctx.quadraticCurveTo(-44, -52, -40 + Math.sin(T * 12) * 4, -62); ctx.stroke(); ctx.restore();
        if (bark > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; for (let k = 0; k < 3; k++) { const q = ((T * 2.2 + k / 3) % 1), r = 14 + q * 70;
          ctx.strokeStyle = C.rgba([255, 230, 200], bark * (1 - q) * 0.7); ctx.lineWidth = 3 * (1 - q) + 1; ctx.beginPath(); ctx.arc(x - 46 * s, yb - 46 * s, r, Math.PI - 0.6, Math.PI + 0.6); ctx.stroke(); } ctx.restore(); } };
      // ---- reja (pie en yb)
      const fence = (x0, x1, yb, h, fill) => { ctx.save(); ctx.fillStyle = fill || "#070609"; for (let x = x0; x <= x1; x += 22) { ctx.fillRect(x - 3, yb - h, 6, h); ctx.beginPath(); ctx.moveTo(x - 5, yb - h); ctx.lineTo(x, yb - h - 10); ctx.lineTo(x + 5, yb - h); ctx.fill(); } ctx.fillRect(x0, yb - h * 0.8, x1 - x0, 5); ctx.fillRect(x0, yb - h * 0.25, x1 - x0, 5); ctx.restore(); };
      // ---- jacaranda (pie en x, yb); bloom 0..1
      const jaca = (x, yb, h, bloom, o) => { o = o || {}; ctx.save(); ctx.strokeStyle = "#07060a"; ctx.fillStyle = "#07060a"; ctx.lineCap = "round";
        ctx.beginPath(); ctx.moveTo(x - 20, yb); ctx.quadraticCurveTo(x - 8, yb - h * 0.4, x, yb - h * 0.55); ctx.lineTo(x + 10, yb - h * 0.55); ctx.quadraticCurveTo(x + 12, yb - h * 0.3, x + 24, yb); ctx.closePath(); ctx.fill();
        const br = [[-0.55, -0.92], [0.5, -0.95], [-0.15, -1.05], [0.75, -0.75], [-0.75, -0.7]]; ctx.lineWidth = 10; ctx.beginPath(); br.forEach(([bx, by]) => { ctx.moveTo(x + 4, yb - h * 0.55); ctx.quadraticCurveTo(x + bx * h * 0.2, yb - h * 0.75, x + bx * h * 0.5, yb + by * h); }); ctx.stroke();
        const r = C.rng(o.seed || 21); for (let i = 0; i < 130; i++) { const an = r() * 6.283, d = Math.sqrt(r()), cx = x + Math.cos(an) * d * h * 0.58, cy = yb - h * 0.95 + Math.sin(an) * d * h * 0.3, rr = 9 + r() * 15, sw = Math.sin(T * 0.8 + i) * 2;
          ctx.fillStyle = C.rgba(C.mixc([10, 9, 14], [196, 146, 246], bloom * (0.55 + 0.45 * r())), 1); ctx.beginPath(); ctx.arc(cx + sw, cy, rr, 0, 6.283); ctx.fill(); }
        ctx.restore(); if (bloom > 0.01) { C.glow(ctx, x, yb - h * 0.95, h * 0.6, [170, 130, 230], 0.25 * bloom);
          for (let i = 0; i < 26; i++) { const q = ((T * 0.12 + hsh(i + 50)) % 1), px = x + (hsh(i) - 0.5) * h * 1.1 + Math.sin(T * 1.3 + i) * 20 - q * 60, py = yb - h * 0.9 + q * h * 0.92;
            ctx.fillStyle = C.rgba([190, 150, 240], 0.8 * bloom * Math.sin(q * 3.14)); ctx.beginPath(); ctx.ellipse(px, py, 4, 2.2, T + i, 0, 6.283); ctx.fill(); } } };
      // ---- lluvia (pantalla), en la franja x0..x1 de pantalla
      const rain = (a, x0, x1, n) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.strokeStyle = `rgba(200,214,240,${0.4 * a})`; ctx.lineWidth = 1.5; ctx.beginPath();
        for (let i = 0; i < (n || 160); i++) { const x = x0 + hsh(i) * (x1 - x0), y = ((hsh(i + 7) * 1200 + T * (900 + 300 * hsh(i + 3))) % 1200) - 100; ctx.moveTo(x, y); ctx.lineTo(x - 6, y + 34); } ctx.stroke(); ctx.restore(); };
      // ---- camión (pie del centro en x, yb), mirando a +x
      const bus = (x, yb, w, lit) => { const h = w * 0.3; ctx.save(); ctx.fillStyle = "#08070b"; ctx.beginPath(); ctx.roundRect(x - w / 2, yb - h - 14, w, h, 14); ctx.fill();
        for (let k = 0; k < 7; k++) { const wx = x - w / 2 + 24 + k * (w - 60) / 7; ctx.fillStyle = C.rgba(C.mixc([20, 18, 24], AMB, lit * (0.7 + 0.3 * hsh(k))), 1); ctx.fillRect(wx, yb - h - 2, (w - 60) / 7 - 10, h * 0.38); }
        ctx.fillStyle = "#050406"; for (const wx of [x - w * 0.32, x + w * 0.3]) { ctx.beginPath(); ctx.arc(wx, yb - 12, 16, 0, 6.283); ctx.fill(); } ctx.restore();
        C.glow(ctx, x + w / 2, yb - 30, 70, [255, 236, 200], 0.5 * lit); C.glow(ctx, x, yb - h * 0.7, w * 0.6, AMB, 0.2 * lit); };
      // ---- huellas de luz (de x0 a x1 en yb)
      const steps = (x0, x1, yb, a, n) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < n; i++) { const x = C.lerp(x0, x1, i / Math.max(1, n - 1));
        ctx.fillStyle = C.rgba(AMB2, a * (0.3 + 0.4 * (i / n))); ctx.beginPath(); ctx.ellipse(x, yb + (i % 2 ? 6 : 1), 11, 3, 0, 0, 6.283); ctx.fill(); } ctx.restore(); };
      // ---- cuarto chico: pared, piso, ventana (wx, wy0..wy1)
      const room = (cam, o) => { o = o || {}; const wl = o.wl || [30, 30, 46];
        V.camLayer(ctx, cam, 1.0, () => { const g = ctx.createLinearGradient(0, 0, 0, 866); g.addColorStop(0, C.rgba(C.mixc([6, 6, 9], wl, 0.4), 1)); g.addColorStop(1, C.rgba(C.mixc([10, 9, 12], wl, 0.6), 1)); ctx.fillStyle = g; ctx.fillRect(-400, -400, W + 800, 1266);
          const fg = ctx.createLinearGradient(0, 866, 0, 1080); fg.addColorStop(0, C.rgba(C.mixc([12, 10, 10], wl, 0.35), 1)); fg.addColorStop(1, "#030303"); ctx.fillStyle = fg; ctx.fillRect(-400, 866, W + 800, 600);
          ctx.fillStyle = "#050406"; ctx.fillRect(-400, 856, W + 800, 12);
          const x0 = o.wx - o.ww / 2, y0 = o.wy, ww = o.ww, hh = o.wh; ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, ww, hh); ctx.clip(); const sg = ctx.createLinearGradient(0, y0, 0, y0 + hh); o.sky.forEach(([p, c]) => sg.addColorStop(p, C.rgba(c, 1))); ctx.fillStyle = sg; ctx.fillRect(x0, y0, ww, hh);
          if (o.stars) D.stars(ctx, T, o.stars, 13, y0 + 10, y0 + hh * 0.6, 0.002);
          if (o.sun) V.sun(ctx, o.sun[0], o.sun[1], 18, o.sun[2]);
          V.treeline(ctx, { base: y0 + hh + 4, col: o.roof || [10, 10, 16], h: 90, seed: o.seed || 5, win: o.win ?? 0.6 });
          if (o.snow) { const r = C.rng(7); for (let i = 0; i < 50; i++) { const sx = x0 + r() * ww, sy = y0 + ((r() * hh + T * 26 * (0.5 + r())) % hh); ctx.fillStyle = `rgba(230,236,250,${0.6 * o.snow})`; ctx.beginPath(); ctx.arc(sx + Math.sin(T + i) * 5, sy, 1.4 + r() * 1.4, 0, 6.283); ctx.fill(); } }
          if (o.frost) { const fr = ctx.createRadialGradient(o.wx, y0 + hh / 2, ww * 0.2, o.wx, y0 + hh / 2, ww * 0.75); fr.addColorStop(0, "rgba(200,220,250,0)"); fr.addColorStop(1, `rgba(210,226,250,${0.5 * o.frost})`); ctx.fillStyle = fr; ctx.fillRect(x0, y0, ww, hh); }
          ctx.restore(); ctx.fillStyle = "#08070a"; ctx.fillRect(x0 - 16, y0 - 16, ww + 32, 16); ctx.fillRect(x0 - 16, y0 + hh, ww + 32, 22); ctx.fillRect(x0 - 16, y0, 16, hh); ctx.fillRect(x0 + ww, y0, 16, hh); ctx.fillRect(o.wx - 5, y0, 10, hh); ctx.fillRect(x0, y0 + hh * 0.5 - 5, ww, 10);
          // luz de la ventana en el piso
          if ((o.spill || 0) > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; const lc = o.lc || o.sky[o.sky.length - 1][1], lg = ctx.createLinearGradient(0, 866, 0, 1000); lg.addColorStop(0, C.rgba(lc, 0.22 * o.spill)); lg.addColorStop(1, C.rgba(lc, 0));
            ctx.fillStyle = lg; const sk = o.skew ?? 160; ctx.beginPath(); ctx.moveTo(x0 + sk, 866); ctx.lineTo(x0 + ww + sk, 866); ctx.lineTo(x0 + ww + sk * 1.9, 1000); ctx.lineTo(x0 + sk * 1.9, 1000); ctx.closePath(); ctx.fill();
            const wg = ctx.createLinearGradient(0, y0 + hh, 0, 866); wg.addColorStop(0, C.rgba(lc, 0.1 * o.spill)); wg.addColorStop(1, C.rgba(lc, 0.02 * o.spill)); ctx.fillStyle = wg; ctx.beginPath(); ctx.moveTo(x0, y0 + hh); ctx.lineTo(x0 + ww, y0 + hh); ctx.lineTo(x0 + ww + sk, 866); ctx.lineTo(x0 + sk, 866); ctx.closePath(); ctx.fill(); ctx.restore(); }
          if (o.draw) o.draw(); }); };
      const mattress = (x, yb, w, a) => { ctx.save(); ctx.fillStyle = "#0e0c10"; ctx.beginPath(); ctx.roundRect(x - w / 2, yb - 46, w, 46, 12); ctx.fill(); ctx.fillStyle = "#16131a"; ctx.beginPath(); ctx.roundRect(x - w / 2 + 14, yb - 62, w * 0.26, 22, 10); ctx.fill();
        if (a > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(AMB2, 0.45 * a); ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(x - w / 2, yb - 46, w, 46, 12); ctx.stroke(); } ctx.restore(); };
      const box = (x, yb, w, h, a) => { ctx.save(); ctx.fillStyle = "#120d0a"; ctx.fillRect(x - w / 2, yb - h, w, h); ctx.strokeStyle = "rgba(60,44,30,0.8)"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x - w / 2, yb - h + 8); ctx.lineTo(x + w / 2, yb - h + 8); ctx.moveTo(x, yb - h); ctx.lineTo(x, yb - h + 8); ctx.stroke();
        if (a > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(AMB2, 0.45 * a); ctx.strokeRect(x - w / 2, yb - h, w, h); } ctx.restore(); };
      const tableLamp = (x, yb, lit, a) => { ctx.save(); ctx.fillStyle = "#0b0908"; ctx.fillRect(x - 3, yb - 70, 6, 70); ctx.fillRect(x - 18, yb - 6, 36, 6); ctx.beginPath(); ctx.moveTo(x - 32, yb - 70); ctx.lineTo(x + 32, yb - 70); ctx.lineTo(x + 20, yb - 112); ctx.lineTo(x - 20, yb - 112); ctx.closePath();
        ctx.fillStyle = C.rgba(C.mixc([20, 16, 14], [255, 210, 150], lit), 1); ctx.fill(); ctx.restore(); if (lit > 0.01) { C.glow(ctx, x, yb - 80, 420, AMB, 0.45 * lit); C.glow(ctx, x, yb - 90, 80, AMB2, 0.6 * lit); }
        if (a > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(AMB2, 0.45 * a); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x - 32, yb - 70); ctx.lineTo(x + 32, yb - 70); ctx.lineTo(x + 20, yb - 112); ctx.lineTo(x - 20, yb - 112); ctx.closePath(); ctx.stroke(); ctx.restore(); } };
      const mug = (x, yb, steam) => { ctx.save(); ctx.fillStyle = "#1a120d"; ctx.fillRect(x - 12, yb - 26, 24, 26); ctx.strokeStyle = "#1a120d"; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(x + 14, yb - 14, 7, -1.4, 1.4); ctx.stroke(); ctx.restore();
        if (steam > 0.01) for (let i = 0; i < 3; i++) { const pts = []; for (let k = 0; k <= 20; k++) { const q = k / 20; pts.push([x - 6 + i * 6 + Math.sin(q * 6 + T * 2 + i) * 5, yb - 30 - q * 70]); } glowLine(pts, 1.4, [240, 230, 220], 0.25 * steam, 1); } };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: el papel en blanco y cuatro dibujos en tinta; alguien se va de su calle; cinco sobres; el título
ST0 = """
      const shot = T < 10.9 ? 0 : (T < 20.5 ? 1 : 2);
      if (shot === 0) {
        // antes del alba: el escritorio, la carta en blanco; aparecen en tinta: una casa, un camino, un cuarto, una banca
        const cam = { x: 0, y: K([[-1, 30], [10.9, 0]]), z: K([[-1, 1.0], [10.9, 1.16]]), fx: 960, fy: 720 };
        desk(cam, [[0, [8, 10, 26]], [0.6, [34, 38, 70]], [1, [120, 90, 110]]], { stars: 0.5, lamp: 0.7, win: 0.7, seed: 3, wl: [90, 90, 140], spill: 0.6,
          draw: () => letter(960, 700, 620, 270, null, 0, 0, { light: [255, 200, 150], icons: [[0, -210, 0, 62, P(4.5, 5.6)], [1, -70, 0, 62, P(5.9, 7.0)], [2, 70, 0, 62, P(7.3, 8.6)], [3, 210, 0, 62, P(9.1, 10.3)]], pen: T > 4.3 && T < 10.4,
            penX: T < 5.7 ? -210 + 60 * Math.cos(T * 9) : T < 7.1 ? -70 + 55 * Math.cos(T * 9) : T < 8.8 ? 70 + 55 * Math.cos(T * 8) : 210 + 55 * Math.cos(T * 9), penY: 30 * Math.sin(T * 11) }) });
        V.grade(ctx, { warm: 0.35, sun: [420, 680], floorA: 0.5, cool: 0.25 });
        dip(P(10.3, 10.9));
      } else if (shot === 1) {
        // la calle de la infancia antes del alba: tú, con tu mochila, te vas (11–17.5); te detienes y miras atrás (17.6–20.5)
        const cam = { x: K([[10.9, -60], [20.5, 60]]), y: 0, z: K([[10.9, 1.05], [20.5, 1.12]]), fx: 960, fy: 866 };
        const hor = [180, 130, 130], hor2 = [250, 196, 160];
        V.sky(ctx, [[0, [8, 10, 26]], [0.55, [40, 40, 72]], [0.85, hor], [1, hor2]], 0, 860);
        D.stars(ctx, T, 0.35, 5, 120, 520, 0.002);
        const [sx, sy] = V.proj(cam, 0.05, 1560, 880); V.sun(ctx, sx, sy, 18, 0.45); V.rays(ctx, sx, sy, T, 0.2, { n: 16, col: [255, 196, 150], seed: 3 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 70, freq: 0.0024, seed: 4, col: C.mixc(hor, [36, 34, 56], 0.6), colB: C.mixc(hor, [26, 24, 40], 0.75), rim: hor2, rimA: 0.2, sunX: sx }); V.haze(ctx, 842, 60, hor, 0.35); });
        V.camLayer(ctx, cam, 0.55, () => { V.treeline(ctx, { base: 860, col: C.mixc(hor, [8, 7, 12], 0.88), h: 64, seed: 8, win: 0.5 }); V.haze(ctx, 860, 24, hor, 0.2); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 14, 18], [3, 3, 5], { seed: 6, rim: hor2, rimA: 0.3 });
          house(560, yG(560) + 2, 300, 230, { win: [0.75, 0.4, 0], rim: hor2, rimA: 0.35, smoke: 0.4 });
          lamp(1500, 868, 300, 0.85, {});
          const x0 = 760, x = x0 + 420 * P(11.0, 17.4), turn = T > 17.8;
          V.longShadow(ctx, x, 866, 220, 0.4, -1);
          fig(x, 866, 300, { walk: T > 11.0 && T < 17.4 ? wk(x, x0, 300) : null, flip: turn, bag: true, hunch: 0.15, look: turn ? 0.05 : 0, coat: "jacket", build: 1.05, fill: "#040305", rim: hor2, rimA: 0.6, light: turn ? -1 : 1, glow: 0.2, seed: 1.3 }); });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 11 });
        V.grade(ctx, { warm: 0.3, sun: [sx, sy], floorA: 0.55, cool: 0.3 });
        dip(1 - P(10.9, 11.6)); dip(P(19.9, 20.5));
      } else {
        // amanece en la ventana: la carta; cinco sobres, uno por lugar (26.9–30); el último brilla (31)
        const cam = { x: 0, y: K([[20.5, -20], [34.4, 10]]), z: K([[20.5, 1.12], [34.4, 1.0]]), fx: 960, fy: 720 };
        const up = P(20.5, 33);
        desk(cam, [[0, C.mixc([14, 16, 36], [40, 46, 90], up)], [0.6, C.mixc([60, 56, 92], [150, 110, 120], up)], [1, C.mixc([170, 120, 120], [255, 190, 140], up)]], { lamp: 0.55, win: 0.4, seed: 3, wl: [140, 110, 110], spill: 0.6 + 0.5 * up, sun: [1100, 560, up],
          draw: () => { const ga = 1 - P(26.2, 27.0); if (ga > 0.01) { ctx.save(); ctx.globalAlpha = ga; letter(960, 700, 620, 270, null, 0, P(21.0, 26.0), { light: [255, 200, 150], pen: T < 26.0 }); ctx.restore(); }
            for (let k = 0; k < 5; k++) { const t0 = 26.9 + k * 0.55, a = P(t0, t0 + 0.7); envelope(620 + k * 170, 740 - 18 * a + 18, 150, a, k === 4 ? P(30.6, 32.0) : 0.15, k === 4 ? 4 : k); } } });
        V.grade(ctx, { warm: 0.35 + 0.25 * up, sun: [1100, 560], floorA: 0.5, cool: 0.2 });
        dip(1 - P(20.5, 21.1));
      }
"""

# ---------------------------------------------------------------- CH1 la casa: "Querida casa:"; la casa con otra pintura y cortinas; la memoria de noche; te vas y la llevas puesta
ST1 = """
      const shot = T < 5.3 ? 0 : (T < 19.2 ? 1 : (T < 34.2 ? 2 : 3));
      if (shot === 0) {
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [5.3, 1.1]]), fx: 960, fy: 740 };
        desk(cam, [[0, [40, 50, 96]], [0.6, [170, 130, 150]], [1, [255, 196, 170]]], { lamp: 0.3, win: 0.2, seed: 13, wl: [170, 130, 140], spill: 1.2, sun: [1090, 520, 0.8],
          draw: () => letter(960, 700, 620, 270, "Querida casa:", P(3.6, 4.9), 0, { light: [255, 210, 180], pen: true }) });
        V.grade(ctx, { warm: 0.45, sun: [1090, 520], floorA: 0.5, cool: 0.18 });
        dip(P(4.8, 5.3));
      } else if (shot === 1) {
        // mañana: tú, en la banqueta de enfrente; la casa con otra pintura (7.5), otra puerta (9), cortinas que no conoces (11.1)
        const cam = { x: K([[5.3, -40], [19.2, 20]]), y: 0, z: K([[5.3, 1.0], [19.2, 1.08]]), fx: 960, fy: 866 };
        const hor = [240, 170, 150], hor2 = [255, 222, 190];
        V.sky(ctx, [[0, [30, 40, 80]], [0.5, [120, 104, 140]], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 520, 700); V.sun(ctx, sx, sy, 24, 0.9); V.rays(ctx, sx, sy, T, 0.45, { n: 22, col: [255, 214, 180], seed: 15 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 80, freq: 0.0022, seed: 14, col: C.mixc(hor, [60, 52, 80], 0.5), colB: C.mixc(hor, [40, 36, 56], 0.65), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 842, 70, hor, 0.4); });
        V.camLayer(ctx, cam, 0.55, () => { V.treeline(ctx, { base: 860, col: C.mixc(hor, [12, 10, 16], 0.82), h: 60, seed: 18, win: 0 }); V.haze(ctx, 860, 24, hor, 0.25); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [22, 18, 22], [4, 4, 6], { seed: 16, rim: hor2, rimA: 0.45 });
          const pa = P(7.4, 8.6), cu = P(11.0, 12.2);
          house(1160, yG(1160) + 2, 380, 280, { win: [0.2, 0.25 + 0.5 * cu, 0], fill: "#0a090d", paint: [70, 110, 150], paintA: 0.32 * pa, door: C.mixc([16, 12, 12], [110, 40, 34], P(9.0, 9.8)), doorA: 0.6 * PL(9.0, 9.6, 11.0, 12.0), curtain: cu, rim: hor2, rimA: 0.45 + 0.3 * pa });
          fence(940, 1420, yG(1160) + 2, 60, "#08070a");
          V.longShadow(ctx, 720, 866, 220, 0.45, 1);
          fig(720, 866, 300, { pockets: 0.8, hunch: 0.5 * PL(14.6, 15.8, 16.8, 18.0), look: 0.12 * P(17.0, 18.4), coat: "long", build: 1.05, fill: "#040305", rim: hor2, rimA: 0.75, light: -1, glow: 0.3, seed: 2.1 }); });
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 13, col: [255, 220, 190] });
        V.grade(ctx, { warm: 0.55, sun: [sx, sy], floorA: 0.55, cool: 0.15 });
        dip(1 - P(5.3, 5.9)); dip(P(18.6, 19.2));
      } else if (shot === 2) {
        // la memoria, de noche: un niño en la ventana (19.5); alguien llega del trabajo (21.8–25); todos duermen (26.4); alguien cocina (30)
        const cam = { x: 0, y: K([[19.2, 0], [34.2, -10]]), z: K([[19.2, 1.0], [34.2, 1.1]]), fx: 960, fy: 866 };
        const sleep = P(26.4, 28.6), cook = P(29.8, 31.6);
        V.sky(ctx, [[0, [4, 6, 16]], [0.6, [16, 20, 40]], [0.9, [40, 40, 66]], [1, [60, 54, 80]]], 0, 860);
        D.stars(ctx, T, 0.6 + 0.3 * sleep, 17, 100, 560, 0.002);
        C.glow(ctx, 1560, 240, 60, [220, 230, 250], 0.5); ctx.fillStyle = "rgba(236,240,250,0.9)"; ctx.beginPath(); ctx.arc(1560, 240, 22, 0, 6.283); ctx.fill();
        V.camLayer(ctx, cam, 0.55, () => { V.treeline(ctx, { base: 858, col: [10, 10, 18], h: 70, seed: 22, win: 0.8 * (1 - 0.6 * sleep), noHouseIn: [560, 1360] }); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [14, 12, 18], [3, 3, 5], { seed: 19, rim: [170, 180, 220], rimA: 0.25 });
          const wl = C.lerp(1, 0.08, sleep) + 0.0, up = C.lerp(0.9, 0.0, P(26.8, 28.2)), door = PL(24.6, 25.2, 26.0, 26.6);
          house(960, yG(960) + 2, 620, 400, { win: [Math.max(wl * 0.95, cook), up, door], fill: "#07070b", rim: [170, 180, 220], rimA: 0.3, smoke: cook });
          // el niño en la ventana (silueta contra la luz)
          const ca = P(19.6, 20.6) * (1 - sleep); if (ca > 0.01) { ctx.save(); ctx.beginPath(); ctx.rect(960 - 620 * 0.24 - 68, yG(960) + 2 - 400 * 0.55 - 60, 136, 120); ctx.clip(); figA(ca, 960 - 620 * 0.24 - 6, yG(960) + 2 - 400 * 0.55 + 74, 160, { look: 0.1, pockets: 0, coat: "jacket", hair: "short", build: 0.9, fill: "#0a0605", seed: 4 }); ctx.restore(); }
          // la cocina: brilla la ventana de abajo y sale humo
          // alguien que llega del trabajo
          const ax = C.lerp(1560, 1050, P(21.8, 24.8)), aa = 1 - P(25.0, 25.8); figA(aa, ax, 866, 270, { flip: true, walk: T > 21.8 && T < 24.8 ? wk(1560, ax, 270) : null, bag: true, coat: "long", build: 1.05, fill: "#050407", rim: [170, 180, 220], rimA: 0.4, light: -1, seed: 6.1 });
          lamp(1420, 868, 300, 0.7, {}); });
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 15, col: [220, 220, 250] });
        V.grade(ctx, { warm: 0.3 * (1 - sleep) + 0.3 * cook, sun: [960, 620], floorA: 0.55, cool: 0.35 });
        dip(1 - P(19.2, 19.8)); dip(P(33.6, 34.2));
      } else {
        // amanece: te vas de la calle; un hilo de luz va de la ventana a ti (37–42); te llevo puesta (44.7): la luz se queda en tu pecho
        const cam = { x: K([[34.2, -60], [47.6, 40]]), y: 0, z: K([[34.2, 1.0], [47.6, 1.06]]), fx: 960, fy: 866 };
        const up = P(34.2, 46), hor = C.mixc([226, 150, 120], [255, 182, 120], up), hor2 = C.mixc([255, 200, 160], [255, 228, 180], up);
        V.sky(ctx, [[0, [16, 20, 46]], [0.5, C.mixc([70, 60, 90], [110, 84, 104], up)], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1500, C.lerp(860, 720, up)); V.sun(ctx, sx, sy, 26, 0.8 + 0.2 * up); V.rays(ctx, sx, sy, T, 0.35 + 0.25 * up, { n: 24, col: [255, 214, 170], seed: 17 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 90, freq: 0.0021, seed: 24, col: C.mixc(hor, [52, 44, 66], 0.5), colB: C.mixc(hor, [34, 30, 46], 0.65), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 842, 70, hor, 0.42); });
        V.camLayer(ctx, cam, 0.55, () => { V.treeline(ctx, { base: 860, col: C.mixc(hor, [10, 8, 14], 0.85), h: 60, seed: 26, win: 0.15 }); V.haze(ctx, 860, 24, hor, 0.25); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [20, 16, 18], [3, 3, 5], { seed: 21, rim: hor2, rimA: 0.5 });
          house(560, yG(560) + 2, 340, 260, { win: [0.6, 0.3, 0], fill: "#0a090d", paint: [70, 110, 150], paintA: 0.3, curtain: 1, rim: hor2, rimA: 0.5 });
          const x0 = 760, x = x0 + 300 * P(35.0, 42.6), wkg = T > 35.0 && T < 42.6;
          const th = P(37.0, 42.0), keep = P(44.6, 46.0), wx = 560 - 340 * 0.24, wy = yG(560) + 2 - 260 * 0.55, hx = x + 12, hy = 866 - 300 * 0.62;
          if (th > 0.01) { const pts = []; for (let k = 0; k <= 40; k++) { const q = k / 40; pts.push([C.lerp(wx, hx, q), C.lerp(wy, hy, q) - Math.sin(q * 3.14) * 90 + Math.sin(q * 9 + T * 2) * 4]); } glowLine(pts, 1.8, AMB2, 0.7 * (1 - 0.7 * keep), th); }
          V.longShadow(ctx, x, 866, 240, 0.5, -1);
          fig(x, 866, 300, { walk: wkg ? wk(x, x0, 300) : null, bag: true, look: 0.1 * keep, coat: "long", build: 1.05, fill: "#040305", rim: C.mixc(hor2, AMB, keep), rimA: 0.75 + 0.2 * keep, light: 1, glow: 0.3 + 0.4 * keep, seed: 2.1 });
          if (keep > 0.01) { C.glow(ctx, hx, hy, 70, AMB, 0.55 * keep); C.glow(ctx, hx, hy, 22, AMB2, 0.7 * keep); } });
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 19, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.55 + 0.2 * up, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dip(1 - P(34.2, 34.8));
      }
"""

# ---------------------------------------------------------------- CH2 el camino: "Querido camino:"; miles de veces (ecos); grietas, perro, jacaranda, lluvia; huellas de luz; alguien constante
ST2 = """
      const shot = T < 6.0 ? 0 : (T < 27.2 ? 1 : 2);
      if (shot === 0) {
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [6.0, 1.1]]), fx: 960, fy: 740 };
        desk(cam, [[0, [16, 22, 46]], [0.6, [70, 84, 116]], [1, [170, 170, 180]]], { lamp: 0.6, win: 0.6, seed: 23, wl: [100, 120, 150], spill: 0.8,
          draw: () => letter(960, 700, 620, 270, "Querido camino:", P(4.2, 5.6), 0, { light: [220, 220, 230], pen: true }) });
        V.grade(ctx, { warm: 0.25, sun: [420, 680], floorA: 0.5, cool: 0.3 });
        dip(P(5.5, 6.0));
      } else if (shot === 1) {
        // la banqueta al alba, con la cámara siguiendo tus pasos; ecos de ti (miles de veces); grietas (16.7), perro (18.7), jacaranda (21.2), lluvia en la esquina (24)
        const X = 960 + 105 * (T - 6.0), cam = { x: X - 960, y: 0, z: 1.04, fx: 960, fy: 866 };
        const hor = [150, 160, 180], hor2 = [220, 222, 236];
        V.sky(ctx, [[0, [12, 18, 40]], [0.55, [50, 62, 96]], [0.85, hor], [1, hor2]], 0, 860);
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 60, freq: 0.0024, seed: 31, col: C.mixc(hor, [36, 40, 60], 0.6), colB: C.mixc(hor, [24, 28, 44], 0.75), rim: hor2, rimA: 0.15, sunX: 1500, detail: 0.3 }); V.haze(ctx, 842, 60, hor, 0.35); });
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 860, col: C.mixc(hor, [10, 10, 16], 0.85), h: 80, seed: 33, win: 0.6, x0: -600, x1: 5200 }); V.haze(ctx, 860, 24, hor, 0.2); });
        V.camLayer(ctx, cam, 0.72, () => { [[500, 300, 210], [1050, 340, 240], [1600, 300, 220], [2150, 360, 240], [2700, 320, 230], [3250, 300, 210]].forEach(([hx, w, h], i) => house(hx, 858, w, h, { win: [0.35 * hsh(i), 0.25 * hsh(i + 4), 0], fill: "#1c2030", rim: hor2, rimA: 0.2 })); V.haze(ctx, 858, 60, hor, 0.25); });
        V.camLayer(ctx, cam, 0.88, () => { for (let k = 0; k < 14; k++) { const lx = 300 + k * 330; lamp(lx, 864, 260, 0.7 * (1 - P(22, 27)) + 0.1, { fill: "#0a0b10" }); } });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [26, 28, 34], [5, 5, 7], { seed: 31, rim: hor2, rimA: 0.3, x1: 4800, amp: 1.5 });
          // casas a pie de banqueta
          // grietas en la banqueta
          const ga = PL(16.6, 17.4, 19.0, 20.0); if (ga > 0.01) { const cx = 960 + 105 * 10.9; for (let c = 0; c < 4; c++) { const pts = []; let px = cx - 260 + c * 160, py = 870; for (let k = 0; k < 9; k++) { pts.push([px, py]); px += 14 + 10 * hsh(c * 9 + k); py += (hsh(c * 7 + k) - 0.5) * 10 + 1.5; } glowLine(pts, 1.4, AMB2, 0.6 * ga, 1); } }
          // el perro detrás de la reja
          const dx = 960 + 105 * 12.9 + 160; fence(dx - 160, dx + 160, 866, 64); dog(dx, 866, 1.25, PL(18.6, 18.9, 20.4, 20.8));
          // la jacaranda de marzo
          const jx = 960 + 105 * 15.4 + 200; jaca(jx, 866, 400, P(21.0, 22.6), { seed: 23 });
          // los ecos: tú, miles de veces
          const ea = PL(6.6, 7.6, 14.2, 15.4); if (ea > 0.01) for (let k = 1; k <= 6; k++) { const ex = X - 150 * k + 30 * Math.sin(k), eh = 300 - k * 6; figA(ea * (0.42 - k * 0.05), ex, 866, eh, { walk: wk(ex, 0, eh) + k * 0.7, hunch: 0.25, hood: true, pockets: 0.6, coat: "jacket", build: 1.0, fill: "#0b0c12", rim: hor2, rimA: 0.3, light: 1, seed: 3 + k }); }
          V.longShadow(ctx, X, 866, 180, 0.35, -1);
          fig(X, 866, 320, { walk: wk(X, 0, 320), hunch: 0.25 * (1 - P(26, 27)), pockets: 0.6, coat: "jacket", build: 1.06, fill: "#040407", rim: hor2, rimA: 0.85, light: 1, glow: 0.3, seed: 3.0 });
          // audífonos
          const hpx = X + 6, hpy = 866 - 320 * 0.93; ctx.save(); ctx.strokeStyle = "#020203"; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(hpx, hpy + 6, 17, Math.PI * 1.05, Math.PI * 1.95); ctx.stroke(); ctx.restore(); });
        rain(PL(23.8, 24.6, 26.4, 27.2), 0, W, 220);
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 21, col: [220, 226, 240] });
        V.grade(ctx, { warm: 0.1, sun: [1500, 800], floorA: 0.55, cool: 0.4 });
        dip(1 - P(6.0, 6.6)); dip(P(26.6, 27.2));
      } else {
        // el mismo camino al amanecer, quieto: tus huellas de luz se juntan (32–37); alguien que se levanta (37); sale el sol al fondo (40)
        const cam = { x: K([[27.2, -40], [45.2, 20]]), y: 0, z: K([[27.2, 1.0], [45.2, 1.08]]), fx: 960, fy: 866 };
        const up = P(30, 43), hor = C.mixc([170, 150, 160], [255, 176, 110], up), hor2 = C.mixc([226, 214, 220], [255, 226, 176], up);
        V.sky(ctx, [[0, C.mixc([12, 18, 40], [24, 30, 64], up)], [0.5, C.mixc([56, 62, 96], [120, 90, 110], up)], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1240, C.lerp(880, 760, P(36.5, 43))); V.sun(ctx, sx, sy, 26, 0.4 + 0.6 * up); V.rays(ctx, sx, sy, T, 0.2 + 0.4 * up, { n: 24, col: [255, 210, 160], seed: 27 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 80, freq: 0.0022, seed: 35, col: C.mixc(hor, [44, 40, 60], 0.55), colB: C.mixc(hor, [30, 28, 44], 0.7), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 842, 70, hor, 0.42); });
        V.camLayer(ctx, cam, 0.55, () => { V.treeline(ctx, { base: 860, col: C.mixc(hor, [10, 9, 14], 0.85), h: 70, seed: 37, win: 0.3 * (1 - up) }); V.haze(ctx, 860, 26, hor, 0.25); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [22, 20, 24], [4, 4, 6], { seed: 33, rim: hor2, rimA: 0.45, amp: 1.5 });
          // el camino que se enciende: muchas idas y vueltas
          const pa = P(31.0, 38.0); for (let k = 0; k < 7; k++) { const a = C.clamp(pa * 7 - k) * 0.35; if (a > 0.01) glowLine([[-200, 872 + k * 1.2], [2200, 872 + k * 1.2]], 1.2, AMB2, a, 1); }
          const x0 = 640, x = x0 + 440 * P(27.6, 39.8), wkg = T > 27.6 && T < 39.8;
          steps(x0 - 400, x - 40, 868, 0.8 * P(28, 30), Math.max(2, Math.round((x - x0 + 400) / 42)));
          V.longShadow(ctx, x, 866, 260, 0.5, -1);
          fig(x, 866, 300, { walk: wkg ? wk(x, x0, 300) : null, hunch: 0.3 * (1 - P(36.8, 38.6)), look: 0.15 * P(39.5, 41), pockets: 0.5 * (1 - P(36.8, 38.6)), coat: "jacket", build: 1.06, fill: "#040305", rim: hor2, rimA: 0.8, light: 1, glow: 0.25 + 0.2 * up, seed: 3.0 }); });
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 23, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.3 + 0.4 * up, sun: [sx, sy], floorA: 0.55, cool: 0.3 * (1 - up) + 0.1 });
        dip(1 - P(27.2, 27.8));
      }
"""

# ---------------------------------------------------------------- CH3 el primer cuarto: "Querido cuarto:"; colchón, lámpara, caja, frío; apagas la luz; perdido y libre; la mañana; empezar
ST3 = """
      const shot = T < 6.0 ? 0 : (T < 16.3 ? 1 : (T < 30.1 ? 2 : 3));
      const WSKY = [[0, [6, 10, 26]], [0.6, [26, 40, 76]], [1, [60, 80, 120]]];
      if (shot === 0) {
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [6.0, 1.1]]), fx: 960, fy: 740 };
        desk(cam, WSKY, { lamp: 0.8, win: 0.8, seed: 43, wl: [70, 90, 140], spill: 0.5, stars: 0.4, snow: 1, frost: 1, lc: [120, 150, 210],
          draw: () => letter(960, 700, 620, 270, "Querido cuarto:", P(4.4, 5.6), 0, { light: [255, 200, 150], pen: true }) });
        V.grade(ctx, { warm: 0.35, sun: [420, 680], floorA: 0.5, cool: 0.35 });
        dip(P(5.5, 6.0));
      } else if (shot === 1) {
        // el cuarto chiquito: colchón en el piso (7.8), lámpara (9.4), caja que servía de mesa (10.7); el frío entra por la ventana (13.3)
        const cam = { x: 0, y: K([[6, 10], [16.3, -10]]), z: K([[6, 1.2], [16.3, 1.3]]), fx: 960, fy: 866 }, cold = P(13.2, 14.6);
        room(cam, { wx: 960, wy: 320, ww: 300, wh: 330, sky: WSKY, stars: 0.4, snow: 1, frost: 0.7 + 0.3 * cold, spill: 0.6, lc: [120, 150, 210], wl: [40, 44, 70], seed: 45,
          draw: () => { mattress(640, 868, 300, PL(7.8, 8.6, 10.4, 11.2)); box(1230, 868, 130, 90, PL(10.7, 11.4, 12.8, 13.6)); tableLamp(1230, 778, 0.9, PL(9.4, 10.0, 11.0, 11.8));
            if (cold > 0.01) for (let k = 0; k < 4; k++) { const pts = []; for (let q = 0; q <= 30; q++) { const u = q / 30; pts.push([C.lerp(1000, 760 - k * 40, u), 500 + k * 40 + u * 120 + Math.sin(u * 8 + T * 2 + k) * 10]); } glowLine(pts, 1.2, [190, 210, 250], 0.35 * cold * Math.sin(((T * 0.5 + k / 4) % 1) * 3.14), 1); }
            V.longShadow(ctx, 900, 866, 200, 0.4, -1);
            fig(900, 866, 300, { pockets: 0.9, hunch: 0.15 + 0.5 * cold, coat: "jacket", build: 1.05, fill: "#050407", rim: [255, 196, 140], rimA: 0.8, light: 1, glow: 0.2, seed: 4.2 }); } });
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 31, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.4, sun: [1230, 680], floorA: 0.55, cool: 0.3 });
        dip(1 - P(6.0, 6.6)); dip(P(15.7, 16.3));
      } else if (shot === 2) {
        // la primera noche: apagas la luz (18.6); el silencio; frente a la ventana, la ciudad; perdido (26.8) y libre (28.3)
        const cam = { x: 0, y: K([[16.3, 0], [30.1, -20]]), z: K([[16.3, 1.0], [30.1, 1.14]]), fx: 960, fy: 700 }, off = P(18.5, 18.9), free = P(28.2, 30.0);
        const sky = [[0, C.mixc([4, 6, 18], [10, 16, 40], free)], [0.6, C.mixc([14, 20, 44], [40, 50, 96], free)], [1, C.mixc([30, 40, 70], [90, 90, 130], free)]];
        room(cam, { wx: 960, wy: 300, ww: 420, wh: 420, sky: sky, stars: 0.8, frost: 0.4, spill: 0.5 + 0.4 * free, lc: [140, 160, 220], wl: C.mixc([40, 38, 50], [16, 18, 30], off), seed: 47, win: 0.4 + 0.5 * free,
          draw: () => { mattress(560, 868, 300, 0); box(1330, 868, 130, 90, 0); tableLamp(1330, 778, 0.9 * (1 - off), 0);
            V.longShadow(ctx, 960, 866, 200, 0.3, 1);
            fig(980, 866, 330, { flip: true, pockets: 0.6 * (1 - free), hunch: 0.3 * (1 - free), look: 0.2 * free, coat: "jacket", build: 1.06, fill: "#030305", rim: [170, 190, 240], rimA: 0.35 + 0.3 * free, light: -1, glow: 0.15 + 0.2 * free, seed: 4.2 }); } });
        V.motes(ctx, T, { n: 30, alpha: 0.25, cam: cam, seed: 33, col: [200, 210, 250] });
        V.grade(ctx, { warm: 0.0, sun: [960, 500], floorA: 0.55, cool: 0.45 });
        dip(1 - P(16.3, 16.9)); dip(P(29.5, 30.1));
      } else {
        // la mañana: cocinas mal (31.3: humo), pagas a tiempo, te haces compañía (taza); más cosas (37.3); el sol entra: empezar (43.5)
        const cam = { x: K([[30.1, -30], [49.2, 20]]), y: 0, z: K([[30.1, 1.1], [49.2, 1.16]]), fx: 960, fy: 866 }, sunU = P(41.5, 46.0);
        const sky = [[0, C.mixc([40, 56, 100], [70, 96, 150], sunU)], [0.6, C.mixc([140, 130, 150], [255, 200, 160], sunU)], [1, C.mixc([220, 180, 150], [255, 226, 180], sunU)]];
        room(cam, { wx: 960, wy: 410, ww: 300, wh: 290, sky: sky, sun: [1010, 650 - 70 * sunU, 0.6 + 0.4 * sunU], spill: 0.9 + 1.2 * sunU, lc: [255, 206, 150], wl: C.mixc([60, 50, 50], [120, 90, 70], sunU), seed: 45, skew: -120,
          draw: () => { mattress(640, 868, 300, 0); box(1240, 868, 130, 90, 0); tableLamp(1290, 778, 0, 0);
            const pan = PL(31.2, 31.8, 35.0, 36.0); if (pan > 0.01) { ctx.fillStyle = "#0a0808"; ctx.fillRect(1180, 770, 60, 8); ctx.fillRect(1240, 772, 40, 4); for (let i = 0; i < 6; i++) { const q = ((T * 0.4 + i / 6) % 1); C.glow(ctx, 1210 + Math.sin(T + i) * 10 + q * 30, 760 - q * 160, 14 + q * 30, [190, 190, 196], 0.5 * pan * Math.sin(q * 3.14)); } }
            mug(1220, 778, P(33.0, 34.2));
            const more = PL(37.2, 38.4, 41.0, 42.4); if (more > 0.01) { icon(2, 1470, 640, 120, more * 0.6, 1, { glow: true, col: AMB2, w: 2 }); ctx.save(); ctx.globalAlpha = more * 0.5; ctx.strokeStyle = C.rgba(AMB2, 0.8); ctx.lineWidth = 2; ctx.strokeRect(430, 560, 150, 306); ctx.strokeRect(450, 600, 110, 60); ctx.strokeRect(450, 690, 110, 60); ctx.restore(); }
            ctx.fillStyle = "#0c120a"; ctx.beginPath(); ctx.ellipse(700, 820, 18, 6, 0, 0, 6.283); ctx.fill();
            V.longShadow(ctx, 880, 866, 260, 0.5, 1);
            fig(880, 866, 310, { look: 0.12 * sunU, reach: 0.15 * PL(33.4, 34.2, 36.2, 37.0), coat: "jacket", build: 1.05, fill: "#040305", rim: [255, 214, 170], rimA: 0.6 + 0.3 * sunU, light: 1, glow: 0.2 + 0.3 * sunU, seed: 4.2 }); } });
        V.rays(ctx, 1010, 520, T, 0.15 + 0.4 * sunU, { n: 18, col: [255, 210, 160], seed: 41, a0: 1.6, a1: 2.6 });
        V.motes(ctx, T, { n: 80, alpha: 0.45, cam: cam, seed: 35, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.4 + 0.3 * sunU, sun: [1010, 520], floorA: 0.55, cool: 0.12 });
        dip(1 - P(30.1, 30.7));
      }
"""

# ---------------------------------------------------------------- CH4 la banca: "Querida banca:"; la tarde en el parque; se encienden las lámparas; pasa la gente; decides; te levantas; el camión de regreso
ST4 = """
      const shot = T < 6.4 ? 0 : (T < 25.3 ? 1 : (T < 35.3 ? 2 : 3));
      if (shot === 0) {
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [6.4, 1.1]]), fx: 960, fy: 740 };
        desk(cam, [[0, [30, 22, 60]], [0.55, [140, 80, 110]], [1, [250, 150, 100]]], { lamp: 0.5, win: 0.4, seed: 53, wl: [160, 100, 110], spill: 1.0, sun: [880, 560, 0.7],
          draw: () => letter(960, 700, 620, 270, "Querida banca:", P(4.7, 5.9), 0, { light: [255, 190, 150], pen: true }) });
        V.grade(ctx, { warm: 0.5, sun: [880, 560], floorA: 0.5, cool: 0.2 });
        dip(P(5.9, 6.4));
      } else if (shot === 1) {
        // la tarde en el parque: tú, sentado en la banca; anochece; las lámparas (14.9); pasan niños, un perro, una señora (17.8–22); nadie se da cuenta
        const cam = { x: K([[6.4, -40], [25.3, 30]]), y: 0, z: K([[6.4, 1.0], [25.3, 1.1]]), fx: 960, fy: 866 };
        const dk = P(8, 22), hor = C.mixc([246, 150, 100], [130, 80, 110], dk), hor2 = C.mixc([255, 206, 160], [200, 150, 170], dk), li = P(14.8, 15.6);
        V.sky(ctx, [[0, C.mixc([30, 24, 60], [8, 8, 24], dk)], [0.5, C.mixc([120, 70, 100], [40, 30, 60], dk)], [0.82, hor], [1, hor2]], 0, 860);
        D.stars(ctx, T, 0.4 * dk, 51, 100, 500, 0.002);
        const [sx, sy] = V.proj(cam, 0.05, 1500, C.lerp(830, 930, dk)); V.sun(ctx, sx, sy, 24, 0.8 * (1 - dk)); V.rays(ctx, sx, sy, T, 0.35 * (1 - dk), { n: 20, col: [255, 196, 150], seed: 53 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 70, freq: 0.0022, seed: 54, col: C.mixc(hor, [40, 30, 50], 0.6), colB: C.mixc(hor, [26, 20, 36], 0.75), rim: hor2, rimA: 0.25 * (1 - dk), sunX: sx }); V.haze(ctx, 842, 60, hor, 0.35); });
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 858, col: C.mixc(hor, [8, 7, 12], 0.88), h: 110, seed: 57, win: 0.3 + 0.5 * dk }); });
        V.camLayer(ctx, cam, 0.8, () => { // la gente que pasa (más lejos)
          const k1 = P(17.6, 21.0), k2 = P(19.0, 23.5), k3 = P(20.6, 25.3);
          if (T > 17.6 && T < 21.0) { const x = C.lerp(200, 1800, k1); fig(x, 862, 140, { walk: wk(x, 200, 140) * 1.3, lean: 0.12, coat: "jacket", build: 0.85, fill: "#09080c", rim: hor2, rimA: 0.3, seed: 8.1 }); }
          if (T > 19.0 && T < 23.5) { const x = C.lerp(-100, 1900, k2); dog(x, 862, 0.6, 0); ctx.save(); ctx.scale(1, 1); ctx.restore(); }
          if (T > 20.6 && T < 25.3) { const x = C.lerp(1900, 300, k3); fig(x, 862, 200, { flip: true, walk: wk(1900, x, 200), bag: false, hair: "bun", coat: "long", build: 1.15, reach: 0.15, fill: "#09080c", rim: hor2, rimA: 0.3, seed: 8.7 }); ctx.fillStyle = "#09080c"; ctx.fillRect(x - 34, 862 - 100, 26, 30); }
          lamp(560, 864, 320, li, { fill: "#08070b" }); lamp(1360, 864, 320, P(15.2, 16.0), { fill: "#08070b" }); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 14, 18], [3, 3, 5], { seed: 51, rim: hor2, rimA: 0.35 });
          V.grass(ctx, T, yG, -300, 2200, { n: 70, seed: 52, h: 14, col: "#0b0a0e", skip: (x) => Math.abs(x - 960) < 160 });
          const [hx, hy] = bench(1010, 866, 1.67, { rim: hor2, rimA: 0.35 });
          sitter(hx, hy, 300, { hunch: 0.85, look: 0, rim: C.mixc(hor2, AMB, li), rimA: 0.55, light: 1, glow: 0.2, seed: 2 }); });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 41, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.45 * (1 - dk) + 0.2 * li, sun: [sx, sy], floorA: 0.55, cool: 0.2 + 0.2 * dk });
        dip(1 - P(6.4, 7.0)); dip(P(24.7, 25.3));
      } else if (shot === 2) {
        // de cerca, de noche: sin ruido, decides (25.4–29); te enderezas; tu aliento en el frío (30–34); te levantas (32.4)
        const cam = { x: 0, y: K([[25.3, -10], [35.3, -30]]), z: K([[25.3, 1.2], [35.3, 1.28]]), fx: 960, fy: 820 };
        const dec = P(26.0, 29.0), up = P(32.2, 33.6);
        V.sky(ctx, [[0, [6, 6, 20]], [0.6, [20, 20, 44]], [0.9, [50, 40, 70]], [1, [70, 56, 84]]], 0, 860);
        D.stars(ctx, T, 0.5, 55, 80, 520, 0.002);
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 858, col: [10, 9, 16], h: 110, seed: 57, win: 0.7 }); });
        V.camLayer(ctx, cam, 0.8, () => { lamp(1150, 864, 320, 1, { fill: "#08070b" }); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [14, 12, 16], [3, 3, 5], { seed: 51, rim: [255, 210, 160], rimA: 0.3 });
          const [hx, hy] = bench(920, 866, 1.67, { rim: [255, 210, 160], rimA: 0.4 });
          if (up < 0.99) { ctx.save(); ctx.globalAlpha = 1 - up; sitter(hx, hy, 300, { hunch: 0.85 * (1 - dec), look: 0.2 * dec, rim: [255, 206, 150], rimA: 0.6 + 0.2 * dec, light: 1, glow: 0.2 + 0.2 * dec, seed: 2 }); ctx.restore(); }
          figA(up, hx + 70, 866, 300, { look: 0.12, coat: "jacket", build: 1.06, fill: "#040305", rim: [255, 206, 150], rimA: 0.8, light: 1, glow: 0.35, seed: 2.2 });
          const br = PL(29.8, 30.4, 34.0, 34.8); if (br > 0.01) { const bx = up > 0.5 ? hx + 70 + 40 : hx + 60, by = up > 0.5 ? 866 - 300 * 0.88 : hy - 300 * 0.36; for (let i = 0; i < 3; i++) { const q = ((T * 0.7 + i / 3) % 1); C.glow(ctx, bx + q * 70, by - q * 20, 10 + q * 26, [220, 226, 240], 0.35 * br * Math.sin(q * 3.14)); } } });
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 43, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.3, sun: [1180, 520], floorA: 0.55, cool: 0.35 });
        dip(1 - P(25.3, 25.9)); dip(P(34.7, 35.3));
      } else {
        // la ciudad de noche: tus lugares pequeños; pasa el camión de regreso (39–42); caminas hacia la luz: lo que decides en silencio
        const cam = { x: K([[35.3, -40], [48.9, 30]]), y: 0, z: K([[35.3, 1.0], [48.9, 1.06]]), fx: 960, fy: 866 }, dawnU = P(43, 48.9);
        const hor = C.mixc([70, 50, 80], [200, 130, 110], dawnU), hor2 = C.mixc([140, 110, 150], [255, 200, 160], dawnU);
        V.sky(ctx, [[0, [6, 6, 20]], [0.55, C.mixc([20, 20, 44], [50, 40, 70], dawnU)], [0.85, hor], [1, hor2]], 0, 860);
        D.stars(ctx, T, 0.6 * (1 - dawnU), 59, 80, 520, 0.002);
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 60, freq: 0.0024, seed: 58, col: C.mixc(hor, [24, 20, 36], 0.7), colB: C.mixc(hor, [16, 14, 26], 0.8), rim: hor2, rimA: 0.2, sunX: 1500 }); });
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 860, col: [9, 8, 14], h: 120, seed: 61, win: 1.0 }); V.haze(ctx, 860, 26, hor, 0.2); });
        V.camLayer(ctx, cam, 0.8, () => { const bx = C.lerp(-500, 2500, P(38.6, 43.4)); if (T > 38.6 && T < 43.4) bus(bx, 862, 420, 1); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [14, 12, 16], [3, 3, 5], { seed: 63, rim: hor2, rimA: 0.35 });
          bench(560, 866, 1.67, { rim: AMB2, rimA: 0.35 }); lamp(470, 868, 320, 1, {}); lamp(1380, 868, 320, 1, {});
          const x0 = 700, x = x0 + 300 * P(36.0, 43.8), wkg = T > 36.0 && T < 43.8;
          V.longShadow(ctx, x, 866, 220, 0.45, -1);
          fig(x, 866, 300, { walk: wkg ? wk(x, x0, 300) : null, look: 0.1 * P(44, 46), coat: "jacket", build: 1.06, fill: "#040305", rim: C.mixc(AMB2, hor2, 0.4), rimA: 0.75, light: 1, glow: 0.3, seed: 2.2 }); });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 45, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.25 + 0.3 * dawnU, sun: [1380, 600], floorA: 0.55, cool: 0.3 });
        dip(1 - P(35.3, 35.9));
      }
"""

# ---------------------------------------------------------------- CH5 el lugar de hoy: "Querido lugar de ahora:"; de noche, sin mirar; ruidos; el siguiente lugar; los cuatro lugares en la pared; la mañana; la taza; míralo hoy
ST5 = """
      const shot = T < 6.0 ? 0 : (T < 24.4 ? 1 : 2);
      if (shot === 0) {
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [6.0, 1.1]]), fx: 960, fy: 740 };
        desk(cam, [[0, [8, 10, 28]], [0.6, [26, 30, 60]], [1, [70, 60, 90]]], { lamp: 0.8, win: 1.0, seed: 63, wl: [80, 80, 120], spill: 0.5, stars: 0.3,
          draw: () => letter(960, 700, 620, 270, "Querido lugar de ahora:", P(3.8, 5.6), 0, { light: [255, 200, 150], pen: true, size: 46 }) });
        V.grade(ctx, { warm: 0.35, sun: [420, 680], floorA: 0.5, cool: 0.3 });
        dip(P(5.5, 6.0));
      } else if (shot === 1) {
        // de noche, en tu departamento: miras el teléfono (6.2); ruidos de afuera (8.4); el siguiente lugar en el vidrio (13.8); los otros cuatro lugares en la pared (17.3–22.8)
        const cam = { x: K([[6.0, 0], [17.0, 0], [19.5, 160], [24.4, 180]]), y: 0, z: K([[6.0, 1.0], [17.0, 1.06], [24.4, 1.1]]), fx: 960, fy: 866 };
        const nz = PL(8.3, 9.0, 12.4, 13.4), nx = PL(13.7, 14.6, 16.8, 17.6);
        room(cam, { wx: 680, wy: 300, ww: 360, wh: 400, sky: [[0, [6, 8, 22]], [0.6, [20, 22, 48]], [1, [60, 50, 80]]], stars: 0.3, spill: 0.4, lc: [120, 130, 200], wl: [44, 40, 60], seed: 65, win: 1.0,
          draw: () => {
            // el siguiente lugar, reflejado en el vidrio
            if (nx > 0.01) icon(0, 680, 520, 90, nx * 0.7, P(13.7, 15.0), { glow: true, col: [200, 210, 255], w: 2 });
            if (nz > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let k = 0; k < 4; k++) { const q = ((T * 1.4 + k / 4) % 1); ctx.strokeStyle = C.rgba([255, 170, 140], nz * (1 - q) * 0.6); ctx.lineWidth = 3 * (1 - q) + 1; ctx.beginPath(); ctx.arc(680, 500, 60 + q * 220, 0, 6.283); ctx.stroke(); } ctx.restore(); }
            // los cuatro lugares en la pared
            [[0, 17.3], [1, 18.4], [2, 19.6], [3, 20.8]].forEach(([k, t0], i) => { const a = P(t0, t0 + 0.8), fx = 1150 + i * 150, fy = 450; ctx.save(); ctx.fillStyle = "#0b0a0e"; ctx.fillRect(fx - 56, fy - 70, 112, 140); ctx.strokeStyle = C.rgba(C.mixc([40, 34, 30], AMB2, a), 0.9); ctx.lineWidth = 4; ctx.strokeRect(fx - 56, fy - 70, 112, 140); ctx.restore();
              icon(k, fx, fy, 38, 0.15 + 0.75 * a, 1, { glow: true, col: AMB2, w: 1.8 }); if (a > 0.01) C.glow(ctx, fx, fy, 110, AMB, 0.25 * a * (0.8 + 0.2 * Math.sin(T * 2 + i))); });
            ctx.fillStyle = "#0e0a08"; ctx.fillRect(1100, 760, 520, 14); ctx.fillRect(1120, 774, 12, 92); ctx.fillRect(1590, 774, 12, 92);
            V.longShadow(ctx, 960, 866, 180, 0.4, 1);
            fig(960, 866, 310, { flip: true, hunch: 0.6 * (1 - P(17, 19)), look: 0.1 * P(17, 19), reach: 0.35 * (1 - P(16.6, 17.6)), reachA: 0.7, coat: "jacket", build: 1.06, fill: "#040305", rim: [150, 170, 230], rimA: 0.45, light: -1, glow: 0.15, seed: 5.5 });
            const ph = 1 - P(16.6, 17.6); if (ph > 0.01) C.glow(ctx, 960 - 50, 866 - 300 * 0.55, 60, [170, 200, 255], 0.6 * ph); } });
        V.motes(ctx, T, { n: 30, alpha: 0.25, cam: cam, seed: 51, col: [220, 220, 250] });
        V.grade(ctx, { warm: 0.15, sun: [1300, 450], floorA: 0.55, cool: 0.35 });
        dip(1 - P(6.0, 6.6)); dip(P(23.8, 24.4));
      } else {
        // la mañana: algo distinto; la luz entra por la ventana (28.2); aquí también pasa tu vida; la taza, el pasillo, la voz (36.5–41.7); míralo hoy
        const cam = { x: K([[24.4, -20], [49.1, 30]]), y: 0, z: K([[24.4, 1.0], [49.1, 1.08]]), fx: 960, fy: 866 }, sunU = P(27.8, 31.5), gold = P(40, 46);
        const sky = [[0, C.mixc([30, 40, 80], [70, 100, 160], sunU)], [0.6, C.mixc([130, 110, 140], [255, 200, 160], sunU)], [1, C.mixc([200, 160, 150], [255, 228, 186], sunU)]];
        room(cam, { wx: 680, wy: 300, ww: 360, wh: 400, sky: sky, sun: [640, 620 - 90 * sunU, 0.5 + 0.5 * sunU], spill: 0.6 + 1.4 * sunU + 0.4 * gold, lc: [255, 206, 150], wl: C.mixc([60, 50, 60], [130, 96, 76], sunU), seed: 65, win: 0.1, skew: 260,
          draw: () => {
            [0, 1, 2, 3].forEach((k, i) => { const fx = 1150 + i * 150, fy = 450; ctx.save(); ctx.fillStyle = "#14100c"; ctx.fillRect(fx - 56, fy - 70, 112, 140); ctx.strokeStyle = C.rgba(AMB2, 0.5); ctx.lineWidth = 4; ctx.strokeRect(fx - 56, fy - 70, 112, 140); ctx.restore(); icon(k, fx, fy, 38, 0.6, 1, { w: 2, col: [80, 56, 36] }); });
            // el pasillo a la cocina
            const hl = PL(37.6, 38.6, 47, 49); ctx.fillStyle = "#050404"; ctx.fillRect(1520, 520, 150, 346); if (hl > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createLinearGradient(1520, 0, 1670, 0); g.addColorStop(0, C.rgba(AMB, 0.05 * hl)); g.addColorStop(1, C.rgba(AMB, 0.4 * hl)); ctx.fillStyle = g; ctx.fillRect(1520, 520, 150, 346); ctx.restore(); }
            ctx.fillStyle = "#120c09"; ctx.fillRect(1100, 760, 380, 14); ctx.fillRect(1120, 774, 12, 92); ctx.fillRect(1450, 774, 12, 92);
            mug(1230, 760, P(36.4, 37.4)); if (PL(36.4, 37.0, 38.5, 39.5) > 0.01) C.glow(ctx, 1230, 745, 60, AMB2, 0.5 * PL(36.4, 37.0, 38.5, 39.5));
            const voice = PL(39.8, 40.4, 42.0, 43.0); if (voice > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let k = 0; k < 3; k++) { const q = ((T * 1.2 + k / 3) % 1); ctx.strokeStyle = C.rgba(AMB2, voice * (1 - q) * 0.6); ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(1595, 680, 20 + q * 90, Math.PI - 0.7, Math.PI + 0.7); ctx.stroke(); } ctx.restore(); }
            V.longShadow(ctx, 900, 866, 260, 0.5, 1);
            fig(900, 866, 310, { flip: true, look: 0.15 * sunU + 0.1 * gold, coat: "jacket", build: 1.06, fill: "#040305", rim: [255, 214, 170], rimA: 0.5 + 0.4 * sunU, light: -1, glow: 0.2 + 0.35 * sunU, seed: 5.5 }); } });
        V.rays(ctx, 640, 540, T, 0.15 + 0.4 * sunU, { n: 20, col: [255, 210, 160], seed: 61, a0: 0.2, a1: 1.3 });
        V.motes(ctx, T, { n: 100, alpha: 0.5, cam: cam, seed: 53, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.3 + 0.4 * sunU, sun: [640, 520], floorA: 0.55, cool: 0.12 });
        dip(1 - P(24.4, 25.0));
      }
"""

# ---------------------------------------------------------------- CH6 cierre: cinco sobres sin enviar; el camino con tus cinco lugares; cada uno te dio algo; los hilos de luz llegan a ti; el título
ST6 = """
      const shot = T < 9.6 ? 0 : (T < 27.3 ? 1 : 2);
      const PLACES = [[400, 0], [700, 1], [1000, 2], [1300, 3], [1580, 4]];
      // los cinco lugares a lo largo del camino (x, yb); lit[k] 0..1
      const places = (yG, lit, rim) => {
        house(400, yG(400) + 2, 240, 180, { win: [0.3 + 0.7 * lit[0], 0.2 + 0.6 * lit[0], 0], fill: "#08070b", rim: rim, rimA: 0.3 + 0.4 * lit[0], smoke: 0.3 * lit[0] });
        if (lit[0] > 0.01) for (let k = 0; k < 6; k++) { const pts = []; for (let q = 0; q <= 14; q++) { const u = q / 14; pts.push([400 + (k - 2.5) * 26 + Math.sin(u * 5 + k) * 12 * u, 870 + u * 34]); } glowLine(pts, 1.3, AMB2, 0.5 * lit[0], 1); }
        glowLine([[560, 872], [840, 872]], 2.2, AMB2, 0.15 + 0.6 * lit[1], 1); jaca(700, yG(700) + 2, 170, 0.3 + 0.6 * lit[1], { seed: 71 });
        ctx.fillStyle = "#08070b"; ctx.fillRect(930, yG(1000) - 230, 140, 232); ctx.fillStyle = C.rgba(C.mixc([20, 18, 24], AMB, 0.2 + 0.8 * lit[2]), 1); ctx.fillRect(975, yG(1000) - 190, 50, 56); if (lit[2] > 0.01) C.glow(ctx, 1000, yG(1000) - 162, 90, AMB, 0.5 * lit[2]);
        bench(1380, yG(1300) + 2, 0.9, { rim: rim, rimA: 0.3 + 0.4 * lit[3] }); lamp(1290, yG(1300) + 4, 200, 0.3 + 0.7 * lit[3], {});
        ctx.fillStyle = "#08070b"; ctx.fillRect(1500, yG(1580) - 300, 170, 302); for (let k = 0; k < 6; k++) { const wx = 1530 + (k % 2) * 70, wy = yG(1580) - 270 + Math.floor(k / 2) * 80; ctx.fillStyle = C.rgba(C.mixc([20, 18, 24], AMB, (k === 2 ? 0.3 + 0.7 * lit[4] : 0.15)), 1); ctx.fillRect(wx, wy, 40, 46); } if (lit[4] > 0.01) C.glow(ctx, 1550, yG(1580) - 167, 100, AMB, 0.5 * lit[4]); };
      if (shot === 0) {
        // los cinco sobres; ninguno va a llegar; las casas no leen, los caminos no contestan, las bancas no se acuerdan
        const cam = { x: 0, y: K([[-1, 0], [9.6, -10]]), z: K([[-1, 1.0], [9.6, 1.12]]), fx: 960, fy: 760 };
        desk(cam, [[0, [20, 24, 50]], [0.6, [110, 90, 120]], [1, [240, 170, 130]]], { lamp: 0.5, win: 0.4, seed: 73, wl: [140, 110, 110], spill: 1.0, sun: [1000, 570, 0.6],
          draw: () => { for (let k = 0; k < 5; k++) envelope(620 + k * 170, 740, 150, 1, 0.12 + 0.6 * PL(3.4 + k * 1.0, 3.9 + k * 1.0, 5.0 + k * 1.0, 6.2 + k * 1.0) * (k < 4 ? 1 : 0), k); } });
        V.grade(ctx, { warm: 0.45, sun: [1000, 570], floorA: 0.5, cool: 0.2 });
        dip(P(9.0, 9.6));
      } else if (shot === 1) {
        // amanece sobre el camino de tus lugares; caminas lugar por lugar (9.8–17); cada uno se enciende con lo que te dio (17.9–26.4)
        const cam = { x: K([[9.6, -60], [27.3, 20]]), y: 0, z: K([[9.6, 1.0], [27.3, 1.05]]), fx: 960, fy: 866 };
        const up = P(9.6, 27), hor = C.mixc([200, 130, 110], [250, 168, 110], up), hor2 = C.mixc([255, 196, 150], [255, 224, 176], up);
        V.sky(ctx, [[0, [12, 14, 34]], [0.5, C.mixc([56, 46, 76], [100, 76, 100], up)], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 960, C.lerp(900, 820, up)); V.sun(ctx, sx, sy, 24, 0.7 + 0.3 * up); V.rays(ctx, sx, sy, T, 0.3 + 0.25 * up, { n: 24, col: [255, 210, 160], seed: 77 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 90, freq: 0.002, seed: 74, col: C.mixc(hor, [48, 40, 60], 0.5), colB: C.mixc(hor, [32, 28, 44], 0.65), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 842, 70, hor, 0.42); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 15, 18], [3, 3, 5], { seed: 75, rim: hor2, rimA: 0.45 });
          const x0 = 260, x = x0 + 900 * P(9.8, 17.0), wkg = T > 9.8 && T < 17.0;
          const pass = PLACES.map(([px]) => C.clamp((x - px + 60) / 120) * 0.35);
          const lit = [P(17.8, 18.6), P(19.6, 20.4), P(21.9, 22.7), P(24.1, 24.9), 0].map((v, k) => Math.max(v, pass[k]));
          places(yG, lit, hor2);
          [["RAÍCES", 400, 17.9], ["CONSTANCIA", 700, 19.7], ["VALOR", 1000, 22.0], ["OTRA OPORTUNIDAD", 1300, 24.2]].forEach(([w, lx, t0]) => label(w, lx, 560, 22, [255, 230, 200], PL(t0, t0 + 0.6, 26.2, 27.0)));
          V.longShadow(ctx, x, 866, 200, 0.45, -1);
          fig(x, 870, 220, { walk: wkg ? wk(x, x0, 220) : null, look: 0.1, coat: "jacket", build: 1.06, fill: "#040305", rim: hor2, rimA: 0.75, light: 1, glow: 0.25, seed: 7.1 }); });
        V.motes(ctx, T, { n: 80, alpha: 0.45, cam: cam, seed: 61, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.5 + 0.2 * up, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dip(1 - P(9.6, 10.2)); dip(P(26.7, 27.3));
      } else {
        // sale el sol: los hilos de cada lugar llegan a ti (27.4–31.5); el lugar de hoy también (32.2); escríbele a uno (36.2); el título
        const cam = { x: 0, y: K([[27.3, 0], [48.5, -24]]), z: K([[27.3, 1.0], [48.5, 1.08]]), fx: 960, fy: 866 };
        const up = P(27.3, 42), hor = C.mixc([240, 156, 104], [255, 186, 116], up), hor2 = C.mixc([255, 210, 160], [255, 234, 190], up);
        V.sky(ctx, [[0, C.mixc([16, 18, 42], [30, 36, 74], up)], [0.5, C.mixc([90, 70, 96], [130, 96, 110], up)], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1060, C.lerp(820, 690, up)); V.sun(ctx, sx, sy, 28, 1); V.rays(ctx, sx, sy, T, 0.45 + 0.3 * up, { n: 28, col: [255, 214, 160], seed: 79 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 90, freq: 0.002, seed: 74, col: C.mixc(hor, [52, 42, 62], 0.5), colB: C.mixc(hor, [34, 28, 44], 0.65), rim: hor2, rimA: 0.35, sunX: sx }); V.haze(ctx, 842, 70, hor, 0.45); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [20, 16, 18], [3, 3, 5], { seed: 75, rim: hor2, rimA: 0.5 });
          const now = P(32.0, 33.4); places(yG, [0.7, 0.7, 0.7, 0.7, 0.3 + 0.7 * now], hor2);
          const fx = 1170, hx = fx + 10, hy = 870 - 330 * 0.6;
          PLACES.forEach(([px], k) => { const th = k < 4 ? P(27.6 + k * 0.7, 29.6 + k * 0.7) : P(32.2, 34.0); if (th < 0.01) return; const py = 700;
            const pts = []; for (let q = 0; q <= 40; q++) { const u = q / 40; pts.push([C.lerp(px, hx, u), C.lerp(py, hy, u) - Math.sin(u * 3.14) * (80 + 30 * k) + Math.sin(u * 8 + T * 1.6 + k) * 3]); } glowLine(pts, 1.6, AMB2, 0.55, th); });
          const keep = P(34.5, 36.0); if (keep > 0.01) { C.glow(ctx, hx, hy, 80, AMB, 0.5 * keep); C.glow(ctx, hx, hy, 24, AMB2, 0.6 * keep); }
          V.longShadow(ctx, fx, 870, 260, 0.5, -1);
          fig(fx, 870, 330, { look: 0.12 + 0.2 * P(38, 41), reach: 0.3 * PL(36.0, 37.0, 38.6, 39.6), reachA: 1.1, coat: "jacket", build: 1.06, fill: "#040305", rim: hor2, rimA: 0.85, light: 1, glow: 0.35 + 0.2 * up, seed: 7.1 }); });
        V.motes(ctx, T, { n: 110, alpha: 0.55, cam: cam, seed: 63, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.55 + 0.25 * up, sun: [sx, sy], floorA: 0.55, cool: 0.15 });
        dip(1 - P(27.3, 27.9));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Cinco cartas a los lugares<br>que te hicieron", 27.6, None, "font-size:92px", "kick", "QUIET MIND")],
    1: [("I · La casa", 0.0, 6.8, "font-size:84px", None, None),
        ("No te dejé atrás.<br>Te llevo puesta.", 42.7, None, "font-size:86px; color:#fff0d8", None, None)],
    2: [("II · El camino", 0.0, 6.8, "font-size:84px", None, None),
        ("Los días que parecen iguales<br>son los que más te construyen.", 40.0, None, "font-size:78px; color:#fff0d8", None, None)],
    3: [("III · El primer cuarto", 0.0, 6.8, "font-size:84px", None, None),
        ("Empezar con poco<br>no es empezar mal. Es empezar.", 43.4, None, "font-size:74px; color:#fff0d8", None, None)],
    4: [("IV · La banca", 0.0, 6.8, "font-size:84px", None, None),
        ("Lo que decides en silencio<br>también cambia tu vida.", 44.2, None, "font-size:82px; color:#fff0d8", None, None)],
    5: [("V · El lugar de hoy", 0.0, 6.8, "font-size:84px", None, None),
        ("Algún día vas a extrañar este lugar.<br>Míralo hoy.", 43.1, None, "font-size:76px; color:#fff0d8", None, None)],
    6: [("No eres de un solo lugar.", 39.2, 41.0, "font-size:92px; color:#fff1de", None, None),
        ("Eres de todos los lugares<br>que te hicieron.", 41.1, None, "font-size:92px; color:#fff1de", "kick", "QUIET MIND")],
}
END_T = 46.4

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
            else: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {max(a + off + 3.0, dur - 1.4):.2f});\n'
    if i == n - 1:
        js += f'    tl.to(S("#{cid}-wrap"), {{ opacity: 0, duration: 1.2, ease: "none" }}, {dur - 1.4:.2f});\n'
    S.append((cid, start, dur, 0.0 if i == 0 else 1.0, markup, stage, js))

CUES = [(a, b, t) for a, b, t in _T['cues']]
