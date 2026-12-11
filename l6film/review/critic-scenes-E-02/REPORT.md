# Critic, scenes E, round 02 (verification: s12-recap, s13-next, s14-end)

**Verdict: ONE MORE PASS** (component: REVISE). Items 1 and 2 below are the ones that hold it back. Both are mechanical fixes and the builder can measure them; the rest is polish.

Clip time 0 is film 442.655 (S12), 515.135 (S13) and 525.34 (S14). The S12 and S13 clips are newer than their sources. S14's source (12:02) is newer than its clips (11:35), so I rendered S14 0 to 1.5 s from the current source. Its frames 0 to 0.4 s are bit-identical to the builder's clip; later frames differ only by encoder noise. S12's 12:02 edit has no effect on screen in S12, because `colLook(0, 1)` keeps the middle unlit. My run rewrote `lab/s14-end/proj`; I moved its clip to `work/`. The caller passed on no opinions.

## Previous items
1. Empty room before S13: **FIXED.** The cards are gone at 514.46. The beads are at r 14 with glow at 514.50, and the column reads from about 514.8.
2. The column does not read: **FIXED.** At rest its rows and outline show. When the middle lights, it shows twelve bands with dark gaps. On the end card it is an outlined column.
3. 12c empty chart: **FIXED.** It is empty only from 456.20 to 456.60. Then 44 px rings land on "first note" and on "second".
4. Hook not read whole: **FIXED.** It starts leaving at 525.05, 1.0 s after "note?", and is gone at 525.29.
5. The measure has nothing to count: **PARTLY.** It now has five separate cells, ticks and the 1.4x scale. The subject is still 47 % of the width and 13 % of the area (468.26).
6. Beat-one card small: **FIXED.** It lands whole at 880 x 655 px, its unsaid lines at ink-2, each lit as it is said.
7. Nothing leaves up: **PARTLY.** The alpha runs on the same curve as the rise, so the type has gone after 8 to 10 px: the Q1 answer goes from 753 to 745, the hook top from 285 to 276. It still reads as a fade.
8. Leap lands early: **FIXED.** It lands at 509.888, on "Ear" (509.88), with a linear 0.2 s fade.

Small ones:
- The hops are **FIXED**: the apex is about 110 px.
- The 12f plates are **FIXED**.
- "always" and "Just listen today" are **FIXED** (FACTS line 376). "2 intervals changed" is **STILL PRESENT** and still not in FACTS as written.
- The S13 to S14 seam is **FIXED, not a defect.** The lab clips sample off the 60 fps grid at each scene start: S13's last frame is at 525.335 and S14's first at 525.340. The column's speed is 708 px/s before the cut, 760 across it and 822 after, which is continuous. S12 to S13 behaves the same way.
- Tavi's sparks are **STILL PRESENT**.
- The ring timers are **STILL PRESENT** at r 18.

## Shots as read
- **442.66-455.22:** MWS, static, on a matched cut. The rows sit within 1 px across the cut. Lines, gold numbers, answer.
- **455.58-469.29:** the same MWS. Rings, then beads, then the guess. A 1.4x scale on the pair, which is a 2D zoom, not a push.
- **469.65-485.10:** the chart zooms back out with nothing in it. Seven beads, the dashed swap, labels on plates.
- **485.30-487.00:** WS of the empty room; two real hops.
- **487.04-514.46:** MWS; the cards build, drift and leave.
- **514.20-515.80:** the beads glide into the column, across the cut.
- **515.13-525.34:** WS on thirds. The octave stacks, the middle lights, the hook.
- **525.34-531.54:** WS end card. The column shrinks to the top right, the lockup wipes in, the world pushes 3 % and the type stays fixed.

## Problems, ranked
1. **S12 12e, 470.25-471.80, chart.** "Is this "Twinkle"?" stands over an empty chart for 1.5 s while the chart zooms back out. The 12c row itself rules out a question over an empty chart. Fix: put seven hollow rings on "Is" (470.27) and fill each as it is sung.
2. **S12 12c, 460.10-465.50, centre.** The sung pair is two beads of about 24 px, 12 % of the width and 2 % of the area, for 5 s. Fix: start the 1.4x scale at 460.10 instead of 465.50.
3. **Leaves (item 7).** Fix: keep the rise on power2.in, hold the alpha for the first 40 % of the window, then fade it out linearly, so the type is still half visible about 12 px up.
4. **S12 12h, 487.04-487.40.** The Interval Trainer panel fades in about 0.3 s before its type, so an empty box shows. Fix: start the panel at 487.31 with its type.
5. **514.20-514.70.** The Leap beads start 22 px apart at r 14 and overlap into one blob. Fix: start them 32 px or more apart.
6. **S14, 526.05-526.20.** Tavi lands with gold sparks. Gold belongs to the gap numbers only, and MERC-BIBLE gives sparkles to `celebrate`, not to `hop`. Fix: drop them.

## Measured
- **Holds:**
  - S12: 3.3 s in 72.5 s (1.4 s per 30 s), longest 0.4 s.
  - S13: 0.9 s, longest 0.5 s (524.54-525.04).
  - Every one is a host idle: the hosts' pixels change by 60 to 140 within each, over 0.15 to 0.45 s.
- **Contrast:** 9.4:1 ("NEXT TIME") to 18.9:1; the ink-2 card lines are 10.3:1.
- **Determinism:** two renders are bit-identical.
- **S11 to S12:** the row lines match within 1 px.
- **Honesty:** there is no first-visit line. The addresses and "Interval Trainer and Leap are free" are FACTS' word for word.
- **Loudness** (voice only): S12 -19.9 LUFS, S13 -20.0 LUFS. True peak -1.9 / -2.7 dBTP. S14 is silent.

## Needs a person
- **Sound:** no music yet, so the pad swells, the room-tone-only q2 and q3, and the end chime under the silent S14 are untested.
- **A phone:** the r 18 rings and the 30 px card lines.
- **YouTube:** where the end-screen elements fall over the clear lower left.

My scratch files are in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-E-02/work/`.

**ONE MORE PASS.**
