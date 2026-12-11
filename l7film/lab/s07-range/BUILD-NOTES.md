# s07-range: build notes

Scene 167.195 to 192.025 (24.830 s). STORYBOARD 7a to 7d. Kit: L.rangeChart (its column), L.rangeBracket and
L.RANGE.drift, L.chapterCard, L.key, L.workbench, L.label (float), L.chip. Hosts at Small, 240 (PASSES s07).
F0 throughout; world type layer at max 1.

## Anchors (scene time = film - 167.195)
- 7a: card 03 `tIn = at('act3') - 0.10` (167.245), `tOut = at('o8') - 0.48` (168.565); the grown panel hides whole
  and the key dims (names and summary hidden) from 167.245 (0.2 s).
- 7b: from `at('o8')` (169.045) the strokes fade (0.3 s), the field closes right to left (1.0 s power2.inOut), the
  chart comes up (0.3 s), the key leaves from hidden; the column to P3 from `at('o8') + 0.2` (1.2 s power2.inOut);
  top line and outline light once on `word('o8','reach')`.
- 7c: label on `word('b16','range')` (parts at ink-2 after "range: "); `word('b16','lowest')` the foot line, the
  first bead, "lowest note" lit; `word('b16','highest')` the top line, "to highest", the bracket (1.2 s); "2
  octaves..." on `word('b16','Two')`; halves on `word('b16','octaves')` and 0.25 s after; the stir from
  `word('b16','voices') - 0.195` (178.52, 0.88 s, 6 px outward).
- 7d: labels up fast on `word('b17',0)`; chip "range" 0.32 s after it (180.45); drift and chip "illustration" on
  `word('b17','move')` (kit drift, settle at +9.6 s = 190.79); study label on `word('b17','recordings')`; foot ticks
  on `word('b17','lowest')`, top ticks on `word('b17','highest')`; "varied..." on `word('b17','varied')`.

## Built locally (the kit might offer these)
- **Card ink crossing** (as S6): card 03's ink box from `L.measure` at the card's fit and breath; the column lines,
  outline, band edges, hatch and the field lines crossing it stand at 0 under the card and come back with the chart
  at 169.05; the three strokes cross it and never come back (they fade out).
- **The column outline's light** on "reach?": its two sides drawn again in ink 60 %, 1.5 px on screen, lit once.
- **The first bead before the bracket**: `L.rangeBracket` shows its foot bead only once the bracket starts to draw
  (174.20), so the bead that lands on "lowest" (173.23) is the kit's own bead (`L.bead`, r 8, chrome, halo hidden)
  at (962, 727), handed over to the kit's when that is at full (draw 0.1).
- **The bracket's two halves lit in turn**: two ink lines over its halves, lit once each.
- **The ends' stir**: a drift object of the kit's shape before the drift starts (top -6 px, foot +6 px, L.env).
- **The ghost ticks lit** (7d): the kit's tick alpha (set afresh each frame) raised up to x2.6 and its stroke mixed
  to ink, once.

## Labels
All by alpha alone (0.2 s linear); the two labels leave up fast (float layers).

## Holds
176.4 to 178.5 ("is a guide, not a rule:") holds about 1.6 s inside speech after the halves' light: an open
question in the hand-back.

## Fix pass 01 (critic B-01; LEAD-ANSWERS 147 and 151)
Written (clock-lint silent); proofs in `$S/tmp/l7-fixB01/scenes.log`. Backups: `$S/tmp/l7-fixB01/scenes-old/`.
- 1: the drift's new schedule comes from range.js (five same-way visits, two parting; the foot 0.5 s behind; home by
  190.54, ticks settled by 191.90). The last frame is unchanged (compared with the old still).
- 3 and 147: the column's lines lit foot to top on "voice" (0.4 s) and "runs" (0.8 s); r1's parts on "lowest",
  "note", "to", "highest"; r2's on "guide,", "not a", "rule", and the upper bracket half lit on "guide," (147); r2
  pulses on "differ."; the chip "range" pulses as it lands; the ghost ticks light on "semitones." and "varied by
  several semitones" pulses (done by 191.44, before the cut).
- The open question S6 leaves is set in the same parts here (all lit), so the S6 to S7 cut is the same text.

## Fix pass 02 (critic B-02; LEAD-ANSWERS 158)
State: done and proved, 4 December 05:02 (scratch and logs: `$S/tmp/l7-fixB02/`, backups in `old/`).
- Proof: the critic's `work/holds.py` on the new draft (with the voice): runs of 0.4 s or more inside a line 0.0 s
  (critic: 5.0 s), masked holds 1.1 s (critic: 6.1 s); measure.py 0.1 s (0.1 per 30 s), longest 0.1 s. The lights
  over what they light: the column's sides 8.2 to 11.1 levels on average, the bracket 6.8 to 7.7. Card 03:
  `../s06-sounds/cards-02-03.jpg`. Clearance 0 failures (least 12.8 px). Contrast 31 of 31. Seek order 0 px at
  "0.15,0.05,0", "5.5,3.8,1", "24.505,24,20", "24.8167,20,22.5". The last frame (`still-24.82.png`): 0 px differ
  from the one before this pass (HANDOFFS' B-to-C cut).
- Card 03 (158, item 1): from the cut (167.195) the grown panel, the key's names and summary, and what crosses the card's
  ink hide linearly over 0.1 s; the card's alpha starts at 167.345 (the cut + 0.15); the key's entries dim from 167.345.
- The strokes: none in S7 (they went to 0 under S6's grown workbench, 158 item 6); 7b's "the strokes fade" is gone.
- Holds (158, item 2): `barLight` (a 90 px band, ink halo 12 px under a 3 px core) at a constant pace: up the column's
  two sides over "voice ... Your" (170.49 to 171.63), down them from 172.20 as "lowest" lands (173.23); up the bracket
  over "Two octaves is a" (175.47 to 176.63), down it over "guide, not a rule:" (to 178.29), and down it after
  "semitones." (191.44, 0.35 s; gone by 191.99, so the last frame is unchanged). The sweeps on "voice" and "runs" are
  replaced.
- The stack's gaps: left as they are (LEAD-ANSWERS 160).
