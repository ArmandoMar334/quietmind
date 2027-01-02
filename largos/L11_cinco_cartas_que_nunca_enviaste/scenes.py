# L11 · "Cinco cartas que nunca enviaste" · plantilla P5 (cinco cartas) · estética v2, 30 fps
# Mundo: papel, tinta y una ventana que cambia de luz en cada carta. Un cuarto de noche con un escritorio y un cajón lleno de cartas;
# cada carta se escribe en primer plano (el papel recibe la luz de la ventana) y luego se abre su recuerdo:
# I la cocina de noche y la madrugada, II dos amigos y la distancia que crece, III el salón de clase y la frase que se vuelve árbol,
# IV la piedra que cargas dando vueltas y que se vuelve aves, V la parada de camión bajo la lluvia y el paraguas.
# Cierre: las cinco cartas, el mensaje que sí se envía y la ventana que se abre al amanecer.
# Personajes y objetos clave dentro de x 460–1460, y 300–880. Sin datos reales (P5): no hay fuentes.md.
import json as _json
_T = _json.load(open('/home/claude/vL11/timing.json'))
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
      const fig = (x, y, h, o) => V.figure(ctx, x, y, h, Object.assign({ t: T }, o));
      const hand = (x, y, h, flip) => [x + (flip ? -1 : 1) * 9 * h / 180, y - 88 * h / 180];
      const label = (txt, x, y, size, col, a, garamond, sp) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; if (!garamond) ctx.letterSpacing = (sp ?? 0.22) + "em"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${Math.min(1, a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
      const glowLine = (pts, w, col, a, upto) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round";
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); };
      const INK = [34, 28, 44], PAPER = [232, 220, 196];
      // ---- texto escrito a mano que aparece de izquierda a derecha; devuelve la punta de la pluma
      const writeText = (txt, x, y, size, prog, col, a, align) => { if (prog <= 0.001 || a <= 0.01) return null; ctx.save(); ctx.font = `italic 400 ${size}px "EB Garamond", serif`; ctx.textBaseline = "alphabetic";
        const w = ctx.measureText(txt).width, x0 = align === "center" ? x - w / 2 : x; ctx.beginPath(); ctx.rect(x0 - 10, y - size * 1.2, w * Math.min(1, prog) + 10, size * 1.8); ctx.clip();
        ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x0, y); ctx.restore(); return prog < 1 ? [x0 + w * prog, y - size * 0.25] : null; };
      // ---- hoja de papel (vista desde arriba). o.head = [texto, t0, t1, tamaño], o.lines = [[texto, t0, t1]], o.lit = luz (0..1)
      const paper = (cx, cy, w, h, rot, o) => { o = o || {}; const a = o.a ?? 1; if (a <= 0.01) return; const lit = o.lit ?? 1;
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.globalAlpha *= a;
        ctx.shadowColor = "rgba(0,0,0,0.7)"; ctx.shadowBlur = 40; ctx.shadowOffsetY = 14;
        const g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.addColorStop(0, C.rgba(C.mixc([30, 26, 24], o.tint || PAPER, 0.55 + 0.45 * lit), 1)); g.addColorStop(1, C.rgba(C.mixc([18, 15, 14], o.tint || PAPER, 0.35 + 0.4 * lit), 1));
        ctx.fillStyle = g; ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.fill(); ctx.shadowColor = "transparent";
        ctx.strokeStyle = C.rgba([120, 140, 170], 0.18 * lit); ctx.lineWidth = 1; for (let i = 0; i < 12; i++) { const y = -h / 2 + 96 + i * (h - 120) / 11; ctx.beginPath(); ctx.moveTo(-w / 2 + 26, y); ctx.lineTo(w / 2 - 26, y); ctx.stroke(); }
        let pen = null; const ink = o.ink || INK;
        if (o.head) { const [tx, t0, t1, sz] = o.head; const p = writeText(tx, -w / 2 + 50, -h / 2 + 84, sz || 52, C.prog(T, t0, t1), ink, 0.95); if (p) pen = p; }
        if (o.sub) { const [tx, t0, t1, sz] = o.sub; const p = writeText(tx, -w / 2 + 70, -h / 2 + 140, sz || 34, C.prog(T, t0, t1), ink, 0.8); if (p) pen = p; }
        (o.lines || []).forEach(([tx, t0, t1, col], i) => { const p = writeText(tx, -w / 2 + 50, -h / 2 + (o.y0 || 190) + i * (o.lh || 52), o.sz || 36, C.prog(T, t0, t1), col || ink, 0.88); if (p) pen = p; });
        if (o.pen !== false) { const pp = pen || o.rest || [w * 0.32, h * 0.36]; const [px, py] = pp;
          ctx.save(); ctx.translate(px, py); ctx.rotate(0.55 + Math.sin(T * 9) * 0.03 * (pen ? 1 : 0)); ctx.shadowColor = "rgba(0,0,0,0.6)"; ctx.shadowBlur = 18; ctx.shadowOffsetY = 10;
            ctx.fillStyle = "#0b0a0e"; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(10, -16); ctx.lineTo(15, -220); ctx.lineTo(-3, -220); ctx.lineTo(-6, -16); ctx.closePath(); ctx.fill();
            ctx.shadowColor = "transparent"; ctx.fillStyle = C.rgba([200, 170, 120], 0.7 * lit); ctx.fillRect(-4, -120, 20, 6); ctx.strokeStyle = C.rgba([255, 230, 200], 0.25 * lit); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(10, -30); ctx.lineTo(12, -212); ctx.stroke(); ctx.restore(); }
        ctx.restore(); };
      // ---- sobre cerrado con destinatario
      const envelope = (cx, cy, w, rot, o) => { o = o || {}; const a = o.a ?? 1; if (a <= 0.01) return; const h = w * 0.62, lit = o.lit ?? 1;
        if ((o.glow || 0) > 0.01) C.glow(ctx, cx, cy, w * 1.1, o.gc || [255, 200, 140], 0.35 * o.glow * a);
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.globalAlpha *= a; ctx.shadowColor = "rgba(0,0,0,0.6)"; ctx.shadowBlur = 24; ctx.shadowOffsetY = 8;
        ctx.fillStyle = C.rgba(C.mixc([24, 20, 20], [222, 206, 178], 0.4 + 0.6 * lit), 1); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.fill(); ctx.shadowColor = "transparent";
        ctx.strokeStyle = C.rgba([90, 70, 60], 0.5 * lit); ctx.lineWidth = Math.max(1, w / 140); ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(0, h * 0.08); ctx.lineTo(w / 2, -h / 2); ctx.stroke();
        ctx.fillStyle = C.rgba([140, 46, 40], 0.9); ctx.beginPath(); ctx.arc(0, h * 0.08, w * 0.05, 0, 6.283); ctx.fill();
        if (o.label) { ctx.font = `italic 400 ${Math.round(w * 0.17)}px "EB Garamond", serif`; ctx.textAlign = "center"; ctx.fillStyle = C.rgba(INK, 0.85); ctx.fillText(o.label, 0, h * 0.36); }
        ctx.restore(); };
      // ---- madera del escritorio (vista desde arriba) + la luz de la ventana proyectada (con la cruz del marco)
      const desk = (lv, la, o) => { o = o || {}; ctx.save();
        const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#1c130f"); g.addColorStop(1, "#0b0807"); ctx.fillStyle = g; ctx.fillRect(-600, -400, W + 1200, H + 800);
        ctx.strokeStyle = "rgba(60,40,30,0.35)"; ctx.lineWidth = 1.4; for (let i = 0; i < 40; i++) { const y = -300 + i * 42; ctx.beginPath(); for (let x = -600; x <= W + 600; x += 24) ctx.lineTo(x, y + 9 * V.fbm(x * 0.003 + i, i + 3, 3)); ctx.stroke(); }
        // luz de la ventana: cuadrilátero inclinado con la cruz del marco
        if (la > 0.01) { ctx.globalCompositeOperation = "lighter"; const ox = o.ox ?? 0;
          const q = [[300 + ox, -80], [1480 + ox, -40], [1700 + ox, 1120], [240 + ox, 1180]];
          const lg = ctx.createLinearGradient(0, -80, 0, 1180); lg.addColorStop(0, C.rgba(lv, 0.30 * la)); lg.addColorStop(1, C.rgba(lv, 0.12 * la)); ctx.fillStyle = lg;
          const L = (u, v) => { const a = [C.lerp(q[0][0], q[1][0], u), C.lerp(q[0][1], q[1][1], u)], b = [C.lerp(q[3][0], q[2][0], u), C.lerp(q[3][1], q[2][1], u)]; return [C.lerp(a[0], b[0], v), C.lerp(a[1], b[1], v)]; };
          const pane = (u0, u1, v0, v1) => { const p = [L(u0, v0), L(u1, v0), L(u1, v1), L(u0, v1)]; ctx.beginPath(); p.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath(); ctx.fill(); };
          pane(0, 0.47, 0, 0.4); pane(0.53, 1, 0, 0.4); pane(0, 0.47, 0.45, 1); pane(0.53, 1, 0.45, 1);
          if ((o.rain || 0) > 0.01) { ctx.globalCompositeOperation = "source-over"; ctx.fillStyle = `rgba(0,0,0,${0.25 * o.rain})`; for (let i = 0; i < 70; i++) { const u = hsh(i), v = ((hsh(i + 9) + T * (0.05 + 0.1 * hsh(i + 3))) % 1), [x, y] = L(u, v); ctx.beginPath(); ctx.ellipse(x, y, 3, 9, 0, 0, 6.283); ctx.fill(); } } }
        ctx.restore(); };
      // ---- teléfono (vista desde arriba): globos de mensaje, texto que se escribe y cursor
      const phone = (cx, cy, s, o) => { o = o || {}; const a = o.a ?? 1; if (a <= 0.01) return; const w = 340 * s, h = 640 * s;
        ctx.save(); ctx.globalAlpha *= a; ctx.translate(cx, cy); ctx.rotate(o.rot || 0);
        C.glow(ctx, 0, 0, w * 1.4, [140, 170, 230], 0.22 * (o.on ?? 1));
        ctx.fillStyle = "#050507"; ctx.beginPath(); ctx.roundRect(-w / 2 - 10 * s, -h / 2 - 10 * s, w + 20 * s, h + 20 * s, 34 * s); ctx.fill();
        const sg = ctx.createLinearGradient(0, -h / 2, 0, h / 2); sg.addColorStop(0, C.rgba([22, 26, 38], o.on ?? 1)); sg.addColorStop(1, C.rgba([12, 14, 22], o.on ?? 1)); ctx.fillStyle = sg; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 26 * s); ctx.fill();
        ctx.textBaseline = "middle"; ctx.font = `600 ${Math.round(28 * s)}px Inter, sans-serif`; ctx.textAlign = "center"; ctx.fillStyle = "rgba(235,238,245,0.9)"; ctx.fillText(o.name || "", 0, -h / 2 + 50 * s);
        ctx.fillStyle = "rgba(255,255,255,0.08)"; ctx.fillRect(-w / 2, -h / 2 + 90 * s, w, 1.5 * s);
        (o.msgs || []).forEach(([txt, side, y, al, note]) => { if (al <= 0.01) return; ctx.font = `400 ${Math.round(26 * s)}px Inter, sans-serif`; const tw = Math.min(ctx.measureText(txt).width, w * 0.78), bw = tw + 36 * s, bh = 58 * s, bx = side > 0 ? w / 2 - 16 * s - bw : -w / 2 + 16 * s, by = -h / 2 + y * s;
          ctx.globalAlpha = a * al; ctx.fillStyle = side > 0 ? "#2f5fb8" : "#2a2d36"; ctx.beginPath(); ctx.roundRect(bx, by, bw, bh, 18 * s); ctx.fill(); ctx.fillStyle = "#eef1f7"; ctx.textAlign = "left"; ctx.fillText(txt, bx + 18 * s, by + bh / 2);
          if (note) { ctx.font = `400 ${Math.round(18 * s)}px Inter, sans-serif`; ctx.fillStyle = "rgba(220,225,235,0.6)"; ctx.textAlign = side > 0 ? "right" : "left"; ctx.fillText(note, side > 0 ? w / 2 - 18 * s : bx, by + bh + 18 * s); }
          ctx.globalAlpha = a; });
        if (o.typing != null) { const by = h / 2 - 86 * s; ctx.fillStyle = "#1d2029"; ctx.beginPath(); ctx.roundRect(-w / 2 + 14 * s, by, w - 28 * s, 64 * s, 32 * s); ctx.fill();
          const txt = o.typing; ctx.font = `400 ${Math.round(25 * s)}px Inter, sans-serif`; ctx.textAlign = "left"; ctx.fillStyle = txt ? "#eef1f7" : "rgba(220,225,235,0.35)"; ctx.fillText(txt || "Mensaje", -w / 2 + 34 * s, by + 32 * s);
          if (Math.sin(T * 9) > 0) { const cw = txt ? ctx.measureText(txt).width : 0; ctx.fillStyle = "#8fb4ff"; ctx.fillRect(-w / 2 + 36 * s + cw, by + 15 * s, 2.6 * s, 34 * s); } }
        ctx.restore(); };
      const typed = (txt, t0, t1, t2, t3) => { const n = txt.length; let k = Math.round(n * C.prog(T, t0, t1)); if (t2 != null) k = Math.round(k * (1 - C.prog(T, t2, t3))); return txt.slice(0, k); };
      // ---- el cuarto (vista lateral): pared, ventana con vista propia, cortinas, escritorio con cajón y lámpara
      const room = (o) => { o = o || {}; const wx = o.wx ?? 640, wy = o.wy ?? 330, ww = o.ww ?? 640, wh = o.wh ?? 400, lv = o.lv || [160, 180, 230], la = o.la ?? 1, dy = o.dy ?? 770;
        ctx.save(); const wg = ctx.createLinearGradient(0, 0, 0, 900); wg.addColorStop(0, C.rgba(o.wall || [20, 17, 22], 1)); wg.addColorStop(1, C.rgba(C.mixc(o.wall || [20, 17, 22], [0, 0, 0], 0.5), 1)); ctx.fillStyle = wg; ctx.fillRect(-900, -600, W + 1800, 1480);
        ctx.strokeStyle = "rgba(255,255,255,0.025)"; ctx.lineWidth = 2; for (let x = -900; x < W + 900; x += 46) { ctx.beginPath(); ctx.moveTo(x, -600); ctx.lineTo(x, 880); ctx.stroke(); }
        C.glow(ctx, wx + ww / 2, wy + wh / 2, ww * 1.1, lv, 0.16 * la);
        ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, ww, wh); ctx.clip(); if (o.view) o.view(wx, wy, ww, wh); else { ctx.fillStyle = C.rgba(lv, 0.5); ctx.fillRect(wx, wy, ww, wh); }
        if ((o.rain || 0) > 0.01) { ctx.fillStyle = `rgba(200,210,230,${0.25 * o.rain})`; for (let i = 0; i < 90; i++) { const x = wx + hsh(i) * ww, y = wy + ((hsh(i + 5) + T * (0.04 + 0.12 * hsh(i + 2))) % 1) * wh; ctx.beginPath(); ctx.ellipse(x, y, 1.6, 4 + 6 * hsh(i + 7), 0, 0, 6.283); ctx.fill(); } }
        const rg = ctx.createLinearGradient(wx, wy, wx + ww, wy + wh); rg.addColorStop(0.3, "rgba(255,255,255,0)"); rg.addColorStop(0.42, "rgba(255,255,255,0.05)"); rg.addColorStop(0.5, "rgba(255,255,255,0)"); ctx.fillStyle = rg; ctx.fillRect(wx, wy, ww, wh);
        ctx.restore();
        // marco
        const fr = "#0a080b"; ctx.fillStyle = fr; ctx.fillRect(wx - 16, wy - 16, ww + 32, 16); ctx.fillRect(wx - 16, wy + wh, ww + 32, 14); ctx.fillRect(wx - 16, wy - 16, 16, wh + 30); ctx.fillRect(wx + ww, wy - 16, 16, wh + 30);
        ctx.fillRect(wx + ww / 2 - 6, wy, 12, wh); ctx.fillRect(wx, wy + wh * 0.42 - 5, ww, 10);
        ctx.fillStyle = "#0d0a0c"; ctx.fillRect(wx - 40, wy + wh + 10, ww + 80, 14);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(lv, 0.35 * la); ctx.lineWidth = 2; ctx.strokeRect(wx + 1, wy + 1, ww - 2, wh - 2); ctx.fillStyle = C.rgba(lv, 0.25 * la); ctx.fillRect(wx - 40, wy + wh + 10, ww + 80, 2); ctx.restore();
        // haz de luz hacia el piso
        if (la > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; const sk = o.skew ?? -220; const lg = ctx.createLinearGradient(0, wy, 0, 900); lg.addColorStop(0, C.rgba(lv, 0.09 * la)); lg.addColorStop(1, C.rgba(lv, 0)); ctx.fillStyle = lg;
          ctx.beginPath(); ctx.moveTo(wx, wy); ctx.lineTo(wx + ww, wy); ctx.lineTo(wx + ww + sk, 900); ctx.lineTo(wx + sk, 900); ctx.closePath(); ctx.fill(); ctx.restore(); }
        // cortinas
        if (o.curtains !== false) for (const side of [-1, 1]) { const x0 = side < 0 ? wx - 110 : wx + ww + 110, x1 = side < 0 ? wx + 40 : wx + ww - 40; ctx.fillStyle = "#0c090d"; ctx.beginPath(); ctx.moveTo(x0, wy - 50);
          ctx.lineTo(x1, wy - 50); for (let y = wy - 50; y <= dy; y += 12) { const q = (y - wy + 50) / (dy - wy + 50); ctx.lineTo(C.lerp(x1, x0 + (x1 - x0) * 0.35, Math.pow(q, 0.7)) + 6 * Math.sin(y * 0.03 + T * 0.8) * (o.breeze ?? 0.4), y); } ctx.lineTo(x0, dy); ctx.closePath(); ctx.fill();
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(lv, 0.12 * la); ctx.lineWidth = 2; ctx.stroke(); ctx.restore(); }
        ctx.fillStyle = "#070508"; ctx.fillRect(wx - 160, wy - 64, ww + 320, 12);
        // escritorio
        if (o.desk !== false) { ctx.fillStyle = "#0e0a0b"; ctx.fillRect(500, dy, 920, 18); ctx.fillStyle = "#090708"; ctx.fillRect(520, dy + 18, 880, 50); ctx.fillRect(530, dy + 18, 22, 220); ctx.fillRect(1368, dy + 18, 22, 220);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(lv, 0.3 * la); ctx.fillRect(500, dy, 920, 2); ctx.restore();
          const dr = o.drawer || 0; ctx.fillStyle = "#120d0e"; ctx.fillRect(860, dy + 24 + dr * 6, 200, 40); ctx.fillStyle = "#3a2a22"; ctx.fillRect(948, dy + 40 + dr * 6, 24, 5);
          if ((o.lamp || 0) > 0.01) { const lx = 1310, ly = dy; ctx.fillStyle = "#0a0809"; ctx.fillRect(lx - 30, ly - 8, 60, 8); ctx.strokeStyle = "#0a0809"; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(lx, ly - 8); ctx.lineTo(lx - 20, ly - 120); ctx.lineTo(lx - 80, ly - 150); ctx.stroke();
            ctx.beginPath(); ctx.moveTo(lx - 70, ly - 170); ctx.lineTo(lx - 120, ly - 128); ctx.lineTo(lx - 66, ly - 118); ctx.closePath(); ctx.fill();
            C.glow(ctx, lx - 100, ly - 120, 60, [255, 200, 130], 0.8 * o.lamp); C.glow(ctx, lx - 160, ly - 4, 260, [255, 170, 100], 0.35 * o.lamp); } }
        ctx.fillStyle = "#050405"; ctx.fillRect(-900, 866, W + 1800, 600);
        ctx.restore(); };
      // ---- vistas por la ventana
      const nightView = (x, y, w, h, moon, sky) => { const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, C.rgba(sky || [10, 14, 30], 1)); g.addColorStop(1, C.rgba(C.mixc(sky || [10, 14, 30], [70, 80, 120], 0.6), 1)); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
        D.stars(ctx, T, 0.5, 21, 90, y + h * 0.6); if (moon) { C.glow(ctx, x + w * 0.72, y + h * 0.26, 90, [200, 215, 255], 0.5 * moon); ctx.fillStyle = C.rgba([235, 240, 255], moon); ctx.beginPath(); ctx.arc(x + w * 0.72, y + h * 0.26, 22, 0, 6.283); ctx.fill(); }
        city(y + h + 10, { x0: x - 40, x1: x + w + 40, seed: 5, hmin: 60, hmax: 190, win: 0.7, col: [8, 9, 16] }); };
      const dawnView = (x, y, w, h, k) => { const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, C.rgba(C.mixc([20, 26, 50], [110, 130, 180], k), 1)); g.addColorStop(0.75, C.rgba(C.mixc([60, 50, 80], [255, 180, 120], k), 1)); g.addColorStop(1, C.rgba(C.mixc([90, 70, 90], [255, 214, 160], k), 1)); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
        V.sun(ctx, x + w * 0.55, y + h * 0.86, 20, k); city(y + h + 10, { x0: x - 40, x1: x + w + 40, seed: 7, hmin: 50, hmax: 170, win: 0.5 * (1 - k), col: C.mixc([10, 10, 18], [40, 30, 40], k) }); };
      // ---- edificios en silueta con ventanas
      const city = (base, o) => { o = o || {}; const r = C.rng(o.seed || 3); let x = o.x0 ?? -600; const x1 = o.x1 ?? W + 600; ctx.save();
        while (x < x1) { const bw = 40 + r() * 90, bh = (o.hmin || 80) + r() * ((o.hmax || 260) - (o.hmin || 80)); ctx.fillStyle = C.rgba(o.col || [8, 8, 14], 1); ctx.fillRect(x, base - bh, bw, bh + 400);
          if (r() < 0.3) ctx.fillRect(x + bw * 0.4, base - bh - 16, 4, 16);
          if ((o.win || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; for (let yy = base - bh + 10; yy < base - 8; yy += 16) for (let xx = x + 7; xx < x + bw - 8; xx += 13) if (r() < 0.22) { ctx.fillStyle = C.rgba([255, 190, 120], o.win * (0.4 + 0.6 * r())); ctx.fillRect(xx, yy, 5, 7); } ctx.globalCompositeOperation = "source-over"; }
          x += bw + 2 + r() * 10; } ctx.restore(); };
      // ---- lluvia (en pantalla)
      const rain = (n, a, sd, ang) => { if (a <= 0.01) return; const r = C.rng(sd || 7); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.lineCap = "round";
        for (let i = 0; i < n; i++) { const z = 0.4 + r() * 1.1, x0 = r() * (W + 300) - 150, y0 = r(), sp = 900 * z, L = 18 + 26 * z, y = ((y0 * (H + 200) + T * sp) % (H + 200)) - 100, x = x0 + (ang || 0.12) * (y + 100);
          ctx.strokeStyle = `rgba(190,200,225,${a * 0.28 * z})`; ctx.lineWidth = 0.7 * z; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - (ang || 0.12) * L, y - L); ctx.stroke(); }
        ctx.restore(); };
      // ---- farol de calle
      const streetLamp = (x, y, h, on, col) => { ctx.save(); ctx.fillStyle = "#060507"; ctx.fillRect(x - 4, y - h, 8, h); ctx.fillRect(x - 4, y - h, 70, 6); ctx.beginPath(); ctx.moveTo(x + 50, y - h + 4); ctx.lineTo(x + 84, y - h + 4); ctx.lineTo(x + 76, y - h + 18); ctx.lineTo(x + 58, y - h + 18); ctx.closePath(); ctx.fill(); ctx.restore();
        if (on > 0.01) { C.cone(ctx, x + 67, y - h + 16, y, 26, 300, 0.30 * on, 1); C.glow(ctx, x + 67, y - h + 18, 60, col || [255, 190, 110], 0.8 * on); C.glow(ctx, x + 67, y, 260, col || [255, 170, 90], 0.22 * on); } };
      // ---- paraguas (x, y = mano)
      const umbrella = (x, y, s, fill, rim, rimA, tilt) => { ctx.save(); ctx.translate(x, y); ctx.rotate(tilt || 0); ctx.strokeStyle = fill; ctx.lineWidth = 3 * s; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -120 * s); ctx.stroke();
        ctx.beginPath(); ctx.arc(-6 * s, 2 * s, 6 * s, 0, Math.PI); ctx.stroke(); ctx.fillStyle = fill; ctx.beginPath(); ctx.moveTo(-78 * s, -112 * s); ctx.quadraticCurveTo(-70 * s, -168 * s, 0, -172 * s); ctx.quadraticCurveTo(70 * s, -168 * s, 78 * s, -112 * s);
        for (let k = 3; k >= -3; k--) ctx.quadraticCurveTo((k * 26 + 13) * s, -122 * s, k * 26 * s - (k > -3 ? 0 : 0), -112 * s); ctx.closePath(); ctx.fill();
        if ((rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-78 * s, -112 * s); ctx.quadraticCurveTo(-70 * s, -168 * s, 0, -172 * s); ctx.quadraticCurveTo(70 * s, -168 * s, 78 * s, -112 * s); ctx.stroke(); }
        ctx.restore(); };
      // ---- árbol que crece (g 0..1)
      const tree = (x, y, s, g, fill, leafCol, la) => { if (g <= 0.01) return; ctx.save(); ctx.strokeStyle = fill; ctx.lineCap = "round"; const leaves = [], DM = 6;
        const br = (x0, y0, an, L, wd, d, id) => { const gg = C.clamp(g * (DM + 1.5) - d); if (gg <= 0) return; const sw = Math.sin(T * 0.8 + id) * 0.01 * d, x1 = x0 + Math.sin(an + sw) * L * gg, y1 = y0 - Math.cos(an + sw) * L * gg;
          ctx.lineWidth = wd; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo((x0 + x1) / 2 + (hsh(id) - 0.5) * L * 0.2, (y0 + y1) / 2, x1, y1); ctx.stroke();
          if (d >= 3) leaves.push([x1, y1, id, d]); if (d >= DM) return;
          br(x1, y1, an - 0.32 - 0.25 * hsh(id), L * 0.76, wd * 0.68, d + 1, id * 2 + 1); br(x1, y1, an + 0.3 + 0.25 * hsh(id + 3), L * 0.74, wd * 0.68, d + 1, id * 2 + 2); };
        br(x, y, 0, 92 * s, 11 * s, 0, 1);
        const lg = C.clamp((g - 0.62) / 0.38); if (lg > 0.01) { ctx.fillStyle = C.rgba(leafCol || [16, 22, 16], 1); leaves.forEach(([lx, ly, id, d]) => { const rr = (6 + 7 * hsh(id) + (d - 3) * 1.5) * s * lg; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.arc(lx + (hsh(id + k * 7) - 0.5) * 18 * s + Math.sin(T * 1.1 + id) * 1.5, ly + (hsh(id + k * 5) - 0.5) * 14 * s, rr, 0, 6.283); ctx.fill(); } }); }
        ctx.restore(); if (lg > 0.01 && la) leaves.forEach(([lx, ly, id], i) => { if (i % 5 === 0) C.glow(ctx, lx, ly, 20 * s, [255, 220, 150], 0.10 * la * lg); }); };
      // ---- paisaje exterior por capas. pal = {top, mid, hor, hor2}; devuelve el suelo
      const land = (cam, pal, o) => { o = o || {}; V.sky(ctx, [[0, pal.top], [0.55, pal.mid], [0.82, pal.hor], [1, pal.hor2]], 0, o.gy ?? 866);
        if (o.stars) D.stars(ctx, T, o.stars, 13, 180, 560, 0.002);
        let sx = 0, sy = 0; if (o.sun) { [sx, sy] = V.proj(cam, 0.05, o.sun[0], o.sun[1]); V.sun(ctx, sx, sy, 22, o.sun[2]); V.rays(ctx, sx, sy, T, 0.3 * o.sun[2], { n: 18, col: pal.hor2, seed: 5 }); }
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: (o.gy ?? 866) - 40, amp: o.amp || 120, freq: 0.002, seed: o.seed || 11, col: C.mixc(pal.hor, [30, 26, 40], 0.5), colB: C.mixc(pal.hor, [20, 18, 28], 0.7), rim: pal.hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, (o.gy ?? 866) - 46, 90, pal.hor, 0.35); });
        V.camLayer(ctx, cam, 0.5, () => { if (o.city) city((o.gy ?? 866) - 8, { seed: o.seed || 4, hmin: 60, hmax: 230, win: o.city, col: C.mixc(pal.hor, [8, 8, 12], 0.85) }); else V.treeline(ctx, { base: (o.gy ?? 866) - 8, col: C.mixc(pal.hor, [8, 8, 12], 0.86), h: 60, seed: (o.seed || 9) + 2, win: o.win ?? 0.3, noHouseIn: [700, 1200] }); V.haze(ctx, (o.gy ?? 866) - 6, 30, pal.hor, 0.2); });
        let yG; V.camLayer(ctx, cam, 1.0, () => { yG = V.ground(ctx, { y: o.gy ?? 866, amp: 4, seed: 3, col: o.gc || [12, 10, 14], colB: [2, 2, 3], rim: pal.hor2, rimA: 0.45, sunX: sx || 1500 }); if (o.grass !== false) V.grass(ctx, T, yG, -300, 2200, { n: 120, seed: 21, h: 14, col: "#050407", skip: (x) => x > 500 && x < 1420 }); });
        return { yG, sx, sy }; };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: cartas que guardamos; el cajón; cinco cartas
