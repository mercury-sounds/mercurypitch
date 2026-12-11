/* Lesson 7's kit step (KIT-HYGIENE 11 and 12) changed two things in this file, which is Lesson 6's own and is NOT
   loaded by Lesson 7's film (assets/lib/scripts.txt): it is kept for the films after it, and proved on
   lab/kit-src/legacy.html.
     11  a line at alpha 0 is out of the paint (L.show on its group), so no frame carries a faded line's last paths
     12  a ghost-style line's segments stop at its hollow rings' outer edge (20 units: r 19 and half the 2 px
         stroke): each segment is shortened at both ends. No mask and no clip (Lesson 6's S1 mask made the rings'
         edges depend on the frames rendered before: KIT-PASS.md)

   Find Your Pitch, Lesson 6 kit: the tune chart, the film's persistent actor, and the lift (HANDOFFS § World,
   The tune chart; STORYBOARD § Persistent actors, § Codes, signature moments 1 to 3). window.L, after frames.js.
   Built from Lesson 5's L.tease (tease.js): at the place { 1, 0, 0 } it is that figure, pixel for pixel.

   CHART UNITS. The chart is drawn in chart units and placed by place = { s, dx, dy }: x' = s x + dx,
   y' = s y + dy, the same s both ways, so an object move never changes the line's shape (L.TUNE.lerp).
   Bead i (column c) at X(c) = 420 + 160 c; semitone row k (C4 = 0) centred Y(k) = 745 - 30 k, 30 units tall;
   rows from x 340 to 1500 (to 1620 for chapter 5); beads r 20.

     L.TUNE             the numbers: X(c), Y(k), ROW 30, COL 160, R 20; black(k) (a black-key row: k mod 12 in
                        1 3 6 8 10); LINES (C, Fs, E, A, sw, l2: rows k of the seven beads; FACTS 82) and AULD
                        ({ cols, rows } of the second tune's eight); GAPS(rows) and gapText(n) ('0', '+7', a true
                        minus U+2212 for a fall); LETTERS (C, E, A: the letters under the beads, F♯ and C♯ as
                        Lesson 4 spells them), NAMES (do do so so la la so), SYL1 and SYL2 (the syllables); the
                        places P: S1 {1, 0, 0}, P0 {1, 0, -135}, P1 {1.2, -144, -186}, BAND1 {0.75, -25, -205},
                        BAND2 {0.75, -25, 149}, P7 {1, -60, -195}, P8 {1, -60, -105}, P5a {1.15, -133, -299},
                        P5b {1.15, -133, -379}, P5c {1, 40, -350}, PR {1.12, -70.8, -163.6}, MINI1
                        {0.396, 1045, 39}, MINI2 {0.396, 1045, 184}; ROWSETS (sixteen [0, 15], seventeen
                        [-3, 13], band [0, 9], octave [-3, 9]); STRIPS (each place's strip baselines on screen);
                        SLIDES (HANDOFFS' table of the eight slides, board times: orientation only); ONSET 0.5
                        (a crotchet), LAST 1.0 (the minim); at(place, c, k) -> world px; lerp(pa, pb, u)
     L.TUNE.lift(t, spec) -> { dy, dx, rise, bob, glow, rows, ghostA, phase, moving }
                        THE LIFT (HANDOFFS § The tune chart, the lift; one function for S1, S7, S8, S11 and S12,
                        so every slide is the same move). Lesson 6, LEAD-ANSWERS 69: made with light, not
                        shadow. spec { at (the off's start), n (rows, + up), travel (s), travelAt = at + off
                        (later for S7's hover), quick = false, off = 0.25 | 0.15, settle = 0.35 | 0.15,
                        breathe = false (S7's hover bobs), count = null (S7: the rows' alpha for the slides,
                        0.7, LEAD-ANSWERS 93) }. Three parts, all rigid:
                          off: the group rises LIFT.rise (10) units off its rows on power2.out (quick: linear),
                               so the ghost that fades in where it stood shows under it; the line and its beads
                               brighten 15 % (glow 0 to 1) and the rows dim to 40 %, all three linear; with
                               count, the rows come back to count over the next dOff s, linear, and stand there;
                          hover (between off and travel, S7's first slide): the group bobs rigidly, a sine of
                               LIFT.bob (5) units on a 1.2 s cycle, eased in over 0.3 s and out over the travel's
                               first 0.3 s (so the travel takes it over still moving), on a
                               narrow ellipse: a quarter turn out of step it sways LIFT.sway (3) units across, so
                               it is still moving at the top and bottom of each bob: never a hold;
                          travel: the group rises or falls n rows (30 n units), power2.inOut, held 10 units off;
                          settle: it sets down the 10 units onto its new rows, the light goes and the rows
                               return to 100 %, power2.out (quick: linear).
                        dy is in rows (+ up), the rise and the bob included; dx the sway in units (the chart
                        translates the line's group by it); rise and bob in units; glow 0..1
                        (the brightening: 1 + 0.15 glow); rows is the rows' alpha multiplier (0.4 to 1, or count
                        after the off); ghostA
                        holds 1 after the off (the scene fades its ghost when the line comes home)
     L.TUNE.lifts(t, specs) the same for several slides of one line in time order: dy and dx summed, the active
                        one's glow and rows, ghostA from the first

     const ch = L.tuneChart(svg, { place = P.S1, rows = [0, 15], x0 = 340, x1 = 1500, lines = {}, q = null,
                                   arrows = [] })
        lines           { id: { rows: 'C' | [k...], cols = [0..6], style = 'chrome' | 'ghost' | 'dashed' |
                          'swap' } }: every line the scene will show, built once. 'swap' is the contrast case
                          over the tune: dashed rings r 30 round the five notes it shares (beads 1, 2, 5, 6, 7)
                          and dashed beads at its own two, a dashed joining line
        q               { x = 1430, y = 375, size = 64 } the dashed copy's "?" (chart units, ink-2)
        arrows          [{ c, k0, k1 }] thin chrome arrows (1.5 px at 40 %, head 8) from bead (c, k0)'s top,
                          Y(k0) - 24, to the bead (c, k1)'s foot, Y(k1) + 26: the cold open's seven rails and
                          chapter 3's seven
     ch.draw({ place, a = 1, rows: { a = 1, k0, k1, x0, x1, rowA: (k) => 1, keys = 1 }, lines: { id: state },
               arrows: (j) => progress | { p, a }, q: { a, scale }, rings: [{ t, line, i }] , t })
        a line's state  { a = 1, dy = 0 (rows, + up), lift (a lift's or lifts' result: its dy, its light and
                          the rows' dim), draw = 1 (0..1 the joining line drawn left to right along its
                          length) | segDraw: (g) => 0..1, beads: (i) => ({ a, lit, color = 'blue', scale,
                          ring: 0..1 (a ring's brightening to ink) }), segs: (g) => ({ a, gold, ink }),
                          style weights to morph (12f: a chrome line turning dashed): { chrome, dashed },
                          run: { u, a } (L.run: a light along the line), trace: { u, a } (5g: an ink stroke 8 px
                          with a dot r 10 at its head, run from bead 1), glow: 0..1 (the whole line to ink once) }
        A lit bead is its fill in the singer's colour (blue Merc, orange Tavi) and a soft halo to 12 px past its
        edge on screen at 18 %; up over 0.2 s linear on the note's onset, back over 0.3 s (L.TUNE.litAt). A
        bead's scale pulses about its centre. Segment g (1 to 6) joins beads g and g + 1; gold lights it at 5
        units with a 10-unit glow at 30 %; ink brightens it to ink.
     ch.pt(c, k, dyRows = 0) -> world px under the chart's current place; ch.bead(id, i) -> { x, y, r } of a
                        line's bead, its dy included; ch.place -> the current place
     ch.strip(name, { at = 'beads' | 'gaps', base, size = 48, family = 'outfit', weight = 600, texts, fill = ink,
                      kind = 'text' | 'marks', cols })
                        a strip under the rows (HANDOFFS § The tune chart, Strips): one label under each bead,
                        centred on its column, or one between each pair, centred half a column on; x from the
                        chart's place, baseline `base` in world px (it does not scale with the place: the strips
                        are 48 px wherever they stand). 'marks' are the contour marks: a word with its glyph
                        before it (a level dash, an arrow up, an arrow down, chrome), 36 px, the glyph 0.62 em
                        wide and 0.22 em before the word, glyph and word centred together on the gap
       .draw({ a = 1, texts, from = null, u = 1, item: (i) => ({ a, lit (ink-2 to ink), gold, fill, scale }),
               dx = 0, dy = 0 })   `from` and u: the strip turns over from those texts to `texts`: a flip
                        about each label's middle (half a capital over its baseline), never both faces drawn
                        at once: the old one closes, scaleY 1 to 0 over u 0 to 0.5, then the new one opens,
                        0 to 1 over u 0.5 to 1, both linear (LEAD-ANSWERS 70: the scene runs u over 0.2 s, so
                        0.1 s out and 0.1 s in; 7e, 7l stagger u by item with item(i).u); a 48 px label's pulse
                        is about its own left baseline, a mark's about its centre
     ch.echo(t, rings)  echo rings on the chart: [{ t, line, i }] a 2 px chrome ring from the bead's edge to
                        twice its radius over 0.5 s (only where STORYBOARD § Type lists them)
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  const X = (c) => 420 + 160 * c
  const Y = (k) => 745 - 30 * k
  const BLACK = [1, 3, 6, 8, 10]
  const MINUS = '−'
  const T = (L.TUNE = {
    X, Y, ROW: 30, COL: 160, R: 20, ONSET: 0.5, LAST: 1.0,
    black: (k) => BLACK.includes(((k % 12) + 12) % 12),
    LINES: {
      C: [0, 0, 7, 7, 9, 9, 7], Fs: [6, 6, 13, 13, 15, 15, 13], E: [4, 4, 11, 11, 13, 13, 11], A: [-3, -3, 4, 4, 6, 6, 4],
      sw: [0, 0, 2, 2, 9, 9, 7], l2: [5, 5, 4, 4, 2, 2, 0],
    },
    AULD: { cols: [0, 1, 2.5, 3, 4, 5, 6.5, 7], rows: [0, 5, 5, 5, 9, 7, 5, 7] },
    LETTERS: { C: ['C', 'C', 'G', 'G', 'A', 'A', 'G'], E: ['E', 'E', 'B', 'B', 'C♯', 'C♯', 'B'], A: ['A', 'A', 'E', 'E', 'F♯', 'F♯', 'E'] },
    NAMES: ['do', 'do', 'so', 'so', 'la', 'la', 'so'],
    SYL1: ['Twin-', 'kle,', 'twin-', 'kle,', 'lit-', 'tle', 'star'],
    SYL2: ['How', 'I', 'won-', 'der', 'what', 'you', 'are'],
    MINUS,
    gapText: (n) => (n === 0 ? '0' : n > 0 ? '+' + n : MINUS + Math.abs(n)),
    GAPS: (rows) => rows.slice(1).map((k, i) => k - rows[i]),
    P: {
      S1: { s: 1, dx: 0, dy: 0 },
      P0: { s: 1, dx: 0, dy: -135 },
      P1: { s: 1.2, dx: -144, dy: -186 },
      BAND1: { s: 0.75, dx: -25, dy: -205 },
      BAND2: { s: 0.75, dx: -25, dy: 149 },
      P7: { s: 1, dx: -60, dy: -195 },
      P8: { s: 1, dx: -60, dy: -105 },
      P5a: { s: 1.15, dx: -133, dy: -299 },
      P5b: { s: 1.15, dx: -133, dy: -379 },
      P5c: { s: 1, dx: 40, dy: -350 },
      PR: { s: 1.12, dx: -70.8, dy: -163.6 },
      MINI1: { s: 0.396, dx: 1045, dy: 39 },
      MINI2: { s: 0.396, dx: 1045, dy: 184 },
    },
    ROWSETS: { sixteen: [0, 15], seventeen: [-3, 13], band: [0, 9], octave: [-3, 9] },
    // strip baselines in world px (F0), by place (HANDOFFS § Chapter 1 to 4, § The recap)
    STRIPS: {
      P1: { marks: 772 },
      BANDS: { syl1: 414, gaps1: 466, syl2: 768, gaps2: 820 },
      P7: { letters: 713, names: 767, gaps: 814 },
      P8: { marks: 702, gaps: 758, swap: 808, swapLine: 818 },
      PR: { tune: 748, swap: 800, swapLine: 810 },
    },
    // HANDOFFS § The tune chart, the lift: board times (orientation only; a scene keys each to its cue or word)
    SLIDES: [
      { name: 'S1 lift (signature 1)', n: 6, off: [22.72, 22.97], travel: [22.97, 23.77], settle: [23.77, 24.12] },
      { name: 'S7 up four (signature 2)', n: 4, off: [180.4, 180.65], travel: [182.62, 183.62], settle: [183.62, 183.97], breathe: true },
      { name: 'S7 down seven (signature 2)', n: -7, off: [198.28, 198.53], travel: [198.63, 199.73], settle: [199.73, 200.08] },
      { name: 'S7 visit, A to E', n: 7, off: [217.3, 217.45], travel: [217.45, 217.75], settle: [217.75, 217.9], quick: true },
      { name: 'S7 visit, E to C', n: -4, off: [218.4, 218.55], travel: [218.55, 218.85], settle: [218.85, 219.0], quick: true },
      { name: 'S8 replay, C to F♯', n: 6, off: [269.27, 269.42], travel: [269.42, 269.92], settle: [269.92, 270.07], quick: true },
      { name: 'S11 the path, D to F', n: 3, off: [418.31, 418.51], travel: [418.51, 419.11], settle: [419.11, 419.31], quick: true },
      { name: 'S12 card 1, a copy to F♯', n: 6, off: [446.16, 446.31], travel: [446.31, 446.81], settle: [446.81, 446.96], quick: true },
    ],
    at: (p, c, k) => [p.s * X(c) + p.dx, p.s * Y(k) + p.dy],
    lerp: (a, b, u) => ({ s: L.lerp(a.s, b.s, u), dx: L.lerp(a.dx, b.dx, u), dy: L.lerp(a.dy, b.dy, u) }),
    // a bead's light: up over 0.2 s linear from the note's onset, back over 0.3 s linear from its end
    litAt: (t, on, off) => (t < on ? 0 : t < off ? L.prog(t, on, 0.2, 'none') : L.prog(t, on, 0.2, 'none') * (1 - L.prog(t, off, 0.3, 'none'))),
    // the seven onsets of a take of the tune, from its own start: 0.5 s apart, the minim held 1.0 s
    onsets: (t0) => [0, 1, 2, 3, 4, 5, 6].map((i) => [t0 + 0.5 * i, t0 + 0.5 * i + (i === 6 ? 1.0 : 0.5)]),
  })

  /* ---------------------------------------------------------------- the lift */
  // Lesson 6, LEAD-ANSWERS 69: the lift is made with light, not shadow. rise and bob in chart units; bright the
  // line's brightening at full glow (an sRGB gain); dim the rows' alpha while it is off
  // sway: the hover's bob runs on a narrow ellipse, 3 units across (1.5 each way), fastest across at the bob's top
  // and bottom, so no 0.1 s of it stands still (a pure vertical sine stops at each turn, and measure.py, which compares
  // frames 0.1 s apart at 320 px wide, read those 0.1 s as holds; 0.75 each way still read 15 of its 16)
  T.LIFT = { rise: 10, bright: 0.15, dim: 0.4, bob: 5, sway: 3, period: 1.2, bobEase: 0.3 }
  // count (S7, LEAD-ANSWERS 93): the rows dim to 40 % only during the off, then come back to `count` (0.7) over the
  // off's length again, linear, and stand there for the hover and the travel, so the rows can be counted
  T.lift = (t, { at, n, travel = 0.8, travelAt = null, quick = false, off = null, settle = null, breathe = false, count = null } = {}) => {
    const dOff = off ?? (quick ? 0.15 : 0.25), dSet = settle ?? (quick ? 0.15 : 0.35)
    const t0 = at + dOff
    const t1 = travelAt ?? t0
    const t2 = t1 + travel, t3 = t2 + dSet
    const held = (s) => (count == null ? T.LIFT.dim : L.lerp(T.LIFT.dim, count, L.prog(s, t0, dOff, 'none')))
    const out = { dy: 0, dx: 0, rise: 0, bob: 0, glow: 0, rows: 1, ghostA: 0, phase: 'before', moving: false }
    if (t < at) return out
    out.ghostA = L.prog(t, at, dOff, 'none')
    const travelDy = n * L.prog(t, t1, travel, 'power2.inOut')
    if (t < t0) {
      const u = (t - at) / dOff
      out.phase = 'off'
      out.rise = T.LIFT.rise * (quick ? u : L.ease('power2.out')(u))
      out.glow = u
      out.rows = L.lerp(1, T.LIFT.dim, u)
    } else if (t < t1) {
      out.phase = 'hover'
      out.rise = T.LIFT.rise
      out.glow = 1
      out.rows = held(t)
    } else if (t < t2) {
      out.phase = 'travel'
      out.moving = true
      out.rise = T.LIFT.rise
      out.glow = 1
      out.rows = held(t)
    } else if (t < t3) {
      const u = (t - t2) / dSet, e = quick ? u : L.ease('power2.out')(u)
      out.phase = 'settle'
      out.rise = T.LIFT.rise * (1 - e)
      out.glow = 1 - u
      out.rows = L.lerp(held(t2), 1, e)
    } else out.phase = 'landed'
    if (breathe && t >= t0 && t < t1 + T.LIFT.bobEase) {
      // the hover's bob: a rigid sine, eased in from the hover's start and out over the travel's first 0.3 s (so the
      // travel takes it over still moving: an ease-out to rest meeting the travel's power2.inOut from rest stood
      // still for 0.1 s), with its quarter-turn sway across (dx, units): never a hold, even at its turns
      const tau = t - t0, env = L.smooth(0, T.LIFT.bobEase, tau) * L.smooth(0, T.LIFT.bobEase, t1 + T.LIFT.bobEase - t)
      const w = (2 * Math.PI * tau) / T.LIFT.period
      out.bob = T.LIFT.bob * Math.sin(w) * env
      out.dx = -0.5 * T.LIFT.sway * Math.cos(w) * env
    }
    out.dy = travelDy + (out.rise + out.bob) / 30
    return out
  }
  T.lifts = (t, specs) => {
    const out = { dy: 0, dx: 0, rise: 0, bob: 0, glow: 0, rows: 1, ghostA: 0, phase: 'before', moving: false }
    specs.forEach((sp, j) => {
      const r = T.lift(t, sp)
      out.dy += r.dy
      out.dx += r.dx
      if (j === 0) out.ghostA = r.ghostA
      if (r.phase !== 'before' && r.phase !== 'landed') { out.rise = r.rise; out.bob = r.bob; out.glow = r.glow; out.rows = r.rows; out.phase = r.phase; out.moving = r.moving }
      else if (r.phase === 'landed' && out.phase === 'before') out.phase = 'landed'
    })
    return out
  }

  /* ---------------------------------------------------------------- the chart */
  const STYLE = {
    chrome: (i) => ({ chrome: 1 }),
    ghost: (i) => ({ ghost: 1 }),
    dashed: (i) => ({ dashed: 1 }),
    swap: (i) => (i === 2 || i === 3 ? { dashed: 1 } : { ring: 1 }),
  }
  const SEGSTYLE = { chrome: { chrome: 1 }, ghost: { ghost: 1 }, dashed: { dashed: 1 }, swap: { dashed: 1 } }

  L.tuneChart = (svg, { place = T.P.S1, rows = [0, 15], x0 = 340, x1 = 1500, lines = {}, q = null, arrows = [] } = {}) => {
    const id = L.uid('tune')
    const root = L.svg('g', { class: 'tune-chart' }, svg)
    const defs = L.svg('defs', {}, root)
    const cg = L.svg('g', { class: 'tune-units' }, root)                  // chart units, under the place's matrix
    const sg = L.svg('g', { class: 'tune-strips' }, root)                 // strips, world px
    const gRows = L.svg('g', { class: 'rows' }, cg)
    const gArrows = L.svg('g', { class: 'arrows' }, cg)
    const gLines = L.svg('g', { class: 'lines' }, cg)
    const gQ = L.svg('g', {}, cg)
    const echo = L.echoRings(cg, { grow: 2 })

    // the rows: one rect and one hairline a row, from k -3 to 15, shown by the scene's range
    const ROWS = {}
    for (let k = -4; k <= 16; k++) {
      const g = L.svg('g', { opacity: 0 }, gRows)
      const fill = L.svg('rect', { y: Y(k) - 15, height: 30, fill: C.ink, 'fill-opacity': T.black(k) ? 0.06 : 0.025 }, g)
      const line = L.svg('rect', { y: Y(k) + 15 - 0.5, height: 1, fill: C.ink, 'fill-opacity': 0.06 }, g)
      ROWS[k] = { g, fill, line }
    }

    // lines
    const LN = {}
    for (const [lid, cfg] of Object.entries(lines)) {
      const r0 = typeof cfg.rows === 'string' ? T.LINES[cfg.rows] : cfg.rows
      const cols = cfg.cols || r0.map((_, i) => i)
      const style = cfg.style || 'chrome'
      const g = L.svg('g', { class: 'line line-' + lid, opacity: 0 }, gLines)
      // the lift's light: an sRGB gain on the line and its beads (1 + 0.15 glow), applied only while it is lit
      const fid = `${id}-${lid}-light`
      const lightF = L.svg('filter', { id: fid, 'color-interpolation-filters': 'sRGB', filterUnits: 'userSpaceOnUse', x: -2000, y: -2000, width: 6000, height: 6000 }, defs)
      const lightT = L.svg('feComponentTransfer', {}, lightF)
      const gains = ['feFuncR', 'feFuncG', 'feFuncB'].map((f) => L.svg(f, { type: 'linear', slope: 1, intercept: 0 }, lightT))
      const gSeg = L.svg('g', {}, g)
      const segs = r0.slice(1).map(() => {
        const sgp = L.svg('g', {}, gSeg)
        return {
          ghost: L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': 2, 'stroke-opacity': 0.35, 'stroke-linecap': 'round' }, sgp),
          chrome: L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': 4, 'stroke-linecap': 'round' }, sgp),
          dashed: L.svg('path', { fill: 'none', stroke: L.GUESS.stroke, 'stroke-width': L.GUESS.width, 'stroke-dasharray': L.GUESS.dash }, sgp),
          goldGlow: L.svg('path', { fill: 'none', stroke: C.gold, 'stroke-width': 10, 'stroke-opacity': 0.3, 'stroke-linecap': 'round', opacity: 0 }, sgp),
          gold: L.svg('path', { fill: 'none', stroke: C.gold, 'stroke-width': 5, 'stroke-linecap': 'round', opacity: 0 }, sgp),
          ink: L.svg('path', { fill: 'none', stroke: C.ink, 'stroke-width': 4, 'stroke-linecap': 'round', opacity: 0 }, sgp),
        }
      })
      const whole = L.svg('path', { fill: 'none', stroke: C.ink, 'stroke-width': 4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: 0 }, g)
      const run = L.svg('path', { fill: 'none', stroke: C.ink, 'stroke-width': 6, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', pathLength: 1, opacity: 0 }, g)
      const gBeads = L.svg('g', {}, g)
      const beads = r0.map(() => {
        const bg = L.svg('g', {}, gBeads)
        const halo = L.svg('circle', { r: 32, fill: C.blue, 'fill-opacity': 0.18, opacity: 0 }, bg)
        const ghost = L.svg('circle', { r: 19, fill: 'none', stroke: C.chrome, 'stroke-width': 2, 'stroke-opacity': 0.35, opacity: 0 }, bg)
        const chromeG = L.svg('g', { opacity: 0 }, bg)
        const b = L.bead(chromeG, { r: 20, color: C.chrome })
        b.halo.setAttribute('opacity', '0')
        const dFill = L.svg('circle', { r: 19, fill: C.blue, opacity: 0 }, bg)
        const dashed = L.svg('circle', { r: 19, fill: 'none', stroke: L.GUESS.stroke, 'stroke-width': L.GUESS.width, 'stroke-dasharray': L.GUESS.beadDash, opacity: 0 }, bg)
        const ring = L.svg('circle', { r: 30, fill: 'none', stroke: L.GUESS.stroke, 'stroke-width': L.GUESS.width, 'stroke-dasharray': L.GUESS.beadDash, opacity: 0 }, bg)
        return { g: bg, halo, ghost, chromeG, b, dFill, dashed, ring, col: null }
      })
      const trace = L.svg('path', { fill: 'none', stroke: C.ink, 'stroke-width': 8, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', pathLength: 1, opacity: 0 }, g)
      const traceDot = L.svg('circle', { r: 10, fill: C.ink, opacity: 0 }, g)
      LN[lid] = { cfg, rows: r0, cols, style, g, fid, gains, glow: -1, segs, whole, run, beads, trace, traceDot, dy: 0 }
    }

    // the arrows (chart units)
    const AR = arrows.map((a) => ({ ...a, el: L.arrow(gArrows, { x1: X(a.c), y1: Y(a.k0) - 24, x2: X(a.c), y2: Y(a.k1) + 26, color: C.chrome, width: 1.5, head: 8, opacity: 0.4 }) }))
    const qEl = q ? L.text(gQ, '?', { x: q.x ?? 1430, y: q.y ?? 375, size: q.size ?? 64, fill: L.GUESS.stroke }) : null

    let cur = { ...place }
    const ch = {
      g: root, units: cg, strips: sg, lines: LN, arrows: AR, q: qEl,
      get place() { return cur },
      pt: (c, k, dyRows = 0) => [cur.s * X(c) + cur.dx, cur.s * (Y(k) - 30 * dyRows) + cur.dy],
      bead(lid, i) {
        const l = LN[lid]
        const [x, y] = ch.pt(l.cols[i], l.rows[i], l.dy)
        return { x: x + cur.s * (l.dx || 0), y, r: 20 * cur.s }
      },
      draw({ place: pl = null, a = 1, rows: rs = {}, lines: ls = {}, arrows: af = null, q: qs = null, t = null, rings = null } = {}) {
        if (pl) cur = { ...pl }
        root.setAttribute('opacity', clamp(a).toFixed(3))
        cg.setAttribute('transform', `matrix(${cur.s.toFixed(5)} 0 0 ${cur.s.toFixed(5)} ${f2(cur.dx)} ${f2(cur.dy)})`)
        // the rows' dim: the lifted lines' (the deepest)
        let dim = 1
        for (const st of Object.values(ls)) if (st && st.lift) dim = Math.min(dim, st.lift.rows)
        const k0 = rs.k0 ?? rows[0], k1 = rs.k1 ?? rows[1]
        const rx0 = rs.x0 ?? x0, rx1 = rs.x1 ?? x1
        const keys = rs.keys ?? 1
        for (const [k, R] of Object.entries(ROWS)) {
          const kk = Number(k)
          const show = kk >= k0 && kk <= k1 ? 1 : 0
          const ra = show * (rs.a ?? 1) * (rs.rowA ? rs.rowA(kk) : 1) * dim
          R.g.setAttribute('opacity', clamp(ra).toFixed(3))
          if (ra <= 0.001) continue
          for (const el of [R.fill, R.line]) { el.setAttribute('x', f2(rx0)); el.setAttribute('width', f2(Math.max(0, rx1 - rx0))) }
          R.fill.setAttribute('fill-opacity', (T.black(kk) ? 0.025 + 0.035 * keys : 0.025).toFixed(4))
        }
        for (const [lid, l] of Object.entries(LN)) drawLine(l, ls[lid])
        AR.forEach((A, j) => {
          const v = af ? af(j, A) : 0
          const p = typeof v === 'number' ? v : v.p ?? 0
          const aa = typeof v === 'number' ? 1 : v.a ?? 1
          A.el.draw(p, aa)
        })
        if (qEl) {
          const qq = qs || { a: 0 }
          L.place(qEl, { a: qq.a ?? 0, scale: qq.scale ?? 1, ox: q.x ?? 1430, oy: q.y ?? 375 })
        }
        if (t != null && rings) ch.echo(t, rings)
      },
      echo(t, rings = []) {
        echo.draw(t, rings.map((r) => {
          const l = LN[r.line]
          return { t: r.t, x: X(l.cols[r.i]), y: Y(l.rows[r.i]) - 30 * l.dy, r: 20 }
        }), cur.s)
      },
      strip: (name, opts) => makeStrip(name, opts),
    }

    // a segment between two hollow rings, shortened by a ring's outer radius at both ends (KIT-HYGIENE 12)
    const GHOST_R = 20
    const ghostPath = (pa, pb, u) => {
      const len = Math.hypot(pb[0] - pa[0], pb[1] - pa[1])
      if (len <= 2 * GHOST_R + 0.5) return ''
      const dx = (pb[0] - pa[0]) / len, dy = (pb[1] - pa[1]) / len, end = Math.min(len * u, len - GHOST_R)
      if (end <= GHOST_R) return ''
      return `M${f2(pa[0] + dx * GHOST_R)} ${f2(pa[1] + dy * GHOST_R)} L${f2(pa[0] + dx * end)} ${f2(pa[1] + dy * end)}`
    }
    const segPath = (pa, pb, u) => `M${f2(pa[0])} ${f2(pa[1])} L${f2(L.lerp(pa[0], pb[0], u))} ${f2(L.lerp(pa[1], pb[1], u))}`
    function drawLine(l, st) {
      if (!st || (st.a ?? 1) <= 0.001) { L.show(l.g, 0); l.dy = st && st.lift ? (st.dy ?? 0) + st.lift.dy : st ? st.dy ?? 0 : 0; return }
      const la = clamp(st.a ?? 1)
      const dy = (st.dy ?? 0) + (st.lift ? st.lift.dy : 0)
      l.dy = dy
      // the hover's sway across (units): the whole line moves as one, a translate on its group
      const dxl = st.lift ? st.lift.dx || 0 : 0
      if (Math.abs(dxl - (l.dx || 0)) > 1e-5) {
        if (Math.abs(dxl) > 1e-5) l.g.setAttribute('transform', `translate(${dxl.toFixed(4)} 0)`)
        else l.g.removeAttribute('transform')
      }
      l.dx = dxl
      const s = cur.s
      const pts = l.rows.map((k, i) => [X(l.cols[i]), Y(k) - 30 * dy])
      L.show(l.g, la)
      // the style's weights (a morph mixes two: 12f's plain line turning dashed)
      const w = st.style || null
      const segW = w || SEGSTYLE[l.style]
      // the joining line, drawn on along its length
      const lens = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]))
      const total = lens.reduce((x, y) => x + y, 0)
      let acc = 0
      l.segs.forEach((S, i) => {
        const g = i + 1
        let u
        if (st.segDraw) u = clamp(st.segDraw(g))
        else { const d = st.draw ?? 1; u = clamp((d * total - acc) / lens[i]) }
        acc += lens[i]
        const ss = st.segs ? st.segs(g) || {} : {}
        const sa = clamp(ss.a ?? 1)
        const dpath = u > 0 ? segPath(pts[i], pts[i + 1], u) : ''
        // Lesson 7 (KIT-HYGIENE 12): the ghost's segment from ring edge to ring edge
        const gpath = u > 0 ? ghostPath(pts[i], pts[i + 1], u) : ''
        for (const kind of ['ghost', 'chrome', 'dashed']) {
          const wk = (segW[kind] ?? 0) * sa
          S[kind].setAttribute('d', kind === 'ghost' ? gpath : dpath)
          S[kind].setAttribute('opacity', (u > 0 ? wk : 0).toFixed(3))
        }
        const gold = clamp(ss.gold ?? 0) * sa, ink = clamp(ss.ink ?? 0) * sa
        for (const el of [S.gold, S.goldGlow]) { el.setAttribute('d', dpath); el.setAttribute('opacity', (u > 0 ? gold : 0).toFixed(3)) }
        S.ink.setAttribute('d', dpath); S.ink.setAttribute('opacity', (u > 0 ? ink : 0).toFixed(3))
      })
      const dWhole = 'M' + pts.map((p) => f2(p[0]) + ' ' + f2(p[1])).join(' L')
      // the whole line's glow to ink, its running light and its trace
      l.whole.setAttribute('d', dWhole); l.whole.setAttribute('opacity', clamp(st.glow ?? 0).toFixed(3))
      if (st.run) {
        l.run.setAttribute('d', dWhole)
        const c = st.run.u, half = 0.09
        const a0 = Math.max(0, c - half), a1 = Math.min(1, c + half)
        l.run.setAttribute('stroke-dasharray', `0 ${a0.toFixed(4)} ${(a1 - a0).toFixed(4)} 2`)
        l.run.setAttribute('opacity', clamp(st.run.a).toFixed(3))
      } else l.run.setAttribute('opacity', '0')
      if (st.trace) {
        const u = clamp(st.trace.u)
        l.trace.setAttribute('d', dWhole)
        l.trace.setAttribute('stroke-width', (8 / s).toFixed(3))
        l.trace.setAttribute('stroke-dasharray', `${u.toFixed(4)} 2`)
        l.trace.setAttribute('opacity', clamp(st.trace.a).toFixed(3))
        let need = u * total, j = 0
        while (j < lens.length - 1 && need > lens[j]) { need -= lens[j]; j++ }
        const v = clamp(need / lens[j])
        l.traceDot.setAttribute('cx', f2(L.lerp(pts[j][0], pts[j + 1][0], v)))
        l.traceDot.setAttribute('cy', f2(L.lerp(pts[j][1], pts[j + 1][1], v)))
        l.traceDot.setAttribute('r', (10 / s).toFixed(3))
        l.traceDot.setAttribute('opacity', clamp(st.trace.a).toFixed(3))
      } else { l.trace.setAttribute('opacity', '0'); l.traceDot.setAttribute('opacity', '0') }
      // beads
      const haloR = 20 + 12 / s
      let accB = 0
      l.beads.forEach((B, i) => {
        const bs = st.beads ? st.beads(i) || {} : {}
        // a bead shows once the line reaches it (draw), fading in over the last stretch before it: 6 % of the
        // line's length or 24 units, whichever is longer (Lesson 6: a fast draw's 24 units were one frame at 60 fps,
        // a pop in measure.py)
        let reach = 1
        if (!st.segDraw && st.draw != null && st.draw < 1) reach = clamp((st.draw * total - accB) / Math.max(24, 0.06 * total) + 1)
        if (i < lens.length) accB += lens[i]
        const ba = clamp(bs.a ?? 1) * reach
        const wts = w ? (i === 2 || i === 3 || l.style !== 'swap' ? w : { ring: (w.dashed ?? 0) + (w.ring ?? 0) }) : STYLE[l.style](i)
        const sc = bs.scale ?? 1
        const [x, y] = pts[i]
        B.g.setAttribute('transform', `translate(${f2(x)} ${f2(y)})` + (sc !== 1 ? ` scale(${sc.toFixed(4)})` : ''))
        B.g.setAttribute('opacity', ba.toFixed(3))
        const lit = clamp(bs.lit ?? 0)
        const col = bs.color === 'orange' ? C.orange : C.blue
        // chrome: the glossy bead, its colour mixed to the singer's while lit, and its halo
        B.chromeG.setAttribute('opacity', (wts.chrome ?? 0).toFixed(3))
        if ((wts.chrome ?? 0) > 0) {
          const key = lit.toFixed(3) + col
          if (B.col !== key) { B.b.setColor(lit > 0 ? L.mixHex(C.chrome, col, lit) : C.chrome); B.col = key }
        }
        B.halo.setAttribute('r', haloR.toFixed(2))
        B.halo.setAttribute('fill', col)
        B.halo.setAttribute('opacity', (lit * Math.max(wts.chrome ?? 0, wts.dashed ?? 0)).toFixed(3))
        B.ghost.setAttribute('opacity', (wts.ghost ?? 0).toFixed(3))
        B.dashed.setAttribute('opacity', (wts.dashed ?? 0).toFixed(3))
        B.dFill.setAttribute('fill', col)
        B.dFill.setAttribute('opacity', ((wts.dashed ?? 0) * lit).toFixed(3))
        const ringLit = clamp(bs.ring ?? 0)
        B.ring.setAttribute('opacity', (wts.ring ?? 0).toFixed(3))
        B.ring.setAttribute('stroke', ringLit > 0 ? L.mixHex(L.GUESS.stroke, C.ink, ringLit) : L.GUESS.stroke)
      })
      // the lift's light: the line and its beads brightened 15 % at full glow (LEAD-ANSWERS 69)
      const glow = st.lift ? clamp(st.lift.glow ?? 0) : 0
      if (Math.abs(glow - l.glow) > 1e-4) {
        l.glow = glow
        const k = (1 + T.LIFT.bright * glow).toFixed(4)
        l.gains.forEach((f) => f.setAttribute('slope', k))
        if (glow > 0.0005) l.g.setAttribute('filter', `url(#${l.fid})`)
        else l.g.removeAttribute('filter')
      }
    }

    /* ---------------------------------------------------------------- strips (world px) */
    function makeStrip(name, { at = 'beads', base = 713, size = 48, family = 'outfit', weight = 600, texts = [], fill = C.ink, kind = 'text', cols = null } = {}) {
      const g = L.svg('g', { class: 'strip strip-' + name, opacity: 0 }, sg)
      const n = texts.length
      const colsOf = cols || texts.map((_, i) => i)
      const items = texts.map((txt, i) => {
        const ig = L.svg('g', kind === 'marks' ? { 'data-own': 'mark' } : {}, g)        // a mark's glyph and word: one unit
        if (kind === 'marks') {
          const glyph = L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': (size / 12).toFixed(2), 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, ig)
          const word = L.text(ig, txt, { x: 0, y: base, size, family, weight, fill, opacity: 1 })
          return { g: ig, glyph, word, A: word, B: null, txt }
        }
        // its two faces share a place (the turnover, a switch): marked as layered for HyperFrames' layout check
        const A = L.text(ig, txt, { x: 0, y: base, size, family, weight, fill, anchor: 'middle', tabular: true, opacity: 1, overlap: true })
        const B = L.text(ig, txt, { x: 0, y: base, size, family, weight, fill, anchor: 'middle', tabular: true, opacity: 0, overlap: true })
        return { g: ig, A, B, txt, from: null }
      })
      const xOf = (i) => cur.s * (X(colsOf[i]) + (at === 'gaps' ? 80 : 0)) + cur.dx
      const midY = L.mid(base, size, family, weight)                  // the flip's axis: half a capital over the baseline
      const markGeo = (it, cx) => {
        // the glyph 0.62 em wide, 0.22 em before the word, from 0.06 em under the baseline to 0.56 em over it;
        // glyph and word centred together on cx
        const m = L.measure(it.txt, { size, family, weight })
        const total = 0.84 * size + m.adv
        const x0 = cx - total / 2
        const gx0 = x0, gx1 = x0 + 0.62 * size, yb = base + 0.06 * size, yt = base - 0.56 * size, ym = (yb + yt) / 2
        let d
        if (it.txt === 'same') d = `M${f2(gx0)} ${f2(ym)} L${f2(gx1)} ${f2(ym)}`
        else {
          const up = it.txt === 'up'
          const ax = up ? gx0 : gx0, ay = up ? yb : yt, bx = gx1, by = up ? yt : yb
          const ang = Math.atan2(by - ay, bx - ax), hd = 0.24 * size
          const h1 = [bx - hd * Math.cos(ang - 0.5), by - hd * Math.sin(ang - 0.5)], h2 = [bx - hd * Math.cos(ang + 0.5), by - hd * Math.sin(ang + 0.5)]
          d = `M${f2(ax)} ${f2(ay)} L${f2(bx)} ${f2(by)} M${f2(h1[0])} ${f2(h1[1])} L${f2(bx)} ${f2(by)} L${f2(h2[0])} ${f2(h2[1])}`
        }
        it.glyph.setAttribute('d', d)
        it.word.setAttribute('x', f2(x0 + 0.84 * size))
        it.box = { x0, x1: x0 + total, y0: yt, y1: Math.max(yb, base + m.bot), cx: x0 + total / 2, cy: (yt + Math.max(yb, base + m.bot)) / 2 }
      }
      const S = {
        g, items,
        x: xOf,
        draw({ a = 1, texts: tx = null, from = null, u = 1, item = null, dx = 0, dy = 0 } = {}) {
          g.setAttribute('opacity', clamp(a).toFixed(3))
          g.setAttribute('transform', dx || dy ? `translate(${f2(dx)} ${f2(dy)})` : '')
          items.forEach((it, i) => {
            const st = item ? item(i) || {} : {}
            const cx = xOf(i)
            const ia = clamp(st.a ?? 1)
            const lit = st.lit == null ? 1 : clamp(st.lit)
            const gold = clamp(st.gold ?? 0)
            let col = st.fill || (lit < 1 ? L.mixHex(C.ink2, fill, lit) : fill)
            if (gold > 0) col = L.mixHex(fill, C.gold, gold)
            const sc = st.scale ?? 1
            if (kind === 'marks') {
              markGeo(it, cx)
              it.word.setAttribute('fill', col)
              it.g.setAttribute('opacity', ia.toFixed(3))
              const b = it.box
              it.g.setAttribute('transform', sc !== 1 ? `translate(${f2(b.cx)} ${f2(b.cy)}) scale(${sc.toFixed(4)}) translate(${f2(-b.cx)} ${f2(-b.cy)})` : '')
              return
            }
            const want = tx ? tx[i] : it.txt
            const prev = from ? from[i] : null
            const uu = clamp(st.u ?? u)
            if (it.A.textContent !== want) L.spellInto(it.A, want, size)
            if (prev != null && uu < 0.5) { if (it.B.textContent !== prev) L.spellInto(it.B, prev, size) }
            for (const el of [it.A, it.B]) { el.setAttribute('x', f2(cx)); el.setAttribute('fill', col) }
            // the turnover (LEAD-ANSWERS 70): a flip about the label's middle, the old face closing over the first half
            // of u and the new one opening over the second, linear; one face at a time, never a cross-fade in place
            const turning = prev != null && uu < 1 && prev !== want
            const ky = !turning ? 1 : uu < 0.5 ? 1 - 2 * uu : 2 * uu - 1
            const showA = !turning || uu >= 0.5
            const face = showA ? it.A : it.B
            it.A.setAttribute('opacity', showA && ky > 0.001 ? '1' : '0')
            it.B.setAttribute('opacity', !showA && ky > 0.001 ? '1' : '0')
            if (turning) face.setAttribute('transform', `translate(0 ${f2(midY)}) scale(1 ${ky.toFixed(4)}) translate(0 ${f2(-midY)})`)
            else { it.A.removeAttribute('transform'); it.B.removeAttribute('transform') }
            it.g.setAttribute('opacity', ia.toFixed(3))
            // a 48 px label's pulse is about its own left baseline
            if (sc !== 1) {
              let w = 0
              try { w = it.A.getComputedTextLength() } catch (e) { w = 0 }
              const lx = cx - w / 2
              it.g.setAttribute('transform', `translate(${f2(lx)} ${f2(base)}) scale(${sc.toFixed(4)}) translate(${f2(-lx)} ${f2(-base)})`)
            } else it.g.removeAttribute('transform')
          })
        },
      }
      return S
    }
    return ch
  }
})()
