# L20 · "Lo que las semillas te enseñan" · plantilla P1 (lecciones de la naturaleza) · estética v2, 30 fps · solo Shorts (plan del 2026-12-28)
# Cada capítulo abre con su frase más fuerte (gancho del Short), sin "La primera lección".
# Mundo: una semilla de luz en tu mano; cinco semillas: la palmera de Masada (2,000 años; el cajón; la maceta de 2005; Matusalén),
# lo que crece en lo oscuro (corte de la tierra: la plántula sube doblada en gancho, toca la luz, se endereza y se vuelve verde),
# el diente de león (el penacho casi vacío; el remolino que lo sostiene; sueltas la mochila), el coco (cae, flota más de tres meses,
# llega a una orilla que no conoce y brota), la secuoya (el árbol enorme; la semilla en la punta del dedo; el árbol de luz adentro).
# Personaje y objeto clave dentro de x 460–1460 y 300–880. Datos verificados: ver fuentes.md.
import json as _json
_T = _json.load(open('/home/claude/vL20/timing.json'))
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
      const lab = (txt, x, y, a, sz) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = `600 ${sz || 26}px Inter, sans-serif`; ctx.letterSpacing = "0.28em"; ctx.textAlign = "center"; ctx.fillStyle = `rgba(255,236,210,${0.78 * a})`; ctx.fillText(txt, x, y); ctx.restore(); };
      const GREEN = [130, 214, 110], PALE = [226, 214, 176];
      // ---- semilla por tipo: 0 dátil, 1 semilla común, 2 aquenio del diente de león, 3 coco, 4 secuoya (hojuela). (x, y) centro
      const seed = (k, x, y, s, rot, o) => { o = o || {}; const lit = o.lit ?? 0.6; ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0);
        if ((o.glow || 0) > 0.01) C.glow(ctx, 0, 0, s * 3.2, o.gcol || WARM, 0.45 * o.glow);
        if (k === 0) { const g = ctx.createLinearGradient(0, -s * 0.4, 0, s * 0.4); g.addColorStop(0, C.rgba(C.mixc([90, 60, 36], [214, 160, 100], lit), 1)); g.addColorStop(1, "rgb(40,24,14)"); ctx.fillStyle = g;
          ctx.beginPath(); ctx.ellipse(0, 0, s, s * 0.4, 0, 0, 6.283); ctx.fill(); ctx.strokeStyle = "rgba(30,16,8,0.8)"; ctx.lineWidth = Math.max(1, s * 0.06); ctx.beginPath(); ctx.moveTo(-s * 0.8, -s * 0.02); ctx.quadraticCurveTo(0, s * 0.08, s * 0.8, -s * 0.02); ctx.stroke(); }
        else if (k === 1) { const g = ctx.createLinearGradient(0, -s * 0.6, 0, s * 0.6); g.addColorStop(0, C.rgba(C.mixc([110, 80, 50], [236, 196, 140], lit), 1)); g.addColorStop(1, "rgb(50,32,18)"); ctx.fillStyle = g;
          ctx.beginPath(); ctx.moveTo(-s, 0); ctx.bezierCurveTo(-s, -s * 0.75, s * 0.9, -s * 0.8, s, -s * 0.05); ctx.bezierCurveTo(s * 1.05, s * 0.55, -s * 0.2, s * 0.35, -s * 0.35, s * 0.55); ctx.bezierCurveTo(-s * 0.7, s * 0.7, -s, s * 0.4, -s, 0); ctx.fill();
          ctx.fillStyle = "rgba(255,240,210,0.25)"; ctx.beginPath(); ctx.ellipse(-s * 0.1, -s * 0.3, s * 0.45, s * 0.13, -0.15, 0, 6.283); ctx.fill(); }
        else if (k === 2) { tuft(0, 0, s, 0.9, o); }
        else if (k === 3) { coco(0, 0, s, 0, { lit: lit }); }
        else { ctx.fillStyle = C.rgba(C.mixc([120, 80, 50], [236, 196, 140], lit), 0.55); ctx.beginPath(); for (let k = 0; k <= 48; k++) { const th = k / 48 * 6.283, rr = 1 + 0.06 * Math.sin(th * 5 + 1) + 0.04 * Math.sin(th * 11); const px = Math.cos(th) * s * rr, py = Math.sin(th) * s * 0.55 * rr - Math.cos(th) * s * 0.06; k ? ctx.lineTo(px, py) : ctx.moveTo(px, py); } ctx.closePath(); ctx.fill();
          ctx.strokeStyle = C.rgba(C.mixc([90, 60, 36], [200, 150, 100], lit), 0.6); ctx.lineWidth = Math.max(0.6, s * 0.015); ctx.stroke();
          const g = ctx.createLinearGradient(0, -s * 0.2, 0, s * 0.2); g.addColorStop(0, C.rgba(C.mixc([100, 60, 34], [200, 130, 76], lit), 1)); g.addColorStop(1, C.rgba(C.mixc([50, 28, 16], [120, 70, 40], lit), 1)); ctx.fillStyle = g; ctx.globalAlpha *= s > 100 ? 0.45 : 1; ctx.beginPath(); ctx.ellipse(0, s * 0.02, s * 0.42, s * 0.12, 0, 0, 6.283); ctx.fill(); }
        ctx.restore(); };
      // ---- penacho del diente de león. (x, y) = punto donde nacen los filamentos; R = largo; hi = brillo de los huecos
      const tuft = (x, y, R, a, o) => { o = o || {}; if (a <= 0.01) return; const n = o.n || (R > 60 ? 90 : 14), sw = o.sway || 0; ctx.save(); ctx.globalAlpha *= a; ctx.lineCap = "round";
        if ((o.hi || 0) > 0.01) { const g = ctx.createRadialGradient(x, y, R * 0.1, x, y, R * 1.05); g.addColorStop(0, C.rgba([170, 210, 255], 0.0)); g.addColorStop(0.5, C.rgba([170, 210, 255], 0.22 * o.hi)); g.addColorStop(1, C.rgba([170, 210, 255], 0)); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x, y); ctx.arc(x, y, R * 1.05, -Math.PI / 2 - 1.5, -Math.PI / 2 + 1.5); ctx.closePath(); ctx.fill(); }
        ctx.strokeStyle = C.rgba(o.col || [240, 236, 226], 0.85); ctx.lineWidth = Math.max(0.7, R * 0.006);
        for (let i = 0; i < n; i++) { const q = i / (n - 1), an = -Math.PI / 2 + (q - 0.5) * 2.9 + Math.sin(T * 1.3 + i) * 0.01 + sw * 0.05, L = R * (0.92 + 0.08 * hsh(i + 3));
          const ex = x + Math.cos(an) * L, ey = y + Math.sin(an) * L * 0.78 + Math.abs(q - 0.5) * R * 0.08; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + Math.cos(an) * L * 0.55, y + Math.sin(an) * L * 0.5, ex, ey); ctx.stroke(); }
        if (R > 60 && (o.fine ?? 1) > 0) { ctx.lineWidth = 0.6; ctx.strokeStyle = C.rgba([240, 236, 226], 0.35); for (let i = 0; i < n; i += 2) { const q = i / (n - 1), an = -Math.PI / 2 + (q - 0.5) * 2.9, L = R * 0.92, ex = x + Math.cos(an) * L, ey = y + Math.sin(an) * L * 0.78 + Math.abs(q - 0.5) * R * 0.08;
          for (const f of [0.55, 0.75, 0.9]) { const px = C.lerp(x, ex, f), py = C.lerp(y, ey, f), pa = an + 1.2; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + Math.cos(pa) * R * 0.04, py + Math.sin(pa) * R * 0.04); ctx.stroke(); } } }
        ctx.strokeStyle = C.rgba([210, 200, 180], 0.9); ctx.lineWidth = Math.max(0.8, R * 0.008); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + R * 1.0); ctx.stroke();
        ctx.fillStyle = C.rgba(C.mixc([80, 56, 34], [180, 130, 80], o.lit ?? 0.5), 1); ctx.beginPath(); ctx.ellipse(x, y + R * 1.17, R * 0.045, R * 0.17, 0, 0, 6.283); ctx.fill();
        ctx.restore(); };
      // ---- cabeza de diente de león (esfera de semillas). gone(i) => true si esa semilla ya voló
      const puff = (x, y, R, o) => { o = o || {}; ctx.save(); const n = o.n || 80;
        if (o.stem !== false) { ctx.strokeStyle = o.stemC || "#0c100a"; ctx.lineWidth = Math.max(2, R * 0.05); ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + R * 0.15, y + (o.stemL || R * 3) * 0.5, x - R * 0.05, y + (o.stemL || R * 3)); ctx.stroke(); }
        C.glow(ctx, x, y, R * 1.5, o.gcol || [230, 230, 255], 0.18 * (o.glow ?? 1));
        ctx.lineCap = "round";
        for (let i = 0; i < n; i++) { const an = i * 2.39996, zz = 1 - 2 * (i + 0.5) / n, rr = Math.sqrt(1 - zz * zz), ex = x + Math.cos(an) * rr * R, ey = y + Math.sin(an) * rr * R * 0.98;
          if (o.gone && o.gone(i, (ex - x) / R, (ey - y) / R)) continue;
          const fr = zz > 0 ? 1 : 0.55; ctx.strokeStyle = C.rgba([230, 226, 214], (0.3 + 0.4 * (zz + 1) / 2) * fr); ctx.lineWidth = Math.max(0.6, R * 0.006); ctx.beginPath(); ctx.moveTo(x + (ex - x) * 0.15, y + (ey - y) * 0.15); ctx.lineTo(ex, ey); ctx.stroke();
          const pa = Math.atan2(ey - y, ex - x), spr = 0.3 + (1 - rr) * 0.6; for (let f = -3; f <= 3; f++) { const fa = pa + f * spr; ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(ex + Math.cos(fa) * R * 0.17, ey + Math.sin(fa) * R * 0.17); ctx.stroke(); } }
        ctx.fillStyle = "#2a2418"; ctx.beginPath(); ctx.arc(x, y, R * 0.13, 0, 6.283); ctx.fill(); ctx.restore(); };
      // ---- semillita volando (penacho chico)
      const flyer = (x, y, s, a, o) => { if (a <= 0.01) return; ctx.save(); ctx.translate(x, y); ctx.rotate((o && o.rot) || Math.sin(T * 1.2 + x * 0.01) * 0.25); tuft(0, 0, s, a, { n: 14, fine: 0, lit: 0.4 }); C.glow(ctx, 0, 0, s * 2.2, [230, 230, 255], 0.12 * a); ctx.restore(); };
      // ---- coco. (x, y) centro; s = radio; rot
      const coco = (x, y, s, rot, o) => { o = o || {}; const lit = o.lit ?? 0.5; ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0);
        const g = ctx.createLinearGradient(0, -s, 0, s); g.addColorStop(0, C.rgba(C.mixc([52, 46, 26], [128, 106, 62], lit), 1)); g.addColorStop(0.6, C.rgba(C.mixc([40, 30, 18], [92, 70, 42], lit), 1)); g.addColorStop(1, "rgb(22,15,9)"); ctx.fillStyle = g;
        ctx.beginPath(); ctx.moveTo(s * 1.3, -s * 0.15); ctx.bezierCurveTo(s * 1.05, -s * 0.95, -s * 0.7, -s * 1.0, -s * 1.0, -s * 0.2); ctx.bezierCurveTo(-s * 1.15, s * 0.6, -s * 0.2, s * 0.98, s * 0.4, s * 0.8); ctx.bezierCurveTo(s * 0.95, s * 0.6, s * 1.2, s * 0.2, s * 1.3, -s * 0.15); ctx.fill();
        ctx.strokeStyle = C.rgba(C.mixc([30, 22, 12], [70, 52, 30], lit), 0.7); ctx.lineWidth = Math.max(1, s * 0.03);
        for (let k = 0; k < 9; k++) { const yy = -s * 0.8 + k * s * 0.2; ctx.beginPath(); ctx.moveTo(-s * 0.9 * Math.sqrt(Math.max(0.05, 1 - (yy / s) ** 2)), yy); ctx.quadraticCurveTo(0, yy + s * 0.12, s * 1.0 * Math.sqrt(Math.max(0.05, 1 - (yy / s) ** 2)), yy - s * 0.05); ctx.stroke(); }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || WARM2, o.rimA); ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-s * 0.95, -s * 0.3); ctx.bezierCurveTo(-s * 0.7, -s * 0.98, s * 1.0, -s * 0.95, s * 1.1, -s * 0.15); ctx.stroke(); }
        ctx.restore(); };
      // ---- plántula. (x, y) = base (donde está la semilla); L = largo del tallo; hook 1 = doblada en gancho, 0 = derecha; op = hojas abiertas; gr = verde
      const seedling = (x, y, L, hook, op, gr, o) => { o = o || {}; if (L <= 1) return null; const st = 4, pts = [[x, y]]; let px = x, py = y, an = 0; const Lh = Math.min(L, o.hookL || 70), sw = Math.sin(T * 0.8) * 0.03 * (o.wind ?? 1);
        for (let s = st; s <= L; s += st) { an = s < L - Lh ? sw * s / L : sw + Math.PI * 0.92 * hook * (s - (L - Lh)) / Lh; px += Math.sin(an) * st; py -= Math.cos(an) * st; pts.push([px, py]); }
        const col = C.mixc(o.pale || PALE, o.green || GREEN, gr), w = o.w || 9;
        ctx.save(); ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.strokeStyle = C.rgba(C.mixc(col, [30, 30, 20], 0.15), 1); ctx.lineWidth = w; ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.stroke();
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || WARM2, o.rimA); ctx.lineWidth = 2; ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0] - w * 0.35, p[1]) : ctx.moveTo(p[0] - w * 0.35, p[1])); ctx.stroke(); ctx.globalCompositeOperation = "source-over"; }
        const dir = an, lx = Math.sin(dir), ly = -Math.cos(dir), cs = (o.leaf || 34);
        for (const sg of [-1, 1]) { const spread = C.lerp(0.12, 1.25, op), la = dir + sg * spread, lw = cs * (0.75 + 0.35 * op);
          ctx.save(); ctx.translate(px, py); ctx.rotate(la); ctx.fillStyle = C.rgba(C.mixc(col, [255, 255, 230], 0.1), 1); ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(lw * 0.45, -lw * 0.55, 0, -lw * 1.15); ctx.quadraticCurveTo(-lw * 0.45, -lw * 0.55, 0, 0); ctx.fill();
          ctx.strokeStyle = C.rgba(C.mixc(col, [20, 40, 20], 0.5), 0.6); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -lw); ctx.stroke(); ctx.restore(); }
        if ((o.glow || 0) > 0.01) C.glow(ctx, px, py, cs * 2.4, C.mixc(WARM2, GREEN, gr), 0.35 * o.glow);
        ctx.restore(); return [px, py, pts]; };
      // ---- raíz que baja
      const root = (x, y, len, a, sd, o) => { o = o || {}; if (len <= 1 || a <= 0.01) return; ctx.save(); ctx.strokeStyle = C.rgba(o.col || [210, 196, 160], a); ctx.lineCap = "round";
        const br = (px, py, an, L, w, lv) => { if (L < 2) return; const ex = px + Math.sin(an) * L, ey = py + Math.cos(an) * L; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(px, py); ctx.quadraticCurveTo((px + ex) / 2 + (hsh(sd + lv * 7 + px) - 0.5) * L * 0.3, (py + ey) / 2, ex, ey); ctx.stroke();
          if (lv < 3) for (let k = 0; k < 3; k++) { const q = 0.3 + k * 0.25, bx = C.lerp(px, ex, q), by = C.lerp(py, ey, q), sg = k % 2 ? 1 : -1; br(bx, by, an + sg * (0.8 + hsh(sd + k + lv * 3) * 0.5), L * 0.42, w * 0.55, lv + 1); } };
        br(x, y, (o.an || 0), len, o.w || 5, 0); ctx.restore(); };
      // ---- mano ahuecada (palma arriba, dedos a la izquierda). Devuelve el punto donde descansa algo
      const hand = (x, y, s, o) => { o = o || {}; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); const F = o.fill || "#0a0709", rim = o.rim || WARM2, ra = o.rimA || 0;
        // mano de lado, palma arriba: antebrazo (derecha-abajo), dorso, dedos juntos con las puntas un poco hacia arriba (izquierda), pulgar acostado encima
        ctx.fillStyle = F; ctx.beginPath(); ctx.moveTo(1100, 760); ctx.lineTo(380, 330); ctx.bezierCurveTo(270, 262, 110, 212, -90, 182); ctx.bezierCurveTo(-210, 164, -300, 130, -350, 62);
        ctx.bezierCurveTo(-372, 30, -368, -12, -342, -26); ctx.bezierCurveTo(-318, -38, -292, -20, -272, 2); ctx.bezierCurveTo(-200, 44, -80, 58, 60, 52); ctx.bezierCurveTo(170, 48, 270, 70, 360, 108); ctx.lineTo(1120, 470); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = "rgba(0,0,0,0.8)"; ctx.lineWidth = 3; for (const [fx, fy, l] of [[-318, -4, 70], [-290, 14, 80], [-258, 30, 86]]) { ctx.beginPath(); ctx.moveTo(fx, fy); ctx.quadraticCurveTo(fx + 8, fy + l * 0.5, fx + 30, fy + l); ctx.stroke(); }
        for (const [kx, ky] of [[-200, 160], [-140, 176]]) { ctx.beginPath(); ctx.arc(kx, ky, 24, 0.2, 1.2); ctx.stroke(); }
        if (ra > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, ra); ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-350, 62); ctx.bezierCurveTo(-372, 30, -368, -12, -342, -26); ctx.bezierCurveTo(-318, -38, -292, -20, -272, 2); ctx.bezierCurveTo(-200, 44, -80, 58, 60, 52); ctx.stroke();
          ctx.lineWidth = 2; ctx.strokeStyle = C.rgba(rim, ra * 0.35); ctx.beginPath(); ctx.moveTo(-350, 62); ctx.bezierCurveTo(-300, 130, -210, 164, -90, 182); ctx.bezierCurveTo(110, 212, 270, 262, 380, 330); ctx.stroke(); ctx.globalCompositeOperation = "source-over"; }
        ctx.fillStyle = C.rgba(C.mixc([10, 7, 9], [40, 28, 30], 0.5), 1); ctx.beginPath(); ctx.moveTo(340, 96); ctx.bezierCurveTo(270, 40, 190, 10, 110, 10); ctx.bezierCurveTo(70, 10, 58, 40, 80, 56); ctx.bezierCurveTo(160, 74, 260, 100, 330, 140); ctx.closePath(); ctx.fill();
        if (ra > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, ra * 0.9); ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(300, 66); ctx.bezierCurveTo(250, 36, 180, 10, 110, 10); ctx.bezierCurveTo(80, 10, 64, 26, 68, 42); ctx.stroke(); }
        ctx.restore(); return [x - 120 * s, y + 52 * s]; };
      // ---- dedo desde la derecha-abajo; devuelve la punta
      const finger = (tx, ty, o) => { o = o || {}; const fp = []; for (let k = 0; k <= 30; k++) { const q = k / 30; fp.push([C.lerp(1760, tx + 40, q) - Math.sin(q * Math.PI) * 30, C.lerp(1010, ty + 30, q) + Math.sin(q * Math.PI) * 40]); }
        ctx.save(); const ang = Math.atan2(fp[30][1] - fp[25][1], fp[30][0] - fp[25][0]), nx = -Math.sin(ang), ny = Math.cos(ang); ctx.fillStyle = o.fill || "#0b0a0c"; ctx.beginPath();
        fp.forEach(([px, py], k) => { const w = C.lerp(64, 44, k / 30); k ? ctx.lineTo(px + nx * w, py + ny * w) : ctx.moveTo(px + nx * w, py + ny * w); });
        ctx.arc(fp[30][0], fp[30][1], 44, ang + Math.PI / 2, ang - Math.PI / 2, true);
        for (let k = 30; k >= 0; k--) { const w = C.lerp(64, 44, k / 30); ctx.lineTo(fp[k][0] - nx * w, fp[k][1] - ny * w); } ctx.closePath(); ctx.fill();
        ctx.strokeStyle = "rgba(40,36,40,0.9)"; ctx.lineWidth = 3; for (const q of [12, 21]) { ctx.beginPath(); ctx.moveTo(fp[q][0] - nx * 30, fp[q][1] - ny * 30); ctx.quadraticCurveTo(fp[q][0] + 8, fp[q][1] - 4, fp[q][0] + nx * 20, fp[q][1] + ny * 20); ctx.stroke(); }
        ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || WARM2, o.rimA ?? 0.3); ctx.lineWidth = 3; ctx.beginPath(); fp.forEach(([px, py], k) => { const w = C.lerp(64, 44, k / 30) - 3; k ? ctx.lineTo(px - nx * w, py - ny * w) : ctx.moveTo(px - nx * w, py - ny * w); }); ctx.arc(fp[30][0], fp[30][1], 41, ang - Math.PI / 2, ang - Math.PI / 2 + 1.2); ctx.stroke(); ctx.restore();
        return [fp[30][0] + Math.cos(ang) * 6, fp[30][1] - 44]; };
      // ---- árbol de luz (contorno de una conífera) que se dibuja de abajo hacia arriba
      const ghostTree = (x, y, h, a, upto, o) => { o = o || {}; if (a <= 0.01) return; const w = h * (o.wr || 0.26), col = o.col || WARM2, tb = o.trunk ?? 0.42;
        const ut = C.clamp(upto / 0.35); glowLine([[x - w * 0.12, y], [x - w * 0.09, y - h * tb]], 1.7, col, a, ut); glowLine([[x + w * 0.12, y], [x + w * 0.09, y - h * tb]], 1.7, col, a, ut);
        const cy = y - h * (tb + (1 - tb) * 0.5), ry = h * (1 - tb) * 0.52, pts = []; for (let k = 0; k <= 72; k++) { const th = Math.PI / 2 + k / 72 * 6.283, bump = 1 + 0.08 * Math.sin(th * 7) + 0.05 * Math.sin(th * 13 + 1); pts.push([x + Math.cos(th) * w * bump, cy + Math.sin(th) * ry * bump * (Math.sin(th) < 0 ? 1.05 : 0.9)]); }
        const uc = C.clamp((upto - 0.3) / 0.7), half = Math.floor(pts.length / 2); glowLine(pts.slice(0, half + 1), 1.6, col, a, uc); glowLine(pts.slice(half).reverse(), 1.6, col, a, uc);
        const ub = C.clamp((upto - 0.6) / 0.4); if (ub > 0.01) for (const [ox, oy, rr] of [[-0.35, 0.15, 0.32], [0.3, -0.1, 0.36], [-0.05, -0.5, 0.3]]) { const arc = []; for (let k = 0; k <= 16; k++) { const th = Math.PI * (1.1 + 0.8 * k / 16); arc.push([x + ox * w + Math.cos(th) * rr * w, cy + oy * ry + Math.sin(th) * rr * ry]); } glowLine(arc, 1.1, col, a * 0.55, ub); } };
      // ---- íconos de luz de lo que cada semilla llega a ser (unidades −1..1)
      const GROWN = (() => { const G = [];
        const palm = (ox, oy, sc) => { const out = [[[ox, oy + sc], [ox + 0.08 * sc, oy], [ox + 0.15 * sc, oy - 0.55 * sc]]]; for (let k = 0; k < 6; k++) { const an = -Math.PI / 2 + (k - 2.5) * 0.55, pts = []; for (let q = 0; q <= 8; q++) { const u = q / 8; pts.push([ox + 0.15 * sc + Math.cos(an) * 0.6 * sc * u, oy - 0.55 * sc + Math.sin(an) * 0.35 * sc * u + 0.35 * sc * u * u]); } out.push(pts); } return out; };
        G.push(palm(0, 0, 1));
        G.push([[[0, 1], [0.02, 0.4], [0, -0.1]], [[0, -0.1], [-0.35, -0.35], [-0.7, -0.3], [-0.4, -0.05], [0, -0.1]], [[0, -0.1], [0.35, -0.4], [0.7, -0.35], [0.4, -0.05], [0, -0.1]]]);
        const pf = [[[0, 1], [0.05, 0.4], [0, -0.2]]]; for (let k = 0; k < 14; k++) { const a = k / 14 * 6.283; pf.push([[0.2 * Math.cos(a), -0.45 + 0.2 * Math.sin(a)], [0.55 * Math.cos(a), -0.45 + 0.55 * Math.sin(a)]]); } G.push(pf);
        const cp = palm(-0.1, 0.05, 0.85); cp.push(Array.from({ length: 21 }, (_, k) => [-1 + k * 0.1, 0.9 + 0.06 * Math.sin(k * 1.4)])); G.push(cp);
        const sq = [[[-0.06, 1], [-0.04, 0.6]], [[0.06, 1], [0.04, 0.6]]], l = [], r = []; for (let k = 0; k <= 7; k++) { const q = k / 7, yy = 0.7 - 1.7 * q, ww = 0.45 * (1 - q); l.push([-ww, yy], [-ww * 0.5, yy - 0.1]); r.push([ww, yy], [ww * 0.5, yy - 0.1]); } sq.push(l, r); G.push(sq);
        return G; })();
      const grownIcon = (k, x, y, s, a, upto) => { if (a <= 0.01) return; const segs = GROWN[k], n = segs.length; segs.forEach((sg, i) => { const u = C.clamp(upto * n - i); if (u <= 0) return; glowLine(sg.map(([px, py]) => [x + px * s, y + py * s]), 2.0, WARM2, a, u); }); };
      // ---- tierra en corte: superficie en sY; oscuridad abajo
      const soil = (sY, lit, sd) => { ctx.save(); const g = ctx.createLinearGradient(0, sY, 0, sY + 900); g.addColorStop(0, C.rgba(C.mixc([44, 30, 22], [90, 62, 42], lit), 1)); g.addColorStop(0.3, "rgb(24,16,12)"); g.addColorStop(1, "rgb(8,6,5)"); ctx.fillStyle = g;
        const yAt = (x) => sY + 6 * V.fbm(x * 0.004, sd, 3); ctx.beginPath(); ctx.moveTo(-700, sY + 1400); for (let x = -700; x <= W + 700; x += 10) ctx.lineTo(x, yAt(x)); ctx.lineTo(W + 700, sY + 1400); ctx.closePath(); ctx.fill();
        for (let k = 0; k < 4; k++) { const yy = sY + 140 + k * 190; ctx.strokeStyle = `rgba(70,50,36,${0.22 - k * 0.03})`; ctx.lineWidth = 14; ctx.beginPath(); for (let x = -700; x <= W + 700; x += 20) { const y2 = yy + 30 * V.fbm(x * 0.002, sd + k * 5, 3); x === -700 ? ctx.moveTo(x, y2) : ctx.lineTo(x, y2); } ctx.stroke(); }
        for (let i = 0; i < 70; i++) { const px = -200 + hsh(i + sd) * (W + 400), py = sY + 40 + hsh(i * 3 + sd) * 820, r = 4 + 16 * hsh(i * 7 + sd) ** 2; ctx.fillStyle = `rgba(${60 + 30 * hsh(i)},${46 + 20 * hsh(i)},${36},0.55)`; ctx.beginPath(); ctx.ellipse(px, py, r * 1.3, r, hsh(i + 9) * 3, 0, 6.283); ctx.fill(); }
        ctx.restore(); return yAt; };
      // ---- meseta de Masada: base en y, cima en y − h
      const mesa = (x, y, w, h, o) => { o = o || {}; ctx.save(); const x0 = x - w / 2, x1 = x + w / 2, top = y - h;
        ctx.fillStyle = o.fill || "#0c0808"; ctx.beginPath(); ctx.moveTo(x0 - 300, y + 10); ctx.quadraticCurveTo(x0 - 80, y - h * 0.15, x0 + w * 0.04, y - h * 0.55);
        for (let k = 0; k <= 20; k++) { const q = k / 20; ctx.lineTo(C.lerp(x0 + w * 0.04, x0 + w * 0.12, q) + 10 * V.fbm(q * 5, 3, 2), C.lerp(y - h * 0.55, top + 8, q)); }
        for (let xx = x0 + w * 0.12; xx <= x1 - w * 0.1; xx += 12) ctx.lineTo(xx, top + 6 * V.fbm(xx * 0.01, 5, 2));
        for (let k = 0; k <= 20; k++) { const q = k / 20; ctx.lineTo(C.lerp(x1 - w * 0.1, x1 - w * 0.02, q) + 12 * V.fbm(q * 5, 7, 2), C.lerp(top + 8, y - h * 0.5, q)); }
        ctx.quadraticCurveTo(x1 + 80, y - h * 0.15, x1 + 340, y + 10); ctx.closePath(); ctx.fill();
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || WARM2, o.rimA); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x0 + w * 0.12, top); for (let xx = x0 + w * 0.12; xx <= x1 - w * 0.1; xx += 12) ctx.lineTo(xx, top + 6 * V.fbm(xx * 0.01, 5, 2)); for (let k = 0; k <= 20; k++) { const q = k / 20; ctx.lineTo(C.lerp(x1 - w * 0.1, x1 - w * 0.02, q) + 12 * V.fbm(q * 5, 7, 2), C.lerp(top + 8, y - h * 0.5, q)); } ctx.stroke(); ctx.globalCompositeOperation = "source-over"; }
        ctx.fillStyle = o.fill || "#0c0808"; for (let i = 0; i < 9; i++) { const rx = x0 + w * (0.2 + 0.07 * i) + hsh(i) * 20, rw = 10 + 26 * hsh(i + 2), rh = 4 + 9 * hsh(i + 4); ctx.fillRect(rx, top - rh + 2, rw, rh); }
        ctx.strokeStyle = C.rgba(o.rim || WARM2, 0.18 * (o.rimA || 0)); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x1 - w * 0.06, y - h * 0.45); for (let k = 0; k < 7; k++) ctx.lineTo(x1 - w * 0.06 + (k % 2 ? 60 : -10) + k * 18, y - h * 0.45 + k * h * 0.065); ctx.stroke();
        ctx.restore(); };
      // ---- tronco de secuoya (de y hacia arriba, hasta y − h)
      const sequoia = (x, y, w, h, o) => { o = o || {}; ctx.save(); const top = y - h, lit = o.lit ?? 0.5;
        const g = ctx.createLinearGradient(x - w / 2, 0, x + w / 2, 0); g.addColorStop(0, C.rgba(C.mixc([70, 34, 22], [170, 90, 56], lit), 1)); g.addColorStop(0.45, C.rgba(C.mixc([50, 24, 16], [120, 60, 38], lit), 1)); g.addColorStop(1, "rgb(14,8,6)"); ctx.fillStyle = g;
        ctx.beginPath(); ctx.moveTo(x - w * 0.9, y + 8); ctx.quadraticCurveTo(x - w * 0.52, y - w * 0.2, x - w * 0.5, y - w * 0.6); ctx.lineTo(x - w * 0.44, top); ctx.lineTo(x + w * 0.44, top); ctx.lineTo(x + w * 0.5, y - w * 0.6); ctx.quadraticCurveTo(x + w * 0.52, y - w * 0.2, x + w * 0.95, y + 8); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = "rgba(20,10,6,0.55)"; ctx.lineCap = "round"; for (let i = 0; i < 18; i++) { const fx = x - w * 0.42 + i * w * 0.05 + (hsh(i) - 0.5) * 10; ctx.lineWidth = 3 + 5 * hsh(i + 3); ctx.beginPath(); ctx.moveTo(fx + (fx - x) * 0.4, y + 4); for (let yy = y - w * 0.3; yy > top; yy -= 60) ctx.lineTo(fx + 6 * Math.sin(yy * 0.01 + i), yy); ctx.stroke(); }
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || WARM2, o.rimA); ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x - w * 0.9, y + 8); ctx.quadraticCurveTo(x - w * 0.52, y - w * 0.2, x - w * 0.5, y - w * 0.6); ctx.lineTo(x - w * 0.44, top); ctx.stroke(); }
        ctx.restore(); };
      // ---- palmera con frondas de hojuelas. (x, y) base; h alto; lean (rad, + a la derecha); devuelve la copa
      const palm2 = (x, y, h, lean, o) => { o = o || {}; const fill = o.fill || "#060405", sw = Math.sin(T * 0.7 + x * 0.01) * 0.02, ln = lean + sw, tx = x + Math.sin(ln) * h, ty = y - Math.cos(ln) * h * 0.98, mx = x + Math.sin(ln) * h * 0.25, my = y - h * 0.55;
        ctx.save(); ctx.fillStyle = fill; ctx.strokeStyle = fill; ctx.lineCap = "round";
        const N = 20, Lp = [], Rp = []; for (let k = 0; k <= N; k++) { const q = k / N, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q, px = a * x + b * mx + c * tx, py = a * y + b * my + c * ty, w = h * C.lerp(0.045, 0.024, q); Lp.push([px - w, py]); Rp.push([px + w, py]); }
        ctx.beginPath(); Lp.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); for (let i = N; i >= 0; i--) ctx.lineTo(Rp[i][0], Rp[i][1]); ctx.closePath(); ctx.fill();
        if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim || WARM2, o.rimA * 0.7); ctx.lineWidth = 2; ctx.beginPath(); Rp.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.stroke(); ctx.globalCompositeOperation = "source-over"; ctx.strokeStyle = fill; }
        const nf = 11; for (let f = 0; f < nf; f++) { const a = -Math.PI + (f + 0.5) / nf * Math.PI + Math.sin(T * 0.9 + f) * 0.03, Lf = h * (0.36 + 0.1 * hsh(f + 3)) * (Math.abs(Math.cos(a)) * 0.35 + 0.65), dr = 0.45 + 0.5 * Math.abs(Math.cos(a));
          const pt = (u) => [tx + Math.cos(a) * Lf * u, ty + Math.sin(a) * Lf * u * 0.95 + dr * Lf * u * u];
          ctx.lineWidth = h * 0.012; ctx.beginPath(); for (let k = 0; k <= 12; k++) { const [px, py] = pt(k / 12); k ? ctx.lineTo(px, py) : ctx.moveTo(px, py); } ctx.stroke();
          ctx.lineWidth = Math.max(1.2, h * 0.006); for (let k = 2; k <= 12; k++) { const u = k / 12, [px, py] = pt(u), [qx, qy] = pt(u - 0.05), dx = px - qx, dy = py - qy, d = Math.hypot(dx, dy) || 1, nx = -dy / d, ny = dx / d, ll = Lf * 0.17 * (1 - u * 0.6);
            for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + (nx * sg * 0.6 + dx / d * 0.5) * ll, py + (ny * sg * 0.45 + dy / d * 0.35) * ll + ll * 0.7); ctx.stroke(); } } }
        if (o.nuts) for (let k = 0; k < o.nuts; k++) { ctx.beginPath(); ctx.arc(tx + (k - (o.nuts - 1) / 2) * h * 0.035, ty + h * 0.035 + (k % 2) * h * 0.02, h * 0.028, 0, 6.283); ctx.fill(); }
        ctx.restore(); return [tx, ty]; };
      // ---- maceta
      const pot = (x, y, s, o) => { o = o || {}; ctx.save(); const g = ctx.createLinearGradient(x - 130 * s, 0, x + 130 * s, 0); g.addColorStop(0, C.rgba(C.mixc([90, 44, 28], [190, 104, 64], o.lit ?? 0.5), 1)); g.addColorStop(1, "rgb(30,14,10)"); ctx.fillStyle = g;
        ctx.beginPath(); ctx.moveTo(x - 120 * s, y - 150 * s); ctx.lineTo(x + 120 * s, y - 150 * s); ctx.lineTo(x + 92 * s, y); ctx.lineTo(x - 92 * s, y); ctx.closePath(); ctx.fill(); ctx.fillRect(x - 134 * s, y - 180 * s, 268 * s, 36 * s);
        ctx.fillStyle = "#1c120c"; ctx.beginPath(); ctx.ellipse(x, y - 180 * s, 124 * s, 18 * s, 0, 0, 6.283); ctx.fill(); ctx.restore(); return y - 180 * s; };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: una semilla en tu mano; espera, empuja, viaja; cinco semillas de luz
