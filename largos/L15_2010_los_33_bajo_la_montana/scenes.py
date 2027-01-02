# L15 · "2010: los 33 bajo la montaña" · plantilla P4 (la historia real) · estética v2, 30 fps
# Mundo: reconstrucción en silueta del derrumbe de la mina San José (Atacama, Chile, 5 ago – 13 oct 2010):
# desierto de noche y al amanecer, corte transversal de la montaña (el refugio a ~700 m como una cámara de luz cálida),
# el interior del refugio iluminado sólo por lámparas de casco, la sonda, la nota roja y la cápsula Fénix.
# Fechas y profundidad en pantalla. Personajes y objetos clave dentro de x 460–1460, y 300–880.
# Fuentes: ver fuentes.md (History.com; AP vía NBC News; Cooperativa; Radio U. de Chile; Chile Travel).
import json as _json
_T = _json.load(open('/home/claude/vL15/timing.json'))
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
      const WARM = [255, 196, 120], LAMP = [255, 214, 150];
      // ---- trazos de luz
      const curve = (x0, y0, x1, y1, bend, n) => { const pts = [], mx = (x0 + x1) / 2 + bend, my = (y0 + y1) / 2; n = n || 40;
        for (let i = 0; i <= n; i++) { const q = i / n, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; pts.push([a * x0 + b * mx + c * x1, a * y0 + b * my + c * y1]); } return pts; };
      const glowLine = (pts, w, col, a, upto, dash) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round"; if (dash) ctx.setLineDash(dash);
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); return pts[Math.min(m, pts.length) - 1]; };
      const node = (x, y, r, col, a) => { if (a <= 0.01) return; C.glow(ctx, x, y, r * 6, col, 0.45 * a); C.glow(ctx, x, y, r * 2.2, col, 0.7 * a);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(C.mixc(col, [255, 250, 240], 0.7), 0.95 * a); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); ctx.restore(); };
      const label = (txt, x, y, size, col, a, garamond) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; if (!garamond) ctx.letterSpacing = "0.22em"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      const dateTag = (txt, a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); label(txt, 960, 252, 26, [236, 222, 204], 0.85 * a); ctx.restore(); };
      const tag = (txt, y, size, col, a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); label(txt, 960, y, size, col, a); ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
      const shake = (a) => a > 0.01 ? [Math.sin(T * 41) * 7 * a + Math.sin(T * 67) * 4 * a, Math.cos(T * 37) * 5 * a] : [0, 0];
      // ---- cielo del desierto: noche (0) → amanecer (1)
      const desertSky = (dawn, yH) => { const hor = C.mixc([60, 52, 70], [246, 150, 88], dawn), hor2 = C.mixc([90, 76, 90], [255, 212, 156], dawn);
        V.sky(ctx, [[0, C.mixc([3, 4, 12], [18, 22, 46], dawn)], [0.5, C.mixc([12, 14, 30], [70, 58, 88], dawn)], [0.82, hor], [1, hor2]], 0, yH);
        D.stars(ctx, T, 0.95 * (1 - dawn), 7, 320, yH - 60, 0.0015); return [hor, hor2]; };
      // ---- castillete (torre de la mina) y caseta. (x, y) = base
      const headframe = (x, y, s, fill, rim, rimA, lamp) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.strokeStyle = fill; ctx.fillStyle = fill; ctx.lineCap = "round";
        const legs = [[-46, 0, -16, -190], [46, 0, 16, -190]]; ctx.lineWidth = 7; legs.forEach(([a, b, c, d]) => { ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(c, d); ctx.stroke(); });
        ctx.lineWidth = 3; for (let k = 0; k < 5; k++) { const y0 = -k * 38, y1 = -(k + 1) * 38, w0 = 46 - k * 6, w1 = 46 - (k + 1) * 6; ctx.beginPath(); ctx.moveTo(-w0, y0); ctx.lineTo(w1, y1); ctx.moveTo(w0, y0); ctx.lineTo(-w1, y1); ctx.moveTo(-w1, y1); ctx.lineTo(w1, y1); ctx.stroke(); }
        ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-10, -186); ctx.lineTo(-120, 0); ctx.stroke();
        ctx.beginPath(); ctx.arc(0, -196, 18, 0, 6.283); ctx.lineWidth = 4; ctx.stroke(); ctx.fillRect(-26, -206, 52, 8);
        ctx.fillRect(70, -60, 120, 60); ctx.beginPath(); ctx.moveTo(62, -60); ctx.lineTo(130, -84); ctx.lineTo(198, -60); ctx.closePath(); ctx.fill();
        if (rimA > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(48, 0); ctx.lineTo(18, -190); ctx.moveTo(130, -84); ctx.lineTo(198, -60); ctx.stroke(); }
        ctx.restore(); if (lamp > 0.01) { node(x, y - 214 * s, 2.6 * s, [255, 120, 90], lamp * (0.6 + 0.4 * Math.sin(T * 3))); node(x + 150 * s, y - 34 * s, 2.4 * s, [255, 190, 110], lamp); } };
      // ---- torre de perforación sobre camión. (x, y) = suelo. mast: altura relativa. lights 0..1
      const rig = (x, y, s, fill, rim, rimA, lights, spin) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = fill; ctx.strokeStyle = fill; ctx.lineCap = "round";
        ctx.beginPath(); ctx.roundRect(-150, -58, 300, 40, 6); ctx.fill(); ctx.fillRect(-150, -96, 70, 40); ctx.fillRect(-140, -112, 50, 18);
        for (const wx of [-120, -60, 60, 120]) { ctx.beginPath(); ctx.arc(wx, -14, 15, 0, 6.283); ctx.fill(); }
        ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-20, -58); ctx.lineTo(-6, -330); ctx.moveTo(30, -58); ctx.lineTo(16, -330); ctx.stroke();
        ctx.lineWidth = 2.4; for (let k = 0; k < 7; k++) { const y0 = -58 - k * 39, y1 = y0 - 39, a0 = -20 + k * 2, b0 = 30 - k * 2; ctx.beginPath(); ctx.moveTo(a0, y0); ctx.lineTo(b0 - 2, y1); ctx.moveTo(b0, y0); ctx.lineTo(a0 + 2, y1); ctx.stroke(); }
        ctx.fillRect(-16, -342, 40, 14);
        ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(5, -60); ctx.lineTo(5, 0); ctx.stroke();
        ctx.lineWidth = 3; const sp = spin || 0; ctx.beginPath(); ctx.moveTo(5 - 18 * Math.cos(sp), -36); ctx.lineTo(5 + 18 * Math.cos(sp), -36); ctx.stroke();
        if (rimA > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(32, -58); ctx.lineTo(18, -330); ctx.moveTo(-150, -58); ctx.lineTo(150, -58); ctx.stroke(); }
        ctx.restore();
        if (lights > 0.01) { node(x + 4 * s, y - 344 * s, 3 * s, [255, 110, 80], lights * (0.55 + 0.45 * Math.sin(T * 2.6))); node(x - 120 * s, y - 108 * s, 3.4 * s, LAMP, lights); node(x + 100 * s, y - 64 * s, 3.4 * s, LAMP, lights);
          C.glow(ctx, x + 5 * s, y - 20 * s, 160 * s, [255, 190, 120], 0.25 * lights); } };
      // ---- tienda de campaña con luz por dentro
      const tent = (x, y, s, glow, fill) => { if (glow > 0.01) C.glow(ctx, x, y - 30 * s, 110 * s, [255, 170, 90], 0.45 * glow);
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = fill || "#05070c"; ctx.beginPath(); ctx.moveTo(-52, 2); ctx.lineTo(-8, -58); ctx.lineTo(4, -60); ctx.lineTo(50, 2); ctx.closePath(); ctx.fill();
        if (glow > 0.01) { ctx.fillStyle = C.rgba([255, 176, 96], 0.55 * glow); ctx.beginPath(); ctx.moveTo(-10, 2); ctx.lineTo(-2, -36); ctx.lineTo(6, 2); ctx.closePath(); ctx.fill(); } ctx.restore(); };
      // ---- minero: figura + casco + lámpara (haz cónico hacia donde mira). dir: +1 derecha, -1 izquierda
      const fig = (x, y, h, o) => { if (o.alpha != null) { if (o.alpha <= 0.01) return; ctx.save(); ctx.globalAlpha *= o.alpha; V.figure(ctx, x, y, h, o); ctx.restore(); } else V.figure(ctx, x, y, h, o); };
      const miner = (x, y, h, o) => { o = o || {}; if (o.alpha != null && o.alpha <= 0.01) return; ctx.save(); if (o.alpha != null) ctx.globalAlpha *= o.alpha; const r = minerI(x, y, h, o); ctx.restore(); return r; };
      const minerI = (x, y, h, o) => { const dir = o.flip ? -1 : 1, la = o.lamp ?? 1, hun = o.hunch || 0, lk = o.look || 0;
        V.figure(ctx, x, y, h, Object.assign({ t: T, coat: "jacket", build: 1.12, fill: o.fill || "#030305", rim: o.rim || [255, 190, 130], rimA: o.rimA ?? 0.55, light: o.light ?? dir, glow: o.glow ?? 0.1 }, o));
        const hx = x + dir * h * (0.035 + hun * 0.09), hy = y - h * (0.955 - hun * 0.05);
        ctx.save(); ctx.fillStyle = o.fill || "#030305"; ctx.beginPath(); ctx.ellipse(hx, hy, h * 0.068, h * 0.045, 0, Math.PI, 0); ctx.fill(); ctx.fillRect(hx - h * 0.085, hy - 1, h * 0.17, h * 0.012 + 1.5); ctx.restore();
        const lx = hx + dir * h * 0.06, ly = hy - h * 0.012;
        if (la > 0.01) { const ang = (dir > 0 ? 0 : Math.PI) + dir * (0.32 + hun * 0.5 - lk * 0.9), L = h * (o.beam ?? 1.7);
          ctx.save(); ctx.beginPath(); ctx.rect(-2000, -2000, 6000, y - 4 + 2000); ctx.clip(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createRadialGradient(lx, ly, 0, lx, ly, L); g.addColorStop(0, C.rgba(LAMP, 0.32 * la)); g.addColorStop(1, C.rgba(LAMP, 0));
          ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(lx, ly); ctx.arc(lx, ly, L, ang - 0.28, ang + 0.28); ctx.closePath(); ctx.fill(); ctx.restore();
          node(lx, ly, Math.max(1.6, h * 0.011), LAMP, la); } return [lx, ly]; };
      // ---- interior del refugio: roca, techo irregular, piso. warm: luz de lámparas. Devuelve yFloor(x)
      const refugeRoom = (cam, warm, o) => { o = o || {}; const rock = [26, 20, 18], rockL = C.mixc(rock, [120, 84, 60], 0.35 * warm);
        V.camLayer(ctx, cam, 0.5, () => { ctx.fillStyle = C.rgba(C.mixc([10, 8, 9], [30, 22, 18], warm), 1); ctx.fillRect(-600, -400, W + 1200, H + 800);
          const r = C.rng(o.seed || 5); ctx.lineCap = "round";
          for (let i = 0; i < 46; i++) { const x = -300 + r() * (W + 600), y = 160 + r() * 700, L = 60 + r() * 260, a = r() * 0.6 - 0.3; ctx.strokeStyle = C.rgba(C.mixc([6, 5, 6], rockL, 0.4 + 0.4 * r()), 0.6); ctx.lineWidth = 1 + r() * 2.5;
            ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(a) * L * 0.5, y + Math.sin(a) * L * 0.5 + (r() - 0.5) * 14); ctx.lineTo(x + Math.cos(a) * L, y + Math.sin(a) * L); ctx.stroke(); }
          for (const [gx, gy, gr] of (o.glows || [[960, 620, 560]])) C.glow(ctx, gx, gy, gr, [210, 140, 80], 0.22 * warm); });
        V.camLayer(ctx, cam, 0.85, () => { ctx.save(); ctx.beginPath(); ctx.moveTo(-600, -400); ctx.lineTo(W + 600, -400);
          for (let x = W + 600; x >= -600; x -= 10) ctx.lineTo(x, (o.ceil ?? 250) + 70 * V.fbm(x * 0.004, 11, 4) + 18 * V.fbm(x * 0.03, 13, 2) + 120 * Math.pow(Math.abs(x - 960) / 1300, 2));
          ctx.closePath(); ctx.fillStyle = "#060405"; ctx.fill(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([200, 140, 90], 0.22 * warm); ctx.lineWidth = 2; ctx.stroke(); ctx.restore();
          for (const sd of [-1, 1]) { ctx.fillStyle = "#060405"; ctx.beginPath(); const xb = sd < 0 ? -600 : W + 600; ctx.moveTo(xb, -400);
            for (let y = -400; y <= H + 300; y += 12) ctx.lineTo(960 + sd * (640 + 90 * V.fbm(y * 0.006, sd < 0 ? 41 : 43, 4) + 20 * V.fbm(y * 0.05, 45, 2) - 120 * Math.pow(C.clamp((y - 300) / 600), 2) * 0), y);
            ctx.lineTo(xb, H + 300); ctx.closePath(); ctx.fill(); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([200, 140, 90], 0.15 * warm); ctx.lineWidth = 2; ctx.stroke(); ctx.restore(); } });
        let yF; V.camLayer(ctx, cam, 1.0, () => { yF = V.ground(ctx, { y: 866, amp: 8, seed: 7, col: C.mixc([14, 11, 11], [60, 42, 30], 0.5 * warm), colB: [0, 0, 0], rim: [230, 160, 100], rimA: 0.35 * warm, sunX: 1400 });
          const r = C.rng(19); for (let i = 0; i < 16; i++) { const x = -200 + r() * (W + 400), w = 20 + r() * 60, y = yF(x); ctx.fillStyle = "#070506"; ctx.beginPath(); ctx.ellipse(x, y + 4, w, w * 0.4, 0, Math.PI, 0); ctx.fill(); } });
        return yF; };
      // ---- corte transversal de la montaña. ySurf: superficie; ref: [x, y] del refugio. Devuelve surf(x)
      const section = (cam, hor, hor2, o) => { o = o || {}; const ref = o.ref || [960, 760], rw = o.rw || 150, rh = o.rh || 48;
        let surf; V.camLayer(ctx, cam, 1.0, () => {
          surf = (x) => (o.ySurf ?? 330) - 130 * Math.exp(-Math.pow((x - (o.peak ?? 1000)) / 620, 2)) - 22 * V.fbm(x * 0.004, 31, 4);
          ctx.save(); ctx.beginPath(); ctx.moveTo(-800, H + 800); for (let x = -800; x <= W + 800; x += 8) ctx.lineTo(x, surf(x)); ctx.lineTo(W + 800, H + 800); ctx.closePath();
          const g = ctx.createLinearGradient(0, 200, 0, H + 200); g.addColorStop(0, C.rgba(C.mixc([70, 50, 40], hor, 0.25), 1)); g.addColorStop(0.35, "rgba(36,26,24,1)"); g.addColorStop(1, "rgba(8,6,8,1)"); ctx.fillStyle = g; ctx.fill(); ctx.clip();
          // estratos
          for (let k = 0; k < 9; k++) { ctx.strokeStyle = C.rgba(k % 2 ? [70, 52, 44] : [18, 13, 13], 0.55); ctx.lineWidth = 2 + (k % 3); ctx.beginPath();
            for (let x = -800; x <= W + 800; x += 16) { const y = surf(x) + 70 + k * 90 + 24 * V.fbm(x * 0.002, 40 + k, 3); x === -800 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.stroke(); }
          // derrumbe: zona de roca caída sobre el túnel (diagonal)
          if ((o.fall ?? 1) > 0.01) { const r = C.rng(77); for (let i = 0; i < 40; i++) { const q = r(), x = C.lerp(560, ref[0] - 220, q) + (r() - 0.5) * 70, y = C.lerp(surf(560) + 40, ref[1] - 40, q) + (r() - 0.5) * 50, s2 = 8 + r() * 18;
              ctx.fillStyle = C.rgba([12, 9, 9], 0.9 * (o.fall ?? 1)); ctx.beginPath(); ctx.moveTo(x - s2, y); ctx.lineTo(x - s2 * 0.3, y - s2 * 0.8); ctx.lineTo(x + s2, y - s2 * 0.4); ctx.lineTo(x + s2 * 0.6, y + s2 * 0.5); ctx.closePath(); ctx.fill(); } }
          // el refugio
          C.glow(ctx, ref[0], ref[1], rw * 2.6, [255, 170, 90], 0.35 * (o.lit ?? 1));
          ctx.fillStyle = C.rgba(C.mixc([20, 14, 12], [120, 76, 40], o.lit ?? 1), 1); ctx.beginPath(); ctx.moveTo(ref[0] - rw, ref[1] + rh * 0.5);
          for (let i = 0; i <= 24; i++) { const a = Math.PI + i / 24 * Math.PI; ctx.lineTo(ref[0] + Math.cos(a) * rw * (1 + 0.06 * V.fbm(i, 3, 2)), ref[1] + rh * 0.5 + Math.sin(a) * rh * 1.3); } ctx.lineTo(ref[0] + rw, ref[1] + rh * 0.5); ctx.closePath(); ctx.fill();
          ctx.restore();
          if ((o.dots ?? 0) > 0.01) for (let i = 0; i < 33; i++) node(ref[0] - rw * 0.8 + (i % 11) * rw * 0.16, ref[1] + rh * 0.35 - Math.floor(i / 11) * 11 - 4, 1.8, LAMP, o.dots * (0.65 + 0.35 * Math.sin(T * 2 + i)));
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.5); ctx.lineWidth = 2; ctx.beginPath(); for (let x = -800; x <= W + 800; x += 8) x === -800 ? ctx.moveTo(x, surf(x)) : ctx.lineTo(x, surf(x)); ctx.stroke(); ctx.restore(); });
        return surf; };
      // regla de profundidad (escala esquemática)
      const gauge = (x, y0, y1, a, txt) => { if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = "rgba(236,222,204,0.75)"; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(x, y1);
        for (let k = 0; k <= 7; k++) { const y = C.lerp(y0, y1, k / 7); ctx.moveTo(x - (k % 7 ? 6 : 12), y); ctx.lineTo(x + (k % 7 ? 6 : 12), y); } ctx.stroke(); ctx.restore();
        label(txt, x, y1 + 26, 18, [255, 222, 186], a); };
      // ---- cápsula (blanca, azul y roja). (x, y) = base; s=1 → 150 px de alto
      const capsule = (x, y, s, a, o) => { if (a <= 0.01) return; o = o || {}; ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.scale(s, s);
        if (o.glow) C.glow(ctx, 0, -75, 140, [255, 200, 140], 0.35 * o.glow);
        ctx.fillStyle = "#0b0d12"; ctx.beginPath(); ctx.roundRect(-20, -150, 40, 150, 14); ctx.fill();
        ctx.fillStyle = "rgba(210,214,224,0.9)"; ctx.fillRect(-20, -112, 40, 30); ctx.fillStyle = "rgba(60,90,170,0.95)"; ctx.fillRect(-20, -82, 40, 14); ctx.fillStyle = "rgba(190,46,46,0.95)"; ctx.fillRect(-20, -68, 40, 14);
        ctx.strokeStyle = "rgba(255,214,170,0.6)"; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.roundRect(-20, -150, 40, 150, 14); ctx.stroke();
        ctx.fillStyle = "#0b0d12"; ctx.fillRect(-3, -176, 6, 28); ctx.restore(); if (o.cable) { ctx.save(); ctx.strokeStyle = "rgba(20,20,26,0.95)"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x, y - 176 * s); ctx.lineTo(x, o.cable); ctx.stroke(); ctx.restore(); } };
      // ---- la nota: papel con letras rojas
      const note = (x, y, s, rot, a, txt) => { if (a <= 0.01) return; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ctx.globalAlpha *= a;
        C.glow(ctx, 0, 0, 420, [255, 210, 160], 0.25); ctx.shadowColor = "rgba(0,0,0,0.7)"; ctx.shadowBlur = 30;
        ctx.fillStyle = "rgba(236,228,206,1)"; ctx.beginPath(); ctx.moveTo(-330, -95); ctx.lineTo(326, -102); ctx.lineTo(334, 96); ctx.lineTo(-326, 104); ctx.closePath(); ctx.fill(); ctx.shadowBlur = 0;
        ctx.strokeStyle = "rgba(150,140,120,0.35)"; ctx.lineWidth = 1; for (let k = -2; k <= 2; k++) { ctx.beginPath(); ctx.moveTo(-310, k * 34 + 8); ctx.lineTo(312, k * 34 + 6); ctx.stroke(); }
        ctx.fillStyle = "rgba(186,30,32,0.95)"; ctx.font = `italic 600 46px "EB Garamond", serif`; ctx.textAlign = "center"; ctx.textBaseline = "middle";
        const L = txt.split("|"); L.forEach((l, i) => ctx.fillText(l, (i - 0.5) * 8, (i - (L.length - 1) / 2) * 58)); ctx.restore(); };
      // ---- lata, vaso y galleta (raciones)
      const ration = (x, y, s, a, kind) => { if (a <= 0.01) return; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.globalAlpha *= a; C.glow(ctx, 0, -20, 110, [255, 190, 120], 0.35);
        ctx.fillStyle = "#0a0808"; ctx.strokeStyle = "rgba(255,210,160,0.75)"; ctx.lineWidth = 2;
        if (kind === 0) { ctx.beginPath(); ctx.ellipse(0, -10, 34, 10, 0, 0, 6.283); ctx.fill(); ctx.fillRect(-34, -10, 68, 22); ctx.beginPath(); ctx.ellipse(0, 12, 34, 10, 0, 0, Math.PI); ctx.fill(); ctx.beginPath(); ctx.ellipse(0, -10, 34, 10, 0, 0, 6.283); ctx.stroke();
          ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-50, -56); ctx.lineTo(4, -16); ctx.stroke(); ctx.beginPath(); ctx.ellipse(8, -12, 10, 6, 0.6, 0, 6.283); ctx.fill(); }
        else if (kind === 1) { ctx.beginPath(); ctx.moveTo(-22, -46); ctx.lineTo(22, -46); ctx.lineTo(17, 12); ctx.lineTo(-17, 12); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.fillStyle = "rgba(240,236,226,0.85)"; ctx.fillRect(-15, 0, 30, 9); }
        else { ctx.beginPath(); ctx.roundRect(-30, -24, 60, 40, 5); ctx.fill(); ctx.stroke(); ctx.fillStyle = "rgba(255,210,160,0.5)"; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.arc(-18 + (i % 3) * 18, -12 + Math.floor(i / 3) * 16, 2.2, 0, 6.283); ctx.fill(); } }
        ctx.restore(); };
      // polvo denso (derrumbe)
      const dust = (cx, cy, a, sd) => { if (a <= 0.01) return; const r = C.rng(sd || 3); for (let i = 0; i < 26; i++) { const q = r(), x = cx + (r() - 0.5) * 900 * (0.4 + q), y = cy - r() * 260 * q + Math.sin(T + i) * 8;
        C.glow(ctx, x, y, 90 + 160 * r(), [120, 98, 82], 0.32 * a * (0.5 + 0.5 * r())); } };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: la montaña cae; el corte (700 m); arriba nadie sabe; 69 días después, uno por uno; los cinco momentos
