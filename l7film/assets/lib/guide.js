/* Find Your Pitch, Lesson 7 kit: the guide, the thing the viewer sings with, re-made for this film (HANDOFFS § The
   guide and the turn; STORYBOARD 10b to 11n, 12a; § Codes: on the guide every hill is the "ng" pair). window.L,
   after chart.js. World px at F0 (the pushes to F-turn, 1.2x, and F-sing, 1.5x, enlarge it: its type is rastered at
   1.5x in an L.typeLayer). Lesson 6's guide (thirteen rows, a stepped path, names, a sweep and a counter) is that
   film's and is gone; what Lesson 6's kit pass asked of the guide (KIT-HYGIENE 2, 3 and 4) is in this one.

   25 plain lines at y(j) = 600 - 18 j, j 0 to 24, from x 900 to x 1700: ink 10 %, 1 px on screen; no outline, no band,
   no hatch, no names. Time runs at 133.33 px a second from x 900. A hill from the line j0 is (900, y(j0)), (1273.3,
   y(j0 + 9)), (1326.7, y(j0 + 9)), (1700, y(j0)): up in 2.8 s, level 0.4 s, down in 2.8 s (FACTS 102).

     L.GUIDE              x0, x1, N 24, y(j), SPEED, LINE (10 %; 24 % at the matched cut), HILLS (merc 2, tavi 14,
                          viewer 8), PAIR (two 2 px lines 8 px either side of the path along its normal; a host's
                          amber: lit behind the head 3 px with its halo, at rest 50 %; the viewer's chrome at 80 %),
                          HEAD_R 5, TAG (the key's "ng" sample x 906 to 966 about y 198, and "ng" Outfit 600 48 at
                          x 994, baseline 215), SMALL (the small hill with its break, x 1330 to 1560, y 232 to 312),
                          LABELS (every world label of S10 and S11: texts, places, sizes), SILENT (11a's glide)
     L.GUIDE.hill(j0, rect) -> L.siren's geometry for a hill (rect: the lines' place when it is not the guide's own)
     L.GUIDE.silent(t, t0) -> ts    the head's place on the hill, in the hill's own seconds, through the silent
                          glide: its rise in 2.28 s (sine.inOut), its level top 0.8 s, its fall in 1.5 s (sine.inOut)
     L.GUIDE.headA(t, tIn, tOut, { dIn = 0.3, dOut = 0.3 })   the head's alpha: it never travels between hills: it
                          comes up at a hill's start and fades at a hill's end (LEAD-ANSWERS 89), linear
     const gd = L.guide(world, { typeLayer })
     gd.draw({
       a = 1, px = 1, keep = null (the hosts' boxes, as L.rangeChart's: the lines fade round them),
       rect = null            KIT-HYGIENE 4: { x0, x1, y: (j) => y } the lines' place when they glide (12a: from
                              F-turn's pixels to the recap chart's field); every hill is mapped with them
       lines: { a = 1, draw = 1 (0..1, drawn left to right), alpha = 0.10 }
       litRow: { j, a }       KIT-HYGIENE 2: one line's row lit under the hills (an amber fill 18 %, a line pitch high)
       hills: { merc: { a, j0 = 2, upto = 6, lit = null (seconds: the pair lit behind the head up to there), color =
                'amber' }, tavi: { ... j0 14 }, viewer: { a, j0 = 8, upto, color = 'chrome' } }
       head: { a, j0, ts, color = chrome, scale = 1 }   the note, r 5, on the path between the pair's two lines
       tag: { a, scale = 1 }  the "ng" sample and its name (a counted pulse scales the name about its left baseline)
       small: { a, draw = 1 } the small chrome hill with its break (11c)
       labels: { merc: a, tavi: a, swap: { t, t0, to: { merc, tavi } } }   'Merc: lower' with its blue dot and
                              'Tavi: an octave up' with its orange one; KIT-HYGIENE 3: `swap` switches their texts at
                              t0 by L.swap's rule with alphas only (the old out over 0.12 s, the new in over 0.13 s)
     })
     gd.el                  for a probe: lines, hills (each: its two lines), head, sample, tagText, small, voice
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp

  const G = (L.GUIDE = {
    x0: 900, x1: 1700, N: 24, h: 18, y: (j) => 600 - 18 * j, SPEED: 133.333,
    LINE: { a: 0.1, cut: 0.24 },
    HILLS: { merc: 2, tavi: 14, viewer: 8 },
    PAIR: { off: 8, w: 2, lit: 3, rest: 0.5, viewer: 0.8, halo: 10 },
    HEAD_R: 5,
    TAG: { sample: { x0: 906, x1: 966, y: 198 }, text: 'ng', x: 994, y: 215, size: 48 },
    SMALL: { x0: 1330, x1: 1560, y0: 232, y1: 312, w: 3, jump: 14 },
    LIT_ROW: 0.18,
    SILENT: { rise: 2.28, top: 0.8, fall: 1.5 },
    LABELS: {
      asIn: { text: 'as in “sing”', x: 1074, y: 215, size: 36, fill: 'ink2' },
      hill: [{ text: 'easy low note', x: 940, y: 600, size: 30 }, { text: 'only as far as is easy', x: 1300, y: 372, size: 30, anchor: 'middle' }, { text: 'back down', x: 1540, y: 440, size: 30 }],
      q1: { text: 'hit your notes?', x: 1100, y: 290, size: 36 }, q2: { text: 'voice flips?', x: 1100, y: 290, size: 36 },
      copy: { text: 'copy the slide, not the notes', x: 1100, y: 240, size: 36 },
      register: { parts: ['a change of register', ' · every voice has them'], x: 1100, y: 352, size: 30 },
      rings: [[900, 564], [1700, 564]],
      merc: { text: 'Merc: lower', x: 1300, y: 520, size: 48, dot: [1151, 503], color: C.blue },
      tavi: { text: 'Tavi: an octave up', x: 1300, y: 322, size: 48, dot: [1084, 305], color: C.orange },
      notice: { text: 'notice where it feels easiest', x: 1300, y: 426, size: 36 },
    },
  })
  G.hill = (j0, rect = null) => {
    const x0 = rect ? rect.x0 : G.x0, x1 = rect ? rect.x1 : G.x1, y = rect ? rect.y : G.y
    return L.siren(x0, (G.SPEED * (x1 - x0)) / (G.x1 - G.x0), y(j0), y(j0 + 9))
  }
  G.silent = (t, t0) => 2.8 * L.prog(t, t0, G.SILENT.rise, 'sine.inOut') + 0.4 * L.prog(t, t0 + G.SILENT.rise, G.SILENT.top, 'none') + 2.8 * L.prog(t, t0 + G.SILENT.rise + G.SILENT.top, G.SILENT.fall, 'sine.inOut')
  G.headA = (t, tIn, tOut, { dIn = 0.3, dOut = 0.3 } = {}) => L.prog(t, tIn, dIn, 'none') * (tOut == null ? 1 : 1 - L.prog(t, tOut, dOut, 'none'))

  L.guide = (world, { typeLayer = null } = {}) => {
    const root = L.svg('g', { class: 'guide', opacity: 0 }, world)
    const typeHost = typeLayer ? L.svg('g', { class: 'guide-type', opacity: 0 }, typeLayer.g) : root
    const defs = L.svg('defs', {}, root)
    const keepFill = L.keepFill(defs)
    const litRow = L.svg('rect', { fill: C.amber, 'fill-opacity': G.LIT_ROW, opacity: 0 }, root)
    const gLines = L.svg('g', {}, root)
    const lines = []
    for (let j = 0; j <= G.N; j++) lines.push(L.svg('rect', { fill: C.ink }, gLines))
    const mkHill = (name) => {
      const g = L.svg('g', { class: 'hill hill-' + name, opacity: 0 }, root)
      const st = { fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }
      const rest = [0, 1].map(() => L.svg('path', st, g))
      const halo = [0, 1].map(() => L.svg('path', { ...st, 'data-clear-skip': '' }, g))
      const lit = [0, 1].map(() => L.svg('path', st, g))
      return { g, rest, halo, lit }
    }
    const hills = { merc: mkHill('merc'), tavi: mkHill('tavi'), viewer: mkHill('viewer') }
    const small = L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-width': G.SMALL.w, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', pathLength: 1, opacity: 0 }, root)
    const head = L.noteBead(root, { r: G.HEAD_R, color: C.chrome })
    // the "ng" tag: the key's sample of the pair, and its name
    const gTag = L.svg('g', { opacity: 0 }, root)
    const sample = L.sample(gTag, 'ng', { x0: G.TAG.sample.x0, x1: G.TAG.sample.x1, y: G.TAG.sample.y })
    const tagText = L.label(typeHost, G.TAG.text, { x: G.TAG.x, y: G.TAG.y, size: G.TAG.size })
    // the two voices' labels, each with its dot; two texts a voice, so a switch never draws both at once
    const voice = {}
    for (const k of ['merc', 'tavi']) {
      const o = G.LABELS[k]
      const a = L.text(typeHost, o.text, { x: o.x, y: o.y, size: o.size, anchor: 'middle', opacity: 0 })
      const b = L.text(typeHost, o.text, { x: o.x, y: o.y, size: o.size, anchor: 'middle', opacity: 0, overlap: true })
      const dot = L.svg('circle', { cx: o.dot[0], cy: o.dot[1], r: 6, fill: o.color, opacity: 0 }, root)
      voice[k] = { a, b, dot, to: null }
    }
    const SM = G.SMALL
    {
      // up from its foot a third of its rise, a jump of 14 px, on to its top, level, down
      const xr = SM.x0 + 100, xt = xr + 30, y1 = SM.y1, y0 = SM.y0, rise = y1 - y0 - SM.jump
      const xj = SM.x0 + 100 / 3, yj = y1 - rise / 3
      small.setAttribute('d', `M${SM.x0} ${y1}L${f2(xj)} ${f2(yj)}M${f2(xj)} ${f2(yj - SM.jump)}L${xr} ${y0}L${xt} ${y0}L${SM.x1} ${y1}`)
    }
    const rectSet = (el, x, y, w, h) => { el.setAttribute('x', f2(x)); el.setAttribute('y', (+y).toFixed(3)); el.setAttribute('width', f2(Math.max(0, w))); el.setAttribute('height', (+h).toFixed(3)) }

    const S = {
      g: root, typeHost,
      el: { lines, hills: { merc: hills.merc.rest, tavi: hills.tavi.rest, viewer: hills.viewer.rest }, head: head.bead.core, sample: sample.els, tagText: tagText.el, small, voice },
      draw({ a = 1, px = 1, keep = null, rect = null, lines: ln = {}, litRow: lr = null, hills: hs = {}, head: hd = null, tag = null, small: sm = null, labels = null } = {}) {
        L.show(root, a)
        if (typeHost !== root) L.show(typeHost, a)
        if (a <= 0.0005) { head.draw(null); return }
        const x0 = rect ? rect.x0 : G.x0, x1 = rect ? rect.x1 : G.x1, y = rect ? rect.y : G.y
        const la = clamp(ln.a ?? 1), ld = clamp(ln.draw ?? 1), lal = ln.alpha ?? G.LINE.a
        L.show(gLines, la)
        const xe = lerp(x0, x1, ld)
        if (la > 0.0005) lines.forEach((el, j) => { rectSet(el, x0, y(j) - px / 2, xe - x0, px); keepFill(el, x0, xe, y(j), keep, C.ink, lal) })
        const lra = lr ? clamp(lr.a ?? 1) : 0
        L.show(litRow, lra)
        if (lra > 0.0005) { const hh = Math.abs(y(0) - y(1)); rectSet(litRow, x0, y(lr.j) - hh / 2, x1 - x0, hh) }
        for (const [name, H] of Object.entries(hills)) {
          const s = hs[name]
          const ha = s ? clamp(s.a ?? 1) : 0
          L.show(H.g, ha)
          if (ha <= 0.0005) continue
          const sp = G.hill(s.j0 ?? G.HILLS[name], rect), upto = s.upto ?? 6
          const chrome = (s.color || (name === 'viewer' ? 'chrome' : 'amber')) === 'chrome', col = chrome ? C.chrome : C.amber
          const k = (x1 - x0) / (G.x1 - G.x0), off = G.PAIR.off * k
          const litTo = chrome || s.lit == null ? 0 : clamp(s.lit, 0, upto)
          H.rest.forEach((el, i) => { el.setAttribute('d', sp.offset(i ? -off : off, upto)); el.setAttribute('stroke', col); el.setAttribute('stroke-width', f2(G.PAIR.w)); el.setAttribute('stroke-opacity', chrome ? G.PAIR.viewer : G.PAIR.rest) })
          for (const grp of [H.halo, H.lit]) grp.forEach((el, i) => {
            L.show(el, litTo > 0 ? 1 : 0)
            if (litTo <= 0) return
            el.setAttribute('d', sp.offset(i ? -off : off, litTo)); el.setAttribute('stroke', col)
            el.setAttribute('stroke-width', f2(grp === H.lit ? G.PAIR.lit : G.PAIR.lit + G.PAIR.halo)); el.setAttribute('stroke-opacity', grp === H.lit ? 1 : 0.14)
          })
        }
        if (hd && (hd.a ?? 1) > 0.0005) {
          const p = hd.ts != null ? G.hill(hd.j0 ?? G.HILLS.viewer, rect).at(hd.ts) : [hd.x, hd.y]
          head.draw({ x: p[0], y: p[1], r: G.HEAD_R, a: hd.a ?? 1, color: hd.color || C.chrome, lit: hd.lit ?? 0, scale: hd.scale ?? 1 })
        } else head.draw(null)
        const ta = tag ? clamp(tag.a ?? 1) : 0
        L.show(gTag, ta)
        tagText.draw({ a: ta, scale: tag ? tag.scale ?? 1 : 1 })
        const sa = sm ? clamp(sm.a ?? 1) : 0
        L.show(small, sa)
        if (sa > 0.0005) { const d = clamp(sm.draw ?? 1); if (d < 1) small.setAttribute('stroke-dasharray', `${d.toFixed(4)} 1`); else small.removeAttribute('stroke-dasharray') }
        for (const k of ['merc', 'tavi']) {
          const V = voice[k], va = labels ? clamp(labels[k] ?? 0) : 0
          let aA = va, aB = 0
          const sw = labels && labels.swap
          if (sw && sw.to && sw.to[k]) {
            if (V.to !== sw.to[k]) { V.b.textContent = sw.to[k]; V.to = sw.to[k] }
            const [o, n] = L.swap(sw.t, sw.t0, 0)
            aA = va * o.a; aB = va * n.a
          }
          L.show(V.a, aA); L.show(V.b, aB); L.show(V.dot, va)
        }
      },
    }
    return S
  }
})()
