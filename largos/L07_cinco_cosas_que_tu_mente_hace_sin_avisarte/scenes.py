# L07 · "5 cosas que tu mente hace sin avisarte" · plantilla P6 (lo que dice la ciencia) · estética v2, 30 fps
# Mundo: líneas de luz sobre siluetas, el "mapa" de lo que pasa por dentro. Personaje siempre dentro de x 460–1460.
import json as _json
_T = _json.load(open('/home/claude/vL07/timing.json'))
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
      // ---- mapa de luz (ayudantes de este largo)
      const headAt = (x, y, h, hun) => [x + h * (0.012 + 0.03 * (hun || 0)), y - h * (0.915 - 0.03 * (hun || 0))];
      const curve = (x0, y0, x1, y1, bend, n) => { const pts = [], mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - bend; n = n || 40;
        for (let i = 0; i <= n; i++) { const q = i / n, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; pts.push([a * x0 + b * mx + c * x1, a * y0 + b * my + c * y1]); } return pts; };
      const glowLine = (pts, w, col, a, upto) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round";
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); };
      const along = (pts, q) => { const f = C.clamp(q) * (pts.length - 1), i = Math.min(pts.length - 2, Math.floor(f)), k = f - i; return [C.lerp(pts[i][0], pts[i + 1][0], k), C.lerp(pts[i][1], pts[i + 1][1], k)]; };
      const node = (x, y, r, col, a) => { if (a <= 0.01) return; C.glow(ctx, x, y, r * 6, col, 0.45 * a); C.glow(ctx, x, y, r * 2.2, col, 0.7 * a);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(C.mixc(col, [255, 250, 240], 0.7), 0.95 * a); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); ctx.restore(); };
      const ring = (x, y, rx, ry, col, a, lw) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter";
        for (const [w, k] of [[(lw || 2) * 5, 0.1], [(lw || 2) * 2, 0.3], [lw || 2, 0.9]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = w; ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0, 0, 6.283); ctx.stroke(); }
        ctx.restore(); };
      const mind = (hx, hy, R, a, col, seed) => { if (a <= 0.01) return; R *= 1.4; a = Math.min(1, a * 1.15); const r = C.rng(seed || 7), N = 20, Pp = [];
        for (let i = 0; i < N; i++) { const an = r() * 6.283, d = (0.25 + 0.75 * Math.sqrt(r())) * R; Pp.push([hx + Math.cos(an) * d + Math.sin(T * 0.5 + i) * R * 0.05, hy + Math.sin(an) * d * 0.92 + Math.cos(T * 0.4 + i) * R * 0.05]); }
        C.glow(ctx, hx, hy, R * 1.9, col, 0.16 * a);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineWidth = 1.7;
        for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) { const d = Math.hypot(Pp[i][0] - Pp[j][0], Pp[i][1] - Pp[j][1]); if (d > R * 0.85) continue;
          const fl = 0.45 + 0.55 * Math.sin(T * (1.1 + ((i * 7 + j) % 5) * 0.27) + i + j * 0.7); ctx.strokeStyle = C.rgba(col, a * 0.55 * fl * (1 - d / (R * 0.85))); ctx.beginPath(); ctx.moveTo(Pp[i][0], Pp[i][1]); ctx.lineTo(Pp[j][0], Pp[j][1]); ctx.stroke(); }
        Pp.forEach((p, i) => { const fl = 0.5 + 0.5 * Math.sin(T * 2.1 + i * 1.7); ctx.fillStyle = C.rgba(C.mixc(col, [255, 255, 255], 0.4), a * (0.45 + 0.55 * fl)); ctx.beginPath(); ctx.arc(p[0], p[1], 1.5 + fl * 1.5, 0, 6.283); ctx.fill(); });
        ctx.restore(); };
      const label = (txt, x, y, size, col, a, garamond) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: colina de noche sobre la ciudad, la mente como mapa de luz
ST0 = """
      const dawn = P(14.0, 30.0) * 0.45;
      const cam = { x: K([[-1, -30], [18, 10], [31, 30]]) + Math.sin(T * 0.31) * 3, y: K([[-1, -6], [31, -14]]), z: K([[-1, 1.0], [13, 1.12], [18.5, 1.12], [24.5, 0.98], [31, 1.03]]), fx: 960, fy: 864 };
      const top = C.mixc([3, 5, 14], [8, 10, 26], dawn), mid = C.mixc([12, 16, 36], [34, 30, 62], dawn), hor = C.mixc([34, 40, 72], [120, 84, 104], dawn), hor2 = C.mixc([60, 62, 98], [214, 140, 116], dawn);
      V.sky(ctx, [[0, top], [0.55, mid], [0.8, hor], [1, hor2]], 0, 880);
      D.stars(ctx, T, 0.9 - dawn, 13, 240, 620, T * 0.003);
      const [sx, sy] = V.proj(cam, 0.05, 1500, 900);
      C.glow(ctx, sx, sy, 900, [255, 150, 110], 0.35 * dawn);
      V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: 840, amp: 140, freq: 0.0018, seed: 21, col: C.mixc(hor, [26, 28, 50], 0.5), colB: C.mixc(hor, [16, 18, 34], 0.7), rim: hor2, rimA: 0.25, sunX: sx });
        V.haze(ctx, 836, 90, hor, 0.4); });
      // la ciudad dormida en el valle: ventanas y pequeñas mentes encendidas (15.8–17.3: "la mente de casi todos")
      V.camLayer(ctx, cam, 0.35, () => { const r = C.rng(5), base = 866;
        ctx.fillStyle = C.rgba(C.mixc(hor, [8, 9, 18], 0.82), 1);
        for (let x = -300; x < W + 300;) { const w = 30 + r() * 60, h = 30 + r() * r() * 150; ctx.fillRect(x, base - h, w - 4, h + 10); x += w; }
        const all = P(15.6, 17.4) * (1 - 0.5 * P(24, 28)); ctx.save(); ctx.globalCompositeOperation = "lighter"; const r2 = C.rng(9);
        for (let i = 0; i < 170; i++) { const x = r2() * (W + 600) - 300, y = base - 8 - r2() * r2() * 140, on = r2() < 0.45, ph = r2() * 6.28;
          if (on) { ctx.fillStyle = C.rgba([255, 196, 130], 0.55 + 0.2 * Math.sin(T * 0.7 + ph)); ctx.fillRect(x, y, 4, 5); }
          if (all > 0.01 && r2() < 0.5) { const k = all * (0.5 + 0.5 * Math.sin(T * 2.3 + ph)); C.glow(ctx, x + 2, y - 10, 16, [150, 200, 255], 0.5 * k); } }
        ctx.restore(); V.haze(ctx, 870, 40, hor, 0.35); });
      // colina en primer plano y tú
      const fx = 960, fy = 862, fh = 330, hun = 0.5 * (1 - P(13.4, 15.2)) + 0.35 * PL(5.4, 6.4, 9.6, 10.6), lk = 0.55 * P(24.8, 26.4);
      const [hx, hy] = headAt(fx, fy, fh, hun);
      V.camLayer(ctx, cam, 1.0, () => {
        const yG = V.ground(ctx, { y: 866, amp: 7, seed: 4, col: [8, 9, 14], colB: [1, 1, 3], rim: hor2, rimA: 0.35, sunX: sx });
        V.grass(ctx, T, yG, -300, 2200, { n: 150, seed: 12, h: 15, col: "#040408", skip: (x) => Math.abs(x - fx) < 60 });
        V.figure(ctx, fx, fy, fh, { t: T, hunch: hun, look: lk, pockets: 1 - P(24.6, 26.0), hair: "short", coat: "jacket", build: 1.08, fill: "#030306",
          rim: C.mixc([130, 150, 210], [255, 190, 150], dawn * 1.6), rimA: 0.75, light: 1, glow: 0.25, seed: 2.1 });
        // la mente: una red de luz que respira
        const calm = P(13.6, 16.0);
        mind(hx, hy, 46, 0.55 + 0.35 * calm, C.mixc([140, 180, 255], [255, 214, 170], calm * 0.7), 11);
        // 5.4–9.6: un comentario que dolió (un hilo rojo intenso) contra diez que alegraron (diez puntitos tenues)
        const hurt = PL(5.3, 6.2, 12.6, 14.2), tenA = PL(8.2, 9.0, 12.6, 14.2);
        const thr = curve(hx, hy, 520, 690, -60, 40); glowLine(thr, 3.2, [255, 92, 70], 0.95 * hurt, P(5.3, 6.4));
        if (hurt > 0.01) node(520, 690, 6, [255, 80, 60], hurt * (0.8 + 0.2 * Math.sin(T * 6)));
        for (let i = 0; i < 10; i++) { const an = -0.9 + i * 0.2, x = hx + Math.cos(an) * (250 + (i % 3) * 30), y = hy + Math.sin(an) * 170 - 40; node(x, y, 2.4, [255, 214, 150], 0.35 * tenA * (0.6 + 0.4 * Math.sin(T * 1.3 + i))); }
        // 10.2–12.8: un reloj de luz alrededor de la cabeza que corre demasiado rápido
        const clk = PL(10.1, 10.8, 12.9, 13.8);
        if (clk > 0.01) { ring(hx, hy, 76, 76, [255, 210, 160], 0.6 * clk, 1.6); const an = -1.57 + T * 4.2; glowLine([[hx, hy], [hx + Math.cos(an) * 64, hy + Math.sin(an) * 64]], 2, [255, 220, 170], 0.8 * clk);
          for (let k = 0; k < 12; k++) { const a2 = k / 12 * 6.283; node(hx + Math.cos(a2) * 76, hy + Math.sin(a2) * 76, 1.4, [255, 220, 170], 0.6 * clk); } }
      });
      // 18.4–24: el mapa se extiende: hilos de luz de mente en mente (décadas de estudio)
      const net = PL(18.4, 20.4, 25.0, 27.0);
      if (net > 0.01) V.camLayer(ctx, cam, 0.6, () => { const r = C.rng(31), pts = [];
        for (let i = 0; i < 18; i++) pts.push([r() * 1900 + 10, 360 + r() * 300]);
        for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) { const d = Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]); if (d > 330) continue;
          const q = C.clamp((T - 18.4 - (i + j) * 0.08) / 1.2); glowLine([pts[i], pts[j]], 1.1, [150, 196, 255], 0.35 * net * (1 - d / 330), q); }
        pts.forEach((p, i) => node(p[0], p[1], 2.2, [170, 210, 255], net * C.clamp((T - 18.4 - i * 0.15) / 0.6))); });
      // 25.3: cinco luces salen de tu cabeza y se acomodan en arco: las cinco cosas
      const COLS = [[255, 96, 80], [255, 206, 120], [255, 160, 90], [130, 190, 255], [170, 255, 200]];
      V.camLayer(ctx, cam, 1.0, () => { for (let i = 0; i < 5; i++) { const q = C.eout(C.clamp((T - 25.4 - i * 0.42) / 1.6)); if (q <= 0) continue;
        const tx = 960 + (i - 2) * 150, ty = 450 + Math.abs(i - 2) * 26, x = C.lerp(hx, tx, q), y = C.lerp(hy, ty, q) - Math.sin(q * 3.14) * 60;
        glowLine(curve(hx, hy, x, y, 40, 20), 1.2, COLS[i], 0.35 * q * (1 - P(29, 31)));
        node(x, y, 6 + Math.sin(T * 2 + i) * 0.8, COLS[i], q); } });
      V.motes(ctx, T, { n: 70, alpha: 0.35, cam: cam, seed: 17, col: [190, 210, 255] });
      V.grade(ctx, { warm: 0.4 * dawn, sun: [sx, sy], floorA: 0.6, cool: 0.3 });
"""

