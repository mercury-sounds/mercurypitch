# Tool changes

These tools came from Lesson 5's film project (`l5film/tools/` in the session scratchpad) on 20
November 2026 at 15:29, as they stood then, with Lesson 5's film still in its final passes. The
sha256 of each of Lesson 5's tools at the copy is in `tools/l5-tools.sha256`; when this step ended
every one still matched, so nothing had moved under the copy. Every change made for Lesson 6 is
logged here, newest first: the date, the tool, what changed and why. A change that alters output
says which outputs to regenerate. Lesson 5's history stays in Lesson 5's own `tools/CHANGES.md`,
as Lesson 4's stayed in Lesson 4's.

Environment variables, the same names as Lessons 1 to 5: `MERCURYPITCH_REPO`, `TTS_PYTHON`,
`KOKORO_MODEL`, `KOKORO_VOICES`, `ESBUILD_MODULE`, `PLAYWRIGHT_MODULE`, `CHROMIUM_PATH`, `MIX`. This
project has no Python environment and no models of its own: it uses Lesson 5's by path, and
installs nothing.

```bash
S=<the session scratchpad>; P5=$S/l5film
export KOKORO_MODEL=$P5/models/kokoro-v1.0.onnx KOKORO_VOICES=$P5/models/voices-v1.0.bin
$S/bin/heavy $P5/.venv/bin/python tools/cues.py      # speak what changed, then the clock (heavy)
MIX=voice python3 -I tools/gen-root.py               # the scene table, the root, the placeholders
python3 -I tools/script-md.py                        # SCRIPT.md, the clock as a script
python3 -I tools/script-draft.py                     # SCRIPT-DRAFT.md, with pictures and facts
python3 -I tools/facts-check.py                      # the sounds and counts against the page's code
HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 $S/bin/heavy npx --yes hyperframes@0.8.97 check
```

Every heavy run (a render, a Chromium pass, `check`, the Kokoro run) goes through the scratchpad's
heavy helper on this shared machine, one at a time.

## 2026-11-21 (Lesson 6, the kit's final touch: calls 84 to 93)

LEAD-ANSWERS 84 to 93 (DECISIONS 171 to 183). Regenerate every lab's `CLEARANCE.md` (done). Both
board checks and the sweep: 0 failures.

- **clearance.mjs: what ends under 12 px fails, and every second is covered** (LEAD-ANSWERS 90).
  A pair under `--min` now fails when it comes closer in the middle of a window than at both ends
  (motion, as before) or when it ends a window under `--min` having started it at `--min` or more,
  or absent (arrives); a pair under `--min` through a whole window is still listed, not failed.
  Windows are half-open (the last sample 1 ms before the window's end, so a lab's cut there
  belongs to the next window), and any part of [0, D] a page's windows leave out is added as a
  window of its own. The approach's layer is measured (it was skipped; circles over 400 px still
  are: the field, the bead once it fills the frame). Distances are taken to 0.001 px (the ink
  model's float noise read 11.999996 for a 12.0). The report and the console list every pair from
  12 to 13 px; the console prints `FAIL motion|arrives`.
- **board_lib.py: the ♯ as the kit now sets it** (LEAD-ANSWERS 86). `measure()` for music sets
  the ♯ at 1.06 of the size (was 0.92), adds 0.06 of the size after a capital in serif, and grows
  the ink by half the stem stroke (0 in serif; 0.8 px at 48 px in Outfit 600, by size and weight
  over 400).
- **board-geom.py: the moved marks and the modelled ones.** A pill's check stands 12 px from its
  outline (`check_of(..., gap=12)`, ink geometry; 8g's centred between its pills, 8.5 px each
  side); "higher" at x 319 and the arrow's head modelled (its two 10 px arms); the ruler's ticks
  modelled (10 px at each row line between) and the ladder's C, E, G column at x 271 (was 274);
  the 13th link at the line's weight (3 px) ending at its dashed ring's outer edge, and the ring
  (r 14.25, 2.25 px); card 2's two ticks gone.

## 2026-11-21 (Lesson 6, calls 78 and 79: strokes to their outer edge)

LEAD-ANSWERS 79 (DECISIONS 169). Nothing regenerated; both board checks: 0 failures.

- **board_lib.py: a stroke is measured to its outer edge.** `R(..., out=)`: an outline stroked
  outside its box; a clearance to it from outside is less by `out`, while type inside its own
  outline (`own`) still measures to the box. `C(..., w=)`: a stroked ring; its ink reaches
  r + w / 2 (`bbox` too). `beads(..., w=)` passes it on. `capsule(..., out=)` defaults to the kit's:
  1.5 px for a chip (pad 14 or less), 2 px for a pill or capsule. `xf`, `pulsed` and `about` scale
  both.
- **board-geom.py: the outlines and the moved pairs.** The stairs' rims and the four panels
  `out=2`; the dashed rings and beads (S1's copy, S8's swap) and every ring timer `w=3`; the
  letters over the treads at tread - 16 (459, 399); 7d's question at 646; 7k's switch as one
  capsule (`out=1.5`) with its shared edge a 1.5 px line; 8g's pills centred 255 and the kind
  line at 319; 11j with the voices' lines (they stay to 442.10) and its label at 647.

## 2026-11-21 (Lesson 6, the kit's fix round after kit critic 01)

LEAD-ANSWERS 69 to 77 (DECISIONS 146 on). One new tool and one tool's data; nothing regenerated
(the board clock, the scene table, `assets/scenes.js`, the root and the placeholders are as they
were).

```bash
$S/bin/heavy node tools/clearance.mjs kit:<name>                 # a kit lab page: lab/kit-<name>/CLEARANCE.md
$S/bin/heavy node tools/clearance.mjs <scene-id> --windows=a-b   # a scene: lab/<scene-id>/CLEARANCE.md; exit 1 on a collision
python3 -I tools/board-geom.py                                   # 62 stills, 22 pulse peaks, 17 echo rings: 0 failures
python3 -I tools/board-sweep.py                                  # 0 failures
```

- **clearance.mjs (new): the pixel clearance probe** (LEAD-ANSWERS 70). In Chromium with the
  film's fonts and the kit, as `lab/kit-src/probe.mjs`, it steps a page every 1/60 s through its
  windows (the page's `window.__clearance[id].windows`, or `--windows`) and pairs every visible
  type box (its ink, from `L.measure`, the board's model, mapped by the text's screen matrix: a
  flip, a pulse, the camera and a float layer included) with every visible stroke, bead and ring
  (sampled every 4 px along its length, half its stroke wide) and every other type box. A pair
  closer than 12 px in a window's middle than at both of its ends is a collision made by motion
  and fails (exit 1); a pair under 12 px at a window's end is a still's clearance, listed for the
  board. Not geometry: fill-only rects (rows, plates, panel fills), the room's far, under, near,
  back and vignette layers, the approach's own layer, a circle over 400 px, anything under 12 %,
  a lab's annotations (`data-clear-skip`, the labs' note line). A text and the strokes of its own
  capsule or belief row (`data-own`) are one unit; a text on a plate is not paired with strokes.
  Writes `CLEARANCE.md` and `clearance.json` beside the page's stills. Heavy (one Chromium).
- **board-geom.py: the fix round's numbers** (data only; `board_lib.py` unchanged). The 13th gap's
  link (band 1's last bead (1010, 196.25) to How's pitch one column on (1130, 241.25), 1.5 px) is
  on screen in 6e to 6i; the leap's label at (1180, 678) as before, and "a tone" and "a semitone"
  beside their pairs (x 1610, baselines 235 and 403); a travelling number is three flights, as the
  kit moves it (its drop down the specimen's left column, its shrink to 48 px along the strip's
  baseline over the first 160 px, its slide at 48 px into its gap), each checked against
  everything on screen; the mix-up card's rows 1b and 2b at baselines 289 and 469 (3 px lower:
  `--tight` now reads 15.5 and 15.9 px for rows 1 and 2, 12.9 px for the better idea).

## 2026-11-21 (Lesson 6, storyboard v2.1: measured type, after storyboard critic 02)

The board's touch-up (DECISIONS 109 to 121; LEAD-ANSWERS 51). Only the three board tools changed;
they render nothing, read no network and write no file, and none is heavy. Nothing was
regenerated: the board clock (`tools/board-cues.json`), the scene table, `assets/scenes.js`, the
root and the placeholders are as they were. They now need Pillow with FreeType and raqm (12.3
here, under the system `python3`).

```bash
python3 -I tools/board-geom.py            # 62 stills and 22 pulse peaks on measured type; exit 1 on a failure
python3 -I tools/board-geom.py --tight    # the same, listing every clearance from 12 to 16 px
python3 -I tools/board-sweep.py           # 193 landings, 204 word-keyed times; exit 1 on a failure
```

- **board_lib.py: type is measured.** `measure()` reads `assets/fonts/` with PIL at 400 px and
  scales: a string's advance and its ink left, right, above and below the baseline (Outfit 600
  with `tnum`, Inter 400 at its optical size, JetBrains Mono 500 with .18 em tracking, Instrument
  Serif italic; a sharp in Noto Music at 0.92 of the size, raised 0.3 em, as `L.spell`).
  `metrics()` gives a family's cap height, x-height, ascender and descender. A `T`'s box is its
  measured advance by its own ink; a `Para`'s runs from its first line's ink top to its last
  line's ink bottom. `T` takes a weight. `capsule()` is the measured advance plus two pads, 54
  high by default, its baseline from `cap_base()` (the family's ascender and descender centred on
  the capsule's middle line). New: `end_of()`; `T.pulsed()` (1.2 about the left baseline),
  `T.about()` and `R.about()` (about a capsule's centre), `C.pulsed()`, `R.centre()`. `check()`
  lists type 12 to 16 px inside its own outline under `--tight`, and leaves two lines of one text
  (`own` starting `text:`) to their own leading. `flight()` is now a straight move from p to q
  with its size going from s0 to s1, checked only where it is on screen (`out_by`, `in_from`).
- **board-geom.py: v2.1's numbers.** Every still moved to measured type (STORYBOARD's "what
  changed" table lists what moved, HANDOFFS every number). New: `pulse()`, a still at a counted
  pulse's peak (22 of them); `Mark`, a contour mark's glyph and word as one object; `ring_after()`,
  a ring timer 16 px after its line's measured end; `mid()` and `cap()`. Chapter 2's travelling
  numbers are checked as two 90 px straight moves each, with the nearest clearance of each move
  and the critic's one straight line printed as notes. "an octave up" and "+3 semitones" stand at
  one x (`XS`, after the longer D line), so they do not move when the lines change. The run's
  last line counts stills and pulse peaks apart.
- **board-sweep.py: the board's new times.** Strip 1's four numbers at 154.32 and the six at
  156.05 (were 155.40 and 156.25); 7b's letters at 169.12 (were 167.90); "Your turn." at 356.26
  (was 356.00); the guide's six names land at 358.45 (new: 193 landings).

## 2026-11-21 (Lesson 6, the hosts' passes on the scratch clock)

For the Merc step (DECISIONS § "The hosts' passes on the scratch clock"). Two builders: the first
adapted the Merc tools, wrote the shots and ran the render queue, and stopped on a usage limit
before logging its tool changes; the second checked every render, proved the joins, measured the
hosts' reach, made the contact sheet and wrote the guide. The first builder's changes are logged
below from a diff against Lesson 5's copies (`tools/l5-tools.sha256`, which Lesson 5's tools still
match). Only `tools/merc-*` changed; no other tool was run or regenerated. Outputs: `merc/shots/`
(four shot files), `assets/merc/` (25 WebMs with their sidecars, the passes' home as in Lesson 5,
and `roots.js`), `merc/render.log`, `merc/PASSES.md` and `merc/review/` (verify.md, joins.md,
extents.md and .json, contact-sheet.png, hops.png). None of the 25 renders needed doing again.

```bash
python3 -I tools/merc-shots.py --check           # the shots against the cues: exit 1 if one would change
setsid nohup python3 tools/merc-queue.py > merc/queue.out 2>&1 &   # renders what is missing (heavy, one at a time)
$S/bin/heavy python3 -I tools/merc-verify.py     # every file rendered, whole and decodable
$S/bin/heavy python3 -I tools/merc-joins.py      # the join proof
python3 -I tools/merc-roots.py                   # assets/merc/roots.js
$S/bin/heavy python3 -I tools/merc-extents.py    # the hosts' reach, before merc-passes.py
python3 -I tools/merc-passes.py                  # merc/PASSES.md
$S/bin/heavy python3 -I tools/merc-sheet.py      # the contact sheet; --hops for the hops frame by frame
```

- **merc-shots.py: Lesson 6's three performances** (first builder). `PASSES`: the m01 pair at 300
  from frame 0 to the board's 40.10 (0.15 s after the hook's slide), m-orange from `b4a` - 1.38 and
  m-blue from `b5` - 1.38 to the film's end + 0.1 s, Merc's two hops in `break` (+ 0.60 and 0.65 s
  later, the `stops` light at 0), Tavi's end-card hop from `end` + 0.05 (a cue, where Lesson 5 had
  a typed board time). The sung notes come from `tools/facts-check.py`'s `SOUNDS` (FACTS 82), for
  every `sound` cue, in place of Lesson 5's hand table and `sings` lists; a sung note ends 0.04 s
  early only when the next follows at once. `QUIET` is every `pause` cue, with an assert that the
  brief's holds are among them, and `check_pauses` asserts `idle` and arcs 0 on every frame of
  every pause. New: `turns` (4a: Tavi's `listen` from `b4a` to the board's 54.20, then a listening
  idle), `watch` (the lift: the eyes held on the figure), the eyes held on the singer while the
  other host sings, no `listen` to a line already running when a host comes in, `CHUNK_SIZE`
  `s14-end` 400 and `CHUNK_SIZE_FINAL` `s13-next` and `s14-end` 400. Lesson 5's
  `keep_before_beat`, `demo_cents` and `run` are gone. It leaves no `__pycache__`. `--final` is
  Lesson 5's profile; its docstring notes what it does not have yet (Lesson 5 DECISIONS 245's
  breath in before a host's own sung sound). Output: `merc/shots/*.json`.
- **merc-queue.py** (first builder): `END_SCENE` `s14` for `--order=final` (Lesson 5's was `s15`);
  the dumps' path in its docstring.
- **merc-pass.mjs, merc-joins.py** (first builder): paths only. Stills and dumps in `merc/lab/`
  (Lesson 5: `lab/merc/`), `joins.md` in `merc/review/` (Lesson 5: `review/merc/`), this step's own
  folder. What a pass renders is Lesson 5's: the encoder, the pre-roll, the crescent guard, the pin.
- **merc-roots.py** (first builder): its comments name `m-blue-s12`, the hop chunk.
- **merc-passes.py: Lesson 6's guide.** First builder: the paths, the text, the moments, the scene
  table and the host list rewritten for this film; the hops' beat and the slide-out read from the
  cues; `merc/review/extents.md` included when it exists. Second builder: the decisions cited by
  their section, not by numbers no decision had; the joins and `verify.md` cited; the leaps' times
  as rendered against the board's, from the shots (it had "lands 0.80 s before" where 0.79 is
  rendered, and called the settle a landing); a note on the cut on `end` (S13's 225 px renders
  against S14's 300 px). Output: `merc/PASSES.md`.
- **merc-sheet.py: Lesson 6's moments** (first builder: the rows, and one decode a chunk for every
  still). Second builder: the o1 talking and listening stills (and the S1 placement) moved from
  `o1` + 2.0, which fell in the line's own pause after "changes," with the mouth shut and no arcs,
  to "different" + 0.15; the sixth row's title names `count-f`. Output:
  `merc/review/contact-sheet.png`, `hops.png`.