ST0 = """
      const EX = [600, 780, 960, 1140, 1320], EY = [480, 430, 410, 430, 480], TK = [17.7, 18.2, 18.7, 19.2, 19.7];
      const shot = T < 10.2 ? 0 : (T < 17.3 ? 1 : 2);
      if (shot === 0) {
        // primer plano: una semilla de luz en tu mano; empieza (4.0): se abre una grieta verde
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [10.2, 1.12]]), fx: 930, fy: 620 };
        const up = P(-1, 10);
        V.sky(ctx, [[0, [6, 6, 16]], [0.6, C.mixc([24, 20, 40], [70, 46, 60], up)], [1, C.mixc([50, 36, 50], [170, 110, 80], up)]], 0, H);
        for (let i = 0; i < 18; i++) C.glow(ctx, hsh(i) * W, 200 + hsh(i + 5) * 700, 60 + 90 * hsh(i + 9), C.mixc([255, 170, 100], [200, 180, 230], hsh(i + 2)), 0.1 + 0.12 * up);
        V.camLayer(ctx, cam, 1.0, () => { const [sx, sy] = hand(1060, 650, 0.95, { rimA: 0.15 + 0.5 * P(5.2, 7.5), rim: [255, 206, 150] });
          const sp = P(3.9, 5.0), gl = 0.6 + 0.3 * Math.sin(T * 1.6);
          seed(1, sx, sy - 24, 34, -0.12, { lit: 0.55 + 0.35 * P(0, 3), glow: gl });
          if (sp > 0.01) { glowLine([[sx + 8, sy - 50], [sx + 14, sy - 50 - 18 * sp], [sx + 10, sy - 50 - 34 * sp]], 2.2, GREEN, 0.8 * sp, 1); C.glow(ctx, sx + 12, sy - 80, 60, GREEN, 0.25 * sp); } });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 11 });
        V.grade(ctx, { warm: 0.3 + 0.3 * up, sun: [1500, 400], floorA: 0.35, cool: 0.25 });
        dip(P(9.7, 10.2));
      } else if (shot === 1) {
        // en la colina antes del amanecer: espera (10.4), empuja (12.1: un brote a tus pies), viaja (14.4: semillas al viento)
        const up = P(10.2, 17.3), cam = { x: K([[10.2, -30], [17.3, 30]]), y: 0, z: K([[10.2, 1.04], [17.3, 1.1]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.2 + 0.4 * up, 1540, C.lerp(900, 840, up), 17, { stars: 0.6 * (1 - up) });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [16, 13, 15], [3, 3, 4], { seed: 7, rim: L.hor2, rimA: 0.4 });
          V.grass(ctx, T, yG, -400, 2300, { n: 120, seed: 17, h: 15, col: "#0a0808", skip: (x) => Math.abs(x - 1120) < 40 });
          V.longShadow(ctx, 880, 866, 220, 0.45, -1);
          fig(880, 866, 320, { look: 0.1 + 0.3 * P(14.4, 16), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.6, light: 1, glow: 0.2, seed: 1.3 });
          const g = P(12.0, 14.0); seedling(1110, 868, 10 + 70 * g, 1 - P(13.2, 14.4), P(13.6, 14.6), P(13.6, 15), { w: 5, leaf: 16, glow: g, hookL: 30, rimA: 0.4, rim: L.hor2 }); });
        for (let i = 0; i < 14; i++) { const q = (T - 14.2 - hsh(i) * 1.5) / 4.0; if (q <= 0 || q > 1.2) continue; const x = C.lerp(300 + hsh(i + 2) * 300, 1700, q), y = 640 + hsh(i + 5) * 160 - q * 220 + Math.sin(T * 1.3 + i) * 18; flyer(x, y, 16, C.clamp(q * 6) * (1 - C.clamp((q - 1) * 5))); }
        V.motes(ctx, T, { n: 70, alpha: 0.35, cam: cam, seed: 13 });
        V.grade(ctx, { warm: 0.25 + 0.35 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.35 * (1 - up) });
        dip(1 - P(10.2, 10.8)); dip(P(16.8, 17.3));
      } else {
        // cinco semillas de luz sobre ti; bajan a tu altura (24.2–26.6)
        const up = P(17.3, 28), cam = { x: K([[17.3, -20], [28, 20]]), y: 0, z: K([[17.3, 1.0], [28, 1.08]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.45 + 0.45 * up, 1540, C.lerp(850, 780, up), 21);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 15], [3, 3, 4], { seed: 5, rim: L.hor2, rimA: 0.45 });
          V.grass(ctx, T, yG, -400, 2300, { n: 140, seed: 21, h: 16, col: "#0a0808", skip: (x) => Math.abs(x - 960) < 50 });
          V.longShadow(ctx, 960, 866, 240, 0.5, -1);
          fig(960, 866, 320, { look: 0.55 * (1 - P(24, 26.5)) + 0.15, coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.7, light: 1, glow: 0.25 + 0.2 * P(24, 26), seed: 1.3 });
          for (let k = 0; k < 5; k++) { const q = P(TK[k] - 0.2, TK[k] + 1.4); if (q <= 0.001) continue; const d = P(24.2, 26.6);
            const x = C.lerp(EX[k], 960 + (k - 2) * 150, d), y = C.lerp(C.lerp(EY[k] - 90, EY[k], q) + Math.sin(T * 1.1 + k) * 6, 560 + Math.abs(k - 2) * 20, d);
            seed(k, x, y, [30, 26, 46, 30, 22][k], k === 2 ? 0 : Math.sin(T * 0.8 + k) * 0.2, { lit: 0.8, glow: q * (0.7 + 0.3 * Math.sin(T * 1.4 + k)) }); } });
        V.motes(ctx, T, { n: 80, alpha: 0.45, cam: cam, seed: 23 });
        V.grade(ctx, { warm: 0.35 + 0.4 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.2 * (1 - up) });
        dip(1 - P(17.3, 17.9));
      }
"""