# ---------------------------------------------------------------- CH1 lo malo pesa más: una balanza de luz sobre el lago
ST1 = """
      const cam = { x: K([[-1, 30], [24, -20], [49, 10]]) + Math.sin(T * 0.27) * 3, y: K([[-1, -4], [49, -8]]), z: K([[-1, 1.02], [14, 1.08], [29, 1.0], [36, 1.1], [49, 1.04]]), fx: 960, fy: 864 };
      const hor = [40, 44, 82], hor2 = [92, 82, 120];
      V.sky(ctx, [[0, [3, 4, 12]], [0.6, [12, 14, 32]], [0.85, hor], [1, hor2]], 0, 880);
      D.stars(ctx, T, 0.8, 23, 200, 600, T * 0.002);
      const [mx, my] = V.proj(cam, 0.05, 520, 230); D.moon(ctx, mx, my, 20, 0.85);
      V.camLayer(ctx, cam, 0.2, () => { V.range(ctx, { base: 820, amp: 110, freq: 0.0022, seed: 8, col: [22, 24, 44], colB: [14, 15, 28], rim: [150, 170, 220], rimA: 0.2, sunX: 520 }); V.haze(ctx, 818, 70, hor, 0.35); });
      V.camLayer(ctx, cam, 0.45, () => { V.treeline(ctx, { base: 830, col: [8, 9, 16], h: 60, seed: 14, win: 0 });
        // 24–29: ojos que brillan en el bosque (el peligro)
        const ey = PL(24.0, 25.2, 29.2, 30.6); if (ey > 0.01) { const bl = Math.sin(T * 0.9) > 0.92 ? 0.1 : 1; [[488, 800], [503, 800]].forEach(([x, y]) => node(x, y, 2.4, [255, 190, 90], ey * bl)); } });
      // el lago: reflejo del cielo
      V.camLayer(ctx, cam, 0.7, () => { const g = ctx.createLinearGradient(0, 832, 0, 900); g.addColorStop(0, "rgba(40,44,82,1)"); g.addColorStop(1, "rgba(6,7,14,1)"); ctx.fillStyle = g; ctx.fillRect(-400, 832, W + 800, 200);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 14; i++) { const y = 840 + i * 4, w = 90 - i * 4 + Math.sin(T * 1.3 + i) * 10; ctx.fillStyle = C.rgba([200, 210, 240], 0.12 * (1 - i / 14)); ctx.fillRect(520 + Math.sin(T * 1.1 + i * 1.7) * 8 - w / 2, y, w, 1.6); } ctx.restore(); });
      // la balanza de luz
      const BX = 1130, BY = 470, L = 250, good = P(37.8, 41.6), ten = P(-0.6, 1.4), stoneIn = P(0.6, 1.6);
      const tilt = C.lerp(0.34, 0, good) * stoneIn - 0.04 * (1 - stoneIn) + Math.sin(T * 1.1) * 0.012;
      const shout = PL(43.5, 43.9, 45.0, 46.0), hush = P(44.9, 46.2);
      const hun = 0.6 * PL(3.0, 4.0, 13, 15) + 0.7 * PL(29.6, 31.0, 36.0, 37.6), turn = T > 24.4 && T < 29.6;
      const fx = 690, fy = 862, fh = 320, [hx, hy] = headAt(fx, fy, fh, hun);
      V.camLayer(ctx, cam, 1.0, () => {
        const yG = V.ground(ctx, { y: 866, amp: 5, seed: 6, col: [9, 9, 15], colB: [1, 1, 3], rim: [150, 170, 220], rimA: 0.3, sunX: 520 });
        V.grass(ctx, T, yG, -300, 1500, { n: 110, seed: 3, h: 16, col: "#040408", skip: (x) => Math.abs(x - fx) < 60 });
        // muelle de madera
        ctx.fillStyle = "#050508"; ctx.fillRect(1240, 860, 700, 12); for (let x = 1260; x < 1960; x += 120) ctx.fillRect(x, 860, 10, 60);
        // brazo y platos
        const ca = Math.cos(tilt), sa = Math.sin(tilt), lx = BX - L * ca, ly = BY - L * sa, rx = BX + L * ca, ry = BY + L * sa;
        glowLine([[BX, BY - 120], [BX, BY]], 1.4, [200, 210, 255], 0.35);
        node(BX, BY, 5, [210, 220, 255], 0.8);
        glowLine([[lx, ly], [rx, ry]], 2.4, [210, 220, 255], 0.75);
        const pan = (x, y, col, a) => { glowLine([[x, y], [x - 70, y + 110]], 1, col, 0.4 * a); glowLine([[x, y], [x + 70, y + 110]], 1, col, 0.4 * a); glowLine(curve(x - 82, y + 110, x + 82, y + 110, -26, 20), 2, col, 0.75 * a); };
        pan(lx, ly, C.mixc([255, 214, 150], [255, 230, 170], good), 1); pan(rx, ry, [255, 120, 100], 1);
        // diez cosas buenas: luces pequeñas y doradas; crecen cuando les das atención
        for (let i = 0; i < 10; i++) { const q = C.clamp((T + 0.6 - i * 0.12) / 0.6), row = i < 4 ? 0 : i < 7 ? 1 : 2, col = i < 4 ? i - 1.5 : i < 7 ? i - 5 : i - 8;
          const x = lx + col * 30, y = ly + 96 - row * 24 + Math.sin(T * 1.6 + i) * 2 - hush * Math.max(0, Math.sin(T * 1.2 + i)) * 8;
          node(x, y, (2.6 + 2.2 * good) * (1 + 0.15 * Math.sin(T * 2 + i)), [255, 210, 140], q * (0.45 + 0.55 * good)); }
        // una cosa mala: piedra oscura con borde rojo
        if (stoneIn > 0.01) { const x = rx, y = ry + 70 + (1 - stoneIn) * -260; ctx.save(); ctx.globalAlpha = stoneIn; ctx.fillStyle = "#0a0608"; ctx.shadowColor = "rgba(255,70,60,0.8)"; ctx.shadowBlur = 22;
          ctx.beginPath(); for (let k = 0; k <= 16; k++) { const a = k / 16 * 6.283, rr = 34 * (1 + 0.12 * V.n1(k * 1.7, 4)); k ? ctx.lineTo(x + Math.cos(a) * rr * 1.25, y + Math.sin(a) * rr) : ctx.moveTo(x + Math.cos(a) * rr * 1.25, y + Math.sin(a) * rr); } ctx.fill(); ctx.restore();
          ring(x, y, 44, 36, [255, 80, 60], 0.35 * stoneIn * (1 - 0.6 * good)); }
        // lo malo grita: ondas rojas
        for (let k = 0; k < 4; k++) { const ph = (T - 43.5 - k * 0.35); if (ph < 0 || ph > 1.6) continue; ring(rx, ry + 70, 50 + ph * 260, 40 + ph * 210, [255, 90, 70], 0.6 * (1 - ph / 1.6) * (shout > 0 ? 1 : 0)); }
        // hilos a tu mente: rojo cuando lo malo pesa, dorado cuando miras lo bueno
        const red = PL(3.0, 4.2, 13.0, 15.0) + PL(29.6, 31.0, 36.0, 37.6), gold = P(38.6, 41.0);
        glowLine(curve(hx + 10, hy, rx, ry + 70, 110, 40), 2.2, [255, 90, 70], 0.8 * Math.min(1, red), P(3.0, 4.4) + P(29.6, 30.8));
        glowLine(curve(hx + 10, hy, lx, ly + 80, 70, 40), 1.6, [255, 214, 150], 0.7 * gold, gold);
        V.figure(ctx, fx, fy, fh, { t: T, hunch: hun, look: 0.5 * PL(-0.5, 0.8, 2.8, 3.6) + 0.35 * P(38.4, 40.0), pockets: 1 - P(37.8, 39.4) + P(44, 46), flip: turn, hair: "short", coat: "long", build: 1.05, fill: "#030306",
          rim: C.mixc([150, 165, 220], [255, 200, 150], good), rimA: 0.75, light: turn ? -1 : 1, glow: 0.25, seed: 4.2 });
        mind(hx, hy, 44, 0.75, C.mixc(C.mixc([150, 185, 255], [255, 110, 90], Math.min(1, red) * 0.8), [255, 210, 150], gold), 21);
        // 5.3–12: la revisión: muchas pequeñas tarjetas de luz (estudios) que llegan en fila a la balanza
        const rev = PL(5.2, 6.4, 11.8, 13.2); if (rev > 0.01) for (let i = 0; i < 26; i++) { const q = C.clamp((T - 5.4 - i * 0.2) / 2.4); if (q <= 0 || q >= 1) continue;
          const p = along(curve(1500, 330, BX, BY - 20, 140, 30), q); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([200, 215, 255], 0.5 * rev * Math.sin(q * 3.14)); ctx.fillRect(p[0] - 7, p[1] - 9, 14, 18); ctx.restore(); }
      });
      V.motes(ctx, T, { n: 60, alpha: 0.3, cam: cam, seed: 23, col: [200, 210, 255] });
      V.grade(ctx, { warm: 0.25 * good, sun: [1130, 600], floorA: 0.6, cool: 0.3 });
"""

