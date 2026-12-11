// Find Your Pitch, Lesson 7 kit: the clock, the room and the small shared drawings. window.L.
// Lesson 6's lesson.js (l6film/assets/lib/lesson.js, as its kit pass left it) with the same names and signatures.
// Lesson 7 changed three things, each marked "Lesson 7" below:
//   L.show(el, a)        an element's alpha, and out of the paint (visibility: hidden) while it is 0 (KIT-HYGIENE 11:
//                        a faded thing must not stay in Chromium's raster, or a frame depends on the frames before it)
//   L.noteBead(parent, { r }) -> { g, draw({ x, y, r, a, color, lit, ring, scale, sx, sy }) }   the film's one note:
//                        chrome, or amber while a host sings it (lit: amber fill and a halo 12 px past its edge),
//                        or parked as a hollow ring (the siren's head before it sweeps)
//   L.room               its back, far, under and near layers are each in a compositing layer of their own from
//                        the first frame (will-change: opacity), so their soft gradients render the same by any
//                        seek order
//   L.TITLE              this film's title: its two lines, the note's flight in from the cold open's first bead
//                        (L.TITLE.arrive, S1 to S2) and back out to the column (L.TITLE.flight, S2 to S3), both from
//                        film time, and L.TITLE.build(room) for S2 (no field: Lesson 6's pass into a bead is not
//                        this film's)
// The header below is Lesson 6's, kept for everything it still describes (its L.TITLE paragraph is superseded by
// the comment over L.TITLE in the code).
//
// Find Your Pitch, Lesson 6 kit: the clock, the room and the small shared drawings. window.L.
// Carried from Lesson 5's kit (l5film/assets/lib/lesson.js, as it ended after its critic rounds) with the
// same names and signatures; what Lesson 6 changed is marked "Lesson 6" below (DECISIONS 130 onward).
// Load order: assets/lib/scripts.txt (GSAP, the cues and the scenes first).
//
// The clock part is step 1's, unchanged: cue and word times from assets/cues.js (window.CUES,
// written by tools/cues.py) and the scene table from assets/scenes.js (window.SCENES,
// tools/gen-root.py).
//
//   L.scene(sid)                         { start, end, title } on the film clock
//   L.dur(sid)                           the scene's length (its root data-duration)
//   L.at(sid, cue, edge, off)            scene time of a cue's 'start' (default) or 'end', plus off
//                                        seconds: at('b9'), at('b9', 'end', -0.2)
//   L.word(sid, line, which, edge, off)  scene time of a word in a line: which is an index (word 14),
//                                        a phrase from the line ('black key', its first word; 'end'
//                                        gives the phrase's last word's end), or a phrase with '#n'
//                                        for its n-th occurrence ('tone#2'). Case and punctuation
//                                        are ignored.
//   L.cue(cue, edge, off)                the same as L.at in FILM time (no scene): for a curve that
//                                        crosses a cut and is drawn from film time on both sides
//   L.clock(tl, D, draw)                 runs draw(t) on every seek of the scene's paused timeline,
//                                        t in scene seconds, 0 to D
//
// In a scene, every time is one of these, or 0 (the cut) or D (the scene's end): never a typed
// second (tools/clock-lint.py). A cue or phrase that does not exist throws, so a re-voice that
// drops a word fails loudly instead of drawing at the wrong time.
//
// The rest, rebuilt for Lesson 5 from Lesson 4's calls (its kit was lost with its project; what
// could not be known is chosen and recorded in DECISIONS 132 onward):
//
//   L.C                  the palette (STORYBOARD § Codes): ground ink ink2 chrome blue orange aqua gold
//                        amber violet mint, and brandViolet (the room's glow only)
//   L.FONT               the families: serif, outfit, inter, mono, music
//   L.clamp(x, a=0, b=1) L.lerp(a, b, u) L.smooth(e0, e1, x) (smoothstep)
//   L.ease(name)         GSAP's own curve as a function of 0..1 ('none' is linear)
//   L.easeOut(u)         power2.out          L.easeInOut(u)  power2.inOut
//   L.rng(seed)          a seeded generator (mulberry32): r() in [0, 1). Never Math.random.
//   L.afterFonts(fn)     runs fn now and again once the document's fonts are loaded (measure type)
//   L.el(tag, attrs, parent)    an HTML element; attrs.style may be a string or an object
//   L.svg(tag, attrs, parent)   an SVG element; attrs.text sets its text, attrs.href its href
//   L.stage(layer)       a new full-frame SVG (1920 x 1080, overflow visible) in a layer
//   L.stageOf(layer)     the layer's first SVG, made if it has none
//   L.f2(v)              a number with two decimals, for attributes
//
//   L.room(root, { floor = false, glows = true, staves = true, bokeh = true, vignette = true, bokehHold = [] })
//       Lessons 1, 2 and 4's room in the scene's root div. Layers, back to front:
//         back     the ground and its three soft glows (blue top left, violet top right, aqua low
//                  left); screen space, never moved
//         far      the faint five-line staves (`room.staves`), the camera's far layer (k 0.25)
//         under    the soft chrome bokeh (`room.bokeh`), moved as the near layer (k 1.6) but under
//                  the diagram, so every mark covers it (Lesson 4 DECISIONS 100)
//         floorLayer the floor, y 840, full width (`room.floor`): screen space, with the hosts, never
//                  on a parting layer (HANDOFFS § Shared formulas, board v3 item 6)
//         mid      the world (k 1): drawings and world labels
//         near     the dust (k 1.6): draw it with L.filmDust from film time
//         top      screen space: the hosts (L.mercGate) and anything that must not move with the camera
//         vignette a soft darkening of the corners
//         hud      frame-fixed type: kickers, cards, pills, the care block (never scaled)
//       `floor` true shows the floor (whenever a host is on screen); room.setFloor(a) fades it.
//       L.frameRig moves far, under, mid and near and lifts the bokeh and staves while they slide.
//       Do not set the opacity of room.bokeh or room.staves (the rig does), nor hide room.near.
//       bokehHold: indices into L.ROOM.BOKEH whose discs keep their rest alpha while the rig lifts the rest (the
//       kit pass, LEAD-ANSWERS 164, 168, 170: S11 holds 19, which sat behind the hill's apex and flared there on
//       push 1, 341.39 to 341.79). The rig calls room.holdBokeh() after each lift; frames at rest do not change.
//   L.BOKEH_LIFT, L.STAVE_LIFT   how much brighter than at rest the bokeh (5) and staves (4) are
//                                drawn; at rest they show at 1 / LIFT (Lesson 4 DECISIONS 93). Set once for the
//                                whole film at integration (DECISIONS 200; were 3 and 2.5): at 3 the layers
//                                parted only with the shadows lifted, so S1's pull and S10's and S12's pushes
//                                read as zooms; at rest nothing changes
//   L.filmDust(layer, { n = 200, seed = 7 }) -> draw(T)
//       the near layer's dust motes, T in FILM time (L.scene(SID).start + t), so every scene meets
//       the same motes at a cut; spread over x -900 to 2800, y -700 to 1400, so no framing from
//       F-hook (0.71) to F-bead (2.2) leaves an edge bare (26 motes a frame's area, Lesson 2's)
//   L.field(svg, id) -> { disc, draw({ x, y, r, a, T, soft, dither = 1 }) }
//       the full-frame chrome field of the cut into the title (HANDOFFS § The cuts, S1 to S2): chrome
//       over the ground at Lesson 2's 75 % at the centre falling to 35 % at the corners, times L.FIELD.level
//       (0.23: Lesson 6, LEAD-ANSWERS 92, so the frame's mean luma peaks about 40, no grey flash; Lesson 2's
//       was 113 to 122), with the room's vignette hidden under it: fade room.vignette out as it fills the frame and back as it
//       shrinks, as Lesson 4's s02 did), breathing 2 % from film time T on two periods (1.3 s and
//       0.29 s, so no 0.2 s of it is still), with a fine grain stepped every frame (3.5 %, no banding); a smaller
//       r is the same field as a soft-edged disc (Lesson 4's fieldDisc). Draw it in a screen-space
//       layer (room.top), x, y and r in screen px (cam.map and cam.scale for a world bead)
//
//   L.bead(parent, { r = 22, color = chrome }) -> { g, body, core, halo, r, setColor(c) }
//       a glossy bead centred at (0, 0) in g: place it with g's transform (L.bead4.place); its
//       squash scales `body` about its foot
//   L.bead4.place(bead, { x, y, a, scale, sx, sy })   null hides it
//   L.bead4.squash(t, t0)   [sx, sy] of a landing squash from t0 (0.25 s)
//   L.glowPath(parent, { color, width = 4, glow = 10, glowA = 0.2 }) -> { g, path, glowPath, set(d) }
//       a stroke over a soft wider copy of itself (Merc's amber line: width 4, glow 10 at 20 %)
//
//   The title's staff (S2, Lesson 4's s02 adapted):
//   L.step(name)         a note's staff step above E4 (the treble staff's bottom line): A3 -4, E4 0,
//                        A4 3, C#5 5, E5 7
//   L.staff(parent, { yb = 696, s = 28, x0 = -120, x1 = 2040, id }) -> { g, lines, draw(disp, a) }
//                        five living lines (the spectrum gradient, a soft glow), y = yb - i s plus
//                        disp(x, i): the scene's own displacement (L.TITLE.disp is the title's)
//   L.note(parent, { x, yb, k, s, color, ink }) -> { g, body, head, stem }   a quarter note at step k
//   L.clef(parent, { x, yb, s, fill })       a treble clef (Noto Music)
//   L.sharp(parent, { x, y, s, fill })       a sharp (Noto Music)
//   L.TITLE              the title's numbers and its curves, from film time (HANDOFFS § Carried, § The
//                        cuts S2 to S3): .YB 696, .S 28, .REST [1060, 640], .NOTE_X, .CHIME(k) (film time
//                        of chime k from the 'title' cue), .zoom(T), .zmap(x, y, T), .disp(x, T),
//                        .flight(T) -> { x, y, r, u, landed } the bead's flight to the tune's first place
//                        (null before it lifts). Lesson 6: re-aimed (HANDOFFS § The cuts, S2 to S3): it
//                        lifts at `title` + 2.72 (board 43.42), a cubic from the rest (z-mapped) through
//                        (1060, 300) and (560, 480) to (330, 700), sine.out, landing 1.0 s later (44.42),
//                        growing from the title bead's r 22 (z-mapped) to the first bead's r 30 (the chart's
//                        r 20 at F-start's 1.5) over its last 0.3 s, power2.in; chrome all the way (no amber:
//                        the bead is a note of the tune, chrome until it sounds). .LAND [330, 700], .R_LAND 30
//   L.TITLE.build(room) -> { staff, notes, layer, type, field, bead, typeA(T), typeDy(T), noteAt(T, k), draw(T) }
//                        S2's whole draw from film time (LEAD-ANSWERS 72): the five notes hop in on their chimes,
//                        ride the staff and bob 8 px on a 1.2 s cycle; the type in at TYPE_IN (0.6 s) in a
//                        composited layer; from EXIT the type and the notes leave up 60 px (power3.in) over 0.34 s
//                        with LINEAR alpha; the staff fades from LIFT (L.TITLE.staffA); the field closes into the
//                        bead and the bead flies (flight). The scene draws its camera, dust and the chart's rows
;(function () {
  const L = (window.L = window.L || {})
  const cues = () => {
    if (!window.CUES) throw new Error('lesson.js: window.CUES is missing (load assets/cues.js first)')
    return window.CUES.cues
  }
  L.scene = (sid) => {
    const s = window.SCENES && window.SCENES[sid]
    if (!s) throw new Error(`lesson.js: no scene ${sid} in assets/scenes.js`)
    return s
  }
  L.dur = (sid) => {
    const s = L.scene(sid)
    return Math.round((s.end - s.start) * 1000) / 1000
  }
  const cue = (id) => {
    const c = cues()[id]
    if (!c) throw new Error(`lesson.js: no cue ${id} in cues.json`)
    return c
  }
  L.at = (sid, id, edge = 'start', off = 0) => {
    const c = cue(id)
    if (edge !== 'start' && edge !== 'end') throw new Error(`lesson.js: at(${id}): edge is 'start' or 'end'`)
    return c[edge] + off - L.scene(sid).start
  }
  L.cue = (id, edge = 'start', off = 0) => {
    const c = cue(id)
    if (edge !== 'start' && edge !== 'end') throw new Error(`lesson.js: cue(${id}): edge is 'start' or 'end'`)
    return c[edge] + off
  }
  const norm = (w) => w.toLowerCase().replace(/[^a-z0-9'’]/g, '').replace(/’/g, "'")
  // [first index, last index] of a word or phrase in a line
  L.wordIndex = (line, which) => {
    const c = cue(line)
    if (!c.words) throw new Error(`lesson.js: ${line} is not a line`)
    if (typeof which === 'number') {
      if (which < 0 || which >= c.words.length) throw new Error(`lesson.js: ${line} has no word ${which}`)
      return [which, which]
    }
    let n = 1
    let phrase = String(which)
    const m = phrase.match(/^(.*)#(\d+)$/)
    if (m) {
      phrase = m[1]
      n = Number(m[2])
    }
    const want = phrase.split(/\s+/).map(norm).filter(Boolean)
    const have = c.words.map((w) => norm(w[0]))
    for (let i = 0, seen = 0; i + want.length <= have.length; i++) {
      if (want.every((w, k) => have[i + k] === w) && ++seen === n) return [i, i + want.length - 1]
    }
    throw new Error(`lesson.js: ${line} does not say "${which}"`)
  }
  L.word = (sid, line, which, edge = 'start', off = 0) => {
    const [a, b] = L.wordIndex(line, which)
    const w = cue(line).words
    if (edge !== 'start' && edge !== 'end') throw new Error(`lesson.js: word(${line}): edge is 'start' or 'end'`)
    return (edge === 'start' ? w[a][1] : w[b][2]) + off - L.scene(sid).start
  }
  L.clock = (tl, D, draw) => {
    const st = { t: 0 }
    tl.to(st, { t: D, duration: D, ease: 'none', onUpdate: () => draw(st.t) }, 0)
    draw(0)
    return tl
  }

  /* ================================================================ the rest of the kit */

  L.C = {
    ground: '#0d1117', ink: '#e6edf3', ink2: '#a8b3bf', chrome: '#c3ccd6', blue: '#58a6ff', orange: '#ff7448',
    aqua: '#2dd4bf', gold: '#ffd84d', amber: '#f59e0b', violet: '#a78bfa', mint: '#80ffca', brandViolet: '#bc8cff',
  }
  L.FONT = { serif: "'Instrument Serif'", outfit: "'Outfit'", inter: "'Inter'", mono: "'JetBrains Mono'", music: "'Noto Music'" }

  L.clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x))
  L.lerp = (a, b, u) => a + (b - a) * u
  L.smooth = (e0, e1, x) => {
    const u = L.clamp((x - e0) / (e1 - e0))
    return u * u * (3 - 2 * u)
  }
  L.f2 = (v) => (Math.round(v * 100) / 100).toFixed(2)
  const EASES = {}
  L.ease = (name = 'none') => {
    if (typeof name === 'function') return name
    if (!name || name === 'none' || name === 'linear') return (u) => u
    if (!EASES[name]) EASES[name] = gsap.parseEase(name)
    return EASES[name]
  }
  L.easeOut = (u) => L.ease('power2.out')(L.clamp(u))
  L.easeInOut = (u) => L.ease('power2.inOut')(L.clamp(u))

  // mulberry32: deterministic, so every frame renders the same every time
  L.rng = (seed = 1) => {
    let a = seed >>> 0
    return () => {
      a = (a + 0x6d2b79f5) >>> 0
      let t = a
      t = Math.imul(t ^ (t >>> 15), t | 1)
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61)
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296
    }
  }

  L.afterFonts = (fn) => {
    try { fn() } catch (e) { /* measured again once the fonts are in */ }
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => fn())
  }

  const SVGNS = 'http://www.w3.org/2000/svg'
  L.svg = (tag, attrs = {}, parent = null) => {
    const el = document.createElementNS(SVGNS, tag)
    for (const [k, v] of Object.entries(attrs)) {
      if (v == null) continue
      if (k === 'text') el.textContent = v
      else el.setAttribute(k, v)
    }
    if (parent) parent.appendChild(el)
    return el
  }
  L.el = (tag, attrs = {}, parent = null) => {
    const el = document.createElement(tag)
    for (const [k, v] of Object.entries(attrs)) {
      if (v == null) continue
      if (k === 'style' && typeof v === 'object') Object.assign(el.style, v)
      else if (k === 'text') el.textContent = v
      else el.setAttribute(k, v)
    }
    if (parent) parent.appendChild(el)
    return el
  }
  L.stage = (layer) => {
    const svg = L.svg('svg', { width: 1920, height: 1080, viewBox: '0 0 1920 1080', 'data-layout-allow-overflow': '' }, layer)
    Object.assign(svg.style, { position: 'absolute', left: '0', top: '0', overflow: 'visible' })
    return svg
  }
  L.stageOf = (layer) => {
    for (const c of layer.children) if (c.tagName && c.tagName.toLowerCase() === 'svg') return c
    return L.stage(layer)
  }
  let uid = 0
  L.uid = (p = 'k') => `kit-${p}-${++uid}`

  /* ---------------------------------------------------------------- the room */
  L.BOKEH_LIFT = 5
  L.STAVE_LIFT = 4
  // The three glows (DECISIONS 132): soft radial gradients over the ground, screen space.
  const GLOWS = [
    { x: 260, y: 150, r: 900, rgb: '88,166,255', a: 0.085 },     // blue, top left
    { x: 1680, y: 130, r: 820, rgb: '188,140,255', a: 0.07 },    // violet (the brand's), top right
    { x: 300, y: 1000, r: 760, rgb: '45,212,191', a: 0.055 },    // aqua, low left
  ]
  // The staves (DECISIONS 133): five lines 22 px apart, 2 px, chrome at 3.5 % at rest; centres in the far
  // layer's own pixels; a mask fades them out from y 780 to 830, so they never run under the floor
  const STAVES = { centres: [-250, -10, 230, 470, 710], gap: 22, x0: -1400, x1: 3300, a: 0.035, fade: [780, 830] }
  // The bokeh (DECISIONS 134, Lesson 4 DECISIONS 89 and 100): 21 soft chrome discs, 12 large on F0's outer
  // ring, 9 small over the middle the close framings look at, seeded
  const BOKEH = (() => {
    const r = L.rng(89)
    const out = []
    for (let i = 0; i < 12; i++) {
      const ang = (i / 12) * Math.PI * 2 + 0.35 * (r() - 0.5)
      const rr = 0.92 + 0.16 * r()
      out.push({ x: 960 + 1000 * rr * Math.cos(ang), y: 540 + 590 * rr * Math.sin(ang), r: 50 + 70 * r(), a: 0.035 + 0.023 * r() })
    }
    for (let i = 0; i < 9; i++) out.push({ x: 400 + 1120 * r(), y: 360 + 420 * r(), r: 16 + 12 * r(), a: 0.04 + 0.02 * r() })
    return out
  })()
  L.ROOM = { GLOWS, STAVES, BOKEH, FLOOR_Y: 840 }

  L.room = (root, { floor = false, glows = true, staves = true, bokeh = true, vignette = true, bokehHold = [] } = {}) => {
    root.style.background = L.C.ground
    const layer = (name) => {
      const d = L.el('div', { class: 'layer ' + name, 'data-layout-allow-overflow': '' }, root)
      Object.assign(d.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px', pointerEvents: 'none' })
      return d
    }
    const back = layer('back')
    // Lesson 7 (seek order; lab/kit-probe/SEEK.md): the room's soft layers (the glows, the staves, the bokeh, the
    // dust) are each in a compositing layer of their own from the first frame. Chromium puts a layer there the first
    // time anything fades or moves over it and then leaves it there, and a soft gradient blends a level or two
    // differently from inside one: so a frame differed, over a bokeh disc or the whole frame, by which frames were
    // rendered before it. Asked for from the start, every frame is the same by any order
    back.style.willChange = 'opacity'
    if (glows) {
      for (const g of GLOWS) {
        L.el('div', { 'data-layout-allow-overflow': '', style: { position: 'absolute', left: g.x - g.r + 'px', top: g.y - g.r + 'px', width: 2 * g.r + 'px', height: 2 * g.r + 'px', borderRadius: '50%', background: `radial-gradient(closest-side, rgba(${g.rgb},${g.a}), rgba(${g.rgb},${(g.a * 0.35).toFixed(4)}) 55%, rgba(${g.rgb},0) 100%)` } }, back)
      }
    }
    const far = layer('far')
    const under = layer('under')
    far.style.willChange = 'opacity'; under.style.willChange = 'opacity'
    const floorLayer = layer('floor-layer')
    const mid = layer('mid')
    const near = layer('near')
    near.style.willChange = 'opacity'
    const top = layer('top')
    const vig = layer('vignette')
    const hud = layer('hud')
    if (vignette) vig.style.background = 'radial-gradient(ellipse 78% 74% at 50% 46%, rgba(13,17,23,0) 62%, rgba(4,6,9,0.34) 100%)'

    // the staves, drawn at STAVE_LIFT times their alpha and shown at 1 / LIFT at rest
    let stavesEl = null
    if (staves) {
      const svg = L.stage(far)
      stavesEl = L.svg('g', { class: 'staves' }, svg)
      const id = L.uid('staves')
      const defs = L.svg('defs', {}, svg)
      const grad = L.svg('linearGradient', { id: id + '-g', gradientUnits: 'userSpaceOnUse', x1: 0, y1: STAVES.fade[0], x2: 0, y2: STAVES.fade[1] }, defs)
      L.svg('stop', { offset: 0, 'stop-color': '#fff' }, grad)
      L.svg('stop', { offset: 1, 'stop-color': '#000' }, grad)
      const mask = L.svg('mask', { id: id + '-m', maskUnits: 'userSpaceOnUse', x: -4000, y: -4000, width: 10000, height: 10000 }, defs)
      L.svg('rect', { x: -4000, y: -4000, width: 10000, height: 10000, fill: `url(#${id}-g)` }, mask)
      const g = L.svg('g', { mask: `url(#${id}-m)` }, stavesEl)
      for (const c of STAVES.centres) {
        for (let i = -2; i <= 2; i++) {
          L.svg('rect', { x: STAVES.x0, y: c + i * STAVES.gap - 1, width: STAVES.x1 - STAVES.x0, height: 2, fill: L.C.chrome, 'fill-opacity': (STAVES.a * L.STAVE_LIFT).toFixed(4) }, g)
        }
      }
      stavesEl.style.opacity = (1 / L.STAVE_LIFT).toFixed(4)
    }
    // the bokeh, drawn at BOKEH_LIFT times its alpha and shown at 1 / LIFT at rest
    let bokehEl = null
    const held = []
    if (bokeh) {
      const svg = L.stage(under)
      bokehEl = L.svg('g', { class: 'bokeh' }, svg)
      const defs = L.svg('defs', {}, svg)
      BOKEH.forEach((b, i) => {
        const id = L.uid('bokeh')
        const gr = L.svg('radialGradient', { id }, defs)
        const a = Math.min(1, b.a * L.BOKEH_LIFT)
        L.svg('stop', { offset: 0, 'stop-color': L.C.chrome, 'stop-opacity': a.toFixed(4) }, gr)
        L.svg('stop', { offset: 0.62, 'stop-color': L.C.chrome, 'stop-opacity': (a * 0.8).toFixed(4) }, gr)
        L.svg('stop', { offset: 1, 'stop-color': L.C.chrome, 'stop-opacity': 0 }, gr)
        const c = L.svg('circle', { cx: b.x.toFixed(1), cy: b.y.toFixed(1), r: b.r.toFixed(1), fill: `url(#${id})` }, bokehEl)
        if (bokehHold.includes(i)) held.push(c)
      })
      bokehEl.style.opacity = (1 / L.BOKEH_LIFT).toFixed(4)
    }
    // the floor: a faint horizon at y 840, full width, and a cool sheen under it (DECISIONS 135)
    const floorEl = L.el('div', { class: 'floor', 'data-layout-allow-overflow': '' }, floorLayer)
    Object.assign(floorEl.style, {
      position: 'absolute', left: '0', top: L.ROOM.FLOOR_Y + 'px', width: '1920px', height: '240px',
      background: 'linear-gradient(180deg, rgba(120,150,190,0.085) 0px, rgba(120,150,190,0.03) 70px, rgba(13,17,23,0) 170px)',
      borderTop: '1px solid rgba(195,204,214,0.14)',
      webkitMaskImage: 'linear-gradient(90deg, transparent 0%, #000 9%, #000 91%, transparent 100%)',
      maskImage: 'linear-gradient(90deg, transparent 0%, #000 9%, #000 91%, transparent 100%)',
      opacity: floor ? '1' : '0',
    })
    const room = { root, back, far, under, floorLayer, mid, near, top, vignette: vig, hud, staves: stavesEl, bokeh: bokehEl, floor: floorEl }
    room.setFloor = (a) => { floorEl.style.opacity = L.clamp(a).toFixed(3) }
    // a held disc shows at its rest alpha whatever the layer's lift: its own opacity is (1 / LIFT) / the layer's
    room.holdBokeh = () => {
      if (!held.length) return
      const k = Math.min(1, 1 / L.BOKEH_LIFT / (parseFloat(bokehEl.style.opacity) || 1))
      for (const c of held) { if (k > 0.9999) c.removeAttribute('opacity'); else c.setAttribute('opacity', k.toFixed(4)) }
    }
    return room
  }

  L.filmDust = (layer, { n = 200, seed = 7, x0 = -900, y0 = -700, w = 3700, h = 2100 } = {}) => {
    const svg = L.stage(layer)
    const r = L.rng(seed)
    const motes = []
    for (let i = 0; i < n; i++) {
      const m = { x: r() * w, y: r() * h, s: 0.8 + r() * 2.2, vx: (r() - 0.5) * 14, vy: -4 - r() * 10, ph: r() * 6.28 }
      m.el = L.svg('circle', { r: m.s.toFixed(2), fill: 'rgba(195,204,214,0.5)', opacity: 0 }, svg)
      motes.push(m)
    }
    return (T) => {
      for (const m of motes) {
        m.el.setAttribute('cx', (((m.x + m.vx * T) % w + w) % w + x0).toFixed(1))
        m.el.setAttribute('cy', (((m.y + m.vy * T) % h + h) % h + y0).toFixed(1))
        m.el.setAttribute('opacity', (0.18 + 0.22 * (0.5 + 0.5 * Math.sin(m.ph + T * 0.9))).toFixed(3))
      }
    }
  }
  L.dust = L.filmDust

  // Lesson 7 (KIT-HYGIENE 11): alpha, and out of the paint while it is 0. Every module's draw ends a faded group this
  // way, so a frame never carries paths from a state rendered before it (seek order: lab/kit-probe/SEEK.md)
  L.show = (el, a) => {
    const v = L.clamp(a)
    // visibility, not display: a hidden text still measures (getComputedTextLength is 0 under display: none, and
    // the pills, chips and labels measure themselves once the fonts are in, whatever is drawn by then)
    if (v <= 0.0005) { if (el.getAttribute('visibility') !== 'hidden') el.setAttribute('visibility', 'hidden'); el.setAttribute('opacity', '0'); return 0 }
    if (el.hasAttribute('visibility')) el.removeAttribute('visibility')
    el.setAttribute('opacity', v.toFixed(3))
    return v
  }
  // the same for an HTML layer (a float stage, a type layer)
  L.showDiv = (div, a) => {
    const v = L.clamp(a)
    div.style.opacity = v.toFixed(3)
    div.style.visibility = v <= 0.0005 ? 'hidden' : ''
    return v
  }

  /* ---------------------------------------------------------------- the field (S1h, S2) */
  const hexRgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16))
  L.hexRgb = hexRgb
  L.mixHex = (a, b, u) => {
    const A = hexRgb(a), B = hexRgb(b)
    return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * L.clamp(u))).join(',')})`
  }
  // the board's 75 % and 35 %, on screen at its own radius (1500 px, so the corners are at 35 %) with the room's
  // vignette hidden under it: the frame's mean luma is Lesson 2's 113 to 122 (critic-kit-01 item 5 measured
  // 132 where the old lab drew it in the world at 2.2 times its radius); breathing 2 % and a dither
  // Lesson 6 (LEAD-ANSWERS 92): the field at `level` of that, so the frame's mean luma peaks about 40 over the scene's
  // 26, not Lesson 2's 118: the pass into the bead and the field falling from the title make no grey flash
  const FIELD = { R: 1500, corner: Math.hypot(960, 540), inner: 0.75, outer: 0.35, level: 0.23, breathe: 0.02, grain: 0.035, ground: hexRgb('#0d1117'), chrome: hexRgb('#c3ccd6') }
  FIELD.mixAt = (r) => FIELD.level * (FIELD.inner - ((FIELD.inner - FIELD.outer) * r) / FIELD.corner)
  L.FIELD = FIELD
  L.field = (svg, id = L.uid('field')) => {
    const defs = L.svg('defs', {}, svg)
    const grad = L.svg('radialGradient', { id, gradientUnits: 'userSpaceOnUse', cx: 960, cy: 540, r: FIELD.R }, defs)
    const offs = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, FIELD.corner / FIELD.R, 0.8, 0.85, 0.9, 0.95, 1]
    const stops = offs.map((o) => L.svg('stop', { offset: o.toFixed(4) }, grad))
    const disc = L.svg('circle', { cx: 960, cy: 540, r: FIELD.R, fill: `url(#${id})`, opacity: 0 }, svg)
    // the dither: a fine grey grain, its seed stepped every frame from film time, clipped to the disc, so the
    // gradient never bands when the contrast is stretched and no frame of the field repeats the one before
    const clip = L.svg('clipPath', { id: id + '-clip' }, defs)
    const clipC = L.svg('circle', { cx: 960, cy: 540, r: FIELD.R }, clip)
    const filt = L.svg('filter', { id: id + '-grain', filterUnits: 'userSpaceOnUse', x: 0, y: 0, width: 1920, height: 1080, 'color-interpolation-filters': 'sRGB' }, defs)
    const turb = L.svg('feTurbulence', { type: 'fractalNoise', baseFrequency: 0.85, numOctaves: 2, seed: 1, result: 'n' }, filt)
    L.svg('feColorMatrix', { in: 'n', type: 'matrix', values: '1 0 0 0 0  1 0 0 0 0  1 0 0 0 0  0 0 0 0 1' }, filt)
    const grain = L.svg('rect', { x: 0, y: 0, width: 1920, height: 1080, filter: `url(#${id}-grain)`, 'clip-path': `url(#${id}-clip)`, opacity: 0 }, svg)
    const rgbStr = (c) => `rgb(${c.map((v) => Math.round(Math.max(0, Math.min(255, v)))).join(',')})`
    return {
      disc,
      draw({ x = 960, y = 540, r = FIELD.R, a = 1, T = 0, soft = 0.8, breathe0 = 0, dither = 1 }) {
        if (a <= 0.004 || r <= 0.5) { disc.setAttribute('opacity', '0'); grain.setAttribute('opacity', '0'); return }
        turb.setAttribute('seed', String(1 + (Math.round(T * 120) % 997)))      // two steps a 60 fps frame: no frame repeats one
        clipC.setAttribute('cx', L.f2(x)); clipC.setAttribute('cy', L.f2(y)); clipC.setAttribute('r', L.f2(r * soft))
        grain.setAttribute('opacity', (FIELD.grain * a * L.clamp(dither) * L.smooth(200, 600, r)).toFixed(4))
        // breathing 2 % in brightness from film time, on two incommensurate periods so it never rests
        const k = 1 + FIELD.breathe * (0.6 * Math.sin(2 * Math.PI * (T - breathe0) / 1.3) + 0.4 * Math.sin(2 * Math.PI * (T - breathe0) / 0.29))
        offs.forEach((o, i) => {
          const m = FIELD.mixAt(o * FIELD.R) * k
          stops[i].setAttribute('stop-color', rgbStr(FIELD.ground.map((v, j) => v + (FIELD.chrome[j] - v) * m)))
          stops[i].setAttribute('stop-opacity', (1 - L.smooth(soft, 1, o)).toFixed(4))
        })
        for (const el of [grad, disc]) { el.setAttribute('cx', L.f2(x)); el.setAttribute('cy', L.f2(y)); el.setAttribute('r', L.f2(r)) }
        disc.setAttribute('opacity', a.toFixed(3))
      },
    }
  }

  /* ---------------------------------------------------------------- beads and glowing strokes */
  L.bead = (parent, { r = 22, color = L.C.chrome } = {}) => {
    const id = L.uid('bead')
    const g = L.svg('g', { class: 'bead' }, parent)
    const defs = L.svg('defs', {}, g)
    const hg = L.svg('radialGradient', { id: id + '-h' }, defs)
    const hs0 = L.svg('stop', { offset: 0, 'stop-color': color, 'stop-opacity': 0.45 }, hg)
    const hs1 = L.svg('stop', { offset: 1, 'stop-color': color, 'stop-opacity': 0 }, hg)
    const bg = L.svg('radialGradient', { id: id + '-b', cx: 0.36, cy: 0.32, r: 0.75 }, defs)
    const bs0 = L.svg('stop', { offset: 0, 'stop-color': '#ffffff', 'stop-opacity': 0.9 }, bg)
    const bs1 = L.svg('stop', { offset: 0.38, 'stop-color': color }, bg)
    const bs2 = L.svg('stop', { offset: 1, 'stop-color': color }, bg)
    const halo = L.svg('circle', { r: (r * 1.75).toFixed(2), fill: `url(#${id}-h)`, 'data-clear-skip': '' }, g)   // a glow: 12 px from the bead clears it (LEAD-ANSWERS 103)
    const body = L.svg('g', {}, g)
    const core = L.svg('circle', { r, fill: `url(#${id}-b)` }, body)
    L.svg('circle', { r: r - 0.75, fill: 'none', stroke: '#ffffff', 'stroke-opacity': 0.22, 'stroke-width': 1.5 }, body)
    return {
      g, body, core, halo, r,
      setColor(c) { for (const s of [hs0, hs1, bs1, bs2]) s.setAttribute('stop-color', c) },
    }
  }
  // Lesson 6 (LEAD-ANSWERS 77): the bead as a chrome sphere, for a bead seen large (the approach, r 30 to 1200 on
  // screen). L.bead's soft white bloom on a flat disc reads as a plastic pearl once it is a few hundred px across;
  // chrome: smoothly shaded, lit from the upper left where its one small crisp specular sits (LEAD-ANSWERS 93: the
  // sharp horizon of 77's version read as a flat equator), the edge darkened and a thin bright rim. The same calls as L.bead
  // (g, body, core, r; L.bead4.place moves it), its colour chrome
  L.chromeBall = (parent, { r = 22 } = {}) => {
    const id = L.uid('ball')
    const g = L.svg('g', { class: 'bead chrome-ball' }, parent)
    const defs = L.svg('defs', {}, g)
    // smooth shading lit from the upper left, where the highlight sits: no horizon step (LEAD-ANSWERS 93)
    const env = L.svg('radialGradient', { id: id + '-env', cx: 0.5, cy: 0.5, r: 0.5, fx: 0.36, fy: 0.3 }, defs)
    ;[[0, '#f3f6f9'], [0.22, '#dfe5eb'], [0.45, '#b2bcc7'], [0.68, '#7d8895'], [0.86, '#5b6570'], [1, '#4c5560']]
      .forEach(([o, c]) => L.svg('stop', { offset: o, 'stop-color': c }, env))
    const edge = L.svg('radialGradient', { id: id + '-edge', cx: 0.5, cy: 0.5, r: 0.5 }, defs)
    ;[[0, 0], [0.68, 0], [0.9, 0.34], [0.97, 0.16], [1, 0.05]].forEach(([o, a]) => L.svg('stop', { offset: o, 'stop-color': '#0d1117', 'stop-opacity': a }, edge))
    const spec = L.svg('radialGradient', { id: id + '-spec', cx: 0.5, cy: 0.5, r: 0.5 }, defs)
    ;[[0, 1], [0.72, 0.92], [1, 0]].forEach(([o, a]) => L.svg('stop', { offset: o, 'stop-color': '#ffffff', 'stop-opacity': a }, spec))
    const halo = L.svg('circle', { r: (r * 1.75).toFixed(2), fill: 'none', opacity: 0, 'data-clear-skip': '' }, g)
    const body = L.svg('g', {}, g)
    const core = L.svg('circle', { r, fill: `url(#${id}-env)` }, body)
    L.svg('circle', { r, fill: `url(#${id}-edge)` }, body)
    L.svg('circle', { r: r - 0.75, fill: 'none', stroke: '#ffffff', 'stroke-opacity': 0.22, 'stroke-width': 1.5 }, body)
    L.svg('ellipse', { cx: (-0.34 * r).toFixed(3), cy: (-0.46 * r).toFixed(3), rx: (0.15 * r).toFixed(3), ry: (0.085 * r).toFixed(3), fill: `url(#${id}-spec)`, transform: `rotate(-28 ${(-0.34 * r).toFixed(3)} ${(-0.46 * r).toFixed(3)})` }, body)
    return { g, body, core, halo, r, setColor() {} }
  }
  L.bead4 = {
    squash(t, t0) {
      const tau = t - t0
      if (tau < 0 || tau > 0.6) return [1, 1]
      const q = 0.22 * Math.exp(-9 * tau) * Math.cos(26 * tau)
      return [1 + q, 1 - q]
    },
    place(b, s) {
      if (!s || (s.a ?? 1) <= 0.004 || (s.scale ?? 1) <= 0.002) { b.g.setAttribute('display', 'none'); return }
      b.g.removeAttribute('display')
      b.g.setAttribute('transform', `translate(${L.f2(s.x)} ${L.f2(s.y)}) scale(${(s.scale ?? 1).toFixed(4)})`)
      b.g.setAttribute('opacity', (s.a ?? 1).toFixed(3))
      const sx = s.sx ?? 1, sy = s.sy ?? 1
      if (sx !== 1 || sy !== 1) b.body.setAttribute('transform', `translate(0 ${b.r}) scale(${sx.toFixed(4)} ${sy.toFixed(4)}) translate(0 ${-b.r})`)
      else b.body.removeAttribute('transform')
    },
  }
  L.glowPath = (parent, { color = L.C.chrome, width = 4, glow = 10, glowA = 0.2, cap = 'round' } = {}) => {
    const g = L.svg('g', {}, parent)
    const glowPath = L.svg('path', { fill: 'none', stroke: color, 'stroke-width': glow, 'stroke-opacity': glowA, 'stroke-linecap': cap, 'stroke-linejoin': 'round' }, g)
    const path = L.svg('path', { fill: 'none', stroke: color, 'stroke-width': width, 'stroke-linecap': cap, 'stroke-linejoin': 'round' }, g)
    return {
      g, path, glowPath,
      set(d) { path.setAttribute('d', d); glowPath.setAttribute('d', d) },
      color(c) { path.setAttribute('stroke', c); glowPath.setAttribute('stroke', c) },
    }
  }

  /* ---------------------------------------------------------------- the title's staff and notes */
  const LETTER = { C: 0, D: 1, E: 2, F: 3, G: 4, A: 5, B: 6 }
  L.step = (name) => {
    const m = String(name).match(/^([A-G])([#b♯♭]?)(-?\d)$/)
    if (!m) throw new Error('L.step: ' + name)
    return LETTER[m[1]] + 7 * Number(m[3]) - (LETTER.E + 7 * 4)
  }
  L.staff = (parent, { yb = 696, s = 28, x0 = -120, x1 = 2040, id = L.uid('staff') } = {}) => {
    const defs = L.svg('defs', {}, parent)
    const spec = L.svg('linearGradient', { id: id + '-spec', gradientUnits: 'userSpaceOnUse', x1: 0, x2: 1920, y1: 0, y2: 0 }, defs)
    ;[[0, L.C.blue], [0.5, L.C.aqua], [1, L.C.brandViolet]].forEach(([o, c]) => L.svg('stop', { offset: o, 'stop-color': c }, spec))
    const fade = L.svg('linearGradient', { id: id + '-fade', gradientUnits: 'userSpaceOnUse', x1: 0, x2: 1920, y1: 0, y2: 0 }, defs)
    ;[[0, 0], [0.07, 1], [0.93, 1], [1, 0]].forEach(([o, a]) => L.svg('stop', { offset: o, 'stop-color': '#fff', 'stop-opacity': a }, fade))
    const mask = L.svg('mask', { id: id + '-mask', maskUnits: 'userSpaceOnUse', x: -200, y: 0, width: 2320, height: 1080 }, defs)
    L.svg('rect', { x: -200, y: 0, width: 2320, height: 1080, fill: `url(#${id}-fade)` }, mask)
    const g = L.svg('g', { mask: `url(#${id}-mask)` }, parent)
    const lines = []
    for (let i = 0; i < 5; i++) {
      const lg = L.svg('g', {}, g)
      const glow = L.svg('path', { fill: 'none', stroke: `url(#${id}-spec)`, 'stroke-width': 10 + 2 * i, 'stroke-opacity': 0.09, 'stroke-linecap': 'round' }, lg)
      const line = L.svg('path', { fill: 'none', stroke: `url(#${id}-spec)`, 'stroke-width': 2 + 0.3 * i, 'stroke-opacity': 0.62, 'stroke-linecap': 'round' }, lg)
      lines.push({ g: lg, glow, line })
    }
    return {
      g, lines, yb, s,
      draw(disp = () => 0, a = 1) {
        for (let i = 0; i < 5; i++) {
          const y0 = yb - i * s
          let d = ''
          for (let x = x0; x <= x1; x += 12) d += (x === x0 ? 'M' : 'L') + x + ' ' + (y0 + disp(x, i)).toFixed(2)
          lines[i].glow.setAttribute('d', d)
          lines[i].line.setAttribute('d', d)
        }
        g.setAttribute('opacity', a.toFixed(3))
      },
    }
  }
  L.note = (parent, { x, yb = 696, k = 0, s = 28, color = L.C.chrome, ink = 'rgba(214,221,229,0.9)' } = {}) => {
    const g = L.svg('g', {}, parent)
    const y = yb - (k * s) / 2
    const body = L.svg('g', {}, g)
    const rx = 0.62 * s, ry = 0.44 * s
    const head = L.svg('ellipse', { cx: x, cy: y, rx, ry, fill: color, transform: `rotate(-22 ${x} ${y})` }, body)
    const up = k < 4
    const sx = up ? x + rx * 0.93 : x - rx * 0.93
    const stem = L.svg('line', { x1: sx, x2: sx, y1: y + (up ? -0.15 * s : 0.15 * s), y2: y + (up ? -3.4 * s : 3.4 * s), stroke: ink, 'stroke-width': 2.6, 'stroke-linecap': 'round' }, body)
    return { g, body, head, stem, y }
  }
  L.clef = (parent, { x = 150, yb = 696, s = 28, fill = 'rgba(195,204,214,0.9)' } = {}) =>
    L.svg('text', { x, y: yb - s, fill, text: '\u{1D11E}', style: `font-family: ${L.FONT.music}; font-size: ${(4 * s).toFixed(1)}px;` }, parent)
  // Lesson 6 (LEAD-ANSWERS 75, 86): stroked in its own fill, as a ♯ in Outfit 600 of the glyph's size (L.accStroke)
  L.sharp = (parent, { x, y, s = 28, fill = 'rgba(214,221,229,0.92)' } = {}) =>
    L.svg('text', { x, y: y + 0.5 * s, 'text-anchor': 'end', fill, stroke: fill, text: '♯', style: `font-family: ${L.FONT.music}; font-size: ${(1.9 * s).toFixed(1)}px; stroke-width: ${L.accStroke(1.9 * s, 'outfit', 600).toFixed(2)}px; stroke-linejoin: round;` }, parent)

  // Lesson 7: the film's one note (HANDOFFS § The column, "A bead on a line"; STORYBOARD § Codes). Chrome, or amber
  // while a host sings it. lit 0..1: the amber fill at full and a halo that reaches 12 px past its edge (so 12 px of
  // clearance from the bead clears its light); at rest an amber bead stands at 70 % with no halo. ring 0..1: a hollow
  // ring of the same radius (the siren's head parked at the field's edge), the body gone as the ring comes
  L.noteBead = (parent, { r = 12, color = L.C.chrome } = {}) => {
    const id = L.uid('note')
    const g = L.svg('g', { class: 'note-bead', visibility: 'hidden', opacity: 0 }, parent)
    const defs = L.svg('defs', {}, g)
    const hg = L.svg('radialGradient', { id: id + '-h' }, defs)
    const hs = [[0, 0.5], [0.55, 0.32], [1, 0]].map(([o, a]) => L.svg('stop', { offset: o, 'stop-color': L.C.amber, 'stop-opacity': a }, hg))
    const halo = L.svg('circle', { r: r + 12, fill: `url(#${id}-h)`, opacity: 0, 'data-clear-skip': '' }, g)
    const b = L.bead(g, { r, color })
    b.halo.setAttribute('visibility', 'hidden')
    const ring = L.svg('circle', { r: r - 1.5, fill: 'none', stroke: color, 'stroke-width': 3, opacity: 0 }, g)
    return {
      g, bead: b, halo, ring, r,
      draw(s) {
        if (!s || (s.a ?? 1) <= 0.0005) { L.show(g, 0); return }
        const R = s.r ?? r, k = (R / r) * (s.scale ?? 1), col = s.color || color, lit = L.clamp(s.lit ?? 0), rg = L.clamp(s.ring ?? 0)
        L.show(g, s.a ?? 1)
        g.setAttribute('transform', `translate(${L.f2(s.x)} ${L.f2(s.y)}) scale(${k.toFixed(4)})`)
        b.setColor(col)
        for (const st of hs) st.setAttribute('stop-color', col)
        // an amber bead at rest is 70 %; chrome is always whole
        const rest = col === L.C.amber ? 0.7 + 0.3 * lit : 1
        b.g.setAttribute('opacity', (rest * (1 - rg)).toFixed(3))
        halo.setAttribute('opacity', (lit * (1 - rg)).toFixed(3))
        halo.setAttribute('r', L.f2(r + 12 / k))                       // 12 px past the edge at any size
        ring.setAttribute('stroke', col); ring.setAttribute('opacity', rg.toFixed(3)); ring.setAttribute('stroke-width', L.f2(3 / k)); ring.setAttribute('r', L.f2(r - 1.5 / k))
        const sx = s.sx ?? 1, sy = s.sy ?? 1
        if (sx !== 1 || sy !== 1) b.body.setAttribute('transform', `translate(0 ${r}) scale(${sx.toFixed(4)} ${sy.toFixed(4)}) translate(0 ${-r})`)
        else b.body.removeAttribute('transform')
      },
    }
  }

  // Lesson 7: the title (S2; HANDOFFS § The title, § The cuts S1 to S2 and S2 to S3; STORYBOARD 1k, 2), from film
  // time, so s01, s02 and s03 draw the same pixels on either side of each cut.
  //   L.TITLE.TYPE         title 'Slides, sirens and your range' (chrome serif italic 120, centred x 960, baseline 360,
  //                        in from `title` + 0.255) and series 'Find Your Pitch · Lesson 07' (Outfit 600 48, ink,
  //                        baseline 460, in from `title` + 0.655); HOOK: the cold open's two lines, which S1 lands
  //                        and S2 carries on the same pixels (serif italic 60, centred, baselines 130 and 200)
  //   L.TITLE.YB, S, REST, NOTE_X, NOTES, CHIME(k), zoom(T), zmap(x, y, T), disp(x, T)   the series' staff, as
  //                        Lessons 4 to 6 (lowest line y 696, 28 px apart; the bead's rest (1060, 640) on the middle
  //                        line; the 4 % zoom out over the scene; five notes on the sting's five chimes)
  //   L.TITLE.arrive(T) -> null | { x, y, r, u, landed }   the note, S1 to S2: it lifts off the tune's first bead,
  //                        (345, 624), r 9, at `hook` + 0.395 (board 46.00), chrome from that moment, and flies a
  //                        cubic through (560, 430) and (900, 520) to the title bead's rest, sine.out, landing 0.9 s
  //                        later (46.90), growing to the title bead's r 22 over its last 0.3 s (linear). Its end is
  //                        the rest as the title's zoom shows it at the landing (the staff's middle line, 3 px out
  //                        from (1060, 640) at 1.032x), so the bead lands on its line; at the cut it is within 2 px
  //                        of the board's (926, 566)
  //   L.TITLE.flight(T) -> null | { x, y, r, u, landed }   the note, S2 to S3: it lifts off its rest at `title` +
  //                        2.745 (49.25), a cubic through (900, 420) and (600, 480) to the column's centre on the
  //                        line n 7, (480, 624), sine.out, landing 1.0 s later (50.25), shrinking from r 22 to r 12
  //                        over its last 0.3 s (linear); chrome all the way
  //   L.TITLE.typeOut(T) -> { a, dy }   the type's exit, up fast from `title` + 2.425 (0.3 s: 16 px on power3.in,
  //                        alpha linear): the title, the series line and the carried hook (the scene's) leave on it
  //   L.TITLE.staffA(T)    the staff's and its five notes' alpha: in over the cut's first 0.3 s, out over the type's
  //                        0.3 s (both linear)
  //   L.TITLE.columnA(T)   the column's lines coming up after the type has gone: `title` + 2.725 to + 3.025, linear
  //   L.TITLE.build(room) -> { staff, notes, title, series, bead, draw(T) }   S2's whole draw from film time: the
  //                        staff and notes under the 4 % zoom, the two lines each in its own composited layer (in
  //                        over 0.6 s, power3.out, rising 22 px; the title's entrance since Lesson 4), the note
  //                        arriving, resting on the staff and flying. The scene draws its room, the carried hook and
  //                        the column
  L.TITLE = {
    TYPE: {
      title: { text: 'Slides, sirens and your range', x: 960, y: 360, size: 120 },
      series: { text: 'Find Your Pitch · Lesson 07', x: 960, y: 460, size: 48 },
    },
    HOOK: { lines: ['Why is your comfortable middle', 'worth more than your highest note?'], x: 960, y: [130, 200], size: 60 },
    YB: 696, S: 28, REST: [1060, 640], NOTE_X: [560, 760, 960, 1160, 1360], NOTES: ['A3', 'E4', 'A4', 'C#5', 'E5'],
    title: () => L.cue('title'),
    CHIME: (k) => L.cue('title', 'start', 0.05 + 0.09 * k),
    zoom(T) {
      const s = L.scene('s02-title')
      return 1.04 - 0.04 * L.ease('power1.out')(L.clamp((T - s.start) / (s.end - s.start)))
    },
    zmap(x, y, T) { const z = L.TITLE.zoom(T); return [960 + z * (x - 960), 540 + z * (y - 540)] },
    // the staff lines' living displacement at x, with a ripple from each note as it lands (Lesson 2's)
    disp(x, T) {
      const u = x / 1920, pin = Math.sin(Math.PI * L.clamp(u))
      let y = pin * 2.2 * Math.sin(2 * Math.PI * 1.3 * u + 0.9 * T) * (0.65 + 0.35 * Math.sin(0.6 * T))
      L.TITLE.NOTE_X.forEach((nx, k) => {
        const tau = T - L.TITLE.CHIME(k)
        if (tau <= 0) return
        const dist = Math.abs(x - nx), front = 1100 * tau
        y += 5.5 * Math.exp(-2.4 * tau) * Math.exp(-Math.pow((dist - front) / 150, 2)) * Math.sin((2 * Math.PI * (dist - front)) / 170)
        y += 6 * Math.exp(-Math.pow(dist / 70, 2)) * Math.exp(-7 * tau) * Math.cos(18 * tau)
      })
      return y
    },
    TITLE_IN: 0.255, SERIES_IN: 0.655, EXIT: 2.425, OUT: 0.3, STAFF_IN: 0.3, BOB: 4, BOB_T: 1.2, HOP: 0.3,
    R_REST: 22,
    ARRIVE: { from: [345, 624], via: [[560, 430], [900, 520]], r0: 9, off: 0.395, dur: 0.9, grow: 0.3 },
    LIFT: 2.745, FLY: 1.0, LAND: [480, 624], VIA: [[900, 420], [600, 480]], R_LAND: 12,
    restAt(T) { return L.TITLE.zmap(L.TITLE.REST[0], L.TITLE.REST[1] + L.TITLE.disp(L.TITLE.REST[0], T), T) },
    arrive(T) {
      const A = L.TITLE.ARRIVE, T0 = L.cue('hook', 'start', A.off)
      if (T < T0) return null
      const P0 = A.from, [P1, P2] = A.via, P3 = L.TITLE.restAt(T0 + A.dur)
      const u = L.ease('sine.out')(L.clamp((T - T0) / A.dur)), v = 1 - u
      const k0 = v * v * v, k1 = 3 * v * v * u, k2 = 3 * v * u * u, k3 = u * u * u
      return {
        x: k0 * P0[0] + k1 * P1[0] + k2 * P2[0] + k3 * P3[0], y: k0 * P0[1] + k1 * P1[1] + k2 * P2[1] + k3 * P3[1],
        r: L.lerp(A.r0, L.TITLE.R_REST * L.TITLE.zoom(T0 + A.dur), L.clamp((T - (T0 + A.dur - A.grow)) / A.grow)),
        u, landed: T >= T0 + A.dur,
      }
    },
    flight(T) {
      const TT = L.TITLE, T0 = L.cue('title', 'start', TT.LIFT)
      if (T < T0) return null
      const P0 = TT.restAt(T0), [P1, P2] = TT.VIA, P3 = TT.LAND
      const u = L.ease('sine.out')(L.clamp((T - T0) / TT.FLY)), v = 1 - u
      const k0 = v * v * v, k1 = 3 * v * v * u, k2 = 3 * v * u * u, k3 = u * u * u
      return {
        x: k0 * P0[0] + k1 * P1[0] + k2 * P2[0] + k3 * P3[0], y: k0 * P0[1] + k1 * P1[1] + k2 * P2[1] + k3 * P3[1],
        r: L.lerp(TT.R_REST * TT.zoom(T0), TT.R_LAND, L.clamp((T - (T0 + TT.FLY - 0.3)) / 0.3)),
        u, landed: T >= T0 + TT.FLY,
      }
    },
    typeOut(T) {
      const t0 = L.cue('title', 'start', L.TITLE.EXIT)
      return { a: 1 - L.prog(T, t0, L.TITLE.OUT, 'none'), dy: -16 * L.prog(T, t0, L.TITLE.OUT, 'power3.in') }
    },
    staffA(T) { return L.prog(T, L.cue('title'), L.TITLE.STAFF_IN, 'none') * (1 - L.prog(T, L.cue('title', 'start', L.TITLE.EXIT), L.TITLE.OUT, 'none')) },
    columnA(T) { return L.prog(T, L.cue('title', 'start', L.TITLE.EXIT + L.TITLE.OUT), 0.3, 'none') },
    build(room) {
      const TT = L.TITLE, Y = TT.TYPE, C = L.C
      const zl = L.typeLayer(room, { max: 1.04 })                    // the staff and the notes, under the title's zoom
      const staff = L.staff(zl.g, {})
      const notes = TT.NOTE_X.map((x, k) => {
        const outer = L.svg('g', { opacity: 0 }, zl.g)
        return { x, outer, n: L.note(outer, { x, k: L.step(TT.NOTES[k]) }) }
      })
      const mk = (o, fill) => {
        const F = L.floatStage(L.stageOf(room.hud))
        L.text(F.g, o.text, { x: o.x, y: o.y, size: o.size, family: o === Y.title ? 'serif' : 'outfit', fill, anchor: 'middle', opacity: 1 })
        return F
      }
      const title = mk(Y.title, C.chrome), series = mk(Y.series, C.ink)
      const top = L.stage(room.top)
      const bead = L.noteBead(top, { r: TT.R_REST })
      const lineIn = (T, off) => {
        const t0 = L.cue('title', 'start', off), o = TT.typeOut(T)
        return { a: L.prog(T, t0, 0.6, 'power3.out') * o.a, dy: 22 * (1 - L.prog(T, t0, 0.6, 'power3.out')) + o.dy }
      }
      const S = {
        zl, staff, notes, title, series, bead,
        noteAt(T, k) {
          const tc = TT.CHIME(k), u = (T - (tc - TT.HOP)) / TT.HOP
          let dx = 0, dy = 0, a = 0
          if (u >= 0 && u < 1) {
            const P0 = [-60, 120], P1 = [-22, -110]
            dx = (1 - u) * (1 - u) * P0[0] + 2 * u * (1 - u) * P1[0]
            dy = (1 - u) * (1 - u) * P0[1] + 2 * u * (1 - u) * P1[1]
            a = L.clamp(u / 0.3)
          } else if (u >= 1) {
            const tau = T - tc
            a = 1
            dy = TT.BOB * Math.sin((2 * Math.PI * tau) / TT.BOB_T) * L.smooth(0, 0.25, tau)
          }
          return { dx, dy: dy + TT.disp(TT.NOTE_X[k], T), a: a * (1 - L.prog(T, L.cue('title', 'start', TT.EXIT), TT.OUT, 'none')) }
        },
        draw(T) {
          const z = TT.zoom(T)
          zl.div.style.transform = `matrix(${(z / zl.max).toFixed(6)}, 0, 0, ${(z / zl.max).toFixed(6)}, ${(960 * (1 - z)).toFixed(3)}, ${(540 * (1 - z)).toFixed(3)})`
          staff.draw((x) => TT.disp(x, T), TT.staffA(T))
          notes.forEach((nn, k) => {
            const p = S.noteAt(T, k)
            nn.outer.setAttribute('opacity', p.a.toFixed(3))
            nn.outer.setAttribute('transform', `translate(${L.f2(p.dx)} ${L.f2(p.dy)})`)
          })
          const a1 = lineIn(T, TT.TITLE_IN), a2 = lineIn(T, TT.SERIES_IN)
          title.place(a1); L.showDiv(title.div, a1.a)
          series.place(a2); L.showDiv(series.div, a2.a)
          // the note: in flight from the cold open, at rest on the staff's middle line, in flight to the column
          const ar = TT.arrive(T), fl = TT.flight(T)
          let p = null
          if (fl) p = fl
          else if (ar && !ar.landed) p = ar
          else if (ar) { const r = TT.restAt(T); p = { x: r[0], y: r[1], r: TT.R_REST * z } }
          bead.draw(p ? { x: p.x, y: p.y, r: p.r, a: 1 } : null)
          return p
        },
      }
      return S
    },
  }
})()
