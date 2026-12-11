// scenes: s13-next s14-end
// S14's checks (HANDOFFS § The tease and the end card, § The cuts S13 to S14, § Framings F-end; STORYBOARD 14). Run with
// group E's copy of the probe: node lab/s12-recap/probe.mjs s14-end
;(function () {
  const { f1, near, cen, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's14-end', Q = window.__sceneProbe[S], A = Q.at, rows = []
      const push = (at, name, got, want, extra = {}) => rows.push({ at, name, got, want, ...extra })
      const box = (co) => { const rs = [...co.first.rows, ...co.second.rows].map((r) => r.fill.getBoundingClientRect()); return [Math.min(...rs.map((r) => r.x)), Math.max(...rs.map((r) => r.right)), Math.min(...rs.map((r) => r.y)), Math.max(...rs.map((r) => r.bottom))] }

      /* the cut: S13's column in flight against S14's */
      const s13 = window.__sceneProbe['s13-next']
      await seek('s13-next', L.dur('s13-next'))
      const a = box(s13.co), ba = s13.co.beads.map((b) => cen(b.core)), h13 = s13.boxes
      await seek(S, 0)
      const b = box(Q.co), bb = Q.co.beads.map((b) => cen(b.core))
      const d = Math.max(...a.map((v, i) => Math.abs(v - b[i])), ...ba.map((p, i) => Math.hypot(p[0] - bb[i][0], p[1] - bb[i][1])))
      push(0, 'cut S13 to S14: the column in flight on the same pixels (largest difference of its box and bead centres, px)', `${d.toFixed(2)}; ${f1(...b)}`, '<= 2', { pass: d <= 2 })
      push(0, '... the bracket and label still fading, the same alpha', `${s13.co.bracket.g.getAttribute('opacity')} ${Q.co.bracket.g.getAttribute('opacity')}`, 'equal', { pass: Math.abs(+s13.co.bracket.g.getAttribute('opacity') - +Q.co.bracket.g.getAttribute('opacity')) < 0.02 })
      push(0, '... the hosts the same, at 300', `${JSON.stringify(h13)} | ${JSON.stringify(Q.boxes)}`, 'the same', { pass: JSON.stringify(h13) === JSON.stringify(Q.boxes) })

      /* the end card at rest (before the push has moved far) and the last frame */
      await seek(S, A.FREE + 0.25)
      {
        const t = A.FREE + 0.25, lk = Q.lock.g.getBoundingClientRect(), ad = ink(Q.addr.el), fr = ink(Q.free.el)
        push(t, 'the lockup within x 120 to 574, y 80 to 180', f1(lk.x, lk.right, lk.y, lk.bottom), '120, 574, 80, 180', { pass: lk.x >= 119 && lk.right <= 575 && lk.y >= 79 && lk.bottom <= 181 })
        push(t, 'the address x 120 to 1191, baseline 320', f1(ad.sx, ad.ex, ad.base), '120, 1191, 320', { pass: near(ad.sx, 120) && near(ad.ex, 1191, 3) && near(ad.base, 320, 1) })
        push(t, '"Interval Trainer and Leap are free" x 120 to 777, baseline 395', f1(fr.sx, fr.ex, fr.base), '120, 777, 395', { pass: near(fr.sx, 120) && near(fr.ex, 777, 3) && near(fr.base, 395, 1) })
        const mb = Q.boxes.merc, tb = Q.boxes.tavi
        push(t, 'the hosts at End: Merc body x 1184 to 1396, y 584 to 840; Tavi x 1504 to 1716', mb && tb ? f1(mb.x0, mb.x1, mb.y0, tb.x0, tb.x1) : '-', '1184, 1396, 584, 1504, 1716', { pass: !!mb && !!tb && near(mb.x0, 1184, 1.5) && near(mb.x1, 1396, 1.5) && near(mb.y0, 584, 1.5) && near(tb.x0, 1504, 1.5) && near(tb.x1, 1716, 1.5) })
      }
      await seek(S, A.D)
      {
        const b = box(Q.co), w = [1560, 1722, 150, 388].map((v, i) => (i < 2 ? 1.03 * v - 28.8 : 1.03 * v - 16.2))
        push(A.D, 'last frame, F-end: the column at its end-card box under the 3 % push (x 1560 to 1722, y 150 to 388 at F0)', f1(...b), f1(...w), { pass: b.every((v, i) => near(v, w[i], 1)) })
        const m = Q.cam.matrix(A.D, 'mid')
        push(A.D, '... the camera at F-end: s 1.03, ox -28.8, oy -16.2', f1(m.a, m.e, m.f), '1.0, -28.8, -16.2', { pass: near(m.a, 1.03, 0.001) && near(m.e, -28.8, 0.1) && near(m.f, -16.2, 0.1) })
        push(A.D, '... the bracket and labels gone', `${Q.co.bracket.g.getAttribute('display')} ${Q.co.label2.el.getAttribute('display')}`, 'none none')
        // LEAD-ANSWERS 131 (item 2): on the end card the column's row lines and outline stand at 24 % (20 % or more), 1 px
        // on screen; its rows' ends back at full (the middle half went back to rest as the shrink began)
        const lines = [...Q.co.first.rows, ...Q.co.second.rows].map((r) => r.line), ln = lines.map((el) => el.getBoundingClientRect().height)
        const sides = [...Q.co.first.g.children, ...Q.co.second.g.children].filter((el) => el.getAttribute('width') && +el.getAttribute('height') > 200)
        const so = sides.map((el) => +el.getAttribute('fill-opacity')), sw = sides.map((el) => el.getBoundingClientRect().width)
        const ends = Q.co.first.rows.filter((r) => r.j < 6).map((r) => +r.line.getAttribute('opacity'))
        push(A.D, '... the end card\'s column: row lines and outline at 24 %, 1 px on screen (lines, sides: opacity; px); its ends at rest', `${lines[0].getAttribute('fill-opacity')} ${so.join(' ')}; ${Math.min(...ln).toFixed(2)} to ${Math.max(...ln).toFixed(2)}, ${sw.map((v) => v.toFixed(2)).join(' ')}; ${ends.join(' ')}`, '0.24 0.24 x 4; 1.00; 1 x 6', { pass: lines.every((el) => el.getAttribute('fill-opacity') === '0.24') && so.length === 4 && so.every((v) => v >= 0.2) && ln.every((v) => near(v, 1, 0.05)) && sw.every((v) => near(v, 1, 0.05)) && ends.every((v) => v === 1) })
        const lk = Q.lock.g.getBoundingClientRect(), ad = ink(Q.addr.el)
        push(A.D, '... the type frame-fixed: the lockup and the address where they landed', f1(lk.x, ad.sx, ad.base), '120.0, 120.0, 320.0', { pass: lk.x >= 119 && near(ad.sx, 120) && near(ad.base, 320, 1) })
      }
      /* the end push's tell (shot grammar § 4): the layers part. A mark at the frame's top left corner at 0, where it
         stands at D on the far, mid and near layers (a slow push: far still, near 2.5 times the chart, L.SLOW_K), and the
         corners' speed (LEAD-ANSWERS 115 asks more than 8 px a second of a slow push) */
      {
        const cam = Q.cam, tr = (layer) => { const p = cam.inv(0, 0, 0, layer), q = cam.map(p[0], p[1], A.D, layer); return Math.hypot(q[0], q[1]) }
        const f = tr('far'), m = tr('mid'), n = tr('near')
        let peak = 0
        for (let k = 0; k < 62; k++) { const t0 = (A.D * k) / 62, t1 = (A.D * (k + 1)) / 62, p = cam.inv(0, 0, t0, 'mid'), q = cam.map(p[0], p[1], t1, 'mid'); peak = Math.max(peak, Math.hypot(q[0], q[1]) / (t1 - t0)) }
        push(A.D, 'the end push: the top left corner\'s travel over the scene on the far, mid and near layers (px); the mid layer\'s average and peak speed (px/s)', `far ${f.toFixed(1)}, mid ${m.toFixed(1)}, near ${n.toFixed(1)}; mid ${(m / A.D).toFixed(1)} average, ${peak.toFixed(1)} peak; near ${(n / A.D).toFixed(1)} average`, 'three different travels', { pass: Math.abs(m - f) > 20 && Math.abs(n - m) > 20 })
      }
      return rows
    },
  }
})()
