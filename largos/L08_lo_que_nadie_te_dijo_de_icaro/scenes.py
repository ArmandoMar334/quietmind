# L08 · "Lo que nadie te dijo de Ícaro" · plantilla P3 (la fábula, otra vez) · estética v2, 30 fps
# Mundo: mural antiguo / vasija de figuras negras: siluetas negras con borde de luz sobre cielos ocres y terracota,
# mar grabado con trazos, textura de estuco y greca arriba y abajo. Personajes siempre dentro de x 460–1460.
# Fuente: Ovidio, Metamorfosis VIII, 183–235 (ver fuentes.md).
import json as _json
_T = _json.load(open('/home/claude/vL08/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, M = window.MAR, A = window.AVE, V = window.V2, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const PL = (a, b, c, d) => P(a, b) * (1 - P(c, d));
      const K = (k) => D.keys(k, T), KC = (k) => D.kc(k, T);
      const hsh = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
      // ---- trazos de luz (como en L07)
      const curve = (x0, y0, x1, y1, bend, n) => { const pts = [], mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - bend; n = n || 40;
        for (let i = 0; i <= n; i++) { const q = i / n, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; pts.push([a * x0 + b * mx + c * x1, a * y0 + b * my + c * y1]); } return pts; };
      const glowLine = (pts, w, col, a, upto) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round";
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); };
      const node = (x, y, r, col, a) => { if (a <= 0.01) return; C.glow(ctx, x, y, r * 6, col, 0.45 * a); C.glow(ctx, x, y, r * 2.2, col, 0.7 * a);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(C.mixc(col, [255, 250, 240], 0.7), 0.95 * a); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); ctx.restore(); };
      const ring = (x, y, rx, ry, col, a, lw) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter";
        for (const [w, k] of [[(lw || 2) * 5, 0.1], [(lw || 2) * 2, 0.3], [lw || 2, 0.9]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = w; ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0, 0, 6.283); ctx.stroke(); }
        ctx.restore(); };
      const label = (txt, x, y, size, col, a, garamond) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; if (!garamond) ctx.letterSpacing = "0.22em"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      // ---- plumas y alas (figuras negras con borde de luz)
      const leaf = (x, y, L, ang, w) => { const c = Math.cos(ang), s = Math.sin(ang), px = -s * w, py = c * w;
        ctx.moveTo(x, y); ctx.quadraticCurveTo(x + c * L * 0.45 + px, y + s * L * 0.45 + py, x + c * L, y + s * L); ctx.quadraticCurveTo(x + c * L * 0.5 - px * 0.6, y + s * L * 0.5 - py * 0.6, x, y); };
      // ala vista de lado: hombro (sx,sy), largo R, ángulo del borde de ataque beta; plumas que crecen hacia la punta (como una flauta de pastor)
      const wingAt = (sx, sy, R, beta, o) => { o = o || {}; const N = o.n || 14, ce = Math.cos(beta), se = Math.sin(beta), back = (Math.cos(beta + 1.5708) < 0) ? 1.5708 : -1.5708;
        const lost = o.lost || 0, curl = o.curl ?? 0.35, upto = o.upto ?? 1, lit = o.rimA || 0, dir = o.light ?? 1;
        const path = (dx, dy) => { ctx.beginPath(); ctx.moveTo(sx + dx, sy + dy); ctx.lineTo(sx + dx + ce * R * 0.98, sy + dy + se * R * 0.98); ctx.lineTo(sx + dx + ce * R * 0.9 - se * 3, sy + dy + se * R * 0.9 + ce * 3); ctx.closePath();
          for (let i = 0; i < N; i++) { const q = (i + 0.6) / N; if (q > upto || hsh(i * 7.3 + (o.seed || 0)) < lost) continue;
            const L = R * (0.2 + 0.62 * q) * (o.flen || 1), fa = beta + back * (1 - curl * q) + (o.wob ? Math.sin(T * 9 + i) * 0.05 * o.wob : 0);
            leaf(sx + dx + ce * R * q, sy + dy + se * R * q, L, fa, 5 + 10 * q); } };
        ctx.save(); if (o.alpha != null) ctx.globalAlpha *= o.alpha;
        if (lit > 0.01) { ctx.fillStyle = C.rgba(o.rim || [255, 200, 140], lit); path(dir * 1.8, 1.2); ctx.fill(); }
        ctx.fillStyle = o.fill || "#07060a"; path(0, 0); ctx.fill(); ctx.restore(); };
      // persona volando, vista de lado (cuerpo horizontal). (x,y) centro del cuerpo; s escala (1 = 200 px de largo)
      const flyer = (x, y, s, o) => { o = o || {}; const ang = o.ang || 0, ph = o.ph ?? T * 5.2, fl = o.flip ? -1 : 1, lost = o.lost || 0, fill = o.fill || "#06050a";
        const legS = Math.sin(T * 2.2 + (o.seed || 0)) * 0.12 + (o.kick || 0) * Math.sin(T * 9) * 0.35;
        ctx.save(); ctx.translate(x, y); ctx.scale(fl * s, s); ctx.rotate(ang * fl);
        if (o.alpha != null) ctx.globalAlpha *= o.alpha;
        const amp = o.amp ?? 1, k = 0.15 + 0.99 * Math.sin(ph) * amp, beta = Math.PI + k, R = 118 * (0.72 + 0.28 * Math.abs(Math.sin(ph))) * (o.span || 1);
        const body = (dx, dy) => { ctx.beginPath();
          ctx.ellipse(34 + dx, dy, 36, 12.5, 0.04, 0, 6.283);                        // torso
          ctx.moveTo(88 + dx, -4 + dy); ctx.arc(78 + dx, -4 + dy, 10.5, 0, 6.283);     // cabeza
          ctx.moveTo(70 + dx, -8 + dy); ctx.lineTo(70 + dx, 4 + dy); ctx.lineTo(60 + dx, 6 + dy); ctx.lineTo(60 + dx, -8 + dy); ctx.closePath(); // cuello
          ctx.moveTo(4 + dx, -12 + dy); ctx.lineTo(-22 + dx, -9 + Math.sin(T * 7) * 2 + dy); ctx.lineTo(-18 + dx, 12 + dy); ctx.lineTo(6 + dx, 12 + dy); ctx.closePath(); // túnica
          for (const [sg, ph2] of [[1, 0], [-1, 1.4]]) { const a1 = 0.06 * sg + legS * (sg > 0 ? 1 : -1), kx = -40 * Math.cos(a1), ky = 40 * Math.sin(a1) + 3, a2 = a1 + 0.18 + 0.1 * sg;
            const ax = kx - 40 * Math.cos(a2), ay = ky + 40 * Math.sin(a2);
            ctx.moveTo(0 + dx, -6 + dy); ctx.lineTo(kx + dx, ky - 6 + dy); ctx.lineTo(ax + dx, ay - 3 + dy); ctx.lineTo(ax - 10 + dx, ay + 1 + dy); ctx.lineTo(ax + dx, ay + 3 + dy); ctx.lineTo(kx + dx, ky + 5 + dy); ctx.lineTo(0 + dx, 8 + dy); ctx.closePath(); }
          if (lost > 0.55 || o.arms) { const wv = Math.sin(T * 11) * 0.7 * (o.arms ?? 1); for (const sg of [0, 1]) { const aa = -1.9 + wv * (sg ? 1 : -1) + sg * 0.5, ex = 54 + Math.cos(aa) * 30, ey = -4 + Math.sin(aa) * 30;
            ctx.moveTo(54 + dx, -6 + dy); ctx.lineTo(ex + dx, ey + dy); ctx.lineTo(ex + Math.cos(aa + 0.5) * 26 + dx, ey + Math.sin(aa + 0.5) * 26 + dy); ctx.lineTo(ex + 3 + dx, ey + 5 + dy); ctx.lineTo(56 + dx, 2 + dy); ctx.closePath(); } } };
        const sx = 54, sy = -8, wo = { n: 18, lost: lost, fill: fill, rim: o.rim, rimA: o.rimA, light: -1, seed: o.seed || 0, wob: o.wob, curl: 0.42 };
        if (lost < 0.98) wingAt(sx - 8, sy + 2, R * 0.86, beta + 0.25, Object.assign({}, wo, { fill: C.rgba(C.mixc([6, 5, 10], o.far || [60, 40, 40], 0.25), 1), rimA: (o.rimA || 0) * 0.4 })); // ala lejana
        if ((o.rimA || 0) > 0.01) { ctx.fillStyle = C.rgba(o.rim || [255, 200, 140], o.rimA); body(-1.6, -1.6); ctx.fill(); }
        ctx.fillStyle = fill; body(0, 0); ctx.fill();
        if (o.wax) C.glow(ctx, sx, sy + 4, 46, [255, 170, 80], o.wax);
        if (lost < 0.98) wingAt(sx, sy, R, beta, wo);
        ctx.restore(); };
      // ala plegada para alguien de pie (V.figure): hombro aprox. en (x, y - 0.8 h)
      const foldWing = (x, y, h, g, o) => { if (g <= 0.01) return; o = o || {}; const fl = o.flip ? -1 : 1; ctx.save(); ctx.translate(x - fl * h * 0.02, y - h * 0.78); ctx.scale(fl, 1);
        wingAt(0, 0, h * 0.52 * g, Math.PI * 0.5 + 0.55 + (o.open || 0) * -1.7 + Math.sin(T * 1.3) * 0.02, { n: 13, fill: o.fill || "#06050a", rim: o.rim, rimA: o.rimA, light: -1, curl: 0.15, upto: o.upto ?? 1, flen: 0.9 }); ctx.restore(); };
      // ---- mar grabado: superficie + trazos horizontales tipo grabado + destellos
      const sea = (y0, top, bot, o) => { o = o || {}; const x0 = o.x0 ?? -800, x1 = o.x1 ?? W + 800; const yAt = (x) => y0 + (o.amp ?? 2.5) * Math.sin(x * 0.012 + T * 1.1) + (o.amp ?? 2.5) * 0.6 * Math.sin(x * 0.033 - T * 1.6);
        ctx.save(); ctx.beginPath(); ctx.moveTo(x0, H + 600); for (let x = x0; x <= x1; x += 12) ctx.lineTo(x, yAt(x)); ctx.lineTo(x1, H + 600); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0, 0, y0 + (o.depth || 260)); g.addColorStop(0, C.rgba(top, 1)); g.addColorStop(1, C.rgba(bot, 1)); ctx.fillStyle = g; ctx.fill();
        const r = C.rng(o.seed || 5), n = o.n || 230, lc = o.line || [255, 190, 130]; ctx.lineCap = "round";
        for (let i = 0; i < n; i++) { const q = Math.pow(r(), 1.5), y = y0 + 6 + q * (o.span || 200), x = x0 + r() * (x1 - x0) + Math.sin(T * 0.6 + i) * 6 * (0.3 + q), L = 10 + 46 * q, a = (o.lineA ?? 0.22) * (0.4 + 0.6 * Math.max(0, Math.sin(T * 1.2 + i * 1.7)));
          ctx.strokeStyle = C.rgba(lc, a); ctx.lineWidth = 0.8 + 1.4 * q; ctx.beginPath(); ctx.moveTo(x - L / 2, y); ctx.quadraticCurveTo(x - L / 4, y - 2 - 2 * q, x, y); ctx.quadraticCurveTo(x + L / 4, y + 2 + 2 * q, x + L / 2, y); ctx.stroke(); }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 1.6; ctx.beginPath(); for (let x = x0; x <= x1; x += 12) x === x0 ? ctx.moveTo(x, yAt(x)) : ctx.lineTo(x, yAt(x)); ctx.stroke(); }
        ctx.restore(); return yAt; };
      // camino de luz del sol sobre el mar
      const sunPath = (sx, y0, y1, col, a) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; const r = C.rng(41);
        for (let i = 0; i < 90; i++) { const q = Math.pow(r(), 1.3), y = y0 + q * (y1 - y0), w = (6 + 40 * q) * (0.4 + r()), x = sx + (r() - 0.5) * (40 + 260 * q) + Math.sin(T + i) * 5, tw = Math.max(0, Math.sin(T * 2.3 + i * 2.1));
          ctx.fillStyle = C.rgba(col, a * tw * (0.5 + 0.5 * q)); ctx.fillRect(x - w / 2, y, w, 1.2 + 1.6 * q); } ctx.restore(); };
      // galera de Minos (silueta) con farol
      const ship = (x, y, s, fill, lamp) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = fill;
        ctx.beginPath(); ctx.moveTo(-70, -8); ctx.quadraticCurveTo(-60, 10, -30, 12); ctx.lineTo(48, 12); ctx.quadraticCurveTo(70, 6, 82, -14); ctx.lineTo(60, -6); ctx.lineTo(-58, -6); ctx.quadraticCurveTo(-72, -18, -80, -22); ctx.closePath(); ctx.fill();
        ctx.fillRect(-2, -92, 4, 88); ctx.beginPath(); ctx.moveTo(-38, -86); ctx.quadraticCurveTo(0, -78, 38, -86); ctx.lineTo(34, -26); ctx.quadraticCurveTo(0, -18, -34, -26); ctx.closePath(); ctx.fill();
        for (let i = 0; i < 7; i++) ctx.fillRect(-44 + i * 14, 8, 2, 14); ctx.restore();
        if (lamp > 0.01) node(x + 78 * s, y - 18 * s, 2.6, [255, 120, 80], lamp); };
      // ---- acabado de mural: estuco, grabado, tinte ocre y greca arriba y abajo
      const plaster = () => { if (window.__plq) return window.__plq; const c = document.createElement("canvas"); c.width = 480; c.height = 270; const x = c.getContext("2d"), r = C.rng(808);
        x.fillStyle = "rgb(128,128,128)"; x.fillRect(0, 0, 480, 270);
        for (let i = 0; i < 2600; i++) { const v = 128 + (r() - 0.5) * 70; x.fillStyle = `rgba(${v},${v},${v},0.35)`; x.beginPath(); x.arc(r() * 480, r() * 270, 0.5 + r() * 3.5, 0, 6.283); x.fill(); }
        x.strokeStyle = "rgba(60,60,60,0.35)"; x.lineWidth = 0.6; for (let i = 0; i < 14; i++) { let px = r() * 480, py = r() * 270; x.beginPath(); x.moveTo(px, py); for (let k = 0; k < 9; k++) { px += (r() - 0.5) * 30; py += (r() - 0.3) * 18; x.lineTo(px, py); } x.stroke(); }
        window.__plq = c; return c; };
      const greca = (y, h, a) => { ctx.fillStyle = C.rgba([20, 12, 8], 0.85 * a); ctx.fillRect(0, y, W, h); ctx.strokeStyle = C.rgba([214, 150, 92], 0.55 * a); ctx.lineWidth = 2;
        const u = h * 0.7, m = (h - u) / 2; ctx.beginPath(); for (let x = -u; x < W + u; x += u * 1.6) { const yy = y + m; ctx.moveTo(x, yy + u); ctx.lineTo(x, yy); ctx.lineTo(x + u, yy); ctx.lineTo(x + u, yy + u * 0.66); ctx.lineTo(x + u * 0.33, yy + u * 0.66); ctx.lineTo(x + u * 0.33, yy + u * 0.33); ctx.lineTo(x + u * 0.66, yy + u * 0.33); ctx.moveTo(x, yy + u); ctx.lineTo(x + u * 1.6, yy + u); } ctx.stroke(); };
      const mural = (o) => { o = o || {}; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
        ctx.globalCompositeOperation = "soft-light"; ctx.fillStyle = C.rgba([214, 140, 70], o.tint ?? 0.32); ctx.fillRect(0, 0, W, H);
        ctx.globalCompositeOperation = "overlay"; ctx.globalAlpha = o.plaster ?? 0.5; ctx.drawImage(plaster(), 0, 0, W, H); ctx.globalAlpha = 1;
        ctx.globalCompositeOperation = "multiply"; ctx.fillStyle = "rgba(40,24,14,0.12)"; for (let y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 1);
        ctx.globalCompositeOperation = "source-over"; greca(0, 26, 0.9); greca(H - 26, 26, 0.9); ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 la fábula completa: Creta de noche, las alas, la advertencia, el vuelo y la caída
ST0 = """
      const shotB = T > 22.9;           // A: terraza en Creta (0–22.9) · B: el vuelo sobre el mar (22.9–fin)
      dip(0); // (marcador)
      if (!shotB) {
        const dawn = P(15.5, 22.5);
        const cam = { x: K([[-1, -30], [15, 20], [22.9, 40]]) + Math.sin(T * 0.31) * 3, y: K([[-1, -4], [22.9, -10]]), z: K([[-1, 1.04], [8, 1.12], [15, 1.06], [22.9, 1.0]]), fx: 960, fy: 864 };
        const top = C.mixc([10, 6, 10], [34, 18, 22], dawn), mid = C.mixc([40, 22, 22], [110, 52, 36], dawn), hor = C.mixc([92, 50, 36], [226, 130, 70], dawn), hor2 = C.mixc([130, 78, 52], [255, 196, 120], dawn);
        V.sky(ctx, [[0, top], [0.55, mid], [0.8, hor], [1, hor2]], 0, 880);
        D.stars(ctx, T, 0.6 * (1 - dawn), 13, 140, 560, 0);
        const [sx, sy] = V.proj(cam, 0.05, 1380, C.lerp(830, 640, dawn)); V.sun(ctx, sx, sy, 26, 0.15 + 0.75 * dawn);
        const warn = PL(19.0, 19.6, 22.0, 22.8); if (warn > 0.01) { ring(sx, sy, 80 + 20 * Math.sin(T * 6), 80 + 20 * Math.sin(T * 6), [255, 150, 80], 0.7 * warn, 2); }
        V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: 790, amp: 90, freq: 0.0022, seed: 17, col: C.mixc(hor, [40, 22, 24], 0.55), colB: C.mixc(hor, [24, 14, 16], 0.7), rim: hor2, rimA: 0.25, sunX: sx, x0: 1100, x1: 2600 }); V.haze(ctx, 790, 70, hor, 0.35); });
        V.rays(ctx, sx, sy, T, 0.3 * dawn, { n: 20, col: [255, 196, 130], seed: 3 });
        V.camLayer(ctx, cam, 0.35, () => { sea(800, C.mixc([40, 26, 30], [150, 86, 60], dawn), [8, 6, 10], { span: 120, n: 150, lineA: 0.18 + 0.12 * dawn, rim: hor2, rimA: 0.25 });
          sunPath(sx, 806, 900, [255, 200, 130], 0.5 * dawn);
          // galeras de Minos vigilando (7.3–15)
          const sh = PL(7.0, 8.2, 20.5, 22.5); if (sh > 0.01) for (let i = 0; i < 4; i++) { const x = 380 + i * 400 + Math.sin(T * 0.2 + i) * 30, y = 806 + Math.sin(T * 1.2 + i) * 1.5;
            ctx.save(); ctx.globalAlpha = sh; ship(x, y, 0.55, C.rgba(C.mixc(hor, [10, 6, 8], 0.85), 1), sh * (0.7 + 0.3 * Math.sin(T * 3 + i))); ctx.restore(); } });
        // la terraza de piedra (el encierro)
        const fxD = 840, fxI = 1080, wg = C.eout(P(10.8, 14.6));
        V.camLayer(ctx, cam, 1.0, () => {
          ctx.fillStyle = "#07050a"; ctx.fillRect(-500, 858, W + 1000, 400);
          for (let x = -420; x < W + 420; x += 120) { ctx.fillRect(x, 818, 70, 44); } ctx.fillRect(-500, 840, W + 1000, 20); // parapeto almenado
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(hor2, 0.35 + 0.3 * dawn); for (let x = -420; x < W + 420; x += 120) ctx.fillRect(x + 68, 818, 2, 44); ctx.restore();
          // torres a los lados, fuera de la zona segura
          ctx.fillStyle = "#050307"; ctx.fillRect(-200, 360, 520, 700); ctx.fillRect(1600, 400, 520, 700);
          for (let x = -200; x < 320; x += 64) ctx.fillRect(x, 330, 36, 34); for (let x = 1600; x < 2120; x += 64) ctx.fillRect(x, 370, 36, 34);
          node(180, 520, 4, [255, 170, 90], 0.55 + 0.1 * Math.sin(T * 5)); node(1760, 560, 4, [255, 170, 90], 0.5 + 0.1 * Math.sin(T * 4));
          // plumas que llegan girando y se juntan en alas (10.9–15)
          const fe = PL(10.4, 11.0, 14.4, 15.2); if (fe > 0.01) for (let i = 0; i < 40; i++) { const q = C.clamp((T - 10.6 - i * 0.07) / 2.6); if (q <= 0) continue; const tgt = i % 2 ? [fxI, 864 - 250 * 0.7] : [fxD, 864 - 330 * 0.72];
            const a0 = hsh(i) * 6.283, r0 = 500 + hsh(i + 3) * 300, x = C.lerp(960 + Math.cos(a0) * r0, tgt[0], C.ease(q)) + Math.sin(T * 3 + i) * 20 * (1 - q), y = C.lerp(500 + Math.sin(a0) * r0 * 0.5, tgt[1], C.ease(q));
            A.feather(ctx, x, y, 26, T * 3 + i, [255, 214, 160], fe * (1 - q * 0.8), 0.6); }
          V.longShadow(ctx, fxD, 864, 220, 0.4 * dawn, -1);
          foldWing(fxD, 864, 330, wg, { rim: hor2, rimA: 0.7 });
          V.figure(ctx, fxD, 864, 330, { t: T, look: 0.35 * PL(7.0, 8.0, 10.6, 11.4) + 0.5 * PL(16.0, 17.0, 22.9, 24), hunch: 0.25 * PL(-1, 0, 6.6, 7.6), pockets: 0, hair: "short", coat: "long", build: 1.1, fill: "#040306",
            rim: C.mixc([170, 120, 100], [255, 196, 130], dawn), rimA: 0.75, light: 1, glow: 0.25, seed: 3.1 });
          foldWing(fxI, 864, 250, wg, { rim: hor2, rimA: 0.7 });
          V.figure(ctx, fxI, 864, 250, { t: T, flip: T < 16 || T > 20.8, look: 0.3 * PL(12.5, 13.5, 16, 17) + 0.6 * PL(21.2, 22.0, 23, 24), hair: "short", coat: "jacket", build: 0.86, fill: "#040306",
            rim: C.mixc([170, 120, 100], [255, 196, 130], dawn), rimA: 0.75, light: (T < 16 || T > 20.8) ? -1 : 1, glow: 0.25, seed: 5.7 });
          // la advertencia: una línea de luz del padre al sol, y una gota de cera
          const wl = PL(16.4, 17.4, 22.0, 22.8); glowLine(curve(fxD + 20, 864 - 300, sx, sy + 40, 60, 40), 1.4, [255, 190, 120], 0.5 * wl, P(16.4, 18.2));
          const drop = C.clamp((T - 20.6) / 1.4); if (drop > 0 && drop < 1) node(fxI - 30, 864 - 250 * 0.62 + drop * 90, 3, [255, 180, 90], 1 - drop);
        });
        V.motes(ctx, T, { n: 70, alpha: 0.4, cam: cam, seed: 17, col: [255, 210, 160] });
        V.grade(ctx, { warm: 0.5 * dawn, sun: [sx, sy], floorA: 0.6, cool: 0.2 });
        mural();
        dip(PL(21.9, 22.9, 22.9, 23.9));
      } else {
        // B: el vuelo. Ícaro sube y sube; la cera se ablanda; las plumas se sueltan; cae al mar. Luego calma y las cinco plumas.
        const cam = { x: K([[22.9, 0], [32, 160], [46, 200]]) + Math.sin(T * 0.3) * 3, y: K([[22.9, 0], [46, -10]]), z: K([[22.9, 1.0], [31.5, 1.04], [38, 1.12], [46, 1.06]]), fx: 960, fy: 864 };
        const top = [44, 22, 26], hor = [238, 140, 74], hor2 = [255, 208, 140];
        V.sky(ctx, [[0, top], [0.5, [132, 64, 44]], [0.76, hor], [1, hor2]], 0, 880);
        const [sx, sy] = V.proj(cam, 0.04, 1420, 300); V.sun(ctx, sx, sy, 40, 1.0);
        C.glow(ctx, sx, sy, 700, [255, 170, 90], 0.25 + 0.25 * PL(25, 27, 31, 34));
        V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 360, y1: 700, n: 12, seed: 6, drift: 5, sunX: sx, sunY: sy, warm: 0.9, alpha: 0.3, col: [120, 60, 50] }));
        V.rays(ctx, sx, sy, T, 0.4, { n: 24, col: [255, 200, 130], seed: 7 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 812, amp: 60, freq: 0.003, seed: 31, col: C.mixc(hor, [70, 36, 36], 0.55), colB: C.mixc(hor, [40, 22, 24], 0.7), rim: hor2, rimA: 0.3, sunX: sx, x0: -600, x1: 500 }); V.haze(ctx, 812, 60, hor, 0.4); });
        let yS;
        V.camLayer(ctx, cam, 0.6, () => { yS = sea(818, [170, 92, 60], [12, 8, 12], { span: 240, n: 260, lineA: 0.28, rim: hor2, rimA: 0.35, seed: 9 }); sunPath(1420 + cam.x * 0.6, 822, 1060, [255, 214, 150], 0.7); });
        // las trayectorias (mundo de la capa 1.0)
        const iq = C.clamp((T - 23.0) / 4.0), icY = C.lerp(560, 300, C.ease(iq)), fall = C.clamp((T - 30.6) / 1.9);
        const icX = 980 + (T - 22.9) * 40 + fall * 60, icYf = fall > 0 ? 300 + fall * fall * 600 : icY - (T > 27 ? Math.sin((T - 27) * 2) * 6 : 0);
        const lost = C.clamp((T - 28.6) / 2.4), splashT = T - 32.4;
        V.camLayer(ctx, cam, 1.0, () => {
          // Dédalo: vuelo bajo y parejo (por en medio)
          const dX = 760 + (T - 22.9) * 42, dY = 600 + Math.sin(T * 1.1) * 8;
          if (T < 40) flyer(dX, dY, 1.45, { ang: -0.05, ph: T * 5.0, fill: "#05040a", rim: hor2, rimA: 0.8, seed: 1, alpha: 1 - P(36, 39) });
          // Ícaro
          if (splashT < 0) { const ang = fall > 0 ? 1.1 + fall * 0.6 : C.lerp(-0.12, -0.55, iq) * (1 - P(27.5, 29));
            flyer(icX, icYf, 1.2, { ang: ang, ph: T * (lost > 0.3 ? 9 : 5.8), amp: 1 - lost * 0.4, fill: "#05040a", rim: [255, 220, 160], rimA: 0.9, seed: 4, lost: lost, wax: 0.6 * PL(27.6, 28.4, 31, 32), wob: lost * 2 }); }
          // plumas sueltas
          if (lost > 0) for (let i = 0; i < 18; i++) { const t0 = 28.8 + i * 0.12; if (T < t0) continue; const q = (T - t0) / 9, [fx, fy, fa] = A.fall(icX - 20, 300, Math.min(q, 1), 700, 50 + i);
            if (fy < 830) A.feather(ctx, fx + i * 6, fy, 22, fa, [20, 12, 14], 0.9); }
          // salpicadura y ondas
          if (splashT > 0) { const sxp = icX + 40; for (let k = 0; k < 4; k++) { const ph = splashT - k * 0.5; if (ph > 0 && ph < 6) ring(sxp, 828, 30 + ph * 70, 6 + ph * 12, [255, 214, 160], 0.6 * (1 - ph / 6), 1.4); }
            if (splashT < 1.2) { ctx.fillStyle = C.rgba([255, 230, 200], 0.8 * (1 - splashT / 1.2)); for (let i = 0; i < 16; i++) { const a = -Math.PI / 2 + (hsh(i) - 0.5) * 1.6, v = 120 + hsh(i + 9) * 160; ctx.beginPath(); ctx.arc(sxp + Math.cos(a) * v * splashT, 828 + Math.sin(a) * v * splashT + 240 * splashT * splashT, 3, 0, 6.283); ctx.fill(); } }
            // una pluma que queda flotando
            A.feather(ctx, sxp - 30 + Math.sin(T * 0.7) * 6, 826 + Math.sin(T * 1.3) * 2, 30, 0.1 + Math.sin(T) * 0.05, [255, 220, 170], C.clamp(splashT / 2), 0.8); }
          // 38–45: Ovidio. Cinco plumas de luz suben del agua y forman un arco (43.6)
          const five = P(43.2, 44.4); for (let i = 0; i < 5; i++) { const q = C.eout(C.clamp((T - 43.4 - i * 0.25) / 1.4)); if (q <= 0) continue; const x0 = icX + 10, y0 = 826, tx = cam.x + 960 + (i - 2) * 140, ty = 520 + Math.abs(i - 2) * 24;
            const x = C.lerp(x0, tx, q), y = C.lerp(y0, ty, q) - Math.sin(q * 3.14) * 60; C.glow(ctx, x, y, 70, [255, 210, 150], 0.4 * q * five); A.feather(ctx, x, y, 60, -1.3 + (i - 2) * 0.2, [255, 226, 170], q * five, 0.9); }
        });
        label("OVIDIO  ·  METAMORFOSIS, LIBRO VIII", 960, 470, 24, [255, 226, 190], PL(38.3, 39.3, 43.0, 44.0));
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 19 });
        V.grade(ctx, { warm: 0.7, sun: [sx, sy], floorA: 0.55, cool: 0.12 });
        mural();
        dip(1 - P(22.9, 23.9));
      }
"""

# ---------------------------------------------------------------- CH1 el cielo estaba abierto: patio amurallado en Creta, mar vigilado, mira hacia arriba
ST1 = """
      const open = P(19.4, 23.0), up = 0.85 * PL(19.2, 20.6, 23.2, 24.4) + 0.95 * P(39.6, 41.2) + 0.5 * PL(34.2, 35.2, 38.4, 39.4);
      const cam = { x: K([[-1, -40], [10, 0], [24, 20], [43, 0]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -4], [43, -10]]), z: K([[-1, 1.0], [11, 1.1], [18, 1.14], [26, 1.0], [43, 1.08]]), fx: 960, fy: 864 };
      const top = C.mixc([6, 5, 12], [40, 30, 60], open), mid = C.mixc([24, 16, 26], [140, 80, 70], open), hor = C.mixc([60, 34, 34], [230, 140, 80], open), hor2 = C.mixc([96, 60, 50], [255, 204, 140], open);
      V.sky(ctx, [[0, top], [0.55, mid], [0.82, hor], [1, hor2]], 0, 880);
      D.stars(ctx, T, 0.9 - 0.6 * open, 21, 240, 620, T * 0.002);
      // nubes que cubren el cielo y se abren (19.7)
      V.camLayer(ctx, cam, 0.05, () => { const r = C.rng(12); for (let i = 0; i < 16; i++) { const cx = r() * 2200 - 140, cy = 140 + r() * 380, side = cx < 960 ? -1 : 1, dx = side * open * (500 + r() * 300);
        C.soft(ctx, cx + dx, cy, 260 + r() * 200, 50 + r() * 40, C.mixc([30, 20, 26], [120, 70, 60], open), 0.65 * (1 - 0.6 * open)); } });
      const [lx, ly] = V.proj(cam, 0.05, 960, 120);
      if (open > 0.01) { C.glow(ctx, lx, ly + 100, 600, [255, 210, 150], 0.35 * open); V.rays(ctx, lx, ly - 200, T, 0.45 * open, { n: 22, col: [255, 214, 160], seed: 4 }); }
      // el mar y las galeras (fuera del muro)
      V.camLayer(ctx, cam, 0.25, () => { sea(790, C.mixc([30, 22, 30], [130, 80, 66], open), [8, 6, 10], { span: 100, n: 120, lineA: 0.15, rim: hor2, rimA: 0.2, seed: 3 });
        const chain = PL(4.6, 5.6, 26, 28) + 0.6 * PL(16.8, 17.4, 19.6, 21);
        for (let i = 0; i < 6; i++) { const x = 150 + i * 330 + Math.sin(T * 0.25 + i) * 20, y = 796 + Math.sin(T + i) * 1.5, gone = i === 3 ? P(7.6, 9.0) : 0;
          ctx.save(); ctx.globalAlpha = 1 - gone; ship(x, y + gone * 20, 0.5, C.rgba(C.mixc(hor, [8, 5, 8], 0.85), 1), 0.5 + 0.5 * Math.min(1, chain)); ctx.restore(); }
        if (chain > 0.01) { const pts = []; for (let i = 0; i < 6; i++) pts.push([150 + i * 330 + Math.sin(T * 0.25 + i) * 20 + 39, 787]); glowLine(pts, 1.2, [255, 90, 70], 0.55 * Math.min(1, chain), P(4.6, 6.2)); } });
      // murallas: las dos torres y el muro del fondo (la tierra cerrada)
      const wallR = PL(4.6, 5.6, 26, 28) + 0.6 * PL(16.8, 17.4, 19.6, 21);
      V.camLayer(ctx, cam, 0.7, () => { ctx.fillStyle = "#08060a"; ctx.fillRect(-600, 812, W + 1200, 60); for (let x = -600; x < W + 600; x += 90) ctx.fillRect(x, 792, 52, 24);
        // puertas fantasma en el muro (23.3–25.3): aparecen y se apagan
        const dr = 0; if (dr > 0.01) [[640, 0], [1290, 1]].forEach(([x, k]) => { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 200, 140], dr * (0.5 + 0.5 * Math.sin(T * 8 + k * 2))); ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(x - 26, 870); ctx.lineTo(x - 26, 814); ctx.arc(x, 814, 26, Math.PI, 0); ctx.lineTo(x + 26, 870); ctx.stroke(); ctx.restore(); });
        if (wallR > 0.01) glowLine([[-600, 793], [W + 600, 793]], 1.2, [255, 90, 70], 0.35 * Math.min(1, wallR)); });
      // guardias lejanos mirando el mar y los muros (26–28)
      const gd = PL(25.6, 26.4, 29, 30.5); if (gd > 0.01) V.camLayer(ctx, cam, 0.7, () => { [[560, false], [1360, true]].forEach(([x, f], k) => V.figure(ctx, x, 812, 120, { t: T, flip: f, fill: C.rgba([10, 7, 10], gd), rim: hor2, rimA: 0.5 * gd, light: f ? -1 : 1, hair: "short", coat: "jacket", seed: 9 + k })); });
      const walk = K([[-1, 640], [3.4, 920]]), moving = T < 3.4;
      V.camLayer(ctx, cam, 1.0, () => {
        const yG = V.ground(ctx, { y: 866, amp: 4, seed: 7, col: [12, 9, 12], colB: [1, 1, 2], rim: hor2, rimA: 0.3 + 0.3 * open, sunX: 960 });
        // losas del patio
        ctx.save(); ctx.strokeStyle = C.rgba(hor2, 0.12 + 0.12 * open); ctx.lineWidth = 1; for (let i = -12; i < 30; i++) { ctx.beginPath(); ctx.moveTo(i * 90, 870); ctx.lineTo(960 + (i * 90 - 960) * 2.6, 1080); ctx.stroke(); } ctx.restore();
        // muros altos a los lados (fuera de la zona segura)
        ctx.fillStyle = "#040306"; ctx.fillRect(-700, 200, 1080, 900); ctx.fillRect(1540, 200, 1100, 900);
        for (let y = 230; y < 870; y += 46) { ctx.fillStyle = C.rgba(hor2, 0.05 + 0.06 * open); ctx.fillRect(-700, y, 1080, 1.5); ctx.fillRect(1540, y, 1100, 1.5); }
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(hor2, 0.3 + 0.4 * open); ctx.fillRect(378, 200, 2, 670); ctx.fillRect(1540, 200, 2, 670); ctx.restore();
        const dr = PL(23.2, 23.8, 25.4, 26.6); if (dr > 0.01) [[250, 0], [1670, 1]].forEach(([x, k]) => { const a = dr * (0.55 + 0.45 * Math.sin(T * 7 + k * 2)); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 200, 140], a); ctx.lineWidth = 3; ctx.shadowColor = C.rgba([255, 180, 110], a); ctx.shadowBlur = 16;
          ctx.beginPath(); ctx.moveTo(x - 70, 868); ctx.lineTo(x - 70, 680); ctx.arc(x, 680, 70, Math.PI, 0); ctx.lineTo(x + 70, 868); ctx.stroke(); ctx.restore(); });
        if (wallR > 0.01) { glowLine([[380, 200], [380, 868]], 1.4, [255, 90, 70], 0.5 * Math.min(1, wallR)); glowLine([[1540, 200], [1540, 868]], 1.4, [255, 90, 70], 0.5 * Math.min(1, wallR)); }
        // caminos de luz en el suelo que terminan en los muros (9.2 y 29–34)
        const pa = PL(9.0, 9.8, 12.4, 13.4) + PL(29.0, 30.0, 34.0, 35.0);
        if (pa > 0.01) for (const [xe, ye, k] of [[400, 940, 0], [1520, 940, 1], [700, 812, 2], [1240, 812, 3]]) { const q = C.clamp((T - (T < 20 ? 9.0 : 29.0) - k * 0.4) / 1.2);
          glowLine(curve(walk, 872, xe, ye, 12, 24), 1.4, [255, 210, 150], 0.5 * Math.min(1, pa), q); if (q > 0.95) node(xe, ye, 4, [255, 80, 60], Math.min(1, pa)); }
        V.longShadow(ctx, walk, 866, 200, 0.4, -1);
        V.figure(ctx, walk, 862, 330, { t: T, walk: moving ? (walk - 640) / (330 / 180 * 22.3) : null, hunch: 0.75 * PL(11.2, 12.4, 18.6, 19.6) + 0.3 * PL(4.6, 5.6, 9.8, 11), look: up,
          pockets: 0, hair: "short", coat: "long", build: 1.1, fill: "#040306", rim: C.mixc([170, 140, 160], [255, 206, 150], open), rimA: 0.75 + 0.2 * open, light: 1, glow: 0.2 + 0.3 * open, seed: 3.1 });
        // un camino que todavía no existe: sube desde su cabeza hacia el cielo abierto (34.5–38.6)
        const nw = P(34.4, 37.8); if (nw > 0.01) { const pts = curve(walk + 10, 540, 1060, 140, 120, 50); glowLine(pts, 2, [255, 214, 150], 0.8 * (1 - P(38.8, 39.8)), nw); }
      });
      // aves que cruzan el cielo abierto, por encima del muro
      if (T > 20 && T < 33) V.camLayer(ctx, cam, 0.85, () => { for (let i = 0; i < 7; i++) { const pos = (TT) => [-200 + (TT - 20 - i * 0.3) * 150 + i * 40, 330 + Math.sin(TT * 0.6 + i) * 20 + (i % 3) * 30]; const a = pos(T), b = pos(T - 1 / 30);
        V.bird(ctx, a[0], a[1], 0.55, T * 9 + i, { fill: "#08060a", vx: a[0] - b[0], vy: a[1] - b[1] }); } });
      V.motes(ctx, T, { n: 80, alpha: 0.3 + 0.3 * open, cam: cam, seed: 23, col: [255, 214, 170] });
      V.grade(ctx, { warm: 0.5 * open, sun: [lx, ly + 200], floorA: 0.6, cool: 0.3 - 0.15 * open });
      mural();
"""

# ---------------------------------------------------------------- CH2 pluma por pluma: el taller, el ala sobre la mesa, Ícaro que juega
ST2 = """
      const cam = { x: K([[-1, -20], [12, 30], [22, 0], [31, 60], [35, 0], [43, 10]]) + Math.sin(T * 0.3) * 2, y: K([[-1, -6], [43, -8]]), z: K([[-1, 1.0], [8, 1.12], [15, 1.16], [22, 1.04], [31, 1.06], [43, 1.1]]), fx: 960, fy: 864 };
      const lampC = [255, 176, 96];
      // interior: pared de estuco cálida con ventana al mar nocturno
      ctx.fillStyle = "#1c110d"; ctx.fillRect(0, 0, W, H);
      V.camLayer(ctx, cam, 0.6, () => { const g = ctx.createRadialGradient(760, 560, 40, 760, 560, 1000); g.addColorStop(0, "rgba(150,84,46,1)"); g.addColorStop(0.5, "rgba(62,34,24,1)"); g.addColorStop(1, "rgba(14,9,9,1)"); ctx.fillStyle = g; ctx.fillRect(-800, -200, W + 1600, 1400);
        // ventana con arco y el mar
        const wx = 1640, wy = 330; ctx.save(); ctx.beginPath(); ctx.moveTo(wx - 110, wy + 230); ctx.lineTo(wx - 110, wy); ctx.arc(wx, wy, 110, Math.PI, 0); ctx.lineTo(wx + 110, wy + 230); ctx.closePath(); ctx.clip();
        V.sky(ctx, [[0, [10, 10, 26]], [0.7, [40, 34, 60]], [1, [70, 50, 70]]], wy - 120, wy + 200); D.stars(ctx, T, 0.8, 5, 60, wy + 150, 0); D.moon(ctx, wx + 50, wy - 40, 14, 0.9);
        ctx.fillStyle = "#0c0c18"; ctx.fillRect(wx - 120, wy + 150, 240, 100); ctx.restore();
        ctx.strokeStyle = "#0a0608"; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(wx - 110, wy + 230); ctx.lineTo(wx - 110, wy); ctx.arc(wx, wy, 110, Math.PI, 0); ctx.lineTo(wx + 110, wy + 230); ctx.stroke();
        // estantes con plumas y vasijas
        ctx.fillStyle = "#0b0709"; ctx.fillRect(200, 360, 260, 10); [[240, 30], [300, 44], [380, 36]].forEach(([x, h]) => { ctx.beginPath(); ctx.ellipse(x, 360 - h / 2, 16, h / 2, 0, 0, 6.283); ctx.fill(); ctx.fillRect(x - 6, 360 - h - 8, 12, 10); }); });
      const fxD = 700, fyD = 864, fhD = 330;
      // el ala sobre la mesa: borde de ataque horizontal; las plumas se colocan de la más pequeña a la más grande (8.1–11.4)
      const WX0 = 860, WY0 = 520, WL = 400, N = 16, FA = (q) => 1.78 - 0.42 * q + 0.12 * curv * q;
      const lift = C.eout(P(18.6, 21.4)) * (1 - P(36.4, 38.4) * 0.0), curv = P(18.6, 21.6);
      const placed = (i) => C.clamp((T - 8.0 - i * 0.2) / 0.35) + (T < 8 ? 0 : 0);
      const tieT = P(15.2, 17.6), waxT = P(16.2, 18.0);
      V.camLayer(ctx, cam, 1.0, () => {
        // suelo y mesa
        ctx.fillStyle = "#0a0608"; ctx.fillRect(-600, 866, W + 1200, 400);
        ctx.fillStyle = "#0d080a"; ctx.fillRect(840, 730, 560, 18); ctx.fillRect(860, 748, 16, 120); ctx.fillRect(1364, 748, 16, 120);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(lampC, 0.35); ctx.fillRect(840, 730, 560, 2); ctx.restore();
        // lámpara de aceite
        const lx = 1440, ly = 722, fl = 0.9 + 0.1 * Math.sin(T * 13) * Math.sin(T * 7.3); ctx.fillStyle = "#0b0709"; ctx.beginPath(); ctx.ellipse(lx, ly, 24, 8, 0, 0, 6.283); ctx.fill();
        C.glow(ctx, lx - 16, ly - 14, 420, lampC, 0.3 * fl); node(lx - 18, ly - 12, 3.5, [255, 200, 120], fl);
        // montón de plumas sueltas
        for (let i = 0; i < 14; i++) if (T < 8 + i * 0.2) A.feather(ctx, 1240 + (hsh(i) - 0.5) * 120, 722 - hsh(i + 2) * 8, 20 + i * 1.6, (hsh(i + 5) - 0.5) * 0.8, [30, 18, 16], 1, 0);
        // flauta de pastor (fantasma) 11.8–14.1
        const pf = PL(11.6, 12.4, 14.2, 15.2); if (pf > 0.01) for (let i = 0; i < 8; i++) { const x = WX0 + 30 + i * 46, h = 50 + i * 22; ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 214, 160], 0.7 * pf); ctx.lineWidth = 2;
          ctx.strokeRect(x - 14, WY0 + 8, 28, h); ctx.restore(); }
        // bastidor de madera que sostiene el ala
        ctx.fillStyle = "#0d080a"; ctx.fillRect(WX0 - 30, WY0 - 90, 12, 222); ctx.fillRect(WX0 + WL + 10, WY0 - 90, 12, 222); ctx.fillRect(WX0 - 34, WY0 - 96, WL + 60, 10);
        // el ala
        ctx.save(); ctx.translate(WX0, WY0 - lift * 70); ctx.rotate(-0.06 * lift);
        const edge = (q) => [q * WL, -Math.sin(q * 3.14) * 34 * curv];
        ctx.fillStyle = "#08050a";
        for (let i = 0; i < N; i++) { const k = placed(i); if (k <= 0) continue; const q = (i + 0.7) / N, [ex, ey] = edge(q), L = WL * (0.14 + 0.36 * q), ang = 1.5708 + 0.5 - 0.25 * q + curv * 0.18 * (q - 0.5);
          const drop = (1 - k) * -60; ctx.save(); ctx.globalAlpha = k; ctx.beginPath(); leaf(ex - 4, ey + drop, L, FA(q), 7 + 12 * q); ctx.fill();
          ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(lampC, 0.35 * k); ctx.lineWidth = 1; ctx.stroke(); ctx.restore();
          // brillo de cada pluma que se acomoda; al final se encienden de la más pequeña a la más grande
          const sh = PL(8.0 + i * 0.2, 8.2 + i * 0.2, 8.4 + i * 0.2, 9.0 + i * 0.2) + PL(36.6 + i * 0.22, 36.9 + i * 0.22, 41.5, 42.8) * 0.8;
          if (sh > 0.01) { const fx = ex - 4 + Math.cos(FA(q)) * L * 0.5, fy = ey + Math.sin(FA(q)) * L * 0.5; C.glow(ctx, fx, fy, 40 + 30 * q, [255, 200, 130], 0.5 * sh); } }
        // borde de ataque
        if (placed(0) > 0) { ctx.strokeStyle = "#08050a"; ctx.lineWidth = 7; ctx.lineCap = "round"; ctx.beginPath(); for (let k = 0; k <= 20; k++) { const [ex, ey] = edge(k / 20 * Math.min(1, (T - 8) / 3.4)); k ? ctx.lineTo(ex, ey) : ctx.moveTo(ex, ey); } ctx.stroke(); }
        // hilo por en medio (15.2) y cera en la base (16.2)
        if (tieT > 0.01) { const pts = []; for (let k = 0; k <= 30; k++) { const q = 0.05 + k / 30 * 0.92, [ex, ey] = edge(q); pts.push([ex + Math.cos(FA(q)) * WL * (0.14 + 0.36 * q) * 0.5 - 4, ey + Math.sin(FA(q)) * WL * (0.14 + 0.36 * q) * 0.5]); } glowLine(pts, 1.4, [255, 230, 190], 0.8 * (1 - 0.4 * P(30, 34)), tieT); }
        if (waxT > 0.01) for (let i = 0; i < N; i += 1) { const q = (i + 0.7) / N, [ex, ey] = edge(q), a = waxT * C.clamp((T - 16.2 - i * 0.1) / 0.4); if (a <= 0) continue; ctx.fillStyle = C.rgba([255, 178, 70], 0.9 * a); ctx.beginPath(); ctx.ellipse(ex, ey + 6, 6, 4, 0, 0, 6.283); ctx.fill(); C.glow(ctx, ex, ey + 6, 18, [255, 170, 80], 0.5 * a); }
        // ala de ave de verdad (fantasma) 20.2–22
        const bw = PL(20.0, 20.8, 22.2, 23.2); if (bw > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 230, 190], 0.6 * bw); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, 0);
          ctx.quadraticCurveTo(WL * 0.5, -70, WL * 1.02, -10); ctx.quadraticCurveTo(WL * 0.7, 120, WL * 0.35, 150); ctx.quadraticCurveTo(WL * 0.1, 120, 0, 40); ctx.closePath(); ctx.stroke(); ctx.restore(); }
        ctx.restore();
        // Dédalo trabajando
        V.longShadow(ctx, fxD, fyD, 180, 0.4, -1);
        V.figure(ctx, fxD, fyD, fhD, { t: T, hunch: 0.55 * (1 - P(18.4, 19.6)) + 0.45 * PL(31.6, 32.6, 36.0, 37.0), look: 0.25 * PL(18.6, 19.6, 22, 23.4), hair: "short", coat: "long", build: 1.1, fill: "#050306", rim: lampC, rimA: 0.85, light: 1, glow: 0.3, seed: 3.1 });
        // Ícaro jugando (23–30): persigue plumas que se lleva el viento; aprieta la cera (28)
        const ia = P(22.4, 23.4), ix = K([[22.4, 1380], [25.5, 1300], [27.4, 1340], [30, 1300], [43, 1300]]), mv = (T > 22.4 && T < 25.5) || (T > 25.6 && T < 27.4) || (T > 27.5 && T < 30);
        if (ia > 0.01) { ctx.save(); ctx.globalAlpha = ia;
          V.figure(ctx, ix, 864, 240, { t: T, walk: mv ? T * 3.2 : null, flip: T < 25.5 || (T > 27.4 && T < 30), look: 0.6 * PL(23.4, 24, 27, 27.6) + 0.3 * PL(30.8, 31.4, 34, 35), hunch: 0.5 * PL(27.6, 28.2, 30.2, 31), hair: "short", coat: "jacket", build: 0.86, fill: "#050306", rim: lampC, rimA: 0.85, light: -1, glow: 0.3 + 0.3 * PL(30.8, 31.4, 32.4, 33), seed: 5.7 });
          ctx.restore();
          for (let i = 0; i < 6; i++) { const t0 = 23.0 + i * 1.1, q = C.clamp((T - t0) / 3.2); if (q <= 0 || q >= 1) continue; const x = ix - 20 + Math.sin(q * 6 + i) * 60, y = 440 + i * 18 + q * 160 + Math.sin(T * 3 + i) * 10; A.feather(ctx, x, y, 24, Math.sin(T * 4 + i), [255, 214, 160], Math.sin(q * 3.14), 0.7); }
          const wx2 = PL(28.0, 28.6, 30.0, 30.8); if (wx2 > 0.01) node(ix - 40, 864 - 240 * 0.52, 4, [255, 180, 80], wx2); }
        // "el otro sabía": línea de peso del ala hacia Dédalo
        const kn = PL(32.6, 33.6, 36, 37); if (kn > 0.01) glowLine(curve(fxD + 30, fyD - fhD * 0.9, WX0 + WL * 0.4, WY0 - 20, 60, 30), 1.4, [255, 214, 160], 0.6 * kn, P(32.6, 34));
      });
      V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 37, col: [255, 200, 140] });
      V.grade(ctx, { warm: 0.6, sun: [1420, 700], floorA: 0.6, cool: 0.1 });
      mural({ tint: 0.25 });
"""

# ---------------------------------------------------------------- CH3 ni muy alto, ni muy bajo: el acantilado al amanecer y la franja de en medio
ST3 = """
      const cam = { x: K([[-1, -30], [12, 0], [21, 10], [30, -10], [43, 20]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -4], [43, -8]]), z: K([[-1, 1.04], [8, 0.96], [21, 0.96], [30, 1.06], [39, 1.0], [43, 0.98]]), fx: 960, fy: 864 };
      const lapse = C.clamp((T - 33.2) / 5.4), sunA = 0.55 + 0.45 * Math.sin(Math.min(1, P(-1, 6)) * 1.57), fade = PL(35.6, 38.4, 39.4, 41.0);
      const top = C.mixc([30, 20, 34], [50, 46, 56], fade), hor = C.mixc([236, 136, 76], [140, 120, 110], fade), hor2 = C.mixc([255, 210, 140], [190, 180, 170], fade);
      V.sky(ctx, [[0, top], [0.5, C.mixc([120, 62, 50], [80, 70, 74], fade)], [0.78, hor], [1, hor2]], 0, 880);
      const sxW = T > 33 && T < 39.4 ? C.lerp(1500, 300, lapse) : 1500, syW = T > 33 && T < 39.4 ? 600 - Math.sin(lapse * 3.14) * 380 : 240;
      const [sx, sy] = V.proj(cam, 0.05, sxW, syW); V.sun(ctx, sx, sy, 34, sunA * (1 - 0.5 * fade));
      V.rays(ctx, sx, sy, T, 0.3 * (1 - fade), { n: 20, col: [255, 200, 140], seed: 8 });
      V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 800, amp: 50, freq: 0.003, seed: 44, col: C.mixc(hor, [60, 36, 40], 0.55), colB: C.mixc(hor, [40, 24, 28], 0.7), rim: hor2, rimA: 0.25, sunX: sx, x0: 1300, x1: 2600 }); V.haze(ctx, 800, 50, hor, 0.4); });
      V.camLayer(ctx, cam, 0.6, () => { sea(812, C.mixc([160, 88, 60], [90, 84, 86], fade), [10, 8, 12], { span: 250, n: 260, lineA: 0.3, rim: hor2, rimA: 0.3, seed: 12 }); sunPath(sx, 816, 1060, [255, 214, 150], 0.6 * (1 - fade)); });
      // la franja de en medio (8–43): un corredor de luz entre el mar y el sol
      const band = PL(8.0, 9.6, 29.6, 31) + P(39.6, 41.2), bandY = 560;
      if (band > 0.01) { const g = ctx.createLinearGradient(0, bandY - 90, 0, bandY + 90); g.addColorStop(0, "rgba(255,214,150,0)"); g.addColorStop(0.5, C.rgba([255, 214, 150], 0.22 * Math.min(1, band))); g.addColorStop(1, "rgba(255,214,150,0)");
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = g; ctx.fillRect(0, bandY - 90, W, 180); ctx.restore();
        glowLine([[0, bandY - 80], [W, bandY - 80]], 0.8, [255, 214, 150], 0.25 * Math.min(1, band)); glowLine([[0, bandY + 80], [W, bandY + 80]], 0.8, [255, 214, 150], 0.25 * Math.min(1, band)); }
      // ghost bajo (12.9–17) y alto (17.8–21) · luego el que voló alto (21.8–24) y el que voló bajito (25–29.6)
      const lowG = PL(12.8, 13.6, 17.0, 17.8), highG = PL(17.6, 18.4, 20.8, 21.6), hiFall = PL(21.6, 22.2, 24.6, 25.2), loSink = PL(24.8, 25.4, 29.8, 30.6);
      V.camLayer(ctx, cam, 1.0, () => {
        // el acantilado a la izquierda
        ctx.fillStyle = "#06040a"; ctx.beginPath(); ctx.moveTo(-700, 1200); ctx.lineTo(-700, 864); for (let x = -700; x <= 1010; x += 10) ctx.lineTo(x, 866 + 4 * V.fbm(x * 0.01, 3)); ctx.lineTo(1010, 880); ctx.quadraticCurveTo(1040, 980, 1070, 1200); ctx.closePath(); ctx.fill();
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.45); ctx.lineWidth = 2; ctx.beginPath(); for (let x = -700; x <= 1010; x += 10) x === -700 ? ctx.moveTo(x, 867 + 4 * V.fbm(x * 0.01, 3)) : ctx.lineTo(x, 867 + 4 * V.fbm(x * 0.01, 3)); ctx.stroke(); ctx.restore();
        V.grass(ctx, T, (x) => 866 + 4 * V.fbm(x * 0.01, 3), -600, 990, { n: 80, seed: 5, h: 14, col: "#060408", skip: (x) => Math.abs(x - 700) < 60 || Math.abs(x - 890) < 50 });
        // Dédalo y Ícaro en el borde, con las alas plegadas
        const dGo = C.clamp((T - 39.6) / 3.4);
        if (dGo <= 0) { foldWing(700, 864, 310, 1, { rim: hor2, rimA: 0.7 }); V.figure(ctx, 700, 864, 310, { t: T, look: 0.3 * PL(17.6, 18.6, 21, 22), hair: "short", coat: "long", build: 1.1, fill: "#050307", rim: hor2, rimA: 0.8, light: 1, glow: 0.3, seed: 3.1 }); }
        else flyer(C.lerp(740, 1180, dGo), C.lerp(700, bandY, C.ease(dGo)), 1.05, { ang: -0.15 * (1 - dGo), ph: T * 5, fill: "#05040a", rim: hor2, rimA: 0.85, seed: 1 });
        const ih = 0.8 * PL(30.6, 31.8, 39.4, 40.4);
        foldWing(890, 864, 240, 1, { rim: hor2, rimA: 0.6 }); V.figure(ctx, 890, 864, 240, { t: T, flip: true, hunch: ih, look: 0.4 * PL(39.8, 40.6, 44, 45), hair: "short", coat: "jacket", build: 0.86, fill: "#050307", rim: hor2, rimA: 0.7, light: -1, glow: 0.2, seed: 5.7 });
        // vuelo bajo: la humedad del mar pesa en las alas (12.9–17)
        if (lowG > 0.01) { const q = C.clamp((T - 12.8) / 4.6), x = 1080 + q * 300, y = 760 + q * q * 70; flyer(x, y, 0.95, { ang: 0.1 + q * 0.3, ph: T * (4 + q * 3), amp: 1 - q * 0.5, alpha: lowG * 0.9, fill: "#0a0710", rim: [200, 220, 255], rimA: 0.5, seed: 7 });
          ctx.fillStyle = C.rgba([220, 235, 255], 0.6 * lowG); for (let i = 0; i < 26; i++) { const ph = (T * 0.8 + hsh(i)) % 1, xx = x - 60 + hsh(i + 4) * 160, yy = 812 - ph * 70; ctx.beginPath(); ctx.arc(xx, yy, 1.6, 0, 6.283); ctx.fill(); } }
        // vuelo alto: el sol ablanda la cera (17.8–21)
        if (highG > 0.01) { const q = C.clamp((T - 17.6) / 3.6), x = 1080 + q * 300, y = 360 - q * 60; flyer(x, y, 0.95, { ang: -0.3, ph: T * 6, alpha: highG * 0.9, fill: "#0a0710", rim: [255, 200, 120], rimA: 0.6, wax: 0.6 * q, lost: q * 0.35, seed: 8 });
          for (let i = 0; i < 6; i++) { const ph = (T * 0.9 + i / 6) % 1; node(x + 30 + i * 6, y + 10 + ph * 80, 2.2, [255, 170, 80], highG * (1 - ph) * q); } }
        // el que voló muy alto: cae (21.8–24)
        if (hiFall > 0.01) { const q = C.clamp((T - 21.6) / 3.0), x = 1260 + q * 80, y = 300 + q * q * 520; flyer(x, y, 0.85, { ang: 0.8 + q, ph: T * 10, lost: 0.85, alpha: hiFall * 0.85, fill: "#0a0710", rim: [255, 200, 120], rimA: 0.5, seed: 9 }); }
        // el que voló tan bajito, por miedo, que el mar se lo tragó (25–29.6)
        if (loSink > 0.01) { const q = C.clamp((T - 25.0) / 4.4), x = 1100 + q * 240, y = 790 + Math.max(0, q - 0.55) * 140; flyer(x, y, 0.85, { ang: 0.05, ph: T * 7, amp: 0.5, alpha: loSink * 0.9 * (1 - P(28.4, 29.6)), fill: "#0a0710", rim: [200, 220, 255], rimA: 0.45, seed: 10 });
          if (q > 0.55) ring(x + 20, 816, 40 + (q - 0.55) * 200, 8 + (q - 0.55) * 30, [220, 235, 255], 0.5 * loSink * (1 - q)); }
      });
      label("muy alto", 1690, 300, 34, [255, 200, 140], PL(18.2, 19.0, 21, 22));
      label("muy bajo", 1690, 740, 34, [210, 225, 255], PL(13.2, 14.0, 16.8, 17.6));
      label("por en medio", 1690, bandY, 36, [255, 226, 170], PL(9.6, 10.6, 12.2, 13.0) + P(40.4, 41.4) * 0);
      V.motes(ctx, T, { n: 90, alpha: 0.45, cam: cam, seed: 43 });
      V.grade(ctx, { warm: 0.6 * (1 - fade), sun: [sx, sy], floorA: 0.55, cool: 0.15 + 0.2 * fade });
      if (fade > 0.01) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = "saturation"; ctx.fillStyle = C.rgba([128, 128, 128], 0.6 * fade); ctx.fillRect(0, 0, W, H); ctx.restore(); }
      mural();
"""

# ---------------------------------------------------------------- CH4 desde abajo parecían dioses: pescador, pastor y campesino; arriba, un padre con miedo
ST4 = """
      const shot = T < 18.6 ? 0 : T < 31.2 ? 1 : 2;
      const hor = [240, 150, 84], hor2 = [255, 214, 150];
      if (shot !== 1) {
        const cam = { x: (shot === 0 ? K([[-1, -40], [18.6, 30]]) : K([[31.2, 20], [41, -10]])) + Math.sin(T * 0.3) * 3, y: -6, z: shot === 0 ? K([[-1, 1.08], [12, 1.0], [18.6, 0.96]]) : K([[31.2, 0.94], [41, 1.0]]), fx: 960, fy: 864 };
        V.sky(ctx, [[0, [58, 40, 62]], [0.5, [168, 96, 70]], [0.78, hor], [1, hor2]], 0, 880);
        const [sx, sy] = V.proj(cam, 0.05, 1560, 640); V.sun(ctx, sx, sy, 30, 0.9);
        V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 160, y1: 600, n: 12, seed: 2, drift: 5, sunX: sx, sunY: sy, warm: 0.9, alpha: 0.3, col: [130, 70, 70] }));
        V.rays(ctx, sx, sy, T, 0.3, { n: 20, col: [255, 200, 140], seed: 2 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 820, amp: 110, freq: 0.002, seed: 61, col: C.mixc(hor, [70, 40, 46], 0.55), colB: C.mixc(hor, [40, 22, 28], 0.7), rim: hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, 816, 80, hor, 0.4); });
        V.camLayer(ctx, cam, 0.45, () => { V.range(ctx, { base: 846, amp: 40, freq: 0.004, seed: 62, col: C.mixc(hor, [24, 14, 18], 0.8), colB: [10, 6, 8], rim: hor2, rimA: 0.2, sunX: sx, x0: 700, x1: 2600 }); });
        // los dos que vuelan (dioses desde abajo): pequeños, con halo dorado
        const fq = shot === 0 ? C.clamp((T - 9.0) / 12) : C.clamp((T - 31.2) / 10), godA = shot === 0 ? P(9.0, 10.5) : 1, halo = shot === 0 ? P(16.4, 17.8) : 1;
        V.camLayer(ctx, cam, 0.8, () => { const y0 = shot === 0 ? 380 : 470; [[0, 1.0], [1, 0.82]].forEach(([k, s]) => { const x = C.lerp(-100, 2000, fq) - k * 150, y = y0 + k * 30 + Math.sin(T * 1.2 + k) * 6;
          if (halo > 0.01) C.glow(ctx, x + 10, y, 120 * s, [255, 220, 150], 0.55 * halo); flyer(x, y, 0.42 * s, { ph: T * (5 + k), fill: "#07050a", rim: [255, 230, 180], rimA: 0.9 * godA, alpha: godA, seed: k * 3 }); }); });
        V.camLayer(ctx, cam, 1.0, () => {
          // la orilla: mar a la izquierda (pescador), campo a la derecha (pastor, campesino)
          sea(848, [170, 96, 66], [12, 8, 12], { x0: -700, x1: 760, span: 200, n: 120, lineA: 0.3, rim: hor2, rimA: 0.3, seed: 21 });
          const yG = V.ground(ctx, { y: 866, amp: 6, seed: 31, col: [12, 8, 10], colB: [1, 1, 2], rim: hor2, rimA: 0.45, sunX: sx });
          ctx.fillStyle = "#07050a"; ctx.beginPath(); ctx.ellipse(560, 880, 120, 40, 0, Math.PI, 0); ctx.fill(); // roca del pescador
          // surcos del arado
          ctx.save(); ctx.strokeStyle = C.rgba(hor2, 0.18); ctx.lineWidth = 1.2; for (let i = 0; i < 10; i++) { ctx.beginPath(); ctx.moveTo(1180, 872 + i * 6); ctx.lineTo(1800, 872 + i * 9); ctx.stroke(); } ctx.restore();
          V.grass(ctx, T, yG, 700, 1180, { n: 50, seed: 8, h: 14, col: "#070508", skip: (x) => Math.abs(x - 900) < 70 });
          const lk = shot === 0 ? (i) => 0.95 * P(12.2 + i * 0.4, 13.4 + i * 0.4) : () => 0.95;
          // pescador con su caña
          const fx = 560, fy = 846, fh = 270; V.figure(ctx, fx, fy, fh, { t: T, flip: true, look: lk(0), hair: "short", coat: "jacket", build: 1.0, fill: "#050307", rim: hor2, rimA: 0.75, light: -1, glow: 0.2, seed: 2 });
          ctx.strokeStyle = "#050307"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(fx - 14, fy - fh * 0.5); ctx.quadraticCurveTo(fx - 120, fy - fh * 0.9 - 20 * lk(0), fx - 230, fy - fh * 1.05 - 40 * lk(0)); ctx.stroke();
          ctx.lineWidth = 1; ctx.strokeStyle = C.rgba(hor2, 0.5); ctx.beginPath(); ctx.moveTo(fx - 230, fy - fh * 1.05 - 40 * lk(0)); ctx.quadraticCurveTo(fx - 250, fy - 100, fx - 270, 852); ctx.stroke();
          if (shot === 0) ring(560, 830, 120, 120, [255, 214, 150], 0.4 * PL(5.2, 5.8, 7.4, 8.2), 1.2);
          // pastor apoyado en su bastón, con ovejas
          const px = 900; for (let i = 0; i < 5; i++) { const ox = px - 160 + i * 70 + (i > 2 ? 120 : 0), oy = 872; ctx.fillStyle = "#06040a"; ctx.beginPath(); ctx.ellipse(ox, oy - 16, 24, 14, 0, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.ellipse(ox + 22 * (i % 2 ? -1 : 1), oy - 22, 8, 6, 0, 0, 6.283); ctx.fill(); ctx.fillRect(ox - 14, oy - 6, 3, 10); ctx.fillRect(ox + 10, oy - 6, 3, 10); }
          V.figure(ctx, px, 868, 280, { t: T, look: lk(1), hunch: 0.2 * (1 - lk(1)), hair: "short", coat: "long", build: 1.0, fill: "#050307", rim: hor2, rimA: 0.75, light: 1, glow: 0.2, seed: 6 });
          ctx.strokeStyle = "#050307"; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(px + 30, 870); ctx.lineTo(px + 26, 868 - 290); ctx.arc(px + 14, 868 - 290, 12, 0, -Math.PI, true); ctx.stroke();
          if (shot === 0) ring(px, 760, 140, 140, [255, 214, 150], 0.4 * PL(8.0, 8.6, 9.8, 10.4), 1.2);
          // campesino en su arado
          const cx = 1300; ctx.fillStyle = "#050307"; ctx.save(); ctx.translate(cx + 40, 868); ctx.beginPath(); ctx.moveTo(-10, -80); ctx.lineTo(4, -80); ctx.lineTo(30, -10); ctx.lineTo(110, -6); ctx.lineTo(120, 4); ctx.lineTo(20, 4); ctx.closePath(); ctx.fill(); ctx.restore();
          V.figure(ctx, cx, 868, 276, { t: T, look: lk(2), hunch: 0.35 * (1 - lk(2)), hair: "short", coat: "jacket", build: 1.05, fill: "#050307", rim: hor2, rimA: 0.75, light: 1, glow: 0.2, seed: 8 });
          if (shot === 0) ring(cx + 40, 780, 140, 140, [255, 214, 150], 0.4 * PL(10.3, 10.9, 12.6, 13.2), 1.2);
        });
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 47 });
        V.grade(ctx, { warm: 0.7, sun: [sx, sy], floorA: 0.55, cool: 0.15 });
        mural();
        dip(PL(17.8, 18.6, 18.6, 19.4) + PL(30.4, 31.2, 31.2, 32.0));
      } else {
        // arriba: el padre (adelante) mira hacia atrás; le tiemblan las manos; recuerdo del beso; el muchacho que aprende
        const cam = { x: K([[18.6, 0], [31.2, 80]]) + Math.sin(T * 0.4) * 4, y: K([[18.6, 10], [31.2, -10]]), z: K([[18.6, 1.0], [24, 1.1], [31.2, 1.16]]), fx: 960, fy: 600 };
        V.sky(ctx, [[0, [70, 40, 60]], [0.45, [190, 108, 76]], [0.8, [255, 176, 110]], [1, [255, 214, 160]]], 0, 1080);
        V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 120, y1: 900, n: 16, seed: 9, drift: 30, sunX: 1700, sunY: 300, warm: 1, alpha: 0.35, col: [170, 90, 80] }));
        V.camLayer(ctx, cam, 0.2, () => { sea(880, [150, 84, 60], [14, 9, 12], { span: 200, n: 160, lineA: 0.25, seed: 4, depth: 160 }); });
        // recuerdo: en la terraza, el padre se inclina y besa a su hijo (24.2–27.6), como un grabado tenue
        const mem = PL(24.0, 25.0, 27.6, 28.6); if (mem > 0.01) { ctx.save(); ctx.globalAlpha = 0.55 * mem; const mx = 960, my = 880;
          C.glow(ctx, mx, my - 200, 380, [255, 220, 170], 0.4); V.figure(ctx, mx - 70, my, 300, { t: T, hunch: 0.9, fill: "#2a1812", rim: [255, 220, 170], rimA: 0.7, light: 1, hair: "short", coat: "long", build: 1.1, seed: 3 });
          V.figure(ctx, mx + 60, my, 220, { t: T, flip: true, look: 0.4, fill: "#2a1812", rim: [255, 220, 170], rimA: 0.7, light: -1, hair: "short", coat: "jacket", build: 0.86, seed: 5 }); ctx.restore(); }
        V.camLayer(ctx, cam, 1.0, () => { const tr = PL(21.0, 21.8, 31, 32), jit = tr * 1.6;
          // Dédalo adelante, mirando hacia atrás (de frente a la izquierda)
          flyer(1180 + (T - 18.6) * 8, 520 + Math.sin(T * 1.2) * 8, 1.25, { ang: 0.05, ph: T * 5, fill: "#05040a", rim: [255, 214, 160], rimA: 0.85, seed: 1, wob: jit * 2 });
          // Ícaro detrás, aprendiendo: aleteo torpe, sube y baja (28–31)
          const lrn = PL(27.8, 28.6, 31.2, 32);
          flyer(720 + (T - 18.6) * 10, 600 + Math.sin(T * 1.6) * (10 + 26 * lrn), 0.95, { ang: 0.05 + 0.2 * lrn * Math.sin(T * 2.4), ph: T * (5.4 + 2 * lrn), amp: 1 + 0.2 * lrn, fill: "#05040a", rim: [255, 214, 160], rimA: 0.85, seed: 4, kick: lrn }); });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 51 });
        V.grade(ctx, { warm: 0.6, sun: [1700, 300], floorA: 0.3, cool: 0.12 });
        mural();
        dip(PL(17.8, 18.6, 18.6, 19.4) + PL(30.4, 31.2, 31.2, 32.0));
      }
"""

# ---------------------------------------------------------------- CH5 no era el sol, era la prisa: Ícaro deja a su guía, sube de golpe, la cera, las plumas
ST5 = """
      // altura de Ícaro (mundo): sube de golpe desde 10 s; la cámara lo sigue
      const climb = K([[-1, 0], [9.6, 0], [12.6, 160], [17.0, 520], [21.0, 760], [23.6, 1100], [30, 1180], [33, 1150], [41, 1100]]);
      const rush = PL(20.0, 20.8, 23.6, 24.6), lost = C.clamp((T - 24.8) / 4.0);
      const cam = { x: (T + 1) * 60 + Math.sin(T * 0.3) * 3, y: -climb * 0.9, z: K([[-1, 1.0], [9, 1.06], [17, 1.0], [23, 1.08], [30, 1.14], [41, 1.04]]), fx: 960, fy: 560 };
      const hi = C.clamp(climb / 1100), top = C.mixc([60, 40, 66], [26, 18, 40], hi), mid = C.mixc([190, 110, 80], [150, 70, 60], hi);
      V.sky(ctx, [[0, top], [0.5, mid], [0.8, [255, 176, 104]], [1, [255, 214, 160]]], 0, 1080);
      // el sol no se mueve (fijo en el cielo)
      const sx = 1480, sy = 250 + 120 * (1 - hi); V.sun(ctx, sx, sy, 40 + 30 * hi + 20 * rush, 1.0);
      C.glow(ctx, sx, sy, 600 + 300 * hi, [255, 170, 90], 0.3 + 0.3 * hi);
      V.rays(ctx, sx, sy, T, 0.35 + 0.3 * hi, { n: 26, col: [255, 204, 140], seed: 11 });
      V.camLayer(ctx, cam, 0.08, () => V.streaks(ctx, T, { y0: 200, y1: 1600, n: 18, seed: 3, drift: 10, sunX: sx, sunY: sy, warm: 1, alpha: 0.3, col: [150, 80, 70] }));
      V.camLayer(ctx, cam, 0.3, () => { sea(1000, [170, 96, 66], [30, 18, 22], { x0: cam.x - 2000, x1: cam.x + 3000, span: 300, n: 200, lineA: 0.25, seed: 14 }); });
      const icX = (T + 1) * 60 + 900, icY = 560 - climb, ddX = (T + 1) * 60 + 1150 - P(10, 16) * 40, ddY = 540;
      V.camLayer(ctx, cam, 1.0, () => {
        // el hilo del guía: une a Ícaro con su padre y se rompe (12.0)
        const gl = PL(-0.6, 0.6, 11.6, 12.4); if (gl > 0.01) { const brk = P(11.2, 12.4); glowLine(curve(icX + 80, icY, ddX - 10, ddY, 20 * (1 - brk) - 30 * brk, 30), 1.2, [255, 220, 170], 0.6 * gl, 1 - brk * 0.5); }
        // Dédalo: sigue por en medio; se va quedando abajo
        flyer(ddX, ddY + Math.sin(T * 1.1) * 6, 1.0, { ph: T * 5, fill: "#05040a", rim: [255, 214, 160], rimA: 0.8, seed: 1 });
        // líneas de prisa detrás de Ícaro
        if (rush > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 16; i++) { const y = icY - 60 + hsh(i) * 120, L = 200 + hsh(i + 1) * 300, x = icX - 80 - ((T * 900 + hsh(i + 2) * 600) % 600);
          ctx.strokeStyle = C.rgba([255, 230, 190], 0.35 * rush); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x, y + 40); ctx.lineTo(x - L, y + 40 + L * 0.3); ctx.stroke(); } ctx.restore(); }
        // Ícaro
        const ang = T < 9.6 ? -0.05 : T < 24.6 ? -0.5 - 0.15 * rush : C.lerp(-0.5, 0.2, P(28, 33));
        flyer(icX, icY + Math.sin(T * 1.3) * 5, 1.45, { ang: ang, ph: T * (5.4 + 3 * rush + 5 * lost), amp: 1 - 0.5 * lost, fill: "#05040a", rim: [255, 226, 170], rimA: 0.95, seed: 4, lost: lost, wax: 0.7 * PL(24.4, 25.2, 30, 32), wob: lost * 2, arms: lost > 0.55 ? 1 : 0 });
        // gotas de cera y plumas que se sueltan
        if (T > 24.4) { for (let i = 0; i < 8; i++) { const ph = ((T - 24.4) * 0.8 + i / 8) % 1; node(icX + 40 + i * 5, icY + ph * 140, 2.4, [255, 170, 80], (1 - ph) * PL(24.4, 25.2, 31, 33)); }
          for (let i = 0; i < 22; i++) { const t0 = 25.0 + i * 0.18; if (T < t0) continue; const q = (T - t0) / 10, [fx, fy, fa] = A.fall(icX - 10 - (T - t0) * 60, icY, Math.min(q, 1), 900, 70 + i); A.feather(ctx, fx + i * 4, fy, 24, fa, [30, 16, 16], 1 - q * 0.5, 0); } }
      });
      V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 57 });
      V.grade(ctx, { warm: 0.6 + 0.3 * hi, sun: [sx, sy], floorA: 0.35, cool: 0.12 });
      { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const g = ctx.createLinearGradient(0, 820, 0, 1080); g.addColorStop(0, "rgba(20,8,8,0)"); g.addColorStop(0.45, "rgba(20,8,8,0.55)"); g.addColorStop(1, "rgba(10,4,6,0.85)"); ctx.fillStyle = g; ctx.fillRect(0, 820, W, 260); ctx.restore(); }
      mural();
"""

# ---------------------------------------------------------------- CH6 cierre: Dédalo vuela por en medio hacia tierra; tú, al amanecer
ST6 = """
      const sunK = P(-1, 30);
      const cam = { x: K([[-1, 0], [30, 600]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -6], [44, -14]]), z: K([[-1, 1.0], [14, 1.06], [26, 1.0], [33, 1.08], [44, 1.04]]), fx: 960, fy: 864 };
      const top = C.mixc([20, 14, 30], [50, 50, 96], sunK), hor = C.mixc([200, 110, 80], [255, 176, 110], sunK), hor2 = C.mixc([240, 170, 130], [255, 228, 178], sunK);
      V.sky(ctx, [[0, top], [0.55, C.mixc(top, hor, 0.45)], [0.8, hor], [1, hor2]], 0, 880);
      const [sx, sy] = V.proj(cam, 0.04, 1500 + 24, C.lerp(820, 640, sunK)); V.sun(ctx, sx, sy, 32, 0.6 + 0.4 * sunK);
      V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 160, y1: 640, n: 14, seed: 4, drift: 5, sunX: sx, sunY: sy, warm: 0.8, alpha: 0.32, col: [100, 70, 90] }));
      V.rays(ctx, sx, sy, T, 0.3 + 0.3 * P(26, 30), { n: 26, col: [255, 204, 150], seed: 5 });
      // la tierra (Sicilia) aparece a la derecha (26.7)
      V.camLayer(ctx, cam, 0.5, () => { const ly = (x) => 826 - 110 * C.ease(C.clamp((x - 1640) / 420)) - 14 * V.fbm(x * 0.01, 71) * C.clamp((x - 1640) / 200); ctx.beginPath(); ctx.moveTo(1500, 1100); for (let x = 1500; x <= 3400; x += 8) ctx.lineTo(x, ly(x)); ctx.lineTo(3400, 1100); ctx.closePath();
        ctx.fillStyle = C.rgba(C.mixc(hor, [24, 16, 22], 0.78), 1); ctx.fill(); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.45); ctx.lineWidth = 2; ctx.beginPath(); for (let x = 1500; x <= 3400; x += 8) x === 1500 ? ctx.moveTo(x, ly(x)) : ctx.lineTo(x, ly(x)); ctx.stroke(); ctx.restore(); V.haze(ctx, 822, 60, hor, 0.35); });
      V.camLayer(ctx, cam, 0.3, () => { sea(820, C.mixc([140, 80, 66], [200, 120, 80], sunK), [10, 8, 12], { x0: -800, x1: 2600, span: 240, n: 220, lineA: 0.28, rim: hor2, rimA: 0.35, seed: 16 }); sunPath(sx - cam.x * 0.3 * 0, 824, 1060, [255, 220, 160], 0.6); });
      // las cinco plumas: una por idea (0–15.5) en arco, después bajan contigo
      const TIN = [-0.6, 3.4, 6.5, 9.7, 13.1], back = P(33.6, 37.4);
      const dX = 760 + T * 18 + cam.x * 1, dY = 560 + Math.sin(T * 1.1) * 8 + P(26.6, 30) * 0;
      V.camLayer(ctx, cam, 1.0, () => {
        const fq = C.clamp(T / 26), arr = P(26.4, 33.4);
        flyer(cam.x + 820 + fq * 120 + arr * 330, 560 + Math.sin(T * 1.1) * 8 * (1 - arr) + arr * 170, 1.3 * (1 - arr * 0.35), { ph: T * 4.8, fill: "#05040a", rim: hor2, rimA: 0.9, seed: 1, alpha: 1 - P(33.4, 35.6) });
      });
      // tú: una persona en la orilla al amanecer; alas de luz que se abren (33.8–)
      const you = P(33.4, 35.4);
      if (you > 0.01) { ctx.save(); ctx.globalAlpha = you; const yx = 960, yy = 864, yh = 330;
        ctx.fillStyle = "#06040a"; ctx.beginPath(); ctx.moveTo(-10, 1090); ctx.lineTo(-10, 870); for (let x = 0; x <= W; x += 20) ctx.lineTo(x, 866 + 4 * V.fbm(x * 0.01, 9)); ctx.lineTo(W + 10, 1090); ctx.closePath(); ctx.fill();
        A.lightWings(ctx, T, yx - 6, yy - yh * 0.78, 300, P(36.6, 39.6), P(36.6, 40.4), [255, 214, 150]);
        V.longShadow(ctx, yx, yy, 300, 0.5, -1);
        V.figure(ctx, yx, yy, yh, { t: T, look: 0.5 * P(35.0, 37.0), hair: "short", coat: "jacket", build: 1.05, fill: "#030305", rim: hor2, rimA: 0.9, light: 1, glow: 0.35, seed: 2.1 }); ctx.restore(); }
      const COLS = [[255, 214, 160], [255, 200, 140], [255, 226, 170], [255, 190, 130], [255, 220, 150]];
      for (let i = 0; i < 5; i++) { const on = P(TIN[i], TIN[i] + 0.8) * (1 - P(15.6, 17.4)); if (on <= 0.01) continue; const x = 960 + (i - 2) * 170, y = 300 + Math.abs(i - 2) * 30 + Math.sin(T * 1.4 + i) * 4;
        C.glow(ctx, x, y, 60, COLS[i], 0.4 * on); A.feather(ctx, x, y, 56, -1.3 + (i - 2) * 0.18, COLS[i], on, 0.9); }
            V.motes(ctx, T, { n: 110, alpha: 0.55, cam: cam, seed: 71 });
      V.grade(ctx, { warm: 0.7, sun: [sx, sy], floorA: 0.55, cool: 0.15 });
      mural();
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Lo que nadie te dijo<br>de Ícaro", 1.0, 8.6, "font-size:96px", "kick", "QUIET MIND"),
        ("«No vueles<br>demasiado alto»", 34.0, 37.6, "font-size:90px; color:#ffe2c4", None, None)],
    1: [("I · El cielo estaba abierto", 0.0, 7.0, "font-size:84px; color:#ffe6cc", None, None),
        ("Cuando todo está cerrado,<br>mira hacia arriba.", 39.7, None, "font-size:88px; color:#fff0d8", None, None)],
    2: [("II · Pluma por pluma", 0.0, 7.0, "font-size:84px; color:#ffe6cc", None, None),
        ("Pluma por pluma,<br>empezando por la más pequeña.", 36.6, None, "font-size:84px; color:#ffe6c4", None, None)],
    3: [("III · Ni muy alto, ni muy bajo", 0.0, 7.0, "font-size:82px; color:#ffe6cc", None, None),
        ("El miedo también te hunde.<br>Vuela por en medio.", 39.6, None, "font-size:84px; color:#fff0d8", None, None)],
    4: [("IV · Desde abajo parecían dioses", 0.0, 7.0, "font-size:80px; color:#ffe6cc", None, None),
        ("También tiene miedo.<br>Solo que vuela de todos modos.", 35.5, None, "font-size:82px; color:#fff0d8", None, None)],
    5: [("V · No era el sol, era la prisa", 0.0, 7.0, "font-size:82px; color:#ffe6cc", None, None),
        ("No era el sol.<br>Era la prisa.", 37.9, None, "font-size:96px; color:#ffe2bf", None, None)],
    6: [("No te pide que dejes de volar.", 33.8, 36.9, "font-size:88px; color:#fff1de", None, None),
        ("Te pide que aprendas<br>a hacerlo.", 37.1, None, "font-size:96px; color:#fff1de", "kick", "QUIET MIND")],
}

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
        else: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {max(a + off + 3.0, dur - 1.4):.2f});\n' if i < n - 1 else f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {41.6 + off:.2f});\n'
        if kk:
            markup += f'    <div id="{cid}-k{j}" class="kick hbt" style="top:62px;">{ktxt}</div>\n'
            js += f'    tl.fromTo("#{cid}-k{j}", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "none" }}, {a + off + 0.6:.2f});\n'
            if b is not None: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {b + off:.2f});\n'
            elif i == n - 1: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {41.6 + off:.2f});\n'
    if i == n - 1:
        js += f'    tl.to(S("#{cid}-wrap"), {{ opacity: 0, duration: 1.2, ease: "none" }}, {dur - 1.4:.2f});\n'
    S.append((cid, start, dur, 0.0 if i == 0 else 1.0, markup, stage, js))

# align.py partió mal una frase del cap. IV; aquí se corrige.
_fix = {
    "y un campesino en su": "y un campesino en su arado",
    "arado levantaron la vista…": "levantaron la vista…",
}
CUES = [(a, b, _fix.get(t, t)) for a, b, t in _T['cues']]
