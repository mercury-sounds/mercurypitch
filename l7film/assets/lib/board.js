/* Lesson 7's kit step (KIT-HYGIENE 5) made the joined two-bead figure at 1.1 this board's own (Lesson 6's S9 and S10
   drew it locally). This file is Lesson 6's own and is NOT loaded by Lesson 7's film (assets/lib/scripts.txt): it is
   kept for the films after it, and proved on lab/kit-src/legacy.html.

   Find Your Pitch, Lesson 6 kit: the anchor board, chapter 5's frame-fixed card that grows a row at a time
   (HANDOFFS § Chapter 5, The anchor board; STORYBOARD 9f to 9n, 10a, 10b). window.L, after recap.js (it is drawn
   on L.panel). hud px.

     L.BOARD            PANEL x 270 to 1650, y 535 to 787 (L.panel), opening over 0.35 s (316.05 to 316.40, on
                        ground the rising chart has left), with three faint slot lines; HEADING 'hear a leap: which
                        tune starts that way?' Outfit 500 30 ink, x 300, baseline 571; ROWS baselines 631, 695 and
                        759, Outfit 600 48 ink-2, each part lit to ink as it is said: a two-bead figure x 300 to 380,
                        y baseline - 40 to + 8 (two beads r 8 on five faint rows, the lower on baseline - 3, the
                        upper one higher by its semitones, an octave OCTAVE 26 px, so both beads' ink stands 3 px
                        inside the rows, LEAD-ANSWERS 93; lit as its interval sounds), the name from x 410,
                        the label from x 800, the tune from x 980; TEXT the three rows' words (Perfect fifth, P5 ·
                        7, "twin-kle, twin-kle" / Perfect fourth, P4 · 5, "Should auld" / Octave, P8 · 12, Lesson 1's
                        two As) and SEMIS (7, 5, 12); WAIT (row 2 waits with a "?" Outfit 600 48 ink at x 410;
                        Tavi's 'narrower?' Outfit 600 48 ink-2 with an L.GUESS underline 12 px under its baseline
                        takes its place, gets an ink check, and gives way to the filled row); STEM (a 1.5 px chrome
                        line from the ruler's foot, (308, 477.75) at P5b, down to the board's top edge, (308, 535))
     const bd = L.board(hud)
     bd.draw({ a = 1, open = 1 (0..1 the panel opening downward from its top edge, power2.out by the scene),
               heading: alpha, rows: (r) => ({ a, figure (alpha), lit: { name, label, tune } (0..1 each, ink-2 to
               ink), figLit (0..1 the figure's beads lit, the interval sounding), color }), wait: { a, q (the "?"
               alpha), guess: { a, line, check } (her 'narrower?'), dy }, stem: { a, y0 = 477.75 } })
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  const B = (L.BOARD = {
    PANEL: { x0: 270, x1: 1650, y0: 535, y1: 787 },
    HEADING: { text: 'hear a leap: which tune starts that way?', x: 300, y: 571, size: 30, weight: 500 },
    ROWS: [631, 695, 759],
    X: { figure: 300, name: 410, label: 800, tune: 980 },
    OCTAVE: 26,
    SIZE: 48,
    TEXT: [
      ['Perfect fifth', 'P5 · 7', '“twin-kle, twin-kle”'],
      ['Perfect fourth', 'P4 · 5', '“Should auld”'],
      ['Octave', 'P8 · 12', 'Lesson 1’s two As'],
    ],
    SEMIS: [7, 5, 12],
    WAIT: { q: '?', guess: 'narrower?' },
    STEM: { x: 308, y0: 477.75, y1: 535 },
  })

  L.board = (hud) => {
    const svg = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : L.stageOf(hud)
    const root = L.svg('g', { class: 'anchor-board', opacity: 0 }, svg)
    const P = B.PANEL
    const panel = L.panel(root, { x0: P.x0, y0: P.y0, x1: P.x1, y1: P.y1 })
    const id = L.uid('board')
    const defs = L.svg('defs', {}, root)
    const clip = L.svg('clipPath', { id: id + '-c' }, defs)
    const clipR = L.svg('rect', { x: P.x0 - 4, y: P.y0 - 4, width: P.x1 - P.x0 + 8, height: 0 }, clip)
    const inner = L.svg('g', { 'clip-path': `url(#${id}-c)` }, root)
    const slots = B.ROWS.map((b) => L.svg('line', { x1: P.x0 + 24, x2: P.x1 - 24, y1: b + 22, y2: b + 22, stroke: C.chrome, 'stroke-opacity': 0.08, 'stroke-width': 1 }, inner))
    const heading = L.label(inner, B.HEADING.text, { x: B.HEADING.x, y: B.HEADING.y, size: B.HEADING.size, weight: B.HEADING.weight })
    // Lesson 7's kit step (KIT-HYGIENE 5; Lesson 6's S9 and S10 drew this locally): a figure reads as an interval,
    // not as bullets: drawn FIG_K (1.1) times about its top edge (baseline - 40), its two beads joined by their line
    // (chrome, 3 px on screen) under them; the waiting figure (`wait`) shows both beads empty (chrome rings, 2 px)
    // with no line: the interval is not known yet
    const FIG_K = 1.1
    const figure = (b, semis, wait = false) => {
      const g = L.svg('g', { opacity: 0 }, inner)
      const sub = L.svg('g', { transform: `matrix(${FIG_K} 0 0 ${FIG_K} ${f2(340 * (1 - FIG_K))} ${f2((b - 40) * (1 - FIG_K))})` }, g)
      for (let m = 0; m < 5; m++) L.svg('rect', { x: B.X.figure, width: 80, y: f2(b - 40 + 9.6 * m), height: 9.6, fill: C.ink, 'fill-opacity': m % 2 ? 0.025 : 0.06 }, sub)
      // both beads' ink inside the five rows (b - 40 to b + 8) by 3 px (LEAD-ANSWERS 93): the lower on b - 3, an
      // octave 26 px over it
      const yLo = b - 3, yUp = yLo - (B.OCTAVE * semis) / 12
      const join = wait ? null : L.svg('line', { x1: 320, y1: yLo, x2: 360, y2: yUp, stroke: C.chrome, 'stroke-width': f2(3 / FIG_K), 'stroke-linecap': 'round' }, sub)
      const beads = [[320, yLo], [360, yUp]].map(([x, y]) => {
        const halo = L.svg('circle', { cx: x, cy: y, r: 14, fill: C.blue, 'fill-opacity': 0.18, opacity: 0, 'data-clear-skip': '' }, sub)   // LEAD-ANSWERS 103
        const c = wait
          ? L.svg('circle', { cx: x, cy: y, r: f2(8 - 1 / FIG_K), fill: 'none', stroke: C.chrome, 'stroke-width': f2(2 / FIG_K) }, sub)
          : L.svg('circle', { cx: x, cy: y, r: 8, fill: C.chrome }, sub)
        return { halo, c }
      })
      return { g, beads, join }
    }
    const rows = B.ROWS.map((b, r) => {
      const g = L.svg('g', { opacity: 0 }, inner)
      const fig = figure(b, B.SEMIS[r])
      g.appendChild(fig.g)
      const parts = B.TEXT[r].map((txt, j) => L.label(g, txt, { x: [B.X.name, B.X.label, B.X.tune][j], y: b, size: B.SIZE, fill: C.ink2 }))
      return { g, fig, parts }
    })
    const waitQ = L.label(inner, B.WAIT.q, { x: B.X.name, y: B.ROWS[1], size: B.SIZE })
    const waitFig = figure(B.ROWS[1], 0, true)             // the waiting row's figure: two empty beads on the lower bead's row
    const guess = L.beliefRow(inner, { text: B.WAIT.guess, x: B.X.name, y: B.ROWS[1], size: B.SIZE, q: false, check: true })
    const stem = L.svg('line', { x1: B.STEM.x, x2: B.STEM.x, y1: B.STEM.y0, y2: B.STEM.y1, stroke: C.chrome, 'stroke-width': 1.5, opacity: 0 }, root)
    return {
      g: root, panel, heading, rows, waitQ, waitFig, guess, stem,
      draw({ a = 1, open = 1, heading: hA = 0, rows: rf = null, wait = null, stem: st = null } = {}) {
        root.setAttribute('opacity', clamp(a).toFixed(3))
        const foot = L.lerp(P.y0, P.y1, clamp(open))
        panel.draw({ a: open > 0 ? 1 : 0, y1: foot })
        clipR.setAttribute('height', f2(foot - P.y0 + 8))
        heading.draw({ a: hA })
        rows.forEach((R, r) => {
          const s = rf ? rf(r) || {} : {}
          R.g.setAttribute('opacity', clamp(s.a ?? 0).toFixed(3))
          R.fig.g.setAttribute('opacity', clamp(s.figure ?? s.a ?? 0).toFixed(3))
          const lit = s.lit || {}
          ;['name', 'label', 'tune'].forEach((k, j) => R.parts[j].el.setAttribute('fill', L.mixHex(C.ink2, C.ink, lit[k] ?? 0)))
          R.parts.forEach((p) => p.draw({ a: 1 }))
          const fl = clamp(s.figLit ?? 0), col = s.color === 'orange' ? C.orange : C.blue
          R.fig.beads.forEach((bd) => { bd.c.setAttribute('fill', fl > 0 ? L.mixHex(C.chrome, col, fl) : C.chrome); bd.halo.setAttribute('fill', col); bd.halo.setAttribute('opacity', fl.toFixed(3)) })
        })
        const w = wait || { a: 0 }
        waitQ.draw({ a: (w.a ?? 0) * (w.q ?? 1) })
        waitFig.g.setAttribute('opacity', clamp(w.a ?? 0).toFixed(3))
        const gs = w.guess || { a: 0 }
        guess.draw({ a: (w.a ?? 0) * (gs.a ?? 0), line: gs.line ?? 1, check: gs.check ?? 0 })
        const sa = st ? clamp(st.a ?? 1) : 0
        stem.setAttribute('opacity', sa.toFixed(3))
        if (st) stem.setAttribute('y1', f2(st.y0 ?? B.STEM.y0))
      },
    }
  }
})()
