# L16 · "Lo que las abejas te enseñan" · plantilla P1 (lecciones de la naturaleza) · estética v2, 30 fps
# Mundo: prado y colmena del amanecer al final del verano; un paisaje distinto por lección (la danza dentro del panal,
# la gota en la flor y el frasco, la colmena bajo la nieve con su bola de calor, el enjambre colgado de la rama y las
# exploradoras, el libro de 1934 y el abejorro que vuela igual). Personaje y objeto clave dentro de x 460–1460, y 300–880.
# Fuentes: ver fuentes.md (Indiana DNR, The Apiarist, Cornell Chronicle, NPR, Smithsonian, Snopes, Caltech).
import json as _json
_T = _json.load(open('/home/claude/vL16/timing.json'))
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
      const AMB = [255, 176, 70], AMB2 = [255, 218, 150], WING = [214, 226, 240];
      // ---- trazos de luz y textos
      const curve = (x0, y0, x1, y1, bend, n) => { const pts = [], mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - bend; n = n || 40;
        for (let i = 0; i <= n; i++) { const q = i / n, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; pts.push([a * x0 + b * mx + c * x1, a * y0 + b * my + c * y1]); } return pts; };
      const glowLine = (pts, w, col, a, upto) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round";
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); };
      const label = (txt, x, y, size, col, a, garamond) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; if (!garamond) ctx.letterSpacing = "0.22em"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      const tag = (txt, a, y) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); label(txt, 960, y || 252, 26, [255, 222, 186], 0.85 * a); ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${Math.min(1, a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
      const fig = (x, y, h, o) => V.figure(ctx, x, y, h, Object.assign({ t: T }, o));
      // ---- abeja de perfil mirando a +x. s = escala (1 ≈ 40 px de largo). ph = fase del aleteo
      const bee = (x, y, s, ph, o) => { o = o || {}; ctx.save(); ctx.translate(x, y); if (o.rot) ctx.rotate(o.rot); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s);
        const fl = o.still ? 0.2 : Math.sin(ph), wa = (o.wingA ?? 0.42) * (o.alpha ?? 1), fill = o.fill || "#0c0907", fz = o.fuzzy ? 1.25 : 1;
        if (o.alpha != null) ctx.globalAlpha *= o.alpha;
        ctx.save(); ctx.globalCompositeOperation = "lighter";
        ctx.fillStyle = C.rgba(o.wingCol || WING, wa * (0.55 + 0.45 * Math.abs(fl))); ctx.beginPath(); ctx.ellipse(-1, -9 - 3 * fl, 13, 5.2, -0.55 - 0.55 * fl, 0, 6.283); ctx.fill();
        ctx.fillStyle = C.rgba(o.wingCol || WING, wa * 0.55); ctx.beginPath(); ctx.ellipse(-6, -6.5 - 2 * fl, 8.5, 3.4, -0.25 - 0.4 * fl, 0, 6.283); ctx.fill(); ctx.restore();
        ctx.fillStyle = fill; ctx.beginPath(); ctx.ellipse(-5, 0.5, 13 * fz, 7.6 * fz, 0.08, 0, 6.283); ctx.fill();
        ctx.beginPath(); ctx.ellipse(8, -1, 6.8 * fz, 6.2 * fz, 0, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.arc(15.8, 0.2, 4.7, 0, 6.283); ctx.fill();
        ctx.strokeStyle = fill; ctx.lineWidth = 1.1; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(18, -3); ctx.quadraticCurveTo(22, -9, 25.5, -8.5); ctx.moveTo(17, -3.6); ctx.quadraticCurveTo(19.5, -10.5, 22, -11.5);
        ctx.moveTo(4, 5); ctx.lineTo(1, 11); ctx.moveTo(8, 5); ctx.lineTo(8, 11.5); ctx.moveTo(11, 4.5); ctx.lineTo(14, 10.5); ctx.stroke();
        const st = o.stripe ?? 0.85; if (st > 0.01) { ctx.save(); ctx.beginPath(); ctx.ellipse(-5, 0.5, 13 * fz, 7.6 * fz, 0.08, 0, 6.283); ctx.clip(); ctx.fillStyle = C.rgba(o.stripeCol || [214, 140, 44], st);
          for (const sx of o.fuzzy ? [-8, 1] : [-13, -6, 1]) ctx.fillRect(sx, -10, o.fuzzy ? 5 : 3.2, 20); ctx.restore();
          if (o.fuzzy) { ctx.save(); ctx.beginPath(); ctx.ellipse(8, -1, 6.8 * fz, 6.2 * fz, 0, 0, 6.283); ctx.clip(); ctx.fillStyle = C.rgba(o.stripeCol || [214, 140, 44], st); ctx.fillRect(2, -9, 12, 6); ctx.restore(); } }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || AMB2, o.rimA); ctx.lineWidth = 1.3 / Math.max(0.6, s * 0.6);
          ctx.beginPath(); ctx.ellipse(-5, 0.5, 13 * fz, 7.6 * fz, 0.08, -2.2, 0.2); ctx.stroke(); ctx.beginPath(); ctx.arc(15.8, 0.2, 4.7, -1.8, 0.5); ctx.stroke(); }
        ctx.restore(); if (o.glow) C.glow(ctx, x, y, 46 * s, AMB, o.glow); };
      // ---- muchas abejas pequeñas (punto + ala) alrededor de (cx, cy)
      const swarm = (cx, cy, rx, ry, n, sd, o) => { o = o || {}; const r = C.rng(sd || 7), s0 = o.s || 0.3, a = o.a ?? 1; if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a;
        for (let i = 0; i < n; i++) { const an = r() * 6.283, d = Math.pow(r(), o.pow ?? 0.5), ph = r() * 6.28, sp = (0.6 + r()) * (o.speed ?? 1), s = s0 * (0.7 + 0.6 * r());
          const aa = an + T * 0.25 * sp * (o.orbit ?? 1), jit = o.jit ?? 10;
          const x = cx + Math.cos(aa) * d * rx + Math.sin(T * 2.3 * sp + ph) * jit, y = cy + Math.sin(aa) * d * ry + Math.cos(T * 1.9 * sp + ph) * jit * 0.7;
          if (o.full) bee(x, y, s, T * 55 + ph * 10, { flip: Math.sin(aa) * (o.orbit ?? 1) < 0, rimA: o.rimA || 0, stripe: o.stripe ?? 0.55, fill: o.fill, wingA: 0.3 });
          else { ctx.fillStyle = o.fill || "#0a0806"; ctx.beginPath(); ctx.ellipse(x, y, 16 * s, 9 * s, 0, 0, 6.283); ctx.fill();
            ctx.fillStyle = C.rgba(o.wingCol || WING, 0.32); ctx.beginPath(); ctx.ellipse(x - 2 * s, y - 9 * s * (0.6 + 0.4 * Math.abs(Math.sin(T * 47 + ph))), 12 * s, 5 * s, -0.4, 0, 6.283); ctx.fill();
            if (o.lit) { ctx.fillStyle = C.rgba(AMB, o.lit); ctx.fillRect(x - 6 * s, y - 3 * s, 5 * s, 6 * s); } } }
        ctx.restore(); };
      // ---- panal: celdas hexagonales; fn(i, j, x, y) → nivel de miel 0..1 (o < 0 = no dibujar)
      const hexP = (x, y, R) => { ctx.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI / 3 * k + Math.PI / 6; k ? ctx.lineTo(x + Math.cos(a) * R, y + Math.sin(a) * R) : ctx.moveTo(x + Math.cos(a) * R, y + Math.sin(a) * R); } ctx.closePath(); };
      const comb = (cx, cy, R, nx, ny, fn, o) => { o = o || {}; const w = Math.sqrt(3) * R; ctx.save(); ctx.lineWidth = o.lw || 3; ctx.strokeStyle = o.wax || "rgba(150,96,34,0.9)";
        const em = o.empty || [22, 13, 6], ho = o.honey || [236, 146, 40];
        for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const x = cx + (i - (nx - 1) / 2) * w + (j % 2 ? w / 2 : 0), y = cy + (j - (ny - 1) / 2) * 1.5 * R;
          const v = fn ? fn(i, j, x, y) : 0; if (v < 0) continue; hexP(x, y, R * 0.97); ctx.fillStyle = C.rgba(C.mixc(em, ho, C.clamp(v)), 1); ctx.fill(); ctx.stroke();
          if (v > 0.55 && o.shine) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(AMB2, 0.22 * (v - 0.55) / 0.45 * o.shine); ctx.beginPath(); ctx.ellipse(x - R * 0.25, y - R * 0.3, R * 0.32, R * 0.16, -0.5, 0, 6.283); ctx.fill(); ctx.restore(); } }
        ctx.restore(); };
      // ---- gota de miel (centro en x, y; r radio)
      const drop = (x, y, r, a) => { if (a <= 0.01 || r <= 0.3) return; C.glow(ctx, x, y, r * 5, AMB, 0.45 * a); ctx.save(); ctx.globalAlpha *= a; ctx.beginPath(); ctx.moveTo(x, y - r * 1.9);
        ctx.bezierCurveTo(x + r * 0.35, y - r * 1.2, x + r, y - r * 0.5, x + r, y); ctx.arc(x, y, r, 0, Math.PI); ctx.bezierCurveTo(x - r, y - r * 0.5, x - r * 0.35, y - r * 1.2, x, y - r * 1.9); ctx.closePath();
        const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, 0, x, y, r * 1.4); g.addColorStop(0, "rgb(255,232,160)"); g.addColorStop(0.5, "rgb(244,160,48)"); g.addColorStop(1, "rgb(150,70,10)"); ctx.fillStyle = g; ctx.fill();
        ctx.fillStyle = "rgba(255,250,230,0.8)"; ctx.beginPath(); ctx.ellipse(x - r * 0.35, y - r * 0.35, r * 0.18, r * 0.28, -0.4, 0, 6.283); ctx.fill(); ctx.restore(); };
      // ---- frasco (y = fondo). lev 0..1
      const jar = (x, y, w, h, lev, a) => { if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; const x0 = x - w / 2, y0 = y - h;
        ctx.fillStyle = "rgba(30,20,14,0.55)"; ctx.beginPath(); ctx.roundRect(x0, y0, w, h, 30); ctx.fill();
        if (lev > 0.005) { ctx.save(); ctx.beginPath(); ctx.roundRect(x0 + 6, y0 + 6, w - 12, h - 12, 26); ctx.clip(); const ly = y - 6 - (h - 12) * lev, wob = Math.sin(T * 2) * 3;
          const g = ctx.createLinearGradient(0, ly, 0, y); g.addColorStop(0, "rgb(255,196,90)"); g.addColorStop(1, "rgb(170,80,14)"); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x0, ly + wob); ctx.quadraticCurveTo(x, ly - wob, x0 + w, ly + wob); ctx.lineTo(x0 + w, y); ctx.lineTo(x0, y); ctx.closePath(); ctx.fill(); ctx.restore();
          C.glow(ctx, x, y - h * lev * 0.5, w * 1.1, AMB, 0.4 * lev * a); }
        ctx.strokeStyle = "rgba(255,226,180,0.55)"; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x0, y0, w, h, 30); ctx.stroke();
        ctx.fillStyle = "#130d08"; ctx.beginPath(); ctx.roundRect(x0 + w * 0.12, y0 - 34, w * 0.76, 30, 8); ctx.fill(); ctx.strokeStyle = "rgba(255,210,160,0.45)"; ctx.lineWidth = 2; ctx.stroke();
        ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = "rgba(255,240,220,0.25)"; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x0 + 26, y0 + 40); ctx.lineTo(x0 + 26, y - 50); ctx.stroke(); ctx.restore(); };
      // ---- flor (pie en x, y; h alto; g 0..1 abierta)
      const flower = (x, y, h, col, g, o) => { o = o || {}; const sw = Math.sin(T * 1.1 + x * 0.013) * h * 0.04, hx = x + sw, hy = y - h; ctx.save();
        ctx.strokeStyle = o.stem || "#0e140c"; ctx.lineWidth = Math.max(1.2, h * 0.02); ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x - sw, y - h * 0.5, hx, hy); ctx.stroke();
        ctx.fillStyle = o.stem || "#0e140c"; ctx.beginPath(); ctx.ellipse(x - h * 0.08, y - h * 0.35, h * 0.1, h * 0.03, 0.6, 0, 6.283); ctx.fill();
        const pr = h * 0.16 * (0.4 + 0.6 * g), np = o.np || 7; ctx.fillStyle = C.rgba(col, 1);
        for (let k = 0; k < np; k++) { const a = k / np * 6.283 + x * 0.01; ctx.beginPath(); ctx.ellipse(hx + Math.cos(a) * pr * 0.9, hy + Math.sin(a) * pr * 0.55, pr * 0.75, pr * 0.32, a, 0, 6.283); ctx.fill(); }
        ctx.fillStyle = C.rgba(o.center || [255, 196, 70], 1); ctx.beginPath(); ctx.ellipse(hx, hy, pr * 0.42, pr * 0.3, 0, 0, 6.283); ctx.fill(); ctx.restore();
        if (o.glow) C.glow(ctx, hx, hy, pr * 3, col, o.glow); return [hx, hy]; };
      const meadow = (yG, x0, x1, n, sd, a, o) => { o = o || {}; const r = C.rng(sd); const cols = o.cols || [[236, 200, 120], [210, 120, 150], [246, 226, 190], [170, 140, 220]];
        for (let i = 0; i < n; i++) { const x = x0 + r() * (x1 - x0), d = r(), h = (o.h || 60) * (0.5 + d), c = cols[Math.floor(r() * cols.length)];
          if (o.skip && o.skip(x)) { r(); continue; } flower(x, yG(x) + 4 + d * 10, h, C.mixc(o.tint || [20, 16, 18], c, (o.lit ?? 0.5) * (0.5 + 0.5 * d)), a, { np: 6 }); } };
      // ---- colmena de cajas (pie al centro en x, y). o.lit: piquera encendida; o.snow; o.cut: corte para ver adentro
      const hive = (x, y, s, o) => { o = o || {}; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); const fill = o.fill || "#0b0806";
        ctx.fillStyle = fill; ctx.fillRect(-70, -18, 8, 18); ctx.fillRect(62, -18, 8, 18); ctx.fillRect(-84, -26, 168, 10);
        for (let k = 0; k < 3; k++) { const yy = -26 - (k + 1) * 58; ctx.fillStyle = fill; ctx.fillRect(-74, yy, 148, 57);
          if ((o.rimA || 0) > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(o.rim || AMB2, o.rimA * 0.6); ctx.fillRect(72, yy + 2, 2, 53); ctx.fillStyle = C.rgba(o.rim || AMB2, o.rimA * 0.25); ctx.fillRect(-74, yy, 148, 1.5); ctx.restore(); } }
        ctx.fillStyle = fill; ctx.beginPath(); ctx.moveTo(-90, -200); ctx.lineTo(90, -200); ctx.lineTo(84, -218); ctx.lineTo(-84, -218); ctx.closePath(); ctx.fill();
        if ((o.lit || 0) > 0.01) { ctx.fillStyle = C.rgba(AMB, o.lit); ctx.fillRect(-40, -32, 80, 5); }
        if ((o.snow || 0) > 0.01) { ctx.fillStyle = C.rgba([220, 228, 240], o.snow); ctx.beginPath(); ctx.moveTo(-96, -218); for (let k = 0; k <= 12; k++) ctx.lineTo(-96 + k * 16, -218 - 14 - 7 * Math.sin(k * 1.7)); ctx.lineTo(96, -212); ctx.lineTo(-96, -212); ctx.closePath(); ctx.fill(); }
        ctx.restore(); if ((o.lit || 0) > 0.01) C.glow(ctx, x, y - 30 * s, 60 * s, AMB, 0.35 * o.lit); };
      // ---- árbol oscuro con rama larga hacia (bx, by)
      const tree = (x, y, h, bx, by, fill, rim, rimA) => { ctx.save(); ctx.fillStyle = fill; ctx.strokeStyle = fill; ctx.lineCap = "round";
        ctx.beginPath(); ctx.moveTo(x - 36, y); ctx.quadraticCurveTo(x - 20, y - h * 0.5, x - 14, y - h); ctx.lineTo(x + 14, y - h); ctx.quadraticCurveTo(x + 22, y - h * 0.5, x + 40, y); ctx.closePath(); ctx.fill();
        const br = (x0, y0, x1, y1, w0, bend) => { ctx.lineWidth = w0; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo((x0 + x1) / 2, (y0 + y1) / 2 - bend, x1, y1); ctx.stroke(); };
        br(x, y - h * 0.8, bx, by, 18, 40); br(x, y - h * 0.9, x - 260, y - h * 1.25, 14, 30); br(x, y - h, x + 60, y - h * 1.4, 12, 10);
        br((x + bx) / 2, (y - h * 0.8 + by) / 2 - 20, (x + bx) / 2 + 120, by - 150, 6, 10); br(bx - 60, by - 6, bx + 60, by - 70, 4, -10);
        const r = C.rng(5); for (let i = 0; i < 46; i++) { const q = r(), lx = C.lerp(x - 260, Math.min(bx + 80, 620), q), ly = C.lerp(y - h * 1.25, by - 60, r()) - 40 * r();
          const rr = 18 + 22 * r(); ctx.beginPath(); ctx.arc(lx + Math.sin(T * 0.9 + i) * 2, ly, rr, 0, 6.283); ctx.arc(lx + rr * 0.8, ly + rr * 0.3, rr * 0.7, 0, 6.283); ctx.arc(lx - rr * 0.7, ly + rr * 0.35, rr * 0.6, 0, 6.283); ctx.fill(); }
        if ((rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x + 14, y - h); ctx.quadraticCurveTo(x + 22, y - h * 0.5, x + 40, y); ctx.stroke(); }
        ctx.restore(); };
      // ---- tronco hueco (posible casa nueva). lit 0..1 = brillo del hueco
      const hollow = (x, y, h, w, fill, lit) => { ctx.save(); ctx.fillStyle = fill; ctx.beginPath(); ctx.moveTo(x - w * 0.6, y); ctx.lineTo(x - w * 0.45, y - h); ctx.lineTo(x - w * 0.1, y - h - 18); ctx.lineTo(x + w * 0.2, y - h + 6); ctx.lineTo(x + w * 0.45, y - h - 10); ctx.lineTo(x + w * 0.6, y); ctx.closePath(); ctx.fill();
        ctx.fillStyle = "#000"; ctx.beginPath(); ctx.ellipse(x, y - h * 0.55, w * 0.16, h * 0.12, 0, 0, 6.283); ctx.fill(); ctx.restore();
        if ((lit || 0) > 0.01) { C.glow(ctx, x, y - h * 0.55, w * 0.9, AMB, 0.55 * lit); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(AMB2, 0.8 * lit); ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(x, y - h * 0.55, w * 0.16 + 4, h * 0.12 + 4, 0, 0, 6.283); ctx.stroke(); ctx.restore(); } };
      // ---- suelo con borde orgánico. Devuelve yAt
      const field = (y0, colTop, colBot, o) => { o = o || {}; const yAt = (x) => y0 + (o.amp ?? 4) * V.fbm(x * 0.004, o.seed || 5, 3);
        ctx.save(); ctx.beginPath(); ctx.moveTo(-800, H + 700); for (let x = -800; x <= W + 800; x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(W + 800, H + 700); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0, 0, y0 + (o.depth || 260)); g.addColorStop(0, C.rgba(colTop, 1)); g.addColorStop(1, C.rgba(colBot, 1)); ctx.fillStyle = g; ctx.fill();
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 1.6; ctx.beginPath(); for (let x = -800; x <= W + 800; x += 10) x === -800 ? ctx.moveTo(x, yAt(x)) : ctx.lineTo(x, yAt(x)); ctx.stroke(); }
        ctx.restore(); return yAt; };
      // ---- copos (pantalla completa)
      const snow = (n, a, sd, sp) => { if (a <= 0.01) return; const r = C.rng(sd || 51); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
        for (let i = 0; i < n; i++) { const z = 0.3 + r() * 1.2, bx = r(), by = r(), ph = r() * 6.28, v = (0.4 + r() * 0.6) * z * (sp || 1);
          const x = ((bx * (W + 200) + Math.sin(T * 0.6 + ph) * 26 * z + T * 10 * z) % (W + 200) + W + 200) % (W + 200) - 100, y = ((T * 50 * v + by * (H + 200)) % (H + 200) + H + 200) % (H + 200) - 100;
          ctx.fillStyle = C.rgba([226, 232, 246], a * Math.min(1, z) * (0.35 + 0.65 * r())); ctx.beginPath(); ctx.arc(x, y, 0.8 + z * 1.9, 0, 6.283); ctx.fill(); }
        ctx.restore(); };
      // ---- ondas de voz (gritos)
      const shout = (x, y, dir, a) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round";
        for (let k = 0; k < 4; k++) { const q = ((T * 1.6 + k / 4) % 1), r = 20 + q * 150; ctx.strokeStyle = C.rgba([255, 150, 110], a * (1 - q) * 0.8); ctx.lineWidth = 4 * (1 - q) + 1;
          ctx.beginPath(); ctx.arc(x, y, r, dir > 0 ? -0.6 : Math.PI - 0.6, dir > 0 ? 0.6 : Math.PI + 0.6); ctx.stroke(); } ctx.restore(); };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: una abeja en la punta del dedo; miles construyen ciudades de cera; trabajar juntas; el título
