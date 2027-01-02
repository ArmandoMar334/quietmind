"""Quiet Mind - prueba "imagenes IA con movimiento" (Short vertical 1080x1920, 30 fps).
Uso: python3 imgshort.py DIR SALIDA.mp4
DIR tiene img1..img5.png (1440x2560), voz.mp3, words.txt ("palabra ini fin" por linea) y musica.mp3.
Dibuja: empuje lento de camara por imagen + golpe de zoom en el gancho, cruces de 0.6 s,
luciernagas/polvo de luz procedurales, grano y viñeta, subtitulos por bloques con la palabra
actual en ambar, gancho grande en EB Garamond italica y cierre "Envíaselo a quien lo necesite"."""
import sys, subprocess, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D, OUT = sys.argv[1], sys.argv[2]
W, H, FPS = 1080, 1920, 30
LEAD = 0.35            # silencio antes de la voz
INTER = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf'
INTER_M = '/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
GARA = '/home/claude/quietmind/kit/assets/fonts/ebg-italic.woff2'

words = []
for ln in open(f'{D}/words.txt', encoding='utf-8'):
    w, a, b = ln.split()
    words.append((w, float(a) + LEAD, float(b) + LEAD))
VEND = words[-1][2]
TOTAL = VEND + 2.6

# escenas: (imagen, inicio, foco x, foco y, zoom inicial, zoom final, deriva x, deriva y)
SC = [
    (1, 0.0,  0.50, 0.48, 1.18, 1.04, 0.00, -0.01),
    (2, 8.3,  0.48, 0.58, 1.02, 1.16, 0.00, 0.00),
    (3, 16.9, 0.55, 0.62, 1.05, 1.20, -0.03, 0.00),
    (4, 31.8, 0.60, 0.55, 1.18, 1.04, 0.02, 0.00),
    (5, 39.3, 0.53, 0.50, 1.00, 1.16, 0.00, -0.02),
]
XF = 0.6
imgs = {i: Image.open(f'{D}/img{i}.png').convert('RGB') for i, *_ in SC}

def ease(x):
    x = min(max(x, 0), 1); return x * x * (3 - 2 * x)

def frame_of(k, t):
    i, t0, fx, fy, z0, z1, dx, dy = SC[k]
    t1 = SC[k + 1][1] + XF if k + 1 < len(SC) else TOTAL
    p = (t - t0) / (t1 - t0)
    z = z0 + (z1 - z0) * (0.5 - 0.5 * math.cos(math.pi * min(max(p, 0), 1)))
    if k == 0:   # golpe de zoom del gancho (primeros 0.7 s)
        z *= 1 + 0.10 * (1 - ease(t / 0.7))
    # respiracion de camara en mano
    z *= 1 + 0.004 * math.sin(t * 1.3)
    im = imgs[i]; IW, IH = im.size
    cw, ch = IW / z, IW / z * H / W
    cx = IW * (fx + dx * p) + 6 * math.sin(t * 0.7); cy = IH * (fy + dy * p) + 5 * math.cos(t * 0.53)
    x0 = min(max(cx - cw / 2, 0), IW - cw); y0 = min(max(cy - ch / 2, 0), IH - ch)
    return im.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BICUBIC)

# luciernagas procedurales
rng = random.Random(7)
FLIES = [dict(x=rng.uniform(0, W), y=rng.uniform(H * 0.25, H * 0.95), r=rng.uniform(3, 9),
              sp=rng.uniform(0.2, 0.6), ph=rng.uniform(0, 6.28), bl=rng.uniform(0.4, 1.1),
              ax=rng.uniform(20, 70), ay=rng.uniform(15, 50)) for _ in range(26)]
def flies_layer(t):
    s = 4; L = Image.new('RGB', (W // s, H // s), 0); d = ImageDraw.Draw(L)
    for f in FLIES:
        x = (f['x'] + f['ax'] * math.sin(t * f['sp'] + f['ph'])) / s
        y = (f['y'] - 12 * t * f['sp'] + f['ay'] * math.sin(t * f['sp'] * 0.7 + f['ph'] * 2)) / s
        y = y % (H / s)
        a = max(0, math.sin(t * f['bl'] + f['ph'])) ** 2
        if a < 0.02: continue
        r = f['r'] / s * 3
        c = (int(255 * a), int(170 * a), int(60 * a))
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    L = L.filter(ImageFilter.GaussianBlur(2.2)).resize((W, H), Image.BILINEAR)
    return np.asarray(L, dtype=np.float32)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = 1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.48) / (H * 0.62)) ** 2, 0, 1)
