# Critic F-02: film-draft-02.mp4 (560.9 s, 1920x1080, 60 fps). Verification round, the last one.

**Verdict: ONE MORE PASS.** The pass can be narrow. Picture and sound are technically clean. Most of F-01's local fixes landed. Three things are still wrong. Care-adjacent lines still carry a wink. The empty-frame item was not touched: those beats are pixel-identical to draft-01. And "How did that feel?" still lands after it has been spoken.

The caller passed on no opinions, so there was nothing to ignore. Following the harness rule, I did not write REPORT.md. This text is the report. My measurements and crops are in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-F-02/`.

I compared the two drafts pixel by pixel (`drafts-diff.csv`, 5 fps). Draft-02 differs only at 1.6-15, 41-43, 52-59, 124-154, 198-203, 246-250, 278-281, 310-315, 323-450 (the hosts' faces), 415-422 and 512-513. Everything else is unchanged.

## F-01 items
1. **Held wink, including on the safety lines: PARTLY.** My eye tracker (4 fps) finds no wink on b30-b42a, b41, b39, o10 or o11.
   - Tavi still winks on 45 lines, 110 s in all (draft-01: 58 lines, 141 s). Merc winks on 17 lines, 30 s (draft-01: 19 lines, 35 s).
   - Still inside the care block: Merc winks through o13a (364.0-365.8), o13b "What if my voice flips" (370.8-372.5), o13c (391.8-393.5) and o13d "What if it felt effortful?" (444.8-446.3).
   - Tavi winks on b53 "Rest today" (502.8-505.3) and on b51 "Keep the glides comfortable" (527.5-530.3).
   - Crops: `crops/merc-winks-d2.png`, `crops/tavi-winks-d2.png`.
2. **Empty frames and repeated shots: STILL PRESENT.** These beats are unchanged from draft-01: 41-43.4, 52.0-53.7, 64.4-66, 197-205 and 317-406.
   - At 64.8 the subject spans about 18 % of the width. At 199 it is about 25 %.
   - 317-406 is still one layout.
3. **Siren strokes hiding each other: FIXED.** At 150 the "ng" pair sits above, "oo" in the middle and the trill dashes about 13 px below. Nothing is hidden.
4. **Voice types read as boxes: PARTLY.** Hatching, shared strips and the D4 line appear only at 310.6-315.0. From 268 to 310 the bands are six separate boxes with gaps.
5. **Text landing off its word: PARTLY.**
   - Fixed: promise labels at 53.75 and 56.15 (the words "warm" and "start" come at 53.66 and 56.03). The chip lands at 43.4-43.6 on "comfortable" (43.37). The care card is gone by 415.4.
   - Still late: "How did that feel?" fades in 416.07-416.4, but the voice starts at 415.48 in the MP4.
6. **Band-note beads: FIXED.** They land at 278.15, 278.6, 279.1, 279.65, 280.1 and 280.6, one per note.
7. **Lit and dimmed by brightness alone, 0-14 s: FIXED.** The hatch, "the ends" and "middle" are in by 1.8-2.0 s.
8. **The music-only file: FIXED in the brief only.** The brief now describes the file correctly; its contents are unchanged. Under b2 it reads -56 dBFS, against -20 for the mix. I measured the whooshes from stems instead.

Small items:
- 281.4 overlap: FIXED.
- Practise card's empty outline: FIXED.
- Pills sweeping in the feel pause: FIXED. They now pulse together.
- Mini clap grid on the end card: STILL PRESENT. Lesson 6's end card does the same with a mini column.
- Whooshes' 2-8 kHz lift: FIXED (details under Measured).

## Problems, ranked
1. **Winks on care lines (502.8-505.3 and 444.8-446.3 first).** A wink on "Rest today" or on "What if it felt effortful?" reads as not serious. Over 62 lines the wink has also stopped meaning anything. Fix: open both eyes for every line from b29 to b53, plus b51. Elsewhere, cap the wink at about one line in five.
2. **Sparse frames, unchanged (52-53.7, 64.4-66, 197-205, 317-406, 415.4-416.1).** These look weaker than Lesson 6, whose charts fill about 70 % of the width. Fix: land the first label or drawing at each beat's first word. Split 317-406 into three compositions: the care card full frame, then the model, then the guide.
3. **Turn-to-recap is a fade through an empty frame (461.8-463.4).** The hill fades out, "Quick check." plays over a blank screen, and the chart builds from nothing. Nothing is carried across. Fix: keep the guide's lines on screen and slide them into the recap chart, as the board's matched cut says.
4. **"How did that feel?" 0.6-0.9 s late.** Fix: start its fade at 415.3.
5. **Bands read as boxes until 310.6.** Fix: draw the overlap strips from 268, when the bands land.

## Small
- After the chip fix, 40.6-43.4 has nothing landing during "Put it where singing feels easiest".
- The "ng" pair and the "oo" line sit at equal spacing, so they read as one triple line.
- "middle" and "the ends" disappear at about 40.5 while the column stays up until 48.7.
- 184-195 is a 10.9 s low-motion run in which only the bracket drifts.

## Measured
- Holds: 5.5 s in all (0.3 s per 30 s), the longest 0.4 s.
- Single-frame events: 0.59 % of pixels at most. All fall at card fades, Merc's hop at 501.5, or the climb's semitone steps.
- Loudness: -16.0 LUFS integrated, LRA 4.3, true peak -2.8 dBTP.
- Voice onsets in the MP4 match the cue words, median +0.03 s.
- Whooshes, from stems with and without the effects:
  - 2-8 kHz lift +2.2 to +3.5 dB (F-01 measured 5.4-6.6 the same way);
  - +14 to +18.5 dB in their own band, over a near-silent bed;
  - sample peak -0.5 to +2.2 dB above the music.
- Small grey labels measure 9.1-9.7:1 contrast.
- Every voiced line shows talk arcs on its own speaker for 56-100 % of its samples.
- The doctor lines hold until 444, 1 s after they end.

## Needs a person
- Whether the whooshes and the pad can be heard on phone speakers.
- The voice stem is gated to digital silence: 17 gaps in the first 120 s. Whether that is audible on headphones.
- Whether the wink is a deliberate series trait.
- The coach's sign-off on the care, stop and doctor lines.

ONE MORE PASS

---
Saved verbatim by the lead from the critic's returned text (the critic did not write files), 12 December.
