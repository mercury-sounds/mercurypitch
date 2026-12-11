# s05-siren: build notes

Scene 73.170 to 105.865 (32.695 s). STORYBOARD 5a to 5f. Kit: L.rangeChart, L.folds, L.label / L.plate / L.para,
L.chip, L.icon, L.outlineRect, L.mercGate. Hosts at Corners, 300 (PASSES s05).

## Anchors (scene time = film - 73.170)
- 5a: answer out up fast and the folds' label fade from `at('o3') + 0.03` (73.20); the opening on `word('o3','siren')`
  (73.59, 1.2 s power2.inOut); zones from `word('o3','do')` (74.19, 0.3 s), the two words 0.3 s later (74.49).
- 5b: stretch and glide on `word('b8','stretches')` (74.99, 0.8 s each way, sine.inOut); folds fade from the
  glide's end (76.59, 0.3 s); lines run on from 76.89 (0.6 s); chip on `word('b8','one')`; slide on
  `word('b8','low')` (0.6 s), ring 0.2 s after it lands.
- 5c: `at('siren')` to `at('siren','end')`, zoom F0 to F-siren with `L.steady(SIR)`; zones across the field from
  `at('siren') - 0.2`; the line lit while it sounds, settling over 0.6 s after.
- 5d: pull on `word('o4',0)` (1.2 s); chip out up fast on it; "no steps" and the travelling light on `word('o4','no')`
  (1.4 s); level top and bracket on `word('o4','turned')`; "turns round here" on `word('o4','inside')`; band light
  on `word('o4','lit')`; pulse on `word('o4','purpose')`.
- 5e: care panel in the 0.2 s before `word('b11',0)`; comfort line on it; Lesson 3's line on
  `word('b11','purpose','end')`; "no steps" out on `word('b11','a')`, "turns round here" and bracket on
  `word('b11','siren')`; "never the whole range" on `word('b11','whole')`; hatched ends on `word('b11','range')`.
- 5f: stanza lines on `word('b11','gentle'|'about'|'only')`, each with its part of the hill lit once (0.75 s).

## Built locally (the kit might offer these)
- **A light on part of the path** (`light()`): a 5 px amber core and a 17 px halo (0.18, data-clear-skip) over the
  siren between two of its own times, with its corners. Used for the travelling light (5d), the level top (5d) and
  the start / whole length / top with the stanza (5f; "start" is the first 0.8 s of the rise).
- **The band's light** (5d "lit"): an ink 10 % rect over the band's rows, column and field, under the chart, lit once.
- **Both hatched ends lit** (5e "range."): the kit's own hatch lines (column and field boxes, gap 8) drawn again in
  chrome 45 % over them, data-clear-zone, lit once (0.75 s: `L.envA` 0.15 / 0.15 / 0.45).
- **The care card of chapter 1**: panel (ground 85 %, chrome 40 %, 2 px, r 16; data-own / data-outline), the leaf
  icon, the comfort line and Lesson 3's line. Its outline lights once on "turn," (see holds below).
- Every local line that fades goes out of the paint with `L.show` (seek order checked: 0 px differ).

## Labels
Every label comes in by alpha alone (0.2 s linear, the board's default; no 12 px slide), so the standing rule on
slides near strokes holds everywhere. Leaving is up fast where the board says so (`L.fade` upFast).

## Added motions tied to words (holds inside speech)
On "up" (78.00) the note pulses once; on "down." (79.64) the parked ring pulses once (`L.pulse` bead); on "turn,"
(98.98) the care card's outline lights once. Not on the board; they break holds of about 1 s inside b8 and b11.

## Changes from the first render
The world type layer is rastered at 1.1 (F-listen), not 1.06: S6 needs 1.1, and the type then stands on the same
pixels both sides of the S5 to S6 cut (6 px differ by 16 or more, max 20, dust only; with 1.06 the column words,
"never" and the stanza differed, max 93). Stills 0.00, 13.27 and 32.68 are from after the change; the two clips
are from before it (it changes only the raster of the world type under the zoom).

## Fix pass 01 (critic B-01; LEAD-ANSWERS 147 and 151)
State: the three kit changes are in (range.js drift schedule, marks.js L.plate feather 7 px, bench.js TRILL_HZ 7.5);
the board rows 5a to 7d, board-geom.py and board-sweep.py are changed (both 0 failures). Backups of everything before
the pass: `$S/tmp/l7-fixB01/` (kit-old/, scenes-old/, the board files). S5's edits are written (clock-lint silent):
- 5d: "turns round here" inside the band at (1200, 292), no plate; the bracket's two 10 px end ticks (item 4).
- Holds (item 3): the stanza's parts light word by word ("speaking", "volume"; "as", "high", "as", "easy"); the chip's
  parts on "glide," "up and" "back down"; the note's small glide on "glide"; the run light again on the second
  "siren"; the top lit on "turned", a blink on "inside", once on "only"; the stanza's two travelling lights; the pulse
  on "purpose" twice; "middle" pulses on "middle"; the care panel's edge blinks on "When" and on "turn".
- "turns round here" and its bracket fade in place on "siren" (0.3 s, linear): inside the band the 16 px rise of
  "up fast" crossed the band's edge (clearance 1.5 px at 22.224). STORYBOARD 5e says so.
- The stanza's last line scales 1.08 on "easy." (a 0.45 s stretch left after the first round); done by 105.72.
- The 5d pulse ("purpose?", "purpose:") scales the bracket and the label about the bracket's top on the band's edge
  (1120, 252), not its middle: about the middle the label came to 11.9 px of the edge. HANDOFFS and board-geom say so.
- The stanza is set in parts; S6 sets it in the same parts (all lit), so the S5 to S6 cut matches (5 px of 16+ levels,
  as before the pass).
Proofs: `$S/tmp/l7-fixB01/scenes.log`, `final.log` and the logs beside them.

## Fix pass 02 (critic B-02; LEAD-ANSWERS 158)
State: done and proved, 4 December 05:02 (scratch and logs: `$S/tmp/l7-fixB02/`, backups in `old/`).
- Proof: the critic's `work/holds.py` on the new draft (`clip.mp4`, with the voice: aac 48 kHz stereo): runs of
  0.4 s or more inside a line 0.0 s (critic: 1.3 s), masked holds 4.2 s (critic: 5.5 s), no run of 0.4 s anywhere;
  measure.py 0.6 s (0.6 per 30 s), longest 0.2 s. The dip: 7.6 levels on average over the note; the hill's light 4.5
  over the hill (`lights.py`). Clearance 0 failures (least 13.7 px inside its own outline; one pair 12.6 px, as
  before). Contrast 19 of 19 at 17.83, 24.03, 24.43 and 24.90 (the plate over the lit hatch, and settled). Seek order
  0 px at "6.8,6.6,5", "26.3,26,24", "24.33,24,20", "13.27,5,10.3". The plate while the ends light:
  `plate-ends-lit.png` (the critic's crop at 97.6 against 97.2, 97.5, 97.8, 97.9 and settled). The cut to S6: 5 px
  differ by 16 or more (largest 17), hosts masked, as before.
- Kit: `L.PLATE` to `{ pad: 4, a: 0.80, feather: 12 }` (158, item 4); "never the whole range" is the plated label here.
- Holds (158, item 2, by the critic's `work/holds.py`): on "down." (79.64) the parked note dips 22 px and back
  (0.6 s, sine.inOut); on "turn," (98.98) a light travels the whole hill at a constant pace (1.05 s, `runL`).
- Drafts are rendered with `MIX=voice` (the drafts had no sound).
