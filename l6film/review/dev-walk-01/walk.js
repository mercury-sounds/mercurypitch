// First-visit walk on dev for Lesson 6's practise card. Never production.
const { chromium } = require('playwright');
const OUT = process.argv[2];
const BASE = 'https://dev.mercurypitch.com';
const PROD = /(^|\/\/)(www\.)?(api\.|about\.)?mercurypitch\.com/;
(async () => {
  const browser = await chromium.launch();
  const log = [];
  async function fresh(w, h) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h } });
    await ctx.route('**/*', (route) => {
      const u = route.request().url();
      if (PROD.test(u) && !u.includes('dev.mercurypitch.com')) { log.push('BLOCKED ' + u); return route.abort(); }
      return route.continue();
    });
    return ctx;
  }
  for (const [name, path] of [['pt', '/pitch-training'], ['ear', '/ear-lab']]) {
    const ctx = await fresh(1440, 900);
    const page = await ctx.newPage();
    await page.goto(BASE + path, { waitUntil: 'networkidle', timeout: 60000 }).catch((e) => log.push('goto ' + e.message));
    await page.waitForTimeout(2500);
    log.push(`${name} url after load: ${page.url()}`);
    await page.screenshot({ path: `${OUT}/${name}-1-load.png` });
    const closeBtns = await page.locator('button[aria-label*="lose" i], button:has-text("×"), button[aria-label*="skip" i]').all();
    log.push(`${name} close-ish buttons: ${closeBtns.length}`);
    for (const b of closeBtns) log.push('  - ' + ((await b.getAttribute('aria-label')) || '') + ' | ' + (await b.innerText().catch(() => '')).slice(0, 40));
    const texts = await page.locator('body').innerText().catch(() => '');
    log.push(`${name} body text head: ` + texts.replace(/\s+/g, ' ').slice(0, 400));
    await ctx.close();
  }
  await browser.close();
  require('fs').writeFileSync(`${OUT}/log.txt`, log.join('\n') + '\n');
  console.log(log.join('\n'));
})();
