// s08-middle's probe checks (lab/s08-middle/probe.mjs): the climb's one x, the hairline's top, the camera, the raster
window.__checks = (t, p) => {
  const g = (el, a) => parseFloat(el.getAttribute(a))
  const rows = [{ name: 'cam scale', got: p.cam.scale(t) }, { name: 'type host', got: p.co.typeHost.parentNode === p.types.g ? '1.08' : '1' }]
  const fr = p.pg.el.fillRect, vis = (el) => getComputedStyle(el).display !== 'none' && Number(el.getAttribute('opacity') ?? 1) > 0.001
  if (vis(fr)) {
    const fx = g(fr, 'x') + g(fr, 'width')
    rows.push({ name: 'fill end x', got: fx })
    if (vis(p.pg.el.tick)) rows.push({ name: 'tick x', got: g(p.pg.el.tick, 'x1'), want: fx, tol: 0.5 })
    // the newest dot and the hairline sit on the fill's end only while the fill follows the climb: from the trace's
    // fade-in (before it the dots are hidden by their group and never placed) to "least" in b21 (8h: the fill goes back
    // to its least while the trace stays whole; 8j: the gauge leaves and the trace shrinks into the card)
    const follows = p.pg.el.dots[0].parentNode.getAttribute('visibility') !== 'hidden' && t < L.word('s08-middle', 'b21', 'least')
    const dots = p.pg.el.dots.filter(vis)
    if (dots.length && follows) {
      const d = dots[dots.length - 1]
      rows.push({ name: `top dot (${dots.length - 1}) cx`, got: g(d, 'cx'), want: fx, tol: 0.5 })
      if (vis(p.pg.el.hair)) { rows.push({ name: 'hair x', got: g(p.pg.el.hair, 'x1'), want: fx, tol: 0.5 }); rows.push({ name: 'hair top y', got: g(p.pg.el.hair, 'y1') }) }
    }
  }
  if (p.climb && Math.abs(t - p.climb[0]) < 0.01) {
    // the climb's zoom: the slowest frame corner's speed on screen, every 1/60 s of it (px a second)
    let lo = 1e9, at = 0, lo2 = 1e9, under = 0, top = 0
    for (let u = p.climb[0]; u <= p.climb[0] + p.climb[1] + 1e-6; u += 1 / 60) {
      let fr = 1e9
      const m0 = p.cam.matrix(u, 'mid'), m1 = p.cam.matrix(u + 1 / 600, 'mid')
      for (const [cx, cy] of [[0, 0], [1920, 0], [0, 1080], [1920, 1080]]) {
        const px = (cx - m0.e) / m0.a, py = (cy - m0.f) / m0.a
        const v = Math.hypot(m1.a * px + m1.e - cx, m1.a * py + m1.f - cy) * 600
        fr = Math.min(fr, v)
        top = Math.max(top, v)
      }
      if (fr < lo) { lo = fr; at = u }
      if (u > p.climb[0] + 0.3 && u < p.climb[0] + p.climb[1] - 0.3) lo2 = Math.min(lo2, fr)
      if (fr < 8) under += 1 / 60
    }
    rows.push({ name: 'climb slowest corner px/s (all frames)', got: lo }, { name: '  at', got: at }, { name: '  slowest corner, past the 0.3 s ramps', got: lo2 },
      { name: '  seconds under 8 px/s', got: under }, { name: '  fastest corner', got: top })
  }
  if (p.climb && Math.abs(t - p.climb[0]) < 0.01) {
    // every 1/60 s of the climb: the fill's end, the tick, the newest dot and the hairline on one x; the hairline to the
    // field's top line; the fill least from n 8's arrival to n 9's leaving, the climb's start + 2.02 to + 2.75 s (scene
    // time; re-keyed by the final run from the scratch clock's 220.105 to 220.855 film, LEAD-ANSWERS 179: the board's
    // check starts at the arrival, the note sliding onto n 8 over the facts' 0.02 s)
    const tl = window.__timelines['s08-middle'], NL0 = p.climb[0] + 2.02, NL1 = p.climb[0] + 2.75
    let dx = 0, dy = 0, notLeast = 0, ks = new Set(), n = 0
    for (let u = p.climb[0]; u < p.climb[0] + p.climb[1] - 1e-6; u += 1 / 60) {
      tl.seek(u, false)
      const fx = g(fr, 'x') + g(fr, 'width'), tx = g(p.pg.el.tick, 'x1')
      const dots = p.pg.el.dots.filter(vis), d = dots[dots.length - 1], hx = g(p.pg.el.hair, 'x1'), hy = g(p.pg.el.hair, 'y1')
      ks.add(dots.length - 1); n++
      dx = Math.max(dx, Math.abs(fx - tx), Math.abs(fx - g(d, 'cx')), Math.abs(fx - hx))
      const pl = L.COLUMN.place('P4'), top = pl.yF - pl.h * 24
      dy = Math.max(dy, Math.abs(hy - top))
      if (u >= NL0 - 1e-6 && u < NL1 - 1e-6 && Math.abs(fx - (p.G.x0 + p.G.len(p.G.LEAST.n))) > 0.01) { notLeast++; rows.push({ name: `  not least at scene ${u.toFixed(4)}`, got: fx }) }
    }
    tl.seek(t, false)
    rows.push({ name: `climb frames ${n}, notes seen`, got: ks.size }, { name: '  largest x apart (fill end, tick, dot, hair)', got: dx, want: 0, tol: 0.5 },
      { name: '  hair top off the top line', got: dy, want: 0, tol: 0.5 }, { name: `  frames ${NL0.toFixed(3)}-${NL1.toFixed(3)} (n 8 to n 9) not least`, got: notLeast, want: 0, tol: 0 })
  }
  if (p.climb && Math.abs(t - (p.climb[0] + p.climb[1] + 0.42)) < 0.01) {
    // F-climb landed (HANDOFFS § Framings): screen boxes, 0.42 s after the climb's zoom lands (re-keyed by the final
    // run from the scratch clock's 33.5, which was the landing at 33.08 + 0.42)
    const r = (el) => el.getBoundingClientRect(), c = (el) => { const b = r(el); return [(b.left + b.right) / 2, (b.top + b.bottom) / 2] }
    const sL = r(p.co.el.sides[0]), sR = r(p.co.el.sides[1])
    rows.push({ name: 'F column x0', got: sL.left + sL.width / 2, want: 390 }, { name: 'F column x1', got: sR.left + sR.width / 2, want: 692 },
      { name: 'F column top', got: sL.top, want: 209 }, { name: 'F column foot', got: sL.bottom, want: 779 })
    const fr2 = r(p.pg.el.fillRect)
    rows.push({ name: 'F bar x0', got: fr2.left, want: 714 }, { name: 'F bar x1 (fill full)', got: fr2.right, want: 1470 }, { name: 'F bar top', got: fr2.top, want: 90 }, { name: 'F bar foot', got: fr2.bottom, want: 116 })
    const d8 = c(p.pg.el.dots[8]), d24 = c(p.pg.el.dots[24])
    rows.push({ name: 'F nearest dot x', got: d8[0], want: 804 }, { name: 'F nearest dot y', got: d8[1], want: 589 }, { name: 'F top dot x', got: d24[0], want: 1470 }, { name: 'F top dot y', got: d24[1], want: 209 })
    const w = [...document.querySelectorAll('#s08-middle-scene text')].find((e) => e.textContent === 'the ends')
    if (w) rows.push({ name: 'F "the ends" right edge gap to column', got: sL.left + sL.width / 2 - r(w).right }, { name: 'F "the ends" left', got: r(w).left })
  }

  return rows
}
