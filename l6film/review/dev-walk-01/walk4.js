// Fourth walk on dev: Ear Lab > Shape > Leap, fresh desktop context.
const { chromium } = require('playwright');
const OUT = process.argv[2];
const BASE = 'https://dev.mercurypitch.com';
const PROD = /\/\/(www\.|api\.|about\.)?mercurypitch\.com/;
const say = (m) => console.log(m);
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.route('**/*', (r) => { const u = r.request().url(); if (PROD.test(u)) { say('BLOCKED ' + u); return r.abort(); } return r.continue(); });
  const page = await ctx.newPage();
  await page.goto(BASE + '/ear-lab', { waitUntil: 'networkidle', timeout: 60000 });
  await page.waitForTimeout(2000);
  const decline = page.getByRole('button', { name: 'Decline' });
  if (await decline.count()) await decline.click().catch(() => {});
  const shape = page.getByText('Shape', { exact: true }).first();
  say('Shape found: ' + (await shape.count()));
  await shape.scrollIntoViewIfNeeded();
  await shape.click({ timeout: 8000 }).catch((e) => say('Shape tap failed ' + e.message.split('\n')[0]));
  await page.waitForTimeout(2500);
  say('after Shape: ' + page.url());
  await page.screenshot({ path: `${OUT}/ear-5-shape.png` });
  const body = (await page.locator('body').innerText()).replace(/\s+/g, ' ');
  const i = body.indexOf('Leap');
  say('text near Leap: ' + body.slice(Math.max(0, i - 200), i + 300));
  await browser.close();
})();
