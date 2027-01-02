# L13 · "El barquero que se quedó sin pasajeros" · plantilla P2 (la historia de alguien) · estética v2, 30 fps
# Mundo: un río ancho y lento entre dos orillas de un pueblo; Elías, barquero, y su lancha de madera "La Garza".
# Mismo lugar en todo el video; el lugar cambia con el tiempo: primero solo el río y la lancha, luego las estacas,
# el puente que crece, el puente lleno de gente, y al final río abajo (islas, garzas). Luz de madrugada, tarde dorada y amanecer.
# Personaje y lancha siempre dentro de x 460–1460, línea de agua en y≈872.
# Ficción original (P2): no lleva fuentes.
import json as _json
_T = _json.load(open('/home/claude/vL13/timing.json'))
_CH = _T['chapters']
TOTAL_S = _T['total']
LEAD = 1.0
S = []

PRE = """
      const D = window.DES, M = window.MAR, BO = window.BOS, V = window.V2, W = 1920, H = 1080;
      const T = t - __OFF__;
      const P = (a, b) => C.ease(C.prog(T, a, b));
      const PL = (a, b, c, d) => P(a, b) * (1 - P(c, d));
      const K = (k) => D.keys(k, T);
      const label = (txt, x, y, size, col, a, garamond, sp) => { if (a <= 0.01) return; ctx.save(); ctx.font = garamond ? `italic 400 ${size}px "EB Garamond", serif` : `700 ${size}px Inter, sans-serif`;
        ctx.textAlign = "center"; ctx.textBaseline = "middle"; if (!garamond) ctx.letterSpacing = (sp ?? 0.22) + "em"; ctx.shadowColor = "rgba(0,0,0,0.9)"; ctx.shadowBlur = 14; ctx.fillStyle = C.rgba(col, a); ctx.fillText(txt, x, y); ctx.restore(); };
      const dip = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${Math.min(1, a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
      const WL = 872;
      const stride = (h) => h / 180 * 22.3;
      // ---- paleta: d = amanecer 0..1, e = tarde dorada 0..1
      const pal = (d, e) => { e = e || 0; const m = (a, b) => C.mixc(a, b, d);
        const c = { top: m([7, 8, 17], [40, 46, 92]), mid: m([20, 20, 38], [124, 84, 98]), hor: m([58, 46, 62], [240, 150, 96]), hor2: m([92, 68, 72], [255, 214, 162]), rim: m([170, 150, 170], [255, 206, 150]) };
        if (e > 0) { c.top = C.mixc(c.top, [46, 30, 64], e); c.mid = C.mixc(c.mid, [156, 78, 76], e); c.hor = C.mixc(c.hor, [252, 138, 66], e); c.hor2 = C.mixc(c.hor2, [255, 198, 118], e); c.rim = C.mixc(c.rim, [255, 180, 110], e); }
        c.far = C.mixc(c.hor, [30, 22, 34], 0.62); c.mid2 = C.mixc(c.hor, [12, 9, 14], 0.84); c.wTop = C.mixc(c.hor, c.mid, 0.4); c.wBot = [5, 6, 11]; return c; };
      // ---- iglesia lejana (silueta)
      const church = (x, y, col, win) => { ctx.save(); ctx.fillStyle = C.rgba(col, 1); ctx.fillRect(x - 40, y - 40, 80, 44); ctx.fillRect(x + 22, y - 92, 26, 96);
        ctx.beginPath(); ctx.moveTo(x + 18, y - 92); ctx.lineTo(x + 35, y - 116); ctx.lineTo(x + 52, y - 92); ctx.closePath(); ctx.fill(); ctx.fillRect(x + 34, y - 132, 2, 18); ctx.fillRect(x + 29, y - 126, 12, 2);
        ctx.beginPath(); ctx.ellipse(x - 8, y - 40, 26, 18, 0, 3.1416, 6.283); ctx.fill();
        if (win > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba([255, 190, 120], win); ctx.fillRect(x + 32, y - 80, 5, 8); ctx.fillRect(x - 20, y - 24, 5, 7); ctx.fillRect(x + 4, y - 24, 5, 7); }
        ctx.restore(); };
      // ---- fondo: cielo, sol, nubes, cerros lejanos y orillas lejanas con el pueblo
      const back = (cam, d, o) => { o = o || {}; const c = pal(d, o.eve);
        const HZ = V.proj(cam, 0.25, 0, 704)[1];
        V.sky(ctx, [[0, c.top], [0.52, c.mid], [0.84, c.hor], [1, c.hor2]], 0, HZ + 8);
        const st = o.stars ?? C.clamp(1 - d * 2.2 - (o.eve || 0) * 2); if (st > 0.01) D.stars(ctx, T, 0.55 * st, 13, 150, HZ - 120, 0);
        const [sx, sy] = V.proj(cam, 0.04, o.sunX ?? 1180, o.sunY ?? C.lerp(800, 610, d));
        V.sun(ctx, sx, sy, 30, o.sunA ?? C.clamp(d * 1.2 + (o.eve || 0)));
        V.camLayer(ctx, cam, 0.04, () => V.streaks(ctx, T, { y0: 180, y1: 620, n: 12, seed: o.seed || 6, drift: 6, sunX: sx, sunY: sy, warm: 0.3 + 0.6 * Math.max(d, o.eve || 0), alpha: 0.2 + 0.18 * d, col: [90, 66, 90] }));
        V.rays(ctx, sx, sy, T, (o.rays ?? 0.06) + 0.3 * Math.max(d, (o.eve || 0) * 0.8), { n: 20, col: [255, 196, 130], seed: 3 });
        V.camLayer(ctx, cam, 0.1, () => { V.range(ctx, { base: 694, amp: 120, freq: 0.0015, seed: 23, col: c.far, colB: C.mixc(c.far, [10, 8, 12], 0.5), rim: c.hor2, rimA: 0.2, sunX: sx, x0: -2400, x1: 4600, step: 14 }); V.haze(ctx, 694, 70, c.hor, 0.35); });
        V.camLayer(ctx, cam, 0.25, () => { const col = C.mixc(c.hor, [18, 13, 20], 0.74), win = (o.win ?? 0.6) * (1 - d);
          ctx.save(); ctx.beginPath(); ctx.rect(-4000, 0, 10000, 706); ctx.clip();
          if (!o.noTown) { V.treeline(ctx, { base: 704, x0: -2600, x1: 600, h: 44, col, seed: 31, win }); V.treeline(ctx, { base: 704, x0: 1340, x1: 4400, h: 44, col, seed: 37, win }); church(1560, 704, col, win); }
          else { V.treeline(ctx, { base: 704, x0: -2600, x1: 4400, h: 52, col, seed: 41, noHouseIn: [-9999, 9999] }); }
          ctx.restore(); });
        return { sx, sy, c, HZ }; };
      // ---- agua: reflejo del cielo, camino de luz del sol y ondas
      const water = (cam, B, o) => { o = o || {}; const c = B.c, HZ = B.HZ;
        const g = ctx.createLinearGradient(0, HZ, 0, H); g.addColorStop(0, C.rgba(C.mixc(c.hor2, c.hor, 0.4), 1)); g.addColorStop(0.07, C.rgba(c.wTop, 1)); g.addColorStop(0.45, C.rgba(C.mixc(c.mid, c.wBot, 0.6), 1)); g.addColorStop(1, C.rgba(c.wBot, 1));
        ctx.fillStyle = g; ctx.fillRect(0, HZ, W, H - HZ + 2);
        M.glints(ctx, T, HZ, H, c.hor2, (o.gl ?? 0.6) * (0.35 + 0.65 * Math.max(B.d, B.e)), 5, 170, B.sx, 300);
        M.glints(ctx, T * 0.7, HZ, H, C.mixc(c.hor, c.rim, 0.5), 0.12, 9, 120);
        const r = C.rng(71); ctx.save(); ctx.lineCap = "round";
        for (let i = 0; i < 150; i++) { const q = Math.pow(r(), 1.5), y = HZ + 4 + q * (H - HZ), z = (y - HZ) / (H - HZ), L = (20 + r() * 90) * (0.3 + z * 1.7), x = ((r() * 2400 - 240 + T * (8 + 14 * z) - (cam.x || 0) * z * 0.6) % 2400 + 2400) % 2400 - 240;
          ctx.strokeStyle = C.rgba(r() < 0.5 ? c.wBot : C.mixc(c.hor, c.rim, 0.4), (r() < 0.5 ? 0.35 : 0.08) * (0.4 + z)); ctx.lineWidth = 1 + 2 * z; ctx.beginPath(); ctx.moveTo(x - L / 2, y); ctx.lineTo(x + L / 2, y); ctx.stroke(); }
        ctx.restore(); };
      // ---- orillas medias (profundidad 0.55): franja de tierra con árboles y casas
      const midBanks = (cam, B, o) => { o = o || {}; const c = B.c; V.camLayer(ctx, cam, 0.55, () => { const col = c.mid2, win = (o.win ?? 0.7) * (1 - B.d) * (1 - B.e);
        ctx.save(); ctx.beginPath(); ctx.rect(-6000, 0, 14000, 720); ctx.clip();
        V.treeline(ctx, { base: 716, x0: -3200, x1: o.lx ?? 170, h: 74, col, seed: 51, win }); V.treeline(ctx, { base: 716, x0: o.rx ?? 1760, x1: 5200, h: 74, col, seed: 57, win });
        ctx.restore();
        ctx.fillStyle = C.rgba(col, 1); for (const [a, b, s] of [[-3200, o.lx ?? 170, 1], [o.rx ?? 1760, 5200, -1]]) { ctx.beginPath(); ctx.moveTo(a, 712); for (let x = a; x <= b; x += 12) ctx.lineTo(x, 714 + 3 * V.fbm(x * 0.01, 5) + (s > 0 ? Math.max(0, x - b + 160) : Math.max(0, a + 160 - x)) * 0.12); ctx.lineTo(b + s * 20, 734); ctx.lineTo(b + s * 20, 740); ctx.lineTo(a, 740); ctx.closePath(); ctx.fill(); }
        }); };
      // ---- el puente (profundidad 0.55). k: 0 nada · 0.05–0.45 pilares · 0.45–0.95 tablero desde ambas orillas · >0.9 barandal
      const PX0 = 150, PX1 = 1770, PIERS = [474, 798, 1122, 1446];
      const bridge = (cam, B, o) => { const k = o.k ?? 1; if (k <= 0.001) return; const c = B.c, fill = C.mixc(c.mid2, [8, 7, 10], 0.4), rim = c.rim, rimA = 0.35 + 0.4 * Math.max(B.d, B.e);
        V.camLayer(ctx, cam, 0.55, () => { ctx.save(); ctx.fillStyle = C.rgba(fill, 1);
          const pk = C.ease(C.clamp((k - 0.05) / 0.4)), dk = C.ease(C.clamp((k - 0.45) / 0.5)), top = 612, bot = 640;
          for (const px of PIERS) { const ph = 718 - (718 - bot) * pk; ctx.fillRect(px - 15, ph, 30, 720 - ph); if (rimA > 0.01) { ctx.fillStyle = C.rgba(rim, rimA * 0.6); ctx.fillRect(px + 13, ph, 2, 720 - ph); ctx.fillStyle = C.rgba(fill, 1); } }
          if (dk > 0.001) { const half = (PX1 - PX0) / 2, l1 = PX0 + half * dk, r0 = PX1 - half * dk;
            const deck = (a, b) => { ctx.beginPath(); ctx.moveTo(a, top); ctx.lineTo(b, top); ctx.lineTo(b, bot); for (let i = PIERS.length; i >= -1; i--) {} ctx.lineTo(a, bot); ctx.closePath(); ctx.fill();
              // arcos bajo el tablero
              const pts = [PX0, ...PIERS, PX1]; for (let i = 0; i < pts.length - 1; i++) { const x0 = Math.max(a, pts[i] + 15), x1 = Math.min(b, pts[i + 1] - 15); if (x1 <= x0) continue; const m = (pts[i] + pts[i + 1]) / 2, hw = (pts[i + 1] - pts[i]) / 2 - 15;
                ctx.beginPath(); ctx.moveTo(x0, bot - 1); for (let x = x0; x <= x1; x += 8) { const u = (x - m) / hw; ctx.lineTo(x, bot + 24 * (u * u)); } ctx.lineTo(x1, bot - 1); ctx.closePath(); ctx.fill(); } };
            deck(PX0, l1); deck(r0, PX1);
            if (rimA > 0.01) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(rim, rimA); ctx.fillRect(PX0, top, l1 - PX0, 2); ctx.fillRect(r0, top, PX1 - r0, 2); ctx.restore(); }
            const ra = C.clamp((k - 0.9) / 0.1); if (ra > 0.01) { ctx.save(); ctx.globalAlpha = ra; ctx.fillRect(PX0, 588, PX1 - PX0, 4); for (let x = PX0; x <= PX1; x += 16) ctx.fillRect(x, 590, 2.5, 22); ctx.restore(); } }
          // grúa mientras se construye
          const ca = C.clamp((k - 0.12) / 0.08) * (1 - C.clamp((k - 0.88) / 0.08)); if (ca > 0.01) { ctx.save(); ctx.globalAlpha = ca; ctx.strokeStyle = C.rgba(fill, 1); ctx.lineWidth = 3; const cx = 1260;
            ctx.beginPath(); ctx.moveTo(cx, 716); ctx.lineTo(cx, 470); ctx.lineTo(cx - 190, 478); ctx.moveTo(cx, 470); ctx.lineTo(cx + 70, 476); ctx.moveTo(cx, 490); ctx.lineTo(cx - 150, 478); ctx.stroke();
            ctx.lineWidth = 1.2; for (let y = 700; y > 480; y -= 22) { ctx.beginPath(); ctx.moveTo(cx - 6, y); ctx.lineTo(cx + 6, y - 22); ctx.stroke(); } const hy = 520 + 60 * Math.sin(T * 0.6) ** 2; ctx.beginPath(); ctx.moveTo(cx - 140, 478); ctx.lineTo(cx - 140, hy); ctx.stroke(); ctx.fillStyle = C.rgba(fill, 1); ctx.fillRect(cx - 152, hy, 24, 14); ctx.restore(); }
          ctx.restore();
          // faroles
          if ((o.lamps || 0) > 0.01 && dk > 0.99) for (const px of [PX0 + 20, ...PIERS, PX1 - 20]) { ctx.fillStyle = C.rgba(fill, 1); ctx.fillRect(px - 1.5, 548, 3, 64); C.glow(ctx, px, 548, 40, [255, 200, 130], 0.55 * o.lamps); C.glow(ctx, px, 548, 10, [255, 236, 190], 0.9 * o.lamps); }
          // papel picado
          if ((o.picado || 0) > 0.01 && dk > 0.99) { const cols = [[236, 92, 120], [250, 200, 80], [96, 190, 140], [100, 150, 230], [250, 140, 70]], pts = [PX0 + 20, ...PIERS, PX1 - 20]; ctx.save(); ctx.globalAlpha = o.picado;
            for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1]; ctx.strokeStyle = "rgba(20,16,20,0.8)"; ctx.lineWidth = 1; ctx.beginPath(); for (let x = a; x <= b; x += 8) { const q = (x - a) / (b - a), y = 552 + 22 * 4 * q * (1 - q); x === a ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.stroke();
              for (let x = a + 14, j = 0; x < b - 8; x += 22, j++) { const q = (x - a) / (b - a), y = 552 + 22 * 4 * q * (1 - q), sw = Math.sin(T * 3 + x * 0.05) * 2, cc = C.mixc(cols[(i * 3 + j) % 5], c.mid2, 0.35 * (1 - Math.max(B.d, B.e)));
                ctx.fillStyle = C.rgba(cc, 0.9); ctx.beginPath(); ctx.moveTo(x - 7, y); ctx.lineTo(x + 7, y); ctx.lineTo(x + 7 + sw, y + 13); ctx.lineTo(x + 3 + sw, y + 10); ctx.lineTo(x + sw, y + 14); ctx.lineTo(x - 3 + sw, y + 10); ctx.lineTo(x - 7 + sw, y + 13); ctx.closePath(); ctx.fill(); } }
            ctx.restore(); }
          // gente cruzando el puente
          const n = o.people || 0; if (n > 0 && dk > 0.99) { const r = C.rng(o.pseed || 91), sp = o.pspeed ?? 1;
            for (let i = 0; i < n; i++) { const dir = r() < 0.5 ? 1 : -1, v = (26 + r() * 16) * sp, h = 52 + r() * 14, ofs = r() * 2400; let x = ((ofs + dir * v * T) % 1800 + 1800) % 1800 + 60; if (x < PX0 + 10 || x > PX1 - 10) continue;
              const ins = (o.pmask && o.pmask(x)) || 0, a = (o.pa ?? 1) * (1 - ins); if (a <= 0.02) continue; ctx.save(); ctx.globalAlpha = a;
              V.figure(ctx, x, top + 1, h, { t: T + i, walk: x / stride(h) * dir, flip: dir < 0, hair: r() < 0.4 ? "long" : r() < 0.5 ? "bun" : "short", coat: r() < 0.3 ? "long" : "jacket", build: 0.9 + r() * 0.3, bag: r() < 0.3, fill: C.rgba(fill, 1), rim, rimA: rimA * 0.8, seed: i });
              ctx.restore(); } }
          if (o.bridgeExtra) o.bridgeExtra(c);
        });
        // reflejo de los faroles en el agua
        if ((o.lamps || 0) > 0.01 && (o.k ?? 1) >= 1) { ctx.save(); ctx.globalCompositeOperation = "lighter"; for (const px of [PX0 + 20, ...PIERS, PX1 - 20]) { const [sx, sy] = V.proj(cam, 0.55, px, 730);
          const g = ctx.createLinearGradient(0, sy, 0, sy + 200); g.addColorStop(0, C.rgba([255, 190, 120], 0.25 * o.lamps)); g.addColorStop(1, C.rgba([255, 190, 120], 0)); ctx.fillStyle = g;
          for (let j = 0; j < 9; j++) { const yy = sy + j * 22, w = 6 + 10 * Math.abs(Math.sin(T * 2 + j + px)); ctx.fillRect(sx - w / 2, yy, w, 3); } } ctx.restore(); } };
      // ---- garza parada en el agua (pies en x,y), mirando a +x salvo flip
      const heron = (x, y, s, o) => { o = o || {}; ctx.save(); ctx.translate(x, y); if (o.flip) ctx.scale(-1, 1); ctx.scale(s, s); ctx.fillStyle = o.fill || "#07060a"; ctx.strokeStyle = o.fill || "#07060a"; ctx.lineCap = "round";
        const bob = Math.sin((o.t ?? T) * 0.8 + (o.seed || 0)) * 1.5; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(-2, -44); ctx.lineTo(-4, 0); ctx.moveTo(3, -44); ctx.lineTo(6, 0); ctx.stroke();
        ctx.beginPath(); ctx.ellipse(0, -54, 20, 11, -0.35, 0, 6.283); ctx.fill(); ctx.beginPath(); ctx.moveTo(-14, -50); ctx.lineTo(-34, -40); ctx.lineTo(-12, -46); ctx.fill();
        ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(12, -60); ctx.bezierCurveTo(26, -72, 6, -84, 14, -96 + bob); ctx.stroke(); ctx.beginPath(); ctx.ellipse(16, -98 + bob, 6, 4.5, 0, 0, 6.283); ctx.fill();
        ctx.beginPath(); ctx.moveTo(20, -100 + bob); ctx.lineTo(40, -96 + bob); ctx.lineTo(20, -95 + bob); ctx.closePath(); ctx.fill();
        if (o.rim) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(o.rim, o.rimA ?? 0.5); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.ellipse(1, -55, 20, 11, -0.35, 4.2, 5.8); ctx.stroke(); }
        ctx.restore(); };
      // ---- la lancha "La Garza": casco de madera, de perfil (proa hacia dir)
      const hullPath = (L, hh) => { ctx.beginPath(); ctx.moveTo(-L * 0.5, -hh * 0.92); ctx.quadraticCurveTo(0, -hh * 0.78, L * 0.52, -hh * 1.35); ctx.quadraticCurveTo(L * 0.44, hh * 0.1, L * 0.3, hh * 0.32); ctx.lineTo(-L * 0.36, hh * 0.32); ctx.quadraticCurveTo(-L * 0.5, hh * 0.1, -L * 0.5, -hh * 0.92); ctx.closePath(); };
      const hull = (x, y, L, dir, c, o) => { o = o || {}; const hh = L * 0.11; ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || 0); ctx.scale(dir, 1);
        if (o.ribs != null) { // solo el armazón (cuando lo construye su padre)
          const k = o.ribs; ctx.strokeStyle = C.rgba(o.rib || [255, 210, 160], 0.9); ctx.lineWidth = 7; ctx.shadowColor = C.rgba(o.rib || [255, 210, 160], 0.8); ctx.shadowBlur = 12; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(-L * 0.36, hh * 0.32); ctx.lineTo(-L * 0.36 + (L * 0.66) * Math.min(1, k * 1.5), hh * 0.32); ctx.stroke();
          for (let i = 0; i < 9; i++) { const q = (i + 0.5) / 9, a = C.clamp(k * 9 - i); if (a <= 0) continue; const xx = -L * 0.46 + q * L * 0.92, yt = -hh * (0.9 + 0.4 * Math.pow(q, 3)); ctx.globalAlpha = a; ctx.beginPath(); ctx.moveTo(xx, hh * 0.3); ctx.quadraticCurveTo(xx - 6, (yt + hh * 0.3) / 2, xx, yt); ctx.stroke(); }
          const gk = C.clamp(k * 2 - 1); if (gk > 0.01) { ctx.save(); ctx.shadowBlur = 0; ctx.beginPath(); ctx.rect(-L * 0.6, -hh * 2, L * 1.2 * gk, hh * 3); ctx.clip(); const g = ctx.createLinearGradient(0, -hh * 1.3, 0, hh * 0.4); g.addColorStop(0, "rgba(70,44,30,0.95)"); g.addColorStop(1, "rgba(12,8,8,0.95)"); ctx.fillStyle = g; hullPath(L, hh); ctx.fill();
            ctx.strokeStyle = "rgba(0,0,0,0.5)"; ctx.lineWidth = 1.5; for (let i = 1; i < 4; i++) { ctx.beginPath(); ctx.moveTo(-L * 0.55, -hh * 0.92 + i * hh * 0.32); ctx.quadraticCurveTo(0, -hh * 0.75 + i * hh * 0.3, L * 0.55, -hh * 1.3 + i * hh * 0.42); ctx.stroke(); } ctx.restore(); ctx.globalAlpha = gk; ctx.beginPath(); ctx.moveTo(-L * 0.5, -hh * 0.92); ctx.quadraticCurveTo(0, -hh * 0.78, L * 0.52, -hh * 1.35); ctx.stroke(); }
          ctx.restore(); return; }
        if (o.rim) { ctx.save(); ctx.translate(0, -2); ctx.fillStyle = C.rgba(o.rim, o.rimA ?? 0.6); hullPath(L * 1.01, hh); ctx.fill(); ctx.restore(); }
        const g = ctx.createLinearGradient(0, -hh * 1.3, 0, hh * 0.4); g.addColorStop(0, C.rgba(o.wood || [38, 26, 22], 1)); g.addColorStop(1, C.rgba([7, 5, 7], 1)); ctx.fillStyle = g; hullPath(L, hh); ctx.fill();
        ctx.save(); hullPath(L, hh); ctx.clip(); ctx.strokeStyle = "rgba(0,0,0,0.45)"; ctx.lineWidth = 1.5; for (let i = 1; i < 4; i++) { ctx.beginPath(); ctx.moveTo(-L * 0.55, -hh * 0.92 + i * hh * 0.32); ctx.quadraticCurveTo(0, -hh * 0.75 + i * hh * 0.3, L * 0.55, -hh * 1.3 + i * hh * 0.42); ctx.stroke(); }
        ctx.fillStyle = C.rgba(o.band || [120, 40, 34], 0.55); ctx.beginPath(); ctx.moveTo(-L * 0.55, -hh * 0.92); ctx.quadraticCurveTo(0, -hh * 0.78, L * 0.55, -hh * 1.35); ctx.lineTo(L * 0.55, -hh * 1.12); ctx.quadraticCurveTo(0, -hh * 0.56, -L * 0.55, -hh * 0.7); ctx.closePath(); ctx.fill();
        ctx.restore();
        if ((o.name ?? 1) > 0.01) { ctx.save(); ctx.scale(dir, 1); ctx.font = `700 ${Math.round(L * 0.038)}px Inter, sans-serif`; ctx.letterSpacing = "0.18em"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
          const nx = dir * L * 0.25; if ((o.nameGlow || 0) > 0.01) { ctx.shadowColor = "rgba(255,200,130,0.9)"; ctx.shadowBlur = 18 * o.nameGlow; } ctx.fillStyle = C.rgba([236, 214, 180], (o.name ?? 1) * (0.45 + 0.5 * (o.nameGlow || 0))); ctx.fillText("LA GARZA", nx, -hh * 0.38); ctx.restore(); }
        ctx.restore(); };
      // persona sentada en la lancha (el casco tapa las piernas): base = borda
      const sitter = (x, gy, h, o) => V.figure(ctx, x, gy + h / 180 * 70, h, Object.assign({ t: T, stance: 0.3, hunch: 0.25 }, o));
      // ---- muelles (profundidad 1): orilla izquierda (termina en x=330) y derecha (empieza en x=2250)
      const DKL = 330, DKR = 2250;
      const shore = (c, B, side) => { const s = side, e = s > 0 ? -60 : 2640, rimA = 0.35 + 0.45 * Math.max(B.d, B.e);
        ctx.save(); ctx.fillStyle = "#050407"; ctx.beginPath(); if (s > 0) { ctx.moveTo(-3400, 1400); ctx.lineTo(-3400, 838); for (let x = -3400; x <= e; x += 12) ctx.lineTo(x, 838 + 5 * V.fbm(x * 0.01, 3)); ctx.quadraticCurveTo(e + 60, 850, e + 120, WL + 20); ctx.lineTo(e + 120, 1400); }
          else { ctx.moveTo(6400, 1400); ctx.lineTo(6400, 838); for (let x = 6400; x >= e; x -= 12) ctx.lineTo(x, 838 + 5 * V.fbm(x * 0.01, 4)); ctx.quadraticCurveTo(e - 60, 850, e - 120, WL + 20); ctx.lineTo(e - 120, 1400); } ctx.closePath(); ctx.fill();
        if (rimA > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.strokeStyle = C.rgba(c.rim, rimA * 0.5); ctx.lineWidth = 2; ctx.beginPath(); for (let x = s > 0 ? -2000 : 4600; s > 0 ? x <= e : x >= e; x += 12 * s) { const y = 838 + 5 * V.fbm(x * 0.01, s > 0 ? 3 : 4); (x === (s > 0 ? -2000 : 4600)) ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.stroke(); ctx.globalCompositeOperation = "source-over"; }
        ctx.restore();
        V.grass(ctx, T, (x) => 840 + 5 * V.fbm(x * 0.01, s > 0 ? 3 : 4), s > 0 ? -1900 : e + 40, s > 0 ? e - 40 : 4600, { n: 90, h: 30, col: "#040306", seed: s > 0 ? 7 : 8 });
        // carrizos al borde del agua
        ctx.save(); ctx.strokeStyle = "#040306"; ctx.lineCap = "round"; const rr = C.rng(s > 0 ? 17 : 19); for (let i = 0; i < 26; i++) { const x = e + s * (40 + rr() * 140) * (rr() < 0.5 ? -1 : 0.4), hgt = 40 + rr() * 70, sw = Math.sin(T * 1.1 + i) * 5; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x, WL + 6); ctx.quadraticCurveTo(x + sw * 0.4, WL - hgt * 0.5, x + sw, WL - hgt); ctx.stroke(); if (rr() < 0.4) { ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x + sw, WL - hgt + 4); ctx.lineTo(x + sw * 1.05, WL - hgt - 14); ctx.stroke(); } } ctx.restore();
        // muelle de tablas
        const d0 = s > 0 ? e - 40 : DKR, d1 = s > 0 ? DKL : e + 40; ctx.save(); ctx.fillStyle = "#060408"; ctx.fillRect(d0, 838, d1 - d0, 12);
        for (let x = d0 + 10; x < d1; x += 86) { ctx.fillRect(x, 846, 9, WL + 40 - 846); } ctx.fillRect(s > 0 ? d1 - 10 : d0, 822, 10, WL + 40 - 822);
        if (rimA > 0.01) { ctx.globalCompositeOperation = "lighter"; ctx.fillStyle = C.rgba(c.rim, rimA * 0.7); ctx.fillRect(d0, 837, d1 - d0, 1.6); ctx.fillRect(s > 0 ? d1 - 1.5 : d0 + 8, 822, 1.5, 28); }
        ctx.restore(); };
      // ---- remo y remero (de pie en la popa)
      const rower = (x, gy, h, dir, c, B, o) => { o = o || {}; const s = h / 180, ph = o.ph ?? T * 1.7, row = o.row ?? 1, sw = Math.sin(ph) * row;
        const fy = gy + s * 10, fx = x;
        V.figure(ctx, fx, fy, h, Object.assign({ t: T, flip: dir < 0, lean: 0.1 + 0.1 * sw, hunch: 0.15, reach: 0.75 * row, reachA: 0.95 + 0.25 * sw, rim: c.rim, rimA: 0.75, light: dir, glow: 0.25, fill: "#050407", hair: "short", coat: "jacket", build: 1.12, seed: 2.7 }, o.fig || {}));
        if (row > 0.01) { const hx = fx + dir * s * (34 + 10 * sw), hy = fy - s * (104 - 4 * sw), wx = fx - dir * s * (110 + 40 * sw), wy = WL + 30;
          const ex = hx + (hx - wx) * 0.22, ey = hy + (hy - wy) * 0.22; ctx.save(); ctx.lineCap = "round"; ctx.strokeStyle = C.rgba(c.rim, 0.5); ctx.lineWidth = 5.5 * s / 1.4; ctx.beginPath(); ctx.moveTo(ex, ey - 1.5); ctx.lineTo(wx, wy - 1.5); ctx.stroke();
          ctx.strokeStyle = "#06040a"; ctx.lineWidth = 4.5 * s / 1.4; ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(wx, wy); ctx.stroke(); ctx.restore(); if (!o.refl) M.ripple(ctx, T, wx, WL + 4, 0.25 * row, C.mixc(c.rim, [255, 255, 255], 0.2), 0.5); } };
      // ---- la lancha completa: o = { x, dir, L, h, row, crew:[{dx,h,...}], lantern, name, nameGlow, ribs, empty, standDx }
      const boat = (c, B, o, refl) => { const L = o.L || 400, h = o.h || 270, dir = o.dir || 1, bob = Math.sin(T * 1.3) * 2.5, gy = WL - L * 0.11 * 0.85 + bob, rot = Math.sin(T * 1.1) * 0.008;
        const rx = o.x - dir * L * (o.standDx ?? 0.3), gyAt = (dx) => WL - L * 0.11 * (0.86 - 0.12 * Math.max(0, dx / L)) + bob;
        if (o.ribs == null) for (const p of (o.crew || [])) sitter(o.x + dir * p.dx, gyAt(p.dx), p.h, Object.assign({ flip: (p.face ?? 1) * dir < 0, rim: c.rim, rimA: 0.7, light: dir, fill: "#050407", seed: p.seed || 1 }, p));
        if (o.rower !== false && o.ribs == null) { if (o.sit) sitter(rx, gyAt(-L * 0.3), h * 0.97, Object.assign({ flip: dir < 0, rim: c.rim, rimA: 0.75, light: dir, fill: "#050407", hair: "short", build: 1.12, seed: 2.7, hunch: 0.45 }, o.fig || {}));
          else rower(rx, gy, h, dir, c, B, { row: o.row ?? 1, ph: o.ph, fig: o.fig, refl }); }
        hull(o.x, WL + bob, L, dir, c, { rot, rim: c.rim, rimA: 0.45 + 0.35 * Math.max(B.d, B.e), name: refl ? 0 : (o.name ?? 1), nameGlow: o.nameGlow, ribs: o.ribs });
        if (o.lantern > 0.01 && !refl) BO.lantern(ctx, o.x + dir * L * 0.44, gy - 46, o.lantern, T);
        if (o.lantern > 0.01 && !refl) { ctx.save(); ctx.strokeStyle = "#060408"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(o.x + dir * L * 0.4, gy + 4); ctx.lineTo(o.x + dir * L * 0.44, gy - 40); ctx.stroke(); ctx.restore(); }
        // estela
        if ((o.wake || 0) > 0.01 && !refl) { ctx.save(); ctx.globalCompositeOperation = "lighter"; ctx.lineCap = "round"; for (let i = 0; i < 7; i++) { const q = ((T * 0.6 + i / 7) % 1), xx = o.x - dir * (L * 0.5 + q * 360), ww = 30 + q * 120; ctx.strokeStyle = C.rgba(C.mixc(c.hor2, c.rim, 0.5), o.wake * 0.28 * (1 - q)); ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(xx - ww / 2, WL + 8 + q * 10); ctx.lineTo(xx + ww / 2, WL + 8 + q * 10); ctx.stroke(); } ctx.restore(); } };
      // ---- plano del río: todo junto
      // o: cam, d, e, bg, bridge {k, people, picado, lamps...}, boat {...} | null, shores [1,-1], under(c,B), over(c,B), screen(c,B), mist, herons [[x,s,flip]], noMid
      const shot = (o) => { const cam = o.cam, d = o.d ?? 0, e = o.e ?? 0; cam.y = Math.max(cam.y, 8 + (o.wl ?? 14) / cam.z); // la línea de agua nunca baja a los subtítulos
        const B = back(cam, d, Object.assign({ eve: e }, o.bg || {})); B.d = d; B.e = e; const c = B.c;
        water(cam, B, o.water);
        if (!o.noMid) midBanks(cam, B, o.mid);
        if (o.bridge) bridge(cam, B, o.bridge);
        V.haze(ctx, V.proj(cam, 0.55, 0, 730)[1], 40, c.hor, 0.28 + (o.mist || 0) * 0.4);
        if (o.far) V.camLayer(ctx, cam, o.far.depth || 0.75, () => o.far.fn(c, B));
        V.camLayer(ctx, cam, 1.0, () => {
          // reflejos
          ctx.save(); ctx.translate(0, 2 * WL + 4); ctx.scale(1, -1); ctx.globalAlpha = 0.26;
          if (o.boat) boat(c, B, o.boat, true); if (o.under) o.under(c, B, true);
          ctx.restore();
          const rr = C.rng(33); ctx.save(); for (let i = 0; i < 46; i++) { const y = WL + 6 + rr() * 150, x = (o.boat ? o.boat.x : 960) + (rr() - 0.5) * 900 + Math.sin(T * 1.4 + i) * 12, Lw = 40 + rr() * 140; ctx.fillStyle = C.rgba(C.mixc(c.mid, c.wBot, 0.6), 0.5); ctx.fillRect(x - Lw / 2, y, Lw, 2 + rr() * 2); } ctx.restore();
          for (const s of (o.shores ?? [1, -1])) shore(c, B, s);
          for (const hr of (o.herons || [])) heron(hr[0], hr[3] ?? WL + 2, hr[1], { flip: hr[2], rim: c.rim, rimA: 0.4, seed: hr[0] });
          if (o.under) o.under(c, B, false);
          if (o.boat) boat(c, B, o.boat, false);
          if (o.over) o.over(c, B);
        });
        V.haze(ctx, 900, 70, c.hor, 0.12 + (o.mist || 0) * 0.35);
        if (o.screen) o.screen(c, B);
        V.motes(ctx, T, { n: 60, alpha: 0.3 + 0.2 * Math.max(d, e), cam: cam, seed: 17, col: [255, 210, 160] });
        V.grade(ctx, { warm: 0.25 + 0.5 * Math.max(d, e), sun: [B.sx, B.sy], floorA: 0.6, cool: 0.2 });
        return B; };
      const follow = (wx, SX, z, y) => ({ x: wx - 960 - (SX - 960) / z, y: y ?? 0, z: z, fx: 960, fy: 864 });
      // tinte de recuerdo (sepia suave + bordes)
      const memory = (a) => { if (a <= 0.01) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = "soft-light"; ctx.fillStyle = C.rgba([230, 170, 100], 0.55 * a); ctx.fillRect(0, 0, W, H);
        ctx.globalCompositeOperation = "source-over"; const g = ctx.createRadialGradient(960, 560, 300, 960, 560, 1100); g.addColorStop(0, "rgba(40,24,14,0)"); g.addColorStop(1, `rgba(40,24,14,${0.75 * a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); };
      // luces que van de una persona a otra (la plática)
      const talk = (x0, y0, x1, y1, a, seed) => { if (a <= 0.01) return; const r = C.rng(seed || 5); ctx.save(); ctx.globalCompositeOperation = "lighter";
        for (let i = 0; i < 14; i++) { const sp = 0.25 + r() * 0.2, q = ((T * sp + r()) % 1), dirn = r() < 0.5, xa = dirn ? x0 : x1, ya = dirn ? y0 : y1, xb = dirn ? x1 : x0, yb = dirn ? y1 : y0,
          x = C.lerp(xa, xb, q), y = C.lerp(ya, yb, q) - Math.sin(q * 3.1416) * (30 + r() * 40), al = a * Math.sin(q * 3.1416);
          C.glow(ctx, x, y, 22, [255, 200, 140], 0.5 * al); ctx.fillStyle = C.rgba([255, 236, 200], 0.9 * al); ctx.beginPath(); ctx.arc(x, y, 2.6, 0, 6.283); ctx.fill(); } ctx.restore(); };
"""

