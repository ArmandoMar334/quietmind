# L18 · "5 cosas que la naturaleza le hace a tu mente" · plantilla P6 (lo que dice la ciencia) · estética v2, 30 fps
# Mundo: la mente como un nudo de luz que da vueltas sobre la cabeza (frío, enredado) y que se suelta en la naturaleza
# (cálido, un aro tranquilo). Cada hallazgo con su paisaje: robles junto a la avenida (Bratman 2015), la ventana con
# árboles y la pared de ladrillo (Ulrich 1984), veinte mil luces y las dos horas (White 2019), los eucaliptos altísimos
# y el cielo de noche (Piff 2015), el arboreto y la ciudad que jala la atención (Berman 2008). Personaje y objeto clave
# dentro de x 460–1460 y 300–880. Fuentes: ver fuentes.md. Aviso educativo en pantalla al cierre (P6).
import json as _json
_T = _json.load(open('/home/claude/vL18/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, B = window.BOS, V = window.V2, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const PL = (a, b, c, d) => P(a, b) * (1 - P(c, d));
      const K = (k) => D.keys(k, T);
      const hsh = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
      const WARM = [255, 190, 120], WARM2 = [255, 226, 172], COLD = [150, 182, 255], COLD2 = [196, 214, 255];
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
      // ---- el nudo de la mente: tg 1 = enredado y frío; 0 = aro tranquilo y cálido. (cx, cy) = centro, r = radio
      const knot = (cx, cy, r, tg, a) => { if (a <= 0.01) return; const pts = [], n = 150, ph = T * (0.5 + 0.9 * tg);
        for (let i = 0; i <= n; i++) { const u = i / n * 6.2832;
          const sx = Math.cos(u + T * 0.35) * r * 1.3, sy = Math.sin(u + T * 0.35) * r * 0.36;
          const tx = r * (Math.sin(3 * u + ph) * 0.85 + Math.sin(7 * u - ph * 1.3) * 0.38), ty = r * (Math.sin(4 * u - ph * 0.8) * 0.62 + Math.cos(9 * u + ph) * 0.3);
          pts.push([cx + C.lerp(sx, tx, tg), cy + C.lerp(sy, ty, tg)]); }
        glowLine(pts, 1.5 + 0.7 * tg, C.mixc(WARM2, COLD, tg), a * (0.55 + 0.35 * tg), 1); };
      const headKnot = (x, y, h, tg, a) => knot(x + h * 0.02, y - h * 1.06, h * 0.13, tg, a);
      // ---- suelo con borde orgánico. Devuelve yAt
      const field = (y0, colTop, colBot, o) => { o = o || {}; const yAt = (x) => y0 + (o.amp ?? 4) * V.fbm(x * 0.004, o.seed || 5, 3);
        ctx.save(); ctx.beginPath(); ctx.moveTo(-800, H + 700); for (let x = -800; x <= W + 800; x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(W + 800, H + 700); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0, 0, y0 + (o.depth || 260)); g.addColorStop(0, C.rgba(colTop, 1)); g.addColorStop(1, C.rgba(colBot, 1)); ctx.fillStyle = g; ctx.fill();
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 1.6; ctx.beginPath(); for (let x = -800; x <= W + 800; x += 10) x === -800 ? ctx.moveTo(x, yAt(x)) : ctx.lineTo(x, yAt(x)); ctx.stroke(); }
        ctx.restore(); return yAt; };
      // ---- roble (copa ancha) y eucalipto (tronco altísimo)
      const oak = (x, y, h, o) => { o = o || {}; B.tree(ctx, x, y, h, { fill: o.fill || "#050605", rim: o.rim, rimA: o.rimA || 0, seed: o.seed || 3, crown: o.crown || 0.42, w: h * 0.09, bend: o.bend || 0, sway: Math.sin(T * 0.7 + x * 0.01) * 0.6, col: o.col, colA: o.colA || 0 }); };
      const euc = (x, y, h, o) => { o = o || {}; const bend = o.bend || 0; B.trunk(ctx, x, y, h, o.w || 34, bend, o.fill || "#07070a", o.rim, o.rimA || 0);
        if ((o.bark || 0) > 0.01) { const [tx] = B.spine(x, y, h, bend, 0.5); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([230, 220, 200], o.bark * 0.16); ctx.lineWidth = (o.w || 34) * 0.18;
          ctx.beginPath(); ctx.moveTo(x - (o.w || 34) * 0.15, y); ctx.quadraticCurveTo(tx - (o.w || 34) * 0.1, y - h * 0.5, B.spine(x, y, h, bend, 0.95)[0] - 3, y - h * 0.95); ctx.stroke(); ctx.restore(); }
        for (let k = 0; k < 3; k++) { const s = 0.78 + k * 0.1, [px, py] = B.spine(x, y, h, bend, s); B.crown(ctx, px + (k - 1) * 40, py, (o.cr || 120) * (1 - k * 0.15), (o.seed || 5) + k, o.fill || "#07070a", o.rim, (o.rimA || 0) * 0.6, Math.sin(T * 0.5 + x) * 0.5); } };
      // ---- ciudad: edificios con ventanas
      const city = (y0, x0, x1, sd, col, winA, o) => { o = o || {}; const r = C.rng(sd); let x = x0; ctx.save();
        while (x < x1) { const w = 70 + r() * 120, h = (o.h || 240) * (0.45 + r()); if (o.skip && o.skip(x, w)) { x += w + 6; continue; } ctx.fillStyle = col; ctx.fillRect(x, y0 - h, w, h);
          if ((o.rimA || 0) > 0.01) { ctx.fillStyle = C.rgba(o.rim, o.rimA); ctx.fillRect(x + w - 2, y0 - h, 2, h); }
          if (winA > 0.01) for (let yy = y0 - h + 16; yy < y0 - 16; yy += 24) for (let xx = x + 10; xx < x + w - 14; xx += 19) { const v = hsh(xx * 0.37 + yy * 1.31 + sd * 7.1);
            if (v < 0.42) { const bl = o.blink ? (0.6 + 0.4 * Math.sin(T * (2 + v * 9) + v * 40)) : 1; ctx.fillStyle = C.rgba(v < 0.1 ? [255, 206, 140] : [150, 190, 255], winA * (0.3 + 0.6 * v) * bl); ctx.fillRect(xx, yy, 8, 11); } }
          x += w + 5 + r() * 12; }
        ctx.restore(); };
      // ---- tráfico: luces que pasan sobre y (x0..x1)
      const traffic = (y, x0, x1, n, a, sd) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; const span = x1 - x0;
        for (let i = 0; i < n; i++) { const dir = i % 2 ? 1 : -1, sp = 180 + hsh(i + sd) * 260, x = x0 + ((((hsh(i * 3 + sd) * span + dir * T * sp) % span) + span) % span), yy = y + (dir > 0 ? 8 : -4);
          const col = dir > 0 ? [255, 90, 70] : [255, 240, 210], L = 50 + 40 * hsh(i + 2);
          const g = ctx.createLinearGradient(x, 0, x - dir * L, 0); g.addColorStop(0, C.rgba(col, a)); g.addColorStop(1, C.rgba(col, 0)); ctx.fillStyle = g; ctx.fillRect(Math.min(x, x - dir * L), yy - 2, L, 4);
          C.glow(ctx, x, yy, 16, col, 0.5 * a); }
        ctx.restore(); };
      // ---- interiores
      const room = (top, bot, floorY) => { const g = ctx.createLinearGradient(0, 0, 0, floorY); g.addColorStop(0, C.rgba(top, 1)); g.addColorStop(1, C.rgba(bot, 1)); ctx.fillStyle = g; ctx.fillRect(-600, -400, W + 1200, floorY + 400);
        ctx.fillStyle = "#050404"; ctx.fillRect(-600, floorY, W + 1200, H + 400 - floorY); };
      const frame = (x, y, w, h, o) => { o = o || {}; ctx.save(); ctx.strokeStyle = o.col || "#0b0908"; ctx.lineWidth = o.lw || 20; ctx.strokeRect(x - w / 2, y - h, w, h); ctx.lineWidth = (o.lw || 20) * 0.5;
        ctx.beginPath(); ctx.moveTo(x, y - h); ctx.lineTo(x, y); ctx.moveTo(x - w / 2, y - h * 0.52); ctx.lineTo(x + w / 2, y - h * 0.52); ctx.stroke();
        ctx.fillStyle = o.col || "#0b0908"; ctx.fillRect(x - w / 2 - 30, y, w + 60, 16); ctx.restore(); };
      const clipRect = (x, y, w, h, fn) => { ctx.save(); ctx.beginPath(); ctx.rect(x - w / 2, y - h, w, h); ctx.clip(); fn(); ctx.restore(); };
      const bricks = (x0, y0, w, h, col, a) => { if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = C.rgba(C.mixc(col, [0, 0, 0], 0.5), 1); ctx.fillRect(x0, y0, w, h);
        const bw = 64, bh = 26; for (let j = 0; j * bh < h; j++) for (let i = -1; i * bw < w; i++) { const xx = x0 + i * bw + (j % 2 ? bw / 2 : 0), v = hsh(i * 13 + j * 7);
          ctx.fillStyle = C.rgba(C.mixc(col, [20, 12, 10], 0.25 + 0.35 * v), 1); ctx.fillRect(xx + 2, y0 + j * bh + 2, bw - 4, bh - 4); } ctx.restore(); };
      const screen = (x, y, w, h, a, o) => { if (a <= 0.01) return; o = o || {}; ctx.save(); ctx.globalAlpha *= a; C.glow(ctx, x, y - h / 2, w * 1.3, COLD, 0.35);
        ctx.fillStyle = "rgba(40,56,90,0.95)"; ctx.fillRect(x - w / 2, y - h, w, h); ctx.fillStyle = "rgba(120,150,210,0.5)";
        for (let k = 0; k < (o.lines || 8); k++) { const ly = y - h + 18 + k * (h - 30) / (o.lines || 8), lw = (w - 40) * (0.4 + 0.55 * hsh(k + (o.seed || 1))); ctx.fillRect(x - w / 2 + 20, ly, lw, 5); }
        ctx.strokeStyle = "rgba(170,190,240,0.5)"; ctx.lineWidth = 2; ctx.strokeRect(x - w / 2, y - h, w, h); ctx.restore(); };
      const bed = (x, y, s, fill) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = fill || "#07060a";
        ctx.fillRect(-150, -70, 300, 26); ctx.fillRect(-150, -44, 10, 44); ctx.fillRect(140, -44, 10, 44); ctx.fillRect(-160, -130, 14, 130);
        ctx.beginPath(); ctx.ellipse(-110, -80, 30, 13, 0, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.ellipse(-80, -90, 22, 18, 0, 0, 6.283); ctx.fill();
        ctx.beginPath(); ctx.moveTo(-70, -70); ctx.quadraticCurveTo(-40, -100, 20, -92); ctx.quadraticCurveTo(100, -88, 140, -74); ctx.lineTo(140, -70); ctx.closePath(); ctx.fill(); ctx.restore(); };
      const plant = (x, y, s, g, rim, rimA) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = "#0b0807"; ctx.beginPath(); ctx.moveTo(-34, -60); ctx.lineTo(34, -60); ctx.lineTo(26, 0); ctx.lineTo(-26, 0); ctx.closePath(); ctx.fill();
        for (let k = 0; k < 9; k++) { const an = -Math.PI / 2 + (k - 4) * 0.32 + Math.sin(T * 0.8 + k) * 0.04, L = (70 + 40 * hsh(k + 3)) * (0.5 + 0.5 * g);
          ctx.save(); ctx.translate(0, -58); ctx.rotate(an + Math.PI / 2); ctx.fillStyle = "#0a120b"; ctx.beginPath(); ctx.ellipse(0, -L / 2, 11, L / 2, 0, 0, 6.283); ctx.fill();
          if ((rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.ellipse(0, -L / 2, 11, L / 2, 0, -1.4, 1.4); ctx.stroke(); } ctx.restore(); }
        ctx.restore(); };
      const doorway = (x, y, w, h, open, a) => { ctx.save(); ctx.fillStyle = "#020202"; ctx.fillRect(x - w / 2 - 14, y - h - 14, w + 28, h + 14);
        if (open > 0.01) { ctx.save(); ctx.beginPath(); ctx.rect(x - w / 2, y - h, w * open, h); ctx.clip(); const g = ctx.createLinearGradient(0, y - h, 0, y); g.addColorStop(0, "rgb(255,214,160)"); g.addColorStop(1, "rgb(255,168,96)"); ctx.fillStyle = g; ctx.fillRect(x - w / 2, y - h, w, h); ctx.restore();
          ctx.save(); ctx.globalCompositeOperation = "lighter"; const sp = ctx.createLinearGradient(0, y, 0, y + 200); sp.addColorStop(0, C.rgba([255, 200, 130], 0.45 * open * a)); sp.addColorStop(1, "rgba(255,200,130,0)"); ctx.fillStyle = sp;
          ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.lineTo(x - w / 2 + w * open, y); ctx.lineTo(x + w * 1.6 * open, y + 220); ctx.lineTo(x - w * 1.4, y + 220); ctx.closePath(); ctx.fill(); ctx.restore(); C.glow(ctx, x, y - h / 2, w * 2.2, WARM, 0.5 * open * a); }
        ctx.fillStyle = "#0a0807"; ctx.fillRect(x - w / 2 + w * open, y - h, Math.max(0, w * (1 - open)), h); ctx.restore(); };
      // ---- río (banda con brillos) y banca
      const river = (y, h, col, a) => { ctx.save(); const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, C.rgba(col, 0.9 * a)); g.addColorStop(1, C.rgba(C.mixc(col, [0, 0, 0], 0.7), a)); ctx.fillStyle = g;
        ctx.beginPath(); ctx.moveTo(-600, y); for (let x = -600; x <= W + 600; x += 20) ctx.lineTo(x, y + 3 * Math.sin(x * 0.01 + T)); ctx.lineTo(W + 600, y + h); ctx.lineTo(-600, y + h); ctx.closePath(); ctx.fill();
        ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 70; i++) { const x = -400 + hsh(i) * (W + 800) + Math.sin(T * 0.6 + i) * 20, yy = y + 4 + hsh(i + 5) * (h - 8), tw = Math.max(0, Math.sin(T * 2 + i * 3));
          ctx.fillStyle = C.rgba(WARM2, 0.5 * a * tw); ctx.fillRect(x, yy, 14 + 20 * hsh(i + 2), 2); } ctx.restore(); };
      const bench = (x, y, s) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = "#060505"; ctx.fillRect(-90, -44, 180, 10); ctx.fillRect(-90, -84, 180, 9); ctx.fillRect(-90, -64, 180, 8);
        ctx.fillRect(-80, -34, 8, 34); ctx.fillRect(72, -34, 8, 34); ctx.fillRect(-84, -84, 7, 50); ctx.fillRect(77, -84, 7, 50); ctx.restore(); };
      // ---- arco de luz (anillo que se llena)
      const ring = (cx, cy, r, f, col, a, w) => { if (a <= 0.01) return; const pts = []; for (let k = 0; k <= 120; k++) { const an = -Math.PI / 2 + k / 120 * 6.2832; pts.push([cx + Math.cos(an) * r, cy + Math.sin(an) * r]); }
        glowLine(pts, w || 2, [120, 120, 140], 0.25 * a, 1); if (f > 0.005) glowLine(pts, (w || 2) * 1.8, col, a, f); };
      // ---- mañana: cielo + cordillera + línea de árboles (escena exterior estándar). up 0..1
      const outside = (cam, up, sunX, sunY, sd, o) => { o = o || {}; const hor = C.mixc(o.h0 || [214, 132, 104], o.h1 || [252, 172, 106], up), hor2 = C.mixc(o.g0 || [255, 190, 140], o.g1 || [255, 228, 172], up);
        V.sky(ctx, [[0, C.mixc([8, 10, 24], [18, 22, 48], up)], [0.5, C.mixc([44, 38, 64], [96, 72, 98], up)], [0.8, hor], [1, hor2]], 0, 860);
        if (o.stars) D.stars(ctx, T, o.stars, sd + 3, 220, 600, 0.002);
        const [sx, sy] = V.proj(cam, 0.05, sunX, sunY); V.sun(ctx, sx, sy, 24, 0.55 + 0.45 * up); V.rays(ctx, sx, sy, T, 0.25 + 0.35 * up, { n: 24, col: [255, 210, 150], seed: sd });
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: o.amp || 110, freq: 0.002, seed: sd + 11, col: C.mixc(hor, [50, 40, 62], 0.5), colB: C.mixc(hor, [34, 28, 44], 0.65), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, 840, 80, hor, 0.42); });
        if (!o.noTrees) V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 860, col: C.mixc(hor, [8, 7, 12], 0.86), h: 48, seed: sd + 5, win: 0 }); V.haze(ctx, 860, 30, hor, 0.25); });
        return { hor, hor2, sx, sy }; };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: el cuarto de noche y el nudo; la puerta (salir); afuera, el nudo se suelta; las cinco luces
