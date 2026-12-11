# Build guide: scene builders for Lesson 6, "Intervals"

Read this, then your rows in the storyboard, then the kit (`assets/lib`, summarised under "The kit").
Everything that binds you is in this folder (the film's root), read-only to builders:

| Document | What you take from it |
| --- | --- |
| `STORYBOARD.md` (v2.1) | Your rows; § The world, § Camera plan, § Persistent actors, § Signature moments, § Codes, § Type (every pulse, label and dim), § Scene table, § Build checks |
| `HANDOFFS.md` (v2.1) | Your entry and exit frames, to the pixel; § Shared formulas, § World (every module's place), § Framings, § Camera moves, § The cuts, § Provisional values |
| `FACTS.md` | The only source for any number, name or claim on screen (the doctor lines word for word, FACTS § 3) |
| `BRIEF.md` | What must read with the sound off; what must never appear |
| `SCRIPT.md`, `DECISIONS.md` | The words as voiced; why each choice was made (the kit's: 130 to 145; its fix round after kit critic 01: 146 to 167; calls 78 and 79: 168 on) |
| `merc/PASSES.md` | Merc's and Tavi's passes: chunks, sizes, the moments a scene carries, the call each scene makes |
| `lab/kit-type/WIDTHS.md` | Every string the board measures, rendered; the board's clearances on that ink |
| `lab/kit-probe/RESULTS.md` | Every module at its HANDOFFS pixels, measured on the kit's lab pages |
| `lab/kit-<name>/CLEARANCE.md` | Every type box against every stroke, bead and type box, every 1/60 s through each lab's motion (`tools/clearance.mjs`) |
| `lab/kit-probe/MEASURE.md` | measure.py on every kit clip, 60 fps |

`tools/CHANGES.md` logs every change to the tools. Also read the motion-designer skill's
PRODUCTION-PIPELINE traps, above all 3 to 7 (Merc tags, sub-composition time, blending), 12 (dim
strokes, never labels), 13 (the motion measure.py can see), 14 (only the host making the sound shows
arcs), 20 and 22 (a film timed as "a cue plus seconds"). The kit labs (`lab/kit-src/*.html`) are
working examples of every module: read them; never edit them.

## The clock: never type a second

The storyboard and HANDOFFS are timed to the board clock (`tools/board-cues.json`, frozen: the
scratch clock, 530.640 s). Today's `cues.json` is that same clock; the owner's final voices will
move it, and every scene shifts with it. A scene keyed to cues and words follows untouched; a scene
with a typed second goes wrong.

- In a scene, every time is a cue, a word, or a duration:
  - `at('b9')`, `at('b9', 'end', -0.2)` for cue edges (scene time);
  - `word('b9', 'octave')` for the start of a phrase in a line, `word('b9', 'octave', 'end')` for
    its end, `word('b38', 12)` by index, `word('b28', 'tone#2')` for a second occurrence;
  - `L.cue(id, edge, off)` is the same in **film** time, for a curve drawn from film time on both
    sides of a cut (`L.TITLE.flight`, `L.COLUMN.carry`, `L.COLUMN.shrink`, the dust, the field's
    breathing).
- The only bare times a scene may hold are `0` (the cut) and `D` (the scene's end). Scenes that cut
  on a mark (`act1` to `act5`, `sing`, `recap`, `next`) start 0.15 s before it.
- `python3 tools/clock-lint.py compositions/<scene>.html` must print nothing. It flags a bare number
  given as a time to the kit's timing calls, a camera move, a kit object drawn from `t`, a time key,
  a GSAP position, a comparison with `t`, any number equal to a cue or word edge. A line that must
  keep such a number carries `// clock-lint: ok`.
- Translate a board time with `python3 -I tools/board-clock.py <seconds>`; `--scene <id>` lists a
  scene's cues and words. **Choose the anchor by the moment's role**, not by the nearest word: an
  entrance keys off the line it serves, an exit off the end of the line it closes, a reaction off
  the word it answers. `L.MOVES` (frames.js) already names each camera move's anchor.
- A short move keeps its board length and is anchored by its start (a push or pull its stated
  length, a pulse 0.15 up and 0.6 back); a long move (the two 6 % pushes, the promise's pull, the
  end push) runs between the anchors of the stretch it carries.
- A sung line's notes are 0.5 s apart from its cue (`L.TUNE.onsets(t0)`, `L.TUNE.ONSET`), the last
  held 1.0 s; the turn's are 0.6 s apart (`L.GUIDE.ONSET`). Light a bead from `t - at('<its cue>')`,
  never from a typed onset.

## Your files

- You own only your scenes: `compositions/<scene-id>.html`, and `lab/<scene-id>/`.
- Do not edit `index.html`, `assets/**` (the kit, cues, scenes, audio, the passes), `tools/*`,
  `script.json`, another builder's scene, or the documents above. If the kit lacks something, write
  it inside your scene and say so in your report; the director may promote it into the kit.
- `index.html` is generated (`MIX=voice python3 -I tools/gen-root.py`): it hosts each scene and
  loads the kit from `assets/lib/scripts.txt`. A built scene keeps its root `data-duration` equal to
  the table (`L.dur(SID)` everywhere else).

## The scene skeleton

```html
<!doctype html>
<html lang="en">
  <head><meta charset="UTF-8" /></head>
  <body>
    <div id="ID-scene" data-composition-id="ID" data-start="0" data-duration="<from the table>" data-width="1920" data-height="1080">
      <video id="ID-m-blue" data-merc="m-blue" class="clip" muted playsinline></video>
      <video id="ID-m-blue-refl" data-merc-refl="m-blue" class="clip" muted playsinline></video>
      <!-- python3 tools/merc-tags.py ID writes each tag's src, data-start, data-duration, data-media-start -->
      <script>
        ;(function () {
          const SID = 'ID'
          const D = L.dur(SID)
          const T0 = L.scene(SID).start                    // film time = T0 + t
          const at = (cue, edge, off) => L.at(SID, cue, edge, off)
          const word = (line, which, edge, off) => L.word(SID, line, which, edge, off)
          const root = document.getElementById(SID + '-scene')
          const room = L.room(root, { floor: true })       // back far under floor-layer mid near top vignette hud
          const world = L.stage(room.mid)                  // the world: drawings and world labels (ride the camera)
          const hud = L.stage(room.hud)                    // frame-fixed type: kickers, cards, pills (never scale)
          const dust = L.filmDust(room.near)               // drawn from FILM time, so it runs on across cuts
          const cam = L.frameRig(room, { from: 'F0' })     // the framings; add moves in time order
          cam.to(at('compare'), at('compare', 'end') - at('compare'), 'F-swap', L.steady(at('compare', 'end') - at('compare')))
          const types = L.typeLayer(room, { max: 1.06 })   // world type the camera enlarges: rastered at its largest
          const ch = L.tuneChart(world, { place: L.TUNE.P.P8, rows: [0, 15], lines: { C: { rows: 'C' }, sw: { rows: 'sw', style: 'swap' } } })
          const gaps = ch.strip('gaps', { at: 'gaps', base: L.TUNE.STRIPS.P8.gaps, texts: L.TUNE.GAPS(L.TUNE.LINES.C).map(L.TUNE.gapText) })
          const kicker = L.kicker(hud, 'Chapter 4')
          const merc = L.mercGate(room.top, { sid: SID, pass: 'm-blue', tag: SID + '-m-blue', ...L.HOSTS.small.merc })
          const tl = gsap.timeline({ paused: true })
          // build every object once above, then draw it every frame from t:
          L.clock(tl, D, (t) => {
            cam.apply(t)
            types.draw(t, cam)
            dust(T0 + t)
            const box = merc(t)                            // the host's body box on screen (keep-out), or null
            const on = L.TUNE.onsets(at('compare'))         // [[on, off], ...] the seven notes of that take
            ch.draw({ lines: { C: { beads: (i) => ({ lit: L.TUNE.litAt(t, ...on[i]) }) }, sw: { a: 0.4 } } })
            gaps.draw({})
            kicker.draw(t, at('act4'), at('o9'))
          })
          window.__timelines = window.__timelines || {}
          window.__timelines[SID] = tl
        })()
      </script>
    </div>
  </body>
</html>
```

`L.clock` runs on every seek; draw everything from `t` (scene time). Draw anything that travels
across a cut from film time `T0 + t`. A module called with no options draws at its HANDOFFS
geometry; its file's header documents every option.

## Rules that cost a render

- Every animated value is a function of timeline time. No `Date.now`, `Math.random`,
  `requestAnimationFrame`, `setTimeout`, CSS animations or transitions, `repeat: -1`. Scatter comes
  from `L.rng(seed)`.
- **A cut is a scene change, never a camera move.** The matched cut at `recap` ends S11's push and
  starts S12's rig at F0 with the guide's empty rows on the same pixels (`L.RECAP.FROM`, then
  `L.RECAP.placeAt(u)` for the glide). The incoming scene makes
  `const cut = L.roomCut(room, { from: 'F-turn' })` after its room and calls `cut.draw(t, T)` every
  frame after `cam.apply(t)`: the room crossfades over 0.3 s while the rows hold still.
- **The camera** (HANDOFFS § Framings, § Camera moves; `L.FRAMES`, `L.MOVES`): F0, F-lift, F-bead,
  F-start, F-two, F-swap, F-turn, F-end. Every move is a push or a pull, so the layers part (far
  0.25, mid 1, near and under 1.6); there is no pan. The two 6 % pushes run on `L.steady(<length>)`;
  a slow push (3 s or longer, 10 % of scale or less: the two 6 % pushes and the 3 % end push) takes
  real parallax instead, the far layer standing still and the near layers moving 2.5 times the
  chart (`L.SLOW_K`, chosen by `cam.to` itself: nothing to call; the pull back returns each layer
  from where the push left it), with no change of light
  (LEAD-ANSWERS 88; `lab/kit-room/PARALLAX.md`); the pass into the first bead is `L.approach` (it adds its own curve to the rig and draws the bead
  and the field in `room.top`: make it after the hosts). `lab/kit-room/MOVES.md` measures every one.
- **The floor, the hosts and their reflections are screen space**: the hosts in `room.top` through
  `L.mercGate`, the floor is the room's (`room.setFloor(a)`; no patch). No camera move shifts or
  scales them. Tavi's orange passes are mirrored, Merc's blue never (`L.mercMirror(pass)`);
  `L.mercGate` takes the chunk's root from `window.MERC_ROOTS['<pass>-sNN']` (`assets/merc/roots.js`,
  loaded by `scripts.txt`) and stands the soles on 840 at `L.HOSTS.FEET` 0.836 of the box. Moves:
  `L.HOSTS.slideOut(at, who)` (S1's hook), a `leap: { at, from }` from the pass's first frame (S3,
  S4), `L.HOSTS.toPlace(at, 'small' | 'corners', who)` (S6's `o6`, S9's octave), `L.HOSTS.hops(at1,
  at2)` (S12's `break`, the root cancelled), `L.HOSTS.endMoves(at, who)` (S14). Nothing drops in.
- `<video>` tags are static in the HTML, `class="clip"`, `muted`, `playsinline` (trap 4); `L.merc`
  and `L.mercGate` adopt and place them. Never tween `visibility`, `display` or `autoAlpha` on a
  `.clip`. Never put a CSS `transform` on an element GSAP also animates (the kit draws per frame).
- Fonts only from the kit (`fonts.css.txt`), no network, no `<br>`, no emoji: icons are `L.icon`
  ('leaf', 'halt'), the check is `L.check`, ♯ goes through `L.text` or `L.spell` (Noto Music, raised
  0.3 em, at 1.06 of the type size so its counters stay 3 px or more at 48 px; stroked in its own
  fill as the parent's stem asks, `L.accStroke`: nothing in serif 400, 0.8 px in Outfit 600 at
  48 px, in proportion to the size; 0.06 em more room after an italic capital, `L.accGap`:
  LEAD-ANSWERS 86, `lab/kit-type/SHARP.md`; a ♯ set any other way is a hairline). A text whose fill you change keeps its ♯'s stroke with it
  (`L.text` follows `fill`). Every Outfit line is in tabular figures (`L.text`'s default, as the board measures it).
  Measure type only inside `L.afterFonts`.
- **Frame-fixed or world** (STORYBOARD § Type): kickers, chapter cards, pills, the four words, the
  questions and their ring timers, the care, closed and feel blocks, the mix-up card, the board, the
  recap's question and cards, the practise cards, the hook and the end card live in `hud` and never
  scale or ride a move. Every label naming a part of a drawing rides the world (`world`, the
  module's own group, or `L.typeLayer` when the camera enlarges it: the promise's labels at 1.5x, the
  guide's names and lines at 1.2x, `L.guide({ typeLayer })`).
- **The lift** (signature 1, and every slide of a line): `L.TUNE.lift(t, { at, n, travel, travelAt,
  quick, breathe, count })`, given to the line's state as `lift`. It is made with light, not shadow
  (LEAD-ANSWERS 69): off its rows the group rises 10 units, the line and its beads brighten 15 %
  and the chart dims its rows to 40 % (all from the one `lift` you pass: draw nothing of your own;
  S7's four slides pass `count: 0.7`, so the rows dim to 40 % only for the off and stand at 70 %
  for the slide, LEAD-ANSWERS 93);
  S7's hover (`breathe: true`) bobs 5 units on a 1.2 s sine with a 1.5-unit sway across (the
  chart applies the result's `dx`), never a hold, and the travel takes it over still moving. The group moves rigid:
  no bead lights, scales or leaves its offsets while it slides (`lab/kit-lift`). The ghost's alpha
  is the result's `ghostA`; the scene fades the ghost when the line comes home.
- **A strip that turns over** (`strip.draw({ from, texts, u })`, the letters at 7e and 7l) flips:
  run `u` over 0.2 s, linear; the old face closes over the first half and the new opens over the
  second, never both drawn (LEAD-ANSWERS 70).
- Timing of text: a label fades in over 0.2 s from its word and out over 0.2 s (`L.fade`,
  `label.life`); "up fast" is 0.3 s, the rise on power3.in and the alpha linear; a switch slides the
  old label up 12 px and the new in from 12 px below, 0.25 s, slides eased and alphas linear
  (`L.swap`). **Every alpha under 0.3 s is linear** (LEAD-ANSWERS 72): ease a slide or a rise, never
  a fade. **Slow-moving type is in a composited layer**: a label that drifts or rises up fast is made
  with `L.label(..., { float: true })` (its own `will-change` layer, moved by `translate3d`; the
  kicker and the recap's cards already are); `L.floatStage(at)` gives one for a group. No two separate labels land within 0.4 s
  (`tools/board-sweep.py` holds every landing); nothing lands where something is still leaving.
  Counted pulses scale a 48 px-or-larger label 1.2 **about its left baseline**
  (`label.life(..., pulses, 'label')`), a pill, a chip or a contour mark 1.08 about its centre, a
  bead 1.2 or one echo ring (`ch.echo`, `L.echoRings`).
- **Dim strokes and fills, never labels** (trap 12): every settled label at 4.5:1 or better; a label
  whose group dims is hidden while dim (a drawing under a chapter card). The kit's labs measure it
  (`lab/kit-<name>/contrast.json`).
- **Layered type is marked, not moved**: HyperFrames' layout check calls two texts overlapping when
  their em boxes meet, even where the board clears their ink by 12 px. The kit's stacks (the strip
  texts, the guide's names and lines, the paragraph's lines) are made with
  `L.text(..., { overlap: true })` (or `L.label`'s), which sets `data-layout-allow-overlap` on the
  text and its parts; 6f's answer "mi = F♯" over the stair name "so" needs it in the scene, as
  `lab/kit-src/stairs.html` does. Use it only where `tools/board-geom.py` (or
  `lab/kit-type/WIDTHS.md`) holds the ink apart; a scene's `check` then reads 0 layout errors,
  and an error that remains is a real one.
- Colour (STORYBOARD § Codes): blue `#58a6ff` Merc's lit beads and dot, orange Tavi's; gold
  `#ffd84d` only the gaps that stay the same (the paired segments, the gold numbers); amber
  `#f59e0b` only the guide's path while the hosts sing; chrome every other mark; aqua only the
  chapter cards' numerals; Tavi's guesses dashed ink-2 with a "?" (`L.beliefRow`, `L.guess`,
  `L.GUESS`). Violet and mint are not drawn in this film.
- **Keep-out**: no mark or label within 20 px of a host's body box (`L.mercBox`, what `L.mercGate`'s
  draw returns); type 12 px from a host's arcs and from the floor (nothing of a letter below y 828).
- **A clearance to a stroke is to its outer edge** (LEAD-ANSWERS 79; HANDOFFS' header): a pill's,
  chip's, panel's or stair's outline is stroked outside its box, so type outside it clears the
  stroke, not the box; a ring clears by its radius plus half its stroke. `board-geom.py` and
  `tools/clearance.mjs` both measure so.
- Only the host making the sound shows arcs (trap 14): the passes do this; nothing listens to the
  viewer (FACTS 87): no mark reacts to the viewer's turn.
- **No claim the picture cannot make** (BRIEF, Must never appear): the guide's rows are plain (no
  key shading), the column names no note, the keys in the mix-up card carry no names or numerals.

## Motion: what measure.py sees

`lab/kit-room/MOVES.md` measures every camera move on the kit's clip: the two 6 % pushes on
`L.steady`, their staves and bokeh lifted, average 0.27 and 0.28 (least 0.09 and 0.10; the room at
rest 0.014 to 0.05) and never stand still (3.4 px or more in any 0.5 s at the corners); the short
pushes and pulls 1 to 2.5; the end push 0.22.
`lab/kit-room/PARALLAX.md` shows each slow push's far layer parting from the chart. A frame where
only the dust moves measures as a hold: a stretch the board does not mark as a hold needs a move of
its own. Clip your scene at 60 fps (the film's rate: `--fps=60`) and run measure.py on it;
`lab/kit-probe/MEASURE.md` is every kit clip's.

## The kit

Load order is `assets/lib/scripts.txt` (GSAP, `cues.js`, `scenes.js`, `assets/merc/roots.js`, then
the files below in this order). Each file's header documents every option; this is the map.

| File | Calls |
| --- | --- |
| `lesson.js` | the clock: `L.scene(sid)`, `L.dur(sid)`, `L.at(sid, cue, edge, off)`, `L.word(sid, line, which, edge, off)`, `L.cue(cue, edge, off)` (film time), `L.clock(tl, D, draw)`; `L.C` (palette), `L.FONT`, `L.clamp`, `L.lerp`, `L.smooth`, `L.f2`, `L.ease(name)`, `L.easeOut`, `L.easeInOut`, `L.rng(seed)`, `L.afterFonts(fn)`, `L.svg`, `L.el`, `L.stage(layer)`, `L.stageOf(layer)`, `L.uid`; the room: `L.room(root, { floor, glows, staves, bokeh, vignette })` -> layers `back far under floorLayer mid near top vignette hud`, `.staves`, `.bokeh`, `.floor`, `.setFloor(a)`; `L.BOKEH_LIFT`, `L.STAVE_LIFT`, `L.filmDust(layer, { n, seed })` -> `draw(T)`; `L.field(svg, id).draw({ x, y, r, a, T, soft, dither })`, `L.FIELD`; `L.bead(parent, { r, color })` -> `{ g, body, core, halo, setColor }`, `L.bead4.place(bead, { x, y, a, scale, sx, sy })`, `L.bead4.squash`; `L.glowPath`; `L.staff`, `L.note`, `L.step`, `L.clef`, `L.sharp` (stroked in its fill); `L.chromeBall(parent, { r })` (the film's chrome as a sphere: the approach's bead from r 40 up); `L.TITLE` (S2: `TYPE` the four lines, the staff, `CHIME(k)`, `zoom(T)`, `zmap`, `disp`, `REST`, `flight(T)` -> `{ x, y, r, u, landed }`, the bead's flight across the S2 to S3 cut to (330, 700), r 22 to 30, and `L.TITLE.build(room)` -> `{ draw(T) }`: the whole of S2 from film time, the notes' 8 px bob and the exit's linear alpha included: `lab/kit-open`) |
| `motion.js` | `L.prog(t, t0, dur, ease)`, `L.track(t, v0, moves)`, `L.env(t, t0, up, hold, down, ease)`, `L.pulse(t, times, kind)` (`L.PULSE`: label 1.2, bead 1.2, chip and pill 1.08), `L.lit`, `L.light`, `L.glow`, `L.run`, `L.swap(t, t0, k, from, to)` (slides eased, alphas linear), `L.fade(t, tIn, tOut, opts)` -> `{ a, dy }` (under 0.3 s linear; `upFast`: rise power3.in, alpha linear), `L.echoRings(parent, { grow }).draw(t, rings, scale)`, `L.steady(dur, ramp = 0.3)` (an ease for `cam.to`), `L.route(pts, radius)` -> `{ len, pts, at(u) }` (a polyline with rounded corners, walked by arc length) |
| `marks.js` | `L.METRICS`, `L.capBase(cy, size, family, weight)`, `L.mid(base, size)`, `L.measure(str, { size, family, weight, tracking })` -> `{ adv, left, right, top, bot, end }`, `L.spellInto`, `L.ACC`, `L.accStroke(size, family, weight)`, `L.accGap(before, size, family)`; `L.text(parent, str, opts)` (Outfit tabular by default), `L.place`, `L.label(parent, str, opts)` -> `{ el, w(), left(), text(), setText, draw({ a, dx, dy, scale }), life(t, tIn, tOut, fade, pulses, kind), layer }` (`plate`: an ink box over the ground; `float`: its own composited layer), `L.floatStage(at, { origin })` -> `{ div, svg, g, place({ a, dx, dy, scale }) }`, `L.kicker(hud, text, { x, y })` -> `.draw(t, tIn, tOut, opts)`, `L.chapterCard(hud, { num, title, baseline, tIn, tOut })` (numeral 250, title 140; "Sing it" 170 with no numeral; its alpha in linear over 0.35 s, LEAD-ANSWERS 116 and 121), `L.ringTimer(hud, { x, y, r, after, gap })` -> `.place()`, `.draw(t, t0, dur)` (r 24 by default, for phones, LEAD-ANSWERS 131 and 136; 16 px after its line's measured end, on its middle), `L.outlineRect` (a stroke outside its box), `L.pill(layer, text, { x, y, size, h, pad, x1, check })` -> `{ x0, x1, place(x), draw({ alpha, scale, check, dim, lit, dx, dy }) }`, `L.chip(parent, text, { x, y, size, h, pad, anchor, x1 })` -> `{ x0, x1, place(x), draw({ alpha, lit, underline, scale, dx, dy }) }`, `L.chipRow(parent, words, { right, left, centre, y, gap, size, h, pad })`, `L.tag`, `L.TAGS`, `L.spell`, `L.bracket(parent, { x1, x2, y, dir, tick, color, width, vertical })` -> `.set(o)`, `.draw(progress, alpha)`, `L.arrow`, `L.leader`, `L.check(parent, { x, y, size, color, width })` -> `.draw(progress, alpha, scale)`, `L.guess`, `L.GUESS` (dash 10 8, bead dash 7 6), `L.underline(parent, { x1, x2, y, color, width })` -> `.draw(progress, alpha)`, `L.icon(parent, 'leaf' or 'halt', { x, y, size })` |
| `frames.js` | `L.FRAMES` (F0, F-lift, F-bead, F-start, F-two, F-swap, F-turn, F-end), `L.MOVES` (every move: framings, length, ease, board times, its anchor in words), `L.frameOf`, `L.frameAbout(s, wx, wy, sx, sy)`, `L.frameRig(room, { from })` -> `.to(at, dur, framing, ease, { slow })`, `.hermite`, `.curve(at, dur, fn)`, `.pan` (unused), `.apply(t)`, `.map(x, y, t, layer)`, `.inv`, `.scale(t, layer)`, `.slide(t, layer)`, `.matrix`, `.state`, `.cutAt(t)`, `.slowAt(t)`, `.edgeAlpha(box, t, layer)`, `.drive(tl, D)`; `L.roomCut(room, { from, at, dur })` -> `draw(t, T)`; `L.typeLayer(room, { max, before })` -> `{ g, draw(t, cam) }`; `L.SLOW_MOVE` (3 s), `L.SLOW_SCALE` (10 %), `L.SLOW_K` (far 0, near 2.5), `cam.slowAt(t)`; `L.approach(room, cam, { at, dur, from, to, world, r0, rEnd, crisp, blur, blurAt, easeIn })` -> `{ g(t), lift(t), r(t), xy(t), on(t), sphere, draw(t, T) }` (the pass into the bead: no dimmed bead; the scene fades what goes under the bead's light on `lift(t)`; `dim`, `dimFrom`, `dimTo` and `fieldIn` are gone), `L.approach.sphere(layer, { hand, q })` -> `{ wrap, body, draw({ x, y, r, T }) }` (the pass's one body, both ways: the chart's bead handing over to a chrome sphere, its one small specular in its own layer, whole to r 900 and gone by r 1200, the light it keeps taken out of the falloff by `e`, LEAD-ANSWERS 118; `draw` returns `{ k, cover, blur, m, h, e }`) |
| `tune.js` | `L.TUNE` (X, Y, ROW, COL, R, ONSET, LAST, `black(k)`, LINES C Fs E A sw l2, AULD, LETTERS, NAMES, SYL1, SYL2, MINUS, `gapText`, `GAPS`, P (S1, P0, P1, BAND1, BAND2, P7, P8, P5a, P5b, P5c, PR, MINI1, MINI2), ROWSETS, STRIPS (each place's strip baselines), SLIDES, `at(place, c, k)`, `lerp`, `litAt(t, on, off)`, `onsets(t0)`, LIFT), `L.TUNE.lift(t, spec)`, `L.TUNE.lifts(t, specs)`; `L.tuneChart(svg, { place, rows, x0, x1, lines, q, arrows })` -> `{ g, units, strips, lines, arrows, q, place, pt(c, k, dy), bead(id, i), draw({ place, a, rows, lines, arrows, q, t, rings }), echo(t, rings), strip(name, { at, base, size, family, weight, texts, fill, kind, cols }) }` (a strip -> `{ items, x(i), draw({ a, texts, from, u, item, dx, dy }) }`: letters, names, syllables, gap numbers, contour marks) |
| `gap.js` | `L.gapMeasure(parent, { x, yLo, yHi, ticks, hair, rows, rx0, rx1, scale, width, tick, hairW })` -> `draw({ a, draw, rows, hairA })`; `L.gapMeasure.onChart(ch, { c, kLo, kHi, fromBead, notes, x })`; `L.gapMeasure.count(t, t0, n, gap, up)`; `L.ladder(parent, { letters, cols, counts, countDx, size })` -> `draw({ a, dy, ys, item })` |
| `stairs.js` | `L.STAIRS` (H, NAMES, `tread(n)`, `x(n)`, W, FOOT, FILL, RIM, TREAD, LIT, NAME, LETTER, D, HOUSE, RISE, QUESTION, ANSWER, MOVE, WORDS), `L.STAIRS.riseAt(t, t0)`, `L.stairs(svg)` -> `draw({ a, dim, rise, lit, names, letters: { E, Q, Fs, Qdy, Fsdy }, letterScale: { D }, D, house: { a, lit } })` |
| `specimen.js` | `L.SPECIMEN` (ROWS, DIM, BEAD_X, R, MEASURE_X, NUMBER, LABEL, LADDER_X, PAIRS leap tone semitone, CHIP, QUESTION, TALLY, WORDS, STRIP_BASE, `GAPX(strip, g)`, TRAVEL), `ROUTE`, `LINK`, `L.SPECIMEN.routes(pair)` (the grow's curved routes), `L.SPECIMEN.grow(u, pair)`, `L.SPECIMEN.travelRoute(pair)`, `L.SPECIMEN.travel(t, t0, pair)` (the number seen the whole way), `L.bandLink(svg)` -> `draw({ a, draw })` (the 13th gap's faint chrome link, star to How), `L.specimen(svg, { pair })` -> `draw({ a, rowsA, pair, grow, beads, measure, number, label, ladder, travel: { t, t0 } })` |
| `mixup.js` | `L.MIXUP` (ROWS row1a to row5b, MINI1, MINI2, DROP, KEYS, CHECK), `L.MIXUP.pressAt(t, t0)`, `L.beliefRow(svg, { text, x, y, size, weight, family, underline, q, qGap, check, anchor })` -> `{ end(), draw({ a, line, qA, qScale, check, lit, dx, dy }) }` (every dashed guess of Tavi's), `L.keys(svg, { x0, x1, y0, y1, n })` -> `draw({ a, draw, press })` |
| `guide.js` | `L.GUIDE` (ROWS, COL, SPEED, ONSET, PATH, AMBER, PLAIN, NAMES, SWEEP, COUNTER, LINES, CHIP), `L.GUIDE.counterAt(t, t0)`, `L.guide(world, { typeLayer })` -> `{ xs(), draw({ a, rect, rowsA, keys, path: { a, j0, dy, draw, amber, fill, bright }, ghost, names: { a, j0, dy, lit, a_i }, sweep: { a, x }, counter: { a, text, x }, lines: { a, mercA, taviA, octaveA, plusA, swap, nothing, one }, chip }) }` |
| `turn.js` | `L.TURN` (DOC6, DOC7, CARE, CLOSED, CLOSE, FEEL, READING), `L.TURN.breakLines`, `L.para(parent, lines, { x, y, pitch, size, family, weight, fill })` -> `draw({ a, dy, lit, lineA })`, `L.readingMark(hud, { x, w, h, y0, y1, speed, underlines })` -> `{ draw(t, t0, { a }), underlines(t, starts) }` |
| `recap.js` | `L.RECAP` (FROM, TO, `rowsAt(u)`, `placeAt(u)`, CUT_ROWS (the matched cut's 13 row lines on whole pixel rows, both sides: LEAD-ANSWERS 133), PLACE, QUESTION, CARD1, CARD2, CARD3, IT, REST, LEAP, DRIFT), `L.RECAP.drift(t, t0)`, `L.panel(svg, { x0, y0, x1, y1, r })` -> `draw({ a, y1, dy })`, `L.glyph(svg, 'pair', { x, y, dx, dy, r })` -> `{ dots, draw({ a, dy, lit }) }` |
| `board.js` | `L.BOARD` (PANEL, HEADING, ROWS, X, SIZE, TEXT, SEMIS, WAIT, STEM), `L.board(hud)` -> `draw({ a, open, heading, rows: (r) => ({ a, figure, lit: { name, label, tune }, figLit, color }), wait: { a, q, guess: { a, line, check } }, stem: { a, y0 } })` |
| `tease.js` | `L.TEASE` (ROWS, BEADS, onset, COPY, Q, HOOK, KICKER, END, PLUS6, ARROWS, SLOT, NEQ, MASK), `L.tease(svg)` (Lesson 5's drawing of frame 0, for comparison), `L.lockup(parent, { x, y0, h })` -> `draw({ wipe, a })` |
| `column.js` | `L.COLUMN` (ROWS, BEADS, R, RISE, BRACKET, LABEL1, LABEL2, MIDDLE, RING, WORDS, END, FROM), `L.COLUMN.carry(T, t0)` (S12 to S13, film time), `.shrink(T, t0)` and `.place(u)` (S13 to S14), `L.column(svg)` -> `draw({ a, rowsA, second, beads, carried, bracket: { a, to, draw }, label1, label2, middle, place, t, rings })` |
| `hosts.js` | `L.HOSTS` (corners, small, mercRight, end, FEET 0.836, BODY, GLOW, SLIDE, SIZE), `L.HOSTS.slideOut`, `.resize`, `.toPlace`, `.hops`, `.endMoves` (every carry at a constant speed in the air, slowing over the landing's first 0.1 s: `L.carry(air, settle)`, `L.CARRY_SETTLE`), `L.mercBox`, `L.merc`, `L.mercGate(layer, { sid, pass, tag, x, feetY, size, base, mirror, moves, leap, root, glow })` -> `draw(t)` (the body box), `L.mercMirror(pass)`, `L.passFrame`, `L.HOP`, `L.LEAP`, `L.ROOT_PX` |
| `lesson.css` | the palette and type tokens (`--ink`, `--ink-2`, `--chrome`, `--gold`, `--amber`, `--card-ground`, `--font-*`), the layer classes |

Kit labs, one page each in `lab/kit-src/` (stills and clips in `lab/kit-<name>/`, the probe's
results in `lab/kit-probe/RESULTS.md`): `tune` (every place and state), `lift` (signatures 1 and 2,
clip), `room` (every framing and move, clip and `MOVES.md`), `open` (the pass into the bead, the
title, the flight to F-start, clip), `hosts` (the passes: corners, sizes, the slide-out, the leaps,
the hops, the end, clip), `stairs`, `gap`, `specimen` (and the travelling numbers' clip), `mixup`,
`board`, `guide`, `turn`, `recap`, `column` (the carry, the rise, the shrink and the end card; the
carry and the shrink clipped), `frame0` (against Lesson 5's last frame: `lab/kit-frame0/COMPARE.md`),
`coldopen` (the densest frames: 1h's end into 1i, the seven "≠" on their plates with "+6 semitones"
leaving up fast and the hook landing; 1j, the answer complete; 1k's exit, the statements, the pills
and their ring fading 39.60 to 39.90 (linear) and the hook leaving up fast 39.65 to 39.95, both
keyed from `hook` (LEAD-ANSWERS 84), then the pass into the bead, clip), `swap` (`L.swap` on 11d's
switch, still mid-switch and clip). Every page that moves has a 60 fps clip (`lab/kit-src/stills.sh`;
the room's whole page, the column's carry and shrink: LEAD-ANSWERS 89) measured by measure.py
(`lab/kit-src/measure.sh`, `lab/kit-probe/MEASURE.md`); `tune` and `frame0` are still pages (one
state a second; frame 0). Every page has a clearance run over every second of it
(`tools/clearance.mjs`, LEAD-ANSWERS 90). The kit marks what the probe must not pair: a chapter
card's layer and every lit bead's halo carry `data-clear-skip` (LEAD-ANSWERS 102 and 103; the
bead itself is still measured), and a text block whose lines land apart is one `data-own` unit
(LEAD-ANSWERS 101).

Known in the kit: the board measures straight quotes and the film sets typographic ones (DECISIONS
142); the mix-up card's rows 1b and 2b now stand 3 px lower (LEAD-ANSWERS 70), so both clear 12 px
as rendered (`lab/kit-type/WIDTHS.md`). The flight S2 to S3 clears the fading staff (it rises out through its own
two upper lines at the lift, as the bead leaves its line, and comes down past the staff's place
after the staff has gone: `lab/kit-open`).

## Proving a scene

From the film's root (`P`). Every heavy job (a check, a lab still or clip, measure.py) goes through
the scratchpad's heavy helper, one at a time: other heavy jobs share this machine.

```bash
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
$S/bin/heavy npx --yes hyperframes@0.8.97 check                          # 0 errors
$S/bin/heavy node tools/lab.mjs <scene-id> 0.0,1.2,3.4                   # stills: lab/<scene-id>/still-<t>.png
$S/bin/heavy node tools/lab.mjs <scene-id> --clip --from=12 --len=4 --stills=13.5   # a clip with sound; stills that show the hosts
$S/bin/heavy node tools/lab.mjs <scene-id> --clip --from=12 --len=4 --fps=60      # the film's rate, for measure.py
$S/bin/heavy python3 <repo>/.claude/skills/motion-designer/scripts/measure.py render lab/<scene-id>/clip.mp4 --out lab/<scene-id>/measure
$S/bin/heavy node tools/clearance.mjs <scene-id>                             # type against strokes and beads every 1/60 s of the scene: 0 failures
$S/bin/heavy npx --yes hyperframes@0.8.97 check lab/<scene-id>/proj --at=<t1,...,t5>   # contrast of the settled labels at your sheet's times
python3 tools/merc-tags.py <scene-id> --check                            # your tags are current
python3 tools/clock-lint.py compositions/<scene-id>.html                 # no typed seconds: prints nothing
python3 -I tools/board-clock.py --scene <scene-id>                       # every cue and word of your scene, both clocks
python3 -I tools/board-geom.py --dump <row>                              # one still's boxes, the board's, in screen px
python3 -I tools/board-geom.py --tight                                   # the board's clearances; a change to a place is checked here
python3 -I tools/board-sweep.py                                          # the 0.4 s landing rule and every word a row keys
```

`check`'s contrast audit measures every text box against the pixels behind it, glyphs hidden, at
the times given (up to five a run): give it the times your rows settle a label over a fill. A
snapshot does not show a video inside a scene (trap 5): stills with a host come from
`--clip --stills`. Compare a handoff frame against HANDOFFS with `board-geom.py --dump` on the same
row; the kit's lab pages show how to read a module's pixels in the browser.

Before you hand a scene back: clock-lint prints nothing; the handoff frames match HANDOFFS to 2 px
(stills at your first and last frames); every framing your scene uses lands where HANDOFFS
§ Framings says (a still at each); every moment STORYBOARD § Build checks names for your rows is on
a still or a clip at its time; the lab clip (60 fps) passes measure.py; `tools/clearance.mjs`
reports 0 failures over every second of the scene (no pair that comes closer than 12 px in the
middle of a window, none that ends a window under 12 px having started it at 12 or more, or
absent: LEAD-ANSWERS 90); no settled label under 4.5:1. Report
the files you wrote, the anchor you chose for each row and why, anything you could not build, and
the still and clip paths.

## Builder splits

Effort is agent build time including lab proofs: S about an hour, M 1 to 2 h, L 2 to 4 h, XL 4 to
6 h. The points (in brackets) weigh the splits. Lengths are the scratch clock's.

| Scene | Length | Effort | What makes it so |
| --- | --- | --- | --- |
| s01-cold-open | 40.70 s | XL (6) | frame 0, the tune sung and lit, the arrows and "+6 semitones", Tavi's guess, the predict's pills and ring, the push to F-lift, the lift (signature 1), the statements and the seven "≠", the gold pairs, the hook, the slide-out, the pass into the bead (`L.approach`) |
| s02-title | 3.60 s | S (2) | the series' title (`L.TITLE`), this film's words, the field's exit into the bead, the flight across the cut |
| s03-promise | 9.47 s | M (3) | the landing on F-start, the line drawn from it, the pull to F0 with world labels in a 1.5x type layer, Tavi's leap in |
| s04-recall | 17.21 s | L (4) | the stairs on D, the letters, "D" and the house, the question and its ring, the answer, the four words, Merc's leap in |
| s05-shape | 39.15 s | L (4) | P0 to P1, the contour marks, "higher" and "one row = one semitone", "contour: which way", the trace, "how far?" and the leap's measure |
| s06-far | 54.37 s | XL (6) | the shrink into the two bands, the syllables and thirteen numbers, the specimen's three pairs and their measures, the travelling numbers, the ladder, the three words, the tally, push-and-return 1, the hosts to Small |
| s07-slide | 59.72 s | XL (5) | P7, the lift up four with its hover (signature 2), the letters turning over, the names, the gold numbers, "transpose", the line coming home |
| s08-swap | 68.61 s | XL (6) | P8, the swapped copy, the marks, the predict's pills and check, push-and-return 2 on `L.steady`, the reveal, the mix-up card built from the chart (the shrink, the drop, the rows, the keys) |
| s09-names | 60.81 s | XL (6) | the miniature growing into P5a, the ruler and its two-column ladder, P5b and the board, "Auld Lang Syne" and the fourth, side by side, P5c and the octave, the hosts back to Corners |
| s10-sing | 30.59 s | L (4) | the wipe and the glide into the guide, the care block, the amber path from D, the names, the close into the closed block, the push to F-turn |
| s11-your-turn | 58.43 s | XL (5) | the sweep and its counter, two versions (D, then F), the status list, the feel block, the reading mark and its underlines, "transpose", the fade into the matched cut |
| s12-recap | 72.48 s | XL (6) | the matched cut's glide, three cards with their lifts and numbers, the practise cards, Merc's two hops, the drift, the carry's start |
| s13-next | 9.31 s | M (3) | the carry's end, the column's octaves and bracket, the middle half, the tease line and Lesson 7's hook, the shrink's start |
| s14-end | 6.20 s | S (2) | the shrink, the lockup's wipe, the address and the free line, the hosts' end moves, the push to F-end |

Groups (STORYBOARD § Scene table): A s01 to s04 (15 points), B s05 to s07 (15), C s08 and s09 (12),
D s10 and s11 (9), E s12 to s14 (11).

This machine is shared, and every heavy job goes through the heavy helper. So **one builder per
group, two at a time**: A and B first, then C and D, then E, each next group starting as a slot
frees. Every cross-group handoff (A to B on `act1`, B to C on `act4`, C to D on `sing`, D to E on
`recap`) is a fixed frame in HANDOFFS § The cuts, so no builder waits on another; the matched cut at
`recap` carries the guide's rows on their pixels, and both builders draw them from the kit's one
definition (`L.RECAP.FROM`, `L.GUIDE`). The provisional values sit inside one group each: the
bead's flight and the approach (A), the travelling numbers (B). Between waves the director promotes
into the kit what two groups wrote alike, and says so in the next builders' brief.
