# L12 · "Lo que nadie te dijo de Sísifo" · plantilla P3 (la fábula, otra vez) · estética v2, 30 fps
# Mundo: grabado antiguo (aguafuerte) con luz cálida: una colina enorme en un valle de penumbra, el hombre que empuja
# la piedra (V.figure con brazos al frente: opción `reach`, agregada a cine_v2.js en L12), polvo, sudor, cadenas de luz,
# y el amanecer que llega al final. Rayado de grabado y marco de doble línea en todo el video.
# Personaje y piedra siempre dentro de x 460–1460, pies en y≈864.
# Fuentes: Homero, Odisea XI 593–600; Ferécides (vía la nota de Weir Smyth a Esquilo); Teognis 702–703; Camus, El mito de Sísifo (1942). Ver fuentes.md.
import json as _json
_T = _json.load(open('/home/claude/vL12/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, A = window.AVE, V = window.V2, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const PL = (a, b, c, d) => P(a, b) * (1 - P(c, d));
      const K = (k) => D.keys(k, T);
      const hsh = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
      const label = (txt, x, y, size, col, a, garamond, sp) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; if (!garamond) ctx.letterSpacing = (sp ?? 0.22) + "em"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${Math.min(1, a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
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
      // ---- la colina: perfil suave con cima redondeada. y = y0 - altura(x)
      const mkHill = (o) => Object.assign({ xc: 2400, h: 650, s: 0.27, r: 140, y0: 900, seed: 11 }, o || {});
      const hy = (HL, x) => { const u = x - HL.xc, hh = Math.max(0, HL.h - HL.s * (Math.sqrt(u * u + HL.r * HL.r) - HL.r)); return HL.y0 - hh + 9 * V.fbm(x * 0.006, HL.seed, 3) * Math.min(1, hh / 60); };
      const drawHill = (HL, cTop, cBot, rim, rimA, sunX) => { const x0 = HL.x0 ?? -1600, x1 = HL.x1 ?? 6000, pts = [];
        ctx.save(); ctx.beginPath(); ctx.moveTo(x0, 2600); for (let x = x0; x <= x1; x += 10) { const y = hy(HL, x); pts.push([x, y]); ctx.lineTo(x, y); } ctx.lineTo(x1, 2600); ctx.closePath();
        const g = ctx.createLinearGradient(0, HL.y0 - HL.h, 0, HL.y0 + 300); g.addColorStop(0, C.rgba(cTop, 1)); g.addColorStop(1, C.rgba(cBot, 1)); ctx.fillStyle = g; ctx.fill();
        ctx.clip();
        // rayado de grabado: trazos paralelos a la ladera, más densos abajo
        const r = C.rng(HL.seed * 7 + 3); ctx.lineCap = "round";
        for (let i = 0; i < (HL.hatch ?? 260); i++) { const x = x0 + 600 + r() * (x1 - x0 - 1200), d = 14 + Math.pow(r(), 1.6) * 520, y = hy(HL, x) + d, sl = (hy(HL, x + 20) - hy(HL, x - 20)) / 40, L = 18 + r() * 70;
          ctx.strokeStyle = C.rgba(C.mixc(cTop, rim, 0.35), (0.1 + 0.12 * r()) * (1 - d / 600)); ctx.lineWidth = 1 + r() * 1.4; ctx.beginPath(); ctx.moveTo(x - L / 2, y - sl * L / 2); ctx.lineTo(x + L / 2, y + sl * L / 2); ctx.stroke(); }
        // piedritas en la ladera
        for (let i = 0; i < 70; i++) { const x = x0 + 600 + r() * (x1 - x0 - 1200), y = hy(HL, x) + 2 + r() * 6, rr = 3 + r() * 9; ctx.fillStyle = C.rgba(C.mixc(cTop, [0, 0, 0], 0.5), 1); ctx.beginPath(); ctx.ellipse(x, y, rr * 1.4, rr, 0, 3.2, 6.2); ctx.fill(); }
        if (rimA > 0.01) { ctx.globalCompositeOperation = "lighter"; const gr = ctx.createLinearGradient(sunX - 2400, 0, sunX + 400, 0); gr.addColorStop(0, C.rgba(rim, rimA * 0.25)); gr.addColorStop(0.85, C.rgba(rim, rimA)); gr.addColorStop(1, C.rgba(rim, rimA * 0.8));
          ctx.strokeStyle = gr; ctx.lineWidth = 2.6; ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y + 1.3) : ctx.moveTo(x, y + 1.3)); ctx.stroke(); }
        ctx.restore(); };
      // ---- la piedra: contorno irregular que gira al rodar, grietas, luz de contorno del lado del sol
      const RK = []; for (let i = 0; i < 56; i++) { const a = i / 56 * 6.283; RK.push([a, 1 + 0.075 * V.fbm(i * 0.31, 5, 3) + 0.03 * Math.sin(a * 3 + 1) + 0.02 * Math.sin(a * 7)]); }
      const rockPath = (r) => { ctx.beginPath(); RK.forEach(([a, k], i) => { const x = Math.cos(a) * r * k, y = Math.sin(a) * r * k * 0.93; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }); ctx.closePath(); };
      const rock = (x, y, r, ang, o) => { o = o || {}; const a = o.a ?? 1; if (a <= 0.01) return; const lx = o.light ?? 1, rim = o.rim || [255, 196, 130], rimA = o.rimA ?? 0.8;
        ctx.save(); ctx.globalAlpha *= a;
        if ((o.glow || 0) > 0.01) C.glow(ctx, x, y, r * 2.2, o.gc || rim, 0.35 * o.glow);
        ctx.save(); ctx.translate(x + lx * 3.2, y - 1.6); ctx.rotate(ang); ctx.fillStyle = C.rgba(rim, rimA); rockPath(r); ctx.fill(); ctx.restore();
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang); rockPath(r);
        const g = ctx.createRadialGradient(-Math.cos(ang) * r * 0.3 * lx, -r * 0.4, r * 0.1, 0, 0, r * 1.1); g.addColorStop(0, C.rgba(o.col || [44, 32, 30], 1)); g.addColorStop(1, C.rgba([8, 6, 8], 1)); ctx.fillStyle = g; ctx.fill();
        ctx.clip(); const rr = C.rng(77); ctx.lineCap = "round";
        for (let i = 0; i < 9; i++) { let px = (rr() - 0.5) * r * 1.4, py = (rr() - 0.5) * r * 1.4; ctx.strokeStyle = C.rgba([0, 0, 0], 0.55); ctx.lineWidth = 1.5 + rr() * 2; ctx.beginPath(); ctx.moveTo(px, py); for (let k = 0; k < 5; k++) { px += (rr() - 0.5) * r * 0.5; py += (rr() - 0.5) * r * 0.5; ctx.lineTo(px, py); } ctx.stroke(); }
        for (let i = 0; i < 30; i++) { const px = (rr() - 0.5) * r * 2, py = (rr() - 0.5) * r * 2, L = 10 + rr() * 26; ctx.strokeStyle = C.rgba(rim, 0.08 + 0.08 * rr()); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + L * 0.7, py - L * 0.7); ctx.stroke(); }
        ctx.restore();
        // luz cálida del lado del sol (no gira)
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang); rockPath(r); ctx.restore(); ctx.clip(); ctx.globalCompositeOperation = "lighter";
        const lg = ctx.createLinearGradient(x - lx * r, y, x + lx * r, y - r * 0.4); lg.addColorStop(0, C.rgba(rim, 0)); lg.addColorStop(0.75, C.rgba(rim, 0.05 * rimA)); lg.addColorStop(1, C.rgba(rim, 0.32 * rimA)); ctx.fillStyle = lg; ctx.fillRect(x - r * 1.3, y - r * 1.3, r * 2.6, r * 2.6);
        ctx.restore(); };
      // ---- el hombre (V.figure). push = empujando (inclinado, brazos al frente)
      const man = (x, y, h, o) => V.figure(ctx, x, y, h, Object.assign({ t: T, hair: "short", coat: "jacket", build: 1.08, fill: "#040306", rim: [255, 196, 130], rimA: 0.8, light: 1, glow: 0.25, seed: 2.3 }, o || {}));
      const stride = (h) => h / 180 * 22.3;
      // polvo que se levanta (bocanadas deterministas)
      const puff = (x, y, t0, n, s, col, a) => { const dt = T - t0; if (dt < 0 || dt > 3.2) return; const r = C.rng(Math.floor(t0 * 100) + 5);
        for (let i = 0; i < n; i++) { const ang = -Math.PI / 2 + (r() - 0.5) * 2.4, v = (20 + r() * 50) * s, px = x + Math.cos(ang) * v * dt * (1 - dt / 7), py = y + Math.sin(ang) * v * dt * 0.6 - 10 * dt * s, rad = (6 + 14 * r()) * s * (0.6 + dt * 0.6);
          ctx.fillStyle = C.rgba(col, a * (1 - dt / 3.2) * (0.3 + 0.4 * r())); ctx.beginPath(); ctx.arc(px, py, rad, 0, 6.283); ctx.fill(); } };
      // ---- piedras de luz (las cinco lecturas)
      const stoneL = (x, y, r, a, col) => { if (a <= 0.01) return; C.glow(ctx, x, y, r * 5, col, 0.35 * a); ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); rockPath(r);
        ctx.fillStyle = C.rgba(C.mixc(col, [255, 250, 240], 0.45), 0.95); ctx.fill(); ctx.strokeStyle = C.rgba([90, 50, 30], 0.6); ctx.lineWidth = 1.4; ctx.stroke(); ctx.restore(); };
      // ---- cielo y fondo comunes. d = amanecer 0..1
      const pal = (d) => ({ top: C.mixc([9, 7, 14], [46, 44, 84], d), mid: C.mixc([32, 18, 26], [128, 74, 70], d), hor: C.mixc([110, 50, 36], [246, 150, 84], d), hor2: C.mixc([150, 82, 52], [255, 216, 154], d),
        rim: C.mixc([214, 128, 82], [255, 210, 150], d), hillT: C.mixc([30, 18, 20], [66, 40, 34], d), hillB: [5, 4, 6] });
      const backdrop = (cam, d, o) => { o = o || {}; const c = pal(d);
        V.sky(ctx, [[0, c.top], [0.5, c.mid], [0.8, c.hor], [1, c.hor2]], 0, o.skyY ?? 900);
        if ((o.stars ?? (1 - d)) > 0.01) D.stars(ctx, T, 0.5 * (o.stars ?? (1 - d)), 13, 120, 620, 0);
        const [sx, sy] = V.proj(cam, 0.04, o.sunX ?? 1560, o.sunY ?? C.lerp(900, 640, d)); V.sun(ctx, sx, sy, 30, 0.25 + 0.75 * d);
        V.camLayer(ctx, cam, 0.04, () => V.streaks(ctx, T, { y0: 200, y1: 640, n: 12, seed: o.seed || 4, drift: 5, sunX: sx, sunY: sy, warm: 0.4 + 0.5 * d, alpha: 0.25 + 0.15 * d, col: [90, 60, 80] }));
        V.rays(ctx, sx, sy, T, (o.rays ?? 0.12) + 0.35 * d, { n: 22, col: [255, 196, 130], seed: 3 });
        V.camLayer(ctx, cam, 0.12, () => { V.range(ctx, { base: o.far ?? 760, amp: 110, freq: 0.0016, seed: 17, col: C.mixc(c.hor, [40, 24, 30], 0.6), colB: C.mixc(c.hor, [22, 14, 18], 0.75), rim: c.hor2, rimA: 0.22, sunX: sx, x0: -1800, x1: 4600, step: 16 }); V.haze(ctx, o.far ?? 760, 80, c.hor, 0.35); });
        V.camLayer(ctx, cam, 0.3, () => { V.range(ctx, { base: (o.far ?? 760) + 80, amp: 80, freq: 0.0028, seed: 29, col: C.mixc(c.hor, [20, 12, 16], 0.8), colB: [10, 7, 10], rim: c.hor2, rimA: 0.18, sunX: sx, x0: -1800, x1: 5000, step: 16 }); V.haze(ctx, (o.far ?? 760) + 80, 60, c.hor, 0.25); });
        return { sx, sy, c }; };
      // ---- acabado de grabado: rayado cruzado, tinte sepia y marco de doble línea
      const hatchC = () => { if (window.__hq12) return window.__hq12; const c = document.createElement("canvas"); c.width = 960; c.height = 540; const x = c.getContext("2d"), r = C.rng(912);
        x.fillStyle = "rgb(128,128,128)"; x.fillRect(0, 0, 960, 540); x.lineCap = "round";
        for (let i = -540; i < 960; i += 4) { const v = 96 + r() * 30; x.strokeStyle = `rgba(${v},${v},${v},0.55)`; x.lineWidth = 0.7 + r() * 0.5; x.beginPath(); x.moveTo(i, 540); x.lineTo(i + 540, 0); x.stroke(); }
        for (let i = 0; i < 1800; i++) { const v = 128 + (r() - 0.5) * 80; x.fillStyle = `rgba(${v},${v},${v},0.3)`; x.fillRect(r() * 960, r() * 540, 1 + r() * 2, 1 + r() * 2); }
        window.__hq12 = c; return c; };
      const etch = (o) => { o = o || {}; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
        ctx.globalCompositeOperation = "soft-light"; ctx.fillStyle = C.rgba([214, 156, 96], o.tint ?? 0.28); ctx.fillRect(0, 0, W, H);
        ctx.globalCompositeOperation = "overlay"; ctx.globalAlpha = o.hatch ?? 0.32; ctx.drawImage(hatchC(), 0, 0, W, H); ctx.globalAlpha = 1;
        ctx.globalCompositeOperation = "source-over"; ctx.strokeStyle = C.rgba([226, 184, 128], 0.42 * (o.frame ?? 1)); ctx.lineWidth = 2; ctx.strokeRect(26, 22, W - 52, H - 44); ctx.lineWidth = 1; ctx.strokeRect(36, 32, W - 72, H - 64);
        ctx.restore(); };
      const follow = (wx, wy, SX, z) => ({ x: wx - 960 - (SX - 960) / z, y: wy - 864, z: z, fx: 960, fy: 864 });
      const lerpCam = (a, b, k) => ({ x: C.lerp(a.x, b.x, k), y: C.lerp(a.y, b.y, k), z: C.lerp(a.z, b.z, k), fx: 960, fy: 864 });
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# escena de empuje reutilizable (va al final del PRE)
PRE += """
      // o: cam, d (amanecer), HL, bx (x de la piedra), ang (giro), h (altura del hombre), off (separación), fig {opciones extra}, rockO, under(c), over(c), noMan, xf (fijo)
      const pushShot = (o) => { const HL = o.HL, h = o.h || 300, r = o.r || h * 0.5, d = o.d ?? 0, cam = o.cam;
        const B = backdrop(cam, d, o.bg); const c = B.c;
        V.camLayer(ctx, cam, 1.0, () => {
          drawHill(HL, c.hillT, c.hillB, c.rim, 0.55 + 0.35 * d, B.sx + cam.x);
          if (o.under) o.under(c, B);
          const rx = o.bx, ry = hy(HL, rx) - r * 0.93 + 4; if (!o.noRock) rock(rx, ry, r, o.ang ?? rx / r, Object.assign({ rim: c.rim, rimA: 0.75 + 0.2 * d }, o.rockO || {}));
          if (!o.noMan) { const xf = o.xf ?? (rx - h * (o.off ?? 0.86)), yf = hy(HL, xf);
            V.longShadow(ctx, xf, yf, 200, 0.35 + 0.2 * d, -1);
            man(xf, yf, h, Object.assign({ walk: (o.walkD ?? xf) / stride(h) * 1.05, lean: 0.42, hunch: 0.5, reach: 1, reachA: 1.9, rim: c.rim, rimA: 0.8 }, o.fig || {})); }
          if (o.over) o.over(c, B);
        });
        if (o.screen) o.screen(c, B);
        V.motes(ctx, T, { n: 70, alpha: 0.35 + 0.2 * d, cam: cam, seed: 17, col: [255, 210, 160] });
        V.grade(ctx, { warm: 0.3 + 0.5 * d, sun: [B.sx, B.sy], floorA: 0.6, cool: 0.18 });
        etch();
        return B; };
"""

