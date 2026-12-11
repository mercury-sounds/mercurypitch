# s07-slide: build notes (group B)

Chapter 3, "Slide the whole tune", signature 2 (STORYBOARD 7a to 7l; HANDOFFS § Chapter 3, § The tune chart, the
lift, § The cuts S6 to S7 and S7 to S8). File: `compositions/s07-slide.html`. F0 throughout, the camera still.

State, 26 November: built and proven; nothing open. Checks at their last run: clock-lint silent, host tags current,
root `check` 0 errors (`lab/s05-shape/root-check.log`), `tools/clearance.mjs` 0 failures, probe 81 of 81.

## Rows and anchors

| Row | What | Anchor |
| - | - | - |
| 7a | chapter 2's lines, link, pair and measure dim to 25 %; every label hides (0.2 s, linear) | `at('act3')` |
| 7a | card "03 Slide the whole tune" | in `at('act3') + 0.22`; out `at('o7') - 0.48` |
| 7b | kicker "03 · SLIDE THE WHOLE TUNE" | in `at('o7')`, out `at('b16', 'end')` |
| 7b | band 1 grows into the tall chart at P7 (1.0 s, power2.inOut), rows -3 to -1 and 10 to 13 fading in; band 2, the link and the specimen leave from hidden (0.3 s) | `at('o7')` |
| 7b | the six numbers ride the move and come back over its last 0.4 s | the move's end |
| 7b | the seven letters | `word('o7', 'Does')` |
| 7b | her what-if: the arrow up; the arrow down and its "?" | `word('o7', 'up four')`; `word('o7', 'or')`; out `word('b16', "Let's")`, 0.3 s |
| 7c | "Which changes?" | `word('b16', 'Which')` |
| 7c | the two strips brighten once | `word('b16', 'notes')` |
| 7c | pill "The numbers"; pill "The letters" | `word('b16', 'the numbers')`; `word('b16', 'the letters')` |
| 7d | the ring timer | `at('q-slide')` to its end |
| 7e | the lift's off (0.25 s), the hover | `word('b16a', 'lift')` |
| 7e | up four rows (1.0 s) and the settle (0.35 s) | `word('b16a', 'slide')` |
| 7e | the letters turn over left to right (0.05 s apart, 0.2 s each); the six numbers gold (0.6 s) | as the settle ends |
| 7e | the first letter 1.2 | `word('b16a', 'E')` |
| 7f | the beads lit from E | `L.TUNE.onsets(at('line-e'))` |
| 7g | the check on "The letters", "The numbers" dimming its stroke | `word('b17', 'letters')` |
| 7g | seven arrows, 0.05 s apart; "+4" | `word('b17', 'Every')`; `word('b17', 'four')` |
| 7g | the six numbers gold one by one (0.08 s apart) | `word('b17', 'every interval')` |
| 7g | the predict, the arrows and "+4" leave (0.4 s) | 0.16 s before "the same." ends, and never later than 0.5 s before "Now" |
| 7h | the lift's off; down seven rows (1.1 s) and the settle | `word('b17', 'Now')`; `word('b17', 'down')` |
| 7h | the letters turn over, the numbers gold; the first letter 1.2 | as the settle ends; `word('b17', 'A')` |
| 7i | the beads lit from A | `L.TUNE.onsets(at('line-a'))` |
| 7j | chip "transpose" and its definition; the seven beads 1.2 in one run (0.06 s apart) | `word('b18', 'transposing')`; `word('b18', 'moving')` |
| 7k | the letters light once; the names switch, "Letters" lit | `word('o8', 'letters')`; `word('o8', 'doh')` |
| 7l | the switch flips (0.25 s) and the names land | 0.3 s before the first visit |
| 7l | the two visits: up seven to E, 0.5 s there, down four home (each 0.15, 0.3, 0.15 s) | from the end of "No." (and never later than 2.05 s before "doh") |
| 7l | the letters turn over, all seven together, at each landing; the ghost goes out as the line comes home | the visits' landings |
| 7l | each name lights as he says it | `word('b19', 8)` to `word('b19', 14)` |
| 7l | "the names move / with home (Lesson 4)"; the letters light once | `word('b19', 'Only')`; `word('b19', 'letters')` |

## Built in the scene (not in the kit)

