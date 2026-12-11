# Critic, component round 01, group E (s12-recap, s13-next, s14-end)

**Verdict: REVISE.** The cuts, 12e, the four-dot carry and the end card all pass. One kit-level light bug, two dips to a near-empty frame, one small card left floating for 11 s and a determinism failure need one more pass. The brief contained no builder opinions.

I compared S11's last frame, rendered by me from the current file (changed 07:11), at 110.46 with S12 at 0.00 and 0.0067. Type differed by at most 5 levels and lines by 12. All 25 rows were identical (y 120 to 638). Hosts were hidden in that comparison.

## Shots as read
- **12a, 451.36:** matched cut, wide shot, locked off. The lines slide left and settle.
- **12b to 12d:** wide shot with a question over a chart. The slice is insert-sized (220×110) in an empty field for 12.6 s.
- **12e and 12f:** one centred box, which then splits apart. Both are object moves; the camera does not move.
- **12g:** empty floor; Merc hops twice.
- **12h:** the board calls this a medium wide shot. **It reads as a wide shot with a small card top right.** That is a finding.
- **12i to 12k:** two cards side by side, a 14 px drift, then the dots carry the cut.
- **13a and 13b:** thirds layout. The shrink and wipe keep their speed across the cut (10, 11, 13 px per frame).
- **14:** uniform 3 % zoom.

## Problems, ranked
1. **Every light that runs along a path wraps around and stops before it ends (kit level).**
   - It first appears at both ends of the line at once. After reaching the far end it re-enters from the start, sits frozen on the first fifth for about 0.1 s, then vanishes in 2 frames. A viewer sees the light jump back to the start.
   - Where:
     - the hill, 461.01 to 461.76 (on both ends at once at 461.01; stuck at x 577 to 754 from 461.64)
     - the bar's foot edge to 477.83, and its top edge 477.76 to 478.73
     - both brackets, 487.73 to 488.33
     - the practise card's rule, 506.26 to 507.79 and 514.76 to 515.49 (`measure.py` flags 515.49 as a pop)
     - the light along that rule, 519.04 to 519.71
     - the light round the card, stuck 505.79 to 505.93
   - Fix: give the light's dash a gap at least as long as the path plus the dash. Animate the offset so the dash enters before the start and leaves past the end. Fade it while it is still moving.
2. **12h, 490.69 to 501.25 (10.6 s): the rest card fills about 9 % of the frame**, and the left 54 % is empty. Fix: land the card large at centre-left, then move it to its top-right place as the practise card's panel draws at 501.25.
3. **Two dips to a near-empty frame**, against the series' 40 % rule.
   - 451.95 to 452.45: no pixel outside the hosts is brighter than luma 60. Content measures 305, against 3141 at the cut and 5192 at 453.67.
   - 530.20 to 530.85: content falls to 146, against 10,300 before and 1,488 at 532.15.
   - Fix: land "QUICK CHECK" at about 451.90, and keep the lines at 24 % until the column forms. Overlap the cards' fade with the grid coming in from 529.95.
4. **Determinism: the cards' frames depend on what was rendered before.** The page structure is identical in both renders, so the difference is in Chromium's drawing.
   - 529.26 rendered directly differs from 529.26 after 529.16 and 529.24: 64,103 px differ, maximum 63.
   - 530.16: 36,971 px differ.
   - In a multi-worker render, a worker that starts in 528.70 to 530.35 would make the cards' type shimmer for one frame.
   - Fix: give each card its own compositing layer from the scene's first frame.
   - Passes (0 px): 0.0067, 10.1 and 23.8 in s12; 0.3 and 12.5 in s13; 0.3 and 6.19 in s14.
5. **Provisional: the one 520 px bar is rejected.**
   - It is 520×486, almost square, so it reads as an empty panel, not a range.
   - The split reads as "split in two", not "two singers".
   - It fills about 12 % of the frame for 9.4 s.
   - Fix: draw it as two 200 px bars with the seam already drawn, so the parting reads as two singers stepping apart.
6. **Question 2 has no answer on screen.** On mute, the slice and its label give a fact but no verdict. Fix: land "not really: a song uses a slice" at baseline 750 on "Not" (469.76), as question 1 does.
7. **In the hook, "of 1 and 3?" reads "ofl and 3?"** In the serif italic, the 1 looks like an l. Fix: set the figures in Outfit, as the grid's numbers are.
8. **Small items.**
   - A light slides down the empty gap between the parted bars at 487.26 to 487.56; cut it.
   - The cards' rules outlive their type by about 3 frames (530.05 and 530.15).
   - The address underline trails the spoken word throughout and finishes 0.8 s after "test.".
   - The light on the title rule only goes from luma 202 to 236, which a phone will not show.
   - S12 holds one locked-off wide shot for 79 s; consider a push onto the column for 12d.

## Confirmed by measurement
- **12e:**
  - The strokes inside the bar's box are gone by 475.133 (99 lit pixels); the bar starts at 475.15.
  - The bar keeps 12 px from every stroke.
  - Lowest brightness is 6,375 against the bar's settled 6,507, so the frame never dips.
- **Four dots: provisional value confirmed.**
  - They move continuously across 530.545.
  - They never touch (closest gap about 5 px).
  - They land at x 234.5, 374.5, 514.5 and 654.5, y 449.5, at 531.32 (within 0.5 px), with a squash at 531.38.
- **Fades and holds:** the noticing line's fade is linear (451.67 to 451.85). No hold is longer than 0.2 s.
- **Clearance:** a copy of `clearance.mjs` run in my work folder reports 0 failures in all three scenes.
- **S14:**
  - The type's ink box is identical at 544.41 and 549.43.
  - The grid rides the zoom (x 1471 to 1724 becomes x 1485 to 1745).
  - The clear zone stays at luma 59 or below; the hosts' glow ends by x 1170.
  - The card stands complete for 5.03 s.
- **Facts:** every string on screen matches FACTS 27, 64, 68a, 113, 116 and 118. There is no first-visit line.

## Needs a person
- Timing against music, effects and the end chime: the drafts carry only the scratch voice.
- Whether the practise card's 30 px notes can be read on a phone. At a 390 px width they are about 6 px tall.
- Host gaze, beyond the arcs: I checked only that each speaker shows arcs.
- The 30 fps scratch host passes stutter in the 60 fps film. That is series-level, not this group's.

Evidence is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-E-01/work/`; the main files are `light-runs.txt`, `f/hill-light.png`, `f/e12-sheet.png`, `f/drift-cmp.png`, `f/leave-sheet.png` and `f/hook-digits.png`. I did not write `REPORT.md`: please save this text there.

**ONE MORE PASS**
