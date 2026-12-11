# Storyboard round 02 (verification), Lesson 6: critic report

Saved by the lead from the critic's returned text (the critic could not write files), 21 November
2026. Its scratch work is in `work/` beside this file.

**Verdict: ONE MORE PASS.** This means an editing pass by the builder, not a third reading. Nothing structural is wrong, but nine point changes belong on the board before anyone builds from it.

I did not write the report file (this harness bars report files). This text is the whole report for `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/storyboard-02/REPORT.md`. It runs past a verification report's usual length because the brief asks for everything.

Nothing is rendered. The brief carried no builder opinions. The board carries its own "what changed" table and "recommended" notes; I tested them and did not trust them. I did not read DECISIONS, LEAD-ANSWERS or any other review folder.

What holds, by my own check:
- Every word-keyed time matches `tools/board-cues.json` (274 quoted word-and-time pairs through my own parser). Scene lengths sum to 530.64 s.
- Every framing and chart place recomputes: P0, P1, the bands, P7, P8, the miniatures, P5a to P5c, the guide, the recap chart, the column and the end card.
- Lesson 5's render at 542.5 s puts its seven beads within 0.5 px of frame 0's places.
- Every on-screen string is in FACTS. The thirteen numbers, the tally, the letters for each start, both ladders and the board's rows are right.
- Both board scripts pass as written: 58 stills, 192 landings, 0 failures. That result rests on guessed type widths (item 1).

## Previous report, item by item

1. Cold open's answer (36.98 to 39.90): **FIXED.** Complete from 37.79, for 2.1 s.
2. Size of the evidence: **FIXED** for strips, ladders and the counter. The anchor board is still 36 px (item 5).
3. 8i (268.93 to 276.99): **FIXED.** One chart, one shrink; rows land at 271.54 and 273.52.
4. 9b to 9e (296.40 to 315.92): **PARTLY.** The band is 83 % wide but still 39 % high, with 230 px empty above and 265 below for 19.5 s. The reason given for 1.15x is wrong: Tavi's keep-out starts at y 666 and the band ends at y 575. At 1.25x the gain is only 30 px, so accept it.
5. 9l to 9m: **FIXED.** The fifth's pair lands at 344.15 in the quiet; the label stands 345.50 to 347.90.
6. Type in flight: **FIXED** as collisions. By hand, each route clears everything by 12 px on the board's widths. The flight itself is item 4.
7. 6i: **PARTLY.** `b15` is clean; the pile-up moved to 155.37 to 156.66 (item 4).
8. 4a: **FIXED.**
9. 3a to 3c: **FIXED.** All seven beads are in frame at 1.5x; the labels leave at 53.20.
10. Recap: **FIXED.** 68 % by 82 %; the answer lands on "No:" (478.42).
11. Tease: **FIXED.** The hook holds to 524.14.
12. Frame 0: **FIXED.**
13. The 12 px rule: **PARTLY.** Every named case is moved. The check itself is item 1.
14. 7l: **FIXED.** The line rests 0.5 s on E.
15. Practise card order: **FIXED.**
16. The turn's left column: **FIXED.**
17. 11j's label: **FIXED.**
18. Chapter 2's holes: **FIXED**, with a side effect at 6b (small ones).

Small ones: all **FIXED** but one. The end card's clear zone still holds the floor line (**STILL PRESENT**, stated on the board; Lesson 5's end card does the same).

## Shots as read

- **S1 (0.00 to 40.70):** wide two-shot on the figure; a real push to 1.2x at 12.20; static through the lift; a pass through the first bead at 39.90.
- **S2:** full-frame type, slow zoom out.
- **S3:** MS at 1.5x pulling out to WS over 7.8 s, no hosts until 52.39.
- **S4 to S9 (53.77 to 353.64):** one static WS at F0, with two 6 % pushes and returns (127.56, 246.51).
- **S10 to S11:** static two-column WS, a push to 1.2x at 382.50, then static for 58 s.
- **S12 to S14:** matched cut to F0, static, then a 3 % push.

This agrees with the board. Ten layout changes are object scales with the room still: 5c, 6b, 7b, 8b, 8i, 9b, 9f, 9n, 10b, 12a.

## Before the build, most severe first

