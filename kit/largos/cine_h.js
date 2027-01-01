/* Cinematic drawing helpers for the "Nadie va a venir" film. Pure functions of time: deterministic. */
(function () {
  const W = 1920, H = 1080;
  const C = {};
  C.W = W; C.H = H;
  C.clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  C.lerp = (a, b, k) => a + (b - a) * k;
  C.prog = (t, a, b) => C.clamp((t - a) / (b - a));
  C.ease = (x) => { x = C.clamp(x); return x * x * (3 - 2 * x); };
  C.eout = (x) => { x = C.clamp(x); return 1 - Math.pow(1 - x, 3); };
  C.rng = (seed) => { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
  const mix = (c1, c2, k) => c1.map((v, i) => Math.round(C.lerp(v, c2[i], k)));
  C.rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
  C.COOL = [150, 170, 200];
  C.WARM = [255, 176, 92];
  C.mixc = mix;

  C.sky = (ctx, o) => {
    const hz = o.hz ?? 1020, warm = o.warm ?? 0, glow = o.glow ?? 0.25;
    const top = mix([2, 3, 6], [10, 14, 34], warm * 0.8);
    const mid = mix([6, 8, 14], [70, 40, 40], warm);
    const hor = mix(C.COOL, C.WARM, warm);
    const g = ctx.createLinearGradient(0, 0, 0, hz);
    g.addColorStop(0, C.rgba(top, 1));
    g.addColorStop(0.6, C.rgba(mid, 1));
    g.addColorStop(1, C.rgba(mix(mid, hor, glow), 1));
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, hz + 1);
    const f = ctx.createLinearGradient(0, hz, 0, H);
    f.addColorStop(0, C.rgba(mix([4, 5, 8], hor, glow * 0.35), 1));
    f.addColorStop(0.25, "rgb(3,3,5)");
    f.addColorStop(1, "rgb(0,0,0)");
    ctx.fillStyle = f; ctx.fillRect(0, hz, W, H - hz);
    // horizon haze line
    const hg = ctx.createLinearGradient(0, hz - 90, 0, hz + 60);
    hg.addColorStop(0, C.rgba(hor, 0));
    hg.addColorStop(0.6, C.rgba(hor, 0.35 * glow));
    hg.addColorStop(1, C.rgba(hor, 0));
    ctx.fillStyle = hg; ctx.fillRect(0, hz - 90, W, 150);
  };

  C.floor = (ctx, t, o) => {
    const hz = o.hz ?? 1020, a = o.alpha ?? 0.22, speed = o.speed ?? 0.2, vx = o.vx ?? 540;
    const col = o.color || [200, 210, 230];
    ctx.save();
    ctx.lineWidth = 1.5;
    for (let i = 0; i < 18; i++) {
      let z = ((i / 18 + t * speed) % 1);
      z = 1 - z;
      const d = 0.04 + z * z * 1.0;
      const y = hz + 22 / d;
      if (y > H) continue;
      ctx.strokeStyle = C.rgba(col, a * C.clamp((y - hz) / 500) );
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke();
    }
    for (let k = -12; k <= 12; k++) {
      const xb = vx + k * 260;
      const g = ctx.createLinearGradient(0, hz, 0, H);
      g.addColorStop(0, C.rgba(col, 0)); g.addColorStop(1, C.rgba(col, a * 0.9));
      ctx.strokeStyle = g;
      ctx.beginPath(); ctx.moveTo(vx + k * 4, hz); ctx.lineTo(xb, H); ctx.stroke();
    }
    ctx.restore();
  };

  C.dust = (ctx, t, o) => {
    const r = C.rng(o.seed ?? 7), n = o.n ?? 120, warm = o.warm ?? 0, a = o.alpha ?? 0.5;
    const col = mix([220, 228, 240], C.WARM, warm);
    const box = o.box || [0, 0, W, H];
    ctx.save();
    ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) {
      const bx = r(), by = r(), z = 0.2 + r() * 0.8, ph = r() * 6.28, sp = (o.speed ?? 1) * (0.2 + r());
      let x = box[0] + ((bx * box[2] + Math.sin(t * 0.3 * sp + ph) * 30 * z + t * (12 + (o.wind || 0)) * sp * z) % box[2] + box[2]) % box[2];
      let y = box[1] + ((by * box[3] - t * 18 * sp * z) % box[3] + box[3]) % box[3];
      const s = 0.8 + z * 2.6;
      const tw = 0.55 + 0.45 * Math.sin(t * 1.7 * sp + ph);
      if (o.mask && !o.mask(x, y)) continue;
      if (o.streak) {
        ctx.strokeStyle = C.rgba(col, a * z * tw * 0.8); ctx.lineWidth = s * 0.9;
        ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - o.streak * z, y + o.streak * z * 0.06); ctx.stroke();
      } else {
        ctx.fillStyle = C.rgba(col, a * z * tw);
        ctx.beginPath(); ctx.arc(x, y, s, 0, 6.283); ctx.fill();
      }
    }
    ctx.restore();
  };

  C.cone = (ctx, x, y0, y1, w0, w1, alpha, warm = 0) => {
    const col = mix([215, 225, 245], C.WARM, warm);
    ctx.save();
    ctx.globalCompositeOperation = "lighter";
    const g = ctx.createLinearGradient(0, y0, 0, y1);
    g.addColorStop(0, C.rgba(col, alpha / 3));
    g.addColorStop(1, C.rgba(col, alpha * 0.05));
    ctx.fillStyle = g;
    for (const k of [1.25, 0.95, 0.65]) {
      ctx.beginPath();
      ctx.moveTo(x - w0 * k / 2, y0); ctx.lineTo(x + w0 * k / 2, y0); ctx.lineTo(x + w1 * k / 2, y1); ctx.lineTo(x - w1 * k / 2, y1); ctx.closePath();
      ctx.fill();
    }
    ctx.restore();
  };

  C.glow = (ctx, x, y, r, col, a) => {
    ctx.save();
    ctx.globalCompositeOperation = "lighter";
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, C.rgba(col, a)); g.addColorStop(0.35, C.rgba(col, a * 0.35)); g.addColorStop(1, C.rgba(col, 0));
    ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r);
    ctx.restore();
  };

  C.sun = (ctx, x, y, r, a, hz) => {
    C.glow(ctx, x, y, r * 7, [255, 150, 70], 0.5 * a);
    C.glow(ctx, x, y, r * 2.6, [255, 200, 130], 0.7 * a);
    ctx.save();
    if (hz != null) { ctx.beginPath(); ctx.rect(0, 0, W, hz); ctx.clip(); }
    ctx.fillStyle = C.rgba([255, 236, 200], a);
    ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill();
    ctx.restore();
  };

  C.rays = (ctx, x, y, t, a, n = 9, len = 1400) => {
    ctx.save();
    ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) {
      const ang = -Math.PI / 2 + (i - (n - 1) / 2) * 0.17 + Math.sin(t * 0.25 + i) * 0.03;
      const w = 0.035 + 0.02 * Math.sin(i * 2.1);
      const al = a * (0.5 + 0.5 * Math.sin(t * 0.6 + i * 1.7));
      const g = ctx.createLinearGradient(x, y, x + Math.cos(ang) * len, y + Math.sin(ang) * len);
      g.addColorStop(0, C.rgba([255, 205, 140], 0.28 * al)); g.addColorStop(1, C.rgba([255, 205, 140], 0));
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.moveTo(x, y);
      ctx.lineTo(x + Math.cos(ang - w) * len, y + Math.sin(ang - w) * len);
      ctx.lineTo(x + Math.cos(ang + w) * len, y + Math.sin(ang + w) * len);
      ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  };

  // silhouette person, feet at (x,y), height h. o.fill, o.rim (color), o.rimA, o.walk (phase)
  C.person = (ctx, x, y, h, o = {}) => {
    const s = h / 180, fill = o.fill || "#050506";
    const walk = o.walk ?? null;
    ctx.save();
    ctx.translate(x, y); if (o.lean) ctx.rotate(o.lean); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s);
    const path = () => {
      ctx.beginPath();
      ctx.arc(0, -158, 15, 0, 6.283);
      ctx.moveTo(-6, -144); ctx.lineTo(6, -144); ctx.lineTo(6, -138); ctx.lineTo(-6, -138); ctx.closePath();
      ctx.roundRect(-22, -138, 44, 66, [14, 14, 6, 6]);
      const sw = walk == null ? 0 : Math.sin(walk) * 9;
      ctx.roundRect(-30 - sw * 0.3, -134, 10, 58, 5);
      ctx.roundRect(20 + sw * 0.3, -134, 10, 58, 5);
      ctx.roundRect(-19 + sw * 0.5, -76, 17, 76, 6);
      ctx.roundRect(2 - sw * 0.5, -76, 17, 76, 6);
    };
    if (o.rim) {
      ctx.save();
      ctx.shadowColor = C.rgba(o.rim, o.rimA ?? 0.9);
      ctx.shadowBlur = (o.rimBlur ?? 22) * s;
      ctx.fillStyle = C.rgba(o.rim, o.rimA ?? 0.9);
      path(); ctx.fill();
      ctx.restore();
      ctx.save(); ctx.translate(o.rimDx ?? 0, 0);
      ctx.fillStyle = fill; ctx.scale(0.965, 0.985); path(); ctx.fill(); ctx.restore();
    } else {
      ctx.fillStyle = fill; path(); ctx.fill();
    }
    ctx.restore();
  };

  C.shadow = (ctx, x, y, w, a) => {
    ctx.save();
    const g = ctx.createRadialGradient(x, y, 0, x, y, w);
    g.addColorStop(0, `rgba(0,0,0,${a})`); g.addColorStop(1, "rgba(0,0,0,0)");
    ctx.fillStyle = g; ctx.scale(1, 0.22); ctx.translate(0, y / 0.22 - y);
    ctx.beginPath(); ctx.arc(x, y, w, 0, 6.283); ctx.fill();
    ctx.restore();
  };

  C.clouds = (ctx, t, o) => {
    const r = C.rng(o.seed ?? 3), n = o.n ?? 14, y0 = o.y0, y1 = o.y1, a = o.alpha ?? 0.5, warm = o.warm ?? 0;
    const col = mix([120, 130, 150], [255, 190, 140], warm);
    ctx.save();
    for (let i = 0; i < n; i++) {
      const bx = r() * W * 1.4 - W * 0.2, by = C.lerp(y0, y1, r()), rw = 180 + r() * 320, rh = 40 + r() * 70;
      const x = ((bx + t * (o.drift ?? 10) * (0.5 + r())) % (W * 1.4)) - W * 0.2;
      const y = by + (o.dy ? o.dy(t, i) : 0);
      C.soft(ctx, x, y, rw * 1.25, rh * 1.6, col, a * (0.4 + r() * 0.6));
    }
    ctx.restore();
  };

  C.fog = (ctx, t, o) => {
    const r = C.rng(o.seed ?? 5), n = o.n ?? 10, a = o.alpha ?? 0.5;
    const col = o.color || [150, 160, 180];
    ctx.save();
    for (let i = 0; i < n; i++) {
      const bx = r() * (W + 320) - 160, by = C.lerp(o.y0, o.y1, r()), rw = 260 + r() * 380, rh = 90 + r() * 160;
      const part = o.part ? o.part(i, bx) : 0;
      const x = bx + Math.sin(t * 0.15 + i) * 40 + t * (o.drift ?? 6) * (0.5 + r()) + part;
      C.soft(ctx, x, by, rw * 1.3, rh * 1.7, col, a * (0.5 + r() * 0.5));
    }
    ctx.restore();
  };

  C.soft = (ctx, x, y, rx, ry, col, a) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(1, ry / rx);
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, rx);
    g.addColorStop(0, C.rgba(col, a)); g.addColorStop(0.5, C.rgba(col, a * 0.55)); g.addColorStop(1, C.rgba(col, 0));
    ctx.fillStyle = g; ctx.fillRect(-rx, -rx, 2 * rx, 2 * rx); ctx.restore();
  };

  C.vignette = (ctx, a = 0.75) => { const M = Math.max(W, H);
    const g = ctx.createRadialGradient(W / 2, H * 0.48, M * 0.28, W / 2, H * 0.5, M * 0.62);
    g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, `rgba(0,0,0,${a})`);
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  };

  window.CINE = C;
})();

