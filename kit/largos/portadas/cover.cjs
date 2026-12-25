// node cover.cjs P html t "línea1|línea2" size y out.png [kicker]
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const [P, HTML, T, TXT, SIZE, Y, OUT, KICK = 'QUIET MIND'] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files'] });
  const pg = await b.newPage(); pg.on('pageerror', (e) => console.error('err:', e.message));
  await pg.goto('file://' + path.resolve(P) + '/' + HTML); await pg.evaluate(async () => { await document.fonts.load('italic 400 40px "EB Garamond"'); await document.fonts.load('700 40px Inter'); });
  const d = await pg.evaluate(([t, txt, size, y0, kick]) => {
    octx.setTransform(1,0,0,1,0,0); octx.globalAlpha=1; octx.fillStyle="#000"; octx.fillRect(0,0,W,H);
    if (typeof drawWorld === 'function') { drawWorld(t, true); vignette(); }
    else { let bi=0; for (const s of SC) { if (t < s.start || t >= s.start + s.dur) continue; const lt=t-s.start, bb=bufs[bi++%2], bctx=bb.getContext("2d");
      s.draw(bctx, lt); bctx.setTransform(1,0,0,1,0,0); let a = s.fin>0.01?clamp(lt/s.fin):1; if (s.wout && lt>=s.wout[0]) a*=1-clamp((lt-s.wout[0])/s.wout[1]);
      octx.globalAlpha=a; octx.drawImage(bb,0,0); octx.globalAlpha=1; } }
    const lines = txt.split('|'), cx = W/2;
    // oscurecer la franja del texto para que se lea en el teléfono
    const top = y0 - size*1.1, bot = y0 + size*(lines.length) + size*0.3;
    const g = octx.createLinearGradient(0, top - size, 0, bot + size); g.addColorStop(0,'rgba(0,0,0,0)'); g.addColorStop(0.3,'rgba(0,0,0,0.45)'); g.addColorStop(0.7,'rgba(0,0,0,0.45)'); g.addColorStop(1,'rgba(0,0,0,0)');
    octx.fillStyle = g; octx.fillRect(0, top - size, W, bot - top + 2*size);
    octx.save(); octx.textAlign='center'; octx.textBaseline='alphabetic';
    octx.font = `700 ${Math.round(size*0.22)}px Inter`; octx.letterSpacing = `${Math.round(size*0.09)}px`; octx.fillStyle='rgba(255,226,184,0.9)';
    octx.fillText(kick, cx + size*0.045, y0 - size*0.95); octx.letterSpacing='0px';
    octx.font = `italic 500 ${size}px "EB Garamond"`;
    lines.forEach((ln, i) => { const by = y0 + i*size*1.02;
      octx.fillStyle = '#fff6e8'; octx.shadowColor='rgba(255,190,110,0.45)'; octx.shadowBlur = size*0.5; octx.fillText(ln, cx, by);
      octx.shadowColor='rgba(0,0,0,0.9)'; octx.shadowBlur = size*0.25; octx.fillText(ln, cx, by); octx.shadowColor='transparent'; octx.fillText(ln, cx, by); });
    octx.restore(); grain(0);
    return document.getElementById('out').toDataURL('image/png'); }, [Number(T), TXT, Number(SIZE), Number(Y), KICK]);
  fs.writeFileSync(OUT, Buffer.from(d.split(',')[1], 'base64')); await b.close(); })().catch((e) => { console.error(e); process.exit(1); });