TT = 'opacity: 0, y: 20, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.9, ease: "power3.out" }'

# ---------------------------------------------------------------- CH0 intro: el pueblo partido por el río; la lancha que va y viene; Elías; el puente
ST0 = """
      if (T < 12.9) {
        // A: plano general de madrugada: el río, las dos orillas con el pueblo, la lancha quieta en el muelle con su farol
        const cam = { x: K([[-1, -110], [12.9, -60]]), y: 0, z: K([[-1, 0.64], [12.9, 0.74]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.08 + 0.08 * P(0, 12.9), boat: { x: 540, dir: 1, h: 270, row: 0, sit: true, lantern: 1 }, mist: 0.5 });
        dip(PL(12.2, 12.9, 12.9, 13.6) + (1 - P(-1, 0.6)));
      } else if (T < 20.3) {
        // B: la lancha cruza en la neblina, antes del sol (va y viene)
        const bx = 700 + (T - 12.9) * 75, cam = follow(bx, 900, K([[12.9, 0.86], [20.3, 0.92]]), -10);
        shot({ cam, d: 0.18 + 0.1 * P(12.9, 20.3), boat: { x: bx, dir: 1, h: 270, lantern: 1, wake: 1, crew: [{ dx: 30, h: 230, hair: "bun", seed: 4 }, { dx: 110, h: 170, hair: "short", seed: 6, build: 0.9 }] }, mist: 0.6 });
        dip(PL(19.6, 20.3, 20.3, 21.0));
      } else if (T < 26.5) {
        // C: Elías de cerca, remando. Treinta años.
        const bx = 1100 + (T - 20.3) * 40, cam = follow(bx - 120, 960, K([[20.3, 1.16], [26.5, 1.24]]), -60);
        shot({ cam, d: 0.3 + 0.12 * P(20.3, 26.5), boat: { x: bx, dir: 1, h: 280, lantern: 0.8, wake: 1 }, mist: 0.4,
          screen: () => label("TREINTA  AÑOS", 960, 330, 26, [255, 226, 190], PL(23.3, 24.0, 25.8, 26.4)) });
        dip(PL(25.8, 26.5, 26.5, 27.2));
      } else if (T < 31.1) {
        // D: una mañana: la lancha vacía en el muelle; al fondo, el puente terminado
        const cam = { x: K([[26.5, -380], [31.1, -360]]), y: -40, z: K([[26.5, 0.9], [31.1, 0.86]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.55 + 0.15 * P(26.5, 31.1), boat: { x: 540, dir: 1, rower: false }, bridge: { k: 1, people: 18 }, mist: 0.3 });
        dip(PL(30.4, 31.1, 31.1, 31.8));
      } else {
        // E: plano abierto al amanecer: el puente con gente, la lancha sola
        const cam = { x: K([[31.1, -200], [39.4, -140]]), y: K([[31.1, -60], [39.4, -80]]), z: K([[31.1, 0.66], [39.4, 0.7]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.7 + 0.25 * P(31.1, 39.4), boat: { x: 540, dir: 1, h: 270, row: 0, sit: true, fig: { hunch: 0.6 } }, bridge: { k: 1, people: 22 } });
        dip(1 - P(31.1, 31.8));
      }
"""

