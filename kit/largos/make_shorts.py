#!/usr/bin/env python3
"""Shorts verticales (1080x1920) de cada capítulo de un video largo de Quiet Mind.

Uso:
  python3 make_shorts.py PROYECTO VIDEO_LARGO.mp4 SALIDA_DIR CAPS [--fps 30] [--offset N] [--label "Texto"]
                                                                [--solo-video] [--recorte]
  CAPS: capítulos, ej. "1,2,3,4,5,6"

Desde el 2026-12-22 (v3, aprobado por Armando) cada Short se DIBUJA en vertical nativo desde el mismo scenes.py
del largo (gen_vert.py + render_flat.cjs): la escena llena la pantalla, y el Short abre con un GANCHO (la frase más
fuerte del capítulo, en grande, con su misma voz) y luego el capítulo desde su primera frase con contenido
(sin "La primera lección: …"). Cierra con "Envíaselo a quien lo necesite".
  - Gancho, inicio del cuerpo y encuadre salen de PROYECTO/shorts.json si existe (lo escribe el paso 1):
      {"1": {"hook": [t0, t1], "hook_text": "línea 1\\nlínea 2", "body": t_inicio, "cx": [[t_abs, x], ...]}, ...}
    Tiempos absolutos del largo; cx = x del mundo (1920 de ancho) que queda al centro del Short (por defecto 960).
    Lo que falte se calcula solo: gancho = última oración del capítulo (≤ 7 s), cuerpo = salta "La N lección: …".
  - El video vertical sin audio se guarda en PROYECTO/vshorts/v{i}.mp4; si ya existe (lo hizo la tarea 3/4), se reusa.
  - --solo-video: solo renderiza los vshorts (sin audio) y termina (para la tarea 3/4).
  - --solo-html: solo escribe PROYECTO/vert{i}.html para revisarlo con snap.cjs (paso 1), sin renderizar.
  - --recorte: modo viejo (recorte 1080x1080 del largo sobre fondo borroso). También se usa solo si el render falla
    o el largo no usa la estética v2 (L01–L06).
VIDEO_LARGO solo se usa en el modo viejo.
"""
import json, os, re, subprocess, sys, shutil, math

HERE = os.path.dirname(os.path.abspath(__file__))
proj, src, out, caps = sys.argv[1], sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(',')]
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
off = float(arg('--offset', 0.0))
fps = arg('--fps', '24')
label = arg('--label', 'Video completo en el canal')
SOLO_VIDEO, RECORTE, SOLO_HTML = '--solo-video' in sys.argv, '--recorte' in sys.argv, '--solo-html' in sys.argv
if SOLO_HTML: SOLO_VIDEO = True
proj = os.path.abspath(proj)
T = json.load(open(os.path.join(proj, 'timing.json')))
CH, TOTAL, CUES = T['chapters'], T['total'], T['cues']
os.makedirs(out, exist_ok=True)
FB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
END_TEXT = 'Envíaselo a quien lo necesite'

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(r.stdout[-1500:] + r.stderr[-3000:]); raise RuntimeError(' '.join(cmd[:3]))
    return r.stdout

def span(i):
    ch = CH[i]; s = ch['start']
    e = (s + ch['dur'] + 0.9) if i + 1 < len(CH) else TOTAL - 0.05
    return s, e