# ---------------------------------------------------------------- CH0 la fábula completa: la colina, la piedra que casi llega y se regresa; la moraleja; Homero
ST0 = """
      const HL = mkHill();
      if (T < 11.2) {
        // A: plano general. La colina enorme y, casi arriba, un hombre pequeño que empuja.
        const bx = 2020 + T * 9, cam = { x: K([[-1, 900], [11.2, 960]]), y: K([[-1, -130], [11.2, -150]]), z: K([[-1, 0.5], [11.2, 0.58]]), fx: 960, fy: 864 };
        pushShot({ cam: cam, HL: HL, bx: bx, d: 0.1, h: 300, bg: { far: 700 } });
        dip(PL(10.4, 11.2, 11.2, 12.0) + (1 - P(-1, 0.6)));
      } else if (T < 23.4) {
        // B: casi arriba. La piedra se regresa (14.5) y rueda; él la ve irse y baja (19.3).
        const slip = 14.5, bx0 = 2140 + (Math.min(T, slip) - 11.2) * 22, dtS = Math.max(0, T - slip);
        const bx = T < slip ? bx0 : Math.max(-900, bx0 - 30 * dtS - 150 * dtS * dtS);
        const xfP = 2140 + (slip - 11.2) * 22 - 300 * 0.86, down = Math.max(0, T - 19.3), xf = T < slip ? bx - 300 * 0.86 : xfP - 8 * P(slip, slip + 0.6) - down * 62;
        const camT = follow(Math.min(xf, xfP) + 120, hy(HL, Math.min(xf, xfP) + 120), 960, 1.0); camT.y -= 40;
        const cam = { x: camT.x + Math.sin(T * 0.4) * 4, y: camT.y, z: K([[11.2, 1.06], [14.5, 1.0], [19.3, 0.96], [23.4, 0.9]]), fx: 960, fy: 864 };
        const let_ = P(slip, slip + 0.5), turned = T > 16.0;
        pushShot({ cam: cam, HL: HL, bx: bx, d: 0.12, h: 300, xf: xf, ang: T < slip ? bx / 150 : bx / 150 - 0.0,
          rockO: { a: 1 - P(18.6, 19.4) },
          fig: { reach: 1 - let_, lean: 0.42 * (1 - let_), hunch: 0.5 * (1 - let_) + 0.35 * P(16, 17.5), flip: turned, light: turned ? -1 : 1, look: -0.2 * P(16, 17),
            walk: T < slip ? xf / stride(300) * 1.05 : (down > 0 ? (xfP - xf) / stride(300) * 1.05 : null) },
          over: (c) => { const g = PL(12.0, 12.6, 14.4, 15.0); if (g > 0.01) { const cx = HL.xc, cy = hy(HL, HL.xc) - 6; glowLine([[cx - 160, hy(HL, cx - 160) - 4], [cx, cy], [cx + 160, hy(HL, cx + 160) - 4]], 2.2, [255, 210, 150], 0.7 * g); node(cx, cy - 8, 4, [255, 214, 160], g); }
            if (T > slip) for (let k = 0; k < 6; k++) puff(bx + 60, hy(HL, bx) - 4, slip + k * 0.55, 8, 1.2, [150, 110, 90], 0.5); } });
        dip(PL(22.6, 23.4, 23.4, 24.2));
      } else {
        // C: abajo, en el llano. La piedra quieta; él llega; la moraleja. D (29–): Homero; vuelve a empujar; cinco piedras de luz.
        const HLc = mkHill({ xc: 3200 }), bx = 300, cam = { x: K([[23.4, -560], [44, -400]]), y: 36, z: K([[23.4, 1.02], [29, 1.08], [36, 1.0], [44, 0.96]]), fx: 960, fy: 864 };
        const arrive = P(23.4, 27.0), push = Math.max(0, T - 31.0) * 14, xfArr = C.lerp(1020, bx - 300 * 0.86 - 30, arrive);
        const xf = T < 31 ? xfArr : bx + push - 300 * 0.86;
        pushShot({ cam: cam, HL: HLc, bx: bx + push, d: 0.16, h: 300, xf: xf, ang: (bx + push) / 150,
          fig: { reach: P(30.0, 31.0), lean: 0.42 * P(30.0, 31.2), hunch: 0.6 * PL(26, 27.5, 30, 31) + 0.5 * P(30.5, 31.5), flip: T < 29.6, light: T < 29.6 ? -1 : 1,
            walk: T < 27 ? (1020 - xfArr) / stride(300) * 1.05 : (T < 31 ? null : xf / stride(300) * 1.05) },
          under: (c) => { for (let k = 0; k < 3; k++) puff(bx + 40, hy(HLc, bx) - 4, 23.5 + k * 0.6, 10, 1.3, [140, 104, 86], 0.4); },
          screen: (c) => { label("HOMERO  ·  ODISEA, CANTO XI", 960, 420, 26, [255, 226, 190], PL(29.4, 30.4, 34.6, 35.6));
            for (let i = 0; i < 5; i++) { const q = C.eout(C.clamp((T - 38.9 - i * 0.22) / 1.3)); if (q <= 0) continue; const tx = 960 + (i - 2) * 150, ty = 430 + Math.abs(i - 2) * 26;
              const [ox, oy] = V.proj(cam, 1, bx + 60 + i * 30, hy(HLc, bx) - 4); stoneL(C.lerp(ox, tx, q), C.lerp(oy, ty, q) - Math.sin(q * 3.14) * 70, 15, q * (1 - P(42.4, 43.4)), [255, 206, 140]); } } });
        dip(1 - P(23.4, 24.2));
      }
"""