ST0 = """
      const shot = T < 11.9 ? 0 : (T < 26.6 ? 1 : 2);
      if (shot === 0) {
        // de noche, adentro: pantallas, pendientes, el nudo frío sobre tu cabeza; al decir "salir" (10.7) la puerta se abre
        const op = P(10.4, 11.9), cam = { x: K([[-1, 60], [11.9, -20]]), y: 0, z: K([[-1, 1.18], [11.9, 1.04]]), fx: 960, fy: 760 };
        V.camLayer(ctx, cam, 1.0, () => { room([10, 12, 22], [20, 22, 34], 866);
          clipRect(1420, 760, 300, 420, () => { V.sky(ctx, [[0, [6, 8, 18]], [1, [24, 26, 44]]], 300, 760); city(760, 1240, 1600, 7, "#05060c", 0.9, { h: 260 }); }); frame(1420, 760, 300, 420);
          screen(640, 700, 300, 190, 1, { seed: 3 }); screen(560, 470, 150, 96, 0.8 * PL(2.2, 3.0, 99, 100), { seed: 7, lines: 4 }); screen(760, 430, 140, 90, 0.8 * PL(3.8, 4.6, 99, 100), { seed: 9, lines: 4 });
          ctx.fillStyle = "#08070a"; ctx.fillRect(470, 700, 340, 18); ctx.fillRect(490, 718, 12, 148); ctx.fillRect(778, 718, 12, 148);
          doorway(1110, 866, 170, 380, op, 1);
          V.longShadow(ctx, 960, 866, 220, 0.5, 1);
          fig(960, 866, 320, { flip: true, hunch: 0.7 * (1 - op), look: -0.1 + 0.2 * op, pockets: 0.6, coat: "jacket", build: 1.06, fill: "#040307", rim: C.mixc(COLD2, WARM2, op), rimA: 0.55, light: op > 0.5 ? 1 : -1, glow: 0.15, seed: 1.3 });
          headKnot(960, 866, 320, 1, P(0.2, 1.6)); });
        V.motes(ctx, T, { n: 40, alpha: 0.25, cam: cam, seed: 11, col: [180, 200, 255] });
        V.grade(ctx, { warm: 0.4 * op, sun: [1110, 680], floorA: 0.55, cool: 0.45 * (1 - op) });
        dip(P(11.3, 11.9));
      } else if (shot === 1) {
        // afuera, al amanecer: caminas hacia el pasto; el nudo se suelta poco a poco; miras el cielo (19–21)
        const up = P(11.9, 26), wk = P(12.0, 20.0), cam = { x: K([[11.9, -40], [26.6, 40]]), y: 0, z: K([[11.9, 1.0], [26.6, 1.1]]), fx: 960, fy: 866 };
        const L = outside(cam, up, 1460, C.lerp(860, 760, up), 21);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 13, 14], [3, 3, 4], { seed: 5, rim: L.hor2, rimA: 0.45 });
          oak(1420, yG(1420) + 4, 420, { rim: L.hor2, rimA: 0.35, seed: 4 }); oak(420, yG(420) + 4, 360, { rim: L.hor2, rimA: 0.25, seed: 8 });
          V.grass(ctx, T, yG, -300, 2200, { n: 120, seed: 21, h: 16, col: "#0a0808" });
          const x = 720 + wk * 260; V.longShadow(ctx, x, 866, 260, 0.5, -1);
          fig(x, 866, 310, { walk: wk > 0.001 && wk < 0.999 ? (x - 720) / (310 / 180 * 22.3) : null, look: 0.6 * PL(18.6, 20.4, 23.8, 25.4), coat: "jacket", build: 1.06, fill: "#040305", rim: L.hor2, rimA: 0.75, light: 1, glow: 0.25, seed: 1.3 });
          headKnot(x, 866, 310, 1 - P(13.5, 24.5), 1); });
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 13 });
        V.grade(ctx, { warm: 0.45 + 0.3 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.2 });
        dip(1 - P(11.9, 12.6)); dip(P(26.0, 26.6));
      } else {
        // el valle entero: un camino con cinco luces que se encienden; tú al principio del camino
        const cam = { x: 0, y: K([[26.6, 0], [35, -10]]), z: K([[26.6, 1.12], [35, 1.0]]), fx: 960, fy: 866 };
        const L = outside(cam, 1, 1500, 760, 23);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 13, 14], [3, 3, 4], { seed: 7, rim: L.hor2, rimA: 0.5 });
          const pts = curve(860, 868, 1560, 850, 30, 40); glowLine(pts, 2.2, WARM2, 0.5, P(27, 30));
          for (let k = 0; k < 5; k++) { const p = pts[8 + k * 7], a = P(27.2 + k * 0.45, 27.8 + k * 0.45); C.glow(ctx, p[0], p[1] - 6, 40, WARM, 0.7 * a); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(WARM2, a); ctx.beginPath(); ctx.arc(p[0], p[1] - 6, 5, 0, 6.283); ctx.fill(); ctx.restore(); }
          oak(1240, yG(1240) + 4, 300, { rim: L.hor2, rimA: 0.35, seed: 11 });
          V.grass(ctx, T, yG, -300, 2200, { n: 110, seed: 25, h: 16, col: "#0a0808", skip: (x) => Math.abs(x - 760) < 60 });
          V.longShadow(ctx, 760, 866, 240, 0.5, -1);
          fig(760, 866, 300, { look: 0.15, coat: "jacket", build: 1.06, fill: "#040305", rim: L.hor2, rimA: 0.8, light: 1, glow: 0.3, seed: 1.3 });
          headKnot(760, 866, 300, 0, 0.7); });
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 17 });
        V.grade(ctx, { warm: 0.75, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 });
        dip(1 - P(26.6, 27.2));
      }
"""

