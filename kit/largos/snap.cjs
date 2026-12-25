// snap.cjs · cuadros sueltos de una página de render: node snap.cjs PROYECTO SALIDA_DIR t1,t2,... [vert.html]
// (para gen_vert los tiempos son del Short, 0 = inicio del gancho)
const { chromium } = require(process.env.PW || 'playwright'); const fs = require('fs'), path = require('path');
const [P, OUT, TS, HTML = 'flat.html'] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
(async () => { const b = await chromium.launch({ executablePath: process.env.CHROME || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined), args: ['--allow-file-access-from-files'] });
  const pg = await b.newPage(); pg.on('pageerror', (e) => console.error('error de página:', e.message));
  await pg.goto('file://' + path.resolve(P) + '/' + HTML); await pg.evaluate(async () => { await document.fonts.load('italic 400 40px "EB Garamond"'); await document.fonts.load('700 40px Inter'); });
  for (const t of TS.split(',').map(Number)) { const d = await pg.evaluate((t) => { window.renderFrame(t); return document.getElementById('out').toDataURL('image/jpeg', 0.9); }, t);
    fs.writeFileSync(`${OUT}/s_${t.toFixed(2)}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
  await b.close(); })().catch((e) => { console.error(e); process.exit(1); });