# ---------------------------------------------------------------- CH1 la otra orilla: La Garza (su padre), los pasajeros, quién era
ST1 = """
      if (T < 8.3) {
        // A: Elías empuja la lancha al agua al amanecer; recuerdo: su padre armando el casco
        const memA = PL(2.0, 2.8, 7.4, 8.2);
        const cam = { x: K([[-1, -330], [8.3, -300]]), y: -40, z: K([[-1, 1.0], [8.3, 1.05]]), fx: 960, fy: 864 };
        if (memA < 0.5) {
          shot({ cam, d: 0.4, boat: { x: 540 + 70 * P(-0.5, 2.2), dir: 1, rower: false }, shores: [1, -1],
            over: (c) => V.figure(ctx, 262, 838, 280, { t: T, lean: 0.38 * (1 - P(1.6, 2.4)), hunch: 0.45, reach: 1 - P(1.4, 2.2) * 0.6, reachA: 1.6, rim: c.rim, rimA: 0.8, glow: 0.3, fill: "#050407", hair: "short", build: 1.12, seed: 2.7 }) });
        } else {
          // el padre, con el armazón de la lancha en la orilla (tinte de recuerdo)
          shot({ cam: { x: -330, y: -40, z: 1.04, fx: 960, fy: 864 }, d: 0.5, e: 0.4, shores: [1, -1],
            over: (c) => { const k = P(2.6, 7.2); ctx.save(); ctx.fillStyle = "#050407"; ctx.beginPath(); ctx.moveTo(-800, 1400); ctx.lineTo(-800, 838); for (let x = -800; x <= 1500; x += 12) ctx.lineTo(x, 838 + 4 * V.fbm(x * 0.01, 9)); ctx.quadraticCurveTo(1560, 850, 1620, WL + 20); ctx.lineTo(1620, 1400); ctx.closePath(); ctx.fill(); ctx.fillStyle = "#060408"; for (const x of [500, 860]) { ctx.beginPath(); ctx.moveTo(x - 26, 840); ctx.lineTo(x, 786); ctx.lineTo(x + 26, 840); ctx.lineTo(x + 18, 840); ctx.lineTo(x, 800); ctx.lineTo(x - 18, 840); ctx.closePath(); ctx.fill(); } ctx.fillRect(460, 782, 440, 8); ctx.restore();
              ctx.save(); ctx.lineWidth = 1; hull(680, 770, 560, 1, c, { ribs: k, rib: [255, 214, 164] }); ctx.restore();
              const sw = Math.sin(T * 5) * 0.25; V.figure(ctx, 1010, 838, 300, { t: T, flip: true, lean: 0.25, hunch: 0.5, reach: 0.9, reachA: 1.5 + sw, rim: c.rim, rimA: 0.9, glow: 0.4, fill: "#050407", hair: "short", build: 1.22, seed: 8.1 }); } });
          memory(1);
        }
        dip(Math.abs(memA - 0.5) < 0.5 ? 1 - Math.abs(memA - 0.5) * 2 : 0);
        dip(PL(7.6, 8.3, 8.3, 9.0) + (1 - P(-1, 0.5)));
      } else if (T < 17.6) {
        // B: cruzando con pasajeros: la del mercado, el niño con miedo, la señora a la que ayuda a bajar
        const bx = Math.min(2060, 760 + (T - 8.3) * 150), cam = follow(Math.min(bx, 1780), 900, 0.9, -20), dock = P(15.0, 15.6);
        shot({ cam, d: 0.5 + 0.1 * P(8.3, 17.6), boat: { x: bx, dir: 1, h: 270, row: 1 - dock, wake: 1 - dock,
          crew: [{ dx: -20, h: 236, hair: "long", bag: true, seed: 3 }, { dx: 50, h: 150, hair: "short", seed: 5, build: 0.85, hunch: 0.6 }, { dx: 120, h: 228, hair: "bun", seed: 9, hunch: 0.5 }] },
          screen: () => { label("LOS  MARTES,  AL  MERCADO", 960, 330, 24, [255, 226, 190], PL(10.8, 11.4, 12.6, 13.1)); label("EL  NIÑO  QUE  LE  TENÍA  MIEDO  AL  AGUA", 960, 330, 24, [255, 226, 190], PL(13.2, 13.7, 14.8, 15.2)); } });
        dip(PL(16.9, 17.6, 17.6, 18.3));
      } else if (T < 25.4) {
        // C: tres cruces: el enfermo de madrugada (farol), los novios, los niños a la escuela
        const k = T < 20.5 ? 0 : T < 22.8 ? 1 : 2, t0 = [17.6, 20.5, 22.8][k], bx = 820 + (T - t0) * 60, cam = follow(bx, 920, 1.0, -30);
        const crews = [[{ dx: 40, h: 226, hair: "short", seed: 11, hunch: 0.8, coat: "long" }, { dx: 110, h: 230, hair: "bun", seed: 12 }],
          [{ dx: 30, h: 240, hair: "short", seed: 13, build: 1.05 }, { dx: 100, h: 232, hair: "long", seed: 14, coat: "long" }],
          [{ dx: -10, h: 160, hair: "short", seed: 15, bag: true, build: 0.85 }, { dx: 60, h: 150, hair: "long", seed: 16, bag: true, build: 0.8 }, { dx: 130, h: 165, hair: "short", seed: 17, bag: true, build: 0.85 }]];
        shot({ cam, d: [0.05, 0.85, 0.6][k], e: [0, 0.6, 0][k], boat: { x: bx, dir: 1, h: 270, wake: 1, lantern: k === 0 ? 1 : 0, crew: crews[k] },
          over: (c) => { if (k === 1) { // velo de la novia y flores
              ctx.save(); ctx.globalCompositeOperation = "lighter"; const vx = bx + 100, vy = WL - 44 - 232 / 180 * 112; const g = ctx.createLinearGradient(vx, vy, vx - 70, vy + 120); g.addColorStop(0, "rgba(255,240,225,0.5)"); g.addColorStop(1, "rgba(255,240,225,0)"); ctx.fillStyle = g;
              ctx.beginPath(); ctx.moveTo(vx + 6, vy - 26); ctx.quadraticCurveTo(vx - 40, vy + 10, vx - 76 + Math.sin(T * 2) * 6, vy + 120); ctx.lineTo(vx - 20, vy + 110); ctx.quadraticCurveTo(vx - 6, vy + 30, vx + 10, vy - 18); ctx.closePath(); ctx.fill(); ctx.restore(); } },
          screen: () => label(["DE  MADRUGADA", "EL  DÍA  DE  SU  BODA", "RUMBO  A  LA  ESCUELA"][k], 960, 330, 24, [255, 226, 190], P(t0 + 0.3, t0 + 0.8) * (1 - P(t0 + 2.0, t0 + 2.4)) * (k === 2 ? 1 : 1)) });
        dip(PL(t0 - 0.01, t0, t0, t0 + 0.4) * (k ? 1 : 0) + (k < 2 ? PL([20.1, 22.4][k], [20.5, 22.8][k], 30, 31) : 0) + PL(24.8, 25.4, 25.4, 26.0));
      } else if (T < 33.6) {
        // D: él solo al amanecer, empujando la lancha al agua: sabía quién era
        const cam = { x: K([[25.4, -300], [33.6, -330]]), y: -60, z: K([[25.4, 1.12], [33.6, 1.2]]), fx: 960, fy: 864 };
        const push = P(26.5, 30.5) * 80;
        shot({ cam, d: 0.75 + 0.15 * P(25.4, 33.6), boat: { x: 535 + push, dir: 1, rower: false },
          over: (c) => V.figure(ctx, 262, 838, 290, { t: T, lean: 0.42 * (1 - P(30, 31)), hunch: 0.5, reach: 1, reachA: 1.6, rim: c.rim, rimA: 0.9, glow: 0.4, fill: "#050407", hair: "short", build: 1.12, seed: 2.7 }) });
        dip(PL(32.9, 33.6, 33.6, 34.3));
      } else {
        // E: una sola orilla: él en el muelle, de pie junto a su lancha, y el río enorme
        const cam = { x: K([[33.6, -420], [42.8, -380]]), y: K([[33.6, -40], [42.8, -80]]), z: K([[33.6, 0.84], [42.8, 0.8]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.85 + 0.1 * P(33.6, 42.8), boat: { x: 560, dir: 1, rower: false }, shores: [1],
          over: (c) => V.figure(ctx, 250, 838, 280, { t: T, rim: c.rim, rimA: 0.9, glow: 0.4, fill: "#050407", hair: "short", build: 1.12, seed: 2.7, pockets: 0.8 }) });
        dip(1 - P(33.6, 34.3));
      }
"""

