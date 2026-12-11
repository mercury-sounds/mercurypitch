# s06-far: build notes (group B)

Chapter 2, "How far apart are the notes?" (STORYBOARD 6a to 6i; HANDOFFS § Chapter 2, § The cuts S5 to S6 and S6 to
S7; DECISIONS 148 to 151, 180). File: `compositions/s06-far.html`. F0 but for push-and-return 1 over the listen.

State, 26 November: built and proven; nothing open. Checks at their last run: clock-lint silent, host tags current,
root `check` 0 errors (`lab/s05-shape/root-check.log`), `tools/clearance.mjs` 0 failures, probe 75 of 75.

## Rows and anchors

| Row | What | Anchor |
| - | - | - |
| 6a | the chart's line dims to 25 %, chapter 1's labels, marks, legends and measure hide (0.2 s, linear) | `at('act2')` |
| 6a | card "02 How far: intervals" | in `at('act2') + 0.22`; out `at('o6') - 0.48` |
| 6b | kicker "02 · HOW FAR: INTERVALS" | in `at('o6')`, out `at('b10', 'end')` |
| 6b | the chart shrinks P1 to band 1 (1.2 s, power2.inOut), back from dim, rows 10 to 15 fading | `at('o6', 'start', 0.02)` |
| 6b | band 2's rows and the specimen's rows (dim) fade in over the move's second half | the move's start + 0.6 s |
| 6b | the hosts to Small (0.7 s) | `L.HOSTS.toPlace(at('o6'), 'small', who)` |
| 6c | the leap grows into the specimen (0.6 s), its rows up to full | `at('b10')` |
| 6c | chip "interval" and its definition | `word('b10', 'interval')`; out `at('b10', 'end', 0.02)`, 0.3 s, with the pair |
| 6c | the measure (0.7 s); one row lit and out (0.6 s) | `word('b10', 'count')`; `word('b10', 'one')` |
| 6d | the first line's syllables | `word('b11', "tune's")` |
| 6d | the second line drawn, a syllable as the line reaches each bead, the 13th gap's link | `word('b11', 'two')`; its length the sentence's: its last syllable 0.4 s before the question (0.97 s here) |
| 6d | "How many big jumps?" | `word('b11', 'How')` |
| 6e | push to F-two on `L.steady` | `at('lines-c')` to `at('lines-c', 'end')` (L.MOVES) |
| 6e | the fourteen beads lit | `L.TUNE.onsets(at('lines-c'))`, the second line a line's length later |
| 6e | the ring timer | `at('q-jumps')` to its end |
| 6f | pull to F0 (1.2 s, power2.inOut) | `at('b12')` (L.MOVES) |
| 6f | the question switches to "One big jump" (`L.swap`), the leap's two beads 1.2 | `word('b12', 'One')` |
| 6f | the answer leaves up fast | 0.51 s before the pair grows (gone 0.21 s before its copies pass that place) |
| 6f | the syllables light, two by two | `word('b12', 'twinkle')`, `word('b12', 'second')` |
| 6f | the leap grows again; its measure (0.5 s); "+7" and the seven rows counted; its label | `word('b12', 'the tune')`; `'leaps'`; `'seven'`; `'C'` |
| 6f | C then G lit in the band and the specimen | `at('fifth')`, a pair's 0.6, 0.15, 0.8 s (FACTS 82) |
| 6g | "+7" to its gap (`L.SPECIMEN.travel`, 0.6 s); the label and the pair fade | `at('b13')` |
| 6g | the tone grows; its measure; "-2"; "a tone" | `word('b13', 'star')`; `'steps'`; `'two'`; `'tone'` |
| 6g | A then G lit | `at('tone')` |
| 6h | "-2" to its gap; the tone fades | `at('b14')` |
| 6h | the semitone grows; its measure; "-1"; "a semitone" | `word('b14', 'wonder')`; `'just'`; `'one'`; `'semitone'` |
| 6h | strip 1's other four, in one run (0.03 s apart) | `at('b14', 'end')` |
| 6h | F then E lit; "-1" to its gap under the second note | `at('semitone')`; the second note's onset + 0.03 |
| 6h | the last six, the 13th gap's first | 0.05 s after "-1" arrives |
| 6i | chip "step" | `word('b15', 'step')` |
| 6i | "a semitone" leaves; the letters F and E | 0.2 s before, and on, `word('b15', 'next')` |
| 6i | "same"; the tally | `word('b15', 'tone')`; 0.47 s later |
| 6i | the F to E pair fades; the leap grows again with its measure; the ladder | the grow ends on `word('b15', 'Anything')`, where the ladder lands; the fade 0.22 s before the grow |
| 6i | chip "leap" | `word('b15', 'a leap')` |