# ---------------------------------------------------------------- CH1 la semilla que esperó dos mil años (Masada)
ST1 = """
      const shot = T < 4.6 ? 0 : (T < 11.3 ? 1 : (T < 16.0 ? 2 : (T < 25.6 ? 3 : 4)));
      const desert = (cam, up, sd, o) => { o = o || {}; const L = outside(cam, up, 1560, C.lerp(880, 790, up), sd, { noTrees: true, amp: 50, h0: [120, 90, 110], h1: [250, 160, 96], g1: [255, 214, 160] });
        return L; };
      if (shot === 0) {
        // de noche en el desierto: algo se enciende dentro de ti
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [4.6, 1.1]]), fx: 960, fy: 866 };
        const L = desert(cam, 0.12, 31);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [26, 20, 18], [5, 4, 4], { seed: 9, amp: 10, rim: L.hor2, rimA: 0.3 });
          V.longShadow(ctx, 960, 866, 220, 0.4, -1);
          fig(960, 866, 330, { look: 0.05, coat: "long", build: 1.04, fill: "#040305", rim: [210, 190, 230], rimA: 0.55, light: 1, glow: 0.1, seed: 2.2 });
          const gl = P(0.2, 2.2) * (0.75 + 0.25 * Math.sin(T * 2.2)); C.glow(ctx, 955, 866 - 330 * 0.7, 130, WARM, 0.55 * gl); seed(0, 955, 866 - 330 * 0.7, 18, 0.3, { lit: 0.9, glow: gl }); });
        V.grade(ctx, { warm: 0.15, floorA: 0.55, cool: 0.4 });
        dip(P(4.1, 4.6));
      } else if (shot === 1) {
        // Masada, en el desierto de Judea, al amanecer; algo brilla entre las ruinas (8.0)
        const up = P(4.6, 11.3), cam = { x: K([[4.6, -40], [8, 0], [11.3, 40]]), y: K([[4.6, 0], [8, 0], [11.3, -80]]), z: K([[4.6, 1.0], [8, 1.02], [11.3, 1.35]]), fx: 1000, fy: 600 };
        const L = desert(cam, 0.35 + 0.45 * up, 33);
        V.camLayer(ctx, cam, 0.35, () => { ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createLinearGradient(0, 830, 0, 870); g.addColorStop(0, "rgba(255,210,170,0)"); g.addColorStop(0.5, C.rgba([255, 210, 170], 0.25)); g.addColorStop(1, "rgba(255,210,170,0)"); ctx.fillStyle = g; ctx.fillRect(-400, 830, 800, 40); ctx.restore(); });
        V.camLayer(ctx, cam, 0.7, () => { mesa(1000, 880, 920, 330, { fill: "#140c0b", rim: L.hor2, rimA: 0.55 }); V.haze(ctx, 880, 50, L.hor, 0.35); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(900, [34, 24, 20], [6, 5, 5], { seed: 11, amp: 14, rim: L.hor2, rimA: 0.35 });
          for (let i = 0; i < 16; i++) D.rock(ctx, -200 + hsh(i) * 2300, 905, 40 + 60 * hsh(i + 3), 14 + 20 * hsh(i + 5), "#0c0807", i); });
        const [gx, gy] = V.proj(cam, 0.7, 1060, 552); const sp = PL(8.0, 8.8, 11, 12); C.glow(ctx, gx, gy, 40 + 30 * sp, WARM2, 0.7 * sp); dot(gx, gy, 3, [255, 240, 210], sp);
        lab("MASADA · DESIERTO DE JUDEA", 960, 330, PL(5.0, 5.8, 9.8, 10.6));
        V.motes(ctx, T, { n: 60, alpha: 0.35, cam: cam, seed: 37 });
        V.grade(ctx, { warm: 0.35 + 0.4 * up, sun: [L.sx, L.sy], floorA: 0.5, cool: 0.2 * (1 - up) });
        dip(1 - P(4.6, 5.2)); dip(P(10.8, 11.3));
      } else if (shot === 2) {
        // un cajón: décadas guardadas; tenían unos dos mil años
        const cam = { x: 0, y: 0, z: K([[11.3, 1.0], [16, 1.08]]), fx: 960, fy: 640 };
        V.sky(ctx, [[0, [8, 6, 8]], [1, [26, 18, 16]]], 0, H);
        C.glow(ctx, 600, 160, 700, [255, 190, 120], 0.22);
        V.camLayer(ctx, cam, 1.0, () => { ctx.save();
          ctx.fillStyle = "#2a1a12"; ctx.beginPath(); ctx.moveTo(560, 470); ctx.lineTo(1360, 470); ctx.lineTo(1440, 780); ctx.lineTo(480, 780); ctx.closePath(); ctx.fill();
          ctx.fillStyle = "#140c08"; ctx.beginPath(); ctx.moveTo(600, 500); ctx.lineTo(1320, 500); ctx.lineTo(1390, 760); ctx.lineTo(530, 760); ctx.closePath(); ctx.fill();
          const g = ctx.createLinearGradient(0, 760, 0, 870); g.addColorStop(0, "#3a2416"); g.addColorStop(1, "#1a0e08"); ctx.fillStyle = g; ctx.fillRect(470, 760, 980, 110);
          ctx.strokeStyle = "rgba(255,200,150,0.2)"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(470, 761); ctx.lineTo(1450, 761); ctx.stroke();
          ctx.fillStyle = "#0c0705"; ctx.beginPath(); ctx.ellipse(960, 815, 40, 12, 0, 0, 6.283); ctx.fill();
          ctx.fillStyle = "rgba(210,190,150,0.5)"; ctx.fillRect(1120, 560, 150, 90); ctx.fillStyle = "rgba(70,50,30,0.7)"; ctx.fillRect(1136, 580, 110, 4); ctx.fillRect(1136, 596, 80, 4); ctx.restore();
          const lit = 0.35 + 0.5 * P(13.5, 15.5);
          seed(0, 880, 650, 44, 0.25, { lit: lit, glow: 0.3 * lit }); seed(0, 980, 690, 44, -0.35, { lit: lit, glow: 0.3 * lit }); seed(0, 1060, 630, 44, 0.9, { lit: lit, glow: 0.3 * lit }); });
        lab("≈ 2 000 AÑOS", 960, 360, P(14.0, 14.8), 30);
        V.motes(ctx, T, { n: 90, alpha: 0.4, cam: cam, seed: 41 });
        V.grade(ctx, { warm: 0.4, sun: [600, 160], floorA: 0.35, cool: 0.1 });
        dip(1 - P(11.3, 11.9)); dip(P(15.5, 16.0));
      } else if (shot === 3) {
        // 2005: tres semillas en agua (17.5); las planta (19.3); semanas después, un brote verde (20.6); Matusalén (23.4)
        const cam = { x: 0, y: 0, z: K([[16, 1.0], [25.6, 1.1]]), fx: 960, fy: 700 };
        const day = P(19.8, 22.5);
        V.sky(ctx, [[0, [10, 8, 12]], [1, C.mixc([30, 22, 20], [60, 40, 30], day)]], 0, H);
        V.camLayer(ctx, cam, 0.8, () => { ctx.save(); const wg = ctx.createLinearGradient(0, 200, 0, 640); wg.addColorStop(0, C.rgba(C.mixc([60, 70, 110], [160, 190, 230], day), 1)); wg.addColorStop(1, C.rgba(C.mixc([120, 90, 90], [255, 214, 160], day), 1)); ctx.fillStyle = wg; ctx.fillRect(560, 200, 800, 480);
          ctx.fillStyle = "#120c0a"; ctx.fillRect(552, 190, 816, 16); ctx.fillRect(552, 674, 816, 16); ctx.fillRect(552, 190, 16, 500); ctx.fillRect(1352, 190, 16, 500); ctx.fillRect(952, 190, 16, 500); ctx.fillRect(552, 430, 816, 12); ctx.restore(); });
        C.glow(ctx, 960, 400, 700, WARM, 0.15 + 0.25 * day);
        V.camLayer(ctx, cam, 1.0, () => { ctx.fillStyle = "#160e0a"; ctx.fillRect(-200, 840, 2400, 300); ctx.fillStyle = "rgba(255,200,150,0.18)"; ctx.fillRect(-200, 840, 2400, 2);
          const top = pot(960, 842, 1.0, { lit: 0.3 + 0.5 * day });
          const bw = PL(16.9, 17.5, 19.0, 19.6); if (bw > 0.01) { ctx.save(); ctx.globalAlpha = bw; ctx.fillStyle = "rgba(120,160,200,0.5)"; ctx.beginPath(); ctx.ellipse(700, 820, 110, 22, 0, 0, 6.283); ctx.fill(); ctx.strokeStyle = "rgba(200,220,255,0.6)"; ctx.lineWidth = 2; ctx.stroke(); ctx.restore();
            for (let k = 0; k < 3; k++) seed(0, 660 + k * 40, 812 + Math.sin(T * 2 + k) * 2, 18, 0.2 * k, { lit: 0.6 }); }
          const pl = P(19.0, 19.6); if (pl > 0.01 && pl < 0.99) seed(0, C.lerp(700, 960, pl), C.lerp(790, top - 4, pl) - Math.sin(pl * Math.PI) * 90, 18, pl * 3, { lit: 0.7, glow: 0.4 });
          if (pl >= 0.99) { ctx.fillStyle = "#2a1c12"; ctx.beginPath(); ctx.ellipse(960, top - 2, 30, 6, 0, 0, 6.283); ctx.fill(); }
          const g = P(20.4, 22.4); seedling(960, top - 2, 6 + 170 * g, 1 - P(21.0, 22.0), P(21.4, 22.6), P(21.0, 22.4), { w: 9, leaf: 44, glow: 0.6 * g, hookL: 40, rimA: 0.4 }); });
        lab("2005", 960, 330, PL(16.2, 16.9, 20.2, 20.8), 34);
        lab("MATUSALÉN", 960, 330, P(23.4, 24.2), 34);
        V.motes(ctx, T, { n: 60, alpha: 0.35, cam: cam, seed: 43 });
        V.grade(ctx, { warm: 0.35 + 0.3 * day, sun: [960, 400], floorA: 0.35, cool: 0.15 });
        dip(1 - P(16.0, 16.6)); dip(P(25.1, 25.6));
      } else {
        // tú, al amanecer en el desierto: lo guardado sigue encendido; tierra (36), agua (37.2) y lo plantas (38.1)
        const up = P(25.6, 41), cam = { x: K([[25.6, -30], [42, 30]]), y: 0, z: K([[25.6, 1.0], [42, 1.1]]), fx: 960, fy: 866 };
        const L = desert(cam, 0.35 + 0.55 * up, 35);
        V.camLayer(ctx, cam, 0.5, () => { mesa(300, 870, 620, 160, { fill: C.rgba(C.mixc(L.hor, [16, 10, 10], 0.86), 1), rim: L.hor2, rimA: 0.0 }); V.haze(ctx, 866, 40, L.hor, 0.3); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [34, 24, 20], [6, 5, 5], { seed: 13, amp: 10, rim: L.hor2, rimA: 0.45 });
          palm2(1400, 870, 330, 0.08, { rim: L.hor2, rimA: 0.35 });
          V.longShadow(ctx, 880, 866, 230, 0.5, -1);
          fig(880, 866, 330, { look: -0.25 * P(35.5, 37.5) + 0.1, hunch: 0.25 * P(35.5, 37.5), coat: "long", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.6 + 0.2 * up, light: 1, glow: 0.15 + 0.15 * up, seed: 2.2 });
          const gl = (0.5 + 0.5 * P(34.4, 35.4)) * (0.75 + 0.25 * Math.sin(T * 2.2)) * (1 - 0.6 * P(38.2, 39.5)); C.glow(ctx, 875, 866 - 330 * 0.7, 120, WARM, 0.5 * gl); seed(0, 875, 866 - 330 * 0.7, 16, 0.3, { lit: 0.9, glow: gl });
          const soilA = P(35.9, 36.6); if (soilA > 0.01) { ctx.fillStyle = C.rgba([40, 26, 18], soilA); ctx.beginPath(); ctx.ellipse(1080, 868, 60 * soilA, 10, 0, Math.PI, 0); ctx.fill(); }
          for (let k = 0; k < 6; k++) { const q = (T - 37.1 - k * 0.12) / 0.6; if (q > 0 && q < 1) { ctx.fillStyle = "rgba(190,220,255,0.8)"; ctx.beginPath(); ctx.ellipse(1060 + k * 8, C.lerp(620, 860, q), 3, 6, 0, 0, 6.283); ctx.fill(); } }
          const pq = P(38.0, 38.8); if (pq > 0.01 && pq < 0.99) seed(0, C.lerp(880, 1080, pq), C.lerp(866 - 330 * 0.7, 858, pq) - Math.sin(pq * Math.PI) * 60, 14, pq * 4, { lit: 0.8, glow: 0.6 });
          const g = P(38.8, 41.5); seedling(1080, 862, 8 + 110 * g, 1 - P(39.4, 40.6), P(40, 41.2), P(39.6, 41), { w: 6, leaf: 26, glow: 0.7 * g, hookL: 34, rimA: 0.5, rim: L.hor2 }); });
        V.motes(ctx, T, { n: 80, alpha: 0.45, cam: cam, seed: 47 });
        V.grade(ctx, { warm: 0.35 + 0.45 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 * (1 - up) });
        dip(1 - P(25.6, 26.2));
      }
"""