# ---------------------------------------------------------------- CH2 el puente: ingenieros, el puente crece, se ríe, la inauguración, 20 min vs 5 min, ninguno
ST2 = """
      if (T < 9.2) {
        // A: los ingenieros miden el río y clavan estacas; Elías los mira desde la lancha
        const cam = { x: K([[-1, -200], [9.2, -160]]), y: -40, z: K([[-1, 0.95], [9.2, 1.0]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.65, boat: { x: 1080, dir: -1, h: 270, row: 0, sit: true }, shores: [1, -1],
          over: (c) => { const st = P(5.6, 8.2); // estacas en el agua
              ctx.save(); ctx.fillStyle = "#060408"; for (let i = 0; i < 6; i++) { const a = C.clamp(st * 6 - i); if (a <= 0) continue; const x = 420 + i * 120, hh = 34 * a; ctx.fillRect(x - 4, WL - hh, 8, hh + 10); ctx.fillStyle = C.rgba([255, 120, 80], 0.8 * a); ctx.fillRect(x - 4, WL - hh, 8, 5); ctx.fillStyle = "#060408"; } ctx.restore();
              // teodolito y dos ingenieros con casco
              ctx.save(); ctx.strokeStyle = "#060408"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(160, 838); ctx.lineTo(176, 770); ctx.lineTo(192, 838); ctx.moveTo(176, 770); ctx.lineTo(176, 838); ctx.stroke(); ctx.fillStyle = "#060408"; ctx.fillRect(166, 756, 26, 14); ctx.restore();
              V.figure(ctx, 128, 838, 270, { t: T, lean: 0.15, hunch: 0.4, reach: 0.6, reachA: 1.5, rim: c.rim, rimA: 0.8, fill: "#050407", hair: "bun", build: 1.05, seed: 21 });
              V.figure(ctx, 300 + 20 * Math.sin(T * 0.4), 838, 262, { t: T, rim: c.rim, rimA: 0.8, fill: "#050407", hair: "bun", build: 1.0, seed: 22, reach: 0.5 * (0.5 + 0.5 * Math.sin(T * 2)), reachA: 1.2, bag: true }); } });
        dip(PL(8.6, 9.2, 9.2, 9.8) + (1 - P(-1, 0.5)));
      } else if (T < 21.7) {
        // B: el puente crece (lapso); C: Elías se ríe con sus pasajeros
        const k = P(9.2, 14.2) * 0.93 + P(19.4, 21.2) * 0.07, cam = { x: K([[9.2, -40], [14.2, -10], [21.7, 220]]), y: K([[9.2, -80], [21.7, -40]]), z: K([[9.2, 0.7], [14.2, 0.74], [16, 0.92], [21.7, 0.98]]), fx: 960, fy: 864 };
        const bx = 900 + (T - 9.2) * 28;
        shot({ cam, d: 0.5 + 0.25 * Math.sin(T * 1.2) ** 2 * (1 - P(14, 15)) , bridge: { k }, boat: { x: bx, dir: 1, h: 270, wake: 1, crew: [{ dx: 20, h: 232, hair: "long", seed: 3, look: 0.2 }, { dx: 110, h: 236, hair: "short", seed: 31, build: 1.1, flip: true, face: -1 }] },
          screen: () => { label("ESTACAS,  PILARES,  CONCRETO", 960, 330, 24, [255, 226, 190], PL(10.0, 10.6, 13.6, 14.2)); } });
        dip(PL(21.1, 21.7, 21.7, 22.4));
      } else if (T < 28.6) {
        // D: tardaron dos años. La inauguración: todo el pueblo cruza caminando, con música (papel picado)
        const cam = { x: K([[21.7, 60], [28.6, -40]]), y: 0, z: K([[21.7, 2.0], [28.6, 2.1]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.8, bridge: { k: 1, people: 46, picado: 1, pspeed: 1.1, pseed: 7 }, boat: null, shores: [],
          screen: () => { label("DOS  AÑOS  DESPUÉS", 960, 330, 26, [255, 226, 190], PL(21.9, 22.5, 24.6, 25.2)); } });
        dip(PL(28.0, 28.6, 28.6, 29.2));
      } else if (T < 34.0) {
        // E: veinte minutos de remo contra cinco a pie
        const cam = { x: -60, y: -80, z: 0.72, fx: 960, fy: 864 }, bx = 640 + (T - 28.6) * 22;
        shot({ cam, d: 0.85, bridge: { k: 1, people: 30, pspeed: 2.2, pseed: 9 }, boat: { x: bx, dir: 1, h: 270, wake: 1, crew: [{ dx: 60, h: 230, hair: "bun", seed: 41 }] },
          screen: () => { const a = PL(29.0, 29.6, 33.3, 33.9), b = PL(31.4, 32.0, 33.3, 33.9);
            label("EN  LANCHA  ·  20  MIN", 960, 330, 26, [255, 226, 190], a); label("A  PIE  ·  5  MIN", 960, 380, 26, [255, 236, 200], b); } });
        dip(PL(33.4, 34.0, 34.0, 34.6));
      } else if (T < 39.5) {
        // F: al día siguiente, tres pasajeros; a la semana, ninguno
        const k = T < 36.8 ? 0 : 1, cam = follow(k ? 560 : 760, 960, 1.04, -30), bx = k ? 560 : 680 + (T - 34) * 30;
        shot({ cam, d: k ? 0.55 : 0.7, bridge: { k: 1, people: 30 }, boat: k ? { x: 560, dir: 1, h: 270, sit: true, fig: { hunch: 0.7 } } : { x: bx, dir: 1, h: 270, wake: 1, crew: [{ dx: -10, h: 226, hair: "short", seed: 51 }, { dx: 60, h: 232, hair: "long", seed: 52 }, { dx: 130, h: 224, hair: "bun", seed: 53 }] },
          screen: () => { label(k ? "A  LA  SEMANA  ·  NINGUNO" : "AL  DÍA  SIGUIENTE  ·  TRES", 960, 330, 26, [255, 226, 190], k ? PL(37.0, 37.5, 38.9, 39.4) : PL(34.3, 34.9, 36.2, 36.7)); } });
        dip(PL(36.2, 36.8, 36.8, 37.3) + PL(38.9, 39.5, 39.5, 40.1));
      } else {
        // G: atardece; el puente iluminado y lleno; la lancha amarrada, vacía
        const cam = { x: K([[39.5, -220], [46.8, -180]]), y: K([[39.5, -60], [46.8, -90]]), z: K([[39.5, 0.76], [46.8, 0.72]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.15, e: 0.7 - 0.5 * P(39.5, 46.8), bridge: { k: 1, people: 34, lamps: P(40, 43) }, boat: { x: 560, dir: 1, rower: false, name: 0.7 } });
        dip(1 - P(39.5, 40.1));
      }
"""

