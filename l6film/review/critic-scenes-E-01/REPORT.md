# Critic, scenes E, round 01 (component: s12-recap, s13-next, s14-end)

**Verdict: ONE MORE PASS** (on the component scale: REVISE).

I did not read DECISIONS, LEAD-ANSWERS, BUILD-NOTES or the builder's result files. Every number here comes from my own measurements of the lab `clip-60.mp4` renders. Clip time 0 is film time 442.66 for S12, 515.13 for S13 and 524.44 for S14. My scratch files are in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-E-01/work/`.

## Shots as read
- **442.66-455.22**: MWS at F0, static. A matched cut: S11's rows sit on the same pixels (within 1 px), grow leftward, the line draws, a copy lifts, then Q1, the gold gap numbers and "the intervals". It reads.
- **455.58-469.29**: the same framing. The board fades out and leaves an empty chart. Then Q2, two beads, Tavi's guess, the check, the measure and its labels.
- **469.65-485.10**: Q3, seven beads, the dashed swap with its ghosts, the stacked numbers and the two labels.
- **485.30-487.00**: WS of the empty room. The chart fades in place and Merc makes two low, skimming hops.
- **487.31-514.50**: MWS, static. Three cards build along the top, drift, then fade out in place.
- **514.50-515.90**: a near-empty WS. Two dots of 16 to 28 px glide down-left across the cut.
- **515.13-524.44**: WS on thirds. A faint column on the left, words on the right; the tease line and the hook swap in place.
- **524.44-530.64**: WS end card. Tavi hops, there is a small spark burst, then a 3 % push to the last frame.

## Problems, ranked
1. **S12 to S13, 514.50-516.10, whole frame: about 1.6 s of empty room.**
   - The cards fade out by 514.50. After that the only objects are the Leap glyph's two beads, r 8 growing to r 14.
   - The column's rows, at ink 6 %, barely register. Nothing readable appears until "NEXT TIME" (515.44) and the bracket and label (516.10).
   - On a phone this reads as a fade to an empty room.
   - Fix: grow the beads to r 14 by 514.50 rather than 515.80, and give them their glow. Start the column's rows at 514.60 at ink 20 to 24 %, so the beads fly into a target the viewer can see.
2. **The column (S13 and the S14 end card) does not read as a column.**
   - At 523.23 it reads as three dots and a flat grey slab with two chrome edges; the ends, at 40 % of 6 %, vanish.
   - On the end card, at 0.45 scale, it is three unlabelled dots in the top right.
   - Fix: draw the rows and the outline at the recap's 24 %. Light the middle half as row bands rather than one slab. Keep the outline at 20 % or more on the end card.
3. **12c, 456.20-458.37 (S12 clip 13.55-15.71): 2.2 s of empty chart.**
   - Only the kicker is on screen while Merc says "Listen. From the first note to the second:".
   - measure.py agrees: a low-motion run at 13.60 s lasting 2.3 s, with a 0.3 s hold at 15.40.
   - Fix: land "A step or a leap?" at ink-2 on "From" (456.31) and light it at 458.37. Alternatively, put two hollow bead rings on "first note" (456.60) and "second" (457.43), filling as each is sung.
4. **13b, the hook is not read whole after it is said.**
   - "note?" ends at 524.04 and the hook starts leaving at 524.14, so the whole hook stands after it is said for 0.10 s.
   - This contradicts the row's own job ("read whole after it is said"). Line 2 is readable for 2.36 s in all.
   - Fix: lengthen the beat after o14 to 1.0 s or more in the re-time. Or let the hook leave under the lockup's wipe, to about 525.0, across the cut.
5. **12d, 465.50-469.65, centre of frame: the measure has nothing to count.**
   - Its five lit rows render as one flat grey rectangle (about x 758-937, y 503-671), so "P4 · 5" has no countable five behind it.
   - Through 12c and 12d the subject is about 650 x 220 px (about 34 % of the width) inside an empty chart for about 10 s. That is far under the 60 to 85 % fill rule.
   - Fix: light five separate bands with 2 px gaps and tick the measure at each row line. Scale the pair about 1.4x around its centre while it is the answer.
