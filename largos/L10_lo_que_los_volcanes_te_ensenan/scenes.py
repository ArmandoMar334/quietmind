# L10 · "Lo que los volcanes te enseñan" · plantilla P1 (lecciones de la naturaleza) · estética v2, 30 fps
# Mundo: volcanes al anochecer y al amanecer; un paisaje distinto por lección (Pinatubo dormido y su cámara de magma,
# la milpa de Dionisio Pulido y el Paricutín, la ceniza que se vuelve tierra fértil, la llanura de pómez del Santa Helena
# con el primer lupino, el Mauna Kea en corte bajo el mar). Personajes y objetos clave dentro de x 460–1460, y 300–880.
# Fuentes: ver fuentes.md (USGS, NASA, SDSU, BGS, UCSB, Washington State Magazine).
import json as _json
_T = _json.load(open('/home/claude/vL10/timing.json'))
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
      // ---- trazos de luz y textos
      const curve = (x0, y0, x1, y1, bend, n) => { const pts = [], mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - bend; n = n || 40;
        for (let i = 0; i <= n; i++) { const q = i / n, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; pts.push([a * x0 + b * mx + c * x1, a * y0 + b * my + c * y1]); } return pts; };
      const glowLine = (pts, w, col, a, upto) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round";
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); };
      const node = (x, y, r, col, a) => { if (a <= 0.01) return; C.glow(ctx, x, y, r * 6, col, 0.45 * a); C.glow(ctx, x, y, r * 2.2, col, 0.7 * a);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(C.mixc(col, [255, 250, 240], 0.7), 0.95 * a); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); ctx.restore(); };
      const label = (txt, x, y, size, col, a, garamond) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; if (!garamond) ctx.letterSpacing = "0.22em"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      const dateTag = (txt, a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); label(txt, 960, 252, 26, [255, 222, 186], 0.85 * a); ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${Math.min(1, a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
      const LAVA = [255, 120, 40], LAVA2 = [255, 190, 90];
      // ---- volcán en silueta. (x, by) = centro de la base; w ancho, h alto. o.kind: "strato" | "shield" | "dome" (redondo, con bosque)
      // o.crater (0..1 ancho del cráter), o.blown (0..1, flanco norte volado), o.glow (brillo en el cráter), o.trees (árboles en las laderas)
      const volc = (x, by, w, h, o) => { o = o || {}; const kind = o.kind || "strato", cu = o.crater ?? 0.12, sd = o.seed || 3, bl = o.blown || 0;
        const f = (u) => { const a = Math.abs(u); if (a >= 1) return 0;
          let v; if (kind === "shield") v = Math.pow(1 - a * a, 0.9); else if (kind === "dome") v = Math.pow(Math.cos(a * 1.5708), 1.3);
          else v = a < cu ? 1 - 0.08 * (1 - (a / cu) * (a / cu)) : Math.pow((1 - a) / (1 - cu), 1.45);
          if (bl > 0 && u > -0.05 && u < 0.55) v -= bl * 0.38 * Math.sin((u + 0.05) / 0.6 * 3.1416) * (u < 0.1 ? 1 : 1);
          return Math.max(0, v); };
        const yAt = (xx) => { const u = (xx - x) / (w / 2); return by - h * f(u) - (Math.abs(u) < 1 ? h * 0.025 * V.fbm(xx * 0.012, sd, 3) * Math.min(1, (1 - Math.abs(u)) * 4) : 0); };
        const pl = o.noBase ? 0 : 1, xa = x - w / 2 - 20 - pl * 3000, xb = x + w / 2 + 20 + pl * 3000;
        ctx.save(); ctx.beginPath(); ctx.moveTo(xa, by + 2); for (let xx = x - w / 2 - 20; xx <= x + w / 2 + 20; xx += 6) ctx.lineTo(xx, Math.min(by + 2, yAt(xx))); ctx.lineTo(xb, by + 2); if (pl) { ctx.lineTo(xb, by + 400); ctx.lineTo(xa, by + 400); } ctx.closePath();
        const g = ctx.createLinearGradient(0, by - h, 0, by + 40); g.addColorStop(0, C.rgba(o.col || [30, 26, 34], 1)); g.addColorStop(1, C.rgba(o.colB || [8, 7, 10], 1)); ctx.fillStyle = g; ctx.fill();
        if (o.trees) { ctx.clip(); const r = C.rng(sd + 5); ctx.fillStyle = C.rgba(o.treeCol || [10, 14, 12], 1);
          for (let i = 0; i < o.trees; i++) { const xx = x - w / 2 + r() * w, yy = yAt(xx) + 4 + r() * 40, s = (0.6 + r() * 0.7) * (o.treeS || 1);
            ctx.beginPath(); ctx.arc(xx, yy, 9 * s, 0, 6.283); ctx.arc(xx + 8 * s, yy + 3 * s, 7 * s, 0, 6.283); ctx.arc(xx - 7 * s, yy + 4 * s, 6 * s, 0, 6.283); ctx.fill(); } }
        ctx.restore();
        if ((o.rimA || 0) > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineWidth = 2; ctx.lineCap = "round"; const sx = o.sunX ?? x + 600;
          for (let xx = x - w / 2; xx < x + w / 2; xx += 6) { const side = Math.sign(xx - x) === Math.sign(sx - x) ? 1 : 0.25; ctx.strokeStyle = C.rgba(o.rim || [255, 200, 140], o.rimA * side);
            ctx.beginPath(); ctx.moveTo(xx, yAt(xx)); ctx.lineTo(xx + 6, yAt(xx + 6)); ctx.stroke(); } ctx.restore(); }
        if ((o.glow || 0) > 0.01) { const ty = yAt(x); C.glow(ctx, x, ty + 4, w * 0.09, LAVA, 0.55 * o.glow); C.glow(ctx, x, ty + 2, w * 0.035, LAVA2, 0.7 * o.glow); }
        return yAt; };
      // ---- humo / ceniza que sube en columna. (x, y) = boca; hgt alto; a opacidad; o.wind deriva; o.lit brillo abajo
      const puff = (x, y, r, col, a) => { if (a <= 0.005) return; const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, C.rgba(col, a)); g.addColorStop(0.6, C.rgba(col, a * 0.55)); g.addColorStop(1, C.rgba(col, 0));
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); };
      const plume = (x, y, hgt, a, o) => { if (a <= 0.01) return; o = o || {}; const n = o.n || 34, sp = o.speed || 0.12, wind = o.wind ?? 0.3, r0 = o.r0 || 30, r1 = o.r1 || 220, col = o.col || [44, 40, 44];
        ctx.save();
        for (let i = 0; i < n; i++) { const q = ((T * sp + i / n) % 1 + 1) % 1, ph = hsh(i) * 6.28, py = y - Math.pow(q, 0.8) * hgt, px = x + wind * q * q * hgt + Math.sin(ph + T * 0.4) * 30 * q;
          const rr = r0 + (r1 - r0) * Math.pow(q, 0.7), aa = a * Math.min(1, q * 8) * Math.pow(1 - q, 0.6) * 0.9;
          puff(px, py, rr, C.mixc(col, LAVA, (o.lit || 0) * Math.max(0, 1 - q * 3) * 0.6), aa); }
        if ((o.lit || 0) > 0.01) C.glow(ctx, x, y - 20, r0 * 3, LAVA, 0.5 * o.lit);
        ctx.restore(); };
      // ---- partículas que caen (ceniza) o suben (chispas)
      const fall = (n, a, sd, col, sp, up) => { if (a <= 0.01) return; const r = C.rng(sd || 51); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); if (up) ctx.globalCompositeOperation = "lighter";
        for (let i = 0; i < n; i++) { const z = 0.3 + r() * 1.2, bx = r(), by = r(), ph = r() * 6.28, v = (0.5 + r()) * z * (sp || 1);
          const x = ((bx * (W + 200) + Math.sin(T * 0.7 + ph) * 22 * z + T * 14 * z) % (W + 200) + W + 200) % (W + 200) - 100;
          const y = (((up ? -1 : 1) * T * 40 * v + by * (H + 200)) % (H + 200) + H + 200) % (H + 200) - 100;
          ctx.fillStyle = C.rgba(col || [170, 166, 160], a * Math.min(1, z) * (0.4 + 0.6 * r())); ctx.beginPath(); ctx.arc(x, y, 0.7 + z * 1.5, 0, 6.283); ctx.fill(); }
        ctx.restore(); };
      // ---- cámara de magma (corte bajo tierra): mancha incandescente con borde irregular y burbujas
      const chamber = (x, y, rx, ry, a, grow) => { if (a <= 0.01) return; const g2 = grow ?? 1; ctx.save(); ctx.beginPath();
        for (let i = 0; i <= 60; i++) { const an = i / 60 * 6.283, rr = 1 + 0.16 * V.fbm(Math.cos(an) * 1.3 + T * 0.25, 7, 3) + 0.06 * Math.sin(an * 3 + T * 0.8); const px = x + Math.cos(an) * rx * rr * g2, py = y + Math.sin(an) * ry * rr * g2; i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
        ctx.closePath(); const rg = ctx.createRadialGradient(x, y - ry * 0.3, 0, x, y, rx * g2 * 1.1); rg.addColorStop(0, C.rgba([255, 224, 150], a)); rg.addColorStop(0.45, C.rgba(LAVA, a)); rg.addColorStop(1, C.rgba([120, 20, 10], a)); ctx.fillStyle = rg; ctx.fill(); ctx.restore();
        C.glow(ctx, x, y, rx * g2 * 1.8, LAVA, 0.35 * a);
        for (let i = 0; i < 10; i++) { const q = ((T * 0.3 + i / 10) % 1), bx = x + (hsh(i) - 0.5) * rx * 1.2 * g2, byy = y + ry * 0.6 * g2 - q * ry * 1.3 * g2; node(bx, byy, 2 + 2 * hsh(i + 4), LAVA2, a * 0.7 * Math.sin(q * 3.14)); } };
      // ---- milpa: mata de maíz (y = pie)
      const corn = (x, y, h, col, sw, rim, rimA) => { const bend = Math.sin(T * 1.3 + x * 0.01) * 4 * (sw ?? 1); ctx.save(); ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineCap = "round";
        ctx.lineWidth = Math.max(1.4, h * 0.03); ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + bend * 0.4, y - h * 0.5, x + bend, y - h); ctx.stroke();
        for (let i = 0; i < 6; i++) { const q = 0.18 + i * 0.13, lx = x + bend * q * q, ly = y - h * q, dir = i % 2 ? 1 : -1, L = h * (0.42 - i * 0.03), sway = Math.sin(T * 1.6 + i + x) * 0.08;
          ctx.lineWidth = Math.max(1, h * 0.018); ctx.beginPath(); ctx.moveTo(lx, ly); ctx.quadraticCurveTo(lx + dir * L * 0.55, ly - L * (0.35 + sway), lx + dir * L, ly + L * 0.15); ctx.stroke(); }
        ctx.lineWidth = Math.max(1, h * 0.012); for (let k = -2; k <= 2; k++) { ctx.beginPath(); ctx.moveTo(x + bend, y - h); ctx.lineTo(x + bend + k * h * 0.04, y - h - h * 0.12); ctx.stroke(); }
        if ((rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x + 1.5, y); ctx.quadraticCurveTo(x + bend * 0.4 + 1.5, y - h * 0.5, x + bend + 1.5, y - h); ctx.stroke(); }
        ctx.restore(); };
      // ---- lupino (flor en espiga) y brote. g 0..1 = cuánto ha crecido
      const lupine = (x, y, s, g, a, col) => { if (g <= 0.01 || a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; const hh = 70 * s * g, sw = Math.sin(T * 1.2 + x) * 3 * s;
        ctx.strokeStyle = "#1c2a18"; ctx.lineWidth = 2.4 * s; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x, y - hh * 0.6, x + sw, y - hh); ctx.stroke();
        // hojas palmeadas
        ctx.fillStyle = "#24361f"; for (const [dx, dy, sc] of [[-1, 0.15, 1], [1, 0.25, 0.9], [-1, 0.42, 0.7]]) { const lx = x + sw * dy, ly = y - hh * dy;
          for (let k = -2; k <= 2; k++) { const an = -1.5708 + dx * 0.9 + k * 0.32; ctx.beginPath(); ctx.ellipse(lx + Math.cos(an) * 12 * s * sc * g, ly + Math.sin(an) * 12 * s * sc * g, 11 * s * sc * g, 2.6 * s * g, an, 0, 6.283); ctx.fill(); } }
        // espiga de flores
        const fc = col || [150, 110, 230]; const fg = C.clamp((g - 0.5) / 0.5);
        for (let i = 0; i < 9; i++) { const q = i / 8, fx = x + sw * (0.6 + 0.4 * q), fy = y - hh * (0.6 + 0.4 * q), r = (5.5 - 3.2 * q) * s * fg;
          if (r <= 0.2) continue; ctx.fillStyle = C.rgba(C.mixc(fc, [255, 255, 255], 0.15 * q), 1); ctx.beginPath(); ctx.ellipse(fx - r * 0.9, fy, r, r * 0.7, 0, 0, 6.283); ctx.ellipse(fx + r * 0.9, fy - r * 0.3, r, r * 0.7, 0, 0, 6.283); ctx.fill(); }
        ctx.restore(); if (fg > 0.1) C.glow(ctx, x + sw, y - hh * 0.8, 40 * s, fc, 0.25 * fg * a); };
      const sprout = (x, y, s, g, col) => { if (g <= 0.01) return; ctx.save(); ctx.fillStyle = col || "#2f4a22"; ctx.strokeStyle = col || "#2f4a22"; const hh = 16 * s * g; ctx.lineWidth = 1.6 * s; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - hh); ctx.stroke();
        ctx.beginPath(); ctx.ellipse(x - 6 * s * g, y - hh, 7 * s * g, 2.6 * s * g, -0.5, 0, 6.283); ctx.ellipse(x + 6 * s * g, y - hh - 2 * s, 7 * s * g, 2.6 * s * g, 0.5, 0, 6.283); ctx.fill(); ctx.restore(); };
      // ---- casita (pueblo al pie). lit = ventanas encendidas
      const house = (x, y, s, fill, lit, ash) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = fill; ctx.fillRect(-30, -34, 60, 34); ctx.beginPath(); ctx.moveTo(-38, -32); ctx.lineTo(0, -60); ctx.lineTo(38, -32); ctx.closePath(); ctx.fill();
        if ((ash || 0) > 0.01) { ctx.fillStyle = C.rgba([150, 146, 140], ash); ctx.beginPath(); ctx.moveTo(-38, -32); ctx.lineTo(0, -60); ctx.lineTo(38, -32); ctx.lineTo(30, -38); ctx.lineTo(0, -56); ctx.lineTo(-30, -38); ctx.closePath(); ctx.fill(); }
        if ((lit || 0) > 0.01) { ctx.fillStyle = C.rgba([255, 190, 110], lit); ctx.fillRect(-18, -24, 10, 10); ctx.fillRect(8, -24, 10, 10); } ctx.restore();
        if ((lit || 0) > 0.01) C.glow(ctx, x, y - 20 * s, 34 * s, [255, 170, 90], 0.25 * lit); };
      // ---- suelo con textura (gris de ceniza ↔ tierra fértil). Devuelve yAt
      const field = (y0, colTop, colBot, o) => { o = o || {}; const yAt = (x) => y0 + (o.amp ?? 4) * V.fbm(x * 0.004, o.seed || 5, 3);
        ctx.save(); ctx.beginPath(); ctx.moveTo(-800, H + 700); for (let x = -800; x <= W + 800; x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(W + 800, H + 700); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0, 0, y0 + (o.depth || 260)); g.addColorStop(0, C.rgba(colTop, 1)); g.addColorStop(1, C.rgba(colBot, 1)); ctx.fillStyle = g; ctx.fill();
        if (o.rows) { const r = C.rng(o.seed || 5); ctx.strokeStyle = C.rgba(o.rowCol || [0, 0, 0], o.rows); ctx.lineWidth = 1.2; for (let i = 0; i < 26; i++) { const q = Math.pow(i / 26, 1.7), y = y0 + 6 + q * 220; ctx.beginPath(); ctx.moveTo(-800, y); ctx.lineTo(W + 800, y + (r() - 0.5) * 3); ctx.stroke(); } }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 1.6; ctx.beginPath(); for (let x = -800; x <= W + 800; x += 10) x === -800 ? ctx.moveTo(x, yAt(x)) : ctx.lineTo(x, yAt(x)); ctx.stroke(); }
        ctx.restore(); return yAt; };
      // ---- ascua en el pecho (lo que guardas)
      const ember = (x, y, a, r) => { if (a <= 0.01) return; C.glow(ctx, x, y, r * 5, LAVA, 0.4 * a); C.glow(ctx, x, y, r * 2, LAVA2, 0.7 * a); node(x, y, r * 0.5, LAVA2, a); };
      // ---- mar (superficie con reflejos)
      const sea = (y0, top, bot, o) => { o = o || {}; const A = o.amp ?? 3; const yAt = (x) => y0 + A * Math.sin(x * 0.01 + T) + A * 0.5 * Math.sin(x * 0.027 - T * 1.5);
        ctx.save(); ctx.beginPath(); ctx.moveTo(-800, H + 700); for (let x = -800; x <= W + 800; x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(W + 800, H + 700); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0, 0, y0 + (o.depth || 300)); g.addColorStop(0, C.rgba(top, 1)); g.addColorStop(1, C.rgba(bot, 1)); ctx.fillStyle = g; ctx.fill();
        const r = C.rng(o.seed || 5), lc = o.line || [255, 200, 150]; ctx.lineCap = "round";
        for (let i = 0; i < (o.n || 120); i++) { const q = Math.pow(r(), 1.5), y = y0 + 6 + q * (o.span || 160), x = -400 + r() * (W + 800) + Math.sin(T * 0.6 + i) * 6, L = 10 + 50 * q, a = (o.lineA ?? 0.2) * (0.4 + 0.6 * Math.max(0, Math.sin(T * 1.2 + i * 1.7)));
          ctx.strokeStyle = C.rgba(lc, a); ctx.lineWidth = 0.8 + 1.4 * q; ctx.beginPath(); ctx.moveTo(x - L / 2, y); ctx.quadraticCurveTo(x, y - 2, x + L / 2, y); ctx.stroke(); }
        ctx.restore(); return yAt; };
      // ---- cúpula de observatorio
      const dome = (x, y, s, fill, rim, rimA) => { ctx.save(); ctx.fillStyle = fill; ctx.fillRect(x - 12 * s, y - 12 * s, 24 * s, 12 * s); ctx.beginPath(); ctx.arc(x, y - 12 * s, 12 * s, Math.PI, 0); ctx.fill();
        if (rimA > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.arc(x, y - 12 * s, 12 * s, Math.PI * 1.1, -0.2); ctx.stroke(); } ctx.restore(); };
      // ---- tronco tumbado (bosque derribado del Santa Helena)
      const log = (x, y, L, an, fill) => { ctx.save(); ctx.translate(x, y); ctx.rotate(an); ctx.fillStyle = fill; ctx.beginPath(); ctx.roundRect(-L / 2, -4, L, 8, 4); ctx.fill(); ctx.restore(); };
      const fig = (x, y, h, o) => V.figure(ctx, x, y, h, Object.assign({ t: T }, o));
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: montañas que duermen; por dentro algo se mueve; el fuego se vuelve suelo; algo arde dentro de ti
ST0 = """
      const shot = T < 16.2 ? 0 : (T < 29.2 ? 1 : 2);
      if (shot === 0) {
        // el volcán dormido al anochecer, pueblos al pie y nubes en la cima; luego la cámara baja: por dentro, muy abajo (11–16)
        const down = P(10.8, 14.2);
        const cam = { x: K([[-1, -30], [16.2, 20]]) + Math.sin(T * 0.3) * 2, y: K([[-1, 0], [10.6, 0], [14.6, 470]]), z: K([[-1, 1.0], [10, 1.06], [16.2, 1.12]]), fx: 960, fy: 820 };
        const hor = [236, 150, 100], hor2 = [255, 206, 150];
        V.sky(ctx, [[0, [10, 12, 26]], [0.5, [56, 46, 72]], [0.8, hor], [1, hor2]], 0, 820);
        D.stars(ctx, T, 0.35, 11, 200, 600, 0.002);
        const [sx, sy] = V.proj(cam, 0.05, 1480, 790); V.sun(ctx, sx, sy, 22, 0.75);
        V.rays(ctx, sx, sy, T, 0.25, { n: 18, col: [255, 196, 140], seed: 5 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 812, amp: 60, freq: 0.002, seed: 11, col: C.mixc(hor, [50, 40, 64], 0.5), colB: C.mixc(hor, [34, 28, 44], 0.65), rim: hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, 806, 70, hor, 0.4); });
        V.camLayer(ctx, cam, 0.5, () => { const yv = volc(940, 830, 1250, 470, { col: C.mixc(hor, [26, 22, 32], 0.78), colB: [10, 9, 14], rim: hor2, rimA: 0.55, sunX: 1600, trees: 160, treeCol: [14, 14, 20], treeS: 1.1, seed: 4 });
          // nubes en la cima
          for (let i = 0; i < 7; i++) puff(860 + i * 32 + Math.sin(T * 0.3 + i) * 12, 372 + Math.sin(i * 1.7) * 10, 60 + 20 * hsh(i), C.mixc(hor2, [120, 100, 120], 0.45), 0.35 * PL(6.5, 8.6, 30, 31));
          V.haze(ctx, 820, 50, hor, 0.3); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(846, [16, 14, 18], [4, 4, 6], { seed: 3, rim: hor2, rimA: 0.35, amp: 5 });
          ctx.save(); ctx.fillStyle = "#07060a"; ctx.fillRect(-600, 850, W + 1200, 900); const r = C.rng(9); ctx.strokeStyle = "rgba(60,50,60,0.5)"; ctx.lineWidth = 1.2;
          for (let i = 0; i < 9; i++) { const y = 870 + i * 70 + r() * 20; ctx.beginPath(); for (let x = -600; x < W + 600; x += 20) ctx.lineTo(x, y + 12 * V.fbm(x * 0.004, i + 3, 2)); ctx.stroke(); } ctx.restore();
          chamber(940, 1090, 260, 90, P(11.0, 13.4), 0.9 + 0.1 * Math.sin(T * 1.3));
          for (let i = 0; i < 6; i++) glowLine(curve(940 + (i - 2.5) * 30, 1010, 940 + (i - 2.5) * 12, 870, 20 * (i % 2 ? 1 : -1), 20), 1.3, LAVA, 0.5 * P(13.4, 15.2), P(13.4, 15.6));
          [[560, 0.9], [640, 1.1], [1260, 1.0], [1340, 0.8], [1420, 1.05]].forEach(([x, s], i) => house(x, yG(x) + 4, s, "#09080c", PL(6.6, 7.6, 40, 41) * (0.7 + 0.3 * Math.sin(T * 3 + i)) ));
          V.grass(ctx, T, yG, -300, 2200, { n: 120, seed: 21, h: 14, col: "#060508", skip: (x) => x > 500 && x < 1450 && false }); });
        label("POR DENTRO, MUY ABAJO", 960, 250, 26, [255, 210, 170], PL(12.0, 12.8, 15.2, 15.9));
        V.motes(ctx, T, { n: 70, alpha: 0.4, cam: cam, seed: 31 });
        V.grade(ctx, { warm: 0.5, sun: [sx, sy], floorA: 0.55, cool: 0.22 });
        dip(P(15.6, 16.2));
      } else if (shot === 1) {
        // el volcán sigue vivo: un hilo de humo; el fuego (lava) se enfría y se vuelve suelo donde brota algo (24–28.5)
        const cool = P(24.4, 27.4);
        const cam = { x: K([[16.2, -40], [29.2, 30]]), y: 0, z: K([[16.2, 1.0], [24, 1.08], [29.2, 1.25]]), fx: 960, fy: 840 };
        const hor = [220, 120, 90], hor2 = [255, 190, 140];
        V.sky(ctx, [[0, [6, 6, 16]], [0.55, [40, 28, 46]], [0.82, hor], [1, hor2]], 0, 800);
        D.stars(ctx, T, 0.6, 13, 220, 640, 0.002);
        V.camLayer(ctx, cam, 0.4, () => { volc(960, 800, 1100, 420, { col: [30, 22, 28], colB: [8, 6, 10], rim: hor2, rimA: 0.35, glow: 0.7 + 0.2 * Math.sin(T * 2), seed: 6 });
          plume(960, 390, 380, 0.75, { wind: 0.4, r0: 26, r1: 170, lit: 0.6, speed: 0.06 });
          glowLine([[950, 400], [930, 470], [900, 560], [880, 640], [840, 740], [800, 800]], 2.2, LAVA, 0.8 * (1 - cool), 1); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(860, C.mixc([30, 12, 8], [34, 26, 20], cool), [4, 3, 4], { seed: 7, rim: C.mixc(LAVA, hor2, cool), rimA: 0.4, amp: 6 });
          // la colada en primer plano: brilla y se enfría
          ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 14; i++) { const x = 560 + i * 60, y = yG(x) + 6 + 6 * Math.sin(i); glowLine([[x - 30, y], [x, y + 4 * Math.sin(T + i)], [x + 30, y + 2]], 2.4, C.mixc(LAVA, [60, 30, 20], cool), (1 - cool) * 0.9, 1); } ctx.restore();
          const gr = P(26.0, 29.0); sprout(960, yG(960) + 2, 5.5, gr, "#3c6a2a"); if (gr > 0.2) C.glow(ctx, 960, yG(960) - 50, 110, [200, 255, 170], 0.3 * gr); });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 35, col: [255, 170, 110] });
        fall(60, 0.25 * (1 - cool), 61, [255, 150, 80], 0.6, true);
        V.grade(ctx, { warm: 0.6, sun: [960, 420], floorA: 0.55, cool: 0.2 });
        dip(1 - P(16.2, 16.9)); dip(P(28.6, 29.2));
      } else {
        // tú, de pie frente al volcán; algo arde dentro de ti; el título
        const cam = { x: K([[29.2, 30], [40, -20]]), y: 0, z: K([[29.2, 1.12], [40, 1.0]]), fx: 960, fy: 866 };
        const hor = [240, 140, 96], hor2 = [255, 204, 150];
        V.sky(ctx, [[0, [8, 8, 20]], [0.5, [52, 36, 58]], [0.8, hor], [1, hor2]], 0, 860);
        D.stars(ctx, T, 0.5, 15, 220, 600, 0.002);
        V.camLayer(ctx, cam, 0.3, () => { volc(1240, 850, 1000, 400, { col: C.mixc(hor, [24, 18, 26], 0.8), colB: [10, 8, 12], rim: hor2, rimA: 0.4, glow: 0.6, sunX: 1300, seed: 8 }); plume(1240, 456, 300, 0.55, { wind: -0.3, r0: 20, r1: 140, lit: 0.5, speed: 0.05 }); V.haze(ctx, 850, 60, hor, 0.35); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [14, 11, 14], [3, 3, 4], { seed: 9, rim: hor2, rimA: 0.45 });
          V.longShadow(ctx, 860, 866, 260, 0.5, -1);
          fig(860, 866, 300, { look: 0.25, coat: "long", build: 1.08, fill: "#040306", rim: hor2, rimA: 0.75, light: 1, glow: 0.3, seed: 2.1 });
          ember(860 + 12, 866 - 300 * 0.68, P(30.4, 32.4) * (0.8 + 0.2 * Math.sin(T * 3)), 9); });
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 37, col: [255, 180, 120] });
        V.grade(ctx, { warm: 0.55, sun: [1240, 460], floorA: 0.55, cool: 0.2 });
        dip(1 - P(29.2, 29.9));
      }
"""