- **merc-extents.py (new**, first builder): every frame of every pass decoded once, its reach by
  what the host is doing, for the scenes' keep-outs. Second builder: the renderer's root x is
  cancelled on every frame, as a scene cancels it; left in, the 0.6 s after the second hop, when
  the root eases back from +0.38, read as Merc reaching 0.438 S to his right (1421 px at Merc
  right) where he reaches 0.367 S. No "-0" in the pixel table. Output: `merc/review/extents.md`,
  `extents.json`.
- **merc-verify.py (new**, second builder): for every chunk the shots call for, the WebM and
  sidecar exist and are newer than the shot and the bundle; the sidecar matches the chunk and the
  pin; ffprobe gives VP9, the drawn square, `alpha_mode=1` and the fps; the whole file decodes
  clean to exactly the range's frames, each with transparent corners and a body, no more than 3
  identical in a row; and each dumped frame is where the WebM has it (on the pixels that tell two
  neighbouring dumps apart, since the coding error is ten times one frame's change). Output:
  `merc/review/verify.md` (`--quick` skips the decode and only prints). Run it after every queue,
  the final run's too.

## 2026-11-20 (Lesson 6, storyboard v2: the board's own checks)

Three files are new, for the storyboard's fix round (DECISIONS 84). They render nothing, read no
network and write no file; none is heavy. No other tool changed, and nothing was regenerated: the
board clock (`tools/board-cues.json`), the scene table, `assets/scenes.js`, the root and the
placeholders are as they were.

```bash
python3 -I tools/board-geom.py            # every still's clearances, flights, echo rings, type under 30 px; exit 1 on a failure
python3 -I tools/board-geom.py --tight    # the same, listing every clearance from 12 to 16 px
python3 -I tools/board-geom.py --fill     # the frame-fill table (markdown), for STORYBOARD § Camera plan
python3 -I tools/board-geom.py --dump 9m  # one still's boxes in screen px (the start of a still's name)
python3 -I tools/board-sweep.py           # the 0.4 s rule, the rows' times, the word keys, the rows' cues; exit 1 on a failure
python3 -I tools/board-sweep.py --md      # the closest-pairs table (markdown), for STORYBOARD § Build checks
```

- **board_lib.py (new): the geometry kit.** Type boxes (`T`, and `Para` for several lines of one
  text), strokes (`C` a bead, `G` a segment, `R` a capsule or a panel), chart units and `place`,
  framings, the hosts' boxes, and the checks: a still's type against the floor, the margins
  (x 120 to 1800), the hosts' keep-outs and arcs, every stroke and every other type at 12 px, a
  capsule's own inner margin; a type box moving along a route; an echo ring at its reach. The
  type model is storyboard critic 01's (`review/storyboard-01/work/geom.py`): 0.5 em a character
  for Outfit and Inter, 0.78 for the mono with its tracking, 0.4 for the serif italic, a cap top
  at 0.7 em, a descender at 0.2 em. Estimates: the lab stills measure the real fonts.
- **board-geom.py (new): the board's stills as data.** 58 stills from frame 0 to the end card,
  each a list of boxes and strokes with the hosts that stand in it, plus the three travelling
  numbers' routes, the promise's pull, the column's flight and 17 echo rings. It is the source
  of HANDOFFS.md's numbers: a number changes there first. It sets `sys.dont_write_bytecode`, so
  it leaves no `__pycache__` in `tools/`. As it stands: 0 failures.
- **board-sweep.py (new): the board's times.** The 192 landings with their rows; it reads the
  shot rows of STORYBOARD.md (between "## Shots" and the next section) and
  `tools/board-cues.json`. It fails if two landings are under 0.40 s apart, if a landing's time
  is not written in its row, if an `On "word" (time)` is not that word's time within 0.011 s, or
  if a cue named in a row's time cell starts outside the row's span. As it stands: 192 landings,
  202 word-keyed times, 104 rows, 0 failures. After the re-time: map the board's times with
  `board-clock.py`, then run it again; the geometry does not depend on the clock.

## 2026-11-20 (Lesson 6, the storyboard: the board clock frozen)

One tool changed, for the storyboard (DECISIONS 64). Nothing else was run or regenerated: the
scene table, `assets/scenes.js`, the root and the placeholders are as script draft 3 left them.

- **board-clock.py: Lesson 6's board is the scratch clock.** `--freeze` now copies `cues.json`
  as it stands into `tools/board-cues.json` (its own schema, with a note), where Lesson 5's
  rebuilt a word-rate estimate from `script.json`; it refuses if any event has no cue. The
  header and `ACT_NAMES` are this film's. `estimate()` is kept, unused, as Lesson 5's. Run once:
  `tools/board-cues.json` written, 121 events, 530.640 s, equal to `cues.json` event for event.
  Checked: with no arguments it reports +0.00 s for every act and scene, and `22.72 141.66
  183.97 390.33` map to `predict`'s end, `b12`'s "seven", `b16a`'s "semitones," + 0.25 s and
  `count-d`'s end. Never regenerate the frozen file; a script change goes through the lead, who
  moves it aside and freezes again before `cues.json` is re-timed.
- **Still Lesson 5's, for the steps that follow**: `chapters.py` (the storyboard's chapter list is
  STORYBOARD § Scene table), `merc-shots.py` and the other Merc tools (the three performances are
  STORYBOARD § The hosts' performances), `captions.py`'s `SOUNDS` (its table is STORYBOARD §
  Sounds and captions), `mix.py`'s `BED_PAUSES` (FACTS 83).

## 2026-11-20 (Lesson 6, script draft 3: the last round, after script critic 02)

One tool changed, for the director's calls 16 to 23 (`LEAD-ANSWERS.md`; DECISIONS 53 to 63).
Regenerate as at the top of this file.

- **script-draft.py: draft 3's picture notes and header.** `PICTURE` changes in six scenes
  (`s06-far`: the step's strip is F to E, and three words and the tally only; `s07-slide`: o7's
  new words; `s08-swap`: no study card; `s09-names`: the board's heading; `s11-your-turn`:
  "either way", and the doctor lines to the cut; `s12-recap`: "then tap Interval Trainer", and
  what Leap does in type), by a one-off kept as `review/draft-3-apply.py`. Output:
  `SCRIPT-DRAFT.md`.
- **tts.py, cues.py: run unchanged.** Six lines re-spoken (o7, b20, b22, b28, b39, b51) through
  the heavy helper, each with its word times (lag 59 to 116 ms); the takes of the two dropped
  lines (b24, b29a) removed from `assets/voice/` and `assets/voice-kokoro/`. The clock: 121
  events, 530.640 s (8:50.6); `PACING.md`: 153 words a minute while speaking, Merc 151, Tavi 162.
- **gen-root.py, script-md.py, facts-check.py: run unchanged.** The scene table keeps its
  fourteen scenes and first cues; `facts-check.py` still passes its 35 checks (no sound
  changed: the bed's new list is FACTS 83's, a specification `mix.py` takes up in the sound
  round, where its `BED_PAUSES` is still Lesson 5's).

## 2026-11-20 (Lesson 6, script draft 2: the fix round after script critic 01)

Three tools changed, for the director's calls (`LEAD-ANSWERS.md`; DECISIONS 39 to 52). Regenerate,
in the order at the top of this file: `cues.py`, `gen-root.py`, `script-md.py`, `script-draft.py`,
`facts-check.py`.

- **gen-root.py: the recall's first cue** (`SCENES`, line 26). `s04-recall` starts on `b4a`,
  Merc's line, where draft 1 had Tavi's `o3` (dropped). The fourteen scenes and `MARKS` are
  otherwise unchanged. Outputs rewritten: `assets/scenes.js`, `index.html`, the placeholders.
- **script-draft.py: draft 2's picture notes, header and hook time.** `PICTURE` is rewritten for
  twelve of the fourteen scenes (every one but the title and `s05-shape`), by a one-off kept
  as `review/draft-2-pictures.py`. The closing line reads the hook's end from `o2`'s own end
  (`ends`, new), since Merc's answer now follows the hook and the `hook` pause no longer marks
  it. `SAY` and the rates are unchanged. Output: `SCRIPT-DRAFT.md`.
- **facts-check.py: two sounds and one check.** `SOUNDS` gains `swapped` (the swapped version
  alone, 4.0 s) and `fourth-fifth` (the fourth, 0.6 s of quiet, the fifth, from one C, 3.7 s);
  the new check holds that sound to C4 F4, C4 G4 with the fifth a tone wider. 35 checks, all
  passing: 21 cues, 18 sounds.
- **scratch-voices.json: its note only.** `script.json`'s `voices` now give Tavi 0.78 too, so
  the two files agree; no take was re-spoken for that.
- **tts.py, cues.py: run unchanged.** 25 lines spoken (the changed and new ones) in 1 min 8 s
  through the heavy helper, every take with its word times (lag 56 to 196 ms; the two one-word
  takes, "Narrower?" and "A leap?", at 196 and 191). The takes of the two dropped lines (`o3`,
  `o13`) were removed from `assets/voice/` and `assets/voice-kokoro/`. The clock: 123 events,
  554.505 s (9:14.5); `PACING.md`: 154 words a minute while speaking, Merc 152, Tavi 163.

## 2026-11-20 (Lesson 6, pre-production: the scaffold, script draft 1 and the scratch clock)

### Changed for Lesson 6

- **gen-root.py: Lesson 6's scene table and title** (`SCENES`, lines 22 to 37; the root's comment,
  line 99). Fourteen scenes: `s01-cold-open`, `s02-title` (on `title`), `s03-promise` (`b4`),
  `s04-recall` (`o3`), `s05-shape` (`act1`), `s06-far` (`act2`), `s07-slide` (`act3`), `s08-swap`
  (`act4`), `s09-names` (`act5`), `s10-sing` (`sing`), `s11-your-turn` (`sing-d`), `s12-recap`
  (`recap`), `s13-next` (`next`), `s14-end` (`end`). `MARKS` is unchanged: this film has the same
  eight act marks, each cut 0.15 s before it. Run with `MIX=voice`, so the root plays the scratch
  voice (`assets/audio/voice.wav`). Outputs: `assets/scenes.js`, `index.html`, fourteen
  placeholders in `compositions/`. Regenerate after every `cues.py`.
- **script-draft.py: Lesson 6's spellings, pictures and header.** `SAY` maps the voice's "doh,
  ray, mee, soh, lah", "F sharp", "two A's", "on ooh" and "mercurypitch dot com slash pitch
  training" to what captions and the picture write (FACTS 80); "Doh" at a sentence's head keeps
  its capital. `PICTURE` holds this film's fourteen scenes. The closing line prints the two turns
  (`turn-d`, `turn-f`) where Lesson 5's printed its one hold. The rates are unchanged (Merc 2.32
  and Tavi 3.08 words a second, Lesson 2's voiced pace). Output: `SCRIPT-DRAFT.md`.
- **script-md.py: Lesson 6's title and spellings, and two printing faults.** A time is rounded
  before it is split into minutes and seconds: 299.99 s printed as "4:60.0" (Lesson 4's script has
  "0:60.0" from the same line; `script-draft.py` already rounded first). A sound's or a pause's
  length keeps its hundredths when it has them: a 1.55 s pair printed as "(1.6 s)". The header
  now says the clock is the scratch voices'. Output: `SCRIPT.md`.
- **facts-check.py: new, read-only.** The film's sounds as data (`SOUNDS`: every note's voice,
  MIDI number, onset and length), and 34 checks (35 since draft 2, above): the tune, the
  timings, the timbre and the voice presets against the lesson page's own code in the main
  checkout (`MERCURYPITCH_REPO`, default
  `.claude/worktrees/fix`); every sound of `script.json` against `SOUNDS`, with its length; the
  counts the script says aloud (the six gaps from every start, the F♯ line's notes, the swap,
  one leap in two lines, the letters, the octave); each start's spelling; each sung line inside
  its voice's presets. `--md` prints FACTS 82's tables. It writes nothing and exits 1 on a
  failure. All 34 pass today. The mixer's step can read `SOUNDS` from it, or copy it.
- **scratch-voices.json: its note only.** The values are Lesson 5's (Merc `am_michael` at 0.84,
  Tavi `af_heart` at 0.78); the note now says where 0.78 comes from (Lesson 5 DECISIONS 126) in
  place of pointing at a decision this project does not have.
- **board-cues.json: removed.** It is Lesson 5's frozen board clock. This film has no board yet,
  so `board-clock.py` and `merc-shots.py`, which read it, stop on its absence (below). Freeze this
  film's own with `board-clock.py --freeze` when the storyboard is timed.
- **assets/lib/scripts.txt: one line off.** `assets/merc/roots.js` is written by
  `tools/merc-roots.py` once passes exist; a missing script breaks `check`, so the line is
  commented out with a note to restore it. Nothing else in `assets/lib/` was touched.
- **meta.json, package.json:** the project's name is `lesson-06`.

### Run in this step, unchanged