ST0 = """
      const shot = T < 7.4 ? 0 : (T < 16.9 ? 1 : (T < 21.9 ? 2 : 3));
      if (shot === 0) {
        const fall = P(4.4, 6.6), [shx, shy] = shake(PL(4.4, 4.9, 6.6, 7.4));
        const cam = { x: K([[-1, -30], [7.4, 20]]) + shx, y: shy, z: K([[-1, 1.0], [4.4, 1.06], [7.4, 1.1]]), fx: 960, fy: 820 };
        const [hor, hor2] = desertSky(0.25, 820);
        const [sx, sy] = V.proj(cam, 0.05, 1480, 820); V.sun(ctx, sx, sy, 20, 0.35);
        V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: 800, amp: 150, freq: 0.0016, seed: 4, col: C.mixc(hor, [50, 40, 54], 0.6), colB: C.mixc(hor, [24, 20, 30], 0.7), rim: hor2, rimA: 0.25, sunX: sx }); V.haze(ctx, 800, 70, hor, 0.35); });
        V.camLayer(ctx, cam, 0.5, () => { V.range(ctx, { base: 846, amp: 90, freq: 0.002, seed: 12, col: [26, 19, 21], colB: [10, 8, 10], rim: hor2, rimA: 0.3, sunX: sx }); });
        V.camLayer(ctx, cam, 1.0, () => { ctx.save(); ctx.beginPath(); ctx.moveTo(-400, 1300); for (let x = -400; x <= 2400; x += 8) ctx.lineTo(x, 866 - 430 * Math.exp(-Math.pow((x - 1010) / 420, 2)) * (0.9 + 0.12 * V.fbm(x * 0.008, 5, 3)) - 6 * V.fbm(x * 0.05, 6, 2)); ctx.lineTo(2400, 1300); ctx.closePath();
          ctx.fillStyle = "#0d0a0b"; ctx.fill(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.4); ctx.lineWidth = 2; ctx.stroke(); ctx.restore();
          const yG = V.ground(ctx, { y: 868, amp: 5, seed: 3, col: [20, 15, 15], colB: [0, 0, 0], rim: hor2, rimA: 0.35, sunX: sx });
          // boca de la mina en la ladera: se llena de roca
          ctx.fillStyle = "#020203"; ctx.beginPath(); ctx.moveTo(880, 866); ctx.lineTo(888, 800); ctx.quadraticCurveTo(960, 760, 1032, 800); ctx.lineTo(1040, 866); ctx.closePath(); ctx.fill();
          C.glow(ctx, 960, 834, 60, [255, 180, 100], 0.4 * (1 - fall));
          for (let i = 0; i < 26; i++) { const q = C.clamp(fall * 1.4 - hsh(i) * 0.4); if (q <= 0) continue; const x = 890 + hsh(i + 1) * 140, y = C.lerp(560, 866 - hsh(i + 2) * 60, C.ease(q)), s2 = 10 + hsh(i + 3) * 20;
            ctx.strokeStyle = C.rgba(hor2, 0.35); ctx.lineWidth = 1.2; ctx.fillStyle = "#0b0909"; ctx.beginPath(); ctx.moveTo(x - s2, y); ctx.lineTo(x - s2 * 0.2, y - s2); ctx.lineTo(x + s2, y - s2 * 0.3); ctx.lineTo(x + s2 * 0.5, y + s2 * 0.4); ctx.closePath(); ctx.fill(); ctx.stroke(); }
          headframe(600, 868, 0.95, "#06050a", hor2, 0.4, 0.8);
          for (let k = 0; k < 2; k++) miner(1250 + k * 90, 868, 230 - k * 12, { flip: true, lamp: 0.7, rim: hor2, rimA: 0.45, look: 0.25 * fall, seed: k * 3.1 }); });
        dust(960, 820, PL(4.6, 5.6, 7, 8), 5);
        V.motes(ctx, T, { n: 60, alpha: 0.35, cam: cam, seed: 7, col: [255, 210, 170] });
        V.grade(ctx, { warm: 0.25, sun: [sx, sy], floorA: 0.6, cool: 0.3 });
        dip(PL(6.8, 7.4, 7.4, 8.0));
      } else if (shot === 1) {
        // el corte: 33 luces a ~700 m, sin salida
        const cam = { x: 0, y: K([[7.4, -60], [16.9, 20]]), z: K([[7.4, 1.0], [16.9, 1.12]]), fx: 960, fy: 640 };
        const [hor, hor2] = desertSky(0.15, 360);
        section(cam, hor, hor2, { ySurf: 330, ref: [1060, 770], lit: 0.8, dots: P(8.4, 10.4) });
        V.camLayer(ctx, cam, 1.0, () => { gauge(700, 336, 770, PL(9.2, 10.2, 16, 16.8), "≈ 700 M");
          const blk = PL(12.4, 13.2, 16, 16.8); if (blk > 0.01) { glowLine(curve(1060, 720, 900, 300, -40, 30), 1.4, [255, 120, 100], 0.6 * blk, 0.55, [6, 8]); node(980, 520, 5, [255, 110, 90], blk * (0.6 + 0.4 * Math.sin(T * 6))); } });
        V.grade(ctx, { warm: 0.2, floorA: 0.4, cool: 0.25 });
        dip(1 - P(7.4, 8.0)); dip(P(16.3, 16.9));
      } else if (shot === 2) {
        // arriba: alguien mira la montaña de noche
        const cam = { x: K([[16.9, -20], [21.9, 20]]), y: 0, z: K([[16.9, 1.0], [21.9, 1.06]]), fx: 960, fy: 866 };
        const [hor, hor2] = desertSky(0.05, 860);
        V.camLayer(ctx, cam, 0.4, () => { V.range(ctx, { base: 846, amp: 360, freq: 0.0012, seed: 12, col: [16, 13, 18], colB: [8, 7, 10], rim: [150, 140, 170], rimA: 0.25, sunX: 900, x0: -400, x1: 2400 }); });
        V.camLayer(ctx, cam, 1.0, () => { V.ground(ctx, { y: 866, amp: 6, seed: 9, col: [16, 13, 15], colB: [0, 0, 0] });
          V.figure(ctx, 960, 866, 300, { t: T, look: 0.45, hunch: 0.2, pockets: 0.8, coat: "long", build: 1.05, hair: "long", fill: "#020203", rim: [170, 170, 210], rimA: 0.6, light: -1, glow: 0.1, seed: 2.2 }); });
        V.grade(ctx, { warm: 0, floorA: 0.6, cool: 0.45 });
        dip(1 - P(16.9, 17.5)); dip(P(21.3, 21.9));
      } else {
        // 69 días después: amanecer; uno por uno salen; luego los cinco momentos
        const dawn = P(21.9, 29), cam = { x: K([[21.9, -20], [40, 30]]), y: 0, z: K([[21.9, 1.08], [29, 1.0], [40, 1.04]]), fx: 960, fy: 866 };
        const [hor, hor2] = desertSky(0.3 + 0.7 * dawn, 860);
        const [sx, sy] = V.proj(cam, 0.05, 960, C.lerp(900, 760, dawn)); V.sun(ctx, sx, sy, 28, 0.3 + 0.7 * dawn);
        V.rays(ctx, sx, sy, T, 0.4 * dawn, { n: 22, col: [255, 200, 140], seed: 9 });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 840, amp: 140, freq: 0.0016, seed: 4, col: C.mixc(hor, [60, 46, 60], 0.55), colB: C.mixc(hor, [30, 24, 34], 0.7), rim: hor2, rimA: 0.35, sunX: sx }); V.haze(ctx, 840, 70, hor, 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { V.ground(ctx, { y: 866, amp: 6, seed: 13, col: [22, 16, 16], colB: [0, 0, 0], rim: hor2, rimA: 0.5, sunX: sx });
          const five = P(29.2, 30.4);
          // la cápsula sube y deja a cada uno; ellos caminan hacia la fila
          capsule(960, 866 - 40 * PL(22.6, 23.4, 28.6, 29.4) - 0, 1.3, 1 - five, { glow: 1 });
          for (let i = 0; i < 9; i++) { const t0 = 23.0 + i * 0.6; if (T < t0) continue; const go = C.clamp((T - t0) / 3.2), side = i % 2 ? 1 : -1, tx = 960 + side * (90 + Math.floor(i / 2) * 70);
            const x = C.lerp(960 + side * 70, tx + side * 60, C.ease(go)), h = 230 - Math.floor(i / 2) * 10;
            fig(x, 866, h, { t: T, walk: go < 1 ? (Math.abs(x - 960 - side * 70)) / (h / 180 * 22.3) : null, flip: side < 0, look: 0.35 * P(t0 + 3, t0 + 4), coat: "jacket", build: 1.1, fill: "#030305", rim: hor2, rimA: 0.7, light: side, glow: 0.2 * dawn, seed: i * 1.7, alpha: 1 - five }); } });
        // los cinco momentos: una línea de profundidad con cinco luces
        const fv = PL(29.6, 30.6, 39, 40);
        if (fv > 0.01) { const pts = curve(560, 560, 1360, 560, 0, 40); glowLine(pts, 1.6, [255, 200, 130], fv, P(29.8, 33.8));
          const L5 = ["EL DERRUMBE", "DOS CUCHARADAS", "SIETE INTENTOS", "ESTAMOS BIEN", "EL ÚLTIMO EN SALIR"];
          L5.forEach((w, i) => { const x = 560 + i * 200, a = fv * P(30.0 + i * 0.7, 30.6 + i * 0.7); node(x, 560, 5, [255, 214, 150], a); label(w, x, i % 2 ? 610 : 512, 15, [255, 226, 190], a); }); }
        label("5 DE AGOSTO – 13 DE OCTUBRE DE 2010", 960, 360, 24, [236, 222, 204], PL(30.4, 31.2, 38.4, 39.4));
        V.motes(ctx, T, { n: 60, alpha: 0.45 * dawn, cam: cam, seed: 19 });
        V.grade(ctx, { warm: 0.6 * dawn, sun: [sx, sy], floorA: 0.6, cool: 0.2 });
        dip(1 - P(21.9, 22.6));
      }
"""

