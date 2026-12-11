/* Find Your Pitch, Lesson 7 kit: Lesson 3's vocal folds, seen from above, as Lesson 5's film drew them
   (l5film/assets/lib/folds.js, its L.FOLDS and L.folds; its trace strip and voice box are not this film's), back in
   the kit with a `stretch` state (KIT-HYGIENE 14; HANDOFFS § The recall, § The chart at P1; STORYBOARD 4b, 4d, 5a, 5b).
   window.L, after marks.js. World px at F0.

     L.FOLDS              the drawing's own frame: centred (390, 430) in a 340 px box, apex (390, 300), back ends
                          apart (330, 560) (450, 560), slit (378, 560) (402, 560), pressed (388, 560) (392, 560); 8 px
                          chrome strokes (12 pressed); the rounded outline chrome 30 %. Lesson 7: PLACE (this film
                          stands them at (1380, 440), scale 1: x 1210 to 1550, y 270 to 610), STRETCH (1.25 times as
                          long front to back, which is the screen's height: y 227.5 to 652.5; strokes 8 to 6 px),
                          SHIMMER (6 a second of drawn time; 9, half as fast again, once they are stretched and
                          "faster" is said: LEAD-ANSWERS 150, every drawn flicker samples cleanly at 30 and 60 fps, at
                          most 9 a second; 6 a second is 5 frames a cycle at 30 fps and 10 at 60), LABEL ('vocal
                          folds, from above' Outfit 600 30, ink-2, centred x 1380,
                          baseline 700)
     const fo = L.folds(svg)
     fo.draw({ a = 1, state = 'apart' | 'slit' | 'pressed' | { from, to, u }, vib = 0, T = 0, cx = 390, cy = 430,
               s = 1, grow = 1, outlineA = 1, outlineLit = 0, airA = 0, airU = 0,
               stretch = 0        Lesson 7, 0..1: the folds a quarter longer front to back (the drawing's own
                                  points move: its strokes do not stretch with it), their strokes from 8 to 6 px
               fastFrom = null    Lesson 7: the film time from which the shimmer runs at 9 a second (the phase runs
                                  on unbroken: 6 T, plus 3 for each second after fastFrom) })
                          vib 0..1: the gap narrows and shimmers +-3 px, never at the voice's own rate; grow 0..1: a
                          small chrome ring (r 20) grows into the folds, the folds' strokes scaled with it about the
                          drawing's centre, their widths too (fix round 01, LEAD-ANSWERS 115: none pokes through
                          it); outlineLit 0..1 lights the outline once
     fo.el                for a probe: outline (the box the board gives the folds), left, right
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp

  const ENDS = { apart: [[330, 560], [450, 560]], slit: [[378, 560], [402, 560]], pressed: [[388, 560], [392, 560]] }
  L.FOLDS = {
    CX: 390, CY: 430, BOX: 340, APEX: [390, 300], ENDS,
    PLACE: { cx: 1380, cy: 440, s: 1 },
    STRETCH: { k: 1.25, w: 6 }, SHIMMER: { rate: 6, fast: 9, amp: 3 },
    LABEL: { text: 'vocal folds, from above', x: 1380, y: 700, size: 30, weight: 600, fill: C.ink2, anchor: 'middle' },
  }

  L.folds = (svg) => {
    const outer = L.svg('g', { class: 'folds', opacity: 0 }, svg)
    const g = L.svg('g', {}, outer)
    const outline = L.svg('rect', { fill: 'none', stroke: C.chrome, 'stroke-opacity': 0.3, 'stroke-width': 2 }, g)
    const air = L.arrow(g, { x1: 390, y1: 590, x2: 390, y2: 330, color: C.chrome, width: 3, head: 12 })
    const left = L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': 8, 'stroke-linecap': 'round' }, g)
    const right = L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': 8, 'stroke-linecap': 'round' }, g)
    const ends = (state) => {
      if (typeof state === 'string') return { e: ENDS[state], w: state === 'pressed' ? 12 : 8 }
      const A = ENDS[state.from], B = ENDS[state.to], u = clamp(state.u)
      const wa = state.from === 'pressed' ? 12 : 8, wb = state.to === 'pressed' ? 12 : 8
      return { e: [0, 1].map((i) => [lerp(A[i][0], B[i][0], u), lerp(A[i][1], B[i][1], u)]), w: lerp(wa, wb, u) }
    }
    return {
      g: outer,
      el: { outline, left, right },
      draw({ a = 1, cx = L.FOLDS.CX, cy = L.FOLDS.CY, s = 1, state = 'apart', vib = 0, T = 0, grow = 1, outlineA = 1, outlineLit = 0, airA = 0, airU = 0, stretch = 0, fastFrom = null } = {}) {
        L.show(outer, a)
        outer.setAttribute('transform', `translate(${f2(cx)} ${f2(cy)}) scale(${s.toFixed(5)}) translate(${-L.FOLDS.CX} ${-L.FOLDS.CY})`)
        const F = L.FOLDS, st = clamp(stretch), ky = 1 + (F.STRETCH.k - 1) * st
        // the outline: a ring (r 20) growing into the rounded box, which stretches with the folds; the folds grow with
        // it, scaled `kg` about the drawing's centre (1 once grown)
        const gu = L.ease('power2.inOut')(clamp(grow))
        const half = lerp(20, F.BOX / 2, gu), halfY = half * lerp(1, ky, gu), rx = lerp(20, 40, gu), kg = half / (F.BOX / 2)
        const X = (x) => F.CX + (x - F.CX) * kg
        const Y = (y) => F.CY + (y - F.CY) * ky * kg                  // front to back, about the drawing's centre
        const { e, w } = ends(state)
        const turns = F.SHIMMER.rate * T + (fastFrom == null ? 0 : (F.SHIMMER.fast - F.SHIMMER.rate) * Math.max(0, T - fastFrom))
        const sh = F.SHIMMER.amp * clamp(vib) * Math.sin(2 * Math.PI * turns)
        const [ax, ay] = F.APEX
        left.setAttribute('d', `M${f2(X(ax))} ${f2(Y(ay))} L${f2(X(e[0][0] + sh))} ${f2(Y(e[0][1]))}`)
        right.setAttribute('d', `M${f2(X(ax))} ${f2(Y(ay))} L${f2(X(e[1][0] - sh))} ${f2(Y(e[1][1]))}`)
        const sw = lerp(w, w * (F.STRETCH.w / 8), st) * kg
        for (const p of [left, right]) { p.setAttribute('stroke-width', f2(sw)); p.setAttribute('opacity', L.smooth(0.35, 0.9, grow).toFixed(3)) }
        outline.setAttribute('x', f2(F.CX - half)); outline.setAttribute('y', f2(F.CY - halfY))
        outline.setAttribute('width', f2(2 * half)); outline.setAttribute('height', f2(2 * halfY)); outline.setAttribute('rx', f2(rx))
        outline.setAttribute('stroke-opacity', (lerp(1, lerp(0.3, 1, clamp(outlineLit)), gu) * clamp(outlineA)).toFixed(3))
        air.draw(airU, airA)
      },
    }
  }
})()
