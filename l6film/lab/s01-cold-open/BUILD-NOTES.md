# s01-cold-open: build notes (group A)

State: BUILT and PROVEN (26 November), fixed for critic round 01, then the polish pass after round 02 (LEAD-ANSWERS 118,
27 November: the last section; its state is there).

## The file
`compositions/s01-cold-open.html`, 40.700 s. Tags by `python3 tools/merc-tags.py s01-cold-open` (m01-blue, m01-orange and
their reflections). Rows 1a to 1k, on the kit only, but for the three local pieces below.

## Anchors (every time a cue, a word or a duration; `tools/clock-lint.py` prints nothing)
| Row | What | Anchor | Why |
| - | - | - | - |
| 1a | each bead's light, its echo ring, the stretch drawn to the next bead | `L.TUNE.onsets(at('line-c'))` | the sound itself |
| 1a | the kicker leaves | `at('line-c', 'end', -0.2)` | gone as the line is whole |
| 1b | the seven arrows; "+6 semitones" | `word('b1', 'move')`; `word('b1', 'six')` | the words they show |
| 1c | the running light; her guess; the "?" pulse | `word('o1', 'every')`; `'different'`; `'tune'` | |
| 1d | the push, 2.2 s | `word('b2', 0, 'start', 0.06)` | `L.MOVES`; lands 0.35 s before "What" |
| 1d | the light on C; pill 1; the beads' pulse; pill 2; the gaps' light | `word('b2', 'C')`; `'some'`; `'notes'`; `'the gaps'`; `'gaps'` | |
| 1e | the ring | `at('predict')` to its end | the pause |
| 1f | the lift: off 0.25, travel, settle 0.35 | `at('lift')` to `at('lift', 'end')` (travel = the pause less 0.6) | lands as the pause ends, 0.10 s before `line-fs` |
| 1f | the guess fades; the dashed copy vanishes | `at('lift')`; 0.07 s before the settle | |
| 1g | the lights and rings on F sharp | `L.TUNE.onsets(at('line-fs'))` | |
| 1h | the seven "≠"; "no note the same" | `word('b3', 'Not')`; `'matches'` | |
| 1i | "+6 semitones" leaves; hook line 1 and the "?" pulse; the "?" leaves; the two first beads; hook line 2 | `at('o2')`; `word('o2', 'why')`; `'can'`; `'any'`, `'note'`; `'and'` | |
| 1j | the check, pill 1's dim, the gold pairs; "every gap the same" | `word('b3a', 'gaps')`; `'every'` | |
| 1k | the slide-out; the statements, pills and ring fade; the hook up fast; the pass | `at('hook')`, + 0.10, + 0.15, + 0.40 | LEAD-ANSWERS 84 |

## Built locally (the kit might offer)
1. **World type that rides the push** ("+6 semitones", her guess): each in its own `L.typeLayer(room, { max: 1.2 })`, the
   layer's div carrying alpha and the up-fast rise (`placeType`). A `float: true` label inside the camera's layer is
   rastered at 1x and scaled up 1.2; a float label inside a type layer comes out at 1 / max.
