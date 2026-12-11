/* Find Your Pitch, Lesson 7 kit: chapter 4's mix-up card, and Tavi's dashed guesses (HANDOFFS § Chapter 4, "The mix-up
   card"; STORYBOARD 8j; § Codes: Tavi's beliefs are dashed ink-2 with a "?"). window.L, after gauge.js. Lesson 6's
   rows, miniatures and keys were that film's and are gone; L.beliefRow carries over as it was.

     L.MIXUP              PANEL (x 290 to 1630, y 100 to 790, a 2 px outline), ROW1 ('COMMON MIX-UP' Mono 30, ink-2,
                          x 330, baseline 162, over 'a good singer has the widest range' serif italic 60, ink, baseline
                          232, a 3 px dashed underline at y 246), ROW2 ('BETTER' at baseline 668 over 'a slice, sung
                          with ease, in your comfortable middle' serif italic 56, baseline 736, lit part by part),
                          FIGURE (the chart shrunk once: the column at `card`, the trace from x 946, 434 px long, on
                          lines 14 px apart; "least" beside its nearest dot; the tune's label left of the column:
                          L.nineOf24(hud, 'card')), SHRINK (0.8 s, power2.inOut)
     const mc = L.mixupCard(under, hud)   `under`: the stage its panel is drawn in, under the figure (the world's, at
                          F0); `hud`: its two rows of type
     mc.draw({ a = 1, panel = 1, row1: { a, line = 1 (0..1 the dashes drawn) }, row2: { a, parts: (j) => 0..1 } })
     L.beliefRow(svg, { text, x, y, size = 40, weight, family, underline = 12, q = true, qGap = 16, check = true, anchor })
                          -> { end(), draw({ a, line, qA, qScale, check, lit, dx, dy, dashes, litBy }) }   every dashed guess of
                          Tavi's: the words in ink-2, a 3 px dashed underline (dash 10, gap 8) drawn on, its "?", and
                          the ink check that answers it
     mc.el                for a probe
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  const M = (L.MIXUP = {
    PANEL: [290, 100, 1630, 790],
    ROW1: { kicker: { text: 'COMMON MIX-UP', x: 330, y: 162 }, belief: { text: 'a good singer has the widest range', x: 330, y: 232, size: 60, underline: 14 } },
    ROW2: { kicker: { text: 'BETTER', x: 330, y: 668 }, idea: { parts: ['a slice,', ' sung with ease,', ' in your comfortable middle'], x: 330, y: 736, size: 56 } },
    FIGURE: { place: 'card', trace: { x0: 946, len: 434 }, from: { x0: 720, len: 700 } },
    SHRINK: { dur: 0.8, ease: 'power2.inOut' },
  })

  // Tavi's guess (Lesson 5's beliefRow, general): the words, the dashed underline, the "?", then the check
  L.beliefRow = (svg, { text = '', x = 300, y = 539, size = 40, weight = 600, family = 'outfit', underline = 12, q = true, qGap = 16, check = true, anchor = 'start' } = {}) => {
    const id = L.uid('belief')
    const g = L.svg('g', { class: 'guess-row', opacity: 0, 'data-own': 'belief' }, svg)          // one unit for tools/clearance.mjs
    const label = L.label(g, text, { x, y, size, weight, family, anchor, fill: C.ink2 })
    label.draw({ a: 1 })
    const defs = L.svg('defs', {}, g)
    const clip = L.svg('clipPath', { id: id + '-c' }, defs)
    const clipR = L.svg('rect', { x: x - 4, y: y + underline - 10, height: 20, width: 0 }, clip)
    const line = L.svg('path', { fill: 'none', stroke: L.GUESS.stroke, 'stroke-width': L.GUESS.width, 'stroke-dasharray': L.GUESS.dash, 'clip-path': `url(#${id}-c)` }, g)
    const qEl = q ? L.text(g, '?', { x, y, size, weight, family: family === 'serif' ? 'outfit' : family, fill: L.GUESS.stroke, opacity: 0 }) : null
    const ck = check ? L.check(g, { x: 0, y: 0, size: 22, color: C.ink, width: 4 }) : null
    let x0 = x, end = x
    const layout = () => {
      const m = L.measure(text, { size, family, weight })
      x0 = anchor === 'end' ? x - m.adv : anchor === 'middle' ? x - m.adv / 2 : x
      end = x0 + m.end
      line.setAttribute('d', `M${f2(x0)} ${f2(y + underline)} L${f2(end)} ${f2(y + underline)}`)
      clipR.setAttribute('x', f2(x0 - 4))
      if (qEl) qEl.setAttribute('x', f2(end + qGap))
      if (ck) ck.g.setAttribute('transform', `translate(${f2(end + qGap + 11)} ${f2(y - 12)})`)      // Lesson 7: r 11, centred 16 + 11 px after the words, on their middle
    }
    layout()
    L.afterFonts(layout)
    const R = {
      g, label, line, q: qEl, check: ck, end: () => end,
      // Lesson 7: dashes (the underline's alpha; by default it gives way to the check) and litBy (what lights the
      // words to ink; by default the check does): "not always?" keeps its dashes and its ink-2 under its check
      draw({ a = 1, line: u = 1, qA = 1, qScale = 1, check: c = 0, lit = 0, dx = 0, dy = 0, dashes = null, litBy = null } = {}) {
        L.show(g, a)
        g.setAttribute('transform', dx || dy ? `translate(${f2(dx)} ${f2(dy)})` : '')
        label.el.setAttribute('fill', L.mixHex(C.ink2, C.ink, litBy != null ? clamp(litBy) : Math.max(clamp(lit), clamp(c))))
        clipR.setAttribute('width', f2((end - x0 + 8) * clamp(u)))
        line.setAttribute('opacity', (dashes != null ? clamp(dashes) : 1 - clamp(c)).toFixed(3))
        if (qEl) L.place(qEl, { a: clamp(qA) * (1 - clamp(c)), scale: qScale, ox: end + qGap, oy: y })
        if (ck) ck.draw(c, c > 0 ? 1 : 0)
      },
    }
    return R
  }

  L.mixupCard = (under, hud) => {
    const us = under.tagName && under.tagName.toLowerCase() === 'svg' ? under : L.stageOf(under)
    const hs = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : L.stageOf(hud)
    const P = M.PANEL
    const panel = L.svg('rect', { class: 'mixup-panel', fill: C.ground, 'fill-opacity': 0.9, stroke: C.chrome, 'stroke-opacity': 0.4, 'stroke-width': 2, opacity: 0 }, us)
    L.outlineRect(panel, P[0], P[1], P[2] - P[0], P[3] - P[1], 2, 16)
    const root = L.svg('g', { class: 'mixup-card', opacity: 0, 'data-own': 'mixup', 'data-plate': '' }, hs)
    const k1 = L.text(root, M.ROW1.kicker.text, { x: M.ROW1.kicker.x, y: M.ROW1.kicker.y, size: 30, family: 'mono', weight: 500, fill: C.ink2, tracking: 0.18 })
    const belief = L.beliefRow(root, { text: M.ROW1.belief.text, x: M.ROW1.belief.x, y: M.ROW1.belief.y, size: M.ROW1.belief.size, family: 'serif', underline: M.ROW1.belief.underline, q: false, check: false })
    belief.label.el.setAttribute('fill', C.ink)
    const k2 = L.text(root, M.ROW2.kicker.text, { x: M.ROW2.kicker.x, y: M.ROW2.kicker.y, size: 30, family: 'mono', weight: 500, fill: C.ink2, tracking: 0.18 })
    const idea = L.label(root, M.ROW2.idea.parts.join(''), { x: M.ROW2.idea.x, y: M.ROW2.idea.y, size: M.ROW2.idea.size, family: 'serif' })
    const ideaLit = idea.parts(M.ROW2.idea.parts)
    return {
      g: root, panel, belief,
      el: { panel, k1, belief: belief.label.el, dashes: belief.line, k2, idea: idea.el },
      draw({ a = 1, panel: pA = 1, row1 = null, row2 = null } = {}) {
        L.show(panel, a * pA); L.show(root, a)
        if (a <= 0.0005) return
        const r1 = row1 || { a: 0 }, r2 = row2 || { a: 0 }
        L.show(k1, r1.a ?? 1)
        belief.draw({ a: r1.a ?? 1, line: r1.line ?? 1, lit: 1 })
        L.show(k2, r2.a ?? 1)
        idea.draw({ a: r2.a ?? 1 }); ideaLit((j) => (r2.parts ? r2.parts(j) : 1))
      },
    }
  }
})()