- **The names switch** (HANDOFFS § Chapter 3): one capsule of two parts sharing an edge, built as a chip is: 30 px
  type, 54 px a part, 14 px a side, corners 8, a 1.5 px chrome outline at 60 % stroked outside the box x 1456 to
  1614, y 669.1 to 777.1; the shared edge one 1.5 px line centred on y 723.1; baselines 703.7 and 758.0. The lit
  part is ink over a 12 % chrome fill, the other ink-2; the flip crossfades the two over 0.25 s, linear.
  "Do-re-mi" stands 0.3 px under its part's middle: the probe's ink model read its top 11.9 px from the shared
  edge where the board reads 12.5; so it reads 12.2 and the board 12.8.
- **A strip's light** ("the two strips brighten once", "the letters light once"): the strip's type to white and a
  12 % chrome band behind its row (the rows' width, 54 px high), up 0.3 s and back 0.4 s, linear. A letter at ink
  has nowhere brighter to go, and a 1.2 pulse of seven letters would close on the beads over them.
- **The six numbers' ride**: the gaps strip stands at P7's baseline (814) and is drawn 348 px higher while the chart
  is band 1, so the same strip is chapter 2's first strip at the cut and chapter 3's numbers after it.
- **Her what-if's arrows are hidden until they draw** (their group at alpha 0): `L.guess` masks an undrawn line, and
  the probe does not read masks.
- **The draw runs again once the fonts are in**, as in s05-shape.

## Standing calls

- LEAD-ANSWERS 100: no label here slides in; every one comes in at its place.
- LEAD-ANSWERS 101: the two paragraphs ("every note moved / by the same interval", "the names move / with home
  (Lesson 4)") are each one `L.para`, their group marked `data-own="para"`; their lines land together.

## For the clearance probe

Marked in the scene (the run before the marks is `CLEARANCE-unmarked.md`, 17 failures: the card's thirteen, one of
them against the undrawn what-if arrow, since hidden until it draws; the lit halos' two; the paragraph's one; and
"Do-re-mi" at 11.9 px, since moved 0.3 px):
- the chapter card and the lit beads' halos, `data-clear-skip`, as in s06-far. Unmarked, the probe reads the letters
  7.0 px from a lit bead's halo on the line from A; from the beads' edges they stand 19 px;
- the two paragraphs, `data-own="para"` (LEAD-ANSWERS 96 and 101).
Listed from 12 to 13 px: 7h's letter "A" at the peak of its pulse, 12.2 px under bead 1 (the board's 12.2), and
"Do-re-mi" 12.2 px from the switch's shared edge.

## Proof (all in this folder)

- `PROBE.md` (81 of 81): both handoff frames; P7 landed; the strips, the predict, the switch and the words at their
  HANDOFFS places; each of the four slides rigid (the seven centres keep their offsets to 0.00 px over 215, 109, 37
  and 37 frames, no bead lit, none scaled) and landed (bead 1 at y 430, 640, 430, 550); the rows at 40 % for the off
  and 70 % for the hover and the slide; the hover's least movement over any 0.1 s (0.78 px); each tune after its
  landing (2.19 s, 0.92 s); the flips one face at a time; gold only on the six numbers at the three moments.
- `clip-60-7e-7h.mp4`: signature 2, scene 15.6 to 36.3 s, 60 fps, sound: the clip for the director.
  `clip-60fps.mp4` (whole), `clip-30fps.mp4` and its parts `clip-30fps-part1.mp4` (0 to 33.4 s) and `-part2.mp4`,
  `clip-60-rise.mp4` (band 1 into the tall chart), `clip-60-visits.mp4` (the switch's flip and the two visits);
  `measure-*/summary.md` for each. Holds: 6.0 s in 59.7 s (3.0 s per 30 s), the longest 0.4 s; every one of 0.3 s
  or more is a gap in a line with the hosts at 240 px (scene 4.2, 27.0, 32.6, 42.3, 45.9 and 57.2 s). None in the
  hover, the slides, the flips or the visits.
- `clip-still-<t>.png`, `sheet-clip-a.jpg` to `-c.jpg`; `still-<t>.png`, `sheet-stills-a.jpg`, `-b.jpg` (snapshots:
  0.00 the first frame, 59.72 the last, 53.70 the board's still at 218.20, the line at rest on E).
- `dense/`: every frame of the first turnover, and the visits at 20 fps. `CLEARANCE.md`, `check-a.log`, `check-b.log`
  (contrast and layout at ten times: 95 of 95 and 94 of 94, 0 issues).

## To run again

```bash
bash lab/s05-shape/render-b.sh s07-slide && bash lab/s05-shape/cut-b.sh s07-slide
$S/bin/heavy node lab/s05-shape/probe.mjs
$S/bin/heavy node tools/clearance.mjs s07-slide
```

## Fix round (LEAD-ANSWERS 111 to 116), 27 November: DONE

State: done and proven (01:35 UTC); nothing in progress. Brief: `$S/briefs/l6-fix-B-01.md`. Everything below was made
after the last code change. This section supersedes the rows above where they differ. Backups of everything this round
changed: `$S/l6-pre-B-fix/`. The previous round's clips, clip stills, measure folders, sheets, CLEARANCE and contrast
logs are in `lab/<scene>/pre-fix/`; this round's frame-exact stills and sheets in `lab/<scene>/fix/`.

- Changed: the three scenes; the kit's `L.SPECIMEN.travel` only (an optional duration, default unchanged: seven frames
  of S6 and S7 byte-identical before and after, `lab/s06-far/fix/kit-before/`, `kit-after/`); `tools/board-geom.py`,
  `tools/board-sweep.py`, HANDOFFS, STORYBOARD (rows 5a to 7l, § Camera plan, § Type's chapter cards as a standing
  rule, § Build checks), all logged in `tools/CHANGES.md` (27 November, group B's builder); the group's lab scripts
  (`probe.mjs`, `render-b.sh`, `cut-b.sh`; new: `fix-run.sh`, `fix-snap.sh`, `fix-times.sh`, `fix-crops.py`,
  `fix-holds.py` in `lab/s05-shape/`, `seekorder.mjs` and `cmp.py` in `lab/s07-slide/fix/`).
- Checks, all three scenes: probe 31/31, 80/80, 87/87 (both cuts inside the group 0.000 px, `CUTS.md`);
  `tools/clearance.mjs` 0 failures (`CLEARANCE.md`); contrast 19/19, 84/84, 92/92 (`fix/check-contrast.log`); the root
  check 0 errors (`lab/s05-shape/fix/ROOT-CHECK.txt`); clock-lint silent; merc-tags 0 stale; `board-geom.py` 0 failures
  (62 stills), `board-sweep.py` 0 failures (194 landings, closest 0.40 s); `CUTS-PIXELS.md` (rendered cuts S4 to S5,
  S5 to S6, S6 to S7 and S7 to S8: in the carried drawing's box 0.001 %, 0.007 %, 0.006 %, 0.012 % of pixels change by
  24 or more).
- Clips: `clip-60fps.mp4` (whole, sound) and `clip-30fps.mp4` (its every second frame, the samples a 30 fps render
  takes), the windows `clip-60-<name>.mp4`, each with `measure-<clip>/`; `clip-still-<t>.png` and `fix/sheet-clip.jpg`.

### S7's calls
- 112, the gold: at each signature landing the six numbers come up gold as the line settles (from the settle's start,
  0.2 s, linear), stand at full gold from 0.15 s before the landing to 1.30 s after it (1.45 s: the letters' wave,
  0.5 s, and 0.8 s more), then go back over 0.3 s. 7h's "A" pulse starts at 36.14, 0.05 s after the seventh letter has
  opened (36.09); it was keyed to "A." (35.76). "every interval": one by one 0.08 s apart from 31.27, all six at full
  gold 31.87 to 33.16 (the end of "the same."), back by 33.46. Probe: 1.45 s, 1.45 s, 31.87 to 33.16; gold nowhere
  else. The 7h gold holds 0.38 s into `line-a`, whose beads light blue from 36.5: as the call has it.
  `fix/up/` (19.5 to 21.1 every 0.2 s), `fix/down/` (35.6 to 37.4), `fix/every/` (31.4 to 33.2), sheets
  `fix/sheet-up.png`, `sheet-down.png`, `sheet-every.png`; `clip-60-7e-7h.mp4` (15.6 to 37.4, for the director).
- 113, the arrows: one after another across "Every note moved by the same", 0.273 s apart, each rising 0.3 s, the last
  landed as "same" ends (29.29); still one landing for `board-sweep.py` (the run, from 191.84), as before. On
  "semitones," (29.78) the four rows the last arrow climbs (k 8 to 11) light one by one, 0.12 s apart, in its column
  (x 1240 to 1400, chrome 18 %, fills: ground under "+4", whose contrast over them is 8.1:1), and leave with the
  arrows. `fix/arrows/` (27.2 to 30.6), `fix/sheet-arrows.png`, `clip-60-arrows.mp4`.
- 114, the card: band 1's and band 2's lines, the link, the specimen's beads and measure at 10 %; the three sets of rows
  at 25 % (probe: 0.10 five times, 0.25 three times). `fix/card/`.
- 116, the definition: at ink-2 until said, each line to ink over 0.3 s on its first word, "every" (44.41) and "by"
  (45.14); measured on the stills, 177 (ink-2) then 236 (ink). Contrast 6.3:1 at ink-2, 9.1:1 lit. `fix/def/` (41.0
  to 46.0 every 0.5 s).
- 116, seek order: found and fixed; `fix/SEEK.md`. The kit does not redraw a line whose alpha is 0, so the ghost line,
  once out, kept the paths of its last visible frame, at C, exactly under the line; seeked first it has none. Invisible,
  it still changed Chromium's raster of the line's and beads' edges: 59.0 after 19.6 and 35.92 against 59.0 first,
  3,957 px, 198 by 16 or more, max 68 (the critic's numbers, reproduced). The scene now sets the ghost's group
  `display: none` while its alpha is 0. After: 6 px, max 2 (and through HyperFrames' own snapshot, the critic's way,
  6 px, max 2). With the DOM identical, a straight run in order differs from a fresh seek by at most 1 level here.

### Measure (60 fps, whole): 6.0 s of holds (3.0 s per 30 s), longest 0.4 s, before; now 5.7 s (2.9 s per 30 s), longest 0.4 s
30 fps: 6.4 s (3.2), longest 0.4, before; 6.1 s (3.1), longest 0.4, now. The 7e-7h window 2.3 s in 20.7 s before,
1.8 s in 21.8 s now; the arrows' window 0.4 s. A gold that stands still is itself a hold to measure.py (31.9 to 33.0).
Every hold that remains, 0.1 s unless given: 3.40 (Tavi "six"), 4.20 (0.4 s, Tavi "up."), 4.90 ("that"), 6.70
("four,"), 7.80 (the gap after `o7`), 9.40 (0.2 s, Merc "both."), 10.40 (0.2 s, "under"), 13.30 ("letters?"), 15.60
(the gap after `q-slide`), 20.10 ("semitones,", the gold standing), 20.70 ("on"), 27.00 (0.3 s, "letters.", before
the arrows), 29.60 ("four"), 30.50 ("semitones,"), 31.10 ("so"), 31.40 ("every"), 31.90 (0.2 s, "interval"), 32.40
("stayed"), 32.70 (0.2 s, "same."), 33.50 (0.2 s, "same.", after it), 39.90 and 40.10 (0.2 s; `line-a`'s last
note), 42.30 (0.4 s, "transposing:"), 44.70 ("every"), 45.60 ("same"), 45.90 (0.3 s, "interval."), 46.40 (0.2 s, the
gap after `b18`), 47.60 ("changed"), 48.40 and 49.10 ("time."), 50.50 ("mee"), 51.30 ("change"), 52.10 (0.2 s, the
gap after `o8`), 54.80 ("is"), 56.10 ("lah"), 57.20 (0.3 s, "soh."), 58.70 ("change.").

## Polish pass (LEAD-ANSWERS 121), 27 November: DONE

State: done and proven (02:55 UTC); nothing in progress. Brief: `$S/briefs/l6-polish-B-02.md`. Backups: `$S/l6-pre-B-polish/`.
This section supersedes the rows above where they differ. The fix round's clips, clip stills and measure folders are
in `pre-polish/`; this round's stills in `polish/`. The checks common to S5 and S7 (probe, clearance, contrast, root
check, clock-lint, merc-tags, cuts) are in `lab/s05-shape/BUILD-NOTES.md`, § Polish pass.

- **S7's card.** The specimen's measure and its ticks (x 1352, in the gap between "whole" and "tune") go to 0 with the
  dim (0.15 to 0.35) and stand there under the card; they come back to the strokes' 10 % on the card's out (1.87 to
  2.25, 0.38 s, power3.in, the card's own curve) and leave with the specimen on o7 (2.35, 0.3 s). Measured
  (`lab/s05-shape/polish/CARD-LEVELS.md`, luma over the ground beside it): +19 to +20 at 0.4, 1.2 and 2.0 before, 0
  now, on the snapshots and on the 60 fps render's frames (`polish/card-clip/`); through the out, the column reads +2
  at 2.10, +11 at 2.20 (the card at 35 %, risen 59 px), +15 at 2.25, +19 at 2.30, then leaves (+14 at 2.45). Nothing
  else crosses the title's ink box above +7 (the chart's rows at 25 %, film dust excluded). Stills
  `polish/card/still-<t>.png` (0.4, 1.2, 2.0, 2.1, 2.2, 2.25, 2.3, 2.45), `polish/sheet-card.jpg`.
- **"+4"** lands on "semitones," (29.785 scene, 194.28 film) with the four counted rows, fading in over 0.2 s; it was
  on "four" (29.39). Its place, x 1356, baseline 297, 48 px, is unchanged. The seventh arrow lands at 29.285 (the end
  of "same"): 0.50 s before. On the 60 fps render's frames (`polish/plus4-clip/`, frames 1752 to 1794, 29.20 to 29.90,
  `polish/sheet-plus4.png`, `polish/PLUS4.md`): the arrow's region last changes at 29.30 (frame 1758), "+4"'s first
  ink is at 29.80 (frame 1788), 30 frames (0.50 s) later; it reads +113 over its ground by 29.90; the first counted
  row lifts from 29.82. The snapshots quantise some times (29.80 and 29.8167 gave one image), so these frames come
  from the render.
- **Probe** 89/89 (new: the measure and its ticks at 0 while the card stands, back at 10 % as it has gone, 0 once the
  specimen has left; "+4" at alpha 0 before "semitones," and 1 at 0.2 s after, 0.50 s after the seventh arrow).
- **Clips:** `clip-60fps.mp4` (whole, sound), `clip-30fps.mp4` and its parts, the windows `clip-60-rise`, `-7e-7h`,
  `-arrows`, `-visits`, each with `measure-<clip>/`; `clip-still-<t>.png`. Holds, 60 fps: 5.7 s (2.9 s per 30 s),
  longest 0.4 s, as before (two gold-hold samples in "every interval ... same." moved by 0.1 s); 30 fps 6.2 s (3.1),
  longest 0.4 (6.1 before; one 0.1 s sample more, at 30.50 on "semitones,"); the arrows' window 0.4 s, as before.
- Contrast 58/58 at 1.2, 2.3, 20.6, 30.0, 30.6, 32.5, 42.0 and 46.0 (`polish/check-contrast.log`); clearance 0
  failures (`CLEARANCE.md`).

## For the kit pass

Every doc and board change this round needs. None of it is made here: group C's builder holds HANDOFFS, STORYBOARD
and the board tools.

- **STORYBOARD § Type, Chapter cards** (the bold rule, LEAD-ANSWERS 114): add 121's clause. "A stroke that crosses
  the title's ink, or stands in a gap of it, stands at 0 under the card and comes back to 10 % on the card's out (S5:
  the treads of stairs 2, 3 and 4; S7: the specimen's measure and its ticks); a staircase's lit blocks stand at their
  rims' 10 %. 114's 10 % holds for every other stroke (S6's tune line stays at 10 %)."
- **STORYBOARD 5a:** "its blocks and the chart's rows to 25 %, its rims and treads to 10 %" becomes "its unlit blocks
  and the chart's rows to 25 %, its lit blocks, rims and treads to 10 %, the treads of stairs 2 to 4 (they cross the
  title) to 0, back to 10 % as the card leaves (72.85 to 73.23)".
- **STORYBOARD 7a:** "their lines, beads, link and measure to 10 %" becomes "their lines, beads and link to 10 %, the
  measure and its ticks to 0 (they stand in the gap between "whole" and "tune"), back to 10 % as the card leaves
  (166.37 to 166.75)".
- **STORYBOARD 7g:** "on "four" (193.88) "+4" lands beside the last (48 px); on "semitones," (194.28) the four rows
  the last arrow climbs light one by one (0.12 s apart)" becomes "on "semitones," (194.28) "+4" lands beside the last
  (48 px), 0.50 s after it, with the four rows the last arrow climbs, which light one by one (0.12 s apart)". ("+4"
  is in row 7g, not 7e or 7f; STORYBOARD line 301, the list of type that takes the ink colour, needs nothing.)
- **HANDOFFS § Chapter 3, "+4" (7g):** "+4" Outfit 600 48, ink, x 1356, baseline 297, lands on "semitones," (194.28),
  0.50 s after the seventh arrow, with the four rows.
- **HANDOFFS § The cuts, "S4 to S5"** (line 952, "S5 dims the stairs to 25 % and hides every label from 71.13"): the
  stairs to 25 %, their lit blocks, rims and treads to 10 %, the treads of stairs 2 to 4 to 0 under the card. The
  S6 to S7 entry likewise, if it gives S7's dim: the measure and its ticks to 0.
- **`tools/board-sweep.py`** line 44: `(193.88, '"+4"', '7g')` becomes `(194.28, '"+4"', '7g')` ("semitones," starts
  at 194.285). Its neighbours stay 0.4 s or more away: the arrows' run at 191.84 (one landing; its last arrow lands at
  193.78, 0.50 s before), the letters A A E E at 200.08.
- **`tools/board-geom.py`** line 316 (`7g 194.5, the arrows and "+4"`): no change; "+4" is fully in by 194.48.
- **STORYBOARD § Build checks**: the landings and word-keyed times from `board-sweep.py` as it then stands ("+4" at
  194.28; the closest pair may change).
- `tools/CHANGES.md`: nothing in the kit or the tools changed this round; the scenes, their labs and the probe did.

## Film fix round F-01, side A (LEAD-ANSWERS 141 item 3: chapter 3's camera), 27 November

The round's status for S1 to S7 is in `lab/s01-cold-open/BUILD-NOTES.md`. Here, **the camera follows the slide, up four
rows and then down seven**:
- Each move scales about the strips' middle, world (860, 746) (the rows' centre line in x, between the letters and the
  numbers), so the strips stay on their frame-fixed pills (3 px at most) and clear of the floor at both framings while
  the drawing above them moves with the line (a crane would have carried the numbers onto the floor at y 840):
  - **a pull** to F-up (0.94) from "slide" to the slide's landing (182.63 to 183.98, power2.inOut): the drawing sinks
    under the rising line, which climbs 92 to 101 px on screen for its 120 (its beads at y 400 to 550);
  - **a push** to F-down (1.06) from the fall's travel to its landing (198.64 to 200.09, power2.inOut);
  - **a slow return** to F0 over `line-a` (201.01 to 205.01, `L.steady(4)`), landed before "transposing" and the chip,
    so the two visits, the names switch and the cut to S8 are at F0 as before.