ST0 = """
      const shot = T < 8.4 ? 0 : (T < 23.4 ? 1 : 2);
      if (shot === 0) {
        // antes del amanecer: tú, la mano extendida; una abeja llega y se posa en la punta del dedo
        const cam = { x: K([[-1, -20], [8.4, 30]]), y: 0, z: K([[-1, 1.0], [8.4, 1.22]]), fx: 1090, fy: 700 };
        const hor = [214, 140, 110], hor2 = [255, 200, 150];
        V.sky(ctx, [[0, [8, 9, 22]], [0.5, [46, 38, 64]], [0.8, hor], [1, hor2]], 0, 860);
        D.stars(ctx, T, 0.4, 11, 200, 560, 0.002);
        const [sx, sy] = V.proj(cam, 0.05, 1500, 850); V.sun(ctx, sx, sy, 20, 0.6); V.rays(ctx, sx, sy, T, 0.25, { n: 18, col: [255, 196, 140], seed: 5 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 852, amp: 90, freq: 0.0022, seed: 11, col: C.mixc(hor, [44, 36, 58], 0.55), colB: C.mixc(hor, [30, 26, 40], 0.7), rim: hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, 846, 70, hor, 0.4); });
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 862, col: C.mixc(hor, [8, 7, 12], 0.88), h: 50, seed: 9, win: 0.2 }); V.haze(ctx, 862, 26, hor, 0.2); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [14, 12, 16], [3, 3, 5], { seed: 3, rim: hor2, rimA: 0.35 });
          meadow(yG, -300, 2200, 70, 4, 0.8, { h: 56, lit: 0.3, skip: (x) => Math.abs(x - 900) < 90 });
          V.longShadow(ctx, 900, 866, 260, 0.45, -1);
          fig(900, 866, 330, { reach: P(-0.5, 1.6) * 0.9, reachA: 1.25, look: 0.1, coat: "jacket", build: 1.08, fill: "#040305", rim: hor2, rimA: 0.7, light: 1, glow: 0.25, seed: 1.7 });
          const land = P(2.0, 5.2), hx = 998, hy = 646, bx = C.lerp(1500, hx + 4, land) + Math.sin(T * 3) * 30 * (1 - land), by = C.lerp(420, hy - 14, land) + Math.sin(T * 4.3) * 24 * (1 - land);
          bee(bx, by, 0.95, T * 70, { still: land > 0.98 && T > 5.4, rimA: 0.8, glow: 0.25 + 0.25 * land, stripe: 0.9 }); });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 31 });
        V.grade(ctx, { warm: 0.45, sun: [sx, sy], floorA: 0.55, cool: 0.22 });
        dip(P(7.8, 8.4));
      } else if (shot === 1) {
        // adentro: el panal. Celdas doradas que se encienden; cientos de abejas; el frío en los bordes (15–19)
        const cam = { x: K([[8.4, 60], [23.4, -60]]), y: K([[8.4, 20], [23.4, -10]]), z: K([[8.4, 1.25], [23.4, 1.0]]), fx: 960, fy: 560 };
        ctx.fillStyle = "#070403"; ctx.fillRect(0, 0, W, H);
        const fillT = (x, y) => { const d = Math.hypot(x - 960, (y - 560) * 1.3); return C.clamp((T - 9.0 - d / 260) / 2.2); };
        V.camLayer(ctx, cam, 1.0, () => {
          comb(960, 560, 48, 26, 17, (i, j, x, y) => { const e = V.fbm(i * 0.31 + j * 0.17, 5, 2); return fillT(x, y) * (0.55 + 0.45 * e) * (e > -0.6 ? 1 : 0); }, { lw: 4, shine: 1 });
          C.glow(ctx, 960, 560, 700, AMB, 0.25 * P(9, 14));
          const r = C.rng(41); for (let i = 0; i < 46; i++) { const x0 = 160 + r() * 1600, y0 = 230 + r() * 640, sp = (r() - 0.5) * 30, ph = r() * 6.28;
            bee(x0 + T * sp + Math.sin(T * 0.8 + ph) * 18, y0 + Math.cos(T * 0.6 + ph) * 10, 1.3 + r() * 0.5, T * 8 + ph, { flip: sp < 0, rot: Math.sin(ph) * 0.4, still: true, rimA: 0.5, stripe: 0.75, wingA: 0.25 }); } });
        // escarcha en los bordes al hablar de inviernos
        const fr = PL(15.0, 16.4, 19.0, 21.0); if (fr > 0.01) { ctx.save(); const g = ctx.createRadialGradient(960, 540, 420, 960, 540, 1150); g.addColorStop(0, "rgba(120,160,220,0)"); g.addColorStop(1, `rgba(150,185,235,${0.55 * fr})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); }
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 33, col: [255, 200, 120] });
        V.grade(ctx, { warm: 0.6, sun: [960, 520], floorA: 0.6, cool: 0.1 });
        dip(1 - P(8.4, 9.1)); dip(P(22.8, 23.4));
      } else {
        // el prado al amanecer: tú caminas entre flores; la colmena; el ir y venir de miles
        const cam = { x: K([[23.4, -40], [42.6, 30]]), y: 0, z: K([[23.4, 1.08], [42.6, 1.0]]), fx: 960, fy: 866 };
        const up = P(23.4, 40), hor = C.mixc([226, 140, 100], [252, 170, 104], up), hor2 = C.mixc([255, 196, 140], [255, 224, 168], up);
        V.sky(ctx, [[0, [10, 12, 28]], [0.5, C.mixc([52, 42, 70], [80, 60, 90], up)], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1440, C.lerp(850, 760, up)); V.sun(ctx, sx, sy, 24, 0.8 + 0.2 * up); V.rays(ctx, sx, sy, T, 0.35 + 0.2 * up, { n: 24, col: [255, 206, 150], seed: 7 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 120, freq: 0.0019, seed: 13, col: C.mixc(hor, [50, 40, 62], 0.5), colB: C.mixc(hor, [34, 28, 44], 0.65), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 840, 80, hor, 0.42); });
        V.camLayer(ctx, cam, 0.4, () => { V.range(ctx, { base: 858, amp: 50, freq: 0.003, seed: 6, col: C.mixc(hor, [18, 15, 24], 0.72), colB: C.mixc(hor, [12, 10, 16], 0.82), rim: hor2, rimA: 0.2, sunX: sx }); V.haze(ctx, 856, 40, hor, 0.3); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 13, 14], [3, 3, 4], { seed: 5, rim: hor2, rimA: 0.45 });
          hive(1270, yG(1270) + 4, 0.95, { lit: 0.8, rim: hor2, rimA: 0.5 });
          meadow(yG, -300, 2200, 110, 8, 1, { h: 64, lit: 0.55, skip: (x) => Math.abs(x - 1270) < 110 });
          // el ir y venir: abejas entre las flores y la colmena
          for (let i = 0; i < 26; i++) { const q = ((T * 0.09 + hsh(i)) % 1), x0 = 200 + hsh(i + 9) * 900, y0 = 800 - hsh(i + 3) * 60, x1 = 1270, y1 = yG(1270) - 34;
            const g = i % 2 ? q : 1 - q, x = C.lerp(x0, x1, g), y = C.lerp(y0, y1, g) - Math.sin(g * 3.1416) * (120 + 80 * hsh(i + 5)) + Math.sin(T * 6 + i) * 5;
            bee(x, y, 0.42, T * 60 + i, { flip: (i % 2 ? 1 : -1) * (x1 - x0) < 0, rimA: 0.7, stripe: 0.6, wingA: 0.35 }); }
          const x0 = 700, wk = P(23.6, 31.6), x = x0 + wk * 220; V.longShadow(ctx, x, 866, 280, 0.5, -1);
          fig(x, 866, 300, { walk: wk > 0.001 && wk < 0.999 ? (x - x0) / (300 / 180 * 22.3) : null, look: 0.15 * P(31, 33), coat: "long", build: 1.06, fill: "#040305", rim: hor2, rimA: 0.75, light: 1, glow: 0.3, seed: 2.4 }); });
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 37, col: [255, 210, 150] });
        V.grade(ctx, { warm: 0.55 + 0.2 * up, sun: [sx, sy], floorA: 0.55, cool: 0.2 });
        dip(1 - P(23.4, 24.1));
      }
"""