# ---------------------------------------------------------------- CH2 lo que crece en lo oscuro (corte de la tierra)
ST2 = """
      const shot = T < 5.4 ? 0 : (T < 34.0 ? 1 : 2);
      if (shot === 0) {
        // de noche: subes una cuesta sin ver la luz todavía
        const cam = { x: K([[-1, -40], [5.4, 30]]), y: 0, z: K([[-1, 1.08], [5.4, 1.0]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.1 + 0.08 * P(-1, 5.4), 1600, 930, 51, { stars: 0.9, noSun: true });
        const x = 720 + 200 * P(-1, 5.4);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [12, 11, 14], [3, 3, 4], { seed: 15, rim: [160, 170, 220], rimA: 0.25 });
          V.grass(ctx, T, yG, -400, 2300, { n: 120, seed: 51, h: 15, col: "#07070a" });
          V.longShadow(ctx, x, 866, 200, 0.35, -1);
          fig(x, 866, 320, { walk: wkp(x, 720, 320), hunch: 0.35, lean: 0.06, coat: "jacket", build: 1.04, fill: "#030305", rim: [170, 180, 230], rimA: 0.55, light: 1, glow: 0.08, seed: 3.1 }); });
        V.grade(ctx, { warm: 0.05, floorA: 0.55, cool: 0.45 });
        dip(P(4.9, 5.4));
      } else if (shot === 1) {
        // corte de la tierra: la semilla germina a oscuras (5.9), vive de lo guardado (14.4), sube doblada en gancho (21.8), toca la luz (27.3), se endereza (29.6) y se vuelve verde (31)
        const SURF = 380, SX = 960, SY = 880;
        const cam = { x: 0, y: K([[5.4, 240], [17, 240], [27.0, 40], [34, 30]]), z: K([[5.4, 1.12], [17, 1.0], [34, 1.0]]), fx: 960, fy: 620 };
        const light = P(27.0, 29.5);
        V.camLayer(ctx, cam, 1.0, () => {
          V.sky(ctx, [[0, [20, 24, 46]], [0.6, C.mixc([60, 50, 70], [150, 110, 100], light)], [1, C.mixc([90, 70, 80], [255, 200, 140], light)]], SURF - 600, SURF + 6);
          V.range(ctx, { base: SURF - 4, amp: 60, freq: 0.003, seed: 61, col: C.mixc([40, 30, 40], [110, 70, 60], light), colB: [30, 22, 26], rim: [255, 210, 160], rimA: 0.25 * light, sunX: 1300 });
          C.glow(ctx, 1300, SURF - 30, 300, [255, 200, 140], 0.35 * light);
          const yS = soil(SURF, light, 7);
          V.grass(ctx, T, yS, -400, 2300, { n: 160, seed: 63, h: 18, col: "#0a0807", skip: (x) => Math.abs(x - SX) < 40 });
          root(SX - 6, SY + 10, 190 * P(14.2, 22), 0.55, 5, { an: 0.05, w: 5 });
          const L = 20 + (SY - SURF + 40) * P(16.8, 27.6) + 90 * P(29.4, 33.5), hk = 1 - P(27.6, 30.2);
          const r = seedling(SX, SY - 8, L, hk, P(30.6, 32.6), P(30.9, 33.2), { w: 10, leaf: 40, hookL: 80, glow: 0.3 + 0.4 * P(30.6, 33.2), rimA: 0.5 * light, rim: [255, 220, 170] });
          seed(1, SX, SY, 54, 0.15, { lit: 0.35 + 0.4 * P(14.2, 16), glow: 0.5 * PL(14.2, 15.4, 24, 30) });
          const fl = PL(14.6, 15.6, 26, 28); if (fl > 0.01 && r) { const pts = r[2], n = pts.length; for (let k = 0; k < 6; k++) { const q = ((T * 0.35 + k / 6) % 1), p = pts[Math.min(n - 1, Math.floor(q * n))]; C.glow(ctx, p[0], p[1], 16, WARM2, 0.7 * fl); dot(p[0], p[1], 2.4, [255, 240, 200], fl); } }
          const dk = 1 - P(27.0, 29.5); if (dk > 0.01) { const g = ctx.createRadialGradient(SX, SY - 100, 80, SX, SY - 100, 900); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, `rgba(0,0,0,${0.55 * dk})`); ctx.fillStyle = g; ctx.fillRect(-600, SURF, W + 1200, 1400); }
          if (light > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createLinearGradient(0, SURF - 300, 0, SURF + 20); g.addColorStop(0, "rgba(255,220,170,0)"); g.addColorStop(1, C.rgba([255, 220, 170], 0.18 * light)); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(SX - 60, SURF); ctx.lineTo(SX + 60, SURF); ctx.lineTo(SX + 380, SURF - 320); ctx.lineTo(SX + 160, SURF - 320); ctx.closePath(); ctx.fill(); ctx.restore(); }
        });
        V.motes(ctx, T, { n: 50, alpha: 0.35 * light, cam: cam, seed: 53 });
        V.grade(ctx, { warm: 0.45 * light, sun: [1300, 300], floorA: 0.2, cool: 0.2 * (1 - light) });
        dip(1 - P(5.4, 6.0)); dip(P(33.5, 34.0));
      } else {
        // al amanecer: caminas solo, nadie aplaude; detrás de ti, brotes que ya estaban creciendo bajo tierra (43+)
        const up = P(34, 46), cam = { x: K([[34, -40], [48, 40]]), y: 0, z: K([[34, 1.0], [48, 1.1]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.25 + 0.65 * up, 1560, C.lerp(860, 780, up), 57);
        const x = 620 + 300 * P(34.2, 41.5);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [20, 15, 14], [4, 3, 3], { seed: 17, rim: L.hor2, rimA: 0.45 });
          V.grass(ctx, T, yG, -400, 2300, { n: 120, seed: 57, h: 14, col: "#0a0707" });
          for (let i = 0; i < 9; i++) { const sx = 420 + i * 120 + hsh(i) * 40; if (Math.abs(sx - x) < 60) continue; const g = P(42.8 + i * 0.25, 44.8 + i * 0.25);
            seedling(sx, yG(sx) + 2, 6 + (40 + 30 * hsh(i + 2)) * g, 1 - P(43.6 + i * 0.25, 45 + i * 0.25), P(44 + i * 0.25, 45.4 + i * 0.25), P(43.8 + i * 0.25, 45.6 + i * 0.25), { w: 4, leaf: 14, hookL: 22, glow: 0.6 * g, rimA: 0.4, rim: L.hor2 }); }
          V.longShadow(ctx, x, 866, 240, 0.5, -1);
          fig(x, 866, 320, { walk: T > 34.2 && T < 41.5 ? wkp(x, 620, 320) : null, hunch: 0.3 * (1 - P(41, 43)), look: 0.2 * P(44, 46), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.6 + 0.2 * up, light: 1, glow: 0.15 + 0.2 * up, seed: 3.1 }); });
        V.motes(ctx, T, { n: 80, alpha: 0.45, cam: cam, seed: 59 });
        V.grade(ctx, { warm: 0.3 + 0.5 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.2 * (1 - up) });
        dip(1 - P(34.0, 34.6));
      }
"""

