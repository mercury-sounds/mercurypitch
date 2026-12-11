# s08-swap: build notes (group C)

State, 27 November: the fix round of call 124 (critic C-01) is under "Fix round" at the end; the finish round before it
is kept as it was.

As found at 01:40 (the finishing builder, taking over from the one stopped on a usage limit): the notes below
are brought up to what was on disk then, before any change. Found:
- `compositions/s08-swap.html` last edited 26 November 19:48. It already carries call 114 (under the card the line and
  beads at 10 %, the rows at 25 %), call 115 (push-and-return 2 to 1.09, local: see "Built locally" 8) and call 113's
  motions inside speech (the anchors table's rows marked 113). It did not yet carry call 120 (a faded line out of the
  paint): the ghost, the copy and miniature 2 kept their stale paths at alpha 0.
- `PROBE.md` 91 of 91 (19:51); `CLEARANCE.md` 0 failures over 4118 frames, six pairs 12.0 to 12.5 px listed (19:52);
  `clip-60.mp4` and `clip-30.mp4` (20:03); measure.py on the 60 fps clip (20:04: 2.2 s of holds per 30 s, the longest
  0.4 s at 50.10 and 63.50, a final hold of 0.2 s); `SEEK-ORDER.md` (20:14): 0.00 and 15.29 differed after other times
  (3867 and 4268 px, the largest by 51), 46.30 and 67.79 the same, a straight render in order the same twice.
- Not on disk: a cuts record, a contrast record, the root check's.
What this round did is under "Finish round, 27 November" at the end.

## The file
`compositions/s08-swap.html`, 68.615 s, rows 8a to 8k. Tags by `python3 tools/merc-tags.py s08-swap` (m-blue, m-orange
and their reflections; Small throughout). F0, but for push-and-return 2 (`cam.to` twice, as `L.MOVES` anchors them).

One chart object the whole way (`ch`, in the world): P7 as S7 leaves it, the settle to P8, the swapped copy (`sw`,
style `swap`), the replay to F sharp (`L.TUNE.lift`, quick), the shrink into miniature 1. It stays in the world after
the shrink (F0, so world px are screen px), and S9 grows the same drawing back out. Miniature 2 is a second chart
(`m2`), built where it stands. The predict's block and the mix-up card are frame-fixed.

## Anchors (every time a cue, a word or a duration)
| Row | What | Anchor | Why |
| - | - | - | - |
| 8a | chapter 3's strips and labels hide, the line to 25 % (0.2 s) | `at('act4')` | the mark the scene cuts on |
| 8a | the card in, out | `at('act4') + 0.22`; `at('o9') - 0.48` | § Type: out 0.1 s before the act's first line |
| 8b | the kicker in, out | `at('o9')`; `at('b20', 'end')` | lands with the act's first line, leaves at the end of its second |
| 8b | the settle to P8, 1.0 s; the six numbers back over its last 0.4 s | `at('o9', 'start', 0.04)` | the line it serves |
| 8b | the six marks; the trace (0.7 s) | `word('o9', 'downs')`; `word('o9', 'contour')` | |
| 8b | a light along the line (113) | `word('o9', 'remember')` | the line she remembers |
| 8c | the marks' strip brightens once, a 12 % chrome band (113) | `word('b20', 'that')` | "Let's test that." |
| 8c | a light along the copy's seven notes, 0.8 s (113) | `word('b20', 'seven')` | |
| 8c | the dashed copy (0.8 s), its "?" over the last 0.2 s | `word('b20', 'This')` | |
| 8c | label 1 and the marks' pulse; label 2 and the five rings; the two rises; the two traded numbers | `word('b20', 'every')`; `'five'`; `'two'`; `'swap'` | |
| 8d | the tune's line glows; the copy glows | `word('b21', 'tune')`; `'swap'` | |
| 8d | the question; pill 1; pill 2 | `word('b21', 'Is')`; + 0.46; + 0.91 | the pills follow the question by lengths, so the three landings stay 0.46 and 0.45 s apart whatever the voice does |
| 8e | the ring | `at('predict2')` to its end | the pause |
| 8f | the push, on `L.steady` | `at('compare')` to `at('compare', 'end')` | `L.MOVES` |
| 8f | the beads' lights | `L.TUNE.onsets(at('compare'))`, then `+ 4.0 + 0.6` | the sound (FACTS 82) |
| 8f | the copy to 40 %; the two lines trade; both back | `at('compare')`; 0.15 s into the quiet; the pull's start | |
| 8g | the pull, 0.8 s | `at('compare', 'end', 0.05)` | `L.MOVES` |
| 8g | the check and pill 1's dim; the kind line | `word('b22', 'changes')`; + 0.49 | |
| 8g | rise 1, "+2" to ink; rise 2, "+7" to ink; "2 intervals changed" | `word('b22', 'first')`, `'two'`; `'second'`, `'seven'`; `word('b23', 'Two')` | |
| 8g | a light along the copy (113) | `word('b23', 'so')` | "and so did the tune" |
| 8g | the predict leaves up fast in turn (0.033 s apart) | `at('b23', 'end', -0.27)` | an exit, off the end of the line it closes |
| 8h | the tune's line to its ghost, its numbers to ink-2 (0.3 s) | `at('swapped', 'start', -0.32)` | ready for the sound it serves |
| 8h | the lights; each rise and its number's pulse | `L.TUNE.onsets(at('swapped'))`; notes 3 and 5 | |
| 8i | the swap's marks leave (0.3 s), the line back | `at('o10')` | |
| 8i | the replay: off 0.15, travel 0.5, settle 0.15 | `word('o10', 'changing')` | |
| 8i | the shrink (0.6 s); row 1 as it lands | `word('o10', 'kept')`; + 0.6 | |
| 8i | the drop (0.5 s), the copy drawn (+ 0.58, 0.6 s); row 2; row 3 | `word('o10', 'and')` (never under 0.25 s after row 1); `'lost'`; `"isn't"` | |
| 8j | her check; row 4's name; "on a piano" and the keys (0.8 s); the presses | `word('b25', 'Right')`; `'common'`; `'piano'`; `'keys'` | |
| 8j | row 4's belief at ink-2, its dashed underline (1.0 s) (113) | `word('b25', 'list')`; `'mix-up'` | his words, in turn |
| 8j | "a row of keys to press" to ink; a light along the keys (0.06 s a key) (113) | `word('b25', 'row')` | |
| 8k | "THE BETTER IDEA"; the sentence; the two lines' lights | `word('b26', 'idea')`; `'a tune'`; `'start'`, + 0.3 | |
| 8k | the sentence lights as said: "is a pattern", "of intervals" (113) | `word('b26', 'pattern')`; `'intervals'` | the series' rule |

