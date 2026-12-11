// The kit's measuring pass for Lesson 7 (after Lesson 6's lab/kit-src/probe.mjs). Each lab page in lab/kit-src/ is
// loaded in Chromium with the real fonts and the kit (assets/lib/scripts.txt, lesson.css, fonts.css.txt, the same
// as tools/lab.mjs), and three things are read from it:
//
//   board   each of the page's stills ({ t, board }) against tools/board-geom.py's numbers for that still
//           (lab/kit-probe/board.json, written by lab/kit-src/board-export.py): every element the page tags with a
//           board item's name is measured in screen px, after every transform, and must stand on the board's box
//           within 1 px (a still's own `tol` may say otherwise). A tag is data-b="<the board's name>" and
//           data-bk="<kind>":
//             type    a text's ink box (L.measure at its own font, placed at its first glyph and mapped by its
//                     screen matrix: the board's model); several texts of one name are one paragraph
//             geo     the geometry's box, no stroke (a line's centre line, a hatch's zone); several are united
//             outer   the geometry's box grown by half its stroke (an outline stroked outside its box)
//             c       a circle: its radius, plus half its stroke for a ring
//             mean    the mean of several elements' boxes (a pair of lines about a path: the path)
//           A type box runs from its ink's left to the later of its ink's right and its advance, as the board's.
//           Board items the page does not tag are listed as not on the page (a lab shows its module, not the scene).
//   checks  the page's own window.__kitProbe[id].check(t) rows at its `times` (a value, what it must be, a tolerance)
//   stills  a JPEG of the frame at each still's time: lab/kit-<name>/still-<t>.jpg
//   seek    with --seek: each of the page's `seek` cases ([target, earlier, ...]) rendered on a fresh page directly,
//           and on a fresh page after the earlier times, as PNGs in $SEEK_OUT/<name>/ for lab/kit-src/seekcmp.py
//
//   $S/bin/heavy node lab/kit-src/probe.mjs [--seek] [--no-stills] [name ...]      (default: every page)
//   SEEK_CASES="47.3,44.5;47.3,45.52" ... --seek <name>     other seek cases than the page's own, for a look
//
// Writes lab/kit-probe/RESULTS.md and results.json (a run of some pages keeps the other pages' rows). One Chromium.
// Playwright and Chromium are the container's (/opt/node-tools, /opt/pw-browsers), as tools/clearance.mjs.

import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'

const HERE = dirname(fileURLToPath(import.meta.url))
const ROOT = join(HERE, '../..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')

const argv = process.argv.slice(2)
const SEEK = argv.includes('--seek'), STILLS = !argv.includes('--no-stills')
const given = argv.filter((a) => !a.startsWith('--'))
const names = given.length ? given : readdirSync(HERE).filter((f) => f.endsWith('.html')).map((f) => f.slice(0, -5)).sort()
const BOARD = JSON.parse(readFileSync(join(ROOT, 'lab/kit-probe/board.json'), 'utf8')).stills
const boardOf = (key) => { const k = Object.keys(BOARD).find((n) => n.startsWith(key)); return k ? { name: k, ...BOARD[k] } : null }

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.webm': 'video/webm', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.wav': 'audio/wav' }
const HARNESS = {}
const server = createServer((req, res) => {
  const url = decodeURIComponent(req.url.split('?')[0])
  if (HARNESS[url]) { res.writeHead(200, { 'content-type': 'text/html' }); res.end(HARNESS[url]); return }
  const p = normalize(url).replace(/^(\.\.[/\\])+/, '')
  const f = join(ROOT, p)
  if (!f.startsWith(ROOT) || !existsSync(f)) { res.writeHead(404); res.end(); return }
  res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' })
  res.end(readFileSync(f))
})
await new Promise((r) => server.listen(0, '127.0.0.1', r))
const port = server.address().port
const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
const scriptsOf = (extra) => readFileSync(join(ROOT, 'assets/lib/scripts.txt'), 'utf8').split('\n').map((l) => l.trim())
  .filter((l) => l && !l.startsWith('#')).concat(extra).map((p) => `<script src="/${p}"></script>`).join('\n')