# ---------------------------------------------------------------- modo viejo (recorte)
def short_recorte(i):
    s, e = span(i); d = round(e - s, 3)
    voice = os.path.join(proj, 'assets', f'c{i}.mp3'); music = os.path.join(proj, 'assets', 'musica_larga.mp3')
    tmp, dst = os.path.join(out, f'short_c{i}.tmp.mp4'), os.path.join(out, f'short_c{i}.mp4')
    endt = max(0, d - 4.5)
    vf = (
        f"[0:v]trim=start={s - off}:duration={d},setpts=PTS-STARTPTS,split=2[a][b];"
        f"[a]crop=326:580:797:300,scale=270:480,boxblur=10:2,scale=1080:1920,eq=brightness=-0.10:saturation=0.9[bg];"
        f"[b]crop=1080:1080:420:0[fg];[bg][fg]overlay=0:420,"
        f"drawbox=x=0:y=410:w=1080:h=10:color=black@0.25:t=fill,drawbox=x=0:y=1500:w=1080:h=10:color=black@0.25:t=fill,"
        f"drawtext=fontfile={FB}:text='Q U I E T   M I N D':fontsize=30:fontcolor=white@0.80:x=(w-tw)/2:y=300,"
        f"drawtext=fontfile={FM}:text='{label}':fontsize=40:fontcolor=white:x=(w-tw)/2:y=1600:"
        f"alpha='if(lt(t,{endt}),0,min(1,(t-{endt})/0.6))':shadowcolor=black@0.8:shadowx=0:shadowy=2,"
        f"fade=t=in:st=0:d=0.4,fade=t=out:st={d - 0.8}:d=0.8,format=yuv420p[v];"
        f"[1:a]aresample=48000,apad,atrim=0:{d}[vo];"
        f"[2:a]atrim=start={s}:duration={d},asetpts=PTS-STARTPTS,volume=0.2,afade=t=in:d=0.6,afade=t=out:st={d - 1.5}:d=1.5[mu];"
        f"[vo][mu]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[au]"
    )
    run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-i', voice, '-i', music, '-filter_complex', vf,
         '-map', '[v]', '-map', '[au]', '-r', fps, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
         '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', str(d), tmp])
    os.replace(tmp, dst); print(dst, d, '(recorte)')

# ---------------------------------------------------------------- v3: vertical nativo con gancho
SENT_END = re.compile(r'[.!?…]["»”]?$')
LESSON = re.compile(r'^(La|El)\s+(primera|segunda|tercera|cuarta|quinta|primer|segundo|tercer|cuarto|quinto)\b', re.I)

def auto_plan(i):
    s, e = span(i)
    cs = [c for c in CUES if s - 0.05 <= c[0] < e]
    # gancho: última oración completa del capítulo (si dura más de 7 s, solo el último cue)
    j = len(cs) - 1
    while j > 0 and not SENT_END.search(cs[j - 1][2].strip()) and cs[-1][1] - cs[j - 1][0] <= 7.0: j -= 1
    if cs[-1][1] - cs[j][0] > 7.0: j = len(cs) - 1
    hk = cs[j:]
    hook = [round(hk[0][0] - 0.15, 2), round(hk[-1][1] + 0.35, 2)]
    text = ' '.join(c[2] for c in hk)
    # cuerpo: salta "La primera lección:" y la frase que la nombra
    b = 0
    if cs and LESSON.match(cs[0][2]):
        b = 1
        if len(cs) > 1 and len(cs[1][2].split()) <= 5: b = 2
    body = max(s, round(cs[b][0] - 0.3, 2)) if b < len(cs) else s
    return dict(hook=hook, hook_text=text, body=body)

def wrap(text, n=22):
    if '\n' in text: return text
    words, lines, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > n: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: lines.append(cur)
    return '\n'.join(lines[:4])

def plan(i):
    p = auto_plan(i)
    sj = os.path.join(proj, 'shorts.json')
    if os.path.exists(sj):
        p.update({k: v for k, v in json.load(open(sj)).get(str(i), {}).items() if v is not None})
    p['hook_text'] = wrap(p['hook_text'])
    return p

def node_env():
    env = dict(os.environ)
    if not env.get('NODE_PATH'):
        env['NODE_PATH'] = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
    return env

