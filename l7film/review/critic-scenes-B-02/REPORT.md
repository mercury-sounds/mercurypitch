## Lesson 7, scene group B (s05 to s07), verification round 02: ONE MORE PASS

The harness does not let me write report files, so please save this text to `l7film/review/critic-scenes-B-02/REPORT.md` yourself. My scratch work (23 MB) is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-B-02/work/`. No caller opinions were given.

The three `clip.mp4` drafts have no audio stream, so I judged timing against the word times in `cues.json`.

### Previous items
1. **Drift (S7): FIXED.** I tracked the beads at 60 fps. Top moved +25, +50, +25, 0, −51, 0, −26, 0 px; the foot made the same kind of moves 0.5 s behind it (+ is down). Five visits go the same way and none mirror. Both ends are home by 190.54.
2. **6g empty panel: FIXED.** The outline starts at 126.77, the head is recognisable by 127.3, and the panel is empty for 0.1 s at most.
3. **Holds inside speech: PARTLY.** With the hosts masked, still time fell from 10.2/22.3/6.9 s to 5.5/12.6/6.1 s (S5/S6/S7).
   - Runs of 0.4 s or more inside lines: S5 1.3 s, S6 7.1 s, S7 5.0 s.
   - Still dead: 172.09–173.19 ("range runs from your", the same as round 1), 130.87–131.87 ("tongue touches the"), 163.66–164.06 and 146.66–147.47.
   - 155.87–157.16: the lights on "teachers" and "therapists" exist, but they change the drawing by less than 1 level on average.
4. **"turns round here": FIXED.** It sits inside the band with no plate, 21 px above the falling line.
5. **Plates: PARTLY.** The edge is feathered over about 6 px. While the ends light (97.2–97.9), the plate still reads as a dark slab.
6. **Determinism: FIXED.** `seek-order` gives 0 px on 10 cases (S6 29.8 and 30.3 after 25; S5 14.0, 24.5, 32.6; S7 21.0, 24.8; S6 50, 40, 36, 19).
   - One leftover: on S6 50.0, the DOM differs by seek history (761 against 776 elements, with stale gradients), but the pixels are identical.
7. **6j arrows: FIXED.** Both sit at the gap between tongue and palate.
8. **Tangency at F-listen: FIXED.** The band edge is at y 529 and the panel top at y 541: 12 px apart.
9. **Empty right half of the small panel: FIXED.** The side view is now centred.
10. **Minor items: STILL PRESENT.**
    - Merc's ride is +5.0° on the rise and −3.3° on the fall.
    - The siren zoom moves the frame's corners about 8.5 px a second.
    - The field stands empty from 77.5 to 80.4.

### Shots as read
- **S5:** static wide shot (WS); the chart opens as an object move; the folds and the note move as one; a 6 % slow zoom; the pull reads as a zoom-out; the build is static; plain cut.
- **S6:**
  - chapter card;
  - static WS;
  - 10 % slow zoom, held;
  - the panel grows into an insert and eases back;
  - pull (reads as a zoom-out);
  - second grow, then the card;
  - plain cut.
- **S7:** card; the field closes and the column grows; then static.
- **Differences from the board:**
  - The pulls read as zooms.
  - 7c/7d read as a WS: the diagram fills about 38 % of the frame, not the boarded medium shot (MS).

### Problems, ranked
1. **New: text through text under both chapter cards.**
   - Where: S6 105.96–106.10, where "02 Lip trills and “ng”" crosses "about speaking volume" and the hill; S7 167.26–167.43, where "03 How many notes?" crosses "do they help singers?" and the "?" ring.
   - Why: about 0.15 s each, with both texts near 50 % on the same frames. It is legible as a muddle.
   - **Fix:** hide the labels and the grown panel over 0.10 s, linear, starting at the cut. The card's alpha then stays under 15 % while the outgoing text is still showing. Check the other groups' cards, because this is likely the shared `L.chapterCard` timing.
2. **Holds in speech (item 3).**
   - **Fix:** key motion to the words still left dead:
     - on "runs" (172.40), run a light down the column's outline to its foot, arriving as "lowest" lands;
     - on "touches" (131.24), light the contact between tongue and palate;
     - on "singers" (163.37), lift the studies line's ink;
     - double the gain of the lights on "teachers" and "therapists".
3. **The panel blinks empty at 158.80–158.83 (6k).**
   - **Fix:** overlap the drawings' exit and the card's entry by 0.1 s.
4. **The plate is still slab-like (item 5).**
   - **Fix:** take the ground to 80 % and widen the feather to 12 px.
5. **For the owner:** about 119 s of locked-off wide shot. The grown panel fills 23 % of the frame, and the S7 stack is unevenly spaced (gaps of 66, 43 and 43 px).
6. **Dim debris:** a fragment of the dim stroke pokes out left of the grown panel (x 580–700, y 440–490, 149–167).
   - **Fix:** take the strokes to 0 % outside the panel.

### Measured and passing
- **The cuts:** A-to-B objects match at 0 px (the folds' shimmer differs, as motion should). B-to-C: 12 px differ by 16 levels or more, largest 19. The internal cuts show codec noise only.
- **Landings:** 23 checked, each 0.00–0.07 s after its word.
- **Contrast:** the lowest is 9.5:1 (ink-2).
- **Whole-frame holds (hosts not masked):** 0.6–0.7 s per 30 s.
- **Single-frame events:** each is a stroke drawing on.
- **Claims:** all trace to FACTS (12–16, 22, 26, 46, 56).

### Left for a person
- The voice against the picture: the drafts carry no sound.
- The ghost ticks and the drift on a real phone.
- Whether the 0.15 s card collisions bother a viewer at full speed.

ONE MORE PASS
