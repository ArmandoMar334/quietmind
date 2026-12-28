"""gen_vert.py · Short vertical nativo 1080x1920 desde el MISMO scenes.py de un largo.
En vez de recortar un cuadro de 1080x1080 del video horizontal ya renderizado (make_shorts.py), dibuja la escena directo
en vertical: la escena llena la pantalla (ventana 9:16 del mundo de 1920x1080, ampliada x1.78 y dibujada a resolución
completa, no reescalada), con títulos, subtítulos y grano dibujados a 1080x1920.
Además arma el Short con un gancho al inicio: un tramo del final del capítulo (la frase más fuerte) va primero,
con la frase en grande, y luego el capítulo desde su primera frase con contenido (sin "La primera lección: ...").
Uso: python3 gen_vert.py PROYECTO SCENES.py SHORT.json [SALIDA.html]   ->  PROYECTO/vert.html por defecto
     (render: node render_flat.cjs PROYECTO 0 DUR out.mp4 --html vert.html; lo llama make_shorts.py)
SHORT.json: {"segs": [[t0, t1, "hook"], [t0, t1, "body"]], "hook": "línea 1\nlínea 2", "cx": [[t_abs, x_mundo], ...],
             "ty": -140, "end": "texto final", "fps": 30}
"""
import os, re, json, sys
P = os.path.abspath(sys.argv[1]); SCENES = os.path.abspath(sys.argv[2]); CFG = json.load(open(sys.argv[3]))
OUTNAME = sys.argv[4] if len(sys.argv) > 4 else 'vert.html'
FPS = int(CFG.get('fps', 30)); W, H = 1080, 1920
exec(open(SCENES).read())
TOTAL = _T['total']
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
      ctx.fillStyle = "#000"; ctx.fillRect(-400, -400, 2720, 1880);
      ctx.save();
{draw}
      ctx.restore(); ctx.setTransform(1, 0, 0, 1, 0, 0); }} }}""")

caps = []
for i, (a, b, t) in enumerate(CUES):
    s = max(0.0, a - 0.08)
    nxt = CUES[i + 1][0] - 0.1 if i + 1 < len(CUES) else TOTAL
    e = min(b + 0.4, nxt)
    if e <= s + 0.3: e = b + 0.3
    n = len(t.split())
    caps.append(dict(s=round(s, 2), e=round(e, 3), a=round(a, 2), stag=round(max(0.05, (b - a) / n), 3), init=0.35, words=t.split()))

# ---- v4 (2026-12-28): subtítulos en bloques cortos (máx. ~5 palabras / 2 líneas) con la palabra activa resaltada,
# y tiempos por palabra pesados por su largo (las palabras largas tardan más en decirse).
V4 = bool(CFG.get('v4', os.environ.get('QM_V3') != '1'))
PUNCT = re.compile(r'[,.;:?!…»”"]$')
def word_times(a, b, words):
    w = [len(x) + 2.5 for x in words]; tot = sum(w) or 1; out = []; acc = 0.0
    for x in w: out.append(round(a + (b - a) * acc / tot, 3)); acc += x
    return out
chunks = []
for i, (a, b, t) in enumerate(CUES):
    words = t.split(); wt = word_times(a, b, words)
    nxt = CUES[i + 1][0] - 0.05 if i + 1 < len(CUES) else TOTAL
    groups, cur = [], []
    for k, wd in enumerate(words):
        cand = cur + [k]; txt = ' '.join(words[j] for j in cand)
        if cur and (len(txt) > 22 or len(cand) > 5): groups.append(cur); cand = [k]
        cur = cand
        if PUNCT.search(wd) and len(cur) >= 2 and k < len(words) - 1: groups.append(cur); cur = []
    if cur:
        if groups and len(cur) == 1 and len(' '.join(words[j] for j in groups[-1] + cur)) <= 26: groups[-1] += cur
        else: groups.append(cur)
    for gi, g in enumerate(groups):
        s = wt[g[0]] - 0.1
        e = (wt[groups[gi + 1][0]] - 0.1) if gi + 1 < len(groups) else min(b + 0.35, nxt)
        chunks.append(dict(s=round(max(0.0, s), 3), e=round(max(e, s + 0.25), 3), w=[words[j] for j in g], wt=[wt[j] for j in g],
                           last=(gi == len(groups) - 1 and i + 1 < len(CUES) and CUES[i + 1][0] - b > 0.6)))

segs = []; acc = 0.0
for t0, t1, kind in CFG['segs']:
    segs.append(dict(l0=round(acc, 3), t0=t0, t1=t1, kind=kind)); acc += t1 - t0
SHORT_T = round(acc, 3)
# tiempos (absolutos) de cada palabra del gancho, para iluminarlas al ritmo de la voz
hook_wt = []
for t0, t1, kind in CFG['segs']:
    if kind != 'hook': continue
    for c in chunks:
        for wd, tt in zip(c['w'], c['wt']):
            if t0 - 0.05 <= tt <= t1: hook_wt.append(tt)
cfg = dict(segs=segs, total=SHORT_T, hook=CFG.get('hook', ''), cx=CFG.get('cx', [[0, 960]]), ty=CFG.get('ty', -140), end=CFG.get('end', ''),
           brand=CFG.get('brand', 'Q U I E T   M I N D'), v4=V4, hookWt=hook_wt)

V4JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vert_v4.js')).read()
html = f"""<!doctype html><html lang="es"><head><meta charset="UTF-8" />
<script src="assets/cine.js"></script><script src="assets/cine_v2.js"></script>
<style>html,body{{margin:0;background:#000}} canvas{{display:block}}</style></head><body>
<canvas id="out" width="{W}" height="{H}"></canvas>
<script>
const FPS = {FPS}, W = {W}, H = {H}, SCL = H / 1080;
const CFG = {json.dumps(cfg, ensure_ascii=False)};
const SC = [
{(','+chr(10)).join(scenes_js)}
];
const CAPS = {json.dumps(caps, ensure_ascii=False)};
const CHUNKS = {json.dumps(chunks, ensure_ascii=False)};
const out = document.getElementById("out"), octx = out.getContext("2d");
const clamp = (x) => Math.max(0, Math.min(1, x));
const p3out = (x) => 1 - Math.pow(1 - x, 4), p1out = (x) => 1 - Math.pow(1 - x, 2);
// ---- lienzo de escena "vertical": el código de la escena sigue pensando en 1920x1080, pero cada transformación se
// multiplica por SCL y se corre a la ventana 9:16 elegida (VIEW.tx, VIEW.ty). Se dibuja a resolución completa.
const VIEW = {{ tx: 0, ty: CFG.ty, s: SCL }};
const PROTO = CanvasRenderingContext2D.prototype, FD = Object.getOwnPropertyDescriptor(PROTO, "filter");
function mkScene() {{
  const c = document.createElement("canvas"); c.width = W; c.height = H; const x = c.getContext("2d");
  x.setTransform = function (a, b, cc, d, e, f) {{ if (typeof a === "object") {{ const m = a; a = m.a; b = m.b; cc = m.c; d = m.d; e = m.e; f = m.f; }}
    const k = VIEW.s; PROTO.setTransform.call(this, k * a, k * b, k * cc, k * d, k * e + VIEW.tx, k * f + VIEW.ty); }};
  x.resetTransform = function () {{ this.setTransform(1, 0, 0, 1, 0, 0); }};
  x.realTransform = function () {{ return PROTO.getTransform.call(this); }};
  // textos de la escena (fechas, rótulos): si en vertical quedan más anchos que la pantalla, se encogen para caber
  x.fillText = function (txt, tx, ty, mw) {{ const m = PROTO.getTransform.call(this), sc = Math.hypot(m.a, m.b), w = this.measureText(txt).width * sc;
    if (w <= 1000) return mw === undefined ? PROTO.fillText.call(this, txt, tx, ty) : PROTO.fillText.call(this, txt, tx, ty, mw);
    const k = 1000 / w; PROTO.save.call(this); PROTO.translate.call(this, tx, ty); PROTO.scale.call(this, k, k); PROTO.fillText.call(this, txt, 0, 0); PROTO.restore.call(this); }};
  x.getTransform = function () {{ const m = PROTO.getTransform.call(this), k = VIEW.s; return new DOMMatrix([m.a / k, m.b / k, m.c / k, m.d / k, (m.e - VIEW.tx) / k, (m.f - VIEW.ty) / k]); }};
  Object.defineProperty(x, "filter", {{ get() {{ return FD.get.call(this); }}, set(v) {{ FD.set.call(this, String(v).replace(/blur\\(([\\d.]+)px\\)/g, (_, n) => `blur(${{(+n * VIEW.s).toFixed(2)}}px)`)); }} }});
  return c;
}}
const bufs = [mkScene(), mkScene()];
function cxAt(t) {{ const k = CFG.cx; if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) {{ const q = (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0]), e = q * q * (3 - 2 * q); return k[i - 1][1] + (k[i][1] - k[i - 1][1]) * e; }} return k[k.length - 1][1]; }}
// ---- títulos de la escena, re-acomodados para vertical
function titleState(it, T) {{
  if (T < it.tin) return null; let op, y, bl;
  if (it.kind === "title") {{ const k = p3out(clamp((T - it.tin) / 0.9)); op = k; y = 20 * (1 - k); bl = 14 * (1 - k); }} else {{ op = clamp((T - it.tin) / 1.0); y = 0; bl = 0; }}
  if (it.tout != null && T >= it.tout) {{ const k = p1out(clamp((T - it.tout) / it.dout)); op *= 1 - k; if (it.kind === "title") bl = bl + 10 * k; }}
  return op > 0.003 ? [op, y, bl] : null;
}}
function serif(ctx, lines, size, cy, op, y, bl, color) {{
  ctx.save(); ctx.globalAlpha = op; if (bl > 0.25) ctx.filter = `blur(${{bl.toFixed(2)}}px)`; ctx.textAlign = "center"; ctx.textBaseline = "middle";
  ctx.font = `italic 400 ${{size}}px "EB Garamond"`; let mw = Math.max(...lines.map((l) => ctx.measureText(l).width));
  if (mw > 960) {{ size = Math.floor(size * 960 / mw); ctx.font = `italic 400 ${{size}}px "EB Garamond"`; }}
  const lh = size * 1.08, y0 = cy - (lines.length - 1) * lh / 2 + y;
  lines.forEach((ln, i) => {{ const by = y0 + i * lh; ctx.fillStyle = color || "#f4efe6";
    ctx.shadowColor = "rgba(255,220,180,0.25)"; ctx.shadowBlur = 40; ctx.fillText(ln, 540, by);
    ctx.shadowColor = "rgba(0,0,0,0.85)"; ctx.shadowBlur = 30; ctx.fillText(ln, 540, by); ctx.shadowColor = "transparent"; ctx.fillText(ln, 540, by); }});
  ctx.restore();
}}
function kick(ctx, txt, cy, op, size) {{ ctx.save(); ctx.globalAlpha = op; ctx.textAlign = "center"; ctx.textBaseline = "middle"; size = size || 30;
  ctx.font = `700 ${{size}}px Inter`; ctx.letterSpacing = `${{(size * 0.34).toFixed(1)}}px`;
  const kw = ctx.measureText(txt).width; if (kw > 1000) {{ size = Math.max(14, Math.floor(size * 1000 / kw)); ctx.font = `700 ${{size}}px Inter`; ctx.letterSpacing = `${{(size * 0.34).toFixed(1)}}px`; }}
  ctx.shadowColor = "rgba(0,0,0,0.8)"; ctx.shadowBlur = 12;
  ctx.fillStyle = "rgba(255,255,255,0.82)"; ctx.fillText(txt, 540 + size * 0.17, cy); ctx.restore(); }}
