# Critic, component verification round: Lesson 6 kit (critic-kit-02)

Saved by the lead from the critic's returned text (the critic could not write files), 21 November
2026. Its scratch work is in `work/` beside this file (m/, fr/, grow/, mirror/, mirror2/).

**Verdict: ONE MORE PASS.**

## Previous items
1. **The lift: FIXED.** Off phase: the line rises 12 px, bead 1 brightens from luma 200 to 226, the rows dim, and the ghost shows under the line. The P7 hover (lab 3.65–5.62) has no holds; its low-motion runs show largest changes of 54–55.
2. **Type collisions:** (a) letter turnover FIXED (one-face scaleY flip, frame-exact over 6.95–7.48); (b) the grow through strip 1's type FIXED (routes pass above the band; the copies still cross band 1's own beads, 1.90–2.03); (c) the tune line in recap card 2 FIXED; (d) mix-up row gaps FIXED (13 and 14 px of ink). The clearance probe: PARTLY (see 7).
3. **60 fps clips: PARTLY.** The room clip is still 30 fps. The column clip is 30 fps, is a stepped page, and is missing from MEASURE.md. BUILD-GUIDE's line "Every page that moves has a 60 fps clip" is false.
4. **Eased short fades: FIXED** for the parts named: `L.swap` and `L.fade` upFast fade linearly; the title exits linearly (3.73–4.05); the notes bob about 9 px. Other eased short fades remain (see 8).
5. **The 6 % pushes read as zooms: PARTLY** (see 5).
6. **Hops: FIXED.** Merc travels a steady 21.5 px a frame and slows over 6 frames.
7. **The hairline ♯: PARTLY,** and the fix broke something (see 3).
8. **Cold-open lab: FIXED.** The lab exists, and it shows the new problem 1.
- Small items: the dust claim FIXED; the 13th "−2" PARTLY; "a tone" and "a semitone" FIXED (about 20 px from their pairs); the travelling number FIXED (seen the whole way, specimen 3.50–4.00); the approach bead STILL PRESENT; a composited layer for slow type FIXED.

## Problems, ranked
1. **NEW: in the cold open, words fly through the hook while the camera passes into the bead.** `kit-coldopen/clip-0.70.mp4` 2.52–2.68 (film about 40.02–40.18), top left. The push moves the world labels "no note the same" and "every gap the same", and bead 3, up through the hook's line "and it is still the same tune?", both at 50–90 % alpha. The probe missed it: its windows stop at lab 3.1 (film 39.90), and it skips the approach's layer. Fix: fade the answer's world labels and the pills out 39.60–39.90, linear; the hook leaves 39.65–39.95; correct HANDOFFS and BUILD-GUIDE; extend the probe's window to lab 3.1–3.9.
2. **`L.swap` (motion.js) draws both labels on top of each other** for 0.25 s, about 12 px apart. A probe of 11d's switch ("Your turn." to "How did that feel?") shows them superimposed at 0.56–0.69 (`mirror2/lab/kit-swapprobe/`). Every question switch goes through it (4c, 6f, 11d, 11h, 12e); no lab uses it, so no clearance run has seen it. Fix: in sequence, never both drawn: the old label rises 12 px and fades out linearly over 0.12 s, then the new one enters from 12 px below over 0.13 s; or use the strips' flip. Add a lab still mid-switch.
3. **NEW: the ♯ fix breaks serif type and still closes up at phone size.** In "mi = F♯" (serif italic; `kit-stairs/still-3.50.png`, around x 987, y 650) the upright, stroked ♯ is a heavy block about 1 px from the F's top serif. At Outfit 48 the counters measure about 1 × 3 px. Fix: scale the stroke to the parent's stem (0 for serif 400, about 0.8 px for Outfit 600); add 0.06 em after an italic capital; enlarge the ♯ about 15 % so the counters are at least 3 px.
4. **Guide lab sweep (`kit-guide/clip-5.50.mp4`): the amber bars fill under the viewer's sweep**, as if the guide responds to the viewer. That contradicts 11c and FACTS 60/91; builders copy the labs. Fix: run the sweep on the plain dashed path, then re-clip.
5. **The slow pushes (`kit-room`).** The far layer parts from the chart by only about 6 px mid-push (10–13 px over 8 s). It still reads as a zoom. The fix adds a new event: the staves and bokeh brighten for the whole push (top-band p99 luma 33 → 66, room 9.0–16.0), during "listen and count". Fix, either: call them slow zooms and drop `slowLift`; or set far 0 and near 2.5 for these moves, with no change of light.
6. **The 60 fps clips (item 3).** Re-clip the room and the column's carry and shrink at 60 fps, then measure them.
7. **The clearance probe (`tools/clearance.mjs`).** A pair that ends under 12 px is listed, not failed. Still breaking the rules: `kit-gap` "higher" 8.2 px from the axis arrowhead; `kit-board` "G" 10.7 px from the ruler. Fix: fail any pair under 12 px whose first sample was 12 px or more, or absent; cover every lab second.
8. **Eased fades under 0.3 s remain.** `L.lit` rises over 0.15 s with sine.inOut (it multiplies a fill's alpha); `L.run` fades in over 0.1 s and out over 0.2 s, eased; in `L.fade` a named ease still wins below 0.3 s. Fix: force linear alpha below 0.3 s.
9. **Near-empty frame, S2 to S3** (`kit-open` 4.05–4.9, film about 43.45–44.30): for about 0.9 s one bead (r 22–30) on near-black; just before it the grey field flashes (luma 26 → 118 → 32 within 0.6 s). Fix: bring the rows to full from 43.42.

## Small ones
- The 13th "−2": its link is a faint hairline of about 120 px ending in mid-air at x about 1130. Draw it at the line's weight, 40 % alpha, ending on a dashed ring.
- Recap card 2: two unexplained ticks under the chart, x 758 and 937, y 705–718.
- Board: the pair glyph's lower dot falls outside its mini rows.
- Cold open 1j: the check sits 6 px from pill 2's outline.
- The approach: bead 1 grows to r about 200 while its neighbour on the same plane stays at r about 30 (open 0.73); the chrome sphere has a hard, flat-shaded equator.
- S7: the rows at 40 % make "up four rows" hard to count.

## Measured
- Determinism: re-renders match exactly (cold-open clip 192 of 192 frames by framemd5; room stills at 8.1, 12.2, 22.5, 33.1; frame 0 max diff 0).
- Frame 0 matches Lesson 5 at 542.0 s, with the five differences HANDOFFS lists.
- Kit code: no `Math.random`, `Date`, `requestAnimationFrame` or timers.
- Ink gaps: P7 strips 18 and 12 px; band 1 syllables to numbers 14 px; hook lines 12 px.
- measure.py: reproduces MEASURE.md for all 14 clips it lists; the column and frame-0 clips measured too.

## Needs a person
- Whether the room brightening during the pushes is distracting.
- The grey field flash.
- Whether the ♯ reads on a phone.
- The approach and title at 60 fps with the sting.

ONE MORE PASS
