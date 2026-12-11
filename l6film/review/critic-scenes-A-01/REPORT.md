# Component round 01, group A (s01 to s04)

**Verdict: REVISE. ONE MORE PASS.** S4 is KEEP as it stands. S1, S2 and S3 need the fixes below. Nothing is rejected.

I did not write `REPORT.md` (this harness returns reports as text): save this verbatim to `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-A-01/REPORT.md`. It runs over the 450-word component limit because the brief asks for everything on four scenes in one of two rounds.

Two things changed under me, and both leave the clips valid:
- **Spec edit, 09:11 UTC.** I re-read the group A text. Two things changed: the moved line's seventh echo ring reaches 1.9 times, and S4's chips pulse 1.06. The clips already do both (ring reach about 45 px against 47 to 48 on bead 6; chips 1.06 by width, heading 13 px clear at the peak).
- **Kit edit, 13:47 UTC** (`lesson.js`, `marks.js`, `tease.js`, `board.js`, `specimen.js`). Ten frames of S1, S3 and S4, snapshotted before and after, are bit-identical.

## Shots as read

| Time | Reads as |
| --- | --- |
| 0.00-12.20 | Wide two-shot, eye level, static, centre symmetry. Figure 60 % by 44 % of the frame. |
| 12.20-14.40 | Push in, 1.2x. Parallax is there but faint (bokeh only; hosts and floor fixed), so it reads mostly as the chart growing. |
| 14.40-39.90 | Static. The lift (22.72-24.12) is an object move and reads as one. |
| 39.90-40.60 | Meant as through-an-object. Reads as a snap zoom that fades through grey. |
| 40.70-44.30 | Full-frame type, centre, slow zoom out. In on the matched field; out on the carried bead. |
| 44.30-53.77 | Medium opening to wide: pull out 1.5x to 1x with visible parallax. Invisible cuts both ends. |
| 53.77-70.98 | Wide, static, centre. Staircase 50 % by 54 %. Both leaps read as zip-ins (about 0.2 s of air on screen). |

## Problems, ranked

1. **S1 39.90-40.60 and S2 40.70-41.00, the pass into the bead.** It is the move from the answer into the title, and it reads as a fade through grey, weaker than Lesson 5's pass.
   - **Jolt at the start.** Between 39.900 and 39.917 the chart goes from rest to 24-32 px a frame, and the far staves and bokeh snap bright in that one frame (mean frame change 0.39 to 5.09).
   - **The bead goes see-through.** Its centre luma falls from 214 at 40.17 (r about 200) to 67 at 40.30 (r about 390), so it loses most of its light before it is as tall as the frame. Staff lines show through it and bokeh sits over it.
   - **Brightness sags.** Frame mean luma runs 36.4, 30.3, 41.8. Lesson 5's rises steadily, 24 to 116. The bead's edge never leaves the frame as a body.
   - **Bezel.** A flat grey rim about 20 px wide rings the sphere at 40.10-40.25.
   - **S2 opens on the same problem:** a dull flat disc for 0.3 s that flips to chrome in three frames.
   - **Fix:** keep the bead at alpha 1, above staves and bokeh, until its edge clears the frame's corners. Reach the "no flash" level by darkening its shading toward the field's value, not by opacity, so luma rises steadily from 26 to 42. Shade to the edge. Ease the first 0.12 s of the camera's place and of the layers' brightening (first-frame travel 6 px or less). In S2, shrink the same shaded sphere.

2. **S1 28.95-30.50, right of the chart (x 1464-1779, y 412-442).** The seventh "≠" lands on the same line as "+6 semitones", 47 px to its left. For 1.5 s the frame reads "≠ +6 semitones", the opposite of what was just shown. **Fix:** "+6 semitones" leaves up fast at 28.25-28.55, after the tune's last note and before "Not".

3. **S1 22.72-39.60, at (1020, 646).** The spent ring timer stays beside pill 1 for 17 s. A ringed dot reads as a selected radio button. From 36.98 the frame shows that mark on "Some of the notes" (the wrong answer) above "✓ The gaps between the notes", and it is brighter than pill 1's dimmed outline. The board asks for this hold; the pixels argue against it. **Fix:** fade it 22.72-22.92, as every other timer does.

4. **S2 2.75-3.60 and S3 0.00-0.25 (film 43.45-44.55).** For 1.1 s the only subject is a 22-30 px bead over a striped panel that has a hard left edge at x 210 and bleeds off the top and right. This is the emptiest second in the group, straight after the title. **Fix:** let the five notes stay and fade with the staff (43.42-44.02) instead of leaving with the type, and feather the rows' left edge over about 120 px while the framing is tighter than 1.3x.