VIG = VIG[..., None]
GR = np.random.default_rng(3)
GRAINS = [GR.normal(0, 7, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]

# subtitulos: bloques de hasta 3 palabras que no cruzan puntuacion fuerte
blocks = []; cur = []
for w in words:
    cur.append(w)
    if len(cur) >= 3 or w[0][-1] in '.,?!;:':
        blocks.append(cur); cur = []
if cur: blocks.append(cur)
F_CAP = ImageFont.truetype(INTER, 84)
F_HOOK = ImageFont.truetype(GARA, 92)
F_KICK = ImageFont.truetype(INTER_M, 30)
F_END = ImageFont.truetype(GARA, 74)
HOOK_TXT = 'Tu luz no tiene que\nalumbrar a todos.'
HOOK_END = words[7][2] + 0.5          # termina "todos."

def text_layer(t):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # kicker de marca
    d.text((W / 2, 150), 'Q U I E T   M I N D', font=F_KICK, fill=(255, 255, 255, 150), anchor='mm')
    # gancho grande
    if t < HOOK_END + 0.4:
        a = ease(t / 0.35) * (1 - ease((t - HOOK_END) / 0.4))
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        ds.multiline_text((W / 2, 470), HOOK_TXT, font=F_HOOK, fill=(0, 0, 0, int(200 * a)), anchor='mm', align='center', spacing=18)
        L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        d.multiline_text((W / 2, 470 - 6 * (1 - a)), HOOK_TXT, font=F_HOOK, fill=(255, 244, 225, int(255 * a)), anchor='mm', align='center', spacing=18)
    # subtitulo activo (no durante el gancho)
    if t >= HOOK_END:
        for b in blocks:
            if b[0][1] - 0.05 <= t <= b[-1][2] + 0.25:
                parts = [w[0] for w in b]
                widths = [d.textlength(p + ' ', font=F_CAP) for p in parts]
                x = W / 2 - sum(widths) / 2; y = 1290
                pop = ease((t - b[0][1] + 0.05) / 0.12)
                sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
                xs = x
                for p, wd in zip(parts, widths):
                    ds.text((xs, y), p, font=F_CAP, fill=(0, 0, 0, 210), anchor='ls'); xs += wd
                L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
                for (p, a0, a1), wd in zip(b, widths):
                    on = a0 - 0.03 <= t
                    col = (255, 196, 92, 255) if a0 - 0.03 <= t <= a1 + 0.08 else ((255, 255, 255, 255) if on else (255, 255, 255, 110))
                    d.text((x, y + 10 * (1 - pop)), p, font=F_CAP, fill=col, anchor='ls'); x += wd
                break
    # cierre
    if t > VEND + 0.3:
        a = ease((t - VEND - 0.3) / 0.5)
        d.multiline_text((W / 2, 880), 'Envíaselo a quien\nlo necesite', font=F_END, fill=(255, 244, 225, int(255 * a)), anchor='mm', align='center', spacing=14)
    return L

ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-i', f'{D}/voz.mp3', '-i', f'{D}/musica.mp3',
                       '-filter_complex', f'[1]adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad[v];[2]atrim=0:{TOTAL},volume=0.16,afade=t=in:d=1,afade=t=out:st={TOTAL-2.5}:d=2.5[m];[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{TOTAL},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]',
                       '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                       '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
N = int(TOTAL * FPS)
for n in range(N):
    t = n / FPS
    k = max(j for j in range(len(SC)) if SC[j][1] <= t)
    base = frame_of(k, t)
    if k + 1 < len(SC) and t > SC[k + 1][1] - XF:
        pass
    if k > 0 and t < SC[k][1] + XF:     # cruce con la escena anterior
        a = ease((t - SC[k][1]) / XF)
        base = Image.blend(frame_of(k - 1, t), base, a)
    fr = np.asarray(base, dtype=np.float32)
    fr = fr + flies_layer(t) * 0.9
    fr = fr * VIG
    g = GRAINS[n % 6]; fr += np.repeat(np.repeat(g, 2, 0), 2, 1)[..., None]
    if t > VEND + 0.2:    # oscurece para el cierre
        fr *= 1 - 0.55 * ease((t - VEND - 0.2) / 0.6)
    fade = min(1, t / 0.25)
    fr *= fade
    img = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert('RGBA')
    img.alpha_composite(text_layer(t))
    ff.stdin.write(img.convert('RGB').tobytes())
    if n % 150 == 0: print(n, '/', N, flush=True)
ff.stdin.close(); ff.wait(); print('ok', OUT, TOTAL)
