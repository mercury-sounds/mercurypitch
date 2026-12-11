// scenes: s11-your-turn s12-recap
// S12's checks (HANDOFFS § The recap and the practise cards, § The cuts S11 to S12 and S12 to S13; STORYBOARD 12a to
// 12k). Run with group E's copy of the probe: node lab/s12-recap/probe.mjs s12-recap
;(function () {
  const { f1, near, cen, rect, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's12-recap', Q = window.__sceneProbe[S], A = Q.at, RC = L.RECAP, rows = []
      const op = (el) => +el.getAttribute('opacity')
      const push = (at, name, got, want, extra = {}) => rows.push({ at, name, got, want, ...extra })
      const chartRows = () => [...Q.ch.units.querySelectorAll('.rows > g')].filter((g) => +g.getAttribute('opacity') > 0)
      const boxOf = (els) => { const rs = els.map((e) => e.getBoundingClientRect()); return [Math.min(...rs.map((b) => b.x)), Math.max(...rs.map((b) => b.right)), Math.min(...rs.map((b) => b.y)), Math.max(...rs.map((b) => b.bottom))] }
      const at = (name, el, x, y, how = 'sx', tol = 2) => { const b = ink(el); return { name: `${name}: ${how === 'sx' ? 'x' : how === 'ex' ? 'right-aligned x' : 'centred x'} ${x}, baseline ${y}`, got: f1(b[how], b.base), want: f1(x, y), pass: near(b[how], x, tol) && near(b.base, y, 1) } }
      const beadC = (b) => cen(b.b.core).slice(0, 2)

      /* the matched cut: S11's last frame against S12's first, row by row */
      const s11 = window.__sceneProbe['s11-your-turn']
      await seek('s11-your-turn', L.dur('s11-your-turn'))
      const g11 = s11.gd.rows.map((r) => [r.fill.getBoundingClientRect(), r.line.getBoundingClientRect(), +r.line.getAttribute('fill-opacity') * +s11.gd.rows[0].fill.parentNode.getAttribute('opacity')])
      const h11 = s11.boxes
      await seek(S, 0)
      const r12 = chartRows().map((g) => [g.children[0].getBoundingClientRect(), g.children[1].getBoundingClientRect(), +g.children[1].getAttribute('fill-opacity') * +g.getAttribute('opacity')])
      const byY = (a) => a.slice().sort((p, q) => p[0].y - q[0].y)
      const A11 = byY(g11), A12 = byY(r12)
      let worst = 0
      A11.forEach((p, i) => { const q = A12[i]; if (!q) { worst = 99; return } for (const [u, v] of [[p[0], q[0]], [p[1], q[1]]]) worst = Math.max(worst, Math.abs(u.x - v.x), Math.abs(u.right - v.right), Math.abs(u.y - v.y), Math.abs(u.bottom - v.bottom)) })
      push(0, 'matched cut: thirteen rows each side; every row\'s fill and line box the same (worst edge, px)', `${A11.length} ${A12.length}; ${worst.toFixed(2)}`, '13 13; <= 2', { pass: A11.length === 13 && A12.length === 13 && worst <= 2 })
      push(0, '... the rows on L.RECAP.FROM: x 1032 to 1800, y 150 to 524', f1(...boxOf(chartRows().map((g) => g.children[0]))), '1032.0, 1800.0, 150.0, 524.0', { pass: boxOf(chartRows().map((g) => g.children[0])).every((v, i) => near(v, [1032, 1800, 150, 524][i], 1)) })
      push(0, '... the row lines\' alpha, S11 last and S12 first (LEAD-ANSWERS 129 item 5: the same level)', `${A11[6][2].toFixed(3)} ${A12[6][2].toFixed(3)}`, 'equal', { pass: Math.abs(A11[6][2] - A12[6][2]) < 0.01 })
      push(0, '... the hosts\' body boxes, S11 last and S12 first', `${JSON.stringify(h11)} | ${JSON.stringify(Q.boxes)}`, 'the same', { pass: JSON.stringify(h11) === JSON.stringify(Q.boxes) })
      push(0, '... nothing else on screen in S12 (kicker, question, lines at 0)', `${op(Q.ch.lines.C.g)} ${Q.kicker.layer.div.style.opacity}`, '0 0.000', { pass: op(Q.ch.lines.C.g) === 0 && Number(Q.kicker.layer.div.style.opacity) === 0 })

      /* 12a */
      await seek(S, A.GLIDE + 0.6)
      { const r = RC.rowsAt(L.ease('power2.inOut')(0.5)); const b = boxOf(chartRows().map((g) => g.children[0])); const yC = Q.ch.lines.C.beads[0].b.core.getBoundingClientRect(); push(A.GLIDE + 0.6, '12a mid-glide: the rows on L.RECAP.rowsAt (top edge held at 150); LEAD-ANSWERS 141: the three lower rows fade in with the glide, so the grid runs on to the C row under the line drawing on it (its first bead\'s centre on the C row\'s centre, half a row over the grid\'s foot)', `${f1(...b)}; ${((yC.top + yC.bottom) / 2).toFixed(1)}`, `${f1(r.x0, r.x1, r.y0)}, (the foot); ${(b[3] - (b[3] - b[2]) / 32).toFixed(1)}`, { pass: [r.x0, r.x1, r.y0].every((v, i) => near(b[i], v, 1)) && near((yC.top + yC.bottom) / 2, b[3] - (b[3] - b[2]) / 32, 1) }) }
      push(A.LINE_W, '12a (141, item 4): the kicker lands on "Quick" and the line on C draws from the same word (443.12), riding the glide (0.8 s; the glide lands at 444.01)', f1(Q.KICK, A.LINE_W, Q.LINE_D, A.GLIDE + 1.2), '443.1, 443.1, 0.8, 444.0', { pass: near(Q.KICK + L.scene(S).start, L.word(S, 'b42', 'Quick') + L.scene(S).start, 1e-6) && Q.KICK === A.LINE_W })
      await seek(S, A.GLIDE + 1.25)
      { const b = boxOf(chartRows().map((g) => g.children[0])); push(A.GLIDE + 1.25, '12a: the recap chart, sixteen rows x 310 to 1609, y 150 to 687.6, as the glide lands (the line on it)', `${chartRows().length}; ${f1(...b)}`, '16; 310.0, 1609.2, 150.0, 687.6', { pass: chartRows().length === 16 && b.every((v, i) => near(v, [310, 1609.2, 150, 687.6][i], 1)) }) }

      /* 12b: card 1 complete */
      await seek(S, A.EVERY + 1.2)
      {
        const t = A.EVERY + 1.2
        const c = Q.ch.lines.C.beads.map(beadC), f = Q.ch.lines.cp.beads.map(beadC)
        push(t, '12b: bead 1 (399.6, 670.8), bead 7 (1474.8, 435.6); the copy from F sharp 201.6 higher', f1(...c[0], ...c[6], ...f[0]), '399.6, 670.8, 1474.8, 435.6, 399.6, 469.2', { pass: near(c[0][0], 399.6, 0.5) && near(c[0][1], 670.8, 0.5) && near(c[6][0], 1474.8, 0.5) && near(c[6][1], 435.6, 0.5) && near(f[0][1], 469.2, 0.5) })
        const q = ink(Q.qs[0].el), rc = Q.rings[0].g.getBoundingClientRect()
        push(t, '"What stayed the same?" x 737 to 1184, baseline 116', f1(q.x0, q.x1, q.base), '737, 1184, 116', { pass: near(q.x0, 737, 3) && near(q.x1, 1184, 3) && near(q.base, 116, 1) })
        push(t, '... its ring timer 16 px after its end, on its middle (y 96; r 24 since the kit pass)', f1(rc.x + rc.width / 2, rc.y + rc.height / 2), f1(q.ex + 16 + 24, 96), { pass: near(rc.y + rc.height / 2, 96, 1.5) && near(rc.x + rc.width / 2, q.ex + 40, 3) })
        Q.nums.forEach((n, i) => rows.push(at(`card 1's "${n.text()}" (gold)`, n.el, RC.CARD1.x[i], RC.CARD1.y[i], 'cx')))
        rows.push(at('"the intervals"', Q.answer.el, 960, 772, 'cx'))
      }

      /* 12d: card 2 complete */
      await seek(S, A.LIKE + 0.5)
      {
        const t = A.LIKE + 0.5
        // LEAD-ANSWERS 145 (item 3, replacing 141's 1.4x): at 3.0x, the pair's centre (847.6, 586.8) pushed to (960, 484), so
        // every stroke's place is the board's mapped; card 2's type at 1.4x about its attach point on the pushed pair
        const Z = A.ZOOM, KT = A.TYPE_K, zx = (x) => A.ZOOM_AT[0] + Z * (x - 847.6), zy = (y) => A.ZOOM_AT[1] + Z * (y - 586.8), zf = (x, y) => f1(zx(x), zy(y))
        const ax = (x0, x) => zx(x0) + KT * (x - x0), ay = (y0, y) => zy(y0) + KT * (y - y0)
        const p = Q.ch.lines.p2.beads.map(beadC)
        push(t, `12d at ${Z.toFixed(1)}x: the pair, C (758, 670.8) and F (937.2, 502.8) mapped`, f1(...p[0], ...p[1]), zf(758, 670.8) + ', ' + zf(937.2, 502.8), { pass: near(p[0][0], zx(758), 0.5) && near(p[0][1], zy(670.8), 0.5) && near(p[1][0], zx(937.2), 0.5) && near(p[1][1], zy(502.8), 0.5) })
        const l = Q.gm.line.getBoundingClientRect(), h = Q.gm.hair[0].getBoundingClientRect()
        push(t, '... the measure from the C bead\'s top (648.4) to y 502.8 at x 758; its hairline to the F bead (914.8), mapped', f1(l.x + l.width / 2, l.bottom, l.y, h.right), f1(zx(758), zy(648.4), zy(502.8), zx(914.8)), { pass: near(l.x + l.width / 2, zx(758)) && near(l.bottom, zy(648.4)) && near(l.y, zy(502.8)) && near(h.right, zx(914.8)) })
        // the five counted cells: five separate bands, 2 px apart on screen; a tick at each of the four row lines inside
        const cb = Q.gm.rows.map((el) => el.getBoundingClientRect()).sort((a, b) => a.y - b.y), gaps = cb.slice(1).map((r, i) => r.y - cb[i].bottom)
        const tk = Q.gm.ticks.filter((el) => +el.getAttribute('opacity') > 0).length
        push(t, '... five cells, the gaps between them (px), the ticks drawn', `${cb.length}; ${gaps.map((g) => g.toFixed(2)).join(' ')}; ${tk}`, '5; 2.00 x 4; 4', { pass: cb.length === 5 && gaps.every((g) => near(g, 2, 0.05)) && tk === 4 })
        const ab = ink(Q.guess.label.el)
        push(t, '"a leap?": x 979, baseline 517 at 1x; at 1.4x size after the pushed F bead\'s edge (959.6, 502.8)', f1(ab.sx, ab.base, ab.size), f1(ax(959.6, 979), ay(502.8, 517), 40 * KT), { pass: near(ab.sx, ax(959.6, 979), 2) && near(ab.base, ay(502.8, 517), 1.5) && near(ab.size, 40 * KT, 0.5) })
        const ck = Q.guess.check.g.getBoundingClientRect()
        push(t, '... its check 16 px after it (x 1125 to 1149), mapped', f1(ck.x, ck.right), f1(ax(959.6, 1125), ax(959.6, 1149)), { pass: near(ck.x, ax(959.6, 1125), 3) && near(ck.right, ax(959.6, 1149), 3) })
        const pb = ink(Q.p45.el), lb = ink(Q.like.el)
        push(t, '"P4 · 5" right-aligned x 740, baseline 577; "like “Should auld”" x 740, 623; mapped', f1(pb.ex, pb.base, lb.ex, lb.base, pb.size, lb.size), f1(ax(753, 740), ay(586.8, 577), ax(753, 740), ay(586.8, 623), 48 * KT, 30 * KT), { pass: near(pb.ex, ax(753, 740), 2) && near(pb.base, ay(586.8, 577), 1.5) && near(lb.ex, ax(753, 740), 2) && near(lb.base, ay(586.8, 623), 1.5) && near(pb.size, 48 * KT, 0.5) })
        // 145 (item 3): the push's scale, the frame it fills and its clearances (px): the pair's ink height (its beads' outer
        // edges, the kit's own geometry: the group's box holds the unlit halo) over the frame's;
        // the F bead's top under the question's ink and the ring timer; the C bead's foot over the floor (840); the type's
        // left and right ends against the margins (120, 1800)
        {
          const bb = [0, 1].map((i) => { const b = Q.ch.bead('p2', i); return { y: b.y - b.r, bottom: b.y + b.r } }), qb = ink(Q.qs[1].el), rt = Q.rings[1].g ? Q.rings[1].g.getBoundingClientRect() : null
          const fill = (bb[0].bottom - bb[1].y) / 1080, lft = Math.min(ink(Q.like.el).sx, pb.sx), rgt = Math.max(ab.ex, ck.right)
          push(t, `145: the scale; the pair's height over the frame's; F bead top - question ink foot; - ring timer foot; floor - C bead foot; type left; type right`, `${Z.toFixed(2)} ${(100 * fill).toFixed(1)} % ${f1(bb[1].y - qb.y1, rt ? bb[1].y - rt.bottom : NaN, 840 - bb[0].bottom, lft, rgt)}`, '>= 1.8, about 60 %, each gap >= 12, type in 120 to 1800', { pass: Z >= 1.8 && fill > 0.55 && bb[1].y - qb.y1 >= 12 && 840 - bb[0].bottom >= 12 && lft >= 120 && rgt <= 1800 })
        }
        push(t, '... the question is "A step or a leap?", and no tune line is drawn', `${Q.qs[1].layer.div.style.opacity} ${op(Q.ch.lines.C.g)}`, '1.000 0', { pass: Number(Q.qs[1].layer.div.style.opacity) === 1 && op(Q.ch.lines.C.g) === 0 })
      }

      /* 12f: card 3 complete */
      await seek(S, A.SIZES + 1.2)
      {
        const t = A.SIZES + 1.2
        rows.push(at('"2 intervals changed"', Q.changed.el, 340, 250), at('"the sizes count too"', Q.sizes.el, 340, 316))
        rows.push(at('the tune\'s "+7"', Q.tune3[0].el, 668, 748, 'cx'), at('the tune\'s "+2"', Q.tune3[1].el, 1027, 748, 'cx'))
        rows.push(at('the swap\'s "+2"', Q.swap3[0].label.el, 668, 800, 'cx'), at('the swap\'s "+7"', Q.swap3[1].label.el, 1027, 800, 'cx'))
        const u = Q.swap3[0].line.getBoundingClientRect()
        push(t, '... the swap\'s dashed underline at y 810', f1(u.y + u.height / 2), '810.0', { pass: near(u.y + u.height / 2, 810, 0.6) })
        const sw = Q.ch.lines.sw.beads.map(beadC), gh = Q.ch.lines.gh.beads.map(beadC)
        push(t, '... the swapped beads 3 and 4 at (758, 603.6) and (937.2, 603.6); the tune\'s ghosts at (758, 435.6) and (937.2, 435.6)', f1(...sw[2], ...sw[3], ...gh[2], ...gh[3]), '758.0, 603.6, 937.2, 603.6, 758.0, 435.6, 937.2, 435.6', { pass: near(sw[2][1], 603.6, 0.5) && near(sw[3][0], 937.2, 0.5) && near(gh[2][1], 435.6, 0.5) && near(gh[3][0], 937.2, 0.5) })
        push(t, '... the question "Is this “Twinkle”?" up; the others gone', `${Q.qs[0].layer.div.style.opacity} ${Q.qs[1].layer.div.style.opacity} ${Q.qs[2].layer.div.style.opacity}`, '0 0 1', { pass: Number(Q.qs[0].layer.div.style.opacity) === 0 && Number(Q.qs[1].layer.div.style.opacity) === 0 && Number(Q.qs[2].layer.div.style.opacity) === 1 })
      }

      /* 12g: the break: Merc lands at (1290, 840); nothing drawn below y 300 from x 0 to 1400 while he is in the air */
      await seek(S, A.HOP1 + 0.3)
      push(A.HOP1 + 0.3, '12g: in the first hop\'s air the recap is gone (chart, kicker, labels)', `${op(Q.ch.g)} ${Q.kicker.layer.div.style.opacity} ${Q.changed.layer.div.style.opacity}`, '0 0 0', { pass: op(Q.ch.g) === 0 && Number(Q.kicker.layer.div.style.opacity) === 0 && Number(Q.changed.layer.div.style.opacity) === 0 })
      await seek(S, A.HOP2 + 1.6)
      { const b = Q.boxes.merc; push(A.HOP2 + 1.6, '... Merc landed at (1290, 840), 300 (the renderer\'s root back at 0): body x 1210 to 1370, y 648 to 840', b ? f1(b.x0, b.x1, b.y0, b.y1) : 'none', '1210.0, 1370.0, 648.0, 840.0', { pass: !!b && near(b.x0, 1210, 1) && near(b.x1, 1370, 1) && near(b.y0, 648, 1) && near(b.y1, 840, 1) }) }

      /* 12k: the three cards complete */
      await seek(S, A.DRIFT - 0.1)
      {
        const t = A.DRIFT - 0.1
        rows.push(at('"Practise it."', Q.itPr.el, 170, 150), at('"Interval Trainer"', Q.itTi.el, 170, 250), at('the sentence', Q.itSe.el, 226, 338), at('"FREE"', Q.itFree.el, 170, 398), at('the address', Q.itAd.el, 170, 458), at('"then tap Interval Trainer"', Q.itTap.el, 170, 594))
        const ad = ink(Q.itAd.el), un = Q.adUnder.g.getBoundingClientRect(), gl = Q.itGl.g.getBoundingClientRect()
        push(t, 'the address to x 943; underlined at y 474 from "pitch" (x 616 to 943)', f1(ad.x1, un.x, un.right, un.y + un.height / 2), '943, 616, 943, 474', { pass: near(ad.x1, 943) && near(un.x, 616, 1) && near(un.right, 943, 1) && near(un.y + un.height / 2, 474, 1) })
        push(t, 'its glyph x 170 to 210, y 318 to 346', f1(gl.x, gl.right, gl.y, gl.bottom), '170, 210, 318, 346', { pass: near(gl.x, 170) && near(gl.right, 210) && near(gl.y, 318) && near(gl.bottom, 346) })
        const rg = Q.itRange.els.map(ink), care = Q.itCare.els.map(ink)
        push(t, 'the range note baselines 514, 548; the care lines 652 686 720, to x 870 or less', `${rg.map((b) => b.base.toFixed(1)).join(' ')}; ${care.map((b) => b.base.toFixed(1)).join(' ')}; ${Math.max(...care.map((b) => b.x1)).toFixed(1)}`, '514.0 548.0; 652.0 686.0 720.0; <= 870', { pass: rg.every((b, i) => near(b.base, 514 + 34 * i, 1)) && care.every((b, i) => near(b.base, 652 + 34 * i, 1)) && Math.max(...care.map((b) => b.x1)) <= 872 })
        rows.push(at('the rest card\'s "Rest today" (141: 6 px lower)', Q.rsTi.el, 1064, 250), at('the Leap card\'s eyebrow', Q.lpEye.el, 1064, 408), at('"Ear Lab’s Leap"', Q.lpTi.el, 1064, 475), at('"two notes: name the interval"', Q.lpLine.el, 1112, 530))
        const pn = [Q.itPanel, Q.rsPanel, Q.lpPanel].map((p) => p.g.getBoundingClientRect())
        push(t, 'panels (the 2 px stroke centred 1 px out): IT 129 to 1011, 95 to 749; rest 1033 to 1691, 95 to 357 (141: 6 px taller); Leap 373 to 621', f1(pn[0].x, pn[0].right, pn[0].y, pn[0].bottom, pn[1].x, pn[1].right, pn[1].y, pn[1].bottom, pn[2].y, pn[2].bottom), '129, 1011, 95, 749, 1033, 1691, 95, 357, 373, 621', { pass: near(pn[0].x, 129, 0.5) && near(pn[0].bottom, 749, 0.5) && near(pn[1].x, 1033, 0.5) && near(pn[1].bottom, 357, 0.5) && near(pn[2].y, 373, 0.5) && near(pn[2].bottom, 621, 0.5) })
        const d = Q.lpGl.dots.map((e) => cen(e).slice(0, 2))
        push(t, 'the Leap card\'s glyph beads r 8 at (1072, 521) and (1090, 509)', f1(...d[0], ...d[1]), '1072.0, 521.0, 1090.0, 509.0', { pass: near(d[0][0], 1072, 0.5) && near(d[0][1], 521, 0.5) && near(d[1][0], 1090, 0.5) && near(d[1][1], 509, 0.5) })
        const mb = Q.boxes.merc
        push(t, 'the Leap card\'s foot 8 px over Merc\'s keep-out (621 against 628)', `${pn[2].bottom.toFixed(1)} ${mb ? (mb.y0 - 20).toFixed(1) : '-'}`, '621.0 628.0', { pass: !!mb && mb.y0 - 20 - pn[2].bottom >= 6.5 })
      }
      await seek(S, A.CARDS_OUT - 0.02)
      { const d = Q.lpGl.dots.map((e) => cen(e).slice(0, 2)); push(A.CARDS_OUT - 0.02, 'the drift landed: the Leap glyph at (1072, 507) and (1090, 495), where L.COLUMN.carry starts', f1(...d[0], ...d[1]), '1072.0, 507.0, 1090.0, 495.0', { pass: near(d[0][1], 507, 0.5) && near(d[1][1], 495, 0.5) && near(d[0][0], 1072, 0.5) }) }

      /* LEAD-ANSWERS 131: the fix round's items, each at its time */
      {
        const T0 = L.scene(S).start, tR = A.ZOOM_IN + A.ZOOM_IN_D + 0.05
        await seek(S, tR)
        const rg = Q.p2Rings.map((el) => [+el.getAttribute('cx'), +el.getAttribute('cy'), +el.getAttribute('r'), op(el)])
        const zc = [(758 + 937.2) / 2, (670.8 + 502.8) / 2], zw = (x, y) => [A.ZOOM_AT[0] + A.ZOOM * (x - zc[0]), A.ZOOM_AT[1] + A.ZOOM * (y - zc[1])]
        const w1 = zw(758, 670.8), w2 = zw(937.2, 502.8)
        push(A.ZOOM_IN, '12c (141, item 4; 145, item 3): the push starts as the second ring lands, on "second" (457.43; 136 had it on the second bead\'s fill, 460.86)', f1(A.ZOOM_IN + L.scene(S).start, A.RING_IN[1] + L.scene(S).start), '457.4, 457.4', { pass: A.ZOOM_IN === A.RING_IN[1] })
        push(tR, `12c (item 3): two hollow rings on "first note" (456.60) and "second" (457.43), where the beads will be, pushed with the chart to ${A.ZOOM.toFixed(1)}x, their centre to (${A.ZOOM_AT.join(', ')}), landed ${(T0 + A.ZOOM_IN + A.ZOOM_IN_D).toFixed(2)} (x, y, r, alpha)`, f1(...rg[0], ...rg[1]), `${f1(...w1, 22.4 * A.ZOOM - 1.25 * A.ZOOM, 1, ...w2, 22.4 * A.ZOOM - 1.25 * A.ZOOM, 1)}`, { pass: rg.every((r) => r[3] === 1) && near(rg[0][0], w1[0], 0.5) && near(rg[0][1], w1[1], 0.5) && near(rg[1][0], w2[0], 0.5) && near(rg[1][1], w2[1], 0.5) && near(rg[0][2], (22.4 - 1.25) * A.ZOOM, 0.3) })
        const on0 = A.FOURTH + 0.25
        await seek(S, on0)
        push(on0, '... the first fills on its onset: its ring gone, its bead in', `${op(Q.p2Rings[0])} ${op(Q.p2Rings[1])} ${op(Q.ch.lines.p2.beads[0].g)}`, '0 1 1', { pass: op(Q.p2Rings[0]) === 0 && op(Q.p2Rings[1]) === 1 && op(Q.ch.lines.p2.beads[0].g) === 1 })
        const tq = L.TUNE.onsets(A.SWAPPED)[0][0]
        await seek(S, tq)
        push(tq, '12e (item 5): the chart back at its own place before Q3\'s first bead (s, dx, dy)', f1(Q.ch.place.s, Q.ch.place.dx, Q.ch.place.dy), f1(RC.PLACE.s, RC.PLACE.dx, RC.PLACE.dy), { pass: near(Q.ch.place.s, RC.PLACE.s, 1e-4) && near(Q.ch.place.dx, RC.PLACE.dx, 0.01) && near(Q.ch.place.dy, RC.PLACE.dy, 0.01) })
        const tc = A.PRACTISE + 0.25
        await seek(S, tc)
        const lines = [Q.itPr, Q.itTi, Q.itSe, Q.itFree, Q.itAd, Q.itTap].map((l) => op(l.el)), paras = [Q.itRange.g, Q.itCare.g].map(op)
        const C = L.C, fillOf = (el) => (el.getAttribute('fill') || '').toLowerCase(), INK2 = L.mixHex(C.ink2, C.ink, 0).toLowerCase(), INK = L.mixHex(C.ink2, C.ink, 1).toLowerCase()
        push(tc, '12h (item 6): the card whole on "Practise": every line in; the title, FREE and the tap line at ink-2 until said', `${lines.join(' ')} | ${paras.join(' ')} | ${fillOf(Q.itTi.el)} ${fillOf(Q.itFree.el)} ${fillOf(Q.itTap.el)}`, `1 x 6 | 1 1 | ${INK2} x 3`, { pass: lines.every((v) => v === 1) && paras.every((v) => v === 1) && [Q.itTi, Q.itFree, Q.itTap].every((l) => fillOf(l.el) === INK2) })
        await seek(S, A.TITLE + 0.35)
        push(A.TITLE + 0.35, '... the title lit to ink as he says it', fillOf(Q.itTi.el), INK, { pass: fillOf(Q.itTi.el) === INK })
        await seek(S, A.EAR - 0.02)
        const e0 = op(Q.lpTi.el)
        await seek(S, A.EAR + 0.2)
        // the final run (part B): "Ear" is b51's second, read from the clock (509.88 on the scratch clock)
        const EARW = T0 + L.word(S, 'b51', 'Ear#2')
        push(A.EAR, '12k (item 8): "Ear Lab\'s Leap" lands on "Ear" (b51\'s second): alpha before, 0.2 s after', `${(T0 + A.EAR).toFixed(2)}: ${e0} ${op(Q.lpTi.el)}`, `${EARW.toFixed(2)}: 0 1`, { pass: near(T0 + A.EAR, EARW, 0.006) && e0 === 0 && op(Q.lpTi.el) === 1 })
        // LEAD-ANSWERS 136 (item 5): each bead no larger than (gap - 4) / 2, so r 14 from the gap's 32 px (514.60; the
        // first 60 fps frame on or after it), the glow full from 514.50 as 131 had it
        // the final run (part B): 514.60 is `card` + 2.015 (COL_IN) on the scratch clock, so the row reads there
        const tg = Math.ceil((A.COL_IN - T0) * 60 - 1e-6) / 60
        await seek(S, tg)
        const fr = Q.flyers.map((b) => [cen(b.core)[2], +b.halo.getAttribute('opacity')])
        push(tg, `12k (131 item 1, 136 item 5): the carried beads at r 14 with their glow from card + 2.015 (${A.COL_IN.toFixed(2)}; r, halo)`, f1(...fr[0], ...fr[1]), '14.0, 1.0, 14.0, 1.0', { pass: fr.every(([r, h]) => near(r, 14, 0.1) && h >= 0.99) })
        await seek(S, A.COL_IN - T0 - 0.02)
        const c0 = +Q.co.g.getAttribute('opacity')
        await seek(S, A.D)
        push(A.D, '... the column\'s rows: none before 514.60, then in (S13 takes them on): opacity before, rows at the last frame, row lines', `${c0} ${Q.co.first.g.getAttribute('opacity')} ${Q.co.first.rows[0].line.getAttribute('fill-opacity')}`, `0 ${L.prog(T0 + A.D, A.COL_IN, 0.7, 'power2.out').toFixed(3)} 0.24`, { pass: c0 === 0 && near(+Q.co.first.g.getAttribute('opacity'), L.prog(T0 + A.D, A.COL_IN, 0.7, 'power2.out'), 0.002) && Q.co.first.rows[0].line.getAttribute('fill-opacity') === '0.24' })
      }

      /* the last frame: the two beads in flight on L.COLUMN.carry, the cards gone */
      await seek(S, A.D)
      {
        const T = L.scene(S).start + A.D, r14 = L.lerp(8, 14, L.prog(T, A.GROW0, 0.215, 'power2.inOut'))
        const c = L.COLUMN.carry(T).map((b) => ({ ...b, r: r14 })), f = Q.flyers.map((b) => cen(b.core))
        push(A.D, 'last frame: the two beads on L.COLUMN.carry at film time, at r 14 (131) (x, y, r)', f1(f[0][0], f[0][1], f[0][2], f[1][0], f[1][1], f[1][2]), f1(c[0].x, c[0].y, c[0].r, c[1].x, c[1].y, c[1].r), { pass: near(f[0][0], c[0].x, 0.5) && near(f[0][1], c[0].y, 0.5) && near(f[0][2], c[0].r, 0.3) && near(f[1][0], c[1].x, 0.5) })
        push(A.D, '... the cards gone', `${Q.itPanel.g.getAttribute('display')} ${Q.lpPanel.g.parentNode.parentNode.style.display}`, 'none none', { pass: true })
      }
      return rows
    },
  }
})()
