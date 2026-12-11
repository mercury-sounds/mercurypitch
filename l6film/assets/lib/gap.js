/* Find Your Pitch, Lesson 6 kit: the measure up a gap and the letter ladder (HANDOFFS § The tune chart, The gap
   measure and A ladder; § Chapter 1, § Chapter 2, § Chapter 5, § The recap). window.L, after tune.js.

     const gm = L.gapMeasure(parent, { x, yLo, yHi, ticks = [], hair = [], rows = [], rx0, rx1, scale = 1,
                                       width = 2, tick = 10, hairW = 1.5 })
                        a chrome vertical from yLo (the lower note's row centre, or its bead's top where it stands in
                        the bead's own column) up to yHi (the upper note's row centre), a tick at each row line it
                        crosses (`ticks`: their y, `tick` long, centred on the line), and level hairlines
                        (`hair`: [[x0, y, x1], ...], from its end to each note's nearest edge); `rows` ([[yTop,
                        yBottom], ...], low to high) are the rows it counts, lit chrome 18 % one by one from rx0 to
                        rx1. Drawn in its parent's units: widths are divided by `scale`, so a measure inside a
                        chart group of scale s keeps its pixel widths when scale = s (or pass scale 1 for HANDOFFS'
                        "units", which scale with the chart)
     gm.draw({ a = 1, draw = 1 (0..1: the vertical grows from yLo, its ticks as it passes them, then the
               hairlines), rows: (j) => 0..1 the j-th row's light, hairA = 1 })
     L.gapMeasure.onChart(ch, { c, kLo, kHi, fromBead = true, notes = [[c, k], ...], x = null })
                        the options for a measure on the tune chart, in chart units (put it in ch.units): at bead
                        column c (or chart x), from bead (c, kLo)'s top (fromBead) or its row centre, to row kHi's
                        centre, a tick at each row line between, hairlines to each note's nearest edge, the rows
                        kLo + 1 to kHi counted (the row each semitone steps into: seven for C up to G)
     L.gapMeasure.count(t, t0, n, gap = 0.08, light = 0.6)   (j) => a row's counted light: row j lights at
                        t0 + j gap and holds (light: the time it takes to come up, linear 0.2 s)

     const ld = L.ladder(parent, { letters: [['C', y], ...], cols = [1222], counts = false, countDx = -46,
                                   size = 48, anchor = 'middle' })
                        letters at their own rows, Outfit 600 48, bare type with no tile, each baseline half a
                        capital under its row's centre (16.9 px at 48: give the row centres as y). One column (the
                        specimen: x 1222) or two (chapter 5's ruler: C, E, G at x 271 and D, F at x 182, cols
                        [271, 182] alternate), each with a count "1" to "n" centred 46 px left of its letter
                        (tabular figures)
     ld.draw({ a = 1, dy = 0, ys = null (new row centres, as the chart rises), item: (i) => ({ a, lit (ink-2 to
               ink), scale (about the letter's left baseline) }) })
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  L.gapMeasure = (parent, { x, yLo, yHi, ticks = [], hair = [], rows = [], rx0 = null, rx1 = null, scale = 1, width = 2, tick = 10, hairW = 1.5 } = {}) => {
    const g = L.svg('g', { class: 'gap-measure', opacity: 0 }, parent)
    const gRows = L.svg('g', {}, g)
    const R0 = rx0 ?? x - 12 / scale
    const R1 = rx1 ?? Math.max(x + 12 / scale, ...hair.map((h) => Math.max(h[0], h[2])))
    const rowEls = rows.map(([y0, y1]) => L.svg('rect', { x: f2(R0), width: f2(R1 - R0), y: f2(Math.min(y0, y1)), height: f2(Math.abs(y1 - y0)), fill: C.chrome, 'fill-opacity': 0.18, opacity: 0 }, gRows))
    const line = L.svg('line', { x1: x, x2: x, y1: yLo, y2: yLo, stroke: C.chrome, 'stroke-width': width / scale, 'stroke-linecap': 'round' }, g)
    const tickEls = ticks.map((y) => L.svg('line', { x1: x - tick / 2 / scale, x2: x + tick / 2 / scale, y1: y, y2: y, stroke: C.chrome, 'stroke-width': width / scale, opacity: 0 }, g))
    const hairEls = hair.map(([x0, y, x1]) => L.svg('line', { x1: x0, x2: x0, y1: y, y2: y, stroke: C.chrome, 'stroke-width': hairW / scale, opacity: 0 }, g))
    const span = Math.abs(yLo - yHi)
    return {
      g, line, ticks: tickEls, hair: hairEls, rows: rowEls,
      geo: { x, yLo, yHi, ticks, hair, rows, rx0: R0, rx1: R1 },
      draw({ a = 1, draw = 1, rows: rf = null, hairA = 1 } = {}) {
        g.setAttribute('opacity', clamp(a).toFixed(3))
        // the vertical over the first 80 % of the draw, the hairlines over the last 30 %
        const u = clamp(draw / 0.8), v = clamp((draw - 0.7) / 0.3)
        const y = L.lerp(yLo, yHi, u)
        line.setAttribute('y2', f2(y))
        line.setAttribute('opacity', u > 0 ? '1' : '0')
        tickEls.forEach((el, i) => el.setAttribute('opacity', (span > 0 && Math.abs(ticks[i] - yLo) <= Math.abs(y - yLo) + 0.01 ? 1 : 0).toFixed(3)))
        hairEls.forEach((el, i) => {
          const [x0, yy, x1] = hair[i]
          el.setAttribute('x2', f2(L.lerp(x0, x1, v)))
          el.setAttribute('opacity', (v > 0 ? clamp(hairA) : 0).toFixed(3))
        })
        rowEls.forEach((el, j) => el.setAttribute('opacity', clamp(rf ? rf(j) : 0).toFixed(3)))
      },
    }
  }

  L.gapMeasure.onChart = (ch, { c, kLo, kHi, fromBead = true, notes = [], x = null } = {}) => {
    const T = L.TUNE
    const mx = x ?? T.X(c)
    const yLo = fromBead ? T.Y(kLo) - T.R : T.Y(kLo), yHi = T.Y(kHi)
    const ticks = []
    for (let k = kLo; k < kHi; k++) ticks.push(T.Y(k) - 15)          // the row lines between (each row's top edge)
    const hair = notes.filter(([nc]) => T.X(nc) !== mx).map(([nc, nk]) => {
      const nx = T.X(nc), edge = nx > mx ? nx - T.R : nx + T.R
      return [mx, T.Y(nk), edge]
    })
    // the rows it counts: the one each semitone steps into, kLo + 1 to kHi (C up to G: C♯ to G, seven)
    const rows = []
    for (let k = kLo + 1; k <= kHi; k++) rows.push([T.Y(k) - 15, T.Y(k) + 15])
    return { x: mx, yLo, yHi, ticks: ticks.filter((y) => y < yLo && y > yHi), hair, rows, rx0: mx - 12, rx1: Math.max(mx + 12, ...hair.map((h) => h[2])) }
  }

  L.gapMeasure.count = (t, t0, n, gap = 0.08, up = 0.2) => (j) => (j < n ? L.prog(t, t0 + j * gap, up, 'none') : 0)

  L.ladder = (parent, { letters = [], cols = [1222], counts = false, countDx = -46, size = 48, weight = 600 } = {}) => {
    const g = L.svg('g', { class: 'ladder', opacity: 0 }, parent)
    const half = (L.METRICS.outfit600.cap * size) / 2
    const items = letters.map(([txt, y], i) => {
      const x = cols[i % cols.length]
      const ig = L.svg('g', {}, g)
      const letter = L.text(ig, txt, { x, y: y + half, size, weight, anchor: 'middle', fill: C.ink2, opacity: 1 })
      const count = counts ? L.text(ig, String(i + 1), { x: x + countDx, y: y + half, size, weight, anchor: 'middle', tabular: true, fill: C.ink2, opacity: 1 }) : null
      return { g: ig, letter, count, x, y, txt }
    })
    return {
      g, items,
      draw({ a = 1, dy = 0, ys = null, item = null } = {}) {
        g.setAttribute('opacity', clamp(a).toFixed(3))
        g.setAttribute('transform', dy ? `translate(0 ${f2(dy)})` : '')
        items.forEach((it, i) => {
          const st = item ? item(i) || {} : {}
          const y = (ys ? ys[i] : it.y) + half
          const col = L.mixHex(C.ink2, C.ink, st.lit ?? 0)
          for (const el of [it.letter, it.count]) { if (!el) continue; el.setAttribute('y', f2(y)); el.setAttribute('fill', col) }
          it.g.setAttribute('opacity', clamp(st.a ?? 1).toFixed(3))
          const sc = st.scale ?? 1
          if (sc !== 1) {
            let w = 0
            try { w = it.letter.getComputedTextLength() } catch (e) { w = 0 }
            const lx = it.x - w / 2
            it.letter.setAttribute('transform', `translate(${f2(lx)} ${f2(y)}) scale(${sc.toFixed(4)}) translate(${f2(-lx)} ${f2(-y)})`)
          } else it.letter.removeAttribute('transform')
        })
      },
    }
  }
})()
