# L19 · "Cinco cartas que la naturaleza te escribió" · plantilla P5 (cinco cartas, variante: los remitentes son la naturaleza) · estética v2, 30 fps
# Mundo: cinco sobres de luz que bajan del cielo del amanecer; cada carta es un paisaje con su remitente: el árbol en otoño
# (suelta sus hojas, guarda lo que le sirve, cierra la herida), la luciérnaga (su propio ritmo; alguien le responde),
# el girasol (joven sigue al sol; maduro mira al este y lo buscan las abejas), el cangrejo ermitaño (la concha aprieta;
# la fila del más grande al más chico; el momento sin concha), la tortuga recién nacida (sombra de las dunas vs horizonte
# claro del mar). Personaje y objeto clave dentro de x 460–1460 y 300–880. Datos verificados: ver fuentes.md.
import json as _json
_T = _json.load(open('/home/claude/vL19/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, B = window.BOS, M = window.MAR, V = window.V2, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const PL = (a, b, c, d) => P(a, b) * (1 - P(c, d));
      const K = (k) => D.keys(k, T);
      const hsh = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
      const WARM = [255, 190, 120], WARM2 = [255, 226, 172], COLD = [150, 182, 255], COLD2 = [196, 214, 255];
      const curve = (x0, y0, x1, y1, bend, n) => { const pts = [], mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - bend; n = n || 40;
        for (let i = 0; i <= n; i++) { const q = i / n, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; pts.push([a * x0 + b * mx + c * x1, a * y0 + b * my + c * y1]); } return pts; };
      const glowLine = (pts, w, col, a, upto) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round";
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${Math.min(1, a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
      const fig = (x, y, h, o) => V.figure(ctx, x, y, h, Object.assign({ t: T }, o));
      const wkp = (x, x0, h) => (x - x0) / (h / 180 * 22.3);
      const dot = (x, y, r, col, a) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(col, a); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); ctx.restore(); };
      // ---- suelo con borde orgánico. Devuelve yAt
      const field = (y0, colTop, colBot, o) => { o = o || {}; const yAt = (x) => y0 + (o.amp ?? 4) * V.fbm(x * 0.004, o.seed || 5, 3);
        ctx.save(); ctx.beginPath(); ctx.moveTo(-900, H + 700); for (let x = -900; x <= W + 900; x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(W + 900, H + 700); ctx.closePath();
        const g = ctx.createLinearGradient(0, y0, 0, y0 + (o.depth || 260)); g.addColorStop(0, C.rgba(colTop, 1)); g.addColorStop(1, C.rgba(colBot, 1)); ctx.fillStyle = g; ctx.fill();
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); ctx.lineWidth = 1.6; ctx.beginPath(); for (let x = -900; x <= W + 900; x += 10) x === -900 ? ctx.moveTo(x, yAt(x)) : ctx.lineTo(x, yAt(x)); ctx.stroke(); }
        ctx.restore(); return yAt; };
      // ---- exterior: cielo + sol + cordillera + árboles lejanos. up 0..1 (de la noche al amanecer)
      const outside = (cam, up, sunX, sunY, sd, o) => { o = o || {}; const hor = C.mixc(o.h0 || [150, 104, 118], o.h1 || [252, 172, 106], up), hor2 = C.mixc(o.g0 || [200, 160, 170], o.g1 || [255, 228, 172], up);
        V.sky(ctx, [[0, C.mixc(o.top0 || [6, 8, 22], [20, 24, 52], up)], [0.5, C.mixc(o.mid0 || [30, 30, 58], [96, 72, 98], up)], [0.8, hor], [1, hor2]], 0, o.hz || 860);
        if (o.stars) D.stars(ctx, T, o.stars, sd + 3, 220, 600, 0.002);
        const [sx, sy] = V.proj(cam, 0.05, sunX, sunY); if (!o.noSun) { V.sun(ctx, sx, sy, 24, (0.35 + 0.65 * up) * (o.sunA ?? 1)); V.rays(ctx, sx, sy, T, (0.2 + 0.4 * up) * (o.sunA ?? 1), { n: 24, col: [255, 210, 150], seed: sd }); }
        if (!o.noRange) V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: (o.hz || 860) - 14, amp: o.amp || 110, freq: 0.002, seed: sd + 11, col: C.mixc(hor, [50, 40, 62], 0.5), colB: C.mixc(hor, [34, 28, 44], 0.65), rim: hor2, rimA: 0.3, sunX: sx }); V.haze(ctx, (o.hz || 860) - 20, 80, hor, 0.42); });
        if (!o.noTrees) V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: o.hz || 860, col: C.mixc(hor, [8, 7, 12], 0.86), h: 48, seed: sd + 5, win: 0 }); V.haze(ctx, o.hz || 860, 30, hor, 0.25); });
        return { hor, hor2, sx, sy }; };
      // ---- íconos de luz (unidades −1..1): 0 hoja, 1 luciérnaga, 2 girasol, 3 concha, 4 tortuga
      const ICO = (() => { const L = [];
        const leaf = []; for (let q = 0; q <= 16; q++) leaf.push([-0.9 + 1.8 * q / 16, -0.5 * Math.sin(Math.PI * q / 16)]); for (let q = 16; q >= 0; q--) leaf.push([-0.9 + 1.8 * q / 16, 0.5 * Math.sin(Math.PI * q / 16)]);
        L.push([leaf, [[-0.9, 0], [0.75, 0]], [[-0.9, 0], [-1.1, 0.25]]]);
        const ring = (cx, cy, r, n) => Array.from({ length: n + 1 }, (_, k) => [cx + r * Math.cos(k / n * 6.283), cy + r * Math.sin(k / n * 6.283)]);
        L.push([ring(0, 0.25, 0.32, 20), [[-0.1, -0.1], [-0.65, -0.55]], [[0.1, -0.1], [0.65, -0.55]], [[-0.05, -0.15], [-0.2, -0.75]], [[0.05, -0.15], [0.2, -0.75]]]);
        const sf = [ring(0, 0, 0.36, 24)]; for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283; sf.push([[0.46 * Math.cos(a), 0.46 * Math.sin(a)], [0.85 * Math.cos(a), 0.85 * Math.sin(a)]]); } L.push(sf);
        const sp = []; for (let k = 0; k <= 60; k++) { const th = k / 60 * 4.2 * Math.PI, r = 0.9 * Math.exp(-0.2 * th); sp.push([r * Math.cos(th) * 1.1, r * Math.sin(th) * 0.8]); } L.push([sp, [[-0.95, 0.1], [-1.0, 0.7], [-0.4, 0.75]]]);
        const tu = []; for (let k = 0; k <= 24; k++) { const a = Math.PI + k / 24 * Math.PI; tu.push([0.7 * Math.cos(a), 0.15 + 0.55 * Math.sin(a)]); } tu.push([-0.7, 0.15]);
        L.push([tu, ring(0.92, -0.05, 0.18, 14), [[0.35, 0.15], [0.7, 0.55]], [[-0.4, 0.15], [-0.75, 0.5]], [[-0.7, 0.15], [-0.95, 0.25]]]);
        return L; })();
      const icon = (k, x, y, s, a, upto, o) => { o = o || {}; if (a <= 0.01) return; const segs = ICO[k], n = segs.length; upto = upto ?? 1;
        segs.forEach((sg, i) => { const u = C.clamp(upto * n - i); if (u <= 0) return; glowLine(sg.map(([px, py]) => [x + px * s, y + py * s]), o.w || 2.2, o.col || WARM2, a, u); }); };
      // ---- sobre de luz (centro x, y) con el ícono del remitente
      const envelope = (x, y, w, a, lit, k, rot) => { if (a <= 0.01) return; const h = w * 0.62; ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate(rot ?? (hsh(k + 1) - 0.5) * 0.12);
        C.glow(ctx, 0, 0, w * 1.1, WARM, 0.35 * lit);
        ctx.fillStyle = "rgba(0,0,0,0.35)"; ctx.fillRect(-w / 2 + 5, -h / 2 + 7, w, h);
        ctx.fillStyle = C.rgba(C.mixc([150, 126, 98], [244, 214, 168], lit), 1); ctx.fillRect(-w / 2, -h / 2, w, h);
        ctx.strokeStyle = "rgba(90,60,36,0.6)"; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(-w / 2, -h / 2); ctx.lineTo(0, h * 0.08); ctx.lineTo(w / 2, -h / 2); ctx.moveTo(-w / 2, h / 2); ctx.lineTo(-w * 0.12, -h * 0.02); ctx.moveTo(w / 2, h / 2); ctx.lineTo(w * 0.12, -h * 0.02); ctx.stroke();
        ctx.restore(); if (k != null) icon(k, x, y + h * 0.18, w * 0.15, a * (0.5 + 0.5 * lit), 1, { w: 1.6, col: [255, 170, 90] }); };
      // ---- hoja de otoño
      const LEAFC = [[214, 96, 40], [236, 150, 52], [180, 62, 34], [246, 186, 76], [200, 120, 44]];
      const leaf = (x, y, s, rot, col, a) => { if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate(rot); ctx.fillStyle = C.rgba(col, 1);
        ctx.beginPath(); ctx.moveTo(-s, 0); ctx.quadraticCurveTo(-s * 0.2, -s * 0.62, s, 0); ctx.quadraticCurveTo(-s * 0.2, s * 0.62, -s, 0); ctx.fill();
        ctx.strokeStyle = C.rgba(C.mixc(col, [60, 20, 10], 0.5), 0.8); ctx.lineWidth = Math.max(0.8, s * 0.06); ctx.beginPath(); ctx.moveTo(-s * 1.2, 0); ctx.lineTo(s * 0.8, 0); ctx.stroke(); ctx.restore(); };
      // ---- árbol de ramas (caducifolio). leaves 0..1, fall = [t0, t1] (las hojas se van soltando), bloom 0..1 (flores de primavera)
      const tree = (x, y, h, sd, o) => { o = o || {}; const r = C.rng(sd), segs = [], tips = [];
        const grow = (x0, y0, ang, len, w, d) => { const x1 = x0 + Math.sin(ang) * len, y1 = y0 - Math.cos(ang) * len; segs.push([x0, y0, x1, y1, w, d]);
          if (d >= 4) { tips.push([x1, y1]); return; } const nb = d < 1 ? 3 : 2;
          for (let k = 0; k < nb; k++) { const da = (k - (nb - 1) / 2) * (0.62 + r() * 0.3) + (r() - 0.5) * 0.25; grow(x1, y1, ang * 0.7 + da, len * (0.7 + r() * 0.1), w * 0.6, d + 1); }
          if (d >= 2) tips.push([x1, y1]); };
        grow(x, y, 0, h * 0.34, h * 0.075, 0);
        const sw = (px, py) => px + Math.sin(T * 0.9 + py * 0.01) * Math.max(0, (y - py) / h) * 7 * (o.wind ?? 1);
        ctx.save(); ctx.lineCap = "round"; ctx.strokeStyle = o.fill || "#070506";
        for (const [x0, y0, x1, y1, w] of segs) { ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(sw(x0, y0), y0); ctx.lineTo(sw(x1, y1), y1); ctx.stroke(); }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA); for (const [x0, y0, x1, y1, w] of segs) { ctx.lineWidth = Math.max(1, w * 0.18); ctx.beginPath(); ctx.moveTo(sw(x0, y0) + w * 0.42 * (o.light || 1), y0); ctx.lineTo(sw(x1, y1) + w * 0.42 * (o.light || 1), y1); ctx.stroke(); } }
        ctx.restore();
        const ls = o.ls || h * 0.024, gy = o.groundY ?? y;
        tips.forEach(([tx, ty], i) => { for (let k = 0; k < 4; k++) { const id = i * 4 + k, lx = tx + (hsh(id * 7.1) - 0.5) * h * 0.09, ly = ty + (hsh(id * 3.3 + 1) - 0.5) * h * 0.07, col = LEAFC[id % 5];
          const keep = hsh(id * 5.7 + 2) < (o.leaves ?? 0);
          if (o.fall) { const td = C.lerp(o.fall[0], o.fall[1], hsh(id * 13.7 + 4)), q = T - td;
            if (q < 0) leaf(sw(lx, ly), ly, ls, hsh(id) * 6.283, col, 1);
            else { const fy = Math.min(gy - 3, ly + q * (60 + 40 * hsh(id + 9))), fx = sw(lx, ly) + Math.sin(q * 1.8 + id) * 26 + q * (o.drift ?? 30) * (fy < gy - 3 ? 1 : 0) + (fy >= gy - 3 ? (gy - ly) / (60 + 40 * hsh(id + 9)) * (o.drift ?? 30) : 0);
              leaf(fx, fy, ls, hsh(id) * 6.283 + (fy < gy - 3 ? q * 2.2 : 0), fy >= gy - 3 ? C.mixc(col, [40, 22, 16], 0.55) : col, 1); } }
          else if (keep) leaf(sw(lx, ly), ly, ls, hsh(id) * 6.283, col, 1);
          if ((o.bloom || 0) > 0.01 && k < 2) { const b = C.clamp(o.bloom * 1.6 - hsh(id + 30) * 0.6); if (b > 0.01) { const bx = sw(lx, ly), br = ls * 0.7 * b;
            ctx.save(); ctx.fillStyle = C.rgba([255, 214, 222], 0.95); for (let p = 0; p < 5; p++) { const a = p / 5 * 6.283 + id; ctx.beginPath(); ctx.arc(bx + Math.cos(a) * br * 0.7, ly + Math.sin(a) * br * 0.7, br * 0.6, 0, 6.283); ctx.fill(); } ctx.restore();
            dot(bx, ly, br * 0.35, [255, 236, 170], 0.9); C.glow(ctx, bx, ly, br * 4, [255, 200, 200], 0.25 * b); } }
          if ((o.buds || 0) > 0.01 && k === 0) { dot(sw(tx, ty), ty, 2.4, [255, 220, 160], 0.7 * o.buds); C.glow(ctx, sw(tx, ty), ty, 14, WARM, 0.3 * o.buds); } } }); };
      // ---- luciérnaga
      const ff = (x, y, I, col, s) => { if (I <= 0.01) return; s = s || 1; C.glow(ctx, x, y, 34 * s, col || [210, 255, 120], 0.55 * I); dot(x, y, 2.6 * s, [250, 255, 214], I); };
      const pulse = (ph, kind) => { const u = ((ph % 1) + 1) % 1; if (kind === 0) return Math.exp(-Math.pow((u - 0.2) / 0.05, 2));
        if (kind === 1) return Math.max(...[0.15, 0.3, 0.45].map((c) => Math.exp(-Math.pow((u - c) / 0.03, 2))));
        return 0.25 + 0.75 * Math.exp(-Math.pow((u - 0.5) / 0.18, 2)); };
      // ---- girasol. face: −1 mira a la izquierda (oeste), +1 a la derecha (este), 0 a la cámara. bloom 0 botón .. 1 flor
      const sunflower = (x, y, h, face, bloom, o) => { o = o || {}; const R = h * (0.07 + 0.09 * bloom), hx = x + face * h * 0.06 + Math.sin(T * 0.8 + x) * 3, hy = y - h;
        ctx.save(); ctx.strokeStyle = o.fill || "#0a0c07"; ctx.lineCap = "round"; ctx.lineWidth = h * 0.022; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x - face * h * 0.04, y - h * 0.55, hx - face * R * 0.4, hy + R * 0.6); ctx.stroke();
        ctx.fillStyle = o.fill || "#0a0c07"; for (const [q, sgn] of [[0.35, -1], [0.55, 1], [0.75, -1]]) { const lx = x - face * h * 0.04 * q * 2, ly = y - h * q; ctx.save(); ctx.translate(lx, ly); ctx.rotate(sgn * 0.9); ctx.beginPath(); ctx.ellipse(sgn * h * 0.06, 0, h * 0.07, h * 0.035, 0, 0, 6.283); ctx.fill(); ctx.restore(); }
        const af = Math.abs(face), rx = R * (1 - 0.68 * af), cx = hx + face * R * 0.3;
        ctx.fillStyle = "#11160b"; ctx.beginPath(); ctx.ellipse(hx - face * R * 0.12, hy, R * (1 - 0.5 * af) * 1.05, R * 1.05, 0, 0, 6.283); ctx.fill();
        const pc = C.mixc([150, 110, 30], o.light || [255, 196, 50], o.lit ?? 0.7), np = 20;
        if (bloom > 0.05) for (let k = 0; k < np; k++) { const a = k / np * 6.283 + 0.1, ex = cx + Math.cos(a) * rx, ey = hy + Math.sin(a) * R, L = R * 0.62 * bloom;
          ctx.save(); ctx.translate(ex, ey); ctx.rotate(Math.atan2(Math.sin(a) * R, Math.cos(a) * rx)); ctx.fillStyle = C.rgba(C.mixc(pc, [255, 230, 120], hsh(k) * 0.3), 0.95); ctx.beginPath(); ctx.ellipse(L * 0.45, 0, L * 0.55, R * 0.13, 0, 0, 6.283); ctx.fill(); ctx.restore(); }
        else { ctx.fillStyle = "#1a2410"; for (let k = 0; k < 10; k++) { const a = k / 10 * 6.283; ctx.beginPath(); ctx.ellipse(cx + Math.cos(a) * rx * 0.9, hy + Math.sin(a) * R * 0.9, R * 0.25, R * 0.12, a, 0, 6.283); ctx.fill(); } }
        ctx.fillStyle = C.rgba([46, 28, 14], 1); ctx.beginPath(); ctx.ellipse(cx, hy, rx * 0.92, R * 0.92, 0, 0, 6.283); ctx.fill();
        if (bloom > 0.05) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let k = 0; k < 40; k++) { const a = k * 2.4, rr = Math.sqrt(k / 40) * 0.85; ctx.fillStyle = C.rgba([255, 170, 70], 0.12 * (o.lit ?? 0.7)); ctx.fillRect(cx + Math.cos(a) * rr * rx, hy + Math.sin(a) * rr * R, 2, 2); } ctx.restore(); }
        if ((o.warmA || 0) > 0.01) C.glow(ctx, cx, hy, R * 2.6, WARM, 0.4 * o.warmA);
        ctx.restore(); return [cx, hy, R]; };
      // ---- abeja
      const bee = (x, y, s, ph) => { ctx.save(); ctx.translate(x, y); ctx.fillStyle = "rgba(230,230,240,0.35)"; const fl = Math.sin(ph * 40) * 0.5;
        ctx.beginPath(); ctx.ellipse(-2 * s, -7 * s, 7 * s, 3.5 * s, -0.6 + fl, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.ellipse(3 * s, -7 * s, 7 * s, 3.5 * s, 0.6 - fl, 0, 6.283); ctx.fill();
        ctx.fillStyle = "#c79a2a"; ctx.beginPath(); ctx.ellipse(0, 0, 8 * s, 5 * s, 0, 0, 6.283); ctx.fill(); ctx.fillStyle = "#1a1208"; ctx.fillRect(-3 * s, -5 * s, 2.2 * s, 10 * s); ctx.fillRect(2 * s, -5 * s, 2.2 * s, 10 * s); ctx.restore(); };
      // ---- concha (abertura a la izquierda). s = medio ancho
      const shell = (x, y, s, rot, o) => { o = o || {}; ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0); const lit = o.lit ?? 0.6;
        const g = ctx.createLinearGradient(0, -s * 0.7, 0, s * 0.6); g.addColorStop(0, C.rgba(C.mixc([120, 96, 78], [238, 206, 168], lit), 1)); g.addColorStop(1, C.rgba([60, 44, 36], 1)); ctx.fillStyle = g;
        ctx.beginPath(); ctx.moveTo(-s * 0.95, s * 0.25); ctx.quadraticCurveTo(-s * 0.9, -s * 0.7, s * 0.1, -s * 0.62); ctx.quadraticCurveTo(s * 0.9, -s * 0.5, s * 1.45, -s * 0.28); ctx.quadraticCurveTo(s * 0.9, s * 0.1, s * 0.4, s * 0.55); ctx.quadraticCurveTo(-s * 0.4, s * 0.72, -s * 0.95, s * 0.25); ctx.fill();
        ctx.strokeStyle = C.rgba([80, 56, 40], 0.7); ctx.lineWidth = Math.max(1, s * 0.035); for (let k = 0; k < 4; k++) { const xx = s * (0.15 + k * 0.3); ctx.beginPath(); ctx.moveTo(xx - s * 0.1, -s * (0.58 - k * 0.08)); ctx.quadraticCurveTo(xx + s * 0.12, -s * 0.1, xx - s * 0.05, s * (0.5 - k * 0.12)); ctx.stroke(); }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || WARM2, o.rimA); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-s * 0.9, -s * 0.2); ctx.quadraticCurveTo(-s * 0.7, -s * 0.66, s * 0.1, -s * 0.62); ctx.quadraticCurveTo(s * 0.9, -s * 0.5, s * 1.45, -s * 0.28); ctx.stroke(); ctx.globalCompositeOperation = "source-over"; }
        ctx.fillStyle = "#1b0f0a"; ctx.beginPath(); ctx.ellipse(-s * 0.62, s * 0.1, s * 0.3, s * 0.4, 0.3, 0, 6.283); ctx.fill(); ctx.restore(); };
      // ---- cangrejo ermitaño mirando a la izquierda. (x, y) = suelo bajo el cuerpo; s = tamaño del cuerpo; sh = tamaño de su concha (0 = sin concha); walk = fase
      const crab = (x, y, s, sh, o) => { o = o || {}; const wp = o.walk || 0, col = o.col || [176, 74, 42], dk = C.mixc(col, [20, 8, 6], 0.55);
        ctx.save(); ctx.lineCap = "round"; ctx.lineJoin = "round";
        if (sh <= 0.01 || o.out) { const ab = o.ab ?? 1; ctx.fillStyle = C.rgba([226, 170, 150], 0.95); ctx.beginPath(); ctx.moveTo(x - s * 0.1, y - s * 0.55); ctx.quadraticCurveTo(x + s * 0.9 * ab, y - s * 0.95, x + s * 1.0 * ab, y - s * 0.35); ctx.quadraticCurveTo(x + s * 0.8 * ab, y - s * 0.05, x + s * 0.45 * ab, y - s * 0.2); ctx.quadraticCurveTo(x + s * 0.25, y - s * 0.3, x - s * 0.05, y - s * 0.25); ctx.closePath(); ctx.fill();
          ctx.strokeStyle = "rgba(150,90,80,0.6)"; ctx.lineWidth = 1.4; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.arc(x + s * 0.25 * k * ab, y - s * 0.5, s * 0.22, 0.6, 2.4); ctx.stroke(); } }
        ctx.strokeStyle = C.rgba(dk, 1); ctx.lineWidth = s * 0.08;
        for (let k = 0; k < 3; k++) { const ph = wp * 6.283 + k * 2.1, lift = Math.max(0, Math.sin(ph)) * s * 0.1, fx = x - s * (0.5 + k * 0.2) + Math.cos(ph) * s * 0.1, kx = x - s * (0.45 + k * 0.12), ky = y - s * (0.75 - k * 0.04);
          ctx.beginPath(); ctx.moveTo(x - s * 0.2, y - s * 0.45); ctx.lineTo(kx, ky); ctx.lineTo(fx, y - lift); ctx.stroke(); }
        ctx.fillStyle = C.rgba(col, 1); ctx.beginPath(); ctx.ellipse(x - s * 0.3, y - s * 0.5, s * 0.25, s * 0.2, 0, 0, 6.283); ctx.fill();
        ctx.beginPath(); ctx.ellipse(x - s * 0.78, y - s * 0.42, s * 0.26, s * 0.15, -0.25, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.ellipse(x - s * 0.62, y - s * 0.68, s * 0.15, s * 0.09, -0.4, 0, 6.283); ctx.fill();
        ctx.strokeStyle = C.rgba(col, 1); ctx.lineWidth = s * 0.04; const ey = Math.sin(T * 1.7 + x) * s * 0.03; ctx.beginPath(); ctx.moveTo(x - s * 0.42, y - s * 0.62); ctx.lineTo(x - s * 0.5, y - s * 0.98 + ey); ctx.moveTo(x - s * 0.36, y - s * 0.64); ctx.lineTo(x - s * 0.38, y - s * 0.96 - ey); ctx.stroke();
        ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(x - s * 0.5, y - s * 0.7); ctx.quadraticCurveTo(x - s * 0.9, y - s * 1.2, x - s * 1.2, y - s * 1.0 + ey); ctx.stroke();
        ctx.fillStyle = "#050303"; ctx.beginPath(); ctx.arc(x - s * 0.5, y - s * 0.99 + ey, s * 0.05, 0, 6.283); ctx.arc(x - s * 0.38, y - s * 0.97 - ey, s * 0.05, 0, 6.283); ctx.fill();
        if ((o.rimA || 0) > 0.01) C.glow(ctx, x - s * 0.5, y - s * 0.6, s * 1.2, o.rim || WARM, 0.18 * o.rimA);
        ctx.restore();
        if (sh > 0.01 && !o.out) shell(x + s * 0.55 * sh, y - s * 0.42 * sh, s * 0.75 * sh, (o.rot || 0) + Math.sin(T * 3 + x) * (o.wob || 0), { lit: o.lit ?? 0.55, rim: o.rim, rimA: o.rimA }); };
      // ---- tortuga recién nacida mirando a la derecha. (x, y) = suelo; s = largo del caparazón; ph = fase de las aletas
      const turtle = (x, y, s, ph, o) => { o = o || {}; ctx.save(); const fl = Math.sin(ph * 6.283);
        ctx.fillStyle = "#0d0c0a"; ctx.save(); ctx.translate(x + s * 0.28, y - s * 0.12); ctx.rotate(0.5 + fl * 0.6); ctx.beginPath(); ctx.ellipse(s * 0.22, 0, s * 0.3, s * 0.07, 0, 0, 6.283); ctx.fill(); ctx.restore();
        ctx.save(); ctx.translate(x - s * 0.3, y - s * 0.08); ctx.rotate(2.6 - fl * 0.4); ctx.beginPath(); ctx.ellipse(s * 0.12, 0, s * 0.14, s * 0.05, 0, 0, 6.283); ctx.fill(); ctx.restore();
        ctx.beginPath(); ctx.ellipse(x + s * 0.56, y - s * 0.2 - Math.abs(fl) * s * 0.02, s * 0.16, s * 0.12, 0.2, 0, 6.283); ctx.fill(); ctx.fillRect(x + s * 0.3, y - s * 0.26, s * 0.2, s * 0.12);
        const g = ctx.createLinearGradient(0, y - s * 0.5, 0, y); g.addColorStop(0, "#4a4236"); g.addColorStop(1, "#14120e"); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(x, y - s * 0.12, s * 0.5, s * 0.32, 0, Math.PI, 0); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = "rgba(120,110,90,0.35)"; ctx.lineWidth = 1.2; for (let k = -1; k <= 1; k++) { ctx.beginPath(); ctx.moveTo(x + k * s * 0.22, y - s * 0.12); ctx.lineTo(x + k * s * 0.16, y - s * 0.4); ctx.stroke(); }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || COLD2, o.rimA); ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(x, y - s * 0.12, s * 0.5, s * 0.32, 0, Math.PI * 1.45, Math.PI * 2); ctx.stroke(); ctx.beginPath(); ctx.arc(x + s * 0.58, y - s * 0.22, s * 0.13, -1.4, 0.4); ctx.stroke(); }
        ctx.restore(); };
      // ---- mar visto de lado: horizonte hz, orilla en yS(x); devuelve yS
      const sea = (hz, shoreY, colTop, colBot, glow, o) => { o = o || {}; const wash = (o.wash ?? 1) * (14 * Math.sin(T * 0.7) + 6 * Math.sin(T * 1.9 + 1)), yS = (x) => shoreY + wash + 10 * V.fbm(x * 0.003 + T * 0.05, 7, 3) - (o.tilt || 0) * (x - 960);
        const g = ctx.createLinearGradient(0, hz, 0, shoreY + 40); g.addColorStop(0, C.rgba(colTop, 1)); g.addColorStop(1, C.rgba(colBot, 1)); ctx.fillStyle = g; ctx.fillRect(-700, hz, W + 1400, shoreY + 120 - hz);
        M.glints(ctx, T, hz + 2, shoreY + 20, glow, o.glintA ?? 0.5, o.seed || 3, 160, o.gx ?? null, o.gs || 0);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let k = 0; k < 4; k++) { const yy = C.lerp(hz + 20, shoreY, (k + ((T * 0.12) % 1)) / 4); ctx.strokeStyle = C.rgba(glow, 0.08 + 0.06 * k); ctx.lineWidth = 1 + k * 0.6; ctx.beginPath(); for (let x = -600; x <= W + 600; x += 20) { const yy2 = yy + 3 * Math.sin(x * 0.01 + T + k); x === -600 ? ctx.moveTo(x, yy2) : ctx.lineTo(x, yy2); } ctx.stroke(); } ctx.restore();
        return yS; };
      const sand = (yS, colTop, colBot, foam) => { ctx.save(); ctx.beginPath(); ctx.moveTo(-700, H + 600); for (let x = -700; x <= W + 700; x += 10) ctx.lineTo(x, yS(x)); ctx.lineTo(W + 700, H + 600); ctx.closePath();
        const g = ctx.createLinearGradient(0, 700, 0, 1000); g.addColorStop(0, C.rgba(colTop, 1)); g.addColorStop(1, C.rgba(colBot, 1)); ctx.fillStyle = g; ctx.fill();
        if (foam > 0.01) { ctx.globalCompositeOperation = "lighter"; for (const [dy, w, a] of [[0, 3, 0.7], [6, 8, 0.18]]) { ctx.strokeStyle = C.rgba([235, 240, 255], a * foam); ctx.lineWidth = w; ctx.beginPath(); for (let x = -700; x <= W + 700; x += 10) x === -700 ? ctx.moveTo(x, yS(x) + dy) : ctx.lineTo(x, yS(x) + dy); ctx.stroke(); } }
        ctx.restore(); };
      const flakes = (a, n, sd) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(235,240,255,${0.7 * a})`;
        for (let i = 0; i < n; i++) { const sp = 30 + 50 * hsh(i + sd), x = ((hsh(i * 3 + sd) * (W + 200) + Math.sin(T * 0.6 + i) * 30 + T * 12) % (W + 200)) - 100, y = ((hsh(i * 7 + sd) * (H + 100) + T * sp) % (H + 100)) - 50, r = 1 + 2.2 * hsh(i + 4);
          ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); } ctx.restore(); };
      const sack = (x, y, s) => { ctx.save(); ctx.fillStyle = "#0a0807"; ctx.beginPath(); ctx.moveTo(x - 30 * s, y); ctx.quadraticCurveTo(x - 36 * s, y - 44 * s, x - 6 * s, y - 52 * s); ctx.lineTo(x + 6 * s, y - 52 * s); ctx.quadraticCurveTo(x + 36 * s, y - 44 * s, x + 30 * s, y); ctx.closePath(); ctx.fill(); ctx.fillRect(x - 9 * s, y - 62 * s, 18 * s, 12 * s); ctx.restore(); };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

ENV_X = [600, 780, 960, 1140, 1320]
ENV_Y = [480, 425, 405, 425, 480]

# ---------------------------------------------------------------- CH0 intro: amanecer en la colina; cinco sobres de luz bajan del cielo
ST0 = """
      const EX = [600, 780, 960, 1140, 1320], EY = [480, 425, 405, 425, 480], TK = [5.9, 6.9, 8.2, 9.5, 10.7];
      const shot = T < 13.0 ? 0 : 1;
      const up = P(-1, 27), cam = shot === 0 ? { x: K([[-1, -40], [13, 30]]), y: 0, z: K([[-1, 1.0], [13, 1.06]]), fx: 960, fy: 866 } : { x: K([[13, 0], [28, 20]]), y: 0, z: K([[13, 1.12], [28, 1.22]]), fx: 960, fy: 866 };
      const L = outside(cam, 0.25 + 0.6 * up, 1540, C.lerp(880, 800, up), 21, { stars: 0.5 * (1 - up) });
      V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 13, 15], [3, 3, 4], { seed: 5, rim: L.hor2, rimA: 0.45 });
        V.grass(ctx, T, yG, -400, 2300, { n: 140, seed: 21, h: 16, col: "#0a0808", skip: (x) => Math.abs(x - 960) < 50 });
        V.longShadow(ctx, 960, 866, 240, 0.5, -1);
        const lk = shot === 0 ? 0.15 + 0.55 * P(5.5, 8) : 0.6 - 0.35 * P(22, 25);
        fig(960, 866, 320, { look: lk, coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.7, light: 1, glow: 0.25 + 0.2 * P(24, 26), seed: 1.3 });
        for (let k = 0; k < 5; k++) { const q = P(TK[k] - 0.2, TK[k] + 1.6); if (q <= 0.001) continue;
          let x = EX[k] + Math.sin((1 - q) * 5 + k) * 60 * (1 - q), y = C.lerp(-120, EY[k], q) + Math.sin(T * 1.1 + k) * 6;
          if (shot === 1) { const d = P(24.0, 26.6); x = C.lerp(EX[k], 960 + (k - 2) * 70, d); y = C.lerp(EY[k] + Math.sin(T * 1.1 + k) * 6, 610 - Math.abs(k - 2) * 18, d); }
          envelope(x, y, 92, 1, 0.55 + 0.45 * PL(18.8, 19.6, 24, 25) + 0.4 * P(24.5, 26.5), k, Math.sin(T * 0.9 + k) * 0.08); }
      });
      V.motes(ctx, T, { n: 80, alpha: 0.45, cam: cam, seed: 13 });
      V.grade(ctx, { warm: 0.35 + 0.4 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.3 * (1 - up) });
      if (shot === 0) dip(P(12.5, 13.0)); else dip(1 - P(13.0, 13.6));
"""

# ---------------------------------------------------------------- CH1 el árbol en otoño
ST1 = """
      const shot = T < 16.0 ? 0 : (T < 28.6 ? 1 : 2);
      if (shot === 0) {
        // el árbol grande de otoño; el viento suelta las hojas (desde 7.6); tú debajo, mirando hacia arriba
        const cam = { x: K([[-1, 40], [16, -30]]), y: 0, z: K([[-1, 1.12], [16, 1.0]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.55, 1560, 820, 31, { h1: [246, 150, 96], g1: [255, 206, 150] });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [22, 14, 12], [4, 3, 3], { seed: 9, rim: L.hor2, rimA: 0.4 });
          for (let i = 0; i < 60; i++) leaf(300 + hsh(i) * 1400, yG(300 + hsh(i) * 1400) + 2, 9, hsh(i + 3) * 6.28, C.mixc(LEAFC[i % 5], [40, 20, 14], 0.55), 1);
          tree(1080, yG(1080) + 4, 520, 7, { fall: [7.4, 15.5], drift: 34, groundY: 868, rim: L.hor2, rimA: 0.35, ls: 13 });
          V.grass(ctx, T, yG, -300, 2300, { n: 110, seed: 29, h: 14, col: "#0a0707" });
          V.longShadow(ctx, 720, 866, 220, 0.5, -1);
          fig(720, 866, 300, { look: 0.7 * P(4.5, 7.5), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.65, light: 1, glow: 0.2, seed: 2.1 }); });
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 19 });
        V.grade(ctx, { warm: 0.55, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.2 });
        dip(P(15.5, 16.0));
      } else if (shot === 1) {
        // primer plano de una rama: lo que sirve vuelve a la rama (18.2–21), cada hoja se suelta y su herida se cierra (21.8–24.3), llega el frío (25+)
        const cam = { x: K([[16, -20], [28.6, 30]]), y: 0, z: K([[16, 1.0], [28.6, 1.06]]), fx: 960, fy: 560 };
        const cold = P(24.5, 28);
        V.sky(ctx, [[0, C.mixc([30, 22, 30], [14, 18, 34], cold)], [0.6, C.mixc([110, 64, 52], [60, 64, 92], cold)], [1, C.mixc([210, 130, 80], [130, 140, 170], cold)]], 0, H);
        for (let i = 0; i < 16; i++) C.glow(ctx, hsh(i) * W, 200 + hsh(i + 5) * 700, 80 + 80 * hsh(i + 9), C.mixc([255, 170, 100], [170, 190, 230], cold), 0.18);
        V.camLayer(ctx, cam, 1.0, () => { const br = curve(80, 760, 1840, 360, 40, 60);
          ctx.save(); ctx.lineCap = "round"; ctx.strokeStyle = "#0b0807"; for (let i = 0; i < br.length - 1; i++) { ctx.lineWidth = C.lerp(46, 14, i / 60); ctx.beginPath(); ctx.moveTo(br[i][0], br[i][1]); ctx.lineTo(br[i + 1][0], br[i + 1][1]); ctx.stroke(); }
          ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(C.mixc(WARM2, COLD2, cold), 0.3); ctx.lineWidth = 2.5; ctx.beginPath(); br.forEach((p, i) => { const yy = p[1] - C.lerp(22, 7, i / 60); i ? ctx.lineTo(p[0], yy) : ctx.moveTo(p[0], yy); }); ctx.stroke(); ctx.restore();
          const TW = [[18, 70, -110], [26, -40, 120], [33, 60, -100], [40, -30, 110], [47, 50, -90]];
          TW.forEach(([bi, dx, dy], j) => { const b = br[bi], ex = b[0] + dx, ey = b[1] + dy * 0.75, td = 21.8 + j * 0.5, q = T - td;
            ctx.save(); ctx.strokeStyle = "#0b0807"; ctx.lineCap = "round"; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(b[0], b[1]); ctx.quadraticCurveTo(b[0] + dx * 0.3, b[1] + dy * 0.5, ex, ey); ctx.stroke(); ctx.restore();
            const sway = Math.sin(T * 1.3 + j) * 0.12, col = C.mixc(LEAFC[j], [120, 70, 40], 0.4 * P(18.4, 21.5));
            if (q < 0) leaf(ex + Math.cos(1.3 + sway) * 62, ey + Math.sin(1.3 + sway) * 62, 64, 1.3 + sway, col, 1);
            else { const fx = ex + 40 + Math.sin(q * 1.6 + j) * 50 + q * 30, fy = ey + 46 + q * q * 70 + q * 90; leaf(fx, fy, 64, 1.3 + q * 1.5, col, 1); }
            const sc = PL(td - 0.05, td + 0.3, td + 1.6, td + 2.6); C.glow(ctx, ex, ey, 30, WARM, 0.8 * sc); dot(ex, ey, 6, [255, 230, 180], sc);
            ctx.save(); ctx.fillStyle = "rgba(60,40,30,0.9)"; ctx.beginPath(); ctx.arc(ex, ey, 6 * P(td + 1.2, td + 2.6), 0, 6.283); ctx.fill(); ctx.restore();
            const fl = PL(18.2, 18.8, 21.6, 22.4); if (fl > 0.01) for (let i = 0; i < 8; i++) { const u = ((T * 0.45 + i / 8 + j * 0.13) % 1), lx = ex + Math.cos(1.3) * 62, ly = ey + Math.sin(1.3) * 62;
              let px, py; if (u < 0.4) { const v = u / 0.4; px = C.lerp(lx, ex, v); py = C.lerp(ly, ey, v); } else if (u < 0.6) { const v = (u - 0.4) / 0.2; px = C.lerp(ex, b[0], v); py = C.lerp(ey, b[1], v); } else { const v = (u - 0.6) / 0.4, bi2 = Math.max(0, Math.round(bi - v * bi)); px = br[bi2][0]; py = br[bi2][1] - 4; }
              C.glow(ctx, px, py, 16, [210, 255, 140], 0.6 * fl); dot(px, py, 2.4, [240, 255, 200], fl); }
            const bu = P(19.0, 21.0); if (bu > 0.01) { const bx = b[0] + dx * 0.15, by = b[1] + dy * 0.2 - 8; ctx.save(); ctx.fillStyle = "#1a120c"; ctx.beginPath(); ctx.ellipse(bx, by, 6, 11, 0.4, 0, 6.283); ctx.fill(); ctx.restore(); C.glow(ctx, bx, by, 22, WARM, 0.35 * bu); } }); });
        flakes(P(25, 27.5), 70, 3);
        V.motes(ctx, T, { n: 40, alpha: 0.3 * (1 - cold), cam: cam, seed: 23 });
        V.grade(ctx, { warm: 0.5 * (1 - cold), sun: [1500, 300], floorA: 0.4, cool: 0.2 + 0.3 * cold });
        dip(1 - P(16.0, 16.6)); dip(P(28.1, 28.6));
      } else {
        // invierno al amanecer: caminas encorvado con tu carga; la sueltas (32.9) y te enderezas; el árbol florece (35.2)
        const cam = { x: K([[28.6, -40], [40, 20]]), y: 0, z: K([[28.6, 1.04], [40, 1.12]]), fx: 960, fy: 866 };
        const sp = P(34.8, 38.5), wk = P(28.6, 32.7), x = 560 + 260 * wk, drop = P(32.9, 33.6);
        const L = outside(cam, 0.3 + 0.6 * sp, 1560, C.lerp(860, 790, sp), 37, { h0: [130, 130, 160], g0: [180, 190, 210] });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, C.mixc([30, 32, 40], [20, 18, 16], sp), [4, 4, 6], { seed: 12, rim: L.hor2, rimA: 0.4 });
          tree(1180, yG(1180) + 4, 420, 11, { leaves: 0, buds: P(30, 33) * (1 - sp * 0.5), bloom: sp, rim: L.hor2, rimA: 0.35, ls: 12 });
          V.grass(ctx, T, yG, -300, 2300, { n: 90, seed: 33, h: 12, col: "#0b0a0c" });
          if (drop > 0.01) { const sy = 866 - (1 - drop) * 120 + 2; sack(x + 34, Math.min(866, sy), 1.05); }
          V.longShadow(ctx, x, 866, 230, 0.5, -1);
          fig(x, 866, 310, { walk: wk > 0.001 && wk < 0.999 ? wkp(x, 560, 310) : null, hunch: 0.85 * (1 - P(33.2, 35.2)), look: 0.5 * P(35.0, 37.0), bag: drop < 0.5, coat: "long", build: 1.06, fill: "#040305", rim: L.hor2, rimA: 0.55 + 0.25 * sp, light: 1, glow: 0.15 + 0.2 * sp, seed: 2.1 });
          if (drop < 0.5) sack(x - 20, 866 - 310 * 0.62, 1.2); });
        flakes(1 - P(31, 34), 60, 7);
        V.motes(ctx, T, { n: 70, alpha: 0.2 + 0.3 * sp, cam: cam, seed: 29 });
        V.grade(ctx, { warm: 0.15 + 0.55 * sp, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.4 * (1 - sp) });
        dip(1 - P(28.6, 29.2));
      }
"""

# ---------------------------------------------------------------- CH2 la luciérnaga
ST2 = """
      const shot = T < 9.0 ? 0 : (T < 17.2 ? 1 : (T < 29.5 ? 2 : 3));
      const night = (cam, sd) => { V.sky(ctx, [[0, [5, 8, 20]], [0.6, [16, 24, 50]], [1, [46, 56, 90]]], 0, 860); D.stars(ctx, T, 0.9, sd, 260, 640, 0.001);
        V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 90, freq: 0.002, seed: sd + 11, col: [16, 20, 36], colB: [10, 12, 24], rim: [120, 140, 200], rimA: 0.15, sunX: 1400 }); V.haze(ctx, 840, 70, [40, 50, 80], 0.4); });
        V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 862, col: [6, 8, 14], h: 60, seed: sd + 5, win: 0 }); }); };
      if (shot === 0) {
        // la pradera de noche; luces diminutas en el pasto
        const cam = { x: K([[-1, -30], [9, 30]]), y: 0, z: K([[-1, 1.0], [9, 1.08]]), fx: 960, fy: 866 };
        night(cam, 41);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [10, 14, 18], [2, 3, 5], { seed: 14, rim: [120, 150, 210], rimA: 0.25 });
          V.grass(ctx, T, yG, -300, 2300, { n: 150, seed: 41, h: 22, col: "#05070a" });
          for (let i = 0; i < 26; i++) { const x = 200 + hsh(i) * 1500 + Math.sin(T * 0.4 + i) * 30, y = 600 + hsh(i + 3) * 240 + Math.sin(T * 0.5 + i * 2) * 20; ff(x, y, pulse(T * 0.25 + hsh(i + 7), i % 3) * 0.9, [200, 255, 120], 1.0); }
          V.longShadow(ctx, 900, 866, 200, 0.4, -1);
          fig(900, 866, 300, { look: 0.25, coat: "jacket", hair: "long", build: 0.98, fill: "#030306", rim: [170, 200, 255], rimA: 0.75, light: 1, glow: 0.25, seed: 3.3 });
          ff(1040, 640 + Math.sin(T * 0.9) * 14, 0.6 + 0.4 * pulse(T * 0.3, 2), [220, 255, 140], 1.1); });
        V.grade(ctx, { warm: 0, floorA: 0.55, cool: 0.4 });
        dip(P(8.5, 9.0));
      } else if (shot === 1) {
        // primer plano: una luz que cabe en la punta de tu dedo
        const cam = { x: 0, y: 0, z: K([[9, 1.0], [17.2, 1.08]]), fx: 960, fy: 560 };
        V.sky(ctx, [[0, [3, 5, 14]], [1, [16, 22, 42]]], 0, H);
        for (let i = 0; i < 22; i++) { const I = pulse(T * 0.22 + hsh(i + 2), i % 3); C.glow(ctx, hsh(i) * W, 250 + hsh(i + 5) * 600, 50 + 60 * hsh(i + 9), [190, 255, 120], 0.25 * I); }
        V.camLayer(ctx, cam, 1.0, () => { const tx = 960, ty = 560 + Math.sin(T * 0.6) * 4;
          const fp = []; for (let k = 0; k <= 30; k++) { const q = k / 30; fp.push([C.lerp(1760, tx + 40, q) - Math.sin(q * Math.PI) * 30, C.lerp(1010, ty + 30, q) + Math.sin(q * Math.PI) * 40]); }
          ctx.save(); const ang = Math.atan2(fp[30][1] - fp[25][1], fp[30][0] - fp[25][0]), nx = -Math.sin(ang), ny = Math.cos(ang); ctx.fillStyle = "#0b0a10"; ctx.beginPath();
          fp.forEach(([px, py], k) => { const w = C.lerp(64, 44, k / 30); k ? ctx.lineTo(px + nx * w, py + ny * w) : ctx.moveTo(px + nx * w, py + ny * w); });
          ctx.arc(fp[30][0], fp[30][1], 44, ang + Math.PI / 2, ang - Math.PI / 2, true);
          for (let k = 30; k >= 0; k--) { const w = C.lerp(64, 44, k / 30); ctx.lineTo(fp[k][0] - nx * w, fp[k][1] - ny * w); } ctx.closePath(); ctx.fill();
          ctx.strokeStyle = "rgba(40,38,50,0.9)"; ctx.lineWidth = 3; for (const q of [12, 21]) { ctx.beginPath(); ctx.moveTo(fp[q][0] - nx * 30, fp[q][1] - ny * 30); ctx.quadraticCurveTo(fp[q][0] + 8, fp[q][1] - 4, fp[q][0] + nx * 20, fp[q][1] + ny * 20); ctx.stroke(); }
          ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = "rgba(200,255,150,0.28)"; ctx.lineWidth = 3; ctx.beginPath(); fp.forEach(([px, py], k) => { const w = C.lerp(64, 44, k / 30) - 3; k ? ctx.lineTo(px - nx * w, py - ny * w) : ctx.moveTo(px - nx * w, py - ny * w); }); ctx.stroke(); ctx.restore();
          const tipX = fp[30][0] + Math.cos(ang) * 10, tipY = fp[30][1] - 44;
          const I = 0.55 + 0.45 * pulse(T * 0.45, 2), bx = tipX, by = tipY - 8;
          ctx.save(); ctx.fillStyle = "#14110c"; ctx.beginPath(); ctx.ellipse(bx, by, 26, 10, -0.15, 0, 6.283); ctx.fill(); ctx.fillStyle = "rgba(160,170,190,0.25)"; ctx.beginPath(); ctx.ellipse(bx + 4, by - 9, 20, 7, -0.4 + Math.sin(T * 30) * 0.05, 0, 6.283); ctx.fill(); ctx.restore();
          C.glow(ctx, bx - 18, by + 2, 120, [200, 255, 120], 0.6 * I); C.glow(ctx, bx - 18, by + 2, 36, [230, 255, 170], 0.8 * I); dot(bx - 20, by + 2, 9, [245, 255, 200], I);
          const fade = P(13.4, 16.0); if (fade > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = `rgba(200,255,150,${0.12 * fade})`; ctx.setLineDash([6, 14]); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(bx - 20, by + 30); ctx.lineTo(bx - 260, 900); ctx.stroke(); ctx.restore(); } });
        V.grade(ctx, { warm: 0, floorA: 0.3, cool: 0.35 });
        dip(1 - P(9.0, 9.6)); dip(P(16.7, 17.2));
      } else if (shot === 2) {
        // cada especie con su ritmo: grupos de luces que parpadean distinto; un macho vuela en J y desde el pasto una hembra le responde
        const cam = { x: K([[17.2, 0], [29.5, 40]]), y: 0, z: K([[17.2, 1.0], [29.5, 1.1]]), fx: 960, fy: 866 };
        night(cam, 47);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [10, 14, 18], [2, 3, 5], { seed: 16, rim: [120, 150, 210], rimA: 0.25 });
          V.grass(ctx, T, yG, -300, 2300, { n: 150, seed: 47, h: 26, col: "#05070a" });
          const grp = [[380, 560, [210, 255, 110], 0, 0.34], [1540, 600, [255, 210, 110], 1, 0.22], [560, 760, [160, 255, 200], 2, 0.5]];
          grp.forEach(([gx, gy, col, kind, rate], gi) => { const a = P(17.4 + gi * 1.1, 18.6 + gi * 1.1); for (let i = 0; i < 9; i++) { const x = gx + (hsh(i + gi * 20) - 0.5) * 300 + Math.sin(T * 0.5 + i) * 20, y = gy + (hsh(i + gi * 20 + 5) - 0.5) * 160;
            ff(x, y, a * pulse(T * rate + i * 0.03, kind), col, 1.25); } });
          const m0 = P(23.0, 25.4), mt = (T - 21.0) / 3.0, mx = C.lerp(760, 1060, m0) + Math.sin(T * 0.7) * 20, my = C.lerp(560, 700, m0) + Math.sin(T * 1.1) * 12;
          const mp = T < 25.2 ? pulse(mt, 0) : 0.9, fp = T < 25.2 ? pulse(mt - 0.66, 0) : 0.9;
          const ma = P(20.6, 21.4); ff(mx, my, ma * (0.15 + 0.85 * mp), [220, 255, 120], 1.4);
          if (mp > 0.3 && ma > 0.5) { const pts = []; for (let k = 0; k <= 12; k++) { const q = k / 12; pts.push([mx - 40 + q * 40 - 10 * Math.sin(q * 3), my - 60 * (1 - q) + 30 * q * q]); } glowLine(pts, 1.5, [220, 255, 140], 0.35 * mp * ma, 1); }
          const fx = 1110, fy = 828; ff(fx, fy, ma * (0.1 + 0.9 * fp), [220, 255, 140], 1.2);
          const mt2 = P(25.2, 28.5); if (mt2 > 0.01) { glowLine(curve(mx, my, fx, fy, 40, 30), 1.4, [230, 255, 170], 0.35 * PL(25.2, 26, 28.4, 29.4), mt2); }
          V.longShadow(ctx, 900, 866, 200, 0.4, -1);
          fig(900, 866, 280, { look: 0.3, coat: "jacket", hair: "long", build: 0.98, fill: "#030306", rim: [170, 200, 255], rimA: 0.7, light: 1, glow: 0.2, seed: 3.3 }); });
        V.grade(ctx, { warm: 0, floorA: 0.55, cool: 0.4 });
        dip(1 - P(17.2, 17.8)); dip(P(29.0, 29.5));
      } else {
        // tú con tu propia luz, frente a la ciudad que brilla más fuerte; a lo lejos, alguien con el mismo ritmo te responde
        const cam = { x: K([[29.5, -20], [44, 30]]), y: 0, z: K([[29.5, 1.12], [44, 1.0]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, [3, 5, 14]], [0.6, [16, 18, 40]], [1, [60, 46, 70]]], 0, 860); D.stars(ctx, T, 0.6, 53, 220, 600, 0.001);
        V.camLayer(ctx, cam, 0.2, () => { const big = 1 - 0.5 * P(35, 37); for (let i = 0; i < 40; i++) { const x = 1250 + hsh(i) * 700, y = 790 + hsh(i + 3) * 50; C.glow(ctx, x, y, 40 + 60 * hsh(i + 2), [255, 220, 170], 0.25 * big * PL(29.6, 30.6, 99, 100)); dot(x, y, 2, [255, 240, 210], 0.8 * big); }
          V.range(ctx, { base: 846, amp: 80, freq: 0.002, seed: 61, col: [18, 20, 36], colB: [10, 12, 22], rim: [200, 170, 160], rimA: 0.15, sunX: 1500 }); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [10, 14, 18], [2, 3, 5], { seed: 18, rim: [140, 160, 210], rimA: 0.3 });
          V.grass(ctx, T, yG, -300, 2300, { n: 140, seed: 53, h: 24, col: "#05070a" });
          const myI = 0.35 + 0.65 * pulse(T * 0.33, 2), ox = 860, rx = 880 + Math.cos(T * 0.7) * 70, ry = 520 + Math.sin(T * 0.9) * 24;
          V.longShadow(ctx, ox, 866, 200, 0.4, -1);
          fig(ox, 866, 310, { look: 0.25 + 0.2 * P(37, 39), coat: "jacket", build: 1.04, fill: "#030306", rim: [190, 215, 255], rimA: 0.75, light: 1, glow: 0.12 + 0.2 * P(38, 41), seed: 1.3 });
          ff(rx, ry, myI, [230, 255, 150], 2.0); C.glow(ctx, rx, ry, 90, [220, 255, 150], 0.25 * myI);
          const fa = P(37.6, 39.4); if (fa > 0.01) { const qx = 1330, qy = 866; figA_(fa, qx, qy); ff(qx - 20 + Math.cos(T * 0.7 + 1) * 50, 560 + Math.sin(T * 0.9 + 2) * 20, fa * (0.35 + 0.65 * pulse(T * 0.33 - 0.12, 2)), [230, 255, 150], 1.8); }
          const ln = P(39.6, 41.8); if (ln > 0.01) glowLine(curve(rx, ry, 1310, 560, 50, 40), 1.3, [230, 255, 170], 0.3, ln); });
        V.grade(ctx, { warm: 0.1, sun: [1500, 800], floorA: 0.55, cool: 0.35 });
        dip(1 - P(29.5, 30.1));
      }
"""
ST2 = ST2.replace("figA_(fa, qx, qy);", "ctx.save(); ctx.globalAlpha *= fa; fig(qx, qy, 290, { flip: true, look: 0.2, coat: \"long\", hair: \"bun\", build: 0.96, fill: \"#030306\", rim: [190, 215, 255], rimA: 0.7, light: -1, glow: 0.2, seed: 4.4 }); ctx.restore();")

# ---------------------------------------------------------------- CH3 el girasol
ST3 = """
      const shot = T < 8.4 ? 0 : (T < 17.4 ? 1 : (T < 30.0 ? 2 : 3));
      const fieldSF = (yG, face, lit, sd, x0, x1, skip) => { for (let i = 0; i < 26; i++) { const x = C.lerp(x0, x1, (i + hsh(i + sd)) / 26); if (skip && Math.abs(x - skip) < 120) continue; const hh = 150 + 70 * hsh(i + sd + 3);
        sunflower(x, yG(x) + 6, hh, face, 1, { fill: "#07080a", lit: lit * 0.6, light: [230, 170, 60] }); } };
      if (shot === 0) {
        // corres detrás del sol que se va (hacia la izquierda)
        const cam = { x: K([[-1, 60], [8.4, -60]]), y: 0, z: K([[-1, 1.05], [8.4, 1.0]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.45 - 0.25 * P(-1, 8.4), 420, C.lerp(780, 840, P(-1, 8.4)), 71, { h1: [250, 150, 90], g1: [255, 200, 130] });
        const x = 1180 - 360 * P(-1, 8.2);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [20, 14, 12], [4, 3, 3], { seed: 21, rim: L.hor2, rimA: 0.4 });
          fieldSF(yG, -0.9, 0.5, 3, -200, 2200, x);
          V.grass(ctx, T, yG, -300, 2300, { n: 90, seed: 71, h: 14, col: "#0a0707" });
          V.longShadow(ctx, x, 866, 260, 0.5, 1);
          fig(x, 866, 310, { flip: true, walk: wkp(1180 - x, 0, 310) * 1.4, lean: 0.12, hunch: 0.15, coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.65, light: -1, glow: 0.15, seed: 2.6 }); });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 31 });
        V.grade(ctx, { warm: 0.5, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.25 });
        dip(P(7.9, 8.4));
      } else if (shot === 1) {
        // el girasol joven: el sol cruza de este (derecha) a oeste (izquierda) y la cabeza lo sigue; de noche regresa al este
        const day = P(8.6, 12.9), nt = P(13.0, 14.2) * (1 - P(16.6, 17.4)), back = P(13.6, 16.4);
        const an = Math.PI * (0.08 + 0.84 * day), sx = 960 + Math.cos(an) * 760, sy = 820 - Math.sin(an) * 520;
        const cam = { x: 0, y: 0, z: K([[8.4, 1.0], [17.4, 1.05]]), fx: 960, fy: 866 };
        V.sky(ctx, [[0, C.mixc([30, 44, 90], [3, 5, 14], nt)], [0.6, C.mixc([110, 120, 160], [10, 14, 32], nt)], [1, C.mixc([240, 190, 140], [26, 30, 52], nt)]], 0, 860);
        D.stars(ctx, T, nt, 77, 240, 640, 0.001);
        if (nt < 0.95) { V.sun(ctx, sx, sy, 26, 1 - nt); V.rays(ctx, sx, sy, T, 0.35 * (1 - nt), { n: 20, col: [255, 220, 160], seed: 7 }); glowLine(Array.from({ length: 41 }, (_, k) => { const a = Math.PI * (0.08 + 0.84 * k / 40); return [960 + Math.cos(a) * 760, 820 - Math.sin(a) * 520]; }), 1.2, [255, 220, 160], 0.18 * (1 - nt), day); }
        label2("ESTE  →", 1640, 836, 1 - nt * 0.6); label2("←  OESTE", 280, 836, 1 - nt * 0.6);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, C.mixc([24, 20, 14], [6, 8, 12], nt), [4, 3, 3], { seed: 23, rim: [255, 220, 170], rimA: 0.3 * (1 - nt) });
          const face = T < 13.0 ? C.lerp(0.95, -0.95, day) : C.lerp(-0.95, 0.95, back);
          sunflower(960, 870, 470, face, 0.25, { fill: "#0a0c08", lit: 0.6 * (1 - nt), warmA: 0.4 * (1 - nt) });
          V.grass(ctx, T, yG, -300, 2300, { n: 90, seed: 73, h: 14, col: "#090807" }); });
        V.grade(ctx, { warm: 0.3 * (1 - nt), sun: [sx, sy], floorA: 0.5, cool: 0.2 + 0.3 * nt });
        dip(1 - P(8.4, 9.0)); dip(P(16.9, 17.4));
      } else if (shot === 2) {
        // el girasol maduro ya no se mueve: mira al este; el sol sale a la derecha, se calienta primero y llegan las abejas (27.6+)
        const up = P(17.4, 26);
        const cam = { x: K([[17.4, -40], [30, 20]]), y: 0, z: K([[17.4, 1.0], [30, 1.14]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.15 + 0.8 * up, 1580, C.lerp(890, 760, up), 79, { h0: [120, 100, 130] });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [22, 16, 12], [4, 3, 3], { seed: 25, rim: L.hor2, rimA: 0.45 });
          fieldSF(yG, 0.85, up, 9, -300, 2300, 960);
          const [hx, hy, R] = sunflower(940, 872, 500, 0.75, 1, { fill: "#090a07", lit: 0.35 + 0.65 * P(22, 27), warmA: P(24.5, 27.5), light: [255, 200, 60] });
          for (let i = 0; i < 6; i++) { const a = P(27.4 + i * 0.35, 28.6 + i * 0.35); if (a < 0.01) continue; const an = T * (1.2 + 0.2 * i) + i * 1.1, bx = C.lerp(1700, hx + 30 + Math.cos(an) * R * (1.3 + 0.2 * (i % 3)), a), by = C.lerp(380, hy + Math.sin(an) * R * 0.9, a);
            bee(bx, by, 1.3, T + i); } });
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 37 });
        V.grade(ctx, { warm: 0.3 + 0.5 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.3 * (1 - up) });
        dip(1 - P(17.4, 18.0)); dip(P(29.5, 30.0));
      } else {
        // corres hacia el oeste, cansado (30–34); te detienes y te das la vuelta: el sol sale por donde siempre (35+)
        const turn = T > 35.2, x = T < 34.2 ? 1160 - 300 * P(30.0, 34.2) : 860;
        const up = P(35, 40), cam = { x: K([[30, 40], [42, -20]]), y: 0, z: K([[30, 1.02], [42, 1.12]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.1 + 0.85 * up, 1560, C.lerp(900, 770, up), 83, { h0: [110, 90, 120], sunA: P(35.4, 37.5) });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [20, 15, 12], [4, 3, 3], { seed: 27, rim: L.hor2, rimA: 0.2 + 0.3 * up });
          fieldSF(yG, 0.85, 0.2 + 0.8 * up, 15, -300, 2300, x);
          V.grass(ctx, T, yG, -300, 2300, { n: 90, seed: 83, h: 14, col: "#0a0707" });
          V.longShadow(ctx, x, 866, 230, 0.5, -1);
          if (!turn) fig(x, 866, 310, { flip: true, walk: T < 34.2 ? wkp(1160 - x, 0, 310) * 1.2 : null, lean: 0.1 * (1 - P(33.5, 34.5)), hunch: 0.55, coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.4, light: 1, glow: 0.1, seed: 2.6 });
          else fig(x, 866, 310, { look: 0.25 * up, hunch: 0.5 * (1 - up), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.45 + 0.35 * up, light: 1, glow: 0.12 + 0.2 * up, seed: 2.6 }); });
        V.motes(ctx, T, { n: 70, alpha: 0.2 + 0.3 * up, cam: cam, seed: 41 });
        V.grade(ctx, { warm: 0.2 + 0.6 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.35 * (1 - up) });
        dip(1 - P(30.0, 30.6));
      }
"""
ST3 = ST3.replace("label2(", "lab2(")
ST3 = "      const lab2 = (txt, x, y, a) => { if (a <= 0.01) return; ctx.save(); ctx.font = `700 22px Inter, sans-serif`; ctx.letterSpacing = \"0.3em\"; ctx.textAlign = \"center\"; ctx.fillStyle = `rgba(255,236,210,${0.55 * a})`; ctx.fillText(txt, x, y); ctx.restore(); };\n" + ST3

# ---------------------------------------------------------------- CH4 el cangrejo ermitaño
ST4 = """
      const shot = T < 8.6 ? 0 : (T < 17.6 ? 1 : (T < 27.9 ? 2 : (T < 38.0 ? 3 : 4)));
      const beach = (cam, up, sd, o) => { o = o || {}; const L = outside(cam, up, 1560, C.lerp(640, 560, up), sd, { hz: 640, noTrees: true, amp: 60, h0: [130, 110, 140] });
        V.camLayer(ctx, cam, 0.6, () => { const yS = sea(640, o.shore || 790, C.mixc([40, 50, 80], [120, 110, 130], up), C.mixc([14, 20, 34], [50, 48, 66], up), C.mixc(COLD2, WARM2, up), { glintA: 0.3 + 0.4 * up, gx: L.sx, gs: 500, seed: sd });
          sand(yS, C.mixc([60, 52, 50], [120, 96, 80], up), [16, 13, 12], 0.5 + 0.3 * up); });
        return L; };
      if (shot === 0) {
        // la playa al amanecer: caminas despacio, encorvado; a tus pies, algo se mueve en la arena
        const cam = { x: 0, y: K([[-1, 0], [5.2, 0], [8.6, 120]]), z: K([[-1, 1.0], [5.2, 1.05], [8.6, 1.5]]), fx: 1010, fy: 866 };
        const L = beach(cam, 0.45, 91);
        const x = 700 + 180 * P(-1, 6);
        V.camLayer(ctx, cam, 1.0, () => { V.longShadow(ctx, x, 866, 240, 0.5, -1);
          fig(x, 866, 300, { walk: T < 6 ? wkp(x, 700, 300) : null, hunch: 0.6, pockets: 0.8, look: -0.2 * P(4.5, 6.5), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.6, light: 1, glow: 0.15, seed: 5.1 });
          crab(1040, 870, 26, 1.0, { walk: T * 0.6, lit: 0.6, wob: 0.03 }); });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 43 });
        V.grade(ctx, { warm: 0.45, sun: [L.sx, L.sy], floorA: 0.5, cool: 0.25 });
        dip(P(8.1, 8.6));
      } else if (shot === 1) {
        // primer plano: el cangrejo crece y la concha ya no le queda (11.7–14); sale a buscar otra (15+)
        const cam = { x: K([[8.6, 0], [17.6, 40]]), y: 0, z: K([[8.6, 1.0], [17.6, 1.05]]), fx: 960, fy: 840 };
        const L = beach(cam, 0.55, 93, { shore: 700 });
        V.camLayer(ctx, cam, 1.0, () => { const gr = P(11.6, 14.0), s = 150 * (1 + 0.32 * gr), sh = 1.15 / (1 + 0.32 * gr), x = 980 - 180 * P(15, 17.6);
          ctx.save(); ctx.fillStyle = "rgba(0,0,0,0.35)"; ctx.beginPath(); ctx.ellipse(x + 40, 842, 200, 16, 0, 0, 6.283); ctx.fill(); ctx.restore();
          crab(x, 840, s, sh, { walk: T > 15 ? T * 0.9 : 0, lit: 0.7, wob: 0.03 + 0.05 * gr, rim: L.hor2, rimA: 0.6 });
          if (gr > 0.2) { const pa = PL(12, 12.8, 15, 16); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = `rgba(255,190,140,${0.35 * pa})`; ctx.lineWidth = 2; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.arc(x + s * 0.5, 840 - s * 0.5, s * (0.75 + 0.12 * k + 0.05 * Math.sin(T * 4)), -2.4, -0.4); ctx.stroke(); } ctx.restore(); } });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 47 });
        V.grade(ctx, { warm: 0.5, sun: [L.sx, L.sy], floorA: 0.45, cool: 0.2 });
        dip(1 - P(8.6, 9.2)); dip(P(17.1, 17.6));
      } else if (shot === 2) {
        // llega una concha grande con la ola (17.9); los cangrejos se forman del más grande al más chico (20–23); la cadena de cambios (24–27)
        const cam = { x: K([[17.6, 0], [27.9, 0]]), y: 0, z: K([[17.6, 1.0], [27.9, 1.04]]), fx: 960, fy: 840 };
        const L = beach(cam, 0.65, 95, { shore: 700 });
        V.camLayer(ctx, cam, 1.0, () => { const NS = 5, SZ = [1.0, 0.86, 0.73, 0.62, 0.52], BIGX = 1330, SX = [1120, 950, 805, 680, 575], CS = 132, TS = [24.0, 24.55, 25.1, 25.65, 26.2], TR = 0.45;
          const sz = (i) => CS * SZ[i], spot = (j) => [SX[j] + sz(j) * 0.55 * 0.92, 840 - sz(j) * 0.42 * 0.92, sz(j) * 0.75 * 0.92];
          const arr = P(17.9, 19.6), bigC = [BIGX + sz(0) * 0.55 * 1.3, 840 - sz(0) * 0.42 * 1.3, sz(0) * 0.75 * 1.3];
          if (T < TS[0] + TR) shell(C.lerp(1760, bigC[0], arr), bigC[1] - Math.abs(Math.sin(arr * 7)) * 40 * (1 - arr), bigC[2], (1 - arr) * 5 + 0.03, { lit: 0.8, rim: L.hor2, rimA: 0.6 });
          for (let j = 0; j < NS; j++) if (T > TS[j] && (j === NS - 1 || T < TS[j + 1] + TR)) { const [ex, ey, es] = spot(j); shell(ex, ey, es, 0.03, { lit: 0.55 }); }
          for (let i = 0; i < NS; i++) { const line = P(19.8 + i * 0.3, 21.8 + i * 0.3), x0 = C.lerp(480 + hsh(i + 2) * 800, SX[i], line), q = C.clamp((T - TS[i]) / TR), x1 = i === 0 ? BIGX : SX[i - 1];
            if (q <= 0) crab(x0, 840, sz(i), 0.92, { walk: line > 0.01 && line < 0.99 ? T * 0.8 : 0, lit: 0.6, rim: L.hor2, rimA: 0.4, wob: 0.03 });
            else if (q < 1) crab(C.lerp(SX[i], x1, q), 840 - Math.sin(q * Math.PI) * 36, sz(i), 0, { lit: 0.6, rim: L.hor2, rimA: 0.4, ab: 0.8 });
            else crab(x1, 840, sz(i), i === 0 ? 1.3 : sz(i - 1) * 0.92 / sz(i), { lit: 0.65, rim: L.hor2, rimA: 0.45, wob: 0.015 }); }
          const gl = PL(19.2, 20, 23.6, 24.4); C.glow(ctx, BIGX, 790, 140, WARM, 0.3 * gl); });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 53 });
        V.grade(ctx, { warm: 0.55, sun: [L.sx, L.sy], floorA: 0.45, cool: 0.2 });
        dip(1 - P(17.6, 18.2)); dip(P(27.4, 27.9));
      } else if (shot === 3) {
        // sin concha: blando, al descubierto; pasa la sombra de un ave (31–33.5); da miedo, pero entra a la concha nueva (35.3–37)
        const cam = { x: 0, y: 0, z: K([[27.9, 1.12], [33, 1.2], [38, 1.08]]), fx: 960, fy: 840 };
        const L = beach(cam, 0.7, 97, { shore: 690 });
        V.camLayer(ctx, cam, 1.0, () => { const s = 170, x = C.lerp(840, 900, P(35.3, 36.8)), inS = P(35.6, 36.9), shiv = Math.sin(T * 26) * 2 * PL(30, 31, 34.5, 35.3);
          shell(1180, 840 - s * 0.42 * 1.25, s * 0.75 * 1.25, 0.04, { lit: 0.75, rim: L.hor2, rimA: 0.5 });
          if (inS < 0.5) crab(x + shiv, 840, s, 0, { lit: 0.6, rim: L.hor2, rimA: 0.5, ab: 1 - 0.3 * PL(30, 31, 34.5, 35.3) });
          else crab(1180 - s * 0.55 * 1.25, 840, s, 1.25, { lit: 0.75, rim: L.hor2, rimA: 0.6 });
          const sh = PL(30.8, 31.6, 33.2, 34.0); if (sh > 0.01) { const gx = C.lerp(200, 1700, P(30.8, 34.0)); ctx.save(); ctx.fillStyle = `rgba(0,0,0,${0.45 * sh})`; ctx.beginPath(); ctx.ellipse(gx, 850, 160, 22, 0, 0, 6.283); ctx.fill(); ctx.restore(); } });
        const gq = P(30.6, 34.2); if (gq > 0.01 && gq < 0.999) M.gull(ctx, C.lerp(100, 1800, gq), 230 + Math.sin(gq * 6) * 20, 3.0, T * 1.3, "#140f0e");
        V.motes(ctx, T, { n: 40, alpha: 0.3, cam: cam, seed: 59 });
        V.grade(ctx, { warm: 0.5, sun: [L.sx, L.sy], floorA: 0.45, cool: 0.25 * PL(30, 31, 34, 35.5) });
        dip(1 - P(27.9, 28.5)); dip(P(37.5, 38.0));
      } else {
        // tú en la playa, más derecho; el sol ya salió; tu cangrejo con su concha nueva camina hacia adelante
        const up = P(38, 44), cam = { x: K([[38, -30], [46, 30]]), y: 0, z: K([[38, 1.0], [46, 1.08]]), fx: 960, fy: 866 };
        const L = beach(cam, 0.75 + 0.2 * up, 99);
        V.camLayer(ctx, cam, 1.0, () => { const x = 720 + 200 * P(39, 45);
          V.longShadow(ctx, x, 866, 240, 0.5, -1);
          fig(x, 866, 320, { walk: T > 39 && T < 45 ? wkp(x, 720, 320) : null, look: 0.3 * P(40.5, 42.5), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.8, light: 1, glow: 0.3, seed: 5.1 });
          crab(1260 + 30 * P(38, 46), 880, 44, 1.3, { walk: T * 0.7, lit: 0.8, rim: L.hor2, rimA: 0.6 }); });
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 61 });
        V.grade(ctx, { warm: 0.6 + 0.2 * up, sun: [L.sx, L.sy], floorA: 0.5, cool: 0.15 });
        dip(1 - P(38.0, 38.6));
      }
"""

# ---------------------------------------------------------------- CH5 la tortuga que acaba de nacer
ST5 = """
      const shot = T < 5.2 ? 0 : (T < 14.2 ? 1 : (T < 30.6 ? 2 : 3));
      const nightBeach = (cam, br, sd, o) => { o = o || {};
        V.sky(ctx, [[0, [3, 5, 14]], [0.55, [12, 18, 38]], [0.85, C.mixc([30, 40, 70], [90, 110, 150], br)], [1, C.mixc([50, 60, 90], [170, 180, 210], br)]], 0, 600);
        D.stars(ctx, T, 0.8, sd, 240, 520, 0.001);
        V.camLayer(ctx, cam, o.d || 0.6, () => { const yS = sea(600, o.shore || 760, C.mixc([40, 52, 84], [120, 134, 170], br), [8, 12, 22], C.mixc(COLD2, [255, 250, 235], br), { glintA: 0.25 + 0.55 * br, seed: sd, tilt: o.tilt || 0 });
          sand(yS, [40, 38, 44], [8, 8, 10], 0.4 + 0.4 * br); });
        };
      const duneMask = (cam, a, x1) => { V.camLayer(ctx, cam, 0.9, () => { ctx.save(); ctx.beginPath(); ctx.moveTo(-600, H + 400); for (let x = -600; x <= x1; x += 12) { const q = C.clamp((x1 - x) / 500); ctx.lineTo(x, 790 - (300 + 60 * V.fbm(x * 0.004, 3, 3)) * Math.pow(q, 0.6)); } ctx.lineTo(x1 + 60, 840); ctx.quadraticCurveTo(x1 + 200, 900, x1 + 420, H + 60); ctx.lineTo(-600, H + 400); ctx.closePath();
        ctx.fillStyle = "#06060a"; ctx.fill(); ctx.strokeStyle = C.rgba([140, 150, 190], 0.25 * a); ctx.lineWidth = 2; ctx.stroke();
        for (let i = 0; i < 26; i++) { const x = -500 + i * ((x1 + 300) / 26), q = C.clamp((x1 - x) / 500), yy = 790 - (300 + 60 * V.fbm(x * 0.004, 3, 3)) * Math.pow(q, 0.6), hh = 40 + 50 * hsh(i);
          ctx.strokeStyle = "#06060a"; ctx.lineWidth = 2.2; for (let b = 0; b < 4; b++) { const sw = Math.sin(T * 1.2 + i + b) * 0.15 + (b - 1.5) * 0.25; ctx.beginPath(); ctx.moveTo(x, yy + 4); ctx.quadraticCurveTo(x + Math.sin(sw) * hh * 0.5, yy - hh * 0.6, x + Math.sin(sw) * hh, yy - hh); ctx.stroke(); } }
        ctx.restore(); }); };
      if (shot === 0) {
        // de noche, en la playa: no ves el camino; solo el horizonte un poco más claro a la derecha
        const cam = { x: K([[-1, -40], [5.2, 20]]), y: 0, z: K([[-1, 1.1], [5.2, 1.04]]), fx: 960, fy: 866 };
        nightBeach(cam, 0.45 + 0.3 * P(2.6, 4.5), 101); duneMask(cam, 1, 560);
        V.camLayer(ctx, cam, 1.0, () => { V.longShadow(ctx, 820, 866, 200, 0.4, -1);
          fig(820, 866, 310, { look: 0.1, hunch: 0.3, coat: "long", build: 1.04, fill: "#030306", rim: [190, 205, 250], rimA: 0.7 + 0.2 * P(2.6, 4.5), light: 1, glow: 0.22, seed: 6.2 }); });
        V.grade(ctx, { warm: 0, floorA: 0.55, cool: 0.4 });
        dip(P(4.7, 5.2));
      } else if (shot === 1) {
        // primer plano de la arena: el nido se abre, sale una tortuga (8.4), mira a todos lados
        const cam = { x: 0, y: 0, z: K([[5.2, 1.0], [14.2, 1.06]]), fx: 960, fy: 840 };
        V.sky(ctx, [[0, [6, 8, 18]], [0.7, [30, 40, 70]], [1, [110, 124, 160]]], 0, 520);
        V.camLayer(ctx, cam, 0.5, () => { const yS = sea(520, 600, [60, 74, 110], [14, 18, 30], COLD2, { glintA: 0.4, seed: 105 }); sand(yS, [46, 44, 50], [10, 10, 12], 0.4); });
        V.camLayer(ctx, cam, 1.0, () => { ctx.save(); const g = ctx.createLinearGradient(0, 640, 0, 1000); g.addColorStop(0, "rgb(52,48,52)"); g.addColorStop(1, "rgb(10,10,12)"); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-300, 1200); for (let x = -300; x <= 2200; x += 10) ctx.lineTo(x, 720 + 14 * V.fbm(x * 0.006, 9, 3)); ctx.lineTo(2200, 1200); ctx.fill();
          const em = P(8.2, 11.6), bulge = PL(5.4, 7.5, 9, 10.5); ctx.fillStyle = "rgba(70,66,70,0.9)"; ctx.beginPath(); ctx.ellipse(940, 832, 170, 40 + 18 * bulge, 0, Math.PI, 0); ctx.fill();
          for (let i = 0; i < 30; i++) { const a = hsh(i) * Math.PI, d = 60 + 140 * hsh(i + 1), q = PL(8.0 + hsh(i + 2) * 0.6, 8.6 + hsh(i + 2) * 0.6, 99, 100); ctx.fillStyle = "rgba(90,86,88,0.9)"; ctx.beginPath(); ctx.arc(940 + Math.cos(a) * d * (0.5 + 0.5 * q) * (hsh(i + 3) < 0.5 ? -1 : 1), 830 - Math.sin(a) * 40 * q, 3 + 3 * hsh(i + 4), 0, 6.283); ctx.fill(); }
          ctx.restore();
          ctx.save();
          const ty = C.lerp(930, 826, em), look = Math.sin(T * 1.2) * PL(10.6, 11.4, 13.4, 14.2);
          ctx.translate(960, ty); ctx.scale(1 - 0.08 * look, 1); ctx.translate(-960, -ty); turtle(960, ty, 210, T * (em > 0.2 && em < 0.99 ? 1.4 : 0.15), { rimA: 0.5 }); ctx.restore();
          const g2 = ctx.createLinearGradient(0, 846, 0, 1000); g2.addColorStop(0, "rgb(62,58,62)"); g2.addColorStop(1, "rgb(12,12,14)"); ctx.fillStyle = g2; ctx.fillRect(-300, 846, 2600, 400); });
        V.grade(ctx, { warm: 0, floorA: 0.35, cool: 0.35 });
        dip(1 - P(5.2, 5.8)); dip(P(13.7, 14.2));
      } else if (shot === 2) {
        // de un lado todo es sombra: las dunas, las plantas (14.3–18.8); del otro, el horizonte bajito y brillante (19.9–24.7); camina hacia allá hasta que el agua la toca (25.6–29.7)
        const br = 0.3 + 0.7 * P(19.6, 23.0), cam = { x: K([[14.2, -40], [19.5, -40], [23.5, 40], [30.6, 60]]), y: 0, z: K([[14.2, 1.06], [30.6, 1.0]]), fx: 960, fy: 840 };
        nightBeach(cam, br, 107, { shore: 800, tilt: 0.0, d: 1.0 }); duneMask(cam, PL(14.3, 15.5, 19, 20.5), 520);
        V.camLayer(ctx, cam, 1.0, () => { const cr = P(25.4, 29.4), x = C.lerp(760, 1080, cr), y = C.lerp(874, 818, cr);
          if (cr > 0.01) for (let k = 0; k < 16; k++) { const q = k / 15 * cr; if (q > cr - 0.04) break; const tx = C.lerp(760, 1080, q), ty = C.lerp(874, 818, q); ctx.fillStyle = "rgba(0,0,0,0.4)"; ctx.fillRect(tx - 6, ty - 1 + (k % 2) * 5, 10, 3); }
          turtle(x, y, 96, cr > 0 && cr < 1 ? T * 1.6 : T * 0.2, { rimA: 0.6 + 0.4 * br, rim: [230, 236, 255] });
          const ws = PL(28.2, 28.9, 29.8, 30.6); if (ws > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = `rgba(220,230,255,${0.22 * ws})`; ctx.beginPath(); ctx.ellipse(1110, 812, 170 * ws + 40, 14, 0, 0, 6.283); ctx.fill(); ctx.strokeStyle = `rgba(240,245,255,${0.7 * ws})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(1110, 812, 170 * ws + 40, 14, 0, Math.PI, Math.PI * 2); ctx.stroke(); ctx.restore(); } });
        const hl = PL(19.9, 21, 25, 26.5); if (hl > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createLinearGradient(0, 560, 0, 660); g.addColorStop(0, "rgba(255,250,235,0)"); g.addColorStop(0.5, `rgba(255,250,235,${0.25 * hl})`); g.addColorStop(1, "rgba(255,250,235,0)"); ctx.fillStyle = g; ctx.fillRect(0, 560, W, 100); ctx.restore(); }
        V.grade(ctx, { warm: 0, floorA: 0.45, cool: 0.35 });
        dip(1 - P(14.2, 14.8)); dip(P(30.1, 30.6));
      } else {
        // tú al amanecer: no ves todo el mar, pero caminas hacia donde hay más luz
        const up = P(30.6, 42), cam = { x: K([[30.6, -40], [44, 40]]), y: 0, z: K([[30.6, 1.04], [44, 1.12]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.3 + 0.6 * up, 1560, C.lerp(650, 590, up), 109, { hz: 640, noTrees: true, amp: 50 });
        V.camLayer(ctx, cam, 0.6, () => { const yS = sea(640, 790, C.mixc([60, 64, 96], [150, 130, 140], up), [16, 18, 30], WARM2, { glintA: 0.4 + 0.4 * up, gx: L.sx, gs: 600, seed: 109 }); sand(yS, C.mixc([50, 46, 52], [110, 90, 80], up), [12, 10, 10], 0.6); });
        V.camLayer(ctx, cam, 1.0, () => { const x = 700 + 300 * P(32, 43);
          for (let k = 0; k < 3; k++) { const tq = P(31 + k, 37 + k), tx = C.lerp(500 + k * 120, 1400, tq); if (tq > 0.01 && tq < 0.99) turtle(tx, 900 + k * 10, 34, T * 1.6 + k, { rimA: 0.5, rim: WARM2 }); }
          V.longShadow(ctx, x, 866, 240, 0.5, -1);
          fig(x, 866, 320, { walk: T > 32 && T < 43 ? wkp(x, 700, 320) : null, look: 0.2 * P(38, 40), coat: "long", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.7 + 0.2 * up, light: 1, glow: 0.2 + 0.2 * up, seed: 6.2 }); });
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 67 });
        V.grade(ctx, { warm: 0.4 + 0.4 * up, sun: [L.sx, L.sy], floorA: 0.5, cool: 0.2 * (1 - up) });
        dip(1 - P(30.6, 31.2));
      }
