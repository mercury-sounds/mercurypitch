// scenes: s10-sing s11-your-turn
// S11's checks (HANDOFFS § The guide and the turn, § The cuts S10 to S11 and S11 to S12, § Framings F-turn; STORYBOARD
// 11a to 11j and § Build checks: Nothing listens, The care, The matched cut). Run with group D's copy of the probe:
// node lab/s10-sing/probe.mjs s11-your-turn
;(function () {
  const { f1, near, cen, rect, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's11-your-turn', Q = window.__sceneProbe[S], A = Q.at, G = L.GUIDE, rows = []
      const gd = Q.gd
      const op = (el) => +el.getAttribute('opacity')
      const push = (at, name, got, want, extra = {}) => rows.push({ at, name, got, want, ...extra })
      const rowsBox = () => { const rs = gd.rows.map((r) => r.fill.getBoundingClientRect()); return [Math.min(...rs.map((b) => b.x)), Math.max(...rs.map((b) => b.right)), Math.min(...rs.map((b) => b.y)), Math.max(...rs.map((b) => b.bottom))] }
      const scr = (x, y) => [1.2 * x - 168, 1.2 * y - 90]                // world to F-turn's screen
      const INK = 'rgb(230,237,243)', INK2 = 'rgb(168,179,191)', GROUND = L.C.ground, CHIP = L.mixHex(L.C.ground, L.C.chrome, 0.9)
      // fix round (LEAD-ANSWERS 129): the room's layers' own scales, read from the transforms the scene set
      const LAYERS = ['back', 'far', 'under', 'mid', 'near', 'floor-layer']
      const mat = (n) => { const m = (document.querySelector(`#${S}-scene > .layer.${n}`).style.transform || '').match(/matrix\(([^)]+)\)/); return m ? m[1].split(',').map(Number) : [1, 0, 0, 1, 0, 0] }
      const FS = Q.FSING, sing = (x, y) => [FS.s * x + FS.ox, FS.s * y + FS.oy]
      const fills = (p) => p.els.map((e) => e.getAttribute('fill') === INK ? 'ink' : e.getAttribute('fill') === INK2 ? 'ink-2' : e.getAttribute('fill')).join(' ')
      const barLit = () => gd.path.bars.map((B) => (+B.lit.getAttribute('opacity')).toFixed(2)).join(' ')
      const sweepX = () => { const r = gd.sweep.getBoundingClientRect(); return r.x + r.width / 2 }

      /* the cut on sing-d: S10's last frame against S11's first */
      await PL.cut(seek, 's10-sing', S, rows, 'F-turn both sides: the guide, its amber path from D, the names, the voices\' lines, "Nothing listens"; the closed block')

      /* 11a */
      await seek(S, A.SING_D + 0.6 * 3 + 0.3)
      push(A.SING_D + 2.1, '11a: "Listen" lit (ink), the others ink-2; bar 4 filling as its note sounds (0.6 s apart), the others easing back', `${fills(Q.status)} | ${barLit()}`, 'ink ink-2 ink-2 | bar 4 at 1', { pass: fills(Q.status) === 'ink ink-2 ink-2' && +gd.path.bars[3].lit.getAttribute('opacity') === 1 && +gd.path.bars[5].lit.getAttribute('opacity') === 0 })
      /* 11b */
      await seek(S, A.COUNT_D + 0.4)
      push(A.COUNT_D + 0.4, '11b: "Get ready" lit; the sweep parked at the guide\'s left edge (world 1000: screen x 850 at F-sing), the counter "1" over it (baseline 109, 60 px); bar 1 and the do row lit amber', `${fills(Q.status)} | ${f1(sweepX())} "${gd.counter.textContent}" ${f1(ink(gd.counter).cx, ink(gd.counter).base, ink(gd.counter).size)} | ${(+gd.path.bars[0].lit.getAttribute('opacity')).toFixed(2)} ${(+Q.doRow.getAttribute('opacity')).toFixed(2)}`, 'ink-2 ink ink-2 | 850.0 "1" 850.0, 109.0, 60.0 | 1.00 1.00')
      /* 11c: nothing listens */
      {
        let am = 0, lit = 0, dash = 1, n = 0, worst = 0
        const t0 = A.TURN_D, x0 = 850
        for (let i = 0; t0 + i / 60 <= A.TURN_D_END - 0.001; i++) {
          const t = t0 + i / 60
          await seek(S, t)
          am = Math.max(am, +gd.path.edge.getAttribute('opacity'), ...gd.path.bars.map((B) => +B.fill.getAttribute('opacity')), +Q.doRow.getAttribute('opacity'))
          lit = Math.max(lit, ...gd.path.bars.map((B) => +B.lit.getAttribute('opacity')))
          dash = Math.min(dash, +gd.path.dashed.getAttribute('opacity'))
          worst = Math.max(worst, Math.abs(sweepX() - (x0 + 200 * (t - t0))))
          n++
        }
        push(A.TURN_D, `11c: the viewer's line over ${n} frames (1/60 s): least dashed alpha, most amber (edge, bar or do row), most bar lit; the sweep's worst error from an even 200 px a second on screen (F-sing)`, `${dash.toFixed(3)} / ${am.toFixed(3)} / ${lit.toFixed(3)} / ${worst.toFixed(2)}`, '1.000 / 0.000 / 0.000 / < 0.5', { pass: dash === 1 && am === 0 && lit === 0 && worst < 0.5 })
      }
      for (let k = 1; k < 7; k++) {
        await seek(S, A.TURN_D + 0.6 * k + 0.01)
        const a = gd.counter.textContent
        await seek(S, A.TURN_D + 0.6 * k - 0.01)
        const b = gd.counter.textContent
        push(A.TURN_D + 0.6 * k, `... the counter switches on onset ${k + 1}`, `${b} -> ${a}`, `${k} -> ${k + 1}`)
      }
      await seek(S, A.TURN_D + 2)
      push(A.TURN_D + 2, '... "Sing with the line" lit; the counter centred on the sweep', `${fills(Q.status)} ${f1(ink(gd.counter).cx - sweepX())}`, 'ink-2 ink-2 ink 0.0')
      await seek(S, A.TURN_D_END + 0.35)
      push(A.TURN_D_END + 0.35, '... as it ends the sweep, its counter and the status list gone; the amber back', `${op(gd.sweep)} ${op(gd.counter)} ${op(Q.status.g)} ${op(gd.path.edge)}`, '0 0 0 1')

      /* 11d: the feel block, complete before the stop line gives way */
      await seek(S, A.UNC1 - 0.05)
      push(A.UNC1 - 0.05, '11d: before the replacement, the stop line (462, 504, 546) and the small doctor lines (604 to 808), narrow, under the answers at their second-version places; Effortful lit as a chip (fill, type)', `${f1(ink(Q.stop.els[0]).base, ink(Q.stop.els[1]).base, ink(Q.stop.els[2]).base, ink(Q.docS.els[0]).base, ink(Q.docS.els[6]).base)} ${Number(Q.stopF.div.style.opacity)} ${Q.caps[2].box.getAttribute('fill')} ${Q.caps[2].el.getAttribute('fill')}`, `462.0, 504.0, 546.0, 604.0, 808.0 1 ${CHIP} ${GROUND}`)
      await seek(S, A.DOCF1 + 0.4)
      push(A.DOCF1 + 0.4, '... on "Uncomfortable?" its capsule lit (a filled chip, 129.8), Effortful back to its outline', `${Q.caps[3].box.getAttribute('fill')} ${Q.caps[3].el.getAttribute('fill')} ${Q.caps[2].box.getAttribute('fill')} ${Q.caps[2].el.getAttribute('fill')}`, `${CHIP} ${GROUND} rgb(13,17,23) ${L.C.ink}`)
      await seek(S, A.EITHER - 0.1)
      {
        const c = Q.caps.map((p) => [p.x0, p.x1, p.y]), q = ink(Q.q.el), l1 = ink(Q.capLines[0].lab.el), l2 = ink(Q.capLines[1].lab.el)
        push(A.EITHER - 0.1, '11d: "How did that feel?" serif italic 64, baseline 200; capsules (pad 13.5) Easy x 260 to 352, Workable 368 to 526 (y 262), Effortful 260 to 403 (326), Uncomfortable 260 to 494 (390)', `${f1(q.sx, q.base)} | ${c.map((v) => f1(...v)).join(' | ')}`, '260.0, 200.0 | 260.0, 352.0, 262.0 | 368.0, 526.0, 262.0 | 260.0, 403.0, 326.0 | 260.0, 494.0, 390.0', { pass: near(q.base, 200, 1) && near(c[0][1], 352, 3) && near(c[1][0], 368, 3) && near(c[1][1], 526, 4) && near(c[2][1], 403, 3) && near(c[3][1], 494, 3) })
        push(A.EITHER - 0.1, '... "rest before you sing again" from x 417, baseline 334; "enough singing for today" from x 508, baseline 398, its ink to x 839 at most', f1(l1.sx, l1.base, l2.sx, l2.base, l2.x1), '417.0, 334.0, 508.0, 398.0, <= 839', { pass: near(l1.sx, 417, 3) && near(l1.base, 334, 1) && near(l2.sx, 508, 3) && near(l2.base, 398, 1) && l2.x1 <= 839 })
        const nm = gd.names.map(ink), gapB = (a, b) => Math.hypot(Math.max(b.x0 - a.x1, a.x0 - b.x1, 0), Math.max(b.y0 - a.y1, a.y0 - b.y1, 0))
        push(A.EITHER - 0.1, '129.6: "enough singing for today" to the nearest name, ink to ink (px, 40 or more); the names at ink-2 while the feel block is up', `${f1(Math.min(...nm.map((n) => gapB(l2, n))))} ${gd.names.map((e) => e.getAttribute('fill') === INK2 ? 'ink-2' : e.getAttribute('fill')).join(' ')}`, '>= 40 ink-2 x6', { pass: Math.min(...nm.map((n) => gapB(l2, n))) >= 40 && gd.names.every((e) => e.getAttribute('fill') === INK2) })
      }
      await seek(S, A.EITHER + 1.0)
      {
        const d = Q.docF.els.map(ink), e = ink(Q.either.el), b = Q.br.g.getBoundingClientRect()
        push(A.EITHER + 1.0, '... "either way: just listen to the next one" 32 px, baseline 455; its bracket at x 246, y 300 to 416; the doctor lines at full size, Inter 40, baselines 516 to 816, the last ink ending by y 828; the stop line gone', `${f1(e.sx, e.base, e.size)} | ${f1(b.x + b.width / 2, b.y, b.bottom)} | ${f1(d[0].base, d[6].base, d[0].size, Math.max(...d.map((q) => q.y1)))} ${Number(Q.stopF.div.style.opacity)}`, '260.0, 455.0, 32.0 | 246, 300, 416 | 516.0, 816.0, 40.0, <= 828 0', { pass: near(e.base, 455) && near(e.size, 32, 0.1) && near(b.y, 300, 3) && near(b.bottom, 416, 3) && near(d[0].base, 516) && near(d[6].base, 816) && Math.max(...d.map((q) => q.y1)) <= 828 && Number(Q.stopF.div.style.opacity) === 0 })
        push(A.EITHER + 1.0, '... "either way" over the doctor lines: its ink bottom to their first line\'s ink top (px; 129.7: 24 or more; the board 24.9)', f1(d[0].y0 - e.y1), '>= 24', { pass: d[0].y0 - e.y1 >= 24 })
        push(A.EITHER + 1.0, '129.9: before the mark the full-size lines stand at ink-2', fills(Q.docF), 'ink-2 x7', { pass: Q.docF.els.every((e) => e.getAttribute('fill') === INK2) })
      }

      /* 11e (LEAD-ANSWERS 141, item 5): the doctor lines alone through `rest`; the reading band is gone */
      const docBox = () => { const b = Q.docF.els.map(ink); return [Math.min(...b.map((q) => q.x0)), Math.min(...b.map((q) => q.y0)), Math.max(...b.map((q) => q.x1)), Math.max(...b.map((q) => q.y1))] }
      const scaleNow = () => { const m = /scale\(([\d.]+)\)/.exec(Q.docFF.div.style.transform); return m ? Number(m[1]) : 1 }
      await seek(S, A.REST + 0.01)
      push(A.REST + 0.01, '141 (11e): by `rest` everything else has cleared to the room (from b39\'s end, 0.3 s, linear): the feel block\'s layer, the world (the guide) and its type layer; the hosts on screen', `${Number(Q.feelF.div.style.opacity)} ${Number(document.querySelector(`#${S}-scene .layer.mid`).style.opacity)} ${Number(Q.tlay.div.style.opacity)} ${!!(Q.boxes.merc && Q.boxes.tavi)}`, '0 0 0 true')
      await seek(S, A.REST + Q.ALONE_IN + 0.05)
      {
        const b = docBox(), cx = (b[0] + b[2]) / 2, cy = (b[1] + b[3]) / 2
        push(A.REST + Q.ALONE_IN + 0.05, '... the doctor lines stand alone, centred in the frame at their full size (Inter 40), at 1.02 as they land: the block\'s ink centre, its scale, the band\'s alpha; every line ink', `${f1(cx, cy)} ${scaleNow().toFixed(3)} ${Q.rm.g.getAttribute('opacity')} | ${fills(Q.docF)}`, '960.0, 540.0 1.020 0 | ink x7', { pass: near(cx, 960, 1.5) && near(cy, 540, 1.5) && near(scaleNow(), 1.02, 0.002) && Q.docF.els.every((e) => e.getAttribute('fill') === INK) })
      }
      await seek(S, Q.BACK0 - 0.02)
      {
        const b = docBox(), cx = (b[0] + b[2]) / 2, cy = (b[1] + b[3]) / 2, u = Q.rm.lines.map((l) => l.el.g.getBoundingClientRect())
        push(Q.BACK0 - 0.02, '... settled to 1 by the glide back (the pause\'s last 0.6 s): centre, scale; both underlines drawn under their lines (y)', `${f1(cx, cy)} ${scaleNow().toFixed(3)} | ${u.map((r) => (r.y + r.height / 2).toFixed(1)).join(' ')}`, '960.0, 540.0 1.000 | 512.5 712.5', { pass: near(cx, 960, 1.5) && near(cy, 540, 1.5) && near(scaleNow(), 1, 0.001) && near(u[0].y + u[0].height / 2, 628 - 115.5, 1) && near(u[1].y + u[1].height / 2, 828 - 115.5, 1) })
      }
      await seek(S, Q.CLEAR1 + Q.CLEAR_D + 0.01)
      push(Q.CLEAR1 + Q.CLEAR_D + 0.01, '... the block back round them before "Easy" lights (s before it): the feel block, the world, its type layer; the lines at their place (first baseline 516)', `${(A.EASY - Q.CLEAR1 - Q.CLEAR_D).toFixed(2)} ${Number(Q.feelF.div.style.opacity)} ${Number(document.querySelector(`#${S}-scene .layer.mid`).style.opacity)} ${Number(Q.tlay.div.style.opacity)} ${ink(Q.docF.els[0]).base.toFixed(1)}`, '0.12 1 1 1 516.0', { pass: A.EASY - Q.CLEAR1 - Q.CLEAR_D >= 0 })
      await seek(S, A.REST_END - 0.05)
      {
        const u = Q.rm.lines.map((l) => l.el.g.getBoundingClientRect())
        push(A.REST_END - 0.05, '... both underlines drawn: "see a doctor" (line 3) and "get help straight away." (line 7), 2 px, 12 px under their baselines (628, 828)', u.map((r) => f1(r.x, r.right, r.y + r.height / 2)).join(' | '), 'x 260 to their ends, 628 and 828', { pass: near(u[0].y + u[0].height / 2, 628, 1) && near(u[1].y + u[1].height / 2, 828, 1) && u[0].width > 200 && u[1].width > 380 })
      }

      /* 11f */
      await seek(S, A.SECOND + 0.02)
      push(A.SECOND + 0.02, '11f: the feel block and the full-size doctor lines gone, wiped line by line (134): the largest alpha left among them', Math.max(PL.effA(Q.q.el), PL.effA(Q.either.el), ...Q.caps.map((c) => PL.effA(c.g)), ...Q.capLines.map(({ lab }) => PL.effA(lab.el)), ...Q.docF.els.map((e) => PL.effA(e))), 0, { tol: 0.001 })
      await seek(S, A.PLUS3 + 0.4)
      {
        const m = ink(gd.lines.mercB), tv = ink(gd.lines.taviB), pl = ink(gd.lines.plus), rs = ink(Q.resting.el)
        push(A.PLUS3 + 0.4, '... the turn\'s block back: "Your turn.", the status list (all ink-2), the stop line, the small doctor lines; "Resting? Just listen" baseline 399 (32 px)', `${op(Q.title.el)} ${op(Q.status.g)} ${fills(Q.status)} ${Number(Q.stopF.div.style.opacity)} ${Number(Q.docSF.div.style.opacity)} ${f1(rs.sx, rs.base, rs.size)}`, '1 1 ink-2 ink-2 ink-2 1 1 260.0, 399.0, 32.0')
        push(A.PLUS3 + 0.4, '... the stop line and the small doctor lines at their second-version places (462, 604), stepped down as "Resting? Just listen" landed', f1(ink(Q.stop.els[0]).base, ink(Q.docS.els[0]).base), '462.0, 604.0', { pass: near(ink(Q.stop.els[0]).base, 462, 0.6) && near(ink(Q.docS.els[0]).base, 604, 0.6) })
        push(A.PLUS3 + 0.4, '... "do = F3 · Merc" (581) and "do = F4 · Tavi" (638); D3 and D4 gone; "+3 semitones" from screen x 1448, on Merc\'s baseline, 36 px', `${f1(m.sx, m.base, tv.base)} ${op(gd.lines.mercA)} ${op(gd.lines.taviA)} ${f1(pl.sx, pl.base, pl.size)}`, '1068.0, 580.8, 638.4 0 0 1448.4, 580.8, 36.0', { pass: near(m.sx, 1068) && near(m.base, 581) && near(tv.base, 638) && op(gd.lines.mercA) === 0 && near(pl.sx, 1448.4) && near(pl.base, 581) })
      }
      await seek(S, A.LIFT + 1.0 + 0.05)
      {
        const bars = gd.path.bars.map((B) => { const r = B.fill.getBoundingClientRect(); return r.y + r.height / 2 })
        const want = G.PATH.rows.map((j) => scr(0, 500 - 24 * (j + 3))[1])
        const ghost = gd.ghostPath.g.getBoundingClientRect(), gw = scr(0, 500 - 24 * 9 - 8)[1]
        push(A.LIFT + 1.05, '... the path landed three rows up (from F): its bars\' centres on F-turn\'s rows (worst error, px); the names with it ("do" baseline on row 3); the ghost where it stood', `${Math.max(...bars.map((y, i) => Math.abs(y - want[i]))).toFixed(2)} ${f1(ink(gd.names[0]).base)} ${(+gd.ghostPath.g.getAttribute('opacity')).toFixed(2)} ${f1(ghost.y)}`, `0.00 ${f1(scr(0, 500 - 72 + 16.9)[1])} 1.00 ~${f1(gw)}`, { pass: Math.max(...bars.map((y, i) => Math.abs(y - want[i]))) < 0.5 && near(ink(gd.names[0]).base, scr(0, 500 - 72 + 16.9)[1], 1) && +gd.ghostPath.g.getAttribute('opacity') === 1 })
      }
      await seek(S, A.SING_F + 0.4)
      push(A.SING_F + 0.4, '... the ghost gone as the next note sounds', op(gd.ghostPath.g), 0)

      /* 11g */
      await seek(S, A.COUNT_F + 0.4)
      push(A.COUNT_F + 0.4, '11g: "Get ready"; the sweep parked at screen x 850 (F-sing), counter "1"; the do row (row 3) lit amber; "Resting? Just listen" and "Nothing listens" standing', `${fills(Q.status)} ${f1(sweepX())} "${gd.counter.textContent}" ${(+Q.doRow.getAttribute('opacity')).toFixed(2)} ${f1(Q.doRow.getBoundingClientRect().y + Q.doRow.getBoundingClientRect().height / 2)} ${op(Q.resting.el)} ${op(gd.nothing)}`, `ink-2 ink ink-2 850.0 "1" 1.00 ${f1(sing(0, 428)[1])} 1 1`)
      await seek(S, A.TURN_F_END + 0.35)
      push(A.TURN_F_END + 0.35, '... as the sweep ends it leaves with its counter, the status list, "Resting? Just listen" and "Nothing listens"', `${op(gd.sweep)} ${op(gd.counter)} ${op(Q.status.g)} ${op(Q.resting.el)} ${op(gd.nothing)}`, '0 0 0 0 0')

      /* 11h, 11i */
      await seek(S, A.DOCF2 + 1.4)
      {
        const d = Q.docF.els.map(ink), l2 = ink(Q.capLines[1].lab.el), cb = Q.caps[3].box.getBoundingClientRect()
        push(A.DOCF2 + 1.4, '133 (11h): the doctor lines glided up 42 px (baselines 474 to 774): their first line\'s ink to the Uncomfortable capsule\'s box (px, 12 or more; 26 of the 68), the last line\'s ink bottom', `${f1(d[0].base, d[6].base)} ${f1(d[0].y0 - cb.bottom)} ${f1(d[0].y0 - l2.y1)} ${f1(d[6].y1)}`, '474.0, 774.0 26.0 >= 12 <= 828', { pass: near(d[0].base, 474, 0.5) && near(d[6].base, 774, 0.5) && d[0].y0 - cb.bottom >= 24 && d[0].y0 - l2.y1 >= 12 })
      }
      push(A.DOCF2 + 1.4, '11h: asked again: the question, the four answers, Effortful and Uncomfortable lit with their lines; the doctor lines at full size; the stop line gone', `${op(Q.q.el)} ${Q.caps.map((c) => c.box.getAttribute('fill')).join(' ')} ${op(Q.capLines[0].lab.el)} ${op(Q.capLines[1].lab.el)} ${Number(Q.docFF.div.style.opacity)} ${Number(Q.stopF.div.style.opacity)} ${op(Q.either.el)} ${fills(Q.docF)}`, `1 rgb(13,17,23) rgb(13,17,23) ${CHIP} ${CHIP} 1 1 1 0 0 ${Array(7).fill('ink').join(' ')}`)
      await seek(S, A.UL2 + 0.7)
      {
        const u = Q.rm.lines.map((l) => l.el.g.getBoundingClientRect())
        push(A.UL2 + 0.7, '11i: the underlines drawn again in `feel`', u.map((r) => f1(r.width)).join(' '), 'full widths', { pass: u[0].width > 200 && u[1].width > 380 && op(Q.rm.g) === 0 })
      }

      /* 11j */
      await seek(S, A.CHIP + 0.5)
      {
        const one = ink(gd.one), ch = gd.chip.box.getBoundingClientRect()
        push(A.CHIP + 0.5, '11j: "one tune · two starting notes" x 1032 to 1487, baseline 686.4 (36 px); the chip "transpose" lit, x 1248 to 1445, y 406 to 470 (its stroke\'s centre line, 1.2x); the first version\'s ghost three rows under', `${f1(one.sx, one.ex, one.base, one.size)} | ${f1(ch.x, ch.right, ch.y, ch.bottom)} | ${(+gd.ghostPath.g.getAttribute('opacity')).toFixed(2)}`, '1032.0, 1487.0, 686.4, 36.0 | 1247.1, 1445.9, 405.1, 470.9 | 1.00', { pass: near(one.sx, 1032) && near(one.ex, 1487, 3) && near(one.base, 686.4) && near(ch.x, 1248, 1.5) && near(ch.right, 1445, 1.5) && near(ch.y, 406, 1.5) && near(ch.bottom, 470, 1.5) })
      }
      await seek(S, A.MARKS_OUT + 0.31)
      push(A.MARKS_OUT + 0.31, '... the marks of the turn gone by 442.41 (the chip stood 1.8 s); the doctor lines fading into the cut from 442.30', `${op(gd.path.g)} ${op(gd.chip.g)} ${op(gd.one)} ${op(Q.q.el)} ${Q.caps.map((c) => op(c.g)).join(' ')} ${op(gd.lines.mercB)} ${Number(Q.docFF.div.style.opacity)}`, '0 0 0 0 0 0 0 0 0 0.67', { pass: Number(Q.docFF.div.style.opacity) > 0.6 && op(gd.path.g) === 0 && op(gd.chip.g) === 0 })
      /* fix round (LEAD-ANSWERS 129) */
      // 129.2: F-sing through each of the viewer's lines: the guide's share of the frame, and the strip beside it
      for (const t of [A.TURN_D + 2, A.TURN_F + 2]) {
        await seek(S, t)
        const rb = rowsBox(), nm = gd.names.map(ink), cn = ink(gd.counter)
        const lines = [gd.lines.mercA, gd.lines.taviA, gd.lines.mercB, gd.lines.taviB, gd.lines.octave, gd.lines.plus, gd.nothing].filter((e) => PL.effA(e) > 0.05).map(ink)
        const x0 = Math.min(...nm.map((b) => b.x0)), y0 = Math.min(cn.y0, ...nm.map((b) => b.y0)), x1 = Math.max(rb[1], cn.x1), y1 = Math.max(...lines.map((b) => b.y1))
        const strip = [...Q.status.els, Q.resting.el, ...Q.stop.els, ...Q.docS.els].filter((e) => PL.effA(e) > 0.05).map(ink)
        const sx1 = Math.max(...strip.map((b) => b.x1))
        const area = ((x1 - x0) * (y1 - y0)) / (1920 * 1080), rowsArea = ((rb[1] - rb[0]) * (rb[3] - rb[2])) / (1920 * 1080)
        push(t, `129.2 at ${(L.scene(S).start + t).toFixed(2)} (F-sing): the rows; the guide with its names, counter and lines (box, of the width, of the 896 px above the caption band, of the frame); the rows alone (of the frame); the strip's right edge and its gap to the names`, `${f1(...rb)} | ${f1(x0, y0, x1, y1)} ${(100 * (x1 - x0) / 1920).toFixed(0)} %, ${(100 * (y1 - y0) / 896).toFixed(0)} %, ${(100 * area).toFixed(0)} % | ${(100 * rowsArea).toFixed(0)} % | ${f1(sx1, x0 - sx1)}`, '850, 1810, 130, 598 | 60 %, 83 % | strip <= 637, gap >= 12', { pass: near(rb[0], 850, 1) && near(rb[1], 1810, 1) && near(rb[2], 130, 1) && near(rb[3], 598, 1) && sx1 <= 637.5 && x0 - sx1 >= 12 && cn.x1 <= 1800 })
      }
      // 129.2, 129.3: every move of the turn parts the room's layers at their own rates; the frame's corners move
      for (const [t0, d, what, want] of [[A.SING_D, A.SING_D_END - A.SING_D, 'push to F-sing', [1.044, 1.136, 1.364, 1.25, 1.364, 1.346]], [A.PULL1, 0.8, 'pull to F-turn', [0.958, 0.88, 0.733, 0.8, 0.733, 0.743]], [A.SING_F, A.SING_F_END - A.SING_F, 'push to F-sing again', [1.044, 1.136, 1.364, 1.25, 1.364, 1.346]], [A.PULL2, 0.8, 'pull to F-turn, handing back the kit\'s rates', [0.930, 0.840, 0.733, 0.8, 0.733, 0.571]]]) {
        await seek(S, t0 - 0.01); const a = LAYERS.map(mat)
        await seek(S, t0 + d + 0.01); const b = LAYERS.map(mat)
        const k = LAYERS.map((n, i) => b[i][0] / a[i][0])
        let slow = 1e9
        for (let i = 1; i < 10; i++) {
          const ta = t0 + (d * (i - 0.5)) / 10, tb = t0 + (d * (i + 0.5)) / 10
          const mA = Q.cam.matrix(ta, 'mid'), mB = Q.cam.matrix(tb, 'mid')
          const p = [(0 - mA.e) / mA.a, (0 - mA.f) / mA.a]
          slow = Math.min(slow, Math.hypot(mB.a * p[0] + mB.e, mB.a * p[1] + mB.f) / (tb - ta))
        }
        push(t0, `129.3: the ${what} (${(L.scene(S).start + t0).toFixed(2)}, ${d.toFixed(1)} s): each layer's scale over the move; the frame's top-left corner's slowest speed over its middle 80 % (px a second, LEAD-ANSWERS 115: over 8)`, `${LAYERS.map((n, i) => `${n} ${k[i].toFixed(3)}`).join(', ')} | ${slow.toFixed(0)}`, `${LAYERS.map((n, i) => `${n} ${want[i].toFixed(3)}`).join(', ')} | > 8`, { pass: want.every((w, i) => near(k[i], w, 0.003)) && slow > 8 })
      }
      // 129.8: the marker on the current status line
      {
        const got = []
        for (const t of [A.SING_D + 0.5, A.COUNT_D + 0.5, A.TURN_D + 0.5, A.SING_F + 0.5, A.TURN_F + 0.5]) { await seek(S, t); got.push(`${(+Q.marker.getAttribute('cy')).toFixed(1)}@${(+Q.marker.getAttribute('opacity')).toFixed(2)}`) }
        push(A.SING_D, '129.8: the marker (ink dot r 6, x 238) on "Listen", "Get ready", "Sing with the line"; again in the second version (cy at baseline - 11, alpha)', got.join(' '), '259.0@1.00 302.0@1.00 345.0@1.00 259.0@1.00 345.0@1.00')
      }
      // 134: the swaps as a wipe by lines. Every 1/120 s through each window (both 60 fps phases): no outgoing line or mark
      // and incoming line within 12 px of each other (the scene's ink boxes, the board's model) both at 8 % or more; the
      // outgoing layers never rise; the wipe's span. The region's ink is measured on the clip (lab/s11-your-turn/polish/ink.py)
      {
        const W = Q.wipes
        const ty = (F) => { const m = /translate3d\(([-\d.]+)px, ([-\d.]+)px/.exec(F.div.style.transform || ''); return m ? +m[2] : 0 }
        const el1 = (k) => (k.startsWith('stop') ? Q.stop.els[+k.slice(4)] : k.startsWith('docS') ? Q.docS.els[+k.slice(4)] : Q.docF.els[+k.slice(3)])
        const el2 = (k) => (k === 'q' ? Q.q.el : k === 'either' ? Q.either.el : k === 'br' ? Q.br.g : k === 'title' ? Q.title.el : k.startsWith('cap') ? Q.caps[+k.slice(3)].g
          : k.startsWith('line') ? Q.capLines[+k.slice(4)].lab.el : k.startsWith('status') ? Q.status.els[+k.slice(6)] : el1(k))
        const near = (a, b) => Math.max(a[0] - b[2], b[0] - a[2]) < 12 && Math.max(a[1] - b[3], b[1] - a[3]) < 12
        const T0s = L.scene(S).start
        for (const [fa, fb, what, P, el, layers] of [
          // 401.45, 415.95 and 433.95 on the scratch clock: re-keyed by the final run to the wipes' own anchors (DOCF1, LEAVE, DOCF2) - 0.05
          [T0s + A.DOCF1 - 0.05, T0s + A.DOCF1 + 0.75, 'the stop line and small doctor lines out, the full-size doctor lines in', W.W1, el1, [Q.stopF, Q.docSF, Q.docFF]],
          [T0s + A.LEAVE - 0.05, T0s + A.LEAVE + 0.75, 'the feel block and full-size doctor lines out, the turn\'s block in', W.W2, el2, [Q.feelF]],
          [T0s + A.DOCF2 - 0.05, T0s + A.DOCF2 + 0.75, 'the stop line and small doctor lines out, the full-size doctor lines in (asked again)', W.W1, el1, [Q.stopF, Q.docSF]],
        ]) {
          const T0 = L.scene(S).start
          const pairs = []
          for (const o of P.outs) for (const i of P.ins) if (near(o.b, i.b)) pairs.push([o.k, i.k])
          let both = 0, n = 0, worst = '', moved = 0
          let y0 = null
          for (let f = Math.ceil((fa - T0) * 120 - 1e-6); f <= Math.floor((fb - T0) * 120 + 1e-6); f++) {
            await seek(S, f / 120)
            n++
            if (!y0) y0 = layers.map(ty)
            for (const [ko, ki] of pairs) {
              const ao = PL.effA(el(ko)), ai = PL.effA(el(ki))
              if (ao >= 0.08 && ai >= 0.08) { both++; worst = `${(T0 + f / 120).toFixed(3)} ${ko} ${ao.toFixed(2)} / ${ki} ${ai.toFixed(2)}` }
            }
            layers.forEach((F, j) => { if (Math.abs(ty(F) - y0[j]) > 0.01 && !(fa > 415 && F === Q.stopF)) moved++ })
          }
          push(fa - T0, `134, ${fa.toFixed(2)} to ${fb.toFixed(2)}: ${what}: ${pairs.length} outgoing/incoming pairs within 12 px; over ${n} steps of 1/120 s, steps with a pair both at 8 % or more; the outgoing layers' moves (no rise)`, `${both} ${worst} | ${moved}`, '0 | 0', { pass: both === 0 && moved === 0 })
        }
        push(A.DOCF1, `134: the wipes' spans: W1 (401.50, 434.00) out ${Math.min(...Object.values(W.W1.o)).toFixed(3)} to ${W.W1.outEnd.toFixed(3)}, in ${Math.min(...Object.values(W.W1.n)).toFixed(3)} to ${W.W1.end.toFixed(3)}; W2 (416.00) out to ${W.W2.outEnd.toFixed(3)}, in ${Math.min(...Object.values(W.W2.n)).toFixed(3)} to ${W.W2.end.toFixed(3)} (s after the start); 11h's glide from the last landing`, `${(L.scene(S).start + W.GLIDE0).toFixed(3)}`, (L.scene(S).start + A.DOCF2 + W.W1.end).toFixed(3))
      }
      // 133 (11g): "Your turn." off the lifted path's "la" at F-sing: the clear space (40 or more) and the baselines
      for (const t of [A.SING_F_END, A.TURN_F + 2]) {
        await seek(S, t)
        const ti = ink(Q.title.el), la = ink(gd.names[5])
        const gap = Math.hypot(Math.max(la.x0 - ti.x1, ti.x0 - la.x1, 0), Math.max(la.y0 - ti.y1, ti.y0 - la.y1, 0))
        push(t, `133 (11g) at ${(L.scene(S).start + t).toFixed(2)} (F-sing): "Your turn." (glided down 20 px) to "la", ink to ink (px, 40 or more); their baselines apart (px); the title to the status list (px, 12 or more)`, `${f1(gap)} ${f1(ti.base - la.base)} ${f1(ink(Q.status.els[0]).y0 - ti.y1)}`, '48.7 46.6 26.0', { pass: gap >= 40 && ti.base - la.base >= 40 && ink(Q.status.els[0]).y0 - ti.y1 >= 12 })
      }
      // 128: seek order after the pushes and pulls, with the type laid out again (a dx naming the scale)
      for (const [t, before] of [[A.SING_D_END + 0.4, 10], [A.PULL1 + 1.2, A.TURN_D + 1], [A.SING_F + 2.4, 30], [A.TURN_F + 2, 5], [A.D - 0.5, A.TURN_F + 1]]) {
        await seek(S, t); const a = [...PL.sigs(S), PL.layers(S), LAYERS.map((n) => mat(n).join(',')).join(' '), Q.tlay.div.style.transform]
        await seek(S, before); await seek(S, t); const b = [...PL.sigs(S), PL.layers(S), LAYERS.map((n) => mat(n).join(',')).join(' '), Q.tlay.div.style.transform]
        const d = PL.diff(a, b)
        push(t, `128: seek order: the visible DOM at ${t.toFixed(2)} seeked to directly and after ${before.toFixed(2)}: marks only one way`, `${d.onlyA.length} / ${d.onlyB.length} of ${a.length}`, `0 / 0 of ${a.length}`)
        for (const x of [...d.onlyA.map((v) => 'direct: ' + v), ...d.onlyB.map((v) => 'after: ' + v)].slice(0, 6)) push(t, '...', x, '-', { pass: true })
      }

      /* the matched cut: the guide's empty rows on F-turn's pixels (L.RECAP.FROM) */
      await seek(S, A.D)
      {
        const rb = rowsBox(), F = L.RECAP.FROM
        const h = gd.rows.map((r) => r.fill.getBoundingClientRect().height)
        push(A.D, 'last frame: the guide\'s rows x 1032 to 1800, y 150 to 524.4, thirteen rows of 28.8 (L.RECAP.FROM)', `${f1(...rb)} ${f1(Math.min(...h), Math.max(...h))}`, `${f1(F.x0, F.x1, F.y0, F.y1)} 28.8, 28.8`, { pass: near(rb[0], F.x0) && near(rb[1], F.x1) && near(rb[2], F.y0) && near(rb[3], F.y1, 2) && Math.abs(Math.min(...h) - 28.8) < 0.1 })
        const sig = PL.sigs(S).filter((s) => !/^(host|floor)/.test(s))
        const rowsOnly = sig.filter((s) => /^rect /.test(s) && /fill rgb\(230,237,243\)@0\.(0[0-9]|24)/.test(s))
        push(A.D, '129.5: the rows\' 1 px lines at 24 % into the cut (risen from 6 % over 442.10 to 442.40), their fills 2.5 %', `${(+gd.rows[0].line.getAttribute('fill-opacity') * op(gd.rows[0].fill.parentNode)).toFixed(3)} ${gd.rows[1].fill.getAttribute('fill-opacity')}`, '0.240 0.0250')
        push(A.D, '... the room at the kit\'s own F-turn, as S12\'s L.roomCut draws it (layer scales; back and floor at rest)', LAYERS.map((n) => `${n} ${mat(n)[0].toFixed(3)}`).join(', '), 'back 1.000, far 1.050, under 1.320, mid 1.200, near 1.320, floor-layer 1.000', { pass: [1, 1.05, 1.32, 1.2, 1.32, 1].every((w, i) => near(mat(LAYERS[i])[0], w, 0.001)) })
        push(A.D, '... nothing else of the turn on screen (marks over 2 % alpha other than the rows\' fills and hairlines)', sig.length - rowsOnly.length, 0, { tol: 0 })
        push(A.D, '... the hosts at Corners', f1(Q.boxes.merc.x0, Q.boxes.merc.x1, Q.boxes.tavi.x0, Q.boxes.tavi.x1), '30.5, 189.5, 1720.5, 1879.5')
      }
      return rows
    },
  }
})()
