# s09-names: build notes (group C)

State, 27 November: the fix round of call 124 (critic C-01) is under "Fix round" at the end; the finish round before it
is kept as it was.

As found at 01:40 (the finishing builder): the notes below are brought up to what was on disk then, before any
change. Found:
- `compositions/s09-names.html` last edited 26 November 19:51. It already carries call 114 (under the card the
  miniatures' lines and the keys at 10 %, their rows at 25 %) and call 113's motions inside speech (the anchors table's
  rows marked 113). No camera move, so call 115 has nothing to move. It did not yet carry call 120: the line on C, the
  moved line, the second tune, the fifth's pair, the octave, the measures and miniature 2 kept stale paths at alpha 0.
- `PROBE.md` 65 of 65 (19:51), the closest landings 0.50 s apart; `CLEARANCE.md` 0 failures over 3650 frames, nothing
  listed (19:52); `clip-60.mp4`, `clip-30.mp4` (20:13); measure.py (20:15: 2.3 s of holds per 30 s, the longest 0.3 s,
  no final hold).
- Not on disk: a seek-order record, a cuts record, a contrast record, the root check's.
What this round did is under "Finish round, 27 November" at the end.

## The file
`compositions/s09-names.html`, 60.810 s, rows 9a to 9n. Tags by `python3 tools/merc-tags.py s09-names` (Small, then
Corners from the octave's draw, `L.HOSTS.toPlace`). F0 throughout, no camera move.

First frame: the mix-up card complete, built by the same code as s08-swap's last frame. One chart object (`ch`, in the
world): miniature 1, P5a, P5b, P5c, with five lines built once (the line on C, the moved line on F sharp, the second
tune's eight notes, the fifth's pair of 9m, the octave's two As). The four measures are `L.gapMeasure` in the chart's
units, so they ride its moves. The board is `L.board`.

## Anchors (every time a cue, a word or a duration)
| Row | What | Anchor | Why |
| - | - | - | - |
| 9a | the card's words hide, its miniatures and keys to 25 % (0.2 s) | `at('act5')` | the mark the scene cuts on |
| 9a | the card in, out | `at('act5') + 0.22`; `at('o11') - 0.48` | § Type |
| 9b | the kicker in, out | `at('o11')`; `at('b27', 'end')` | |
| 9b | miniature 1 grows into P5a, 1.2 s; the rest leaves over 0.3 s | `at('o11', 'start', 0.02)` | the line it serves |
| 9c | the leap's stretch lights once (113) | `word('b27', 'interval')` | the interval to be named |
| 9c | the ruler (0.6 s); its ends brighten, the foot then the top | `word('b27', 'counting')`; `'both'`, `'ends'` | |
| 9c | the leap's two notes pulse, one after the other (113) | `word('b27', 'included')`, + 0.25 | "both ends included" |
| 9c | a light runs up the ruler, the C row to the G row (113) | `word('b27', 'up')` | "up to G" |
| 9c | the ladder, dim; each letter and count lit | `word('b27', 'C')`; `'C#2'`, `'D'`, `'E'`, `'F'`, `'G#2'` | the words that say them |
| 9c | "5 letters: a fifth" | `word('b27', 'Five')` | |
| 9d | "7 semitones: perfect" and the seven rows; "P5 · 7" | `word('b28', 'Seven')`; `'perfect'` | |
| 9e | the leap's two beads pulse, 0.25 s apart | `word('o12', 'sounds')` | |
| 9f | the rise, 0.8 s; the board opens, 0.35 s | `word('b29', 'By')`; + 0.49 | by then the C row is over y 535 |
| 9f | row 1; the heading | `word('b29', 'know')`, never before the board is open; + 0.5 | |
| 9f | row 1's name lit; its tune lit | `word('b29', 'perfect')`; `'Twinkle'` | |
| 9g | the two beads, the figure's two beads, the row's label | `at('fifth-2')`, a pair: 0.6, 0.15 of quiet, 0.8 | the sound |
| 9h | the two labels leave (0.3 s); row 2 waits | `at('b30', 'start', -0.21)`; `word('b30', 'tune')` | |
| 9h | the waiting "?" pulses (113) | `word('b30', 'different')` | |
| 9h | the first tune, its ruler, ladder, label and stem fade (0.6 s); the question | `word('b30', 'leap', 'start', 0.25)`; `'wider'` | |
| 9i | the second tune's beads, lights and stretches | `at('auld')`, 0.5 s a column | the sound |
| 9j | the ring | `at('q-auld')` to its end | the pause |
| 9k | "narrower?" in the "?"'s place (0.12 s out, 0.13 s in) | `word('o12a', 'Narrower')` | |
| 9l | her check; the question leaves (0.3 s); the tune's name | `word('b31', 'Yes')`; + 0.09; `'Auld'`, never while the question is leaving | |
| 9l | the second tune's opening stretch lights once (113) | `word('b31', 'opens')` | |
| 9l | the fourth's ruler and stem; its ladder; the counts lit; "4 letters · 5 semitones" and five rows | `word('b31', 'C')`; `'F'`; `'four'`; `'five'` | |
| 9l | row 2 filled; "P4 · 5" | `word('b31', 'perfect')`; `'fourth'` | |
| 9m | the second tune's other six notes, name, ladder and label fade (0.4 s); the fourth's lights | `at('fourth-fifth')` | the sound's first C |
| 9m | the fifth's pair, its measure, "P5 · 7", the level line and bracket | `at('fourth-fifth')` + 1.55 | the sound's own quiet |
| 9m | the two rows lit, "the fifth: a tone wider" | the fifth's G, + 2.15 + 0.75 | |
| 9n | the rows to P5c (0.5 s); the comparison leaves (0.2 s) | `word('b32', 'octave', 'start', -0.38)` | lands as the octave draws |
| 9n | the octave's beads, measure and twelve rows; the hosts grow | `word('b32', 'octave', 'start', 0.12)` | PASSES.md |
| 9n | row 3; the two As' labels; the two lights | `word('b32', 'Lesson')`; `'two'`; `at('octave')`: 0.8, 0.15, 0.8 | |

## Choices the board leaves open
- **How a row of the board lights** (the board says a row lands at ink-2, that row 1's name and tune light as said,
  and that a row "brightens while it sounds"). Built as one rule: a row lands at ink-2; a part lights (0.3 s, linear)
  on the word that says it; the part being said as the row lands, lands lit (row 2's name, row 3's tune); what is left
  lights when the row's interval sounds, and stays. Its figure's two beads light with the two notes, one each. So at
  the cut on `sing` all three rows are ink and no bead is lit.
- **The waiting row's figure** stays under the filled row's until that is in, so the bead does not blink.
- **"Its two ends brighten"** (9c): the ruler's two hairlines go to ink and 3 px for 0.6 s.
- **The bracket's two rows** light from the bracket (x 690) across to the G bead.

## Built locally (the kit might offer)
1. **A measure under the chart's lines**: `L.gapMeasure` appends to the chart's units, over the beads; the scene moves
   each measure under the `.lines` group, so the ruler's hairline passes behind bead 1 as 9c has it.
2. **The board's figure lights bead by bead** (`figLit`): the kit's `figLit` lights both beads at once; the board has
   the row's two beads light with the chart's two.
3. **What rides the rise sits in one `L.floatStage`** (the ladder's letters and counts, "P5 · 7", the two labels),
   moved by its transform: 80 px on power2.inOut starts and ends slowly.
4. **What stands at P5b rides the move to P5c as it leaves** (`atB`: "P4 · 5", "P5 · 7" by the G, the label, the
   level line and bracket), under the transform that carries P5b onto the chart's place; and the board's stem keeps
   under its ruler's foot. Without it the fading "P5 · 7" stood still while the fifth's G bead moved 11.6 px from it.
5. **The tune chart's lit halo is still marked `data-clear-skip` here** (see s08-swap's note 7): without the scene's
   mark the probe reads the halo 5.0 px from "P5 · 7" by the G and 11.7 px from "A3 · Merc".

## Label landings by alpha alone (LEAD-ANSWERS 100)
Every label lands by a 0.2 s linear fade at its place. The two switches on the board (the "?" to "narrower?", her
guess to the filled row) take `L.swap`'s alphas (0.12 s out, then 0.13 s in) and not its 12 px slides: the rows stand
21 px apart, so a slide would pass within 12 px of the row over or under.

## Proof (all in `lab/s09-names/`)
- `PROBE.md`: 58 of 58. `node lab/s08-swap/probe.mjs s09-names`. P5a, the ruler and ladder, the rise and the board
  (panel, heading, rows, figure, stem), the second tune's eight places, the fourth, the side by side, P5c and the
  octave, the hosts at Corners, the last frame's state, and the landings (closest 0.50 s).
- `CLEARANCE.md`: 0 failures over 3650 frames; nothing listed.
- Stills by snapshot: `still-<t>.png`; sheets `sheet-a.png` to `sheet-l.png`.

## Re-running after a change
`bash lab/s08-swap/prove.sh s09-names <stills>`, then the probe, `tools/clearance.mjs s09-names`,
`python3 -I lab/s08-swap/cuts.py`, `bash lab/s08-swap/contrast.sh s09-names`.

## Finish round, 27 November (the finishing builder)
Backups: `$S/l6-pre-C-finish/`. Proof chain: `bash $S/l6-pre-C-finish/run-prove.sh`.

Changed in `compositions/s09-names.html`:
- **Call 120.** `paint`/`unpaint` as in S8, and the four measures, the ruler's light, the level line and the bracket
  (`L.arrow` returns early at alpha 0, keeping its last path) out of the paint while out. Seek order
  (`SEEK-ORDER.md`): the late frame 60.50 seeked to directly against after 20.00 and 40.00: 520 px, by 1 level; 30.00
  after 50.00 and 58.00: 1 px by 1. The visible DOM is the same (`seekdom.mjs`).
- **Call 113.** No hold of 0.4 s (the longest 0.3 s): nothing added.
- **Call 121** (the lead's note during this round): under the card what the title's ink passes over stands at 0
  (all of miniature 2; the ghost's first notes in miniature 1), the rest at 10 % (the moved line, the keys), the rows
  at 25 %. The same swept box as S8's.
- `probe-checks.js`: call 121's rows at 0.4, 1.2 and 2.0.

### Proof, this round (as each step lands)
- Clips (02:14): `clip-60.mp4`, `clip-30.mp4`; stills `clip-still-<t>.png`; snapshots `still-0.40.png`,
  `still-1.20.png`, `still-2.00.png` (the card, call 121).
- measure.py on the 60 fps clip: 4.7 s of holds, 2.3 s per 30 s, the longest 0.3 s (9.10, after "included.";
  11.10, in "C,"), none of 0.4 s or more; no final hold.
- The cut S8 to S9: `lab/s08-swap/CUTS.md`, best matched at (0, 0).
- Probe (`PROBE.md`): 70 of 70; the landings never under 0.50 s apart. Call 121's rows: under the card's ink at 0.4,
  1.2 and 2.0 s, 102, 178 and 190 strokes, all at level 0.0; the 37 elsewhere at 18.6 levels (10 %). The cut on
  `sing` against the board's 9n still (`board-geom.py --dump 9n`, HANDOFFS § The cuts S9 to S10): worst error 0.00 px.
- Clearance (`CLEARANCE.md`): 0 failures over 3650 frames; nothing listed.
- Seek order (`SEEK-ORDER.md`): 1.20 after 40.00 and 58.00, 0 px; 30.00, 0 px; 60.50 after 20.00 and 40.00, 520 px
  by 1 level, the DOM the same.
- Contrast (`CONTRAST.txt`): 52, 15 and 28 of 52, 15 and 28 pass at 15 times; layout 0 issues.
- Root check: 0 errors (`lab/s08-swap/ROOT-CHECK.log`). clock-lint silent; merc-tags `--check` 0 stale.

## Fix round, 27 November (LEAD-ANSWERS 124; critic C-01)
Backups of everything this round touches: `$S/l6-pre-C-fix/` (both scenes, HANDOFFS, STORYBOARD,
board-geom.py, board-sweep.py, CHANGES.md, the two labs' notes, probe checks and measure output). Working tools:
`$S/l6-C-fix-work/` (`s08patch.py`, `s09patch.py` and `shared.js`, the code changes as exact replacements; `shots.mjs`,
a scene seeked in Chromium for layout stills and DOM measures). Layout stills: `lab/<scene>/fix/`.

Changed in `compositions/s09-names.html` (call 124):
- **The counting (item 1)**: each counted semitone is a cell of its own (the kit's row rects, re-placed every frame
  for the place's scale): the row less 2 px at each edge on screen (4.00 px between cells by the DOM, 3 to 5 px of dark
  rows in the renders), from 12 px left of its measure to the far note's edge, chrome 18 % as S7's counted rows. They
  light in turn, 0.12 s apart from their word, each over 0.2 s (linear), and 1.0 s after the last is up they settle
  back to the ticks over 0.3 s (`counted`, `cells`). 9d: 7 on "Seven" (308.70; was 0.08 s apart, held). 9l: 5 on
  "five" (339.76). 9m: the fourth's 5 on its F (343.35); on the G (345.50) both pairs count in step, cell for cell, the
  fourth's 5 and the fifth's 7, so the fifth's count runs on two cells past the fourth's, and all twelve settle
  together (347.42 to 347.72); no filled box. 9n: the octave's 12 from 348.45 (was 0.05 s apart, held), settled by
  351.27, so at the cut the measure stands with its ticks (HANDOFFS' S9-to-S10 text unchanged).
- **9c (item 3)**: P5a 120 px lower (`{ 1.15, -133, -179 }`, rows y 350 to 695; the labels' baselines 530 and 590). The
  rise at "By" is now 200 px over 0.65 s (was 80 px over 0.8 s), so the C row's beads' feet are at y 525 when the board
  starts to open, 0.49 s after "By" as before (316.05); P5b unchanged.
- **9m (items 3, 6)**: an object move to P5m, 1.5 times P5b about the two pairs (`{ 1.725, -353.49, -820.125 }`, the
  ruler held at x 308, the C row at y 465), over 342.60 to 343.30 (power2.inOut), as the second tune's other notes, its
  name, ladder and label leave riding it. The labels keep their size and are pinned to their points: "P4 · 5" 26 px
  left of the ruler's top (right-aligned x 282, baseline 173.25); "P5 · 7" 17 px past the G's edge (x 1250.5, baseline
  119.75) and "the fifth: a tone wider" right of it on the same baseline (x 1391.3 to 1741). The bracket is gone (the
  level line runs from the F to the fifth's measure, in chart units). The payoff spans x 169 to 1741, y 68 to 500:
  82 % of the frame's width, 40 % of its height, 33 % of its area (critic: about 8 %). From P5m the rows shrink to P5c
  as before (347.90 to 348.40).
- **Small ones**: the ladders' counts stay ink-2 (each flashes with its letter); the board's figures drawn 1.1 times
  about their top edge, their two beads joined by their line (1.2 about the middle stood 9.2 px under the heading in
  `board-geom.py`); the card as S8's (above in `lab/s08-swap/BUILD-NOTES.md`).

### Proof, this round (as each step lands)
- Layout stills and DOM measures: `fix/COUNTING.md` (every count, frame-exact, with its cells' gaps and times) and
  sheets `fix/count-*.png`; the measures behind them in `fix/m/shots.json`; of the stills only `fix/m/s-16.850.png`, `s-47.667.png`, `s-51.250.png`, `s-53.633.png`, `s-57.200.png` (each count all lit), `s-23.233.png` (the board opening), `s-50.467.png` (P5m landed) are kept (the rest removed for disk, the coordinator's note).
- Probe (`PROBE.md`): 70 of 70 (its P5a, rise, 9m, ladder-count and figure rows moved to call 124's numbers); the cut on
  `sing` against the board's 9n still, worst error 0.00 px.
- Two changes after the first clearance run: the fourth's ladder leaves in 0.25 s (linear) on the sound's first C, not
  with the rest's 0.4 s (riding the zoom, its "F" came 11.5 px from the pinned "P4 · 5" at 50.10, at 8 % alpha); and
  the 9c ladder's letters and counts carry `data-layout-allow-occlusion` (at P5a, 120 px lower, the count "1" stands
  inside the box of Merc's pass video, which runs to x 220, though not under his pixels: his body ends at x 164, his
  keep-out at 184, the count's ink starts at 212; the layout check read the box as opaque).
- Clips (04:12, after both): `clip-60.mp4`, `clip-30.mp4` (the whole scene, once more); this round's stills from the
  clip are `clip-still-<t>.png` at 0.02, 12.17, 16.85, 23.30, 47.67, 49.97, 50.47, 53.62, 54.90, 57.15, 58.50, 60.79,
  first and last (the others are the finish round's); a sheet `fix/clip-sheet-9.png`.
- measure.py on the 60 fps clip (`measure-clip-60/`): 4.0 s of holds, 2.0 s per 30 s (was 4.7 s, 2.3), the longest
  0.3 s at 9.10 (301.93, the pause after "included." inside b27; as before), none of 0.4 s or more; no final hold; no
  pop, the largest jump 0.27 % of the pixels (0.33 s).
- Clearance (`CLEARANCE.md`): 0 failures over 3650 frames; nothing under 12 px through a window; nothing 12 to 13 px.
- Probe (`PROBE.md`, 04:13): 70 of 70.
- Cuts: S8 to S9 best matched at (0, 0), the box's mean change 0.96 (`lab/s08-swap/CUTS.md`); S9 to S10 against the
  board's 9n still (HANDOFFS § The cuts), worst error 0.00 px (the probe).
- Root check: 0 errors (`lab/s08-swap/ROOT-CHECK.log`, 04:21). clock-lint silent; merc-tags `--check` 0 stale;
  `board-geom.py` and `board-sweep.py` 0 failures.
- Contrast (`CONTRAST.txt`, `contrast.log`, 04:13 to 04:20): 22, 5, 29 and 2 of 22, 5, 29 and 2 pass at 0.05 to 60.7
  (with 53.6, 9m); layout 0 issues but one at 13.2: the count "1" in the box of Merc's video, before the ladder carried
  its occlusion mark. The first group again after the mark (`$S/l6-C-fix-work/recheck-9-1.sh`, through heavy) is
  queued behind Lesson 5's final render (about 06:20 UTC by the lead's note); it appends its line to `CONTRAST.txt`
  and writes `contrast-1.json` when it runs. The mark changes no pixel: the clips, clearance and probe stand.
- Not run again this round: the seek-order pair (`SEEK-ORDER.md` is the finish round's). The one new line in the
  chart's units, 9m's level line, is out of the paint while out, as call 120 asks.

## Polish round, 27 November (LEAD-ANSWERS 126; critic C-02)
State: in progress (06:30 UTC). Backups of every file this round touches: `$S/l6-pre-C-polish/` (both scenes,
HANDOFFS, STORYBOARD, board-geom.py, board-sweep.py, CHANGES.md, both labs' notes, records, clips and measure output).
Working tools: `$S/l6-C-polish-work/` (`patch.py`, the code changes as exact replacements; measures and sheets).
Layout stills and measures: `lab/<scene>/fix/polish/`. The plan, in order: patch both scenes; DOM stills and measures
(shots.mjs, through heavy); probe; clearance; contrast; clips and measure.py; cuts; root check; clock-lint; merc-tags;
board tools; the board's text.
- 06:50: both scenes patched (`patch.py`; the list is in `tools/CHANGES.md`, 27 November, polish pass), board-geom
  (`gpatch.py`, 0 failures), HANDOFFS and STORYBOARD (`bpatch.py`), both probes' checks (`ppatch8.py`, `ppatch9.py`).
  clock-lint silent, merc-tags `--check` 0 stale, board-sweep 0 failures. The proof chain runs detached,
  `$S/l6-C-polish-work/run-all.sh` (log `run-all.log`): DOM shots, their analysis (`an8p.py`, `an9p.py`), probes,
  clearance, clips (prove.sh), the clips' frames (`anclip.py`), cuts, contrast, root check, each through heavy. If it is
  stopped, run what its log has not reached, from the same script's lines.

## Film fix round F-01, side B (27 November)
The status of this round, for every side-B scene, is in `lab/s08-swap/BUILD-NOTES.md` § Film fix round F-01, side B.

## Film polish after F-02 (LEAD-ANSWERS 145), 27 November
The status of this round is in `lab/s08-swap/BUILD-NOTES.md` § Film polish after F-02.