function drawTitle(ctx, it, st) {{
  const [op, y, bl] = st;
  if (it.kind === "title") serif(ctx, it.lines, Math.round(it.size * 1.15), 470 + (it.top - 110) * 1.4, op, y, bl, it.color);
  else kick(ctx, it.lines.join(" "), 330, op);
}}
// ---- grano
const gcv = document.createElement("canvas"); gcv.width = 540; gcv.height = 960; const gctx = gcv.getContext("2d");
const tile = document.createElement("canvas"); tile.width = tile.height = 192; {{ const tc = tile.getContext("2d"), img = tc.createImageData(192, 192), r = CINE.rng(99);
  for (let i = 0; i < img.data.length; i += 4) {{ const v = Math.floor(r() * 255); img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; }} tc.putImageData(img, 0, 0); }}
const gpat = gctx.createPattern(tile, "repeat");
function grain(t) {{ const f = Math.floor(t * FPS + 1e-6), rr = CINE.rng(f * 7919 + 13);
  gctx.setTransform(1, 0, 0, 1, 0, 0); gctx.clearRect(0, 0, 540, 960); gctx.globalAlpha = 0.05; gctx.translate(-Math.floor(rr() * 192), -Math.floor(rr() * 192)); gctx.fillStyle = gpat; gctx.fillRect(0, 0, 540 + 192, 960 + 192);
  octx.drawImage(gcv, 0, 0, W, H); }}