# ---------------------------------------------------------------- CH3 el diente de león
ST3 = """
      const shot = T < 6.2 ? 0 : (T < 13.4 ? 1 : (T < 25.0 ? 2 : (T < 35.8 ? 3 : 4)));
      const lab3 = (cam) => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); V.sky(ctx, [[0, [6, 10, 22]], [1, [16, 24, 44]]], 0, H);
        ctx.strokeStyle = "rgba(140,170,230,0.06)"; ctx.lineWidth = 1; for (let x = 0; x <= W; x += 80) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); } for (let y = 0; y <= H; y += 80) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } ctx.restore(); };
      if (shot === 0) {
        // al atardecer, entre dientes de león: una ráfaga (2.9) levanta las semillas
        const cam = { x: K([[-1, 30], [6.2, -20]]), y: 0, z: K([[-1, 1.06], [6.2, 1.0]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.5, 1500, 800, 71, { h1: [246, 160, 110], g1: [255, 214, 170] });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [20, 15, 14], [4, 3, 3], { seed: 19, rim: L.hor2, rimA: 0.45 });
          for (let i = 0; i < 12; i++) { const px = 180 + i * 140 + hsh(i) * 60; if (Math.abs(px - 900) < 90) continue; const hh = 120 + 80 * hsh(i + 3); puff(px, yG(px) - hh, 28 + 8 * hsh(i + 5), { n: 70, stemL: hh, gone: (j) => hsh(j + i * 50) < P(2.9, 5.5) * 0.7, glow: 0.6 }); }
          V.grass(ctx, T, yG, -400, 2300, { n: 100, seed: 71, h: 14, col: "#0a0707" });
          V.longShadow(ctx, 900, 866, 230, 0.5, -1);
          fig(900, 866, 320, { look: 0.5 * P(3.2, 5.2), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.65, light: 1, glow: 0.2, seed: 4.2, wind: 1.6 }); });
        for (let i = 0; i < 40; i++) { const q = (T - 2.9 - hsh(i) * 1.2) / 3.0; if (q <= 0) continue; const x = 200 + hsh(i + 1) * 1400 + q * 600, y = 740 - q * 480 + Math.sin(T * 1.6 + i) * 20; flyer(x, y, 14 + 6 * hsh(i + 3), C.clamp(q * 5) * (1 - C.clamp((q - 0.9) * 4))); }
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 73 });
        V.grade(ctx, { warm: 0.55, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 });
        dip(P(5.7, 6.2));
      } else if (shot === 1) {
        // primer plano: la cabeza de semillas; el viento se lleva una (9.0) colgada de su penacho
        const cam = { x: 0, y: 0, z: K([[6.2, 1.0], [13.4, 1.12]]), fx: 960, fy: 560 };
        V.sky(ctx, [[0, [16, 14, 30]], [0.6, [90, 60, 80]], [1, [220, 140, 100]]], 0, H);
        for (let i = 0; i < 14; i++) C.glow(ctx, hsh(i) * W, 300 + hsh(i + 5) * 600, 70 + 90 * hsh(i + 9), [255, 180, 120], 0.16);
        V.camLayer(ctx, cam, 1.0, () => { puff(900, 560, 230, { n: 240, stemL: 700, stemC: "#151810", gone: (j, gx, gy) => gx > 0.95 - 0.6 * P(6.6, 10.5) + 0.25 * hsh(j), glow: 0.8 });
          const q = P(8.6, 13.4); const x = C.lerp(1090, 1300, q), y = C.lerp(470, 360, q) + Math.sin(T * 1.4) * 10; ctx.save(); ctx.translate(x, y); ctx.rotate(0.4 * (1 - q) + Math.sin(T) * 0.1); tuft(0, 0, 70, 1, { n: 30, lit: 0.6 }); ctx.restore(); C.glow(ctx, x, y, 160, [230, 230, 255], 0.2 * P(10, 11)); });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 79 });
        V.grade(ctx, { warm: 0.5, sun: [1500, 300], floorA: 0.35, cool: 0.15 });
        dip(1 - P(6.2, 6.8)); dip(P(12.9, 13.4));
      } else if (shot === 2) {
        // Edimburgo, 2018: el penacho visto de cerca; casi todo es aire (≈ 90 %, 21.9)
        const cam = { x: 0, y: 0, z: K([[13.4, 0.96], [25, 1.04]]), fx: 960, fy: 560 };
        lab3(cam);
        V.camLayer(ctx, cam, 1.0, () => { const hi = P(19.0, 22.5), b = 0.6 + 0.4 * P(18.8, 20);
          tuft(960, 550 + Math.sin(T * 0.8) * 6, 230, 1, { n: 100, hi: hi, col: C.mixc([200, 200, 196], [255, 250, 240], b), lit: 0.6 }); });
        lab("EDIMBURGO · 2018", 960, 300, PL(13.8, 14.6, 20.8, 21.5), 28);
        lab("≈ 90 % ES AIRE", 960, 300, P(21.9, 22.7), 30);
        V.grade(ctx, { warm: 0.05, floorA: 0.2, cool: 0.35 });
        dip(1 - P(13.4, 14.0)); dip(P(24.5, 25.0));
      } else if (shot === 3) {
        // el aire pasa entre los filamentos (28.4) y forma un remolino arriba (30) que la frena y la sostiene (32.6)
        const cam = { x: 0, y: 0, z: K([[25, 1.0], [35.8, 1.06]]), fx: 960, fy: 560 };
        lab3(cam);
        const bob = Math.sin(T * 0.9) * 8 * (1 - 0.6 * P(32.4, 34)), ax = 960, ay = 590 + bob - 30 * P(32.4, 34.5), R = 190;
        V.camLayer(ctx, cam, 1.0, () => { const fa = P(28.2, 29.5), ra = P(29.8, 31.6);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round";
          for (let k = 0; k < 11; k++) { const x0 = ax + (k - 5) * 46, pts = []; for (let q = 0; q <= 40; q++) { const u = q / 40, y = C.lerp(1000, ay - R * 0.5, u); let x = x0 + (x0 - ax) * 0.15 * u; if (u > 0.75) { const v = (u - 0.75) / 0.25, side = x0 < ax ? -1 : 1; x = C.lerp(x, ax + side * R * 0.55, v * ra); } pts.push([x, y]); }
            const off = (T * 0.6 + k * 0.13) % 1, m = Math.floor(off * 40); for (let j = 0; j < 40; j++) { const d = ((j - m + 40) % 40) / 40; ctx.strokeStyle = C.rgba([150, 200, 255], 0.35 * fa * (1 - d)); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(pts[j][0], pts[j][1]); ctx.lineTo(pts[j + 1][0], pts[j + 1][1]); ctx.stroke(); } }
          if (ra > 0.01) for (const side of [-1, 1]) { const cx = ax + side * R * 0.5, cy = ay - R * 0.78; for (let k = 0; k < 3; k++) { const rr = 40 + k * 18, a0 = T * 2.4 * side + k; ctx.strokeStyle = C.rgba([180, 220, 255], 0.45 * ra * (1 - k * 0.25)); ctx.lineWidth = 3 - k * 0.6; ctx.beginPath(); ctx.ellipse(cx, cy, rr, rr * 0.8, 0, a0, a0 + 4.4); ctx.stroke(); } C.glow(ctx, cx, cy, 120, [150, 200, 255], 0.2 * ra); }
          ctx.restore();
          tuft(ax, ay, R, 1, { n: 90, hi: 0.4, lit: 0.6 }); });
        lab("UN REMOLINO DE AIRE LA SOSTIENE", 960, 280, PL(30.4, 31.2, 35, 35.8), 24);
        V.grade(ctx, { warm: 0.05, floorA: 0.2, cool: 0.35 });
        dip(1 - P(25.0, 25.6)); dip(P(35.3, 35.8));
      } else {
        // caminas encorvado con todo a cuestas (36–42.5); sueltas la mochila (42.7), te enderezas y el viento te levanta las semillas alrededor
        const up = P(36, 46), cam = { x: K([[35.8, -40], [48, 30]]), y: 0, z: K([[35.8, 1.02], [48, 1.12]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.35 + 0.55 * up, 1560, C.lerp(860, 780, up), 77);
        const x = 660 + 240 * P(35.9, 42.4), drop = P(42.6, 43.3);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [20, 15, 14], [4, 3, 3], { seed: 23, rim: L.hor2, rimA: 0.45 });
          for (let i = 0; i < 10; i++) { const px = 240 + i * 160 + hsh(i + 7) * 60; if (Math.abs(px - 900) < 120) continue; const hh = 110 + 70 * hsh(i + 3); puff(px, yG(px) - hh, 26, { n: 70, stemL: hh, gone: (j) => hsh(j + i * 40) < P(43.2, 46) * 0.8, glow: 0.6 }); }
          V.grass(ctx, T, yG, -400, 2300, { n: 100, seed: 77, h: 14, col: "#0a0707" });
          const pk = (px, py, s, rot) => { ctx.save(); ctx.translate(px, py); ctx.rotate(rot || 0); ctx.fillStyle = "#080607"; ctx.beginPath(); ctx.roundRect(-40 * s, -100 * s, 80 * s, 100 * s, [30 * s, 30 * s, 12 * s, 12 * s]); ctx.fill(); ctx.beginPath(); ctx.roundRect(-30 * s, -60 * s, 60 * s, 44 * s, 8 * s); ctx.strokeStyle = C.rgba(L.hor2, 0.25); ctx.lineWidth = 2; ctx.stroke();
            ctx.beginPath(); ctx.roundRect(-40 * s, -100 * s, 80 * s, 100 * s, [30 * s, 30 * s, 12 * s, 12 * s]); ctx.strokeStyle = C.rgba(L.hor2, 0.35); ctx.stroke(); ctx.strokeStyle = "#080607"; ctx.lineWidth = 6 * s; ctx.beginPath(); ctx.arc(0, -104 * s, 14 * s, Math.PI, 0); ctx.stroke(); ctx.restore(); };
          if (drop > 0.01) pk(x - 70 - 30 * drop, Math.min(866, 866 - 330 * 0.42 + 200 * drop), 0.95, -1.3 * drop);
          V.longShadow(ctx, x, 866, 240, 0.5, -1);
          fig(x, 866, 330, { walk: T > 35.9 && T < 42.4 ? wkp(x, 660, 330) : null, hunch: 0.9 * (1 - P(43, 45)), look: 0.55 * P(44.0, 46.0), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.55 + 0.25 * up, light: 1, glow: 0.12 + 0.25 * P(43, 46), seed: 4.2 });
          if (drop < 0.01) pk(x - 40, 866 - 330 * 0.42, 0.95, -0.1); });
        for (let i = 0; i < 46; i++) { const q = (T - 43.2 - hsh(i) * 1.6) / 3.6; if (q <= 0) continue; const x = 300 + hsh(i + 1) * 1300 + q * 300, y = 800 - q * 520 + Math.sin(T * 1.6 + i) * 20; flyer(x, y, 14 + 6 * hsh(i + 3), C.clamp(q * 5) * (1 - C.clamp((q - 0.9) * 4))); }
        V.motes(ctx, T, { n: 70, alpha: 0.45, cam: cam, seed: 81 });
        V.grade(ctx, { warm: 0.35 + 0.45 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.2 * (1 - up) });
        dip(1 - P(35.8, 36.4));
      }
"""