# ---------------------------------------------------------------- CH1 el derrumbe: Atacama; la salida se cierra; el refugio; polvo, calor y miedo; Urzúa y el orden del turno
ST1 = """
      const shot = T < 11.6 ? 0 : (T < 27.0 ? 1 : 2);
      if (shot === 0) {
        const fall = P(7.6, 10.6), [shx, shy] = shake(PL(7.6, 8.2, 10.4, 11.4));
        const cam = { x: K([[-1, -40], [11.6, 20]]) + shx, y: shy, z: K([[-1, 1.0], [7.6, 1.08], [11.6, 1.18]]), fx: 960, fy: 860 };
        const [hor, hor2] = desertSky(0.55, 820);
        const [sx, sy] = V.proj(cam, 0.05, 1500, 760); V.sun(ctx, sx, sy, 24, 0.7);
        V.rays(ctx, sx, sy, T, 0.25 * (1 - fall), { n: 16, col: [255, 200, 140], seed: 2 });
        V.camLayer(ctx, cam, 0.1, () => { V.range(ctx, { base: 790, amp: 120, freq: 0.0015, seed: 21, col: C.mixc(hor, [70, 56, 70], 0.55), colB: C.mixc(hor, [36, 28, 40], 0.7), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 790, 60, hor, 0.4); });
        V.camLayer(ctx, cam, 0.35, () => { V.range(ctx, { base: 830, amp: 110, freq: 0.0024, seed: 22, col: C.mixc(hor, [44, 32, 34], 0.72), colB: [20, 15, 16], rim: hor2, rimA: 0.3, sunX: sx }); });
        V.camLayer(ctx, cam, 1.0, () => { ctx.save(); ctx.beginPath(); ctx.moveTo(-400, 1300); for (let x = -400; x <= 2400; x += 8) ctx.lineTo(x, 866 - 520 * Math.exp(-Math.pow((x - 1200) / 520, 2)) * (0.9 + 0.12 * V.fbm(x * 0.008, 5, 3)) - 6 * V.fbm(x * 0.05, 6, 2)); ctx.lineTo(2400, 1300); ctx.closePath();
          ctx.fillStyle = "#0d0a0b"; ctx.fill(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.4); ctx.lineWidth = 2; ctx.stroke(); ctx.restore();
          // el túnel: boca iluminada en la ladera
          ctx.fillStyle = "#020203"; ctx.beginPath(); ctx.moveTo(1090, 866); ctx.lineTo(1096, 784); ctx.quadraticCurveTo(1170, 736, 1244, 784); ctx.lineTo(1250, 866); ctx.closePath(); ctx.fill();
          C.glow(ctx, 1170, 830, 80, [255, 180, 100], 0.5 * (1 - fall));
          for (let i = 0; i < 34; i++) { const q = C.clamp(fall * 1.5 - hsh(i) * 0.5); if (q <= 0) continue; const x = 1100 + hsh(i + 1) * 140, y = C.lerp(640, 866 - hsh(i + 2) * 80, C.ease(q)), s2 = 10 + hsh(i + 3) * 22;
            ctx.fillStyle = "#0b0909"; ctx.beginPath(); ctx.moveTo(x - s2, y); ctx.lineTo(x - s2 * 0.2, y - s2); ctx.lineTo(x + s2, y - s2 * 0.3); ctx.lineTo(x + s2 * 0.5, y + s2 * 0.4); ctx.closePath(); ctx.fill(); }
          V.ground(ctx, { y: 868, amp: 5, seed: 23, col: [24, 18, 17], colB: [0, 0, 0], rim: hor2, rimA: 0.4, sunX: sx });
          // camino con huellas de camión
          ctx.strokeStyle = "rgba(255,210,160,0.12)"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(300, 900); ctx.quadraticCurveTo(800, 874, 1090, 868); ctx.stroke();
          headframe(700, 868, 0.9, "#06050a", hor2, 0.4, 0.7); });
        dust(1170, 820, PL(8.2, 9.4, 11, 12), 11);
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 27 });
        V.grade(ctx, { warm: 0.45, sun: [sx, sy], floorA: 0.6, cool: 0.25 });
        dateTag("AGOSTO DE 2010  ·  MINA SAN JOSÉ, ATACAMA", PL(0.2, 1.0, 6.6, 7.4));
        dip(PL(11.0, 11.6, 11.6, 12.2));
      } else if (shot === 1) {
        // el refugio: oscuridad, polvo, lámparas
        const cam = { x: K([[11.6, -40], [27, 30]]) + Math.sin(T * 0.4) * 3, y: 0, z: K([[11.6, 1.0], [19, 1.08], [27, 1.16]]), fx: 960, fy: 866 };
        const warm = 0.55 + 0.25 * P(12, 14);
        refugeRoom(cam, warm, { glows: [[700, 640, 420], [1220, 640, 420]] });
        V.camLayer(ctx, cam, 1.0, () => {
          const G = [[560, 210, 0, 0.6, 1], [700, 236, 1, 0.4, 0], [860, 220, 0, 0.7, 1], [1080, 240, 1, 0.5, 0], [1240, 214, 0, 0.3, 1], [1380, 224, 1, 0.6, 0]];
          G.forEach(([x, h, f, hu, lk], i) => miner(x, 866, h, { flip: !!f, hunch: hu * (0.6 + 0.4 * P(19, 22)), look: lk * 0.2 * PL(23, 24, 26, 27), lamp: 0.85, rim: [255, 190, 130], rimA: 0.5, seed: i * 2.3, pockets: i % 2 ? 0.6 : 0 })); });
        dust(960, 700, 0.6 + 0.3 * PL(19.8, 20.6, 23, 24), 31);
        V.motes(ctx, T, { n: 140, alpha: 0.55, cam: cam, seed: 37, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.3, sun: [960, 600], floorA: 0.6, cool: 0.3 });
        tag("REFUGIO  ·  ≈ 700 M BAJO LA SUPERFICIE", 360, 24, [255, 226, 190], PL(15.0, 15.8, 19.6, 20.4));
        tag("POLVO  ·  CALOR  ·  MIEDO", 360, 26, [236, 222, 204], PL(20.4, 21.0, 25.6, 26.4));
        dip(1 - P(11.6, 12.2)); dip(P(26.4, 27.0));
      } else {
        // Urzúa se levanta; las lámparas se ordenan en una fila
        const up = P(27.2, 29.0), ord = P(29.4, 33.0), cam = { x: K([[27, -20], [43, 20]]), y: 0, z: K([[27, 1.14], [33, 1.06], [43, 1.0]]), fx: 960, fy: 866 };
        refugeRoom(cam, 0.75 + 0.25 * ord, { glows: [[960, 620, 620]] });
        V.camLayer(ctx, cam, 1.0, () => {
          const LP = [];
          for (let k = 0; k < 6; k++) { const side = k % 2 ? 1 : -1, slot = Math.floor(k / 2), x0 = 960 + side * (180 + slot * 160) + (hsh(k) - 0.5) * 120, x1 = 960 + side * (170 + slot * 140);
            const x = C.lerp(x0, x1, ord), h = 230 - slot * 14; LP.push(miner(x, 866, h, { flip: side > 0, hunch: 0.5 * (1 - ord), look: 0.05, lamp: 0.85, rim: [255, 196, 136], rimA: 0.55, seed: 5 + k, walk: ord > 0.01 && ord < 0.99 ? Math.abs(x - x0) / (h / 180 * 22.3) : null })); }
          LP.push(miner(960, 866, 310, { hunch: 0.35 * (1 - up), look: 0.1 * up, lamp: 1, rim: [255, 206, 150], rimA: 0.8, glow: 0.3, seed: 1.1, light: 1 }));
          // hilos de luz que unen las lámparas (el orden)
          const ln = PL(30.4, 32.4, 41.6, 42.6); if (ln > 0.01) { const pts = LP.slice().sort((a, b) => a[0] - b[0]); for (let k = 0; k < pts.length - 1; k++) glowLine(curve(pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], 0, 12), 1.0, [255, 214, 160], 0.6 * ln, P(30.4 + k * 0.25, 31.2 + k * 0.25)); } });
        V.motes(ctx, T, { n: 110, alpha: 0.55, cam: cam, seed: 39 });
        V.grade(ctx, { warm: 0.45, sun: [960, 560], floorA: 0.6, cool: 0.2 });
        tag("LUIS URZÚA  ·  JEFE DE TURNO", 360, 24, [255, 226, 190], PL(33.2, 34.0, 36.2, 36.9));
        dip(1 - P(27.0, 27.6));
      }
"""

