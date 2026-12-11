/* Find Your Pitch, Lesson 7 kit: the camera as framings. Lesson 6's frames.js with the same names; what Lesson 7
   changed (KIT-HYGIENE 6, 9, 10 and "Also found") is marked "Lesson 7" in the code:
     L.FRAMES, L.MOVES  this film's framings and moves (HANDOFFS § Framings, § Camera moves): F0, F-col, F-siren,
                        F-listen, F-climb, F-turn, F-sing, F-end. Lesson 6's F-lift, F-bead, F-start, F-two and
                        F-swap are gone
     L.RATES            { back: 0.15, far: 0.5, under: 1.6, mid: 1, near: 1.6, floor: 1.5 }: the turn's rates, one
                        per layer, for EVERY push and pull (STORYBOARD § The world): the far glows, the staves, the
                        bokeh, the world, the dust, and the floor about its horizon (it scales about y 840 and
                        about the push's own x, so its line never leaves y 840)
     L.ZOOM             { back: 1, far: 1, under: 1, mid: 1, near: 1, floor: 0 }: a zoom, no layer parting (the end
                        card's 3 %; the title's 4 % is L.TITLE's own)
     L.frameRig(room, { from, rates = L.RATES })   every layer's transform is carried move by move from where the
                        last move left it, at that move's rates: cam.to(at, dur, to, ease, { rates }). The room's
                        back layer and floor layer are now moved too. L.SLOW_MOVE, L.SLOW_SCALE and L.SLOW_K (one
                        far rate for slow pushes, now slow zooms) are retired: L.SLOW_K is kept as a name for L.RATES, cam.slowAt
                        returns null
     L.roomCut          its ghost layers carry data-clear-skip (KIT-HYGIENE 9), and it ghosts the back and floor
                        layers too, since the rig now moves them
     L.typeLayer        draw(t, cam) names the camera's scale in a dx under 0.01 px on each of its texts, so
                        Chromium lays the type out again whenever the scale changes (KIT-HYGIENE 10: without it a
                        frame after a push kept the glyph positions of the scale it was last laid out at, and
                        differed by seek order). The kit pass: laid out again on every frame; on whole pixels at rest
                        and fractional while the camera moves (S6's local code, now the kit's); its type is set with
                        text-rendering: geometricPrecision (laid out at the layer's raster: no baseline steps)
   L.approach (the pass into a bead) is Lesson 6's and is not used in this film; it is kept as it was.
   The rest of this header is Lesson 6's.

   Find Your Pitch, Lesson 6 kit: the camera as framings. window.L, after marks.js. Lesson 5's frames.js
   with the same names and signatures, this film's framings (HANDOFFS § Framings) and moves (§ Camera moves),
   and two makers Lesson 5 kept in its scenes: the pass into a bead (L.approach) and world type rastered at
   its largest size (L.typeLayer).

   HANDOFFS § Shared formulas. A framing is (s, ox, oy) for the mid layer: x' = s x + ox, y' = s y + oy,
   from world coordinates (F0's pixels) to the screen. Layer k (far 0.25, mid 1, near 1.6; the under
   layer, the bokeh, moves as near) draws at scale 1 + k (s - 1) with offset (k (ox - px) + px,
   k (oy - py) + py), where (px, py) is the part of the offset a pan put there: a push, pull, truck or
   crane moves the layers apart, a pan moves them all by the same amount (this film has no pan). A move
   to a named framing eases px and py back to 0 with the rest, so every layer lands on that framing
   exactly. The floor and the hosts are not moved (room.floorLayer and room.top are screen space).

     L.FRAMES                                   the named framings, { s, ox, oy } (Lesson 6: F0, F-lift, F-bead,
                                                      F-start, F-two, F-swap, F-turn, F-end; HANDOFFS § Framings)
     L.MOVES                                    the camera moves (HANDOFFS § Camera moves) as data: { name, from,
                                                      to, dur, ease, board: [t0, t1], anchor } with each one's
                                                      anchor in words (BUILD-GUIDE § The camera gives the calls)
     const cam = L.frameRig(room, { from: 'F0' })
     cam.to(at, dur, 'F-gauge' | { s, ox, oy }, ease, { slow })   s, ox and oy (and the pan part) on one
                                                      curve; Lesson 6: a slow push (3 s or more, 10 % of scale or less,
                                                      unless `slow` says) moved far 0, near 2.5 (L.SLOW_K); retired
     cam.pan(at, dur, { x, y }, ease)                 every layer by the same amount (unused here)
     cam.hermite(at, dur, to)                         from the moves so far, at their rates, to rest at `to`
     cam.curve(at, dur, fn)                           fn(u) -> { s, ox, oy } for u in 0..1
     cam.state(t)  cam.matrix(t, layer)  cam.map(x, y, t, layer)  cam.inv(X, Y, t, layer)
     cam.scale(t, layer)  cam.slide(t, layer)  cam.slowAt(t)  cam.apply(t)  cam.drive(tl, D)
     cam.edgeAlpha(box, t, layer, { margin = 16, ramp = 24 })   a world box's alpha by its distance to the
                                                      frame's edge: give it to every world chip and tag, so
                                                      none shows cropped or within 16 px of an edge
     L.roomCut(room, { from, at = 0, dur = 0.3 }) -> { draw(t, T) }   a matched cut's room: the outgoing
                                                      framing's staves, bokeh and dust over the room at rest,
                                                      crossfaded over 0.3 s (HANDOFFS § The cuts)
     L.frameAbout(s, wx, wy, sx = wx, sy = wy)        the framing of scale s that puts world (wx, wy) at
                                                      screen (sx, sy): { s, ox: sx - s wx, oy: sy - s wy }
     L.approach(room, cam, { at, dur = 0.7, from = 'F-lift', to = 'F-bead', world = [420, 565], r0 = 24,
                rEnd = 1200, crisp = 300, blur = 60, blurAt = 900, easeIn = 0.12 })
                -> { g(t), lift(t), r(t), xy(t), on(t), sphere, draw(t, T) }
                                                      the pass through a bead (1k; Lesson 5's approach, DECISIONS
                                                      164 and 171 there): adds the camera's curve from `from` to
                                                      `to` over [at, at + dur] on one progress g, the bead's radius
                                                      on screen in log scale (r0 to rEnd); the room's scale takes
                                                      the first part of that ratio and the bead's place eases to
                                                      the frame's centre. LEAD-ANSWERS 104: the first `easeIn` s
                                                      ease in from rest (the camera's place, the bead's growth and
                                                      the staves' and bokeh's lift), so the first frame travels a
                                                      few px. Its draw paints, in its own layer at the top of
                                                      room.top (make it after the hosts), the pass's sphere
                                                      (L.approach.sphere), with the room's vignette going as the
                                                      sphere covers the frame. The scene hides its world bead from
                                                      `at` (on(t)), and fades what it puts under the bead's light
                                                      on lift(t), 0 to 1: the share of the frame's brightening the
                                                      sphere has done by t (the pass's time is given in proportion
                                                      to it, so the frame's mean luma rises at an even rate). The
                                                      old `dim`, `dimFrom`, `dimTo` and `fieldIn` are gone (given,
                                                      they are ignored)
     L.approach.sphere(layer, { hand = [40, 120], q = 0.1 }) -> { wrap, body, draw({ x, y, r, T }) | draw(null) }
                                                      the pass's one body, both ways (S1 grows it, S2 shrinks it:
                                                      LEAD-ANSWERS 104): the chart's bead, handing over between
                                                      `hand`'s two radii to a sphere shaded from the upper left to
                                                      its edge (no rim, no stroke), always at alpha 1, so nothing
                                                      behind shows through. As it covers the frame its shading
                                                      darkens toward the field's own values (L.FIELD: the no-flash
                                                      level of LEAD-ANSWERS 92 and 95), by k = c (1 + q) / (c + q)
                                                      for c the share of the frame inside it, so the frame's mean
                                                      luma rises steadily and never sags; once it covers the
                                                      frame's corners it is the field, breathing 2 % from film
                                                      time T with the field's grain. Crisp to r 300, defocusing to
                                                      60 px of blur by r 900 (the grain stays sharp over it).
                                                      LEAD-ANSWERS 118: its one small specular is in its own layer,
                                                      never blurred, whole to r 900 and gone by r 1200; the light
                                                      it and the highlight keep is taken out of the falloff (its
                                                      outer stops darken toward the ground by e, solved each frame
                                                      on the frame's grid), so the frame's mean luma stays on the
                                                      pass's curve (with a lead of up to 1.0 from r 220 to 1200).
                                                      draw returns { k, cover, blur, m, h (the specular), e }
     L.typeLayer(room, { max = 1, before = room.near }) -> { div, svg, g, draw(t, cam) }
                                                      world type in its own composited layer, drawn into `g` in
                                                      world px but rastered at `max` times (its largest size on
                                                      screen), so the camera only ever scales it down, and moved by
                                                      a CSS transform at sub-pixel positions (Lesson 5's floatLayer,
                                                      DECISIONS 202 and 233 there): the promise's labels (max 1.5),
                                                      the guide's names and lines (max 1.2, L.guide puts them here).
                                                      draw(t, cam) every frame after cam.apply(t)

   Times are scene times. Add moves in time order. A move that spans a cut is written the same way in
   both scenes, from the same cue, so both evaluate one curve. While the bokeh and the staves slide
   against the diagram the rig lifts them (from 10 px a second, full at 250; the staves by their
   vertical slide, 20 to 200; L.BOKEH_LIFT 5, L.STAVE_LIFT 4), so a push reads as a push, and every
   frame at rest is as before. Lesson 6 (LEAD-ANSWERS 88, replacing 73's light): a slow push (a 'to' of
   L.SLOW_MOVE, 3 s, or longer that changes the scale by 10 % or less: the two 6 % pushes and the 3 % end
   push) slides the layers too slowly for that, so it takes real parallax instead: over that move the far
   layer stands still (k 0) and the near layers move 2.5 times the chart (L.SLOW_K), with no change of
   light. Each layer's transform is carried move by move from where the last move left it, so a layer
   never jumps where its k changes; a move's own `slow` (cam.to's fifth argument, { slow }) overrides the
   rule. A move under 1/30 s is a cut written as a move: the frame that spans it lifts nothing (the
   kit-room lab).
*/
;(function () {
  const L = window.L
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x))

  // a move shorter than this is a cut written as a move (a to() of a few ms): a frame whose slide spans it
  // lifts nothing, so the cut shows as one change (LAB-CHECKS 2)
  const CUT_DUR = 1 / 30
  // Lesson 7 (KIT-HYGIENE 6): one rate per layer, for every push and pull; a zoom parts nothing
  L.RATES = { back: 0.15, far: 0.5, under: 1.6, mid: 1, near: 1.6, floor: 1.5 }
  L.ZOOM = { back: 1, far: 1, under: 1, mid: 1, near: 1, floor: 0 }
  L.SLOW_MOVE = 3; L.SLOW_SCALE = 0.1; L.SLOW_K = L.RATES          // retired names (Lesson 6's one far rate)
  // Lesson 7's framings (HANDOFFS § Framings): x' = s x + ox, y' = s y + oy
  L.FRAMES = {
    F0: { s: 1, ox: 0, oy: 0 },
    'F-col': { s: 1.3, ox: -60, oy: -198 },                     // about world (200, 660): the column x 330 to 798, y 127 to 813
    'F-siren': { s: 1.06, ox: -45.6, oy: -23.04 },              // about world (760, 384): left of the chart's middle
    'F-listen': { s: 1.1, ox: -54, oy: -38.4 },                 // about world (540, 384)
    'F-climb': { s: 1.08, ox: -64, oy: -39.52 },                // about world (800, 494): by the trace's nearest point
    'F-turn': { s: 1.2, ox: -240, oy: -81.6 },                  // about world (1200, 408): the guide x 840 to 1800, y 120 to 638
    'F-sing': { s: 1.5, ox: -750, oy: -156 },                   // about world (1500, 312): the guide x 600 to 1800, y 96 to 744
    'F-end': { s: 1.03, ox: -28.8, oy: -16.2 },                 // 3 % about (960, 540): a zoom (L.ZOOM)
  }
  // The moves (HANDOFFS § Camera moves; the board's times, orientation only: a scene keys each to its anchor).
  // Fix round 02 (LEAD-ANSWERS 113, 133): the three long slow moves (5c, 6e, 8f) are slow zooms, as the board names
  // them; they keep the rig's parting (L.RATES), which at their speed does not show, and nothing is brightened. Their
  // check is the slowest frame corner over 8 px a second (`corner`). The end card's is a zoom with no parting (L.ZOOM).
  // A short move keeps its board length from its start; a long one runs between the anchors of the sound it carries.
  // corner: the slowest frame corner's travel, px a second (STORYBOARD § Camera plan; lab/kit-room/MOVES.md measures it)
  L.MOVES = [
    { name: 'push to F-col', scene: 's01-cold-open', from: 'F0', to: 'F-col', dur: 1.3, ease: 'power2.inOut', board: [4.31, 5.61], anchor: "word('b1', 0)", corner: 107 },
    { name: 'pull to F0 (the slice set down)', scene: 's01-cold-open', from: 'F-col', to: 'F0', dur: 1.2, ease: 'power2.inOut', board: [37.6, 38.8], anchor: "word('b4', 'sits', 'start', 0.41)" },
    { name: 'slow zoom to F-siren', scene: 's05-siren', from: 'F0', to: 'F-siren', dur: 6, ease: 'L.steady(6)', board: [80.445, 86.445], anchor: "at('siren') to at('siren', 'end')", corner: 8.5 },
    { name: 'pull to F0 (after the siren)', scene: 's05-siren', from: 'F-siren', to: 'F0', dur: 1.2, ease: 'power2.inOut', board: [86.75, 87.95], anchor: "word('o4', 0)" },
    { name: 'slow zoom to F-listen', scene: 's06-sounds', from: 'F0', to: 'F-listen', dur: 6, ease: 'L.steady(6)', board: [119.035, 125.035], anchor: "at('siren-trill') to at('siren-trill', 'end')", corner: 11.0 },
    { name: 'pull to F0 (the whole key)', scene: 's06-sounds', from: 'F-listen', to: 'F0', dur: 1.2, ease: 'power2.inOut', board: [142.26, 143.46], anchor: "word('o6', 0)" },
    { name: 'slow zoom to F-climb', scene: 's08-middle', from: 'F0', to: 'F-climb', dur: 7, ease: 'L.steady(7)', board: [218.105, 225.105], anchor: "at('climb') to at('climb', 'end')", corner: 10.7 },
    { name: 'pull to F0 (the answer)', scene: 's08-middle', from: 'F-climb', to: 'F0', dur: 1.2, ease: 'power2.inOut', board: [226.54, 227.74], anchor: "word('b20', 'near')" },
    { name: 'push to F-turn', scene: 's11-your-turn', from: 'F0', to: 'F-turn', dur: 1.4, ease: 'power2.inOut', board: [340.91, 342.31], anchor: "word('b34', 0)", corner: 118 },
    { name: 'push to F-sing', scene: 's11-your-turn', from: 'F-turn', to: 'F-sing', dur: 1.2, ease: 'power2.inOut', board: [391.85, 393.05], anchor: "word('b38', 0, 'start', 0.60)", corner: 51 },
    { name: 'pull to F-turn (after the window)', scene: 's11-your-turn', from: 'F-sing', to: 'F-turn', dur: 1.2, ease: 'power2.inOut', board: [405.025, 406.225], anchor: "at('turn', 'end')" },
    { name: 'slow zoom to F-end', scene: 's14-end', from: 'F0', to: 'F-end', dur: 6.2, ease: 'sine.inOut', board: [543.235, 549.435], anchor: "at('end') to D", rates: 'L.ZOOM' },
  ]
  L.frameAbout = (s, wx, wy, sx = wx, sy = wy) => ({ s, ox: sx - s * wx, oy: sy - s * wy })

  // The room across a matched cut (HANDOFFS § The cuts): the incoming scene draws the room as the outgoing scene
  // left it (its glows, staves, bokeh, floor and dust at the outgoing framing's layer transforms, at rest) over
  // its own room at F0 and crossfades the two over `dur` (0.3 s) from `at`, so the cut never snaps the room while
  // the carried object, drawn by the incoming scene on the same pixels, holds still. Call it after L.room, before
  // any layer is drawn into; draw it every frame with the scene time and the film time (the dust's).
  // Lesson 7: the ghosts are marked data-clear-skip (KIT-HYGIENE 9: the room is not type or marks), take the
  // outgoing framing at `rates` (L.RATES), and include the back and floor layers, which the rig now moves
  L.roomCut = (room, { from, at = 0, dur = 0.3, ease = 'power1.inOut', dust = {}, rates = L.RATES } = {}) => {
    const rig = L.frameRig(null, { from, rates })
    const ghost = {}
    for (const [name, key] of [['back', 'back'], ['far', 'far'], ['under', 'under'], ['floorLayer', 'floor'], ['near', 'near']]) {
      if (!room[name]) continue
      const d = L.el('div', { class: 'layer ghost ghost-' + key, 'data-layout-allow-overflow': '', 'data-clear-skip': '' })
      Object.assign(d.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px', pointerEvents: 'none', transformOrigin: '0 0' })
      room[name].after(d)
      // Lesson 7: a layer that has once been faded stays in a compositing layer of its own in Chromium, and its
      // soft glows then blend a level or two differently (the whole frame, by seek order: lab/kit-probe/SEEK.md).
      // So each layer this cut fades is in one from the scene's first frame, whatever was rendered before
      room[name].style.willChange = 'opacity'
      const m = rig.matrix(0, key)
      d.style.transform = `matrix(${m.a.toFixed(5)}, 0, 0, ${m.a.toFixed(5)}, ${m.e.toFixed(2)}, ${m.f.toFixed(2)})`
      if (name !== 'near') for (const c of room[name].children) d.appendChild(c.cloneNode(true))
      ghost[name] = d
    }
    const ghostDust = ghost.near ? L.filmDust(ghost.near, dust) : null
    for (const d of Object.values(ghost)) { d.style.opacity = '0'; d.style.display = 'none' }
    const cutObj = {
      ghost, at, dur,
      draw(t, T) {
        // inside its window the ghost fades out over the room fading in; outside it nothing is shown, and the
        // room is handed back at full (several cuts may share a room: only the one in its window touches it)
        // Lesson 7: the room's own layers are set from t alone, in the window and out of it, so a frame after the
        // cut is the same reached directly or through the window (seek order: a layer left at an explicit
        // "opacity: 1" after the crossfade differed from one never touched, over the whole frame, by up to 4 levels)
        const inWin = t >= at - 1e-6 && t <= at + dur
        const a = inWin ? 1 - L.prog(t, at, dur, ease) : 0
        const other = room._cuts.some((c) => c !== cutObj && t >= c.at - 1e-6 && t <= c.at + c.dur)
        for (const [name, d] of Object.entries(ghost)) {
          d.style.opacity = a.toFixed(3)
          d.style.display = a <= 0.001 ? 'none' : ''
          if (inWin) room[name].style.opacity = (1 - a).toFixed(3)
          else if (!other) room[name].style.opacity = '1'
        }
        if (ghostDust && a > 0.001) ghostDust(T)
        return a
      },
    }
    room._cuts = room._cuts || []
    room._cuts.push(cutObj)
    return cutObj
  }
  const frameOf = (f) => {
    const v = typeof f === 'string' ? L.FRAMES[f] : f
    if (!v) throw new Error('no framing ' + f)
    return { s: v.s, ox: v.ox, oy: v.oy, px: v.px || 0, py: v.py || 0 }
  }
  L.frameOf = frameOf

  // Hermite basis on u in 0..1, ending at rest (no h11 term)
  const h00 = (u) => 2 * u * u * u - 3 * u * u + 1
  const h10 = (u) => u * u * u - 2 * u * u + u
  const h01 = (u) => 3 * u * u - 2 * u * u * u

  // Lesson 7 (KIT-HYGIENE 6): the per-layer rig. LAYERS: the room's element and its key in a rate set
  const LAYERS = [['back', 'back'], ['far', 'far'], ['under', 'under'], ['floorLayer', 'floor'], ['mid', 'mid'], ['near', 'near']]
  L.frameRig = (room, { from = 'F0', rates = L.RATES } = {}) => {
    const K = { ...L.RATES, ...rates, mid: 1 }
    const v0 = frameOf(from)
    const moves = []
    for (const [name] of LAYERS) {
      if (room && room[name]) {
        room[name].style.transformOrigin = '0 0'
        room[name].setAttribute('data-layout-allow-overflow', '')
      }
    }
    const cut = (t) => moves.some((m) => m.dur < CUT_DUR && m.at < t + 1e-9 && m.at + m.dur > t - 1 / 60 - 1e-9)
    // a framing's image on a layer of rate k: the floor scales about its horizon (y L.ROOM.FLOOR_Y stays where it
    // is) and about the framing's own x; every other layer is the framing's affine image at k
    const img = (v, k, layer) => (layer === 'floor'
      ? { a: 1 + (v.s - 1) * k, e: k * v.ox, f: -L.ROOM.FLOOR_Y * (v.s - 1) * k }
      : { a: 1 + (v.s - 1) * k, e: k * (v.ox - (v.px || 0)) + (v.px || 0), f: k * (v.oy - (v.py || 0)) + (v.py || 0) })
    const cam = {
      moves, rates: K,
      to(at, dur, to, ease = 'power2.inOut', { rates: r = null } = {}) {
        moves.push({ kind: 'to', at, dur, to: frameOf(to), ease, rates: r ? { ...K, ...r, mid: 1 } : K })
        return cam
      },
      pan(at, dur, { x = 0, y = 0 } = {}, ease = 'sine.inOut') {
        moves.push({ kind: 'pan', at, dur, dx: x, dy: y, ease })
        return cam
      },
      curve(at, dur, fn) {
        moves.push({ kind: 'curve', at, dur, fn })
        return cam
      },
      // A leg that starts where and as fast as the moves so far leave the camera at `at`, and
      // comes to rest on `to` at at + dur: s, ox and oy each a cubic Hermite in u.
      hermite(at, dur, to) {
        const T = frameOf(to)
        const eps = 1e-3
        const a = cam.state(at), b = cam.state(at - eps)
        const P = { s: a.s, ox: a.ox, oy: a.oy }
        const R = { s: (a.s - b.s) / eps * dur, ox: (a.ox - b.ox) / eps * dur, oy: (a.oy - b.oy) / eps * dur }
        const fn = (u) => ({
          s: P.s * h00(u) + R.s * h10(u) + T.s * h01(u),
          ox: P.ox * h00(u) + R.ox * h10(u) + T.ox * h01(u),
          oy: P.oy * h00(u) + R.oy * h10(u) + T.oy * h01(u),
          px: a.px * (1 - h01(u)), py: a.py * (1 - h01(u)),
        })
        moves.push({ kind: 'curve', at, dur, fn, rates: R })
        return cam
      },
      state(t) {
        let { s, ox, oy, px, py } = v0
        for (const m of moves) {
          if (t <= m.at) continue
          if (m.kind === 'curve') {
            const v = m.fn(clamp((t - m.at) / m.dur))
            s = v.s; ox = v.ox; oy = v.oy; px = v.px || 0; py = v.py || 0
            continue
          }
          const u = L.prog(t, m.at, m.dur, m.ease)
          if (m.kind === 'to') {
            s += (m.to.s - s) * u; ox += (m.to.ox - ox) * u; oy += (m.to.oy - oy) * u
            px += (m.to.px - px) * u; py += (m.to.py - py) * u
          } else {
            ox += m.dx * u; oy += m.dy * u; px += m.dx * u; py += m.dy * u
          }
        }
        return { s, ox, oy, px, py }
      },
      // a layer's transform: carried move by move (each from where the last left it), at that move's rate for the
      // layer. With one rate set throughout it is the state's image on the layer
      matrix(t, layer = 'mid') {
        let M = img(v0, K[layer] ?? 1, layer)
        for (const m of moves) {
          if (t <= m.at) continue
          if (m.kind === 'curve') { M = img(m.fn(clamp((t - m.at) / m.dur)), K[layer] ?? 1, layer); continue }
          const u = L.prog(t, m.at, m.dur, m.ease)
          if (m.kind === 'to') {
            const T = img(m.to, m.rates[layer] ?? 1, layer)
            M = { a: M.a + (T.a - M.a) * u, e: M.e + (T.e - M.e) * u, f: M.f + (T.f - M.f) * u }
          } else if (layer !== 'floor') M = { a: M.a, e: M.e + m.dx * u, f: M.f + m.dy * u }
        }
        return M
      },
      map(x, y, t, layer = 'mid') {
        const m = cam.matrix(t, layer)
        return [m.a * x + m.e, m.a * y + m.f]
      },
      inv(X, Y, t, layer = 'mid') {
        const m = cam.matrix(t, layer)
        return [(X - m.e) / m.a, (Y - m.f) / m.a]
      },
      scale(t, layer = 'mid') { return cam.matrix(t, layer).a },
      // How fast a layer (the near one unless named) slides against the diagram, in px a second, at
      // the worst of the frame's corners and centre (axis 'y': its vertical part only): 0 at rest
      // and through a pan, hundreds through a push or a pull.
      slide(t, layer = 'near', axis = 'xy') {
        const d = 1 / 60
        const A = cam.matrix(t, layer), A0 = cam.matrix(t - d, layer)
        const M = cam.matrix(t, 'mid'), M0 = cam.matrix(t - d, 'mid')
        let worst = 0
        for (const [X, Y] of [[0, 0], [1920, 0], [0, 1080], [1920, 1080], [960, 540]]) {
          const nx = (X - A.e) / A.a, ny = (Y - A.f) / A.a, mx = (X - M.e) / M.a, my = (Y - M.f) / M.a
          const dx = A0.a * nx + A0.e - (M0.a * mx + M0.e), dy = A0.a * ny + A0.f - (M0.a * my + M0.f)
          worst = Math.max(worst, axis === 'y' ? Math.abs(dy) : Math.hypot(dx, dy))
        }
        return worst / d
      },
      // how fast the frame's slowest corner travels over the world, px a second (STORYBOARD § Camera plan: more
      // than 8 for every push): the least, over the four corners, of the corner's world point's speed on screen
      corner(t) {
        const d = 1 / 60, M = cam.matrix(t, 'mid'), M0 = cam.matrix(t - d, 'mid')
        let least = Infinity
        for (const [X, Y] of [[0, 0], [1920, 0], [0, 1080], [1920, 1080]]) {
          const wx = (X - M0.e) / M0.a, wy = (Y - M0.f) / M0.a
          least = Math.min(least, Math.hypot(M.a * wx + M.e - X, M.a * wy + M.f - Y))
        }
        return least / d
      },
      cutAt(t) { return cut(t) },
      slowAt() { return null },                          // retired with L.SLOW_K
      // a world box's alpha against the frame's edge: 1 while the box on screen keeps `margin` + `ramp` px inside
      // every edge, 0 once it comes within `margin` of one (so a chip is never shown cropped, nor closer than
      // 16 px to the edge, at any framing or in any move)
      edgeAlpha(box, t, layer = 'mid', { margin = 16, ramp = 24 } = {}) {
        const [X0, Y0] = cam.map(box.x0, box.y0, t, layer), [X1, Y1] = cam.map(box.x1, box.y1, t, layer)
        const d = Math.min(X0, Y0, 1920 - X1, 1080 - Y1) - margin
        return clamp(d / ramp)
      },
      // a host's body box (screen px, what L.mercGate's draw returns) as a world box at t: the keep-out a world
      // drawing fades its faint lines round (L.column, L.rangeChart, L.guide: `keep`)
      worldBox(box, t) {
        if (!box) return null
        const [x0, y0] = cam.inv(box.x0, box.y0, t), [x1, y1] = cam.inv(box.x1, box.y1, t)
        return { x0, y0, x1, y1, s: cam.scale(t) }
      },
      apply(t) {
        const st = cam.state(t)
        for (const [name, key] of LAYERS) {
          if (!room || !room[name]) continue
          const m = cam.matrix(t, key)
          room[name].style.transform = `matrix(${m.a.toFixed(5)}, 0, 0, ${m.a.toFixed(5)}, ${m.e.toFixed(2)}, ${m.f.toFixed(2)})`
        }
        // the near bokeh lifts while it slides against the diagram (from 10 to 250 px a second), the staves by
        // their vertical slide (20 to 200), so a push reads as a push and every frame at rest is as before
        if (room && room.bokeh) {
          const v = cam.slide(t), u = cut(t) ? 0 : clamp((v - 10) / 240), w = u * u * (3 - 2 * u)
          room.bokeh.style.opacity = ((1 + (L.BOKEH_LIFT - 1) * w) / L.BOKEH_LIFT).toFixed(4)
          if (room.holdBokeh) room.holdBokeh()
        }
        if (room && room.staves) {
          const v = cam.slide(t, 'far', 'y'), u = cut(t) ? 0 : clamp((v - 20) / 180), w = u * u * (3 - 2 * u)
          room.staves.style.opacity = ((1 + (L.STAVE_LIFT - 1) * w) / L.STAVE_LIFT).toFixed(4)
        }
        return st
      },
      drive(tl, D) { L.clock(tl, D, (t) => cam.apply(t)); return cam },
    }
    return cam
  }

  /* ---------------------------------------------------------------- Lesson 6: world type rastered at its largest size */
  L.typeLayer = (room, { max = 1, before = null } = {}) => {
    const host = (before || room.near).parentNode
    const div = L.el('div', { class: 'layer type-layer', 'data-layout-allow-overflow': '' })
    Object.assign(div.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px', transformOrigin: '0 0', willChange: 'transform', pointerEvents: 'none' })
    host.insertBefore(div, before || room.near)
    // the SVG is laid out at max x the frame, its content in world px under scale(max), so the layer is rastered
    // at its largest size; the CSS transform then scales it by (camera scale) / max, never above 1
    const svg = L.svg('svg', { width: (1920 * max).toFixed(0), height: (1080 * max).toFixed(0), viewBox: `0 0 ${(1920 * max).toFixed(0)} ${(1080 * max).toFixed(0)}`, 'data-layout-allow-overflow': '' }, div)
    // the kit pass: text-rendering geometricPrecision, so Chrome lays the type out at the layer's own raster, not at
    // each frame's screen scale (below)
    Object.assign(svg.style, { position: 'absolute', left: '0', top: '0', overflow: 'visible', textRendering: 'geometricPrecision' })
    const g = L.svg('g', { transform: `scale(${max})` }, svg)
    const texts = g.getElementsByTagName('text')          // live: a text added later is laid out with the rest
    return {
      div, svg, g, max,
      // Lesson 7 (KIT-HYGIENE 10): `extra` is any further scale the type stands at (an object's own); the dx names
      // the whole scale, so the type is laid out again whenever it changes
      // Lesson 7's kit pass (LEAD-ANSWERS 159, 163; S6's local code, 151 item 6 and 157 item 7, now the kit's):
      //   - at rest (the camera where it was 0.05 s before) the layer stands on whole pixels: a composited layer keeps
      //     the sub-pixel phase it was last rastered at, so a fractional rest differed with seek history (0.4 px);
      //     the type moves at most 0.5 px against the world, once, 0.05 s after a move ends;
      //   - while the camera moves, its offset is fractional. Its type is set with text-rendering: geometricPrecision
      //     (above), so Chrome lays it out at the layer's own raster, not at each frame's screen scale: laid out at the
      //     screen scale, "ng" stepped 0.85 px as S11's push 1 came to rest and 0.57 px as it started; with it no step
      //     over 0.14 px. Its ink against the camera's motion still wanders by up to 0.38 px in x, frame to frame (the
      //     glyphs' sub-pixel placement; the same with the hint, without it and with a 0.01 degree turn);
      //   - the type is laid out again on every frame (its dx set to another value and back), so a frame is the same
      //     by any seek order after words show or hide.
      draw(t, cam, extra = 1) {
        const m = cam ? cam.matrix(t, 'mid') : { a: 1, e: 0, f: 0 }
        const k = m.a / max
        let rest = true
        if (cam) { const q = cam.matrix(t - 0.05, 'mid'); rest = Math.abs(m.a - q.a) < 1e-7 && Math.abs(m.e - q.e) < 1e-5 && Math.abs(m.f - q.f) < 1e-5 }
        div.style.transform = rest
          ? `matrix(${k.toFixed(6)}, 0, 0, ${k.toFixed(6)}, ${Math.round(m.e)}, ${Math.round(m.f)})`
          : `matrix(${k.toFixed(6)}, 0, 0, ${k.toFixed(6)}, ${m.e.toFixed(3)}, ${m.f.toFixed(3)})`
        const kq = (Math.round(m.a * extra * 1e4) * 1e-7).toFixed(7), alt = (Math.round(m.a * extra * 1e4 + 1) * 1e-7).toFixed(7)
        for (let i = 0; i < texts.length; i++) { texts[i].setAttribute('dx', alt); texts[i].setAttribute('dx', kq) }
      },
    }
  }

  /* ---------------------------------------------------------------- Lesson 6: the pass through a bead (1k) */
  // Lesson 5's approach (its s01, DECISIONS 164 and 171 there), made a kit call: on one progress g, the bead's
  // radius on screen in log scale from r0 to rEnd. Its time per step of ln r is a base rate (log scale: the same
  // ratio a frame while the disc is small), plus the share of the frame's brightening that step makes (so the
  // frame's change is spread out; Lesson 5 and this kit's first build gave it by the share of the frame the step
  // covers), plus an ease from rest; the whole is scaled to dur. The room's scale takes the first part of
  // that ratio (F-lift 1.2 to F-bead 2.4) and the bead's place eases from where it stands to the frame's centre.
  //
  // LEAD-ANSWERS 104 (group A's critic, finding 1), 26 November. The pass read as a fade through grey: the sphere
  // was dimmed by alpha (to 20 % from r 250), so the staves and the bokeh showed through it and the frame's mean
  // luma sagged (36, 30, 42); its rim, a stroke scaled with it, stood 20 px wide; and the camera left rest in one
  // frame (24 to 32 px). Now:
  //   - the body is one opaque sphere (L.approach.sphere) from the chart's bead to the full-frame field: alpha 1
  //     all the way, shaded to its edge with no stroke, its shading darkened toward the field's values as it
  //     covers the frame, so the mean luma only rises (about 27 to 43); L.field is no longer drawn over it: at
  //     full cover the sphere is the field, grain and breathing included;
  //   - the pass's time follows a model of the frame's mean luma (below), and lift(t) gives the scene that
  //     measure to fade its chart on: measured at 60 fps, the frame brightens by 0.1 to 0.8 a frame all the way;
  //   - the first `easeIn` s (0.12) ease in: time runs on a ramp from rest (speed 0 to its steady rate, linear),
  //     so the camera's place, the bead's growth and with them the layers' slide start from nothing; the staves'
  //     and the bokeh's lift, which the rig sets from that slide's speed, is eased over the same stretch.
  const APP = {
    // the ball's own shading, lit from the upper left, darkening to its edge: [offset, colour]
    BALL: [[0, '#f3f6f9'], [0.22, '#dfe5eb'], [0.45, '#b2bcc7'], [0.68, '#7d8895'], [0.86, '#59636e'], [1, '#3f4853']],
    FOCUS: [-0.28, -0.4],          // the highlight's place from the centre, in radii (L.chromeBall's)
    R_FIELD: 1200,                 // the radius the field is opaque to (L.FIELD.R x its soft 0.8): the sphere at its end
    Q: 0.1,                        // k = c (1 + Q) / (c + Q): how soon the shading darkens as the sphere covers the frame
                                   // (0.1: by the model below the frame's mean luma rises at every radius; 0.163 held it level from r 550 to 1050)
    HAND: [40, 120],               // the chart's bead hands over to the sphere between these radii on screen
    EASE_IN: 0.12,
    // LEAD-ANSWERS 118: the specular stays whole and crisp (its own layer, never blurred) to r SPEC[0], then goes by
    // SPEC[1], the field's radius; the light it adds is taken out of the body's falloff, not the highlight
    SPEC: [900, 1200],
    FALL: [0, 0.25, 0.7, 1, 1, 1], // each stop's share in the falloff's darkening (the hot spot none, the edge all)
    LAG: 0.35,                     // the highlight's stops lag k by this much (times 1 - FALL) ...
    LAG_R: [600, 1000],            // ... to r 600, then less, none by r 1000 (so the last frames only take the specular out)
    LEAD: 1, LEAD_R: [220, 420, 600, 1200],  // the frame's mean luma runs this far (0 to 255) ahead of round 02's
                                   // curve, coming in from r 220 to 420 and given back from r 600 to 1200 (round 02 stood
                                   // level at 40.30, the chart leaving the frame's right edge as fast as the sphere lit it)
    ROOM_Y: 17,                    // the bare room's mean luma (0 to 255) around the body, what stood in it gone under the bead's light
  }
  // the share of the frame inside a disc (a 12 px grid of the frame: 14,400 points)
  const COVER = (() => { const p = []; for (let y = 6; y < 1080; y += 12) for (let x = 6; x < 1920; x += 12) p.push(x, y); return p })()
  const coverOf = (x, y, r) => {
    if (r >= Math.max(Math.hypot(x, y), Math.hypot(1920 - x, y), Math.hypot(x, 1080 - y), Math.hypot(1920 - x, 1080 - y))) return 1
    const r2 = r * r
    let n = 0
    for (let i = 0; i < COVER.length; i += 2) { const dx = COVER[i] - x, dy = COVER[i + 1] - y; if (dx * dx + dy * dy <= r2) n++ }
    return (2 * n) / COVER.length
  }
  // LEAD-ANSWERS 118: what the body and the specular put on the frame, on the same grid, so the light the specular
  // and the highlight keep can be taken out of the falloff frame by frame. For each grid point inside the body: its
  // place on the body's gradient (an SVG radial gradient about (x, y) of radius r, focused on (fx, fy)), shared out
  // between the two stops either side (a); for those inside the specular's ellipse (centre, half-axes, turned by
  // ang), the same weighted by the specular's opacity there (b), and that opacity's sum (aS)
  const SPEC_STOPS = [[0, 1], [0.72, 0.92], [1, 0]]
  const BO = APP.BALL.map(([o]) => o)
  const share = (tg, acc, w) => {
    let j = 0
    while (j < BO.length - 2 && tg > BO[j + 1]) j++
    const f = clamp((tg - BO[j]) / (BO[j + 1] - BO[j]))
    acc[j] += w * (1 - f)
    acc[j + 1] += w * f
  }
  const shadeOf = (x, y, r, fx, fy, sp) => {
    const a = new Float64Array(BO.length), b = new Float64Array(BO.length)
    let aS = 0
    const vx = x - fx, vy = y - fy, A = vx * vx + vy * vy - r * r, r2 = r * r
    const cs = Math.cos(sp.ang), sn = Math.sin(sp.ang)
    for (let i = 0; i < COVER.length; i += 2) {
      const px = COVER[i], py = COVER[i + 1]
      if ((px - x) * (px - x) + (py - y) * (py - y) > r2) continue
      const dx = px - fx, dy = py - fy, dv = dx * vx + dy * vy, dd = dx * dx + dy * dy
      const tg = A < 0 ? clamp((dv - Math.sqrt(Math.max(0, dv * dv - A * dd))) / A) : 1
      share(tg, a, 1)
      const ux = px - sp.x, uy = py - sp.y
      const rho = Math.hypot((ux * cs + uy * sn) / sp.rx, (uy * cs - ux * sn) / sp.ry)
      if (rho < 1) {
        const al = rho < SPEC_STOPS[1][0] ? 1 - ((1 - SPEC_STOPS[1][1]) * rho) / SPEC_STOPS[1][0] : (SPEC_STOPS[1][1] * (1 - rho)) / (1 - SPEC_STOPS[1][0])
        aS += al
        share(tg, b, al)
      }
    }
    return { a, b, aS }
  }

  L.approach = (room, cam, { at, dur = 0.7, from = 'F-lift', to = 'F-bead', world = [420, 565], r0 = 24, rEnd = 1200, crisp = 300, blur = 60, blurAt = 900, easeIn = APP.EASE_IN, color = null } = {}) => {
    const FA = L.frameOf(from), FB = L.frameOf(to)
    const W_LOG = 1, W_LUMA = 4.2, W_EASE = 1.5, STEPS = 400
    const LN0 = Math.log(r0), LN1 = Math.log(rEnd)
    const ds = []
    for (let y = 5; y < 1080; y += 10) for (let x = 5; x < 1920; x += 10) ds.push(Math.hypot(x - 960, y - 540))
    ds.sort((a, b) => a - b)
    const cover = (r) => { let lo = 0, hi = ds.length; while (lo < hi) { const m = (lo + hi) >> 1; if (ds[m] <= r) lo = m + 1; else hi = m } return lo / ds.length }
    // LEAD-ANSWERS 104: the share of the pass's time that used to follow the cover now follows what the cover is
    // for, the frame's mean luma: a model of it at each radius (the room at ROOM_Y outside the body; inside, the
    // body's shading at that radius, on its way to the field's by the same k the sphere draws with), and time
    // given in proportion to its change. The frame then brightens at an even rate to the last frame (by cover
    // alone the last frame took + 1.6 of luma: the field's shading goes on opening after the corners are covered)
    const F = L.FIELD
    const Y = (c) => 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
    const yBall = APP.BALL.map(([, c]) => Y(L.hexRgb(c)))
    const yField = APP.BALL.map(([o]) => { const m = F.mixAt(o * APP.R_FIELD); return Y(F.ground.map((g, j) => g + (F.chrome[j] - g) * m)) })
    const sub = ds.filter((_, i) => i % 8 === 0)
    const lumaOf = (r) => {
      const c = cover(r), k = clamp((c * (1 + APP.Q)) / (c + APP.Q))
      const ys = yBall.map((b, i) => b + (yField[i] - b) * k)
      let sum = 0, i = 0, seg = 0
      for (; i < sub.length && sub[i] <= r; i++) {
        const rho = sub[i] / r
        while (seg < APP.BALL.length - 2 && rho > APP.BALL[seg + 1][0]) seg++
        const o0 = APP.BALL[seg][0], o1 = APP.BALL[seg + 1][0]
        sum += ys[seg] + ((ys[seg + 1] - ys[seg]) * (rho - o0)) / (o1 - o0)
      }
      return (sum + (sub.length - i) * APP.ROOM_Y) / sub.length
    }
    const lum = []
    for (let i = 0; i <= STEPS; i++) lum.push(lumaOf(Math.exp(LN0 + ((LN1 - LN0) * i) / STEPS)))
    let tv = 0
    for (let i = 1; i <= STEPS; i++) tv += Math.abs(lum[i] - lum[i - 1])
    const cum = [0]
    for (let i = 1; i <= STEPS; i++) {
      const a = LN0 + ((LN1 - LN0) * (i - 1)) / STEPS, b = LN0 + ((LN1 - LN0) * i) / STEPS
      cum.push(cum[i - 1] + (W_LOG + W_EASE * Math.exp(-((a + b) / 2 - LN0) / 0.3)) * (b - a) + (W_LUMA * Math.abs(lum[i] - lum[i - 1])) / Math.max(1e-9, tv))
    }
    const gAt = (u) => {
      const c = clamp(u) * cum[STEPS]
      let lo = 0, hi = STEPS
      while (hi - lo > 1) { const m = (lo + hi) >> 1; if (cum[m] <= c) lo = m; else hi = m }
      return (lo + (c - cum[lo]) / Math.max(1e-9, cum[hi] - cum[lo])) / STEPS
    }
    // LEAD-ANSWERS 104: time eases in from rest over the first easeIn s (its speed rising linearly to the steady
    // rate), so the first frame travels a few px instead of 24 to 32
    const eIn = Math.min(Math.max(0, easeIn), dur), rate = dur / (dur - eIn / 2)
    const warp = (u) => { const tau = clamp(u) * dur; return (tau < eIn ? (rate * tau * tau) / (2 * eIn) : rate * (tau - eIn / 2)) / dur }
    const [wx, wy] = world
    cam.curve(at, dur, (u) => {
      const g = gAt(warp(u)), sc = FA.s * Math.pow(FB.s / FA.s, g)
      const bx = L.lerp(FA.s * wx + FA.ox, FB.s * wx + FB.ox, g), by = L.lerp(FA.s * wy + FA.oy, FB.s * wy + FB.oy, g)
      return { s: sc, ox: bx - sc * wx, oy: by - sc * wy }
    })
    // its own layer at the top of room.top: the one opaque body, from the chart's bead to the field
    const sphere = L.approach.sphere(room.top, { color })
    const G = (t) => gAt(warp(L.prog(t, at, dur, 'none')))
    const A = {
      g: G,
      // the share of the frame's brightening done by t, 0 to 1, by the model above: a scene takes what it puts
      // under the bead's light out on this, so the frame never gives up more light than the body has added
      lift: (t) => {
        const x = G(t) * STEPS, i = Math.min(STEPS - 1, Math.floor(x))
        return clamp((lum[i] + (lum[i + 1] - lum[i]) * (x - i) - lum[0]) / Math.max(1e-9, lum[STEPS] - lum[0]))
      },
      on: (t) => t >= at,
      r: (t) => r0 * Math.pow(rEnd / r0, G(t)),
      xy: (t) => cam.map(wx, wy, t),
      sphere,
      field: { disc: sphere.body },                           // the kit labs' probes read the full-frame body here
      draw(t, T) {
        const on = t >= at
        const rb = A.r(t)
        const [bx, by] = A.xy(t)
        const st = sphere.draw(on ? { x: bx, y: by, r: rb, T, crisp, blur, blurAt } : null)
        // the vignette goes as the sphere covers the frame (set on every frame: a seek back finds it at rest)
        if (room.vignette) room.vignette.style.opacity = (1 - L.smooth(0.5, 1, st.cover)).toFixed(3)
        // the staves' and the bokeh's lift (the rig's, from the slide's speed, set by cam.apply before this) eases in
        // with the camera over the same first stretch
        const e = on ? L.smooth(0, eIn, t - at) : 1
        if (e < 1) for (const [el, lift] of [[room.bokeh, L.BOKEH_LIFT], [room.staves, L.STAVE_LIFT]]) {
          if (!el) continue
          const rest = 1 / lift, cur = parseFloat(el.style.opacity)
          if (cur > rest) el.style.opacity = (rest + (cur - rest) * e).toFixed(4)
        }
        if (e < 1 && room.holdBokeh) room.holdBokeh()
        return rb
      },
    }
    return A
  }
  L.approach.K = APP

  // The pass's sphere (LEAD-ANSWERS 104): see the header. One body both ways: S1's approach grows it from the
  // chart's bead to the field; S2 opens by shrinking the same body back onto the title's bead.
  L.approach.sphere = (parent, { color = null, hand = APP.HAND, q = APP.Q } = {}) => {
    const C = L.C, F = L.FIELD, f2 = L.f2
    const wrap = L.el('div', { class: 'layer approach', 'data-layout-allow-overflow': '' }, parent)
    Object.assign(wrap.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px', pointerEvents: 'none' })
    // the body's layer (defocused as it grows): the chart's own bead at its own size, and the shaded sphere over it
    const beadLayer = L.el('div', { class: 'layer approach-bead', 'data-layout-allow-overflow': '' }, wrap)
    Object.assign(beadLayer.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px', opacity: '0' })
    const bstage = L.stage(beadLayer)
    const bead = L.bead(bstage, { r: 22, color: color || C.chrome })
    bead.halo.setAttribute('opacity', '0')
    const id = L.uid('sphere')
    const defs = L.svg('defs', {}, bstage)
    // the sphere's shading, in screen px, set on every frame: no group scale, so nothing of it is a scaled stroke
    const grad = L.svg('radialGradient', { id, gradientUnits: 'userSpaceOnUse', cx: 0, cy: 0, r: 22, fx: 0, fy: 0 }, defs)
    const stops = APP.BALL.map(([o]) => L.svg('stop', { offset: o }, grad))
    const ballRgb = APP.BALL.map(([, c]) => L.hexRgb(c))
    const ballG = L.svg('g', { class: 'bead chrome-ball', display: 'none' }, bstage)
    const body = L.svg('circle', { r: 22, fill: `url(#${id})`, opacity: 0 }, ballG)
    // LEAD-ANSWERS 118: the one small specular in its own layer over the body, never defocused with it
    const sstage = L.stage(wrap)
    const sdefs = L.svg('defs', {}, sstage)
    const specG = L.svg('radialGradient', { id: id + '-spec', cx: 0.5, cy: 0.5, r: 0.5 }, sdefs)
    ;SPEC_STOPS.forEach(([o, a]) => L.svg('stop', { offset: o, 'stop-color': '#ffffff', 'stop-opacity': a }, specG))
    const spec = L.svg('ellipse', { class: 'approach-spec', fill: `url(#${id}-spec)`, display: 'none' }, sstage)
    // the field's grain (L.field's own: 3.5 %, its seed stepped twice a 60 fps frame), sharp over the defocused body
    const gstage = L.stage(wrap)
    const gdefs = L.svg('defs', {}, gstage)
    const clip = L.svg('clipPath', { id: id + '-clip' }, gdefs)
    const clipC = L.svg('circle', { cx: 960, cy: 540, r: 1 }, clip)
    const filt = L.svg('filter', { id: id + '-grain', filterUnits: 'userSpaceOnUse', x: 0, y: 0, width: 1920, height: 1080, 'color-interpolation-filters': 'sRGB' }, gdefs)
    const turb = L.svg('feTurbulence', { type: 'fractalNoise', baseFrequency: 0.85, numOctaves: 2, seed: 1, result: 'n' }, filt)
    L.svg('feColorMatrix', { in: 'n', type: 'matrix', values: '1 0 0 0 0  1 0 0 0 0  1 0 0 0 0  0 0 0 0 1' }, filt)
    const grain = L.svg('rect', { x: 0, y: 0, width: 1920, height: 1080, filter: `url(#${id}-grain)`, 'clip-path': `url(#${id}-clip)`, opacity: 0 }, gstage)
    const rgb = (c) => `rgb(${c.map((v) => Math.round(Math.max(0, Math.min(255, v)))).join(',')})`
    const Yof = (c) => 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
    const YD = Yof(F.ground)                                       // the falloff darkens toward the ground's value
    const SPEC_ANG = (-28 * Math.PI) / 180
    const off = { k: 0, cover: 0, blur: 0, m: 0, h: 0, e: 0 }
    return {
      wrap, body, bead, grain,
      draw(s) {
        if (!s || !(s.r > 0)) {
          beadLayer.style.opacity = '0'
          beadLayer.style.filter = 'none'
          L.bead4.place(bead, null)
          ballG.setAttribute('display', 'none')
          spec.setAttribute('display', 'none')
          body.setAttribute('opacity', '0')
          grain.setAttribute('opacity', '0')
          return off
        }
        const { x, y, r, T = 0, crisp = 300, blur = 60, blurAt = 900 } = s
        const cover = coverOf(x, y, r)
        const k = clamp((cover * (1 + q)) / (cover + q))        // the shading's way to the field: 0 the ball, 1 the field
        const m = L.smooth(hand[0], hand[1], r)                 // the chart's bead under, the sphere over it coming in
        beadLayer.style.opacity = '1'                           // the body itself is never dimmed
        const bl = blur * L.smooth(crisp, blurAt, r)
        beadLayer.style.filter = bl > 0.01 ? `blur(${f2(bl)}px)` : 'none'
        L.bead4.place(bead, m < 1 ? { x, y, scale: r / 22, a: 1 } : null)
        let h = 0, e = 0
        if (m > 0) {
          ballG.removeAttribute('display')
          ballG.setAttribute('opacity', m.toFixed(3))
          body.setAttribute('opacity', '1.000')
          const fx = x + APP.FOCUS[0] * r * (1 - k), fy = y + APP.FOCUS[1] * r * (1 - k)
          for (const [a, v] of [['cx', x], ['cy', y], ['r', r]]) { body.setAttribute(a, f2(v)); grad.setAttribute(a, f2(v)) }
          grad.setAttribute('fx', f2(fx))
          grad.setAttribute('fy', f2(fy))
          // LEAD-ANSWERS 118: the specular, whole and crisp to r SPEC[0], gone by SPEC[1]
          h = 1 - L.smooth(APP.SPEC[0], APP.SPEC[1], r)
          const sx = x - 0.34 * r, sy = y - 0.46 * r, srx = 0.15 * r, sry = 0.085 * r
          // each stop from the ball's own colour to the field's at that distance (by k; the highlight's stops lag it
          // to r 600, less to r 1000), breathing 2 % from film time
          const kb = 1 + F.breathe * (0.6 * Math.sin((2 * Math.PI * T) / 1.3) + 0.4 * Math.sin((2 * Math.PI * T) / 0.29))
          const toward = (i, kk) => {
            const mix = F.mixAt(APP.BALL[i][0] * APP.R_FIELD) * kb
            return ballRgb[i].map((b, j) => b + (F.ground[j] + (F.chrome[j] - F.ground[j]) * mix - b) * kk)
          }
          const was = APP.BALL.map((_, i) => toward(i, k))      // round 02's shading, whose mean luma the pass is timed on
          const lag = APP.LAG * (1 - L.smooth(APP.LAG_R[0], APP.LAG_R[1], r))
          const now = APP.BALL.map((_, i) => toward(i, k * (1 - lag * (1 - APP.FALL[i]))))
          // the falloff takes out what the specular and the highlight keep: e, solved on the frame's grid so that the
          // body and its specular put the same light on the frame as round 02's shading and its fading specular did
          // (its mean luma, the curve the pass is timed on, is kept: LEAD-ANSWERS 104)
          const st = shadeOf(x, y, r, fx, fy, { x: sx, y: sy, rx: srx, ry: sry, ang: SPEC_ANG })
          const ks = (1 - k) * (1 - k)                          // round 02's specular
          let gain = 0, B = 0, Qw = 255 * st.aS, Qn = 255 * st.aS, Q1 = 0
          APP.BALL.forEach((_, i) => {
            const yw = Yof(was[i]), yn = Yof(now[i]), w = APP.FALL[i]
            gain += st.a[i] * (yn - yw)
            B += st.a[i] * w * (yn - YD)
            Qw -= st.b[i] * yw
            Qn -= st.b[i] * yn
            Q1 += st.b[i] * w * (yn - YD)
          })
          const den = B - h * Q1
          const lead = APP.LEAD * L.smooth(APP.LEAD_R[0], APP.LEAD_R[1], r) * (1 - L.smooth(APP.LEAD_R[2], APP.LEAD_R[3], r)) * (COVER.length / 2)
          e = den > 1e-6 ? clamp((gain + h * Qn - ks * Qw - lead) / den) : 0
          APP.BALL.forEach((_, i) => {
            const d = e * APP.FALL[i]
            stops[i].setAttribute('stop-color', rgb(now[i].map((v, j) => v + (F.ground[j] - v) * d)))
          })
          for (const [a, v] of [['cx', sx], ['cy', sy], ['rx', srx], ['ry', sry]]) spec.setAttribute(a, f2(v))
          spec.setAttribute('transform', `rotate(-28 ${f2(sx)} ${f2(sy)})`)
          spec.setAttribute('opacity', (h * m).toFixed(3))
          if (h * m > 0.0005) spec.removeAttribute('display')
          else spec.setAttribute('display', 'none')
        } else {
          ballG.setAttribute('display', 'none')
          spec.setAttribute('display', 'none')
          body.setAttribute('opacity', '0')
        }
        turb.setAttribute('seed', String(1 + (Math.round(T * 120) % 997)))
        clipC.setAttribute('cx', f2(x)); clipC.setAttribute('cy', f2(y)); clipC.setAttribute('r', f2(r))
        grain.setAttribute('opacity', (F.grain * k * m * L.smooth(200, 600, r)).toFixed(4))
        return { k, cover, blur: bl, m, h, e }
      },
    }
  }
})()
