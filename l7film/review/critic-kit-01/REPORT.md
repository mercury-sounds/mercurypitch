Saved by the lead from the critic's returned text (the critic wrote no files), 3 December 2026.

# Critic, kit round 01: Lesson 7's kit and the hosts' passes

**Verdict: REVISE, so ONE MORE PASS.** Most of the kit is sound: positions, determinism, contrast, fades and the hosts' arcs all hold. But four defects would reach the screen as they are: frame 0's Merc faces the wrong way, the workbench overflows its own panel mid-grow, the lip-trill siren has the hum's mouth, and the hops are flat. The build guide also still describes a world where the passes do not exist.

I could not write files here, so this text is the report for `P/review/critic-kit-01/REPORT.md`. It runs past the 450-word limit for a component round because the brief asks for everything to be raised now. The brief contained no opinions about fixes, so there was nothing to set aside. My scratch work is in `P/review/critic-kit-01/work/` (18 MB): `scan.csv` has every pass frame, and the frame-0, hop, sung-sound and grow sheets are there.

## Shots as read
- **The slow pushes** (`siren`, `siren-trill`, `climb`) read as slow zooms. The layers do part in the maths, but the parting is invisible (see item 6).
- **The workbench grow** reads as a box resizing behind two fixed contents that cross-fade at the halfway point. It is not a scale.
- **Merc's hops** read as a skim across the floor, not a hop.
- **The slice's lift** reads as rigid and clean. **The climb** reads clearly.
- **The siren** reads as a flat-topped trapezoid with hard corners.

## Problems, most severe first
1. **Frame 0: Merc is mirrored against Lesson 6's last frame** (pass `m01-blue`, 0.00 to 0.60, cue `open`).
   - In Lesson 6's frame (draft 03 at 524.60) Merc's eyes sit +18.5 px right of his body centre. In this film's frame 0 they sit −18.8 px left.
   - Tavi matches (−18.0 in both). Both hosts' boxes match to 1 px.
   - He then turns visibly at 0.60 to 0.80.
   - The storyboard says he is "turned to Tavi from frame 0". HANDOFFS ("In S1 both face left") and PASSES are wrong about this.
   - `lab/kit-frame0/COMPARE.md` hides the hosts, so its proof never saw this.
   - Why it matters: the series join jumps, and the film opens on a turn that has no reason.
   - Fix: re-render `m01-blue` turned to Tavi from frame 0 to `o1`, correct the HANDOFFS line, and add the hosts to the frame-0 comparison.
2. **The workbench grow and its ease back** (`bench.js` `wb.draw`; 126.70, 135.30 and 149.00; `b13`, `siren-ng`, `b14`).
   - The contents do not scale with the panel. The small content and the grown content swap at the halfway point, and both are fully transparent at u = 0.5.
   - From lab 2.42 to about 2.60 (about 0.2 s, three times in the film), the grown side view stands up to 183 px outside the panel's outline, over the dimmed chart.
   - "as in “sing”" sits across the panel's top stroke (`work/bench-2.43.png`).
   - `clearance.mjs` reports 0 failures because the panel's type carries `data-plate` and is never paired with its own outline.
   - Fix: scale one content group with the panel about the same lower-right corner (the grown drawings are the small ones at twice the size), and cross-fade only the type, once the panel has landed.
3. **The lip trill has the hum's mouth** (`m-blue-s06`, 119.035 to 125.035, `siren-trill`).
   - The storyboard's S6 row asks for the `buzz` mouth. The pass uses `glideMouth: closed` for the whole chunk, so the trill and the "ng" look identical on Merc (`work/sh-sung.png`).
   - Fix: render S6's chunk in two parts, split between the two sirens, with `buzz` for the first, and join them into one WebM.
4. **The hops are flat, and their trail is at the wrong scale** (`m-blue-s12` with `L.HOSTS.hops`, 489.25 and 489.90, `break`).
   - The root's apex is 0.2016 units, about 26 px at size 300. The body top rises only 39 px over a 590 px carry. HANDOFFS asks for an apex of about 120 px.
   - The pass's dotted arc is about 50 px wide and travels with him (`work/hop-path.png`).
   - Fix: add a `lift` arc to the hop moves in `L.mercGate` (as the leaps have), and render the hops without the trail, or draw the trail in the scene at full span.