# ---------------------------------------------------------------- CH2 dos cucharadas: comida para dos días, 33 hombres; la ración; nadie con más; 17 días
ST2 = """
      const shot = T < 17.9 ? 0 : 1;
      if (shot === 0) {
        const cam = { x: Math.sin(T * 0.3) * 4, y: 0, z: K([[-1, 1.0], [8, 1.1], [17.9, 1.16]]), fx: 960, fy: 760 };
        refugeRoom(cam, 0.85, { glows: [[960, 700, 520]], ceil: 230 });
        V.camLayer(ctx, cam, 1.0, () => {
          // la piedra-mesa
          ctx.fillStyle = "#0a0707"; ctx.beginPath(); ctx.moveTo(620, 866); ctx.lineTo(650, 772); ctx.quadraticCurveTo(960, 748, 1270, 774); ctx.lineTo(1300, 866); ctx.closePath(); ctx.fill();
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = "rgba(255,200,140,0.4)"; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.moveTo(650, 772); ctx.quadraticCurveTo(960, 748, 1270, 774); ctx.stroke(); ctx.restore();
          // la reserva: un montoncito de latas (0–7), luego se divide en 33 marcas
          const stock = PL(-0.6, 0.6, 7.6, 8.6); for (let i = 0; i < 10; i++) ration(840 + (i % 5) * 60, 760 - Math.floor(i / 5) * 34, 0.7, stock, i % 3);
          const parts = PL(6.0, 7.4, 9.8, 10.6); for (let i = 0; i < 33; i++) node(660 + (i % 11) * 60, 640 + Math.floor(i / 11) * 40, 3.4, LAMP, parts * P(6.0 + i * 0.03, 6.4 + i * 0.03));
          // la ración (10–15)
          const r1 = PL(9.8, 10.6, 16.8, 17.8), r2 = PL(12.6, 13.4, 16.8, 17.8), r3 = PL(14.0, 14.8, 16.8, 17.8);
          ration(760, 748, 1.4, r1, 0); ration(960, 748, 1.4, r2, 1); ration(1160, 748, 1.4, r3, 2);
          label("2 CUCHARADAS", 760, 830, 15, [255, 226, 190], r1); label("UN SORBO", 960, 830, 15, [255, 226, 190], r2); label("UN PEDAZO", 1160, 830, 15, [255, 226, 190], r3); });
        tag("COMIDA PARA ≈ 2 DÍAS  ·  33 HOMBRES", 360, 26, [255, 226, 190], PL(1.0, 1.8, 7.4, 8.2));
        tag("ATÚN  ·  LECHE  ·  GALLETA", 360, 26, [255, 226, 190], PL(10.4, 11.2, 15.4, 16.0));
        tag("CADA 48 HORAS", 360, 30, [255, 214, 170], PL(16.0, 16.6, 17.2, 17.8));
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 47 });
        V.grade(ctx, { warm: 0.4, sun: [960, 700], floorA: 0.6, cool: 0.2 });
        dip(PL(17.3, 17.9, 17.9, 18.5));
      } else {
        // juntos: en círculo; la luz pasa de uno a otro; las marcas de los días en la pared
        const cam = { x: K([[17.9, -30], [36.6, 30]]), y: 0, z: K([[17.9, 1.04], [28, 1.12], [36.6, 1.06]]), fx: 960, fy: 866 };
        refugeRoom(cam, 0.8, { glows: [[960, 660, 600]], seed: 9 });
        // marcas de los días (24–29) en la pared del fondo
        V.camLayer(ctx, cam, 0.5, () => { const d = Math.floor(C.clamp((T - 24.2) / 3.8) * 17); ctx.save(); ctx.strokeStyle = "rgba(255,220,180,0.75)"; ctx.lineCap = "round"; ctx.lineWidth = 3;
          for (let i = 0; i < d; i++) { const g = Math.floor(i / 5), k = i % 5, x = 720 + g * 120 + k * 16, y = 450; ctx.beginPath(); if (k === 4) { ctx.moveTo(x - 70, y + 4); ctx.lineTo(x + 6, y - 50); } else { ctx.moveTo(x, y); ctx.lineTo(x + 2, y - 54); } ctx.stroke(); } ctx.restore();
          label(Math.max(0, d) + " DÍAS", 960, 520, 26, [255, 226, 190], PL(24.4, 25.0, 29.6, 30.4)); });
        V.camLayer(ctx, cam, 1.0, () => { const pass = (T - 18.4) / 0.35;
          for (let k = 0; k < 7; k++) { const x = 560 + k * 133, h = 210 + (k === 3 ? 60 : 0) - Math.abs(k - 3) * 6, f = k > 3, hot = Math.exp(-Math.pow(((pass % 9) - k), 2) * 0.8) * PL(18.4, 19, 23.6, 24.4);
            miner(x, 866, h, { flip: f, hunch: 0.45 + 0.2 * P(26, 29), lamp: 0.55 + 0.45 * hot, look: -0.1, rim: [255, 196, 136], rimA: 0.5, glow: 0.1 + 0.3 * hot, seed: 11 + k, pockets: k % 3 ? 0 : 0.7 });
            if (hot > 0.05) node(x + (f ? -40 : 40), 866 - h * 0.55, 3, LAMP, hot); } });
        tag("NADIE CON MÁS QUE LOS DEMÁS", 360, 26, [255, 226, 190], PL(18.6, 19.4, 22.8, 23.6));
        V.motes(ctx, T, { n: 110, alpha: 0.5, cam: cam, seed: 49 });
        V.grade(ctx, { warm: 0.4, sun: [960, 620], floorA: 0.6, cool: 0.22 });
        dip(1 - P(17.9, 18.5));
      }
"""

