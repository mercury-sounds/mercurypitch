// The notes and paths the picture draws for every sound, read out of the scenes and the film kit, so sound and
// picture are made from the same numbers (FACTS 102: "each is drawn on screen from the same numbers it is
// synthesised from"). Read-only: it loads the kit's own modules in node (no browser, no DOM), evaluates in each
// scene the very statements the scene times its lights and its head with, and writes assets/audio/kit-sound.json
// for tools/mix.py, tools/sound-measure.py and tools/sync-check.py. Nothing here is typed from a document.
//
//   node tools/sound-kit.mjs            writes assets/audio/kit-sound.json
//   node tools/sound-kit.mjs --print    prints every sound as the picture draws it, writes nothing
//
// What each sound cue's picture is (`sounds`), in the drawing's own units, never a note name:
//   - `column`: lines n of L.COLUMN (n 0 the lowest line, 24 the top; the column names no note, so tools/mix.py
//     anchors n 0 at facts-check.py's COLUMN, the page's columnOf): the tune's seven beads (L.SLICE.N, lit on
//     L.SLICE.onsets), a siren's path on the chart (chart.js pathOf: L.siren between the lines CH.n0 and CH.n1 in
//     CH.RISE, CH.TOP and CH.DUR, its head at `t - start`), and the climbing note (L.GAUGE.climb, evaluated);
//   - `guide`: lines j of L.GUIDE (nothing on it names a note either: tools/mix.py anchors Merc's hill at SOUNDS's
//     first note, so what is checked there is every interval: the hill's height, Tavi's octave, the times);
//   - `midi`: the six bands' middle beads, whose pitch axis is the kit's own MIDI numbers (L.BANDS.LO, 24 semitones
//     a band, the bead at its middle as bands.js places it).
// Each voice is `notes` [{ row, on, off }] (a note lit from `on` to `off`) or `path` [[t, row], ...] (a head
// moving straight between the points), in seconds from the cue's start, with `where`: every file:line read for
// it. tools/mix.py checks them against tools/facts-check.py's SOUNDS and stops on any difference, naming those
// lines. Also `trill` (the dashes' rate, CH.TRILL.rate, which is the lip trill's buzz), `title.chime`
// (L.TITLE.CHIME, the times s02 hops its notes in) and `sources` (each file read, with its sha256).
//
// How a scene is read: every `const` statement of the scene file is indexed by the names it declares; an
// expression is evaluated after the statements it names, recursively (the shallowest declaration of a name
// wins), in a context holding the kit. A statement that no longer evaluates, or a line the kit no longer has,
// stops the run with its file and line.
//
// Lesson 7 (tools/CHANGES.md, the sound step): rewritten. Lesson 6's read a tune chart's rows and the guide's
// "do =" labels; this film draws a slice, a chart's siren, a gauge's climb, six bands and the guide's hills.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { createHash } from 'node:crypto'
import vm from 'node:vm'

const ROOT = new URL('..', import.meta.url).pathname
const read = (f) => readFileSync(ROOT + f, 'utf8')
const sources = {}
const load = (f) => {
  const text = read(f)
  sources[f] = createHash('sha256').update(text).digest('hex')
  return text
}
const fail = (msg) => {
  console.error('sound-kit: ' + msg)
  process.exit(1)
}

/* ---------------------------------------------------------------- the kit, once per scene context */
const SCRIPTS = read('assets/lib/scripts.txt').split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#'))
  .filter((f) => !f.includes('assets/merc/'))   // the hosts' roots: frames, not numbers (GSAP stays: the kit's eases are its)
const KIT = SCRIPTS.map((f) => [f, load(f)])
const kitContext = () => {
  // GSAP loads for its eases (L.prog's); its ticker is never started (no timers run here)
  const el = () => ({ style: {}, setAttribute() {}, getAttribute: () => null, appendChild() {}, removeChild() {} })
  const ctx = {
    document: { fonts: null, createElement: el, createElementNS: el, documentElement: el(), body: el() }, navigator: { userAgent: '' }, console,
    setTimeout: () => 0, clearTimeout: () => {}, requestAnimationFrame: () => 0, cancelAnimationFrame: () => {},
  }
  ctx.window = ctx
  vm.createContext(ctx)
  for (const [f, text] of KIT) vm.runInContext(text, ctx, { filename: f })
  return ctx
}
const lineOf = (file, re) => {
  const lines = load(file).split('\n')
  const i = lines.findIndex((l) => re.test(l))
  if (i < 0) fail(`${file} has no line matching ${re}: read the kit again`)
  return { file, line: i + 1, text: lines[i] }
}
const at = (k) => `${k.file}:${k.line}`

