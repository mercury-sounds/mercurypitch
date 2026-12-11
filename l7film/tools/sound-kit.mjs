// The notes the picture draws for every sound, read out of the scenes and the film kit, so sound and
// picture are made from the same numbers (FACTS 82). Read-only: it loads the kit's own modules in node
// (no browser, no DOM), evaluates in each scene the very statements the scene times its lights with,
// and writes assets/audio/kit-sound.json for tools/mix.py, tools/sound-measure.py and tools/sync-check.py.
// Nothing here is typed from a document: a note comes from the chart line a scene lights for the sound
// (its rows, `L.tuneChart(..., { lines: { id: { rows } } })`, the kit's L.TUNE.LINES or L.TUNE.AULD, a
// scene's own row list, or the guide's rows and its "do =" labels), moved by the scene's own lift where
// the line is lifted; an onset and an end come from the scene's own statement for that light (its
// L.TUNE.onsets, its pairOn, its notes()), evaluated on the cue sheet (assets/cues.js).
//
//   node tools/sound-kit.mjs            writes assets/audio/kit-sound.json
//   node tools/sound-kit.mjs --print    prints every sound's notes as the picture draws them, writes nothing
//
// What it writes, per sound cue (`sounds`): its scene, its cue's start on the film clock, and its notes
// [{ voice, midi, on, off }] in seconds from the cue's start (`off` is where the scene starts the light
// down), each part with `where`: every file:line evaluated for it. tools/mix.py checks them against
// tools/facts-check.py's SOUNDS and stops on any difference, naming those lines. Also `title.chime`
// (L.TITLE.CHIME, the times s02 hops its notes in, from the 'title' cue) and `sources` (each file
// read, with its sha256).
//
// How a scene is read: every `const` statement of the scene file is indexed by the names it declares;
// a part's expression is evaluated after the statements it names, recursively (the shallowest
// declaration of a name wins), in a context holding the kit. A statement that no longer evaluates, or a
// line id or label the scene no longer has, stops the run with its file and line.
//
// Lesson 6 (tools/CHANGES.md, the sound step): rewritten. Lesson 5's read the contours, gauge, traces,
// tease and hops of its kit; none exist here.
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

