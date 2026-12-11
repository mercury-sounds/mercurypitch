// Screenshots of group A's scenes at exact scene times, in Chromium with the film's fonts and the kit (the probe's
// harness): a quick look while tuning, and frames at exact times for a measurement. The hosts' videos are not
// seeked here (they show no true frame): use it where no host is on screen, or for marks only.
//
//   $S/bin/heavy node lab/s01-cold-open/shots.mjs <out-dir> <scene-id>:<t0>:<t1>[:<fps>] [<scene-id>:<t0>:<t1>[:<fps>] ...]
//
// Writes <out-dir>/<scene-id>-<t>.jpg (quality 95), one a frame from t0 to t1 at fps (60 by default).
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'

const HERE = dirname(fileURLToPath(import.meta.url))
const ROOT = join(HERE, '../..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const [outDir, ...spans] = process.argv.slice(2)
if (!outDir || !spans.length) { console.error('usage: node lab/s01-cold-open/shots.mjs <out-dir> <scene-id>:<t0>:<t1>[:<fps>] ...'); process.exit(2) }
mkdirSync(outDir, { recursive: true })
const jobs = spans.map((s) => { const [sid, a, b, f] = s.split(':'); return { sid, t0: Number(a), t1: Number(b), fps: Number(f || 60) } })
const scenes = [...new Set(jobs.map((j) => j.sid))]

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
const bodies = scenes.map((s) => {
  const html = readFileSync(join(ROOT, 'compositions', `${s}.html`), 'utf8')
  return html.slice(html.indexOf('<body>') + 6, html.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
}).join('\n')
writeFileSync(join(HERE, 'shots.html'), `<!doctype html>
<!-- lab/s01-cold-open/shots.mjs's harness for ${scenes.join(', ')}. -->
<html lang="en"><head><meta charset="UTF-8" />
${scripts}
<link rel="stylesheet" href="/assets/lib/lesson.css" />
<style>
${fonts}
</style></head><body><div id="root">${bodies}</div></body></html>
`)
const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
page.on('pageerror', (e) => console.error('page error', e.message))
await page.goto(`http://127.0.0.1:${port}/lab/s01-cold-open/shots.html`, { waitUntil: 'load' })
await page.evaluate(async () => {
  await document.fonts.ready
  for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Inter'", "600 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f)
  await new Promise((r) => setTimeout(r, 50))
})
let n = 0
for (const j of jobs) {
  await page.evaluate((sid) => { for (const el of document.querySelectorAll('#root > [data-composition-id]')) el.style.display = el.getAttribute('data-composition-id') === sid ? '' : 'none' }, j.sid)
  const steps = Math.round((j.t1 - j.t0) * j.fps)
  for (let k = 0; k <= steps; k++) {
    const t = j.t0 + k / j.fps
    await page.evaluate(async ({ sid, t }) => { window.__timelines[sid].seek(t, false); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r()))) }, { sid: j.sid, t })
    await page.screenshot({ path: join(outDir, `${j.sid}-${t.toFixed(3)}.jpg`), type: 'jpeg', quality: 95 })
    n++
  }
}
await browser.close()
server.close()
console.log(`${n} frames in ${outDir}`)