# @@CHAPTERS@@
# más ayudantes (Muerte, cadena, reloj de arena, colinas pequeñas)
PRE += """
      const death = (x, y, h, a, rim) => { if (a <= 0.01) return; const s = h / 300, sw = Math.sin(T * 1.3) * 6 * s; ctx.save(); ctx.globalAlpha *= a;
        const path = (dx, dy) => { ctx.beginPath(); ctx.moveTo(x - 80 * s + dx, y + dy); for (let k = 0; k <= 8; k++) ctx.lineTo(x - 80 * s + k * 20 * s + dx + sw * Math.sin(k), y - 6 * s * Math.abs(Math.sin(k * 1.7 + T)) + dy);
          ctx.quadraticCurveTo(x + 70 * s + dx, y - 140 * s + dy, x + 46 * s + dx + sw * 0.3, y - 226 * s + dy); ctx.quadraticCurveTo(x + 40 * s + dx, y - 300 * s + dy, x - 6 * s + dx, y - 304 * s + dy);
          ctx.quadraticCurveTo(x - 52 * s + dx, y - 296 * s + dy, x - 50 * s + dx, y - 236 * s + dy); ctx.quadraticCurveTo(x - 100 * s + dx + sw, y - 120 * s + dy, x - 80 * s + dx, y + dy); ctx.closePath(); };
        C.glow(ctx, x, y - 160 * s, 260 * s, rim, 0.18); ctx.fillStyle = C.rgba(rim, 0.75); path(2.4, -1); ctx.fill(); ctx.fillStyle = "#040308"; path(0, 0); ctx.fill();
        ctx.fillStyle = "rgba(0,0,0,0.9)"; ctx.beginPath(); ctx.ellipse(x + 18 * s, y - 250 * s, 18 * s, 26 * s, 0.2, 0, 6.283); ctx.fill(); ctx.restore(); };
      const chain = (pts, col, a, upto, broken) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; const n = Math.floor(pts.length * (upto ?? 1));
        for (let i = 1; i < n; i++) { const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], ang = Math.atan2(y1 - y0, x1 - x0), bk = broken ? broken * (hsh(i) - 0.3) * 160 : 0;
          ctx.save(); ctx.translate((x0 + x1) / 2 + bk, (y0 + y1) / 2 + bk * 0.6 + (broken || 0) * 120 * hsh(i + 3)); ctx.rotate(ang + (i % 2 ? 0 : 0) + (broken || 0) * hsh(i) * 4);
          for (const [lw, k] of [[9, 0.12], [4, 0.35], [2, 0.95]]) { ctx.strokeStyle = C.rgba(col, a * k * (1 - (broken || 0))); ctx.lineWidth = lw; ctx.beginPath(); if (i % 2) ctx.ellipse(0, 0, 13, 6, 0, 0, 6.283); else { ctx.moveTo(-12, 0); ctx.lineTo(12, 0); } ctx.stroke(); }
          ctx.restore(); }
        ctx.restore(); };
      const curveP = (x0, y0, x1, y1, bend, n) => { const pts = [], mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - bend; for (let i = 0; i <= n; i++) { const q = i / n, a = (1 - q) * (1 - q), b = 2 * q * (1 - q), c = q * q; pts.push([a * x0 + b * mx + c * x1, a * y0 + b * my + c * y1]); } return pts; };
      const hourglass = (x, y, s, a, flow) => { if (a <= 0.01) return; const col = [255, 214, 160]; ctx.save(); ctx.globalAlpha *= a;
        const ol = [[x - 60 * s, y - 110 * s], [x + 60 * s, y - 110 * s], [x + 8 * s, y], [x + 60 * s, y + 110 * s], [x - 60 * s, y + 110 * s], [x - 8 * s, y], [x - 60 * s, y - 110 * s]]; glowLine(ol, 1.8, col, 0.7, 1);
        glowLine([[x - 74 * s, y - 112 * s], [x + 74 * s, y - 112 * s]], 2.4, col, 0.8, 1); glowLine([[x - 74 * s, y + 112 * s], [x + 74 * s, y + 112 * s]], 2.4, col, 0.8, 1);
        ctx.fillStyle = C.rgba(col, 0.5); ctx.beginPath(); ctx.moveTo(x - 34 * s, y - 50 * s); ctx.lineTo(x + 34 * s, y - 50 * s); ctx.lineTo(x + 5 * s, y - 4 * s); ctx.lineTo(x - 5 * s, y - 4 * s); ctx.closePath(); ctx.fill();
        ctx.beginPath(); ctx.moveTo(x - 56 * s, y + 106 * s); ctx.lineTo(x + 56 * s, y + 106 * s); ctx.quadraticCurveTo(x, y + 40 * s, x - 56 * s, y + 106 * s); ctx.fill();
        for (let i = 0; i < 10; i++) { const q = ((i / 10) + T * 0.9 * flow + (1 - flow) * 0.0) % 1; node(x + Math.sin(i) * 0.8, y + q * 70 * s, 1.6, col, 0.8); }
        ctx.restore(); };
      const miniHill = (cx, base, w, hh, col, rim, q, lab, la) => { const yy = (x) => base - hh * Math.max(0, 1 - Math.pow(Math.abs(x - cx) / (w / 2), 2)) + 4 * V.fbm(x * 0.01, cx, 2);
        ctx.save(); ctx.beginPath(); ctx.moveTo(-600, 1400); for (let x = -600; x <= W + 600; x += 6) ctx.lineTo(x, yy(x)); ctx.lineTo(W + 600, 1400); ctx.closePath(); ctx.fillStyle = C.rgba(col, 1); ctx.fill();
        ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(rim, 0.45); ctx.lineWidth = 2; ctx.beginPath(); for (let x = cx - w / 2 - 40; x <= cx + w / 2 + 40; x += 6) x === cx - w / 2 - 40 ? ctx.moveTo(x, yy(x)) : ctx.lineTo(x, yy(x)); ctx.stroke(); ctx.restore();
        const bx = cx - w / 2 + q * w * 0.5, h = 110, r = h * 0.5; rock(bx, yy(bx) - r * 0.9, r, bx / r, { rim: rim, rimA: 0.7 });
        const xf = bx - h * 0.86; man(xf, yy(xf), h, { walk: xf / stride(h), lean: 0.42, hunch: 0.5, reach: 1, reachA: 1.9, rim: rim, rimA: 0.8, glow: 0.2 });
        label(lab, cx, Math.min(base - hh - 70, yy(bx) - r * 2 - 50), 36, [255, 228, 196], la, true); };
"""