2. **The hook's two lines are one unit for `tools/clearance.mjs`**: both float labels sit in a div marked
   `data-own="hook"` (the board's `text:hook`). Unmarked, line 2 "arrives" 11.0 px under line 1 and fails
   (LEAD-ANSWERS 79 and 96 accept the pair; the kit's lab only ever showed both lines standing).
3. **The echo ring of the moved line's seventh bead** grows to 1.9 times its radius and is 2 px wide on screen
   (`L.echoRings` in the scene); the chart's own ring (2 times, and 2.4 px wide at F-lift, since it divides its stroke by
   the place's scale only) came 11.2 px from the copy's "?" (10.8 at full reach). The board measures that ring to its
   centre line, 12.0 px. Now 13.4 px. The other fifteen rings are the chart's.

## Proof (all in `lab/s01-cold-open/`)
- `PROBE.md`: 65 of 65 (frame 0 on Lesson 5's pixels; F-lift and F-bead; the lift rigid over 85 frames, 0 px, landed
  0 px from the dashed copy; every label at its HANDOFFS place; the cut to S2). Run: `node lab/s01-cold-open/probe.mjs s01-cold-open`.
- `CLEARANCE.md`: 0 failures over 2443 frames, nothing listed.
- `CONTRAST.txt`: 17 of 17 and 62 of 62 at ten times; layout 0 issues. `ROOT-CHECK.txt`: the root, 0 errors.
- `clip-60.mp4` (the whole scene, 60 fps, scratch voice), `clip-30.mp4` (every second frame of it),
  `clip-1d-1h-12.00.mp4` (the director's clip, 12.00 to 30.30), `clip-push-12.00.mp4`, `clip-lift-22.40.mp4`,
  `clip-pass-39.00.mp4`; `measure-clip-*/summary.md`.
- measure.py, whole scene: holds 2.1 s in 40.7 s (1.5 s per 30 s), longest 0.4 s (14.3: the push has landed, "What" not
  yet said); the lift 0 holds, its off registers (mean 1.98, largest 192 at 22.8); the pass 0 holds.
- Stills: `clip-still-<t>.png` (41 of them), sheets `sheet-1.png` to `sheet-7.png`; dense sheets `dense-lift/`,
  `dense-lift-off/`, `dense-push/`, `dense-pass/`.
- `CUTS.md` and `cut-*.png`: the four cuts and frame 0 on rendered pixels. `COLOUR-GATE.md`, `colour-gate-1j.png`.
- Tools written here, used by all four scenes: `probe.mjs`, `probe-lib.js`, `prove.sh`, `contrast.sh`, `cuts.py`,
  `colour-gate.py`, `sheet.py`.

## Re-running after a change
`bash lab/s01-cold-open/prove.sh s01-cold-open <stills>` (6 minutes), then cut the three short clips from `clip-60.mp4`
(`ffmpeg -ss 12.0 -t 2.8`, `-ss 22.4 -t 2.0`, `-ss 39.0 -t 1.7`, `-ss 12.0 -t 18.3`), the probe, `tools/clearance.mjs`,
`bash lab/s01-cold-open/contrast.sh s01-cold-open`.

## Fix round (LEAD-ANSWERS 104 to 110, and 115 for the push), 26 November: DONE

State: done and proven; a second builder took the round over from the first (stopped on a usage limit after the
proofs below) and checked every call on its stills. Nothing in progress. Everything below was made after the last
code change (S1 19:43:57, S2 19:14, S3 19:15, `assets/lib/frames.js` 19:30).

- Changed: `assets/lib/frames.js` (`L.approach`, and `L.approach.sphere`, the one body S1 grows and S2 shrinks), S1,
  S2, S3; S4 not touched. `tools/board-geom.py`, `tools/board-sweep.py`, HANDOFFS and STORYBOARD (rows 1f to 3c),
  all logged in `tools/CHANGES.md` (26 November, group A's builder). Backups: `$S/l6-pre-A-fix/`.
- 104, the pass: one opaque sphere, alpha 1 all the way (the probe's least 1.000, no stroke), the top layer over the
  staves and the bokeh; its shading goes to the field's values as it covers the frame (k = 1.1 c / (c + 0.1)), so at
  r 1200 it is the field. First frame 4.41 px (then 13.5, 23.8; was 24 to 32 in one frame); the staves' and the
  bokeh's lift eases in over the same 0.12 s. The pass clip's frame change at the start 0.40, 0.71, 1.67, 2.59, 3.34
  (was 0.39 to 5.09 in one frame); measure.py on it: 0 holds, no single-frame events. Mean luma
  (`LUMA-PASS.txt`): 25.38 at 39.933, then up on every frame to 41.24 at the cut but two (39.967 -0.01, 40.300
  -0.05, under a tenth of a level, encode noise beside rises of 0.1 to 0.8); the pass's first two frames still fall
  (-0.18, -0.10) as the hook's last 0.05 s up fast (to 39.95, call 84) and the "≠" fade from 39.90. Before it
  31.9 to 25.7 over 39.60 to 39.90 is the statements, the pills and the hook leaving (call 84). S2 opens by
  shrinking the same sphere (`sheet-fix-open.png` in `lab/s02-title/`): no flat disc, no flip to chrome.
- 105: "+6 semitones" up fast 28.25 to 28.55 (probe: 0.03 s after the last note's end, 0.04 s before "Not");
  `clip-still-28.60.png` and `29.00.png`: gone before the first "≠".
- 106: the spent ring 22.71 to 22.91 (probe: 0.50 half way, 0 at the end); no ring beside pill 1 in any still after.
- 109: the check lands alone (37.28, every pair 0); pairs 37.28 to 37.98; the answer whole 1.62 s before 39.60;
  `clip-still-37.10.png` (check, no gold) and `37.40.png` (pair 1 coming in).
- 110, S2's notes 3 and 4: they now hop in under the shrinking sphere (painted over them) and come out from
  behind its edge at 0.27 to 0.30 (film 40.97 to 41.00, three frames; note 3's head about 4 px from its edge at
  0.30), clear from 0.317 (`lab/s02-title/dense-notes-34.png`, frame-exact crops 0.200 to 0.383). Not changed this round.
- 115, the push 12.20 to 14.40 (1 to 1.2x about world (920, 520), 2.2 s, power2.inOut; not a slow push by HANDOFFS'
  own measure): the frame's four corners on the world layer travel 211, 225, 215 and 229 px, 96 to 104 px a second
  on average (about 3 times that at its middle); the far layer's corner 53 px (24 px a second), the near 338. Under
  8 px a second only in the ease's first and last 0.18 s.
- Proof: probes S1 81/81, S2 23/23, S3 38/38 (S4 31/31 again, its cut from S3); `tools/clearance.mjs` 0 failures on
  S1, S2, S3 (S4 again 0); contrast S1 17/17 and 61/61, S2 8/8, S3 14/14 (the kicker at each of its times); the root
  check 0 errors (`ROOT-CHECK.txt`); `tools/clock-lint.py` silent; `merc-tags.py --check` 0 stale on S1 to S4;
  `board-geom.py` and `board-sweep.py` 0 failures (194 landings); `CUTS.md` (S1 to S2 mean 0.23, largest 4).
- Clips: `clip-60.mp4` and `clip-30.mp4` of S1, S2, S3; `clip-pass-s1-s2-60.mp4` (39.50 to S2's 1.00);
  `clip-push-12.00.mp4`, `clip-lift-22.40.mp4`, `clip-1d-1h-12.00.mp4`, each with its `measure-clip-*/`.
  measure.py: S1 2.1 s of holds (1.5 per 30 s), longest 0.4 s (14.3, call 110), as before; S2 and S3 none.
- Stills: `clip-still-<t>.png` in each lab; sheets `sheet-fix-1.png`, `sheet-fix-2.png`, `sheet-fix-pass.png` here,
  `sheet-fix-open.png`, `sheet-fix-exit.png` in S2, `sheet-fix-1.png`, `sheet-fix-2.png` in S3.
- Left as found: `$S/tmp/a-*` (the first builder's scratch).

## Polish pass (LEAD-ANSWERS 118), 27 November: DONE

State: done and proven, 01:17 UTC. Nothing in progress. No critic round follows (the owner looks next). Everything
below was made after the last code change (S1 00:34, S2 01:06, S3 00:35, `assets/lib/frames.js` before 00:34; its
header comment at 00:46). Backups: `$S/l6-pre-A-polish/` (the four source files as round 02 left them) and
`$S/l6-pre-A-polish/clips/` (round 02's clips and proof files). Scratch: `$S/a-polish/`. This pass's probes, in
`lab/s01-cold-open/polish/`: `eval.mjs` (shots.mjs's harness, running one script in the page), `pass-stats.js`
(the sphere frame by frame), `s2-notes.js` (S2's notes against the sphere), `s3-arrow.js` (the arrow against both beads).

### The pass's sphere (kit: `L.approach.sphere`, `assets/lib/frames.js`; logged in `tools/CHANGES.md`)
- Its one small specular is in its own layer, never blurred: whole to r 900 and gone by r 1200 (smoothstep). It
  went as (1 - k)^2 in round 02, gone by about 40.33. r 900 falls at 40.533; the specular goes over 40.55 to 40.60
  (h 0.90, 0.61, 0.23, 0).
- The darkening comes out of the falloff: the body's outer stops (0 at the hot spot, 0.25, 0.7, then 1 to the edge)
  darken toward the ground by e. e is solved each frame on the frame's 12 px grid, so that the body and its specular
  put round 02's light on the frame (e 0.10 at 40.27, 0.27 at 40.40, at most 0.41 at 40.47, 0 at 40.60;
  `polish/pass-stats.json`). The
  highlight's stops lag k by 0.35 to r 600, and by none from r 1000. The frame's mean luma runs up to 1.0 ahead of
  round 02's curve, coming in from r 220 to 420 and given back from r 600 to 1200 (round 02 stood level at 40.30).
  `L.approach`, its timing model and `lift(t)` are unchanged. Only S1 (`L.approach`) and S2 (`L.approach.sphere`)
  draw it.
- Stills (from `clip-60.mp4`): `clip-still-40.28.png`, `40.33`, `40.40`, `40.50`, `40.53` (r 899, the specular still
  whole and crisp over a 60 px defocus), `40.57`; sheet `polish/sheet-pass.png`.
- Mean luma (`LUMA-PASS.txt`, luma.py on `clip-pass-s1-s2-60.mp4`): 25.17 at 39.933, then 25.30, **25.28 (-0.02 at
  39.967)**, 25.58, and up on every frame after that to 41.03 at 40.600 and 41.21 at 40.683 (41.24 at the cut).
  From 39.983 to 40.600 each frame rises by +0.05 (40.517) to +1.03, and the held field adds +0.01 to +0.09 a frame
  to the cut. The one fall, 39.967, comes before the sphere shows (it is still the chart's bead at r 26.7). It is
  the "≠" fade, the camera's first eased frame and the chart's dim, split over the frame at encode-noise size.
  Round 02's clip had -0.01 at the same frame. Not changed.
- The first frame of the pass changes the frame by 1.07 (mean absolute, 39.900 to 39.917), as in round 02. The
  next two frames, 1.97 and 2.83, are the hosts finishing their slide out. The bead moves 1.0 px in it.
- `clip-pass-s1-s2-60.mp4`, measure.py (`measure-clip-pass-s1-s2/`): 0 holds, no single-frame events; dense sheets
  `dense-pass/`.

### The kicker "WHAT WILL STILL MATCH?" (S1, 1d to 1f)
- `L.kicker` on the hud, x 120, baseline 110 (ink x 121 to 626, y 88 to 110 on screen). In on "What" (`word('b2',
  'What')`, 14.75): 0.2 s alpha, linear, while it glides 18 px in from the left (0.45 s, power2.out, settled 15.20).
  Out with the ring timer from the lift (`at('lift')`, 22.72 to 22.92, 0.2 s, linear). It does not stay longer:
  the hook's first line (30.79) stands on its row (x 430 to 1495, y 85 to 135).
- Stills: `clip-still-14.60.png` (not yet), `14.75` (starting), `14.90`, `15.20`, `17.70`, `22.72`, `22.80`,
  `22.92` (gone); sheet `polish/sheet-kicker.png`.
- Contrast: `CONTRAST.txt` 19 of 19 at 3.0, 7.5, 11.7, 20.0 and 22.0 (round 02: 17; the kicker at 20.0 and 22.0),
  and 61 of 61. Measured on the clip's pixels, ink-2 on its ground: 8.3:1 (7.7:1 against its ground's brightest
  5 %) at 15.20, 17.70 and 22.72.
- The 0.4 s rule: it lands 3.87 s after "a different tune?" (10.88) and 2.91 s before pill 1 (17.66); the push
  lands 0.35 s before it (a camera, not a label, as the board counts).

### The ghost line (S1, from the lift): cut at its rings' outer edges, in S1 alone
A mask on the ghost line's segments (`ch.lines.ghost`), in chart units, cuts a disc of each ring's outer radius
(TU.R, 20: the ring r 19, 2 wide) at its seven beads. The first ring's disc scales with its pulse on "any". The
gold and the faint ghost stroke now stop at each ring's edge, and nothing runs inside a ring. The kit's `L.TUNE` is
unchanged, as call 110 keeps that for the kit pass. Crop: `polish/ghost-rings-37.40.png` (rings 1, 2, 4 and 7 at
37.40, from the clip).

### Proof
- `CLEARANCE.md`: 0 failures over 2443 frames, nothing listed (S2 217 frames, S3 569 frames: 0 and 0).
- measure.py on `clip-60.mp4` (`measure-clip-60/`): 2.0 s of holds in 40.7 s (1.5 s per 30 s), longest 0.4 s (14.3),
  no final hold; single-frame events only at 1.15 to 1.28 s (the tune's line, as before).
- `ROOT-CHECK.txt`: the root check, 0 errors, 0 warnings, layout 0 issues, contrast 48 of 48 (01:17). clock-lint
  silent on every scene. `merc-tags.py s01-cold-open s02-title s03-promise --check`: 6 tags, 0 stale.
- `CUTS.md`: S1 to S2 0.23 mean, 4 largest (round 02: 0.23, 4); S2 to S3 0.40, 199, the bead 5.0 px apart, one frame
  of its flight (0.39, 198); S3 to S4 0.44, 101 (0.44, 101).
- Clips: `clip-60.mp4`, `clip-30.mp4` (S1, S2, S3, fresh), `clip-pass-s1-s2-60.mp4`.
- Not re-run: the probe (`probe.mjs`) and the colour gate. No marks they check moved, except S2's notes 3 and 4 and
  S3's arrow, both measured by this pass's probes above.

## For the kit pass (the docs and the board tools take these: group B's fix round holds them now)
- **STORYBOARD row 1d**: add after the push's landing: 'On "What" (14.75) the kicker "WHAT WILL STILL MATCH?" lands at
  (120, 110), in the series' kicker style (JetBrains Mono 500 30, tracking .18em, ink-2), b2's own words shortened:
  the predict's question on mute (LEAD-ANSWERS 118).' Row 1e: it stands through the predict. Row 1f: 'Her guess
  fades (22.72 to 22.92), and the spent ring timer and the kicker with it (0.2 s, linear)'.
- **`tools/board-sweep.py`**: one landing more, `(14.75, 'kicker "WHAT WILL STILL MATCH?"', '1d')`: 195 landings.
  "What" (14.75) is a new word-keyed time in 1d. STORYBOARD § Build checks: the counts (194 to 195 landings; its
  word-keyed count from the tool).
- **`tools/board-geom.py`**: the kicker, frame-fixed at (120, 110), in S1's stills from "What" to the lift (1d's
  stills after 14.75, 1e, and 1f's first frame), as "BY THE END" is in S3's. Its ink on screen: x 121 to 626, y 88
  to 110. Nothing is near it: the board's nearest is "a different tune?" (y 270 to 320 at F-lift).
- **HANDOFFS § The cold open**: the kicker (as above). The approach's paragraph: "its specular goes" becomes "its one
  small crisp specular stays whole, never defocused, to r 900 (40.53) and goes by r 1200 (40.60); the light it keeps
  is taken out of the falloff, whose outer stops darken toward the ground, so the frame's mean luma stays on its
  curve". The luma numbers: 25.2 at 39.93 to 41.2 at 40.68 (luma.py's Rec. 709; critic A-02 read 27.1 to 42.9),
  +0.05 to +1.03 a frame from 39.983 to 40.600. The ghost (from the lift): "its line stops at its hollow rings'
  outer edges" (S1 does this locally; whether `L.TUNE` takes it for every ghost is call 110's kit-pass question).
- **HANDOFFS § Carried (Title)** and **STORYBOARD row 2**: "five quarter notes hop in with the sting's five chimes
  (40.75 to 41.11)" becomes: notes 1, 2 and 5 on their chimes (40.75, 40.84, 41.11); notes 3 and 4 hop once the
  sphere has cleared them, 41.00 to 41.30 and 41.09 to 41.39, on a lower arc (23 px over their places, not 36) so
  that note 3's stem clears "Find Your Pitch" (in from 40.96). Their ripples stay on their chimes (40.93, 41.02),
  under the sphere (see S2's notes). This withdraws call 117's first bullet, as 118 says.
- **HANDOFFS § The promise**: the second start's arrow "from (420, 586) to (420, 544)" becomes "from (420, 581.25)
  to (420, 548.75) at rest: its ink stops 8 px short of each bead's edge on every frame, its ends following both
  beads' pulse on "two" (at the pulse's peak (420, 577.25) to (420, 552.75)), and it grows from its head's length".
- **BUILD-GUIDE's kit table** and the kit labs `lab/kit-src/open` and `coldopen`: still the dimmed bead of round 01
  (call 117), and now also without the specular's layer and the falloff's e. Take `L.approach.sphere`'s header in
  `frames.js` as it stands.
- **The kit's `L.TUNE` ghost line** (call 110): S1's mask could become the kit's default for every ghost.

Lead, LEAD-ANSWERS 119 (27 November): the item above for HANDOFFS § Carried (Title) and STORYBOARD
row 2 (notes 3 and 4 on later hops) is withdrawn. S2 is back on its chimes; see
`lab/s02-title/BUILD-NOTES.md`.

## Film fix round F-01, side A (LEAD-ANSWERS 141; brief `$S/briefs/l6-fix-F-01-A.md`), 27 November: DONE

The round's status for all of side A (S1 to S7) is kept here; each scene's own section says what changed in it.
Backups: `$S/l6-pre-F-fix-A/` (S1 to S7, HANDOFFS, STORYBOARD, board-geom, board-sweep, CHANGES.md, the lab scripts).
Scratch: `$S/a-f01fix/` (`bin/`, `f0/` frame 0's measures, stills, logs).

### Plan and state (resume from here)
- [x] Frame 0 (S1): F-tease { 0.98622, 25.56, 1.14 } (fit over beads, rings, "?"), settle to F0 0.60 to 3.60 at the
      turn's layer rates; world type re-laid out over the settle (dx). Rendered frame 0 against Lesson 5's: beads 0.27 px,
      rings 0.88, "?" 0.26 (`$S/a-f01fix/f0/compare-clip.txt`).
- [x] Grey field (S1): the pass over 0.55 s (39.90 to 40.45): the sphere covers the corners from 40.450, the field holds
      to the cut (15 frames, 0.25 s); luma `$S/a-f01fix/checks/s01-cold-open/LUMA-PASS.txt`.
- [x] 44.0 (S3): DRAW_AT 0 (the cut). [x] 53.9 (S4): the line fades 54.20 to 54.60 as the stairs rise from 54.20.
- [x] Merc by 53.5 (S3, S4): leap tag + stand-in tags (data-merc-manual), switches frame-matched, fades 0.1 s.
- [x] S5 slow push 83.39 to 98.86 (1.03 about (960, 460)) and return 99.18 to 103.45, the turn's rates.
- [x] S7: pull to 0.94 (182.63 to 183.98), push to 1.06 (198.64 to 200.09), slow return over line-a (201.01 to 205.01).
- [x] Item 6 table: `$S/a-f01fix/hosts-lines.txt` (every line's speaker on screen but b4, the promise, which 141 exempts).
- [x] Docs: HANDOFFS (`$S/a-f01fix/edits/ho1.py`), STORYBOARD (`sb1.py`, `sb2.py`, `sb3.py`), board-geom (`bg1.py`):
      board-geom 0 failures, board-sweep 0 failures.
- [x] Seek order (`$S/a-f01fix/seek/SEEK.md`): S1 2.0, 3.0, 8.0; S5 20, 30, 35; S7 19, 35, 38.5, 45: all 0 px but S1 3.0
      (3 px by 5 levels).
- [x] Proofs, all after the last code change (S1's "≠" in 0.15 s, S4's names after the line and its chunk switch):
      probes S1 82/82, S2 23/23, S3 45/45, S4 40/40, S5 39/39, S6 80/80, S7 95/95; clearance 0 failures on S1, S3,
      S4, S5, S7; contrast `$S/a-f01fix/contrast/CONTRAST.txt` (S1 15/15, S3 10/10, S4 54/54, S5 45/45, S7 83/83);
      root check 0 errors, contrast 93/93 (`$S/a-f01fix/ROOT-CHECK.txt`); clock-lint silent; merc-tags --check 30 tags,
      0 stale; board-geom and board-sweep 0 failures; cuts `$S/a-f01fix/cuts/CUTS.md`; CHANGES.md entry written.

### S1 in this round
- **Frame 0.** Lesson 5's tease at 563.45 (`film-final-60.mp4`) is this film's F0 figure at 0.98622 with offset
  (25.56, 1.14) (`$S/a-f01fix/bin/f0measure.py`, a fit over seven beads, seven rings and the "?" on both films'
  renders). S1's camera starts at that framing (F-tease) and settles to F0 over the tune, from `line-c` to its seventh
  onset (0.60 to 3.60, sine.inOut; the worst corner 28.9 px, 9.6 px/s on average), the room at the turn's layer rates;
  the world's type is laid out again through it (128). From 3.60 every place is as before. Measured on this round's
  rendered frame 0 against Lesson 5's frame: beads within 0.30 px, rings within 0.88 px (their dashes' phase), the "?"
  within 0.26 px (`$S/a-f01fix/f0/compare-clip.txt`). The beads stay chrome (141).
- **The title's grey field.** `L.approach`'s pass over 0.55 s (`PASS_D`; the kit's default 0.7): the sphere covers the
  frame's four corners from 40.450 (it did from about 40.583), so the field holds 15 frames, 0.25 s, to the cut, and
  S2 is untouched (its notes on their chimes). Luma (`$S/a-f01fix/checks/s01-cold-open/LUMA-PASS.txt`): +0.14 to +0.90
  a frame from 39.967 to 40.450 (25.35 to 41.03), then the field 40.85 to 41.21 with its breathing (no fall over 0.11).
  The specular is whole to r 900 (40.40) and gone by r 1200 (40.45). The drawing's alpha under the light: 91 % at
  40.10, 69 % at 40.20, 43 % at 40.30, 29 % at 40.35, 0 at 40.45. The seven "≠" leave in 0.15 s (`NEQ_OUT_D`), gone
  before the sphere is r 115 (40.097).
- **Proof.** Probe 82/82 (the kit pass's two fixes taken in: the sphere check reads the specular's own layer, the ring
  at (1026, 646); new rows: frame 0 at F-tease, the settle's landing, the 0.55 s pass). Clearance 0 failures. Contrast
  15/15 at 0, 1.8, 3.6, 11.7, 20.0. Seek order 2.0, 3.0, 8.0: 0, 3 px by 5 levels, 0. measure.py, fresh whole-scene
  clips: 60 fps 2.1 s of holds (1.5 per 30 s), longest 0.4; 30 fps 2.1 s (1.5), longest 0.4 (before 2.1 and 0.4 at both).
  Cuts: S1 to S2 0.30 mean, 6 largest (before 0.23, 4). Stills `$S/a-f01fix/labs/s01-cold-open/clip-still-<t>.png`.
