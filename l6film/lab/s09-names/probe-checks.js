// scenes: s08-swap s09-names
// S9's checks (HANDOFFS § Chapter 5, § The cuts S8 to S9 and S9 to S10; STORYBOARD 9a to 9n and § Build checks for
// those rows). Run with group C's copy of the probe: node lab/s08-swap/probe.mjs s09-names
;(function () {
  const { f1, near, cen, rect, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's09-names', P9 = window.__sceneProbe[S], A = P9.at, T = L.TUNE, rows = []
      const ch = P9.ch, line = ch.lines.C, auld = ch.lines.auld, fifth = ch.lines.fifth, oct = ch.lines.oct, bd = P9.bd
      const op = (el) => +el.getAttribute('opacity')
      const centres = (l = line) => l.beads.map((b) => cen(b.b.core))
      const worst = (got, want) => Math.max(...got.map((p, i) => Math.hypot(p[0] - want[i][0], p[1] - want[i][1])))
      const rowsBox = (c = ch) => { const r = [...c.units.querySelectorAll('.rows > g')].filter((g) => op(g) > 0.01).map((g) => g.firstChild.getBoundingClientRect()); return [Math.min(...r.map((b) => b.x)), Math.max(...r.map((b) => b.right)), Math.min(...r.map((b) => b.y)), Math.max(...r.map((b) => b.bottom))] }
      const push = (at, name, got, want, extra = {}) => rows.push({ at, name, got, want, ...extra })
      const scaleOf = (el) => (/scale\(([\d.]+)\)/.exec(el.getAttribute('transform') || '') || [0, '1'])[1]
      const mid = (r) => (r[2] + r[3]) / 2, cx = (r) => (r[0] + r[1]) / 2
      const P5A = [[350, 677.75], [534, 677.75], [718, 436.25], [902, 436.25], [1086, 367.25], [1270, 367.25], [1454, 436.25]]     // call 124: 120 px lower
      const AULD_B = [[350, 477.75], [534, 305.25], [810, 305.25], [902, 305.25], [1086, 167.25], [1270, 236.25], [1546, 305.25], [1638, 236.25]]
      const ruler = (gm) => ({ l: rect(gm.line), h: gm.hair.map(rect), t: gm.ticks.filter((e) => op(e) > 0).map((e) => mid(rect(e))) })
      const INK = 'rgb(230,237,243)', INK2 = 'rgb(168,179,191)'
      const fills = (r) => bd.rows[r].parts.map((p) => p.el.getAttribute('fill')).join(' ')

      /* the cut on act5: the first frame is S8's last */
      await seek(S, 0)
      push(0, 'frame 0: miniature 1 at 0.33 (call 124), sixteen rows x 1180 to 1562.8, y 138.5 to 296.9: the ghost on C and the line on F sharp', `${f1(...rowsBox())} ${op(line.beads[0].ghost)} ${op(line.beads[0].chromeG)} ${op(ch.lines.Fs.g)}`, '1180.0, 1562.8, 138.5, 296.9 1 0 1')
      push(0, '... miniature 2 (ten rows y 323 to 422, call 124), the keys, every row of the card at full; the board not open; no kicker', `${f1(rowsBox(P9.m2)[2], rowsBox(P9.m2)[3])} ${op(P9.keys.g)} ${[...Object.values(P9.rowEls).map((r) => op(r.el)), op(P9.row3.g), op(P9.row4b.g)].join(' ')} ${op(bd.g)} ${Number(P9.kicker.layer.div.style.opacity)}`, '323.0, 422.0 1 1 1 1 1 1 1 1 1 1 1 0 0')
      push(0, '... the hosts at Small: Merc x 36 to 164, Tavi x 1756 to 1884, y 686 to 840', f1(P9.boxes.merc.x0, P9.boxes.merc.x1, P9.boxes.tavi.x0, P9.boxes.tavi.x1, P9.boxes.merc.y0, P9.boxes.merc.y1), '36.4, 163.6, 1756.4, 1883.6, 686.4, 840.0')

      /* 9a */
      await seek(S, A.ACT + 0.25)
      push(A.ACT + 0.25, '9a: by act5 + 0.2 the card\'s words hidden; its miniatures\' lines and its keys at 10 %, their rows at 25 % (LEAD-ANSWERS 114)', `${[...Object.values(P9.rowEls).map((r) => op(r.el)), op(P9.row3.g), op(P9.row4b.g)].reduce((a, b) => Math.max(a, b), 0)} ${op(line.g)} ${op(ch.lines.Fs.g)} ${op(P9.m2.lines.C.g)} ${op(P9.m2.lines.copy.g)} ${op(P9.keys.g)} ${[ch, P9.m2].map((c) => [...c.units.querySelectorAll('.rows > g')].map(op).reduce((a, b) => Math.max(a, b), 0)).join(' ')}`, '0 0.1 0.1 0.1 0.1 0.1 0.25 0.25')
      await seek(S, A.CARD_IN + 1.0)
      push(A.CARD_IN + 1.0, '... the card "05 Names for the distances" in, no wider than 1680 px', `${P9.card.numEl.textContent} ${P9.card.titleEl.textContent} ${op(P9.card.g)} ${P9.card.g.getBoundingClientRect().width.toFixed(0)}`, '05 Names for the distances 1 <= 1680', { pass: op(P9.card.g) === 1 && P9.card.g.getBoundingClientRect().width <= 1680 })

      {
        const idx = (arr, base) => arr.map((on, i) => (on ? i + base : 0)).filter(Boolean).join(' ') || 'none'
        push(1.2, '... LEAD-ANSWERS 121: what the card\'s swept ink box cuts to 0 under the card (stretches numbered from 1, beads from 1)', Object.entries(P9.cuts).map(([k, c]) => `${k}: stretches ${idx(c.segs, 1)}, beads ${idx(c.beads, 1)}`).join('; '), 'see the scene', { pass: true })
      }
      // LEAD-ANSWERS 121: every stroke of the drawing (world and hud; the room's layers and the card itself left out)
      // whose geometry, half its stroke wide, touches the card's ink (its number's and title's boxes, L.measure, on
      // screen as the card stands then) stands at 0; each stroke's level is its alpha times its luma over the ground's
      {
        const lum = (c) => { const m = /rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)/.exec(c); return m ? 0.2126 * m[1] + 0.7152 * m[2] + 0.0722 * m[3] : 0 }
        const G = lum('rgb(13, 17, 23)')
        const SKIP = '.layer.back, .layer.far, .layer.under, .layer.floor-layer, .layer.near, .layer.top, .layer.vignette, .chapter-card-layer, defs, clipPath, mask'
        for (const t of [0.4, 1.2, 2.0]) {
          await seek(S, t)
          const boxes = [P9.card.numEl, P9.card.titleEl].map((e) => ink(e))
          const hit = (x, y, w) => boxes.some((b) => x >= b.x0 - w && x <= b.x1 + w && y >= b.y0 - w && y <= b.y1 + w)
          let nU = 0, hiU = 0, nO = 0, hiO = 0
          for (const el of document.querySelectorAll(`#${S}-scene path, #${S}-scene line, #${S}-scene polyline, #${S}-scene circle, #${S}-scene ellipse, #${S}-scene rect`)) {
            if (el.closest(SKIP)) continue
            const cs = getComputedStyle(el)
            const stroked = cs.stroke && cs.stroke !== 'none' && parseFloat(cs.strokeWidth) > 0
            const disc = el.tagName === 'circle' && cs.fill && cs.fill !== 'none'      // a bead: a filled circle (its paint a gradient, taken as chrome)
            if (!stroked && !disc) continue
            const M = el.getScreenCTM()
            if (!M) continue
            const sc = Math.hypot(M.a, M.b), w = disc ? Number(el.getAttribute('r')) * sc : (parseFloat(cs.strokeWidth) * sc) / 2
            let pts = []
            const len = el.tagName === 'rect' || disc ? 0 : el.getTotalLength()
            if (disc) pts.push([Number(el.getAttribute('cx') || 0), Number(el.getAttribute('cy') || 0)])
            else if (el.tagName === 'rect') { const r = el.getBBox(); for (let j = 0; j <= 40; j++) { const u = j / 40; pts.push([r.x + u * r.width, r.y], [r.x + u * r.width, r.y + r.height], [r.x, r.y + u * r.height], [r.x + r.width, r.y + u * r.height]) } }
            else if (len > 0) for (let d = 0; d <= len; d += Math.max(0.5, 2 / sc)) { const p = el.getPointAtLength(d); pts.push([p.x, p.y]) }
            else continue
            pts = pts.map(([x, y]) => [M.a * x + M.c * y + M.e, M.b * x + M.d * y + M.f])
            const paint = (c) => (/url/.test(c) ? lum('rgb(195, 204, 214)') : lum(c))
            const lvl = PL.effA(el) * (disc ? Number(cs.fillOpacity) * Math.max(0, paint(cs.fill) - G) : Number(cs.strokeOpacity) * Math.max(0, paint(cs.stroke) - G))
            if (pts.some(([x, y]) => hit(x, y, w))) { nU++; hiU = Math.max(hiU, lvl) } else if (lvl > 0.5) { nO++; hiO = Math.max(hiO, lvl) }
          }
          push(t, `... at ${t.toFixed(1)} s, LEAD-ANSWERS 121: the strokes under the card's ink (number and title), and their highest level over the ground; the strokes elsewhere still painted, and theirs`, `${nU} at ${hiU.toFixed(1)}; ${nO} at ${hiO.toFixed(1)}`, 'under: 0.0', { pass: hiU < 0.5 })
        }
      }

      /* 9b: the chart at P5a */
      await seek(S, A.CARD_OUT + 0.4)
      const rowsA1 = [...ch.units.querySelectorAll('.rows > g')].map(op).reduce((a, b) => Math.max(a, b), 0)
      push(A.CARD_OUT + 0.4, '9b (call 126): miniature 1 comes back from dim under the card\'s exit, linear, 294.70 to 296.40: at 295.10 its line on C and its rows (alphas); the moved line still dim; the card gone', f1(op(line.g), rowsA1, op(ch.lines.Fs.g), op(P9.card.g)), '0.3, 0.4, 0.1, 0.0', { pass: near(op(line.g), 0.312, 0.005) && near(rowsA1, 0.426, 0.005) && near(op(ch.lines.Fs.g), 0.1, 0.005) && op(P9.card.g) < 0.01 })
      const tG = A.GROW + A.GROW_D
      await seek(S, tG + 0.05)
      push(tG, '9b: grown into P5a (120 px lower, call 124): the line on C (350, 677.75) to (1454, 436.25): worst centre error (px); r 23', `${worst(centres(), P5A).toFixed(2)} ${centres()[0][2].toFixed(1)}`, '0.00 23.0')
      push(tG, '... ten rows x 120 to 1730, y 350 to 695; the line at full chrome; the moved line, miniature 2 and the keys gone; the card out', `${f1(...rowsBox())} ${op(line.g)} ${op(line.beads[0].chromeG)} ${op(line.beads[0].ghost)} ${op(ch.lines.Fs.g)} ${op(P9.m2.g)} ${op(P9.keys.g)} ${op(P9.card.g)}`, '120.0, 1730.0, 350.0, 695.0 1 1 0 0 0 0 0')
      const kk = ink(P9.kicker.el)
      push(tG, '... the kicker "05 · NAMES FOR THE DISTANCES" at (120, 110)', `${P9.kicker.el.textContent} ${f1(kk.sx, kk.base)}`, '05 · NAMES FOR THE DISTANCES 120.0, 110.0')

      /* 9c, 9d: the ruler, its ladder, the name */
      await seek(S, A.INTERVAL + 0.3)
      push(A.INTERVAL + 0.3, '9c: on "interval" the leap\'s stretch (bead 2 to bead 3) lights to ink, 9.2 px wide; the other five not', `${line.segs.map((s2) => op(s2.ink)).join(' ')} ${(line.segs[1].ink.getAttribute('stroke-width') * 1.15).toFixed(1)}`, '0 1 0 0 0 0 9.2')
      await seek(S, A.INCLUDED + 0.15)
      push(A.INCLUDED + 0.15, '... on "included." the leap\'s lower note at the peak of its pulse (1.2), the upper 0.25 s behind it', `${scaleOf(line.beads[1].g)} ${scaleOf(line.beads[2].g)}`, '1.2000 1')
      await seek(S, A.UP + 0.3)
      const rr = rect(P9.rulerRun)
      const rrW = [P9.cam.inv(rr[0], rr[2], A.UP + 0.3), P9.cam.inv(rr[1], rr[3], A.UP + 0.3)]        // in the push (141): read in F0's pixels
      push(A.UP + 0.3, '... on "up" a light runs up the ruler (at x 308, between the C row and the G row, under the lines; F0 px, the camera in its push)', `${op(P9.rulerRun)} ${((rrW[0][0] + rrW[1][0]) / 2).toFixed(1)} ${rrW[0][1] > 436 && rrW[1][1] < 678}`, '1 308.0 true')
      await seek(S, A.RISE - 0.05)        // LEAD-ANSWERS 141: P5a's layout read at F0, after the pull and before the rise
      const r5 = ruler(P9.gm5)
      push(A.RISE - 0.05, '9c: the ruler at x 308 from the C row (677.75) to the G row (436.25), 2 px; seven ticks at the row lines (660.5 to 453.5)', `${f1(cx(r5.l), r5.l[3], r5.l[2], getComputedStyle(P9.gm5.line).strokeWidth.replace('px', '') * 1.15)}; ${r5.t.length}: ${f1(r5.t[0], r5.t[6])}`, '308.0, 677.8, 436.3, 2.0; 7: 660.5, 453.5', { pass: near(cx(r5.l), 308, 0.5) && near(r5.l[3], 677.75, 0.5) && near(r5.l[2], 436.25, 0.5) && r5.t.length === 7 && near(r5.t[0], 660.5, 0.5) && near(r5.t[6], 453.5, 0.5) })
      push(A.RISE - 0.05, '... its hairlines: from its foot to bead 2\'s left edge (x 511), behind bead 1; from its top to bead 3\'s left edge (x 695)', `${f1(r5.h[0][0], r5.h[0][1], mid(r5.h[0]), r5.h[1][1], mid(r5.h[1]))} ${(P9.gm5.g.compareDocumentPosition(line.g) & Node.DOCUMENT_POSITION_FOLLOWING) ? 'under the lines' : 'over the lines'}`, '308.0, 511.0, 677.8, 695.0, 436.3 under the lines')
      const want5 = [['C', 271, 677.75, 225], ['D', 182, 608.75, 136], ['E', 271, 539.75, 225], ['F', 182, 505.25, 136], ['G', 271, 436.25, 225]]
      const half = (L.METRICS.outfit600.cap * 48) / 2
      const ld = P9.ld5.items.map((it) => ({ l: ink(it.letter), c: ink(it.count) }))
      push(A.RISE - 0.05, '... the ladder C D E F G, 48 px: C E G centred x 271 and D F x 182, each baseline half a capital under its row; counts 1 to 5 centred 46 px left: worst error (px)', `${P9.ld5.items.map((it) => it.letter.textContent + it.count.textContent).join(' ')} ${Math.max(...ld.map((d, i) => Math.max(Math.abs(d.l.cx - want5[i][1]), Math.abs(d.l.base - want5[i][2] - half), Math.abs(d.c.cx - want5[i][3]), Math.abs(d.c.base - want5[i][2] - half)))).toFixed(2)} ${ld[0].l.size}`, 'C1 D2 E3 F4 G5 0.00 48', { pass: Math.max(...ld.map((d, i) => Math.max(Math.abs(d.l.cx - want5[i][1]), Math.abs(d.l.base - want5[i][2] - half), Math.abs(d.c.cx - want5[i][3]), Math.abs(d.c.base - want5[i][2] - half)))) < 1 })
      push(A.RISE - 0.05, '... the outermost count starts at x 122 (inside the margin, x 120); "G" ends at x 290, 18 px left of the ruler', f1(Math.min(...ld.map((d) => d.c.x0)), ld[4].l.x1), '121.8, 289.7', { pass: Math.min(...ld.map((d) => d.c.x0)) >= 120 && near(ld[4].l.x1, 289.7, 1.5) })
      const p57 = ink(P9.p57.el), la = [P9.lab5, P9.lab7].map((l) => ink(l.el))
      push(A.RISE - 0.05, '9d: "P5 · 7" right-aligned x 282, baseline 403, 48 px; "5 letters: a fifth" x 980 baseline 530, "7 semitones: perfect" baseline 590 (40 px; P5a 120 px lower)', f1(p57.ex, p57.base, p57.size, la[0].sx, la[0].base, la[1].base, la[0].size), '282, 403.3, 48, 980, 530, 590, 40', { pass: near(p57.ex, 282, 1) && near(p57.base, 403.25, 1) && near(la[0].sx, 980, 1) && near(la[0].base, 530, 1) && near(la[1].base, 590, 1) })
      push(A.RISE - 0.05, '... the ruler\'s seven cells settled back to its ticks (call 124: they light on "Seven" and settle about 1 s after the last); every letter lit to ink, every count ink-2', `${P9.gm5.rows.map(op).join(' ')} ${[...new Set(P9.ld5.items.map((it) => it.letter.getAttribute('fill')))].join(' ')} ${[...new Set(P9.ld5.items.map((it) => it.count.getAttribute('fill')))].join(' ')}`, `0 0 0 0 0 0 0 ${INK} ${INK2}`)
      await seek(S, A.LADDER5 + 0.5)
      push(A.LADDER5 + 0.5, '... on "C" the ladder lands dim: every letter and count ink-2', [...new Set(P9.ld5.items.flatMap((it) => [it.letter.getAttribute('fill'), it.count.getAttribute('fill')]))].join(' '), INK2)
      await seek(S, A.SAID5[2] + 0.2)
      const lum = (c) => { const m = /rgb\((\d+),(\d+),(\d+)\)/.exec(c.replace(/\s/g, '')); return m ? +m[1] : parseInt(c.slice(1, 3), 16) }
      push(A.SAID5[2] + 0.2, '... each lights with its count as it is said, through a moment of white (its count flashes and stays ink-2, call 124): 0.2 s into "E," C and D at ink, E past ink toward white, F and G still ink-2 (red channel of each letter; ink 230, ink-2 168)', P9.ld5.items.map((it) => lum(it.letter.getAttribute('fill'))).join(' '), '230 230 over 230 168 168', { pass: (() => { const v = P9.ld5.items.map((it) => lum(it.letter.getAttribute('fill'))); return v[0] === 230 && v[1] === 230 && v[2] > 230 && v[3] === 168 && v[4] === 168 && [0, 1, 3, 4].every((i) => lum(P9.ld5.items[i].count.getAttribute('fill')) === 168) })() })
      await seek(S, A.FIFTH_W - 0.02)
      push(A.FIFTH_W - 0.02, '... "5 letters:" at ink, "a fifth" at ink-2 until he says it', `${P9.lab5.el.getAttribute('fill')} ${P9.lab5b.getAttribute('fill')}`, `#e6edf3 ${INK2}`)
      await seek(S, A.FIFTH_W + 0.31)
      push(A.FIFTH_W + 0.31, '... then at ink', P9.lab5b.getAttribute('fill'), INK)
      await seek(S, A.SOUNDS + 0.15)
      push(A.SOUNDS + 0.15, '9e: on "sounds" the leap\'s lower bead at the peak of its pulse (1.2), the upper 0.25 s behind it; no label scales', `${scaleOf(line.beads[1].g)} ${scaleOf(line.beads[2].g)}`, '1.2000 1')

      /* LEAD-ANSWERS 141 (item 3): the push into the C-to-G bracket over b27 and b28, the pull back over o12 */
      {
        const tB = P9.PUSH9 + P9.PUSH9_D, tO = P9.PULL9 + P9.PULL9_D, sB = P9.cam.state(tB), sO = P9.cam.state(tO)
        push(tB, '141, 148: the push starts on b27\'s "letters" (148: the first word from "counting" on that keeps it to 16.0 s or less) and lands on F-bracket, 1.3 about world (122, 640), at b28\'s end (s, ox, oy; s after "letters", its length)', `${f1(sB.s, sB.ox, sB.oy)}; ${f1(P9.PUSH9 - L.word(S, 'b27', 'letters'), P9.PUSH9_D)}`, '1.3, -36.6, -192.0; 0.0, <= 16.0', { pass: near(sB.s, 1.3, 1e-6) && near(sB.ox, -36.6, 1e-3) && near(sB.oy, -192, 1e-3) && near(tB, L.at(S, 'b28', 'end'), 1e-6) && near(P9.PUSH9, L.word(S, 'b27', 'letters'), 1e-6) && P9.PUSH9_D <= 16.0 && L.at(S, 'b28', 'end') - L.word(S, 'b27', 'counting') > 16.0 })
        push(tO, '... the pull runs over o12 and lands on F0 before the rise on "By" (s; s before it)', `${f1(sO.s, sO.ox, sO.oy)}; ${(A.RISE - tO).toFixed(2)}`, '1.0, 0.0, 0.0; >= 0.1', { pass: sO.s === 1 && sO.ox === 0 && sO.oy === 0 && A.RISE - tO >= 0.1 })
        const spd = (t0, t1) => [[0, 0], [1920, 0], [0, 1080], [1920, 1080]].map(([x, y]) => ((P9.F_BR.s - 1) * Math.hypot(x - 122, y - 640)) / (t1 - t0))     // as S8's row for F-swap: (s - 1) times the corner's distance from the held point
        push(tB, '... the frame\'s corners travel over the push and over the pull (px a second: top left, top right, bottom left, bottom right)', `${spd(P9.PUSH9, tB).map((v) => v.toFixed(1)).join(' ')} | ${spd(P9.PULL9, tO).map((v) => v.toFixed(1)).join(' ')}`, 'push each over 8.5 (148) | pull each over 8', { pass: spd(P9.PUSH9, tB).every((v) => v > 8.5) && spd(P9.PULL9, tO).every((v) => v > 8) })
        await seek(S, tB - 0.02)
        const lay = Object.fromEntries(['back', 'far', 'under', 'near', 'floor-layer'].map((n) => [n, document.querySelector(`#${S}-scene .layer.${n}`).style.transform]))
        const lA = (n) => parseFloat(lay[n].slice(7))
        push(tB, '... the layers part at the turn\'s rates (132): at F-bracket the glows 1.045, the staves 1.15, the bokeh and dust 1.48, the floor 1.45 about its horizon (y 840 holds)', `${f1(lA('back'), lA('far'), lA('under'), lA('near'), lA('floor-layer'))} ${(lA('floor-layer') * 840 + parseFloat(lay['floor-layer'].split(',')[5])).toFixed(1)}`, '1.0, 1.1, 1.5, 1.5, 1.4 840.0', { pass: near(lA('back'), 1.045, 2e-3) && near(lA('far'), 1.15, 2e-3) && near(lA('near'), 1.48, 2e-3) && near(lA('floor-layer'), 1.45, 2e-3) })
        const ldB = P9.ld5.items.map((it) => ink(it.count)), l7 = ink(P9.lab7.el), l5 = ink(P9.lab5.el)
        push(tB, '... at F-bracket every word inside the margins (x 120 to 1800): the outermost count from x, "7 semitones: perfect" to x', f1(Math.min(...ldB.map((d) => d.x0)), Math.max(l5.x1, l7.x1)), '>= 120, <= 1800', { pass: Math.min(...ldB.map((d) => d.x0)) >= 120 && Math.max(l5.x1, l7.x1) <= 1800 })
        push(tB, '... the ladder\'s layer without the will-change hint all scene (its raster follows the scale; seek order), and its type laid out for the scale (dx)', `${P9.ride.div.style.willChange} ${P9.ld5.items[0].letter.getAttribute('dx')}`, 'auto 0.0013000')
      }

      /* 9f, 9g: the rise and the board */
      await seek(S, A.OPEN)
      push(A.OPEN, '9f: as the board starts to open the C row\'s beads and the ladder\'s "C" are above its top edge (y 535): their feet', f1(centres()[0][1] + 23, ink(P9.ld5.items[0].letter).y1), '< 533 (the outline\'s outer edge)', { pass: centres()[0][1] + 23 < 533 && ink(P9.ld5.items[0].letter).y1 < 533 })
      const tR = A.RISE + A.RISE_D
      await seek(S, A.HEADING + 0.5)
      push(tR, '... risen 200 px to P5b (call 124): rows y 150 to 495; the line on C 200 higher (worst centre error); the ladder, "P5 · 7" and the two labels with it (baselines)', `${f1(rowsBox()[2], rowsBox()[3])} ${worst(centres(), P5A.map(([x, y]) => [x, y - 200])).toFixed(2)} ${[ink(P9.ld5.items[0].letter).base - half, ink(P9.p57.el).base, ink(P9.lab5.el).base, ink(P9.lab7.el).base].map((v) => v.toFixed(2)).join(' ')}`, '150.0, 495.0 0.00 477.75 203.25 330.00 390.00')
      const pn = rect(bd.panel.g || bd.g.querySelector('rect')), hd = ink(bd.heading.el)
      const prect = [...bd.g.querySelectorAll('rect')].map(rect).sort((a, b) => (b[1] - b[0]) * (b[3] - b[2]) - (a[1] - a[0]) * (a[3] - a[2]))[0]
      push(A.HEADING + 0.5, '... the board\'s panel x 270 to 1650, y 535 to 787 (its 2 px outline outside); its heading x 300 to 829, baseline 571, Outfit 500 30', `${f1(prect[0], prect[1], prect[2], prect[3])}; ${f1(hd.sx, hd.x1, hd.base, hd.size)} ${getComputedStyle(bd.heading.el).fontWeight}`, '269 to 1651, 534 to 788 (the stroke\'s centre line); 300, 829, 571, 30 500', { pass: near(prect[0], 269, 1.5) && near(prect[1], 1651, 1.5) && near(prect[2], 534, 1.5) && near(prect[3], 788, 1.5) && near(hd.sx, 300, 1) && near(hd.x1, 829.1, 3) && near(hd.base, 571, 1) })
      const row = (r) => bd.rows[r].parts.map((p) => ink(p.el))
      const r1 = row(0)
      push(A.HEADING + 0.5, '... row 1 at baseline 631, 48 px: the name from x 410, the label from x 800, the tune from x 980 to x 1405', `${bd.rows[0].parts.map((p) => p.el.textContent).join(' | ')}: ${f1(r1[0].base, r1[0].size, r1[0].sx, r1[1].sx, r1[2].sx, r1[2].x1)}`, 'Perfect fifth | P5 · 7 | “twin-kle, twin-kle”: 631, 48, 410, 800, 980, 1405', { pass: near(r1[0].base, 631, 1) && near(r1[0].sx, 410, 1) && near(r1[1].sx, 800, 1) && near(r1[2].sx, 980, 1) && near(r1[2].x1, 1404.6, 5) })
      const fg = bd.rows[0].fig, fb = fg.beads.map((b) => cen(b.c)), frs = [...fg.g.querySelectorAll('rect')].map(rect), fr = [frs[0][0], frs[0][1], frs[0][2], frs[frs.length - 1][3]]
      push(A.HEADING + 0.5, '... its figure drawn 1.1 times about its top edge (call 124: the kit\'s x 300 to 380, y 591 to 639, so x 296 to 384, y 591 to 643.8): two beads r 8.8, the lower on baseline - 3 (628, so 631.7), the upper 7 semitones higher at 26 px an octave (612.8, so 615.0), joined by their line', `${f1(fr[0], fr[1], fr[2], fr[3], fb[0][1], fb[1][1], fb[0][2])} ${fg.g.querySelectorAll('line').length}`, '296.0, 384.0, 591.0, 643.8, 631.7, 615.0, 8.8 1')
      const stem = rect(bd.stem)
      push(A.HEADING + 0.5, '... the stem at x 308 from the ruler\'s foot (477.75) to the board\'s top edge (535), 1.5 px', [cx(stem), stem[2], stem[3]].map((v) => v.toFixed(2)).join(' '), '308.00 477.75 535.00')
      await seek(S, A.ROW1 + 0.3)
      push(A.ROW1 + 0.3, '... row 1 lands on "know." at ink-2, the heading half a second behind it; the board opens over the 0.35 s before it (s)', `${fills(0)} ${op(bd.rows[0].g)} ${op(bd.heading.el)}; ${(A.HEADING - A.ROW1).toFixed(2)} ${(A.ROW1 - A.OPEN).toFixed(2)}`, `${INK2} ${INK2} ${INK2} 1 0; 0.50 0.35`, { pass: fills(0) === `${INK2} ${INK2} ${INK2}` && op(bd.rows[0].g) === 1 && op(bd.heading.el) === 0 && A.HEADING - A.ROW1 >= 0.4 && A.ROW1 - A.OPEN >= 0.349 })
      await seek(S, A.HEADING + 0.3)
      push(A.HEADING + 0.5, '... "P5 · 7" has not travelled: it stands on its ruler (right end x 282), 80 px up with the chart', [ink(P9.p57.el).ex, ink(P9.p57.el).base].map((v) => v.toFixed(2)).join(' '), '282.00 203.25')
      await seek(S, A.TUNE1 + 0.35)
      push(A.TUNE1 + 0.35, '... on "perfect" the row\'s name lights, on "Twinkle," its tune; the label not yet', fills(0), `${INK} ${INK2} ${INK}`)
      await seek(S, A.fifth2[0][0] + 0.3)
      push(A.fifth2[0][0] + 0.3, '9g: C sung: the chart\'s second bead and the figure\'s lower bead blue together; the third and the upper not', `${op(line.beads[1].halo)} ${op(fg.beads[0].halo)} ${op(line.beads[2].halo)} ${op(fg.beads[1].halo)}`, '1 1 0 0')
      await seek(S, A.fifth2[1][0] + 0.3)
      push(A.fifth2[1][0] + 0.3, '... G sung: the third bead and the upper; the row all ink', `${op(line.beads[2].halo)} ${op(fg.beads[1].halo)} | ${fills(0)}`, `1 1 | ${INK} ${INK} ${INK}`)

      /* 9h to 9k: the second tune */
      await seek(S, A.DIFFERENT + 0.15)
      const wqp = ink(bd.waitQ.el)
      push(A.DIFFERENT + 0.15, '9h: on "different" the waiting "?" at the peak of its pulse (1.2 about its left baseline): its top stands px under row 1\'s name', `${scaleOf(bd.waitQ.el)} ${(wqp.y0 - ink(bd.rows[0].parts[0].el).y1).toFixed(1)}`, '1.2000 >= 12', { pass: scaleOf(bd.waitQ.el) === '1.2000' && wqp.y0 - ink(bd.rows[0].parts[0].el).y1 >= 12 })
      await seek(S, A.WAIT2 + 0.4)
      const wq = ink(bd.waitQ.el)
      push(A.WAIT2 + 0.4, '9h: the two labels gone; row 2 waits: a "?" at x 410, baseline 695, 48 px, ink, and a figure with both beads, empty (call 126: chrome rings, no fill, no line)', `${op(P9.lab5.el)} ${op(P9.lab7.el)} | ${f1(wq.sx, wq.base, wq.size)} ${bd.waitQ.el.getAttribute('fill')} ${op(bd.waitFig.g)} ${bd.waitFig.beads.map((b) => `${op(b.c)}/${b.c.getAttribute('fill')}`).join(' ')} ${bd.waitFig.g.querySelectorAll('line').length}`, '0 0 | 410.0, 695.0, 48.0 #e6edf3 1 1/none 1/none 0')
      await seek(S, A.CLEAR + A.CLEAR_D + 0.02)
      push(A.CLEAR + A.CLEAR_D, '... the line on C, the ruler, its ladder, its label and the stem gone: empty rows', `${op(line.g)} ${op(P9.gm5.g)} ${op(P9.ld5.g)} ${op(P9.p57.el)} ${op(bd.stem)}`, '0 0 0 0 0')
      await seek(S, A.QA + A.QA_D / 2)
      const aq = ink(P9.ask.el), rc = cen(P9.ring.g)
      push(A.QA + 0.75, '9j: "wider or narrower than a fifth?" x 900 to 1458, baseline 420, 40 px; its ring at (1498, 406), half round (the kit pass\'s r 24)', `${f1(aq.sx, aq.x1, aq.base, aq.size, rc[0], rc[1])} ${P9.ring.g.querySelectorAll('circle')[1].getAttribute('stroke-dasharray')}`, '900, 1458, 420, 40, 1498, 406 0.5000 1', { pass: near(aq.sx, 900, 1) && near(aq.x1, 1458.3, 3) && near(aq.base, 420, 1) && near(rc[0], 1498.3) && near(rc[1], 405.9, 1) })
      push(A.QA + 0.75, '9i: the second tune\'s eight beads at HANDOFFS\' places, (350, 477.75) to (1638, 236.25): worst centre error (px); no bead lit in the pause; no title', `${worst(centres(auld), AULD_B).toFixed(2)} ${Math.max(...auld.beads.map((b) => op(b.halo)))} ${op(P9.auldName.el)}`, '0.00 0 0')
      for (const i of [0, 2, 7]) {
        await seek(S, A.auldOn[i][0] + 0.2)
        push(A.auldOn[i][0] + 0.2, `... auld, 0.2 s into note ${i + 1}: its bead lit blue, full, and in; the beads after it not yet drawn`, `${op(auld.beads[i].halo).toFixed(2)} ${op(auld.beads[i].g)} ${Math.max(0, ...auld.beads.slice(i + 1).map((b) => op(b.g)))}`, '1.00 1 0', { pass: op(auld.beads[i].halo) === 1 && op(auld.beads[i].g) === 1 && Math.max(0, ...auld.beads.slice(i + 2).map((b) => op(b.g))) === 0 })
      }
      await seek(S, A.NARROWER + 0.06)
      push(A.NARROWER + 0.06, '9k: the "?" gives way to her guess in place: mid-switch one is drawn, never both (alphas of the "?" and of "narrower?")', `${op(bd.waitQ.el)} ${op(bd.guess.g)}`, '0.5 0')
      await seek(S, A.NARROWER + 0.6)
      const gs = ink(bd.guess.label.el), gu = rect(bd.guess.line)
      push(A.NARROWER + 0.6, '... "narrower?" x 410 to 639, baseline 695, 48 px, ink-2, its dashed underline 12 px under (y 707)', `${f1(gs.sx, gs.x1, gs.base, gs.size, mid(gu))} ${bd.guess.label.el.getAttribute('fill')}`, `410, 639, 695, 48, 707 ${INK2}`, { pass: near(gs.sx, 410, 1) && near(gs.x1, 638.5, 3) && near(gs.base, 695, 1) && near(mid(gu), 707, 0.5) })

      /* 9l: the fourth */
      await seek(S, A.OPENS + 0.3)
      push(A.OPENS + 0.3, '9l: on "opens" the second tune\'s opening stretch (C to F) lights to ink; the other six not', auld.segs.map((s2) => op(s2.ink)).join(' '), '1 0 0 0 0 0 0')
      // LEAD-ANSWERS 148 (item 4): the five rows' lights finish by FILL2 - 0.1, so they are read there (the count's own
      // 1 s hold then settles them back, 124 item 1, which on this clock starts 0.07 s before "perfect")
      await seek(S, A.FILL2 - 0.1)
      const rows4 = P9.gm4.rows.map(op).join(' ')
      await seek(S, A.FILL2 - 0.05)
      const r4 = ruler(P9.gm4), an = ink(P9.auldName.el), l45 = ink(P9.lab45.el)
      push(A.FILL2 - 0.05, '9l: her word checked on "Yes." (ink); the question gone; "“Auld Lang Syne”" serif italic 48, x 900, baseline 400; "4 letters · 5 semitones" 36 px, baseline 452', `${bd.guess.label.el.getAttribute('fill')} ${op(P9.ask.el)} ${f1(an.sx, an.base, an.size, l45.sx, l45.base, l45.size)}`, `${INK} 0 900.0, 400.0, 48.0, 900.0, 452.0, 36.0`)
      push(A.FILL2 - 0.05, '... the ruler again at x 308 from the C row (477.75) to the F row (305.25); hairlines to bead 1\'s left edge (x 327) and bead 2\'s (x 511); five ticks; its five rows lit (at FILL2 - 0.1, 148); the stem back', `${[cx(r4.l), r4.l[3], r4.l[2], r4.h[0][1], r4.h[1][1]].map((v) => v.toFixed(2)).join(' ')}; ${r4.t.length}; ${rows4}; ${op(bd.stem)}`, '308.00 477.75 305.25 327.00 511.00; 5; 1 1 1 1 1; 1')
      const want4 = [['C', 271, 477.75], ['D', 182, 408.75], ['E', 271, 339.75], ['F', 182, 305.25]]
      const l4 = P9.ld4.items.map((it) => ({ l: ink(it.letter), c: ink(it.count) }))
      push(A.FILL2 - 0.05, '... its ladder C D E F with counts 1 to 4, lit: worst error against x 271 and 182 and each row (px)', `${P9.ld4.items.map((it) => it.letter.textContent + it.count.textContent).join(' ')} ${Math.max(...l4.map((d, i) => Math.max(Math.abs(d.l.cx - want4[i][1]), Math.abs(d.l.base - want4[i][2] - half), Math.abs(d.c.cx - want4[i][1] + 46)))).toFixed(2)} ${[...new Set(P9.ld4.items.map((it) => it.letter.getAttribute('fill')))].join(' ')}`, `C1 D2 E3 F4 0.00 ${INK}`, { pass: Math.max(...l4.map((d, i) => Math.max(Math.abs(d.l.cx - want4[i][1]), Math.abs(d.l.base - want4[i][2] - half), Math.abs(d.c.cx - want4[i][1] + 46)))) < 1 })
      await seek(S, A.P45 + 0.5)
      const r2 = row(1), p45 = ink(P9.p45.el)
      push(A.P45 + 0.5, '... on "perfect" the waiting row fills, baseline 695: "Perfect fourth" x 410, "P4 · 5" x 800, "“Should auld”" x 980; her guess gone; on "fourth." "P4 · 5" on the ruler, right-aligned x 282, baseline 272', `${bd.rows[1].parts.map((p) => p.el.textContent).join(' | ')}: ${f1(r2[0].base, r2[0].sx, r2[1].sx, r2[2].sx)} ${op(bd.guess.g)} ${p45.ex.toFixed(2)} ${p45.base.toFixed(2)}`, 'Perfect fourth | P4 · 5 | “Should auld”: 695.0, 410.0, 800.0, 980.0 0 282.00 272.25')
      push(A.P45 + 0.5, '... row 2 filled and "P4 · 5" land this far apart (s)', A.P45 - A.FILL2, '>= 0.4', { pass: A.P45 - A.FILL2 >= 0.4 })

      /* 9m: side by side, set in the sound's quiet */
      await seek(S, A.fourth[1][0] + 0.3)
      push(A.fourth[1][0] + 0.3, '9m: by the fourth\'s F the tune\'s other six beads, its name, its ladder and its label are gone; the pair, the ruler and "P4 · 5" stay; F lit with the figure\'s upper bead; row 2 all ink', `${Math.max(...auld.beads.slice(2).map((b) => op(b.g)))} ${op(P9.auldName.el)} ${op(P9.ld4.g)} ${op(P9.lab45.el)} | ${op(auld.beads[0].g)} ${op(auld.beads[1].g)} ${op(P9.gm4.g)} ${op(P9.p45.el)} | ${op(auld.beads[1].halo)} ${op(bd.rows[1].fig.beads[1].halo)} | ${fills(1)}`, `0 0 0 0 | 1 1 1 1 | 1 1 | ${INK} ${INK} ${INK}`)
      push(A.PAIR5, '... the fifth\'s pair lands in the sound\'s own quiet: after the F ends, before the next C (s)', f1(A.PAIR5 - A.fourth[1][1], A.fifth[0][0] - (A.PAIR5 + 0.2)), '0.0, 0.4', { pass: A.PAIR5 - A.fourth[1][1] >= 0 && A.fifth[0][0] - (A.PAIR5 + 0.2) >= 0.3 })
      await seek(S, A.G5 + 1.0)
      const f5 = centres(fifth), gp = ruler(P9.gmP), p5b = ink(P9.p57b.el), lv = rect(P9.level), wd = ink(P9.wider.el), p45m = ink(P9.p45.el), f4 = centres(auld)
      push(A.G5 + 1.0, '... at P5m (call 124: 1.5 times P5b about the two pairs, s 1.725): the fourth\'s C (371.0, 465) and F (647.0, 206.25), the fifth\'s C (923.0, 465) and G (1199.0, 102.75), r 34.5; its measure at x 923 from the C bead\'s top (430.5) to the G row, a hairline on to the G bead (x 1164.5)', [f4[0][0], f4[0][1], f4[1][0], f4[1][1], f5[0][0], f5[0][1], f5[1][0], f5[1][1], f5[0][2], cx(gp.l), gp.l[3], gp.l[2], gp.h[0][1]].map((v) => v.toFixed(2)).join(' '), '371.01 465.00 647.01 206.25 923.01 465.00 1199.01 102.75 34.50 923.01 430.50 102.75 1164.51', { pass: near(f4[0][0], 371.01, 0.5) && near(f4[1][1], 206.25, 0.5) && near(f5[0][0], 923.01, 0.5) && near(f5[1][0], 1199.01, 0.5) && near(f5[1][1], 102.75, 0.5) && near(f5[0][2], 34.5, 0.3) && near(cx(gp.l), 923.01, 0.6) && near(gp.l[3], 430.5, 0.6) && near(gp.h[0][1], 1164.51, 0.6) })
      push(A.G5 + 1.0, '... "P4 · 5" right-aligned x 282, baseline 173.25; "P5 · 7" x 1250.5, baseline 119.75, 48 px; "the fifth: a tone wider" right of it from x 1391.3, the same baseline, 36 px; the level line at y 206.25 from the F bead\'s right edge (x 681.5) to the fifth\'s measure (x 923); no bracket', [p45m.ex, p45m.base, p5b.sx, p5b.base, p5b.size, wd.sx, wd.base, wd.size, lv[0], lv[1], mid(lv)].map((v) => v.toFixed(2)).join(' '), '282.00 173.25 1250.51 119.75 48.00 1391.31 119.75 36.00 681.51 923.01 206.25', { pass: near(p45m.ex, 282, 1) && near(p45m.base, 173.25, 0.5) && near(p5b.sx, 1250.51, 1) && near(p5b.base, 119.75, 0.5) && near(wd.sx, 1391.31, 1.5) && near(wd.base, 119.75, 0.5) && near(lv[0], 681.51, 1) && near(lv[1], 923.01, 1) && near(mid(lv), 206.25, 0.5) })
      push(A.G5 + 1.0, '... on the G both pairs count in step (call 124): the fourth\'s five cells and the fifth\'s seven all lit; "the fifth: a tone wider" in', `${P9.gm4.rows.map(op).join(' ')} | ${P9.gmP.rows.map(op).join(' ')} ${op(P9.wider.el)}`, '1 1 1 1 1 | 1 1 1 1 1 1 1 1')
      push(A.G5, '... the label then stands to the move (s; the board: 2.4)', A.MOVE_C - A.G5, '>= 2.0', { pass: A.MOVE_C - A.G5 >= 2.0 })

      /* 9n: the octave */
      const tC = A.MOVE_C + A.MOVE_C_D
      await seek(S, A.A_NAMES + 0.5)
      push(tC, '9n: at P5c thirteen rows x 380 to 1660, y 110 to 500; the comparison gone', `${f1(...rowsBox())} ${Math.max(op(auld.g), op(fifth.g), op(P9.gm4.g), op(P9.gmP.g), op(P9.p45.el), op(P9.p57b.el), op(P9.wider.el), op(bd.stem), op(P9.level))}`, '380.0, 1660.0, 110.0, 500.0 0')
      await seek(S, A.OCT_IN - 0.1)
      const cmpA = Math.max(op(fifth.g), op(P9.gmP.g), op(P9.gm4.g)), ocA0 = op(oct.g)
      await seek(S, A.OCT_IN + 0.1)
      const oc1 = centres(oct)[0]
      push(A.OCT_IN + 0.1, '9n (call 126): the comparison leaves over the move (347.90 to 348.28, linear: its alpha 0.1 s before), the octave from "octave:" (348.28), as the move lands: its line\'s alpha before; A3\'s alpha 0.1 s in, and its foot over the board\'s outline (533, px)', f1(cmpA, ocA0, op(oct.beads[0].g), 533 - (oc1[1] + oc1[2])), '0.3, 0.0, 0.5, >= 12', { pass: near(cmpA, 0.263, 0.01) && ocA0 === 0 && near(op(oct.beads[0].g), 0.5, 0.01) && 533 - (oc1[1] + oc1[2]) >= 12 })
      await seek(S, A.A_NAMES + 0.5)
      const oc = centres(oct), go = ruler(P9.gmO), a3 = ink(P9.a3.el), a4 = ink(P9.a4.el)
      push(A.A_NAMES + 0.5, '... A3 at (940, 485) and A4 at (1100, 125), r 20, no line between; the measure at x 940 from y 465 to 125, twelve rows lit, a hairline on to A4 (x 1080)', `${f1(oc[0][0], oc[0][1], oc[1][0], oc[1][1], oc[0][2])} ${oct.segs[0].chrome.getAttribute('d') || '-'} ${f1(cx(go.l), go.l[3], go.l[2], go.h[0][1])} ${P9.gmO.rows.filter((r) => op(r) === 1).length}`, '940.0, 485.0, 1100.0, 125.0, 20.0 - 940.0, 465.0, 125.0, 1080.0 12')
      push(A.A_NAMES + 0.5, '... A3\'s bead ends at y 505, 28 px over the board\'s outline (533); "A3 · Merc" right-aligned x 896, baseline 498; "A4 · Tavi" x 1144, baseline 138 (36 px)', f1(oc[0][1] + 20, a3.ex, a3.base, a4.sx, a4.base, a3.size), '505.0, 896.0, 498.0, 1144.0, 138.0, 36.0')
      const r3 = row(2)
      push(A.A_NAMES + 0.5, '... row 3 at baseline 759: "Octave" x 410, "P8 · 12" x 800, "Lesson 1’s two As" x 980; rows 21 px apart', `${bd.rows[2].parts.map((p) => p.el.textContent).join(' | ')}: ${f1(r3[0].base, r3[0].sx, r3[1].sx, r3[2].sx)}`, 'Octave | P8 · 12 | Lesson 1’s two As: 759.0, 410.0, 800.0, 980.0')
      const tH = A.OCT + 0.7
      await seek(S, tH + 0.02)
      push(tH, '... the hosts grown in place to Corners over 0.7 s from the octave\'s draw: Merc x 30 to 190, Tavi x 1720 to 1880, y 648 to 840', f1(P9.boxes.merc.x0, P9.boxes.merc.x1, P9.boxes.tavi.x0, P9.boxes.tavi.x1, P9.boxes.merc.y0, P9.boxes.merc.y1), '30.5, 189.5, 1720.5, 1879.5, 648.0, 840.0')
      await seek(S, A.octOn[0][0] + 0.3)
      push(A.octOn[0][0] + 0.3, '... Merc\'s A: the lower bead blue, with the figure\'s lower bead; the upper not', `${op(oct.beads[0].halo)} ${oct.beads[0].halo.getAttribute('fill')} ${op(bd.rows[2].fig.beads[0].halo)} ${op(oct.beads[1].halo)}`, '1 #58a6ff 1 0')
      await seek(S, A.octOn[1][0] + 0.3)
      push(A.octOn[1][0] + 0.3, '... Tavi\'s A: the upper bead orange, with the figure\'s upper bead; the row all ink', `${op(oct.beads[1].halo)} ${oct.beads[1].halo.getAttribute('fill')} ${bd.rows[2].fig.beads[1].halo.getAttribute('fill')} ${op(bd.rows[2].fig.beads[1].halo)} | ${fills(2)}`, `1 #ff7448 #ff7448 1 | ${INK} ${INK} ${INK}`)

      /* the cut on sing: the last frame, as HANDOFFS § The cuts S9 to S10 gives it */
      await seek(S, A.D)
      push(A.D, 'last frame (the cut on sing): P5c, thirteen rows; the octave\'s pair chrome (no bead lit), its measure and two labels; the board open with three rows, every part ink, no figure lit, no stem', `${f1(...rowsBox())} | ${Math.max(...oct.beads.map((b) => op(b.halo)))} ${op(P9.gmO.g)} ${op(P9.a3.el)} ${op(P9.a4.el)} | ${[0, 1, 2].map((r) => op(bd.rows[r].g)).join(' ')} ${[...new Set([0, 1, 2].flatMap((r) => bd.rows[r].parts.map((p) => p.el.getAttribute('fill'))))].join(' ')} ${Math.max(...[0, 1, 2].flatMap((r) => bd.rows[r].fig.beads.map((b) => op(b.halo))))} ${op(bd.stem)} ${op(bd.waitFig.g)}`, `380.0, 1660.0, 110.0, 500.0 | 0 1 1 1 | 1 1 1 ${INK} 0 0 0`)
      {
        // the cut on sing against the board's still of it (python3 -I tools/board-geom.py --dump 9n, HANDOFFS § The cuts S9 to S10)
        const oc = centres(oct), a3 = ink(P9.a3.el), a4 = ink(P9.a4.el)
        const prect = [...bd.g.querySelectorAll('rect')].map(rect).sort((a, b) => (b[1] - b[0]) * (b[3] - b[2]) - (a[1] - a[0]) * (a[3] - a[2]))[0]
        const rr = [0, 1, 2].map((r) => bd.rows[r].parts.map((p) => ink(p.el)))
        const got = [oc[0][0], oc[0][1], oc[1][0], oc[1][1], a3.ex, a3.base, a4.sx, a4.base, prect[0], prect[1], prect[2], prect[3], ...rr.map((r) => r[0].base), ...rr[2].map((p) => p.sx)]
        const want = [940, 485, 1100, 125, 896, 498, 1144, 138, 269, 1651, 534, 788, 631, 695, 759, 410, 800, 980]
        push(A.D, '... against the board\'s 9n still: the two As (940, 485) and (1100, 125); "A3 · Merc" ends x 896, baseline 498; "A4 · Tavi" x 1144, baseline 138; the board 269 to 1651, 534 to 788 (its outline\'s centre line); the rows\' baselines 631, 695, 759; row 3\'s parts from x 410, 800, 980: the worst error (px)', Math.max(...got.map((g, j) => Math.abs(g - want[j]))).toFixed(2), '<= 2', { pass: got.every((g, j) => Math.abs(g - want[j]) <= 2) })
      }
      push(A.D, '... the hosts at Corners; nothing else on screen (the question, the ruler, the ladders, the names, the kicker: alphas)', `${f1(P9.boxes.merc.x0, P9.boxes.tavi.x1)} ${Math.max(op(P9.ask.el), op(P9.gm5.g), op(P9.gm4.g), op(P9.ld5.g), op(P9.ld4.g), op(P9.auldName.el), Number(P9.kicker.layer.div.style.opacity), op(line.g), op(auld.g))}`, '30.5, 1879.5 0')
      const order = [['kicker', A.O11], ['ladder 5', A.LADDER5], ['5 letters', A.FIVE_L], ['7 semitones', A.SEVEN], ['P5 · 7', A.P57], ['row 1', A.ROW1], ['heading', A.HEADING], ['row 2 waiting', A.WAIT2], ['the question', A.WIDER], ['narrower?', A.NARROWER], ['Auld Lang Syne', A.NAME_A], ['ladder 4', A.LADDER4], ['4 letters', A.FIVE_S], ['row 2 filled', A.FILL2], ['P4 · 5', A.P45], ['the fifth\'s pair', A.PAIR5], ['a tone wider', A.G5], ['row 3', A.ROW3], ['A3 and A4', A.A_NAMES]]
      const gaps = order.slice(1).map((o, i) => [o[1] - order[i][1], order[i][0] + ' to ' + o[0]]).sort((a, b) => a[0] - b[0])
      push(0, 'the landings, in order, never under 0.4 s apart: the closest pair', `${gaps[0][0].toFixed(2)} s (${gaps[0][1]})`, '>= 0.40', { pass: gaps[0][0] >= 0.4 })
      return rows
    },
  }
})()
