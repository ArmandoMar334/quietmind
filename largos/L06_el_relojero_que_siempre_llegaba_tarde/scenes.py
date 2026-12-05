import json as _json
_T = _json.load(open('/home/claude/vL06/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, A = window.AVE, R = window.REL, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const K = (k) => D.keys(k, T), KC = (k) => D.kc(k, T);
      const peak = (c, w) => C.clamp(1 - Math.abs(T - c) / w);
      const FLOOR = 960, BY = 785;
      const WARM = [255, 196, 128], GOLD = [255, 214, 150], COLD = [170, 195, 240];
      // interior of the workshop: wall, wainscot, floor
      const room = (wc, fl) => { const g = ctx.createLinearGradient(0, 0, 0, FLOOR); g.addColorStop(0, C.rgba(C.mixc(wc, [0, 0, 0], 0.65), 1)); g.addColorStop(1, C.rgba(wc, 1));
        ctx.fillStyle = g; ctx.fillRect(0, 0, W, FLOOR); ctx.fillStyle = "rgba(0,0,0,0.32)"; ctx.fillRect(0, FLOOR - 170, W, 170);
        ctx.fillStyle = C.rgba(fl || [8, 6, 5], 1); ctx.fillRect(0, FLOOR, W, H - FLOOR); };
      // night or dawn sky with town, used inside windows
      const outside = (sky, lit, o) => { o = o || {}; D.sky(ctx, o.hz || 760, sky[0], sky[1], sky[2]); if (o.stars) D.stars(ctx, T, o.stars, o.seed || 3, 20, 600, 0);
        if (o.moon) D.moon(ctx, o.moon[0], o.moon[1], o.moon[2] || 20, 0.9);
        R.town(ctx, T, Object.assign({ base: o.hz || 760, lit: lit, fill: o.fill || "#0b0a0c", seed: o.tseed || 21, scale: o.sc || 0.6, tower: o.tower ?? null, towerH: 360, glow: o.glow ?? 0.2 }, o.town || {})); };
      const tomas = (x, y, h, o) => C.person(ctx, x, y, h, Object.assign({ fill: "#070505", rim: WARM, rimA: 0.6 }, o || {}));
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: a town where every clock is right; the one lit shop window; the man who is always late
ST0 = """
      const plazaA = C.clamp((T - 24.9) / 0.35) * (1 - C.clamp((T - 30.7) / 0.35));
      const dip = Math.max(peak(25.1, 0.45), peak(30.9, 0.45));
      if (plazaA < 0.5) {
        // --- A: the town at night, then the push into the lit workshop window
        const HZ = 820, lightsOn = P(4.8, 6.0), lamps = P(6.4, 7.4), towerG = P(8.0, 9.0);
        const flow = P(10.2, 14.6), push = P(15.0, 21.5), back = P(30.8, 35.5);
        D.sky(ctx, HZ, [4, 6, 14], [16, 20, 40], [44, 46, 70]);
        D.stars(ctx, T, 0.8, 7, 260, HZ, T * 0.003);
        D.moon(ctx, 1560, 190, 24, 0.85);
        const z = T < 30.8 ? K([[0, 1.5], [9.0, 1.0], [15.0, 1.0], [21.5, 2.15], [30.8, 2.3]]) : C.lerp(2.3, 1.55, back);
        const fx = T < 15 ? K([[0, 1330], [9, 960]]) : 960, fy = T < 15 ? K([[0, 420], [9, 600]]) : C.lerp(600, 655, push);
        ctx.save(); ctx.translate(960, 560); ctx.scale(z, z); ctx.translate(-fx, -fy);
        const wins = R.town(ctx, T, { base: HZ, lit: 0.25 + 0.5 * lightsOn, fill: "#0b0b10", tower: 1430, towerH: 540, time: 9 * 3600 + 58 * 60 + T, glow: 0.25 + 0.4 * towerG, seed: 23, scale: 1.0, x0: -500, x1: 2400 });
        // street & plaza lamps
        ctx.fillStyle = "#08080c"; ctx.fillRect(-500, HZ, 2900, 400);
        [300, 640, 1280, 1620].forEach((lx, i) => { ctx.fillStyle = "#060608"; ctx.fillRect(lx - 4, HZ - 150, 8, 150); ctx.fillRect(lx - 14, HZ - 160, 28, 14);
          if (lamps > 0.01) { C.glow(ctx, lx, HZ - 150, 90, WARM, 0.6 * lamps); C.glow(ctx, lx, HZ + 10, 160, WARM, 0.12 * lamps); } });
        // the workshop facade in the middle of the street (in front of the tower)
        const sx = 760, sw = 400, sy = 520, sh = 280;
        ctx.fillStyle = "#0d0b0b"; ctx.fillRect(sx - 120, sy - 160, sw + 240, HZ - sy + 160); ctx.fillStyle = "#060505"; ctx.beginPath(); ctx.moveTo(sx - 150, sy - 160); ctx.lineTo(sx + sw / 2, sy - 260); ctx.lineTo(sx + sw + 150, sy - 160); ctx.closePath(); ctx.fill();
        ctx.fillStyle = "#050404"; ctx.fillRect(sx + sw + 20, sy + 40, 80, HZ - sy - 40);
        // shop sign: a clock hanging from a bracket
        ctx.fillStyle = "#050404"; ctx.fillRect(sx - 110, sy - 70, 90, 6); R.clock(ctx, sx - 40, sy - 30, 26, { h: 10, m: 8, face: [230, 200, 150], glow: 0.25 * lamps, case: "#050404" });
        R.win(ctx, sx, sy, sw, sh, () => {
          room([46, 32, 24], [14, 10, 8]);
          ctx.save(); ctx.translate(sx - 4, sy); ctx.scale(0.265, 0.265);
          R.wall(ctx, T, { box: [100, 160, 1500, 600], n: 16, seed: 5, rmin: 34, rmax: 64, lx: 900, ly: 640, lr: 800 });
          R.lamp(ctx, 1150, BY, 1, { reach: 250, tall: 270, spread: 420, pool: 420 });
          R.bench(ctx, 660, 1300, BY, FLOOR, { rim: WARM, rimA: 0.6 });
          R.worker(ctx, 560, FLOOR, 380, { rim: WARM, rimA: 0.7, work: T * 7, loupe: 0.5 });
          R.gear(ctx, 780, 760, 26, 12, T * 0.8, { fill: "#3a2a1a" }); R.gear(ctx, 822, 766, 16, 10, -T * 1.2, { fill: "#3a2a1a" });
          ctx.restore();
        }, { fill: "#060505", bar: 10 });
        C.glow(ctx, sx + sw / 2, sy + sh / 2, 420, WARM, 0.22);
        // little clocks leaving every window and flying into the shop
        if (flow > 0.01 && flow < 0.999) { const r = C.rng(9); for (let i = 0; i < 18; i++) { const w = wins[Math.floor(r() * wins.length)]; if (!w) continue; const d = r() * 0.45, q = C.eout(C.clamp((flow - d) / 0.55));
            if (q <= 0 || q >= 1) continue; const x0 = w[0] + 7, y0 = w[1] + 10, x1 = sx + sw / 2 + (r() - 0.5) * 200, y1 = sy + sh / 2 + (r() - 0.5) * 80;
            const x = C.lerp(x0, x1, q), y = C.lerp(y0, y1, q) - Math.sin(Math.PI * q) * 120; R.clock(ctx, x, y, 9, { h: r() * 12, m: r() * 60, face: GOLD, glow: 0.6, case: "#2a1d10" }); } }
        // passer-by who stops at the window (you)
        if (back > 0.01) { const px = C.lerp(500, 690, C.prog(T, 30.8, 33.6)); ctx.save(); ctx.globalAlpha = back; C.person(ctx, px, HZ + 2, 150, { fill: "#050608", rim: COLD, rimA: 0.6, walk: T < 33.6 ? T * 5 : null }); ctx.restore(); }
        ctx.restore();
        C.fog(ctx, T, { seed: 4, n: 6, y0: 700, y1: 900, alpha: 0.12, color: [70, 76, 110], drift: 6 });
      } else {
        // --- B: the plaza; everyone gathered at a lit door, the clockmaker running late, the door closes
        const T2 = T - 25.0, HZ = 800;
        D.sky(ctx, HZ, [8, 8, 20], [30, 26, 50], [80, 60, 70]);
        R.town(ctx, T, { base: HZ, lit: 0.6, fill: "#0b0a0f", tower: 1500, towerH: 380, time: 20 * 3600 + 4 * 60 + T2 * 40, glow: 0.5, seed: 41, scale: 0.85 });
        ctx.fillStyle = "#08070a"; ctx.fillRect(0, HZ, W, H - HZ);
        // the lit door with friends
        const shut = P(4.6, 5.4) + 0 * T2, dx = 1180, dTop = 560;
        ctx.fillStyle = "#0e0c0e"; ctx.fillRect(dx - 160, dTop - 140, 320, HZ - dTop + 140);
        const doorW = 120 * (1 - C.ease(C.prog(T2, 3.4, 4.4)));
        ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(WARM, 0.75); ctx.fillRect(dx - 60, dTop, doorW, HZ - dTop); ctx.restore();
        if (doorW > 2) C.glow(ctx, dx - 60 + doorW / 2, HZ - 60, 260, WARM, 0.4 * doorW / 120);
        const gone = P(2.2, 3.4);
        [[1020, 230], [1070, 210], [1290, 225], [1335, 200]].forEach(([x, h], i) => { const a = 1 - C.clamp(gone * 1.6 - i * 0.15); if (a <= 0.01) return; ctx.save(); ctx.globalAlpha = a;
          const xx = C.lerp(x, dx - 10, C.clamp(gone * 1.4 - i * 0.1)); C.person(ctx, xx, HZ + 4, h, { fill: "#060507", rim: WARM, rimA: 0.4, flip: i < 2 ? false : true, walk: gone > 0.01 ? T * 5 + i : null }); ctx.restore(); });
        // Tomás running in from the left
        const tx = K([[25.0, 380], [29.2, 900], [31, 920]]), run = 1 - P(29.0, 29.6);
        tomas(tx, HZ + 4, 270, { walk: T * 11 * run, lean: 0.2 * run });
      }
      if (dip > 0.01) { ctx.fillStyle = C.rgba([0, 0, 0], dip); ctx.fillRect(0, 0, W, H); }
      C.dust(ctx, T, { n: 50, alpha: 0.16, seed: 4, warm: 0.4, speed: 0.15 });
"""

# ---------------------------------------------------------------- CH1 el sueño: the night workshop, the blueprint of the perfect clock, holding time in his palm
ST1 = """
      const bp = P(4.0, 6.5) * (1 - P(15.0, 17.0)), build = P(15.5, 25.0), nightLapse = C.prog(T, 15.5, 25.5);
      const stand = P(37.4, 39.0), freeze = C.clamp((T - 40.4) / 1.6), lose = P(45.0, 46.5);
      // wall-clock time: normal, freezes in his palm (40.4-44), then races (45+)
      const Tw = T < 40.4 ? T : T < 45.0 ? 40.4 + (1 - Math.pow(1 - C.clamp((T - 40.4) / 1.6), 2)) * 0.8 : 41.2 + Math.pow(T - 45.0, 2) * 60;
      room([40, 28, 20]);
      const z = K([[0, 1.08], [25.5, 1.0], [28, 0.94], [36, 0.94], [39, 1.04], [50, 1.1]]);
      ctx.save(); ctx.translate(960, 760); ctx.scale(z, z); ctx.translate(-960, -760);
      // window on the left: the town asleep, the moon sweeping across the nights
      const mq = nightLapse > 0 && nightLapse < 1 ? (nightLapse * 3) % 1 : 0.35, townLit = T < 26 ? 0.5 : 0.5 * (1 - P(26.2, 28.0));
      R.win(ctx, 110, 260, 300, 380, () => { outside([[6, 8, 18], [16, 20, 40], [40, 44, 70]], townLit, { hz: 600, stars: 0.8, moon: [C.lerp(120, 400, mq), 330 - Math.sin(Math.PI * mq) * 50, 18], tower: 300, sc: 0.45 }); }, { fill: "#070505" });
      C.cone(ctx, 260, 270, FLOOR, 200, 520, 0.05, 0);
      R.wall(ctx, Tw, { box: [470, 260, 1880, 640], n: 26, seed: 17, rmin: 22, rmax: 54, lx: 1000, ly: 640, lr: 820, swing: T > 40.4 && T < 45 ? 1 - freeze : 1 });
      const [hx, hy] = R.lamp(ctx, 1260, BY, 1, { reach: 250, tall: 270, spread: 420, pool: 420 });
      R.bench(ctx, 860, 1500, BY, FLOOR, { rim: WARM, rimA: 0.55 });
      // the movement being built on the bench: gears fly in and lock together
      const G = [[990, 742, 34, 16], [1046, 724, 22, 12], [1030, 768, 16, 10], [952, 760, 14, 9], [1086, 752, 26, 14], [1010, 708, 12, 8]];
      const r = C.rng(12);
      G.forEach(([gx, gy, gr, n], i) => { const sx = 600 + r() * 900, sy = 300 + r() * 300, q = C.eout(C.clamp((build - i * 0.12) / 0.4)), done = T < 15.5 ? (i < 2 ? 1 : 0) : q;
        const x = C.lerp(sx, gx, done), y = C.lerp(sy, gy, done) - Math.sin(Math.PI * done) * 60 * (T > 15.5 ? 1 : 0);
        const vis = T < 15.5 ? (i < 2 ? 1 : 0) : C.clamp(build * 4 - i * 0.4);
        R.gear(ctx, x, y, gr, n, (i % 2 ? -1 : 1) * Tw * (0.6 + 0.2 * i), { fill: "#3a2a1a", rim: GOLD, rimA: 0.35, a: vis }); });
      // Tomás seated, working; then he stands with a glowing clock in his palm
      if (stand < 0.5) R.worker(ctx, 760, FLOOR, 380, { rim: WARM, rimA: 0.6, work: T * (T > 15.5 && T < 25.5 ? 14 : 5), loupe: 0.45 - 0.45 * stand, hunch: 1 - 0.3 * Math.sin(T * 1.6) * P(33.0, 34.5) * (1 - P(36, 37)) });
      else { const op = 0.62, s = 400 / 180, ang = C.lerp(0.06, 1.75, op), px = 740, py = FLOOR;
        ctx.save(); ctx.globalAlpha = C.clamp((stand - 0.5) * 3); A.person(ctx, px, py, 400, { fill: "#070505", rim: WARM, rimA: 0.6, open: op * 0.5 }); ctx.restore();
        const hxp = px + s * (23 + 58 * Math.sin(ang * 0.5 + 0.03)), hyp = py + s * (-130 + 58 * Math.cos(ang * 0.5 + 0.03)) - 26;
        const pa = C.clamp((stand - 0.5) * 3) * (1 - lose), hm = R.hms(Tw * 1.0 + 7 * 3600);
        R.clock(ctx, hxp + 8, hyp, 30, { h: hm.h, m: hm.m, s: hm.s, face: GOLD, glow: 0.7 * pa + 0.3 * peak(40.6, 0.6), a: pa, case: "#3a2610", rim: GOLD, rimA: 0.8 });
        if (lose > 0.01 && lose < 1) { const rr = C.rng(3); for (let i = 0; i < 26; i++) { const an = rr() * 6.283, d = lose * (60 + rr() * 260); C.glow(ctx, hxp + Math.cos(an) * d, hyp + Math.sin(an) * d - lose * 80, 10, GOLD, 0.8 * (1 - lose)); } } }
      ctx.restore();
      // the blueprint of the perfect clock, drawn in light above the bench
      if (bp > 0.01) { const bx = 1180, by = 445, br = 165; ctx.save(); ctx.globalAlpha = bp; ctx.globalCompositeOperation = "lighter";
        const col = [255, 220, 160]; ctx.strokeStyle = C.rgba(col, 0.75); ctx.lineWidth = 2; ctx.shadowColor = C.rgba(col, 0.9); ctx.shadowBlur = 12;
        const dr = P(4.0, 9.0); ctx.beginPath(); ctx.arc(bx, by, br, -1.5708, -1.5708 + 6.283 * dr); ctx.stroke(); ctx.beginPath(); ctx.arc(bx, by, br * 0.86, -1.5708, -1.5708 + 6.283 * dr); ctx.stroke();
        for (let i = 0; i < 60; i++) { if (i / 60 > dr) break; const an = i / 60 * 6.283, r0 = br * (i % 5 === 0 ? 0.74 : 0.8); ctx.beginPath(); ctx.moveTo(bx + Math.sin(an) * r0, by - Math.cos(an) * r0); ctx.lineTo(bx + Math.sin(an) * br * 0.86, by - Math.cos(an) * br * 0.86); ctx.stroke(); }
        ctx.restore();
        R.gear(ctx, bx - 40, by + 20, 60, 18, T * 0.3, { line: col, lineA: 0.5 * bp, lw: 1.6, glowB: 8 }); R.gear(ctx, bx + 52, by - 34, 38, 12, -T * 0.47, { line: col, lineA: 0.5 * bp, lw: 1.6, glowB: 8 }); R.gear(ctx, bx + 40, by + 70, 26, 10, T * 0.7, { line: col, lineA: 0.45 * bp, lw: 1.4, glowB: 8 });
        ctx.save(); ctx.globalAlpha = bp; ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(col, 0.9); ctx.lineWidth = 4; ctx.lineCap = "round"; const hm = R.hms(T * 1.0);
        ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx + Math.sin(hm.s / 60 * 6.283) * br * 0.78, by - Math.cos(hm.s / 60 * 6.283) * br * 0.78); ctx.stroke(); ctx.restore();
        R.thread(ctx, T, 860, 560, bx - br, by + 40, P(5.0, 7.0), 0.4 * bp, col); }
      // a tick pulse in the room while the town sleeps (28.8-34.7)
      const tickA = P(28.4, 29.2) * (1 - P(35.0, 36.0)); if (tickA > 0.01) { const ph = T % 1; C.glow(ctx, 1000, 520, 700, WARM, 0.06 * tickA * (1 - ph)); }
      C.dust(ctx, T, { n: 70, alpha: 0.22, seed: 8, warm: 1, speed: 0.12, box: [700, 380, 1400, 900] });
"""

# ---------------------------------------------------------------- CH2 un minuto más: the street; the shop window and the home across it; years go by
ST2 = """
      const HZ = 840, eve = P(0, 18), years = C.prog(T, 29.0, 40.0);
      const zoom = P(18.6, 20.6) * (1 - P(28.2, 30.0)), endIn = P(41.0, 45.0);
      const season = years; // 0 autumn -> 1 winter
      D.sky(ctx, HZ, C.mixc([30, 26, 40], [6, 8, 18], eve), C.mixc([120, 76, 70], [20, 22, 42], eve), C.mixc([230, 140, 90], [46, 46, 70], eve));
      D.stars(ctx, T, 0.7 * eve, 13, 150, 600, 0);
      const z = 1.2 + 0.6 * zoom + 0.06 * endIn, fx = C.lerp(975, 700, Math.max(zoom, endIn * 0.6)), fy = C.lerp(600, 640, Math.max(zoom, endIn * 0.6));
      ctx.save(); ctx.translate(960, 560); ctx.scale(z, z); ctx.translate(-fx, -fy);
      R.town(ctx, T, { base: HZ - 60, lit: 0.2 + 0.5 * eve, fill: C.rgba(C.mixc([40, 26, 30], [12, 12, 18], eve), 1), tower: 960, towerH: 300, time: 19 * 3600 + T * 30 + years * 40000, glow: 0.4 * eve, seed: 31, scale: 0.55 });
      ctx.fillStyle = "#09080a"; ctx.fillRect(-200, HZ, W + 400, 400);
      // left building: the workshop
      ctx.fillStyle = "#100c0c"; ctx.fillRect(420, 360, 540, HZ - 360); ctx.fillStyle = "#070606"; ctx.beginPath(); ctx.moveTo(400, 360); ctx.lineTo(690, 230); ctx.lineTo(980, 360); ctx.closePath(); ctx.fill();
      R.win(ctx, 500, 470, 380, 290, () => { room([60, 40, 28], [16, 12, 9]);
        ctx.save(); ctx.translate(490, 470); ctx.scale(0.27, 0.27);
        R.wall(ctx, T, { box: [100, 160, 1500, 600], n: 16, seed: 7, rmin: 34, rmax: 64, lx: 900, ly: 640, lr: 800 });
        R.lamp(ctx, 1150, BY, 1, { reach: 250, tall: 270, spread: 420, pool: 420 }); R.bench(ctx, 660, 1360, BY, FLOOR, { rim: WARM, rimA: 0.6 });
        R.worker(ctx, 560, FLOOR, 380, { rim: WARM, rimA: 0.7, work: T * 6, loupe: 0.4 });
        const mins = Math.floor(C.clamp((T - 21.2) / 2.1, 0, 3)); const hm = { h: 8 + (20 + mins) / 60, m: 20 + mins };
        R.clock(ctx, 860, 690, 80, { h: hm.h, m: hm.m, s: (T * 1) % 60, face: GOLD, glow: 0.3 + 0.5 * zoom, case: "#2a1a0e", rim: GOLD, rimA: 0.5 + 0.4 * (peak(21.4, 0.4) + peak(23.5, 0.4) + peak(25.6, 0.4)) });
        ctx.restore(); }, { fill: "#060505" });
      C.glow(ctx, 690, 615, 380, WARM, 0.18);
      // right building: home, where Lucía waits
      ctx.fillStyle = "#0f0c0e"; ctx.fillRect(1020, 300, 520, HZ - 300); ctx.fillStyle = "#070607"; ctx.beginPath(); ctx.moveTo(1000, 300); ctx.lineTo(1280, 190); ctx.lineTo(1560, 300); ctx.closePath(); ctx.fill();
      const homeLit = 1 - 0.85 * P(33.6, 35.0) + 0.85 * P(36.0, 37.4), waitA = 1 - P(33.0, 34.6), family = P(36.0, 37.6);
      R.win(ctx, 1110, 430, 340, 270, () => { ctx.fillStyle = C.rgba(C.mixc([12, 10, 12], [120, 80, 50], homeLit), 1); ctx.fillRect(1110, 430, 340, 270); C.glow(ctx, 1280, 600, 260, WARM, 0.35 * homeLit);
        // the table
        ctx.fillStyle = "#0a0707"; ctx.fillRect(1130, 640, 300, 14);
        // Lucía grows a little over the years, then stops waiting
        if (waitA > 0.01) { ctx.save(); ctx.globalAlpha = waitA; const lh = C.lerp(140, 200, years); R.woman(ctx, 1230, 700, lh, { fill: "#0a0707", rim: WARM, rimA: 0.35, flip: true }); ctx.restore(); }
        // the cake: candles burn down 12-17
        const cake = (1 - P(28.0, 30.0)); if (cake > 0.01) { ctx.save(); ctx.globalAlpha = cake; ctx.fillStyle = "#0a0707"; ctx.fillRect(1310, 612, 70, 28); const burn = 1 - P(12.5, 16.8);
          for (let i = 0; i < 4; i++) { const cx = 1320 + i * 16, ch = 6 + 12 * burn; ctx.fillRect(cx, 612 - ch, 3, ch); if (burn > 0.05 && T > 11) C.glow(ctx, cx + 1.5, 606 - ch, 16, [255, 190, 110], 0.9 * burn); }
          if (T > 16.6 && T < 20) { const sm = C.prog(T, 16.6, 20); for (let i = 0; i < 4; i++) { ctx.fillStyle = C.rgba([180, 180, 190], 0.25 * (1 - sm)); ctx.beginPath(); ctx.arc(1321 + i * 16 + Math.sin(T * 3 + i) * 6, 600 - sm * 60, 4 + sm * 10, 0, 6.283); ctx.fill(); } } ctx.restore(); }
        // life goes on without him: a family at the table
        if (family > 0.01) { ctx.save(); ctx.globalAlpha = family; [[1170, 170, false], [1260, 150, true], [1350, 190, true]].forEach(([x, h, f], i) => R.woman(ctx, x, 700 + Math.sin(T * 2 + i) * 1.5, h, { fill: "#0a0707", rim: WARM, rimA: 0.35, flip: f })); ctx.restore(); }
      }, { fill: "#060506" });
      C.glow(ctx, 1280, 565, 340, WARM, 0.16 * homeLit);
      // friends walk by to the plaza and stop looking at his window
      const passes = [[8.0, 0], [10.0, 1], [29.0, 2], [31.0, 3]];
      passes.forEach(([t0, k]) => { const q = C.prog(T, t0, t0 + 6.5); if (q <= 0 || q >= 1) return; const n = k < 2 ? 3 : 2 - (k - 2);
        for (let i = 0; i < n; i++) { const x = C.lerp(-100, 2000, q) - i * 46, look = k < 2 && x > 560 && x < 820; C.person(ctx, x, HZ + 30 + i * 4, 180 - i * 8, { fill: "#060507", rim: WARM, rimA: 0.25, walk: T * 6 + i, flip: false }); } });
      // season: leaves then snow
      if (season < 0.6) { const rr = C.rng(4); ctx.save(); for (let i = 0; i < 22; i++) { const ph = (T * (0.08 + rr() * 0.06) + rr()) % 1, x = rr() * W + Math.sin(T + i) * 40, y = -40 + ph * (HZ + 80); ctx.fillStyle = C.rgba([170, 90, 50], 0.6 * (1 - season / 0.6) * Math.min(1, eve * 3 + 0.3)); ctx.save(); ctx.translate(x, y); ctx.rotate(T * 2 + i); ctx.fillRect(-5, -2, 10, 4); ctx.restore(); } ctx.restore(); }
      ctx.restore();
      R.snow(ctx, T, C.clamp((season - 0.5) * 2) * (1 - P(40.0, 42.0)) * 0.9, { seed: 5, n: 120 });
      C.fog(ctx, T, { seed: 2, n: 6, y0: 760, y1: 900, alpha: 0.1, color: [90, 80, 100], drift: 6 });
"""

# ---------------------------------------------------------------- CH3 el reloj perfecto: winter dawn, the golden clock, the doorway onto an empty plaza, the empty room
ST3 = """
      const sceneB = T > 12.2 && T < 28.2, dip = Math.max(peak(12.2, 0.4), peak(28.2, 0.45));
      const golden = P(3.4, 5.4);
      if (!sceneB) {
        const inC = T > 28.2, put = P(29.0, 31.4), pull = P(32.0, 44.0), age = P(38.8, 44.0);
        room(C.mixc([22, 24, 34], [14, 14, 22], inC ? 1 : 0));
        const z = inC ? C.lerp(1.15, 0.9, pull) : K([[0, 1.0], [11, 1.1]]);
        ctx.save(); ctx.translate(960, 720); ctx.scale(z, z); ctx.translate(-960, -720);
        R.win(ctx, 110, 260, 300, 380, () => { outside([[26, 32, 56], [70, 76, 110], [150, 150, 170]], 0.1, { hz: 600, sc: 0.45, tower: 300, town: { snow: 1 } }); R.snow(ctx, T, 0.9, { box: [110, 260, 410, 640], n: 40, seed: 3 }); }, { fill: "#070608" });
        C.cone(ctx, 260, 270, FLOOR, 200, 560, 0.07, 0);
        R.wall(ctx, T, { box: [470, 260, 1880, 640], n: 26, seed: 17, rmin: 22, rmax: 54, lx: 1000, ly: 700, lr: 760, light: inC ? 0.35 : 0.6, lit: inC ? COLD : GOLD, base: [24, 26, 34] });
        if (!inC) { R.lamp(ctx, 1260, BY, 0.35, { reach: 250, tall: 270, spread: 420, pool: 420 }); R.bench(ctx, 860, 1500, BY, FLOOR, { rim: GOLD, rimA: 0.5 });
          const hm = R.hms(6 * 3600 + 12 * 60 + T); const pulse = (1 - (T % 1)) * golden * P(7.0, 8.0);
          R.clock(ctx, 1010, 700, 74, { h: hm.h, m: hm.m, s: hm.s, face: C.mixc([150, 130, 100], GOLD, golden), glow: 0.25 + 0.6 * golden + 0.3 * pulse, case: "#3a2610", rim: GOLD, rimA: 0.5 + 0.5 * golden });
          R.worker(ctx, 760, FLOOR, 380, { rim: GOLD, rimA: 0.35 + 0.35 * golden, work: T < 3.4 ? T * 6 : 0, loupe: 0.6 * (1 - golden), look: golden, hunch: 1 - 0.6 * golden });
          if (T > 10.6) { const go = C.prog(T, 10.6, 12.2); } }
        else {
          // the table, the perfect clock alone; Tomás sits apart in the dark and grows older
          ctx.fillStyle = "#08080a"; ctx.fillRect(820, 760, 300, 18); ctx.fillRect(840, 778, 14, 182); ctx.fillRect(1086, 778, 14, 182);
          [[760, false], [1180, true]].forEach(([cx, f]) => { ctx.save(); ctx.translate(cx, FLOOR); if (f) ctx.scale(-1, 1); ctx.fillStyle = "#08080a"; ctx.fillRect(-40, -110, 80, 12); ctx.fillRect(-40, -110, 10, 110); ctx.fillRect(28, -110, 10, 110); ctx.fillRect(-40, -250, 10, 150); ctx.restore(); });
          const cy = C.lerp(560, 690, put), hm = R.hms(6 * 3600 + 40 * 60 + T), tick = peak(33.0, 0.5) + peak(34.0, 0.5);
          R.clock(ctx, 970, cy, 66, { h: hm.h, m: hm.m, s: hm.s, face: GOLD, glow: 0.55 + 0.35 * tick, case: "#3a2610", rim: GOLD, rimA: 0.9 });
          if (tick > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (const [c, w] of [[33.0, 1], [34.0, 1]]) { const q = C.clamp((T - c + 0.1) / 1.2); if (q > 0 && q < 1) { ctx.strokeStyle = C.rgba(GOLD, 0.5 * (1 - q)); ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(970, cy, 80 + q * 420, 0, 6.283); ctx.stroke(); } } ctx.restore(); }
          // Tomás: puts the clock down, then steps back into the shadows and sits
          const tx = K([[28.2, 1020], [31.4, 1020], [34.4, 560]]), sit = P(35.0, 36.4);
          if (sit < 0.5) tomas(tx, FLOOR, 400, { rim: COLD, rimA: 0.35, walk: T > 31.4 && T < 34.4 ? T * 3 : null, flip: T > 31.4 });
          else R.worker(ctx, 560, FLOOR, 380, { rim: C.mixc(COLD, [190, 190, 200], age), rimA: 0.4, hunch: 1 + 0.6 * age, look: -0.4 * age, flip: false });
        }
        ctx.restore();
        if (!inC) C.dust(ctx, T, { n: 60, alpha: 0.2, seed: 8, warm: 1, speed: 0.1, box: [700, 400, 1400, 900] });
        else C.dust(ctx, T, { n: 40, alpha: 0.15, seed: 9, warm: 0.2, speed: 0.06 });
      } else {
        // --- the doorway: he runs out, stops; the snowy plaza is empty
        const T2 = T - 12.2, wide = P(17.4, 19.2), HZ = 760;
        const z = C.lerp(1.0, 0.82, wide), fy = 640;
        D.sky(ctx, HZ, [30, 34, 60], [96, 98, 130], [210, 180, 170]);
        ctx.save(); ctx.translate(960, fy); ctx.scale(z, z); ctx.translate(-960, -fy);
        R.town(ctx, T, { base: HZ, lit: 0.08 + 0.25 * P(22.8, 24.0), fill: "#14141c", tower: 1520, towerH: 360, time: 6 * 3600 + 13 * 60 + T, glow: 0.2, seed: 51, scale: 0.8, snow: 1 });
        // the station far away with a train leaving (she went to study in another city)
        const tr = C.prog(T, 19.8, 24.5); if (tr > 0 && tr < 1) R.train(ctx, C.lerp(100, 1500, tr), HZ + 40, 0.36, { fill: "#16161e", lit: 0.6, t: T, smoke: 0.8, smokeCol: [190, 190, 205] });
        const g = ctx.createLinearGradient(0, HZ, 0, H + 200); g.addColorStop(0, "#8a90a8"); g.addColorStop(0.3, "#3c3e52"); g.addColorStop(1, "#14141c"); ctx.fillStyle = g; ctx.fillRect(-300, HZ, W + 600, H + 300 - HZ);
        // empty bench and a lamp post in the snow
        ctx.fillStyle = "#14141c"; ctx.fillRect(1180, 870, 220, 14); ctx.fillRect(1190, 884, 10, 46); ctx.fillRect(1380, 884, 10, 46); ctx.fillRect(1180, 820, 220, 10); ctx.fillStyle = "rgba(235,240,250,0.8)"; ctx.fillRect(1180, 866, 220, 5);
        ctx.fillStyle = "#14141c"; ctx.fillRect(580, 560, 8, 400); C.glow(ctx, 584, 560, 70, WARM, 0.35 * (1 - P(26.0, 27.5)));
        // footprints leading away
        for (let i = 0; i < 16; i++) { const q = i / 16, x = C.lerp(1100, 1500, q), y = C.lerp(940, 780, q); ctx.fillStyle = C.rgba([60, 64, 90], 0.5 * (1 - q * 0.6)); ctx.beginPath(); ctx.ellipse(x + (i % 2) * 10, y, 9 * (1 - q * 0.5), 4 * (1 - q * 0.5), 0, 0, 6.283); ctx.fill(); }
        // the doorway he stands in
        ctx.restore();
        R.snow(ctx, T, 0.8, { seed: 7, n: 150 });
        const door = 1 - wide;
        if (door > 0.01) { ctx.save(); ctx.globalAlpha = door; ctx.fillStyle = "#07070a"; ctx.fillRect(0, 0, 720, H); ctx.fillRect(1200, 0, 720, H); ctx.fillRect(0, 0, W, 200); ctx.fillRect(720, 880, 480, 200); ctx.restore(); }
        const tx = K([[12.2, 420], [15.4, 900], [17.4, 920], [19.2, 820]]), run = 1 - P(15.2, 15.8), th = C.lerp(420, 300, wide), ty = C.lerp(FLOOR + 20, 880, wide);
        tomas(tx, ty, th, { walk: T * 10 * run, lean: 0.18 * run, rim: [220, 225, 240], rimA: 0.55 });
        const hand = [tx + th * 0.16, ty - th * 0.55]; const ca = 1 - P(25.5, 27.5) * 0.7;
        R.clock(ctx, hand[0], hand[1], th * 0.07, { h: 6.2, m: 13, s: T % 60, face: GOLD, glow: 0.6 * ca, case: "#3a2610", a: 1 });
      }
      if (dip > 0.01) { ctx.fillStyle = C.rgba([0, 0, 0], dip); ctx.fillRect(0, 0, W, H); }
"""

# ---------------------------------------------------------------- CH4 para qué sirve un reloj: a boy, a cheap clock ten minutes slow, the answer, the clocks that all point to the door
ST4 = """
      const night = P(32.4, 34.4), memA = P(15.6, 16.8) * (1 - P(21.4, 22.6)), inset = P(4.6, 5.8) * (1 - P(13.6, 14.6));
      const threadQ = P(29.6, 32.4), threadA = P(29.4, 30.2) * (1 - P(37.0, 38.5)), align = P(39.0, 42.0);
      room(C.mixc([60, 42, 28], [16, 18, 30], night));
      ctx.save();
      // window: warm afternoon, then night
      R.win(ctx, 110, 260, 300, 380, () => { outside([C.mixc([90, 60, 50], [6, 8, 18], night), C.mixc([220, 150, 90], [16, 20, 40], night), C.mixc([255, 210, 140], [40, 44, 70], night)], 0.5 * night, { hz: 600, sc: 0.45, tower: 300, moon: night > 0.3 ? [330, 320, 16] : null }); }, { fill: "#080605" });
      C.cone(ctx, 300, 270, FLOOR, 220, 700, 0.12 * (1 - night) + 0.06 * night, 1 - night);
      const wt = align > 0 ? T : T;
      R.wall(ctx, T, { box: [470, 260, 1880, 620], n: 26, seed: 17, rmin: 22, rmax: 54, lx: 300, ly: 400, lr: 1700, light: C.lerp(0.7, 0.5, night), lit: C.mixc(WARM, COLD, night), base: C.mixc([40, 30, 22], [20, 24, 36], night), sync: align, common: 3 * 3600 + 15 });
      // the door on the right
      const doorOpen = P(0.0, 1.6) * (1 - P(31.8, 33.0));
      ctx.fillStyle = "#070505"; ctx.fillRect(1500, 300, 260, FLOOR - 300);
      ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(C.mixc(WARM, COLD, night), 0.55 * doorOpen); ctx.fillRect(1520, 320, 220 * doorOpen, FLOOR - 320); ctx.restore();
      if (align > 0.01) C.glow(ctx, 1630, 620, 500, GOLD, 0.25 * align);
      // the counter between them
      ctx.fillStyle = "#0a0807"; ctx.fillRect(880, BY, 240, 24); ctx.fillRect(890, BY + 24, 220, FLOOR - BY - 24);
      R.lamp(ctx, 1080, BY, 0.6 * (1 - night), { reach: 180, tall: 240, spread: 300, pool: 300 });
      // Tomás seated on the left, facing right
      R.worker(ctx, 720, FLOOR, 380, { rim: C.mixc(WARM, COLD, night), rimA: 0.55, work: T > 9.6 && T < 12.4 ? 1.4 : 0, look: T > 21.6 && T < 33 ? 1 : 0.2 + 0.6 * align, hunch: T > 21.6 && T < 33 ? 0.3 : 0.9 });
      // the boy: walks in, shows the clock, shrugs, leaves before night
      const bx = K([[0, 1640], [3.6, 1220], [31.8, 1220], [33.4, 1660]]), bA = 1 - P(32.4, 33.6), shrug = peak(27.0, 0.6);
      if (bA > 0.01) { ctx.save(); ctx.globalAlpha = bA; ctx.translate(Math.sin(T * 9) * 5 * peak(12.8, 0.8), 0);
        C.person(ctx, bx, FLOOR - 10 * shrug * 0, 230, { fill: "#060505", rim: WARM, rimA: 0.5, flip: !(T > 31.8), walk: (T < 3.6 || T > 31.8) ? T * 6 : null });
        ctx.restore();
        const cx = bx - 46, cy = FLOOR - 120 - 14 * P(4.4, 5.2) - 8 * shrug; R.clock(ctx, cx, cy, 12, { h: 4.7, m: 22, face: [200, 180, 150], glow: 0.35 + 0.4 * threadA, case: "#1a1410", a: bA }); }
      // inset: the cheap scratched clock, ten minutes behind (faint golden hands show the real time)
      if (inset > 0.01) { const ix = 980, iy = 470, ir = 110; ctx.save(); ctx.globalAlpha = inset; C.glow(ctx, ix, iy, 260, [255, 200, 140], 0.25);
        R.clock(ctx, ix, iy, ir, { h: 4 + 22 / 60, m: 22, s: (T * 1) % 60, face: [200, 182, 150], case: "#1e1712", rim: [255, 220, 170], rimA: 0.5 });
        ctx.strokeStyle = "rgba(40,30,20,0.55)"; ctx.lineWidth = 1.5; const rr = C.rng(8); for (let i = 0; i < 9; i++) { const a0 = rr() * 6.283, d0 = rr() * ir * 0.8, L = 20 + rr() * 50, an = rr() * 6.283; ctx.beginPath(); ctx.moveTo(ix + Math.cos(a0) * d0, iy + Math.sin(a0) * d0); ctx.lineTo(ix + Math.cos(a0) * d0 + Math.cos(an) * L, iy + Math.sin(a0) * d0 + Math.sin(an) * L); ctx.stroke(); }
        ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(GOLD, 0.55 * P(6.8, 7.8)); ctx.lineWidth = 4; ctx.lineCap = "round"; const am = 32 / 60 * 6.283; ctx.beginPath(); ctx.moveTo(ix, iy); ctx.lineTo(ix + Math.sin(am) * ir * 0.76, iy - Math.cos(am) * ir * 0.76); ctx.stroke();
        ctx.restore(); }
      // memory: the grandfather and the boy, walking to see someone
      if (memA > 0.01) { const mx = 980, my = 480, mr = 230; ctx.save(); ctx.globalAlpha = memA; ctx.beginPath(); ctx.arc(mx, my, mr, 0, 6.283); ctx.clip();
        const g = ctx.createRadialGradient(mx, my - 40, 10, mx, my, mr); g.addColorStop(0, "rgba(140,96,60,0.95)"); g.addColorStop(1, "rgba(40,26,18,0.9)"); ctx.fillStyle = g; ctx.fillRect(mx - mr, my - mr, mr * 2, mr * 2);
        ctx.fillStyle = "#1e130c"; ctx.fillRect(mx - mr, my + 110, mr * 2, 200);
        const wx = mx - 120 + C.prog(T, 15.6, 21.4) * 120; C.person(ctx, wx, my + 112, 190, { fill: "#1a100a", walk: T * 3, lean: 0.12 }); C.person(ctx, wx + 70, my + 112, 120, { fill: "#1a100a", walk: T * 4 });
        ctx.strokeStyle = "#1a100a"; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(wx + 24, my + 40); ctx.lineTo(wx + 40, my + 112); ctx.stroke();
        ctx.restore(); ctx.save(); ctx.globalAlpha = memA; ctx.strokeStyle = "rgba(255,210,160,0.5)"; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(mx, my, mr, 0, 6.283); ctx.stroke(); ctx.restore(); }
      // the answer: a thread of light from the boy's clock out through the window, to someone far away
      if (threadA * bA > 0.01) { R.thread(ctx, T, bx - 46, FLOOR - 134, 300, 430, threadQ, threadA * bA, GOLD);
        if (threadQ > 0.9) { ctx.save(); ctx.globalAlpha = threadA * C.clamp((threadQ - 0.9) * 10); R.woman(ctx, 300, 560, 70, { fill: "#2a1a10", rim: GOLD, rimA: 0.8 }); ctx.restore(); } }
      ctx.restore();
      C.dust(ctx, T, { n: 70, alpha: 0.24 * (1 - night) + 0.08, seed: 11, warm: 1 - night, speed: 0.1, box: [200, 300, 1300, 900] });
"""

# ---------------------------------------------------------------- CH5 llegar a tiempo: closing early, the train, the platform at noon, the walk
ST5 = """
      const sc = T < 6.0 ? 0 : T < 16.0 ? 1 : T < 26.8 ? 2 : 3;
      const dip = Math.max(peak(6.0, 0.4), peak(16.0, 0.4), peak(26.8, 0.45));
      if (sc === 0) {
        // morning: he closes the shop (shutter comes down), walks off
        const HZ = 840; D.sky(ctx, HZ, [60, 70, 110], [200, 150, 130], [255, 200, 150]);
        R.town(ctx, T, { base: HZ - 40, lit: 0.0, fill: "#2a2228", tower: 1560, towerH: 300, time: 8 * 3600 + 2 * 60 + T, glow: 0.1, seed: 61, scale: 0.6 });
        ctx.fillStyle = "#14100e"; ctx.fillRect(0, HZ, W, H - HZ);
        ctx.fillStyle = "#1a1412"; ctx.fillRect(600, 300, 720, HZ - 300); ctx.fillStyle = "#120d0c"; ctx.beginPath(); ctx.moveTo(570, 300); ctx.lineTo(960, 170); ctx.lineTo(1350, 300); ctx.closePath(); ctx.fill();
        R.win(ctx, 680, 470, 360, 280, () => { room([40, 30, 22]); ctx.save(); ctx.translate(680, 470); ctx.scale(0.4, 0.4); R.wall(ctx, T, { box: [60, 100, 900, 600], n: 12, seed: 7, rmin: 28, rmax: 56, light: 0.4 }); ctx.restore(); }, { fill: "#0c0908" });
        const sh = P(1.2, 4.6); ctx.fillStyle = "#1e1816"; ctx.fillRect(668, 458, 384, 304 * sh); ctx.strokeStyle = "rgba(0,0,0,0.5)"; ctx.lineWidth = 2; for (let y = 470; y < 458 + 304 * sh; y += 16) { ctx.beginPath(); ctx.moveTo(668, y); ctx.lineTo(1052, y); ctx.stroke(); }
        ctx.fillStyle = "#0e0a09"; ctx.fillRect(1100, 520, 120, HZ - 520);
        const tx = K([[0, 1120], [4.6, 1120], [6.2, 1420]]); tomas(tx, HZ + 4, 300, { rim: [255, 214, 170], rimA: 0.55, walk: T > 4.6 ? T * 5 : null, flip: T < 4.6 });
        C.glow(ctx, 1500, 400, 900, [255, 190, 130], 0.18);
      } else if (sc === 1) {
        // the train across the fields; his silhouette in the first window; the letter he wrote
        const HZ = 640, x = T * 220; D.sky(ctx, HZ, [80, 110, 170], [190, 190, 200], [255, 220, 170]); C.sun(ctx, 1500, 260, 40, 0.7);
        D.dune(ctx, { base: HZ + 30, amps: [40, 16], freqs: [0.002, 0.007], phases: [1, 2], off: x * 0.1, top: [90, 100, 80], bot: [60, 64, 50], rim: [255, 230, 190], rimA: 0.2, depth: 200 });
        const FG = (xx) => D.ridge(xx + x * 0.5, { base: 820, amps: [16, 6], freqs: [0.003, 0.01], phases: [0, 1] });
        D.dune(ctx, { base: 820, amps: [16, 6], freqs: [0.003, 0.01], phases: [0, 1], off: x * 0.5, top: [70, 80, 50], bot: [30, 34, 24], rim: [255, 230, 190], rimA: 0.25, depth: 300 });
        for (let i = 0; i < 14; i++) { const px = ((i * 170 - x * 1.0) % 2380 + 2380) % 2380 - 200; ctx.fillStyle = "#1c1a16"; ctx.fillRect(px, 760, 6, 70); }
        ctx.fillStyle = "#1a1612"; ctx.fillRect(0, 828, W, 8);
        const ts = 1.45, trX = C.lerp(1530, 1580, C.prog(T, 6, 16)); R.train(ctx, trX, 832, ts, { fill: "#141110", t: T, cars: 2, speed: 1.6, smokeCol: [230, 225, 220], rim: [255, 220, 170], rimA: 0.3, lit: 0.9 });
        // Tomás in a window of the first car (window k=2: x from -318 to -286, y from -108 to -74 in train units)
        const wx0 = trX + ts * (-420 + 14 + 2 * 44), wy0 = 832 + ts * -108, ww = ts * 32, wh = ts * 34; ctx.save(); ctx.beginPath(); ctx.rect(wx0, wy0, ww, wh); ctx.clip();
        ctx.fillStyle = "#141110"; const bob = Math.sin(T * 9) * 1.2; ctx.beginPath(); ctx.arc(wx0 + ww * 0.5, wy0 + wh * 0.42 + bob, ww * 0.2, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.roundRect(wx0 + ww * 0.18, wy0 + wh * 0.62 + bob, ww * 0.64, wh * 0.6, 6); ctx.fill(); ctx.restore();
        // the letter
        const la = P(10.6, 11.6) * (1 - P(15.0, 15.8)); if (la > 0.01) { ctx.save(); ctx.globalAlpha = la; ctx.translate(960, 420); ctx.rotate(-0.04 + Math.sin(T) * 0.01);
          ctx.fillStyle = "rgba(238,226,200,0.96)"; ctx.shadowColor = "rgba(0,0,0,0.4)"; ctx.shadowBlur = 30; ctx.fillRect(-230, -120, 460, 240); ctx.shadowBlur = 0;
          ctx.strokeStyle = "rgba(60,40,30,0.85)"; ctx.lineWidth = 3; ctx.lineCap = "round"; const wr = C.prog(T, 12.0, 15.0); ctx.beginPath();
          for (let i = 0; i <= 120 * wr; i++) { const q = i / 120, xx = -170 + q * 340, yy = Math.sin(q * 60) * 10 * (0.6 + 0.4 * Math.sin(q * 13)) - 8; if (i === 0) ctx.moveTo(xx, yy); else ctx.lineTo(xx, yy); } ctx.stroke();
          ctx.strokeStyle = "rgba(60,40,30,0.3)"; ctx.lineWidth = 1; for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-190, -60 + k * 44); ctx.lineTo(190, -60 + k * 44); ctx.stroke(); }
          ctx.restore(); }
      } else if (sc === 2) {
        // the platform: station clock at 11:59 -> 12:00; Lucía waits; the train pulls in; he steps down
        const HZ = 760; D.sky(ctx, HZ, [90, 130, 190], [200, 210, 220], [255, 236, 200]);
        R.town(ctx, T, { base: HZ, lit: 0, fill: "#7a7680", seed: 71, scale: 0.7 });
        ctx.fillStyle = "#2a2622"; ctx.fillRect(0, 210, W, 40); for (let i = 0; i < 6; i++) { ctx.fillRect(140 + i * 330, 250, 16, 600); }
        ctx.fillStyle = "#3a3430"; ctx.fillRect(0, 850, W, 30); ctx.fillStyle = "#1e1a18"; ctx.fillRect(0, 880, W, 200);
        ctx.fillStyle = "#2a2622"; ctx.fillRect(956, 250, 8, 40);
        const sec = C.clamp(T - 16.2 + 51, 0, 60), noon = T > 24.8; const hm = noon ? { h: 0, m: 0, s: (T - 24.8) % 60 } : { h: 11 + 59 / 60, m: 59, s: Math.min(59, Math.floor(sec)) };
        R.clock(ctx, 960, 340, 52, { h: hm.h, m: hm.m, s: hm.s, face: [245, 238, 220], case: "#2a2622", glow: 0.15 + 0.6 * peak(25.2, 0.9), rim: GOLD, rimA: 0.8 * peak(25.2, 0.9) });
        const arr = C.eout(C.prog(T, 16.0, 17.8)), trX = C.lerp(-200, 1660, arr);
        R.train(ctx, trX, 862, 0.9, { fill: "#1c1816", t: T, cars: 3, speed: 1 - arr, smoke: 1 - arr * 0.6, lit: 0.3, smokeCol: [230, 225, 220] });
        R.woman(ctx, 1240, 862, 290, { fill: "#141010", rim: [255, 240, 210], rimA: 0.5, flip: true, arm: P(24.0, 24.6) * (1 - P(25.8, 26.6)), t: T });
        const down = P(23.2, 24.2); if (down > 0.01) { ctx.save(); ctx.globalAlpha = down; tomas(C.lerp(820, 900, P(24.2, 26.4)), 862, 300, { rim: [255, 240, 210], rimA: 0.5, walk: T > 24.2 && T < 26.4 ? T * 4 : null }); ctx.restore(); }
      } else {
        // the walk together through the city in the afternoon, past the trees; the sun goes golden
        const HZ = 800, x = T * 60, gold = P(30, 40); D.sky(ctx, HZ, C.mixc([70, 90, 150], [60, 50, 90], gold), C.mixc([220, 190, 170], [230, 140, 100], gold), C.mixc([255, 220, 170], [255, 170, 100], gold));
        C.sun(ctx, 1500, C.lerp(300, 520, gold), 50, 0.8, HZ);
        ctx.save(); ctx.translate(-x * 0.3 % 600, 0); R.town(ctx, T, { base: HZ, lit: 0.1 * gold, fill: "#3a2a2c", seed: 81, scale: 0.75, x0: -200, x1: 2600 }); ctx.restore();
        ctx.fillStyle = "#1a1210"; ctx.fillRect(0, HZ, W, H - HZ);
        for (let i = 0; i < 6; i++) { const px = ((i * 420 - x) % 2520 + 2520) % 2520 - 300; window.BOS ? window.BOS.tree(ctx, px, HZ + 10, 380, { fill: "#140c0a" }) : null; }
        const wk = T * 4.2; tomas(900, HZ + 60, 300, { walk: wk, rim: [255, 200, 140], rimA: 0.55 }); R.woman(ctx, 1030, HZ + 60, 280, { walk: wk + 1.6, fill: "#070505", rim: [255, 200, 140], rimA: 0.55, flip: P(33, 34) > 0.5 && T < 36 });
        C.dust(ctx, T, { n: 60, alpha: 0.25, seed: 14, warm: 1, speed: 0.2 });
      }
      if (dip > 0.01) { ctx.fillStyle = C.rgba([0, 0, 0], dip); ctx.fillRect(0, 0, W, H); }
"""

# ---------------------------------------------------------------- CH6 cierre: the stopped clock on the shelf, the Saturday train, you at your desk, the window where someone waits
ST6 = """
      const sc = T < 6.2 ? 0 : T < 12.6 ? 1 : 2;
      const dip = Math.max(peak(6.2, 0.4), peak(12.6, 0.45));
      if (sc === 0) {
        room([50, 38, 28]);
        R.win(ctx, 110, 260, 300, 380, () => { outside([[90, 110, 160], [210, 190, 170], [255, 220, 170]], 0, { hz: 600, sc: 0.45, tower: 300 }); }, { fill: "#080605" });
        C.cone(ctx, 260, 270, FLOOR, 200, 900, 0.18, 1);
        R.wall(ctx, T, { box: [470, 260, 1880, 620], n: 26, seed: 17, rmin: 22, rmax: 54, lx: 300, ly: 400, lr: 1700, light: 0.6, lit: WARM, base: [40, 30, 22] });
        ctx.fillStyle = "#0b0807"; ctx.fillRect(820, 640, 300, 16);
        R.clock(ctx, 970, 560, 70, { h: 7 + 42 / 60, m: 42, s: 9, face: GOLD, case: "#3a2610", rim: GOLD, rimA: 0.4, glow: 0.2 });
        ctx.strokeStyle = "#0b0807"; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(1090, 600); ctx.lineTo(1090, 640); ctx.stroke(); ctx.fillStyle = "#0b0807"; ctx.beginPath(); ctx.arc(1090, 610, 8, 0, 6.283); ctx.fill();
        C.dust(ctx, T, { n: 110, alpha: 0.35, seed: 21, warm: 1, speed: 0.05, box: [200, 300, 1400, 900] });
      } else if (sc === 1) {
        // Saturday morning: he walks to the station; the train waits
        const HZ = 820; D.sky(ctx, HZ, [70, 80, 130], [230, 160, 130], [255, 210, 150]); C.sun(ctx, 1300, 600, 48, 0.9, HZ); C.rays(ctx, 1300, 600, T, 0.4, 11, 1400);
        R.town(ctx, T, { base: HZ, lit: 0.05, fill: "#2a1e22", tower: 520, towerH: 320, time: 8 * 3600 + 55 * 60 + T, seed: 91, scale: 0.65 });
        R.train(ctx, 1700, HZ - 4, 0.5, { fill: "#1c1416", t: T, cars: 3, speed: 0.4, lit: 0.3, smokeCol: [240, 220, 210] });
        ctx.fillStyle = "#140e0e"; ctx.fillRect(0, HZ, W, H - HZ);
        const tx = C.lerp(620, 1160, C.prog(T, 6.2, 12.8)); tomas(tx, HZ + 70, 300, { walk: T * 4.6, rim: [255, 214, 160], rimA: 0.6 });
        C.dust(ctx, T, { n: 60, alpha: 0.25, seed: 16, warm: 1, speed: 0.2 });
      } else {
        // you: a modern room at night, a laptop glow; across the street someone waits in a window; then you go
        const look = P(25.0, 27.0), stand = P(29.8, 31.0), watch = P(30.8, 32.0) * (1 - P(36.2, 37.2)), go = P(37.0, 44.0);
        const dawn = P(36.4, 44.0);
        const g = ctx.createLinearGradient(0, 0, 0, FLOOR); g.addColorStop(0, "#06070c"); g.addColorStop(1, C.rgba(C.mixc([16, 20, 32], [40, 34, 40], dawn), 1)); ctx.fillStyle = g; ctx.fillRect(0, 0, W, FLOOR); ctx.fillStyle = "#050508"; ctx.fillRect(0, FLOOR, W, H - FLOOR);
        // the big window on the right of your room, the building across the street with one lit window
        R.win(ctx, 1100, 280, 420, 440, () => { D.sky(ctx, 720, C.mixc([6, 8, 18], [60, 70, 120], dawn), C.mixc([18, 22, 44], [220, 150, 120], dawn), C.mixc([40, 44, 70], [255, 200, 150], dawn));
          ctx.fillStyle = "#0c0c12"; ctx.fillRect(1120, 360, 380, 400); const wl = 0.8 + 0.2 * Math.sin(T * 0.8);
          ctx.fillStyle = C.rgba(WARM, 0.85 * wl); ctx.fillRect(1250, 470, 120, 150); C.glow(ctx, 1310, 545, 160, WARM, 0.5);
          R.woman(ctx, 1300, 620, 110, { fill: "#2a1a10", rim: WARM, rimA: 0.6, flip: true }); }, { fill: "#08080c", bar: 14 });
        C.glow(ctx, 1310, 500, 520, WARM, 0.08 + 0.08 * look);
        // desk + laptop + you, cool light
        ctx.fillStyle = "#08080c"; ctx.fillRect(840, BY, 300, 20); ctx.fillRect(1110, BY + 20, 16, FLOOR - BY - 20);
        const lap = 1 - P(29.8, 31.2) * 0.8; ctx.save(); ctx.translate(980, BY); ctx.fillStyle = "#0c0e14"; ctx.fillRect(-80, -6, 150, 6); ctx.rotate(-1.75); ctx.fillRect(0, -4, 100, 6); ctx.restore();
        if (lap > 0.01) { C.glow(ctx, 960, BY - 60, 240, [150, 190, 255], 0.35 * lap); C.cone(ctx, 950, BY - 90, BY, 20, 220, 0.12 * lap, 0); }
        const YOU = [150, 190, 255];
        if (stand < 0.5) R.worker(ctx, 760, FLOOR, 380, { rim: C.mixc(YOU, WARM, look), rimA: 0.55, work: T * 9 * (1 - look), hunch: 1 - 0.7 * look, look: look });
        else { const yx = C.lerp(760, 1240, go); ctx.save(); C.person(ctx, yx, FLOOR, 400, { fill: "#05060a", rim: C.mixc(YOU, WARM, 0.5 + 0.5 * go), rimA: 0.6, walk: go > 0.01 && go < 0.99 ? T * 4 : null }); ctx.restore(); }
        // the watch face: not what time it is...
        if (watch > 0.01) { const wa = watch, fade = P(35.4, 36.4); R.clock(ctx, 960, 470, 120, { h: 7.5, m: 30, s: (T % 60), face: GOLD, glow: 0.4, case: "#2a1a0e", rim: GOLD, rimA: 0.7, a: wa * (1 - 0.0 * fade), ink: C.rgba([26, 18, 12], 1 - fade) }); }
        if (go > 0.01) C.glow(ctx, 1310, 545, 700, WARM, 0.25 * go);
        C.dust(ctx, T, { n: 50, alpha: 0.18, seed: 22, warm: look, speed: 0.08 });
      }
      if (dip > 0.01) { ctx.fillStyle = C.rgba([0, 0, 0], dip); ctx.fillRect(0, 0, W, H); }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("El relojero que<br>siempre llegaba tarde", 1.2, 9.6, "font-size:92px", "kick", "QUIET MIND"),
        ("Y tal vez, la tuya.", 32.6, None, "font-size:88px; color:#f1e2d0", None, None)],
    1: [("I · El sueño", 0.0, 7.0, "font-size:84px; color:#ffe2bf", None, None),
        ("El tiempo<br>no se domina.", 45.2, None, "font-size:92px; color:#ffe2bf", None, None)],
    2: [("II · Un minuto más", 0.0, 7.0, "font-size:84px; color:#ffe2bf", None, None),
        ("Arreglaba el tiempo de todos.<br>Y perdía el suyo.", 41.4, None, "font-size:80px; color:#ffe2bf", None, None)],
    3: [("III · El reloj perfecto", 0.0, 7.0, "font-size:84px; color:#e6ecff", None, None),
        ("Y él había<br>perdido años.", 39.0, None, "font-size:92px; color:#e6ecff", None, None)],
    4: [("IV · Para qué sirve un reloj", 0.0, 7.0, "font-size:84px; color:#ffe2bf", None, None),
        ("Sirve para saber<br>cuándo ir.", 39.1, None, "font-size:92px; color:#ffe2bf", None, None)],
    5: [("V · Llegar a tiempo", 0.0, 7.0, "font-size:84px; color:#fff1de", None, None),
        ("Llegó a tiempo.", 37.2, None, "font-size:96px; color:#fff1de", None, None)],
    6: [("No qué hora es.", 35.4, 36.9, "font-size:92px; color:#fff1de", None, None),
        ("Sino a quién le debes<br>llegar a tiempo.", 37.1, None, "font-size:92px; color:#fff1de", "kick", "QUIET MIND")],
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

# quotes and the lost "¿" from align.py
def _clean(t):
    t = t.replace('"', '').strip()
    return {"Entonces para qué sirve?": "¿Entonces para qué sirve?"}.get(t, t)
CUES = [(a, b, _clean(t)) for a, b, t in _T['cues']]
