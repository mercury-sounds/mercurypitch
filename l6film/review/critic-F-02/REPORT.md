# Critic F-02: Lesson 6 film, verification (picture and sound)

**Verdict: ONE MORE PASS.** The remaining work is small: five mechanical fixes and nothing structural. All five can go into the re-render for the final voices.

**How I worked:**
- I took every number from my own measurements. I did not read the excluded notes, and I did not use `film-0x-measure/` or `COMPARE.md`.
- I rendered nothing through lab.mjs, so the HyperFrames cache is untouched.
- I made contact sheets every 2 s, plus frame-exact crops at every flagged point.
- My files are in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-F-02/`.

## F-01 items
1. **Chapter 4's answer on mute, 255–292 s: FIXED.** "No: it changes" is filled and ticked. Yes is dimmed (4.9:1), with "a fair guess…" under it (`crop-262.5-pills.png`).
2. **Frozen screen: PARTLY.**
   - Holds total 27.8 s (was 30.5 s): 1.6 s per 30 s against a target of at most 1 s. The longest is 0.4 s.
   - The 210–240 s window is unchanged at 3.0 s. The 300–330 s window fell from 3.1 s to 1.7 s.
   - Centre-of-frame still runs of 4 s or more (host corners masked, same method on both drafts) fell from 6 runs (33.7 s) to 4 runs (19.0 s): 186.1–190.7, 281.8–287.3, 317.2–322.1 and 375.2–379.2 s.
3. **One layout for six minutes: PARTLY.**
   - New: chapter 3 reframes on each slide (184 and 200 s), chapter 4 pushes in about 1.3x at around 257 s, and chapter 5 pushes into the bracket at 304–312 s.
   - Unchanged: the same chart, the same medium-wide size and the hosts in the corners through chapters 1–5.
4. **Empty frames:**
   - 44.0–44.7 s: FIXED. The carried bead keeps moving and the line draws from 44.37 to 44.9 s.
   - 53.9–54.4 s: FIXED. The line morphs into the staircase at 54.27 s.
   - 442.8–445.4 s: FIXED. The line is on screen by 444 s.
   - 499–504 s: FIXED. The rest card lands whole at 498.6–499.4 s.
   - 455–459 s: STILL PRESENT (problem 3 below).
5. **Doctor lines, 408.8–412.8 s: FIXED.** They stand alone, centred and large (`full-411.png`).
6. **Merc off screen for b4a: FIXED.** Both hosts are on screen from about 53.0 s.
7. **Audio:**
   - Solo examples: FIXED. They run -16.6 to -17.1 LUFS against speech at -15.3 to -15.5. But see problem 1.
   - Whooshes: STILL PRESENT (problem 4).
   - `music-only.wav`: the brief now describes it correctly, so I measured the effects by mixing the `fx` stem onto it.

**Small ones from F-01:**
- 513 s snap: FIXED. It is now an eased 13 px settle from 513.05 to 513.7 s.
- Grey field in the title transition: FIXED. It now runs 40.43–40.70 s, 9 frames.
- Hook position: STILL PRESENT. It sits at the top centre, though it reads well.
- Frame 0 beads are chrome: STILL PRESENT.
- Card kickers too close to the border: PARTLY. They now sit about 22–25 px from it.
- Chapter cards are generic crossfades: STILL PRESENT.

## Shots as read
- **0–40.4 s:** static medium-wide on the chart, with the lift at 22.7 s.
- **40.4–41.0 s:** through-object bead transition into the title.
- **44 s:** the line regrows from the carried bead.
- **53.8 s:** the line morphs into the staircase.
- **Chapters 1–5:**
  - The same medium-wide chart, hosts in the corners, and crossfaded chapter cards.
  - Chapter 2 splits the frame into two panels.
  - Chapter 3 reframes as the line slides.
  - Chapter 4 pushes in at 257 s, then cuts to a text column for the mix-up.
  - Chapter 5 pushes into the bracket, then grows the board.
- **Sing it:** care column on the left, guide on the right, then the two turns.
- **Recap and end:**
  - Recap: three cards on the chart.
  - Break: the hosts alone on the floor at 485.6–487.3 s.
  - Practise cards: two beats, top-left.
  - Tease: the octave column.
  - End card: lockup and address.

## Problems, ranked
1. **The sing-along is now the loudest thing in the film (384.2–389.0 s and 419.8–424.6 s). This is new in this draft.**
   - Measured: the duet is -12.4 / -12.6 LUFS (integrated, examples stem), against speech at -15.3 / -15.5 and the solo examples at about -17. In the mix it runs -12.4 to -13.0 LUFS short-term.
   - Why it matters: the guide jumps 3 LU straight after "Sing at about speaking volume", which invites the viewer to push.
   - Fix: trim the duet by 3 dB.
2. **Frozen screen is still 1.6 s per 30 s.**
   - Fix: a continuous 1–2 % camera or room drift through every dressed hold. Above all 210–240 s, 281.8–287.3 s (the mix-up card) and 317.2–322.1 s (the board).
3. **455.6–466 s: two beads, about 45 px each, sit in an empty chart for 10 s under "A step or a leap?"** The subject fills under 2 % of the frame.
   - Fix: push in to the two beads on b45 so they fill about 60 % of the frame, and draw the bracket in place.
4. **The whooshes at the act changes** (70.7, 109.9, 164.2, 223.9, 292.6, 353.4, 442.4 and 514.8 s).
   - Measured: -25 dBFS (400 ms RMS) against the pad's -38 dBFS. In their own band they sit +25 dB over the music, with +15 dB in 2–8 kHz. The kit asks for +2 to +3 dB, and at most +4 dB in 2–8 kHz.
   - They are about 10 LU under the voice, so not loud in themselves, but they stand proud of a near-silent pad.
   - Fix: lower them 6 dB and cut 6 dB above 2 kHz.
5. **381.50 s, one frame: the care block cross-dissolves between two different line wraps.** "Stop immediately…" and the doctor lines print over themselves, and the block then jumps about 100 px up (`crop-381-careblock-frames.png`).
   - Fix: fade the old block out completely, then fade the new one in.

## Smaller ones
- **184.0 s:** the gap numbers light gold on the landing, but the letters still read C C G G A A G. They change by 185.5 s. The brief has both happen at the landing.
- **Chapter cards:** they crossfade with a ghost of the chart behind the title (`tiles-card-04.png`).
- **485.6–487.3 s:** the break is an empty floor with only the hosts. It is the intended clean break.

## Measured
- **Loudness:** -16.0 LUFS integrated, 4.6 LU loudness range, true peak -1.7 dBTP.
- **Stems:** voice -15.8, examples -16.3, `fx` -27.3 (peak -14.7 dBFS), pad -31.3, chimes -23.3 LUFS.
- **Pad:** digital silence under every line, every sound, every judged hold, the lift and both turns.
- **Single-frame events:** the cut at 40.767 s is inside the title's through-object transition. 513.07 and 513.13 s are the eased settle. Every other event changes under 1.1 % of pixels.
- **Sync:** the guide's bars start to light within 1 frame of each sung onset (384.22 and 384.83 s) and ramp up over 0.2 s. On the bead lines (line-fs, shape, line-e, compare), the threshold crossings come 1–2.5 frames after each onset.
- **Contrast:** the lowest I sampled is 4.9:1 (the dimmed Yes pill).
- **Facts:** every string I checked is in FACTS.md.

## What needs a person
- **Listen:**
  - the jump in loudness at the duet;
  - the whooshes on phone speakers;
  - whether the 4.8 s turns of room tone feel like dead air.
- **Watch:** whether one chart across five chapters holds attention now that it has pushes. Next to Lesson 5's film, which changes its figure every chapter (`l5-overview.jpg`), this one is more uniform but tighter.
- **Not checked:**
  - the sung pitches against FACTS 82;
  - the hosts' animation and the voices (excluded by the brief);
  - the re-timing to 60 fps and the final voices.

**ONE MORE PASS**
