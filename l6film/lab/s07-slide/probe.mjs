// S7's copy of group B's measuring pass (lab/s05-shape/probe.mjs; LEAD-ANSWERS 145: its 7h row reads the letters'
// wave from TURN2, and two rows check 145's 184.0) (s05-shape, s06-far, s07-slide): each scene loaded in Chromium with the film's fonts and
// the kit (as tools/clearance.mjs loads it), seeked to the times its rows name, and its handoff frames, framings,
// places and moves compared with HANDOFFS (within 2 px unless a check says otherwise). The scenes hand their objects
// and anchors to it in window.__sceneProbe[<scene-id>].
//
//   $S/bin/heavy node lab/s05-shape/probe.mjs [scene-id ...]      (default: all three)
//
// Writes lab/<scene-id>/PROBE.md and probe.json, and lab/s05-shape/CUTS.md (the carried objects on both sides of the
// two cuts inside the group). One Chromium, one page at a time.
import { createServer } from 'node:http'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'

const HERE = dirname(fileURLToPath(import.meta.url))
const ROOT = join(HERE, '../..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')
const ALL = ['s05-shape', 's06-far', 's07-slide']
const names = process.argv.slice(2).length ? process.argv.slice(2) : ALL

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

const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' })
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
const errors = []
let cur = ''
page.on('pageerror', (e) => errors.push(`${cur}: ${e.message}`))
page.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errors.push(`${cur}: [error] ${m.text()}`) })