/* Desert helpers (horizontal 1920x1080) */
(function () {
  const C = window.CINE, W = C.W, H = C.H, D = {};
  D.keys = (K, T) => { if (T <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (T <= K[i][0]) { const k = (T - K[i-1][0]) / (K[i][0] - K[i-1][0]); return C.lerp(K[i-1][1], K[i][1], C.ease(k)); } return K[K.length-1][1]; };
  D.kc = (K, T) => { if (T <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (T <= K[i][0]) { const k = C.ease((T - K[i-1][0]) / (K[i][0] - K[i-1][0])); return C.mixc(K[i-1][1], K[i][1], k); } return K[K.length-1][1]; };
  // sky with explicit palette
  D.sky = (ctx, hz, top, mid, hor) => {
    const g = ctx.createLinearGradient(0, 0, 0, hz + 40);
    g.addColorStop(0, C.rgba(top, 1)); g.addColorStop(0.62, C.rgba(mid, 1)); g.addColorStop(1, C.rgba(hor, 1));
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, hz + 40);
  };
  D.stars = (ctx, t, a, seed = 11, n = 260, hz = 600, rot = 0) => {
    if (a <= 0.01) return; const r = C.rng(seed);
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) {
      let x = r() * W * 1.2 - W * 0.1, y = r() * hz * 1.05; const s = 0.6 + r() * r() * 2.4, ph = r() * 6.28;
      if (rot) { const cx = W * 0.5, cy = -200, dx = x - cx, dy = y - cy, an = rot; x = cx + dx * Math.cos(an) - dy * Math.sin(an); y = cy + dx * Math.sin(an) + dy * Math.cos(an); }
      const tw = 0.6 + 0.4 * Math.sin(t * (0.8 + r() * 2) + ph);
      const fade = C.clamp((hz - y) / 220);
      ctx.fillStyle = C.rgba([225, 232, 255], a * tw * fade * (0.35 + 0.65 * r()));
      ctx.beginPath(); ctx.arc(x, y, s, 0, 6.283); ctx.fill();
    }
    ctx.restore();
  };
  // dune ridge height
  D.ridge = (x, o) => { let y = o.base; const A = o.amps, F = o.freqs, P = o.phases; for (let k = 0; k < A.length; k++) y -= A[k] * (0.5 + 0.5 * Math.sin(x * F[k] + P[k])); return y; };
  // draw a dune layer. o: base, amps, freqs, phases, off (x offset), top (color), bot, rim, rimA, rimW
  D.dune = (ctx, o) => {
    const off = o.off || 0, step = 12;
    const yAt = (x) => D.ridge(x + off, o);
    let minY = 1e9; for (let x = -20; x <= W + 20; x += step) minY = Math.min(minY, yAt(x));
    ctx.save();
    ctx.beginPath(); ctx.moveTo(-20, H + 10);
    for (let x = -20; x <= W + 20; x += step) ctx.lineTo(x, yAt(x));
    ctx.lineTo(W + 20, H + 10); ctx.closePath();
    const g = ctx.createLinearGradient(0, minY, 0, Math.min(H, minY + (o.depth || 420)));
    g.addColorStop(0, C.rgba(o.top, 1)); g.addColorStop(1, C.rgba(o.bot, 1));
    ctx.fillStyle = g; ctx.fill();
    if (o.rimA > 0.01) {
      ctx.globalCompositeOperation = "lighter"; ctx.lineWidth = o.rimW || 2.2;
      ctx.shadowColor = C.rgba(o.rim, o.rimA); ctx.shadowBlur = 10;
      ctx.strokeStyle = C.rgba(o.rim, o.rimA);
      ctx.beginPath(); for (let x = -20; x <= W + 20; x += step) { const y = yAt(x); if (x === -20) ctx.moveTo(x, y); else ctx.lineTo(x, y); } ctx.stroke();
    }
    ctx.restore();
    return yAt;
  };
  // sand blown off crests / wind streaks
  D.wind = (ctx, t, a, o = {}) => {
    if (a <= 0.01) return; const r = C.rng(o.seed || 5), n = o.n || 160, col = o.col || [220, 200, 170], sp = o.speed || 900, y0 = o.y0 ?? 0, y1 = o.y1 ?? H;
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round";
    for (let i = 0; i < n; i++) { const z = 0.3 + r() * 0.7, bx = r(), by = r();
      const x = ((bx * (W + 400) + t * sp * z) % (W + 400)) - 200, y = C.lerp(y0, y1, by) + Math.sin(t * 2 + i) * 6;
      const L = (40 + 140 * z) * (o.len || 1);
      ctx.strokeStyle = C.rgba(col, a * z * 0.35); ctx.lineWidth = 0.8 + 1.6 * z;
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - L, y + L * 0.04); ctx.stroke(); }
    ctx.restore();
  };
  D.palm = (ctx, x, y, h, sway, fill = "#050507", rim = null, rimA = 0) => {
    ctx.save(); ctx.translate(x, y);
    const lean = 0.12 + sway, topX = Math.sin(lean) * h, topY = -h;
    ctx.fillStyle = fill; ctx.strokeStyle = fill;
    if (rim) { ctx.shadowColor = C.rgba(rim, rimA); ctx.shadowBlur = 14; }
    ctx.lineWidth = h * 0.05; ctx.lineCap = "round";
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(topX * 0.2, topY * 0.55, topX, topY); ctx.stroke();
    for (let k = 0; k < 8; k++) { const an = -Math.PI / 2 + (k - 3.5) * 0.42 + Math.sin(sway * 3 + k) * 0.05; const L = h * (0.45 + 0.12 * Math.sin(k * 2.3));
      const ex = topX + Math.cos(an) * L * 1.15, ey = topY + Math.sin(an) * L * 0.5 + L * 0.35;
      ctx.lineWidth = h * 0.022; ctx.beginPath(); ctx.moveTo(topX, topY); ctx.quadraticCurveTo(topX + Math.cos(an) * L * 0.6, topY + Math.sin(an) * L * 0.6 - L * 0.1, ex, ey); ctx.stroke();
      ctx.lineWidth = h * 0.05; ctx.globalAlpha = 0.9; ctx.beginPath(); ctx.moveTo(topX + Math.cos(an) * L * 0.2, topY + Math.sin(an) * L * 0.15); ctx.quadraticCurveTo(topX + Math.cos(an) * L * 0.6, topY + Math.sin(an) * L * 0.6 - L * 0.05, ex, ey); ctx.stroke(); ctx.globalAlpha = 1; }
    ctx.restore();
  };
  D.rock = (ctx, x, y, w, h, fill = "#07070a", seed = 3) => { const r = C.rng(seed); ctx.save(); ctx.fillStyle = fill; ctx.beginPath(); ctx.moveTo(x - w / 2, y);
    const n = 9; for (let i = 0; i <= n; i++) { const q = i / n, px = x - w / 2 + w * q, py = y - h * Math.pow(Math.sin(Math.PI * q), 0.6) * (0.8 + 0.25 * r()); ctx.lineTo(px, py); }
    ctx.lineTo(x + w / 2, y); ctx.closePath(); ctx.fill(); ctx.restore(); };
  D.fire = (ctx, x, y, t, a, s = 1) => { if (a <= 0.01) return;
    C.glow(ctx, x, y - 20 * s, 380 * s, [255, 140, 60], 0.35 * a); C.glow(ctx, x, y - 14 * s, 120 * s, [255, 190, 110], 0.6 * a);
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let k = 0; k < 5; k++) { const ph = t * (5 + k) + k * 1.3, hh = (34 + 16 * Math.sin(ph)) * s, ww = (10 + 3 * k) * s;
      ctx.fillStyle = C.rgba(k < 2 ? [255, 230, 170] : [255, 140, 60], 0.5 * a);
      ctx.beginPath(); ctx.moveTo(x - ww + (k - 2) * 4 * s, y); ctx.quadraticCurveTo(x + Math.sin(ph) * 6 * s + (k - 2) * 3 * s, y - hh * 1.3, x + ww * 0.3 + (k - 2) * 4 * s, y - hh * 1.6); ctx.quadraticCurveTo(x + ww, y - hh * 0.5, x + ww + (k - 2) * 4 * s, y); ctx.fill(); }
    ctx.restore(); };
  // footprints along a ridge function, from x0 back to x1
  D.prints = (ctx, yAt, x0, x1, a, gap = 26, col = [0, 0, 0]) => { if (a <= 0.01) return; const dir = x1 < x0 ? -1 : 1; let k = 0;
    ctx.save(); for (let x = x0; dir < 0 ? x > x1 : x < x1; x += gap * dir, k++) { const f = 1 - Math.abs(x - x0) / Math.abs(x1 - x0 || 1);
      ctx.fillStyle = C.rgba(col, a * 0.55 * f); ctx.beginPath(); ctx.ellipse(x, yAt(x) + 4 + (k % 2) * 3, 6, 2.2, 0, 0, 6.283); ctx.fill(); } ctx.restore(); };
  D.moon = (ctx, x, y, r, a) => { if (a <= 0.01) return; C.glow(ctx, x, y, r * 8, [170, 190, 230], 0.25 * a); ctx.save(); ctx.fillStyle = C.rgba([235, 238, 245], 0.95 * a); ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); ctx.restore(); };
  D.heat = (ctx, y0, y1, t, a, col = [255, 230, 200]) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < 14; i++) { const y = C.lerp(y0, y1, i / 13); ctx.strokeStyle = C.rgba(col, a * 0.06); ctx.lineWidth = 3; ctx.beginPath();
      for (let x = 0; x <= W; x += 30) { const yy = y + Math.sin(x * 0.02 + t * 4 + i * 1.7) * 2.5; if (x === 0) ctx.moveTo(x, yy); else ctx.lineTo(x, yy); } ctx.stroke(); }
    ctx.restore(); };
  window.DES = D;
})();

/* Sea helpers (L02 "Lo que el mar te enseña"), horizontal 1920x1080 */
(function () {
  const C = window.CINE, W = C.W, H = C.H, M = {};
  M.bump = (T, a, b, r = 0.6) => C.ease(C.prog(T, a, a + r)) * (1 - C.ease(C.prog(T, b - r, b)));
  // sea surface height: o {base, amps, freqs, speeds, phases}
  M.surf = (x, t, o) => { let y = o.base; const A = o.amps, F = o.freqs, S = o.speeds || [], P = o.phases || []; for (let k = 0; k < A.length; k++) y += A[k] * Math.sin(x * F[k] + t * (S[k] ?? 1) + (P[k] ?? k * 1.7)); return y; };
  // water body under the curve yAt(x)
  M.water = (ctx, yAt, o) => { const step = o.step || 10, bot = o.bottom ?? H + 10; let minY = 1e9; for (let x = -20; x <= W + 20; x += step) minY = Math.min(minY, yAt(x));
    ctx.save(); ctx.globalAlpha = o.alpha ?? 1; ctx.beginPath(); ctx.moveTo(-20, bot); for (let x = -20; x <= W + 20; x += step) ctx.lineTo(x, yAt(x)); ctx.lineTo(W + 20, bot); ctx.closePath();
    const g = ctx.createLinearGradient(0, minY, 0, Math.min(H + 200, minY + (o.depth || 400))); g.addColorStop(0, C.rgba(o.top, 1)); g.addColorStop(1, C.rgba(o.bot, 1)); ctx.fillStyle = g; ctx.fill(); ctx.globalAlpha = 1;
    if ((o.rimA || 0) > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.lineWidth = o.rimW || 2.2; ctx.shadowColor = C.rgba(o.rim, o.rimA); ctx.shadowBlur = 10; ctx.strokeStyle = C.rgba(o.rim, o.rimA);
      ctx.beginPath(); for (let x = -20; x <= W + 20; x += step) { const y = yAt(x); if (x === -20) ctx.moveTo(x, y); else ctx.lineTo(x, y); } ctx.stroke(); }
    ctx.restore(); };
  // shimmering horizontal glints on a sea plane between hz and y1 (cx/spread: a light path)
  M.glints = (ctx, t, hz, y1, col, a, seed = 3, n = 140, cx = null, spread = 0) => { if (a <= 0.01) return; const r = C.rng(seed); ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) { const q = r(), y = hz + Math.pow(q, 1.6) * (y1 - hz), z = (y - hz) / (y1 - hz); let x = r() * W; const rr = r(); if (cx != null) x = cx + (rr - 0.5) * spread * (0.25 + z);
      const w = (8 + r() * 40) * (0.3 + z * 1.6), tw = Math.max(0, Math.sin(t * (1 + r() * 2) + r() * 6.28)); x += Math.sin(t * 0.5 + i) * 10 * z;
      ctx.fillStyle = C.rgba(col, a * tw * (0.4 + 0.6 * z)); ctx.fillRect(x - w / 2, y, w, 1 + 2 * z); } ctx.restore(); };
  // rowboat hull, side view, waterline at (x,y), length L
  M.boat = (ctx, x, y, L, rot, fill, rim, rimA) => { ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0); const h = L * 0.16;
    const path = () => { ctx.beginPath(); ctx.moveTo(-L * 0.54, -h); ctx.lineTo(L * 0.56, -h * 1.2); ctx.quadraticCurveTo(L * 0.42, h * 0.8, L * 0.2, h * 0.8); ctx.lineTo(-L * 0.3, h * 0.8); ctx.quadraticCurveTo(-L * 0.48, h * 0.55, -L * 0.54, -h); ctx.closePath(); };
    if (rim) { ctx.save(); ctx.shadowColor = C.rgba(rim, rimA ?? 0.6); ctx.shadowBlur = 16; ctx.fillStyle = C.rgba(rim, rimA ?? 0.6); path(); ctx.fill(); ctx.restore(); }
    ctx.fillStyle = fill; ctx.save(); ctx.scale(0.985, 0.95); path(); ctx.fill(); ctx.restore(); ctx.restore(); };
  // sailboat: hull + mast + sails (sail 0..1)
  M.sailboat = (ctx, x, y, L, rot, sail, fill, rim, rimA, t = 0, canvas = null) => { M.boat(ctx, x, y, L, rot, fill, rim, rimA); ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0);
    const mh = L * 1.05, h = L * 0.16; ctx.strokeStyle = fill; ctx.lineWidth = Math.max(3, L * 0.018); if (rim) { ctx.shadowColor = C.rgba(rim, (rimA ?? 0.6) * 0.8); ctx.shadowBlur = 12; }
    ctx.beginPath(); ctx.moveTo(-L * 0.02, -h); ctx.lineTo(-L * 0.02, -h - mh); ctx.stroke();
    if (sail > 0.01) { const top = -h - mh * 0.97, bot = -h - L * 0.08, sh = (bot - top) * sail, bil = Math.sin(t * 1.3) * L * 0.02;
      ctx.fillStyle = canvas ? C.rgba(canvas, 0.92) : fill; if (canvas) { ctx.shadowColor = C.rgba(canvas, 0.5); ctx.shadowBlur = 18; } ctx.beginPath(); ctx.moveTo(L * 0.0, bot - sh); ctx.quadraticCurveTo(L * 0.3 + bil, bot - sh * 0.45, L * 0.44, bot); ctx.lineTo(L * 0.0, bot); ctx.closePath(); ctx.fill();
      ctx.beginPath(); ctx.moveTo(-L * 0.04, bot - sh * 0.9); ctx.quadraticCurveTo(-L * 0.24 - bil * 0.5, bot - sh * 0.4, -L * 0.32, bot); ctx.lineTo(-L * 0.04, bot); ctx.closePath(); ctx.fill(); }
    ctx.restore(); };
  M.rain = (ctx, t, a, o = {}) => { if (a <= 0.01) return; const r = C.rng(o.seed || 9), n = o.n || 260, col = o.col || [180, 195, 220], ang = o.ang ?? 0.25, sp = o.speed || 1400, WW = W + 400;
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round";
    for (let i = 0; i < n; i++) { const z = 0.3 + r() * 0.7, bx = r() * WW, by = r(); const y = ((by * (H + 200) + t * sp * z) % (H + 200)) - 100; const x = (((bx - (y + t * sp * z) * ang) % WW) + WW) % WW - 200; const L = 20 + 50 * z;
      ctx.strokeStyle = C.rgba(col, a * z * 0.35); ctx.lineWidth = 0.6 + 1.2 * z; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + L * ang, y - L); ctx.stroke(); } ctx.restore(); };
  // lightning intensity at T for strike times
  M.flash = (T, times) => { let f = 0; for (const s of times) { const d = T - s; if (d >= 0 && d < 1.2) f = Math.max(f, Math.exp(-d * 5) * (0.6 + 0.4 * Math.abs(Math.sin(d * 40)))); } return f; };
  M.bolt = (ctx, x, y0, y1, seed, a) => { if (a <= 0.02) return; const r = C.rng(seed); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([220, 230, 255], a); ctx.shadowColor = C.rgba([200, 215, 255], a); ctx.shadowBlur = 24; ctx.lineWidth = 3;
    ctx.beginPath(); let px = x, py = y0; ctx.moveTo(px, py); while (py < y1) { py += 20 + r() * 40; px += (r() - 0.5) * 70; ctx.lineTo(px, py); } ctx.stroke(); ctx.restore(); };
  M.bubbles = (ctx, t, x, y, a, o = {}) => { if (a <= 0.01) return; const r = C.rng(o.seed || 21), n = o.n || 14, rise = o.rise || 260, sp = o.speed || 60;
    ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineWidth = 1.5;
    for (let i = 0; i < n; i++) { const ph = ((t * sp / rise) * (0.6 + r() * 0.8) + r()) % 1, s = 2 + r() * 6 * (o.size || 1); const bx = x + (r() - 0.5) * (o.spread || 30) + Math.sin(t * 2 + i) * 8 * ph, by = y - ph * rise;
      ctx.strokeStyle = C.rgba(o.col || [190, 225, 255], a * (1 - ph) * 0.7); ctx.beginPath(); ctx.arc(bx, by, s, 0, 6.283); ctx.stroke(); } ctx.restore(); };
  // underwater light shafts from the surface line y0
  M.shafts = (ctx, t, a, y0, col = [150, 210, 255], n = 9) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) { const x = 140 + i * 210 + Math.sin(t * 0.2 + i * 1.9) * 60, w = 40 + 30 * Math.sin(i * 2.3), al = a * (0.5 + 0.5 * Math.sin(t * 0.5 + i * 1.3)), L = 900, sk = 0.25;
      const g = ctx.createLinearGradient(0, y0, 0, y0 + L); g.addColorStop(0, C.rgba(col, 0.16 * al)); g.addColorStop(1, C.rgba(col, 0)); ctx.fillStyle = g;
      ctx.beginPath(); ctx.moveTo(x - w, y0); ctx.lineTo(x + w, y0); ctx.lineTo(x + w * 2.4 + L * sk, y0 + L); ctx.lineTo(x - w * 2.4 + L * sk, y0 + L); ctx.closePath(); ctx.fill(); } ctx.restore(); };
  // top-down swimmer: (x,y) center, ang = heading (radians, 0 = right), s scale, ph stroke phase
  M.swimTop = (ctx, x, y, s, ang, ph, fill, rim, rimA = 0.6, still = false) => { ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s);
    const a1 = still ? -1 : Math.sin(ph), a2 = still ? -1 : Math.sin(ph + Math.PI);
    const arm = (side, a) => { const sx = 22, sy = 12 * side; const ex = sx + 40 * a, ey = sy + side * (10 + 10 * (1 - Math.abs(a))); ctx.moveTo(sx, sy); ctx.lineTo(ex, ey); };
    const body = () => { ctx.beginPath(); ctx.ellipse(0, 0, 30, 15, 0, 0, 6.283); ctx.moveTo(52, 0); ctx.arc(41, 0, 11, 0, 6.283); };
    const limbs = () => { ctx.beginPath(); arm(-1, a1); arm(1, a2); const k = still ? 0 : Math.sin(ph * 2) * 4; ctx.moveTo(-24, -7); ctx.lineTo(-62, -9 + k); ctx.moveTo(-24, 7); ctx.lineTo(-62, 9 - k); };
    ctx.lineCap = "round";
    if (rim) { ctx.save(); ctx.shadowColor = C.rgba(rim, rimA); ctx.shadowBlur = 16; ctx.fillStyle = C.rgba(rim, rimA); ctx.strokeStyle = C.rgba(rim, rimA); body(); ctx.fill(); ctx.lineWidth = 12; limbs(); ctx.stroke(); ctx.restore(); }
    ctx.fillStyle = fill; ctx.strokeStyle = fill; ctx.save(); ctx.scale(0.95, 0.9); body(); ctx.fill(); ctx.lineWidth = 8.5; limbs(); ctx.stroke(); ctx.restore(); ctx.restore(); };
  M.ripple = (ctx, t, x, y, a, col = [200, 230, 255], s = 1) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineWidth = 2;
    for (let k = 0; k < 3; k++) { const ph = (t * 0.7 + k / 3) % 1; ctx.strokeStyle = C.rgba(col, a * (1 - ph) * 0.5); ctx.beginPath(); ctx.ellipse(x, y, (40 + ph * 90) * s, (40 + ph * 90) * s * 0.8, 0, 0, 6.283); ctx.stroke(); } ctx.restore(); };
  M.gull = (ctx, x, y, s, ph, fill = "#1a1210") => { const f = Math.sin(ph) * 0.6; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.strokeStyle = fill; ctx.lineWidth = 2.6; ctx.lineCap = "round";
    ctx.beginPath(); ctx.moveTo(-22, -10 * f - 4); ctx.quadraticCurveTo(-10, -14 * f - 8, 0, 0); ctx.quadraticCurveTo(10, -14 * f - 8, 22, -10 * f - 4); ctx.stroke(); ctx.restore(); };
  window.MAR = M;
})();