- **Layer rates** (LEAD-ANSWERS 132, S6's rig copied): at F-up the far glows 0.991, the staves 0.97, the chart 0.94,
  the bokeh and dust 0.904, the floor 0.91 about its horizon (its sides are masked, so no edge shows); at F-down 1.009,
  1.03, 1.06, 1.096, 1.09.
- **Corner speed** (the worst corner's mean over the move, and its fastest frame): the pull 57.6 and 175.8 px/s, the
  push 114.1 and 318.8, the return 18.3 and 21.0 (115: more than 8).
- **Type re-laid out** at each scale (128): a dx naming the camera's scale on every world text, every frame.
- **Seek order** (`$S/a-f01fix/seek/SEEK.md`): 19.0 (the pull), 35.0 (the push), 38.5 (the return), 45.0 (after), each
  direct and after two other frames: 0 px.
- **Proof:** probe 95 of 95 (the slides' rigidity and landings and 7g's arrows, counted rows and "+4" read in world
  units; the ring timer at the kit pass's (1760, 633); new rows: each move's landing framing, its layers' scales and
  its corner speed). Clearance 0 failures (pairs at 12 to 13 px: the switch's "Do-re-mi" 12.2, "C" against two beads
  12.9 at 36.30, at F-down). Contrast 83 of 83 at 19.48, 25.0, 33.0, 35.6, 38.5. measure.py, fresh
  whole-scene clips: 60 fps 5.4 s of holds (2.7 per 30 s), longest 0.4 (before 5.7, 2.9 per 30 s, 0.4); 30 fps 5.2 s
  (2.6), longest 0.4 (before 5.6). The holds left are in speech after the moves (42.3, 45.9, 57.2: the visits and the
  names), which 141 leaves to the hosts' final passes. Stills `$S/a-f01fix/labs/s07-slide/clip-still-<t>.png`, sheet
  `$S/a-f01fix/sheet-s07.jpg`.

## Film polish after F-02 (LEAD-ANSWERS 145), 27 November
The status of this round is in `lab/s08-swap/BUILD-NOTES.md` § Film polish after F-02.