# ---------------------------------------------------------------- CH1 la danza: del campo a la colmena; el baile en ocho (von Frisch); tú vuelves por quien sigue buscando
ST1 = """
      const shot = T < 11.6 ? 0 : (T < 32.2 ? 1 : 2);
      if (shot === 0) {
        // un campo lleno de flores; la abeja lo encuentra y vuelve a la colmena
        const cam = { x: K([[-1, -80], [11.6, 60]]), y: 0, z: K([[-1, 1.0], [11.6, 1.1]]), fx: 960, fy: 866 };
        const hor = [244, 160, 104], hor2 = [255, 222, 168];
        V.sky(ctx, [[0, [14, 18, 38]], [0.5, [86, 70, 98]], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 560, 720); V.sun(ctx, sx, sy, 26, 1); V.rays(ctx, sx, sy, T, 0.5, { n: 26, col: [255, 214, 160], seed: 9 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 840, amp: 110, freq: 0.002, seed: 21, col: C.mixc(hor, [56, 44, 66], 0.45), colB: C.mixc(hor, [36, 30, 46], 0.6), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 836, 80, hor, 0.45); });
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 858, col: C.mixc(hor, [10, 9, 14], 0.85), h: 46, seed: 4, win: 0 }); V.haze(ctx, 858, 30, hor, 0.25); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 7, rim: hor2, rimA: 0.5 });
          meadow(yG, -400, 2300, 170, 12, 1, { h: 70, lit: 0.8, skip: (x) => Math.abs(x - 1380) < 100 });
          hive(1380, yG(1380) + 4, 0.9, { lit: 0.7, rim: hor2, rimA: 0.55 });
          V.longShadow(ctx, 760, 866, 260, 0.5, 1);
          fig(760, 866, 290, { look: 0.1, pockets: 0.6, coat: "jacket", build: 1.05, fill: "#040305", rim: hor2, rimA: 0.75, light: -1, glow: 0.3, seed: 3.1 });
          const go = P(4.0, 9.6), bx = C.lerp(560, 1380, go) + Math.sin(T * 2.4) * 40 * (go < 0.01 ? 1 : 0), by = C.lerp(700, yG(1380) - 40, go) - Math.sin(go * 3.1416) * 220 + Math.sin(T * 5) * 8;
          bee(bx, by, 0.9, T * 70, { rimA: 0.8, glow: 0.3, stripe: 0.9 });
          if (go > 0.01 && go < 0.99) glowLine(curve(560, 700, bx, by, 60, 30), 1.4, AMB2, 0.25, 1); });
        V.motes(ctx, T, { n: 100, alpha: 0.55, cam: cam, seed: 41, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.75, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dip(P(11.0, 11.6));
      } else if (shot === 1) {
        // dentro del panal: la danza en ocho. El tramo recto apunta hacia el sol (dirección); su duración, la distancia
        const cam = { x: 0, y: K([[11.6, 30], [32.2, -10]]), z: K([[11.6, 1.0], [24, 1.12], [32.2, 1.06]]), fx: 960, fy: 580 };
        ctx.fillStyle = "#060403"; ctx.fillRect(0, 0, W, H);
        const CX = 960, CY = 600, th = -0.5, dx = Math.sin(th), dy = -Math.cos(th), px = -dy, py = dx, L = 120;
        const pos = (TT) => { const per = 3.4, u0 = (TT - 11.6) / per, cyc = Math.floor(u0), q = u0 - cyc;
          if (q < 0.5) { const u = q / 0.5, w = Math.sin(u * 44) * 9; return [CX - dx * L + dx * 2 * L * u + px * w, CY - dy * L + dy * 2 * L * u + py * w]; }
          const u = (q - 0.5) / 0.5, side = cyc % 2 ? 1 : -1, a = Math.PI * u; return [CX + dx * L * Math.cos(a) + px * side * Math.sin(a) * 95, CY + dy * L * Math.cos(a) + py * side * Math.sin(a) * 95]; };
        V.camLayer(ctx, cam, 1.0, () => {
          comb(960, 580, 44, 28, 18, (i, j, x, y) => 0.35 + 0.35 * V.fbm(i * 0.4 + j * 0.3, 9, 2), { lw: 3.5, shine: 0.6, empty: [18, 11, 5], honey: [170, 100, 30] });
          C.glow(ctx, CX, CY, 520, AMB, 0.3);
          // las hermanas alrededor, mirando a la que baila
          const r = C.rng(61); for (let i = 0; i < 22; i++) { const an = i / 22 * 6.283 + r() * 0.2, rr = 250 + r() * 90, x = CX + Math.cos(an) * rr * 1.25, y = CY + Math.sin(an) * rr * 0.9;
            bee(x, y, 1.5, T * 6 + i, { rot: an + Math.PI + (Math.cos(an) < 0 ? 0 : 0), still: true, rimA: 0.45, stripe: 0.7, wingA: 0.22 }); }
          // el camino del ocho, que se va dibujando
          const ga = P(14, 18) * (1 - P(30.6, 32.2)); if (ga > 0.01) { const pts = []; for (let k = 0; k <= 120; k++) pts.push(pos(11.6 + k / 120 * 6.8)); glowLine(pts, 2, AMB2, 0.45 * ga, 1); }
          const a = pos(T), b = pos(T - 0.04), rot = Math.atan2(a[1] - b[1], a[0] - b[0]);
          bee(a[0], a[1], 2.1, T * 90, { rot: rot, rimA: 0.9, glow: 0.35, stripe: 0.9, wingA: 0.5 }); });
        // el sol fuera del panal y el ángulo
        const da = PL(19.0, 20.4, 27.0, 28.4); if (da > 0.01) { const [ax, ay] = [CX + dx * 230, CY + dy * 230];
          glowLine([[CX, CY + 40], [CX, CY - 290]], 1.4, [255, 240, 220], 0.4 * da, 1); glowLine([[CX - dx * 150, CY - dy * 150], [ax, ay]], 2.4, AMB2, 0.9 * da, 1);
          const arc = []; for (let k = 0; k <= 20; k++) { const an = -Math.PI / 2 + th * k / 20; arc.push([CX + Math.cos(an) * 120, CY + Math.sin(an) * 120]); } glowLine(arc, 1.6, [255, 240, 220], 0.7 * da, 1);
          label("HACIA DÓNDE  ·  QUÉ TAN LEJOS", 960, 252, 26, [255, 222, 186], da); }
        tag("KARL VON FRISCH", PL(12.0, 12.8, 18.6, 19.2));
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 43, col: [255, 200, 120] });
        V.grade(ctx, { warm: 0.55, sun: [960, 560], floorA: 0.6, cool: 0.1 });
        dip(1 - P(11.6, 12.3)); dip(P(31.6, 32.2));
      } else {
        // tú, con tu camino de luz detrás; alguien todavía busca (42.8); vuelves y le enseñas el camino
        const turn = T > 44.4, reach = P(44.6, 46.4), cam = { x: K([[32.2, 40], [52.4, -30]]), y: 0, z: K([[32.2, 1.12], [52.4, 1.0]]), fx: 960, fy: 866 };
        const hor = [246, 164, 108], hor2 = [255, 222, 170];
        V.sky(ctx, [[0, [16, 20, 42]], [0.5, [92, 74, 102]], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1500, 700); V.sun(ctx, sx, sy, 26, 1); V.rays(ctx, sx, sy, T, 0.5, { n: 24, col: [255, 214, 160], seed: 11 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 130, freq: 0.0018, seed: 31, col: C.mixc(hor, [56, 44, 66], 0.45), colB: C.mixc(hor, [36, 30, 46], 0.6), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 840, 80, hor, 0.45); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 9, rim: hor2, rimA: 0.5 });
          meadow(yG, 1300, 2400, 60, 14, 1, { h: 70, lit: 0.8 });
          // tu camino: de las flores hasta ti
          glowLine(curve(1700, 856, 1180, 862, 40, 40), 2.4, AMB2, 0.6, 1);
          const show = P(42.6, 43.8);
          glowLine(curve(1150, 862, 640, 864, 30, 40), 2.4, AMB2, 0.75 * reach, reach);
          V.longShadow(ctx, 1150, 866, 260, 0.5, -1);
          fig(1150, 866, 300, { flip: turn, look: 0.15, reach: reach * 0.7, reachA: 1.45, coat: "jacket", build: 1.08, fill: "#040305", rim: hor2, rimA: 0.8, light: turn ? -1 : 1, glow: 0.3, seed: 3.3 });
          fig(640, 866, 270, { hunch: 0.9 * (1 - 0.6 * reach), look: 0.3 * reach, pockets: 1, coat: "long", hair: "long", build: 0.95, fill: C.rgba(C.mixc([40, 34, 44], [4, 3, 5], 0.4 + 0.6 * show), 1), rim: hor2, rimA: 0.6 * show, light: 1, glow: 0.2 * reach, seed: 6.6 });
          bee(C.lerp(1300, 700, reach), 600 - Math.sin(reach * 3.14) * 80 + Math.sin(T * 4) * 6, 0.55, T * 70, { flip: true, rimA: 0.7, glow: 0.2, stripe: 0.8 }); });
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 47, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.7, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dip(1 - P(32.2, 32.9));
      }
"""

