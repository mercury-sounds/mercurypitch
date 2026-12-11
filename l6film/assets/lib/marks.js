/* Find Your Pitch, Lesson 6 kit: type and marks. window.L, after motion.js. Lesson 5's marks.js with the
   same names and signatures; what Lesson 6 changed is marked "Lesson 6". Every maker builds its elements
   once and draws per frame; nothing shows until it is drawn (opacity 0 at build).

   Lesson 6's type model (HANDOFFS header, § Shared formulas, Capsules; tools/board_lib.py):
     L.METRICS[family + weight]   the families' own heights per em, read from the film's font files with the
                       board's own PIL (board_lib.metrics): { cap, x, asc, desc }; outfit600 0.705 0.485
                       0.725 0.215, outfit500, outfit700, inter400, mono500, serif400
     L.capBase(cy, size, family = 'outfit', weight = 600)   a capsule's baseline: the family's ascender and
                       descender centred on its middle line cy (board_lib.cap_base), the same for every word,
                       so capsules in a row share a baseline whatever their letters
     L.mid(base, size, family, weight)   a line's middle: half a capital over its baseline (ring timers)
     L.measure(str, { size, family, weight }) -> { adv, left, right, top, bot }   a string's advance and ink in
                       px (canvas measureText, the page's own fonts: call it inside L.afterFonts; an Outfit string
                       with a figure takes its advance from a hidden SVG text in tabular figures); its end is
                       max(adv, right), as the board's end_of()
     L.spellInto(textEl, str, size)   fills an SVG text with tspans that set ♯ and ♭ in Noto Music, raised 0.3 em
                       (L.spell's rule), and returns it. Lesson 6 (LEAD-ANSWERS 86): the glyph at L.ACC.size
                       (1.06) of the type size, 15 % over Lesson 5's 0.92, so its counters are 3 px or more at
                       48 px; stroked in its own fill as wide as the parent's stem asks (L.accStroke: none in
                       serif 400, 0.8 px in Outfit 600 at 48 px, in proportion to the size and the weight); 0.06 em
                       further after an italic capital (the "F" of "mi = F♯" leans into it). The text's family,
                       weight and slant come from L.text (el.__type); the stroke keeps the text's fill
     Outlines that hold type (pills, chips, capsules, the names switch, the stairs, panels) are stroked
     OUTSIDE their box: the box HANDOFFS gives is the inner edge of the ink, so a type's clearance to its
     own outline is the board's number as rendered (DECISIONS 131).

   Type (STORYBOARD § Type): kickers JetBrains Mono 500 30 px, uppercase, tracking .18em, ink-2, at
   (120, 110); big ideas Instrument Serif italic; numbers Outfit 600 tabular; diagram labels Outfit 600.

     L.text(parent, str, { x, y, size = 36, family = 'outfit' | 'inter' | 'mono' | 'serif', weight = 600,
                           italic, anchor = 'start', fill = ink, tracking (em), upper, tabular = (family is
                           'outfit'), opacity = 0 })
                       an SVG text; family names L.FONT's keys (serif is italic unless italic: false). Lesson 6:
                       every Outfit line in tabular figures by default, as the board measures them (HANDOFFS header:
                       "Outfit 600 with tabular figures"); pass tabular: false for proportional. overlap: true marks it
                       data-layout-allow-overlap: HyperFrames' check compares em boxes, the board's 12 px is ink, so
                       a stack the board clears (12 px or more, ink to ink) whose em boxes meet is marked (the kit marks
                       a paragraph's lines, a strip's two faces, the guide's lines and names; a scene marks its own
                       stacks the same way, and says so)
     L.place(el, { a, dx = 0, dy = 0, scale = 1, ox, oy })   opacity, then translate and a scale about
                       (ox, oy); a counted pulse scales about the label's LEFT BASELINE (STORYBOARD § Type)
     L.label(parent, str, opts) -> { el, w(), left(), back, draw({ a, dx, dy, scale }), life(t, tIn, tOut,
                       fadeOpts, pulses, kind) }   a text that knows its left baseline: life() fades it
                       in and out with L.fade and pulses it (L.pulse) about its left baseline; opts.back
                       puts an opaque ground box behind it (8 x 6 px round the font box) so a cursor
                       drawn under it never shows through; Lesson 6: opts.plate (px, 4 for HANDOFFS'
                       plates) puts the ground behind its INK box grown by that much, no outline (the
                       seven "≠" on their arrows); ♯ and ♭ in the string are set by L.spellInto. Lesson 6:
                       opts.float draws it in its own composited layer (L.floatStage; label.layer), so its
                       up-fast rise or a drift is a CSS move; draw() then moves the layer
     L.kicker(hud, text, { x = 120, y = 110 }) -> { g, el, layer, draw(t, tIn, tOut, { outDur = 0.2, upFast }) }
                       in: fades over 0.2 s (linear, Lesson 6) while it glides 18 px in from the left
                       (0.45 s, power2.out); out over outDur (linear under 0.3 s), or up fast (alpha linear,
                       the rise power3.in); drawn in its own composited layer (L.floatStage)
     L.floatStage(at, { origin }) -> { div, svg, g, place({ a, dx, dy, scale }) }   Lesson 6 (LEAD-ANSWERS 77):
                       a composited layer for type that moves slowly or rises as it leaves: a div in `at`'s
                       layer with its own SVG, moved by a CSS transform (the practise cards' drift, a label
                       leaving up fast: L.label's float: true, the kicker)
     L.chapterCard(hud, { num, title, baseline = 480, tIn, tOut, numSize = 250, titleSize = 140 }) -> { g, draw(t) }
                       Lesson 1's act card, never wider than 1680 px (a long title scales down to fit,
                       breathing included: card.fit()): the numeral ("01"; none for null) in aqua, Instrument Serif
                       italic, beside the title in chrome serif italic, centred on x 960. Lesson 6: all five
                       numbered cards at one size, numeral 250 px and title 140 px (the defaults), and
                       "Sing it" with no numeral at titleSize 170 (HANDOFFS § Carried, Chapter cards);
                       in from tIn (0.85 s, expo.out, rising 40 px; its alpha linear over 0.35 s, the kit
                       pass: an eased 0.35 s fade was 95 % in by 0.22 s, a fade under 0.3 s, LEAD-ANSWERS 116
                       and 121), breathing 1 to 1.03 until tOut, out up fast from tOut (0.38 s, power3.in)
     L.ringTimer(hud, { x, y, r = 24, after = null, gap = 16 }) -> { g, place(), draw(t, t0, dur) }   a dot whose
                       ring draws round, clockwise from 12 o'clock, over dur; fades in over the 0.2 s before
                       t0 and out over the 0.2 s after t0 + dur, both linear (Lesson 6). `after` places it
                       from the measured end of its line (HANDOFFS § Shared formulas, Ring timers): an
                       L.label, a pill, or { text, x, y, size, family, weight, anchor }; the ring's centre
                       stands gap + r past the line's (or the pill outline's) end, on the line's middle
                       (half a capital over its baseline; a pill's centre line). Re-placed once the fonts
                       are in; place() again after a label's text changes
     L.pill(layer, text, { x, y, size = 32, anchor = 'start', h = 56, pad = 24, x1 = null, check = 'outside' })
                       -> { g, x0, x1, w, place(x), draw({ alpha, scale, check, dx, dy, dim, lit }) }
                       a chrome-stroked capsule, y its centre, its text's measured advance plus two pads wide
                       (x1 fixes its right end); Lesson 6: 56 high for 32 px type and 54 for 30 px (give
                       h: 54), the baseline from L.capBase, the 2 px stroke outside the box. check 0..1
                       draws the ink check at its left (22 px, centred 20 px outside: x0 - 31 to x0 - 8, or
                       inside the pad with check: 'inside'); dim 0..1 dims its stroke, never its text; lit 0..1
                       lights it (the feel capsules: its stroke to ink over a 10 % chrome fill); place(x) moves
                       its left edge once the fonts are in (a pill after another: pb.place(pa.x1 + 48))
     L.chipRow(parent, words, { right = 1800 | left | centre, y = 87, gap = 12, size = 30, h = 54, pad = 14 })
                       -> { chips, layout, draw(opts | (i) => opts) }   a row of chips laid out again once the
                       fonts are in, exactly `gap` px apart; Lesson 6: centre x centres the row (the recall's
                       four words: centre 920, y 726, gap 24, size 44, h 66)
     L.chip(parent, text, { x, y, size = 30, h = 54, pad = 14, anchor = 'start', x1 = null })
                       -> { g, x0, x1, w, draw({ alpha, lit, underline, scale, dx, dy }) }
                       the four words: dim, ink-2 in a chrome 25 % outline; lit (1), ink in a chrome 60 %
                       outline; underline 0..1 draws a 2 px chrome rule under it. Lesson 6: 54 high for 30 px
                       type (66 for the recall's 44 px: h 66, size 44), the baseline from L.capBase, the
                       1.5 px stroke outside the box; its pulse (1.08) is about its own centre
     L.tag(parent, text, { x, y, anchor = 'end', size = 26, opaque = false }) -> { g, x0, x1, w, draw({ alpha, dx, dy, scale }) }
                       the board's chip, one maker for "ILLUSTRATION", "LISTEN ONLY" and "SLOWED ·
                       ILLUSTRATION": JetBrains Mono 500 26 px, tracking .18em, ink-2, in a 40 px pill
                       (chrome 25 % outline over the ground at 85 %), 16 px each side, y its centre;
                       set in the units of the layer it is in (world px on a drawing, screen px in hud)
     L.TAGS            the three texts
     L.spell(parent, text, { x, y, size, family, weight, fill, anchor }) -> { g, text, draw({ px, py,
                       alpha, scale }) }   a label whose ♯ and ♭ are set in Noto Music
     L.bracket(parent, { x1, x2, y, dir = 'up', tick = 10, color = chrome, width = 2, vertical = false })
                       -> { g, draw(progress, alpha), color(c), set({ x1, x2, y }) }   grows from its middle
     L.arrow(parent, { x1, y1, x2, y2, via = null, color = ink, width = 3, head = 12 })
                       -> { g, draw(progress, alpha), set({ x1, y1, x2, y2, via }) }   drawn on from (x1,
                       y1); `via` makes it a quadratic curve; head 0 is a plain leader
     L.leader(parent, { x1, y1, x2, y2, color = chrome, width = 1.5 })   an L.arrow with no head
     L.check(parent, { x, y, size = 22, color = ink, width = 4 }) -> { g, draw(progress, alpha, scale) }
     L.GUESS           Tavi's guesses: { stroke: ink-2, width: 3, dash: '10 8', beadDash: '7 6', q: 64 }
                       (a dashed bead or ring takes beadDash: HANDOFFS § The tune chart)
     L.guess(parent, { d | points, q: { x, y, size = 64, anchor } | null, head = 0 })
                       -> { g, path, qEl, draw(progress, alpha, qAlpha = alpha, qScale = 1) }
                       a dashed ink-2 line drawn on from its start, with its "?" (Outfit 600, ink-2)
     L.underline(parent, { x1, x2, y, color = chrome, width = 2 }) -> { g, draw(progress, alpha) }
     L.icon(parent, name, { x, y, size = 36, color = ink, width = 1.8 })   the app's own SVG icons
                       (learn/05.html's set): 'leaf' (the comfort line's), 'halt'
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2

  const familyCss = (family, italic) => {
    const f = L.FONT[family] || family
    return `font-family: ${f};${italic ? ' font-style: italic;' : ''}`
  }
  /* ---------------------------------------------------------------- Lesson 6: the board's type model */
  // per em, from the film's font files (tools/board_lib.py metrics(): cap height, x-height, the ink top of
  // 'dlkb' and the ink bottom of 'gjpqy'), so a capsule's baseline is the board's to the pixel
  L.METRICS = {
    outfit600: { cap: 0.705, x: 0.485, asc: 0.725, desc: 0.215 },
    outfit500: { cap: 0.7, x: 0.48, asc: 0.72, desc: 0.21 },
    outfit700: { cap: 0.7075, x: 0.4875, asc: 0.7275, desc: 0.2175 },
    inter400: { cap: 0.7275, x: 0.515, asc: 0.7275, desc: 0.21 },
    inter600: { cap: 0.7275, x: 0.53, asc: 0.7275, desc: 0.21 },
    mono500: { cap: 0.73, x: 0.55, asc: 0.73, desc: 0.18 },
    serif400: { cap: 0.72, x: 0.5175, asc: 0.745, desc: 0.2175 },
  }
  const metricsOf = (family = 'outfit', weight = 600) => L.METRICS[family + (family === 'serif' ? 400 : weight)] || L.METRICS.outfit600
  L.capBase = (cy, size, family = 'outfit', weight = 600) => {
    const m = metricsOf(family, weight)
    return cy + ((m.asc - m.desc) * size) / 2
  }
  L.mid = (base, size, family = 'outfit', weight = 600) => base - (metricsOf(family, weight).cap * size) / 2
  let measureCtx = null
  const fontCss = (size, family, weight) => {
    const f = L.FONT[family] || family
    return `${family === 'serif' ? 'italic 400' : weight} ${size}px ${f}`
  }
  // a string's advance and ink, px: { adv, left, right, top, bot } (ink right of the start, ink above and below
  // the baseline); ♯ and ♭ measured as L.spellInto sets them. The canvas has no tabular-figures switch, and every
  // Outfit line is set in Outfit's tabular figures (the board's type model, HANDOFFS header; L.text's default):
  // a '1' is 3 px wider at 36 px than the canvas measures it. So a string in Outfit with a figure takes its advance
  // from a hidden SVG text set as L.text sets it, and its ink right moves by the difference (lab/kit-type/WIDTHS.md
  // measures the rendered ones)
  let measureSvg = null
  const svgAdvance = (str, size, family, weight, tracking) => {
    if (!measureSvg) {
      const host = L.svg('svg', { width: 0, height: 0, 'aria-hidden': 'true' }, document.body || document.documentElement)
      Object.assign(host.style, { position: 'absolute', left: '-10000px', top: '0', visibility: 'hidden' })
      measureSvg = L.text(host, '', { size, family, weight, tabular: true, opacity: 0 })
    }
    measureSvg.setAttribute('style', `${familyCss(family, family === 'serif')} font-weight: ${weight}; font-size: ${size}px;` +
      (tracking ? ` letter-spacing: ${tracking}em;` : '') + ' font-variant-numeric: tabular-nums; white-space: pre;')
    measureSvg.__type = { family, weight, italic: family === 'serif' }
    L.spellInto(measureSvg, str, size)
    return measureSvg.getComputedTextLength()
  }
  L.measure = (str, { size = 30, family = 'outfit', weight = 600, tracking = 0 } = {}) => {
    if (!measureCtx) measureCtx = document.createElement('canvas').getContext('2d')
    let x = 0, left = 0, right = 0, top = 0, bot = 0, prevPart = ''
    for (const part of String(str).split(/([♯♭])/)) {
      if (!part) continue
      const acc = part === '♯' || part === '♭'
      const sz = acc ? size * L.ACC.size : size
      measureCtx.font = acc ? `400 ${sz}px ${L.FONT.music}` : fontCss(sz, family, weight)
      if ('letterSpacing' in measureCtx) measureCtx.letterSpacing = tracking ? `${tracking * size}px` : '0px'
      const m = measureCtx.measureText(part)
      const lift = acc ? 0.3 * size : 0
      if (acc) x += L.accGap(prevPart, size, family)
      const sw = acc ? L.accStroke(size, family, weight) / 2 : 0
      left = Math.min(left, x - m.actualBoundingBoxLeft - sw)
      right = Math.max(right, x + m.actualBoundingBoxRight + sw)
      top = Math.max(top, m.actualBoundingBoxAscent + lift + sw)
      bot = Math.max(bot, m.actualBoundingBoxDescent - lift + sw)
      x += m.width
      prevPart = part
    }
    if (family === 'outfit' && /[0-9]/.test(String(str))) {
      const a = svgAdvance(String(str), size, family, weight, tracking)
      if (a > 0) { right += a - x; x = a }
    }
    return { adv: x, left, right, top, bot, end: Math.max(x, right) }
  }
  // ♯ and ♭ in Noto Music, raised 0.3 em, the text after them set back down (L.spell's rule). Lesson 6: Noto Music's
  // accidentals are hairlines (about 1.5 px at 48 px, beside Outfit 600's 8 px stems). LEAD-ANSWERS 86 (after 75's
  // 2.5 px and 78's 1.5 px stroke, which closed the counters or blocked a serif): the glyph 15 % larger than Lesson
  // 5's 0.92 of the size (counters 3 px or more at 48 px); stroked in its own fill as the parent's stem asks: nothing
  // in serif 400, 0.8 px in Outfit 600 at 48 px, in proportion to the size and to the weight over 400; 0.06 em more
  // room after an italic capital. The stroke follows the text's fill: the text's own setAttribute('fill', ...) is
  // wrapped once to carry it to its accidentals
  L.ACC = { size: 1.06, stem: 0.8 / 48, gap: 0.06 }
  L.accStroke = (size, family = 'outfit', weight = 600) => (family === 'serif' ? 0 : size * L.ACC.stem * Math.max(0, (weight - 400) / 200))
  L.accGap = (before, size, family = 'outfit') => (family === 'serif' && /[A-Z]$/.test(before || '') ? L.ACC.gap * size : 0)
  const accFollow = (el) => {
    if (el.__accFollow) return
    el.__accFollow = true
    const set = el.setAttribute
    el.setAttribute = function (k, v) {
      set.call(this, k, v)
      if (k === 'fill') for (const a of this.querySelectorAll('tspan.acc')) if (a.hasAttribute('stroke')) a.setAttribute('stroke', v)
    }
  }
  L.spellInto = (el, str, size) => {
    while (el.firstChild) el.removeChild(el.firstChild)
    str = String(str)
    if (!/[♯♭]/.test(str)) { el.textContent = str; return el }
    let up = false, prev = ''
    const fill = el.getAttribute('fill') || 'currentColor'
    const ty = el.__type || { family: /Instrument Serif/.test(el.getAttribute('style') || '') ? 'serif' : 'outfit', weight: 600 }
    for (const part of str.split(/([♯♭])/)) {
      if (!part) continue
      const acc = part === '♯' || part === '♭'
      const dy = acc && !up ? -0.3 * size : !acc && up ? 0.3 * size : 0
      const dx = acc ? L.accGap(prev, size, ty.family) : 0
      const sw = acc ? L.accStroke(size, ty.family, ty.weight) : 0
      L.svg('tspan', { text: part, dx: dx ? f2(dx) : null, dy: dy ? f2(dy) : null, class: acc ? 'acc' : null,
        style: acc ? `font-family: ${L.FONT.music}; font-size: ${(size * L.ACC.size).toFixed(1)}px; font-weight: 400; font-style: normal;` +
          (sw > 0 ? ` stroke-width: ${sw.toFixed(2)}px; stroke-linejoin: round;` : '') : null,
        stroke: acc && sw > 0 ? fill : null,
        'data-layout-allow-overlap': el.hasAttribute('data-layout-allow-overlap') ? '' : null }, el)        // a layered text's parts too
      up = acc
      prev = part
    }
    accFollow(el)
    return el
  }

  L.text = (parent, str, { x = 0, y = 0, size = 36, family = 'outfit', weight = 600, italic = null, anchor = 'start', fill = C.ink, tracking = 0, upper = false, tabular = family === 'outfit', opacity = 0, overlap = false } = {}) => {
    const it = italic == null ? family === 'serif' : italic
    const style = `${familyCss(family, it)} font-weight: ${family === 'serif' ? 400 : weight}; font-size: ${size}px;` +
      (tracking ? ` letter-spacing: ${tracking}em;` : '') + (tabular ? ' font-variant-numeric: tabular-nums;' : '') + ' white-space: pre;'
    const el = L.svg('text', { x, y, 'text-anchor': anchor, fill, opacity, style, 'data-layout-allow-overlap': overlap ? '' : null }, parent)
    el.__type = { family, weight: family === 'serif' ? 400 : weight, italic: it }
    return L.spellInto(el, upper ? String(str).toUpperCase() : str, size)
  }
  L.place = (el, { a = 1, dx = 0, dy = 0, scale = 1, ox = 0, oy = 0 } = {}) => {
    el.setAttribute('opacity', L.clamp(a).toFixed(3))
    let tr = dx || dy ? `translate(${f2(dx)} ${f2(dy)})` : ''
    if (Math.abs(scale - 1) > 1e-4) tr += ` translate(${f2(ox)} ${f2(oy)}) scale(${scale.toFixed(4)}) translate(${f2(-ox)} ${f2(-oy)})`
    if (tr) el.setAttribute('transform', tr)
    else el.removeAttribute('transform')
  }
  /* ---------------------------------------------------------------- Lesson 6: a composited layer for moving type */
  // LEAD-ANSWERS 77 (the series' rule): type that moves slowly (the cards' drift) or rises as it leaves (up fast) is
  // drawn in its own composited layer, a div with its own SVG moved by a CSS transform, so its glyphs are rastered
  // once and slide at sub-pixel positions instead of being laid out again each frame (where Chrome snaps their
  // baseline to the pixel grid). `at` is an SVG stage (or any element) in the layer the type belongs to (hud).
  L.floatStage = (at, { origin = '0px 0px' } = {}) => {
    const svgHost = at instanceof SVGElement ? (at.ownerSVGElement || at) : null
    const layerEl = svgHost ? svgHost.parentNode : at
    const div = L.el('div', { class: 'float-layer', 'data-layout-allow-overflow': '' }, layerEl)
    Object.assign(div.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px', pointerEvents: 'none', willChange: 'transform, opacity', transformOrigin: origin, opacity: '0' })
    const svg = L.stage(div)
    const F = {
      div, svg, g: svg,
      // opacity and a translate (and a scale about `origin`), as a CSS transform on the layer
      place({ a = 1, dx = 0, dy = 0, scale = 1 } = {}) {
        div.style.opacity = L.clamp(a).toFixed(3)
        div.style.transform = `translate3d(${dx.toFixed(3)}px, ${dy.toFixed(3)}px, 0)` + (Math.abs(scale - 1) > 1e-4 ? ` scale(${scale.toFixed(4)})` : '')
      },
    }
    return F
  }

  L.label = (parent, str, opts = {}) => {
    // Lesson 6: float: true draws it in its own composited layer (L.floatStage): a label that leaves up fast or
    // drifts. Its draw moves the layer; a pulse is still about its left baseline
    if (opts.float) {
      const F = L.floatStage(parent, { origin: `${opts.x || 0}px ${opts.y || 0}px` })
      const lab = L.label(F.g, str, { ...opts, float: false, opacity: 1 })
      lab.draw({ a: 1 })                                   // the type itself shown; the layer carries alpha and moves
      lab.layer = F
      lab.draw = ({ a = 1, dx = 0, dy = 0, scale = 1 } = {}) => {
        F.div.style.transformOrigin = `${lab.left().toFixed(2)}px ${(opts.y || 0).toFixed(2)}px`
        F.place({ a, dx, dy, scale })
      }
      return lab
    }
    // opts.back: an opaque ground-coloured box behind the glyphs (padX 8, padY 6 round the font's box), so a
    // cursor or line drawn under the label never shows through it (the gauge's labels, critic-kit-01 item 2)
    let host = parent, backG = null, backR = null
    if (opts.plate != null) {
      // Lesson 6's plate (HANDOFFS § Shared formulas, Plates): the ground at 100 % behind the INK box, grown by
      // opts.plate px each side, no outline
      backG = L.svg('g', { opacity: 0, class: 'label-plate' }, parent)
      backR = L.svg('rect', { fill: C.ground }, backG)
      host = backG
      const pad = opts.plate
      const lay = () => {
        const m = L.measure(str, { size: opts.size || 36, family: opts.family || 'outfit', weight: opts.weight || 600 })
        const x0 = (opts.x || 0) - ((opts.anchor || 'start') === 'end' ? m.adv : (opts.anchor || 'start') === 'middle' ? m.adv / 2 : 0)
        backR.setAttribute('x', f2(x0 + m.left - pad)); backR.setAttribute('width', f2(m.right - m.left + 2 * pad))
        backR.setAttribute('y', f2((opts.y || 0) - m.top - pad)); backR.setAttribute('height', f2(m.top + m.bot + 2 * pad))
      }
      L.afterFonts(lay)
      const el = L.text(host, str, { ...opts, opacity: 1 })
      return finishLabel(parent, str, opts, el, backG, null)
    }
    if (opts.back) {
      backG = L.svg('g', { opacity: 0, class: 'label-back' }, parent)
      backR = L.svg('rect', { fill: C.ground, rx: 6 }, backG)
      host = backG
    }
    const el = L.text(host, str, opts.back ? { ...opts, opacity: 1 } : opts)
    if (backR) L.afterFonts(() => {
      try {
        const b = el.getBBox(), px = opts.backPadX ?? 8, py = opts.backPadY ?? 6
        backR.setAttribute('x', f2(b.x - px)); backR.setAttribute('y', f2(b.y - py))
        backR.setAttribute('width', f2(b.width + 2 * px)); backR.setAttribute('height', f2(b.height + 2 * py))
      } catch (e) { /* measured again once the fonts are in */ }
    })
    return finishLabel(parent, str, opts, el, backG, backR)
  }
  const finishLabel = (parent, str, opts, el, backG, backR) => {
    const x = opts.x || 0, y = opts.y || 0, anchor = opts.anchor || 'start'
    let w = null
    const width = () => {
      if (w == null || w === 0) { try { w = el.getComputedTextLength() } catch (e) { w = 0 } }
      return w
    }
    L.afterFonts(() => { w = null; width() })
    const left = () => (anchor === 'start' ? x : anchor === 'end' ? x - width() : x - width() / 2)
    const lab = {
      el, w: width, left, x, y, size: opts.size || 36, family: opts.family || 'outfit', weight: opts.weight || 600, anchor,
      back: backR,
      text: () => el.textContent,
      setText(s) {
        L.spellInto(el, s, opts.size || 36); w = null
        if (backR && opts.plate == null) { const b = el.getBBox(), px = opts.backPadX ?? 8, py = opts.backPadY ?? 6; backR.setAttribute('x', f2(b.x - px)); backR.setAttribute('width', f2(b.width + 2 * px)); backR.setAttribute('y', f2(b.y - py)); backR.setAttribute('height', f2(b.height + 2 * py)) }
      },
      draw({ a = 1, dx = 0, dy = 0, scale = 1 } = {}) { L.place(backG || el, { a, dx, dy, scale, ox: left(), oy: y }) },
      life(t, tIn, tOut, fadeOpts = {}, pulses = null, kind = 'label') {
        const f = L.fade(t, tIn, tOut, fadeOpts)
        lab.draw({ a: f.a, dy: f.dy, scale: pulses == null ? 1 : L.pulse(t, pulses, kind) })
        return f.a
      },
    }
    return lab
  }

  /* ---------------------------------------------------------------- kicker and chapter card */
  L.kicker = (hud, text, { x = 120, y = 110 } = {}) => {
    // Lesson 6: in its own composited layer (L.floatStage): its glide in and its up-fast rise are CSS moves
    const F = L.floatStage(L.stageOf(hud))
    const g = F.g
    const el = L.text(g, text, { x, y, size: 30, family: 'mono', weight: 500, fill: C.ink2, tracking: 0.18, upper: true, opacity: 1 })
    return {
      g, el, layer: F,
      draw(t, tIn, tOut, { outDur = 0.2, upFast = false } = {}) {
        const a = L.prog(t, tIn, 0.2, 'none') * (tOut == null ? 1 : 1 - L.prog(t, tOut, upFast ? 0.3 : outDur, upFast || outDur < 0.3 ? 'none' : 'power2.in'))
        const dx = -18 * (1 - L.prog(t, tIn, 0.45, 'power2.out'))
        const dy = upFast && tOut != null ? -16 * L.prog(t, tOut, 0.3, 'power3.in') : 0
        F.place({ a, dx, dy })
      },
    }
  }

  L.chapterCard = (hud, { num = null, title = '', baseline = 480, tIn = 0, tOut = 1, numSize = 250, titleSize = 140 } = {}) => {
    // The card is drawn in its own composited layer (DECISIONS 202): its rise and its breathing are a CSS transform on
    // that layer, so the glyphs are rastered once and move at sub-pixel positions, instead of being laid out again at
    // each frame's scale, where Chrome snaps their baseline to the pixel grid (one jump each time it crosses a row).
    const svgHost = hud instanceof SVGElement ? (hud.ownerSVGElement || hud) : null
    const layerEl = svgHost ? svgHost.parentNode : hud
    const wrap = L.el('div', { class: 'chapter-card-layer', 'data-layout-allow-overflow': '', 'data-clear-skip': '' }, layerEl)   // full-frame type over a dimmed drawing: not paired by clearance.mjs (LEAD-ANSWERS 102)
    Object.assign(wrap.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px', pointerEvents: 'none', willChange: 'transform', transformOrigin: `960px ${baseline - 60}px` })
    const svg = L.stage(wrap)
    const id = L.uid('card')
    const g = L.svg('g', { opacity: 0, class: 'chapter-card' }, svg)
    const defs = L.svg('defs', {}, g)
    const grad = L.svg('linearGradient', { id: id + '-chrome', gradientUnits: 'userSpaceOnUse', x1: 0, x2: 0, y1: baseline - 130, y2: baseline + 10 }, defs)
    ;[[0, '#ffffff'], [0.3, '#dce3eb'], [0.58, '#a6b1bd'], [0.78, '#e6edf3'], [1, '#b6c0cb']].forEach(([o, c]) => L.svg('stop', { offset: o, 'stop-color': c }, grad))
    const inner = L.svg('g', {}, g)
    const numEl = num == null ? null : L.text(inner, String(num).padStart(2, '0'), { x: 0, y: baseline, size: numSize, family: 'serif', fill: C.aqua, opacity: 1 })
    const titleEl = L.text(inner, title, { x: 0, y: baseline, size: num == null && titleSize === 140 ? 170 : titleSize, family: 'serif', fill: `url(#${id}-chrome)`, opacity: 1 })
    titleEl.setAttribute('data-layout-allow-overlap', '')
    const GAP = 44, MAXW = 1680, BREATH = 1.03
    let fit = 1                                   // a long title is scaled down so the card, breathing to 1.03, stays within 1680 px
    const layout = () => {
      const nw = numEl ? numEl.getComputedTextLength() : 0
      const tw = titleEl.getComputedTextLength()
      const total = nw + (numEl ? GAP : 0) + tw
      const x0 = 960 - total / 2
      if (numEl) numEl.setAttribute('x', f2(x0))
      titleEl.setAttribute('x', f2(x0 + nw + (numEl ? GAP : 0)))
      // the cap measures the glyphs' own box (the italic overhangs its advance), breathing included
      let bw = total
      try { bw = Math.max(total, inner.getBBox().width) } catch (e) { /* measured again once the fonts are in */ }
      fit = Math.min(1, (MAXW - 2) / (BREATH * bw))     // 2 px kept for the glyphs' antialiased edge
    }
    L.afterFonts(layout)
    return {
      g, numEl, titleEl, fit: () => fit,
      draw(t) {
        const inU = L.prog(t, tIn, 0.85, 'expo.out')
        // the kit pass (LEAD-ANSWERS 116, 121): the title's fade in is linear over 0.35 s (power2.out reached 95 % in
        // 0.22 s, a fade under 0.3 s, which the series draws linear)
        const a = L.prog(t, tIn, 0.35, 'none') * (1 - L.prog(t, tOut, 0.38, 'power3.in'))
        const dy = 40 * (1 - inU) - 90 * L.prog(t, tOut, 0.38, 'power3.in')
        const s = fit * (1 + (BREATH - 1) * L.prog(t, tIn, Math.max(0.01, tOut - tIn), 'sine.inOut'))
        g.setAttribute('opacity', a.toFixed(3))
        wrap.style.transform = `translate(0px, ${dy.toFixed(3)}px) scale(${s.toFixed(5)})`
      },
    }
  }

  /* ---------------------------------------------------------------- ring timer */
  // the kit pass (LEAD-ANSWERS 131, 136): r 24 (was 18), so the ring reads on a phone; its stroke stays 3 px
  L.ringTimer = (hud, { x = 0, y = 0, r = 24, after = null, gap = 16 } = {}) => {
    const svg = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : hud.ownerSVGElement ? hud : L.stageOf(hud)
    const g = L.svg('g', { opacity: 0, transform: `translate(${x} ${y})` }, svg)
    L.svg('circle', { r, fill: 'none', stroke: C.chrome, 'stroke-opacity': 0.25, 'stroke-width': 3 }, g)
    const arc = L.svg('circle', { r, fill: 'none', stroke: C.chrome, 'stroke-width': 3, 'stroke-linecap': 'round', pathLength: 1, 'stroke-dasharray': '0 1', transform: 'rotate(-90)' }, g)
    L.svg('circle', { r: 3.5, fill: C.ink2 }, g)
    const RT = {
      g, x, y, r,
      // Lesson 6: from the measured end of its line (16 px after its ink or advance, whichever ends later), on
      // the line's middle; a pill: 16 px after its box (HANDOFFS' (1020, 646) for pill 1), on its centre line
      place() {
        if (!after) return RT
        if (after.box && after.x1 != null) { RT.x = after.x1 + gap + r; RT.y = after.y }
        else {
          const o = after.el ? { text: after.text(), x: after.x, y: after.y, size: after.size, family: after.family, weight: after.weight, anchor: after.anchor } : after
          const m = L.measure(o.text, { size: o.size || 36, family: o.family || 'outfit', weight: o.weight || 600 })
          const x0 = o.x - ((o.anchor || 'start') === 'end' ? m.adv : (o.anchor || 'start') === 'middle' ? m.adv / 2 : 0)
          RT.x = x0 + m.end + gap + r
          RT.y = L.mid(o.y, o.size || 36, o.family || 'outfit', o.weight || 600)
        }
        g.setAttribute('transform', `translate(${f2(RT.x)} ${f2(RT.y)})`)
        return RT
      },
      draw(t, t0, dur) {
        const a = L.prog(t, t0 - 0.2, 0.2, 'none') * (1 - L.prog(t, t0 + dur, 0.2, 'none'))
        const u = L.prog(t, t0, dur, 'none')
        g.setAttribute('opacity', a.toFixed(3))
        arc.setAttribute('stroke-dasharray', `${u.toFixed(4)} 1`)
      },
    }
    if (after) L.afterFonts(() => RT.place())
    return RT
  }

  /* ---------------------------------------------------------------- pills, chips and tags */
  const measureLater = (el, fn) => L.afterFonts(() => fn(el.getComputedTextLength()))
  // Lesson 6: a capsule's outline is stroked outside its box (the box is the ink's inner edge, DECISIONS 131)
  const outlineRect = (rect, x0, y0, w, h, sw, rx) => {
    rect.setAttribute('x', f2(x0 - sw / 2)); rect.setAttribute('y', f2(y0 - sw / 2))
    rect.setAttribute('width', f2(Math.max(0, w + sw))); rect.setAttribute('height', f2(h + sw))
    rect.setAttribute('rx', f2(rx + sw / 2))
  }
  L.outlineRect = outlineRect
  // check 'outside': the check's ink stands checkGap px (12) left of the outline's outer edge (LEAD-ANSWERS 93: the 1j
  // check had 4); between two pills 48 px apart give checkGap 8.5, so it is centred (8.5 px from each outline)
  L.pill = (layer, text, { x = 0, y = 0, size = 32, anchor = 'start', h = 56, pad = 24, x1 = null, check = 'outside', checkGap = 12, family = 'outfit', weight = 600 } = {}) => {
    const svg = layer.tagName && layer.tagName.toLowerCase() === 'svg' ? layer : layer.ownerSVGElement ? layer : L.stageOf(layer)
    const g = L.svg('g', { opacity: 0, class: 'pill', 'data-own': 'pill' }, svg)            // data-own: one unit for tools/clearance.mjs
    const SW = 2
    const box = L.svg('rect', { fill: C.ground, 'fill-opacity': 0.7, stroke: C.chrome, 'stroke-width': SW, 'stroke-opacity': 0.7 }, g)
    const el = L.text(g, text, { x: 0, y: L.capBase(y, size, family, weight), size, family, weight, opacity: 1 })
    const chk = L.check(g, { x: 0, y, size: 22, color: C.ink, width: 4 })
    const P = { g, el, box, x0: x, x1: x, w: 0, y, h }
    const layout = (tw) => {
      const w = x1 != null ? x1 - x : tw + 2 * pad
      const x0 = x1 != null ? x : anchor === 'start' ? x : anchor === 'end' ? x - w : x - w / 2
      P.x0 = x0; P.x1 = x0 + w; P.w = w
      outlineRect(box, x0, y - h / 2, w, h, SW, h / 2)
      el.setAttribute('x', f2(x1 != null ? x0 + (w - tw) / 2 : x0 + pad))
      chk.g.setAttribute('data-x', f2(check === 'inside' ? x0 + pad * 0.9 : x0 - SW - checkGap - 14))   // the check's ink: -13 to +14 of its x
    }
    layout(text.length * size * 0.5)
    measureLater(el, layout)
    P.place = (nx) => { x = nx; anchor = 'start'; layout(el.getComputedTextLength()) }   // its left edge (after another pill)
    // Lesson 6: lit 0..1 (a feel capsule lighting: its stroke to ink at full over a faint chrome fill)
    P.draw = ({ alpha = 1, scale = 1, check: ck = 0, dx = 0, dy = 0, dim = 0, lit = 0 } = {}) => {
      g.setAttribute('opacity', L.clamp(alpha).toFixed(3))
      const cx = P.x0 + P.w / 2
      g.setAttribute('transform', `translate(${f2(dx)} ${f2(dy)}) translate(${f2(cx)} ${y}) scale(${scale.toFixed(4)}) translate(${f2(-cx)} ${-y})`)
      const lt = L.clamp(lit)
      box.setAttribute('stroke', lt > 0 ? L.mixHex(C.chrome, C.ink, lt) : C.chrome)
      box.setAttribute('fill', lt > 0 ? L.mixHex(C.ground, C.chrome, 0.1 * lt) : C.ground)
      box.setAttribute('stroke-opacity', ((0.7 + 0.3 * lt) * (1 - 0.6 * dim)).toFixed(3))
      const cxk = Number(chk.g.getAttribute('data-x'))
      chk.g.setAttribute('transform', `translate(${f2(cxk)} ${y})`)
      chk.draw(ck, ck > 0 ? 1 : 0)
    }
    return P
  }

  L.chip = (parent, text, { x = 0, y = 0, size = 30, h = 54, pad = 14, anchor = 'start', x1 = null, family = 'outfit', weight = 600 } = {}) => {
    const svg = parent.tagName && parent.tagName.toLowerCase() === 'svg' ? parent : parent.ownerSVGElement ? parent : L.stageOf(parent)
    const g = L.svg('g', { opacity: 0, class: 'chip', 'data-own': 'chip' }, svg)
    const SW = 1.5
    const box = L.svg('rect', { fill: C.ground, 'fill-opacity': 0.6, stroke: C.chrome, 'stroke-width': SW, 'stroke-opacity': 0.25 }, g)
    const el = L.text(g, text, { x: 0, y: L.capBase(y, size, family, weight), size, family, weight, fill: C.ink2, opacity: 1 })
    const ul = L.svg('rect', { y: y + h / 2 + 4, height: 2, width: 0, fill: C.chrome }, g)
    const P = { g, el, box, x0: x, x1: x, w: 0, y, h }
    const layout = (tw) => {
      const w = x1 != null ? x1 - x : tw + 2 * pad
      const x0 = x1 != null ? x : anchor === 'start' ? x : anchor === 'end' ? x - w : x - w / 2
      P.x0 = x0; P.x1 = x0 + w; P.w = w; P.tw = tw
      outlineRect(box, x0, y - h / 2, w, h, SW, 8)
      el.setAttribute('x', f2(x1 != null ? x0 + pad : x0 + pad))
      ul.setAttribute('x', f2(x0 + pad))
    }
    layout(text.length * size * 0.5)
    measureLater(el, layout)
    P.place = (nx) => { x = nx; anchor = 'start'; x1 = null; layout(el.getComputedTextLength()) }   // its left edge (L.chipRow)
    // Lesson 6: a chip's counted pulse (1.08) is about its own centre (STORYBOARD § Type, Counted pulses)
    P.draw = ({ alpha = 1, lit = 0, underline = 0, scale = 1, dx = 0, dy = 0 } = {}) => {
      g.setAttribute('opacity', L.clamp(alpha).toFixed(3))
      const ox = P.x0 + P.w / 2
      g.setAttribute('transform', `translate(${f2(dx)} ${f2(dy)}) translate(${f2(ox)} ${y}) scale(${scale.toFixed(4)}) translate(${f2(-ox)} ${-y})`)
      el.setAttribute('fill', L.mixHex(C.ink2, C.ink, lit))
      box.setAttribute('stroke-opacity', (0.25 + 0.35 * L.clamp(lit)).toFixed(3))
      ul.setAttribute('width', f2((P.tw || 0) * L.clamp(underline)))
    }
    return P
  }

  L.TAGS = { illustration: 'ILLUSTRATION', listen: 'LISTEN ONLY', slowed: 'SLOWED · ILLUSTRATION' }
  L.tag = (parent, text, { x = 0, y = 0, anchor = 'end', size = 26, opaque = false } = {}) => {
    const svg = parent.tagName && parent.tagName.toLowerCase() === 'svg' ? parent : parent.ownerSVGElement ? parent : L.stageOf(parent)
    const g = L.svg('g', { opacity: 0, class: 'tag', 'data-own': 'tag' }, svg)
    const H = 40, PAD = 16, TR = 0.18
    const box = L.svg('rect', { y: y - H / 2, height: H, rx: H / 2, fill: C.ground, 'fill-opacity': opaque ? 1 : 0.85, stroke: C.chrome, 'stroke-width': 1.5, 'stroke-opacity': 0.25 }, g)
    const el = L.text(g, text, { x: 0, y: y + 0.36 * size, size, family: 'mono', weight: 500, fill: C.ink2, tracking: TR, upper: true, opacity: 1 })
    const P = { g, el, box, x0: x, x1: x, w: 0 }
    // the ink's width: JetBrains Mono's advance (0.6 em) a character, plus the tracking between them,
    // never after the last (the board's 271, 250 and 453 px); measured once the font is in
    const layout = (tl) => {
      const n = [...text].length
      const tw = tl - TR * size              // getComputedTextLength counts the tracking after the last glyph
      const w = tw + 2 * PAD
      const x0 = anchor === 'start' ? x : anchor === 'end' ? x - w : x - w / 2
      P.x0 = x0; P.x1 = x0 + w; P.w = w; P.tw = tw; P.n = n
      box.setAttribute('x', f2(x0)); box.setAttribute('width', f2(w))
      el.setAttribute('x', f2(x0 + PAD))
    }
    layout([...text].length * 0.78 * size)
    measureLater(el, layout)
    P.draw = ({ alpha = 1, dx = 0, dy = 0, scale = 1 } = {}) => {
      g.setAttribute('opacity', L.clamp(alpha).toFixed(3))
      const cx = P.x0 + P.w / 2
      g.setAttribute('transform', `translate(${f2(dx)} ${f2(dy)})` + (scale !== 1 ? ` translate(${f2(cx)} ${y}) scale(${scale.toFixed(4)}) translate(${f2(-cx)} ${-y})` : ''))
    }
    return P
  }

  // a row of chips, right-aligned to `right` (or left-aligned from `left`), `gap` px apart, laid out again
  // once the fonts are in (each chip's own width is measured late; a row placed from estimates drifts)
  L.chipRow = (parent, words, { right = 1800, left = null, centre = null, y = 87, gap = 12, size = 30, h = 54, pad = 14 } = {}) => {
    const chips = words.map((w) => L.chip(parent, w, { x: 0, y, size, h, pad, anchor: 'start' }))
    const layout = () => {
      const ws = chips.map((c) => c.el.getComputedTextLength() + 2 * pad)
      const total = ws.reduce((a, b) => a + b, 0) + gap * (chips.length - 1)
      let x = centre != null ? centre - total / 2 : left != null ? left : right - total
      chips.forEach((c, i) => { c.place(x); x += ws[i] + gap })
    }
    layout()
    L.afterFonts(layout)
    return { chips, layout, draw: (f) => chips.forEach((c, i) => c.draw(typeof f === 'function' ? f(i) : f)) }
  }

  /* ---------------------------------------------------------------- spelled labels */
  L.spell = (parent, text, { x = 0, y = 0, size = 36, family = 'Outfit', weight = 600, fill = C.ink, anchor = 'start' } = {}) => {
    const g = L.svg('g', { opacity: 0 }, parent)
    const el = L.svg('text', { x: 0, y: 0, 'text-anchor': anchor, fill, style: `font-family: '${family.replace(/'/g, '')}'; font-weight: ${weight}; font-size: ${size}px; white-space: pre;` }, g)
    // Noto Music sets its accidentals for a staff, low on the baseline: raised 0.3 em (the lab's still of
    // "A♯ is B♭" puts their tops near the cap height), and the text after them set back down (L.spellInto)
    L.spellInto(el, text, size)
    const S = {
      g, text: el,
      draw({ px = x, py = y, alpha = 1, scale = 1 } = {}) {
        g.setAttribute('opacity', L.clamp(alpha).toFixed(3))
        g.setAttribute('transform', `translate(${f2(px)} ${f2(py)}) scale(${scale.toFixed(4)})`)
      },
    }
    return S
  }

  /* ---------------------------------------------------------------- brackets, arrows, checks, guesses */
  L.bracket = (parent, { x1, x2, y, dir = 'up', tick = 10, color = C.chrome, width = 2, vertical = false } = {}) => {
    const g = L.svg('g', { opacity: 0 }, parent)
    const path = L.svg('path', { fill: 'none', stroke: color, 'stroke-width': width, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, g)
    const geo = { x1, x2, y }
    const B = {
      g, path,
      set(o) { Object.assign(geo, o) },
      color(c) { path.setAttribute('stroke', c) },
      draw(progress = 1, alpha = 1) {
        const u = L.clamp(progress)
        g.setAttribute('opacity', (u > 0 ? L.clamp(alpha) : 0).toFixed(3))
        const m = (geo.x1 + geo.x2) / 2, h = ((geo.x2 - geo.x1) / 2) * u
        const a = m - h, b = m + h, s = dir === 'up' ? -1 : 1
        const tk = tick * L.smooth(0.85, 1, u)
        const d = vertical
          ? `M${f2(geo.y - s * tk)} ${f2(a)} L${f2(geo.y)} ${f2(a)} L${f2(geo.y)} ${f2(b)} L${f2(geo.y - s * tk)} ${f2(b)}`
          : `M${f2(a)} ${f2(geo.y + s * tk)} L${f2(a)} ${f2(geo.y)} L${f2(b)} ${f2(geo.y)} L${f2(b)} ${f2(geo.y + s * tk)}`
        path.setAttribute('d', d)
      },
    }
    return B
  }

  L.arrow = (parent, { x1 = 0, y1 = 0, x2 = 0, y2 = 0, via = null, color = C.ink, width = 3, head = 12, opacity = 1 } = {}) => {
    const g = L.svg('g', { opacity: 0 }, parent)
    const shaft = L.svg('path', { fill: 'none', stroke: color, 'stroke-width': width, 'stroke-linecap': 'round', 'stroke-opacity': opacity }, g)
    const tip = L.svg('path', { fill: 'none', stroke: color, 'stroke-width': width, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-opacity': opacity }, g)
    const geo = { x1, y1, x2, y2, via }
    const at = (u) => {
      if (!geo.via) return [L.lerp(geo.x1, geo.x2, u), L.lerp(geo.y1, geo.y2, u)]
      const v = 1 - u, q = geo.via
      return [v * v * geo.x1 + 2 * u * v * q[0] + u * u * geo.x2, v * v * geo.y1 + 2 * u * v * q[1] + u * u * geo.y2]
    }
    const A = {
      g, shaft, tip, at,
      set(o) { Object.assign(geo, o) },
      draw(progress = 1, alpha = 1) {
        const u = L.clamp(progress)
        if (u <= 0.001 || alpha <= 0.004) { g.setAttribute('opacity', '0'); return }
        g.setAttribute('opacity', L.clamp(alpha).toFixed(3))
        const n = geo.via ? 24 : 1
        let d = ''
        for (let i = 0; i <= n; i++) { const p = at((u * i) / n); d += (i ? 'L' : 'M') + f2(p[0]) + ' ' + f2(p[1]) }
        shaft.setAttribute('d', d)
        if (head > 0) {
          const e = at(u), e0 = at(Math.max(0, u - 0.02))
          const ang = Math.atan2(e[1] - e0[1], e[0] - e0[0])
          const hx = (k) => e[0] - head * Math.cos(ang + k), hy = (k) => e[1] - head * Math.sin(ang + k)
          tip.setAttribute('d', `M${f2(hx(0.5))} ${f2(hy(0.5))} L${f2(e[0])} ${f2(e[1])} L${f2(hx(-0.5))} ${f2(hy(-0.5))}`)
        } else tip.removeAttribute('d')
      },
    }
    return A
  }
  L.leader = (parent, o = {}) => L.arrow(parent, { color: C.chrome, width: 1.5, head: 0, ...o })

  L.check = (parent, { x = 0, y = 0, size = 22, color = C.ink, width = 4 } = {}) => {
    const g = L.svg('g', { opacity: 0, transform: `translate(${x} ${y})` }, parent)
    const k = size / 22
    const p = L.svg('path', { d: `M${-11 * k} ${1 * k} L${-3 * k} ${9 * k} L${12 * k} ${-9 * k}`, fill: 'none', stroke: color, 'stroke-width': width, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', pathLength: 1, 'stroke-dasharray': '1 1', 'stroke-dashoffset': 1 }, g)
    return {
      g, path: p,
      draw(progress = 1, alpha = 1, scale = 1) {
        g.setAttribute('opacity', (progress > 0 ? L.clamp(alpha) : 0).toFixed(3))
        p.setAttribute('stroke-dashoffset', (1 - L.clamp(progress)).toFixed(4))
        if (scale !== 1) p.setAttribute('transform', `scale(${scale.toFixed(4)})`)
        else p.removeAttribute('transform')
      },
    }
  }

  L.GUESS = { stroke: C.ink2, width: 3, dash: '10 8', beadDash: '7 6', q: 64 }
  L.guess = (parent, { d = null, points = null, q = null, head = 0 } = {}) => {
    const id = L.uid('guess')
    const g = L.svg('g', { opacity: 0, class: 'guess', 'data-own': 'guess' }, parent)
    const path = d || (points || []).map((p, i) => (i ? 'L' : 'M') + f2(p[0]) + ' ' + f2(p[1])).join(' ')
    const defs = L.svg('defs', {}, g)
    const mask = L.svg('mask', { id, maskUnits: 'userSpaceOnUse', x: -4000, y: -4000, width: 10000, height: 10000 }, defs)
    const reveal = L.svg('path', { d: path, fill: 'none', stroke: '#fff', 'stroke-width': 14, 'stroke-linecap': 'round', pathLength: 1, 'stroke-dasharray': '1 1', 'stroke-dashoffset': 1 }, mask)
    const line = L.svg('path', { d: path, fill: 'none', stroke: L.GUESS.stroke, 'stroke-width': L.GUESS.width, 'stroke-dasharray': L.GUESS.dash, mask: `url(#${id})` }, g)
    let tip = null
    if (head > 0 && points && points.length > 1) {
      const a = points[points.length - 2], b = points[points.length - 1]
      const ang = Math.atan2(b[1] - a[1], b[0] - a[0])
      const hx = (k) => b[0] - head * Math.cos(ang + k), hy = (k) => b[1] - head * Math.sin(ang + k)
      tip = L.svg('path', { d: `M${f2(hx(0.5))} ${f2(hy(0.5))} L${f2(b[0])} ${f2(b[1])} L${f2(hx(-0.5))} ${f2(hy(-0.5))}`, fill: 'none', stroke: L.GUESS.stroke, 'stroke-width': L.GUESS.width, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: 0 }, g)
    }
    const qEl = q ? L.text(g, '?', { x: q.x, y: q.y, size: q.size || L.GUESS.q, fill: L.GUESS.stroke, anchor: q.anchor || 'start', opacity: 0 }) : null
    return {
      g, path: line, qEl,
      draw(progress = 1, alpha = 1, qAlpha = null, qScale = 1) {
        const u = L.clamp(progress)
        g.setAttribute('opacity', L.clamp(alpha).toFixed(3))
        reveal.setAttribute('stroke-dashoffset', (1 - u).toFixed(4))
        if (tip) tip.setAttribute('opacity', u >= 0.98 ? '1' : '0')
        if (qEl) L.place(qEl, { a: qAlpha == null ? (u >= 1 ? 1 : 0) : qAlpha, scale: qScale, ox: q.x, oy: q.y })
      },
    }
  }

  L.underline = (parent, { x1 = 0, x2 = 0, y = 0, color = C.chrome, width = 2 } = {}) => {
    const r = L.svg('rect', { x: x1, y: y - width / 2, height: width, width: 0, fill: color, opacity: 0 }, parent)
    return {
      g: r,
      draw(progress = 1, alpha = 1) {
        r.setAttribute('width', f2((x2 - x1) * L.clamp(progress)))
        r.setAttribute('opacity', (progress > 0 ? L.clamp(alpha) : 0).toFixed(3))
      },
    }
  }

  // The app's icons (learn/05.html's inline symbol set; 24 x 24, stroked)
  const ICONS = {
    leaf: ['M12 21c-4.4-2.2-7-5.6-7-9.6C5 7 8.5 4 12 3c3.5 1 7 4 7 8.4 0 4-2.6 7.4-7 9.6z', 'M12 8v13'],
    halt: ['M8.6 3.5h6.8l5.1 5.1v6.8l-5.1 5.1H8.6l-5.1-5.1V8.6z', 'M8.5 12h7'],
  }
  L.icon = (parent, name, { x = 0, y = 0, size = 36, color = C.ink, width = 1.8 } = {}) => {
    const k = size / 24
    const g = L.svg('g', { opacity: 0, transform: `translate(${x} ${y}) scale(${k.toFixed(4)})` }, parent)
    for (const d of ICONS[name] || []) L.svg('path', { d, fill: 'none', stroke: color, 'stroke-width': width, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, g)
    return g
  }
})()
