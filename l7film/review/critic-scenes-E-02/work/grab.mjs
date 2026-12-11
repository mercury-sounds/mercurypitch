// Critic E-02 scratch: grab frames of one scene at given scene times, in Chromium with the film's kit and fonts
// (the same page seek-order.mjs builds; hosts' videos hidden). Read-only on the project.
//   node grab.mjs <root> <scene-id> <out-dir> <spec> [--fresh] [--order=a,b,c]
//   spec: "t1,t2,..." or "from:to:fps"
//   --fresh: a new page per frame (each frame reached directly)
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync } from 'node:fs'
import { extname, join, normalize } from 'node:path'
import { createRequire } from 'node:module'
const require = createRequire(import.meta.url)
const { chromium } = require('/opt/node-tools/node_modules/playwright')
const args = process.argv.slice(2)
const [ROOT, id, OUT, spec] = args.filter((a) => !a.startsWith('--'))
const fresh = args.includes('--fresh')
const pre = (args.find((a) => a.startsWith('--pre=')) || '').slice(6).split(',').filter(Boolean).map(Number)
let times
if (spec.includes(':')) {
  const [a, b, f] = spec.split(':').map(Number)
  times = []
  for (let i = 0; a + i / f <= b + 1e-9; i++) times.push(Math.round((a + i / f) * 100000) / 100000)
} else times = spec.split(',').map(Number)
const file = join(ROOT, 'compositions', `${id}.html`)
const src = readFileSync(file, 'utf8')
const body = src.slice(src.indexOf('<body>') + 6, src.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
const scripts = readFileSync(join(ROOT, 'assets/lib/scripts.txt'), 'utf8').split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#')).map((p) => `<script src="/${p}"></script>`).join('\n')
const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
const html = `<!doctype html><html lang="en"><head><meta charset="UTF-8" />${scripts}<link rel="stylesheet" href="/assets/lib/lesson.css" /><style>${fonts}
html, body { margin: 0; background: #0d1117; } #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; } video { visibility: hidden !important; }</style></head><body><div id="root">${body}</div></body></html>`
const TYPES = { '.js': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.svg': 'image/svg+xml', '.webm': 'video/webm', '.json': 'application/json', '.png': 'image/png' }
const server = createServer((req, res) => {
  const url = decodeURIComponent(req.url.split('?')[0])
  if (url === '/__page.html') { res.writeHead(200, { 'content-type': 'text/html' }); res.end(html); return }
  const f = join(ROOT, normalize(url).replace(/^(\.\.[/\\])+/, ''))
  if (!existsSync(f)) { res.writeHead(404); res.end(); return }
  res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); res.end(readFileSync(f))
})
await new Promise((r) => server.listen(0, '127.0.0.1', r))
mkdirSync(OUT, { recursive: true })
const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const open = async () => {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
  await page.goto(`http://127.0.0.1:${server.address().port}/__page.html`, { waitUntil: 'load' })
  await page.evaluate(async () => { await document.fonts.ready; for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "700 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Instrument Serif'", "400 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f); await new Promise((r) => setTimeout(r, 60)) })
  return page
}
const seek = (page, t) => page.evaluate(async ([id, t]) => { window.__timelines[id].seek(t, false); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r()))) }, [id, t])
let page = fresh ? null : await open()
for (const t of times) {
  if (fresh) { if (page) await page.close(); page = await open(); for (const p of pre) await seek(page, p) }
  await seek(page, t)
  await page.screenshot({ path: join(OUT, `t${t.toFixed(4)}.png`), type: 'png' })
}
await page.close(); await browser.close(); server.close()
console.log(`${times.length} frames to ${OUT}`)