// ------------------------------------------------------------------ in the page
const pageFn = (id) => {
  const tl = window.__timelines[id], S = window.__sceneProbe[id], A = S.at, T = L.TUNE, SP = L.SPECIMEN
  const out = [], carried = {}
  const seek = (t) => tl.seek(Math.max(0, Math.min(A.D, t)), false)
  const R = (el) => el.getBoundingClientRect()
  const cen = (el) => { const r = R(el); return [r.x + r.width / 2, r.y + r.height / 2, r.width / 2] }
  const tb = (el) => { const r = R(el), p = el.getStartPositionOfChar(0), m = el.getScreenCTM(); return { x0: r.x, x1: r.right, base: m.b * p.x + m.d * p.y + m.f, cx: r.x + r.width / 2 } }
  const alpha = (el) => { let a = 1; for (let e = el; e && e.nodeType === 1; e = e.parentNode) { const cs = getComputedStyle(e); a *= Number(cs.opacity) } return a }
  const f1 = (v) => (Math.abs(v) < 10 && Math.abs(v - Math.round(v)) > 1e-9 ? (Math.round(v * 100) / 100).toFixed(2) : (Math.round(v * 10) / 10).toFixed(1))
  // a fill as '#rrggbb', whether the kit wrote it as hex or as rgb(r,g,b)
  const hex = (c) => { const m = String(c).match(/rgb\((\d+),\s*(\d+),\s*(\d+)\)/); return (m ? '#' + [1, 2, 3].map((i) => Number(m[i]).toString(16).padStart(2, '0')).join('') : String(c)).toLowerCase() }
  const chk = (name, got, want, tol = 2) => {
    const g = [].concat(got), w = [].concat(want)
    const pass = g.length === w.length && g.every((v, i) => (typeof w[i] === 'number' ? Math.abs(v - w[i]) <= tol : String(v) === String(w[i])))
    out.push({ name, got: g.map((v) => (typeof v === 'number' ? f1(v) : v)).join(', '), want: w.map((v) => (typeof v === 'number' ? f1(v) : v)).join(', '), tol, pass })
  }
  const yes = (name, pass, got, want) => out.push({ name, got: String(got), want: String(want), tol: '', pass: !!pass })
  const beads = (ch, lid) => ch.lines[lid].beads.map((b) => cen(b.b.core))
  const rowsBox = (ch) => {
    let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, n = 0
    for (const g of ch.units.querySelectorAll('.rows > g')) {
      if (Number(g.getAttribute('opacity')) < 0.999) continue
      const r = R(g.querySelector('rect')); x0 = Math.min(x0, r.x); x1 = Math.max(x1, r.right); y0 = Math.min(y0, r.y); y1 = Math.max(y1, r.bottom); n++
    }
    return [x0, x1, y0, y1, n]
  }
  const beadList = (name, ch, lid, want, r) => {
    const b = beads(ch, lid)
    chk(`${name}: the seven beads' centres`, b.flatMap((p) => [p[0], p[1]]), want.flat())
    chk(`${name}: bead radius`, b[0][2], r, 0.5)
  }
  const strip = (name, st, base, xs, n = xs.length) => {
    const bs = st.items.slice(0, n).map((it) => tb(it.A))
    chk(`${name}: centred x`, bs.map((b) => b.cx), xs)
    chk(`${name}: baseline ${base}`, bs.map((b) => b.base), bs.map(() => base), 1)
  }
  const P1 = [[360, 708], [552, 708], [744, 456], [936, 456], [1128, 384], [1320, 384], [1512, 456]]
  const BAND1 = [[290, 353.75], [410, 353.75], [530, 196.25], [650, 196.25], [770, 151.25], [890, 151.25], [1010, 196.25]]
  const BAND2 = [[290, 595.25], [410, 595.25], [530, 617.75], [650, 617.75], [770, 662.75], [890, 662.75], [1010, 707.75]]
  const P7C = [[360, 550], [520, 550], [680, 340], [840, 340], [1000, 280], [1160, 280], [1320, 340]]
  const GAPX = [350, 470, 590, 710, 830, 950, 1070]

  // chapter 1's whole frame (S5's last, S6's first): the board's still 5h
  const chapter1 = (name, ch) => {
    beadList(`${name}: the chart at P1`, ch, 'C', P1, 24)
    chk(`${name}: rows x 264 to 1656, y 150 to 726, sixteen`, rowsBox(ch), [264, 1656, 150, 726, 16], 1)
    const mb = S.marks.items.map((it) => ({ b: tb(it.word), g: R(it.glyph) }))
    chk(`${name}: the six marks, glyph and word centred on x 456 ... 1416`, mb.map((m) => (Math.min(m.g.x + 1.5, m.b.x0) + m.b.x1) / 2), [456, 648, 840, 1032, 1224, 1416], 2.5)
    chk(`${name}: the marks' baseline 772`, mb.map((m) => m.b.base), mb.map(() => 772), 1)
    const c = tb(S.contour.el), h = tb(S.higher.el), se = tb(S.semi.el), hf = tb(S.howFar.el)
    chk(`${name}: "contour: which way" x 360 to 819, baseline 262`, [c.x0, c.x1, c.base], [360, 819.4, 262])
    chk(`${name}: "higher" x 319 to 407, baseline 186`, [h.x0, h.x1, h.base], [319, 406.8, 186])
    chk(`${name}: "one row = one semitone" x 360 to 719, baseline 360`, [se.x0, se.x1, se.base], [360, 719, 360])
    chk(`${name}: "how far?" x 359 to 523, baseline 580, 41 px (LEAD-ANSWERS 116)`, [hf.x0, hf.x1, hf.base, parseFloat(getComputedStyle(S.howFar.el).fontSize)], [359, 523.2, 580, 41])
    const l = R(S.gm.line), hr = R(S.gm.hair[0]), ar = R(S.arrow.g), br = R(S.bracket.g)
    chk(`${name}: the leap's measure x 552, y 684 to 456; its hairline to x 720`, [l.x + l.width / 2, l.bottom, l.y, hr.right], [552, 684, 456, 720])
    chk(`${name}: the "higher" arrow x 300, y 700 to 172`, [ar.x + ar.width / 2, ar.bottom, ar.y], [300, 701, 171])
    chk(`${name}: the one-row bracket x 344, y 330 to 366`, [br.right - 1, br.y + 1, br.bottom - 1], [344, 330, 366])
    return { beads: beads(ch, 'C'), marks: mb.map((m) => [m.b.x0, m.b.base]), contour: [c.x0, c.x1, c.base], higher: [h.x0, h.base], semi: [se.x0, se.base], howFar: [hf.x0, hf.base], measure: [l.x, l.y, l.bottom], rows: rowsBox(ch) }
  }
  // chapter 2's whole frame (S6's last, S7's first): the board's still 6i 164.0
  const chapter2 = (name, b1, lid1, g1) => {
    beadList(`${name}: band 1`, b1, lid1, BAND1, 15)
    beadList(`${name}: band 2`, S.b2, 'l2', BAND2, 15)
    const r2 = rowsBox(S.b2)
    chk(`${name}: band 2's rows x 230 to 1100, y 494 to 719, ten`, r2, [230, 1100, 494, 719, 10], 1)
    strip(`${name}: the first line's syllables`, S.syl1, 414, BAND1.map((p) => p[0]))
    strip(`${name}: the second line's syllables`, S.syl2, 768, BAND2.map((p) => p[0]))
    strip(`${name}: strip 1's seven numbers (the 13th gap's at x 1070)`, g1, 466, GAPX)
    strip(`${name}: strip 2's six numbers`, S.g2, 820, GAPX.slice(0, 6))
    chk(`${name}: the thirteen numbers' texts`, [...g1.items, ...S.g2.items].map((it) => it.A.textContent).join(' '), '0 +7 0 +2 0 −2 −2 0 −1 0 −2 0 −2')
    chk(`${name}: chip "step" x 426 to 513, centred y 542; chip "leap" x 500 to 587, centred y 300`, [S.step.x0, S.step.x1, S.step.y, S.leap.x0, S.leap.x1, S.leap.y], [426, 513, 542, 500, 587, 300])
    const sm = tb(S.same.el), ty = tb(S.tally.el)
    chk(`${name}: "same" centred x 350, baseline 326`, [sm.cx, sm.base], [350, 326])
    chk(`${name}: the tally x 1180 to 1587, baseline 678`, [ty.x0, ty.x1, ty.base], [1180, 1587, 678])
    const c0 = cen(S.sp.beads[0].b.core), c1 = cen(S.sp.beads[1].b.core), m = R(S.sp.per.leap.meas.line)
    chk(`${name}: the specimen's leap, C (1440, 606) and G (1570, 270), r 24`, [c0[0], c0[1], c1[0], c1[1], c0[2]], [1440, 606, 1570, 270, 24])
    chk(`${name}: its measure x 1352, y 606 to 270`, [m.x + m.width / 2, m.bottom, m.y], [1352, 606, 270])
    const ld = S.sp.per.leap.ladder.items.map((it) => tb(it.letter)), half = (L.METRICS.outfit600.cap * 48) / 2
    chk(`${name}: the ladder C D E F G centred x 1222, each at its row`, ld.flatMap((b) => [b.cx, b.base]), [606, 510, 414, 366, 270].flatMap((y) => [1222, y + half]))
    const fills = S.sp.per.leap.ladder.items.map((it) => it.letter.getAttribute('fill'))
    yes(`${name}: the ladder's D, E, F at ink-2, C and G at ink`, fills[0] === fills[4] && fills[1] === fills[2] && fills[2] === fills[3] && fills[0] !== fills[1], fills.join(' '), 'ends one colour, the three between another')
    chk(`${name}: the 13th gap's link from (1010, 196.25) toward (1130, 241.25)`, [...S.link.a, ...S.link.b], [1010, 196.25, 1130, 241.25], 0.5)
    const sr = [...S.sp.g.querySelectorAll('g')[0].querySelectorAll('rect')].map(R)
    chk(`${name}: the specimen's rows x 1180 to 1680, y 150 to 630`, [Math.min(...sr.map((r) => r.x)), Math.max(...sr.map((r) => r.right)), Math.min(...sr.map((r) => r.y)), Math.max(...sr.map((r) => r.bottom))], [1180, 1680, 150, 630], 1)
    return { band1: beads(b1, lid1), band2: beads(S.b2, 'l2'), syl1: S.syl1.items.map((it) => { const b = tb(it.A); return [b.cx, b.base] }), nums1: g1.items.map((it) => { const b = tb(it.A); return [b.cx, b.base] }), nums2: S.g2.items.map((it) => { const b = tb(it.A); return [b.cx, b.base] }),
      step: [S.step.x0, S.step.x1], leap: [S.leap.x0, S.leap.x1], same: [sm.cx, sm.base], tally: [ty.x0, ty.base], specimen: [c0, c1], ladder: ld.map((b) => [b.cx, b.base]) }
  }

  if (id === 's05-shape') {
    seek(0)
    chk('first frame (S4 to S5): the chart\'s rows at P0, x 340 to 1500, y 145 to 625, sixteen', rowsBox(S.ch), [340, 1500, 145, 625, 16], 1)
    const H = L.STAIRS.H
    const blocks = S.st.stairs.map((s) => R(s.block))
    chk('first frame: the eight stairs\' treads y 535 - 30 h', blocks.map((b) => b.y), H.map((h) => 535 - 30 * h), 1)
    chk('first frame: the stairs\' columns x 500 + 120 n, 112 wide, down to y 611', blocks.flatMap((b, n) => [b.x, b.right, b.bottom]), H.flatMap((h, n) => [500 + 120 * n - 56, 500 + 120 * n + 56, 611]), 1)
    const nm = S.st.stairs.map((s) => tb(s.name))
    chk('first frame: the names centred in their stairs, baseline 598', nm.flatMap((b, n) => [b.cx, b.base]), H.flatMap((h, n) => [500 + 120 * n, 598]))
    const e = tb(S.st.E.el), fs = tb(S.st.Fs.el), d = tb(S.st.D.el), hs = R(S.st.house)
    chk('first frame: "E" over stair 2 (620, 459), "F♯" over stair 3 (740, 399), "D" right-aligned x 448, baseline 521', [e.cx, e.base, fs.cx, fs.base, d.x1, d.base], [620, 459, 740, 399, 448, 521])
    chk('first frame: the house x 472 to 528, y 469 to 521', [hs.x + 1.5, hs.right - 1.5, hs.y + 1.5, hs.bottom - 1.5], [472, 528, 469, 521], 2.5)
    chk('first frame: three stairs lit, the house lit, every name and letter up', [...S.st.stairs.map((s) => +s.lit.getAttribute('opacity')), +S.st.house.getAttribute('fill-opacity'), ...S.st.stairs.map((s) => +s.name.getAttribute('opacity')), alpha(S.st.E.el), alpha(S.st.Fs.el), alpha(S.st.D.el)], [1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 0.001)
    const k = tb(S.wordsKick.el)
    chk('first frame: "FOUR WORDS YOU\'LL MEET" centred x 920, baseline 676', [k.cx - 0.09 * 30, k.base], [920, 676], 3)
    chk('first frame: the four chips x 566 to 747, 771 to 885, 909 to 1023, 1047 to 1274, centred y 726', S.chips.chips.flatMap((c) => [c.x0, c.x1, c.y]), [566, 747, 726, 771, 885, 726, 909, 1023, 726, 1047, 1274, 726])
    // 5a: the dim and the hide run 0.2 s, linear
    const hid = [0.05, 0.1, 0.15].map((dt) => { seek(A.ACT + dt); return [+S.st.stairs[0].name.getAttribute('opacity'), alpha(S.chips.chips[0].g), +S.st.g.querySelector('g').getAttribute('opacity')] })
    chk('5a: names, chips and blocks a quarter, half and three quarters through the 0.2 s (alpha; the blocks to 25 %)', hid.flat(), [0.75, 0.75, 0.8125, 0.5, 0.5, 0.625, 0.25, 0.25, 0.4375], 0.01)
    seek(A.ACT + 0.2)
    {
      const blocks = +S.st.g.querySelector('g').getAttribute('opacity'), st0 = S.st.stairs[4], rows = +S.ch.units.querySelector('.rows > g:nth-child(8)').getAttribute('opacity')
      chk('5a: under the card the stairs\' strokes (stair 5\'s rim and tread) at 10 % of their own alpha, the blocks at 25 %, the rows at 25 % (LEAD-ANSWERS 114)', [blocks * +st0.rim.getAttribute('opacity'), blocks * +st0.tread.getAttribute('opacity'), blocks, rows], [0.1, 0.1, 0.25, 0.25], 0.001)
      // LEAD-ANSWERS 121: the three lit blocks' fills (the block and its light) at their rims' 10 %; the others' at 25 %
      chk('5a: under the card the three lit blocks\' fills (block, light) at 10 %, the unlit blocks at 25 % (LEAD-ANSWERS 121)', [...S.st.stairs.slice(0, 3).flatMap((s) => [blocks * +(s.block.getAttribute('opacity') ?? 1), blocks * +s.lit.getAttribute('opacity')]), blocks * +(S.st.stairs[3].block.getAttribute('opacity') ?? 1)], [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.25], 0.001)
    }
    // through the card (every 0.05 s from the dim's end until the card has gone) the lit blocks stand at 10 %; the treads
    // that cross the title (stairs 2, 3 and 4) at 0 until the card's out, and back at 10 % as it has gone
    {
      let mx = 0, tr = 0
      const bl = () => +S.st.g.querySelector('g').getAttribute('opacity')
      for (let t = A.ACT + 0.2; t <= A.CARD_OUT + A.CARD_GO_D; t += 0.05) { seek(t); for (const s of S.st.stairs.slice(0, 3)) mx = Math.max(mx, bl() * +s.lit.getAttribute('opacity')) }
      for (let t = A.ACT + 0.2; t <= A.CARD_OUT; t += 0.05) { seek(t); for (const n of A.CROSSING) tr = Math.max(tr, bl() * +S.st.stairs[n].tread.getAttribute('opacity')) }
      seek(A.CARD_OUT + A.CARD_GO_D)
      const back = A.CROSSING.map((n) => bl() * +S.st.stairs[n].tread.getAttribute('opacity'))
      chk('5a: the lit blocks\' light, the most through the card (dim\'s end to the card gone, every 0.05 s)', mx, 0.1, 0.001)
      chk('5a: the treads of stairs 2, 3 and 4 (they cross the title), the most while the card stands; each as the card has gone (LEAD-ANSWERS 121)', [tr, ...back], [0, 0.1, 0.1, 0.1], 0.001)
    }
    // 5b, 5c: the line back on C at P0, then the object move
    seek(A.GROW - 0.02)
    beadList('5b: the line back on C at P0', S.ch, 'C', [[420, 610], [580, 610], [740, 400], [900, 400], [1060, 340], [1220, 340], [1380, 400]], 20)
    seek(A.GROW + A.GROW_D)
    beadList('5c: landed at P1 (GROW + 1.2 s)', S.ch, 'C', P1, 24)
    // 5e: each mark lands as its move's second note sounds; 5f: each lights on its word
    const first = S.marks.items.map((it) => { for (let t = A.SHAPE; t < A.SHAPE + 5; t += 1 / 120) { seek(t); if (alpha(it.g) > 0.001) return t - A.SHAPE } return -1 })
    chk('5e: the six marks first show 0.5, 1.0 ... 3.0 s into the tune', first, [0.5, 1, 1.5, 2, 2.5, 3], 0.02)
    // LEAD-ANSWERS 141 item 2: the slow push (3 % about world (960, 460)) and its return, at the turn's layer rates
    {
      const lay = (c) => new DOMMatrix(getComputedStyle(document.querySelector('#s05-shape-scene .layer.' + c)).transform)
      for (const [nm, t0, d, F] of [['the slow push', A.PUSH, A.PUSH_END - A.PUSH, A.F_SHAPE], ['its return', A.BACK, A.BACK_END - A.BACK, L.frameOf('F0')]]) {
        seek(t0 + d - 1 / 60)
        const k = (kk) => 1 + (F.s - 1) * kk, st = S.cam.state(t0 + d - 1 / 60)
        chk(`5 camera, ${nm}: a frame before it lands (s), and the far glows', staves', mid's, bokeh's and floor's scale there`, [st.s, lay('back').a, lay('far').a, lay('mid').a, lay('under').a, lay('floor-layer').a], [F.s, ...[0.15, 0.5, 1, 1.6, 1.5].map((kk) => 1 + (st.s - 1) * kk)], 0.0005)
        let lo = Infinity, hi = 0
        for (let t = t0 + 0.4; t < t0 + d - 0.4; t += 1 / 60) {
          const a = S.cam.state(t), b = S.cam.state(t + 1 / 60)
          const v = Math.max(...[[0, 0], [1920, 0], [0, 1080], [1920, 1080]].map(([X, Y]) => { const wx = (X - a.ox) / a.s, wy = (Y - a.oy) / a.s; return Math.hypot(b.s * wx + b.ox - X, b.s * wy + b.oy - Y) * 60 }))
          lo = Math.min(lo, v); hi = Math.max(hi, v)
        }
        yes(`5 camera, ${nm}: the frame's corners' speed at its steady part (least, largest, px/s; LEAD-ANSWERS 141 asks 2 to 3 % over 83 to 99, which 115's 8 px/s cannot meet: reported)`, true, `${lo.toFixed(1)}, ${hi.toFixed(1)}`, 'reported')
      }
      seek(A.BACK + (A.BACK_END - A.BACK))
      const st0 = S.cam.state(A.BACK_END)
      chk('5 camera: at F0 again as the trace starts, to the cut', [st0.s, st0.ox, st0.oy], [1, 0, 0], 1e-6)
    }
    seek(A.NAMED[0] - 0.05)
    const c0 = hex(S.marks.items[0].word.getAttribute('fill'))
    seek(A.NAMED[5] + 0.35)
    yes('5f: a mark stands at ink-2 until it is named, then at ink', c0 === L.C.ink2 && S.marks.items.every((it) => hex(it.word.getAttribute('fill')) === L.C.ink), c0 + ' then ' + hex(S.marks.items[0].word.getAttribute('fill')), L.C.ink2 + ' then ' + L.C.ink)
    // a bead is lit only while its note sounds
    let litOut = 0
    for (let t = 0; t < A.D; t += 1 / 30) { if (t > A.SHAPE - 0.01 && t < A.SHAPE + 4.35) continue; seek(t); litOut = Math.max(litOut, ...S.ch.lines.C.beads.map((b) => +b.halo.getAttribute('opacity'))) }
    chk('no bead lit outside the tune (shape, 4.0 s, and its last note\'s 0.3 s fall)', litOut, 0, 0.001)
    seek(A.D)
    carried.last = chapter1('last frame (S5 to S6)', S.ch)
    chk('last frame: every mark at ink, the leap\'s measure with no number and no row lit', [...S.marks.items.map((it) => (hex(it.word.getAttribute('fill')) === L.C.ink ? 1 : 0)), ...S.gm.rows.map((r) => +r.getAttribute('opacity'))], [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0], 0.001)
  }

  if (id === 's06-far') {
    const cm = (t) => { const m = S.cam.matrix(t, 'mid'); return [m.a, m.e, m.f] }
    seek(0)
    carried.first = chapter1('first frame (S5 to S6)', S.b1)
    seek(A.SHRINK + A.SHRINK_D)
    beadList('6b: the chart landed as band 1', S.b1, 'C', BAND1, 15)
    chk('6b: band 1\'s rows x 230 to 1100, y 140 to 365, ten', rowsBox(S.b1), [230, 1100, 140, 365, 10], 1)
    const mb = R(document.getElementById(id + '-m-blue-box')), ob = R(document.getElementById(id + '-m-orange-box'))
    seek(A.O6 + 0.7)
    const mb2 = R(document.getElementById(id + '-m-blue-box')), ob2 = R(document.getElementById(id + '-m-orange-box'))
    chk('6b: the hosts at Small 0.7 s after o6 (boxes 240 wide; feet x 100 and 1820; soles y 840)', [mb2.width, mb2.x + mb2.width / 2, mb2.y + 0.836 * mb2.height, ob2.width, ob2.x + ob2.width / 2, ob2.y + 0.836 * ob2.height], [240, 100, 840, 240, 1820, 840], 0.5)
    // 6c: the leap in the specimen, its measure, one row lit
    seek(A.GROW1 + A.GROW_D)
    const c0 = cen(S.sp.beads[0].b.core), c1 = cen(S.sp.beads[1].b.core)
    chk('6c: the leap grown into the specimen: C (1440, 606), G (1570, 270), r 24', [c0[0], c0[1], c1[0], c1[1], c0[2]], [1440, 606, 1570, 270, 24])
    seek(A.INTERVAL + 0.3)
    {
      seek(A.ACT + 0.2)
      const rows = +S.b1.units.querySelector('.rows > g:nth-child(8)').getAttribute('opacity')
      chk('6a: under the card the line and its beads at 10 %, the rows at 25 % (LEAD-ANSWERS 114)', [alpha(S.b1.lines.C.g), rows], [0.1, 0.25], 0.001)
      seek(A.INTERVAL + 0.3)
    }
    const d = tb(S.def.el)
    chk('6c: chip "interval" x 1180 to 1312, centred y 112; its definition x 1328 to 1755, baseline 120', [S.chip.x0, S.chip.x1, S.chip.y, d.x0, d.x1, d.base], [1180, 1312, 112, 1328, 1755, 120])
    seek(A.ONE_ROW + 0.3)
    chk('6c: one row lit on "one" (the first above C), no other', S.sp.per.leap.meas.rows.map((r) => +r.getAttribute('opacity')), [1, 0, 0, 0, 0, 0, 0], 0.01)
    // 6d: the question; 6e: the push
    seek(A.ASK + 0.3)
    const qls = () => [...S.qG.querySelectorAll('text')].map(tb)
    const qb = qls()
    chk('6d: the question (LEAD-ANSWERS 111): two lines, serif 72, centred x 1430 by advance (the italic boxes within 2 px), baselines 340 and 422', [qb[0].cx, qb[0].base, qb[1].cx, qb[1].base, parseFloat(getComputedStyle(S.qG.querySelector('text')).fontSize)], [1430, 340, 1430, 422, 72], 2)
    yes('6d: the question lies inside the specimen\'s rows (x 1180 to 1680, y 150 to 630)', qb.every((b) => b.x0 > 1180 && b.x1 < 1680), qb.map((b) => `${b.x0.toFixed(0)} to ${b.x1.toFixed(0)}`).join(', '), 'inside')
    chk('6e: F0 until the tune starts', cm(A.LC), [1, 0, 0], 0.001)
    chk('6e: landed on F-two (1.12, -79.8, -51.54: 1.12 about world (665, 429.5), LEAD-ANSWERS 115) as lines-c ends', cm(A.LC_END), [1.12, -79.8, -51.54], 0.01)
    seek(A.LC_END + 0.4)
    const rc = R(S.ring.g), qf = qls(), bb = beads(S.b1, 'C')
    chk('6e: at F-two band 1\'s first bead at (245.0, 344.7) and its last at (1051.4, 168.3); world (665, 429.5) where it was', [bb[0][0], bb[0][1], bb[6][0], bb[6][1], ...S.cam.map(665, 429.5, A.LC_END + 0.4)], [245.0, 344.66, 1051.4, 168.26, 665, 429.5], 0.5)
    chk('6e: the question and its ring are frame-fixed: centred x 1430, baselines 340 and 422; the ring at (1430, 479), r 24 (the kit pass)', [qf[0].cx, qf[0].base, qf[1].base, rc.x + rc.width / 2, rc.y + rc.height / 2], [1430, 340, 422, 1430, 479], 2)
    // the push's corners (LEAD-ANSWERS 115): the speed of the world under each of the frame's four corners, px a second
    const sp = [[0, 0], [1920, 0], [0, 1080], [1920, 1080]].map(([x, y]) => { let lo = 1e9, hi = 0, sum = 0, n = 0, slow = [], under = null, last = null; for (let t = A.LC; t + 1 / 60 <= A.LC_END + 1e-6; t += 1 / 60) { const w = S.cam.inv(x, y, A.LC), a = S.cam.map(w[0], w[1], t), b = S.cam.map(w[0], w[1], t + 1 / 60), v = Math.hypot(b[0] - a[0], b[1] - a[1]) * 60; lo = Math.min(lo, v); hi = Math.max(hi, v); sum += v / 60; n++; if (v < 8) slow.push(t); else { if (under == null) under = t; last = t } } return { lo, hi, sum, avg: sum / (A.LC_END - A.LC), mid: S.cam.map(...S.cam.inv(x, y, A.LC), (A.LC + A.LC_END) / 2), under: [under - A.LC, A.LC_END - (last + 1 / 60), slow.length / 60] } })
    yes('6e: the push\'s four corners (world under the frame\'s corners): travel px, average px/s, least px/s; time under 8 px/s', sp.every((c) => c.avg > 8), sp.map((c) => `${c.sum.toFixed(0)} px, ${c.avg.toFixed(1)}/s, top ${c.hi.toFixed(1)}/s; under 8 px/s only in the push's first ${c.under[0].toFixed(2)} s and last ${c.under[1].toFixed(2)} s`).join('; '), 'average over 8 px/s')
    let least = 1e9
    for (let t = A.LC; t + 0.5 <= A.LC_END + 1e-6; t += 0.1) { const a = S.cam.map(0, 0, t), b = S.cam.map(0, 0, t + 0.5); least = Math.min(least, Math.hypot(a[0] - b[0], a[1] - b[1])) }
    yes('6e: the push never stands still: the least the frame\'s corner moves in any 0.5 s (px)', least >= 1, least.toFixed(2), '>= 1')
    let lit = 0, rowLit = 0, numA = 0
    for (let t = A.LC - 0.5; t < A.PULL; t += 1 / 30) { seek(t); rowLit = Math.max(rowLit, ...Object.values(S.sp.per).flatMap((o) => o.meas.rows.map((r) => alpha(r)))); numA = Math.max(numA, ...[...S.g1.items, ...S.g2.items].map((it) => alpha(it.g)), ...Object.values(S.sp.per).map((o) => alpha(o.number.el))) }
    chk('6e: no number and no lit row of the specimen during lines-c or q-jumps', [rowLit, numA], [0, 0], 0.001)
    const lay = (t) => ['far', 'mid', 'near'].map((k) => S.cam.matrix(t, k).a)
    const mp = lay((A.LC + A.LC_END) / 2), pl = lay(A.PULL + A.PULL_D / 2)
    yes('6e: the layers part through the slow push (scale mid-push: far still, mid, near 2.5 times the chart)', Math.abs(mp[0] - 1) < 1e-6 && mp[1] > 1.02 && mp[2] > mp[1] + 0.03, mp.map((v) => v.toFixed(4)).join(', '), 'far 1, mid about 1.03, near about 1.075')
    yes('6f: and through the pull back (scale mid-pull: far still, mid under near)', Math.abs(pl[0] - 1) < 1e-6 && pl[1] > 1.02 && pl[2] > pl[1] + 0.03, pl.map((v) => v.toFixed(4)).join(', '), 'far 1 < mid < near')
    chk('6f: back on F0 1.2 s after b12 starts', cm(A.PULL + A.PULL_D), [1, 0, 0], 0.001)
    chk('6f: every layer back at rest with it (far, mid, near)', lay(A.PULL + A.PULL_D), [1, 1, 1], 0.0005)
    seek(A.ONE + 0.15)
    const pb = S.b1.lines.C.beads.map((b) => b.g.getAttribute('transform'))
    yes('6f: on "One." the leap\'s two beads scale 1.2, the other five do not', /scale\(1\.2/.test(pb[1]) && /scale\(1\.2/.test(pb[2]) && [0, 3, 4, 5, 6].every((i) => !/scale/.test(pb[i])), pb[1].replace(/^.*scale/, 'scale') + ' / ' + (pb[0].includes('scale') ? 'scaled' : 'none'), 'scale(1.2000) / none')
    seek(A.ONE + 0.4)
    yes('6f: the question has switched to "One big jump" in place (the old one gone)', alpha(S.qG) < 0.001 && alpha(S.ansG) > 0.999, `${alpha(S.qG).toFixed(2)} / ${alpha(S.ansG).toFixed(2)}`, '0 / 1')
    const ab = [...S.ansG.querySelectorAll('text')].map(tb)
    chk('6f: the answer\'s two lines centred x 1430 on the question\'s baselines 340 and 422', [ab[0].cx, ab[0].base, ab[1].cx, ab[1].base], [1430, 340, 1430, 422], 2)
    seek(A.GROW2)
    yes('6f: the answer is gone before the pair\'s copies pass its place', alpha(S.ansG) < 0.001, alpha(S.ansG).toFixed(3), 0)
    // LEAD-ANSWERS 111: the empty specimen's rows at 100 % from the time they fade in
    let rowsMin = 1
    for (let t = A.PLACES + 0.6; t < A.D; t += 0.25) { seek(t); rowsMin = Math.min(rowsMin, +S.sp.g.firstChild.getAttribute('opacity')) }
    chk('the specimen\'s rows at 100 % from 6b to the cut (the least, every 0.25 s)', rowsMin, 1, 0.001)
    // the three numbers, large, and their moves to their gaps
    const PAIRS = [['leap', A.SEVEN, A.TRAVEL1, 460, 0, 1, 466, 0.6], ['tone', A.TWO_N, A.TRAVEL2, 244, 0, 5, 466, 0.6], ['semitone', A.ONE_N, A.TRAVEL3, 412, 1, 1, 820, A.TRAVEL3_D]]
    for (const [pn, land, tr, base, strip, gap, sbase, dur] of PAIRS) {
      seek(land + 0.25)
      const nb = tb(S.sp.per[pn].number.el)
      chk(`${pn}: its number right-aligned x 1330, baseline ${base}, 64 px`, [nb.x1, nb.base, parseFloat(getComputedStyle(S.sp.per[pn].number.el).fontSize)], [1330, base, 64], 1)
      seek(tr - 1 / 60)
      const before = tb(S.sp.per[pn].number.el)
      let worstA = 1, step = 0, prev = null, n = 0, both = 0
      const g = strip ? S.g2 : S.g1
      for (let k = 0; k <= Math.round(dur * 60); k++) {
        const t = tr + k / 60
        seek(t)
        const shown = alpha(S.sp.mover) > 0.5, landed = alpha(g.items[gap].g) > 0.5, big = alpha(S.sp.per[pn].number.el) > 0.01
        if ((shown ? 1 : 0) + (landed ? 1 : 0) + (big ? 1 : 0) > 1) both++
        if (!shown && !landed && !big) worstA = 0
        if (shown) { const m = tb(S.sp.mover); if (prev) step = Math.max(step, Math.hypot(m.x0 - prev.x0, m.base - prev.base)); prev = m; n++ }
      }
      seek(tr + 1e-4)
      const start = tb(S.sp.mover)
      seek(tr + dur)
      const end = tb(g.items[gap].A)
      yes(`${pn}: its number is seen the whole way (the mover, then the strip's number: never neither, never two)`, worstA === 1 && both === 0, `${n} frames in flight, ${both} doubled`, 'no frame without it, none doubled')
      chk(`${pn}: it leaves from its own place (left end, baseline) and lands centred on its gap, baseline ${sbase}`, [start.x0 - before.x0, start.base - before.base, end.cx, end.base], [0, 0, GAPX[gap], sbase], 1)
      yes(`${pn}: its largest step in 1/60 s on the kit's route (px; the route is L.SPECIMEN.travelRoute, ${dur} s, power2.inOut)`, true, step.toFixed(1), 'reported')
    }
    seek(A.TONE_W + 0.3)
    const tl1 = tb(S.sp.per.tone.label.el), tc = [cen(S.sp.beads[0].b.core), cen(S.sp.beads[1].b.core)]
    chk('6g: the tone, A (1440, 174) and G (1570, 270); "a tone" x 1610, baseline 235', [tc[0][0], tc[0][1], tc[1][0], tc[1][1], tl1.x0, tl1.base], [1440, 174, 1570, 270, 1610, 235])
    seek(A.SEMI_W + 0.3)
    const sl = tb(S.sp.per.semitone.label.el), sc = [cen(S.sp.beads[0].b.core), cen(S.sp.beads[1].b.core)]
    chk('6h: the semitone, F (1440, 366) and E (1570, 414); "a semitone" x 1610, baseline 403', [sc[0][0], sc[0][1], sc[1][0], sc[1][1], sl.x0, sl.base], [1440, 366, 1570, 414, 1610, 403])
    // the thirteen numbers' order
    const items = [...S.g1.items.map((it, i) => ['1.' + (i + 1), it]), ...S.g2.items.map((it, i) => ['2.' + (i + 1), it])]
    const firstAt = {}
    for (let t = A.TRAVEL1; t < A.STEP; t += 1 / 60) { seek(t); for (const [n, it] of items) if (firstAt[n] == null && alpha(it.g) > 0.001) firstAt[n] = t }
    const order = Object.entries(firstAt).sort((a, b) => a[1] - b[1]).map(([n]) => n).join(' ')
    yes('the thirteen numbers land in the board\'s order: +7, -2, the first line\'s other four, -1, then the last six', order === '1.2 1.6 1.1 1.3 1.4 1.5 2.2 1.7 2.1 2.3 2.4 2.5 2.6', order, '1.2 1.6 1.1 1.3 1.4 1.5 2.2 1.7 2.1 2.3 2.4 2.5 2.6')
    chk('... +7 at b13 + 0.6, -2 at b14 + 0.6, the four as b14 ends, -1 0.8 s into its move (LEAD-ANSWERS 116), the six 0.05 s behind it (s)', [firstAt['1.2'] - A.TRAVEL1, firstAt['1.6'] - A.TRAVEL2, firstAt['1.1'] - A.FOUR, firstAt['2.2'] - A.TRAVEL3, firstAt['1.7'] - A.TRAVEL3], [0.6, 0.6, 0, 0.8, 0.85], 0.02)
    yes('... all thirteen up before the rule is spoken (b15), and the six at least 0.4 s before the chip "step"', Math.max(...Object.values(firstAt)) + 0.2 < A.STEP && A.STEP - A.SIX >= 0.4, `${(A.STEP - A.SIX).toFixed(2)} s`, '>= 0.4 s')
    seek(A.NEXT + 0.3)
    const le = S.sp.per.semitone.ladder.items.map((it) => tb(it.letter)), half = (L.METRICS.outfit600.cap * 48) / 2
    chk('6i: the letters F and E centred x 1222 at their rows (366, 414)', le.flatMap((b) => [b.cx, b.base]), [1222, 366 + half, 1222, 414 + half])
    seek(A.D)
    carried.last = chapter2('last frame (S6 to S7)', S.b1, 'C', S.g1)
    const hb = R(document.getElementById(id + '-m-blue-box'))
    chk('last frame: Merc at Small (240, feet x 100)', [hb.width, hb.x + hb.width / 2], [240, 100], 0.5)
  }

  if (id === 's07-slide') {
    seek(0)
    carried.first = chapter2('first frame (S6 to S7)', S.ch, 'line', S.nums)
    seek(A.ACT + 0.2)
    const rowA7 = +S.ch.units.querySelector('.rows > g:nth-child(8)').getAttribute('opacity'), rowB7 = +S.b2.units.querySelector('.rows > g:nth-child(8)').getAttribute('opacity')
    yes('7a: every label hidden under the card; the strokes at 10 % (band 1\'s and band 2\'s lines, the link, the specimen\'s beads), the specimen\'s measure at 0 (LEAD-ANSWERS 121) and the rows at 25 % (band 1\'s, band 2\'s, the specimen\'s: LEAD-ANSWERS 114)', [S.syl1.g, S.syl2.g, S.g2.g, S.step.g, S.leap.g, S.same.el, S.tally.el, ...S.nums.items.map((it) => it.g)].every((el) => alpha(el) < 0.001) && [S.ch.lines.line.g, S.b2.lines.l2.g, S.link.path, S.sp.beads[0].g].every((el) => Math.abs(alpha(el) - 0.1) < 0.001) && alpha(S.sp.per.leap.meas.g) < 0.001 && Math.abs(rowA7 - 0.25) < 0.001 && Math.abs(rowB7 - 0.25) < 0.001 && Math.abs(+S.sp.g.firstChild.getAttribute('opacity') - 0.25) < 0.001, [S.ch.lines.line.g, S.b2.lines.l2.g, S.link.path, S.sp.beads[0].g, S.sp.per.leap.meas.g].map((el) => alpha(el).toFixed(2)).join(' ') + ` / rows ${rowA7.toFixed(2)} ${rowB7.toFixed(2)} ${(+S.sp.g.firstChild.getAttribute('opacity')).toFixed(2)}`, '0.10 x 4, 0.00 / rows 0.25 x 3, labels 0')
    {
      // LEAD-ANSWERS 121: the measure and its ticks at 0 while the card stands (every 0.05 s from the dim's end to the
      // card's out), back at the strokes' 10 % once the card has gone, until the specimen leaves on o7
      let mx = 0
      for (let t = A.ACT + 0.2; t <= A.CARD_OUT; t += 0.05) { seek(t); mx = Math.max(mx, alpha(S.sp.per.leap.meas.line), ...S.sp.per.leap.meas.ticks.map(alpha)) }
      seek(A.CARD_OUT + A.CARD_GO_D)
      const back = [alpha(S.sp.per.leap.meas.line), alpha(S.sp.beads[0].g)]
      seek(A.O7 + 0.3)
      chk('7a: the measure and its ticks, the most while the card stands; the measure and a bead as the card has gone; the measure as the specimen has left', [mx, ...back, alpha(S.sp.per.leap.meas.line)], [0, 0.1, 0.1, 0], 0.001)
    }
    seek(A.O7 + A.RISE_D)
    beadList('7b: the tall chart at P7, the line on C', S.ch, 'line', P7C, 20)
    chk('7b: seventeen rows, x 280 to 1440, y 145 to 655', rowsBox(S.ch), [280, 1440, 145, 655, 17], 1)
    strip('7b: the six numbers back under the chart as it lands', S.nums, 814, [440, 600, 760, 920, 1080, 1240], 6)
    chk('7b: the six numbers at full as the chart lands; the 13th gap\'s and chapter 2 gone', [...S.nums.items.map((it) => alpha(it.g)), alpha(S.b2.g), alpha(S.sp.g), alpha(S.link.path)], [1, 1, 1, 1, 1, 1, 0, 0, 0, 0], 0.001)
    seek(A.DOES + 0.25)
    strip('7b: the letters under their beads', S.letters, 713, P7C.map((p) => p[0]))
    seek(A.OR + 0.4)
    const up = R(S.whatUp.path), dn = R(S.whatDown.path), wq = tb(S.whatDown.qEl)
    chk('7b: her what-if, the arrows in bead 1\'s column, up y 526 to 440 and down y 574 to 620; "?" x 394, baseline 500', [up.x + up.width / 2, up.bottom, up.y, dn.x + dn.width / 2, dn.y, dn.bottom, wq.x0, wq.base], [360, 526, 440, 360, 574, 620, 394, 500])
    seek(A.PILL_L + 0.3)
    const wb = tb(S.whichQ.el)
    chk('7c: "Which changes?" x 1456 to 1720, baseline 646', [wb.x0, wb.x1, wb.base], [1456, 1720, 646])
    chk('7c: pill "The letters" x 1456 to 1648, centred y 696; "The numbers" x 1456 to 1680, centred y 797; 54 high', [S.pillL.x0, S.pillL.x1, S.pillL.y, S.pillN.x0, S.pillN.x1, S.pillN.y, S.pillL.h], [1456, 1648, 696, 1456, 1680, 797, 54])
    seek(A.QS + 0.7)
    const rc = R(S.ring.g)
    chk('7d: the ring timer at (1760, 633), r 24 (the kit pass)', [rc.x + rc.width / 2, rc.y + rc.height / 2], [1760, 633])
    // signature 2: every slide rigid, silent, landing where HANDOFFS puts it
    // LEAD-ANSWERS 141 item 3: the camera follows the two signature slides, so the line's places are read in world units
    // (the screen point less the mid layer's transform)
    const midM = () => new DOMMatrix(getComputedStyle(document.querySelector('#s07-slide-scene .layer.mid')).transform)
    const toWorld = (x, y) => { const m = midM(); return [(x - m.e) / m.a, (y - m.f) / m.a] }
    const centres = () => beads(S.ch, 'line').map((p) => [...toWorld(p[0], p[1]), ...p.slice(2)])
    const rowsA = () => +S.ch.units.querySelector('.rows > g:nth-child(8)').getAttribute('opacity')
    // the camera's three moves: each lands on its framing; the room's layers at the turn's rates there (far glows k 0.15,
    // staves 0.5, bokeh 1.6, floor 1.5 about its horizon); the corners' least and largest speed over the move (px/s)
    const lay = (c) => new DOMMatrix(getComputedStyle(document.querySelector('#s07-slide-scene .layer.' + c)).transform)
    for (const [nm, t0, d, F] of [['the pull with the slide up four', A.CAM_UP, A.CAM_UP_D, S.F_UP], ['the push with the slide down seven', A.CAM_DOWN, A.CAM_DOWN_D, S.F_DOWN], ['the slow return over line-a', A.CAM_BACK, A.CAM_BACK_D, L.frameOf('F0')]]) {
      seek(t0 + d - 1 / 60)
      seek(t0 + d)
      const st = S.cam.state(t0 + d), k = (kk) => 1 + (F.s - 1) * kk
      chk(`7 camera, ${nm}: lands on its framing (s, ox, oy); the far glows', staves', mid's, bokeh's and floor's scale`, [st.s, st.ox, st.oy, lay('back').a, lay('far').a, lay('mid').a, lay('under').a, lay('floor-layer').a], [F.s, F.ox, F.oy, k(0.15), k(0.5), F.s, k(1.6), k(1.5)], 0.002)
      let hi = 0
      for (let t = t0; t < t0 + d; t += 1 / 60) {
        const a = S.cam.state(t), b = S.cam.state(t + 1 / 60)
        hi = Math.max(hi, ...[[0, 0], [1920, 0], [0, 1080], [1920, 1080]].map(([X, Y]) => { const wx = (X - a.ox) / a.s, wy = (Y - a.oy) / a.s; return Math.hypot(b.s * wx + b.ox - X, b.s * wy + b.oy - Y) * 60 }))
      }
      // the worst corner's whole travel over the move's length (its mean speed), and its fastest frame
      const a0 = S.cam.state(t0), a1 = S.cam.state(t0 + d)
      const mean = Math.max(...[[0, 0], [1920, 0], [0, 1080], [1920, 1080]].map(([X, Y]) => { const wx = (X - a0.ox) / a0.s, wy = (Y - a0.oy) / a0.s; return Math.hypot(a1.s * wx + a1.ox - X, a1.s * wy + a1.oy - Y) })) / d
      yes(`7 camera, ${nm}: the frame's corners: the worst corner's mean speed over the move and the fastest frame (px/s; LEAD-ANSWERS 115: more than 8)`, mean > 8, `${mean.toFixed(1)}, ${hi.toFixed(1)}`, '> 8')
    }
    const SL = [['up four (7e)', A.LIFT, A.LAND1, 430], ['down seven (7h)', A.NOW, A.LAND2, 640], ['visit, A to E (7l)', A.VISIT1, A.LAND3, 430], ['visit, E to C (7l)', A.VISIT2, A.LAND4, 550]]
    for (const [nm, t0, t1, y1] of SL) {
      seek(t0)
      const ref = centres(), off = ref.map((p) => [p[0] - ref[0][0], p[1] - ref[0][1]])
      let worst = 0, lit = 0, scaled = 0, frames = 0
      for (let s = t0; s <= t1 + 1e-6; s += 1 / 60) {
        seek(s)
        const c = centres()
        c.forEach((p, i) => { worst = Math.max(worst, Math.hypot(p[0] - c[0][0] - off[i][0], p[1] - c[0][1] - off[i][1])) })
        S.ch.lines.line.beads.forEach((b) => { lit = Math.max(lit, +b.halo.getAttribute('opacity')); if (/scale/.test(b.g.getAttribute('transform') || '')) scaled++ })
        frames++
      }
      chk(`${nm}: the seven centres keep their offsets over ${frames} frames (worst, px); no bead lit; none scaled`, [worst, lit, scaled], [0, 0, 0], 0.05)
      seek(t1 + 0.01)
      chk(`${nm}: landed, bead 1 at (360, ${y1}); the rows back to 100 %; the light gone`, [centres()[0][0], centres()[0][1], rowsA(), S.ch.lines.line.g.getAttribute('filter') ? 1 : 0], [360, y1, 1, 0], 0.5)
    }
    seek(A.LIFT + A.OFF)
    chk('7e: the off ends with the line 10 units up (bead 1 at y 540) and the rows at 40 %', [centres()[0][1], rowsA()], [540, 0.4], 0.05)
    seek(A.LIFT + 2 * A.OFF)
    chk('7e: the rows back to 70 % 0.25 s later, for the hover and the slide', [rowsA()], [0.7], 0.005)
    seek(A.SLIDE + A.UP_D / 2)
    chk('7e: mid-slide the rows still at 70 %', [rowsA()], [0.7], 0.005)
    const all = []
    for (let s = A.LIFT + A.OFF + 0.3; s <= A.SLIDE + 0.33; s += 1 / 60) { seek(s); all.push(centres()[0]) }
    let least = 1e9
    for (let i = 0; i + 6 < all.length; i++) least = Math.min(least, Math.hypot(all[i + 6][0] - all[i][0], all[i + 6][1] - all[i][1]))
    yes('7e: the hover never holds: the least bead 1 moves over any 0.1 s, from its ease-in to the travel\'s hand-over (px)', least >= 0.7, least.toFixed(2), '>= 0.7')
    yes('a slide is silent: each tune starts after its line has landed (s after)', A.LINE_E > A.LAND1 && A.LINE_A > A.LAND2, `${(A.LINE_E - A.LAND1).toFixed(2)}, ${(A.LINE_A - A.LAND2).toFixed(2)}`, '> 0')
    // the letters turn over as a flip: one face at a time
    const TU = [['7e', A.LAND1, 0.5, 'E E B B C♯ C♯ B'], ['7h', A.LAND2, 0.5, 'A A E E F♯ F♯ E'], ['7l, on E', A.LAND3, 0.2, 'E E B B C♯ C♯ B'], ['7l, home', A.LAND4, 0.2, 'C C G G A A G']]
    for (const [nm, t0, len, want] of TU) {
      let both = 0, turning = 0
      for (let s = t0 - 0.02; s <= t0 + len + 0.03; s += 1 / 120) { seek(s); for (const it of S.letters.items) { const a = +it.A.getAttribute('opacity'), b = +it.B.getAttribute('opacity'); if (a > 0 && b > 0) both++; if ((it.A.getAttribute('transform') || it.B.getAttribute('transform'))) turning++ } }
      seek(t0 + len + 0.03)
      chk(`${nm}: the letters turn over in ${len === 0.2 ? '0.2 s, all seven together' : '0.2 s each, 0.05 s apart'}: both faces never drawn at once; then`, [both, S.letters.items.map((it) => it.A.textContent).join(' ')], [0, want], 0)
    }
    seek(A.LAND3 + 0.3)
    chk('7l: at rest on E (the board\'s still at 218.20): bead 1 at (360, 430), the letters E E B B C♯ C♯ B, the ghost on C', [centres()[0][1], S.letters.items.map((it) => it.A.textContent).join(' '), +S.ch.lines.ghost.g.getAttribute('opacity')], [430, 'E E B B C♯ C♯ B', 1], 0.5)
    chk('7l: the line rests 0.5 s on E between the visits (s)', [A.VISIT2 - A.LAND3], [0.5], 0.001)
    // gold: the six numbers, unchanged
    // LEAD-ANSWERS 112: full gold from the settle (up 0.2 s from its start) to the wave's end + 0.8 s, then back over 0.3 s
    for (const [nm, land] of [['7e', A.LAND1], ['7h', A.LAND2]]) {
      let first = null, last = null
      for (let s = land - 0.6; s < land + 2.4; s += 1 / 60) { seek(s); if (S.nums.items.slice(0, 6).every((it) => hex(it.A.getAttribute('fill')) === L.C.gold.toLowerCase())) { if (first == null) first = s; last = s } }
      yes(`${nm}: the six at full gold from the settle through the wave and 0.8 s more (s from the landing; full-gold length)`, first != null && last - first >= 1.3 - 1e-6, first == null ? 'never' : `${(first - land).toFixed(2)} to ${(last - land).toFixed(2)}, ${(last - first).toFixed(2)} s`, '>= 1.3 s')
    }
    {
      let first = null, last = null
      for (let s = A.EVERY_INT; s < A.SAME2_END + 0.5; s += 1 / 60) { seek(s); if (S.nums.items.slice(0, 6).every((it) => hex(it.A.getAttribute('fill')) === L.C.gold.toLowerCase())) { if (first == null) first = s; last = s } }
      yes('7g: "every interval": all six at full gold together until "the same." ends (s; the end of "same.")', first != null && Math.abs(last - A.SAME2_END) < 0.02, first == null ? 'never' : `${first.toFixed(2)} to ${last.toFixed(2)}`, A.SAME2_END.toFixed(2))
    }
    yes('7h: the "A" pulse starts after the seventh letter has opened (s)', A.A_PULSE >= A.TURN2 + A.WAVE, `${A.A_PULSE.toFixed(2)} (the seventh open at ${(A.TURN2 + A.WAVE).toFixed(2)})`, '>= the seventh open')
    // LEAD-ANSWERS 145 (184.0): at each signature landing the letters turn over with the gold, as the line reaches its row
    yes('145: 7e and 7h, the letters\' wave starts with the gold, as the line reaches its row and settles (film s)', Math.abs(A.TURN1 - (A.LAND1 - A.SETTLE)) < 1e-9 && Math.abs(A.TURN2 - (A.LAND2 - A.SETTLE)) < 1e-9, `${(A.TURN1 + L.scene("s07-slide").start).toFixed(2)} and ${(A.TURN2 + L.scene("s07-slide").start).toFixed(2)}; the wave open by ${(A.TURN1 + A.WAVE + L.scene("s07-slide").start).toFixed(2)} and ${(A.TURN2 + A.WAVE + L.scene("s07-slide").start).toFixed(2)}`, '183.62 and 199.73')
    seek(A.LAND1 + 0.3)
    chk('7e: as it lands the six numbers are gold, and the same six', [S.nums.items.slice(0, 6).map((it) => hex(it.A.getAttribute('fill'))).join(' '), S.nums.items.slice(0, 6).map((it) => it.A.textContent).join(' ')], [Array(6).fill(L.C.gold).join(' '), '0 +7 0 +2 0 −2'], 0)
    seek(A.LAND2 + 0.3)
    chk('7h: gold again, the same six', [S.nums.items.slice(0, 6).map((it) => hex(it.A.getAttribute('fill'))).join(' '), S.nums.items.slice(0, 6).map((it) => it.A.textContent).join(' ')], [Array(6).fill(L.C.gold).join(' '), '0 +7 0 +2 0 −2'], 0)
    // gold only where the board has it: a number's fill is ink, or on its way to white (a strip's light), elsewhere
    const goldish = (c) => { const m = hex(c).match(/^#(..)(..)(..)$/); return m ? parseInt(m[3], 16) < parseInt(m[1], 16) - 24 : false }
    let goldOut = 0
    for (let s = 0; s < A.D; s += 1 / 20) {
      const gw = (land) => s > land - A.SETTLE - 0.01 && s < land + A.WAVE + A.GOLD_HOLD + A.GOLD_DOWN + 0.01
      if (gw(A.LAND1) || gw(A.LAND2) || (s > A.EVERY_INT - 0.01 && s < A.SAME2_END + A.GOLD_DOWN + 0.01)) continue
      seek(s)
      for (const it of [...S.nums.items, ...S.letters.items, ...S.names.items]) if (goldish(it.A.getAttribute('fill'))) goldOut++
    }
    chk('gold only on the six numbers, at the two landings and on "every interval" (frames with a gold number, letter or name elsewhere)', goldOut, 0, 0)
    seek(A.E_SAID + 0.15)
    const ps = [S.letters.items[0].g.getAttribute('transform') || '', S.ch.lines.line.beads[0].g.getAttribute('transform') || '']
    yes('7e: on "E." the first letter scales 1.2 about its left baseline; its bead does not', /scale\(1\.2/.test(ps[0]) && !/scale/.test(ps[1]), ps[0].replace(/^.*scale/, 'scale').replace(/\).*$/, ')'), 'scale(1.2000), the bead unscaled')
    // LEAD-ANSWERS 121: "+4" lands with the counted rows on "semitones,", 0.4 s or more after the seventh arrow has landed
    seek(A.SEMIS - 0.001)
    const p4before = alpha(S.plus4.el)
    seek(A.SEMIS + 0.2)
    yes('7g: "+4" lands on "semitones," with the counted rows (alpha 0 before, 1 at 0.2 s), 0.4 s or more after the seventh arrow (s)', A.PLUS4 === A.SEMIS && p4before < 0.001 && alpha(S.plus4.el) > 0.999 && A.SEMIS - A.SAME1_END >= 0.4, `${A.SEMIS.toFixed(2)}, ${(A.SEMIS - A.SAME1_END).toFixed(2)} after the seventh arrow (${A.SAME1_END.toFixed(2)})`, 'on "semitones", 0.40 or more')
    seek(A.PLUS4 + 0.3)
    const p4 = tb(S.plus4.el), p4w = toWorld(p4.x0, p4.base)
    chk('7g: "+4" x 1356, baseline 297, 48 px (world units: the camera stands at F-up, LEAD-ANSWERS 141)', [p4w[0], p4w[1], parseFloat(getComputedStyle(S.plus4.el).fontSize)], [1356, 297, 48], 1)
    // LEAD-ANSWERS 113: the arrows rise one after another across "Every note moved by the same"; the four rows up the
    // last arrow light one by one on "semitones,"
    yes('7g: the arrows\' run: from "Every" to the end of "same", one every ARROW_GAP s (s)', Math.abs(A.EVERY + 6 * A.ARROW_GAP + A.ARROW_RISE - A.SAME1_END) < 1e-6, `${A.EVERY.toFixed(2)} to ${A.SAME1_END.toFixed(2)}, ${A.ARROW_GAP.toFixed(3)} s apart`, 'the last landed as "same" ends')
    seek(A.SEMIS + 3 * A.COUNT_GAP + 0.25)
    const cr = S.counted.map((el) => R(el))
    chk('7g: the four counted rows, lit, in the last arrow\'s column (x 1240 to 1400), rows centred 310, 280, 250, 220 (world units: the camera at F-up)', [...S.counted.map((el) => alpha(el)), ...cr.flatMap((r) => [toWorld(r.x, 0)[0], toWorld(r.right, 0)[0], toWorld(0, r.y + r.height / 2)[1]])], [1, 1, 1, 1, 1240, 1400, 310, 1240, 1400, 280, 1240, 1400, 250, 1240, 1400, 220], 0.5)
    seek(A.PLUS4 + 0.3)
    const ar = S.ch.arrows.map((a) => R(a.el.g))
    chk('7g: the seven arrows in their beads\' columns, from the ghost\'s tops up to the line\'s feet (world units: the camera at F-up)', ar.flatMap((r, i) => [toWorld(r.x + r.width / 2, 0)[0], toWorld(0, r.bottom)[1], toWorld(0, r.y)[1]]), P7C.flatMap((p) => [p[0], p[1] - 24, p[1] - 120 + 26]), 2.5)
    seek(A.OUT + A.OUT_D)
    yes('7g: the predict, the arrows and "+4" gone 0.38 s or more before the line lifts again', [S.pillL.g, S.pillN.g, S.whichQ.el, S.plus4.el, S.ch.arrows[0].el.g].every((el) => alpha(el) < 0.001) && A.NOW - (A.OUT + A.OUT_D) >= 0.1, (A.NOW - A.OUT - A.OUT_D).toFixed(2), 'gone; s before "Now"')
    seek(A.SWITCH + 0.3)
    const sb = R(S.sw.box), se = R(S.sw.edge), st = S.sw.text.map(tb)
    chk('7k: the names switch x 1456 to 1614, y 669 to 777 (the box: its 1.5 px outline is stroked outside it), the shared edge at y 723', [sb.x + 0.75, sb.right - 0.75, sb.y + 0.75, sb.bottom - 0.75, se.y + se.height / 2], [1456, 1614, 669.1, 777.1, 723.1], 1)
    chk('7k: "Letters" and "Do-re-mi" from x 1470, baselines 704 and 758', [st[0].x0, st[0].base, st[1].x0, st[1].base], [1470, 703.7, 1470, 757.7 + 0.3], 0.5)
    chk('7k: "Letters" lit, "Do-re-mi" not; nothing in the names\' row yet', [+S.sw.fills[0].getAttribute('opacity'), +S.sw.fills[1].getAttribute('opacity'), alpha(S.names.g)], [1, 0, 0], 0.001)
    seek(A.FLIP + A.FLIP_D)
    chk('7l: flipped: "Do-re-mi" lit; the names in, at ink-2 until said', [+S.sw.fills[0].getAttribute('opacity'), +S.sw.fills[1].getAttribute('opacity'), alpha(S.names.g), hex(S.names.items[0].A.getAttribute('fill'))], [0, 1, 1, L.C.ink2], 0.001)
    strip('7l: the names do do so so la la so', S.names, 767, P7C.map((p) => p[0]))
    seek(A.D)
    beadList('last frame (S7 to S8): the line home on C at P7', S.ch, 'line', P7C, 20)
    chk('last frame: seventeen rows, x 280 to 1440, y 145 to 655', rowsBox(S.ch), [280, 1440, 145, 655, 17], 1)
    strip('last frame: letters C C G G A A G', S.letters, 713, P7C.map((p) => p[0]))
    strip('last frame: names', S.names, 767, P7C.map((p) => p[0]))
    strip('last frame: the six numbers', S.nums, 814, [440, 600, 760, 920, 1080, 1240], 6)
    const td = S.transDef.els.map(tb), nmv = S.namesMove.els.map(tb)
    chk('last frame: chip "transpose" x 1456 to 1620, centred y 250; its definition x 1456 to 1729, baselines 318 and 358', [S.transpose.x0, S.transpose.x1, S.transpose.y, td[0].x0, td[1].x1, td[0].base, td[1].base], [1456, 1620, 250, 1456, 1729, 318, 358])
    chk('last frame: "the names move" and "with home (Lesson 4)" x 1456, baselines 430 and 470', [nmv[0].x0, nmv[0].base, nmv[1].x0, nmv[1].base], [1456, 430, 1456, 470])
    chk('last frame: the ghost gone, every name at ink, "Do-re-mi" lit, the letters C C G G A A G', [+S.ch.lines.ghost.g.getAttribute('opacity'), S.names.items.filter((it) => hex(it.A.getAttribute('fill')) === L.C.ink).length, +S.sw.fills[1].getAttribute('opacity'), S.letters.items.map((it) => it.A.textContent).join(' ')], [0, 7, 1, 'C C G G A A G'], 0.001)
    const hb = R(document.getElementById(id + '-m-blue-box')), ob = R(document.getElementById(id + '-m-orange-box'))
    chk('the hosts at Small (240; feet x 100 and 1820)', [hb.width, hb.x + hb.width / 2, ob.width, ob.x + ob.width / 2], [240, 100, 240, 1820], 0.5)
    carried.last = { beads: centres(), switch: [sb.x + 0.75, sb.right - 0.75, sb.y + 0.75, sb.bottom - 0.75] }
  }
  return { out, carried, anchors: A }
}

const results = {}
for (const id of names) {
  cur = id
  const src = readFileSync(join(ROOT, 'compositions', `${id}.html`), 'utf8')
  const body = src.slice(src.indexOf('<body>') + 6, src.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
  const dir = join(ROOT, 'lab', id)
  mkdirSync(dir, { recursive: true })
  writeFileSync(join(dir, 'probe.html'), `<!doctype html>
<!-- The probe's harness for compositions/${id}.html (lab/s05-shape/probe.mjs): the kit, the fonts, the scene. -->
<html lang="en"><head><meta charset="UTF-8" />
${scripts}
<link rel="stylesheet" href="/assets/lib/lesson.css" />
<style>
${fonts}
</style></head><body><div id="root">${body}</div></body></html>
`)
  await page.goto(`http://127.0.0.1:${port}/lab/${id}/probe.html`, { waitUntil: 'load' })
  await page.evaluate(async () => {
    await document.fonts.ready
    for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f)
    await new Promise((r) => setTimeout(r, 80))
  })
  const res = await page.evaluate(pageFn, id)
  results[id] = res
  const bad = res.out.filter((r) => !r.pass)
  let md = `# Probe: compositions/${id}.html\n\nWritten by \`lab/s05-shape/probe.mjs\`: the scene in Chromium with the film's fonts and the kit, seeked to the times its rows name; every value is read from the page (screen px) and compared with HANDOFFS (within the tolerance given, 2 px unless stated).\n\n**${res.out.length - bad.length} of ${res.out.length} checks pass.**\n\n| Check | Got | Want | Within | |\n| - | - | - | - | - |\n`
  for (const r of res.out) md += `| ${r.name} | ${r.got} | ${r.want} | ${r.tol} | ${r.pass ? 'ok' : '**FAIL**'} |\n`
  writeFileSync(join(dir, 'PROBE.md'), md)
  writeFileSync(join(dir, 'probe.json'), JSON.stringify(res, null, 1))
  console.log(`${id}: ${res.out.length - bad.length} of ${res.out.length} checks pass; lab/${id}/PROBE.md`)
  for (const r of bad) console.log('  FAIL', r.name, '| got', r.got, '| want', r.want)
}
await browser.close()
server.close()

// the two cuts inside the group: the carried objects' positions on both sides
const flat = (o) => JSON.stringify(o).match(/-?\d+(\.\d+)?/g).map(Number)
if (names.length === ALL.length) {
  let md = '# The cuts inside group B: the carried objects on both sides\n\nWritten by `lab/s05-shape/probe.mjs`: every carried position read from the last frame of one scene and the first of the next (screen px), and the largest difference.\n\n| Cut | Positions compared | Largest difference (px) |\n| - | - | - |\n'
  for (const [a, b, what] of [['s05-shape', 's06-far', 'S5 to S6 (act2): the chart at P1, its seven beads, six marks, four legends and the leap\'s measure'], ['s06-far', 's07-slide', 'S6 to S7 (act3): the two bands\' fourteen beads, syllables and thirteen numbers, the three words, the tally, the specimen\'s pair and its ladder']]) {
    const x = flat(results[a].carried.last), y = flat(results[b].carried.first)
    const worst = x.length === y.length ? Math.max(...x.map((v, i) => Math.abs(v - y[i]))) : NaN
    md += `| ${what} | ${x.length} | ${worst.toFixed(3)} |\n`
    console.log(`cut ${a} to ${b}: ${x.length} positions, largest difference ${worst.toFixed(3)} px`)
  }
  writeFileSync(join(HERE, 'CUTS.md'), md)
}
if (errors.length) { console.log('page errors:'); for (const e of errors) console.log('  ' + e) }
