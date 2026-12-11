# Critic report: scene group B (s05-shape, s06-far, s07-slide), component round 02 (verification)

**Verdict: REVISE (ONE MORE PASS), but only on two points.**
- Four of round 1's five problems are fixed on the pixels: the specimen panel, signature 2's gold, the push, and seek order.
- What is left: frozen screen has not moved, and S7 is still at three times the series budget. The chapter 3 card still has a bar through it.

**What I judged from:**
- the current 30 fps scene clips, S7's 60 fps clip, and my own frames and crops from them;
- 12 stills I rendered from the current source, using a copy of `tools/lab.mjs` that writes only to my work folder.

No opinion about the fixes reached me. I did not write `REPORT.md` because this harness bars report files, so save this text verbatim.

## Round 1's items (times are scene time)

1. **S6 empty right panel: FIXED.**
   - The specimen's empty rows are visible from 3.0.
   - "How many / big jumps?" lands large in the panel's middle at 15.2.
   - It switches in place to "One / big jump" from 27.53 to 27.67, and no frame draws both.
2. **S7 gold was a blink: FIXED.**
   - Up four: the numbers are full gold 19.33–20.80 (1.47 s) and back by 21.10. The letters flip 19.48–20.00; the "E" pulse runs 20.97–21.4.
   - Down seven: full gold 35.47–36.85, back by 37.20. The flips run 35.58–36.10; the "A" pulse runs 36.17–36.83, after the seventh letter has turned.
   - "Every interval": all six numbers are gold together 31.85–33.20.
3. **Frozen time: STILL PRESENT.** Round 1 measured 6.0, 3.4 and 1.6 s.

   | Scene | Frozen | Per 30 s | Under speech |
   | --- | --- | --- | --- |
   | S7 | 6.1 s (5.7 s on the 60 fps clip) | 3.1 | 2.6 s |
   | S6 | 3.5 s | 1.9 | 1.9 s |
   | S5 | 1.7 s | 1.3 | 0.9 s |

   - The longest single hold is 0.4 s.
   - The hosts register no motion in any hold, whether in a pause or while talking.
4. **Chapter cards: PARTLY.**
   - S6: the tune line under "How far" dropped from +50 to +16 levels over the background, but it still runs under "How".
   - S7: the measure dropped from +46 to +22, but it is still a hard 2 px vertical in the gap between "whole" and "tune" (x 1352, y 270–600).
   - New, S5: block 3's top edge (+17) crosses "The" at x-height.
5. **S6 push: FIXED.**
   - Bead spacing grows from 120 to 133.5 px (12 %); bead 7 moves from (1007, 192) to (1051, 166).
   - The question stays fixed while the rows grow round it.

**Small ones:**
- Seek order: **FIXED**. S7 at 59.0 seeked first and after 19.6 and 35.92 gives byte-identical PNGs; so does S6 at 54.2, first and after 25.0.
- "how far?": **FIXED**. Its ink starts at x 361 and sits 25 px from the ticks.
- S7 definition lines: **FIXED**. They stand at ink-2 and light 44.42–44.73 and 45.15–45.48, on "every" (44.415) and "by" (45.145).
- "−1" route: **FIXED**. It is on screen 45.40–46.07, about 70 px a frame at 60 fps at its peak.
- E copy over bead 4: **STILL PRESENT**, now on the board. At 42.10 it reads as one doubled bead for a frame.
- Beads poking past the band edges: **STILL PRESENT**. This is the board's geometry and negligible.
- Card title fade: **STILL PRESENT**, and it comes from the kit. It reaches 95 % in 0.27 s on an ease-out.
- S7 switch reads as a legend: **STILL PRESENT**. At 59.7 "Letters" is dimmed while the letters stand at full ink.

## Shots as read

- **S5:**
  - 0–2.3 card.
  - 2.3–4.4 static wide shot.
  - 4.4–5.6 the chart grows to 1.2x.
  - Then one static wide shot carrying the sweep (6.0–7.6), the legends, the marks, the stretches (25.35–26.53), "contour", the trace and "how far?".
- **S6:**
  - 0–2.3 card.
  - 2.4–3.6 the chart shrinks; all three places are up by 3.6.
  - Static to 17.4.
  - 17.4–25.4 slow push in, then a hold with the ring timer.
  - 27.5–28.7 pull out, then static.
- **S7:**
  - 0–2.3 card.
  - 2.4–3.4 the chart grows.
  - Then one static wide shot carrying both slides, the arrows, transpose and the switch.
- All four cuts hold the same picture across the cut.

## Problems, ranked

1. **Frozen screen: S7 worst, S6 and S5 also over budget.**
   - S7's holds of 0.3–0.4 s: 4.2, 27.0, 31.9, 32.6, 42.3, 45.9, 57.1. The ones at 31.9 and 32.6 are the gold hold itself, while Merc speaks.
   - What a viewer sees: a still chart and two stock-still hosts while Merc talks.
   - Fix: first give the hosts an idle that registers, about a 2 % breathing scale plus blinks. This belongs to the hosts' pass, and the series rule assumes it. Then re-measure.
   - If S7 is still over about 1 s per 30 s, run one slow sheen across the six gold numbers from 31.9 to 33.2.
2. **S7 card, 0.4–2.2: a bar between "whole" and "tune".**
   - Fix: under a card, take the measure and its ticks to 0.
   - Also take S5's lit blocks down to the rims' 10 %.
3. **S7 29.23–29.38 (new, small): "+4" lands 0.1 s after the seventh arrow, 36 px from it.**
   - Fix: start the arrow run 0.3 s earlier, or land "+4" with the rows on "semitones".

## Measured and passing

- **Cuts** (pixels changed by 24 or more):
  - S4→S5: 19
  - S5→S6: 152, hosts excluded
  - S6→S7: 119
  - S7→S8: 30
- **S7's last frame** holds HANDOFFS' B-to-C list.
- **Contrast:** ink-2 type measures 8.5–9.6:1.

## Needs a person

- **Sound:** no sung tune or music exists yet.
- **Phone:** whether the ink-2 to ink lift (189 to 245) and the stretches' +30-level brightening read on a phone.
- **Hosts:** the hosts' passes were being re-rendered while I looked.

Scratch work is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-B-02/work/` (measure runs in `m-*`, seek and cut stills in `lab/`, and the scripts in `tools/`).

**ONE MORE PASS**
