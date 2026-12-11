/* Find Your Pitch, Lesson 7 kit: the column, the film's persistent actor (HANDOFFS § The column; STORYBOARD
   § Persistent actors, § Codes; KIT-HYGIENE 13). window.L, after frames.js. World px at F0. It replaces Lesson 6's
   column.js (the tease's column, its carry and its flight to the end card, which were that film's): frame 0 of this
   film is that column's last frame, drawn here as one of this column's looks.

   One drawing placed by four numbers: its left edge xL, its width w, its foot yF and its line pitch h. Its 25 lines
   stand at y(n) = yF - h n, n 0 (the lowest note) to 24. Nothing on it names a note.

     L.COLUMN.P            the places: C0 (S1 to S4: x 300 to 660, y 250 to 778), P1 (the chart, S5 and S6), P3 (S7),
                           P4 (S8), card and bare (the mix-up card's small column; S9's first 1.7 s), PR (S12)
     L.COLUMN.place(p)     a place by name, or the object itself; L.COLUMN.mix(a, b, u) between two (an object move)
     L.COLUMN.y(p, n)      a line's y; L.COLUMN.cx(p) its centre line's x; L.COLUMN.at(p, n) -> [x, y] a bead's place
     L.COLUMN.ZONES        the zones as a state (HANDOFFS' table): full { band 1, hatch 1, words 1 }, dim { 0.25,
                           0.25, 0 }, plain { 0, 0, 0 }, card { 1, 1, 0 }; L.COLUMN.zones(a, b, u) between two
     L.COLUMN.LOOK0        frame 0's look (Lesson 6's s13-next `colLook`): row lines and sides at ink 24 %, fills ink
                           2.5 %, the middle half as twelve row bands (chrome 18 %, 4 px apart on screen) with the
                           lines between them out, the six rows at each end at 60 %
     L.COLUMN.slideAt(t, t0)   the three beads' slide to the bracket (1b): seconds since t0 (pass it as beads.slide)
     L.COLUMN.runLit(t, t0, step = 0.08)   (n) => 0..1: a light running up the 25 lines, foot to top

     const co = L.column(svg, { typeLayer = null })   typeLayer: an L.typeLayer for its two words and the bracket's
                           label, which a push enlarges (S1's 1.3x; the chart's 1.1x)
     co.draw({
       place = 'C0', a = 1, px = 1 (one screen px in world px: 1 / the camera's scale, so lines stay 1 px on screen),
       look = 1               0: frame 0's look; 1: the lines look (25 lines at ink 30 %, the outline at ink 24 %);
                              between, the twelve row bands close into the band's one fill as the lines come up (1c)
       linesA = 1, outlineA = 1, lineA: (n) => 0..1 (one line's own multiplier: what crosses a chapter card's ink)
       lit: (n) => 0..1       a line lit to ink 50 % across the column while its note sounds
       band = 1, hatch = 1, hatchDraw = 1 (0..1: the hatch drawing over both ends), words = 1 | [middle, the ends]
                              (L.COLUMN.ZONES gives these three for a state; with look < 1 the band and its edges
                              come up with the look)
       wordSize = 48          the two words' size in world px (36.9 in S1, which F-col shows at 48)
       dim = 0                0..1 under a chapter card or the grown workbench: lines and fills to 25 %, strokes (the
                              outline, the band's edges, the hatch, the bracket) to 10 %, labels hidden
       bare = 0               0..1: the outline's top and foot edges on their own (S9's bare column: no lines)
       beads: { a = 0, slide = null, scale: (i) => k }   the three octave beads (r 14, on the centre line at n 0, 12
                              and 24); slide: seconds since they began to leave for the bracket (each 204 px right,
                              0.6 s, power2.inOut, 0.08 s apart, the foot first, shrinking to r 5 and becoming its tick)
       bracket: { a = 0, ticks = 1 (0: Lesson 6's end ticks, as frame 0; 1: three 12 px ticks centred on the bracket), tickLit:
                              (i) => 0..1, halfLit: (i) => 0..1 (lower, upper), mid = 1 (the middle tick's alpha) }
       labels: (i) => ({ a, dy })   the bracket's three labels in one place ('2 octaves', '2 octaves · 24
                              semitones', 'the whole tune: 9 of 24 semitones'): a switch is L.swap's two results
       t, rings: [{ t, at: 'bead' | 'tick', i }]   echo rings (the top bead's on "more"; the top tick's on "highest")
     })
     co.el                  its elements, for a probe: sides, lines, band, edges, hatch, words, beads, bracket, ticks, labels
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp

  const P = {
    C0: { xL: 300, w: 360, yF: 778, h: 22 },
    P1: { xL: 360, w: 220, yF: 648, h: 22 },
    P3: { xL: 520, w: 414, yF: 727, h: 25.3 },
    P4: { xL: 420, w: 280, yF: 758, h: 22 },
    card: { xL: 760, w: 174, yF: 604, h: 14 },
    bare: { xL: 760, w: 174, yF: 604, h: 14 },
    PR: { xL: 360, w: 220, yF: 668, h: 22 },
  }
  const CO = (L.COLUMN = {
    P, N: 24,
    place: (p) => { const v = typeof p === 'string' ? P[p] : p; if (!v) throw new Error('L.COLUMN: no place ' + p); return v },
    mix: (a, b, u) => { const A = CO.place(a), B = CO.place(b); return { xL: lerp(A.xL, B.xL, u), w: lerp(A.w, B.w, u), yF: lerp(A.yF, B.yF, u), h: lerp(A.h, B.h, u) } },
    y: (p, n) => { const v = CO.place(p); return v.yF - v.h * n },
    cx: (p) => { const v = CO.place(p); return v.xL + v.w / 2 },
    at: (p, n) => [CO.cx(p), CO.y(p, n)],
    LOOK0: { line: 0.24, fill: 0.025, ends: 0.6, gap: 4, band: 0.18 },
    LINE: { a: 0.3, outline: 0.24, lit: 0.5 },
    ZONE: { n0: 6, n1: 18, band: 0.14, edge: 2, hatch: 0.3, gap: 8 },
    ZONES: { full: { band: 1, hatch: 1, words: 1 }, dim: { band: 0.25, hatch: 0.25, words: 0 }, plain: { band: 0, hatch: 0, words: 0 }, card: { band: 1, hatch: 1, words: 0 } },
    zones: (a, b, u) => { const A = typeof a === 'string' ? CO.ZONES[a] : a, B = typeof b === 'string' ? CO.ZONES[b] : b; return { band: lerp(A.band, B.band, u), hatch: lerp(A.hatch, B.hatch, u), words: lerp(A.words, B.words, u) } },
    WORDS: { texts: ['middle', 'the ends'], n: [12, 21], size: 48, gap: 16, cap: 0.705 },
    BEADS: { n: [0, 12, 24], r: 14 },
    // the bracket (C0 only): 24 px right of the column; its ticks 10 px; the beads' slide to it
    // tick0: Lesson 6's end ticks (frame 0: 10 px, pointing at the column); tick: the three ticks the beads become,
    // 12 px centred on the bracket (tools/board-geom.py's 678 to 690; HANDOFFS' prose says 10)
    BRACKET: { dx: 24, tick0: 10, tick: 12, slide: { dur: 0.6, stagger: 0.08, ease: 'power2.inOut', r: 5, fade: 0.15 } },
    LABELS: { texts: ['2 octaves', '2 octaves · 24 semitones', 'the whole tune: 9 of 24 semitones'], dx: 44, dy: 12, size: 40 },
    NOTE_R: { C0: 12, chart: 10, guide: 5 },
  })
  CO.slideAt = (t, t0) => (t >= t0 ? t - t0 : null)
  CO.runLit = (t, t0, step = 0.08) => (n) => L.lit(t, t0 + step * n)

  L.column = (svg, { typeLayer = null } = {}) => {
    const root = L.svg('g', { class: 'column', opacity: 0 }, svg)
    const typeHost = typeLayer ? L.svg('g', { class: 'column-type', opacity: 0 }, typeLayer.g) : root
    const N = CO.N, Z = CO.ZONE, K0 = CO.LOOK0
    const gFill = L.svg('g', {}, root)
    const fills = []
    for (let j = 0; j < N; j++) fills.push(L.svg('rect', { fill: C.ink, 'fill-opacity': K0.fill }, gFill))
    const band = L.svg('rect', { fill: C.ink, 'fill-opacity': Z.band }, root)
    const gBands = L.svg('g', {}, root)
    const bands = []
    for (let j = Z.n0; j < Z.n1; j++) bands.push({ j, el: L.svg('rect', { fill: C.chrome, 'fill-opacity': K0.band }, gBands) })
    const hatch = [0, 1].map(() => L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-opacity': Z.hatch, 'data-clear-zone': '' }, root))
    const gLines = L.svg('g', { class: 'column-lines' }, root)
    const lines = []
    for (let n = 0; n <= N; n++) lines.push(L.svg('rect', { fill: C.ink }, gLines))
    // strokes (the board's, and tools/clearance.mjs's): the outline's two sides, its own top and foot, the band's edges
    const sides = [0, 1].map(() => L.svg('line', { stroke: C.ink, 'stroke-opacity': CO.LINE.outline }, root))
    const caps = [0, 1].map(() => L.svg('line', { stroke: C.ink, 'stroke-opacity': CO.LINE.outline }, root))
    const edges = [0, 1].map(() => L.svg('line', { stroke: C.chrome, 'stroke-width': Z.edge }, root))
    const seg = (el, x1, y1, x2, y2) => { el.setAttribute('x1', f2(x1)); el.setAttribute('y1', (+y1).toFixed(3)); el.setAttribute('x2', f2(x2)); el.setAttribute('y2', (+y2).toFixed(3)) }
    // the bracket: two halves and three ticks, each its own stroke so each can light
    const gBr = L.svg('g', { opacity: 0 }, root)
    const halves = [0, 1].map(() => L.svg('line', { stroke: C.chrome, 'stroke-width': 2, 'stroke-linecap': 'round' }, gBr))
    const ticks = [0, 1, 2].map(() => L.svg('line', { stroke: C.chrome, 'stroke-width': 2, 'stroke-linecap': 'round' }, gBr))
    const echo = L.echoRings(root, { grow: 2 })
    const beads = CO.BEADS.n.map(() => { const b = L.bead(root, { r: CO.BEADS.r, color: C.chrome }); b.halo.setAttribute('visibility', 'hidden'); return b })
    const words = CO.WORDS.texts.map((tx) => L.text(typeHost, tx, { size: CO.WORDS.size, anchor: 'end', opacity: 0 }))
    const labels = CO.LABELS.texts.map((tx) => L.text(typeHost, tx, { size: CO.LABELS.size, opacity: 0, overlap: true }))
    let hatchKey = ''
    const rect = (el, x, y, w, h) => { el.setAttribute('x', f2(x)); el.setAttribute('y', (+y).toFixed(3)); el.setAttribute('width', f2(Math.max(0, w))); el.setAttribute('height', (+h).toFixed(3)) }

    const S = {
      g: root, typeHost,
      el: { sides, caps, lines, fills, band, bands: bands.map((b) => b.el), edges, hatch, words, beads, halves, ticks, labels },
      draw({ place = 'C0', a = 1, px = 1, look = 1, linesA = 1, outlineA = 1, lineA = null, lit = null, band: bA = 1, hatch: hA = 1, hatchDraw = 1, words: wA = 1,
        wordSize = CO.WORDS.size, dim = 0, bare = 0, beads: bd = null, bracket: br = null, labels: lb = null, t = null, rings = null } = {}) {
        const pl = CO.place(place)
        L.show(root, a)
        if (typeHost !== root) L.show(typeHost, a)
        if (a <= 0.0005) return
        const x0 = pl.xL, w = pl.w, y = (n) => pl.yF - pl.h * n
        const lk = clamp(look), dm = clamp(dim), dLine = lerp(1, 0.25, dm), dStroke = lerp(1, 0.1, dm), dLabel = 1 - dm
        // frame 0's fills (ink 2.5 %; the six rows at each end at 60 %), gone in the lines look
        L.show(gFill, (1 - lk) * dLine)
        if (lk < 1) fills.forEach((el, j) => { rect(el, x0, y(j + 1), w, pl.h); el.setAttribute('opacity', j < Z.n0 || j >= Z.n1 ? K0.ends : 1) })
        // the twelve row bands, closing into the band's one fill as the look turns
        L.show(gBands, (1 - lk) * dLine)
        if (lk < 1) {
          const e = (K0.gap / 2) * px * (1 - lk)
          bands.forEach((b) => rect(b.el, x0, y(b.j + 1) + e, w, pl.h - 2 * e))
        }
        const bandA = clamp(bA) * lk
        L.show(band, bandA * dLine)
        rect(band, x0, y(Z.n1), w, y(Z.n0) - y(Z.n1))
        edges.forEach((el, i) => { seg(el, x0, y(i ? Z.n1 : Z.n0), x0 + w, y(i ? Z.n1 : Z.n0)); L.show(el, bandA * dStroke) })
        // the hatch over both ends: 1 px on screen, 30 %; drawn on from the top left
        const hAa = clamp(hA) * lk * dStroke
        hatch.forEach((el) => L.show(el, hAa))
        if (hAa > 0.0005) {
          const key = [x0, w, pl.yF, pl.h, clamp(hatchDraw).toFixed(3)].join(',')
          if (key !== hatchKey) {
            hatchKey = key
            const boxes = [[x0, y(N), x0 + w, y(Z.n1)], [x0, y(Z.n0), x0 + w, y(0)]]
            hatch.forEach((el, i) => el.setAttribute('d', L.hatchD(...boxes[i], Z.gap, clamp(hatchDraw))))
          }
          hatch.forEach((el) => el.setAttribute('stroke-width', px.toFixed(4)))
        }
        // the 25 lines: frame 0's (24 %; the ends' at 60 %; those between the row bands out) to the lines look's 30 %
        L.show(gLines, clamp(linesA) * dLine)
        lines.forEach((el, n) => {
          const a0 = K0.line * (n === 0 || n === Z.n1 ? 1 : n > Z.n0 && n < Z.n1 ? 0 : K0.ends)
          let al = lerp(a0, CO.LINE.a, lk)
          const lt = lit ? clamp(lit(n)) : 0
          if (lt > 0) al = lerp(al, CO.LINE.lit, lt)
          rect(el, x0, y(n) - px / 2, w, px)
          el.setAttribute('fill-opacity', (al * (lineA ? clamp(lineA(n)) : 1)).toFixed(4))
        })
        // the outline: two sides (the lines n 0 and n 24 close it); its own top and foot edges for the bare column
        sides.forEach((el, i) => { seg(el, x0 + i * w, y(N), x0 + i * w, y(0)); el.setAttribute('stroke-width', px.toFixed(4)); L.show(el, clamp(outlineA) * dStroke) })
        caps.forEach((el, i) => { seg(el, x0, y(i ? N : 0), x0 + w, y(i ? N : 0)); el.setAttribute('stroke-width', px.toFixed(4)); L.show(el, clamp(bare) * clamp(outlineA) * dStroke) })
        // the two words: right-aligned 16 px left of the column, level with the lines n 12 and n 21
        words.forEach((el, i) => {
          const wa = (Array.isArray(wA) ? wA[i] : wA) * dLabel
          L.show(el, wa)
          if (wa <= 0.0005) return
          el.setAttribute('x', f2(x0 - CO.WORDS.gap)); el.setAttribute('y', f2(y(CO.WORDS.n[i]) + (CO.WORDS.cap * wordSize) / 2))
          if (el.__size !== wordSize) { el.style.fontSize = wordSize + 'px'; el.__size = wordSize }
        })
        // the bracket and the three beads that become its ticks
        const bx = x0 + w + CO.BRACKET.dx, SL = CO.BRACKET.slide, cxb = x0 + w / 2
        const us = [0, 1, 2].map((i) => { const tau = bd && bd.slide != null ? bd.slide - SL.stagger * i : -1; return { tau, u: tau < 0 ? 0 : L.ease(SL.ease)(clamp(tau / SL.dur)), k: clamp((tau - (SL.dur - SL.fade)) / SL.fade) } })
        const bra = br ? clamp(br.a ?? 1) * dStroke : 0
        L.show(gBr, bra)
        if (bra > 0.0005) {
          const tk = clamp(br.ticks ?? 1), T0 = CO.BRACKET.tick0, T = CO.BRACKET.tick
          halves.forEach((el, i) => {
            el.setAttribute('x1', f2(bx)); el.setAttribute('x2', f2(bx)); el.setAttribute('y1', f2(y(i ? 12 : 0))); el.setAttribute('y2', f2(y(i ? 24 : 12)))
            el.setAttribute('stroke', L.mixHex(C.chrome, C.ink, br.halfLit ? clamp(br.halfLit(i)) : 0))
          })
          ticks.forEach((el, i) => {
            // frame 0: Lesson 6's bracket, its two end ticks pointing at the column; then three ticks centred on it
            const k = Math.max(tk, us[i].k)
            const xa = lerp(bx - T0, bx - T / 2, k), xb = lerp(bx, bx + T / 2, k)
            el.setAttribute('x1', f2(xa)); el.setAttribute('x2', f2(xb)); el.setAttribute('y1', f2(y(CO.BEADS.n[i]))); el.setAttribute('y2', f2(y(CO.BEADS.n[i])))
            el.setAttribute('opacity', (i === 1 ? k * clamp(br.mid ?? 1) : 1).toFixed(3))
            el.setAttribute('stroke', L.mixHex(C.chrome, C.ink, br.tickLit ? clamp(br.tickLit(i)) : 0))
          })
        }
        beads.forEach((b, i) => {
          const ba = bd ? clamp(bd.a ?? 1) * (1 - us[i].k) * dStroke : 0
          const r = lerp(CO.BEADS.r, SL.r, us[i].u) * (bd && bd.scale ? bd.scale(i) : 1)
          L.bead4.place(b, ba > 0.0005 ? { x: lerp(cxb, bx, us[i].u), y: y(CO.BEADS.n[i]), a: ba, scale: r / CO.BEADS.r } : null)
        })
        labels.forEach((el, i) => {
          const s = lb ? lb(i) || {} : {}
          const la = clamp(s.a ?? 0) * dLabel
          L.show(el, la)
          if (la > 0.0005) { el.setAttribute('x', f2(x0 + w + CO.LABELS.dx)); el.setAttribute('y', f2(y(12) + CO.LABELS.dy + (s.dy || 0))) }
        })
        if (t != null && rings) echo.draw(t, rings.map((r) => r.at === 'tick' ? { t: r.t, x: bx, y: y(CO.BEADS.n[r.i ?? 2]), r: 6 } : { t: r.t, x: cxb, y: y(CO.BEADS.n[r.i ?? 2]), r: CO.BEADS.r }), 1 / px)
        else echo.draw(-1, [])
      },
    }
    return S
  }
})()
