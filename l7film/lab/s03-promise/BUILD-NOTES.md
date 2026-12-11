# s03-promise: build notes

File: `compositions/s03-promise.html`. F0, static; the column at C0 plain; hosts at Corners.

| Row | What | Anchor |
| - | - | - |
| 3a | the note in flight until it lands on n 7, one echo ring | L.TITLE.flight (film time); lands `title` + LIFT + FLY (50.25) |
| 3a | kicker "BY THE END"; out up fast | `b5` "By"; "voice" - 0.335 |
| 3a | labels 1, 2, 3 (Outfit 44, x 760) | "warm", "start", "voice"; out up fast `b5` end + 0.03 |
| 3a | the glide to n 16 and back (0.65, 0.1, 0.65, sine.inOut) | `b5` "gentle" |
| 3b | the wander: n 12 (0.7 s), n 10 (0.5 s), n 7 (0.7 s) | `b5` "find" + 0.015 (54.50) |
| 3c | six outlines step out 0.12 s apart; their shared stretch lights | "voice"; "can't" (L.lit) |

Built locally: the six small two-octave outlines (2 px chrome, 70 x 132, x 820 + 110 i, y 630 - 22 i), each
fading in over 0.2 s linear while it slides 30 px from the left (0.35 s, power2.out), in one float layer that
leaves up fast with the labels; the shared stretch (y 630 to 652) is a chrome fill at 35 % x L.lit inside each.

Proofs: `draft-30fps.mp4` (voice), `clip-still-*.jpg` (0.00 PNG, measured: the note at (489.1, 612.5) r 16.8).
measure.py 0.1 s of holds (3.70). clearance 0 failures. Seek order 0 px (9.6 after 0.1, 5.0). Contrast 8/8.

## Fix pass 01 (LEAD-ANSWERS 150, items 3, 4 and 6): progress

- The six outlines are open bands (chapter 5's open state): two side lines each, stroked with a vertical gradient
  that is 0 at the ends and full 12 px in (L.BANDS.SOFT); the fill (ink 2.5 %) and the shared stretch's light use
  the same gradient. No top or foot edge.
- The column's lines at 40 % (plain alone). Measured on stills: 25 lines, 42 levels over the ground at 8.40 and
  9.60 (S4's first frame 41; S4 after "vocal" 31, the board's 30 %).
- Rendered `draft-30fps.mp4` (00:21) with stills 0, 0.15, 0.60, 2.98, 5.00, 7.30, 8.40, 9.60.
- Item 6 (the hosts' faces across the S2 to S3 cut): S2's last frames show pass frames 24 and 25, S3's first shows
  pass frame 26 (consecutive; the s02 and s03 chunks agree at 25 to 27 within codec noise). The pass itself
  changes the expression over 24, 25, 26 (closed arcs, small dots, large ovals) while the landing sparkles
  vanish, as celebrate turns to talking for `b5` at 50.12. Nothing on the scene side; for the passes' list: move
  the expression change off the cut. Evidence `faces-across-cut-pass-frames-22-29.jpg`.
- Results (4 December): `fix01-outlines-8.40.jpg` (8.40, 0.60, and a crop of the six outlines: sides only, soft
  ends, no top or foot edge). measure.py 0.3 s of holds (0.9 s per 30 s), longest 0.2 s (3.70). clearance 0
  failures. Seek order 0 px (8.40 after 9.6, 0.1). merc-tags 0 stale.

## Fix pass 02 (LEAD-ANSWERS 156, 2 and 4; brief `$S/briefs/l7-fix-A-02.md`), 4 December

- **The labels (2).** The first two land at ink-2 with the kicker (BY + 0.1 and + 0.2: 50.225, 50.325) as
  `parts([text])` tspans, and light to ink as they are said (51.51, 54.03; 0.3 s linear, and stay lit). **The third
  lands lit on "voice" (57.13), as before**: the kicker stands to 57.10, and with it up all three dim labels would
  stand 23 words; STORYBOARD § Type and board-sweep fail on 21. One-line flip in `LABELS` (`land: BY + 0.3`), but
  then the kicker must leave by 50.12 or the 20-word rule must give: the lead's call.
- Levels (`type-levels.py`, 99th percentile luma of each label's box, ground 18): 50.70 dim 184, 182; 51.60 "warm"
  202 (lighting); 54.10 243, and "start" 196 (lighting); 57.20 243, 243, and the third 99 (landing); 57.60 all
  243. hyperframes check at 0.60 and 7.50: 6 of 6 contrast samples pass, 0 errors. By the palette, ink-2 on the
  ground is 8.89:1 and ink 16.02:1.
- **The outlines (4).** `FILL = 0.08`, S3's own: the six are drawn here (chapter 5's open gradient), not through
  `L.bands`, so the kit's `L.BANDS.FILL` (S9's) is untouched. S3 still reads `L.BANDS.SOFT` and `L.BANDS.SIDE`:
  if group C's pass changes them in `bands.js` (call 157, 3), the six change with them. The wash: a rect over y 625 to
  657 with its own gradient sampled every px, a smoothstep over 10 px across each edge of the shared stretch (630 to
  652) times the band's own soft ends; chrome at 30 % of `L.lit(t, CANT)`.
- Measured (`wash-profile.py`, luma down each outline's middle): fill 32 to 34 against a ground of 15 to 18 (pass
  01: 20 to 22). On "can't" the stretch peaks at 84 to 86 (pass 01: 85 to 87), and the largest step between two
  neighbouring rows is 10 to 15 levels (pass 01: 59 to 65 in 1 px at y 651).
- Proofs: `draft-30fps.mp4`; `clip-still-0.10` (50.20), `0.60` (50.70), `1.50` (51.60), `4.00` (54.10), `7.09`
  (57.20), `7.50`, `7.79` (57.90) and `8.49` (58.60) `.png`; `fix02-labels-and-outlines.jpg`;
  `fix02-outlines-57.90-58.60.jpg` (pass 01 above pass 02).
- measure.py 0.2 s of holds (0.6 s per 30 s), longest 0.2 s. clearance 0 failures (582 frames). Seek order 0 px
  (8.5 after 0.6, 7.6). merc-tags 0 stale. clock-lint silent.
- Removed as superseded: pass 01's stills 0.00, 0.15, 2.98, 5.00, 7.30, 8.40 and 9.60, `fix01-outlines-8.40.jpg`,
  `sheet-clip-stills.jpg`. Backup: `$S/tmp/l7-fixA01/scenes-old/s03-promise.fix02pre.html`.