- **tts.py, cues.py.** 67 lines spoken with local Kokoro in 2 min 30 s through the heavy helper
  (two more after two line edits), every take with its word times from the model (the first line
  identical to the plain model's audio; lag 26 to 145 ms, median 70). The clock: 111 events,
  544.560 s (9:04.6). `PACING.md`: 153 words a minute while speaking, Merc 151, Tavi 162; 20 lines
  faster than 165 and 18 slower than 140, the short and the comma-heavy ones. Both tools' headers
  still say "Recreated for Lesson 5", and `tts.py`'s cites Lesson 5's DECISIONS 126 for Tavi's
  speed: history, not behaviour.
- **clock-lint.py:** silent on the fourteen placeholders (it skips them), exit 0.
- **`hyperframes@0.8.97 check`** on the generated root: lint, runtime, layout, motion and contrast
  at 0 errors and 0 warnings (one info: `s05-shape`'s long placeholder title overflows its card).

### Still Lesson 5's: each waits for its step

Nothing below was changed. Each carries Lesson 5's tables or names, and the third column says
what it does today on this film's cues, from a run where a run writes nothing and from the code
where it could write.

| Tool | What in it is Lesson 5's | On this film today | Its step |
| ---- | ------------------------ | ------------------ | -------- |
| `captions.py` | `WORDS` (the `/mirror` address), `KEEP`, `SOUNDS`, `QUIET` and `SUNG` (Lesson 5's sounds and pauses); the output names, `captions/lesson-05.en.srt` and `.vtt` | stops before it writes: "no caption for auld compare count-d ..." (run) | captions, after the storyboard's sound table |
| `chapters.py` | `CHAPTERS`: Lesson 5's thirteen chapters by scene id, one on cue `b55` | stops: `KeyError: 's05-push'` (run) | with the storyboard's scene table |
| `board-clock.py` | `ACT_NAMES`; the header's 9:22.0 board; a special case for Lesson 5's `break` (line 110) | stops: no `tools/board-cues.json` (run). `--freeze` would write a board from this film's `script.json` at word rate: do it when the storyboard is timed, not before | the storyboard |
| `merc-shots.py` | the three performances (`PASSES`), `NOTES` (Lesson 5's sung pitches), `QUIET`, the two hops in `break`, Tavi's end-card hop at a typed board time, `CHUNK_SIZE`, the `demo` contour | stops with `board-clock.py` (run, `--check`) | the Merc performances |
| `merc-passes.py`, `merc-sheet.py` | the guide's text and the contact sheet's moments, by Lesson 5's passes, lines and scenes | not run: no shots, no passes | after the passes |
| `merc-queue.py` | `--order=final` names Lesson 5's check chunks (m-blue-s04, both s15, m-blue-s13); the default order is general | not run | the Merc performances |
| `mix.py` | `sound_for` (Lesson 5's sounds on its kit's contours), the bed's list (`BED_PAUSES`) and its pad on A, the ticks, the two landings in `break`; it runs `sound-kit.mjs` first | not run: by its code it stops on the first unknown sound ("no sound for ...") or earlier, in `sound-kit.mjs` | the sound round (FACTS 82 and 83 are its specification; `facts-check.py` holds the notes) |
| `sound-kit.mjs` | reads `L.CONTOUR`, `L.GAUGE`, `L.TRACE`, `L.TEASE` and two lines of `s09-onset` and `s13-recap` | not run: those scenes do not exist here | the sound round |
| `sound-measure.py` | every section measures one of Lesson 5's sounds against Lesson 5's FACTS 80 | not run | the sound round |
| `film-cuts.py` | the hosts' boxes and the regions to compare, scene by scene (lines 44 to 64) | not run | the first film draft |
| `film-compare.py` | a list of typed times for one of Lesson 5's decisions (line 46) and the clean break's hops | not run | the second film draft |

General engines with only Lesson 5's examples or history in their headers, not run in this step
because nothing exists for them to work on: `lab.mjs`, `build-merc.mjs`, `merc-pass.mjs` (its pin
reads `assets/merc-lib/BUILD.json`, which is Lesson 5's build from `b5ddaf2d7`: re-pin on purpose
if the renderer moves), `merc-tags.py`, `merc-whole.py`, `merc-joins.py`, `merc-roots.py`,
`film-events.py`.

### The kit (`assets/lib/`), copied as it stood

| Module | Whose | Note |
| ------ | ----- | ---- |
| `lesson.js`, `lesson.css`, `fonts.css.txt`, `motion.js`, `marks.js`, `frames.js`, `hosts.js` | the series' | the clock, the room, the title, timing helpers, type and marks (pills, chips, brackets, the chapter card), the camera, the hosts' layer |
| `chart.js`, `figure.js`, `gauge.js`, `mixup.js`, `folds.js` | Lesson 5's | the band chart and Push slider, the breath figure, the gauge, the mix-up card's press pair, the folds and traces: none is in this film; the mix-up card's rows may be reused |
| `turn.js` | Lesson 5's | the hold frame, ring and playhead are Lesson 5's; the care and feel blocks are this film's too, with new text |
| `recap.js` | Lesson 5's | the recap frame and panel carry over; the cards' glyphs do not |
| `tease.js` | Lesson 5's | it draws the "Twinkle" beads and their dashed copy, which is this film's frame 0: reuse its geometry, so the two films' pictures agree; this film's tease (Lesson 7's column) is new |

This film's kit step adds the tune line (beads on rows, gap numbers, the lift and slide, the
swap, the brackets), the anchor board and the guide, and cuts `scripts.txt` to what the film
loads.

## 21 November: script-draft.py follows the board touch-up

- `script-draft.py`: the s12 and s14 picture notes now read as SCRIPT-DRAFT.md does after the
  touch-up (no first-visit line, FACTS 96), so regenerating SCRIPT-DRAFT keeps them. Done by the
  lead.

## 21 November, the lead: 8g's pills (LEAD-ANSWERS 94)
- `board-geom.py`: the No pill stands 55 px after the Yes pill (was 48), and its check takes the
  default 12 px gap (was 8.5), so the check's ink is 12 px from each outline, as in 1j and 7d.
  HANDOFFS' 8g paragraph says the same; the kit's mix-up lab still shows v2.1's 48 px.

## 26 November, the lead: echo rings to their ink; S4's chips 1.06 (LEAD-ANSWERS 98, 99)
- `board_lib.py`: `ring()` takes the ring's stroke on screen (`w`, default 2) and measures to its
  ink, reach + w / 2.
- `board-geom.py`: each ring gives its stroke (2 at F0, 2.4 under F-lift). The moved line's
  seventh ring in 1g reaches 45.6 (1.9 times its r 24), its ink 13 px from the copy's "?" (10.8 at
  twice). 4d's chips pulse 1.06. 0 failures (62 stills, 22 pulse peaks, 17 echo rings);
  `board-sweep.py` unchanged, 0 failures.
- HANDOFFS (the pulse sizes, the echo ring, S4's four words) and STORYBOARD (§ Type, 4d) say the
  same. Backups in $S/l6-pre-calls98/.

## 26 November, the lead: the probe skips chapter cards and halos (LEAD-ANSWERS 102, 103)
- `assets/lib/marks.js`: `L.chapterCard`'s layer carries `data-clear-skip`.
- `assets/lib/lesson.js` (`L.bead`, both kinds), `specimen.js`, `board.js`, `tease.js`: each lit
  bead's halo carries `data-clear-skip`; the bead is still measured.
- `tools/clearance.mjs` already skipped any element under `[data-clear-skip]`; it is unchanged.
  Group B had marked these in its scenes; those marks are now redundant. Backups in
  $S/l6-pre-calls102/.

## 26 November, group A's builder: the fix round on S1 to S3 (LEAD-ANSWERS 104 to 109)
- `assets/lib/frames.js`, `L.approach` only (call 104; only S1 calls it). The pass's body is one
  opaque sphere, `L.approach.sphere` (new: S2 shrinks the same body), at alpha 1 from the chart's
  bead to the full-frame field, shaded to its edge with no stroke; its shading goes to the
  field's values by k = 1.1 c / (c + 0.1), c the share of the frame it covers, and at r 1200 it
  is the field (grain and breathing included), so `L.field` is no longer drawn over it. The first
  0.12 s ease in (`easeIn`): the first frame travels 4.4 px (was 24 to 32), and the staves' and
  the bokeh's lift eases in with it. The share of the pass's time that followed the frame's cover
  now follows a model of the frame's mean luma, and `lift(t)` gives a scene that measure (0 to 1)
  to fade its chart on. The options `dim`, `dimFrom`, `dimTo` and `fieldIn` are gone (given, they
  are ignored); `field.disc` is kept as the sphere's body for the labs' probes. The kit's labs
  that drew the old pass (`lab/kit-src/open`, `coldopen`) and BUILD-GUIDE's table still describe
  the dimmed bead: not touched (not this round's to change).
- `tools/board-geom.py`: S1's stills after the lift (1g to 1j) stand without the ring timer
  (`pills2`; call 106), and 1h without "+6 semitones" (call 105). S3: "intervals by tunes you
  know" at x 760 (was 700; it lands at 47.94 on screen x 809 to 1450), and the kicker "BY THE
  END" in the 3c still, in its pulse and in the pull's frame checks, frame-fixed (call 108).
  0 failures (62 stills, 22 pulse peaks, 17 echo rings).
- `tools/board-sweep.py`: one landing more, the kicker "BY THE END" (44.32, 3a): 194 landings,
  the closest still 0.40 s apart, 0 failures.
- HANDOFFS: § Shared formulas (the ring timers' sentence: the cold open's exception is gone);
  § The cold open ("+6 semitones", the pills' ring, the answer, the first bead and the approach);
  § The promise (the kicker, the labels' one left edge, the second start, the rows' left edge);
  § Framings (F-bead's note), § Camera moves (the pass eases in), § Carried (the title's opening
  and its notes' exit), § The cuts (S1 to S2, S2 to S3).
- STORYBOARD: § Type's sentence on ring timers (the same exception), and rows 1f, 1g, 1i, 1j, 1k,
  2, 3a, 3b and 3c. Not touched: § Build checks still says 193 landings (three places; 194 now)
  and 204 word-keyed times (the tool counts 202, as it did before this round).
- Backups, the director's: $S/l6-pre-A-fix/.

## 27 November, group B's builder: the fix round on S5 to S7 (LEAD-ANSWERS 111 to 116)
- `assets/lib/specimen.js`, `L.SPECIMEN.travel` only (call 116): an optional fourth argument, `dur` (default
  `TRAVEL.dur`, 0.6 s, so every caller is unchanged), and `sp.draw`'s `travel: { t, t0, pair, dur }` passes it on. S6's
  "-1" takes 0.8 s. Checked as the kit edit of 26 November was: seven frames of the two scenes that call `L.SPECIMEN`
  (S6 at 30.0, 36.4, 42.1, 45.5 and 46.0, four of them during the travels; S7 at 1.0 and 2.6), snapped before and
  after the edit with the scene files unchanged between: all seven byte-identical (`lab/s06-far/fix/kit-before/`,
  `kit-after/`, `kit-snap.sh`). Nothing else in the kit changed.
- `tools/board-geom.py`: 5h's "how far?" at 41 px from x 359 (call 116), with the leap measure's six 10 px ticks
  (x 547 to 557) as strokes, so its 24 px to them is checked (22.8 px on the board's model, which takes a stroke's
  half width all round; 25 px rendered); 6d and 6e's question as two lines of serif italic 72 centred on x 1430,
  baselines 340 and 422, one text, its ring centred under it at (1430, 473) (call 111: 15.8 px from the second line's
  descenders); F-two 1.12 about world (665, 429.5) (call 115). 0 failures (62 stills, 22 pulse peaks, 17 echo rings).
- `tools/board-sweep.py`: the last six numbers land at 156.25 (were 156.05), behind "-1"'s 0.8 s move (call 116):
  194 landings, the closest still 0.40 s apart ("step" 0.41 s after the six), 0 failures; 206 word-keyed times (the
  rows' new `On "word"` times: "chart", "from", "semitones,", "every", "by"; 7h's "A." pulse is no longer keyed to
  its word).
- HANDOFFS: § Shared formulas (a slow push is now up to 12 % of scale: push-and-return 1 passes `{ slow: true }`,
  the kit's `L.SLOW_SCALE` staying 10 %), § Chapter 1 ("how far?"), § Chapter 2 (the specimen's rows at 100 %, the
  question and its ring, the copies under band 2, "-1"'s 0.8 s, the listen's F-two), § Chapter 3 ("+4"'s four
  counted rows, the definition at ink-2 until said), § Framings (F-two).
- STORYBOARD: § Camera plan (push-and-return 1 at 12 %, F-two), § Type's chapter cards (call 114, a standing rule
  for every group: under a card the drawing's strokes at 10 % and its rows at 25 %), rows 5a, 5b, 5c, 5f, 6a to 6h,
  7a, 7e, 7g, 7h and 7j, and § Build checks' order of chapter 2's numbers ("-1" 0.8 s, the six at 156.25).
- Backups, mine: `$S/l6-pre-B-fix/`.

## 27 November, group A's builder: the polish pass on S1 to S3 (LEAD-ANSWERS 118)
- `assets/lib/frames.js`, `L.approach.sphere` only (the pass's one body: S1's `L.approach` grows it, S2's opening
  shrinks it; no other scene calls either). Its specular is in its own layer, never blurred, whole to r 900 and gone
  by r 1200 (`APP.SPEC`; it went as (1 - k)^2, gone by about 40.33). The light the specular keeps is taken out of
  the body's falloff: its outer stops (`APP.FALL`, 0 at the hot spot to 1 at the edge) darken toward the ground by e,
  solved each frame on the frame's 12 px grid so that the body and the specular put the same light on the frame as
  round 02's shading and its fading specular did. The highlight's stops lag k by 0.35 to r 600, none by r 1000
  (`APP.LAG`, `LAG_R`). The frame's mean luma runs up to 1.0 ahead of round 02's curve from r 220 to 420, given
  back from r 600 to 1200 (`APP.LEAD`, `LEAD_R`: round 02 stood level at 40.30). `L.approach` itself, its timing
  model and `lift(t)` are unchanged. draw() also returns h (the specular) and e. Backups: `$S/l6-pre-A-polish/`.
- Not changed, for the kit pass: `L.TUNE`'s ghost line (S1 cuts it at its rings locally, a mask on the ghost line's
  segments; call 110 keeps the kit's default for the kit pass), BUILD-GUIDE's kit table and the kit labs
  `lab/kit-src/open` and `coldopen` (still the dimmed bead of round 01; call 117).

## 27 November, group C's finishing builder: S8 and S9 held to calls 113 to 115, 120 and 121
- `tools/board-geom.py`: F-swap is 1.08 about world (860, 820) (was 1.06; ox -68.8, oy -65.6), so push-and-return 2
  moves the frame's corners 8.4 to 12.5 px a second (call 115; 1.06 gave the lower ones 6.3 and 7.6). 1.08 rather
  than the builder's 1.09: at 1.09 bead 5's lit ring came 9.5 px under the pills' outer edge, at 1.08 14.2. 0 failures
  (62 stills, 22 pulse peaks, 17 echo rings).
- `tools/board-sweep.py`: one landing more, row 4's belief "a tune is a list of notes" on "list" (278.98, 8j), 0.67 s
  before "COMMON MIX-UP" (279.65), as S8 builds it: 195 landings, the closest still 0.40 s apart, 0 failures; 222
  word-keyed times (the rows' new `On "word"` times for call 113's motions in 8b to 9l).
- HANDOFFS: § Shared formulas (push-and-return 2 at 8 %), § Chapter 4 (the compare: F-swap 1.08, the corners' travel,
  bead 5's ring 14.2 px under the pills), § Framings (F-swap).
- STORYBOARD: § Camera plan (push-and-return 2 at 8 %, F-swap) and rows 8b, 8c, 8f, 8g, 8i, 8j, 8k, 9c, 9h and 9l
  (call 113's motions inside speech, each on its word; 8j's belief lands on "list"; 8i's "it." and 8k's "idea:" are
  this round's two new ones, for measure.py's two holds of 0.4 s).
- STORYBOARD rows 8a and 9a: call 121 (under the card what the title's ink passes over at 0, the rest of the strokes
  at 10 %, the rows at 25 %). No tool counts it.
- Not changed: the kit. 8c's six marks still pulse 1.08 on the board and 1.06 in the scene (local, as S4's chips).
- Backups, mine: `$S/l6-pre-C-finish/`.

## 27 November, group C's fix round: S8 and S9 held to call 124 (critic C-01)
- `tools/board-geom.py`:
  - S8: a still at F-gap (8h's push, 1.3 about world (800, 790), frame(1.3, -240, -237)) with its pulse peak; the two
    copies' route in 8c (down 50 px to baseline 808, then across) checked against the floor and the hosts along its
    length, not against each other (they cross by design, and each leaves from on top of its own number); the
    mix-up card at equal gaps (rows' baselines 226, 285, 356, 415, 489, 569, 612, 665, 737, 804; miniatures at 0.33,
    x 1180 to 1562.8, y 138.5 to 296.9 and 322.95 to 421.95; the keys y 602 to 672; her check y 467 to 489; the
    belief's underline y 624).
  - S9: P5a `place(1.15, -133, -179)` (120 px lower); the rise `up` is -200; the labels' P5a baselines 530 and 590;
    `ruler()` scales its strokes and bead edges with the place; the 9m still at P5m `place(1.725, -353.49, -820.125)`
    (the two pairs 1.5 times, "P5 · 7" and "the fifth: a tone wider" on one baseline right of the G, the level line
    to the fifth's measure, no bracket); the board's figures drawn 1.1 times about their top edge (x 296 to 384,
    baseline - 40 to + 12.8); the fill table's 9c to 9e box y 350 to 695 and a row for 9m (1572 x 432).
  - 0 failures: 63 stills, 23 pulse peaks, 17 echo rings, flights and pulls.
- `tools/board-sweep.py`: unchanged; 0 failures (195 landings, the closest 0.40 s apart; 222 word-keyed times). No
  landing moved: the traded numbers still land on "swap" (238.45), "the fifth: a tone wider" on the G (345.50).
- HANDOFFS § Chapter 4: the chart's return under the card's exit; the swap seen (the copies' route, the hand-over,
  the dash fit); the evidence labels at 40 % through `compare`; the compare named a slow zoom; a new bullet for 8h's
  push (F-gap); the mix-up card's table and gaps; the drop 125.05 px. § Chapter 5: the heading, P5a, P5b's 200 px
  rise over 0.65 s, P5m, P5c from P5m, the ruler's P5a numbers, the ladder's counts at ink-2, the counted cells, the
  labels' P5a baselines, the board's figures, Side by side rewritten for P5m, the octave's count. § Framings: F-swap
  a slow zoom, F-gap new. § Camera moves: 8h's push and its return (push-and-return 3). § The cuts unchanged (the
  S9 to S10 text holds: at the cut the octave's measure stands with its ticks, its cells settled).
- STORYBOARD: § Camera plan (the rule's third push-and-return, the compare a slow zoom, 8h's push and pull, the rise
  200 px, P5m's zoom, P5c from P5m), § Framings (F-swap, F-gap), the fill table (a row for 9m), rows 8b, 8c, 8f, 8h,
  8j, 9b, 9c, 9d, 9f, 9l, 9m and 9n, § Build checks' board paragraph (the rise to 316.21) and the "two brackets" note.
- Not changed: the kit, BUILD-GUIDE, S9's last frame against the board's 9n still.
- Backups, mine: `$S/l6-pre-C-fix/`.

## 27 November, group C's polish pass: S8 and S9 held to call 126 (critic C-02)
- `compositions/s08-swap.html` and `compositions/s09-names.html` (by `$S/l6-C-polish-work/patch.py`, exact
  replacements, and one more: S9's probe `at` gains `OCT_IN, COMP_OUT_D, CARD_HALF, BACK_END`):
  - the card, both scenes (item 3): rows 4 and 5 and the keys 14 px higher (baselines 555, 598, 651, 723, 790;
    the keys y 588 to 658), so every gap between rows is 43 px once row 3's underline has gone.
  - S8, 8f (item 2): the evidence labels dim to 60 %, not 40 %; the swap's "+2" and "+7" no longer dim (ink-2 at
    full); the predict block (question, pills, check, ring, kind line) 60 px right (x 860; the kind line 884).
  - S8, 8c (small): the "+2" copy crosses 20 px under the "+7" (baseline 828) and rises into its place as it lands.
  - S8, 8h (small): F-gap 1.27 about world (800, 790), not 1.3, so its type stands inside the 54 px action-safe
    margin; the two type layers are rastered at 1.27.
  - S9, 9b (item 1): miniature 1's line on C and its rows come back from dim from the card's exit (294.70) to the
    grow's end (296.40), linear; what crosses the title from 295.00 (the card under half its alpha).
  - S9, 9h (small): the waiting row's figure shows both beads, empty (chrome rings, 2 px, no fill, no line).
  - S9, 9n (small): the octave's beads and measure draw from "octave:" (348.28), as the move to P5c lands; the
    comparison leaves over the move, 347.90 to 348.28 (linear; was 0.2 s); the hosts and the cells' count as before.
- `tools/board-geom.py` (by `$S/l6-C-polish-work/gpatch.py`): the predict at x 860 (`PX8`), the kind line at 884;
  FGAP at 1.27 about (800, 790), with a new check that every type at F-gap stands inside the 54 px action-safe
  margin (into FLIGHTS); the "+2" copy's flight 20 px lower (baseline 828) against the floor; the card's rows 4 and
  5, the keys and the belief's underline 14 px higher. 0 failures (63 stills, 23 pulse peaks, 17 echo rings).
- `tools/board-sweep.py`: unchanged; 0 failures (no landing moved).
- HANDOFFS (by `$S/l6-C-polish-work/bpatch.py`): § Chapter 4 (the copies' lanes; the evidence labels at 60 % and
  the swap's numbers at ink-2; the predict at x 860; the swap alone at 1.27; the card's table, gaps and row 5's
  descenders), § Chapter 5 (miniature 1 from dim under the card's exit; the waiting figure; the octave as the move
  lands), § Framings (F-gap), § The cuts S8 to S9 (one clause). The S9-to-S10 handoff is unchanged.
- STORYBOARD (same script): rows 8c, 8f, 8h, 9b and 9n; § Camera plan (8h's push 27 %) and § Framings (F-gap).
- `lab/s08-swap/probe-checks.js`, `lab/s09-names/probe-checks.js` (`ppatch8.py`, `ppatch9.py`): rows moved to
  call 126's numbers, and new rows for the evidence alphas, the predict's gap, the copies' lanes, F-gap's margin,
  the card's row 3 to row 4 gap, miniature 1 from dim, the waiting figure and the octave's start.
- Not changed: the kit, BUILD-GUIDE, the S9-to-S10 handoff.
- Backups, mine: `$S/l6-pre-C-polish/`.

## 27 November, group D's builder: the fix round on S10 and S11 (LEAD-ANSWERS 129 and 128; critic D-01)

- `compositions/s10-sing.html`:
  - 10a, 10b (129.1): the card's exit up fast ends one 60 fps frame after "Your turn." starts (355.90 to 356.28); the
    rows' 1 px lines stand at 24 % from the hide to the glide's end (353.79 to 358.45), back to 6 % as the names land;
    while the rows stand at P5c each line sits on one row of pixels (half a pixel up), so it is not split to 12 %.
  - "Your turn." at 96 px (x 260 to 621), so F-sing's top name clears it in S11 (129.2).
  - 10c (small): the last condition reads "talking or singing feels like hard work".
  - 10d to 10f (small, no hole): the small doctor lines land under the conditions (491) and step down to 526, 572 and
    649 over the 0.4 s before "on", "at" and "Stop".
  - 10g (129.2): the wide stop line and small doctor lines go with the rest (power3.in) and their narrow forms (three
    and seven lines, x 260 to 637, first-version places 419 and 561) land from the frame before they are gone.
  - 10g (129.3): a local layer rig parts the room on the push: glows k 0.15 (1.03), staves k 0.5 (1.1), bokeh and dust
    the kit's 1.6 (1.32), floor k 1.5 about its horizon (1.3). The type layer is rastered at 1.5.
- `compositions/s11-your-turn.html` (129.2 to 129.10, small ones):
  - Pushes to F-sing {1.5, -650, -170} over sing-d and sing-f (4.8 s, sine.inOut) and pulls back to F-turn at 395.43
    and 431.04 (0.8 s), with the same layer rig carried from S10. The last pull hands back the kit's F-turn rates for
    S12's L.roomCut. Type layer at 1.5, re-laid out after every scale change (128's dx).
  - The narrow closed block steps down 43 px for "Resting? Just listen" when it is needed (395.43 to 395.83, and
    416.40 to 416.80), and carries a status marker (ink dot r 6 at x 238).
  - Capsules: pad 13.5, lines 14 px after them, lit as filled chips (the type switching ink to ground at half light).
    Names dim to ink-2 while a feel block is up.
  - "either way" is 32 px at 455. The full-size doctor lines move to 516 to 816 and light ink-2 to ink as the
    reading mark (488 to 788) reaches each line.
  - Block changes: outgoing power3.in, incoming from the frame before (power3.out). The feel block's up fast rises
    40 px, and the block comes back at 416.28.
  - The rows' lines rise to 24 % over 442.10 to 442.40 into the matched cut.
- `tools/board-geom.py`: FS (F-sing); "Your turn." 96; the conditions' wording; three 10d/10e stills of the stepping
  doctor lines; the narrow closed block (both versions' places) and the marker; capsules pad 13.5 with lines 14 after;
  "either way" 32 at 455; doctor lines full size 516 to 816 (128's 2 px and 129.7); the reading mark 488; 11a, 11c
  and 11g at F-sing; a check (into FLIGHTS) that "enough singing for today" stands 40 px or more from the names at
  F-turn and "either way" 24 px or more over the doctor lines; FILL's turn row at F-sing. 0 failures (68 stills).
- `tools/board-sweep.py`: the narrow block's landing (381.48, 10g); the turn's block back at 416.28 (was 416.40). 0
  failures (196 landings).
- HANDOFFS (by `$S/tmp/dfix/ho-edit.py`): § The guide and the turn (10b, the names, the counter, under the guide at
  F-sing, the care block, the closed block, the feel block, the reading mark), § Framings (F-turn's uses, F-sing),
  § Camera moves (S11's four moves and the turn's layer rates), § The cuts S10 to S11 and S11 to S12 (the rows'
  lines at 24 %), § Provisional values (one clause).
- STORYBOARD (by `$S/tmp/dfix/sb-edit.py`): rows 10a, 10b, 10c, 10d, 10f, 10g, 11a to 11h, 11j; § Camera plan, its
  framings and fill tables and the turn's note; § Type (72 px at F-sing; rasterised at 1.5x); § Build checks (the
  care, rasterising, the closest pairs, the clearances, every move).
- Lab: `lab/s10-sing/probe-checks.js`, `lab/s11-your-turn/probe-checks.js` moved to the new numbers, with new rows for
  the handover frames, the layer rates, F-sing's share, the marker, the state changes frame by frame and seek order.
- Not changed: the kit, BUILD-GUIDE, S12's first frame (group E matches the rows' 24 %).
- Backups, mine: `$S/l6-pre-D-fix/`.

## 27 November, group E's fix round: S12 to S14 held to call 131 (critic E-01)

LEAD-ANSWERS 131. Backups of every file changed: `$S/l6-pre-E-fix/`. Proofs: `lab/s12-recap/BUILD-NOTES.md`
(§ Fix round) and `$S/l6-E-fix-work/`.

- **The clock (item 4).** `script.json`: the `end` sting's `gap` 0.4 to 1.3, nothing else. `tools/cues.py --no-tts`
  (read first: it speaks nothing with the flag) ran in a stage (`$S/l6-cues-stage/`: a copy of the tool, the new
  script, a copy of `assets/voice`, `assets/voice-kokoro` linked), its outputs written beside the old ones as `.new` and
  moved into place: `cues.json`, `assets/cues.js`, `assets/audio/voice.wav`, `PACING.md`. Proved
  (`$S/l6-E-fix-work/clock-proof.txt`): every cue before `end` is unchanged in every field and word time (120 cues);
  `end` 524.44-530.44 to 525.34-531.34; total 530.64 to 531.54; `voice.wav` sample-identical over the old file's whole
  length (530.64 s, so to 524.04 and past it), its 21 600 added samples silent; `assets/voice` untouched (no take
  installed). `tools/gen-root.py` (MIX=voice) ran in the same stage: `index.html` and `assets/scenes.js` differ from
  the old only in S13's length (9.305 to 10.205), S14's start (524.44 to 525.34) and the total; moved into place the
  same way. Regenerate nothing else: no cue before `end` moved.
- **The passes stay on the old clock** (not this group's files): the s13 and s14 chunks of `m-blue` and `m-orange` end
  their scenes 0.9 s early. Stopgap in the scene files only: S14's four tags `data-merc-lead="-0.900"` (27 pass frames;
  `merc-tags.py` writes the same numbers, so the end moves and Tavi's celebrate play at the new `end` + 0.05); S13's
  four tags manual as `merc-tags.py` had them (to film frame 15734), plus a `-hold` pair per host (`loop`, media start
  9.383: the chunk's last frame) to the cut, breathing 1 % about the feet. `merc-tags.py --check`: 0 problems. To
  retire it: `tools/merc-shots.py` and `merc-pass.mjs` for the four end chunks on the new clock, then drop the lead and
  the hold tags (S13's comment says how).
- `tools/board-sweep.py`: `RETIMED = {'end': 0.9}` applied to `tools/board-cues.json` as it is read (the frozen clock
  itself unchanged); 12c's two rings land (456.60, 457.43); 12h's card lands whole at 487.31, so its seven later
  entries (488.60 to 497.80, now lightings) go; 14's three landings 0.9 s later (525.49, 525.89, 526.29). 0 failures
  (191 landings).
- `tools/board-geom.py`: a 12c still (the two rings, measured to their ink); 12d at 1.4x about the pair's centre
  (847.6, 586.8), every place and size mapped, with the measure's four ticks; 12f's two labels plated; the card copy as
  FACTS has it ("the second always higher"; 'or "Just listen today"'); the column's flight from 525.03 and its three
  checks at 525.49, 525.89 and 526.29. 0 failures (69 stills).
- STORYBOARD (exact replacement): the header's clock note; § Camera plan's end push and F-end; the scene table's S13
  and S14; the cut S13 to S14; rows 12c to 12k, 13a, 13b and 14; § Build checks' closest pairs (the "FREE" pair gone,
  14's two at their new times).
- HANDOFFS (exact replacement): § Shared formulas, the break's hops (apex); § The recap and the practise cards (the
  question, cards 2 and 3, the Interval Trainer card, the rest card, the Leap card, the drift); § The tease and the end
  card (the column, the middle half, the words, the end card); § Framings (F-end); § Camera moves (the end push);
  § The cuts S12 to S13 and S13 to S14.
- Not changed: the kit (`assets/lib/frames.js` still notes the end push's board span as 524.44 to 530.64: orientation
  only, nothing reads it), `tools/board-cues.json`, the passes, BUILD-GUIDE, FACTS, DECISIONS, LEAD-ANSWERS.

## 27 November, group D's builder: the polish pass on S11 (LEAD-ANSWERS 133; critic D-02)

- `compositions/s11-your-turn.html` (S10 unchanged):
  - 133.2, the block swaps (401.50, 416.00, 434.00): the incoming block starts 0.1 s earlier (from 0.1 s plus one
    60 fps frame before the outgoing is gone: 401.68, 416.18, 434.18) and lands by its alpha alone (no 12 px slide);
    the outgoing leaves up on power2.in over its own 0.3 s: the small doctor lines 16 px, the feel block 24 px (was
    40). The stop line goes by its alpha alone (100: rising it would pass under the Uncomfortable capsule's stroke
    within 12 px). The turn's block comes back from 416.18 (was 416.28), drawn from that frame (`back2`).
  - 133, 11h: asked again, once landed (434.68), the full-size doctor lines glide up 42 px (0.6 s, power2.inOut) to
    baselines 474 to 774: 26 px under the Uncomfortable capsule, 39.4 under "enough singing for today", last ink 783.
  - 133, 11g: "Your turn." glides down 20 px with the second push to F-sing (419.84 to 424.64, sine.inOut), base 220:
    "la" stands 48.7 px right of it, ink to ink, on a baseline 46.6 px higher; the title 26 px over the status list.
  - 133, 11e: the kit's reading mark drawn locally as a soft band (x 244 to 837, 50 high, centred on the line's ink,
    rx 14, chrome at 10 %, feathered 1.5 px). At 133's 8 % it stood 14.9 luma levels over the ground, under
    measure.py's 16, so its travel through `rest` read as 0.5 s of new holds; at 10 % (18.6) they are gone.
- HANDOFFS § The guide and the turn (exact replacements, `$S/tmp/dpolish/ho-edit.py`): "Your turn." row (the 11g
  glide), the block back at 416.18, the full-size doctor lines row (11h), the replacement paragraph (no dip, 11h
  glide, the band), the leave-up-fast sentence (24 px; back by alpha from 416.18).
- STORYBOARD rows 11d, 11e, 11f, 11g, 11h (exact, `$S/tmp/dpolish/sb-edit.py`), and § Build checks' closest-pairs
  table: its 11f pair (416.28, 416.80) removed, now 0.62 s apart.
- `tools/board-sweep.py`: the turn's block back at 416.18. 0 failures.
- `tools/board-geom.py`: 11e's reading mark dropped (the band is a fill at 10 %: ground); 11g's stills with "Your
  turn." at 220; a new 11h still (the doctor lines glided, 474); 11j with the glided lines; a NOTES/FLIGHTS check
  ("Your turn." 48.7 px from "la", baselines 46.6 apart; the glided lines 25.8 px under the answers). 0 failures.
- Lab: `lab/s11-your-turn/probe-checks.js` (the band, the 11h glide, the swaps every 1/120 s, 11g) 96/96;
  `lab/s11-your-turn/polish/` (geom.mjs, geom-checks.js, ink.py, cut12.py, crops.py); `lab/s10-sing/prove.sh` runs its
  ffmpeg steps through the heavy helper; `lab/s10-sing/contrast.sh` S11 times (+27.0, 51.0 to 51.3);
  `lab/s10-sing/polish-chain.sh`, `polish-chain2.sh`.
- tools/clearance.mjs on S11: 45 failures, every one an outgoing line against an incoming one inside the three
  overlaps 133.2 orders (401.69 to 401.80, 416.18 to 416.30, 434.19 to 434.30): a cross-fade in place, which the tool
  fails by design. None elsewhere. Open for the lead.
- Not changed: the kit, BUILD-GUIDE, S10, the S9 to S10 handoff, S11's last frame.
- Backups: `$S/l6-pre-D-polish/`.

## 27 November, group D's builder: the polish's second set on S11, the swaps as a wipe by lines (LEAD-ANSWERS 134)

- `compositions/s11-your-turn.html`: 133.2's overlap withdrawn. The three swaps (401.50, 416.00, 434.00) run as a wipe
  by lines, top to bottom: the front crosses from the outgoing items' top to the lowest item's foot in 0.4 s; each
  outgoing line or mark (capsule, bracket, an underline with its line) leaves by its alpha (0.1 s, linear, no rise) as
  the front reaches it; each incoming line lands by its alpha (0.15 s, linear) once the front has reached it and every
  outgoing item within 12 px of its ink (L.measure's model, the clearance tool's) is under 8 % (0.092 s into its fade).
  The schedule is worked out once the fonts are in (`planWipes`): out 401.50 to 401.96, in 401.68 to 402.10 (again
  434.00 to 434.46, 434.18 to 434.60); out 416.00 to 416.48, in 416.10 to 416.62 (the stop line and the small doctor
  lines judged over both places of their step down). The second version's drawing takes over at 416.50; 11h's glide
  starts on the last landing (434.60 to 435.20). 133's band at 10 %, the stop line's alpha-only leave, the glide and
  "Your turn." at 220 stand.
- HANDOFFS § The guide and the turn (`$S/tmp/dpolish/ho-edit2.py`, 4 exact replacements + one time); STORYBOARD rows
  11d, 11f, 11h (`$S/tmp/dpolish/sb-edit2.py`); `tools/board-sweep.py`: the turn's block back at 416.10 (its first
  line). Both board tools 0 failures.
- Lab: `lab/s11-your-turn/probe-checks.js` (134 rows: no outgoing and incoming items within 12 px both at 8 % or
  more at any 1/120 s step, no rise; the 11f row after the wipe) 61/61; `lab/s11-your-turn/polish/wipe-checks.js`
  (the schedule); `ink.py` swap 2's settled window after the wipe (416.66 to 416.76); `lab/s10-sing/polish-chain3.sh`.
- Results: clearance 0 failures with no exemption. The region's least ink against its settled value: swap 1 49.9 %
  (401.775), swap 2 71.2 % (416.425), swap 3 37.4 % (434.242), so swaps 1 and 3 fall short of 60 %.
- Backups of this set: `$S/l6-pre-D-polish/set2/`.

## 27 November, group E's polish pass: S12 and S13 held to call 136 (critic E-02)

Backups of every file before its first edit: `$S/l6-pre-E-polish/` (with the S12 lab clip and its first and last frames
from before the pass). Scratch: `$S/l6-E-polish-work/`. S14, the hosts' tags and passes, and the kit are not changed.

- `compositions/s12-recap.html`:
  - 136.1, 12e: seven hollow rings (`swRings`, 2.5 px chrome, their outer edge on the bead's) land together on "Is"
    (470.27, 0.2 s) on `ch.bead('sw', i)`, each going as its bead fills on its onset (471.80 to 474.80, 0.2 s), as
    12c's do. They ride the chart back from 1.4x inside a clip at the chart box's sides (x 310 to 1609.2, `SW_CLIP`), as
    its rows are cut: at 1.4x rings 1 and 7 stand at x 220 and 1726, ring 1 inside Merc's keep-out (x 10.5 to 209.5)
    and his arc (to 229.5), so those two come in through the box's sides with the chart (470.77 to 470.87).
  - 136.2, 12c: `ZOOM_IN` is the second bead's onset (`pairOn[1][0]`, 460.845; its first 60 fps frame 460.855), the
    move 0.8 s on sine.inOut (was "five", 465.50, power2.inOut); held through the measure; back as before (470.31 to
    471.31, power2.inOut).
  - 136.3, the leaves that rise: `outUp` (alpha full for the first 40 % of the 0.3 s leave, then linear; the rise
    unchanged, 24 px on power2.in) for the kicker, Q1, Q3, the gold numbers, "the intervals", the guess, "P4 · 5",
    "like ...", "2 intervals changed", "the sizes count too", the traded numbers, the chart, card 1's lines, the
    Interval Trainer and rest cards. `out` (linear) stays for the leaves that do not rise: the pair and its measure,
    the Leap card (100).
  - 136.4, 12h: the Interval Trainer panel's alpha is its type's (`cardIn`, 0.2 s from "Practise", 487.315); the 0.3 s
    lead (`FOOT_D`) is gone.
  - 136.5, the Leap beads: `carry` bounds each bead's r by (gap - 4) / 2, the gap their centres' distance, on every frame.
- `compositions/s13-next.html`: `outUp` for the kicker, the tease line and the hook; the same `carry` bound (it never
  binds after 514.60, so S13's pixels do not change by it); the unused `out` removed.
- `FACTS.md` 92 (exact replacement): b47's answer printed as "2 intervals changed", its number a figure as 80 prints
  numbers (136, small ones). `tools/facts-check.py`: 35 checks, all passed.
- `HANDOFFS.md` (8 exact replacements, `$S/l6-E-polish-work/ho.py`): card 1's leave (the alpha's shape), card 2's move
  from 460.85, card 3's seven rings, the Interval Trainer card's panel, the cards' leave, the tease's words, the hook,
  the cut S12 to S13 (the bound; r 14 from 514.60).
- `STORYBOARD.md` (8 exact replacements in rows 12c, 12d, 12e, 12h, 12k and 13b, `$S/l6-E-polish-work/sb.py`).
- `tools/board-sweep.py`: 12e's landing at 470.27 is "question 3 and its seven rings". 191 landings, 0 failures.
- `tools/board-geom.py`: two stills, '12c 462.0, the pair at 1.4x under question 2' and '12e 471.5, seven rings under
  question 3'. 72 stills, 0 failures.
- Lab: `lab/s12-recap/probe-checks.js` (12k's r 14 now at 514.605, the bound's); `lab/s12-recap/polish/`
  (probe-checks.js: the items frame by frame, run as `node lab/s12-recap/probe.mjs s12-recap/polish`; frames.py: the
  items on rendered frames, the sheets, the cuts); `lab/s12-recap/prove.sh` runs its ffmpeg steps through the heavy
  helper.
- Found, not changed (for the lead): GSAP's power2.in is a cube, so with 136's 40 % hold the type is half visible at
  8.3 px up and at 34 % 12 px up, not "about half at 12 px" (that is a square); a hold of 59 % would give half at 12 px.
  And under the bound the beads reach r 14 at 514.60, 0.1 s after 131's 514.50 (the gap reaches 32 px only then, the
  carry being cubic); their glow is full by 514.50 as before.
- Proved: probes S12 62/62, S13 18/18, `lab/s12-recap/polish` 33/33; clearance S12 0 failures (4350 frames; the six
  12.0 to 12.4 px pairs as before), S13 0; contrast S12 69/69 and 61/61, S13 18/18; root check 0 errors (27 lint
  warnings; S12's two are its length, over the 300-line advice before the pass too, and its reflection tags), 88/88
  text checks; clock-lint silent; merc-tags --check 16 tags, 0 problems; facts-check all
  passed. measure.py (60 fps), before -> after: S12 3.3 s (1.4/30 s), longest 0.4 -> 3.0 s (1.2/30 s), longest 0.4;
  S13 0.9 s (2.6/30 s), longest 0.5 -> 1.0 s (2.9/30 s), longest 0.5 (9.40, the stopgap hold; +0.1 s at 6.30, an
  idle between the hook's lines). The cuts S11 to S12, S12 to S13 and S13 to S14 from a root of S11 to S14
  (`$S/l6-E-polish-work/rootcut/root-s11-s14.mp4`); S12's first frame is the same as before the pass (largest change 0).

## 27 November, the sound step: the sung examples, the bed, the effects, the mix and the captions

Proofs: `review/sound-01/` (`SOUND.md`, `sound.json`, `tracks/`, `audio/`, `sync/`; `NOTES.md` is the working log).
Nothing in the scenes, the kit, the cues, `script.json` or the documents changed; `gen-root.py` was not run and the root
still plays `voice.wav`.

- **`tools/sound-kit.mjs`: rewritten.** It reads, in node, the notes each scene lights for each of the 21 sound cues:
  every `const` statement of a scene is indexed by the names it declares, and a sound's light (`ON_C`, `on1`, `pairOn`,
  `singD`, ...) is evaluated after the statements it names (the shallowest declaration wins), in a context holding the
  kit (GSAP included, for the kit's eases; its timers stubbed). A note's pitch is the chart line the scene lights for it
  (`L.tuneChart(.., { lines: { id: { rows } } })`, so `L.TUNE.LINES`, `L.TUNE.AULD`, a scene's own rows, or the guide's
  path and its "do =" labels), from the kit's origin "semitone row k (C4 = 0)", moved by the scene's own lift where it
  lifts the line (`TU.lift`, `T.lifts`; a note lit on a moving line stops the run). Writes
  `assets/audio/kit-sound.json`: each sound's notes `{ voice, midi, on, off }` from its cue, every file:line evaluated
  for it, `title.chime` (`L.TITLE.CHIME`), and every file read with its sha256. Lesson 5's contours, gauge, traces,
  tease and hops are gone.
- **`tools/mix.py`: rewritten.** The notes, onsets and lengths are `facts-check.py`'s `SOUNDS`, imported; each sound's
  length must equal its cue's, and its notes, onsets and ends must equal the ones its scene lights (`kit-sound.json`),
  or the run stops naming the scene's file and lines (`check_sound`). One "ooh" a note (`ooh`: `MERC_PARTIALS` through
  the 2,600 Hz lowpass's response, the 5.5 Hz vibrato of 14 cents grown in from the note's start over 0.35 s, Tavi's
  the same an octave up; the films' attack 0.09 s and release 0.18 s inside the note). The bed: the open fifth on C
  (C3 G3 C4), Lesson 2's pad, only in the eight act transitions and under `hook`, `q0`, `q1`, `break` and `card`; the
  twelve room-tone pauses are solid to it, with 0.2 s margins (`SILENT`); the run stops if a pause is in neither list.
  A chime still ringing (to -60 dB) when the pad's next swell begins would push that swell after the ring (neither
  does). Gone: the ticks, Merc's two landings (this film's STORYBOARD gives no beat a sound of its own), the Echo
  samples, the `merc` stem. New: a limiter on the voice stem alone (ceiling -2 dBFS, release 50 ms) before the bus
  limiter, because this film's scratch takes peak 4 dB higher than Lesson 5's for the same loudness (median crest 19.4
  dB against 15.6), and on the bus the limiter took up to 6.8 dB and ducked the room tone and the examples' tails with
  the voice; the stems as FLAC (`stems/*.flac`, 24 bit, 68 MB against Lesson 5's 939 MB of WAV); the lines over a
  sound or a turn, and the gaps either side, in the report. Fixed on the way: the loudness read of the full mix
  upmixed mono with `aformat`, which halves each channel's power (3 LU low); it is `pan=stereo|c0=c0|c1=c0` now.
  Targets unchanged (voice -18, examples -21, stings -26, fx -30, bed -34, room tone -55, one channel; the mix
  -16.0 LUFS, true peak -1.2 dBTP or lower).
- **`tools/sound-measure.py`: rewritten** for this film: every note's pitch track (10 ms) against its note with FACTS
  81's vibrato (max, RMS and centre per note), its measured onset against `SOUNDS`, the vibrato fitted on every note
  of 0.6 s or more (rate, depth, grow-in), the pad's windows against FACTS 83 and the pad's stem everywhere else, the
  twelve silences stem by stem, the chimes against the pad, the voice inside every sound and turn, the stems' and the
  mixes' loudness, range and peaks, the whooshes against the narration (as Lesson 5 judged them), and with
  `--measure-py` the skill's `measure.py audio` on the music-only mix plus the fx stem.
- **`tools/sync-check.py`: new, read-only.** For every sung note, the moment the picture's light starts (found by its
  colour; its progress the colour-plane projection of each lit pixel along its own change; the ramp's shape fitted
  between straight and the square of a bead that fades in as it lights) against the note's onset measured in the
  sound. A lab clip with `--scene`, stills with `--stills`, a film render with `--film`; writes
  `review/sound-01/sync/<name>.md` and `.csv`.
- **`tools/captions.py`:** this film's `WORDS` (`script-draft.py`'s `SAY` as patterns, the syllables of "Twinkle" as the
  page prints them, a number before "semitones" or "letters" as a figure), `KEEP`, `SOUNDS` (by cue, the storyboard's
  table word for word), `QUIET`, `SUNG`; a sound's description kept whole as speech is; a check for entries the sheet
  does not have; `said()`: a chunk's length without its speaker's label, so "MERC: Right." (b25) no longer stands alone
  for 0.75 s. Writes `captions/lesson-06.en.srt` and `.vtt`: 139 captions (34 sound descriptions), no breach.
- **`tools/chapters.py`:** this film's twelve chapters (STORYBOARD § Scene table), "Practise it" on `b48`, and a check
  that YouTube takes them (the first at 0:00, each over 10 s).
- Run: `node tools/sound-kit.mjs`; `mix.py` and `sound-measure.py` with `$S/l5film/.venv/bin/python` (numpy and
  soundfile; this project has no venv of its own); `captions.py`, `chapters.py` and `sync-check.py` with `python3 -I`.
  Written: `assets/audio/` (`full.wav`, `music-only.wav`, `stems/*.flac`, `kit-sound.json`, `mix-report.json`,
  `cache/`), `captions/`, `renders/listen/`, `review/sound-01/`.

## 27 November, the kit pass (`KIT-PASS.md`; LEAD-ANSWERS 110, 116 to 118, 120 to 124, 128, 131 to 136)

Backups of every file before its first change: `$S/l6-pre-kit/` (the kit, the scenes, HANDOFFS, STORYBOARD,
BUILD-GUIDE, the board tools, this file, `lab/kit-src/`). Work, proofs and scripts: `$S/l6-kit-pass/`. The sorted
list, what was done with each item and every number: `KIT-PASS.md`. What moves into the kit in Lesson 7:
`KIT-HYGIENE.md`.

- `assets/lib/marks.js`:
  - `L.chapterCard`: the card's alpha comes in linear over 0.35 s (was power2.out over 0.35 s, 95 % in by 0.22 s: a
    fade under 0.3 s, which the series draws linear; LEAD-ANSWERS 116, 121). The rise, the breath and the out are as
    they were.
  - `L.ringTimer`: r 24 by default (was 18), so the ring reads on a phone (131, 136); the stroke 3 px and the dot
    r 3.5 as they were. A ring placed `after` its line moves 6 px right (its gap stays 16 px).
- `assets/lib/recap.js`: `L.RECAP.CUT_ROWS`, the matched cut's 13 row lines on whole pixel rows (y 524 to 178), one
  list for both sides (133).
- `assets/lib/frames.js`: `L.MOVES`' end push spans 525.34 to 531.54 on the clock of 131 (its note said 524.44 to
  530.64; 135); nothing reads it.
- `compositions/s01-cold-open.html` (seek order, 120): the ghost's cut at its rings is a clip path (the plane less the
  seven discs, even-odd; the first disc follows the pulse on "any"), not a mask: with the mask, 34.59 after 24.21
  differed from 34.59 seeked to directly by 4553 px (187 by 16 or more, largest 37) at the beads' and rings' edges,
  with the DOM identical; with the clip, 0. The ghost (before the lift) and the copy (once filled) go out of the
  paint while they stand at 0.
- `compositions/s06-far.html`: the ring timer at (1430, 479), 6 px lower, so its edge stays 15.8 px under the
  question (131). The push to F-two and its return part the room's layers at the turn's rates (124, 132: the far
  glows k 0.15, the staves 0.5, the bokeh and the dust 1.6, the floor 1.5 about its horizon), from 127.56 to 138.82;
  at F0 every layer is the kit's.
- `compositions/s11-your-turn.html`, `compositions/s12-recap.html`: the matched cut's 13 row lines on
  `L.RECAP.CUT_ROWS`, 1 px high: S11 moves them there as they rise (442.10 to 442.40), S12 starts there and eases them
  onto its glide (133).
- `tools/board-geom.py`: ring timers r 24 (S6's at 479); the 8c pulse 1.06 as built (122); the S1 kicker "WHAT
  WILL STILL MATCH?" in 1e's still and its pulses (118). 72 stills, 0 failures.
- `tools/board-sweep.py`: the S1 kicker's landing on "What" (14.75, 1d); "+4" at 194.28 (123). 192 landings, 223
  word-keyed times, 0 failures.
- STORYBOARD (exact replacements, `$S/l6-kit-pass/edits/sb.py`, `sb2.py`): rows 1d, 1e, 1f (the kicker), 5a, 7a
  (the strokes under the cards), 7g ("+4"), 6e and 14 (the slow moves), 8c (1.06); § Camera plan (S6's push, the end
  a slow zoom); § Type (the cards' fade, 121's clause, ring timers r 24); § Build checks (the counts, one pair
  added). The YouTube chapter list's six times truncated to their cuts (0:53, 1:10, 2:44, 4:52, 5:53, 7:22), as
  `tools/chapters.py` has them.
- HANDOFFS (exact replacements, `$S/l6-kit-pass/edits/ho.py`): § Shared formulas (ring timers); § The cold open (the
  kicker, the ghost, the sphere's specular, the luma numbers, the ring); § The promise (the arrow); the recall's, the
  specimen's, chapter 3's, chapter 4's, chapter 5's and the recap's ring timers; chapter 3's "+4"; § Framings (F-end);
  § Camera moves (S6's push, F-swap and F-end slow zooms, a note on the slow moves); § Carried (the cards' fade);
  § The cuts S4 to S5, S6 to S7, S11 to S12.
- BUILD-GUIDE (exact replacements, `$S/l6-kit-pass/edits/bg.py`): the kit table's `marks.js`, `frames.js`
  (`L.approach` without the dimmed bead, `L.approach.sphere`) and `recap.js` rows.
- `lab/kit-src/open.html`, `coldopen.html`: their header comments (no dimmed bead; coldopen's fade on the clock).
- Not changed: script.json, the cue sheet, `assets/audio/`, `captions/`, FACTS, DECISIONS, LEAD-ANSWERS, the passes,
  the builders' labs (every lab file a tool wrote was put back; the pass's own results are in `$S/l6-kit-pass/`).
- Proved (`KIT-PASS.md` has every number): 140 regression stills before and after, 13 differ, each by an item (ring
  timers 4, the cut 2, S6's push 2, S1's seek-order fix 4, S9's frame 0 by 3 bottom-edge pixels that a fresh render
  shows identical); seek order 0 on S1 (was 4553 px), Chromium's 1 to 2 levels elsewhere; probes all pass but the
  ring timers' old places in S4, S6, S7, S8, S9, S12 (now HANDOFFS'), S1 81/81 from a copy whose specular check reads
  the specular's own layer; clearance 0 failures and the same 12 to 13 px lists on S1, S4 to S12; contrast all pass;
  60 and 30 fps clips and measure.py on S1, S4 to S12; the root check 0 errors (28 warnings: S6 now 330 lines);
  clock-lint silent; merc-tags --check clean; board-geom and board-sweep 0 failures.

## 27 November: the film fix round after F-01, side B (S8 to S14; LEAD-ANSWERS 141)
Brief `$S/briefs/l6-fix-F-01-B.md`. Backups of every file below: `$S/l6-pre-F-fix-B/`. Patch scripts (exact
replacements) and proof: `$S/l6-F-fix-B/`. Status and numbers: `lab/s08-swap/BUILD-NOTES.md` § Film fix round F-01, side B.
- `compositions/s08-swap.html` (`p8.py`): item 1, the answer: on "changes:" the "No: it changes" pill fills (ink, its words
  obsidian) with the tick inside it before its words (the pill 39 px wider from the start), "Yes" dims to 50 %, the
  kind line at ink-2 under Yes. Item 3: no pull at 255.15; on b22 (255.46 to 257.26, power2.inOut) the camera goes on in
  from F-swap to F-gap, holds there, and returns 268.63 to 269.23 as before (124's push at `swapped` is gone); the push
  and its return at the turn's per-layer rates (a local layer rig that starts where the kit's slow zoom left each
  layer); the world's type laid out again at each scale (128's dx). Consequence: the predict block 124 px higher and
  100 px right (x 960; baselines 84, 131, 195), so the chart at F-gap never meets it; the evidence labels stay at 60 %
  until the predict leaves (264.07).
- `compositions/s09-names.html` (`p9.py`): item 3: a push into the C-to-G bracket, F0 to F-bracket (1.3 about world
  (122, 640)) over b27 and b28 (297.47 to 311.40, `L.steady`), and a pull back over o12 (311.70 to 315.25, sine.inOut),
  both at the turn's per-layer rates; the world's type laid out again at each scale; the ladder's float layer without
  the will-change hint for the whole scene (`pwc9.py`: toggled per frame, it failed seek order after the pull).
- `compositions/s10-sing.html` (`p10.py`): item 2: a slow push of 3 % about F-turn's point, 374.94 to 381.20
  (`L.steady`), the turn's rates, into the push to F-turn.
- `compositions/s11-your-turn.html` (`p11.py`, `p11b.py`): item 5: the doctor lines alone through `rest`: the feel
  block, the guide and its type layer clear from b39's end (408.49 to 408.79); the lines glide to the frame's centre
  (408.79 to 409.39), light to ink, grow to 1.02 and settle to 1 by 412.19, glide back (412.19 to 412.69); the block
  returns 412.69 to 412.99; the reading band is gone; the two underlines draw at 409.39 and 409.89. The lines' float
  layer goes without the will-change hint for the whole scene (`pwc11.py`, as S9's, for seek order).
- `compositions/s12-recap.html` (`p12.py`): item 4: the kicker and the C line on "Quick" (443.12; the line 0.8 s,
  riding the glide; rows 0 to 2 fade in with the glide from 442.81); the 1.4x move from "second" (457.43); the rest
  card lands whole on "Felt", its lines lit as said. Small ones: the rest card's eyebrow 7.5 px lower (26 px of top
  padding, level with "Practise it."), its title and lines 6 px lower, its panel 6 px taller (to y 356).
- S13, S14: not changed (item 6 found every voiced line's speaker on screen).
- Lab probes: `lab/s08-swap/probe-checks.js`, `lab/s09-names/probe-checks.js` (also its stale ring at 1498),
  `lab/s10-sing/probe-checks.js`, `lab/s11-your-turn/probe-checks.js`, `lab/s12-recap/probe-checks.js` (also its stale
  ring at r 24): the rows for the items above. S8 103/103, S9 78/78, S10 41/41, S11 62/62, S12 64/64.
- `tools/board-geom.py` (`bg.py`): S8's predict at its new place, the tick inside No, 8g half way and at F-gap, 8h at
  F-gap; S9 at F-bracket; S11's 11e the lines alone; S12's 12c rings at 1.4x and the rest card's numbers (with a check
  of its eyebrow's padding). 0 failures.
- `tools/board-sweep.py` (`bs.py`): the 12a kicker at 443.12; the rest card one landing (498.46), its "Rest today"
  and two lines no longer landings. 190 landings, 0 failures.
- STORYBOARD (`sb.py` and two inline replacements): § Camera plan (8g's push, 8h's return, S9's push and pull, S10's
  slow push, the longest still stretch), § The framings (F-swap, F-gap, F-bracket, F-settle), rows 8d, 8f, 8g, 8h,
  9c, 9d, 9e, 10f, 10g, 11e, 12a, 12c, 12j, 12k.
- HANDOFFS (`ho.py`): § Chapter 4 (the predict and the answer, the compare, the close shot, the swap alone),
  § Framings (F-swap, F-gap, F-bracket, F-settle), § Camera moves (the new moves), § The guide and the turn (alone
  through `rest`), § The recap (card 2's move, the rest card, the Leap card's gap).
- Checks: probes S8 103/103, S9 78/78, S10 41/41, S11 62/62, S12 64/64, S13 18/18, S14 13/13 (every cut S7 to S14
  among them; the matched cut S11 to S12 at 0.40 px worst edge); clearance 0 failures and contrast all pass on S8 to
  S12; root check 0 errors (contrast 93/93); clock-lint silent; merc-tags `--check` 0 stale; board-geom and
  board-sweep 0 failures; seek order 0 px on every new move (S9 20.50: 3 px by 4 levels). Pixel cuts from 60 fps
  clips (`$S/l6-F-fix-B/cuts/CUTS.txt`): every cut S7 to S14 lands on shift (0, 0), S11 to S12's rows box too.
- measure.py, fresh whole-scene clips, 60 fps and 30 fps, holds and longest, before (the kit pass) and after: S8 3.8
  and 4.1, 0.3 to 3.7 and 4.2, 0.3; S9 4.0 and 3.9, 0.3 to 2.2 and 1.9, 0.2; S10 2.0 and 1.5, 0.2 to 1.6 and 1.1, 0.2;
  S11 2.4 and 2.7, 0.3 to 2.5 and 2.9, 0.3; S12 3.0 and 3.4, 0.4 to 2.9 and 3.3, 0.4.

## 27 November, the film's fix round after F-01, side A (S1 to S7; LEAD-ANSWERS 141)

Brief `$S/briefs/l6-fix-F-01-A.md`. Backups before any change: `$S/l6-pre-F-fix-A/` (S1 to S7, HANDOFFS, STORYBOARD,
board-geom, board-sweep, CHANGES.md, the labs' scripts). Work files: `$S/a-f01fix/` (`bin/`, `edits/`, `checks/`,
`labs/`, `seek/`, `cuts/`, `f0/`). Nothing in the kit, the passes, the cue sheet, the audio, the captions or FACTS.
- `compositions/s01-cold-open.html`: frame 0 (141, small ones): the camera starts at F-tease { 0.98622, 25.56, 1.14 },
  Lesson 5's last tease frame (its film at 563.45) fitted on both renders (beads, rings, "?"), and settles to F0 over
  the tune (0.60 to 3.60, sine.inOut), the room at the turn's layer rates; the world's type laid out again through it.
  The title's grey field: the pass over 0.55 s (39.90 to 40.45; it was 0.7), so the sphere covers the frame from
  40.45 and the field holds 0.25 s to the cut; the seven "≠" leave in 0.15 s (gone before r 115). S2 is unchanged.
- `compositions/s03-promise.html`: item 4 (44.0): the line draws from the cut (44.30), the bead over its root. Item 6:
  Merc leaps in with Tavi (52.40, his pass's own first 0.8 s shown early) and stands from 53.50 on a stand-in of his own
  pass (b9's idle, talk, idle); two hand-timed tags (`data-merc-manual`).
- `compositions/s04-recall.html`: item 4 (53.9): the line fades as the stairs rise (54.20 to 54.60), the stairs' names
  after it. Item 6: Merc's stand-in through b4a and q0 (chunks s05, s06), then his pass from frame 31 (59.70), fading
  in over 0.1 s; his tag hand-timed (`data-merc-manual`), its leap no longer shown.
- `compositions/s05-shape.html`: item 2: a slow push of 3 % about world (960, 460), 83.39 to 98.86, and its return
  99.18 to 103.45, at the turn's layer rates; the world's type laid out again at each scale.
- `compositions/s07-slide.html`: item 3: a pull to 0.94 with the slide up four (182.63 to 183.98), a push to 1.06 with
  the slide down seven (198.64 to 200.09), both about world (860, 746), and a slow return over `line-a` (201.01 to
  205.01), at the turn's layer rates; the world's type laid out again at each scale.
- Lab probes: `lab/s01-cold-open/probe-checks.js` (frame 0 at F-tease, the settle, the 0.55 s pass, the "≠" in 0.15 s;
  the kit pass's sphere and ring fixes taken in), `lab/s03-promise/probe-checks.js` (the line from the cut, Merc's
  leap and switch; the arrow at LEAD-ANSWERS 118's places), `lab/s04-recall/probe-checks.js` (Merc through b4a, the
  gates, no frame without him; the line's fade; the ring at (1238, 675)), `lab/s05-shape/probe.mjs` (S5's and S7's
  moves, their layers and corner speeds; S7's slides in world units; the rings at (1430, 479) and (1760, 633)).
  S1 82/82, S2 23/23, S3 45/45, S4 40/40, S5 39/39, S6 80/80, S7 95/95.
- `tools/board-geom.py` (`edits/bg1.py`): 1a at F-tease; 7e and 7g at F-up, 7h's landing at F-down, 7i at 1.0301 on
  the return. 0 failures. `tools/board-sweep.py`: unchanged (no landing moved), 0 failures.
- HANDOFFS (`edits/ho1.py`, `ho2.py`, `ho3.py`): § The cold open (frame 0, the pass), § The promise (the line from
  the cut), § The recall (Merc, the line's fade), the entrances, § Framings (F-tease, F-bead's time, F-shape, F-up,
  F-down), § Camera moves (five new moves, the pass's span), § The cuts (S1 to S2, S3 to S4).
- STORYBOARD (`edits/sb1.py` to `sb4.py`): rows 1a, 1k, 3a, 3c, 4a, 4b, 5d, 5g, 7e, 7h, 7i; the hosts' entrance
  paragraph, their passes and S3, S4 performances; § Camera plan (its rule's note and five rows); the framings table;
  the decided list's 32, 41.
- Checks: root check 0 errors (34 lint warnings: the 6 new are the hand-timed tags' nonzero `data-start`, the same
  warning merc-tags' own tags carry), contrast 93/93; clock-lint silent; merc-tags `--check` 30 tags, 0 stale;
  clearance 0 failures on S1, S3, S4, S5, S7; seek order 0 px on every new move (S1 3.0: 3 px by 5 levels).
- measure.py on fresh whole-scene clips, 60 fps (30 fps), holds and longest, before (the kit pass) and after: S1 2.1 s
  (2.1), 0.4 and 2.1 (2.1), 0.4; S3 0 and 0; S4 1.4 (1.5), 0.3 and 1.0 (0.7), 0.3; S5 1.4 (1.8), 0.2 and 1.3 (1.3), 0.2;
  S7 5.7 (5.6), 0.4 and 5.4 (5.2), 0.4. Item 6: every voiced and sung line from 0 to S7's end has its speaker on screen
  but b4, the promise, which 141 exempts (`$S/a-f01fix/hosts-lines.txt`).

## 27 November, the lead: `mix.py`'s examples target (LEAD-ANSWERS 141, item 7)
- `TARGET['examples']` goes from -21.0 to -19.0 LUFS (critic F-01: the sung examples ran about
  3 LU under the speech, in a lesson the viewer has to hear). Their peaks were at -14.3 dBFS, so
  there is headroom. Backup: `$S/l6-mix-pre141.py`. The mix is run again at film-draft-02, after
  the film fix round, since `sound-kit.mjs` reads the scenes.

## 27 November, the film's polish after F-02 (LEAD-ANSWERS 145; brief `briefs/l6-polish-F-02.md`)
Backups of every file changed: `$S/l6-pre-F-polish/`. Work files, measurements and patch scripts: `$S/l6-F-polish/`.
Status and resume notes: `lab/s08-swap/BUILD-NOTES.md` § Film polish after F-02.
- **`tools/mix.py`** (items 1 and 4):
  - `DUET`, `DUET_DB`: `sing-d`, `count-d`, `sing-f` and `count-f` placed at -3 dB, before the examples stem's balance
    (the stem then reads -17.0 LUFS for -16.2, so its balance gain is -2.0 dB for -2.8: the duet nets -2.2 dB, the solos
    +0.8 dB). The report records each sound's `gain_db`.
  - `FX_DB`, `FX_SHELF_DB`, `FX_SHELF_HZ`, `shelf_response()`, `fx_trim()`: after the balance, the fx stem takes -6 dB
    and an RBJ high shelf of -6 dB at 2 kHz (slope 1), each whoosh filtered on its own (causal, 0.3 s of tail). The
    response: -6.0 dB at 500 Hz, -6.4 at 1 kHz, -9.0 at 2 kHz, -11.7 at 4 kHz, -12.0 at 8 kHz; the stem -36.8 LUFS
    (one channel) after it. The report records it as `fx_trim`.
  - The rebuild sequence ran: facts-check (all passed), `mix.py` (-15.6 LUFS before its gain, -0.40 dB, so -16.0 LUFS,
    4.4 LU, -1.8 dBTP), `captions.py` (139 captions, 34 sound descriptions), `chapters.py` (12), `sound-measure.py`
    (133 notes, max 6.13 cents; full -16.0 LUFS, 4.4 LU, -1.8 dBTP; pad missing none; 0 lines over a sound), written to
    `$S/l6-F-polish/sound-measure/` so the sound step's record in `review/sound-01/` stays as it was.
- **S7** (item 6, 184.0): `TURN1`, `TURN2`: the letters' wave in both signature slides starts with the gold, as the
  line reaches its row (183.62 and 199.73), not after the settle (183.97 and 200.08); the "A" pulse (`A_PULSE`) now
  follows `TURN2` (200.28, just after "A." at 200.26).
- **S7, S8, S9** (item 2, the room breath): `BREATH`, `BREATH_K`, `breathe()`: the far glows (back) to 1 %, the bokeh
  (under) and the dust (near) to 2 %, one loop on a sine.inOut clock, scaled about a centre that swings x 960 +- 480,
  written over the camera's and the rig's transforms each frame. Spans: S7 "interval." (210.27) to `b19`'s end (223.66);
  S8 "piano," (281.58) to "a tune" (288.18); S9 the ladder's heading (316.90) to `b30` (322.21).
- **S10** (item 5, 381.50): `CL_WIPE`, `W_OUT`, `W_IN`, `W_GONE`, `W_GAP`, `planWipe()`: the block's close is the wipe by
  lines (134), S11's rule; 129.2's cross-fade and its 12 px rise are gone. Out 381.205 to 381.685, in 381.427 to
  381.804. `lab/s10-sing/probe-checks.js` + 2 rows (the 1/120 s scan, the span).
- **S12** (item 3, 12c): `ZOOM` 3.0 (was 1.4), `ZOOM_IN_D` 1.4 s (was 0.8), `ZOOM_AT` (960, 484), `TYPE_K` 1.4,
  `TICK_H`: the push goes in to the pair and lifts its centre; the rings' stroke scales with it; card 2's type stands at
  its 1.4x sizes, attached to the pushed pair. `lab/s12-recap/probe-checks.js`: the 12c and 12d rows read the new
  geometry, + 1 row (scale, fill, clearances).
- **S7's probe**: `lab/s07-slide/probe.mjs`, a copy of `lab/s05-shape/probe.mjs` (S5's lab is not this round's), its 7h
  row reading the wave from `TURN2`, + 1 row for 145.
- **Docs**: STORYBOARD 7e, 7h, 7j, 8j, 9f, 10g, 12c, 12d, the "The letters." note, the build-check line; HANDOFFS 10g's
  closed block, 12c's push, card 3. **Tools**: `board-sweep.py` (183.62, 199.73, 381.43), `board-geom.py` (12c and 12d
  at 3.0x with card 2's type at 1.4x, 7h's pulse at 200.28): 77 stills, 23 pulse peaks, 17 echo rings, 0 failures; 190
  landings, 221 word-keyed times, 0 failures.
- **Proof** (`$S/l6-F-polish/`): probes S7 96/96, S8 103/103, S9 78/78, S10 43/43, S12 65/65; clearance 0 failures on
  the five; contrast 744 of 744 at the chain's times; root check ok (lint 0 errors, 34 warnings as before, contrast
  93/93, runtime 0); clock-lint silent; merc-tags `--check` 0 stale; seek order (18 cases) 0 px but S9 24.60 (6 px by
  2 levels); cuts S6 to S7 through S12 to S13 all at shift (0, 0), 0.06 to 0.80 % of pixels by 16 or more. measure.py on
  fresh whole-scene clips, holds per 30 s and longest, 60 fps (30 fps), before and after: S7 2.7, 0.4 (2.6) and 2.7, 0.4
  (2.6); S8 1.6, 0.3 (1.8) and the same; S9 1.1, 0.2 (0.9) and 1.2, 0.3 (1.1); S10 1.6, 0.2 (1.1) and the same; S12 1.2,
  0.4 (1.4) and 1.2, 0.4 (1.4). The breath is under measure.py's floor (a 0.1 s sample's largest change under 16 levels)
  for most of its loop: it raises the centre's median change per 0.1 s (S9 0.0071 to 0.0176) but takes no hold away.

## 28 November, the final voices: the import tools on Lesson 6 (brief `briefs/l6-voices-import.md`)
Working notes and logs: `$S/l6-voices/` (`NOTES.md`).
- **`tools/ctc_align.py`, `tools/import.py`, `tools/ctc-calibration.json`: copied from Lesson 5's `tools/`, unchanged**
  (sha256 4edad52d..., f7de739b..., cf10003e...). Every path in them is the project's own (`script.json`,
  `voice-takes/`, `assets/voice/`, `assets/voice-kokoro/`, `tools/tts.py`, which is Lesson 5's byte for byte), so
  nothing needed changing. The model is not copied (disk): run both with `W2V_MODEL=$S/l5film/models/w2v`.
- **The calibration, checked on Lesson 6's scratch takes** (`assets/voice-kokoro/`: 72 Kokoro takes, 911 words;
  `$S/l6-voices/work/calib_l6.py`, result `$S/l6-voices/calibration-l6.json`). Lesson 6's own constants come out at
  +35.0 ms (starts) and +5.0 ms (ends), Lesson 5's exactly, so `ctc-calibration.json` stays as copied. Placed with
  them: starts median error 0 ms, |error| median 10 ms, 90th percentile 45 ms (worst 225 ms); ends median 0 ms,
  |error| median 15 ms, 90th percentile 70 ms (worst 520 ms). Lesson 5's own run: starts 10 and 45 ms, ends 15 and
  65 ms.

## 28 November, the final voices: 66 of 72 imported, the film re-timed, the listening copies
Backups of everything this step rewrites: `backup-pre-voices/` (`before.sha256`; the large WAVs that `mix.py` rebuilds
are not in it). Logs and the work files: `$S/l6-voices/` (`NOTES.md`).
- **66 of 72 takes.** The account reached its credit quota before b48, b49, b50, b51, b53 and o14
  (`voice-takes/report.md`). Those six keep their Kokoro takes in `assets/voice/` as stand-ins and stay out of
  `_elevenlabs.json`; `cues.py --no-tts` copies them in, so the film plays every line. The later step is one script:
  `$S/l6-voices/rerun-six.sh`.
- **`tools/import.py`** (the copy from Lesson 5): `stand_ins_md()`, IMPORT.md's table of the lines still on their
  scratch take, with the ledger's reason; IMPORT.md carries `voice-takes/DECISIONS.md` (written by hand) as
  "Decisions for this import"; `--report` writes ASR.md and IMPORT.md again from `import.json`, importing nothing.
  The copy before: `backup-pre-voices/tools/import.as-copied.py`.
- **`tools/cues.py`**: Lesson 5's pacing heading (`# Pacing: the voiced clock` and the voices the import names, when
  every line is imported), the only difference between the two films' copies; and, new, on a clock with some lines
  still scratch, `# Pacing: the voiced clock, but for N scratch stand-ins (<ids>)`. Nothing in the clock changed.
- **`tools/script-md.py`**: the heading and the first paragraph say "voiced", "voiced but for N lines" (naming them)
  or "scratch clock" from `_elevenlabs.json`. On the scratch clock its output is byte for byte the old tool's.
- **`tools/gen-root.py`: not changed; run aside** (`$S/l6-voices/root-aside/`, `MIX=full`), as Lesson 5 did
  (its DECISIONS 252): on a re-time it writes the root `data-duration` of each built scene whose length moved, and
  this step does not touch a scene file. Only `assets/scenes.js` and `index.html` were installed, before `mix.py`
  (`sound-kit.mjs` reads the scene table), `chapters.py` and `script-md.py`. Twelve scenes wait for their number,
  to be written in place before any render: s01 40.700 to 42.235, s03 9.470 to 9.770, s04 17.210 to 23.515, s05
  39.150 to 40.425, s06 54.365 to 58.070, s07 59.715 to 62.505, s08 68.615 to 66.940, s09 60.810 to 68.095, s10
  30.590 to 32.765, s11 58.430 to 61.320, s12 72.480 to 74.325, s13 10.205 to 9.905 (s02 and s14 unchanged).
- **Regenerated on the new clock** (9:19.7, 559.670 s; the scratch clock 531.54 s): `cues.json`, `assets/cues.js`,
  `assets/audio/voice.wav`, `PACING.md`, `assets/scenes.js`, `index.html`, `assets/audio/` (`kit-sound.json`,
  `full.wav`, `music-only.wav`, `stems/`, `mix-report.json`), `captions/` (139 captions, 34 sound descriptions;
  12 chapters), `SCRIPT.md`; `sound-measure.py` into `$S/l6-voices/sound-measure/`, so `review/sound-01/` stays as
  the sound step left it. The mix: -16.0 LUFS, 5.0 LU, -2.2 dBTP (gain -0.80 dB); the voice limiter now takes 5.1 dB
  at most, inside b50, a scratch stand-in, and 9.9 s in all (the scratch voices: 6.8 dB, 65.9 s).
- **Not regenerated, stale until the hosts' passes:** `merc/shots/`, `assets/merc/`, every scene's Merc tags and the
  twelve root durations. `board-cues.json` is the board's frozen clock and was not touched (`board-clock.py`'s
  header: never regenerate it).
- **New in `renders/`**: `voices-final-listen.mp3` (the full mix, 192 kbps) and `voices-final-voice-only.mp3` (the
  voice stem), each put back up by the 0.27 and 0.26 dB the encoder takes off.

## 28 November, the final run, part A: S1 to S11 on the new clock (brief `briefs/l6-final-run.md`; LEAD-ANSWERS 147)

State and resume notes: `lab/final-run/NOTES.md`. Copies of everything this run rewrites: `lab/final-run/before/`
(`before.sha256`).

- **gen-root.py, in place** (`MIX=full`): the 12 root `data-duration` values of the re-time (s01 42.235, s03
  9.770, s04 23.515, s05 40.425, s06 58.070, s07 62.505, s08 66.940, s09 68.095, s10 32.765, s11 61.320, s12
  74.325, s13 9.905), nothing else: the diff of the scene files is those 12 lines, and the files equal
  `$S/l6-voices/root-aside/compositions/`; `index.html` and `assets/scenes.js` unchanged (already installed).
  S12's and S13's lengths move again after the six (part B).
- **The clock-lint mark**: `s12-recap.html:131` carries `// clock-lint: ok` (its 1.70 is an offset after
  `card`, equal to b43's "I" by chance). clock-lint is silent. `check`: 0 errors, the 34 standing warnings,
  contrast 101 of 101, layout 0.
- **merc-shots.py, the final run's additions** (under `--final` only; without it the four shots come out byte
  for byte as before: `lab/final-run/nonfinal-check/`):
  - **Merc's entrance with Tavi** (LEAD-ANSWERS 141 item 6, 142): `MERC_IN`, his leap in from the left on her
    leap, 1.38 s before his own b4a (54.23), so his pass talks b4a and the F-01 fix round's stand-in retires. b4,
    the promise's voice over, is running when he comes in and stays unvoiced on him: a host's own line that
    started before its pass is skipped, as a line the other host is speaking already is (141 allows b4).
  - **A breath in before each host's own sung sound** (Lesson 5 DECISIONS 245 and 258, as Lesson 5's final run
    built it): the small o (level 0.05, no sound, no arcs) for 0.15 s before the first note, `sing` from 0.05 s
    before it; the entry goes before the notes, so a note still sounding wins where they meet; an assert keeps it
    off the host's own lines. 26 breaths over the 21 sounds: Merc 21 (line-c and line-fs in m01), Tavi 5 (`octave`,
    `sing-d`, `count-d`, `sing-f`, `count-f`: the duet). `final-report.md` counts them.
  - Already in the tool (Lesson 5's accepted profile, DECISIONS 245): the breath in before a phrase after a pause
    of 0.25 s or more, the blinks, the talk cycle at 5.5 a second, no eye move within 0.2 s of a cut, S13 and S14's
    chunks at 400, 60 fps on the film's grid, no sparkles. Not yet built: the end chunks on the final clock and
    Tavi's end-card `hop` (part B, after the six).
- **S3 and S4: the stand-in retires.** The hand-timed `data-merc-manual` tags (`-m-blue-lead`, `-m-blue-stand`,
  `-m-blue-stand2`, S4's hand-timed `-m-blue`) and their switching gates are replaced by one `m-blue` tag pair a
  scene, timed by `merc-tags.py` like Tavi's (chunks `m-blue-s03`, `m-blue-s04`), and one `L.mercGate` (S3 with
  the leap from his pass's first frame, `MERC_ROOTS['m-blue-s03'].t0`). Their probes re-keyed: S3's "in by 53.5"
  (an old film time) is now "before b4a", the switch rows go; S4's three-gate rows become one gate shown on every
  1/120 s of the first 6.1 s.
- **merc-queue.py: `--scenes=<ids>`** renders only those scenes' jobs, so S1 to S11 render now and S12 to S14
  after the six (default: every job, as before).
- **The 20 jobs** (S1 to S11, 54,850 frames at 60 fps, 17:54:54 to 20:19:30 UTC, `merc/render.log`): 2 h 25 min,
  139 to 213 ms a frame. `merc-tags.py --check`: 11 of 11 scenes, 40 tags, 0 stale, 0 problems.
- **roots, joins and verify on a part-A view** (`lab/final-run/partA-root/`: the shots with S1 to S11's chunks only,
  and only this run's dumps): run on the whole project, `merc-roots.py` stops on the scratch `m-blue-s12` (its
  sidecar's range is the old clock's), `merc-joins.py` stops on the same, and `merc-verify.py` reads the scratch
  step's dumps of 21 November (old frame numbers) as misplaced frames. On the view: verify 20 files, 54,850 frames,
  every one whole; joins 16 of 16 boundaries; `assets/merc/roots.js` is the view's 20 chunks plus the six S12 to S14
  entries kept from the scratch passes (named in the file's header) until part B rewrites it whole.
  `merc/review/joins.md` and `verify.md` are the view's. No tool changed for this.
- **The checks on S1 to S11** (`lab/final-run/run-checks-A.sh`, finished 21:24 UTC 28 November): probes S1 to S11
  pass but for S8 (2 rows) and S9 (2 rows), which fail on the new clock's word timing (findings for the director, not
  probe faults); probes re-keyed from old film times: S3 (the pull's 7.8 s, "in by 53.5"), S4 (one gate), S10 (353.90 to
  358.50, 381.15 to 382.05) and S11 (the three wipe windows), each to its scene's own words. Clearance 0 failures but
  S4 and S6 (two pairs each, new with the re-time). Contrast at the builders' times re-keyed to the new clock
  (`lab/final-run/rekey.py`; five even times in S5 and S6): every run passes, 0 findings. Seek order S3 and S4: 0 px.
  Holds (`lab/final-run/HOLDS-A.md`): S1 to S11 0.63 s per 30 s on the final passes against draft 03's 1.60; no scene
  over 1 s per 30 s, the longest 0.2 s.

## 3 December, the final run: LEAD-ANSWERS 148's six fixes in S4, S6, S8 and S9

Copies first: `lab/final-run/before-148/`. Only these lines changed in the scenes; no kit, script, FACTS, shots or passes.
- **S8, b22's push** (item 1): `PUSH_D = min(1.8, word('b22', 'rise') - 0.05 - at('b22'))`: 1.445 s (was 1.8), landing
  0.050 s before "rise" (was 0.30 s after), start and `power2.inOut` kept.
- **S8, the light on "so"** (item 2): `SO_RUN = min(0.8, PREDICT_OUT - 0.05 - SO)`, `L.run(t, SO, SO_RUN - 0.2)`: its run
  0.62 s (was 0.8), gone 0.05 s before PREDICT_OUT (was 0.13 s after).
- **S9, the push** (item 3): from b27's "letters" (the first word from "counting" on that keeps it to 16.0 s; "counting"
  gives 16.5): 15.9 s (was 18.8), corners 12.3, 35.9, 8.6, 34.9 px a second (slowest was 7.3); F-bracket, its pivot, the
  landing at b28's end and the pull unchanged.
- **S9, the ruler's rows** (item 4): no scene change. Their lights finish 1.07 s before FILL2; the 0.93 the probe read at
  FILL2 - 0.05 is the count's own settle (124 item 1: a 1 s hold, then 0.3 s back), which starts 0.07 s before "perfect"
  on this clock. The probe now reads the rows at FILL2 - 0.1, the call's rule: 1 1 1 1 1.
- **S4, "mi = F♯"** (item 5): its up-fast exit rises 12 px (the kit's 16, nudged 4 px: `out.dy * 0.75`). At 480 fps its
  closest frame to the stairs was 11.3 px; now no frame under 13 px.
- **S6, the chapter kicker** (item 6): `GROW1` on b10's first word "The" (0.02 s after the line's start). Measured at 480
  fps the leap pair's copies cross the kicker's row at about 1,800 px a second and pass 5.2 px from its end, beyond a
  4 px nudge; on "The" no 60 fps frame of the scene's grid (the film's: S6 starts on it) shows them under 13 px. They
  still pass 5.6 px from it between frames.
- Probes re-keyed to the call: S8's push row (at most 1.8 s, 0.050 before "rise") and "so" row (run >= 0.4, gone >= 0.05
  before PREDICT_OUT); S9's push rows (from "letters", <= 16.0 s, push corners over 8.5) and the ruler's rows at FILL2 - 0.1.
- Checks (`lab/final-run/run-148.sh`): probes S4 35/35, S6 80/80, S8 103/103, S9 78/78; clearance 0 failures on all four;
  contrast every run passes, 0 findings; seek order on the changed moves 0 px by 16 or more (largest 10 levels, S4 at
  16.05 during the fade); 60 fps clips and measure: S4 0.6 s per 30 s, S6 1.0, S8 0.6, S9 0.7 (was 0.6: the push starts
  2.9 s later), longest 0.2 s each; root check 0 errors, 28 warnings (34 before: the S3 and S4 hand-timed tags are gone);
  clock-lint silent.

## 3 December, the final run, part B: the six takes, S12 to S14's passes, the render (brief `briefs/l6-final-run.md`)

On the director's word that the six takes are in. Copies of what part B rewrites: `lab/final-run/before-B/`.

- **The six** (b48, b49, b50, b51, b53, o14): made on 3 December in the account's other workspace with copies of the same
  two voices (Merc `Ivp5Jej5rXt8Jl5NLW1B` for `B4fBPRmasEsTgd6YlSok`, Tavi `XYny48LKIm88HHO5LW6u` for
  `nIlUZMilnuQseg9riG4H`). `$S/l6-voices/rerun-six.sh` run as written (`lab/final-run/run-B1.sh`, 22:50 to 22:59 UTC;
  logs in `$S/l6-voices/rerun/`): 6 imported, 72 listed; the clock 562.105 s (S12 to S14 move: S12 74.325 to 76.685 s,
  S13 9.905 to 9.980 s; nothing before S12's start, 469.24, moves); the mix -16.0 LUFS, -2.8 dBTP; captions 139,
  chapters, SCRIPT.md; facts-check passes. Then `gen-root.py` in place (the two data-durations only), `check` 0 errors,
  28 warnings, contrast 94/94, and clock-lint silent. `voice-takes/DECISIONS.md` item 3 rewritten (no stand-ins left,
  the workspace and the voice copies), and `tools/import.py --report` run again. b49's words check hears "Free:
  mercurypitch dot com" as "three mercury pitch god come" (the line's mean -0.39): for a person to hear; not re-taken.
- **`merc-shots.py`, item 4 (LEAD-ANSWERS 136 item 6):** under `--final`, Tavi's end-card state is the renderer's `hop`
  (held HOP_LEN), not a `celebrate` cycle, with no sparkles (`'sparkles': 'none'`, as every final shot) and no floor stop
  marks (`light: {stops: [0, 0, 0]}` on m-orange, as Merc's hops; Lesson 5 DECISIONS 162). Without `--final` nothing
  changes. The `stops` slot lights only a hop's floor marks (merc-orange.js: `uLight[4]` is read only under `uStops.w`,
  which only the hop sets), and Tavi has no hop before S14.
- **S14** (`compositions/s14-end.html`): the four tags lose 135's `data-merc-lead="-0.900"` stopgap and its comment; Tavi's
  190 px carry now rides the hop's air (`L.HOP`: from `end` + 0.05 + 0.12, 0.41 s up, `L.carry`), not the leap's that
  the kit's `L.HOSTS.endMoves` times it to (the kit is not touched: KIT PASS, endMoves still assumes `celebrate`).
- **S13** (`compositions/s13-next.html`): 135's stopgap retires: the four `-hold` tags, the manual timing on the other
  four (merc-tags.py now times them), and the two breathing hold gates; the boxes come from the two pass gates.
- **The proof that S1 to S11's chunks stay** (`lab/final-run/prove-shots.py`): over every frame of every S1 to S11 chunk,
  the new shots give the same cue state (and every cue up to there), the same bias and arcs as merc-pass interpolates
  them, the same voice entries and envelope files, the same settings and chunk ranges; only m-orange's `light` is new
  (above). So their WebMs and sidecars were touched (`logs/B2-touched.txt`) and only S12 to S14 render
  (`lab/final-run/run-B2.sh`).
- **S12 to S14's passes** (`run-B2.sh`, 23:05 to 23:55 UTC): 6 jobs, 11,162 frames at 60 fps. `merc-roots.py` rewrote
  `assets/merc/roots.js` whole (26 chunks; the scratch S12 to S14 entries are gone); `merc-joins.py` 22 of 22
  boundaries join; `merc-tags.py` timed S12, S13 and S14; the tags check 14 of 14 scenes, 0 problems.
- **Verify and the passes sheet on a whole-film view** (`lab/final-run/partB-root/`, as part A's view: the shots, and
  only this run's dumps, 288 of the 558 in `merc/lab/dump/`). On the whole project, `merc-verify.py` reads five of the
  21 November dumps (old frame numbers inside the new S3 to S5 chunks) as misplaced frames, and `merc-passes.py`'s
  `feet()` stops on one of them. On the view: 26 files, 66,012 frames, every one whole but one finding: m-orange-s13
  holds 4 identical frames (67 ms) at 548.38, in Tavi's `listen`, where RUN_MAX is 3 (set for 30 fps passes, where
  that is 2 frames). Not re-rendered. The view's `verify.md` and `contact-sheet.png` are installed in `merc/review/`.
- **`tools/merc-sheet.py`:** Tavi's end-card landing is found as her last `celebrate` or `hop` (it assumed two
  `celebrate` cycles), its top at 0.325 s into a hop (0.365 into a celebrate), and the footer names the final clock when
  the shots are final.
- **S12's checks on the final clock** (`run-checks-B.sh`; group E's records in `lab/final-run/before-B/probes/`):
  - **Probe: two rows held scratch-clock film times; re-keyed** (as in part A): "Ear Lab's Leap" lands on b51's second
    "Ear", now read from the clock (509.88 on the scratch clock, 540.24 now); the carried beads' r 14 row reads at
    `card` + 2.015 (COL_IN; 514.60 on the scratch clock, 545.39 now). 65 of 65 pass.
  - **Clearance: one failure, fixed in the scene.** As card 1 leaves, "+7" rises 24 px toward the upper line's leap and
    came 10.4 px from it on its last visible frame (14.50 s, 10.5 px at 480 fps; group E's record had 12.4 px on the
    scratch clock). `compositions/s12-recap.html`: "+7" alone drifts 4 px right on the rise's own curve as it leaves
    (`dx: 4 * P(t, nOut, UP, 'power2.in')`); its rest place, its rise and every other leave are unchanged. After: 0
    failures at 60 fps over the whole scene, none under 13 px at 480 fps over 14.2 to 14.8; the six listed 12 to 13 px
    pairs are as before. The fix went in at 00:32 UTC, before any piece that holds S12 rendered.
  - Seek order on the changed move: 14.40 and 14.48 are 0 px. At 14.30 after a seek to 14.6, "the intervals" (card 1's
    answer, not the "+7") sits 0.35 px higher and a little fainter than seeked to directly (3,052 px differ, largest
    84 levels); its leave starts at 14.315, so the direct frame is the right one. A render runs forward, so it does not
    meet this; noted, not changed.
- B4, the joins in time (`review/final-film/joins-motion.md`): no join repeats or skips a frame. Each piece is one
  group of pictures, so every join is a key frame and carries a one-frame step of a level or two (mean 0.21 to 0.52).
  The largest is join 15 at 450.000 s: the edges of S11's static safety text re-coded, 16,386 pixels over 16; the frame
  before the join is the softer one against the snapshot (17,626 against 8,147 pixels). An encoder effect, not a render
  one; left as it is, and on DELIVERY's list to watch.
- B5: `DELIVERY.md` and `LEDGER.md` (new). The b49 Scribe record copied into `voice-takes/b49-scribe.json`. The pieces
  (`renders/pieces/`, 337 MB) and piece projects (`$S/l6film-pieces/`) deleted once the joined film was proved.