# ---------------------------------------------------------------- CH1 casi llega: manos y pies; casi en la cima la piedra se regresa; "el casi"; baja sabiendo dónde resbala el pie
ST1 = """
      const HL = mkHill();
      if (T < 8.6) {
        const bx = 900 + (T + 1) * 13, xf = bx - 340 * 0.86, cam = follow(xf + 140, hy(HL, xf + 140), K([[-1, 900], [8.6, 860]]), K([[-1, 1.22], [8.6, 1.12]])); cam.y -= 30;
        pushShot({ cam: cam, HL: HL, bx: bx, h: 340, d: 0.14, fig: { walk: xf / stride(340) * 1.05, lean: 0.48, hunch: 0.6 },
          under: () => { for (let k = 0; k < 14; k++) { const t0 = -1 + k * 0.72; puff(xf - 10, hy(HL, xf), t0, 6, 1.0, [150, 110, 90], 0.45); } } });
        dip(PL(7.8, 8.6, 8.6, 9.4));
      } else if (T < 33.5) {
        const slip = 14.4, bx0 = 1960 + (Math.min(T, slip) - 8.6) * 40, dt = Math.max(0, T - slip), bx = T < slip ? bx0 : Math.max(-200, bx0 - 40 * dt - 140 * dt * dt);
        const xfP = 1960 + (slip - 8.6) * 40 - 300 * 0.86, xf = T < slip ? bx - 300 * 0.86 : xfP;
        const cF = follow(xf + 140, hy(HL, xf + 140), 900, 1.0); cF.y -= 30;
        const cGap = { x: cF.x + 140, y: cF.y - 40, z: 1.1, fx: 960, fy: 864 }, cWide = { x: -40, y: 150, z: 0.55, fx: 960, fy: 864 };
        const cam = T < 19 ? cF : (T < 29.2 ? lerpCam(cF, cGap, P(19, 21)) : lerpCam(cGap, cWide, P(29.2, 31.6)));
        const let_ = P(slip, slip + 0.5), turned = T > 15.6;
        pushShot({ cam: cam, HL: HL, bx: bx, h: 300, d: 0.14, xf: xf,
          fig: { reach: 1 - let_, lean: 0.42 * (1 - let_), hunch: 0.5 * (1 - let_) + 0.3 * P(16, 18), flip: turned, light: 1, look: -0.15 * P(16, 17), walk: T < slip ? xf / stride(300) * 1.05 : null },
          over: (c) => { const cx = HL.xc, cy = hy(HL, cx) - 4;
            const g = PL(9.0, 10.0, 14.2, 15.0); if (g > 0.01) { glowLine([[cx - 160, hy(HL, cx - 160) - 4], [cx, cy], [cx + 160, hy(HL, cx + 160) - 4]], 2.2, [255, 210, 150], 0.65 * g); node(cx, cy - 8, 4, [255, 214, 160], g); }
            const gp = PL(22.0, 23.0, 30.6, 31.8); if (gp > 0.01) { const xa = 1960 + (slip - 8.6) * 40 + 150, ya = hy(HL, xa) - 10;
              glowLine([[xa, ya], [cx, cy - 6]], 2.0, [255, 196, 130], 0.85 * gp, P(22.0, 23.2)); node(xa, ya, 3.5, [255, 200, 140], gp); node(cx, cy - 6, 4, [255, 220, 170], gp * P(22.8, 23.4));
              label("EL  CASI", (xa + cx) / 2, (ya + cy) / 2 - 60, 24, [255, 226, 190], P(23.8, 24.6) * gp); }
            for (let k = 0; k < 8; k++) puff(bx + 40, hy(HL, bx) - 4, slip + k * 0.6, 8, 1.2, [150, 110, 90], 0.5);
            if (T > 31) for (let k = 0; k < 3; k++) puff(-200, hy(HL, -200) - 4, 31.0 + k * 0.5, 12, 1.6, [150, 110, 90], 0.5); } });
        dip(PL(32.8, 33.5, 33.5, 34.2));
      } else {
        // baja sabiendo: huellas de luz donde resbala el pie y donde pesa más la piedra
        const x0 = 1934, xf = x0 - (T - 33.5) * 58, cam = follow(xf - 60, hy(HL, xf - 60), 1040, 1.04); cam.y -= 10;
        const M = [[1700, 37.6, "resbala"], [1595, 39.3, "pesa"]];
        pushShot({ cam: cam, HL: HL, bx: -400, noRock: true, h: 300, d: 0.2, xf: xf,
          fig: { reach: 0, lean: 0, hunch: 0.15, flip: true, light: 1, walk: (x0 - xf) / stride(300) * 1.05, look: -0.25 },
          under: (c) => { for (const [mx, t0, k] of M) { const a = P(t0, t0 + 0.6), my = hy(HL, mx) - 2; if (a <= 0.01) continue;
            if (k === "resbala") { for (let j = 0; j < 3; j++) node(mx + j * 22, my - 1 - j * 6, 3, [255, 200, 140], a * (0.7 + 0.3 * Math.sin(T * 3 + j))); ring(mx + 22, my, 60, 12, [255, 190, 120], 0.6 * a, 1.6); }
            else { ring(mx, my, 90 + 6 * Math.sin(T * 2), 16, [255, 170, 110], 0.7 * a, 2); node(mx, my - 2, 5, [255, 190, 130], a); } }
            // las huellas anteriores, tenues: lo que ya sabe
            for (let i = 0; i < 9; i++) { const mx = 1900 - i * 46, a = 0.35 * P(34 + i * 0.4, 35 + i * 0.4); node(mx, hy(HL, mx) - 2, 2, [255, 210, 160], a); } } });
        dip(1 - P(33.5, 34.2));
      }
"""