6. **12h, 487.31-494.25, top left: the beat-one card is small for 7 s.**
   - The card is 880 x 274 px, about 12 % of the frame, and the lower-left quadrant stays empty.
   - Fix: land the whole card at once with its unsaid lines at ink-2, and light each line as it is said (the series' own rule).
7. **Nothing "leaves up"; everything fades in place.**
   - This applies to the Q1 clear (455.58-456.20), the break (485.30-485.80), the cards (514.00-514.50), the tease line (519.80-520.10) and the hook (524.14-524.44).
   - I tracked a rise of about 4 px at most. Everything fading is the generic default look.
   - Fix: add a 16 to 24 px rise, power2.in, inside the same windows.
8. **"Ear Lab's Leap" lands early.** It lands at 509.21-509.31, 0.67 s before "Ear" (509.88), on the word "ear," of "For your ear". Fix: key it to 509.88.

## Small ones
- **Break hops, 485.70-486.88.** The apex is about 40 to 50 px over 590 px of travel (judged by eye on the dense sheet), so they read as skims. Raise the apex to about 120 px.
- **12f type sits on row lines.** "2 intervals changed" has its baseline at 250, on the row line at 250.8. "the sizes count too" sits at 316, on the line at 318. If the rows count as strokes, the 12 px rule fails. Fix: put a plate (text box plus 4 px) behind the two labels.
- **Card copy against FACTS, word for word.**
  - "two notes, the second higher" drops FACTS 40's "always".
  - "or listening along" is in FACTS neither as written nor as the page's "Just listen today".
  - "2 intervals changed" is b47's line written in figures, and is not in FACTS.
  - Fix the copy, or record these forms in FACTS.
- **S13 to S14 seam in the lab clips.** The column's step across the cut is 4 px, against 9 to 17 px for the frames around it. Check it in the root render.
- **Tavi's landing, 525.09-525.25.** She throws a gold spark burst. Confirm it against MERC-BIBLE; if it is not there, drop it.
- **Ring timers.** At r 18 they are hard to read as a clock on a phone.

## Measured
- **Holds:**
  - S12: 2.9 s in 72.5 s (1.2 s per 30 s), longest 0.3 s.
  - S13: 0.5 s in 9.3 s (1.6 s per 30 s), longest 0.2 s.
  - S14: none; the end card moves to its last frame.
- **S11 to S12 cut:** the row lines sit at y 178 to 524 on both sides, within 1 px. Mean difference in the rows' box is 1.18.
- **S12 to S13 cut:** bead steps per frame 17, 15, 14, then 11 across the cut, then 13, 13. Continuous.
- **S13 to S14 cut:** 11, 12, then 4 across the cut, then 13, 15. This is the seam in the small ones.
- **Landings against their words:** 22 of the 24 I sampled start 0.01 to 0.13 s after their word; the Q3 switch comes 0.15 s after "Is", which is fine. The Leap title is 0.67 s early.
- **Short fades:** linear, in equal 0.08 steps per frame over about 0.2 s.
- **Contrast:** 8.2:1 (like "Should auld") to 17.9:1. The kicker is 9.1:1 and the care line 9.6:1.
- **Determinism:** clip-30 against clip-60 at the same instants gives a mean difference of 0.16 to 0.21, with 0.002 % or fewer pixels changed by more than 24.
- **Honesty:**
  - There is no first-visit line anywhere.
  - Both addresses are FACTS' word for word.
  - "FREE" stands beside the pitch-training address only.
  - "Interval Trainer and Leap are free" is FACTS' word for word.
- **On mute:** the recap, the cards and the end card tell a first-time viewer what this is and where to go. The tease's figure is the weak link.

## Needs a person
- **Sound:** no music exists yet. Untested: the pad swells, the room-tone-only q2 and q3, and Lesson 1's chime under the end card.
- **A phone:** the 30 px card lines (the Leap address, the care line), the r 18 rings, and the beads in flight.
- **YouTube:** where the end-screen elements fall over the clear zone.

**ONE MORE PASS.**
