// render_flat.cjs · render rápido de flat.html (gen_flat.py): dibuja cada cuadro en un lienzo y lo codifica
// dentro de Chrome con WebCodecs (H.264). No hay capturas de pantalla. Reparte el tramo entre varios procesos.
// Uso: node render_flat.cjs PROYECTO INICIO FIN SALIDA.mp4 [--fps 30] [--workers N] [--bitrate 24M] [--gop 2] [--html flat.html]
// (--html vert.html para los Shorts verticales de gen_vert.py; el tamaño del cuadro sale del lienzo de la página)
// Salida: video sin audio. El audio se mezcla igual que hoy (ffmpeg, paso 4).
const { chromium } = require(process.env.PW || 'playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const a = process.argv.slice(2), opt = (k, d) => { const i = a.indexOf('--' + k); return i >= 0 ? a[i + 1] : d; };
const P = path.resolve(a[0]), T0 = parseFloat(a[1]), T1 = parseFloat(a[2]), OUT = path.resolve(a[3]);
const FPS = parseInt(opt('fps', '30')), WK = parseInt(opt('workers', String(require('os').cpus().length))), BR = opt('bitrate', '24M'), GOP = parseFloat(opt('gop', '2'));
const HTML = opt('html', 'flat.html');
const br = parseFloat(BR) * (BR.endsWith('M') ? 1e6 : BR.endsWith('k') ? 1e3 : 1);
const F0 = Math.round(T0 * FPS), F1 = Math.round(T1 * FPS), N = F1 - F0;
const exe = process.env.CHROME || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined);
(async () => {
  const t0 = Date.now(), per = Math.ceil(N / WK), parts = [];
  await Promise.all([...Array(WK).keys()].map(async (w) => {
    const f0 = F0 + w * per, f1 = Math.min(F1, f0 + per); if (f0 >= f1) return;
    const part = `${OUT}.part${w}.h264`; parts[w] = part; const fd = fs.openSync(part, 'w');
    const b = await chromium.launch({ executablePath: exe, args: ['--allow-file-access-from-files', '--disable-background-timer-throttling', '--disable-renderer-backgrounding'] });
    const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    pg.on('pageerror', (e) => console.error(`[w${w}] error de página:`, e.message));
    await pg.goto('file://' + P + '/' + HTML); await pg.evaluate(([br, g]) => window.startEncoder(br, g), [br, Math.round(GOP * FPS)]);
    for (let f = f0; f < f1; f += 30) { const s = await pg.evaluate(([x, y]) => window.renderSpan(x, y), [f, Math.min(f1, f + 30)]); fs.writeSync(fd, Buffer.from(s, 'base64'));
      if (w === 0) process.stdout.write(`\r  ${Math.round(100 * (f - f0 + 30) / (f1 - f0))}% (${((Date.now() - t0) / 1000).toFixed(0)} s)`); }
    fs.writeSync(fd, Buffer.from(await pg.evaluate(() => window.finishEncoder()), 'base64')); fs.closeSync(fd);
    const err = await pg.evaluate(() => window.__encErr || null); if (err) throw new Error(err);
    await b.close(); }));
  const all = OUT + '.all.h264'; fs.writeFileSync(all, Buffer.concat(parts.filter(Boolean).map((p) => fs.readFileSync(p))));
  execFileSync('ffmpeg', ['-y', '-v', 'error', '-fflags', '+genpts', '-r', String(FPS), '-i', all, '-c', 'copy', '-video_track_timescale', String(FPS * 1000), '-movflags', '+faststart', OUT]);
  for (const p of parts.filter(Boolean)) fs.unlinkSync(p); fs.unlinkSync(all);
  console.log(`\nlisto: ${OUT} · ${N} cuadros en ${((Date.now() - t0) / 1000).toFixed(1)} s (${WK} procesos)`);
})().catch((e) => { console.error(e); process.exit(1); });
