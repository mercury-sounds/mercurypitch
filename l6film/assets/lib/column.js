/* Find Your Pitch, Lesson 6 kit: the column, Lesson 7's two octaves in the tease (HANDOFFS § The tease and the
   end card; § The cuts, S12 to S13 and S13 to S14; STORYBOARD 12k, 13a, 13b, 14). window.L, after tease.js.
   World px at F0. A drawing with no claim on it: no note name, no key shading, no tune (BRIEF, Must never
   appear; FACTS § 4).

     L.COLUMN           ROWS 24 rows of 22, x 300 to 660, y 250 to 778 (row j from the foot: y 778 - 22 (j + 1) to
                        778 - 22 j), fills ink 2.5 %, lines ink 6 % (no black-key shading: no key is named); BEADS
                        three chrome beads r 14 on its centre line x 480, at y 778, 514 and 250; the first octave is
                        its lower twelve rows (y 514 to 778), the second a copy of it (its rows and its top bead)
                        that RISEs 264 px out of it (power2.out, 0.4 s); BRACKET a 2 px chrome bracket (vertical) at
                        x 684 from y 778 to 514, growing to 250; LABEL1 'an octave · 12' Outfit 600 36 ink x 704
                        baseline 658, LABEL2 '2 octaves' Outfit 600 40 ink x 704 baseline 526 (a switch); MIDDLE (the
                        middle half, rows 6 to 17, y 646 to 382, at ink 14 % with a 2 px chrome edge top and bottom;
                        the six rows at each end at 40 % of their rest); RING (the top bead's echo ring reaches r 28);
                        WORDS (hud: the kicker 'NEXT TIME'; the tease line 'Books often give a voice type two
                        octaves.' Outfit 600 44 ink x 780 baseline 330; Lesson 7's hook, serif italic 60 ink, x 780,
                        'Why is your comfortable middle' baseline 330 and 'worth more than your highest note?' 410);
                        END the end card's place for it, x' = 1425 + 0.45 x, y' = 37.5 + 0.45 y (x 1560 to 1722, y 150
                        to 388), its bracket and labels gone
     L.COLUMN.carry(T, t0 = L.cue('card', 'start', 1.62)) -> null | [{ x, y, r }, { x, y, r }]
                        S12 to S13, one curve both scenes draw from film time T: the Leap card's two glyph beads, from
                        (1072, 507) and (1090, 495) where the drift left them, growing from r 8 to r 14, to the
                        column's ends (480, 778) and (480, 514) 1.6 s later (power2.inOut), each a cubic bowed 40 px
                        down; null before t0; landed (u 1) after
     L.COLUMN.shrink(T, t0 = L.cue('end', 'start', -0.31)) -> 0..1, and L.COLUMN.place(u) -> { s, dx, dy }
                        S13 to S14: the column's flight to the end card's box over 1.2 s (power2.inOut), from film time
     const co = L.column(svg)
     co.draw({ a = 1, rowsA = 1 (the first octave's rows), second = 0 (0..1 the second octave's rise, and its rows'
               alpha), beads: (i) => ({ a, scale, sx, sy (a landing squash: L.bead4.squash) }), carried = null (the
               two carried beads' { x, y, r } in flight: drawn instead of beads 0 and 1), bracket: { a, to = 514 },
               label1: { a, dy }, label2: { a, dy }, middle = 0 (0..1 the middle half lit, the ends dimmed), place =
               null, t, rings: [{ t }] (the top bead's echo) })
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  const CO = (L.COLUMN = {
    ROWS: { x0: 300, x1: 660, n: 24, h: 22, foot: 778, top: 250, y0: (j) => 778 - 22 * (j + 1), y1: (j) => 778 - 22 * j },
    BEADS: [{ x: 480, y: 778 }, { x: 480, y: 514 }, { x: 480, y: 250 }], R: 14,
    RISE: { dy: 264, dur: 0.4, ease: 'power2.out' },
    BRACKET: { x: 684, y0: 778, y1: 514, y2: 250, tick: 10 },
    LABEL1: { text: 'an octave · 12', x: 704, y: 658, size: 36 },
    LABEL2: { text: '2 octaves', x: 704, y: 526, size: 40 },
    MIDDLE: { j0: 6, j1: 17, y0: 382, y1: 646, fill: 0.14, ends: 0.4 },
    RING: 28,
    WORDS: {
      kicker: 'NEXT TIME',
      line: { text: 'Books often give a voice type two octaves.', x: 780, y: 330, size: 44 },
      hook: [{ text: 'Why is your comfortable middle', x: 780, y: 330 }, { text: 'worth more than your highest note?', x: 780, y: 410 }], hookSize: 60,
    },
    END: { s: 0.45, dx: 1425, dy: 37.5 },
    FROM: [[1072, 507], [1090, 495]],
  })
  CO.carry = (T, t0 = L.cue('card', 'start', 1.62)) => {
    if (T < t0) return null
    const u = L.ease('power2.inOut')(clamp((T - t0) / 1.6)), v = 1 - u
    return CO.FROM.map(([x0, y0], i) => {
      const [x3, y3] = [CO.BEADS[i].x, CO.BEADS[i].y]
      // a cubic bowed 40 px down: its two inner points a third of the way along, 40 px under the chord (scaled so
      // the curve's own sag is 40 px)
      const c1 = [L.lerp(x0, x3, 1 / 3), L.lerp(y0, y3, 1 / 3) + 53.33], c2 = [L.lerp(x0, x3, 2 / 3), L.lerp(y0, y3, 2 / 3) + 53.33]
      const k0 = v * v * v, k1 = 3 * v * v * u, k2 = 3 * v * u * u, k3 = u * u * u
      return { x: k0 * x0 + k1 * c1[0] + k2 * c2[0] + k3 * x3, y: k0 * y0 + k1 * c1[1] + k2 * c2[1] + k3 * y3, r: L.lerp(8, CO.R, u), u }
    })
  }
  CO.shrink = (T, t0 = L.cue('end', 'start', -0.31)) => L.ease('power2.inOut')(clamp((T - t0) / 1.2))
  CO.place = (u) => ({ s: L.lerp(1, CO.END.s, u), dx: L.lerp(0, CO.END.dx, u), dy: L.lerp(0, CO.END.dy, u) })

  L.column = (svg) => {
    const root = L.svg('g', { class: 'column', opacity: 0 }, svg)
    const fig = L.svg('g', {}, root)
    const R = CO.ROWS
    const mkRows = (j0, j1) => {
      const g = L.svg('g', {}, fig)
      const rows = []
      for (let j = j0; j <= j1; j++) {
        const fill = L.svg('rect', { x: R.x0, width: R.x1 - R.x0, y: R.y0(j), height: R.h, fill: C.ink, 'fill-opacity': 0.025 }, g)
        const line = L.svg('rect', { x: R.x0, width: R.x1 - R.x0, y: R.y0(j) - 0.5, height: 1, fill: C.ink, 'fill-opacity': 0.06 }, g)
        rows.push({ j, fill, line })
      }
      return { g, rows }
    }
    const first = mkRows(0, 11), second = mkRows(12, 23)
    const footLine = L.svg('rect', { x: R.x0, width: R.x1 - R.x0, y: R.foot - 0.5, height: 1, fill: C.ink, 'fill-opacity': 0.06 }, first.g)
    const mid = L.svg('g', { opacity: 0 }, fig)
    const M = CO.MIDDLE
    L.svg('rect', { x: R.x0, width: R.x1 - R.x0, y: M.y0, height: M.y1 - M.y0, fill: C.ink, 'fill-opacity': M.fill - 0.025 }, mid)
    for (const y of [M.y0, M.y1]) L.svg('rect', { x: R.x0, width: R.x1 - R.x0, y: y - 1, height: 2, fill: C.chrome }, mid)
    const bracket = L.bracket(fig, { x1: CO.BRACKET.y1, x2: CO.BRACKET.y0, y: CO.BRACKET.x, dir: 'down', tick: CO.BRACKET.tick, vertical: true, color: C.chrome, width: 2 })
    const label1 = L.label(fig, CO.LABEL1.text, { x: CO.LABEL1.x, y: CO.LABEL1.y, size: CO.LABEL1.size })
    const label2 = L.label(fig, CO.LABEL2.text, { x: CO.LABEL2.x, y: CO.LABEL2.y, size: CO.LABEL2.size })
    const echo = L.echoRings(fig, { grow: CO.RING / CO.R })
    const beads = CO.BEADS.map((b) => {
      const bd = L.bead(fig, { r: CO.R, color: C.chrome })
      bd.halo.setAttribute('opacity', '0')
      return bd
    })
    const flyers = [0, 1].map(() => { const bd = L.bead(root, { r: CO.R, color: C.chrome }); bd.halo.setAttribute('opacity', '0'); return bd })
    return {
      g: root, fig, first, second, beads, bracket, label1, label2,
      draw({ a = 1, rowsA = 1, second: su = 0, beads: bf = null, carried = null, bracket: br = null, label1: l1 = null, label2: l2 = null, middle = 0, place = null, t = null, rings = null } = {}) {
        root.setAttribute('opacity', clamp(a).toFixed(3))
        fig.setAttribute('transform', place ? `matrix(${place.s.toFixed(5)} 0 0 ${place.s.toFixed(5)} ${f2(place.dx)} ${f2(place.dy)})` : '')
        const rise = L.ease(CO.RISE.ease)(clamp(su))
        const mU = clamp(middle)
        const rowA = (j) => (j >= M.j0 && j <= M.j1 ? 1 : 1 - (1 - M.ends) * mU)
        first.g.setAttribute('opacity', clamp(rowsA).toFixed(3))
        first.rows.forEach((r) => { r.fill.setAttribute('opacity', rowA(r.j).toFixed(3)); r.line.setAttribute('opacity', rowA(r.j).toFixed(3)) })
        // the second octave rises out of the first: drawn on the first's rows, moved up by the rise
        second.g.setAttribute('opacity', (su > 0 ? clamp(su * 4) : 0).toFixed(3))
        second.g.setAttribute('transform', `translate(0 ${f2(CO.RISE.dy * (1 - rise))})`)
        second.rows.forEach((r) => { r.fill.setAttribute('opacity', rowA(r.j).toFixed(3)); r.line.setAttribute('opacity', rowA(r.j).toFixed(3)) })
        mid.setAttribute('opacity', mU.toFixed(3))
        beads.forEach((bd, i) => {
          const st = bf ? bf(i) || {} : {}
          let y = CO.BEADS[i].y
          if (i === 2) y += CO.RISE.dy * (1 - rise)
          let ba = clamp(st.a ?? 1)
          if (i === 2 && su <= 0) ba = 0
          if (carried && i < 2) ba = 0
          L.bead4.place(bd, ba > 0 ? { x: CO.BEADS[i].x, y, a: ba, scale: st.scale ?? 1, sx: st.sx, sy: st.sy } : null)
        })
        flyers.forEach((bd, i) => L.bead4.place(bd, carried && carried[i] ? { x: carried[i].x, y: carried[i].y, scale: carried[i].r / CO.R, a: 1 } : null))
        if (br) {
          bracket.set({ x1: br.to ?? CO.BRACKET.y1, x2: CO.BRACKET.y0 })
          bracket.draw(br.draw ?? 1, br.a ?? 1)
        } else bracket.draw(0, 0)
        label1.draw({ a: l1 ? l1.a ?? 1 : 0, dy: l1 ? l1.dy ?? 0 : 0 })
        label2.draw({ a: l2 ? l2.a ?? 1 : 0, dy: l2 ? l2.dy ?? 0 : 0 })
        if (t != null && rings) echo.draw(t, rings.map((r) => ({ t: r.t, x: CO.BEADS[2].x, y: CO.BEADS[2].y, r: CO.R })))
      },
    }
  }
})()
