// The note's two flights at their cuts, from the kit's own curves (HANDOFFS § The cuts, S1 to S2 and S2 to S3;
// § Provisional values). No browser: lesson.js and motion.js are loaded with a stub document, and L.TITLE.arrive
// and L.TITLE.flight are read at each flight's start, at its cut and at its landing, on the film's clock.
//   node lab/kit-src/title-check.mjs            writes lab/kit-probe/TITLE.md
import fs from 'node:fs'
import vm from 'node:vm'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
const P = path.join(path.dirname(fileURLToPath(import.meta.url)), '../..')
const noop = () => {}
const el = () => new Proxy(function () {}, { get: (t, k) => (k === 'style' ? {} : k === 'children' ? [] : el()), apply: () => el(), set: () => true })
const ctx = { console, Math, performance: { now: () => 0 } }
ctx.window = ctx; ctx.self = ctx; ctx.globalThis = ctx
ctx.document = { createElementNS: el, createElement: el, getElementById: el, querySelector: el, querySelectorAll: () => [], fonts: { ready: Promise.resolve(), load: () => Promise.resolve() }, addEventListener: noop, documentElement: el(), body: el(), head: el() }
ctx.addEventListener = noop; ctx.requestAnimationFrame = noop; ctx.navigator = { userAgent: 'node' }
vm.createContext(ctx)
for (const f of ['assets/vendor/gsap-3.14.2.min.js', 'assets/cues.js', 'assets/scenes.js', 'assets/lib/lesson.js', 'assets/lib/motion.js']) vm.runInContext(fs.readFileSync(path.join(P, f), 'utf8'), ctx, { filename: f })
const L = ctx.L, TT = L.TITLE
const s2 = L.scene('s02-title'), s3 = L.scene('s03-promise')
const f = (v) => v.toFixed(1)
const rows = []
const row = (name, T, p, board) => rows.push(`| ${name} | ${T.toFixed(3)} | (${f(p.x)}, ${f(p.y)}) | ${f(p.r)} | ${board} | ${board.startsWith('(') ? f(Math.hypot(p.x - Number(board.match(/\((\d+)/)[1]), p.y - Number(board.match(/, (\d+)\)/)[1]))) : '-'} |`)
const a0 = L.cue('hook', 'start', TT.ARRIVE.off), f0 = L.cue('title', 'start', TT.LIFT)
row('the flight in: lifts off the tune\'s first bead', a0, TT.arrive(a0), '(345, 624) r 9')
row('the flight in at the cut, S1 to S2', s2.start, TT.arrive(s2.start), '(926, 566)')
row('the flight in: lands on the title\'s bead', a0 + TT.ARRIVE.dur, TT.arrive(a0 + TT.ARRIVE.dur), '(1060, 640) r 22')
const rest = TT.restAt(a0 + TT.ARRIVE.dur)
row('the flight out: lifts off its rest', f0, TT.flight(f0), '(1060, 640) r 22')
row('the flight out at the cut, S2 to S3', s3.start, TT.flight(s3.start), '(490, 613)')
row('the flight out: lands on the column\'s line n 7', f0 + TT.FLY, TT.flight(f0 + TT.FLY), '(480, 624) r 12')
// the least distance from the arriving note's edge to the hook's two lines (the second's ink ends at y 213)
let least = 1e9, at = 0
for (let T = a0; T <= a0 + TT.ARRIVE.dur; T += 1 / 240) { const p = TT.arrive(T), d = p.y - p.r - 213; if (d < least) { least = d; at = T } }
const out = `# The note's two flights at their cuts

\`node lab/kit-src/title-check.mjs\`: \`L.TITLE.arrive\` and \`L.TITLE.flight\` on the film's clock (the cuts at
${s2.start} and ${s3.start}), against HANDOFFS § The cuts and \`tools/board-geom.py\`'s two curves.

| Moment | Film time | The kit: (x, y) | r | The board | Apart, px |
| --- | --- | --- | --- | --- | --- |
${rows.join('\n')}

- The flight in ends where the title's bead stands under the title's 4 % zoom, (${f(rest[0])}, ${f(rest[1])}) at its
  landing (the zoom is ${TT.zoom(a0 + TT.ARRIVE.dur).toFixed(4)} then, and the staff's line moves under it), not on the board's unzoomed (1060, 640),
  so the note lands on the bead and does not step onto it. That moves it under 3 px at the cut. Both
  scenes read the one function, so the two sides of the cut agree whatever the number.
- The flight in passes ${f(least)} px under the hook's second line at its nearest (film time ${at.toFixed(2)}); the board's
  39.1 px for this move is the hook's second line over the title's ascenders, type against type, not the note.
- The flight out stands at the board's (490, 613) at its cut and lands on (480, 624), r 12.
`
fs.writeFileSync(path.join(P, 'lab/kit-probe/TITLE.md'), out)
console.log(out)