// The chart's origin, as the kit documents it: "semitone row k (C4 = 0)" (assets/lib/tune.js)
const NOTE = /^([A-G])([♯#♭b]?)(-?\d)$/
const midiOf = (name) => {
  const m = name.match(NOTE)
  if (!m) fail(`cannot read the note "${name}"`)
  const pc = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[m[1]] + ({ '♯': 1, '#': 1, '♭': -1, b: -1 }[m[2]] ?? 0)
  return 12 * (Number(m[3]) + 1) + pc
}
const ORIGIN = lineOf('assets/lib/tune.js', /semitone row k \([A-G][♯#]?\d = 0\)/)
const C_ROW0 = midiOf(ORIGIN.text.match(/semitone row k \(([A-G][♯#]?\d) = 0\)/)[1])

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
  return [...new Set(t.match(/[A-Za-z_$][\w$]*/g) ?? [])]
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
  // a chart line's rows, as the scene's L.tuneChart call declares them: 'C' (a kit line), [..] or an expression
  s.rows = (id) => {
    const re = new RegExp(`(?:[{,]\\s*)${id}: \\{ rows: ('[^']+'|\\[[^\\]]*\\]|[A-Za-z_$][\\w$.]*)`)
    const i = lines.findIndex((l) => re.test(code(l)))
    if (i < 0) fail(`${file} declares no chart line \`${id}\` with its rows: read the scene again`)
    const src = code(lines[i]).match(re)[1]
    const where = [`${file}:${i + 1}`]
    if (src.startsWith("'")) {
      const key = src.slice(1, -1)
      const k = lineOf('assets/lib/tune.js', new RegExp(`(^|[\\s{,])${key}: \\[`))
      where.push(`${k.file}:${k.line}`)
      return { rows: Array.from(ctx.L.TUNE.LINES[key]), where }
    }
    const r = s.eval(src)
    return { rows: Array.from(r.v), where: [...where, ...r.lines.map((n) => `${file}:${n}`)] }
  }
  scenes[sid] = s
  return s
}

/* ---------------------------------------------------------------- the guide's starting notes */
// 'do = D3 · Merc' and its kin (assets/lib/guide.js): version 0 the first (mercA, taviA), 1 the second
const guideDo = (voice, version) => {
  const name = `${voice === 'merc' ? 'merc' : 'tavi'}${version ? 'B' : 'A'}`
  const k = lineOf('assets/lib/guide.js', new RegExp(`\\b${name} = mk\\('do = ([A-G][♯#♭]?\\d) · `))
  const label = k.text.match(new RegExp(`\\b${name} = mk\\('do = ([A-G][♯#♭]?\\d) · `))[1]
  return { do: midiOf(label), label, where: `${k.file}:${k.line}` }
}

/* ---------------------------------------------------------------- what each sound's light is, scene by scene */
// on: the scene's own [[on, off], ...] for the sound's lights; line: the chart line lit (beads: which of
// its beads, in order); dy: the line's lift in rows at a scene time, where the scene lifts it; guide: the
// guide's path and its "do" label (version 0 from D, 1 from F); voices: who sings each note
const SPEC = {
  'line-c': { scene: 's01-cold-open', parts: [{ on: 'ON_C', line: 'line', dy: '(t) => TU.lift(t, LIFT_SPEC).dy' }] },
  'line-fs': { scene: 's01-cold-open', parts: [{ on: 'ON_FS', line: 'line', dy: '(t) => TU.lift(t, LIFT_SPEC).dy' }] },
  shape: { scene: 's05-shape', parts: [{ on: 'T.onsets(SHAPE)', line: 'C' }] },
  'lines-c': { scene: 's06-far', parts: [{ on: 'on1', line: 'C' }, { on: 'on2', line: 'l2' }] },
  fifth: { scene: 's06-far', parts: [{ on: 'fifth', line: 'C', beads: [1, 2] }] },
  tone: { scene: 's06-far', parts: [{ on: 'tone', line: 'C', beads: [5, 6] }] },
  semitone: { scene: 's06-far', parts: [{ on: 'semit', line: 'l2', beads: [1, 2] }] },
  'line-e': { scene: 's07-slide', parts: [{ on: 'onE', line: 'line', dy: '(t) => T.lifts(t, LIFTS).dy' }] },
  'line-a': { scene: 's07-slide', parts: [{ on: 'onA', line: 'line', dy: '(t) => T.lifts(t, LIFTS).dy' }] },
  compare: { scene: 's08-swap', parts: [{ on: 'onTune', line: 'C' }, { on: 'onSwap', line: 'sw' }] },
  swapped: { scene: 's08-swap', parts: [{ on: 'onAlone', line: 'sw' }] },
  'fifth-2': { scene: 's09-names', parts: [{ on: 'fifth2', line: 'C', beads: [1, 2] }] },
  auld: { scene: 's09-names', parts: [{ on: 'auldOn', line: 'auld' }] },
  'fourth-fifth': { scene: 's09-names', parts: [{ on: 'fourth', line: 'auld', beads: [0, 1] }, { on: 'fifth', line: 'fifth' }] },
  octave: { scene: 's09-names', parts: [{ on: 'octOn', line: 'oct', voices: ['merc', 'tavi'] }] },
  'sing-d': { scene: 's11-your-turn', parts: [{ on: 'singD', guide: 0, voice: 'merc' }, { on: 'singD', guide: 0, voice: 'tavi' }] },
  'count-d': { scene: 's11-your-turn', parts: [{ on: '[[COUNT_D, COUNT_D + DO_LEN]]', guide: 0, beads: [0], voice: 'merc' }, { on: '[[COUNT_D, COUNT_D + DO_LEN]]', guide: 0, beads: [0], voice: 'tavi' }] },
  'sing-f': { scene: 's11-your-turn', parts: [{ on: 'singF', guide: 1, voice: 'merc' }, { on: 'singF', guide: 1, voice: 'tavi' }] },
  'count-f': { scene: 's11-your-turn', parts: [{ on: '[[COUNT_F, COUNT_F + DO_LEN]]', guide: 1, beads: [0], voice: 'merc' }, { on: '[[COUNT_F, COUNT_F + DO_LEN]]', guide: 1, beads: [0], voice: 'tavi' }] },
  'fourth-q': { scene: 's12-recap', parts: [{ on: 'pairOn', line: 'p2' }] },
  'swapped-q': { scene: 's12-recap', parts: [{ on: 'swOn', line: 'sw' }] },
}

const CUES = (() => {
  const ctx = kitContext()
  return { cues: ctx.CUES.cues, scenes: ctx.SCENES, L: ctx.L }
})()
const r6 = (x) => +x.toFixed(6)

const sounds = {}
for (const [cue, spec] of Object.entries(SPEC)) {
  const c = CUES.cues[cue]
  if (!c || c.type !== 'sound') fail(`no sound cue \`${cue}\` on the cue sheet`)
  const s = scene(spec.scene)
  const t0 = c.start - CUES.scenes[spec.scene].start            // the cue's start on the scene's clock
  const notes = [], parts = []
  for (const p of spec.parts) {
    const on = s.eval(p.on)
    const where = { on: on.lines.map((n) => `${s.file}:${n}`), rows: [] }
    if (/\.onsets\(/.test(p.on) || on.lines.some((n) => /\.onsets\(/.test(s.lines[n - 1]))) {
      const k = lineOf('assets/lib/tune.js', /^\s*onsets: /)
      where.on.push(`${k.file}:${k.line}`)
    }
    let rows, base
    if (p.guide !== undefined) {
      const k = lineOf('assets/lib/guide.js', /^\s*PATH: \{.*rows: \[/)
      rows = Array.from(s.ctx.L.GUIDE.PATH.rows)
      const d = guideDo(p.voice, p.guide)
      base = d.do
      where.rows.push(`${k.file}:${k.line}`, d.where)
    } else {
      const r = s.rows(p.line)
      rows = r.rows
      base = C_ROW0
      where.rows.push(...r.where, `${ORIGIN.file}:${ORIGIN.line}`)
    }
    if (p.beads) rows = p.beads.map((b) => rows[b])
    const spans = Array.from(on.v, (x) => Array.from(x))
    if (spans.length !== rows.length) {
      fail(`${cue}: ${s.file} lights ${spans.length} notes (${where.on.join(', ')}) on a line of ${rows.length} beads (${where.rows.join(', ')})`)
    }
    let dy = null
    if (p.dy) {
      const f = s.eval(p.dy)
      dy = f.v
      where.rows.push(...f.lines.map((n) => `${s.file}:${n}`))
    }
    spans.forEach(([a, b], i) => {
      let lift = 0
      if (dy) {
        // the line must stand on whole rows for the whole note: a light on a moving line is no note
        const ds = [a, (a + b) / 2, b - 1e-3].map((t) => dy(t))
        lift = Math.round(ds[0])
        if (ds.some((d) => Math.abs(d - lift) > 1e-3)) {
          fail(`${cue}: note ${i + 1} is lit while its line is moving (lift ${ds.map((d) => d.toFixed(3)).join(', ')} rows; ${where.rows.join(', ')})`)
        }
      }
      const voice = p.voices ? p.voices[i] : p.voice ?? 'merc'
      notes.push({ voice, midi: base + rows[i] + lift, on: r6(a - t0), off: r6(b - t0), part: parts.length })
    })
    where.on = [...new Set(where.on)]
    where.rows = [...new Set(where.rows)]
    parts.push({ expr: p.on, line: p.line ?? null, guide: p.guide ?? null, where })
  }
  sounds[cue] = { sound: c.sound, scene: spec.scene, start: c.start, notes, parts }
}
const missing = Object.entries(CUES.cues).filter(([k, c]) => c.type === 'sound' && !sounds[k]).map(([k]) => k)
if (missing.length) fail(`no picture rule for the sound cue(s) ${missing.join(' ')}: add each to SPEC with the scene that draws it`)

/* the title's five chimes, as s02-title hops its notes in (L.TITLE.CHIME) */
const title = { chime: [0, 1, 2, 3, 4].map((k) => r6(CUES.L.TITLE.CHIME(k) - CUES.L.cue('title'))) }
const ck = lineOf('assets/lib/lesson.js', /^\s*CHIME: \(k\) =>/)
title.where = `${ck.file}:${ck.line}`

const out = { origin: { note: C_ROW0, where: `${ORIGIN.file}:${ORIGIN.line}` }, sounds, title, sources }
if (process.argv.includes('--print')) {
  const NAMES = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B']
  const nm = (m) => NAMES[m % 12] + (Math.floor(m / 12) - 1)
  for (const [k, s] of Object.entries(sounds)) {
    console.log(`${k} (${s.scene}, ${s.start}): ` + s.notes.map((n) => `${n.voice[0]}:${nm(n.midi)} ${n.on}-${n.off}`).join(', '))
    for (const p of s.parts) console.log(`    ${p.expr}: on ${p.where.on.join(' ')}; rows ${p.where.rows.join(' ')}`)
  }
  console.log('title', JSON.stringify(title))
} else {
  mkdirSync(ROOT + 'assets/audio', { recursive: true })
  writeFileSync(ROOT + 'assets/audio/kit-sound.json', JSON.stringify(out, null, 1) + '\n')
  console.log(`sound-kit: assets/audio/kit-sound.json (${Object.keys(sounds).length} sound cues from ${Object.keys(scenes).length} scenes; ${Object.keys(sources).length} files read)`)
}
