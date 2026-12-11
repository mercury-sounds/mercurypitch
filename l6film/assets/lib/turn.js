/* Find Your Pitch, Lesson 6 kit: the turn's frame-fixed blocks, the care block, the closed block and the feel
   block, and the reading mark (HANDOFFS § The guide and the turn; STORYBOARD 10b to 11j). window.L, after
   guide.js. hud px. Lesson 5's L.TURN.CARE and .FEEL keep their names with this film's lines and places;
   Lesson 5's ring and playhead were its own and are gone (the guide is this film's clock).

     L.TURN             CARE: the care block at F0, x 260, nothing below y 828: title ('Your turn.' serif italic 110 ink,
                        baseline 200), icon ('leaf', 36 px at (260, 236)), comfort (two lines, Outfit 700 36 ink, x
                        310, baselines 264, 306), conditions (FACTS 50 in short: four lines, Outfit 500 30 ink-2,
                        baselines 348 to 450, 34 apart; never voiced, they stay ink-2), ways ('on the words · on
                        do-re-mi · on "ooh"' Outfit 600 30, ink-2, each part to ink as it is said, baseline 491;
                        PARTS its three parts), level ('at about speaking volume' Outfit 600 30 ink, 526), stop (two
                        lines, Outfit 700 36 ink, 572 and 614), doctorSmall (DOC6, Inter 30 ink-2, 649 to 819, 34
                        apart); CLOSED: the block closed up for the turn (from 381.95): title, status ('Listen',
                        'Get ready', 'Sing with the line', Outfit 600 32 ink-2, the current one ink, baselines 270,
                        313, 356), resting ('Resting? Just listen' Outfit 600 32 ink, 399, through the second
                        version), stop (462, 504: it rises 110 px), doctorSmall (562 to 732: it rises 87 px);
                        CLOSE (381.20 to 381.50 the comfort line, its icon, the conditions, the three ways and the
                        level fade, linear; 381.50 to 381.90 the stop line and the small doctor lines rise,
                        power2.out); FEEL: question ('How did that feel?' serif italic 64 ink, baseline 200, in
                        'Your turn.''s place), capsules (L.pill, Outfit 600 30, 54 high: 'Easy' and 'Workable' 16 px
                        apart centred y 262 from x 260; 'Effortful' centred y 326; 'Uncomfortable' centred y 390),
                        lines ('rest before you sing again' and 'enough singing for today', Outfit 500 30 ink, 16 px
                        after their capsules, on the capsule's baseline), either ('either way: just listen to the
                        next one' Outfit 600 30 ink, baseline 454, with a chrome bracket at x 246 from y 300 to 416),
                        doctorFull (DOC7: seven lines, Inter 40 ink, baselines 502 to 802, 50 apart, each underlined
                        phrase whole on one line); DOC6, DOC7 (the doctor lines word for word, FACTS § 3)
     L.TURN.breakLines(svg, text, { size, family, width, weight })   Lesson 5's: a text broken where the font puts
                        it within `width` px (measured once the font is in)
     const p = L.para(parent, lines, { x, y, pitch, size = 30, family = 'outfit', weight = 600, fill = ink })
                        several lines of one text, one object (its own leading is not a clearance)
     p.draw({ a = 1, dy = 0, lit: (i) => 0..1 (ink-2 to ink, a line at a time), lineA: (i) => alpha })
     const rm = L.readingMark(hud, { x = 241, w = 6, h = 40, y0 = 474, y1 = 774, speed = 88, underlines })
                        the chrome mark that glides down a paragraph's left edge (11e: from the first full-size doctor
                        line, y 474 to 514, to the last, 774 to 814, at an even 88 px a second, then resting on the
                        last), and the 2 px chrome underlines it draws as it reaches their lines: underlines [{ line,
                        text, x = 260, base, size = 40, family = 'inter' }] ("see a doctor" on line 3, "get help
                        straight away." on line 7), each 12 px under its baseline, under the descenders, drawn left
                        to right over 0.6 s
     rm.draw(t, t0, { a = 1, from = t0 }) -> the mark's y   the glide from t0; each underline draws when the mark
                        reaches its line (and again in `feel` with rm.underlines(t, [t1, t2]))
     rm.underlines(t, starts)   draws the underlines from the given times, 0.6 s each (the second showing)
*/
;(function () {
  const L = window.L
  const C = L.C
  const f2 = L.f2
  const clamp = L.clamp

  const DOC6 = ['If hoarseness or discomfort lasts more', 'than a couple of weeks, see a doctor', '(a GP or an ear, nose and throat', 'specialist). If it’s very painful, or', 'breathing or swallowing is hard, get', 'help straight away.']
  const DOC7 = ['If hoarseness or discomfort lasts', 'more than a couple of weeks,', 'see a doctor (a GP or an ear,', 'nose and throat specialist).', 'If it’s very painful, or breathing', 'or swallowing is hard,', 'get help straight away.']
  L.TURN = {
    DOC6, DOC7,
    CARE: {
      x: 260, foot: 828,
      title: { text: 'Your turn.', x: 260, y: 200, size: 110, family: 'serif' },
      icon: { name: 'leaf', x: 260, y: 236, size: 36 },
      comfort: { lines: ['Sore, hoarse or unwell today?', 'Just listen along.'], x: 310, y: 264, pitch: 42, size: 36, weight: 700 },
      conditions: { lines: ['hurts or uncomfortable ·', 'unusually hoarse or tired ·', 'usual notes suddenly gone · ill ·', 'talking or singing is hard work'], x: 260, y: 348, pitch: 34, size: 30, weight: 500, fill: C.ink2 },
      ways: { text: 'on the words · on do-re-mi · on “ooh”', x: 260, y: 491, size: 30, fill: C.ink2, PARTS: ['on the words', 'on do-re-mi', 'on “ooh”'] },
      level: { text: 'at about speaking volume', x: 260, y: 526, size: 30 },
      stop: { lines: ['Stop immediately if anything', 'feels uncomfortable.'], x: 260, y: 572, pitch: 42, size: 36, weight: 700 },
      doctorSmall: { lines: DOC6, x: 260, y: 649, pitch: 34, size: 30, family: 'inter', weight: 400, fill: C.ink2 },
    },
    CLOSED: {
      title: { text: 'Your turn.', x: 260, y: 200, size: 110, family: 'serif' },
      status: { lines: ['Listen', 'Get ready', 'Sing with the line'], x: 260, y: 270, pitch: 43, size: 32, fill: C.ink2 },
      resting: { text: 'Resting? Just listen', x: 260, y: 399, size: 32 },
      stop: { lines: ['Stop immediately if anything', 'feels uncomfortable.'], x: 260, y: 462, pitch: 42, size: 36, weight: 700 },
      doctorSmall: { lines: DOC6, x: 260, y: 562, pitch: 34, size: 30, family: 'inter', weight: 400, fill: C.ink2 },
    },
    CLOSE: { fade: 0.3, rise: 0.4, gap: 0.3, stopRise: 110, doctorRise: 87 },
    FEEL: {
      question: { text: 'How did that feel?', x: 260, y: 200, size: 64, family: 'serif' },
      capsules: [
        { text: 'Easy', x: 260, y: 262 },
        { text: 'Workable', x: null, y: 262, after: 0 },
        { text: 'Effortful', x: 260, y: 326 },
        { text: 'Uncomfortable', x: 260, y: 390 },
      ],
      capsule: { size: 30, h: 54, pad: 24, gap: 16 },
      lines: [{ text: 'rest before you sing again', after: 2, size: 30, weight: 500 }, { text: 'enough singing for today', after: 3, size: 30, weight: 500 }],
      either: { text: 'either way: just listen to the next one', x: 260, y: 454, size: 30, bracket: { x: 246, y0: 300, y1: 416 } },
      doctorFull: { lines: DOC7, x: 260, y: 502, pitch: 50, size: 40, family: 'inter', weight: 400 },
    },
    READING: { x: 241, w: 6, h: 40, y0: 474, y1: 774, speed: 88, under: 12 },
  }
  // Lesson 5's: a text broken where the font puts it within `width` px (measured once the font is in)
  L.TURN.breakLines = (svg, text, { size = 30, family = 'inter', width = 700, weight = 400 } = {}) => {
    const probe = L.text(svg, '', { size, family, weight, opacity: 0 })
    const words = text.split(' ')
    const out = []
    let line = ''
    for (const w of words) {
      const next = line ? line + ' ' + w : w
      probe.textContent = next
      if (line && probe.getComputedTextLength() > width) { out.push(line); line = w } else line = next
    }
    if (line) out.push(line)
    probe.remove()
    return out
  }

  L.para = (parent, lines, { x = 0, y = 0, pitch = 34, size = 30, family = 'outfit', weight = 600, fill = C.ink } = {}) => {
    const svg = parent.tagName && parent.tagName.toLowerCase() === 'svg' ? parent : parent.ownerSVGElement ? parent : L.stageOf(parent)
    const g = L.svg('g', { class: 'para', opacity: 0 }, svg)
    // one text's own leading (the board's own text), so its lines' em boxes may meet: marked as layered
    const els = lines.map((ln, i) => L.text(g, ln, { x, y: y + pitch * i, size, family, weight, fill, opacity: 1, overlap: true }))
    return {
      g, els, x, y, pitch, size, lines,
      draw({ a = 1, dy = 0, lit = null, lineA = null } = {}) {
        g.setAttribute('opacity', clamp(a).toFixed(3))
        g.setAttribute('transform', dy ? `translate(0 ${f2(dy)})` : '')
        els.forEach((el, i) => {
          if (lit) el.setAttribute('fill', L.mixHex(C.ink2, C.ink, lit(i)))
          el.setAttribute('opacity', clamp(lineA ? lineA(i) : 1).toFixed(3))
        })
      },
    }
  }

  L.readingMark = (hud, { x = 241, w = 6, h = 40, y0 = 474, y1 = 774, speed = 88, under = 12, underlines = null } = {}) => {
    const svg = hud.tagName && hud.tagName.toLowerCase() === 'svg' ? hud : L.stageOf(hud)
    const g = L.svg('g', { class: 'reading-mark', opacity: 0 }, svg)
    const bar = L.svg('rect', { x: x - w / 2, y: y0, width: w, height: h, rx: w / 2, fill: C.chrome }, g)
    const F = L.TURN.FEEL.doctorFull
    const U = underlines || [
      { line: 2, text: 'see a doctor', x: F.x, base: F.y + 2 * F.pitch, size: F.size, family: F.family },
      { line: 6, text: 'get help straight away.', x: F.x, base: F.y + 6 * F.pitch, size: F.size, family: F.family },
    ]
    const lines = U.map((u) => ({ ...u, el: L.underline(svg, { x1: u.x, x2: u.x, y: u.base + under, color: C.chrome, width: 2 }) }))
    L.afterFonts(() => {
      for (const u of lines) {
        const m = L.measure(u.text, { size: u.size, family: u.family, weight: 400 })
        const old = u.el
        u.el = L.underline(svg, { x1: u.x, x2: u.x + m.end, y: u.base + under, color: C.chrome, width: 2 })
        old.g.remove()
      }
    })
    const span = y1 - y0, dur = span / speed
    // the mark reaches a line when its top is at that line's own top (the first line's 474: baseline - 28)
    const reach = (u) => (u.base - 28 - y0) / speed
    const RM = {
      g, bar, lines, dur,
      draw(t, t0, { a = 1 } = {}) {
        const y = y0 + span * L.prog(t, t0, dur, 'none')
        bar.setAttribute('y', f2(y))
        g.setAttribute('opacity', (t >= t0 ? clamp(a) : 0).toFixed(3))
        RM.underlines(t, lines.map((u) => t0 + reach(u)), a)
        return y
      },
      underlines(t, starts, a = 1) {
        lines.forEach((u, i) => u.el.draw(L.prog(t, starts[i], 0.6, 'power2.inOut'), a))
      },
    }
    return RM
  }
})()
