/* Find Your Pitch, Lesson 6 kit: the hosts. window.L, after motion.js. Lesson 5's hosts.js with the same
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
                        SLIDE { dx: 360, dur: 0.45, ease: 'power2.in' } (the hook's slide-out, both outward),
                        SIZE { dur: 0.7, ease: 'power2.inOut' } (a size change in place: 300 to 240 on `o6`, 240
                        to 300 as the octave draws, 300 to 400 on `end`), and three move makers:
     L.HOSTS.slideOut(at, who)   [{ at, dur: 0.45, x: place.x -/+ 360, ease: 'power2.in' }] for 'merc' (left) or
                        'tavi' (right) from the corners
     L.HOSTS.resize(at, size)    [{ at, dur: 0.7, size, ease: 'power2.inOut' }]
     L.HOSTS.toPlace(at, place, who)   the same with the place's x as well ('small', 'corners', 'end'): S6's
                        shrink on `o6` (110 to 100 and 1800 to 1820), S9's growth back as the octave draws
     L.HOSTS.endMoves(at, who)   S14 from `end` + 0.05: Merc's growth to 400; Tavi's growth to 400 and her carry
                        190 px left to (1610, 840) in the air of her celebrate (from at + 0.15: 0.43 s in the air
                        and 0.1 s of landing, L.carry)
     L.HOSTS.hops(at1, at2)      Merc's two hops in `break` (PASSES.md: each `hop` state's start in scene time,
                        crouch 0.12 s, 0.41 s in the air): [{ at: at1 + 0.12, dur: 0.51, x: 700, ease: L.carry(0.41) },
                        { at: at2 + 0.12, dur: 0.51, x: 1290, ease: L.carry(0.41) }], from (110, 840) to (700, 840)
                        to (1290, 840); give mercGate the S12 chunk's root (its default) so the renderer's own
                        root x is cancelled and he lands exactly there
     L.mercBox(x, feetY, size)   a host's body box { x0, x1, y0, y1 } (0.53 of the size wide, 0.64 tall,
                        on its feet point): the keep-out is this box grown by 20 px
     L.merc(parent, { pass, x, feetY = 840, size, base = size, feet = 0.836, video, reflVideo, id,
                      mirror = by pass, refl = 0.16 }) -> { box, inner, reflBox, place(o) }
                        adopts the static tags (trap 4: `video` and `reflVideo` are their ids) into a
                        square box of side `base` whose feet point is (x, feetY): left x - base/2,
                        top feetY - feet base, scaled about the feet (transform-origin 50% 82.9%), so a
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
                        rendered at that size: never scaled up), by default the largest in `moves`
        moves           [{ at, dur, x, size, ease = 'power2.inOut' }] in scene time, in time order; x and
                        size tween from the values before (a size change in place: 0.6 to 0.8 s,
                        power2.inOut; a hop's carry: L.carry(air), a constant speed through the air and 0.1 s
                        of slowing on landing (Lesson 6, LEAD-ANSWERS 74); S1h's slide out: x +-360 over 0.45 s,
                        power2.in)
     L.carry(air, settle = 0.1)  that carry as an ease for a move of air + settle seconds
        leap            { at, from: 'left' | 'right', dx = 300, lift = 70 }: the renderer's celebrate
                        leap in (crouch 0.15 s, 0.43 s in the air) from `at`, the celebrate's start in
                        scene time; the box holds `dx` px beyond the frame's edge through the crouch
                        and is carried straight in at a constant speed while the host is in the air (L.carry), with `lift` px of arc
                        on top of the renderer's own; the reflection stays on the floor
        root            by default window.MERC_ROOTS['<pass>-sNN'] (assets/merc/roots.js, from sid), or
                        window.MERC_ROOTS['<pass>'] for an unchunked pass (m01-blue, m01-orange), when it exists;
                        else { frames: [[x, y], ...], t0, fps = 30 }: the chunk's renderer root (its sidecar's
                        `root`, `t0` the film time of frames[0]); its x is cancelled (0.4353 x size px
                        a world unit, PASSES.md), so a carried hop lands exactly where the scene puts it.
                        The frame it reads is the pass frame the renderer shows, L.passFrame from the
                        tag's timing, so `t0` is used only for a tag with no timing (DECISIONS 214: t0 ran
                        about 1.4 frames behind the shown frame; DECISIONS 225: video time from the tag,
                        floor((data-media-start + t - data-start) x fps), read one frame late in the film,
                        where a scene starts on a fraction of a frame)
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
*/
;(function () {
  const L = window.L
  const f2 = L.f2
  // the passes' feet line, measured (merc/PASSES.md: the median nearer sole over 150 frames, 0.831 to 0.837);
  // 0.829, the first estimate, put the soles 2 to 3 px under y 840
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
  L.HOSTS.resize = (at, size) => [{ at, dur: L.HOSTS.SIZE.dur, size, ease: L.HOSTS.SIZE.ease }]
  // a change of place in place: size and x on one 0.7 s curve about the feet (Corners to Small on `o6` is 300 to
  // 240 and 10 or 20 px outward; Small to Corners as the octave draws; Merc right to End is size only)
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
  L.HOSTS.hops = (at1, at2) => [
    { at: at1 + L.HOP.crouch, dur: L.HOP.air + L.CARRY_SETTLE, x: 700, ease: L.carry(L.HOP.air) },
    { at: at2 + L.HOP.crouch, dur: L.HOP.air + L.CARRY_SETTLE, x: 1290, ease: L.carry(L.HOP.air) },
  ]
  L.LEAP = { crouch: 0.15, air: 0.43 }
  L.ROOT_PX = 0.4353          // screen px a renderer world unit, per px of shown size (PASSES.md)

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
      box, inner, body, reflBox, base: B, feet, x0: x, feetY0: feetY,
      place({ x: X = x, feetY: FY = feetY, size: S = B, dy = 0, lift = 0, a = 1 } = {}) {
        const k = S / B
        box.style.transform = `translate(${f2(X - x)}px, ${f2(FY - feetY + dy - lift)}px) scale(${k.toFixed(5)})`
        box.style.opacity = L.clamp(a).toFixed(3)
        // the reflection stays a mirror image about the floor: lowered twice the lift, in box pixels
        reflBox.style.transform = lift ? `translate(0px, ${f2((2 * lift) / k)}px) scaleY(-1)` : 'scaleY(-1)'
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
      if (root && root.frames && root.frames.length) {
        // the pass frame the renderer shows (L.passFrame); the table's t0 only for an untimed tag
        const i = rootFromTag ? L.passFrame(t, ds, ms, root.fps || 30) : Math.floor((S0 + t - root.t0) * (root.fps || 30) + 1e-6)
        const fr = root.frames[Math.max(0, Math.min(root.frames.length - 1, i))]
        if (i >= 0 && fr) X -= (mirror ? -1 : 1) * fr[0] * L.ROOT_PX * S
      }
      const a = inSpan ? 1 : 0
      m.place({ x: X, feetY, size: S, lift, a })
      if (glowEl) {
        glowEl.style.opacity = (a * (glow.a ?? 1)).toFixed(3)
        glowEl.style.transform = `translate(${f2(X - x)}px, 0px) scale(${(S / B).toFixed(5)})`
      }
      return a > 0 ? L.mercBox(X, feetY - lift, S) : null
    }
  }
})()
