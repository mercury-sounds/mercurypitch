// LEAD-ANSWERS 116, seek order: does a frame render the same after any seek order? S7 at 59.0 seeked first, after 19.6
// and 35.92, and at the end of a straight run in order (58.0 to 59.0, every 1/60 s), each in a fresh page of the
// probe's harness (lab/s07-slide/probe.html, written by lab/s05-shape/probe.mjs: the kit, the fonts, the scene). For
// each case it writes the screenshot and the scene's DOM as drawn (every element's attributes and every layer's style),
// so a pixel difference can be told apart from a difference in what the scene drew.
//   $S/bin/heavy node lab/s07-slide/fix/seekorder.mjs      writes lab/s07-slide/fix/seek/
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'
import { createHash } from 'node:crypto'

const HERE = dirname(fileURLToPath(import.meta.url))
const ROOT = join(HERE, '../../..')
const OUT = join(HERE, 'seek')
mkdirSync(OUT, { recursive: true })
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.webm': 'video/webm', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.wav': 'audio/wav' }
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
// node seekorder.mjs [scene-id T t1,t2 [tag]]   (default: s07-slide 59.0 19.6,35.92); TEST=ghost hides the ghost
// line's group (display none) after the last seek in every case, to test what carries between frames
const [ID, T, EARLY, TAG] = process.argv[2] ? [process.argv[2], Number(process.argv[3]), process.argv[4].split(',').map(Number), process.argv[5] || ''] : ['s07-slide', 59.0, [19.6, 35.92], '']
const cases = {
  first: [T],
  after: [...EARLY, T],
  straight: [...Array.from({ length: 61 }, (_, k) => T - 1 + k / 60)],
}
const dump = () => {
  const root = document.querySelector('.scene')
  const lines = []
  const walk = (el, d) => {
    if (el.nodeType !== 1 || el.tagName === 'VIDEO') return
    const at = [...el.attributes].map((a) => `${a.name}=${a.value}`).sort().join(' ')
    lines.push(`${d}${el.tagName} ${at}${el.childElementCount ? '' : ' :: ' + el.textContent}`)
    for (const c of el.children) walk(c, d + ' ')
  }
  walk(root, '')
  return lines.join('\n')
}
const report = []
for (const [name, times] of Object.entries(cases)) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
  await page.goto(`http://127.0.0.1:${port}/lab/${ID}/probe.html`, { waitUntil: 'load' })
  await page.evaluate(async () => {
    await document.fonts.ready
    for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f)
    await new Promise((r) => setTimeout(r, 80))
  })
  for (const t of times) {
    await page.evaluate(async ([id, t]) => { window.__timelines[id].seek(t, false); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))) }, [ID, t])
  }
  if (process.env.TEST === 'ghost') await page.evaluate(async (id) => { window.__sceneProbe[id].ch.lines.ghost.g.setAttribute('display', 'none'); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))) }, ID)
  const base = `${ID}${TAG}-${name}`
  await page.screenshot({ path: join(OUT, `${base}-${T.toFixed(2)}.png`) })
  const dom = await page.evaluate(dump)
  writeFileSync(join(OUT, `${base}-dom.txt`), dom)
  report.push(`${ID}${TAG} ${name}: seeks ${times.length === 61 ? `${(T - 1).toFixed(2)} to ${T.toFixed(2)} every 1/60 s` : times.join(', ')}; DOM sha256 ${createHash('sha256').update(dom).digest('hex').slice(0, 16)}`)
  await page.close()
}
await browser.close()
server.close()
writeFileSync(join(OUT, `REPORT-${ID}${TAG}.txt`), report.join('\n') + '\n')
console.log(report.join('\n'))
