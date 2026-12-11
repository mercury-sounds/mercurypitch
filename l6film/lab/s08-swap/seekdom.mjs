// Group C: does a seek order leave the DOM different? (LEAD-ANSWERS 116.) The harness of lab/s08-swap/seekorder.mjs
// (run that first); for each case the scene's whole DOM is serialised after a direct seek and after the same seek
// behind other times, and the first difference is printed.
//   $S/bin/heavy node lab/s08-swap/seekdom.mjs <scene-id> "<t,...,target>" ...
import { createServer } from 'node:http'
import { existsSync, readFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'
const HERE = dirname(fileURLToPath(import.meta.url))
const ROOT = join(HERE, '../..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const sid = process.argv[2]
const cases = process.argv.slice(3).map((c) => c.split(',').map(Number))
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.webm': 'video/webm', '.json': 'application/json' }
const server = createServer((req, res) => {
  const p = normalize(decodeURIComponent(req.url.split('?')[0])).replace(/^(\.\.[/\\])+/, '')
  const f = join(ROOT, p)
  if (!f.startsWith(ROOT) || !existsSync(f)) { res.writeHead(404); res.end(); return }
  res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' })
  res.end(readFileSync(f))
})
await new Promise((r) => server.listen(0, '127.0.0.1', r))
const port = server.address().port
const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const dom = async (times) => {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
  await page.goto(`http://127.0.0.1:${port}/lab/${sid}/seekorder/harness.html`, { waitUntil: 'load' })
  await page.evaluate(async () => { await document.fonts.ready; await new Promise((r) => setTimeout(r, 200)) })
  for (const t of times) await page.evaluate(async ([s, tt]) => { window.__timelines[s].seek(tt, false); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r()))) }, [sid, t])
  // ids differ by nothing here (same build order), so the serialised scene compares as text
  // what is drawn: every element whose own alpha and its ancestors' are over 0, with its attributes and inline style
  // (an element under a hidden group keeps the attributes of the last time it was drawn; that is not a difference)
  const html = await page.evaluate((s) => {
    const out = []
    const walk = (el, a) => {
      const cs = getComputedStyle(el)
      if (cs.display === 'none' || cs.visibility === 'hidden') return
      const o = a * Number(cs.opacity)
      if (o <= 0.0005) return
      out.push(el.tagName + ' ' + [...el.attributes].map((x) => `${x.name}="${x.value}"`).sort().join(' ').replace(/slope="([\d.]+)"/g, (m, v) => `slope="${parseFloat(v)}"`) + (el.children.length ? '' : ' :: ' + el.textContent))
      for (const c of el.children) walk(c, o)
    }
    walk(document.getElementById(s + '-scene'), 1)
    return out.join('\n<')
  }, sid)
  await page.close()
  return html
}
for (const c of cases) {
  const target = c[c.length - 1]
  const a = await dom([target]), b = await dom(c)
  if (a === b) { console.log(`${sid} ${target}: the DOM is the same after ${c.slice(0, -1).join(', ')} (${a.length} characters)`); continue }
  // every tag that differs, by position
  const ta = a.split('<'), tb = b.split('<')
  console.log(`${sid} ${target}: the DOM differs after ${c.slice(0, -1).join(', ')}: ${ta.length} and ${tb.length} tags`)
  let shown = 0
  for (let i = 0; i < Math.min(ta.length, tb.length) && shown < 14; i++) if (ta[i] !== tb[i]) { shown++; console.log('  direct: <' + ta[i].slice(0, 330)); console.log('  after:  <' + tb[i].slice(0, 330)) }
}
await browser.close(); server.close()
