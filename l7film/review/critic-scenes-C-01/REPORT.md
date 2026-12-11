## Critic report: Lesson 7's film, component round 01, scene group C (s08-middle, s09-types)

I did not write `REPORT.md`: this harness does not let me write report files, so please save this text to `P/review/critic-scenes-C-01/REPORT.md`. My scratch files are in `P/review/critic-scenes-C-01/work/` (24 MB). Your message gave no opinions about the work, so I had none to set aside.

## Verdict: ONE MORE PASS

Timing, determinism and both cuts into and out of the group are clean. The problems are in the transitions and in readability: two frames that empty out completely mid-speech, text running through text as both chapter cards arrive, and chapter 5's closing figure, which does not read as "spans, not boxes".

## Shots as read

**S8**
- **192.025:** plain cut. Frame 0 is S7's still pixel for pixel on the chart; the hosts are one idle step on.
- **192.03–193.78:** card 04, full-frame type over the dimmed column.
- **193.90–195.10:** WS, static. Object move: the column moves to P4 and its lines run out.
- **195.1–218.1:** WS, static. Belief, the study's label, gauge, pills, ring timer, her tag.
- **218.1–225.1:** slow zoom in, a uniform 8 % scale (no parallax, hosts and pills fixed), toward a medium shot on the column and trace. It reads as a zoom, not a push, as briefed. Neither host sings or shows arcs.
- **226.6–227.8:** eased pull back to the wide shot.
- **227.8–245.5:** WS, static. Kind line, chip and tie, "least", the slice's return.
- **245.5–246.3:** object move: the chart shrinks into the mix-up card. The clear-out, then panel with shrink, then type, read in sequence.

**S9**
- **258.27:** plain cut, pixels identical (the complete card).
- **258.3–260.0:** card 05.
- **260.0–261.7:** staggered object move: six outlines step out of the column.
- **262.6–274.2:** WS, static. Names and beads; no host sings.
- **274.4–274.85:** **reads as a dip to an empty room, not a carry.**
- **274.8–288.2:** WS, static. One bar, pills, two labels.
- **288.3–289.1:** object move: the bar parts down its middle. Reads well.
- **289–299.5:** static. Brackets, labels, summary.
- **300.0–301.0:** "the swap" **reads as fade out, empty frame, fade in.**
- **301–308.03:** WS, static. Six bands, the overlaps, three texts in the shelf.

## Problems, ranked

1. **S9 empties the frame twice mid-speech.**
   - 274.64–274.81: about 5 frames with nothing in the chart box (lit pixels fall from about 30k to about 110), on "Two singers". The bands are out by 274.70; the bar starts at 274.84.
   - 300.29–300.49: about 7 frames empty, then the bands stay faint until about 300.6, on "A voice type".
   - 260.04–260.13: near-empty again, as card 05 clears before the column outline comes up.
   - Fix: overlap each pair so neither falls below about 40 % alpha at the midpoint. Start the bar's draw-up at 274.45. In 9j bring the bands in from 300.00, or slide the two bars into the Alto and Mezzo-soprano places. Start the column's come-up at 259.85.
2. **Text runs through text as each chapter card arrives.**
   - 192.09–192.24: "04 Why the middle?" fades in over "middle", the "range" chip, "varied by several semitones" and "one study…".
   - 258.34–258.47: "05 Voice types" fades in over "“Twinkle”: 9 of 24 semitones", the gold slice, "least" and the trace.
   - Once settled, the dim band's fill edge (x 934) slices card 04's title between "th" and "e", and the dim column box and trace arc sit behind "Voice types" (258.8–259.6).
   - Fix: hide the labels linearly over 0.12 s from the cut and start each card's alpha at cut + 0.15. Take whatever crosses the title's ink to 0, as S4 does.
3. **9j does not read as "spans, not boxes".**
   - The five overlap fills are hard-edged rectangles (luma steps from 23 to 40 with no feather). Because they run centre to centre, they join into one staircase.
   - The 12 band sides pair up across the 36 px gaps rather than across each 216 px band.
   - Under "a label, not a box", the most box-like thing on screen is the shading.
   - The 8 px soft-end stretch (302.37–303.30) cannot be seen.
   - Fix: shade the shared rows inside each band's own column (fill from 2.5 % to 12 %, feathered 12 px), never across the gap. Raise the bands' resting fill. Drop the stretch, or make it 24 px or more.
