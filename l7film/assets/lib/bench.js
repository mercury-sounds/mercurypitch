/* Find Your Pitch, Lesson 7 kit: chapter 2's key and workbench (HANDOFFS § The chart at P1: "The key", "The
   workbench"; STORYBOARD 6b to 6k; § Codes: the three strokes). window.L, after chart.js. Frame-fixed (hud) px.

     L.KEY                the three entries in the shelf, each a sample 120 px long and its name (Outfit 600 48,
                          baseline 757): "oo" a 10 px amber line x 240 to 360 at y 740, its name at x 388; the lip trill
                          dashes 20 px wide on the path's own dash (fifteen of 5.2 px and fourteen gaps of 3 px: 8.2 px a
                          dash and its gap, LEAD-ANSWERS 116) x 500 to 620, name x 648; "ng" two 6 px lines
                          whose outer edges are 24 px apart about y 740, x 840 to 960, name x 988. No tick.
                          SUMMARY 'one line · three sounds' Outfit 600 36, ink, x 240, baseline 692
     const key = L.key(hud)
     key.draw({ a = 1, entries: (i) => ({ a, scale }), summary: { a } })   a counted pulse of an entry scales its
                          sample and its name 1.08 about the entry's middle
     L.sample(parent, kind, { x0, x1, y, scale = 1 })   one stroke's sample ('oo', 'trill', 'ng'): the key's, and the
                          guide's "ng" tag (x 906 to 966 about y 198)

     L.BENCH              SMALL (the panel x 1240 to 1700, y 524 to 700), GROWN (x 700 to 1700, y 220 to 700: grown
                          about its fixed lower-right corner, CORNER), GROW (0.8 s, power2.inOut; the ease back 0.66 s),
                          the drawings' places in the small panel: LIPS_S, SIDE_S, and LIPS_R (`b14`'s lips, which come
                          back at its right as it grows); PIVOT, the point the drawings scale about (below); grown, the
                          same at twice their size about PIVOT (L.BENCH.big): SIDE_L (`b13`), SIDE_B and LIPS_B (`b14`);
                          and every text
     The grow (LEAD-ANSWERS 109, 131): one group holds the drawings at their small places and scales with the panel,
     1 + grow, so a grown drawing is the small one at twice its size. It scales about PIVOT (1732, 764), computed from
     the boxes so that `b14`'s pair, the side view and the lips at its right, is centred in the grown panel: the side
     view x 792 to 1192, the lips x 1248 to 1608, y 310 to 610. The panel grows about its own lower-right corner; the
     drawings' boxes stay inside it on every frame (each edge's margin is linear in the scale, 13 to 22 px small and
     90 to 92 px grown). Its strokes go from 3 to 4.5 px with it. The type is not in that group: it stands at its
     grown place and comes and goes on its own, once the panel has landed.
     `b13` (LEAD-ANSWERS 130): the lips leave with "brrr" in the small panel (by 126.75), the panel grows with nothing
     in it, and the side view draws on at its grown size (`sideOn`, 127.50 to 128.90), then its tongue (`tongueOn`).
     The ease back and `b14`'s grow carry the drawings in the group (call 109).
     const wb = L.workbench(hud)
     wb.draw({ a = 1, grow = 0 (0 small, 1 grown: eased by the caller),
               lips = 0, side = 0, lipsR = 0 (the drawings' alphas: the lips at LIPS_S, the side view at SIDE_S, the
               lips at LIPS_R, each scaled with the panel), sideOn = 1 (the side view's outline drawn on, 0..1),
               tongueOn = 1 (its tongue drawn on, 0..1), brrr = 0, b13 = 0 (its type: "as in “sing”", "soft
               palate:" and its gloss), b14 = 0 ("partly closed"), q = 0 (the open question: the "?" in its ring and
               its two lines), text: { asIn, palate, gloss, partly, q1, q2 } (alphas over those, 1 by default),
               T = 0 (film time, for the flutter), flutter = 0..1, tongue = 0..1 (up, for "ng"), nose = 0..1 (the
               arrow through the nose, drawn on), close = 0..1 (the lips' two closing arrows, drawn on),
               palate = 0..1 (the soft palate lit), qScale = 1 (the "?" and its ring pulsing 1.08 about their
               centre), qLit = 0..1 (the second line lit from ink-2) })
     L.lips(svg) -> { g, draw({ box: [x0, y0, x1, y1], a, T, flutter, close, zoom = 1 }) }   the lips from the front, nearly closed
     L.sideView(svg) -> { g, draw({ box, a, tongue, nose, palate, zoom = 1, on = 1, tongueOn = 1 }) }   the head from the side, in section;
                          `on` draws its outline on (every stroke from its start), `tongueOn` the tongue (its outline,
                          its fill coming up with it)
                          Both fit their box at one scale (180 x 150 and 200 x 150 units); `zoom` is a scale the
                          drawing is shown at beyond its box (the workbench's grow), for its strokes: 3 px at its
                          box's own size, 4.5 px at twice it, on screen.
     wb.el                for a probe: panel, content (the scaled group), lipsBox, sideBox (the boxes the showing
                          drawings fill, on screen), ring, texts
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp

  /* ---------------------------------------------------------------- the three strokes as samples */
  L.sample = (parent, kind, { x0, x1, y, color = C.amber } = {}) => {
    const g = L.svg('g', { class: 'sample sample-' + kind }, parent)
    const els = []
    if (kind === 'oo') els.push(L.svg('line', { x1: x0, x2: x1, y1: y, y2: y, stroke: color, 'stroke-width': 10 }, g))
    else if (kind === 'trill') {
      let d = ''
      // the path's own dash (LEAD-ANSWERS 116; HANDOFFS § The chart at P1: a 5.2 px dash and a 3 px gap, 8.2 px a
      // period): as many whole dashes as the sample's length holds, ending on a dash, the gaps evened out to fill it
      // (120 px: fifteen dashes and fourteen gaps of exactly 3 px)
      const n = Math.max(1, Math.round((x1 - x0 + 3) / 8.2)), dash = 5.2, gap = n > 1 ? (x1 - x0 - n * dash) / (n - 1) : 0
      for (let i = 0; i < n; i++) d += `M${f2(x0 + i * (dash + gap))} ${y}L${f2(x0 + i * (dash + gap) + dash)} ${y}`
      els.push(L.svg('path', { d, fill: 'none', stroke: color, 'stroke-width': 20 }, g))
    } else for (const s of [-1, 1]) els.push(L.svg('line', { x1: x0, x2: x1, y1: y + 9 * s, y2: y + 9 * s, stroke: color, 'stroke-width': 6 }, g))
    return { g, els, x0, x1, y }
  }

  const KEY = (L.KEY = {
    y: 740, base: 757, size: 48,
    entries: [{ kind: 'oo', x0: 240, x1: 360, text: 'oo', x: 388 }, { kind: 'trill', x0: 500, x1: 620, text: 'lip trill', x: 648 }, { kind: 'ng', x0: 840, x1: 960, text: 'ng', x: 988 }],
    SUMMARY: { text: 'one line · three sounds', x: 240, y: 692, size: 36 },
  })
  L.key = (hud) => {
    const svg = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : L.stageOf(hud)
    const root = L.svg('g', { class: 'key', opacity: 0 }, svg)
    const ents = KEY.entries.map((e) => {
      const g = L.svg('g', { opacity: 0 }, root)
      const sample = L.sample(g, e.kind, { x0: e.x0, x1: e.x1, y: KEY.y })
      const name = L.text(g, e.text, { x: e.x, y: KEY.base, size: KEY.size, opacity: 1 })
      const ent = { g, sample, name, e, mid: (e.x0 + e.x) / 2 }
      L.afterFonts(() => { ent.mid = (e.x0 + e.x + L.measure(e.text, { size: KEY.size }).adv) / 2 })
      return ent
    })
    const summary = L.label(root, KEY.SUMMARY.text, { x: KEY.SUMMARY.x, y: KEY.SUMMARY.y, size: KEY.SUMMARY.size })
    return {
      g: root, ents, summary,
      el: { samples: ents.map((e) => e.sample.els), names: ents.map((e) => e.name), summary: summary.el },
      draw({ a = 1, entries = null, summary: sm = null } = {}) {
        L.show(root, a)
        ents.forEach((en, i) => {
          const s = entries ? entries(i) || {} : {}
          L.show(en.g, s.a ?? 1)
          const k = s.scale ?? 1
          en.g.setAttribute('transform', Math.abs(k - 1) > 1e-4 ? `translate(${f2(en.mid)} ${KEY.y}) scale(${k.toFixed(4)}) translate(${f2(-en.mid)} ${-KEY.y})` : '')
        })
        summary.draw({ a: sm ? sm.a ?? 1 : 0 })
      },
    }
  }

  /* ---------------------------------------------------------------- the two drawings */
  const fit = (box, uw, uh) => { const k = Math.min((box[2] - box[0]) / uw, (box[3] - box[1]) / uh); return { k, dx: (box[0] + box[2]) / 2 - (k * uw) / 2, dy: (box[1] + box[3]) / 2 - (k * uh) / 2 } }
  const strokeFor = (k) => (3 + 1.5 * clamp(k - 1)) / k            // 3 px small, 4.5 px at twice the size, in the drawing's own units
  // a drawing shown at `zoom` beyond its box (the workbench's grow scales its group): its strokes in its own units,
  // so that on screen they are strokeFor's at the size it is seen at
  const strokeAt = (k, zoom = 1) => strokeFor(k * zoom) / zoom

  // The lips from the front, nearly closed (180 x 150 units): the outer contour, and the two inner edges that meet
  // at the corners and part by `gap` in the middle. A trill is the gap shimmering: TRILL_HZ times a second of drawn
  // time, by 5 units, with two short chrome ticks at each side that flicker with it, at the same rate (never the
  // voice's own rate). Lesson 7 (LEAD-ANSWERS 150 and 151, item 11): 7.5 a second, 27 before; the film's rule is that
  // every drawn flicker samples cleanly at 30 and 60 fps (4 and 8 frames a cycle) and runs at most 9 a second
  const TRILL_HZ = 7.5
  L.lips = (svg) => {
    const g = L.svg('g', { class: 'lips', opacity: 0 }, svg)
    const outer = L.svg('path', { d: 'M22 75C45 40 72 38 90 50C108 38 135 40 158 75C135 116 45 116 22 75Z', fill: C.chrome, 'fill-opacity': 0.1, stroke: C.chrome, 'stroke-linejoin': 'round' }, g)
    const hole = L.svg('path', { fill: C.ground, 'fill-opacity': 0.9, stroke: 'none' }, g)
    const inner = [0, 1].map(() => L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-linecap': 'round' }, g))
    const ticks = [[66, -1], [114, 1]].map(([x]) => L.svg('path', { d: `M${x} 61L${x} 56M${x} 89L${x} 94`, fill: 'none', stroke: C.chrome, 'stroke-linecap': 'round' }, g))
    const arrows = [[90, 14, 90, 36], [90, 136, 90, 114]].map(([x1, y1, x2, y2]) => L.arrow(g, { x1, y1, x2, y2, color: C.ink, width: 3, head: 9 }))
    return {
      g, outer,
      draw({ box, a = 1, T = 0, flutter = 0, close = 0, zoom = 1 } = {}) {
        L.show(g, a)                                   // drawn whole even while hidden: the DOM is the same by any seek order
        const f = fit(box, 180, 150), sw = strokeAt(f.k, zoom)
        g.setAttribute('transform', `translate(${f2(f.dx)} ${f2(f.dy)}) scale(${f.k.toFixed(5)})`)
        const fl = clamp(flutter)
        const gap = 9 + 5 * fl * Math.sin(2 * Math.PI * TRILL_HZ * T)
        const up = `M30 75Q90 ${f2(75 - gap)} 150 75`, dn = `M30 75Q90 ${f2(75 + gap)} 150 75`
        inner[0].setAttribute('d', up); inner[1].setAttribute('d', dn)
        hole.setAttribute('d', `M30 75Q90 ${f2(75 - gap)} 150 75Q90 ${f2(75 + gap)} 30 75Z`)
        for (const el of [outer, ...inner]) el.setAttribute('stroke-width', sw.toFixed(3))
        ticks.forEach((el, i) => { el.setAttribute('stroke-width', (sw * 0.7).toFixed(3)); L.show(el, fl * (0.35 + 0.65 * (0.5 + 0.5 * Math.sin(2 * Math.PI * TRILL_HZ * T + i)))) })
        arrows.forEach((ar) => { ar.shaft.setAttribute('stroke-width', sw.toFixed(3)); ar.tip.setAttribute('stroke-width', sw.toFixed(3)); ar.draw(close, close > 0 ? 1 : 0) })
      },
    }
  }

  // The head from the side, in section (200 x 150 units), facing left: the face's profile, the roof of the mouth
  // (the hard palate, then the soft palate as its own stroke), the tongue (down; or its back up against the soft
  // palate, for "ng"), the passage behind the nose, and the arrow of the sound's way out through the nose
  L.sideView = (svg) => {
    const g = L.svg('g', { class: 'side-view', opacity: 0 }, svg)
    const st = { fill: 'none', stroke: C.chrome, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }
    const st1 = { ...st, pathLength: 1 }                 // each outline stroke drawn on by its dash (`on`)
    const skull = L.svg('path', { ...st1, d: 'M80 8C122 -2 172 26 174 70C175 98 160 120 152 146', 'stroke-opacity': 0.6 }, g)
    const face = L.svg('path', { ...st1, d: 'M80 8C64 12 54 28 56 46L40 64C38 68 42 71 50 72L50 79C46 81 45 84 49 86L50 90C46 92 46 96 51 98C50 110 56 122 72 126L92 128L100 146' }, g)
    const nasal = L.svg('path', { ...st1, d: 'M52 68C72 60 104 58 126 62C136 64 142 72 142 84', 'stroke-opacity': 0.6 }, g)
    const throat = L.svg('path', { ...st1, d: 'M142 84L142 146M118 120L122 146', 'stroke-opacity': 0.6 }, g)
    const hard = L.svg('path', { ...st1, d: 'M56 80C72 72 96 70 116 74' }, g)
    const tongue = L.svg('path', { fill: C.chrome, 'fill-opacity': 0.22, stroke: C.chrome, 'stroke-linejoin': 'round', pathLength: 1 }, g)
    const soft = L.svg('path', { ...st1, d: 'M116 74C124 76 130 84 130 96' }, g)
    const dashOn = (el, u) => { if (u >= 0.9999) el.removeAttribute('stroke-dasharray'); else el.setAttribute('stroke-dasharray', `${Math.max(0, u).toFixed(4)} 1`) }
    const arrow = L.svg('path', { fill: 'none', stroke: C.ink, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', pathLength: 1, d: 'M134 140L134 100C134 76 126 66 110 64C90 61 70 62 46 67' }, g)
    const tip = L.svg('path', { fill: 'none', stroke: C.ink, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', d: 'M55 59L46 67L56 73' }, g)
    // the tongue's upper edge, down and up: [start, c1, c2, mid, c3, c4, end]
    const DOWN = [[58, 100], [72, 90], [90, 88], [104, 92], [116, 96], [122, 104], [122, 118]]
    const UP = [[58, 102], [74, 98], [92, 90], [108, 80], [122, 72], [132, 88], [124, 118]]
    return {
      g, soft,
      draw({ box, a = 1, tongue: tu = 0, nose = 0, palate = 0, zoom = 1, on = 1, tongueOn = 1 } = {}) {
        L.show(g, a)                                   // drawn whole even while hidden: the DOM is the same by any seek order
        const f = fit(box, 200, 150), sw = strokeAt(f.k, zoom)
        for (const el of [skull, face, nasal, throat, hard, soft]) dashOn(el, clamp(on))
        dashOn(tongue, clamp(tongueOn)); tongue.setAttribute('fill-opacity', (0.22 * clamp(tongueOn)).toFixed(4))
        g.setAttribute('transform', `translate(${f2(f.dx)} ${f2(f.dy)}) scale(${f.k.toFixed(5)})`)
        const u = clamp(tu), p = DOWN.map((q, i) => [lerp(q[0], UP[i][0], u), lerp(q[1], UP[i][1], u)])
        const P = (q) => f2(q[0]) + ' ' + f2(q[1])
        tongue.setAttribute('d', `M${P(p[0])}C${P(p[1])} ${P(p[2])} ${P(p[3])}C${P(p[4])} ${P(p[5])} ${P(p[6])}L62 120Z`)
        for (const el of [skull, face, nasal, throat, hard, tongue, soft]) el.setAttribute('stroke-width', sw.toFixed(3))
        soft.setAttribute('stroke', L.mixHex(C.chrome, C.ink, clamp(palate))); soft.setAttribute('stroke-width', (sw * (1 + 0.5 * clamp(palate))).toFixed(3))
        const nu = clamp(nose)
        L.show(arrow, nu > 0 ? 1 : 0); L.show(tip, nu >= 0.98 ? 1 : 0)
        arrow.setAttribute('stroke-width', sw.toFixed(3)); tip.setAttribute('stroke-width', sw.toFixed(3))
        arrow.setAttribute('stroke-dasharray', `${nu.toFixed(4)} 1`)
      },
    }
  }

  /* ---------------------------------------------------------------- the workbench */
  const LIPS_S = [1262, 537, 1442, 687], SIDE_S = [1262, 537, 1462, 687], LIPS_R = [1490, 537, 1670, 687]
  const SMALL = [1240, 524, 1700, 700], GROWN = [700, 220, 1700, 700]
  // The point the drawings scale about (LEAD-ANSWERS 131): `b14`'s pair (SIDE_S and LIPS_R together) at twice its
  // size about it is centred in the grown panel, so it is 2 x the pair's centre less the grown panel's centre
  const mid = (b) => [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]
  const PAIR = [Math.min(SIDE_S[0], LIPS_R[0]), Math.min(SIDE_S[1], LIPS_R[1]), Math.max(SIDE_S[2], LIPS_R[2]), Math.max(SIDE_S[3], LIPS_R[3])]
  const PIVOT = [2 * mid(PAIR)[0] - mid(GROWN)[0], 2 * mid(PAIR)[1] - mid(GROWN)[1]]
  // A box in the small panel at s times its size about PIVOT (twice by default): where it is once grown
  const big = (b, s = 2, c = PIVOT) => [c[0] - s * (c[0] - b[0]), c[1] - s * (c[1] - b[1]), c[0] - s * (c[0] - b[2]), c[1] - s * (c[1] - b[3])]
  const SIDE_L = big(SIDE_S)
  const B = (L.BENCH = {
    SMALL, GROWN, CORNER: [1700, 700], PIVOT, GROW: { dur: 0.8, back: 0.66, ease: 'power2.inOut' },
    big,
    LIPS_S, SIDE_S, LIPS_R,
    // grown: the small places at twice their size about PIVOT (LEAD-ANSWERS 109, 131). `b13`: the side view alone
    // (it draws on at this size, LEAD-ANSWERS 130); `b14`: the side view in the same place and the lips at its right
    SIDE_L, SIDE_B: SIDE_L, LIPS_B: big(LIPS_R),
    brrr: { text: 'brrr', x: 1480, y: 624, size: 36 },
    // `b13`'s type 12 px right of the side view's grown box (LEAD-ANSWERS 131: x 1192 + 12)
    asIn: { text: 'as in “sing”', x: SIDE_L[2] + 12, y: 350, size: 44 },
    palate: { text: 'soft palate:', x: SIDE_L[2] + 12, y: 470, size: 44 },
    gloss: { lines: ['the back of the roof', 'of your mouth'], x: SIDE_L[2] + 12, y: 524, pitch: 44, size: 36 },
    // under the two drawings, centred on the grown panel (LEAD-ANSWERS 131, as the board first had it)
    partly: { text: 'partly closed', x: 1200, y: 660, size: 44 },
    Q: { ring: { x: 880, y: 460, r: 90, w: 3 }, mark: { text: '?', size: 130 }, q1: { text: 'do they help singers?', x: 1010, y: 450, size: 64 }, q2: { text: 'studies that test singers: still few', x: 1010, y: 530, size: 36 } },
  })
  L.workbench = (hud) => {
    const svg = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : L.stageOf(hud)
    const root = L.svg('g', { class: 'workbench', opacity: 0, 'data-own': 'workbench', 'data-plate': '' }, svg)      // a panel is its own plate
    const SW = 2
    // data-outline: tools/clearance.mjs holds the panel's type and drawings inside it on every frame
    const panel = L.svg('rect', { fill: C.ground, 'fill-opacity': 0.94, stroke: C.chrome, 'stroke-opacity': 0.4, 'stroke-width': SW, 'data-outline': '' }, root)
    // the drawings, at their small places, in one group that scales with the panel about its lower-right corner
    const gC = L.svg('g', { class: 'workbench-drawings' }, root)
    const lips = L.lips(gC), side = L.sideView(gC), lipsR = L.lips(gC)
    const brrr = L.label(root, B.brrr.text, { x: B.brrr.x, y: B.brrr.y, size: B.brrr.size })
    const asIn = L.label(root, B.asIn.text, { x: B.asIn.x, y: B.asIn.y, size: B.asIn.size })
    const palate = L.label(root, B.palate.text, { x: B.palate.x, y: B.palate.y, size: B.palate.size })
    const gloss = L.para(root, B.gloss.lines, { x: B.gloss.x, y: B.gloss.y, pitch: B.gloss.pitch, size: B.gloss.size, fill: C.ink2 })
    const partly = L.label(root, B.partly.text, { x: B.partly.x, y: B.partly.y, size: B.partly.size, anchor: 'middle' })
    const gQ = L.svg('g', { opacity: 0 }, root)
    const ring = L.svg('circle', { cx: B.Q.ring.x, cy: B.Q.ring.y, r: B.Q.ring.r, fill: 'none', stroke: C.chrome, 'stroke-width': B.Q.ring.w }, gQ)
    const mark = L.text(gQ, '?', { x: B.Q.ring.x, y: B.Q.ring.y + 44, size: B.Q.mark.size, family: 'serif', italic: false, anchor: 'middle', opacity: 1 })
    const q1 = L.label(root, B.Q.q1.text, { x: B.Q.q1.x, y: B.Q.q1.y, size: B.Q.q1.size })
    const q2 = L.label(root, B.Q.q2.text, { x: B.Q.q2.x, y: B.Q.q2.y, size: B.Q.q2.size, fill: C.ink2 })
    // the boxes the showing drawings fill on screen, for a probe (never painted)
    const boxEl = () => L.svg('rect', { fill: 'none', stroke: 'none', 'data-clear-skip': '' }, root)
    const lipsBox = boxEl(), sideBox = boxEl()
    const setBox = (el, b) => { el.setAttribute('x', b[0]); el.setAttribute('y', b[1]); el.setAttribute('width', b[2] - b[0]); el.setAttribute('height', b[3] - b[1]) }
    const [cx, cy] = B.PIVOT
    const at = (b, s) => big(b, s)
    return {
      g: root, panel, content: gC,
      el: { panel, content: gC, lipsBox, sideBox, ring, brrr: brrr.el, asIn: asIn.el, palate: palate.el, gloss: gloss.els, partly: partly.el, q1: q1.el, q2: q2.el },
      draw({ a = 1, grow = 0, lips: aL = 0, side: aS = 0, lipsR: aR = 0, sideOn = 1, tongueOn = 1, brrr: aB = 0, b13 = 0, b14 = 0, q = 0, text = {},
        T = 0, flutter = 0, tongue = 0, nose = 0, close = 0, palate: pl = 0, qScale = 1, qLit = 0 } = {}) {
        L.show(root, a)
        if (a <= 0.0005) return
        const u = clamp(grow), r = B.SMALL.map((v, i) => lerp(v, B.GROWN[i], u)), s = 1 + u
        L.outlineRect(panel, r[0], r[1], r[2] - r[0], r[3] - r[1], SW, 16)
        gC.setAttribute('transform', u > 1e-6 ? `translate(${cx} ${cy}) scale(${s.toFixed(5)}) translate(${-cx} ${-cy})` : '')
        lips.draw({ box: B.LIPS_S, a: clamp(aL), T, flutter, close, zoom: s })
        side.draw({ box: B.SIDE_S, a: clamp(aS), tongue, nose, palate: pl, zoom: s, on: sideOn, tongueOn })
        lipsR.draw({ box: B.LIPS_R, a: clamp(aR), T, flutter, close, zoom: s })
        brrr.draw({ a: clamp(aB) })
        asIn.draw({ a: clamp(b13) * (text.asIn ?? 1) })
        palate.draw({ a: clamp(b13) * (text.palate ?? 1) })
        gloss.draw({ a: clamp(b13) * (text.gloss ?? 1) })
        partly.draw({ a: clamp(b14) * (text.partly ?? 1) })
        L.show(gQ, clamp(q))
        gQ.setAttribute('transform', Math.abs(qScale - 1) > 1e-4 ? `translate(${B.Q.ring.x} ${B.Q.ring.y}) scale(${qScale.toFixed(4)}) translate(${-B.Q.ring.x} ${-B.Q.ring.y})` : '')
        q1.draw({ a: clamp(q) * (text.q1 ?? 1) })
        q2.draw({ a: clamp(q) * (text.q2 ?? 1) }); q2.el.setAttribute('fill', L.mixHex(C.ink2, C.ink, clamp(qLit)))
        // the probe's boxes: the lips showing most and the side view, where they are on screen
        const lb = aR > aL ? B.LIPS_R : B.LIPS_S
        setBox(lipsBox, at(lb, s)); setBox(sideBox, at(B.SIDE_S, s))
        L.show(lipsBox, Math.max(clamp(aL), clamp(aR))); L.show(sideBox, clamp(aS))
      },
    }
  }
})()
