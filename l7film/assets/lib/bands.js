/* Find Your Pitch, Lesson 7 kit: chapter 5's six bands and two singers (HANDOFFS § Chapter 5; STORYBOARD 9a to 9j,
   12e, 12f). window.L, after gauge.js. World px at F0 (chapter 5 and the recap's card 3 are shot from F0, still).
   Two drawings that never stand in one frame: the bands on a wide pitch axis (12 px a semitone), the singers on a
   scale of their own (18 px a semitone). No note name is on either.

     L.BANDS              LO (each type's lowest note, never shown), NAMES, x(i) = 222 + 252 i, W 216, top(i) and
                          foot(i) (Bass 370 to 658 ... Soprano 130 to 418: 24 semitones each), SOFT 12 (the sides and
                          the fill, ink 8 %, fade out over each end's last 12 px: never a closed box; group C's fix
                          pass, LEAD-ANSWERS 157 item 3: the resting fill 8 %, was 2.5 %), the names
                          (Outfit 600 48, ink, centred, baseline 24 px over the band's top; "Mezzo-soprano" in two
                          lines, "Mezzo-" over "soprano", 52 px apart), the middle beads (r 12, at the band's middle),
                          COLUMN (the mix-up card's column, x 760 to 934, y 268 to 604, which the six step out of),
                          STEP (0.4 s each, power2.inOut, 0.18 s apart, low to high), OVERLAP (ink 10 %: 157 item 3, each
                          neighbouring pair's shared rows shaded inside each band's own column, feathered OVER_FEATHER
                          12 px at their top and foot, never across the gap), LIT_FILL (20 %: a band lit lights its
                          fill, not its sides, 157 item 6), TAGS (her
                          dashed "tenor?" and "alto?", Outfit 600 36, at Tenor's and Alto's name places), WORDS (the
                          shelf's texts)
     L.BANDS.stepOut(t, t0) -> (i) => 0..1     each outline's way from the column's box to its band's
     const bd = L.bands(svg)
     bd.draw({ a = 1, out: (i) => 0..1 = 1 (0: on the column's box, a closed 2 px outline; 1: on its band's),
               open: (i) => 0..1 = by `out` (0 a closed outline, 1 the soft ends: open by the first 10 % of the way,
               so no closed box flies through a band that has landed, 157 item 3), bands: (i) => ({ a, lit (its fill
               from FILL to LIT_FILL; the sides stay chrome), stretch (px each end reaches further; the names ride
               the top's) }), names: (i) => alpha, beads: (i) => ({ a, lit, scale }), overlaps: (k) => alpha (the
               five neighbouring pairs, each a group of two shaded rects), t, rings: [{ t, i }] (a middle bead's
               echo ring, r 12 to 24) })

     L.SINGERS            BAR (y 150 to 636, 260 px wide; the two together x 700 to 1220: one 520 px bar with no
                          seam), ENDS (where the two halves part to: s9 A x 440, B x 1220; s12 A x 380, B x 1280),
                          TAGS ('Singer A', 'Singer B', Outfit 600 36, ink, baseline 128, each over its half),
                          BRACKET (3 px chrome, 14 px right of its bar: A from y 510 up to y 294, B from y 582 up to
                          y 366), LABELS ('could be a soprano', 'could be a mezzo-soprano', Outfit 600 40, centred
                          under each bar, baseline 692), PART (0.8 s, power2.inOut), SPAN (fix round 01, LEAD-ANSWERS
                          114: each bracketed span also filled inside its bar, chrome at 50 % over the bar's own 10 %,
                          drawn up with its bracket; measured against the bar's fill on the room at 9i: 3.35:1 (A) and
                          3.42:1 (B), over the 3:1 a graphical object needs; 45 % read 2.99:1. In chrome, so not "lit",
                          which stays the drawing's middle only, call 26), ROWS (fix round 02, LEAD-ANSWERS 132: the bar
                          draws its semitone rows as the column draws its own, in place of one fill: a band a semitone on
                          its 18 px pitch, 4 px apart (each 14 px, 2 px in from the outline at the ends), chrome at the
                          bar's 10 %; 27 rows, y(m) = 636 - 18 (m - 57). Each half keeps its rows when it parts, and each
                          comfortable span fills its own rows, A rows 7 to 18 and B rows 3 to 14, at 50 % over them)
     const sg = L.singers(svg)
     sg.draw({ a = 1, up = 1 (0..1: the bar drawn up from its foot), part = 0 (0..1: parted down its middle),
               ends = 's9' | 's12', tags: (i) => alpha, lit: (i) => 0..1 (a bar lit by its outline, never its fill),
               brackets: (i) => ({ a, draw }) (its span's fill is drawn with it), labels: (i) => alpha })
     bd.el, sg.el         for a probe
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp

  const LO = [40, 43, 48, 53, 57, 60]
  const B = (L.BANDS = {
    LO, NAMES: ['Bass', 'Baritone', 'Tenor', 'Alto', 'Mezzo-soprano', 'Soprano'],
    x: (i) => 222 + 252 * i, W: 216, cx: (i) => 222 + 252 * i + 108,
    top: (i) => 658 - 12 * (LO[i] + 24 - 40), foot: (i) => 658 - 12 * (LO[i] - 40),
    SOFT: 12, FILL: 0.08, LIT_FILL: 0.2, SIDE: 2, NAME: { size: 48, dy: -24, pitch: 52 }, BEAD: 12,
    COLUMN: [760, 268, 934, 604], STEP: { dur: 0.4, stagger: 0.18, ease: 'power2.inOut' }, OVERLAP: 0.1, OVER_FEATHER: 12,
    TAGS: [{ text: 'tenor?', i: 2 }, { text: 'alto?', i: 3 }], TAG_SIZE: 36,
    WORDS: {
      chip: { text: 'voice type: a name for a kind of voice', x: 250, y: 742, size: 32 },
      summary: { parts: ['1 range', ' · 2 comfortable middles', ' · 2 labels'], x: 960, y: 780, size: 40 },
      last: [{ text: 'a label, not a box', x: 250, y: 742, size: 56, family: 'serif' }, { text: 'the spans overlap', x: 660, y: 742, size: 36 }, { text: 'broad bands; books draw them differently', x: 1020, y: 742, size: 30, family: 'inter', weight: 400 }],
    },
  })
  B.stepOut = (t, t0) => (i) => L.prog(t, t0 + B.STEP.stagger * i, B.STEP.dur, B.STEP.ease)

  L.bands = (svg) => {
    const root = L.svg('g', { class: 'bands', opacity: 0 }, svg)
    const defs = L.svg('defs', {}, root)
    const gOver = L.svg('g', {}, root)
    // each pair's shared rows (top of the lower band to foot of the higher), shaded inside each of the two bands' own
    // columns, feathered OVER_FEATHER px at the top and foot, never across the gap (157 item 3)
    const overlaps = [0, 1, 2, 3, 4].map((k) => {
      const g = L.svg('g', { opacity: 0 }, gOver), y0 = B.top(k), y1 = B.foot(k + 1), h = y1 - y0, id = L.uid('over')
      const gr = L.svg('linearGradient', { id, gradientUnits: 'userSpaceOnUse', x1: 0, x2: 0, y1: y0, y2: y1 }, defs)
      const e = B.OVER_FEATHER / h
      ;[[0, 0], [e, 1], [1 - e, 1], [1, 0]].forEach(([o, a]) => L.svg('stop', { offset: o.toFixed(5), 'stop-color': C.ink, 'stop-opacity': a }, gr))
      ;[k, k + 1].forEach((j) => L.svg('rect', { x: B.x(j), width: B.W, y: y0, height: h, fill: `url(#${id})`, 'fill-opacity': B.OVERLAP }, g))
      return g
    })
    const echo = L.echoRings(root, { grow: 2, max: 6 })
    const items = B.NAMES.map((name, i) => {
      const id = L.uid('band')
      const g = L.svg('g', { opacity: 0 }, root)
      const mk = (sfx, color) => {
        const gr = L.svg('linearGradient', { id: id + sfx, gradientUnits: 'userSpaceOnUse', x1: 0, x2: 0 }, defs)
        return { gr, stops: [0, 1, 2, 3].map(() => L.svg('stop', { 'stop-color': color }, gr)) }
      }
      const gS = mk('-s', C.chrome), gF = mk('-f', C.ink)
      const fill = L.svg('rect', { fill: `url(#${id}-f)`, 'fill-opacity': B.FILL }, g)
      const sides = [0, 1].map(() => L.svg('line', { stroke: `url(#${id}-s)`, 'stroke-width': B.SIDE }, g))
      const caps = [0, 1].map(() => L.svg('line', { stroke: C.chrome, 'stroke-width': B.SIDE }, g))
      const nameEls = name === 'Mezzo-soprano'
        ? ['Mezzo-', 'soprano'].map((tx, k) => L.text(root, tx, { x: B.cx(i), y: B.top(i) + B.NAME.dy - B.NAME.pitch * (1 - k), size: B.NAME.size, anchor: 'middle', opacity: 0, overlap: true }))
        : [L.text(root, name, { x: B.cx(i), y: B.top(i) + B.NAME.dy, size: B.NAME.size, anchor: 'middle', opacity: 0 })]
      return { g, gS, gF, fill, sides, caps, nameEls }
    })
    const beads = B.NAMES.map(() => L.noteBead(root, { r: B.BEAD, color: C.chrome }))
    return {
      g: root,
      el: { sides: items.map((it) => it.sides), names: items.map((it) => it.nameEls), beads: beads.map((b) => b.bead.core), overlaps },
      draw({ a = 1, out = null, open = null, bands = null, names = null, beads: bf = null, overlaps: ov = null, t = null, rings = null } = {}) {
        L.show(root, a)
        if (a <= 0.0005) return
        items.forEach((it, i) => {
          const s = bands ? bands(i) || {} : {}
          const u = out ? clamp(out(i)) : 1, op = open ? clamp(open(i)) : clamp(u / 0.1), st = s.stretch || 0
          const x0 = lerp(B.COLUMN[0], B.x(i), u), x1 = lerp(B.COLUMN[2], B.x(i) + B.W, u)
          const y0 = lerp(B.COLUMN[1], B.top(i), u) - st, y1 = lerp(B.COLUMN[3], B.foot(i), u) + st
          L.show(it.g, (s.a ?? 1) * (out && out(i) <= 0 ? 0 : 1))
          const col = C.chrome, soft = Math.min(B.SOFT + st, (y1 - y0) / 2)
          it.fill.setAttribute('fill-opacity', lerp(B.FILL, B.LIT_FILL, clamp(s.lit ?? 0)).toFixed(4))
          for (const gd of [it.gS, it.gF]) {
            gd.gr.setAttribute('y1', f2(y0)); gd.gr.setAttribute('y2', f2(y1))
            const o = [0, soft / (y1 - y0), 1 - soft / (y1 - y0), 1], al = [1 - op, 1, 1, 1 - op]
            gd.stops.forEach((sp, k) => { sp.setAttribute('offset', o[k].toFixed(5)); sp.setAttribute('stop-opacity', al[k].toFixed(3)) })
          }
          it.gS.stops.forEach((sp) => sp.setAttribute('stop-color', col))
          it.fill.setAttribute('x', f2(x0)); it.fill.setAttribute('width', f2(x1 - x0)); it.fill.setAttribute('y', f2(y0)); it.fill.setAttribute('height', f2(y1 - y0))
          it.sides.forEach((el, k) => { const x = f2(k ? x1 : x0); el.setAttribute('x1', x); el.setAttribute('x2', x); el.setAttribute('y1', f2(y0)); el.setAttribute('y2', f2(y1)) })
          it.caps.forEach((el, k) => { const y = f2(k ? y1 : y0); el.setAttribute('x1', f2(x0)); el.setAttribute('x2', f2(x1)); el.setAttribute('y1', y); el.setAttribute('y2', y); el.setAttribute('stroke', col); L.show(el, 1 - op) })
          it.nameEls.forEach((el) => { L.show(el, names ? names(i) : 0); if (st) el.setAttribute('transform', `translate(0 ${f2(-st)})`); else el.removeAttribute('transform') })
          const b = bf ? bf(i) || {} : { a: 0 }
          beads[i].draw((b.a ?? 1) > 0.0005 ? { x: B.cx(i), y: B.top(i) + 144, r: B.BEAD, a: b.a ?? 1, color: C.chrome, lit: b.lit ?? 0, scale: b.scale ?? 1 } : null)
        })
        overlaps.forEach((el, k) => L.show(el, ov ? ov(k) : 0))
        if (t != null && rings) echo.draw(t, rings.map((r) => ({ t: r.t, x: B.cx(r.i), y: B.top(r.i) + 144, r: B.BEAD })))
        else echo.draw(-1, [])
      },
    }
  }

  const S = (L.SINGERS = {
    BAR: { y0: 150, y1: 636, w: 260, x0: 700 },
    ENDS: { s9: [440, 1220], s12: [380, 1280] },
    TAGS: { texts: ['Singer A', 'Singer B'], y: 128, size: 36 },
    BRACKET: { dx: 14, w: 3, tick: 8, span: [[510, 294], [582, 366]] },
    LABELS: { texts: ['could be a soprano', 'could be a mezzo-soprano'], y: 692, size: 40 },
    PART: { dur: 0.8, ease: 'power2.inOut' }, FILL: 0.1, SPAN: 0.5,
    ROWS: { pitch: 18, gap: 4 },
  })
  const NROWS = Math.round((S.BAR.y1 - S.BAR.y0) / S.ROWS.pitch)
  // row j's band: its semitone's 18 px less 2 px at each side, cut to y >= top (the bar drawn up, a span drawn up)
  const rowBand = (el, x0, j, top) => {
    const ya = S.BAR.y1 - S.ROWS.pitch * (j + 1) + S.ROWS.gap / 2, yb = S.BAR.y1 - S.ROWS.pitch * j - S.ROWS.gap / 2, y = Math.max(ya, top)
    if (yb - y <= 0.01) { L.show(el, 0); return }
    L.show(el, 1)
    el.setAttribute('x', f2(x0)); el.setAttribute('width', S.BAR.w); el.setAttribute('y', f2(y)); el.setAttribute('height', f2(yb - y))
  }
  L.singers = (svg) => {
    const root = L.svg('g', { class: 'singers', opacity: 0 }, svg)
    const halves = [0, 1].map((i) => {
      const g = L.svg('g', {}, root)
      // the bar's semitone rows (LEAD-ANSWERS 132), and over them the comfortable span's own rows (drawn with its bracket)
      const rows = Array.from({ length: NROWS }, () => L.svg('rect', { fill: C.chrome, 'fill-opacity': S.FILL }, g))
      const [ya, yb] = S.BRACKET.span[i], j0 = Math.round((S.BAR.y1 - ya) / S.ROWS.pitch), j1 = Math.round((S.BAR.y1 - yb) / S.ROWS.pitch)
      const span = L.svg('g', { class: 'singer-span', opacity: 0 }, g)
      const spanRows = Array.from({ length: j1 - j0 }, (_, k) => ({ j: j0 + k, el: L.svg('rect', { fill: C.chrome, 'fill-opacity': S.SPAN }, span) }))
      const outer = L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': 2, 'stroke-linejoin': 'miter' }, g)
      const inner = L.svg('line', { stroke: C.chrome, 'stroke-width': 2 }, g)
      const tag = L.text(root, S.TAGS.texts[i], { y: S.TAGS.y, size: S.TAGS.size, anchor: 'middle', opacity: 0 })
      const brLine = L.svg('line', { stroke: C.chrome, 'stroke-width': S.BRACKET.w, 'stroke-linecap': 'round' }, root)
      const brTicks = L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': S.BRACKET.w, 'stroke-linecap': 'round' }, root)
      const label = L.text(root, S.LABELS.texts[i], { y: S.LABELS.y, size: S.LABELS.size, anchor: 'middle', opacity: 0 })
      return { g, rows, span, spanRows, outer, inner, tag, brLine, brTicks, label }
    })
    return {
      g: root,
      el: { bars: halves.map((h) => [h.outer, h.inner]), tags: halves.map((h) => h.tag), brackets: halves.map((h) => h.brLine), spans: halves.map((h) => h.span), rows: halves.map((h) => h.rows), spanRows: halves.map((h) => h.spanRows.map((r) => r.el)), labels: halves.map((h) => h.label) },
      draw({ a = 1, up = 1, part = 0, ends = 's9', tags = null, lit = null, brackets = null, labels = null } = {}) {
        L.show(root, a)
        if (a <= 0.0005) return
        const E = typeof ends === 'string' ? S.ENDS[ends] : ends, pu = clamp(part), uu = clamp(up)
        const y1 = S.BAR.y1, y0 = lerp(y1, S.BAR.y0, uu)
        halves.forEach((h, i) => {
          const x0 = lerp(S.BAR.x0 + i * S.BAR.w, E[i], pu), x1 = x0 + S.BAR.w, cx = x0 + S.BAR.w / 2
          L.show(h.g, uu > 0 ? 1 : 0)
          h.rows.forEach((el, j) => rowBand(el, x0, j, y0))
          // three sides while the two stand as one bar; the inner side comes as they part
          const xo = i ? x1 : x0, xi = i ? x0 : x1
          h.outer.setAttribute('d', `M${f2(xi)} ${f2(y0)}L${f2(xo)} ${f2(y0)}L${f2(xo)} ${f2(y1)}L${f2(xi)} ${f2(y1)}`)
          h.inner.setAttribute('x1', f2(xi)); h.inner.setAttribute('x2', f2(xi)); h.inner.setAttribute('y1', f2(y0)); h.inner.setAttribute('y2', f2(y1))
          L.show(h.inner, clamp(pu * 8))
          const col = L.mixHex(C.chrome, C.ink, lit ? clamp(lit(i)) : 0)
          h.outer.setAttribute('stroke', col); h.inner.setAttribute('stroke', col)
          const ta = tags ? clamp(tags(i)) : 0
          L.show(h.tag, ta)
          if (ta > 0.0005) h.tag.setAttribute('x', f2(cx))
          const br = brackets ? brackets(i) || {} : { a: 0 }
          const ba = clamp(br.a ?? 1), bu = clamp(br.draw ?? 1), bx = x1 + S.BRACKET.dx, [ya, yb] = S.BRACKET.span[i]
          L.show(h.brLine, bu > 0 ? ba : 0); L.show(h.brTicks, bu > 0 ? ba : 0); L.show(h.span, bu > 0 ? ba : 0)
          if (ba > 0.0005 && bu > 0) {
            const ye = lerp(ya, yb, bu)
            h.spanRows.forEach((r) => rowBand(r.el, x0, r.j, ye))
            h.brLine.setAttribute('x1', f2(bx)); h.brLine.setAttribute('x2', f2(bx)); h.brLine.setAttribute('y1', f2(ya)); h.brLine.setAttribute('y2', f2(ye))
            h.brTicks.setAttribute('d', `M${f2(bx - S.BRACKET.tick)} ${f2(ya)}L${f2(bx)} ${f2(ya)}` + (bu >= 1 ? `M${f2(bx - S.BRACKET.tick)} ${f2(yb)}L${f2(bx)} ${f2(yb)}` : ''))
          }
          const la = labels ? clamp(labels(i)) : 0
          L.show(h.label, la)
          if (la > 0.0005) h.label.setAttribute('x', f2(cx))
        })
      },
    }
  }
})()
