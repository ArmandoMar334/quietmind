"""gen_flat.py · genera PROYECTO/flat.html para render_flat.cjs (render rápido, sin capturas de pantalla).
Lee el MISMO scenes.py que gen_h.py / gen_h_v2.py (lista S, CUES, títulos en markup/js) y lo dibuja todo en un solo lienzo:
escenas (con sus cruces), títulos (EB Garamond itálica con entrada blur/y/opacidad), kicker, grano, viñeta y subtítulos palabra por palabra.
Uso: python3 gen_flat.py PROYECTO SCENES.py TOTAL [FPS]
Necesita en PROYECTO/assets: cine.js (+ cine_v2.js si el scenes usa window.V2) y las fuentes fonts/ebg-italic.woff2, fonts/inter-700.woff2."""
import os, re, json, sys, shutil
P = os.path.abspath(sys.argv[1]); SCENES = os.path.abspath(sys.argv[2]); TOTAL = float(sys.argv[3]); FPS = int(sys.argv[4]) if len(sys.argv) > 4 else 30
W, H = 1920, 1080
exec(open(SCENES).read())

def parse_titles(markup, js):
    """Convierte el markup/js de títulos que arma el scenes.py en datos."""
    items = {}
    for m in re.finditer(r'<div id="([\w-]+)" class="(title|kick) hbt" style="([^"]*)">(.*?)</div>', markup):
        iid, cls, sty, txt = m.groups()
        fs = re.search(r'font-size:\s*(\d+)px', sty); col = re.search(r'color:\s*(#[0-9a-fA-F]{3,6})', sty); top = re.search(r'top:\s*(\d+)px', sty)
        items[iid] = dict(kind=cls, size=int(fs.group(1)) if fs else 30, color=col.group(1) if col else ('#f4efe6' if cls == 'title' else None),
                          top=int(top.group(1)) if top else 110, lines=txt.split('<br>'), tin=None, tout=None, dout=0.5)
    for m in re.finditer(r'tl\.fromTo\("#([\w-]+)",.*?\},\s*([\d.]+)\);', js):
        if m.group(1) in items: items[m.group(1)]['tin'] = float(m.group(2))
    for m in re.finditer(r'tl\.to\("#([\w-]+)",\s*\{[^}]*duration:\s*([\d.]+)[^}]*\},\s*([\d.]+)\);', js):
        if m.group(1) in items: items[m.group(1)]['tout'] = float(m.group(3)); items[m.group(1)]['dout'] = float(m.group(2))
    wrap = re.search(r'tl\.to\(S\("#[\w-]+-wrap"\),\s*\{\s*opacity:\s*0,\s*duration:\s*([\d.]+)[^}]*\},\s*([\d.]+)\);', js)
    return [v for v in items.values() if v['tin'] is not None], ([float(wrap.group(2)), float(wrap.group(1))] if wrap else None)

scenes_js = []
for (cid, st, du, fin, markup, draw, extra) in S:
    titles, wout = parse_titles(markup, extra)
    scenes_js.append(f"""  {{ id: {json.dumps(cid)}, start: {st}, dur: {du}, fin: {fin}, wout: {json.dumps(wout)}, titles: {json.dumps(titles, ensure_ascii=False)},
    draw: function (ctx, t) {{ const C = window.CINE, DUR = {du};
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.filter = "none"; ctx.globalAlpha = 1; ctx.globalCompositeOperation = "source-over";
      ctx.fillStyle = "#000"; ctx.fillRect(0, 0, C.W, C.H);
      ctx.save();
{draw}
      ctx.restore(); ctx.setTransform(1, 0, 0, 1, 0, 0); C.vignette(ctx, 0.8); }} }}""")

caps = []
for i, (a, b, t) in enumerate(CUES):
    s = max(0.0, a - 0.08)
    nxt = CUES[i + 1][0] - 0.1 if i + 1 < len(CUES) else TOTAL
    e = min(TOTAL - 2.2, b + 2.5) if i + 1 == len(CUES) else min(b + 0.4, nxt)
    if e <= s + 0.3: e = TOTAL
    n = len(t.split())
    caps.append(dict(s=round(s, 2), e=round(e, 3), a=round(a, 2), stag=round(max(0.05, (b - a) / n), 3), init=1 if i == 0 else 0.25, words=t.split()))

