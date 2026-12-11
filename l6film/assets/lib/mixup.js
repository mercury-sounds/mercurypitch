/* Find Your Pitch, Lesson 6 kit: the mix-up card's rows and miniatures, and Tavi's dashed guesses (HANDOFFS
   § Chapter 4, The mix-up card and How the card is built; STORYBOARD 8i to 8k, 9a, 9b). window.L, after
   tune.js. Lesson 5's mixup.js where it fits: its L.beliefRow (a row of words with a dashed underline and
   its "?") is kept and made general, and is every dashed guess in this film; Lesson 5's press pair, chart
   and reassembly were its own and are gone. The card is frame-fixed (hud): the miniatures are the tune chart
   at L.TUNE.P.MINI1 and MINI2, so the chart that shrinks into the card is the same drawing.

     L.MIXUP            ROWS (text from x 300; HANDOFFS' table): row1a 'Change every note, keep the intervals:'
                        Outfit 600 36 ink baseline 230, row1b 'still "Twinkle"' serif italic 48 ink 289; row2a
                        'Keep five notes, swap two intervals:' 410, row2b 'not "Twinkle"' 469; row3 'not a list of
                        notes' Outfit 600 40 baseline 539 (ink-2, an L.GUESS underline 12 px under it and its "?" 16
                        px after it, at its size, until "Right.", then ink with an ink check, x 622 to 646, y 517 to
                        539); row4a 'COMMON MIX-UP' mono 500 30 ink-2 587, row4b 'a tune is a list of notes' Outfit
                        600 36 ink-2 630 with an L.GUESS underline at y 642, row4c 'on a piano: a row of keys to
                        press' Outfit 600 32 ink 683; row5a 'THE BETTER IDEA' mono 500 30 ink-2 737, row5b 'a tune is
                        a pattern of intervals' serif italic 72 ink 804. MINI1 (the chart at { 0.396, 1045, 39 }: x
                        1180 to 1640, y 150 to 340, sixteen rows: the ghost on C and the line on F♯) and MINI2
                        ({ 0.396, 1045, 184 }: y 366 to 485, ten rows: the line on C and the dashed copy); DROP 145
                        (miniature 2's line drops out of miniature 1, 272.22 to 272.72); KEYS (eight keys x 1180 to
                        1500, y 620 to 690, the presses in the tune's order: keys 0 0 4 4 5 5 4, 0.1 s apart; a
                        drawing with no names and no numerals)
     const row = L.beliefRow(svg, { text, x, y, size = 40, weight = 600, family = 'outfit', underline = 12,
                                    q = true, qGap = 16, check = true, anchor = 'start' })
                        a guess: the words (ink-2), a dashed L.GUESS underline `underline` px under the baseline,
                        drawn on left to right, and, with q, a "?" at the words' size 16 px after their end; with
                        check, the "?" becomes an ink check (24 px, at the "?"'s place) and the underline goes,
                        the words lighting to ink. Every guess of Tavi's: "a different tune?" (S1, x 352, baseline
                        345, underline at 356: give underline 11), "not a list of notes", "narrower?" (the board's
                        row 2), "a leap?" (the recap), and the dashed belief "a tune is a list of notes" (q false)
     row.draw({ a = 1, line = 1 (0..1 the underline drawn), qA = 1, qScale = 1, check = 0 (0..1), lit = 0
                (0..1 to ink), dx = 0, dy = 0 })    row.end() the words' measured end
     const k = L.keys(svg, { x0 = 1180, x1 = 1500, y0 = 620, y1 = 690, n = 8 })
     k.draw({ a = 1, draw = 1 (0..1 drawn left to right), press: (i) => 0..1 (key i's light) })
                        white keys as chrome outlines (2 px at 40 %), a pressed key lit chrome 40 %
     L.MIXUP.pressAt(t, t0) -> (i) => key i's light from the presses starting at t0 (L.lit, 0.1 s apart)
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  L.MIXUP = {
    ROWS: {
      row1a: { text: 'Change every note, keep the intervals:', x: 300, y: 230, size: 36 },
      // Lesson 6 (LEAD-ANSWERS 62, 70): the two sub-lines 3 px lower than the board's first numbers (286, 466), so the
      // typographic quotes, which rise 2.2 px over the straight ones the board measures, clear their lines by 12 px
      row1b: { text: 'still “Twinkle”', x: 300, y: 289, size: 48, family: 'serif' },
      row2a: { text: 'Keep five notes, swap two intervals:', x: 300, y: 410, size: 36 },
      row2b: { text: 'not “Twinkle”', x: 300, y: 469, size: 48, family: 'serif' },
      row3: { text: 'not a list of notes', x: 300, y: 539, size: 40 },
      row4a: { text: 'COMMON MIX-UP', x: 300, y: 587, size: 30, family: 'mono', weight: 500, fill: C.ink2, tracking: 0.18 },
      row4b: { text: 'a tune is a list of notes', x: 300, y: 630, size: 36 },
      row4c: { text: 'on a piano: a row of keys to press', x: 300, y: 683, size: 32 },
      row5a: { text: 'THE BETTER IDEA', x: 300, y: 737, size: 30, family: 'mono', weight: 500, fill: C.ink2, tracking: 0.18 },
      row5b: { text: 'a tune is a pattern of intervals', x: 300, y: 804, size: 72, family: 'serif' },
    },
    MINI1: { place: { s: 0.396, dx: 1045, dy: 39 }, rows: [0, 15], box: { x0: 1180, x1: 1640, y0: 150, y1: 340 } },
    MINI2: { place: { s: 0.396, dx: 1045, dy: 184 }, rows: [0, 9], box: { x0: 1180, x1: 1640, y0: 366, y1: 485 } },
    DROP: 145,
    KEYS: { x0: 1180, x1: 1500, y0: 620, y1: 690, n: 8, presses: [0, 0, 4, 4, 5, 5, 4], gap: 0.1 },
    CHECK: { x0: 622, x1: 646, y0: 517, y1: 539 },
  }
  L.MIXUP.pressAt = (t, t0) => (i) => {
    let k = 0
    L.MIXUP.KEYS.presses.forEach((key, j) => { if (key === i) k = Math.max(k, L.lit(t, [t0 + j * L.MIXUP.KEYS.gap])) })
    return k
  }

  // Tavi's guess (Lesson 5's beliefRow, general): the words, the dashed underline, the "?", then the check
  L.beliefRow = (svg, { text = L.MIXUP.ROWS.row3.text, x = 300, y = 539, size = 40, weight = 600, family = 'outfit', underline = 12, q = true, qGap = 16, check = true, anchor = 'start' } = {}) => {
    const id = L.uid('belief')
    const g = L.svg('g', { class: 'guess-row', opacity: 0, 'data-own': 'belief' }, svg)          // one unit for tools/clearance.mjs
    const label = L.label(g, text, { x, y, size, weight, family, anchor, fill: C.ink2 })
    label.draw({ a: 1 })
    const defs = L.svg('defs', {}, g)
    const clip = L.svg('clipPath', { id: id + '-c' }, defs)
    const clipR = L.svg('rect', { x: x - 4, y: y + underline - 10, height: 20, width: 0 }, clip)
    const line = L.svg('path', { fill: 'none', stroke: L.GUESS.stroke, 'stroke-width': L.GUESS.width, 'stroke-dasharray': L.GUESS.dash, 'clip-path': `url(#${id}-c)` }, g)
    const qEl = q ? L.text(g, '?', { x, y, size, weight, family: family === 'serif' ? 'outfit' : family, fill: L.GUESS.stroke, opacity: 0 }) : null
    const ck = check ? L.check(g, { x: 0, y: 0, size: 24, color: C.ink, width: 4 }) : null
    let x0 = x, end = x
    const layout = () => {
      const m = L.measure(text, { size, family, weight })
      x0 = anchor === 'end' ? x - m.adv : anchor === 'middle' ? x - m.adv / 2 : x
      end = x0 + m.end
      line.setAttribute('d', `M${f2(x0)} ${f2(y + underline)} L${f2(end)} ${f2(y + underline)}`)
      clipR.setAttribute('x', f2(x0 - 4))
      if (qEl) qEl.setAttribute('x', f2(end + qGap))
      if (ck) ck.g.setAttribute('transform', `translate(${f2(end + qGap + 12)} ${f2(y - 11)})`)
    }
    layout()
    L.afterFonts(layout)
    const R = {
      g, label, line, q: qEl, check: ck, end: () => end,
      draw({ a = 1, line: u = 1, qA = 1, qScale = 1, check: c = 0, lit = 0, dx = 0, dy = 0 } = {}) {
        g.setAttribute('opacity', clamp(a).toFixed(3))
        g.setAttribute('transform', dx || dy ? `translate(${f2(dx)} ${f2(dy)})` : '')
        label.el.setAttribute('fill', L.mixHex(C.ink2, C.ink, Math.max(clamp(lit), clamp(c))))
        clipR.setAttribute('width', f2((end - x0 + 8) * clamp(u)))
        line.setAttribute('opacity', (1 - clamp(c)).toFixed(3))
        if (qEl) L.place(qEl, { a: clamp(qA) * (1 - clamp(c)), scale: qScale, ox: end + qGap, oy: y })
        if (ck) ck.draw(c, c > 0 ? 1 : 0)
      },
    }
    return R
  }

  L.keys = (svg, { x0 = 1180, x1 = 1500, y0 = 620, y1 = 690, n = 8 } = {}) => {
    const g = L.svg('g', { class: 'keys', opacity: 0 }, svg)
    const w = (x1 - x0) / n
    const keys = []
    for (let i = 0; i < n; i++) {
      const kg = L.svg('g', { opacity: 0 }, g)
      const lit = L.svg('rect', { x: f2(x0 + i * w + 1), y: y0 + 1, width: f2(w - 2), height: y1 - y0 - 2, rx: 3, fill: C.chrome, 'fill-opacity': 0.4, opacity: 0 }, kg)
      L.svg('rect', { x: f2(x0 + i * w + 1), y: y0 + 1, width: f2(w - 2), height: y1 - y0 - 2, rx: 3, fill: 'none', stroke: C.chrome, 'stroke-opacity': 0.4, 'stroke-width': 2 }, kg)
      keys.push({ g: kg, lit })
    }
    return {
      g, keys,
      draw({ a = 1, draw = 1, press = null } = {}) {
        g.setAttribute('opacity', clamp(a).toFixed(3))
        keys.forEach((k, i) => {
          k.g.setAttribute('opacity', clamp(draw * n - i).toFixed(3))
          k.lit.setAttribute('opacity', clamp(press ? press(i) : 0).toFixed(3))
        })
      },
    }
  }
})()