# ---------------------------------------------------------------- CH2 la gota: 1/12 de cucharadita; de flor en flor; el frasco hecho de miles de gotas; tu gota
ST2 = """
      const shot = T < 21.3 ? 0 : (T < 31.3 ? 1 : 2);
      if (shot === 0) {
        // primer plano: flores grandes; la abeja; una sola gota que se forma (4–12) y se queda
        const cam = { x: K([[-1, -30], [21.3, 30]]), y: 0, z: K([[-1, 1.0], [21.3, 1.08]]), fx: 960, fy: 700 };
        const hor = [236, 150, 104], hor2 = [255, 214, 160];
        V.sky(ctx, [[0, [12, 14, 30]], [0.5, [70, 56, 84]], [0.85, hor], [1, hor2]], 0, 1080);
        const [sx, sy] = V.proj(cam, 0.05, 1500, 640); V.sun(ctx, sx, sy, 40, 0.9); V.rays(ctx, sx, sy, T, 0.4, { n: 22, col: [255, 214, 160], seed: 13 });
        V.camLayer(ctx, cam, 0.3, () => { const r = C.rng(17); for (let i = 0; i < 26; i++) { const x = -200 + r() * 2300; C.glow(ctx, x, 560 + r() * 300, 50 + r() * 60, C.mixc(hor, [255, 220, 160], r()), 0.12 + 0.1 * r()); } });
        const FL = [[700, 980, 330, [226, 170, 210]], [960, 1000, 420, [250, 210, 120]], [1230, 980, 340, [236, 236, 210]]];
        V.camLayer(ctx, cam, 1.0, () => { FL.forEach(([x, y, h, c], i) => flower(x, y, h, C.mixc([60, 40, 40], c, 0.75), 1, { np: 8, stem: "#0c120a", glow: 0.15 }));
          // la abeja: posada en la flor central; luego de flor en flor (14.5–19); luego se va
          const tour = C.clamp((T - 14.5) / 4.6), seg = Math.min(2, Math.floor(tour * 3)), q = C.ease(tour * 3 - seg);
          const stops = [[960, 560], [700, 630], [1230, 620], [960, 560]];
          let bx, by; if (T < 14.5) { bx = 950 + Math.sin(T * 1.3) * 6; by = 556 + Math.sin(T * 2.1) * 3; } else if (tour < 1) { const A = stops[seg], B = stops[seg + 1]; bx = C.lerp(A[0], B[0], q); by = C.lerp(A[1], B[1], q) - Math.sin(q * 3.1416) * 90; }
          else { const g = P(19.0, 21.3); bx = C.lerp(960, 1700, g); by = C.lerp(560, 300, g) + Math.sin(T * 5) * 6; }
          bee(bx, by, 2.3, T * 80, { still: T < 14.3, flip: tour > 0 && tour < 1 && seg === 0, rimA: 0.9, glow: 0.3, stripe: 0.9, wingA: 0.45 });
          const g = P(4.3, 12.0); drop(960, 430, 4 + 20 * g, P(4.0, 5.0)); });
        tag("1/12 DE CUCHARADITA", PL(7.0, 7.8, 14.0, 14.6));
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 51, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.6, sun: [sx, sy], floorA: 0.5, cool: 0.18 });
        dip(P(20.7, 21.3));
      } else if (shot === 1) {
        // el frasco hecho de miles de gotas; las abejas que las dejaron se apagan (26.8–31)
        const cam = { x: 0, y: K([[21.3, 30], [31.3, 0]]), z: K([[21.3, 1.0], [31.3, 1.1]]), fx: 960, fy: 760 };
        const bg = ctx.createRadialGradient(960, 600, 0, 960, 600, 1100); bg.addColorStop(0, "#2a1708"); bg.addColorStop(1, "#050302"); ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
        const lev = C.lerp(0.06, 0.92, P(21.6, 30.6)), fade = 1 - P(26.8, 30.4);
        V.camLayer(ctx, cam, 1.0, () => {
          // fila de miles de abejas arriba
          swarm(960, 340, 820, 70, 260, 71, { s: 0.36, a: 0.35 + 0.65 * fade, pow: 0.8, orbit: 0.15, jit: 6, lit: 0.7 });
          // gotas que caen al frasco
          for (let i = 0; i < 60; i++) { const q = ((T * 0.45 + hsh(i)) % 1), x0 = 180 + hsh(i + 7) * 1560, y0 = 340 + (hsh(i + 2) - 0.5) * 90, x1 = 960 + (hsh(i + 4) - 0.5) * 120, y1 = 470;
            const x = C.lerp(x0, x1, q * q), y = C.lerp(y0, y1, q) + Math.sin(q * 3.14) * 40; drop(x, y, 4, Math.sin(q * 3.14) * (0.4 + 0.6 * fade)); }
          jar(960, 860, 300, 360, lev, 1); });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 53, col: [255, 200, 120] });
        V.grade(ctx, { warm: 0.6, sun: [960, 600], floorA: 0.6, cool: 0.08 });
        dip(1 - P(21.3, 22.0)); dip(P(30.7, 31.3));
      } else {
        // tú, con tu gota en la mano; otros, a lo lejos, con la suya; juntas llenan el frasco (42.5–46)
        const cam = { x: K([[31.3, 40], [52.7, -20]]), y: 0, z: K([[31.3, 1.1], [52.7, 1.0]]), fx: 960, fy: 866 };
        const up = P(31.3, 46), hor = C.mixc([220, 136, 100], [250, 172, 108], up), hor2 = C.mixc([255, 196, 140], [255, 226, 170], up);
        V.sky(ctx, [[0, [10, 12, 28]], [0.5, C.mixc([46, 38, 64], [86, 66, 94], up)], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1500, C.lerp(860, 740, up)); V.sun(ctx, sx, sy, 24, 0.7 + 0.3 * up); V.rays(ctx, sx, sy, T, 0.3 + 0.25 * up, { n: 22, col: [255, 210, 150], seed: 15 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 100, freq: 0.002, seed: 41, col: C.mixc(hor, [50, 40, 62], 0.5), colB: C.mixc(hor, [34, 28, 44], 0.65), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 840, 80, hor, 0.42); });
        const join = P(42.4, 46.0);
        V.camLayer(ctx, cam, 0.6, () => { const yF = (x) => 862; for (let k = 0; k < 6; k++) { const x = k < 3 ? 120 + k * 120 : 1520 + (k - 3) * 130, h = 150 - (k % 3) * 10;
            fig(x, 862, h, { flip: k >= 3, reach: 0.5, reachA: 1.3, coat: k % 2 ? "long" : "jacket", hair: k % 3 === 1 ? "long" : "short", build: 0.95 + 0.05 * k, fill: C.rgba(C.mixc(hor, [6, 5, 8], 0.86), 1), rim: hor2, rimA: 0.4, light: 1, seed: 9 + k });
            const hx = x + (k >= 3 ? -1 : 1) * h * 0.3, hy = 862 - h * 0.56, tx = 1160, ty = 600, g = C.clamp(join * 1.3 - k * 0.05); drop(C.lerp(hx, tx, g), C.lerp(hy, ty, g) - Math.sin(g * 3.14) * 60, 5, 1 - 0.6 * g); } });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 13, 14], [3, 3, 4], { seed: 11, rim: hor2, rimA: 0.45 });
          meadow(yG, -300, 2200, 80, 19, 1, { h: 60, lit: 0.5, skip: (x) => x > 700 && x < 1300 });
          ctx.fillStyle = "#070504"; ctx.beginPath(); ctx.ellipse(1160, yG(1160) - 6, 70, 14, 0, 0, 6.283); ctx.fill(); ctx.fillRect(1100, yG(1160) - 70, 120, 66);
          jar(1160, yG(1160) - 70, 130, 170, C.lerp(0.15, 0.95, join), 1);
          V.longShadow(ctx, 820, 866, 260, 0.5, -1);
          fig(820, 866, 300, { reach: 0.65 * (1 - 0.3 * join), reachA: 1.35, look: 0.1, coat: "jacket", build: 1.08, fill: "#040305", rim: hor2, rimA: 0.8, light: 1, glow: 0.3, seed: 4.4 });
          const hx = 820 + 300 * 0.33, hy = 866 - 300 * 0.55, g = join; drop(C.lerp(hx, 1160, g), C.lerp(hy, 600, g) - Math.sin(g * 3.14) * 50, 9 - 3 * g, P(32.0, 33.4) * (1 - 0.6 * g)); });
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 57, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.55 + 0.2 * up, sun: [sx, sy], floorA: 0.55, cool: 0.2 });
        dip(1 - P(31.3, 32.0));
      }
"""