# ---------------------------------------------------------------- CH1 caminar entre árboles (Bratman 2015): caminas con el nudo; robles vs avenida; el nudo se suelta
ST1 = """
      const shot = T < 13.2 ? 0 : (T < 29.4 ? 1 : 2);
      if (shot === 0) {
        // al atardecer frío: caminas en el pasto; el nudo da vueltas (las mismas vueltas, 7–13)
        const wk = P(-1, 13.2), cam = { x: K([[-1, -60], [13.2, 80]]), y: 0, z: K([[-1, 1.14], [13.2, 1.04]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.15, 1500, 850, 31, { h0: [170, 110, 110], g0: [230, 170, 150] });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [14, 12, 16], [3, 3, 5], { seed: 9, rim: L.hor2, rimA: 0.35 });
          oak(1500, yG(1500) + 4, 400, { rim: L.hor2, rimA: 0.25, seed: 14 }); oak(300, yG(300) + 4, 340, { rim: L.hor2, rimA: 0.2, seed: 15 });
          V.grass(ctx, T, yG, -300, 2300, { n: 130, seed: 29, h: 16, col: "#08070a" });
          const x = 760 + wk * 380; V.longShadow(ctx, x, 866, 260, 0.5, -1);
          fig(x, 866, 320, { walk: (x - 760) / (320 / 180 * 22.3), hunch: 0.45, coat: "long", build: 1.04, fill: "#040306", rim: L.hor2, rimA: 0.6, light: 1, glow: 0.15, seed: 2.1 });
          headKnot(x, 866, 320, 1, 1); });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 19 });
        V.grade(ctx, { warm: 0.3, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.35 });
        dip(P(12.6, 13.2));
      } else if (shot === 1) {
        // el experimento: a la izquierda el campo con robles; a la derecha la avenida con tráfico. Dos caminantes
        const cam = { x: 0, y: 0, z: K([[13.2, 1.06], [29.4, 1.0]]), fx: 960, fy: 866 };
        const split = 960, wk = P(18.6, 29.4);
        // izquierda: campo
        ctx.save(); ctx.beginPath(); ctx.rect(0, 0, split, H); ctx.clip();
        const L = outside(cam, 0.8, 380, 780, 33);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 11, rim: L.hor2, rimA: 0.5 });
          oak(260, yG(260) + 4, 330, { rim: L.hor2, rimA: 0.35, seed: 21 }); oak(880, yG(880) + 4, 260, { rim: L.hor2, rimA: 0.3, seed: 22 });
          V.grass(ctx, T, yG, -300, split + 100, { n: 70, seed: 31, h: 18, col: "#0a0808" });
          const x = 520 + wk * 160; V.longShadow(ctx, x, 866, 200, 0.5, -1);
          fig(x, 866, 270, { walk: wk > 0.001 && wk < 0.999 ? (x - 520) / (270 / 180 * 22.3) : null, coat: "jacket", hair: "long", build: 0.98, fill: "#040305", rim: L.hor2, rimA: 0.75, light: 1, glow: 0.25, seed: 3.3 }); });
        ctx.restore();
        // derecha: avenida
        ctx.save(); ctx.beginPath(); ctx.rect(split, 0, W - split, H); ctx.clip();
        V.sky(ctx, [[0, [8, 10, 22]], [0.6, [30, 30, 50]], [1, [70, 60, 76]]], 0, 860);
        V.camLayer(ctx, cam, 0.4, () => { city(840, split - 40, W + 200, 41, "#0b0c16", 0.6, { h: 380 }); });
        V.camLayer(ctx, cam, 1.0, () => { city(866, split - 20, W + 200, 43, "#05050a", 0.8, { h: 300, blink: true });
          ctx.fillStyle = "#0a0a0f"; ctx.fillRect(split, 866, W - split, 300); traffic(886, split - 100, W + 100, 22, 0.9, 5); traffic(850, split - 100, W + 100, 10, 0.5, 9);
          const x = 1200 + wk * 160; fig(x, 866, 270, { walk: wk > 0.001 && wk < 0.999 ? (x - 1200) / (270 / 180 * 22.3) : null, hunch: 0.3, coat: "long", build: 1.04, fill: "#030306", rim: COLD2, rimA: 0.5, light: -1, glow: 0.1, seed: 4.4 }); });
        ctx.restore();
        glowLine([[split, 180], [split, 1000]], 1.2, [255, 236, 210], 0.5, 1);
        tag("STANFORD  ·  2015", PL(13.6, 14.4, 18.4, 19.0)); tag("38 PERSONAS  ·  90 MIN", PL(19.0, 19.8, 28.6, 29.4));
        label("PASTO Y ROBLES", 480, 330, 24, [255, 226, 190], PL(23.0, 23.8, 28.6, 29.4)); label("AVENIDA CON TRÁFICO", 1440, 330, 24, [200, 214, 255], PL(25.8, 26.6, 28.6, 29.4));
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 23 });
        V.grade(ctx, { warm: 0.4, sun: [380, 780], floorA: 0.55, cool: 0.25 });
        dip(1 - P(13.2, 13.8)); dip(P(28.8, 29.4));
      } else {
        // al volver: tú entre robles al amanecer; el nudo se suelta (29.8–40); la avenida, a lo lejos, sigue igual; respiras (44–47)
        const up = P(29.4, 51), wk = P(29.6, 41.0), cam = { x: K([[29.4, 40], [52.4, -40]]), y: 0, z: K([[29.4, 1.0], [44, 1.08], [52.4, 1.14]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.4 + 0.6 * up, 1480, C.lerp(840, 720, up), 35);
        V.camLayer(ctx, cam, 0.55, () => { city(860, 1560, 2400, 47, C.rgba(C.mixc(L.hor, [8, 8, 14], 0.85), 1), 0.4, { h: 160 }); traffic(864, 1560, 2400, 8, 0.4 * PL(41, 42, 44, 45), 13); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 13, rim: L.hor2, rimA: 0.5 });
          oak(500, yG(500) + 4, 430, { rim: L.hor2, rimA: 0.35, seed: 25 }); oak(1380, yG(1380) + 4, 380, { rim: L.hor2, rimA: 0.35, seed: 26 });
          V.grass(ctx, T, yG, -300, 2300, { n: 140, seed: 33, h: 18, col: "#0a0808" });
          const x = 780 + wk * 200; V.longShadow(ctx, x, 866, 260, 0.5, -1);
          fig(x, 866, 320, { walk: wk > 0.001 && wk < 0.999 ? (x - 780) / (320 / 180 * 22.3) : null, hunch: 0.4 * (1 - P(32, 40)), look: 0.25 * P(44, 47), coat: "long", build: 1.04, fill: "#040306", rim: L.hor2, rimA: 0.8, light: 1, glow: 0.25 + 0.15 * up, seed: 2.1 });
          headKnot(x, 866, 320, 1 - P(31.0, 41.5), 1); });
        tag("MENOS VUELTAS", PL(31.5, 32.3, 35.2, 36.0));
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 27 });
        V.grade(ctx, { warm: 0.45 + 0.3 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.2 * (1 - up) + 0.08 });
        dip(1 - P(29.4, 30.0));
      }
"""

