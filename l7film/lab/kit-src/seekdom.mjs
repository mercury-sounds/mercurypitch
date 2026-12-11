// Seek order, the DOM's side (after Lesson 6's kit pass, seekdom.mjs): one lab page reached at a time directly, and
// after earlier times, on fresh pages; every element's attributes and inline style are compared, hidden ones too.
// A frame whose pixels differ by seek order with the DOM identical is Chromium's raster; with a DOM difference it is
// the kit's, and this names the attribute.   node lab/kit-src/seekdom.mjs <name> <target> <earlier> [<earlier> ...]
import { createServer } from 'node:http'
import { existsSync, readFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'
const HERE = dirname(fileURLToPath(import.meta.url)), ROOT = join(HERE, '../..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const [name, target, ...earlier] = process.argv.slice(2)
const TYPES = { '.js': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.svg': 'image/svg+xml' }
const src = readFileSync(join(HERE, `${name}.html`), 'utf8')
const body = src.slice(src.indexOf('<body>') + 6, src.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
const extra = (src.match(/data-kit-extra="([^"]*)"/) || [, ''])[1].split(',').map((s) => s.trim()).filter(Boolean)
const scripts = readFileSync(join(ROOT, 'assets/lib/scripts.txt'), 'utf8').split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#')).concat(extra).map((p) => `<script src="/${p}"></script>`).join('\n')
const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
const html = `<!doctype html><html lang="en"><head><meta charset="UTF-8" />${scripts}<link rel="stylesheet" href="/assets/lib/lesson.css" /><style>${fonts}html, body { margin: 0; background: #0d1117; } #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; }</style></head><body><div id="root">${body}</div></body></html>`
const server = createServer((req, res) => {
  const url = decodeURIComponent(req.url.split('?')[0])
  if (url === '/__page.html') { res.writeHead(200, { 'content-type': 'text/html' }); res.end(html); return }
  const f = join(ROOT, normalize(url).replace(/^(\.\.[/\\])+/, ''))
  if (!f.startsWith(ROOT) || !existsSync(f)) { res.writeHead(404); res.end(); return }
  res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); res.end(readFileSync(f))
})
await new Promise((r) => server.listen(0, '127.0.0.1', r))
const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const dump = async (times) => {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
  await page.goto(`http://127.0.0.1:${server.address().port}/__page.html`, { waitUntil: 'load' })
  await page.evaluate(async () => { await document.fonts.ready; for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "700 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Instrument Serif'", "400 30px 'Inter'"]) await document.fonts.load(f); await new Promise((r) => setTimeout(r, 60)) })
  for (const t of times) await page.evaluate(async ([id, t]) => { window.__timelines[id].seek(t, false); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r()))) }, [`kit-${name}`, Number(t)])
  const out = await page.evaluate(() => [...document.querySelectorAll('#root *')].map((el, i) => {
    const path = []
    for (let e = el; e && e.id !== 'root' && path.length < 4; e = e.parentNode) path.unshift(e.tagName + (e.getAttribute('class') ? '.' + e.getAttribute('class').split(' ')[0] : ''))
    return { i, path: path.join(' > '), attrs: Object.fromEntries([...el.attributes].filter((a) => !/^id$/.test(a.name) && !/url\(#/.test(a.value)).map((a) => [a.name, a.value])), text: el.children.length ? '' : el.textContent }
  }))
  await page.close()
  return out
}
const A = await dump([target]), B = await dump([...earlier, target])
await browser.close(); server.close()
let n = 0
if (A.length !== B.length) console.log(`element count differs: ${A.length} direct, ${B.length} after`)
for (let i = 0; i < Math.min(A.length, B.length); i++) {
  const a = A[i], b = B[i]
  for (const k of new Set([...Object.keys(a.attrs), ...Object.keys(b.attrs)])) if (a.attrs[k] !== b.attrs[k]) { if (n++ < 40) console.log(`#${i} ${a.path} [${k}]\n    direct: ${String(a.attrs[k]).slice(0, 160)}\n    after:  ${String(b.attrs[k]).slice(0, 160)}`) }
  if (a.text !== b.text && n++ < 40) console.log(`#${i} ${a.path} text: ${a.text.slice(0, 60)} | ${b.text.slice(0, 60)}`)
}
console.log(`${name} ${target} direct, and after ${earlier.join(', ')}: ${A.length} elements, ${n} differences`)
