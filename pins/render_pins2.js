// node pins/render_pins2.js jobs.json   jobs: [{v, img (absolute), x, title, sub, after, quote, out}]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1000, height: 1500 }, deviceScaleFactor: 1 });
  for (const j of jobs) {
    const u = new URL('file://' + path.join(__dirname, 'pin2.html'));
    for (const k of ['v', 'x', 'title', 'sub', 'after', 'quote']) if (j[k] !== undefined) u.searchParams.set(k, j[k]);
    u.searchParams.set('img', 'file://' + j.img);
    await p.goto(u.href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.screenshot({ path: j.out, type: 'jpeg', quality: 90 }); console.log('pin', j.out);
  }
  await b.close();
})();
