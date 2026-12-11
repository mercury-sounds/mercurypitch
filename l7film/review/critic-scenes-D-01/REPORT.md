**Verdict: REVISE (ONE MORE PASS)**

The caller's message gave only file paths and no opinions about the work, so I had nothing to set aside. I did not write REPORT.md because this harness does not allow report files, so this message is the report. My scratch work is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-D-01/work/` (32 MB). I made no /dev/shm caches that are still there.

**Shots as I read them**
- 308.03–309.78: full-frame type card "Sing it" over the dimmed bands. F0, static. The hosts grow from 240 to 300.
- 309.78–340.89: WS, F0, static, 31 s. The guide is on the right, the care card on the left from 314.6. Plain cut out: the lab stills either side of 340.89 differ only in host pixels.
- 340.91–342.31: push-in, F0 to F-turn. It reads as a dolly: near-layer bokeh parts and the tag's motion eases with no whole-pixel steps. Then MWS at F-turn, static, to 391.85.
- 391.85–393.05: push-in to F-sing, read the same way. Static through `turn`.
- 405.025–406.225: pull-out. Then a static type layout to 444.4, then the guide comes back and the matched cut follows.

**Problems, worst first**
1. **405.6–406.6, left column: the exits during the pull run late.** The listener's line fades 406.16–406.42 (board 405.34–405.64). The stop line fades 406.36–406.49 (card due out by 406.04). "Your siren" fades 406.36–406.62 (board 406.01–406.31). So "How did that feel?" lands (406.29–406.56) beside an empty card outline and a half-faded second serif title. Lab `still-65.41` shows the same. Fix: key the exits to the HANDOFFS times.
2. **Three amber lights run Merc's hill that are not on the board:** 345.5–346.0, 352.4–353.6 and 361.2–361.7, measured as runs of lit amber pixels. The board's three lights are correct (355.6, 358.1, 374.5). Amber travelling a path means a host is singing, so these blunt the model and the turn. Fix: remove them; if a hold needs covering, light a label from ink-2 to ink instead.
3. **308.20–308.45, centre:** "Sing it" fades in over the Tenor and Alto bands while they are still visible (band 33.8 luma against ground 20.9 at 308.23; gone at about 308.45). That breaks "nothing crosses the title's ink". Fix: hide whatever crosses the ink linearly, 308.03–308.13.
4. **309.78–310.49: near-empty room.** The card is gone and the bands are fading. The 10 % guide lines, half drawn, read as a grey hatched box where Alto stood, and hatch is the code for "the ends". Fix: draw the lines under the card from about 309.0 so they are complete when it clears, and take the bands out with the card.
5. **The `feel` light does not register.** `measure.py` finds holds at 410.59 (0.1 s), 410.99 (0.2 s), 411.89 (0.2 s) and 412.19 (0.3 s). Fix: fill each capsule to chrome 18 % and back as the light passes.
6. **Tavi misses her first look to the card (320.93).** She is in `listen` from 318.72 to 321.72. The other five looks are pupil shifts of a few pixels and will not read on a phone. Fix: put her in idle by 320.73, and turn her head rather than only her eyes.
7. **The feel block leaves the frame empty below it** in 11j (406.3–412.35) and 11l–11m (434.6–444.6). The block sits at y 250–440 and the 400 px below it is empty for about 16 s; the block fills about 11 % of the frame. Fix: make the capsules 56 px text and 96 px high and the line slot 48 px. That keeps 15 px clear and the doctor lines stay where they are.
8. **The answer sits above its question.** "copy the slide, not the notes" (baseline 240) is over "hit your notes?" (baseline 290), so on mute the answer reads first. Fix: put the answer under the question.
9. **The "ng" tag has no plate.** The guide line at y 186 runs 6 px from its ink, against the 12 px rule. At F-sing the tag shares a line with "Your siren" and reads "Your siren = ng". Fix: give it a plate (box plus 4 px) and move one of the two off that line.
10. **The head's fade (403.025–405.025) is truly linear** (mean of a 16 px box: 179 to 23), but `measure.py` still calls 403.09–403.59 and 404.29–404.49 holds. Optional fix: shrink the head from r 7.5 to 4 as it fades.
11. **341.3–341.7:** a room bokeh brightens exactly behind the hill's apex and reads as the top lighting. Fix: move that particle.
12. **Director's call:** the lead subject fills 17 % of the frame at F0, 24 % at F-turn and 37 % at F-sing, against the 60–85 % bar.

**What passed, measured**
- **S10's first frame** matches HANDOFFS: six named bands with their overlaps, the shelf's three texts, hosts at Small.
- **Matched-cut frame (451.35):** all 25 rows sit on exactly the listed y values, one pixel row each, x 840–1799, about 1.9:1 (24 %). The noticing lines' ink spans x 181–750 and 181–740 on baselines 380 and 450. The kicker and the hill are gone.
- **The turn:**
  - F-sing is static (diffs of 35 levels or less).
  - The head runs 600 to 1800 px in 6.06 s.
  - Host arc regions stay flat from 397 to 405.2.
  - There is no counter, timer or reward.
- **The rings:** each draws round, scales 1.2 on its fill, and its echo stops short of the next ring.
- **The doctor lines:** at 425.0 the reading line has reached about x 1150 (the linear target is 1154), and the underlines stay.
- **Facts:** every on-screen string is in FACTS or BRIEF.
- **Seek order:** `seek-order.mjs` shows 0 px difference on 6 cases (including mid-pull 64.7 and 110.46).
- **Holds:** 0.2 s in S10; 3.9 s in S11, longest 0.5 s, and none of 0.4 s or more inside speech.

**HANDOFFS provisional values**
- The pair at 2 px: **confirm.** At 390 px wide the chrome pair and the lit pairs read as two lines, and the resting amber pair is faint but still two.
- The rings: **confirm.**
- The reading line: **confirm.**
- The feel block 100 px lower: **reject** for 11j and 11l–m (item 7); fine in 11k.
- The `feel` light: **reject** (item 5).
- The `notice` light: **confirm.** It shows as a 1.5 s run with a largest change of 163 and no holds.
- The head's slow fade: **partly** (item 10).

**What I could not judge**
- S9's current last frame: group C is still changing it, so I could not compare the two sides of 308.03.
- The S12 side of 451.36.
- Music, the sung tune, effects and room tone: none exist yet, and the turn is digital silence in the draft.
- Whether the hosts' video frames match exactly at 340.89: the two drafts are separate encodes.
- How the 10 % guide lines and the resting amber pair look on a real phone.

**ONE MORE PASS**
