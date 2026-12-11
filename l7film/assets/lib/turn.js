/* Find Your Pitch, Lesson 7 kit: the turn's frame-fixed blocks, re-made for this film (HANDOFFS § The guide and the
   turn; STORYBOARD 10b to 11n; FACTS § 3 for every care line, word for word). window.L, after guide.js. hud px.
   Lesson 6's blocks (the care block with its conditions and ways, the closed block, the status list, the feel block
   down the left, the reading mark down a paragraph's edge) were that film's and are gone. L.para is in marks.js now.

     L.TURN               KICKER 'NOTHING LISTENS'; TITLE ('warm-up: one gentle siren', serif italic 56, x 900,
                          baseline 130); CARE (the care card: a panel x 236 to 570, y 250 to 676, the leaf at (256,
                          270), the comfort line in three lines, six rings r 18 at y 486 from x 274, 48 px apart, the
                          stop line in three lines); LISTEN (the listener's two lines under it); YOURS ('Your siren');
                          FEEL (the question, four capsules at Outfit 600 48 in one row centred on x 960, 80 high,
                          pad 36, 24 px apart, centred y 400; the line slot, Outfit 500 40, baseline 498, each line
                          centred under what is lit); DOC (the doctor lines, Inter 400 40, four lines each centred on
                          x 960, baselines 600 to 780; the reading line's four runs and the two underlined phrases);
                          NOTICE (the noticing line and its answer, serif italic 52, x 180)
     L.TURN.rings(t, times)   the six rings through the care line (`b31`): times are the six conditions' starts and
                          the line's end (seven). -> { ring: (i) => ({ draw, fill, scale }), echo: [{ t, i }] }: a
                          ring draws round over its own condition (linear) and fills as the next begins, scaling 1.2
                          with one echo ring (to r 28)
     L.TURN.reading(t, runs)  the reading line under the doctor lines: runs are each line's [first word, last word's
                          end] (four). -> { line: (i) => ({ u, a }), under: (k) => 0..1 }: it grows linear in time
                          across each line, fades until the next line's first word, and where a phrase is underlined
                          its stretch stays at full chrome behind it
     const cc = L.careCard(hud)
     cc.draw({ a = 1, panel = 1 (its outline's alpha), comfort: (i) => ({ a, lit }) (its three lines; lit from ink-2),
               rings: (i) => ({ a = 1, draw, fill, scale }), stop: (i) => alpha, t, echo: [{ t, i }] })
     const fb = L.feelBlock(hud)
     fb.draw({ a = 1, question = 1, capsules: (i) => ({ a, outline, textA, fill, lit, scale }), line: (k) => alpha (the
               three lines of the slot: 0 enough singing for today, 1 rest before you sing again, 2 one gentle siren,
               done), doc: { a, lit: (i) => 0..1 }, reading: L.TURN.reading's result })
     cc.el, fb.el         for a probe
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  const T = (L.TURN = {
    KICKER: 'NOTHING LISTENS',
    TITLE: { text: 'warm-up: one gentle siren', x: 900, y: 130, size: 56 },
    CARE: {
      panel: [236, 250, 570, 676], icon: { x: 256, y: 270, size: 32 },
      comfort: { lines: ['Sore, hoarse or', 'unwell today?', 'Just listen along.'], x: 256, y: 344, pitch: 42, size: 36, weight: 700 },
      rings: { n: 6, r: 18, y: 486, x0: 274, dx: 48, w: 2, rest: 0.35, echo: 28 },
      stop: { lines: ['Stop immediately', 'if anything feels', 'uncomfortable.'], x: 256, y: 560, pitch: 42, size: 36, weight: 700 },
    },
    LISTEN: { lines: ['listening along?', 'watch the line'], x: 256, y: 770, pitch: 44, size: 36 },
    YOURS: { text: 'Your siren', x: 256, y: 200, size: 64 },
    FEEL: {
      question: { text: 'How did that feel?', x: 960, y: 300, size: 64 },
      capsules: ['Easy', 'Workable', 'Effortful', 'Uncomfortable'], cx: 960, y: 400, size: 48, h: 80, pad: 36, gap: 24,
      // each line of the slot, and the capsules it is centred under (one, or the span of two)
      lines: [{ text: 'enough singing for today', under: [3] }, { text: 'rest before you sing again', under: [2] }, { text: 'one gentle siren, done', under: [0, 1] }], lineY: 498, lineSize: 40,
    },
    DOC: {
      lines: ['If hoarseness or discomfort lasts more than a couple of weeks,', 'see a doctor (a GP or an ear, nose and throat specialist).', 'If it’s very painful, or breathing or swallowing is hard,', 'get help straight away.'],
      x: 960, y: 600, pitch: 60, size: 40, under: 12, w: 2, a: 0.6,
      phrases: [{ line: 1, text: 'see a doctor' }, { line: 3, text: 'get help straight away.' }],
    },
    NOTICE: { lines: [{ text: 'where did the glide feel easiest?', y: 380 }, { text: 'near your comfortable middle', y: 450 }], x: 180, size: 52 },
  })
  T.rings = (t, times) => ({
    ring: (i) => ({
      draw: L.prog(t, times[i], times[i + 1] - times[i], 'none'),
      fill: L.prog(t, times[i + 1], 0.15, 'none'),
      scale: L.pulse(t, [times[i + 1]], 'bead'),
    }),
    echo: times.slice(1).map((tt, i) => ({ t: tt, i })),
  })
  T.reading = (t, runs) => ({
    line: (i) => {
      const [a, b] = runs[i], next = runs[i + 1] ? runs[i + 1][0] : b + 0.3
      return { u: L.prog(t, a, b - a, 'none'), a: t < a ? 0 : 1 - L.prog(t, b, Math.max(0.001, next - b), 'none') }
    },
    // an underlined phrase: revealed with the reading line as it passes (its share of the line's run), and it stays
    under: (k, x0, x1, lx0, lx1) => {
      const ph = T.DOC.phrases[k], [a, b] = runs[ph.line]
      const xr = lx0 + (lx1 - lx0) * L.prog(t, a, b - a, 'none')
      return clamp((xr - x0) / (x1 - x0))
    },
  })

  L.careCard = (hud) => {
    const svg = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : L.stageOf(hud)
    const root = L.svg('g', { class: 'care-card', opacity: 0, 'data-own': 'care', 'data-plate': '' }, svg)
    const P = T.CARE.panel, K = T.CARE.rings
    const panel = L.svg('rect', { fill: C.ground, 'fill-opacity': 0.85, stroke: C.chrome, 'stroke-opacity': 0.4, 'stroke-width': 2 }, root)
    L.outlineRect(panel, P[0], P[1], P[2] - P[0], P[3] - P[1], 2, 16)
    const icon = L.icon(root, 'leaf', { x: T.CARE.icon.x, y: T.CARE.icon.y, size: T.CARE.icon.size })
    const mkLines = (o) => o.lines.map((ln, i) => L.text(root, ln, { x: o.x, y: o.y + o.pitch * i, size: o.size, weight: o.weight, opacity: 0, overlap: true }))
    const comfort = mkLines(T.CARE.comfort), stop = mkLines(T.CARE.stop)
    const echo = L.echoRings(root, { grow: K.echo / K.r, max: 3 })
    const rings = []
    for (let i = 0; i < K.n; i++) {
      const g = L.svg('g', {}, root)
      const cx = K.x0 + K.dx * i
      const base = L.svg('circle', { cx, cy: K.y, r: K.r, fill: 'none', stroke: C.chrome, 'stroke-width': K.w, 'stroke-opacity': K.rest }, g)
      const fill = L.svg('circle', { cx, cy: K.y, r: K.r, fill: C.chrome, opacity: 0 }, g)
      const arc = L.svg('circle', { cx, cy: K.y, r: K.r, fill: 'none', stroke: C.chrome, 'stroke-width': K.w, pathLength: 1, 'stroke-dasharray': '0 1', transform: `rotate(-90 ${cx} ${K.y})` }, g)
      rings.push({ g, base, fill, arc, cx })
    }
    return {
      g: root,
      el: { panel, comfort, stop, rings: rings.map((r) => r.base) },
      draw({ a = 1, panel: pA = 1, comfort: cf = null, rings: rf = null, stop: sf = null, t = null, echo: ec = null } = {}) {
        L.show(root, a)
        if (a <= 0.0005) return
        L.show(panel, pA)
        let anyC = 0
        comfort.forEach((el, i) => { const s = cf ? cf(i) || {} : { a: 1, lit: 1 }; anyC = Math.max(anyC, s.a ?? 1); L.show(el, s.a ?? 1); el.setAttribute('fill', L.mixHex(C.ink2, C.ink, clamp(s.lit ?? 1))) })
        L.show(icon, anyC)
        stop.forEach((el, i) => L.show(el, sf ? sf(i) : 0))
        rings.forEach((r, i) => {
          const s = rf ? rf(i) || {} : { a: 0 }
          L.show(r.g, s.a ?? 1)
          const k = s.scale ?? 1
          r.g.setAttribute('transform', Math.abs(k - 1) > 1e-4 ? `translate(${r.cx} ${K.y}) scale(${k.toFixed(4)}) translate(${-r.cx} ${-K.y})` : '')
          r.arc.setAttribute('stroke-dasharray', `${clamp(s.draw ?? 0).toFixed(4)} 1`)
          L.show(r.arc, (s.draw ?? 0) > 0 ? 1 : 0)
          L.show(r.fill, s.fill ?? 0)
        })
        if (t != null && ec) echo.draw(t, ec.map((e) => ({ t: e.t, x: K.x0 + K.dx * e.i, y: K.y, r: K.r })))
        else echo.draw(-1, [])
      },
    }
  }

  L.feelBlock = (hud) => {
    const svg = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : L.stageOf(hud)
    const root = L.svg('g', { class: 'feel-block', opacity: 0 }, svg)
    const F = T.FEEL, D = T.DOC
    const question = L.label(root, F.question.text, { x: F.question.x, y: F.question.y, size: F.question.size, family: 'serif', anchor: 'middle' })
    const caps = F.capsules.map((tx) => L.pill(root, tx, { x: 0, y: F.y, size: F.size, h: F.h, pad: F.pad }))
    const lines = F.lines.map((ln) => L.text(root, ln.text, { x: F.cx, y: F.lineY, size: F.lineSize, weight: 500, anchor: 'middle', opacity: 0, overlap: true }))
    const doc = L.para(root, D.lines, { x: D.x, y: D.y, pitch: D.pitch, size: D.size, family: 'inter', weight: 400, fill: C.ink, anchor: 'middle', own: 'doctor' })
    const read = D.lines.map((_, i) => L.svg('line', { y1: D.y + D.pitch * i + D.under, y2: D.y + D.pitch * i + D.under, stroke: C.chrome, 'stroke-width': D.w, 'stroke-opacity': D.a, opacity: 0 }, doc.g))      // in the paragraph's group: one unit with its lines
    const under = D.phrases.map((ph) => L.svg('line', { y1: D.y + D.pitch * ph.line + D.under, y2: D.y + D.pitch * ph.line + D.under, stroke: C.chrome, 'stroke-width': D.w, opacity: 0 }, doc.g))
    const geo = { lineX: D.lines.map(() => [D.x, D.x]), phX: D.phrases.map(() => [D.x, D.x]), capX: F.capsules.map(() => [F.cx, F.cx]) }
    const layout = () => {
      // the four capsules in one row, centred on x 960, 24 px apart
      const ws = caps.map((c) => c.el.getComputedTextLength() + 2 * F.pad)
      let x = F.cx - (ws.reduce((s, w) => s + w, 0) + F.gap * (caps.length - 1)) / 2
      caps.forEach((c, i) => { c.place(x); geo.capX[i] = [x, x + ws[i]]; x += ws[i] + F.gap })
      // a line of the slot is centred under what is lit: one capsule, or the span of two
      lines.forEach((el, k) => { const u = F.lines[k].under; el.setAttribute('x', f2((geo.capX[u[0]][0] + geo.capX[u[u.length - 1]][1]) / 2)) })
      // each doctor line's ink ends, and each underlined phrase's place in its line
      D.lines.forEach((ln, i) => { const m = L.measure(ln, { size: D.size, family: 'inter', weight: 400 }); geo.lineX[i] = [D.x - m.adv / 2 + m.left, D.x - m.adv / 2 + m.end] })
      D.phrases.forEach((ph, k) => {
        const ln = D.lines[ph.line], at = ln.indexOf(ph.text), m = L.measure(ln, { size: D.size, family: 'inter', weight: 400 })
        const pre = at > 0 ? L.measure(ln.slice(0, at), { size: D.size, family: 'inter', weight: 400 }).adv : 0
        const w = L.measure(ph.text, { size: D.size, family: 'inter', weight: 400 })
        geo.phX[k] = [D.x - m.adv / 2 + pre + w.left, D.x - m.adv / 2 + pre + w.end]
      })
    }
    layout()
    L.afterFonts(layout)
    return {
      g: root, geo,
      el: { question: question.el, caps: caps.map((c) => c.box), capTexts: caps.map((c) => c.el), lines, doc: doc.els, read, under },
      draw({ a = 1, question: qA = 1, capsules = null, line = null, doc: dc = null, reading = null } = {}) {
        L.show(root, a)
        if (a <= 0.0005) return
        question.draw({ a: qA })
        caps.forEach((c, i) => { const s = capsules ? capsules(i) || {} : { a: 0 }; c.draw({ alpha: s.a ?? 1, outline: s.outline ?? 1, textA: s.textA ?? 1, fill: s.fill ?? 0, lit: s.lit ?? 0, scale: s.scale ?? 1 }) })
        lines.forEach((el, k) => L.show(el, line ? line(k) : 0))
        const da = dc ? clamp(dc.a ?? 1) : 0
        doc.draw({ a: da, lit: dc && dc.lit ? dc.lit : () => 0 })
        read.forEach((el, i) => {
          const r = reading ? reading.line(i) : { u: 0, a: 0 }, [x0, x1] = geo.lineX[i]
          L.show(el, r.u > 0 ? r.a : 0)
          el.setAttribute('x1', f2(x0)); el.setAttribute('x2', f2(L.lerp(x0, x1, r.u)))
        })
        under.forEach((el, k) => {
          const ph = D.phrases[k], [x0, x1] = geo.phX[k], [lx0, lx1] = geo.lineX[ph.line]
          const u = reading ? reading.under(k, x0, x1, lx0, lx1) : 0
          L.show(el, u > 0 ? 1 : 0)
          el.setAttribute('x1', f2(x0)); el.setAttribute('x2', f2(L.lerp(x0, x1, u)))
        })
      },
    }
  }
})()
