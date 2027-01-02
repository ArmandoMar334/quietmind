# Prueba de estética v2 · tramo 0–24 s del L05 "Lo que las aves te enseñan" (intro).
# Mismo guion, timing, títulos y subtítulos que largos/L05_lo_que_las_aves_te_ensenan/scenes.py (CH0);
# solo cambia el dibujo, que usa los ayudantes nuevos de kit/largos/cine_v2.js (window.V2).
# Uso:  python3 kit/largos/gen_h_v2.py $P pruebas/estetica_v2/scenes.py 24 quiet-mind-aves-v2 30
import json as _json
_T = _json.load(open('/home/claude/vL05b/timing.json'))
_CH = _T['chapters']
TOTAL_S = 24.0          # tramo de prueba
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, M = window.MAR, B = window.BOS, E = window.EST, A = window.AVE, V = window.V2, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const K = (k) => D.keys(k, T), KC = (k) => D.kc(k, T);
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro v2
# Atrapado bajo los cables mientras los demás pasan; levantas la vista (10.4–13) y cruza la bandada.
ST0 = """
      const up = P(10.4, 13.0), warm = 0.32 + 0.68 * up;
      // cámara viva: acercamiento lento + paneo hacia donde va la bandada + leve flotación
      const cam = { x: K([[-0.6, -46], [23.4, 54]]) + Math.sin(T * 0.37) * 3, y: K([[-0.6, 4], [9.8, 4], [14.5, -9], [23.4, -11]]) + Math.sin(T * 0.29 + 1) * 1.5,
        z: K([[-0.6, 1.0], [23.4, 1.12]]), fx: 960, fy: 862 };
      const top = C.mixc([5, 7, 16], [12, 14, 38], up), mid = C.mixc([28, 28, 46], [66, 46, 82], up);
      const hor = C.mixc([88, 72, 86], [250, 146, 96], up), hor2 = C.mixc([118, 92, 96], [255, 198, 136], up);
      V.sky(ctx, [[0, top], [0.5, mid], [0.77, hor], [0.84, hor2], [1, hor2]], 0, 880);
      D.stars(ctx, T, 0.35 * (1 - up), 11, 150, 560);
      const [sx, sy] = V.proj(cam, 0.06, 1490, C.lerp(842, 796, up));
      V.sun(ctx, sx, sy, 24, 0.4 + 0.6 * up);
      V.camLayer(ctx, cam, 0.05, () => V.streaks(ctx, T, { y0: 140, y1: 660, n: 15, seed: 4, drift: 6, sunX: sx, sunY: sy, warm: warm, alpha: 0.34, col: C.mixc([30, 30, 48], [72, 54, 86], up) }));
      // capas de paisaje: cada una más oscura y menos brumosa conforme se acerca
      V.camLayer(ctx, cam, 0.15, () => { V.range(ctx, { base: 852, amp: 175, freq: 0.0019, seed: 11, col: C.mixc(hor, [40, 32, 58], 0.44), colB: C.mixc(hor, [32, 26, 46], 0.6), rim: hor2, rimA: 0.3 * warm, sunX: sx });
        V.haze(ctx, 846, 110, hor, 0.42); });
      V.rays(ctx, sx, sy, T, 0.18 + 0.32 * up, { n: 26, col: C.mixc([190, 180, 210], [255, 196, 140], up), seed: 5 });
      V.camLayer(ctx, cam, 0.32, () => { V.range(ctx, { base: 860, amp: 74, freq: 0.0032, seed: 5, col: C.mixc(hor, [16, 13, 26], 0.72), colB: C.mixc(hor, [10, 9, 16], 0.82), rim: hor2, rimA: 0.2 * warm, sunX: sx });
        V.haze(ctx, 858, 46, hor, 0.3); });
      V.camLayer(ctx, cam, 0.55, () => { V.treeline(ctx, { base: 862, col: C.mixc(hor, [7, 6, 12], 0.88), h: 56, seed: 9, win: 0.55 * (1 - up) + 0.25, noHouseIn: [760, 1160] });
        V.haze(ctx, 864, 22, hor, 0.16); });
      // los que pasan a lo lejos (hacia la izquierda)
      V.camLayer(ctx, cam, 0.8, () => {
        for (let k = 0; k < 2; k++) { const x0 = 2050 + k * 300, x = x0 - (T + 1) * 95; if (x > W + 200 || x < -200) continue; const h = 124 - k * 6;
          V.figure(ctx, x, 859, h, { t: T, walk: (x0 - x) / (h / 180 * 22.3) + k * 1.3, flip: true, fill: C.rgba(C.mixc(hor, [6, 6, 10], 0.84), 1), rim: hor2, rimA: 0.35 * warm, light: 1, hair: k ? "long" : "short", coat: k ? "long" : "jacket", build: k ? 0.92 : 1.05, seed: 7 + k }); } });
      // plano principal
      V.camLayer(ctx, cam, 1.0, () => {
        const yG = V.ground(ctx, { y: 863, amp: 5, seed: 3, col: [9, 8, 12], colB: [1, 1, 2], rim: hor2, rimA: 0.55 * warm, sunX: 1500 });
        V.grass(ctx, T, yG, -300, 2200, { n: 170, seed: 21, h: 16, col: "#050407", skip: (x) => Math.abs(x - 960) < 70 });
        V.pole(ctx, 150, yG(150) + 8, 500, { lean: -0.015, rim: hor2, rimA: 0.45 * warm });
        V.pole(ctx, 1770, yG(1770) + 8, 500, { lean: 0.012, rim: hor2, rimA: 0.5 * warm });
        const w1 = V.wires(ctx, T, 128, 1748, 380, 66, { n: 1, w: 2.2 });
        V.wires(ctx, T, 174, 1794, 378, 70, { n: 1, w: 2.0 }); V.wires(ctx, T, 100, 1820, 428, 60, { n: 1, w: 2.4 });
        // aves en el cable: gestos y luego despegan
        const WB = [560, 640, 700, 1180, 1250, 1330, 1390];
        WB.forEach((x, i) => { const go = C.clamp((T - 13.2 - i * 0.25) / 3.0), y = w1(x);
          if (go <= 0) V.perch(ctx, x, y + 1, 0.78, T, { fill: "#060508", flip: i % 2 === 1, seed: 3 + i, crouch: C.clamp((T - 12.9 - i * 0.25) / 0.3) });
          else { const pos = (g) => [x + g * 900 * (0.8 + 0.1 * i), y - g * 380 - Math.sin(g * 3) * 30], g0 = C.clamp((T - 1 / 30 - 13.2 - i * 0.25) / 3.0), a = pos(go), b = pos(g0);
            V.bird(ctx, a[0], a[1] - 6, 0.5, T * 17 + i, { fill: "#060508", vx: a[0] - b[0], vy: a[1] - b[1], rot: -0.35 * (1 - go) }); } });
        // los que pasan cerca (hacia la derecha), un poco detrás de ti
        const looks = [["short", "jacket", 1.05, true], ["long", "long", 0.92, false], ["bun", "jacket", 0.96, false]];
        for (let k = 0; k < 3; k++) { const x0 = -150 - k * 260, x = x0 + (T + 1) * 120; if (x > W + 200 || x < -200) continue; const h = 168 - k * 8, [hs, co, bd, bag] = looks[k];
          V.figure(ctx, x, 858, h, { t: T, walk: (x - x0) / (h / 180 * 22.3) + k * 2.1, fill: "#0b0a0f", rim: hor2, rimA: 0.55 * warm, light: 1, glow: 0.15 * warm, hair: hs, coat: co, build: bd, bag: bag, seed: k * 3.7 }); }
        // tú, quieto
        V.longShadow(ctx, 960, 864, 300, 0.6, -1);
        V.figure(ctx, 960, 864, 318, { t: T, hunch: 0.85 * (1 - up), look: 0.8 * up, pockets: 1 - P(10.6, 12.6), hair: "short", coat: "jacket", build: 1.12, fill: "#030305",
          rim: C.mixc([150, 160, 192], [255, 198, 140], up), rimA: 0.8 + 0.2 * up, light: 1, glow: 0.3 + 0.35 * up, seed: 1.3 });
      });
      // la bandada (con desenfoque de movimiento según su velocidad)
      if (T > 11.5 && T < 37) V.camLayer(ctx, cam, 0.92, () => {
        const fl = (TT) => { const cx = D.keys([[12.0, -500], [16.5, 620], [24, 980], [30.5, 1200], [36.5, 2600]], TT), cy = 450 + Math.sin(TT * 0.45) * 35; return [cx, cy, 260 + 110 * Math.sin(TT * 0.37), 85 + 40 * Math.sin(TT * 0.53 + 1), 0.25 * Math.sin(TT * 0.23)]; };
        const F = fl(T), F0 = fl(T - 1 / 30), r = C.rng(17);
        for (let i = 0; i < 150; i++) { const an = r() * 6.283, d = Math.sqrt(r()), u = Math.cos(an) * d, v = Math.sin(an) * d, ph = r() * 6.28, sc = 0.3 + r() * 0.24;
          const at = (G, TT) => { const ox = u * G[2] + Math.sin(TT * 0.9 + ph) * 18, oy = v * G[3] + Math.cos(TT * 0.7 + ph) * 12; return [G[0] + ox * Math.cos(G[4]) - oy * Math.sin(G[4]), G[1] + ox * Math.sin(G[4]) + oy * Math.cos(G[4])]; };
          const a = at(F, T), b = at(F0, T - 1 / 30);
          V.bird(ctx, a[0], a[1], sc, T * 11 + ph * 3, { fill: C.rgba(C.mixc(hor, [5, 5, 8], 0.86 + 0.5 * (sc - 0.3)), 1), vx: a[0] - b[0], vy: a[1] - b[1] }); } });
      // primer plano: montículos con pasto, fuera de la zona segura
      V.camLayer(ctx, cam, 1.35, () => { ctx.save(); // sin ctx.filter: el blur por trazo es carísimo en render por software
        const yl = V.range(ctx, { base: 1150, amp: 190, freq: 0.004, seed: 41, col: [2, 2, 3], x0: -500, x1: 430, detail: 0.3 });
        const yr = V.range(ctx, { base: 1160, amp: 170, freq: 0.004, seed: 47, col: [2, 2, 3], x0: 1500, x1: 2500, detail: 0.3 });
        V.grass(ctx, T, yl, -300, 420, { n: 40, seed: 5, h: 46, w: 2.6, col: "#020203" }); V.grass(ctx, T, yr, 1510, 2300, { n: 40, seed: 6, h: 46, w: 2.6, col: "#020203" });
        ctx.restore(); });
      V.motes(ctx, T, { n: 120, alpha: 0.55, cam: cam, seed: 31 });
      V.grade(ctx, { warm: 0.6 * warm, sun: [sx, sy], floorA: 0.6, cool: 0.22 });
"""

