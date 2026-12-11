/* Find Your Pitch, Lesson 6 kit: the guide, the thing the viewer sings with (HANDOFFS § The guide and the turn;
   STORYBOARD 10b to 11j; § Codes, the guide). window.L, after tune.js. World px at F0 (the push to F-turn,
   1.2x, enlarges it: its type is rastered at 1.2x in an L.typeLayer).

     L.GUIDE            ROWS thirteen rows of 24, row j (0 to 12) centred y = 500 - 24 j, x 1000 to 1640 (y 200 to
                        512); COL 80 (a crotchet: the line is 640 px for its 4.8 s, 133.3 px a second, 160 on screen
                        at F-turn); PATH (seven bars, each 16 high on its row, from x = 1004 + 80 b, 72 px long, the
                        last, a minim, 152; joined by 2 px risers; at rows j0 + 0 0 7 7 9 9 7, j0 0 from D and 3 from
                        F); AMBER (the hosts' path: #f59e0b, fill 30 %, edges 2 px at 70 %, a bar filling to 100 %
                        while its note sounds); PLAIN (the viewer's turn: the path a dashed chrome outline, 2 px, dash
                        7 6, no amber; the rows plain chrome); NAMES do re mi fa so la, Outfit 600 48 (58 at F-turn),
                        at rows j0 + 0 2 4 5 7 9, baseline = the row's centre + 16.9, in two columns: do, mi, so
                        right-aligned x 986; re, fa, la right-aligned x 920 (they ride the path when it slides);
                        SWEEP (a 3 px chrome line the rows' height, x = 1000 + 133.3 t, parked at x 1000 from the
                        count-in), COUNTER ("1" to "7", Outfit 600 40, tabular, ink, bare, centred on the sweep,
                        baseline 186; its centre stops at x 1620; it switches on each note's onset, 0.6 s apart),
                        LINES under the guide (Merc's: a blue dot r 6 at (1008, 542), 'do = D3 · Merc' 48 px ink from
                        x 1030, baseline 559; Tavi's: an orange dot at (1008, 590), 'do = D4 · Tavi', baseline 607;
                        'an octave up' and '+3 semitones' 30 px ink-2 at x XS, 16 px after the measured end of 'do =
                        D3 · Merc', on Tavi's and Merc's baselines; 'Nothing listens' 30 px ink x 1000, baseline 645;
                        'one tune · two starting notes' 30 px ink, x 1000, baseline 647, where 'Nothing listens' stood,
                        2 px lower so it clears 'an octave up' over it by 12 px, LEAD-ANSWERS 79, from 437.98),
                        CHIP ('transpose', lit, world x 1180 to 1344, centred y 440, 54 high, Outfit 600 30), ONSET
                        0.6 (the turn's notes)
     L.GUIDE.counterAt(t, t0) -> '1' to '7': the note the sweep is on, t0 the line's start (the count-in's do is
                        "1", then each onset 0.6 s apart)
     const gd = L.guide(world, { typeLayer = null })   build it once; give an L.typeLayer({ max: 1.2 }) so its
                        names and lines are rastered at the size the push takes them to
     gd.draw({ a = 1, rect = null ({ x0, x1, y0, y1 }: the rows' place, for the glide from the chart's P5c rows,
               x 380 to 1660, y 110 to 500, and the left third's wipe; null: the guide's own), rowsA = 1, keys = 0
               (0..1 the chart's black-key shading, carried in by the glide; the guide itself is plain), path: {
               a, j0 = 0, dy = 0 (rows, + up: the slide's L.TUNE.lift(...).dy, its rise and bob included), glow = 0 (the
               slide's L.TUNE.lift(...).glow: the path 15 % brighter while it is off its rows), draw = 1 (0..1 left to right),
               amber = 1 (1 the hosts' amber path, 0 the viewer's dashed chrome outline), fill: (b) => 0..1 (a
               bar's fill while its note sounds), bright = 0 (the whole path brightening once) }, ghost: { a, j0 }
               (the first version's path left as a chrome ghost), names: { a, j0, dy, lit: (i) => 0..1, a_i:
               (i) => alpha }, sweep: { a, x } (null hides it), counter: { a, text, x }, lines: { a, merc: 'D3',
               tavi: 'D4', mercA, taviA, octaveA, plusA, swap: { u, from: ['D3', 'D4'] } (the switch to F3 and
               F4, L.swap), nothing: { a }, one: { a } }, chip: { a, lit, scale } })
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  const G = (L.GUIDE = {
    ROWS: { x0: 1000, x1: 1640, n: 13, y: (j) => 500 - 24 * j, h: 24 },
    COL: 80, SPEED: 133.333, ONSET: 0.6,
    PATH: { x: (b) => 1004 + 80 * b, len: (b) => (b === 6 ? 152 : 72), h: 16, rows: [0, 0, 7, 7, 9, 9, 7] },
    AMBER: { color: C.amber, fill: 0.3, edge: 0.7, edgeW: 2 },
    PLAIN: { stroke: 2, dash: '7 6' },
    NAMES: { text: ['do', 're', 'mi', 'fa', 'so', 'la'], rows: [0, 2, 4, 5, 7, 9], x: [986, 920, 986, 920, 986, 920], size: 48 },
    SWEEP: { x0: 1000, w: 3 },
    COUNTER: { y: 186, size: 40, stop: 1620 },
    LINES: {
      merc: { dot: [1008, 542], x: 1030, y: 559, size: 48 },
      tavi: { dot: [1008, 590], x: 1030, y: 607, size: 48 },
      small: 30, nothing: { text: 'Nothing listens', x: 1000, y: 645 }, one: { text: 'one tune · two starting notes', x: 1000, y: 647 },
    },
    CHIP: { text: 'transpose', x: 1180, y: 440, size: 30, h: 54 },
  })
  G.counterAt = (t, t0) => String(Math.min(7, Math.max(1, Math.floor((t - t0) / G.ONSET + 1e-6) + 1)))

  L.guide = (world, { typeLayer = null } = {}) => {
    const svg = world.tagName && world.tagName.toLowerCase() === 'svg' ? world : L.stageOf(world)
    const root = L.svg('g', { class: 'guide', opacity: 0 }, svg)
    const tg = typeLayer ? L.svg('g', { class: 'guide-type', opacity: 0 }, typeLayer.g) : L.svg('g', { class: 'guide-type' }, root)
    const R = G.ROWS
    const gRows = L.svg('g', {}, root)
    const rows = []
    for (let j = 0; j < R.n; j++) {
      const fill = L.svg('rect', { fill: C.ink, 'fill-opacity': 0.025 }, gRows)
      const line = L.svg('rect', { height: 1, fill: C.ink, 'fill-opacity': 0.06 }, gRows)
      rows.push({ fill, line })
    }
    const mkPath = (cls) => {
      const g = L.svg('g', { class: cls, opacity: 0 }, root)
      // the lift's light (LEAD-ANSWERS 69): the path brightened 15 % at full glow while it slides, as the chart's line
      const fid = L.uid('guide-light')
      const lf = L.svg('filter', { id: fid, 'color-interpolation-filters': 'sRGB', filterUnits: 'userSpaceOnUse', x: -2000, y: -2000, width: 6000, height: 6000 }, L.svg('defs', {}, root))
      const lt = L.svg('feComponentTransfer', {}, lf)
      const gains = ['feFuncR', 'feFuncG', 'feFuncB'].map((f) => L.svg(f, { type: 'linear', slope: 1 }, lt))
      const bars = G.PATH.rows.map((_, b) => ({
        fill: L.svg('rect', { x: G.PATH.x(b), width: G.PATH.len(b), height: G.PATH.h, fill: C.amber, 'fill-opacity': G.AMBER.fill }, g),
        lit: L.svg('rect', { x: G.PATH.x(b), width: G.PATH.len(b), height: G.PATH.h, fill: C.amber, opacity: 0 }, g),
      }))
      const edge = L.svg('path', { fill: 'none', stroke: C.amber, 'stroke-opacity': G.AMBER.edge, 'stroke-width': G.AMBER.edgeW, 'stroke-linejoin': 'round' }, g)
      const dashed = L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': G.PLAIN.stroke, 'stroke-dasharray': G.PLAIN.dash, 'stroke-linejoin': 'round', opacity: 0 }, g)
      const bright = L.svg('path', { fill: 'none', stroke: C.ink, 'stroke-width': 2, 'stroke-linejoin': 'round', opacity: 0 }, g)
      const ghost = L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-opacity': 0.35, 'stroke-width': 2, 'stroke-linejoin': 'round', opacity: 0 }, g)
      return { g, bars, edge, dashed, bright, ghost, fid, gains, glow: -1 }
    }
    // the outline of the path: each bar's box and the risers between them, one path
    const outline = (j0, dyPx, n = 7) => {
      let d = ''
      for (let b = 0; b < n; b++) {
        const y = R.y(j0 + G.PATH.rows[b]) - dyPx, x = G.PATH.x(b), w = G.PATH.len(b), h = G.PATH.h
        d += `M${f2(x)} ${f2(y - h / 2)} h${f2(w)} v${f2(h)} h${f2(-w)} Z `
        if (b < 6) {
          const y2 = R.y(j0 + G.PATH.rows[b + 1]) - dyPx, xr = x + w + 4
          if (Math.abs(y2 - y) > 0.5) d += `M${f2(xr)} ${f2(y)} L${f2(xr)} ${f2(y2)} `
          else d += `M${f2(x + w)} ${f2(y)} L${f2(xr + 4)} ${f2(y)} `
        }
      }
      return d
    }
    const path = mkPath('guide-path'), ghostPath = mkPath('guide-ghost')
    // names (in the type layer)
    // the names and the lines under the guide stand 12.5 to 14.9 px apart ink to ink (the board's), their em boxes
    // meeting: marked as layered for HyperFrames' layout check
    const names = G.NAMES.text.map((txt, i) => L.text(tg, txt, { x: G.NAMES.x[i], y: 0, size: G.NAMES.size, anchor: 'end', fill: C.ink2, overlap: true }))
    // sweep and counter
    const sweep = L.svg('rect', { y: R.y(12) - R.h / 2, height: R.n * R.h, width: G.SWEEP.w, fill: C.chrome, opacity: 0 }, root)
    const counter = L.text(tg, '1', { x: G.SWEEP.x0, y: G.COUNTER.y, size: G.COUNTER.size, anchor: 'middle', tabular: true })
    // the lines under the guide
    const LN = G.LINES
    const dotM = L.svg('circle', { cx: LN.merc.dot[0], cy: LN.merc.dot[1], r: 6, fill: C.blue, opacity: 0 }, tg)
    const dotT = L.svg('circle', { cx: LN.tavi.dot[0], cy: LN.tavi.dot[1], r: 6, fill: C.orange, opacity: 0 }, tg)
    const mk = (txt, o, size = 48, fill = C.ink) => L.text(tg, txt, { x: o.x, y: o.y, size, fill, overlap: true })
    const mercA = mk('do = D3 · Merc', LN.merc), mercB = mk('do = F3 · Merc', LN.merc)
    const taviA = mk('do = D4 · Tavi', LN.tavi), taviB = mk('do = F4 · Tavi', LN.tavi)
    let XS = 1347
    const octave = L.text(tg, 'an octave up', { x: XS, y: LN.tavi.y, size: LN.small, fill: C.ink2 })
    const plus = L.text(tg, '+3 semitones', { x: XS, y: LN.merc.y, size: LN.small, fill: C.ink2 })
    L.afterFonts(() => {
      XS = LN.merc.x + L.measure('do = D3 · Merc', { size: 48 }).end + 16
      octave.setAttribute('x', f2(XS)); plus.setAttribute('x', f2(XS))
    })
    const nothing = L.text(tg, LN.nothing.text, { x: LN.nothing.x, y: LN.nothing.y, size: LN.small })
    const one = L.text(tg, LN.one.text, { x: LN.one.x, y: LN.one.y, size: LN.small })
    const chip = L.chip(tg, G.CHIP.text, { x: G.CHIP.x, y: G.CHIP.y, size: G.CHIP.size, h: G.CHIP.h })

    const drawPath = (P, st, isGhost) => {
      if (!st || (st.a ?? 1) <= 0.001) { P.g.setAttribute('opacity', '0'); return }
      P.g.setAttribute('opacity', clamp(st.a ?? 1).toFixed(3))
      const j0 = st.j0 ?? 0, dyPx = (st.dy ?? 0) * R.h
      const nDraw = 7 * clamp(st.draw ?? 1)
      const am = isGhost ? 0 : clamp(st.amber ?? 1)
      P.bars.forEach((B, b) => {
        const y = R.y(j0 + G.PATH.rows[b]) - dyPx - G.PATH.h / 2
        const vis = clamp(nDraw - b)
        for (const el of [B.fill, B.lit]) { el.setAttribute('y', f2(y)); el.setAttribute('width', f2(G.PATH.len(b) * vis)) }
        B.fill.setAttribute('opacity', (am * (vis > 0 ? 1 : 0)).toFixed(3))
        B.lit.setAttribute('opacity', (am * clamp(st.fill ? st.fill(b) : 0)).toFixed(3))
      })
      const d = outline(j0, dyPx, Math.ceil(nDraw))
      for (const el of [P.edge, P.dashed, P.bright, P.ghost]) el.setAttribute('d', d)
      P.edge.setAttribute('opacity', (isGhost ? 0 : am).toFixed(3))
      P.dashed.setAttribute('opacity', (isGhost ? 0 : 1 - am).toFixed(3))
      P.bright.setAttribute('opacity', (isGhost ? 0 : clamp(st.bright ?? 0)).toFixed(3))
      P.ghost.setAttribute('opacity', isGhost ? '1' : '0')
      const glow = isGhost ? 0 : clamp(st.glow ?? 0)
      if (Math.abs(glow - P.glow) > 1e-4) {
        P.glow = glow
        P.gains.forEach((f) => f.setAttribute('slope', (1 + L.TUNE.LIFT.bright * glow).toFixed(4)))
        if (glow > 0.0005) P.g.setAttribute('filter', `url(#${P.fid})`)
        else P.g.removeAttribute('filter')
      }
    }

    const gd = {
      g: root, type: tg, rows, path, ghostPath, names, sweep, counter, chip, nothing, one,
      lines: { dotM, dotT, mercA, mercB, taviA, taviB, octave, plus },
      xs: () => XS,
      draw({ a = 1, rect = null, rowsA = 1, keys = 0, path: ps = null, ghost = null, names: ns = null, sweep: sw = null, counter: cn = null, lines = null, chip: cp = null } = {}) {
        root.setAttribute('opacity', clamp(a).toFixed(3))
        if (typeLayer) tg.setAttribute('opacity', clamp(a).toFixed(3))
        const rc = rect || { x0: R.x0, x1: R.x1, y0: R.y(12) - R.h / 2, y1: R.y(0) + R.h / 2 }
        const rh = (rc.y1 - rc.y0) / R.n
        rows.forEach((r, j) => {
          const yc = rc.y1 - rh * (j + 0.5)
          r.fill.setAttribute('x', f2(rc.x0)); r.fill.setAttribute('width', f2(Math.max(0, rc.x1 - rc.x0)))
          r.fill.setAttribute('y', f2(yc - rh / 2)); r.fill.setAttribute('height', f2(rh))
          r.line.setAttribute('x', f2(rc.x0)); r.line.setAttribute('width', f2(Math.max(0, rc.x1 - rc.x0)))
          r.line.setAttribute('y', f2(yc + rh / 2 - 0.5))
          // the chart's black-key rows (k = j - 3: the P5c rows A3 to A4) carried in by the glide, fading to plain
          r.fill.setAttribute('fill-opacity', (L.TUNE.black(j - 3) ? 0.025 + 0.035 * clamp(keys) : 0.025).toFixed(4))
        })
        gRows.setAttribute('opacity', clamp(rowsA).toFixed(3))
        drawPath(path, ps, false)
        drawPath(ghostPath, ghost, true)
        // names ride the path
        const nst = ns || { a: 0 }
        names.forEach((el, i) => {
          const j = (nst.j0 ?? 0) + G.NAMES.rows[i]
          const y = R.y(j) - (nst.dy ?? 0) * R.h + (L.METRICS.outfit600.cap * G.NAMES.size) / 2
          el.setAttribute('y', f2(y))
          el.setAttribute('fill', L.mixHex(C.ink2, C.ink, nst.lit ? nst.lit(i) : 0))
          el.setAttribute('opacity', clamp((nst.a ?? 0) * (nst.a_i ? nst.a_i(i) : 1)).toFixed(3))
        })
        if (sw && (sw.a ?? 1) > 0.001) {
          sweep.setAttribute('x', f2((sw.x ?? G.SWEEP.x0) - G.SWEEP.w / 2))
          sweep.setAttribute('opacity', clamp(sw.a ?? 1).toFixed(3))
        } else sweep.setAttribute('opacity', '0')
        if (cn && (cn.a ?? 1) > 0.001) {
          if (counter.textContent !== cn.text) counter.textContent = cn.text
          counter.setAttribute('x', f2(Math.min(G.COUNTER.stop, cn.x ?? G.SWEEP.x0)))
          counter.setAttribute('opacity', clamp(cn.a ?? 1).toFixed(3))
        } else counter.setAttribute('opacity', '0')
        const ls = lines || { a: 0 }
        const la = clamp(ls.a ?? 0)
        const sw2 = ls.swap ? ls.swap.u ?? 0 : 0
        // the label switch (STORYBOARD § Type): the old line slides up 12 px as it fades, the new one comes in from
        // 12 px below (the scene eases u over 0.25 s, as L.swap)
        const u = clamp(sw2)
        const place = (el, aa, dy) => { el.setAttribute('opacity', clamp(aa).toFixed(3)); el.setAttribute('transform', dy ? `translate(0 ${f2(dy)})` : '') }
        place(mercA, la * (ls.mercA ?? 1) * (1 - u), -12 * u); place(mercB, la * (ls.mercA ?? 1) * u, 12 * (1 - u))
        place(taviA, la * (ls.taviA ?? 1) * (1 - u), -12 * u); place(taviB, la * (ls.taviA ?? 1) * u, 12 * (1 - u))
        dotM.setAttribute('opacity', (la * (ls.mercA ?? 1)).toFixed(3)); dotT.setAttribute('opacity', (la * (ls.taviA ?? 1)).toFixed(3))
        octave.setAttribute('opacity', (la * (ls.octaveA ?? 0)).toFixed(3))
        plus.setAttribute('opacity', (la * (ls.plusA ?? 0)).toFixed(3))
        nothing.setAttribute('opacity', clamp(ls.nothing ? ls.nothing.a ?? 0 : 0).toFixed(3))
        one.setAttribute('opacity', clamp(ls.one ? ls.one.a ?? 0 : 0).toFixed(3))
        const c = cp || { a: 0 }
        chip.draw({ alpha: c.a ?? 0, lit: c.lit ?? 1, scale: c.scale ?? 1 })
      },
    }
    return gd
  }
})()
