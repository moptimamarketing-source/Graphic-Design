// Render html/*.html -> png/ (2x previews) + pdf/ (vector A4 pages).  Usage: node src/render.js [prefix]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), url = require('url');
const ROOT = path.resolve(__dirname, '..');
const pref = process.argv[2] || '';
(async () => {
  for (const d of ['png', 'pdf']) fs.mkdirSync(path.join(ROOT, d), { recursive: true });
  const files = fs.readdirSync(path.join(ROOT, 'html')).filter(f => f.endsWith('.html') && f.startsWith(pref)).sort();
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 794, height: 1122 }, deviceScaleFactor: 2 });
  for (const f of files) {
    const stem = f.replace('.html', '');
    await pg.goto(url.pathToFileURL(path.join(ROOT, 'html', f)).href, { waitUntil: 'load', timeout: 30000 });
    await pg.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => {});
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(300);
    await pg.screenshot({ path: path.join(ROOT, 'png', stem + '.png'), clip: { x: 0, y: 0, width: 794, height: 1122 } });
    await pg.pdf({ path: path.join(ROOT, 'pdf', stem + '.pdf'), format: 'A4', printBackground: true,
                   margin: { top: 0, right: 0, bottom: 0, left: 0 }, preferCSSPageSize: true });
    console.log('rendered', stem);
  }
  await b.close();
})();
