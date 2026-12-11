# s12-recap, s13-next and s14-end: build notes (group E)

All three scenes' notes live here. `lab/s13-next/` and `lab/s14-end/` hold their own proofs.

## State
- [x] S12, S13 and S14 written; merc-tags --check clean for each (4 tags, 0 stale, 0 problems); clock-lint silent.
- [x] Board: board-sweep 0 failures, board-geom 0 failures, after the rows below.
- [x] S13 and S14 proofs: stills, 30 fps drafts with the voice, 60 fps cut clips, measure.py, clearance 0, seek order
      0 px, contrast, holds with the hosts masked 0.0 s.
- [x] S12 proofs on the final code (render of 4 December, batch 9): see § Proofs.
- [x] After the worker restart (07:50 UTC): every proof checked on disk. The last render queue (batch 9) had
      finished at 07:12, before the restart, and group E's /dev/shm items were already deleted. Nothing to re-run.
- [ ] hand back (the report is the hand-back message).

## Decisions
- One clock per scene (L.clock); every time from at(), word() or L.cue. L.wordIndex strips punctuation, so a repeated
  word is keyed `#2` ('today.#2' at 496.63, 'range.#2' at 514.68).
- Every leave rises 24 px (power2.in), at full alpha for its first 40 %, then linear (`rise`, S12 and S13 alike).
- Landings are by alpha at their place. The kicker's 18 px from the left is the kit's. S13's tease line rises 12 px in
  (the kit's L.fade); clearance holds it at 0 failures. S14's type is frame-fixed and comes in by alpha alone.
- The lead's call 164:
  1. No amber light travels a path unless a host sings. Every light added to cover a hold is a chrome mark (a run
     along a path, `pathRun`) or takes type from ink-2 to ink. The boarded amber hill in 12b stays.
  2. The answer stands under its question (12b): "a smooth hill · no steps" under question 1, "steps" lit from
     ink-2 on its own word (460.64), not a second landing.
  3. A card's outline leaves with its last line: each card's type fades ahead of its outline (m = (a - 0.4) / 0.6 of
     the card's leave), so no frame has type outside an outline that has gone (clearance: 0 failures).
- "Practise it." and the rest card's address are lit part by part but not scaled. At 1.08 the address came within
  2.2 px of the card's edge, and "Practise it." ran into the title's box (504.37 to 504.90). Unscaled, the address
  keeps 21.5 px. The rule under the practise card's title draws on "Practise" (504.32 to 504.92).
- S13 to S14: the beats' numbers fade with the grid's shrink and are gone by 543.535, before the shrink brings them
  within 12 px of the grid lines (at 543.85 they read 8.8 px). S13 and S14 share the time (L.cue, film time).
- Seek order: a float layer at rest leaves compositing (`settle`, S13), so a frame at rest renders the same whatever
  came before it. A layer first rastered mid-move kept that raster: S13's kicker, 1083 px, up to 64 levels, at
  531.445 after 530.945. Every line built here that fades out leaves the paint with display: none while it is out.

## Built here (the kit lacks it; the director decides)
- `band`: a soft light band run over a drawing on its word (S12 field and column; S13 grid and beat columns).
- `runOf`: the first of several runs that is lit.
- `pathRun` and `outlineRun` on it: a chrome light run along any path, or round a card's rounded outline
  (data-clear-skip, pathLength 1, two widths 10 at 0.18 and 2.5 at 1).
- `rise`: the rising leave above.
- 12e: the split of the field's strokes inside the bar's box (LEAD-ANSWERS 162).
- S12's bar lights: the foot and top edge runs, a run round the bar's outline, a run up each bracket. Unboarded
  bar-band lights cover holds inside speech, each on its word: EXACTLY, VOICE, HOW, COUNT (488.23, 0.85 s), ALWAYS;
  and a run along the rest card on TODAY1.
- S13: the landing squash on the claps (L.bead4.squash about each clap's foot), `ringAt` (the dashed rings' pulses
  about their centres), `settle`, the numbers in turn (1 2 3 4 1 2 3 4, 0.08 s apart, 531.35 to 532.11), the hook's
  words at ink-2 lit to ink as Tavi says them (L.para parts).
- Per-line and per-part lights on the cards (L.parts from ink-2 to ink), and the cards' type fading ahead of the
  outline.

## Proofs
S12 on the final code (4 December, 07:00 to 07:25):
- clearance: 4761 frames, 0 failures, no still pair under 12 px; "middle" against the slice's rect 13.0 px at
  18.418; 15 type boxes inside their own outline, least 21.5 px.
- the root check: 0 errors, Layout 0 issues over 7 samples, contrast 108/108 (`check.txt`).
- seek order: 0 px at every time tried, including 37.30, 53.20 and 55.50 (`seek-order.txt`).
- holds.py on the draft with the hosts masked (260 1680 560, and 260 1130 560 after the hops): 0.0 s of runs of
  0.4 s or more inside a line; no run of 0.4 s or more at all.
- measure.py on the draft: holds 1.5 s in all (0.6 s per 30 s), longest 0.2 s, no final hold. Six single-frame
  events, all 0.16 % of pixels or less: four inside the hosts' boxes (the passes), 459.23 (Tavi, and the hill's
  drawing head), 518.16 (the title rule's boarded light, 68 to 231 in 0.1 s, the kit's L.lit rise).
- the cut to S13: S12 at 79.185 against S13 at 0: 0 px (probe, no hosts). S13 at 12.69 against S14 at 0: 1289 px,
  none by more than 8, largest 3, all inside x 400 to 483, y 113 to 146 (the lockup's wipe edge).
- light rises (lightrise.py, hosts masked; a light that stays reads 0 there, so type lights are given by their
  tokens, ink-2 to ink, 58 levels): every run 40.8 levels or more (COUNT 40.8, EXACTLY 47.0, HOW 53.9, the
  brackets 56.5, ALWAYS 61.7, the slice 73.0, the bar's foot 83.5, TODAY1 88.1; the others 97 to 226).
  The column's top and foot lines 26.7; the address part by part 23.0. Where two lights overlap, the larger
  number counts both.
- The clip encodes (x264 veryfast, crf 16) differ from the render by up to about 50 levels at 1 px sharp edges
  (the 485.00 clip at x 381 flickers 49 to 83 on alternate frames; the render holds 49). The frames are the film's;
  the shimmer is the clip's encode.

Paths, per scene: `lab/<id>/draft-30fps.mp4` (30 fps, MIX=voice, aac 48 kHz),
`lab/<id>/clip60-*.mp4`, `lab/<id>/measure-*/`, `lab/<id>/CLEARANCE.md`, `lab/<id>/still-*.png`,
`lab/<id>/clip-still-*.png` (frames from the render at exact times), `lab/s12-recap/seek-order.txt`,
`lab/s12-recap/check.txt`, `lab/s14-end/check.txt`.

S14's check flags one contrast failure, "Pitch" in the lockup at 1.22:1 at 1.165 s. The checker reads the tspan's
fill as a flat colour; the kit's L.lockup fills it with url(#spectrum), whose stops read 7.49, 10.17 and 7.51 to 1
on the ground. It is a misread of the kit's gradient, not a failure of the scene.

## Fix pass 01 (brief l7-fix-E-01; LEAD-ANSWERS 169, 172): work list and state
Pre-fix copies of the scenes and the board: `$S/e-jobs/bak/pre-fix01/`.
1. [x] code: path runs never wrap (dash gap 1 + len + 0.05, offset +len to -1), move at one speed and fade over
   their last 0.25 s while moving (`pass`, `passOf`); the hill's run the same. Proof: head and tail per frame (todo).
2. [x] code: the rest card lands large (1.5, x 110 to 1094, y 228 to 666, baselines whole) and moves on
   "comfortable." (500.61) to its place by PANEL (501.25), power2.inOut, an SVG-side CSS matrix inside its layer.
3. [x] code: the 25 lines keep 24 % to the column (glide at R.CUT.a; the chart's lines raised 2x, easing to 1x with
   the column, 453.45 to 454.05); QUICK CHECK at 451.90; the grid's lines in from 530.15 (0.5 s, power2.out) in S12
   and S13 alike (LIN0).
4. [x] code: the cards are never composited (2D translate, will-change auto): seek order 0 px at 77.39, 77.90 (two
   ways), 78.14, 78.80, 78.94. Kept on the kit's layer (always composited) they still differed (64,103 px at 77.90),
   so settle() was not the cause. Cost: painted type steps by whole pixels in the 14 px drift (about 1 px every
   3 frames at its fastest); geometricPrecision and a hair of rotation did not change it.
6. [x] code: "not really · only a slice" under question 2 (R.ANSWER's place): "not really" on "Not", "· only a" on
   "only" at ink-2, "slice" lit on its word; the column's words leave on "only" (20 words or fewer).
7. [x] code: the hook's figures in Outfit 600.
8. [x] code: the seam's light on "how" goes (the bars' run on "how" instead); the rules and the underline leave with
   the type; the underline runs under each part as said, from "browser:"'s end to "test."'s end; the title rule's
   own light goes, a run along the rule on "today's" - 0.32 (1.4 s) takes its word and the 519.00 run.
9. [x] board: rows 12a, 12d to 12f, 12h to 12k, 13a, 13b; the six chrome runs; the history row for 58 (3) at
   475.15 (v2.2); board-sweep 0 failures, board-geom 64 stills / 71 moves 0 failures; CHANGES entry written.
- [ ] renders (one queue, `$S/e-jobs/run10.sh`, log `run10.log`, started 08:4x UTC): S11 at 60 fps in
  `lab/s12-recap/s11tail/` (my own project, D's folder untouched); S12, S13, S14 at 60 fps; drafts; clips at crf 10,
  preset slow; stills. If the container restarted, check the log and rerun the queue once.
- [x] run10 done (09:2x). From it: item 1 all 14 runs pass (`proof-lightruns.txt`); dip 1 passes at luma > 40
  (least 70 %) - at > 60 the 24 % lines (luma about 59) do not count; dip 2 failed (26 % at 530.25: the cards' type
  gone before the grid's lines were in). Fixed: the grid's lines from 529.95, 0.3 s (S12 and S13, LIN0). holds.py
  found two 0.4 s holds inside lines (461.66, 478.56): the hill's run to 0.95 s, the top edge's to 1.15 s. measure.py:
  the drift's whole-pixel steps (uncomposited cards) show as jumps, two as pops (77.83, 78.00): the known cost.
- [x] run11 rendered S12 and S13 (their drafts, all clips); dip 2 still fell to 25 % at 530.27: the practise card's
  panel fill (0.85) hid the grid's lines while its type was already gone. Stopped after the clips. Fixed in S12: each
  card's panel fill goes first (gone at layer 0.6). Snapshot check: > 40 holds 75 % at 530.30.
- [x] run12 done 09:43 (S12 rendered after the last edit; S13's run11 render; S11 and S14 run10, unchanged scenes).
  Proofs: light runs 14/14 pass (`proof-lightruns.txt`); dips at luma > 40: 70 % least (451.93, `proof-dips-451.txt`),
  74 % least (530.33, `lab/s13-next/proof-dips-530.txt`); at > 60 they read 7 % and 23 %: the lead's 24 % lines and
  the grid's lines (luma 40 to 59) are below that threshold. Seek order 0 px at 77.39, 77.90, 78.14, 78.80, 78.94,
  49.60, 49.80; S13 0.10 0 px, 0.40 968 px (largest 8, the kicker, as in the build round) (`seek-order-fix01.txt`).
  holds.py: 0.0 s of runs >= 0.4 s inside lines in all three; measure.py 1.0 s per 79 s (S12), 0.2 s (S13); the
  515.49 event is 0.06 % inside the hosts (x 1220 to 1790, y 662 to 812), not the rule. Clearance 0 failures x3; lab
  checks contrast 62/62 (S12) and 28/28 (S13); root check 0 errors, contrast 55/55, layout 0 issues; merc-tags
  --check clean x3; clock-lint silent; board-sweep and board-geom 0 failures. Cuts: S12 to S13 112 px > 24 (against
  1700 to 1900 per frame inside either side, the dots in flight); S13 to S14 17,490 (against 19,000 to 34,000: the
  grid's shrink); S11 to S12 388 (S11's end is still: encoding edges on the noticing line, no shift).
  /dev/shm cleaned; `s11tail/` deleted (run10 rebuilds it). Disk: labs 82 MB (S12 59, S13 14, S14 9.4).

## Fix pass 02 (brief l7-fix-E-02; LEAD-ANSWERS 173, 174): work list and state
Pre-fix copies: `$S/e-jobs/bak/pre-fix02/`. No critic round follows: every item proved here.
1. [x] seek order. `$S/e-jobs/movetest.mjs` (five ways of moving one serif line, each reached directly and in
   order): a composited pure translate bakes its fraction into the raster when first drawn mid-move (95 to 111
   levels); an uncomposited translate and an SVG attribute move are the same either way but snap to whole pixels;
   a composited translate with a 0.01 degree turn added is the same either way (0 levels) and lands at sub-pixel
   offsets, also when it is switched on from rest. So both scenes' `settle()` (after each draw) takes a float layer
   out of compositing at rest and composites it with the turn while it moves (every leave, the kicker's slide, the
   rest card's move). Question 2's pulse scaled its whole layer, which differed in either mode (13,431 px
   composited, 436 px uncomposited, the DOM identical): it now scales a group inside the layer by attribute
   (`q2G`, as `scaleText` does for the cards' chips), 0 px. Proof: `seek-order-fix02.txt`; the type's position
   per frame of two leaves: `proof-leavepos-fix02.txt`.
2. [x] the hook's gap: `dx 8` on the " 1" tspan (S13). Ink gaps on line 3 at 541.6: 14, 13, 12, 12, 11, 12 (of to 1),
   15, 12 px (snapshot; the render's still in the queue).
3. [x] the practise card's type, its rules and its glyph go to 20 % from 530.05 (its layer's leave) to 530.15, then
   to 0 by 530.35; the grid's lines start at 530.15 (0.12 s, power2.out), the panel fill gone by then. A first
   version stepped the type from 100 % to 20 % on one frame at 530.05 (the branch test was `LEAVE + 0.1`, the ramp
   never ran; snapshot levels showed it): fixed to `LEAVE + 0.2`. Run13's clearance then failed S12 ten times at
   530.21: the outline's 25 % stroke goes under 12 % at layer 0.48 (530.206) while the type (20 % and falling) and the
   rules still stood, so the tool took the card rule for the outline. The rules now go at pracType to the power 1.5,
   under 12 % from 530.145 (LEAD-ANSWERS 164, item 3: rules ahead of the outline); clearance 0 in 77.9 to 79.185, and
   S12 rendered again (run14). Proof: `proof-typealpha-fix02.txt`,
   `proof-dips-530-fix02.txt`, stills 78.74, 78.79, 78.84, 78.94 (530.10, .15, .20, .30).
4. [x] the glide starts 0.1 s later (451.50); the noticing lines leave 451.67 to 451.97 (alpha 0.32 or more to
   451.91); the kicker fades in over 0.1 s on "Quick" (451.83; alpha 0.43, luma 95, by 451.873). Proof:
   `proof-bright-451-fix02.txt`, `proof-cuts-fix02.txt`.
5. [x] the drift is gone (`dr = 0`); the carry's dots get 14 (1 - u) px down in both scenes, so they leave from the
   glyph's own dots (y 380). The still run from the underline's end (528.38) to the leave (529.95) is in `card`,
   a pause: the hold stands (call 173). Proof: `holds-fix02.txt`.
Board: STORYBOARD 12a, 12k, 13a, 13b and § The world's pauses paragraph; HANDOFFS § Moving type, the noticing
line, the kicker, the cards, the hook, the cuts S11 to S12 and S12 to S13; board-sweep and board-geom 0 failures
(a new 12a move); tools/CHANGES.md. Render queue: `$S/e-jobs/run13.sh` (log `run13.log`), through heavy; then
`run14.sh` (S12 and S13 again after the rules fix; S11's side of its join and S13's draft, clips and S14 from run13,
neither scene changed after it).
Results (after the last edit):
- seek order 46 of 46 at 0 px (`seek-order-fix02.txt`): S12 0.46, 0.47, 0.695, 10.75, 10.79, 14.17, 15.21, 21.65,
  23.515, 23.55, 37.89, 37.90, 37.94, 37.98, 37.99, 44.34, 45.00, 49.40, 49.57, 49.80, 65.77, 78.74, 78.79, 78.84,
  78.94; S13 0.57, 1.81, 5.425, 5.45, 11.055 and every 60 fps frame 542.983 to 543.233. The leaves track the rise's
  cubic within 0.89 px (question 1) and 0.69 px (the hook), in fractional steps (`proof-leavepos-fix02.txt`; the rise
  is GSAP's power2.in, u cubed: a first reading against u squared looked like a lag).
- the hook at 541.6, line 3's ink gaps: 14, 13, 12, 13, 11, 12 (of to 1), 15, 12 px.
- the practise card's type 0.181 measured (0.190 set) on the first frame a line shows (530.16, lines 0.138); lines
  0.005 or less before; lit >40 least 11,026 at 530.350, 75 % of the lower level (rule: about 40 %).
- the brightest 3x3 patch outside the hosts 120 or more on all 99 frames 451.36 to 453.0 (least at 451.893, the
  noticing line; the kicker from 451.91). S12's first frame: a snapshot at 0.00 is 0 px from fix 01's.
- holds.py: no run of 0.4 s inside a line in the three drafts; 528.3 to 530.0 holds 528.86 to 529.56 (0.7 s; 528.46
  to 529.86 with the right host masked from x 1130), in `card`. measure.py: S12 0.6 s, S13 0.5 s, S14 0.0 s per 30 s.
- clearance 0 failures on all three; contrast 43/43 (S12 at 0.6, 0.95, 22.34, 78.0) and 28/28 (S13 at 0.3, 11.055);
  clock-lint silent; merc-tags --check 0 problems; the root check 0 errors (23 warnings, as before).
