// scenes: s03-promise s04-recall s05-shape
// S4's checks (HANDOFFS § The recall, § The cuts S3 to S4 and S4 to S5; STORYBOARD 4a to 4d and its landings).
;(function () {
  const { f1, near, cen, rect, ink } = PL
  window.__probe = {
    async run(seek) {
      const P4 = window.__sceneProbe['s04-recall'], A = P4.A, ST = L.STAIRS, rows = []
      const S = 's04-recall'

      /* the cut S3 to S4 (film 53.77): the chart's rows with its line; Tavi, landed */
      await PL.cut(seek, 's03-promise', S, rows, 'the rows and the line on C, Tavi at her corner')

      /* LEAD-ANSWERS 141 item 4 (53.9): the line on C fades as the staircase rises (0.4 s, linear, from the rise) */
      const lineA = () => +(P4.ch.lines.line.g.getAttribute('opacity') ?? 1)
      const riseOf = (n) => { const b = rect(P4.st.stairs[n].block); return b[3] - b[2] }
      const fadeRows = []
      for (const dt of [-1 / 60, 0.2, 0.4]) { await seek(S, A.RISE + dt); fadeRows.push(`${lineA().toFixed(2)}/${riseOf(0).toFixed(0)}`) }
      rows.push({ at: A.RISE, name: 'the line\'s alpha and the first stair\'s height (px) one frame before the rise, 0.2 s in and 0.4 s in: the line goes as the stairs grow, the chart never empty', got: fadeRows.join(' '), want: '1.00/0 0.50/>0 0.00/76', pass: /^1\.00\/0 0\.50\/[1-9]\d* 0\.00\/76$/.test(fadeRows.join(' ')) })

      /* 4a and 4b: the staircase, the home mark, the question and its ring, in the pause */
      const tq = A.Q0 + A.Q0_D / 2
      await seek(S, tq)
      let worst = 0, worstName = 0
      ST.H.forEach((h, n) => {
        const b = rect(P4.st.stairs[n].block), nm = ink(P4.st.stairs[n].name)
        worst = Math.max(worst, Math.abs(b[0] - (500 + 120 * n - 56)), Math.abs(b[1] - (500 + 120 * n + 56)), Math.abs(b[2] - (535 - 30 * h)), Math.abs(b[3] - 611))
        worstName = Math.max(worstName, Math.abs(nm.cx - (500 + 120 * n)), Math.abs(nm.base - 598))
      })
      rows.push({ at: tq, name: 'the eight stairs: treads 535 - 30 h, 112 wide on x 500 + 120 n, foot 611: worst edge error (px)', got: worst, want: 0, tol: 0.5 })
      rows.push({ at: tq, name: 'their names centred on their stairs, baseline 598: worst error (px)', got: worstName, want: 0, tol: 1 })
      const q = ink(P4.st.Q.el), d = ink(P4.st.D.el), hs = rect(P4.st.house)
      rows.push({ at: tq, name: '"?" centred over stair 3 (740), baseline 399', got: f1(q.cx, q.base), want: '740.0, 399.0', pass: near(q.cx, 740, 2.5) && near(q.base, 399, 1) })
      rows.push({ at: tq, name: '"D" right-aligned x 448, baseline 521', got: f1(d.ex, d.base), want: '448.0, 521.0', pass: near(d.ex, 448) && near(d.base, 521, 1) })
      rows.push({ at: tq, name: 'the home mark x 472 to 528, y 469 to 521 (the centre line of its outline)', got: f1(...hs), want: '472.0, 528.0, 469.0, 521.0', pass: near(hs[0], 472, 0.5) && near(hs[1], 528, 0.5) && near(hs[2], 469, 0.5) && near(hs[3], 521, 0.5) })
      const qu = ink(P4.question.el), rg = cen(P4.ring.g)
      rows.push({ at: tq, name: 'the question centred x 920, baseline 690, x 642 to 1198', got: f1(qu.cx, qu.base, qu.x0, qu.x1), want: '920, 690, 642, 1198', pass: near(qu.cx, 920) && near(qu.base, 690, 1) && near(qu.x0, 642, 3) && near(qu.x1, 1198, 3) })
      rows.push({ at: tq, name: 'its ring timer at (1238, 675), r 24 (the kit pass), half round', got: f1(rg[0], rg[1]), want: '1238.0, 675.0', pass: near(rg[0], 1238, 3) && near(rg[1], 675) })
      const kk = ink(P4.kicker.el)
      rows.push({ at: tq, name: 'the kicker "FROM LESSON 4" at (120, 110)', got: `${P4.kicker.el.textContent} ${f1(kk.sx, kk.base)}`, want: 'FROM LESSON 4 120.0, 110.0' })
      // LEAD-ANSWERS 141 item 6: Merc at his corner from the cut, through b4a and q0, in his final pass (this run)
      const T0 = L.scene(S).start, B4A = L.cue('b4a') - T0, B4A_END = L.cue('b4a', 'end') - T0
      for (const t of [0, B4A + 0.5, (B4A + B4A_END) / 2, B4A_END, A.Q0 + A.Q0_D]) {
        await seek(S, t)
        const mb = P4.boxes.merc
        rows.push({ at: t, name: `Merc at his corner (141: on screen through b4a and q0), film ${(T0 + t).toFixed(2)}: body x 30 to 190, y 648 to 840`, got: mb ? f1(mb.x0, mb.x1, mb.y0, mb.y1) : 'unseen', want: '30.5, 189.5, 648.0, 840.0', pass: !!mb && near(mb.x0, 30) && near(mb.x1, 190) && near(mb.y0, 648) })
      }
      // the final pass (this run): one gate from the cut, shown on every 1/120 s of the scene's first 6.1 s, the box whole
      let none = 0, two = 0
      const shown = () => [...document.querySelectorAll('#' + S + ' [data-merc-box="m-blue"]')].filter((b) => (b.parentNode.style.opacity === '' ? 1 : +b.parentNode.style.opacity) > 0.5 && b.style.opacity !== '0').length
      for (let t = 0; t < 6.1; t += 1 / 120) { await seek(S, t); const n = shown(); if (n === 0) none++; if (n > 1) two++ }
      rows.push({ at: 0, name: '... his final pass from the cut, every 1/120 s over the first 6.1 s: times with no Merc, with two', got: `${none} ${two}`, want: '0 0' })

      /* 4c: the answer */
      rows.push({ at: A.ANSWER, name: '"mi = F♯" lands 0.40 s or more after the "?" switches to "F♯"', got: A.ANSWER - A.F, want: '>= 0.4', pass: A.ANSWER - A.F >= 0.4 - 1e-9 })
      await seek(S, A.F + L.SWAP.out / 2)
      rows.push({ at: A.F + L.SWAP.out / 2, name: 'the switch, mid way out: the "?" half gone and rising, "F♯" not yet drawn (never both)', got: f1(+P4.st.Q.el.getAttribute('opacity'), +P4.st.Fs.el.getAttribute('opacity')), want: '0.5, 0.0' })
      const ta = A.HOME + 0.5
      await seek(S, ta)
      const an = ink(P4.answer.el), mv = ink(P4.move.el), fs = ink(P4.st.Fs.el), e = ink(P4.st.E.el)
      rows.push({ at: ta, name: '"mi = F♯" centred x 920, baseline 690 (serif italic 64)', got: f1(an.cx, an.base, an.size), want: '920.0, 690.0, 64.0', pass: near(an.cx, 920, 3) && near(an.base, 690, 1) && near(an.size, 64, 0.5) })
      rows.push({ at: ta, name: '"the names move with home" centred x 920, baseline 752 (serif italic 48)', got: f1(mv.cx, mv.base, mv.size), want: '920.0, 752.0, 48.0', pass: near(mv.cx, 920, 3) && near(mv.base, 752, 1) })
      rows.push({ at: ta, name: '"F♯" over stair 3 (740, baseline 399), "E" over stair 2 (620, baseline 459)', got: f1(fs.cx, fs.base, e.cx, e.base), want: '740, 399, 620, 459', pass: near(fs.cx, 740, 4) && near(fs.base, 399, 1) && near(e.cx, 620, 2) && near(e.base, 459, 1) })
      rows.push({ at: ta, name: 'three stairs lit, the fourth not; the home mark lit', got: `${[0, 1, 2, 3].map((n) => P4.st.stairs[n].lit.getAttribute('opacity')).join(' ')} ${P4.st.house.getAttribute('fill-opacity')}`, want: '1.000 1.000 1.000 0.000 1.000' })
      await seek(S, A.MEE + 0.3)
      rows.push({ at: A.MEE + 0.3, name: 'on "mee" the third stair\'s rim and tread at ink (the peak of its light), its fill as lit', got: `${P4.st.stairs[2].rim.getAttribute('stroke-opacity')} ${P4.st.stairs[2].tread.getAttribute('stroke-opacity')} ${P4.st.stairs[2].lit.getAttribute('opacity')}`, want: '1.000 1.000 1.000' })
      await seek(S, A.DOH + 0.15)
      rows.push({ at: A.DOH + 0.15, name: 'on "Doh" the "D" at the peak of its pulse (1.2 about its left baseline)', got: (/scale\(([\d.]+)\)/.exec(P4.st.D.el.getAttribute('transform') || '') || [0, 1])[1], want: '1.2000' })

      /* 4d: the four words */
      const tw = A.CHIP[3] + 1.2
      await seek(S, tw)
      const hd = ink(P4.heading.el)
      rows.push({ at: tw, name: '"FOUR WORDS YOU’LL MEET" centred x 920, baseline 676', got: f1((hd.x0 + hd.x1) / 2, hd.base), want: '920.0, 676.0', pass: near((hd.x0 + hd.x1) / 2, 920, 3) && near(hd.base, 676, 1) })
      const cw = [[566, 747], [771, 885], [909, 1023], [1047, 1274]]
      P4.chips.chips.forEach((c, i) => rows.push({ at: tw, name: `chip "${c.el.textContent}": x ${cw[i][0]} to ${cw[i][1]}, y 693 to 759`, got: f1(c.x0, c.x1, c.y - c.h / 2, c.y + c.h / 2), want: f1(cw[i][0], cw[i][1], 693, 759), pass: near(c.x0, cw[i][0]) && near(c.x1, cw[i][1]) && c.y - c.h / 2 === 693 }))
      await seek(S, A.CHIP[1] + 0.15)
      rows.push({ at: A.CHIP[1] + 0.15, name: 'chip "step" at the peak of its pulse (1.06 about its own centre: see BUILD-NOTES), lit while it is named', got: `${(/scale\(([\d.]+)\)/.exec(P4.chips.chips[1].g.getAttribute('transform')) || [0, 1])[1]} ${getComputedStyle(P4.chips.chips[1].el).fill}`, want: '1.0600 rgb(230, 237, 243)' })

      /* the landings, 0.4 s or more apart */
      const lands = [['the kicker', 0], ['the staircase', A.RISE], ['"D" and the home mark', A.HOME_IN], ['the question', A.WHICH], ['the "?"', A.MEE_Q], ['"?" to "F♯"', A.F], ['"mi = F♯"', A.ANSWER], ['"E"', A.RAY],
        ['"the names move with home"', A.NAMES], ['the heading', A.FOUR], ['chip 1', A.CHIP[0]], ['chip 2', A.CHIP[1]], ['chip 3', A.CHIP[2]], ['chip 4', A.CHIP[3]]]
      let least = Infinity, pair = ''
      lands.slice(1).forEach(([n, t], i) => { if (t - lands[i][1] < least) { least = t - lands[i][1]; pair = `${lands[i][0]} to ${n}` } })
      rows.push({ at: '-', name: `the fourteen landings: the closest two (${pair})`, got: least, want: '>= 0.4', pass: least >= 0.4 - 1e-9 })
      rows.push({ at: A.ANS_OUT, name: 'the answer\'s lines are gone before the heading lands', got: A.FOUR - (A.ANS_OUT + 0.3), want: '>= 0', pass: A.FOUR - (A.ANS_OUT + 0.3) >= 0 })

      /* the cut S4 to S5 (group A to B, film 70.98) */
      await PL.cut(seek, S, 's05-shape', rows, 'the rows, the staircase with three stairs and the house lit, its names and letters, the heading, the four chips, the hosts at Corners')
      return rows
    },
  }
})()
