// vert_v4.js · lo inserta gen_vert.py en la página del Short vertical (no se carga solo).
// v4 (2026-12-28): encima de la cámara que trae cada escena, el Short tiene su propia cámara vertical:
//   - empuje lento y continuo, y un acento de zoom suave en cada frase (cambia el encuadre al ritmo de la voz);
//   - la última frase del capítulo (la más fuerte) se acerca un poco más;
//   - pulso de mano muy leve (nunca se ve quieto en el teléfono).
// Y un acabado de cine: brillo (bloom) que hace respirar las luces, bokeh en primer plano que toma el color de la escena,
// gancho que se ilumina palabra por palabra con la voz, subtítulos en bloques cortos con la palabra activa resaltada,
// y transición gancho → cuerpo con un empuje y destello cálido en vez del corte a negro.
// Con CFG.v4 = false todo vuelve a ser exactamente el Short v3.
const V4 = !!CFG.v4;
const hsh1 = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const nz = (x, s) => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return (hsh1(i + s * 57) * (1 - u) + hsh1(i + 1 + s * 57) * u) * 2 - 1; };
const eio = (x) => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const HOOK = CFG.segs.find((s) => s.kind === "hook");
const BEATS = [];
for (const sg of CFG.segs) if (sg.kind !== "hook") for (const c of CAPS) if (c.a >= sg.t0 + 0.6 && c.a < sg.t1 - 0.6) BEATS.push(sg.l0 + (c.a - sg.t0));
const LASTB = BEATS.length ? BEATS[BEATS.length - 1] : 1e9;
const FX = 540, FY = 1120;   // punto fijo del zoom en pantalla (zona del personaje)
function vzoom(L, sg, ls, dur) {
  if (sg.kind === "hook") { const q = clamp((ls - (dur - 0.24)) / 0.24); return 1.03 + 0.08 * eio(ls / Math.max(1, dur)) + 0.12 * q * q; }
  let i = -1; for (let k = 0; k < BEATS.length; k++) if (L >= BEATS[k] - 0.05) i = k;
  const lev = (k) => (k < 0 ? 1.0 : (BEATS[k] >= LASTB ? 1.11 : (k % 2 ? 1.0 : 1.055)));
  const b0 = i < 0 ? sg.l0 : BEATS[i] - 0.05, b1 = i + 1 < BEATS.length ? BEATS[i + 1] : CFG.total;
  const z = lev(i - 1) + (lev(i) - lev(i - 1)) * eio((L - b0) / 0.6) + 0.02 * clamp((L - b0) / Math.max(1, b1 - b0));
  const arrive = HOOK ? 1 - clamp((L - sg.l0) / 0.7) : 0;
  return z + 0.12 * arrive * arrive;
}
function drawWorld(t, noTitles, L, sg, ls, dur) {
  const tx0 = -(cxAt(t) - 540 / SCL) * SCL;
  if (V4) {
    const z = vzoom(L, sg, ls, dur), dx = 6 * nz(L * 0.21, 1) + 3 * nz(L * 0.9, 3), dy = 5 * nz(L * 0.17, 2) + 2.5 * nz(L * 0.8, 4);
    VIEW.s = SCL * z; VIEW.tx = FX + (tx0 - FX) * z + dx; VIEW.ty = FY + (CFG.ty - FY) * z + dy;
  } else { VIEW.s = SCL; VIEW.tx = tx0; VIEW.ty = CFG.ty; }
  let bi = 0;
  for (const s of SC) { if (t < s.start || t >= s.start + s.dur) continue; const lt = t - s.start, b = bufs[bi++ % 2], bctx = b.getContext("2d");
    s.draw(bctx, lt); PROTO.setTransform.call(bctx, 1, 0, 0, 1, 0, 0);
    if (!noTitles) for (const it of s.titles) { const st = titleState(it, lt); if (st) drawTitle(bctx, it, st); }
    let a = s.fin > 0.01 ? clamp(lt / s.fin) : 1; if (s.wout && lt >= s.wout[0]) a *= 1 - clamp((lt - s.wout[0]) / s.wout[1]);
    octx.globalAlpha = a; octx.drawImage(b, 0, 0); octx.globalAlpha = 1; }
}
// ---- brillo (bloom) a 1/4 y 1/8 de resolución: solo las luces pasan (contraste alto), se difuminan y se suman en "screen"
const bc1 = document.createElement("canvas"); bc1.width = 270; bc1.height = 480; const bx1 = bc1.getContext("2d", { willReadFrequently: true });
const bc2 = document.createElement("canvas"); bc2.width = 135; bc2.height = 240; const bx2 = bc2.getContext("2d");
const tint = [255, 200, 140];
function bloom() {
  bx1.globalCompositeOperation = "source-over"; bx1.filter = "none"; bx1.clearRect(0, 0, 270, 480);
  bx1.filter = "brightness(0.82) contrast(3.4) saturate(1.35) blur(4px)"; bx1.drawImage(out, 0, 0, 270, 480); bx1.filter = "none";
  bx2.filter = "none"; bx2.clearRect(0, 0, 135, 240); bx2.filter = "blur(7px)"; bx2.drawImage(bc1, 0, 0, 135, 240); bx2.filter = "none";
  octx.save(); octx.globalCompositeOperation = "screen"; octx.globalAlpha = 0.3; octx.drawImage(bc1, 0, 0, W, H); octx.globalAlpha = 0.34; octx.drawImage(bc2, 0, 0, W, H); octx.restore();
  // color medio de las luces → tiñe el bokeh y el destello (así una escena fría no se llena de puntos naranjas)
  const d = bx2.getImageData(0, 0, 135, 240).data; let r = 0, g = 0, b = 0, n = 0;
  for (let i = 0; i < d.length; i += 4 * 37) { const w = d[i] + d[i + 1] + d[i + 2]; if (w < 60) continue; r += d[i] * w; g += d[i + 1] * w; b += d[i + 2] * w; n += w; }
  if (n > 0) { const m = Math.max(r, g, b) / n || 1, k = 255 / m; tint[0] = Math.min(255, r / n * k); tint[1] = Math.min(255, g / n * k); tint[2] = Math.min(255, b / n * k); }
}
// ---- bokeh: discos grandes y desenfocados muy cerca de la cámara (se mueven más rápido que el mundo: profundidad)
const BK = Array.from({ length: 11 }, (_, i) => ({ x: hsh1(i * 3 + 1), y: hsh1(i * 3 + 2), r: 30 + 85 * hsh1(i * 3 + 3) * hsh1(i * 7 + 5), sp: 0.3 + hsh1(i + 40), ph: hsh1(i + 80) * 6.28 }));
function bokeh(L, t) {
  const camx = cxAt(t) * SCL * 1.4;
  octx.save(); octx.globalCompositeOperation = "screen";
  for (const b of BK) {
    const span = W + 400, x = (((b.x * span - camx + L * 10 * b.sp) % span) + span) % span - 200;
    const y = (((b.y * (H + 400) - L * 7 * b.sp + Math.sin(L * 0.35 * b.sp + b.ph) * 30) % (H + 400)) + H + 400) % (H + 400) - 200;
    const a = (0.035 + 0.04 * Math.sin(L * 0.6 * b.sp + b.ph)) * (b.r > 70 ? 0.7 : 1) * (y > 1250 ? 0.45 : 1); if (a <= 0.004) continue;
    const g = octx.createRadialGradient(x, y, 0, x, y, b.r);
    g.addColorStop(0, `rgba(${tint[0] | 0},${tint[1] | 0},${tint[2] | 0},${a * 0.55})`); g.addColorStop(0.82, `rgba(${tint[0] | 0},${tint[1] | 0},${tint[2] | 0},${a})`);
    g.addColorStop(1, `rgba(${tint[0] | 0},${tint[1] | 0},${tint[2] | 0},0)`);
    octx.fillStyle = g; octx.beginPath(); octx.arc(x, y, b.r, 0, 6.283); octx.fill(); }
  octx.restore();
}
// ---- gancho: la frase completa se ve desde el primer cuadro (tenue) y cada palabra se enciende cuando la voz la dice
function hookText(L, sg, ls, dur) {
  const lines = CFG.hook.split("\n").map((l) => l.trim().split(/\s+/).filter(Boolean)), flat = [].concat(...lines), n = flat.length;
  let wt = (CFG.hookWt || []).map((tt) => sg.l0 + (tt - sg.t0));
  if (wt.length !== n) wt = flat.map((_, i) => sg.l0 + 0.1 + (dur - 0.7) * i / Math.max(1, n));
  let size = 104; octx.save(); octx.font = `italic 400 ${size}px "EB Garamond"`; octx.textBaseline = "middle";
  const sp = () => octx.measureText(" ").width;
  let mw = Math.max(...lines.map((ws) => ws.reduce((s, w) => s + octx.measureText(w).width, 0) + sp() * (ws.length - 1)));
  if (mw > 960) { size = Math.floor(size * 960 / mw); octx.font = `italic 400 ${size}px "EB Garamond"`; }
  const lh = size * 1.1, y0 = 640 - (lines.length - 1) * lh / 2, inK = p3out(clamp(ls / 0.3)), outK = 1 - clamp((ls - (dur - 0.3)) / 0.3);
  let wi = 0;
  lines.forEach((ws, li) => { const tw = ws.reduce((s, w) => s + octx.measureText(w).width, 0) + sp() * (ws.length - 1); let x = 540 - tw / 2; const by = y0 + li * lh + 18 * (1 - inK);
    for (const w of ws) { const ww = octx.measureText(w).width, ts = wt[wi++], k = clamp((L - ts) / 0.2), on = L >= ts, e = p3out(k);
      const a = (0.34 + 0.66 * (on ? e : 0)) * inK * outK, sc = on ? 1 + 0.1 * (1 - e) : 1, cx = x + ww / 2;
      octx.save(); octx.translate(cx, by); octx.scale(sc, sc); octx.globalAlpha = a; octx.textAlign = "center";
      const warm = on && L - ts < 0.5; octx.fillStyle = warm ? "#ffe0b0" : "#f4efe6";
      octx.shadowColor = warm ? "rgba(255,190,120,0.55)" : "rgba(255,220,180,0.2)"; octx.shadowBlur = warm ? 50 : 36; octx.fillText(w, 0, 0);
      octx.shadowColor = "rgba(0,0,0,0.85)"; octx.shadowBlur = 28; octx.fillText(w, 0, 0); octx.shadowColor = "transparent"; octx.fillText(w, 0, 0);
      octx.restore(); x += ww + sp(); } });
  octx.restore();
}
// ---- subtítulos v4: bloques de pocas palabras, la palabra que se está diciendo resalta (crece un poco y se calienta)
const CAP2_Y = 1440, CAP2_SIZE = 64, CAP2_LH = 80, CAP2_MAXW = 960;
function caption4(t) {
  const c = CHUNKS.find((c) => t >= c.s && t < c.e); if (!c) return;
  const kin = p3out(clamp((t - c.s) / 0.14));
  octx.save(); octx.font = `800 ${CAP2_SIZE}px Inter`; octx.textBaseline = "middle"; octx.textAlign = "center"; octx.lineJoin = "round";
  const sp = octx.measureText(" ").width, lines = [[]]; let lw = 0;
  c.w.forEach((w, i) => { const ww = octx.measureText(w).width, add = (lines[lines.length - 1].length ? sp : 0) + ww;
    if (lw + add > CAP2_MAXW && lines[lines.length - 1].length) { lines.push([]); lw = 0; } const Ln = lines[lines.length - 1]; Ln.push([w, ww, i]); lw += (Ln.length > 1 ? sp : 0) + ww; });
  const y0 = CAP2_Y - (lines.length - 1) * CAP2_LH / 2 + 12 * (1 - kin);
  lines.forEach((Ln, li) => { const tw = Ln.reduce((s, [, ww]) => s + ww, 0) + sp * (Ln.length - 1); let x = 540 - tw / 2; const by = y0 + li * CAP2_LH;
    for (const [w, ww, i] of Ln) { const ts = c.wt[i], on = t >= ts - 0.03, k = p3out(clamp((t - ts) / 0.16)), sc = on ? 1 + 0.1 * (1 - k) : 1;
      octx.save(); octx.translate(x + ww / 2, by); octx.scale(sc, sc); octx.globalAlpha = kin * (on ? 1 : 0.55);
      octx.strokeStyle = "rgba(0,0,0,0.55)"; octx.lineWidth = 9; octx.strokeText(w, 0, 0);
      octx.shadowColor = "rgba(0,0,0,0.9)"; octx.shadowBlur = 16; octx.shadowOffsetY = 3;
      octx.fillStyle = on && t - ts < 0.45 ? "#ffd49a" : "#ffffff"; octx.fillText(w, 0, 0); octx.restore(); x += ww + sp; } });
  octx.restore();
}
// ---- un cuadro del Short (tiempo local L)
window.renderFrame = function (L) {
  octx.setTransform(1, 0, 0, 1, 0, 0); octx.globalAlpha = 1; octx.globalCompositeOperation = "source-over"; octx.fillStyle = "#000"; octx.fillRect(0, 0, W, H);
  let sg = CFG.segs[0]; for (const s of CFG.segs) if (L >= s.l0) sg = s;
  const t = sg.t0 + (L - sg.l0), ls = L - sg.l0, dur = sg.t1 - sg.t0;
  drawWorld(t, sg.kind === "hook", L, sg, ls, dur);
  if (V4) bloom();
  vignette();
  if (V4) bokeh(L, t);
  if (sg.kind === "hook") {
    if (V4) { const g = octx.createRadialGradient(540, 660, 80, 540, 660, 760); g.addColorStop(0, "rgba(0,0,0,0.42)"); g.addColorStop(1, "rgba(0,0,0,0.12)"); octx.fillStyle = g; octx.fillRect(0, 0, W, H);
      hookText(L, sg, ls, dur); }
    else { octx.save(); octx.fillStyle = `rgba(0,0,0,${0.28})`; octx.fillRect(0, 0, W, H); octx.restore();
      const k = p3out(clamp(ls / 0.45)), o = 1 - clamp((ls - (dur - 0.35)) / 0.35);
      serif(octx, CFG.hook.split("\n"), 104, 640, k * o, 24 * (1 - k), 10 * (1 - k)); }
  } else { if (V4) caption4(t); else caption(t); }
  // marca arriba y cierre
  kick(octx, CFG.brand, 175, 0.62, 24);
  if (CFG.end) { const e0 = CFG.total - 3.6, k = clamp((L - e0) / 0.6); if (k > 0) kick(octx, CFG.end.toUpperCase(), 800, 0.92 * k, 30); }
  // cortes
  for (const s of CFG.segs) { if (s.l0 <= 0) continue; const d = L - s.l0;
    if (V4) { const a = d < 0 ? (d > -0.22 ? Math.pow((d + 0.22) / 0.22, 2) * 0.6 : 0) : (d < 0.35 ? 0.6 * (1 - d / 0.35) : 0);
      if (a > 0.005) { octx.save(); octx.globalCompositeOperation = "screen"; octx.fillStyle = `rgba(${Math.min(255, tint[0] * 0.5 + 128) | 0},${Math.min(255, tint[1] * 0.5 + 118) | 0},${Math.min(255, tint[2] * 0.5 + 100) | 0},${a})`; octx.fillRect(0, 0, W, H); octx.restore(); } }
    else if (Math.abs(d) < 0.18) { octx.fillStyle = `rgba(0,0,0,${(1 - Math.abs(d) / 0.18) * 0.85})`; octx.fillRect(0, 0, W, H); } }
  const fo = clamp((L - (CFG.total - 0.8)) / 0.8); if (fo > 0) { octx.fillStyle = `rgba(0,0,0,${fo})`; octx.fillRect(0, 0, W, H); }
  grain(L);
};
