## Lesson 7, scene group B (s05 to s07), component round 01: ONE MORE PASS (component verdict: REVISE)

The board says the workbench panel never stands empty and that the drift shows a range that moves. On the pixels, neither is true. There are also long still stretches inside speech. The cuts, the timing and the type are sound.

I did not write `REPORT.md`, because this harness does not allow report files. Please save this text to `l7film/review/critic-scenes-B-01/REPORT.md`. My scratch work is in `l7film/review/critic-scenes-B-01/work/` (66 MB). I did not read the composition source or the builder's notes. The caller gave no opinions to ignore.

### Shots as read
- **S5, 73.17 to 74.79:** wide shot (WS), eye level, static camera. The chart opens beside the folds as an object move. The cut from S4 cannot be seen.
- **S5, 74.8 to 80.15:** the folds' stretch and the note's glide move as one matched motion. Then the chip lands and the head parks.
- **S5, 80.45 to 86.45:** a uniform 6 % slow zoom (no parallax, so it reads as a zoom, as boarded) while the line sweeps.
- **S5, 86.75 to 87.95:** the pull reads as a zoom-out, because the room's parallax cannot be seen.
- **S5, 88.3 to 105.87:** static. The marks, the care card and the stanza build. Plain cut.
- **S6, 105.9 to 118.7:** chapter card, then a static WS with the key, the small panel and the pills.
- **S6, 119 to 125:** a 10 % slow zoom (reads as a zoom).
- **S6, 126.7 to 136 and 149 to 167.2:** the panel grows into a medium-shot insert over the dimmed chart. Its content switches in place.
- **S6, 142.3:** the pull reads as a zoom-out again.
- **S7:** chapter card. The field collapses and the column grows. Then a medium shot of the column, static, with the drift. Plain cut.
- **Differences from the board:** the pulls read as zooms, and 6g reads as an empty box.

### Problems, ranked
1. **S7 7d, 181.19 to 190.79, bracket at x 962 (provisional value: fails).** In 6 of 8 visits the two ends move as mirror images, measured: (94, 752), (145, 701), (69, 777), (170, 676), (94, 752). The bracket inflates and deflates about a fixed middle, so it reads as breathing, not as a range that moves. The ghost ticks form a symmetric ladder of 1 and 2 semitones each side, which reads as a ruler or error bars.
   - **Fix:** in at least 3 visits, move both ends the same way, and run the foot's schedule about 0.5 s apart from the top's.
2. **S6 6g, 126.75 to 128.4.** The panel grows empty: it is blank from 126.75 to 127.57, then fragments of the drawing until about 128.9. This breaks Build checks: "the panel never stands empty".
   - **Fix:** start drawing the side view with the grow, outline first, so it is recognisable by 127.5.
3. **Holds inside speech.** I masked the hosts and counted frames with no visible change. The method misses slow fades, so the counts are conservative.
   - S5 has 11 stretches of 0.4 s or more; the longest are 103.94 to 105.52 (1.58 s) and 95.47 to 96.87.
   - S6 has 22; the longest are 108.43 to 110.69 (2.26 s, all of o5), 132.23 to 134.13 and 162.37 to 164.06.
   - S7 has 7; the longest is 172.09 to 173.26.
   - On the whole frame, `measure.py` gives S6 1.4 s and S7 2.2 s of holds per 30 s, over the bar of about 1 s.
   - **Fix:** key lights to the nouns as they are said: "trills" 108.33 and "ng" 109.63 on the key; "touches" and "palate" on the side view; the ends on "never" 95.69; the stanza on "volume" and "easy".
4. **5d, "turns round here" (x 1144, baseline 234).** It stands in the hatched end, on a bare 2 px stalk. On mute, "here" points at the ends, the opposite of "inside the lit middle".
   - **Fix:** set it inside the band at about x 1200, baseline 290, which is 12 px under the band's edge and 23 px over the falling line, with no plate. Give the stalk 10 px end ticks.
5. **The plates (provisional value: fail).** They are hard-edged dark rectangles. The hatch stops dead at their edge, and they turn into dark slabs while the ends light (97.2 to 97.9). The hatch reads as cut, not as passing behind.
   - **Fix:** feather the plate's edge by 6 to 8 px.
6. **Determinism, S6 29.80.** Rendered directly and after 25, the frame differs by 2,124 px (largest 46; at 30.30 the largest is 81) with an identical DOM. The raster of "the ends" and "middle" shifts 0.37 px vertically. A chunked render could make these 48 px words twitch at a join.
   - **Fix:** hide and show the words through `L.show`, re-lay `L.typeLayer` when they show, then re-run `seek-order "29.8,25"`.
   - The other 9 cases differ by 0 px.
7. **6j, the back-of-mouth arrows (x 1047, y 355 to 405 and 565 to 610).** They sit about 70 px from the gap between tongue and palate: one in the skull, one in the neck. They read as "squeeze the head".
   - **Fix:** put both tips within 15 px of the gap.
8. **F-listen, 119 to 142.** The band's lower edge (y about 529) runs 5 px under the small panel's top (y 524), a tangency.
   - **Fix:** lower the panel to y 541 or more, or break the edge 12 px clear of the panel.
9. **S6, 135.96 to 149.** The small panel's right half (about 55 %) stands empty for 13 s. The nose arrow, inside a drawing about 140 px tall, is barely visible.
   - **Fix:** centre the side view in the panel, or narrow the panel while it holds one drawing.
10. **Minor:**
    - Merc's ride is +6° on the rise and −3.6° on the fall. It reads at 1080p but will be lost on a phone.
    - The siren zoom moves the field's edge about 9 px a second: correct, but barely visible.
    - The field stands empty for 3.3 s before the siren (77.5 to 80.4).

### What passed
- **A-to-B cut:** carried objects are within 1 px. The folds' shimmer keeps its rate (about 27 Hz) and its phase: S4's next peak is predicted at 73.169 and S5's first is at 73.170, with the same amplitude.
- **The other cuts:** S5 to S6 differs by 0 px of 16 levels or more, S6 to S7 by 1 px, S7 to S8 by 3 px. The B-to-C frame matches HANDOFFS: both beads home, eight ticks.
- **Landings:** 75 checked, each 0.005 to 0.065 s after its keyed word.
- **Type:** the world type stays sharp through both zooms, and "the ends" stays inside the margin at x 123 to 125.
- **Claims:** every claim traces to FACTS.
- **Provisional values that pass:**
  - The three strokes separate at a phone's 1170 physical pixels and merge into one ribbon at 390. Keep 10 %.
  - 6k's "?" reads as a centred card, not an empty frame.
- **Hosts:** the breath-in, the buzz mouth, the "ng" mouth and the eye lines are as boarded.
- **Single-frame events:** all 6 fall inside the hosts' boxes.

### Numbers I relied on
- Integrated loudness: S5 −19.9 LUFS, S6 −20.5, S7 −19.9 (scratch voice only).
- Frozen screen with the hosts masked: S5 10.2 s of 32.7 s, S6 22.3 of 61.3, S7 6.9 of 24.8.

### Left for a person
- Sound: only the scratch voice exists.
- Merc's ride, the hatch and the ghost ticks on a real phone.
- Whether 2.3 s of still diagram under o5 reads as calm or dead.

ONE MORE PASS
