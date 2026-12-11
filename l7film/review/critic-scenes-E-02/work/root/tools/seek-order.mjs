// Seek order for a scene or a kit lab page (STORYBOARD § Build checks; Lesson 6's kit pass; KIT-HYGIENE 10, 11):
// a frame must render the same reached directly or after earlier frames. Each case is one target time rendered on
// a fresh page directly, and on a fresh page after the earlier times given, in Chromium with the film's fonts and
// the kit (the hosts' videos hidden: their frames are the renderer's); the two PNGs are compared pixel by pixel.
//
//   node tools/seek-order.mjs <scene-id | kit:name> "<target,earlier,earlier>" ["<target,earlier,...>" ...] [--dom]
//
// Prints, a case: the pixels that differ, how many by 16 levels or more, the largest difference and where. 0 is
// the pass; exit 1 otherwise. --dom also compares every element's attributes and inline style on the two pages,
// hidden ones too: pixels that differ over an identical DOM are Chromium's raster, any other difference is the
// scene's or the kit's, and this names the attribute. PNGs go to $SEEK_OUT (default /dev/shm/seek-order) and are
// removed. One Chromium; run it inside the scratchpad's heavy helper.
// What the kit step found, so a builder knows where to look: a soft layer that is faded or moved over once stays in
// a compositing layer of its own (the room's are there from the first frame now: lesson.js); a mask keeps raster
// from the frames before (use none); a faded thing must go out of the paint (L.show); world type under a push
// must be laid out again when the scale changes (L.typeLayer does).
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync, rmSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'
import { spawnSync } from 'node:child_process'
const HERE = dirname(fileURLToPath(import.meta.url)), ROOT = join(HERE, '..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const args = process.argv.slice(2), DOM = args.includes('--dom')
const [target, ...caseArgs] = args.filter((a) => !a.startsWith('--'))
if (!target || !caseArgs.length) { console.error('usage: node tools/seek-order.mjs <scene-id | kit:name> "<target,earlier,...>" ... [--dom]'); process.exit(2) }
const kit = target.startsWith('kit:') ? target.slice(4) : null
const id = kit ? `kit-${kit}` : target
const file = kit ? join(ROOT, 'lab/kit-src', `${kit}.html`) : join(ROOT, 'compositions', `${target}.html`)
if (!existsSync(file)) { console.error(`no such page: ${file}`); process.exit(2) }
const cases = caseArgs.map((c) => c.split(',').map(Number))
const src = readFileSync(file, 'utf8')
const body = src.slice(src.indexOf('<body>') + 6, src.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
const extra = (src.match(/data-kit-extra="([^"]*)"/) || [, ''])[1].split(',').map((s) => s.trim()).filter(Boolean)
const scripts = readFileSync(join(ROOT, 'assets/lib/scripts.txt'), 'utf8').split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#')).concat(extra).map((p) => `<script src="/${p}"></script>`).join('\n')
const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
const html = `<!doctype html><html lang="en"><head><meta charset="UTF-8" />${scripts}<link rel="stylesheet" href="/assets/lib/lesson.css" /><style>${fonts}
html, body { margin: 0; background: #0d1117; } #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; } video { visibility: hidden !important; }</style></head><body><div id="root">${body}</div></body></html>`
const TYPES = { '.js': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.svg': 'image/svg+xml', '.webm': 'video/webm', '.json': 'application/json', '.png': 'image/png' }
const server = createServer((req, res) => {
  const url = decodeURIComponent(req.url.split('?')[0])
  if (url === '/__page.html') { res.writeHead(200, { 'content-type': 'text/html' }); res.end(html); return }
  const f = join(ROOT, normalize(url).replace(/^(\.\.[/\\])+/, ''))
  if (!f.startsWith(ROOT) || !existsSync(f)) { res.writeHead(404); res.end(); return }
  res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); res.end(readFileSync(f))
})
await new Promise((r) => server.listen(0, '127.0.0.1', r))
const OUT = join(process.env.SEEK_OUT || '/dev/shm/seek-order', id)
mkdirSync(OUT, { recursive: true })
const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const reach = async (times, png) => {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
  await page.goto(`http://127.0.0.1:${server.address().port}/__page.html`, { waitUntil: 'load' })
  await page.evaluate(async () => { await document.fonts.ready; for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "700 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Instrument Serif'", "400 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f); await new Promise((r) => setTimeout(r, 60)) })
  for (const t of times) await page.evaluate(async ([id, t]) => { window.__timelines[id].seek(t, false); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r()))) }, [id, t])
  await page.screenshot({ path: png, type: 'png' })
  const dom = DOM ? await page.evaluate(() => [...document.querySelectorAll('#root *')].map((el) => {
    const path = []
    for (let e = el; e && e.id !== 'root' && path.length < 4; e = e.parentNode) path.unshift(e.tagName + (e.getAttribute('class') ? '.' + e.getAttribute('class').split(' ')[0] : ''))
    return { path: path.join(' > '), attrs: Object.fromEntries([...el.attributes].filter((a) => a.name !== 'id' && !/url\(#/.test(a.value)).map((a) => [a.name, a.value])) }
  })) : null
  await page.close()
  return dom
}
let bad = 0
for (const c of cases) {
  const tag = c[0].toFixed(2), a = join(OUT, `t${tag}-direct.png`), b = join(OUT, `t${tag}-after.png`)
  const da = await reach([c[0]], a), db = await reach([...c.slice(1), c[0]], b)
  const r = spawnSync('python3', ['-I', '-c', `
import sys, numpy as np
from PIL import Image
A, B = (np.asarray(Image.open(p).convert('RGB')).astype(int) for p in sys.argv[1:3])
df = np.abs(A - B).max(axis=2); n = int((df > 0).sum())
where = ''
if n:
    ys, xs = np.nonzero(df); where = f' in x {xs.min()} to {xs.max()}, y {ys.min()} to {ys.max()}'
print(f'{n} px differ ({int((df >= 16).sum())} by 16 or more, largest {int(df.max())}){where}')
sys.exit(1 if n else 0)`, a, b], { encoding: 'utf8' })
  console.log(`${id} ${tag} direct, and after ${c.slice(1).join(', ')}: ${r.stdout.trim() || r.stderr.trim()}`)
  if (r.status !== 0) bad++
  if (DOM) {
    let n = 0
    if (da.length !== db.length) console.log(`  element count differs: ${da.length} direct, ${db.length} after`)
    for (let i = 0; i < Math.min(da.length, db.length); i++) for (const k of new Set([...Object.keys(da[i].attrs), ...Object.keys(db[i].attrs)])) if (da[i].attrs[k] !== db[i].attrs[k] && n++ < 24) console.log(`  #${i} ${da[i].path} [${k}]: ${String(da[i].attrs[k]).slice(0, 90)} | ${String(db[i].attrs[k]).slice(0, 90)}`)
    console.log(`  DOM: ${da.length} elements, ${n} attributes differ`)
  }
}
await browser.close(); server.close()
rmSync(OUT, { recursive: true, force: true })
process.exit(bad ? 1 : 0)
