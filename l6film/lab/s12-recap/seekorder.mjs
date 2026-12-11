// Group E's copy (lab/s12-recap/seekorder.mjs) of group D's (lab/s12-recap/seekorder.mjs), of group C's seek-order check (LEAD-ANSWERS 116): a frame must render the same after any seek order. One scene in
// Chromium with the film's fonts and the kit (the harness of lab/s10-sing/probe.mjs), its hosts' videos hidden (their
// frames are the renderer's business); for each case the target time is seeked to directly on a fresh page, and again
// on a fresh page after a list of other times, and both are saved as PNGs for lab/s12-recap/seekorder.py to compare.
//
//   $S/bin/heavy node lab/s12-recap/seekorder.mjs <scene-id> "<t,t,...,target>" ["<t,...,target>" ...]
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'

const HERE = dirname(fileURLToPath(import.meta.url))
const ROOT = join(HERE, '../..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const sid = process.argv[2]
// a case "seq:<target>" is the straight order instead: every 1/30 s from 0 to the target, run twice on fresh pages
// (saved as -direct and -after), to show that a render in order gives the same frame each time
const cases = process.argv.slice(3).map((c) => {
  if (!c.startsWith('seq:')) return c.split(',').map(Number)
  const target = Number(c.slice(4)), list = []
  for (let k = 0; k / 30 < target; k++) list.push(k / 30)
  list.push(target); list.seq = true
  return list
})
if (!sid || !cases.length) { console.error('usage: node lab/s12-recap/seekorder.mjs <scene-id> "<t,...,target>" ...'); process.exit(2) }
const out = join(ROOT, 'lab', sid, 'seekorder')
mkdirSync(out, { recursive: true })

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.webm': 'video/webm', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.wav': 'audio/wav' }
const server = createServer((req, res) => {
  const p = normalize(decodeURIComponent(req.url.split('?')[0])).replace(/^(\.\.[/\\])+/, '')
  const f = join(ROOT, p)
  if (!f.startsWith(ROOT) || !existsSync(f)) { res.writeHead(404); res.end(); return }
  res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' })
  res.end(readFileSync(f))
})
await new Promise((r) => server.listen(0, '127.0.0.1', r))
const port = server.address().port
const scripts = readFileSync(join(ROOT, 'assets/lib/scripts.txt'), 'utf8').split('\n').map((l) => l.trim())
  .filter((l) => l && !l.startsWith('#')).map((p) => `<script src="/${p}"></script>`).join('\n')
const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
const html = readFileSync(join(ROOT, 'compositions', `${sid}.html`), 'utf8')
const body = html.slice(html.indexOf('<body>') + 6, html.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
writeFileSync(join(out, 'harness.html'), `<!doctype html>
<html lang="en"><head><meta charset="UTF-8" />
${scripts}
<link rel="stylesheet" href="/assets/lib/lesson.css" />
<style>
${fonts}
html, body { margin: 0; background: #0d1117; } #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; }
video { visibility: hidden !important; }
</style></head><body><div id="root">${body}</div></body></html>
`)
const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const shot = async (times, name) => {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
  await page.goto(`http://127.0.0.1:${port}/lab/${sid}/seekorder/harness.html`, { waitUntil: 'load' })
  await page.evaluate(async () => {
    await document.fonts.ready
    for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "700 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Inter'", "600 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f)
    await new Promise((r) => setTimeout(r, 50))
  })
  for (const t of times) {
    await page.evaluate(async ([s, tt]) => { window.__timelines[s].seek(tt, false); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r()))) }, [sid, t])
  }
  await page.screenshot({ path: join(out, name), type: 'png' })
  await page.close()
}
for (const c of cases) {
  const target = c[c.length - 1]
  if (c.seq) {
    await shot(c, `seq${target.toFixed(2)}-direct.png`)
    await shot(c, `seq${target.toFixed(2)}-after.png`)
    console.log(`${sid}: ${target.toFixed(2)} twice in straight order (${c.length} seeks each)`)
    continue
  }
  await shot([target], `t${target.toFixed(2)}-direct.png`)
  await shot(c, `t${target.toFixed(2)}-after.png`)
  console.log(`${sid}: ${target.toFixed(2)} direct, and after ${c.slice(0, -1).join(', ')}`)
}
await browser.close()
server.close()