# ---------------------------------------------------------------- CH2 la bajada: la subida (esfuerzo, piedra, cima); Camus 1942; baja con las manos vacías, respira, mira el paisaje; subidas vs bajadas
ST2 = """
      const HL = mkHill();
      if (T < 8.7) {
        const bx = 1500 + (T + 1) * 16, xf = bx - 300 * 0.86, cam = follow(xf + 220, hy(HL, xf + 220), 960, 0.82); cam.y -= 60;
        pushShot({ cam: cam, HL: HL, bx: bx, h: 300, d: 0.16, fig: { glow: 0.25 + 0.5 * PL(2.1, 2.6, 3.0, 3.6) }, rockO: { glow: PL(3.0, 3.5, 4.0, 4.6) },
          over: () => { const g = PL(4.0, 4.6, 5.6, 6.4), cx = HL.xc, cy = hy(HL, cx) - 6; if (g > 0.01) { glowLine([[cx - 180, hy(HL, cx - 180) - 4], [cx, cy], [cx + 180, hy(HL, cx + 180) - 4]], 2.2, [255, 210, 150], 0.7 * g); node(cx, cy - 8, 4.5, [255, 214, 160], g); } } });
        dip(PL(7.9, 8.7, 8.7, 9.5));
      } else if (T < 31.6) {
        // la bajada: el sol del lado izquierdo, él camina hacia la luz; se detiene (21.5), respira, mira (24.5)
        const stop = 21.4, x0 = 2050, xf = x0 - (Math.min(T, stop) - 8.7) * 30, d = 0.25 + 0.3 * P(20, 30);
        const cam = follow(xf - 80, hy(HL, xf - 80), K([[8.7, 1000], [31.6, 1060]]), K([[8.7, 1.0], [21, 1.06], [31.6, 0.92]])); cam.y -= 20;
        pushShot({ cam: cam, HL: HL, bx: -600, noRock: true, h: 320, d: d, xf: xf, bg: { sunX: 300, sunY: C.lerp(860, 720, P(20, 31)), rays: 0.2 },
          fig: { reach: 0, lean: 0, hunch: 0.2 * (1 - P(22, 24)), flip: true, light: -1, walk: T < stop ? (x0 - xf) / stride(320) * 1.05 : null, look: 0.3 * P(24.3, 25.6), glow: 0.35 },
          over: () => {},
          screen: (c, B) => { label("ALBERT CAMUS  ·  EL MITO DE SÍSIFO, 1942", 960, 420, 24, [255, 226, 190], PL(8.9, 9.9, 15.6, 16.6));
            // aves que pasan (25–31)
            for (let i = 0; i < 5; i++) { const q = (T - 24.6 - i * 0.35) / 7; if (q < 0 || q > 1) continue; const x = 1500 - q * 1300 + i * 40, y = 470 - Math.sin(q * 3) * 40 + i * 14;
              V.bird(ctx, x, y, 0.9, T * 7 + i, { flip: true, vx: -6, vy: 0, fill: "#120c10" }); } } });
        dip(PL(30.8, 31.6, 31.6, 32.4));
      } else {
        // subidas y bajadas: la línea de la colina, la subida brilla; la bajada se apaga... y luego brilla igual
        const HLw = mkHill({ xc: 900, h: 420, s: 0.5, r: 160 }), cam = { x: 0, y: -40, z: K([[31.6, 0.92], [44, 0.86]]), fx: 960, fy: 864 }, bx = 640, xf = bx - 150 * 0.86;
        pushShot({ cam: cam, HL: HLw, bx: bx, h: 150, d: 0.3, xf: xf, fig: { walk: null },
          over: () => { const up = [], dn = []; for (let x = 200; x <= 900; x += 10) up.push([x, hy(HLw, x) - 6]); for (let x = 900; x <= 1600; x += 10) dn.push([x, hy(HLw, x) - 6]);
            glowLine(up, 2.6, [255, 206, 140], 0.9 * P(32.0, 33.6), P(32.0, 33.6));
            const dA = 0.25 * P(33.4, 34.4) * (1 - P(38.6, 39.6)) + 0.9 * P(38.9, 40.2); glowLine(dn, 2.6, C.mixc([140, 90, 120], [255, 206, 140], P(38.9, 40.2)), dA, 1);
            if (T > 35 && T < 38.6) node(1250, hy(HLw, 1250) - 6, 3, [160, 110, 140], 0.5 + 0.3 * Math.sin(T * 5)); } });
        dip(1 - P(31.6, 32.4));
      }
"""

