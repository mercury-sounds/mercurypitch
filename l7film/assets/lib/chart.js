/* Find Your Pitch, Lesson 7 kit: the range chart, the column with its field (HANDOFFS § The chart at P1, § The
   recap and the cards; STORYBOARD § Codes: the three strokes; 5a to 6k, 12a to 12d). window.L, after slice.js.
   World px at F0. Pitch is height on the column's 25 lines; in the field to its right time runs left to right at
   180 px a second from the column's right edge.

     L.CHART              FIELD (its right end x 1660; lines ink 12 %, the band's fill ink 7 %, the ends' hatch 20 %;
                          OPEN1 1150, where the lines stop short of the folds in 5a), SPEED 180, the siren's times
                          (RISE 2.8, TOP 0.4, DUR 6: FACTS 102) and lines (n 7 and n 16), the three strokes: PLAIN
                          (4 px at 70 % at rest; lit 5 px with a halo 12 px past it), TRILL (dashes 10 px wide, 22 to
                          the second of the siren's time, a 5.2 px dash in each 8.18 px), NG (two 2.5 px lines 11 px
                          off the path along its normal); HEAD_R 10; MARKS (chapter 1's world marks and the stanza,
                          their texts and places, for S5)
     L.siren(x0, v, yLo, yHi, { rise, top, dur }) -> { pts, at(ts), d(upto), offset(off, upto), dashes(upto, rate, dash) }
                          a siren's path as geometry: up in `rise` s, level `top` s, down in `rise` s, straight between
                          its four points; at(ts) the head's place; d the path's own line to `upto` seconds; offset a
                          line `off` px to its left (+) or right (-) with mitred corners; dashes one short stroke every
                          1 / rate s of the siren's own time, each `dash` px long in x (so the count is the sound's, at
                          any framing and on any slope)
     L.keepFill(defs)     -> (el, x0, x1, y, keep, color, alpha): a horizontal line's fill that fades round the hosts
                          (HANDOFFS § Shared formulas, Keep-out): clear within 20 screen px of each body box, back to
                          full over the next 60 px. `keep` is a list of world boxes { x0, y0, x1, y1, s } (cam.worldBox
                          of what L.mercGate returns). A line no host is near keeps a plain fill. No mask: each line
                          takes its own gradient along x, so nothing depends on the frames before it
     const ch = L.rangeChart(svg, { typeLayer })      ch.column is its L.column
     ch.draw({
       place = 'P1', a = 1, px = 1, dim = 0 (under a chapter card or the grown workbench: its strokes to 10 %, its
                          lines and fills to 25 %, its words hidden), keep = null,
       column: { ... }        L.column's own options (look, band, hatch, words, lit, ...); place, px and dim are passed on
       field: { x1 = 1660, a = 1 }   the 25 lines running on to x1 (the opening: 660 to 1150, then on to 1660)
       zones = 0              0..1: the band's fill, its two edges and the ends' hatch across the field
       siren: { plain: { a, upto = 6, lit = 0 }, trill: { a, upto, lit }, ng: { a, upto, lit } }   the three strokes on
                              one path; lit 0..1 is the light while it sounds, settling to rest
       head: { a, ts | x, y, lit = 0, ring = 0, color = amber, scale }   the note as the siren's head: at ts seconds
                              along the path, or at (x, y) (sliding out to the field's edge); ring 1 parks it hollow
     })
     ch.path(place)         the siren's geometry at a place (L.siren)
     ch.el                  for a probe: fieldLines, fieldBand, fieldEdges, fieldHatch, plain, trill, ng, head
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp
  const CO = L.COLUMN

  const CH = (L.CHART = {
    FIELD: { x1: 1660, line: 0.12, band: 0.07, hatch: 0.2, OPEN1: 1150 },
    SPEED: 180, RISE: 2.8, TOP: 0.4, DUR: 6, n0: 7, n1: 16,
    PLAIN: { rest: 4, lit: 5, restA: 0.7, halo: 12 },
    TRILL: { w: 10, rate: 22, dash: 5.2 },
    NG: { w: 2.5, off: 11 },
    HEAD_R: 10,
    KEEP: { clear: 20, ramp: 60 },
    // chapter 1's marks (world; Outfit 600 36, ink) and the stanza (Outfit 600 30, centred x 1120): HANDOFFS § The chart at P1
    MARKS: {
      noSteps: { text: 'no steps', x: 660, y: 357, size: 36 },
      // "turns round here" inside the band, no plate, 12 px under the band's top edge and clear over the falling line,
      // pulsing about the bracket's top on the band's edge (LEAD-ANSWERS 151 item 4, S5's place; the kit pass, 158: it
      // was over the top end's hatch on a plate, x 1144, baseline 234, pulsing about (1120, 274))
      turn: { bracket: { x: 1120, y0: 296, y1: 252 }, text: 'turns round here', x: 1200, y: 292, size: 36, pulseAbout: [1120, 252] },
      never: { text: 'never the whole range', x: 620, y: 197, size: 36 },
      stanza: { lines: ['gentle', 'about speaking volume', 'only as high as is easy'], x: 1120, y: 380, pitch: 44, size: 30 },
    },
  })

  L.siren = (x0, v, yLo, yHi, { rise = CH.RISE, top = CH.TOP, dur = CH.DUR } = {}) => {
    const T = [0, rise, rise + top, dur]
    const pts = [[x0, yLo], [x0 + v * T[1], yHi], [x0 + v * T[2], yHi], [x0 + v * T[3], yLo]]
    const segOf = (ts) => (ts < T[1] ? 0 : ts <= T[2] ? 1 : 2)
    const at = (ts) => {
      const t = clamp(ts, 0, dur), k = segOf(t), u = (t - T[k]) / (T[k + 1] - T[k])
      return [lerp(pts[k][0], pts[k + 1][0], u), lerp(pts[k][1], pts[k + 1][1], u)]
    }
    const P = (p) => f2(p[0]) + ' ' + f2(p[1])
    // the path's own line to `upto` seconds
    const d = (upto = dur) => {
      const t = clamp(upto, 0, dur)
      if (t <= 0) return ''
      let s = 'M' + P(pts[0])
      for (let k = 1; k <= 3 && T[k] < t; k++) s += 'L' + P(pts[k])
      return s + 'L' + P(at(t))
    }
    // a parallel line `off` px to the left of the direction of travel (+ is above a rising line), mitred at the
    // two corners, to `upto` seconds; a partial end never steps back behind a mitre
    const dirs = [0, 1, 2].map((k) => { const dx = pts[k + 1][0] - pts[k][0], dy = pts[k + 1][1] - pts[k][1], l = Math.hypot(dx, dy); return [dx / l, dy / l] })
    const offset = (off, upto = dur) => {
      const t = clamp(upto, 0, dur)
      if (t <= 0) return ''
      const nrm = dirs.map(([dx, dy]) => [dy, -dx])
      const line = (k) => [[pts[k][0] + off * nrm[k][0], pts[k][1] + off * nrm[k][1]], dirs[k]]
      const meet = (a, b) => {                              // two lines (point, direction)
        const [p, r] = a, [q, s] = b, den = r[0] * s[1] - r[1] * s[0]
        const u = ((q[0] - p[0]) * s[1] - (q[1] - p[1]) * s[0]) / den
        return [p[0] + u * r[0], p[1] + u * r[1]]
      }
      const J = [line(0)[0], meet(line(0), line(1)), meet(line(1), line(2)), [pts[3][0] + off * nrm[2][0], pts[3][1] + off * nrm[2][1]]]
      const kEnd = segOf(t)
      let s = 'M' + P(J[0])
      for (let k = 1; k <= kEnd; k++) s += 'L' + P(J[k])
      const p = at(t), q = [p[0] + off * nrm[kEnd][0], p[1] + off * nrm[kEnd][1]]
      const along = (q[0] - J[kEnd][0]) * dirs[kEnd][0] + (q[1] - J[kEnd][1]) * dirs[kEnd][1]
      const full = Math.hypot(J[kEnd + 1][0] - J[kEnd][0], J[kEnd + 1][1] - J[kEnd][1])
      if (along > 0) s += 'L' + P(along >= full ? J[kEnd + 1] : q)
      return s
    }
    // one dash every 1 / rate s of the siren's time, `dash` px long in x
    const dashes = (upto = dur, rate = CH.TRILL.rate, dash = CH.TRILL.dash) => {
      const t = clamp(upto, 0, dur), len = dash / v
      let s = ''
      for (let k = 0; k / rate < t - 1e-9; k++) {
        const ta = k / rate, tb = Math.min(ta + len, t, dur)
        if (tb <= ta) break
        s += 'M' + P(at(ta))
        for (let c = 1; c <= 2; c++) if (T[c] > ta + 1e-9 && T[c] < tb - 1e-9) s += 'L' + P(pts[c])
        s += 'L' + P(at(tb))
      }
      return s
    }
    return { pts, T, at, d, offset, dashes, dur, v }
  }

  // a horizontal line's fill that fades round the hosts (see the header)
  L.keepFill = (defs) => {
    const cache = new Map()
    return (el, x0, x1, y, keep, color, alpha) => {
      const K = CH.KEEP
      let stops = null
      if (keep && keep.length && x1 > x0) {
        const aAt = (x) => {
          let a = 1
          for (const b of keep) {
            if (!b) continue
            const m = K.clear / b.s, r = K.ramp / b.s
            const dx = Math.max(0, b.x0 - m - x, x - (b.x1 + m)), dy = Math.max(0, b.y0 - m - y, y - (b.y1 + m))
            a = Math.min(a, clamp(Math.hypot(dx, dy) / r))
          }
          return a
        }
        const xs = new Set([x0, x1])
        for (const b of keep) {
          if (!b) continue
          const m = K.clear / b.s, r = K.ramp / b.s
          for (let i = 0; i <= 6; i++) { xs.add(b.x0 - m - (r * i) / 6); xs.add(b.x1 + m + (r * i) / 6) }
        }
        const pts = [...xs].filter((x) => x >= x0 && x <= x1).sort((a, b) => a - b).map((x) => [x, aAt(x)])
        if (pts.some((p) => p[1] < 0.999)) stops = pts
      }
      let g = cache.get(el)
      if (!stops) { if (el.__keep) { el.setAttribute('fill', color); el.__keep = null } el.setAttribute('fill-opacity', alpha.toFixed(4)); return }
      const key = stops.map((p) => p[0].toFixed(1) + ':' + p[1].toFixed(3)).join(' ') + '|' + x0.toFixed(1) + '|' + x1.toFixed(1)
      if (!g) { g = L.svg('linearGradient', { id: L.uid('keep'), gradientUnits: 'userSpaceOnUse', y1: 0, y2: 0 }, defs); cache.set(el, g) }
      if (el.__keep !== key) {
        el.__keep = key
        g.setAttribute('x1', f2(x0)); g.setAttribute('x2', f2(x1))
        while (g.firstChild) g.removeChild(g.firstChild)
        for (const [x, a] of stops) L.svg('stop', { offset: ((x - x0) / (x1 - x0)).toFixed(5), 'stop-color': color, 'stop-opacity': a.toFixed(3) }, g)
        el.setAttribute('fill', `url(#${g.id})`)
      }
      el.setAttribute('fill-opacity', alpha.toFixed(4))
    }
  }

  L.rangeChart = (svg, { typeLayer = null } = {}) => {
    const id = L.uid('chart')
    const root = L.svg('g', { class: 'range-chart', opacity: 0 }, svg)
    const defs = L.svg('defs', {}, root)
    const keepFill = L.keepFill(defs)
    const Z = CO.ZONE, N = CO.N
    // the field, under the column
    const gField = L.svg('g', {}, root)
    const fBand = L.svg('rect', { fill: C.ink, 'fill-opacity': CH.FIELD.band }, gField)
    const fHatch = [0, 1].map(() => L.svg('path', { fill: 'none', stroke: C.chrome, 'stroke-opacity': CH.FIELD.hatch, 'data-clear-zone': '' }, gField))
    const hatchGrad = L.svg('radialGradient', { id: id + '-hk', gradientUnits: 'userSpaceOnUse' }, defs)
    const hk = [L.svg('stop', { offset: 0, 'stop-color': C.chrome, 'stop-opacity': 0 }, hatchGrad), L.svg('stop', { offset: 0.25, 'stop-color': C.chrome, 'stop-opacity': 0 }, hatchGrad), L.svg('stop', { offset: 1, 'stop-color': C.chrome, 'stop-opacity': 1 }, hatchGrad)]
    const fLines = []
    for (let n = 0; n <= N; n++) fLines.push(L.svg('rect', { fill: C.ink }, gField))
    const fEdges = [0, 1].map(() => L.svg('line', { stroke: C.chrome, 'stroke-width': Z.edge }, gField))
    const column = L.column(root, { typeLayer })
    // the three strokes, on one path
    const gSiren = L.svg('g', {}, root)
    const halo = [[24, 0.06], [14, 0.1], [6, 0.16]].map(([w, a]) => L.svg('path', { fill: 'none', stroke: C.amber, 'stroke-opacity': a, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'data-clear-skip': '', 'data-w': w }, gSiren))
    const plain = L.svg('path', { fill: 'none', stroke: C.amber, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, gSiren)
    const trill = L.svg('path', { fill: 'none', stroke: C.amber, 'stroke-width': CH.TRILL.w }, gSiren)
    const ng = [0, 1].map(() => L.svg('path', { fill: 'none', stroke: C.amber, 'stroke-width': CH.NG.w, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, gSiren))
    const head = L.noteBead(root, { r: CH.HEAD_R, color: C.amber })
    let hKey = ''
    const rect = (el, x, y, w, h) => { el.setAttribute('x', f2(x)); el.setAttribute('y', (+y).toFixed(3)); el.setAttribute('width', f2(Math.max(0, w))); el.setAttribute('height', (+h).toFixed(3)) }
    const pathOf = (place) => { const pl = CO.place(place); return L.siren(pl.xL + pl.w, CH.SPEED, pl.yF - pl.h * CH.n0, pl.yF - pl.h * CH.n1) }

    const S = {
      g: root, column, path: pathOf,
      el: { fieldLines: fLines, fieldBand: fBand, fieldEdges: fEdges, fieldHatch: fHatch, plain, trill, ng, head: head.bead.core },
      draw({ place = 'P1', a = 1, px = 1, dim = 0, keep = null, column: co = {}, field = null, zones = 0, siren = null, head: hd = null } = {}) {
        const pl = CO.place(place)
        L.show(root, a)
        column.draw({ ...co, place: pl, px, dim, a })
        if (a <= 0.0005) { head.draw(null); return }
        const y = (n) => pl.yF - pl.h * n, xa = pl.xL + pl.w
        const dm = clamp(dim), dLine = lerp(1, 0.25, dm), dStroke = lerp(1, 0.1, dm)
        const fa = field ? clamp(field.a ?? 1) : 0, xb = field ? field.x1 ?? CH.FIELD.x1 : xa
        L.show(gField, fa)
        if (fa > 0.0005) {
          fLines.forEach((el, n) => { rect(el, xa, y(n) - px / 2, xb - xa, px); keepFill(el, xa, xb, y(n), keep, C.ink, CH.FIELD.line * dLine) })
          const za = clamp(zones)
          L.show(fBand, za * dLine)
          rect(fBand, xa, y(Z.n1), xb - xa, y(Z.n0) - y(Z.n1))
          fEdges.forEach((el, i) => { const ye = f2(y(i ? Z.n1 : Z.n0)); el.setAttribute('x1', f2(xa)); el.setAttribute('x2', f2(xb)); el.setAttribute('y1', ye); el.setAttribute('y2', ye); L.show(el, za * dStroke) })
          fHatch.forEach((el) => L.show(el, za * dStroke))
          if (za > 0.0005) {
            const key = [xa, xb, pl.yF, pl.h].join(',')
            if (key !== hKey) {
              hKey = key
              const boxes = [[xa, y(N), xb, y(Z.n1)], [xa, y(Z.n0), xb, y(0)]]
              fHatch.forEach((el, i) => el.setAttribute('d', L.hatchD(...boxes[i], Z.gap)))
            }
            fHatch.forEach((el) => el.setAttribute('stroke-width', px.toFixed(4)))
            // the foot end's hatch fades round a host whose keep-out it reaches (F-listen: a 36 x 8 px corner by
            // Tavi): a radial fade about the body's nearest corner, clear to 20 px, full by 80
            const b = keep && keep.find((k) => k && k.x0 - (CH.KEEP.clear + CH.KEEP.ramp) / k.s < xb && k.y0 - (CH.KEEP.clear + CH.KEEP.ramp) / k.s < y(0) && k.x1 > xa)
            if (b) {
              const r1 = (CH.KEEP.clear + CH.KEEP.ramp) / b.s
              hatchGrad.setAttribute('cx', f2(clamp(xb, b.x0, b.x1))); hatchGrad.setAttribute('cy', f2(b.y0)); hatchGrad.setAttribute('r', f2(r1))
              hk[1].setAttribute('offset', (CH.KEEP.clear / (CH.KEEP.clear + CH.KEEP.ramp)).toFixed(4))
              fHatch[1].setAttribute('stroke', `url(#${id}-hk)`)
            } else fHatch[1].setAttribute('stroke', C.chrome)
          }
        }
        // the siren's three strokes
        const sp = pathOf(pl), sr = siren || {}
        const pa = sr.plain ? clamp(sr.plain.a ?? 1) : 0, plit = sr.plain ? clamp(sr.plain.lit ?? 0) : 0
        L.show(plain, pa * lerp(CH.PLAIN.restA, 1, plit) * dStroke)
        halo.forEach((el) => L.show(el, pa * plit * dStroke))
        if (pa > 0.0005) {
          const d = sp.d(sr.plain.upto ?? CH.DUR), w = lerp(CH.PLAIN.rest, CH.PLAIN.lit, plit)
          plain.setAttribute('d', d); plain.setAttribute('stroke-width', f2(w))
          if (plit > 0.0005) halo.forEach((el) => { el.setAttribute('d', d); el.setAttribute('stroke-width', f2(w + Number(el.getAttribute('data-w')))) })
        }
        const ta = sr.trill ? clamp(sr.trill.a ?? 1) : 0
        L.show(trill, ta * lerp(CH.PLAIN.restA, 1, sr.trill ? clamp(sr.trill.lit ?? 0) : 0) * dStroke)
        if (ta > 0.0005) trill.setAttribute('d', sp.dashes(sr.trill.upto ?? CH.DUR))
        const na = sr.ng ? clamp(sr.ng.a ?? 1) : 0
        ng.forEach((el, i) => {
          L.show(el, na * lerp(CH.PLAIN.restA, 1, sr.ng ? clamp(sr.ng.lit ?? 0) : 0) * dStroke)
          if (na > 0.0005) el.setAttribute('d', sp.offset(i ? -CH.NG.off : CH.NG.off, sr.ng.upto ?? CH.DUR))
        })
        // the head
        if (hd && (hd.a ?? 1) > 0.0005 && dm < 1) {
          const p = hd.ts != null ? sp.at(hd.ts) : [hd.x, hd.y]
          head.draw({ x: p[0], y: p[1], r: CH.HEAD_R, a: (hd.a ?? 1) * (1 - dm), color: hd.color || C.amber, lit: hd.lit ?? 0, ring: hd.ring ?? 0, scale: hd.scale ?? 1 })
        } else head.draw(null)
      },
    }
    return S
  }
})()
