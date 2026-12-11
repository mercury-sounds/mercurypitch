Saved by the lead from the critic's returned text (the critic wrote no files), 3 December 2026.

# Critic, kit round 02 (verification): Lesson 7's kit and the hosts' passes

**Verdict: ONE MORE PASS.** Seven of the round-01 items now hold on the pixels. Item 6 is only partly fixed, and so is item 7. The fixes also caused two new defects that would reach the screen:
- During the hops, the floor light rises off the floor with Merc.
- At b13 the workbench grows the lip drawing and then throws it away.

The board documents still contradict each other in five places.

This harness does not let me write report files, so this text is the report for `P/review/critic-kit-02/REPORT.md`. The brief gave no opinions about fixes, so there was nothing to set aside. It runs past the usual 600 words because the brief asks for everything to be raised now.

My evidence is in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-kit-02/work/` (11 MB):
- `pscan.csv`: my own scan of all 32,848 pass frames.
- `frame0-hosts-cmp.png`, `s06-mouth-crop.png`, `hop-apex.png`, `hops-arc.jpg`.
- The folders `bench/`, `chart/` and `look/`.

## The first report's items
1. **Frame 0: Merc mirrored. FIXED on screen.**
   - Eye offset from the body centre in Lesson 6's draft 03 at 524.60: Merc +18.6 px, Tavi −19.0 px.
   - This film's first pass frames, placed at (1290, 840) and (1800, 840): Merc +19.0, Tavi −18.7. The boxes are within 1 px.
   - Merc stays turned to Tavi through o1. The centroid shift at 0.83 to 1.0 s is the listening wink, not a turn (I checked the frames).
   - Left over: HANDOFFS § Carried still says "both turned left", and STORYBOARD 1a says "both turned toward it".
2. **Workbench overflow. FIXED.**
   - From lab 2.10 to 2.75 the lips stay inside the panel on every frame. The swap to the side view happens in two steps: out 2.80 to 2.95, in 2.95 to 3.15.
   - Grown positions: the side view's ink spans x 902 to 1172 and y 385 to 666; "partly closed" spans x 1106 to 1357 (HANDOFFS gives 1104 to 1360).
   - Seek order is 0 px: lab 8.40 after 5.00 and 2.43, and 5.80 after 2.60.
   - measure.py on the clip: 0.0 s of holds and no single-frame events.
   - See new problem N2.
3. **Lip trill mouth. FIXED.**
   - The `buzz` part runs from 118.700 to 130.033: pink pursed lips from 119.5 to 124.8, against the closed smile from 136.5 to 140.0.
   - The talking mouths match in both parts.
   - The join at 130.033 falls in b13's pause between "sing": and "the". It holds 4 near-still frames (0.13 s) and does not pop.
4. **Flat hops. FIXED.**
   - The feet rise from y 839 to 737 on hop 1 and to 730 on hop 2; the body top rises from 663 to 530.
   - There is no dotted arc.
   - The box stays continuous through the renderer's root snap (x0 625 to 630 between 489.88 and 490.02).
   - The fix caused new problem N1.
5. **Build guide. FIXED.** The skeleton builds both gates and puts both boxes in `keep`. The guide names PASSES.md and says the passes exist. Left over: PASSES § Placing still says roots.js "is commented out … the lead restores it".
6. **Parallax of the pushes. PARTLY.**
   - The storyboard now names the three moves "slow zooms". My measurement: the stave lines stand 3 to 5 levels over a ground of 21 and move 2 to 6 px across the siren's move, so the parting is invisible.
   - Still present: HANDOFFS § Camera moves and `L.MOVES` call them "slow push".
   - BUILD-GUIDE § Motion still says "a slow push must show the staves and the floor's sheen parting". That is a proof a builder cannot pass.
7. **Singers' bars. PARTLY.** In 9i each comfortable section is now filled, and the two sit about 72 px apart, so the point reads. 9g is still a blank 520 px square under "Singer A / Singer B".
8. **Folds. FIXED.** The strokes scale with the ring from the first frame.

**The small ones:**
- **Tavi slides out backwards: FIXED.** Her eyes swing from −20 to +13 px between 45.27 and 45.47.
- **Talk arcs lingering into breaths: FIXED.** Arcs are back at the idle baseline by 80.133, 135.667, 375.833 and 384.60.
- **"turns round here": FIXED.** It now sits over the hatch: ink y 208 to 233, 19 px clear of the band edge at y 252. STORYBOARD 5d and § Type still put it at baseline 274, "crossed by the band's edge".
- **Trill dashes: FIXED.** The key's sample now uses the path's own dash, 5.2 px with 3 px gaps.
- **"Never scaled up": FIXED in PASSES, STILL PRESENT in `hosts.js` line 61.**
- **`hosts.js` comments (82.9 %, `o6`): FIXED.**
- **"2 octaves" at frame 0: STILL PRESENT, cosmetic.** 835 px differ by 16 levels or more (largest 114). Side by side at 3x they look identical.
- **Guide lab stills on Lesson 6's lit row: FIXED.**

## New problems, most severe first
- **N1. The floor light rises with the lift.**
  - Where: `L.mercGate` `lift`; S12's hops (489.37 to 490.43, `break`). The S2 leaps (lift 70 px) use the same mechanism.
  - What is wrong: the pass draws its own floor light on its frame's floor, and the scene lifts the whole video 93.7 px. At the apex a cyan pool hangs under his feet about 95 px above y 840.
  - Why it matters: he reads as riding a hovering disc rather than leaving the floor. In the raw pass the pool stays on the floor.
  - Fix: put the height into the renderer (a root apex of about 0.92 units at size 300) and drop the scene's lift, or render the hop frames with no floor light and draw a pool at y 840 that dims with height.
- **N2. The b13 grow carries the wrong drawing.**
  - Where: `bench.js`; film 126.70 to 127.85.
  - What is wrong: the trill's lips grow to twice their size as "Ng" is said, then vanish 0.15 s after landing.
  - Why it matters: the move enlarges something that is thrown away at once.
  - Fix: swap to the side view inside the small panel as "brrr" leaves (126.45 to 126.75), then grow the side view.
- **N3. Five stale board lines a builder will read:** the frame-0 facing (item 1), PASSES' roots.js line (item 5), "push" against "zoom" (item 6), the baseline of "turns round here", and `hosts.js` line 61. Fix them in one documentation pass.
- **N4. The hops lab's frame 0 is the bare room.** At 0.000 there is no Merc and no lab note; measure.py flags a jump at 0.017 s, and the builders' proof missed it. The page has no first draw. Fix: add `L.afterFonts(() => draw(tl.time()))` and re-render.

**Small:**
- From 96.84 to 98.30, "never the whole range" (baseline 197) and "turns round here" (baseline 234) stand on one row of the hatch and could read as one phrase.
- The grown b13 panel is less than half used: 200 px empty on the left, 165 px above the head.
- Each hop's landing slides 54 px along the floor in 0.1 s.

## Shots as read
- **The three slow moves** read as zooms, as the storyboard now names them.
- **The workbench grow** reads as one scale of the panel and its drawing together.
- **Each hop** reads as a real hop of 590 px, peaking around 110 to 130 px, with an echo streak.
- **The folds** grow out of their ring as one object.

## Measured
- **Pass joins:** 24. The shared frames differ by at most 8 units of alpha mass in about 11,000, and by at most 0.3 px of eye offset.
- **Still runs:** the longest is 4 frames (m-orange-s10, 320.93).
- **Feet:** row 187 of 225 in 73 % of frames, row 186 in 20 %.
- **Arcs:** none outside a host's own lines and sounds, apart from the leap and hop frames.
- **Tavi's looks in b31:** 323.70, 327.87, 331.13, 332.97 and 336.67, against the board's 323.61 to 336.57. The 320.93 look falls inside her listen.
- **The viewer's `turn`:** no arcs; Merc turned to the guide (eye +12 to +16 px), Tavi turned to it (−8 to −11 px).
- **Seek order on bands:** 17.20 after 13.80 and 9.30, 0 px.
- **measure.py on the folds clip:** 0.0 s of holds.

## Needs a person
- Whether the three strokes on one path read as three sounds: the trill looks like a railway track.
- The feel of the hop's height and its landing slide.
- How soft the 225 px renders look shown at 300 on a large screen.
- The mouths against the final voices, and the buzz mouth at phone size.
- Whether six filled rings read as a score, and whether the 10 px head works in `turn`.

**ONE MORE PASS**
