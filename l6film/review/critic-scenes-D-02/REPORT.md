# Critic, scenes D (s10-sing, s11-your-turn), round 02 (verification, last)

**Verdict: ONE MORE PASS, limited to two mechanical fixes.** Everything else is KEEP. Every major item from round 01 is fixed. Two problems remain: frozen-screen time is still over the series limit, and three block replacements dip for 1 to 2 frames. Both can be checked with the numbers below, so no third critic round is needed.

I judged `lab/s10-sing/clip-{30,60}.mp4` (rendered 10:31, after its source at 10:26) and `lab/s11-your-turn/clip-{30,60}.mp4` (rendered 11:00, after its source at 10:53). I used none of the builder's result files. My scratch files are in `P/review/critic-scenes-D-02/work/` (16 MB). No caller opinion came with the brief.

## Round 01 items
1. **The object move cannot be seen (355.89–358.45): FIXED.**
   - The dim rows measure 1.8–2.1:1 during the glide, which is visible on the sheets.
   - "Your turn." starts at 356.30, as "Sing it" ends. At 60 fps one frame (356.287) shows both near-invisible. At 30 fps no frame is empty.
2. **The lead subject is too small: FIXED.**
   - The turns now play at F-sing, with the guide at x 850–1810. The closed strip clears the names by 52 px of ink.
   - The feel blocks pull back to F-turn, as round 01 asked.
3. **The push has no depth: FIXED.** Best-fit scales across 382.50–383.70: guide 1.20, staves 1.09, floor 1.36 about its horizon. In the F-sing push the staves spacing goes from 24 to 27.5 px (1.14).
4. **Too much frozen screen: PARTLY.**
   - S10 holds 1.5 s per 30 s (was 2.0). S11 holds 2.7 s in 58.4 s, which is 1.4 per 30 s (unchanged).
   - Three holds fall while the voice speaks: 397.03, 400.23 (0.3 s) and 406.53.
5. **Rows at the matched cut cannot be seen: FIXED.**
   - The rows measure 1.5–2.0:1 on the last frame.
   - S12's first frame differs from S11's last in 0.02 % of pixels (by more than 24).
6. **"today" runs into the names: FIXED.** The line's ink ends at x 837 and the names start at x 886, a gap of 49 px.
7. **"either way" reads as part of the doctor lines: FIXED.** It is now 32 px bold, with 26 px to the doctor lines.
8. **Lit states too subtle: FIXED.**
   - A lit capsule is a filled chip at 10.1:1.
   - The current status line has an ink dot beside it.
9. **The reading mark looks like a cursor: FIXED.** Each line lights to ink as the mark passes, which I checked on crops at 410.5 and 412.0. The bar still looks like a caret (see the small ones).
10. **Blank frames between states: PARTLY.**
    - The 2–6 empty frames are gone.
    - At 401.81, 416.30 and 434.31 the area being replaced still drops to a peak luma of 72–97 (ink is 255), for one frame at 60 fps (two at 416.30).
    - At 416.30 the whole left block blinks.

Round 01's small ones:
- **The do bar lighting: FIXED.** It is now on the board (10b).
- **Holes in the left block: FIXED.** The doctor lines step down as each line lands, with no gap over 20 px from 369.0 to 375.2.
- **"feels like": FIXED.**
- **0.4 s rule at 416.80: FIXED.** "Resting? Just listen" lands at 416.90, on the voice onset at 416.91, 0.62 s after the block returns.
- **The name zigzag: STILL PRESENT.** It is accepted by HANDOFFS.

## Shots as read
- **353.64–356.28:** F0, static. The chart dims and the centred card "Sing it" leaves upward.
- **356.28–358.75:** "Your turn." lands top left. The left third of the rows wipes back, and the rows glide and shrink into the guide (object move) while the amber path draws.
- **358.75–382.50:** MWS at F0, static. The care block builds line by line, and the block closes up at 381.20–381.95.
- **382.50–383.70:** Push to F-turn, with parallax.
- **384.23:** Cut with the same framing on both sides; 0.32 % of pixels differ (encoding, and "Listen" lighting), with no shift.
- **384.23–389.03:** Slow push to F-sing while the path fills.
- **389.03–395.43:** F-sing, static. The sweep and counter run 1 to 7.
- **395.43–396.23:** Pull back to F-turn.
- **396.23–419.84:** F-turn, static, for 23.6 s: the feel block, the replacement, the reading mark, the block's return and the path lift.
- **419.84–431.84:** Push, sweep from F, pull.
- **431.84–442.66:** F-turn, static. The marks fade to the rows, and the matched cut follows.

## Problems, ranked
1. **S11, 397.03, 400.23, 406.53 (and S10 overall): frozen screen during speech.**
   - Why it matters: the frame goes dead while the host talks.
   - Fix: drive the hosts' idle breath continuously from timeline time, at 1–2 px or more of motion, through every voiced span. Target: 1.0 s per 30 s or less in `measure.py render`.
2. **S11, 401.81, 416.30, 434.31, left block: a one- to two-frame dip in brightness.**
   - Why it matters: it reads as a flicker of the care text.
   - Fix: hold the outgoing block at full opacity until the incoming block reaches 50 %. For example, start the incoming fade 0.1 s earlier (401.68, 416.18, 434.18). Target: the region's ink count above 60 % of its settled value on every frame.

## Small ones
- **11h, 431.4–442.1:** a 68 px gap stands where "either way" stood (y 418 to 486). Close it: move the doctor lines up 42 px, or keep a dim "either way" line.
- **11g, F-sing:** "la" stands level with "Your turn.", 55 px apart, and reads as "Your turn. la". Drop the names 0.4 rows, or dim "la" until it is sung.
- **11e:** the reading mark is still a 6 × 40 bar that looks like a caret. A full-width soft band would read as reading.
- **442.66:** some rows split across two rows of pixels (1.47:1 each) at 28.8 px spacing. Snap the row lines to whole pixels.

## Passed
- The care lines are word for word FACTS § 3: the comfort line, the stop line, both forms of the doctor lines, "Resting? Just listen" and the feel lines.
- Contrast: ink-2 lines 9.6:1; lit chip 10.1:1.
- Clearances:
  - The doctor lines end at y 825, against the horizon at 840.
  - Block to names: 52 px.
- Landings follow the voice by about 0.1 s: "enough" 403.0 (voice onset 402.63), "Either" 406.15 (406.05), "One tune" 438.07 (437.99), "transpose" 440.40 (440.31).
- The 0.2 s amber fades are near-linear.
- Determinism: the 30 and 60 fps renders differ by no more than 33 levels at five mid-motion times, with 0 % of pixels over 24.
- S9 to S10 differs in 0.054 % of pixels.

## Measured
- **Holds:** S10 1.5 s/30.6 s, longest 0.2 s; S11 2.7 s/58.4 s, longest 0.3 s.
- **Loudness:** -19.9 LUFS, true peak -1.3 dBTP.
- **Rows:** 1.8–2.1:1 during the glide; 1.5–2.0:1 at the cut.

## Needs a person
- The sung guide and music do not exist yet: the sync of sing-d and sing-f, the count-in, and room tone under the turns.
- Phone legibility of the 30 px small doctor lines at F-turn.
- Whether 23.6 s of static F-turn, filled with care type, reads as calm or as a wall of text to a viewer who is unwell.

**ONE MORE PASS** (fixes 1 and 2 only; the builder can verify them with the numbers above)
