/* Find Your Pitch, Lesson 6 kit: progress, tracks, counted pulses, lights and echo rings. window.L,
   after lesson.js. Lesson 5's motion.js with the same names and signatures; every one is a pure function of
   the time it is given. Lesson 6 changed two defaults to this film's rules (STORYBOARD § Type): a fade
   shorter than 0.3 s is linear, and an echo ring grows to twice its bead's radius.

     L.prog(t, t0, dur, ease = 'power2.inOut')   0 before t0, 1 after t0 + dur, eased between
     L.track(t, v0, moves)     a value from v0 through moves [{ at, dur, to, ease }] in time order; v0
                               and `to` may be numbers, arrays or objects of numbers (each eased alike)
     L.env(t, t0, up, hold, down, ease = 'sine.inOut')   0..1: up over `up`, held `hold`, down over `down`
     L.PULSE                   the counted pulses' amplitudes (STORYBOARD § Type, Counted pulses):
                               label 0.2 (48 px or more, about its LEFT BASELINE), bead 0.2, chip and pill
                               0.08, tile and key 0.05, bar 0.15
     L.pulse(t, times, kind, { long = false })   the scale, 1 + amp * env: up over 0.15 s, back over
                               0.6 s (long: 0.2 and 0.8); the highest of its times
     L.lit(t, times, { long = false })   0..1, a counted light: up 0.15 s, held 0.1, back 0.45 s (long:
                               0.2, 0.3, 0.8); multiply into a fill's alpha (a strip lit to 40 % violet). Lesson 6
                               (LEAD-ANSWERS 91): its ramps under 0.3 s linear (L.envA, as L.glow and L.run's alpha)
     L.light(t, times, up = 0.3, down = 0.4)   0..1, linear up and back (Lesson 4's 40 % chrome light,
                               which measure.py registers 0.7 s)
     L.glow(t, times, { up = 0.25, hold = 0.2, down = 0.5 })   0..1, an accent (never counted as motion)
     L.run(t, t0, dur = 0.6)   0..1 position of a light running along a path (a bright band 0.18 wide),
                               null outside its run: { u, a }
     L.swap(t, t0, k, from, to)   § Type's label switch, in sequence (Lesson 6, LEAD-ANSWERS 85): the old label
                               rises 12 px and fades out over 0.12 s, then the new one comes in from 12 px below
                               over 0.13 s, the two never drawn at once; staggered 0.05 s for k > 0; the alphas
                               linear, the slides eased (power2.in out, power2.out in).
                               Returns [{ text, a, dy }, { text, a, dy }]
     L.fade(t, tIn, tOut, { dIn = 0.2, dOut = 0.2, rise = 0, up = 0, upFast = false, easeIn, easeOut })
                               a label's life: { a, dy }. In over dIn from tIn (rising `rise` px into
                               place), out over dOut from tOut; upFast: STORYBOARD's "up fast" (0.3 s,
                               rising 16 px on power3.in, its alpha linear: LEAD-ANSWERS 72; give the label
                               float: true, so the rise is a composited move). tOut may be null (stays). Lesson 6: a fade shorter
                               than 0.3 s is linear, whatever easeIn or easeOut names (LEAD-ANSWERS 91: an
                               eased short fade reads as a pop);
                               0.3 s or longer, power2.out in and power2.in out, as before
     L.route(points, radius = 60) -> { len, at(u) }   Lesson 6: straight legs through `points` with their corners
                               rounded (a quadratic of `radius` px, less on a short leg), walked by arc length:
                               at(u) the point at u of the length (the specimen's pairs, the travelling numbers)
     L.steady(dur, ramp = 0.3)   an ease for a long slow move that never stands still: linear between two
                       smoothstep ramps of ramp seconds (the push to F-gauge: cam.to(at, 10, 'F-gauge', L.steady(10)))
     L.echoRings(parent, { dur = 0.5, grow = 2, width = 2, color = chrome, max = 4, a0 = 0.8 })
                               -> { g, draw(t, rings, scale = 1) }, rings [{ t, x, y, r }]: a 2 px ring grows
                               from the bead's edge to `grow` times its radius as it fades over `dur`
                               (Lesson 6: twice, STORYBOARD § Type, "An echo ring"; Lesson 5's was 3);
                               `scale` divides the stroke, for rings drawn inside a scaled group (2 px on
                               screen at any place)
*/
;(function () {
  const L = window.L
  const clamp = L.clamp

  L.prog = (t, t0, dur, ease = 'power2.inOut') => {
    if (dur <= 0) return t >= t0 ? 1 : 0
    return L.ease(ease)(clamp((t - t0) / dur))
  }

  const blend = (a, b, u) => {
    if (typeof a === 'number') return a + (b - a) * u
    if (Array.isArray(a)) return a.map((v, i) => blend(v, b[i], u))
    const o = {}
    for (const k of Object.keys(a)) o[k] = k in b ? blend(a[k], b[k], u) : a[k]
    return o
  }
  L.track = (t, v0, moves = []) => {
    let v = v0
    for (const m of moves) {
      if (t <= m.at) break
      v = blend(v, m.to, L.prog(t, m.at, m.dur, m.ease || 'power2.inOut'))
    }
    return v
  }

  L.env = (t, t0, up, hold = 0, down = up, ease = 'sine.inOut') => {
    if (t <= t0) return 0
    const e = L.ease(ease)
    if (t < t0 + up) return e((t - t0) / up)
    if (t <= t0 + up + hold) return 1
    if (t < t0 + up + hold + down) return 1 - e((t - t0 - up - hold) / down)
    return 0
  }

  L.PULSE = { label: 0.2, bead: 0.2, chip: 0.08, pill: 0.08, tile: 0.05, key: 0.05, bar: 0.15, ring: 0.05 }
  L.pulse = (t, times, kind = 'label', { long = false, amp = null } = {}) => {
    const A = amp ?? L.PULSE[kind] ?? 0.1
    const up = long ? 0.2 : 0.15, down = long ? 0.8 : 0.6
    let k = 0
    for (const t0 of [].concat(times)) if (t0 != null) k = Math.max(k, L.env(t, t0, up, 0, down))
    return 1 + A * k
  }
  // Lesson 6 (LEAD-ANSWERS 91): an envelope that is an ALPHA: a ramp shorter than 0.3 s is linear, a longer one keeps
  // the ease (sine.inOut). L.lit, L.glow and L.run use it; L.env stays as it was for scales (L.pulse)
  L.envA = (t, t0, up, hold = 0, down = up, ease = 'sine.inOut') => {
    if (t <= t0) return 0
    if (t < t0 + up) return L.ease(up < 0.3 ? 'none' : ease)((t - t0) / up)
    if (t <= t0 + up + hold) return 1
    if (t < t0 + up + hold + down) return 1 - L.ease(down < 0.3 ? 'none' : ease)((t - t0 - up - hold) / down)
    return 0
  }
  L.lit = (t, times, { long = false } = {}) => {
    let k = 0
    for (const t0 of [].concat(times)) if (t0 != null) k = Math.max(k, long ? L.envA(t, t0, 0.2, 0.3, 0.8) : L.envA(t, t0, 0.15, 0.1, 0.45))
    return k
  }
  L.light = (t, times, up = 0.3, down = 0.4) => {
    let k = 0
    for (const t0 of [].concat(times)) if (t0 != null) k = Math.max(k, L.prog(t, t0, up, 'none') * (1 - L.prog(t, t0 + up, down, 'none')))
    return k
  }
  L.glow = (t, times, { up = 0.25, hold = 0.2, down = 0.5 } = {}) => {
    let k = 0
    for (const t0 of [].concat(times)) if (t0 != null) k = Math.max(k, L.envA(t, t0, up, hold, down))
    return k
  }
  L.run = (t, t0, dur = 0.6) => {
    if (t < t0 || t > t0 + dur + 0.2) return null
    const u = L.prog(t, t0, dur, 'sine.inOut')
    return { u, a: L.envA(t, t0, 0.1, dur - 0.1, 0.2) }                 // its alpha linear in 0.1 s and out 0.2 s
  }

  // Lesson 6: a route for something carried across the frame (the specimen's pairs, the travelling numbers): straight
  // legs through the given points, each corner rounded by a quadratic of `radius` px (less where a leg is short),
  // walked by arc length. route.at(u) -> [x, y] for u 0..1 of the length; route.len
  L.route = (pts, radius = 60) => {
    const segs = []
    let prev = pts[0]
    for (let i = 1; i < pts.length; i++) {
      const p = pts[i]
      if (i < pts.length - 1) {
        const n = pts[i + 1]
        const l0 = Math.hypot(p[0] - prev[0], p[1] - prev[1]), l1 = Math.hypot(n[0] - p[0], n[1] - p[1])
        const r = Math.min(radius, l0 / 2, l1 / 2)
        const a = [p[0] + ((prev[0] - p[0]) * r) / (l0 || 1), p[1] + ((prev[1] - p[1]) * r) / (l0 || 1)]
        const b = [p[0] + ((n[0] - p[0]) * r) / (l1 || 1), p[1] + ((n[1] - p[1]) * r) / (l1 || 1)]
        segs.push({ kind: 'line', a: prev, b: a })
        segs.push({ kind: 'quad', a, c: p, b })
        prev = b
      } else segs.push({ kind: 'line', a: prev, b: p })
    }
    // each piece's length (a quadratic sampled at 24 steps) and a lookup by arc length
    const pt = (sg, v) => sg.kind === 'line'
      ? [L.lerp(sg.a[0], sg.b[0], v), L.lerp(sg.a[1], sg.b[1], v)]
      : [(1 - v) * (1 - v) * sg.a[0] + 2 * v * (1 - v) * sg.c[0] + v * v * sg.b[0], (1 - v) * (1 - v) * sg.a[1] + 2 * v * (1 - v) * sg.c[1] + v * v * sg.b[1]]
    const table = []
    let len = 0
    for (const sg of segs) {
      const n = sg.kind === 'line' ? 1 : 24
      let q = pt(sg, 0)
      for (let k = 1; k <= n; k++) {
        const v = k / n, w = pt(sg, v), d = Math.hypot(w[0] - q[0], w[1] - q[1])
        table.push({ sg, v0: (k - 1) / n, v1: v, s0: len, s1: len + d })
        len += d
        q = w
      }
    }
    return {
      len, pts,
      at(u) {
        const s = L.clamp(u) * len
        let lo = 0, hi = table.length - 1
        while (lo < hi) { const m = (lo + hi) >> 1; if (table[m].s1 < s) lo = m + 1; else hi = m }
        const e = table[lo], f = e.s1 > e.s0 ? (s - e.s0) / (e.s1 - e.s0) : 0
        return pt(e.sg, L.lerp(e.v0, e.v1, f))
      },
    }
  }

  L.SWAP = { out: 0.12, in: 0.13, dy: 12 }
  L.swap = (t, t0, k, from, to) => {
    // Lesson 6 (LEAD-ANSWERS 85): in sequence, never both drawn: the old label out over 0.12 s (rising 12 px), then
    // the new one in over 0.13 s (from 12 px below); alphas linear, the slides eased (LEAD-ANSWERS 72, 91)
    const t1 = t0 + 0.05 * k, S = L.SWAP
    const o = L.prog(t, t1, S.out, 'none'), i = L.prog(t, t1 + S.out, S.in, 'none')
    return [{ text: from, a: 1 - o, dy: -S.dy * L.prog(t, t1, S.out, 'power2.in') },
      { text: to, a: i, dy: S.dy * (1 - L.prog(t, t1 + S.out, S.in, 'power2.out')) }]
  }

  L.fade = (t, tIn, tOut, { dIn = 0.2, dOut = 0.2, rise = 0, up = 0, upFast = false, easeIn = null, easeOut = null } = {}) => {
    // Lesson 6: under 0.3 s a fade is linear (STORYBOARD § Type, Timing), whatever curve is named (LEAD-ANSWERS 91)
    easeIn = dIn < 0.3 ? 'none' : easeIn || 'power2.out'
    easeOut = dOut < 0.3 ? 'none' : easeOut || 'power2.in'
    const aIn = tIn == null ? 1 : L.prog(t, tIn, dIn, easeIn)
    let aOut = 0, dy = 0
    if (tOut != null) {
      // up fast (LEAD-ANSWERS 72): the alpha linear over its 0.3 s, power3.in on the rise only
      const d = upFast ? 0.3 : dOut
      aOut = L.prog(t, tOut, d, upFast ? 'none' : easeOut)
      dy -= (upFast ? 16 * L.prog(t, tOut, d, 'power3.in') : up * aOut)
    }
    if (rise && tIn != null) dy += rise * (1 - L.prog(t, tIn, Math.max(dIn, 0.4), 'power2.out'))
    return { a: aIn * (1 - aOut), dy }
  }

  // A long, slow move that never stands still (the 10 s push to F-gauge, critic-kit-01 item 7): linear between
  // two ramps of `ramp` seconds whose speed eases in and out by smoothstep, so after `ramp` / 2 the move is
  // already at more than half its speed. Use it as an ease: cam.to(at, 10, 'F-gauge', L.steady(10)).
  L.steady = (dur, ramp = 0.3) => {
    const r = Math.min(0.45, ramp / dur), vmax = 1 / (1 - r)
    const S = (x) => x * x * x - 0.5 * x * x * x * x        // the integral of smoothstep from 0 to x
    return (u) => {
      u = L.clamp(u)
      if (u < r) return vmax * r * S(u / r)
      if (u > 1 - r) return 1 - vmax * r * S((1 - u) / r)
      return vmax * (r / 2 + (u - r))
    }
  }
  L.echoRings = (parent, { dur = 0.5, grow = 2, width = 2, color = L.C.chrome, max = 4, a0 = 0.8 } = {}) => {
    const g = L.svg('g', { class: 'echo' }, parent)
    const pool = []
    for (let i = 0; i < max; i++) pool.push(L.svg('circle', { fill: 'none', stroke: color, 'stroke-width': width, opacity: 0 }, g))
    return {
      g,
      draw(t, rings = [], scale = 1) {
        let n = 0
        for (const r of rings) {
          const tau = t - r.t
          if (tau < 0 || tau > dur || n >= max) continue
          const u = tau / dur
          const el = pool[n++]
          el.setAttribute('cx', L.f2(r.x))
          el.setAttribute('cy', L.f2(r.y))
          el.setAttribute('r', L.f2(r.r * (1 + (grow - 1) * L.ease('power2.out')(u))))
          el.setAttribute('opacity', (a0 * Math.pow(1 - u, 1.4)).toFixed(3))
          el.setAttribute('stroke-width', (width / scale).toFixed(3))
        }
        for (; n < max; n++) pool[n].setAttribute('opacity', '0')
      },
    }
  }
})()