# ---------------------------------------------------------------- CH1 la presión: Pinatubo dormido 500 años, el magma se junta, 1991; lo que callas; soltarlo de a poco
ST1 = """
      const shot = T < 15.0 ? 0 : (T < 28.2 ? 1 : 2);
      if (shot === 0) {
        // monte boscoso y discreto; un campesino pasa con su carabao... (silueta caminando); pueblo al pie
        const cam = { x: K([[-1, -40], [15, 30]]) + Math.sin(T * 0.3) * 2, y: 0, z: K([[-1, 1.0], [15, 1.1]]), fx: 960, fy: 866 };
        const hor = [210, 160, 110], hor2 = [255, 214, 160];
        V.sky(ctx, [[0, [16, 22, 36]], [0.5, [70, 70, 86]], [0.8, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 520, 760); V.sun(ctx, sx, sy, 22, 0.7);
        V.rays(ctx, sx, sy, T, 0.22, { n: 16, col: [255, 210, 150], seed: 3 });
        V.camLayer(ctx, cam, 0.25, () => { volc(1000, 820, 1300, 330, { kind: "dome", col: C.mixc(hor, [24, 34, 30], 0.75), colB: [10, 14, 12], rim: hor2, rimA: 0.3, sunX: 400, trees: 260, treeCol: [14, 22, 18], seed: 12 });
          V.range(ctx, { base: 836, amp: 50, freq: 0.003, seed: 15, col: C.mixc(hor, [18, 22, 20], 0.8), colB: [8, 10, 9], rim: hor2, rimA: 0.2, sunX: sx }); V.haze(ctx, 830, 60, hor, 0.3); });
        V.camLayer(ctx, cam, 0.6, () => { V.treeline(ctx, { base: 852, col: C.mixc(hor, [8, 10, 9], 0.85), h: 60, seed: 13, win: 0.5, noHouseIn: [700, 1200] }); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [12, 14, 12], [3, 4, 3], { seed: 11, rim: hor2, rimA: 0.35 });
          V.grass(ctx, T, yG, -300, 2200, { n: 160, seed: 23, h: 18, col: "#050605" });
          const x0 = 520, x = x0 + (T + 1) * 34; fig(x, 866, 240, { walk: (x - x0) / (240 / 180 * 22.3), coat: "jacket", build: 1.1, bag: true, fill: "#050506", rim: hor2, rimA: 0.6, light: -1, glow: 0.15, seed: 4.4 }); });
        label("~500 AÑOS EN SILENCIO", 960, 360, 28, [255, 226, 190], PL(7.4, 8.2, 13.6, 14.4));
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 41 });
        V.grade(ctx, { warm: 0.45, sun: [sx, sy], floorA: 0.55, cool: 0.2 });
        dateTag("FILIPINAS  ·  MONTE PINATUBO", PL(4.2, 5.0, 10.4, 11.2));
        dip(P(14.4, 15.0));
      } else if (shot === 1) {
        // corte: debajo del monte la cámara de magma crece en silencio (15–23); 1991: la montaña despierta (23.4–28)
        const wake = P(23.2, 25.8);
        const cam = { x: Math.sin(T * 0.3) * 3 + wake * Math.sin(T * 40) * 3, y: K([[15, 120], [22.6, 120], [25.6, 0]]), z: K([[15, 1.0], [22.6, 1.08], [25.6, 1.0], [28.2, 1.06]]), fx: 960, fy: 600 };
        V.sky(ctx, [[0, C.mixc([12, 14, 24], [40, 18, 14], wake)], [0.7, C.mixc([60, 56, 70], [160, 70, 40], wake)], [1, C.mixc([120, 100, 100], [255, 140, 70], wake)]], 0, 560);
        V.camLayer(ctx, cam, 1.0, () => {
          const yv = volc(960, 560, 1300, 230, { kind: "dome", col: C.mixc([30, 40, 34], [50, 30, 26], wake), colB: [10, 12, 10], rim: C.mixc([200, 200, 180], LAVA2, wake), rimA: 0.35, trees: 240, treeCol: [12, 18, 14], seed: 12, glow: wake });
          // capas de roca
          ctx.save(); const g = ctx.createLinearGradient(0, 560, 0, 1200); g.addColorStop(0, "#0c0a0e"); g.addColorStop(1, "#040306"); ctx.fillStyle = g; ctx.fillRect(-600, 566, W + 1200, 900);
          const r = C.rng(19); for (let i = 0; i < 8; i++) { const y = 600 + i * 46 + r() * 10; ctx.strokeStyle = `rgba(80,70,80,${0.35 - i * 0.03})`; ctx.lineWidth = 1.2; ctx.beginPath(); for (let x = -600; x < W + 600; x += 20) ctx.lineTo(x, y + 10 * V.fbm(x * 0.004, i + 9, 2)); ctx.stroke(); } ctx.restore();
          const gr = K([[15, 0.45], [22.8, 1.0]]);
          chamber(960, 790, 300, 70, P(15.2, 16.4), gr);
          // gases que suben y se juntan bajo la cima
          for (let i = 0; i < 18; i++) { const q = ((T * 0.18 + i / 18) % 1), bx = 960 + (hsh(i) - 0.5) * 300 * (1 - q * 0.8), by = 760 - q * 180; node(bx, by, 1.8, [255, 200, 140], 0.55 * Math.sin(q * 3.14) * P(16.2, 17.4) * (1 - wake)); }
          glowLine([[960, 730], [950, 680], [966, 630], [960, 566]], 2.6, LAVA, P(22.6, 24.0), P(22.6, 24.0)); });
        // la erupción
        V.camLayer(ctx, cam, 0.9, () => { plume(960, 330, 640, wake, { n: 40, wind: 0.15, r0: 50, r1: 360, lit: 1, speed: 0.11, col: [52, 44, 46] }); });
        fall(90, 0.5 * wake, 63, [255, 150, 80], 1.4, true);
        label("SIN RUIDO. SIN QUE NADIE LO VIERA.", 960, 980 - 640, 22, [255, 210, 170], PL(19.4, 20.2, 22.4, 23.0));
        V.grade(ctx, { warm: 0.4 + 0.4 * wake, sun: [960, 400], floorA: 0.3, cool: 0.2 * (1 - wake) });
        dateTag("1991  ·  FILIPINAS", PL(23.6, 24.4, 27.2, 27.9));
        dip(1 - P(15.0, 15.6)); dip(P(27.6, 28.2));
      } else {
        // tú: lo que no dices se acumula en el pecho (28–42); lo sueltas de a poco con alguien de confianza (42–50); un volcán lejano revienta (50–54)
        const rel = P(42.8, 49.0), pal = P(47.0, 49.0), boom = P(51.2, 53.0);
        const cam = { x: K([[28.2, 20], [42, -10], [49, -40], [56, -60]]), y: 0, z: K([[28.2, 1.15], [41, 1.25], [49, 1.0], [56, 1.04]]), fx: 960, fy: 866 };
        const hor = C.mixc([110, 80, 100], [240, 150, 100], rel), hor2 = C.mixc([170, 140, 160], [255, 206, 150], rel);
        V.sky(ctx, [[0, [6, 6, 14]], [0.55, C.mixc([24, 20, 34], [52, 38, 58], rel)], [0.82, hor], [1, hor2]], 0, 860);
        D.stars(ctx, T, 0.7 - 0.4 * rel, 19, 240, 620, 0.002);
        V.camLayer(ctx, cam, 0.25, () => { volc(1500, 850, 720, 300, { col: C.mixc(hor, [20, 16, 24], 0.8), colB: [8, 7, 10], rim: hor2, rimA: 0.3, glow: 0.3 + boom, seed: 21 });
          plume(1500, 556, 420, boom * (1 - P(54.5, 56)), { n: 30, wind: 0.2, r0: 30, r1: 220, lit: 1, speed: 0.16 }); V.haze(ctx, 850, 60, hor, 0.3); });
        V.camLayer(ctx, cam, 1.0, () => { field(866, [14, 12, 16], [3, 3, 4], { seed: 13, rim: hor2, rimA: 0.4 });
          const mx = 960 - pal * 120, fx2 = 1120;
          V.longShadow(ctx, mx, 866, 240, 0.45, -1);
          fig(mx, 866, 300, { hunch: 0.7 * (1 - rel), look: 0.15 * rel, pockets: 1 - rel, coat: "jacket", build: 1.1, fill: "#040306", rim: hor2, rimA: 0.7, light: 1, glow: 0.25, seed: 3.1 });
          if (pal > 0.01) fig(fx2 + (1 - pal) * 300, 866, 280, { flip: true, walk: pal < 1 ? (1 - pal) * 300 / (280 / 180 * 22.3) : null, coat: "long", hair: "long", build: 0.95, fill: "#050407", rim: hor2, rimA: 0.6 * pal, light: -1, glow: 0.2, seed: 5.5 });
          // el ascua crece con cada cosa que callas, y baja cuando la sueltas
          const acc = 0.2 + 0.25 * P(31.0, 31.6) + 0.25 * P(32.8, 33.4) + 0.3 * P(35.6, 36.2) + 0.4 * P(40.8, 41.6), lvl = acc * (1 - 0.65 * rel);
          const ex = mx + 14, ey = 866 - 300 * 0.68; ember(ex, ey, Math.min(1, lvl) * (0.85 + 0.15 * Math.sin(T * (3 + 4 * lvl))), 6 + 10 * lvl);
          // las palabras que te tragas caen hacia el pecho
          [["LO QUE NO DICES", 31.0, 640, 420], ["LO QUE TE TRAGAS", 32.9, 1280, 380], ["\\u201cNO ES NADA\\u201d", 35.6, 760, 340]].forEach(([w, t0, x0, y0]) => { const q = P(t0, t0 + 2.4); label(w, C.lerp(x0, ex, q * q), C.lerp(y0, ey, q * q), 20 - 8 * q, [255, 200, 150], PL(t0, t0 + 0.4, t0 + 2.0, t0 + 2.5)); });
          // de a poco: hilos de luz que salen y se van (háblalo, escríbelo, compártelo)
          for (let i = 0; i < 16; i++) { const q = ((T * 0.35 + i / 16) % 1); node(ex + Math.sin(q * 5 + i) * 30 * q + (pal ? q * 90 : 0), ey - q * 260, 2, [255, 214, 160], 0.6 * rel * (1 - P(50.4, 51.2)) * Math.sin(q * 3.14)); } });
        label("SE ACUMULA", 960, 360, 26, [255, 180, 120], PL(40.9, 41.6, 42.6, 43.2));
        V.motes(ctx, T, { n: 70, alpha: 0.4, cam: cam, seed: 43, col: [255, 190, 130] });
        V.grade(ctx, { warm: 0.3 + 0.4 * rel, sun: [1500, 560], floorA: 0.55, cool: 0.25 - 0.1 * rel });
        dip(1 - P(28.2, 28.9));
      }
"""

