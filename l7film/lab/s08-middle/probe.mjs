// Group C's scene probe (s08-middle, s09-types): the scene on its own page, as tools/seek-order.mjs builds it (the
// root's kit, the film's fonts, the hosts' videos hidden), seeked to each time; prints the console's errors and each
// time's checks (lab/<scene>/checks.js, a function (t, probe) -> rows run in the page), and with --shots writes a
// JPEG of each time to lab/<scene>/probe/ (no hosts: a snapshot cannot show them, trap 5). One Chromium: run it
// inside the scratchpad's heavy helper.
//   node lab/s08-middle/probe.mjs <scene-id> <t,t,...> [--shots] [--png]
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'
const HERE = dirname(fileURLToPath(import.meta.url)), ROOT = join(HERE, '../..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const args = process.argv.slice(2)
const [id, ts] = args.filter((a) => !a.startsWith('--'))
const SHOTS = args.includes('--shots'), PNG = args.includes('--png')
const times = ts.split(',').map(Number)
const src = readFileSync(join(ROOT, 'compositions', `${id}.html`), 'utf8')
const body = src.slice(src.indexOf('<body>') + 6, src.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
const scripts = readFileSync(join(ROOT, 'assets/lib/scripts.txt'), 'utf8').split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#')).map((p) => `<script src="/${p}"></script>`).join('\n')
const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
const checks = process.env.CHECKS ? readFileSync(process.env.CHECKS, 'utf8') : existsSync(join(ROOT, 'lab', id, 'checks.js')) ? readFileSync(join(ROOT, 'lab', id, 'checks.js'), 'utf8') : 'window.__checks = () => []'
const html = `<!doctype html><html lang="en"><head><meta charset="UTF-8" />${scripts}<link rel="stylesheet" href="/assets/lib/lesson.css" /><style>${fonts}
html, body { margin: 0; background: #0d1117; } #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; } video { visibility: hidden !important; }</style></head><body><div id="root">${body}</div><script>${checks}</script></body></html>`
const TYPES = { '.js': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.svg': 'image/svg+xml', '.webm': 'video/webm', '.json': 'application/json', '.png': 'image/png' }
const server = createServer((req, res) => {
  const url = decodeURIComponent(req.url.split('?')[0])
  if (url === '/__page.html') { res.writeHead(200, { 'content-type': 'text/html' }); res.end(html); return }
  const f = join(ROOT, normalize(url).replace(/^(\.\.[/\\])+/, ''))
  if (!f.startsWith(ROOT) || !existsSync(f)) { res.writeHead(404); res.end(); return }
  res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); res.end(readFileSync(f))
})
await new Promise((r) => server.listen(0, '127.0.0.1', r))
const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.log(`[console ${m.type()}] ${m.text()}`) })
page.on('response', (r) => { if (r.status() >= 400) console.log(`[http ${r.status()}] ${r.url()}`) })
page.on('pageerror', (e) => console.log(`[page error] ${e.message}`))
await page.goto(`http://127.0.0.1:${server.address().port}/__page.html`, { waitUntil: 'load' })
await page.evaluate(async () => { await document.fonts.ready; for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Inter'"]) await document.fonts.load(f); await new Promise((r) => setTimeout(r, 80)) })
const out = process.env.OUT || join(ROOT, 'lab', id, 'probe')
if (SHOTS) mkdirSync(out, { recursive: true })
for (const t of times) {
  const rows = await page.evaluate(async ([id, t]) => {
    window.__timelines[id].seek(t, false)
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r())))
    try { return window.__checks(t, window.__sceneProbe[id]) } catch (e) { return [{ name: 'checks threw', got: String(e) }] }
  }, [id, t])
  for (const r of rows) {
    const ok = r.want == null ? '' : Math.abs(Number(r.got) - Number(r.want)) <= (r.tol ?? 2) || r.got === r.want ? ' ok' : ' FAIL'
    console.log(`${t.toFixed(3)}${ok} ${r.name}: ${typeof r.got === 'number' ? r.got.toFixed(2) : r.got}${r.want != null ? ` (want ${r.want})` : ''}`)
  }
  if (SHOTS) await page.screenshot({ path: join(out, `t${t.toFixed(2)}.${PNG ? 'png' : 'jpg'}`), type: PNG ? 'png' : 'jpeg', ...(PNG ? {} : { quality: 80 }) })
}
await browser.close(); server.close()
