# Build guide: scene builders for Lesson 7, "Slides, sirens and your range"

Read this, then your rows in the storyboard, then the kit (`assets/lib`, summarised under "The kit").
Everything that binds you is in this folder (the film's root), read-only to builders:

| Document | What you take from it |
| --- | --- |
| `STORYBOARD.md` (v2.1, final) | Your rows; § The world, § Camera plan, § Persistent actors, § Signature moments, § Codes, § Type (every pulse, label and dim), § Scene table, § Build checks |
| `HANDOFFS.md` (v2.1) | Your entry and exit frames, to the pixel; § Shared formulas, § World (every module's place), § Framings, § Camera moves, § The cuts, § Provisional values |
| `FACTS.md` | The only source for any number, name or claim on screen (the care lines and the doctor lines word for word, FACTS § 3; the sounds, FACTS 101 to 103) |
| `BRIEF.md` | What must read with the sound off; what must never appear |
| `SCRIPT.md`, `DECISIONS.md`, `LEAD-ANSWERS.md` | The words as voiced (locked); why each choice was made; the director's calls |
| `lab/kit-probe/RESULTS.md` | Every kit module at the board's pixels: each lab still against `tools/board-geom.py`'s boxes, within 1 px |
| `lab/kit-probe/SEEK.md` | Seek order on every kit lab page: 0 pixels |
| `lab/kit-<name>/CLEARANCE.md` | Every type box against every stroke, bead and type box, every 1/60 s through each lab's motion (`tools/clearance.mjs`) |
| `lab/kit-<name>/measure-*/summary.md` | measure.py on each kit clip, 60 fps |
| `lab/kit-frame0/COMPARE.md` | Frame 0 against Lesson 6's last tease frame |
| `lab/kit-probe/TITLE.md` | The note's two flights (S1 to S2, S2 to S3): where each stands at its cut |
| `lab/KIT-NOTES.md` | What the kit step did, found and left |

`tools/CHANGES.md` logs every change to the tools. Also read the motion-designer skill's
PRODUCTION-PIPELINE traps, above all 3 to 7 (Merc tags, sub-composition time, blending), 12 (dim
strokes, never labels), 13 (the motion measure.py can see), 14 (only the host making the sound shows
arcs), 20 and 22 (a film timed as "a cue plus seconds"). The kit labs (`lab/kit-src/*.html`) are
working examples of every module on the board's own stills: read the one for your module before you
call it; never edit them.

**The script, its sounds, its cues and the storyboard are final.** Do not change a word, a sound, a
cue or a board time. Where a row asks for something you cannot build as written, build the nearest
you can and say so in your report.

## The clock: never type a second

The storyboard and HANDOFFS are timed to the board clock (`tools/board-cues.json`, frozen: the
scratch clock, 549.435 s). Today's `cues.json` is that same clock; the owner's final voices will
move it, by tens of seconds by the end, and every scene shifts with it. A scene keyed to cues and
words follows untouched; a scene with a typed second goes wrong.

- In a scene, every time is a cue, a word, or a duration:
  - `at('b9')`, `at('b9', 'end', -0.2)` for cue edges (scene time);
  - `word('b9', 'octaves')` for the start of a phrase in a line, `word('b9', 'octaves', 'end')` for
    its end, `word('b38', 12)` by index, `word('b28', 'if#2')` for a second occurrence;
  - `L.cue(id, edge, off)` is the same in **film** time, for a curve drawn from film time on both
    sides of a cut (`L.TITLE.arrive`, `L.TITLE.flight`, `L.GRID.carry`, `L.GRID.shrink`, the dust).
- The only bare times a scene may hold are `0` (the cut) and `D` (the scene's end). Scenes that cut
  on a mark (`act1` to `act5`, `sing`, `recap`, `next`) start 0.15 s before it.
- `python3 tools/clock-lint.py compositions/<scene>.html` must print nothing. A line that must keep
  a number it flags carries `// clock-lint: ok`.
- Translate a board time with `python3 -I tools/board-clock.py <seconds>`; `--scene <id>` lists a
  scene's cues and words. **Choose the anchor by the moment's role**, not by the nearest word: an
  entrance keys off the line it serves, an exit off the end of the line it closes, a reaction off
  the word it answers. `L.MOVES` (frames.js) names each camera move's anchor.
- A short move keeps its board length and is anchored by its start (a push or pull its stated
  length, a pulse 0.15 up and 0.6 back). The three slow zooms run the whole length of the sound
  they carry (`siren`, `siren-trill`, `climb`), and the end zoom runs from `end` to `D`.
- **A sound's picture is drawn from the sound's own time**, never from typed onsets:
  - the tune (`twinkle-col`): `L.SLICE.onsets(at('twinkle-col'))`, seven notes 0.5 s apart, the last
    held 1.0 s;
  - a siren (`siren`, `siren-trill`, `siren-ng`, the two models, the viewer's window): the head at
    `ts = t - at(<its cue>)` seconds along the path, 6.0 s long (`ch.draw({ head: { ts } })`,
    `gd.draw({ head: { j0, ts } })`), the line drawn `upto: ts`;
  - the climb: `L.GAUGE.climb(t - at('climb'))` gives the note's line and the newest dot;
  - the care line's six rings: `L.TURN.rings(t, [<the six conditions' first words>, at('b31', 'end')])`;
  - the reading line: `L.TURN.reading(t, [[first word, last word's end] x 4])`.

## Your files

- You own only your scenes: `compositions/<scene-id>.html`, and `lab/<scene-id>/`.
- Do not edit `index.html`, `assets/**` (the kit, cues, scenes, audio), `tools/*`, `script.json`,
  another builder's scene, or the documents above. If the kit lacks something, write it inside your
  scene and say so in your report; the director may promote it into the kit.
- `index.html` is generated (`MIX=voice python3 -I tools/gen-root.py`): it hosts each scene and loads
  the kit from `assets/lib/scripts.txt`. A built scene keeps its root `data-duration` equal to the
  table (`L.dur(SID)` everywhere else). The fourteen `compositions/*.html` are placeholders today.
- **The hosts' passes are rendered** (30 fps, on the scratch clock) and **`merc/PASSES.md` is
  their guide**: which file each scene's tags get, the size each scene shows them at, the moves that
  are the scene's own, the feet line, Tavi's mirror, the reach tables and the root table.
  `assets/merc/roots.js` is loaded by `scripts.txt` (before the scenes). Write each host as the
  skeleton shows: a tag and its reflection tag a host, then `python3 tools/merc-tags.py <scene>`
  writes their `src`, `data-start`, `data-duration` and `data-media-start`; one `L.mercGate` a host,
  each with its own place and moves, and **each gate's own box in `keep`** (a gate returns `null`
  while its host is not on screen).

## The scene skeleton

```html
<!doctype html>
<html lang="en">
  <head><meta charset="UTF-8" /></head>
  <body>
    <div id="ID-scene" data-composition-id="ID" data-start="0" data-duration="<from the table>" data-width="1920" data-height="1080">
      <video id="ID-m-blue" data-merc="m-blue" class="clip" muted playsinline></video>
      <video id="ID-m-blue-refl" data-merc="m-blue" data-merc-refl class="clip" muted playsinline></video>
      <video id="ID-m-orange" data-merc="m-orange" class="clip" muted playsinline></video>
      <video id="ID-m-orange-refl" data-merc="m-orange" data-merc-refl class="clip" muted playsinline></video>
      <!-- python3 tools/merc-tags.py ID writes each tag's src, data-start, data-duration, data-media-start -->
      <script>
        ;(function () {
          const SID = 'ID'
          const D = L.dur(SID)
          const T0 = L.scene(SID).start                    // film time = T0 + t
          const at = (cue, edge, off) => L.at(SID, cue, edge, off)
          const word = (line, which, edge, off) => L.word(SID, line, which, edge, off)
          const P = L.prog
          const root = document.getElementById(SID + '-scene')
          const room = L.room(root, { floor: true })       // back far under floor-layer mid near top vignette hud
          const world = L.stage(room.mid)                  // the world: drawings (they ride the camera)
          const hud = L.stage(room.hud)                    // frame-fixed type: kickers, cards, pills, chips (never scale)
          const dust = L.filmDust(room.near)               // drawn from FILM time, so it runs on across cuts
          const cam = L.frameRig(room, { from: 'F0' })     // every layer parts at the turn's rates (L.RATES)
          cam.to(at('siren'), at('siren', 'end') - at('siren'), 'F-siren', L.steady(at('siren', 'end') - at('siren')))
          cam.to(word('o4', 0), 1.2, 'F0')                 // a short move: its board length, power2.inOut
          const types = L.typeLayer(room, { max: 1.06 })   // world type the camera enlarges: rastered at its largest
          const ch = L.rangeChart(world, { typeLayer: types })   // its column is ch.column; its two words ride `types`
          const kicker = L.kicker(hud, 'By the end')
          // the hosts (merc/PASSES.md): one gate each, in screen space (room.top), at its own place; Tavi is mirrored
          const merc = L.mercGate(room.top, { sid: SID, pass: 'm-blue', tag: SID + '-m-blue', ...L.HOSTS.corners.merc })
          const tavi = L.mercGate(room.top, { sid: SID, pass: 'm-orange', tag: SID + '-m-orange', ...L.HOSTS.corners.tavi })
          const tl = gsap.timeline({ paused: true })
          // build every object once above, then draw it every frame from t:
          const draw = (t) => {
            cam.apply(t)
            types.draw(t, cam)                             // also lays its type out again when the scale changes
            dust(T0 + t)
            const px = 1 / cam.scale(t)                    // one screen pixel in world px: hairlines stay 1 px
            // each host's body box on screen, or null while it is not: both are keep-outs, each its own
            const keep = [merc(t), tavi(t)].filter(Boolean).map((b) => cam.worldBox(b, t))
            const ts = t - at('siren')
            ch.draw({ place: 'P1', px, keep,
              column: { look: 1, ...L.COLUMN.ZONES.full }, field: {}, zones: 1,
              siren: { plain: { a: ts >= 0 ? 1 : 0, upto: ts, lit: 1 - P(t, at('siren', 'end'), 0.3, 'none') } },
              head: ts >= 0 ? { ts, lit: 1 } : null })
            kicker.draw(t, at('act1', 'end'), at('o3'))
          }
          L.clock(tl, D, draw)
          L.afterFonts(() => draw(tl.time()))              // type measured once the fonts are in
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
geometry; its file's header documents every option, and its lab page shows it on the board's stills.

## Rules that cost a render

- Every animated value is a function of timeline time. No `Date.now`, `Math.random`,
  `requestAnimationFrame`, `setTimeout`, CSS animations or transitions, `repeat: -1`. Scatter comes
  from `L.rng(seed)`.
- **Seek order: a frame must be the same reached directly or after earlier frames** (0 pixels; the
  kit's labs are, `lab/kit-probe/SEEK.md`). Check yours with `tools/seek-order.mjs`. What the kit
  step found, so you do not find it again:
  - **A thing at alpha 0 goes out of the paint**: end every fade with `L.show(el, a)` (or
    `L.showDiv` for a layer). Every kit module does. Never leave a faded group at `opacity="0"`.
  - **No new masks.** A mask over things that move or fade can keep Chromium's raster from the
    frames before it (Lesson 6's kit pass, KIT-HYGIENE 12). This film's modules use none: lines
    fade round the hosts by a gradient a line (`keep`), a hatch is a path, a reveal is a drawn
    length. The series' older masks stay: the room's staves and the floor's sheen (on every kit
    page, 0 px by seek order), the lockup's wipe (`cards`, 0 px), and a host's reflection and the
    title's staff (as Lesson 6's film has them; on no kit page). `L.guess` (Lesson 6's dashed path, revealed by a mask) is
    on no kit page: every dashed guess of Tavi's is `L.beliefRow`'s (a clip path, 0 px on
    `cards`); prove `L.guess` by seek order before you use it.
  - **The room's soft layers are composited from the first frame** (the kit does it). If you fade
    or move a soft, translucent thing of your own that then stands for a long time, put it in a
    layer of its own from the start too (`will-change: opacity`), or a later frame will differ by
    a level or two by seek order.
  - **World type under a push** goes in the `L.typeLayer`: its `draw(t, cam)` lays the text out
    again when the scale changes. Type outside it, in `room.mid`, keeps the glyph positions of the
    scale it was last laid out at. The layer sets its type with `text-rendering: geometricPrecision`,
    moves by a fractional transform while the camera moves and stands on whole pixels at rest (the
    kit pass, LEAD-ANSWERS 159 and 163: under S11's push 1 no step over 0.14 px, from 0.85).
- **A cut is a scene change, never a camera move.** The matched cut at `recap` ends S11 at F-turn
  and starts S12's rig at F0 with the guide's 25 lines on the same whole pixel rows, both sides from
  one definition: S11 moves its lines onto them as they rise to 24 % (`L.RECAP.toCut(u)` as the
  guide's `rect`, 450.70 to 451.20), S12 starts on them (`L.RECAP.glide(0)`) and eases `u` over
  1.2 s from the cut + 0.04. S12 makes `const cut = L.roomCut(room, { from: 'F-turn' })` right after
  its room and calls `cut.draw(t, T0 + t)` every frame after `cam.apply(t)`: the room crossfades
  over 0.3 s while the lines hold still.
- **The camera** (HANDOFFS § Framings, § Camera moves; `L.FRAMES`, `L.MOVES`): F0, F-col, F-siren,
  F-listen, F-climb, F-turn, F-sing, F-end. Every move is a push or a pull, and **every layer parts
  at the turn's rates on every one** (`L.RATES`: the far glows 0.15, the staves 0.5, the bokeh and
  the dust 1.6, the floor 1.5 about its horizon): `L.frameRig` does it, nothing to call. There is no
  pan. The three slow zooms run on `L.steady(<length>)`. The end card's 3 % is a zoom:
  `cam.to(at('end'), D - at('end'), 'F-end', 'sine.inOut', { rates: L.ZOOM })`; the title's 4 % is
  `L.TITLE`'s own. **Nothing lands inside a move of 2.2 s or less, and nothing lands under a slow
  push.** `lab/kit-src/room.html` runs every move; its probe rows give each framing's pixels and
  each push's slowest corner (107, 8.5, 11.0, 10.7, 118, 51 px a second).
- **The floor, the hosts and their reflections are screen space**: the hosts in `room.top` through
  `L.mercGate`, the floor's line on y 840 in every framing (`room.setFloor(a)`; no patch). No camera
  move shifts or scales a host. Tavi's orange passes are mirrored, Merc's blue never. Moves:
  `L.HOSTS.slideOutRight(at, who)` (S1's exit, both to the right: Tavi 360 px in 0.45 s, Merc 800 px
  in 0.60 s), a `leap: { at, from }` (S2's end: both, from opposite edges),
  `L.HOSTS.toPlace(at, 'small' | 'corners', who)` (S6's `o5`, S10's start), `L.HOSTS.hops(at1, at2)`
  (S12's `break`: a constant speed that ends at touchdown, no slide along the floor), `L.HOSTS.endMoves(at, who)`
  (S14). Nothing drops in.
- **The floor light under a lifted host is the kit's** (fix round 02, DECISIONS 119). The leaps' and hops' pass
  frames in the air carry no floor light; `L.mercGate` draws the renderer's formula on the floor from the
  chunk's `floor` table in `assets/merc/roots.js`, so a scene needs nothing for it but the right `root` (the
  chunk's entry) and the move's `lift`. A lift on a frame drawn with its own floor light warns once in the
  console.
- `<video>` tags are static in the HTML, `class="clip"`, `muted`, `playsinline` (trap 4). Never
  tween `visibility`, `display` or `autoAlpha` on a `.clip`. Never put a CSS `transform` on an
  element GSAP also animates (the kit draws per frame).
- Fonts only from the kit (`fonts.css.txt`), no network, no `<br>`, no emoji: icons are `L.icon`
  ('leaf'), the check is `L.check`. Every Outfit line is in tabular figures (`L.text`'s default, as
  the board measures it). Measure type only inside `L.afterFonts` (`L.measure` reads ink to an
  eighth of a pixel and kerns as the page's text does).
- **Frame-fixed or world** (HANDOFFS § Shared formulas, World or frame): kickers, chapter cards,
  pills and their tags, ring timers, the hook, the term's chips, Tavi's belief, the shelf's words,
  the key, the workbench, the mix-up card's type, the recap's question line, the two cards, the
  turn's left block, the feel block and the noticing line live in `hud`. A label that names a part
  of a drawing rides the world: in the module's own group, or in the `L.typeLayer` wherever a push
  enlarges it (S1 to 1.3, S5 to 1.06, S6 to 1.1, S8 to 1.08, S11 to 1.2 and 1.5: make the layer
  with `max` at the scene's largest scale, and pass `{ typeLayer }` to
  `L.column`, `L.rangeChart`, `L.pushGauge` and `L.guide`). **The column's two words keep 48 px at
  every place** (`wordSize` 48, the default; 48 / 1.3 in S1, which F-col shows at 48).
- **The zones are a state of the column**: `L.COLUMN.ZONES.full`, `.dim`, `.plain`, `.card` give
  `band`, `hatch` and `words` for `co.draw`; `L.COLUMN.zones(a, b, u)` crosses two. "Comfortable
  middle" is never level with the band or with a hatched end (STORYBOARD § Codes lists its places).
- **The slice is rigid, and a slide is silent**: `L.SLICE.lift(t, at)` gives the whole of 1h (off,
  up six lines, 0.4 s at rest, back, down); pass its result to `sl.draw({ lift })` and its `lines`
  to the column's `linesA`. Draw nothing of your own on it while it moves, and light no bead.
- **Amber** only on what a host sings (`L.noteBead` with `color: C.amber`, the chart's and the
  guide's strokes); **gold** only on the slice (`L.slice`'s frame and count, `L.nineOf24`'s rule);
  **dashes** only where § Codes lists them (`L.beliefRow`, the trill's stroke and its key sample,
  the grid's dashed row). A bead is lit only while its note sounds.
- Timing of text: a label fades in over 0.2 s from its word and out over 0.2 s (`L.fade`,
  `label.life`); "up fast" is 0.3 s, the rise on power3.in and the alpha linear; a switch slides
  the old label up 12 px and the new in from 12 px below (`L.swap`). **Every alpha under 0.3 s is
  linear**: ease a slide or a rise, never a fade. **Slow-moving type is in a float layer**:
  `L.label(..., { float: true })`, `L.floatStage(at)`; the kicker and the recap's cards already are.
  `place()` composites the layer, with a 0.01 degree turn, only while it moves, out of compositing at
  rest, and lays its type out again when its scale changes, so a frame is the same whatever was
  rendered before it (the kit pass, LEAD-ANSWERS 175). The chapter card is not composited: it lays
  its type out again every frame (seek order 0 px mid-card on all six). No
  two separate labels land within 0.4 s (`tools/board-sweep.py` holds every landing); **nothing
  lands where something is still leaving, and a cross-fade in place is two steps**: the old thing
  out, then the new thing in (the guide's lab: in 11g's merge the two voices' labels leave in the
  merge's first 0.2 s, before the viewer's pair comes up through "Tavi: an octave up").
- **Lines not yet said** stand at ink-2 and light as each is said: one text's parts with
  `label.parts([...])` or a line given to `L.para` as an array, lit by `(i, j) => 0..1`.
- **Dim strokes and fills, never labels** (trap 12): every settled label at 4.5:1 or better; a
  label whose group dims is hidden while dim (`dim` on `L.column`, `L.rangeChart`, `L.pushGauge`
  hides their type as it dims their strokes to 10 % and their lines and fills to 25 %).
- **Plates and own ground**: a label over the hatch or a band edge stands on `L.plate(...)` (its
  ink box plus 4 px, the room at 92 %). A pill, a chip, a term's chip, the workbench and the cards
  carry their own ground (`data-plate`): their type is not paired with what is under them.
- **Layered type is marked, not moved**: HyperFrames' layout check calls two texts overlapping when
  their em boxes meet, even where the board clears their ink by 12 px. The kit marks its own stacks
  (`L.para`'s lines, a switch's two texts) with `overlap: true`; mark yours the same way only where
  `tools/board-geom.py` holds the ink apart.
- **Keep-out**: no mark or label within 20 px of a host's body box; type 12 px from a host's arcs
  and from the floor (nothing of a letter below y 828); all type inside x 120 to 1800 in every
  framing. The chart's and the guide's faint lines may pass behind a host: give `keep`
  (`cam.worldBox(box, t)` for each host) and the kit fades them round each one.
- **A clearance to a stroke is to its outer edge**: a pill's, chip's or panel's outline is stroked
  outside its box; the gauge's bar inside its box (no ink above y 120 or below y 144). The kit's
  outline, band edges and hatch are strokes for `tools/clearance.mjs`; its faint lines are ground.
- Only the host making the sound shows arcs (trap 14); nothing listens to the viewer: no mark
  reacts to the turn, no ring timer, counter or clock stands in `breathe`, `turn`, `feel`, `rest`
  or `notice`.
- **No claim the picture cannot make** (BRIEF, Must never appear): no note name on the column, the
  guide, a band or a singer's bar; nothing scores, grades or celebrates.

## Motion: what measure.py sees

A frame where only the dust or a host's idle moves measures as a hold: every silence of 0.3 s or
more outside the script's pauses has an event of its own on the board (`python3 -I
tools/board-sweep.py --gaps` lists all 137 with what covers each). Build each one. Clip your scene
at 60 fps (the film's rate: `--fps=60`) and run measure.py on it; a slow zoom must keep its slowest
frame corner over 8 px a second (its layers part too faintly to see, and nothing is brightened for
it: LEAD-ANSWERS 113), and **the `siren` zoom's clip is watched first** (its
slowest corner is 8.5 px a second, 0.5 over the rule).

## The kit

Load order is `assets/lib/scripts.txt` (GSAP, `cues.js`, `scenes.js`, then the files below in this
order). Each file's header documents every option; this is the map. Lesson 6's own modules
(`tune.js`, `gap.js`, `stairs.js`, `specimen.js`, `board.js`, `tease.js`) stay in `assets/lib` for
later films and are **not loaded**.

| File | Calls |
| --- | --- |
| `lesson.js` | the clock: `L.scene(sid)`, `L.dur(sid)`, `L.at(sid, cue, edge, off)`, `L.word(sid, line, which, edge, off)`, `L.cue(cue, edge, off)` (film time), `L.clock(tl, D, draw)`; `L.C` (palette), `L.FONT`, `L.clamp`, `L.lerp`, `L.smooth`, `L.f2`, `L.ease(name)`, `L.rng(seed)`, `L.afterFonts(fn)`, `L.svg`, `L.el`, `L.stage(layer)`, `L.stageOf(layer)`, `L.uid`, `L.mixHex`; **`L.show(el, a)`, `L.showDiv(div, a)`** (alpha, and out of the paint at 0); the room: `L.room(root, { floor, bokehHold })` -> layers `back far under floorLayer mid near top vignette hud`, `.setFloor(a)`; `L.filmDust(layer)` -> `draw(T)`; `L.bead(parent, { r, color })`, `L.bead4.place(bead, { x, y, a, scale, sx, sy })`, `L.bead4.squash(t, t0)`; **`L.noteBead(parent, { r, color })` -> `draw({ x, y, r, a, color, lit, ring, scale, sx, sy })`** (the film's one note: chrome, amber while a host sings it, a hollow ring when parked); `L.glowPath`; `L.staff`, `L.note`, `L.step`; **`L.TITLE`** (S2: `TYPE`, `HOOK`, the staff, `CHIME(k)`, `zoom(T)`, `arrive(T)` the note's flight in from the tune's first bead, `flight(T)` its flight out to (480, 624), `typeOut(T)`, `staffA(T)`, `columnA(T)`, `build(room)` -> `{ draw(T) }`) |
| `motion.js` | `L.prog(t, t0, dur, ease)`, `L.track`, `L.env`, `L.pulse(t, times, kind)` (`L.PULSE`: label 1.2, bead 1.2, chip and pill 1.08), `L.lit`, `L.light`, `L.glow`, `L.run`, `L.swap(t, t0, k)` (slides eased, alphas linear), `L.fade(t, tIn, tOut, opts)` -> `{ a, dy }` (under 0.3 s linear; `upFast`), `L.echoRings(parent, { grow }).draw(t, rings, scale)`, `L.steady(dur)` (an ease for a slow zoom), `L.route` |
| `marks.js` | `L.METRICS`, `L.capBase`, `L.mid`, `L.measure(str, { size, family, weight, tracking })` -> `{ adv, left, right, top, bot, end }`; `L.text(parent, str, opts)`, `L.place`, `L.label(parent, str, opts)` -> `{ el, w(), left(), setText, draw({ a, dx, dy, scale, ox, oy }), life(...), parts([...]) -> lit(fn), layer }` (`plate`, `float`), **`L.plate(parent, str, opts)`**, **`L.parts(el, parts)`**, **`L.para(parent, lines, { x, y, pitch, size, family, weight, fill, anchor, own })`** -> `draw({ a, dy, lit: (i), lineA: (i), parts: (i, j) })` (one `data-own` unit; a line given as an array lights part by part), `L.floatStage(at)`, `L.kicker(hud, text)` -> `.draw(t, tIn, tOut, opts)`, `L.chapterCard(hud, { num, title, baseline, tIn, tOut })` -> `draw(t)`, `alpha()`, `inkBoxes()`, and the knockout under it: `knock(box, k)`, `knockEl(el, k)`, `cutSide(el, x, top, k)` (HANDOFFS § Chapter cards), `L.ringTimer(hud, { x, y, after })` -> `.draw(t, t0, dur)`, `L.outlineRect`, `L.pill(layer, text, { x, y, size, h, pad })` -> `{ x0, x1, place(x), draw({ alpha, scale, check, dim, lit, fill, outline, textA, dx, dy }) }` (a feel capsule: size 48, h 80, pad 36), `L.chip`, `L.chipRow`, **`L.termChip(hud, { x0, y0, x1, y1, lines })`** -> `draw({ a, lit: (i) | (i, j), dy, scale })`, `L.bracket`, `L.arrow`, `L.leader`, `L.check`, `L.guess`, `L.GUESS`, `L.underline`, `L.icon(parent, 'leaf', ...)`, **`L.hatchD(x0, y0, x1, y1, gap, draw)`**; for labs: `L.B`, `L.labNote` |
| `frames.js` | `L.FRAMES` (F0, F-col, F-siren, F-listen, F-climb, F-turn, F-sing, F-end), `L.MOVES` (every move: framings, length, ease, board times, its anchor), **`L.RATES`**, **`L.ZOOM`**, `L.frameOf`, `L.frameAbout`, `L.frameRig(room, { from, rates })` -> `.to(at, dur, framing, ease, { rates })`, `.apply(t)`, `.state(t)`, `.matrix(t, layer)`, `.map(x, y, t)`, `.inv`, `.scale(t)`, `.slide`, **`.corner(t)`** (the slowest frame corner's speed), **`.worldBox(box, t)`** (a host's box for `keep`), `.edgeAlpha`, `.cutAt`; `L.roomCut(room, { from, at, dur })` -> `draw(t, T)`; `L.typeLayer(room, { max })` -> `{ g, draw(t, cam, extra) }`. `L.approach` (Lesson 6's pass into a bead) is not this film's |
| `column.js` | `L.COLUMN` (P: C0, P1, P3, P4, card, bare, PR; `place`, `mix(a, b, u)`, `y(p, n)`, `cx(p)`, `at(p, n)`; `ZONES` full, dim, plain, card; `zones(a, b, u)`; `LOOK0`; `slideAt(t, t0)`; `runLit(t, t0, step)`), `L.column(svg, { typeLayer })` -> `draw({ place, a, px, look, linesA, outlineA, lineA, lit, band, hatch, hatchDraw, words, wordSize, dim, bare, beads: { a, slide, scale }, bracket: { a, ticks, tickLit, halfLit, mid }, labels: (i) => ({ a, dy }), t, rings })`, `.el` |
| `slice.js` | `L.SLICE` (N, R by place, `x(place, i)`, `onsets(t0)`, `count(t, t0)`, `close(t, t0)`, `lift(t, at)`, LABELS), `L.slice(svg)` -> `draw({ place, r, a, px, beads: (i) => ({ a, lit, scale }), thread: (i) => 0..1, run, frame: { a, top, bot, draw, lit }, count: (k) => 0..1, lift })`, `L.nineOf24(hud, 'card' | 'recap')` -> `draw({ a, rule, dy })` |
| `chart.js` | `L.CHART` (FIELD, SPEED 180, the three strokes, HEAD_R, MARKS: chapter 1's world marks and stanza), `L.siren(x0, v, yLo, yHi)` -> `{ pts, at(ts), d(upto), offset(off, upto), dashes(upto) }`, `L.keepFill`, `L.rangeChart(svg, { typeLayer })` -> `{ column, path(place), draw({ place, a, px, dim, keep, column: {...}, field: { x1, a }, zones, siren: { plain, trill, ng: { a, upto, lit } }, head: { a, ts | x, y, lit, ring, color, scale } }) }` |
| `bench.js` | `L.KEY`, `L.key(hud)` -> `draw({ a, entries: (i) => ({ a, scale }), summary: { a } })`, `L.sample(parent, 'oo' | 'trill' | 'ng', { x0, x1, y })`; `L.BENCH` (with **`PIVOT`**, the point that centres `b14`'s pair in the grown panel, computed from the boxes, and `big(box)`, a small box at twice its size about it), `L.workbench(hud)` -> `draw({ a, grow, lips, side, lipsR, brrr, b13, b14, q, text, T, flutter, tongue, nose, close, palate, qScale, qLit, **sideOn**, **tongueOn** })` (fix round 01: the type comes and goes on its own once it has landed; fix round 02: the drawings scale about `PIVOT`, the `b13` grow carries no drawing and the side view draws on grown, `sideOn` its outline's draw-on, `tongueOn` its tongue's fill); `L.lips(svg)`, `L.sideView(svg)` (each `draw({ box, a, ... })`) |
| `range.js` | `L.RANGE` (x 962, the drift's two sequences, TICK, WORDS), `L.RANGE.drift(t, t0)` -> `{ top, foot, ghosts, home }`, `L.rangeBracket(svg)` -> `draw({ a, draw, drift, dim })` |
| `gauge.js` | `L.GAUGE` (`fill(n)`, `len(n)`, `climb(ts)` -> `{ n, k }`, `demo(t, t0)`, WORDS, LEAST, CHIP), `L.pushGauge(svg, { typeLayer })` -> `draw({ a, bar, barA, fill, tick, words, print, dim, trace: { a, k, n, hair, x0, len, place, r, least } })` |
| `bands.js` | `L.BANDS` (`x(i)`, `top(i)`, `foot(i)`, `cx(i)`, COLUMN, TAGS, WORDS, `stepOut(t, t0)`), `L.bands(svg)` -> `draw({ a, out: (i), open: (i), bands: (i) => ({ a, lit, stretch }), names: (i), beads: (i) => ({ a, lit, scale }), overlaps: (k), t, rings })`; `L.SINGERS` (with **`ROWS`**, the one bar's semitone rows: 27 rows on the 18 px pitch, 4 px gaps; each span fills its own rows), `L.singers(svg)` -> `draw({ a, up, part, ends: 's9' | 's12', tags: (i), lit: (i), brackets: (i) => ({ a, draw }), labels: (i) })` |
| `mixup.js` | `L.MIXUP` (PANEL, ROW1, ROW2, FIGURE, SHRINK), `L.mixupCard(under, hud)` -> `draw({ a, panel, row1: { a, line }, row2: { a, parts: (j) } })`, `L.beliefRow(svg, { text, x, y, size, family, underline, q, check, anchor })` -> `{ end(), draw({ a, line, qA, qScale, check, lit, dashes, litBy, dx, dy }) }` (every dashed guess of Tavi's) |
| `guide.js` | `L.GUIDE` (x0 900, x1 1700, `y(j)`, SPEED, HILLS merc 2, tavi 14, viewer 8, PAIR, HEAD_R 5, TAG, SMALL, LABELS, `hill(j0, rect)`, `silent(t, t0)`, `headA(t, tIn, tOut)`), `L.guide(world, { typeLayer })` -> `draw({ a, px, keep, rect, lines: { a, draw, alpha }, litRow: { j, a }, hills: { merc, tavi, viewer: { a, j0, upto, lit, color } }, head: { a, j0, ts, color, scale }, tag: { a, scale }, small: { a, draw }, labels: { merc, tavi, swap } })` |
| `turn.js` | `L.TURN` (KICKER, TITLE, CARE, LISTEN, YOURS, FEEL, DOC, NOTICE), `L.TURN.rings(t, times)`, `L.TURN.reading(t, runs)`, `L.careCard(hud)` -> `draw({ a, panel, comfort: (i) => ({ a, lit }), rings: (i) => ({ a, draw, fill, scale }), stop: (i), t, echo })`, `L.feelBlock(hud)` -> `draw({ a, question, capsules: (i) => ({ a, outline, textA, fill, lit, scale }), line: (k), doc: { a, lit: (i) }, reading })` |
| `recap.js` | `L.RECAP` (**CUT** `{ a, rows, x0, x1 }` (its rows are also `CUT_ROWS`, HANDOFFS' name), `toCut(u)`, `glide(u)`, FIELD, QUESTION, ANSWER, GUESS, REST, PRACTISE, DRIFT, `drift(t, t0)`, `leave(t, t0, k)`), `L.panel(svg, { x0, y0, x1, y1, r, sw })` -> `draw({ a, y1, dy, lit })`, `L.glyph(svg, 'three' | 'pair' | ..., { x, y })`, `L.restCard(hud)`, `L.practiseCard(hud)` -> `draw({ a, dy, panel, lit, items: (key) => ({ a, lit, u, parts }) })` |
| `grid.js` | `L.GRID` (the eight beats, NUM, CLAP, ROW, Q, WORDS, CARRY, END), `L.GRID.carry(T, t0)`, `.linesIn(T, t0)`, `.shrink(T, t0)`, `.place(u)`, `L.grid(svg)` -> `draw({ a, lines, place, px, numbers, claps: (i) => ({ a, scale, lit }), carried, row: { a, draw }, q: { a, scale } })`, `L.lockup(parent, { x, y0, h })` -> `draw({ wipe, a })` |
| `folds.js` | `L.FOLDS` (PLACE (1380, 440), STRETCH, SHIMMER, LABEL), `L.folds(svg)` -> `draw({ a, cx, cy, s, state, vib, T, grow, outlineA, outlineLit, stretch, fastFrom })` |
| `hosts.js` | `L.HOSTS` (corners, small, mercRight, end, FEET, BODY, GLOW, SIZE, **SLIDE_RIGHT**), **`L.HOSTS.slideOutRight(at, who)`**, **`.slideRightX(t, at, who)`**, `.resize`, `.toPlace`, `.hops(at1, at2, size)` (each with its arc, **`.hopLift(size)`**), `.endMoves`, `L.carry`, `L.mercBox(x, feetY, size)`, `L.merc`, `L.mercGate(layer, { sid, pass, tag, x, feetY, size, base, moves: [{ at, dur, x, size, ease, lift, air }], leap, root, glow })` -> `draw(t)` (the body box, or `null` while unseen; the floor light on the chunk's `floor.off` frames), **`L.HOSTS.floorLight`**, **`.floorSize`**, **`.FLOOR_PAD`**, `L.mercMirror`, `L.HOP`, `L.LEAP` |
| `lesson.css` | the palette and type tokens (`--ink`, `--ink-2`, `--chrome`, `--gold`, `--amber`, `--card-ground`, `--font-*`), the layer classes |

Kit labs, one page each in `lab/kit-src/` (stills, clips and proofs in `lab/kit-<name>/`):

| Page | Shows | The board's stills on it | Clips (60 fps) |
| --- | --- | --- | --- |
| `column` | frame 0's look, the push to F-col, the beads to the bracket, the change to lines, the two words, the hatch, the label's switch, the pull, the zones dim; P3 and the move to P4 | 1a, 1c, 7c, 8b | the push and the change to lines |
| `slice` | the tune drawn as it plays, the gold frame closing, the count, the lift and the slide, the chip by Merc; the return at P4; PR | 1f, 1g, 1i, 8h, 12d | the lift and the slide |
| `chart` | the opening, the note to the field's edge, the siren under its slow zoom, the marks and plates, the stanza; the three strokes at F-listen; the dim state | 5b, 5d, 5e, 5f, 6i | the siren's sweep |
| `bench` | the key, the workbench small and grown (its drawings scaling with it), the lips, the side view (tongue, arrow, palate), the open question | 6c, 6g, 6i, 6j, 6k | the grow |
| `range` | the growth to P3, the range's bracket, the drift and its ghost ticks | 7c, 7d | the drift |
| `gauge` | the move to P4, the bar, the demo, the climb under its slow zoom, the trace, "least", the term's chip, the shrink to the card's figure | 8c, 8g, 8h, 8j | the climb |
| `bands` | the outlines stepping out, the names, the beads and their rings, the one bar, its parting, the brackets, the soft ends' stretch, the overlaps | 9b, 9c, 9g, 9i, 9j | the step out; the bar parting |
| `guide` | the lines, Merc's hill drawn, the tag, F-turn, the silent glide, the small hill, the two models, the merge, F-sing and the viewer's window, the pull, the matched cut and the glide; the lit row and the label switch (by numbers, no still) | 10b, 10e, 11a, 11c, 11f, 11n | the head between hills; the viewer's sweep |
| `turn` | the kicker, the care card and its six rings, the listener's line, the stop line, the feel block, the doctor lines and the reading line, the noticing line | 10e, 11f, 11j, 11k, 11l, 11m, 11n | the rings; the reading line |
| `cards` | the mix-up card, the recap's three questions on their drawings, the rest and practise cards, the drift, the carry, the grid, the hook, the shrink, the end card | 8j, 12a, 12b, 12d, 12e, 12f, 12h, 12k, 13a, 13b, 14 | the carry; the shrink |
| `folds` | the folds growing from a ring (scaled with it), the stretch, the faster shimmer, the ease back, the three states | 4c, 4d | the grow; the stretch |
| `room` | every framing at rest and every move at its own length, the hosts' stand-ins and their slide out, the matched cut's room | (HANDOFFS § Framings, by its own rows) | the whole page |
| `hops` | Merc's two hops on his rendered S12 chunk, carried 590 px each on their arc and ending at touchdown, the root cancelled, the floor light the kit's | (12, `break`) | the whole page |
| `leaps` | both leaps on their rendered S2 chunks, from opposite edges, with the floor light the kit's | (2, the title's end) | the whole page |
| `legacy` | Lesson 6's tune chart and anchor board after KIT-HYGIENE 5, 11 and 12 (not loaded by the film) | - | - |

`lab/kit-frame0/COMPARE.md` is frame 0 against Lesson 6's last tease frame, the drawing and (fix
round 01) the hosts. `bash
lab/kit-src/prove.sh <name>` runs every proof of a kit page (do not run it on a page you did not
change).

Known in the kit, and for the director (also in `lab/KIT-NOTES.md`):

- The bracket's three ticks are 12 px, centred on it (`tools/board-geom.py`'s 678 to 690); HANDOFFS'
  prose says 10.
- The lip trill's key sample is the path's own dash (LEAD-ANSWERS 116): fifteen dashes of 5.2 px and
  fourteen gaps of 3 px fill its 120 px (HANDOFFS' 15.6 and 9 px are the old sample's).
- The workbench grows with its drawings (LEAD-ANSWERS 109), about `L.BENCH.PIVOT` (1732, 764), the point that
  centres `b14`'s pair in the grown panel, computed from the kit's boxes (LEAD-ANSWERS 131): `b13`'s panel grows
  empty and its side view draws on at the grown size, x 792 to 1192, y 310 to 610 (127.50 to 128.90, LEAD-ANSWERS
  130), its type 12 px right of it at x 1204; `b14`'s side view in the same place and its lips, which come back at
  its right as it grows, x 1248 to 1608, y 310 to 610; "partly closed" under the two, centred x 1200, baseline 660.
  HANDOFFS § The workbench has these numbers; `tools/board-geom.py` holds the kit's.
- The slice at rest in the hatch stands six lines up **and 6 px off them** (its frame's top at world
  y 288, 176 on screen at F-col); HANDOFFS' y 294 (184) is the line it stands over.
- At frame 0 the bracket is Lesson 6's (two end ticks, 10 px, pointing at the column); each tick
  becomes a centred 12 px tick as its bead arrives, and the middle tick comes with the middle bead.
- The hatch near a host fades about the body's nearest corner (one radial fade), not round the whole
  box: at F-listen it is exact to a few per cent over the 36 x 8 px corner the board names.
- The practise card's glyph: its last dot's edge is at x 302 (its centre at the board's x 298).
- The lockup's art is 378 px wide in its 454 px box, as in Lessons 5 and 6.
- The hosts are stand-ins on the kit labs made before the passes (`room`); `hops` shows Merc's
  rendered S12 chunk, `leaps` both S2 chunks, `lab/kit-floor/strip.png` the leaps and hops beside the raw passes, and `lab/kit-frame0/` shows both hosts' first frames against Lesson 6's.
- The note's flight in (`L.TITLE.arrive`) stands at (927, 569) at the S1 to S2 cut, 3 px from
  HANDOFFS' provisional (926, 566): it lands on the title's bead where the title's 4 % zoom puts
  it, (1063, 647), not on the unzoomed (1060, 640). The flight out (`L.TITLE.flight`) stands at
  the board's (490, 613) at its cut (`lab/kit-probe/TITLE.md`). Neither is on a rendered still
  yet: group A's first lab shows both.

## Proving a scene

From the film's root (`P`). Every heavy job (a check, a lab still or clip, measure.py, a probe) goes
through the scratchpad's heavy helper, one at a time: other heavy jobs share this machine. Disk is
short: keep PNG stills only where you measure them (JPEG otherwise), keep clips short, and delete
your own intermediates (`lab/<scene-id>/proj`, `snap`, a clip's frames) once they are measured.

```bash
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_EXTRACT_CACHE_DIR=/dev/shm/<you>-extract
$S/bin/heavy npx --yes hyperframes@0.8.97 check                          # 0 errors
$S/bin/heavy node tools/lab.mjs <scene-id> 0.0,1.2,3.4                   # stills: lab/<scene-id>/still-<t>.png
$S/bin/heavy node tools/lab.mjs <scene-id> --clip --from=12 --len=4 --fps=60      # the film's rate, for measure.py
$S/bin/heavy python3 <repo>/.claude/skills/motion-designer/scripts/measure.py render lab/<scene-id>/clip-12.00.mp4 --out lab/<scene-id>/measure
$S/bin/heavy node tools/clearance.mjs <scene-id>                         # type against strokes and beads every 1/60 s of the scene: 0 failures
$S/bin/heavy node tools/seek-order.mjs <scene-id> "<target,earlier,earlier>" [--dom]   # 0 px; --dom names what differs
$S/bin/heavy npx --yes hyperframes@0.8.97 check lab/<scene-id>/proj --at=<t1,...,t5>   # contrast of the settled labels (run lab.mjs with no window first: a clip's project is cut to its window)
python3 tools/clock-lint.py compositions/<scene-id>.html                 # no typed seconds: prints nothing
python3 -I tools/board-clock.py --scene <scene-id>                       # every cue and word of your scene, both clocks
python3 -I tools/board-geom.py --dump <row>                              # one still's boxes, the board's, in screen px
python3 -I tools/board-geom.py --tight                                   # the board's clearances; a change to a place is checked here
python3 -I tools/board-sweep.py                                          # the 0.4 s landing rule and every word a row keys
rm -rf /dev/shm/<you>-extract                                            # after every render: the hosts' extracted frames
```

A window that does not start at 0 is rendered from the scene's start and cut: a 4 s clip 40 s into a
scene costs 44 s of frames. `check`'s contrast audit measures every text box against the pixels
behind it at the times given (up to five a run). A snapshot does not show a video inside a scene
(trap 5): stills with a host come from `--clip --stills`. Compare a handoff frame against HANDOFFS
with `board-geom.py --dump` on the same row; the kit's lab pages tag each element with the board's
name (`L.B`) and `lab/kit-src/probe.mjs` reads them: copy that pattern for a scene's own probe.

Before you hand a scene back: clock-lint prints nothing; the handoff frames match HANDOFFS to 2 px
(stills at your first and last frames); every framing your scene uses lands where HANDOFFS
§ Framings says; every moment STORYBOARD § Build checks names for your rows is on a still or a clip
at its time; the 60 fps clip passes measure.py (no hold where the board has motion); seek order is
0 px on a late frame after two earlier ones (first: every frame after a push, the matched cut's
first frame, every line that fades to nothing); `tools/clearance.mjs` reports 0 failures over every
second of the scene; no settled label under 4.5:1. Report the files you wrote, the anchor you chose
for each row and why, anything you could not build as written and the nearest you built, and the
still and clip paths.

## Builder splits

Effort is agent build time including lab proofs: S about an hour, M 1 to 2 h, L 2 to 4 h, XL 4 to
6 h. The points (in brackets) weigh the splits. Lengths are the scratch clock's.

| Scene | Length | Effort | What makes it so |
| --- | --- | --- | --- |
| s01-cold-open | 46.51 s | XL (6) | frame 0 on Lesson 6's pixels, Tavi's belief, the push to F-col, the beads to the bracket, the change to lines, the two words and the hatch, the predict's pills and ring, the tune drawn as it plays (signature 1), the gold frame and its count, the lift and the slide, the pull, the chip by Merc, the hook, the slide out, the note's flight (`L.TITLE.arrive`) |
| s02-title | 3.60 s | S (2) | the series' title (`L.TITLE.build`), the carried hook leaving with the type, the column's lines coming up, both leaps in, the flight across the cut |
| s03-promise | 9.64 s | M (3) | the note landing with its ring, the glide and the wander, three labels, six small outlines |
| s04-recall | 13.43 s | M (3) | card 01 over the dimmed column, the lines lighting foot to top, the hop, the question and its ring, the folds from a ring, the stretch, the answer's switch |
| s05-siren | 32.69 s | L (4) | the chart's opening beside the folds, the note to the field's edge, the siren under its slow zoom (signature 2), the marks and their plates, the stanza, chapter 1's care card |
| s06-sounds | 61.33 s | XL (6) | card 02, the key, the workbench small and grown three times with its two drawings, the predict, the trill's dashes and "ng"'s pair on one path under the slow zoom held 23 s, the open question, the hosts to Small |
| s07-range | 24.83 s | M (3) | card 03 over the hidden panel, the field closing, the growth to P3, the range's bracket, the drift and its ghost ticks, the two chips |
| s08-middle | 66.25 s | XL (6) | card 04, the move to P4, her belief, the gauge and its demo, the predict, the climb under its slow zoom (signature 3), the kind line, the term's chip and its tie, "least", the slice's return, the shrink into the mix-up card |
| s09-types | 49.76 s | L (5) | card 05, the six outlines stepping out, her two tags, the names and beads, the one bar and its predict, the parting, the brackets, her summary lit part by part, the bands back, the stretch, the overlaps |
| s10-sing | 32.86 s | L (4) | the "Sing it" card, the guide's lines and Merc's hill drawn behind the head, the tag, the kicker, the care card and its six rings, the listener's line, the hosts back to Corners |
| s11-your-turn | 110.47 s | XL (6) | the push to F-turn, the silent glide and its labels, her two questions and the small hill, the two models, the merge, the push to F-sing, the viewer's window, the pull with the guide going, the feel block, the doctor lines and the reading line, the noticing line, the rise onto the cut's rows |
| s12-recap | 79.19 s | XL (6) | the matched cut and the glide, three questions on their drawings (the hill, the slice, the bar and its parting), the rest and practise cards, Merc's two hops, the drift, the carry's start |
| s13-next | 12.69 s | M (3) | the carry's end, the grid's lines, numbers, claps and dashed row, the tease line, Lesson 8's hook, the shrink's start |
| s14-end | 6.20 s | S (2) | the shrink, the lockup's wipe, the address and the free line, the hosts' end moves, the zoom to F-end |

Groups (STORYBOARD § Scene table): A s01 to s04 (14 points), B s05 to s07 (13), C s08 and s09 (11),
D s10 and s11 (10), E s12 to s14 (11).

This machine is shared, and every heavy job goes through the heavy helper. So **one builder per
group, two at a time**: A and B first, then C and D, then E, each next group starting as a slot
frees. Every cross-group handoff (A to B on `o3`, B to C on `act4`, C to D on `sing`, D to E on
`recap`) is a fixed frame in HANDOFFS § The cuts, so no builder waits on another; the matched cut at
`recap` carries the guide's lines on their pixels, and both builders draw them from the kit's one
definition (`L.RECAP.CUT`, `L.RECAP.toCut`, `L.RECAP.glide`). The curves that cross a cut inside a
group are the kit's, from film time: `L.TITLE.arrive` and `L.TITLE.flight` (A; HANDOFFS marks both
provisional: `lab/kit-probe/TITLE.md` gives where each stands at its cut by the kit's curves, and A's first
lab shows both on a still), `L.GRID.carry` and
`L.GRID.shrink` (E). Between waves the director promotes into the kit what two groups wrote alike,
and says so in the next builders' brief.
