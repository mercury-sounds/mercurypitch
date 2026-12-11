// scenes: s02-title s03-promise
// S3's checks (HANDOFFS § The promise, § Framings F-start, § Camera moves, § The cuts S2 to S3 and S3 to S4;
// tools/board-geom.py's notes for the three labels as they land; LEAD-ANSWERS 107, the rows' left edge, and 108, the
// kicker, the labels' one left edge and the second start).
;(function () {
  const cen = (el) => { const r = el.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2, r.width / 2] }
  // a text's ink box on screen, the board's model (L.measure), and its size on screen
  const ink = (el) => {
    const cs = getComputedStyle(el), size = parseFloat(cs.fontSize)
    const m = L.measure(el.textContent, { size, family: 'outfit', weight: parseInt(cs.fontWeight, 10) || 600 })
    const p = el.getStartPositionOfChar(0), M = el.getScreenCTM()
    const q = (x, y) => [M.a * x + M.c * y + M.e, M.b * x + M.d * y + M.f]
    const a = q(p.x + m.left, p.y - m.top), b = q(p.x + m.end, p.y + m.bot)
    return { x0: a[0], y0: a[1], x1: b[0], y1: b[1], base: q(p.x, p.y)[1], size: size * Math.hypot(M.a, M.b) }
  }
  const f1 = (...v) => v.map((x) => x.toFixed(1)).join(', ')
  const near = (v, w, tol = 2) => Math.abs(v - w) <= tol
  window.__probe = {
    async run(seek) {
      const S2 = window.__sceneProbe['s02-title'], S3 = window.__sceneProbe['s03-promise']
      const A = S3.A, rows = []
      const D2 = L.dur('s02-title')
      const beads = () => S3.ch.lines.line.beads.map((b) => cen(b.b.core))
      const rowsBox = (ch) => { const r = [...ch.units.querySelectorAll('.rows > g')].filter((g) => +g.getAttribute('opacity') > 0.5).map((g) => g.getBoundingClientRect()); return [Math.min(...r.map((b) => b.x)), Math.max(...r.map((b) => b.right)), Math.min(...r.map((b) => b.y)), Math.max(...r.map((b) => b.bottom))] }

      /* the cut S2 to S3: both scenes at film 44.30 */
      await seek('s02-title', D2); await seek('s03-promise', 0)
      const b2 = cen(S2.title.bead.core), b3 = cen(S3.bead.core)
      rows.push({ at: 0, name: 'cut S2 to S3: the bead in flight, S2 at its end against S3 at 0 (distance, px)', got: Math.hypot(b2[0] - b3[0], b2[1] - b3[1]), want: 0, tol: 0.05 })
      rows.push({ at: 0, name: '... its place and radius on screen (S3)', got: f1(...b3), want: f1(...b2), pass: near(b3[2], b2[2], 0.05) })
      const r2 = rowsBox(S2.ch), r3 = rowsBox(S3.ch)
      rows.push({ at: 0, name: 'cut S2 to S3: the rows at P0 under F-start, S2 against S3 (x0, x1, y0, y1)', got: f1(...r3), want: f1(...r2), pass: r3.every((v, i) => near(v, r2[i], 0.05)) })
      // the rows' left edge: the same feather either side of the cut (LEAD-ANSWERS 107)
      const featherOf = (P) => { const m = /#([^)"']+)/.exec(P.rowsG.getAttribute('mask') || ''); const g = m && document.getElementById(m[1] + '-g'); return g ? `${g.getAttribute('x1')} to ${g.getAttribute('x2')} units, alpha ${[...g.querySelectorAll('stop')].map((st) => +st.getAttribute('stop-opacity')).join(' to ')}` : 'no mask' }
      rows.push({ at: 0, name: '... the rows\' left edge feathered alike in both (the mask\'s ramp in chart units: 120 px on screen at 1.5x, x 210 to 330)', got: featherOf(S3), want: featherOf(S2), pass: featherOf(S3) === featherOf(S2) && featherOf(S3) === '340 to 420 units, alpha 0 to 1' })
      rows.push({ at: 0, name: '... sixteen rows at full in both', got: `${S2.ch.units.querySelectorAll('.rows > g[opacity="1.000"]').length} ${S3.ch.units.querySelectorAll('.rows > g[opacity="1.000"]').length}`, want: '16 16' })
      const st0 = S3.cam.state(0)
      rows.push({ at: 0, name: 'S3 opens at F-start (s, ox, oy)', got: f1(st0.s, st0.ox, st0.oy), want: '1.5, -300.0, -215.0' })
      await seek('s02-title', D2 - 1 / 60)
      const b2l = cen(S2.title.bead.core)
      rows.push({ at: 0, name: 'S2\'s last 60 fps frame to S3\'s first: the bead moves (px, one frame of its flight)', got: Math.hypot(b2l[0] - b3[0], b2l[1] - b3[1]), want: '< 12', pass: Math.hypot(b2l[0] - b3[0], b2l[1] - b3[1]) < 12 })

      /* the landing, and the seven places at F-start (before the pull starts) */
      // LEAD-ANSWERS 141 item 4 (44.0): the line grows from the bead as it lands, from the cut
      await seek('s03-promise', 1 / 60)
      const fl = L.TITLE.flight(L.scene('s03-promise').start + 1 / 60)
      rows.push({ at: 1 / 60, name: 'the line draws from the cut (141): its drawn share one frame in, and the flying bead over its root (distance to (330, 700) less its radius)', got: `${(S3.A.DRAW_AT).toFixed(2)}; ${(1 - Math.pow(1 - 1 / 60 / S3.A.DRAW, 2)).toFixed(3)}; ${(Math.hypot(fl.x - 330, fl.y - 700) - fl.r).toFixed(1)}`, want: '0.00; 0.033; < 0', pass: S3.A.DRAW_AT === 0 && Math.hypot(fl.x - 330, fl.y - 700) < fl.r })
      await seek('s03-promise', A.LAND + 1 / 60)
      const bl = beads()
      rows.push({ at: A.LAND, name: 'the bead landed on the first place: (330, 700), r 30', got: f1(...bl[0]), want: '330.0, 700.0, 30.0', pass: near(bl[0][0], 330) && near(bl[0][1], 700) && near(bl[0][2], 30, 0.6) })
      rows.push({ at: A.LAND, name: 'the flying bead handed over (hidden)', got: S3.bead.g.getAttribute('display') || 'shown', want: 'none' })
      const want = [[330, 700], [570, 700], [810, 385], [1050, 385], [1290, 295], [1530, 295], [1770, 385]]
      const worst = Math.max(...bl.map((p, i) => Math.hypot(p[0] - want[i][0], p[1] - want[i][1])))
      rows.push({ at: A.LAND, name: 'the seven places at F-start, (330, 700) to (1770, 385): worst centre error (px)', got: worst, want: 0, tol: 2 })
      rows.push({ at: A.LAND, name: 'the pull has not started (it starts at ' + A.PULL.toFixed(2) + ')', got: S3.cam.state(A.LAND + 1 / 60).s, want: 1.5, tol: 0.0001 })

      /* the labels as they land (the board's boxes at its landing times) */
      /* the kicker (LEAD-ANSWERS 108): the voice's own first words, from b4's start to the scene's exit */
      const T0 = L.scene('s03-promise').start
      await seek('s03-promise', A.KICK + 0.6)
      const kk = PL.ink(S3.kicker.el), kcs = getComputedStyle(S3.kicker.el)
      rows.push({ at: A.KICK + 0.6, name: `the kicker, in from b4's first word (film ${(T0 + A.KICK).toFixed(2)}): its text, start x, baseline, size, weight, tracking (em), fill; its layer whole and at rest`, got: `${S3.kicker.el.textContent} ${f1(kk.sx, kk.base, kk.size)} ${kcs.fontWeight} ${(parseFloat(kcs.letterSpacing) / parseFloat(kcs.fontSize)).toFixed(2)} ${kcs.fill} ${/JetBrains/.test(kcs.fontFamily) ? 'JetBrains Mono' : kcs.fontFamily} | ${S3.kicker.layer.div.style.opacity} ${S3.kicker.layer.div.style.transform}`, want: 'BY THE END 120.0, 110.0, 30.0 500 0.18 rgb(168, 179, 191) JetBrains Mono | 1 translate3d(0px, 0px, 0px)' })
      rows.push({ at: A.KICK + 0.6, name: '... its ink on screen (x0, x1, y0, y1): 120 px from the left edge, clear of the chart (the highest bead\'s top at F-start is y 265)', got: f1(kk.x0, kk.x1, kk.y0, kk.y1), want: 'x 120 to about 354, y 88 to 110', pass: near(kk.x0, 121, 3) && kk.x1 < 360 && kk.y1 <= 111 })
      await seek('s03-promise', A.KICK + 0.1)
      rows.push({ at: A.KICK + 0.1, name: '... half in after 0.1 s (0.2 s, linear), gliding in from the left in its own layer (a CSS move)', got: `${S3.kicker.layer.div.style.opacity} ${S3.kicker.layer.div.style.transform.startsWith('translate3d(-') ? 'css, from the left' : S3.kicker.layer.div.style.transform}`, want: '0.5 css, from the left' })
      await seek('s03-promise', A.OUT + 0.15)
      const kOut = +S3.kicker.layer.div.style.opacity
      await seek('s03-promise', A.OUT + 0.3)
      rows.push({ at: A.OUT, name: `... it leaves up fast with the labels from b4's end + 0.03 (film ${(T0 + A.OUT).toFixed(2)} to ${(T0 + A.OUT + 0.3).toFixed(2)}): alpha half way, at the end`, got: `${kOut} ${+S3.kicker.layer.div.style.opacity}`, want: '0.5 0' })
      const lands = [['the kicker', A.KICK], ['"step or leap"', A.STEP], ['"intervals by tunes you know"', A.INTERVALS], ['"one phrase · two starting notes"', A.ONE]]
      const gaps = lands.slice(1).map(([n, t], i) => [t - lands[i][1], `${lands[i][0]} to ${n}`]).sort((a, b) => a[0] - b[0])
      rows.push({ at: A.KICK, name: `the four landings (film ${lands.map(([, t]) => (T0 + t).toFixed(2)).join(', ')}): the closest two (${gaps[0][1]})`, got: gaps[0][0], want: '>= 0.4', pass: gaps[0][0] >= 0.4 })

      const LAB = [[A.STEP, S3.label1, [836, 1149, 550, 604, 59]], [A.INTERVALS, S3.label2, [809, 1450, 157, 206, 52]], [A.ONE, S3.label3, [767, 1343, 578, 617, 42]]]
      for (const [t, lab, w] of LAB) {
        await seek('s03-promise', t)
        const b = ink(lab.lab.el)
        rows.push({ at: t, name: `"${lab.lab.el.textContent}" as it lands: x ${w[0]} to ${w[1]}, y ${w[2]} to ${w[3]}, ${w[4]} px`, got: f1(b.x0, b.x1, b.y0, b.y1, b.size), want: w.join(', '), pass: near(b.x0, w[0], 3) && near(b.x1, w[1], 3) && near(b.y0, w[2], 3) && near(b.y1, w[3], 3) && near(b.size, w[4], 1) })
        await seek('s03-promise', t + 0.1)
        rows.push({ at: t + 0.1, name: '... half in after 0.1 s (0.2 s, linear), in its own layer', got: +lab.ty.div.style.opacity, want: 0.5, tol: 0.01 })
      }

      /* the second start (LEAD-ANSWERS 108): it lands a full chrome bead at the first bead's size, then settles to its ghost ring */
      const sec = S3.ch.lines.second.beads[0], first = S3.ch.lines.line.beads[0]
      const sop = (el) => +el.getAttribute('opacity')
      await seek('s03-promise', A.TWO + 0.4)
      const cs = cen(sec.b.core), cf = cen(first.b.core)
      rows.push({ at: A.TWO + 0.4, name: `the second start, 0.4 s after "two" (film ${(T0 + A.TWO).toFixed(2)}; in over 0.2 s, pulsed once with the first bead): a full chrome bead (its group, chrome, ghost alpha), three rows over bead 1 (dx, dy on screen), at its size (radius, the first bead's)`, got: `${sop(S3.ch.lines.second.g)} ${sop(sec.chromeG)} ${sop(sec.ghost)}; ${f1(cs[0] - cf[0], cs[1] - cf[1])}; ${f1(cs[2], cf[2])}`, want: '1 1 0; 0, -90 x the scale; equal', pass: sop(S3.ch.lines.second.g) === 1 && sop(sec.chromeG) === 1 && sop(sec.ghost) === 0 && near(cs[0], cf[0], 0.5) && near(cf[1] - cs[1], 90 * S3.cam.state(A.TWO + 0.4).s, 1) && near(cs[2], cf[2], 0.05) })
      await seek('s03-promise', A.SETTLE + A.SETTLE_D / 2)
      const half = `${sop(sec.chromeG)} ${sop(sec.ghost)}`
      await seek('s03-promise', A.SETTLE + A.SETTLE_D)
      rows.push({ at: A.SETTLE, name: `... it settles to its ghost ring over ${A.SETTLE_D} s, linear (film ${(T0 + A.SETTLE).toFixed(2)} to ${(T0 + A.SETTLE + A.SETTLE_D).toFixed(2)}): chrome and ghost alpha half way, and at the end; then it stands ${(A.OUT - A.SETTLE - A.SETTLE_D).toFixed(2)} s as a ring before it leaves`, got: `${half} | ${sop(sec.chromeG)} ${sop(sec.ghost)}`, want: '0.5 0.5 | 0 1' })
      const g = cen(sec.ghost), ar = S3.arrow.g.getBoundingClientRect()
      rows.push({ at: A.SETTLE + A.SETTLE_D, name: 'the second start settled, at F0: a ghost bead at (420, 520)', got: f1(g[0], g[1]), want: '420.0, 520.0', pass: near(g[0], 420) && near(g[1], 520) })
      rows.push({ at: A.SETTLE + A.SETTLE_D, name: '... its arrow from (420, 581.25) up to (420, 548.75) at rest, 8 px short of each bead (LEAD-ANSWERS 118; y top, y bottom)', got: f1(ar.y, ar.bottom), want: '548.8, 581.3', pass: near(ar.y, 548.75, 1) && near(ar.bottom, 581.25, 1) })
      const l3 = PL.ink(S3.label3.lab.el), l2 = PL.ink(S3.label2.lab.el), l1 = PL.ink(S3.label1.lab.el)
      rows.push({ at: A.SETTLE + A.SETTLE_D, name: 'at F0 the three labels on one left edge (their start x), baselines 540, 250 and 600', got: f1(l1.sx, l2.sx, l3.sx, l1.base, l2.base, l3.base), want: '760.0, 760.0, 760.0, 540.0, 250.0, 600.0' })
      /* the rows' left edge through the pull: feathered at 1.5x, the chart's own edge from 1.3x down */
      let t14 = A.PULL, t13 = A.PULL
      for (let x = A.PULL; x <= A.PULL_END; x += 1 / 60) { if (S3.cam.scale(x) >= 1.4) t14 = x; if (S3.cam.scale(x) >= 1.3) t13 = x }
      const stopA = () => { const m = /#([^)"']+)/.exec(S3.rowsG.getAttribute('mask') || ''); return m ? (+document.getElementById(m[1] + '-g').querySelector('stop').getAttribute('stop-opacity')).toFixed(2) : 'no mask' }
      const fe = []
      for (const x of [A.PULL, t14, t13 + 1 / 60, A.PULL_END]) { await seek('s03-promise', x); fe.push(`${S3.cam.scale(x).toFixed(2)}x: ${stopA()}`) }
      rows.push({ at: A.PULL, name: `the rows' left edge through the pull: the edge's own alpha at 1.5x, 1.4x (film ${(T0 + t14).toFixed(2)}), under 1.3x (film ${(T0 + t13).toFixed(2)}) and F0`, got: fe.join(', '), want: '1.50x: 0.00, 1.40x: about 0.50, 1.30x: no mask, 1.00x: no mask', pass: /^1\.50x: 0\.00, 1\.40x: 0\.[45]\d, 1\.(30|29)x: no mask, 1\.00x: no mask$/.test(fe.join(', ')) })

      await PL.parallax(seek, 's03-promise', S3.cam, A.PULL, A.PULL_END, rows, 'the pull to F0')
      /* the pull lands, and the exit */
      const stE = S3.cam.state(A.PULL_END)
      rows.push({ at: A.PULL_END, name: 'the pull has landed on F0 (s, ox, oy)', got: f1(stE.s, stE.ox, stE.oy), want: '1.0, 0.0, 0.0' })
      rows.push({ at: A.PULL_END, name: 'the pull\'s length: from b4\'s first word + 0.07 to her leap, 1.38 s before b4a (re-keyed from the board\'s 7.8 s to its words by the final run)', got: A.PULL_END - A.PULL, want: (L.cue('b4a') - 1.38) - (L.scene('s03-promise').start + A.PULL), tol: 0.02 })
      await seek('s03-promise', A.OUT + 0.15)
      rows.push({ at: A.OUT + 0.15, name: 'up fast, half way: the labels\' alpha linear', got: +S3.label1.ty.div.style.opacity, want: 0.5, tol: 0.01 })
      rows.push({ at: A.OUT + 0.15, name: '... their rise on power3.in (16 px x 0.5 to the 4th = 1 px), a CSS move', got: +(/matrix\([^)]*, ([-\d.]+)\)$/.exec(S3.label1.ty.div.style.transform) || [0, 0])[1], want: -1, tol: 0.05 })

      /* the cut S3 to S4: S3's last frame */
      await seek('s03-promise', A.D)
      const be = beads()
      const wantE = [[420, 610], [580, 610], [740, 400], [900, 400], [1060, 340], [1220, 340], [1380, 400]]
      rows.push({ at: A.D, name: 'S3\'s end: the line on C at P0, F0: worst centre error (px), r 20', got: Math.max(...be.map((p, i) => Math.hypot(p[0] - wantE[i][0], p[1] - wantE[i][1]))), want: 0, tol: 0.5 })
      rows.push({ at: A.D, name: '... the labels and the second start gone', got: `${S3.label1.ty.div.style.opacity} ${S3.label2.ty.div.style.opacity} ${S3.label3.ty.div.style.opacity} ${S3.ch.lines.second.g.getAttribute('opacity')}`, want: '0 0 0 0' })
      const tv = S3.boxes.tavi
      rows.push({ at: A.D, name: '... Tavi landed at her corner: body x 1720 to 1880, y 648 to 840', got: tv ? f1(tv.x0, tv.x1, tv.y0, tv.y1) : 'unseen', want: '1720.5, 1879.5, 648.0, 840.0', pass: !!tv && near(tv.x0, 1720) && near(tv.x1, 1880) && near(tv.y0, 648) && near(tv.y1, 840) })
      rows.push({ at: A.leapAt, name: 'her leap starts on her pass\'s first frame (1.38 s before b4a)', got: A.leapAt, want: A.LEAP, tol: 0.02 })
      // LEAD-ANSWERS 141 item 6, 142: Merc leaps in with her, in his final pass, and is in before his b4a (re-keyed from
      // the old clock's 53.5 to b4a's start, A.LEAP + 1.38, by the final run)
      const mb = S3.boxes.merc
      rows.push({ at: A.D, name: '... Merc landed at his corner (141: in before b4a): body x 30 to 190, y 648 to 840', got: mb ? f1(mb.x0, mb.x1, mb.y0, mb.y1) : 'unseen', want: '30.5, 189.5, 648.0, 840.0', pass: !!mb && near(mb.x0, 30) && near(mb.x1, 190) && near(mb.y0, 648) && near(mb.y1, 840) })
      rows.push({ at: A.MERC_IN, name: '... his leap starts with hers, on his final pass\'s first frame', got: A.MERC_IN, want: A.leapAt, tol: 0.001 })
      const inBy = T0 + A.MERC_IN + L.LEAP.crouch + L.LEAP.air + L.CARRY_SETTLE
      await seek('s03-promise', inBy - T0)
      const m2 = S3.boxes.merc
      rows.push({ at: inBy - T0, name: `... landed and settled by film ${inBy.toFixed(2)} (before b4a, film ${(T0 + A.LEAP + 1.38).toFixed(2)}): body x 30 to 190`, got: m2 ? f1(m2.x0, m2.x1) : 'unseen', want: '30.5, 189.5', pass: !!m2 && near(m2.x0, 30) && near(m2.x1, 190) && inBy - T0 <= A.LEAP + 1.38 + 1e-6 })
      return rows
    },
  }
})()