ST0 = """
      const shot = T < 10.8 ? 0 : (T < 18.6 ? 1 : 2);
      const LABELS = ["Mamá", "Amigo", "Maestra", "A ti", "Desconocido"];
      if (shot === 0) {
        // el cuarto de noche; tú junto a la ventana; las palabras que se escriben en la cabeza flotan
        const cam = { x: K([[-1, 40], [10.8, -10]]), y: 0, z: K([[-1, 1.0], [10.8, 1.08]]), fx: 960, fy: 820 };
        V.camLayer(ctx, cam, 1.0, () => { room({ view: (x, y, w, h) => nightView(x, y, w, h, 1), lv: [150, 170, 225], la: 0.9, lamp: 0.6 });
          fig(1240, 866, 330, { flip: true, look: 0.35, coat: "jacket", build: 1.08, fill: "#050407", rim: [170, 190, 240], rimA: 0.6, light: 1, glow: 0.2, seed: 1.7 });
          const W5 = [["gracias", 3.4], ["perdóname", 4.4], ["te extraño", 5.4], ["¿cómo estás?", 6.3], ["me importas", 7.3], ["lo siento", 8.2]];
          W5.forEach(([w, t0], i) => { const a = PL(t0, t0 + 0.8, 9.6 + i * 0.1, 10.6), ang = i * 1.05 + T * 0.08; label(w, 1120 + Math.cos(ang) * 200 - i * 22, 560 + Math.sin(ang) * 80 - (T - t0) * 6, 44, [240, 232, 255], 0.95 * a, true); }); });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 31, col: [190, 200, 240] });
        V.grade(ctx, { warm: 0.25, sun: [1300, 640], floorA: 0.5, cool: 0.3 });
        dip(P(10.2, 10.8));
      } else if (shot === 1) {
        // primer plano del cajón: se abre y adentro hay muchas cartas guardadas
        const op = P(11.6, 14.2), lift = P(18.0, 19.2);
        const cam = { x: 0, y: 0, z: K([[10.8, 1.0], [18.6, 1.12]]), fx: 960, fy: 620 };
        V.camLayer(ctx, cam, 1.0, () => { ctx.save(); const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#17100d"); g.addColorStop(1, "#070504"); ctx.fillStyle = g; ctx.fillRect(-400, -400, W + 800, H + 800);
          ctx.strokeStyle = "rgba(70,48,36,0.3)"; for (let i = 0; i < 20; i++) { ctx.lineWidth = 1.2; const y = 80 + i * 22; ctx.beginPath(); for (let x = 300; x <= 1620; x += 30) ctx.lineTo(x, y + 4 * V.fbm(x * 0.004 + i, i, 2)); ctx.stroke(); }
          // interior del cajón
          const dyO = 420 + op * 200; ctx.fillStyle = "#0b0807"; ctx.fillRect(560, 420, 800, op * 200 + 6);
          for (let i = 0; i < 16; i++) { const ex = 640 + (i % 8) * 92 + hsh(i) * 20, ey = 430 + Math.floor(i / 8) * 70 + op * 110 + hsh(i + 3) * 20; if (op > 0.05) envelope(ex, ey, 140, (hsh(i + 7) - 0.5) * 0.4, { a: op, lit: 0.45 + 0.3 * hsh(i), glow: 0.4 * PL(15, 17, 30, 31) }); }
          ctx.fillStyle = "#130e0c"; ctx.fillRect(540, dyO, 840, 190); ctx.strokeStyle = "rgba(255,200,150,0.12)"; ctx.lineWidth = 2; ctx.strokeRect(560, dyO + 20, 800, 150); ctx.fillStyle = "#4a3426"; ctx.fillRect(900, dyO + 88, 120, 12);
          C.glow(ctx, 960, 480 + op * 120, 420, [255, 190, 120], 0.25 * op); });
        label("PALABRAS QUE NUNCA SALIERON", 960, 300, 26, [255, 222, 186], PL(11.6, 12.4, 16.8, 17.6));
        V.motes(ctx, T, { n: 40, alpha: 0.35, cam: cam, seed: 33 });
        V.grade(ctx, { warm: 0.5, sun: [960, 500], floorA: 0.5, cool: 0.2 });
        dip(1 - P(10.8, 11.4)); dip(P(18.1, 18.6));
      } else {
        // las cinco cartas salen del cajón y flotan frente a la ventana; una se acerca: tal vez es la tuya
        const cam = { x: K([[18.6, -20], [28.7, 20]]), y: 0, z: K([[18.6, 1.0], [28.7, 1.1]]), fx: 960, fy: 800 };
        V.camLayer(ctx, cam, 1.0, () => { room({ view: (x, y, w, h) => nightView(x, y, w, h, 1, [16, 20, 40]), lv: [170, 185, 235], la: 0.9, drawer: 1, lamp: 0.5 });
          fig(1300, 866, 330, { flip: true, look: 0.55 * P(19.5, 21), coat: "jacket", build: 1.08, fill: "#050407", rim: [190, 200, 240], rimA: 0.65, light: 1, glow: 0.25, seed: 1.7 }); });
        for (let i = 0; i < 5; i++) { const t0 = 19.0 + i * 0.5, f = P(t0, t0 + 2.2), near = i === 2 ? P(25.0, 27.4) : 0;
          const ex = C.lerp(960, 600 + i * 180, f), ey = C.lerp(800, 470 + Math.abs(i - 2) * 46, f) + Math.sin(T * 1.2 + i) * 8;
          const [px, py] = V.proj(cam, 1, ex, ey); envelope(C.lerp(px, 960, near), C.lerp(py, 560, near), C.lerp(150, 300, near) * (0.3 + 0.7 * f), Math.sin(T * 0.8 + i) * 0.08 * (1 - near), { a: P(t0, t0 + 0.6) * (1 - 0.6 * P(25, 26) * (i === 2 ? 0 : 1)), lit: 0.8, glow: 0.8 + near, label: P(21.4, 22.4) > 0.5 ? LABELS[i] : "" }); }
        V.motes(ctx, T, { n: 50, alpha: 0.4, cam: cam, seed: 35, col: [200, 205, 240] });
        V.grade(ctx, { warm: 0.3, sun: [960, 560], floorA: 0.5, cool: 0.28 });
        dip(1 - P(18.6, 19.2));
      }
"""

