# L14 · "5 cosas que tu cerebro hace cuando aprendes" · plantilla P6 (lo que dice la ciencia) · estética v2, 30 fps
# Mundo: un llano de noche que amanece poco a poco; lo que aprendes son luces que entran, se van o se quedan.
# Metáforas: el libro que suelta luces (intro), la curva del olvido en el cielo (I), la planta que se riega poco y seguido (II),
# el pozo del que se saca la luz (III), las piedras que apilas tú (IV), la galería de cuadros y la cuesta (V).
# Personaje siempre dentro de x 460–1460, pies en y≈862; nada importante debajo de 880.
import json as _json
_T = _json.load(open('/home/claude/vL14/timing.json'))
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
      const headAt = (x, y, h, hun) => [x + h * (0.012 + 0.03 * (hun || 0)), y - h * (0.915 - 0.03 * (hun || 0))];
      const curve = (x0, y0, x1, y1, bend, n) => { const pts = [], mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - bend; n = n || 40;
        for (let i = 0; i <= n; i++) { const q = i / n, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; pts.push([a * x0 + b * mx + c * x1, a * y0 + b * my + c * y1]); } return pts; };
      const glowLine = (pts, w, col, a, upto) => { if (a <= 0.01 || pts.length < 2) return; const m = Math.max(2, Math.round((upto ?? 1) * (pts.length - 1)) + 1);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; ctx.lineJoin = "round";
        for (const [lw, k] of [[w * 6, 0.08], [w * 2.4, 0.25], [w, 0.85]]) { ctx.strokeStyle = C.rgba(col, a * k); ctx.lineWidth = lw; ctx.beginPath();
          for (let i = 0; i < m && i < pts.length; i++) i ? ctx.lineTo(pts[i][0], pts[i][1]) : ctx.moveTo(pts[i][0], pts[i][1]); ctx.stroke(); }
        ctx.restore(); };
      const node = (x, y, r, col, a) => { if (a <= 0.01) return; C.glow(ctx, x, y, r * 6, col, 0.45 * a); C.glow(ctx, x, y, r * 2.2, col, 0.7 * a);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(C.mixc(col, [255, 250, 240], 0.7), 0.95 * a); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); ctx.restore(); };
      const label = (txt, x, y, size, col, a, garamond, wt) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `${wt || 700} ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      // la mente: red de luz alrededor de la cabeza
      const mind = (hx, hy, R, a, col, seed, nOn) => { if (a <= 0.01) return; const r = C.rng(seed || 7), N = 22, Pp = []; nOn = nOn ?? N;
        for (let i = 0; i < N; i++) { const an = r() * 6.283, d = (0.25 + 0.75 * Math.sqrt(r())) * R; Pp.push([hx + Math.cos(an) * d + Math.sin(T * 0.5 + i) * R * 0.05, hy + Math.sin(an) * d * 0.92 + Math.cos(T * 0.4 + i) * R * 0.05]); }
        C.glow(ctx, hx, hy, R * 1.9, col, 0.14 * a);
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineWidth = 1.6;
        for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) { const d = Math.hypot(Pp[i][0] - Pp[j][0], Pp[i][1] - Pp[j][1]); if (d > R * 0.85) continue;
          const on = Math.min(C.clamp(nOn - i), C.clamp(nOn - j)); if (on <= 0) continue;
          const fl = 0.45 + 0.55 * Math.sin(T * (1.1 + ((i * 7 + j) % 5) * 0.27) + i + j * 0.7); ctx.strokeStyle = C.rgba(col, on * a * 0.55 * fl * (1 - d / (R * 0.85))); ctx.beginPath(); ctx.moveTo(Pp[i][0], Pp[i][1]); ctx.lineTo(Pp[j][0], Pp[j][1]); ctx.stroke(); }
        Pp.forEach((p, i) => { const on = C.clamp(nOn - i); if (on <= 0) return; const fl = 0.5 + 0.5 * Math.sin(T * 2.1 + i * 1.7); ctx.fillStyle = C.rgba(C.mixc(col, [255, 255, 255], 0.4), on * a * (0.45 + 0.55 * fl)); ctx.beginPath(); ctx.arc(p[0], p[1], 1.5 + fl * 1.5, 0, 6.283); ctx.fill(); });
        ctx.restore(); };
      // el fondo común: cielo de noche que amanece, cordillera, arboleda lejana
      const world = (cam, o) => { const dn = o.dawn || 0;
        const top = C.mixc([3, 4, 12], [10, 12, 30], dn), mid = C.mixc(o.mid || [11, 14, 34], [42, 34, 68], dn), hor = C.mixc(o.hor || [34, 38, 70], [140, 94, 108], dn), hor2 = C.mixc(o.hor2 || [58, 60, 96], [232, 152, 118], dn);
        V.sky(ctx, [[0, top], [0.55, mid], [0.8, hor], [1, hor2]], 0, 880);
        D.stars(ctx, T, Math.max(0, 0.9 - dn * 1.2), o.seed || 11, 230, 620, o.rot || 0);
        const [sx, sy] = V.proj(cam, 0.05, o.sunX ?? 1480, o.sunY ?? 900);
        C.glow(ctx, sx, sy, 900, [255, 150, 110], 0.42 * dn);
        if (o.moon) { const [mx, my] = V.proj(cam, 0.05, o.moon[0], o.moon[1]); D.moon(ctx, mx, my, 18, o.moonA ?? 0.8); }
        V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: 840, amp: o.amp || 130, freq: 0.0019, seed: o.seed || 21, col: C.mixc(hor, [24, 26, 48], 0.5), colB: C.mixc(hor, [14, 15, 30], 0.7), rim: hor2, rimA: 0.25 + 0.2 * dn, sunX: sx });
          V.haze(ctx, 836, 90, hor, 0.4); });
        if (o.sun) { V.sun(ctx, sx, sy, 24, o.sun); V.rays(ctx, sx, sy, T, 0.4 * o.sun, { n: 20, col: [255, 200, 150], seed: 6 }); }
        V.camLayer(ctx, cam, 0.4, () => { V.treeline(ctx, { base: 850, col: C.mixc(hor, [7, 8, 15], 0.82), h: o.th || 55, seed: (o.seed || 21) + 5, win: o.win || 0 }); V.haze(ctx, 852, 40, hor, 0.3); if (o.mid4) o.mid4(); });
        return { hor, hor2, sx, sy }; };
      const floor = (o) => { const yG = V.ground(ctx, { y: 866, amp: o.amp ?? 6, seed: o.seed || 4, col: [9, 9, 15], colB: [1, 1, 3], rim: o.rim, rimA: 0.32, sunX: o.sx });
        V.grass(ctx, T, yG, -300, 2200, { n: 140, seed: (o.seed || 4) + 8, h: 15, col: "#040408", skip: o.skip }); return yG; };
      const me = (x, y, h, o) => V.figure(ctx, x, y, h, Object.assign({ t: T, hair: "short", coat: "jacket", build: 1.05, fill: "#030306", rim: [225, 190, 160], rimA: 0.75, light: 1, glow: 0.25, seed: 3.3 }, o));
      const handAt = (x, y, h) => [x + h * 0.2, y - h * 0.6];
      // un libro abierto visto de lado, con las páginas encendidas
      const book = (x, y, s, open, a, lit, tilt) => { if (a <= 0.01) return; ctx.save(); ctx.translate(x, y); ctx.rotate(tilt || -0.35);
        const op = 0.15 + 0.85 * open, p1 = [-s * Math.cos(op * 0.9), -s * Math.sin(op * 0.9) * 0.55], p2 = [s * Math.cos(op * 0.9), -s * Math.sin(op * 0.9) * 0.55];
        ctx.fillStyle = C.rgba([12, 10, 14], a); ctx.beginPath(); ctx.moveTo(0, 4); ctx.lineTo(p1[0], p1[1] + 4); ctx.lineTo(p1[0], p1[1] + 9); ctx.lineTo(0, 9); ctx.lineTo(p2[0], p2[1] + 9); ctx.lineTo(p2[0], p2[1] + 4); ctx.closePath(); ctx.fill();
        ctx.restore(); ctx.save(); ctx.translate(x, y); ctx.rotate(tilt || -0.35);
        glowLine([[p1[0], p1[1]], [0, 0], [p2[0], p2[1]]], 2.4, [255, 222, 170], a * (0.35 + 0.65 * lit));
        ctx.restore(); if (lit > 0.01) C.glow(ctx, x, y - s * 0.3, s * 2.4, [255, 200, 140], 0.35 * lit * a); };
      const stone = (x, y, r, col, a, sh, sd) => { if (a <= 0.01) return; ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = "#08070a"; ctx.shadowColor = C.rgba(col, 0.85); ctx.shadowBlur = 20 * sh;
        ctx.beginPath(); for (let k = 0; k <= 18; k++) { const an = k / 18 * 6.283, rr = r * (1 + 0.13 * V.n1(k * 1.7 + (sd || 0), 4)); const px = x + Math.cos(an) * rr * 1.35, py = y + Math.sin(an) * rr * 0.8; k ? ctx.lineTo(px, py) : ctx.moveTo(px, py); } ctx.fill(); ctx.restore();
        if (sh > 0.01) { C.glow(ctx, x, y, r * 3.2, col, 0.45 * sh * a); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(col, 0.7 * sh * a); ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(x, y - r * 0.12, r * 1.3, r * 0.74, 0, 3.4, 6.0); ctx.stroke(); ctx.restore(); } };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: el libro que suelta luces
ST0 = """
      const dawn = P(25.0, 33.0) * 0.45;
      const cam = { x: K([[-1, -24], [16, 6], [33, 22]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -6], [33, -12]]), z: K([[-1, 1.04], [9, 1.14], [15.6, 1.02], [25, 1.0], [33, 1.06]]), fx: 960, fy: 864 };
      const Wd = world(cam, { dawn, seed: 3, moon: [420, 360], moonA: 0.75 * (1 - dawn), rot: T * 0.003 + P(6.0, 9.6) * 0.25 });
      const fx = 900, fy = 862, fh = 350, read = 1 - P(9.6, 11.0), hun = 0.3 * read, lk = 0.45 * P(15.8, 17.6) * (1 - P(25.6, 27.0));
      const [hx, hy] = headAt(fx, fy, fh, hun);
      const [bx, by] = handAt(fx, fy, fh);
      V.camLayer(ctx, cam, 1.0, () => {
        floor({ seed: 4, rim: Wd.hor2, sx: Wd.sx, skip: (x) => Math.abs(x - fx) < 60 });
        me(fx, fy, fh, { hunch: hun, look: lk, reach: 0.75 * read, reachA: 1.05, pockets: 1 - read });
        // el libro: páginas encendidas; 1.9–2.8 subrayas
        const lit = (0.55 + 0.45 * PL(-1, 0.4, 5.6, 7.0)) * read;
        book(bx, by, 34, read, read, lit, -0.3);
        if (PL(1.9, 2.5, 6.0, 7.0) > 0.01) glowLine([[bx - 24, by - 16], [bx + 6, by - 24]], 2.2, [255, 240, 200], PL(1.9, 2.5, 6.0, 7.0), P(1.9, 2.7));
        // lo que lees sube como luces a tu cabeza (0–5.6)
        const r = C.rng(41);
        for (let i = 0; i < 22; i++) { const t0 = -0.6 + i * 0.25, q = C.eout(C.clamp((T - t0) / 1.4)); if (q <= 0) continue;
          const tx = hx + (r() - 0.5) * 80, ty = hy + (r() - 0.5) * 70, keep = i % 6 === 0;
          // 6.0–9.6: una semana después: casi todas se las lleva el viento
          const go = keep ? 0 : C.eout(C.clamp((T - 6.2 - (i % 7) * 0.4) / 2.6));
          const x = C.lerp(bx, tx, q) + go * (420 + (i % 5) * 90), y = C.lerp(by, ty, q) - Math.sin(q * 3.14) * 40 - go * (120 + (i % 4) * 50) + Math.sin(T * 1.7 + i) * 3;
          node(x, y, 2.6, keep ? [255, 214, 160] : [190, 210, 255], q * (1 - go) * (0.7 + 0.3 * Math.sin(T * 2 + i))); }
        // 10.2–15.4: cómo aprende tu cerebro: la red se enciende
        mind(hx, hy, 70, P(10.6, 13.0) * (1 - 0.4 * P(25.6, 27.4)), C.mixc([150, 185, 255], [255, 214, 170], dawn * 1.6), 13);
      });
      // 16–25: más de cien años de experimentos: una línea del tiempo en el cielo
      const tlA = PL(16.2, 17.4, 25.4, 26.6);
      if (tlA > 0.01) V.camLayer(ctx, cam, 0.7, () => { const y = 420, x0 = 560, x1 = 1380, Y = (yr) => C.lerp(x0, x1, (yr - 1880) / 140);
        glowLine([[x0, y], [x1, y]], 1.4, [170, 200, 255], 0.55 * tlA, P(16.2, 18.4));
        [[1885, 17.6], [1978, 19.4], [2006, 20.6], [2008, 21.6], [2015, 22.8]].forEach(([yr, t0], i) => { const q = P(t0, t0 + 0.6) * tlA;
          node(Y(yr), y, 4, [255, 214, 160], q); label(String(yr), Y(yr), y + (i % 2 ? 34 : -34), 24, [235, 225, 210], 0.85 * q, false, 500); }); });
      // 25.8: cinco luces en arco: las cinco cosas; 29.8: una regresa y se queda
      const COLS = [[190, 205, 255], [150, 230, 170], [120, 200, 255], [255, 190, 120], [255, 140, 110]];
      V.camLayer(ctx, cam, 1.0, () => { for (let i = 0; i < 5; i++) { const q = C.eout(C.clamp((T - 25.9 - i * 0.42) / 1.5)); if (q <= 0) continue;
        const tx = 960 + (i - 2) * 150, ty = 450 + Math.abs(i - 2) * 26, back = C.eout(C.clamp((T - 30.6 - i * 0.15) / 1.6));
        const x = C.lerp(C.lerp(hx, tx, q), hx + (i - 2) * 14, back), y = C.lerp(C.lerp(hy, ty, q) - Math.sin(q * 3.14) * 60, hy + 6, back);
        node(x, y, 6 + Math.sin(T * 2 + i) * 0.8, COLS[i], q * (1 - 0.35 * back)); }
        if (T > 31.8) C.glow(ctx, hx, hy, 90, [255, 214, 160], 0.4 * P(31.8, 33.0)); });
      V.motes(ctx, T, { n: 60, alpha: 0.32, cam: cam, seed: 17, col: [190, 210, 255] });
      V.grade(ctx, { warm: 0.4 * dawn, sun: [Wd.sx, Wd.sy], floorA: 0.6, cool: 0.3 });
"""

# ---------------------------------------------------------------- CH1 olvidar es parte del plan: la curva del olvido en el cielo
ST1 = """
      const dawn = 0.12 + 0.3 * P(36.0, 47.0);
      const cam = { x: K([[-1, 26], [20, 0], [48, -14]]) + Math.sin(T * 0.27) * 3, y: K([[-1, -4], [48, -10]]), z: K([[-1, 1.06], [8, 1.0], [36, 1.0], [48, 1.04]]), fx: 960, fy: 864 };
      // 36.9–42: así funciona la memoria de todos: gente lejana con su lucecita
      const all = PL(36.8, 38.4, 44.0, 46.0);
      const Wd = world(cam, { dawn, seed: 31, hor: [36, 36, 66], th: 46, mid4: () => { if (all <= 0.01) return; const r = C.rng(8);
          for (let i = 0; i < 9; i++) { const x = 200 + i * 190 + r() * 60, h = 70 + r() * 18; V.figure(ctx, x, 850, h, { t: T + i, hair: r() < 0.5 ? "long" : "short", coat: r() < 0.5 ? "long" : "jacket", flip: r() < 0.5, fill: "#0b0c18", rim: [200, 190, 220], rimA: 0.4 * all, seed: i * 1.3 });
            const q = C.clamp((T - 37.0 - i * 0.12) / 0.6) * all; node(x + 2, 850 - h * 0.92, 2.2, [255, 214, 160], q * (0.6 + 0.4 * Math.sin(T * 1.6 + i))); } } });
      const fx = 600, fy = 862, fh = 330, lk = 0.55 * PL(5.8, 7.2, 41.6, 43.0), hun = 0.35 * PL(1.8, 2.8, 5.0, 6.0);
      const [hx, hy] = headAt(fx, fy, fh, hun);
      // la curva: rápida al principio, lenta después (Ebbinghaus); x0..x1 = tiempo, arriba = lo que recuerdas
      const X0 = 700, X1 = 1420, Y0 = 330, Y1 = 560, fc = (q) => Y0 + (Y1 - Y0) * (1 - Math.exp(-5.2 * q)) / (1 - Math.exp(-5.2));
      const pts = []; for (let i = 0; i <= 60; i++) { const q = i / 60; pts.push([C.lerp(X0, X1, q), fc(q)]); }
      const cA = P(20.6, 21.4) * (1 - 0.65 * P(42.6, 44.0)), cQ = P(20.8, 25.2);
      V.camLayer(ctx, cam, 0.75, () => {
        // ejes tenues
        const axA = P(20.2, 21.2) * (1 - P(46, 47.6));
        glowLine([[X0, Y0 - 20], [X0, Y1 + 30]], 1, [170, 190, 240], 0.3 * axA); glowLine([[X0, Y1 + 30], [X1 + 20, Y1 + 30]], 1, [170, 190, 240], 0.3 * axA);
        label("lo que recuerdas", X0 + 10, Y0 - 44, 22, [210, 215, 235], 0.75 * axA * (1 - P(42.4, 43.0)), false, 500); label("tiempo →", X1 - 40, Y1 + 58, 22, [210, 215, 235], 0.75 * axA, false, 500);
        glowLine(pts, 2.6, [255, 196, 140], cA, cQ);
        // 2015: la misma curva otra vez, en azul, encima
        const rA = PL(29.4, 30.4, 41.8, 42.6); const pts2 = pts.map(([x, y]) => [x + 4, y + 7]);
        glowLine(pts2, 1.8, [140, 200, 255], 0.85 * rA, P(30.0, 33.6));
        label("1885", X0 - 70, Y0 + 10, 30, [255, 214, 170], P(6.9, 7.6) * (1 - P(42.6, 43.6)), false, 600);
        label("2015 · Ámsterdam", X0 + 330, Y0 + 30, 26, [170, 210, 255], rA, false, 600);
        // las sílabas sin sentido (13.4–19.4): aparecen y luego se caen por la curva
        const SY = ["DAX", "BOK", "LEF", "ZUP", "WIT", "KEB", "MUR", "SOV", "TIJ", "RAF"];
        SY.forEach((s, i) => { const app = P(13.2 + i * 0.35, 13.9 + i * 0.35); if (app <= 0.01) return;
          const q = (i + 0.5) / SY.length, fall = P(22.0 + q * 3.0, 23.0 + q * 3.0), x0 = C.lerp(X0 + 40, X1 - 40, (i % 5) / 4), y0 = Y0 - 10 + Math.floor(i / 5) * 46;
          const x = C.lerp(x0, C.lerp(X0, X1, q), fall), y = C.lerp(y0, fc(q) + 26, fall) + Math.sin(T * 1.3 + i) * 3;
          label(s, x, y, 26, [235, 228, 215], app * (1 - 0.75 * fall) * (1 - P(28.4, 29.4)), false, 600); });
        // 43–47: toca repasar: cada repaso sube la curva y la siguiente cae más despacio
        const sQ = P(43.0, 47.0), saw = []; if (sQ > 0.001) { const segs = [[0, 0.22, 5.2], [0.22, 0.48, 2.8], [0.48, 1.0, 1.2]];
          segs.forEach(([a, b, k]) => { for (let i = 0; i <= 24; i++) { const q = a + (b - a) * i / 24, d = q - a; saw.push([C.lerp(X0, X1, q), Y0 + (Y1 - Y0) * 0.92 * (1 - Math.exp(-k * d)) / (1 - Math.exp(-5.2))]); } });
          glowLine(saw, 2.8, [255, 226, 170], 0.95, sQ);
          [0.22, 0.48].forEach((q, i) => { const on = P(43.0 + (i + 1) * 1.2, 43.5 + (i + 1) * 1.2); node(C.lerp(X0, X1, q), Y0, 5, [255, 230, 180], on); }); }
      });
      V.camLayer(ctx, cam, 1.0, () => {
        floor({ seed: 7, rim: Wd.hor2, sx: Wd.sx, skip: (x) => Math.abs(x - fx) < 60 });
        me(fx, fy, fh, { hunch: hun, look: lk, pockets: 1 - PL(42.6, 43.6, 60, 61) });
        const pulse = Math.max(PL(43.2, 43.6, 44.0, 44.6), PL(44.4, 44.8, 45.2, 45.8), PL(45.6, 46.0, 46.4, 47.0));
        mind(hx, hy, 62, 0.5 + 0.3 * P(20.6, 22) - 0.3 * P(22.4, 26) + 0.4 * P(43, 45), C.mixc([150, 185, 255], [255, 214, 170], 0.3 + pulse), 17, 22 - 14 * P(22.4, 26.4) + 14 * P(43, 47));
        if (pulse > 0.01) glowLine(curve(hx + 20, hy - 10, X0, Y0, 60, 30), 1.4, [255, 226, 170], 0.6 * pulse);
      });
      V.motes(ctx, T, { n: 60, alpha: 0.3, cam: cam, seed: 19, col: [190, 210, 255] });
      V.grade(ctx, { warm: 0.4 * dawn, sun: [Wd.sx, Wd.sy], floorA: 0.6, cool: 0.3 });
"""

# ---------------------------------------------------------------- CH2 poco y seguido: la planta que se riega
ST2 = """
      // días y noches: 19.9–29.4 pasan tres días; 37.5–42.3 otros tres, rápidos
      const day = Math.max(0, Math.sin(C.clamp((T - 19.6) / 9.9) * 3 * Math.PI)) * (T < 29.6 ? 1 : 0) + Math.max(0, Math.sin(C.clamp((T - 37.4) / 5.0) * 3 * Math.PI)) * (T > 37.4 && T < 42.5 ? 1 : 0);
      const dawn = 0.15 + 0.55 * day + 0.35 * P(43.0, 48.0);
      const cam = { x: K([[-1, -16], [16, 10], [30, 0], [48, 16]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -6], [48, -10]]), z: K([[-1, 1.0], [6, 1.1], [16, 0.98], [30, 1.04], [48, 1.08]]), fx: 960, fy: 864 };
      // 7.7–16: trescientos diecisiete experimentos: luces que se encienden en el llano
      const fld = PL(7.8, 9.0, 16.4, 18.0);
      const Wd = world(cam, { dawn, seed: 52, sunX: 1460, sunY: 880 - 120 * day, sun: 0.7 * day, hor: [34, 40, 66], mid4: () => { if (fld <= 0.01) return; const r = C.rng(317);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 317; i++) { const x = -200 + r() * 2320, y = 842 + r() * r() * 22, q = C.clamp((T - 8.2 - i * 0.022) / 0.5) * fld;
            if (q > 0.01) { ctx.fillStyle = C.rgba([150, 230, 170], 0.95 * q); ctx.beginPath(); ctx.arc(x, y - 14 + (i % 3) * 5, 2.6, 0, 6.283); ctx.fill(); } } ctx.restore(); } });
      if (fld > 0.01) label("317 experimentos", 960, 430, 56, [220, 245, 225], fld, true);
      const fx = 800, fy = 862, fh = 340, px = 1070;
      // cuánto ha crecido la planta y qué tan viva está
      const grow = 0.22 + 0.2 * P(21.0, 22.4) + 0.2 * P(24.2, 25.6) + 0.2 * P(27.4, 28.8) + 0.18 * P(38.4, 41.6);
      const wilt = PL(3.6, 6.6, 20.0, 21.4) * 0.8;
      // la regadera: 0.6–3.2 de golpe (cubeta grande); luego poquito cada día
      const big = PL(0.4, 1.0, 3.0, 3.8), pours = [[20.6, 22.0], [23.8, 25.2], [27.0, 28.4], [38.0, 38.9], [39.6, 40.5], [41.2, 42.1], [45.6, 47.6]];
      let pour = 0; pours.forEach(([a, b]) => pour = Math.max(pour, PL(a, a + 0.4, b - 0.3, b)));
      const hold = Math.max(big, PL(19.8, 20.6, 29.0, 30.0), PL(37.4, 38.0, 42.4, 43.0), PL(45.2, 45.6, 47.8, 48.4));
      const [hx, hy] = headAt(fx, fy, fh, 0.25 * hold);
      V.camLayer(ctx, cam, 1.0, () => {
        const yG = floor({ seed: 9, rim: Wd.hor2, sx: Wd.sx, skip: (x) => Math.abs(x - fx) < 60 || Math.abs(x - px) < 30 });
        // agua de golpe: escurre por el suelo y se va (1.2–6)
        const fl = PL(1.4, 2.2, 4.4, 6.4), spread = P(1.4, 5.0);
        if (fl > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (const dir of [-1, 1]) for (let k = 0; k < 4; k++) { const x0 = px + dir * (30 + spread * (260 + k * 120)); const w = 120 + k * 40;
            ctx.fillStyle = C.rgba([150, 200, 255], 0.22 * fl * (1 - k / 4)); ctx.beginPath(); ctx.ellipse(x0, 868, w, 4 + k, 0, 0, 6.283); ctx.fill(); } ctx.restore(); }
        // la planta de luz
        const sh = fh * 0.9 * grow, lean = 0.5 * wilt + Math.sin(T * 1.1) * 0.03, stem = [];
        for (let i = 0; i <= 20; i++) { const q = i / 20; stem.push([px + Math.sin(q * 1.6) * lean * sh * 0.55 * q + Math.sin(T * 0.9 + q * 2) * 3 * q, 866 - sh * q * (1 - 0.35 * wilt * q)]); }
        const vit = 1 - 0.6 * wilt, gc = C.mixc([110, 150, 110], [150, 240, 170], vit);
        ctx.save(); ctx.strokeStyle = "#050806"; ctx.lineWidth = 6; ctx.beginPath(); stem.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke(); ctx.restore();
        glowLine(stem, 1.8, gc, 0.75 * vit);
        const nL = Math.floor(2 + grow * 12);
        for (let i = 1; i <= nL; i++) { const q = i / (nL + 1), [sx2, sy2] = stem[Math.round(q * 20)], side = i % 2 ? 1 : -1, L = (18 + 26 * (1 - q)) * (0.6 + 0.6 * grow), dr = wilt * 1.2;
          const an = side > 0 ? -0.5 + dr : Math.PI + 0.5 - dr, ex = sx2 + Math.cos(an) * L, ey = sy2 + Math.sin(an) * L * 0.8 + Math.sin(T * 1.4 + i) * 2;
          ctx.save(); ctx.fillStyle = "#050806"; ctx.beginPath(); ctx.moveTo(sx2, sy2); ctx.quadraticCurveTo((sx2 + ex) / 2, (sy2 + ey) / 2 - 10 * side, ex, ey); ctx.quadraticCurveTo((sx2 + ex) / 2, (sy2 + ey) / 2 + 8, sx2, sy2); ctx.fill(); ctx.restore();
          glowLine(curve(sx2, sy2, ex, ey, 8, 10), 1.3, gc, 0.7 * vit); }
        // 43–48: se queda: florece
        const fA = P(44.6, 46.6); if (fA > 0.01) { const [tx, ty] = stem[20]; for (let k = 0; k < 6; k++) { const an = k / 6 * 6.283 + T * 0.2; node(tx + Math.cos(an) * 12, ty + Math.sin(an) * 12, 3.2, [255, 214, 160], fA); } node(tx, ty, 5, [255, 240, 200], fA); }
        // el personaje con la regadera
        me(fx, fy, fh, { hunch: 0.25 * hold, look: 0.3 * PL(7.6, 9.2, 15.8, 17.0), reach: 0.8 * hold, reachA: 1.2, pockets: 1 - hold });
        const [hax, hay] = handAt(fx, fy, fh), tilt = 0.75 * Math.max(pour, big);
        if (hold > 0.01) { ctx.save(); ctx.globalAlpha = hold; ctx.translate(hax + 10, hay + 8); ctx.rotate(tilt);
          const bw = big > 0.01 ? 64 : 46, bh = big > 0.01 ? 54 : 34; ctx.fillStyle = "#07070a"; ctx.beginPath(); ctx.roundRect(-6, -bh / 2, bw, bh, 6); ctx.fill();
          ctx.strokeStyle = "#07070a"; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(bw - 6, -bh / 2 + 8); ctx.lineTo(bw + 40, -bh / 2 - 14); ctx.stroke();
          ctx.strokeStyle = C.rgba([255, 200, 150], 0.6); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(-6, -bh / 2); ctx.lineTo(bw - 6, -bh / 2); ctx.stroke(); ctx.restore();
          const ang = tilt, sxp = hax + 10 + Math.cos(ang) * (bw + 40) - Math.sin(ang) * (-bh / 2 - 14), syp = hay + 8 + Math.sin(ang) * (bw + 40) + Math.cos(ang) * (-bh / 2 - 14);
          const amt = big > 0.01 ? big : pour; if (amt > 0.05) { const r = C.rng(Math.floor(T * 30)); ctx.save(); ctx.globalCompositeOperation = "lighter";
            const n = big > 0.01 ? 70 : 12; for (let i = 0; i < n; i++) { const f = r(), x = C.lerp(sxp, px + (r() - 0.5) * (big > 0.01 ? 80 : 14), f) + (r() - 0.5) * 6, y = C.lerp(syp, 866 - sh * 0.2, f * f);
              ctx.fillStyle = C.rgba([170, 210, 255], 0.55 * amt); ctx.beginPath(); ctx.arc(x, y, big > 0.01 ? 2.6 : 1.8, 0, 6.283); ctx.fill(); } ctx.restore(); } }
        mind(hx, hy, 56, 0.5 + 0.3 * grow, C.mixc([150, 185, 255], [255, 214, 170], 0.4 + dawn * 0.5), 23, 8 + 14 * grow);
        // 30.4–36.4: un idioma, un instrumento, tu trabajo: tres brotes más a lo lejos
        const tri = PL(31.6, 32.6, 42.8, 44.0); if (tri > 0.01) [[640, "un idioma", 31.6], [1280, "un instrumento", 33.0], [1420, "tu trabajo", 34.6]].forEach(([x, s, t0], i) => { const q = P(t0, t0 + 0.8) * tri;
          glowLine([[x, 866], [x + 3, 866 - 70 * q]], 1.4, [150, 240, 170], q); node(x + 3, 866 - 70 * q, 3, [190, 255, 200], q); label(s, x, 760 - (i === 2 ? 50 : 0), 24, [215, 240, 220], q, false, 500); });
      });
      // 37.5–42.3: tres repasos cortos
      const tr = PL(37.6, 38.4, 42.6, 43.4); if (tr > 0.01) ["día 1", "día 3", "día 7"].forEach((s, i) => label(s, 790 + i * 170, 420, 34, [210, 225, 255], tr * P(38.0 + i * 1.6, 38.6 + i * 1.6), false, 600));
      V.motes(ctx, T, { n: 50, alpha: 0.3, cam: cam, seed: 21, col: [200, 220, 255] });
      V.grade(ctx, { warm: 0.45 * dawn, sun: [Wd.sx, Wd.sy], floorA: 0.6, cool: 0.3 * (1 - day) });
"""

# ---------------------------------------------------------------- CH3 cierra el libro: dos columnas de luz y el pozo
ST3 = """
      const dawn = 0.2 + 0.3 * P(34.0, 48.0);
      const cam = { x: K([[-1, -10], [18, 0], [33.4, 0], [38, 40], [48, 50]]) + Math.sin(T * 0.28) * 3, y: K([[-1, -6], [48, -10]]), z: K([[-1, 1.1], [6.4, 1.1], [9, 0.98], [33, 0.98], [38, 1.04], [48, 1.08]]), fx: 960, fy: 864 };
      const Wd = world(cam, { dawn, seed: 64, hor: [38, 36, 70] });
      const fx = 900, fy = 862, fh = 340, read = PL(-1, -0.5, 6.0, 7.0) + PL(13.6, 14.4, 19.6, 20.4) * 0, lk = 0.45 * PL(39.6, 41.0, 44.2, 45.4);
      const pull = PL(34.0, 34.6, 47.6, 48.4), WX = 1230;
      const [hx, hy] = headAt(fx, fy, fh, 0.3 * read);
      // las dos columnas: releer (izquierda) y recordar (derecha)
      const barA = PL(12.6, 13.8, 32.6, 33.6), five = P(20.4, 21.6), week = P(24.6, 26.2);
      const hL = barA * (five * C.lerp(0.81, 0.40, week)), hR = barA * (five * C.lerp(0.75, 0.61, week));
      V.camLayer(ctx, cam, 0.85, () => { if (barA <= 0.01) return; const base = 800, MH = 400;
        const bar = (x, h, col, name, pct, q) => { ctx.save(); const g = ctx.createLinearGradient(0, base - MH * h, 0, base); g.addColorStop(0, C.rgba(col, 0.75 * barA)); g.addColorStop(1, C.rgba(col, 0.12 * barA));
          ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = g; ctx.fillRect(x - 42, base - MH * h, 84, MH * h); ctx.restore(); glowLine([[x - 42, base - MH * h], [x + 42, base - MH * h]], 2, col, barA);
          label(name, x, base + 34, 28, [230, 230, 240], barA * q, false, 600); if (pct) label(pct, x, base - MH * h - 34, 38, col, barA * week, false, 700); };
        bar(560, hL, [190, 200, 235], "releer", "40%", P(13.8, 14.8)); bar(1360, hR, [255, 206, 140], "recordar", "61%", P(16.0, 17.0));
        label("5 minutos después", 960, 400, 40, [235, 235, 245], PL(20.4, 21.2, 24.2, 24.8), true);
        label("una semana después", 960, 400, 44, [255, 232, 200], PL(24.8, 25.6, 33.2, 34.2), true); });
      if (PL(6.8, 7.6, 12.2, 13.0) > 0.01) label("2006", 960, 420, 72, [255, 226, 190], PL(6.8, 7.6, 12.2, 13.0), true);
      V.camLayer(ctx, cam, 1.0, () => {
        floor({ seed: 13, rim: Wd.hor2, sx: Wd.sx, skip: (x) => Math.abs(x - fx) < 60 || Math.abs(x - WX) < 110 });
        // el pozo (aparece al girar la cámara, 33–48)
        const wA = P(33.4, 34.8);
        if (wA > 0.01) { ctx.save(); ctx.globalAlpha = wA; ctx.fillStyle = "#0a0a10"; ctx.beginPath(); ctx.ellipse(WX, 800, 96, 20, 0, 0, 6.283); ctx.fill(); ctx.fillRect(WX - 96, 800, 192, 66);
          ctx.fillStyle = "#050508"; ctx.beginPath(); ctx.ellipse(WX, 800, 80, 14, 0, 0, 6.283); ctx.fill();
          ctx.strokeStyle = "rgba(255,200,150,0.35)"; ctx.lineWidth = 1.5; for (let r = 0; r < 3; r++) { ctx.beginPath(); ctx.moveTo(WX - 96, 822 + r * 20); ctx.lineTo(WX + 96, 822 + r * 20); ctx.stroke(); }
          ctx.fillStyle = "#07070b"; ctx.fillRect(WX - 92, 590, 12, 212); ctx.fillRect(WX + 80, 590, 12, 212); ctx.fillRect(WX - 104, 584, 208, 12); ctx.restore();
          // la cuerda y la cubeta: sacar es lo que fortalece
          const up = P(34.4, 37.8) * (1 - P(46.0, 47.6) * 0) , by2 = C.lerp(840, 690, up);
          ctx.save(); ctx.globalAlpha = wA; ctx.strokeStyle = "#1a1612"; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(WX, 590); ctx.lineTo(WX, by2 - 20); ctx.stroke(); ctx.restore();
          const lit = P(35.0, 38.2) + 0.3 * P(45.0, 47.0);
          if (up > 0.02 || by2 < 800) { ctx.save(); ctx.globalAlpha = wA; ctx.fillStyle = "#0b0a0e"; ctx.beginPath(); ctx.moveTo(WX - 26, by2 - 20); ctx.lineTo(WX + 26, by2 - 20); ctx.lineTo(WX + 20, by2 + 14); ctx.lineTo(WX - 20, by2 + 14); ctx.closePath(); ctx.fill(); ctx.restore(); }
          node(WX, by2 - 24, 8, [255, 214, 160], wA * lit * (0.85 + 0.15 * Math.sin(T * 3)));
          glowLine([[WX, 590], [WX, by2 - 20]], 1.2, [255, 214, 160], 0.5 * lit * wA);
          // el hilo de luz del pozo a tu cabeza
          glowLine(curve(WX, by2 - 24, hx + 14, hy, 80, 30), 1.6, [255, 214, 160], 0.7 * P(36.4, 38.2) * wA, P(36.4, 38.2)); }
        me(fx, fy, fh, { hunch: 0.3 * read, look: lk, reach: Math.max(0.75 * read, 0.75 * PL(39.0, 39.4, 41.0, 42.0)), reachA: 1.05, pockets: (1 - read) * (1 - PL(38.6, 39.2, 42.0, 43.0)) * (1 - pull * 0) });
        const [bx, by] = handAt(fx, fy, fh), bk = Math.max(read, PL(39.0, 39.4, 41.0, 42.0));
        // 0–6: las páginas brillan demasiado (familiaridad); 4.4–5.9 la sensación engaña: el brillo se vacía
        const fam = PL(-1, 0.4, 4.4, 5.8); book(bx, by, 34, read > 0.01 ? 1 : 1 - P(39.4, 40.2), bk, fam + 0.25 * (1 - fam), -0.3);
        if (T > 4.2 && T < 6.6) { const q = P(4.4, 6.2); for (let i = 0; i < 8; i++) { const an = i / 8 * 6.283; node(bx + Math.cos(an) * (30 + q * 120), by - 20 + Math.sin(an) * (20 + q * 80), 2, [255, 220, 170], 0.6 * (1 - q)); } }
        // 39.4–44: cierra el libro, pregúntate qué recuerdas: la red se enciende sola
        const rec = P(40.2, 43.0);
        mind(hx, hy, 60, 0.45 + 0.5 * rec + 0.2 * P(36.4, 38.2), C.mixc([150, 185, 255], [255, 214, 170], 0.3 + 0.6 * rec), 29, 9 + 13 * Math.max(rec, P(36.4, 38.2)));
      });
      V.motes(ctx, T, { n: 55, alpha: 0.3, cam: cam, seed: 23, col: [200, 215, 255] });
      V.grade(ctx, { warm: 0.4 * dawn, sun: [Wd.sx, Wd.sy], floorA: 0.6, cool: 0.3 });
"""

# ---------------------------------------------------------------- CH4 lo que construyes tú: las piedras que apilas
ST4 = """
      const dawn = 0.25 + 0.35 * P(33.0, 50.0);
      const cam = { x: K([[-1, 30], [12, 0], [33, 0], [50, 20]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -6], [50, -12]]), z: K([[-1, 1.02], [7, 1.08], [13, 0.98], [33, 1.0], [50, 1.06]]), fx: 960, fy: 864 };
      const Wd = world(cam, { dawn, seed: 77, hor: [40, 38, 66], amp: 150 });
      const fx = 780, fy = 862, fh = 340, giver = PL(-1, -0.4, 4.6, 6.0), CX = 1080;
      const bend = PL(4.0, 4.6, 6.2, 7.0), build = PL(33.2, 34.0, 46.4, 47.4);
      const [hx, hy] = headAt(fx, fy, fh, 0.6 * bend);
      // las palabras: "rápido — veloz" (leídas) y "rápido — v_____" (que tú completas)
      const w1 = PL(13.4, 14.2, 44.0, 45.0), w2 = PL(18.8, 19.6, 44.0, 45.0), fill = C.clamp((T - 24.0) / 1.8), dim1 = P(27.6, 29.6);
      if (w1 > 0.01) { label("rápido  —  veloz", 960, 380, 54, [215, 220, 235], w1 * (1 - 0.65 * dim1), true); label("leída", 1260, 382, 22, [200, 205, 225], w1 * (1 - 0.65 * dim1) * P(14.2, 15.0), false, 500); }
      if (w2 > 0.01) { const word = "veloz", shown = "v" + word.slice(1, 1 + Math.floor(fill * 4.999)) + "_".repeat(Math.max(0, 4 - Math.floor(fill * 4.999)));
        label("rápido  —  " + shown, 960, 470, 54, [255, 226, 180], w2 * (0.85 + 0.15 * P(26.8, 28.4)), true); label("sinónimo", 960, 524, 22, [235, 215, 190], w2 * (1 - P(26.4, 27.2)), false, 500);
        if (fill > 0.98) C.glow(ctx, 1040, 470, 160, [255, 200, 140], 0.25 * w2 * P(27.0, 29.0)); label("generada", 1290, 472, 22, [255, 220, 180], w2 * P(27.4, 28.4), false, 500); }
      if (PL(8.2, 9.0, 12.6, 13.4) > 0.01) label("1978", 960, 420, 72, [255, 226, 190], PL(8.2, 9.0, 12.6, 13.4), true);
      V.camLayer(ctx, cam, 1.0, () => {
        floor({ seed: 17, rim: Wd.hor2, sx: Wd.sx, skip: (x) => Math.abs(x - fx) < 60 || Math.abs(x - CX) < 90 });
        // alguien te da la respuesta: una piedra que brilla y se apaga
        if (giver > 0.01) { V.figure(ctx, 1260, 862, 300, { t: T, flip: true, hair: "long", coat: "long", fill: "#06060a", rim: [200, 190, 220], rimA: 0.55 * giver, reach: 0.8 * PL(-1, 0.0, 1.6, 2.4), reachA: 1.3, seed: 8.1 }); }
        const gq = C.eout(C.clamp((T - 0.4) / 1.3)), gx = C.lerp(1200, 850, gq), gy = C.lerp(700, 680, gq) - Math.sin(gq * 3.14) * 50, gFade = P(2.0, 3.6);
        if (T < 9) stone(C.lerp(gx, 880, P(3.0, 4.4)), C.lerp(gy, 858, P(3.0, 4.4)), 13, [180, 200, 255], 1 - P(8.0, 9.0), (1 - gFade) * 1, 2);
        // 4–7.8: la encuentras tú: una piedra del suelo se enciende y se queda
        const own = P(4.4, 5.6), ox = C.lerp(860, CX, P(33.6, 35.0)), oy = C.lerp(858, 852, P(33.6, 35.0));
        // el montón (cairn) que construyes: 33.6–46
        const ST = [[CX, 852, 26, 33.6], [CX + 4, 814, 22, 36.0], [CX - 3, 781, 19, 38.2], [CX + 2, 752, 16, 40.4], [CX, 727, 13, 42.4], [CX + 1, 706, 10, 44.0]];
        stone(ox, oy, 26, [255, 206, 140], own, own * (0.8 + 0.2 * Math.sin(T * 2)), 5);
        for (let i = 1; i < ST.length; i++) { const [x, y, r, t0] = ST[i], q = C.eout(C.clamp((T - t0) / 1.0)); if (q <= 0) continue;
          stone(C.lerp(fx + 120, x, q), C.lerp(700, y, q) - Math.sin(q * 3.14) * 40, r, [255, 206, 140], q, q * (0.7 + 0.3 * Math.sin(T * 1.7 + i)), 5 + i * 3); }
        const pickN = [36.0, 38.2, 40.4, 42.4, 44.0].filter((t0) => T > t0 - 1.2 && T < t0).length;
        me(fx, fy, fh, { hunch: 0.6 * bend + 0.35 * (pickN ? 1 : 0) * build, look: 0.3 * PL(12.8, 14.0, 30.0, 32.0), reach: 0.7 * Math.max(PL(-0.6, 0.2, 1.6, 2.4), build * 0.6), reachA: 1.25, pockets: 1 - Math.max(PL(-0.6, 0.2, 2.6, 3.4), build), seed: 3.3 });
        mind(hx, hy, 58, 0.45 + 0.3 * own + 0.3 * P(40, 46), C.mixc([150, 185, 255], [255, 214, 170], 0.3 + 0.5 * own), 31, 6 + 8 * own + 8 * P(33.6, 44.6));
        if (own > 0.01) glowLine(curve(hx + 12, hy, ox, oy - 20, -40, 30), 1.2, [255, 206, 140], 0.4 * own * (1 - 0.6 * P(8, 10)) + 0.35 * build);
      });
      V.motes(ctx, T, { n: 55, alpha: 0.3, cam: cam, seed: 25, col: [210, 215, 255] });
      V.grade(ctx, { warm: 0.45 * dawn, sun: [Wd.sx, Wd.sy], floorA: 0.6, cool: 0.28 });
"""

# ---------------------------------------------------------------- CH5 si cuesta, está funcionando: la galería y la cuesta
ST5 = """
      const dawn = 0.3 + 0.55 * P(44.0, 52.0);
      const cam = { x: K([[-1, -20], [6, 0], [31, 0], [36, 30], [52, 50]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -6], [31, -8], [40, -30], [52, -40]]), z: K([[-1, 1.08], [6, 1.0], [31, 1.0], [38, 1.06], [52, 1.1]]), fx: 960, fy: 864 };
      const Wd = world(cam, { dawn, seed: 88, hor: [42, 38, 70], sun: 0.6 * P(46.0, 51.0), sunX: 1360, sunY: 860 - 60 * P(46, 52) });
      // la cuesta: el suelo sube hacia la derecha; el personaje sube contra el viento (0–5, 32–46)
      const slope = (x) => 866 - Math.max(0, x - 700) * 0.32;
      const climb = C.clamp((T - 32.0) / 14.0) * 1.0, fx = 760 + 330 * C.ease(climb), fy = slope(fx) - 4, fh = 330;
      const hard = PL(-1, 0, 5.4, 6.4) + PL(32.0, 33.0, 46.4, 47.6);
      const [hx, hy] = headAt(fx, fy, fh, 0.45 * hard);
      // la galería: 12 cuadros de 4 pintores; primero agrupados, luego mezclados
      const gA = PL(6.4, 7.6, 24.8, 25.6), mixq = P(15.4, 17.6), PC = [[255, 150, 110], [130, 190, 255], [170, 235, 150], [230, 170, 255]];
      V.camLayer(ctx, cam, 0.8, () => { if (gA <= 0.01) return; const order = [0, 4, 8, 1, 5, 9, 2, 6, 10, 3, 7, 11];
        for (let i = 0; i < 12; i++) { const art = Math.floor(i / 3), slotA = i, slotB = order.indexOf(i), sa = [slotA % 6, Math.floor(slotA / 6)], sb = [slotB % 6, Math.floor(slotB / 6)];
          const q = C.ease(C.clamp((T - 15.4 - (i % 6) * 0.12) / 1.6)), cx = C.lerp(sa[0], sb[0], q), cy = C.lerp(sa[1], sb[1], q) - Math.sin(q * 3.14) * 0.3 * (i % 2 ? 1 : -1);
          const x = 610 + cx * 140, y = 330 + cy * 100, app = C.clamp((T - 6.6 - i * 0.18) / 0.6) * gA, col = PC[art];
          if (app <= 0.01) continue; ctx.save(); ctx.globalAlpha = app; ctx.fillStyle = "#08080c"; ctx.fillRect(x - 52, y - 38, 104, 76);
          const r = C.rng(i * 7 + 3); ctx.globalCompositeOperation = "lighter"; for (let k = 0; k < 5; k++) { ctx.fillStyle = C.rgba(C.mixc(col, [255, 255, 255], r() * 0.3), 0.28 + 0.2 * r()); ctx.beginPath(); ctx.ellipse(x - 34 + r() * 68, y - 22 + r() * 44, 8 + r() * 16, 6 + r() * 10, r() * 3, 0, 6.283); ctx.fill(); }
          ctx.restore(); ctx.save(); ctx.globalAlpha = app; ctx.strokeStyle = C.rgba(col, 0.8); ctx.lineWidth = 2; ctx.strokeRect(x - 52, y - 38, 104, 76); ctx.restore(); }
        label(mixq < 0.5 ? "seguidas" : "mezcladas", 960, 255, 30, [235, 235, 245], gA * Math.max(PL(12.8, 13.6, 15.0, 15.6), PL(15.8, 16.4, 18.4, 19.0)), false, 600);
        // 19–25: una pintura nueva: ¿de quién es?
        const nq = PL(19.0, 19.8, 25.2, 26.0), ok = P(22.8, 23.8); if (nq > 0.01) { const x = 960, y = 640; ctx.save(); ctx.globalAlpha = nq; ctx.fillStyle = "#08080c"; ctx.fillRect(x - 60, y - 44, 120, 88);
          ctx.strokeStyle = C.rgba(C.mixc([230, 230, 240], PC[1], ok), 0.9); ctx.lineWidth = 2.5; ctx.strokeRect(x - 60, y - 44, 120, 88); ctx.restore();
          label(ok > 0.5 ? "✓" : "?", x, y, 48, C.mixc([235, 235, 245], PC[1], ok), nq, false, 700); if (ok > 0.01) C.glow(ctx, x, y, 140, PC[1], 0.4 * ok * nq); } });
      // 25.5–31: 78 %
      const pA = PL(25.6, 26.4, 31.0, 32.0); if (pA > 0.01) { label("78%", 960, 420, 120, [255, 214, 170], pA, true); label("creyó que verlas seguidas era igual o mejor", 960, 510, 28, [230, 228, 240], pA * P(26.4, 27.4), false, 500); }
      // 32–40: dificultades deseables
      if (PL(33.0, 34.0, 39.6, 40.6) > 0.01) label("dificultades deseables", 960, 400, 60, [255, 226, 190], PL(33.0, 34.0, 39.6, 40.6), true);
      V.camLayer(ctx, cam, 1.0, () => {
        // la cuesta
        ctx.save(); const g = ctx.createLinearGradient(0, 640, 0, 1080); g.addColorStop(0, "rgb(9,9,15)"); g.addColorStop(1, "rgb(1,1,3)"); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-400, 1200);
        for (let x = -400; x <= 2400; x += 20) ctx.lineTo(x, slope(x) + 4 * V.fbm(x * 0.01, 3, 3)); ctx.lineTo(2400, 1200); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = C.rgba(Wd.hor2, 0.35); ctx.lineWidth = 1.5; ctx.beginPath(); for (let x = -400; x <= 2400; x += 20) { const y = slope(x) + 4 * V.fbm(x * 0.01, 3, 3); x > -400 ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); ctx.restore();
        V.grass(ctx, T, (x) => slope(x) + 2, -300, 2200, { n: 120, seed: 30, h: 14, col: "#040408", skip: (x) => Math.abs(x - fx) < 50 });
        // huellas de luz: brillan más donde costó
        for (let k = 0; k < 14; k++) { const x = 760 + k * 24, q = C.clamp((fx - x) / 20); if (q <= 0 || climb <= 0) continue; node(x, slope(x) - 2, 2.2, [255, 214, 160], q * (0.4 + 0.6 * C.clamp((x - 700) / 330)) * (0.8 + 0.2 * Math.sin(T * 2 + k))); }
        // viento en contra
        const wnd = hard; if (wnd > 0.01) { const r = C.rng(5); ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 26; i++) { const y = 420 + r() * 420, sp = 300 + r() * 300, x = 2000 - ((T * sp + r() * 2400) % 2400);
          ctx.strokeStyle = C.rgba([200, 215, 255], 0.12 * wnd); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 60 + r() * 60, y - 4); ctx.stroke(); } ctx.restore(); }
        const walking = T > 32.0 && T < 46.0;
        me(fx, fy, fh, { hunch: 0.45 * hard, lean: 0.12 * hard, look: 0.5 * P(46.6, 48.4), walk: walking ? (fx - 760) / (fh / 180 * 22.3) : null, pockets: walking ? 0 : (1 - hard) * (1 - P(46.6, 48.0)), wind: 1 + 1.5 * hard });
        // 40.8–45.7: errores (chispas rojas) que se vuelven luz dorada en tu cabeza
        const er = PL(40.8, 41.6, 45.8, 46.8); const r2 = C.rng(9);
        for (let i = 0; i < 10; i++) { const t0 = 40.8 + i * 0.35, q = C.clamp((T - t0) / 1.2); if (q <= 0 || er <= 0.01) continue; const sx = hx + (r2() - 0.5) * 220, sy = hy - 60 - r2() * 120;
          node(C.lerp(sx, hx + (r2() - 0.5) * 60, C.ease(q)), C.lerp(sy, hy + (r2() - 0.5) * 50, C.ease(q)), 2.6, C.mixc([255, 90, 70], [255, 214, 150], q), er); }
        mind(hx, hy, 60, 0.5 + 0.5 * P(41.0, 45.0), C.mixc([150, 185, 255], [255, 214, 170], 0.3 + 0.6 * P(41, 46)), 37, 10 + 12 * P(32, 46));
      });
      V.motes(ctx, T, { n: 55, alpha: 0.32, cam: cam, seed: 27, col: [210, 215, 255] });
      V.grade(ctx, { warm: 0.5 * dawn, sun: [Wd.sx, Wd.sy], floorA: 0.6, cool: 0.25 });
"""

# ---------------------------------------------------------------- CH6 cierre: las cinco luces y el amanecer
ST6 = """
      const dawn = 0.45 + 0.55 * P(20.0, 36.0);
      const cam = { x: K([[-1, 0], [28, 10], [38, 30]]) + Math.sin(T * 0.3) * 3, y: K([[-1, -8], [38, -16]]), z: K([[-1, 1.0], [14, 1.04], [28, 1.08], [38, 1.0]]), fx: 960, fy: 864 };
      const Wd = world(cam, { dawn, seed: 95, sun: 0.3 + 0.7 * P(26.0, 36.0), sunX: 1240, sunY: 870 - 110 * P(22, 38), hor: [44, 40, 72] });
      const walkQ = C.clamp((T - 29.2) / 8.0), fx = 880 + 120 * walkQ, fy = 862, fh = 340;
      const [hx, hy] = headAt(fx, fy, fh, 0);
      const COLS = [[190, 205, 255], [150, 230, 170], [120, 200, 255], [255, 190, 120], [255, 140, 110]];
      const NAMES = ["olvidar", "poco y seguido", "recordar", "construir", "lo que cuesta"], TS = [0.0, 2.4, 5.9, 8.9, 11.7];
      // aves al amanecer
      V.camLayer(ctx, cam, 0.5, () => { for (let i = 0; i < 6; i++) { const q = (T - 30 - i * 0.6) / 9; if (q < 0 || q > 1) continue; const x = 600 + q * 900 + i * 30, y = 440 - q * 120 + Math.sin(i) * 30;
        V.bird(ctx, x, y, 0.7, T * 6 + i, { col: "#06060a", vx: 3.3, vy: -0.5 }); } });
      V.camLayer(ctx, cam, 1.0, () => {
        floor({ seed: 23, rim: Wd.hor2, sx: Wd.sx, skip: (x) => Math.abs(x - fx) < 60 });
        const walking = T > 29.2 && T < 37.2;
        me(fx, fy, fh, { look: 0.45 * PL(15.6, 17.4, 29.0, 30.0) + 0.2 * P(33.4, 35.0), walk: walking ? (fx - 880) / (fh / 180 * 22.3) : null, pockets: walking ? 0 : 1, rim: [255, 200, 160] });
        // las cinco luces, una por cada idea (0–14.5)
        for (let i = 0; i < 5; i++) { const app = P(TS[i], TS[i] + 0.8), inn = C.eout(C.clamp((T - 22.4 - i * 0.3) / 2.0)), out = C.eout(C.clamp((T - 25.6 - i * 0.25) / 1.6)) * (1 - P(28.6, 30.0));
          const tx = 960 + (i - 2) * 170, ty = 470 + Math.abs(i - 2) * 30, x = C.lerp(C.lerp(tx, hx, inn), tx, out), y = C.lerp(C.lerp(ty, hy, inn), ty, out);
          node(x, y, 7 + Math.sin(T * 2 + i), COLS[i], app * (1 - 0.85 * inn * (1 - out))); label(NAMES[i], tx, ty - 44, 24, [235, 232, 240], app * (1 - inn) * (1 - P(20.0, 21.4)), false, 500);
          // 25–28: vuelves a buscar: hilos de tu cabeza a cada luz
          if (out > 0.01) glowLine(curve(hx, hy, x, y, 40, 24), 1.3, COLS[i], 0.55 * out, out); }
        mind(hx, hy, 66, 0.45 + 0.4 * P(15.6, 18.0) + 0.2 * P(22.4, 25.0), C.mixc([170, 190, 255], [255, 214, 170], dawn), 41);
      });
      V.motes(ctx, T, { n: 60, alpha: 0.35, cam: cam, seed: 29, col: [255, 226, 190] });
      V.grade(ctx, { warm: 0.55 * dawn, sun: [Wd.sx, Wd.sy], floorA: 0.6, cool: 0.2 });
      const av = PL(37.7, 38.3, 40.4, 40.9);
      if (av > 0.01) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = "400 26px Inter, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.shadowColor = "rgba(0,0,0,0.95)"; ctx.shadowBlur = 12;
        ctx.fillStyle = C.rgba([255, 255, 255], 0.7 * av); ctx.fillText("Contenido educativo. No sustituye la orientación de un profesional.", 960, 860); ctx.restore(); }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]
END_FADE = 37.4

TITLES = {
    0: [("5 cosas que tu cerebro<br>hace cuando aprendes", 1.0, 8.8, "font-size:92px", "kick", "QUIET MIND")],
    1: [("I · Olvidar es parte del plan", 0.0, 7.0, "font-size:82px; color:#e6ecff", None, None),
        ("Olvidar no es fallar.<br>Es la señal de que toca repasar.", 42.9, None, "font-size:80px; color:#ffe6c4", None, None)],
    2: [("II · Poco y seguido", 0.0, 7.0, "font-size:84px; color:#e3f7e6", None, None),
        ("Lo que aprendes poco a poco,<br>se queda.", 43.0, None, "font-size:86px; color:#ffe9c8", None, None)],
    3: [("III · Cierra el libro", 0.0, 7.0, "font-size:84px; color:#ffe9cc", None, None),
        ("No aprendes cuando relees.<br>Aprendes cuando intentas recordar.", 44.9, None, "font-size:76px; color:#ffe6c4", None, None)],
    4: [("IV · Lo que construyes tú", 0.0, 7.0, "font-size:82px; color:#ffe2c8", None, None),
        ("Lo que te dan, se olvida.<br>Lo que construyes tú, se queda.", 46.9, None, "font-size:78px; color:#ffe6c4", None, None)],
    5: [("V · Si cuesta, está funcionando", 0.0, 7.0, "font-size:80px; color:#ffe0d2", None, None),
        ("Si cuesta,<br>está funcionando.", 46.7, None, "font-size:92px; color:#ffe6c4", None, None)],
    6: [("No naciste sabiendo.", 33.4, 35.2, "font-size:92px; color:#fff1de", None, None),
        ("Pero tu cerebro nació<br>sabiendo aprender.", 35.4, None, "font-size:92px; color:#fff1de", "kick", "QUIET MIND")],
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
        else: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {max(a + off + 3.0, dur - 1.4):.2f});\n' if i < n - 1 else f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {END_FADE + off:.2f});\n'
        if kk:
            markup += f'    <div id="{cid}-k{j}" class="kick hbt" style="top:62px;">{ktxt}</div>\n'
            js += f'    tl.fromTo("#{cid}-k{j}", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "none" }}, {a + off + 0.6:.2f});\n'
            if b is not None: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {b + off:.2f});\n'
            elif i == n - 1: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {END_FADE + off:.2f});\n'
    if i == n - 1:
        js += f'    tl.to(S("#{cid}-wrap"), {{ opacity: 0, duration: 1.2, ease: "none" }}, {dur - 1.4:.2f});\n'
    S.append((cid, start, dur, 0.0 if i == 0 else 1.0, markup, stage, js))

# align.py pierde los "¿" iniciales y a veces junta el final de una frase con el inicio de otra; aquí se corrige.
_fix = {
    "Te suena?": "¿Te suena?",
}
_split = {  # una cue que trae dos frases → se parte en dos (texto1, texto2, fracción del tiempo para la primera)
    "y se te queda. En 1978,": ("y se te queda.", "En 1978,", 0.5),
    "Muchas veces es al revés. En 2008,": ("Muchas veces es al revés.", "En 2008,", 0.62),
}
CUES = []
for a, b, t in _T['cues']:
    if t in _split:
        t1, t2, f = _split[t]; m = round(a + (b - a) * f, 2)
        CUES += [(a, m, t1), (m, b, t2)]
    else:
        CUES.append((a, b, _fix.get(t, t)))