5. **The build guide is stale and its skeleton has a bug.**
   - It says the passes are not rendered and `roots.js` is off. Both are false now: `scripts.txt` line 11 loads it.
   - It never names `merc/PASSES.md`.
   - The skeleton builds Merc's gate and then uses it as Tavi's keep-out: `const tavi = merc(t) || L.mercBox(1800, …)`. Once the tags are timed, Tavi's keep-out silently becomes Merc's box at (110, 840), and the F-listen hatch mask round Tavi is lost.
   - Fix: the skeleton should build both gates with their reflection tags and pass both boxes to `keep`. Point the guide to PASSES.md and delete the stand-in instructions.
6. **The pushes' parallax cannot be seen** (`L.frameRig`, every push).
   - The staves measure 6 to 8 levels over a ground of about 22. The chart's lines measure 43 to 170 levels.
   - The `siren` push's slowest corner moves 8.7 px/s. On a phone, all three slow pushes will read as zooms.
   - Fix (the director's call): lift the staves and the bokeh during pushes until the parting is visible, or rename these moves as zooms.
7. **The singers' bars hide their point** (`L.singers`; 9e to 9h, 12e and 12f).
   - "One range" is a blank 520 px grey square.
   - The only difference between the two singers is a hairline bracket about 40 px apart in height.
   - Fix: fill each singer's comfortable section with the column's lit-middle code.
8. **The folds grow from their ring with full-length strokes** (`folds.js`, 65.47 to 66.37). The strokes poke through the small ring. Fix: scale the strokes with the ring.

## Small ones
- **Tavi slides out backwards** at 45.305: she keeps facing left while moving right, whereas Merc turns. Turn her to the right from 45.2.
- **Talk arcs linger** about 0.08 s into four of the breaths before sung sounds (80.20, 135.70, 375.90, 384.70).
- **"turns round here"** (5d): its plate cuts the band's top edge, so the line stops 4 px from the type on both sides.
- **The trill's dashes** on the path (a 5.2 px dash every 8.2 px) are about a third the length of the key's sample (16.4 px dashes).
- **PASSES says a scene never scales a pass up.** The videos are 225 px shown at 300, and 300 px shown at 400.
- **`hosts.js` comments are out of date:** they say origin "82.9%" (the code uses 83.6) and that the shrink is "on `o6`" (it is on `o5`).
- **"2 octaves" at frame 0:** 649 px differ by 16 levels or more, because it is rastered at 1.3 and drawn at 1.
- **The guide lab spends stills on Lesson 6's lit row,** where "Merc: lower" sits on the band.

## Measured
- **Arcs:** no arcs outside a host's own lines or sounds, except the leap and hop frames.
- **Breaths:** a breath before all six sung sounds. **Ride lean:** ±9 px at size 300, upright at the turn.
- **Tavi's looks to the care card:** 321.1, 323.7, 327.9, 331.1, 333.1 and 336.7. The board's are 320.93, 323.61, 327.77, 331.01, 332.86 and 336.57.
- **`turn` and `b38`:** both hosts hold still, with no arcs.
- **Feet line:** row 187 of 225 (0.836) on every chunk. No frozen pass: the longest run of identical frames is 4.
- **Seek order:** 0 px in four cases (guide 46.10 and 34.00, bench 8.50, chart 21.50).
- **measure.py on the siren clip:** 0.0 s of holds.
- **Contrast:** ink 16:1, ink-2 8.9:1.

## Needs a person
- Whether the straight-edged siren (true to FACTS 82) reads as "one smooth hill".
- Whether six filled rings read as a score on mute.
- Whether the 10 px head works as the only clock in `turn` at phone size.
- How soft the upscaled hosts look on a large screen.
- Whether the mouths and arcs sit right against the final voices.

**ONE MORE PASS**