/* Forest helpers (L03 "Lo que el bosque te enseña"), horizontal 1920x1080 */
(function () {
  const C = window.CINE, W = C.W, H = C.H, B = {};
  // centre line of a bent trunk: s in 0..1 -> [x, y, ang]. bend = lean of the top in radians (+ = right)
  B.spine = (x, y, h, bend, s) => { const n = 12; let px = x, py = y; const k = Math.min(1, s) * n;
    for (let i = 0; i < k; i++) { const q = (i + 0.5) / n, a = bend * Math.pow(q, 1.6), d = h / n * Math.min(1, k - i); px += Math.sin(a) * d; py -= Math.cos(a) * d; }
    return [px, py, bend * Math.pow(Math.min(1, s), 1.6)]; };
  const withRim = (ctx, rim, rimA, fill, draw) => { if (rim && rimA > 0.01) { ctx.save(); ctx.shadowColor = C.rgba(rim, rimA); ctx.shadowBlur = 16; ctx.fillStyle = C.rgba(rim, rimA); ctx.strokeStyle = C.rgba(rim, rimA); draw(true); ctx.restore(); }
    ctx.save(); ctx.fillStyle = fill; ctx.strokeStyle = fill; draw(false); ctx.restore(); };
  // tapered trunk polygon from s0 to s1
  B.trunk = (ctx, x, y, h, w, bend, fill, rim, rimA, s0 = 0, s1 = 1) => { const n = 16, L = [], R = [];
    for (let i = 0; i <= n; i++) { const s = C.lerp(s0, s1, i / n), [px, py, a] = B.spine(x, y, h, bend, s), ww = w * (1 - 0.72 * s) * (s < 0.06 ? 1 + (0.06 - s) * 6 : 1) / 2;
      L.push([px - Math.cos(a) * ww, py - Math.sin(a) * ww]); R.push([px + Math.cos(a) * ww, py + Math.sin(a) * ww]); }
    withRim(ctx, rim, rimA, fill, (isRim) => { ctx.beginPath(); ctx.moveTo(L[0][0], L[0][1]); for (const p of L) ctx.lineTo(p[0], p[1]); for (let i = R.length - 1; i >= 0; i--) ctx.lineTo(R[i][0], R[i][1]); ctx.closePath(); ctx.fill(); }); };
  // leafy crown: blob cluster around (x,y), radius r
  B.crown = (ctx, x, y, r, seed, fill, rim, rimA, sway = 0, col = null, colA = 0) => { const rr = C.rng(seed), bl = [];
    for (let i = 0; i < 26; i++) { const an = rr() * 6.283, d = Math.sqrt(rr()) * r * 0.85; bl.push([x + Math.cos(an) * d * 1.15 + sway * (0.4 + rr() * 0.6) * r * 0.25, y + Math.sin(an) * d * 0.72 - (rr() - 0.3) * r * 0.1, r * (0.16 + rr() * 0.24)]); }
    withRim(ctx, rim, rimA, fill, () => { ctx.beginPath(); for (const [bx, by, br] of bl) { ctx.moveTo(bx + br, by); ctx.arc(bx, by, br, 0, 6.283); } ctx.fill(); });
    if (col && colA > 0.01) { ctx.save(); ctx.globalAlpha = colA; ctx.fillStyle = C.rgba(col, 1); ctx.beginPath(); for (const [bx, by, br] of bl) { ctx.moveTo(bx + br * 0.8, by); ctx.arc(bx, by, br * 0.8, 0, 6.283); } ctx.fill(); ctx.restore(); } };
  // broad-leaf tree. o: bend, w, fill, rim, rimA, seed, crown (radius factor), col/colA (leaf colour), sway, s1 (cut height for broken trunk)
  B.tree = (ctx, x, y, h, o = {}) => { const bend = o.bend || 0, w = o.w || h * 0.08, fill = o.fill || "#050605";
    B.trunk(ctx, x, y, h, w, bend, fill, o.rim, o.rimA || 0, 0, o.s1 ?? 1);
    if ((o.s1 ?? 1) < 1) return;
    const [bx1, by1] = B.spine(x, y, h, bend, 0.62), [bx2, by2] = B.spine(x, y, h, bend, 0.8);
    ctx.save(); ctx.strokeStyle = fill; ctx.lineCap = "round"; ctx.lineWidth = w * 0.3;
    ctx.beginPath(); ctx.moveTo(bx1, by1); ctx.quadraticCurveTo(bx1 - h * 0.12, by1 - h * 0.08, bx1 - h * 0.2 + bend * h * 0.15, by1 - h * 0.2); ctx.moveTo(bx2, by2); ctx.quadraticCurveTo(bx2 + h * 0.1, by2 - h * 0.05, bx2 + h * 0.18 + bend * h * 0.15, by2 - h * 0.16); ctx.stroke(); ctx.restore();
    const [tx, ty] = B.spine(x, y, h, bend, 1); const cr = h * (o.crown || 0.34);
    B.crown(ctx, tx, ty + cr * 0.15, cr, o.seed || 3, fill, o.rim, o.rimA || 0, (o.sway || 0) + bend * 2, o.col, o.colA || 0); };
  // conifer. o: bend, w, fill, rim, rimA, tiers, burnt (0..1 strips the needles)
  B.pine = (ctx, x, y, h, o = {}) => { const bend = o.bend || 0, w = o.w || h * 0.05, fill = o.fill || "#050605", tiers = o.tiers || 7, burnt = o.burnt || 0;
    B.trunk(ctx, x, y, h, w, bend, fill, o.rim, o.rimA || 0);
    if (burnt > 0.98) { ctx.save(); ctx.strokeStyle = fill; ctx.lineWidth = Math.max(2, w * 0.18); ctx.lineCap = "round"; ctx.beginPath();
      for (let k = 2; k < tiers; k++) { const s = 0.3 + 0.7 * k / tiers, [px, py] = B.spine(x, y, h, bend, s), L = h * 0.16 * (1 - s * 0.6); ctx.moveTo(px, py); ctx.lineTo(px - L, py + L * 0.3); ctx.moveTo(px, py - 4); ctx.lineTo(px + L * 0.9, py + L * 0.25); } ctx.stroke(); ctx.restore(); return; }
    withRim(ctx, o.rim, o.rimA || 0, fill, () => { ctx.beginPath();
      for (let k = 0; k < tiers; k++) { const s = 0.28 + 0.72 * k / tiers, [px, py, a] = B.spine(x, y, h, bend, s), L = h * 0.24 * (1 - (k / tiers) * 0.8) * (1 - burnt * 0.7), th = h * 0.16;
        const sw = (o.sway || 0) * h * 0.04 * (k / tiers);
        ctx.moveTo(px + Math.sin(a) * th + sw, py - th); ctx.lineTo(px - L + sw * 0.5, py + th * 0.25); ctx.lineTo(px + L + sw * 0.5, py + th * 0.25); ctx.closePath(); }
      const [tx, ty] = B.spine(x, y, h, bend, 1); ctx.moveTo(tx, ty - h * 0.04); ctx.lineTo(tx - h * 0.04, ty + h * 0.08); ctx.lineTo(tx + h * 0.04, ty + h * 0.08); ctx.closePath(); ctx.fill(); }); };
  // a row of trees. o: seed, n, y (ground), h0, h1, fill, rim, rimA, off (parallax), x0, x1, kind ("pine"|"tree"|"mix"), burnt, sway, gap (skip x range [a,b])
  B.row = (ctx, T, o) => { const r = C.rng(o.seed || 1), n = o.n || 12, span = (o.x1 ?? W + 200) - (o.x0 ?? -200);
    for (let i = 0; i < n; i++) { const bx = (o.x0 ?? -200) + ((i + 0.3 + r() * 0.4) / n) * span, h = C.lerp(o.h0, o.h1, r()), kind = o.kind === "mix" ? (r() < 0.5 ? "pine" : "tree") : (o.kind || "pine"), sd = Math.floor(r() * 1000), ph = r() * 6.283;
      let x = bx + (o.off || 0); if (o.wrap) x = ((x % (span)) + span) % span + (o.x0 ?? -200);
      if (o.gap && x > o.gap[0] && x < o.gap[1]) continue;
      const sway = (o.sway || 0) * Math.sin(T * 0.8 + ph), bend = (o.bend || 0) + sway * 0.02;
      if (kind === "pine") B.pine(ctx, x, o.y, h, { fill: o.fill, rim: o.rim, rimA: o.rimA, bend: bend, burnt: o.burnt, sway: sway, w: h * (o.wf || 0.045) });
      else B.tree(ctx, x, o.y, h, { fill: o.fill, rim: o.rim, rimA: o.rimA, bend: bend, seed: sd, sway: sway, w: h * (o.wf || 0.07), col: o.col, colA: o.colA }); } };
  // forest floor band
  B.ground = (ctx, y, top, bot, wob = 8, seed = 1) => { const g = ctx.createLinearGradient(0, y - wob, 0, H); g.addColorStop(0, C.rgba(top, 1)); g.addColorStop(1, C.rgba(bot, 1)); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-20, H + 20);
    for (let x = -20; x <= W + 20; x += 20) ctx.lineTo(x, y + wob * Math.sin(x * 0.004 + seed) + wob * 0.5 * Math.sin(x * 0.013 + seed * 2)); ctx.lineTo(W + 20, H + 20); ctx.closePath(); ctx.fill(); };
  B.fireflies = (ctx, T, a, o = {}) => { if (a <= 0.01) return; const r = C.rng(o.seed || 7), n = o.n || 30, bx = o.box || [0, 300, W, 600], col = o.col || [220, 255, 150];
    for (let i = 0; i < n; i++) { const x = bx[0] + r() * bx[2] + Math.sin(T * (0.3 + r() * 0.4) + r() * 6) * 60, y = bx[1] + r() * bx[3] + Math.sin(T * (0.4 + r() * 0.3) + r() * 6) * 40, tw = Math.max(0, Math.sin(T * (0.8 + r() * 1.5) + r() * 6.28));
      C.glow(ctx, x, y, 22 * (o.size || 1), col, 0.6 * a * tw); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([250, 255, 220], a * tw); ctx.beginPath(); ctx.arc(x, y, 2.2 * (o.size || 1), 0, 6.283); ctx.fill(); ctx.restore(); } };
  // falling ash / embers rising
  B.ash = (ctx, T, a, o = {}) => { if (a <= 0.01) return; const r = C.rng(o.seed || 13), n = o.n || 120, col = o.col || [190, 180, 175], up = o.up ? -1 : 1, sp = o.speed || 40;
    ctx.save(); if (o.glow) ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) { const z = 0.3 + r() * 0.7, x0 = r() * W, y0 = r() * (H + 100); const y = (((y0 + up * T * sp * z) % (H + 100)) + H + 100) % (H + 100) - 50, x = x0 + Math.sin(T * 0.7 * z + i) * 30 + (o.wind || 0) * T * z;
      const xx = ((x % W) + W) % W; ctx.fillStyle = C.rgba(col, a * z * (0.4 + 0.6 * Math.abs(Math.sin(T * 2 + i)))); ctx.beginPath(); ctx.arc(xx, y, (o.size || 1.6) * z + 0.4, 0, 6.283); ctx.fill(); } ctx.restore(); };
  // flames along a trunk / ground at (x,y), height h
  B.flame = (ctx, x, y, h, T, a, seed = 1) => { if (a <= 0.01) return; const r = C.rng(seed); C.glow(ctx, x, y - h * 0.4, h * 1.6, [255, 120, 40], 0.35 * a);
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let k = 0; k < 7; k++) { const ph = T * (4 + r() * 3) + r() * 6, hh = h * (0.5 + 0.5 * r()) * (0.8 + 0.2 * Math.sin(ph)), ww = h * (0.08 + 0.08 * r()), ox = (r() - 0.5) * h * 0.5;
      ctx.fillStyle = C.rgba(k % 3 === 0 ? [255, 230, 160] : [255, 130, 40], 0.45 * a); ctx.beginPath(); ctx.moveTo(x + ox - ww, y);
      ctx.quadraticCurveTo(x + ox - ww * 0.6 + Math.sin(ph) * ww, y - hh * 0.6, x + ox + Math.sin(ph * 1.3) * ww, y - hh); ctx.quadraticCurveTo(x + ox + ww * 0.8, y - hh * 0.5, x + ox + ww, y); ctx.closePath(); ctx.fill(); } ctx.restore(); };
  // pine cone (serotinous): closed -> open (0..1), seeds fly out with fly (0..1)
  B.cone = (ctx, x, y, s, open, fill, rim, rimA) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    const rows = 9, Hc = 110;
    if (open > 0.05) C.glow(ctx, 0, -Hc * 0.5, 90, [255, 200, 120], 0.6 * open);
    if (rim && rimA > 0.01) { ctx.save(); ctx.shadowColor = C.rgba(rim, rimA); ctx.shadowBlur = 18; ctx.fillStyle = C.rgba(rim, rimA * 0.6); ctx.beginPath(); ctx.ellipse(0, -Hc * 0.5, 30 + 22 * open, Hc * 0.55, 0, 0, 6.283); ctx.fill(); ctx.restore(); }
    ctx.fillStyle = fill; ctx.beginPath(); ctx.ellipse(0, -Hc * 0.5, 9, Hc * 0.5, 0, 0, 6.283); ctx.fill();
    for (let row = 0; row < rows; row++) { const q = row / (rows - 1), yy = -6 - q * (Hc - 14), L = (14 + 22 * Math.sin(Math.PI * (0.15 + 0.85 * q))) * (1 + 0.25 * open);
      for (const side of [-1, 1, 0]) { const ang = side === 0 ? 0 : side * C.lerp(0.55, 1.45, open) * (1 - 0.25 * q), lift = side === 0 ? -(L * 0.5 + 6 * open) : 0;
        ctx.save(); ctx.translate(side * 4, yy + lift * 0.3); ctx.rotate(ang);
        ctx.beginPath(); ctx.moveTo(-L * 0.36, 0); ctx.quadraticCurveTo(-L * 0.42, -L * 0.7, 0, -L); ctx.quadraticCurveTo(L * 0.42, -L * 0.7, L * 0.36, 0); ctx.closePath();
        ctx.fillStyle = side === 0 ? C.mixc ? C.rgba(C.mixc([42, 28, 18], [70, 46, 28], 0.5), 1) : fill : fill; ctx.fill();
        ctx.strokeStyle = C.rgba([150, 100, 60], 0.55 + 0.3 * open); ctx.lineWidth = 1.6; ctx.stroke(); ctx.restore(); } }
    ctx.restore(); };
  // sprout: stem + two leaves, g = growth 0..1
  B.sprout = (ctx, x, y, h, g, col = [120, 220, 110], a = 1, seed = 1) => { if (g <= 0.01) return; const r = C.rng(seed), hh = h * C.eout(g), bend = (r() - 0.5) * 0.3;
    ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = C.rgba(C.mixc(col, [20, 40, 20], 0.3), 1); ctx.lineWidth = Math.max(1.5, h * 0.05); ctx.lineCap = "round"; ctx.shadowColor = C.rgba(col, 0.8); ctx.shadowBlur = 12;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + bend * hh, y - hh * 0.5, x + bend * hh * 0.6, y - hh); ctx.stroke();
    const lg = C.clamp((g - 0.35) / 0.65), tx = x + bend * hh * 0.6, ty = y - hh; ctx.fillStyle = C.rgba(col, 1);
    for (const sd of [-1, 1]) { ctx.save(); ctx.translate(tx, ty); ctx.rotate(-sd * (0.55 - 0.15 * lg)); ctx.beginPath(); ctx.ellipse(sd * h * 0.2 * lg, 0, h * 0.22 * lg + 0.1, h * 0.08 * lg + 0.1, 0, 0, 6.283); ctx.fill(); ctx.restore(); }
    ctx.restore(); };
  B.fern = (ctx, x, y, h, g, col = [80, 170, 90], a = 1, flip = 1) => { if (g <= 0.01) return; ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = C.rgba(col, 1); ctx.lineCap = "round"; ctx.shadowColor = C.rgba(col, 0.6); ctx.shadowBlur = 10;
    const hh = h * C.eout(g); for (let f = -2; f <= 2; f++) { const an = f * 0.35 * flip, ex = x + Math.sin(an) * hh, ey = y - Math.cos(an) * hh; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + Math.sin(an) * hh * 0.3, y - hh * 0.7, ex, ey); ctx.stroke();
      ctx.lineWidth = 1.4; for (let k = 1; k < 8; k++) { const q = k / 8, px = C.lerp(x, ex, q), py = C.lerp(y, ey, q) - Math.sin(q * 3) * 4, L = hh * 0.14 * (1 - q * 0.7); ctx.beginPath(); ctx.moveTo(px - L, py + L * 0.3); ctx.lineTo(px, py); ctx.lineTo(px + L, py + L * 0.3); ctx.stroke(); } } ctx.restore(); };
  B.mushroom = (ctx, x, y, s, g, col = [240, 200, 150], a = 1) => { if (g <= 0.01) return; const k = C.eout(g) * s; ctx.save(); ctx.globalAlpha = a; ctx.shadowColor = C.rgba(col, 0.8); ctx.shadowBlur = 14;
    ctx.fillStyle = C.rgba(C.mixc(col, [255, 255, 255], 0.3), 1); ctx.fillRect(x - 3 * k, y - 16 * k, 6 * k, 16 * k); ctx.fillStyle = C.rgba(col, 1); ctx.beginPath(); ctx.ellipse(x, y - 16 * k, 14 * k, 9 * k, 0, Math.PI, 0); ctx.fill(); ctx.restore(); };
  // roots growing down from (x,y). g 0..1 growth. returns tip points
  B.roots = (ctx, x, y, depth, g, seed, col, a, w = 6) => { const r = C.rng(seed), tips = []; if (g <= 0.01) return tips;
    ctx.save(); ctx.strokeStyle = C.rgba(col, a); ctx.lineCap = "round"; ctx.shadowColor = C.rgba(col, a * 0.8); ctx.shadowBlur = 8;
    const branch = (px, py, ang, len, ww, lvl) => { const L = len * C.clamp(g * 3 - lvl); if (L < 1) return; const ex = px + Math.sin(ang) * L, ey = py + Math.cos(ang) * L * 0.8;
      ctx.lineWidth = ww; ctx.beginPath(); ctx.moveTo(px, py); ctx.quadraticCurveTo((px + ex) / 2 + (r() - 0.5) * L * 0.3, (py + ey) / 2, ex, ey); ctx.stroke();
      if (lvl < 2) { branch(ex, ey, ang - 0.4 - r() * 0.3, len * 0.65, ww * 0.6, lvl + 1); branch(ex, ey, ang + 0.4 + r() * 0.3, len * 0.65, ww * 0.6, lvl + 1); } else tips.push([ex, ey]); };
    for (const an of [-1.1, -0.45, 0.15, 0.7, 1.2]) branch(x + an * 10, y, an + (r() - 0.5) * 0.2, depth * (0.45 + r() * 0.2), w, 0);
    ctx.restore(); return tips; };
  // tree-ring disk (top view of a cut trunk). widths: list of ring widths (inner -> outer). n = how many rings drawn (float)
  B.disk = (ctx, x, y, widths, n, o = {}) => { const R = widths.reduce((s, v) => s + v, 0) + 14;
    ctx.save(); ctx.fillStyle = "#1a0f08"; ctx.shadowColor = C.rgba([0, 0, 0], 0.8); ctx.shadowBlur = 30; ctx.beginPath(); ctx.arc(x, y, R * (o.bark ?? 1), 0, 6.283); ctx.fill(); ctx.restore();
    let rad = 0; const thin = o.thin || 7;
    for (let i = 0; i < widths.length; i++) { const k = C.clamp(n - i); if (k <= 0) break; const wv = widths[i], r0 = rad, r1 = rad + wv * C.eout(k); rad += wv;
      const isThin = wv < thin, base = isThin ? [70, 38, 20] : C.mixc(C.mixc([212, 160, 104], [186, 132, 82], (i % 2) * 0.5), [80, 56, 40], 0.5 * (o.glow || 0));
      ctx.save(); ctx.strokeStyle = C.rgba(base, 1); ctx.lineWidth = r1 - r0 + 0.6; ctx.beginPath(); ctx.arc(x, y, (r0 + r1) / 2, 0, Math.PI * 2); ctx.stroke();
      ctx.strokeStyle = "rgba(70,38,18,0.85)"; ctx.lineWidth = isThin ? 3 : 1.4; ctx.beginPath(); ctx.arc(x, y, r1, 0, 6.283); ctx.stroke(); ctx.restore();
      if (isThin && (o.glow || 0) > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 200, 120], o.glow); ctx.shadowColor = C.rgba([255, 160, 60], o.glow); ctx.shadowBlur = 22; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x, y, (r0 + r1) / 2, 0, 6.283); ctx.stroke(); ctx.restore(); } }
    // cracks and bark rim
    ctx.save(); ctx.strokeStyle = "rgba(40,20,10,0.7)"; ctx.lineWidth = 2; const rr = C.rng(o.seed || 4); for (let k = 0; k < 5; k++) { const an = rr() * 6.283, L = R * (0.3 + rr() * 0.4); ctx.beginPath(); ctx.moveTo(x + Math.cos(an) * (R - 10), y + Math.sin(an) * (R - 10)); ctx.lineTo(x + Math.cos(an + 0.05) * (R - L), y + Math.sin(an + 0.05) * (R - L)); ctx.stroke(); }
    ctx.lineWidth = 10; ctx.strokeStyle = "#0d0805"; ctx.beginPath(); ctx.arc(x, y, R, 0, 6.283); ctx.stroke(); ctx.restore(); return R; };
  // moonlight / sunlight shafts slanting down through trees
  B.beams = (ctx, T, a, o = {}) => { if (a <= 0.01) return; const n = o.n || 7, col = o.col || [200, 215, 255], x0 = o.x0 ?? 300, dx = o.dx ?? 220, sk = o.skew ?? 0.35, y0 = o.y0 ?? 0, L = o.len || 1100;
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) { const x = x0 + i * dx + Math.sin(i * 2.7) * 60, w = 30 + 26 * Math.abs(Math.sin(i * 1.9)), al = a * (0.55 + 0.45 * Math.sin(T * 0.4 + i * 1.7));
      const g = ctx.createLinearGradient(0, y0, 0, y0 + L); g.addColorStop(0, C.rgba(col, 0.2 * al)); g.addColorStop(1, C.rgba(col, 0)); ctx.fillStyle = g;
      ctx.beginPath(); ctx.moveTo(x - w, y0); ctx.lineTo(x + w, y0); ctx.lineTo(x + w * 2.2 + L * sk, y0 + L); ctx.lineTo(x - w * 2.2 + L * sk, y0 + L); ctx.closePath(); ctx.fill(); } ctx.restore(); };
  B.lantern = (ctx, x, y, a, T) => { if (a <= 0.01) return; const fl = 0.85 + 0.15 * Math.sin(T * 9) * Math.sin(T * 5.3); C.glow(ctx, x, y, 320, [255, 170, 90], 0.35 * a * fl); C.glow(ctx, x, y, 70, [255, 210, 140], 0.8 * a * fl);
    ctx.save(); ctx.fillStyle = C.rgba([255, 236, 190], a); ctx.beginPath(); ctx.arc(x, y, 6, 0, 6.283); ctx.fill(); ctx.restore(); };
  window.BOS = B;
})();