# ---------------------------------------------------------------- CH3 el invierno: la colmena en la nieve; por dentro la bola de abejas; juntas sí; tú en tu invierno; los tuyos se acercan
ST3 = """
      const shot = T < 24.3 ? 0 : (T < 29.6 ? 1 : 2);
      if (shot === 0) {
        // noche de nieve: la colmena; la cámara se acerca y la vemos por dentro (8.5–): la bola apretada, el calor en el centro
        const cut = P(8.4, 10.6), heat = P(12.8, 18.0), cam = { x: 0, y: K([[-1, 0], [24.3, -20]]), z: K([[-1, 1.0], [8.4, 1.12], [12, 1.6], [24.3, 1.75]]), fx: 960, fy: 700 };
        V.sky(ctx, [[0, [6, 8, 18]], [0.6, [26, 32, 52]], [0.85, [60, 70, 96]], [1, [80, 90, 116]]], 0, 860);
        D.stars(ctx, T, 0.5, 19, 220, 600, 0.002);
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 840, amp: 120, freq: 0.002, seed: 51, col: [52, 60, 84], colB: [34, 40, 58], rim: [200, 212, 236], rimA: 0.25, sunX: 400 }); V.haze(ctx, 836, 80, [90, 100, 130], 0.35); });
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 858, col: [16, 18, 28], h: 60, seed: 12, win: 0 }); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [150, 158, 180], [40, 44, 58], { seed: 13, rim: [230, 236, 250], rimA: 0.4, depth: 200 });
          hive(960, yG(960) + 4, 1.45, { fill: "#0a0a10", snow: 0.95, lit: 0.0, rim: [200, 212, 236], rimA: 0.3 });
          if (cut > 0.01) { // corte: el interior
            ctx.save(); ctx.globalAlpha = cut; ctx.fillStyle = "#120a05"; ctx.fillRect(960 - 100, yG(960) + 4 - 1.45 * 200, 200, 1.45 * 174); ctx.restore();
            ctx.save(); ctx.beginPath(); ctx.rect(960 - 100, yG(960) + 4 - 1.45 * 200, 200, 1.45 * 174); ctx.clip(); ctx.globalAlpha = cut;
            comb(960, yG(960) - 150, 13, 18, 22, (i, j) => 0.2 + 0.2 * V.fbm(i * 0.5 + j * 0.3, 3, 2), { lw: 1.5, empty: [26, 16, 8], honey: [120, 70, 20] });
            const cy = yG(960) - 150, jit = heat * 1.6; C.glow(ctx, 960, cy, 140, AMB, 0.35 * cut + 0.45 * heat);
            swarm(960 + Math.sin(T * 40) * jit, cy, 62, 66, 220, 81, { s: 0.22, pow: 0.6, orbit: 0.05, jit: 2 + jit, lit: 0.5 + 0.4 * heat });
            ctx.restore(); }
          V.grass(ctx, T, yG, -300, 2200, { n: 60, seed: 21, h: 12, col: "#1a1e2a", skip: (x) => Math.abs(x - 960) < 160 }); });
        snow(160, 0.8, 61, 1);
        tag("ADENTRO, CALOR", PL(18.0, 18.8, 23.2, 23.9));
        const fr = 0.4; ctx.save(); const g = ctx.createRadialGradient(960, 560, 380, 960, 560, 1150); g.addColorStop(0, "rgba(120,160,220,0)"); g.addColorStop(1, `rgba(150,185,235,${0.35 * fr})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
        V.grade(ctx, { warm: 0.2 * heat, sun: [960, 600], floorA: 0.5, cool: 0.35 });
        dip(P(23.7, 24.3));
      } else if (shot === 1) {
        // la bola de calor, de cerca: ninguna sola; juntas, sí
        const cam = { x: 0, y: 0, z: K([[24.3, 1.0], [29.6, 1.12]]), fx: 960, fy: 560 };
        ctx.fillStyle = "#050404"; ctx.fillRect(0, 0, W, H);
        V.camLayer(ctx, cam, 1.0, () => { comb(960, 560, 46, 26, 16, (i, j) => 0.18 + 0.15 * V.fbm(i * 0.4 + j * 0.3, 4, 2), { lw: 3, empty: [16, 10, 6], honey: [100, 60, 20] });
          const w = P(27.0, 29.0); C.glow(ctx, 960, 560, 520, AMB, 0.4 + 0.3 * w); C.glow(ctx, 960, 560, 200, AMB2, 0.3 + 0.3 * w);
          swarm(960, 560, 300, 260, 170, 83, { full: true, s: 0.85, pow: 0.55, orbit: 0.06, jit: 3, rimA: 0.6, stripe: 0.7 });
          bee(C.lerp(300, 700, P(24.6, 27.0)), 330 + Math.sin(T * 4) * 8, 0.9, T * 70, { rimA: 0.8, stripe: 0.8, alpha: 1 - P(26.4, 27.2) }); });
        ctx.save(); const g = ctx.createRadialGradient(960, 540, 360, 960, 540, 1150); g.addColorStop(0, "rgba(120,160,220,0)"); g.addColorStop(1, "rgba(150,185,235,0.4)"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
        V.grade(ctx, { warm: 0.6, sun: [960, 560], floorA: 0.6, cool: 0.15 });
        dip(1 - P(24.3, 24.9)); dip(P(29.0, 29.6));
      } else {
        // tú, en tu invierno: solo, encorvado (30–37.8); los tuyos llegan (37.8–43) y se hace un calor entre ustedes
        const come = P(37.8, 43.0), warm = P(40.5, 45.0), cam = { x: 0, y: 0, z: K([[29.6, 1.0], [37.8, 1.06], [49.5, 1.12]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, [6, 8, 18]], [0.6, [24, 30, 48]], [0.85, [56, 64, 90]], [1, [76, 86, 110]]], 0, 860);
        D.stars(ctx, T, 0.45, 23, 220, 600, 0.002);
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 844, amp: 100, freq: 0.0021, seed: 57, col: [48, 56, 80], colB: [32, 38, 56], rim: [200, 212, 236], rimA: 0.2, sunX: 400 }); V.haze(ctx, 840, 80, [90, 100, 130], 0.35); });
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 860, col: [14, 16, 26], h: 54, seed: 15, win: 0.7, noHouseIn: [700, 1220] }); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [140, 148, 172], [36, 40, 54], { seed: 17, rim: [230, 236, 250], rimA: 0.35, depth: 200 });
          C.glow(ctx, 960, 700, 320, AMB, 0.45 * warm); C.glow(ctx, 960, 760, 140, AMB2, 0.35 * warm);
          const rim = C.mixc([170, 184, 214], [255, 200, 140], warm);
          const xl = C.lerp(420, 800, come), xr = C.lerp(1520, 1110, come), wl = come > 0.001 && come < 0.999;
          fig(xl, 866, 280, { walk: wl ? (xl - 420) / (280 / 180 * 22.3) : null, reach: 0.4 * warm, reachA: 1.2, coat: "long", hair: "long", build: 0.95, fill: "#06060a", rim: rim, rimA: 0.55 * (0.3 + 0.7 * come), light: 1, glow: 0.2 * warm, seed: 5.5 });
          fig(xr, 866, 290, { flip: true, walk: wl ? (1520 - xr) / (290 / 180 * 22.3) : null, reach: 0.4 * warm, reachA: 1.2, coat: "jacket", hair: "bun", build: 1.0, fill: "#06060a", rim: rim, rimA: 0.55 * (0.3 + 0.7 * come), light: -1, glow: 0.2 * warm, seed: 7.7 });
          fig(960, 866, 300, { hunch: 0.9 * (1 - warm), look: 0.15 * warm, pockets: 1 - warm, coat: "jacket", build: 1.1, fill: "#040407", rim: rim, rimA: 0.6, light: 1, glow: 0.15 + 0.3 * warm, seed: 1.9 }); });
        snow(170, 0.75, 67, 0.9);
        V.grade(ctx, { warm: 0.5 * warm, sun: [960, 700], floorA: 0.5, cool: 0.35 * (1 - 0.5 * warm) });
        dip(1 - P(29.6, 30.2));
      }
"""