# ---------------------------------------------------------------- CH1 para quien te crió
ST1 = """
      const shot = T < 7.4 ? 0 : (T < 17.6 ? 1 : (T < 25.2 ? 2 : 3));
      if (shot === 0) {
        const cam = { x: 0, y: K([[-1, 30], [7.4, -10]]), z: K([[-1, 1.0], [7.4, 1.06]]), fx: 960, fy: 560 };
        V.camLayer(ctx, cam, 1.0, () => { desk([255, 190, 120], 0.7);
          paper(960, 600, 760, 460, -0.025, { head: ["Querida mamá:", 3.3, 4.3, 56], sub: ["…o quien haya sido para ti esa persona", 4.8, 6.6, 34], lit: 0.9 }); });
        V.grade(ctx, { warm: 0.55, sun: [700, 300], floorA: 0.45, cool: 0.15 }); dip(P(6.9, 7.4));
      } else if (shot === 1) {
        // la cocina de noche: ella con las cuentas; tú, de niño, comiendo; ella te pasa su plato ("yo ya comí")
        const cam = { x: K([[7.4, -20], [17.6, 20]]), y: 0, z: K([[7.4, 1.26], [17.6, 1.34]]), fx: 960, fy: 866 };
        const push = P(13.4, 15.0);
        V.camLayer(ctx, cam, 1.0, () => { room({ wx: 380, wy: 330, ww: 300, wh: 280, curtains: false, desk: false, lv: [120, 140, 200], la: 0.5, view: (x, y, w, h) => nightView(x, y, w, h, 0.8), wall: [26, 20, 18] });
          // lámpara colgante y su cono
          ctx.strokeStyle = "#060505"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(960, -100); ctx.lineTo(960, 420); ctx.stroke(); ctx.fillStyle = "#0a0808"; ctx.beginPath(); ctx.moveTo(920, 450); ctx.lineTo(960, 418); ctx.lineTo(1000, 450); ctx.closePath(); ctx.fill();
          C.cone(ctx, 960, 452, 720, 70, 520, 0.24, 1); C.glow(ctx, 960, 452, 70, [255, 210, 150], 0.9); C.glow(ctx, 960, 720, 360, [255, 180, 110], 0.3);
          // mesa
          ctx.fillStyle = "#0c0908"; ctx.fillRect(690, 718, 540, 16); ctx.fillRect(710, 734, 16, 140); ctx.fillRect(1194, 734, 16, 140);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = "rgba(255,190,120,0.4)"; ctx.fillRect(690, 718, 540, 2); ctx.restore();
          // cuentas sobre la mesa
          for (let i = 0; i < 4; i++) { ctx.save(); ctx.translate(1090 + i * 22, 712); ctx.rotate(-0.05 + i * 0.04); ctx.fillStyle = C.rgba([220, 205, 180], 0.85); ctx.fillRect(-26, -4, 52, 4); ctx.restore(); }
          // platos
          const ox = C.lerp(1040, 870, push); ctx.fillStyle = "#d9cdb8"; ctx.beginPath(); ctx.ellipse(820, 714, 42, 6, 0, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.ellipse(ox, 714, 42, 6, 0, 0, 6.283); ctx.fill();
          // tú de niño (izquierda, mirando a la derecha) y ella (derecha, mirando a la izquierda)
          fig(770, 866, 215, { look: 0.15, hunch: 0.25, hair: "short", coat: "jacket", build: 0.95, fill: "#070506", rim: [255, 200, 140], rimA: 0.75, light: 1, glow: 0.2, seed: 3.1 });
          fig(1160, 866, 345, { flip: true, hunch: 0.55 * (1 - push * 0.6), hair: "bun", coat: "long", build: 0.95, fill: "#070506", rim: [255, 200, 140], rimA: 0.75, light: 1, glow: 0.2, seed: 4.2 }); });
        V.motes(ctx, T, { n: 40, alpha: 0.4, cam: cam, seed: 41, col: [255, 200, 150] });
        V.grade(ctx, { warm: 0.6, sun: [960, 460], floorA: 0.55, cool: 0.2 });
        dip(1 - P(7.4, 8.0)); dip(P(17.1, 17.6));
      } else if (shot === 2) {
        // madrugada: ella sale a trabajar caminando bajo los postes; le dolía y se levantaba igual
        const cam = { x: K([[17.6, -60], [25.2, 40]]), y: 0, z: K([[17.6, 1.0], [25.2, 1.08]]), fx: 960, fy: 866 };
        const pal = { top: [14, 18, 36], mid: [50, 54, 84], hor: [170, 130, 140], hor2: [255, 190, 150] };
        const L = land(cam, pal, { sun: [1500, 860, 0.35], win: 0.5, seed: 21 });
        V.camLayer(ctx, cam, 1.0, () => { V.pole(ctx, 300, L.yG(300) + 8, 520, { lean: -0.01, rim: pal.hor2, rimA: 0.4 }); V.pole(ctx, 1640, L.yG(1640) + 8, 520, { lean: 0.01, rim: pal.hor2, rimA: 0.4 }); V.wires(ctx, T, 280, 1660, 360, 60, { n: 2, w: 2 });
          const x0 = 640, x = x0 + (T - 17.6) * 48, h = 320; V.longShadow(ctx, x, 866, 240, 0.4, -1);
          fig(x, 866, h, { walk: (x - x0) / (h / 180 * 22.3), hunch: 0.35, hair: "bun", coat: "long", bag: true, build: 0.95, fill: "#050405", rim: pal.hor2, rimA: 0.7, light: 1, glow: 0.2, seed: 4.2 }); });
        label("CADA MADRUGADA", 960, 330, 26, [255, 226, 196], PL(18.6, 19.4, 23.8, 24.6));
        V.motes(ctx, T, { n: 50, alpha: 0.4, cam: cam, seed: 43 });
        V.grade(ctx, { warm: 0.45, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.25 });
        dip(1 - P(17.6, 18.2)); dip(P(24.7, 25.2));
      } else {
        // tú, hoy: junto a la ventana al amanecer, con la carta en la mesa; "díselo hoy": el sobre brilla
        const k = P(26, 40);
        const cam = { x: K([[25.2, 30], [45.5, -20]]), y: 0, z: K([[25.2, 1.0], [45.5, 1.12]]), fx: 960, fy: 800 };
        V.camLayer(ctx, cam, 1.0, () => { room({ view: (x, y, w, h) => dawnView(x, y, w, h, k), lv: C.mixc([170, 160, 200], [255, 200, 140], k), la: 0.6 + 0.5 * k, lamp: 0.4 * (1 - k) });
          envelope(900, 756, 110, -0.08, { lit: 0.7 + 0.3 * k, label: "Mamá", glow: P(40.6, 42.0) });
          fig(1240, 866, 330, { flip: true, look: 0.2 + 0.3 * k, hunch: 0.3 * (1 - P(31, 34)), coat: "jacket", build: 1.08, fill: "#050407", rim: C.mixc([180, 180, 220], [255, 205, 150], k), rimA: 0.7, light: 1, glow: 0.25, seed: 1.7 }); });
        V.motes(ctx, T, { n: 60, alpha: 0.45, cam: cam, seed: 45 });
        V.grade(ctx, { warm: 0.3 + 0.4 * k, sun: [960, 600], floorA: 0.5, cool: 0.2 });
        dip(1 - P(25.2, 25.8));
      }
"""