# ---------------------------------------------------------------- CH3 siete intentos: la torre perfora a ciegas; siete líneas que no llegan; las familias junto a la mina; la octava llega (22 ago)
ST3 = """
      const shot = T < 12.6 ? 0 : (T < 21.9 ? 1 : (T < 27.9 ? 2 : 3));
      if (shot === 0) {
        // la torre de perforación de noche
        const cam = { x: K([[-1, -40], [12.6, 20]]), y: 0, z: K([[-1, 1.0], [12.6, 1.1]]), fx: 960, fy: 866 };
        const [hor, hor2] = desertSky(0.1, 860);
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 170, freq: 0.0016, seed: 41, col: [22, 18, 26], colB: [12, 10, 16], rim: [150, 140, 170], rimA: 0.2, sunX: 800 }); V.haze(ctx, 846, 60, [50, 44, 60], 0.35); });
        V.camLayer(ctx, cam, 0.55, () => { for (let i = 0; i < 4; i++) rig(300 + i * 480 + (i > 1 ? 160 : 0), 850, 0.42, "#0a0910", [200, 180, 200], 0.2, 0.7, T * 3 + i); });
        V.camLayer(ctx, cam, 1.0, () => { V.ground(ctx, { y: 866, amp: 6, seed: 43, col: [18, 14, 15], colB: [0, 0, 0], rim: [255, 190, 130], rimA: 0.25, sunX: 960 });
          rig(960, 866, 1.15, "#050407", [255, 190, 130], 0.45, 1, T * 6);
          miner(700, 866, 230, { lamp: 0.9, look: 0.35, rim: [255, 190, 130], rimA: 0.5, seed: 4.4, coat: "long" }); });
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 51, col: [255, 214, 170] });
        V.grade(ctx, { warm: 0.2, sun: [960, 700], floorA: 0.6, cool: 0.4 });
        dip(PL(12.0, 12.6, 12.6, 13.2));
      } else if (shot === 1) {
        // el corte: siete perforaciones que no llegan
        const cam = { x: 0, y: K([[12.6, -40], [21.9, 10]]), z: K([[12.6, 1.0], [21.9, 1.06]]), fx: 960, fy: 640 };
        const [hor, hor2] = desertSky(0.1, 360);
        const surf = section(cam, hor, hor2, { ySurf: 330, ref: [1060, 770], lit: 0.7, dots: 0.6 });
        V.camLayer(ctx, cam, 1.0, () => { for (let i = 0; i < 7; i++) { const t0 = 12.8 + i * 1.05, q = P(t0, t0 + 1.4); if (q <= 0) continue; const x0 = 760 + i * 70, end = [1060 + (i % 2 ? 1 : -1) * (210 + i * 22), 700 + (i % 3) * 50];
            const pts = curve(x0, surf(x0) + 4, end[0], end[1], (i % 2 ? 1 : -1) * 90, 30), tip = glowLine(pts, 1.3, [255, 190, 130], 0.75 - 0.4 * P(t0 + 2, t0 + 3.2), q);
            if (q > 0.98) { label(String(i + 1), end[0] + (i % 2 ? 22 : -22), end[1] + 4, 16, [255, 160, 140], 0.85 * PL(t0 + 1.3, t0 + 1.6, 21.2, 21.9)); node(end[0], end[1], 2.6, [255, 120, 100], 0.7); } } });
        tag("SIETE INTENTOS", 360, 30, [255, 214, 170], PL(17.4, 18.0, 21.0, 21.6));
        V.grade(ctx, { warm: 0.15, floorA: 0.4, cool: 0.25 });
        dip(1 - P(12.6, 13.2)); dip(P(21.3, 21.9));
      } else if (shot === 2) {
        // las familias junto a la mina
        const cam = { x: K([[21.9, -30], [27.9, 20]]), y: 0, z: K([[21.9, 1.04], [27.9, 1.1]]), fx: 960, fy: 866 };
        const [hor, hor2] = desertSky(0.12, 860);
        V.camLayer(ctx, cam, 0.25, () => { V.range(ctx, { base: 846, amp: 200, freq: 0.0014, seed: 41, col: [20, 16, 24], colB: [10, 8, 14], rim: [150, 140, 170], rimA: 0.2, sunX: 800 }); rig(1500, 846, 0.4, "#0b0a10", [0, 0, 0], 0, 0.6, T * 3); });
        V.camLayer(ctx, cam, 1.0, () => { V.ground(ctx, { y: 866, amp: 6, seed: 53, col: [16, 13, 14], colB: [0, 0, 0] });
          [[520, 1.0], [700, 0.85], [1240, 0.95], [1420, 0.8]].forEach(([x, s]) => tent(x, 864, s, 0.7, "#050407"));
          // velas en el suelo
          for (let i = 0; i < 9; i++) node(780 + i * 40, 862, 2.2, [255, 180, 100], 0.6 + 0.4 * Math.sin(T * 5 + i * 2));
          const fam = [[880, 250, 0, "long"], [980, 290, 0, "bun"], [1080, 200, 1, "short"]];
          fam.forEach(([x, h, f, hr], i) => V.figure(ctx, x, 866, h, { t: T, flip: !!f, look: 0.35, pockets: 0.6, hair: hr, coat: i === 1 ? "long" : "jacket", build: 1.05, fill: "#030305", rim: [255, 180, 110], rimA: 0.55, light: f ? -1 : 1, glow: 0.12, seed: 21 + i })); });
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 57 });
        V.grade(ctx, { warm: 0.2, sun: [960, 820], floorA: 0.6, cool: 0.35 });
        dip(1 - P(21.9, 22.5)); dip(P(27.3, 27.9));
      } else {
        // la octava: llega al refugio
        const hit = P(32.4, 34.2), cam = { x: 0, y: K([[27.9, 0], [34, 60], [42.6, 90]]), z: K([[27.9, 1.0], [34, 1.18], [42.6, 1.26]]), fx: 1060, fy: 720 };
        const [hor, hor2] = desertSky(0.2 + 0.5 * P(34, 42), 360);
        const surf = section(cam, hor, hor2, { ySurf: 330, ref: [1060, 770], lit: 0.7 + 0.3 * hit, dots: 0.7 + 0.3 * hit });
        V.camLayer(ctx, cam, 1.0, () => { const pts = curve(1040, surf(1040) + 4, 1060, 742, 30, 40); glowLine(pts, 1.8, [255, 220, 170], 0.9, P(28.4, 34.2));
          if (hit > 0.3) { C.glow(ctx, 1060, 750, 220, [255, 220, 170], 0.6 * PL(34.0, 34.4, 35.6, 38)); } });
        dateTag("22 DE AGOSTO DE 2010  ·  DÍA 17", PL(28.4, 29.2, 34.6, 35.4));
        V.grade(ctx, { warm: 0.3 * hit, floorA: 0.4, cool: 0.2 });
        dip(1 - P(27.9, 28.5));
      }
"""

