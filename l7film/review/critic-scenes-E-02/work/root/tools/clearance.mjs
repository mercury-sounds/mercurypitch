// The pixel clearance probe (LEAD-ANSWERS 70, 90): every type box against every stroke, bead and other type box on
// screen, sampled every 1/60 s through windows that cover every second of the page, in Chromium with the film's fonts
// and the kit. A pair under --min (12 px, the board's rule) FAILS when either
//   motion   it comes closer in the middle of a window than at both of its ends (a cross-fade in place, a bead
//            carried through a label, a number travelling through a strip), or
//   arrives  it ends a window under --min when its first sample in that window was --min or more, or absent (a
//            label that lands, or a mark that moves, too near: LEAD-ANSWERS 90).
// A pair that stands under --min from a window's first sample to its last, without coming closer, is a still's
// clearance (the board's business: tools/board-geom.py) and is listed, not failed; so are the pairs from --min to
// --min + 1 px. Windows are half-open, [a, b): the last sample is 1 ms before b, so a lab's cut at b (a new
// segment's state) belongs to the next window, whose first sample sees it standing. Any part of [0, D] that the
// page's windows leave out is added as a window of its own (every lab second, LEAD-ANSWERS 90).
//
//   node tools/clearance.mjs kit:<name> [--windows=a-b,c-d] [--fps=60] [--min=12]   a kit lab page (lab/kit-src)
//   node tools/clearance.mjs <scene-id> [...]                                          a scene (compositions/)
//
// Windows default to the page's own (window.__clearance[id].windows, scene seconds), else the whole page. Writes
// lab/<kit-name | scene-id>/CLEARANCE.md and clearance.json; exits 1 on a failure. One Chromium; run it
// inside the scratchpad's heavy helper. Playwright and Chromium are the container's, as lab/kit-src/probe.mjs.
//
// What it measures, in screen px after every transform (CSS layers included):
//   type      each visible SVG text (opacity, its layers' included, 0.08 or more): its INK box from L.measure (the
//             board's model: advance, left and right bearing, ink top and bottom, accidentals raised) at its own
//             font, size and weight, placed at its first glyph's start and mapped by the text's screen matrix (a
//             flip's scaleY, a pulse, a camera, a float layer all included)
//   geometry  each visible circle and ellipse (a filled one as a disc, a stroked one as its ring), and every
//             stroked path, line, polyline and rect, sampled along its length every 4 px, half its stroke wide.
//             Fill-only rects are ground (the chart's rows, plates, panels' fills) and are not geometry; nor is
//             anything in the room's far, under, near, back or vignette layers (staves, bokeh, dust), nor a circle
//             over 400 px (the field, the approach's bead once it fills the frame); nor a lab's annotations (an
//             ancestor marked data-clear-skip, and the kit labs' note line, mono at y 1060). The approach's own
//             layer (its bead as it grows) is measured (LEAD-ANSWERS 84)
//             Lesson 7: a path marked data-clear-zone (a hatch) is measured as its whole box (the board's Z)
//   own       Lesson 7, fix round 01 (LEAD-ANSWERS 109): a plate's type is not paired with the strokes it covers, nor
//             with its own unit's (data-own), but it IS measured against its own outline: the plate's stroked rect or
//             path (a child of the plate marked data-outline, else its largest stroked child), from the inside. Type
//             that crosses its outline or stands outside it, on any frame, FAILS (outside its own outline); type
//             inside it nearer than --min is listed. A plate whose outline is marked data-outline also holds its
//             drawings: each of its strokes, beads and rings must stay inside the outline's inner edge on every frame
//             (a panel that grows with its drawings). The outline is its stroke's box; type near a rounded corner is
//             measured to the stroke itself
//   pairs     type with geometry, and type with other type; a text and the strokes inside its own capsule or
//             belief row (an ancestor marked data-own) are one unit and not paired; a text on a plate (the "≠") is
//             not paired with strokes (the plate covers them on purpose). A stroke or fill under 12 % is ground
//   accuracy  the ink boxes are the board's model of each whole line (canvas metrics, not pixels): a still's
//             clearance here can read about 1 px under lab/kit-type/WIDTHS.md's, which measures rendered pixels;
//             a stroke is measured to its ink (its centre line less half its width)
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'

const HERE = dirname(fileURLToPath(import.meta.url))
const ROOT = join(HERE, '..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')

