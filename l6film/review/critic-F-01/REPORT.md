# Critic F-01: Lesson 6 film, full film with sound

**Verdict: ONE MORE PASS**

I read none of the excluded notes, did not use `review/film-01-measure/`, and rendered nothing through lab.mjs, so the HyperFrames cache is untouched. Contact sheets are at 1 s intervals rather than 0.2 s, to save budget. I made dense sheets at the transitions and the flagged events. All my measurements and crops are in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-F-01/` (`measure/`, `crop-*.png`, `full-*.png`, `centre-freezes.txt`, `cues-table.txt`).

## Shots as read
- **0–22.7 s:** static medium-wide on the chart, hosts in the corners. There is a push-in at 13–14 s and the pills land at 18–20 s.
- **22.7–24.1 s, the lift:** the line slides six rows in 0.8 s with an ease and leaves a ghost behind. It lands before the tune starts at 24.2 s.
- **28–39 s:** the labels land, the hook appears at the top of the frame, and the gold pairing comes in at 38 s.
- **40.3–41.0 s:** a through-object transition. A glossy bead flies to the lens, a grey field fills the frame, and the bead flies out onto the title's row of notes.
- **44–53 s, promise:** the line regrows from a single bead, with no hosts on screen.
- **53.6–54.4 s:** the chart dissolves to an empty chart and the staircase grows on it.
- **Chapter cards** (71, 110, 165, 225, 293 s) and "Sing it" (354 s): plain crossfades over a dimmed room.
- **Chapters 1, 3, 4, 5 and the recap:** one static medium-wide layout of the chart, in the same place at the same size, with the hosts in the corners.
  - Chapter 2 splits the screen into two panels.
  - Chapter 4 pushes in at 265–268 s, then shrinks the chart into a thumbnail beside a text column.
  - Chapter 5 grows a board along the bottom.
- **Sing it:** care block on the left, guide on the right, a push into the guide at 384–390 s, then both turns.
- **The rest:** at 485–487 s Merc hops across an empty floor. The practise cards sit top-left and top-right. The tease is an octave column. The end card shows the lockup and the address.

## Problems, ranked
1. **255–292 s, chapter 4's answer reads wrong with the sound off.**
   - The tick sits centred in the gap between "Yes: most notes are the same" and "No: it changes" (`crop-262.5-pills.png`). Neither pill is emphasised, and "a fair guess: most notes did match" sits under Yes.
   - Read left to right, that says "Yes ✓", on the lesson's main misconception.
   - Fix: fill the No pill (ink fill, obsidian text), put the tick inside it, and dim Yes to 50 %. Or stack the pills vertically, as the cold open does.
2. **Too much frozen screen.**
   - Measured: 30.5 s in total, 1.7 s per 30 s against a target of at most 1 s. The worst windows are 210–240 s (3.0 s) and 300–330 s (3.1 s).
   - With the host corners masked out, nothing large changes in the centre of the frame for 6–9 s at 83–99, 185–195, 300–308.5, 169–175 and 375–381 s. Only small label fades and the hosts' idles carry those spans.
   - Fix: give every dressed hold a slow 1–2 % camera drift or settle (the reference RULES, item 8).
3. **One layout runs for about six minutes.**
   - The same framing of the chart covers chapters 1, 3, 4, 5 and the recap, and the camera hardly moves. Lesson 5's film changes its figure and framing from chapter to chapter. This one looks weaker beside it.
   - Fix: vary the shot size per chapter:
     - Chapter 3: the camera follows the slide, up four rows and then down seven.
     - Chapter 4: push to a close-up of the two traded gaps on b22 (255.5 s), not at 265 s.
     - Chapter 5: push into the C–G bracket at 297–311 s and pull back for the board.
4. **Empty frames before content lands:**
   - 44.0–44.7 s: one bead on a bare chart. Fix: carry the title's bead straight into the whole line.
   - 53.9–54.4 s: the chart sits empty. Fix: morph the line into the staircase instead.
   - 442.8–445.4 s: a bare grid while "Quick check" and "I sang the line from C" are spoken. Fix: land the C line with the grid at 443.1 s.
   - 455–459 s: two beads in an empty chart. Fix: push in on them.
   - 499–504 s: the rest card shows only its heading before "Rest today" lands. Fix: land the card whole.
5. **408.8–412.8 s: the doctor lines are not alone.**
   - The brief asks for them at full size, alone, for 4 s. On screen they share the frame with the feel pills, the guide, the do labels and "Nothing listens", and a highlight sweeps through them with no voice (`crop-411-rest-and-44-promise.png`).
   - Fix: clear everything else, set the lines centred and large, and drop the sweep.
6. **53.8–60 s: Merc voices b4a while off screen.** Only Tavi is visible, and Merc enters at 60 s. The promise (44–53 s) has no hosts at all. Fix: bring Merc in by 53.5 s.
7. **Audio.**
   - `music-only.wav` does not hold what the brief says it holds. It carries only the pad, the room tone and the chimes. Under every sung example it sits at -55 dB, against -21.4 dB in the `examples` stem. At the act changes the `fx` stem's whoosh (-31 dB average, -15 dBFS peak) is missing from it. So `audio.md` flags every voice line, and effects against the music cannot be judged from that file. Fix: re-export it as pad, room tone, chimes, `fx` and `examples`, then measure again.
   - Measured against the pad stem itself, the whooshes sit about 11 dB over it on average and +15 dB in 2–8 kHz. That is far above the kit's +3 to +4 dB, though still about 13 dB under the voice.
   - The sung examples run 3 LU under the speech (short-term -18.7 to -20 LUFS against -15.5 to -16.5). In a lesson the viewer has to hear, raise the `examples` stem by 2–3 dB. Its peaks are at -14.3 dBFS, so there is headroom.

## Small ones
- **513.03 s:** both practise cards snap up 3 px in one frame when the Leap card's content arrives (`crop-513-snap.png`). Fix: reserve the card's height from the start.
- **40.567–40.700 s:** the grey field of the title transition lasts 4 frames (0.13 s). The reference films hold it for 0.2–0.35 s.
- **Hook position:** the hook lands at the top of the frame, not in the "?"'s place as the brief asks.
- **Frame 0:** the beads are chrome. Lesson 5's last frame has them lit blue, with the hook on screen. This weakens the continuity between the two films.
- **499–514 s:** the rest card's kicker sits about 15 px from the card's top border.
- **Chapter cards:** all five, and "Sing it", are generic fade-ins.

## What I measured
- **Loudness:** -16.1 LUFS integrated, 5.1 LU loudness range, true peak -1.5 dBTP. Every voice line peaks at -2.0 to -2.1 dBFS. The sing-along runs at -14.3 LUFS short-term.
- **Sync:** in line-c, each bead lights within 2 frames (67 ms) of its note onset, all seven of them.
- **Longest still stretch:** 0.4 s.
- **Contrast:** the lowest I sampled is 5.0:1 ("enough singing for today"); the doctor lines are 8.8:1.
- **Single-frame events:** the cut at 40.767 s is inside the through-object transition and reads as part of it. All other events are under 1.1 % of pixels.
- **Facts:** the strings I checked are all in FACTS.md, including "Interval Trainer and Leap are free", "Settings › Singing Voice Range" and "then tap Shape, then Leap".

## What needs a person
- **Listen:**
  - What the whooshes sound like on phone speakers.
  - Whether the examples sit level with the voice.
  - Whether the 4.8 s turns, which drop to about -52 LUFS, feel like dead air.
- **Watch:** whether a nine-minute film on one layout holds a first-time viewer.
- **Not checked:**
  - Sung pitches against FACTS 82; I measured timing only.
  - Sync beyond line-c, which I checked only on the 1 s sheets.
  - The quality of the voices and the hosts' animation, which the brief excludes.

**ONE MORE PASS**