# ---------------------------------------------------------------- CH2 lo que ves por tu ventana (Ulrich 1984): la ventana que cambia; dos cuartos de hospital; la cortina
ST2 = """
      const shot = T < 13.0 ? 0 : (T < 38.6 ? 1 : 2);
      if (shot === 0) {
        // tu ventana: árboles al amanecer (gancho) → pared (5.3) → pantalla (9.2) → cielo (10.9)
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [13, 1.12]]), fx: 960, fy: 760 };
        const sWall = PL(5.0, 5.6, 8.8, 9.3), sScr = PL(8.9, 9.4, 10.6, 11.1), sSky = P(10.7, 11.3), sTree = 1 - P(4.6, 5.3);
        V.camLayer(ctx, cam, 1.0, () => { room([18, 14, 16], [10, 9, 12], 880);
          clipRect(960, 720, 560, 460, () => {
            V.sky(ctx, [[0, [30, 30, 60]], [0.7, [230, 150, 110]], [1, [255, 210, 150]]], 260, 720); C.glow(ctx, 1080, 640, 200, WARM, 0.5 * (sTree + sSky));
            if (sTree > 0.01) { ctx.save(); ctx.globalAlpha = sTree; oak(860, 760, 380, { rim: WARM2, rimA: 0.4, seed: 31 }); oak(1120, 770, 300, { rim: WARM2, rimA: 0.35, seed: 32 }); ctx.restore(); }
            bricks(600, 250, 720, 480, [120, 66, 48], sWall); screen(960, 640, 520, 330, sScr, { seed: 5, lines: 9 });
            if (sSky > 0.01) { ctx.save(); ctx.globalAlpha = sSky; ctx.fillStyle = "#0a0a10"; ctx.fillRect(600, 700, 720, 40); for (let k = 0; k < 3; k++) V.bird(ctx, 820 + k * 70 + (T - 11) * 40, 470 + k * 16, 0.6, T * 9 + k, { vx: 1.3, vy: 0 }); ctx.restore(); } });
          frame(960, 720, 560, 460);
          V.longShadow(ctx, 700, 880, 200, 0.4, -1);
          fig(700, 880, 330, { look: 0.12, coat: "jacket", build: 1.04, fill: "#040305", rim: C.mixc(COLD2, WARM2, sTree + sSky), rimA: 0.6, light: 1, glow: 0.15, seed: 5.2 }); });
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 29 });
        V.grade(ctx, { warm: 0.35 + 0.3 * (sTree + sSky), sun: [1080, 600], floorA: 0.55, cool: 0.2 + 0.25 * (sWall + sScr) });
        dip(P(12.4, 13.0));
      } else if (shot === 1) {
        // el hospital: dos cuartos; uno con árboles, otro con ladrillo; las camas; los resultados
        const res = P(28.0, 38.0), cam = { x: 0, y: 0, z: K([[13, 1.08], [27, 1.0], [38.6, 1.0]]), fx: 960, fy: 800 };
        V.camLayer(ctx, cam, 1.0, () => { room([16, 14, 18], [10, 9, 12], 880);
          // cuarto izquierdo: árboles
          clipRect(620, 660, 400, 300, () => { V.sky(ctx, [[0, [40, 40, 70]], [0.7, [236, 156, 110]], [1, [255, 214, 156]]], 280, 620); C.glow(ctx, 680, 560, 160, WARM, 0.5);
            oak(560, 700, 280, { rim: WARM2, rimA: 0.45, seed: 41, col: [60, 80, 40], colA: 0.35 }); oak(760, 710, 230, { rim: WARM2, rimA: 0.4, seed: 42, col: [60, 80, 40], colA: 0.3 }); });
          frame(620, 660, 400, 300);
          // cuarto derecho: pared de ladrillo
          clipRect(1300, 660, 400, 300, () => { bricks(1090, 350, 440, 320, [116, 64, 46], 1); C.glow(ctx, 1300, 500, 260, [120, 130, 160], 0.15); });
          frame(1300, 660, 400, 300);
          glowLine([[960, 330], [960, 880]], 1, [255, 236, 210], 0.4, P(13.2, 14.2));
          const lit = P(22.6, 23.4), litR = P(25.5, 26.3);
          C.glow(ctx, 620, 800, 320, WARM, 0.35 * lit + 0.25 * res);
          C.glow(ctx, 1300, 800, 260, [140, 150, 190], 0.18);
          bed(620, 880, 1.2, "#06050a"); bed(1300, 880, 1.2, "#06050a");
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(WARM2, 0.45); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(536, 772); ctx.quadraticCurveTo(570, 736, 644, 770); ctx.lineTo(788, 790); ctx.stroke();
          ctx.strokeStyle = C.rgba([170, 180, 220], 0.35); ctx.beginPath(); ctx.moveTo(1216, 772); ctx.quadraticCurveTo(1250, 736, 1324, 770); ctx.lineTo(1468, 790); ctx.stroke(); ctx.restore();
          if (res > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(WARM2, 0.5 * res); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(470, 788); ctx.lineTo(770, 788); ctx.stroke(); ctx.restore(); } });
        tag("1984  ·  ROGER ULRICH", PL(13.4, 14.2, 19.6, 20.2)); tag("23 PARES DE PACIENTES", PL(20.2, 21.0, 27.4, 28.0));
        label("ÁRBOLES", 620, 320, 24, [255, 226, 190], PL(22.6, 23.4, 27.4, 28.2)); label("LADRILLO", 1300, 320, 24, [210, 200, 220], PL(25.5, 26.3, 27.4, 28.2));
        [["SALIERON ANTES", 28.3], ["MENOS ANALGÉSICOS FUERTES", 31.6], ["MENOS NOTAS NEGATIVAS", 34.3]].forEach(([w, t0], i) => label(w, 620, 200 + i * 50, 24, [255, 230, 200], PL(t0, t0 + 0.7, 37.8, 38.5)));
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 31 });
        V.grade(ctx, { warm: 0.45, sun: [620, 520], floorA: 0.55, cool: 0.2 });
        dip(1 - P(13.0, 13.6)); dip(P(38.0, 38.6));
      } else {
        // en tu casa: una planta en la ventana (45); abres la cortina (48); la luz entra; miras afuera
        const pl = P(45.0, 46.6), cur = P(48.0, 49.6), cam = { x: K([[38.6, 40], [56.8, -30]]), y: 0, z: K([[38.6, 1.0], [56.8, 1.14]]), fx: 960, fy: 870 };
        V.camLayer(ctx, cam, 1.0, () => { room([20, 16, 18], [10, 9, 12], 880);
          clipRect(1060, 720, 520, 440, () => { V.sky(ctx, [[0, [40, 44, 80]], [0.7, [244, 164, 110]], [1, [255, 222, 166]]], 280, 720); V.sun(ctx, 1180, 650, 26, 0.9);
            oak(950, 760, 340, { rim: WARM2, rimA: 0.5, seed: 51, col: [70, 90, 46], colA: 0.35 }); oak(1240, 770, 260, { rim: WARM2, rimA: 0.45, seed: 52, col: [70, 90, 46], colA: 0.3 }); });
          frame(1060, 720, 520, 440);
          // cortina que se recoge
          ctx.save(); ctx.fillStyle = "#0d0a0c"; const cw = 520 * (1 - 0.82 * cur); for (let k = 0; k < 6; k++) { const x0 = 800 + k * cw / 6; ctx.fillRect(x0, 280, cw / 6 + 2, 460); }
          ctx.strokeStyle = "rgba(40,30,30,1)"; ctx.lineWidth = 3; for (let k = 0; k < 7; k++) { ctx.beginPath(); ctx.moveTo(800 + k * cw / 6, 280); ctx.lineTo(800 + k * cw / 6 + Math.sin(T + k) * 3, 740); ctx.stroke(); } ctx.restore();
          C.glow(ctx, 1060, 600, 420, WARM, 0.4 * cur);
          ctx.fillStyle = "#0b0908"; ctx.fillRect(760, 728, 600, 16);
          plant(1250, 728, 0.9, pl, WARM2, 0.6 * cur);
          V.longShadow(ctx, 640, 880, 240, 0.5, -1);
          fig(640, 880, 340, { reach: 0.8 * PL(47.6, 48.4, 49.8, 50.8), reachA: 1.1, look: 0.15, coat: "jacket", build: 1.04, fill: "#040305", rim: WARM2, rimA: 0.4 + 0.45 * cur, light: 1, glow: 0.15 + 0.2 * cur, seed: 5.2 });
          headKnot(640, 880, 340, 0.6 * (1 - cur), 0.8); });
        V.motes(ctx, T, { n: 60, alpha: 0.35 + 0.25 * cur, cam: cam, seed: 33 });
        V.grade(ctx, { warm: 0.35 + 0.4 * cur, sun: [1180, 650], floorA: 0.55, cool: 0.25 * (1 - cur) });
        dip(1 - P(38.6, 39.2));
      }
"""