# ---------------------------------------------------------------- CH2 lo nuevo se vuelve normal: la casa que soñabas, días que pasan
ST2 = """
      const cam = { x: K([[-1, -20], [16, 20], [34, 0], [40, -20]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -6], [40, -12]]), z: K([[-1, 1.04], [9, 1.12], [16, 1.0], [30, 0.98], [40, 1.1]]), fx: 960, fy: 864 };
      // lapso: el sol cruza el cielo varias veces (16.6–30): la novedad se gasta
      const lapse = C.clamp((T - 16.4) / 13.6), turns = lapse * 3.0, dayPh = turns % 1, back = P(34.2, 38.6);
      const sunUp = (T < 16.4) ? 0.35 : (T > 30 ? C.lerp(0.18, 0.55, back) : Math.sin(dayPh * 3.14));
      const shine = Math.max(1 - P(9.4, 16.4) * 0.75 - P(23.4, 30.0) * 0.25, 0) * (1 - back) + back * 0.8; // brillo de lo nuevo
      const grey = C.clamp(1 - shine);
      const top = C.mixc(C.mixc([6, 8, 20], [30, 50, 96], sunUp), [16, 18, 28], grey * 0.5), hor = C.mixc(C.mixc([60, 46, 74], [230, 160, 110], sunUp), [86, 84, 92], grey * 0.6), hor2 = C.mixc(hor, [255, 214, 160], 0.35 * (1 - grey));
      V.sky(ctx, [[0, top], [0.6, C.mixc(top, hor, 0.5)], [0.86, hor], [1, hor2]], 0, 880);
      D.stars(ctx, T, 0.5 * (1 - sunUp) * (1 - PL(3.0, 4.0, 9.5, 11)), 33, 140, 560, 0);
      const sxW = (T > 16.4 && T < 30) ? C.lerp(300, 1650, dayPh) : C.lerp(1500, 1450, back), syW = C.lerp(860, 300, sunUp);
      const [sx, sy] = V.proj(cam, 0.05, sxW, syW);
      V.sun(ctx, sx, sy, 22, 0.25 + 0.6 * sunUp * (1 - 0.6 * grey));
      V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 846, amp: 150, freq: 0.002, seed: 31, col: C.mixc(hor, [40, 36, 56], 0.5), colB: C.mixc(hor, [26, 24, 38], 0.66), rim: hor2, rimA: 0.25 * (1 - grey), sunX: sx }); V.haze(ctx, 842, 90, hor, 0.4); });
      V.rays(ctx, sx, sy, T, 0.25 * sunUp * (1 - grey) + 0.25 * back, { n: 20, col: [255, 200, 150], seed: 6 });
      V.camLayer(ctx, cam, 0.4, () => { V.range(ctx, { base: 858, amp: 60, freq: 0.0035, seed: 7, col: C.mixc(hor, [14, 13, 22], 0.75), colB: C.mixc(hor, [8, 8, 14], 0.85), rim: hor2, rimA: 0.15, sunX: sx }); V.haze(ctx, 858, 40, hor, 0.25); });
      const fx = 720, fy = 862, fh = 320, lk = 0.4 * (1 - P(9, 12)) + 0.3 * back, hun = 0.4 * PL(13, 16, 33.5, 35.5);
      const [hx, hy] = headAt(fx, fy, fh, hun);
      V.camLayer(ctx, cam, 1.0, () => {
        const yG = V.ground(ctx, { y: 866, amp: 6, seed: 9, col: [10, 9, 14], colB: [1, 1, 3], rim: hor2, rimA: 0.4 * (1 - grey * 0.6), sunX: sx });
        V.grass(ctx, T, yG, -300, 2200, { n: 160, seed: 41, h: 16, col: "#050407", skip: (x) => Math.abs(x - fx) < 60 || (x > 1040 && x < 1340) });
        // la casa que soñabas
        const HX = 1190, HY = 866, hw = 250, hh = 150;
        ctx.fillStyle = "#06060a"; ctx.beginPath(); ctx.moveTo(HX - hw / 2, HY + 6); ctx.lineTo(HX - hw / 2, HY - hh); ctx.lineTo(HX, HY - hh - 92); ctx.lineTo(HX + hw / 2, HY - hh); ctx.lineTo(HX + hw / 2, HY + 6); ctx.closePath(); ctx.fill();
        ctx.fillRect(HX + 50, HY - hh - 80, 22, 50);
        const wc = C.mixc([150, 150, 160], [255, 196, 120], shine), wa = 0.35 + 0.6 * shine;
        [[HX - 70, HY - 112], [HX + 30, HY - 112], [HX - 70, HY - 56]].forEach(([x, y]) => { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(wc, wa); ctx.fillRect(x, y, 40, 36); ctx.restore(); C.glow(ctx, x + 20, y + 18, 90, wc, 0.3 * wa); });
        ctx.fillStyle = C.rgba(C.mixc([60, 50, 40], [140, 90, 50], shine), 1); ctx.fillRect(HX + 20, HY - 70, 44, 76);
        if (shine > 0.3) { ctx.save(); ctx.globalCompositeOperation = "lighter"; const r = C.rng(3); for (let i = 0; i < 16; i++) { const an = r() * 6.283, d = 140 + r() * 60, tw = Math.max(0, Math.sin(T * 2 + i * 1.3)); ctx.fillStyle = C.rgba([255, 230, 170], 0.5 * tw * (shine - 0.3)); ctx.beginPath(); ctx.arc(HX + Math.cos(an) * d, HY - 100 + Math.sin(an) * d * 0.6, 1.6, 0, 6.283); ctx.fill(); } ctx.restore(); }
        // 3.7–9: lluvia de luz dorada (la lotería)
        const lot = PL(3.6, 4.6, 9.0, 11.0); if (lot > 0.01) { const r = C.rng(77); ctx.save(); ctx.globalCompositeOperation = "lighter";
          for (let i = 0; i < 140; i++) { const x0 = 300 + r() * 1400, sp = 120 + r() * 160, ph = r(), y = ((T - 3.6) * sp + ph * 900) % 900 - 60, sz = 2 + r() * 3, rot = T * (2 + r() * 3) + i;
            const cx = x0 + Math.sin(T + i) * 20; if (i % 4 === 0) C.glow(ctx, cx, y, 26, [255, 200, 110], 0.35 * lot); ctx.fillStyle = C.rgba([255, 214, 120], 0.85 * lot); ctx.save(); ctx.translate(cx, y); ctx.scale(Math.cos(rot), 1); ctx.beginPath(); ctx.arc(0, 0, sz * 1.8, 0, 6.283); ctx.fill(); ctx.restore(); }
          ctx.restore(); }
        // 23.4–29.4: el teléfono nuevo, el trabajo, la casa: brillan y se apagan
        const ph1 = PL(23.4, 24.0, 27.8, 29.6), ph2 = PL(25.2, 25.8, 28.0, 29.6), ph3 = PL(26.4, 27.0, 28.4, 29.8);
        const gcol = (k) => C.mixc([150, 150, 160], [255, 214, 150], k);
        if (ph1 > 0.01) { const x = hx + 120, y = hy + 40; ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(gcol(1 - P(27.8, 29.6)), 0.9 * ph1); ctx.lineWidth = 2.5; ctx.beginPath(); ctx.roundRect(x - 16, y - 28, 32, 56, 6); ctx.stroke(); ctx.restore(); C.glow(ctx, x, y, 60, gcol(1 - P(27.8, 29.6)), 0.35 * ph1); }
        if (ph2 > 0.01) { const x = hx + 210, y = hy - 30; ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(gcol(1 - P(28, 29.6)), 0.9 * ph2); ctx.lineWidth = 2.5; ctx.beginPath(); ctx.roundRect(x - 34, y - 22, 68, 46, 5); ctx.moveTo(x - 12, y - 22); ctx.lineTo(x - 12, y - 32); ctx.lineTo(x + 12, y - 32); ctx.lineTo(x + 12, y - 22); ctx.stroke(); ctx.restore(); C.glow(ctx, x, y, 70, gcol(1 - P(28, 29.6)), 0.3 * ph2); }
        if (ph3 > 0.01) ring(HX, HY - 110, 190, 150, gcol(1 - P(28.4, 29.8)), 0.6 * ph3, 1.8);
        V.figure(ctx, fx, fy, fh, { t: T, look: lk, hunch: hun, pockets: 1 - PL(0.2, 1.4, 8.6, 10.2) * 0.8 - back * 0.5, hair: "long", coat: "jacket", build: 0.95, fill: "#040306",
          rim: C.mixc([170, 170, 185], [255, 196, 140], 1 - grey), rimA: 0.75, light: 1, glow: 0.2 + 0.2 * back, seed: 5.3 });
        mind(hx, hy, 44, 0.55 + 0.3 * shine, C.mixc([160, 160, 175], [255, 206, 150], shine), 31);
        // hilo de tu mente a la casa: brillante al principio, gris después, vuelve al final
        glowLine(curve(hx + 10, hy, HX - 60, HY - 120, 80, 40), 1.6, C.mixc([150, 150, 165], [255, 206, 140], shine), 0.25 + 0.5 * shine, 1);
      });
      V.motes(ctx, T, { n: 80, alpha: 0.4 * (1 - grey * 0.5), cam: cam, seed: 37 });
      V.grade(ctx, { warm: 0.5 * (1 - grey), sun: [sx, sy], floorA: 0.6, cool: 0.2 + 0.15 * grey });
      if (grey > 0.01) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = "saturation"; ctx.fillStyle = C.rgba([128, 128, 128], 0.6 * grey); ctx.fillRect(0, 0, W, H); ctx.restore(); }
"""