## Choices the board leaves open
- **Which strokes dim.** In `compare` and in `swapped` the five notes the swap shares with the tune stay chrome and at
  full: they are its notes too, and they must light. "The tune's line at 40 %" (8f) and "dims to its ghost" (8h) take
  the tune's own strokes: its six stretches and its two unshared beads. The copy's "?" and the numbers are labels and
  never dim.
- **The swap's two numbers** are `L.beliefRow` (ink-2 over an `L.GUESS` underline), as the recap's lab sets them; they
  stay ink from 8g, when each is said, so in 8h they stand over the tune's numbers at ink-2.
- **Miniature 2's copy** is the chart's `dashed` style, as the kit's mix-up lab draws it (rings r 12 round 8 px beads
  would crowd).
- **The drop** (8i): the copy of the line on C comes up over miniature 1's ghost in the 0.2 s before "and", then drops;
  its ten rows fade in as they clear miniature 1.

## Built locally (the kit might offer)
1. **A dashed stroke that brightens and stays dashed.** The chart's `segs.ink` and `glow` draw a solid stroke, which
   would turn Tavi's dashes into a line. The scene sets the copy's dashed strokes to ink (and 3 to 4 px) itself, after
   `ch.draw`: its two rises (8c, 8g, 8h) and all of it on "swap." (8d).
2. **The six marks pulse 1.06**, not 1.08 (`MARK_PULSE`). At 1.08 `tools/clearance.mjs` read the fourth mark's "up"
   11.9 px over the tune's "+2" at the peak (the board: 13.3); at 1.06 it reads 12.2. As S4's chips (LEAD-ANSWERS 99).
3. **World type in two `L.typeLayer`s at 1.06** (the push enlarges it): the marks, the swap's numbers, the three
   labels and the copy's "?" in one; the tune's six numbers in a second, whose transform also carries their 56 px ride
   in 8b (`placeType`). The "?" is a label of the scene's, not the chart's `q`, so that it sits in that layer.
4. **The predict leaves up fast in four composited layers**: the question and the kind line are `float` labels; each
   pill is made inside its own `L.floatStage` (`L.pill` takes its svg), the check with the No pill.
5. **8k's light along a line**: the chart's per-stretch `ink`, staggered 0.05 s (0.6 s a line), its stroke 8 units for
   the two lines of miniature 1 (4 units is 1.6 px there).
6. **The names switch** of S7's last frame: group B's drawing code, copied (the kit has none).
8. **Push-and-return 2 to 1.09, not HANDOFFS' 1.06** (call 115): the same point, world (860, 820), the strips' foot
   held. At 1.06 the frame's lower corners travel 6.3 and 7.6 px a second; at 1.09 the four travel 12.4, 14.0, 9.4 and
   11.4 (the probe, over the push). 9 % is under `L.SLOW_SCALE`'s 10 %, so the kit takes it as a slow push by itself.
7. **The tune chart's lit halo is still marked `data-clear-skip` here.** LEAD-ANSWERS 103 marks `L.bead`'s halo in the
   kit, but the chart's own lit halo (tune.js, the blue circle 12 px past the bead) is a separate circle and is not
   marked. Without the scene's mark S9 fails on it (5.0 px to "P5 · 7"); S8 passes either way.

## Label landings by alpha alone (LEAD-ANSWERS 100)
Every label here lands by a 0.2 s linear fade at its place: none slides in. The only slides are the up-fast exits.

