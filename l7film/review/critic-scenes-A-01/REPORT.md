# Component round 01, group A (s01 to s04): critic report

I did not write `REPORT.md`, because my harness does not allow report files. Please save this text verbatim to `P/review/critic-scenes-A-01/REPORT.md`. My frames, crops and measurements are in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-A-01/work/` (32 MB).

**Verdict: REVISE, ONE MORE PASS.** The cold open at F-col is strong. The title cut, the promise's figure, the recall's shimmer and the empty joins are not ready.

## Shots as I read them
- **0–4.31:** wide two-shot, eye level, static, at F0.
- **4.31–5.61:** a real push. The bokeh slides past the column, so it is a dolly, not a zoom.
- **5.6–37.6:** medium shot on the column, static. Everything that happens is an object move.
- **37.6–38.8:** pull out, with parallax.
- **38.8–45.3:** wide, static.
- **45.3–45.9:** the hosts slide off right.
- **46.1–46.5:** the hook stands alone with the bead.
- **S2:** full-frame type, centred. Type match cut on the hook. The bead flies across both cuts. The leaps are fine.
- **S3 and S4:** the same wide static F0 shot, with chapter card 01 between them. S4 cuts to S5 in the same framing.

I found no shot that differs from the board. Three moments read differently from how the board describes them: items 9, 10 and 13.

## Problems, ranked
1. **46.505, S2 frame 0: three quarter notes pop in on the cut.** They stand at full alpha at x≈540, 730 and 920, before the staff exists. None of them is in S1's last frame. I confirmed this on the 60 fps clip. **Fix:** each note at alpha 0 until its own chime, hopping in from 46.555 + 0.09 × i.
2. **71.97–73.17, the folds' shimmer reads as slowing on "faster."** I measured the gap between the folds frame by frame in the 30 fps draft. The shimmer repeats every 5 frames before 71.97 and every 10–11 frames after. That is because 27 Hz aliases to about 3 Hz at 30 fps. At 60 fps, 27 Hz sits near Nyquist and will strobe. **Fix:** use drawn rates that sample cleanly at both frame rates (about 6 Hz, then 9 Hz), and prove it on a 60 fps clip.
3. **57.13–59.72: the six outlines are hard-edged boxes under "voice types".** The brief's Must-never list includes "the types as boxes with hard edges". **Fix:** draw them as chapter 5's bands, with 12 px soft ends and no hard top or bottom edge.
4. **Empty frames.**
   - 61.5–65.06: about 3.5 s with only the kicker, a faint column (lines about 55/255 on a ground of 24) and a 24 px dot. Two-thirds of the frame is empty.
   - 50.1–51.5: the same state.
   - 46.10–46.76: the hook at the top, with about 80 % of the frame empty below it.
   - 48.93–49.5: the frame is empty except the bead.
   **Fix:** bring the folds' ring up on "3:" (62.37) at ink-2 and grow it on "vocal". Raise the plain lines to about 40 %. Hold the slice until 46.40, so the bead lifts out of something visible.
5. **28.9–46.1: the gold frame cuts four of the seven beads in half.** Its edges run through the bead centres on n 7 and n 16. In a deuteranopia or protanopia simulation, amber on gold separates only by brightness. **Fix:** draw the beads over the frame with a 2 px keyline in the ground colour.
6. **50.07–50.105: both hosts' faces jump across the S2/S3 cut.** Over two frames, closed arcs become small dots and then large ovals, and the landing sparkles vanish on the cut. **Fix:** draw the same pass frame on both sides, or move the expression change off the cut.
7. **38.8–42.4: "you choose where" is left floating.** After the pull it stands 230 px from the slice, over empty space. **Fix:** take it out with the bracket's label at 37.40.
8. **The `listen` pose holds a one-eye wink for 2–3 s on every line.** Examples: Merc through Tavi's opening question (0.6–3.6) and through the hook (42.8–45.3), Tavi at 26.7–29.6. Lesson 6's draft shows the same, so this is a series call. **Fix at minimum:** score Merc `idle`, turned to Tavi, through o1 and o2.
9. **22.36–26.96: the tune's lines do not visibly light.** A note's line rises by about 4 levels. The light run at 13.07 rises by about 30. **Fix:** raise a lit line to ink 70 %.
10. **30.12: the count reads as one gold wipe (0.72 s), not as nine steps.** **Fix:** space the steps 0.16 s apart; they then end at 31.40, before "twenty-four".
11. **8.55 and 9.40: "middle" and "the ends" land on "voice type, such as tenor or alto".** With the sound on, this invites mapping voice types onto the zones. **Fix:** move "the ends" to the breath after "alto," (11.1).
12. **45.3–45.9: the hosts' exit is a rigid slide**, with no lean or anticipation, and Tavi's turn to the right does not read. **Fix:** add a lean of about 0.15 s, or a hop out.
13. **Small items:**
    - 7.36–7.96: the band "close" is a crossfade, not a close.
    - S1 has 2.0 s of hard holds (1.3 s per 30 s, longest 0.2 s), because the idles stop moving for those samples.
    - Tavi's turn at 0.15–0.55 barely reads.

## What passes, measured
- **Frame 0 against Lesson 6's draft-03 frame at 524.60** (mean difference per region, in levels of 255; largest single pixel in brackets):

  | Region | Mean | Largest |
  | --- | --- | --- |
  | Column | 1.25 | 42 |
  | Bracket | 2.0 | 36 |
  | Label (glyph edges only, same position) | 8.4 | 102 |
  | Room | 0.8 | 29 |
  | Merc | 6.3 | 186 |
  | Tavi | 6.0 | 212 |

  Apart from the hook, the kicker and the idles, I found no difference.
- **The hook across the cut:** its ink is at x 579–1343, y 85–212 on both sides.
- **The bead across the S1/S2 cut:** (896, 556) on S1's last 30 fps frame, then (926, 568) on S2's first. The cut sits mid-flight.
- **Carried pixels at the other cuts:** at S3/S4 and S4/S5 the column and the note differ by at most 37 levels, which is codec noise.
- **Line light runs:** from 13.07 to 15.1 at about 0.08 s a line. The recall's run is about 20 levels, which is faint but visible.
- **The slide:** rigid, resting about 0.45 s in the hatch. Lift provisional: **confirmed**.
- **The folds' stretch:** 1.245 times. The leaps land at x ≈108 and ≈1797, and the floor lights stay on the floor.
- **Determinism:** the 5.00 s still, mid-push with world type, is identical alone and rendered after 36.60 (0 px differ).
- **Tool checks:**
  - `merc-tags --check`: 0 stale on all four scenes.
  - `clock-lint`: clean.
- **Holds:** S2 0 s, S3 0.1 s, S4 0.2 s. S1's single-frame pops (19.73, 39.80, 41.53, 45.17) are host blinks.
- **Facts:** every number and claim on screen is in FACTS. The tune sits on n 7, 14 and 16, so 9 of 24 holds, and FACTS 9 covers the folds.
- **Provisional values I decided:**
  - Both note flights: confirmed.
  - Gold against amber: passes on value everywhere except the four beads on the frame's edges (item 5).

## Needs a person
- The sung tune, the title sting and the mix do not exist yet. Merc "sings" over silence at 25–26 s.
- Whether the predict reads on mute without its question in type.
- Item 8's tone.
- The phone-width read of the ticks and the hatch.

ONE MORE PASS