# ---------------------------------------------------------------- CH2 la grieta: la milpa de Dionisio Pulido, 1943; la tierra se abre; 50 m en un día, 100 en una semana; los comienzos pequeños
ST2 = """
      const shot = T < 21.2 ? 0 : (T < 35.0 ? 1 : 2);
      const hor = [242, 166, 104], hor2 = [255, 214, 160];
      if (shot === 0) {
        const open = P(15.6, 18.2), smoke = P(16.4, 20.6);
        const cam = { x: K([[-1, -40], [15, 0], [21.2, 10]]) + Math.sin(T * 0.3) * 2 + open * Math.sin(T * 37) * 2 * (1 - P(18, 19)), y: 0, z: K([[-1, 1.0], [15, 1.06], [17, 1.2], [21.2, 1.42]]), fx: 962, fy: 840 };
        V.sky(ctx, [[0, [22, 26, 44]], [0.5, [88, 76, 92]], [0.8, hor], [1, hor2]], 0, 830);
        const [sx, sy] = V.proj(cam, 0.05, 1480, 760); V.sun(ctx, sx, sy, 24, 0.8);
        V.rays(ctx, sx, sy, T, 0.3, { n: 18, col: [255, 206, 150], seed: 7 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 810, amp: 90, freq: 0.0022, seed: 31, col: C.mixc(hor, [50, 44, 60], 0.5), colB: C.mixc(hor, [34, 30, 42], 0.65), rim: hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, 806, 70, hor, 0.4); });
        V.camLayer(ctx, cam, 0.4, () => { V.range(ctx, { base: 826, amp: 40, freq: 0.004, seed: 33, col: C.mixc(hor, [20, 18, 22], 0.78), colB: [10, 9, 12], rim: hor2, rimA: 0.2, sunX: sx }); V.haze(ctx, 828, 30, hor, 0.25); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(840, [22, 16, 14], [5, 4, 4], { seed: 15, rim: hor2, rimA: 0.4, rows: 0.5 });
          // surcos de maíz a los lados (fuera de la zona central)
          for (let i = 0; i < 34; i++) { const x = -200 + i * 70 + hsh(i) * 20; if (x > 560 && x < 1380) continue; corn(x, yG(x) + 8 + hsh(i + 1) * 10, 150 + hsh(i + 2) * 40, "#08070a", 1, hor2, 0.3); }
          // la tierra se hincha y se abre frente a ellos
          if (open > 0.01) { ctx.save(); ctx.fillStyle = "#0a0708"; ctx.beginPath(); ctx.moveTo(800, 848); ctx.quadraticCurveTo(960, 846 - 60 * open, 1120, 848); ctx.closePath(); ctx.fill(); ctx.restore();
            C.glow(ctx, 962, 830 - 20 * open, 140 * open, LAVA, 0.4 * open);
            glowLine([[860, 840 - 10 * open], [905, 830 - 22 * open], [940, 826 - 34 * open], [962, 818 - 40 * open], [990, 826 - 30 * open], [1030, 832 - 18 * open], [1070, 842 - 8 * open]], 4, LAVA, open, open); }
          plume(962, 812, 420, smoke, { n: 26, wind: 0.25, r0: 16, r1: 150, col: [56, 50, 52], speed: 0.09, lit: 0.4 });
          // la fogata de ramas (antes de que se abra)
          const fire = 1 - P(15.6, 17); if (fire > 0.01) { C.glow(ctx, 760, 830, 40, LAVA, 0.6 * fire * (0.8 + 0.2 * Math.sin(T * 9))); plume(760, 822, 160, 0.4 * fire, { n: 12, wind: 0.2, r0: 6, r1: 50, col: [90, 86, 88], speed: 0.15 }); }
          // Dionisio y Paula: trabajan; al abrirse la tierra retroceden
          const back = P(16.2, 18.8) * 50;
          fig(700 - back, 846, 250, { flip: false, hunch: 0.5 * (1 - P(15.6, 16.4)), look: 0.2 * open, coat: "jacket", build: 1.1, fill: "#050405", rim: hor2, rimA: 0.65, light: 1, glow: 0.2, seed: 1.7, walk: back > 0.3 && back < 49.7 ? back / (250 / 180 * 22.3) : null });
          fig(1220 + back, 846, 232, { flip: true, hair: "bun", coat: "long", build: 0.92, fill: "#050405", rim: hor2, rimA: 0.6, light: 1, glow: 0.2, seed: 2.9, look: 0.2 * open, walk: back > 0.3 && back < 49.7 ? back / (232 / 180 * 22.3) : null }); });
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 47 });
        V.grade(ctx, { warm: 0.55, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dateTag("20 DE FEBRERO DE 1943  ·  MICHOACÁN", PL(4.4, 5.2, 13.4, 14.2));
        dip(P(20.6, 21.2));
      } else if (shot === 1) {
        // lapso: el cono crece en la milpa (50 m en un día, 100 m en una semana): el Paricutín
        const g = K([[21.2, 0.08], [25, 0.5], [28.2, 1.0], [35, 1.12]]), night = PL(22, 23.4, 26.2, 27.6);
        const cam = { x: Math.sin(T * 0.3) * 3, y: 0, z: K([[21.2, 1.1], [35, 1.0]]), fx: 960, fy: 840 };
        const h2 = C.mixc(hor, [120, 60, 60], night);
        V.sky(ctx, [[0, C.mixc([22, 26, 44], [6, 6, 14], night)], [0.5, C.mixc([88, 76, 92], [30, 20, 30], night)], [0.8, h2], [1, hor2]], 0, 830);
        D.stars(ctx, T, night, 21, 200, 600, 0.002);
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 810, amp: 90, freq: 0.0022, seed: 31, col: C.mixc(h2, [50, 44, 60], 0.5), colB: C.mixc(h2, [34, 30, 42], 0.65), rim: hor2, rimA: 0.2 }); V.haze(ctx, 806, 70, h2, 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(840, [22, 16, 14], [5, 4, 4], { seed: 15, rim: hor2, rimA: 0.35, rows: 0.5 });
          const ch = 70 + 400 * g, cw = 240 + 700 * g;
          volc(1040, 846, cw, ch, { noBase: true, col: [28, 20, 20], colB: [8, 6, 6], rim: hor2, rimA: 0.4, glow: 0.6 + 0.4 * night, crater: 0.14, seed: 23, sunX: 1600 });
          plume(1040, 846 - ch + 6, 320 + 200 * g, 0.85, { n: 30, wind: 0.3, r0: 16 + 20 * g, r1: 120 + 140 * g, lit: 0.5 + 0.5 * night, speed: 0.1 });
          fall(60, 0.3 + 0.4 * night, 65, [255, 150, 80], 1.2, true);
          for (let i = 0; i < 26; i++) { const x = -200 + i * 90 + hsh(i) * 30; if (x > 420 && x < 1500) continue; corn(x, yG(x) + 10, 140 + hsh(i + 2) * 40, "#070608", 1, hor2, 0.25); }
          // escala: el campesino junto a la milpa, a la izquierda
          fig(560, 846, 160, { look: 0.4, coat: "jacket", build: 1.1, fill: "#050405", rim: hor2, rimA: 0.6, light: 1, glow: 0.2, seed: 1.7 });
          // regla de altura
          const ruler = PL(22.0, 22.8, 33.6, 34.6); if (ruler > 0.01) { const top = 846 - ch; glowLine([[1360, 846], [1360, top]], 1.2, [255, 220, 180], 0.6 * ruler, 1); glowLine([[1344, top], [1376, top]], 1.2, [255, 220, 180], 0.6 * ruler, 1); } });
        const top = 846 - (70 + 400 * g);
        label("1 DÍA · 50 M", 1360 + 0, Math.max(330, top - 30), 22, [255, 226, 190], PL(22.2, 23.0, 25.6, 26.2));
        label("1 SEMANA · 100 M", 1360, Math.max(330, top - 30), 22, [255, 226, 190], PL(26.2, 26.9, 28.8, 29.4));
        label("PARICUTÍN", 1040, 330, 34, [255, 214, 170], PL(29.4, 30.2, 34.0, 34.8));
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 49, col: [255, 180, 120] });
        V.grade(ctx, { warm: 0.55, sun: [1040, 500], floorA: 0.55, cool: 0.2 });
        dip(1 - P(21.2, 21.8)); dip(P(34.4, 35.0));
      } else {
        // tú y tu grieta: tres grietas pequeñas (idea, intento, decisión); la gente pasa y solo ve humo; detrás se dibuja la montaña que viene
        const ghost = P(51.0, 55.0);
        const cam = { x: K([[35, -30], [56.5, 30]]), y: 0, z: K([[35, 1.12], [47, 1.0], [56.5, 1.04]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, [8, 8, 18]], [0.55, [40, 30, 46]], [0.82, [200, 120, 90]], [1, hor2]], 0, 860);
        D.stars(ctx, T, 0.6, 23, 220, 600, 0.002);
        // la montaña fantasma (lo que viene)
        V.camLayer(ctx, cam, 0.3, () => { if (ghost > 0.01) { const pts = []; for (let i = 0; i <= 60; i++) { const u = i / 30 - 1, x = 1060 + u * 560, a = Math.abs(u), y = 850 - 440 * (a < 0.12 ? 1 : Math.pow((1 - a) / 0.88, 1.45)); pts.push([x, y]); } glowLine(pts, 1.6, [255, 200, 140], 0.55 * ghost, ghost); } V.haze(ctx, 856, 50, [200, 120, 90], 0.3); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 12, 14], [3, 3, 4], { seed: 17, rim: hor2, rimA: 0.4 });
          const cracks = [[1000, 38.0], [1120, 41.4], [1220, 44.4]];
          cracks.forEach(([x, t0], i) => { const g = P(t0, t0 + 1.2); if (g <= 0.01) return; const L = 40 + 16 * i; C.glow(ctx, x, 864, 60 * g, LAVA, 0.35 * g); glowLine([[x - L, 868], [x - L / 3, 860 - 6 * g], [x + L / 4, 868], [x + L, 863]], 2.6, LAVA, g * (0.8 + 0.2 * Math.sin(T * 4 + i)), g);
            plume(x, 860, 200 + 50 * i, 0.75 * g, { n: 12, wind: 0.2, r0: 6, r1: 40, col: [90, 84, 86], speed: 0.12 }); });
          label("UNA IDEA", 1000, 900 - 120, 16, [255, 210, 170], PL(41.4, 41.9, 46.4, 47.0)); label("UN PRIMER INTENTO", 1120, 900 - 60 - 120, 16, [255, 210, 170], PL(42.7, 43.2, 46.4, 47.0)); label("UNA DECISIÓN CHIQUITA", 1220, 900 - 120 - 120, 16, [255, 210, 170], PL(44.5, 45.0, 46.4, 47.0));
          // tú, agachado junto a tu grieta
          fig(840, 866, 300, { hunch: 0.6 * (1 - P(49.6, 51.6)), look: 0.4 * P(51.0, 53.0), coat: "jacket", build: 1.12, fill: "#040306", rim: hor2, rimA: 0.7, light: 1, glow: 0.25, seed: 3.6 });
          // los que pasan sin mirar (47–51)
          for (let k = 0; k < 3; k++) { const x0 = 1700 + k * 220, x = x0 - Math.max(0, T - 46.4) * 110; if (T < 46.4 || x < 200) continue; const h = 250 - k * 14;
            fig(x, 866 - 4, h, { flip: true, walk: (x0 - x) / (h / 180 * 22.3) + k, coat: k % 2 ? "long" : "jacket", hair: k === 1 ? "long" : "short", fill: "#0a080c", rim: hor2, rimA: 0.35, light: 1, seed: 8 + k }); } });
        label("SOLO VEN HUMO", 960, 360, 26, [220, 214, 210], PL(49.6, 50.2, 51.0, 51.4));
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 53, col: [255, 190, 130] });
        V.grade(ctx, { warm: 0.4, sun: [1100, 600], floorA: 0.55, cool: 0.22 });
        dip(1 - P(35.0, 35.7));
      }
"""