const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args: ['--autoplay-policy=no-user-gesture-required'] })
let cur = ''
const errors = []
const open = async (name) => {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
  page.on('pageerror', (e) => errors.push(`${cur}: ${e.message}`))
  page.on('console', (m) => { if ((m.type() === 'error' || m.type() === 'warning') && !/Failed to load resource/.test(m.text())) errors.push(`${cur}: [${m.type()}] ${m.text()}`) })
  page.on('response', (r) => { if (r.status() >= 400 && !/favicon/.test(r.url())) errors.push(`${cur}: ${r.status()} ${r.url()}`) })
  await page.goto(`http://127.0.0.1:${port}/__kit/${name}.html`, { waitUntil: 'load' })
  await page.evaluate(async () => {
    await document.fonts.ready
    for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "700 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Instrument Serif'", "400 30px 'Inter'", "600 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f)
    await new Promise((r) => setTimeout(r, 60))
  })
  return page
}
const seekTo = (page, id, t) => page.evaluate(async ([id, t]) => { window.__timelines[id].seek(t, false); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r()))) }, [id, t])

const all = [], pages = {}
for (const name of names) {
  cur = name
  const src = readFileSync(join(HERE, `${name}.html`), 'utf8')
  const body = src.slice(src.indexOf('<body>') + 6, src.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
  // a page may ask for kit files the film does not load (data-kit-extra="assets/lib/a.js,assets/lib/b.js")
  const extra = (src.match(/data-kit-extra="([^"]*)"/) || [, ''])[1].split(',').map((s) => s.trim()).filter(Boolean)
  HARNESS[`/__kit/${name}.html`] = `<!doctype html>
<!-- The probe's harness for lab/kit-src/${name}.html (lab/kit-src/probe.mjs): the kit, the fonts, the page. -->
<html lang="en"><head><meta charset="UTF-8" />
${scriptsOf(extra)}
<link rel="stylesheet" href="/assets/lib/lesson.css" />
<style>
${fonts}
html, body { margin: 0; background: #0d1117; } #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; }
</style></head><body><div id="root">${body}</div></body></html>
`
  const id = `kit-${name}`
  const out = join(ROOT, 'lab', id)
  mkdirSync(out, { recursive: true })
  const page = await open(name)
  const spec = await page.evaluate((id) => { const P = (window.__kitProbe || {})[id]; return P ? { stills: P.stills || [], times: P.times || [], seek: P.seek || [], clip: P.clip || null, contrast: P.contrast || [], D: window.__timelines[id] ? window.__timelines[id].duration() : 0 } : null }, id)
  if (!spec) { all.push({ page: name, t: '-', still: '-', name: 'probe', got: 'no window.__kitProbe or timeline', want: '-', d: 0, tol: 0, pass: false }); await page.close(); continue }
  if (process.env.SEEK_CASES) spec.seek = process.env.SEEK_CASES.split(';').map((c) => c.split(',').map(Number))      // SEEK_CASES="target,earlier,...;...": other cases, for a look
  pages[name] = spec
  // the board's stills
  for (const st of spec.stills) {
    await seekTo(page, id, st.t)
    if (STILLS) await page.screenshot({ path: join(out, `still-${st.t.toFixed(2)}.jpg`), type: 'jpeg', quality: 92 })
    if (!st.board) continue
    const bd = boardOf(st.board)
    if (!bd) { all.push({ page: name, t: st.t, still: st.board, name: 'board still', got: 'no such still in board.json', want: '-', d: 0, tol: 0, pass: false }); continue }
    const got = await page.evaluate(({ id, t }) => {
      const P = window.__kitProbe[id]
      if (P.tag) P.tag(t)
      const mapPt = (m, x, y) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f]
      const famOf = (ff) => /Outfit/i.test(ff) ? 'outfit' : /Inter/i.test(ff) ? 'inter' : /JetBrains/i.test(ff) ? 'mono' : /Instrument/i.test(ff) ? 'serif' : 'outfit'
      const effA = (el) => { let a = 1; for (let e = el; e && e.nodeType === 1; e = e.parentNode) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; a *= Number(cs.opacity) } return a }
      const geo = (el) => {
        const b = el.getBBox(), M = el.getScreenCTM()
        const ps = [[b.x, b.y], [b.x + b.width, b.y], [b.x, b.y + b.height], [b.x + b.width, b.y + b.height]].map(([x, y]) => mapPt(M, x, y))
        const sc = Math.sqrt(Math.abs(M.a * M.d - M.b * M.c)), cs = getComputedStyle(el)
        const sw = cs.stroke && cs.stroke !== 'none' ? (parseFloat(cs.strokeWidth) || 0) * sc : 0
        return { box: [Math.min(...ps.map((p) => p[0])), Math.min(...ps.map((p) => p[1])), Math.max(...ps.map((p) => p[0])), Math.max(...ps.map((p) => p[1]))], sw, fill: cs.fill && cs.fill !== 'none' }
      }
      const type = (el) => {
        const cs = getComputedStyle(el), size = parseFloat(cs.fontSize), family = famOf(cs.fontFamily), weight = parseInt(cs.fontWeight, 10) || 400
        const ls = parseFloat(cs.letterSpacing), tracking = Number.isFinite(ls) ? ls / size : 0
        const m = L.measure(el.textContent, { size, family, weight, tracking }), p = el.getStartPositionOfChar(0), M = el.getScreenCTM()
        const ps = [[p.x + m.left, p.y - m.top], [p.x + Math.max(m.right, m.adv), p.y + m.bot]].map(([x, y]) => mapPt(M, x, y))   // to its advance, as the board's boxes (board_lib.measure)
        const sc = Math.sqrt(Math.abs(M.a * M.d - M.b * M.c))
        return { box: [ps[0][0], ps[0][1], ps[1][0], ps[1][1]], size: size * sc, base: mapPt(M, p.x, p.y)[1] }
      }
      const groups = new Map()
      for (const el of document.querySelectorAll('[data-b]')) {
        const key = el.getAttribute('data-b')
        if (!groups.has(key)) groups.set(key, [])
        groups.get(key).push(el)
      }
      const res = {}
      for (const [key, els] of groups) {
        const kind = els[0].getAttribute('data-bk') || 'geo'
        const shown = els.filter((el) => effA(el) > 0.02)
        if (!shown.length) { res[key] = { hidden: true, kind }; continue }
        let boxes
        try {
          boxes = shown.map((el) => {
            if (kind === 'type') return type(el)
            const g = geo(el)
            if (kind === 'outer') return { box: [g.box[0] - g.sw / 2, g.box[1] - g.sw / 2, g.box[2] + g.sw / 2, g.box[3] + g.sw / 2] }
            if (kind === 'c') { const e = g.fill ? 0 : g.sw / 2; return { box: [g.box[0] - e, g.box[1] - e, g.box[2] + e, g.box[3] + e] } }
            return { box: g.box }
          })
        } catch (e) { res[key] = { error: String(e.message), kind }; continue }
        const each = els[0].hasAttribute('data-beach')
        let box
        if (kind === 'mean') box = [0, 1, 2, 3].map((i) => boxes.reduce((s, b) => s + b.box[i], 0) / boxes.length)
        else box = [Math.min(...boxes.map((b) => b.box[0])), Math.min(...boxes.map((b) => b.box[1])), Math.max(...boxes.map((b) => b.box[2])), Math.max(...boxes.map((b) => b.box[3]))]
        res[key] = { kind, box, n: shown.length, size: boxes[0].size, base: boxes[0].base, each: each ? boxes.map((b) => b.box) : null }
      }
      return res
    }, { id, t: st.t })
    const tol = st.tol ?? 1
    const used = new Map()
    let absent = 0
    // a tag that ends in * is one element for several board items (a path for a hill's three segments): its box
    // against the union of every board box whose name starts so
    const stars = Object.keys(got).filter((k) => k.endsWith('*') && !got[k].hidden && !got[k].error)
    const starOf = (nm) => stars.find((k) => nm.startsWith(k.slice(0, -1)))
    for (const k of stars) {
      const its = bd.items.filter((it) => starOf(it.name) === k)
      if (!its.length) continue
      const want = [Math.min(...its.map((i) => i.box[0])), Math.min(...its.map((i) => i.box[1])), Math.max(...its.map((i) => i.box[2])), Math.max(...its.map((i) => i.box[3]))]
      const d = Math.max(...got[k].box.map((v, i) => Math.abs(v - want[i])))
      all.push({ page: name, t: st.t, still: bd.name, name: `${k} (${its.length} board boxes as one)`, kind: got[k].kind, got: got[k].box.map((v) => v.toFixed(1)).join(', '), want: want.map((v) => v.toFixed(1)).join(', '), d, tol, pass: d <= tol })
    }
    for (const it of bd.items) {
      if (starOf(it.name)) continue
      const g = got[it.name]
      if (!g || g.hidden) { absent++; if (g && g.hidden && !(st.absent || []).includes(it.name)) all.push({ page: name, t: st.t, still: bd.name, name: it.name, got: 'tagged, but not shown at this time', want: it.box.join(', '), d: 0, tol, pass: false }); continue }
      if (g.error) { all.push({ page: name, t: st.t, still: bd.name, name: it.name, got: g.error, want: it.box.join(', '), d: 0, tol, pass: false }); continue }
      // several board items of one name: the page's elements in order, one each (data-beach)
      let box = g.box
      if (g.each) { const k = used.get(it.name) || 0; used.set(it.name, k + 1); box = g.each[k] || g.box }
      const d = Math.max(...box.map((v, i) => Math.abs(v - it.box[i])))
      const itol = (st.tols && st.tols[it.name]) ?? tol
      all.push({ page: name, t: st.t, still: bd.name, name: it.name, kind: g.kind, got: box.map((v) => v.toFixed(1)).join(', '), want: it.box.map((v) => v.toFixed(1)).join(', '), d, tol: itol, pass: d <= itol,
        size: it.kind === 'type' ? `${g.size.toFixed(1)} px (board ${it.size})` : '' })
    }
    const extraTags = Object.keys(got).filter((k) => !got[k].hidden && !bd.items.some((it) => it.name === k || (k.endsWith('*') && it.name.startsWith(k.slice(0, -1)))))
    absent -= 0
    all.push({ page: name, t: st.t, still: bd.name, name: `(${bd.items.filter((it) => starOf(it.name) || (got[it.name] && !got[it.name].hidden)).length} of the board's ${bd.items.length} boxes are on this page${extraTags.length ? `; tagged but not in this still: ${extraTags.join(', ')}` : ''})`, got: '', want: '', d: 0, tol, pass: true, info: true })
  }
  // the page's own checks
  if (spec.times.length) {
    const rows = await page.evaluate(async ({ id, times }) => {
      const P = window.__kitProbe[id], tl = window.__timelines[id], rows = []
      for (const t of times) {
        tl.seek(t, false)
        await new Promise((r) => requestAnimationFrame(() => r()))
        try { for (const c of P.check(t) || []) rows.push({ t, ...c }) } catch (e) { rows.push({ t, name: 'check threw', got: String(e.message), want: '-', pass: false }) }
      }
      return rows
    }, { id, times: spec.times })
    for (const r of rows) {
      const tol = r.tol ?? 1
      const pass = r.pass != null ? r.pass : typeof r.want === 'number' ? Math.abs(r.got - r.want) <= tol : String(r.got) === String(r.want)
      all.push({ page: name, t: r.t, still: 'check', name: r.name, got: typeof r.got === 'number' ? r.got.toFixed(2) : String(r.got), want: typeof r.want === 'number' ? r.want.toFixed(2) : String(r.want), d: typeof r.want === 'number' ? Math.abs(r.got - r.want) : 0, tol, pass })
    }
  }
  await page.close()
  // seek order: a frame direct, and after earlier frames, each on a fresh page
  if (SEEK && spec.seek.length) {
    const dir = join(process.env.SEEK_OUT || '/dev/shm/l7kit-seek', name)
    mkdirSync(dir, { recursive: true })
    for (const c of spec.seek) {
      const target = c[0]
      let p = await open(name)
      await seekTo(p, id, target)
      await p.screenshot({ path: join(dir, `t${target.toFixed(2)}-direct.png`), type: 'png' })
      await p.close()
      p = await open(name)
      for (const t of c.slice(1)) await seekTo(p, id, t)
      await seekTo(p, id, target)
      await p.screenshot({ path: join(dir, `t${target.toFixed(2)}-after.png`), type: 'png' })
      await p.close()
      console.log(`seek ${name}: ${target.toFixed(2)} direct, and after ${c.slice(1).join(', ')}`)
    }
  }
}
await browser.close()
server.close()

