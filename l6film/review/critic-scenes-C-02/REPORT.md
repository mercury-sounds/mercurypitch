# Critic, scenes C, round 02 (verification): s08-swap, s09-names

**Verdict: ONE MORE PASS.** The counting, the swap, 9m and the keys are fixed. The cuts are clean and the facts check out. Four measured failures are left, and each has a mechanical fix: the frame goes empty after the chapter 5 card, the holds are still twice the budget, the dimmed evidence under `compare` falls below AA contrast, and one gap on the card is uneven. No caller opinions were given to me. S9's source (04:22) is newer than its clip (04:12). My stills from the current source match the clip at 23.40, 53.60 and 56.00.

## Previous items
1. Counted rows as slabs (9d, 9l, 9m, 9n): **FIXED.** Each row lights as its own cell: cells measure 54 to 72, the gaps between them 34 to 43, the ground 15 to 21. In 9m both pairs are drawn the same way.
2. 8f push without parallax: **FIXED by naming.** The board now calls it a zoom. The room's lines stay within 1 px from 246.5 to 255.1, so it reads as a zoom. 8h does show depth: the room scales about 1.07 while the chart scales 1.3. The labels dim during `compare`: **FIXED**, but the dimming created new problem 3.
3. One framing and empty frame: **PARTLY.** 9m now fills 82 % of the width and 8h pushes in. 9c's empty band has moved from the bottom to the top (y 120 to 345). S8 holds one framing for 38 s (226.6 to 264.6) and S9 for 46 s (296.4 to 342.6).
4. Holds over budget: **STILL PRESENT.** S8 has 1.9 s of frozen screen per 30 s, S9 has 2.1 s (it was 2.3). The longest hold is 0.3 s.
5. The swap never seen: **FIXED** (237.85 to 238.45; it lands at 238.44).
6. 9m placement: **FIXED.** "a tone wider" now stands right of "P5 · 7", and a single level line replaces the double one.
7. Uneven card rows: **PARTLY.** The gaps run 43, 43, 57 and 43 px (see problem 4).
8. Keys read as tiles: **FIXED.** The keys are butted, and the black keys come in a two and a three.
- Small ones from round 01:
  - The counts are now in ink-2: **FIXED**.
  - The board's figures now read as intervals: **FIXED**.
  - The underlines now have whole dashes, 13/9/12/9/13 px: **FIXED**.
  - The empty frame at 226.46: **FIXED**.
  - Determinism: **PARTLY.** 23.40 is now identical in both seek orders. 56.00 still differs in 6 px at y 1078 to 1079, by up to 4 levels.

## Shots as read
- **S8**
  - 224.21: chapter card.
  - 226.6: wide shot of the chart, static.
  - 246.5 to 255.1: slow 8 % zoom; 255.15 to 255.95: pull back.
  - 264.6 to 268.6: push in with parallax, 1.3x, onto the gap row; it returns by 269.23.
  - 269.27: the lift, then the shrink into the miniature, an object carry.
  - Then the card builds.
- **S9**
  - 292.83: chapter card.
  - 295.6: the miniature grows into the band.
  - 315.56: the band rises and the board opens.
  - 342.60 to 343.30: object zoom, 1.5x.
  - 347.90: the band shrinks to P5c for the octave.
- **The cuts:** S7 to S8 and S8 to S9 differ only in the hosts. S9's last frame matches HANDOFFS for the S9 to S10 cut.

## Problems, ranked
1. **S9, 295.10 to 295.55: nearly empty frame.** The card has gone, and the miniatures and keys sit at 10 %, so the viewer sees only the hosts. S8 had the same gap and it was fixed there; S9 was not.
   - Fix: bring miniature 1 up from dim, linearly, from 294.70 under the card's exit, as S8 does from 226.08.
2. **Holds, both scenes.** The frozen spans are scattered, 0.1 to 0.3 s each; examples are 236.81, 278.31, 281.01 and 290.01.
   - Fix: make the hosts' idle (breath, blink) change pixels every 0.1 s, or give the room a slow composited drift.
3. **8f, 246.81 to 255.15: dimmed evidence below AA for 8.6 s.** The labels measure 3.7 to 3.8:1, and the swap's "+2" and "+7", which are the thing being compared, measure 2.8:1.
   - Fix: dim the labels to about 60 % so they reach 4.5:1 or more, and keep the two numbers at ink-2.
4. **Card, 277.31 to 292.83: one uneven gap.** When row 3's underline leaves, the gap from row 3 to row 4 is 57 px; the others are 43 px.
   - Fix: set rows 4 and 5 and the keys 14 px higher. The underline still clears row 4 while it stands.
5. **8g, 255.2 to 264.0: two blocks read as one row.** "every up and down the same" ends at x 758, and the "Yes" pill starts at x 798 at the same height.
   - Fix: move the predict block, with its check and kind line, about 60 px right.

## Small ones
- 238.28 to 238.33: the two travelling numbers overprint on baseline 808 ("+7+2").
  - Fix: route one of them 24 px lower.
- 334.06 to 341.24: the waiting row's figure shows one bead, which reads as a bullet.
  - Fix: draw both beads, empty.
- 348.10 to 348.45: the rows stand empty before the octave draws.
- 8h at F-gap: the top label's cap stands at y 45, inside the 54 px action-safe margin.

## Measured
- The new landings fall on the board's cue times.
- The 0.2 s cell fades are linear.
- Ink-2 text measures 8.5 to 8.8:1.
- Voice-only loudness: −21.0 and −21.4 LUFS, true peak −1.5 dBTP.
- Single-frame events touch 0.03 to 0.09 % of pixels.

## Needs a person
- No sung sounds exist yet. Someone needs to check the cell counts against the notes' onsets, and that "a tone wider" can be heard.
- How the 8h push reads on a phone.
- The final mix.

My work, 22 MB, is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-C-02/work/`:
- `m08/` and `m09/`: the measurements.
- `detA/` and `detB/`: the stills for the determinism check, rendered from a private root in `root/`.
- `f/`: the crops.

I wrote nothing else in P.

**ONE MORE PASS**
