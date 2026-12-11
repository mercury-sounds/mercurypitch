/* Find Your Pitch, Lesson 7 kit: type and marks. Lesson 6's marks.js with the same names and signatures; what
   Lesson 7 changed is marked "Lesson 7" in the code:
     L.place, and every pill, chip, tag, bracket, arrow and check: a thing at alpha 0 is out of the paint (L.show,
                       KIT-HYGIENE 11)
     data-plate        a pill, a chip and a term's chip carry their own ground: their type is plated for
                       tools/clearance.mjs, as the board plates it (HANDOFFS § Shared formulas, Plates)
     L.PLATE           { pad: 4, a: 0.80, feather: 12 }: a plate is its label's ink box plus 4 px, the room's ground
                       at 80 %, and past that pad an edge feathered to nothing over 12 px (LEAD-ANSWERS 151, item 5,
                       and 158, item 4: the hatch reads as passing behind it, not as cut, and no slab)
     L.plate(parent, str, opts)   an L.label on its plate ("never the whole range"); opts.feather (px) overrides
     label.draw({ ..., ox, oy })  a scale about any point (a label pulsing with the mark it names); the left
                       baseline still by default
     label.parts([...]) -> lit((i) => 0..1)   KIT-HYGIENE 8: one text's parts as tspans, each ink-2 until it is said
                       (L.parts(el, parts) is the same for any text element)
     L.pill(...).draw({ ..., fill, outline, textA })   the feel capsules (80 high, 48 px type, pad 36): `outline`
                       0..1 draws the outline round, `fill` 0..1 fills it as a chip (chrome 18 %), textA its text's
                       alpha (a capsule's outline draws in the 0.2 s before its word)
     L.termChip(hud, { x0, y0, x1, y1, lines })   a term's chip of two lines (1i's "comfortable middle:" by Merc,
                       8h's left of the gauge): a panel with a 1.5 px outline, radius 12, its lines ink-2 until said
     L.para(parent, lines, { x, y, pitch, size, family, weight, fill, anchor, own = 'para' })   moved here from
                       turn.js; KIT-HYGIENE 1: one data-own unit by default; KIT-HYGIENE 8: a line given as an
                       array of parts lights part by part, draw({ a, dy, lit: (i), lineA: (i), parts: (i, j) })
     L.hatchD(x0, y0, x1, y1, gap = 8, draw = 1)   the path of a 45 degree hatch over a box (lines `gap` px apart),
                       anchored to the box's top left corner so it moves with the box; draw 0..1 draws it on
   The rest of this header is Lesson 6's.

   Find Your Pitch, Lesson 6 kit: type and marks. window.L, after motion.js. Lesson 5's marks.js with the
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
                       leaving up fast: L.label's float: true, the kicker). Lesson 7's kit pass: composited,
                       with a 0.01 degree turn, only while it moves; out of compositing at rest (seek order)
     L.chapterCard(hud, { num, title, baseline = 480, tIn, tOut, numSize = 250, titleSize = 140 }) -> { g, draw(t) }
                       Lesson 1's act card, never wider than 1680 px (a long title scales down to fit,
                       breathing included: card.fit()): the numeral ("01"; none for null) in aqua, Instrument Serif
                       italic, beside the title in chrome serif italic, centred on x 960. Lesson 6: all five
                       numbered cards at one size, numeral 250 px and title 140 px (the defaults), and
                       "Sing it" with no numeral at titleSize 170 (HANDOFFS § Carried, Chapter cards);
                       in from tIn (0.85 s, expo.out, rising 40 px; its alpha linear over 0.35 s, the kit
                       pass: an eased 0.35 s fade was 95 % in by 0.22 s, a fade under 0.3 s, LEAD-ANSWERS 116
                       and 121), breathing 1 to 1.03 until tOut, out up fast from tOut (0.38 s, power3.in).
                       Lesson 7's kit pass: uncomposited, its type laid out again each frame (seek order 0 px);
                       the knockout, S4's way (LEAD-ANSWERS 148, 161): card.knock({ x0, x1, y0, y1 }, k = alpha)
                       -> the factor for a thing under the card (0 where it crosses the ink, a 6 px soft edge,
                       riding the card's transform), card.knockEl(el, k) the same by the element's own box,
                       card.cutSide(el, x, top, k) cuts a vertical stroke round the ink, card.inkBoxes(), alpha()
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
    if (!measureCtx) {
      measureCtx = document.createElement('canvas').getContext('2d')
      // Lesson 7: the canvas's default kerning skips pairs across a space ("Singer A" read 1 px wider than the SVG
      // text sets it, and than the board measures it); 'normal' kerns as the page's text does
      if ('fontKerning' in measureCtx) measureCtx.fontKerning = 'normal'
    }
    let x = 0, left = 0, right = 0, top = 0, bot = 0, prevPart = ''
    for (const part of String(str).split(/([♯♭])/)) {
      if (!part) continue
      const acc = part === '♯' || part === '♭'
      const sz = acc ? size * L.ACC.size : size
      // Lesson 7: measured at 8 times the size and divided: the canvas gives a string's ink box in whole pixels, so
      // at its own size an ink edge read up to 1 px outside the glyphs (the board's "push" stands 12.7 px over the
      // gauge's bar by its font file, and read 12.0 here); at 8 times it is within an eighth of a pixel
      // (not Inter: it is set at its optical size, and the canvas would pick the size's own at 8 times)
      const K = family === 'inter' && !acc ? 1 : 8
      measureCtx.font = acc ? `400 ${sz * K}px ${L.FONT.music}` : fontCss(sz * K, family, weight)
      if ('letterSpacing' in measureCtx) measureCtx.letterSpacing = tracking ? `${tracking * size * K}px` : '0px'
      const mk = measureCtx.measureText(part)
      const m = { width: mk.width / K, actualBoundingBoxLeft: mk.actualBoundingBoxLeft / K, actualBoundingBoxRight: mk.actualBoundingBoxRight / K, actualBoundingBoxAscent: mk.actualBoundingBoxAscent / K, actualBoundingBoxDescent: mk.actualBoundingBoxDescent / K }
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
    L.show(el, a)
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
    Object.assign(div.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px', pointerEvents: 'none', willChange: 'auto', transformOrigin: origin, opacity: '0' })
    const svg = L.stage(div)
    let lastKq = null
    const F = {
      div, svg, g: svg,
      // opacity and a translate (and a scale about `origin`), as a CSS transform on the layer.
      // Lesson 7's kit pass (LEAD-ANSWERS 175; group E's settle(), s12-recap and s13-next): a composited pure translate
      // bakes its fraction into the raster when the layer is first drawn mid-move, so a frame differed with the frames
      // rendered before it (up to 25,053 px, 125 levels). While it moves the layer is composited with a 0.01 degree
      // turn added (seek-safe, at sub-pixel positions); at rest (no offset) it leaves compositing, a scale alone
      // included (a scaled composited layer also differed with seek history)
      place({ a = 1, dx = 0, dy = 0, scale = 1 } = {}) {
        div.style.opacity = L.clamp(a).toFixed(3)
        const sc = Math.abs(scale - 1) > 1e-4 ? `scale(${scale.toFixed(4)})` : ''
        if (Math.abs(dx) >= 5e-4 || Math.abs(dy) >= 5e-4) {
          div.style.willChange = 'transform, opacity'
          div.style.transform = `translate3d(${dx.toFixed(3)}px, ${dy.toFixed(3)}px, 0px)` + (sc ? ' ' + sc : '') + ' rotate(0.01deg)'
        } else {
          div.style.willChange = 'auto'
          div.style.transform = sc || 'none'
        }
        // and its type laid out again whenever the scale changes (the card's and L.typeLayer's way): Chrome keeps SVG
        // type at the scale it was laid out at while only an ancestor's CSS scale changes, so a pulse's frame differed
        // with the frames rendered before it (S7 12.7: 341 px; S11 105.5 and 109.3: 1453 and 2939 px, the kit pass)
        const kq = sc ? (Math.round(scale * 1e5) * 1e-8).toFixed(8) : null
        if (kq !== lastKq) {
          lastKq = kq
          for (const el of svg.querySelectorAll('text')) { if (kq) el.setAttribute('dx', kq); else el.removeAttribute('dx') }
        }
      },
    }
    return F
  }

  L.PLATE = { pad: 4, a: 0.80, feather: 12 }
  L.plate = (parent, str, opts = {}) => L.label(parent, str, { plate: L.PLATE.pad, feather: L.PLATE.feather, ...opts })
  // KIT-HYGIENE 8: one text's parts as tspans, lit one by one from ink-2 to ink as they are said
  L.parts = (el, parts, { from = C.ink2, to = C.ink } = {}) => {
    el.textContent = ''
    const spans = parts.map((p) => { const sp = L.svg('tspan', { fill: from, 'data-layout-allow-overlap': el.hasAttribute('data-layout-allow-overlap') ? '' : null }, el); sp.textContent = p; return sp })
    const lit = (f) => spans.forEach((sp, i) => sp.setAttribute('fill', L.mixHex(from, to, L.clamp(typeof f === 'function' ? f(i) : f[i] ?? 0))))
    lit.spans = spans
    return lit
  }
  L.label = (parent, str, opts = {}) => {
    // Lesson 6: float: true draws it in its own composited layer (L.floatStage): a label that leaves up fast or
    // drifts. Its draw moves the layer; a pulse is still about its left baseline
    if (opts.float) {
      const F = L.floatStage(parent, { origin: `${opts.x || 0}px ${opts.y || 0}px` })
      const lab = L.label(F.g, str, { ...opts, float: false, opacity: 1 })
      lab.draw({ a: 1 })                                   // the type itself shown; the layer carries alpha and moves
      lab.layer = F
      lab.draw = ({ a = 1, dx = 0, dy = 0, scale = 1, ox = null, oy = null } = {}) => {
        F.div.style.transformOrigin = `${(ox ?? lab.left()).toFixed(2)}px ${(oy ?? (opts.y || 0)).toFixed(2)}px`
        F.place({ a, dx, dy, scale })
        L.showDiv(F.div, a)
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
      backR = L.svg('rect', { fill: C.ground, 'fill-opacity': opts.plateA ?? L.PLATE.a }, backG)
      host = backG
      const pad = opts.plate
      // Lesson 7 (LEAD-ANSWERS 151, item 5): L.plate's edge feathered past its pad, `fe` px from full to nothing
      // (smoothstep): across in the fill's own gradient, up and down in rows. Lesson 7's kit pass (LEAD-ANSWERS 165,
      // 168): the rows were a mask's gradient, and a mask keeps raster from earlier frames where part of the plate is
      // painted again (S5's last frame differed by 2 levels over 1989 px with the frames before it). Now the up-and-down
      // ramp is rows of the fill at the ramp's alpha, a quarter unit each, crisp-edged so each pixel row takes the
      // one row its centre falls in: no mask, the same ramp sampled within 1/8 unit
      const fe = opts.feather || 0
      let fx = null, fy = null
      if (fe > 0) {
        const id = L.uid('plate'), defs = L.svg('defs', {}, backG)
        const ramp = [[0, 0], [0.25, 0.156], [0.5, 0.5], [0.75, 0.844], [1, 1]]
        const grad = (gid, color, a) => {
          const gr = L.svg('linearGradient', { id: gid, gradientUnits: 'userSpaceOnUse', x1: 0, y1: 0, x2: 0, y2: 0 }, defs)
          const st = Array.from({ length: 2 * ramp.length }, () => L.svg('stop', { 'stop-color': color }, gr))
          return { gr, set(p0, p1) {
            const len = Math.max(1e-3, p1 - p0), k = Math.min(0.5, fe / len)
            ramp.forEach(([o, v], i) => { st[i].setAttribute('offset', (o * k).toFixed(5)); st[i].setAttribute('stop-opacity', (a * v).toFixed(4)) })
            ramp.forEach(([o, v], i) => { st[ramp.length + i].setAttribute('offset', (1 - (1 - o) * k).toFixed(5)); st[ramp.length + i].setAttribute('stop-opacity', (a * (1 - v)).toFixed(4)) })
          } }
        }
        fx = grad(id + '-x', C.ground, opts.plateA ?? L.PLATE.a)
        backR.setAttribute('fill', `url(#${id}-x)`); backR.removeAttribute('fill-opacity'); backR.setAttribute('shape-rendering', 'crispEdges')
        const rowsG = L.svg('g', { fill: `url(#${id}-x)`, 'shape-rendering': 'crispEdges' }, backG)
        backG.insertBefore(rowsG, backR)
        const at = (o) => { for (let i = 1; i < ramp.length; i++) if (o <= ramp[i][0]) return ramp[i - 1][1] + (ramp[i][1] - ramp[i - 1][1]) * (o - ramp[i - 1][0]) / (ramp[i][0] - ramp[i - 1][0]); return 1 }
        fy = { set(by, bh) {
          while (rowsG.firstChild) rowsG.removeChild(rowsG.firstChild)
          const r = Math.min(0.5, fe / Math.max(1e-3, bh)) * bh, n = Math.max(1, Math.ceil(4 * r)), h = r / n
          const q = (v) => Math.round(v * 100) / 100                      // the rows abut exactly at 0.01 unit
          for (let j = 0; j < n; j++) {
            const v = at((j + 0.5) / n).toFixed(4)
            const t0 = q(by + j * h), t1 = q(by + (j + 1) * h), b0 = q(by + bh - (j + 1) * h), b1 = q(by + bh - j * h)
            L.svg('rect', { y: t0.toFixed(2), height: (t1 - t0).toFixed(2), 'fill-opacity': v }, rowsG)
            L.svg('rect', { y: b0.toFixed(2), height: (b1 - b0).toFixed(2), 'fill-opacity': v }, rowsG)
          }
          return [q(by + r), q(by + bh - r)]
        }, rows: rowsG }
      }
      const lay = () => {
        const m = L.measure(str, { size: opts.size || 36, family: opts.family || 'outfit', weight: opts.weight || 600 })
        const x0 = (opts.x || 0) - ((opts.anchor || 'start') === 'end' ? m.adv : (opts.anchor || 'start') === 'middle' ? m.adv / 2 : 0)
        const bx = x0 + m.left - pad - fe, bw = m.right - m.left + 2 * (pad + fe), by = (opts.y || 0) - m.top - pad - fe, bh = m.top + m.bot + 2 * (pad + fe)
        backR.setAttribute('x', f2(bx)); backR.setAttribute('width', f2(bw))
        backR.setAttribute('y', f2(by)); backR.setAttribute('height', f2(bh))
        if (fx) {
          fx.gr.setAttribute('x1', f2(bx)); fx.gr.setAttribute('x2', f2(bx + bw)); fx.set(bx, bx + bw)
          const [m0, m1] = fy.set(by, bh)
          // the rows run 2 units past each end, where the fill's gradient is already 0, so their crisp ends cut nothing
          for (const el of [...fy.rows.children, backR]) { el.setAttribute('x', f2(bx - 2)); el.setAttribute('width', f2(bw + 4)) }
          backR.setAttribute('y', m0.toFixed(2)); backR.setAttribute('height', Math.max(0, m1 - m0).toFixed(2))
        }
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
      draw({ a = 1, dx = 0, dy = 0, scale = 1, ox = null, oy = null } = {}) { L.place(backG || el, { a, dx, dy, scale, ox: ox ?? left(), oy: oy ?? y }) },
      parts(ps, o) { return L.parts(el, ps, o) },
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
        L.showDiv(F.div, a)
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
    // Lesson 7's kit pass (LEAD-ANSWERS 157, 161, 173, 175): no compositing hint. With `will-change: transform` a frame
    // mid-card differed by up to 29,097 px with the frames rendered before it (the layer's raster kept the scale and
    // phase it was first drawn at), and E's 0.01 degree turn does not help a scaled layer (27,473 px). Uncomposited,
    // and its type laid out again each frame (draw: a dx that names the scale, as L.typeLayer does), every card is
    // 0 px by any seek order. Its title steps by whole pixels in the same frames as the composited card did.
    Object.assign(wrap.style, { position: 'absolute', left: '0', top: '0', width: '1920px', height: '1080px', pointerEvents: 'none', transformOrigin: `960px ${baseline - 60}px` })
    const svg = L.stage(wrap)
    const id = L.uid('card')
    const g = L.svg('g', { opacity: 0, class: 'chapter-card' }, svg)
    const defs = L.svg('defs', {}, g)
    const grad = L.svg('linearGradient', { id: id + '-chrome', gradientUnits: 'userSpaceOnUse', x1: 0, x2: 0, y1: baseline - 130, y2: baseline + 10 }, defs)
    ;[[0, '#ffffff'], [0.3, '#dce3eb'], [0.58, '#a6b1bd'], [0.78, '#e6edf3'], [1, '#b6c0cb']].forEach(([o, c]) => L.svg('stop', { offset: o, 'stop-color': c }, grad))
    const inner = L.svg('g', {}, g)
    const numEl = num == null ? null : L.text(inner, String(num).padStart(2, '0'), { x: 0, y: baseline, size: numSize, family: 'serif', fill: C.aqua, opacity: 1 })
    const tSize = num == null && titleSize === 140 ? 170 : titleSize
    const titleEl = L.text(inner, title, { x: 0, y: baseline, size: tSize, family: 'serif', fill: `url(#${id}-chrome)`, opacity: 1 })
    titleEl.setAttribute('data-layout-allow-overlap', '')
    const GAP = 44, MAXW = 1680, BREATH = 1.03
    let fit = 1                                   // a long title is scaled down so the card, breathing to 1.03, stays within 1680 px
    let ink = []                                  // the numeral's and the title's ink boxes as laid out (frame px, before the transform)
    const cur = { a: 0, dy: 40, s: 1 }            // the card's alpha and transform as last drawn
    const OY = baseline - 60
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
      ink = [[numEl, numSize], [titleEl, tSize]].filter(([el]) => el).map(([el, size]) => {
        const m = L.measure(el.textContent, { size, family: 'serif' }), x = parseFloat(el.getAttribute('x')) || 0
        return { x0: x + m.left, x1: x + m.right, y0: baseline - m.top, y1: baseline + m.bot }
      })
    }
    L.afterFonts(layout)
    const card = {
      g, numEl, titleEl, fit: () => fit,
      // Lesson 7's kit pass (LEAD-ANSWERS 148, 161): the card's knockout, S4's way, one option for every card. What
      // crosses the title's ink goes to 0, only the crossing part, with a SOFT px edge, moving with the card's
      // transform. A scene gives each thing that stands under the card the factor knock(box, k), k the knockout's
      // amount (by default the card's alpha; a scene that hides from the cut passes its own, 157 item 2)
      SOFT: 6,
      alpha: () => cur.a,
      // the ink boxes in frame px at the card's current rise, breath and exit
      inkBoxes: () => ink.map((b) => ({ x0: 960 + (b.x0 - 960) * cur.s, x1: 960 + (b.x1 - 960) * cur.s, y0: OY + (b.y0 - OY) * cur.s + cur.dy, y1: OY + (b.y1 - OY) * cur.s + cur.dy })),
      // a box { x0, x1, y0, y1 } (frame px; a line has y0 = y1): 1 - k (1 - d / SOFT), d its distance to the ink
      knock(e, k = cur.a) {
        if (!(k > 0)) return 1
        let v = 1
        for (const b of card.inkBoxes()) v = Math.min(v, 1 - k * (1 - L.clamp(Math.max(b.x0 - e.x1, e.x0 - b.x1, b.y0 - e.y1, e.y0 - b.y1) / card.SOFT)))
        return v
      },
      // an element under the card, by its own box on screen: its opacity attribute times knock (the scene sets the
      // element's opacity each frame before this)
      knockEl(el, k = cur.a) {
        if (!(k > 0.002) || !el || el.getAttribute('visibility') === 'hidden') return 1
        const r = el.getBoundingClientRect(), R = layerEl.getBoundingClientRect(), q = R.width / 1920 || 1
        const v = card.knock({ x0: (r.left - R.left) / q, x1: (r.right - R.left) / q, y0: (r.top - R.top) / q, y1: (r.bottom - R.top) / q }, k)
        if (v < 1) L.show(el, Number(el.getAttribute('opacity') ?? 1) * v)
        return v
      },
      // a vertical stroke at x from `top` down (a column's side): cut where it crosses the ink, with 1 px kept clear
      cutSide(el, x, top, k = cur.a) {
        const c = k > 0.002 ? card.inkBoxes().find((b) => b.x0 < x && b.x1 > x) : null
        if (c) {
          const a0 = Math.max(0, c.y0 - 1 - top), gap = Math.max(0, c.y1 + 1 - Math.max(top, c.y0 - 1))
          el.setAttribute('stroke-dasharray', `${a0.toFixed(2)} ${gap.toFixed(2)} 2000`)
        } else el.removeAttribute('stroke-dasharray')
      },
      draw(t) {
        const inU = L.prog(t, tIn, 0.85, 'expo.out')
        // the kit pass (LEAD-ANSWERS 116, 121): the title's fade in is linear over 0.35 s (power2.out reached 95 % in
        // 0.22 s, a fade under 0.3 s, which the series draws linear)
        const a = L.prog(t, tIn, 0.35, 'none') * (1 - L.prog(t, tOut, 0.38, 'power3.in'))
        const dy = 40 * (1 - inU) - 90 * L.prog(t, tOut, 0.38, 'power3.in')
        const s = fit * (1 + (BREATH - 1) * L.prog(t, tIn, Math.max(0.01, tOut - tIn), 'sine.inOut'))
        L.show(g, a)
        cur.a = a; cur.dy = +dy.toFixed(3); cur.s = +s.toFixed(5)
        wrap.style.transform = `translate(0px, ${dy.toFixed(3)}px) scale(${s.toFixed(5)})`
        // laid out again whenever the scale changes (uncomposited, Chrome sets SVG type at the scale it was laid out at)
        const kq = (Math.round(s * 1e5) * 1e-8).toFixed(8)
        for (const el of [numEl, titleEl]) if (el && el.getAttribute('dx') !== kq) el.setAttribute('dx', kq)
      },
    }
    return card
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
        L.show(g, a)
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
    const g = L.svg('g', { opacity: 0, class: 'pill', 'data-own': 'pill', 'data-plate': '' }, svg)            // data-own: one unit for tools/clearance.mjs
    const SW = 2
    const box = L.svg('rect', { fill: C.ground, 'fill-opacity': 0.7, stroke: C.chrome, 'stroke-width': SW, 'stroke-opacity': 0.7, pathLength: 1 }, g)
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
    // Lesson 7: fill 0..1 (a feel capsule filled as a chip: chrome 18 %), outline 0..1 (its outline drawn round),
    // textA (its text's alpha: an outline may stand before its word)
    P.draw = ({ alpha = 1, scale = 1, check: ck = 0, dx = 0, dy = 0, dim = 0, lit = 0, fill = 0, outline = 1, textA = 1 } = {}) => {
      L.show(g, alpha)
      const cx = P.x0 + P.w / 2
      g.setAttribute('transform', `translate(${f2(dx)} ${f2(dy)}) translate(${f2(cx)} ${y}) scale(${scale.toFixed(4)}) translate(${f2(-cx)} ${-y})`)
      const lt = L.clamp(lit)
      box.setAttribute('stroke', lt > 0 ? L.mixHex(C.chrome, C.ink, lt) : C.chrome)
      const fl = L.clamp(fill)
      box.setAttribute('fill', fl > 0 ? L.mixHex(C.ground, C.chrome, 0.18 * fl) : lt > 0 ? L.mixHex(C.ground, C.chrome, 0.1 * lt) : C.ground)
      box.setAttribute('fill-opacity', (0.7 + 0.3 * fl).toFixed(3))
      if (outline < 1) box.setAttribute('stroke-dasharray', `${L.clamp(outline).toFixed(4)} 1`)
      else box.removeAttribute('stroke-dasharray')
      el.setAttribute('opacity', L.clamp(textA).toFixed(3))
      box.setAttribute('stroke-opacity', ((0.7 + 0.3 * lt) * (1 - 0.6 * dim)).toFixed(3))
      const cxk = Number(chk.g.getAttribute('data-x'))
      chk.g.setAttribute('transform', `translate(${f2(cxk)} ${y})`)
      chk.draw(ck, ck > 0 ? 1 : 0)
    }
    return P
  }

  L.chip = (parent, text, { x = 0, y = 0, size = 30, h = 54, pad = 14, anchor = 'start', x1 = null, family = 'outfit', weight = 600 } = {}) => {
    const svg = parent.tagName && parent.tagName.toLowerCase() === 'svg' ? parent : parent.ownerSVGElement ? parent : L.stageOf(parent)
    const g = L.svg('g', { opacity: 0, class: 'chip', 'data-own': 'chip', 'data-plate': '' }, svg)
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
      L.show(g, alpha)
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
      L.show(g, alpha)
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
        L.show(g, u > 0 ? alpha : 0)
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
        if (u <= 0.001 || alpha <= 0.004) { L.show(g, 0); return }
        L.show(g, alpha)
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
        L.show(g, progress > 0 ? alpha : 0)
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
        L.show(g, alpha)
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
        L.show(r, progress > 0 ? alpha : 0)
      },
    }
  }

  // Several lines of one text, one object with its own leading. Lesson 7 (KIT-HYGIENE 1): its group is one data-own
  // unit by default (own: null leaves it out), so tools/clearance.mjs never pairs a block's lines with each other
  // when they land apart; (KIT-HYGIENE 8) a line given as an array is that line's parts, each lit from ink-2 as it
  // is said: draw({ parts: (i, j) => 0..1 }). anchor 'middle' centres each line on x
  L.para = (parent, lines, { x = 0, y = 0, pitch = 34, size = 30, family = 'outfit', weight = 600, fill = C.ink, anchor = 'start', own = 'para' } = {}) => {
    const svg = parent.tagName && parent.tagName.toLowerCase() === 'svg' ? parent : parent.ownerSVGElement ? parent : L.stageOf(parent)
    const g = L.svg('g', { class: 'para', opacity: 0, 'data-own': own || null }, svg)
    // one text's own leading (the board's own text), so its lines' em boxes may meet: marked as layered
    const els = lines.map((ln, i) => L.text(g, Array.isArray(ln) ? ln.join('') : ln, { x, y: y + pitch * i, size, family, weight, fill, anchor, opacity: 1, overlap: true }))
    const lits = lines.map((ln, i) => (Array.isArray(ln) ? L.parts(els[i], ln, { to: fill }) : null))
    return {
      g, els, x, y, pitch, size, lines,
      draw({ a = 1, dy = 0, lit = null, lineA = null, parts = null } = {}) {
        L.show(g, a)
        g.setAttribute('transform', dy ? `translate(0 ${f2(dy)})` : '')
        els.forEach((el, i) => {
          if (lits[i]) lits[i]((j) => (parts ? parts(i, j) : 1))
          else if (lit) el.setAttribute('fill', L.mixHex(C.ink2, fill, L.clamp(lit(i))))
          el.setAttribute('opacity', L.clamp(lineA ? lineA(i) : 1).toFixed(3))
        })
      },
    }
  }

  // Lesson 7: a 45 degree hatch over a box, as one path: lines `gap` px apart (measured across them), rising to the
  // right, anchored to the box's top left corner, each cut to the box (no clip, no pattern: crisp at any scale, and
  // nothing for Chromium to cache). Stroke it 1 screen px wide in chrome at 30 % (STORYBOARD § Codes)
  L.hatchD = (x0, y0, x1, y1, gap = 8, draw = 1) => {
    const w = x1 - x0, h = y1 - y0, step = gap * Math.SQRT2
    if (!(w > 0.5 && h > 0.5)) return ''
    let d = ''
    // a line x + y = c (in the box's own coordinates), c from step to w + h; `draw` 0..1 draws them on from the top left
    for (let c = step; c < (w + h) * L.clamp(draw); c += step) {
      const xa = Math.max(0, c - h), ya = c - xa, xb = Math.min(w, c), yb = c - xb
      d += `M${f2(x0 + xa)} ${f2(y0 + ya)}L${f2(x0 + xb)} ${f2(y0 + yb)}`
    }
    return d
  }

  // Lesson 7: a term's chip (HANDOFFS § The cold open, "The chip by Merc"; § Chapter 4, "The chip left of the gauge"):
  // a panel with a 1.5 px outline stroked outside its box, radius 12, and its lines at ink-2 until each is said
  //   lines [{ text | parts: [...], x, y, size }]; draw({ a, lit: (i) => 0..1 | (i, j) => 0..1 for a line's parts, dy })
  L.termChip = (hud, { x0, y0, x1, y1, lines = [], r = 12, sw = 1.5 } = {}) => {
    const svg = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : hud.ownerSVGElement ? hud : L.stageOf(hud)
    const g = L.svg('g', { class: 'term-chip', opacity: 0, 'data-own': 'chip', 'data-plate': '' }, svg)
    const box = L.svg('rect', { fill: C.ground, 'fill-opacity': 0.85, stroke: C.chrome, 'stroke-width': sw, 'stroke-opacity': 0.6 }, g)
    outlineRect(box, x0, y0, x1 - x0, y1 - y0, sw, r)
    const els = lines.map((ln) => {
      const el = L.text(g, ln.parts ? ln.parts.join('') : ln.text, { x: ln.x, y: ln.y, size: ln.size, weight: ln.weight || 600, fill: C.ink2, opacity: 1, overlap: true })
      return { el, lit: ln.parts ? L.parts(el, ln.parts) : null }
    })
    return {
      g, box, els: els.map((e) => e.el),
      draw({ a = 1, lit = null, dy = 0, scale = 1 } = {}) {
        L.show(g, a)
        const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2
        g.setAttribute('transform', `translate(0 ${f2(dy)})` + (Math.abs(scale - 1) > 1e-4 ? ` translate(${cx} ${cy}) scale(${scale.toFixed(4)}) translate(${-cx} ${-cy})` : ''))
        els.forEach((e, i) => {
          if (e.lit) e.lit((j) => (lit ? lit(i, j) : 0))
          else e.el.setAttribute('fill', L.mixHex(C.ink2, C.ink, L.clamp(lit ? lit(i) : 0)))
        })
      },
    }
  }

  // Lesson 7, for the kit's lab pages only (lab/kit-src/probe.mjs): L.B tags elements with a board item's name and
  // how to measure them ('type', 'geo', 'outer', 'c', 'mean'; each: several board items of one name, one element
  // each, in order); L.labNote is a lab's note line (mono 20 at y 1060, which the clearance tool leaves out)
  L.B = (els, name, kind = 'geo', each = false) => {
    for (const el of [].concat(els)) { if (!el) continue; el.setAttribute('data-b', name); el.setAttribute('data-bk', kind); if (each) el.setAttribute('data-beach', '') }
  }
  L.labNote = (hud) => L.text(hud, '', { x: 24, y: 1060, size: 20, family: 'mono', weight: 500, fill: C.ink2, opacity: 1 })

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