# ---------------------------------------------------------------- CH4 estamos bien: la sonda entra; le amarran un papel; la nota roja; un país celebra; bajan agua, luz y voces; haz una señal
ST4 = """
      const shot = T < 8.0 ? 0 : (T < 17.4 ? 1 : (T < 23.2 ? 2 : (T < 32.9 ? 3 : 4)));
      if (shot === 0) {
        // la punta de la sonda atraviesa el techo; un minero le amarra el papel
        const cam = { x: K([[-1, -20], [8, 10]]), y: 0, z: K([[-1, 1.0], [8, 1.1]]), fx: 960, fy: 866 }, dn = P(-0.8, 1.8);
        refugeRoom(cam, 0.85, { glows: [[1000, 600, 520]], ceil: 230 });
        V.camLayer(ctx, cam, 1.0, () => { const yT = C.lerp(220, 560, dn);
          ctx.fillStyle = "#16141a"; ctx.fillRect(1004, -100, 16, yT + 100); ctx.beginPath(); ctx.moveTo(1000, yT); ctx.lineTo(1024, yT); ctx.lineTo(1012, yT + 28); ctx.closePath(); ctx.fill();
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = "rgba(255,214,170,0.45)"; ctx.fillRect(1017, -100, 2, yT + 100); ctx.restore();
          C.glow(ctx, 1012, yT, 90, [255, 214, 170], 0.5 * dn);
          const tie = P(5.6, 7.4); if (tie > 0.01) { ctx.save(); ctx.translate(1012, yT - 70); ctx.rotate(Math.sin(T * 2) * 0.08); ctx.fillStyle = C.rgba([236, 228, 206], tie); ctx.fillRect(-16, -22, 32, 44); ctx.restore(); }
          miner(900, 866, 300, { look: 0.5 + 0.2 * P(4, 5), reach: PL(4.6, 5.6, 7.2, 7.9), reachA: 2.3, lamp: 1, rim: [255, 206, 150], rimA: 0.8, glow: 0.3, seed: 3.1 });
          for (let k = 0; k < 4; k++) miner(1180 + k * 80 - (k > 1 ? 560 : 0) - (k > 1 ? 120 : 0), 866, 210 - (k % 2) * 10, { flip: k < 2, look: 0.45, lamp: 0.8, rim: [255, 196, 136], rimA: 0.5, seed: 31 + k }); });
        V.motes(ctx, T, { n: 120, alpha: 0.55, cam: cam, seed: 61 });
        V.grade(ctx, { warm: 0.4, sun: [1012, 500], floorA: 0.6, cool: 0.2 });
        dip(PL(7.4, 8.0, 8.0, 8.6));
      } else if (shot === 1) {
        // la nota
        const cam = { x: 0, y: 0, z: K([[8, 1.0], [17.4, 1.06]]), fx: 960, fy: 560 };
        V.sky(ctx, [[0, [6, 6, 10]], [1, [20, 16, 18]]], 0, 1080);
        V.camLayer(ctx, cam, 1.0, () => { note(960, 580, 0.84, -0.025, P(8.6, 10.0), "Estamos bien en el|refugio los 33"); });
        tag("«ESTAMOS BIEN EN EL REFUGIO LOS 33»", 360, 24, [255, 226, 190], PL(14.2, 15.0, 16.6, 17.2));
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 63 });
        V.grade(ctx, { warm: 0.3, sun: [960, 560], floorA: 0.5, cool: 0.15 });
        dip(1 - P(8.0, 8.6)); dip(P(16.8, 17.4));
      } else if (shot === 2) {
        // afuera: un país entero celebra (luces que suben)
        const cam = { x: K([[17.4, -20], [23.2, 20]]), y: 0, z: K([[17.4, 1.0], [23.2, 1.06]]), fx: 960, fy: 866 }, cel = P(19.6, 21.0);
        const [hor, hor2] = desertSky(0.35, 860);
        V.camLayer(ctx, cam, 0.25, () => { V.range(ctx, { base: 846, amp: 200, freq: 0.0014, seed: 41, col: [30, 24, 32], colB: [14, 12, 18], rim: hor2, rimA: 0.25, sunX: 1400 }); });
        V.camLayer(ctx, cam, 1.0, () => { V.ground(ctx, { y: 866, amp: 6, seed: 71, col: [18, 14, 15], colB: [0, 0, 0], rim: hor2, rimA: 0.3, sunX: 1400 });
          for (let i = 0; i < 18; i++) { const x = 480 + i * 56 + (hsh(i) - 0.5) * 20, h = 150 + hsh(i + 2) * 60, jump = cel * Math.max(0, Math.sin(T * 6 + i * 1.3)) * 14;
            V.figure(ctx, x, 866 - jump, h, { t: T, flip: i % 3 === 0, look: 0.4 * cel, reach: cel * (i % 2 ? 1 : 0.6), reachA: 2.5, coat: i % 2 ? "jacket" : "long", hair: ["short", "long", "bun"][i % 3], build: 1.0 + hsh(i) * 0.15, fill: "#030305", rim: hor2, rimA: 0.55, light: 1, glow: 0.12, seed: 40 + i }); }
          for (let i = 0; i < 30; i++) { const q = ((T - 20.2) * 0.25 + hsh(i)) % 1; if (T < 20.2) continue; node(500 + hsh(i + 7) * 920, 820 - q * 520, 2.4, [255, 200, 130], cel * (1 - q)); } });
        V.motes(ctx, T, { n: 60, alpha: 0.45, cam: cam, seed: 65 });
        V.grade(ctx, { warm: 0.3, sun: [1400, 820], floorA: 0.6, cool: 0.3 });
        dip(1 - P(17.4, 18.0)); dip(P(22.6, 23.2));
      } else if (shot === 3) {
        // el corte: por el agujero bajan agua, comida, luz y la voz de las familias
        const cam = { x: 0, y: K([[23.2, 40], [32.9, 70]]), z: K([[23.2, 1.12], [32.9, 1.2]]), fx: 1060, fy: 640 };
        const [hor, hor2] = desertSky(0.3, 360);
        const surf = section(cam, hor, hor2, { ySurf: 330, ref: [1060, 770], lit: 1, dots: 1 });
        V.camLayer(ctx, cam, 1.0, () => { const pts = curve(1040, surf(1040) + 4, 1060, 742, 30, 40); glowLine(pts, 1.2, [255, 220, 170], 0.55, 1);
          const kinds = [[23.6, [150, 200, 255]], [26.4, [255, 200, 130]], [27.0, [255, 240, 200]], [28.0, [255, 170, 150]]];
          for (let i = 0; i < 14; i++) { const [t0, col] = kinds[i % 4], q = ((T - t0 - Math.floor(i / 4) * 0.8) / 3.2); if (q <= 0 || q >= 1) continue; const p = pts[Math.min(40, Math.floor(q * 40))];
            node(p[0], p[1], 3.2, col, 0.9 * Math.sin(q * 3.14)); }
          // la voz: ondas que bajan
          const vz = PL(28.0, 28.6, 32, 32.9); if (vz > 0.01) for (let k = 0; k < 3; k++) { const q = ((T * 0.6 + k / 3) % 1), y = C.lerp(surf(1040) + 20, 730, q); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 200, 160], 0.5 * vz * (1 - q)); ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(1050, y, 18 + q * 30, 0.3, 2.84); ctx.stroke(); ctx.restore(); } });
        tag("AGUA  ·  COMIDA  ·  LUZ  ·  VOCES", 360, 24, [255, 226, 190], PL(26.4, 27.2, 31.8, 32.6));
        V.grade(ctx, { warm: 0.3, floorA: 0.4, cool: 0.2 });
        dip(1 - P(23.2, 23.8)); dip(P(32.3, 32.9));
      } else {
        // haz una señal: un minero levanta su lámpara hacia arriba; una luz responde
        const cam = { x: 0, y: 0, z: K([[32.9, 1.1], [39.8, 1.0]]), fx: 960, fy: 866 };
        refugeRoom(cam, 0.7, { glows: [[960, 600, 520]], ceil: 230 });
        V.camLayer(ctx, cam, 1.0, () => { miner(960, 866, 310, { look: 0.9, lamp: 1, beam: 3.2, rim: [255, 206, 150], rimA: 0.8, glow: 0.35, seed: 3.1 });
          const rep = P(35.4, 36.6); for (let i = 0; i < 4; i++) node(1060 + i * 18, 280 - i * 4, 2.6, [255, 214, 160], rep * (0.5 + 0.5 * Math.sin(T * 4 + i))); });
        V.motes(ctx, T, { n: 110, alpha: 0.55, cam: cam, seed: 69 });
        V.grade(ctx, { warm: 0.4, sun: [960, 500], floorA: 0.6, cool: 0.2 });
        dip(1 - P(32.9, 33.5));
      }
"""