4. **8b to 8e is a sparse, nearly frozen wide shot (195.1–218.1, about 23 s).**
   - What is on screen: a 280 px column, one line of 32–36 px type, and 12 % hairlines filling the right two-thirds.
   - Holds: S8 5.6 s (2.5 s per 30 s), S9 4.6 s (2.8 s per 30 s), against a target of 1 s per 30 s.
   - Nothing but Merc's mouth moves from 201.66 to 204.03, including a 0.4 s hold at 203.53 inside speech.
   - Fix: set the study's label at 48 px in the field, and key a light along the field's lines to "untrained voices" and "sang".
5. **Mute reading of 9e/9f.** The predict's question is not on screen, and nothing says the bar is a range; it reads as a striped box. Fix: a chrome range bracket with "same range" on the bar, lit on "range." (275.93).
6. **Lights too weak to see.**
   - Singer B's bar outline goes from 77 to 85 luma, still below Singer A's resting 93. It is invisible, and the frame holds 0.4 s at 291.77.
   - In 9c a band's sides light only from 205 to 236.
   - The losing pill dims only its outline; its text stays at full ink (225.43, 280.70).
   - Fix: light B to A's lit level, light the bands' fill rather than their sides, and take the losing pill's text to ink-2.
7. **World type snaps by whole pixels under the slow zoom.** "the ends" makes 15 vertical 1 px snaps, about every 0.46 s, between 218.4 and 224.9. Its horizontal motion is sub-pixel (median 0.11 px a frame). This breaks the sub-pixel rule. Fix: position the type layer by transform with fractional y.
8. **Small ones.**
   - The field lines run behind the belief, the study's label and the kind line with no plate.
   - The belief's dashed underline (y 554) sits 6 px over a field line (y 560).
   - The study's label and the belief run past the field's end at x 1420 mid-phrase.
   - During the step-out, closed boxes fly through bands that have already landed (260.6–261.5).
   - The mix-up card's trace has no axis left, and the card's right third is empty.
   - At 240 the listening pose reads as a wink (196.0, 217.2, 242.0, 261.3). It may be the series' own pose; a person should decide.

## Provisional values

| Value | Measured | Decision |
| --- | --- | --- |
| "push" over the gauge's bar | 13 px at F0, 14 px at F-climb; reads as the gauge's name | Confirm |
| "middle" beside the gold frame | 13 px | Confirm |
| Hairline at F-climb | Reads at full size; almost gone at 390 px wide, where the fill end carries the meaning | Confirm (1.5 px optional) |
| Bands' soft ends and shaded overlaps | See problem 3 | Reject as built |
| "Mezzo-soprano" over its band | 16 px to the band's sides, 14 px to the overlap fill | Confirm |

## Measured numbers I relied on

- **Timing:** about 45 landings each start within 0.01–0.10 s of their keyed words in the cue clock. One exception: the bands leave about 0.15 s later than the board's 274.25–274.65.
- **Fades:** landings fade in linearly over about 0.2 s.
- **Determinism:** `seek-order.mjs`, 10 cases across both scenes (the zoom, the pull, the shrink, the step-out, the split, the swap), 0 px differ.
- **Climb zoom:** "more" travels 51 px over 7 s; the slowest corner works out to about 10.7 px/s.
- **Cuts:**
  - B to C: the lossless stills are identical on the chart; the drafts differ only by encoding noise on text edges.
  - S8 to S9: identical frames.
  - S9's last frame matches HANDOFFS' C-to-D cut; the shelf's three texts sit on baselines 741–742.
- **Loudness (scratch voice only):** S8 -21.1 LUFS, S9 -19.9 LUFS.

## What I could not judge

- The `climb` and `band-notes` sounds are not in the drafts, so the note steps, the bead lights and the "no host sings" stretches could only be checked against the cue clock, not heard.
- The final voices and mix.
- The overlap shading and the 390 px reading on a real phone in motion.
- Colour-vision checks on the gold frame against the amber beads.

ONE MORE PASS
