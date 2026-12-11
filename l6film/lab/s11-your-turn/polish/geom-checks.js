// scenes: s11-your-turn
// Group D polish (LEAD-ANSWERS 133): geometry read from the DOM for the polish items (no wanted values: a dump).
// node lab/s11-your-turn/polish/geom.mjs s11-your-turn geom-checks.js
;(function () {
  const { f1, effA } = PL
  const ink = (el) => { try { const b = PL.ink(el); return b } catch (e) { return { x0: NaN, x1: NaN, y0: NaN, y1: NaN, base: NaN } } }
  window.__probe = {
    async run(seek) {
      const S = 's11-your-turn', Q = window.__sceneProbe[S], A = Q.at, rows = [], T0 = L.scene(S).start
      const gd = Q.gd
      const push = (at, name, got) => rows.push({ at: +(T0 + at).toFixed(3), name, got, want: got })
      const box = (b) => `x ${f1(b.x0)}-${f1(b.x1)} y ${f1(b.y0)}-${f1(b.y1)} base ${f1(b.base)}`
      // 11g: "Your turn." against the names at F-sing
      for (const film of [416.5, 419.0, 421.0, 422.5, 424.64, 427.0, 430.0, 431.2]) {
        const t = film - T0
        await seek(S, t)
        const ti = ink(Q.title.el)
        const nm = gd.names.map((el) => ({ el, b: ink(el), a: effA(el) }))
        const near = nm.map((n) => ({ ...n, d: Math.hypot(Math.max(n.b.x0 - ti.x1, ti.x0 - n.b.x1, 0), Math.max(n.b.y0 - ti.y1, ti.y0 - n.b.y1, 0)) })).sort((a, b) => a.d - b.d)[0]
        push(t, `title ${box(ti)} a ${f1(effA(Q.title.el))} fill ${Q.title.el.getAttribute('fill')}; nearest name "${near.el.textContent}" ${box(near.b)} a ${f1(near.a)}; gap ${f1(near.d)}; baseline diff ${f1(near.b.base - ti.base)}; status0 ${box(ink(Q.status.els[0]))}`, 0)
      }
      // the swaps: the blocks' boxes
      const pbox = (p) => { const bs = p.els.map(ink); return `x ${f1(Math.min(...bs.map((b) => b.x0)))}-${f1(Math.max(...bs.map((b) => b.x1)))} y ${f1(Math.min(...bs.map((b) => b.y0)))}-${f1(Math.max(...bs.map((b) => b.y1)))}` }
      for (const film of [401.45, 402.4, 415.9, 416.9, 433.9, 434.9]) {
        const t = film - T0
        await seek(S, t)
        const caps = Q.caps.map((c) => { const r = c.box.getBoundingClientRect(); return `${c.el.textContent} y ${f1(r.y)}-${f1(r.bottom)} x ${f1(r.x)}-${f1(r.right)}` }).join('; ')
        const cl = Q.capLines.map(({ lab }) => box(ink(lab.el))).join(' / ')
        push(t, `stop ${pbox(Q.stop)} a ${f1(effA(Q.stop.g))}; docS ${pbox(Q.docS)} a ${f1(effA(Q.docS.g))}; docF ${pbox(Q.docF)} a ${f1(effA(Q.docF.g))}; title ${box(ink(Q.title.el))}; status ${pbox(Q.status)}; q ${box(ink(Q.q.el))}; either ${box(ink(Q.either.el))} a ${f1(effA(Q.either.el))}; caps ${caps}; capLines ${cl}`, 0)
      }
      // the doctor lines' widths (each line's ink) and the reading mark
      await seek(S, 410.5 - T0)
      push(410.5 - T0, `docF lines: ${Q.docF.els.map((el) => { const b = ink(el); return `${f1(b.x0)}-${f1(b.x1)}@${f1(b.base)}` }).join(' | ')}; mark ${JSON.stringify(Q.rm.bar.getBoundingClientRect())}`, 0)
      // the names and the doctor lines at 436 (11h, F-turn)
      await seek(S, 436.0 - T0)
      push(436.0 - T0, `names: ${gd.names.map((el) => { const b = ink(el); return `${el.textContent} ${f1(b.x0)}-${f1(b.x1)} ${f1(b.y0)}-${f1(b.y1)}` }).join(' | ')}`, 0)
      // 133.2: every 1/120 s through each swap (both 60 fps phases): the layers' alphas and the outgoing's rise
      const pos = (F) => { const m = /translate3d\(([-\d.]+)px, ([-\d.]+)px/.exec(F.div.style.transform || ''); return m ? +m[2] : 0 }
      for (const [fa, fb, what, outA, inA, outDy] of [
        [401.40, 402.20, 'swap 1', () => Number(Q.stopF.div.style.opacity), () => Number(Q.docFF.div.style.opacity), () => pos(Q.docSF)],
        [415.95, 416.65, 'swap 2', () => Number(Q.feelF.div.style.opacity), () => +Q.title.el.getAttribute('opacity'), () => pos(Q.feelF)],
        [433.90, 434.70, 'swap 3', () => Number(Q.stopF.div.style.opacity), () => Number(Q.docFF.div.style.opacity), () => pos(Q.docSF)],
      ]) {
        const list = []
        for (let f = Math.ceil((fa - T0) * 120); f <= Math.floor((fb - T0) * 120); f++) {
          await seek(S, f / 120)
          list.push(`${(T0 + f / 120).toFixed(4)} ${outA().toFixed(3)}/${inA().toFixed(3)} dy ${outDy().toFixed(2)}`)
        }
        for (let j = 0; j < list.length; j += 8) push(fa - T0, `${what}: film t out/in alpha, outgoing dy`, list.slice(j, j + 8).join(' | '))
      }
      // 11h glide
      for (const film of [434.5, 434.6, 434.9, 435.2, 436.0, 440.0]) {
        await seek(S, film - T0)
        const d = Q.docF.els.map(ink), l2 = ink(Q.capLines[1].lab.el), cap = Q.caps[3].box.getBoundingClientRect()
        push(film - T0, `11h docF y ${f1(d[0].y0)}-${f1(d[6].y1)} base0 ${f1(d[0].base)}; enough ink y1 ${f1(l2.y1)}; cap3 bottom ${f1(cap.bottom)}; docFF dy ${pos(Q.docFF).toFixed(2)}`)
      }
      // 11e band
      for (const film of [408.9, 410.5, 412.3, 412.9]) {
        await seek(S, film - T0)
        const r = Q.rm.bar.getBoundingClientRect()
        push(film - T0, `band x ${f1(r.x)}-${f1(r.right)} y ${f1(r.y)}-${f1(r.bottom)} op ${Q.rm.g.getAttribute('opacity')} fills ${Q.docF.els.map((e) => e.getAttribute('fill')).join(' ')}`)
      }
      return rows
    },
  }
})()
