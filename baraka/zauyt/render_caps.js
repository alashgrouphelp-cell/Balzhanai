// usage: node render_caps.js outdir start end [step]   -> transparent PNGs 1080x1920
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [out, s, e, st] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(__dirname, 'captions.html'));
  await p.evaluate(() => window.ready);
  const step = +(st || 1);
  for (let f = +s; f <= +e; f += step) {
    await p.evaluate(f => window.render(f), f);
    await p.screenshot({ path: path.join(out, String(f).padStart(5, '0') + '.png'), omitBackground: true });
  }
  await b.close();
})();