# ---------------------------------------------------------------- CH2 para el amigo que dejaste de ver
ST2 = """
      const shot = T < 6.4 ? 0 : (T < 15.6 ? 1 : (T < 28.2 ? 2 : 3));
      if (shot === 0) {
        const cam = { x: 0, y: K([[-1, 30], [6.4, -10]]), z: K([[-1, 1.0], [6.4, 1.06]]), fx: 960, fy: 560 };
        V.camLayer(ctx, cam, 1.0, () => { desk([255, 160, 110], 0.8); paper(960, 600, 760, 460, 0.02, { head: ["Querido amigo:", 4.9, 5.9, 56], lit: 0.9 }); });
        V.grade(ctx, { warm: 0.6, sun: [600, 300], floorA: 0.45, cool: 0.15 }); dip(P(5.9, 6.4));
      } else if (shot === 1) {
        // dos amigos caminan juntos al atardecer; los mensajes sin contestar; cada uno se va por su lado y cae la noche
        const sp = P(10.0, 15.0), nite = P(11.0, 15.2);
        const cam = { x: 0, y: 0, z: K([[6.4, 1.06], [10, 1.06], [15.6, 0.96]]), fx: 960, fy: 866 };
        const pal = { top: C.mixc([30, 26, 50], [8, 10, 22], nite), mid: C.mixc([110, 70, 90], [24, 28, 48], nite), hor: C.mixc([250, 150, 100], [70, 70, 100], nite), hor2: C.mixc([255, 200, 150], [120, 130, 170], nite) };
        const L = land(cam, pal, { sun: [960, C.lerp(830, 900, nite), 1 - nite], stars: 0.4 * nite, win: 0.2 + 0.6 * nite, seed: 31 });
        V.camLayer(ctx, cam, 1.0, () => { const h = 300, walking = sp < 0.02;
          const xa = 860 - sp * 420, xb = 1060 + sp * 420;
          const wa = walking ? (T * 40) / (h / 180 * 22.3) : (sp > 0.02 && sp < 0.98 ? (860 - xa) / (h / 180 * 22.3) : null);
          fig(xa, 866, h, { walk: wa, flip: sp > 0.02, hair: "short", coat: "jacket", build: 1.08, fill: "#050407", rim: pal.hor2, rimA: 0.7, light: 1, glow: 0.2, seed: 1.7 });
          fig(xb, 866, h * 0.97, { walk: walking ? (T * 40) / (h / 180 * 22.3) + 1.4 : (sp > 0.02 && sp < 0.98 ? (xb - 1060) / (h / 180 * 22.3) : null), hair: "short", coat: "long", build: 1.0, fill: "#050407", rim: pal.hor2, rimA: 0.7, light: -1, glow: 0.2, seed: 5.5 }); });
        const B = [["¿Vamos el sábado?", 10.3], ["¿Todo bien?", 12.1]];
        B.forEach(([tx, t0], i) => { const a = PL(t0, t0 + 0.5, 14.6, 15.4); if (a <= 0.01) return; ctx.save(); ctx.globalAlpha = a; const x = 1180, y = 380 + i * 96; ctx.font = "400 32px Inter, sans-serif"; const w = ctx.measureText(tx).width + 44;
          ctx.fillStyle = "rgba(40,90,190,0.88)"; ctx.beginPath(); ctx.roundRect(x - w / 2, y - 30, w, 60, 28); ctx.fill(); ctx.fillStyle = "#eef1f7"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(tx, x, y);
          ctx.font = "400 20px Inter, sans-serif"; ctx.fillStyle = "rgba(230,235,245,0.65)"; ctx.textAlign = "right"; ctx.fillText("Visto", x + w / 2, y + 46); ctx.restore(); });
        label("Y DE PRONTO, AÑOS", 960, 330, 26, [235, 230, 255], PL(13.6, 14.4, 15.0, 15.6));
        V.motes(ctx, T, { n: 50, alpha: 0.4, cam: cam, seed: 51 });
        V.grade(ctx, { warm: 0.5 * (1 - nite), sun: [L.sx, L.sy], floorA: 0.55, cool: 0.2 + 0.15 * nite });
        dip(1 - P(6.4, 7.0)); dip(P(15.1, 15.6));
      } else if (shot === 2) {
        // el teléfono en el escritorio, de noche: escribes algo, casi lo mandas, lo borras; las dudas alrededor
        const cam = { x: 0, y: 0, z: K([[15.6, 1.0], [28.2, 1.08]]), fx: 960, fy: 560 };
        V.camLayer(ctx, cam, 1.0, () => { desk([110, 140, 200], 0.4);
          phone(960, 545, 1.0, { name: "Beto", msgs: [["¿Vamos el sábado?", 1, 150, 1, "hace 3 años"], ["¿Todo bien?", 1, 260, 1, "Visto"]], typing: typed("jaja, mira esto", 16.6, 18.4, 19.8, 20.6) }); });
        const DU = [["ya es tarde", 21.6, 620, 400], ["le va a parecer raro", 24.0, 1300, 520], ["tampoco escribió", 26.0, 620, 680]];
        DU.forEach(([w, t0, x, y]) => label(w, x, y, 42, [210, 220, 250], 0.9 * PL(t0, t0 + 0.6, 27.4, 28.1), true));
        V.grade(ctx, { warm: 0.1, sun: [960, 560], floorA: 0.45, cool: 0.3 });
        dip(1 - P(15.6, 16.2)); dip(P(27.7, 28.2));
      } else {
        // dos colinas separadas por neblina: la distancia parece enorme; la neblina se va y el camino es corto; "me acordé de ti" cruza
        const clr = P(31.0, 34.4), fly = P(35.3, 37.8), turn = P(37.8, 38.4), dawn = P(29, 41);
        const cam = { x: 0, y: 0, z: K([[28.2, 0.94], [34.4, 1.0], [41.7, 1.06]]), fx: 960, fy: 866 };
        const pal = { top: C.mixc([10, 14, 30], [30, 40, 80], dawn), mid: C.mixc([30, 34, 60], [120, 100, 130], dawn), hor: C.mixc([80, 80, 120], [250, 170, 120], dawn), hor2: C.mixc([140, 150, 190], [255, 214, 160], dawn) };
        V.sky(ctx, [[0, pal.top], [0.55, pal.mid], [0.82, pal.hor], [1, pal.hor2]], 0, 866);
        const [sx, sy] = V.proj(cam, 0.05, 960, C.lerp(900, 760, dawn)); V.sun(ctx, sx, sy, 22, dawn); V.rays(ctx, sx, sy, T, 0.3 * dawn, { n: 18, col: pal.hor2, seed: 7 });
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 830, amp: 90, freq: 0.002, seed: 61, col: C.mixc(pal.hor, [30, 26, 40], 0.5), colB: C.mixc(pal.hor, [20, 18, 28], 0.7), rim: pal.hor2, rimA: 0.25, sunX: sx }); });
        V.camLayer(ctx, cam, 1.0, () => {
          const xa = C.lerp(560, 790, clr), xb = C.lerp(1360, 1130, clr);
          const cliff = (xe, dir) => { ctx.fillStyle = "#07060a"; ctx.beginPath(); const far = dir > 0 ? -900 : W + 900, edge = xe + dir * 70; ctx.moveTo(far, 1200); ctx.lineTo(far, 866);
            for (let k = 0; k <= 60; k++) { const x = C.lerp(far, edge, k / 60); ctx.lineTo(x, 866 + 3 * V.fbm(x * 0.02, 5, 2)); }
            for (let y = 866; y <= 1200; y += 14) ctx.lineTo(edge - dir * (14 * V.fbm(y * 0.03 + xe, 6, 2) + (y - 866) * 0.12), y); ctx.closePath(); ctx.fill();
            ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(pal.hor2, 0.35); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(far, 866); ctx.lineTo(edge, 866); ctx.stroke(); ctx.restore(); };
          { const vg = ctx.createLinearGradient(0, 866, 0, 1080); vg.addColorStop(0, C.rgba(C.mixc(pal.hor, [20, 18, 30], 0.35), 1)); vg.addColorStop(1, C.rgba(C.mixc(pal.hor, [10, 8, 16], 0.75), 1)); ctx.fillStyle = vg; ctx.fillRect(-900, 860, W + 1800, 400); }
          cliff(xa, 1); cliff(xb, -1);
          const gap = 1 - clr; if (gap > 0.01) { ctx.save(); for (let i = 0; i < 14; i++) { const fx = C.lerp(xa + 60, xb - 60, (i + 0.5) / 14) + Math.sin(T * 0.4 + i) * 20, fy = 760 + 70 * hsh(i) + Math.sin(T * 0.3 + i * 2) * 10, r = 90 + 50 * hsh(i + 3);
            const g2 = ctx.createRadialGradient(fx, fy, 0, fx, fy, r); g2.addColorStop(0, C.rgba(C.mixc(pal.hor2, [210, 210, 230], 0.4), 0.45 * gap)); g2.addColorStop(1, C.rgba(pal.hor2, 0)); ctx.fillStyle = g2; ctx.fillRect(fx - r, fy - r, 2 * r, 2 * r); } ctx.restore(); }
          if (clr > 0.6) { ctx.save(); ctx.globalAlpha = (clr - 0.6) / 0.4; ctx.strokeStyle = "#07060a"; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(xa + 60, 868); ctx.quadraticCurveTo(960, 900, xb - 60, 868); ctx.stroke(); ctx.lineWidth = 2; for (let x = xa + 70; x < xb - 60; x += 20) { ctx.beginPath(); ctx.moveTo(x, 880); ctx.lineTo(x, 846); ctx.stroke(); } ctx.beginPath(); ctx.moveTo(xa + 60, 846); ctx.quadraticCurveTo(960, 872, xb - 60, 846); ctx.stroke(); ctx.restore(); }
          fig(xa, 866, 290, { hair: "short", coat: "jacket", build: 1.08, fill: "#040306", rim: pal.hor2, rimA: 0.7, light: 1, glow: 0.2, seed: 1.7, hunch: 0.3 * (1 - clr) });
          fig(xb, 866, 282, { flip: turn < 0.5, hair: "short", coat: "long", build: 1.0, fill: "#040306", rim: pal.hor2, rimA: 0.7, light: -1, glow: 0.2, seed: 5.5 }); });
        label("LA DISTANCIA", 960, 560, 26, [235, 235, 255], PL(30.4, 31.2, 32.6, 33.4));
        if (fly > 0.01 && fly < 0.999) { const [ax, ay] = V.proj(cam, 1, 800, 640), [bx, by] = V.proj(cam, 1, 1120, 640); const x = C.lerp(ax, bx, fly), y = C.lerp(ay, by, fly) - Math.sin(fly * 3.1416) * 120;
          label("me acordé de ti", x, y, 46, [255, 236, 210], 1, true); C.glow(ctx, x, y, 110, [255, 200, 140], 0.4); }
        V.motes(ctx, T, { n: 60, alpha: 0.45, cam: cam, seed: 53 });
        V.grade(ctx, { warm: 0.2 + 0.4 * dawn, sun: [sx, sy], floorA: 0.5, cool: 0.2 });
        dip(1 - P(28.2, 28.8));
      }
"""

