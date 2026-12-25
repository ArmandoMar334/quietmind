import json as _json
_T = _json.load(open('/home/claude/vL04/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, M = window.MAR, B = window.BOS, E = window.EST, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const K = (k) => D.keys(k, T), KC = (k) => D.kc(k, T);
      const bump = (a, b, r) => M.bump(T, a, b, r);
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: someone small on a hill under an enormous sky
ST0 = """
      const z = K([[0, 1.6], [3.0, 1.6], [9.5, 1.0], [29, 1.0], [35.5, 1.1], [40, 1.1]]);
      const sk = 0.45 + 0.55 * P(4.5, 9.5), more = P(23.0, 28.5);
      D.sky(ctx, 900, [2, 3, 10], [7, 10, 28], C.mixc([18, 22, 48], [30, 34, 70], more));
      ctx.save(); ctx.translate(960, 720); ctx.scale(z, z); ctx.translate(-960, -720);
      E.milky(ctx, T, (0.55 + 0.45 * more) * sk, { x0: 160, y0: 980, x1: 1780, y1: -160, w: 250, seed: 3 });
      D.stars(ctx, T, sk, 41, 460, 880, 0);
      E.shoot(ctx, 1560, 150, 2.55, 420, C.prog(T, 25.4, 26.6), 1);
      E.shoot(ctx, 420, 120, 0.7, 300, C.prog(T, 7.2, 8.1), 0.7);
      const yAt = D.dune(ctx, { base: 930, amps: [100, 18], freqs: [0.0021, 0.008], phases: [-0.45, 0.6], top: [12, 14, 26], bot: [2, 2, 5], rim: [140, 160, 235], rimA: 0.35, depth: 260 });
      D.dune(ctx, { base: 1010, amps: [60, 20], freqs: [0.003, 0.011], phases: [2.0, 1.0], top: [5, 6, 12], bot: [1, 1, 3], rim: [120, 140, 220], rimA: 0.15, depth: 200 });
      const PX = 960, GY = yAt(PX) + 6, PH = 300;
      // the light inside you, dimming ("algo en ti se apagó")
      const inner = 0.55 * (1 - P(20.6, 22.6)) + 0.1;
      C.glow(ctx, PX, GY - PH * 0.6, 90, [255, 200, 140], inner * 0.5);
      C.person(ctx, PX, GY, PH, { fill: "#04050a", rim: [150, 170, 240], rimA: 0.5 });
      // five lesson stars arc above
      const COL = [[200, 215, 255], [255, 230, 190], [180, 255, 220], [220, 225, 255], [255, 170, 120]];
      for (let i = 0; i < 5; i++) { const t0 = 33.6 + i * 0.4, q = P(t0, t0 + 1.4); if (q <= 0.01) continue;
        E.star(ctx, PX + (i - 2) * 175, 470 - (2 - Math.abs(i - 2)) * 55 + Math.sin(T + i) * 4, 0.9, COL[i], q, T); }
      ctx.restore();
      C.dust(ctx, T, { n: 30, alpha: 0.1, seed: 3, warm: 0, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH1 la luz que viaja: a beam from a star reaches you; then your own lights set out
ST1 = """
      const z = K([[0, 1.0], [23.0, 1.0], [25.4, 1.3], [31.0, 1.3], [34.5, 1.0], [45, 1.0]]);
      const CX = K([[0, 960], [23.0, 960], [25.4, 1180], [31.0, 1180], [34.5, 960], [45, 960]]);
      D.sky(ctx, 900, [2, 3, 9], [6, 9, 24], [18, 22, 46]);
      ctx.save(); ctx.translate(CX, 640); ctx.scale(z, z); ctx.translate(-960, -640);
      E.milky(ctx, T, 0.4, { x0: -100, y0: 260, x1: 2000, y1: 60, w: 170, seed: 5 });
      D.stars(ctx, T, 0.8, 52, 320, 880, 0);
      const SX = 600, SY = 380;
      E.star(ctx, SX, SY, 1.7, [190, 210, 255], 1, T);
      const yAt = D.dune(ctx, { base: 900, amps: [26, 10], freqs: [0.002, 0.009], phases: [0.3, 1.0], top: [10, 12, 22], bot: [2, 2, 5], rim: [130, 150, 220], rimA: 0.28, depth: 220 });
      D.rock(ctx, 1500, 905, 220, 70, "#05060b", 4); D.rock(ctx, 380, 905, 260, 60, "#05060b", 9);
      const PX = 1260, GY = yAt(PX) + 4, PH = 300, EX = PX + 6, EY = GY - PH * 0.875;
      // the light leaving the star, years in the dark, reaching your eyes
      const f = (q) => [C.lerp(SX, EX, q), C.lerp(SY, EY, q) - Math.sin(q * Math.PI) * 60];
      if (T > 7.2 && T < 17.4) E.packet(ctx, f, C.clamp((T - 7.4) / 9.4), 1 - P(16.9, 17.4), [200, 220, 255], 0.16, 1.1);
      // faint dotted path it travelled
      { const a = 0.35 * P(8, 10) * (1 - P(31, 33)); if (a > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([170, 190, 255], a);
        for (let k = 0; k <= 60; k++) { const q = k / 60; if (q > (T - 7.4) / 9.4) break; const [x, y] = f(q); ctx.beginPath(); ctx.arc(x, y, 1.6, 0, 6.283); ctx.fill(); } ctx.restore(); } }
      // more light on the way, unseen
      for (let j = 0; j < 4; j++) { const q = ((T - 17.0) / 9.4 - j * 0.25); if (T < 17.0 || T > 23.0 || q < 0 || q > 1) continue; E.packet(ctx, f, q, 0.7 * (1 - P(22.0, 23.0)), [200, 220, 255], 0.12, 0.8); }
      const arrive = bump(16.4, 21.5, 1.0);
      C.glow(ctx, EX, EY, 140, [200, 220, 255], 0.55 * arrive);
      C.person(ctx, PX, GY, PH, { fill: "#04050a", rim: C.mixc([150, 170, 240], [220, 230, 255], arrive), rimA: 0.5 + 0.3 * arrive, flip: true });
      // your own lights: effort, a hard decision, a day you did not quit
      const L0 = [25.9, 27.1, 28.7], go = C.clamp((T - 31.2) / 17.0);
      const DEST = [[260, 140], [380, 60], [140, 230]];
      L0.forEach((t0, i) => { const born = P(t0, t0 + 0.8); if (born <= 0.01) return;
        const hx = PX - 40 + i * 36, hy = GY - PH * 0.5 - i * 26 - 10 * Math.sin(T * 1.6 + i);
        const g = (q) => [C.lerp(hx, DEST[i][0], q), C.lerp(hy, DEST[i][1], q) - Math.sin(q * Math.PI) * 80];
        const q = C.ease(go) * 0.85 * (1 - i * 0.06);
        if (T < 31.2) { C.glow(ctx, hx, hy, 60, [255, 220, 160], 0.7 * born); C.glow(ctx, hx, hy, 12, [255, 255, 240], born); }
        else E.packet(ctx, g, q, 1, [255, 214, 150], 0.22, 0.9); });
      ctx.restore();
      C.dust(ctx, T, { n: 30, alpha: 0.1, seed: 7, warm: 0.2, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH2 la oscuridad: stars hidden by day and by city lights; they appear when it all goes dark
ST2 = """
      const day = bump(8.6, 11.8, 0.9), city = P(11.6, 12.8) * (1 - P(16.6, 19.4)), wild = P(18.8, 21.0);
      const hide = Math.max(day, 0.88 * city);
      D.sky(ctx, 900, C.mixc([3, 4, 12], [70, 120, 200], day), C.mixc(C.mixc([8, 11, 28], [120, 170, 225], day), [60, 34, 30], city * 0.8), C.mixc(C.mixc([20, 24, 50], [200, 220, 240], day), [190, 100, 50], city));
      const sa = (1 - hide) * (0.75 + 0.25 * wild);
      E.milky(ctx, T, sa * (0.35 + 0.65 * wild), { x0: 300, y0: 980, x1: 1650, y1: -160, w: 240, seed: 9 });
      D.stars(ctx, T, sa, 61, 480, 760, 0);
      // the brightest ones: still there in the day (ghost rings)
      const BR = [[620, 340], [1300, 300], [880, 430], [1120, 520], [700, 560], [1380, 470]];
      BR.forEach(([x, y], i) => { E.star(ctx, x, y, 0.7, [210, 225, 255], sa, T, 0.6);
        const g = 0.5 * day; if (g > 0.01) { ctx.save(); ctx.strokeStyle = C.rgba([255, 255, 255], g); ctx.lineWidth = 2; ctx.setLineDash([4, 6]); ctx.beginPath(); ctx.arc(x, y, 14, 0, 6.283); ctx.stroke(); ctx.restore(); } });
      // the city on the horizon: windows go off one by one
      E.city(ctx, T, 760, city, { seed: 33, h0: 40, h1: 240, fill: C.rgba(C.mixc([5, 6, 11], [60, 80, 110], day), 1) });
      const yAt = D.dune(ctx, { base: 960, amps: [150, 20], freqs: [0.0018, 0.008], phases: [-0.2, 0.4], top: C.mixc([10, 12, 22], [50, 60, 70], day), bot: [2, 2, 5], rim: C.mixc([140, 160, 230], [255, 170, 110], city), rimA: 0.3, depth: 260 });
      const PX = 960, GY = yAt(PX) + 6, PH = 290;
      // the strength that only shows in the dark
      const inner = 0.08 + 0.25 * P(29.2, 31.5) + 0.45 * P(31.5, 34.4) + 0.3 * P(38.2, 40.5);
      C.glow(ctx, PX, GY - PH * 0.62, 260 * inner + 40, [255, 210, 140], 0.6 * inner);
      if (inner > 0.5) C.rays(ctx, PX, GY - PH * 0.62, T, (inner - 0.5) * 1.2, 11, 700);
      C.person(ctx, PX, GY, PH, { fill: "#04050a", rim: C.mixc(C.mixc([150, 170, 240], [255, 190, 140], city), [255, 220, 170], C.clamp(inner * 1.2 - 0.3)), rimA: 0.55 });
      C.glow(ctx, PX, GY - PH * 0.62, 26, [255, 245, 220], C.clamp(inner * 1.3 - 0.1));
      C.dust(ctx, T, { n: 30, alpha: 0.1, seed: 9, warm: 0.3, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH3 las constelaciones: loose dots up close; step back and the figures appear; your life's dots connect
ST3 = """
      const z = K([[0, 3.0], [11.8, 3.0], [16.0, 1.0], [60, 1.0]]);
      D.sky(ctx, 900, [2, 3, 10], [7, 9, 26], [20, 22, 48]);
      ctx.save(); ctx.translate(960, 460); ctx.scale(z, z); ctx.translate(-960, -460);
      E.milky(ctx, T, 0.3, { x0: 1900, y0: 900, x1: 100, y1: -150, w: 200, seed: 13 });
      D.stars(ctx, T, 0.85, 71, 420, 860, 0);
      const fadeC = 1 - 0.85 * P(27.4, 29.4);
      const lineAt = (pts, t0, dur, a, col) => { const g = C.clamp((T - t0) / dur); if (g <= 0 || a <= 0.01) return; const n = pts.length - 1, upto = g * n;
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(col, 0.75 * a); ctx.lineWidth = 2.4; ctx.shadowColor = C.rgba(col, 0.9); ctx.shadowBlur = 12; ctx.lineCap = "round";
        ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let k = 1; k <= Math.ceil(upto); k++) { const f = Math.min(1, upto - (k - 1)); ctx.lineTo(C.lerp(pts[k - 1][0], pts[k][0], f), C.lerp(pts[k - 1][1], pts[k][1], f)); } ctx.stroke(); ctx.restore(); };
      // the hunter, the cross, the road
      const HUN = [[640, 330], [585, 380], [612, 470], [648, 465], [684, 460], [596, 580], [725, 575], [715, 370]];
      const hunL = [HUN[0], HUN[1], HUN[2], HUN[3], HUN[4], HUN[6], HUN[4], HUN[7], HUN[0]], hunL2 = [HUN[2], HUN[5]];
      const CRO = [[1010, 330], [1020, 560], [935, 445], [1095, 450]];
      const ROA = [[1150, 600], [1205, 540], [1250, 500], [1310, 470], [1360, 420], [1420, 390]];
      lineAt(hunL, 16.6, 1.3, fadeC, [180, 205, 255]); lineAt(hunL2, 17.4, 0.5, fadeC, [180, 205, 255]);
      lineAt([CRO[0], CRO[1]], 18.4, 0.6, fadeC, [255, 225, 180]); lineAt([CRO[2], CRO[3]], 18.8, 0.6, fadeC, [255, 225, 180]);
      lineAt(ROA, 20.0, 1.2, fadeC, [190, 255, 220]);
      [...HUN, ...CRO, ...ROA].forEach(([x, y], i) => E.star(ctx, x, y, 0.55 + 0.15 * (i % 3), [210, 222, 255], 0.35 + 0.65 * fadeC, T, 0.5));
      // ground and you
      const yAt = D.dune(ctx, { base: 930, amps: [40, 12], freqs: [0.0024, 0.01], phases: [0.8, 0.2], top: [11, 12, 24], bot: [2, 2, 5], rim: [140, 160, 230], rimA: 0.3, depth: 220 });
      const PX = K([[0, 1180], [28.2, 1000], [30.2, 1180], [60, 1180]]), walking = T > 28.2 && T < 30.1, GY = yAt(PX) + 4, PH = 270;
      const back = P(39.4, 40.4);
      // your life's moments: loose dots that become a road up to where you stand
      const DOT = [[520, 660], [610, 540], [720, 610], [800, 470], [905, 530], [985, 400], [1085, 450], [1180, 345]];
      const BORN = [37.0, 30.1, 37.4, 37.8, 32.1, 38.2, 34.3, 38.6];
      const join = C.clamp((T - 39.8) / 3.8), glowJ = P(44.4, 46.0);
      if (join > 0) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 214, 150], 0.8); ctx.lineWidth = 3; ctx.shadowColor = "rgba(255,200,120,0.9)"; ctx.shadowBlur = 14 + 16 * glowJ; ctx.lineCap = "round";
        const upto = join * (DOT.length - 1); ctx.beginPath(); ctx.moveTo(DOT[0][0], DOT[0][1]); for (let k = 1; k <= Math.ceil(upto); k++) { const f = Math.min(1, upto - (k - 1)); ctx.lineTo(C.lerp(DOT[k - 1][0], DOT[k][0], f), C.lerp(DOT[k - 1][1], DOT[k][1], f)); } ctx.stroke();
        // and down to you
        const j2 = P(43.4, 44.4); if (j2 > 0) { ctx.setLineDash([6, 8]); ctx.beginPath(); ctx.moveTo(DOT[7][0], DOT[7][1]); ctx.lineTo(DOT[7][0], C.lerp(DOT[7][1], GY - PH - 20, j2)); ctx.stroke(); }
        ctx.restore(); }
      DOT.forEach(([x, y], i) => { const a = P(BORN[i], BORN[i] + 0.8); if (a <= 0.01) return; const dim = T < 39.8 ? 0.6 : 1; E.star(ctx, x, y, 0.75 + 0.35 * glowJ, i < 7 ? [255, 214, 160] : [255, 240, 200], a * dim, T, 0.7); });
      if (glowJ > 0) C.glow(ctx, 850, 500, 600, [255, 200, 120], 0.12 * glowJ);
      if (z < 1.5) { ctx.save(); ctx.globalAlpha = C.clamp((1.5 - z) * 2); C.person(ctx, PX, GY, PH, { fill: "#04050a", rim: C.mixc([150, 170, 240], [255, 214, 160], glowJ), rimA: 0.55, walk: walking ? T * 4.2 : null, flip: back > 0.5 }); ctx.restore(); }
      ctx.restore();
      C.dust(ctx, T, { n: 30, alpha: 0.1, seed: 13, warm: 0.2, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH4 la luna: full, thin, gone; but always whole. You have phases too
ST4 = """
      const HZ = 700, MX = 800, MY = 430, MR = 125;
      const ph = K([[0, 0], [7.9, 0], [12.4, 0.43], [13.3, 0.5], [20.5, 0.5], [23.8, 0.98], [26.4, 1.0], [28.6, 1.3], [30.4, 1.46], [31.2, 1.46], [35.8, 2.0], [60, 2.0]]);
      const ghost = P(14.6, 16.8) * (1 - 0.6 * P(24, 26)) + 0.4 * bump(31.2, 36.0, 1);
      const fr = E.lit(ph), sunB = bump(20.4, 24.2, 0.9), row = bump(32.6, 38.0, 0.9);
      D.sky(ctx, HZ + 20, [2, 3, 10], [8, 11, 28], C.mixc([16, 20, 42], [30, 38, 70], fr));
      D.stars(ctx, T, 0.8 - 0.3 * fr, 81, 360, HZ, 0);
      if (sunB > 0.01) { C.glow(ctx, 1980, MY, 900, [255, 200, 130], 0.35 * sunB); ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createLinearGradient(1920, MY, MX, MY); g.addColorStop(0, C.rgba([255, 214, 150], 0.16 * sunB)); g.addColorStop(1, C.rgba([255, 214, 150], 0)); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(1920, MY - 200); ctx.lineTo(MX + 40, MY - MR * 0.9); ctx.lineTo(MX + 40, MY + MR * 0.9); ctx.lineTo(1920, MY + 200); ctx.closePath(); ctx.fill(); ctx.restore(); }
      E.moon(ctx, MX, MY, MR, ph, 1, ghost);
      // the cycle, small, across the sky
      for (let i = 0; i < 8; i++) { const a = C.clamp(row * 1.6 - i * 0.08); if (a <= 0.01) continue; const q = i / 7, x = C.lerp(520, 1400, q), y = 250 + Math.pow(q * 2 - 1, 2) * 40;
        E.moon(ctx, x, y, 22, 0.5 + i / 8, a, 0.6); }
      // water
      { const g = ctx.createLinearGradient(0, HZ, 0, H); g.addColorStop(0, C.rgba(C.mixc([10, 14, 30], [26, 32, 60], fr), 1)); g.addColorStop(1, "rgb(1,2,5)"); ctx.fillStyle = g; ctx.fillRect(0, HZ, W, H - HZ); }
      { ctx.save(); ctx.globalCompositeOperation = "lighter"; const r = C.rng(83); for (let i = 0; i < 70; i++) { const q = i / 70, y = HZ + 6 + q * q * 330, w = (30 + r() * 90) * (0.5 + q), x = MX + (r() - 0.5) * (40 + q * 160) + Math.sin(T * 1.3 + i) * 8;
        ctx.fillStyle = C.rgba([220, 230, 255], (0.08 + 0.3 * r()) * fr * (1 - q * 0.6)); ctx.fillRect(x - w / 2, y, w, 2); } ctx.restore(); }
      D.dune(ctx, { base: HZ + 2, amps: [24, 8], freqs: [0.004, 0.015], phases: [0, 1], top: [4, 5, 10], bot: [4, 5, 10], rim: [140, 160, 220], rimA: 0.15 * fr, depth: 20 });
      { ctx.save(); ctx.fillStyle = C.rgba(C.mixc([12, 14, 24], [8, 9, 16], 0.5), 1); ctx.beginPath(); ctx.moveTo(1010, H + 10); ctx.quadraticCurveTo(1060, 850, 1200, 838); ctx.lineTo(1950, 820); ctx.lineTo(1950, H + 10); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = C.rgba([160, 180, 240], 0.25 + 0.3 * fr); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(1050, 900); ctx.quadraticCurveTo(1070, 850, 1200, 838); ctx.lineTo(1950, 820); ctx.stroke(); ctx.restore(); }
      const PX = 1230, GY = 840, PH = 270;
      // you shine with the cycle too
      const yourFr = T < 24.5 ? 0.4 : fr;
      C.glow(ctx, PX, GY - PH * 0.55, 240, [190, 210, 255], 0.35 * yourFr);
      C.person(ctx, PX, GY, PH, { fill: "#04050a", rim: [190, 205, 255], rimA: 0.2 + 0.55 * yourFr, flip: true });
      C.dust(ctx, T, { n: 30, alpha: 0.1, seed: 15, warm: 0, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH5 la estrella que se derrumba: collapse, explosion, the dust that makes you
ST5 = """
      const SX = 960, SY = 470, X0 = 10.7;
      D.sky(ctx, 1080, [1, 1, 5], [3, 4, 12], [6, 6, 16]);
      D.stars(ctx, T, 0.55, 91, 300, 1080, 0);
      const weak = P(4.5, 8.0), col = P(8.5, 10.4);
      const R = K([[0, 150], [4.5, 150], [8.0, 175], [8.5, 175], [10.4, 7], [10.7, 5]]);
      if (T < X0 + 0.2) { const fl = 1 - 0.25 * weak * (0.5 + 0.5 * Math.sin(T * 7)) ;
        C.glow(ctx, SX, SY, R * 3.2, C.mixc([255, 140, 80], [255, 90, 60], weak), 0.5 * fl);
        ctx.save(); const g = ctx.createRadialGradient(SX - R * 0.2, SY - R * 0.2, R * 0.1, SX, SY, R); g.addColorStop(0, C.rgba(C.mixc([255, 220, 170], [255, 240, 220], col), fl)); g.addColorStop(0.7, C.rgba(C.mixc([255, 120, 60], [200, 70, 50], weak), fl)); g.addColorStop(1, C.rgba([120, 30, 20], 0.0));
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(SX, SY, R, 0, 6.283); ctx.fill(); ctx.restore();
        if (col > 0.01) C.glow(ctx, SX, SY, 60, [255, 255, 255], col); }
      const ex = T - X0, flash = bump(X0 - 0.1, X0 + 1.4, 0.2), end = 1 - 0.55 * bump(12.0, 13.6, 0.5);
      if (flash > 0.01) { C.glow(ctx, SX, SY, 1400, [255, 240, 220], 0.7 * flash); C.glow(ctx, SX, SY, 300, [255, 255, 255], flash); }
      if (ex > 0) {
        const sp = 1 - Math.exp(-ex * 0.55);
        E.nebula(ctx, T, SX, SY, 120 + 620 * sp, 0.9 * Math.min(1, ex * 0.8) * end * (1 - 0.35 * P(19, 23)), { seed: 41, spin: 0.02, n: 30 });
        // shock ring
        const rr = 60 + ex * 520; if (ex < 3.2) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([200, 220, 255], 0.5 * (1 - ex / 3.2)); ctx.lineWidth = 6; ctx.shadowColor = "rgba(180,210,255,0.9)"; ctx.shadowBlur = 24; ctx.beginPath(); ctx.ellipse(SX, SY, rr, rr * 0.8, 0, 0, 6.283); ctx.stroke(); ctx.restore(); }
        // stardust: thrown out, then part of it gathers into you
        const r = C.rng(97), BP = E.bodyPts(960, 880, 380, 320, 11), gather = P(18.6, 23.4), hold = 1 - 0.0 * P(30, 32);
        ctx.save(); ctx.globalCompositeOperation = "lighter";
        for (let i = 0; i < 520; i++) { const an = r() * 6.283, v = 0.25 + r() * r() * 1.0, d = (200 + 900 * v) * sp, k = r(), c = k < 0.33 ? [255, 120, 90] : k < 0.66 ? [235, 240, 255] : [150, 190, 255];
          let x = SX + Math.cos(an) * d + Math.sin(T * 0.3 + i) * 6, y = SY + Math.sin(an) * d * 0.8 + Math.cos(T * 0.3 + i) * 6;
          let a = 0.8 * end * (0.4 + 0.6 * r());
          if (i < BP.length) { const q = C.ease(C.clamp(gather * 1.25 - BP[i][2] * 0.25)); x = C.lerp(x, BP[i][0], q); y = C.lerp(y, BP[i][1], q); a = C.lerp(a, 0.95, q) * hold; }
          ctx.fillStyle = C.rgba(c, a); ctx.beginPath(); ctx.arc(x, y, 1.2 + r() * 1.8, 0, 6.283); ctx.fill(); }
        ctx.restore();
        // the iron of your blood, the calcium of your bones
        const iron = P(19.0, 20.4), bone = P(20.9, 22.3), body = P(22.6, 25.0);
        if (iron > 0.01) C.glow(ctx, 960, 880 - 380 * 0.6, 240, [255, 90, 70], 0.4 * iron * (1 - 0.5 * body));
        if (bone > 0.01) C.glow(ctx, 960, 880 - 380 * 0.45, 300, [230, 236, 255], 0.3 * bone * (1 - 0.4 * body));
        if (body > 0.01) { ctx.save(); ctx.globalAlpha = 0.85 * body; C.person(ctx, 960, 880, 380, { fill: "#06050a", rim: [255, 200, 160], rimA: 0.5 }); ctx.restore(); E.starPerson(ctx, T, 960, 880, 380, body, { n: 300, seed: 12, cols: [[255, 120, 90], [235, 240, 255], [150, 190, 255], [255, 220, 170]] }); }
        // new stars are born from what fell
        const NS = [[620, 330], [1320, 380], [720, 640], [1240, 650], [520, 520], [1420, 540], [960, 300]];
        NS.forEach(([x, y], i) => { const a = P(37.6 + i * 0.5, 38.6 + i * 0.5); if (a > 0.01) E.star(ctx, x, y, 0.8 + 0.2 * (i % 3), i % 2 ? [255, 220, 170] : [190, 215, 255], a, T); });
      }
      C.dust(ctx, T, { n: 30, alpha: 0.08, seed: 17, warm: 0.4, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH6 cierre: the stars leave one by one, dawn, you are made of stars
ST6 = """
      const L = P(0.5, 13.0), gold = P(9.0, 16.0), end = P(44.0, 50.0);
      D.sky(ctx, 900, C.mixc([2, 3, 10], [40, 60, 110], L), C.mixc([8, 10, 28], [190, 120, 110], L), C.mixc([20, 24, 50], [255, 190, 120], gold));
      E.fadeStars(ctx, T, P(5.6, 9.0), { seed: 101, n: 360, hz: 880 });
      E.milky(ctx, T, 0.6 * (1 - P(1, 7)), { x0: 160, y0: 980, x1: 1780, y1: -160, w: 250, seed: 3 });
      const sunX = 1330, sunY = K([[0, 990], [9.4, 930], [16, 850], [52, 770]]);
      C.sun(ctx, sunX, sunY, 58, 0.25 + 0.75 * gold, 880);
      C.rays(ctx, sunX, sunY, T, 0.45 * gold + 0.25 * end, 13, 1500);
      const z = K([[0, 1.1], [16, 1.0], [52, 1.06]]);
      ctx.save(); ctx.translate(960, 760); ctx.scale(z, z); ctx.translate(-960, -760);
      const yAt = D.dune(ctx, { base: 930, amps: [100, 18], freqs: [0.0021, 0.008], phases: [-0.45, 0.6], top: C.mixc([12, 14, 26], [70, 46, 40], L), bot: [4, 3, 4], rim: C.mixc([140, 160, 235], [255, 200, 140], gold), rimA: 0.45, depth: 260 });
      D.dune(ctx, { base: 1010, amps: [60, 20], freqs: [0.003, 0.011], phases: [2.0, 1.0], top: C.mixc([5, 6, 12], [36, 24, 22], L), bot: [1, 1, 3], rim: [255, 190, 130], rimA: 0.2 * gold, depth: 200 });
      const PX = 960, GY = yAt(PX) + 6, PH = 280;
      // the five lessons, remembered one by one
      const REC = [17.8, 20.5, 23.7, 25.9, 28.2], COL = [[200, 215, 255], [255, 230, 190], [255, 214, 150], [220, 225, 255], [255, 170, 120]];
      const into = P(45.6, 47.6);
      REC.forEach((t0, i) => { const a = P(t0, t0 + 0.8) * (1 - 0.3 * P(31, 33)); if (a <= 0.01) return;
        const x0 = PX + (i - 2) * 175, y0 = 470 - (2 - Math.abs(i - 2)) * 55 + Math.sin(T + i) * 4, x = C.lerp(x0, PX, into), y = C.lerp(y0, GY - PH * 0.6, into);
        E.star(ctx, x, y, 0.9 * (1 - 0.5 * into), COL[i], a * (1 - 0.6 * into), T); });
      const inner = 0.15 + 0.4 * P(35.0, 37.0) + 0.45 * into;
      C.glow(ctx, PX, GY - PH * 0.6, 200 + 200 * into, [255, 214, 150], 0.45 * inner);
      C.person(ctx, PX, GY, PH, { fill: "#0a0607", rim: C.mixc([170, 180, 230], [255, 214, 160], L), rimA: 0.6 });
      E.starPerson(ctx, T, PX, GY, PH, 0.9 * into, { n: 240, seed: 21 });
      ctx.restore();
      C.dust(ctx, T, { n: 70, alpha: 0.25 * L, seed: 19, warm: 1, speed: 0.2 });
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Lo que las estrellas<br>te enseñan", 1.2, 9.6, "font-size:96px", "kick", "QUIET MIND"),
        ("El cielo enseña.", 32.0, None, "font-size:90px; color:#e8efff", None, None)],
    1: [("I · La luz que viaja", 0.0, 7.0, "font-size:84px; color:#e4ecff", None, None),
        ("Tu luz ya va en camino.", 36.6, None, "font-size:88px; color:#ffe6c4", None, None)],
    2: [("II · La oscuridad", 0.0, 7.0, "font-size:84px; color:#e6ecf6", None, None),
        ("Hay cosas en ti que<br>solo se ven de noche.", 38.0, None, "font-size:84px; color:#ffe6c4", None, None)],
    3: [("III · Las constelaciones", 0.0, 7.0, "font-size:84px; color:#e6ecf6", None, None),
        ("Lo que faltaba<br>era distancia.", 25.0, 28.4, "font-size:88px; color:#e6ecf6", None, None),
        ("Los puntos se conectan<br>cuando miras atrás.", 44.6, None, "font-size:82px; color:#ffe6c4", None, None)],
    4: [("IV · La luna", 0.0, 7.0, "font-size:84px; color:#e6ecf6", None, None),
        ("No estás incompleto.<br>Estás en otra fase.", 38.6, None, "font-size:84px; color:#e8eeff", None, None)],
    5: [("V · La estrella que se derrumba", 0.0, 7.0, "font-size:72px; color:#ffe0cc", None, None),
        ("Estás hecho de lo que quedó<br>después de una caída.", 28.0, 33.0, "font-size:76px; color:#ffe6d6", None, None),
        ("Lo que se derrumba<br>también siembra.", 37.4, None, "font-size:88px; color:#ffe6c4", None, None)],
    6: [("Ahora sabes de qué<br>estás hecho.", 35.0, 40.6, "font-size:90px; color:#fff1de", None, None),
        ("No te estás apagando.<br>Estás hecho de estrellas.", 43.5, None, "font-size:84px; color:#fff1de", "kick", "QUIET MIND")],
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

_fix = {"De día, la luz del sol las tapa. En la ciudad,": "De día, la luz del sol las tapa.",
        "las luces de las calles no te dejan verlas. Tienes que alejarte,": "En la ciudad, las luces de las calles no te dejan verlas.",
        "apagar todo y esperar en la oscuridad…": "Tienes que alejarte, apagar todo y esperar en la oscuridad…"}
_split = {"Pero el cielo nocturno lleva miles de años enseñando lo mismo a quien se detiene a mirarlo.": ["Pero el cielo nocturno lleva miles de años", "enseñando lo mismo a quien se detiene a mirarlo."],
          "Pero la luna nunca se rompe. Nunca pierde un pedazo. Siempre está completa.": ["Pero la luna nunca se rompe.", "Nunca pierde un pedazo. Siempre está completa."]}
CUES = []
for a, b, t in _T['cues']:
    t = _fix.get(t, t)
    if t in _split:
        p1, p2 = _split[t]; m = round(a + (b - a) * len(p1) / (len(p1) + len(p2)), 2)
        CUES += [(a, m, p1), (m + 0.05, b, p2)]
    else: CUES.append((a, b, t))
