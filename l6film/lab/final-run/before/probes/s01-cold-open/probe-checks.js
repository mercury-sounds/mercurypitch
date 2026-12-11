// scenes: s01-cold-open s02-title
// S1's checks (HANDOFFS § The cold open, § Carried from Lesson 5, § Framings F-lift and F-bead, § Camera moves, § The
// cuts S1 to S2; STORYBOARD 1a to 1k and § Build checks for those rows).
;(function () {
  const { f1, near, cen, rect, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's01-cold-open', P1 = window.__sceneProbe[S], A = P1.A, TU = L.TUNE, rows = []
      const T0s = L.scene(S).start
      const ch = P1.ch, line = ch.lines.line, ghost = ch.lines.ghost, copy = ch.lines.copy
      const centres = () => line.beads.map((b) => cen(b.b.core))
      const op = (el) => +el.getAttribute('opacity')
      const rowsBox = () => { const r = [...ch.units.querySelectorAll('.rows > g')].filter((g) => op(g) > 0.01).map((g) => g.firstChild.getBoundingClientRect()); return [Math.min(...r.map((b) => b.x)), Math.max(...r.map((b) => b.right)), Math.min(...r.map((b) => b.y)), Math.max(...r.map((b) => b.bottom))] }
      const lit = () => line.beads.map((b) => op(b.halo))
      const push = (at, name, got, want, extra = {}) => rows.push({ at, name, got, want, ...extra })

      /* frame 0: Lesson 5's tease figure on its own pixels, finished (LEAD-ANSWERS 141: at F-tease, on Lesson 5's last
         tease frame's pixels; the rendered pixels are measured on both films in F0-L5.md) */
      await seek(S, 0)
      const FT = A.F_TEASE, ft = (x, y) => [FT.s * x + FT.ox, FT.s * y + FT.oy]
      const c0 = centres(), want0 = L.TEASE.BEADS.map((b) => ft(b.x, b.y))
      push(0, 'frame 0: the seven chrome beads on L.TEASE.BEADS at F-tease (x 439.8 + 157.8 i): worst centre error (px)', Math.max(...c0.map((p, i) => Math.hypot(p[0] - want0[i][0], p[1] - want0[i][1]))), 0, { tol: 0.05 })
      push(0, '... their radius (20 at F-tease)', c0[0][2], 20 * FT.s, { tol: 0.05 })
      push(0, '... the rows x 340 to 1500, y 280 to 760 at F-tease', f1(...rowsBox()), f1(ft(340, 0)[0], ft(1500, 0)[0], ft(0, 280)[1], ft(0, 760)[1]))
      const cp = copy.beads.map((b) => cen(b.dashed))
      push(0, '... the dashed copy six rows up (y - 180): worst centre error (px)', Math.max(...cp.map((p, i) => { const w = ft(L.TEASE.BEADS[i].x, L.TEASE.BEADS[i].y - 180); return Math.hypot(p[0] - w[0], p[1] - w[1]) })), 0, { tol: 0.05 })
      const q0 = ink(ch.q), qw = ft(1430, 375)
      push(0, '... its "?" at x 1430, baseline 375, 64 px, ink-2, at F-tease', `${f1(q0.sx, q0.base, q0.size)} ${getComputedStyle(ch.q).fill}`, `${f1(qw[0], qw[1], 64 * FT.s)} rgb(168, 179, 191)`)
      const k0 = ink(P1.kicker.el)
      push(0, '... the kicker at (120, 110), whole (its layer at 1, not gliding)', `${P1.kicker.el.textContent} ${f1(k0.sx, k0.base)} ${P1.kicker.layer.div.style.opacity} ${P1.kicker.layer.div.style.transform}`, 'FIND YOUR PITCH · LESSON 06 120.0, 110.0 1 translate3d(0px, 0px, 0px)')
      push(0, '... no joining line, no arrows, no hook, no ghost, no bead lit', `${line.segs.filter((s) => op(s.chrome) > 0).length} ${ch.arrows.filter((a) => op(a.el.g) > 0).length} ${P1.hook.filter((h) => +h.layer.div.style.opacity > 0).length} ${op(ghost.g)} ${Math.max(...lit())}`, '0 0 0 0 0')
      push(0, '... nothing half in: every drawn group at 1 (the line\'s beads, the copy, the "?", the rows)', `${op(line.g)} ${op(copy.g)} ${op(ch.q)} ${op(ch.g)}`, '1 1 1 1')
      const st0 = P1.cam.state(0)
      push(0, '... at F-tease (s, ox, oy)', `${st0.s.toFixed(5)}, ${f1(st0.ox, st0.oy)}`, '0.98622, 25.6, 1.1')
      await seek(S, A.SETTLE_END)
      const c1 = centres(), stS = P1.cam.state(A.SETTLE_END)
      push(A.SETTLE_END, 'the settle lands on the tune\'s seventh note: F0, and the beads on L.TEASE.BEADS (worst error, px)', `${f1(stS.s, stS.ox, stS.oy)}; ${Math.max(...c1.map((p, i) => Math.hypot(p[0] - L.TEASE.BEADS[i].x, p[1] - L.TEASE.BEADS[i].y))).toFixed(2)}`, '1.0, 0.0, 0.0; 0.00')
      await seek(S, 0)
      const hb = P1.boxes
      push(0, '... the hosts at Corners: Merc x 30 to 190, Tavi x 1720 to 1880, y 648 to 840', hb.merc && hb.tavi ? f1(hb.merc.x0, hb.merc.x1, hb.tavi.x0, hb.tavi.x1, hb.merc.y0, hb.merc.y1) : 'unseen', '30.5, 189.5, 1720.5, 1879.5, 648.0, 840.0')

      /* 1a: the tune draws its own line */
      for (const i of [0, 3, 6]) {
        await seek(S, A.ON_C[i][0] + 0.2)
        const l = lit()
        push(A.ON_C[i][0] + 0.2, `line-c, 0.2 s into note ${i + 1}: its bead lit blue, full; the beads after it not lit`, `${l[i].toFixed(2)} ${Math.max(0, ...l.slice(i + 1)).toFixed(2)}`, '1.00 0.00')
      }
      await seek(S, A.ON_C[2][0])
      push(A.ON_C[2][0], '... the line arrives on bead 3 on its onset (two stretches drawn whole, the third not started)', line.segs.map((s) => (s.chrome.getAttribute('d') ? 1 : 0)).join(''), '110000')
      await seek(S, A.ON_C[6][1] + 0.35)
      push(A.ON_C[6][1] + 0.35, '... the line whole (six stretches), every bead back to chrome', `${line.segs.filter((s) => op(s.chrome) === 1 && s.chrome.getAttribute('d')).length} ${Math.max(...lit())}`, '6 0')

      /* 1b, 1c at F0 */
      await seek(S, A.SIX + 0.5)
      const ar = ch.arrows.map((a) => a.el.shaft.getBoundingClientRect())
      push(A.SIX + 0.5, 'the seven arrows from each bead\'s top (y - 24) to its copy\'s foot (y - 154): worst error (px)', Math.max(...ar.map((r, i) => Math.max(Math.abs(r.x - L.TEASE.BEADS[i].x), Math.abs(r.bottom - (L.TEASE.BEADS[i].y - 24)), Math.abs(r.y - (L.TEASE.BEADS[i].y - 154))))), 0, { tol: 0.5 })
      const p6 = ink(P1.plus6.el)
      push(A.SIX + 0.5, '"+6 semitones" x 1424 to 1638, baseline 455 (Outfit 600 36)', f1(p6.x0, p6.x1, p6.base, p6.size), '1424, 1638, 455, 36', { pass: near(p6.sx, 1424, 1) && near(p6.x1, 1638, 3) && near(p6.base, 455, 1) && near(p6.size, 36, 0.3) })
      await seek(S, A.TUNE_Q + 0.15)
      const gs = ink(P1.guess.label.el), ul = rect(P1.guess.line)
      push(A.TUNE_Q + 0.15, '"a different tune?" x 352 to 621, baseline 345; its dashed underline at y 356', f1(gs.sx, gs.x1, gs.base, (ul[2] + ul[3]) / 2), '352, 621, 345, 356', { pass: near(gs.sx, 352, 1) && near(gs.x1, 621, 3) && near(gs.base, 345, 1) && near((ul[2] + ul[3]) / 2, 356, 1) })
      push(A.TUNE_Q + 0.15, '... the copy\'s "?" at the peak of its pulse (1.2 about its left baseline)', (/scale\(([\d.]+)\)/.exec(ch.q.getAttribute('transform') || '') || [0, 1])[1], '1.2000')

      /* 1d: the push, landed on F-lift */
      const tL = A.PUSH + A.PUSH_D
      const stL = P1.cam.state(tL)
      push(tL, 'the push lands on F-lift (s, ox, oy)', f1(stL.s, stL.ox, stL.oy), '1.2, -184.0, -104.0')
      push(tL, '... before "What" (the board: 0.35 s)', L.word(S, 'b2', 'What') - tL, '>= 0.3', { pass: L.word(S, 'b2', 'What') - tL >= 0.3 })
      await PL.parallax(seek, S, P1.cam, A.PUSH, tL, rows, 'the push to F-lift')
      await seek(S, tL + 0.2)
      const cL = centres(), wantL = [[320, 790], [512, 790], [704, 538], [896, 538], [1088, 466], [1280, 466], [1472, 538]]
      push(tL + 0.2, 'at F-lift: the line on C (320, 790) to (1472, 538), r 24: worst centre error (px)', Math.max(...cL.map((p, i) => Math.hypot(p[0] - wantL[i][0], p[1] - wantL[i][1]))), 0, { tol: 0.5 })
      push(tL + 0.2, '... the rows x 224 to 1616, y 232 to 808', f1(...rowsBox()), '224.0, 1616.0, 232.0, 808.0')
      const qL = ink(ch.q), p6L = ink(P1.plus6.el), gL = ink(P1.guess.label.el)
      push(tL + 0.2, '... the "?" at (1532, 346)', f1(qL.sx, qL.base), '1532.0, 346.0')
      push(tL + 0.2, '... "+6 semitones" x 1525 to 1781, baseline 442, 43 px (its layer rastered at 1.2x: scale 1)', `${f1(p6L.x0, p6L.x1, p6L.base, p6L.size)} x ${parseFloat(P1.tyPlus.div.style.transform.slice(7)).toFixed(4)}`, '1525, 1781, 442, 43 x 1.0000', { pass: near(p6L.sx, 1524.8, 1) && near(p6L.x1, 1781, 4) && near(p6L.base, 442, 1) && near(p6L.size, 43.2, 0.3) && Math.abs(parseFloat(P1.tyPlus.div.style.transform.slice(7)) - 1) < 1e-5 })
      push(tL + 0.2, '... her guess at x 238, baseline 310', f1(gL.sx, gL.base), '238.4, 310.0')
      await seek(S, A.PREDICT + A.PREDICT_D / 2)
      const rg = cen(P1.ring.g)
      push(A.PREDICT + 1, 'the pills: 1 x 680 to 986 centred y 646, 2 x 680 to 1131 centred y 716; the ring at (1026, 646), r 24 (the kit pass)', f1(P1.pill1.x0, P1.pill1.x1, P1.pill1.y, P1.pill2.x0, P1.pill2.x1, P1.pill2.y, rg[0], rg[1]), '680, 986, 646, 680, 1131, 716, 1026, 646', { pass: near(P1.pill1.x1, 986) && near(P1.pill2.x1, 1131) && near(rg[0], 1026) && near(rg[1], 646) })
      push(A.PREDICT + 1, '... in the predict: no bead lit, the ring half round', `${Math.max(...lit())} ${P1.ring.g.querySelectorAll('circle')[1].getAttribute('stroke-dasharray')}`, '0 0.5000 1')
      push(A.LIFT, 'LEAD-ANSWERS 106: the ring\'s pause ends on the lift\'s start (s between them)', A.PREDICT + A.PREDICT_D - A.LIFT, 0, { tol: 0.001 })
      await seek(S, A.LIFT + 0.1)
      const ringHalf = op(P1.ring.g)
      await seek(S, A.LIFT + 0.2)
      push(A.LIFT + 0.2, `... the spent ring fades over 0.2 s, linear, from there (film ${(T0s + A.LIFT).toFixed(2)} to ${(T0s + A.LIFT + 0.2).toFixed(2)}): its alpha half way, and at its end`, `${ringHalf.toFixed(2)} ${op(P1.ring.g).toFixed(2)}`, '0.50 0.00')
      await seek(S, A.NOTES + 0.15)
      push(A.NOTES + 0.15, 'on "notes," the seven beads at the peak of their pulse (1.2 about their centres)', line.beads.map((b) => (/scale\(([\d.]+)\)/.exec(b.g.getAttribute('transform')) || [0, '1'])[1]).join(' '), Array(7).fill('1.2000').join(' '))
      await seek(S, A.GAPS + 0.3)
      push(A.GAPS + 0.3, 'on "gaps" the six stretches of line at ink (the peak of their light)', line.segs.map((s) => op(s.ink)).join(' '), '1 1 1 1 1 1')

      /* 1f: the lift, rigid, into the dashed copy, in silence */
      const cues = window.CUES.cues, T0 = L.scene(S).start
      const during = Object.entries(cues).filter(([id, c]) => (c.words || /^line-/.test(id)) && c.start - T0 < A.LIFT_END - 1e-6 && c.end - T0 > A.LIFT + 1e-6).map(([id]) => id)
      push(A.LIFT, 'the lift: no line is spoken and no tune sounds in it (cues that overlap it)', during.join(' ') || 'none', 'none')
      push(A.LIFT_END, '... and the tune from F sharp starts only after the line has landed (s after)', L.at(S, 'line-fs') - A.LIFT_END, '> 0', { pass: L.at(S, 'line-fs') - A.LIFT_END > 0 })
      await seek(S, A.LIFT - 1 / 60)
      const ref = centres(), off = ref.map((p) => [p[0] - ref[0][0], p[1] - ref[0][1]]), copyC = copy.beads.map((b) => cen(b.dashed))
      let worst = 0, lit1 = 0, scaled = 0, frames = 0
      for (let s = A.LIFT; s <= A.LIFT_END + 1e-6; s += 1 / 60) {
        await seek(S, s)
        const c = centres()
        c.forEach((p, i) => { worst = Math.max(worst, Math.hypot(p[0] - c[0][0] - off[i][0], p[1] - c[0][1] - off[i][1])) })
        line.beads.forEach((b) => { lit1 = Math.max(lit1, op(b.halo)); if (/scale/.test(b.g.getAttribute('transform') || '')) scaled++ })
        frames++
      }
      push(A.LIFT, `the lift, every 1/60 s (${frames} frames): the seven centres keep their offsets (worst, px)`, worst, 0, { tol: 0.01 })
      push(A.LIFT, '... no bead lit, none scaled', `${lit1} ${scaled}`, '0 0')
      await seek(S, A.LIFT + A.OFF)
      const cOff = centres()
      const slope = () => { const f = line.g.getAttribute('filter'); return f ? +document.querySelector(f.slice(4, -1) + ' feFuncR').getAttribute('slope') : 1 }
      push(A.LIFT + A.OFF, 'the off\'s end: risen 10 units (12 px at F-lift), 15 % brighter, the rows at 40 %, the ghost in', `${(ref[0][1] - cOff[0][1]).toFixed(2)} ${slope().toFixed(2)} ${op(ch.units.querySelector('.rows > g:nth-child(6)')).toFixed(2)} ${op(ghost.g)}`, '12.00 1.15 0.40 1')
      await seek(S, A.LIFT + A.OFF / 2)
      push(A.LIFT + A.OFF / 2, '... half way off: the light, the rows\' dim and the ghost linear', `${slope().toFixed(3)} ${op(ch.units.querySelector('.rows > g:nth-child(6)')).toFixed(2)} ${op(ghost.g).toFixed(2)}`, '1.075 0.70 0.50')
      await seek(S, A.LIFT_END)
      const cEnd = centres()
      push(A.LIFT_END, 'landed: six rows up, 216 px on screen', ref[0][1] - cEnd[0][1], 216, { tol: 0.05 })
      push(A.LIFT_END, '... exactly into the dashed copy: worst distance from the copy\'s seven centres (px)', Math.max(...cEnd.map((p, i) => Math.hypot(p[0] - copyC[i][0], p[1] - copyC[i][1]))), 0, { tol: 0.05 })
      push(A.LIFT_END, '... the light gone (no filter), the rows back, the dashed outlines gone, the copy\'s "?" still there', `${slope()} ${op(ch.units.querySelector('.rows > g:nth-child(6)'))} ${op(copy.g)} ${op(ch.q)}`, '1 1 0 1')
      push(A.LIFT_END, '... the guess gone before the line travels (it fades 0.2 s from the lift\'s start)', +P1.tyGuess.div.style.opacity, 0, { tol: 0.001 })

      /* 1g: sung from F sharp */
      await seek(S, A.ON_FS[4][0] + 0.2)
      const lg = lit()
      push(A.ON_FS[4][0] + 0.2, 'line-fs, 0.2 s into note 5: its bead lit, the ghost\'s not (it has no light)', `${lg[4].toFixed(2)} ${Math.max(...ghost.beads.map((b) => op(b.halo)))}`, '1.00 0')

      /* "+6 semitones" leaves between the tune's last note and "Not" (LEAD-ANSWERS 105) */
      push(A.PLUS6_OUT, `"+6 semitones" leaves up fast from line-fs's end + 0.03, over 0.3 s (film ${(T0s + A.PLUS6_OUT).toFixed(2)} to ${(T0s + A.PLUS6_OUT + 0.3).toFixed(2)}): after the last note's end (${(T0s + A.ON_FS[6][1]).toFixed(2)}), gone before "Not" (${(T0s + A.NOT).toFixed(2)}) (s to spare)`, `${(A.PLUS6_OUT - A.ON_FS[6][1]).toFixed(2)} ${(A.NOT - A.PLUS6_OUT - 0.3).toFixed(2)}`, '>= 0, >= 0', { pass: A.PLUS6_OUT - A.ON_FS[6][1] >= -1e-6 && A.NOT - A.PLUS6_OUT - 0.3 >= -1e-6 })
      await seek(S, A.NOT)
      push(A.NOT, '... as the first "≠" starts in, its layer is at 0: no "≠" ever stands beside it', `${+P1.tyPlus.div.style.opacity} ${Math.max(...P1.neq.map((n) => op(n.el.closest('.label-plate')))).toFixed(2)}`, '0 0.00')

      /* 1h */
      await seek(S, A.MATCHES + 0.4)
      const nq = P1.neq.map((n) => rect(n.el)), arr = ch.arrows.map((a) => rect(a.el.g))
      push(A.MATCHES + 0.4, 'the seven "≠" each on its arrow\'s middle, on a plate: worst offset (px)', Math.max(...nq.map((r, i) => Math.max(Math.abs((r[0] + r[1]) / 2 - (arr[i][0] + arr[i][1]) / 2), Math.abs((r[2] + r[3]) / 2 - (arr[i][2] + arr[i][3]) / 2)))), 0, { tol: 3 })
      push(A.MATCHES + 0.4, '... 36 px at F-lift, each plate under its text', `${ink(P1.neq[0].el).size.toFixed(1)} ${P1.neq.filter((n) => n.el.closest('.label-plate')).length}`, '36.0 7')
      const a1 = ink(P1.stA.el)
      push(A.MATCHES + 0.4, '"no note the same" at x 238, baseline 310, 43 px', f1(a1.sx, a1.base, a1.size), '238.4, 310.0, 43.2')

      /* 1i: the hook */
      await seek(S, A.AND + 0.5)
      const h0 = ink(P1.hook[0].el), h1 = ink(P1.hook[1].el)
      push(A.AND + 0.5, 'the hook: line 1 x 424 to 1497, baseline 130; line 2 x 661 to 1260, baseline 200 (serif italic 60)', f1(h0.x0, h0.x1, h0.base, h1.x0, h1.x1, h1.base), '424, 1497, 130, 661, 1260, 200', { pass: near(h0.x0, 424, 4) && near(h0.x1, 1497, 4) && near(h0.base, 130, 1) && near(h1.x0, 661, 4) && near(h1.x1, 1260, 4) && near(h1.base, 200, 1) })
      push(A.AND + 0.5, '... "+6 semitones" and the copy\'s "?" gone', `${P1.tyPlus.div.style.opacity} ${op(ch.q)}`, '0 0')
      await seek(S, A.PLUS6_OUT + 0.15)
      push(A.PLUS6_OUT + 0.15, '"+6 semitones" up fast, half way: alpha linear, its rise 1 px (power3.in), a CSS move on its own layer', `${P1.tyPlus.div.style.opacity} ${(+(/, ([-\d.]+)\)$/.exec(P1.tyPlus.div.style.transform) || [0, 0])[1] - P1.cam.matrix(A.PLUS6_OUT + 0.15, 'mid').f).toFixed(2)}`, '0.5 -1.00')
      await seek(S, A.ANY + 0.15)
      push(A.ANY + 0.15, 'on "any" the ghost\'s first bead at 1.2, the moved line\'s not yet', `${(/scale\(([\d.]+)\)/.exec(ghost.beads[0].g.getAttribute('transform')) || [0, '1'])[1]} ${(/scale\(([\d.]+)\)/.exec(line.beads[0].g.getAttribute('transform')) || [0, '1'])[1]}`, '1.2000 1')

      /* 1j: the check alone first, then the pairs (LEAD-ANSWERS 109) */
      const golds = () => `${ghost.segs.map((s) => op(s.gold).toFixed(2)).join(' ')} | ${line.segs.map((s) => op(s.gold).toFixed(2)).join(' ')}`
      await seek(S, A.PAIRS)
      push(A.PAIRS, `the check draws on from "gaps" (film ${(T0s + A.ANSWER).toFixed(2)}, 0.3 s); as it lands (film ${(T0s + A.PAIRS).toFixed(2)}) no stretch is gold yet`, `${(A.PAIRS - A.ANSWER).toFixed(2)} s; ${golds()}`, '0.30 s; 0.00 0.00 0.00 0.00 0.00 0.00 | 0.00 0.00 0.00 0.00 0.00 0.00')
      await seek(S, A.PAIRS + 0.2)
      push(A.PAIRS + 0.2, '... 0.2 s on: pair 1 gold, pair 2 half, pair 3 starting (0.1 s apart, 0.2 s each, linear), the same on both lines', golds(), '1.00 0.50 0.00 0.00 0.00 0.00 | 1.00 0.50 0.00 0.00 0.00 0.00')
      await seek(S, A.PAIRS + 0.7)
      push(A.PAIRS + 0.7, `... all six pairs gold 0.7 s after the check (film ${(T0s + A.PAIRS + 0.7).toFixed(2)})`, golds(), '1.00 1.00 1.00 1.00 1.00 1.00 | 1.00 1.00 1.00 1.00 1.00 1.00')

      /* 1j: the answer complete */
      const tj = A.EVERY_GAP + 0.6
      await seek(S, tj)
      push(tj, 'the six gold pairs: every stretch of the ghost and of the moved line gold', `${ghost.segs.map((s) => op(s.gold)).join('')} ${line.segs.map((s) => op(s.gold)).join('')}`, '111111 111111')
      const b1 = ink(P1.stB.el)
      push(tj, '"every gap the same" at x 238, baseline 370, ending x 618', f1(b1.sx, b1.base, b1.x1), '238, 370, 618', { pass: near(b1.sx, 238.4, 1) && near(b1.base, 370, 1) && near(b1.x1, 618, 4) })
      const ck = rect(P1.pill2.g.querySelector('g'))
      push(tj, 'pill 2 checked (its ink 12 px or more from the outline\'s outer edge, x 678), pill 1\'s stroke dimmed', `${(678 - (ck[1] + 2)).toFixed(1)} ${P1.pill1.box.getAttribute('stroke-opacity')}`, '>= 12, 0.280', { pass: 678 - (ck[1] + 2) >= 11.9 && P1.pill1.box.getAttribute('stroke-opacity') === '0.280' })
      const whole = Math.max(A.EVERY_GAP + 0.2, A.PAIRS + 0.7)
      push(A.ANSWER, `the answer is complete (film ${(T0s + whole).toFixed(2)}: the last pair gold, "every gap the same" in) and stands before anything leaves (s)`, A.GONE - whole, '>= 1.5', { pass: A.GONE - whole >= 1.5 })

      /* 1k: the exit and the pass */
      await seek(S, A.GONE + 0.15)
      push(A.GONE + 0.15, 'hook + 0.25: the statements and the pills half gone (linear); the ring long gone; the chart and the "≠" whole', `${op(P1.stA.el).toFixed(2)} ${op(P1.pill1.g).toFixed(2)} ${op(P1.ring.g).toFixed(2)} ${op(ch.g)} ${op(P1.neq[0].el.closest('.label-plate'))}`, '0.50 0.50 0.00 1 1')
      await seek(S, A.PASS)
      push(A.PASS, 'as the camera starts: the statements, the pills, the ring gone; the hook 5/6 gone', `${op(P1.stA.el)} ${op(P1.pill2.g)} ${op(P1.ring.g)} ${(+P1.hook[0].layer.div.style.opacity).toFixed(2)}`, '0 0 0 0.17')
      await seek(S, A.HOOK + 0.45)
      const hm = P1.boxes.merc, ht = P1.boxes.tavi
      push(A.HOOK + 0.45, 'the hosts slid 360 px outward, out of frame (Merc\'s body right edge, Tavi\'s left)', hm && ht ? f1(hm.x1, ht.x0) : 'unseen', '< 0, > 1920', { pass: !hm || !ht || (hm.x1 < 0 && ht.x0 > 1920) })
      /* the pass (LEAD-ANSWERS 104): one opaque sphere from the chart's bead to the field */
      const ap = P1.ap, sph = ap.sphere, F = L.FIELD
      const beadLayer = sph.wrap.querySelector('.approach-bead'), ballG = sph.body.parentNode
      const grad = document.getElementById(/#([^)"']+)/.exec(sph.body.getAttribute('fill'))[1]), stops = [...grad.querySelectorAll('stop')]
      const rs = [], lifts = []
      for (let x = A.PASS; x <= A.PASS + A.PASS_D + 1e-9; x += 1 / 60) { rs.push(ap.r(x)); lifts.push(ap.lift(x)) }
      const ratios = rs.slice(1).map((v, i) => v / rs[i]), dl = lifts.slice(1).map((v, i) => v - lifts[i])
      push(A.PASS, 'the approach: the bead\'s radius every 1/60 s, r 24 to 1200: least and largest growth a frame', `${rs[0].toFixed(1)} to ${rs[rs.length - 1].toFixed(0)}; ${Math.min(...ratios).toFixed(3)} to ${Math.max(...ratios).toFixed(3)}`, 'every frame grows', { pass: near(rs[0], 24, 0.1) && near(rs[rs.length - 1], 1200, 0.5) && Math.min(...ratios) > 1 })
      push(A.PASS, '... its measure of the frame\'s brightening (lift, 0 to 1) every 1/60 s: first and last; the least step; the least and largest step from 0.2 s on (an even rate is 1/33 = 0.030 over the 0.55 s pass)', `${lifts[0].toFixed(3)} to ${lifts[lifts.length - 1].toFixed(3)}; ${Math.min(...dl).toFixed(4)}; ${Math.min(...dl.slice(12)).toFixed(4)} to ${Math.max(...dl).toFixed(4)}`, 'never falls; from 0.2 s on, 0.015 to 0.060 (half to twice the even rate)', { pass: lifts[0] === 0 && near(lifts[lifts.length - 1], 1, 1e-6) && Math.min(...dl) >= 0 && Math.min(...dl.slice(12)) >= 0.015 && Math.max(...dl) <= 0.060 })
      // the first frame: the camera's place and the bead leave rest on a ramp
      const corner = (layer, x, y, t1) => { const p = P1.cam.inv(x, y, A.PASS, layer); const q = P1.cam.map(p[0], p[1], t1, layer); return Math.hypot(q[0] - x, q[1] - y) }
      const travel = (t1) => Math.max(...['far', 'mid', 'near'].flatMap((l) => [[0, 0], [1920, 0], [0, 1080], [1920, 1080]].map(([x, y]) => corner(l, x, y, t1))))
      push(A.PASS + 1 / 60, 'the first frame: the farthest any corner mark travels on any layer (px), the next two frames\' steps, and the bead\'s radius', `${travel(A.PASS + 1 / 60).toFixed(2)}, ${(travel(A.PASS + 2 / 60) - travel(A.PASS + 1 / 60)).toFixed(2)}, ${(travel(A.PASS + 3 / 60) - travel(A.PASS + 2 / 60)).toFixed(2)}; r ${rs[1].toFixed(2)}`, '<= 6 px', { pass: travel(A.PASS + 1 / 60) <= 6 })
      const lifted = (c) => Number(document.querySelector(`#${S}-scene .${c}`).style.opacity)
      await seek(S, A.PASS + 1 / 60)
      const l1 = [lifted('bokeh'), lifted('staves')]
      await seek(S, A.PASS + 0.06)
      const l2 = [lifted('bokeh'), lifted('staves')]
      await seek(S, A.PASS + 0.12)
      push(A.PASS + 0.12, '... the bokeh\'s and the staves\' lift eases in over the same 0.12 s (their alpha one frame in, half way, at its end; rest 0.2 and 0.25)', `${l1.map((v) => v.toFixed(3)).join(' ')}; ${l2.map((v) => v.toFixed(3)).join(' ')}; ${[lifted('bokeh'), lifted('staves')].map((v) => v.toFixed(3)).join(' ')}`, 'from rest, rising', { pass: l1[0] - 0.2 < 0.02 && l1[1] - 0.25 < 0.02 && l2[0] >= l1[0] && lifted('bokeh') >= l2[0] && lifted('bokeh') > 0.2 })
      // the body: alpha 1 all the way, no stroke, over everything
      const body = []
      let alphaLeast = 1, strokes = 0, under = []
      for (const dt of [0.1, 0.2, 0.3, 0.4, 0.5, A.PASS_D]) {
        await seek(S, A.PASS + dt)
        // the body is the chart's bead at alpha 1 with the shaded ball coming in over it (r 40 to 120), then the ball alone
        const shaded = ballG.getAttribute('display') !== 'none', beadOn = sph.bead.g.getAttribute('display') !== 'none'
        alphaLeast = Math.min(alphaLeast, Number(beadLayer.style.opacity) * (beadOn ? +(sph.bead.g.getAttribute('opacity') ?? 1) : shaded ? op(sph.body) * op(ballG) : 0))
        if (getComputedStyle(sph.body).stroke !== 'none') strokes++
        body.push(`${dt.toFixed(1)}: r ${(shaded ? cen(sph.body) : cen(sph.bead.core))[2].toFixed(0)}`)
        under.push(`${op(ch.g).toFixed(3)}/${(1 - ap.lift(A.PASS + dt)).toFixed(3)}`)
      }
      push(A.PASS, 'the sphere every 0.1 s of the pass: its radius on screen', body.join(', '), `to r 1200`, { pass: /: r 1200$/.test(body.join(', ')) })
      push(A.PASS, '... its alpha (its layer x the chart\'s bead under the shaded ball while that comes in, then the ball alone): least; bodies with a stroke', `${alphaLeast.toFixed(3)} ${strokes}`, '1.000 0')
      push(A.PASS, '... what stood in the room goes under its light on its own measure: the chart\'s alpha / 1 - lift at each', under.join(', '), 'the same, falling to 0', { pass: under.every((u) => { const [a, b] = u.split('/').map(Number); return Math.abs(a - b) < 0.002 }) && /^0\.000/.test(under[under.length - 1]) })
      const plate = P1.neq[0].el.closest('.label-plate')
      await seek(S, A.PASS + A.NEQ_OUT_D / 2)
      const nqHalf = op(plate)
      await seek(S, A.PASS + A.NEQ_OUT_D)
      push(A.PASS + A.NEQ_OUT_D, `... the chart's type, the seven "≠", goes first, on the clock (${A.NEQ_OUT_D} s, linear): its alpha half way and at the end, and the sphere's radius then (it is 12 px from the first "≠" at r 115)`, `${nqHalf.toFixed(2)} ${op(plate).toFixed(2)}; r ${ap.r(A.PASS + A.NEQ_OUT_D).toFixed(0)}`, '0.50 0.00; r under 115', { pass: Math.abs(nqHalf - 0.5) < 0.006 && op(plate) === 0 && ap.r(A.PASS + A.NEQ_OUT_D) < 115 })
      await seek(S, A.PASS + 0.05)
      push(A.PASS + 0.05, '... the first bead is the approach\'s from the pass\'s start (the chart\'s own hidden; the sphere\'s bead drawn at r 24 growing)', `${op(line.beads[0].g)} ${Number(beadLayer.style.opacity)} ${cen(sph.bead.core)[2].toFixed(1)}`, '0 1 > 24', { pass: op(line.beads[0].g) === 0 && Number(beadLayer.style.opacity) === 1 && cen(sph.bead.core)[2] >= 20 })
      await PL.parallax(seek, S, P1.cam, A.PASS, A.PASS + A.PASS_D, rows, 'the pass into the first bead')
      await seek(S, A.PASS + A.PASS_D)
      const stB = P1.cam.state(A.PASS + A.PASS_D)
      push(A.PASS + A.PASS_D, 'F-bead reached (s, ox, oy); the sphere full (alpha), the vignette hidden under it', `${f1(stB.s, stB.ox, stB.oy)} ${op(sph.body)} ${+document.querySelector('#' + S + '-scene > .layer.vignette').style.opacity}`, '2.4, -48.0, -816.0 1 0')
      // at full cover the sphere is the field: each stop on the field's own value there, its specular gone, its grain the field's
      const Tn = T0s + A.PASS + A.PASS_D, kb = 1 + F.breathe * (0.6 * Math.sin((2 * Math.PI * Tn) / 1.3) + 0.4 * Math.sin((2 * Math.PI * Tn) / 0.29))
      const want = L.approach.K.BALL.map(([o]) => { const m = F.mixAt(o * L.approach.K.R_FIELD) * kb; return 'rgb(' + F.ground.map((g, j) => Math.round(g + (F.chrome[j] - g) * m)).join(',') + ')' })
      const cF = cen(sph.body)
      push(A.PASS + A.PASS_D, '... the sphere is the field: centre and radius; its six stops on the field\'s values (breathing from film time); specular; grain', `${f1(cF[0], cF[1], cF[2])}; ${stops.filter((st, i) => st.getAttribute('stop-color') === want[i]).length} of 6; ${document.querySelector('.approach-spec') && document.querySelector('.approach-spec').getAttribute('display') !== 'none' ? 'shown' : '0.000'}; ${sph.grain.getAttribute('opacity')}`, `960.0, 540.0, 1200.0; 6 of 6; 0.000; ${F.grain.toFixed(4)}`)
      await seek(S, L.dur(S))
      push(L.dur(S), '... and holds so to the cut (0.1 s): the body\'s alpha, radius; the chart', `${op(sph.body)} ${cen(sph.body)[2].toFixed(0)} ${op(ch.g)}`, '1 1200 0')

      /* the landings, 0.4 s or more apart */
      const lands = [['the arrows', A.MOVE], ['"+6 semitones"', A.SIX], ['her guess', A.DIFFERENT], ['pill 1', A.SOME], ['pill 2', A.THE_GAPS], ['the seven "≠"', A.NOT], ['"no note the same"', A.MATCHES], ['hook line 1', A.WHY], ['hook line 2', A.AND], ['"every gap the same"', A.EVERY_GAP]]
      let least = Infinity, pair = ''
      lands.slice(1).forEach(([n, t], i) => { if (t - lands[i][1] < least) { least = t - lands[i][1]; pair = `${lands[i][0]} to ${n}` } })
      push('-', `the ten landings: the closest two (${pair})`, least, '>= 0.4', { pass: least >= 0.4 })
      push(A.PUSH, 'nothing lands during the push', lands.filter(([, t]) => t > A.PUSH - 0.2 && t < A.PUSH + A.PUSH_D).map(([n]) => n).join(', ') || 'none', 'none')

      /* the cut S1 to S2 (film 40.70): the full-frame field */
      await PL.cut(seek, S, 's02-title', rows, 'the full-frame chrome field, nothing else in front of it', 'front')
      return rows
    },
  }
})()
