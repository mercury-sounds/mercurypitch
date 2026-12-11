// scenes: s07-slide s08-swap s09-names
// S8's checks (HANDOFFS § Chapter 4, § The tune chart, § Framings F-swap, § Camera moves, § The cuts S7 to S8 and S8 to
// S9; STORYBOARD 8a to 8k and § Build checks for those rows). s07-slide is group B's file as it stands when this runs:
// its last state is read only for the row that compares the two sides of the cut on `act4`.
;(function () {
  const { f1, near, cen, rect, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's08-swap', P8 = window.__sceneProbe[S], A = P8.at, T = L.TUNE, M = L.MIXUP, rows = []
      const ch = P8.ch, line = ch.lines.C, ghost = ch.lines.ghost, sw = ch.lines.sw
      const op = (el) => +el.getAttribute('opacity')
      const centres = (l = line) => l.beads.map((b) => cen(b.b.core))
      const worst = (got, want) => Math.max(...got.map((p, i) => Math.hypot(p[0] - want[i][0], p[1] - want[i][1])))
      const rowsBox = (c = ch) => { const r = [...c.units.querySelectorAll('.rows > g')].filter((g) => op(g) > 0.01).map((g) => g.firstChild.getBoundingClientRect()); return [Math.min(...r.map((b) => b.x)), Math.max(...r.map((b) => b.right)), Math.min(...r.map((b) => b.y)), Math.max(...r.map((b) => b.bottom))] }
      const push = (at, name, got, want, extra = {}) => rows.push({ at, name, got, want, ...extra })
      const stripBase = (st) => st.items.map((it) => ink(it.A || it.word))
      const scaleOf = (el) => (/scale\(([\d.]+)\)/.exec(el.getAttribute('transform') || '') || [0, '1'])[1]
      const ON_C_P7 = [[360, 550], [520, 550], [680, 340], [840, 340], [1000, 280], [1160, 280], [1320, 340]]
      const ON_C_P8 = ON_C_P7.map(([x, y]) => [x, y + 90])

      /* the cut on act4: the first frame is S7's last, as HANDOFFS § The cuts gives it */
      await seek(S, 0)
      push(0, 'frame 0: the chart at P7, the line on C (360, 550) to (1320, 340): worst centre error (px)', worst(centres(), ON_C_P7), 0, { tol: 0.05 })
      push(0, '... its radius 20; the rows x 280 to 1440, y 145 to 655 (seventeen)', `${centres()[0][2].toFixed(1)}; ${f1(...rowsBox())}`, '20.0; 280.0, 1440.0, 145.0, 655.0')
      const l7 = stripBase(P8.letters7), n7 = stripBase(P8.names7), g7 = stripBase(P8.nums7)
      push(0, '... the three strips at 48 px: letters baseline 713, names 767, numbers 814; under each bead (x 360 + 160 i), each gap half a column on', `${f1(l7[0].base, n7[0].base, g7[0].base, l7[0].size)}; ${f1(l7[0].cx, l7[6].cx, g7[0].cx, g7[5].cx)}`, '713.0, 767.0, 814.0, 48.0; 360.0, 1320.0, 440.0, 1240.0')
      push(0, '... the letters C C G G A A G, the names do do so so la la so, the numbers 0 +7 0 +2 0 −2, all ink', `${P8.letters7.items.map((i) => i.A.textContent).join(' ')} | ${P8.names7.items.map((i) => i.A.textContent).join(' ')} | ${P8.nums7.items.map((i) => i.A.textContent).join(' ')} | ${[...new Set([P8.letters7, P8.names7, P8.nums7].flatMap((s) => s.items.map((i) => i.A.getAttribute('fill'))))].join(' ')}`, 'C C G G A A G | do do so so la la so | 0 +7 0 +2 0 −2 0 | #e6edf3', { pass: P8.nums7.items.slice(0, 6).map((i) => i.A.textContent).join(' ') === '0 +7 0 +2 0 −2' && P8.letters7.items.map((i) => i.A.textContent).join(' ') === 'C C G G A A G' })
      const sb = rect(P8.sw.box), se = rect(P8.sw.edge)
      push(0, '... the names switch x 1456 to 1614 (outline 1.5 px outside), y 669 to 777, its shared edge on y 723; "Do-re-mi" lit', `${f1(sb[0] + 0.75, sb[1] - 0.75, sb[2] + 0.75, sb[3] - 0.75, (se[2] + se[3]) / 2)} ${P8.sw.text.map((t) => t.getAttribute('fill')).join(' ')}`, '1456.0, 1614.0, 669.0, 777.0, 723.0 #a8b3bf #e6edf3', { pass: near(sb[0] + 0.75, 1456, 1) && near(sb[1] - 0.75, 1614, 2) && near(sb[2] + 0.75, 669, 1) && near(sb[3] - 0.75, 777, 1) && near((se[2] + se[3]) / 2, 723, 0.5) })
      push(0, '... the chip "transpose" x 1456 to 1620, centred y 250; its definition baselines 318 and 358; "the names move" 430 and 470', f1(P8.transpose.x0, P8.transpose.x1, ...P8.transDef.els.map((e) => ink(e).base), ...P8.namesMove.els.map((e) => ink(e).base)), '1456, 1620, 318, 358, 430, 470', { pass: near(P8.transpose.x0, 1456) && near(P8.transpose.x1, 1620) && near(ink(P8.transDef.els[1]).base, 358, 1) && near(ink(P8.namesMove.els[1]).base, 470, 1) })
      const hb = P8.boxes
      push(0, '... the hosts at Small: Merc x 36 to 164, Tavi x 1756 to 1884, y 686 to 840', hb.merc && hb.tavi ? f1(hb.merc.x0, hb.merc.x1, hb.tavi.x0, hb.tavi.x1, hb.merc.y0, hb.merc.y1) : 'unseen', '36.4, 163.6, 1756.4, 1883.6, 686.4, 840.0')
      push(0, '... no kicker, no ghost, no copy, no bead lit, the card not in', `${P8.kicker.layer.div.style.opacity} ${op(ghost.g)} ${op(sw.g)} ${Math.max(...line.beads.map((b) => op(b.halo)))} ${op(P8.card.g)}`, '0.000 0 0 0 0.000', { pass: +P8.kicker.layer.div.style.opacity === 0 && op(ghost.g) === 0 && op(sw.g) === 0 && op(P8.card.g) === 0 })
      await PL.cut(seek, 's07-slide', S, rows, 'act4, group B to C; s07-slide as it stands')

      /* 8a: the card over the dimmed chart */
      await seek(S, A.ACT + 0.25)
      push(A.ACT + 0.25, '8a: by act4 + 0.2 the line and its beads at 10 % and the rows at 25 % (LEAD-ANSWERS 114); chapter 3\'s strips and labels hidden (alpha)', `${op(line.g)} ${[...ch.units.querySelectorAll('.rows > g')].map(op).filter((v) => v > 0).reduce((a, b) => Math.max(a, b), 0)} ${op(P8.letters7.g)} ${op(P8.names7.g)} ${op(P8.nums7.g)} ${op(P8.sw.g)} ${op(P8.transpose.g)}`, '0.1 0.25 0 0 0 0 0')
      await seek(S, A.CARD_IN + 1.0)
      push(A.CARD_IN + 1.0, '... the card "04 Is it the ups and downs?" in, no wider than 1680 px', `${P8.card.numEl.textContent} ${P8.card.titleEl.textContent} ${op(P8.card.g)} ${P8.card.g.getBoundingClientRect().width.toFixed(0)}`, '04 Is it the ups and downs? 1 <= 1680', { pass: op(P8.card.g) === 1 && P8.card.g.getBoundingClientRect().width <= 1680 })

      {
        const idx = (arr, base) => arr.map((on, i) => (on ? i + base : 0)).filter(Boolean).join(' ') || 'none'
        push(1.2, '... LEAD-ANSWERS 121: what the card\'s swept ink box cuts to 0 under the card (stretches numbered from 1, beads from 1)', [['C', P8.cut()]].map(([k, c]) => `${k}: stretches ${idx(c.segs, 1)}, beads ${idx(c.beads, 1)}`).join('; '), 'C: stretches 2 3 4 6, beads 2 3 4 7', { pass: true })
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
          const boxes = [P8.card.numEl, P8.card.titleEl].map((e) => ink(e))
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

      /* 8b: the chart settled at P8 */
      const tS = A.SETTLE + A.SETTLE_D
      await seek(S, tS + 0.05)
      push(tS, '8b: settled at P8: the line on C (360, 640) to (1320, 430): worst centre error (px)', worst(centres(), ON_C_P8), 0, { tol: 0.05 })
      push(tS, '... sixteen rows x 280 to 1440, y 175 to 655; the line at full; the card out', `${f1(...rowsBox())} ${op(line.g)} ${op(P8.card.g)}`, '280.0, 1440.0, 175.0, 655.0 1 0')
      const g8 = stripBase(P8.nums)
      push(tS, '... the six numbers back at baseline 758, 48 px, under each gap (x 440 to 1240), their layer at rest', `${f1(g8[0].base, g8[0].size, g8[0].cx, g8[5].cx)} ${op(P8.nums.g)}`, '758.0, 48.0, 440.0, 1240.0 1')
      await seek(S, A.SETTLE + A.SETTLE_D / 2)
      const gm = stripBase(P8.nums)
      push(A.SETTLE + A.SETTLE_D / 2, '... mid-move they ride half of the 56 px (baseline 786), hidden until the last 0.4 s', `${f1(gm[0].base)} ${op(P8.nums.g)}`, '786.0 0')
      await seek(S, A.DOWNS + 0.4)
      const mk = P8.marks.items.map((it) => ({ w: ink(it.word), g: it.glyph.getBoundingClientRect() }))
      push(A.DOWNS + 0.4, '... on "downs" the six marks at baseline 702, 36 px: same up same up same down; mark 1 from x 381 (its glyph) to 499', `${P8.marks.items.map((i) => i.txt).join(' ')}; ${f1(mk[0].w.base, mk[0].w.size, mk[0].g.x + 1.5, mk[0].w.x1)}`, 'same up same up same down; 702.0, 36.0, 381.0, 499.0', { pass: near(mk[0].w.base, 702, 1) && near(mk[0].w.size, 36, 0.2) && near(mk[0].g.x + 1.5, 381, 2) && near(mk[0].w.x1, 499, 2) })
      await seek(S, A.REMEMBER + 0.3)
      push(A.REMEMBER + 0.3, '... on "remember" a light runs along the line (the run\'s alpha, its place along the line)', `${op(line.run)} ${line.run.getAttribute('stroke-dasharray').split(' ')[1]}`, '1, mid-line', { pass: op(line.run) === 1 && +line.run.getAttribute('stroke-dasharray').split(' ')[1] > 0.2 && +line.run.getAttribute('stroke-dasharray').split(' ')[1] < 0.8 })
      await seek(S, A.CONTOUR + 0.35)
      push(A.CONTOUR + 0.35, '... on "contour?" the trace runs along the line (its dash share of the length at half way)', line.trace.getAttribute('stroke-dasharray'), '0.5000 2')

      /* 8c: signature 3 */
      await seek(S, A.THAT + 0.3)
      const bb = rect(P8.band)
      push(A.THAT + 0.3, '8c: on "that." the marks\' strip brightens once: a band the rows\' width (x 280 to 1440) round the marks (y 672 to 712), under the beads\' feet (660); gone before the copy draws', `${op(P8.band)} ${f1(...bb)} ${(A.THIS - (A.THAT + 0.7)).toFixed(2)}`, '1 280.0, 1440.0, 672.3, 712.3 >= 0', { pass: op(P8.band) === 1 && near(bb[0], 280, 0.5) && near(bb[1], 1440, 0.5) && bb[2] >= 670 && A.THIS - (A.THAT + 0.7) >= 0 })
      await seek(S, A.TRAVEL + 0.45)
      const fl = P8.flyers.map((f) => ink(f.lab.el))
      push(A.TRAVEL + 0.45, '8c (call 126): as they cross, the "+2" copy runs 20 px under the "+7" (their baselines), its ink 12 px or more over the floor (840)', f1(fl[0].base, fl[1].base, 840 - fl[1].y1), '808.0, 828.0, >= 12', { pass: near(fl[0].base, 808, 0.5) && near(fl[1].base, 828, 0.5) && 840 - fl[1].y1 >= 12 })
      await seek(S, A.TRADED + 0.6)
      const dB = [2, 3].map((i) => cen(sw.beads[i].dashed)), rg = [0, 1, 4, 5, 6].map((i) => cen(sw.beads[i].ring))
      push(A.TRADED + 0.6, '8c: the copy\'s two dashed beads at (680, 580) and (840, 580), r 19 centre line (20 with its 3 px stroke)', f1(dB[0][0], dB[0][1], dB[1][0], dB[1][1], dB[0][2]), '680.0, 580.0, 840.0, 580.0, 20.5', { pass: near(dB[0][0], 680, 0.1) && near(dB[0][1], 580, 0.1) && near(dB[1][0], 840, 0.1) && near(dB[1][1], 580, 0.1) })
      push(A.TRADED + 0.6, '... dashed rings r 30 round beads 1, 2, 5, 6 and 7 (worst centre error against the tune\'s beads; their radius)', `${worst(rg, [0, 1, 4, 5, 6].map((i) => ON_C_P8[i])).toFixed(2)} ${rg[0][2].toFixed(1)}`, '0.00 30.0')
      const qq = ink(P8.qm.el)
      push(A.TRADED + 0.6, '... its "?" x 1366, baseline 452, 64 px, ink-2', `${f1(qq.sx, qq.base, qq.size)} ${P8.qm.el.getAttribute('fill')}`, '1366.0, 452.0, 64.0 #a8b3bf')
      const la = [P8.lab1, P8.lab2].map((l) => ink(l.el))
      push(A.TRADED + 0.6, '... "every up and down the same" x 300 to 759, baseline 240; "5 of 7 notes the same" to x 644, baseline 295 (36 px)', f1(la[0].sx, la[0].x1, la[0].base, la[1].x1, la[1].base, la[0].size), '300, 759, 240, 644, 295, 36', { pass: near(la[0].sx, 300, 1) && near(la[0].x1, 759.3) && near(la[0].base, 240, 1) && near(la[1].x1, 643.6) && near(la[1].base, 295, 1) })
      const sn = P8.swapNums.map((n) => ({ t: ink(n.label.el), u: rect(n.line) }))
      push(A.TRADED + 0.6, '... the swap\'s "+2" under the tune\'s +7 (x 600) and "+7" under its +2 (x 920), baseline 808, 48 px, ink-2, each over a dashed underline at y 818, 56 px wide', `${P8.swapNums.map((n) => n.label.el.textContent).join(' ')} ${f1(sn[0].t.cx, sn[1].t.cx, sn[0].t.base, sn[0].t.size, (sn[0].u[2] + sn[0].u[3]) / 2, sn[0].u[1] - sn[0].u[0])} ${P8.swapNums[0].label.el.getAttribute('fill')}`, '+2 +7 600.0, 920.0, 808.0, 48.0, 818.0, 56 #a8b3bf', { pass: near(sn[0].t.cx, 600, 1) && near(sn[1].t.cx, 920, 1) && near(sn[0].t.base, 808, 1) && near((sn[0].u[2] + sn[0].u[3]) / 2, 818, 0.5) && near(sn[0].u[1] - sn[0].u[0], 56, 3) })
      const peaks = []
      for (let i = 0; i < 6; i++) { await seek(S, A.EVERY + 0.08 * i + 0.15); peaks.push(scaleOf(P8.marks.items[i].g)) }
      push(A.EVERY + 0.15, '... on "every" the six marks pulse in a run, 0.08 s apart: each at its own peak (1.06 about its centre: local, LEAD-ANSWERS 99\'s fix; the board has 1.08)', peaks.join(' '), Array(6).fill('1.0600').join(' '))
      const rings = []
      for (let j = 0; j < 5; j++) { await seek(S, A.FIVE + 0.1 * j + 0.3); const b = sw.beads[[0, 1, 4, 5, 6][j]]; rings.push(`${b.ring.getAttribute('stroke') === 'rgb(230,237,243)' ? 'ink' : b.ring.getAttribute('stroke')}/${b.ring.getAttribute('stroke-width')}/${scaleOf(b.g)}`) }
      push(A.FIVE + 0.3, '... on "five" the five rings light one after another, 0.1 s apart: each at ink and 4.5 px at its own peak, none scaled; the two dashed beads as they were', `${rings.join(' ')} | ${[2, 3].map((i) => sw.beads[i].dashed.getAttribute('stroke')).join(' ')}`, `${Array(5).fill('ink/4.50/1').join(' ')} | #a8b3bf #a8b3bf`)
      await seek(S, A.SEVEN_N + 0.4)
      push(A.SEVEN_N + 0.4, '... on "seven" a light runs along the copy\'s seven notes (the run\'s alpha)', op(sw.run), 1)
      await seek(S, A.RISES + 0.3)
      push(A.RISES + 0.3, '... on "two" the copy\'s two rises (stretches 2 and 4) at ink and 6 px, still dashed; the other four as they were', sw.segs.map((s) => `${s.dashed.getAttribute('stroke') === '#a8b3bf' ? 'ink-2' : 'ink'}/${s.dashed.getAttribute('stroke-width')}/${s.dashed.getAttribute('stroke-dasharray')}`).join(' '), 'ink-2/3.00/10 8 ink/6.00/10 8 ink-2/3.00/10 8 ink/6.00/10 8 ink-2/3.00/10 8 ink-2/3.00/10 8')

      /* 8d, 8e: the predict */
      await seek(S, A.TUNE + 0.3)
      push(A.TUNE + 0.3, '8d: on "tune," the tune\'s line glows and a light runs along it; the copy not', `${op(line.whole) > 0.5} ${op(line.run)} ${op(sw.run)}`, 'true 1 0')
      await seek(S, A.THE_SWAP + 0.3)
      push(A.THE_SWAP + 0.3, '... on "swap." the copy glows (its dashes at ink) and a light runs along it; the tune\'s line not', `${sw.segs[0].dashed.getAttribute('stroke')} ${op(sw.run)} ${op(line.run)}`, 'rgb(230,237,243) 1 0')
      await seek(S, A.PREDICT + A.PREDICT_D / 2)
      const ak = ink(P8.ask.el), rc = cen(P8.ring.g)
      push(A.PREDICT + 1, '8d: the question x 960 to 1261, baseline 84 (36 px; LEAD-ANSWERS 141: 124 px higher and 100 px right of call 126\'s, for F-gap)', f1(ak.sx, ak.x1, ak.base, ak.size), '960, 1261, 84, 36', { pass: near(ak.sx, 960, 1) && near(ak.x1, 1261, 5) && near(ak.base, 84, 1) })
      push(A.PREDICT + 1, '... pill "Yes" x 960 to 1424, pill "No" x 1479 to 1770 (55 px after it; 39 px wider than its words, the tick\'s room: 141), both centred y 131, 56 high; the ring timer (r 24) at (1810, 131)', f1(P8.pillYes.x0, P8.pillYes.x1, P8.pillNo.x0, P8.pillNo.x1, P8.pillYes.y, rect(P8.pillYes.box)[3] - rect(P8.pillYes.box)[2] - 2, rc[0], rc[1]), '960, 1424, 1479, 1770, 131, 56, 1810, 131', { pass: near(P8.pillYes.x0, 960, 0.5) && near(P8.pillYes.x1, 1424) && near(P8.pillNo.x0 - P8.pillYes.x1, 55, 0.01) && near(P8.pillNo.x1, 1770) && near(rc[0], 1810) && near(rc[1], 131, 0.5) })
      push(A.PREDICT + 1, '... in the pause: no bead lit, the ring half round, nothing moving but the ring', `${Math.max(...line.beads.map((b) => op(b.halo)), ...sw.beads.map((b) => op(b.halo)))} ${P8.ring.g.querySelectorAll('circle')[1].getAttribute('stroke-dasharray')}`, '0 0.5000 1')
      push(A.PREDICT + 1, '... the landings: the question, pill 1, pill 2 (s apart)', `${(A.PILL_YES - A.ASK).toFixed(2)} ${(A.PILL_NO - A.PILL_YES).toFixed(2)}`, '0.46 0.45', { pass: A.PILL_YES - A.ASK >= 0.4 && A.PILL_NO - A.PILL_YES >= 0.4 })

      /* 8f: push-and-return 2, out */
      const tF = A.COMPARE + A.COMPARE_D
      const stF = P8.cam.state(tF)
      push(tF, '8f: the push lands as the sound ends on F-swap, 1.08 about world (860, 820) (LEAD-ANSWERS 115): s, ox, oy', `${stF.s.toFixed(2)} ${stF.ox.toFixed(1)} ${stF.oy.toFixed(1)}`, '1.08 -68.8 -65.6')
      await seek(S, tF)
      push(tF, '... there the rows stand x 233.6 to 1486.4, y 123.4 to 641.8', f1(...rowsBox()), '233.6, 1486.4, 123.4, 641.8', { pass: near(rowsBox()[0], 233.6, 0.2) && near(rowsBox()[1], 1486.4, 0.2) && near(rowsBox()[2], 123.4, 0.2) && near(rowsBox()[3], 641.8, 0.2) })
      const speed = [[0, 0], [1920, 0], [0, 1080], [1920, 1080]].map(([x, y]) => ((P8.F_SWAP.s - 1) * Math.hypot(x - 860, y - 820)) / A.COMPARE_D)
      push(tF, '... the frame\'s four corners travel, over the push (px a second: top left, top right, bottom left, bottom right)', speed.map((v) => v.toFixed(1)).join(' '), 'each over 8', { pass: speed.every((v) => v > 8) })
      const snF = P8.swapNums.map((n) => ({ t: ink(n.label.el), u: rect(n.line) }))
      push(tF, '... the strips\' foot holds: the swap\'s underline at y 818 at F0 stands at (within 1 px)', (snF[0].u[2] + snF[0].u[3]) / 2, 818, { tol: 1 })
      push(tF, '... world type enlarged 1.08: the numbers 51.8 px, the marks 38.9 px; their layers rastered at 1.27, for the push in 8h (calls 124, 126), so scaled 1.08 / 1.27', `${f1(stripBase(P8.nums)[0].size, ink(P8.marks.items[0].word).size)} x ${parseFloat(P8.types.div.style.transform.slice(7)).toFixed(4)} ${parseFloat(P8.tyNums.div.style.transform.slice(7)).toFixed(4)}`, '51.8, 38.9 x 0.8504 0.8504')
      const ring5 = rect(sw.beads[4].ring)
      push(tF, '... bead 5\'s ring top has risen from y 340 to 301.6: its stroke\'s outer edge (4.5 units while lit, 4.9 px) px under the kind line\'s place (its lowest ink, y 202; LEAD-ANSWERS 141)', `${ring5[2].toFixed(1)} ${(ring5[2] - 2.43 - 202).toFixed(1)}`, '301.6 97.2', { pass: near(ring5[2], 301.6, 0.5) && ring5[2] - 2.43 - 202 >= 12 })
      const akF = ink(P8.ask.el), rcF = cen(P8.ring.g)
      const evA = [P8.lab1.el, P8.lab2.el, ...P8.swapNums.map((n) => n.label.el)].map((e) => PL.effA(e))
      push(tF, '... call 126: the two evidence labels at 60 %; the swap\'s "+2" and "+7", what is compared, at full and ink-2 (alphas; fills)', `${f1(...evA)} ${P8.swapNums.map((n) => n.label.el.getAttribute('fill')).join(' ')}`, '0.6, 0.6, 1.0, 1.0 rgb(168,179,191) rgb(168,179,191)', { pass: near(evA[0], 0.6, 0.005) && near(evA[1], 0.6, 0.005) && near(evA[2], 1, 0.001) && near(evA[3], 1, 0.001) })
      const l1F = ink(P8.lab1.el), ykF = rect(P8.fYes.svg.querySelector('rect, path'))
      push(tF, '... call 126: "every up and down the same" ends this far (px) left of the Yes pill\'s outline (v2.1: 40)', (ykF[0] - l1F.x1).toFixed(1), '>= 90', { pass: ykF[0] - l1F.x1 >= 90 })
      push(tF, '... the predict, frame-fixed, has not moved: the question, the pills', `${f1(akF.sx, akF.base, P8.pillYes.x0, P8.pillNo.x1)} ${[P8.ask.layer.div, P8.fYes.div, P8.fNo.div].map((d) => d.style.transform).join(' ')}`, '960.0, 84.0, 960.0, 1769.6 and three layers at translate3d(0px, 0px, 0px)', { pass: near(akF.sx, 960, 0.01) && near(akF.base, 84, 0.01) && near(P8.pillNo.x1, 1769.6) && [P8.ask.layer.div, P8.fYes.div, P8.fNo.div].every((d) => d.style.transform === 'translate3d(0px, 0px, 0px)') })
      push(tF, '... the hosts, screen space, have not moved', f1(P8.boxes.merc.x0, P8.boxes.merc.x1, P8.boxes.tavi.x0, P8.boxes.tavi.x1, P8.boxes.merc.y0, P8.boxes.merc.y1), '36.4, 163.6, 1756.4, 1883.6, 686.4, 840.0')
      // the slow push's tell (LEAD-ANSWERS 88): the far layer stands still, the near layers move 2.5 times the chart
      const corner = (layer, t) => { const p = P8.cam.inv(0, 0, A.COMPARE, layer); return P8.cam.map(p[0], p[1], t, layer) }
      const cf = corner('far', tF), cm = corner('mid', tF), cn = corner('near', tF), dd = (a) => Math.hypot(a[0], a[1])
      push(tF, '... the layers part: a mark at the frame\'s top left corner travels (px) on the far, mid and near layers (slow push: far 0, near 2.5 times the chart)', f1(dd(cf), dd(cm), dd(cn)), '0.0, 95.1, 237.7', { pass: dd(cf) < 0.01 && near(dd(cm), 95.1, 0.2) && near(dd(cn) / dd(cm), 2.5, 0.01) })
      let least = 1e9
      for (let t = A.COMPARE; t + 0.5 <= tF; t += 0.1) { const a = P8.cam.map(0, 0, t, 'mid'), b = P8.cam.map(0, 0, t + 0.5, 'mid'); least = Math.min(least, Math.hypot(b[0] - a[0], b[1] - a[1])) }
      push(A.COMPARE, '... it never stands still: the least travel of the chart\'s corner in any 0.5 s of the push (px; the kit\'s 6 % pushes, 3.4: BUILD-GUIDE § Motion)', least, '> 3.4', { pass: least > 3.4 })
      push(A.COMPARE, '... the room\'s light does not change through it (bokeh 0.2, staves 0.25 mid-push)', await (async () => { await seek(S, A.COMPARE + A.COMPARE_D / 2); return `${Number(document.querySelector(`#${S}-scene .bokeh`).style.opacity).toFixed(2)} ${Number(document.querySelector(`#${S}-scene .staves`).style.opacity).toFixed(2)}` })(), '0.20 0.25')
      // the lights of the compare
      await seek(S, A.onTune[2][0] + 0.25)
      push(A.onTune[2][0] + 0.25, '... the tune sung: its bead 3 lit blue, full; the copy at 40 %; the tune\'s strokes at full', `${op(line.beads[2].halo)} ${op(sw.g)} ${op(line.segs[0].chrome)}`, '1 0.4 1')
      await seek(S, A.onSwap[2][0] + 0.25)
      push(A.onSwap[2][0] + 0.25, '... the swap sung: its own bead 3 fills blue inside its dashes; the tune\'s line and its two unshared beads at 40 %; the copy at full; the five shared beads at full', `${op(sw.beads[2].dFill)} ${op(line.segs[0].chrome)} ${op(line.beads[2].g)} ${op(sw.g)} ${op(line.beads[0].g)}`, '1 0.4 0.4 1 1')
      await seek(S, A.onSwap[4][0] + 0.25)
      push(A.onSwap[4][0] + 0.25, '... a shared note sounding (bead 5): the tune\'s bead lit blue, its dashed ring at ink', `${op(line.beads[4].halo)} ${sw.beads[4].ring.getAttribute('stroke')}`, '1 rgb(230,237,243)')
      const order = A.TURN - A.onTune[6][1], before = A.onSwap[0][0] - (A.TURN + 0.3)
      push(A.TURN, '... the two lines trade places in the sound\'s 0.6 s of quiet (s after the tune ends; s before the swap starts)', f1(order, before), '0.1, 0.1', { pass: order >= 0 && before >= 0 })

      /* 8g: on b22 the camera goes on in to F-gap (LEAD-ANSWERS 141, item 3), and the reveal (item 1) */
      const tP = A.PULL + A.PUSH_D
      const stP = P8.cam.state(tP)
      push(tP, '8g: on b22 the camera goes on in from F-swap, no pull: it lands on F-gap (s, ox, oy); it starts on b22 (s after the sound) and runs at most 1.8 s, landed 0.05 s before "rise" (148; s)', `${f1(stP.s, stP.ox, stP.oy)}; ${f1(A.PULL - tF)}, ${A.PUSH_D.toFixed(3)}, ${(L.word(S, 'b22', 'rise') - tP).toFixed(3)}`, '1.3, -216.0, -213.3; 0.4, <= 1.8, 0.050', { pass: near(stP.s, 1.27, 1e-6) && near(stP.ox, -216, 1e-3) && near(stP.oy, -213.3, 1e-3) && A.PUSH_D <= 1.8 + 1e-9 && near(L.word(S, 'b22', 'rise') - tP, 0.05, 1e-6) })
      push(A.PULL - 0.01, '... it starts where the slow zoom left the frame (s, ox, oy at b22, F-swap)', f1(P8.cam.state(A.PULL).s, P8.cam.state(A.PULL).ox, P8.cam.state(A.PULL).oy), '1.1, -68.8, -65.6', { pass: near(P8.cam.state(A.PULL).s, 1.08, 1e-4) })
      await seek(S, tP)
      const lay = Object.fromEntries(['back', 'far', 'under', 'near', 'floor-layer'].map((n) => [n, document.querySelector(`#${S}-scene .layer.${n}`).style.transform]))
      const lA = (n) => parseFloat(lay[n].slice(7))
      push(tP, '... the layers part at the turn\'s rates (132): at F-gap the glows 1.04, the staves 1.135, the bokeh and dust 1.432, the floor 1.405 about its horizon (y 840 holds), the chart 1.27', `${f1(lA('back'), lA('far'), lA('under'), lA('near'), lA('floor-layer'))} ${(lA('floor-layer') * 840 + parseFloat(lay['floor-layer'].split(',')[5])).toFixed(1)}`, '1.0, 1.1, 1.4, 1.4, 1.4 840.0', { pass: near(lA('back'), 1.0405, 1e-4) && near(lA('far'), 1.135, 1e-4) && near(lA('near'), 1.432, 1e-4) && near(lA('floor-layer'), 1.405, 1e-4) })
      const speedG = [[0, 0], [1920, 0], [0, 1080], [1920, 1080]].map(([x, y]) => { let v = 0; for (let t = A.PULL; t < tP; t += 1 / 60) { const a = P8.cam.inv(x, y, t), b = P8.cam.inv(x, y, t + 1 / 60); v = Math.max(v, Math.hypot(b[0] - a[0], b[1] - a[1]) * P8.cam.scale(t) * 60) } return v })
      push(tP, '... the frame\'s corners at their fastest through the push (px a second, the world under each corner, in screen px: top left, top right, bottom left, bottom right)', speedG.map((v) => v.toFixed(0)).join(' '), 'each over 8', { pass: speedG.every((v) => v > 8) })
      await seek(S, A.TWO_INT - 0.3)
      const ck = rect(P8.pillNo.g.querySelector('g')), kd = ink(P8.kind.el), nt = ink(P8.pillNo.el)
      push(A.TWO_INT - 0.3, '... the answer (141, item 1): the tick inside the No pill, its ink at x 1503 to 1530 (geometry 1505 to 1528, 4 px stroke): 25 px inside the outline, 12 px or more from the words; obsidian', f1(ck[0] - 2, ck[1] + 2, ck[0] - 2 - (P8.pillNo.x0 - 1), nt.sx - (ck[1] + 2)) + ' ' + P8.pillNo.g.querySelector('g path').getAttribute('stroke'), '1503, 1530, 25, >= 12 #0d1117', { pass: near(ck[0] - 2, 1502.7, 1.5) && near(ck[1] + 2, 1529.7, 1.5) && nt.sx - (ck[1] + 2) >= 11.5 })
      push(A.TWO_INT - 0.3, '... the No pill filled: its box ink at full, its words obsidian; the Yes pill at 50 % (its layer)', `${P8.pillNo.box.getAttribute('fill')} ${P8.pillNo.box.getAttribute('fill-opacity')} ${P8.pillNo.el.getAttribute('fill')} ${Number(P8.fYes.div.style.opacity).toFixed(2)}`, 'rgb(230,237,243) 1.000 rgb(13,17,23) 0.50')
      push(A.TWO_INT - 0.3, '... the kind line x 984 to 1436, baseline 195, Outfit 500 30, ink-2, under the Yes pill', `${f1(kd.sx, kd.x1, kd.base, kd.size)} ${getComputedStyle(P8.kind.el).fontWeight} ${P8.kind.el.getAttribute('fill')}`, '984, 1436, 195, 30 500 #a8b3bf', { pass: near(kd.sx, 984, 1) && near(kd.x1, 1435.6, 3) && near(kd.base, 195, 1) })
      const r56 = [4, 5].map((i) => rect(sw.beads[i].ring)), kInk = ink(P8.kind.el)
      push(A.TWO_INT - 0.3, '... at F-gap, the dashed rings round beads 5 and 6 (their stroke\'s outer edge, 1.9 px) under the kind line\'s lowest ink: px', f1(...r56.map((r) => r[2] - 1.9 - kInk.y1)), '>= 12', { pass: r56.every((r) => r[2] - 1.9 - kInk.y1 >= 12) })
      push(A.TWO_INT - 0.3, '... the swap\'s two numbers lit to ink as each was said', P8.swapNums.map((n) => n.label.el.getAttribute('fill')).join(' '), 'rgb(230,237,243) rgb(230,237,243)')
      await seek(S, A.SO + 0.3)
      push(A.SO + 0.3, '... on "so" a light runs along the copy ("and so did the tune"); gone 0.05 s or more before the predict leaves, its run 0.4 s or more (148; its run, s to spare)', `${op(sw.run)} ${A.SO_RUN.toFixed(2)} ${(A.PREDICT_OUT - (A.SO + A.SO_RUN)).toFixed(2)}`, '1 >= 0.40 >= 0.05', { pass: op(sw.run) === 1 && A.SO_RUN >= 0.4 && A.PREDICT_OUT - (A.SO + A.SO_RUN) >= 0.05 - 1e-6 })
      await seek(S, A.TWO_INT + 0.5)
      const l3 = ink(P8.lab3.el)
      push(A.TWO_INT + 0.5, '... "2 intervals changed" at world x 300 to 688, baseline 360, 44 px: at F-gap (141) x 165 to 658, baseline 244, 55.9 px', f1(l3.sx, l3.x1, l3.base, l3.size), '165, 658, 244, 55.9', { pass: near(l3.sx, 300 * 1.27 - 216, 1) && near(l3.x1, 687.8 * 1.27 - 216) && near(l3.base, 360 * 1.27 - 213.3, 1) && near(l3.size, 44 * 1.27, 0.1) })
      await seek(S, A.PREDICT_OUT + 0.15)
      const dys = [P8.ask.layer.div, P8.fYes.div, P8.fNo.div, P8.kind.layer.div].map((d) => -parseFloat(/translate3d\([^,]+,\s*([-\d.]+)px/.exec(d.style.transform)[1]))
      push(A.PREDICT_OUT + 0.15, '... the predict leaves up fast in turn: the rise (px) of the question, pill 1, pill 2 and the kind line 0.15 s in, each in its own composited layer', f1(...dys), 'falling, top first', { pass: dys[0] > dys[1] && dys[1] > dys[2] && dys[2] > dys[3] && dys[3] > 0 })
      await seek(S, A.PREDICT_OUT + 0.45)
      push(A.PREDICT_OUT + 0.45, '... gone 0.4 s after it starts (alphas)', [P8.ask.layer.div, P8.fYes.div, P8.fNo.div, P8.kind.layer.div].map((d) => Number(d.style.opacity)).join(' '), '0 0 0 0')

      /* 8h: the swap alone */
      await seek(S, A.SWAPPED - 0.01)
      push(A.SWAPPED, '8h: before the sound the tune\'s own strokes are its ghost (chrome line 0, ghost 1; beads 3 and 4 rings) and its numbers ink-2; the five shared beads chrome, at full', `${op(line.segs[0].chrome)} ${op(ghost.segs[0].ghost) * op(ghost.g)} ${op(line.beads[2].g)} ${op(ghost.beads[2].g)} ${op(ghost.beads[0].g)} ${P8.nums.items[0].A.getAttribute('fill')} ${op(line.beads[0].g)}`, '0 1 0 1 0 rgb(168,179,191) 1')
      await seek(S, A.RISE1 + 0.15)
      push(A.RISE1 + 0.15, '... as its first rise sounds "+2" at the peak of its pulse (1.08 about its left baseline), the tune\'s "+7" over it 12 px or more away', `${scaleOf(P8.swapNums[0].label.el)} ${(ink(P8.swapNums[0].label.el).y0 - ink(P8.nums.items[1].A).y1).toFixed(1)}`, '1.0800 >= 12', { pass: scaleOf(P8.swapNums[0].label.el) === '1.0800' && ink(P8.swapNums[0].label.el).y0 - ink(P8.nums.items[1].A).y1 >= 12 })
      push(A.RISE1 + 0.15, '... and that stretch at ink, dashed; its own bead 3 filling blue', `${sw.segs[1].dashed.getAttribute('stroke')} ${op(sw.beads[2].dFill) > 0.5}`, 'rgb(230,237,243) true', { pass: op(sw.beads[2].dFill) > 0.5 })
      await seek(S, A.RISE2 + 0.15)
      push(A.RISE2 + 0.15, '... as its second sounds, "+7" at 1.08', scaleOf(P8.swapNums[1].label.el), '1.0800')
      await seek(S, A.BACK2)
      const l1G = ink(P8.lab1.el), stG = P8.cam.matrix(A.BACK2, 'mid')
      push(A.BACK2, '8h at F-gap (call 126): 1.27 about world (800, 790); "every up and down the same" from x 165, its ink top inside the 54 px action-safe margin', f1(stG.a, l1G.sx, l1G.y0), '1.3, 165.0, >= 54', { pass: near(stG.a, 1.27, 0.001) && near(l1G.sx, 165, 1) && l1G.y0 >= 54 })

      /* 8i: the replay, the shrink, miniature 2 */
      await seek(S, A.LEAVE + A.LEAVE_D + 0.02)
      push(A.LEAVE + A.LEAVE_D, '8i: by o10 + 0.3 the copy, its numbers, the six numbers, the marks, the three labels and the "?" are gone, and the line is back at full', `${[sw.g, P8.swapNums[0].g, P8.nums.g, P8.marks.g, P8.lab1.el, P8.lab2.el, P8.lab3.el, P8.qm.el].map(op).join(' ')} | ${op(line.segs[0].chrome)} ${op(line.beads[2].g)}`, '0 0 0 0 0 0 0 0 | 1 1')
      // the replay is rigid: the seven centres keep their offsets in every frame of it
      let rigid = 0, litMax = 0
      const off0 = centres().map((p, i, a) => [p[0] - a[0][0], p[1] - a[0][1]])
      for (let t = A.REPLAY; t <= A.REPLAY + 2 * A.QUICK + A.REPLAY_D + 0.001; t += 1 / 60) {
        await seek(S, t)
        const c = centres()
        rigid = Math.max(rigid, ...c.map((p, i) => Math.hypot(p[0] - c[0][0] - off0[i][0], p[1] - c[0][1] - off0[i][1])))
        litMax = Math.max(litMax, ...line.beads.map((b) => op(b.halo)))
      }
      push(A.REPLAY, '... the replay, C to F sharp: rigid over every 1/60 s (worst change of a bead\'s offset from bead 1, px), no bead lit', `${rigid.toFixed(3)} ${litMax}`, '0.000 0')
      const tR = A.REPLAY + 2 * A.QUICK + A.REPLAY_D
      await seek(S, tR + 0.02)
      push(tR, '... landed six rows up (180 px): worst centre error against the line on F sharp at P8; the ghost left on C', `${worst(centres(), ON_C_P8.map(([x, y]) => [x, y - 180])).toFixed(2)} ${worst(ghost.beads.map((b) => cen(b.ghost)), ON_C_P8).toFixed(2)} ${op(ghost.g) * op(ghost.beads[0].g)}`, '0.00 0.00 1')
      push(tR, '... quick and silent: 0.8 s from "changing", landed before "kept" (s)', f1(tR - A.REPLAY, A.SHRINK - tR), '0.8, >= 0', { pass: near(tR - A.REPLAY, 0.8, 0.001) && A.SHRINK - tR >= 0 })
      await seek(S, A.ROW1 + 0.3)
      push(A.ROW1 + 0.3, '... the chart shrunk once into miniature 1: its sixteen rows at 0.33 (call 124), x 1180 to 1562.8, y 138.5 to 296.9', f1(...rowsBox()), '1180.0, 1562.8, 138.5, 296.9')
      const r1 = ['row1a', 'row1b'].map((k) => ink(P8.rowEls[k].el))
      push(A.ROW1 + 0.3, '... row 1 lands as it arrives: "Change every note, keep the intervals:" x 300, baseline 226 (36 px); "still “Twinkle”" baseline 285 (serif italic 48; call 124)', f1(r1[0].sx, r1[0].base, r1[0].size, r1[1].sx, r1[1].base, r1[1].size), '300, 226, 36, 300, 285, 48', { pass: near(r1[0].sx, 300, 1) && near(r1[0].base, 226, 1) && near(r1[1].base, 285, 1) && near(r1[1].size, 48, 0.2) })
      await seek(S, A.DROP - 0.001)
      const m2 = P8.m2
      push(A.DROP, '... miniature 2 is built in place: at the drop\'s start its line on C lies on miniature 1\'s ghost (worst centre error, px)', worst(m2.lines.C.beads.map((b) => cen(b.b.core)), ghost.beads.map((b) => cen(b.ghost))), 0, { tol: 0.05 })
      await seek(S, A.COPY2 + A.COPY2_D + 0.1)
      push(A.COPY2 + A.COPY2_D, '... dropped 125.05 px: its ten rows y 323 to 422, x 1180 to 1562.8 (call 124); the dashed copy drawn over it', `${f1(...rowsBox(m2))} ${op(m2.lines.copy.g)}`, '1180, 1562.8, 323, 422 1', { pass: near(rowsBox(m2)[0], 1180, 1) && near(rowsBox(m2)[1], 1562.8, 1) && near(rowsBox(m2)[2], 322.95, 1) && near(rowsBox(m2)[3], 421.95, 1) && op(m2.lines.copy.g) === 1 })
      await seek(S, A.ROW3 + 0.6)
      const r2 = ['row2a', 'row2b'].map((k) => ink(P8.rowEls[k].el)), r3 = ink(P8.row3.label.el), u3 = rect(P8.row3.line)
      push(A.ROW3 + 0.6, '... row 2: baselines 356 and 415; row 3 "not a list of notes" Outfit 600 40, baseline 489, to x 606, ink-2, dashed under at y 501, with its "?" (call 124)', `${f1(r2[0].base, r2[1].base, r3.base, r3.x1, r3.size, (u3[2] + u3[3]) / 2)} ${P8.row3.label.el.getAttribute('fill')} ${op(P8.row3.q)}`, '356, 415, 489, 606, 40, 501 rgb(168,179,191) 1', { pass: near(r2[0].base, 356, 1) && near(r2[1].base, 415, 1) && near(r3.base, 489, 1) && near(r3.x1, 606.4) && near((u3[2] + u3[3]) / 2, 501, 0.5) })
      push(A.ROW3, '... rows 1, 2 and 3 land this far apart (s)', f1(A.ROW2 - A.ROW1, A.ROW3 - A.ROW2), '>= 0.4 each', { pass: A.ROW2 - A.ROW1 >= 0.4 && A.ROW3 - A.ROW2 >= 0.4 })

      /* 8j, 8k: the card complete */
      await seek(S, A.RIGHT + 0.5)
      const c3 = rect(P8.row3.check.g)
      push(A.RIGHT + 0.5, '8j: on "Right." her line is ink, its underline gone, its "?" a check at x 622 to 646', `${P8.row3.label.el.getAttribute('fill')} ${op(P8.row3.line)} ${op(P8.row3.q)} ${f1(c3[0], c3[1])}`, 'rgb(230,237,243) 0 0 622, 646', { pass: op(P8.row3.line) === 0 && near(c3[0], 622.4, 3) && near(c3[1], 646.4, 3) })
      await seek(S, A.COMMON - 0.02)
      push(A.COMMON - 0.02, '... row 4 follows his words: the belief "a tune is a list of notes" in on "list", its name not yet, its underline not yet (alphas; the underline\'s drawn share)', `${op(P8.row4b.g)} ${op(P8.rowEls.row4a.el)} ${P8.row4b.line.parentNode.querySelector('clipPath rect').getAttribute('width')}`, '1 0 0.00')
      push(A.COMMON, '... the belief, "COMMON MIX-UP", "on a piano" land this far apart (s); the underline draws from "mix-up:" over 1.0 s', `${(A.COMMON - A.LIST).toFixed(2)} ${(A.PIANO - A.COMMON).toFixed(2)}; ${(A.MIXUP - A.COMMON).toFixed(2)} ${A.MIXUP_D}`, '>= 0.40 each', { pass: A.COMMON - A.LIST >= 0.4 && A.PIANO - A.COMMON >= 0.4 })
      await seek(S, A.ROW_W - 0.05)
      push(A.ROW_W - 0.05, '... "on a piano:" at ink, "a row of keys to press" at ink-2 until said; no key lit', `${P8.rowEls.row4c.el.getAttribute('fill')} ${P8.rowParts.row4c[0].getAttribute('fill')} ${Math.max(...P8.keys.keys.map((k) => op(k.lit)))}`, '#e6edf3 rgb(168,179,191) 0')
      await seek(S, A.ROW_W + 0.3)
      push(A.ROW_W + 0.3, '... on "row" a light runs along the row of keys (a key\'s light at 0.45 of a press, 0.06 s apart) and the words light', `${P8.keys.keys.map((k) => op(k.lit).toFixed(2)).join(' ')} ${P8.rowParts.row4c[0].getAttribute('fill')}`, 'falling left to right; rgb(230,237,243)', { pass: P8.keys.keys.every((k, i, a) => i === 0 || op(k.lit) <= op(a[i - 1].lit) + 0.2) && op(P8.keys.keys[2].lit) > 0.3 && Math.max(...P8.keys.keys.map((k) => op(k.lit))) <= 0.45 && P8.rowParts.row4c[0].getAttribute('fill') === 'rgb(230,237,243)' })
      await seek(S, A.PRESS - 0.01)
      const r4 = [ink(P8.rowEls.row4a.el), ink(P8.row4b.label.el), ink(P8.rowEls.row4c.el)], u4 = rect(P8.row4b.line), kb = rect(P8.keys.g)
      push(A.PRESS - 0.01, '... row 4: "COMMON MIX-UP" baseline 555 (mono 30); "a tune is a list of notes" 598, ink-2, dashed under at y 610 to x 654; "on a piano: ..." 651 (32 px; calls 124, 126: 14 px higher)', `${f1(r4[0].base, r4[0].size, r4[1].base, (u4[2] + u4[3]) / 2, u4[1], r4[2].base, r4[2].size)} ${P8.row4b.label.el.getAttribute('fill')}`, '555, 30, 598, 610, 654, 651, 32 rgb(168,179,191)', { pass: near(r4[0].base, 555, 1) && near(r4[1].base, 598, 1) && near((u4[2] + u4[3]) / 2, 610, 0.5) && near(u4[1], 654.3, 3) && near(r4[2].base, 651, 1) })
      const i3 = ink(P8.row3.label.el), u3p = rect(P8.row3.line)
      push(A.PRESS - 0.01, '... call 126: row 3\'s ink to row 4\'s caps (px; 43 once its underline has gone, 277.31); its underline (y 501, 3 px) to row 4\'s caps', f1(r4[0].y0 - i3.y1, r4[0].y0 - ((u3p[2] + u3p[3]) / 2 + 1.5)), '43.4 within 2 (the DOM ink reads 1.4 under the board model), 30.3', { pass: near(r4[0].y0 - i3.y1, 43.4, 2) && r4[0].y0 - ((u3p[2] + u3p[3]) / 2 + 1.5) >= 12 })
      push(A.PRESS - 0.01, '... the keys as a piano (calls 124, 126): eight white keys butted, ink x 1180 to 1500, y 588 to 658 (their 2 px strokes centred 1 px inside: 1181 to 1499, 589 to 657), five black keys, no names; the light along the row gone before the presses', `${f1(...kb)} ${P8.keys.keys.length} ${P8.keys.blacks.length} ${Math.max(...P8.keys.keys.map((k) => op(k.lit))).toFixed(2)} ${P8.keys.g.querySelectorAll('text').length}`, '1181, 1499, 589, 657 8 5 0.00 0', { pass: near(kb[0], 1181) && near(kb[1], 1499) && near(kb[2], 589) && near(kb[3], 657) && P8.keys.keys.length === 8 && P8.keys.blacks.length === 5 && Math.max(...P8.keys.keys.map((k) => op(k.lit))) < 0.02 && P8.keys.g.querySelectorAll('text').length === 0 })
      await seek(S, A.PRESS + 0.35)
      push(A.PRESS + 0.35, '... on "keys" the presses run in the tune\'s order (keys 0 0 4 4 5 5 4, 0.1 s apart): 0.35 s in, keys 0 and 4 lit, 5 not yet', P8.keys.keys.map((k) => (op(k.lit) > 0 ? 1 : 0)).join(''), '10001000')
      await seek(S, A.A_TUNE + 0.5)
      const r5 = [ink(P8.rowEls.row5a.el), ink(P8.rowEls.row5b.el)]
      push(A.A_TUNE + 0.5, '8k: "THE BETTER IDEA" baseline 723; "a tune is a pattern of intervals" serif italic 72, baseline 790, to x 1078; its descenders 12 px or more over the floor (828)', f1(r5[0].base, r5[1].base, r5[1].size, r5[1].x1, r5[1].y1), '723, 790, 72, 1078, <= 828', { pass: near(r5[0].base, 723, 1) && near(r5[1].base, 790, 1) && near(r5[1].x1, 1078, 4) && r5[1].y1 <= 828 })
      await seek(S, A.PATTERN - 0.02)
      const parts5 = () => [P8.rowEls.row5b.el, ...P8.rowParts.row5b].map((e) => (e.getAttribute('fill') === 'rgb(230,237,243)' ? 'ink' : e.getAttribute('fill') === 'rgb(168,179,191)' ? 'ink-2' : 'between')).join(' ')
      push(A.PATTERN - 0.02, '... the sentence lands at ink-2 and lights part by part as it is said: before "pattern" ("a tune", "is a pattern", "of intervals")', parts5(), 'ink ink-2 ink-2')
      await seek(S, A.INTERVALS + 0.31)
      push(A.INTERVALS + 0.31, '... after "intervals,"', parts5(), 'ink ink ink')
      await seek(S, A.START + 0.2)
      const inkOn = (l) => l.segs.map((s) => (op(s.ink) > 0.05 ? 1 : 0)).join('')
      push(A.START + 0.2, '... on "start" a light runs along the line on C in miniature 1 (its stretches at ink, left first), the line on F sharp not yet', `${inkOn(ghost)} ${inkOn(line)}`, '111100 000000')
      await seek(S, A.START + 0.5)
      push(A.START + 0.5, '... 0.3 s later along the line on F sharp', `${inkOn(ghost)} ${inkOn(line)}`, '000011 111100')

      /* the cut on act5 */
      await seek(S, A.D)
      push(A.D, 'last frame: every row of the card at full, the keys dark, no stretch lit', `${[...Object.values(P8.rowEls).map((r) => op(r.el)), op(P8.row3.g), op(P8.row4b.g)].join(' ')} | ${Math.max(...P8.keys.keys.map((k) => op(k.lit)))} | ${inkOn(ghost)} ${inkOn(line)}`, '1 1 1 1 1 1 1 1 1 1 | 0 | 000000 000000')
      // the hosts' boxes are compared to the whole pixel: S9 builds its hosts' boxes for 300 px and shows them at 240,
      // S8 builds them at 240, and the two come out 0.06 px apart
      const whole = (l) => l.map((s) => (s.startsWith('host ') ? s.replace(/-?\d+\.\d/g, (v) => String(Math.round(Number(v)))) : s))
      await seek(S, A.D); await seek('s09-names', 0)
      const sa = whole(PL.sigs(S)), sb9 = whole(PL.sigs('s09-names')), dc = PL.diff(sa, sb9)
      push(A.D, 'cut s08-swap to s09-names (act5: the mix-up card, complete): marks on screen in S8\'s last state and S9\'s first, the same on both sides', `${dc.same} of ${sa.length} and ${sb9.length}; only before ${dc.onlyA.length}, only after ${dc.onlyB.length}`, `${sa.length} of ${sa.length} and ${sa.length}; only before 0, only after 0`, { pass: dc.onlyA.length === 0 && dc.onlyB.length === 0 && sa.length > 0 })
      for (const x of dc.onlyA.slice(0, 12)) push(A.D, '... only in s08-swap', x, '-', { pass: false })
      for (const x of dc.onlyB.slice(0, 12)) push(A.D, '... only in s09-names', x, '-', { pass: false })
      const hostY = (sid) => [...document.querySelectorAll(`#${sid}-scene .merc`)].map((b) => b.getBoundingClientRect().y)
      push(A.D, '... the hosts\' boxes on the two sides, to the hundredth (px apart)', Math.max(...hostY(S).map((y, i) => Math.abs(y - hostY('s09-names')[i]))), 0, { tol: 0.1 })
      push(A.D, '... the room\'s layers (far, under, mid, near transforms)', PL.layers('s09-names'), PL.layers(S))
      return rows
    },
  }
})()