## Built in the scene (not in the kit)

- **A sung pair's onsets**: `pairOn(t0)`, 0.6 s, 0.15 s of quiet, 0.8 s (FACTS 82). The kit has `L.TUNE.onsets` for a
  line but nothing for a pair.
- **The second line's syllables land as the line reaches each bead**: the draw's ease inverted for each bead's share
  of the line's length.
- **The specimen's rows stay at full between two pairs** (from the second grow to the cut): the kit's lab snaps them
  between 40 % and 100 % as a pair leaves and the next grows 0.3 s later.
- **The syllables are in a type layer** (`L.typeLayer`, max 1.06): the only world type on screen through the slow
  push. S7 draws them the same way for its first 0.35 s, so the cut does not change their raster.
- **The draw runs again once the fonts are in**, as in s05-shape: the first frame draws chapter 1's marks.

## Standing calls

- LEAD-ANSWERS 100: the question's switch to "One big jump" keeps `L.swap`'s 12 px slides and its up-fast rise:
  the probe finds nothing within 12 px of either label on any frame of them. No other label slides in.
- LEAD-ANSWERS 101: no block here lands its lines at different times.

## For the clearance probe

Marked in the scene, so that what the probe fails is the scene's alone (the run before the marks is
`CLEARANCE-unmarked.md`, 13 failures, all of these two kinds):
- the chapter card, `data-clear-skip` (full-frame type over the drawing dimmed to 25 %);
- the lit beads' halos, `data-clear-skip` (a halo ends 12 px past its bead's edge, and the bead itself stays
  measured: STORYBOARD § Codes). Unmarked, the probe reads "a semitone" 5.2 px, the leap's label 10.0 px and "kle,"
  11.3 px from a halo; from the beads' edges they stand 16, 22 and 23.6 px.

## The travelling numbers

Built as HANDOFFS § Chapter 2 and DECISIONS 151 have them: seen the whole way on `L.SPECIMEN.travel`. The group
brief's "two straight 90 px moves, unseen between" is the earlier call 59. Their largest step in 1/60 s is 64.5 px
("+7"), 42.1 ("-2") and 94.5 ("-1"): `clip-60-travel1.mp4` to `3`, and `dense/` frame by frame.

## Proof (all in this folder)