# ---------------------------------------------------------------- CH3 el sudor y el polvo: de cerca; no es un fantasma; día tras día (lapso); brazos, espalda, paciencia; el que empuja ya no es el mismo
ST3 = """
      const HL = mkHill();
      if (T < 20.6) {
        const bx = 1100 + (T + 1) * 12, xf = bx - 340 * 0.86, yf = hy(HL, xf), cam = follow(xf + 120, hy(HL, xf + 120), 860, K([[-1, 1.3], [10, 1.36], [20.6, 1.2]])); cam.y -= 50;
        const ghost = PL(10.6, 11.4, 12.4, 13.4);
        pushShot({ cam: cam, HL: HL, bx: bx, h: 340, d: 0.14, fig: { lean: 0.5, hunch: 0.65, alpha: 1 },
          over: (c) => { const hx = xf + 340 * 0.38, hyy = yf - 340 * 0.86;
            // sudor: gotas que brillan y caen (3.9–)
            const sw = P(3.9, 5.0); if (sw > 0.01) for (let i = 0; i < 14; i++) { const ph = ((T * 0.55 + hsh(i)) % 1), x = hx - 30 + hsh(i + 4) * 50, y = hyy + 10 + ph * 200;
              ctx.fillStyle = C.rgba([255, 226, 190], 0.8 * sw * (1 - ph)); ctx.beginPath(); ctx.ellipse(x, y, 2.2, 3.6, 0, 0, 6.283); ctx.fill(); }
            // polvo que se levanta de la cabeza (7.3–) y de los pies
            if (T > 7.2) for (let k = 0; k < 18; k++) puff(hx - 10, hyy - 20, 7.3 + k * 0.7, 5, 0.8, [190, 150, 120], 0.35);
            for (let k = 0; k < 30; k++) puff(xf - 10, yf, -1 + k * 0.72, 5, 0.9, [150, 110, 90], 0.4);
            // el fantasma que flota (no es esto)
            if (ghost > 0.01) { ctx.save(); ctx.globalAlpha = 0.35 * ghost; man(xf - 230, yf - 90 - 20 * Math.sin(T * 1.5), 300, { walk: null, reach: 0, lean: 0, hunch: 0, fill: "rgba(200,210,240,0.55)", rim: [210, 220, 255], rimA: 0.4, glow: 0.6 }); ctx.restore(); } } });
        dip(PL(19.8, 20.6, 20.6, 21.4));
      } else if (T < 28.4) {
        // lapso: día tras día. La piedra sube y baja; el cielo pasa de noche a día y vuelve
        const k = (T - 20.6) / 2.6, cyc = k % 1, up = cyc < 0.78, q = up ? cyc / 0.78 : 1 - (cyc - 0.78) / 0.22;
        const bx = 1000 + q * 1000, xf = up ? bx - 300 * 0.86 : 1000 + 1000 * (1 - (cyc - 0.78) / 0.22 * 0.15) - 258;
        const dd = 0.5 * (0.5 - 0.5 * Math.cos(k * 6.283 * 0.5));
        const cam = { x: 450, y: -60, z: 0.56, fx: 960, fy: 864 };
        pushShot({ cam: cam, HL: HL, bx: bx, h: 300, d: dd, xf: xf, fig: { reach: up ? 1 : 0, lean: up ? 0.42 : 0, hunch: up ? 0.5 : 0.3, walk: (k * 1000) / stride(300) },
          bg: { stars: 1 - dd * 1.6 }, screen: () => label("DÍA  TRAS  DÍA", 960, 300, 24, [255, 226, 190], PL(24.8, 25.6, 27.4, 28.2)) });
        dip(PL(27.6, 28.4, 28.4, 29.2) + 1 - P(20.6, 21.3));
      } else {
        // brazos, espalda, paciencia: se hace más fuerte. La colina y la piedra, iguales.
        const bx = 1500 + (T - 28.4) * 11, xf = bx - 320 * 0.86, cam = follow(xf + 200, hy(HL, xf + 200), 960, K([[28.4, 1.08], [33.6, 1.08], [37.6, 0.8], [41.6, 0.96], [48, 1.0]])); cam.y -= 40;
        const strong = P(29.0, 33.4), tall = P(38.5, 41.5), d = 0.16 + 0.2 * P(38, 46);
        pushShot({ cam: cam, HL: HL, bx: bx, h: 320, d: d,
          fig: { build: 1.08 + 0.12 * P(30.5, 31.6), lean: 0.42 - 0.1 * tall, hunch: 0.5 - 0.3 * tall, rimA: 0.75 + 0.25 * strong, glow: 0.25 + 0.3 * PL(29.0, 29.6, 30.0, 31.0) + 0.3 * PL(30.5, 31.1, 31.6, 32.4) + 0.4 * P(32.0, 33.0) },
          rockO: { glow: 0.5 * PL(36.2, 36.8, 37.6, 38.4) },
          over: () => { const g = PL(34.1, 34.8, 35.6, 36.4), cx = HL.xc, cy = hy(HL, cx) - 6; if (g > 0.01) { glowLine([[cx - 200, hy(HL, cx - 200) - 4], [cx, cy], [cx + 200, hy(HL, cx + 200) - 4]], 2.2, [255, 210, 150], 0.7 * g); } } });
        dip(1 - P(28.4, 29.2));
      }
"""