# ---------------------------------------------------------------- CH3 dos horas a la semana (White 2019): la montaña lejos; veinte mil luces; el anillo de 120 minutos; parque, río, camino
ST3 = """
      const shot = T < 13.6 ? 0 : (T < 34.4 ? 1 : 2);
      if (shot === 0) {
        // la azotea de noche: la montaña lejísimos (gancho); esperas las vacaciones; las lunas pasan (10.8–13)
        const cam = { x: K([[-1, 30], [13.6, -30]]), y: 0, z: K([[-1, 1.0], [13.6, 1.1]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, [6, 8, 20]], [0.6, [26, 28, 52]], [0.85, [90, 70, 96]], [1, [150, 104, 108]]], 0, 860);
        D.stars(ctx, T, 0.5, 41, 220, 600, 0.002);
        const mp = C.clamp((T - 10.6) / 2.6); if (mp > 0) for (let k = 0; k < 4; k++) { const q = C.clamp(mp * 4 - k); if (q <= 0 || q >= 1) continue; D.moon(ctx, C.lerp(300, 1600, q), 260 - Math.sin(q * 3.14) * 80, 22, Math.sin(q * 3.14)); }
        V.camLayer(ctx, cam, 0.08, () => { ctx.save(); ctx.fillStyle = "#2a2440"; ctx.beginPath(); ctx.moveTo(1240, 840); ctx.lineTo(1480, 560); ctx.lineTo(1530, 590); ctx.lineTo(1580, 530); ctx.lineTo(1860, 840); ctx.closePath(); ctx.fill();
          ctx.fillStyle = "rgba(220,226,240,0.7)"; ctx.beginPath(); ctx.moveTo(1440, 610); ctx.lineTo(1480, 560); ctx.lineTo(1530, 590); ctx.lineTo(1580, 530); ctx.lineTo(1630, 600); ctx.lineTo(1560, 590); ctx.lineTo(1520, 620); ctx.closePath(); ctx.fill(); ctx.restore(); V.haze(ctx, 830, 90, [90, 76, 100], 0.4); });
        V.camLayer(ctx, cam, 0.45, () => { city(860, -400, 2300, 51, "#0a0b14", 0.55, { h: 260, skip: (x, w) => x + w > 1220 && x < 1900 }); });
        V.camLayer(ctx, cam, 1.0, () => { ctx.fillStyle = "#050407"; ctx.fillRect(-500, 866, W + 1000, 400); ctx.fillRect(380, 810, 16, 56); ctx.fillRect(380, 810, 700, 8);
          V.longShadow(ctx, 860, 866, 200, 0.5, 1);
          fig(860, 866, 320, { look: 0.12, pockets: 0.8, hunch: 0.25, coat: "long", build: 1.06, fill: "#040306", rim: [200, 190, 220], rimA: 0.5, light: 1, glow: 0.1, seed: 6.1 });
          headKnot(860, 866, 320, 0.8, 0.8); });
        tag("UN DÍA...", PL(5.8, 6.6, 10.4, 11.0));
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 35, col: [200, 210, 255] });
        V.grade(ctx, { warm: 0.2, sun: [1500, 700], floorA: 0.55, cool: 0.35 });
        dip(P(13.0, 13.6));
      } else if (shot === 1) {
        // casi veinte mil luces (personas); las que pasan 120 minutos se encienden cálidas; el anillo de 120 minutos alrededor de ti
        const cam = { x: 0, y: 0, z: K([[13.6, 1.0], [21.5, 1.06], [34.4, 1.1]]), fx: 960, fy: 640 };
        ctx.fillStyle = "#06060c"; ctx.fillRect(0, 0, W, H);
        const dots = P(14.2, 18.0), warmD = P(22.4, 27.0), ringF = P(22.6, 29.6), less = PL(31.0, 31.8, 33.6, 34.4);
        V.camLayer(ctx, cam, 1.0, () => {
          ctx.save(); ctx.globalCompositeOperation = "lighter";
          for (let i = 0; i < 900; i++) { const x = 120 + hsh(i) * 1680, y = 220 + hsh(i + 1000) * 560, d = Math.hypot(x - 960, (y - 560) * 1.4), a = C.clamp(dots * 1.6 - d / 1400);
            if (a <= 0.01) continue; const w = hsh(i + 2000) < 0.45 ? warmD : 0, tw = 0.6 + 0.4 * Math.sin(T * 2 + i);
            ctx.fillStyle = C.rgba(C.mixc([120, 140, 200], WARM2, w), a * tw * (0.35 + 0.5 * w)); ctx.fillRect(x - 1.5, y - 1.5, 3 + w, 3 + w); }
          ctx.restore();
          ring(960, 590, 240, ringF, WARM2, P(22.4, 23.4) * (1 - 0.6 * less), 3);
          ring(960, 590, 240, 0.55, [180, 190, 230], less, 3);
          ctx.fillStyle = "#06060c"; ctx.beginPath(); ctx.arc(960, 590, 200, 0, 6.283); ctx.fill();
          C.glow(ctx, 960, 640, 220, WARM, 0.3 * ringF);
          fig(960, 760, 240, { look: 0.1, coat: "jacket", build: 1.04, fill: "#040305", rim: C.mixc(COLD2, WARM2, ringF), rimA: 0.7, light: 1, glow: 0.2 * ringF, seed: 6.1 }); });
        tag("EXETER  ·  2019", PL(14.0, 14.8, 16.6, 17.1)); tag("CASI 20 000 PERSONAS", PL(17.2, 18.0, 21.0, 21.6));
        label("120 MINUTOS A LA SEMANA", 960, 252, 28, [255, 226, 186], PL(23.0, 23.8, 33.6, 34.4));
        V.grade(ctx, { warm: 0.4, sun: [960, 600], floorA: 0.4, cool: 0.2 });
        dip(1 - P(13.6, 14.2)); dip(P(33.8, 34.4));
      } else {
        // caminas por el parque (banca) → el río → el camino con árboles; siete arcos de 20 minutos se encienden (42.6–45)
        const wk = P(34.6, 46.0), up = P(34.4, 49), cam = { x: K([[34.4, -620], [46.0, 620], [51, 640]]), y: 0, z: K([[34.4, 1.0], [51, 1.06]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.5 + 0.5 * up, 1500, C.lerp(820, 740, up), 37);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 17, rim: L.hor2, rimA: 0.5 });
          // parque
          bench(-40, yG(-40) + 4, 1.4); oak(-360, yG(-360) + 4, 420, { rim: L.hor2, rimA: 0.35, seed: 61 }); oak(260, yG(260) + 4, 330, { rim: L.hor2, rimA: 0.3, seed: 62 });
          // río
          ctx.save(); ctx.beginPath(); ctx.ellipse(1030, 868, 520, 16, 0, 0, 6.283); ctx.clip(); river(850, 36, [200, 150, 140], 1); ctx.restore();
          // camino con árboles
          for (let k = 0; k < 5; k++) oak(1620 + k * 190, yG(1620 + k * 190) + 4, 300 + 60 * hsh(k + 7), { rim: L.hor2, rimA: 0.35, seed: 70 + k });
          V.grass(ctx, T, yG, -900, 2900, { n: 220, seed: 41, h: 16, col: "#0a0808", skip: (x) => x > 620 && x < 1440 });
          const x = C.lerp(340, 1560, wk); V.longShadow(ctx, x, 866, 240, 0.5, -1);
          fig(x, 866, 300, { walk: wk > 0.001 && wk < 0.999 ? (x - 340) / (300 / 180 * 22.3) : null, look: 0.2 * P(46.2, 48), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.8, light: 1, glow: 0.25, seed: 6.1 });
          headKnot(x, 866, 300, 0.25 * (1 - up), 0.7); });
        // siete arcos (días) de 20 minutos
        const dayA = PL(42.4, 43.2, 46.4, 47.2); if (dayA > 0.01) for (let k = 0; k < 7; k++) { const cx = 960 + (k - 3) * 70, f = P(42.8 + k * 0.28, 43.3 + k * 0.28); ring(cx, 300, 30, f, WARM2, dayA, 2.2); }
        label("PARQUE", 960, 380, 22, [255, 226, 190], PL(38.6, 39.0, 39.6, 40.0)); label("RÍO", 960, 380, 22, [255, 226, 190], PL(39.7, 40.1, 40.4, 40.8)); label("CAMINO", 960, 380, 22, [255, 226, 190], PL(40.5, 40.9, 41.6, 42.2));
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 39 });
        V.grade(ctx, { warm: 0.5 + 0.3 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 });
        dip(1 - P(34.4, 35.0));
      }
"""

