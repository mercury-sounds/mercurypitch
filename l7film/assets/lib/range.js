/* Find Your Pitch, Lesson 7 kit: the range's bracket and its drift (HANDOFFS § The column alone (S7; P3);
   STORYBOARD 7c, 7d). window.L, after chart.js. World px at F0, beside the column at P3.

     L.RANGE              x 962, top 120, foot 727 (the column's two ends at P3), bead r 8, STEP 25.3 (a line at P3);
                          the drift: one visit every 1.2 s, 0.95 s of travel (sine.inOut) and 0.25 s of rest; TOP and
                          FOOT, each end's eight offsets in order (px, + down); LAG, when each end's visits start
                          after t0 (the foot's 0.5 s after the top's); TICK (the ghost ticks: 20 px, chrome 35 %,
                          x 952 to 972, settling to 25 % once both ends are home); WORDS (S7's labels and chips, their
                          texts and places)
                          The schedule (LEAD-ANSWERS 151, item 1): a range that moves, not one that breathes. In five
                          of the eight visits both ends move the same way (the range slides two lines down and home,
                          then up); in two they part (it shrinks, then grows); never mirror images. Each end leaves all
                          four of its places (the eight ticks of the S7 to S8 cut), the ticks building on one side
                          first: below both ends until the top's first place above it (t0 + 6.0)
     L.RANGE.drift(t, t0, { settle = t0 + 9.6 }) -> { top, foot, ghosts: [{ end, d, a }], home }
                          the two ends' offsets at t, and each place an end has left as a tick with its alpha (in over
                          0.2 s, linear, as the end leaves it; 35 %, easing to 25 % over 1.1 s from `settle`). Both
                          ends are home by t0 + 9.35 (the top's last travel; the foot's ends at t0 + 8.65)
     const rb = L.rangeBracket(svg)
     rb.draw({ a = 1, draw = 1 (0..1: drawn up from the foot, 174.20 to 175.40; the top bead lands as it arrives),
               drift: L.RANGE.drift's result, dim = 0 })
     rb.el                for a probe: line, beads (their cores: foot, top), ticks
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp

  const R = (L.RANGE = {
    x: 962, top: 120, foot: 727, r: 8, STEP: 25.3,
    visit: 1.2, travel: 0.95, rest: 0.25,
    TOP: [25.3, 50.6, 25.3, 0, -50.6, 0, -25.3, 0],
    FOOT: [25.3, 50.6, 25.3, 0, -25.3, -50.6, 0, 0],
    LAG: { top: 0, foot: 0.5 },
    TICK: { w: 20, a: 0.35, settled: 0.25, settle: 1.11 },
    WORDS: {
      range: { parts: ['range: ', 'lowest note', ' to highest'], x: 990, y: 380, size: 40 },
      guide: { text: '2 octaves: a guide, not a rule', x: 990, y: 440, size: 36 },
      chipRange: { text: 'range', x: 990, y: 424 }, chipIll: { text: 'illustration', x: 990, y: 594 },
      study: { text: 'one study · repeated recordings', x: 990, y: 330, size: 32 },
      varied: { text: 'varied by several semitones', x: 990, y: 520, size: 36 },
    },
  })
  R.drift = (t, t0, { settle = t0 + R.visit * 8 } = {}) => {
    const pos = (seq, lag) => {
      const s = t - t0 - lag, k = Math.floor(s / R.visit)
      if (s < 0) return 0
      if (k >= seq.length) return seq[seq.length - 1]
      const from = k > 0 ? seq[k - 1] : 0
      return lerp(from, seq[k], L.ease('sine.inOut')(clamp((s - k * R.visit) / R.travel)))
    }
    const ghosts = []
    const fade = 1 - (1 - R.TICK.settled / R.TICK.a) * L.prog(t, settle, R.TICK.settle, 'sine.inOut')
    for (const [end, seq] of [['top', R.TOP], ['foot', R.FOOT]]) {
      const seen = new Set()
      seq.forEach((d, k) => {
        if (d === 0 || seen.has(d)) return
        seen.add(d)
        // the end leaves this place as its next visit starts
        ghosts.push({ end, d, a: R.TICK.a * L.prog(t, t0 + R.LAG[end] + R.visit * (k + 1), 0.2, 'none') * fade })
      })
    }
    return { top: pos(R.TOP, R.LAG.top), foot: pos(R.FOOT, R.LAG.foot), ghosts, home: t >= t0 + R.visit * 8 }
  }

  L.rangeBracket = (svg) => {
    const root = L.svg('g', { class: 'range-bracket', opacity: 0 }, svg)
    const ticks = []
    for (const end of ['top', 'foot']) for (const d of [-50.6, -25.3, 25.3, 50.6]) {
      const y = R[end] + d
      ticks.push({ end, d, el: L.svg('line', { x1: R.x - R.TICK.w / 2, x2: R.x + R.TICK.w / 2, y1: y, y2: y, stroke: C.chrome, 'stroke-width': 2, opacity: 0 }, root) })
    }
    const line = L.svg('line', { x1: R.x, x2: R.x, stroke: C.chrome, 'stroke-width': 2, 'stroke-linecap': 'round' }, root)
    const beads = [0, 1].map(() => { const b = L.bead(root, { r: R.r, color: C.chrome }); b.halo.setAttribute('visibility', 'hidden'); return b })
    return {
      g: root,
      el: { line, beads: beads.map((b) => b.core), ticks: ticks.map((k) => k.el) },
      tick: (end, d) => ticks.find((k) => k.end === end && Math.abs(k.d - d) < 0.01).el,
      draw({ a = 1, draw = 1, drift = null, dim = 0 } = {}) {
        L.show(root, a * lerp(1, 0.1, clamp(dim)))
        if (a <= 0.0005) return
        const u = clamp(draw), yF = R.foot + (drift ? drift.foot : 0), yT = R.top + (drift ? drift.top : 0)
        const yU = lerp(yF, yT, u)
        line.setAttribute('y1', f2(yF)); line.setAttribute('y2', f2(yU))
        L.show(line, u > 0 ? 1 : 0)
        L.bead4.place(beads[0], u > 0 ? { x: R.x, y: yF, a: clamp(u / 0.1) } : null)
        L.bead4.place(beads[1], u >= 0.9 ? { x: R.x, y: yU, a: clamp((u - 0.9) / 0.1) } : null)
        ticks.forEach((k) => { const g = drift && drift.ghosts.find((q) => q.end === k.end && q.d === k.d); L.show(k.el, g ? g.a : 0) })
      },
    }
  }
})()
