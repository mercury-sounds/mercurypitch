/* Find Your Pitch, Lesson 6 kit: the recap and the practise cards (HANDOFFS § The recap and the practise cards
   (S12; F0); § The cuts, S11 to S12 and S12 to S13). window.L, after turn.js. Lesson 5's recap.js with the
   same names: L.panel and L.glyph carried, L.RECAP with this film's recap. The question and the cards are
   frame-fixed (hud); the recap chart is the tune chart at L.TUNE.P.PR (world, at F0 the same pixels).

     L.RECAP            FROM (the guide's rows on F-turn's pixels at the matched cut: x 1032 to 1800, y 150 to 524,
                        thirteen rows of 28.8), TO (the recap chart's upper thirteen rows, k 3 to 15 at PR: x 310 to
                        1609, y 150 to 587, rows of 33.6), rowsAt(u) the rows' rect through the glide (442.80 to
                        444.00, power2.inOut by the scene: they keep their top edge and grow leftward), placeAt(u)
                        the tune chart's { place, x0, x1 } that draws rows k 3 to 15 on that rect; CUT_ROWS (the
                        kit pass, LEAD-ANSWERS 133: the 13 row lines' whole pixel rows at the matched cut, bottom
                        line first, each line 1 px high on its row, S11's last frame and S12's first alike); PLACE (PR
                        { 1.12, -70.8, -163.6 }: sixteen rows x 310 to 1609, y 150 to 687.6, column 179.2, beads r
                        22.4; rows 0 to 2 fade in under the glided ones); QUESTION (serif italic 56 ink, centred x
                        960, baseline 116; its ring timer 16 px after its measured end, on its middle; TEXTS 'What
                        stayed the same?', 'A step or a leap?', 'Is this “Twinkle”?'); CARD1 (the six gold gap
                        numbers, Outfit 600 48 tabular, each centred between its two paired segments: x 489 668 848
                        1027 1206 1385, baselines 587 469 352 318 285 318; 'the intervals' serif italic 64 centred,
                        baseline 772); CARD2 (no ticks under the chart, LEAD-ANSWERS 93; C at (758,
                        670.8) and F at (937.2, 502.8) on the chart; Tavi's 'a leap?' Outfit 600 40 ink-2 x 979
                        baseline 517, its check 16 px after it; 'P4 · 5' Outfit 600 48 right-aligned x 740 baseline
                        577; 'like “Should auld”' Outfit 600 30 ink-2 right-aligned x 740 baseline 623); CARD3 ('2
                        intervals changed' Outfit 600 44 x 340 baseline 250; 'the sizes count too' serif italic 56 x
                        340 baseline 316; the tune's '+7' and '+2' at x 668 and 1027, Outfit 600 48 ink, baseline 748;
                        under each the swap's '+2' and '+7' ink-2, baseline 800, over an L.GUESS underline at y 810,
                        56 wide); IT (the Interval Trainer card: its panel x 130 to 1010 from y 96, its foot easing
                        down as its rows land, FEET 300 370 498 570 618 748, 0.3 s power2.out, each ending as its row
                        lands; its rows' words, fonts, x and baselines; the two-bead glyph x 170 to 210, y 318 to 346;
                        the address underlined at y 474 from "pitch"); REST (the rest card: panel x 1034 to 1690, y 96
                        to 350; its lines from x 1064); LEAP (the Leap card: panel x 1034 to 1690, y 374 to 620; its
                        lines; its glyph's beads r 8 at (1072, 521) and (1090, 509), which leave for the tease's
                        column: L.COLUMN.carry); DRIFT (the three cards up 14 px over 1.2 s, sine.inOut, in composited
                        layers: L.RECAP.drift(t, t0))
     const pn = L.panel(svg, { x0, y0, x1, y1, r = 16 })
     pn.draw({ a = 1, y1 = null (its foot, eased by the scene as rows land), dy = 0 })
                        chrome 25 % stroke, 2 px, stroked outside the box (Lesson 6: the box is the ink's inner edge,
                        DECISIONS 131), obsidian fill 85 %
     L.glyph(svg, kind, { x, y, dx = 18, dy = -12, r = 8 }) -> { g, dot(i), dots, draw({ a, dy, lit: (i) => 0..1 }) }
                        Lesson 6's 'pair': two chrome beads r 8, the first at (x, y), the second dx right and dy
                        higher (the cards' "two notes, the second higher": the Interval Trainer card's at (178, 338)
                        with dx 24, the Leap card's at (1072, 521)); lit blue. Lesson 5's 'glide', 'hold' and 'dots'
                        stay
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  const FROM = { x0: 1032, x1: 1800, y0: 150, y1: 524 }
  const TO = { x0: 310, x1: 1609, y0: 150, y1: 586.8 }
  L.RECAP = {
    FROM, TO,
    rowsAt: (u) => ({ x0: L.lerp(FROM.x0, TO.x0, clamp(u)), x1: L.lerp(FROM.x1, TO.x1, clamp(u)), y0: 150, y1: L.lerp(FROM.y1, TO.y1, clamp(u)) }),
    PLACE: { s: 1.12, dx: -70.8, dy: -163.6 },
    // the matched cut's row lines on whole pixels (LEAD-ANSWERS 133), one hand for both sides: line j (0 the bottom)
    // covers screen row CUT_ROWS[j] alone, the pixel row nearest the middle of S11's line (524.4 - 28.8 j at F-turn)
    // and S12's (524 - 28.77 j at the glide's start), so it reads at its 24 % (2.0:1) and moves under 0.6 px
    CUT_ROWS: [524, 495, 466, 437, 409, 380, 351, 322, 293, 265, 236, 207, 178],
    QUESTION: { x: 960, y: 116, size: 56, TEXTS: ['What stayed the same?', 'A step or a leap?', 'Is this “Twinkle”?'] },
    CARD1: { x: [489, 668, 848, 1027, 1206, 1385], y: [587, 469, 352, 318, 285, 318], size: 48, answer: { text: 'the intervals', x: 960, y: 772, size: 64 } },
    CARD2: {
      C: [758, 670.8], F: [937.2, 502.8], r: 22.4,
      guess: { text: 'a leap?', x: 979, y: 517, size: 40 },
      label: { text: 'P4 · 5', x: 740, y: 577, size: 48 },
      like: { text: 'like “Should auld”', x: 740, y: 623, size: 30 },
    },
    CARD3: {
      changed: { text: '2 intervals changed', x: 340, y: 250, size: 44 },
      sizes: { text: 'the sizes count too', x: 340, y: 316, size: 56 },
      tune: [{ text: '+7', x: 668 }, { text: '+2', x: 1027 }], tuneY: 748,
      swap: [{ text: '+2', x: 668 }, { text: '+7', x: 1027 }], swapY: 800, underlineY: 810, underlineW: 56,
    },
    IT: {
      panel: { x0: 130, x1: 1010, y0: 96, feet: [300, 370, 498, 570, 618, 748] },
      practise: { text: 'Practise it.', x: 170, y: 150, size: 40 },
      title: { text: 'Interval Trainer', x: 170, y: 250, size: 96, family: 'serif' }, rule: { x0: 170, x1: 970, y: 272 },
      glyph: { x: 178, y: 338, dx: 24, dy: -12 },
      sentence: { text: 'two notes, the second higher · sing them back', x: 226, y: 338, size: 32, PARTS: ['two notes,', 'the second higher', '· sing them back'] },
      free: { text: 'FREE', x: 170, y: 398, size: 30 },
      address: { text: 'mercurypitch.com/pitch-training', x: 170, y: 458, size: 52, underline: { from: 'pitch-training', y: 474 } },
      range: { lines: ['First set your voice range:', 'Settings › Singing Voice Range'], x: 170, y: 514, pitch: 34, size: 30, weight: 500 },
      tap: { text: 'then tap Interval Trainer', x: 170, y: 594, size: 32 },
      care: { lines: ['Sore, hoarse or unwell today? Just listen along.', 'Sing at about speaking volume, and stop immediately', 'if anything feels uncomfortable.'], x: 170, y: 652, pitch: 34, size: 30, family: 'inter', weight: 400 },
    },
    REST: {
      panel: { x0: 1034, x1: 1690, y0: 96, y1: 350 },
      eyebrow: { lines: ['after “Effortful”, “Uncomfortable”', 'or listening along'], x: 1064, y: 136, pitch: 34, size: 30, weight: 500 },
      title: { text: 'Rest today', x: 1064, y: 244, size: 72, family: 'serif' },
      body: { lines: ['Interval Trainer will be here when', 'your voice feels comfortable'], x: 1064, y: 296, pitch: 34, size: 30, weight: 500 },
    },
    LEAP: {
      panel: { x0: 1034, x1: 1690, y0: 374, y1: 620 },
      eyebrow: { text: 'For your ear · no singing', x: 1064, y: 408, size: 30, weight: 500 },
      title: { text: 'Ear Lab’s Leap', x: 1064, y: 475, size: 64, family: 'serif' },
      glyph: { x: 1072, y: 521, dx: 18, dy: -12 },
      line: { text: 'two notes: name the interval', x: 1112, y: 530, size: 30 },
      address: { lines: ['mercurypitch.com/ear-lab,', 'then tap Shape, then Leap'], x: 1064, y: 567, pitch: 34, size: 30 },
    },
    DRIFT: { dy: 14, dur: 1.2, ease: 'sine.inOut' },
  }
  L.RECAP.drift = (t, t0) => -L.RECAP.DRIFT.dy * L.prog(t, t0, L.RECAP.DRIFT.dur, L.RECAP.DRIFT.ease)
  // the tune chart's place that puts rows k 3 to 15 on rowsAt(u)'s rect (u 1: PLACE, PR): give it to ch.draw with
  // rows { k0: 3, k1: 15, x1 } through the glide
  L.RECAP.placeAt = (u) => {
    const r = L.RECAP.rowsAt(u), s = (r.y1 - r.y0) / 390, dx = r.x0 - 340 * s
    return { place: { s, dx, dy: r.y0 - 280 * s }, x0: 340, x1: (r.x1 - dx) / s }
  }

  L.panel = (svg, { x0 = 120, y0 = 140, x1 = 960, y1 = 330, r = 16 } = {}) => {
    const SW = 2
    const rect = L.svg('rect', { x: x0 - SW / 2, y: y0 - SW / 2, width: x1 - x0 + SW, height: y1 - y0 + SW, rx: r + SW / 2, fill: C.ground, 'fill-opacity': 0.85, stroke: C.chrome, 'stroke-opacity': 0.25, 'stroke-width': SW, opacity: 0 }, svg)
    return {
      g: rect,
      draw({ a = 1, y1: foot = null, dy = 0 } = {}) {
        rect.setAttribute('opacity', clamp(a).toFixed(3))
        rect.setAttribute('y', f2(y0 + dy - SW / 2))
        rect.setAttribute('height', f2(Math.max(0, (foot ?? y1) - y0 + SW)))
      },
    }
  }

  L.glyph = (svg, kind, { x = 270, y = 0, dx = 18, dy = -12, r = 8 } = {}) => {
    const g = L.svg('g', { opacity: 0, class: 'glyph' }, svg)
    const sk = { fill: 'none', stroke: C.chrome, 'stroke-width': 3, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }
    const dots = []
    let dot = (i) => [x + 2 + 9 * i, y]
    if (kind === 'pair') {
      for (let i = 0; i < 2; i++) dots.push(L.svg('circle', { cx: x + dx * i, cy: y + dy * i, r, fill: C.chrome }, g))
      dot = (i) => [x + dx * i, y + dy * i]
    } else if (kind === 'glide') {
      L.svg('path', { ...sk, d: `M${x + 8} ${y + 14} L${x + 8} ${y - 14} M${x + 1} ${y - 7} L${x + 8} ${y - 14} L${x + 15} ${y - 7}` }, g)
      L.svg('path', { ...sk, d: `M${x + 26} ${y - 14} L${x + 26} ${y + 14} M${x + 19} ${y + 7} L${x + 26} ${y + 14} L${x + 33} ${y + 7}` }, g)
    } else if (kind === 'hold') {
      L.svg('path', { ...sk, d: `M${x + 2} ${y + 8} Q${x + 8} ${y - 6} ${x + 14} ${y} L${x + 38} ${y}` }, g)
      L.svg('rect', { x: x + 36, y: y - 8, width: 3, height: 16, rx: 1.5, fill: C.chrome }, g)
    } else {
      for (let i = 0; i < 5; i++) dots.push(L.svg('circle', { cx: x + 2 + 9 * i, cy: y, r: 4, fill: C.chrome }, g))
    }
    return {
      g, dot, dots,
      draw({ a = 1, dy: ddy = 0, lit = null } = {}) {
        g.setAttribute('opacity', clamp(a).toFixed(3))
        g.setAttribute('transform', ddy ? `translate(0 ${f2(ddy)})` : '')
        if (lit) dots.forEach((d, i) => d.setAttribute('fill', L.mixHex(C.chrome, C.blue, lit(i))))
      },
    }
  }
})()
