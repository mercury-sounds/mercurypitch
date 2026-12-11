// Every string the board measures, rendered as the kit sets it, one still each (lab/kit-src/widths.py, step 2).
// Reads lab/kit-type/strings.json; writes lab/kit-type/shots/<n>.png (white on black at 4x, cropped round the
// string) and lab/kit-type/shots.json (each still's file, its crop's origin, the string's left baseline point and
// its SVG advance, all in screen px). One Chromium, one page; run it inside the heavy helper:
//   $S/bin/heavy node lab/kit-src/widths.mjs
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'

const HERE = dirname(fileURLToPath(import.meta.url))
const ROOT = join(HERE, '../..')
const OUT = join(ROOT, 'lab/kit-type')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.txt': 'text/plain' }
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
  .filter((l) => l && !l.startsWith('#') && !/merc\/roots/.test(l)).map((p) => `<script src="/${p}"></script>`).join('\n')
const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
mkdirSync(OUT, { recursive: true })
writeFileSync(join(OUT, 'harness.html'), `<!doctype html>
<!-- lab/kit-src/widths.mjs's harness: the kit and the fonts, one string at a time, white on black -->
<html lang="en"><head><meta charset="UTF-8" />
${scripts}
<link rel="stylesheet" href="/assets/lib/lesson.css" />
<style>
${fonts}
html, body { margin: 0; background: #000; }
#w { position: absolute; left: 0; top: 0; }
</style></head><body><svg id="w" width="3000" height="900" viewBox="0 0 3000 900"></svg></body></html>
`)
const items = JSON.parse(readFileSync(join(OUT, 'strings.json'), 'utf8'))
const shotsDir = join(OUT, 'shots')
rmSync(shotsDir, { recursive: true, force: true })
mkdirSync(shotsDir, { recursive: true })
const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const page = await browser.newPage({ viewport: { width: 3000, height: 900 }, deviceScaleFactor: 4 })
await page.goto(`http://127.0.0.1:${port}/lab/kit-type/harness.html`, { waitUntil: 'load' })
await page.evaluate(async () => {
  await document.fonts.ready
  for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "700 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Inter'", "600 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f)
})
const shots = {}
const BX = 300, BY = 600
let n = 0
for (const it of items) {
  const k = `${it.fam}|${it.wt}|${Math.round(it.size * 100) / 100}|${it.text}`
  const adv = await page.evaluate(({ it, BX, BY }) => {
    const svg = document.getElementById('w')
    while (svg.firstChild) svg.removeChild(svg.firstChild)
    const el = L.text(svg, it.text, { x: BX, y: BY, size: it.size, family: it.fam, weight: it.wt, fill: '#ffffff', tracking: it.fam === 'mono' ? 0.18 : 0, opacity: 1 })
    return el.getComputedTextLength()
  }, { it, BX, BY })
  const pad = Math.ceil(it.size * 0.7) + 12
  const clip = { x: BX - pad, y: Math.max(0, BY - Math.ceil(it.size * 1.4)), width: Math.ceil(it.board[0]) + 2 * pad, height: Math.ceil(it.size * 2.1) }
  const file = `${String(n).padStart(4, '0')}.png`
  await page.screenshot({ path: join(shotsDir, file), clip, omitBackground: false })
  shots[k] = { file, ox: clip.x, oy: clip.y, bx: BX, by: BY, adv }
  n++
}
writeFileSync(join(OUT, 'shots.json'), JSON.stringify(shots, null, 0))
await browser.close()
server.close()
console.log(`${n} stills: lab/kit-type/shots/`)
