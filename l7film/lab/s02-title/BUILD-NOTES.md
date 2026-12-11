# s02-title: build notes

File: `compositions/s02-title.html`. `L.TITLE.build(room)` drawn from film time; the hook carried on S1's
pixels (one float layer, a `data-own="para"` group), leaving with `L.TITLE.typeOut`; the column at C0 as plain
lines from `L.TITLE.columnA` (49.23 to 49.53); both leaps from each pass's own first frame
(`MERC_ROOTS['m-*-s02'].t0`, 49.2667, scene 2.762), L.HOSTS.corners, `leap: { from }`; the floor fades in over the
crouch (0.15 s, linear) from the leap.

## The note's flights at the cuts (provisional values)

| Cut | Kit (title-check) | Board | Rendered still | Apart from the board |
| - | - | - | - | - |
| S1 to S2, 46.505 | (927.3, 568.6) r 9.0 | (926, 566) | (926.7, 568.1) r 8.9 (`clip-still-0.00.png`) | 2.2 px |
| S2 to S3, 50.105 | (489.7, 613.0) r 16.9 | (490, 613) | (489.1, 612.5) r 16.8 (`../s03-promise/clip-still-0.00.png`) | 1.0 px |

At the S1 to S2 cut the note's top is y 559, the hook's ink ends at y 212 (347 px clear), and the staff's top line
(y 584, 585.8 under the zoom) is 8.8 px below its edge as the staff fades in. S1's last frame (46.483) has it at
(909.8, 561.2).

## The leaps

`leaps-strip.jpg`: take-off 2.92, apex 3.13, landing 3.35, settled 3.45, a red rule at y 840. Through the crouch
both are held beyond the frame's edges; at the apex only their edges are in, and each floor light stays on
y 840 under them; both land on 840 and settle to x 110 and 1800. The one-frame step at take-off and the 0.1 s
settle are the lead's calls (141, 143), left as they are.

## Proofs

- `clip-60fps.mp4` (whole scene), `draft-30fps.mp4` (voice muxed; the scratch voice is silent here, -70 LUFS).
- measure.py: 0 s of holds at 60 fps and at 30 fps. clearance 0 failures, 0 still pairs. Seek order 0 px
  (3.58 after 0.5, 2.6). Contrast 8/8. clock-lint silent. merc-tags --check: 0 stale.
- The kit's notes hop in from `CHIME(k) - 0.3`, so at the cut three of the five are already mid-hop (the kit's
  L.TITLE.noteAt; the board gives 46.555 to 46.915 for the chimes).

## Fix pass 01 (LEAD-ANSWERS 150, items 1 and 4): progress

- The notes: `title.noteAt` replaced locally; note k stands at alpha 0 until its own hop, which starts at its chime
  (46.555 + 0.09 k) and lands HOP later; its ripple is keyed to the landing (a local `disp`, blended from the
  kit's over 0.3 s from 46.90). The bead is redrawn at its own rest while it stands.
- The column: the lines come up from 48.93 (`title` + EXIT), 0.02 s apart, 0.3 s each, to 40 % (plain alone).
- Rendered: `clip-60fps.mp4` (00:16) and `draft-30fps.mp4` (00:19): frames 0.00, 0.017 and 0.033 show the hook and
  the bead only. Measure, clearance and seek order to follow.
- Results (4 December): in the 60 fps clip, frames 0 to 6 (46.505 to 46.605) have no note pixel; the first
  note's ink shows from frame 7 (46.622) as it hops. The column's lines from 48.93; under the type only lines
  n 15 and below start before the type has gone (49.23), 62 px clear of its ink. measure.py 0.0 s of holds at 30
  and 60 fps. clearance 0 failures. Seek order 0 px (0.35; 3.30). merc-tags 0 stale. `fix01-first-frames.jpg`.
- Follow-up (LEAD-ANSWERS 152, 3), 4 December: the sting's five chimes sound on the notes' landings (46.855 +
  0.09 k), not at the hops' starts; the sting is made to fit the picture. STORYBOARD 2, HANDOFFS § The title and
  this scene's comments say so; the picture is unchanged, so nothing was rendered again.

## Fix pass 02 (LEAD-ANSWERS 156, 5), 4 December: the landing sparkles

- S2 does not draw them. Neither `compositions/s02-title.html` nor the kit (`assets/lib/`, `L.TITLE` in `lesson.js`)
  draws a sparkle, glint or star; the sparkles are in the hosts' passes (`assets/merc/m-blue-s02-merc.webm`,
  `m-orange-s02-merc.webm`, from 49.25 to the cut). So they go with the faces on the passes' list. S2's picture is
  unchanged in this pass; clearance 0 failures (218 frames), clock-lint silent.