# ---------------------------------------------------------------- CH3 la ceniza: todo gris; con el tiempo, tierra fértil; tus cenizas
ST3 = """
      const shot = T < 15.0 ? 0 : (T < 32.2 ? 1 : 2);
      if (shot === 0) {
        // la erupción al fondo; cae ceniza sobre campos, caminos y techos; un campesino camina encorvado
        const ash = P(4.0, 11.5);
        const cam = { x: K([[-1, 40], [15, -30]]) + Math.sin(T * 0.3) * 2, y: 0, z: K([[-1, 1.0], [15, 1.1]]), fx: 960, fy: 866 };
        const hor = C.mixc([220, 140, 100], [130, 120, 120], ash), hor2 = C.mixc([255, 200, 150], [180, 172, 168], ash);
        V.sky(ctx, [[0, C.mixc([14, 14, 24], [40, 38, 42], ash)], [0.55, C.mixc([60, 46, 60], [80, 76, 80], ash)], [0.82, hor], [1, hor2]], 0, 860);
        V.camLayer(ctx, cam, 0.2, () => { volc(560, 820, 900, 380, { col: C.mixc(hor, [30, 26, 30], 0.7), colB: [14, 12, 14], rim: hor2, rimA: 0.25, glow: 0.8, seed: 25 });
          plume(560, 446, 520, 0.95, { n: 40, wind: 0.9, r0: 40, r1: 360, lit: 0.6, speed: 0.07, col: [70, 66, 68] }); V.haze(ctx, 830, 90, hor, 0.45); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, C.mixc([24, 20, 16], [120, 116, 112], ash), C.mixc([6, 5, 4], [40, 38, 38], ash), { seed: 19, rim: hor2, rimA: 0.3, rows: 0.35 });
          // camino
          ctx.save(); ctx.fillStyle = C.rgba(C.mixc([40, 34, 28], [150, 146, 140], ash), 1); ctx.beginPath(); ctx.moveTo(900, 868); ctx.lineTo(1020, 868); ctx.lineTo(1400, 1100); ctx.lineTo(700, 1100); ctx.closePath(); ctx.fill(); ctx.restore();
          [[600, 1.2], [700, 1.0], [1300, 1.1], [1400, 0.9]].forEach(([x, s], i) => house(x, yG(x) + 4, s, "#0c0b0e", 0.3, ash));
          for (let i = 0; i < 30; i++) { const x = -200 + i * 80 + hsh(i + 7) * 20; if (x > 460 && x < 1480) continue; corn(x, yG(x) + 10, 130 + hsh(i) * 40, C.rgba(C.mixc([8, 8, 10], [90, 88, 86], ash * 0.7), 1), 0.5); }
          const x0 = 1200, x = x0 - (T + 1) * 26; fig(x, 866, 270, { flip: true, walk: (x0 - x) / (270 / 180 * 22.3), hunch: 0.6, coat: "long", build: 1.1, fill: "#08080a", rim: hor2, rimA: 0.45, light: -1, seed: 6.2 }); });
        fall(260, 0.6 * ash, 67, [190, 186, 180], 0.5);
        V.grade(ctx, { warm: 0.2 * (1 - ash), sun: [560, 500], floorA: 0.5, cool: 0.15 });
        dip(P(14.4, 15.0));
      } else if (shot === 1) {
        // lapso: la ceniza gris se vuelve tierra oscura y rica; brotan las milpas al pie del volcán (ya tranquilo y verde)
        const soil = P(15.4, 19.6), crop = P(20.0, 27.0), sun = P(15, 32);
        const cam = { x: K([[15, -40], [32.2, 40]]), y: 0, z: K([[15, 1.0], [32.2, 1.12]]), fx: 960, fy: 866 };
        const hor = C.mixc([150, 140, 136], [246, 170, 110], sun), hor2 = C.mixc([200, 196, 190], [255, 220, 170], sun);
        V.sky(ctx, [[0, C.mixc([40, 40, 46], [30, 40, 70], sun)], [0.55, C.mixc([90, 88, 92], [110, 110, 130], sun)], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1500, C.lerp(860, 690, sun)); V.sun(ctx, sx, sy, 24, sun);
        V.rays(ctx, sx, sy, T, 0.35 * sun, { n: 20, col: [255, 214, 160], seed: 9 });
        V.camLayer(ctx, cam, 0.2, () => { volc(760, 820, 1000, 400, { col: C.mixc(hor, C.mixc([40, 40, 40], [24, 38, 30], crop), 0.7), colB: [12, 14, 12], rim: hor2, rimA: 0.35, sunX: sx, trees: Math.round(220 * crop), treeCol: [16, 28, 18], seed: 25 });
          plume(760, 424, 160, 0.3 * (1 - soil), { n: 14, wind: 0.5, r0: 10, r1: 60, speed: 0.05 }); V.haze(ctx, 830, 80, hor, 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { const top = C.mixc([128, 124, 120], [44, 30, 20], soil), bot = C.mixc([40, 38, 38], [10, 7, 5], soil);
          const yG = field(866, top, bot, { seed: 19, rim: hor2, rimA: 0.35, rows: 0.4 + 0.3 * soil });
          // surcos que reverdecen: plantas en filas que crecen
          for (let row = 0; row < 4; row++) { const yy = 880 + row * 22, n = 22 + row * 4;
            for (let i = 0; i < n; i++) { const x = -100 + (i + (row % 2) * 0.5) * (2100 / n), g = C.clamp(crop * 1.3 - hsh(i + row * 40) * 0.3); if (row === 0) corn(x, yy - 10, 40 + 110 * g, C.rgba(C.mixc([14, 18, 12], [24, 46, 22], g), 1), g, hor2, 0.3 * g); else sprout(x, yy - 10, 1.6 + row * 0.5, g, "#2c4a20"); } }
          fig(1080, 866, 280, { look: 0.15, coat: "jacket", build: 1.1, bag: true, fill: "#060506", rim: hor2, rimA: 0.65, light: 1, glow: 0.25 * sun, seed: 6.2 }); });
        label("SUELOS VOLCÁNICOS: DE LOS MÁS FÉRTILES DEL PLANETA", 960, 360, 22, [255, 230, 196], PL(21.4, 22.2, 26.6, 27.4));
        fall(160, 0.4 * (1 - soil), 69, [190, 186, 180], 0.4);
        V.motes(ctx, T, { n: 70, alpha: 0.45 * sun, cam: cam, seed: 57 });
        V.grade(ctx, { warm: 0.55 * sun, sun: [sx, sy], floorA: 0.5, cool: 0.18 });
        dip(1 - P(15, 15.6)); dip(P(31.6, 32.2));
      } else {
        // tú en una llanura gris; debajo, raíces de luz; al final brota algo verde a tus pies
        const work = P(42.0, 45.0), green = P(44.6, 47.6);
        const cam = { x: K([[32.2, 30], [48, -20]]), y: 0, z: K([[32.2, 1.14], [44, 1.04], [48, 1.0]]), fx: 960, fy: 866 };
        const hor = C.mixc([140, 132, 130], [240, 170, 116], green), hor2 = C.mixc([200, 196, 190], [255, 214, 166], green);
        V.sky(ctx, [[0, [16, 18, 26]], [0.55, C.mixc([70, 68, 74], [70, 60, 80], green)], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 560, C.lerp(880, 760, green)); V.sun(ctx, sx, sy, 22, 0.3 + 0.6 * green);
        V.camLayer(ctx, cam, 0.25, () => { volc(1400, 846, 800, 300, { col: C.mixc(hor, [36, 36, 38], 0.75), colB: [12, 12, 14], rim: hor2, rimA: 0.25, seed: 27 }); V.haze(ctx, 846, 60, hor, 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, C.mixc([110, 106, 102], [60, 50, 40], green * 0.6), [20, 18, 18], { seed: 21, rim: hor2, rimA: 0.35 });
          // raíces de luz bajo la ceniza
          if (work > 0.01) for (let i = 0; i < 9; i++) { const a0 = -0.4 + i * 0.1 + (i - 4) * 0.25, L = 90 + 140 * hsh(i); glowLine(curve(960, 870, 960 + Math.sin(a0) * L * 2.2, 870 + 10 + 8 * hsh(i + 3), 0, 20), 1, [255, 220, 150], 0.5 * work, work); }
          for (let i = 0; i < 20; i++) { const x = 960 + (hsh(i) - 0.5) * 900 * green, g = C.clamp(green * 1.6 - Math.abs(x - 960) / 600); sprout(x, yG(x) + 2, 1.6 + hsh(i + 9), g, "#3a6a28"); }
          fig(960, 866, 300, { hunch: 0.5 * (1 - green), look: 0.3 * green, coat: "long", build: 1.08, fill: "#050405", rim: hor2, rimA: 0.7, light: -1, glow: 0.25, seed: 7.7 }); });
        fall(140, 0.35 * (1 - green), 71, [200, 196, 190], 0.4);
        label("HOY SOLO VES LO GRIS", 960, 360, 24, [220, 216, 212], PL(39.8, 40.5, 42.4, 43.2));
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 59 });
        V.grade(ctx, { warm: 0.5 * green, sun: [sx, sy], floorA: 0.55, cool: 0.2 });
        dip(1 - P(32.2, 32.9));
      }
"""