# ---------------------------------------------------------------- CH4 algo más grande que tú (Piff 2015): lo tuyo da vueltas; el bosque de eucaliptos; el cielo de noche y el árbol viejo
ST4 = """
      const shot = T < 12.8 ? 0 : (T < 35.8 ? 1 : 2);
      // esquirlas oscuras que giran alrededor de ti (lo tuyo): r = radio, a = alfa
      const shards = (cx, cy, r, a, sc) => { if (a <= 0.01) return; ctx.save(); for (let k = 0; k < 9; k++) { const an = k / 9 * 6.283 + T * (0.6 + 0.1 * k % 3), rr = r * (0.8 + 0.3 * hsh(k)), x = cx + Math.cos(an) * rr * 1.4, y = cy + Math.sin(an) * rr * 0.5;
        ctx.save(); ctx.translate(x, y); ctx.rotate(an * 2); ctx.scale(sc, sc); ctx.fillStyle = C.rgba([12, 14, 24], a); ctx.strokeStyle = C.rgba(COLD, 0.6 * a); ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.moveTo(-18, -10); ctx.lineTo(14, -16); ctx.lineTo(20, 8); ctx.lineTo(-10, 16); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); } ctx.restore(); };
      if (shot === 0) {
        // gancho: tú encorvado y lo tuyo girando; detrás, en la bruma, algo enorme: la montaña que se descubre (0–4)
        const cam = { x: 0, y: K([[-1, 20], [12.8, -10]]), z: K([[-1, 1.25], [4.4, 1.0], [12.8, 1.12]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.25, 1300, 830, 43, { amp: 260, noTrees: true, h0: [150, 110, 130], g0: [220, 170, 160] });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [14, 12, 16], [3, 3, 5], { seed: 19, rim: L.hor2, rimA: 0.35 });
          V.grass(ctx, T, yG, -300, 2300, { n: 120, seed: 43, h: 14, col: "#08070a" });
          V.longShadow(ctx, 960, 866, 240, 0.5, -1);
          fig(960, 866, 330, { hunch: 0.85 * (1 - P(2.6, 4.2)) + 0.6 * P(5.2, 6.5), look: 0.5 * PL(2.6, 4.2, 5.0, 6.2), pockets: 0.9, coat: "long", build: 1.06, fill: "#040306", rim: L.hor2, rimA: 0.5, light: 1, glow: 0.1, seed: 7.3 });
          shards(960, 866 - 200, 170, 0.9, 1 + 0.25 * P(5.5, 11)); headKnot(960, 866, 330, 1, 0.8); });
        [["TU ERROR", 8.4], ["TU PRISA", 9.4], ["LO QUE NO TE SALE", 10.2]].forEach(([w, t0], i) => label(w, 960 + (i - 1) * 420, 360, 24, COLD2, PL(t0, t0 + 0.5, 12.0, 12.6)));
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 45 });
        V.grade(ctx, { warm: 0.25, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.35 });
        dip(P(12.2, 12.8));
      } else if (shot === 1) {
        // el bosque de eucaliptos: troncos que no caben en la pantalla; la cámara sube (18–22) y baja; tú y otros miran arriba; luego alguien ayuda a otro (31.9–35)
        const tilt = PL(17.6, 21.0, 24.6, 27.0), look = P(24.6, 26.4), help = P(31.9, 34.0);
        const cam = { x: K([[12.8, -40], [35.8, 40]]), y: -700 * tilt, z: K([[12.8, 1.06], [35.8, 1.0]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, [30, 34, 60]], [0.5, [120, 96, 110]], [0.8, [236, 170, 120]], [1, [255, 214, 160]]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.1, 1100, 700); V.rays(ctx, sx, sy, T, 0.55, { n: 28, col: [255, 214, 160], seed: 47 });
        V.camLayer(ctx, cam, 0.35, () => { for (let k = 0; k < 9; k++) euc(-100 + k * 260 + 60 * hsh(k), 870, 1000 + 200 * hsh(k + 3), { w: 22, fill: "#3a3040", cr: 90, seed: 80 + k, bend: (hsh(k + 9) - 0.5) * 0.05 }); V.haze(ctx, 840, 120, [200, 150, 140], 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 13, 14], [3, 3, 4], { seed: 21, rim: [255, 214, 160], rimA: 0.45 });
          [[330, 1300], [690, 1450], [1270, 1380], [1610, 1250]].forEach(([x, h], k) => euc(x, yG(x) + 6, h, { w: 60, fill: "#0b090c", rim: [255, 214, 160], rimA: 0.4, bark: 1, cr: 170, seed: 90 + k, bend: (k % 2 ? 1 : -1) * 0.02 }));
          V.grass(ctx, T, yG, -300, 2300, { n: 100, seed: 47, h: 14, col: "#0a0808" });
          // estudiantes mirando hacia arriba
          [[520, 230, 0], [1440, 225, 1]].forEach(([x, h, f], k) => fig(x, 866, h, { flip: !!f, look: 0.9 * look, coat: k ? "long" : "jacket", hair: k ? "long" : "short", build: 0.98, fill: "#050407", rim: [255, 214, 160], rimA: 0.5, light: f ? -1 : 1, seed: 10 + k }));
          // tú en el centro, más pequeño frente a los troncos; luego ayudas al de la izquierda (le pasas lo que se le cayó)
          const x = 960; V.longShadow(ctx, x, 866, 220, 0.5, -1);
          fig(x, 866, 280, { look: 0.95 * look * (1 - help * 0.8), reach: 0.7 * PL(32.4, 33.4, 34.6, 35.4), reachA: 1.6, hunch: 0.2 * help, flip: help > 0.3, coat: "long", build: 1.06, fill: "#040306", rim: [255, 214, 160], rimA: 0.75, light: 1, glow: 0.25, seed: 7.3 });
          if (help > 0.01 && help < 0.99) { const px = C.lerp(860, 590, help), py = 866 - 150 - Math.sin(help * 3.14) * 40; C.glow(ctx, px, py, 26, WARM, 0.6); }
          headKnot(x, 866, 280, 0.9 * (1 - P(25.2, 30.4)), 0.8); });
        tag("UC IRVINE  ·  2015", PL(13.2, 14.0, 17.2, 17.8)); tag("EUCALIPTOS ALTÍSIMOS", PL(18.0, 18.8, 24.0, 24.6));
        label("MÁS PEQUEÑOS", 960, 252, 26, [255, 222, 186], PL(26.6, 27.4, 30.8, 31.4)); label("MÁS GENEROSOS", 960, 252, 26, [255, 222, 186], PL(32.2, 33.0, 35.0, 35.6));
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 49 });
        V.grade(ctx, { warm: 0.6, sun: [sx, sy], floorA: 0.55, cool: 0.15 });
        dip(1 - P(12.8, 13.4)); dip(P(35.2, 35.8));
      } else {
        // de noche: el árbol viejo y la Vía Láctea; tú miras arriba; las esquirlas se achican y se apagan; amanece al final (48–53)
        const sk = P(36, 38), up = P(47.5, 53.5), cam = { x: 0, y: K([[35.8, -80], [42, -20], [53.5, 0]]), z: K([[35.8, 1.0], [53.5, 1.08]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, C.mixc([4, 6, 16], [16, 18, 42], up)], [0.6, C.mixc([16, 20, 40], [80, 62, 96], up)], [0.85, C.mixc([40, 40, 70], [236, 150, 108], up)], [1, C.mixc([60, 56, 84], [255, 206, 150], up)]], 0, 860);
        D.stars(ctx, T, 0.9 * (1 - 0.6 * up), 53, 420, 760, 0.003);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 260; i++) { const q = hsh(i), x = -100 + q * 2100, y = 120 + q * 420 + (hsh(i + 7) - 0.5) * 140; ctx.fillStyle = C.rgba([210, 200, 255], 0.25 * (1 - 0.7 * up) * hsh(i + 3)); ctx.fillRect(x, y, 2, 2); }
        const mw = ctx.createLinearGradient(0, 140, 1900, 560); mw.addColorStop(0, "rgba(120,110,170,0)"); mw.addColorStop(0.5, `rgba(140,130,190,${0.16 * (1 - 0.7 * up)})`); mw.addColorStop(1, "rgba(120,110,170,0)"); ctx.fillStyle = mw; ctx.fillRect(0, 0, W, 760); ctx.restore();
        V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 846, amp: 120, freq: 0.002, seed: 57, col: C.mixc([30, 30, 50], [120, 80, 90], up), colB: C.mixc([20, 20, 34], [70, 50, 64], up), rim: [200, 200, 240], rimA: 0.2, sunX: 1400 }); V.haze(ctx, 840, 80, C.mixc([60, 60, 90], [236, 150, 108], up), 0.35); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [12, 11, 16], [3, 3, 5], { seed: 23, rim: C.mixc([180, 190, 240], WARM2, up), rimA: 0.35 });
          oak(1300, yG(1300) + 6, 640, { rim: C.mixc([180, 190, 240], WARM2, up), rimA: 0.35, seed: 101, crown: 0.5, bend: -0.08 });
          V.grass(ctx, T, yG, -300, 2300, { n: 110, seed: 53, h: 14, col: "#08070a" });
          V.longShadow(ctx, 760, 866, 220, 0.4, -1);
          fig(760, 866, 300, { look: 0.95 * P(36.4, 38.4) * (1 - 0.5 * P(49.4, 51)), coat: "long", build: 1.06, fill: "#040306", rim: C.mixc([190, 200, 250], WARM2, up), rimA: 0.6, light: 1, glow: 0.15 + 0.2 * up, seed: 7.3 });
          const shr = P(38.0, 48.6); shards(760, 866 - 190, 160 * (1 - 0.75 * shr), 0.9 * (1 - shr), 1 - 0.7 * shr); headKnot(760, 866, 300, 0.7 * (1 - shr), 0.8); });
        tag("ASOMBRO", PL(36.2, 37.0, 40.4, 41.0));
        V.motes(ctx, T, { n: 50, alpha: 0.3 + 0.2 * up, cam: cam, seed: 55, col: C.mixc([190, 200, 255], [255, 214, 150], up) });
        V.grade(ctx, { warm: 0.5 * up, sun: [1400, 760], floorA: 0.55, cool: 0.35 * (1 - up) + 0.1 });
        dip(1 - P(35.8, 36.4));
      }
"""