1. **The clearance check runs on guessed widths, and the real fonts are in `assets/fonts/`** (whole film).
   - With FreeType advances in place of 0.5 and 0.4 em, 24 of the board's 58 stills fail its own check. Single capitals at 48 px are 28 to 37 px wide (the script assumes 24); lowercase Outfit runs 9 to 15 % narrower than guessed.
   - Nine pairs are under 11 px:
     - 7d (178.36, `q-slide`): "Which changes?" ends 2.4 px from its ring timer.
     - 10b to 11j (358 to 442): the guide's "mi" and "fa" are 6.9 px apart at F0 and 8.3 px after the push.
     - 9c, 9l (302.24, 337.92): ladder G to its count 8.1 px, D to its count 8.8 px. At a 44 px pitch the outer counts start at x 118, so the ruler must move to about x 304.
     - 12k (508.65): Leap card eyebrow to title 9.2 px, line to address 10.1 px.
     - 8k (287.00): "THE BETTER IDEA" is 10.7 px over its sentence.
     - 8g (256.10): the kind line is 10.8 px under the pill.
     - 10f (374.94): "at about speaking volume" is 10.9 px over the stop line.
   - About ten more sit between 11 and 12 px.
   - Counted pulses are in no still. At their peaks:
     - 7h (200.26, "A."): bead 1 and its letter both scale 1.2 and come 1.4 px apart.
     - 10d (370.37, "doh"): "fa" grows 1.8 px into "mi".
     - 7j (207.25): the low beads come 8.2 px from the letters.
     - 4c (61.14): "D" comes 8.8 px from the house.
     - 8c (235.05): the rings come 7 to 11 px from the first mark.
   - Why it matters: this is the series' standing rule, and HANDOFFS calls its unmarked numbers fixed.
   - Fix: put measured advances and ink heights into `board_lib.py` (PIL reads the four files), add each pulse's peak as a still, re-run, and move what fails. Pulse a bead or its label, never both.

2. **7k to 7l (214.24 to 224.21; `o8`, `b19`): the chip "Do-re-mi" labels the wrong row.**
   - It is centred y 789, level with the gap numbers (baseline 806). The names row it switches on is at baseline 756.
   - A muted viewer reads the lit chip as the numbers' name.
   - Fix: one two-part switch sharing an edge, "Letters" centred y 689 and "Do-re-mi" centred y 741. Nothing stands level with the numbers.

3. **9f (315.92 to 316.40; `b29`, "tune"): the board opens on pixels the chart has not left.**
   - The panel (y 535 to 787) opens as the 80 px rise starts. The C row's two beads (y 535 to 581), the ruler's foot and the ladder's "C" (y 540 to 575) are inside the panel's box until 316.35.
   - Fix: rise from "By" (315.56 to 316.36) and open the board 316.05 to 316.40. Row 1 stays on "know."

4. **6h (155.37 to 156.66; `semitone` into `b15`): eleven numbers and a chip in 1.3 s, and a flight that is a jump.**
   - Four numbers land at 155.40, "-1" flies 155.60 to 156.20, six land at 156.25, the chip "step" at 156.66. This passes the 0.4 s rule only because a flight is not counted as a landing.
   - "-1" covers 1,228 px round two right angles in 0.6 s: 34 px a frame on average, about 68 at its peak.
   - HANDOFFS' fallback of 0.8 s lands it at 156.40, after the six neighbours meant to land behind it.
   - Fix: land strip 1's four as `b14` ends (154.32), fly "-1" under the second note (155.40 to 156.00), land the six at 156.05. That keeps the brief's order.
   - Fly each number in a straight line, fading out by 35 % of the way and in from 65 %. Nothing visible then crosses type, and the dog-leg goes.

5. **9f to 9n (316.40 to 353.64; `b29` to `octave`): the anchor board is 36 px.**
   - Its three rows are objective 4's content. With real widths, 352 px of the panel's right end is empty.
   - Fix: 48 px on the same baselines (631, 695, 759). The longest row then ends at x 1405, and rows stand 22 px apart.

6. **6i (163.21; `b15`, "a leap"): the chip "leap" sits on the wrong move.**
   - It is at x 300 to 388, y 230 to 282, stacked over "same" above the first repeat. The leap's line is 96 px to its right.
   - Fix: place it in the leap's crook, x 500 to 588, centred y 300.