# ---------------------------------------------------------------- CH4 la primera flor: Santa Helena 1980, la llanura de pómez; un lupino solitario; deja suelo; tú empiezas el jardín
ST4 = """
      const shot = T < 18.4 ? 0 : (T < 37.6 ? 1 : 2);
      if (shot === 0) {
        const cam = { x: K([[-1, -40], [18.4, 40]]) + Math.sin(T * 0.3) * 2, y: 0, z: K([[-1, 1.0], [18.4, 1.1]]), fx: 960, fy: 866 };
        const hor = [200, 150, 120], hor2 = [250, 210, 170];
        V.sky(ctx, [[0, [22, 26, 40]], [0.55, [80, 78, 92]], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1500, 740); V.sun(ctx, sx, sy, 22, 0.6);
        V.camLayer(ctx, cam, 0.2, () => { volc(960, 830, 1300, 440, { blown: 1, crater: 0.1, col: C.mixc(hor, [48, 46, 50], 0.7), colB: [16, 16, 18], rim: hor2, rimA: 0.35, sunX: sx, seed: 29 });
          plume(1010, 520, 200, 0.5, { n: 16, wind: 0.4, r0: 20, r1: 80, col: [140, 136, 136], speed: 0.05 }); V.haze(ctx, 836, 70, hor, 0.45); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [96, 92, 88], [30, 28, 28], { seed: 23, rim: hor2, rimA: 0.3 });
          // troncos derribados, todos hacia el mismo lado
          const r = C.rng(31); for (let i = 0; i < 40; i++) { const x = -200 + r() * 2300, y = 870 + Math.pow(r(), 1.5) * 160, L = 60 + r() * 140; log(x, y, L * (0.6 + (y - 860) / 300), 0.05 + r() * 0.08, "#1a1716"); }
          // un tocón en pie (silueta de escala)
          ctx.save(); ctx.fillStyle = "#121010"; ctx.fillRect(560, 760, 14, 110); ctx.fillRect(1350, 790, 10, 80); ctx.restore(); });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 61, col: [220, 214, 206] });
        label("LLANURA DE PÓMEZ", 960, 360, 26, [236, 230, 222], PL(11.0, 11.8, 16.4, 17.2));
        V.grade(ctx, { warm: 0.3, sun: [sx, sy], floorA: 0.5, cool: 0.22 });
        dateTag("1980  ·  MONTE SANTA HELENA, EE. UU.", PL(4.4, 5.2, 9.6, 10.4));
        dip(P(17.8, 18.4));
      } else if (shot === 1) {
        // un año después: el científico encuentra el lupino; nitrógeno del aire a las raíces; al morir deja suelo y llegan otras plantas
        const find = P(19.4, 23.6), close = P(23.6, 26.4), nit = PL(26.6, 27.6, 31.8, 32.8), cycle = P(32.0, 36.6);
        const cam = { x: K([[18.4, -60], [23.6, 0], [37.6, 0]]), y: K([[18.4, 0], [24, 0], [27, 30], [37.6, 30]]), z: K([[18.4, 1.0], [23.6, 1.05], [26.4, 1.7], [37.6, 1.6]]), fx: 1000, fy: 850 };
        const hor = [214, 160, 124], hor2 = [255, 216, 176];
        V.sky(ctx, [[0, [24, 30, 46]], [0.55, [90, 86, 100]], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1480, 720); V.sun(ctx, sx, sy, 22, 0.75); V.rays(ctx, sx, sy, T, 0.3, { n: 16, col: [255, 214, 170], seed: 11 });
        V.camLayer(ctx, cam, 0.2, () => { volc(700, 830, 1100, 380, { blown: 1, crater: 0.1, col: C.mixc(hor, [48, 46, 50], 0.7), colB: [16, 16, 18], rim: hor2, rimA: 0.35, sunX: sx, seed: 29 }); V.haze(ctx, 836, 70, hor, 0.45); });
        V.camLayer(ctx, cam, 1.0, () => { const soilA = cycle; const yG = field(866, C.mixc([100, 96, 92], [70, 60, 50], soilA * 0.5), [30, 28, 28], { seed: 23, rim: hor2, rimA: 0.3 });
          const r = C.rng(31); for (let i = 0; i < 30; i++) { const x = -200 + r() * 2300, y = 872 + Math.pow(r(), 1.5) * 160, L = 60 + r() * 140; if (Math.abs(x - 1000) < 160 && y < 900) continue; log(x, y, L * (0.6 + (y - 860) / 300), 0.05 + r() * 0.08, "#1a1716"); }
          // parche de suelo oscuro que deja el lupino
          if (cycle > 0.01) { ctx.save(); const g = ctx.createRadialGradient(1000, 868, 0, 1000, 868, 120 * cycle); g.addColorStop(0, `rgba(30,22,14,${0.9 * cycle})`); g.addColorStop(1, "rgba(30,22,14,0)"); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(1000, 868, 130 * cycle, 16 * cycle, 0, 0, 6.283); ctx.fill(); ctx.restore(); }
          // raíces y nitrógeno
          if (nit > 0.01) { for (let i = 0; i < 5; i++) glowLine(curve(1000, 866, 1000 + (i - 2) * 22, 878 + 4 * hsh(i), 0, 10), 0.8, [180, 220, 255], 0.7 * nit, nit);
            for (let i = 0; i < 16; i++) { const q = ((T * 0.4 + i / 16) % 1), x = 1000 + (hsh(i) - 0.5) * 220 * (1 - q), y = 600 + q * 262; node(x, y, 1.6, [170, 210, 255], 0.8 * nit * Math.sin(q * 3.14)); } }
          // el lupino: aparece, crece; luego se marchita (32–35) y nacen otras plantas
          const wilt = P(32.2, 34.6);
          lupine(1000, 866, 1.3, P(20.0, 23.0), 1 - wilt * 0.85, C.mixc([150, 110, 230], [80, 70, 70], wilt));
          for (let i = 0; i < 14; i++) { const x = 1000 + (hsh(i + 50) - 0.5) * 260, g = C.clamp((cycle - 0.3 - hsh(i) * 0.4) * 2.5); if (i % 3 === 0) lupine(x, 868 + hsh(i) * 4, 0.55 + 0.2 * hsh(i + 2), g, 1); else sprout(x, 868 + hsh(i) * 4, 1.4, g, "#3a6a28"); }
          // el científico: llega caminando y se agacha a mirar
          const x0 = 1500, wx = x0 - find * 330; fig(wx, 866, 300, { flip: true, walk: find < 1 ? (x0 - wx) / (300 / 180 * 22.3) : null, hunch: 0.9 * P(23.2, 24.4), coat: "jacket", build: 1.1, bag: true, fill: "#060506", rim: hor2, rimA: 0.6, light: -1, glow: 0.2, seed: 9.1 }); });
        label("UN AÑO DESPUÉS", 960, 360, 26, [236, 230, 222], PL(19.4, 20.2, 22.8, 23.6));
        label("NITRÓGENO DEL AIRE", 960, 360, 24, [190, 220, 255], PL(27.4, 28.2, 31.2, 31.8));
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 63 });
        V.grade(ctx, { warm: 0.4, sun: [sx, sy], floorA: 0.5, cool: 0.2 });
        dip(1 - P(18.4, 19.0)); dip(P(37.0, 37.6));
      } else {
        // tú en la llanura gris: una flor de luz a tus pies; aparecen otros detrás; el jardín se extiende
        const bloom = P(38.6, 41.0), spread = P(49.4, 54.6), others = P(40.8, 44.0);
        const cam = { x: K([[37.6, 30], [56, -30]]), y: 0, z: K([[37.6, 1.15], [48, 1.02], [56, 1.0]]), fx: 960, fy: 866 };
        const hor = C.mixc([180, 150, 130], [246, 168, 110], spread), hor2 = C.mixc([230, 210, 190], [255, 218, 170], spread);
        V.sky(ctx, [[0, [16, 20, 34]], [0.55, [70, 66, 84]], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1440, C.lerp(860, 720, spread)); V.sun(ctx, sx, sy, 22, 0.4 + 0.5 * spread); V.rays(ctx, sx, sy, T, 0.35 * spread, { n: 18, col: [255, 214, 160], seed: 13 });
        V.camLayer(ctx, cam, 0.3, () => { V.range(ctx, { base: 846, amp: 60, freq: 0.003, seed: 35, col: C.mixc(hor, [40, 38, 44], 0.7), colB: [14, 14, 16], rim: hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, 846, 60, hor, 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, C.mixc([96, 92, 88], [40, 46, 30], spread * 0.8), [20, 20, 18], { seed: 25, rim: hor2, rimA: 0.35 });
          for (let i = 0; i < 70; i++) { const x = 940 + (hsh(i + 70) - 0.5) * 2200, d = Math.abs(x - 940) / 1100, g = C.clamp((spread - d) * 3); if (g <= 0.01) continue; if (i % 3 === 0) lupine(x, yG(x) + 4, 0.5 + 0.3 * hsh(i), g, 1); else sprout(x, yG(x) + 3, 1.6 + hsh(i), g, "#3a6a28"); }
          lupine(1040, 868, 1.0, bloom, 1, [190, 150, 255]); if (bloom > 0.3) C.glow(ctx, 1040, 820, 90, [200, 170, 255], 0.3 * bloom);
          // otros (familia, trabajo, barrio), detrás
          [[640, 230, "long", "long", 0.95], [1300, 240, "short", "jacket", 1.1], [1420, 180, "short", "jacket", 0.9]].forEach(([x, h, hs, co, bd], i) => { const a = C.clamp(others * 3 - i); if (a <= 0.01) return;
            fig(x, 862, h, { flip: x > 960, hair: hs, coat: co, build: bd, fill: C.rgba(C.mixc(hor, [8, 8, 10], 0.85), 1), rim: hor2, rimA: 0.4 * a, light: 1, seed: 11 + i }); });
          fig(900, 866, 310, { look: 0.1, hunch: 0.3 * (1 - bloom) , coat: "jacket", build: 1.1, fill: "#040305", rim: hor2, rimA: 0.7, light: 1, glow: 0.3, seed: 9.9 }); });
        label("EN TU FAMILIA · EN TU TRABAJO · EN TU BARRIO", 960, 360, 20, [255, 226, 190], PL(40.8, 41.6, 44.4, 45.0));
        V.motes(ctx, T, { n: 60, alpha: 0.45, cam: cam, seed: 65 });
        V.grade(ctx, { warm: 0.5 * spread, sun: [sx, sy], floorA: 0.55, cool: 0.2 });
        dip(1 - P(37.6, 38.3));
      }
"""