# ---------------------------------------------------------------- CH3 el tiempo siempre se estira: el camino crece mientras caminas
ST3 = """
      // distancia recorrida (px de mundo) y cámara que te sigue
      const walkOn = T < 37.4, stopK = P(37.0, 38.0);
      const dist = (T + 1) * 78 - Math.max(0, T - 37.4) * 78 + Math.max(0, T - 37.4) * 0;
      const cam = { x: dist + Math.sin(T * 0.3) * 3, y: K([[-1, -4], [43, -10]]), z: K([[-1, 1.02], [12, 1.08], [24, 1.0], [37, 1.04], [43, 0.98]]), fx: 960, fy: 864 };
      const hor = [168, 106, 86], hor2 = [255, 186, 120];
      V.sky(ctx, [[0, [12, 14, 32]], [0.5, [52, 40, 70]], [0.82, hor], [1, hor2]], 0, 880);
      const [sx, sy] = V.proj(cam, 0.04, 1450, 760);
      V.sun(ctx, sx, sy, 26, 0.85);
      V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 160, y1: 640, n: 12, seed: 8, drift: 4, sunX: sx, sunY: sy, warm: 0.8, alpha: 0.3, col: [64, 48, 80] }));
      V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: 846, amp: 120, freq: 0.0018, seed: 51, col: C.mixc(hor, [50, 34, 52], 0.5), colB: C.mixc(hor, [32, 24, 38], 0.66), rim: hor2, rimA: 0.3, sunX: sx, x0: -1500, x1: 6000 }); V.haze(ctx, 842, 90, hor, 0.42); });
      V.rays(ctx, sx, sy, T, 0.35, { n: 22, col: [255, 196, 140], seed: 9 });
      V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 858, col: C.mixc(hor, [10, 8, 14], 0.86), h: 46, seed: 23, win: 0.2, x0: -1500, x1: 6000 }); V.haze(ctx, 860, 30, hor, 0.2); });
      // diez caminantes lejanos: menos de un tercio llega a su fecha (24–26.6)
      const ten = PL(23.8, 24.8, 30.0, 31.5);
      if (ten > 0.01) V.camLayer(ctx, cam, 0.42, () => { for (let k = 0; k < 10; k++) { const x = 1010 + dist * 0.42 + k * 46, ok = k === 1 || k === 4 || k === 8;
        V.figure(ctx, x, 858, 96, { t: T, walk: T * 2.4 + k, fill: C.rgba(C.mixc(hor, [10, 8, 12], 0.8), ten), rim: ok ? [255, 214, 150] : [120, 110, 120], rimA: (ok ? 0.9 : 0.25) * ten, light: 1, glow: ok ? 0.5 * ten : 0, seed: k * 1.3, hair: k % 2 ? "long" : "short" });
        if (ok) node(x + 6, 760, 3.4, [255, 214, 150], ten); } });
      V.camLayer(ctx, cam, 1.0, () => {
        { const gg = ctx.createLinearGradient(0, 856, 0, 1086); gg.addColorStop(0, "rgb(14,10,12)"); gg.addColorStop(1, "rgb(1,1,2)"); ctx.fillStyle = gg; ctx.fillRect(cam.x - 900, 871, W + 1800, 600); } const yG = V.ground(ctx, { y: 866, amp: 5, seed: 13, col: [14, 10, 12], colB: [1, 1, 2], rim: hor2, rimA: 0.45, sunX: sx });
        // el camino: una franja que se va hacia adelante
        ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createLinearGradient(0, 860, 0, 900); g.addColorStop(0, "rgba(255,200,150,0.10)"); g.addColorStop(1, "rgba(255,200,150,0)"); ctx.fillStyle = g; ctx.fillRect(-500 + dist, 862, W + 1000, 40); ctx.restore();
        V.grass(ctx, T, yG, -600 + dist - (dist % 400), 2600 + dist - (dist % 400), { n: 180, seed: 61 + Math.floor(dist / 400), h: 15, col: "#060406", skip: (x) => Math.abs(x - (860 + dist)) < 60 });
        const wx = 860 + dist;
        // 0–3: tu plan: un hilo de luz corto hacia una meta cercana
        // 11.1: bandera "34 días"; se aleja mientras caminas. 14.1: "55 días", mucho más lejos.
        const f34 = PL(11.0, 11.8, 30.0, 32.0), f55 = PL(14.0, 14.8, 36.5, 38.0), f48 = PL(18.4, 19.2, 30.0, 32.0);
        const DX = (d) => 2216 + (d - 34) * 40, x34 = DX(34), x48 = DX(48), x55 = DX(55);
        const flag = (x, txt, a, col) => { if (a <= 0.01) return; ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = "#07050a"; ctx.fillRect(x - 3, 866 - 230, 6, 236);
          ctx.beginPath(); ctx.moveTo(x + 3, 866 - 228); ctx.quadraticCurveTo(x + 60, 866 - 236 + Math.sin(T * 3 + x) * 6, x + 112, 866 - 222); ctx.lineTo(x + 112, 866 - 182); ctx.quadraticCurveTo(x + 60, 866 - 192 + Math.sin(T * 3 + x + 1) * 6, x + 3, 866 - 186); ctx.closePath(); ctx.fill(); ctx.restore();
          ring(x + 56, 866 - 206, 70, 30, col, 0.25 * a, 1.2); label(txt, x + 58, 866 - 206, 26, col, a); };
        flag(x48, "48 días", f48 * 0.85, [200, 190, 200]); flag(x34, "34 días", f34, [255, 214, 160]); flag(x55, "55 días", f55, [255, 150, 110]);
        // 27.5–36.7: imprevistos que salen de la niebla en el camino
        const ob = P(32.4, 34.0); [[wx + 300, 0], [wx + 520, 1], [wx + 760, 2]].forEach(([x, k]) => { const a = ob * C.clamp((T - 33.6 - k * 0.6) / 0.8); if (a <= 0.01) return; ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = "#050407";
          if (k === 0) { ctx.beginPath(); ctx.ellipse(x, 866, 42, 26, 0, 3.14, 6.283); ctx.fill(); }
          else if (k === 1) { ctx.save(); ctx.translate(x, 860); ctx.rotate(-0.08); ctx.fillRect(-80, -8, 160, 14); ctx.fillRect(30, -24, 6, 18); ctx.restore(); }
          else { ctx.beginPath(); ctx.moveTo(x - 50, 866); ctx.lineTo(x - 18, 820); ctx.lineTo(x + 10, 844); ctx.lineTo(x + 50, 866); ctx.closePath(); ctx.fill(); }
          ctx.restore(); ring(x, 850, 50, 22, [255, 120, 90], 0.3 * a, 1); });
        // huellas de luz detrás (lo que te tardaste la última vez) y su proyección adelante (37.8–42)
        const past = P(37.8, 39.4), proj = P(39.6, 41.6);
        for (let k = 1; k < 26; k++) { const x = wx - k * 46 - 20, a = past * (1 - k / 26); if (a > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([255, 200, 140], 0.55 * a); ctx.beginPath(); ctx.ellipse(x, 868 + (k % 2) * 6, 10, 3.4, 0, 0, 6.283); ctx.fill(); ctx.restore(); } }
        glowLine(curve(wx - 1150, 880, wx - 20, 880, 30, 30), 1.4, [255, 200, 140], 0.5 * past, past);
        glowLine(curve(wx + 20, 880, wx + 640, 880, 30, 30), 1.6, [255, 220, 170], 0.7 * proj, proj);
        if (proj > 0.5) node(wx + 640, 880, 5, [255, 220, 170], (proj - 0.5) * 2);
        const turnBack = T > 38.0 && T < 39.8, hun = 0.25 * PL(33.0, 34.4, 37.6, 38.6);
        V.longShadow(ctx, wx, 866, 260, 0.55, -1);
        V.figure(ctx, wx, 862, 320, { t: T, walk: walkOn ? dist / (320 / 180 * 22.3) : null, flip: turnBack, hunch: hun, hair: "short", coat: "long", build: 1.08, bag: true, fill: "#050306",
          rim: hor2, rimA: 0.85, light: turnBack ? -1 : 1, glow: 0.3, seed: 6.6 });
        const [hx, hy] = headAt(wx, 862, 320, hun);
        mind(hx, hy, 42, 0.7, [255, 206, 160], 41);
        // tu plan optimista: un hilo corto y recto hacia la bandera (se tensa y se estira)
        glowLine([[hx + 20, hy - 10], [x34 + 56, 866 - 206]], 1.2, [255, 230, 190], 0.45 * PL(11.4, 12.4, 18, 20));
      });
      V.camLayer(ctx, cam, 1.3, () => { const base = dist * 1.0; ctx.fillStyle = "#020203"; const r = C.rng(91);
        for (let i = 0; i < 18; i++) { const x = i * 420 + r() * 200 - 400, h = 60 + r() * 60; if (x < base - 900 || x > base + W + 900) continue; ctx.beginPath(); ctx.ellipse(x, 1080, 160, h, 0, 3.14, 6.283); ctx.fill(); } });
      V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 47 });
      V.grade(ctx, { warm: 0.6, sun: [sx, sy], floorA: 0.6, cool: 0.18 });
"""

