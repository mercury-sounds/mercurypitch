/* Find Your Pitch, Lesson 6 kit: the specimen, chapter 2's close look (HANDOFFS § Chapter 2, The specimen, A
   number's move to its gap, The ladder; STORYBOARD 6b to 6i). window.L, after gap.js. World px at F0.

     L.SPECIMEN         ROWS ten rows of 48, row j (C4 = 0 to A4 = 9) centred y = 606 - 48 j, x 1180 to 1680, y 150
                        to 630, drawn like the chart's rows, at 40 % until a pair stands in it (DIM 0.4); BEAD_X
                        [1440, 1570] (the first sung, then the second), R 24; MEASURE_X 1352 (left of both beads,
                        a 10 px tick at each row line between, 1.5 px hairlines to each bead's left edge); NUMBER
                        Outfit 600 64, tabular, ink, right-aligned x 1330, its baseline 22 px under the measure's
                        middle; LABEL Outfit 600 36, ink, x 1180, baseline 678; LADDER_X 1222 (one column);
                        PAIRS { leap, tone, semitone }: each { j: [first, second], number, base, label, band (the
                        band it grows out of: BAND1 or BAND2), from (its bead indices), strip (1 or 2: the gaps
                        strip it travels to), gap (the gap's index, 0-based), letters }; CHIP (the chip
                        "interval" x 1180, centred y 112, and its definition from x 1328 on the chip's baseline);
                        QUESTION ("How many big jumps?" Outfit 600 44, x 1180, baseline 122); TALLY
                        ('1 leap · 6 steps · 6 repeats', Outfit 600 36, x 1180, baseline 678); WORDS (6i's three words on
                        the bands: chip "step" from x 426 centred y 542, chip "leap" from x 500 centred y 300, both
                        L.chip 30 px; "same" Outfit 600 30 ink centred x 350, baseline 326); GAPX(strip, g) the
                        centre of gap g of a band's strip and STRIP_BASE (466, 820)
     L.SPECIMEN.grow(u, pair) -> [{ x, y, r }, { x, y, r }]   a pair growing out of its band: copies of its two
                        beads carried from the band's place to theirs along L.SPECIMEN.routes(pair) (u of each
                        route's length; the scene eases u over 0.6 s, power2.inOut), growing from r 15 to r 24.
                        Lesson 6 (LEAD-ANSWERS 70): routes that clear every label: out of band 1 up a diagonal
                        (290 px right) to y 96, across and down into the specimen; out of band 2 along its own
                        level to x 1160, then up into the specimen; corners rounded 70 px (L.route)
     L.SPECIMEN.travel(t, t0, pair, dur = TRAVEL.dur) -> null | { text, x (left baseline), base, size, a: 1,
                        phase: 'moving' }
                        a number's move to its gap (0.6 s from t0, or dur, power2.inOut along its route's length; a
                        move, not a landing; LEAD-ANSWERS 116: S6's "-1" takes 0.8 s). Lesson 6 (LEAD-ANSWERS 77, replacing call 59's two unseen-between moves):
                        seen the whole way, on L.SPECIMEN.travelRoute(pair): straight down the specimen's left
                        column (its left end held: its right end never past x 1330) to its strip's baseline, then left along that baseline
                        into its gap, the corner rounded 60 px; it shrinks from 64 to 48 px over the first 160 px
                        of the route (or its drop, if longer), linear. null before t0 and after t0 + dur
     L.bandLink(svg) -> { a, b, e, draw({ a, draw }) }   the 13th gap's chrome link (LINK: band 1's last bead,
                        "star", to How's pitch one column on, (1130, 241.25)): the line's weight, 4 units (3 px at
                        0.75), at 40 %, drawn on from the star to e, the outer edge of a dashed ring r 19 units
                        (14.25 px) round How's pitch, which comes in over the draw's last 15 % (LEAD-ANSWERS 77, 93)
     const sp = L.specimen(svg, { pair = 'leap' })
     sp.draw({ a = 1, rowsA = DIM (0.4 dim, 1 with a pair), pair: 'leap' | 'tone' | 'semitone' | null, grow = 1
               (0..1, the pair growing out of its band), beads: (i) => ({ a, lit, color, scale }), measure: { a,
               draw, rows: (j) => 0..1 }, number: { a, scale } (the 64 px number; scale about its left baseline),
               label: { a } (the leap's under the rows at x 1180, baseline 678; the tone's and the semitone's
               beside their pairs, PAIRS[].labelAt), ladder: { a, item: (i) => ({ a, lit }) } (the letters at their rows: F, E for the
               semitone; C, D, E, F, G for the leap, D E F at ink-2), travel: { t, t0, pair = the shown pair, dur } (the travelling number) })
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const T = L.TUNE

  const SP = (L.SPECIMEN = {
    ROWS: { x0: 1180, x1: 1680, n: 10, y: (j) => 606 - 48 * j, h: 48 },
    DIM: 0.4,
    BEAD_X: [1440, 1570], R: 24,
    MEASURE_X: 1352,
    NUMBER: { x: 1330, size: 64 },
    LABEL: { x: 1180, y: 678, size: 36 },
    LADDER_X: 1222,
    PAIRS: {
      leap: { j: [0, 7], number: '+7', base: 460, label: 'C up to G: 7 semitones', band: 'BAND1', line: 'C', from: [1, 2], strip: 1, gap: 1, letters: [['C', 0], ['D', 2], ['E', 4], ['F', 5], ['G', 7]] },
      // Lesson 6 (LEAD-ANSWERS 77): "a tone" and "a semitone" stand beside their pairs, 16 px right of the second bead,
      // centred on the pair's middle (labelAt: x and baseline), not under the rows
      tone: { j: [9, 7], number: '−2', base: 244, label: 'a tone', labelAt: [1610, 235], band: 'BAND1', line: 'C', from: [5, 6], strip: 1, gap: 5, letters: [] },
      semitone: { j: [5, 4], number: '−1', base: 412, label: 'a semitone', labelAt: [1610, 403], band: 'BAND2', line: 'l2', from: [1, 2], strip: 2, gap: 1, letters: [['F', 5], ['E', 4]] },
    },
    CHIP: { text: 'interval', x: 1180, y: 112, size: 30, def: { text: 'the distance between two notes', x: 1328, size: 30 } },
    QUESTION: { text: 'How many big jumps?', x: 1180, y: 122, size: 44, answer: 'One big jump' },
    TALLY: { text: '1 leap · 6 steps · 6 repeats', x: 1180, y: 678, size: 36 },
    WORDS: { step: { text: 'step', x: 426, y: 542 }, leap: { text: 'leap', x: 500, y: 300 }, same: { text: 'same', x: 350, y: 326, size: 30 } },
    STRIP_BASE: { 1: 466, 2: 820 },
    GAPX: (strip, g) => T.at(T.P[strip === 2 ? 'BAND2' : 'BAND1'], g + 0.5, 0)[0],
    TRAVEL: { dur: 0.6, shrink: 160, radius: 60 },
    // Lesson 6 (LEAD-ANSWERS 70): a pair's copies are carried on routes that clear every label: out of band 1 up a
    // diagonal to y TOP (above the band's rows, right of the kicker), across, and down into the specimen; out of
    // band 2 along its own level past x OUT, then up into the specimen
    ROUTE: { top: 96, climb: 290, out: 1160, radius: 70 },
    // the 13th gap (star to How, the move between the lines): a chrome link from band 1's last bead to How's pitch
    // one column on (column 7, row 5 at BAND1: (1130, 241.25)), so the number under it measures a drawn move. At the
    // line's weight (4 units) and 40 %, ending on a dashed ring the size of a bead (r 19, L.GUESS's width and bead
    // dash) where How would stand (LEAD-ANSWERS 93)
    LINK: { from: [6, 7], to: [7, 5], width: 4, alpha: 0.4, ring: 19 },
  })

  SP.routes = (pair) => {
    const P = SP.PAIRS[pair], pl = T.P[P.band], rows = T.LINES[P.line], RT = SP.ROUTE
    return P.from.map((bi, n) => {
      const p0 = T.at(pl, bi, rows[bi]), p3 = [SP.BEAD_X[n], SP.ROWS.y(P.j[n])]
      const pts = P.band === 'BAND1'
        ? [p0, [p0[0] + RT.climb, RT.top], [p3[0], RT.top], p3]
        : [p0, [RT.out, p0[1]], p3]
      return L.route(pts, RT.radius)
    })
  }
  const ROUTES = {}
  SP.grow = (u, pair) => {
    const R = ROUTES[pair] || (ROUTES[pair] = SP.routes(pair))
    return R.map((rt) => { const [x, y] = rt.at(u); return { x, y, r: L.lerp(15, SP.R, u) } })
  }

  // a number's route (its left baseline point): from its place in the specimen straight down the specimen's left
  // column (its left end held, so as it shrinks its right end only moves left of x 1330, away from the measure) to
  // its strip's baseline, then left along that baseline into its gap
  SP.travelRoute = (pair) => {
    const P = SP.PAIRS[pair], D = SP.TRAVEL
    const adv = (size) => L.measure(P.number, { size }).adv
    const base = SP.STRIP_BASE[P.strip]
    const p0 = [SP.NUMBER.x - adv(64), P.base], c = [p0[0], base], q = [SP.GAPX(P.strip, P.gap) - adv(48) / 2, base]
    return L.route([p0, c, q], D.radius)
  }
  SP.travel = (t, t0, pair, dur = SP.TRAVEL.dur) => {
    const P = SP.PAIRS[pair], D = SP.TRAVEL
    const tau = t - t0
    if (tau < 0 || tau > dur) return null
    const rt = SP.travelRoute(pair)
    const e = L.ease('power2.inOut')(tau / dur), [x, base] = rt.at(e)
    // it shrinks to the strip's 48 px over the first `shrink` px of its route (or its drop, if longer), linear
    const k = L.clamp((e * rt.len) / Math.max(D.shrink, Math.abs(P.base - SP.STRIP_BASE[P.strip])))
    return { text: P.number, x, base, size: L.lerp(64, 48, k), a: 1, phase: 'moving' }
  }

  // the 13th gap's link (LINK): drawn on from band 1's last bead, chrome at the line's weight and 40 %, in world px at
  // BAND1, to the outer edge of its dashed ring at How's pitch; the ring comes in over the draw's last 15 %
  L.bandLink = (svg) => {
    const pl = T.P.BAND1, Lk = SP.LINK
    const a = T.at(pl, Lk.from[0], Lk.from[1]), b = T.at(pl, Lk.to[0], Lk.to[1])
    const rr = Lk.ring * pl.s, rw = L.GUESS.width * pl.s, len = Math.hypot(b[0] - a[0], b[1] - a[1])
    const k = (len - rr - rw / 2) / len, e = [L.lerp(a[0], b[0], k), L.lerp(a[1], b[1], k)]
    const path = L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': (Lk.width * pl.s).toFixed(2), 'stroke-opacity': Lk.alpha, 'stroke-linecap': 'round', opacity: 0 }, svg)
    const ring = L.svg('circle', { cx: f2(b[0]), cy: f2(b[1]), r: f2(rr), fill: 'none', stroke: C.chrome, 'stroke-width': f2(rw), 'stroke-opacity': Lk.alpha, 'stroke-dasharray': L.GUESS.beadDash.split(' ').map((v) => f2(+v * pl.s)).join(' '), opacity: 0 }, svg)
    return {
      path, ring, a, b, e,
      draw({ a: al = 1, draw = 1 } = {}) {
        const u = clamp(draw)
        path.setAttribute('d', `M${f2(a[0])} ${f2(a[1])} L${f2(L.lerp(a[0], e[0], u))} ${f2(L.lerp(a[1], e[1], u))}`)
        path.setAttribute('opacity', (u > 0 ? clamp(al) : 0).toFixed(3))
        ring.setAttribute('opacity', (clamp(al) * clamp((u - 0.85) / 0.15)).toFixed(3))
      },
    }
  }

  L.specimen = (svg, { pair = 'leap' } = {}) => {
    const root = L.svg('g', { class: 'specimen', opacity: 0 }, svg)
    const gRows = L.svg('g', {}, root)
    const R = SP.ROWS
    for (let j = 0; j < R.n; j++) {
      L.svg('rect', { x: R.x0, width: R.x1 - R.x0, y: R.y(j) - R.h / 2, height: R.h, fill: C.ink, 'fill-opacity': T.black(j) ? 0.06 : 0.025 }, gRows)
      L.svg('rect', { x: R.x0, width: R.x1 - R.x0, y: R.y(j) + R.h / 2 - 0.5, height: 1, fill: C.ink, 'fill-opacity': 0.06 }, gRows)
    }
    const gPair = L.svg('g', {}, root)
    // one measure, ladder and label per pair, built once
    const per = {}
    for (const [name, P] of Object.entries(SP.PAIRS)) {
      const [y1, y2] = P.j.map((j) => R.y(j))
      const lo = Math.max(y1, y2), hi = Math.min(y1, y2)
      const jLo = Math.min(...P.j), jHi = Math.max(...P.j)
      const ticks = []
      for (let j = jLo; j < jHi; j++) ticks.push(R.y(j) - R.h / 2)
      const rows = []
      for (let j = jLo + 1; j <= jHi; j++) rows.push([R.y(j) - R.h / 2, R.y(j) + R.h / 2])
      const g = L.svg('g', { opacity: 0 }, gPair)
      const meas = L.gapMeasure(g, { x: SP.MEASURE_X, yLo: lo, yHi: hi, ticks: ticks.filter((y) => y < lo && y > hi), rows, rx0: R.x0, rx1: R.x1,
        hair: [[SP.MEASURE_X, y1, SP.BEAD_X[0] - SP.R], [SP.MEASURE_X, y2, SP.BEAD_X[1] - SP.R]] })
      const number = L.label(g, P.number, { x: SP.NUMBER.x, y: P.base, size: SP.NUMBER.size, anchor: 'end', tabular: true })
      const label = L.label(g, P.label, { x: P.labelAt ? P.labelAt[0] : SP.LABEL.x, y: P.labelAt ? P.labelAt[1] : SP.LABEL.y, size: SP.LABEL.size })
      const ladder = L.ladder(g, { letters: P.letters.map(([l, j]) => [l, R.y(j)]), cols: [SP.LADDER_X] })
      per[name] = { g, meas, number, label, ladder }
    }
    const beads = [0, 1].map(() => {
      const g = L.svg('g', { opacity: 0 }, root)
      const halo = L.svg('circle', { r: SP.R + 12, fill: C.blue, 'fill-opacity': 0.18, opacity: 0, 'data-clear-skip': '' }, g)   // LEAD-ANSWERS 103
      const b = L.bead(g, { r: SP.R, color: C.chrome })
      b.halo.setAttribute('opacity', '0')
      return { g, halo, b, col: null }
    })
    const mover = L.text(root, '', { size: 48, tabular: true, opacity: 0 })
    return {
      g: root, per, beads, mover,
      draw({ a = 1, rowsA = SP.DIM, pair: pn = pair, grow = 1, beads: bf = null, measure = null, number = null, label = null, ladder = null, travel = null } = {}) {
        root.setAttribute('opacity', clamp(a).toFixed(3))
        gRows.setAttribute('opacity', clamp(rowsA).toFixed(3))
        for (const [name, o] of Object.entries(per)) {
          const on = name === pn
          o.g.setAttribute('opacity', on ? '1' : '0')
          if (!on) continue
          o.meas.draw(measure || { a: 0 })
          o.number.draw({ a: number ? number.a ?? 1 : 0, scale: number ? number.scale ?? 1 : 1 })
          o.label.draw({ a: label ? label.a ?? 1 : 0 })
          o.ladder.draw(ladder || { a: 0 })
        }
        const pos = pn ? SP.grow(clamp(grow), pn) : null
        beads.forEach((B, i) => {
          const st = bf ? bf(i) || {} : {}
          const ba = pn ? clamp(st.a ?? 1) : 0
          B.g.setAttribute('opacity', ba.toFixed(3))
          if (!pos || ba <= 0) return
          const p = pos[i], sc = (p.r / SP.R) * (st.scale ?? 1)
          B.g.setAttribute('transform', `translate(${f2(p.x)} ${f2(p.y)}) scale(${sc.toFixed(4)})`)
          const lit = clamp(st.lit ?? 0), col = st.color === 'orange' ? C.orange : C.blue
          const key = lit.toFixed(3)
          if (B.col !== key) { B.b.setColor(lit > 0 ? L.mixHex(C.chrome, col, lit) : C.chrome); B.col = key }
          B.halo.setAttribute('fill', col)
          B.halo.setAttribute('opacity', lit.toFixed(3))
        })
        // the travelling number is its own pair's (travel.pair), which may have left as the next pair grows
        const tr = travel && (travel.pair || pn) ? SP.travel(travel.t, travel.t0, travel.pair || pn, travel.dur) : null
        if (tr) {
          if (mover.textContent !== tr.text) L.spellInto(mover, tr.text, 48)
          mover.setAttribute('x', f2(tr.x)); mover.setAttribute('y', f2(tr.base))
          mover.style.fontSize = tr.size.toFixed(2) + 'px'
          mover.setAttribute('opacity', clamp(tr.a).toFixed(3))
        } else mover.setAttribute('opacity', '0')
        return tr
      },
    }
  }
})()