- `PROBE.md` (75 of 75): both handoff frames, band 1 and the hosts landed, F-two landed (1.06, -42.8, -28.6; band
  1's first bead at (264.6, 346.4); the question and its ring frame-fixed), the push's least movement in any 0.5 s
  (2.34 px at the frame's corner), the layers parting (mid-push far 1.0000, mid 1.0300, near 1.0750), back on F0, the three pairs and numbers at their places, each number seen on every
  frame of its move, the thirteen numbers' order.
- `clip-60fps.mp4` (whole, 60 fps, sound); `clip-30fps.mp4` and its parts `clip-30fps-part1.mp4` (0 to 27.4 s) and
  `-part2.mp4`; `clip-60-shrink`, `-push`, `-pull`, `-leap`, `-travel1`, `-travel2`, `-travel3.mp4`;
  `measure-*/summary.md` for each. Holds: 3.4 s in 54.4 s (1.9 s per 30 s), the longest 0.4 s (scene 33.5 s, as he
  says "to G.").
- `clip-still-<t>.png`, `sheet-clip-a.jpg` to `-c.jpg` (the hosts on their frames; 25.50 and 26.30 are F-two
  landed); `still-<t>.png`, `sheet-stills-a.jpg`, `-b.jpg` (snapshots: 0.00 the first frame, 54.37 the last).
- `dense/`: every frame of the three travels. `CLEARANCE.md`, `check-a.log` (contrast and layout at 7.5, 16, 33.5,
  43.6 and 54.2 s: 88 of 88, 0 issues).

## To run again

```bash
bash lab/s05-shape/render-b.sh s06-far && bash lab/s05-shape/cut-b.sh s06-far
$S/bin/heavy node lab/s05-shape/probe.mjs
$S/bin/heavy node tools/clearance.mjs s06-far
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

### S6's calls
- 111, the panel: the specimen's rows at 100 % from their fade-in on (probe: the least, every 0.25 s from 6b to the cut,
  1.0). The question large in the specimen's middle: Instrument Serif italic 72, "How many" / "big jumps?", centred on
  x 1430, baselines 340 and 422, its ring timer centred under it at (1430, 473), so the block (288 to 492.5) is centred
  on the rows' middle (390). One `data-own` block in `hud`, frame-fixed. On "One." it switches in place (`L.swap`'s
  12 px slides; nothing stands within 12 px: LEAD-ANSWERS 100 is met) to "One" / "big jump" on the same baselines, in
  its own float layer, which leaves up fast as before. Board: 15.8 px from the second line's descenders to the ring;
  nothing else in the specimen from 122.50 to 140.41. Contrast 12.2:1 (F0), 12.4:1 (F-two), the answer 13.0:1.
  `fix/panel/` (12.4, 17.0, 20.0, 25.0, 27.0, 27.8, 28.5, 30.0), `fix/sheet-panel.jpg`, `clip-60-panel.mp4`.
- 114, the card: the line and its beads at 10 %, the rows at 25 % (probe 0.10, 0.25), back as the chart shrinks.
  `fix/card/`, `fix/sheet-card.jpg`.
- 115, the push: to F-two = 1.12 about world (665, 429.5), the bands' centre (`F_TWO`, passed with `{ slow: true }`, so
  far still and near 2.5 times, no light change, as the kit's 6 % push was). The world under the frame's four corners
  travels 95, 159, 112 and 170 px over the 8 s: on average 11.9, 19.9, 14.0 and 21.2 px a second, at the top 12.3,
  20.7, 14.5 and 22.0; under 8 px a second only in the push's first and last 0.18, 0.13, 0.17 and 0.12 s
  (`L.steady`'s ramps). At F-two band 1's first bead at (245.0, 344.7), its last at (1051.4, 168.3). The syllables'
  type layer is now rastered at 1.12 (S7's too, so the cut is unchanged). `clip-60-push.mp4`, `clip-60-pull.mp4`.
- 116, "-1": 0.8 s on the kit's route (largest step 71.9 px in 1/60 s, was 94.5); the last six land 0.05 s behind it
  (156.25 film), 0.41 s before "step". `fix/minus1/` (45.2 to 46.1 every 0.05 s), `fix/sheet-minus1.png`,
  `clip-60-travel3.mp4`.
- 116, the E copy: both copies of a pair are drawn in a group under band 2 (`specimen-copies`, the specimen's alpha on
  it), so the copies of "I won-der" pass under band 2's beads and line; the E copy goes under bead 4 at 42.10 to 42.13.
  `fix/ecopy/` (42.0 to 42.2 every 1/60 s), `fix/sheet-ecopy.png`.

### Measure (60 fps, whole): 3.4 s of holds (1.9 s per 30 s), longest 0.4 s, before; now 3.3 s (1.8 s per 30 s), longest 0.4 s
30 fps: 4.0 s (2.2), longest 0.4, before; 3.4 s (1.9), longest 0.4, now. The push window (17.2 to 25.7) 0.1 s, as before
(measure.py already saw the 6 % push move: the 8 px a second floor is the board's); the panel window (12.0 to 17.5)
0.6 s; the pull's window, now 27.2 to 30.4, 0.1 s (the answer standing before it leaves). Every hold that remains, 0.1 s unless given: 0.00 (the cut), 4.20 (Tavi
"notes?"), 6.20 and 6.40 (Merc "two notes"), 7.00 ("an"), 9.40 (0.2 s, "semitones:"), 10.50 (0.2 s, "semitones:"),
13.20 and 13.40 ("tune's"), 13.70 ("first"), 15.00 (0.2 s, "lines."), 17.10 and 17.30 (the 0.35 s gap before
`lines-c`), 29.60 ("the"), 33.50 (0.4 s, "G.", before `fifth`), 34.10 (the gap after `b12`), 35.30 (`fifth`, between
its notes), 38.00 ("down"), 39.00 ("tone."), 40.00 and 41.00 (`tone`), 48.40 ("letter:"), 49.20 ("tune,"), 50.30
("semitone"), 52.90 ("is"), 53.90 (0.2 s) and 54.20 (the gap before the cut).