v2 = '<script src="assets/cine_v2.js"></script>' if os.path.exists(P + '/assets/cine_v2.js') else ''
html = f"""<!doctype html><html lang="es"><head><meta charset="UTF-8" />
<script src="assets/cine.js"></script>{v2}
<style>html,body{{margin:0;background:#000}} canvas{{display:block}}</style></head><body>
<canvas id="out" width="{W}" height="{H}"></canvas>
<script>
const FPS = {FPS}, TOTAL = {TOTAL}, W = {W}, H = {H};
const SC = [
{(','+chr(10)).join(scenes_js)}
];
const CAPS = {json.dumps(caps, ensure_ascii=False)};
const out = document.getElementById("out"), octx = out.getContext("2d");
const mk = () => {{ const c = document.createElement("canvas"); c.width = W; c.height = H; return c; }};
const bufs = [mk(), mk()];
// ---- utilidades de animación (mismas curvas que GSAP)
const clamp = (x) => Math.max(0, Math.min(1, x));
const p3out = (x) => 1 - Math.pow(1 - x, 4);   // power3.out
const p1out = (x) => 1 - Math.pow(1 - x, 2);   // power1.out (default de gsap)
function titleState(it, T) {{
  if (T < it.tin) return null;
  let op, y, bl;
  if (it.kind === "title") {{ const k = p3out(clamp((T - it.tin) / 0.9)); op = k; y = 20 * (1 - k); bl = 14 * (1 - k); }}
  else {{ op = clamp((T - it.tin) / 1.0); y = 0; bl = 0; }}
  if (it.tout != null && T >= it.tout) {{ const k = p1out(clamp((T - it.tout) / it.dout)); op *= 1 - k; if (it.kind === "title") bl = bl + 10 * k; }}
  return op > 0.003 ? [op, y, bl] : null;
}}
function drawTitle(ctx, it, st) {{
  const [op, y, bl] = st; ctx.save(); ctx.globalAlpha = op; if (bl > 0.25) ctx.filter = `blur(${{bl.toFixed(2)}}px)`;
  ctx.textAlign = "center"; ctx.textBaseline = "alphabetic";
  if (it.kind === "title") {{
    ctx.font = `italic 400 ${{it.size}}px "EB Garamond"`; const m = ctx.measureText("Hg"), fa = m.fontBoundingBoxAscent, fd = m.fontBoundingBoxDescent;
    it.lines.forEach((ln, i) => {{ const by = it.top + y + i * it.size + (it.size - (fa + fd)) / 2 + fa;
      ctx.fillStyle = it.color; ctx.shadowColor = "rgba(255,220,180,0.2)"; ctx.shadowBlur = 40; ctx.fillText(ln, 960, by);
      ctx.shadowColor = "rgba(0,0,0,0.8)"; ctx.shadowBlur = 30; ctx.fillText(ln, 960, by); ctx.shadowColor = "transparent"; ctx.fillText(ln, 960, by); }});
  }} else {{
    ctx.font = `700 30px Inter`; ctx.letterSpacing = "10.2px"; const m = ctx.measureText("Q"), fa = m.fontBoundingBoxAscent, fd = m.fontBoundingBoxDescent;
    ctx.fillStyle = "rgba(255,255,255,0.78)"; ctx.fillText(it.lines.join(" "), 960 + 5.1, it.top + (36 - (fa + fd)) / 2 + fa);
  }}
  ctx.restore();
}}
// ---- grano (igual que gen_h: patrón 192 px, alfa 0.045, cambia cada cuadro)
const gcv = document.createElement("canvas"); gcv.width = 960; gcv.height = 540; const gctx = gcv.getContext("2d");
const tile = document.createElement("canvas"); tile.width = tile.height = 192; {{ const tc = tile.getContext("2d"), img = tc.createImageData(192, 192), r = CINE.rng(99);
  for (let i = 0; i < img.data.length; i += 4) {{ const v = Math.floor(r() * 255); img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; }} tc.putImageData(img, 0, 0); }}
const gpat = gctx.createPattern(tile, "repeat");
function grain(t) {{ const f = Math.floor(t * FPS + 1e-6), rr = CINE.rng(f * 7919 + 13);
  gctx.setTransform(1, 0, 0, 1, 0, 0); gctx.clearRect(0, 0, 960, 540); gctx.globalAlpha = 0.045; gctx.translate(-Math.floor(rr() * 192), -Math.floor(rr() * 192)); gctx.fillStyle = gpat; gctx.fillRect(0, 0, 960 + 192, 540 + 192);
  octx.drawImage(gcv, 0, 0, W, H); }}
// ---- subtítulos
function caption(t) {{
  const c = CAPS.find((c) => t >= c.s && t < c.e); if (!c) return;
  octx.save(); octx.font = "700 44px Inter"; octx.textBaseline = "alphabetic"; octx.fillStyle = "#fff";
  const sp = octx.measureText(" ").width, lines = [[]]; let lw = 0;
  c.words.forEach((w, i) => {{ const ww = octx.measureText(w).width, add = (lines[lines.length - 1].length ? sp : 0) + ww;
    if (lw + add > 980 && lines[lines.length - 1].length) {{ lines.push([]); lw = 0; }} const L = lines[lines.length - 1]; L.push([w, ww, i]); lw += (L.length > 1 ? sp : 0) + ww; }});
  const m = octx.measureText("Hg"), fa = m.fontBoundingBoxAscent, fd = m.fontBoundingBoxDescent, lh = 52.8;
  lines.forEach((L, li) => {{ const tw = L.reduce((s, [, ww]) => s + ww, 0) + sp * (L.length - 1); let x = 960 - tw / 2; const by = 905 + li * lh + (lh - (fa + fd)) / 2 + fa;
    for (const [w, ww, i] of L) {{ const ts = c.a + i * c.stag, op = t < ts ? c.init : c.init + (1 - c.init) * clamp((t - ts) / 0.12);
      octx.globalAlpha = op; octx.shadowColor = "rgba(0,0,0,0.9)"; octx.shadowBlur = 16; octx.shadowOffsetY = 2; octx.fillText(w, x, by);
      octx.shadowColor = "rgba(0,0,0,0.8)"; octx.shadowBlur = 4; octx.shadowOffsetY = 0; octx.fillText(w, x, by); x += ww + sp; }} }});
  octx.restore();
}}
// ---- un cuadro completo
window.renderFrame = function (t) {{
  octx.setTransform(1, 0, 0, 1, 0, 0); octx.globalAlpha = 1; octx.fillStyle = "#000"; octx.fillRect(0, 0, W, H);
  let bi = 0;
  for (const s of SC) {{ if (t < s.start || t >= s.start + s.dur) continue; const lt = t - s.start, b = bufs[bi++ % 2], bctx = b.getContext("2d");
    s.draw(bctx, lt); bctx.setTransform(1, 0, 0, 1, 0, 0);
    for (const it of s.titles) {{ const st = titleState(it, lt); if (st) drawTitle(bctx, it, st); }}
    let a = s.fin > 0.01 ? clamp(lt / s.fin) : 1; if (s.wout && lt >= s.wout[0]) a *= 1 - clamp((lt - s.wout[0]) / s.wout[1]);
    octx.globalAlpha = a; octx.drawImage(b, 0, 0); octx.globalAlpha = 1; }}
  grain(t); caption(t);
}};
// ---- codificación en el navegador (WebCodecs, H.264 Annex B)
let enc = null, pending = [], nFrames = 0;
window.startEncoder = async function (bitrate, gop) {{
  await document.fonts.load('italic 400 40px "EB Garamond"'); await document.fonts.load('700 40px Inter');
  enc = new VideoEncoder({{ output: (ch) => {{ const u = new Uint8Array(ch.byteLength); ch.copyTo(u); pending.push(u); }}, error: (e) => {{ window.__encErr = String(e); }} }});
  enc.configure({{ codec: "avc1.640028", width: W, height: H, bitrate: bitrate, bitrateMode: "variable", framerate: FPS, latencyMode: "quality", avc: {{ format: "annexb" }} }});
  window.__gop = gop; return true;
}};
const b64 = (u) => {{ let s = ""; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(s); }};
function drain() {{ let n = 0; for (const u of pending) n += u.length; const all = new Uint8Array(n); let o = 0; for (const u of pending) {{ all.set(u, o); o += u.length; }} pending = []; return b64(all); }}
window.renderSpan = async function (f0, f1) {{
  for (let f = f0; f < f1; f++) {{ window.renderFrame(f / FPS);
    const vf = new VideoFrame(out, {{ timestamp: Math.round(nFrames * 1e6 / FPS), duration: Math.round(1e6 / FPS) }}); enc.encode(vf, {{ keyFrame: nFrames % window.__gop === 0 }}); vf.close(); nFrames++;
    while (enc.encodeQueueSize > 3) await new Promise((r) => setTimeout(r, 2)); }}
  return drain();
}};
window.finishEncoder = async function () {{ await enc.flush(); enc.close(); return drain(); }};
</script></body></html>
"""
os.makedirs(P + '/assets/fonts', exist_ok=True)
open(P + '/flat.html', 'w').write(html.replace('</style>', '''
@font-face { font-family: "EB Garamond"; font-style: italic; font-weight: 400; src: url(assets/fonts/ebg-italic.woff2) format("woff2"); }
@font-face { font-family: "Inter"; font-style: normal; font-weight: 700; src: url(assets/fonts/inter-700.woff2) format("woff2"); }
</style>''', 1))
print('flat.html ok', len(S), 'escenas,', len(CUES), 'subtítulos')