# ---------------------------------------------------------------- CH5 lo que no se ve: el Mauna Kea; 4,205 m sobre el mar, ~10,200 desde su base; capa por capa; tu cima
ST5 = """
      // corte: fondo del océano en y=860; nivel del mar en y=531 (6,000 m bajo el agua de 10,211 m en 560 px)
      const shot = T < 28.6 ? 0 : 1;
      const SEA = 531, FLOOR = 860, TOPY = 300;
      if (shot === 0) {
        const rev = P(11.4, 16.2), layers = P(22.0, 27.6);
        const cam = { x: K([[-1, 60], [11, 40], [16.2, 0], [28.6, 0]]), y: K([[-1, -150], [11.2, -150], [16.2, 0], [28.6, 0]]), z: K([[-1, 2.0], [11.2, 1.9], [16.2, 1.0], [22, 1.0], [28.6, 1.05]]), fx: 960, fy: 540 };
        const hor = [246, 160, 106], hor2 = [255, 214, 164];
        V.camLayer(ctx, cam, 1.0, () => {
          V.sky(ctx, [[0, [14, 18, 36]], [0.55, [70, 64, 90]], [0.85, hor], [1, hor2]], -400, SEA);
          V.sun(ctx, 1500, SEA - 40, 20, 0.85);
          // agua (corte)
          ctx.save(); const g = ctx.createLinearGradient(0, SEA, 0, FLOOR); g.addColorStop(0, "rgba(20,40,64,1)"); g.addColorStop(1, "rgba(2,6,14,1)"); ctx.fillStyle = g; ctx.fillRect(-1200, SEA, W + 2400, FLOOR - SEA + 600); ctx.restore();
          // reflejo en la superficie
          ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 60; i++) { const x = -400 + hsh(i) * 2700, L = 20 + 60 * hsh(i + 1), a = 0.25 * (0.4 + 0.6 * Math.max(0, Math.sin(T * 1.2 + i))); ctx.strokeStyle = C.rgba([255, 200, 150], a); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(x, SEA + 3 + hsh(i + 2) * 6); ctx.lineTo(x + L, SEA + 3 + hsh(i + 2) * 6); ctx.stroke(); } ctx.restore();
          // el Everest de referencia (contorno)
          // el volcán escudo: de 860 a 300
          const yv = volc(820, FLOOR, 1400, FLOOR - TOPY, { kind: "shield", col: [26, 22, 26], colB: [10, 10, 14], rim: hor2, rimA: 0.5, sunX: 1500, seed: 33 });
          // capas de lava que se van construyendo desde el fondo (22–27.6)
          if (layers > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 14; i++) { const q = i / 14, y = FLOOR - 10 - q * (FLOOR - TOPY - 20); const a = C.clamp(layers * 15 - i) * (1 - P(28, 28.6)); if (a <= 0.01) continue;
            const half = 700 * Math.sqrt(1 - Math.pow((FLOOR - y) / (FLOOR - TOPY), 1 / 0.9)) ; ctx.strokeStyle = C.rgba(LAVA, 0.45 * a); ctx.lineWidth = 2; ctx.beginPath(); for (let x = 820 - half + 10; x <= 820 + half - 10; x += 10) { const yy = y + 4 * Math.sin(x * 0.02 + i); x === 820 - half + 10 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); } ctx.stroke(); } ctx.restore(); }
          const ev = PL(16.6, 17.6, 27.0, 28.0); if (ev > 0.01) { const eh = 560 * 8849 / 10211, pts = [[1150, FLOOR], [1240, FLOOR - eh * 0.55], [1270, FLOOR - eh * 0.8], [1300, FLOOR - eh], [1350, FLOOR - eh * 0.7], [1400, FLOOR - eh * 0.45], [1460, FLOOR]]; glowLine(pts, 1.4, [220, 230, 255], 0.85 * ev, 1);
            label("EVEREST · 8.849 M", 1300, FLOOR - eh - 26, 14, [220, 230, 255], ev); }
          // observatorios en la cima
          [[760, 0.9], [810, 1.0], [880, 0.8]].forEach(([x, s]) => dome(x, yv(x) + 2, s, "#0c0c10", hor2, 0.5));
          // regla de altura
          const rl = PL(8.2, 9.0, 27.4, 28.2), rr = PL(15.0, 15.8, 27.4, 28.2); if (rl > 0.01) { glowLine([[560, SEA], [560, TOPY]], 1.4, [255, 220, 180], 0.8 * rl, 1); label("4.205 M", 560, TOPY - 22, 14, [255, 226, 190], rl); }
          if (rr > 0.01) { glowLine([[480, FLOOR], [480, TOPY]], 1.4, [190, 220, 255], 0.8 * rr, rr); label("10.211 M", 480, TOPY - 52, 14, [190, 220, 255], rr); } });
        label("MAUNA KEA · HAWÁI", 960, 240, 28, [255, 226, 190], PL(4.4, 5.2, 10.4, 11.2));
        label("4.205 M SOBRE EL MAR", 960, 290, 22, [255, 226, 190], PL(8.4, 9.2, 10.6, 11.2));
        label("MÁS DE LA MITAD, BAJO EL AGUA", 960, 230, 24, [190, 220, 255], PL(19.4, 20.2, 21.8, 22.4));
        label("CAPA POR CAPA", 960, 230, 26, [255, 190, 130], PL(22.6, 23.3, 27.4, 28.0));
        V.grade(ctx, { warm: 0.3, sun: [1500, 500], floorA: 0.35, cool: 0.2 });
      } else {
        // tu cima: la gente ve al que está arriba; debajo, en el agua, brillan las capas: noches, intentos, años
        const words = P(32.6, 36.8);
        const cam = { x: 0, y: K([[28.6, -200], [31, -200], [35, -60], [45.7, -60]]), z: K([[28.6, 1.7], [31, 1.6], [35, 1.0], [45.7, 1.04]]), fx: 960, fy: 540 };
        const hor = [246, 160, 106], hor2 = [255, 214, 164];
        V.camLayer(ctx, cam, 1.0, () => {
          V.sky(ctx, [[0, [14, 18, 36]], [0.55, [70, 64, 90]], [0.85, hor], [1, hor2]], -400, SEA);
          V.sun(ctx, 1480, SEA - 50, 20, 0.85); V.rays(ctx, 1480, SEA - 50, T, 0.3, { n: 16, col: [255, 214, 170], seed: 15 });
          ctx.save(); const g = ctx.createLinearGradient(0, SEA, 0, FLOOR); g.addColorStop(0, "rgba(20,40,64,1)"); g.addColorStop(1, "rgba(2,6,14,1)"); ctx.fillStyle = g; ctx.fillRect(-1200, SEA, W + 2400, FLOOR - SEA + 600); ctx.restore();
          const yv = volc(960, FLOOR, 1400, FLOOR - TOPY - 120, { kind: "shield", col: [26, 22, 26], colB: [10, 10, 14], rim: hor2, rimA: 0.5, sunX: 1480, seed: 35 });
          // capas que brillan bajo el agua
          ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 12; i++) { const q = i / 12, y = FLOOR - 14 - q * (FLOOR - SEA - 30), half = 640 * Math.sqrt(Math.max(0, 1 - Math.pow((FLOOR - y) / (FLOOR - TOPY - 120), 1 / 0.9)));
            const a = (0.25 + 0.35 * Math.max(0, Math.sin(T * 0.8 + i))) * P(31, 34); ctx.strokeStyle = C.rgba(LAVA, 0.35 * a); ctx.lineWidth = 2; ctx.beginPath(); for (let x = 960 - half + 10; x <= 960 + half - 10; x += 10) { const yy = y + 3 * Math.sin(x * 0.02 + i); x === 960 - half + 10 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); } ctx.stroke(); } ctx.restore();
          [["NOCHES", 960, 760, 32.8], ["INTENTOS", 800, 700, 34.2], ["AÑOS QUE NADIE APLAUDIÓ", 1010, 640, 35.4]].forEach(([w, x, y, t0]) => label(w, x, y, 18, [255, 200, 150], P(t0, t0 + 0.8) * (0.8 + 0.2 * Math.sin(T * 2))));
          // tú en la cima
          const ty = yv(960); fig(960, ty + 2, 165, { look: 0.2, coat: "jacket", build: 1.1, fill: "#040305", rim: hor2, rimA: 0.75, light: 1, glow: 0.35, seed: 12.1 });
          // los de la orilla miran hacia arriba (sobre el agua, en barcas lejanas)
          for (let i = 0; i < 3; i++) { const x = 360 + i * 70; ctx.save(); ctx.fillStyle = "#06070c"; ctx.beginPath(); ctx.ellipse(x, SEA + 2, 26, 5, 0, 0, 3.1416); ctx.fill(); ctx.restore(); fig(x, SEA, 40, { look: 0.8, fill: "#06070c", rim: hor2, rimA: 0.4, light: 1, seed: 20 + i }); }
          for (let i = 0; i < 3; i++) { const x = 1480 + i * 70; ctx.save(); ctx.fillStyle = "#06070c"; ctx.beginPath(); ctx.ellipse(x, SEA + 2, 26, 5, 0, 0, 3.1416); ctx.fill(); ctx.restore(); fig(x, SEA, 40, { flip: true, look: 0.8, fill: "#06070c", rim: hor2, rimA: 0.4, light: -1, seed: 30 + i }); } });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 67 });
        V.grade(ctx, { warm: 0.35, sun: [1480, 480], floorA: 0.35, cool: 0.2 });
        dip(1 - P(28.6, 29.3));
      }
"""

