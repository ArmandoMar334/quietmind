import json as _json
_T = _json.load(open('/home/claude/vL03/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, M = window.MAR, B = window.BOS, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const K = (k) => D.keys(k, T), KC = (k) => D.kc(k, T);
      const bump = (a, b, r) => M.bump(T, a, b, r);
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: a forest at night, someone walking with a lantern
ST0 = """
      const HZ = 600, GY = 850;
      const open = P(29.2, 33.0);
      D.sky(ctx, HZ, [2, 3, 8], C.mixc([6, 9, 18], [12, 18, 36], open), C.mixc([18, 24, 40], [44, 58, 92], open));
      D.stars(ctx, T, 0.35 + 0.5 * open, 31, 160, HZ - 160, 0);
      D.moon(ctx, 1330, 150, 30, 0.55 + 0.45 * open);
      const z = K([[0, 1.0], [22, 1.1], [37, 1.16]]);
      ctx.save(); ctx.translate(960, 760); ctx.scale(z, z); ctx.translate(-960, -760);
      const walk = K([[0, 0], [21.5, 900], [26, 940]]), walking = T < 21.3;
      C.fog(ctx, T, { seed: 4, n: 8, y0: HZ - 40, y1: HZ + 80, alpha: 0.22, color: [50, 60, 90], drift: 6 });
      B.row(ctx, T, { seed: 2, n: 26, y: HZ + 60, h0: 240, h1: 360, fill: "#0b1020", kind: "pine", off: -walk * 0.2, wrap: true, x0: -200, x1: 2300, sway: 0.3 });
      C.fog(ctx, T, { seed: 5, n: 8, y0: HZ + 60, y1: HZ + 170, alpha: 0.2 + 0.1 * open, color: [60, 72, 110], drift: 8 });
      B.row(ctx, T, { seed: 3, n: 14, y: HZ + 170, h0: 440, h1: 600, fill: "#060912", rim: [120, 140, 200], rimA: 0.08 + 0.25 * open, off: -walk * 0.5, wrap: true, x0: -300, x1: 2400, kind: "mix", sway: 0.4 });
      B.ground(ctx, GY, [12, 15, 24], [1, 1, 3], 6, 2);
      B.beams(ctx, T, 0.15 + 0.85 * open, { col: [190, 205, 255], x0: 380, dx: 230, skew: 0.28, n: 6, y0: -40, len: 1000 });
      // the walker with a lantern (walks in place; the forest moves)
      const lantA = 1 - 0.35 * open;
      const px = 960, s = 290 / 180, sw = walking ? Math.sin(T * 4.2) * 9 : 0;
      const hx = px + (25 + sw * 0.3) * s, hy = GY - 76 * s;
      B.lantern(ctx, hx + 6, hy + 26, lantA, T);
      ctx.save(); ctx.strokeStyle = "#1a1208"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(hx + 6, hy + 20); ctx.stroke(); ctx.restore();
      C.person(ctx, px, GY, 290, { fill: "#05060a", rim: C.mixc([255, 180, 110], [190, 205, 255], open), rimA: 0.55, walk: walking ? T * 4.2 : null });
      // the five lights of the lessons rise around the walker
      for (let i = 0; i < 5; i++) { const t0 = 33.6 + i * 0.45, q = P(t0, t0 + 2.4); if (q <= 0.01) continue;
        const x = 960 + (i - 2) * 150, y = C.lerp(GY - 30, 470 - Math.abs(i - 2) * -30, q) + Math.sin(T * 1.5 + i) * 8;
        C.glow(ctx, x, y, 60, [220, 255, 160], 0.7 * q); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([250, 255, 220], q); ctx.beginPath(); ctx.arc(x, y, 3.5, 0, 6.283); ctx.fill(); ctx.restore(); }
      B.fireflies(ctx, T, 0.8 * P(30.5, 33.5), { seed: 8, n: 26, box: [300, 380, 1320, 420] });
      ctx.restore();
      // near trunks framing the shot (outside the safe zone)
      [[150, 0.09], [330, 0.06], [1620, 0.07], [1800, 0.1]].forEach(([x, wf], i) => B.trunk(ctx, x + Math.sin(T * 0.2 + i) * 6 - (walk * 0.05) % 40, H + 40, 1300, 1300 * wf, 0.02 * (i - 1.5), "#010102", [140, 160, 220], 0.12 + 0.2 * open));
      C.dust(ctx, T, { n: 40, alpha: 0.12, seed: 3, warm: 0, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH1 el incendio: burning forest -> ash -> a cone opens -> green
ST1 = """
      const HZ = 600, GY = 840;
      const fire = 1 - P(5.6, 9.6), green = P(26.4, 31.0), after = P(9.6, 14.0), warmth = P(30.0, 43.0);
      D.sky(ctx, HZ, C.mixc(C.mixc([14, 12, 16], [26, 24, 34], warmth), [44, 14, 8], fire), C.mixc(C.mixc([44, 38, 40], [80, 70, 76], warmth), [150, 56, 22], fire), C.mixc(C.mixc([96, 82, 74], [210, 160, 120], warmth), [255, 120, 40], fire));
      C.clouds(ctx, T, { seed: 11, n: 12, y0: 40, y1: HZ - 120, alpha: 0.5 * (1 - 0.6 * warmth), warm: 0.3 * fire, drift: 14 });
      // camera: push in to the cone and back out
      const z = K([[0, 1.0], [15.4, 1.0], [17.8, 1.6], [25.6, 1.6], [28.4, 1.0], [44, 1.04]]);
      const CXo = 1100, CYo = GY - 6;
      ctx.save(); ctx.translate(CXo, 760); ctx.scale(z, z); ctx.translate(-CXo, -760);
      const rim = C.mixc(C.mixc([180, 170, 160], [255, 210, 160], warmth), [255, 140, 60], fire);
      B.row(ctx, T, { seed: 21, n: 22, y: HZ + 70, h0: 220, h1: 320, fill: "#120b0a", kind: "pine", burnt: after, x0: -200, x1: 2200 });
      C.fog(ctx, T, { seed: 12, n: 9, y0: HZ - 20, y1: HZ + 120, alpha: 0.25 + 0.2 * fire, color: C.mixc([90, 84, 84], [200, 90, 40], fire), drift: 12 });
      const XS = [260, 470, 660, 1290, 1480, 1700];
      XS.forEach((x, i) => { const h = 470 + (i % 3) * 70; B.pine(ctx, x, GY + 10, h, { fill: "#0a0605", rim: rim, rimA: 0.2 + 0.4 * fire, burnt: after, w: h * 0.05, sway: fire * Math.sin(T * 2 + i) });
        if (fire > 0.01) { B.flame(ctx, x, GY - h * 0.35, 130, T, fire, i + 3); B.flame(ctx, x + 10, GY - h * 0.7, 100, T + 1, fire * 0.9, i + 9); } });
      B.ground(ctx, GY, C.mixc([36, 32, 30], [70, 34, 20], fire), [6, 5, 5], 5, 3);
      if (fire > 0.01) for (let i = 0; i < 9; i++) B.flame(ctx, 120 + i * 210, GY + 6, 70, T + i, fire * 0.8, i + 30);
      // smoldering spots and ash
      if (after > 0.01) { const r = C.rng(41); for (let i = 0; i < 12; i++) { const x = r() * W, y = GY + 10 + r() * 40; C.glow(ctx, x, y, 30, [255, 110, 40], 0.3 * after * (1 - green) * (0.5 + 0.5 * Math.sin(T * 2 + i))); } }
      // seeds flying from the cone, landing where the sprouts come up
      const open = P(19.6, 22.2), fly = C.clamp((T - 23.0) / 2.6);
      const SP = [[860, GY + 4], [930, GY + 12], [1220, GY + 8], [1310, GY + 2], [760, GY + 14], [1400, GY + 10], [1000, GY + 16]];
      if (T > 23.0 && T < 26.6) SP.forEach(([sx, sy], i) => { const q = C.clamp(fly * 1.2 - i * 0.03); const x = C.lerp(CXo, sx, q), y = C.lerp(CYo - 60, sy, q) - Math.sin(q * Math.PI) * 120; ctx.save(); ctx.translate(x, y); ctx.rotate(T * 6 + i); ctx.fillStyle = "rgb(150,110,70)"; ctx.shadowColor = "rgba(255,220,160,0.8)"; ctx.shadowBlur = 8; ctx.beginPath(); ctx.ellipse(0, 0, 7, 3, 0, 0, 6.283); ctx.fill(); ctx.restore(); });
      // the person standing among the burnt trunks
      const core = bump(37.0, 44.5, 1.0);
      if (core > 0.01) C.glow(ctx, 760, GY - 175, 200, [190, 255, 150], 0.45 * core);
      C.person(ctx, 760, GY, 290, { fill: "#070505", rim: rim, rimA: 0.55, lean: -0.03 });
      // the serotinous cone on the ash
      C.glow(ctx, CXo, CYo - 50, 160, [255, 170, 90], 0.3 * Math.max(fire, P(18.6, 20.6) * (1 - P(25, 28))));
      B.cone(ctx, CXo, CYo, 1.35, open, "#2a1a10", [255, 190, 120], 0.5 + 0.3 * fire);
      // green: sprouts from the seeds, then all over the ash
      SP.forEach(([sx, sy], i) => B.sprout(ctx, sx, sy, 60 + (i % 3) * 14, P(26.4 + i * 0.4, 29.0 + i * 0.4), [130, 230, 110], 1, i + 1));
      { const r = C.rng(55); for (let i = 0; i < 26; i++) { const x = 80 + r() * 1760, y = GY + 4 + r() * 30, g = P(40.0 + r() * 2.6, 43.0 + r() * 1.5); if (x > 700 && x < 820) continue; B.sprout(ctx, x, y, 40 + r() * 40, g, [120, 220, 100], 0.9, i + 20); } }
      B.sprout(ctx, 800, GY + 2, 70, P(38.6, 41.0), [170, 255, 130], 1, 99);
      ctx.restore();
      B.ash(ctx, T, 0.7 * fire, { seed: 13, n: 140, col: [255, 160, 70], up: true, speed: 70, glow: true, size: 2 });
      B.ash(ctx, T, 0.55 * after * (1 - 0.7 * green), { seed: 14, n: 140, col: [180, 172, 168], speed: 26, wind: 6 });
      C.dust(ctx, T, { n: 30, alpha: 0.12 * warmth, seed: 15, warm: 0.6, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH2 las raíces: above ground each tree alone; below, a network
ST2 = """
      const GY = 760;
      const cy = K([[0, 0], [12.6, 0], [15.2, -330], [53, -330]]);
      const storm = bump(7.6, 12.6, 1.2);
      const net = P(15.0, 19.0), share = P(18.2, 20.4), heal = P(22.0, 27.6), lit = P(45.4, 48.0);
      ctx.save(); ctx.translate(0, cy);
      D.sky(ctx, GY, [8, 14, 22], [30, 50, 58], [90, 120, 110]);
      C.clouds(ctx, T, { seed: 23, n: 10, y0: 0, y1: GY - 300, alpha: 0.25 + 0.3 * storm, warm: 0, drift: 20 });
      C.fog(ctx, T, { seed: 24, n: 7, y0: GY - 120, y1: GY - 20, alpha: 0.18, color: [80, 110, 110], drift: 6 });
      B.row(ctx, T, { seed: 25, n: 18, y: GY - 30, h0: 200, h1: 300, fill: "#0c1416", kind: "pine", x0: -200, x1: 2200, sway: 0.4 + 2 * storm });
      // soil cross-section
      { const g = ctx.createLinearGradient(0, GY, 0, GY + 520); g.addColorStop(0, "rgb(34,24,16)"); g.addColorStop(1, "rgb(8,5,3)"); ctx.fillStyle = g; ctx.fillRect(-20, GY, W + 40, 700);
        const r = C.rng(26); ctx.fillStyle = "rgba(60,46,34,0.6)"; for (let i = 0; i < 60; i++) { ctx.beginPath(); ctx.ellipse(r() * W, GY + 40 + r() * 480, 6 + r() * 16, 4 + r() * 8, r() * 3, 0, 6.283); ctx.fill(); } }
      // trees: [x, h, seed]; index 1 is the sick one
      const TR = [[540, 430, 3], [760, 380, 5], [1200, 410, 7], [1420, 450, 9]];
      const rootC = (i) => C.mixc([120, 90, 60], [255, 210, 130], 0.3 * net + 0.5 * lit);
      const tips = TR.map(([x, h, sd], i) => B.roots(ctx, x, GY + 4, 260, C.clamp(P(12.8, 17.0) * 1.0), sd * 7, C.mixc([90, 66, 44], [255, 214, 140], 0.25 * net + 0.6 * lit), 0.9, 10));
      // the network linking the roots (mycelium), with pulses of food and water
      const links = [[0, 1], [1, 2], [2, 3], [0, 2], [1, 3]];
      ctx.save(); ctx.globalCompositeOperation = "lighter";
      links.forEach(([a, b], k) => { const xa = TR[a][0], xb = TR[b][0], ya = GY + 170 + (k % 2) * 60, yb = GY + 200 - (k % 3) * 30, mx = (xa + xb) / 2, my = GY + 290 + (k % 3) * 40;
        const g = C.clamp(net * 1.4 - k * 0.12); if (g <= 0.01) return;
        ctx.strokeStyle = C.rgba([255, 214, 150], (0.25 + 0.35 * lit) * g); ctx.lineWidth = 2; ctx.shadowColor = "rgba(255,200,120,0.8)"; ctx.shadowBlur = 10;
        ctx.beginPath(); ctx.moveTo(xa, ya); ctx.quadraticCurveTo(mx, my, C.lerp(xa, xb, g), C.lerp(ya, yb, g)); ctx.stroke();
        // pulses: toward the sick tree (index 1) while it heals, otherwise both ways
        const toSick = (b === 1 || a === 1) ? 1 : 0, rate = 0.5 + 0.8 * share;
        for (let j = 0; j < 3; j++) { let q = ((T * rate * 0.4 + j / 3 + k * 0.17) % 1); if (toSick && b === 1) q = 1 - q; if (share <= 0.01) continue;
          const x = (1 - q) * (1 - q) * xa + 2 * (1 - q) * q * mx + q * q * xb, y = (1 - q) * (1 - q) * ya + 2 * (1 - q) * q * my + q * q * yb;
          C.glow(ctx, x, y, 26, toSick ? [150, 230, 255] : [255, 220, 150], 0.8 * share * (toSick ? 1 : 0.6 + 0.4 * lit)); } });
      ctx.restore();
      // trees above ground
      TR.forEach(([x, h, sd], i) => { const sick = i === 1 ? 1 - heal : 0; const sway = (0.6 + 3 * storm) * Math.sin(T * (1.2 + 0.3 * i) + i);
        B.tree(ctx, x, GY + 6, h * (1 - 0.06 * sick), { fill: "#060807", rim: C.mixc([150, 190, 170], [255, 220, 160], lit), rimA: 0.3 + 0.2 * lit, seed: sd, bend: -0.12 * sick + 0.02 * sway, sway: sway * 0.3, crown: 0.34 - 0.1 * sick, col: C.mixc([40, 90, 50], [110, 100, 70], sick), colA: 0.2 });
        if (i === 1 && heal > 0.01 && heal < 0.99) C.glow(ctx, x, GY - h * 0.8, 200, [150, 230, 255], 0.3 * Math.sin(heal * Math.PI)); });
      // you, and then your people: lines of light join under your feet
      const PP = [[980, 0], [670, 39.0], [1310, 39.6]];
      const you = P(30.8, 32.0), mine = P(36.8, 38.6), held = P(38.8, 41.4), give = P(41.8, 44.4);
      PP.forEach(([x, t0], j) => { const a = j === 0 ? you : P(t0 - 1.4, t0 - 0.2) * mine; if (a <= 0.01) return;
        ctx.save(); ctx.globalAlpha = a; C.person(ctx, x, GY + 6, 250, { fill: "#060807", rim: [255, 214, 160], rimA: 0.6, lean: j === 0 ? 0.04 * (1 - held) : 0 }); ctx.restore(); });
      if (held > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineWidth = 3; ctx.shadowColor = "rgba(255,210,140,0.9)"; ctx.shadowBlur = 14;
        [[670, 980, held], [1310, 980, held], [980, 760, give], [980, 1200, give]].forEach(([xa, xb, g]) => { if (g <= 0.01) return; ctx.strokeStyle = C.rgba([255, 220, 160], 0.7 * g); ctx.beginPath(); ctx.moveTo(xa, GY + 10); ctx.quadraticCurveTo((xa + xb) / 2, GY + 150, C.lerp(xa, xb, g), C.lerp(GY + 10, GY + 10, g)); ctx.stroke(); });
        ctx.restore(); C.glow(ctx, 980, GY + 20, 160, [255, 210, 140], 0.4 * held); }
      if (lit > 0.01) C.glow(ctx, 980, GY + 200, 700, [255, 200, 120], 0.25 * lit);
      ctx.restore();
      M.rain(ctx, T, 0.6 * storm, { seed: 27, n: 200, ang: 0.25, speed: 1300 });
      C.dust(ctx, T, { n: 40, alpha: 0.12, seed: 28, warm: 0.5, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH3 el viento: the rigid tree breaks, the flexible one bends and rises
ST3 = """
      const GY = 850;
      const wind = K([[0, 0.3], [3.8, 0.3], [5.4, 1.0], [27.4, 1.0], [29.0, 0.5], [31.6, 0.5], [32.6, 0.85], [37.0, 0.85], [38.4, 0.25], [60, 0.25]]);
      const fl = M.flash(T, [4.6, 15.9, 33.2]);
      D.sky(ctx, GY - 200, [10, 13, 20], [40, 46, 58], C.mixc([90, 98, 112], [170, 160, 140], P(38, 47)));
      if (fl > 0.01) { ctx.save(); ctx.fillStyle = C.rgba([180, 195, 230], 0.35 * fl); ctx.fillRect(0, 0, W, GY); ctx.restore(); }
      C.clouds(ctx, T, { seed: 31, n: 14, y0: 20, y1: 480, alpha: 0.5, warm: 0, drift: -60 * wind - 10 });
      if (fl > 0.05) M.bolt(ctx, T < 10 ? 1560 : T < 25 ? 300 : 1640, 0, 520, T < 10 ? 3 : T < 25 ? 5 : 8, fl);
      const gust = (k) => wind * (0.75 + 0.25 * Math.sin(T * 3.1 + k));
      B.row(ctx, T, { seed: 32, n: 26, y: GY - 130, h0: 170, h1: 250, fill: "#2a303c", kind: "pine", bend: -0.12 * wind, sway: 2 * wind, x0: -200, x1: 2200 });
      C.fog(ctx, T, { seed: 33, n: 10, y0: GY - 220, y1: GY - 60, alpha: 0.35, color: [90, 100, 118], drift: -40 * wind });
      B.ground(ctx, GY, [18, 20, 24], [2, 2, 3], 5, 4);
      const rim = C.mixc([170, 190, 230], [235, 245, 255], fl);
      // the rigid tree (left): barely moves, then snaps
      const RX = 560, RH = 560, brk = T > 15.95, fall = Math.pow(C.prog(T, 15.95, 17.4), 1.6) * 2.3 - 0.12 * Math.sin(C.prog(T, 17.4, 18.2) * Math.PI);
      const rb = brk ? 0 : -0.025 * gust(1);
      B.tree(ctx, RX, GY + 6, RH, { fill: "#05060a", rim: rim, rimA: 0.5 + 0.4 * fl, seed: 17, bend: rb, w: RH * 0.1, crown: 0.3, s1: brk ? 0.55 : 1 });
      if (brk) { const [bx, by] = B.spine(RX, GY + 6, RH, 0, 0.55);
        ctx.save(); ctx.translate(bx, by); ctx.rotate(-fall); B.tree(ctx, 0, 6, RH * 0.45, { fill: "#05060a", rim: rim, rimA: 0.5 + 0.4 * fl, seed: 17, w: RH * 0.06, crown: 0.62 }); ctx.restore();
        // splinters
        const sp = bump(15.95, 18.4, 0.3); if (sp > 0.01) { const r = C.rng(34); ctx.save(); ctx.fillStyle = C.rgba([230, 220, 200], 0.8 * sp); for (let i = 0; i < 18; i++) { const q = C.prog(T, 15.95, 17.8), an = -Math.PI / 2 + (r() - 0.5) * 2.4, d = q * (60 + r() * 120); ctx.fillRect(bx + Math.cos(an) * d, by + Math.sin(an) * d + q * q * 120, 6, 2); } ctx.restore(); }
        C.glow(ctx, bx, by, 120, [230, 230, 255], 0.5 * bump(15.9, 17.0, 0.2)); }
      // the flexible tree (right): bends almost to the ground, then rises
      const FX = 1330, FH = 520;
      const fb = -(K([[0, 0.18], [18.0, 0.25], [21.4, 1.95], [24.4, 2.0], [26.8, 0.15], [32.4, 0.25], [34.4, 0.55], [37.2, 0.55], [38.8, 0.06], [60, 0.06]]) * (0.9 + 0.1 * Math.sin(T * 3.7)) + 0.04 * wind * Math.sin(T * 5));
      const fGlow = Math.max(bump(25.6, 28.6, 0.8), P(45.2, 47.4));
      if (fGlow > 0.01) C.glow(ctx, FX - 120, GY - 260, 320, [255, 220, 150], 0.4 * fGlow);
      B.tree(ctx, FX, GY + 6, FH, { fill: "#05060a", rim: C.mixc(rim, [255, 220, 160], fGlow), rimA: 0.55 + 0.3 * fl + 0.3 * fGlow, seed: 19, bend: fb, w: FH * 0.045, crown: 0.24, sway: -wind });
      // the person between them: leans into the wind, gives a little, stands tall again
      const give = bump(31.8, 37.4, 1.0), tall = P(44.6, 46.4);
      C.person(ctx, 820, GY, 280, { fill: "#05060a", rim: C.mixc(rim, [255, 220, 170], tall), rimA: 0.5 + 0.2 * tall, lean: 0.1 * wind * (1 - give) - 0.28 * give });
      // rain and flying leaves (wind blows to the left)
      M.rain(ctx, T, 0.8 * wind, { seed: 35, n: 300, ang: -0.55 * wind, speed: 1500 });
      B.ash(ctx, T, 0.9 * wind, { seed: 36, n: 60, col: [40, 70, 40], speed: 30, wind: -500 * wind, size: 3.5 });
      C.dust(ctx, T, { n: 40, alpha: 0.12, seed: 37, warm: 0.2, speed: 0.4 });
"""

# ---------------------------------------------------------------- CH4 los anillos: the stump, the rings, the rings inside you
ST4 = """
      const GY = 840;
      const toDisk = P(8.2, 9.8), toYou = P(27.4, 29.4);
      const W8 = [18, 16, 20, 4, 15, 17, 3, 19, 14, 5, 4, 18, 16, 3, 20, 15, 4, 17, 19, 3, 16, 14, 4, 18, 15, 3, 17];
      const nR = K([[0, 0], [6.4, 0], [8.4, 3], [14.6, 15], [22.8, 27], [60, 27]]);
      const thinGlow = Math.max(0.35 * bump(15.2, 23.4, 0.8), P(23.4, 25.0) * (1 - 0.3 * P(27.4, 29)));
      // A: a clearing at dusk with a cut stump
      if (toDisk < 0.99) { ctx.save(); ctx.globalAlpha = 1 - toDisk;
        D.sky(ctx, GY - 220, [14, 12, 24], [70, 50, 60], [220, 150, 100]); C.glow(ctx, 1250, GY - 220, 600, [255, 170, 110], 0.3);
        B.row(ctx, T, { seed: 41, n: 22, y: GY - 150, h0: 240, h1: 360, fill: "#120c12", kind: "mix", x0: -200, x1: 2200 });
        C.fog(ctx, T, { seed: 42, n: 8, y0: GY - 220, y1: GY - 100, alpha: 0.22, color: [150, 110, 110], drift: 6 });
        B.row(ctx, T, { seed: 43, n: 6, y: GY + 20, h0: 620, h1: 760, fill: "#070507", kind: "tree", x0: -200, x1: 2200, gap: [380, 1540], wf: 0.08 });
        B.ground(ctx, GY, [40, 30, 30], [6, 4, 4], 4, 5);
        const zA = K([[0, 1.0], [8.4, 1.25]]); ctx.translate(960, 760); ctx.scale(zA, zA); ctx.translate(-960, -760);
        // stump
        ctx.fillStyle = "#0b0706"; ctx.beginPath(); ctx.moveTo(800, GY + 6); ctx.lineTo(820, GY - 120); ctx.lineTo(1100, GY - 120); ctx.lineTo(1120, GY + 6); ctx.closePath(); ctx.fill();
        ctx.save(); ctx.translate(960, GY - 120); ctx.scale(1, 0.26); B.disk(ctx, 0, 0, W8.map((v) => v * 140 / 337), nR, { glow: 0 }); ctx.restore();
        C.person(ctx, 1240, GY, 280, { fill: "#070507", rim: [255, 190, 150], rimA: 0.55, lean: -0.05 });
        ctx.restore(); }
      // B: the rings seen from above
      if (toDisk > 0.01 && toYou < 0.99) { ctx.save(); ctx.globalAlpha = toDisk * (1 - toYou);
        ctx.fillStyle = "#070504"; ctx.fillRect(0, 0, W, H);
        const r = C.rng(44); for (let i = 0; i < 40; i++) C.soft(ctx, r() * W, r() * H, 80 + r() * 120, 60, [40, 50, 30], 0.3);
        const zB = K([[8, 1.08], [27.4, 0.96]]), rot = T * 0.01;
        ctx.translate(960, 500); ctx.scale(zB, zB); ctx.rotate(rot);
        const R = B.disk(ctx, 0, 0, W8, nR, { glow: thinGlow });
        C.glow(ctx, 0, 0, R * 1.2, [255, 200, 120], 0.15 * thinGlow);
        ctx.restore(); }
      // C: the person, with the rings inside
      if (toYou > 0.01) { ctx.save(); ctx.globalAlpha = toYou;
        D.sky(ctx, GY - 200, [6, 6, 12], [28, 22, 34], [96, 70, 70]);
        B.row(ctx, T, { seed: 45, n: 24, y: GY - 120, h0: 240, h1: 340, fill: "#0c0a10", kind: "pine", x0: -200, x1: 2200, sway: 0.5 + 2 * bump(34.6, 38.0, 1.0) });
        B.ground(ctx, GY, [22, 18, 20], [3, 2, 3], 4, 6);
        const hidden = bump(32.4, 37.4, 1.0), wind = bump(34.4, 38.0, 0.8), firm = P(38.0, 40.4);
        const cx = 960, cy = GY - 170;
        // rings around the heart: wide ones faint, thin ones bright
        let rad = 18; ctx.save(); ctx.globalCompositeOperation = "lighter";
        W8.forEach((wv, i) => { rad += wv * 0.72; const k = C.clamp(P(28.4, 32.0) * 27 - i); if (k <= 0) return; const thin = wv < 7;
          const a = (thin ? 0.75 : 0.16) * k * (1 - 0.8 * hidden) + (thin ? 0.4 * wind + 0.5 * firm : 0.1 * firm);
          ctx.strokeStyle = C.rgba(thin ? [255, 200, 120] : [220, 180, 140], a); ctx.lineWidth = thin ? 3 : 1.4; if (thin) { ctx.shadowColor = C.rgba([255, 180, 90], a); ctx.shadowBlur = 14; } else ctx.shadowBlur = 0;
          ctx.beginPath(); ctx.arc(cx, cy, rad, 0, 6.283); ctx.stroke(); });
        ctx.restore();
        C.glow(ctx, cx, cy, 200, [255, 200, 130], 0.3 + 0.3 * firm);
        C.person(ctx, cx, GY, 300, { fill: "#060508", rim: [255, 205, 160], rimA: 0.55 + 0.25 * firm, lean: 0 });
        D.wind(ctx, T, 0.8 * wind, { seed: 46, n: 120, col: [200, 190, 200], speed: 900, y0: 300, y1: 820 });
        ctx.restore(); }
      C.dust(ctx, T, { n: 40, alpha: 0.14, seed: 47, warm: 0.7, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH5 el árbol caído: the giant falls; life grows on the log; you rise
ST5 = """
      const GY = 840;
      const morning = P(24.0, 46.0);
      D.sky(ctx, GY - 200, C.mixc([10, 16, 18], [30, 46, 44], morning), C.mixc([40, 60, 58], [110, 140, 110], morning), C.mixc([110, 130, 110], [230, 220, 160], morning));
      B.beams(ctx, T, 0.3 + 0.5 * morning, { col: [230, 240, 200], x0: 300, dx: 260, skew: 0.3, n: 6, y0: -40, len: 1000 });
      B.row(ctx, T, { seed: 51, n: 26, y: GY - 110, h0: 260, h1: 380, fill: "#0e1814", kind: "pine", x0: -200, x1: 2200, sway: 0.3 });
      C.fog(ctx, T, { seed: 52, n: 9, y0: GY - 220, y1: GY - 60, alpha: 0.26, color: [120, 150, 130], drift: 6 });
      B.row(ctx, T, { seed: 53, n: 6, y: GY + 20, h0: 700, h1: 800, fill: "#060a08", kind: "tree", x0: -200, x1: 2200, gap: [300, 1620], wf: 0.08 });
      const shake = bump(6.6, 7.6, 0.2) * Math.sin(T * 60) * 8;
      const zl = K([[0, 1], [14.6, 1], [17.2, 1.3], [27.4, 1.3], [29.6, 1.0]]);
      ctx.save(); ctx.translate(0, shake); ctx.translate(820, 820); ctx.scale(zl, zl); ctx.translate(-820, -820);
      B.ground(ctx, GY, [26, 34, 26], [4, 5, 4], 5, 7);
      // the giant: stands, sways, falls to the left
      const BX = 1180, BH = 820, ang = -C.clamp(Math.pow(C.prog(T, 3.4, 6.6), 2.2)) * 1.514, pY = GY + 6 - 62 * C.ease(C.prog(T, 5.2, 6.6));
      const crownA = 1 - P(8.0, 14.0);
      ctx.save(); ctx.translate(BX, pY); ctx.rotate(ang + (T < 3.4 ? Math.sin(T * 1.2) * 0.01 : 0));
      B.trunk(ctx, 0, 0, BH, 130, 0, "#0a0806", [200, 235, 180], 0.45, 0, 1);
      if (crownA > 0.01) { ctx.save(); ctx.globalAlpha = crownA; B.crown(ctx, 0, -BH - 40, 230, 57, "#0a0806", [210, 230, 190], 0.25, 0, [40, 70, 40], 0.4); ctx.restore(); }
      // life on the log (in log space: y < 0 along the trunk; the top side faces -x after the fall)
      const moss = P(16.2, 20.0), mush = P(20.0, 21.6), fern = P(20.9, 22.6), tree = P(22.3, 24.6), glowN = P(42.6, 46.0);
      if (moss > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 40; i++) { const s = i / 40; if (s > moss) break; const y = -s * BH * 0.95, ww = 130 * (1 - 0.72 * s) / 2; C.soft(ctx, ww, y, 26, 14, [120, 200, 90], 0.5); } ctx.restore(); }
      [[0.22, 0.9], [0.4, 0.8], [0.63, 0.7], [0.8, 0.6]].forEach(([s, k], i) => { const ww = 130 * (1 - 0.72 * s) / 2; ctx.save(); ctx.translate(ww, -s * BH); ctx.rotate(-ang); B.mushroom(ctx, 0, 0, 1.4 * k, mush, [245, 205, 150]); ctx.restore(); });
      [[0.12, 1], [0.33, 0.9], [0.5, 0.8], [0.72, 0.7], [0.9, 0.55]].forEach(([s, k], i) => { const ww = 130 * (1 - 0.72 * s) / 2; ctx.save(); ctx.translate(ww, -s * BH - 18); ctx.rotate(-ang); B.fern(ctx, 0, 0, 70 * k, fern, [90, 190, 100], 1, i % 2 ? 1 : -1); ctx.restore(); });
      [[0.28, 1.0], [0.56, 0.85], [0.84, 0.7]].forEach(([s, k], i) => { const ww = 130 * (1 - 0.72 * s) / 2; ctx.save(); ctx.translate(ww, -s * BH + 10); ctx.rotate(-ang);
        const g = tree * (0.5 + 0.5 * glowN); if (glowN > 0.01) C.glow(ctx, 0, -60 * k, 120, [180, 255, 150], 0.4 * glowN);
        if (g > 0.01) B.pine(ctx, 0, 0, (90 + 90 * glowN) * k * C.eout(g), { fill: "#0b1a0e", rim: [170, 240, 140], rimA: 0.5 + 0.3 * glowN, tiers: 5, w: 6 }); ctx.restore(); });
      ctx.restore();
      // impact dust
      { const d = bump(6.5, 9.5, 0.4); if (d > 0.01) { const q = C.prog(T, 6.5, 9.5); for (let i = 0; i < 10; i++) C.soft(ctx, 300 + i * 90, GY - 20 - q * 60, 120 + q * 80, 50, [140, 150, 130], 0.3 * d); } }
      // stump at the base
      ctx.fillStyle = "#0a0806"; ctx.beginPath(); ctx.moveTo(BX - 60, GY + 8); ctx.lineTo(BX - 46, GY - 30); ctx.lineTo(BX + 46, GY - 20); ctx.lineTo(BX + 60, GY + 8); ctx.closePath(); ctx.fill();
      // you: on your knees by the log, then rising
      const pa = P(28.0, 29.2), kneel = K([[0, 0], [29.6, 0], [30.8, 1], [33.8, 1], [36.6, 0], [60, 0]]);
      if (pa > 0.01) { ctx.save(); ctx.globalAlpha = pa; const ph = 290 * (1 - 0.3 * kneel);
        if (P(36, 40) > 0.01) C.glow(ctx, 1330, GY - 160, 240, [200, 255, 160], 0.35 * P(36, 40));
        C.person(ctx, 1330, GY, ph, { fill: "#060806", rim: C.mixc([190, 220, 190], [230, 255, 190], P(36, 40)), rimA: 0.55, lean: 0.12 * kneel });
        B.sprout(ctx, 1260, GY + 4, 60, P(43.0, 45.4), [170, 255, 130], 1, 77); ctx.restore(); }
      ctx.restore();
      B.fireflies(ctx, T, 0.6 * glowN, { seed: 58, n: 20, box: [420, 520, 1080, 300], col: [200, 255, 150] });
      C.dust(ctx, T, { n: 60, alpha: 0.2, seed: 59, warm: 0.5, speed: 0.15 });
"""

# ---------------------------------------------------------------- CH6 cierre: sunrise in the forest, a young tree grows beside you
ST6 = """
      const GY = 850;
      const light = P(0.5, 6.4), fogUp = P(7.4, 10.2), gold = P(9.8, 14.0), dark = bump(40.2, 44.8, 1.2), end = P(46.8, 49.0);
      const sunX = 1240, sunY = C.lerp(GY - 140, GY - 380, P(0, 40));
      const L = light * (1 - 0.45 * dark);
      D.sky(ctx, GY - 120, C.mixc([10, 12, 24], [60, 70, 100], L), C.mixc([40, 34, 50], [230, 160, 100], L * (0.5 + 0.5 * gold)), C.mixc([100, 80, 80], [255, 214, 150], L));
      C.sun(ctx, sunX, sunY, 54, 0.3 + 0.7 * L, GY - 100);
      C.rays(ctx, sunX, sunY, T, 0.45 * L + 0.3 * end, 13, 1500);
      const z = K([[0, 1.12], [14, 1.0], [47, 1.06]]);
      ctx.save(); ctx.translate(960, 780); ctx.scale(z, z); ctx.translate(-960, -780);
      B.row(ctx, T, { seed: 61, n: 22, y: GY - 120, h0: 260, h1: 380, fill: C.rgba(C.mixc([12, 12, 18], [50, 32, 26], L), 1), kind: "pine", n2: 0, x0: -200, x1: 2200, sway: 0.3 });
      C.fog(ctx, T, { seed: 62, n: 10, y0: C.lerp(GY - 180, GY - 420, fogUp), y1: C.lerp(GY - 40, GY - 300, fogUp), alpha: 0.4 * (1 - 0.6 * fogUp), color: C.mixc([90, 90, 110], [255, 210, 160], L), drift: 8 });
      B.beams(ctx, T, 0.6 * L * (0.4 + 0.6 * gold), { col: [255, 210, 140], x0: 200, dx: 250, skew: -0.32, n: 7, y0: -40, len: 1100 });
      B.row(ctx, T, { seed: 63, n: 6, y: GY + 20, h0: 700, h1: 800, fill: "#0a0605", rim: [255, 200, 140], rimA: 0.3 * L, kind: "tree", x0: -200, x1: 2200, gap: [380, 1540], wf: 0.08 });
      B.ground(ctx, GY, C.mixc([20, 16, 18], [90, 62, 40], L), [8, 5, 4], 4, 8);
      // a path of gold light on the forest floor
      ctx.save(); ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 14; i++) { const q = i / 14; C.soft(ctx, C.lerp(500, 1300, q), GY + 10 + Math.sin(q * 6) * 6, 120, 16, [255, 200, 130], 0.18 * gold * (1 - dark * 0.5)); } ctx.restore();
      // the young tree that grows with each lesson remembered
      const REC = [20.3, 22.8, 25.2, 28.0, 30.9], grow = REC.reduce((s, t0) => s + 0.2 * P(t0, t0 + 1.6), 0) * 0.85 + 0.15 * P(36.8, 39.0);
      const TX = 1150, TH = C.lerp(60, 400, grow);
      C.glow(ctx, TX, GY - TH * 0.7, 140 + TH * 0.5, [255, 220, 150], 0.3 * gold + 0.3 * end);
      B.tree(ctx, TX, GY + 6, TH, { fill: "#0b0705", rim: [255, 214, 160], rimA: 0.35, seed: 64, w: 8 + TH * 0.06, crown: 0.36, col: [140, 170, 70], colA: 0.14 * L, sway: Math.sin(T * 0.8) * 0.4 });
      // the five lights of the lessons, one by one
      const COL = [[255, 150, 70], [255, 214, 150], [190, 230, 255], [255, 190, 110], [170, 255, 140]];
      REC.forEach((t0, i) => { const a = P(t0, t0 + 0.8) * (1 - 0.6 * P(33.6, 36.0)) + 0.5 * end; if (a <= 0.01) return; const x = 700 + i * 130, y = 360 - Math.sin(i / 4 * Math.PI) * 30 + Math.sin(T * 1.4 + i) * 6;
        C.glow(ctx, x, y, 70, COL[i], 0.8 * a); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([255, 250, 230], a); ctx.beginPath(); ctx.arc(x, y, 4, 0, 6.283); ctx.fill(); ctx.restore(); });
      // you walk out of the dark into the clearing
      const px = K([[0, 620], [14.2, 900], [60, 900]]), walking = T < 14.0;
      C.person(ctx, px, GY, 290, { fill: "#0b0706", rim: C.mixc([170, 180, 220], [255, 214, 160], L), rimA: 0.6, walk: walking ? T * 4.4 : null });
      ctx.restore();
      B.fireflies(ctx, T, 0.5 * gold * (1 - dark), { seed: 65, n: 24, box: [380, 380, 1160, 420], col: [255, 230, 160] });
      C.dust(ctx, T, { n: 80, alpha: 0.3 * L, seed: 66, warm: 1, speed: 0.2 });
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Lo que el bosque<br>te enseña", 1.2, 9.6, "font-size:96px", "kick", "QUIET MIND"),
        ("El bosque enseña.", 32.0, None, "font-size:90px; color:#e8efff", None, None)],
    1: [("I · El incendio", 0.0, 7.0, "font-size:84px; color:#ffe0c8", None, None),
        ("Lo que el fuego te quitó,<br>también lo hizo brotar.", 40.0, None, "font-size:80px; color:#eaffdc", None, None)],
    2: [("II · Las raíces", 0.0, 7.0, "font-size:84px; color:#e6f2ea", None, None),
        ("Ningún árbol fuerte<br>es fuerte solo.", 27.3, 33.2, "font-size:88px; color:#ffe6c4", None, None),
        ("Lo que te mantiene vivo<br>está debajo.", 45.5, None, "font-size:84px; color:#ffe6c4", None, None)],
    3: [("III · El viento", 0.0, 7.0, "font-size:84px; color:#e6ecf6", None, None),
        ("El que se dobla,<br>vuelve a levantarse.", 45.5, None, "font-size:88px; color:#ffe6c4", None, None)],
    4: [("IV · Los anillos", 0.0, 7.0, "font-size:84px; color:#ffe2cc", None, None),
        ("Los años que casi te rompen<br>te hacen firme.", 38.1, None, "font-size:78px; color:#ffe2bf", None, None)],
    5: [("V · El árbol caído", 0.0, 7.0, "font-size:84px; color:#e6f6e6", None, None),
        ("Ninguna caída<br>es el final.", 42.7, None, "font-size:96px; color:#eaffdc", None, None)],
    6: [("Ahora sabes cómo<br>crece un árbol.", 37.2, 42.4, "font-size:90px; color:#fff1de", None, None),
        ("No te estás perdiendo.<br>Estás creciendo.", 44.8, None, "font-size:88px; color:#fff1de", "kick", "QUIET MIND")],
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
        else: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {max(a + off + 3.0, dur - 1.4):.2f});\n' if i < n - 1 else ""
        if kk:
            markup += f'    <div id="{cid}-k{j}" class="kick hbt" style="top:62px;">{ktxt}</div>\n'
            js += f'    tl.fromTo("#{cid}-k{j}", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "none" }}, {a + off + 0.6:.2f});\n'
            if b is not None: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {b + off:.2f});\n'
    if i == n - 1:
        js += f'    tl.to(S("#{cid}-wrap"), {{ opacity: 0, duration: 1.2, ease: "none" }}, {dur - 1.4:.2f});\n'
    S.append((cid, start, dur, 0.0 if i == 0 else 1.0, markup, stage, js))

CUES = [(a, b, t) for a, b, t in _T['cues']]
