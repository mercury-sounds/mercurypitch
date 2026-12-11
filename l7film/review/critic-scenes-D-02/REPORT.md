**Verdict: SHIP.** What is left are three small things a builder can remove (A to C below). None of them needs another critic round.

I did not write `P/review/critic-scenes-D-02/REPORT.md`, because this harness does not allow report files, so this message is the report. My scratch work is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-D-02/work/` (36 MB). I removed the /dev/shm cache I made.

The brief passed on the builder's claim that only the feel light changed after S11's draft. I did not take that on trust. I took 15 snapshots of the current S11 file, mid-pull included, and all of them match the draft: at most 34 pixels differ by more than 40, outside the hosts. I also took 4 S10 snapshots out of order, and they match S10's draft (0 to 6 pixels), so seek order holds.

**Previous report**
1. Late exits in the pull: **FIXED.** The tag goes 405.39 to 405.59. The label and the listener's line are gone by 405.64, and the card leaves by lines 405.69 to 406.02. "Your siren" goes 406.02 to 406.29, and the question lands from 406.36 on a clear frame.
2. Amber lights in 11a to 11c that are not on the board: **FIXED.** Only the board's lights remain: 355.6, 358.1, 374.4 and the model. A new one in S10 is item A.
3. "Sing it" over the bands: **PARTLY.** Nothing crosses the title's ink, and the fills, names and shelf are gone by 308.13. Item B is what is left.
4. Near-empty room: **FIXED.** All 25 lines are whole at 309.83, and there is no hatched box.
5. The `feel` light: **FIXED.** The capsules fill in turn from 410.9 to 412.2, and the only holds are 0.1 s.
6. Tavi's looks: **PARTLY.**
   - Her first look is now a lean, but it starts at 320.20, 0.7 s before the fill. With one eye shut it reads as a wink.
   - Her looks 2 to 6 are still small pupil shifts.
7. Empty space under the feel block: **PARTLY.** The capsules are now 56 px type and 96 px high, 69 % of the width. The lower 40 % of the frame stays empty from 406.3 to 413.7 and from 434.6 to 444.6. Director's call.
8. Answer above its question: **FIXED.** The answer is now under the question, 27 px clear of the dashes.
9. The "ng" tag: **FIXED.** It has a plate, and at F-sing it stands on its own line.
10. The head's fade: **FIXED.** It visibly shrinks, from about r 7.5 at 403.1 to about r 4 at 404.9. `measure.py` still flags 0.1 s and 0.2 s, which nobody will see.
11. Room particle behind the hill's apex: **STILL PRESENT**, 341.39 to 341.79.
12. Lead subject at 17 to 37 % of the frame: **STILL PRESENT.** Director's call.

**Shots as read**
- 308.03 to 309.78: type card, F0, static. The guide's lines draw in under it.
- 309.78 to 340.89: wide shot, F0, static. Plain cut into S11; only 87 particle pixels differ.
- 340.91 to 342.31: push-in with parallax, which reads as a dolly. Then a medium-wide shot at F-turn, static.
- 391.25 to 391.85: the two amber pairs converge into one chrome pair. 391.85 to 393.05: push-in to F-sing, which stays static through the turn.
- 405.025 to 406.225: pull-out, then the feel block, static. The guide comes back at 444.3, and the matched cut is at 451.36.

**New, worst first**
- **A. S10, 318.74 to 319.43, Merc's hill: an amber light that is not on the board.** The whole pair lights on "Choose listening" (line brightness 106 to 212 and back to 120). It then rests slightly brighter until it drops back in one frame at 324.70 (118 to 106). Amber means a host is singing, and here it draws the eye off the care card just as the first ring starts (319.70). Fix: delete the tween and what it leaves behind.
- **B. S10, 308.13 to 308.33, centre of the frame.** Tenor and Alto lose their fills but keep their side strokes, which fade from luma 206 to 45. The stroke at x 942 is cut around the title's box. For about 0.2 s, bare hairlines frame the title as it arrives. Fix: hide those two bands whole, strokes included, from 308.03 to 308.13.
- **C. S11, 354.59 to 355.09: the guide's 25 lines light, and that is not on the board.** They rise from 32 to 65 on "have to". Fix: remove it, or add it to the board.

**What I measured**
- Holds:
  - S10: 0.2 s in all, longest 0.1 s.
  - S11: 2.8 s in 110.5 s, longest 0.2 s.
  - None of 0.4 s or more inside speech.
- The C-to-D cut: S9's last frame against S10's frame 0, no pixel differs by more than 40.
- The D-to-E cut: S11's last frame against frame 0 of S12's 60 fps clip, 2 pixels differ. The 25 rows sit at y 120 to 638, luma 71 on a ground of 20.
- The 60 fps clips of the second push and the pull have no pops. The small jumps in the pull are the hosts' 30 fps video.

**What needs a person**
- Sound: the draft has only the voice, and no music, sung tune, effects or room tone exist yet.
- Whether the hosts' one-eye-shut "look" is meant to read as a wink.
- How the 2 px pairs and the 10 % guide lines read on a phone.
- S12 itself, which its own critic covers.

**SHIP**