# ---------------------------------------------------------------- CH5 tu atención se cansa (Berman 2008): la pantalla y la barra que se apaga; dígitos; arboreto y ciudad; las dos barras; la ciudad que jala y los árboles
ST5 = """
      const shot = T < 12.6 ? 0 : (T < 39.2 ? 1 : 2);
      // barra de atención (vertical, a la derecha de la figura)
      const meter = (x, y, h, v, a) => { if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = "rgba(220,220,240,0.45)"; ctx.lineWidth = 2; ctx.strokeRect(x - 12, y - h, 24, h);
        const col = C.mixc([110, 140, 230], WARM2, v); ctx.fillStyle = C.rgba(col, 0.85); ctx.fillRect(x - 8, y - 4 - (h - 8) * v, 16, (h - 8) * v); ctx.restore(); C.glow(ctx, x, y - h * v * 0.5, 50, C.mixc(COLD, WARM, v), 0.3 * a); };
      if (shot === 0) {
        // de noche: la pantalla, las líneas que se repiten; la barra baja. "Te falta salir" (4.3): la ventana se enciende un momento
        const cam = { x: K([[-1, -30], [12.6, 30]]), y: 0, z: K([[-1, 1.12], [12.6, 1.0]]), fx: 960, fy: 800 };
        const win = PL(4.0, 4.8, 6.0, 7.0);
        V.camLayer(ctx, cam, 1.0, () => { room([10, 12, 20], [18, 18, 30], 866);
          clipRect(500, 720, 280, 380, () => { V.sky(ctx, [[0, [20, 24, 50]], [0.7, C.mixc([40, 40, 70], [240, 160, 110], win)], [1, C.mixc([60, 56, 84], [255, 214, 160], win)]], 340, 720); oak(500, 740, 260, { rim: WARM2, rimA: 0.5 * win, seed: 111 }); }); frame(500, 720, 280, 380);
          screen(1150, 720, 420, 260, 1, { seed: 13, lines: 10 });
          const rep = PL(8.7, 9.2, 11.6, 12.4); if (rep > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([255, 230, 160], 0.6 * rep * (0.6 + 0.4 * Math.sin(T * 8))); ctx.fillRect(960, 512, 340, 7); ctx.restore(); }
          ctx.fillStyle = "#08070a"; ctx.fillRect(900, 720, 500, 18); ctx.fillRect(920, 738, 12, 128); ctx.fillRect(1368, 738, 12, 128);
          V.longShadow(ctx, 820, 866, 220, 0.5, -1);
          fig(820, 866, 320, { hunch: 0.8, lean: 0.06, coat: "jacket", build: 1.06, fill: "#040307", rim: COLD2, rimA: 0.55, light: 1, glow: 0.1, seed: 8.2 });
          headKnot(820, 866, 320, 0.95, 0.8);
          meter(690, 640, 200, C.lerp(0.75, 0.12, P(0, 12)), 1); });
        V.motes(ctx, T, { n: 30, alpha: 0.25, cam: cam, seed: 57, col: [180, 200, 255] });
        V.grade(ctx, { warm: 0.3 * win, sun: [500, 600], floorA: 0.55, cool: 0.45 });
        dip(P(12.0, 12.6));
      } else if (shot === 1) {
        const sub = T < 20.8 ? 0 : (T < 29.0 ? 1 : 2);
        if (sub === 0) {
          // la prueba: una fila de dígitos que hay que decir al revés
          const cam = { x: 0, y: 0, z: K([[12.6, 1.0], [20.8, 1.08]]), fx: 960, fy: 600 };
          ctx.fillStyle = "#07070c"; ctx.fillRect(0, 0, W, H);
          V.camLayer(ctx, cam, 1.0, () => { C.glow(ctx, 960, 520, 600, [90, 110, 180], 0.25);
            const dg = "7 · 4 · 1 · 9 · 3 · 8 · 2"; label(dg, 960, 480, 54, [220, 228, 255], P(14.4, 15.4));
            const rv = "2 · 8 · 3 · 9 · 1 · 4 · 7"; label(rv, 960, 600, 44, WARM2, P(17.2, 18.2) * 0.9);
            glowLine(curve(1240, 520, 680, 560, -60, 40), 2, WARM2, 0.6 * P(16.6, 17.4), P(16.6, 17.8));
            fig(960, 940, 200, { look: 0.3, coat: "jacket", build: 1.04, fill: "#040305", rim: COLD2, rimA: 0.5, light: 1, seed: 8.2 }); });
          tag("MICHIGAN  ·  2008", PL(13.0, 13.8, 20.0, 20.6)); label("MEMORIA Y ATENCIÓN", 960, 360, 24, [255, 222, 186], PL(17.0, 17.8, 20.0, 20.6));
          V.grade(ctx, { warm: 0.2, sun: [960, 500], floorA: 0.4, cool: 0.3 });
          dip(1 - P(12.6, 13.2)); dip(P(20.2, 20.8));
        } else if (sub === 1) {
          // dos caminatas: primero el arboreto (21–26.2), luego el centro de la ciudad (26.2–29)
          const city2 = T > 26.2, wk = city2 ? P(26.2, 29.0) : P(21.0, 26.2), cam = { x: wk * 160, y: 0, z: K([[20.8, 1.04], [29, 1.1]]), fx: 960, fy: 866 };
          if (!city2) { const L = outside(cam, 0.8, 1500, 760, 59);
            V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 27, rim: L.hor2, rimA: 0.5 });
              for (let k = 0; k < 7; k++) oak(80 + k * 330, yG(80 + k * 330) + 4, 330 + 90 * hsh(k + 5), { rim: L.hor2, rimA: 0.4, seed: 120 + k, col: [70, 92, 50], colA: 0.25 });
              V.grass(ctx, T, yG, -300, 2500, { n: 140, seed: 71, h: 16, col: "#0a0808" });
              const x = 820 + wk * 260; V.longShadow(ctx, x, 866, 220, 0.5, -1);
              fig(x, 866, 300, { walk: (wk * 260) / (300 / 180 * 22.3), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.8, light: 1, glow: 0.25, seed: 8.2 }); headKnot(x, 866, 300, 0.9 * (1 - P(22, 26)), 0.8); });
            V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 73 });
            V.grade(ctx, { warm: 0.65, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 });
          } else {
            V.sky(ctx, [[0, [8, 10, 22]], [0.6, [30, 30, 50]], [1, [70, 60, 76]]], 0, 860);
            V.camLayer(ctx, cam, 0.4, () => { city(840, -300, 2400, 75, "#0b0c16", 0.6, { h: 400 }); });
            V.camLayer(ctx, cam, 1.0, () => { city(866, -300, 2400, 61, "#05050a", 0.8, { h: 320, blink: true }); ctx.fillStyle = "#0a0a0f"; ctx.fillRect(-300, 866, 2800, 300); traffic(886, -200, 2400, 22, 0.9, 17);
              const x = 820 + wk * 160; C.glow(ctx, x, 700, 260, [120, 150, 230], 0.35); fig(x, 866, 300, { walk: (wk * 160) / (300 / 180 * 22.3), hunch: 0.35, coat: "jacket", build: 1.04, fill: "#030306", rim: COLD2, rimA: 0.95, light: -1, glow: 0.1, seed: 8.2 }); headKnot(x, 866, 300, 0.9, 0.8); });
            V.grade(ctx, { warm: 0.1, sun: [960, 700], floorA: 0.55, cool: 0.35 });
          }
          label("UN ARBORETO", 960, 330, 24, [255, 226, 190], PL(24.6, 25.2, 25.8, 26.2)); label("EL CENTRO DE LA CIUDAD", 960, 330, 24, [200, 214, 255], PL(26.3, 26.9, 28.4, 29.0));
          tag("UNOS 50 MINUTOS", PL(21.4, 22.2, 24.0, 24.6));
          dip(1 - P(20.8, 21.4)); dip(PL(25.9, 26.2, 26.2, 26.5)); dip(P(28.4, 29.0));
        } else {
          // los resultados: dos barras
          const cam = { x: 0, y: 0, z: K([[29, 1.0], [39.2, 1.06]]), fx: 960, fy: 760 };
          ctx.fillStyle = "#070608"; ctx.fillRect(0, 0, W, H);
          V.camLayer(ctx, cam, 1.0, () => { const b1 = P(29.6, 32.6), b2 = P(34.4, 35.8); C.glow(ctx, 760, 600, 360, WARM, 0.3 * b1);
            ctx.fillStyle = "rgba(255,255,255,0.12)"; ctx.fillRect(560, 800, 800, 3);
            const g1 = ctx.createLinearGradient(0, 800, 0, 400); g1.addColorStop(0, "rgb(150,100,50)"); g1.addColorStop(1, "rgb(255,214,150)"); ctx.fillStyle = g1; ctx.fillRect(680, 800 - 380 * b1, 160, 380 * b1);
            ctx.fillStyle = "rgba(140,160,220,0.75)"; ctx.fillRect(1080, 800 - 127 * b2, 160, 127 * b2);
            label("ÁRBOLES", 760, 840, 24, [255, 226, 190], P(29.6, 30.4)); label("CIUDAD", 1160, 840, 24, [200, 214, 255], P(34.4, 35.2));
            label("CASI +20 %", 760, 380 - 0 * b1, 40, WARM2, P(32.0, 32.8)); });
          label("NO DEPENDÍA DEL CLIMA NI DEL HUMOR", 960, 252, 24, [255, 222, 186], PL(36.4, 37.2, 38.4, 39.2));
          V.grade(ctx, { warm: 0.35, sun: [760, 500], floorA: 0.4, cool: 0.15 });
          dip(1 - P(29.0, 29.6)); dip(P(38.6, 39.2));
        }
      } else {
        // la calle que jala tu atención (39.5–43): chispas que tiran de ti; cruzas hacia los árboles (43.8–); sales; la barra se llena
        const wk = P(43.4, 50.6), up = P(43.8, 56), cam = { x: K([[39.2, -200], [43.4, -200], [50.6, 380], [57, 420]]), y: 0, z: K([[39.2, 1.04], [57, 1.1]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, [10, 12, 26]], [0.5, C.mixc([30, 30, 52], [96, 72, 98], up)], [0.8, C.mixc([60, 56, 80], [250, 168, 106], up)], [1, C.mixc([80, 70, 90], [255, 226, 170], up)]], 0, 860);
        const [sx, sy] = V.proj(cam, 0.05, 1800, C.lerp(860, 740, up)); V.sun(ctx, sx, sy, 24, 0.4 + 0.6 * up); V.rays(ctx, sx, sy, T, 0.15 + 0.4 * up, { n: 22, col: [255, 210, 150], seed: 61 });
        V.camLayer(ctx, cam, 0.4, () => { city(850, -900, 900, 63, "#0c0d16", 0.5, { h: 320 }); V.treeline(ctx, { base: 860, x0: 1000, x1: 3000, col: C.mixc([200, 140, 110], [8, 7, 12], 0.86), h: 60, seed: 65, win: 0 }); });
        V.camLayer(ctx, cam, 1.0, () => { city(866, -1200, 720, 67, "#05050a", 0.85, { h: 330, blink: true }); ctx.fillStyle = "#050508"; ctx.fillRect(-1200, 866, 1920, 300); traffic(884, -1200, 720, 16, 0.9, 21);
          const yG = (x) => 866 + 4 * V.fbm(x * 0.004, 29, 3); ctx.save(); ctx.beginPath(); ctx.rect(720, 0, 3000, H); ctx.clip(); field(866, [18, 14, 14], [3, 3, 4], { seed: 29, rim: [255, 214, 160], rimA: 0.5 }); ctx.restore();
          for (let k = 0; k < 7; k++) oak(960 + k * 230, yG(960 + k * 230) + 4, 320 + 90 * hsh(k + 11), { rim: [255, 214, 160], rimA: 0.35, seed: 130 + k });
          V.grass(ctx, T, yG, 740, 2800, { n: 140, seed: 59, h: 16, col: "#0a0808" });
          const x = C.lerp(300, 1300, wk); V.longShadow(ctx, x, 866, 220, 0.5, -1);
          // chispas que jalan la atención desde la ciudad
          const pull = PL(39.4, 40.2, 43.2, 44.6); if (pull > 0.01) for (let k = 0; k < 7; k++) { const sx2 = -600 + hsh(k) * 1200, sy2 = 420 + hsh(k + 4) * 300, q = (T * 0.8 + hsh(k + 8)) % 1;
            glowLine(curve(sx2, sy2, x, 866 - 330, 40 + 60 * hsh(k), 20), 1.4, [150, 190, 255], 0.6 * pull * (1 - q), 1); }
          fig(x, 866, 310, { walk: wk > 0.001 && wk < 0.999 ? (x - 300) / (310 / 180 * 22.3) : null, hunch: 0.6 * (1 - wk), look: 0.2 * P(51.4, 53.4), coat: "jacket", build: 1.06, fill: "#040305", rim: C.mixc(COLD2, WARM2, wk), rimA: 0.75, light: 1, glow: 0.15 + 0.2 * up, seed: 8.2 });
          headKnot(x, 866, 310, 0.95 * (1 - P(44.6, 51)), 0.85);
          meter(x - 130, 866 - 200, 170, C.lerp(0.15, 0.95, P(46.0, 53.0)), P(39.4, 40.4)); });
        V.motes(ctx, T, { n: 70, alpha: 0.3 + 0.3 * up, cam: cam, seed: 63 });
        V.grade(ctx, { warm: 0.2 + 0.5 * up, sun: [sx, sy], floorA: 0.55, cool: 0.3 * (1 - up) + 0.08 });
        dip(1 - P(39.2, 39.8));
      }
"""