# ---------------------------------------------------------------- CH3 la lancha vacía: baja al muelle, limpia, mira el puente, en medio del río, la esposa, quién era sin él
ST3 = """
      if (T < 8.2) {
        // A: antes del sol, baja caminando al muelle con su farol
        const wx = -120 + (T + 1) * 34, cam = follow(Math.max(wx, 60), 860, 1.0, -40);
        shot({ cam, d: 0.08 + 0.05 * P(0, 8), boat: { x: 560, dir: 1, rower: false, name: 0.6 }, bridge: { k: 1, lamps: 0.6 },
          over: (c) => { V.figure(ctx, wx, 838, 280, { t: T, walk: wx / stride(280), hunch: 0.35, rim: c.rim, rimA: 0.7, glow: 0.2, fill: "#050407", hair: "short", build: 1.12, seed: 2.7 }); BO.lantern(ctx, wx + 22, 838 - 120, 0.9, T); } });
        dip(PL(7.6, 8.2, 8.2, 8.8) + (1 - P(-1, 0.5)));
      } else if (T < 14.8) {
        // B: limpia La Garza, revisa los remos, se sienta a esperar
        const cam = { x: -330, y: -110, z: K([[8.2, 1.3], [14.8, 1.38]]), fx: 960, fy: 864 }, sitk = P(12.0, 12.8), scrub = (1 - sitk) * Math.sin(T * 6);
        shot({ cam, d: 0.18, boat: { x: 600, dir: 1, h: 280, rower: sitk > 0.5 ? undefined : false, sit: true, fig: { hunch: 0.6 }, lantern: 0.7 },
          over: (c) => { if (sitk <= 0.5) V.figure(ctx, 500, WL - 34, 280, { t: T, lean: 0.5, hunch: 0.7, reach: 0.8, reachA: 1.0 + 0.25 * scrub, rim: c.rim, rimA: 0.7, glow: 0.2, fill: "#050407", hair: "short", build: 1.12, seed: 2.7 });
            // remos recargados
            ctx.save(); ctx.strokeStyle = "#060408"; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(700, WL - 40); ctx.lineTo(880, WL - 120); ctx.moveTo(712, WL - 36); ctx.lineTo(900, WL - 100); ctx.stroke(); ctx.restore(); } });
        dip(PL(14.2, 14.8, 14.8, 15.4));
      } else if (T < 23.6) {
        // C: desde la lancha ve el puente lleno de gente; algunos lo saludan; él no responde
        const cam = { x: K([[14.8, -300], [23.6, -260]]), y: K([[14.8, -240], [23.6, -250]]), z: K([[14.8, 1.06], [23.6, 1.12]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.45 + 0.1 * P(14.8, 23.6), bridge: { k: 1, people: 40, pseed: 13,
          bridgeExtra: (c) => { const wa = PL(19.2, 19.8, 21.4, 22.0); if (wa <= 0.01) return; // dos que saludan
            for (const x of [820, 1060]) { V.figure(ctx, x, 613, 62, { t: T, flip: x > 900, reach: 1, reachA: 2.6 + 0.3 * Math.sin(T * 8 + x), rim: c.rim, rimA: 0.8, fill: "#08070b", hair: x > 900 ? "long" : "short", seed: x }); } } },
          boat: { x: 600, dir: 1, h: 280, sit: true, fig: { hunch: 0.7, look: 0.15 } } });
        dip(PL(23.0, 23.6, 23.6, 24.2));
      } else if (T < 31.0) {
        // D: a la mitad del río, quieto, sin ir a ninguna orilla (plano muy abierto, neblina)
        const cam = { x: K([[23.6, 120], [31, 140]]), y: K([[23.6, -100], [31, -120]]), z: K([[23.6, 0.5], [31, 0.54]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.3, boat: { x: 1220, dir: 1, h: 270, sit: true, fig: { hunch: 0.8 } }, bridge: { k: 1, people: 14 }, mist: 1 });
        dip(PL(30.4, 31.0, 31.0, 31.6));
      } else if (T < 37.0) {
        // E: de noche, en la casa: la esposa en la puerta le pregunta; él en el escalón, sin respuesta
        const cam = { x: K([[31, -80], [37, -60]]), y: -60, z: K([[31, 1.0], [37, 1.05]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.02, shores: [], bg: { win: 0.9 }, water: { gl: 0.3 },
          over: (c) => { ctx.save(); ctx.fillStyle = "#07060a"; ctx.beginPath(); ctx.moveTo(-600, 1400); ctx.lineTo(-600, 840); for (let x = -600; x <= 2600; x += 12) ctx.lineTo(x, 842 + 4 * V.fbm(x * 0.01, 9)); ctx.lineTo(2600, 1400); ctx.closePath(); ctx.fill();
              // la casa de adobe con techo de teja
              ctx.fillStyle = "#0a080c"; ctx.fillRect(660, 600, 640, 244); ctx.beginPath(); ctx.moveTo(630, 606); ctx.lineTo(1330, 606); ctx.lineTo(1300, 570); ctx.lineTo(660, 570); ctx.closePath(); ctx.fill();
              const g = ctx.createLinearGradient(0, 660, 0, 840); g.addColorStop(0, "rgba(255,190,120,0.95)"); g.addColorStop(1, "rgba(220,140,80,0.8)"); ctx.fillStyle = g; ctx.fillRect(1010, 664, 100, 176); ctx.fillRect(760, 680, 80, 70);
              ctx.fillStyle = "#0a080c"; ctx.fillRect(797, 680, 6, 70); ctx.fillRect(760, 712, 80, 5);
              ctx.globalCompositeOperation = "lighter"; C.glow(ctx, 1060, 800, 260, [255, 170, 90], 0.3); ctx.globalCompositeOperation = "source-over";
              ctx.fillStyle = "#0b090d"; ctx.fillRect(990, 838, 150, 10); ctx.restore();
              V.figure(ctx, 1072, 838, 262, { t: T, flip: true, hair: "bun", coat: "long", build: 0.95, rim: [255, 190, 120], rimA: 0.95, light: 1, glow: 0.5, fill: "#050407", seed: 61, reach: 0.25 * PL(31.4, 32.0, 33.6, 34.2), reachA: 1.3 });
              V.figure(ctx, 880, 846 + 270 / 180 * 40, 270, { t: T, hunch: 0.8, stance: 0.3, rim: [255, 190, 120], rimA: 0.7, light: 1, glow: 0.2, fill: "#050407", hair: "short", build: 1.12, seed: 2.7, look: -0.2 });
              ctx.save(); ctx.fillStyle = "#07060a"; ctx.fillRect(820, 846, 140, 40); ctx.restore(); } });
        dip(PL(36.4, 37.0, 37.0, 37.6));
      } else {
        // F: de cerca, en la neblina: su reflejo roto por las ondas. No sabía quién era sin él.
        const cam = { x: -340, y: K([[37, -150], [43.8, -170]]), z: K([[37, 1.4], [43.8, 1.5]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.22 + 0.1 * P(37, 43.8), boat: { x: 640, dir: 1, h: 280, sit: true, fig: { hunch: 0.9, look: -0.3 } }, mist: 0.8 });
        dip(1 - P(37.0, 37.6));
      }
"""

