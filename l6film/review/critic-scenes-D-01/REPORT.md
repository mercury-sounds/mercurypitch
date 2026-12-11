# Critic, scenes D (s10-sing, s11-your-turn), round 01

**Verdict: REVISE. ONE MORE PASS.**

I judged the lab clips `P/lab/s10-sing/clip-{30,60}.mp4` and `P/lab/s11-your-turn/clip-{30,60}.mp4`, plus frames, sheets and numbers I made myself. I did not use any of the builder's result files. My scratch files are in `P/review/critic-scenes-D-01/work/` (24 MB).

## Shots as read
- **353.64–355.89:** "Sing it" card over a near-black room. The hosts are small in the corners.
- **355.89–358.0:** Empty frame, then "Your turn." alone at the top left. No chart can be seen.
- **358.0–382.5:** A wide shot that does not move. A step path in a small panel sits right of centre, and a text column on the left fills up line by line.
- **382.5–383.7:** Only the guide panel scales up. The room stays still, so this reads as a zoom on one layer, not a push.
- **384.23–442.66:** The same framing throughout, with no camera move. Sweep, capsules, the path lifting, the chip, and a fade to empty rows.

## Problems, ranked
1. **10b, 355.89–358.45: the object move cannot be seen.**
   - After the card there is 0.37 s of empty screen. "Your turn." then stands alone until about 358.0.
   - The dim rows measure 1.12:1 against the background, so the chart gliding into the guide is never visible. The guide seems to appear from nothing.
   - Fix: keep the dim rows at about 1.8:1 or more (lines around 20 %) from 353.99 to 358.45. Either drop the "Sing it" card or let it hand over straight to "Your turn.", with no gap between them.
2. **Whole group: the lead subject is far too small.**
   - The guide fills about 10 % of the frame at F0 and about 24 % at F-turn. The series rule is 60–85 %.
   - The viewer's two turns, which are the payoff, play in a 768 × 374 px panel next to a column of 30 px text.
   - Fix: push to about 1.6–1.8x for sing/count/turn (384.23–395.43 and 419.84–431.04), and make the left block narrower or put it on its own HUD strip. Pull back for the feel blocks.
3. **382.50–383.70: the push has no depth.**
   - Best-fit scale from 28.80 to 30.15 s (local): guide 1.20, floor and reflections 1.00, top band 1.00, side staves 1.00–1.06.
   - The nearest layer (the floor) does not move, so this is not the push the brief asks for.
   - Fix: give each layer its own rate (floor about 1.3, staves about 1.1, far bokeh about 1.03).
4. **Too much frozen screen.**
   - S10 has 2.0 s per 30 s and S11 has 1.4 s per 30 s, against a limit of about 1 s. The longest hold is 0.3 s.
   - Several holds fall while the voice is speaking (368.94, 400.23).
   - Fix: give the hosts' idle a continuous breath, or add a slow drift to the bokeh driven by timeline time.
5. **The matched cut at 442.66 carries rows nobody can see.**
   - On the last frames the empty rows measure about 1.3:1, so the cut will read as a fade into a new scene, not a match.
   - Fix: raise the row lines to 20–25 % from 442.10, so the rows are visible as they carry across the cut.
6. **11d/11h, 402.9 onward: "enough singing for today" runs into the names.**
   - The line ends at x 860 and "fa" starts at x 880, so it reads as "today fa".
   - Fix: dim the names to ink-2 while the feel block is up, and leave a gap of 40 px or more (set the line at 28 px, or move the guide right by 30 px).
7. **"either way: just listen to the next one" looks like part of the doctor lines.**
   - It sits 13 px above the full-size doctor lines, the same as their own line spacing (11–12 px), so it reads as the paragraph's first line. It is also the smallest line on screen, though it is the instruction.
   - Fix: leave a gap of 24 px or more and set it at 32–36 px.
8. **Lit states are too subtle to read on mute.**
   - Capsules: stroke goes from 145 to 223 and fill from 17 to 31.
   - Status list: ink (16.6:1) against ink-2 (9.8:1).
   - Fix: a lit capsule becomes a filled chip, and the current status line gets a marker.
9. **11e, 408.79–412.79: the reading mark looks like a text cursor.**
   - It is a 6 × 40 px bar, and it is the only motion in a 4 s pause.
   - Fix: light each line from ink-2 to ink as the mark passes, or use a soft band the full width of the line.
10. **Blank frames between states.**
    - At 401.83, 416.33–416.40 and 434.33 one block fades out completely before the next fades in. There are 2–6 empty frames each time.
    - Fix: start the incoming block on the frame the outgoing one ends.
    - Also: the feel block's "leave up fast" (416.00) is a fade in place with no upward move.

## Small ones
- **10b, 359.6–360.4:** the do bar lights, which the storyboard does not have.
- **Holes in the left block:** a 94 px gap before the stop line lands (365.60–374.94), and a 72 px gap for "Resting? Just listen" through the whole first version. Both read as missing lines.
- **Wording of a condition:** the screen says "talking or singing is hard work"; the lesson says "feels like hard work". Use "feels like"; it fits.
- **0.4 s rule:** the block comes back at 416.40 and "Resting? Just listen" lands at 416.80, exactly on the limit.
- **Name columns:** the zigzag puts "fa" and "mi" side by side, so they read as a pair.

## Passed
- The care lines are word for word: the comfort line, stop line and both versions of the doctor lines match FACTS § 3. The conditions match LESSON.md in short form.
- Every landing falls on its word. I found the voice onsets myself (356.00, 361.00, 363.52, 369.36, 374.94, 395.77, 397.31, 401.41, 413.11, 437.97, 440.31).
- Contrast is 9.8:1 or better for all type.
- Clearance:
  - The doctor lines end at y 824 and their underline at 816, against the floor at 840.
  - Tavi's line clears "Nothing listens" by 16 px.
  - The stop line clears the small doctor lines by 35 px.
- Cuts:
  - S9 to S10 differs in 0.02 % of pixels; S10 to S11 in 0.07 % ("Listen" lights).
  - The marks fade 442.13–442.43, and the doctor lines' fade (442.31–442.65) ends on the cut.
- Determinism: the 30 and 60 fps renders are identical at five mid-motion times, with no pixel differing by more than 40.
- The short amber fade at 390.13–390.33 is linear.
- The single-frame events the measurement found are the hosts blinking.

## Measured
- S10 holds 2.0 s/30.6 s; S11 holds 2.8 s/58.4 s.
- Voice-only clip: -19.9 LUFS, true peak -1.3 dBTP.
- Dim rows 1.12:1; empty rows at the cut about 1.3:1.
- Push scales: guide 1.20, floor 1.00.

## Needs a person
- No sung guide or music exists yet, so I could not check the sing-d/sing-f sync, the count-in do, or room tone under the turns.
- Phone legibility of the 30 px care type.
- Whether a viewer who is hoarse or unwell reads the 13-line care block as reassuring or as a wall of text.

I could not write `REPORT.md`, so this text is the whole report.

**ONE MORE PASS**
