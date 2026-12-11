/* Find Your Pitch, Lesson 6 kit: Lesson 4's staircase on this chart's rows, with its home mark (HANDOFFS § The
   recall; STORYBOARD 4a to 4d, 5a, 5b). window.L, after tune.js. World px at F0 (the chart at P0). Lesson 4's
   drawing is redrawn here (main holds no Lesson 4 kit: LEAD-ANSWERS 35).

     L.STAIRS           H [0, 2, 4, 5, 7, 9, 11, 12] (stair n rises h rows above D4, row 2), NAMES (do re mi fa so la
                        ti do), tread(n) = 535 - 30 h (the top of row 2 + h at P0), x(n) = 500 + 120 n (n 0 to 7,
                        each 112 wide), FOOT 611; FILL '#1b232d', RIM 2 px chrome 40 % (stroked outside the block:
                        DECISIONS 131), TREAD 3 px chrome 70 %, LIT a 40 % chrome mix; NAME Outfit 600 48 ink,
                        centred, baseline 598; LETTER Outfit 600 48 ink, centred over its stair, baseline tread - 16
                        ('E' over stair 2 at 459, '?' then 'F♯' over stair 3 at 399: 12 px and more from the rims'
                        outer edge, LEAD-ANSWERS 79); D (right-aligned x 448,
                        baseline 521, beside the house); HOUSE (Lesson 4's home mark, 56 x 52, a 3 px chrome outline
                        at 55 %, lit an ink fill; centred x 500, y 469 to 521, its base 14 px over stair 1's tread);
                        RISE { gap: 0.08, dur: 0.4 } (stair after stair, power2.out); QUESTION ("In D major, which
                        note is mi?" Outfit 600 44, centred x 920, baseline 690), ANSWER ("mi = F♯" serif italic 64,
                        centred, baseline 690), MOVE ("the names move with home" serif italic 48, baseline 752),
                        WORDS ('FOUR WORDS YOU’LL MEET' mono 500 30, centred x 920, baseline 676; the chips Outfit
                        600 44 in outlines 66 high, a row centred on x 920 at y 726, 24 px apart)
     const st = L.stairs(svg)
     st.draw({ a = 1, dim = 0 (0..1: the drawing to 25 %, its names and letters hidden), rise: (n) => 0..1 (the
               block grows up from its foot; 1 standing), lit: (n) => 0..1, names: (n) => alpha, letters: { E, Q,
               Fs } alphas (the '?' and 'F♯' over stair 3; the switch is the scene's L.swap), letterScale: { D },
               D: alpha, house: { a, lit } })
                        L.STAIRS.riseAt(t, t0) -> (n) => the stair's rise from t0 (0.08 s apart, 0.4 s each)
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  const H = [0, 2, 4, 5, 7, 9, 11, 12]
  const S = (L.STAIRS = {
    H, NAMES: ['do', 're', 'mi', 'fa', 'so', 'la', 'ti', 'do'],
    tread: (n) => 535 - 30 * H[n], x: (n) => 500 + 120 * n, W: 112, FOOT: 611,
    FILL: '#1b232d', RIM: { w: 2, a: 0.4 }, TREAD: { w: 3, a: 0.7 }, LIT: 0.4,
    NAME: { y: 598, size: 48 },
    LETTER: { size: 48, above: 16 },
    D: { text: 'D', x: 448, y: 521, size: 48 },
    HOUSE: { x: 500, y0: 469, y1: 521, w: 56, stroke: 3, a: 0.55 },
    RISE: { gap: 0.08, dur: 0.4 },
    QUESTION: { text: 'In D major, which note is mi?', x: 920, y: 690, size: 44 },
    ANSWER: { text: 'mi = F♯', x: 920, y: 690, size: 64 },
    MOVE: { text: 'the names move with home', x: 920, y: 752, size: 48 },
    WORDS: { kicker: { text: 'FOUR WORDS YOU’LL MEET', x: 920, y: 676 }, chips: ['interval', 'step', 'leap', 'transpose'], centre: 920, y: 726, gap: 24, size: 44, h: 66 },
  })
  S.riseAt = (t, t0) => (n) => L.prog(t, t0 + S.RISE.gap * n, S.RISE.dur, 'power2.out')

  L.stairs = (svg) => {
    const root = L.svg('g', { class: 'stairs', opacity: 0 }, svg)
    const gBlocks = L.svg('g', {}, root)
    const gType = L.svg('g', {}, root)
    const stairs = H.map((h, n) => {
      const x = S.x(n), y = S.tread(n)
      const g = L.svg('g', {}, gBlocks)
      const block = L.svg('rect', { x: x - S.W / 2, width: S.W, fill: S.FILL }, g)
      const lit = L.svg('rect', { x: x - S.W / 2, width: S.W, fill: C.chrome, 'fill-opacity': S.LIT, opacity: 0 }, g)
      const rim = L.svg('rect', { fill: 'none', stroke: C.chrome, 'stroke-opacity': S.RIM.a, 'stroke-width': S.RIM.w }, g)
      const tread = L.svg('line', { x1: x - S.W / 2, x2: x + S.W / 2, stroke: C.chrome, 'stroke-opacity': S.TREAD.a, 'stroke-width': S.TREAD.w }, g)
      const name = L.text(gType, S.NAMES[n], { x, y: S.NAME.y, size: S.NAME.size, anchor: 'middle', opacity: 0 })
      return { g, block, lit, rim, tread, name, x, y }
    })
    const letter = (txt, n) => L.label(gType, txt, { x: S.x(n), y: S.tread(n) - S.LETTER.above, size: S.LETTER.size, anchor: 'middle' })
    const E = letter('E', 1), Q = letter('?', 2), Fs = letter('F♯', 2)
    const D = L.label(gType, 'D', { x: S.D.x, y: S.D.y, size: S.D.size, anchor: 'end' })
    const hx = S.HOUSE.x, hw = S.HOUSE.w / 2, y0 = S.HOUSE.y0, y1 = S.HOUSE.y1
    const housePath = `M${hx - hw} ${y1} L${hx - hw} ${y1 - 31} L${hx} ${y0} L${hx + hw} ${y1 - 31} L${hx + hw} ${y1} Z`
    const house = L.svg('path', { d: housePath, fill: C.ink, 'fill-opacity': 0, stroke: C.chrome, 'stroke-opacity': S.HOUSE.a, 'stroke-width': S.HOUSE.stroke, 'stroke-linejoin': 'round', opacity: 0 }, gType)
    return {
      g: root, stairs, E, Q, Fs, D, house,
      draw({ a = 1, dim = 0, rise = () => 1, lit = () => 0, names = null, letters = {}, letterScale = {}, D: dA = 0, house: hs = { a: 0 } } = {}) {
        root.setAttribute('opacity', clamp(a).toFixed(3))
        const dk = 1 - 0.75 * clamp(dim)
        gBlocks.setAttribute('opacity', dk.toFixed(3))
        const typeA = 1 - clamp(dim / 0.2)
        stairs.forEach((st, n) => {
          const u = clamp(rise(n))
          const top = L.lerp(S.FOOT, st.y, u)
          const h = Math.max(0, S.FOOT - top)
          st.g.setAttribute('opacity', u > 0 ? '1' : '0')
          for (const el of [st.block, st.lit]) { el.setAttribute('y', f2(top)); el.setAttribute('height', f2(h)) }
          // the rim outside the block (DECISIONS 131): the block's box is the ink's inner edge
          const sw = S.RIM.w
          st.rim.setAttribute('x', f2(st.x - S.W / 2 - sw / 2)); st.rim.setAttribute('width', f2(S.W + sw))
          st.rim.setAttribute('y', f2(top - sw / 2)); st.rim.setAttribute('height', f2(h + sw))
          st.tread.setAttribute('y1', f2(top)); st.tread.setAttribute('y2', f2(top))
          st.lit.setAttribute('opacity', clamp(lit(n)).toFixed(3))
          // a name shows once its stair stands round it
          const na = (names ? names(n) : 1) * L.smooth(0.85, 1, u) * typeA
          st.name.setAttribute('opacity', clamp(na).toFixed(3))
        })
        E.draw({ a: (letters.E ?? 0) * typeA })
        Q.draw({ a: (letters.Q ?? 0) * typeA, dy: letters.Qdy ?? 0 })
        Fs.draw({ a: (letters.Fs ?? 0) * typeA, dy: letters.Fsdy ?? 0 })
        D.draw({ a: dA * typeA, scale: letterScale.D ?? 1 })
        house.setAttribute('opacity', (clamp(hs.a ?? 0) * typeA).toFixed(3))
        house.setAttribute('fill-opacity', clamp(hs.lit ?? 0).toFixed(3))
      },
    }
  }
})()