# ---------------------------------------------------------------- CH4 la pregunta: Paloma, su abuela, "usted la acompañaba", el puente no pregunta, La Garza con otros ojos
ST4 = """
      const elias = (c, x, o) => sitter(x, WL - 34, 280, Object.assign({ rim: c.rim, rimA: 0.85, glow: 0.3, fill: "#050407", hair: "short", build: 1.12, seed: 2.7, hunch: 0.6 }, o || {}));
      if (T < 13.6) {
        // A: tarde dorada: la niña camina por el muelle hacia él; B: recuerdo: él y la abuela en la lancha, años atrás
        const memA = PL(9.0, 9.6, 13.0, 13.6);
        if (memA < 0.5) {
          const gx = Math.min(250, -220 + (T + 1) * 60), cam = { x: K([[-1, -380], [9, -330]]), y: -50, z: K([[-1, 1.0], [9, 1.06]]), fx: 960, fy: 864 };
          shot({ cam, d: 0.2, e: 1, boat: { x: 600, dir: 1, h: 280, sit: true, fig: { hunch: 0.6, look: P(3, 4) * 0.1 } }, shores: [1, -1],
            over: (c) => V.figure(ctx, gx, 838, 190, { t: T, walk: gx < 249 ? gx / stride(190) : undefined, hair: "long", coat: "jacket", build: 0.85, rim: c.rim, rimA: 0.95, glow: 0.4, fill: "#050407", seed: 71 }) });
        } else {
          const bx = 820 + (T - 9.6) * 40, cam = follow(bx, 960, 1.05, -40);
          shot({ cam, d: 0.6, e: 0.5, boat: { x: bx, dir: 1, h: 270, wake: 1, fig: { hair: "short" }, crew: [{ dx: 70, h: 236, hair: "bun", seed: 72, flip: true, face: -1 }] },
            screen: () => label("VEINTE  AÑOS  CRUZÁNDOLA", 960, 330, 24, [255, 226, 190], PL(10.1, 10.6, 12.2, 12.8)) });
          memory(1);
        }
        dip(Math.abs(memA - 0.5) < 0.5 ? 1 - Math.abs(memA - 0.5) * 2 : 0);
        dip(1 - P(-1, 0.5));
      } else if (T < 22.2) {
        // C: la niña de pie en el muelle le habla; él sentado en la lancha la escucha
        const cam = { x: K([[13.6, -330], [22.2, -310]]), y: K([[13.6, -110], [22.2, -120]]), z: K([[13.6, 1.3], [22.2, 1.36]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.2, e: 0.95, boat: { x: 640, dir: 1, rower: false }, shores: [1, -1],
          over: (c) => { elias(c, 520, { flip: true, look: 0.15 + 0.05 * Math.sin(T) }); V.figure(ctx, 300, 838, 190, { t: T, hair: "long", build: 0.85, rim: c.rim, rimA: 0.95, glow: 0.4, fill: "#050407", seed: 71, reach: 0.3 * PL(14, 14.6, 17.4, 18), reachA: 1.4 }); } });
        dip(PL(21.6, 22.2, 22.2, 22.8) + (1 - P(13.6, 14.2)));
      } else if (T < 28.0) {
        // D: recuerdo: en la lancha, la abuela le cuenta sus cosas; él pregunta cómo está (luces que van y vienen)
        const bx = 860 + (T - 22.2) * 30, cam = follow(bx, 960, 1.2, -60);
        shot({ cam, d: 0.55, e: 0.6, boat: { x: bx, dir: 1, h: 270, row: 0.5, fig: { look: 0.05 }, crew: [{ dx: 70, h: 236, hair: "bun", seed: 72, flip: true, face: -1, reach: 0.3 + 0.2 * Math.sin(T * 2), reachA: 1.3 }] },
          screen: () => { const [x0, y0] = V.proj(cam, 1, bx - 120, WL - 240), [x1, y1] = V.proj(cam, 1, bx + 70, WL - 190); talk(x0, y0, x1, y1, PL(22.6, 23.4, 27.4, 28.0), 8); } });
        memory(1);
        dip(PL(27.4, 28.0, 28.0, 28.6) + (1 - P(22.2, 22.8)));
      } else if (T < 34.3) {
        // E: en el puente nadie pregunta nada (gente que pasa de prisa) · abajo, en la lancha, la plática
        const cam = { x: K([[28, -40], [34.3, -20]]), y: K([[28, -220], [34.3, -200]]), z: K([[28, 1.0], [34.3, 1.04]]), fx: 960, fy: 864 }, bx = 900 + (T - 28) * 20;
        shot({ cam, d: 0.3, e: 0.8, bridge: { k: 1, people: 44, pspeed: 2.0, pseed: 21 }, boat: { x: bx, dir: 1, h: 270, row: 0.5, crew: [{ dx: 70, h: 236, hair: "bun", seed: 72, flip: true, face: -1 }] },
          screen: () => { const [x0, y0] = V.proj(cam, 1, bx - 120, WL - 240), [x1, y1] = V.proj(cam, 1, bx + 70, WL - 190); talk(x0, y0, x1, y1, PL(28.4, 29.2, 33.8, 34.3) * 0.9, 9); } });
        dip(PL(33.7, 34.3, 34.3, 34.9));
      } else {
        // F: esa noche: Elías con el farol mira La Garza; el nombre se enciende
        const cam = { x: K([[34.3, -360], [44, -350]]), y: K([[34.3, -110], [44, -140]]), z: K([[34.3, 1.24], [44, 1.34]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.02, boat: { x: 680, dir: 1, rower: false, nameGlow: P(36, 40), name: 1 }, bridge: { k: 1, lamps: 0.8 }, shores: [1, -1],
          over: (c) => { V.figure(ctx, 320, 838, 285, { t: T, hunch: 0.3, look: -0.25, rim: [255, 190, 120], rimA: 0.85, light: 1, glow: 0.4, fill: "#050407", hair: "short", build: 1.12, seed: 2.7, reach: 0.5, reachA: 1.25 }); BO.lantern(ctx, 380, 838 - 128, 1, T); } });
        dip(1 - P(34.3, 34.9));
      }
"""

