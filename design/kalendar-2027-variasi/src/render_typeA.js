// typeA/html/*.html -> typeA/pdf (vector, 155 x 212 mm) + typeA/png previews
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), url = require('url');
const T = path.resolve(__dirname, '..', 'typeA');
(async () => {
  for (const d of ['png', 'pdf']) fs.mkdirSync(path.join(T, d), { recursive: true });
  const files = fs.readdirSync(path.join(T, 'html')).filter(f => f.endsWith('.html')).sort();
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 794, height: 1086 }, deviceScaleFactor: 2 });
  for (const f of files) {
    const stem = f.replace('.html', '');
    await pg.goto(url.pathToFileURL(path.join(T, 'html', f)).href, { waitUntil: 'load', timeout: 30000 });
    await pg.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => {});
    await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400);
    await pg.screenshot({ path: path.join(T, 'png', stem + '.png'), clip: { x: 0, y: 0, width: 794, height: 1086 } });
    await pg.pdf({ path: path.join(T, 'pdf', stem + '.pdf'), width: '155mm', height: '212mm', scale: (155 / 25.4 * 96) / 794,
                   printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
    console.log('rendered', stem);
  }
  await b.close();
})();
