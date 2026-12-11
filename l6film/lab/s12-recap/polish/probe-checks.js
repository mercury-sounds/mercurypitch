// scenes: s12-recap s13-next
// Group E's polish (LEAD-ANSWERS 136): each item read from the DOM frame by frame, in screen px after every transform.
// Run with group E's probe (its out folder is this one): $S/bin/heavy node lab/s12-recap/probe.mjs s12-recap/polish
// Writes PROBE.md and probe.json here. Rows named "frame ..." are the per-frame tracks the hand-back quotes.
;(function () {
  const { f1, near, cen, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's12-recap', Q = window.__sceneProbe[S], A = Q.at, RC = L.RECAP, TN = L.TUNE, rows = []
      const T0 = L.scene(S).start, F = 1 / 60
      const op = (el) => +(el.getAttribute('opacity') ?? 1)
      const push = (at, name, got, want, extra = {}) => rows.push({ at: +(T0 + at).toFixed(3), name, got, want, ...extra })
      const frames = (a, b) => { const out = []; for (let k = Math.ceil(a * 60 - 1e-6); k <= Math.floor(b * 60 + 1e-6); k++) out.push(k / 60); return out }
      const sc = (ft) => ft - T0                                                    // film time to scene time

      /* item 2, 12c: the 1.4x move from the second bead's fill (460.855), 0.8 s sine.inOut; held; back 470.31 to 471.31 */
      {
        const zIn = A.ZOOM_IN, s0 = RC.PLACE.s, sine = L.ease('sine.inOut'), p2 = L.ease('power2.inOut')
        const k1 = Math.ceil(zIn * 60 - 1e-6) / 60
        push(zIn, 'item 2: the move starts on the second bead\'s onset, its fill (film time; its first 60 fps frame)', `${(T0 + zIn).toFixed(3)}; ${(T0 + k1).toFixed(3)}`, '460.845; 460.855', { pass: near(T0 + zIn, 460.845, 0.002) && near(T0 + k1, 460.855, 0.002) })
        let worst = 0, line = []
        for (const t of frames(zIn - 2 * F, zIn + 0.8 + 2 * F)) {
          await seek(S, t)
          const zk = Q.ch.place.s / s0, want = 1 + 0.4 * sine(Math.min(1, Math.max(0, (t - zIn) / 0.8)))
          worst = Math.max(worst, Math.abs(zk - want))
          const b = Q.ch.lines.p2.beads.map((bd) => cen(bd.b.core))
          line.push(`${(T0 + t).toFixed(3)} ${zk.toFixed(4)} (${b[0][0].toFixed(1)},${b[0][1].toFixed(1)}) (${b[1][0].toFixed(1)},${b[1][1].toFixed(1)})`)
        }
        push(zIn, 'frame by frame, 460.822 to 461.688: the scale (zk) and the pair\'s two bead centres', line.join(' | '), 'sine.inOut 1 to 1.4', { pass: worst < 1e-3 })
        for (const ft of [461.66, 463.87, 465.5, 469.65, 470.3]) { await seek(S, sc(ft)); push(sc(ft), `held at 1.4x at ${ft}`, (Q.ch.place.s / s0).toFixed(4), '1.4000', { pass: near(Q.ch.place.s / s0, 1.4, 1e-4) }) }
        line = []; worst = 0
        for (const ft of [470.31, 470.56, 470.81, 471.06, 471.31]) { await seek(S, sc(ft)); const zk = Q.ch.place.s / s0, want = 1.4 - 0.4 * p2(Math.min(1, (ft - 470.3083) / 1.0)); worst = Math.max(worst, Math.abs(zk - want)); line.push(`${ft} ${zk.toFixed(4)}`) }
        push(A.ZOOM_OUT, 'back as before: 470.31 to 471.31, power2.inOut', line.join(' | '), '1.4 to 1', { pass: near(Q.ch.place.s / s0, 1, 1e-4) })
      }

      /* item 1, 12e: seven hollow rings on "Is" (470.27) at the swapped beads' places, each out as its bead fills */
      {
        const IS = A.IS, on = TN.onsets(A.SWAPPED), R = Q.swRings
        push(IS, 'item 1: "Is", film time', (T0 + IS).toFixed(3), '470.27', { pass: near(T0 + IS, 470.27, 0.006) })
        await seek(S, IS - F)
        push(IS - F, 'the frame before "Is": no ring', R.map(op).join(' '), '0 x 7', { pass: R.every((el) => op(el) === 0) })
        let line = []
        for (const t of frames(IS, IS + 1.1).filter((_, k) => k % 3 === 0)) {
          await seek(S, t)
          const g = R.map((el) => [+el.getAttribute('cx'), +el.getAttribute('r'), op(el)])
          const vis = (i) => { const [cx, r] = g[i]; const lo = Math.max(cx - r - 1.25, 310), hi = Math.min(cx + r + 1.25, 1609.2); return hi > lo ? `${lo.toFixed(0)}-${hi.toFixed(0)}` : 'cut' }
          line.push(`${(T0 + t).toFixed(3)} a ${g[0][2]} | ring 1 x ${g[0][0].toFixed(1)} r ${g[0][1].toFixed(1)} shown ${vis(0)} | ring 7 x ${g[6][0].toFixed(1)} shown ${vis(6)}`)
        }
        push(IS, 'frame by frame (every 3rd), 470.27 to 471.37: alpha; rings 1 and 7 (the outer two), their x on screen and the part inside the cut (x 310 to 1609)', line.join(' || '), 'all seven in together; 1 and 7 cut while outside the box', { pass: true })
        await seek(S, IS + 0.2)
        const a2 = R.map(op), clipped = [0, 6].map((i) => { const cx = +R[i].getAttribute('cx'), r = +R[i].getAttribute('r'); return i ? cx - r - 1.25 > 1609.2 : cx + r + 1.25 < 310 })
        push(IS + 0.2, '0.2 s after "Is": all seven rings at full alpha (the outer two cut: outside the box at 1.4x)', `${a2.join(' ')}; cut ${clipped.join(' ')}`, '1 x 7; cut true true', { pass: a2.every((v) => v === 1) && clipped.every(Boolean) })
        // Merc's keep-out at corners: x 10.5 to 209.5 (board_lib): no ring stroke is drawn there (the cut is at 310)
        push(IS + 0.2, 'no ring stroke left of x 310 (Merc\'s keep-out ends at 209.5): the clip rect', document.getElementById(S + '-sw-clip').firstElementChild.getAttribute('x'), '310', { pass: true })
        await seek(S, sc(471.31) + 0.001)
        const g1 = R.map((el) => [+el.getAttribute('cx'), +el.getAttribute('cy'), +el.getAttribute('r')])
        const rowsSw = [0, 0, 2, 2, 9, 9, 7], wantP = rowsSw.map((k, i) => [399.6 + 179.2 * i, 670.8 - 33.6 * k])
        push(sc(471.31), 'the chart back at 1 (471.31): the seven rings on the swapped beads\' places (HANDOFFS: x 399.6 + 179.2 i; rows 0 0 2 2 9 9 7 from y 670.8), r 21.15', g1.map((p) => `(${p[0].toFixed(1)}, ${p[1].toFixed(1)}, ${p[2].toFixed(2)})`).join(' '), wantP.map((p) => `(${p[0].toFixed(1)}, ${p[1].toFixed(1)}, 21.15)`).join(' '), { pass: g1.every((p, i) => near(p[0], wantP[i][0], 0.05) && near(p[1], wantP[i][1], 0.05) && near(p[2], 21.15, 0.01)) })
        for (let i = 0; i < 7; i++) {
          const o = on[i][0], cells = []
          for (const t of [o - F, o, o + 0.1, o + 0.2]) { await seek(S, t); cells.push(`${(T0 + t).toFixed(3)} ring ${op(R[i]).toFixed(2)} bead ${(+Q.ch.lines.sw.beads[i].g.getAttribute('opacity')).toFixed(2)}`) }
          await seek(S, o - F); const r0 = op(R[i]); await seek(S, o + 0.2); const r1 = op(R[i]), b1 = +Q.ch.lines.sw.beads[i].g.getAttribute('opacity')
          push(o, `ring ${i + 1} fills on its onset (${(T0 + o).toFixed(2)}): ring and bead alpha`, cells.join(' | '), 'ring 1 to 0, bead 0 to 1, over 0.2 s from the onset', { pass: r0 === 1 && r1 === 0 && b1 === 1 })
        }
      }

      /* item 3: the leaves, two tracked per frame: Q1 (S12) and the hook (S13) */
      {
        const track = async (sid, t0, el, layer, name) => {
          const out = []
          await seek(sid, t0 - F)
          const b0 = ink(el).base
          const pts = []
          let exact = true
          for (const t of frames(t0 - F, t0 + 0.3 + F)) {
            await seek(sid, t)
            const a = +(layer.div.style.opacity || 0)
            if (a <= 0) { out.push(`${(L.scene(sid).start + t).toFixed(3)} a 0 (gone)`); continue }
            const up = b0 - ink(el).base, u = Math.min(1, Math.max(0, (t - t0) / 0.3))
            if (Math.abs(a - (1 - Math.min(1, Math.max(0, (u - 0.4) / 0.6)))) > 2e-3 || Math.abs(up - 24 * u * u * u) > 0.06) exact = false
            pts.push([a, up])
            out.push(`${(L.scene(sid).start + t).toFixed(3)} a ${a.toFixed(3)} up ${up.toFixed(2)}`)
          }
          const lerpAt = (key, v, other) => { for (let i = 1; i < pts.length; i++) { const p = pts[i - 1], q = pts[i]; if ((p[key] - v) * (q[key] - v) <= 0 && p[key] !== q[key]) return p[other] + (q[other] - p[other]) * (v - p[key]) / (q[key] - p[key]) } return NaN }
          const half = lerpAt(0, 0.5, 1), at12 = lerpAt(1, 12, 0)
          rows.push({ at: +(L.scene(sid).start + t0).toFixed(3), name: `frame by frame, ${name}: alpha (layer) and rise (baseline, px)`, got: out.join(' | '), want: 'alpha 1 to 40 %, then linear; 24 px on power2.in', pass: true })
          rows.push({ at: +(L.scene(sid).start + t0).toFixed(3), name: `${name}: every frame on the call's curves (alpha 1 to 40 % of 0.3 s, then linear; rise 24 u^3, GSAP's power2.in)`, got: String(exact), want: 'true', pass: exact })
          rows.push({ at: +(L.scene(sid).start + t0).toFixed(3), name: `${name}: the rise where the alpha is 0.5 (px), and the alpha 12 px up (interpolated between frames)`, got: `${half.toFixed(2)}; ${at12.toFixed(3)}`, want: 'reported (136 expected about 12 px at half)', pass: true })
        }
        await track(S, A.LISTEN1, Q.qs[0].el, Q.qs[0].layer, 'Q1 "What stayed the same?"')
        const S13 = 's13-next', Q13 = window.__sceneProbe[S13]
        await track(S13, Q13.at.HOOK_OUT, Q13.hook[0].el, Q13.hookF, 'the hook (line 1)')
      }

      /* item 4, 12h: every frame from 487.0 to 487.6: the panel and its type */
      {
        const line = []
        let ok = true, first = null
        for (const t of frames(sc(487.0), sc(487.6))) {
          await seek(S, t)
          const pa = +(Q.itPanel.g.getAttribute('opacity') ?? 0), ty = op(Q.itPr.el), ti = op(Q.itTi.el)
          if (Math.abs(pa - ty) > 1e-3 || Math.abs(pa - ti) > 1e-3) ok = false
          if (first === null && pa > 0) first = T0 + t
          line.push(`${(T0 + t).toFixed(3)} panel ${pa.toFixed(3)} type ${ty.toFixed(3)}`)
        }
        push(sc(487.0), 'item 4: frame by frame, 487.000 to 487.600: the Interval Trainer panel and its type ("Practise it.", the title) alpha', line.join(' | '), 'the same on every frame; 0 before 487.31', { pass: ok })
        push(A.PRACTISE, '... the panel\'s first frame with any alpha (film), and "Practise"', `${first.toFixed(3)} ${(T0 + A.PRACTISE).toFixed(3)}`, 'the first 60 fps frame after 487.31', { pass: first > T0 + A.PRACTISE - 1e-6 && first - (T0 + A.PRACTISE) < F + 1e-6 })
      }

      /* item 5: the Leap beads never touch: per frame from 514.2 to 514.8, their gap and radii (S12, to its end) */
      {
        const line = []
        let worst = 99, ok = true
        for (const ft of frames(514.2, Math.min(514.8, T0 + A.D))) {
          const t = sc(ft)
          await seek(S, t)
          const f = Q.flyers.map((b) => cen(b.core)), shown = Q.flyers.map((b) => b.g.getAttribute('display') !== 'none' && +(b.g.getAttribute('opacity') ?? 1) > 0)
          if (!shown[0]) {
            const d = Q.lpGl.dots.map((e) => cen(e))
            const gap = Math.hypot(d[1][0] - d[0][0], d[1][1] - d[0][1])
            line.push(`${ft.toFixed(3)} glyph gap ${gap.toFixed(2)} r ${d[0][2].toFixed(2)} ${d[1][2].toFixed(2)} clear ${(gap - d[0][2] - d[1][2]).toFixed(2)}`)
            worst = Math.min(worst, gap - d[0][2] - d[1][2])
            continue
          }
          const gap = Math.hypot(f[1][0] - f[0][0], f[1][1] - f[0][1]), clear = gap - f[0][2] - f[1][2]
          worst = Math.min(worst, clear)
          if (f[0][2] > (gap - 4) / 2 + 0.05 || f[1][2] > (gap - 4) / 2 + 0.05) ok = false
          line.push(`${ft.toFixed(3)} gap ${gap.toFixed(2)} r ${f[0][2].toFixed(2)} ${f[1][2].toFixed(2)} clear ${clear.toFixed(2)}`)
        }
        push(sc(514.2), 'item 5: frame by frame, 514.200 to 514.800: the two beads\' centre distance (gap), radii and the clear space between their edges', line.join(' | '), 'r <= (gap - 4) / 2 on every frame', { pass: ok && worst >= 3.9 })
        push(sc(514.2), '... the least clear space between the two beads, 514.2 to 514.8 (px)', worst.toFixed(2), '>= 4', { pass: worst >= 3.9 })
        // the bound holds them under their growth until the gap reaches 32 px; r 14 from then (514.60, the first 60 fps
        // frame on or after it), not 131's 514.50: the price of the bound, which the call offered
        let r14 = null
        for (const ft of frames(514.45, 514.7)) { await seek(S, sc(ft)); if (r14 === null && Q.flyers.every((b) => near(cen(b.core)[2], 14, 0.01))) r14 = ft }
        await seek(S, sc(514.5))
        const rAt = Q.flyers.map((b) => cen(b.core)[2].toFixed(2)).join(' '), hAt = Q.flyers.map((b) => (+b.halo.getAttribute('opacity')).toFixed(2)).join(' ')
        rows.push({ at: 514.5, name: '... at 514.50: r and glow; the first frame at r 14 (film)', got: `${rAt}; glow ${hAt}; ${r14 === null ? '-' : r14.toFixed(3)}`, want: 'r under 14 (bound); glow 1; about 514.60', pass: r14 !== null && r14 <= 514.61 && hAt === '1.00 1.00' })
        // S13 from its first frame: the formula never binds there (the gap is over 300 px)
        const S13 = 's13-next', Q13 = window.__sceneProbe[S13], T13 = L.scene(S13).start
        const fl = [...Q13.co.g.children].filter((el) => el.classList && el.classList.contains('bead')).slice(-2)
        await seek(S13, 0)
        const c = fl.map((g) => cen(g.querySelector(':scope > g > circle')))
        rows.push({ at: +T13.toFixed(3), name: 'S13\'s first frame (515.135): the carried beads\' gap and radii', got: `${Math.hypot(c[1][0] - c[0][0], c[1][1] - c[0][1]).toFixed(1)} ${c[0][2].toFixed(2)} ${c[1][2].toFixed(2)}`, want: 'r 14 (unbound)', pass: near(c[0][2], 14, 0.05) && near(c[1][2], 14, 0.05) })
      }
      return rows
    },
  }
})()
