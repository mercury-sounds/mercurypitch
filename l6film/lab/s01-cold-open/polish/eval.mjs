// (polish pass) eval.mjs: shots.mjs's harness, running one script in the page instead of screenshots.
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
const ROOT = join(HERE, '../../..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const [sceneArg, scriptFile] = process.argv.slice(2)
if (!sceneArg || !scriptFile) { console.error('usage: node eval.mjs <sid[,sid]> <script.js>'); process.exit(2) }
const scenes = sceneArg.split(',')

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
writeFileSync(join(HERE, 'eval.html'), `<!doctype html>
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
await page.goto(`http://127.0.0.1:${port}/lab/s01-cold-open/polish/eval.html`, { waitUntil: 'load' })
await page.evaluate(async () => {
  await document.fonts.ready
  for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Inter'", "600 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f)
  await new Promise((r) => setTimeout(r, 50))
})
const body = readFileSync(scriptFile, 'utf8')
const out = await page.evaluate(new Function('return (async () => {' + body + '})()'))
console.log(JSON.stringify(out))
await browser.close()
server.close()
