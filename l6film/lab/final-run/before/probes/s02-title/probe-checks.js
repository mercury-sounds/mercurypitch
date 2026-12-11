// scenes: s02-title
// S2's checks (HANDOFFS § Carried, Title; § The cuts S1 to S2 and S2 to S3, its provisional value: the flight clears
// the fading staff; STORYBOARD 2; LEAD-ANSWERS 104, the opening's sphere, and 107, the notes' exit and the rows' left
// edge). The cut S1 to S2 is in lab/s01-cold-open/PROBE.md, S2 to S3 in lab/s03-promise's.
;(function () {
  const { f1, near, cen, ink } = PL
  window.__probe = {
    async run(seek) {
      const S = 's02-title', P2 = window.__sceneProbe[S], TT = L.TITLE, ti = P2.title, Y = TT.TYPE, rows = []
      const T0 = L.scene(S).start, D = L.dur(S)
      const push = (at, name, got, want, extra = {}) => rows.push({ at, name, got, want, ...extra })
      const rowA = () => +P2.ch.units.querySelector('.rows > g:nth-child(6)').getAttribute('opacity')

      const sph = P2.sphere, sLayer = sph.wrap.querySelector('.approach-bead'), ballG = sph.body.parentNode, SHRINK = P2.A.SHRINK
      await seek(S, 0)
      push(0, 'the first frame: the pass\'s sphere full over the frame (its layer\'s and its body\'s alpha, centre, radius); the kit\'s flat field off, the title bead and the type not yet shown', `${sLayer.style.opacity} ${+sph.body.getAttribute('opacity')} ${f1(...cen(sph.body))} | ${+ti.field.disc.getAttribute('opacity')} ${ti.bead.g.getAttribute('display') || 'shown'} ${ti.layer.div.style.opacity}`, '1 1 960.0, 540.0, 1200.0 | 0 none 0')
      const st = P2.cam.state(0)
      push(0, 'the room stands at F-start under the title (s, ox, oy)', f1(st.s, st.ox, st.oy), '1.5, -300.0, -215.0')

      /* the opening (LEAD-ANSWERS 104): the same shaded sphere shrinks onto the title's bead; no flat disc, no flip */
      const rr = []
      let aLeast = 1, flat = 0
      for (let x = 0; x < SHRINK - 1e-9; x += 1 / 60) {
        await seek(S, x)
        const shaded = ballG.getAttribute('display') !== 'none'
        rr.push(shaded ? cen(sph.body)[2] : cen(sph.bead.core)[2])
        aLeast = Math.min(aLeast, Number(sLayer.style.opacity) * (shaded ? +sph.body.getAttribute('opacity') : 1))
        if (+ti.field.disc.getAttribute('opacity') > 0) flat++
      }
      const steps = rr.slice(1).map((v, i) => v - rr[i])
      push(0, `the sphere every 1/60 s of its ${SHRINK} s (${rr.length} frames): its radius falls on every frame (first, last; the largest step up); its alpha (least); frames with the flat field drawn`, `${rr[0].toFixed(0)}, ${rr[rr.length - 1].toFixed(1)}; ${Math.max(...steps).toFixed(2)}; ${aLeast.toFixed(3)}; ${flat}`, '1200, about 23; < 0; 1.000; 0', { pass: near(rr[0], 1200, 0.5) && Math.max(...steps) < 0 && aLeast === 1 && flat === 0 })
      const tl = SHRINK - 1 / 60
      await seek(S, tl)
      const sb = cen(sph.bead.core), Tl = T0 + tl, restL = TT.zmap(TT.REST[0], TT.REST[1] + TT.disp(TT.REST[0], Tl), Tl)
      push(tl, 'its last frame: the chart\'s own bead alone (the shaded ball handed back below r 30), on the title bead\'s rest: distance (px), radius against 22 x the zoom', `${ballG.getAttribute('display')} ${Math.hypot(sb[0] - restL[0], sb[1] - restL[1]).toFixed(2)} ${sb[2].toFixed(2)} / ${(22 * TT.zoom(Tl)).toFixed(2)}`, 'none, < 1, within 0.5', { pass: ballG.getAttribute('display') === 'none' && Math.hypot(sb[0] - restL[0], sb[1] - restL[1]) < 1 && Math.abs(sb[2] - 22 * TT.zoom(Tl)) < 0.5 })
      await seek(S, SHRINK)
      const tb = cen(ti.bead.core), Ts = T0 + SHRINK, restS = TT.zmap(TT.REST[0], TT.REST[1] + TT.disp(TT.REST[0], Ts), Ts)
      push(SHRINK, '... the next frame the title\'s own bead stands on that rest (the same L.bead, r 22): its distance from the rest (px), the radius step, the sphere off; the rest\'s own ride on the staff over that frame (px)', `${Math.hypot(tb[0] - restS[0], tb[1] - restS[1]).toFixed(2)} ${(tb[2] - sb[2]).toFixed(2)} ${sLayer.style.opacity}; ${Math.hypot(restS[0] - restL[0], restS[1] - restL[1]).toFixed(2)}`, '< 0.05, within 0.5, 0', { pass: Math.hypot(tb[0] - restS[0], tb[1] - restS[1]) < 0.05 && Math.abs(tb[2] - sb[2]) < 0.5 && sLayer.style.opacity === '0' })
      // the notes that hop in while it shrinks stay behind it (the staff and the notes are under room.top)
      const hops = [0, 1, 2, 3, 4].map((k) => TT.CHIME(k) - TT.HOP - T0)
      push(0, 'the notes\' hops start (scene s) against the sphere\'s end; the sphere\'s layer is over the staff\'s and the notes\'', `${hops.map((h) => h.toFixed(2)).join(' ')} / ${SHRINK}; ${!!(ti.zl.div.compareDocumentPosition(sph.wrap) & Node.DOCUMENT_POSITION_FOLLOWING)}`, 'the sphere painted after them', { pass: !!(ti.zl.div.compareDocumentPosition(sph.wrap) & Node.DOCUMENT_POSITION_FOLLOWING) })

      await seek(S, 0.5)
      const b = cen(ti.bead.core), T = T0 + 0.5, rest = TT.zmap(TT.REST[0], TT.REST[1] + TT.disp(TT.REST[0], T), T)
      push(0.5, 'title + 0.50: the field closed into the title bead on its rest, (1060, 640) under the 4 % zoom: distance (px)', Math.hypot(b[0] - rest[0], b[1] - rest[1]), 0, { tol: 1 })
      push(0.5, '... its radius (22 x the zoom)', b[2], 22 * TT.zoom(T), { tol: 0.5 })

      await seek(S, 1.6)
      const t = ink(ti.type.title), s = ink(ti.type.sub), k = ink(ti.type.kick), sr = ink(ti.type.series)
      push(1.6, '"Intervals" serif italic 170, centred, baseline 330; "the distance between notes" 84, baseline 440', f1(t.cx, t.base, t.size, s.cx, s.base, s.size), '960, 330, 170, 960, 440, 84', { pass: near(t.cx, 960, 3) && near(t.base, 330, 1) && near(t.size, 170, 0.5) && near(s.cx, 960, 3) && near(s.base, 440, 1) && near(s.size, 84, 0.5) })
      push(1.6, '"LESSON 06" mono 30, baseline 150; "Find Your Pitch" Outfit 48, baseline 510; the subtitle\'s width', `${ti.type.kick.textContent} ${f1(k.base, k.size)} | ${ti.type.series.textContent} ${f1(sr.base, sr.size)} | ${(s.x1 - s.x0).toFixed(0)}`, 'LESSON 06 150.0, 30.0 | Find Your Pitch 510.0, 48.0 | 787 by the font (HANDOFFS says "about 870")', { pass: near(k.base, 150, 1) && near(sr.base, 510, 1) && near(s.x1 - s.x0, 787, 3) })
      push(1.6, 'the five notes in (their groups at 1)', ti.notes.map((n) => n.outer.getAttribute('opacity')).join(' '), '1.000 1.000 1.000 1.000 1.000')
      // the notes' bob: 8 px top to bottom on a 1.2 s cycle (the staff's ride taken out)
      const ys = []
      for (let T2 = T0 + 1.2; T2 <= T0 + 2.4; T2 += 1 / 60) ys.push(ti.noteAt(T2, 2).dy - TT.disp(TT.NOTE_X[2], T2))
      push(1.8, 'note 3 bobs 8 px on a 1.2 s cycle: least and most', `${Math.min(...ys).toFixed(2)} to ${Math.max(...ys).toFixed(2)}`, '-4 to 4', { pass: Math.min(...ys) < -3.9 && Math.max(...ys) > 3.9 })

      /* the exit: the rows come up under the leaving type, full from title + 2.72 (LEAD-ANSWERS 92) */
      const ra = []
      for (const x of [TT.EXIT, (TT.EXIT + TT.LIFT) / 2, TT.LIFT, TT.LIFT + 0.03, D]) { await seek(S, x); ra.push(rowA()) }
      push(TT.EXIT, 'the rows under the title: 0 at title + 2.42, half at + 2.57, full at + 2.72, + 2.75 and the cut', ra.map((v) => v.toFixed(2)).join(' '), '0.00 0.50 1.00 1.00 1.00')
      await seek(S, TT.EXIT + TT.OUT / 2)
      push(TT.EXIT + TT.OUT / 2, 'the type leaving: alpha linear (half at half its 0.34 s), in its own composited layer', `${(+ti.layer.div.style.opacity).toFixed(2)} ${ti.layer.div.style.transform.startsWith('translate3d') ? 'css' : 'svg'}`, '0.50 css')
      /* LEAD-ANSWERS 107: the five notes stay on the staff and fade with it; only the type leaves up */
      const ty = (n) => +/translate\(([-\d.]+) ([-\d.]+)\)/.exec(n.outer.getAttribute('transform'))[2]
      const exitRows = []
      let bobWorst = 0
      for (let x = TT.EXIT; x <= D + 1e-9; x += 1 / 60) {
        await seek(S, x)
        const Tx = T0 + x
        ti.notes.forEach((n, k) => { const tau = Tx - TT.CHIME(k); bobWorst = Math.max(bobWorst, Math.abs(ty(n) - TT.disp(TT.NOTE_X[k], Tx) - TT.BOB * Math.sin((2 * Math.PI * tau) / TT.BOB_T) * L.smooth(0, 0.25, tau))) })
      }
      push(TT.EXIT, 'from the type\'s exit to the cut, every 1/60 s: each note keeps its bob on the staff (worst distance from the bob alone, px: the type\'s 60 px rise is not theirs)', bobWorst, 0, { tol: 0.02 })
      for (const x of [TT.EXIT + TT.OUT / 2, TT.LIFT, TT.LIFT + 0.3, TT.LIFT + 0.6]) { await seek(S, x); exitRows.push(`${ti.notes.map((n) => n.outer.getAttribute('opacity')).filter((v, i, a) => a.indexOf(v) === i).join('/')} ${TT.staffA(T0 + x).toFixed(3)} ${(+ti.layer.div.style.opacity).toFixed(2)}`) }
      push(TT.LIFT, `the notes\' alpha, the staff\'s, the type\'s at title + ${(TT.EXIT + TT.OUT / 2).toFixed(2)}, ${TT.LIFT}, ${(TT.LIFT + 0.3).toFixed(2)}, ${(TT.LIFT + 0.6).toFixed(2)}: the notes stand while the type leaves and fade with the staff (film ${(T0 + TT.LIFT).toFixed(2)} to ${(T0 + TT.LIFT + 0.6).toFixed(2)})`, exitRows.join(' | '), '1.000 1.000 0.50 | 1.000 1.000 0.12 | 0.500 0.500 0.00 | 0.000 0.000 0.00')
      /* LEAD-ANSWERS 107: the rows' left edge feathered over 120 px on screen at F-start */
      await seek(S, TT.LIFT)
      const mk = /#([^)"']+)/.exec(P2.rowsG.getAttribute('mask') || '')
      const fg = mk && document.getElementById(mk[1] + '-g')
      const edge = fg ? [P2.cam.map(+fg.getAttribute('x1'), 0, TT.LIFT, 'mid')[0], P2.cam.map(+fg.getAttribute('x2'), 0, TT.LIFT, 'mid')[0]] : [NaN, NaN]
      push(TT.LIFT, 'the rows\' left edge at F-start: masked from alpha 0 at the panel\'s edge to 1 (screen x, the feather\'s width, its two stops\' alpha)', fg ? `${f1(edge[0], edge[1], edge[1] - edge[0])} ${[...fg.querySelectorAll('stop')].map((st) => +st.getAttribute('stop-opacity')).join(' ')}` : 'no mask', '210.0, 330.0, 120.0 0 1')

      /* the provisional value: the flight against the fading staff and the leaving type, every 1/60 s of it in S2 */
      const LIFT = L.cue('title', 'start', TT.LIFT), END = T0 + D
      const lines = [0, 1, 2, 3, 4].map((i) => 696 - 28 * i)
      const typeBox = [[Y.kicker.y - 24, Y.kicker.y + 4], [Y.title.y - 130, Y.title.y + 40], [Y.sub.y - 64, Y.sub.y + 20], [Y.series.y - 36, Y.series.y + 10]]
      let worstStaff = 0, worstStaffAt = 0, worstType = 0, apex = false, prevY = Infinity, rise = []
      for (let T3 = LIFT; T3 < END - 1e-9; T3 += 1 / 60) {
        const f = TT.flight(T3), z = TT.zoom(T3)
        const ysl = lines.map((y) => 540 + z * (y - 540))
        if (!apex && f.y > prevY) apex = true
        prevY = f.y
        const onStaff = ysl.some((y) => Math.abs(f.y - y) < f.r + 1.5)
        if (!apex && onStaff) rise.push(T3)
        if (apex && onStaff && TT.staffA(T3) > worstStaff) { worstStaff = TT.staffA(T3); worstStaffAt = T3 }
        const dy = ti.typeDy(T3)
        if (typeBox.some(([a, c]) => f.y + f.r > a + dy && f.y - f.r < c + dy) && ti.typeA(T3) > worstType) worstType = ti.typeA(T3)
      }
      push(TT.LIFT, 'the flight lifts out of the staff through its upper lines (frames on a line while rising, the staff\'s alpha at the last)', `${rise.length} frames, ${rise.length ? TT.staffA(rise[rise.length - 1]).toFixed(2) : '-'}`, 'leaves upward from its own line', { pass: rise.length > 0 })
      push(TT.LIFT, 'the flight\'s way down to (330, 700): the staff\'s alpha wherever the bead crosses a staff line (largest)', `${worstStaff.toFixed(3)}${worstStaffAt ? ' at title + ' + (worstStaffAt - L.cue('title')).toFixed(2) : ''}`, '<= 0.25', { pass: worstStaff <= 0.25 })
      push(TT.LIFT, '... and the type\'s alpha wherever the bead crosses a line of the title\'s type (largest)', worstType.toFixed(3), '<= 0.25', { pass: worstType <= 0.25 })
      // the notes now stand through the flight (LEAD-ANSWERS 107): the bead against each note's drawn box, every 1/60 s
      let worstNote = 0, worstNoteAt = 0, nearest = Infinity
      for (let x = TT.LIFT; x < D - 1e-9; x += 1 / 60) {
        await seek(S, x)
        const c = cen(ti.bead.core), a = TT.staffA(T0 + x)
        ti.notes.forEach((n) => {
          const r = n.outer.getBoundingClientRect()
          const dx = Math.max(r.x - c[0], 0, c[0] - r.right), dy = Math.max(r.y - c[1], 0, c[1] - r.bottom), d = Math.hypot(dx, dy) - c[2]
          if (a > 0.25) nearest = Math.min(nearest, d)
          if (d < 0 && a > worstNote) { worstNote = a; worstNoteAt = x }
        })
      }
      push(TT.LIFT, '... and the notes\' alpha wherever the bead overlaps a note\'s box (largest), and its least clearance from a note above 25 % alpha (px)', `${worstNote.toFixed(3)}${worstNoteAt ? ' at title + ' + worstNoteAt.toFixed(2) : ''}; ${nearest.toFixed(1)}`, '<= 0.25', { pass: worstNote <= 0.25 })
      await seek(S, D)
      const be = cen(ti.bead.core), fe = TT.flight(END)
      push(D, 'S2\'s end: the bead on its flight (L.TITLE.flight at the cut): distance (px), and its radius', `${Math.hypot(be[0] - fe.x, be[1] - fe.y).toFixed(2)} ${be[2].toFixed(1)}`, `0.00 ${fe.r.toFixed(1)}`)
      push(D, '... the type, the notes and the staff gone (their alpha): the bead and the rows alone cross the cut', `${ti.layer.div.style.opacity} ${ti.notes[0].outer.getAttribute('opacity')} ${TT.staffA(END).toFixed(2)}`, '0 0.000 0.00')
      return rows
    },
  }
})()