# ---------------------------------------------------------------- CH4 el que encadenó a la Muerte: Ferécides; la cadena; nadie moría (el reloj de arena se detiene); Ares; Teognis (vuelve desde abajo); amar la vida; la tarea sin fin
ST4 = """
      if (T < 7.9) {
        const HL = mkHill({ xc: 3000 }), bx = 420, cam = { x: K([[-1, -300], [8, -220]]), y: 20, z: K([[-1, 1.0], [8, 1.08]]), fx: 960, fy: 864 };
        pushShot({ cam: cam, HL: HL, bx: bx, h: 300, d: 0.08, xf: bx - 300 * 0.86 - 40, fig: { reach: 0, lean: 0, hunch: 0.45, walk: null, look: -0.2 },
          screen: () => { label("FERÉCIDES", 960, 400, 28, [255, 226, 190], PL(3.7, 4.5, 7.2, 7.9)); label("un relato antiguo que recogen los escritores griegos", 960, 452, 38, [255, 226, 190], 0.8 * PL(4.0, 4.8, 7.2, 7.9), true); } });
        dip(PL(7.2, 7.9, 7.9, 8.6) + 1 - P(-1, -0.3));
      } else if (T < 18.9) {
        // la cadena: Sísifo ata a la Muerte. El reloj de arena se detiene (11.4–15). Ares la libera (15.6–18)
        const HL = mkHill({ xc: 5200 }), cam = { x: K([[7.9, -60], [18.9, 20]]), y: 30, z: K([[7.9, 1.04], [15.5, 1.1], [18.9, 1.0]]), fx: 960, fy: 864 };
        const brk = P(15.9, 17.2), dA = 1 - P(16.4, 18.4);
        pushShot({ cam: cam, HL: HL, bx: -900, noRock: true, h: 300, d: 0.06, xf: 760, bg: { far: 720 },
          fig: { reach: 0.6 * PL(8.0, 8.6, 15.9, 16.6), reachA: 1.7, lean: 0.15, hunch: 0.1, walk: null, glow: 0.35 },
          under: (c) => { hourglass(960, 470, 1.15, PL(11.2, 12.0, 15.6, 16.4), T > 12.6 ? 0 : 1);
            death(1190 + 30 * brk, 864 - 50 * brk, 330, dA, [150, 170, 230]); },
          over: (c) => { const pts = curveP(800, 700, 1190, 700, -30, 30).concat(curveP(1190, 700, 1240, 620, 40, 10)).concat(curveP(1240, 620, 1130, 560, 40, 10)).concat(curveP(1130, 560, 1250, 500, -30, 10));
            chain(pts, [255, 196, 120], PL(8.0, 8.6, 17.0, 18.0), P(8.0, 10.6), brk);
            const fl = PL(15.6, 15.9, 16.2, 17.2); if (fl > 0.01) { C.glow(ctx, 1500, 380, 700, [255, 190, 120], 0.5 * fl); for (let i = 0; i < 26; i++) { const a = hsh(i) * 6.283, v = 80 + hsh(i + 2) * 260, q = C.clamp((T - 15.9) / 1.4); node(1190 + Math.cos(a) * v * q, 640 + Math.sin(a) * v * q + 200 * q * q, 2, [255, 210, 150], (1 - q) * fl); } } },
          screen: () => label("ARES", 1500, 340, 24, [255, 226, 190], PL(15.8, 16.4, 18.0, 18.8)) });
        dip(PL(18.2, 18.9, 18.9, 19.6));
      } else if (T < 26.8) {
        // Teognis: sube desde el mundo de abajo hacia la luz
        const HL = mkHill({ xc: 2600, h: 900, s: 0.34, r: 200 }), x0 = 1100, xf = x0 + (T - 18.9) * 52, cam = follow(xf + 140, hy(HL, xf + 140), 860, 1.0); cam.y -= 40;
        pushShot({ cam: cam, HL: HL, bx: -900, noRock: true, h: 300, d: 0.0, xf: xf, bg: { stars: 0, rays: 0, far: 1400 },
          fig: { reach: 0, lean: 0.15, hunch: 0.25, walk: (xf - x0) / stride(300) * 1.08, look: 0.25, rim: [255, 214, 160], glow: 0.4 },
          under: () => { const [gx, gy] = [xf + 900, hy(HL, xf + 900) - 220]; C.glow(ctx, gx, gy, 700, [255, 200, 140], 0.55 * P(19, 21)); C.glow(ctx, gx, gy, 220, [255, 236, 200], 0.7 * P(19, 21)); },
          screen: () => { // techo de la caverna
            ctx.save(); ctx.fillStyle = "#040305"; ctx.beginPath(); ctx.moveTo(-10, -10); ctx.lineTo(W + 10, -10); ctx.lineTo(W + 10, 120); for (let x = W; x >= -10; x -= 20) ctx.lineTo(x, 150 + 60 * V.fbm(x * 0.004 + 3, 41, 3) + 40 * Math.sin(x * 0.01)); ctx.closePath(); ctx.fill(); ctx.restore();
            label("TEOGNIS", 960, 380, 28, [255, 226, 190], PL(19.2, 20.0, 25.6, 26.4)); } });
        dip(PL(26.1, 26.8, 26.8, 27.5) + 1 - P(18.9, 19.6));
      } else if (T < 32.9) {
        // amar tanto la vida: en lo alto, frente al amanecer del mundo de los vivos
        const HL = mkHill({ xc: 900, h: 140, s: 0.12, r: 300 }), cam = { x: 0, y: -40, z: K([[26.8, 1.08], [33, 1.0]]), fx: 960, fy: 864 };
        pushShot({ cam: cam, HL: HL, bx: -900, noRock: true, h: 320, d: 0.85, xf: 820, bg: { sunX: 1500, sunY: 700, far: 820 },
          fig: { reach: 0, lean: 0, hunch: 0, walk: null, look: 0.25 * P(28.5, 30), glow: 0.5 },
                    screen: () => { for (let i = 0; i < 7; i++) { const q = (T - 27 - i * 0.3) / 6; if (q < 0 || q > 1) continue; V.bird(ctx, 1500 - q * 900 + i * 50, 520 - q * 80 + (i % 3) * 30, 0.8, T * 7 + i, { flip: true, vx: -5, fill: "#1a1012" }); } } });
        dip(PL(32.2, 32.9, 32.9, 33.6) + 1 - P(26.8, 27.5));
      } else {
        const HL = mkHill(), bx = 1700 + (T - 32.9) * 12, xf = bx - 300 * 0.86, cam = follow(xf + 200, hy(HL, xf + 200), 960, 0.9); cam.y -= 50;
        pushShot({ cam: cam, HL: HL, bx: bx, h: 300, d: 0.18 });
        dip(1 - P(32.9, 33.6));
      }
"""

# ---------------------------------------------------------------- CH5 la piedra es suya: le quitaron el reino; cómo empuja, con qué paso, en qué piensa; Camus; tus colinas; la manera es tuya
ST5 = """
      if (T < 6.9) {
        const HL = mkHill({ xc: 3400 }), bx = 600, cam = { x: -60, y: 20, z: K([[-1, 0.96], [7, 1.02]]), fx: 960, fy: 864 };
        pushShot({ cam: cam, HL: HL, bx: bx, h: 300, d: 0.1, xf: bx - 300 * 0.86 - 30, fig: { reach: 0, lean: 0, hunch: 0.35, walk: null, look: 0.2 * PL(1, 2, 5, 6) },
          bg: { far: 780 },
          under: () => { // el palacio en el horizonte, que se desvanece (2.8)
            const pa = 1 - P(2.8, 4.2); if (pa > 0.01) { ctx.save(); ctx.globalAlpha = pa; ctx.fillStyle = "#0d080b"; const px = 1260, py = 860; ctx.fillRect(px - 200, py - 120, 400, 120); ctx.beginPath(); ctx.moveTo(px - 220, py - 120); ctx.lineTo(px, py - 190); ctx.lineTo(px + 220, py - 120); ctx.closePath(); ctx.fill();
              ctx.fillStyle = "rgba(255,190,120,0.5)"; for (let i = 0; i < 7; i++) ctx.fillRect(px - 180 + i * 58, py - 110, 14, 100); ctx.restore(); } },
          screen: () => { // corona de luz que se deshace (2.8–4.6)
            const ca = PL(0.6, 1.6, 3.0, 4.8), q = P(3.0, 4.8); if (ca > 0.01) { const cx = 860, cy = 420; const pts = [[cx - 70, cy + 30], [cx - 70, cy - 20], [cx - 35, cy + 5], [cx, cy - 40], [cx + 35, cy + 5], [cx + 70, cy - 20], [cx + 70, cy + 30], [cx - 70, cy + 30]];
              glowLine(pts.map(([x, y], i) => [x + (hsh(i) - 0.5) * 200 * q, y - 120 * q * hsh(i + 7)]), 2, [255, 210, 150], ca, 1); } } });
        dip(PL(6.2, 6.9, 6.9, 7.6) + 1 - P(-1, -0.3));
      } else if (T < 22.0) {
        const HL = mkHill(), bx = 1300 + (T - 6.9) * 14, xf = bx - 320 * 0.86, cam = follow(xf + 180, hy(HL, xf + 180), 920, K([[6.9, 1.0], [16, 1.06], [22, 1.16]])); cam.y -= 40;
        const mine = P(19.4, 20.4);
        pushShot({ cam: cam, HL: HL, bx: bx, h: 320, d: 0.2, rockO: { glow: 0.9 * mine, gc: [255, 200, 130] }, fig: { glow: 0.25 + 0.4 * mine },
          screen: () => { const L = [["CÓMO  EMPUJA", 9.6], ["CON  QUÉ  PASO  SUBE", 11.5], ["EN  QUÉ  PIENSA  MIENTRAS  BAJA", 13.8]];
            L.forEach(([tx, t0], i) => label(tx, 960, 330 + i * 46, 24, [255, 226, 190], PL(t0, t0 + 0.6, 15.8, 16.6)));
            label("ALBERT CAMUS", 960, 400, 26, [255, 226, 190], PL(16.9, 17.7, 21.2, 22.0)); label("«su piedra es cosa suya»", 960, 452, 40, [255, 230, 200], PL(19.5, 20.3, 21.2, 22.0), true); } });
        dip(PL(21.3, 22.0, 22.0, 22.7));
      } else if (T < 32.5) {
        // tus colinas: tres colinas lejanas con alguien que empuja en cada una
        const cam = { x: 0, y: 0, z: K([[22, 1.0], [32.5, 1.06]]), fx: 960, fy: 864 }, B = backdrop(cam, 0.22, { far: 640 });
        V.camLayer(ctx, cam, 1.0, () => { const c = pal(0.22);
          const q = 0.012 * (T - 22);
          miniHill(1020, 790, 800, 250, [20, 12, 16], c.rim, 0.6 + q, "La familia", P(27.3, 28.1));
          miniHill(760, 880, 600, 170, [28, 17, 21], c.rim, 0.42 + q, "El trabajo", P(25.2, 26.0));
          miniHill(1280, 880, 600, 180, [26, 16, 20], c.rim, 0.42 + q, "El problema", P(29.8, 30.6)); });
        V.motes(ctx, T, { n: 70, alpha: 0.4, cam: cam, seed: 17 }); V.grade(ctx, { warm: 0.4, sun: [B.sx, B.sy], floorA: 0.6, cool: 0.18 }); etch();
        dip(PL(31.8, 32.5, 32.5, 33.2) + 1 - P(22.0, 22.7));
      } else {
        const HL = mkHill(), bx = 1700 + (T - 32.5) * 15, xf = bx - 320 * 0.86, cam = follow(xf + 180, hy(HL, xf + 180), 940, K([[32.5, 0.96], [44.6, 1.04]])); cam.y -= 40;
        pushShot({ cam: cam, HL: HL, bx: bx, h: 320, d: 0.28 + 0.12 * P(36, 44), fig: { glow: 0.45, rimA: 0.95, lean: 0.38 } });
        dip(1 - P(32.5, 33.2));
      }
"""