const dirP = join(ROOT, 'lab/kit-probe')
let kept = [], keptPages = {}
if (existsSync(join(dirP, 'results.json'))) {
  try { const old = JSON.parse(readFileSync(join(dirP, 'results.json'), 'utf8')); kept = old.rows.filter((r) => !names.includes(r.page)); keptPages = old.pages || {} } catch (e) { kept = [] }
}
const rowsAll = [...kept, ...all]
writeFileSync(join(dirP, 'results.json'), JSON.stringify({ rows: rowsAll, pages: { ...keptPages, ...pages }, errors }, null, 1))
const real = rowsAll.filter((r) => !r.info), fails = rowsAll.filter((r) => !r.pass)
const worst = real.filter((r) => r.still !== 'check').reduce((m, r) => Math.max(m, r.d || 0), 0)
let md = `# Kit probe: every module at the board's pixels\n\nWritten by \`lab/kit-src/probe.mjs\` (Chromium with the film's fonts). `
md += `Each row is a lab page seeked to a time and one box read from the DOM in screen px, after every layer's transform, against \`tools/board-geom.py\`'s box of the same name in that still (\`lab/kit-probe/board.json\`), within the tolerance (1 px unless given); `
md += `"check" rows are a page's own numbers against HANDOFFS.\n\n`
md += `**${real.length - fails.filter((r) => !r.info).length} of ${real.length} pass${fails.length ? ` (${fails.length} rows fail)` : ''}; the largest distance from a board box is ${worst.toFixed(2)} px.**${fails.length ? ' Failures first.' : ''}\n\n`
md += `| Page | t | Still | Box | Kind | Measured (x0, y0, x1, y1) | Board | Off by | Tol | Pass |\n| - | - | - | - | - | - | - | - | - | - |\n`
const line = (r) => `| ${r.page} | ${typeof r.t === 'number' ? r.t.toFixed(2) : r.t} | ${String(r.still).split(',')[0]} | ${String(r.name).replace(/\|/g, '/')}${r.size ? ' · ' + r.size : ''} | ${r.kind || ''} | ${r.got} | ${r.want} | ${r.info ? '' : (r.d || 0).toFixed(2)} | ${r.info ? '' : r.tol} | ${r.info ? (r.pass ? '-' : '**see**') : r.pass ? 'yes' : '**no**'} |\n`
for (const r of [...fails, ...rowsAll.filter((r) => r.pass)]) md += line(r)
if (errors.length) md += `\n## Console\n\n${errors.map((e) => '- ' + e.replace(/\|/g, '/')).join('\n')}\n`
writeFileSync(join(dirP, 'RESULTS.md'), md)
const mine = all.filter((r) => !r.info)
console.log(`probe ${names.join(' ')}: ${mine.filter((r) => r.pass).length}/${mine.length} pass; largest ${mine.filter((r) => r.still !== 'check').reduce((m, r) => Math.max(m, r.d || 0), 0).toFixed(2)} px; ${errors.length} console messages`)
for (const r of all.filter((r) => !r.pass)) console.log('  FAIL', r.page, r.t, String(r.still).split(',')[0], '|', r.name, '| got', r.got, '| want', r.want, '|', (r.d || 0).toFixed(2))
for (const r of all.filter((r) => r.info)) console.log('  ', r.page, r.t, String(r.still).split(',')[0], r.name)
for (const e of errors.slice(0, 12)) console.log('  console', e)
process.exit(all.some((r) => !r.pass) || errors.length ? 1 : 0)