# ---------------------------------------------------------------- CH3 para quien creyó en ti
ST3 = """
      const shot = T < 6.9 ? 0 : (T < 14.6 ? 1 : (T < 25.0 ? 2 : 3));
      if (shot === 0) {
        const cam = { x: 0, y: K([[-1, 30], [6.9, -10]]), z: K([[-1, 1.0], [6.9, 1.06]]), fx: 960, fy: 560 };
        V.camLayer(ctx, cam, 1.0, () => { desk([255, 214, 150], 0.9); paper(960, 600, 760, 460, -0.015, { head: ["Querida maestra:", 5.2, 6.3, 56], lit: 1 }); });
        V.grade(ctx, { warm: 0.6, sun: [600, 300], floorA: 0.45, cool: 0.12 }); dip(P(6.4, 6.9));
      } else if (shot === 1) {
        // el salón de clases: ella te devuelve un trabajo
        const hand2 = P(11.6, 13.6);
        const cam = { x: K([[6.9, 20], [14.6, 60]]), y: 0, z: K([[6.9, 1.22], [14.6, 1.3]]), fx: 960, fy: 866 };
        V.camLayer(ctx, cam, 1.0, () => { room({ wx: 300, wy: 300, ww: 360, wh: 380, curtains: false, desk: false, lv: [255, 214, 160], la: 1, wall: [30, 26, 22], view: (x, y, w, h) => dawnView(x, y, w, h, 0.85), skew: 420 });
          // pizarrón
          ctx.fillStyle = "#0d1410"; ctx.fillRect(760, 330, 620, 300); ctx.fillStyle = "#16110d"; ctx.fillRect(748, 320, 644, 12); ctx.fillRect(748, 628, 644, 12);
          ctx.strokeStyle = "rgba(230,235,225,0.35)"; ctx.lineWidth = 2; for (let i = 0; i < 5; i++) { ctx.beginPath(); for (let x = 800; x < 800 + 180 + hsh(i) * 300; x += 6) ctx.lineTo(x, 380 + i * 46 + 4 * Math.sin(x * 0.2 + i)); ctx.stroke(); }
          // pupitres al frente
          for (let i = 0; i < 3; i++) { const x = 560 + i * 380; ctx.fillStyle = "#0a0808"; ctx.fillRect(x - 70, 760, 140, 12); ctx.fillRect(x - 60, 772, 10, 100); ctx.fillRect(x + 50, 772, 10, 100); }
          fig(900, 866, 200, { look: 0.25, hair: "short", coat: "jacket", build: 0.95, fill: "#060506", rim: [255, 214, 160], rimA: 0.75, light: -1, glow: 0.2, seed: 3.1 });
          const xt = C.lerp(1280, 1100, P(7.4, 11.0)); fig(xt, 866, 312, { flip: true, walk: T > 7.4 && T < 11.0 ? (1280 - xt) / (312 / 180 * 22.3) : null, hair: "long", coat: "long", build: 0.92, fill: "#060506", rim: [255, 214, 160], rimA: 0.75, light: -1, glow: 0.2, seed: 6.6 });
          // la hoja pasa de su mano a la tuya
          const [hx, hy] = hand(xt, 866, 312, true), [kx, ky] = hand(900, 866, 200, false), px = C.lerp(hx - 18, kx + 16, hand2), py = C.lerp(hy - 30, ky - 16, hand2) - Math.sin(hand2 * 3.14) * 30;
          ctx.save(); ctx.translate(px, py); ctx.rotate(-0.2 + hand2 * 0.3); ctx.fillStyle = "#e6dccb"; ctx.fillRect(-22, -15, 44, 30); ctx.restore(); });
        V.motes(ctx, T, { n: 70, alpha: 0.5, cam: cam, seed: 61 });
        V.grade(ctx, { warm: 0.55, sun: [480, 480], floorA: 0.5, cool: 0.12 });
        dip(1 - P(6.9, 7.5)); dip(P(14.1, 14.6));
      } else if (shot === 2) {
        // la hoja de cerca: la frase en tinta roja; cinco palabras que brillan y se elevan como semillas
        const up = P(21.0, 24.4);
        const cam = { x: 0, y: 0, z: K([[14.6, 1.0], [25, 1.08]]), fx: 960, fy: 560 };
        V.camLayer(ctx, cam, 1.0, () => { desk([255, 214, 150], 0.7, { ox: 120 });
          paper(960, 590, 760, 470, 0.02, { lit: 1, pen: false, lines: [["Tarea 4 · Redacción", 0, 0.01], ["La ciudad donde vivo tiene muchas calles", 0, 0.01], ["y mucha gente que va de prisa...", 0, 0.01]], y0: 110, lh: 50, sz: 32 });
          const RED = [180, 36, 40], WS = ["tú", "puedes", "más", "que", "esto"];
          ctx.save(); ctx.translate(960, 590); ctx.rotate(0.02); ctx.font = 'italic 400 64px "EB Garamond", serif'; ctx.textBaseline = "alphabetic";
          const tw = WS.map((w) => ctx.measureText(w + " ").width), tot = tw.reduce((a, b) => a + b, 0); let x = -tot / 2;
          WS.forEach((w, i) => { const pr = C.prog(T, 14.8 + i * 0.26, 15.1 + i * 0.26), hl = PL(17.2 + i * 0.16, 17.6 + i * 0.16, 40, 41);
            const yy = 120 - up * (430 + 70 * hsh(i)), xx = x + up * (i - 2) * 46;
            if (pr > 0.01) { if (hl > 0.01) C.glow(ctx, xx + tw[i] / 2, yy - 18, 70 + 30 * up, [255, 200, 120], 0.35 * hl); ctx.save(); ctx.beginPath(); ctx.rect(xx - 4, yy - 70, tw[i] * pr + 4, 100); ctx.clip();
              ctx.fillStyle = C.rgba(C.mixc(RED, [255, 220, 160], up), 1); ctx.fillText(w, xx, yy); ctx.restore(); }
            x += tw[i]; });
          ctx.strokeStyle = C.rgba(RED, 0.9 * (1 - up)); ctx.lineWidth = 3; ctx.beginPath(); const ul = C.prog(T, 16.0, 16.6); ctx.moveTo(-tot / 2, 138); ctx.quadraticCurveTo(0, 146, -tot / 2 + tot * ul, 134); if (ul > 0.01) ctx.stroke();
          ctx.restore(); });
        V.motes(ctx, T, { n: 50, alpha: 0.4, cam: cam, seed: 63 });
        V.grade(ctx, { warm: 0.55, sun: [700, 300], floorA: 0.45, cool: 0.12 });
        dip(1 - P(14.6, 15.1)); dip(P(24.5, 25.0));
      } else {
        // los años difíciles: caminas con esa frase como una luz; la semilla cae, brota y se hace árbol; tú bajo su sombra
        const grow = P(29.0, 37.0), dawn = P(29, 40);
        const cam = { x: K([[25, -80], [33, 0]]), y: 0, z: K([[25, 1.0], [43.6, 1.1]]), fx: 960, fy: 866 };
        const pal = { top: C.mixc([10, 12, 24], [40, 60, 100], dawn), mid: C.mixc([30, 30, 48], [150, 130, 140], dawn), hor: C.mixc([70, 70, 90], [255, 190, 130], dawn), hor2: C.mixc([120, 120, 150], [255, 224, 170], dawn) };
        const L = land(cam, pal, { sun: [1460, 780, dawn], stars: 0.5 * (1 - dawn), seed: 41, win: 0.3 * (1 - dawn) });
        rain(140, 0.6 * (1 - P(28, 30)), 71, 0.18);
        V.camLayer(ctx, cam, 1.0, () => { const x0 = 520, x = C.lerp(x0, 760, P(25, 29.5)), h = 300;
          const [hx, hy] = hand(x, 866, h, false);
          fig(x, 866, h, { walk: T < 29.5 ? (x - x0) / (h / 180 * 22.3) : null, hunch: 0.6 * (1 - dawn), look: 0.4 * P(34, 37), hair: "short", coat: "jacket", build: 1.08, fill: "#040306", rim: pal.hor2, rimA: 0.7, light: 1, glow: 0.2, seed: 1.7 });
          // la luz que llevabas: cae como semilla en el suelo frente a ti
          const fall2 = P(29.0, 30.4), sxp = C.lerp(hx + 10, 1060, fall2), syp = C.lerp(hy, 866, fall2) - Math.sin(fall2 * 3.1416) * 60;
          if (grow < 0.15) { C.glow(ctx, sxp, syp, 40, [255, 210, 140], 0.8); C.glow(ctx, sxp, syp, 12, [255, 240, 200], 1); }
          tree(1120, 868, 1.45, grow, "#040306", [14, 18, 14], dawn); if (grow > 0.05 && grow < 0.9) C.glow(ctx, 1060, 860 - 200 * grow, 120, [255, 210, 150], 0.3 * (1 - grow)); });
        V.motes(ctx, T, { n: 70, alpha: 0.5, cam: cam, seed: 65 });
        V.grade(ctx, { warm: 0.2 + 0.4 * dawn, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.2 });
        dip(1 - P(25, 25.5));
      }
"""