# ---------------------------------------------------------------- CH5 río abajo: islas y garzas, los niños, los viejos, Paloma rema, le gritan su nombre
ST5 = """
      // río abajo: sin puente ni pueblo grande; islas con carrizo y garzas
      const isles = (c, B) => { const col = C.mixc(c.hor, [10, 8, 12], 0.86); ctx.save(); ctx.fillStyle = C.rgba(col, 1);
        for (const [x, w, s] of [[200, 520, 3], [1500, 640, 5], [2900, 560, 7]]) { ctx.beginPath(); ctx.moveTo(x - w / 2, 790); for (let xx = x - w / 2; xx <= x + w / 2; xx += 10) { const q = (xx - x) / (w / 2); ctx.lineTo(xx, 790 - (1 - q * q) * (30 + 14 * V.fbm(xx * 0.02, s))); } ctx.closePath(); ctx.fill();
          ctx.save(); ctx.beginPath(); ctx.rect(x - w, 0, w * 2, 790 - 14); ctx.clip(); V.treeline(ctx, { base: 790 - 12, x0: x - w * 0.35, x1: x + w * 0.35, h: 60, col, seed: s, noHouseIn: [-9e4, 9e4] }); ctx.restore(); }
        ctx.restore(); };
      const fly = (x0, y0, vx, s, n, seed, c, a) => { const r = C.rng(seed); for (let i = 0; i < n; i++) { const ox = r() * 300, oy = r() * 90, ph = T * 5 + r() * 6, x = x0 + ox + vx * T, y = y0 + oy + Math.sin(T * 0.8 + i) * 8;
        ctx.save(); ctx.globalAlpha = a; V.bird(ctx, x, y, s, ph, { vx: vx / 30, fill: "#09080c", span: 1.3 }); ctx.restore(); } };
      if (T < 8.0) {
        // A: amanece: empuja La Garza río abajo, lejos del muelle de siempre; el puente queda atrás
        const bx = 700 + P(1, 8) * 380, cam = follow(bx, 900, K([[-1, 0.9], [8, 0.82]]), -30);
        shot({ cam, d: 0.55 + 0.25 * P(-1, 8), bridge: { k: 1, people: 16, pa: 1 - P(3, 8) }, boat: { x: bx, dir: 1, h: 275, wake: P(1, 2), row: P(1, 2) } });
        dip(PL(7.4, 8.0, 8.0, 8.6) + (1 - P(-1, 0.5)));
      } else if (T < 16.6) {
        // B: islas, nidos de garzas, pueblos chiquitos
        const bx = 900 + (T - 8) * 40, cam = follow(bx, 900, 0.84, -60);
        shot({ cam, d: 0.85, bg: { noTown: true, sunX: 1000 }, noMid: true, boat: { x: bx, dir: 1, h: 270, wake: 1 }, far: { depth: 0.7, fn: (c, B) => { isles(c, B); for (const [x, s] of [[120, 0.7], [260, 0.8], [1420, 0.75], [1600, 0.7]]) heron(x, 790, s, { rim: c.rim, rimA: 0.5, flip: x > 1000, seed: x }); } },
          herons: [[1500, 1.15, true], [1640, 1.0, false]],
          screen: (c) => { fly(-200, 330, 60, 0.9, 5, 3, c, P(9, 10.5)); label("RÍO  ABAJO", 960, 330, 26, [255, 226, 190], 0); } });
        dip(PL(16.0, 16.6, 16.6, 17.2));
      } else if (T < 26.0) {
        // C: los niños de la escuela, luego los viejos, luego Paloma aprende a remar
        const k = T < 19.8 ? 0 : T < 22.9 ? 1 : 2, t0 = [16.6, 19.8, 22.9][k], bx = 820 + (T - t0) * 40, cam = follow(bx, 960, 1.02, -40);
        const crews = [[{ dx: -10, h: 160, hair: "short", seed: 81, bag: true, build: 0.85, look: 0.2 }, { dx: 55, h: 150, hair: "long", seed: 82, bag: true, build: 0.8 }, { dx: 120, h: 165, hair: "short", seed: 83, bag: true, build: 0.85, look: 0.15 }],
          [{ dx: 20, h: 222, hair: "short", seed: 84, hunch: 0.9 }, { dx: 110, h: 226, hair: "bun", seed: 85, hunch: 0.8 }], []];
        shot({ cam, d: 0.9, bg: { noTown: true, sunX: 1000 }, noMid: true, far: { depth: 0.7, fn: isles },
          boat: k < 2 ? { x: bx, dir: 1, h: 270, wake: 1, crew: crews[k] } : { x: bx, dir: 1, h: 190, wake: 1, fig: { hair: "long", build: 0.85, seed: 71 }, crew: [{ dx: -40, h: 280, hair: "short", build: 1.12, seed: 2.7, look: 0.1 }] },
          screen: () => label(["LOS  NIÑOS  DE  LA  ESCUELA", "LOS  QUE  QUERÍAN  VOLVER  A  VER  SU  ORILLA", "PALOMA"][k], 960, 330, 24, [255, 226, 190], P(t0 + 0.3, t0 + 0.8) * (1 - P(t0 + 2.4, t0 + 2.9))) });
        dip((k ? PL(t0 - 0.01, t0, t0, t0 + 0.4) : 0) + (k < 2 ? PL([19.4, 22.5][k], [19.8, 22.9][k], 30, 31) : 0) + PL(25.4, 26.0, 26.0, 26.6));
      } else if (T < 37.0) {
        // D: vuelve a pasar cerca del puente: saluda a la gente; desde arriba alguien le grita su nombre
        const bx = 760 + (T - 26) * 34, cam = { x: K([[26, -100], [37, 120]]), y: K([[26, -230], [37, -200]]), z: K([[26, 1.0], [37, 1.06]]), fx: 960, fy: 864 }, wave = PL(29.0, 29.6, 31.0, 31.6);
        shot({ cam, d: 0.8, bridge: { k: 1, people: 30, pseed: 33, bridgeExtra: (c) => { const a = PL(32.6, 33.2, 36.2, 36.8); if (a <= 0.01) return; V.figure(ctx, 1040, 613, 64, { t: T, flip: true, reach: 1, reachA: 2.7 + 0.3 * Math.sin(T * 9), rim: c.rim, rimA: 0.9, fill: "#08070b", hair: "long", seed: 5 });
              ctx.save(); ctx.globalAlpha = a; ctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 3; i++) { const q = ((T * 0.9 + i / 3) % 1); ctx.strokeStyle = C.rgba([255, 226, 190], 0.6 * (1 - q)); ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(1040, 560, 14 + q * 50, 2.0, 2.9); ctx.stroke(); } ctx.restore(); } },
          boat: { x: bx, dir: 1, h: 275, wake: 1, row: 1 - wave, fig: { reach: wave > 0.01 ? 1 : 0.75, reachA: wave > 0.01 ? 2.6 + 0.3 * Math.sin(T * 7) : undefined, look: 0.3 * P(32.8, 33.6) }, crew: [{ dx: 80, h: 160, hair: "short", seed: 81, bag: true, build: 0.85 }] },
          screen: () => label("¡ELÍAS!", 960, 330, 36, [255, 236, 200], PL(33.2, 33.6, 36.0, 36.6), true) });
        dip(PL(36.4, 37.0, 37.0, 37.6));
      } else {
        // E: el río dorado se abre hacia el amanecer; La Garza va hacia otro lado
        const bx = 900 + (T - 37) * 40, cam = { x: K([[37, 60], [43, 120]]), y: K([[37, -80], [43, -110]]), z: K([[37, 0.72], [43, 0.68]]), fx: 960, fy: 864 };
        shot({ cam, d: 1, bg: { noTown: true, sunX: 1100, sunY: 650, rays: 0.3 }, noMid: true, far: { depth: 0.7, fn: isles }, boat: { x: bx, dir: 1, h: 270, wake: 1 }, herons: [[300, 1.0, false]] });
        dip(1 - P(37, 37.6));
      }
"""