# ---------------------------------------------------------------- CH4 si… entonces: nodos de luz en el suelo; el paso ya está decidido
ST4 = """
      // caminata: quieto hasta 16.9; luego avanza por los nodos
      const go = C.clamp((T - 17.4) / 28.6), dist = K([[-1, 0], [17.2, 0], [19.6, 330], [21.6, 400], [24.0, 720], [34.0, 900], [40.0, 1380], [42.5, 1460], [46, 1820]]);
      const moving = (T > 17.3 && T < 19.7) || (T > 21.7 && T < 24.0) || (T > 34.2 && T < 40.0) || T > 42.6;
      const cam = { x: dist * 0.9 + Math.sin(T * 0.3) * 3, y: K([[-1, -4], [46, -12]]), z: K([[-1, 1.06], [8, 1.0], [16, 1.08], [26, 0.94], [33, 0.96], [46, 1.06]]), fx: 960, fy: 864 };
      const morn = P(15, 44);
      const top = C.mixc([6, 9, 22], [22, 34, 70], morn), hor = C.mixc([50, 60, 96], [244, 170, 120], morn), hor2 = C.mixc([90, 96, 130], [255, 214, 160], morn);
      V.sky(ctx, [[0, top], [0.55, C.mixc(top, hor, 0.45)], [0.84, hor], [1, hor2]], 0, 880);
      D.stars(ctx, T, 0.7 * (1 - morn), 43, 160, 520, 0);
      const [sx, sy] = V.proj(cam, 0.04, 1380, C.lerp(900, 760, morn)); V.sun(ctx, sx, sy, 24, 0.2 + 0.7 * morn);
      // la meta: una cima lejana y borrosa (se aclara a las 40.5)
      const peak = 0.35 + 0.65 * P(40.4, 42.0);
      V.camLayer(ctx, cam, 0.1, () => { const yA = V.range(ctx, { base: 846, amp: 230, freq: 0.0016, seed: 71, col: C.mixc(hor, [40, 40, 66], 0.5), colB: C.mixc(hor, [26, 26, 44], 0.66), rim: hor2, rimA: 0.3 * morn, sunX: sx, x0: -800, x1: 3200 });
        V.haze(ctx, 842, 130, hor, 0.5 * (1 - 0.4 * P(40.4, 42.0))); node(1380, 600, 4, [255, 220, 170], peak * (0.6 + 0.4 * Math.sin(T * 2))); });
      V.rays(ctx, sx, sy, T, 0.3 * morn, { n: 20, col: [255, 200, 150], seed: 12 });
      // los días de la semana: cinco ventanas sobre el horizonte que se llenan sin que pase nada (0–7.4)
      const wk = PL(-0.6, 0.4, 7.6, 9.0);
      if (wk > 0.01) V.camLayer(ctx, cam, 0.3, () => { ["L", "M", "M", "J", "V"].forEach((d, i) => { const x = 760 + i * 100, y = 470, f = C.clamp((T - 0.2 - i * 1.4) / 0.8);
        ring(x, y, 34, 34, [170, 190, 230], 0.5 * wk, 1.3); label(d, x, y, 26, [220, 230, 255], wk * (0.5 + 0.5 * f)); if (f > 0) C.glow(ctx, x, y, 60, [150, 170, 220], 0.15 * f * wk); }); });
      // 25.6–33.3: noventa y cuatro estudios: 94 luces que se encienden y forman un arco hacia la meta
      const stu = PL(25.5, 26.2, 36, 39);
      if (stu > 0.01) V.camLayer(ctx, cam, 0.35, () => { for (let i = 0; i < 94; i++) { const q = i / 93, x = C.lerp(560, 1420, q) + Math.sin(i * 2.3) * 14, y = 520 - Math.sin(q * 3.14) * 150 + Math.cos(i * 1.7) * 14;
          node(x, y, 2.2, [170, 210, 255], stu * C.clamp((T - 25.8 - i * 0.055) / 0.5)); }
        label("94 estudios", 990, 470, 28, [200, 220, 255], stu * P(28, 29) * (1 - P(33.5, 35))); });
      V.camLayer(ctx, cam, 0.5, () => { V.treeline(ctx, { base: 858, col: C.mixc(hor, [8, 9, 14], 0.86), h: 54, seed: 33, win: 0.4 * (1 - morn), x0: -600, x1: 3600 }); V.haze(ctx, 860, 26, hor, 0.2); });
      V.camLayer(ctx, cam, 1.0, () => {
        { const gg = ctx.createLinearGradient(0, 856, 0, 1086); gg.addColorStop(0, "rgb(10,10,15)"); gg.addColorStop(1, "rgb(1,1,3)"); ctx.fillStyle = gg; ctx.fillRect(cam.x - 900, 871, W + 2400, 600); } const yG = V.ground(ctx, { y: 866, amp: 5, seed: 17, col: [10, 10, 15], colB: [1, 1, 3], rim: hor2, rimA: 0.4 * morn, sunX: sx });
        const wx = 760 + dist;
        V.grass(ctx, T, yG, -400, 3400, { n: 240, seed: 71, h: 14, col: "#050508", skip: (x) => Math.abs(x - wx) < 60 });
        // nodos "si" → "entonces" en el suelo, unidos por arcos de luz
        const NODES = [[760, 12.0, 16.9], [1090, 13.4, 16.9], [1160, 21.0, 21.2], [1480, 21.6, 21.2], [1660, 34.4, 35.6], [1900, 34.8, 37.0], [2140, 35.2, 38.4], [2220, 40.6, 42.6], [2580, 42.6, 43.6]];
        NODES.forEach(([x, tin, fire], i) => { const a = P(tin, tin + 0.8), lit = P(fire, fire + 0.4);
          ring(x, 872, 46, 10, C.mixc([150, 190, 255], [255, 214, 150], lit), (0.4 + 0.5 * lit) * a, 1.6); if (lit > 0.01) C.glow(ctx, x, 868, 90, [255, 200, 140], 0.3 * lit * a);
          if (i > 0) { const px = NODES[i - 1][0], pf = NODES[i - 1][2]; const arc = curve(px, 868, x, 868, 70, 30), q = C.clamp((T - pf) / 1.0); glowLine(arc, 1.2, [170, 200, 255], 0.35 * a); if (q > 0 && q < 1) { const pp = along(arc, q); node(pp[0], pp[1], 4, [255, 230, 180], 1); } } });
        label("si…", 640, 800, 40, [210, 225, 255], PL(12.2, 13.0, 19, 20), true); label("entonces…", 1090, 800, 40, [255, 214, 160], PL(13.6, 14.4, 19, 20), true);
        // iconos: 7:00 (un reloj) sobre el primer nodo; el teléfono que se va a otro cuarto
        const clk = PL(16.9, 17.5, 20.6, 21.4); if (clk > 0.01) { const x = 760, y = 700; ring(x, y, 34, 34, [255, 220, 170], 0.8 * clk, 1.6); glowLine([[x, y], [x, y - 24]], 2, [255, 220, 170], clk); glowLine([[x, y], [x - 14, y + 8]], 2, [255, 220, 170], clk); label("7:00", x, y + 58, 24, [255, 230, 190], clk); }
        const ph = PL(21.2, 21.8, 24.2, 25.0); if (ph > 0.01) { const q = P(23.0, 24.6), x = C.lerp(wx + 70, wx - 520, q), y = C.lerp(700, 640, q) - Math.sin(q * 3.14) * 60;
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([200, 215, 255], 0.9 * ph); ctx.lineWidth = 2.4; ctx.beginPath(); ctx.roundRect(x - 14, y - 26, 28, 52, 6); ctx.stroke(); ctx.restore(); C.glow(ctx, x, y, 60, [170, 200, 255], 0.3 * ph); }
        const hun = 0.45 * PL(-1, 0, 7.6, 9.4), lk = 0.4 * PL(40.4, 41.2, 44, 45);
        V.longShadow(ctx, wx, 866, 240, 0.5 * morn, -1);
        V.figure(ctx, wx, 862, 320, { t: T, walk: moving ? dist / (320 / 180 * 22.3) : null, hunch: hun, look: lk, pockets: 1 - P(15.6, 17.0), hair: "bun", coat: "jacket", build: 0.96, fill: "#040407",
          rim: C.mixc([150, 170, 230], [255, 200, 150], morn), rimA: 0.8, light: 1, glow: 0.3, seed: 7.7 });
        const [hx, hy] = headAt(wx, 862, 320, hun);
        mind(hx, hy, 42, 0.7, C.mixc([150, 190, 255], [255, 214, 160], P(16.9, 20)), 51);
        // la decisión ya está tomada: una línea fija de tu mente al siguiente nodo (35.6–39.6)
        const dec = PL(35.6, 36.6, 44, 46); if (dec > 0.01) { let nx = null; for (const n of NODES) if (n[0] > wx + 30) { nx = n; break; } if (nx) glowLine(curve(hx, hy, nx[0], 868, 40, 30), 1.2, [255, 220, 170], 0.5 * dec); }
      });
      V.motes(ctx, T, { n: 80, alpha: 0.45, cam: cam, seed: 53 });
      V.grade(ctx, { warm: 0.55 * morn, sun: [sx, sy], floorA: 0.6, cool: 0.3 - 0.15 * morn });
"""

