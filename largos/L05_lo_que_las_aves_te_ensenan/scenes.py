import json as _json
_T = _json.load(open('/home/claude/vL05/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, M = window.MAR, B = window.BOS, E = window.EST, A = window.AVE, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const K = (k) => D.keys(k, T), KC = (k) => D.kc(k, T);
      const bump = (a, b, r) => M.bump(T, a, b, r);
      const LCOL = [[200, 225, 255], [255, 214, 150], [180, 255, 220], [255, 190, 200], [210, 200, 255]];
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: stuck under the wires while others walk on; you look up and a flock crosses the sky
ST0 = """
      const up = P(10.4, 13.0), z = K([[0, 1.14], [10.4, 1.14], [13.6, 1.0], [60, 1.0]]);
      D.sky(ctx, 900, C.mixc([16, 18, 26], [18, 22, 44], up), C.mixc([46, 50, 60], [86, 72, 96], up), C.mixc([84, 86, 92], [235, 150, 96], up));
      C.glow(ctx, 1500, 860, 700, [255, 150, 90], 0.25 * up);
      C.clouds(ctx, T, { y0: 120, y1: 520, n: 12, alpha: 0.22 - 0.1 * up, warm: up, seed: 4, drift: 6 });
      ctx.save(); ctx.translate(960, 860); ctx.scale(z, z); ctx.translate(-960, -860);
      // power line with birds on the wire
      const poles = [140, 1780], wy = (x) => 400 + 60 * (1 - Math.pow((x - 960) / 820, 2));
      ctx.save(); ctx.strokeStyle = "#08080b"; ctx.lineWidth = 2;
      for (let k = 0; k < 2; k++) { ctx.beginPath(); for (let x = poles[0]; x <= poles[1]; x += 20) { const y = wy(x) + k * 26; if (x === poles[0]) ctx.moveTo(x, y); else ctx.lineTo(x, y); } ctx.stroke(); }
      ctx.lineWidth = 16; for (const px of poles) { ctx.beginPath(); ctx.moveTo(px, 380); ctx.lineTo(px, 900); ctx.stroke(); ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(px - 70, 400); ctx.lineTo(px + 70, 400); ctx.stroke(); ctx.lineWidth = 16; }
      ctx.restore();
      const WB = [560, 640, 700, 1180, 1250, 1330, 1390];
      WB.forEach((x, i) => { const go = C.clamp((T - 13.2 - i * 0.25) / 3.0); const y = wy(x) - 2;
        if (go <= 0) A.perched(ctx, x, y + 1, 0.16, { fill: "#08080b", flip: i % 2 === 1, seed: 3 + i });
        else A.bird(ctx, x + go * 900 * (0.8 + 0.1 * i), y - go * 380 - Math.sin(go * 3) * 30, 0.45, T * 14 + i, { fill: "#08080b" }); });
      // the ground and the others who walk on by
      const GY = 860;
      ctx.fillStyle = "#07070a"; ctx.fillRect(-200, GY, W + 400, 300);
      ctx.save(); ctx.strokeStyle = C.rgba([140, 140, 150], 0.25); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-200, GY); ctx.lineTo(W + 200, GY); ctx.stroke(); ctx.restore();
      for (let k = 0; k < 3; k++) { const x0 = -150 - k * 260, x = x0 + (T + 1) * 120; if (x > W + 100 || x < -100) continue;
        C.person(ctx, x, GY - 18, 150, { fill: "#0e0e12", rim: [150, 150, 165], rimA: 0.25, walk: T * 4 + k }); }
      for (let k = 0; k < 2; k++) { const x = 2050 + k * 300 - (T + 1) * 95; if (x > W + 100 || x < -100) continue;
        C.person(ctx, x, GY - 26, 120, { fill: "#101014", rim: [150, 150, 165], rimA: 0.2, walk: T * 4 + k, flip: true }); }
      // you, standing still
      const PX = 960, PH = 300;
      A.person(ctx, PX, GY, PH, { fill: "#050507", rim: C.mixc([150, 160, 180], [255, 190, 140], up), rimA: 0.45 + 0.2 * up, hunch: 0.7 * (1 - up) });
      ctx.restore();
      // the flock
      const cx = K([[12.0, -500], [16.5, 620], [24, 980], [30.5, 1200], [36.5, 2600]]), cy = 450 + Math.sin(T * 0.45) * 35;
      if (T > 11.5 && T < 37) { const r = C.rng(17), sx = 260 + 110 * Math.sin(T * 0.37), sy = 85 + 40 * Math.sin(T * 0.53 + 1), rot = 0.25 * Math.sin(T * 0.23);
        for (let i = 0; i < 150; i++) { const an = r() * 6.283, d = Math.sqrt(r()), u = Math.cos(an) * d, v = Math.sin(an) * d, ph = r() * 6.28, sc = 0.28 + r() * 0.22;
          const ox = u * sx + Math.sin(T * 0.9 + ph) * 18, oy = v * sy + Math.cos(T * 0.7 + ph) * 12;
          A.bird(ctx, cx + ox * Math.cos(rot) - oy * Math.sin(rot), cy + ox * Math.sin(rot) + oy * Math.cos(rot), sc, T * 11 + ph * 3, { fill: "#0a0a0e" }); } }
      // five lesson birds peel off and hold above you
      for (let i = 0; i < 5; i++) { const t0 = 32.9 + i * 0.35, q = P(t0, t0 + 1.6); if (q <= 0.01) continue;
        const tx = PX + (i - 2) * 175, ty = 470 - (2 - Math.abs(i - 2)) * 55 + Math.sin(T * 1.2 + i) * 6;
        const x = C.lerp(cx - 100 + i * 40, tx, q), y = C.lerp(cy, ty, q);
        A.lightBird(ctx, x, y, 1.0, T * 6 + i, LCOL[i], q, { glide: 0.4 }); }
      C.dust(ctx, T, { n: 30, alpha: 0.1, seed: 3, warm: up, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH1 el nido: a fledgling leaves the nest and learns while it falls; your own nest closes in; you jump
ST1 = """
      const z = K([[0, 1.9], [21.6, 1.9], [24.4, 1.0], [60, 1.0]]), CX = K([[0, 1060], [21.6, 1060], [24.4, 960], [60, 960]]), CY = K([[0, 560], [21.6, 560], [24.4, 540], [60, 540]]);
      const late = P(22.0, 25.0), jump = P(41.0, 42.4);
      D.sky(ctx, 900, [24, 22, 48], [150, 96, 96], [255, 186, 120]);
      C.sun(ctx, 1560, 700, 46, 0.9);
      C.clouds(ctx, T, { y0: 140, y1: 560, n: 10, alpha: 0.25, warm: 0.8, seed: 8, drift: 5 });
      ctx.save(); ctx.translate(960, CY); ctx.scale(z, z); ctx.translate(-CX, -CY);
      // valley far below the cliff
      D.dune(ctx, { base: 980, amps: [70, 20], freqs: [0.003, 0.01], phases: [0.4, 1.2], top: [96, 62, 70], bot: [40, 26, 36], rim: [255, 190, 130], rimA: 0.25, depth: 200 });
      C.fog(ctx, T, { y0: 860, y1: 1000, n: 8, alpha: 0.25, color: [255, 190, 150], seed: 6, drift: 4 });
      const EDGE = 1180, TOP = 640;
      A.land(ctx, [[-40, TOP + 10], [300, TOP - 6], [700, TOP + 4], [1000, TOP], [EDGE, TOP + 2], [EDGE + 24, TOP + 70], [EDGE + 10, TOP + 200], [EDGE + 40, 1200]], "#0a0708", [255, 180, 120], 0.45);
      // tufts of grass on the ridge
      ctx.save(); ctx.strokeStyle = "#0a0708"; ctx.lineWidth = 2.4; const rg = C.rng(4); for (let i = 0; i < 60; i++) { const x = rg() * EDGE, y = A.yOn([[-40, TOP + 10], [300, TOP - 6], [700, TOP + 4], [1000, TOP], [EDGE, TOP + 2]], x); ctx.beginPath(); ctx.moveTo(x, y + 2); ctx.lineTo(x + (rg() - 0.5) * 10 + Math.sin(T + i) * 2, y - 8 - rg() * 12); ctx.stroke(); } ctx.restore();
      // the nest, warm inside
      const NX = 980, warm = 1 - late * 0.6;
      C.glow(ctx, NX, TOP - 20, 160, [255, 190, 110], 0.4 * warm);
      // parent on the rim
      const parentIn = P(3.6, 5.0) * (1 - P(10.4, 11.4));
      if (parentIn > 0.01 && T < 11.6) { if (T < 5.0) A.bird(ctx, C.lerp(700, 905, P(3.6, 5.0)), C.lerp(470, TOP - 4, P(3.6, 5.0)) - 0, 0.6, T * 9, { fill: "#0a0708", rim: [255, 180, 120], rimA: 0.4 });
        else if (T < 10.4) A.perched(ctx, 905, TOP - 4, 0.42, { fill: "#0a0708", rim: [255, 180, 120], rimA: 0.4, seed: 2 });
        else A.bird(ctx, 905 - P(10.4, 11.6) * 300, TOP - 10 - P(10.4, 11.6) * 220, 0.6, T * 10, { fill: "#0a0708", flip: true }); }
      // fledgling: in the nest, hops to the edge, jumps, falls flapping, catches the air
      const hop = C.clamp((T - 11.6) / 3.2), fall = C.clamp((T - 15.5) / 4.2), rise = C.clamp((T - 19.7) / 4.5);
      if (T < 15.5) { const x = C.lerp(NX, EDGE - 10, C.ease(hop)), y = TOP - 2 - (hop > 0 && hop < 1 ? Math.abs(Math.sin(hop * 14)) * 12 : 0) + (hop <= 0 ? 6 : 0);
        A.perched(ctx, x, y, 0.3, { fill: "#0a0708", rim: [255, 200, 150], rimA: 0.5, seed: 5, spread: T > 14.6 ? 0.6 : 0 }); }
      else if (T < 19.7) { const x = EDGE + 10 + fall * 70, y = TOP + Math.pow(fall, 1.4) * 90 + Math.sin(T * 9) * 4;
        A.bird(ctx, x, y, 0.55, T * 26, { fill: "#0a0708", rim: [255, 200, 150], rimA: 0.55, rot: 0.55 - fall * 0.3 }); }
      else { const q = C.ease(rise), x = C.lerp(EDGE + 80, 1640, q), y = C.lerp(TOP + 90, 300, q) - Math.sin(q * Math.PI) * 40;
        A.bird(ctx, x, y, 0.6, T * 9, { fill: "#0a0708", rim: [255, 214, 160], rimA: 0.6, rot: -0.25, glide: 0.3 });
        C.glow(ctx, x, y, 70, [255, 220, 170], 0.35 * (1 - q)); }
      // your nest closing in
      const PX = K([[0, 820], [38.6, 820], [40.8, 1120], [42.4, 1190], [60, 1190]]), walking = T > 38.6 && T < 40.8;
      const tight = 0.33 * P(25.0, 26.4) + 0.33 * P(27.5, 28.9) + 0.34 * P(29.8, 31.2), loosen = P(38.4, 40.0);
      const nw = C.lerp(470, 300, tight * (1 - loosen)), nk = C.lerp(0.55, 1.75, tight * (1 - loosen));
      const PY = TOP - jump * 60 + Math.sin(jump * Math.PI) * -20, PH = 290;
      const wingsA = 0.35 * P(35.6, 37.2) + 0.65 * P(41.0, 42.0), open = C.lerp(0.35, 1.0, jump);
      if (late > 0.01) { ctx.save(); ctx.globalAlpha = late;
        A.lightWings(ctx, T, PX, PY - PH * 0.74, 300, wingsA, open);
        A.person(ctx, PX, PY, PH, { fill: "#060405", rim: C.mixc([255, 170, 120], [255, 220, 170], wingsA), rimA: 0.55, walk: walking ? T * 4.2 : null, open: C.lerp(0, 0.95, jump), lean: -0.06 * jump });
        ctx.restore(); }
      { const nx = late > 0.01 ? 820 : NX; const sc = late > 0.01 ? 1 : 1, w0 = late > 0.01 ? nw : 210, k0 = late > 0.01 ? nk : 1;
        const na = late > 0.01 ? Math.max(0, 1 - loosen * 0.6) : 1;
        ctx.save(); ctx.globalAlpha = na; ctx.translate(nx, TOP + 30); ctx.scale(1, k0); ctx.translate(-nx, -(TOP + 30));
        A.nest(ctx, nx, TOP + 30 - w0 * 0.32, w0, "#0b0708", [255, 190, 130], 0.4, 5); ctx.restore(); }
      ctx.restore();
      C.dust(ctx, T, { n: 34, alpha: 0.14, seed: 7, warm: 1, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH2 la bandada: the V of geese lifts the air; the leader drops back; on the road below you rest and then lead
ST2 = """
      D.sky(ctx, 900, [30, 28, 62], [170, 100, 96], [255, 176, 108]);
      C.sun(ctx, 1560, 780, 50, 0.85);
      C.clouds(ctx, T, { y0: 120, y1: 700, n: 14, alpha: 0.28, warm: 0.9, seed: 12, drift: -38 });
      const tilt = P(24.0, 27.2);
      D.dune(ctx, { base: C.lerp(1040, 900, tilt), amps: [50, 16], freqs: [0.002, 0.009], phases: [0.6, 1.4], off: T * 40, top: [80, 48, 58], bot: [30, 20, 30], rim: [255, 180, 120], rimA: 0.2, depth: 200 });
      // V formation
      const slot = (j) => { if (j === 0) return [0, 0]; const r = Math.ceil(j / 2), sd = j % 2 ? -1 : 1; return [-r * 108, sd * r * 46]; };
      const mv = (b) => { const tl0 = [[0, 0], [1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8]];
        const to = { 0: 7, 1: 0, 3: 1, 5: 3, 7: 5 }; if (!(b in to)) return slot(b);
        const q = b === 0 ? P(20.2, 22.8) : P(21.4 + (b > 1 ? 0.3 : 0), 23.4), a = slot(b), c = slot(to[b]);
        const out = b === 0 ? Math.sin(q * Math.PI) * -70 : 0; return [C.lerp(a[0], c[0], q), C.lerp(a[1], c[1], q) + out]; };
      const VX = C.lerp(1250, 1120, tilt), VY = C.lerp(470, 400, tilt), VS = C.lerp(1.0, 0.45, tilt);
      const lift = bump(9.4, 17.6, 1.0);
      for (let b = 8; b >= 0; b--) { const [ox, oy] = mv(b), bob = Math.sin(T * 1.4 + b * 0.7) * 6, x = VX + ox * VS, y = VY + (oy + bob) * VS;
        const tired = b === 0 ? P(17.8, 19.6) * (1 - P(23.0, 25.0)) : 0;
        A.bird(ctx, x, y + tired * 10 * VS, 0.95 * VS, T * (6.5 - 2.5 * tired) + b * 0.8, { fill: "#140c10", neck: 10, rim: C.mixc([255, 170, 120], [255, 120, 90], tired), rimA: 0.5 - 0.2 * tired });
        if (lift > 0.01 && b > 0 && VS > 0.9) { const [px, py] = mv(Math.max(0, b - 2)); const sx = VX + px * VS - 20, sy = VY + (py + Math.sin(T * 1.4 + (b - 2) * 0.7) * 6) * VS + (oy > 0 ? 18 : -18);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 225, 170], 0.5 * lift); ctx.lineWidth = 2.5; ctx.shadowColor = "rgba(255,210,150,0.9)"; ctx.shadowBlur = 10; ctx.setLineDash([10, 10]); ctx.lineDashOffset = -T * 40;
          ctx.beginPath(); ctx.moveTo(sx, sy); ctx.quadraticCurveTo((sx + x) / 2 - 10, Math.min(sy, y) - 30, x + 6, y - 8); ctx.stroke(); ctx.restore(); } }
      // the road below: you carry the load, rest behind someone, then lead and lift the others
      if (tilt > 0.01) { const GY = C.lerp(1300, 866, tilt);
        ctx.fillStyle = "#0c0709"; ctx.fillRect(-20, GY, W + 40, 400);
        ctx.save(); ctx.strokeStyle = C.rgba([255, 190, 130], 0.35); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-20, GY); ctx.lineTo(W + 20, GY); ctx.stroke();
        ctx.strokeStyle = C.rgba([255, 190, 130], 0.12); for (let k = 0; k < 30; k++) { const x = ((k * 140 - T * 160) % 2100 + 2100) % 2100 - 100; ctx.beginPath(); ctx.moveTo(x, GY + 4); ctx.lineTo(x + 40, GY + 4); ctx.stroke(); } ctx.restore();
        const youX = K([[0, 1240], [29.6, 1240], [32.0, 640], [33.0, 640], [36.0, 1260], [60, 1260]]);
        const front = P(33.0, 36.0), glowY = P(35.0, 37.6), tiredY = P(27.0, 28.6) * (1 - P(29.6, 31.0));
        const others = [[1060, 1], [880, 2], [700, 3]];
        others.forEach(([x0, k]) => { const x = x0 + 60 * P(29.6, 32.0) * (1 - front) - 20 * front + Math.sin(T * 0.6 + k) * 6;
          C.person(ctx, x, GY, 250, { fill: "#0b0608", rim: C.mixc([255, 170, 120], [255, 225, 170], glowY), rimA: 0.4 + 0.25 * glowY, walk: T * 4.2 + k * 1.3 });
          if (glowY > 0.01) C.glow(ctx, x, GY - 150, 120, [255, 210, 150], 0.25 * glowY); });
        const PH = 270, pack = C.lerp(1.0, 0.45, P(29.6, 32.0));
        ctx.save(); ctx.fillStyle = "#0b0608"; ctx.shadowColor = C.rgba([255, 170, 120], 0.5); ctx.shadowBlur = 12;
        ctx.beginPath(); ctx.roundRect(youX - 22 * PH / 180 - 70 * pack, GY - PH * 0.8 + tiredY * 12, 70 * pack, 100 * pack + 10, 14); ctx.fill(); ctx.restore();
        A.person(ctx, youX, GY, PH, { fill: "#0b0608", rim: C.mixc([255, 170, 120], [255, 225, 170], glowY), rimA: 0.55, walk: T * 4.2, lean: 0.12 * tiredY, hunch: 0.5 * tiredY });
        if (glowY > 0.01) { C.glow(ctx, youX, GY - PH * 0.6, 200, [255, 210, 150], 0.4 * glowY);
          ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 225, 170], 0.45 * glowY); ctx.lineWidth = 2.5; ctx.setLineDash([10, 10]); ctx.lineDashOffset = -T * 40;
          others.forEach(([x0]) => { ctx.beginPath(); ctx.moveTo(youX - 30, GY - PH * 0.6); ctx.quadraticCurveTo((youX + x0) / 2, GY - PH - 60, x0 - 20 + 20, GY - 200); ctx.stroke(); }); ctx.restore(); } }
      C.dust(ctx, T, { n: 30, alpha: 0.12, seed: 9, warm: 1, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH3 el aire que sube: eagles ride thermals; the one that flaps gets tired; you stop struggling and open your arms
ST3 = """
      D.sky(ctx, 900, [40, 66, 120], [150, 146, 156], [240, 190, 140]);
      C.sun(ctx, 300, 200, 40, 0.6);
      C.clouds(ctx, T, { y0: 100, y1: 420, n: 10, alpha: 0.3, warm: 0.4, seed: 21, drift: 5 });
      D.dune(ctx, { base: 860, amps: [210, 40], freqs: [0.0024, 0.009], phases: [1.2, 0.3], top: [120, 86, 80], bot: [60, 40, 44], rim: [255, 200, 150], rimA: 0.25, depth: 300 });
      D.dune(ctx, { base: 960, amps: [120, 30], freqs: [0.003, 0.012], phases: [3.0, 1.0], top: [70, 46, 44], bot: [30, 20, 22], rim: [255, 190, 140], rimA: 0.2, depth: 260 });
      const MESA = [[-40, 900], [560, 880], [690, 712], [1230, 706], [1360, 880], [1960, 900]];
      A.land(ctx, MESA, "#120b0b", [255, 200, 150], 0.4);
      D.heat(ctx, 640, 880, T, 0.5);
      const thA = P(9.6, 11.4) * (1 - P(17.4, 19.0)), thB = P(17.8, 19.6) * (1 - P(26.0, 28.0)), thC = P(31.4, 33.4);
      A.thermal(ctx, T, 960, 820, 220, 260, thA, [255, 214, 160], 3);
      A.thermal(ctx, T, 1200, 820, 220, 220, thB, [255, 214, 160], 5);
      A.thermal(ctx, T, 960, 720, 260, 320, thC, [255, 214, 160], 7);
      // the eagle: glides in, then circles up the warm air
      const circ = (cx, y0, y1, a, b, R, w) => { const q = C.clamp((T - a) / (b - a)), an = T * w; return [cx + Math.cos(an) * R, C.lerp(y0, y1, C.ease(q)) + Math.sin(an) * R * 0.22, -Math.sin(an) * w, Math.sin(an)]; };
      let ex, ey, dir, dep;
      if (T < 10.2) { const q = C.clamp((T + 1) / 11.2); ex = C.lerp(-200, 960 - 220, C.ease(q)); ey = 520 + Math.sin(T * 0.8) * 14; dir = 1; dep = 0; }
      else if (T < 18.0) { const cx = 960, R = C.lerp(220, 200, P(10.2, 18)); [ex, ey, dir, dep] = circ(cx, 520, 340, 10.2, 18.0, R, 0.9); }
      else { const R = C.lerp(200, 140, P(18, 24)); const cx = K([[18, 960], [19.8, 1200], [60, 1200]]); [ex, ey, dir, dep] = circ(cx, 340, 400, 18.0, 30.0, R, 0.9); }
      const eS = (T < 25 ? 2.0 : C.lerp(2.0, 1.1, P(25, 28))) * (1 + 0.12 * dep);
      const eA = 1 - P(30.0, 32.0) + P(34.6, 36.0);
      if (T > 34.6) { const q = P(34.6, 37.0), an = T * 0.8; ex = 960 + Math.cos(an) * 300; ey = 380 + Math.sin(an) * 60 - (1 - q) * 120; dir = -Math.sin(an); }
      if (eA > 0.01) { ctx.save(); ctx.globalAlpha = C.clamp(eA); A.bird(ctx, ex, ey, T > 34.6 ? 1.4 : eS, T * 3, { fill: "#140c0c", rim: [255, 210, 160], rimA: 0.5, glide: 1, hold: 0.5, span: 1.35, flip: dir < 0, rot: (dir < 0 ? -1 : 1) * 0.08 * Math.cos(T * 0.9) }); ctx.restore(); }
      // the one that flaps without stopping
      if (T > 18.0 && T < 27.0) { const q = C.clamp((T - 18.0) / 8.0), x = C.lerp(-120, 620, C.eout(q * 1.3)) - P(24.4, 27) * 500, y = C.lerp(440, 640, q) + Math.sin(T * 8) * 10, tired = P(19.5, 24.0);
        A.bird(ctx, x, y, 1.7, T * C.lerp(17, 9, tired), { fill: "#140c0c", rim: C.mixc([255, 200, 150], [200, 120, 110], tired), rimA: 0.5 - 0.25 * tired, rot: 0.1 + 0.25 * tired }); }
      // you on the mesa
      const you = P(25.0, 26.6), fight = bump(28.0, 31.6, 0.6), open = P(31.6, 34.0), PX = 960, GY = 708, PH = 300;
      if (you > 0.01) { ctx.save(); ctx.globalAlpha = you;
        A.lightWings(ctx, T, PX, GY - PH * 0.74, 300, 0.5 * P(35.0, 37.4), 1, [255, 220, 170]);
        C.glow(ctx, PX, GY - PH * 0.6, 220, [255, 210, 150], 0.3 * open);
        A.person(ctx, PX + Math.sin(T * 11) * 3 * fight, GY, PH, { fill: "#0c0708", rim: C.mixc([255, 190, 150], [255, 226, 180], open), rimA: 0.55, hunch: 0.8 * fight, lean: Math.sin(T * 7) * 0.05 * fight, open: open });
        ctx.restore(); }
      C.dust(ctx, T, { n: 40, alpha: 0.14, seed: 13, warm: 1, speed: 0.4 });
"""

# ---------------------------------------------------------------- CH4 la muda: the bird drops its old feathers, hides, renews; you let go of what no longer helps you fly
ST4 = """
      const z = K([[0, 1.0], [26.0, 1.0], [28.6, 0.75], [60, 0.75]]);
      const grey = P(11.0, 13.0) * (1 - P(19.0, 22.0)), renew = P(19.2, 23.0), spread = P(22.6, 24.6) * (1 - P(31.0, 33.0)) + P(40.8, 42.0);
      const sky0 = KC([[0, [26, 30, 40]], [11, [26, 30, 40]], [13, [20, 22, 28]], [20, [20, 22, 28]], [24, [40, 34, 46]], [60, [40, 34, 46]]]);
      const sky1 = KC([[0, [96, 104, 116]], [11, [96, 104, 116]], [13, [70, 74, 80]], [20, [70, 74, 80]], [24, [190, 140, 120]], [60, [190, 140, 120]]]);
      D.sky(ctx, 900, sky0, C.mixc(sky0, sky1, 0.5), sky1);
      C.glow(ctx, 1300, 600, 800, [255, 200, 150], 0.25 * renew);
      ctx.save(); ctx.translate(960, 250); ctx.scale(z, z); ctx.translate(-960, -250);
      C.fog(ctx, T, { y0: 500, y1: 1000, n: 10, alpha: 0.18 + 0.2 * grey, color: [150, 155, 165], seed: 4, drift: 5 });
      // distant trees
      for (let k = 0; k < 9; k++) { const x = 80 + k * 230, h = 380 + (k % 3) * 60; B.tree(ctx, x, 1060, h, { fill: C.rgba([46, 48, 56], 0.8), seed: 30 + k, crown: 0.3, bend: Math.sin(k) * 0.05 }); }
      // the ground and the branch
      ctx.fillStyle = "#0b0a0d"; ctx.fillRect(-400, 1063, W + 800, 600);
      ctx.save(); ctx.strokeStyle = "#0b0a0d"; ctx.lineCap = "round"; ctx.lineWidth = 34; ctx.beginPath(); ctx.moveTo(-300, 690); ctx.quadraticCurveTo(500, 560, 1300, 602); ctx.stroke();
      ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(700, 590); ctx.quadraticCurveTo(820, 520, 860, 440); ctx.moveTo(1160, 600); ctx.quadraticCurveTo(1260, 560, 1330, 500); ctx.stroke(); ctx.restore();
      ctx.fillStyle = "#0b0a0d"; ctx.fillRect(-420, 640, 180, 600);
      // the bird
      const BX = 980, BY = 594, rag = C.clamp(0.75 * P(3.0, 10.8) * (1 - P(19.6, 24.0)));
      const hunch = P(11.6, 13.6) * (1 - P(19.6, 22.0)), flyOff = P(42.2, 45.0);
      if (flyOff < 0.02) A.perched(ctx, BX, BY, 1.3, { fill: "#0b0a0d", rim: C.mixc(C.mixc([170, 176, 190], [110, 112, 120], grey), [255, 214, 160], renew), rimA: 0.5 - 0.25 * grey + 0.2 * renew, ragged: rag, hunch: hunch, spread: spread, newA: 0.8 * renew * (1 - 0.6 * P(26, 28)) + 0.6 * P(40.8, 42), seed: 11 });
      else { A.bird(ctx, BX + flyOff * 700, BY - 120 - flyOff * 420, 1.6, T * 6, { fill: "#0b0a0d", rim: [255, 214, 160], rimA: 0.6 }); }
      // old feathers drop
      for (let i = 0; i < 14; i++) { const t0 = 3.0 + i * 0.55, q = C.clamp((T - t0) / 6.5); if (q <= 0) continue;
        const [x, y, an] = A.fall(BX - 40 + (i % 5) * 18, BY - 110 + (i % 3) * 20, q, 1050 - BY + 90, 40 + i);
        const gold = P(37.4, 39.4); A.feather(ctx, x, Math.min(y, 1058), 46, an * (1 - q) + (q >= 1 ? 0.2 : 0), C.mixc([120, 122, 130], [255, 214, 150], gold), q >= 1 ? (1 - P(39.4, 41.0)) : 1, gold * 0.8); }
      // you, below the tree
      const you = P(26.4, 28.6), PX = 960, GY = 1063, PH = 380, dull = P(29.8, 31.6) * (1 - P(37.2, 39.0)), glowY = P(37.4, 40.0) + 0.6 * P(40.8, 43);
      if (you > 0.01) { ctx.save(); ctx.globalAlpha = you;
        C.glow(ctx, PX, GY - PH * 0.6, 260, [255, 210, 150], 0.35 * glowY);
        A.person(ctx, PX, GY, PH, { fill: "#0b0a0d", rim: C.mixc(C.mixc([170, 176, 190], [100, 102, 110], dull), [255, 214, 160], C.clamp(glowY)), rimA: 0.5 - 0.2 * dull + 0.2 * glowY, hunch: 0.5 * dull });
        ctx.restore();
        // pieces that drift off you
        for (let i = 0; i < 12; i++) { const t0 = 30.2 + i * 0.4, q = C.clamp((T - t0) / 5.0); if (q <= 0) continue; const r = C.rng(70 + i);
          const sx = PX + (r() - 0.5) * 60, sy = GY - PH * (0.3 + r() * 0.6), gold = P(37.4, 39.0);
          const [x, y, an] = A.fall(sx, sy, q, (GY - sy) - 4, 90 + i); const lift = P(40.8, 44.0);
          A.feather(ctx, x + lift * (r() - 0.5) * 200, y - lift * (300 + r() * 300), 34, an, C.mixc([120, 122, 130], [255, 214, 150], gold), (1 - 0.3 * q) * (1 - lift), gold); } }
      ctx.restore();
      C.dust(ctx, T, { n: 34, alpha: 0.12, seed: 17, warm: renew, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH5 la migración: a few birds crossing the ocean through days and storms; you walk a long pier into the fog until land appears
ST5 = """
      const HZ = 600, pier = P(28.9, 30.2), storm = bump(10.8, 13.0, 0.8) + bump(19.6, 28.6, 1.0);
      const fl = M.flash(T, [11.6, 20.6, 24.1, 27.2]);
      const s0 = KC([[0, [6, 8, 20]], [7.0, [6, 8, 20]], [8.2, [40, 90, 160]], [9.4, [60, 40, 70]], [10.6, [6, 8, 20]], [60, [6, 8, 20]]]);
      const s1 = KC([[0, [20, 30, 56]], [7.0, [20, 30, 56]], [8.2, [150, 190, 220]], [9.4, [230, 130, 90]], [10.6, [20, 30, 56]], [29.0, [20, 30, 56]], [31, [60, 66, 80]], [42, [60, 66, 80]], [45, [150, 120, 120]], [60, [150, 120, 120]]]);
      D.sky(ctx, HZ, C.mixc(s0, [10, 12, 16], C.clamp(storm) * 0.6), C.mixc(C.mixc(s0, s1, 0.5), [30, 34, 40], C.clamp(storm) * 0.5), C.mixc(s1, [40, 46, 56], C.clamp(storm) * 0.6));
      ctx.fillStyle = C.rgba([210, 220, 255], 0.35 * fl); ctx.fillRect(0, 0, W, HZ + 40);
      D.stars(ctx, T, 0.6 * (1 - C.clamp(storm)) * (1 - bump(7.0, 10.6, 0.8)) * (1 - pier), 51, 260, HZ, 0);
      D.moon(ctx, 1480, 200, 26, (1 - C.clamp(storm)) * (1 - bump(7.0, 10.6, 0.8)) * (1 - pier));
      C.clouds(ctx, T, { y0: 60, y1: 420, n: 14, alpha: 0.2 + 0.4 * C.clamp(storm), seed: 31, drift: -20 - 60 * C.clamp(storm) });
      if (fl > 0.05) M.bolt(ctx, 1500, 80, HZ, 7 + Math.floor(T), fl);
      // land far away, revealed at the end
      const land = P(42.0, 45.0);
      if (land > 0.01) { ctx.save(); ctx.globalAlpha = land; D.dune(ctx, { base: HZ + 2, amps: [26, 10], freqs: [0.006, 0.02], phases: [1.0, 0.3], top: [60, 46, 56], bot: [60, 46, 56], rim: [255, 200, 150], rimA: 0.5, depth: 20 }); ctx.restore();
        C.glow(ctx, 960, HZ - 10, 500, [255, 190, 130], 0.35 * land); }
      // the sea
      const amp = 1 + 2.5 * C.clamp(storm);
      const yS = (x) => M.surf(x, T * (1 + C.clamp(storm)), { base: HZ + 4, amps: [3 * amp, 1.5 * amp], freqs: [0.01, 0.03], speeds: [1.2, 2.1] });
      M.water(ctx, yS, { top: C.mixc([16, 22, 40], [40, 60, 80], bump(7.0, 10.6, 0.8)), bot: [2, 3, 8], rim: [170, 190, 230], rimA: 0.3, depth: 480 });
      M.glints(ctx, T, HZ + 6, 1080, [190, 205, 240], 0.5 * (1 - C.clamp(storm)) * (1 - pier), 5, 180, 1480, 500);
      for (let k = 0; k < 7; k++) { const y = HZ + 30 + k * k * 9, ph = T * (1.2 + 0.8 * C.clamp(storm)) + k; ctx.save(); ctx.strokeStyle = C.rgba([170, 190, 230], 0.12 + 0.12 * C.clamp(storm)); ctx.lineWidth = 1 + k * 0.4; ctx.beginPath();
        for (let x = -20; x <= W + 20; x += 20) { const yy = y + Math.sin(x * 0.006 + ph + k * 0.7) * (2 + k) * amp; if (x === -20) ctx.moveTo(x, yy); else ctx.lineTo(x, yy); } ctx.stroke(); ctx.restore(); }
      // the long pier into the fog
      if (pier > 0.01) { ctx.save(); ctx.globalAlpha = pier; const VX = 960, VY = HZ + 6;
        ctx.fillStyle = "#0b0b10"; ctx.beginPath(); ctx.moveTo(VX - 6, VY); ctx.lineTo(VX + 6, VY); ctx.lineTo(VX + 330, 1090); ctx.lineTo(VX - 330, 1090); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = C.rgba([170, 180, 210], 0.18); ctx.lineWidth = 1.5;
        for (let k = 0; k < 26; k++) { const q = ((k / 26 + T * 0.035) % 1), d = Math.pow(q, 2.2), y = C.lerp(VY, 1090, d), hw = C.lerp(6, 330, d); ctx.beginPath(); ctx.moveTo(VX - hw, y); ctx.lineTo(VX + hw, y); ctx.stroke(); }
        ctx.strokeStyle = C.rgba([170, 190, 230], 0.3); ctx.beginPath(); ctx.moveTo(VX - 6, VY); ctx.lineTo(VX - 330, 1090); ctx.moveTo(VX + 6, VY); ctx.lineTo(VX + 330, 1090); ctx.stroke();
        for (let k = 0; k < 12; k++) { const q = ((k / 12 + T * 0.035) % 1), d = Math.pow(q, 2.2), y = C.lerp(VY, 1090, d), hw = C.lerp(6, 345, d), ph = C.lerp(2, 70, d); ctx.fillStyle = "#0b0b10"; ctx.fillRect(VX - hw - 3 * d, y - ph, 6 * d + 1, ph); ctx.fillRect(VX + hw - 3 * d, y - ph, 6 * d + 1, ph); }
        ctx.restore();
        C.fog(ctx, T, { y0: HZ - 80, y1: HZ + 120, n: 12, alpha: 0.5 * (1 - 0.7 * land), color: [120, 128, 145], seed: 8, drift: 3 });
        const PH = 290, GY = 866; ctx.save(); ctx.globalAlpha = pier;
        C.person(ctx, 960, GY, PH, { fill: "#07070b", rim: C.mixc([150, 165, 210], [255, 200, 150], land), rimA: 0.5, walk: T * 3.6 }); ctx.restore(); }
      C.fog(ctx, T, { y0: 300, y1: 900, n: 12, alpha: 0.9 * bump(28.5, 30.6, 0.9), color: [90, 96, 110], seed: 19, drift: 2 });
      // the flock crossing
      const N = 7, fly = 1 - pier * 0.55;
      for (let i = 0; i < N; i++) { const r = C.rng(60 + i), push = C.clamp(storm) * (r() - 0.3) * 50;
        let x = 760 + i * 64 + Math.sin(T * 0.5 + i) * 18, y = 440 + (r() - 0.5) * 80 + Math.sin(T * 1.1 + i * 2) * (8 + 18 * C.clamp(storm)) + push;
        if (pier > 0.01) { x = C.lerp(x, 880 + i * 26, pier); y = C.lerp(y, 420 + (i % 3) * 14, pier) + P(36.0, 46) * -10; }
        const sc = (0.7 + r() * 0.15) * fly, lead = i === N - 1 ? 1 : 0;
        A.bird(ctx, x, y, sc, T * (9 + 6 * C.clamp(storm)) + i * 1.7, { fill: "#05050a", rim: lead ? [255, 214, 160] : [160, 180, 230], rimA: 0.45 + 0.3 * lead * bump(13.0, 19.4, 0.8) + 0.3 * P(36.0, 38.0), rot: C.clamp(storm) * Math.sin(T * 3 + i) * 0.25 });
        if (lead) C.glow(ctx, x + 8, y, 60, [255, 214, 160], 0.4 * bump(13.0, 19.4, 0.8)); }
      // a faint line ahead: they only know they must go
      { const a = 0.4 * bump(14.0, 19.4, 0.8); if (a > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 214, 160], a); ctx.setLineDash([6, 12]); ctx.lineDashOffset = -T * 30; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(1200, 440); ctx.quadraticCurveTo(1500, 420, 1940, 470); ctx.stroke(); ctx.restore(); } }
      M.rain(ctx, T, 0.9 * C.clamp(storm), { ang: -0.35, speed: 1600, n: 320 });
      C.dust(ctx, T, { n: 30, alpha: 0.1, seed: 23, warm: land, speed: 0.2 });
"""

# ---------------------------------------------------------------- CH6 cierre: the flock reaches the coast at sunrise; the five lessons circle you; you open your wings
ST6 = """
      const L = P(0, 9.0), HZ = 640, end = P(47.0, 49.0);
      D.sky(ctx, HZ, C.mixc([10, 12, 34], [60, 60, 110], L), C.mixc([40, 40, 80], [230, 130, 110], L), C.mixc([90, 70, 90], [255, 200, 130], L));
      const sunY = C.lerp(HZ + 60, HZ - 70, P(4.0, 16.0));
      C.sun(ctx, 960, sunY, 54, 0.5 + 0.5 * L, HZ);
      C.rays(ctx, 960, sunY, T, 0.6 * L, 11, 1100);
      C.clouds(ctx, T, { y0: 120, y1: 460, n: 12, alpha: 0.25, warm: 1, seed: 41, drift: 4 });
      // headlands outside the safe zone
      A.land(ctx, [[-40, 520], [140, 500], [300, 560], [390, 660], [420, HZ + 20]], "#120a10", [255, 190, 140], 0.35 * L);
      A.land(ctx, [[1520, HZ + 20], [1560, 600], [1680, 540], [1820, 520], [1960, 530]], "#120a10", [255, 190, 140], 0.35 * L);
      // sea and its light path
      const yS = (x) => M.surf(x, T, { base: HZ + 2, amps: [2, 1], freqs: [0.01, 0.03], speeds: [1.0, 1.7] });
      M.water(ctx, yS, { top: C.mixc([30, 30, 60], [170, 110, 100], L), bot: [30, 20, 30], rim: [255, 200, 150], rimA: 0.3, depth: 220 });
      M.glints(ctx, T, HZ + 4, 830, [255, 214, 160], 0.8 * L, 7, 200, 960, 260);
      // beach
      const BEACH = 826; ctx.fillStyle = "#120b0d"; ctx.beginPath(); ctx.moveTo(-20, BEACH + 10); for (let x = -20; x <= W + 20; x += 30) ctx.lineTo(x, BEACH + Math.sin(x * 0.004) * 6); ctx.lineTo(W + 20, H + 10); ctx.lineTo(-20, H + 10); ctx.closePath(); ctx.fill();
      ctx.save(); ctx.strokeStyle = C.rgba([255, 214, 160], 0.35 * L); ctx.lineWidth = 2; ctx.beginPath(); for (let x = -20; x <= W + 20; x += 30) { const y = BEACH + Math.sin(x * 0.004) * 6; if (x === -20) ctx.moveTo(x, y); else ctx.lineTo(x, y); } ctx.stroke(); ctx.restore();
      // the flock arrives and lands, then takes off again at the end
      const NB = 22, rb = C.rng(77), takeoff = C.clamp((T - 47.2) / 6.0);
      for (let i = 0; i < NB; i++) { const lx = 470 + rb() * 980, sx = 2100 + rb() * 500, sy = 260 + rb() * 160, d0 = rb() * 2.5, sc = 0.45 + rb() * 0.15, fl = rb() < 0.5;
        if (Math.abs(lx - 960) < 110) continue;
        const q = C.clamp((T - d0) / 11.0);
        if (takeoff > 0) { const k = C.clamp(takeoff * 1.4 - rb() * 0.3); const x = lx + k * (rb() - 0.5) * 900, y = BEACH - 6 - C.eout(k) * (600 + rb() * 300);
          if (k <= 0.01) A.perched(ctx, lx, BEACH - 2, 0.2, { fill: "#120b0d", rim: [255, 200, 150], rimA: 0.4, flip: fl, seed: i });
          else A.bird(ctx, x, y, sc, T * 12 + i, { fill: "#120b0d", rim: [255, 214, 160], rimA: 0.5, flip: x < lx }); }
        else if (q < 1) { const x = C.lerp(sx, lx, C.eout(q)), y = C.lerp(sy, BEACH - 8, Math.pow(q, 2.2)); A.bird(ctx, x, y, sc, T * 9 + i, { fill: "#120b0d", rim: [255, 200, 150], rimA: 0.45, flip: true, glide: q > 0.8 ? 0.8 : 0 }); }
        else A.perched(ctx, lx, BEACH - 2, 0.2, { fill: "#120b0d", rim: [255, 200, 150], rimA: 0.4, flip: fl, seed: i }); }
      // you
      const PX = 960, GY = BEACH + 4, PH = 300, wings = 0.55 * P(34.6, 36.4) + 0.45 * P(47.2, 48.8), open = 0.6 * P(39.4, 43.0) + 0.4 * P(47.2, 48.6);
      A.lightWings(ctx, T, PX, GY - PH * 0.74, 340, wings * (1 - 0.15 * bump(36.9, 38.6, 0.5)), C.lerp(0.4, 1.0, P(47.2, 48.8)), [255, 220, 170]);
      C.glow(ctx, PX, GY - PH * 0.6, 260, [255, 214, 150], 0.25 + 0.3 * wings);
      A.person(ctx, PX, GY, PH, { fill: "#0c0709", rim: [255, 214, 160], rimA: 0.6 + 0.2 * wings, open: open });
      // the five lessons circle you, then rise
      const REC = [19.3, 22.2, 25.2, 27.6, 30.8];
      REC.forEach((t0, i) => { const a = P(t0, t0 + 1.0); if (a <= 0.01) return; const rise = P(47.4, 52.0);
        const an = T * 0.7 + i * 1.2566, x = PX + Math.cos(an) * C.lerp(330, 180, rise), y = 560 + Math.sin(an) * 70 - rise * 420 - i * rise * 30;
        A.lightBird(ctx, x, y, 0.62, T * 6 + i, LCOL[i], a * (1 - 0.3 * bump(34.6, 46.0, 1.0)), { flip: Math.sin(an) > 0, glide: 0.3 }); });
      C.dust(ctx, T, { n: 70, alpha: 0.22 * L, seed: 19, warm: 1, speed: 0.2 });
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("Lo que las aves<br>te enseñan", 1.2, 9.6, "font-size:96px", "kick", "QUIET MIND"),
        ("Cinco lecciones para ti.", 33.8, None, "font-size:84px; color:#fff1de", None, None)],
    1: [("I · El nido", 0.0, 7.0, "font-size:84px; color:#ffeede", None, None),
        ("Aprende a volar mientras cae.", 19.8, 22.6, "font-size:74px; color:#fff1de", None, None),
        ("Vas a aprender en el salto.", 40.4, None, "font-size:80px; color:#ffe6c4", None, None)],
    2: [("II · La bandada", 0.0, 7.0, "font-size:84px; color:#ffeede", None, None),
        ("Nadie va al frente todo el tiempo.", 24.4, 29.2, "font-size:66px; color:#fff1de", None, None),
        ("Nadie llega lejos<br>volando solo.", 38.3, None, "font-size:84px; color:#ffe6c4", None, None)],
    3: [("III · El aire que sube", 0.0, 7.0, "font-size:84px; color:#fff1de", None, None),
        ("No todo se logra a la fuerza.", 25.6, 30.4, "font-size:70px; color:#fff1de", None, None),
        ("A veces solo tienes<br>que aprender a planear.", 37.6, None, "font-size:80px; color:#ffe6c4", None, None)],
    4: [("IV · La muda", 0.0, 7.0, "font-size:84px; color:#e8ecf2", None, None),
        ("Se están renovando.", 19.0, 25.4, "font-size:80px; color:#ffe6c4", None, None),
        ("Lo que se cae hoy le hace espacio<br>a lo que te va a levantar.", 40.8, None, "font-size:66px; color:#ffe6c4", None, None)],
    5: [("V · La migración", 0.0, 7.0, "font-size:84px; color:#e6ecf6", None, None),
        ("Solo saben que tienen que ir.", 14.2, 19.2, "font-size:70px; color:#e6ecf6", None, None),
        ("Que no veas la tierra<br>no significa que no exista.", 42.2, None, "font-size:74px; color:#ffe6c4", None, None)],
    6: [("Tú también tienes alas.", 34.4, 38.6, "font-size:86px; color:#fff1de", None, None),
        ("No naciste para quedarte<br>en el nido.", 44.2, 47.0, "font-size:82px; color:#fff1de", None, None),
        ("Naciste para volar.", 47.3, None, "font-size:96px; color:#fff1de", "kick", "QUIET MIND")],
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

_fix = {"muchas aves pierden sus plumas. Las viejas,": "muchas aves pierden sus plumas.",
        "las gastadas, las rotas por el viento.": "Las viejas, las gastadas, las rotas por el viento."}
_split = {"Las águilas casi no aletean. Pueden pasar horas en el cielo sin gastar fuerzas.": ["Las águilas casi no aletean.", "Pueden pasar horas en el cielo sin gastar fuerzas."]}
CUES = []
for a, b, t in _T['cues']:
    t = _fix.get(t, t)
    if t in _split:
        p1, p2 = _split[t]; m = round(a + (b - a) * len(p1) / (len(p1) + len(p2)), 2)
        CUES += [(a, m, p1), (m + 0.05, b, p2)]
    else: CUES.append((a, b, t))
