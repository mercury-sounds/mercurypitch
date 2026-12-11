// Second walk on dev: Interval Trainer from the Exercises tab, Ear Lab's Leap, the range setting.
const { chromium } = require('playwright');
const OUT = process.argv[2];
const BASE = 'https://dev.mercurypitch.com';
const PROD = /\/\/(www\.|api\.|about\.)?mercurypitch\.com/;
(async () => {
  const browser = await chromium.launch();
  const log = []; const say = (m) => { log.push(m); console.log(m); };
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.route('**/*', (r) => { const u = r.request().url(); if (PROD.test(u)) { say('BLOCKED ' + u); return r.abort(); } return r.continue(); });
  const page = await ctx.newPage();
  await page.goto(BASE + '/pitch-training', { waitUntil: 'networkidle', timeout: 60000 });
  await page.waitForTimeout(2000);
  const it = page.getByText('Interval Trainer', { exact: false });
  say('Interval Trainer matches: ' + (await it.count()));
  for (let i = 0; i < Math.min(await it.count(), 5); i++) {
    const el = it.nth(i);
    say(`  [${i}] visible=${await el.isVisible()} text=${(await el.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 80)}`);
  }
  const vis = it.filter({ visible: true }).first();
  if (await vis.count()) {
    await vis.scrollIntoViewIfNeeded();
    await page.screenshot({ path: `${OUT}/pt-2-card.png` });
    await page.screenshot({ path: `${OUT}/pt-2b-before-tap.png` }); await vis.click({ timeout: 8000 }).catch(async (e) => { say('TAP FAILED: ' + e.message.split('\n')[0]); await page.screenshot({ path: `${OUT}/pt-2c-blocked.png` }); });
    await page.waitForTimeout(2500);
    say('after tap url: ' + page.url());
    await page.screenshot({ path: `${OUT}/pt-3-drill.png` });
  }
  // Ear Lab's Leap
  await page.goto(BASE + '/ear-lab', { waitUntil: 'networkidle', timeout: 60000 });
  await page.waitForTimeout(2000);
  const leap = page.getByText(/^Leap$/);
  say('Ear Lab "Leap" exact matches: ' + (await leap.count()) + ', any "Leap": ' + (await page.getByText('Leap').count()));
  await page.screenshot({ path: `${OUT}/ear-2-lab.png`, fullPage: false });
  const lv = leap.filter({ visible: true }).first();
  if (await lv.count()) { await lv.click(); await page.waitForTimeout(2500); say('after Leap tap url: ' + page.url()); await page.screenshot({ path: `${OUT}/ear-3-leap.png` }); }
  // Settings > Singing Voice Range
  say('"Singing Voice Range" matches on page: ' + (await page.getByText(/Singing Voice Range/i).count()));
  await browser.close();
  require('fs').writeFileSync(`${OUT}/log2.txt`, log.join('\n') + '\n');
  console.log(log.join('\n'));
})();