## Proof (all in `lab/s08-swap/`)
- `PROBE.md`: 78 of 78. `node lab/s08-swap/probe.mjs s08-swap` (group A's probe, copied; `probe-checks.js` is this
  scene's). It holds the first frame at HANDOFFS' pixels and against group B's `s07-slide.html` (89 marks, the same on
  both sides), P8, the copy, the predict (pills 55 px apart, the ring at (1605, 255), the check's ink x 1278 to 1305),
  F-swap landed (the strips' foot at 817.88 for 818), the slow push's parallax, the replay rigid over every 1/60 s,
  the miniatures, the card's rows, and the last frame against s09-names (141 marks).
- `CLEARANCE.md`: 0 failures over 4118 frames; six pairs from 12.0 to 12.5 px listed.
- Stills by snapshot: `still-<t>.png`; sheets `sheet-a.png` to `sheet-j.png`.

## Re-running after a change
`bash lab/s08-swap/prove.sh s08-swap <stills>` (the whole scene at 60 fps, its 30 fps draft, stills, measure.py),
then the probe, `tools/clearance.mjs s08-swap`, `python3 -I lab/s08-swap/cuts.py`, `bash lab/s08-swap/contrast.sh`.

## Finish round, 27 November (the finishing builder)
Backups of everything this round touched: `$S/l6-pre-C-finish/` (the scenes as found, the two notes, HANDOFFS,
STORYBOARD, board-geom.py, board-sweep.py, CHANGES.md). The chain that proves both scenes:
`bash $S/l6-pre-C-finish/run-prove.sh` (prove.sh for each scene with its still times, then clearance for each).

Changed in `compositions/s08-swap.html`:
- **Call 120.** `paint`/`unpaint`: after each chart draw, a chart, a line, its run, its trace and its trace dot at
  opacity 0 take `display: none` (the ghost, the copy, miniature 2 and its copy while out). Seek order
  (`SEEK-ORDER.md`): 0.00 after 46.30 and 67.79 went from 3867 px differing (16 or more in 189, the largest 51) to
  414 px differing by 1 level; 15.29 from 4268 px to 0; the late frame 67.79 seeked to directly against after 15.29
  and 46.30: 315 px, by 1 level. The visible DOM is the same in each pair (`seekdom.mjs`): what is left is
  Chromium's raster, a box x 384 to 469, y 660 to 700.
- **Call 113, the two holds of 0.4 s** measure.py found inside speech (50.10, 63.50):
  - on "it." (`word('o10', 'it')`): miniature 2's two rises, the intervals the swap traded, brighten in turn
    (to ink, 3 to 8 units, 0.3 s apart, an envelope with no flat top: 0.25 s up, 0.45 s down);
  - on "idea:" (`word('b26', 'idea')`): miniature 1's six stretches light a pair at a time, the ghost's and the
    moved line's together (0.2 s apart, each 0.2 s up and 0.4 s down): the same six intervals.
- **Call 115.** Push-and-return 2 to 1.08 (was this scene's 1.09; HANDOFFS' v2.1 1.06): corners 11.1, 12.5, 8.4 and
  10.2 px a second; bead 5's lit ring 14.2 px under the pills (9.5 at 1.09). HANDOFFS § Framings now says 1.08.
- **Call 121** (the lead's note during this round): under the card the stretches and beads the title's ink passes
  over stand at 0, the rest of the line at 10 %, the rows at 25 %. The ink is the number's and the title's boxes
  (`L.measure`), breathing 1.03, swept from 17.3 px under to 45 px over its place (the card's motion while its alpha
  is 0.5 or more), 2 px more all round; a stretch is sampled every 2 px, half its stroke wide; a bead by its radius.
  At P7 that cuts stretches 2, 3, 4 and 6 and beads 2, 3, 4 and 7.
- `probe-checks.js`: the push's checks for 1.08 (the least travel in 0.5 s now against the kit's 3.4 px, BUILD-GUIDE
  § Motion: 4.01 at 1.08); call 121's rows at 0.4, 1.2 and 2.0.

### Proof, this round (as each step lands)
- Clips (02:04): `clip-60.mp4`, `clip-30.mp4`, `clip-30-8c-8h.mp4` (signature 3, scene 6.5 to 44.6, for the
  director); stills `clip-still-<t>.png` (the times in `run-prove.sh`, with 49.95, 50.25, 63.20 and 63.60 for the
  two new motions); snapshots `still-0.40.png`, `still-1.20.png`, `still-2.00.png` (the card, call 121).
- measure.py on the 60 fps clip (`measure-clip-60/`): 4.3 s of holds, 1.9 s per 30 s (was 2.2), the longest 0.3 s
  (was 0.4); none of 0.4 s or more. Those of 0.3 s: 12.60 (after "notes.", b20), 32.20 (after "changes:", b22),
  56.80 (after "mix-up:", b25), 65.80 (in "intervals,", b26). Final hold 0.2 s.
- Cuts (`CUTS.md`, `cut-s7-s8.png`, `cut-s8-s9.png`): S7 to S8 against group B's fixed S7 (its `clip-60fps.mp4`,
  01:11) best matched at (0, 0), the box's mean change 0.73; S8 to S9 at (0, 0), 0.99. What differs is the encoder
  on type edges and the dust's one frame.
- Probe (`PROBE.md`): 95 of 95. The cut on `act4` against group B's `s07-slide.html` as it stood at 02:47 (edited
  01:56): 89 marks of 89 the same on both sides; the cut on `act5` against s09-names: 141 of 141. Call 121's rows:
  under the card's ink at 0.4, 1.2 and 2.0 s, 16, 10 and 16 strokes, all at level 0.0; the 8 strokes elsewhere at
  18.6 levels (10 %). The push: corners 11.1, 12.5, 8.4, 10.2 px a second; the ring 14.2 px under the pills.