const args = process.argv.slice(2)
const target = args.find((a) => !a.startsWith('--'))
if (!target) { console.error('usage: node tools/clearance.mjs <kit:name | scene-id> [--windows=a-b,...] [--fps=60] [--min=12]'); process.exit(2) }
const opt = (name, dflt) => { const a = args.find((x) => x.startsWith(`--${name}=`)); return a ? a.slice(name.length + 3) : dflt }
const FPS = Number(opt('fps', 60)), MIN = Number(opt('min', 12))
const winArg = opt('windows', null)
const kit = target.startsWith('kit:') ? target.slice(4) : null
const id = kit ? `kit-${kit}` : target
const src = kit ? join(ROOT, 'lab/kit-src', `${kit}.html`) : join(ROOT, 'compositions', `${target}.html`)
if (!existsSync(src)) { console.error(`no such page: ${src}`); process.exit(2) }
const outDir = join(ROOT, 'lab', id)
mkdirSync(outDir, { recursive: true })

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
const extra = kit ? (readFileSync(src, 'utf8').match(/data-kit-extra="([^"]*)"/) || [, ''])[1].split(',').map((x) => x.trim()).filter(Boolean) : []   // Lesson 7: as tools/lab.mjs
const scripts = readFileSync(join(ROOT, 'assets/lib/scripts.txt'), 'utf8').split('\n').map((l) => l.trim())
  .filter((l) => l && !l.startsWith('#')).concat(extra).map((p) => `<script src="/${p}"></script>`).join('\n')
