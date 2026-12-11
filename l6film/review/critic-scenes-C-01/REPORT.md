# Critic, scenes C, round 01 (s08-swap, s09-names)

**Verdict: REVISE, which means ONE MORE PASS.** The facts are right, the timing is right and both cuts are clean. Three things still fall short: the counting that chapter 5 rests on cannot be counted, signature 3's push shows no parallax, and both scenes hold one composition for 40 to 50 s.

## Shots as read
- **S8.** 224.21: chapter card. 226.46 to 246.51: wide shot of the chart at F0, still, with one object move (the settle). 246.51 to 255.11: **reads as a slow zoom, not a push.** There is no parallax you can see (finding 2). 255.15 to 255.95: pull back. To 268.93: the same wide shot. 269.27 to 271.54: the lift, then a fast shrink into the miniature (the object carries across). To 292.83: the text card builds, still. Cut on `act5`: the frames match except for the hosts' idle.
- **S9.** 292.83: card. 295.20 to 296.40: the miniature grows into the band at P5a (the object carries). To 315.56: wide shot, still. 315.56 to 316.40: the band rises and the board opens. To 347.90: wide shot, still. 347.90 to 348.40: object move to P5c, then the octave. The last frame matches HANDOFFS for the S9 to S10 cut.

## Problems, ranked
1. **9d, 9l, 9m, 9n (310.4 to 353.6): the lit rows render as one flat grey slab.** The "7 semitones", "5 semitones" and "12" cannot be counted, and the slabs stay on screen for 10 to 15 s. In 9m the fourth keeps a filled box while the fifth gets a strip, so the two pairs look like different kinds of thing. With the sound off, the chapter's main claim cannot be checked.
   - Fix: light each semitone as its own band with 3 to 4 px gaps, about 0.13 s apart. Fade the bands back to the ruler's ticks after about 1 s. Draw both pairs in 9m the same way.
2. **8f (246.51 to 255.11): the push shows no parallax.** The room's features stand only 1 to 3 luma levels above their surround, and I found no movement to track. At F-swap, "every up and down the same" and "5 of 7 notes the same" (world labels, now 39 px) sit level with the fixed question and the Yes pill, 50 px apart. They read as one line: "every up and down the same Is it still "Twinkle"?".
   - Fix: give the near layer something visible that moves 2.5 times the chart, or call the move a zoom. Dim the three evidence labels to 40 % together with the copy during `compare`.
3. **Same composition and empty frame.** S8 stays on one wide shot from 226.60 to 268.93 (42 s), and S9 on one band from 296.4 to 347.9 (51 s). During 9c to 9e the bottom 30 % of the frame (y 575 to 840) stays empty for about 19 s. 9m, the chapter's payoff, fills about 8 % of the frame, with the right half of the rows empty. From 271.5 to 279 the card is about 75 % empty.
   - Fix for 9m: an object move to about 1.5x about the two pairs.
   - Fix for 9c: set P5a about 120 px lower and make the rise at "By" bigger.
   - Fix for 8h: a push of about 1.3x onto the gap row under `swapped`.
4. **Holds are over budget.** S8 has 1.9 s of frozen screen per 30 s and S9 has 2.3 s, against a limit of about 1 s. In S9, 9c alone has 1.4 s between 301.9 and 311.3, while Merc is speaking, not in a pause.
   - Fix: make the hosts' talk and idle loops change pixels in every 0.1 s, or give the band a slow composited drift.
5. **8c (238.45): the swap is never seen happening.** "+2" and "+7" fade in where they stand.
   - Fix: send copies of the tune's +7 and +2 down and across, crossing each other through the empty lane at y about 790 (0.6 s, as chapter 2's numbers travel), and land them as the ink-2 pair.
6. **9m (345.50): two placement problems.**
   - "the fifth: a tone wider" stands over the fourth's pair, so it reads as naming the left pair. Fix: put it to the right of "P5 · 7" (about x 1040, baseline 253).
   - The bracket at x 690 and the fifth's measure at x 718 make a double line. Fix: drop one of them.
7. **Mix-up card (271.5 to 292.8): uneven row spacing.** The left column's baseline steps run 121, 70, 48, 43, 53, 54 and 67 px, so rows 1 and 2 are airy and rows 3 to 5 are cramped.
   - Fix: make the gaps equal, and shrink the miniatures to about 0.33x or move rows 3 to 5 under the keys.
8. **The keys (281.60 onward) read as tiles, not a piano.** They are eight rounded, gapped outlines.
   - Fix: butt them together, square the corners and add the 2 + 3 black keys, still with no names.

## Small ones
- The ladder's "5 G", "4 F" and so on can read as octave note names ("G5") in a chapter that also uses "A3" and "A4". Fix: set the counts in ink-2.
- The board's 8 px two-bead figures read as bullet points.
- The dashed underlines under "+2" and "+7" end in a 2 px stub. Fix: fit the dash pattern to the 56 px length.
- Determinism: in S9 at 23.40 and 56.00, 2 and 6 pixels on the bottom edge (y 1078 to 1079, up to 4 levels) change with the seek order. S8's stills were identical both ways.
- 226.46 to 226.75: the frame is nearly empty between the card leaving and the chart coming back.

## Measured
- **Landings:** 29 landings checked land 0.02 to 0.13 s after their word.
- **0.4 s rule:** no landings within 0.4 s in the same place.
- **Fades:** the label fade at 233.58 is linear over 0.20 s.
- **Moving type:** world type moves at sub-pixel steps during the push (0.05 to 0.09 px a frame).
- **Single-frame events:** no pops; the largest jump changes 0.26 % of pixels.
- **Contrast:** ink-2 text measures 8.5 to 9.7:1 and ink 15 to 18:1.
- **Floor:** the lowest bright pixel is at y 819, 21 px over the floor.
- **Cuts:** S7 to S8 and S8 to S9 differ only in the hosts' idle.
- **Voice-only loudness:** −21.0 and −21.4 LUFS, true peak −1.5 dBTP.

## Needs a person
- The clips have no sung sounds (`compare`, `swapped`, `fifth-2`, `auld`, `fourth-fifth`, `octave`). Someone needs to check that beads light on the notes' onsets and that 9m's "a tone wider" can be heard.
- How the 8 % push reads on a phone.
- The music bed and the final mix.

Everything is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-C-01/work/` (32 MB): measurements in `m08/` and `m09/`, the determinism stills in `detA*/` and `detB*/`, and crops in `f/`. I rendered the stills from a copy of the root in that folder and wrote nothing else in P.

**ONE MORE PASS**