# ---------------------------------------------------------------- CH6 cierre: las cinco ideas sobre el camino; la puerta en la pared; sales al prado; tu mente también es naturaleza
ST6 = """
      const shot = T < 15.4 ? 0 : (T < 28.2 ? 1 : 2);
      if (shot === 0) {
        // el camino al atardecer dorado con sus cinco luces; las cinco ideas
        const cam = { x: K([[-1, -40], [15.4, 40]]), y: 0, z: K([[-1, 1.0], [15.4, 1.06]]), fx: 960, fy: 866 };
        const L = outside(cam, 1, 1440, 790, 71);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [20, 15, 12], [3, 3, 4], { seed: 31, rim: L.hor2, rimA: 0.55 });
          const pts = curve(300, 870, 1640, 852, 34, 40); glowLine(pts, 2.2, WARM2, 0.55, 1);
          [0.3, 3.9, 6.8, 10.1, 12.6].forEach((t0, k) => { const p = pts[6 + k * 7], a = P(t0, t0 + 0.6); C.glow(ctx, p[0], p[1] - 6, 46, WARM, 0.8 * a); });
          oak(300, yG(300) + 4, 360, { rim: L.hor2, rimA: 0.35, seed: 141 }); oak(1580, yG(1580) + 4, 400, { rim: L.hor2, rimA: 0.35, seed: 142 });
          V.grass(ctx, T, yG, -300, 2300, { n: 130, seed: 61, h: 16, col: "#0a0808", skip: (x) => Math.abs(x - 960) < 60 });
          V.longShadow(ctx, 960, 866, 220, 0.5, -1);
          fig(960, 866, 230, { look: 0.15, coat: "jacket", build: 1.06, fill: "#040305", rim: L.hor2, rimA: 0.8, light: 1, glow: 0.3, seed: 1.3 });
          headKnot(960, 866, 230, 0, 0.7); });
        const L5 = [["CAMINAR ENTRE ÁRBOLES CALMA LAS VUELTAS", 0.2], ["LO QUE MIRAS TE VA FORMANDO", 4.0], ["DOS HORAS A LA SEMANA YA CUENTAN", 6.9], ["LO GRANDE TE DEVUELVE A TU TAMAÑO", 10.2], ["TU ATENCIÓN SE RECUPERA AFUERA", 12.7]];
        L5.forEach(([w, t0], i) => label(w, 960, 300 + i * 56, 24, [255, 230, 200], PL(t0, t0 + 0.7, 14.6, 15.3)));
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 65 });
        V.grade(ctx, { warm: 0.75, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 });
        dip(P(14.8, 15.4));
      } else if (shot === 1) {
        // la pared con pantallas; la puerta (20.4) se abre; paredes y pantallas (22.5–27.5) se apagan
        const op = P(20.2, 22.2), off2 = P(23.0, 27.0), cam = { x: 0, y: 0, z: K([[15.4, 1.0], [28.2, 1.12]]), fx: 960, fy: 866 };
        V.camLayer(ctx, cam, 1.0, () => { room([12, 12, 20], [18, 18, 28], 866);
          for (let k = 0; k < 4; k++) screen(380 + k * 400 + (k > 1 ? 160 : -160) * 0, 520 + (k % 2) * 60, 220, 140, 0.9 * (1 - off2) * (k === 1 || k === 2 ? 0.6 : 1), { seed: 20 + k, lines: 5 });
          doorway(960, 866, 220, 440, op, 1);
          V.longShadow(ctx, 760, 866, 200, 0.5, 1);
          fig(760, 866, 330, { look: 0.05, reach: 0.6 * PL(19.6, 20.6, 22.0, 23.0), reachA: 1.25, coat: "jacket", build: 1.06, fill: "#040305", rim: C.mixc(COLD2, WARM2, op), rimA: 0.6, light: 1, glow: 0.15 + 0.2 * op, seed: 1.3 });
          headKnot(760, 866, 330, 0.5 * (1 - op), 0.7); });
        tag("NI UN VIAJE  ·  NI DINERO", PL(16.0, 16.8, 19.4, 20.0));
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 67, col: C.mixc([180, 200, 255], [255, 214, 150], op) });
        V.grade(ctx, { warm: 0.55 * op, sun: [960, 650], floorA: 0.55, cool: 0.35 * (1 - op) });
        dip(1 - P(15.4, 16.0)); dip(P(27.6, 28.2));
      } else {
        // sales: el prado al amanecer, la puerta queda atrás; caminas (31.6 "sal"); te detienes y miras el cielo
        const up = P(28.2, 40), wk = P(31.2, 37.6), cam = { x: K([[28.2, -60], [43.6, 40]]), y: K([[28.2, 0], [37, 0], [43.6, -24]]), z: K([[28.2, 1.08], [43.6, 0.98]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.55 + 0.45 * up, 1380, C.lerp(830, 700, up), 73);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 14], [3, 3, 4], { seed: 33, rim: L.hor2, rimA: 0.55 });
          // la puerta abierta en medio del campo, atrás
          ctx.save(); ctx.globalAlpha = 1 - 0.7 * P(36, 40); doorway(520, yG(520) + 4, 120, 250, 1, 0.6); ctx.restore();
          oak(1560, yG(1560) + 4, 460, { rim: L.hor2, rimA: 0.4, seed: 151 });
          V.grass(ctx, T, yG, -300, 2300, { n: 160, seed: 67, h: 18, col: "#0a0808" });
          const x = C.lerp(720, 1180, wk); V.longShadow(ctx, x, 866, 260, 0.5, -1);
          fig(x, 866, 320, { walk: wk > 0.001 && wk < 0.999 ? (x - 720) / (320 / 180 * 22.3) : null, look: 0.55 * P(38.4, 40.4), coat: "jacket", build: 1.06, fill: "#040305", rim: L.hor2, rimA: 0.85, light: 1, glow: 0.3 + 0.2 * up, seed: 1.3 });
          headKnot(x, 866, 320, 0, 0.6 * (1 - P(33, 36))); });
        for (let k = 0; k < 4; k++) V.bird(ctx, 600 + (T - 30) * 70 + k * 60, 430 - k * 18 + Math.sin(T + k) * 6, 0.7, T * 8 + k * 1.7, { vx: 2.3, vy: 0 });
        V.motes(ctx, T, { n: 110, alpha: 0.55, cam: cam, seed: 69 });
        V.grade(ctx, { warm: 0.5 + 0.3 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 });
        // aviso educativo (P6), 2 s al cierre
        const av = PL(40.6, 41.0, 42.8, 43.3); if (av > 0.01) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = '400 24px Inter, sans-serif'; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillStyle = `rgba(255,255,255,${0.7 * av})`; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 10; ctx.fillText("Contenido educativo.", 960, 842); ctx.fillText("No sustituye la orientación de un profesional.", 960, 874); ctx.restore(); }
        dip(1 - P(28.2, 28.8));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("5 cosas que la naturaleza<br>le hace a tu mente", 27.0, None, "font-size:90px", "kick", "QUIET MIND")],
    1: [("I · Caminar entre árboles", 0.3, 5.6, "font-size:84px", None, None),
        ("Cuando tu mente no te suelte,<br>dale un camino con árboles.", 48.0, None, "font-size:80px; color:#fff0d8", None, None)],
    2: [("II · Lo que ves por tu ventana", 0.3, 3.8, "font-size:80px", None, None),
        ("Lo que miras, poco a poco,<br>te va formando.", 52.6, None, "font-size:84px; color:#fff0d8", None, None)],
    3: [("III · Dos horas a la semana", 0.3, 4.2, "font-size:80px", None, None),
        ("No esperes las vacaciones<br>para volver a respirar.", 46.2, None, "font-size:82px; color:#fff0d8", None, None)],
    4: [("IV · Algo más grande que tú", 0.3, 3.8, "font-size:80px", None, None),
        ("Mira hacia arriba, y tu problema<br>vuelve a su tamaño.", 49.9, None, "font-size:78px; color:#fff0d8", None, None)],
    5: [("V · Tu atención se cansa", 0.3, 4.8, "font-size:80px", None, None),
        ("Tu atención no es infinita.<br>Pero sabe volver.", 51.3, None, "font-size:82px; color:#fff0d8", None, None)],
    6: [("Tu mente también<br>es naturaleza.", 32.9, 35.3, "font-size:92px; color:#fff1de", None, None),
        ("Y a veces, solo necesita<br>volver a casa.", 35.4, None, "font-size:92px; color:#fff1de", "kick", "QUIET MIND")],
}
END_T = 40.3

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

# cues que align.py juntó: se separan a mano (tiempos de las palabras de ElevenLabs)
_SPLIT = {
    'Un viaje, un fin de semana lejos. Y mientras,': [(155.47, 157.59, 'Un viaje, un fin de semana lejos.'), (157.91, 159.99, 'Y mientras, se te van los meses.')],
    'se te van los meses. En 2019,': [],
    'Mathew White y su equipo, de la Universidad de Exeter, analizaron los datos de casi veinte mil personas en Inglaterra.':
        [(161.02, 162.19, 'En 2019,'), (162.3, 163.9, 'Mathew White y su equipo,'), (163.95, 168.62, 'de la Universidad de Exeter, analizaron los datos de casi veinte mil personas en Inglaterra.')],
    'Hay días en que todo gira alrededor de lo tuyo. Tu error.': [(203.64, 206.4, 'Hay días en que todo gira alrededor de lo tuyo.'), (206.55, 207.17, 'Tu error.')],
    'Lo que no te sale. En 2015,': [(208.31, 209.88, 'Lo que no te sale.')],
    'Paul Piff y su equipo,': [(211.03, 212.17, 'En 2015,')],
    'de la Universidad de California en Irvine,': [(212.44, 213.8, 'Paul Piff y su equipo,'), (213.85, 215.67, 'de la Universidad de California en Irvine,')],
    'Llevas horas leyendo y respondiendo. Y de pronto lees la misma línea tres veces. En 2008,':
        [(259.67, 261.84, 'Llevas horas leyendo y respondiendo.'), (261.92, 264.96, 'Y de pronto lees la misma línea tres veces.')],
    'Marc Berman y su equipo, en la Universidad de Michigan, pidieron a unos voluntarios una prueba de memoria y atención.':
        [(266.07, 267.12, 'En 2008,'), (267.3, 269.05, 'Marc Berman y su equipo,'), (269.1, 273.97, 'en la Universidad de Michigan, pidieron a unos voluntarios una prueba de memoria y atención.')],
}
_CUES = []
for a, b, t in _T['cues']:
    if t in _SPLIT: _CUES += _SPLIT[t]
    else: _CUES.append((a, b, t))
CUES = _CUES