- Clearance (`CLEARANCE.md`): 0 failures over 4118 frames; nothing under 12 px through a window; six pairs 12.0 to
  12.5 px listed (the kind line by the No pill 12.0 and by rings 5 and 6 12.5; the fourth mark's "up" by "+2" 12.2
  at the marks' 1.06 pulse, where the board's 1.08 reads 13.3; "+2" by "+7" 12.2; "Do-re-mi" by the switch's edge
  12.2 at frame 0, S7's own).
- Seek order (`SEEK-ORDER.md`, `seekdom.mjs`): as above under call 120; 46.30 after 15.29 and 67.79: 0 px.
- Contrast (`CONTRAST.txt`): 98, 57 and 35 settled labels of 98, 57 and 35 pass at 13 times; layout 0 issues.
- Root check (`ROOT-CHECK.log`, the film, 02:46): 0 errors (15 warnings, the film's: duplicated media of the
  reflection tags, nested media start basis, file length). clock-lint silent; merc-tags `--check` 0 stale.
- Board: `board-geom.py` 0 failures (62 stills, 22 pulse peaks, 17 echo rings); `board-sweep.py` 0 failures (195
  landings, the closest 0.40 s apart; 222 word-keyed times).

## Fix round, 27 November (LEAD-ANSWERS 124; critic C-01)
Backups of everything this round touches: `$S/l6-pre-C-fix/` (both scenes, HANDOFFS, STORYBOARD,
board-geom.py, board-sweep.py, CHANGES.md, the two labs' notes, probe checks and measure output). Working tools:
`$S/l6-C-fix-work/` (`s08patch.py`, `s09patch.py` and `shared.js`, the code changes as exact replacements; `shots.mjs`,
a scene seeked in Chromium for layout stills and DOM measures). Layout stills: `lab/<scene>/fix/`.

Changed in `compositions/s08-swap.html` (call 124):
- **The card (items 7, 8), shared with S9** (`CARD` and `piano`, the same block in both scenes, so the cut on `act5`
  holds): the rows at equal gaps, 44 px ink to ink (43.6 to 44.3), baselines 226, 285, 356, 415, 489, 569, 612, 665,
  737, 804 (steps 59, 71, 59, 74, 80, 43, 53, 72, 67; v2.1's 121, 70, 48, 43, 53, 54, 67 between rows 1b to 5b); the
  miniatures at 0.33 (`{ 0.33, 1067.8, 46.1 }` and `{ 0.33, 1067.8, 171.15 }`, x 1180 to 1562.8, y 138.5 to 296.9
  and 322.95 to 421.95; miniature 2 centred on row 2's ink, miniature 1 26 px over it); the drop 125.05 px; the keys
  as a piano (local: the kit's `L.keys` draws rounded, gapped tiles): eight white keys butted, square corners, chrome
  2 px at 40 %, ink x 1180 to 1500, y 602 to 672; five black keys (after white keys 1, 2, 4, 5, 6), 24 x 43, solid
  chrome 40 % over the ground; no names; the kit's draw and presses. The kit's `L.MIXUP` is not changed.
- **The swap seen (item 5)**: copies of the tune's "+7" (x 600) and "+2" (x 920) leave their places at 237.85 (0.6 s
  before "swap"), drop 50 px to baseline 808 and cross along it, each to the other's gap (L.route, corners 30 px;
  power2.inOut along the length, as `L.SPECIMEN.travel` moves chapter 2's numbers: its routes are the specimen's, so
  the route is local), from ink to ink-2, and hand over to the ink-2 pair on "swap" (238.45), which no longer fades
  in. Peak 29.2 px a frame at 60 fps, so 0.6 s (the call's 0.8 s is for over about 60). The copies are marked
  `data-clear-skip`: each leaves from on top of its own number and the two cross by design.
- **8f (item 2)**: "every up and down the same", "5 of 7 notes the same" and the traded pair dim to 40 % with the
  copy at `compare` (0.3 s, linear) and stay there until the pull (255.15), when both lines come back. The call says
  "with the copy"; the copy comes back at the turn (250.81), but the labels stay dim to the pull, since they meet the
  question and the pill at F-swap, the end of the push. My call, not 124's.
- **8h's push (item 3)**: F-gap, 1.3 about world (800, 790), on `L.steady(4.0)` over `swapped` (264.63 to 268.63), back
  to F0 over 268.63 to 269.23 (power2.inOut), before the lift (269.27). The two type layers are rastered at 1.3 now
  (were 1.08), so F0 shows them at 1 / 1.3. S8's last frame is not changed by the push (the probe's cut check: 141
  marks of 141 the same on both sides of `act5`).
- **The return under the card's exit (small)**: the chart's line and rows come back from dim from 226.08 (the card's
  exit) to the settle's end (227.60), linear; what crosses the title comes back from 226.38, when the card stands under
  half its alpha (its exit is 0.38 s on power3.in), so call 121 still holds while the card reads.
- **The dashed underlines (small)**: fitted to their 54.96 px: L.GUESS's 10 and 8 scaled to 11.95 and 9.56, three whole
  dashes.

### Proof, this round (as each step lands)
- Layout stills and DOM measures: `fix/MEASURES-8.md` (8c, 8f, 8h, 226.4 to 226.8), sheets `fix/travel-8c.png`,
  `fix/card-exit-226.4-226.8.png`; the measures behind them in `fix/m/shots.json`; of the stills only `fix/m/s-13.933.png` (the crossing), `s-30.867.png` (F-swap), `s-44.417.png` (F-gap), `s-2.250.png` are kept (the rest removed for disk, the coordinator's note) (`$S/l6-C-fix-work/shots.mjs` with `m8.js`).
- Probe (`PROBE.md`): 95 of 95 (its card, keys and type-layer rows moved to call 124's numbers).
- Clips (03:44): `clip-60.mp4`, `clip-30.mp4` (the whole scene, once); this round's stills from the clip are
  `clip-still-<t>.png` at 0.02, 2.25, 2.54, 13.64, 13.94, 14.24, 14.40, 30.85, 42.40, 44.40, 45.00, 47.40, 60.60,
  68.60, first and last (the other `clip-still-*` files are the finish round's); a sheet `fix/clip-sheet-8.png`.
- measure.py on the 60 fps clip (`measure-clip-60/`): 4.1 s of holds, 1.8 s per 30 s (was 4.3 s, 1.9), the longest
  0.3 s (as before), none of 0.4 s or more; those of 0.3 s at 12.60 (236.81, the pause after "notes."), 32.20 (256.41,
  after "changes:"), 56.80 (281.01, the pause after "mix-up:"), 65.80 (290.01, in "intervals,"). Final hold 0.2 s.
  No pop; the largest jump 0.17 % of the pixels (0.33 s).
- Clearance (`CLEARANCE.md`): 0 failures over 4118 frames; nothing under 12 px through a window; five pairs 12.0 to
  12.5 px listed (the kind line by the No pill 12.0 and by rings 5 and 6 12.5; "+2" by the fourth mark's "up" 12.2;
  "Do-re-mi" by the switch's edge 12.2, S7's own).
- Contrast (`CONTRAST.txt`, `contrast.log`): 98, 68 and 42 of 98, 68 and 42 pass at 0.05 to 67.8 (with 42.4, F-gap);
  layout 0 issues.
- Cuts (`CUTS.md`, `cut-s7-s8.png`, `cut-s8-s9.png`; S7's last frame taken again from group B's `clip-60fps.mp4` of
  02:27): S7 to S8 best matched at (0, 0), the box's mean change 0.73; S8 to S9 (against S9's clip of 04:12) at (0, 0),
  0.96. The probe holds both cuts mark by mark: 89 of 89 on `act4`, 141 of 141 on `act5`.
- Root check (`ROOT-CHECK.log`, the film, 04:21): 0 errors (15 warnings, the film's own, as before).
- clock-lint silent; merc-tags `--check` 0 stale; `board-geom.py` 0 failures (63 stills, 23 pulse peaks, 17 echo
  rings); `board-sweep.py` 0 failures (195 landings, closest 0.40 s; 222 word-keyed times).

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

Lead, 27 November 08:13: the polish's proof chain ran clean except the S8 probe. The probe crashed:
`probe-checks.js` declared `u3` twice, at lines 240 and 258. The second is now `u3p`, and the
row-3-to-row-4 gap check takes the probe's usual 2 px (the DOM ink reads 42.0 against board-geom's
43.4). The probe now reads 100/100. Every other check is clean:
- S9's probe 70/70;
- clearance 0 on both scenes;
- contrast 98, 68, 42, 22, 5, 29 and 2 all pass; 8f's labels read 5.5 to 6.0:1, "+2" and "+7"
  8.4 to 8.8:1;
- the root check rc 0;
- the cuts as before.
GROUP C IS DONE.

## Film fix round F-01, side B (LEAD-ANSWERS 141; brief `briefs/l6-fix-F-01-B.md`), 27 November
Side B owns S8 to S14. This section is the master status for the whole side; the other scenes' notes point here.
Backups of every file this round touches: `$S/l6-pre-F-fix-B/` (S8 to S14, HANDOFFS, STORYBOARD, board-geom.py,
board-sweep.py, CHANGES.md, the labs' notes and probe checks). Work files and scripts: `$S/l6-F-fix-B/`.

### Plan / status (tick as done)
- [x] S8 item 1: the answer pill "No: it changes" fills (ink, obsidian type, the tick inside); Yes to 50 %; the kind
      line at ink-2 under Yes.
- [x] S8 item 3: the push to the two traded gaps from b22 (255.455), F-swap to F-gap, replacing 8h's push at 264.63;
      no pull at 255.15; per-layer rates; type laid out again on scale change; back to F0 before the lift.
      Consequence: the predict block is raised (and moved right) so the chart at F-gap never meets it.
- [x] S9 item 3: a push into the C-to-G bracket over b27 and b28, a pull back during o12, before the board's rise.
- [x] S10 item 2: a 3 % slow push 374.94 to 381.20 (Stop to "to"), per-layer rates, into the F-turn push.
- [x] S11 item 5: the doctor lines alone, centred, full size, slow settle, through `rest`; band from `rest`.
- [x] S12 item 4: 442.8 (C line and kicker on "Quick"), 455 (1.4x move from 457.44), 499 (rest card whole).
- [x] S12 small: practise cards' height from the start (513.03: no snap found, below); the rest card's kicker padding.
- [x] Item 6: every voiced line S8 to S14 against its speaker's host (table).
- [x] Docs: HANDOFFS, STORYBOARD rows 8a to 13b and the end card; board-geom, board-sweep 0 failures; CHANGES.md.
- [x] Proof: probes, clearance, contrast, clips 60/30 + measure.py, root check, clock-lint, merc-tags, seek order,
      cuts S7 to S8 to the end card (S11 to S12 within 1 px).
- 27 Nov: S8, S9, S10 built (patch scripts `$S/l6-F-fix-B/p8.py`, `p9.py`, `p10.py`; probe patches `pc8.py`, `pc8b.py`,
  inline for S9 and S10). Probes: S8 103/103, S9 78/78 (its stale ring at 1498 fixed), S10 41/41. Layout stills:
  `lab/s08-swap/f01/`, `lab/s09-names/f01/` (`$S/l6-F-fix-B/bin/shots.mjs`, a copy of group C's).
  S9's pivot is world (122, 640) (at (122, 700) the lower left corner made 8.6 px a second).
- S11 built (`p11.py`, `p11b.py`): the block clears from b39's end (408.49, 0.3 s linear), the lines glide to the centre
  through `rest` (408.79 to 409.39, 1.02, settling to 1 by 412.19), glide back (412.19 to 412.69), the block returns
  412.69 to 412.99 (before "Easy", 413.11). Probe 62/62 (the band's three rows replaced by four).
- S12 built (`p12.py` and one inline edit): kicker and the C line on "Quick" (443.12; the line 0.8 s, riding the glide;
  rows 0 to 2 fade in with the glide from 442.81); the 1.4x move from "second" (457.43); the rest card whole on "Felt"
  ("Rest today" ink-2 until "Rest"); the rest card's eyebrow 7.5 px lower (ink 26 px under the panel's top, level with
  "Practise it."), its title and lines 6 px lower, the panel 6 px taller (y1 356). Probe 64/64.
- Item 6 (`$S/l6-F-fix-B/bin/speakers.mjs`, output `lab/s08-swap/f01/speakers/speakers.json`): all 42 voiced lines of
  S8 to S13 (S14 has none) have their speaker's host gate open, in frame, at alpha 1 on every 0.1 s sample. The passes
  in this span hold only idle, sing, listen, celebrate and Merc's two hops (in `break`, no line): nothing to fix.
- Docs and tools done (27 Nov): STORYBOARD (`sb.py`, 19 + 3 inline), HANDOFFS (`ho.py`, 12), board-geom (`bg.py`, 6; 77
  stills, 0 failures), board-sweep (`bs.py`, 2; 190 landings, 0 failures), the counts in STORYBOARD § Build checks,
  CHANGES.md. clock-lint silent on S8 to S14; merc-tags `--check` 0 stale on all seven.
- Proof chain running (`$S/l6-F-fix-B/bin/chain.sh`, log `chain.log`): clearance and contrast (into the labs: CLEARANCE.md,
  CONTRAST.txt), then 60 and 30 fps clips with measure.py (`$S/l6-F-fix-B/checks/<sid>/`). Then `bin/seek.sh` (seek order
  after every new move), the root check, the cuts. If stopped, run what the log has not reached.

### The items' numbers (from the probes; render numbers below as they land)
- **Item 1 (S8)**: on "changes:" (255.61, 0.3 s linear) the No pill's box ink at full, its words obsidian; the tick inside
  it, ink x 1502.7 to 1529.7 (25 px inside the outline, 12 px to the words), obsidian; Yes at 50 % (its layer); the kind
  line x 984 to 1436, baseline 195, Outfit 500 30, ink-2. At F-gap the dashed rings round beads 5 and 6 stand 14.6 px
  under its ink. Contrast at 31.75 and 36.74: all pass.
- **Item 3, chapter 4 (S8)**: F-swap (1.08, -68.8, -65.6) at b22 (255.455) to F-gap (1.27, -216, -213.3) over 1.8 s,
  power2.inOut, landed 257.255 (0.08 s before "rise"); corners at their fastest 288, 367, 219, 315 px a second; held to
  268.625; back to F0 268.625 to 269.225. Layers at F-gap (the turn's rates, each from where the kit's slow zoom left it):
  glows 1.0405, staves 1.135, bokeh and dust 1.432, floor 1.405 about its horizon (y 840 holds). Type: dx = scale x 1e-3
  px on every text of the two type layers and the world. The cut on act5: 146 of 146 marks the same.
- **Item 3, chapter 5 (S9)**: F0 to F-bracket (1.3, -36.6, -192: about world (122, 640)) over b27 and b28 (297.465 to
  311.40, `L.steady`); back over o12 (311.70 to 315.245, sine.inOut), 0.3 s before the rise. Corners, (s - 1) times the
  distance from the held point over the move: push 14.0, 41.1, 9.8, 39.9; pull 55.1, 161.5, 38.6, 156.6 px a second.
  Layers at F-bracket: glows 1.045, staves 1.15, bokeh and dust 1.48, floor 1.45 (horizon 840). Margins at F-bracket:
  the outermost count from x 121.8, "7 semitones: perfect" to x 1716.5. The ladder's float layer has no will-change hint
  all scene (its raster follows the scale; toggled per frame it failed seek order, below), and its type takes the dx.
- **Item 2 (S10)**: F0 to F-settle (1.03 about world (840, 450)) over 374.94 to 381.20 (`L.steady`), then F-turn from
  382.50 as before. Each layer's scale over it: glows 1.0045, staves 1.015, bokeh 1.048, the guide 1.03, dust 1.048, floor
  1.045. The frame's corners 4.6, 5.6, 5.0, 6.0 px a second (the bokeh's 7.3 to 9.6): 141's 2 to 3 % is under 115's 8.
- **Item 5 (S11)**: clear 408.49 to 408.79 (b39's end, 0.3 s linear: the feel block's layer, the world, the type layer;
  the hosts stay); the lines glide 408.79 to 409.39 to the centre: their ink block's centre (960.0, 540.0) at 1.020,
  settled to 1.000 by 412.19; all seven ink; no band (its layer at 0); the underlines at y 512.5 and 712.5 while centred;
  back 412.19 to 412.69; the block back 412.69 to 412.99, 0.12 s before "Easy".
- **Item 4 (S12)**: 442.8: the kicker and the C line on "Quick" (443.12), the line riding the glide, rows 0 to 2 fading
  in with it (the first bead's centre on the C row's centre mid-glide). 455: the 1.4x move from "second" (457.43), landed
  458.23; at 1.4x the rings at (722.2, 704.4) and (973.0, 469.2), r 30.1. 499: the rest card whole on "Felt" (498.46),
  "Rest today" ink-2 until "Rest" (503.36), its two lines ink-2 until said.
- **Small ones (S12)**: the rest card's eyebrow ink 26 px under the panel's top (18.1 before), level with "Practise it."
  (121.5); the title and lines 6 px lower; the panel y 96 to 356 (outer 95 to 357); the Leap card stays (18 px under it).

### Proof as it lands
- Seek order (`$S/l6-F-fix-B/bin/seek.sh`, `seek/SEEK.md`; each target seeked to directly and after two earlier frames
  at other scales). First run: S8 0 px on all four; S9 23.00 and S11 29.00 differed (up to 139 levels on glyph edges):
  the per-frame will-change toggle on S9's ladder layer and S11's doctor-line layer left a layer rastered at the scale
  it last had. Fix (`pwc9.py`, `pwc11.py`): those two layers carry no will-change hint for the whole scene (their
  translate3d still composites them), the toggles gone. After: S9 18.60, 23.00, 6.50 0 px, 20.50 3 px by 4 levels;
  S11 25.50, 27.00, 29.00, 9.00 0 px. S10 27.00 (16.5k px, 72 levels, the care block) and S12 1.00 (1.5k px, 55 levels,
  the kicker's last frame of its slide) differ as much on the scenes before this round (`seek-old/`, the same cases on
  the pre-fix files): not this round's moves; left as found and reported.
- Probes after the fix: S9 78/78, S11 62/62; S13 18/18 (cut S12 to S13: 0.00 px), S14 13/13 (cut S13 to S14: 0.00 px).
- Root check (`root-check.json`): 0 errors; contrast 93/93; 34 lint warnings (side A's 6 new nested-media ones in S3
  and S4; side B's unchanged).
- measure.py, fresh whole-scene clips (`$S/l6-F-fix-B/checks/<sid>/measure-60|30/summary.md`), before (the kit pass)
  and after, holds inside the film (per 30 s) and the longest: S8 60 fps 3.8 s (1.7), 0.3 to 3.7 s (1.6), 0.3; 30 fps
  4.1 (1.8), 0.3 to 4.2 (1.8), 0.3. S9 4.0 (2.0), 0.3 to 2.2 (1.1), 0.2; 3.9 (1.9), 0.3 to 1.9 (0.9), 0.2. S10 2.0 (2.0),
  0.2 to 1.6 (1.6), 0.2; 1.5 (1.5), 0.2 to 1.1 (1.1), 0.2. S11 (after the will-change fix) 2.4 (1.2), 0.3 to 2.5 (1.3),
  0.3; 2.7 (1.4), 0.3 to 2.9 (1.5), 0.3. S12 3.0 (1.2), 0.4 to 2.9 (1.2), 0.4; 3.4 (1.4), 0.4 to 3.3 (1.4), 0.4.
- Frame-exact stills from the 60 fps clips (`$S/l6-F-fix-B/bin/stills.py`), each change's frames either side, with a
  labelled sheet: `lab/s08-swap/f01/frames/` (no pull at 30.94; the push 31.245 to 33.045; "changes:" 31.40; the return
  44.415 to 45.015), `lab/s09-names/f01/frames/` (push 4.64 to 18.575, pull 18.875 to 22.42), `lab/s10-sing/f01/frames/`
  (settle 21.305 to 27.565, F-turn from 28.865), `lab/s11-your-turn/f01/frames/` (clear, alone, back),
  `lab/s12-recap/f01/frames/`.
- Cuts in pixels (`$S/l6-F-fix-B/bin/cuts.py`, `cuts/CUTS.txt`; A's last 60 fps frame against B's first, B shifted up to
  3 px each way): S7 (side A's fresh clip) to S8, S8 to S9, S9 to S10, S10 to S11, S11 to S12 (whole frame and the rows'
  box x 1032 to 1800, y 150 to 524), S12 to S13, S13 to S14 all best at shift (0, 0): the matched cut within 1 px. The
  share of pixels that change by 16 or more: 0.27, 0.31, 0.38, 1.24, 0.06, 0.29, 1.54 %. S10 to S11's 1.24 and S13 to
  S14's 1.54 are glyph edges laid out the same (the probes' 63 of 63 and 0.00 px): the earlier lab clips give 1.25 and
  1.54 (`cuts-old/`).
- Extract cache: every entry a render here added was removed (S13's four, 561 and 1 frames, were its hold passes, made
  6 s into its render with no other render running; removed by name). Own files: about 215 MB.

## Film polish after F-02 (LEAD-ANSWERS 145; brief `briefs/l6-polish-F-02.md`), 27 November
Master status for the polish (S7, S8, S9, S10, S12 and the mix); the other scenes' notes point here. Backups of every file
this round touches: `$S/l6-pre-F-polish/` (the five scenes, their notes and probe checks, mix.py, board-geom, board-sweep,
CHANGES.md, HANDOFFS, STORYBOARD, captions, the small audio files; full.wav and music-only.wav are rebuilt from mix.py and
were measured before, not copied: `$S/l6-F-polish/checks/snd-before.json`). Work files: `$S/l6-F-polish/`.

### Plan / status (tick as done)
- [x] 1 mix.py (run): sing-d, count-d, sing-f, count-f at -3 dB before the balance.
- [x] 2 mix.py (run): fx -6 dB and a -6 dB high shelf at 2 kHz, after the balance.
- [x] 3 S12 12c (built; probe 65/65, `$S/l6-F-polish/patch/p12.py`, `pc12.py`): the push on "second" to 3.0x (pair about 60 % of the height), its centre to (960, 484); 12d's type at its
      1.4x sizes, attached to the zoomed pair; the measure draws in place.
- [x] 4 S10 381.50 (built; probe 43/43, `p10.py`, `pc10.py`; the constant is CL_WIPE, S10 already has a WIPE): the block's close as the wipe by lines (134).
- [x] 5 Room breath (built, `patch/breath.js`, `p7.py`, `p89.py`; probes S8 103/103, S9 78/78): S7 [interval., b19 end], S8 [piano, a tune], S9 [heading, b30]: back 1 %, under and near 2 %, one loop.
- [x] 6 S7 184.0 (built; S7's probe copied to `lab/s07-slide/probe.mjs`, 96/96): the letters turn over with the gold (LAND - SETTLE), both signature landings (BRIEF: "at each landing").
- [x] Docs: STORYBOARD 7e, 7h, 10g, 12c, 12d (+ line 1029); HANDOFFS S12 zoom and 10g block; board-geom, board-sweep.
- [x] Proof: probes, clearance, contrast, clips 60/30 + measure.py, root check, clock-lint, merc-tags, seek order, cuts.
- [x] Mix: facts-check, mix.py, captions.py, chapters.py, sound-measure.py --measure-py; snd.py after.
- clock-lint silent on the five; merc-tags --check 0 stale on the five.
- Proof chain running in the background: `$S/l6-F-polish/bin/chain.sh` (quick: clearance and contrast, then clips 60/30 +
  measure.py into `$S/l6-F-polish/checks/<sid>/`), log `$S/l6-F-polish/chain.log`. If stopped, run what the log has not reached.
- Docs done (`$S/l6-F-polish/patch/docs.py`, `bg.py`): STORYBOARD 7e, 7h, 7j, 8j, 9f, 10g, 12c, 12d, the "The letters." note
  and the build-check line; HANDOFFS 10g's closed block, 12c's push, card 3; board-sweep (3 times), board-geom (12c, 12d at
  3.0x, 7h's pulse name): 77 stills, 0 failures; 190 landings, 221 word-keyed times, 0 failures.
- Breath measured (`bin/breath.mjs`, `bin/stillcmp.mjs`, out `$S/l6-F-polish/breath/`): see the hand-back numbers.
- Mix run (facts-check ok; mix.py -16.0 LUFS, -1.8 dBTP; captions 139; chapters 12). sound-measure.py writes to
  `$S/l6-F-polish/sound-measure/` (not review/sound-01, the sound step's record); snd.py after -> `checks/snd-after.json`.
- DONE 21:30. Proof chain finished (clearance, contrast, clips, measure.py); seek order, root check, cuts, breath, ink,
  frame sheets done. Every number is in tools/CHANGES.md § the film's polish after F-02 and in the hand-back. Frame sheets:
  `$S/l6-F-polish/frames/` (s07 184.0 and 199.73, s10 381.0 to 382.0 every frame, s12 the push). The extract cache holds
  nothing of this round. Own files about 150 MB.