# ---------------------------------------------------------------- CH6 cierre: la lava se enfría, roca, tierra, brote; las cinco ideas; erupción o cenizas; la tierra vuelve a florecer
ST6 = """
      const shot = T < 16.4 ? 0 : (T < 31.6 ? 1 : 2);
      if (shot === 0) {
        // macro: la colada se enfría (lava → roca → tierra) y brota algo al amanecer
        const rock = P(2.6, 5.0), earth = P(5.6, 7.4), grow = P(8.6, 14.0), dawn = P(0, 16.4);
        const cam = { x: K([[-1, -30], [16.4, 30]]), y: K([[-1, 0], [16.4, -30]]), z: K([[-1, 1.0], [16.4, 1.18]]), fx: 960, fy: 820 };
        const hor = C.mixc([150, 70, 60], [250, 170, 110], dawn), hor2 = C.mixc([220, 120, 90], [255, 220, 170], dawn);
        V.sky(ctx, [[0, C.mixc([6, 6, 14], [20, 28, 52], dawn)], [0.55, C.mixc([34, 22, 34], [90, 80, 110], dawn)], [0.82, hor], [1, hor2]], 0, 800);
        const [sx, sy] = V.proj(cam, 0.05, 1460, C.lerp(830, 640, dawn)); V.sun(ctx, sx, sy, 24, dawn); V.rays(ctx, sx, sy, T, 0.4 * dawn, { n: 22, col: [255, 214, 160], seed: 17 });
        V.camLayer(ctx, cam, 0.2, () => { volc(560, 800, 900, 320, { col: C.mixc(hor, [28, 24, 28], 0.75), colB: [12, 10, 12], rim: hor2, rimA: 0.3, glow: 0.5 * (1 - rock), sunX: sx, seed: 37 }); plume(560, 486, 200, 0.4 * (1 - earth), { n: 14, wind: 0.4, r0: 10, r1: 70, speed: 0.05 }); V.haze(ctx, 804, 60, hor, 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { const top = C.mixc(C.mixc([60, 20, 10], [24, 22, 26], rock), [44, 30, 20], earth);
          const yG = field(820, top, [6, 5, 5], { seed: 29, rim: C.mixc(LAVA, hor2, rock), rimA: 0.5, amp: 10 });
          // grietas de lava que se apagan
          ctx.save(); ctx.globalCompositeOperation = "lighter"; const r = C.rng(37); for (let i = 0; i < 40; i++) { const x = -200 + r() * 2300, y = 828 + Math.pow(r(), 1.3) * 56, L = 30 + r() * 80; glowLine([[x, y], [x + L * 0.4, y + 6 * (r() - 0.5)], [x + L, y + 4 * (r() - 0.5)]], 1.6 + (y - 820) / 80, C.mixc(LAVA2, LAVA, rock), (1 - rock) * 0.85, 1); } ctx.restore();
          // pequeñas plantas por todos lados y el brote central
          for (let i = 0; i < 26; i++) { const x = 300 + hsh(i + 90) * 1400, g = C.clamp(grow * 1.6 - hsh(i) * 0.6); sprout(x, yG(x) + 2 + hsh(i + 3) * 30, 1.2 + hsh(i), g, "#3a6a28"); }
          sprout(980, yG(980) + 2, 4.0, grow, "#4a7a30"); if (grow > 0.3) C.glow(ctx, 980, yG(980) - 50, 90, [220, 255, 180], 0.2 * grow); });
        V.motes(ctx, T, { n: 60, alpha: 0.4 * dawn, cam: cam, seed: 71 });
        V.grade(ctx, { warm: 0.6, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dip(P(15.8, 16.4));
      } else if (shot === 1) {
        // las cinco ideas sobre el valle verde al pie del volcán dormido
        const cam = { x: K([[16.4, -40], [31.6, 40]]), y: 0, z: K([[16.4, 1.0], [31.6, 1.06]]), fx: 960, fy: 866 };
        const hor = [250, 170, 110], hor2 = [255, 222, 176];
        V.sky(ctx, [[0, [20, 30, 56]], [0.55, [96, 88, 116]], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1460, 640); V.sun(ctx, sx, sy, 26, 1); V.rays(ctx, sx, sy, T, 0.45, { n: 24, col: [255, 214, 160], seed: 19 });
        V.camLayer(ctx, cam, 0.2, () => { volc(900, 846, 1300, 420, { col: C.mixc(hor, [26, 34, 30], 0.75), colB: [10, 14, 12], rim: hor2, rimA: 0.4, sunX: sx, trees: 220, treeCol: [16, 28, 18], seed: 39 }); V.haze(ctx, 846, 80, hor, 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [26, 30, 18], [6, 7, 4], { seed: 31, rim: hor2, rimA: 0.4, rows: 0.3 });
          for (let i = 0; i < 40; i++) { const x = -200 + i * 60 + hsh(i) * 20; if (x > 460 && x < 1460) continue; corn(x, yG(x) + 10, 140 + hsh(i + 5) * 40, "#0a0c08", 1, hor2, 0.3); } });
        const L5 = [["LO QUE CALLAS SE ACUMULA", 16.8], ["LAS MONTAÑAS EMPIEZAN CON UNA GRIETA", 18.8], ["LAS CENIZAS SE VUELVEN TIERRA FÉRTIL", 21.8], ["ALGUIEN TIENE QUE SER LA PRIMERA FLOR", 25.2], ["LO MÁS ALTO SE CONSTRUYE DONDE NADIE MIRA", 28.0]];
        L5.forEach(([w, t0], i) => label(w, 960, 380 + i * 64, 24, [255, 230, 200], PL(t0, t0 + 0.7, 30.6, 31.4)));
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 73 });
        V.grade(ctx, { warm: 0.6, sun: [sx, sy], floorA: 0.55, cool: 0.15 });
        dip(1 - P(16.4, 17.0)); dip(P(31.0, 31.6));
      } else {
        // tú: erupción detrás (32–34); cenizas (35–37); las dos cosas pasan; amanece y todo florece; caminas
        const er = PL(32.0, 32.8, 34.4, 35.4), ash = PL(34.8, 35.6, 39.4, 41.0), bloom = P(39.8, 45.0), walk = P(44.0, 52.0);
        const cam = { x: K([[31.6, 0], [52.6, 40]]), y: 0, z: K([[31.6, 1.1], [44, 1.0], [52.6, 1.06]]), fx: 960, fy: 866 };
        const hor = C.mixc(C.mixc([150, 70, 60], [140, 132, 130], ash), [250, 170, 110], bloom), hor2 = C.mixc(C.mixc([255, 150, 90], [200, 196, 190], ash), [255, 222, 176], bloom);
        V.sky(ctx, [[0, C.mixc([10, 8, 16], [20, 30, 56], bloom)], [0.55, C.mixc([50, 30, 40], [96, 88, 116], bloom)], [0.82, hor], [1, hor2]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1460, C.lerp(880, 660, bloom)); V.sun(ctx, sx, sy, 26, bloom); V.rays(ctx, sx, sy, T, 0.5 * bloom, { n: 24, col: [255, 214, 160], seed: 21 });
        V.camLayer(ctx, cam, 0.2, () => { volc(560, 846, 900, 380, { col: C.mixc(hor, C.mixc([26, 22, 26], [26, 34, 30], bloom), 0.75), colB: [10, 10, 12], rim: hor2, rimA: 0.35, glow: er, sunX: sx, trees: Math.round(200 * bloom), treeCol: [16, 28, 18], seed: 41 });
          plume(560, 470, 460, er, { n: 30, wind: 0.5, r0: 30, r1: 260, lit: 1, speed: 0.12 }); V.haze(ctx, 846, 70, hor, 0.4); });
        fall(80, 0.5 * er, 75, [255, 150, 80], 1.2, true);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, C.mixc(C.mixc([30, 18, 14], [120, 116, 112], ash), [30, 36, 20], bloom), [6, 6, 5], { seed: 33, rim: hor2, rimA: 0.45 });
          for (let i = 0; i < 80; i++) { const x = -200 + hsh(i + 120) * 2400, d = Math.abs(x - 960) / 1300, g = C.clamp((bloom - d * 0.8) * 2.5); if (g <= 0.01) continue; if (i % 4 === 0) lupine(x, yG(x) + 4 + hsh(i) * 20, 0.5 + 0.3 * hsh(i), g, 1); else sprout(x, yG(x) + 3 + hsh(i) * 20, 1.6 + hsh(i), g, "#3a6a28"); }
          const x0 = 880, x = x0 + walk * 220; V.longShadow(ctx, x, 866, 280, 0.5 * bloom, -1);
          fig(x, 866, 310, { walk: walk > 0.001 && walk < 0.999 ? (x - x0) / (310 / 180 * 22.3) : null, hunch: 0.5 * ash, look: 0.2 * bloom, coat: "jacket", build: 1.1, fill: "#040305", rim: hor2, rimA: 0.75, light: 1, glow: 0.3, seed: 13.3 }); });
        fall(200, 0.5 * ash, 77, [200, 196, 190], 0.4);
        V.motes(ctx, T, { n: 80, alpha: 0.5 * bloom, cam: cam, seed: 79 });
        V.grade(ctx, { warm: 0.3 + 0.4 * bloom, sun: [sx, sy], floorA: 0.55, cool: 0.18 });
        dip(1 - P(31.6, 32.2));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Lo que los volcanes<br>te enseñan", 1.0, 9.6, "font-size:96px", "kick", "QUIET MIND")],
    1: [("I · La presión", 0.0, 7.0, "font-size:84px", None, None),
        ("Lo que no dejas salir poco a poco,<br>un día sale de golpe.", 50.4, None, "font-size:78px; color:#fff0d8", None, None)],
    2: [("II · La grieta", 0.0, 7.0, "font-size:84px", None, None),
        ("No desprecies tus comienzos pequeños.<br>Así empiezan las montañas.", 51.4, None, "font-size:74px; color:#fff0d8", None, None)],
    3: [("III · La ceniza", 0.0, 7.0, "font-size:84px", None, None),
        ("Tus cenizas también pueden<br>volverse tierra fértil.", 44.7, None, "font-size:86px; color:#fff0d8", None, None)],
    4: [("IV · La primera flor", 0.0, 7.0, "font-size:84px", None, None),
        ("No necesitas un jardín para florecer.<br>A veces tú eres el que empieza el jardín.", 49.3, None, "font-size:66px; color:#fff0d8", None, None)],
    5: [("V · Lo que no se ve", 0.0, 3.6, "font-size:84px", None, None),
        ("Lo más alto de ti se construyó<br>donde nadie estaba mirando.", 40.1, None, "font-size:80px; color:#fff0d8", None, None)],
    6: [("No eres lo que se quemó.", 44.0, 45.7, "font-size:92px; color:#fff1de", None, None),
        ("Eres lo que vuelve<br>a crecer.", 45.8, None, "font-size:96px; color:#fff1de", "kick", "QUIET MIND")],
}
END_T = 50.6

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

_fix = {}
CUES = [(a, b, _fix.get(t, t)) for a, b, t in _T['cues']]
