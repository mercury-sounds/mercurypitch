/* Find Your Pitch, Lesson 7 kit: the tease's grid, Lesson 8's two bars of four beats, and the end card's pieces
   (HANDOFFS § The tease and the end card, § The cuts S12 to S13 and S13 to S14; STORYBOARD 13a, 13b, 14). window.L,
   after recap.js. The grid is world px at F0; the words beside it are frame-fixed. L.lockup is Lesson 6's (tease.js),
   moved here so the film loads it without Lesson 5's tease figure.

     L.GRID               eight beat columns 70 px wide, x 200 to 760, y 300 to 620 (outline and column lines at ink
                          24 %, 1 px; the line between the two bars, x 480, 2 px chrome 50 %); beat(k) = 235 + 70 k;
                          NUM ('1 2 3 4 1 2 3 4' Outfit 600 48, ink, centred on the beats, baseline 366); the claps:
                          chrome beads r 14 at y 450 on k 0, 2, 4, 6; the dashed row: 3 px dashed ink-2 rings r 14 at
                          y 550 on k 1, 3, 5, 7, and "?" Outfit 600 48, ink-2, x 784, baseline 567; WORDS (the
                          kicker, the tease line's two lines, Lesson 8's hook's three); END (the end card: the grid on
                          x' = 1380 + 0.45 x, y' = 15 + 0.45 y; the lockup x 120 to 574, y 80 to 180; the address
                          and the free line; the clear zone)
     L.GRID.carry(T, t0 = L.cue('card', 'start', 1.305)) -> null | [{ x, y, r, glow, u }, x4]
                          S12 to S13, one curve both scenes draw from film time T: four of the practise card's five
                          glyph dots, from (262 + 9 i, 366) where the drift left them, to the claps at (235 + 140 i,
                          450) 1.35 s later (power2.inOut), each a cubic bowed 40 px down; they grow from r 4 toward
                          r 14 from t0 + 0.2, each never larger than half its gap to its neighbour less 2 px, so they
                          never touch; glow: their halo, full by t0 + 0.4 and gone over the 0.3 s before they land
     L.GRID.linesIn(T, t0 = the carry's)   the grid's outline and lines coming in under the dots: from t0 + 0.2, 0.8 s,
                          power2.out
     L.GRID.shrink(T, t0 = L.cue('end', 'start', -0.31)) -> 0..1, and L.GRID.place(u) -> { s, dx, dy }
                          S13 to S14: the grid's flight to the end card's box over 1.2 s (power2.inOut), from film time
     const gr = L.grid(svg)
     gr.draw({ a = 1, lines = 1, place = null, px = 1, numbers = 0, claps: (i) => ({ a, scale, lit }) (i 0 to 3),
               carried = null (L.GRID.carry's four in flight: drawn instead of the claps), row: { a, draw } (the four
               dashed rings), q: { a, scale } })
     L.lockup(parent, { x, y0, h }) -> draw({ wipe, a })   the horizontal lockup, wiped in from the left
     gr.el                for a probe
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp
  const lerp = L.lerp

  const G = (L.GRID = {
    x0: 200, x1: 760, y0: 300, y1: 620, n: 8, w: 70, beat: (k) => 235 + 70 * k, LINE: 0.24,
    NUM: { texts: ['1', '2', '3', '4', '1', '2', '3', '4'], y: 366, size: 48 },
    CLAP: { y: 450, r: 14, on: [0, 2, 4, 6] }, ROW: { y: 550, r: 14, on: [1, 3, 5, 7] }, Q: { x: 784, y: 567, size: 48 },
    WORDS: {
      kicker: 'NEXT TIME', x: 840,
      line: { lines: ['Same song, same speed.', 'Only the claps move.'], y: 330, pitch: 60, size: 44 },
      hook: { lines: ['Why does the same song', 'feel different when you clap', 'on 2 and 4 instead of 1 and 3?'], y: 300, pitch: 80, size: 60 },
    },
    CARRY: { off: 1.305, dur: 1.35, from: (i) => [262 + 9 * i, 366], r0: 4, growAt: 0.2, bow: 40 },
    END: { s: 0.45, dx: 1380, dy: 15, lockup: { x: 120, y0: 80, h: 100 }, address: { text: 'mercurypitch.com/vocal-range-test', x: 120, y: 320, size: 64 },
      free: { text: 'The Vocal Range Test is free, in your browser', x: 120, y: 395, size: 44, weight: 500 }, clear: [80, 460, 1100, 880] },
  })
  G.carry = (T, t0 = L.cue('card', 'start', G.CARRY.off)) => {
    if (T < t0) return null
    const K = G.CARRY, u = L.ease('power2.inOut')(clamp((T - t0) / K.dur)), v = 1 - u
    const pts = [0, 1, 2, 3].map((i) => {
      const [xa, ya] = K.from(i), xb = G.beat(G.CLAP.on[i]), yb = G.CLAP.y
      // a cubic bowed 40 px down: its two inner points a third of the way along, lowered so the curve's own sag is 40
      const c1 = [lerp(xa, xb, 1 / 3), lerp(ya, yb, 1 / 3) + K.bow / 0.75], c2 = [lerp(xa, xb, 2 / 3), lerp(ya, yb, 2 / 3) + K.bow / 0.75]
      const k0 = v * v * v, k1 = 3 * v * v * u, k2 = 3 * v * u * u, k3 = u * u * u
      return { x: k0 * xa + k1 * c1[0] + k2 * c2[0] + k3 * xb, y: k0 * ya + k1 * c1[1] + k2 * c2[1] + k3 * yb }
    })
    const grow = L.prog(T, t0 + K.growAt, K.dur - K.growAt, 'power2.inOut')
    const glow = L.prog(T, t0 + K.growAt, 0.2, 'none') * (1 - L.prog(T, t0 + K.dur - 0.3, 0.3, 'none'))
    return pts.map((p, i) => {
      const gaps = [i > 0 ? Math.hypot(p.x - pts[i - 1].x, p.y - pts[i - 1].y) : Infinity, i < 3 ? Math.hypot(pts[i + 1].x - p.x, pts[i + 1].y - p.y) : Infinity]
      return { x: p.x, y: p.y, r: Math.max(Math.min(K.r0, Math.min(...gaps) / 2), Math.min(lerp(K.r0, G.CLAP.r, grow), Math.min(...gaps) / 2 - 2)), glow, u, landed: T >= t0 + K.dur }
    })
  }
  G.linesIn = (T, t0 = L.cue('card', 'start', G.CARRY.off)) => L.prog(T, t0 + 0.2, 0.8, 'power2.out')
  G.shrink = (T, t0 = L.cue('end', 'start', -0.31)) => L.ease('power2.inOut')(clamp((T - t0) / 1.2))
  G.place = (u) => ({ s: lerp(1, G.END.s, u), dx: lerp(0, G.END.dx, u), dy: lerp(0, G.END.dy, u) })

  L.grid = (svg) => {
    const root = L.svg('g', { class: 'grid', opacity: 0 }, svg)
    const fig = L.svg('g', {}, root)
    const gLines = L.svg('g', {}, fig)
    const outline = L.svg('rect', { x: G.x0, y: G.y0, width: G.x1 - G.x0, height: G.y1 - G.y0, fill: 'none', stroke: C.ink, 'stroke-opacity': G.LINE }, gLines)
    const cols = []
    for (let k = 1; k < G.n; k++) if (k !== 4) cols.push(L.svg('line', { x1: G.x0 + G.w * k, x2: G.x0 + G.w * k, y1: G.y0, y2: G.y1, stroke: C.ink, 'stroke-opacity': G.LINE }, gLines))
    const bar = L.svg('line', { x1: 480, x2: 480, y1: G.y0, y2: G.y1, stroke: C.chrome, 'stroke-opacity': 0.5, 'stroke-width': 2 }, gLines)
    const nums = G.NUM.texts.map((tx, k) => L.text(fig, tx, { x: G.beat(k), y: G.NUM.y, size: G.NUM.size, anchor: 'middle', opacity: 0 }))
    const rings = G.ROW.on.map((k) => L.svg('circle', { cx: G.beat(k), cy: G.ROW.y, r: G.ROW.r, fill: 'none', stroke: L.GUESS.stroke, 'stroke-width': L.GUESS.width, 'stroke-dasharray': L.GUESS.beadDash, opacity: 0 }, fig))
    const q = L.label(fig, '?', { x: G.Q.x, y: G.Q.y, size: G.Q.size, fill: C.ink2 })
    const claps = G.CLAP.on.map(() => L.noteBead(fig, { r: G.CLAP.r, color: C.chrome }))
    const flyers = [0, 1, 2, 3].map(() => L.noteBead(root, { r: G.CLAP.r, color: C.chrome }))
    return {
      g: root, fig,
      el: { outline, cols, bar, nums, rings, q: q.el, claps: claps.map((b) => b.bead.core) },
      draw({ a = 1, lines = 1, place = null, px = 1, numbers = 0, claps: cf = null, carried = null, row = null, q: qs = null } = {}) {
        L.show(root, a)
        if (a <= 0.0005) { flyers.forEach((b) => b.draw(null)); return }
        fig.setAttribute('transform', place ? `matrix(${place.s.toFixed(5)} 0 0 ${place.s.toFixed(5)} ${f2(place.dx)} ${f2(place.dy)})` : '')
        const w = px / (place ? place.s : 1)
        L.show(gLines, lines)
        outline.setAttribute('stroke-width', w.toFixed(4)); cols.forEach((el) => el.setAttribute('stroke-width', w.toFixed(4))); bar.setAttribute('stroke-width', (2 * w).toFixed(4))
        nums.forEach((el) => L.show(el, numbers))
        const ra = row ? clamp(row.a ?? 1) : 0
        rings.forEach((el, i) => L.show(el, ra * clamp(((row && row.draw != null ? row.draw : 1) * 4) - i)))
        q.draw({ a: qs ? qs.a ?? 1 : 0, scale: qs ? qs.scale ?? 1 : 1 })
        claps.forEach((b, i) => {
          const s = cf ? cf(i) || {} : { a: 0 }
          b.draw(!carried && (s.a ?? 1) > 0.0005 ? { x: G.beat(G.CLAP.on[i]), y: G.CLAP.y, r: G.CLAP.r, a: s.a ?? 1, lit: s.lit ?? 0, scale: s.scale ?? 1 } : null)
        })
        flyers.forEach((b, i) => b.draw(carried && carried[i] ? { x: carried[i].x, y: carried[i].y, r: carried[i].r, a: 1, lit: carried[i].glow } : null))
      },
    }
  }

  // Lesson 6's lockup (tease.js), as it was: assets/brand/lockup-horizontal.svg redrawn inline, wiped in from the left
  // Lesson 7's kit pass (LEAD-ANSWERS 169): "Pitch" is filled with the spectrum gradient, which the contrast check
  // cannot read (it falls back to the text's CSS color, black here, and read 1.22:1). Its tspan carries color: #58a6ff,
  // the gradient's lowest-contrast stop (7.49:1 on the ground; the others 10.17 and 7.51), so the check reads it as
  // one colour, honestly. CSS color does not paint SVG text: no pixel changes. tease.js's copy is marked the same
  L.lockup = (parent, { x = 120, y0 = 80, h = 100 } = {}) => {
    const id = L.uid('lockup')
    const k = h / 260
    const g = L.svg('g', { opacity: 0, class: 'lockup' }, parent)
    const defs = L.svg('defs', {}, g)
    defs.innerHTML = `<clipPath id="${id}-orb"><circle cx="130" cy="130" r="118"/></clipPath>
      <radialGradient id="${id}-chrome" cx="0.38" cy="0.28" r="1.05"><stop offset="0" stop-color="#f4f8fd"/><stop offset="0.32" stop-color="#c3ccd6"/><stop offset="0.62" stop-color="#8a97a6"/><stop offset="1" stop-color="#3d4b5c"/></radialGradient>
      <linearGradient id="${id}-liquid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d3050"/><stop offset="1" stop-color="#0b1220"/></linearGradient>
      <linearGradient id="${id}-spectrum" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#58a6ff"/><stop offset="0.5" stop-color="#2dd4bf"/><stop offset="1" stop-color="#bc8cff"/></linearGradient>
      <linearGradient id="${id}-wipe" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="60" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>`
    const mask = L.svg('mask', { id: id + '-m', maskUnits: 'userSpaceOnUse', x: -400, y: -400, width: 3000, height: 1200 }, defs)
    L.svg('rect', { x: -400, y: -400, width: 3000, height: 1200, fill: `url(#${id}-wipe)` }, mask)
    const grad = defs.querySelector(`#${id}-wipe`)
    const inner = L.svg('g', { mask: `url(#${id}-m)` }, g)
    const art = L.svg('g', { transform: `translate(${x} ${y0}) scale(${k.toFixed(5)})` }, inner)
    art.innerHTML = `<g clip-path="url(#${id}-orb)"><circle cx="130" cy="130" r="118" fill="url(#${id}-chrome)"/>
      <path d="M12,130 C54,86 86,86 130,130 S206,174 248,130 A118,118 0 0 1 12,130 Z" fill="url(#${id}-liquid)"/>
      <path d="M12,130 C54,86 86,86 130,130 S206,174 248,130" fill="none" stroke="url(#${id}-spectrum)" stroke-width="11" stroke-linecap="round"/>
      <ellipse cx="94" cy="69" rx="25" ry="12.5" fill="#ffffff" opacity="0.85" transform="rotate(-20 94 69)"/></g>
      <circle cx="130" cy="130" r="118" fill="none" stroke="#c3ccd6" stroke-opacity="0.35" stroke-width="2"/>
      <text x="292" y="172" style="font-family: 'Outfit'; font-size: 118px; font-weight: 600; letter-spacing: -2px;"><tspan fill="#e6edf3">Mercury</tspan><tspan fill="url(#${id}-spectrum)" style="color: #58a6ff" data-contrast-as="#58a6ff">Pitch</tspan></text>`
    const W = 1180 * k
    return {
      g, w: W,
      draw({ wipe: u = 1, a = 1 } = {}) {
        L.show(g, a)
        const edge = x - 60 + (W + 120) * clamp(u)
        grad.setAttribute('x1', f2(edge - 60)); grad.setAttribute('x2', f2(edge))
      },
    }
  }
})()
