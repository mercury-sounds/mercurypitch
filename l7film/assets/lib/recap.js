/* Find Your Pitch, Lesson 7 kit: the recap, the matched cut into it, and the rest and practise cards, re-made for
   this film (HANDOFFS § The recap and the cards, § The cuts S11 to S12 and S12 to S13; STORYBOARD 12a to 12k;
   KIT-HYGIENE 7). window.L, after turn.js. The question and the cards are frame-fixed (hud); the recap's chart is
   L.rangeChart at PR, its bar L.singers with ends 's12'. L.panel and L.glyph carry over from Lesson 6.

     L.RECAP.CUT          KIT-HYGIENE 7, one definition for both sides of the matched cut at `recap`: { a: 0.24 (the
                          lines' alpha at the cut, 2.0:1 on the ground), rows (the guide's 25 lines at F-turn, each on
                          one whole pixel row, the foot first: y 638 ... 120), x0 840, x1 1800 }. S11 moves its lines
                          onto these rows as they rise from 10 % (L.RECAP.toCut(u)); S12 starts on them
     L.RECAP.toCut(u)     -> { x0, x1, y(j), alpha } S11's side, in WORLD px at F-turn: the guide's own place at u 0,
                          the cut's whole pixel rows and 24 % at u 1 (give it to gd.draw as `rect` and lines.alpha)
     L.RECAP.glide(u)     -> { x0, x1, y(j), alpha } S12's side, in screen px (F0): the cut's rows at u 0, the recap
                          chart's field (x 580 to 1660, y = 668 - 22 n, 12 %) at u 1; the scene eases u over 1.2 s,
                          power2.inOut, from the cut + 0.04
     L.RECAP              QUESTION (centred x 960, baseline 110: three texts; the second is her belief, serif italic 52,
                          ink-2, dashed under at y 124), ANSWER ('a smooth hill' and '· no steps', serif italic 56,
                          one line centred x 960, baseline 750, landing in two parts), GUESS ('not always?' and its
                          check), REST and PRACTISE (the two cards: every line, font and place), DRIFT (both cards up
                          14 px over 1.2 s, sine.inOut; then up 24 px and out, the rest card first, 0.1 s apart)
     L.RECAP.drift(t, t0) -> dy;  L.RECAP.leave(t, t0, k) -> { a, dy }  (k 0 the rest card, 1 the practise card)
     const pn = L.panel(svg, { x0, y0, x1, y1, r = 16, sw = 2 })   pn.draw({ a, y1, dy, lit (its outline lit once) })
     L.glyph(svg, kind, { x, y, ... })   Lesson 6's 'pair' and Lesson 5's 'glide', 'hold' and 'dots'; Lesson 7's
                          'three': the practise card's three-part glyph in x 162 to 298, y 360 to 400 (a hill 50 px
                          wide and 24 high, a level bar x 222 to 252, five dots r 4 at x 262 + 9 i on y 380), each
                          part lit as its task is said: draw({ a, dy, parts: (k) => 0..1, dots: (i) => alpha })
     const rc = L.restCard(hud), pc = L.practiseCard(hud)   each in its own composited layer (its drift and its exit
                          are CSS moves): draw({ a, dy, panel (0..1 drawn in), lit, items: (key) => ({ a, lit, u }) })
                          rest keys: eyebrow, title, rule, body; practise keys: felt, practise, title, rule, glyph,
                          tasks, address, underline, free, notes, care. `lit` lights a line from ink-2 (a line not yet
                          said), u draws a rule; tasks and glyph take parts: (j) => 0..1
     rc.el, pc.el         for a probe
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp

  const CUT = { a: 0.24, x0: 840, x1: 1800, rows: [638, 617, 595, 574, 552, 530, 509, 487, 466, 444, 422, 401, 379, 358, 336, 314, 293, 271, 250, 228, 206, 185, 163, 142, 120] }
  const R = (L.RECAP = {
    CUT, CUT_ROWS: CUT.rows,                                         // HANDOFFS § The cuts names the rows `L.RECAP.CUT_ROWS`
    FIELD: { x0: 580, x1: 1660, a: 0.12, y: (n) => 668 - 22 * n },
    GLIDE: { dur: 1.2, ease: 'power2.inOut', off: 0.04 },
    QUESTION: { x: 960, y: 110, TEXTS: [{ text: 'What does a siren look like?', size: 56 }, { text: 'the best singers have the widest range?', size: 52, belief: true, underline: 14 }, { text: 'Same range: the same voice type?', size: 56 }] },
    ANSWER: { parts: ['a smooth hill', ' ', '· no steps'], x: 960, y: 750, size: 56 },      // parts 0 and 2 land apart
    GUESS: { text: 'not always?', x: 960, y: 692, size: 36, underline: 14, check: { x: 1083, y: 680, r: 11 } },
    REST: {
      panel: [1034, 96, 1690, 388], x: 1062,
      eyebrow: { lines: ['after “Effortful”, “Uncomfortable”', 'or listening along'], y: 150, pitch: 38, size: 30 },
      title: { text: 'Rest today', y: 268, size: 72 }, rule: { y: 286, x1: 1322 },
      body: { lines: ['The Vocal Range Test will be here when', 'your voice feels comfortable'], y: 322, pitch: 38, size: 30, weight: 500 },
    },
    PRACTISE: {
      panel: [130, 96, 1010, 820], x: 162,
      felt: { text: 'Felt easy or workable?', y: 150, size: 30 }, practise: { text: 'Practise it.', y: 200, size: 36 },
      title: { text: 'Vocal Range Test', y: 296, size: 96 }, rule: { y: 330, x1: 980 },
      glyph: { x: 162, y: 380 }, tasks: { parts: ['glide', ' · hold', ' · sing back five notes'], x: 322, y: 390, size: 36 },
      address: { text: 'mercurypitch.com/vocal-range-test', y: 470, size: 48, under: 10 }, free: { text: 'free, in your browser', y: 524, size: 30 },
      notes: { lines: ['it scores the five notes and the hold', 'the span: today’s measurement, not a score', 'a broad voice-type guide: a label, not a box'], y: 592, pitch: 42, size: 30, weight: 500 },
      care: { text: 'Sore, hoarse or unwell today? Just listen along.', y: 766, size: 30, weight: 500 },
    },
    DRIFT: { dy: 14, dur: 1.2, ease: 'sine.inOut', leave: 24, out: 0.3, stagger: 0.1 },
  })
  R.toCut = (u) => {
    // F-turn: x' = 1.2 x - 240, y' = 1.2 y - 81.6. The cut's rows, back in world px, against the guide's own lines
    const F = L.FRAMES['F-turn'], v = clamp(u), G = L.GUIDE
    return { x0: G.x0, x1: G.x1, y: (j) => lerp(G.y(j), (CUT.rows[j] + 0.5 - F.oy) / F.s, v), alpha: lerp(G.LINE.a, CUT.a, v) }
  }
  R.glide = (u) => {
    const v = clamp(u)
    return { x0: lerp(CUT.x0, R.FIELD.x0, v), x1: lerp(CUT.x1, R.FIELD.x1, v), y: (j) => lerp(CUT.rows[j] + 0.5, R.FIELD.y(j), v), alpha: lerp(CUT.a, R.FIELD.a, v) }
  }
  R.drift = (t, t0) => -R.DRIFT.dy * L.prog(t, t0, R.DRIFT.dur, R.DRIFT.ease)
  R.leave = (t, t0, k = 0) => { const s = t0 + R.DRIFT.stagger * k; return { a: 1 - L.prog(t, s, R.DRIFT.out, 'none'), dy: -R.DRIFT.leave * L.prog(t, s, R.DRIFT.out, 'power2.in') } }

  L.panel = (svg, { x0 = 120, y0 = 140, x1 = 960, y1 = 330, r = 16, sw = 2 } = {}) => {
    const rect = L.svg('rect', { x: x0 - sw / 2, y: y0 - sw / 2, width: x1 - x0 + sw, height: y1 - y0 + sw, rx: r + sw / 2, fill: C.ground, 'fill-opacity': 0.85, stroke: C.chrome, 'stroke-opacity': 0.25, 'stroke-width': sw, opacity: 0 }, svg)
    return {
      g: rect,
      draw({ a = 1, y1: foot = null, dy = 0, lit = 0 } = {}) {
        L.show(rect, a)
        rect.setAttribute('y', f2(y0 + dy - sw / 2))
        rect.setAttribute('height', f2(Math.max(0, (foot ?? y1) - y0 + sw)))
        rect.setAttribute('stroke-opacity', (0.25 + 0.75 * clamp(lit)).toFixed(3))
      },
    }
  }

  L.glyph = (svg, kind, { x = 270, y = 0, dx = 18, dy = -12, r = 8 } = {}) => {
    const g = L.svg('g', { opacity: 0, class: 'glyph' }, svg)
    const sk = { fill: 'none', stroke: C.chrome, 'stroke-width': 3, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }
    const dots = [], parts = []
    let dot = (i) => [x + 2 + 9 * i, y]
    if (kind === 'three') {
      // Lesson 7: a hill 50 px wide and 24 high from x; a level bar 60 to 90 px on; five dots r 4 from 100 px on
      parts.push(L.svg('path', { ...sk, d: `M${x + 1.5} ${y + 12}L${x + 20} ${y - 12}L${x + 30} ${y - 12}L${x + 48.5} ${y + 12}` }, g))
      parts.push(L.svg('path', { ...sk, d: `M${x + 60} ${y}L${x + 90} ${y}` }, g))
      const gd = L.svg('g', {}, g)
      for (let i = 0; i < 5; i++) dots.push(L.svg('circle', { cx: x + 100 + 9 * i, cy: y, r: 4, fill: C.chrome }, gd))
      parts.push(gd)
      dot = (i) => [x + 100 + 9 * i, y]
    } else if (kind === 'pair') {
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
      g, dot, dots, parts,
      draw({ a = 1, dy: ddy = 0, lit = null, parts: pf = null, dots: df = null } = {}) {
        L.show(g, a)
        g.setAttribute('transform', ddy ? `translate(0 ${f2(ddy)})` : '')
        if (lit) dots.forEach((d, i) => d.setAttribute('fill', L.mixHex(C.chrome, C.blue, lit(i))))
        if (pf) parts.forEach((p, k) => p.setAttribute('opacity', (0.55 + 0.45 * clamp(pf(k))).toFixed(3)))
        if (df) dots.forEach((d, i) => L.show(d, df(i)))
      },
    }
  }

  // one card: a float layer with its panel, and its lines by key
  const card = (hud, P, own) => {
    const F = L.floatStage(L.stageOf(hud))
    F.svg.setAttribute('data-own', own); F.svg.setAttribute('data-plate', '')
    const panel = L.panel(F.g, { x0: P[0], y0: P[1], x1: P[2], y1: P[3] })
    return { F, panel }
  }
  const lineLit = (el, lit) => el.setAttribute('fill', L.mixHex(C.ink2, C.ink, clamp(lit ?? 1)))

  L.restCard = (hud) => {
    const D = R.REST, { F, panel } = card(hud, D.panel, 'rest')
    const eyebrow = L.para(F.g, D.eyebrow.lines, { x: D.x, y: D.eyebrow.y, pitch: D.eyebrow.pitch, size: D.eyebrow.size, own: null })
    const title = L.label(F.g, D.title.text, { x: D.x, y: D.title.y, size: D.title.size, family: 'serif' })
    const rule = L.svg('line', { x1: D.x, y1: D.rule.y, y2: D.rule.y, stroke: C.chrome, 'stroke-width': 2, opacity: 0 }, F.g)
    const body = L.para(F.g, D.body.lines, { x: D.x, y: D.body.y, pitch: D.body.pitch, size: D.body.size, weight: D.body.weight, own: null })
    return {
      layer: F, panel,
      el: { panel: panel.g, eyebrow: eyebrow.els, title: title.el, rule, body: body.els },
      draw({ a = 1, dy = 0, panel: pu = 1, lit = 0, items = null } = {}) {
        F.place({ a, dy }); L.showDiv(F.div, a)
        if (a <= 0.0005) return
        const it = (k) => (items ? items(k) || {} : { a: 1, lit: 1, u: 1 })
        panel.draw({ a: clamp(pu), lit })
        eyebrow.draw({ a: it('eyebrow').a ?? 1, lit: () => it('eyebrow').lit ?? 1 })
        title.draw({ a: it('title').a ?? 1 })
        const ru = clamp(it('rule').u ?? 1)
        L.show(rule, ru > 0 ? it('rule').a ?? 1 : 0); rule.setAttribute('x2', f2(lerp(D.x, D.rule.x1, ru)))
        body.draw({ a: it('body').a ?? 1, lit: () => it('body').lit ?? 1 })
      },
    }
  }

  L.practiseCard = (hud) => {
    const D = R.PRACTISE, { F, panel } = card(hud, D.panel, 'practise')
    const tx = (o, extra = {}) => L.text(F.g, o.text, { x: D.x, y: o.y, size: o.size, weight: o.weight || 600, opacity: 0, ...extra })
    const felt = tx(D.felt), practise = tx(D.practise), title = tx(D.title, { family: 'serif' })
    const rule = L.svg('line', { x1: D.x, y1: D.rule.y, y2: D.rule.y, stroke: C.chrome, 'stroke-width': 2, opacity: 0 }, F.g)
    const glyph = L.glyph(F.g, 'three', { x: D.glyph.x, y: D.glyph.y })
    const tasks = L.text(F.g, D.tasks.parts.join(''), { x: D.tasks.x, y: D.tasks.y, size: D.tasks.size, opacity: 0 })
    const tasksLit = L.parts(tasks, D.tasks.parts)
    const address = tx(D.address), free = tx(D.free)
    const underline = L.svg('line', { x1: D.x, y1: D.address.y + D.address.under, y2: D.address.y + D.address.under, stroke: C.chrome, 'stroke-width': 2, opacity: 0 }, F.g)
    const notes = L.para(F.g, D.notes.lines, { x: D.x, y: D.notes.y, pitch: D.notes.pitch, size: D.notes.size, weight: D.notes.weight, fill: C.ink2, own: null })
    const care = tx(D.care)
    let addrEnd = D.x + 780
    L.afterFonts(() => { addrEnd = D.x + L.measure(D.address.text, { size: D.address.size }).end })
    return {
      layer: F, panel, glyph,
      el: { panel: panel.g, felt, practise, title, rule, glyph: glyph.g, tasks, address, free, notes: notes.els, care, underline },
      draw({ a = 1, dy = 0, panel: pu = 1, lit = 0, items = null } = {}) {
        F.place({ a, dy }); L.showDiv(F.div, a)
        if (a <= 0.0005) return
        const it = (k) => (items ? items(k) || {} : { a: 1, lit: 1, u: 1 })
        // the panel draws in: its foot comes down from its top
        panel.draw({ a: pu > 0 ? 1 : 0, y1: lerp(D.panel[1] + 40, D.panel[3], clamp(pu)), lit })
        for (const [k, el] of [['felt', felt], ['practise', practise], ['title', title], ['address', address], ['free', free], ['care', care]]) { L.show(el, it(k).a ?? 1); lineLit(el, it(k).lit) }
        const ru = clamp(it('rule').u ?? 1)
        L.show(rule, ru > 0 ? it('rule').a ?? 1 : 0); rule.setAttribute('x2', f2(lerp(D.x, D.rule.x1, ru)))
        const g = it('glyph'), tk = it('tasks')
        glyph.draw({ a: g.a ?? 1, parts: g.parts || tk.parts || (() => 1), dots: g.dots || null })
        L.show(tasks, tk.a ?? 1); tasksLit((j) => (tk.parts ? tk.parts(j) : 1))
        const uu = clamp(it('underline').u ?? 1)
        L.show(underline, uu > 0 ? it('underline').a ?? 1 : 0); underline.setAttribute('x2', f2(lerp(D.x, addrEnd, uu)))
        notes.draw({ a: it('notes').a ?? 1, lineA: it('notes').lineA || null, lit: () => 0 })
      },
    }
  }
})()
