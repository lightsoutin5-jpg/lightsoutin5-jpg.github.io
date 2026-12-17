// node pins/render_pins.js jobs.json   jobs: [{img: absolute path, title, sub, kick, out}]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1000, height: 1500 }, deviceScaleFactor: 1 });
  for (const j of jobs) {
    const u = new URL('file://' + path.join(__dirname, 'pin.html'));
    for (const k of ['img', 'title', 'sub', 'kick']) u.searchParams.set(k, k === 'img' ? 'file://' + j.img : j[k]);
    await p.goto(u.href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    await p.screenshot({ path: j.out, type: 'jpeg', quality: 88 }); console.log('pin', j.out);
  }
  await b.close();
})();
