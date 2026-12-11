// scenes: s09-names s10-sing
// S10's checks (HANDOFFS § The guide and the turn, § The cuts S9 to S10 and S10 to S11, § Framings F-turn; STORYBOARD
// 10a to 10g and § Build checks). Run with group D's copy of the probe: node lab/s10-sing/probe.mjs s10-sing
;(function () {
  const { f1, near, cen, rect, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's10-sing', Q = window.__sceneProbe[S], A = Q.at, G = L.GUIDE, rows = []
      const gd = Q.gd
      const op = (el) => +el.getAttribute('opacity')
      const push = (at, name, got, want, extra = {}) => rows.push({ at, name, got, want, ...extra })
      const rowsBox = () => { const rs = gd.rows.map((r) => r.fill.getBoundingClientRect()); return [Math.min(...rs.map((b) => b.x)), Math.max(...rs.map((b) => b.right)), Math.min(...rs.map((b) => b.y)), Math.max(...rs.map((b) => b.bottom))] }
      const inkOf = (el) => { const b = ink(el); return [b.x0, b.x1, b.y0, b.y1, b.base] }
      // fix round (LEAD-ANSWERS 129): the room's layers' own scales, read from the transforms the scene set
      const LAYERS = ['back', 'far', 'under', 'mid', 'near', 'floor-layer']
      const mat = (n) => { const m = (document.querySelector(`#${S}-scene > .layer.${n}`).style.transform || '').match(/matrix\(([^)]+)\)/); return m ? m[1].split(',').map(Number) : [1, 0, 0, 1, 0, 0] }
      const lineA = () => +gd.rows[0].line.getAttribute('fill-opacity') * op(gd.rows[0].fill.parentNode)

      /* the cut on sing: S9's last frame against S10's first */
      await PL.cut(seek, 's09-names', S, rows, 'the chart at P5c, thirteen rows, the octave\'s pair, its measure (ticks only) and labels; the board, three rows')
      await seek(S, 0)
      push(0, 'frame 0: the rows (the guide\'s, on the chart\'s P5c rects) x 380 to 1660, y 110 to 500', f1(...rowsBox()), '380.0, 1660.0, 110.0, 500.0')
      push(0, '... the octave\'s beads at (940, 485) and (1100, 125); its measure at full; A3 and A4 at full; the board open, its words at full', `${f1(...cen(Q.ch.lines.oct.beads[0].b.core).slice(0, 2), ...cen(Q.ch.lines.oct.beads[1].b.core).slice(0, 2))} ${op(Q.gmO.g)} ${op(Q.a3.el)} ${op(Q.a4.el)} ${op(Q.bd.g)}`, '940.0, 485.0, 1100.0, 125.0 1 1 1 1')

      /* 10a */
      await seek(S, A.SING + 0.25)
      push(A.SING + 0.25, '10a: by sing + 0.2 the rows\' fills at 25 %, their 1 px lines at 24 % (129.1), the board\'s words and the octave\'s labels hidden; the strokes at 10 %, or 0 where they cross the title\'s ink (beads A3 A4, measure, panel cut?)', `${op(gd.rows[0].fill.parentNode)} ${lineA().toFixed(3)} ${op(Q.a3.el)} ${op(Q.bd.rows[0].parts[0].el)} ${op(Q.bd.heading.el)} ${op(Q.bd.g)} cuts ${Q.cuts.beads.join(' ')} ${Q.cuts.measure} ${Q.cuts.panel}`, '0.25 0.240 0 0 0 0.1 cuts ...', { pass: near(lineA(), 0.24, 0.002) })
      // 129.1: every 60 fps frame from sing + 0.115 to past the title's landing and the names (film 353.90 to 358.50 on the
      // scratch clock; re-keyed to the scene's own anchors by the final run): the rows' lines, the card and "Your turn."
      {
        const T0 = L.scene(S).start, f0 = Math.ceil((A.SING + 0.115) * 60), f1_ = Math.floor((Math.max(A.NAMES_IN, A.TITLE + 0.3) + 0.05) * 60)
        let minLine = 1, minPres = 1, presAt = 0, n = 0
        const near0 = []
        for (let f = f0; f <= f1_; f++) {
          const t = f / 60
          await seek(S, t)
          const la = lineA(), ca = PL.effA(Q.card.titleEl), ta = op(Q.title.el)
          if (t >= A.SING + 0.2 - 1e-6 && t <= A.NAMES_IN + 1e-6) minLine = Math.min(minLine, la)
          if (t >= A.CARD_IN + 0.5 && t <= A.TITLE + 0.3) { const pr = Math.max(ca, ta); if (pr < minPres) { minPres = pr; presAt = t } }
          if (Math.abs(t - A.TITLE) < 0.06) near0.push(`${(T0 + t).toFixed(3)}: card ${ca.toFixed(3)} title ${ta.toFixed(3)}`)
          n++
        }
        push(A.SING, `10a, 10b (129.1): ${n} frames (1/60 s) from ${(T0 + f0 / 60).toFixed(2)} to ${(T0 + f1_ / 60).toFixed(2)}: the rows\' lines\' least alpha from 353.99 to 358.45 (2.0:1 at 0.24); the least of the card\'s and the title\'s alpha from the card in to the title landed (no empty frame), and where`, `${minLine.toFixed(3)} / ${minPres.toFixed(3)} at ${(T0 + presAt).toFixed(3)}`, '>= 0.22 / > 0.05', { pass: minLine >= 0.22 && minPres > 0.05 })
        for (const x of near0) push(A.TITLE, '... the handover, frame by frame', x, '-', { pass: true })
      }
      await seek(S, A.CARD_IN + 1.0)
      push(A.CARD_IN + 1.0, '... the card "Sing it" (no numeral) in, 170 px', `${Q.card.numEl} ${Q.card.titleEl.textContent} ${op(Q.card.g)} ${getComputedStyle(Q.card.titleEl).fontSize}`, 'null Sing it 1 170px')

      /* 10b */
      await seek(S, A.TITLE + 0.3)
      push(A.TITLE + 0.3, '10b: the wipe: the rows x 807 to 1660; the board and the octave gone', `${f1(...rowsBox())} ${op(Q.bd.g)} ${op(Q.gmO.g)}`, '807.0, 1660.0, 110.0, 500.0 0 0')
      push(A.TITLE + 0.3, '... "Your turn." serif italic 96, x 260 to 621, y 131 to 201 (ink)', f1(...inkOf(Q.title.el).slice(0, 4)), '260, 621, 131, 201', { pass: near(ink(Q.title.el).x0, 260, 4) && near(ink(Q.title.el).x1, 621, 3) && near(ink(Q.title.el).y0, 131, 3) && near(ink(Q.title.el).y1, 201, 3) })
      await seek(S, A.NAMES_IN + 0.4)
      push(A.NAMES_IN + 0.4, '... the glide landed: the guide x 1000 to 1640, y 200 to 512', f1(...rowsBox()), '1000.0, 1640.0, 200.0, 512.0')
      {
        const nm = gd.names.map((el) => { const b = ink(el); return [b.ex, b.base] })
        const want = G.NAMES.text.map((_, i) => [G.NAMES.x[i], 500 - 24 * G.NAMES.rows[i] + 16.9])
        const err = Math.max(...nm.map((p, i) => Math.max(Math.abs(p[0] - want[i][0]), Math.abs(p[1] - want[i][1]))))
        push(A.NAMES_IN + 0.4, '... the six names right-aligned x 986 / 920, baseline = row centre + 16.9, at ink-2: worst error (px), fill', `${err.toFixed(2)} ${gd.names[0].getAttribute('fill')}`, '0.00 rgb(168,179,191)', { pass: err < 1 && gd.names[0].getAttribute('fill') === 'rgb(168,179,191)' })
      }
      await seek(S, A.NOTHING + 0.4)
      push(A.NOTHING + 0.4, '... "Nothing listens" 30 px, x 1000, baseline 645', f1(ink(gd.nothing).sx, ink(gd.nothing).base, ink(gd.nothing).size), '1000.0, 645.0, 30.0')

      /* 10d: the small doctor lines in the block's next place, stepping down as the later lines land (129, small ones) */
      {
        const got = []
        for (const t of [A.DOC_S + 0.5, A.WAYS[0] + 0.05, A.LEVEL + 0.05, A.STOP + 0.05]) { await seek(S, t); got.push(ink(Q.docS.els[0]).base) }
        push(A.DOC_S + 0.5, '10d: the small doctor lines\' first baseline after they land, after the ways, after the level, after the stop line (491, 526, 572, 649: no hole)', f1(...got), '491.0, 526.0, 572.0, 649.0', { pass: got.every((v, i) => near(v, [491, 526, 572, 649][i], 0.6)) })
        await seek(S, A.DOC_S + 0.5)
        const k = Q.conds.els.map(ink), d0 = ink(Q.docS.els[0])
        push(A.DOC_S + 0.5, '... under the conditions: their last line\'s ink to the doctor lines\' first (px; board 12.8); the last condition reads "feels like hard work"', `${f1(d0.y0 - k[3].y1)} "${Q.conds.els[3].textContent}"`, '>= 12 "talking or singing feels like hard work"', { pass: d0.y0 - k[3].y1 >= 12 && Q.conds.els[3].textContent === 'talking or singing feels like hard work' })
      }

      /* 10c to 10f: the care block, every line, at 10f */
      await seek(S, A.STOP + 1.0)
      {
        const b = (el) => ink(el)
        const c = Q.comfort.els.map(b), k = Q.conds.els.map(b), s = Q.stop.els.map(b), d = Q.docS.els.map(b)
        push(A.STOP + 1.0, '10f: the comfort line x 310, baselines 264, 306; to x 796', f1(c[0].sx, c[0].base, c[1].base, Math.max(c[0].x1, c[1].x1)), '310.0, 264.0, 306.0, 796.0', { pass: near(c[0].sx, 310) && near(c[0].base, 264) && near(c[1].base, 306) && Math.max(c[0].x1, c[1].x1) <= 798 })
        push(A.STOP + 1.0, '... the conditions x 260, baselines 348 to 450; the ways 491; the level 526; the stop line 572, 614', f1(k[0].sx, k[0].base, k[3].base, b(Q.ways.el).base, b(Q.level.el).base, s[0].base, s[1].base), '260.0, 348.0, 450.0, 491.0, 526.0, 572.0, 614.0')
        push(A.STOP + 1.0, '... the doctor lines, small: baselines 649 to 819; ink within x 260 to 761; last ink bottom 825', f1(d[0].base, d[5].base, Math.min(...d.map((q) => q.x0)), Math.max(...d.map((q) => q.x1)), d[5].y1), '649.0, 819.0, 260, <= 761, 825', { pass: near(d[0].base, 649) && near(d[5].base, 819) && Math.max(...d.map((q) => q.x1)) <= 762 && d[5].y1 <= 828 })
        const mV = Q.cam.matrix(A.STOP + 1.0, 'mid'), wv = (el) => { const q = ink(el); return { sx: (q.sx - mV.e) / mV.a, ex: (q.ex - mV.e) / mV.a, base: (q.base - mV.f) / mV.a } }
        push(A.STOP + 1.0, '... the voices\' lines (F0 px: the camera is in 141\'s slow push): "do = D3 · Merc" x 1030 to 1331 baseline 559, "do = D4 · Tavi" 607, "an octave up" x 1347 to 1519', f1(wv(gd.lines.mercA).sx, wv(gd.lines.mercA).ex, wv(gd.lines.mercA).base, wv(gd.lines.taviA).base, wv(gd.lines.octave).sx, wv(gd.lines.octave).ex), '1030.0, 1331.0, 559.0, 607.0, 1347.0, 1519.0', { pass: near(wv(gd.lines.mercA).sx, 1030) && near(wv(gd.lines.mercA).ex, 1331) && near(wv(gd.lines.octave).sx, 1347) && near(wv(gd.lines.octave).ex, 1519, 3) })
        // HANDOFFS' provisional values (the care block's lines at F0, 12.3 to 12.9 px; "mi" and "fa" 12.5 px): ink to ink
        const gap = (a, b) => Math.max(b.y0 - a.y1, a.y0 - b.y1, b.x0 - a.x1, a.x0 - b.x1)
        const cb = Q.comfort.els.map(b), kb = Q.conds.els.map(b)
        const nm = gd.names.map(b)
        push(A.STOP + 1.0, 'provisional: ink gaps (px): the comfort line over the conditions; the conditions over the ways; the ways over the level; the level over the stop line; the stop line over the small doctor lines; "mi" and "fa"', f1(gap(cb[1], kb[0]), gap(kb[3], b(Q.ways.el)), gap(b(Q.ways.el), b(Q.level.el)), gap(b(Q.level.el), s[0]), gap(s[1], d[0]), gap(nm[2], nm[3])), 'each >= 12 (board 12.3, 12.9, 12.9, 12.9, 12.6, 12.5)', { pass: [gap(cb[1], kb[0]), gap(kb[3], b(Q.ways.el)), gap(b(Q.ways.el), b(Q.level.el)), gap(b(Q.level.el), s[0]), gap(s[1], d[0]), gap(nm[2], nm[3])].every((v) => v >= 12) })
        push(A.STOP + 1.0, '... the names lit to ink (370.37, do to la), the three ways\' parts lit', `${gd.names.map((e) => e.getAttribute('fill')).join(' ')} | ${Q.wayParts.map((e) => e.getAttribute('fill')).join(' ')}`, `${Array(6).fill('rgb(230,237,243)').join(' ')} | ${Array(3).fill('rgb(230,237,243)').join(' ')}`)
      }

      /* 10g: the close; the push */
      await seek(S, A.PUSH - 0.05)
      {
        const s = Q.nStop.els.map(ink), d = Q.nDoc.els.map(ink), st = Q.status.els.map(ink)
        push(A.PUSH - 0.05, '10g: the closed block, a narrow strip (129.2): status list baselines 270, 313, 356; the stop line in three lines 419, 461, 503; the small doctor lines in seven, 561 to 765; ink to x 637; the comfort line, conditions, ways, level and the wide stop line and doctor lines gone', f1(st[0].base, st[1].base, st[2].base, s[0].base, s[1].base, s[2].base, d[0].base, d[6].base, Math.max(...s.map((q) => q.x1), ...d.map((q) => q.x1))) + ` ${op(Q.comfort.g)} ${op(Q.conds.g)} ${op(Q.ways.el)} ${op(Q.level.el)} ${op(Q.icon)} ${op(Q.stop.g)} ${Number(Q.docF.div.style.opacity)}`, '270.0, 313.0, 356.0, 419.0, 461.0, 503.0, 561.0, 765.0, <= 637 0 0 0 0 0 0 0', { pass: near(s[0].base, 419, 0.6) && near(s[2].base, 503, 0.6) && near(d[0].base, 561, 0.6) && near(d[6].base, 765, 0.6) && Math.max(...s.map((q) => q.x1), ...d.map((q) => q.x1)) <= 637.5 && op(Q.stop.g) === 0 && Number(Q.docF.div.style.opacity) === 0 })
      }
      // LEAD-ANSWERS 145 (item 5): the close as the wipe by lines (134). Every 1/120 s from 381.15 to 382.05 (both 60 fps
      // phases): no outgoing line and incoming line within 12 px of each other (their ink boxes, the board's model) both at
      // 8 % or more; the narrow lines' layers never move (no rise, no jump); the wipe's span
      {
        const W = Q.wipe, T0 = L.scene(S).start
        const ty = (F) => { const m = /translate3d\(([-\d.]+)px, ([-\d.]+)px/.exec(F.div.style.transform || ''); return m ? +m[2] : 0 }
        const el = (k) => (k === 'icon' ? Q.icon : k === 'ways' ? Q.ways.el : k === 'level' ? Q.level.el : k.startsWith('com') ? Q.comfort.els[+k.slice(3)]
          : k.startsWith('cond') ? Q.conds.els[+k.slice(4)] : k.startsWith('stop') ? Q.stop.els[+k.slice(4)] : k.startsWith('docS') ? Q.docS.els[+k.slice(4)]
          : k.startsWith('nStop') ? Q.nStop.els[+k.slice(5)] : Q.nDoc.els[+k.slice(4)])
        const nr = (a, b) => Math.max(a[0] - b[2], b[0] - a[2]) < 12 && Math.max(a[1] - b[3], b[1] - a[3]) < 12
        const pairs = []
        for (const o of W.outs) for (const i of W.ins) if (nr(o.b, i.b)) pairs.push([o.k, i.k])
        let both = 0, n = 0, worst = '', moved = 0, y0 = null, maxIn = 0
        for (let f = Math.ceil((A.CLOSE - 0.05) * 120 - 1e-6); f <= Math.floor((A.STATUS + 0.1) * 120 + 1e-6); f++) {   // 381.15 to 382.05 on the scratch clock; re-keyed to CLOSE and STATUS by the final run
          await seek(S, f / 120)
          n++
          const ys = [Q.nStopF, Q.nDocF].map(ty)
          if (!y0) y0 = ys
          if (ys.some((y, k) => Math.abs(y - y0[k]) > 0.01)) moved++
          for (const [ko, ki] of pairs) {
            const ao = PL.effA(el(ko)), ai = PL.effA(el(ki))
            if (ao >= 0.08 && ai >= 0.08) { both++; worst = `${(T0 + f / 120).toFixed(3)} ${ko} ${ao.toFixed(2)} / ${ki} ${ai.toFixed(2)}` }
          }
        }
        push(A.CLOSE - 0.05, `145, ${(T0 + A.CLOSE - 0.05).toFixed(2)} to ${(T0 + A.STATUS + 0.1).toFixed(2)}: the block's close as the wipe by lines (134): ${pairs.length} outgoing/incoming pairs within 12 px; over ${n} steps of 1/120 s, steps with a pair both at 8 % or more; the narrow layers' moves (no rise, no jump)`, `${both} ${worst} | ${moved}`, '0 | 0', { pass: both === 0 && moved === 0 })
        push(A.CLOSE, `145: the wipe's span from "to" (${(T0 + A.CLOSE).toFixed(3)}): out ${Math.min(...Object.values(W.o)).toFixed(3)} to ${W.outEnd.toFixed(3)}, in ${W.inStart.toFixed(3)} to ${W.end.toFixed(3)} s; the status list after it`, `${(W.end <= A.STATUS - A.CLOSE) ? 'yes' : 'no'}`, 'yes')
      }
      // 129.3: the push parts the room's layers at their own rates (scale at F-turn over scale at F0, from the transforms)
      {
        await seek(S, Q.SETTLE - 0.01); const a = LAYERS.map(mat)
        await seek(S, Q.SETTLE + Q.SETTLE_D + 0.01); const m = LAYERS.map(mat)
        await seek(S, A.PUSH + A.PUSH_D + 0.01); const b = LAYERS.map(mat)
        const k = LAYERS.map((n, i) => b[i][0] / a[i][0]), k1 = LAYERS.map((n, i) => m[i][0] / a[i][0])
        push(Q.SETTLE, '10f (141, item 2): the slow push of 3 % over "Stop" to "to start you": each layer\'s scale over it, at the turn\'s rates (back, far, under, mid, near, floor-layer)', LAYERS.map((n, i) => `${n} ${k1[i].toFixed(4)}`).join(', '), 'back 1.0045, far 1.0150, under 1.0480, mid 1.0300, near 1.0480, floor-layer 1.0450', { pass: [1.0045, 1.015, 1.048, 1.03, 1.048, 1.045].every((w, i) => near(k1[i], w, 0.0005)) })
        push(Q.SETTLE, '... it runs from "Stop" to "to" (s) and ends before the push (s between)', `${f1(Q.SETTLE - A.STOP, Q.SETTLE_D)} ${(A.PUSH - Q.SETTLE - Q.SETTLE_D).toFixed(2)}`, '0.0, 6.3 1.30', { pass: A.PUSH > Q.SETTLE + Q.SETTLE_D })
        push(A.PUSH, '10g (129.3): from F0, through the slow push, to F-turn: each layer\'s scale over the two moves (back = the far glows, far = the staves, under = the bokeh, mid = the guide, near = the dust, floor-layer = the floor, about its horizon y 840)', LAYERS.map((n, i) => `${n} ${k[i].toFixed(3)}`).join(', '), 'back 1.030, far 1.100, under 1.320, mid 1.200, near 1.320, floor-layer 1.300', { pass: [1.03, 1.1, 1.32, 1.2, 1.32, 1.3].every((w, i) => near(k[i], w, 0.002)) })
        const fl = b[5], horizon = fl[3] * 840 + fl[5]
        push(A.PUSH, '... the floor\'s horizon stays at y 840 (the hosts stand on it)', f1(horizon), '840.0', { pass: near(horizon, 840, 0.1) })
        await seek(S, A.PUSH + A.PUSH_D / 2)
        const q = (c) => Number(document.querySelector(`#${S}-scene .${c}`).style.opacity)
        push(A.PUSH + A.PUSH_D / 2, '... at its middle the bokeh and the staves are lifted (their alpha; 0.2 and 0.25 at rest)', `${q('bokeh').toFixed(2)} ${q('staves').toFixed(2)}`, '> 0.2, > 0.25', { pass: q('bokeh') > 0.2 && q('staves') >= 0.25 })
      }
      await seek(S, A.D)
      {
        const rb = rowsBox(), m = ink(gd.lines.mercA), tv = ink(gd.lines.taviA), no = ink(gd.nothing), oc = ink(gd.lines.octave)
        push(A.D, 'last frame, F-turn: the guide x 1032 to 1800, y 150 to 524.4', f1(...rb), '1032.0, 1800.0, 150.0, 524.4')
        push(A.D, '... its lines at baselines 581, 638, 684 (58 px); "an octave up" ends x 1655', f1(m.base, tv.base, no.base, m.size, oc.ex), '581.0, 638.0, 684.0, 58.0, 1655.0', { pass: near(m.base, 581) && near(tv.base, 638) && near(no.base, 684) && near(m.size, 57.6, 1) && near(oc.ex, 1655, 3) })
        {
          const nm = gd.names.map(ink), gap = (a, b) => Math.max(b.y0 - a.y1, a.y0 - b.y1, b.x0 - a.x1, a.x0 - b.x1)
          push(A.D, '... "mi" and "fa" at F-turn, ink to ink (board 14.9)', f1(gap(nm[2], nm[3])), '>= 12', { pass: gap(nm[2], nm[3]) >= 12 })
        }
        push(A.D, '... the names start at x 879 (58 px)', f1(Math.min(...gd.names.map((e) => ink(e).sx))), '879', { pass: near(Math.min(...gd.names.map((e) => ink(e).sx)), 879, 3) })
        push(A.D, '... the type layer rastered at F-sing\'s 1.5x (CSS scale 1.2 / 1.5)', Number(Q.tlay.div.style.transform.match(/matrix\(([\d.]+)/)[1]), 0.8, { tol: 1e-4 })
        push(A.D, '... the hosts at Corners: Merc x 30.5 to 189.5, Tavi x 1720.5 to 1879.5, y 648 to 840', f1(Q.boxes.merc.x0, Q.boxes.merc.x1, Q.boxes.tavi.x0, Q.boxes.tavi.x1, Q.boxes.merc.y0, Q.boxes.merc.y1), '30.5, 189.5, 1720.5, 1879.5, 648.0, 840.0')
      }
      // seek order (LEAD-ANSWERS 116): the visible DOM at 30.59 and 30.55 seeked to directly, and after 10 or 29.45 (the
      // marks, their screen boxes to 0.1 px, paints and alphas, and the room's layer transforms)
      for (const [t, before] of [[A.D, 10], [A.D - 0.04, A.PUSH + 0.59]]) {
        await seek(S, t); const a = [...PL.sigs(S), PL.layers(S), Q.tlay.div.style.transform]
        await seek(S, before); await seek(S, t); const b = [...PL.sigs(S), PL.layers(S), Q.tlay.div.style.transform]
        const d = PL.diff(a, b)
        push(t, `seek order: the visible DOM at ${t.toFixed(2)} seeked to directly and after ${before.toFixed(2)}: marks only one way`, `${d.onlyA.length} / ${d.onlyB.length} of ${a.length}`, `0 / 0 of ${a.length}`)
        for (const x of [...d.onlyA.map((v) => 'direct: ' + v), ...d.onlyB.map((v) => 'after: ' + v)].slice(0, 8)) push(t, '...', x, '-', { pass: true })
      }
      return rows
    },
  }
})()