# ---------------------------------------------------------------- CH6 cierre: cinco piedras de luz; siglos; Camus; el amanecer detrás de la cima; sigue subiendo
ST6 = """
      const HL = mkHill();
      if (T < 17.3) {
        const bx = 1500 + (T + 1) * 10, xf = bx - 300 * 0.86, cam = follow(xf + 200, hy(HL, xf + 200), 940, 0.9); cam.y -= 30;
        const TIN = [0.0, 3.35, 6.4, 11.0, 14.0], COLS = [[255, 214, 160], [255, 200, 140], [255, 226, 170], [255, 190, 130], [255, 220, 150]];
        pushShot({ cam: cam, HL: HL, bx: bx, h: 300, d: 0.2 + 0.1 * P(0, 17),
          screen: () => { for (let i = 0; i < 5; i++) { const on = P(TIN[i], TIN[i] + 0.8) * (1 - P(16.3, 17.3)); if (on <= 0.01) continue; stoneL(960 + (i - 2) * 160, 380 + Math.abs(i - 2) * 26 + Math.sin(T * 1.3 + i) * 4, 17, on, COLS[i]); } } });
        dip(PL(16.6, 17.3, 17.3, 18.0));
      } else if (T < 26.4) {
        // siglos: plano muy abierto; luego Camus (22)
        const k = P(17.3, 26.4), bx = 1950 + (T - 17.3) * 6, cam = { x: 1050, y: K([[17.3, -40], [26.4, -120]]), z: K([[17.3, 0.46], [26.4, 0.5]]), fx: 960, fy: 864 };
        pushShot({ cam: cam, HL: HL, bx: bx, h: 300, d: 0.2 + 0.3 * P(23, 26.4), bg: { stars: 0.8 * (1 - P(22, 26)) },
          screen: () => { label("DURANTE  SIGLOS", 960, 320, 24, [255, 226, 190], PL(17.6, 18.4, 21.2, 22.0));
            label("ALBERT CAMUS  ·  EL MITO DE SÍSIFO, 1942", 960, 320, 24, [255, 226, 190], PL(22.2, 23.0, 25.6, 26.3)); } });
        dip(PL(25.7, 26.4, 26.4, 27.1));
      } else {
        // sigue subiendo: el amanecer detrás de la cima
        const bx = 1850 + (T - 26.4) * 10, xf = bx - 320 * 0.86, cam = follow(xf + 220, hy(HL, xf + 220), 940, K([[26.4, 0.92], [36, 1.0], [46, 1.04]])); cam.y -= 60;
        const d = 0.45 + 0.55 * P(27, 38);
        pushShot({ cam: cam, HL: HL, bx: bx, h: 320, d: d, bg: { sunX: 1530, sunY: C.lerp(760, 560, P(27, 40)), rays: 0.3 },
          fig: { lean: 0.38, hunch: 0.35, look: 0.25 * P(31, 33), glow: 0.4 + 0.3 * P(32, 35), rimA: 0.95 } });
        dip(1 - P(26.4, 27.1));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Lo que nadie te dijo<br>de Sísifo", 1.0, 9.6, "font-size:100px", "kick", "QUIET MIND"),
        ("«Hay esfuerzos<br>que no sirven para nada»", 25.9, 28.9, "font-size:86px; color:#ffe2c4", None, None)],
    1: [("I · Casi llega", 0.0, 7.0, "font-size:86px; color:#ffe6cc", None, None),
        ("Volver a empezar<br>no es empezar de cero.", 42.0, None, "font-size:90px; color:#fff0d8", None, None)],
    2: [("II · La bajada", 0.0, 7.0, "font-size:86px; color:#ffe6cc", None, None),
        ("Descansar no es rendirte.<br>También es parte del camino.", 38.9, None, "font-size:84px; color:#fff0d8", None, None)],
    3: [("III · El sudor y el polvo", 0.0, 7.0, "font-size:84px; color:#ffe6cc", None, None),
        ("La piedra no se hizo más ligera.<br>Tú te hiciste más fuerte.", 42.7, None, "font-size:80px; color:#fff0d8", None, None)],
    4: [("IV · El que encadenó a la Muerte", 0.0, 7.0, "font-size:80px; color:#ffe6cc", None, None),
        ("Lo que hoy te cansa,<br>un día lo pediste.", 37.1, None, "font-size:88px; color:#fff0d8", None, None)],
    5: [("V · La piedra es suya", 0.0, 7.0, "font-size:86px; color:#ffe6cc", None, None),
        ("No eliges la colina.<br>Eliges cómo la subes.", 40.5, None, "font-size:90px; color:#ffe2bf", None, None)],
    6: [("Hay que imaginar<br>a Sísifo feliz.", 26.5, 31.4, "font-size:92px; color:#fff1de", None, None),
        ("Tu piedra no es tu castigo.<br>Es la prueba de que sigues aquí.", 35.7, None, "font-size:80px; color:#fff1de", "kick", "QUIET MIND")],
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
        elif i < n - 1: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {max(a + off + 3.0, dur - 1.4):.2f});\n'
        else: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {dur - 1.6:.2f});\n'
        if kk:
            markup += f'    <div id="{cid}-k{j}" class="kick hbt" style="top:62px;">{ktxt}</div>\n'
            js += f'    tl.fromTo("#{cid}-k{j}", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "none" }}, {a + off + 0.6:.2f});\n'
            if b is not None: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {b + off:.2f});\n'
            elif i == n - 1: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {dur - 1.6:.2f});\n'
    if i == n - 1:
        js += f'    tl.to(S("#{cid}-wrap"), {{ opacity: 0, duration: 1.2, ease: "none" }}, {dur - 1.4:.2f});\n'
    S.append((cid, start, dur, 0.0 if i == 0 else 1.0, markup, stage, js))

# align.py partió mal dos frases (cap. I y cap. IV); aquí se corrigen.
_fix = {
    "En la Odisea, Homero cuenta que Sísifo empujaba la piedra con las manos y con los pies, apoyando todo el cuerpo,": "En la Odisea, Homero cuenta que Sísifo empujaba la piedra con las manos y con los pies, apoyando todo el cuerpo, hacia la cima.",
    "hacia la cima. Y dice un detalle que duele:": "Y dice un detalle que duele:",
    "Hasta que el dios Ares llegó a liberarla. Otro poeta, Teognis,": "Hasta que el dios Ares llegó a liberarla.",
    "dice que Sísifo, con su ingenio, logró volver incluso desde el mundo de los muertos.": "Otro poeta, Teognis, dice que Sísifo, con su ingenio, logró volver incluso desde el mundo de los muertos.",
}
CUES = [(a, b, _fix.get(t, t)) for a, b, t in _T['cues']]
