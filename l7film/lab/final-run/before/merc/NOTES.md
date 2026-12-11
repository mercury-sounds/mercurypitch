# Notes: the hosts' passes on the scratch clock (so a stop can resume)

Brief: `$S/briefs/l7-film-merc.md` (S = the session scratchpad). Write only in `merc/`,
`assets/merc/`, `tools/merc-*` (logged in `tools/CHANGES.md`) and DECISIONS from its next free
number. Every pass and every Chromium run goes through `$S/bin/heavy`, one at a time. Disk: keep
passes, chunks and sheets under 250 MB; delete own intermediates. Never repeat a render that
passed. A killed background render is restarted once, never two at once.

## Steps

- [x] 0. Read everything the brief names.
- [x] 1. Shots: `tools/merc-shots.py` adapted (the rides on the sirens' own paths, the 0.3 s sung
  breath, the turns as pose bias, Tavi's six looks, `breathe`'s rise, no singer for `climb` and
  `band-notes`), `merc/shots/*.json` written; `tools/merc-pass.mjs` reads a chunk's own
  `glideMouth` (S5's m-blue chunk is `open`, the "oo"). Lab stills looked at (deleted after).
- [x] 2. and 3. Render queue (finished 19:01:52 UTC, 28 of 28 done; resumed by a second agent after a stop). Render queue: `setsid nohup python3 -I tools/merc-queue.py > merc/queue.out 2>&1 &`
  started 17:09 UTC, 3 December. It is resumable: `python3 -I tools/merc-queue.py --list` shows
  what is done; if it died (`pgrep -af merc-queue` shows nothing and `--list` has `todo`),
  start the same command again, once. Log: `merc/render.log`. Then `python3 -I tools/merc-joins.py`.
- [x] 4. Contact sheet (run 19:08 UTC: merc/review/contact-sheet.png, 2242 x 3641; looked at: see Found). Contact sheet: `tools/merc-sheet.py` is adapted (not run yet: it needs every chunk).
  Run `$S/bin/heavy python3 -I tools/merc-sheet.py` after the queue, look at it once.
- [x] 5. Done 19:03 to 19:08 UTC: joins 24 of 24; verify 28 files, 32,848 frames whole; roots.js 28 entries;
  extents (merc-extents.py taught `ride`); PASSES.md written (merc-passes.py: two wording fixes). After the queue, in this order: `python3 -I tools/merc-joins.py`;
  `$S/bin/heavy python3 -I tools/merc-verify.py`; `python3 -I tools/merc-roots.py`;
  `$S/bin/heavy python3 -I tools/merc-extents.py`; `python3 -I tools/merc-passes.py` (adapted,
  not run yet); then the sheet. Then delete `merc/lab/dump/*.rgba` only if disk is short
  (PASSES.md's feet table and the joins read them).
- [x] 6a. `tools/CHANGES.md` (top section) and DECISIONS 106 to 115 are written. Fill the
  measured numbers into the hand-back, not into them.
- [x] 6b. Done 19:10 UTC (four stills, 6 s of Chromium): `merc/review/ride-vs-reach.png`, top row `ride`
  (m-blue-s05 decoded), bottom row `reach`, at siren - 0.1, + 1.4, + 3.0, + 4.6. Optional lab, after the queue: `$S/l7-merc-work/lab-reach.json` (the siren in `reach`),
  a few `--stills`, for the open question on `ride` against `reach`. Then hand back.

## State

Shots written and the queue is rendering (30 chunks and passes, about 33,000 frames, about 2 h).
Backups of Lesson 6's tools as they stood: `$S/l7-merc-work/merc-shots.l6.py`, `merc-pass.l6.mjs`.

## Found so far (for the hand-back)

- `ride` leans the body with the slope (0.076 of its 0.17 at the siren's 3.2 semitones a second);
  it does not raise the body with the pitch. The bundle's `reach` does (16 % of the height over the
  range, with a hue lean). The board's words describe `reach`, its call names `ride`.
- The renderer's ride mouth is a mount option: one for a render. S5's chunk `open` ("oo"); the
  trill has the closed smile, not `buzz` (S6 holds the "ng" too).
- The sung breath: the mouth's small o for 0.3 s; the body does not rise (no clean way in `sing`:
  pitch raises it but leans it and shuts the eyes). `breathe`: the idle's own breath, 2 %.
- Frame 0: Merc is rendered turned left, to the column (the board); Lesson 6's last tease frame
  has him turned right.

## Found by the second agent (19:02 to 19:15 UTC)

- Joins: 24 of 24 boundaries; 22 rendered byte for byte identical, 2 (s13 to s14) differ in size,
  roots the same. Verify: 28 files, 32,848 frames, whole. Roots: only m-blue-s12 moves x (the
  hops, 489.400 to 491.200, 0 to +0.38).
- Feet line measured 0.836 (225 px: 144 frames, 0.836 to 0.840; 300 px: 0.835), as the kit's FEET.
- `reach` against `ride`, measured on the first siren: the same at + 1.4 and + 4.6 (top row 55 of
  225, same crown); at the turn (+ 3.0) `reach` is 7 drawn px taller (top 47 against 54: + 5 %, about
  9 px at 300 shown) with its crown hue toward pink. So `reach` adds a stretch near the top only.
- `breathe` measured on the passes (body height, sub-pixel, middle columns): Merc + 2.3 drawn px
  (395.03 to 395.63; about 3 px shown at 300), Tavi + 4.0 drawn px (394.93 to 396.03; about 5 px).
- Disk at the end: assets/merc 58 MB, merc/ 36 MB (dump .rgba 33 MB kept: joins, verify and
  passes read them; the dump .png previews deleted, 7.7 MB). The lab crops and stills deleted.

## Fix round 01 (brief `$S/briefs/l7-kit-fix-01.md`; LEAD-ANSWERS 101 to 119), 3 December

Backups of what this round changed, as they stood: `$S/tmp/l7-fix01/shots-old/` (the four shot
files, which `tools/merc-inputs.py` compares) and `$S/tmp/l7-fix01/tools-old/`.

- [x] Shots (`tools/merc-shots.py`, written 19:59 UTC): m01-blue turned to Tavi from frame 0
  (`L6_LAST`, checked against Lesson 6's m-blue-s13 last frame: yaw 0.32, lookX 0.35001, lookY 0),
  no turn at o1; m01-orange turns to `EXIT_T` from o2's end over 0.3 s; a talker's arcs out by the
  first frame of each breath before a sung sound (and checked in `check_pauses`); S6 of m-blue in
  three parts (closed, `buzz` from pass frame 2083, closed from 2423); S12 of m-blue with the `dots`
  light slot at 0.
- [x] `tools/merc-inputs.py` (new): 7 of 28 chunks change (exactly the brief's list); the other 21
  were marked current with `--touch` at 20:00:02 UTC (`merc/review/inputs.md`).
- [x] Queue, started 20:00:06 UTC, detached, finished 20:46:50 UTC (no restart needed):
  `setsid nohup python3 -I tools/merc-queue.py --jobs=m01-blue,m-blue-s12,m-blue-s06,m01-orange,m-blue-s05,m-blue-s11,m-orange-s11 >> merc/queue.out 2>&1 &`
  Resumable: `python3 -I tools/merc-queue.py --list --jobs=<the same>`; if `pgrep -af merc-queue`
  shows nothing and a job is `todo`, start the same command again, once. Never two queues.
- [x] After the queue (all through `$S/bin/heavy` but roots and passes): `python3 -I tools/merc-joins.py`; `$S/bin/heavy python3 -I tools/merc-verify.py`;
  `python3 -I tools/merc-roots.py`; `$S/bin/heavy python3 -I tools/merc-extents.py`;
  `python3 -I tools/merc-passes.py`; `$S/bin/heavy python3 -I tools/merc-sheet.py`; look once at
  each changed moment. Clear the HyperFrames extract-cache entries the renders add (none expected:
  the passes do not use HyperFrames).
- [x] PASSES.md: the scale (drawn at three quarters of `size`, shown up to its size) and frame 0's
  facing (call 116, 108), through `tools/merc-passes.py`.
- [x] Frame 0 with the hosts (`lab/kit-frame0/COMPARE.md` § The hosts): both hosts' boxes within 3 px of Lesson 6's
  draft 03 at 524.60, Merc's eyes +17.9 px right of his centre in both, Tavi's -17.3 against -17.2.

Results (20:47 to 20:52 UTC):
- The seven renders: m01-blue 1380 frames at 195 ms (270 s), m-blue-s12 2379 at 186 ms (445 s), m-blue-s06 1843
  at 200 ms (370 s, three parts), m01-orange 1380 at 216 ms (298 s), m-blue-s05 983 at 192 ms (189 s), m-blue-s11
  3317 at 185 ms (615 s), m-orange-s11 3317 at 183 ms (608 s): 14,599 frames, 46.6 min of rendering. The WebMs
  replace the old ones (the film's folder grew 5 MB this round, 226 to 231 MB).
- Joins (`merc/review/joins.md`): 24 of 24 chunk boundaries byte for byte, roots the same. Inside S6: closed to
  `buzz` (2082 to 2084) byte for byte; `buzz` to closed (2422 to 2424) 3, 1 and 1 px off by 1 level (RGBA), 0 px
  over 2 levels as seen over the room, roots the same: the limit measured before the queue.
- Verify (`merc/review/verify.md`): 28 files, 32,848 frames, every one whole and decodable. Roots: `assets/merc/
  roots.js` rewritten, the same table (only m-blue-s12's x moves). Extents: 6 frames a host move from talk to the
  breath's no-arcs row; Merc's ride body left 0.238 to 0.247 S (the trill's buzz); no screen box changes.
- Contact sheet `merc/review/contact-sheet.png` (`tools/merc-sheet.py` updated, CHANGES): looked at once; frame 0
  Merc turned to Tavi, Tavi's slide-out turned right, no arcs on the four breaths (80.20, 135.71, 375.89, 384.68),
  the trill's lips buzzing and the "ng" closed, the hops' tops without the dotted arc (the faint echo trail stays),
  hop 1 placed in the air at x 373 on the 93.7 px arc. `merc/review/hops.png` (`--hops`) was not made this round.
- The HyperFrames extract caches (`/dev/shm/l7kit-extract`, `/tmp/hyperframes-extract-cache-0`) hold nothing of
  this round's. Backups in `$S/tmp/l7-fix01/` (2 MB) are kept for the lead.

Found:
- S6's parts, measured before the queue (a lab of both mounts on the same frames, then deleted):
  the boundary before the trill (pass frames 2082 to 2084, 118.667 to 118.733, 2.3 s into his
  silence) is byte for byte the same in both mounts. The boundary after it cannot be: a `buzz` mount
  turns the body's ripple phase about eight times faster through the trill, and the ripple (3 Hz,
  critically damped) has only his longest silence between the sirens to settle in (b13, 129.34 to
  130.07, 0.73 s). Over that silence the two mounts' frames differ on 4,346 px (largest 162 levels)
  at 129.27, falling to 3, 1 and 1 px off by 1 level on its last three frames (130.000, 130.033,
  130.067: pass frames 2422 to 2424, where the tool puts the boundary). The lead's other way (a
  second render swapped back at the trill's end) has the same limit or worse.

## Fix round 02 (brief `$S/briefs/l7-kit-fix-02.md`; LEAD-ANSWERS 120 to 140), 3 December

Backups of what this round changes, as they stood: `$S/tmp/l7-fix02/` (`tools-old/`, `shots-old/`, `kit-old/`,
HANDOFFS, BUILD-GUIDE, roots.js, PASSES.md) and the three chunks as they were rendered before it
(`$S/tmp/l7-fix02/old-merc/`, 6 MB: the raw passes with their floor light, for the strip; deleted once it was made).

The floor light (call 128): way (b). The renderer's hop and leap heights are constants (sim-choreo.ts at the
pin: GRAV 9.6, HOP air 0.41, apex 0.2017 units; CEL apex 0.22), no mount option or look changes them, so way
(a) needs a renderer change, which the pin forbids. So the pass frames the scene's lift shows are drawn
without the floor's light slots (pool, wash, footStreak, ring), and the kit draws the renderer's own
floorLight formula on the room's floor at the total height (L.HOSTS.floorLight, from the sidecar's `floor`
uniforms via roots.js).

- [x] `tools/merc-pass.mjs`: chunk `floorOff` (and `--floor-off=a-b` for a lab): setLook between frames; the
  sidecar's `floor` (uRoot, uColor, uShape, uRing a frame). Lab (`$S/tmp/l7-fix02/lab/`, hop 1, frames 13200 to
  13217 both ways): frames outside the off range byte for byte the same; the kit's formula equals the
  renderer's floor light in linear (ratio 1.00).
- [x] `tools/merc-shots.py`: `lifted`, JUMP_AIR, `floor_off`: m-blue-s02 [5, 17], m-orange-s02 [5, 17],
  m-blue-s12 [13203, 13215] and [13223, 13234]. `tools/merc-inputs.py` counts `floorOff`: 3 of 28 chunks change,
  the other 25 marked current (`--touch`).
- [x] Queue started 21:30:46 UTC, detached, one queue, finished 21:38:00 (no restart):
  `setsid nohup python3 -I tools/merc-queue.py --jobs=m-blue-s02,m-orange-s02,m-blue-s12 >> merc/queue.out 2>&1 &`
  Resumable: `python3 -I tools/merc-queue.py --list --jobs=m-blue-s02,m-orange-s02,m-blue-s12`; if
  `pgrep -af merc-queue` shows nothing and a job is `todo`, start the same command again, once.
- [x] After the queue: joins 24 of 24 (the six boundaries of the three chunks rendered identical), verify 28 files
  32,848 frames, roots.js (with `floor`, 204 KB), extents (only the in-the-air rows move, by 0.5 to 1.5 px), PASSES.md
  (the floor light, the hops' carry, the roots.js line: call 134).
- [x] Kit: `assets/lib/hosts.js` L.HOSTS.floorLight, floorSize, FLOOR_PAD; L.merc floorCanvas; L.mercGate draws it on
  the `floor.off` frames; L.HOSTS.hops linear carry (call 129). Lab pages `hops` (rewritten: first draw, call 135) and
  `leaps` (new): probe 21/21 and 19/19, seek 0 px, clearance 0, check 0 errors, clips 0.0 s holds; strip
  `lab/kit-floor/strip.png`. Frame 0 of the hops clip now drawn.
- [x] Renders: m-blue-s02 28 frames at 310 ms a frame (9 s), m-orange-s02 28 at 338 ms (10 s), m-blue-s12 2379 at
  173 ms (413 s); the three WebMs and sidecars replace the old ones in place (the folder grew 5 MB in all this round).
- [x] Contact sheet `merc/review/contact-sheet.png` (2242 x 3641), regenerated after the kit work: the hop's
  placement at the carry that ends at touchdown (x 405 at the top), the leaps' and hops' rows marked "the floor
  light in the air is the kit's" (the raw passes show none there). Looked at once: every changed moment is in
  `lab/kit-floor/strip.png` (take-off, top and landing of both hops and both leaps, the kit's placed frame beside
  the raw pass as rendered before the round).
- [x] The numbers at those moments (the pool's brightest point, a standing pool = 1; the renderer's formula at the
  height each draws it, which the lab proved equal to the renderer's own light):

  | Moment | Pass frame | Root y (u) | Scene lift (px) | Raw pass: light above the floor, peak | Kit: light, peak | Kit clip's floor band (G levels) |
  | - | - | - | - | - | - | - |
  | hop 1 take-off | 13203 | 0.000 | 11.8 | 11.8 px, 1.00 | on y 840, 2.99 | 11.0 |
  | hop 1 top | 13209 | 0.201 | 93.5 | 93.5 px, 2.88 | on y 840, 1.31 | 10.4 |
  | hop 1 landing | 13215 | 0.033 | 11.8 | 11.8 px, 1.09 | on y 840, 3.31 | 11.5 |
  | hop 2 take-off | 13223 | 0.018 | 11.8 | 11.8 px, 1.03 | on y 840, 3.31 | 11.9 |
  | hop 2 top | 13229 | 0.202 | 93.5 | 93.5 px, 2.88 | on y 840, 1.31 | 10.7 |
  | hop 2 landing | 13234 | 0.062 | 11.8 | 11.8 px, 1.95 | on y 840, 3.14 | 11.2 |
  | each leap's take-off | 5 | 0.025 | 10.4 | 10.4 px, 1.05 | on y 840, 3.28 | off frame |
  | each leap's top | 11 | 0.222 | 70.0 | 70.0 px, 2.78 | on y 840, 1.50 | 6.7 (Merc), 4.6 (Tavi), at the edge |
  | each leap's landing | 17 | 0.035 | 8.4 | 8.4 px, 1.10 | on y 840, 3.19 | 15.2 (Merc), 12.2 (Tavi) |

  A pool in the air is brighter at its peak than a standing one because the body no longer covers its middle (the
  renderer's `under`); the scene's lift is what the raw pass never knew, so its light rode up with him and stayed
  as bright as at 0.2 units. The near-floor residue: DECISIONS 119.
- [x] Intermediates deleted (`$S/tmp/l7-fix02/lab`, `py`, `old-merc`, the frame-0 renders); the backups stay (1.9 MB).
  The HyperFrames extract caches hold nothing of this round's. Disk: the film's folder 241 MB to 246 MB.
