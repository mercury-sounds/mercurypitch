Saved by the lead from the critic's returned text (the critic wrote no files), 3 December 2026.

# Storyboard critic 02 (verification, the last): Lesson 7, "Slides, sirens and your range"

**Verdict: ONE MORE PASS.** It is a short pass on the board's rows and HANDOFFS numbers, with no restructuring. Nothing in it needs a third critic if the two scripts are re-run and the component rounds check problems A1 to A9.

Four notes first:

- **No report file.** My instructions bar report files, so I did not write `REPORT.md`. Please save this text verbatim to `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/storyboard-02/REPORT.md`.
- **Length.** This runs past my 600-word limit; the brief asks for everything now.
- **Barred files.** I read none of them. The brief gave no opinions to ignore.
- **Interpreter.** The brief's interpreter (`l5film/.venv/bin/python -I`) has no PIL, so `board-geom.py` cannot import there. I ran it with the system `python3 -I`, as the board itself says. `board-sweep.py` ran under both.

## What I checked, and what held

- **Word keys.** My own parser matched all 243 "on 'word' (time)" keys to `board-cues.json` within 0.035 s.
- **Type boxes.** I measured 58 strings from the font files with my own code. All agree with HANDOFFS to the pixel, including the four capsules (1,190 px), the doctor lines (x 420 to 1500) and "9 of 24 semitones" (x 364 to 744).
- **Slowest corners.** All six reproduce: 107, 8.5, 11.0, 10.7, 118 and 51 px a second.
- **Frame 0.** My grab of Lesson 6's draft 03 at 524.60 matches the storyboard-00 still (PSNR 49.7 dB, a re-encode) and HANDOFFS' pixels.
- **Scripts.** Both pass (60 stills, 67 moves, 7,016 frames; 137 landings; 137 silences). Their bookkeeping is honest, but two things they cannot see are in problems A5 and A8.

## Previous report, item by item

| # | Item | Status |
| --- | --- | --- |
| 1 | Sing it, 314.6–340.9 | FIXED. Rings r 18 at 48 px, one always drawing, "Nothing listens" at 312.80. Side effects in A4 and B. |
| 2 | After the turn, 405.6–444.6 | FIXED. Guide hidden 406.225–444.40, row at 48 px, doctor lines Inter 40. New: B1. |
| 3a | 8f hairline | FIXED. It stops at y 230; the tick is y 144–150; the print is y 166–196. |
| 3b | 11i label | FIXED. 14.9 px by my arithmetic at the label's corner (866, 443). |
| 3c | 5d, 5e plates | FIXED. |
| 3d | Title and 12e | FIXED. Column up 49.23–49.53; bar from 475.40. |
| 3e | Parked bands | FIXED. The bands leave 274.25–274.65, which empties the frame (A9). |
| 3f | 9h labels | FIXED. They leave 287.93–288.23; the split starts 288.30. |
| 4 | Holds | PARTLY. See A5. |
| 5 | Chapter 2 anatomy | PARTLY. Size is fixed (panel x 700–1700); the gloss now stands 2.7 s (A2). |
| 6 | Chapter 1 care card | FIXED. 93.56 to 105.865. |
| 7 | Landings in short moves (8g, 9i, 11g, 1b) | FIXED, all four. |
| 8 | Turn's last 2.0 s | FIXED. F-sing holds to 405.025. The coach's sign-off is still owed. |
| 9 | 12b, 1h, 11n | FIXED. Stands of 3.4 and 1.6 s; a 0.4 s rest; 3.44 s. |
| 10 | Stroke code | FIXED. Residue in A7 and B. |
| 11 | 5a–5b | FIXED. |
| 12 | Cold open pacing | FIXED. |
| 13 | One move five times | FIXED as asked. S5 and S6 are still both push-and-return, and the `siren` push's slowest corner fell from 10.2 to 8.5 px a second. |
| 14 | Mix-up label | FIXED. 12.5 px to the gold frame. |

Small ones:

- **Frame 0 hollow:** PARTLY. The upper right is empty to 3.17, and the three beads stand to 6.29, both by decision.
- **8b–8c:** FIXED, but it caused A1.
- **10b empty room:** FIXED.
- **11n:** FIXED.
- **12e–12f:** PARTLY. 61 % holds only after 485.9; before that one 260 px bar stands for 9.7 s.
- **7d bead:** FIXED. The top end reaches y 61.
- **Amber on 1k and 11c:** FIXED.
- **Ink before voiced (three):** FIXED.
- **194.68 band light:** FIXED.
- **9b–9c:** FIXED, by a hidden jump (A6).
- **Two pitch scales:** FIXED.
- **11l:** FIXED.
- **22 words:** FIXED. I count 20 at 228.66 and at 240.5.
- **245.48 stagger:** FIXED.
- **240.31 slice return:** FIXED.
- **Baselines and left edges:** FIXED.
- **"Nothing listens" sizes:** FIXED, and it created A4.
- **Staff over the column:** FIXED.
- **Both text errors:** FIXED.
- **Words:** unchanged (locked).

