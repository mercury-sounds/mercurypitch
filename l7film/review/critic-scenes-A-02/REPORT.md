# Verification round 02, group A (s01 to s04)

I did not write `P/review/critic-scenes-A-02/REPORT.md`, because my harness does not allow report files. Please save this text there verbatim. My frames and measurements are in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-A-02/work/` (31 MB). I rendered all of S2 at 60 fps, and S5's first 0.5 s, through a private copy of `lab.mjs` in `work/labroot`, so nothing was written in P outside my folder. The brief came with no opinions attached.

**Verdict: ONE MORE PASS, a narrow one.** Ten of the thirteen items are fixed and nothing regressed. What is left is what a viewer notices first.

## Previous items
1. **S2 notes pop in on the cut: FIXED.** At 46.505 only the hook and the bead show. The first note appears at 46.572, and the hops are staggered.
2. **The folds' shimmer aliases: FIXED.** The gap peaks every 10 frames at 60 fps and every 5 at 30 fps (6 a second). After 71.97 it peaks every 6 to 7 frames at 60 fps and 3 to 4 at 30 fps (8.5 a second).
3. **Hard-edged boxes: FIXED.** Each side fades over about 12 px, and there is no top or foot edge.
4. **Empty frames: PARTLY.**
   - 46.10–46.76: FIXED.
   - 48.93–49.5: FIXED; the column's lines now build under the bead.
   - 50.10–51.51 and 61.50–65.06: the column now reads, and a ring stands at 62.37, but the right two-thirds stay empty for 1.4 s and 3.6 s.
5. **The gold frame cuts the beads: FIXED.** All four beads on its edges have the keyline.
6. **The faces jump at the S2/S3 cut: STILL PRESENT.** Closed arcs at 50.04 become small dots at 50.07–50.09, then large ovals at 50.105. The landing sparkles vanish on the cut.
7. **"you choose where" left floating: FIXED.** It is gone by 37.70.
8. **The `listen` wink: STILL PRESENT.**
   - Merc winks 1.0–3.6 and 42.8–45.2.
   - Tavi winks 27.0–29.6, and again at 51.3 and 63.1.
9. **The tune's lines do not light: FIXED.** A lit line now rises 35–49 levels (n 7 goes from 93 to 142).
10. **The count reads as one wipe: FIXED.** Nine stepped cells light from 30.17 to 31.47.
11. **The zone words land on "voice type": FIXED.** "middle" lands at 12.03 and "the ends" at about 13.75.
12. **The exit is a rigid slide: FIXED.** At 60 fps both hosts lean into the slide.
13. **Small items:**
    - The band close: FIXED.
    - S1's holds: FIXED, but only just. They total 1.6 s (1.0 s per 30 s), the longest 0.2 s.
    - Tavi's turn: STILL PRESENT.

## Shots as read
- **0–4.31:** wide two-shot at F0, static.
- **4.31–5.61:** a push in with bokeh parallax, so a dolly.
- **5.61–37.6:** medium shot at F-col, static.
- **37.6–38.8:** pull out, with parallax.
- **38.8–46.4:** wide, static.
- **S1 to S2:** match cut on the hook, at the same pixels. The bead is carried mid-flight, from (923, 567) to (927, 568).
- **S2:** full-frame type with a slow zoom.
- **S3 and S4:** the same static wide shot at F0, with card 01 between them.
- **73.17:** cut in the same framing.

This matches the board.

## Problems, ranked
1. **0.6–4.09 and 42.5–45.2, Merc's face.** He winks for 2.6 s while Tavi asks a sincere question. It reads as a smirk at her, in the film's first seconds. **Fix:** score Merc `idle`, turned to Tavi, through o1 and o2. The owner may rule the wink a series trait.
2. **61.50–65.06, the right two-thirds of the frame.** For 3.6 s it holds only the kicker, the column and a 40 px ring. **Fix:** land the question at ink-2 on "3:" (62.37) and light it word by word, the series' own rule. Do the same in S3 from 50.12 with all three labels.
3. **8.1–12.75 and 31.46, the bracket.** The "voice type" run, the ticks and the halves add only 15–38 levels to a chrome stroke that already sits at about 200. On a phone nothing lights; only the label's pulse reads. **Fix:** rest the bracket at about 60 % and light it to full with a 4 px halo.
4. **57.13–59.72, the six outlines.** At 2.5 % fill they read as pairs of posts. On "can't" an opaque grey bar with a hard foot (y 652, from 72 to 21 levels in 1 px) turns them into "H" shapes. **Fix:** raise the fill to about 8 %, and light the shared stretch as a feathered wash.
5. **50.04–50.105 (item 6), and 59.74.** **Fix:** hold the landing face across the cut and fade the sparkles before it. At 59.74 Tavi's blink starts on S4's first frame; move it at least 0.2 s off the cut.
6. **0.15–0.55, Tavi's turn.** The column and Merc are both on her left, so the turn has no direction to read. **Fix:** start her eyes up-left, on the top bead.

## What I measured
- **Frame 0 against Lesson 6's tease** (mean difference, largest in brackets):
  - column: 1.96 (33);
  - beads: 2.23 (33);
  - bracket: 2.44 (42).
- **The hook across 46.505:** its ink is at x 579–1343, y 85–212 on both sides.
- **S4 to S5,** with S5 rendered myself:
  - the column differs by 0.77 (20) and the note by 3.4 (20);
  - the answer's box is identical;
  - the hosts are continuous.
- **S3 to S4:** the column differs by 0.69 (21).
- **Determinism:** my S2 render matches the lab clip on all 216 frames (framemd5).
- **Holds:** S1 1.6 s, S2 0 s, S3 0.3 s, S4 0.3 s. S1's pops at 19.73, 39.80 and 41.53 are blinks.
- **The ring's fade** at 20.77–20.97 is linear.
- **Contrast:** the dim type measures at least 8.8:1.
- **Facts:** every claim on screen is in FACTS (1, 9, 23, 27, 32).

## Needs a person
- **Sound:** only the scratch voice exists, so the sound needs a listener.
- **The wink:** whether it is meant across the series.
- **The predict on mute:** whether it reads without its question in type.
- **Phone size:** whether the ticks, the hatch and the shimmer read.

ONE MORE PASS
