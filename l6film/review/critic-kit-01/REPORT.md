# Critic, component round: Lesson 6 kit (critic-kit-01)

Saved by the lead from the critic's returned text (the critic could not write files), 21 November
2026. Its scratch work is in `work/` beside this file.

**Verdict: REVISE. Ends ONE MORE PASS.**

I did not write REPORT.md, because harness rules here forbid report files. Please save this text verbatim to `P/review/critic-kit-01/REPORT.md`. My scratch frames, crops and measure runs are in `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-kit-01/work/`.

This report is longer than the 450-word limit for a component round. The brief asks for everything in the first of two rounds, so I kept all of it.

## Moves as read
- **Lift, S1 (`kit-lift` 0.6–2.0):** a rigid translation up of 216 px. It reads as a slide, not a lift off the chart. It lands exactly on the dashed copy.
- **Lift, P7:** a 1.0 s hold, then a rigid rise.
- **Approach (`kit-open` 0.53–1.2):** one bead balloons toward the lens on top of a 2.4x push. Its neighbour on the same plane stays at r 30–60. It ends on a grey field.
- **S1 to S2:** the field-to-field match is clean.
- **Flight S2 to S3:** reads well. The frame is near-empty for about 1.5 s (one bead).
- **Pushes:**
  - The push to F-lift, the push to F-turn and the promise's pull show some parallax: staves and bokeh lift as the camera moves.
  - The two 6 % pushes and the 3 % end push show none and read as slow zooms. Mid-push F-two minus rest, warped by the mid layer, leaves only the dust and faint bokeh.

## Problems, ranked

1. **Signature 1 and 2: the lift does not read (`tune.js`, `L.TUNE.lift`).**
   - The shadow is black at 35 % on #0d1117. Under the moving line it changes the ground by about 7 levels (28→21 at x 416).
   - The "off" phase registers only as a global dim: largest change 9–12, under measure.py's noise level.
   - The P7 hover measures as a hard hold (lab 3.8–4.6: mean ≤0.026, largest ≤6). In the film that is about 2 s (180.65–182.62) while Merc says "the line off the chart".
   - Fix: lift with light, not shadow. Rise 8–10 units during *off* so the ghost shows under the line. Brighten the line and beads 15 %. Dim the rows to 40 %. Give the hover a rigid 4–6 unit sine bob. Re-measure.

2. **Type collisions on rendered pixels that the probe (919/919) and `check` (0 layout errors) pass.**
   - **(a) The letter turnover is a crossfade in place.** Mid-turn, "C/E", "G/B" and "A/C♯" sit on top of each other (`kit-tune` still-11.50; `kit-lift` 6.2). This happens at every S7 landing. Fix: flip each letter with scaleY, the old one out over 0.1 s then the new one in over 0.1 s, linear, never both drawn at once.
   - **(b) `L.SPECIMEN.grow` moves the pair's beads in a straight line through strip 1's type.** In `kit-specimen` still-0.50 a bead sits on "−2" at about (925, 478). From the code and HANDOFFS positions, the semitone pair's F bead crosses strip 1's numbers near y 450–475. Fix: route band 1 pairs on a curve above y 130, and band 2 pairs out past x 1120 first. Or fade the copies out at the band and in at the specimen.
   - **(c) The `recap.html` lab draws the tune line during card 2** (`C: { a: seg === 1 || seg === 2 }`). The segment from bead 2 to bead 3 runs through "P4 · 5" and through the "Sh" of 'like "Should auld"' (still-2.50). The board's row 12c removes that line. Fix: draw it only for card 1, then re-render the still.
   - **(d) Mix-up card:** row 1 to row 1b is 10 px ink to ink, and row 2 to row 2b is 11 px (still-2.50). The guide mentions only row 1. Fix: move each sub-line down 3 px.
   - **Systemic fix:** add a pixel clearance probe: type boxes against stroke and bead geometry, sampled every 1/60 s through the turnover, the grow and the number travel.

3. **Motion-critical modules have no clip, and every clip is 30 fps for a 60 fps film.** There is no clip for the stairs' rise, the guide's sweep and counter, the reading mark, the mix-up shrink and drop, the recap glide and cards' drift, the board's opening, or the gap count. The board's own first hold risks (11c, 11e, 12k) are therefore unmeasured. Fix: make 3–4 s clips at 60 fps and run measure.py on each.

4. **Eased short fades.**
   - `L.swap` fades over 0.25 s with power2.inOut, which breaks the linear rule. It drives every label switch, including the counter every 0.6 s.
   - `L.fade({upFast})` puts power3.in on alpha. The label stays above 50 % for about 0.23 s, then drops out in about 4 frames at 60 fps.
   - The title's exit is lab-only code with the same curve: the type and all five notes go from about 45 % to gone in one frame (lab 4.033→4.067).
   - Fix: make alpha linear and keep the ease on the slide or rise only. Move S2's draw into the kit as `L.TITLE.draw`; the notes' 8 px bob is also missing.

5. **The 6 % pushes read as zooms** (shot grammar § 4). Fix: lower the stave and bokeh lift threshold for `L.steady` moves until the far layer visibly parts, or have the board call them slow zooms.

6. **Hops (`hosts.js`): the horizontal carry uses power1.in.** In hop 1, Merc moves 24→84 px per 30 fps frame, then stops dead at touchdown. Hop 2 is the same, and so is Tavi's end hop. Fix: a constant horizontal speed in the air, or ease out into the landing.

7. **The ♯ is hairline.** Noto Music's sharp has strokes of about 1.5 px next to Outfit 600's 8 px (C♯ at P7). On a phone, "C♯" will read as "C". This is the evidence in signature 2 and in the recall's answer. Fix: stroke the glyph in its own fill, about 2.5 px at 48 px.

8. **No lab renders the cold open's densest frame:** the seven "≠" on plates (the film's only plates), "+6 semitones", the statements and the hook at F-lift. The approach is proved only on a bare line. Fix: a kit-coldopen still at 1j and a clip of 1k.

## Small ones
- **BUILD-GUIDE:** "the dust alone keeps a still frame from reading as a hard hold" is false at F-lift. `kit-lift` 0.0–0.6 and 1.9–3.1 are hard holds with dust (largest change 9).
- **The 13th "−2" in band 1** measures a move (star to How) that has no stroke on screen.
- **"a tone" and "a semitone"** sit 130–260 px from the pairs they name.
- **The travelling numbers read as vanish and reappear:** 0.3 s with nothing on screen (lab 0.37–0.67). The clip's specimen is empty, so the "+7" appears from nothing.
- **The approach bead** looks like a plastic pearl at r 150–300.
- **No composited hud layer:** the cards' drift and up-fast rises move by SVG transform attributes (from the code, not measured).

## Measured and passing
- **Frame 0:** beads within 0.7 px of HANDOFFS in both Lesson 5 (542.0 s) and Lesson 6, copy rings within 0.8 px, "?" identical. The five differences are exactly HANDOFFS' list.
- **Hosts:** feet land on 839–840, and Merc's body sits inside its box at x 30–190.
- **Determinism:** no `Math.random`, `Date`, `requestAnimationFrame` or timers in the kit.
- **Gold against chrome:** ΔE76 at least 28 under the tritan simulation.
- **Contrast:** the lit stair's name is 4.86:1. The care and feel blocks are at least 12 px apart between blocks.

## Needs a person
- Phone-size legibility of the ♯, the 30 px syllables and the ink-2 lines.
- Whether the lift, once it is visible, feels like "off the chart".
- The approach and title at 60 fps, with the sting.

ONE MORE PASS
