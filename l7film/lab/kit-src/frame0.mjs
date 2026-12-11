// Frame 0 against Lesson 6's last tease frame (KIT-HYGIENE 13; HANDOFFS § Carried from Lesson 6; LEAD-ANSWERS 41).
// Lesson 6's s13-next is loaded from its own project (read only) with its own kit and seeked to the last frame
// where its hook stands whole and its column is at rest (its SHRINK0 less one frame); Lesson 7's column lab is
// seeked to frame 0's look. The column, its beads, its bracket and its label are read from both DOMs and compared
// in screen px, and the two pictures are compared pixel by pixel over the column, the bracket and the label, with
// the dust hidden in both (it runs on film time, which the two films do not share) and the hosts' videos hidden.
// Fix round 01 (LEAD-ANSWERS 101, 108): frame 0 with the hosts shown, against Lesson 6's own frame with its hosts: the
// board's frame 0 is Lesson 6's draft 03 at 524.60 (STORYBOARD 1a; review/storyboard-00/l6-draft03-tease-524.60.jpg),
// so that frame is read from Lesson 6's renders/film-draft-03.mp4; this film's side is the column lab at 0.05 s with
// both m01 passes at their first frame placed by L.mercGate at L.HOSTS.mercRight (S1's places), in the room's top
// layer, screenshotted in Chromium. frame0.py compares each host's body box and where its eyes look.
//   $S/bin/heavy node lab/kit-src/frame0.mjs <Lesson 6's project>       writes lab/kit-frame0/COMPARE.md and four crops
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'
import { spawnSync } from 'node:child_process'
const HERE = dirname(fileURLToPath(import.meta.url)), R7 = join(HERE, '../..'), R6 = process.argv[2]
if (!R6 || !existsSync(join(R6, 'compositions/s13-next.html'))) { console.error('usage: node lab/kit-src/frame0.mjs <Lesson 6 project>'); process.exit(2) }
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const TYPES = { '.js': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.svg': 'image/svg+xml', '.webm': 'video/webm', '.json': 'application/json' }
const serve = async (ROOT, html) => {
  const server = createServer((req, res) => {
    const url = decodeURIComponent(req.url.split('?')[0])
    if (url === '/__page.html') { res.writeHead(200, { 'content-type': 'text/html' }); res.end(html); return }
    const f = join(ROOT, normalize(url).replace(/^(\.\.[/\\])+/, ''))
    if (!f.startsWith(ROOT) || !existsSync(f)) { res.writeHead(404); res.end(); return }
    res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); res.end(readFileSync(f))
  })
  await new Promise((r) => server.listen(0, '127.0.0.1', r))
  return server
}
const harness = (ROOT, src, hosts = false) => {
  const body = src.slice(src.indexOf('<body>') + 6, src.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
  const scripts = readFileSync(join(ROOT, 'assets/lib/scripts.txt'), 'utf8').split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#')).map((p) => `<script src="/${p}"></script>`).join('\n')
  const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
  return `<!doctype html><html lang="en"><head><meta charset="UTF-8" />${scripts}<link rel="stylesheet" href="/assets/lib/lesson.css" /><style>${fonts}
html, body { margin: 0; background: #0d1117; } #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; } ${hosts ? '.layer.near' : 'video, .layer.near, .host'} { visibility: hidden !important; }</style></head><body><div id="root">${body}</div></body></html>`
}
const s6 = await serve(R6, harness(R6, readFileSync(join(R6, 'compositions/s13-next.html'), 'utf8')))
const s7 = await serve(R7, harness(R7, readFileSync(join(R7, 'lab/kit-src/column.html'), 'utf8')))
const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const open = async (server) => {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
  await page.goto(`http://127.0.0.1:${server.address().port}/__page.html`, { waitUntil: 'load' })
  await page.evaluate(async () => { await document.fonts.ready; for (const f of ["600 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'"]) await document.fonts.load(f); await new Promise((r) => setTimeout(r, 80)) })
  return page
}
const OUT = '/dev/shm/l7kit-frame0'
mkdirSync(OUT, { recursive: true })
// Lesson 6: its SHRINK0 less one frame, in its own scene time
const p6 = await open(s6)
const a = await p6.evaluate(async () => {
  const sid = 's13-next', t = L.cue('end', 'start', -0.31) - L.scene(sid).start - 1 / 60
  window.__timelines[sid].seek(t, false)
  await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r())))
  const co = window.__sceneProbe[sid].co, R = (el) => { const r = el.getBoundingClientRect(); return [r.x, r.y, r.right, r.bottom] }
  // the 24 rows' top lines, and the foot line: the first octave's last rect before its two sides (s13-next's colLook)
  const lines = [...co.first.rows, ...co.second.rows].map((r) => R(r.line)).concat([R(co.first.g.children[co.first.g.children.length - 3])])
  const p = co.label2.el.getStartPositionOfChar(0), m = co.label2.el.getScreenCTM()
  return { t, film: L.scene(sid).start + t, lineYs: lines.map((b) => (b[1] + b[3]) / 2).sort((x, y) => x - y), lineX: [Math.min(...lines.map((b) => b[0])), Math.max(...lines.map((b) => b[2]))],
    beads: co.beads.map((b) => { const r = R(b.core); return [(r[0] + r[2]) / 2, (r[1] + r[3]) / 2, (r[2] - r[0]) / 2] }), bracket: R(co.bracket.g), label: [m.a * p.x + m.e, m.d * p.y + m.f, co.label2.el.getComputedTextLength(), co.label2.el.textContent] }
})
await p6.screenshot({ path: join(OUT, 'l6.png'), type: 'png' })
const p7 = await open(s7)
const b = await p7.evaluate(async () => {
  window.__timelines['kit-column'].seek(0.05, false)
  await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r())))
  const R = (el) => { const r = el.getBoundingClientRect(); return [r.x, r.y, r.right, r.bottom] }
  const q = (b) => [...document.querySelectorAll(`[data-b="${b}"]`)]
  const lines = [...document.querySelectorAll('.column-lines > rect')].filter((el) => Number(el.getAttribute('fill-opacity')) > 0).map(R)
  const all = [...document.querySelectorAll('.column-lines > rect')].map(R)
  const lab = q('2 octaves')[0], p = lab.getStartPositionOfChar(0), m = lab.getScreenCTM()
  const br = [...q('2-octave bracket'), ...q('bracket tick 1'), ...q('bracket tick 3')].map(R)
  return { shown: lines.length, lineYs: all.map((x) => (x[1] + x[3]) / 2).sort((x, y) => x - y), lineX: [Math.min(...all.map((x) => x[0])), Math.max(...all.map((x) => x[2]))],
    beads: [1, 2, 3].map((i) => { const r = R(q('octave bead ' + i)[0]); return [(r[0] + r[2]) / 2, (r[1] + r[3]) / 2, (r[2] - r[0]) / 2] }),
    bracket: [Math.min(...br.map((x) => x[0])), Math.min(...br.map((x) => x[1])), Math.max(...br.map((x) => x[2])), Math.max(...br.map((x) => x[3]))], label: [m.a * p.x + m.e, m.d * p.y + m.f, lab.getComputedTextLength(), lab.textContent] }
})
await p7.screenshot({ path: join(OUT, 'l7.png'), type: 'png' })
// fix round 01: this film's frame 0 with its hosts (the m01 passes' first frames)
const s7h = await serve(R7, harness(R7, readFileSync(join(R7, 'lab/kit-src/column.html'), 'utf8'), true))
const p7h = await open(s7h)
const hostsErr = await p7h.evaluate(async () => {
  const top = document.querySelector('#root .layer.top')
  if (!top) return 'no room top layer'
  const tag = (id, pass, refl) => {
    const v = document.createElement('video')
    Object.assign(v, { id, className: 'clip', muted: true, preload: 'auto' })
    v.setAttribute('data-merc', pass); if (refl) v.setAttribute('data-merc-refl', '')
    v.setAttribute('data-start', '0'); v.setAttribute('data-duration', '46'); v.setAttribute('data-media-start', '0')
    v.src = `/assets/merc/${pass}-merc.webm`
    document.getElementById('root').appendChild(v)
    return v
  }
  const vs = [tag('f0-m01-blue', 'm01-blue'), tag('f0-m01-blue-refl', 'm01-blue', true), tag('f0-m01-orange', 'm01-orange'), tag('f0-m01-orange-refl', 'm01-orange', true)]
  const H = L.HOSTS.mercRight
  const gm = L.mercGate(top, { start: 0, pass: 'm01-blue', tag: 'f0-m01-blue', ...H.merc })
  const gt = L.mercGate(top, { start: 0, pass: 'm01-orange', tag: 'f0-m01-orange', ...H.tavi })
  window.__timelines['kit-column'].seek(0.05, false)
  gm(0); gt(0)
  await Promise.all(vs.map((v) => new Promise((res) => {
    const go = () => { v.addEventListener('seeked', res, { once: true }); v.currentTime = 0.001 }
    if (v.readyState >= 2) go(); else v.addEventListener('loadeddata', go, { once: true })
    setTimeout(res, 8000)
  })))
  await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r())))
  return vs.every((v) => v.readyState >= 2) ? null : 'a pass did not load'
})
await p7h.screenshot({ path: join(OUT, 'l7h.png'), type: 'png' })
await browser.close(); s6.close(); s7.close(); s7h.close()
if (hostsErr) { console.error('frame 0 with the hosts:', hostsErr); process.exit(1) }
// Lesson 6's own frame with its hosts: its draft 03 at 524.60, the board's frame 0
const draft = join(R6, 'renders/film-draft-03.mp4')
const fr = spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-ss', '524.60', '-i', draft, '-frames:v', '1', join(OUT, 'l6h.png')], { stdio: 'inherit' })
if (fr.status !== 0) { console.error('no frame from', draft); process.exit(1) }
writeFileSync(join(OUT, 'dom.json'), JSON.stringify({ l6: a, l7: b }))
const r = spawnSync('python3', ['-I', join(HERE, 'frame0.py'), OUT, join(R7, 'lab/kit-frame0')], { stdio: 'inherit' })
process.exit(r.status)
