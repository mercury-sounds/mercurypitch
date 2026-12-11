# s01-cold-open: build notes

File: `compositions/s01-cold-open.html`. F0, push to F-col on `b1`'s first word (4.31, 1.3 s), pull to F0 at
`b4` "sits" + 0.41 (37.605, 1.2 s; L.MOVES' anchor). Hosts: m01-blue and m01-orange at L.HOSTS.mercRight, each
with its key glow, sliding out right from `o2`'s end + 0.10 (L.HOSTS.slideOutRight); the floor fades with them.

## Rows and anchors

| Row | What | Anchor |
| - | - | - |
| 1a | frame 0: column look 0, three beads, bracket (ticks 0), "2 octaves"; kicker standing from frame 0 | 0 |
| 1a | top bead 1.2 + echo ring | `o1` "more" |
| 1a | her belief (beliefRow, float layer), dashes 0.4 s | `o1` "better" |
| 1b | kicker out 4.10 to 4.30 linear | `b1` word 0 - 0.21 |
| 1b | the tune's tag | `b1` "Twinkle"; out up fast `b3` "nine" - 0.325 |
| 1b | beads slide to the bracket | `b1` "asks" (CO.slideAt) |
| 1c | the lines look | `b2` "Books" (0.6 s) |
| 1c | "middle"; hatch draw 0.4 s and "the ends" | "voice"; "such" |
| 1c | ticks light 0.18 s apart | `b2` "two" - 0.57 (11.05) |
| 1c | halves light | "two", "octaves"; both again on `b3` "twenty-four." |
| 1c | label switch and the run up the lines | "twenty-four" (L.swap, CO.runLit) |
| 1c | belief out up fast | `b2` "most" - 0.58 (15.85) |
| 1c | pills, 1.08 pulse | "most"; "less" |
| 1d | ring timer (after the second pill) | `predict` |
| 1e | her tag "most of it?" | `o1a` "Most" |
| 1f | beads, line lights, thread | SL.onsets(`twinkle-col`) |
| 1g | check on, pill 1 dims; tag to "a fair guess" (L.swap) | `b3` "Less"; "half:" |
| 1g | light along the thread; frame closes | `b3` "the" - 0.615; "the" - 0.115 |
| 1g | label switch and the nine steps | `b3` "nine" |
| 1h | frame lights; pills layer out up fast | `b4` "slice"; "slice" + 0.06 |
| 1h | lift and slide (SL.lift) | `b4` "you"; "you choose where" on "choose" |
| 1i | label 3 out 0.3 s | SL.lift(..).ends.down (37.405) |
| 1i | words hide 0.3 s | the pull's start |
| 1i | zones to 25 %, chip lands, line 2 lit part by part | `b4` "singing", "feels", "easiest" |
| 1i | frame lights; chip line 1 | `b4` "your#2" - 0.43; "comfortable" |
| 1j | "you choose where" out up fast | `o2` "Why" - 0.40 |
| 1j | hook lines | `o2` "Why", "worth" |
| 1j | top tick 1.2 + echo ring | `o2` "highest" |
| 1k | column, bracket, chip out 0.4 s | `hook` - 0.105 |
| 1k | frame, thread, six beads out 0.3 s; bead 1 handed to the note, amber to chrome over 0.2 s | `hook` + 0.195 |
| 1k | the note in flight | L.TITLE.arrive (film time) |

## Built locally (the kit might offer)

- The bracket's top tick scaled 1.2 on "highest": L.column rings a tick but has no scale for one; the scene
  sets a transform on `co.el.ticks[2]` about its centre after `co.draw`.
- The hook as one paragraph unit: its two lines in one float layer under a `data-own="para"` group (as L.para),
  so clearance.mjs does not pair them. As two separate float labels they measured 10.9 px ink to ink (serif 60,
  baselines 130 and 200), an "arrives" failure at 43.344. S2 builds the hook the same way.
- The kicker standing from frame 0: `kicker.layer.place` directly (L.kicker.draw always fades and glides in).
- The note leaving the slice: a noteBead in `room.top` (the layer L.TITLE.build uses), amber at 70 % on bead 1's
  place, mixHex to chrome over 0.2 s, alpha 0.7 to 1.

## Proofs

- Stills: `clip-still-*.jpg` (from the 60 fps render; 0.00 and 46.48 kept as PNG, measured). `sheet-clip-stills.jpg`.
- Clips: `draft-30fps.mp4` (whole scene, scratch voice muxed), `clip-push-60fps.mp4` (4.0 to 6.0),
  `clip-1d-1h-60fps.mp4` (18.6 to 37.8, with sound: the director's), `clip-pull-60fps.mp4` (37.4 to 39.2).
- measure.py: draft 2.0 s of holds (1.3 s per 30 s), longest 0.2 s; push 0, pull 0; 1d to 1h 1.0 s (longest
  0.2 s: 29.4, 31.7, 36.4 the planned rest in the hatch). Every hold falls in a gap of the board's.
- clearance.mjs: 0 failures; 4 type-in-own-outline rows, least 11.7 px ("Less than half" at 18.219, mid pulse).
- seek order 0 px (41.9 after 5.7, 31.0; 6.0 after 40.0, 0.5). Contrast 53/53 pass. clock-lint silent.
- Frame 0 against `lab/kit-frame0/l7-frame-0.jpg`: mean 2.3 levels, none over 48. Host boxes Merc (1216, 660,
  1359, 849), Tavi (1729, 661, 1871, 843) against Lesson 6's (1219, 662, 1359, 847) and (1729, 662, 1871, 841);
  Merc's eyes right (to her), Tavi's left (to the column).
- The cut: hook ink (579, 85) to (1343, 212) in S1's last frame and S2's first, 55 of 15852 ink pixels differ.
- The slice's rest in the hatch: the gold frame's top edge stands at y 175 from 36.40 to 36.85 (60 fps frames).

## Fix pass 01 (LEAD-ANSWERS 150; brief `$S/briefs/l7-fix-A-01.md`): progress

- Kit changes made first (folds.js shimmer 6 then 9; slice.js beads over the frame on a 2 px keyline), logged in
  `lab/KIT-NOTES.md` and `tools/CHANGES.md`; kit lab folds and slice re-rendered and looked at. Backups of
  everything this pass changes: `$S/tmp/l7-fixA01/`.
- Scene edits done in all four scenes (items 1, 3, 4, 7, 9 to 13); board rows 1a to 4d, board-sweep.py and
  board-geom.py changed and logged (both 0 failures). Item 6 traced to the pass (see s03 notes). Next: renders,
  then measure, clearance, contrast, check, merc-tags, and the notes per scene.
- 00:24 restart: kit changes checked in place (the diffs in `$S/tmp/l7-fixA01/work/*.diff` still match). S2, S3
  and S4 drafts had finished; S4's 60 fps last 3 s was cut off and is rendered again whole. The rest runs from
  `$S/tmp/l7-fixA01/work/run-all.sh` (state in `run-all.state`; a finished batch is skipped on a re-run).

## Fix pass 01: results (4 December)

| Call 150 | What changed in S1 | Proof |
| - | - | - |
| 13 | The band's change at 7.36 to 7.96 is a close: each gap between the bands travels to the band's top or foot edge (the middle line stays), the inset goes to 0, the fill goes chrome to ink | `fix01-close-7.33-8.03.jpg` (draft frames 7.33 to 8.03) |
| 11 | "middle" lands on "octaves" (12.01), "the ends" and the hatch on "semitones" (13.71 to 14.11), after "alto," | `fix01-sheet-0-14.jpg` (12.30, 14.20); contrast 9/9 at 12.5, 14.2, 38.0 |
| 9 | A lit tune line goes to ink 70 % | line y 413: plain 30 levels over the ground, lit 64 (23.90); line y 613: plain 55, lit 92 (22.50). The old render: 29 to 46.5 |
| 10 | The count: S1's own function, nine steps 0.16 s apart from 30.12, the last up by 31.40, back 31.56 to 32.16 | `clip-still-30.60.jpg`, `31.30`, `31.80` |
| 5 (kit) | Each bead whole over the gold frame on its keyline | `fix01-slice-beads-30.00-36.60.jpg`, `fix01-slice-beads-36.60-x4.jpg` |
| 7 | "you choose where" leaves with the bracket's label, 37.40 to 37.70 | `clip-still-37.40.jpg`, `37.55`, `37.70` (60 fps) |
| 12 | A lean of 0.15 s before the slide (skewX about the feet, 45.155 to 45.305, then forward with the slide) | `fix01-lean-44.83-45.50.jpg`: top against foot 9 to 10 px back at 45.30 for both hosts |
| 4 | The slice holds to 46.10 and is gone by 46.40; the note lifts at 46.00 from the full slice, on a ground keyline (`noteKey`) while it rests on bead 1 | `clip-still-46.00.jpg`, `46.20`, `46.35`, `46.48.png`, `46.50.png` |

- Renders: `draft-30fps.mp4` (whole scene, voice), `clip-37.0-46.5-60fps.mp4` (571 frames, 37.00 to 46.50).
- measure.py: draft 1.8 s of holds (1.2 s per 30 s), longest 0.2 s, all the idles' still samples (150, 13);
  the 60 fps clip 0.2 s, longest 0.1 s.
- The cut: S1's last frame (46.50) and S2's first (46.505): the hook's ink identical in box (579, 85, 1343, 212),
  centroid 0.14 px apart; the note at (923.0, 566.7) and (926.9, 568.1), 4.1 px, which is 5 ms of its flight
  (at 46.483 it was at (909.7, 561.0)).
- clearance 0 failures (4 type-in-own-outline rows, least 11.7 px, as before). Seek order 0 px in 4 cases
  (7.66, 45.30, 46.30, 31.20). Root check passed (0 errors). merc-tags 0 stale. clock-lint silent.
- The 7.96 to 11.05 still stretch this pass left is answered by LEAD-ANSWERS 152, 1 (the follow-up below).
- The old stills of the earlier draft are in `$S/tmp/l7-fixA01/work/s01-old/`.

## Follow-up (LEAD-ANSWERS 152, 1), 4 December: the light on "voice type,"

- On "voice type," the whole bracket and "2 octaves" light once. A light runs up the bracket from its foot, from
  0.45 s before "voice" to "type," (8.105 to 9.005, linear): an ink stroke over its chrome halves through a
  gradient with a soft front (4 % of its length), in the bracket's own layer; each tick lights as the front passes
  it (tickLit). "2 octaves" pulses 1.2 about its left baseline on "type," (9.005 to 9.755; 52 px on screen, the
  board's counted pulse). The light runs back down from "tenor" (9.98 to 10.83), out before the ticks light (11.05)
  and before "middle" lands (12.005). It starts 0.45 s before "voice" so the stretch after the close (still from
  7.87) stays under 0.4 s; keyed at "voice" itself it would leave 0.69 s.
- Stills `clip-still-7.90.png` to `11.00.png` (10), sheet `fix01-followup-light-7.90-11.00.jpg`. The bracket lit over
  0, 18, 55, 100, 100, 100, 99, 62, 12 and 0 % of its length (ink 236 against chrome 202); "2 octaves" 219 px
  wide at rest, 262 at 9.15.
- Hosts-masked still runs, 7.9 to 11.1 (`fix01-followup-stills-7.9-11.1.txt`): the longest inside speech 0.20 s (0.25
  at a 600 px threshold, 0.32 at 700); before the light it was 2.69 s.
- `draft-30fps.mp4` again (whole scene, voice). measure.py 1.6 s of holds (1.0 s per 30 s), longest 0.2 s, none in 7.9
  to 11.1. clearance 0 failures (4 own-outline rows, least 11.7 px, as before). Seek order 0 px (9.15 after 30, 0;
  10.30 after 8.6, 45). Contrast 12/12 at 8.70, 9.15, 9.50 and 10.30; check 0 errors. merc-tags 0 stale.
  clock-lint silent. board-sweep and board-geom 0 failures (the pulse: 46 frames, least 16.9 px).
- Backup of the scene as fix pass 01 left it: `$S/tmp/l7-fixA01/scenes-old/s01-cold-open.fix01.html`.

## Fix pass 02 (LEAD-ANSWERS 156, 3; brief `$S/briefs/l7-fix-A-02.md`), 4 December: the bracket at rest and lit

- No kit change. The scene sets `stroke-opacity` on `co.el.halves` and `co.el.ticks` after `co.draw` (the kit sets
  their colour and the ticks' `opacity`, never `stroke-opacity`), and draws the halo itself: a `<g>` under the
  strokes, first in the bracket's own group, filtered by a Gaussian blur (1.2, `userSpaceOnUse` round the bracket),
  holding an ink copy, 3 px wide, of each half and tick and of the run's stroke (the `brlit` gradient), each at 55 %
  of its light. About 4 px on screen at F-col's 1.3x. `data-clear-skip` on the halo, as on the run's stroke.
- The rest: `BREST` (`at('b1', 'end')`, 0.3 s, sine.inOut, to 0.6), 7.09 to 7.39: after the push lands (5.61),
  before the light (8.105), in no camera move. First built over 0.4 s; that left measure.py's 7.20 sample a hold
  (largest change 15, the bar 16), so it is 0.3 s, and the ease is the motion over that sample.
- Lit: the run on "voice type," (its lit part), the ticks (11.05), the halves (11.62, 12.01) and 31.46.
- Measured (`$S/tmp/l7-fixA01/work/bracket-levels.py`: the stroke's peak luma, median over the half's rows):
  - pass 01, 7.90: stroke 200; lit at 8.60 234 (+34); 31.63 235.
  - pass 02: 7.00 (before the rest) 200; 7.20 181; 7.30 144; 7.90 130 (rest); ticks at rest 181 to 196.
  - lit: 8.60 lower half 236, 10.50 236, 11.77 235, 12.20 upper 241, 31.67 both 237 and 236; ticks lit 242 to 250.
  - the halo: 47 to 52 at 3 px from the stroke's centre, against a ground of 17; 20 at 5 px (gone by 6).
- Frame 0: identical to pass 01's (0 px differ). Against Lesson 6's tease frame (`frame0-cmp.py`, the critic's
  regions): column 1.97 (33), beads 2.29 (33), bracket 2.41 (43), the same as pass 01 by this measure (the critic's
  own: 1.96 (33), 2.23 (33), 2.44 (42)).
- Proofs: `draft-30fps.mp4` (whole scene, voice); `clip-still-0.00`, `7.20`, `7.30`, `7.90`, `8.60`, `10.50`, `11.30`,
  `12.60`, `31.50.png`; `fix02-bracket-rest-and-lit.jpg` (pass 01 at 7.90 and 31.63 beside pass 02 at 7.90 to 31.67).
- measure.py: 1.6 s of holds (1.0 s per 30 s: 1.03), longest 0.2 s, as the follow-up left it (the 7.20 sample is
  gone; 21.80 is no longer one, and 35.30 and 40.90 are, each at a largest change of 15 against the bar's 16).
  clearance 0 failures (4 own-outline rows, least 11.7 px, as before). Seek order 0 px (8.6 after 31.5, 0; 12.3
  after 7.3, 10.5). merc-tags 0 stale. clock-lint silent. board-sweep and board-geom 0 failures.
- Removed as superseded (the bracket at full after 7.09 in them): `clip-1d-1h-60fps.mp4`, `clip-37.0-46.5-60fps.mp4`,
  `clip-pull-60fps.mp4` and their measure folders, the follow-up's stills 7.50 to 11.00 and its light sheet, and
  `sheet-clip-stills.jpg`. `clip-push-60fps.mp4` (4.0 to 6.0) is unchanged and stays. The fix01 sheets left here
  show pass 01's bracket at full.
- Backup of the scene before this pass: `$S/tmp/l7-fixA01/scenes-old/s01-cold-open.fix02pre.html`.
