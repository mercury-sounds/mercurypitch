# Component round 02 (verification, the last), group A (s01 to s04)

**Verdict: SHIP.** All four scenes are KEEP. All six problems from round 01 are fixed. Item 5 is fixed except for its last bullet (the empty bottom band), which is partly fixed. The small items still open do not need another critic round.

I did not write `REPORT.md` because this harness returns reports as text. Save this verbatim to `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-A-02/REPORT.md`.

**Which clips I judged:**
- S1 to S3 were judged on clips rendered 19:49 to 19:52, after the last change to their compositions and the kit.
- S4's clip (08:52) is older than `frames.js` (19:30). I rendered six S4 frames fresh and they match the clip: mean difference 1.4, and at most 0.11 % of pixels differ by more than 24.

## Round 01, item by item

1. **The pass, S1 39.90-40.60 and S2 40.70-41.00: FIXED.**
   - The bead is opaque and drawn above the staves and the bokeh.
   - There is no rim.
   - Frame mean luma rises on every frame, from 27.1 at 39.933 to 42.9 at 40.683.
   - The first frame's change is 1.07 (round 01: 5.09). The bead's centroid moves 0.2, 0.6, 3.5 and then 7.3 px a frame.
   - S2 opens on the same shaded sphere and shrinks it. There is no flat disc.
2. **"+6 semitones" against the seventh "≠": FIXED.** It is gone by 28.55, and the "≠" land from 28.59.
3. **The spent ring timer: FIXED.** It fades out linearly between 22.72 and 22.92.
4. **The empty frame, S2 2.75 to S3 0.25: FIXED.**
   - The five notes now fade with the staff, and are gone by about 44.0.
   - The rows' left edge is feathered.
   - What remains is about 0.45 s of the bead alone in flight, and "BY THE END" arrives at 44.32.
5. **The promise on mute: FIXED, with the last bullet PARTLY.**
   - The kicker "BY THE END" is in place, at 8.3:1 contrast.
   - The second start lands as a full chrome bead (51.96, chrome to about 52.5) and then settles to its ring.
   - The three labels share one left edge.
   - PARTLY: the band from y 640 to 840 is still empty from 52.40 until Tavi lands. This is the F0 world framing, so I accept it.
6. **Check and gold pairs starting together: FIXED.** The check stands alone from 36.98 to 37.28; the gold starts about 37.30.

**Small ones from round 01:**
- Ghost line through the hollow rings, still stopping dead at the centres of rings 1 and 7: STILL PRESENT.
- Pills with no prompt on mute: STILL PRESENT.
- S2 notes 3 and 4 against the bead's edge, now 40.967 to 41.00: STILL PRESENT.
- The 0.4 s hold at S1 14.30: STILL PRESENT.
- S4's 0.12 s switch: STILL PRESENT (S4 was kept as it stood).
- Holds overall: unchanged. S1 has 2.1 s (1.5 s per 30 s); S4 has 1.4 s (2.4 s per 30 s); S2 and S3 have none.

## Shots as read

| Time | Reads as |
| --- | --- |
| 0.00-12.20 | Wide two-shot, eye level, static, centre symmetry |
| 12.20-14.40 | Push in, 1.2x |
| 14.40-39.90 | Static. The lift is an object move along its rails |
| 39.90-40.60 | Through an object: an opaque sphere grows, defocuses and becomes the field |
| 40.70-44.30 | Full-frame type, centre. In on the matched field; out on the bead in flight |
| 44.30-53.77 | Medium shot opening to wide, pull out with parallax. Tavi leaps in |
| 53.77-70.98 | Wide, static, centre |

## Problems, ranked (all small)

1. **S1 40.28-40.50, the sphere.** As it darkens to meet the luma budget, its specular is gone by about 40.33. Mid-pass it reads as a matte dark-grey ball crossing the lens, not as chrome light; evidence is `crops/pass-40.33.png`. Chrome comes from contrast, not from mean value.
   - **Fix:** keep the crisp specular until r 900 and take the darkening out of the body's falloff, so mean luma stays on its curve.
2. **S1 17.66-30.79, pills with no question.** A muted viewer sees two options and a timer but no question until the hook lands.
   - **Fix:** add a kicker in the board's kicker style, "WHAT WILL STILL MATCH?" (b2's own words), at (120, 110), from "What" (14.75) to 22.72.
3. **S1 from 37.30, the ghost line.** Gold runs through the hollow rings and stops at the centres of rings 1 and 7 (`crops/ghost-rings.png`).
   - **Fix:** clip the segments at the rings' outer edges.
4. **S2 40.967-41.00, notes 3 and 4.** Note 4's head and note 3's stem overlap the shrinking bead (`crops/s2-notes.png`).
   - **Fix:** start those two hops after 41.00, or let them go out to their places from behind the bead.
5. **S3 51.96 and 52.6, the second start.** It is see-through grey while it fades in and while it crossfades to its ring. The arrow comes within 4 px of both beads.
   - **Fix:** cut the arrow to 8 px clear of each bead. Leave the rest.

**Regressions:** none found. I checked:
- clearances, type against type and strokes, around every change;
- cuts: S1 to S2 has a mean difference of 0.22, with no pixel above 24; S3 to S4 has 0.43, with 0.009 % above 24; S4's last frame matches HANDOFFS;
- frame 0: the bead centres are within 0.4 px of Lesson 5 at 542.0;
- landings on their words: "By" at 44.32, "two" at 51.96, the "≠" from 28.59;
- short fades are linear;
- determinism: six S4 frames rendered twice in opposite orders came out bit-identical.

## Needs a person

- **Sound.** The clips carry voice only, with silences from 0.6 to 4.6 s and from 22.7 to 28.6 s. The lift's hush and the pass can't be judged until the tune and the pad exist.
- **Hosts.** These are still 30 fps scratch passes; check them again on the final 60 fps passes.
- **Phone size.** Check the 30 px kickers, the 2 px ghost rings and the small second-start arrow.
- **Colour.** I did not re-run the tritan colour gate.
- **Encode.** The clips are draft encodes.

Everything below is under `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-A-02/work/` (22 MB):
- `dense/dense-040.27s-60fps.jpg` and `dense/dense-000.30s-60fps.jpg`: frame-exact sheets of the pass and of S2's opening
- `crops/`: `pass-40.33.png`, `s2-notes.png`, `ghost-rings.png`, `answer.png`, `plus6.png`, `timer.png`, `s3-mid.png`, `s2-exit.png`, `s3-open.png`
- `m-s0*/summary.md`: the measurements
- `lab/s04-recall/run1` and `run2`: the S4 frames rendered twice
- `px/`: my scripts

**SHIP.**