/* Night-sky helpers (L04 · Lo que las estrellas te enseñan). Deterministic: only C.rng. */
(function () {
  const C = window.CINE, W = C.W, H = C.H, E = {};
  // milky way band from (x0,y0) to (x1,y1)
  E.milky = (ctx, T, a, o = {}) => { if (a <= 0.01) return; const x0 = o.x0 ?? -100, y0 = o.y0 ?? 800, x1 = o.x1 ?? 2000, y1 = o.y1 ?? -100, w = o.w ?? 240, r = C.rng(o.seed || 17), col = o.col || [150, 165, 230];
    const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L;
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < 30; i++) { const q = i / 29, g = r() - 0.5, cx = x0 + dx * q + nx * g * w * 0.6, cy = y0 + dy * q + ny * g * w * 0.6; C.soft(ctx, cx, cy, w * (0.9 + r() * 0.7), w * (0.55 + r() * 0.3), i % 5 === 0 ? [215, 160, 190] : col, 0.075 * a); }
    ctx.globalCompositeOperation = "source-over";
    for (let i = 0; i < 16; i++) { const q = r(), g = r() - 0.5, cx = x0 + dx * q + nx * g * w * 0.22, cy = y0 + dy * q + ny * g * w * 0.22; C.soft(ctx, cx, cy, w * 0.4 * (0.6 + r()), w * 0.13, [3, 4, 10], 0.3 * a); }
    ctx.globalCompositeOperation = "lighter";
    const n = o.n || 1100;
    for (let i = 0; i < n; i++) { const q = r(), g = (r() + r() + r() - 1.5) / 1.5, x = x0 + dx * q + nx * g * w, y = y0 + dy * q + ny * g * w, s = 0.5 + r() * r() * 1.6, tw = 0.65 + 0.35 * Math.sin(T * (0.5 + r() * 2) + r() * 6.28);
      ctx.fillStyle = C.rgba([230, 235, 255], a * tw * (0.2 + 0.65 * r())); ctx.fillRect(x, y, s, s); }
    ctx.restore(); };
  // bright star with glow and cross spikes
  E.star = (ctx, x, y, s, col, a, T = 0, sp = 1) => { if (a <= 0.01) return; const tw = 0.85 + 0.15 * Math.sin(T * 2.3 + x * 0.013);
    C.glow(ctx, x, y, 46 * s, col, 0.45 * a * tw); C.glow(ctx, x, y, 12 * s, [255, 255, 255], 0.85 * a);
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    if (sp > 0) for (const ax of [0, 1]) { const L = 60 * s * sp * tw, g = ax ? ctx.createLinearGradient(x - L, y, x + L, y) : ctx.createLinearGradient(x, y - L, x, y + L);
      g.addColorStop(0, C.rgba(col, 0)); g.addColorStop(0.5, C.rgba([255, 255, 255], 0.65 * a)); g.addColorStop(1, C.rgba(col, 0)); ctx.fillStyle = g;
      if (ax) ctx.fillRect(x - L, y - 0.9 * s, 2 * L, 1.8 * s); else ctx.fillRect(x - 0.9 * s, y - L, 1.8 * s, 2 * L); }
    ctx.fillStyle = C.rgba([255, 255, 255], a); ctx.beginPath(); ctx.arc(x, y, 2.6 * s, 0, 6.283); ctx.fill(); ctx.restore(); };
  // stars that leave one by one as k goes 0 -> 1
  E.fadeStars = (ctx, T, k, o = {}) => { const r = C.rng(o.seed || 23), n = o.n || 320, hz = o.hz ?? 800; ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) { const x = r() * W, y = r() * hz, s = 0.6 + r() * r() * 2.4, th = r(), ph = r() * 6.28, a = (o.a ?? 1) * C.clamp(1 - (k - th * 0.9) * 8) * (0.35 + 0.65 * r()) * (0.65 + 0.35 * Math.sin(T * 1.5 + ph)) * C.clamp((hz - y) / 200);
      if (a <= 0.01) continue; ctx.fillStyle = C.rgba([228, 234, 255], a); ctx.beginPath(); ctx.arc(x, y, s, 0, 6.283); ctx.fill(); } ctx.restore(); };
  // shooting star, q 0..1
  E.shoot = (ctx, x, y, ang, L, q, a) => { if (q <= 0 || q >= 1 || a <= 0.01) return; const hx = x + Math.cos(ang) * L * q, hy = y + Math.sin(ang) * L * q, tl = L * 0.35 * Math.sin(q * Math.PI);
    ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createLinearGradient(hx, hy, hx - Math.cos(ang) * tl, hy - Math.sin(ang) * tl); g.addColorStop(0, C.rgba([255, 255, 255], 0.9 * a)); g.addColorStop(1, C.rgba([180, 200, 255], 0));
    ctx.strokeStyle = g; ctx.lineWidth = 2.2; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(hx - Math.cos(ang) * tl, hy - Math.sin(ang) * tl); ctx.stroke(); ctx.restore(); C.glow(ctx, hx, hy, 18, [220, 230, 255], 0.8 * a * Math.sin(q * Math.PI)); };
  // travelling packet of light along f(q) -> [x,y], head at q, trail length tr (in q)
  E.packet = (ctx, f, q, a, col, tr = 0.12, s = 1) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round";
    const n = 18; for (let i = 0; i < n; i++) { const q0 = q - tr * i / n, q1 = q - tr * (i + 1) / n; if (q0 < 0) break; const [x0, y0] = f(q0), [x1, y1] = f(Math.max(0, q1));
      ctx.strokeStyle = C.rgba(col, a * 0.7 * (1 - i / n)); ctx.lineWidth = 4 * s * (1 - i / n) + 0.5; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); }
    ctx.restore(); const [hx, hy] = f(q); C.glow(ctx, hx, hy, 40 * s, col, 0.7 * a); C.glow(ctx, hx, hy, 9 * s, [255, 255, 255], a); };
  // moon with phase: ph 0 = full, 0.5 = new, (0,0.5) waning (lit left), (0.5,1) waxing (lit right). ghost = earthshine outline 0..1
  E.lit = (ph) => (1 + Math.cos(ph * 6.283)) / 2;
  E.moon = (ctx, x, y, r, ph, a, ghost = 0, base = [8, 10, 20]) => { if (a <= 0.01) return; ph = ((ph % 1) + 1) % 1; const c = Math.cos(ph * 6.283), litL = ph < 0.5, fr = E.lit(ph);
    C.glow(ctx, x, y, r * 6, [160, 180, 230], 0.22 * a * fr); C.glow(ctx, x, y, r * 2.2, [210, 220, 250], 0.25 * a * fr);
    const dark = C.mixc(base, [60, 72, 104], 0.5 * ghost), lit = [236, 238, 244];
    ctx.save(); ctx.globalAlpha = a; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.clip();
    ctx.fillStyle = C.rgba(dark, 1); ctx.fillRect(x - r, y - r, 2 * r, 2 * r);
    ctx.fillStyle = C.rgba(lit, 1); if (litL) ctx.fillRect(x - r, y - r, r, 2 * r); else ctx.fillRect(x, y - r, r, 2 * r);
    ctx.fillStyle = C.rgba(c > 0 ? lit : dark, 1); ctx.beginPath(); ctx.ellipse(x, y, Math.max(0.5, r * Math.abs(c)), r, 0, 0, 6.283); ctx.fill();
    const rr = C.rng(77); ctx.fillStyle = "rgba(120,126,150,0.22)"; for (let i = 0; i < 9; i++) { ctx.beginPath(); ctx.ellipse(x + (rr() - 0.5) * r * 1.2, y + (rr() - 0.5) * r * 1.2, r * (0.1 + rr() * 0.2), r * (0.08 + rr() * 0.14), rr() * 3, 0, 6.283); ctx.fill(); }
    ctx.restore();
    if (ghost > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([170, 195, 255], 0.55 * ghost * a); ctx.lineWidth = 2.5; ctx.shadowColor = "rgba(160,190,255,0.9)"; ctx.shadowBlur = 16; ctx.beginPath(); ctx.arc(x, y, r + 1, 0, 6.283); ctx.stroke(); ctx.restore(); } };
  // city skyline on the horizon; lit 0..1 turns windows off one by one (as lit falls)
  E.city = (ctx, T, y, lit, o = {}) => { const r = C.rng(o.seed || 31), x0 = o.x0 ?? -20, x1 = o.x1 ?? W + 20, fill = o.fill || "#05060b"; let x = x0; const B = [];
    while (x < x1) { const w = 40 + r() * 90, h = (o.h0 ?? 40) + r() * r() * ((o.h1 ?? 230) - (o.h0 ?? 40)); B.push([x, w, h, r()]); x += w + r() * 8; }
    if (lit > 0.01) C.soft(ctx, W / 2, y, W * 0.7, 240, [255, 150, 80], 0.42 * lit);
    ctx.save(); ctx.fillStyle = fill; for (const [bx, w, h] of B) ctx.fillRect(bx, y - h, w, h + 400); ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (const [bx, w, h, sd] of B) { const rr = C.rng(Math.floor(sd * 1e6)); for (let yy = y - h + 10; yy < y - 6; yy += 14) for (let xx = bx + 6; xx < bx + w - 8; xx += 12) { const th = rr(); if (rr() < 0.35) continue; if (th > lit) continue;
      ctx.fillStyle = C.rgba(rr() < 0.7 ? [255, 210, 140] : [200, 220, 255], 0.75); ctx.fillRect(xx, yy, 5, 7); } }
    ctx.restore(); return B; };
  // points inside the C.person silhouette (feet at x,y, height h)
  E.bodyPts = (x, y, h, n, seed = 5) => { const r = C.rng(seed), s = h / 180, P = [];
    const parts = [[0.10, (q) => { const an = q() * 6.283, d = Math.sqrt(q()) * 14; return [Math.cos(an) * d, -158 + Math.sin(an) * d]; }],
      [0.38, (q) => [-21 + q() * 42, -137 + q() * 64]], [0.08, (q) => [-29 + q() * 8, -132 + q() * 54]], [0.08, (q) => [21 + q() * 8, -132 + q() * 54]],
      [0.18, (q) => [-18 + q() * 15, -75 + q() * 74]], [0.18, (q) => [3 + q() * 15, -75 + q() * 74]]];
    for (let i = 0; i < n; i++) { let k = r(), j = 0; while (j < parts.length - 1 && k > parts[j][0]) { k -= parts[j][0]; j++; } const [px, py] = parts[j][1](r); P.push([x + px * s, y + py * s, r(), r()]); } return P; };
  E.starPerson = (ctx, T, x, y, h, a, o = {}) => { if (a <= 0.01) return; const P = E.bodyPts(x, y, h, o.n || 260, o.seed || 5), cols = o.cols || [[255, 230, 190], [190, 210, 255], [255, 170, 120]];
    ctx.save(); ctx.globalCompositeOperation = "lighter"; for (const [px, py, k, ph] of P) { const tw = 0.5 + 0.5 * Math.sin(T * (1 + k * 2.5) + ph * 6.28), s = 0.8 + k * k * 2.2;
      ctx.fillStyle = C.rgba(cols[Math.floor(ph * cols.length) % cols.length], a * (0.4 + 0.6 * tw)); ctx.beginPath(); ctx.arc(px, py, s, 0, 6.283); ctx.fill(); } ctx.restore(); };
  // nebula: layered soft clouds around (x,y) radius R
  E.nebula = (ctx, T, x, y, R, a, o = {}) => { if (a <= 0.01) return; const r = C.rng(o.seed || 41), cols = o.cols || [[255, 110, 90], [120, 150, 255], [200, 110, 220], [255, 190, 120]];
    ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < (o.n || 26); i++) { const an = r() * 6.283, d = Math.pow(r(), 0.7) * R, rot = (o.spin || 0) * T * (r() - 0.5), cx = x + Math.cos(an + rot) * d, cy = y + Math.sin(an + rot) * d * 0.75;
      C.soft(ctx, cx, cy, R * (0.25 + r() * 0.4), R * (0.15 + r() * 0.25), cols[i % cols.length], a * (0.08 + 0.1 * r())); }
    ctx.restore(); };
  window.EST = E;
})();