# ---------------------------------------------------------------- CH5 no son 21 días: piedras en el río al amanecer, un hábito que se enciende
ST5 = """
      const SP = 96;                                       // un día = una piedra
      const s = K([[-1, 12], [3.4, 17], [9, 22], [12, 25], [21, 33], [28, 38.4], [29.6, 40.2], [31.6, 41.6], [36.4, 44], [43, 52]]); // piedras recorridas
      const moving = !(T > 31.7 && T < 35.8);
      const wx = 700 + s * SP;
      const cam = { x: s * SP + Math.sin(T * 0.3) * 3, y: K([[-1, -6], [43, -14]]), z: K([[-1, 1.04], [12, 1.0], [22, 1.08], [30, 1.12], [37, 1.0], [43, 1.06]]), fx: 960, fy: 864 };
      const sun = P(0, 40);
      const top = C.mixc([8, 10, 26], [26, 40, 84], sun), hor = C.mixc([90, 70, 96], [255, 170, 110], sun), hor2 = C.mixc([140, 110, 120], [255, 222, 170], sun);
      V.sky(ctx, [[0, top], [0.55, C.mixc(top, hor, 0.45)], [0.82, hor], [1, hor2]], 0, 880);
      const [sx, sy] = V.proj(cam, 0.03, 1360, C.lerp(880, 690, sun)); V.sun(ctx, sx, sy, 26, 0.4 + 0.6 * sun);
      V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 180, y1: 640, n: 14, seed: 15, drift: 4, sunX: sx, sunY: sy, warm: 0.4 + 0.6 * sun, alpha: 0.3, col: C.mixc([40, 40, 70], [90, 66, 96], sun) }));
      V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: 832, amp: 150, freq: 0.0018, seed: 81, col: C.mixc(hor, [44, 40, 64], 0.5), colB: C.mixc(hor, [28, 26, 44], 0.66), rim: hor2, rimA: 0.3 * sun, sunX: sx, x0: -1200, x1: 6400 }); V.haze(ctx, 830, 100, hor, 0.45); });
      V.rays(ctx, sx, sy, T, 0.2 + 0.25 * sun, { n: 22, col: [255, 200, 150], seed: 14 });
      V.camLayer(ctx, cam, 0.4, () => { V.treeline(ctx, { base: 838, col: C.mixc(hor, [10, 10, 16], 0.85), h: 60, seed: 44, win: 0, x0: -1200, x1: 6400, noHouseIn: [-9999, 99999] }); V.haze(ctx, 840, 30, hor, 0.25); });
      // el río
      V.camLayer(ctx, cam, 0.75, () => { const g = ctx.createLinearGradient(0, 840, 0, 1000); g.addColorStop(0, C.rgba(C.mixc(hor, [30, 30, 50], 0.5), 1)); g.addColorStop(1, "rgba(4,5,10,1)"); ctx.fillStyle = g; ctx.fillRect(-1500 + cam.x * 0.75, 840, W + 3000, 260);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 18; i++) { const y = 846 + i * 5, w = 160 - i * 6 + Math.sin(T * 1.4 + i) * 16; ctx.fillStyle = C.rgba(hor2, 0.16 * (1 - i / 18) * (0.4 + 0.6 * sun)); ctx.fillRect(1360 + cam.x * 0.75 * 0.95 + Math.sin(T * 1.2 + i * 1.7) * 10 - w / 2, y, w, 1.8); } ctx.restore(); });
      V.camLayer(ctx, cam, 1.0, () => {
        // piedras: 21 al principio; las demás salen de la niebla a partir de las 4.3
        const more = P(4.0, 9.0), gap = 40;
        for (let k = 0; k < 80; k++) { const x = 700 + k * SP; if (x < cam.x - 300 || x > cam.x + W + 300) continue;
          let a = k < 21 ? 1 : more * C.clamp(1 - (k - 21) / 70 + more * 0.6); if (k === gap) a *= 0.0; if (a <= 0.01) continue;
          const stepped = C.clamp(s - k + 0.5), auto = C.clamp((s - 10) / 56); // la luz crece: el hábito se vuelve automático
          ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = "#07060a"; ctx.beginPath(); ctx.ellipse(x, 874, 38, 13, 0, 0, 6.283); ctx.fill(); ctx.restore();
          if (stepped > 0) { const lit = stepped * (0.35 + 0.65 * auto); ring(x, 872, 34, 9, [255, 210, 150], 0.7 * lit * a, 1.4); C.glow(ctx, x, 872, 60, [255, 190, 120], 0.25 * lit * a); } }
        // el hueco: un día que fallaste (28–30.5); la luz sigue después
        const gx = 700 + gap * SP, ga = PL(27.6, 28.6, 37, 39); ring(gx, 874, 36, 11, [160, 150, 170], 0.45 * ga, 1); label("un día sin hacerlo", gx + 190, 800, 26, [220, 215, 230], ga * (1 - P(34, 35.5)));
        // la marca de los 21 días: el mito (0–4) se tacha
        const m21 = PL(-0.6, 0.6, 9.0, 10.5), x21 = 700 + 20 * SP; if (m21 > 0.01) { ctx.save(); ctx.globalAlpha = m21; ctx.fillStyle = "#07050a"; ctx.fillRect(x21 + 48, 680, 6, 190); ctx.restore(); label("21 días", x21 + 51, 660, 30, [230, 225, 240], m21);
          const sk = P(3.0, 3.8); if (sk > 0) glowLine([[x21 - 10, 664], [x21 - 10 + 122 * sk, 652]], 2.4, [255, 110, 90], m21); }
        // tú, caminando de piedra en piedra; 31.8–35.8 te detienes y no regresas al inicio
        const fh = 300, hun = 0.4 * PL(28.0, 29.2, 31.6, 33.0), lkb = T > 32.4 && T < 34.4;
        V.figure(ctx, wx, 866, fh, { t: T, walk: moving ? s * SP / (fh / 180 * 22.3) : null, hunch: hun, flip: lkb, hair: "long", coat: "jacket", build: 0.94, fill: "#040306",
          rim: C.mixc([170, 160, 200], [255, 204, 150], sun), rimA: 0.85, light: lkb ? -1 : 1, glow: 0.3, seed: 8.8 });
        const [hx, hy] = headAt(wx, 866, fh, hun);
        mind(hx, hy, 40, 0.6 + 0.35 * C.clamp((s - 10) / 56), C.mixc([170, 190, 255], [255, 214, 160], C.clamp((s - 6) / 40)), 61);
        // el fantasma que vuelve al inicio (33–35.5) y se desvanece
        const gh = PL(32.6, 33.4, 34.6, 35.8); if (gh > 0.01) V.figure(ctx, wx - 120 - P(32.6, 35.8) * 300, 866, fh, { t: T, walk: T * 3, flip: true, fill: C.rgba([20, 18, 30], 0.5 * gh), rim: [180, 170, 210], rimA: 0.3 * gh, light: -1, seed: 9.1, hair: "long" });
      });
      // contador de días (sobre el agua, fuera de los títulos)
      const c66 = PL(16.8, 17.6, 25.0, 26.4), crng = PL(21.5, 22.3, 25.0, 26.4);
      label("66 días", 1180, 420, 64, [255, 220, 170], c66, true); label("de 18 a 254, según la persona", 1180, 482, 24, [240, 225, 210], 0.85 * crng);
      V.motes(ctx, T, { n: 90, alpha: 0.5, cam: cam, seed: 59 });
      V.grade(ctx, { warm: 0.6 * sun, sun: [sx, sy], floorA: 0.55, cool: 0.25 - 0.1 * sun });
"""

