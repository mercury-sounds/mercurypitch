/* Find Your Pitch, Lesson 7 kit: the slice, the tune as a part of the range (HANDOFFS § The slice; STORYBOARD 1f to
   1h, 8h, 8j, 12d; § Codes: gold marks one thing, the slice). window.L, after column.js. World px at F0, on a
   column place (L.COLUMN): seven beads on the lines n 7, 7, 14, 14, 16, 16, 14 at x = xL + (i + 1) w / 8, joined in
   order by a 2.5 px amber thread, inside a gold frame: a 3 px outline centred 2 px outside the column, from the line
   n 7 to the line n 16. The only gold in the film. Each bead is drawn over the frame on a 2 px keyline in the ground
   colour (LEAD-ANSWERS 150, item 5: the frame's edges run through the beads on n 7 and n 16, and amber on gold parts
   only by value for a red-green-blind eye), so every bead stands whole.

     L.SLICE              N (the seven lines), n0 7, n1 16, R (the beads' radius by place: C0 9, P4 8, card 5, PR 8),
                          FRAME { w: 3, out: 2 }, KEY 2 (each bead's keyline, ground colour, past its scaled edge),
                          THREAD 2.5, COUNT (nine cells, gold 30 %, each 2 px short of its two
                          lines, lit foot to top 0.09 s apart), LIFT (6 px, 15 % brighter, the column's lines to 40 %;
                          up six lines; 0.4 s of rest), ONSET 0.5 and LAST 1.0 (the tune's notes, FACTS 102),
                          LABELS (the mix-up card's and the recap's "9 of 24" in type, with their gold rules)
     L.SLICE.x(place, i)  bead i's x; L.SLICE.onsets(t0) -> [[on, off], ...] the seven notes from the tune's cue
     L.SLICE.count(t, t0) -> (k) => 0..1   the nine steps lit foot to top (0.15 s each, linear), easing back together
                          (0.6 s) from t0 + 0.88
     L.SLICE.close(t, t0) -> { top, bot }   the frame closing from the whole column (n 24 and 0) to the tune (n 16 and
                          7) over 0.8 s, power2.inOut (1g)
     L.SLICE.lift(t, at, { n = 6 }) -> { rise, up, glow, lines, phase }   THE LIFT AND THE SLIDE (1h; Lesson 6's lift:
                          light, never a shadow): off (0.2 s, linear: 6 px up, 15 % brighter, the column's lines to
                          40 %), up n lines from at + 0.26 (0.575 s, power2.inOut), at rest 0.4 s, back (0.575 s), set
                          down (0.2 s, linear). rise in px, up in lines; give `lines` to the column's linesA
     L.nineOf24(hud, 'card' | 'recap') -> { els, rule, draw({ a, rule: 0..1, dy }) }   "9 of 24" in type with its gold rule
     const sl = L.slice(svg)
     sl.draw({ place = 'C0', r = by place, a = 1, px = 1,
               beads: (i) => ({ a, lit, scale })   amber; lit 0..1 only while its note sounds (a halo 12 px past it);
                                                  at rest amber at 70 %
               thread: (i) => 0..1 (segment i, from bead i to bead i + 1, drawn on), run: { u, a } (a light along it)
               frame: { a, top = 16, bot = 7 (in lines), draw = 1 (drawn round, 8h), lit = 0 }
               count: (k) => 0..1, lift: L.SLICE.lift's result })
     The slice moves as one rigid group: no bead lights, scales or leaves its offsets while it slides.
     sl.el                its elements, for a probe: beads (their cores), keys (their keylines), thread, frame, cells
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp
  const CO = L.COLUMN

  const SL = (L.SLICE = {
    N: [7, 7, 14, 14, 16, 16, 14], n0: 7, n1: 16,
    R: { C0: 9, P1: 8, P4: 8, card: 5, bare: 5, PR: 8 },
    FRAME: { w: 3, out: 2 }, KEY: 2, THREAD: 2.5,
    COUNT: { a: 0.3, step: 0.09, up: 0.15, hold: 0.88, back: 0.6, inset: 2 },
    LIFT: { rise: 6, bright: 0.15, dim: 0.4, off: 0.2, gap: 0.06, travel: 0.575, rest: 0.4, n: 6 },
    CLOSE: { dur: 0.8, ease: 'power2.inOut' },
    ONSET: 0.5, LAST: 1.0,
    LABELS: {
      card: { lines: ['“Twinkle”:', '9 of 24 semitones'], x: 744, y: [432, 490], size: 48, rule: { y: 502, text: '9 of 24' } },
      recap: { parts: ['“Twinkle”: ', '9 of 24', ' semitones'], x: 620, y: 432, size: 48, rule: { y: 444, text: '9 of 24' } },
    },
  })
  SL.x = (place, i) => { const p = CO.place(place); return p.xL + ((i + 1) * p.w) / 8 }
  SL.onsets = (t0) => SL.N.map((_, i) => [t0 + SL.ONSET * i, i < 6 ? t0 + SL.ONSET * (i + 1) : t0 + SL.ONSET * 6 + SL.LAST])
  SL.count = (t, t0) => (k) => L.prog(t, t0 + SL.COUNT.step * k, SL.COUNT.up, 'none') * (1 - L.prog(t, t0 + SL.COUNT.hold, SL.COUNT.back, 'sine.inOut'))
  SL.close = (t, t0) => { const u = L.prog(t, t0, SL.CLOSE.dur, SL.CLOSE.ease); return { top: lerp(CO.N, SL.n1, u), bot: lerp(0, SL.n0, u) } }
  SL.lift = (t, at, { n = SL.LIFT.n } = {}) => {
    const F = SL.LIFT
    const t1 = at + F.off + F.gap, t2 = t1 + F.travel, t3 = t2 + F.rest, t4 = t3 + F.travel, t5 = t4 + F.off
    const off = L.prog(t, at, F.off, 'none') * (1 - L.prog(t, t4, F.off, 'none'))
    const up = n * (L.prog(t, t1, F.travel, 'power2.inOut') - L.prog(t, t3, F.travel, 'power2.inOut'))
    const phase = t < at ? 'before' : t < at + F.off ? 'off' : t < t1 ? 'held' : t < t2 ? 'up' : t < t3 ? 'rest' : t < t4 ? 'back' : t < t5 ? 'down' : 'landed'
    return { rise: F.rise * off, up, glow: off, lines: lerp(1, F.dim, off), phase, moving: phase === 'up' || phase === 'back', ends: { up: t1, rest: t2, back: t3, down: t4, landed: t5 } }
  }

  // "9 of 24" in type, in the mix-up card ('card': two lines right-aligned at x 744) and in the recap ('recap': one
  // line from x 620), each with its 2 px gold rule under "9 of 24"
  L.nineOf24 = (hud, which = 'card') => {
    const svg = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : L.stageOf(hud)
    const o = SL.LABELS[which]
    const g = L.svg('g', { class: 'nine-of-24', opacity: 0, 'data-own': 'nine' }, svg)
    const els = which === 'card'
      ? o.lines.map((ln, i) => L.text(g, ln, { x: o.x, y: o.y[i], size: o.size, anchor: 'end', opacity: 1, overlap: true }))
      : [L.text(g, o.parts.join(''), { x: o.x, y: o.y, size: o.size, opacity: 1 })]
    const rule = L.svg('line', { y1: o.rule.y, y2: o.rule.y, stroke: C.gold, 'stroke-width': 2 }, g)
    const geo = { x0: o.x, x1: o.x }
    L.afterFonts(() => {
      const w = L.measure(o.rule.text, { size: o.size }).adv
      if (which === 'card') geo.x0 = o.x - L.measure(o.lines[1], { size: o.size }).adv
      else geo.x0 = o.x + L.measure(o.parts[0], { size: o.size }).adv
      geo.x1 = geo.x0 + w
    })
    return {
      g, els, rule,
      draw({ a = 1, rule: ru = 1, dy = 0 } = {}) {
        L.show(g, a)
        g.setAttribute('transform', dy ? `translate(0 ${f2(dy)})` : '')
        rule.setAttribute('x1', f2(geo.x0)); rule.setAttribute('x2', f2(lerp(geo.x0, geo.x1, clamp(ru))))
        L.show(rule, ru > 0 ? 1 : 0)
      },
    }
  }

  L.slice = (svg) => {
    const id = L.uid('slice')
    const root = L.svg('g', { class: 'slice', opacity: 0 }, svg)
    const defs = L.svg('defs', {}, root)
    // the lift's light: an sRGB gain on the whole slice (1 + 0.15 glow), applied only while it is lit
    const lightF = L.svg('filter', { id: id + '-light', 'color-interpolation-filters': 'sRGB', filterUnits: 'userSpaceOnUse', x: -2000, y: -2000, width: 6000, height: 6000 }, defs)
    const lightT = L.svg('feComponentTransfer', {}, lightF)
    const gains = ['feFuncR', 'feFuncG', 'feFuncB'].map((f) => L.svg(f, { type: 'linear', slope: 1, intercept: 0 }, lightT))
    const g = L.svg('g', {}, root)
    const cells = []
    for (let k = 0; k < SL.n1 - SL.n0; k++) cells.push(L.svg('rect', { fill: C.gold, opacity: 0 }, g))
    const thread = SL.N.slice(1).map(() => L.svg('line', { stroke: C.amber, 'stroke-width': SL.THREAD, 'stroke-linecap': 'round', 'stroke-opacity': 0.85, opacity: 0 }, g))
    const runP = L.svg('path', { fill: 'none', stroke: '#ffd9a0', 'stroke-width': SL.THREAD + 2, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', pathLength: 1, opacity: 0, 'data-clear-skip': '' }, g)
    const frame = L.svg('rect', { fill: 'none', stroke: C.gold, 'stroke-width': SL.FRAME.w, pathLength: 1, opacity: 0 }, g)
    // over the frame (LEAD-ANSWERS 150, item 5): each bead on a ground-coloured disc KEY px past its edge
    const keys = SL.N.map(() => L.svg('circle', { r: 11, fill: C.ground, opacity: 0, visibility: 'hidden', 'data-clear-skip': '' }, g))
    const beads = SL.N.map(() => L.noteBead(g, { r: 9, color: C.amber }))
    let glowLast = -1
    return {
      g: root, inner: g,
      el: { beads: beads.map((b) => b.bead.core), keys, thread, frame, cells },
      draw({ place = 'C0', r = null, a = 1, px = 1, beads: bf = null, thread: th = null, run = null, frame: fr = null, count = null, lift = null } = {}) {
        const pl = CO.place(place)
        L.show(root, a)
        if (a <= 0.0005) return
        const R = r ?? (typeof place === 'string' ? SL.R[place] : 8)
        const y = (n) => pl.yF - pl.h * n, x = (i) => pl.xL + ((i + 1) * pl.w) / 8
        const dy = lift ? -(lift.rise + lift.up * pl.h) : 0
        g.setAttribute('transform', dy ? `translate(0 ${dy.toFixed(3)})` : '')
        const glow = lift ? clamp(lift.glow) : 0
        if (Math.abs(glow - glowLast) > 1e-4) {
          glowLast = glow
          const k = (1 + SL.LIFT.bright * glow).toFixed(4)
          gains.forEach((f) => f.setAttribute('slope', k))
          if (glow > 0.0005) g.setAttribute('filter', `url(#${id}-light)`)
          else g.removeAttribute('filter')
        }
        cells.forEach((el, k) => {
          const v = count ? clamp(count(k)) : 0
          L.show(el, SL.COUNT.a * v)
          if (v > 0.0005) { el.setAttribute('x', f2(pl.xL)); el.setAttribute('width', f2(pl.w)); el.setAttribute('y', f2(y(SL.n0 + k + 1) + SL.COUNT.inset)); el.setAttribute('height', f2(Math.max(0, pl.h - 2 * SL.COUNT.inset))) }
        })
        const pts = SL.N.map((n, i) => [x(i), y(n)])
        thread.forEach((el, i) => {
          const u = th ? clamp(th(i)) : 0
          L.show(el, u > 0 ? 1 : 0)
          if (u <= 0) return
          el.setAttribute('x1', f2(pts[i][0])); el.setAttribute('y1', f2(pts[i][1]))
          el.setAttribute('x2', f2(lerp(pts[i][0], pts[i + 1][0], u))); el.setAttribute('y2', f2(lerp(pts[i][1], pts[i + 1][1], u)))
        })
        if (run && run.a > 0.0005) {
          runP.setAttribute('d', pts.map((p, i) => (i ? 'L' : 'M') + f2(p[0]) + ' ' + f2(p[1])).join(''))
          runP.setAttribute('stroke-dasharray', '0.18 2'); runP.setAttribute('stroke-dashoffset', (0.18 - 1.18 * clamp(run.u)).toFixed(4))
          L.show(runP, run.a)
        } else L.show(runP, 0)
        beads.forEach((b, i) => {
          const s = bf ? bf(i) || {} : { a: 0 }, ba = s.a ?? 1, on = ba > 0.0005
          b.draw(on ? { x: pts[i][0], y: pts[i][1], r: R, a: ba, color: C.amber, lit: s.lit ?? 0, scale: s.scale ?? 1 } : null)
          L.show(keys[i], on ? ba : 0)
          if (on) { keys[i].setAttribute('cx', f2(pts[i][0])); keys[i].setAttribute('cy', f2(pts[i][1])); keys[i].setAttribute('r', f2(R * (s.scale ?? 1) + SL.KEY)) }
        })
        const fa = fr ? clamp(fr.a ?? 1) : 0
        L.show(frame, fa)
        if (fa > 0.0005) {
          const top = y(fr.top ?? SL.n1), bot = y(fr.bot ?? SL.n0), o = SL.FRAME.out
          frame.setAttribute('x', f2(pl.xL - o)); frame.setAttribute('width', f2(pl.w + 2 * o)); frame.setAttribute('y', f2(top)); frame.setAttribute('height', f2(Math.max(0, bot - top)))
          const dr = clamp(fr.draw ?? 1)
          if (dr < 1) frame.setAttribute('stroke-dasharray', `${dr.toFixed(4)} 1`); else frame.removeAttribute('stroke-dasharray')
          frame.setAttribute('stroke', L.mixHex(C.gold, '#ffffff', 0.55 * clamp(fr.lit ?? 0)))
        }
      },
    }
  }
})()
