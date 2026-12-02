// Measures element boxes in each scene (standalone, fonts loaded) and writes tools/pos.json.
// The render mounts scenes hidden, so layout can't be measured at timeline build time.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..');
const targets = JSON.parse(process.argv[2]); // {"s2":"s2-page", ...}
(async () => {
  const b = await chromium.launch();
  const out = fs.existsSync(path.join(__dirname, 'pos.json')) ? JSON.parse(fs.readFileSync(path.join(__dirname, 'pos.json'))) : {};
  for (const [scene, container] of Object.entries(targets)) {
    let s = fs.readFileSync(path.join(root, 'compositions', scene + '.html'), 'utf8');
    let inner = s.split('<template>')[1].split('</template>')[0];
    inner = inner.replace(/<script[\s\S]*?<\/script>/g, '').split('url("assets/').join('url("file://' + root + '/assets/').split('src="assets/').join('src="file://' + root + '/assets/');
    const tmp = path.join(require('os').tmpdir(), 'hf-measure-' + scene + '.html');
    fs.writeFileSync(tmp, '<!doctype html><html><body style="margin:0;width:1080px;height:1920px;position:relative">' + inner + '</body></html>');
    const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    await pg.goto('file://' + tmp);
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(300);
    out[scene] = await pg.evaluate((cid) => {
      const page = document.getElementById(cid), res = {};
      page.querySelectorAll('[id]').forEach((el0) => {
        if (el0 instanceof SVGElement) return;
        let el = el0, x = 0, y = 0;
        const w = el.offsetWidth, h = el.offsetHeight;
        while (el && el !== page) { x += el.offsetLeft; y += el.offsetTop; el = el.offsetParent; }
        res[el0.id] = { x: +x.toFixed(1), y: +y.toFixed(1), w: w, h: h };
      });
      return res;
    }, container);
    await pg.close();
  }
  fs.writeFileSync(path.join(__dirname, 'pos.json'), JSON.stringify(out, null, 1));
  await b.close();
  console.log('measured', Object.keys(targets));
})();