# ---------------------------------------------------------------- CH6 cierre: el puente sigue ahí; él lo cruza en domingo; tú también tuviste un río; en medio del río; rema hacia otro lado
ST6 = """
      if (T < 8.2) {
        // A: domingo: Elías cruza el puente caminando con los demás, rumbo al mercado
        const ex = 700 + (T + 1) * 26, cam = { x: (ex - 960) / 0.55 * 0.9, y: 0, z: K([[-1, 2.1], [8.2, 2.2]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.9, bridge: { k: 1, people: 40, pseed: 41, pmask: (x) => Math.abs(x - ex) < 40 ? 1 : 0,
          bridgeExtra: (c) => V.figure(ctx, ex, 613, 80, { t: T, walk: ex / stride(80), rim: [255, 220, 170], rimA: 1, glow: 0.9, fill: "#08070b", hair: "short", build: 1.12, seed: 2.7, bag: true }) },
          boat: null, shores: [] });
        dip(PL(7.6, 8.2, 8.2, 8.8) + (1 - P(-1, 0.6)));
      } else if (T < 13.0) {
        // B: desde abajo: la lancha bajo el puente; él mira hacia arriba, tranquilo
        const cam = { x: K([[8.2, 100], [13, 120]]), y: K([[8.2, -150], [13, -170]]), z: K([[8.2, 1.18], [13, 1.24]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.95, bridge: { k: 1, people: 26, pseed: 43 }, boat: { x: 1120, dir: 1, h: 280, row: 0.3, fig: { look: 0.45 } } });
        dip(PL(12.4, 13.0, 13.0, 13.6));
      } else if (T < 27.0) {
        // C: tú: alguien en la orilla al anochecer, junto a su propio río; un día llega un puente
        const cam = { x: K([[13, -260], [27, -200]]), y: K([[13, -60], [27, -90]]), z: K([[13, 0.92], [27, 0.86]]), fx: 960, fy: 864 }, k = P(21.4, 25.0);
        shot({ cam, d: 0.12, e: 0.8 * (1 - P(13, 27)), bridge: { k, lamps: P(24.5, 26) * 0.6, people: k > 0.99 ? 20 : 0, pseed: 51 }, shores: [1],
          over: (c) => V.figure(ctx, 230, 838, 285, { t: T, hair: "long", coat: "long", build: 0.95, rim: c.rim, rimA: 0.9, glow: 0.4, fill: "#050407", seed: 91, pockets: 0.7, look: 0.05 + 0.1 * P(21.4, 23) }),
          screen: (c) => { const k2 = PL(15.4, 16.0, 20.4, 21.0), items = ["UN  TRABAJO", "UN  LUGAR", "UN  PAPEL"]; for (let i = 0; i < 3; i++) label(items[i], 960 + (i - 1) * 300, 340, 22, [255, 226, 190], k2 * P(15.4 + i * 0.9, 16.0 + i * 0.9)); } });
        dip(PL(26.4, 27.0, 27.0, 27.6) + (1 - P(13, 13.6)));
      } else if (T < 33.8) {
        // D: lo que hacías puede terminar; la razón sigue contigo: una luz en sus manos
        const cam = { x: -330, y: K([[27, -160], [33.8, -180]]), z: K([[27, 1.3], [33.8, 1.4]]), fx: 960, fy: 864 };
        shot({ cam, d: 0.15 + 0.2 * P(29, 33.8), bridge: { k: 1, lamps: 0.6 }, shores: [1, -1],
          over: (c) => { V.figure(ctx, 600, 838, 290, { t: T, flip: true, hair: "long", coat: "long", build: 0.95, rim: [255, 200, 130], rimA: 0.6 + 0.35 * P(29.6, 31), glow: 0.3 + 0.4 * P(29.6, 31), fill: "#050407", seed: 91, reach: 0.9, reachA: 1.15, look: -0.3 });
            const la = P(29.4, 30.6); C.glow(ctx, 566, 838 - 140, 140, [255, 180, 100], 0.45 * la); C.glow(ctx, 566, 838 - 140, 30, [255, 230, 180], 0.9 * la); } });
        dip(PL(33.2, 33.8, 33.8, 34.4));
      } else if (T < 40.6) {
        // E: en medio del río, sin saber a qué orilla ir (plano abierto)
        const cam = { x: K([[33.8, 140], [40.6, 160]]), y: K([[33.8, -100], [40.6, -120]]), z: K([[33.8, 0.54], [40.6, 0.6]]), fx: 960, fy: 864 }, rowk = P(38.4, 39.6);
        shot({ cam, d: 0.35 + 0.15 * P(33.8, 40.6), bridge: { k: 1, people: 12 }, boat: { x: 1220 + rowk * 40, dir: 1, h: 270, row: rowk, wake: rowk, sit: rowk < 0.5, fig: { hair: "long", coat: "long", build: 0.95, seed: 91, hunch: 0.6 * (1 - rowk) } }, mist: 0.9 });
        dip(PL(40.0, 40.6, 40.6, 41.2));
      } else {
        // F: el amanecer río abajo: rema hacia otro lado. Cierre.
        const bx = 900 + (T - 40.6) * 34, cam = { x: K([[40.6, 60], [51.6, 160]]), y: K([[40.6, -80], [51.6, -120]]), z: K([[40.6, 0.74], [51.6, 0.66]]), fx: 960, fy: 864 };
        shot({ cam, d: 1, bg: { noTown: true, sunX: 1080, sunY: C.lerp(700, 600, P(40.6, 50)), rays: 0.35 }, noMid: true, boat: { x: bx, dir: 1, h: 270, wake: 1 },
          herons: [[260, 1.0, false]], screen: (c) => { for (let i = 0; i < 4; i++) { const r = C.rng(200 + i), x = -200 + ((T - 40.6) * (50 + i * 8) + r() * 400), y = 420 + r() * 80; V.bird(ctx, x, y, 0.8, T * 5 + i * 2, { vx: 1.8, fill: "#09080c", span: 1.3 }); } } });
        dip(1 - P(40.6, 41.2));
      }
"""

STAGES = [ST0, ST1, ST2, ST3, ST4, ST5, ST6]

TITLES = {
    0: [("El barquero que se quedó<br>sin pasajeros", 1.0, 10.0, "font-size:96px", "kick", "QUIET MIND")],
    1: [("I · La otra orilla", 0.0, 6.5, "font-size:86px; color:#ffe6cc", None, None),
        ("Cuando tu vida cabe en una sola orilla,<br>cualquier cambio parece un naufragio.", 36.4, None, "font-size:70px; color:#fff0d8", None, None)],
    2: [("II · El puente", 0.0, 6.5, "font-size:86px; color:#ffe6cc", None, None),
        ("Lo que no puedes detener<br>no es tu enemigo.", 39.6, None, "font-size:86px; color:#fff0d8", None, None)],
    3: [("III · La lancha vacía", 0.0, 6.5, "font-size:86px; color:#ffe6cc", None, None),
        ("No le dolía perder el trabajo.<br>Le dolía no saber quién era sin él.", 37.2, None, "font-size:74px; color:#fff0d8", None, None)],
    4: [("IV · La pregunta", 0.0, 6.5, "font-size:86px; color:#ffe6cc", None, None),
        ("Nunca fuiste el barco.<br>Fuiste la persona que remaba.", 39.0, None, "font-size:82px; color:#fff0d8", None, None)],
    5: [("V · Río abajo", 0.0, 6.5, "font-size:86px; color:#ffe6cc", None, None),
        ("El río nunca se acabó.<br>Solo cambió hacia dónde iba.", 37.4, None, "font-size:82px; color:#ffe2bf", None, None)],
    6: [("Lo que hacías puede terminar.<br>La razón sigue contigo.", 27.1, 33.0, "font-size:78px; color:#fff1de", None, None),
        ("Cuando el puente llega,<br>el barquero no desaparece.", 40.7, 44.6, "font-size:84px; color:#fff1de", None, None),
        ("Aprende a remar<br>hacia otro lado.", 44.85, None, "font-size:92px; color:#fff1de", "kick", "QUIET MIND")],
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
        elif i < n - 1: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {max(a + off + 3.0, dur - 1.4):.2f});\n'
        else: js += f'    tl.to("#{cid}-t{j}", {{ opacity: 0, filter: "blur(10px)", duration: 0.6 }}, {dur - 1.6:.2f});\n'
        if kk:
            markup += f'    <div id="{cid}-k{j}" class="kick hbt" style="top:62px;">{ktxt}</div>\n'
            js += f'    tl.fromTo("#{cid}-k{j}", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "none" }}, {a + off + 0.6:.2f});\n'
            if b is not None: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {b + off:.2f});\n'
            elif i == n - 1: js += f'    tl.to("#{cid}-k{j}", {{ opacity: 0, duration: 0.5 }}, {dur - 1.6:.2f});\n'
    if i == n - 1:
        js += f'    tl.to(S("#{cid}-wrap"), {{ opacity: 0, duration: 1.2, ease: "none" }}, {dur - 1.4:.2f});\n'
    S.append((cid, start, dur, 0.0 if i == 0 else 1.0, markup, stage, js))

# align.py deja la comilla de cierre al inicio del subtítulo siguiente: se regresa a su frase.
CUES = []
for a, b, t in _T['cues']:
    if t.startswith('" ') and CUES:
        pa, pb, pt = CUES[-1]
        CUES[-1] = (pa, pb, pt + '"')
        t = t[2:]
    CUES.append((a, b, t))