TITLES0 = [("Lo que las aves<br>te enseñan", 1.2, 9.6, "font-size:96px", "kick", "QUIET MIND")]

ch = _CH[0]
start, dur = 0.0, TOTAL_S
off = round(ch['start'] - start, 3)
cid = "c0"
stage = PRE.replace("__OFF__", str(off)) + ST0
markup, js = "", f'    gsap.set("#{cid}-wrap .hbt", {{ opacity: 0 }});\n'
for j, (txt, a, b, sty, kk, ktxt) in enumerate(TITLES0):
    markup += f'    <div id="{cid}-t{j}" class="title hbt" style="top:110px; {sty}">{txt}</div>\n'
    js += f'    tl.fromTo("#{cid}-t{j}", {{ {TT}, {a + off:.2f});\n'
    js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.5 }}, {b + off:.2f});\n'
    if kk:
        markup += f'    <div id="{cid}-k{j}" class="kick hbt" style="top:62px;">{ktxt}</div>\n'
        js += f'    tl.fromTo("#{cid}-k{j}", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "none" }}, {a + off + 0.6:.2f});\n'
        js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {b + off:.2f});\n'
S.append((cid, start, dur, 0.0, markup, stage, js))

CUES = [(a, b, t) for a, b, t in _T['cues'] if a < TOTAL_S]