# ---------------------------------------------------------------- CH4 para quien te lastimó
ST4 = """
      const shot = T < 6.2 ? 0 : (T < 14.9 ? 1 : (T < 29.4 ? 2 : 3));
      if (shot === 0) {
        const cam = { x: 0, y: K([[-1, 30], [6.2, -10]]), z: K([[-1, 1.0], [6.2, 1.06]]), fx: 960, fy: 560 };
        V.camLayer(ctx, cam, 1.0, () => { desk([130, 150, 190], 0.5, { rain: 1 }); paper(960, 600, 760, 460, 0.015, { head: ["A ti, que me fallaste:", 4.0, 5.4, 54], lit: 0.7, tint: [210, 210, 214] }); });
        V.grade(ctx, { warm: 0.1, sun: [600, 300], floorA: 0.45, cool: 0.35 }); dip(P(5.7, 6.2));
      } else if (shot === 1) {
        // en un llano gris: la otra persona se aleja; tú no la sigues
        const cam = { x: 0, y: 0, z: K([[6.2, 1.0], [14.9, 1.1]]), fx: 960, fy: 866 };
        const pal = { top: [16, 18, 26], mid: [54, 58, 70], hor: [110, 114, 126], hor2: [170, 176, 190] };
        const L = land(cam, pal, { seed: 51, win: 0 });
        V.camLayer(ctx, cam, 1.0, () => { const x0 = 1130, x = x0 + (T - 6.2) * 26, h = 250 - (T - 6.2) * 7; fig(x, 866 - (250 - h) * 0.25, h, { walk: (x - x0) / (h / 180 * 22.3), hair: "short", coat: "long", build: 1.05, fill: C.rgba(C.mixc(pal.hor, [6, 6, 8], 0.75), 1), rim: pal.hor2, rimA: 0.35, light: 1, seed: 8.8 });
          fig(760, 866, 330, { hunch: 0.5, pockets: 1, hair: "short", coat: "jacket", build: 1.08, fill: "#040306", rim: pal.hor2, rimA: 0.55, light: 1, glow: 0.1, seed: 1.7 }); });
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 71, col: [200, 205, 220] });
        V.grade(ctx, { warm: 0, sun: [960, 800], floorA: 0.55, cool: 0.35 });
        dip(1 - P(6.2, 6.8)); dip(P(14.4, 14.9));
      } else if (shot === 2) {
        // cargas una piedra y das vueltas sobre el mismo surco; a lo lejos, la otra persona sigue con su vida en la luz
        const cam = { x: 0, y: K([[14.9, 0], [29.4, -20]]), z: K([[14.9, 1.0], [29.4, 1.06]]), fx: 960, fy: 866 };
        const far = P(24.6, 27.0);
        const pal = { top: [14, 16, 24], mid: [44, 48, 62], hor: C.mixc([96, 100, 116], [190, 150, 120], far * 0.5), hor2: C.mixc([150, 156, 176], [255, 200, 150], far * 0.6) };
        const L = land(cam, pal, { seed: 53, win: 0.4 * far, sun: [1500, 850, 0.6 * far] });
        V.camLayer(ctx, cam, 1.0, () => {
          // el surco: elipse gastada en el suelo
          ctx.save(); ctx.strokeStyle = "rgba(0,0,0,0.6)"; ctx.lineWidth = 10; ctx.beginPath(); ctx.ellipse(960, 880, 300, 26, 0, 0, 6.283); ctx.stroke(); ctx.strokeStyle = C.rgba(pal.hor2, 0.15); ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(960, 876, 300, 24, 0, Math.PI, 6.283); ctx.stroke(); ctx.restore();
          const ph = (T - 14.9) * 0.42, ang = ph * 1.0, x = 960 + Math.cos(ang) * 300, yy = 880 + Math.sin(ang) * 26 - 12, dir = -Math.sin(ang) >= 0, h = 300 + Math.sin(ang) * 14;
          const back = dir ? -1 : 1, s = h / 180;
          fig(x, yy, h, { walk: ph * 300 / (h / 180 * 22.3), flip: !dir, hunch: 0.9, hair: "short", coat: "jacket", build: 1.08, fill: "#040306", rim: pal.hor2, rimA: 0.55, light: 1, glow: 0.1, seed: 1.7 });
          // la piedra en la espalda
          const bx = x + back * 24 * s, by = yy - 120 * s; ctx.save(); ctx.fillStyle = "#08070a"; ctx.beginPath(); for (let i = 0; i <= 24; i++) { const a = i / 24 * 6.283, r = 40 * s * (1 + 0.15 * V.fbm(a * 1.4, 9, 2)); i ? ctx.lineTo(bx + Math.cos(a) * r, by + Math.sin(a) * r * 0.9) : ctx.moveTo(bx + Math.cos(a) * r, by + Math.sin(a) * r * 0.9); } ctx.closePath(); ctx.fill();
          ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(pal.hor2, 0.3); ctx.lineWidth = 1.5; ctx.stroke(); ctx.restore(); });
        V.camLayer(ctx, cam, 0.45, () => { if (far > 0.01) { const x0 = 1300, x = x0 + (T - 24.6) * 14; fig(x, 858, 120, { walk: (x - x0) / (120 / 180 * 22.3), hair: "short", coat: "long", fill: C.rgba(C.mixc(pal.hor, [10, 8, 10], 0.7), far), rim: pal.hor2, rimA: 0.5 * far, light: 1, seed: 8.8 }); } });
        const RE = [["lo que pasó", 18.4, 640, 420], ["lo que debí decir", 20.9, 1280, 470], ["lo que debiste hacer", 22.7, 680, 560]];
        RE.forEach(([w, t0, x, y]) => label(w, x, y, 42, [220, 224, 240], 0.9 * PL(t0, t0 + 0.6, 24.4, 25.2), true));
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 73, col: [200, 205, 220] });
        V.grade(ctx, { warm: 0.3 * far, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.3 });
        dip(1 - P(14.9, 15.5)); dip(P(28.9, 29.4));
      } else {
        // te detienes; la piedra se rompe en papeles que se vuelven aves; te enderezas y amanece
        const brk = P(37.6, 39.2), dawn = P(36, 44), up = P(38.4, 41);
        const cam = { x: 0, y: 0, z: K([[29.4, 1.12], [37, 1.04], [44, 0.98]]), fx: 960, fy: 866 };
        const pal = { top: C.mixc([14, 16, 24], [36, 50, 90], dawn), mid: C.mixc([44, 48, 62], [150, 120, 140], dawn), hor: C.mixc([96, 100, 116], [255, 180, 120], dawn), hor2: C.mixc([150, 156, 176], [255, 220, 170], dawn) };
        const L = land(cam, pal, { seed: 55, sun: [1250, C.lerp(900, 760, dawn), dawn], win: 0.2 });
        V.camLayer(ctx, cam, 1.0, () => { const h = 320, s = h / 180, x = 900; V.longShadow(ctx, x, 866, 260, 0.5 * dawn, -1);
          fig(x, 866, h, { hunch: 0.9 * (1 - up), look: 0.45 * up, hair: "short", coat: "jacket", build: 1.08, fill: "#040306", rim: pal.hor2, rimA: 0.7, light: 1, glow: 0.2 + 0.2 * dawn, seed: 1.7 });
          if (brk < 0.3) { const bx = x - 24 * s, by = 866 - 120 * s, a = 1 - brk / 0.3; ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = "#08070a"; ctx.beginPath(); for (let i = 0; i <= 24; i++) { const an = i / 24 * 6.283, r = 40 * s * (1 + 0.15 * V.fbm(an * 1.4, 9, 2)); i ? ctx.lineTo(bx + Math.cos(an) * r, by + Math.sin(an) * r * 0.9) : ctx.moveTo(bx + Math.cos(an) * r, by + Math.sin(an) * r * 0.9); } ctx.closePath(); ctx.fill(); ctx.restore(); } });
        if (brk > 0.01) { const r = C.rng(81); const [ox, oy] = V.proj(cam, 1, 860, 650);
          for (let i = 0; i < 26; i++) { const d = r(), an = -0.6 - r() * 1.6, sp = 280 + r() * 600, q = C.clamp((T - 37.8 - d * 0.6) / 4.5);
            if (q <= 0) continue; const pos = (qq) => [ox + Math.cos(an) * sp * qq + 300 * qq * qq, oy + Math.sin(an) * sp * qq * 0.8 - 200 * qq * qq];
            const a = pos(q), b = pos(C.clamp(q - 1 / 30 / 4.5)); if (q < 0.18) { ctx.save(); ctx.translate(a[0], a[1]); ctx.rotate(r() * 6); ctx.fillStyle = "rgba(225,214,196,0.9)"; ctx.fillRect(-9, -6, 18, 12); ctx.restore(); }
            else V.bird(ctx, a[0], a[1], 0.45 + 0.3 * d, T * 12 + i, { fill: "#08070a", vx: a[0] - b[0], vy: a[1] - b[1] }); } }
        V.motes(ctx, T, { n: 60, alpha: 0.45 * dawn, cam: cam, seed: 75 });
        V.grade(ctx, { warm: 0.5 * dawn, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.3 * (1 - dawn) + 0.12 });
        dip(1 - P(29.4, 30));
      }
"""