# ---------------------------------------------------------------- CH6 cierre: la colina al amanecer; las cinco luces vuelven a ti
ST6 = """
      const sunK = P(-1, 30);
      const cam = { x: K([[-1, 20], [36, -20]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -8], [36, -18]]), z: K([[-1, 1.0], [13, 1.1], [20, 1.04], [30, 1.12], [37, 1.08]]), fx: 960, fy: 864 };
      const top = C.mixc([10, 14, 34], [36, 56, 110], sunK), hor = C.mixc([150, 100, 110], [255, 176, 116], sunK), hor2 = C.mixc([220, 150, 130], [255, 228, 178], sunK);
      V.sky(ctx, [[0, top], [0.55, C.mixc(top, hor, 0.45)], [0.82, hor], [1, hor2]], 0, 880);
      D.stars(ctx, T, 0.4 * (1 - sunK), 13, 120, 460, 0);
      const [sx, sy] = V.proj(cam, 0.05, 1480, C.lerp(900, 700, sunK)); V.sun(ctx, sx, sy, 30, 0.5 + 0.5 * sunK);
      V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 160, y1: 640, n: 14, seed: 4, drift: 5, sunX: sx, sunY: sy, warm: 0.6 + 0.4 * sunK, alpha: 0.32, col: [80, 64, 100] }));
      V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: 840, amp: 140, freq: 0.0018, seed: 21, col: C.mixc(hor, [50, 40, 66], 0.5), colB: C.mixc(hor, [32, 26, 44], 0.66), rim: hor2, rimA: 0.35, sunX: sx }); V.haze(ctx, 836, 100, hor, 0.45); });
      V.rays(ctx, sx, sy, T, 0.25 + 0.4 * P(24, 28), { n: 26, col: [255, 204, 150], seed: 5 });
      V.camLayer(ctx, cam, 0.35, () => { const r = C.rng(5), base = 866; ctx.fillStyle = C.rgba(C.mixc(hor, [10, 9, 18], 0.8), 1);
        for (let x = -300; x < W + 300;) { const w = 30 + r() * 60, h = 30 + r() * r() * 150; ctx.fillRect(x, base - h, w - 4, h + 10); x += w; } V.haze(ctx, 870, 40, hor, 0.35); });
      const fx = 960, fy = 862, fh = 330, lk = 0.55 * P(20.6, 22.6), [hx, hy] = headAt(fx, fy, fh, 0);
      V.camLayer(ctx, cam, 1.0, () => {
        const yG = V.ground(ctx, { y: 866, amp: 7, seed: 4, col: [12, 10, 14], colB: [1, 1, 3], rim: hor2, rimA: 0.55, sunX: sx });
        V.grass(ctx, T, yG, -300, 2200, { n: 150, seed: 12, h: 15, col: "#050407", skip: (x) => Math.abs(x - fx) < 60 });
        V.longShadow(ctx, fx, 866, 320, 0.6, -1);
        V.figure(ctx, fx, fy, fh, { t: T, look: lk, pockets: 1 - P(14, 16), hair: "short", coat: "jacket", build: 1.08, fill: "#030305", rim: hor2, rimA: 0.9, light: 1, glow: 0.35 + 0.2 * sunK, seed: 2.1 });
        // las cinco luces: se encienden con cada frase y después vuelven a tu mente (14–19)
        const COLS = [[255, 96, 80], [255, 206, 120], [255, 160, 90], [130, 190, 255], [170, 255, 200]], TIN = [-0.6, 2.4, 5.0, 7.6, 10.6];
        const home = P(14.2, 18.6);
        for (let i = 0; i < 5; i++) { const on = P(TIN[i], TIN[i] + 0.8); if (on <= 0.01) continue; const tx = 960 + (i - 2) * 160, ty = 450 + Math.abs(i - 2) * 28;
          const q = C.eout(C.clamp((T - 14.2 - i * 0.3) / 3.0)), x = C.lerp(tx, hx, q), y = C.lerp(ty, hy, q) - Math.sin(q * 3.14) * 50;
          if (q < 0.98) { node(x, y, 7 * (1 - 0.5 * q) + Math.sin(T * 2 + i) * 0.8, COLS[i], on); glowLine(curve(hx, hy, x, y, 30, 16), 1, COLS[i], 0.3 * on * (1 - q)); } }
        mind(hx, hy, 46 + 10 * home, 0.6 + 0.4 * home, C.mixc([170, 200, 255], [255, 220, 170], home), 11);
        if (home > 0.01) C.glow(ctx, hx, hy, 140, [255, 210, 160], 0.25 * home * (0.85 + 0.15 * Math.sin(T * 1.5)));
      });
      V.motes(ctx, T, { n: 110, alpha: 0.55, cam: cam, seed: 71 });
      V.grade(ctx, { warm: 0.7, sun: [sx, sy], floorA: 0.55, cool: 0.15 });
      // aviso educativo en pantalla (P6), cuando ya terminó la voz
      const av = PL(33.6, 34.3, 36.6, 37.1);
      if (av > 0.01) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = "400 26px Inter, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.shadowColor = "rgba(0,0,0,0.95)"; ctx.shadowBlur = 12;
        ctx.fillStyle = C.rgba([255, 255, 255], 0.7 * av); ctx.fillText("Contenido educativo. No sustituye la orientación de un profesional.", 960, 860); ctx.restore(); }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("5 cosas que tu mente<br>hace sin avisarte", 1.0, 8.8, "font-size:92px", "kick", "QUIET MIND")],
    1: [("I · Lo malo pesa más", 0.0, 7.0, "font-size:84px; color:#ffd9cf", None, None),
        ("Lo malo grita.<br>Lo bueno susurra.", 43.6, None, "font-size:92px; color:#ffe6c4", None, None)],
    2: [("II · Lo nuevo se vuelve normal", 0.0, 7.0, "font-size:80px; color:#ffe9c6", None, None),
        ("Vuelve a mirar<br>lo que ya tienes.", 34.4, None, "font-size:92px; color:#ffe2bf", None, None)],
    3: [("III · El tiempo siempre se estira", 0.0, 7.0, "font-size:80px; color:#ffe2cc", None, None),
        ("Planea con lo que<br>te tardaste la última vez.", 39.7, None, "font-size:84px; color:#ffe2bf", None, None)],
    4: [("IV · Si pasa esto, hago aquello", 0.0, 7.0, "font-size:80px; color:#e3ecff", None, None),
        ("Una meta te dice a dónde ir.<br>Un plan, cuándo dar el paso.", 40.5, None, "font-size:80px; color:#fff0d8", None, None)],
    5: [("V · No son veintiún días", 0.0, 7.0, "font-size:84px; color:#ffe8cc", None, None),
        ("Un hábito se construye con<br>días en los que regresas.", 37.6, None, "font-size:82px; color:#ffe6c4", None, None)],
    6: [("Tu mente no está<br>en tu contra.", 28.6, 30.8, "font-size:92px; color:#fff1de", None, None),
        ("Solo nadie te había<br>dado el manual.", 31.0, None, "font-size:96px; color:#fff1de", "kick", "QUIET MIND")],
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
        else: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {max(a + off + 3.0, dur - 1.4):.2f});\n' if i < n - 1 else f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {33.2 + off:.2f});\n'
        if kk:
            markup += f'    <div id="{cid}-k{j}" class="kick hbt" style="top:62px;">{ktxt}</div>\n'
            js += f'    tl.fromTo("#{cid}-k{j}", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "none" }}, {a + off + 0.6:.2f});\n'
            if b is not None: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {b + off:.2f});\n'
            elif i == n - 1: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {33.2 + off:.2f});\n'
    if i == n - 1:
        js += f'    tl.to(S("#{cid}-wrap"), {{ opacity: 0, duration: 1.2, ease: "none" }}, {dur - 1.4:.2f});\n'
    S.append((cid, start, dur, 0.0 if i == 0 else 1.0, markup, stage, js))

# align.py pierde los "¿" iniciales y deja comillas sueltas al partir frases; aquí se corrigen.
_fix = {
    "Cuál te llevas a la cama?": "¿Cuál te llevas a la cama?",
    "Te acuerdas de cuánto deseabas lo que hoy ya tienes?": "¿Te acuerdas de cuánto deseabas lo que hoy ya tienes?",
    "Siempre crees que esta vez sí te va a alcanzar el tiempo. En 1994,": "Siempre crees que esta vez sí te va a alcanzar el tiempo.",
    "unos psicólogos les": "En 1994,",
    "preguntaron a estudiantes cuándo terminarían su tesis.": "unos psicólogos les preguntaron a estudiantes cuándo terminarían su tesis.",
    '"Esta semana sí voy a hacer ejercicio.': '"Esta semana sí voy a hacer ejercicio."',
    '" Lo dices el lunes.': "Lo dices el lunes.",
    '" "Si me siento a comer, entonces dejo el teléfono en otro cuarto.': '"Si me siento a comer, entonces dejo el teléfono en otro cuarto."',
    'entonces me pongo los tenis.': 'entonces me pongo los tenis."',
    '" En 2006, una revisión de noventa y cuatro estudios encontró que este tipo de plan tiene un efecto entre mediano y grande para cumplir metas.': "En 2006, una revisión de noventa y cuatro estudios encontró que este tipo de plan tiene un efecto entre mediano y grande para cumplir metas.",
}
CUES = [(a, b, _fix.get(t, t)) for a, b, t in _T['cues']]
