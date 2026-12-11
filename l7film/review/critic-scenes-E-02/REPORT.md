# Critic, verification round 02, group E (s12-recap, s13-next, s14-end)

**Verdict: ONE MORE PASS.** Most of round 01 is fixed. What remains is one failed build check (seek order on every type leave), one rejected provisional that is still there, and one spacing fault in the hook. The fixes are mechanical except the bar, which is the owner's call. The brief contained no builder opinions. The harness does not let me write report files, so I did not write `REPORT.md`: please save this text there.

## Previous items
1. **Lights wrap or stick: FIXED.** Every run now enters at the start of its path, travels, fades while still moving, and never re-enters:
   - hill 460.98–461.86 (x 577 to 1662)
   - bar foot 477.16–477.63, then its top 477.74–478.77
   - brackets 487.71–488.08
   - practise rule 506.26–507.61, 514.71–515.38 and 518.11–519.36
   - card outline 505.03–505.73 and 514.13–514.83
   - rest card 494.59–495.00

   The draft's remaining "pops" (454.49, 472.43, 505.96, 515.49, 524.49, 538.68) are all host frames (y 537–808).
2. **Rest card: FIXED.** It lands at 1.5× (x 110–1094, 21 % of the frame) at 490.69 and moves 500.61–501.25. The practise card's fade-in is linear and lasts 0.2 s.
3. **Dips: FIXED.** Pixels above luma 40, with the hosts hidden:
   - after the cut, never below 28,650 (75 % of the cut's 37,959);
   - in the carry, at least 9,807 at 530.24 (62 % of S13's settled 15,800), with the dots at luma 230.
4. **Card determinism: FIXED.** 0 px, identical DOM, at 529.26, 530.16, 529.96, 500.86, 501.66 and 524.36. See new item 1.
5. **The one 520 px bar: STILL PRESENT.** From 475.15 to 485.10 a 520×486 box of lines reads as an empty panel. Once parted, the two bars read well.
6. **Question 2's answer: FIXED.** "not really" lands on "Not" at baseline 750; "· only a slice" follows at 472.96.
7. **Hook figures: PARTLY.** The "1" is now Outfit and reads as a 1. But the ink gap between "of" and "1" is 5 px, against 11–15 px between the other words, so the line reads "of1".
8. **Small items:**
   - Light down the gap: FIXED (nothing lights in x 640–1280).
   - Rules outliving their type: FIXED (rule and title fade together, 530.06–530.21).
   - Address underline: FIXED. It starts at 524.46 and ends at x 945 at 528.39, the end of "test.".
   - Title-rule light: STILL PRESENT (core 204→236, halo +39 luma).
   - 79 s locked-off wide shot: STILL PRESENT.

## New, ranked
1. **Seek order fails on every rising type leave.** The DOM is identical; only the raster differs. Run directly versus after nearby frames:

   | Film time | Scene time | Largest difference (levels) |
   | --- | --- | --- |
   | 462.11 | s12 10.75 | 125 |
   | 474.91 | s12 23.55 | 20 |
   | 489.26 and 489.34 | s12 37.90 and 37.98 | 69 |
   | 535.995 | s13 5.45 | 24 |
   | 542.98–543.23 | s13 12.43–12.68, every frame | up to 97 |

   - A direct seek snaps the type to whole pixels (question 1's centroid y 92.73, 92.73, 91.74). Sequential frames move it sub-pixel (92.67, 92.55, 92.30).
   - Effect: a render worker that starts inside any of these 0.3 s leaves gives a one-frame jitter.
   - Fix: give each leaving line its own layer from the scene's first frame, or move it by attribute, as the cards now are.
   - Round 01's passes at 10.1 and 23.8 fell just either side of these leaves.
2. **"of1" in the hook (539.09 to the cut).** Fix: add about 0.25 em before the figures.
3. **530.14–530.21: the grid's lines run through the practise card's type** while it still stands at 35–50 %. Then the glyph's hill and bar stand alone, 530.24–530.33. Fix: fade the glyph with the type, and bring the grid's columns up after the type falls below 20 %.
4. **451.79–451.99: nothing outside the hosts reaches luma 95** (the brightest is 74–82). Fix: land "QUICK CHECK" on "Quick" (451.83).

## Shots as read
- **12a:** matched cut on the 25 rows; wide shot, locked off. The lines glide left.
- **12b–12d:** the same wide. The hill traces on; the slice lands as an insert-sized object in an empty field.
- **12e–12f:** centred box, then a split into two bars. These are object moves.
- **12g:** empty room for 1.2 s; Merc hops.
- **12h:** card-led medium wide, then a scale-and-slide.
- **12i–12k:** two cards, then a carried-object cut (the four dots).
- **13:** thirds layout. The shrink carries across the cut as match motion (13 to 16 px per frame).
- **14:** uniform 3 % zoom, as boarded.

## Measured
- **D-to-E cut:** the rows (y 120 to 638) and the type's ink box (x 181–750) are identical in S11's `still-110.46.png` and S12's first frame. Type differs by at most 6 levels.
- **Dots:** continuous across 530.545.
- **Clearance (my copy of the tool):** 0 failures in all three scenes. Least gap 13.0 px ("middle" to the slice).
- **Contrast:** the dimmest settled text is 9.5:1.
- **Holds:** none longer than 0.2 s.
- **Checks:** `merc-tags --check` reports 0 stale; `clock-lint` is clean.
- **Facts:** every string traces to FACTS 27, 64, 68a and 112–116.
- **End card:** the grid sits at x 1485–1745, y 138–287, which is HANDOFFS × 1.03.

## Needs a person
- Music, effects and the end chime: the drafts carry only the scratch voice.
- Whether the 30 px card notes can be read on a phone (about 6 px tall), and whether the ink-2 to ink step (186→236) shows there.
- Whether the one bar reads as "a range".
- The 30 fps host stutter in the 60 fps clips, which is series-level.

Evidence (no HyperFrames renders were needed: I used the builder's 60 fps clips and Chromium frames):
- Folder: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-E-02/work/`
- Main files: `f/hook-seek.png`, `f/hook-of1.png`, `f/leave-sheet.png`, `f/glyph-sheet.png`, `f/brk-sheet.png`, `f/rule2-sheet.png`
- Clearance output: `root/lab/*/CLEARANCE.md`

The /dev/shm caches are deleted.

**ONE MORE PASS**