7. **7b (167.85 and 167.90; `o7`): thirteen labels 0.05 s apart.**
   - The six numbers come back as the chart lands; the seven letters land on "six" in the strip above.
   - Fix: land the letters on "Does" (169.12).

8. **Exits and times the board never gives.** A builder will guess each one.
   - 8i (268.93): the tune's own six numbers never leave. The chart then shrinks to 0.396, where they would be 19 px.
   - S13 (515.44): the kicker "NEXT TIME" has no exit. The lockup lands on its pixels at 524.59.
   - 6i (162.12): no time is given for the specimen's change from the F to E pair to the C to G pair.
   - 10b: no time is given for the guide's six names.
   - 11e: the underline under "get help" and "straight away." is at 411.20. At 79 px a second the reading mark reaches those lines at 412.22 and 412.79.
   - No ring timer's exit is stated but the cold open's.

9. **BRIEF and SCRIPT-DRAFT contradict FACTS 96.**
   - BRIEF (Intent, Practice link) and SCRIPT-DRAFT (s12 and s14 notes) still ask for the first-visit line.
   - Both also give the guide ten rows. The board's thirteen are right but are not listed under "What the picture does not do".
   - Fix both documents, or a builder will put the line back.

## Small ones (a component still settles each)

- 6b (112.50 to 113.40): band 2's and the specimen's rows fade in under the shrinking chart, which at 113.10 still spans x 247 to 1378, y 78 to 546. Fade them in 113.10 to 113.70.
- 9c (299.25): the ladder's right column (x 243 to 281) straddles the rows' left edge (x 258), and D and F stand on no row. Draw the rows from x 120.
- 9c (299.25): the ruler's foot is tied to bead 1, though the leap starts on bead 2.
- 9n (348.40 to 353.64): A3's bead ends 10 px over the board's top edge, and its lit halo crosses it by 2 px. The rows' left 60 % is empty for 5 s.
- 12c (456.20 to 458.37): "What stayed the same?" stands 2.2 s over an empty chart.
- 10b (356.00 to 358.45): "Your turn." lands across the old rows' left edge, and the rows then slide out from under it.
- 11j (440.31 to 441.80): the chip "transpose" stands 1.3 s. Fade the turn's marks 442.10 to 442.40.
- 8k (290.95): "any note" is two 8 px beads growing to 9.5. A muted viewer sees nothing.
- 8k: the mix-up card's rows are 170, 140, 60 and 148 px apart.
- 12h to 12k: the cards' gutters are 30 px across and 14 px down.
- Ring timers placed from guessed widths float: 67 px from the recall's question and 94 px from "wider or narrower than a fifth?".
- The full-size doctor lines split "an / ear". With measured widths they re-break into seven lines.

## Words and pauses (not the picture's)

- There is 0.35 s between `semitone` and `b15`, which is why item 4 exists. 0.8 s would let the ten numbers land in the clear.
- There is 0.8 s between `b49` and `b50`. 33 unvoiced words land in 1.5 s (496.30 to 497.80) and the voice moves to the next card.
- `b29` still says a fifth "opens" a tune that opens on a repeat.
- `o14` still ends 0.4 s before the sting.

## Needs a person

- A phone test of the 48 px strips and the 30 px ink-2 syllables and conditions.
- Whether the lift's shadow reads as "off the chart", and gold against chrome and lit blue.
- Whether ten object scales read as zooms beside three real pushes, and whether a 6 % push over 8 s reads as a push at all.
- The off-screen ask in 4a; the 39 % band in 9c to 9e; two beads on a 1299 px field in 12c.
- The swap by ear; 4.8 s off one note; the coach's lines; sound.
- The voiced clock: re-sweep every pair at 0.45 s or less.

Scratch work is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/storyboard-02/work/`:
- `realfonts.py` and `realfonts.txt` (the board's stills on real metrics)
- `fontm.py`, `widths.py`
- `mine.py` (transitions and pulses)
- `wordcheck.py`, `cues.txt`
- `l5beads.py` and the Lesson 5 frames in `l5/`

**ONE MORE PASS**
