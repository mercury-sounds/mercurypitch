## Critic report: Lesson 7, verification round 02, scene group C (s08-middle, s09-types)

**ONE MORE PASS.** Two small fixes are needed, and both can be proven on one 60 fps clip and one still.

I did not write `REPORT.md` because this harness does not allow report files. Please save this text to `P/review/critic-scenes-C-02/REPORT.md`. Your message contained no opinions about the fixes, so I had nothing to set aside.

**The lab drafts are stale.** `s08-middle.html` was edited at 05:30 and `s09-types.html` at 05:26. Both lab drafts are from 05:16–05:20. I rendered and judged my own:
- `work/s08-full30.mp4`
- `work/s09-full30.mp4`
- `work/s09-step60.mp4` (the step-out, scene 0–4 s at 60 fps)

### Previous items

1. **Empty frames: PARTLY.**
   - 9e: FIXED. Lit pixels (>32) never drop below 170k from 274.35 to 274.85. The bar draws up through the fading bands.
   - 9j: FIXED. A true dissolve: both sets are about half visible at 300.37.
   - 260.02–260.22: STILL PRESENT. See problem 1.
2. **Text through the chapter cards: FIXED.**
   - Nothing stands under either title while it fades in.
   - At 258.47 the column rows and trace break around "Voice types".
   - The column side under "Why the middle?" reads luma 20 against a background of 17.
3. **9j "spans, not boxes": PARTLY.**
   - The shading is now inside each band's column and feathered.
   - The stretch is now 24 px: the names rise 24 px from 302.60 to 303.34, and it is visible.
   - It still reads as boxes. See problem 2.
4. **Sparse, frozen wide shot: PARTLY.**
   - Holds FIXED: S8 has 0.7 s in total (longest 0.2 s), S9 1.0 s (longest 0.1 s).
   - The field-line lights on "untrained/voices/sang" read, and the study's label is now 48 px.
   - The chart still fills only about 31 % of the frame (1000×638 px).
5. **Mute reading of 9e: FIXED.** The bracket and "same range" land at 275.63.
6. **Weak lights: FIXED.**
   - Singer B's rows go from 43 to 107 luma at 291.87, which is A's lit level (104–125).
   - The band fills go from 41 to 61.
   - The losing pill's text goes from 250 to 190 (281.47); S8's pill dims the same way.
7. **Whole-pixel snaps under the zoom: FIXED.** "the ends" moves from y 299.0 to 284.6 with no frame step over 0.35 px (median 0.076 px).
8. **Small items:**
   - Plates under the belief, the study's label and the kind line: FIXED.
   - The underline now sits 16 px above the next visible line: FIXED.
   - The text now ends at x 1339: FIXED.
   - The mix-up card has its push axis and fits its panel: FIXED.
   - Step-out crossings: PARTLY. Outline sides still sweep across Tenor and Alto after they have landed (260.97–261.37).
   - The wink: needs a person.

### Shots as read

- **S8**
  - 192.03: plain cut.
  - Card 04.
  - 193.9–195.1: object move to P4.
  - 195.1–218.1: wide shot, static.
  - 218.1–225.1: slow zoom (uniform scale, as briefed).
  - 226.5–227.7: eased pull-out.
  - 227.8–245.5: wide shot, static.
  - 245.5–246.3: the chart shrinks into the card.
- **S9**
  - 258.27: plain cut.
  - Card 05.
  - 260.2–261.5: staggered step-out.
  - 262.6–274.3: wide shot.
  - 274.35–274.85: dissolve that carries the frame.
  - 288.3–289.1: the split.
  - 300.0–300.6: in-place dissolve.
  - Wide shot to 308.03.
- **Cuts:** B to C, S8 to S9, and C to D (against `cut-s10/t0.00.png`) differ only by encoding noise on the chart. The hosts differ only because the snapshot stills leave them out.

### Problems, ranked

1. **S9, 260.02–260.22, centre of the frame: a blink to an empty room as Tavi starts (260.12).**
   - For 12 frames at 60 fps, only the bare column outline stands, at luma 65–70 on 17: about 2:1, under the 3:1 a graphic needs.
   - That is 5.7k lit pixels, against 31k under the card and 135k once the outlines land.
   - **Fix:** bring the bare outline up to the bands' resting chrome (sides about 200) by 260.03, or start outline 0 at 260.02.
2. **S9, 9j, 303.3 to the end: the overlap shading does not say "overlap".**
   - Four of the six bands are shaded over 100 % of their height; Bass and Soprano over 88 %.
   - What a viewer sees is six boxes with stepped grey insides (54 to 73 luma).
   - Lighter rows inside a bar already meant "comfortable span" in 9h.
   - **Fix:** drop the per-band shading. On "overlap." (303.92), draw one 2 px chrome line at y 394 across x 222–1698. That height is D4, which lies inside all six bands (FACTS 41). Light each band's fill as the line crosses it, 0.1 s apart. No note name.
3. **Lead subject fill (both wide shots), for the director rather than a builder.**
   - The S8 chart covers about 31 % of the frame.
   - The single bar in 9e–9g (274.5–288.2) covers about 12 %.
4. Step-out crossings (see item 8).

### Provisional values

| Value | Decision |
| --- | --- |
| Hairline at F-climb | Confirm |
| Soft ends, 12 px | Confirm |
| Fill 8 % at rest, 20 % lit | Confirm |
| Overlaps at 10 %, feathered | **Reject** (problem 2) |
| The single 520 px bar and its parting | Confirm |

### Measured numbers I relied on

- **Seek order:** 9 cases (the zoom, the pull, the shrink, card 04, the swap, the hand-off, the step-out, the stretch, the overlaps): 0 px differ.
- **Loudness (scratch voice only):** S8 -21.1 LUFS, true peak -1.5 dBTP; S9 -19.9 LUFS, true peak -2.3 dBTP.
- **Contrast of the ink-2 print:** "broad bands…" 9.9:1, "illustration…" 9.3:1, "same range" 10.3:1.
- **Facts:** `facts-check.py` passes. Every on-screen string I checked is in FACTS 27, 30, 38, 40 and 41.
- **Timing:** the stretch starts at 302.60 (board 302.55) and B lights at 291.55. I spot-checked these against the cue clock and did not re-run a full sweep.

### What still needs a person

- The `climb` and `band-notes` sounds and the final mix: none of them are in the drafts.
- The hosts' "wink" pose.
- Problem 1 and the line in problem 2's fix, judged on a phone in motion.
- Colour vision: the gold frame against the amber beads.

All renders, sheets and crops are in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-C-02/work/` (32 MB). The /dev/shm caches are deleted.

ONE MORE PASS