/* ---------------------------------------------------------------- a scene's statements */
// strip comments, keeping strings
const code = (s) => {
  let out = '', q = null
  for (let i = 0; i < s.length; i++) {
    const c = s[i]
    if (q) {
      out += c
      if (c === '\\') out += s[++i] ?? ''
      else if (c === q) q = null
    } else if (c === '/' && s[i + 1] === '/') break
    else if (c === '/' && s[i + 1] === '*') {
      const j = s.indexOf('*/', i + 2)
      if (j < 0) break
      i = j + 1
    } else {
      if (c === "'" || c === '"' || c === '`') q = c
      out += c
    }
  }
  return out
}
// the statement's text with its strings blanked: for depth counting and name scanning
const bare = (s) => s.replace(/'(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*"|`(?:\\.|[^`\\])*`/g, '""')
const depthOf = (s) => {
  let d = 0
  for (const c of bare(s)) d += '([{'.includes(c) ? 1 : ')]}'.includes(c) ? -1 : 0
  return d
}
// names declared by `const a = .., b = .., { c, d } = ..`: split at depth-0 commas
const declared = (stmt) => {
  const body = bare(stmt).replace(/^\s*const\s+/, '')
  const parts = []
  let d = 0, cur = ''
  for (const c of body) {
    if ('([{'.includes(c)) d++
    if (')]}'.includes(c)) d--
    if (c === ',' && d === 0) {
      parts.push(cur)
      cur = ''
    } else cur += c
  }
  parts.push(cur)
  const names = []
  for (const p of parts) {
    const m = p.match(/^\s*([A-Za-z_$][\w$]*)\s*=(?!=)/)
    if (m) names.push(m[1])
    else {
      const ds = p.match(/^\s*[{[]([^=]*)[}\]]\s*=(?!=)/)
      if (ds) for (const n of ds[1].split(',')) {
        const nm = n.split(':').pop().split('=')[0].trim()
        if (/^[A-Za-z_$][\w$]*$/.test(nm)) names.push(nm)
      }
    }
  }
  return names
}
// the names an expression uses: no strings, no `.prop`, no `key:` of an object literal
const used = (s) => {
  const t = bare(s).replace(/\.\s*[A-Za-z_$][\w$]*/g, ' ').replace(/([{,]\s*)[A-Za-z_$][\w$]*\s*:/g, '$1')
  // an arrow function's own parameters are not the scene's names (Lesson 7: `at = (cue, edge, off) =>` beside a
  // `const off` deep in a draw function)
  const params = new Set()
  for (const m of t.matchAll(/\(([^()]*)\)\s*=>|([A-Za-z_$][\w$]*)\s*=>/g)) {
    for (const p of (m[1] ?? m[2]).split(',')) {
      const nm = p.split('=')[0].trim()
      if (/^[A-Za-z_$][\w$]*$/.test(nm)) params.add(nm)
    }
  }
  return [...new Set(t.match(/[A-Za-z_$][\w$]*/g) ?? [])].filter((n) => !params.has(n))
}

const scenes = {}
const scene = (sid) => {
  if (scenes[sid]) return scenes[sid]
  const file = `compositions/${sid}.html`
  const lines = load(file).split('\n')
  const decl = new Map()          // name -> [{ i, indent, stmt, end }]
  for (let i = 0; i < lines.length; i++) {
    const m = lines[i].match(/^(\s*)const\s/)
    if (!m) continue
    let stmt = code(lines[i]), j = i
    while (depthOf(stmt) > 0 && j + 1 < lines.length) stmt += '\n' + code(lines[++j])
    for (const name of declared(stmt)) {
      if (!decl.has(name)) decl.set(name, [])
      decl.get(name).push({ i, indent: m[1].length, stmt, end: j })
    }
  }
  const ctx = kitContext()
  const done = new Set()
  const s = { sid, file, lines, decl, ctx, done }
  // run the statements an expression needs, shallowest declaration first; returns the lines run
  s.need = (expr, seen = new Set()) => {
    const ran = []
    for (const name of used(expr)) {
      const ds = decl.get(name)
      if (!ds || seen.has(name)) continue
      const best = ds.reduce((a, b) => (b.indent < a.indent ? b : a))
      seen.add(name)
      ran.push(...s.need(best.stmt.replace(/^\s*const\s+/, ''), seen), best.i + 1)
      if (!done.has(best.i)) {
        try {
          vm.runInContext(best.stmt, ctx, { filename: `${file}:${best.i + 1}` })
        } catch (e) {
          fail(`${file}:${best.i + 1} no longer evaluates in node (${e.message}): read its rule again`)
        }
        done.add(best.i)
      }
    }
    return ran
  }
  s.eval = (expr) => {
    const ran = s.need(expr)
    let v
    try {
      v = vm.runInContext(`(${expr})`, ctx)
    } catch (e) {
      fail(`${file}: \`${expr}\` no longer evaluates (${e.message}): read the scene again`)
    }
    return { v, lines: [...new Set(ran)].sort((a, b) => a - b) }
  }
  scenes[sid] = s
  return s
}

/* ---------------------------------------------------------------- what each sound's picture is, scene by scene */
// draw: what carries the sound on screen; start: the scene's expression for the sound's start (its head's ts = t -
// start), or on: its [on, off] lights; hill: the guide's line the hill stands on. Each is the scene's own name.
const SPEC = {
  'twinkle-col': { scene: 's01-cold-open', voices: [{ voice: 'merc', draw: 'slice', on: 'ON' }] },
  siren: { scene: 's05-siren', voices: [{ voice: 'merc', draw: 'chart', start: 'tS' }] },
  'siren-trill': { scene: 's06-sounds', voices: [{ voice: 'merc', draw: 'chart', start: 'sT' }] },
  'siren-ng': { scene: 's06-sounds', voices: [{ voice: 'merc', draw: 'chart', start: 'nT' }] },
  climb: { scene: 's08-middle', voices: [{ voice: null, draw: 'climb', start: 'CLIMB' }] },
  'band-notes': { scene: 's09-types', voices: [{ voice: null, draw: 'bands', on: 'ON' }] },
  'model-merc': { scene: 's11-your-turn', voices: [{ voice: 'merc', draw: 'hill', hill: 'G.HILLS.merc', start: 'MODEL_M' }] },
  'model-tavi': { scene: 's11-your-turn', voices: [{ voice: 'tavi', draw: 'hill', hill: 'G.HILLS.tavi', start: 'MODEL_T' }] },
}

const CUES = (() => {
  const ctx = kitContext()
  return { cues: ctx.CUES.cues, scenes: ctx.SCENES, L: ctx.L }
})()
const r6 = (x) => +(+x).toFixed(6)

// a siren's geometry (L.siren), with the speed it was built at: its four points back to [seconds, line]
const sirenRows = (s, make, yToRow) => {
  const L = s.ctx.L, orig = L.siren
  let v = null
  L.siren = (...a) => { v = a[1]; return orig(...a) }
  let g
  try { g = make() } finally { L.siren = orig }
  return g.pts.map(([x, y]) => [r6((x - g.pts[0][0]) / v), r6(yToRow(y))])
}
const K_SIREN = lineOf('assets/lib/chart.js', /^\s*L\.siren = \(x0, v, yLo, yHi, \{ rise = CH\.RISE, top = CH\.TOP, dur = CH\.DUR \}/)
const K_CH = lineOf('assets/lib/chart.js', /^\s*SPEED: \d+, RISE: [\d.]+, TOP: [\d.]+, DUR: [\d.]+, n0: \d+, n1: \d+/)
const K_PATHOF = lineOf('assets/lib/chart.js', /^\s*const pathOf = \(place\) => /)
const K_HILL = lineOf('assets/lib/guide.js', /^\s*G\.hill = \(j0, rect = null\) => /)
const K_HILLS = lineOf('assets/lib/guide.js', /^\s*HILLS: \{ merc: \d+, tavi: \d+/)
const K_GY = lineOf('assets/lib/guide.js', /^\s*x0: \d+, x1: \d+, N: \d+, h: \d+, y: \(j\) =>/)
const K_SL = lineOf('assets/lib/slice.js', /^\s*N: \[[\d, ]+\], n0: /)
const K_ONSET = lineOf('assets/lib/slice.js', /^\s*ONSET: [\d.]+, LAST: [\d.]+/)
const K_ONSETS = lineOf('assets/lib/slice.js', /^\s*SL\.onsets = \(t0\) =>/)
const K_CLIMB = lineOf('assets/lib/gauge.js', /^\s*G\.climb = \(ts\) =>/)
const K_CLIMB_AT = lineOf('assets/lib/gauge.js', /^\s*const at = \(k\) => /)
const K_STEP = lineOf('assets/lib/gauge.js', /^\s*TRACE: .*STEP: [\d.]+, HOLD: [\d.]+, SLIDE: [\d.]+, DUR: [\d.]+/)
const K_LO = lineOf('assets/lib/bands.js', /^\s*const LO = \[[\d, ]+\]/)
const K_BAXIS = lineOf('assets/lib/bands.js', /^\s*top: \(i\) => .*foot: \(i\) => /)
const K_BEAD = lineOf('assets/lib/bands.js', /beads\[i\]\.draw\(.*\{ x: B\.cx\(i\), y: (B\.top\(i\) [-+] \d+)/)
const K_TRILL = lineOf('assets/lib/chart.js', /^\s*TRILL: \{ w: [\d.]+, rate: [\d.]+/)

// a scene line that uses `name`, for `where`
const usesOf = (s, name, re = null) => s.lines.map((l, i) => [code(l), i + 1]).filter(([l]) => new RegExp(`\\b${name.replace(/[.$]/g, '\\$&')}\\b`).test(l) && (!re || re.test(l))).map(([, n]) => `${s.file}:${n}`)

// the piecewise-linear climb, read from L.GAUGE.climb itself: its breakpoints found by bisection to 1e-9 s
const climbPath = (f, dur) => {
  const dt = 0.001, eps = 1e-9, path = [[0, f(0)]]
  const moving = (t) => Math.abs(f(t + 1e-7) - f(t)) > 1e-12
  const bis = (a, b, test) => { for (let k = 0; k < 60; k++) { const m = (a + b) / 2; if (test(m)) b = m; else a = m } return b }
  for (let t = 0; t < dur; t += dt) {
    const a = moving(t), b = moving(t + dt)
    if (a !== b) {
      const x = bis(t, t + dt, (m) => moving(m) === b)
      path.push([r6(x), r6(f(x + eps * (b ? -1 : 1)))])
    }
  }
  path.push([r6(dur), r6(f(dur))])
  return path.map(([t, n]) => [t, Math.round(n * 1e6) / 1e6])
}

const sounds = {}
for (const [cue, spec] of Object.entries(SPEC)) {
  const c = CUES.cues[cue]
  if (!c || c.type !== 'sound') fail(`no sound cue \`${cue}\` on the cue sheet`)
  const s = scene(spec.scene)
  const t0 = s.eval(`at('${cue}')`)                    // the cue's start, on the scene's own clock
  const voices = []
  for (const p of spec.voices) {
    const where = [...t0.lines.map((n) => `${s.file}:${n}`)]
    const v = { voice: p.voice, unit: null, where }
    if (p.draw === 'slice') {
      const on = s.eval(p.on)
      where.push(...on.lines.map((n) => `${s.file}:${n}`), at(K_SL), at(K_ONSET), at(K_ONSETS), ...usesOf(s, p.on, /lit/))
      const rows = Array.from(s.ctx.L.SLICE.N)
      const spans = Array.from(on.v, (x) => Array.from(x))
      if (spans.length !== rows.length) fail(`${cue}: ${s.file} lights ${spans.length} notes on ${rows.length} beads (${where.join(', ')})`)
      v.unit = 'column'
      v.notes = spans.map(([a, b], i) => ({ row: rows[i], on: r6(a - t0.v), off: r6(b - t0.v) }))
    } else if (p.draw === 'chart') {
      const st = s.eval(p.start)
      const pl = s.lines.map(code).join('\n').match(/ch\.path\('(\w+)'\)/)
      if (!pl) fail(`${s.file} never asks the chart for its path (ch.path('<place>')): read the scene again`)
      const place = s.ctx.L.COLUMN.place(pl[1])
      const src = code(K_PATHOF.text).replace(/^\s*const pathOf = /, '')
      const pathOf = vm.runInContext(`(() => { const CH = L.CHART, CO = L.COLUMN; return ${src} })()`, s.ctx)
      v.unit = 'column'
      v.path = sirenRows(s, () => pathOf(pl[1]), (y) => (place.yF - y) / place.h).map(([t, n]) => [r6(t + st.v - t0.v), n])
      where.push(...st.lines.map((n) => `${s.file}:${n}`), ...usesOf(s, p.start), at(K_PATHOF), at(K_CH), at(K_SIREN))
    } else if (p.draw === 'hill') {
      const st = s.eval(p.start), j0 = s.eval(p.hill)
      const G = s.ctx.L.GUIDE
      v.unit = 'guide'
      v.path = sirenRows(s, () => G.hill(j0.v), (y) => (G.y(0) - y) / (G.y(0) - G.y(1))).map(([t, n]) => [r6(t + st.v - t0.v), n])
      where.push(...st.lines.map((n) => `${s.file}:${n}`), ...j0.lines.map((n) => `${s.file}:${n}`), ...usesOf(s, p.hill), at(K_HILLS), at(K_HILL), at(K_GY), at(K_CH), at(K_SIREN))
    } else if (p.draw === 'climb') {
      const st = s.eval(p.start)
      const G = s.ctx.L.GAUGE
      v.unit = 'column'
      v.path = climbPath((ts) => G.climb(ts).n, G.DUR).map(([t, n]) => [r6(t + st.v - t0.v), n])
      where.push(...st.lines.map((n) => `${s.file}:${n}`), ...usesOf(s, 'G.climb'), at(K_CLIMB), at(K_CLIMB_AT), at(K_STEP))
    } else if (p.draw === 'bands') {
      const on = s.eval(p.on)
      const B = s.ctx.L.BANDS
      // the light: on at ON[i], starting down at ON[i] + a and out over b (the scene's beads: lit)
      const li = s.lines.findIndex((l) => /beads: \(i\) =>.*lit: P\(t, ON\[i\], [\d.]+, 'none'\) \* \(1 - P\(t, ON\[i\] \+ [\d.]+, [\d.]+,/.test(code(l)))
      if (li < 0) fail(`${s.file}: the bands' beads are no longer lit by ON[i] (beads: (i) => ({ ..., lit })): read the scene again`)
      const [, down, out] = code(s.lines[li]).match(/P\(t, ON\[i\] \+ ([\d.]+), ([\d.]+),/)
      // the beads' pitch: L.BANDS.LO is MIDI on one axis for the six (each band 24 semitones, top to foot); the bead
      // sits where bands.js draws it, so its note is LO + (foot - y) / (px a semitone)
      const pxSemi = (B.foot(0) - B.foot(B.LO.length - 1)) / (B.LO[B.LO.length - 1] - B.LO[0])
      const yOf = vm.runInContext(`(i) => ${K_BEAD.text.match(/y: (B\.top\(i\) [-+] \d+)/)[1].replace(/\bB\./g, 'L.BANDS.')}`, s.ctx)
      v.unit = 'midi'
      v.notes = Array.from(on.v).map((a, i) => ({ row: r6(B.LO[i] + (B.foot(i) - yOf(i)) / pxSemi), on: r6(a - t0.v), off: r6(a + +down + +out - t0.v) }))
      v.light = { down: +down, out: +out, note: 'off is where the light is out: ON[i] + down + out' }
      where.push(...on.lines.map((n) => `${s.file}:${n}`), `${s.file}:${li + 1}`, at(K_LO), at(K_BAXIS), at(K_BEAD))
    } else fail(`${cue}: no reader for ${p.draw}`)
    v.where = [...new Set(where)]
    voices.push(v)
  }
  sounds[cue] = { sound: c.sound, scene: spec.scene, start: c.start, voices }
}
const missing = Object.entries(CUES.cues).filter(([k, c]) => c.type === 'sound' && !sounds[k]).map(([k]) => k)
if (missing.length) fail(`no picture rule for the sound cue(s) ${missing.join(' ')}: add each to SPEC with the scene that draws it`)

/* the trill's dashes: one stroke every 1 / rate s of the siren's own time, the lip trill's buzz */
const trill = { rate: CUES.L.CHART.TRILL.rate, where: at(K_TRILL) }

/* the title's five chimes, as s02-title hops its notes in (L.TITLE.CHIME) */
const title = { chime: [0, 1, 2, 3, 4].map((k) => r6(CUES.L.TITLE.CHIME(k) - CUES.L.cue('title'))) }
const ck = lineOf('assets/lib/lesson.js', /^\s*CHIME: \(k\) =>/)
title.where = at(ck)

const out = { units: { column: 'L.COLUMN lines n (n 0 the lowest)', guide: 'L.GUIDE lines j', midi: 'MIDI (L.BANDS.LO)' }, sounds, trill, title, sources }
if (process.argv.includes('--print')) {
  for (const [k, s] of Object.entries(sounds)) {
    for (const v of s.voices) {
      const body = v.notes ? v.notes.map((n) => `${n.row}@${n.on}-${n.off}`).join(' ') : v.path.map(([t, n]) => `${n}@${t}`).join(' -> ')
      console.log(`${k} (${s.scene}, ${s.start}) ${v.voice ?? 'no host'} [${v.unit}]: ${body}`)
      console.log(`    ${v.where.join(' ')}`)
    }
  }
  console.log('trill', JSON.stringify(trill))
  console.log('title', JSON.stringify(title))
} else {
  mkdirSync(ROOT + 'assets/audio', { recursive: true })
  writeFileSync(ROOT + 'assets/audio/kit-sound.json', JSON.stringify(out, null, 1) + '\n')
  console.log(`sound-kit: assets/audio/kit-sound.json (${Object.keys(sounds).length} sound cues from ${Object.keys(scenes).length} scenes; ${Object.keys(sources).length} files read)`)
}
