// Screenshot hf/screens/*.html at 2x. Run after tools/hf_screens.py.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const dir = path.resolve(__dirname, '..', 'hf', 'screens');
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 728, height: 1148 }, deviceScaleFactor: 2 });
  for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.html'))) {
    await pg.goto('file://' + path.join(dir, f));
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(150);
    await pg.screenshot({ path: path.join(dir, f.replace('.html', '.png')) });
  }
  await b.close();
})();
