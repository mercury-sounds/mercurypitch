// Group C's copy of group A's probe helpers (lab/s01-cold-open/probe-lib.js, unchanged below this line): window.PL.
;(function () {
  const PL = (window.PL = {})
  PL.f1 = (...v) => v.map((x) => (typeof x === 'number' ? x.toFixed(1) : String(x))).join(', ')
  PL.near = (v, w, tol = 2) => Math.abs(v - w) <= tol
  // an element's centre and half width on screen
  PL.cen = (el) => { const r = el.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2, r.width / 2] }
  PL.rect = (el) => { const r = el.getBoundingClientRect(); return [r.x, r.right, r.y, r.bottom] }
  // a text's ink box on screen by the board's model (L.measure), its start, its baseline and its size on screen
  PL.ink = (el) => {
    const cs = getComputedStyle(el), size = parseFloat(cs.fontSize)
    const ff = cs.fontFamily
    const family = /Outfit/i.test(ff) ? 'outfit' : /Inter/i.test(ff) ? 'inter' : /JetBrains/i.test(ff) ? 'mono' : /Instrument/i.test(ff) ? 'serif' : 'outfit'
    const ls = parseFloat(cs.letterSpacing)
    const m = L.measure(el.textContent, { size, family, weight: parseInt(cs.fontWeight, 10) || 400, tracking: Number.isFinite(ls) ? ls / size : 0 })
    const p = el.getStartPositionOfChar(0), M = el.getScreenCTM()
    const q = (x, y) => [M.a * x + M.c * y + M.e, M.b * x + M.d * y + M.f]
    const a = q(p.x + m.left, p.y - m.top), b = q(p.x + m.end, p.y + m.bot), s = q(p.x, p.y), e = q(p.x + m.adv, p.y)
    return { x0: a[0], y0: a[1], x1: b[0], y1: b[1], sx: s[0], ex: e[0], cx: (s[0] + e[0]) / 2, base: s[1], size: size * Math.hypot(M.a, M.b) }
  }
  // an element's alpha with its ancestors'
  PL.effA = (el) => { let a = 1; for (let e = el; e && e.nodeType === 1; e = e.parentNode) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return 0; a *= Number(cs.opacity) } return a }
  // every visible mark of a scene's world, hosts' layer and frame-fixed type, as a signature: what it is, where it
  // stands on screen (to 0.1 px), its paint and its alpha. Two scenes that show the same picture give the same list
  // (the room's own far, under and near layers move with film time and are the kit's on both sides)
  // a gradient's or pattern's paint is named by its stops (two scenes give their own ids to the same paint)
  const paint = (v) => String(v).replace(/url\(["']?#([^)"']*)["']?\)/g, (_, id) => {
    const g = document.getElementById(id)
    if (!g) return 'url'
    let h = 0
    for (const st of g.querySelectorAll('stop')) for (const ch of `${st.getAttribute('offset')}|${st.getAttribute('stop-color')}|${st.getAttribute('stop-opacity')}`) h = (h * 31 + ch.charCodeAt(0)) >>> 0
    return 'url:' + h.toString(16)
  }).replace(/\s+/g, '')
  // layers: which of the scene's layers to read ('all': the world, the type layers, the hosts' layer and the
  // frame-fixed type; 'front': the hosts' layer and the frame-fixed type only, for a cut made under a full-frame field)
  PL.sigs = (sid, layers = 'all') => {
    const root = document.getElementById(sid + '-scene')
    const out = []
    const sel = layers === 'front' ? ':scope > .layer.top, :scope > .layer.hud' : ':scope > .layer.mid, :scope > .layer.top, :scope > .layer.hud, :scope > .layer.type-layer'
    for (const layer of root.querySelectorAll(sel)) {
      for (const el of layer.querySelectorAll('text, rect, path, line, circle, ellipse')) {
        if (el.closest('defs, mask, clipPath, filter, linearGradient, radialGradient')) continue
        const a = PL.effA(el)
        if (a < 0.02) continue
        const cs = getComputedStyle(el)
        const fa = cs.fill === 'none' ? 0 : Number(cs.fillOpacity), sa = cs.stroke === 'none' ? 0 : Number(cs.strokeOpacity)
        if (fa * a < 0.02 && sa * a < 0.02) continue
        const r = el.getBoundingClientRect()
        if (r.width < 0.05 && r.height < 0.05) continue
        if (r.right < 0 || r.bottom < 0 || r.x > 1920 || r.y > 1080) continue
        const t = el.tagName === 'text' ? ` "${el.textContent}"` : ''
        out.push(`${el.tagName}${t} [${r.x.toFixed(1)} ${r.y.toFixed(1)} ${r.width.toFixed(1)} ${r.height.toFixed(1)}] fill ${fa * a < 0.02 ? '-' : paint(cs.fill) + '@' + (fa * a).toFixed(2)} stroke ${sa * a < 0.02 ? '-' : paint(cs.stroke) + '@' + (sa * a).toFixed(2) + '/' + parseFloat(cs.strokeWidth).toFixed(1)}`)
      }
    }
    // the hosts: each pass's box on screen
    for (const b of root.querySelectorAll('.merc')) {
      if (PL.effA(b) < 0.02) continue
      const r = b.getBoundingClientRect()
      out.push(`host ${b.getAttribute('data-merc-box')} [${r.x.toFixed(1)} ${r.y.toFixed(1)} ${r.width.toFixed(1)} ${r.height.toFixed(1)}] mirror ${/scaleX\(-1\)/.test(b.firstChild.style.transform)}`)
    }
    const fl = root.querySelector('.floor')
    out.push(`floor ${fl ? Number(getComputedStyle(fl).opacity).toFixed(2) : '-'}`)
    return out.sort()
  }
  // what one list holds that the other does not
  PL.diff = (a, b) => {
    const count = (l) => l.reduce((m, s) => m.set(s, (m.get(s) || 0) + 1), new Map())
    const ca = count(a), cb = count(b), only = (x, y) => [...x].filter(([s, n]) => (y.get(s) || 0) < n).map(([s]) => s)
    return { onlyA: only(ca, cb), onlyB: only(cb, ca), same: a.length - only(ca, cb).length }
  }
  // the camera's layers' transforms (far, under, mid, near), as the scene set them
  PL.layers = (sid) => ['far', 'under', 'mid', 'near'].map((n) => document.querySelector(`#${sid}-scene > .layer.${n}`).style.transform).join(' | ')
  // a camera move's tell (shot grammar § 4): the far, mid and near layers part. Where a mark standing at the frame's
  // top left corner at t0 (in each layer's own pixels) stands at t1, how far the far and near layers have slid
  // against the chart there, and the bokeh's and the staves' lift at the move's middle (rest 0.2 and 0.25)
  PL.parallax = async (seek, sid, cam, t0, t1, rows, what) => {
    const at = (layer, t) => { const p = cam.inv(0, 0, t0, layer); return cam.map(p[0], p[1], t, layer) }
    const f = at('far', t1), m = at('mid', t1), n = at('near', t1)
    const d = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1])
    await seek(sid, (t0 + t1) / 2)
    const q = (c) => Number(document.querySelector(`#${sid}-scene .${c}`).style.opacity)
    rows.push({ at: t0, name: `${what}: the layers part. A corner mark's travel on the far, mid and near layers (px), and the far and near layers' slide against the chart`,
      got: `far ${d(f, [0, 0]).toFixed(0)}, mid ${d(m, [0, 0]).toFixed(0)}, near ${d(n, [0, 0]).toFixed(0)}; far ${d(f, m).toFixed(0)}, near ${d(n, m).toFixed(0)}`, want: 'three different travels (a push or a pull, not a zoom)', pass: d(f, m) > 20 && d(n, m) > 20 })
    rows.push({ at: (t0 + t1) / 2, name: '... at its middle the bokeh and the staves are lifted (their alpha; 0.2 and 0.25 at rest)', got: `${q('bokeh').toFixed(2)} ${q('staves').toFixed(2)}`, want: '> 0.2, > 0.25', pass: q('bokeh') > 0.2 && q('staves') >= 0.25 })
  }
  // one row for a cut: scene A at its end against scene B at 0
  PL.cut = async (seek, a, b, rows, what, layers = 'all') => {
    await seek(a, L.dur(a)); await seek(b, 0)
    const sa = PL.sigs(a, layers), sb = PL.sigs(b, layers), d = PL.diff(sa, sb)
    rows.push({ at: 0, name: `cut ${a} to ${b} (${what}): marks on screen in ${a}'s last state and ${b}'s first, the same on both sides`, got: `${d.same} of ${sa.length} and ${sb.length}; only before ${d.onlyA.length}, only after ${d.onlyB.length}`, want: `${sa.length} of ${sa.length} and ${sa.length}; only before 0, only after 0`, pass: d.onlyA.length === 0 && d.onlyB.length === 0 && sa.length > 0 })
    for (const s of d.onlyA.slice(0, 12)) rows.push({ at: 0, name: `... only in ${a}`, got: s, want: '-', pass: false })
    for (const s of d.onlyB.slice(0, 12)) rows.push({ at: 0, name: `... only in ${b}`, got: s, want: '-', pass: false })
    if (layers === 'all') rows.push({ at: 0, name: `... the room's layers (far, under, mid, near transforms)`, got: PL.layers(b), want: PL.layers(a) })
    return { sa, sb, d }
  }
})()