"""

# ---------------------------------------------------------------- CH6 cierre: los cinco sobres se abren en el amanecer; eres una de ellas
ST6 = """
      const EX = [600, 780, 960, 1140, 1320], EY = [480, 425, 405, 425, 480], TK = [3.9, 7.5, 10.8, 15.2, 19.6];
      const shot = T < 23.5 ? 0 : (T < 32.0 ? 1 : 2);
      if (shot === 0) {
        // los cinco sobres sobre ti: cada uno se abre y deja su ícono de luz
        const up = P(-1, 23.5), cam = { x: K([[-1, -30], [23.5, 30]]), y: 0, z: K([[-1, 1.06], [23.5, 1.0]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.45 + 0.4 * up, 1540, C.lerp(830, 770, up), 121);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 15], [3, 3, 4], { seed: 31, rim: L.hor2, rimA: 0.5 });
          V.grass(ctx, T, yG, -400, 2300, { n: 140, seed: 121, h: 16, col: "#0a0808", skip: (x) => Math.abs(x - 960) < 50 });
          V.longShadow(ctx, 960, 866, 240, 0.5, -1);
          fig(960, 866, 320, { look: 0.55, coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.75, light: 1, glow: 0.25, seed: 1.3 });
          for (let k = 0; k < 5; k++) { const op = P(TK[k], TK[k] + 1.2), y = EY[k] + Math.sin(T * 1.1 + k) * 6;
            envelope(EX[k], y, 92, 1 - op, 0.8, k, Math.sin(T * 0.9 + k) * 0.08);
            icon(k, EX[k], y - 10 * op, 30 + 10 * op, op, P(TK[k] + 0.2, TK[k] + 1.6), { w: 2.4 }); C.glow(ctx, EX[k], y, 70, WARM, 0.3 * op); } });
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 71 });
        V.grade(ctx, { warm: 0.5 + 0.3 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 });
        dip(P(23.0, 23.5));
      } else if (shot === 1) {
        // todo junto, al amanecer: el árbol, los girasoles, el mar, las luces; los íconos bajan hacia ti (27.7–31)
        const up = P(23.5, 31), cam = { x: K([[23.5, -60], [32, 20]]), y: 0, z: K([[23.5, 1.0], [32, 1.08]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.7 + 0.25 * up, 1560, 760, 123, { hz: 800 });
        V.camLayer(ctx, cam, 0.6, () => { sea(800, 840, [150, 120, 130], [60, 50, 66], WARM2, { glintA: 0.5, gx: L.sx, gs: 400, seed: 123, wash: 0.3 }); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [22, 16, 14], [4, 3, 3], { seed: 33, rim: L.hor2, rimA: 0.5 });
          tree(420, yG(420) + 4, 440, 13, { leaves: 0.6, rim: L.hor2, rimA: 0.35, ls: 11 });
          for (let i = 0; i < 7; i++) { const x = 1380 + i * 70; sunflower(x, yG(x) + 6, 190 + 40 * hsh(i), 0.85, 1, { fill: "#07080a", lit: 0.6 }); }
          for (let i = 0; i < 10; i++) ff(560 + hsh(i) * 300, 620 + hsh(i + 4) * 160, 0.4 * pulse(T * 0.3 + hsh(i), i % 3), [210, 255, 140], 0.7);
          V.grass(ctx, T, yG, -300, 2300, { n: 110, seed: 123, h: 14, col: "#0a0707", skip: (x) => Math.abs(x - 960) < 50 });
          V.longShadow(ctx, 960, 866, 240, 0.5, -1);
          const gl = P(28, 31.5); fig(960, 866, 320, { look: 0.3, coat: "jacket", build: 1.04, fill: "#040305", rim: C.mixc(L.hor2, [255, 240, 200], gl), rimA: 0.75 + 0.2 * gl, light: 1, glow: 0.25 + 0.45 * gl, seed: 1.3 });
          for (let k = 0; k < 5; k++) { const q = P(27.4 + k * 0.4, 30.4 + k * 0.4), x = C.lerp(EX[k], 960, q), y = C.lerp(EY[k] - 40, 690, q); icon(k, x, y, 34 * (1 - 0.6 * q), 1 - q, 1, { w: 2.2 }); } });
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 73 });
        V.grade(ctx, { warm: 0.75, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.1 });
        dip(1 - P(23.5, 24.1));
      } else {
        // tú, con la misma luz de lo que te escribió: eres una de ellas
        const cam = { x: 0, y: 0, z: K([[32, 1.18], [41, 1.28]]), fx: 960, fy: 866 };
        const L = outside(cam, 1, 1560, 740, 125);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [22, 16, 14], [4, 3, 3], { seed: 35, rim: L.hor2, rimA: 0.55 });
          V.grass(ctx, T, yG, -300, 2300, { n: 110, seed: 125, h: 14, col: "#0a0707", skip: (x) => Math.abs(x - 960) < 50 });
          V.longShadow(ctx, 960, 866, 240, 0.5, -1);
          fig(960, 866, 320, { look: 0.25, coat: "jacket", build: 1.04, fill: "#040305", rim: [255, 236, 200], rimA: 0.95, light: 1, glow: 0.7, seed: 1.3 });
          const ea = P(34.4, 36.4); if (ea > 0.01) { const pts = [[960 - 150, 866 - 360], [960 + 150, 866 - 360], [960 + 150, 866 + 4], [960 - 150, 866 + 4], [960 - 150, 866 - 360], [960, 866 - 230], [960 + 150, 866 - 360]]; glowLine(pts, 1.6, WARM2, 0.45 * ea, ea); }
          for (let k = 0; k < 5; k++) { const an = T * 0.4 + k * 1.2566, r = 230; icon(k, 960 + Math.cos(an) * r, 640 + Math.sin(an) * r * 0.35, 18, 0.6 * P(32.2 + k * 0.2, 33.4 + k * 0.2), 1, { w: 1.8 }); } });
        V.motes(ctx, T, { n: 90, alpha: 0.55, cam: cam, seed: 79 });
        V.grade(ctx, { warm: 0.8, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.1 });
        dip(1 - P(32.0, 32.6));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Cinco cartas que<br>la naturaleza te escribió", 19.0, None, "font-size:90px", "kick", "QUIET MIND")],
    1: [("I · El árbol en otoño", 0.3, 4.4, "font-size:80px", None, None),
        ("Soltar a tiempo no es rendirte.<br>Es prepararte para florecer otra vez.", 32.8, None, "font-size:70px; color:#fff0d8", None, None)],
    2: [("II · La luciérnaga", 0.3, 5.0, "font-size:80px", None, None),
        ("Brilla a tu manera, y quien tiene<br>que encontrarte, te va a encontrar.", 36.9, None, "font-size:72px; color:#fff0d8", None, None)],
    3: [("III · El girasol", 0.3, 4.8, "font-size:80px", None, None),
        ("Madurar no es dejar de buscar la luz.<br>Es saber dónde esperarla.", 35.1, None, "font-size:72px; color:#fff0d8", None, None)],
    4: [("IV · El cangrejo ermitaño", 0.3, 4.9, "font-size:80px", None, None),
        ("Lo que hoy te aprieta<br>no es un castigo.", 38.1, 40.8, "font-size:82px; color:#fff0d8", None, None),
        ("Es la señal de que ya te toca<br>algo más grande.", 40.9, None, "font-size:82px; color:#fff0d8", None, None)],
    5: [("V · La tortuga que acaba de nacer", 0.3, 4.4, "font-size:76px", None, None),
        ("No esperes a ver el mar.<br>Camina hacia donde hay más luz.", 37.6, None, "font-size:78px; color:#fff0d8", None, None)],
    6: [("No eres el que lee estas cartas.", 32.3, 34.5, "font-size:88px; color:#fff1de", None, None),
        ("Eres una de ellas.", 34.6, None, "font-size:104px; color:#fff1de", "kick", "QUIET MIND")],
}
END_T = 39.6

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
