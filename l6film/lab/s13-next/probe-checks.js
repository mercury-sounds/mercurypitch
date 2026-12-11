// scenes: s12-recap s13-next
// S13's checks (HANDOFFS § The tease and the end card, § The cuts S12 to S13; STORYBOARD 13a, 13b). Run with group E's
// copy of the probe: node lab/s12-recap/probe.mjs s13-next
;(function () {
  const { f1, near, cen, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's13-next', Q = window.__sceneProbe[S], A = Q.at, CO = L.COLUMN, rows = []
      const push = (at, name, got, want, extra = {}) => rows.push({ at, name, got, want, ...extra })
      const at = (name, el, x, y) => { const b = ink(el); return { name: `${name}: x ${x}, baseline ${y}`, got: f1(b.sx, b.base), want: f1(x, y), pass: near(b.sx, x) && near(b.base, y, 1) } }
      const rowsBox = (grp) => { const rs = grp.rows.map((r) => r.fill.getBoundingClientRect()); return [Math.min(...rs.map((r) => r.x)), Math.max(...rs.map((r) => r.right)), Math.min(...rs.map((r) => r.y)), Math.max(...rs.map((r) => r.bottom))] }
      const flyers = () => [...Q.co.g.children].filter((e) => e.classList && e.classList.contains('bead') && e.getAttribute('display') !== 'none').map((e) => cen(e.children[2].firstChild))

      /* the cut: S12's two beads in flight against S13's */
      const s12 = window.__sceneProbe['s12-recap']
      await seek('s12-recap', L.dur('s12-recap'))
      const a = s12.flyers.map((b) => cen(b.core)), h12 = JSON.stringify(s12.boxes)
      await seek(S, 0)
      const b = flyers()
      const d = b.length === 2 ? Math.max(...a.map((p, i) => Math.hypot(p[0] - b[i][0], p[1] - b[i][1]))) : 99
      push(0, 'cut S12 to S13: the two beads in flight on the same pixels (largest centre distance, px; radii)', `${d.toFixed(2)}; ${f1(a[0][2], b[0] ? b[0][2] : 0)}`, '<= 2', { pass: d <= 2 && near(a[0][2], b[0][2], 0.5) })
      push(0, '... the hosts the same (Merc at (1290, 840), Tavi at (1800, 840))', `${h12} | ${JSON.stringify(Q.boxes)}`, 'the same', { pass: h12 === JSON.stringify(Q.boxes) })
      // LEAD-ANSWERS 131 (item 1): the first octave's rows come in from 514.60 in S12, on one film-time curve
      const rw = L.prog(L.scene(S).start, L.cue('card', 'start', 2.015), 0.7, 'power2.out')
      push(0, '... the rows at S12\'s level (film-time curve from 514.60); no kicker yet', `${Q.co.first.g.getAttribute('opacity')} ${Q.kicker.layer.div.style.opacity}`, `${rw.toFixed(3)} 0`, { pass: near(Number(Q.co.first.g.getAttribute('opacity')), rw, 0.002) && Number(Q.kicker.layer.div.style.opacity) === 0 })

      /* 13a */
      await seek(S, A.LINE + 0.6)
      {
        const t = A.LINE + 0.6, c = Q.co.beads.map((x) => cen(x.core)), rb = rowsBox(Q.co.first), br = Q.co.bracket.g.getBoundingClientRect()
        push(t, '13a: the carried beads landed at (480, 778) and (480, 514), r 14', f1(...c[0], ...c[1]), '480.0, 778.0, 14.0, 480.0, 514.0, 14.0', { pass: near(c[0][0], 480, 0.5) && near(c[0][1], 778, 0.5) && near(c[0][2], 14, 0.3) && near(c[1][1], 514, 0.5) })
        push(t, '... the first octave\'s rows x 300 to 660, y 514 to 778', f1(...rb), '300, 660, 514, 778', { pass: rb.every((v, i) => near(v, [300, 660, 514, 778][i], 1)) })
        push(t, '... the bracket at x 684 from y 778 to 514', f1(br.right, br.y, br.bottom), '685, 514, 778', { pass: near(br.y, 514, 1.5) && near(br.bottom, 778, 1.5) && br.right <= 686 && br.right >= 683 })
        rows.push(at('"an octave · 12"', Q.co.label1.el, 704, 658), at('the tease line', Q.line.el, 780, 330))
        const l = ink(Q.line.el)
        push(t, '... the tease line to x 1610', f1(l.ex), '1610', { pass: near(l.ex, 1610, 3) })
      }
      await seek(S, A.SWITCH + 0.4)
      {
        const t = A.SWITCH + 0.4, rb = rowsBox(Q.co.second), c2 = cen(Q.co.beads[2].core), br = Q.co.bracket.g.getBoundingClientRect()
        push(t, '13a: the second octave risen: rows y 250 to 514; its top bead at (480, 250); the bracket to y 250', f1(rb[2], rb[3], c2[0], c2[1], br.y), '250, 514, 480, 250, 250', { pass: near(rb[2], 250) && near(rb[3], 514) && near(c2[1], 250, 0.5) && near(br.y, 250, 1.5) })
        rows.push(at('"2 octaves"', Q.co.label2.el, 704, 526))
      }
      /* 13b */
      await seek(S, A.HIGHEST + 0.15)
      {
        const t = A.HIGHEST + 0.15, f = Q.co.first.rows.map((r) => +r.fill.getAttribute('opacity')), h = Q.hook.map((x) => ink(x.el))
        push(t, '13b: the middle half lit: rows 6 to 17 at full, the six at each end at 60 % (131)', `${f[5].toFixed(2)} ${f[6].toFixed(2)} ${f[11].toFixed(2)}`, '0.60 1.00 1.00', { pass: near(f[5], 0.6, 0.01) && near(f[6], 1, 0.01) })
        const ln = Q.co.first.rows.map((r) => +r.line.getAttribute('fill-opacity'))
        push(t, '... the row lines at 24 % (131)', ln.slice(0, 3).map((v) => v.toFixed(2)).join(' '), '0.24 0.24 0.24', { pass: ln.every((v) => near(v, 0.24, 0.001)) })
        push(t, '... Lesson 7\'s hook x 780, baselines 330 and 410, to x 1463 and 1546', f1(h[0].sx, h[0].base, h[0].ex, h[1].base, h[1].ex), '780, 330, 1463, 410, 1546', { pass: near(h[0].sx, 780) && near(h[0].base, 330, 1) && near(h[0].ex, 1463, 3) && near(h[1].base, 410, 1) && near(h[1].ex, 1546, 3) })
        const c2 = cen(Q.co.beads[2].core)
        push(t, '... the top bead at the peak of its pulse, r 14 x 1.2', f1(c2[2]), '16.8', { pass: near(c2[2], 16.8, 0.3) })
        push(t, '... the tease line and kicker gone', `${Q.line.layer.div.style.opacity} ${Q.kicker.layer.div.style.opacity}`, '0 0', { pass: Number(Q.line.layer.div.style.opacity) === 0 && Number(Q.kicker.layer.div.style.opacity) === 0 })
      }
      await seek(S, A.HOOK_OUT - 0.02)
      push(A.HOOK_OUT - 0.02, '13b: the hook holds through "note?" and the beat after it, at full until the last 0.3 s', Q.hookF.div.style.opacity, '1', { pass: Number(Q.hookF.div.style.opacity) === 1 })
      await seek(S, A.D)
      push(A.D, 'last frame: the hook gone; the column on L.COLUMN.shrink at film time (its scale)', `${Q.hookF.div.style.opacity} ${(L.COLUMN.place(L.COLUMN.shrink(L.scene(S).start + A.D)).s).toFixed(3)}`, 'gone, shrinking', { pass: Number(Q.hookF.div.style.opacity) === 0 })
      return rows
    },
  }
})()