# ---------------------------------------------------------------- CH4 el enjambre: se van con la reina; la reina no decide; cientos de exploradoras bailan por su lugar; gana la mejor; tú y las voces fuertes
ST4 = """
      const shot = T < 13.0 ? 0 : (T < 37.0 ? 1 : 2);
      const hor = [238, 156, 104], hor2 = [255, 218, 164];
      if (shot === 0) {
        // la colmena llena: miles salen y se cuelgan de una rama, alrededor de la reina
        const cam = { x: K([[-1, 80], [13, -20]]), y: 0, z: K([[-1, 1.0], [13, 1.12]]), fx: 960, fy: 760 };
        V.sky(ctx, [[0, [14, 18, 40]], [0.5, [86, 70, 98]], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1560, 700); V.sun(ctx, sx, sy, 26, 1); V.rays(ctx, sx, sy, T, 0.45, { n: 24, col: [255, 214, 160], seed: 17 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 840, amp: 110, freq: 0.002, seed: 61, col: C.mixc(hor, [56, 44, 66], 0.45), colB: C.mixc(hor, [36, 30, 46], 0.6), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 836, 80, hor, 0.45); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 19, rim: hor2, rimA: 0.5 });
          tree(300, 870, 470, 1060, 380, "#050405", hor2, 0.4);
          hive(1480, yG(1480) + 4, 0.95, { lit: 0.8, rim: hor2, rimA: 0.5 });
          meadow(yG, -300, 2200, 60, 23, 1, { h: 54, lit: 0.6, skip: (x) => Math.abs(x - 1480) < 110 });
          const form = P(-0.5, 9.0);
          // la nube que viaja de la colmena a la rama
          const cx = C.lerp(1440, 980, form), cy = C.lerp(640, 470, form);
          swarm(cx, cy, C.lerp(260, 90, form), C.lerp(150, 120, form), 260, 91, { s: 0.3, pow: 0.5, orbit: 1 - 0.8 * form, jit: C.lerp(26, 5, form) });
          const qa = PL(10.0, 10.8, 12.4, 13.0); if (qa > 0.01) { C.glow(ctx, 980, 470, 70, AMB2, 0.6 * qa); bee(980, 470, 1.1, T * 10, { still: true, rimA: qa, stripe: 0.9, glow: 0.3 * qa }); } });
        tag("LA REINA NO DECIDE", PL(10.2, 11.0, 12.4, 13.0));
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 61, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.7, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dip(P(12.4, 13.0));
      } else if (shot === 1) {
        // las exploradoras: tres huecos posibles; cada una baila por el suyo; los votos crecen; gana la mejor (30.2); el enjambre va
        const cam = { x: 0, y: K([[13, 0], [37, -10]]), z: K([[13, 1.0], [37, 1.04]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, [14, 18, 40]], [0.5, [86, 70, 98]], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1600, 690); V.sun(ctx, sx, sy, 24, 1); V.rays(ctx, sx, sy, T, 0.4, { n: 22, col: [255, 214, 160], seed: 19 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 840, amp: 120, freq: 0.0019, seed: 63, col: C.mixc(hor, [56, 44, 66], 0.45), colB: C.mixc(hor, [36, 30, 46], 0.6), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 836, 80, hor, 0.45); });
        const SW = [960, 430], SITES = [[560, 866, 250, 110], [1170, 846, 140, 70], [1400, 866, 300, 130]];
        const vote = [C.clamp(P(16, 20) * (1 - P(27, 31))) * 0.7, P(17, 21) * 0.5 * (1 - P(25, 28)), P(18, 22) * 0.6 + 0.4 * P(21, 28)];
        const go = P(30.4, 36.5);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 21, rim: hor2, rimA: 0.5 });
          tree(260, 870, 470, 1060, 400, "#050405", hor2, 0.4);
          SITES.forEach(([x, y, h, w], k) => hollow(x, yG(x) + 4, h, w, "#060405", vote[k] * (k === 2 ? 0.6 + 0.4 * P(28, 30.4) : 0.6)));
          meadow(yG, -300, 2200, 50, 29, 1, { h: 50, lit: 0.6, skip: (x) => SITES.some(([sx]) => Math.abs(x - sx) < 90) });
          // líneas de exploradoras y su vaivén
          SITES.forEach(([x, y, h, w], k) => { const tx = x, ty = yG(x) - h * 0.55, v = vote[k]; if (v < 0.02) return; const pts = curve(SW[0], SW[1], tx, ty, 90 + k * 20, 40);
            glowLine(pts, 1 + 3 * v, AMB2, 0.25 + 0.6 * v, 1);
            const n = Math.round(2 + 10 * v); for (let i = 0; i < n; i++) { const q = ((T * 0.22 + i / n) % 1), dir = i % 2, u = dir ? q : 1 - q, p = pts[Math.round(u * 40)];
              bee(p[0], p[1] + Math.sin(T * 6 + i) * 4, 0.4, T * 60 + i, { flip: (tx < SW[0]) !== !!dir ? false : true, rimA: 0.7, stripe: 0.7, wingA: 0.35 }); } });
          // el enjambre colgado; al final viaja al hueco elegido
          const W2 = SITES[2], gx = C.lerp(SW[0], W2[0], go), gy = C.lerp(SW[1] + 40, yG(W2[0]) - W2[2] * 0.55, go) - Math.sin(go * 3.14) * 120;
          swarm(gx, gy, C.lerp(80, 170, Math.sin(go * 3.14)), C.lerp(110, 90, go), 240, 93, { s: 0.28, pow: 0.5, orbit: 0.2 + go, jit: 5 + 20 * Math.sin(go * 3.14) }); });
        tag("CIENTOS DE EXPLORADORAS", PL(13.4, 14.2, 19.6, 20.4)); tag("GANA LA MEJOR OPCIÓN", PL(30.4, 31.2, 35.6, 36.4));
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 63, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.7, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dip(1 - P(13, 13.6)); dip(P(36.4, 37.0));
      } else {
        // tú, entre voces que gritan (37–41.7); se callan; tres caminos de luz; miras y eliges (44–47)
        const quiet = P(41.6, 42.6), paths = P(41.8, 43.6), pick = P(44.2, 46.6);
        const cam = { x: K([[37, -30], [52.9, 30]]), y: 0, z: K([[37, 1.0], [52.9, 1.1]]), fx: 960, fy: 866 };
        const hh = [230, 140, 100], hh2 = [255, 206, 156];
        V.sky(ctx, [[0, [12, 14, 32]], [0.5, [72, 58, 86]], [0.8, hh], [1, hh2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 960, 830); V.sun(ctx, sx, sy, 26, 0.9); V.rays(ctx, sx, sy, T, 0.4, { n: 24, col: [255, 210, 150], seed: 23 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 110, freq: 0.002, seed: 67, col: C.mixc(hh, [52, 42, 64], 0.5), colB: C.mixc(hh, [34, 28, 44], 0.65), rim: hh2, rimA: 0.3, sunX: sx }); V.haze(ctx, 840, 80, hh, 0.42); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 13, 14], [3, 3, 4], { seed: 25, rim: hh2, rimA: 0.45 });
          // tres caminos hacia el horizonte
          [[-260, 0.5], [0, 1], [260, 0.5]].forEach(([dx, k], i) => { const a = paths * (i === 1 ? 0.5 + 0.5 * pick : 0.6 * (1 - 0.5 * pick)); glowLine([[960 + dx * 2.6, 880], [960 + dx * 1.2, 866], [960 + dx * 0.5, 856], [960 + dx * 0.12, 849]], 3.2, AMB2, Math.min(1, a * 1.4), paths); });
          fig(600, 866, 280, { reach: 0.6 * (1 - quiet), reachA: 1.0, lean: 0.06, coat: "long", build: 1.12, fill: "#050407", rim: hh2, rimA: 0.5, light: 1, seed: 8.1 });
          fig(1320, 866, 285, { flip: true, reach: 0.6 * (1 - quiet), reachA: 1.0, lean: 0.06, coat: "jacket", build: 1.15, fill: "#050407", rim: hh2, rimA: 0.5, light: -1, seed: 8.8 });
          shout(600 + 70, 866 - 245, 1, (1 - quiet) * P(37.0, 37.6)); shout(1320 - 70, 866 - 248, -1, (1 - quiet) * P(37.0, 37.6));
          const wk = pick, y = 866 - 6 * wk, h = 300 - 40 * wk;
          V.longShadow(ctx, 960, y, 240, 0.5, -1);
          fig(960, y, h, { flip: (T > 38.2 && T < 39.6), hunch: 0.4 * (1 - quiet), look: 0.2 * quiet, pockets: 0.5 * (1 - quiet), coat: "jacket", build: 1.08, fill: "#040305", rim: hh2, rimA: 0.8, light: 1, glow: 0.3, seed: 5.1 }); });
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 69, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.6, sun: [sx, sy], floorA: 0.55, cool: 0.2 });
        dip(1 - P(37.0, 37.6));
      }
"""