## Shots as read

I read the shots as the board's lines say, with four differences:

- **S5 and S6** are the same move twice (slow push, pull), though the camera plan says neighbours do not share one.
- **9e–9g and 12e** read as one small bar in an open frame, not a filled feature beat.
- **11j, 11l and 11m** read as a title and a row in the top third.
- **6k** reads as two lines in a mostly empty panel.

## A. Must change before the build, most severe first

1. **8c, 200.60–204.03 (`b19`): the gauge stands 3.4 s without its small print.**
   - Wrong: the empty bar now draws on "study," and the print lands on "quietest". BRIEF's "Must never appear" names "the gauge without its small print", and § Codes says "for as long as it is on screen".
   - Fix: land the print as the bar finishes (201.40) and keep the three words on 204.03. That makes 14 words standing.

2. **6g, 131.88–134.61 (`b13`): the lesson's one anatomy gloss stands 2.7 s, and the arrow never rests at size.**
   - Wrong: "soft palate: / the back of the roof / of your mouth" is nine words, seven of them at ink-2. It lands at 131.88 and the panel starts shrinking at 134.60. The arrow through the nose finishes at 134.61. In v1 the gloss stood to 142.6.
   - Why it matters: "so the sound leaves through your nose" is the sentence the drawing exists for.
   - Fix: ease back 135.30–135.96 and bring the chart up 135.50–135.80. The head starts at x 584, left of the panel's x 700, so nothing is covered. The gloss gets 3.4 s and the arrow 0.7 s.

3. **1h–1i, 37.40–37.90 (`b4`): signature 1's last beat is lost.**
   - Wrong: the slice sets down in the lit band at 37.60, and the band dims to 25 % from 37.60. "Settled in the lit middle" has no frame of its own, and Merc then says "put it where singing feels easiest" over a dimmed band.
   - Fix: the two words hide at 37.60 as now (they cannot ride the pull). Hold the band and hatch at full until the chip lands, and dim them 38.95–39.25.

4. **10b–11i, 336.84–405.64: three lines read as one sentence.**
   - Wrong: "Nothing listens / listening along? / watch the line" share one face, size, colour and left edge (baselines 720, 770, 814). They stand 69 s, through the viewer's turn. "Nothing listens" also floats alone for 1.8 s before the card lands above it.
   - Fix: make "Nothing listens" the section's kicker: Mono 30 at (120, 110), landing at 312.80. That slot is empty through S10 and S11. The listener's two lines keep their place.

5. **Holds: three things the ledger cannot see.**
   - **The reading line (11k).** HANDOFFS has it "growing with the voice", so it stops when he does: 421.95–422.56 and 423.04–423.63 are holds of 0.6 s. The sweep books 417.08–433.26 as one event. On lines 2 and 4 it also shares its row (y 572, y 692) with the underline. Fix: its x runs linear in time from each line's first word to its last, and where a phrase is underlined it becomes the underline.
   - **The film's first 0.6 s.** Only the idle moves, and `open` is a mark, not a pause. Fix: Tavi turns to Merc 0.15–0.55.
   - **Covers smaller than the idle** that critic 01 measured as a hold:
     - 62.85 and 70.85: an r 12 bead swelling.
     - 170.91: a 1 px line lighting.
     - 355.55: two r 8 rings.
     - 374.41: an r 7 head lighting.
     - 437.71: "the line's place opens", which draws nothing.
     - 518.17: two words going from ink-2 to ink.
     - 520.60: a 50 x 24 px glyph.
     - 539.77: two r 14 rings.
     - Fix: pair each with a light on a large thing now, or accept that the first render will list them.

6. **9a–9b, 258.32–260.20: the column jumps 540 px under a chapter card.**
   - Wrong: HANDOFFS re-places it "hidden" from x 760–934 to x 222–438. § Persistent actors says "every change happens on screen, never under a chapter card". The dim figure's exit has no time.
   - Fix: bring the outline up at the card's place (x 760–934) at 260.02 and step the six outlines out from there, 0.4 s each. Fade the dim trace out 259.3–259.6.

