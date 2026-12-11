/* Find Your Pitch, Lesson 7 kit: the hosts. Lesson 6's hosts.js with two additions (Lesson 7):
     L.HOSTS.SLIDE_RIGHT, L.HOSTS.slideOutRight(at, who), L.HOSTS.slideRightX(t, at, who)   the cold open's exit,
                        both to the right: Tavi 360 px (0.45 s), Merc 800 px (0.60 s), power2.in
     the hops' arc (fix round 01, LEAD-ANSWERS 111): a move may carry `lift` px of arc over its first `air` s, as a
                        leap does; L.HOSTS.hops gives each hop L.HOSTS.hopLift(size), so his apex is about 120 px
                        with the renderer's own (HANDOFFS § Entrances and moves)
     the floor light under a lifted host (fix round 02, LEAD-ANSWERS 128): the pass frames a scene's lift shows are
                        rendered without the renderer's floor light (the chunk's `floorOff`, tools/merc-pass.mjs), and
                        L.mercGate draws it on the floor instead, from the renderer's own floorLight at the host's
                        whole height (the renderer's root y and the scene's lift): L.HOSTS.floorLight, on a canvas
                        under the pass that the lift does not move, with its reflection
     the hops' carry (fix round 02, LEAD-ANSWERS 129): a constant speed through the air that ends at touchdown, as
                        the renderer's own hop moves its root; no slide along the floor after it
   The places (corners, small, mercRight, end), the leaps and the end moves carry over as they are. Lesson 6's
   slideOut (both outward from the corners) is not this film's. This film's sizes in place: to Small on `o5`
   (107.72), back to Corners from `sing` + 0.02, to End from `end` + 0.05 (HANDOFFS § Entrances and moves).

   Find Your Pitch, Lesson 6 kit: the hosts. window.L, after motion.js. Lesson 5's hosts.js with the same
   names and signatures, for this film's three performances (merc/PASSES.md; HANDOFFS § Shared formulas,
   Hosts, Entrances and moves; STORYBOARD § The hosts' performances): the m01 pair in the cold open, then one
   continuous pass a host from its leap, cut into one chunk a scene, placed in screen space (room.top), so no
   camera move shifts or scales them. Nobody drops in. Placement is PASSES.md's: a box of side S with its
   top at 840 - 0.836 S, scaled about the feet (50% 83.6%), Tavi mirrored, the S12 chunk's root cancelled
   (window.MERC_ROOTS from assets/merc/roots.js, which scripts.txt loads before the kit).

     L.HOSTS            the places (HANDOFFS § Shared formulas): corners (110 and 1800 at 300), small (100 and
                        1820 at 240), mercRight (Merc 1290 at 300), end (1290 and 1610 at 400), each
                        { merc: { x, feetY, size }, tavi: { ... } }; FEET 0.836 (PASSES.md, measured: the
                        nearer sole's row, the same for both hosts); BODY { w: 0.53, h: 0.64 }; GLOW (S1's soft
                        key glow behind each host); Lesson 6 (Lesson 5's `cold` place is gone: S1 is at corners):
                        SLIDE { dx: 360, dur: 0.45, ease: 'power2.in' } (Lesson 6's slide-out, both outward),
                        SIZE { dur: 0.7, ease: 'power2.inOut' } (a size change in place: here 300 to 240 on `o5`,
                        240 to 300 from `sing` + 0.02, 300 to 400 from `end` + 0.05), and the move makers:
     L.HOSTS.slideOut(at, who)   [{ at, dur: 0.45, x: place.x -/+ 360, ease: 'power2.in' }] for 'merc' (left) or
                        'tavi' (right) from the corners
     L.HOSTS.resize(at, size)    [{ at, dur: 0.7, size, ease: 'power2.inOut' }]
     L.HOSTS.toPlace(at, place, who)   the same with the place's x as well ('small', 'corners', 'end'): S6's
                        shrink on `o5` (110 to 100 and 1800 to 1820), S10's growth back from `sing` + 0.02
     L.HOSTS.endMoves(at, who)   S14 from `end` + 0.05: Merc's growth to 400; Tavi's growth to 400 and her carry
                        190 px left to (1610, 840) in the air of her celebrate (from at + 0.15: 0.43 s in the air
                        and 0.1 s of landing, L.carry)
     L.HOSTS.hops(at1, at2, size = 300)   Merc's two hops in `break` (PASSES.md: each `hop` state's start in scene
                        time, crouch 0.12 s, 0.41 s in the air): [{ at: at1 + 0.12, dur: 0.41, x: 700, ease: 'none',
                        lift, air: 0.41 }, { at: at2 + 0.12, ..., x: 1290, ... }], from (110, 840) to (700, 840) to
                        (1290, 840), each carried at a constant speed through the air and landing at touchdown, where
                        the renderer's landing squash settles him in place (LEAD-ANSWERS 129), with its arc
                        (L.HOSTS.hopLift); give mercGate the S12 chunk's root (its default) so the renderer's own root
                        x is cancelled and he lands exactly there
     L.HOSTS.hopLift(size)       the arc's px over the renderer's own: HOP_APEX (120) less the renderer's root apex
                        (HOP_ROOT_Y, 0.2016 world units: 0.4353 x size px a unit, 26.3 px at 300), 93.7 px at 300
     L.mercBox(x, feetY, size)   a host's body box { x0, x1, y0, y1 } (0.53 of the size wide, 0.64 tall,
                        on its feet point): the keep-out is this box grown by 20 px
     L.merc(parent, { pass, x, feetY = 840, size, base = size, feet = 0.836, video, reflVideo, id,
                      mirror = by pass, refl = 0.16 }) -> { box, inner, reflBox, place(o) }
                        adopts the static tags (trap 4: `video` and `reflVideo` are their ids) into a
                        square box of side `base` whose feet point is (x, feetY): left x - base/2,
                        top feetY - feet base, scaled about the feet (transform-origin 50% 83.6%), so a
                        size change in place keeps the feet on the floor. The reflection is the same
                        frame flipped about the sole line, at 16 %, blurred 3 px and fading away from
                        the floor. `mirror` (by default: true for Tavi's orange passes, false for Merc's
                        blue ones, L.mercMirror(pass)) shows the pass with scaleX(-1) about the box's centre line
                        (Tavi, DECISIONS 130). A missing tag is reported in the console (trap 24).
                        place({ x, feetY, size, dy, lift, a }) moves it: the box's feet to (x, feetY + dy),
                        drawn at `size`, the reflection held on the floor while `lift` raises the body
     L.mercGate(layer, opts) -> draw(t) -> the body box on screen, or null while unseen
        sid | start     the scene id (its film start, for a pass's time) or a film start (a kit lab)
        pass, tag       the pass id ('m-blue') and its static tag's id; the reflection is tag + '-refl'
        x, feetY = 840, size = 300, feet = 0.836, mirror = by pass, refl = 0.16
        base            the box's own size: the largest size the scene shows the host at (a chunk is
                        rendered for that size, drawn at three quarters of it and shown up to it: PASSES.md § Placing),
                        by default the largest in `moves`
        moves           [{ at, dur, x, size, ease = 'power2.inOut', lift, air }] in scene time, in time order; x
                        and size tween from the values before (a size change in place: 0.7 s, power2.inOut; a
                        hop's carry: 'none' over its `air`, a constant speed that ends at touchdown, LEAD-ANSWERS
                        129; a leap's: L.carry); S1's slide out to the right: Tavi 360 px over 0.45 s,
                        Merc 800 px over 0.60 s, power2.in). `lift` (px) raises the body on an arc over the move's
                        first `air` s, lift x 4u(1 - u), as a leap's does; the reflection stays on the floor
     L.carry(air, settle = 0.1)  that carry as an ease for a move of air + settle seconds
        leap            { at, from: 'left' | 'right', dx = 300, lift = 70 }: the renderer's celebrate
                        leap in (crouch 0.15 s, 0.43 s in the air) from `at`, the celebrate's start in
                        scene time; the box holds `dx` px beyond the frame's edge through the crouch
                        and is carried straight in at a constant speed while the host is in the air (L.carry), with `lift` px of arc
                        on top of the renderer's own; the reflection stays on the floor
        root            by default window.MERC_ROOTS['<pass>-sNN'] (assets/merc/roots.js, from sid), or
                        window.MERC_ROOTS['<pass>'] for an unchunked pass (m01-blue, m01-orange), when it exists;
                        else { frames: [[x, y], ...], t0, fps = 30, floor }: the chunk's renderer root (its sidecar's
                        `root`, `t0` the film time of frames[0]); its x is cancelled (0.4353 x size px
                        a world unit, PASSES.md), so a carried hop lands exactly where the scene puts it.
                        The frame it reads is the pass frame the renderer shows, L.passFrame from the
                        tag's timing, so `t0` is used only for a tag with no timing (DECISIONS 214: t0 ran
                        about 1.4 frames behind the shown frame; DECISIONS 225: video time from the tag,
                        floor((data-media-start + t - data-start) x fps), read one frame late in the film,
                        where a scene starts on a fraction of a frame)
                        `floor` (fix round 02; tools/merc-roots.py from the sidecar): the chunk's frames drawn
                        without the floor light, { off: [[a, b], ...] (chunk frames), rows: { <frame>: [...] } (the
                        renderer's uniforms on that frame), light, view, footC, footR, drawn }. On those frames the
                        gate draws L.HOSTS.floorLight on the floor (a canvas under the pass, held on the floor while
                        the lift raises the box, and its reflection), at the height the renderer's root y and the
                        scene's lift make together, so the light stays on y 840, dims as he rises and comes back as
                        he lands. A lift on a frame drawn with its own floor light is reported once in the console
        glow            { rgb: '88,166,255', a = 1 } a soft key glow behind the host (S1)
        floor           ignored: the floor is the room's, full width (room.setFloor); no local patch
     L.passFrame(t, ds, ms, pf = 30) -> the pass frame the renderer shows at scene time t for a tag with
                        data-start ds and data-media-start ms. The producer cuts a pass into frames once,
                        at the render's fps F (ffmpeg -noaccurate_seek -ss ms, pts less 0.5 ms, fps=F with
                        round=up), and shows cut frame k = floor((t - ds) x F) of its own exact frame time;
                        a pass's own frames sit on whole milliseconds (webm). So the frame is the last i
                        whose time, round(1000 i / pf) ms, is at most 1000 ms + 0.5 + 1000 k / F:
                        floor(ms x pf) + floor((t - ds) x pf) when F is the pass's fps. F is the render's
                        (window.__HF_EXPORT_RENDER_SEEK_CONFIG.fps), else the pass's: a preview or a probe
                        reads what a render at the pass's fps shows. The page's t comes rounded to the
                        microsecond ((t - ds) x F up to 2e-5 frames off a whole frame at 60 fps), so k takes
                        a 1e-3 frame margin: a start in whole ms puts (t - ds) x F on a whole frame or at
                        least F / 1000 frames off one
     L.HOP              { crouch: 0.12, air: 0.41 } Merc's hop (PASSES.md: air from 0.12 s after the hop's
                        start, for 0.41 s) and L.LEAP { crouch: 0.15, air: 0.43 }
     L.HOSTS.floorLight(floor, row, extra, img) -> img   the renderer's floorLight (src/lib/merc/scene-shader-surface.ts
                        at the pin: the pool, its wash, the foot streaks and the landing rings, each dimmed by
                        1 / (1 + 2.5 h) at the root's height h, the pool filling in under him as he rises; then its
                        tone curve and sRGB, as the pass stores it) drawn into an ImageData on the pass's pixel
                        grid, its drawn square and L.HOSTS.FLOOR_PAD round it (L.HOSTS.floorSize(drawn): { ox, w, h }),
                        through the renderer's own camera (floor.view), from one frame's uniforms (`row`:
                        [frame, uRoot x, y, z, uColor.y, uColor.z, uShape.x, uShape.z, uShape.w, uRing x, y, z, w]),
                        `extra` world units added to the root's height (the scene's lift / (0.4353 x size)); straight
                        alpha with alpha the largest channel, as tools/merc-pass.mjs stores a pass. Matches the
                        renderer's light to 1 part in 1000 in linear light (lab, fix round 02)
*/
;(function () {
  const L = window.L
  const f2 = L.f2
  // the passes' feet line, measured (merc/PASSES.md: the median nearer sole, 0.836 over 144 frames of the 225 px
  // renders, 0.836 to 0.840, and 0.835 over the 300 px ones); 0.829, Lesson 6's first estimate, put the soles 2 to
  // 3 px under y 840
  const FEET = 0.836
  // Tavi's passes (orange) are mirrored in the scenes, Merc's (blue) never: his hops go right (PASSES.md)
  const mirrorOf = (pass) => /orange/.test(String(pass))
  // the chunk's renderer root from assets/merc/roots.js (window.MERC_ROOTS, keyed <pass>-sNN; an unchunked pass,
  // m01-blue and m01-orange, by its own id), when it exists
  const rootOf = (pass, sid) => (sid && window.MERC_ROOTS ? window.MERC_ROOTS[`${pass}-${String(sid).slice(0, 3)}`] || window.MERC_ROOTS[pass] || null : null)
  L.mercMirror = mirrorOf
  L.HOSTS = {
    FEET,
    BODY: { w: 0.53, h: 0.64 },
    corners: { merc: { x: 110, feetY: 840, size: 300 }, tavi: { x: 1800, feetY: 840, size: 300 } },
    small: { merc: { x: 100, feetY: 840, size: 240 }, tavi: { x: 1820, feetY: 840, size: 240 } },
    mercRight: { merc: { x: 1290, feetY: 840, size: 300 }, tavi: { x: 1800, feetY: 840, size: 300 } },
    end: { merc: { x: 1290, feetY: 840, size: 400 }, tavi: { x: 1610, feetY: 840, size: 400 } },
    GLOW: { merc: '88,166,255', tavi: '255,116,72' },
  }
  L.HOSTS.SLIDE = { dx: 360, dur: 0.45, ease: 'power2.in' }
  L.HOSTS.SIZE = { dur: 0.7, ease: 'power2.inOut' }
  L.HOSTS.slideOut = (at, who) => {
    const x = L.HOSTS.corners[who].x
    return [{ at, dur: L.HOSTS.SLIDE.dur, x: x + (who === 'merc' ? -1 : 1) * L.HOSTS.SLIDE.dx, ease: L.HOSTS.SLIDE.ease }]
  }
  // Lesson 7 (HANDOFFS § Shared formulas, Entrances and moves; STORYBOARD 1k): the cold open's exit, both hosts to
  // the right from Lesson 6's last places (L.HOSTS.mercRight), from `o2`'s end + 0.10: Tavi 360 px in 0.45 s, Merc
  // 800 px in 0.60 s behind her, both power2.in. On those two curves he is never closer than 510 px to her (their
  // feet points start 510 px apart, and her cubic leaves faster than his: 510 + 247 tau^3 px for tau to 0.45 s)
  L.HOSTS.SLIDE_RIGHT = { merc: { dx: 800, dur: 0.6 }, tavi: { dx: 360, dur: 0.45 }, ease: 'power2.in' }
  L.HOSTS.slideOutRight = (at, who) => {
    const S = L.HOSTS.SLIDE_RIGHT
    return [{ at, dur: S[who].dur, x: L.HOSTS.mercRight[who].x + S[who].dx, ease: S.ease }]
  }
  // the same move as a function of time, for anything that must know where a host is without its pass (a probe, a
  // keep-out before the passes are rendered): the feet's x at scene time t
  L.HOSTS.slideRightX = (t, at, who) => {
    const S = L.HOSTS.SLIDE_RIGHT
    return L.HOSTS.mercRight[who].x + S[who].dx * L.prog(t, at, S[who].dur, S.ease)
  }
  L.HOSTS.resize = (at, size) => [{ at, dur: L.HOSTS.SIZE.dur, size, ease: L.HOSTS.SIZE.ease }]
  // a change of place in place: size and x on one 0.7 s curve about the feet (Corners to Small on `o5` is 300 to
  // 240 and 10 or 20 px outward; Small to Corners from `sing` + 0.02; Merc right to End is size only)
  L.HOSTS.toPlace = (at, place, who) => {
    const p = L.HOSTS[place][who]
    return [{ at, dur: L.HOSTS.SIZE.dur, size: p.size, x: p.x, ease: L.HOSTS.SIZE.ease }]
  }
  // the end card (S14): Merc grows to 400 in place; Tavi is carried 190 px left to (1610, 840) while she is in the
  // air of her `celebrate` (crouch 0.15 s, 0.43 s up, power1.in, Lesson 5's s15-end), growing to 400 with Merc;
  // `at` is the celebrate's start, `end` + 0.05
  // Lesson 6 (LEAD-ANSWERS 74): a carry through the air at a constant horizontal speed, from lift-off to touchdown,
  // then slowing to rest over the landing's first `settle` s (linear deceleration), so it neither accelerates into
  // the floor nor stops dead on it. An ease for a move of dur air + settle: v = 1 / (air + settle / 2) of the
  // distance a second, its last settle / 2 x v of the distance covered after touchdown
  L.CARRY_SETTLE = 0.1
  L.carry = (air, settle = L.CARRY_SETTLE) => {
    const dur = air + settle, v = 1 / (air + settle / 2)
    return (u) => {
      const t = L.clamp(u) * dur
      if (t <= air) return v * t
      const tau = Math.min(t - air, settle)
      return Math.min(1, v * air + v * (tau - (tau * tau) / (2 * settle)))
    }
  }
  L.HOSTS.endMoves = (at, who) => who === 'merc'
    ? L.HOSTS.resize(at, L.HOSTS.end.merc.size)
    : [...L.HOSTS.resize(at, L.HOSTS.end.tavi.size), { at: at + L.LEAP.crouch, dur: L.LEAP.air + L.CARRY_SETTLE, x: L.HOSTS.end.tavi.x, ease: L.carry(L.LEAP.air) }]
  L.HOP = { crouch: 0.12, air: 0.41 }
  // the hops' arc (LEAD-ANSWERS 111): the renderer's own hop lifts the root 0.2016 world units at the top (its
  // v0^2 / 2g with v0 = 9.6 x 0.41 / 2; merc/PASSES.md), 26.3 px at 300, so the scene adds the rest of HANDOFFS'
  // apex of about 120 px on the same parabola (both peak half-way through the 0.41 s in the air)
  L.HOSTS.HOP_APEX = 120
  L.HOSTS.HOP_ROOT_Y = 0.2016
  L.HOSTS.hopLift = (size = 300) => L.HOSTS.HOP_APEX - L.HOSTS.HOP_ROOT_Y * 0.4353 * size
  // the carry (LEAD-ANSWERS 129, amending 111): a constant speed from lift-off to touchdown, as the renderer's own hop
  // moves its root (sim-choreo.ts hopFlight: x = lerp(xa, xb, ta / air), then held), so the landing settles in place
  // with no slide along the floor
  L.HOSTS.hops = (at1, at2, size = 300) => [
    { at: at1 + L.HOP.crouch, dur: L.HOP.air, x: 700, ease: 'none', lift: L.HOSTS.hopLift(size), air: L.HOP.air },
    { at: at2 + L.HOP.crouch, dur: L.HOP.air, x: 1290, ease: 'none', lift: L.HOSTS.hopLift(size), air: L.HOP.air },
  ]
  L.LEAP = { crouch: 0.15, air: 0.43 }
  L.ROOT_PX = 0.4353          // screen px a renderer world unit, per px of shown size (PASSES.md)

  // The floor light under a lifted host (fix round 02, LEAD-ANSWERS 128; see the header). The renderer's camera
  // (src/lib/merc/gl.ts cameraFor) gives each pixel its point on the floor, once a view and size. The canvas is wider
  // than the pass's drawn square W (FLOOR_PAD: W / 2 more each side, W / 4 more below), on the same pixel grid: high
  // up, the pool spreads past the square the renderer drew (its width grows as 1 / sqrt(k)), and the square's edge
  // would cut it
  L.HOSTS.FLOOR_PAD = { x: 0.5, below: 0.25 }
  const floorRays = new Map()
  const raysFor = (view, W) => {
    const key = W + ':' + JSON.stringify(view)
    if (floorRays.has(key)) return floorRays.get(key)
    const { yaw, pitch, dist, target: tg, fov } = view
    const cp = Math.cos(pitch)
    const pos = [tg[0] + dist * cp * Math.sin(yaw), tg[1] + dist * Math.sin(pitch), tg[2] + dist * cp * Math.cos(yaw)]
    const nrm = (v) => { const l = Math.hypot(v[0], v[1], v[2]); return [v[0] / l, v[1] / l, v[2] / l] }
    const fw = nrm([tg[0] - pos[0], tg[1] - pos[1], tg[2] - pos[2]])
    const rt = nrm([-fw[2], 0, fw[0]])                                      // cross(fw, up 0 1 0)
    const up = [rt[1] * fw[2] - rt[2] * fw[1], rt[2] * fw[0] - rt[0] * fw[2], rt[0] * fw[1] - rt[1] * fw[0]]
    const focal = 1 / Math.tan((fov * Math.PI) / 360)
    const ox = Math.round(L.HOSTS.FLOOR_PAD.x * W), cw = W + 2 * ox, ch = W + Math.round(L.HOSTS.FLOOR_PAD.below * W)
    const px = new Float32Array(cw * ch).fill(NaN), pz = new Float32Array(cw * ch).fill(NaN)
    for (let y = 0; y < ch; y++) {
      // the scene shader's fragment: gl_FragCoord from the square's bottom row, uv over half its height
      const uy = (W - 1 - y + 0.5 - 0.5 * W) / (0.5 * W)
      for (let x = 0; x < cw; x++) {
        const ux = (x - ox + 0.5 - 0.5 * W) / (0.5 * W)
        const d = nrm([rt[0] * ux + up[0] * uy + fw[0] * focal, rt[1] * ux + up[1] * uy + fw[1] * focal, rt[2] * ux + up[2] * uy + fw[2] * focal])
        if (d[1] >= -1e-4) continue
        const t = -pos[1] / d[1]
        px[y * cw + x] = pos[0] + d[0] * t
        pz[y * cw + x] = pos[2] + d[2] * t
      }
    }
    const g = { px, pz, ox, cw, ch }
    floorRays.set(key, g)
    return g
  }
  const sm = (a, b, x) => { const u = L.clamp((x - a) / (b - a)); return u * u * (3 - 2 * u) }
  const toSrgb = (l) => (l <= 0 ? 0 : l < 0.0031308 ? l * 12.92 : 1.055 * Math.pow(l, 1 / 2.4) - 0.055)
  L.HOSTS.floorSize = (W) => { const g = { ox: Math.round(L.HOSTS.FLOOR_PAD.x * W) }; return { ox: g.ox, w: W + 2 * g.ox, h: W + Math.round(L.HOSTS.FLOOR_PAD.below * W) } }
  L.HOSTS.floorLight = (floor, row, extra, img) => {
    const D = img.data
    const { px, pz, cw, ch } = raysFor(floor.view, floor.drawn)
    if (img.width !== cw || img.height !== ch) throw new Error(`L.HOSTS.floorLight: an image of ${cw} x ${ch} (L.HOSTS.floorSize)`)
    const [, rx, ry, rz, emis, glow, sq, cz, sw, r1, i1, r2, i2] = row
    const lift = Math.max(ry, 0) + Math.max(0, extra)
    const k = 1 / (1 + lift * 2.5), fill = sm(0, 0.12, lift), gain = emis * (1 + glow * 0.7)
    const Lp = floor.light.pool, Lw = floor.light.wash, Lf = floor.light.footStreak, Lr = floor.light.ring
    const fc = floor.footC, fr = floor.footR
    const fx0 = fc[0] / Math.sqrt(sq), fy0 = fc[2] + 0.55 * fr[2]
    const c = [0, 0, 0]
    for (let i = 0; i < cw * ch; i++) {
      const o = i * 4
      const X = px[i]
      const relx = X - rx, relz = pz[i] - rz, q = relx * relx + relz * relz
      if (!(q < 2.6)) { D[o] = D[o + 1] = D[o + 2] = D[o + 3] = 0; continue }   // NaN (no floor) or past the wash's last level
      const r = Math.sqrt(q)
      const under = sm(0.16, 0.46, r) * (1 - fill) + fill
      const a = 0.5 * k * Math.exp(-q * 9 * k) * under, b = 0.06 * k * Math.exp(-q * 3.4)
      const flx = Math.abs(cz * relx - sw * relz), fly = sw * relx + cz * relz
      const fsx = (flx - fx0) / 0.1, fsy = (fly - fy0) / 0.03
      const s = 0.2 * k * Math.exp(-(fsx * fsx + fsy * fsy)) * emis
      let g1 = 0, g2 = 0
      if (i1 > 0.001) { const g = (r - r1) / 0.022; g1 = 1.1 * i1 * Math.exp(-g * g) }
      if (i2 > 0.001) { const g = (r - r2) / 0.022; g2 = 1.1 * i2 * Math.exp(-g * g) }
      for (let j = 0; j < 3; j++) c[j] = (Lp[j] * a + Lw[j] * b) * gain + Lf[j] * s + Lr[j] * (g1 + g2)
      // the renderer's tone curve on the brightest channel (identity to 0.8), then sRGB, stored in 8 bits
      const m = Math.max(c[0], c[1], c[2])
      if (m > 0.8) {
        const tm = 0.8 + 0.2 * (1 - Math.exp(-(m - 0.8) / 0.2)), w = sm(1.2, 3, m) * 0.8
        for (let j = 0; j < 3; j++) c[j] = c[j] * (tm / m) * (1 - w) + tm * w
      }
      const R = Math.round(Math.min(1, toSrgb(c[0])) * 255), G = Math.round(Math.min(1, toSrgb(c[1])) * 255), B = Math.round(Math.min(1, toSrgb(c[2])) * 255)
      // straight alpha, alpha the largest channel (tools/merc-pass.mjs), so normal compositing adds the light
      const A = Math.max(R, G, B)
      if (A < 2) { D[o] = D[o + 1] = D[o + 2] = D[o + 3] = 0; continue }
      D[o] = Math.round((R * 255) / A); D[o + 1] = Math.round((G * 255) / A); D[o + 2] = Math.round((B * 255) / A); D[o + 3] = A
    }
    return img
  }

  // The pass frame the renderer shows (see the header): F the render's fps, else the pass's own
  L.passFrame = (t, ds, ms, pf = 30) => {
    const cfg = window.__HF_EXPORT_RENDER_SEEK_CONFIG
    const F = cfg && Number(cfg.fps) > 0 ? Number(cfg.fps) : pf
    const k = Math.floor((t - ds) * F + 1e-3)
    const lim = 1000 * ms + 0.5 + (1000 * k) / F + 1e-6
    let i = Math.floor((lim / 1000) * pf) + 1
    while (i > 0 && Math.round((i * 1000) / pf) > lim) i--
    return i
  }

  L.mercBox = (x, feetY, size) => ({ x0: x - 0.265 * size, x1: x + 0.265 * size, y0: feetY - 0.64 * size, y1: feetY })

  L.merc = (parent, { pass = '', x = 0, feetY = 840, size = 300, base = null, feet = FEET, video = null, reflVideo = null, id = null, mirror = mirrorOf(pass), refl = 0.16 } = {}) => {
    const B = base || size
    const box = L.el('div', { class: 'merc', id: id || undefined, 'data-layout-allow-overflow': '', 'data-merc-box': pass }, parent)
    Object.assign(box.style, { position: 'absolute', left: f2(x - B / 2) + 'px', top: f2(feetY - feet * B) + 'px', width: B + 'px', height: B + 'px', transformOrigin: `50% ${(feet * 100).toFixed(2)}%`, overflow: 'visible' })
    const inner = L.el('div', { 'data-layout-allow-overflow': '' }, box)
    Object.assign(inner.style, { position: 'absolute', left: '0', top: '0', width: B + 'px', height: B + 'px', overflow: 'visible', transform: mirror ? 'scaleX(-1)' : 'none' })
    const fit = (v) => {
      v.muted = true
      Object.assign(v.style, { position: 'absolute', left: '0', top: '0', width: '100%', height: '100%', display: 'block' })
    }
    // the reflection first, under the body
    const reflBox = L.el('div', { class: 'refl-box', 'data-layout-allow-overflow': '' }, inner)
    Object.assign(reflBox.style, {
      position: 'absolute', left: '0', top: f2((2 * feet - 1) * B) + 'px', width: B + 'px', height: B + 'px', overflow: 'hidden',
      transform: 'scaleY(-1)', opacity: String(refl), filter: 'blur(3px)',
      webkitMaskImage: 'linear-gradient(0deg, #000 30%, transparent 62%)', maskImage: 'linear-gradient(0deg, #000 30%, transparent 62%)',
    })
    const body = L.el('div', { class: 'merc-body', 'data-layout-allow-overflow': '' }, inner)
    Object.assign(body.style, { position: 'absolute', left: '0', top: '0', width: B + 'px', height: B + 'px' })
    const v = video ? document.getElementById(video) : null
    const rv = reflVideo ? document.getElementById(reflVideo) : null
    if (video && !v) console.error(`[L.merc] no Merc tag #${video} (pass ${pass})`)
    if (reflVideo && !rv) console.error(`[L.merc] no reflection tag #${reflVideo} (pass ${pass})`)
    if (v) { fit(v); body.appendChild(v) }
    if (rv) { fit(rv); reflBox.appendChild(rv) }
    const M = {
      box, inner, body, reflBox, base: B, feet, x0: x, feetY0: feetY, floorEls: null,
      place({ x: X = x, feetY: FY = feetY, size: S = B, dy = 0, lift = 0, a = 1 } = {}) {
        const k = S / B
        box.style.transform = `translate(${f2(X - x)}px, ${f2(FY - feetY + dy - lift)}px) scale(${k.toFixed(5)})`
        box.style.opacity = L.clamp(a).toFixed(3)
        // the reflection stays a mirror image about the floor: lowered twice the lift, in box pixels
        reflBox.style.transform = lift ? `translate(0px, ${f2((2 * lift) / k)}px) scaleY(-1)` : 'scaleY(-1)'
        // the floor light's canvases (fix round 02) stay on the floor: lowered by the lift in box pixels (inside the
        // flipped reflection the same translate holds its copy still)
        if (M.floorEls) for (const el of M.floorEls) el.style.transform = lift ? `translate(0px, ${f2(lift / k)}px)` : 'none'
      },
      // the floor light (fix round 02): a canvas on the pass's pixel grid under the body (its drawn square W and
      // L.HOSTS.FLOOR_PAD round it), and its copy in the reflection, both hidden until a frame draws them
      floorCanvas(W) {
        if (M.floorEls) return M.floorEls
        const fs = L.HOSTS.floorSize(W), u = B / W
        const mk = (parent, before) => {
          const c = document.createElement('canvas')
          c.width = fs.w; c.height = fs.h
          c.setAttribute('data-layout-allow-overflow', '')
          Object.assign(c.style, { position: 'absolute', left: f2(-fs.ox * u) + 'px', top: '0', width: f2(fs.w * u) + 'px', height: f2(fs.h * u) + 'px', visibility: 'hidden' })
          parent.insertBefore(c, before)
          return c
        }
        M.floorEls = [mk(inner, body), mk(reflBox, reflBox.firstChild)]
        return M.floorEls
      },
    }
    return M
  }

  L.mercGate = (layer, { sid = null, start = null, pass = '', tag = '', x = 0, feetY = 840, size = 300, base = null, feet = FEET, mirror = mirrorOf(pass), refl = 0.16, moves = [], leap = null, root = rootOf(pass, sid), glow = null, floor = false } = {}) => {
    const S0 = start != null ? start : L.scene(sid).start
    if (floor) console.warn(`[L.mercGate ${sid || start}] floor patches are gone: the floor is the room's (room.setFloor)`)
    const wrap = L.el('div', { class: 'clip host', 'data-layout-allow-overflow': '', style: 'pointer-events:none' }, layer)
    Object.assign(wrap.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px' })
    const vid = document.getElementById(tag)
    if (!vid) { console.error(`[L.mercGate ${sid || start}] no Merc tag #${tag}`); return () => null }
    const B = base || Math.max(size, ...moves.filter((m) => m.size != null).map((m) => m.size))
    let glowEl = null
    if (glow) {
      glowEl = L.el('div', { 'data-layout-allow-overflow': '' }, wrap)
      const R = 0.731 * B
      Object.assign(glowEl.style, { position: 'absolute', left: f2(x - R) + 'px', top: f2(feetY - 0.269 * B - R) + 'px', width: f2(2 * R) + 'px', height: f2(2 * R) + 'px', borderRadius: '50%', background: `radial-gradient(closest-side, rgba(${glow.rgb},0.22), rgba(${glow.rgb},0.07) 55%, rgba(${glow.rgb},0) 100%)`, transformOrigin: `50% ${f2(((0.269 * B + R) / (2 * R)) * 100)}%`, opacity: '0' })
    }
    const m = L.merc(wrap, { pass, x, feetY, size, base: B, feet, mirror, refl, id: tag + '-box', video: tag, reflVideo: tag + '-refl' })
    m.box.style.opacity = '0'
    const ds = parseFloat(vid.getAttribute('data-start')), dd = parseFloat(vid.getAttribute('data-duration'))
    const timed = ds >= 0 && dd > 0
    const ms = parseFloat(vid.getAttribute('data-media-start') || '0'), rootFromTag = timed && Number.isFinite(ms)
    if (!timed) console.warn(`[L.mercGate ${sid || start}] #${tag} has no timing yet (run tools/merc-tags.py)`)
    const sizeMoves = moves.filter((mv) => mv.size != null).map((mv) => ({ at: mv.at, dur: mv.dur, to: mv.size, ease: mv.ease || 'power2.inOut' }))
    const xMoves = moves.filter((mv) => mv.x != null).map((mv) => ({ at: mv.at, dur: mv.dur, to: mv.x, ease: mv.ease || 'power2.inOut' }))
    const arcMoves = moves.filter((mv) => mv.lift && mv.air > 0)
    // the floor light on the frames the pass draws without it (fix round 02; see the header)
    const fl = root && root.floor && root.floor.off && root.floor.off.length ? root.floor : null
    let flImg = null, flCtx = null, flRefl = null, flShown = false, warned = false
    if (fl) {
      const [c0, c1] = m.floorCanvas(fl.drawn)
      flCtx = c0.getContext('2d', { willReadFrequently: true }); flRefl = c1.getContext('2d')
      const fs = L.HOSTS.floorSize(fl.drawn)
      flImg = flCtx.createImageData(fs.w, fs.h)
    }
    const isOff = (i) => !!fl && fl.off.some(([a, b]) => i >= a && i <= b)
    return (t) => {
      const inSpan = timed && t >= ds - 1e-6 && t <= ds + dd + 1e-6
      const S = L.track(t, size, sizeMoves)
      let X = L.track(t, x, xMoves)
      let lift = 0
      if (leap) {
        // carried in at a constant speed through the air, slowing over the landing's first 0.1 s (L.carry)
        const tau = t - leap.at - L.LEAP.crouch
        const u = L.clamp(tau / L.LEAP.air), c = L.carry(L.LEAP.air)(tau / (L.LEAP.air + L.CARRY_SETTLE))
        const dx = (leap.dx ?? 300) * (leap.from === 'left' ? -1 : 1)
        X += dx * (1 - c)
        lift = (leap.lift ?? 70) * 4 * u * (1 - u)
      }
      for (const mv of arcMoves) {
        // a move's arc (a hop): lift x 4u(1 - u) over its first `air` s
        const u = (t - mv.at) / mv.air
        if (u > 0 && u < 1) lift += mv.lift * 4 * u * (1 - u)
      }
      let i = -1
      if (root && root.frames && root.frames.length) {
        // the pass frame the renderer shows (L.passFrame); the table's t0 only for an untimed tag
        i = rootFromTag ? L.passFrame(t, ds, ms, root.fps || 30) : Math.floor((S0 + t - root.t0) * (root.fps || 30) + 1e-6)
        const fr = root.frames[Math.max(0, Math.min(root.frames.length - 1, i))]
        if (i >= 0 && fr) X -= (mirror ? -1 : 1) * fr[0] * L.ROOT_PX * S
      }
      const a = inSpan ? 1 : 0
      m.place({ x: X, feetY, size: S, lift, a })
      // the floor light: drawn on the floor on the frames the pass has none, at the whole height in world units
      const dark = a > 0 && isOff(i)
      if (dark) {
        L.HOSTS.floorLight(fl, fl.rows[i], lift / (L.ROOT_PX * S), flImg)
        flCtx.putImageData(flImg, 0, 0)
        flRefl.clearRect(0, 0, flImg.width, flImg.height)
        flRefl.drawImage(flCtx.canvas, 0, 0)
      }
      if (dark !== flShown && m.floorEls) {
        for (const el of m.floorEls) el.style.visibility = dark ? 'visible' : 'hidden'
        flShown = dark
      }
      if (a > 0 && lift > 0.5 && !dark && !warned) {
        warned = true
        console.warn(`[L.mercGate ${sid || start}] lifted ${lift.toFixed(1)} px at ${t.toFixed(3)} on a pass frame drawn with its own floor light (${fl ? 'outside the chunk\'s floorOff: key the leap or hops to the pass\'s own times' : 'no floor table: re-render the chunk with floorOff'}; LEAD-ANSWERS 128)`)
      }
      if (glowEl) {
        glowEl.style.opacity = (a * (glow.a ?? 1)).toFixed(3)
        glowEl.style.transform = `translate(${f2(X - x)}px, 0px) scale(${(S / B).toFixed(5)})`
      }
      return a > 0 ? L.mercBox(X, feetY - lift, S) : null
    }
  }
})()