function vignette() {{ const g = octx.createRadialGradient(540, 860, 300, 540, 900, 1250); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(0,0,0,0.72)");
  octx.fillStyle = g; octx.fillRect(0, 0, W, H); }}
// ---- subtítulos (palabra por palabra), en la franja vertical segura
const CAP_Y = 1430, CAP_SIZE = 58, CAP_LH = 72, CAP_MAXW = 900;
function caption(t) {{
  const c = CAPS.find((c) => t >= c.s && t < c.e); if (!c) return;
  octx.save(); octx.font = `700 ${{CAP_SIZE}}px Inter`; octx.textBaseline = "middle"; octx.fillStyle = "#fff";
  const sp = octx.measureText(" ").width, lines = [[]]; let lw = 0;
  c.words.forEach((w, i) => {{ const ww = octx.measureText(w).width, add = (lines[lines.length - 1].length ? sp : 0) + ww;
    if (lw + add > CAP_MAXW && lines[lines.length - 1].length) {{ lines.push([]); lw = 0; }} const L = lines[lines.length - 1]; L.push([w, ww, i]); lw += (L.length > 1 ? sp : 0) + ww; }});
  lines.forEach((L, li) => {{ const tw = L.reduce((s, [, ww]) => s + ww, 0) + sp * (L.length - 1); let x = 540 - tw / 2; const by = CAP_Y + li * CAP_LH;
    for (const [w, ww, i] of L) {{ const ts = c.a + i * c.stag, k = clamp((t - ts) / 0.12), op = t < ts ? c.init : c.init + (1 - c.init) * k;
      octx.globalAlpha = op; octx.fillStyle = k >= 1 && t - ts < 0.35 ? "#ffe2b8" : "#fff";
      octx.shadowColor = "rgba(0,0,0,0.95)"; octx.shadowBlur = 18; octx.shadowOffsetY = 3; octx.fillText(w, x, by);
      octx.shadowColor = "rgba(0,0,0,0.85)"; octx.shadowBlur = 5; octx.shadowOffsetY = 0; octx.fillText(w, x, by); x += ww + sp; }} }});
  octx.restore();
}}
{V4JS}
// ---- codificación (igual que gen_flat)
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
window.SHORT_T = CFG.total;
</script></body></html>
"""
open(os.path.join(P, OUTNAME), 'w').write(html.replace('</style>', """
@font-face { font-family: "EB Garamond"; font-style: italic; font-weight: 400; src: url(assets/fonts/ebg-italic.woff2) format("woff2"); }
@font-face { font-family: "Inter"; font-style: normal; font-weight: 700; src: url(assets/fonts/inter-700.woff2) format("woff2"); }
</style>""", 1))
print(OUTNAME, '(vertical) ok ·', len(S), 'escenas · Short de', SHORT_T, 's')