/* Bird helpers (L05 "Lo que las aves te enseñan"), horizontal 1920x1080 */
(function () {
  const C = window.CINE, W = C.W, H = C.H, A = {};
  const rimFill = (ctx, rim, rimA, fill, path, blur = 14) => {
    if (rim && rimA > 0.01) { ctx.save(); ctx.shadowColor = C.rgba(rim, rimA); ctx.shadowBlur = blur; ctx.fillStyle = C.rgba(rim, rimA); path(); ctx.fill(); ctx.restore(); }
    ctx.fillStyle = fill; path(); ctx.fill(); };
  // flying bird, side view, facing right (o.flip faces left). ph = flap phase; o.glide (0..1) holds the wings spread; o.fill/rim/rimA; o.neck (goose)
  A.bird = (ctx, x, y, s, ph, o = {}) => { const g = o.glide ?? 0, f = C.lerp(Math.sin(ph), o.hold ?? 0.18, g), neck = o.neck || 0;
    ctx.save(); ctx.translate(x, y); if (o.rot) ctx.rotate(o.rot); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s);
    const span = o.span || 1;
    const wing = (k, dy) => { const ty = -54 * f * span * k + dy, tx = -20 - 10 * Math.abs(f), mid = ty * 0.55;
      ctx.moveTo(10, -3); ctx.quadraticCurveTo(4, mid - 6, tx, ty); ctx.lineTo(tx - 6, ty + 5 * Math.sign(-f || 1)); ctx.quadraticCurveTo(-8, mid * 0.6 + 2, -12, 1); ctx.closePath(); };
    const body = () => { ctx.beginPath(); ctx.ellipse(0, 0, 25, 7.5, 0, 0, 6.283);
      ctx.moveTo(22 + neck, -3); ctx.lineTo(18, 3); ctx.lineTo(22 + neck * 1.2, -1); ctx.closePath();
      ctx.moveTo(30 + neck, -3); ctx.arc(26 + neck, -3, 6, 0, 6.283); ctx.moveTo(30 + neck, -5); ctx.lineTo(41 + neck, -2); ctx.lineTo(30 + neck, 0); ctx.closePath();
      ctx.moveTo(-20, -3); ctx.lineTo(-42, -9); ctx.lineTo(-38, 0); ctx.lineTo(-42, 8); ctx.lineTo(-20, 3); ctx.closePath();
      if (neck) { ctx.moveTo(14, -6); ctx.lineTo(24 + neck, -7); ctx.lineTo(24 + neck, 1); ctx.lineTo(14, 5); ctx.closePath(); }
      wing(1, 0); };
    const far = () => { ctx.beginPath(); wing(0.8, -2); };
    ctx.save(); ctx.globalAlpha = 0.85; rimFill(ctx, o.rim, (o.rimA ?? 0) * 0.6, o.far || o.fill || "#0b0a0d", far, 10); ctx.restore();
    rimFill(ctx, o.rim, o.rimA ?? 0, o.fill || "#0b0a0d", body, 12);
    ctx.restore(); };
  // glowing bird made of light (lesson birds)
  A.lightBird = (ctx, x, y, s, ph, col, a, o = {}) => { if (a <= 0.01) return; C.glow(ctx, x, y, 90 * s, col, 0.45 * a);
    ctx.save(); ctx.globalAlpha = a; A.bird(ctx, x, y, s, ph, Object.assign({ fill: C.rgba(C.mixc(col, [255, 255, 255], 0.6), 1), far: C.rgba(col, 1), rim: col, rimA: 0.9 }, o)); ctx.restore(); };
  // perched bird facing right; feet at (x,y). o.spread 0..1 (wings up), o.ragged 0..1 (missing feathers), o.hunch 0..1, o.fill/rim/rimA, o.newA (golden new feathers)
  A.perched = (ctx, x, y, s, o = {}) => { const sp = o.spread || 0, rg = o.ragged || 0, hu = o.hunch || 0, r = C.rng(o.seed || 7);
    ctx.save(); ctx.translate(x, y); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s);
    const notch = []; for (let i = 0; i < 9; i++) notch.push(r() < rg ? 0.35 + r() * 0.3 : 1);
    const wingPts = (side) => { const pts = [], n = 9, ang0 = C.lerp(2.6, -1.25 + side * 0.25, sp), ang1 = C.lerp(3.05, -0.35 + side * 0.15, sp);
      for (let i = 0; i < n; i++) { const q = i / (n - 1), an = C.lerp(ang0, ang1, q), L = C.lerp(150, 95, q) * (sp > 0.2 ? 1.25 : 1) * notch[i]; pts.push([Math.cos(an) * L, Math.sin(an) * L]); } return pts; };
    const sh = [-6, -92 + hu * 14];
    const path = () => { ctx.beginPath();
      ctx.ellipse(-6, -70 + hu * 10, 52, 30, -0.45 + hu * 0.2, 0, 6.283);
      const hx = 34 - hu * 8, hy = -128 + hu * 38; ctx.moveTo(10, -88 + hu * 10); ctx.quadraticCurveTo(30, -110 + hu * 26, hx - 4, hy + 10); ctx.lineTo(hx + 8, hy + 8); ctx.quadraticCurveTo(34, -96 + hu * 20, 30, -72 + hu * 10); ctx.closePath();
      ctx.moveTo(hx + 14, hy); ctx.arc(hx, hy, 14, 0, 6.283); ctx.moveTo(hx + 10, hy - 4); ctx.lineTo(hx + 44, hy + 2); ctx.lineTo(hx + 10, hy + 5); ctx.closePath();
      ctx.moveTo(-40, -58 + hu * 8); ctx.lineTo(-104, -6); ctx.lineTo(-92, 2); ctx.lineTo(-30, -44 + hu * 8); ctx.closePath();
      ctx.moveTo(-4, -44); ctx.lineTo(-8, 0); ctx.lineTo(-4, 0); ctx.lineTo(2, -44); ctx.closePath(); ctx.moveTo(12, -44); ctx.lineTo(10, 0); ctx.lineTo(14, 0); ctx.lineTo(18, -44); ctx.closePath();
      for (const side of [1, -1]) { if (side < 0 && sp < 0.15) continue; const pts = wingPts(side); ctx.moveTo(sh[0], sh[1]); for (const [px, py] of pts) { ctx.lineTo(sh[0] + px * (side < 0 ? -0.7 : 1), sh[1] + py); ctx.lineTo(sh[0] + px * (side < 0 ? -0.7 : 1) * 0.86, sh[1] + py * 0.86 + 6); } ctx.closePath(); } };
    rimFill(ctx, o.rim, o.rimA ?? 0, o.fill || "#0b0a0d", path, 18);
    if ((o.newA || 0) > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba([255, 214, 150], o.newA); ctx.lineWidth = 3; ctx.shadowColor = C.rgba([255, 200, 120], o.newA); ctx.shadowBlur = 16;
      for (const side of [1, -1]) { if (side < 0 && sp < 0.15) continue; const pts = wingPts(side); ctx.beginPath(); for (const [px, py] of pts) { ctx.moveTo(sh[0] + px * 0.4 * (side < 0 ? -0.7 : 1), sh[1] + py * 0.4); ctx.lineTo(sh[0] + px * (side < 0 ? -0.7 : 1), sh[1] + py); } ctx.stroke(); } ctx.restore(); }
    ctx.restore(); };
  // single feather: (x,y) center, length L, angle, colour, alpha
  A.feather = (ctx, x, y, L, ang, col, a, glow = 0) => { if (a <= 0.01) return; ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.globalAlpha = a;
    if (glow) { ctx.shadowColor = C.rgba(col, glow); ctx.shadowBlur = 14; }
    ctx.fillStyle = C.rgba(col, 1); ctx.beginPath(); ctx.moveTo(-L / 2, 0); ctx.quadraticCurveTo(-L * 0.1, -L * 0.2, L / 2, -1); ctx.quadraticCurveTo(-L * 0.1, L * 0.16, -L / 2, 0); ctx.fill();
    ctx.strokeStyle = C.rgba(col, 1); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(-L * 0.62, 1); ctx.lineTo(L / 2, -1); ctx.stroke(); ctx.restore(); };
  // feather falling: path from (x0,y0), q = 0..1 progress, returns [x,y,ang]
  A.fall = (x0, y0, q, dist, seed) => { const r = C.rng(seed), w = 30 + r() * 50, fr = 2 + r() * 2, ph = r() * 6.28;
    return [x0 + Math.sin(q * fr * 6.283 + ph) * w + q * (r() - 0.3) * 120, y0 + q * dist, Math.sin(q * fr * 6.283 + ph + 1.2) * 0.9]; };
  // nest: bowl of twigs, centre top at (x,y), width w
  A.nest = (ctx, x, y, w, fill, rim, rimA, seed = 5) => { const r = C.rng(seed), h = w * 0.32;
    const path = () => { ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.quadraticCurveTo(x - w * 0.45, y + h, x, y + h); ctx.quadraticCurveTo(x + w * 0.45, y + h, x + w / 2, y); ctx.quadraticCurveTo(x, y + h * 0.25, x - w / 2, y); ctx.closePath(); };
    rimFill(ctx, rim, rimA, fill, path, 16);
    ctx.save(); ctx.strokeStyle = fill; ctx.lineCap = "round";
    for (let i = 0; i < 46; i++) { const q = r(), px = x + (q - 0.5) * w * 1.05, py = y + r() * h * 0.85, L = 20 + r() * w * 0.25, an = (r() - 0.5) * 0.9; ctx.lineWidth = 1.5 + r() * 3;
      ctx.beginPath(); ctx.moveTo(px - Math.cos(an) * L / 2, py - Math.sin(an) * L / 2); ctx.lineTo(px + Math.cos(an) * L / 2, py + Math.sin(an) * L / 2); ctx.stroke(); }
    ctx.restore(); };
  // rising warm air: wavy translucent wisps from (x, y0) up to y1
  A.thermal = (ctx, t, x, y0, y1, w, a, col = [255, 210, 150], seed = 3) => { if (a <= 0.01) return; const r = C.rng(seed); ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round";
    for (let i = 0; i < 16; i++) { const ox = (r() - 0.5) * w, sp = 0.12 + r() * 0.12, off = r(), len = 0.18 + r() * 0.2, amp = 10 + r() * 22, fr = 0.01 + r() * 0.01;
      const head = (t * sp + off) % 1; ctx.lineWidth = 2 + r() * 3; ctx.beginPath();
      for (let k = 0; k <= 24; k++) { const q = head - len + len * k / 24; if (q < 0) continue; const yy = C.lerp(y0, y1, q), xx = x + ox * (1 + q * 0.6) + Math.sin(yy * fr + t * 1.2 + i) * amp; if (k === 0 || q - len / 24 < 0) ctx.moveTo(xx, yy); else ctx.lineTo(xx, yy); }
      ctx.strokeStyle = C.rgba(col, a * 0.22 * Math.sin(Math.PI * head)); ctx.stroke(); }
    ctx.restore(); };
  // person whose arms can open (0 = down, 1 = wide). feet at (x,y), height h. o.fill/rim/rimA/walk/lean/flip/hunch
  A.person = (ctx, x, y, h, o = {}) => { const s = h / 180, op = o.open || 0, walk = o.walk ?? null, hu = o.hunch || 0;
    ctx.save(); ctx.translate(x, y); if (o.lean) ctx.rotate(o.lean); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s);
    const path = () => { ctx.beginPath(); ctx.moveTo(hu * 10 + 15, -158 + hu * 14); ctx.arc(hu * 10, -158 + hu * 14, 15, 0, 6.283);
      ctx.moveTo(-6, -144); ctx.lineTo(6, -144); ctx.lineTo(6, -138); ctx.lineTo(-6, -138); ctx.closePath();
      ctx.roundRect(-22, -138 + hu * 6, 44, 66 - hu * 6, [14, 14, 6, 6]);
      const sw = walk == null ? 0 : Math.sin(walk) * 9; ctx.roundRect(-19 + sw * 0.5, -76, 17, 76, 6); ctx.roundRect(2 - sw * 0.5, -76, 17, 76, 6);
      // arms as separate subpaths with transforms baked by hand
      for (const side of [-1, 1]) { const ang = side * C.lerp(0.06, 1.75, op) + (walk == null ? 0 : Math.sin(walk) * 0.25 * side * (1 - op)), ca = Math.cos(-ang), sa = Math.sin(-ang), ox = side * 23, oy = -130 + hu * 8;
        const P = (px, py) => [ox + px * ca - py * sa, oy + px * sa + py * ca]; const pts = [P(-5, -2), P(5, -2), P(5, 58), P(-5, 58)];
        ctx.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) ctx.lineTo(p[0], p[1]); ctx.closePath(); const e = P(0, 58); ctx.moveTo(e[0] + 5.5, e[1]); ctx.arc(e[0], e[1], 5.5, 0, 6.283); } };
    if (o.rim) { ctx.save(); ctx.shadowColor = C.rgba(o.rim, o.rimA ?? 0.9); ctx.shadowBlur = 22 * s; ctx.fillStyle = C.rgba(o.rim, o.rimA ?? 0.9); path(); ctx.fill(); ctx.restore(); }
    ctx.save(); ctx.fillStyle = o.fill || "#050506"; if (o.rim) ctx.scale(0.965, 0.985); path(); ctx.fill(); ctx.restore();
    ctx.restore(); };
  // wings of light behind a shoulder point (x,y): span px, a alpha, open 0..1
  A.lightWings = (ctx, t, x, y, span, a, open = 1, col = [255, 214, 150]) => { if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = "lighter";
    for (const side of [-1, 1]) for (let i = 0; i < 11; i++) { const q = i / 10, an = -Math.PI / 2 + side * C.lerp(0.25, 1.0 + q * 1.1, open) + Math.sin(t * 1.3) * 0.03 * side, L = span * (0.55 + 0.45 * Math.sin(Math.PI * (0.15 + q * 0.75))) * (0.35 + 0.65 * open);
      const ex = x + Math.cos(an) * L, ey = y + Math.sin(an) * L * 0.9; const g = ctx.createLinearGradient(x, y, ex, ey); g.addColorStop(0, C.rgba(col, 0.0)); g.addColorStop(0.35, C.rgba(col, 0.22 * a)); g.addColorStop(1, C.rgba(col, 0.04 * a));
      ctx.strokeStyle = g; ctx.lineWidth = 16 - q * 6; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(x + side * 10, y); ctx.quadraticCurveTo(x + Math.cos(an - side * 0.3) * L * 0.55, y + Math.sin(an - side * 0.3) * L * 0.5, ex, ey); ctx.stroke(); }
    C.glow(ctx, x, y, span * 0.8, col, 0.18 * a); ctx.restore(); };
  // flat-topped cliff: polygon from points [[x,y]...] closed to bottom
  A.land = (ctx, pts, fill, rim, rimA) => { const path = () => { ctx.beginPath(); ctx.moveTo(pts[0][0], H + 20); for (const [px, py] of pts) ctx.lineTo(px, py); ctx.lineTo(pts[pts.length - 1][0], H + 20); ctx.closePath(); };
    if (rim && rimA > 0.01) { ctx.save(); ctx.strokeStyle = C.rgba(rim, rimA); ctx.lineWidth = 2.4; ctx.shadowColor = C.rgba(rim, rimA); ctx.shadowBlur = 12; path(); ctx.stroke(); ctx.restore(); }
    ctx.fillStyle = fill; path(); ctx.fill(); };
  // utility: y on a polyline at x
  A.yOn = (pts, x) => { for (let i = 1; i < pts.length; i++) if (x <= pts[i][0]) { const k = (x - pts[i - 1][0]) / (pts[i][0] - pts[i - 1][0] || 1); return C.lerp(pts[i - 1][1], pts[i][1], C.clamp(k)); } return pts[pts.length - 1][1]; };
  window.AVE = A;
})();
/* Clockmaker helpers (L06 "El relojero que siempre llegaba tarde"), horizontal 1920x1080 */
(function () {
  const C = window.CINE, W = C.W, H = C.H, R = {};
  const rimFill = (ctx, rim, rimA, fill, path, blur = 14) => {
    if (rim && rimA > 0.01) { ctx.save(); ctx.shadowColor = C.rgba(rim, rimA); ctx.shadowBlur = blur; ctx.fillStyle = C.rgba(rim, rimA); path(); ctx.fill(); ctx.restore(); }
    ctx.fillStyle = fill; path(); ctx.fill(); };
  R.rimFill = rimFill;
  // clock face. o.h hours (float), o.m minutes, o.s seconds (null = none), o.face rgb, o.faceA, o.case, o.rim/rimA, o.ink, o.glow (alpha)/glowCol, o.a
  R.clock = (ctx, x, y, r, o = {}) => { const a = o.a ?? 1; if (a <= 0.01) return;
    ctx.save(); ctx.globalAlpha *= a;
    if (o.glow) C.glow(ctx, x, y, r * 2.4, o.glowCol || [255, 200, 130], o.glow);
    ctx.fillStyle = o.case || "#0b0908"; ctx.beginPath(); ctx.arc(x, y, r * 1.13, 0, 6.283); ctx.fill();
    if (o.rim && (o.rimA ?? 0.6) > 0.01) { ctx.save(); ctx.strokeStyle = C.rgba(o.rim, o.rimA ?? 0.6); ctx.lineWidth = Math.max(1.5, r * 0.045); ctx.shadowColor = C.rgba(o.rim, o.rimA ?? 0.6); ctx.shadowBlur = r * 0.3; ctx.beginPath(); ctx.arc(x, y, r * 1.13, 0, 6.283); ctx.stroke(); ctx.restore(); }
    const fc = o.face || [220, 200, 170], fa = o.faceA ?? 0.92;
    const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.35, r * 0.05, x, y, r);
    g.addColorStop(0, C.rgba(C.mixc(fc, [255, 255, 255], 0.22), fa)); g.addColorStop(1, C.rgba(C.mixc(fc, [0, 0, 0], 0.4), fa));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill();
    const ink = o.ink || "#1a120c"; ctx.strokeStyle = ink; ctx.lineCap = "round";
    if (r > 12) for (let i = 0; i < (r > 40 ? 60 : 12); i++) { const n = r > 40 ? 60 : 12, an = i / n * 6.283, big = r > 40 ? i % 5 === 0 : true, q = r > 40 ? i % 15 === 0 : i % 3 === 0;
      const r0 = r * (q ? 0.72 : big ? 0.8 : 0.88); ctx.lineWidth = Math.max(1, r * (q ? 0.055 : big ? 0.03 : 0.012));
      ctx.beginPath(); ctx.moveTo(x + Math.sin(an) * r0, y - Math.cos(an) * r0); ctx.lineTo(x + Math.sin(an) * r * 0.93, y - Math.cos(an) * r * 0.93); ctx.stroke(); }
    const m = o.m ?? 0, h = (o.h ?? 0);
    const hand = (an, L, w) => { ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x - Math.sin(an) * L * 0.16, y + Math.cos(an) * L * 0.16); ctx.lineTo(x + Math.sin(an) * L, y - Math.cos(an) * L); ctx.stroke(); };
    hand(h / 12 * 6.283, r * 0.5, Math.max(1.6, r * 0.075)); hand(m / 60 * 6.283, r * 0.76, Math.max(1.2, r * 0.048));
    if (o.s != null) { ctx.strokeStyle = o.sec || "#9a3020"; hand(o.s / 60 * 6.283, r * 0.84, Math.max(1, r * 0.018)); }
    ctx.fillStyle = ink; ctx.beginPath(); ctx.arc(x, y, Math.max(1.5, r * 0.055), 0, 6.283); ctx.fill();
    ctx.restore(); };
  // hours/minutes/seconds from a clock time in seconds; tick = discrete seconds
  R.hms = (tt, tick = true) => { const s = tick ? Math.floor(tt) : tt; return { h: (s / 3600) % 12, m: (s / 60) % 60, s: s % 60 }; };
  // gear: o.fill/rim/rimA, or o.line (stroke colour) with o.lineA, o.lw, o.glowB
  R.gear = (ctx, x, y, r, n, ang, o = {}) => { const a = o.a ?? 1; if (a <= 0.01) return; ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate(ang);
    const path = () => { ctx.beginPath(); const rt = r, rb = r * 0.84, d = 6.283 / n;
      for (let i = 0; i < n; i++) { const a0 = i * d; const pts = [[a0, rb], [a0 + d * 0.18, rt], [a0 + d * 0.48, rt], [a0 + d * 0.66, rb]];
        pts.forEach(([an, rr], k) => { if (i === 0 && k === 0) ctx.moveTo(Math.cos(an) * rr, Math.sin(an) * rr); else ctx.lineTo(Math.cos(an) * rr, Math.sin(an) * rr); }); }
      ctx.closePath(); ctx.moveTo(r * 0.6, 0); ctx.arc(0, 0, r * 0.6, 0, 6.283, true);
      for (let k = 0; k < 4; k++) { const an = k * 1.5708; ctx.moveTo(Math.cos(an - 0.12) * r * 0.16, Math.sin(an - 0.12) * r * 0.16); ctx.lineTo(Math.cos(an - 0.08) * r * 0.62, Math.sin(an - 0.08) * r * 0.62); ctx.lineTo(Math.cos(an + 0.08) * r * 0.62, Math.sin(an + 0.08) * r * 0.62); ctx.lineTo(Math.cos(an + 0.12) * r * 0.16, Math.sin(an + 0.12) * r * 0.16); ctx.closePath(); }
      ctx.moveTo(r * 0.2, 0); ctx.arc(0, 0, r * 0.2, 0, 6.283); };
    if (o.line) { ctx.strokeStyle = C.rgba(o.line, o.lineA ?? 0.8); ctx.lineWidth = o.lw || 2; if (o.glowB) { ctx.shadowColor = C.rgba(o.line, 0.9); ctx.shadowBlur = o.glowB; } path(); ctx.stroke(); }
    else rimFill(ctx, o.rim, o.rimA ?? 0, o.fill || "#0c0a08", path, 12);
    ctx.restore(); };
  // wall full of clocks. o.box [x0,y0,x1,y1], o.n, o.seed, o.rmin/rmax, o.speed (clock-time speed), o.sync 0..1 (all show o.common), o.common (seconds),
  // o.light 0..1, o.lx/ly/lr lamp position, o.lit rgb, o.swing (pendulums), o.a, o.base (face base colour)
  R.wall = (ctx, t, o = {}) => { const a = o.a ?? 1; if (a <= 0.01) return; const r = C.rng(o.seed || 11), n = o.n || 30, box = o.box || [0, 140, W, 700], lit = o.lit || [255, 190, 120];
    ctx.save(); ctx.globalAlpha *= a;
    const placed = [];
    for (let i = 0; i < n; i++) { let x, y, rad, k = 0;
      do { x = box[0] + r() * (box[2] - box[0]); y = box[1] + r() * (box[3] - box[1]); rad = (o.rmin || 20) + r() * ((o.rmax || 50) - (o.rmin || 20)); k++; }
      while (k < 12 && placed.some(([px, py, pr]) => Math.hypot(px - x, py - y) < (pr + rad) * 1.25));
      placed.push([x, y, rad]);
      const kind = r(), off = r() * 43200, sp = o.speed ?? 1;
      const own = t * sp + off, tt = C.lerp(own, o.common ?? own, o.sync ?? 0);
      const d = Math.hypot(x - (o.lx ?? 960), y - (o.ly ?? 700)), li = C.clamp(1 - d / (o.lr ?? 900)) * (o.light ?? 1);
      const face = C.mixc(o.base || [34, 30, 28], [236, 210, 168], 0.12 + 0.88 * li);
      if (kind < 0.28) { ctx.fillStyle = "#090706"; ctx.beginPath(); ctx.roundRect(x - rad * 0.95, y - rad * 1.25, rad * 1.9, rad * 3.6, rad * 0.25); ctx.fill();
        if (li > 0.05) { ctx.strokeStyle = C.rgba(lit, 0.18 * li); ctx.lineWidth = 2; ctx.stroke(); }
        const sw = Math.sin(t * 3.14 + off) * 0.32 * (o.swing ?? 1); ctx.save(); ctx.translate(x, y + rad * 0.95); ctx.rotate(sw);
        ctx.strokeStyle = C.rgba(face, 0.85); ctx.lineWidth = Math.max(1.5, rad * 0.05); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, rad * 1.45); ctx.stroke();
        ctx.fillStyle = C.rgba(face, 0.95); ctx.beginPath(); ctx.arc(0, rad * 1.55, rad * 0.26, 0, 6.283); ctx.fill(); ctx.restore(); }
      else if (kind < 0.45) { ctx.fillStyle = "#090706"; ctx.beginPath(); ctx.moveTo(x - rad * 1.2, y + rad * 1.2); ctx.lineTo(x - rad * 1.2, y - rad * 0.4); ctx.lineTo(x, y - rad * 1.7); ctx.lineTo(x + rad * 1.2, y - rad * 0.4); ctx.lineTo(x + rad * 1.2, y + rad * 1.2); ctx.closePath(); ctx.fill(); }
      const hm = R.hms(tt, o.tick ?? true);
      R.clock(ctx, x, y, rad * 0.82, { h: hm.h, m: hm.m, s: rad > 26 ? hm.s : null, face, faceA: 0.95, rim: lit, rimA: 0.35 * li, case: kind < 0.45 ? "#120e0b" : "#0b0908" });
    }
    ctx.restore(); return placed; };
  // seated worker in profile facing right, feet/floor at (x,y), height h. o.hunch 0..1, o.work (hand phase), o.fill/rim/rimA, o.loupe (glint alpha), o.flip
  R.worker = (ctx, x, y, h, o = {}) => { const s = h / 180, hu = o.hunch ?? 1, hand = Math.sin(o.work || 0) * 3, look = o.look || 0;
    ctx.save(); ctx.translate(x, y); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s);
    const hx = 14 + 16 * hu - 6 * look, hy = -152 + 14 * hu - 8 * look, sx = 4 + 12 * hu, sy = -130 + 8 * hu;
    const path = () => { ctx.beginPath();
      ctx.moveTo(hx + 15, hy); ctx.arc(hx, hy, 15, 0, 6.283);
      ctx.moveTo(-22, -74); ctx.lineTo(sx - 20, sy - 2); ctx.quadraticCurveTo(sx, sy - 16, sx + 18, sy + 2); ctx.lineTo(20, -74); ctx.closePath();
      ctx.moveTo(sx - 4, sy); ctx.lineTo(hx - 8, hy + 6); ctx.lineTo(hx + 4, hy + 14); ctx.lineTo(sx + 12, sy + 6); ctx.closePath();
      ctx.moveTo(sx + 4, sy); ctx.lineTo(sx + 30, sy + 42); ctx.lineTo(sx + 64, sy + 36 + hand); ctx.lineTo(sx + 66, sy + 46 + hand); ctx.lineTo(sx + 24, sy + 56); ctx.lineTo(sx - 8, sy + 12); ctx.closePath();
      ctx.roundRect(-24, -88, 70, 20, 8); ctx.roundRect(30, -82, 16, 82, 6);
      ctx.rect(-30, -70, 48, 8); ctx.rect(-26, -64, 6, 64); ctx.rect(10, -64, 6, 64); };
    rimFill(ctx, o.rim, o.rimA ?? 0, o.fill || "#060505", path, 22 * s > 30 ? 30 / s : 22);
    if ((o.loupe || 0) > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; const g = ctx.createRadialGradient(hx + 13, hy - 1, 0, hx + 13, hy - 1, 7); g.addColorStop(0, C.rgba([255, 230, 190], 0.9 * o.loupe)); g.addColorStop(1, "rgba(255,200,140,0)"); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(hx + 13, hy - 1, 7, 0, 6.283); ctx.fill(); ctx.restore(); }
    ctx.restore(); };
  // woman silhouette (Lucía): feet at (x,y), height h. o.fill/rim/rimA/walk/flip/arm (0..1 raise one arm, waving)
  R.woman = (ctx, x, y, h, o = {}) => { const s = h / 180, walk = o.walk ?? null, sw = walk == null ? 0 : Math.sin(walk) * 8, arm = o.arm || 0;
    ctx.save(); ctx.translate(x, y); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s);
    const path = () => { ctx.beginPath();
      ctx.moveTo(14, -160); ctx.arc(0, -160, 14, 0, 6.283);
      ctx.moveTo(-14, -166); ctx.quadraticCurveTo(-20, -140, -16, -122); ctx.lineTo(-4, -126); ctx.lineTo(-6, -150); ctx.closePath();
      ctx.moveTo(-5, -146); ctx.lineTo(5, -146); ctx.lineTo(5, -138); ctx.lineTo(-5, -138); ctx.closePath();
      ctx.moveTo(-17, -138); ctx.quadraticCurveTo(0, -144, 17, -138); ctx.lineTo(15, -96); ctx.lineTo(30, -46); ctx.lineTo(-30, -46); ctx.lineTo(-15, -96); ctx.closePath();
      ctx.roundRect(-13 + sw * 0.5, -50, 11, 50, 5); ctx.roundRect(2 - sw * 0.5, -50, 11, 50, 5);
      ctx.roundRect(-25 - sw * 0.3, -134, 9, 54, 4);
      if (arm > 0.01) { const an = -C.lerp(0.1, 2.6, arm) + Math.sin((o.t || 0) * 6) * 0.25 * arm, ca = Math.cos(an), sa = Math.sin(an); const P = (px, py) => [16 + px * ca - py * sa, -132 + px * sa + py * ca];
        const pts = [P(-4.5, 0), P(4.5, 0), P(4.5, 54), P(-4.5, 54)]; ctx.moveTo(pts[0][0], pts[0][1]); pts.slice(1).forEach(p => ctx.lineTo(p[0], p[1])); ctx.closePath(); }
      else ctx.roundRect(16 + sw * 0.3, -134, 9, 54, 4); };
    if (o.rim) { ctx.save(); ctx.shadowColor = C.rgba(o.rim, o.rimA ?? 0.9); ctx.shadowBlur = 22; ctx.fillStyle = C.rgba(o.rim, o.rimA ?? 0.9); path(); ctx.fill(); ctx.restore(); }
    ctx.save(); ctx.fillStyle = o.fill || "#050506"; if (o.rim) ctx.scale(0.965, 0.985); path(); ctx.fill(); ctx.restore();
    ctx.restore(); };
  // workbench: top surface at y (top edge), from x0 to x1, floor at fy. o.fill, o.rim (top edge light), o.rimA
  R.bench = (ctx, x0, x1, y, fy, o = {}) => { ctx.save(); ctx.fillStyle = o.fill || "#0a0807";
    ctx.fillRect(x0, y, x1 - x0, 24); ctx.fillRect(x0 + 20, y + 24, 22, fy - y - 24); ctx.fillRect(x1 - 42, y + 24, 22, fy - y - 24);
    ctx.fillRect(x0 + 60, y + 24, (x1 - x0) * 0.35, 70);
    if (o.rim) { ctx.strokeStyle = C.rgba(o.rim, o.rimA ?? 0.5); ctx.lineWidth = 2.5; ctx.shadowColor = C.rgba(o.rim, o.rimA ?? 0.5); ctx.shadowBlur = 10; ctx.beginPath(); ctx.moveTo(x0, y + 1); ctx.lineTo(x1, y + 1); ctx.stroke(); }
    ctx.restore(); };
  // desk lamp standing on (x,y) leaning left; returns head [hx,hy]. on 0..1 draws the light cone down to y
  R.lamp = (ctx, x, y, on, o = {}) => { const hx = x - (o.reach || 120), hy = y - (o.tall || 190); ctx.save(); ctx.strokeStyle = o.fill || "#0b0908"; ctx.fillStyle = o.fill || "#0b0908"; ctx.lineWidth = 7; ctx.lineCap = "round";
    ctx.beginPath(); ctx.ellipse(x, y - 4, 34, 8, 0, 0, 6.283); ctx.fill();
    ctx.beginPath(); ctx.moveTo(x, y - 6); ctx.lineTo(x + 18, y - (o.tall || 190) * 0.62); ctx.lineTo(hx + 22, hy - 4); ctx.stroke();
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(0.35); ctx.beginPath(); ctx.moveTo(-34, 22); ctx.lineTo(-18, -16); ctx.lineTo(18, -16); ctx.lineTo(34, 22); ctx.closePath(); ctx.fill(); ctx.restore();
    ctx.restore();
    if (on > 0.01) { C.cone(ctx, hx - 8, hy + 18, y + 6, 40, o.spread || 360, 0.32 * on, 1); C.glow(ctx, hx - 8, hy + 22, 70, [255, 220, 170], 0.7 * on); C.glow(ctx, hx - 20, y, o.pool || 380, [255, 180, 100], 0.32 * on); }
    return [hx, hy]; };
  // small town skyline. o.base (ground y), o.seed, o.fill, o.lit (0..1 windows lit), o.litCol, o.tower (x of church tower), o.towerH, o.time (seconds on tower clock),
  // o.snow (0..1 snow on roofs), o.x0/x1, o.scale, o.face (clock face rgb), o.glow (tower clock glow)
  R.town = (ctx, t, o = {}) => { const r = C.rng(o.seed || 21), base = o.base ?? 760, sc = o.scale || 1, fill = o.fill || "#0a0909", x0 = o.x0 ?? -40, x1 = o.x1 ?? W + 40;
    const lit = o.lit ?? 0.5, lc = o.litCol || [255, 196, 120], tw = o.tower ?? null, wins = [];
    ctx.save(); ctx.fillStyle = fill;
    let x = x0; while (x < x1) { const w = (70 + r() * 110) * sc, hh = (90 + r() * 150) * sc, roof = r(); const yT = base - hh;
      if (tw != null && x < tw + 90 * sc && x + w > tw - 90 * sc) { x += w * 0.6; continue; }
      ctx.fillStyle = fill; ctx.fillRect(x, yT, w + 1, hh + 2);
      ctx.beginPath(); if (roof < 0.6) { ctx.moveTo(x - 6 * sc, yT); ctx.lineTo(x + w / 2, yT - (30 + r() * 40) * sc); ctx.lineTo(x + w + 6 * sc, yT); } else { ctx.moveTo(x - 4 * sc, yT); ctx.lineTo(x + w + 4 * sc, yT); ctx.lineTo(x + w + 4 * sc, yT - 10 * sc); ctx.lineTo(x - 4 * sc, yT - 10 * sc); } ctx.closePath(); ctx.fill();
      if (roof < 0.6 && (o.snow || 0) > 0.01) { ctx.save(); ctx.strokeStyle = C.rgba([225, 232, 245], 0.7 * o.snow); ctx.lineWidth = 5 * sc; ctx.beginPath(); ctx.moveTo(x - 6 * sc, yT); ctx.lineTo(x + w / 2, yT - (30 + 0) * sc); ctx.stroke(); ctx.restore(); }
      if (r() < 0.5) { ctx.fillRect(x + w * 0.7, yT - 50 * sc, 14 * sc, 40 * sc); }
      const cols = Math.max(1, Math.floor(w / (34 * sc))), rows = Math.max(1, Math.floor(hh / (52 * sc)));
      for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) { const q = r(); if (q < 0.55) wins.push([x + (i + 0.5) * w / cols - 7 * sc, yT + 22 * sc + j * 52 * sc, 14 * sc, 20 * sc, r(), r()]); }
      x += w + (r() < 0.3 ? 10 * sc : 0); }
    ctx.globalCompositeOperation = "lighter";
    for (const [wx, wy, ww, wh, q, ph] of wins) { if (q > lit) continue; const fl = 0.85 + 0.15 * Math.sin(t * 0.7 + ph * 9); ctx.fillStyle = C.rgba(lc, 0.75 * fl); ctx.fillRect(wx, wy, ww, wh); }
    ctx.globalCompositeOperation = "source-over";
    if (tw != null) { const th = (o.towerH || 380) * sc, tWd = 110 * sc; ctx.fillStyle = fill;
      ctx.fillRect(tw - tWd / 2, base - th, tWd, th + 2); ctx.beginPath(); ctx.moveTo(tw - tWd / 2 - 10 * sc, base - th); ctx.lineTo(tw, base - th - 150 * sc); ctx.lineTo(tw + tWd / 2 + 10 * sc, base - th); ctx.closePath(); ctx.fill();
      ctx.fillRect(tw - 3 * sc, base - th - 200 * sc, 6 * sc, 60 * sc); ctx.fillRect(tw - 18 * sc, base - th - 186 * sc, 36 * sc, 6 * sc);
      if ((o.snow || 0) > 0.01) { ctx.save(); ctx.strokeStyle = C.rgba([225, 232, 245], 0.7 * o.snow); ctx.lineWidth = 5 * sc; ctx.beginPath(); ctx.moveTo(tw - tWd / 2 - 10 * sc, base - th); ctx.lineTo(tw, base - th - 150 * sc); ctx.lineTo(tw + tWd / 2 + 10 * sc, base - th); ctx.stroke(); ctx.restore(); }
      const hm = R.hms(o.time ?? t, true);
      R.clock(ctx, tw, base - th + 62 * sc, 40 * sc, { h: hm.h, m: hm.m, s: null, face: o.face || [240, 214, 160], glow: o.glow ?? 0.35, case: fill }); }
    ctx.restore(); return wins; };
  // window frame (x,y top-left, w,h). inner(ctx) draws the outside, clipped. o.fill frame colour, o.bars
  R.win = (ctx, x, y, w, h, inner, o = {}) => { ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); inner(ctx); ctx.restore();
    ctx.save(); ctx.fillStyle = o.fill || "#080606"; const b = o.bar || 12; ctx.fillRect(x - b, y - b, w + 2 * b, b); ctx.fillRect(x - b, y + h, w + 2 * b, b * 1.6); ctx.fillRect(x - b, y, b, h); ctx.fillRect(x + w, y, b, h);
    ctx.fillRect(x + w / 2 - b / 3, y, b * 0.66, h); ctx.fillRect(x, y + h * 0.45 - b / 3, w, b * 0.66); ctx.restore(); };
  // steam train facing right, front at (x, y = rail level). s scale, o.cars, o.lit, o.fill, o.rim, o.rimA, o.t (wheels/smoke), o.smoke
  R.train = (ctx, x, y, s, o = {}) => { const fill = o.fill || "#080708", cars = o.cars ?? 3, tt = o.t || 0; ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    const path = () => { ctx.beginPath(); ctx.roundRect(-150, -120, 110, 90, 6); ctx.roundRect(-150, -138, 120, 20, 4); ctx.roundRect(-40, -92, 150, 62, [30, 30, 4, 4]); ctx.rect(70, -142, 26, 54); ctx.rect(62, -150, 42, 12); ctx.moveTo(110, -30); ctx.lineTo(140, -4); ctx.lineTo(110, -4); ctx.closePath(); ctx.rect(-150, -34, 260, 18);
      for (let c = 0; c < cars; c++) { const cx = -170 - (c + 1) * 250; ctx.roundRect(cx, -126, 236, 100, 10); ctx.rect(cx + 236, -50, 20, 8); } };
    rimFill(ctx, o.rim, o.rimA ?? 0, fill, path, 14);
    ctx.fillStyle = fill; const wh = (cx, r) => { ctx.beginPath(); ctx.arc(cx, -14, r, 0, 6.283); ctx.fill(); };
    [-120, -60, 20, 80].forEach(cx => wh(cx, cx < 0 ? 24 : 18)); for (let c = 0; c < cars; c++) { const cx = -170 - (c + 1) * 250; wh(cx + 40, 16); wh(cx + 196, 16); }
    if ((o.lit || 0) > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([255, 205, 140], 0.7 * o.lit);
      ctx.fillRect(-136, -108, 36, 36); for (let c = 0; c < cars; c++) { const cx = -170 - (c + 1) * 250; for (let k = 0; k < 5; k++) ctx.fillRect(cx + 14 + k * 44, -108, 32, 34); } ctx.restore(); }
    if ((o.smoke ?? 1) > 0.01) { const r = C.rng(5); for (let i = 0; i < 9; i++) { const ph = (tt * 0.5 + i / 9) % 1, sx = 83 - ph * 380 * (o.speed ?? 1) + Math.sin(i) * 10, sy = -160 - ph * 160; ctx.fillStyle = C.rgba(o.smokeCol || [120, 120, 130], 0.28 * (1 - ph) * (o.smoke ?? 1)); ctx.beginPath(); ctx.arc(sx, sy, 18 + ph * 60 + r() * 10, 0, 6.283); ctx.fill(); } }
    ctx.restore(); };
  // snow flakes over the whole frame
  R.snow = (ctx, t, a, o = {}) => { if (a <= 0.01) return; const r = C.rng(o.seed || 31), n = o.n || 140, box = o.box || [0, 0, W, H]; ctx.save(); ctx.fillStyle = C.rgba(o.col || [230, 236, 248], 1);
    for (let i = 0; i < n; i++) { const z = 0.4 + r() * 0.9, sp = (30 + r() * 50) * z, x0 = r() * (box[2] - box[0]), y0 = r() * (box[3] - box[1]); const y = box[1] + (y0 + t * sp) % (box[3] - box[1]), x = box[0] + ((x0 + Math.sin(t * 0.6 + i) * 20 * z + t * 12) % (box[2] - box[0]) + (box[2] - box[0])) % (box[2] - box[0]);
      ctx.globalAlpha = a * (0.35 + 0.5 * z); ctx.beginPath(); ctx.arc(x, y, 1.4 + 2.2 * z, 0, 6.283); ctx.fill(); }
    ctx.restore(); };
  // a golden thread of light from (x0,y0) to (x1,y1), drawn up to q (0..1), with a wavy path
  R.thread = (ctx, t, x0, y0, x1, y1, q, a, col = [255, 210, 140]) => { if (a <= 0.01 || q <= 0.001) return; ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round";
    const pt = (k) => [C.lerp(x0, x1, k) + Math.sin(k * 9 + t * 1.5) * 18 * Math.sin(Math.PI * k), C.lerp(y0, y1, k) - Math.sin(Math.PI * k) * 60];
    for (const [lw, al] of [[10, 0.12], [3, 0.7]]) { ctx.strokeStyle = C.rgba(col, al * a); ctx.lineWidth = lw; ctx.beginPath(); for (let i = 0; i <= 60; i++) { const k = q * i / 60, [x, y] = pt(k); if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y); } ctx.stroke(); }
    const [hx, hy] = pt(q); C.glow(ctx, hx, hy, 40, col, 0.8 * a); ctx.restore(); };
  window.REL = R;
})();