5. **S3, the promise with the sound off.**
   - Nothing says these are promises; they read as three loose captions. **Fix:** kicker "BY THE END" at (120, 110), 44.32-53.20.
   - The second start is a 2 px ring at about 2.6:1 (luma 95 on 36), on for 1.24 s. "Two starting notes" has no visible picture. **Fix:** land it as a full chrome bead that settles to the ghost ring, or draw the ring at 70 % and 3 px.
   - Left edges sit at x 731 and 767 at landing, which reads as a misaligned list. **Fix:** one left edge.
   - From 52.4 the bottom 42 % of the frame is empty.

6. **S1 37.00.** The check (first seen 37.000) and the gold pairs (37.017) start together, about 300 px apart. The row says the viewer sees the answer "before anything else moves"; the gold sweep takes the eye instead. **Fix:** start the pairs at 37.28.

**Small ones**
- S1 36.98-39.90: the ghost's line runs through its hollow rings and stops dead in the centre of rings 1 and 7, obvious once gold. Clip it at the ring edges.
- S1 17.66-36.98: the pills have no prompt. With captions off, a muted viewer sees two options and a timer but no question.
- S2 0.20-0.30: notes 3 and 4 hop in against the shrinking disc's edge.
- S1 14.30-14.70: the push has landed, nobody speaks, and only the idles move for 0.4 s.
- S4 60.45-60.70: each half of the question-to-answer switch is 0.12 s. Legal, but quick.
- Holds as `measure.py` counts them: S1 2.1 s (1.5 s per 30 s), S4 1.4 s (2.4 s per 30 s), longest 0.4 s; S2 and S3 none. Both are over the 1 s line. At full resolution the hosts' idle and the dust move in every one, so none is truly frozen.

## What I measured and found sound

- **Frame 0 against Lesson 5 at 542.0 s:** bead centres within 0.2 px, rows x 340-1499, the "?" box identical.
- **Landings:** all 40 checked land 7 to 37 ms after their word, against the cue sheet and the clips' own voice.
- **Short fades:** linear wherever timed (0.2 s). The S4 kicker is eased over 0.33 s, which is legal.
- **0.4 s rule:** holds. Closest pair is 0.40 s (F♯ at 60.05, the answer at 60.45).
- **The lift:** 12 px off, 216 px travel, lands 216.2 px up, on the spec's times. Seven beads rigid within 0.6 px.
- **Cuts:** S1 to S2 mean difference 0.43, largest 5. S2 to S3: the bead's step decelerates smoothly across the cut. S3 to S4: chart identical. S4's last frame matches HANDOFFS within 2 px.
- **Clearances on pixels:** tightest are check to pill 12 px, ring timer to pill 12 px, heading to chips 13 px at the pulse, hook to beads 26 px.
- **Contrast:** lowest is 5.5:1 (names on lit stairs); everything else 8.7:1 or better.
- **Determinism:** ten frames rendered three times in different seek orders, bit-identical.
- **Checks:** `check` passes on all four scenes; `board-geom.py` and `board-sweep.py` report 0 failures.

## Needs a person

- **Sound.** The clips carry voice only (-20.8 LUFS, -1.5 dBTP). 0.6-4.6 s and 20.3-28.6 s are silent, so the lift's hush and the pass cannot be judged until the tune and pad exist.
- **Hosts.** These are 30 fps scratch passes (they change every second frame; 225 px drawn for 300 shown). The pipeline requires 60 fps, so judge them again on the final passes.
- **Listen pose.** It reads as a 3 s one-eyed wink (Tavi 5.25-8.1, Merc 8.65-11.2). Lesson 5 has the same, so it is a series call.
- **Phone.** The 36 px labels, the 30 px kickers and the 2 px ghost need a look at phone size.
- **Colour.** I did not re-run the tritan colour gate.
- **Encode.** The lab clips are draft encodes; type is softer than in snapshots of the same frame.

Evidence is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-A-01/work/` (42 MB):
- `sheets/s1-pass-a.jpg`, `sheets/s1-pass-b.jpg`
- `crops/pass-start-pair.jpg`
- `f1/s1-40.30.jpg`
- `l5/l5-pass.jpg`
- `crops/c-neq-plus6.jpg`
- `crops/c-pills-answer.jpg`
- `f3/s3-0.00.jpg`
- `crops/c-s3-second-start.jpg`
- `m-s0*/summary.md`
- measuring scripts in `px/`

**ONE MORE PASS.**