# ---------------------------------------------------------------- CH4 el coco
ST4 = """
      const shot = T < 6.0 ? 0 : (T < 13.6 ? 1 : (T < 25.0 ? 2 : (T < 33.0 ? 3 : 4)));
      const beach = (cam, up, sd, o) => { o = o || {}; const L = outside(cam, up, 1560, C.lerp(640, 560, up), sd, { hz: 640, noTrees: true, amp: 60, h0: [130, 110, 140] });
        V.camLayer(ctx, cam, 0.6, () => { if (o.city) { ctx.fillStyle = C.rgba(C.mixc(L.hor, [40, 30, 44], 0.45), 1); for (let i = 0; i < 26; i++) { const bx = 120 + i * 17 + hsh(i) * 6, bh = 10 + 30 * hsh(i + 3) * (1 - Math.abs(i - 13) / 16); ctx.fillRect(bx, 640 - bh, 12 + 6 * hsh(i + 5), bh); } for (let i = 0; i < 26; i++) if (hsh(i + 9) > 0.45) dot(126 + i * 17, 634 - 12 * hsh(i + 3), 1.3, [255, 220, 160], 0.5); V.haze(ctx, 640, 30, L.hor, 0.35); }
          const yS = sea(640, o.shore || 790, C.mixc([40, 50, 80], [120, 110, 130], up), C.mixc([14, 20, 34], [50, 48, 66], up), C.mixc(COLD2, WARM2, up), { glintA: 0.3 + 0.4 * up, gx: L.sx, gs: 500, seed: sd });
          sand(yS, C.mixc([60, 52, 50], [120, 96, 80], up), [16, 13, 12], 0.5 + 0.3 * up); });
        return L; };
      if (shot === 0) {
        // una playa que no elegiste, al amanecer; a tus pies, un coco que ya echó brote
        const cam = { x: K([[-1, -30], [6, 20]]), y: 0, z: K([[-1, 1.0], [6, 1.06]]), fx: 960, fy: 866 };
        const L = beach(cam, 0.4 + 0.15 * P(-1, 6), 91);
        V.camLayer(ctx, cam, 1.0, () => { V.longShadow(ctx, 860, 866, 240, 0.5, -1);
          fig(860, 866, 320, { look: 0.05, coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.65, light: 1, glow: 0.18, seed: 5.3 });
          coco(1110, 858, 30, 0.3, { lit: 0.6, rim: L.hor2, rimA: 0.5 }); seedling(1104, 834, 10 + 50 * P(3.2, 5.6), 1 - P(3.8, 5.0), P(4.4, 5.8), 0.8, { w: 5, leaf: 20, hookL: 20, glow: P(3.2, 5.6), rimA: 0.4, rim: L.hor2 }); });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 83 });
        V.grade(ctx, { warm: 0.45, sun: [L.sx, L.sy], floorA: 0.5, cool: 0.2 });
        dip(P(5.5, 6.0));
      } else if (shot === 1) {
        // la palmera; el coco cae (9.8), la ola se lo lleva (11.1) y flota
        const cam = { x: K([[6, 40], [13.6, -20]]), y: 0, z: K([[6, 1.0], [13.6, 1.05]]), fx: 960, fy: 866 };
        const L = beach(cam, 0.5, 93);
        V.camLayer(ctx, cam, 1.0, () => { const ph = 520;
          const [ptx, pty] = palm2(1240, 870, ph, -0.32, { rim: L.hor2, rimA: 0.4 });
          const f = P(9.7, 10.5), r = P(11.0, 12.9), cx0 = ptx + 6, cy0 = pty + 30;
          let cx, cy, rot = 0, s = 30; if (f < 0.01) { cx = cx0; cy = cy0; } else if (r < 0.01) { cx = C.lerp(cx0, cx0 - 60, f); cy = cy0 + (860 - cy0) * f * f; rot = f * 2; } else { cx = C.lerp(cx0 - 60, 700, r); cy = C.lerp(860, 790, r) + Math.sin(T * 2) * 3 * r; rot = 2 + r * 3; s = C.lerp(30, 22, r); }
          coco(cx, cy, s, rot, { lit: 0.6, rim: L.hor2, rimA: 0.5 });
          if (f < 0.01) { coco(cx0 + 26, cy0 + 10, 26, 1, { lit: 0.4 }); coco(cx0 - 20, cy0 + 14, 26, 2, { lit: 0.4 }); } });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 87 });
        V.grade(ctx, { warm: 0.5, sun: [L.sx, L.sy], floorA: 0.5, cool: 0.2 });
        dip(1 - P(6.0, 6.6)); dip(P(13.1, 13.6));
      } else if (shot === 2) {
        // mar abierto: el coco a la deriva; la cáscara lo protege (13.9); pasan los días (17, más de tres meses); lo lleva la corriente (22.9)
        const cyc = T < 17 ? 0 : (T - 17) * 0.9, day = 0.5 + 0.5 * Math.cos(cyc * 6.283 / 1.6), cam = { x: 0, y: 0, z: K([[13.6, 1.0], [25, 1.06]]), fx: 960, fy: 700 };
        const HZ = 560;
        V.sky(ctx, [[0, C.mixc([4, 6, 16], [40, 60, 110], day)], [0.7, C.mixc([14, 20, 40], [150, 140, 160], day)], [1, C.mixc([30, 36, 60], [255, 200, 150], day)]], 0, HZ);
        D.stars(ctx, T, 1 - day, 93, 200, 480, 0.002);
        const san = (cyc * 6.283 / 1.6) % 6.283, sx = 960 + Math.sin(san) * 700, sy = HZ - Math.cos(san) * 290; if (Math.cos(san) > -0.1) V.sun(ctx, sx, sy, 24, C.clamp(Math.cos(san) * 2));
        V.camLayer(ctx, cam, 1.0, () => { const g = ctx.createLinearGradient(0, HZ, 0, H); g.addColorStop(0, C.rgba(C.mixc([20, 28, 50], [110, 120, 150], day), 1)); g.addColorStop(1, C.rgba(C.mixc([4, 8, 16], [24, 34, 56], day), 1)); ctx.fillStyle = g; ctx.fillRect(-400, HZ, W + 800, H);
          M.glints(ctx, T, HZ + 2, 900, C.mixc(COLD2, WARM2, day), 0.5, 95, 200, sx, 500);
          const cur = P(22.6, 24.0); if (cur > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let k = 0; k < 7; k++) { const yy = 640 + k * 34, off = (T * 120 + k * 90) % 400; ctx.strokeStyle = C.rgba([150, 200, 255], 0.2 * cur); ctx.lineWidth = 2; ctx.setLineDash([60, 40]); ctx.lineDashOffset = -off; ctx.beginPath(); for (let x = -100; x <= W + 100; x += 30) { const y2 = yy + 8 * Math.sin(x * 0.006 + k); x === -100 ? ctx.moveTo(x, y2) : ctx.lineTo(x, y2); } ctx.stroke(); } ctx.restore(); }
          const cx = 960 + 80 * P(22.6, 25) + Math.sin(T * 0.6) * 10, cy = 720 + Math.sin(T * 1.2) * 10;
          coco(cx, cy, 110, Math.sin(T * 0.8) * 0.12, { lit: 0.2 + 0.35 * day, rim: C.mixc(COLD2, WARM2, day), rimA: 0.35 + 0.4 * PL(13.8, 14.6, 16.5, 17.5) });
          ctx.save(); const wg = ctx.createLinearGradient(0, cy + 10, 0, cy + 120); wg.addColorStop(0, C.rgba(C.mixc([20, 30, 60], [70, 90, 130], day), 0.85)); wg.addColorStop(1, C.rgba([6, 10, 18], 0.95)); ctx.fillStyle = wg; ctx.beginPath(); ctx.moveTo(-100, H + 100); for (let x = -100; x <= W + 100; x += 10) ctx.lineTo(x, cy + 24 + 10 * Math.sin(x * 0.012 + T * 1.5) + 5 * Math.sin(x * 0.03 - T * 2)); ctx.lineTo(W + 100, H + 100); ctx.closePath(); ctx.fill();
          ctx.strokeStyle = C.rgba([230, 240, 255], 0.35); ctx.lineWidth = 2; ctx.beginPath(); for (let x = cx - 180; x <= cx + 180; x += 10) { const y2 = cy + 24 + 10 * Math.sin(x * 0.012 + T * 1.5) + 5 * Math.sin(x * 0.03 - T * 2); x === cx - 180 ? ctx.moveTo(x, y2) : ctx.lineTo(x, y2); } ctx.stroke(); ctx.restore(); });
        lab("MÁS DE 3 MESES A LA DERIVA", 960, 330, PL(17.2, 18.0, 22.0, 22.8), 28);
        V.grade(ctx, { warm: 0.3 * day, sun: [sx, sy], floorA: 0.35, cool: 0.3 * (1 - day) });
        dip(1 - P(13.6, 14.2)); dip(P(24.5, 25.0));
      } else if (shot === 3) {
        // una ola lo deja en una playa que no conoce (25.9–28.3); ahí mismo, empieza a brotar (31)
        const cam = { x: 0, y: 0, z: K([[25, 1.0], [33, 1.16]]), fx: 960, fy: 840 };
        const L = beach(cam, 0.6, 97, { shore: 740 });
        V.camLayer(ctx, cam, 1.0, () => { for (const [rx, rw, rh] of [[180, 160, 60], [330, 90, 34], [1640, 200, 70], [1780, 110, 40]]) D.rock(ctx, rx, 884, rw, rh, "#0b0807", rx);
          const w = P(25.9, 28.3), cx = C.lerp(900, 960, w), cy = C.lerp(745, 842, w) - Math.sin(w * Math.PI) * 20;
          const wa = PL(25.8, 26.8, 27.8, 28.8); if (wa > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = `rgba(235,240,255,${0.7 * wa})`; ctx.lineWidth = 4; ctx.beginPath(); for (let x = -100; x <= W + 100; x += 12) { const y2 = C.lerp(760, 862, w) + 10 * Math.sin(x * 0.01 + T); x === -100 ? ctx.moveTo(x, y2) : ctx.lineTo(x, y2); } ctx.stroke(); ctx.restore(); }
          palm2(1600, 880, 360, -0.25, { rim: L.hor2, rimA: 0.35, nuts: 3 });
          coco(cx, cy, 44, 0.3 + (1 - w) * 2, { lit: 0.6, rim: L.hor2, rimA: 0.5 });
          const g = P(30.6, 33); seedling(cx - 6, cy - 34, 6 + 120 * g, 1 - P(31.2, 32.4), P(31.6, 33), 0.3 + 0.7 * P(31, 33), { w: 7, leaf: 34, hookL: 36, glow: 0.6 * g, rimA: 0.5, rim: L.hor2 }); });
        V.motes(ctx, T, { n: 60, alpha: 0.4, cam: cam, seed: 99 });
        V.grade(ctx, { warm: 0.55, sun: [L.sx, L.sy], floorA: 0.5, cool: 0.15 });
        dip(1 - P(25.0, 25.6)); dip(P(32.5, 33.0));
      } else {
        // caminas en una orilla que no planeaste (a lo lejos, una ciudad); te detienes junto al coco; crece la palmera (43.9)
        const up = P(33, 46), cam = { x: K([[33, -40], [48, 30]]), y: 0, z: K([[33, 1.0], [48, 1.08]]), fx: 960, fy: 866 };
        const L = beach(cam, 0.55 + 0.4 * up, 101, { city: true });
        const x = 600 + 230 * P(33.2, 40.5);
        V.camLayer(ctx, cam, 1.0, () => { const g = P(41.4, 46.5), ph = C.lerp(70, 380, g);
          if (g < 0.02) { coco(1110, 858, 30, 0.3, { lit: 0.7, rim: L.hor2, rimA: 0.5 }); seedling(1104, 834, 70, 0, 1, 1, { w: 5, leaf: 22, glow: 0.5, rimA: 0.4, rim: L.hor2 }); }
          else { coco(1110, 862, 30, 0.3, { lit: 0.6 }); const [gtx, gty] = palm2(1110, 860, ph, -0.12, { rim: L.hor2, rimA: 0.4 }); C.glow(ctx, gtx, gty, 160, WARM, 0.25 * g); }
          V.longShadow(ctx, x, 866, 240, 0.5, -1);
          fig(x, 866, 320, { walk: T > 33.2 && T < 40.5 ? wkp(x, 600, 320) : null, look: 0.35 * P(42, 45), hunch: 0.25 * (1 - P(40, 42)), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.6 + 0.2 * up, light: 1, glow: 0.15 + 0.25 * up, seed: 5.3 }); });
        V.motes(ctx, T, { n: 80, alpha: 0.45, cam: cam, seed: 103 });
        V.grade(ctx, { warm: 0.45 + 0.35 * up, sun: [L.sx, L.sy], floorA: 0.5, cool: 0.15 * (1 - up) });
        dip(1 - P(33.0, 33.6));
      }
"""