# ---------------------------------------------------------------- CH5 las alas: 1934, el libro y la cuenta; "imposible"; el abejorro vuela igual; alas que se doblan y giran; tú y la regla equivocada
ST5 = """
      const shot = T < 20.0 ? 0 : (T < 37.0 ? 1 : 2);
      // el libro abierto sobre la mesa (x, y = centro del lomo)
      const book = (x, y, w, a, o) => { o = o || {}; if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; const hw = w / 2, hh = w * 0.34;
        const page = (s) => { ctx.beginPath(); ctx.moveTo(x, y + 8); ctx.quadraticCurveTo(x + s * hw * 0.5, y - 6, x + s * hw, y + 4); ctx.lineTo(x + s * hw * 0.96, y - hh * 2 + 10); ctx.quadraticCurveTo(x + s * hw * 0.5, y - hh * 2 - 8, x, y - hh * 2 + 18); ctx.closePath(); };
        for (const s of [-1, 1]) { page(s); const g = ctx.createLinearGradient(x, 0, x + s * hw, 0); g.addColorStop(0, "rgb(96,72,44)"); g.addColorStop(0.15, "rgb(172,140,98)"); g.addColorStop(1, "rgb(150,118,80)"); ctx.fillStyle = g; ctx.fill(); }
        ctx.strokeStyle = "rgba(60,40,22,0.55)"; ctx.lineWidth = 2; for (let i = 0; i < 13; i++) { const yy = y - hh * 2 + 50 + i * 26; ctx.beginPath(); ctx.moveTo(x - hw * 0.86, yy); ctx.lineTo(x - hw * (0.12 + 0.1 * hsh(i)), yy); ctx.stroke(); }
        ctx.restore();
        // el dibujo en la página derecha: abejorro con alas rígidas y la cuenta
        if (o.diagram) { ctx.save(); ctx.globalAlpha *= a; const dx = x + hw * 0.5, dy = y - hh * 1.15; ctx.strokeStyle = "rgba(50,30,16,0.85)"; ctx.lineWidth = 2;
          ctx.strokeRect(dx - 70, dy - 72, 120, 34); ctx.beginPath(); ctx.moveTo(dx - 110, dy + 40); ctx.lineTo(dx + 110, dy + 40); ctx.moveTo(dx - 100, dy + 60); ctx.lineTo(dx + 60, dy + 60); ctx.stroke();
          ctx.font = 'italic 400 30px "EB Garamond", serif'; ctx.fillStyle = "rgba(50,30,16,0.9)"; ctx.textAlign = "center"; ctx.fillText("sustentación < peso", dx, dy + 100); ctx.restore();
          if (o.bee !== false) bee(dx, dy, 1.6, 0, { still: true, fuzzy: true, fill: "#2a1a0e", stripe: 0.5, stripeCol: [120, 80, 30], wingA: 0 }); } };
      if (shot === 0) {
        const cam = { x: 0, y: K([[-1, 20], [20, -10]]), z: K([[-1, 1.0], [20, 1.14]]), fx: 960, fy: 640 };
        const bg = ctx.createRadialGradient(760, 300, 0, 760, 300, 1500); bg.addColorStop(0, "#241508"); bg.addColorStop(1, "#040302"); ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
        V.camLayer(ctx, cam, 1.0, () => { ctx.fillStyle = "#0b0705"; ctx.fillRect(-400, 770, W + 800, 600);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = "rgba(255,200,140,0.25)"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-400, 770); ctx.lineTo(W + 400, 770); ctx.stroke(); ctx.restore();
          C.glow(ctx, 900, 560, 700, [255, 190, 120], 0.35);
          book(960, 840, 700, 1, { diagram: true });
          const st = P(11.8, 12.6); if (st > 0.01) { ctx.save(); ctx.translate(1135, 548); ctx.rotate(-0.14); ctx.scale(1.5 - 0.5 * st, 1.5 - 0.5 * st); ctx.globalAlpha = st;
            ctx.strokeStyle = "rgba(190,40,30,0.9)"; ctx.lineWidth = 5; ctx.strokeRect(-170, -36, 340, 72); ctx.font = '700 46px Inter, sans-serif'; ctx.letterSpacing = "0.18em"; ctx.fillStyle = "rgba(190,40,30,0.9)"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText("IMPOSIBLE", 6, 2); ctx.restore(); } });
        tag("1934", PL(2.2, 3.0, 9.6, 10.4));
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 71, col: [255, 200, 140] });
        V.grade(ctx, { warm: 0.5, sun: [760, 300], floorA: 0.6, cool: 0.1 });
        dip(P(19.4, 20.0));
      } else if (shot === 1) {
        // el abejorro deja la página y vuela; el avión de alas rígidas (25.9–30); alas que se doblan, giran y baten (30–37)
        const lift = P(20.2, 23.0), close = P(29.6, 31.4);
        const cam = { x: 0, y: 0, z: K([[20, 1.14], [29.6, 1.0], [31.4, 1.0]]), fx: 960, fy: 640 };
        const bg = ctx.createRadialGradient(760, 300, 0, 760, 300, 1500); bg.addColorStop(0, "#241508"); bg.addColorStop(1, "#040302"); ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
        V.camLayer(ctx, cam, 1.0, () => { ctx.fillStyle = "#0b0705"; ctx.fillRect(-400, 770, W + 800, 600); C.glow(ctx, 900, 560, 700, [255, 190, 120], 0.3);
          book(960, 840, 700, 1 - 0.75 * close, { diagram: true, bee: false });
          // la cuenta tachada
          glowLine([[1035, 664], [1235, 640]], 2.6, [255, 120, 90], 0.8 * PL(22.4, 23.4, 29.4, 30.2), P(22.4, 23.4));
          // avión fantasma con alas rígidas
          const pa = PL(25.8, 26.8, 29.0, 30.0); if (pa > 0.01) { ctx.save(); ctx.globalAlpha = pa * 0.5; ctx.strokeStyle = "rgba(220,230,250,0.8)"; ctx.lineWidth = 3; ctx.translate(C.lerp(560, 760, P(25.8, 30)), 380);
            ctx.beginPath(); ctx.moveTo(-120, 0); ctx.lineTo(120, 0); ctx.moveTo(-20, 0); ctx.lineTo(10, -90); ctx.lineTo(40, -90); ctx.lineTo(30, 0); ctx.moveTo(-20, 0); ctx.lineTo(10, 90); ctx.lineTo(40, 90); ctx.lineTo(30, 0); ctx.moveTo(-110, 0); ctx.lineTo(-120, -34); ctx.stroke(); ctx.restore(); }
          // el abejorro
          const fx = C.lerp(1135, 960, lift) + Math.sin(T * 0.9) * 140 * lift * (1 - close), fy = C.lerp(566, 520, lift) + Math.sin(T * 1.7) * 50 * lift * (1 - close);
          const sc = C.lerp(1.6, 2.6, lift) + 2.2 * close;
          if (close > 0.01) { const tr = []; for (let k = 0; k <= 60; k++) { const a = k / 60 * 6.283; tr.push([fx - 20 * sc + Math.sin(a) * 16 * sc, fy - 12 * sc + Math.sin(2 * a) * 9 * sc]); } glowLine(tr, 1.6, WING, 0.6 * close, 1); }
          bee(fx, fy, sc, T * (lift > 0.05 ? 90 : 0), { fuzzy: true, still: lift < 0.05, flip: Math.cos(T * 0.9) < -0.2 && close < 0.5, rimA: 0.8, glow: 0.3, stripe: 0.9, stripeCol: [232, 170, 50], wingA: 0.55 }); });
        tag("SE DOBLAN  ·  GIRAN  ·  BATEN", PL(32.2, 33.0, 36.0, 36.6));
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 73, col: [255, 200, 140] });
        V.grade(ctx, { warm: 0.5, sun: [760, 300], floorA: 0.6, cool: 0.1 });
        dip(1 - P(20.0, 20.4)); dip(P(36.4, 37.0));
      } else {
        // tú, junto a la regla con la que te midieron; las cuentas (39.5–44); la regla se apaga; el abejorro pasa y miras arriba
        const off2 = P(45.4, 47.2), cam = { x: K([[37, 30], [54.4, -20]]), y: 0, z: K([[37, 1.1], [54.4, 1.0]]), fx: 960, fy: 866 };
        const up = P(44, 52), hh = C.mixc([200, 126, 100], [248, 166, 104], up), hh2 = C.mixc([255, 190, 140], [255, 222, 168], up);
        V.sky(ctx, [[0, [10, 12, 28]], [0.5, C.mixc([44, 36, 62], [80, 62, 92], up)], [0.8, hh], [1, hh2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1420, C.lerp(860, 720, up)); V.sun(ctx, sx, sy, 24, 0.6 + 0.4 * up); V.rays(ctx, sx, sy, T, 0.25 + 0.3 * up, { n: 22, col: [255, 210, 150], seed: 25 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 110, freq: 0.002, seed: 71, col: C.mixc(hh, [48, 40, 60], 0.5), colB: C.mixc(hh, [32, 28, 42], 0.65), rim: hh2, rimA: 0.3, sunX: sx }); V.haze(ctx, 840, 80, hh, 0.42); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 13, 14], [3, 3, 4], { seed: 27, rim: hh2, rimA: 0.45 });
          meadow(yG, -300, 2200, 70, 31, 1, { h: 56, lit: 0.5, skip: (x) => x > 640 && x < 1280 });
          // la regla: alta, fría, con marcas
          const ra = P(37.4, 38.6) * (1 - off2); if (ra > 0.01) { ctx.save(); ctx.globalAlpha = ra; ctx.translate(780, 866); ctx.rotate(-0.02 - 0.25 * off2);
            ctx.fillStyle = "rgba(120,140,180,0.18)"; ctx.fillRect(-26, -560, 52, 560); ctx.strokeStyle = "rgba(170,190,230,0.8)"; ctx.lineWidth = 2; ctx.strokeRect(-26, -560, 52, 560);
            for (let k = 0; k < 28; k++) { ctx.beginPath(); ctx.moveTo(26, -k * 20); ctx.lineTo(26 - (k % 5 ? 12 : 24), -k * 20); ctx.stroke(); } ctx.restore(); }
          [["NO TE DA", 1140, 470, 39.5], ["NO ES PARA TI", 960, 390, 40.6], ["NO LLEGAS", 1140, 640, 42.0]].forEach(([w, x, y, t0]) => label(w, x, y, 26, [190, 205, 235], PL(t0, t0 + 0.6, 43.8, 44.8)));
          V.longShadow(ctx, 960, 866, 260, 0.5, -1);
          fig(960, 866, 300, { hunch: 0.6 * (1 - off2), look: 0.7 * P(46.4, 48.0), coat: "jacket", build: 1.08, fill: "#040305", rim: hh2, rimA: 0.8, light: 1, glow: 0.25 + 0.2 * off2, seed: 6.2 });
          const fl = P(45.8, 51.0), bx = C.lerp(560, 1460, fl), by = 560 - Math.sin(fl * 3.14) * 220 + Math.sin(T * 5) * 10; if (fl > 0.001 && fl < 0.999) bee(bx, by, 1.0, T * 90, { fuzzy: true, rimA: 0.9, glow: 0.3, stripe: 0.9, stripeCol: [232, 170, 50] }); });
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 77, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.4 + 0.3 * up, sun: [sx, sy], floorA: 0.55, cool: 0.22 * (1 - up) + 0.1 });
        dip(1 - P(37.0, 37.6));
      }
"""

