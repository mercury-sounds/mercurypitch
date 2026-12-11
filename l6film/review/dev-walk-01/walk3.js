// Third walk on dev: fresh contexts. Ear Lab's Leap (desktop), and both addresses on a phone.
const { chromium, devices } = require('playwright');
const OUT = process.argv[2];
const BASE = 'https://dev.mercurypitch.com';
const PROD = /\/\/(www\.|api\.|about\.)?mercurypitch\.com/;
const say = (m) => console.log(m);
(async () => {
  const browser = await chromium.launch();
  async function fresh(opts) {
    const ctx = await browser.newContext(opts);
    await ctx.route('**/*', (r) => { const u = r.request().url(); if (PROD.test(u)) { say('BLOCKED ' + u); return r.abort(); } return r.continue(); });
    return ctx;
  }
  // Ear Lab, desktop, first visit
  let ctx = await fresh({ viewport: { width: 1440, height: 900 } });
  let page = await ctx.newPage();
  await page.goto(BASE + '/ear-lab', { waitUntil: 'networkidle', timeout: 60000 });
  await page.waitForTimeout(2000);
  const leaps = page.getByText('Leap');
  const n = await leaps.count();
  say('ear: "Leap" matches ' + n);
  for (let i = 0; i < n; i++) {
    const el = leaps.nth(i);
    const cls = await el.evaluate((e) => e.className + ' < ' + (e.parentElement && e.parentElement.className)).catch(() => '');
    say(`  [${i}] vis=${await el.isVisible()} "${(await el.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 60)}" ${String(cls).slice(0, 90)}`);
  }
  await page.screenshot({ path: `${OUT}/ear-1-fresh.png` });
  const station = page.locator('a, button').filter({ hasText: /^\s*Leap\b/ });
  say('ear: Leap tappables ' + (await station.count()));
  const t = station.filter({ visible: true }).first();
  if (await t.count()) {
    await t.click({ timeout: 8000 }).catch((e) => say('tap failed ' + e.message.split('\n')[0]));
    await page.waitForTimeout(2500);
    say('ear: after Leap tap ' + page.url());
    await page.screenshot({ path: `${OUT}/ear-4-leap.png` });
  }
  await ctx.close();
  // Phone, first visit, both addresses
  for (const [name, path] of [['phone-pt', '/pitch-training'], ['phone-ear', '/ear-lab']]) {
    ctx = await fresh({ ...devices['iPhone 13'] });
    page = await ctx.newPage();
    await page.goto(BASE + path, { waitUntil: 'networkidle', timeout: 60000 });
    await page.waitForTimeout(2000);
    say(`${name}: url ${page.url()}; plan layer ${await page.locator('[data-plan-layer]').count()}; "Interval Trainer" ${await page.getByText('Interval Trainer').count()}`);
    await page.screenshot({ path: `${OUT}/${name}.png` });
    if (name === 'phone-pt') {
      const it = page.getByText('Interval Trainer').first();
      if (await it.count()) {
        const box0 = await it.boundingBox();
        say(`phone-pt: Interval Trainer card top at y ${box0 && Math.round(box0.y)} (viewport 844 tall)`);
        await it.scrollIntoViewIfNeeded(); await it.click({ timeout: 8000 }).catch((e) => say('tap failed ' + e.message.split('\n')[0]));
        await page.waitForTimeout(2500);
        say('phone-pt: after tap ' + page.url() + ' heading: ' + (await page.getByText('Interval Trainer').count()));
        await page.screenshot({ path: `${OUT}/phone-pt-drill.png` });
      }
    }
    await ctx.close();
  }
  await browser.close();
})();
