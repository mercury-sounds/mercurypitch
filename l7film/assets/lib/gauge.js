/* Find Your Pitch, Lesson 7 kit: chapter 4's push gauge and the trace the climbing note leaves (HANDOFFS § Chapter 4;
   STORYBOARD 8c to 8j; § Codes: an illustration, tagged). window.L, after range.js. World px at F0, over and beside
   the column at P4. Nothing here is a measurement: its print says so for as long as the bar is on screen.

     L.GAUGE              the bar x 720 to 1420, y 120 to 144: a 2 px chrome outline STROKED INSIDE that box (no pixel
                          of it above y 120 or below y 144: LEAD-ANSWERS 90), its fill chrome 60 % from x 720; a 6 px
                          tick (2 px chrome, y 144 to 150) under the bar at the fill's end; WORDS ('less' Outfit 600
                          30 at x 720, 'push' 36 centred x 1070, 'more' 30 right-aligned x 1420, all on baseline 100;
                          the print 'illustration: the shape, not measurements' Inter 400 30, ink-2, x 720, baseline
                          188); LEAST ('least' Outfit 600 36, 20 px right of the nearest dot, its baseline 13 px under
                          it); CHIP (the term's chip left of the gauge, x 150 to 690, y 62 to 178, and its tie)
     L.GAUGE.fill(n)      the fill's share for the note n: 0.12 + 0.88 ((n - 8) / 16)^2 (0.34 at n 0, 0.12 at n 8, 1 at
                          n 24): L.GAUGE.len(n) px of the bar's 700 (238, 84, 700)
     L.GAUGE.climb(ts)    -> { n, k }: the climbing note at ts seconds of `climb` (FACTS 102): a line every 0.25 s from
                          n 0, held on n 8 to 2.75 s, then on to n 24 at 6.5 s; n is the note's place (each move a
                          0.02 s slide), k the newest line it has reached (its dot is down, the gauge reads it)
     L.GAUGE.demo(t, t0)  the fill showing once what it does, in px: 238 to 700 and back over 0.8 s, sine.inOut (8c)
     const pg = L.pushGauge(svg, { typeLayer })
     pg.draw({ a = 1, bar = 1 (0..1, drawn left to right), barA = 1 (the bar, its fill and its tick leaving together), fill = null (px; null hides it and its tick), tick = 1,
               words = 1, print = 1, printLit = 0, dim = 0,
               trace: { a = 1, k = 24 (dots 0 to k), n = k (the line to the note's place while it slides), hair = 0
                        (the hairline's alpha: from the newest dot up to the field's top line), x0 = 720, len = 700,
                        place = 'P4', r = 5, least = 0 } })
               the trace's x is x0 + len fill(n) and its y the place's line n: the same numbers at the mix-up card's
               size (x0 946, len 434, place 'card'), and anything between for the shrink
     pg.el                for a probe: bar (its strokes), fillRect, tick, hair, dots, segs, words, print, least
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp
  const CO = L.COLUMN

  const G = (L.GAUGE = {
    x0: 720, w: 700, y0: 120, y1: 144, sw: 2, fillA: 0.6, tick: 6,
    fill: (n) => 0.12 + 0.88 * Math.pow((n - 8) / 16, 2),
    len: (n) => 700 * (0.12 + 0.88 * Math.pow((n - 8) / 16, 2)),
    WORDS: { less: { text: 'less', x: 720, size: 30 }, push: { text: 'push', x: 1070, size: 36 }, more: { text: 'more', x: 1420, size: 30 }, y: 100,
      print: { text: 'illustration: the shape, not measurements', x: 720, y: 188, size: 30 } },
    LEAST: { text: 'least', dx: 20, dy: 13, size: 36, n: 8 },
    TRACE: { r: 5, w: 3 }, STEP: 0.25, HOLD: 0.75, SLIDE: 0.02, DUR: 7,
    CHIP: { x0: 150, y0: 62, x1: 690, y1: 178, lines: [{ parts: ['comfortable middle', ' = tessitura'], x: 172, y: 108, size: 36 }, { text: 'where singing feels easiest', x: 172, y: 152, size: 30 }], tie: { x0: 690, x1: 720, y: 132 } },
  })
  G.climb = (ts) => {
    const at = (k) => (k <= 8 ? G.STEP * k : G.STEP * 8 + G.HOLD + G.STEP * (k - 8))      // when the note leaves for the line k
    if (ts < 0) return { n: 0, k: 0 }
    let k = 0
    while (k < 24 && ts >= at(k + 1)) k++
    const n = k === 0 ? 0 : k - 1 + clamp((ts - at(k)) / G.SLIDE)
    // k counts a line from the moment the note has slid onto it
    return { n, k: n >= k ? k : k - 1 }
  }
  G.demo = (t, t0) => lerp(G.len(0), G.w, L.prog(t, t0, 0.4, 'sine.inOut') - L.prog(t, t0 + 0.4, 0.4, 'sine.inOut'))

  L.pushGauge = (svg, { typeLayer = null } = {}) => {
    const root = L.svg('g', { class: 'push-gauge', opacity: 0 }, svg)
    const typeHost = typeLayer ? L.svg('g', { class: 'gauge-type', opacity: 0 }, typeLayer.g) : root
    const gTrace = L.svg('g', {}, root)
    const hair = L.svg('line', { stroke: C.chrome, 'stroke-width': 1, opacity: 0 }, gTrace)
    const segs = []
    for (let n = 0; n < 24; n++) segs.push(L.svg('line', { stroke: C.chrome, 'stroke-width': G.TRACE.w, 'stroke-linecap': 'round' }, gTrace))
    const dots = []
    for (let n = 0; n <= 24; n++) dots.push(L.svg('circle', { r: G.TRACE.r, fill: C.chrome }, gTrace))
    const gBar = L.svg('g', {}, root)
    const fillRect = L.svg('rect', { x: G.x0, y: G.y0, height: G.y1 - G.y0, fill: C.chrome, 'fill-opacity': G.fillA }, gBar)
    // the outline, stroked inside the box: its centre line 1 px inside each edge
    const i = G.sw / 2, bx0 = G.x0 + i, bx1 = G.x0 + G.w - i, by0 = G.y0 + i, by1 = G.y1 - i
    const st = { fill: 'none', stroke: C.chrome, 'stroke-width': G.sw, 'stroke-linejoin': 'miter', 'stroke-linecap': 'butt' }
    const top = L.svg('path', st, gBar), bot = L.svg('path', st, gBar), right = L.svg('line', { ...st, x1: bx1, x2: bx1, y1: G.y0, y2: G.y1 }, gBar)
    const tick = L.svg('line', { stroke: C.chrome, 'stroke-width': 2, y1: G.y1, y2: G.y1 + G.tick }, gBar)
    const W = G.WORDS
    const words = [L.text(typeHost, W.less.text, { x: W.less.x, y: W.y, size: W.less.size }), L.text(typeHost, W.push.text, { x: W.push.x, y: W.y, size: W.push.size, anchor: 'middle' }), L.text(typeHost, W.more.text, { x: W.more.x, y: W.y, size: W.more.size, anchor: 'end' })]
    const print = L.text(typeHost, W.print.text, { x: W.print.x, y: W.print.y, size: W.print.size, family: 'inter', weight: 400, fill: C.ink2 })
    const least = L.text(typeHost, G.LEAST.text, { size: G.LEAST.size })
    return {
      g: root, typeHost,
      el: { bar: [top, bot, right], fillRect, tick, hair, dots, segs, words, print, least },
      draw({ a = 1, bar = 1, barA = 1, fill = null, tick: tA = 1, words: wA = 1, print: pA = 1, dim = 0, trace = null } = {}) {
        L.show(root, a)
        if (typeHost !== root) L.show(typeHost, a)
        if (a <= 0.0005) return
        const dm = clamp(dim), dStroke = lerp(1, 0.1, dm), dLabel = 1 - dm
        const u = clamp(bar), xe = lerp(bx0, bx1, u)
        L.show(gBar, u > 0 ? dStroke * clamp(barA) : 0)
        top.setAttribute('d', `M${bx0} ${f2((by0 + by1) / 2)}L${bx0} ${by0}L${f2(xe)} ${by0}`)
        bot.setAttribute('d', `M${bx0} ${f2((by0 + by1) / 2)}L${bx0} ${by1}L${f2(xe)} ${by1}`)
        L.show(right, clamp((u - 0.97) / 0.03))
        const fl = fill == null ? 0 : clamp(fill, 0, G.w)
        L.show(fillRect, fill == null ? 0 : 1)
        fillRect.setAttribute('width', f2(fl))
        L.show(tick, fill == null ? 0 : clamp(tA))
        tick.setAttribute('x1', f2(G.x0 + fl)); tick.setAttribute('x2', f2(G.x0 + fl))
        words.forEach((el) => L.show(el, clamp(wA) * dLabel))
        L.show(print, clamp(pA) * dLabel)
        // the trace
        const tr = trace || { a: 0 }
        const ta = clamp(tr.a ?? 1)
        L.show(gTrace, ta * dStroke)
        const pl = CO.place(tr.place || 'P4'), x0 = tr.x0 ?? G.x0, len = tr.len ?? G.w
        const X = (n) => x0 + len * G.fill(n), Y = (n) => pl.yF - pl.h * n
        if (ta > 0.0005) {
          const k = Math.max(0, Math.min(24, tr.k ?? 24)), nf = Math.max(k, Math.min(24, tr.n ?? k)), r = tr.r ?? G.TRACE.r
          dots.forEach((el, n) => { L.show(el, n <= k ? 1 : 0); if (n <= k) { el.setAttribute('cx', f2(X(n))); el.setAttribute('cy', f2(Y(n))); el.setAttribute('r', f2(r)) } })
          segs.forEach((el, n) => {
            const v = clamp(nf - n)
            L.show(el, v > 0 ? 1 : 0)
            if (v > 0) { el.setAttribute('x1', f2(X(n))); el.setAttribute('y1', f2(Y(n))); el.setAttribute('x2', f2(lerp(X(n), X(n + 1), v))); el.setAttribute('y2', f2(lerp(Y(n), Y(n + 1), v))) }
          })
          const ha = clamp(tr.hair ?? 0)
          L.show(hair, ha)
          if (ha > 0.0005) { hair.setAttribute('x1', f2(X(k))); hair.setAttribute('x2', f2(X(k))); hair.setAttribute('y1', f2(Y(24))); hair.setAttribute('y2', f2(Y(k))) }
        } else L.show(hair, 0)
        const la = clamp(tr.least ?? 0) * dLabel * ta
        L.show(least, la)
        if (la > 0.0005) { least.setAttribute('x', f2(X(G.LEAST.n) + G.LEAST.dx)); least.setAttribute('y', f2(Y(G.LEAST.n) + G.LEAST.dy)) }
      },
    }
  }
})()