# ---------------------------------------------------------------- CH5 la secuoya
ST5 = """
      const shot = T < 5.6 ? 0 : (T < 12.7 ? 1 : (T < 25.2 ? 2 : (T < 29.4 ? 3 : 4)));
      const nightBg = (warm) => { V.sky(ctx, [[0, [6, 8, 18]], [0.6, C.mixc([20, 24, 40], [70, 50, 60], warm)], [1, C.mixc([40, 40, 60], [180, 120, 90], warm)]], 0, H);
        for (let i = 0; i < 16; i++) C.glow(ctx, hsh(i + 40) * W, 250 + hsh(i + 45) * 600, 60 + 80 * hsh(i + 49), [255, 190, 130], 0.08 + 0.1 * warm); };
      if (shot === 0) {
        // en la punta de tu dedo, una semilla diminuta; detrás, el árbol que nadie ve todavía
        const cam = { x: 0, y: 0, z: K([[-1, 1.0], [5.6, 1.08]]), fx: 960, fy: 640 };
        nightBg(0.3);
        V.camLayer(ctx, cam, 1.0, () => { ghostTree(900, 760, 440, 0.55 * P(1.0, 2.5), P(1.0, 5.0), { wr: 0.4 });
          const [tx, ty] = hand(1040, 660, 1.1, { rimA: 0.45, rim: [255, 206, 150] }); seed(4, tx, ty - 8, 13, 0.1, { lit: 0.9, glow: 0.8 }); });
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 111 });
        V.grade(ctx, { warm: 0.2, floorA: 0.3, cool: 0.3 });
        dip(P(5.1, 5.6));
      } else if (shot === 1) {
        // la secuoya gigante; tú en su base; más de 90 metros (10.1)
        const cam = { x: K([[5.6, 0], [12.7, 0]]), y: K([[5.6, 0], [9.6, 0], [12.7, -120]]), z: K([[5.6, 1.0], [12.7, 1.06]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.55, 1620, 800, 113, { noTrees: true });
        V.camLayer(ctx, cam, 0.5, () => { for (let i = 0; i < 6; i++) { const px = 200 + i * 320 + hsh(i) * 80; if (Math.abs(px - 1040) < 260) continue; sequoia(px, 880, 90 + 40 * hsh(i + 1), 1400, { lit: 0.25 }); } V.haze(ctx, 700, 300, L.hor, 0.35); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(870, [18, 14, 12], [4, 3, 3], { seed: 27, rim: L.hor2, rimA: 0.4 });
          sequoia(1060, 876, 360, 1600, { lit: 0.55, rim: L.hor2, rimA: 0.45 });
          for (let i = 0; i < 6; i++) B.fern(ctx, 380 + i * 250, 874, 60 + 30 * hsh(i), 1, [40, 60, 40], 0.7, i % 2 ? 1 : -1);
          V.longShadow(ctx, 700, 870, 200, 0.5, -1);
          fig(700, 870, 240, { look: 0.8, coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.6, light: 1, glow: 0.15, seed: 6.1 });
          const ar = P(10.0, 11.2); if (ar > 0.01) { const y0 = 860, y1 = C.lerp(860, 330, ar); glowLine([[1290, y0], [1290, y1]], 1.6, WARM2, 0.6, 1); if (ar > 0.9) glowLine([[1276, 346], [1290, 330], [1304, 346]], 1.6, WARM2, 0.6, 1); } });
        lab("MÁS DE 90 METROS", 1290, 310 + 120 * (1 - P(9.6, 12.7)) * 0, P(10.8, 11.6), 26);
        V.motes(ctx, T, { n: 70, alpha: 0.4, cam: cam, seed: 117 });
        V.grade(ctx, { warm: 0.4, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.2 });
        dip(1 - P(5.6, 6.2)); dip(P(12.2, 12.7));
      } else if (shot === 2) {
        // y su semilla es diminuta: en la punta de tu dedo; unas cien mil en medio kilo (15.2); el viento se lleva una (23.2)
        const cam = { x: 0, y: 0, z: K([[12.7, 1.0], [25.2, 1.1]]), fx: 960, fy: 640 };
        nightBg(0.6);
        V.camLayer(ctx, cam, 1.0, () => { const [tx, ty] = hand(1040, 660, 1.1, { rimA: 0.45, rim: [255, 206, 150] });
          const bl = P(23.2, 25.2); seed(4, C.lerp(tx, tx + 420, bl), C.lerp(ty - 8, ty - 280, bl) + Math.sin(bl * 8) * 20 * bl, 12, 0.2 + bl * 4, { lit: 0.9, glow: 0.7 });
          const rn = PL(15.0, 16.0, 18.6, 19.6); if (rn > 0.01) for (let i = 0; i < 140; i++) { const q = ((T * 0.18 + hsh(i)) % 1), x = 360 + hsh(i + 2) * 1200 + Math.sin(T * 0.8 + i) * 20, y = 380 + q * 520; seed(4, x, y, 5 + 3 * hsh(i + 4), hsh(i) * 6 + T, { lit: 0.7 }); ctx.globalAlpha = 1; } });
        lab("≈ 100 000 SEMILLAS EN MEDIO KILO", 960, 330, PL(15.3, 16.1, 20.0, 20.8), 26);
        V.motes(ctx, T, { n: 50, alpha: 0.35, cam: cam, seed: 119 });
        V.grade(ctx, { warm: 0.35, floorA: 0.3, cool: 0.2 });
        dip(1 - P(12.7, 13.3)); dip(P(24.7, 25.2));
      } else if (shot === 3) {
        // adentro ya trae todo: un árbol de luz dentro de la hojuela
        const cam = { x: 0, y: 0, z: K([[25.2, 1.0], [29.4, 1.08]]), fx: 960, fy: 600 };
        nightBg(0.5);
        V.camLayer(ctx, cam, 1.0, () => { seed(4, 960, 600, 360, 0.0, { lit: 0.45, glow: 0.35 }); C.glow(ctx, 960, 600, 260, WARM, 0.3 * P(25.5, 27));
          ghostTree(960, 780, 360, P(25.4, 26.2), P(25.6, 28.4), { wr: 0.3, col: [255, 230, 180] }); });
        V.grade(ctx, { warm: 0.4, floorA: 0.2, cool: 0.15 });
        dip(1 - P(25.2, 25.8)); dip(P(28.9, 29.4));
      } else {
        // tú, al amanecer, te miras pequeño; detrás, el árbol de luz que llevas dentro (35.6)
        const up = P(29.4, 40), cam = { x: K([[29.4, -30], [42, 30]]), y: 0, z: K([[29.4, 1.0], [42, 1.08]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.4 + 0.5 * up, 1560, C.lerp(860, 790, up), 121);
        V.camLayer(ctx, cam, 0.55, () => { for (let i = 0; i < 7; i++) { const px = 100 + i * 300 + hsh(i + 3) * 60; if (Math.abs(px - 960) < 340) continue; sequoia(px, 880, 60 + 30 * hsh(i + 1), 1500, { lit: 0.2 }); } V.haze(ctx, 820, 200, L.hor, 0.35); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 12], [4, 3, 3], { seed: 29, rim: L.hor2, rimA: 0.45 });
          V.grass(ctx, T, yG, -400, 2300, { n: 110, seed: 121, h: 14, col: "#0a0707", skip: (x) => Math.abs(x - 960) < 50 });
          ghostTree(960, 866, 540, 0.75 * P(35.6, 36.6), P(35.6, 39.2), { wr: 0.5 });
          V.longShadow(ctx, 960, 866, 240, 0.5, -1);
          fig(960, 866, 300, { look: -0.3 * PL(29.6, 30.6, 35, 36) + 0.45 * P(36.5, 38.5), hunch: 0.35 * PL(29.6, 30.6, 35.2, 36.5), coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.6 + 0.25 * up, light: 1, glow: 0.15 + 0.35 * P(36, 39), seed: 6.1 });
          const gl = P(37.8, 39) * (0.8 + 0.2 * Math.sin(T * 2)); C.glow(ctx, 958, 866 - 300 * 0.7, 110, WARM, 0.5 * gl); seed(4, 958, 866 - 300 * 0.7, 12, 0.2, { lit: 0.9, glow: gl }); });
        V.motes(ctx, T, { n: 80, alpha: 0.45, cam: cam, seed: 123 });
        V.grade(ctx, { warm: 0.35 + 0.45 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 * (1 - up) });
        dip(1 - P(29.4, 30.0));
      }
"""