def render_vertical(i, p):
    vdir = os.path.join(proj, 'vshorts'); os.makedirs(vdir, exist_ok=True)
    vpath = os.path.join(vdir, f'v{i}.mp4')
    s, e = span(i)
    cfg = dict(segs=[[p['hook'][0], p['hook'][1], 'hook'], [p['body'], e, 'body']], hook=p['hook_text'],
               cx=p.get('cx', [[0, 960]]), ty=-140, end=END_TEXT, fps=int(fps))
    json.dump(cfg, open(os.path.join(vdir, f'v{i}.json'), 'w'), ensure_ascii=False)
    dur = round((p['hook'][1] - p['hook'][0]) + (e - p['body']), 3)
    if os.path.exists(vpath) and not SOLO_HTML:
        print(vpath, 'ya existe, se reusa'); return vpath, dur
    run(['python3', os.path.join(HERE, 'gen_vert.py'), proj, os.path.join(proj, 'scenes.py'), os.path.join(vdir, f'v{i}.json'), f'vert{i}.html'])
    if SOLO_HTML:
        print(os.path.join(proj, f'vert{i}.html'), f'· Short de {dur} s (revisa con snap.cjs; 0 = inicio del gancho)'); return vpath, dur
    workers = str(max(1, min(3, (os.cpu_count() or 2) - 1)))
    tmp = vpath + '.tmp.mp4'
    run(['node', os.path.join(HERE, 'render_flat.cjs'), proj, '0', str(dur), tmp, '--fps', str(fps), '--workers', workers,
         '--bitrate', '10M', '--html', f'vert{i}.html'], env=node_env())
    os.replace(tmp, vpath); print(vpath, dur, 's (sin audio)')
    return vpath, dur

def mux(i, p, vpath, dur):
    s, e = span(i)
    voz = os.path.join(proj, 'assets', 'voz.mp3'); music = os.path.join(proj, 'assets', 'musica_larga.mp3')
    h0, h1, b0 = p['hook'][0], p['hook'][1], p['body']; hd = h1 - h0
    af = (f"[1]atrim={h0}:{h1},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={hd - 0.15:.3f}:d=0.15[h];"
          f"[1]atrim={b0}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.05[b];[h][b]concat=n=2:v=0:a=1[vo];"
          f"[2]atrim={max(0, s - 0.5)}:{s - 0.5 + dur + 1},asetpts=PTS-STARTPTS,volume=0.2,afade=t=in:d=0.8,afade=t=out:st={dur - 1.6:.3f}:d=1.5[mu];"
          f"[vo][mu]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[au]")
    tmp, dst = os.path.join(out, f'short_c{i}.tmp.mp4'), os.path.join(out, f'short_c{i}.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-i', vpath, '-i', voz, '-i', music, '-filter_complex', af,
         '-map', '0:v', '-map', '[au]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', '11M', '-bufsize', '22M',
         '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp])
    os.replace(tmp, dst); print(dst, dur, '(vertical v3)')

def v3_ok():
    if RECORTE: return False
    if not os.path.exists(os.path.join(proj, 'assets', 'cine_v2.js')): return False
    sc = os.path.join(proj, 'scenes.py')
    return os.path.exists(sc) and 'window.V2' in open(sc).read()

if not os.path.exists(os.path.join(proj, 'assets', 'voz.mp3')) and v3_ok() and not SOLO_VIDEO:
    sys.exit('Falta assets/voz.mp3: corre align.py (Preparación) antes de make_shorts.py')

for i in caps:
    if v3_ok():
        try:
            p = plan(i)
            print(f'c{i}: gancho {p["hook"]} «{p["hook_text"].replace(chr(10), " / ")}» · cuerpo desde {p["body"]}')
            vpath, dur = render_vertical(i, p)
            if not SOLO_VIDEO: mux(i, p, vpath, dur)
            continue
        except Exception as ex:
            sys.stderr.write(f'\n!! c{i}: el Short vertical falló ({ex}); uso el recorte viejo. Anótalo en el log.\n')
            if SOLO_VIDEO: continue
    if SOLO_VIDEO: continue
    short_recorte(i)