# ---------------------------------------------------------------- CH5 para un desconocido
ST5 = """
      const shot = T < 5.2 ? 0 : (T < 25.4 ? 1 : 2);
      if (shot === 0) {
        const cam = { x: 0, y: K([[-1, 30], [5.2, -10]]), z: K([[-1, 1.0], [5.2, 1.06]]), fx: 960, fy: 560 };
        V.camLayer(ctx, cam, 1.0, () => { desk([255, 170, 100], 0.55, { rain: 1 }); paper(960, 600, 760, 460, -0.02, { head: ["Querido desconocido:", 3.5, 4.9, 54], lit: 0.85 }); });
        V.grade(ctx, { warm: 0.35, sun: [600, 300], floorA: 0.45, cool: 0.25 }); dip(P(4.7, 5.2));
      } else if (shot === 1) {
        // noche de lluvia en una parada de camión; tú, encorvado; alguien llega con paraguas, te lo da y se va bajo el agua
        const cam = { x: K([[5.2, 40], [25.4, 80]]), y: 0, z: K([[5.2, 1.14], [16, 1.22], [25.4, 1.18]]), fx: 960, fy: 866 };
        const pal = { top: [6, 8, 16], mid: [20, 24, 40], hor: [60, 56, 76], hor2: [150, 140, 160] };
        V.sky(ctx, [[0, pal.top], [0.6, pal.mid], [1, pal.hor]], 0, 866);
        V.camLayer(ctx, cam, 0.2, () => { city(850, { seed: 9, hmin: 80, hmax: 260, win: 0.35, col: C.mixc(pal.hor, [10, 10, 18], 0.7) }); V.haze(ctx, 850, 160, pal.hor, 0.45); });
        V.camLayer(ctx, cam, 1.0, () => { ctx.fillStyle = "#060608"; ctx.fillRect(-600, 866, W + 1200, 400);
          // reflejos en el piso mojado
          ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 40; i++) { const x = -200 + hsh(i) * 2300, y = 880 + hsh(i + 1) * 120; ctx.fillStyle = C.rgba([255, 180, 110], 0.05 + 0.05 * Math.sin(T * 3 + i)); ctx.fillRect(x, y, 40 + 60 * hsh(i + 2), 2); } ctx.restore();
          streetLamp(1380, 866, 500, 1);
          // la parada: techo, postes, banca, letrero
          ctx.fillStyle = "#08080b"; ctx.fillRect(540, 520, 520, 14); ctx.fillRect(560, 534, 10, 332); ctx.fillRect(1030, 534, 10, 332); ctx.fillRect(600, 760, 380, 10);
          ctx.fillStyle = "rgba(120,140,170,0.08)"; ctx.fillRect(570, 534, 460, 220);
          ctx.fillStyle = "#08080b"; ctx.fillRect(1150, 560, 6, 306); ctx.fillStyle = "#1a2a4a"; ctx.beginPath(); ctx.arc(1153, 560, 26, 0, 6.283); ctx.fill(); label("BUS", 1153, 561, 14, [230, 235, 245], 0.8);
          // tú, bajo la lluvia, junto a la parada
          const give = P(16.8, 18.0), gone = P(18.6, 24.2), me = [1180, 866, 300];
          fig(me[0], me[1], me[2], { flip: true, hunch: 0.95 - 0.35 * give, pockets: 1 - give, hair: "short", coat: "jacket", build: 1.05, fill: "#040306", rim: [255, 190, 120], rimA: 0.6, light: 1, glow: 0.15, seed: 1.7 });
          // el desconocido llega desde la izquierda (13–16.6), te da el paraguas y se va hacia la izquierda bajo la lluvia
          const xin = C.lerp(500, 1020, P(12.6, 16.4)), xs = gone > 0.001 ? C.lerp(1020, 200, gone) : xin, h = 316, walking = (T > 12.6 && T < 16.4) || (gone > 0.001 && gone < 0.999);
          if (T > 12.2 && xs > 140) { fig(xs, 866, h, { walk: walking ? (gone > 0.001 ? (1020 - xs) : (xs - 500)) / (h / 180 * 22.3) : null, flip: gone > 0.001, hair: "short", coat: "long", build: 1.02, fill: "#050407", rim: [255, 190, 120], rimA: 0.55, light: 1, glow: 0.1, seed: 9.9 });
            if (give < 0.5) { const [hx, hy] = hand(xs, 866, h, false); umbrella(hx, hy, 1.15, "#0a0a0e", [255, 190, 120], 0.45, 0.1 * Math.sin(T)); } }
          if (give >= 0.5) { const [hx, hy] = hand(me[0], me[1], me[2], true); umbrella(hx, hy, 1.15, "#0a0a0e", [255, 190, 120], 0.45, -0.05); } });
        rain(260, 1, 91, 0.1);
        V.motes(ctx, T, { n: 30, alpha: 0.3, cam: cam, seed: 81, col: [255, 190, 130] });
        V.grade(ctx, { warm: 0.25, sun: [1440, 380], floorA: 0.5, cool: 0.3 });
        dip(1 - P(5.2, 5.8)); dip(P(24.9, 25.4));
      } else {
        // la calle al amanecer: gente que pasa, cada quien con su luz; tú entre ellos; la lluvia se va
        const dawn = P(26, 40), stop = P(30, 35);
        const cam = { x: K([[25.4, -40], [42.6, 40]]), y: 0, z: K([[25.4, 1.0], [42.6, 1.1]]), fx: 960, fy: 866 };
        const pal = { top: C.mixc([10, 12, 24], [40, 56, 96], dawn), mid: C.mixc([30, 32, 50], [140, 120, 140], dawn), hor: C.mixc([80, 74, 96], [255, 180, 130], dawn), hor2: C.mixc([150, 140, 170], [255, 220, 170], dawn) };
        const L = land(cam, pal, { city: 0.5 * (1 - dawn) + 0.1, sun: [1480, C.lerp(900, 770, dawn), dawn], seed: 57, grass: false });
        rain(200, 0.8 * (1 - stop), 93, 0.1);
        V.camLayer(ctx, cam, 0.8, () => { for (let k = 0; k < 4; k++) { const x0 = 2100 + k * 420, x = x0 - (T - 25.4) * 70; if (x < -200 || x > W + 200) continue; const h = 150; fig(x, 862, h, { walk: (x0 - x) / (h / 180 * 22.3), flip: true, hair: ["short", "long", "bun", "short"][k], coat: k % 2 ? "long" : "jacket", fill: C.rgba(C.mixc(pal.hor, [8, 8, 10], 0.75), 1), rim: pal.hor2, rimA: 0.35, light: 1, seed: 11 + k }); C.glow(ctx, x + 4, 862 - h * 0.66, 18, [255, 200, 140], 0.5 * P(31.9, 33.0)); } });
        V.camLayer(ctx, cam, 1.0, () => { for (let k = 0; k < 4; k++) { const x0 = -250 - k * 380, x = x0 + (T - 25.4) * 95; if (x < -200 || x > W + 200 || Math.abs(x - 960) < 110) continue; const h = 290 - k * 8; fig(x, 866, h, { walk: (x - x0) / (h / 180 * 22.3), hair: ["long", "short", "bun", "short"][k], coat: k % 2 ? "jacket" : "long", build: 0.95 + 0.05 * k, bag: k === 1, fill: "#060507", rim: pal.hor2, rimA: 0.55, light: 1, glow: 0.12, seed: 21 + k });
            C.glow(ctx, x + 8, 866 - h * 0.66, 26, [255, 200, 140], 0.55 * P(31.9, 33.0)); }
          const h = 320; V.longShadow(ctx, 960, 866, 260, 0.5 * dawn, -1);
          fig(960, 866, h, { look: 0.25 * dawn, hair: "short", coat: "jacket", build: 1.08, fill: "#040306", rim: pal.hor2, rimA: 0.75, light: 1, glow: 0.3, seed: 1.7 });
          const [hx, hy] = hand(960, 866, h, false); umbrella(hx, hy, 1.15, "#0a0a0e", pal.hor2, 0.45, 0.04 - 0.3 * P(36, 38));
          C.glow(ctx, 968, 866 - h * 0.66, 40, [255, 210, 150], 0.8 * P(32.4, 34.0)); });
        V.motes(ctx, T, { n: 60, alpha: 0.45 * dawn, cam: cam, seed: 83 });
        V.grade(ctx, { warm: 0.5 * dawn, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.25 * (1 - dawn) + 0.1 });
        dip(1 - P(25.4, 26));
      }
"""