# ---------------------------------------------------------------- CH6 cierre: final del verano, celdas llenas; la colmena sigue; las cinco ideas; una entre miles; algo que vuela
ST6 = """
      const shot = T < 12.0 ? 0 : (T < 28.0 ? 1 : 2);
      if (shot === 0) {
        // el panal lleno al final del verano; cada celda, el trabajo de alguien
        const cam = { x: K([[-1, -80], [12, 60]]), y: 0, z: K([[-1, 1.1], [12, 1.0]]), fx: 960, fy: 560 };
        ctx.fillStyle = "#080503"; ctx.fillRect(0, 0, W, H);
        V.camLayer(ctx, cam, 1.0, () => {
          comb(960, 560, 52, 26, 16, (i, j, x, y) => { const e = hsh(i * 31 + j * 7); return C.clamp(0.75 + 0.25 * e + (T > 3.6 ? 0 : -0.3 * e)); }, { lw: 4, shine: 1.2, honey: [242, 156, 44] });
          C.glow(ctx, 960, 560, 760, AMB, 0.3);
          const r = C.rng(97); for (let i = 0; i < 26; i++) { const x0 = 160 + r() * 1600, y0 = 260 + r() * 560, ph = r() * 6.28, sp = (r() - 0.5) * 20;
            bee(x0 + T * sp, y0 + Math.cos(T * 0.6 + ph) * 8, 1.4 + 0.4 * r(), T * 8 + ph, { flip: sp < 0, still: true, rimA: 0.5, stripe: 0.75, wingA: 0.25, alpha: 1 - 0.5 * P(3.6, 8.0) * (i % 3 === 0 ? 1 : 0) }); } });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 81, col: [255, 200, 120] });
        V.grade(ctx, { warm: 0.6, sun: [960, 520], floorA: 0.6, cool: 0.08 });
        dip(P(11.4, 12.0));
      } else if (shot === 1) {
        // el prado dorado y la colmena; las cinco ideas
        const cam = { x: K([[12, -30], [28, 30]]), y: 0, z: K([[12, 1.0], [28, 1.06]]), fx: 960, fy: 866 };
        const hor = [246, 158, 96], hor2 = [255, 214, 150];
        V.sky(ctx, [[0, [18, 16, 36]], [0.5, [96, 68, 86]], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1440, 790); V.sun(ctx, sx, sy, 30, 1); V.rays(ctx, sx, sy, T, 0.55, { n: 26, col: [255, 206, 140], seed: 27 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 110, freq: 0.002, seed: 81, col: C.mixc(hor, [56, 40, 56], 0.45), colB: C.mixc(hor, [36, 28, 40], 0.6), rim: hor2, rimA: 0.35, sunX: sx }); V.haze(ctx, 840, 80, hor, 0.45); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [20, 15, 12], [3, 3, 4], { seed: 29, rim: hor2, rimA: 0.55 });
          hive(1240, yG(1240) + 4, 0.8, { lit: 0.9, rim: hor2, rimA: 0.6 });
          meadow(yG, -300, 2200, 130, 37, 1, { h: 60, lit: 0.85, skip: (x) => Math.abs(x - 1240) < 100 || Math.abs(x - 780) < 50 });
          for (let i = 0; i < 18; i++) { const q = ((T * 0.08 + hsh(i + 40)) % 1), x0 = 100 + hsh(i + 9) * 800, x = C.lerp(x0, 1240, q), y = C.lerp(780, yG(1240) - 30, q) - Math.sin(q * 3.14) * 110;
            bee(x, y, 0.34, T * 60 + i, { rimA: 0.7, stripe: 0.6, wingA: 0.35 }); }
          V.longShadow(ctx, 780, 866, 220, 0.5, -1);
          fig(780, 866, 210, { look: 0.15, coat: "long", build: 1.05, fill: "#040305", rim: hor2, rimA: 0.8, light: 1, glow: 0.3, seed: 7.4 }); });
        const L5 = [["LO QUE ENCUENTRAS SE COMPARTE", 12.2], ["TU GOTA LLENA EL FRASCO", 15.2], ["EN INVIERNO NADIE SE SALVA SOLO", 17.6], ["LA MEJOR IDEA, NO EL GRITO", 20.7], ["NADIE SABE HASTA DÓNDE VUELAS", 24.4]];
        L5.forEach(([w, t0], i) => label(w, 960, 330 + i * 58, 24, [255, 230, 200], PL(t0, t0 + 0.7, 27.0, 27.8)));
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 83, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.75, sun: [sx, sy], floorA: 0.55, cool: 0.15 });
        dip(1 - P(12.0, 12.6)); dip(P(27.4, 28.0));
      } else {
        // amanece: tú; una abeja; luego miles a tu alrededor (32.7); todo lo dulce; suben juntas: algo que vuela
        const many = P(32.6, 35.0), rise = P(39.0, 46.0), cam = { x: 0, y: K([[28, 0], [40, 0], [47.5, -30]]), z: K([[28, 1.12], [38, 1.0], [47.5, 0.96]]), fx: 960, fy: 866 };
        const up = P(28, 42), hor = C.mixc([226, 140, 100], [255, 178, 108], up), hor2 = C.mixc([255, 196, 140], [255, 232, 180], up);
        V.sky(ctx, [[0, C.mixc([10, 12, 28], [24, 30, 60], up)], [0.5, C.mixc([52, 42, 70], [110, 84, 104], up)], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1180, C.lerp(860, 700, up)); V.sun(ctx, sx, sy, 28, 0.7 + 0.3 * up); V.rays(ctx, sx, sy, T, 0.35 + 0.35 * up, { n: 28, col: [255, 214, 160], seed: 29 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 120, freq: 0.0019, seed: 87, col: C.mixc(hor, [52, 42, 64], 0.5), colB: C.mixc(hor, [34, 28, 44], 0.65), rim: hor2, rimA: 0.35, sunX: sx }); V.haze(ctx, 840, 80, hor, 0.45); });
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 860, col: C.mixc(hor, [8, 7, 12], 0.86), h: 44, seed: 33, win: 0 }); V.haze(ctx, 860, 30, hor, 0.25); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 31, rim: hor2, rimA: 0.5 });
          meadow(yG, -300, 2200, 140, 41, 1, { h: 64, lit: 0.6 + 0.3 * up, skip: (x) => Math.abs(x - 960) < 80 });
          // miles: un río de abejas que rodea y luego sube
          if (many > 0.01) { for (let i = 0; i < 140; i++) { const ph = hsh(i) * 6.283, rr = 380 + hsh(i + 3) * 520, sp = 0.18 + 0.12 * hsh(i + 5), an = ph + T * sp;
              const x0 = 960 + Math.cos(an) * rr, y0 = 600 + Math.sin(an) * rr * 0.28, k = C.clamp(rise * 1.4 - hsh(i + 9) * 0.4);
              const x = C.lerp(x0, 1300 + hsh(i + 11) * 600, k * k), y = C.lerp(y0, -100 - hsh(i + 13) * 200, k);
              bee(x, y, 0.36 + 0.2 * hsh(i + 7), T * 60 + i, { flip: Math.sin(an) > 0 && k < 0.3, alpha: many, rimA: 0.75, stripe: 0.6, wingA: 0.35 }); } }
          V.longShadow(ctx, 960, 866, 260, 0.5, -1);
          fig(960, 866, 310, { look: 0.25 + 0.55 * P(36, 40), reach: 0.4 * PL(28.6, 30.4, 33.2, 34.6), reachA: 1.3, coat: "jacket", build: 1.08, fill: "#040305", rim: hor2, rimA: 0.85, light: 1, glow: 0.3 + 0.2 * up, seed: 2.2 });
          const one = PL(28.4, 29.8, 33.0, 34.2); if (one > 0.01) bee(960 + 300 * 0.31 + 6, 866 - 300 * 0.56 - 14 + Math.sin(T * 3) * 4, 0.7, T * 70, { alpha: one, rimA: 0.9, glow: 0.3, stripe: 0.9 }); });
        V.motes(ctx, T, { n: 110, alpha: 0.55, cam: cam, seed: 89, col: [255, 214, 150] });
        V.grade(ctx, { warm: 0.5 + 0.3 * up, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dip(1 - P(28.0, 28.6));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Lo que las abejas<br>te enseñan", 37.9, None, "font-size:96px", "kick", "QUIET MIND")],
    1: [("I · La danza", 0.0, 7.0, "font-size:84px", None, None),
        ("Cuando encuentres el camino,<br>vuelve y enséñalo.", 47.0, None, "font-size:84px; color:#fff0d8", None, None)],
    2: [("II · La gota", 0.0, 7.0, "font-size:84px", None, None),
        ("Tu gota no es poca cosa.<br>Es la forma en que se llena el frasco.", 45.7, None, "font-size:72px; color:#fff0d8", None, None)],
    3: [("III · El invierno", 0.0, 7.0, "font-size:84px", None, None),
        ("Cuando hace frío, no te alejes.<br>Acércate.", 44.3, None, "font-size:84px; color:#fff0d8", None, None)],
    4: [("IV · El enjambre", 0.0, 7.0, "font-size:84px", None, None),
        ("Una buena decisión no necesita<br>al que grita más fuerte.", 47.8, None, "font-size:80px; color:#fff0d8", None, None)],
    5: [("V · Las alas", 0.0, 7.0, "font-size:84px", None, None),
        ("Si te dicen que es imposible,<br>revisa con qué regla te están midiendo.", 48.6, None, "font-size:68px; color:#fff0d8", None, None)],
    6: [("No eres poca cosa.", 39.0, 40.7, "font-size:92px; color:#fff1de", None, None),
        ("Eres parte de algo<br>que vuela.", 40.8, None, "font-size:96px; color:#fff1de", "kick", "QUIET MIND")],
}
END_T = 45.6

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

# cues que align.py juntó o partió: se separan / unen a mano
_CUES = []
for a, b, t in _T['cues']:
    if t == 'las alas. En 1934,':
        _CUES += [(a, a + 0.62, 'las alas.'), (a + 0.9, b + 0.9, 'En 1934,')]
    elif t.startswith('A veces sientes que lo que haces no alcanza.'):
        m = round(a + (b - a) * 0.58, 2)
        _CUES += [(a, m - 0.1, 'A veces sientes que lo que haces no alcanza.'), (m, b, 'Que tu trabajo, tu ayuda,')]
    elif t == 'guardan el sol del verano en celdas':
        _CUES.append((a, b, 'guardan el sol del verano en celdas doradas'))
    elif t.startswith('doradas y sobreviven'):
        _CUES.append((a + 0.4, b, 'y sobreviven inviernos que matarían a cualquiera.'))
    else:
        _CUES.append((a, b, t))
CUES = _CUES