# ---------------------------------------------------------------- CH6 cierre: las cinco semillas se vuelven lo que eran; tú eres la semilla que ya empezó
ST6 = """
      const EX = [600, 780, 960, 1140, 1320], EY = [480, 430, 410, 430, 480], TK = [4.4, 7.3, 10.7, 14.4, 17.7];
      const shot = T < 21.0 ? 0 : (T < 29.5 ? 1 : 2);
      if (shot === 0) {
        const up = P(-1, 21), cam = { x: K([[-1, -30], [21, 30]]), y: 0, z: K([[-1, 1.06], [21, 1.0]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.45 + 0.4 * up, 1540, C.lerp(830, 770, up), 131);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [18, 14, 15], [3, 3, 4], { seed: 31, rim: L.hor2, rimA: 0.5 });
          V.grass(ctx, T, yG, -400, 2300, { n: 140, seed: 131, h: 16, col: "#0a0808", skip: (x) => Math.abs(x - 960) < 50 });
          V.longShadow(ctx, 960, 866, 240, 0.5, -1);
          fig(960, 866, 320, { look: 0.55, coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.75, light: 1, glow: 0.25, seed: 1.3 });
          for (let k = 0; k < 5; k++) { const op = P(TK[k], TK[k] + 1.0), y = EY[k] + Math.sin(T * 1.1 + k) * 6;
            seed(k, EX[k], y, [30, 26, 46, 30, 22][k], k === 2 ? 0 : Math.sin(T * 0.8 + k) * 0.2, { lit: 0.8, glow: 0.7 * (1 - op) + 0.2 });
            if (op > 0.01) { grownIcon(k, EX[k], y - 40, 46, op, P(TK[k] + 0.1, TK[k] + 1.6)); C.glow(ctx, EX[k], y - 40, 80, WARM, 0.25 * op); } } });
        V.motes(ctx, T, { n: 80, alpha: 0.5, cam: cam, seed: 133 });
        V.grade(ctx, { warm: 0.5 + 0.3 * up, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.15 });
        dip(P(20.5, 21.0));
      } else if (shot === 1) {
        // el amanecer sobre todo lo que creció: la palmera, los brotes, las semillas al viento, las secuoyas; caminas (25.8)
        const up = P(21, 29.5), cam = { x: K([[21, -60], [29.5, 20]]), y: 0, z: K([[21, 1.0], [29.5, 1.08]]), fx: 960, fy: 866 };
        const L = outside(cam, 0.7 + 0.25 * up, 1560, 760, 137, { noTrees: true });
        V.camLayer(ctx, cam, 0.5, () => { for (let i = 0; i < 4; i++) sequoia(120 + i * 150, 870, 50 + 20 * hsh(i), 1500, { lit: 0.25 }); V.haze(ctx, 820, 160, L.hor, 0.35); });
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [22, 16, 14], [4, 3, 3], { seed: 33, rim: L.hor2, rimA: 0.5 });
          palm2(1460, 870, 380, -0.22, { rim: L.hor2, rimA: 0.35, nuts: 3 });
          for (let i = 0; i < 10; i++) { const sx = 420 + i * 110 + hsh(i) * 30; if (Math.abs(sx - 880) < 60) continue; seedling(sx, yG(sx) + 2, 30 + 30 * hsh(i + 2), 0, 1, 1, { w: 4, leaf: 14, glow: 0.4, rimA: 0.4, rim: L.hor2 }); }
          V.grass(ctx, T, yG, -300, 2300, { n: 110, seed: 137, h: 14, col: "#0a0707" });
          const x = 820 + 120 * P(25.6, 29.5);
          V.longShadow(ctx, x, 866, 240, 0.5, -1);
          fig(x, 866, 320, { walk: T > 25.6 && T < 29.5 ? wkp(x, 820, 320) : null, look: 0.3, coat: "jacket", build: 1.04, fill: "#040305", rim: L.hor2, rimA: 0.75, light: 1, glow: 0.3, seed: 1.3 }); });
        for (let i = 0; i < 24; i++) { const q = ((T * 0.06 + hsh(i)) % 1), x = -100 + q * 2100, y = 420 + hsh(i + 3) * 300 + Math.sin(T + i) * 20; flyer(x, y, 14, 0.8); }
        V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 139 });
        V.grade(ctx, { warm: 0.75, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.1 });
        dip(1 - P(21.0, 21.6)); dip(P(29.0, 29.5));
      } else {
        // tú, con la semilla encendida adentro; a tus pies brota una luz: la semilla que ya empezó
        const cam = { x: 0, y: 0, z: K([[29.5, 1.16], [40, 1.28]]), fx: 960, fy: 866 };
        const L = outside(cam, 1, 1560, 740, 141);
        V.camLayer(ctx, cam, 1.0, () => { const yG = field(866, [22, 16, 14], [4, 3, 3], { seed: 35, rim: L.hor2, rimA: 0.55 });
          V.grass(ctx, T, yG, -300, 2300, { n: 110, seed: 141, h: 14, col: "#0a0707", skip: (x) => Math.abs(x - 960) < 50 });
          V.longShadow(ctx, 960, 866, 240, 0.5, -1);
          fig(960, 866, 320, { look: 0.25, coat: "jacket", build: 1.04, fill: "#040305", rim: [255, 236, 200], rimA: 0.95, light: 1, glow: 0.55 + 0.2 * P(32.5, 34), seed: 1.3 });
          const gl = 0.6 + 0.4 * P(32.4, 33.6); C.glow(ctx, 958, 866 - 320 * 0.7, 140, WARM, 0.55 * gl); seed(1, 958, 866 - 320 * 0.7, 16, 0.2, { lit: 0.95, glow: gl });
          const g = P(32.5, 35.5); seedling(1120, 866, 8 + 90 * g, 1 - P(33.2, 34.4), P(33.8, 35.2), P(33.6, 35.4), { w: 6, leaf: 24, hookL: 30, glow: 0.8 * g, rimA: 0.5, rim: [255, 236, 200] }); });
        V.motes(ctx, T, { n: 90, alpha: 0.55, cam: cam, seed: 143 });
        V.grade(ctx, { warm: 0.8, sun: [L.sx, L.sy], floorA: 0.55, cool: 0.1 });
        dip(1 - P(29.5, 30.1));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Lo que las semillas<br>te enseñan", 19.0, None, "font-size:96px", "kick", "QUIET MIND")],
    1: [("I · La semilla que esperó dos mil años", 0.3, 4.4, "font-size:70px", None, None),
        ("No está muerta. Le falta tierra,<br>agua, y que tú decidas plantarla.", 34.5, None, "font-size:70px; color:#fff0d8", None, None)],
    2: [("II · Lo que crece en lo oscuro", 0.3, 4.6, "font-size:78px", None, None),
        ("Eso no es estar perdido. Es la parte<br>del crecimiento que pasa bajo tierra.", 40.8, None, "font-size:68px; color:#fff0d8", None, None)],
    3: [("III · El diente de león", 0.3, 5.2, "font-size:80px", None, None),
        ("Deja espacio.<br>Por ahí entra lo que te levanta.", 42.7, None, "font-size:78px; color:#fff0d8", None, None)],
    4: [("IV · El coco", 0.3, 5.4, "font-size:80px", None, None),
        ("No esperes a volver a tu orilla.<br>Empieza a crecer donde estás.", 41.4, None, "font-size:76px; color:#fff0d8", None, None)],
    5: [("V · La secuoya", 0.3, 5.2, "font-size:80px", None, None),
        ("No te midas por tu tamaño de hoy.<br>Mídete por lo que llevas dentro.", 35.6, None, "font-size:74px; color:#fff0d8", None, None)],
    6: [("No eres lo que todavía no ha crecido.", 29.7, 32.3, "font-size:80px; color:#fff1de", None, None),
        ("Eres la semilla que ya empezó.", 32.4, None, "font-size:92px; color:#fff1de", "kick", "QUIET MIND")],
}
END_T = 36.9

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