const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
const html = readFileSync(src, 'utf8')
const body = html.slice(html.indexOf('<body>') + 6, html.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
writeFileSync(join(outDir, 'clearance.html'), `<!doctype html>
<!-- tools/clearance.mjs's harness for ${kit ? `lab/kit-src/${kit}.html` : `compositions/${target}.html`}: the kit, the fonts, the page. -->
<html lang="en"><head><meta charset="UTF-8" />
${scripts}
<link rel="stylesheet" href="/assets/lib/lesson.css" />
<style>
${fonts}
</style></head><body><div id="root">${body}</div></body></html>
`)

const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
const errors = []
page.on('pageerror', (e) => errors.push(e.message))
await page.goto(`http://127.0.0.1:${port}/lab/${id}/clearance.html`, { waitUntil: 'load' })
await page.evaluate(async () => {
  await document.fonts.ready
  for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "700 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Inter'", "600 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f)
  await new Promise((r) => setTimeout(r, 50))
})
const res = await page.evaluate(({ id, FPS, MIN, winArg }) => {
  const tl = (window.__timelines || {})[id]
  if (!tl) return { error: `no timeline window.__timelines['${id}']` }
  const D = tl.duration()
  let windows = (window.__clearance && window.__clearance[id] && window.__clearance[id].windows) || [[0, D]]
  if (winArg) windows = winArg.split(',').map((w) => w.split('-').map(Number))
  else {
    // every second of the page: the parts of [0, D] the page's windows leave out become windows of their own
    const ws = windows.map((w) => [Math.max(0, w[0]), Math.min(D, w[1])]).filter((w) => w[1] > w[0]).sort((a, b) => a[0] - b[0])
    const all = []
    let at = 0
    for (const w of ws) { if (w[0] > at + 1e-6) all.push([at, w[0]]); all.push(w); at = Math.max(at, w[1]) }
    if (D > at + 1e-6) all.push([at, D])
    windows = all
  }
  const SKIP_LAYERS = ['far', 'under', 'near', 'back', 'vignette', 'floor-layer']
  const layerOf = (el) => { let e = el; while (e && e !== document.body) { if (e.classList && e.classList.contains('layer')) return e; e = e.parentNode } return null }
  // the room's own staves and bokeh wherever they are drawn (L.roomCut draws the outgoing framing's), and a lab's
  // annotations (marked data-clear-skip: its notes and instruments) are not the film's type or marks
  const skipped = (el) => { const l = layerOf(el); return (l && SKIP_LAYERS.some((c) => l.classList.contains(c))) || !!el.closest('.staves, .bokeh, [data-clear-skip]') }
  let CACHE = new Map()                                     // an element's alpha with its ancestors', per frame
  const effA = (el) => {
    if (!el || el.nodeType !== 1) return 1
    if (CACHE.has(el)) return CACHE.get(el)
    const cs = getComputedStyle(el)
    const a = cs.display === 'none' || cs.visibility === 'hidden' ? 0 : Number(cs.opacity) * (Number(cs.opacity) > 0 ? effA(el.parentNode) : 1)
    CACHE.set(el, a)
    return a
  }
  const inDefs = (el) => !!el.closest('defs, mask, clipPath, filter, pattern, linearGradient, radialGradient, marker, symbol')
  const ownOf = (el) => el.closest('[data-own], .label-plate, .label-back')
  const NAMES = new Map()
  let nid = 0
  const nameOf = (el) => {
    if (NAMES.has(el)) return NAMES.get(el)
    let n
    if (el.tagName === 'text') n = `"${el.textContent}"`
    else {
      const cls = (e) => (e && e.getAttribute && e.getAttribute('class')) || ''
      let e = el, path = []
      while (e && e.tagName !== 'svg' && path.length < 3) { const c = cls(e); if (c) path.push(c.split(' ')[0]); e = e.parentNode }
      n = `${el.tagName}${path.length ? ' in ' + path.join(' < ') : ''}`
    }
    n += ` #${++nid}`
    NAMES.set(el, n)
    return n
  }
  const famOf = (ff) => /Outfit/i.test(ff) ? 'outfit' : /Inter/i.test(ff) ? 'inter' : /JetBrains/i.test(ff) ? 'mono' : /Instrument/i.test(ff) ? 'serif' : /Noto Music/i.test(ff) ? 'music' : 'outfit'
  const mapPt = (m, x, y) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f]
  const typeBox = (el) => {
    const str = el.textContent
    if (!str || !str.trim()) return null
    const cs = getComputedStyle(el)
    const size = parseFloat(cs.fontSize), family = famOf(cs.fontFamily), weight = parseInt(cs.fontWeight, 10) || 400
    const ls = parseFloat(cs.letterSpacing)
    const tracking = Number.isFinite(ls) ? ls / size : 0
    const m = L.measure(str, { size, family, weight, tracking })
    let p
    try { p = el.getStartPositionOfChar(0) } catch (e) { return null }
    const M = el.getScreenCTM()
    if (!M) return null
    const cs4 = [[p.x + m.left, p.y - m.top], [p.x + m.right, p.y - m.top], [p.x + m.left, p.y + m.bot], [p.x + m.right, p.y + m.bot]].map(([x, y]) => mapPt(M, x, y))
    const xs = cs4.map((q) => q[0]), ys = cs4.map((q) => q[1])
    return { x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys) }
  }
  const geom = (el, a) => {
    const cs = getComputedStyle(el)
    const M = el.getScreenCTM()
    if (!M) return null
    const sc = Math.sqrt(Math.abs(M.a * M.d - M.b * M.c))
    // a paint under 12 % is ground, not a mark (the anchor board's slot rules at 8 %, the chart's rows)
    const stroke = cs.stroke && cs.stroke !== 'none' && Number(cs.strokeOpacity) * a >= 0.12
    const fill = cs.fill && cs.fill !== 'none' && Number(cs.fillOpacity) * a >= 0.12
    const sw = stroke ? (parseFloat(cs.strokeWidth) || 1) * sc : 0
    const tag = el.tagName
    // Lesson 7: a zone of pattern (a hatch, marked data-clear-zone) is its whole box, as the board's Z: type may not
    // touch it or stand within the minimum of it, but on a plate (a hatch's own lines are too many to sample)
    if (el.hasAttribute('data-clear-zone')) {
      if (!stroke && !fill) return null
      let b
      try { b = el.getBBox() } catch (e) { return null }
      if (!(b.width > 0 && b.height > 0)) return null
      const [X0, Y0] = mapPt(M, b.x, b.y), [X1, Y1] = mapPt(M, b.x + b.width, b.y + b.height)
      return { kind: 'zone', x0: Math.min(X0, X1), y0: Math.min(Y0, Y1), x1: Math.max(X0, X1), y1: Math.max(Y0, Y1) }
    }
    if (tag === 'circle' || tag === 'ellipse') {
      const cx = el.cx.baseVal.value, cy = el.cy.baseVal.value
      const rx = tag === 'circle' ? el.r.baseVal.value : el.rx.baseVal.value, ry = tag === 'circle' ? rx : el.ry.baseVal.value
      if (!(fill || stroke) || rx <= 0) return null
      const [X, Y] = mapPt(M, cx, cy), R = Math.max(rx, ry) * sc
      if (R > 400) return null
      return { kind: fill ? 'disc' : 'ring', x: X, y: Y, r: R + (fill ? sw / 2 : 0), w: sw / 2 }
    }
    if (!stroke) return null
    if (tag === 'rect' || tag === 'path' || tag === 'line' || tag === 'polyline' || tag === 'polygon') {
      let len = 0
      try { len = el.getTotalLength() } catch (e) { return null }
      if (!(len > 0)) return null
      const n = Math.min(600, Math.max(2, Math.ceil((len * sc) / 4)))
      const pts = []
      for (let i = 0; i <= n; i++) { const q = el.getPointAtLength((len * i) / n); pts.push(mapPt(M, q.x, q.y)) }
      return { kind: 'pts', pts, w: sw / 2 }
    }
    return null
  }
  const boxDist = (b, g) => {
    const d = (x, y) => Math.hypot(Math.max(b.x0 - x, 0, x - b.x1), Math.max(b.y0 - y, 0, y - b.y1))
    if (g.kind === 'disc') return d(g.x, g.y) - g.r
    if (g.kind === 'zone') { const dx = Math.max(g.x0 - b.x1, b.x0 - g.x1, 0), dy = Math.max(g.y0 - b.y1, b.y0 - g.y1, 0); return dx || dy ? Math.hypot(dx, dy) : -1 }
    if (g.kind === 'ring') {
      // the nearest point of the ring to the box: inside the ring, the box's farthest corner decides
      const dn = d(g.x, g.y)
      const far = Math.max(...[[b.x0, b.y0], [b.x1, b.y0], [b.x0, b.y1], [b.x1, b.y1]].map(([x, y]) => Math.hypot(x - g.x, y - g.y)))
      if (far < g.r) return g.r - far - g.w
      return Math.max(dn - g.r, 0) - g.w
    }
    let best = Infinity
    for (const [x, y] of g.pts) { const v = d(x, y); if (v < best) best = v }
    return best - g.w
  }
  const bb = (a, b) => {
    const dx = Math.max(a.x0 - b.x1, b.x0 - a.x1), dy = Math.max(a.y0 - b.y1, b.y0 - a.y1)
    if (dx < 0 && dy < 0) return Math.max(dx, dy)
    return Math.hypot(Math.max(dx, 0), Math.max(dy, 0))
  }
  const pairs = new Map()                                  // key -> { a, b, min, at, ends: [first, last] }
  const ownRows = new Map()                                // a plate's type and drawings against its own outline: the least margin
  let frames = 0
  const near = []
  for (const [w0, w1] of windows) {
    const steps = Math.max(1, Math.round((w1 - w0) * FPS))
    // half-open: the last sample 1 ms before w1, unless w1 is the page's end
    const wEnd = w1 >= D - 1e-6 ? w1 : w1 - 0.001
    const seen = new Map()
    const seenIn = new Map()
    for (let k = 0; k <= steps; k++) {
      const t = w0 + ((wEnd - w0) * k) / steps
      tl.seek(t, false)
      CACHE = new Map()
      frames++
      const texts = [], geos = []
      for (const el of document.querySelectorAll('svg text')) {
        if (inDefs(el) || skipped(el)) continue
        if (el.getAttribute('y') === '1060' && /JetBrains/.test(getComputedStyle(el).fontFamily)) continue      // a lab's note line
        const a = effA(el)
        if (a * Number(getComputedStyle(el).fillOpacity) < 0.08) continue
        const b = typeBox(el)
        if (b) texts.push({ el, b, own: ownOf(el), plate: !!el.closest('.label-plate, [data-plate]'), P: el.closest('.label-plate, [data-plate]') })      // Lesson 7: a pill, a chip or a panel carries its own ground (data-plate)
      }
      for (const el of document.querySelectorAll('svg circle, svg ellipse, svg path, svg line, svg polyline, svg polygon, svg rect')) {
        if (inDefs(el) || skipped(el)) continue
        const a = effA(el)
        if (a < 0.08) continue
        const g = geom(el, a)
        if (g) geos.push({ el, g, own: ownOf(el), P: el.closest('.label-plate, [data-plate]') })
      }
      // a plate's own outline (fix round 01): its child marked data-outline, else its largest stroked child
      const outlines = new Map()
      const outlineOf = (P) => {
        if (!outlines.has(P)) {
          const kids = geos.filter((G) => G.P === P && G.g.kind === 'pts' && G.el.parentNode === P)
          const box = (G) => { const xs = G.g.pts.map((q) => q[0]), ys = G.g.pts.map((q) => q[1]); return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)] }
          const area = (G) => { const b = box(G); return (b[2] - b[0]) * (b[3] - b[1]) }
          const O = kids.find((G) => G.el.hasAttribute('data-outline')) || kids.sort((a, b) => area(b) - area(a))[0] || null
          outlines.set(P, O ? { G: O, b: box(O), w: O.g.w, holds: O.el.hasAttribute('data-outline') } : null)
        }
        return outlines.get(P)
      }
      // how far a box stands inside an outline's inner edge (negative: across it or outside it)
      const inner = (b, O) => Math.min(b.x0 - (O.b[0] + O.w), O.b[2] - O.w - b.x1, b.y0 - (O.b[1] + O.w), O.b[3] - O.w - b.y1)
      const extent = (g) => {
        if (g.kind === 'pts') { const xs = g.pts.map((q) => q[0]), ys = g.pts.map((q) => q[1]); return { x0: Math.min(...xs) - g.w, y0: Math.min(...ys) - g.w, x1: Math.max(...xs) + g.w, y1: Math.max(...ys) + g.w } }
        if (g.kind === 'zone') return g
        const e = g.r + (g.kind === 'ring' ? g.w : 0)
        return { x0: g.x - e, y0: g.y - e, x1: g.x + e, y1: g.y + e }
      }
      const ownNote = (A, O, v) => {
        const key = nameOf(A) + ' | its own outline ' + nameOf(O.G.el)
        let r = seenIn.get(key)
        if (!r) { r = { a: nameOf(A), b: 'its own outline (' + nameOf(O.G.el) + ')', min: Infinity, at: null, w: [w0, w1], own: true }; seenIn.set(key, r) }
        if (v < r.min) { r.min = v; r.at = t }
      }
      for (const T of texts) {
        if (!T.P) continue
        const O = outlineOf(T.P)
        if (!O) continue
        let v = inner(T.b, O)
        if (v >= 0) v = Math.min(v, boxDist(T.b, O.G.g))
        ownNote(T.el, O, v)
      }
      for (const G of geos) {
        if (!G.P) continue
        const O = outlineOf(G.P)
        if (!O || !O.holds || O.G === G) continue
        ownNote(G.el, O, inner(extent(G.g), O))
      }
      const note = (A, B, v) => {
        const key = nameOf(A) + ' | ' + nameOf(B)
        let r = seen.get(key)
        if (!r) { r = { a: nameOf(A), b: nameOf(B), min: Infinity, at: null, first: k === 0 ? v : Infinity, last: Infinity, w: [w0, w1] }; seen.set(key, r) }
        if (v < r.min) { r.min = v; r.at = t }
        if (k === steps) r.last = v
      }
      for (const T of texts) {
        for (const G of geos) {
          if (T.own && T.own === G.own) continue
          if (T.plate) continue                              // a plate is ground laid over the strokes under it, on purpose
          const v = boxDist(T.b, G.g)
          if (v < MIN + 4) note(T.el, G.el, v)
        }
        for (const U of texts) {
          if (U.el === T.el || nameOf(U.el) < nameOf(T.el)) continue
          if (T.own && T.own === U.own) continue
          const v = bb(T.b, U.b)
          if (v < MIN + 4) note(T.el, U.el, v)
        }
      }
    }
    for (const [key, r] of seenIn) {
      r.min = Math.round(r.min * 1000) / 1000
      r.fail = r.min < 0
      const old = ownRows.get(key)
      if (!old || r.min < old.min) ownRows.set(key, r)
    }
    for (const [key, r] of seen) {
      // distances to 0.001 px: the ink model's float noise (an 11.999996) is not a clearance
      for (const k of ['min', 'first', 'last']) if (Number.isFinite(r[k])) r[k] = Math.round(r[k] * 1000) / 1000
      r.motion = r.min < MIN && r.min < Math.min(r.first, r.last) - 0.5
      r.arrives = r.last < MIN && !(r.first < MIN)
      r.fail = r.motion || r.arrives
      const old = pairs.get(key)
      // a failing window's record wins; else the nearest
      if (!old || (r.fail && !old.fail) || (r.fail === old.fail && r.min < old.min)) pairs.set(key, r)
    }
  }
  const rows = [...pairs.values()].filter((r) => r.min < MIN + 1)
  return { D, windows, frames, rows, own: [...ownRows.values()] }
}, { id, FPS, MIN, winArg })
await browser.close()
server.close()
if (res.error) { console.error(res.error); process.exit(2) }
const fmt = (v) => (Number.isFinite(v) ? v.toFixed(1) : '-')
const ownFails = res.own.filter((r) => r.fail).sort((a, b) => a.min - b.min)
const fails = res.rows.filter((r) => r.fail).concat(ownFails).sort((a, b) => a.min - b.min)
const still = res.rows.filter((r) => !r.fail && r.min < MIN).sort((a, b) => a.min - b.min)
const close = res.rows.filter((r) => !r.fail && r.min >= MIN).sort((a, b) => a.min - b.min)
const cover = res.windows.reduce((s, [a, b]) => s + (b - a), 0)
let md = `# Clearance through motion: ${kit ? `lab/kit-src/${kit}.html` : `compositions/${target}.html`}\n\n`
md += `Written by \`tools/clearance.mjs\` (LEAD-ANSWERS 70, 90): every type box (ink, the board's model) against every stroke, bead and other type box, `
md += `${res.frames} frames at ${FPS} fps over ${res.windows.map(([a, b]) => `${+a.toFixed(3)}-${+b.toFixed(3)} s`).join(', ')} (${cover.toFixed(2)} of the page's ${res.D.toFixed(2)} s). Minimum ${MIN} px.\n\n`
md += `**${fails.length} failure${fails.length === 1 ? '' : 's'}**: a pair closer than ${MIN} px in the middle of a window than at both of its ends (motion), or ending a window under ${MIN} px when its first sample was ${MIN} px or more, or absent (arrives).\n\n`
if (fails.length) {
  md += `| Type | Against | Least (px) | At (s) | Window (s) | First / last sample (px) | Why |\n| - | - | - | - | - | - | - |\n`
  for (const r of fails) md += `| ${r.a} | ${r.b} | ${fmt(r.min)} | ${r.at.toFixed(3)} | ${r.w.map((v) => +v.toFixed(3)).join('-')} | ${fmt(r.first)} / ${fmt(r.last)} | ${r.own ? 'outside its own outline' : r.motion ? 'motion' : 'arrives'} |\n`
  md += '\n'
}
md += `## Under ${MIN} px through a whole window (a still's clearance: the board's, listed, not failed)\n\n`
if (still.length) {
  md += `| Type | Against | Least (px) | At (s) |\n| - | - | - | - |\n`
  for (const r of still) md += `| ${r.a} | ${r.b} | ${fmt(r.min)} | ${r.at.toFixed(3)} |\n`
} else md += 'None.\n'
md += `\n## From ${MIN} to ${MIN + 1} px (listed)\n\n`
if (close.length) {
  md += `| Type | Against | Least (px) | At (s) |\n| - | - | - | - |\n`
  for (const r of close) md += `| ${r.a} | ${r.b} | ${fmt(r.min)} | ${r.at.toFixed(3)} |\n`
} else md += 'None.\n'
const ownList = res.own.slice().sort((a, b) => a.min - b.min)
md += `\n## Inside its own outline (a plate's type, and the drawings of a panel whose outline holds them)\n\n`
md += `Each one's least margin inside its own outline's inner edge over every frame (negative: across it or outside it, a failure). `
md += `${ownList.length} measured, ${ownFails.length} outside.\n\n`
if (ownList.length) {
  md += `| Type or drawing | Outline | Least margin (px) | At (s) |\n| - | - | - | - |\n`
  for (const r of ownList) md += `| ${r.a} | ${r.b} | ${fmt(r.min)} | ${r.at.toFixed(3)} |\n`
}
if (errors.length) md += `\n## Page errors\n\n${errors.map((e) => '- ' + e).join('\n')}\n`
writeFileSync(join(outDir, 'CLEARANCE.md'), md)
writeFileSync(join(outDir, 'clearance.json'), JSON.stringify({ ...res, fails, still, close, errors }, null, 1))
console.log(`${id}: ${res.frames} frames over ${cover.toFixed(2)} of ${res.D.toFixed(2)} s; ${fails.length} failures; ${still.length} still pairs under ${MIN} px; ${close.length} pairs ${MIN} to ${MIN + 1} px; ${res.own.length} inside their own outline, least ${fmt(Math.min(...res.own.map((r) => r.min)))} px; lab/${id}/CLEARANCE.md`)
for (const r of fails.slice(0, 15)) console.log('  FAIL', r.own ? 'outside its own outline' : r.motion ? 'motion' : 'arrives', r.a, '|', r.b, fmt(r.min), 'px at', r.at.toFixed(3), r.own ? '' : `(first ${fmt(r.first)}, last ${fmt(r.last)})`)
for (const r of close) console.log('  12-13', r.a, '|', r.b, fmt(r.min), 'px at', r.at.toFixed(3))
process.exit(fails.length ? 1 : 0)