# ---------------------------------------------------------------- CH5 el último en salir: el túnel; la cápsula Fénix; uno por uno; Urzúa espera; 13 de octubre, día 69
ST5 = """
      const shot = T < 14.7 ? 0 : (T < 20.9 ? 1 : (T < 30.6 ? 2 : 3));
      if (shot === 0) {
        // el corte: el túnel de rescate; baja la cápsula
        const cam = { x: 0, y: K([[-1, -20], [14.7, 40]]), z: K([[-1, 1.0], [14.7, 1.12]]), fx: 1060, fy: 600 };
        const [hor, hor2] = desertSky(0.15, 360);
        const surf = section(cam, hor, hor2, { ySurf: 330, ref: [1060, 770], lit: 1, dots: 1 });
        V.camLayer(ctx, cam, 1.0, () => { const y0 = surf(1060), dig = P(2.6, 8.6), yB = C.lerp(y0, 742, dig);
          ctx.fillStyle = "#020203"; ctx.fillRect(1052, y0, 16, yB - y0); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = "rgba(255,214,170,0.5)"; ctx.lineWidth = 1.4; ctx.strokeRect(1052, y0, 16, yB - y0); ctx.restore();
          const wa = PL(3.6, 4.4, 9.2, 10.0); if (wa > 0.01) { ctx.save(); ctx.globalAlpha *= wa; ctx.strokeStyle = "rgba(236,222,204,0.8)"; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(1052, 560); ctx.lineTo(1120, 520); ctx.stroke(); ctx.restore(); label("TÚNEL DE ≈ 0,6 M DE ANCHO", 1270, 512, 16, [255, 222, 186], wa); }
          const dn = P(10.4, 13.8); capsule(1060, C.lerp(y0 + 20, 742, dn), 0.18, P(10.2, 10.6), { glow: 1, cable: y0 - 20 }); rig(1060, y0 + 2, 0.4, "#0b0a10", hor2, 0.3, 0.8, 0); });
        tag("CÁPSULA FÉNIX", 360, 28, [255, 226, 190], PL(10.6, 11.4, 13.6, 14.4));
        dateTag("OCTUBRE DE 2010", PL(-0.4, 0.4, 2.6, 3.4));
        V.grade(ctx, { warm: 0.2, floorA: 0.4, cool: 0.2 });
        dip(P(14.1, 14.7));
      } else if (shot === 1) {
        // uno por uno: la cápsula sube y baja; el contador
        const cam = { x: 0, y: 0, z: K([[14.7, 1.0], [20.9, 1.05]]), fx: 960, fy: 866 };
        const [hor, hor2] = desertSky(0.08, 860);
        V.camLayer(ctx, cam, 0.25, () => { V.range(ctx, { base: 846, amp: 200, freq: 0.0014, seed: 41, col: [20, 16, 24], colB: [10, 8, 14], rim: [150, 140, 170], rimA: 0.2, sunX: 800 }); });
        V.camLayer(ctx, cam, 1.0, () => { V.ground(ctx, { y: 866, amp: 6, seed: 81, col: [18, 14, 15], colB: [0, 0, 0] });
          // la polea sobre el pozo
          ctx.strokeStyle = "#060507"; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(860, 866); ctx.lineTo(940, 470); ctx.lineTo(980, 470); ctx.lineTo(1060, 866); ctx.stroke(); ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(960, 470, 30, 0, 6.283); ctx.stroke();
          C.glow(ctx, 960, 866, 260, [255, 200, 140], 0.3);
          const cyc = ((T - 15.0) / 2.6) % 1, up = Math.sin(Math.min(cyc, 1) * 3.14); ctx.save(); ctx.beginPath(); ctx.rect(-1000, -1000, 4000, 1866); ctx.clip(); capsule(960, 866 + (1 - up) * 200, 1.2, 1, { glow: up, cable: 470 }); ctx.restore();
          const n = Math.min(32, Math.floor(C.clamp((T - 15.0) / 5.4) * 32) + 1); label(n + " / 33", 960, 360, 30, [255, 226, 190], PL(15.0, 15.6, 20.2, 20.9));
          for (let k = 0; k < 4; k++) V.figure(ctx, 640 - k * 60 + (k > 1 ? 840 : 0), 866, 210 - k * 6, { t: T, flip: k > 1, look: 0.2, coat: "jacket", build: 1.1, fill: "#030305", rim: [200, 180, 200], rimA: 0.4, light: 1, seed: 70 + k }); });
        tag("≈ 15 MINUTOS POR VIAJE", 404, 20, [236, 222, 204], PL(17.6, 18.4, 20.2, 20.9));
        V.motes(ctx, T, { n: 50, alpha: 0.4, cam: cam, seed: 71 });
        V.grade(ctx, { warm: 0.2, sun: [960, 800], floorA: 0.55, cool: 0.35 });
        dip(1 - P(14.7, 15.3)); dip(P(20.3, 20.9));
      } else if (shot === 2) {
        // Urzúa, solo en el refugio, espera a que todos estén arriba
        const cam = { x: K([[20.9, 30], [30.6, -10]]), y: 0, z: K([[20.9, 1.0], [30.6, 1.12]]), fx: 960, fy: 866 }, gone = P(21.0, 26.0);
        refugeRoom(cam, 0.65, { glows: [[960, 620, 520]], ceil: 230 });
        V.camLayer(ctx, cam, 1.0, () => { const enter = P(28.4, 30.2);
          // el pozo con la cápsula a la derecha
          ctx.fillStyle = "#020203"; ctx.fillRect(1224, -200, 32, 900); capsule(1240, 866, 1.5, 1, { glow: 0.6 + 0.4 * enter });
          // los últimos se van (las lámparas se apagan una por una)
          for (let k = 0; k < 3; k++) miner(560 + k * 110, 866, 200, { flip: false, lamp: 0.8 * (1 - P(21.2 + k * 1.4, 22.2 + k * 1.4)), rim: [255, 196, 136], rimA: 0.4 * (1 - P(21.2 + k * 1.4, 22.2 + k * 1.4)), alpha: 1 - P(21.4 + k * 1.4, 22.4 + k * 1.4), seed: 90 + k });
          const ux = C.lerp(900, 1130, enter); miner(ux, 866, 320, { look: 0.15 + 0.4 * PL(26, 27, 28, 28.6), hunch: 0.1, lamp: 1, rim: [255, 206, 150], rimA: 0.85, glow: 0.3, seed: 1.1, walk: enter > 0.01 && enter < 0.99 ? (ux - 900) / (320 / 180 * 22.3) : null }); });
        V.motes(ctx, T, { n: 110, alpha: 0.5, cam: cam, seed: 73 });
        V.grade(ctx, { warm: 0.35, sun: [1100, 600], floorA: 0.6, cool: 0.25 });
        tag("EL ÚLTIMO: LUIS URZÚA", 360, 26, [255, 226, 190], PL(21.4, 22.2, 25.6, 26.4));
        dip(1 - P(20.9, 21.5)); dip(P(30.0, 30.6));
      } else {
        // arriba, de noche: la cápsula llega con él; las luces de todos
        const cam = { x: K([[30.6, -20], [41.2, 20]]), y: 0, z: K([[30.6, 1.1], [41.2, 1.0]]), fx: 960, fy: 866 }, arr = P(30.8, 33.0), dawn = P(33, 41);
        const [hor, hor2] = desertSky(0.1 + 0.5 * dawn, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1500, C.lerp(900, 820, dawn)); V.sun(ctx, sx, sy, 22, 0.6 * dawn);
        V.camLayer(ctx, cam, 0.25, () => { V.range(ctx, { base: 846, amp: 200, freq: 0.0014, seed: 41, col: C.mixc(hor, [24, 18, 26], 0.7), colB: [12, 10, 16], rim: hor2, rimA: 0.3, sunX: sx }); });
        V.camLayer(ctx, cam, 1.0, () => { V.ground(ctx, { y: 866, amp: 6, seed: 83, col: [18, 14, 15], colB: [0, 0, 0], rim: hor2, rimA: 0.35, sunX: sx });
          C.glow(ctx, 960, 820, 320, [255, 200, 140], 0.35 * arr);
          capsule(1140, 866, 1.25, 1 - P(34, 35), { glow: 1 });
          const ux = C.lerp(1100, 960, P(33.0, 35.2)); miner(ux, 866, 320, { flip: true, look: 0.25, lamp: 0.9 * (1 - dawn * 0.5), rim: hor2, rimA: 0.85, light: 1, glow: 0.35, seed: 1.1, alpha: P(32.4, 33.2), walk: T > 33 && T < 35.2 ? (1100 - ux) / (320 / 180 * 22.3) : null });
          for (let i = 0; i < 12; i++) { const x = i < 6 ? 480 + i * 60 : 1260 + (i - 6) * 40, h = 180 + hsh(i) * 30; V.figure(ctx, x, 866, h - (i < 6 ? 0 : 30), { t: T, flip: i >= 6, look: 0.1, coat: "jacket", build: 1.08, fill: "#030305", rim: hor2, rimA: 0.5, light: i < 6 ? 1 : -1, seed: 100 + i }); } });
        label("13 DE OCTUBRE DE 2010  ·  DÍA 69", 960, 360, 24, [236, 222, 204], PL(30.8, 31.6, 34.6, 35.4));
        V.motes(ctx, T, { n: 60, alpha: 0.45 * dawn, cam: cam, seed: 75 });
        V.grade(ctx, { warm: 0.5 * dawn, sun: [sx, sy], floorA: 0.6, cool: 0.3 - 0.15 * dawn });
        dip(1 - P(30.6, 31.2));
      }
"""