# ---------------------------------------------------------------- CH6 cierre
ST6 = """
      const shot = T < 11.4 ? 0 : (T < 17.4 ? 1 : (T < 24.9 ? 2 : 3));
      const LABELS = ["Mamá", "Amigo", "Maestra", "A ti", "Desconocido"];
      if (shot === 0) {
        // las cinco cartas sobre el escritorio; lo que dicen: gracias, te extraño, me importas, ya te solté
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [11.4, 1.08]]), fx: 960, fy: 600 };
        V.camLayer(ctx, cam, 1.0, () => { desk([255, 200, 140], 0.7);
          for (let i = 0; i < 5; i++) { const a = P(-0.6 + i * 0.3, 0.4 + i * 0.3); envelope(560 + i * 200, 520 + (i % 2) * 110, 210, (hsh(i) - 0.5) * 0.25, { a: a, lit: 0.85, label: LABELS[i], glow: 0.3 }); } });
        const WD = [["gracias", 5.4, 7.1], ["te extraño", 7.2, 8.4], ["me importas", 8.5, 9.5], ["ya te solté", 9.6, 11.0]];
        WD.forEach(([w, t0, t1]) => label(w, 960, 330, 64, [255, 236, 210], PL(t0, t0 + 0.4, t1, t1 + 0.4), true));
        V.grade(ctx, { warm: 0.55, sun: [700, 300], floorA: 0.45, cool: 0.15 });
        dip(P(10.9, 11.4));
      } else if (shot === 1) {
        // las cartas vuelven al cajón y se quedan esperando; el cajón se cierra
        const cl = P(15.2, 17.0);
        const cam = { x: 0, y: 0, z: K([[11.4, 1.0], [17.4, 1.06]]), fx: 960, fy: 620 };
        V.camLayer(ctx, cam, 1.0, () => { ctx.fillStyle = "#0d0907"; ctx.fillRect(-400, -400, W + 800, H + 800);
          const op = 1 - cl, dyO = 420 + op * 200; ctx.fillStyle = "#0b0807"; ctx.fillRect(560, 420, 800, op * 200 + 6);
          for (let i = 0; i < 5; i++) { const f = P(11.6 + i * 0.4, 12.8 + i * 0.4); envelope(C.lerp(600 + i * 180, 650 + i * 150, f), C.lerp(260, 480 + op * 100, f), 150, (hsh(i) - 0.5) * 0.3, { a: 1, lit: 0.6, label: LABELS[i], glow: 0.5 * op }); }
          ctx.fillStyle = "#130e0c"; ctx.fillRect(540, dyO, 840, 190); ctx.strokeStyle = "rgba(255,200,150,0.12)"; ctx.lineWidth = 2; ctx.strokeRect(560, dyO + 20, 800, 150); ctx.fillStyle = "#4a3426"; ctx.fillRect(900, dyO + 88, 120, 12);
          C.glow(ctx, 960, 480 + op * 120, 380, [255, 190, 120], 0.2 * op); });
        label("SE QUEDAN ESPERANDO", 960, 300, 26, [255, 222, 186], PL(15.0, 15.8, 16.8, 17.4));
        V.grade(ctx, { warm: 0.5, sun: [960, 500], floorA: 0.5, cool: 0.2 });
        dip(1 - P(11.4, 11.9)); dip(P(16.9, 17.4));
      } else if (shot === 2) {
        // no necesitas papel: el teléfono; escribes "Me acordé de ti" y lo envías
        const sent = P(23.0, 23.6);
        const cam = { x: 0, y: 0, z: K([[17.4, 1.0], [24.9, 1.08]]), fx: 960, fy: 560 };
        V.camLayer(ctx, cam, 1.0, () => { desk([255, 200, 140], 0.6);
          const tx = "Me acordé de ti.";
          phone(960, 545, 1.0, { name: "Mamá", msgs: [["¿Cómo has estado?", -1, 150, 1, "hace 2 meses"], [tx, 1, C.lerp(470, 270, sent), sent, sent > 0.9 ? "Entregado" : ""]], typing: sent > 0.5 ? "" : typed(tx, 19.0, 22.6) }); });
        V.grade(ctx, { warm: 0.45, sun: [700, 300], floorA: 0.45, cool: 0.15 });
        dip(1 - P(17.4, 17.9)); dip(P(24.4, 24.9));
      } else {
        // abres la ventana al amanecer; las cartas que todavía pueden llegar salen volando como aves; una se queda: piensa en una
        const k = P(25, 34), go = P(28.0, 33.0);
        const cam = { x: K([[24.9, 20], [42.2, -10]]), y: 0, z: K([[24.9, 1.0], [42.2, 1.12]]), fx: 960, fy: 800 };
        V.camLayer(ctx, cam, 1.0, () => { room({ view: (x, y, w, h) => dawnView(x, y, w, h, 0.4 + 0.6 * k), lv: [255, 205, 150], la: 0.8 + 0.4 * k, breeze: 1.5 * P(26, 28), drawer: 1 });
          envelope(1010, 756, 110, 0.06, { lit: 1, label: "", glow: P(31.1, 32.0) * (0.8 + 0.2 * Math.sin(T * 2)) });
          fig(1250, 866, 330, { flip: true, look: 0.4 * k, coat: "jacket", build: 1.08, fill: "#050407", rim: [255, 210, 160], rimA: 0.8, light: 1, glow: 0.3, seed: 1.7 }); });
        const r = C.rng(97); for (let i = 0; i < 14; i++) { const d = r(), q = C.clamp((T - 28 - d * 3.0) / 6.0); if (q <= 0) continue;
          const pos = (qq) => { const [x0, y0] = V.proj(cam, 1, 760 + d * 300, 760), [x1, y1] = V.proj(cam, 1, 820 + r() * 0 + d * 280, 440); return [C.lerp(x0, x1, Math.min(1, qq * 2.2)) + Math.max(0, qq - 0.45) * 900 * (0.6 + d), C.lerp(y0, y1, Math.min(1, qq * 2.2)) - Math.max(0, qq - 0.45) * 500 * (0.4 + d)]; };
          const a = pos(q), b = pos(C.clamp(q - 1 / 180)); if (q < 0.3) envelope(a[0], a[1], 90, Math.sin(T * 3 + i) * 0.3, { lit: 1, glow: 0.6 }); else V.bird(ctx, a[0], a[1], 0.7 + 0.35 * d, T * 10 + i, { fill: "#140f10", vx: a[0] - b[0], vy: a[1] - b[1] }); }
        V.motes(ctx, T, { n: 70, alpha: 0.5, cam: cam, seed: 99 });
        V.grade(ctx, { warm: 0.4 + 0.3 * k, sun: [960, 600], floorA: 0.5, cool: 0.12 });
        dip(1 - P(24.9, 25.4));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Cinco cartas<br>que nunca enviaste", 1.0, 9.6, "font-size:96px", "kick", "QUIET MIND")],
    1: [("I · Para quien te crió", 0.0, 6.6, "font-size:80px", None, None),
        ("Si todavía puedes,<br>díselo hoy.", 40.3, None, "font-size:86px; color:#fff0d8", None, None)],
    2: [("II · Para el amigo que dejaste de ver", 0.0, 6.0, "font-size:70px", None, None),
        ("Un “me acordé de ti”<br>no necesita permiso.", 35.0, None, "font-size:82px; color:#fff0d8", None, None)],
    3: [("III · Para quien creyó en ti", 0.0, 6.6, "font-size:80px", None, None),
        ("Cuida tus palabras. Alguien puede<br>estar construyéndose con ellas.", 37.3, None, "font-size:70px; color:#fff0d8", None, None)],
    4: [("IV · Para quien te lastimó", 0.0, 5.8, "font-size:80px", None, None),
        ("Te suelto.<br>No por ti. Por mí.", 38.0, None, "font-size:88px; color:#fff0d8", None, None)],
    5: [("V · Para un desconocido", 0.0, 4.8, "font-size:80px", None, None),
        ("Nunca vas a saber cuántas vidas tocas.<br>Pero sí puedes decidir cómo las tocas.", 35.6, None, "font-size:62px; color:#fff0d8", None, None)],
    6: [("No esperes las palabras perfectas.", 32.7, 35.0, "font-size:68px; color:#fff1de", None, None),
        ("Lo que no se dice,<br>no llega.", 35.1, None, "font-size:96px; color:#fff1de", "kick", "QUIET MIND")],
}
END_T = 40.6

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

_fix = {'las veces que dijiste "yo ya comí" para': 'las veces que dijiste "yo ya comí"', 'que a mí me alcanzara.': 'para que a mí me alcanzara.'}
CUES = [(a, b, _fix.get(t, t)) for a, b, t in _T['cues']]