7. **The head's path between hills is unwritten (11e–11g, 10b).**
   - Wrong: row 11f says it "hops up to its start" (383.90–384.20). From Merc's hill's end that is 994 px on screen in 0.3 s, beside two labels, one landed 0.11 s before. The sweep books "lights at her start", and `board-geom.py` has no such move. 11g's "parks at its start" and 10b's "the note lands" have no exits either.
   - Fix: the head fades at a hill's end (0.3 s, linear) and comes up at the next start. Say so in all three rows.

8. **The gauge's bar, 204.03–244.80: the film's tightest pair may be 10.7 px.**
   - Wrong: `board-geom.py` models the bar with no outside stroke. If the kit strokes it outside, as it does pills and panels, "push" (descender to y 107.3) is 10.7 px from it, not 12.7.
   - Fix: write "stroked inside y 120–144" in HANDOFFS, or set the row's baseline to 98.

9. **9e–9g, 274.8–288.2, and 12e, 475.4–485.1: one 260 px bar.**
   - Wrong: the subject is 690 px (36 %), then 868 px (45 %), and in the recap 34 %. The fill table lists only the split state.
   - Fix: draw both singers' bars together as one 520 px bar that parts down its middle, or enter both beats in Open 4 as exceptions.

## B. A component round's stills can settle

1. **11j, 11l, 11m (17 s):** the feel block spans y 152–406, with 240 px of dead band under it. Try the block 100 px lower (question 300, row 400, slot 498, doctor lines 600–780).
2. **6k:** 686 x 120 px of content in a 1000 x 480 panel for 8.4 s. Set the "?" at r 90 and the question at 64.
3. **Guide head:** at r 7 it exactly fills the pair's 14 px channel (0 px of air, and −0.5 when lit). Try r 5.
4. **Echo rings on the care card:** they reach r 36, the neighbours begin at 30, and ring 1's reaches the card's edge. Stop at r 28.
5. **Tavi's six looks:** the card is about 11 degrees from Merc as she sees them. Rest her on the guide so the look reads; the row and the hosts' table disagree on where she returns.
6. **12a, 451.83–452.70:** "QUICK CHECK" stands over the noticing question, and the gliding lines (about 20 % ink) pass under its last 170 px. Have the lines leave 452.00–452.30 and the kicker land at 452.35.
7. **9g and 9h:** a singer's bar "lights" by its fill. Light its outline instead (BRIEF: no span as a lit fill).
8. **Branch lines:** "one gentle siren, done" stands 1.65 s; land it on "That's" (441.62). "rest before you sing again" stands 1.74 s; hold it to 441.0.
9. **7a:** the grown panel's left edge (x 700) crosses card 03's title. Hide the panel under the card.
10. **F-listen:** a 36 x 8 px corner of hatch sits in Tavi's keep-out. Mask it.
11. **`siren` push:** at 8.5 px a second it is 0.5 over the rule. Watch its clip first.

## Errors in the board's own text

- 11g and HANDOFFS: "baseline 30 px under the hill's low line". It is 30 px above it (426 against 456).
- Build checks and Provisional: the 12.5 px pair in 12d is "middle", not the "9 of 24" label (that one is 36 px clear).
- "Nothing on the guide is dashed": her two questions' underlines are.
- The fill table counts the key into 6g to 6k and the doctor lines into 11j to 11m.
- BRIEF still says "dashed hill", "fades at its end", "six small marks" and "gold bracket". Later critics are handed BRIEF, so add one line that the board's departures win.

## Words (locked)

Nothing new; critic 01's four stand.

## What needs a person

- **Coach:**
  - The turn's hold.
  - 11a's silent glide as a model before the model.
  - Dashes on the "Effortful" capsule, a doubt mark on a viewer's answer.
  - A reading line moving under medical guidance.
- **Director:**
  - The column changes look five times in 75 s (0, 7.36, 37.60, 49.23, 74.49).
  - 113 s of still camera (227.74–340.91).
  - The care card landing on "On purpose:".
  - Hosts pinned under a 1.3x push.
- **Devices:** the pair's 2 px lines, the 1 px hairline with its 80 px gap to the tick, the hatch and the plates, at 390 px.
- **Sound:** as critic 01 listed.
- **Not judged:** whether any light registers on `measure.py`; the final voices, which move every gap.

My scratch work is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/storyboard-02/work/` (`m.py`, `keys.py`, `diff.py`, the scripts' outputs and two Lesson 6 grabs).

**ONE MORE PASS.**