# ---------------------------------------------------------------- CH6 cierre: las cinco ideas en el corte; millones de luces; los 33 al amanecer sobre la montaña
ST6 = """
      const shot = T < 12.0 ? 0 : (T < 21.8 ? 1 : 2);
      if (shot === 0) {
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [12, 1.04]]), fx: 960, fy: 600 };
        const [hor, hor2] = desertSky(0.3, 360);
        const surf = section(cam, hor, hor2, { ySurf: 330, ref: [1060, 790], lit: 1, dots: 1, fall: 0.6 });
        V.camLayer(ctx, cam, 1.0, () => { const pts = curve(1060, 760, 1040, surf(1040) + 4, -30, 40); glowLine(pts, 1.6, [255, 214, 160], 0.85, P(0, 11));
          const W5 = [["ELIGE EL ORDEN", 0.0], ["REPARTE LO POCO", 3.0], ["SIGUE INTENTANDO", 4.7], ["HAZ UNA SEÑAL", 6.4], ["NO TE VAYAS HASTA QUE TODOS ESTÉN A SALVO", 8.2]];
          W5.forEach(([w, t0], i) => { const p = pts[Math.round((i + 0.5) / 5 * 34)], a = PL(t0, t0 + 0.6, 11.2, 12); node(p[0], p[1], 4, [255, 214, 150], a); if (i < 4) label(w, p[0] + (i % 2 ? 170 : -170), p[1], 16, [255, 226, 190], a); else { label("NO TE VAYAS HASTA QUE", p[0], p[1] - 58, 16, [255, 226, 190], a); label("TODOS ESTÉN A SALVO", p[0], p[1] - 34, 16, [255, 226, 190], a); } }); });
        V.grade(ctx, { warm: 0.2, floorA: 0.4, cool: 0.2 });
        dip(P(11.4, 12.0));
      } else if (shot === 1) {
        // millones de personas lo vieron en vivo: luces de pantallas por todo el horizonte
        const cam = { x: K([[12, -30], [21.8, 30]]), y: 0, z: K([[12, 1.0], [21.8, 1.08]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, [3, 4, 12]], [0.7, [12, 14, 30]], [1, [40, 36, 52]]], 0, 860);
        D.stars(ctx, T, 0.8, 91, 260, 700, 0.001);
        V.camLayer(ctx, cam, 0.3, () => { const r = C.rng(93); for (let i = 0; i < 260; i++) { const x = -300 + r() * 2520, y = 700 + Math.pow(r(), 1.5) * 150; ctx.fillStyle = C.rgba(r() > 0.5 ? [170, 200, 255] : [255, 210, 160], (0.3 + 0.5 * r()) * P(16.4 + r() * 2, 17.4 + r() * 2)); ctx.fillRect(x, y, 2 + r() * 3, 1.5 + r() * 2); }
          V.range(ctx, { base: 860, amp: 40, freq: 0.002, seed: 95, col: [12, 10, 14], colB: [6, 5, 8] }); });
        V.camLayer(ctx, cam, 1.0, () => { V.ground(ctx, { y: 866, amp: 6, seed: 97, col: [10, 9, 11], colB: [0, 0, 0] });
          for (let i = 0; i < 5; i++) { const x = 640 + i * 160, h = [190, 260, 300, 240, 200][i]; V.figure(ctx, x, 866, h, { t: T, look: 0.3, flip: i > 2, hair: ["short", "long", "short", "bun", "short"][i], coat: i % 2 ? "long" : "jacket", build: 1.05, fill: "#020203", rim: [170, 190, 240], rimA: 0.6, light: i > 2 ? -1 : 1, glow: 0.15, seed: 120 + i });
            C.glow(ctx, x + (i > 2 ? -30 : 30), 866 - h * 0.5, 50, [170, 200, 255], 0.35); } });
        tag("DE 19 A 63 AÑOS", 360, 28, [236, 222, 204], PL(12.6, 13.4, 15.8, 16.4));
        V.grade(ctx, { warm: 0, floorA: 0.6, cool: 0.4 });
        dip(1 - P(12.0, 12.6)); dip(P(21.2, 21.8));
      } else {
        // amanecer en el desierto: los 33 de pie sobre la montaña
        const dawn = P(21.8, 28), cam = { x: K([[21.8, -20], [34.8, 20]]), y: 0, z: K([[21.8, 1.1], [34.8, 1.0]]), fx: 960, fy: 866 };
        const [hor, hor2] = desertSky(0.4 + 0.6 * dawn, 860);
        const [sx, sy] = V.proj(cam, 0.05, 960, C.lerp(880, 720, dawn)); V.sun(ctx, sx, sy, 32, 1);
        V.rays(ctx, sx, sy, T, 0.55 * dawn, { n: 26, col: [255, 204, 146], seed: 41 });
        V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: 820, amp: 120, freq: 0.0016, seed: 4, col: C.mixc(hor, [70, 56, 70], 0.5), colB: C.mixc(hor, [36, 28, 40], 0.65), rim: hor2, rimA: 0.4, sunX: sx }); V.haze(ctx, 820, 70, hor, 0.45); });
        V.camLayer(ctx, cam, 1.0, () => { const ridgeY = (x) => 866 - 40 * Math.exp(-Math.pow((x - 960) / 700, 2)) + 5 * V.fbm(x * 0.01, 3, 3);
          ctx.save(); ctx.beginPath(); ctx.moveTo(-400, 1300); for (let x = -400; x <= 2400; x += 8) ctx.lineTo(x, ridgeY(x)); ctx.lineTo(2400, 1300); ctx.closePath(); ctx.fillStyle = "#0b0809"; ctx.fill();
          ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(hor2, 0.55); ctx.lineWidth = 2; ctx.stroke(); ctx.restore();
          for (let i = 0; i < 33; i++) { const x = 476 + i * 30 + (hsh(i) - 0.5) * 8, h = 150 + hsh(i + 3) * 36 + (i === 16 ? 30 : 0), far = i % 2;
            V.figure(ctx, x, ridgeY(x) + 2 - far * 4, h - far * 12, { t: T, flip: i > 16, coat: "jacket", build: 1.05 + hsh(i) * 0.15, fill: far ? "#0b090c" : "#030305", rim: hor2, rimA: 0.6, light: i > 16 ? -1 : 1, glow: 0.12, seed: i * 1.3 }); } });
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 89 });
        V.grade(ctx, { warm: 0.75, sun: [sx, sy], floorA: 0.55, cool: 0.12 });
        // aviso educativo en pantalla (P4), cuando ya terminó la voz
        const av = PL(30.6, 31.3, 33.4, 33.9);
        if (av > 0.01) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const bd = ctx.createLinearGradient(0, 800, 0, 920); bd.addColorStop(0, "rgba(0,0,0,0)"); bd.addColorStop(0.5, `rgba(0,0,0,${0.6 * av})`); bd.addColorStop(1, "rgba(0,0,0,0)"); ctx.fillStyle = bd; ctx.fillRect(0, 800, W, 120); ctx.font = "400 26px Inter, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.shadowColor = "rgba(0,0,0,0.95)"; ctx.shadowBlur = 12;
          ctx.fillStyle = C.rgba([255, 255, 255], 0.7 * av); ctx.fillText("Contenido educativo. No sustituye la orientación de un profesional.", 960, 860); ctx.restore(); }
        dip(1 - P(21.8, 22.5));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("2010: los 33<br>bajo la montaña", 0.6, 7.0, "font-size:100px", "kick", "QUIET MIND")],
    1: [("I · El derrumbe", 0.0, 6.6, "font-size:84px; color:#f3e6d6", None, None),
        ("Cuando todo se derrumba,<br>el orden que eliges también es un refugio.", 37.0, None, "font-size:70px; color:#fff0d8", None, None)],
    2: [("II · Dos cucharadas", 0.0, 6.6, "font-size:84px; color:#f3e6d6", None, None),
        ("Resistir no es tener más.<br>Es saber repartir lo poco.", 29.9, None, "font-size:80px; color:#fff0d8", None, None)],
    3: [("III · Siete intentos", 0.0, 6.6, "font-size:84px; color:#f3e6d6", None, None),
        ("Siete intentos fallidos<br>no son un fracaso.", 35.8, None, "font-size:84px; color:#fff0d8", None, None)],
    4: [("IV · Estamos bien", 0.0, 6.6, "font-size:84px; color:#f3e6d6", None, None),
        ("Nadie puede ayudarte<br>si no sabe que sigues ahí.", 33.3, None, "font-size:82px; color:#fff0d8", None, None)],
    5: [("V · El último en salir", 0.0, 6.6, "font-size:84px; color:#f3e6d6", None, None),
        ("Un líder no es el primero en salvarse.<br>Es el último en irse.", 35.5, None, "font-size:72px; color:#fff0d8", None, None)],
    6: [("La montaña los tuvo 69 días.", 22.2, 25.4, "font-size:84px; color:#fff1de", None, None),
        ("Nadie sale solo<br>del fondo.", 28.0, None, "font-size:100px; color:#fff1de", "kick", "QUIET MIND")],
}
END_T = 30.4   # en el cierre, los títulos se van antes del aviso educativo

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

# align.py junta mal una frase del cap. IV (se corrigió en timing.json); aquí no hace falta _fix.
_fix = {}
CUES = [(a, b, _fix.get(t, t)) for a, b, t in _T['cues']]
