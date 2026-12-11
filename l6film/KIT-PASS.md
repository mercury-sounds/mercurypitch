# Lesson 6's film: the kit pass (after the five scene groups)

Brief: `$S/briefs/l6-kit-pass.md`. S = the scratchpad, P = `$S/l6film`. Backups before any change:
`$S/l6-pre-kit/` (the kit `assets/lib/`, the scenes, HANDOFFS, STORYBOARD, BUILD-GUIDE, the board tools, CHANGES.md,
`lab/kit-src/`). Work files: `$S/l6-kit-pass/` (scripts in `bin/`, stills in `base/` and `after/`, logs).

The first rule: no scene's picture changes except where an item in group 1 says so, and every changed pixel is
accounted for.

## Status (resume from here)
- [x] Read: the common brief, LEAD-ANSWERS 110, 116 to 118, 120 to 124, 128, 131 to 136, A's and B's "For the kit
      pass", D's and E's fix and polish notes, BUILD-GUIDE § Proving a scene, CHANGES.md's newest entries.
- [x] Backups taken (`$S/l6-pre-kit/`).
- [x] Baseline: 140 stills, 128 MB (`$W/bin/stills.sh base`, log `$W/base.log`, hashes `$W/base/<sid>/SHA256`); seek
      order before (`$W/bin/seek.sh before`: `$W/seek-before/SEEK.md`).
- [x] Group 1 items (below), each with its numbers.
- [x] Group 2 docs and board tools.
- [x] Group 3: `KIT-HYGIENE.md`.
- [x] After: the same stills (`$W/bin/stills.sh after`), the comparison, crops.
- [x] Checks on every touched scene; once for the film.
- [x] CHANGES.md entry; hand-back.

## The sorted list

### 1. On screen now (a fix the film shows)
| # | Item | Calls | Where | State |
| - | - | - | - | - |
| 1.1 | Chapter cards' title fade: linear if shorter than 0.3 s | 116, 121 | kit `L.chapterCard` | DONE: in-fade linear over 0.35 s (was power2.out, 95 % by 0.22 s) |
| 1.2 | Ring timers at r 24 or more (phones), clearance kept | 131, 136 | kit `L.ringTimer`; S6 | DONE: r 24; S6's at y 479 |
| 1.3 | Matched cut S11 to S12: row lines snapped to whole pixels on both sides together (S11's last frame, S12's first) | 133 (132) | `L.RECAP.CUT_ROWS`; S11, S12 | DONE |
| 1.4 | Ghost line clipped at the hollow rings' edges | 110, 118 | S1 | DONE by S1 (polish 118); its mask became a clip path in 1.7 |
| 1.5 | The board's 8c pulse at the scene's 1.06 (was 1.08) | 122 | `tools/board-geom.py`, STORYBOARD 8c | DONE |
| 1.6 | Near-layer parallax under every slow push; else the per-layer rates of D and E (132), or name the move a zoom in HANDOFFS | 124, 132 | each slow push | DONE: S6 the turn's rates; F-swap and F-end slow zooms |
| 1.7 | Seek order on every scene: one late frame direct, and after two earlier frames; a failing scene takes its faded lines out of the paint (120); re-check after every push in S6 to S8 (128) | 120, 128, 116 | every scene | DONE: S1 failed, fixed (clip path) |

### 2. Docs and board tools now
| # | Item | Calls | State |
| - | - | - | - |
| 2.1 DONE | A's "For the kit pass" (S1 BUILD-NOTES): STORYBOARD 1d/1e/1f kicker; board-sweep landing 14.75; board-geom kicker; HANDOFFS § The cold open (kicker, sphere's specular, luma, the ghost's cut); HANDOFFS § The promise arrow; BUILD-GUIDE kit table and kit labs `open`, `coldopen` (the dimmed bead, the specular, the falloff); the S2 notes item is withdrawn (119) | 118, 119 | done |
| 2.2 DONE | B's "For the kit pass" (S7 BUILD-NOTES): STORYBOARD § Type chapter cards (121's clause), 5a, 7a, 7g; HANDOFFS "+4" (7g), § The cuts S4 to S5 (and S6 to S7); board-sweep "+4" 194.28; STORYBOARD § Build checks counts | 121, 123 | done |
| 2.3 DONE | The stale counts (STORYBOARD § Build checks: landings, word-keyed times) and the dimmed-bead docs (BUILD-GUIDE kit table, kit labs `open`, `coldopen`) | 117 | done |
| 2.4 DONE | `assets/lib/frames.js`'s note of the old end push span (524.44 to 530.64; now 525.34 to 531.54) | 135 | done |
| 2.5 | Every number from the scenes and tools as they stand | brief | rule |
| 2.6 | STORYBOARD's YouTube chapter list: six times truncated, not rounded, so each chapter starts at its cut (0:53, 1:10, 2:44, 4:52, 5:53, 7:22); the scene table's start column unchanged | coordinator (sound step's chapters run) | DONE |

### 3. Later, not in this pass (`KIT-HYGIENE.md`, for Lesson 7's first step)
| # | Item | Calls |
| - | - | - |
| 3.1 | `data-own` as `L.para`'s default | 96, 101, 128 |
| 3.2 | D's lit guide row | 128 |
| 3.3 | D's voice-line switch | 128 |
| 3.4 | D's path riding the gliding rows | 128 |
| 3.5 | S9's figures in `board.js` | 128 |
| 3.6 | D's per-layer push rig (one rate per layer, the floor about its horizon) | 132 |
| 3.7 | E's `CUT_LINE_A` in `L.RECAP` | brief |
| 3.8 | E's tspan part lighting | brief |
| 3.9 | `data-clear-skip` on `L.roomCut`'s ghost layers | brief |
| 3.10 | `L.typeLayer` re-laying text out after a scale change | 128, 131 |
| 3.11 | A faded line going out of the paint in the kit itself | 120 |
| 3.12 | Whether S1's ghost-line cut becomes `L.TUNE`'s default | 110, 118 |

### Not in this sorting (for the hand-back)
- The holds (120, 121, 133, 136): measured again on the whole film with the hosts' final passes (127); S6/S7's slow
  motion and S7's sheen are conditional on that measure. Not this pass.

## Log
- Seek order before (target direct, and after two earlier frames; `$W/seek-before/SEEK.md`): S1 34.59 FAILS (4553 px,
  187 by 16 or more, largest 37: bead edges 1, 2, 7 and ghost rings 1, 2, 7). S3 8.05 44 936 px by 1 level (whole
  frame); S8 46.00 414 px by 1; S10 26.00 98 px, largest 4; S2 2 px by 1; S6 46.21 2 px by 1; every other case 0.
- S1: ghost and copy out of the paint at alpha 0 (scene edit) did not fix it (4806 / 496 / 37). DOM diff
  (`$W/bin/seekdom.mjs`, every element, hidden ones too): identical, 1175 elements. After 12.11 alone: 0 px; after 24.21
  alone: the failure. So the state is Chromium's raster, carried from 24.21 (the lift). Running: straight order twice.
- 2.6 done (STORYBOARD chapter list, 6 exact replacements).
- S1 cause found: the ghost line's local mask (polish 118). With the mask blocked in the harness, 26.0 then 34.59 is
  0 px; with the lift's filter blocked it still fails. Fix (scene): the cut is now a clip path (the plane less the seven
  discs, even-odd; the first disc follows the pulse on "any"), same discs. After: 34.59 after 12.11, 24.21: 0 px; after
  26.0: 0 px; 20.00: 0 px. Straight order twice (1039 seeks): the chart matches; 67 px (3 by 16 or more, largest 21)
  differ at pill 1's right end, and 412 to 479 px against the direct frame there and at the right edge: Chromium's own.
- S3 8.05 (1 level), S8 46.00 (1 level), S10 26.00 (4 levels), S2, S6 (2 px by 1): DOM diff identical for S3 and S10;
  S8's differs only in paths under a line already out of the paint (S8's `unpaint`, 120) and the lift filter's slope
  "1" against "1.0000": no scene change; reported as Chromium's raster.
- Changes made (all logged in tools/CHANGES.md at the end):
  - kit `marks.js`: the card's alpha in linear over 0.35 s (1.1); `L.ringTimer` r 24 by default (1.2).
  - kit `recap.js`: `L.RECAP.CUT_ROWS` (1.3); kit `frames.js`: the end move's span 525.34 to 531.54 (2.4).
  - S1: the ghost's cut by a clip path, the ghost and copy out of the paint at 0 (1.7). S6: the ring at y 479 (1.2);
    the push and its return at the turn's layer rates (1.6). S11, S12: the cut's lines on CUT_ROWS (1.3).
  - board-geom: ring timers r 24 (and S6's at 479), the 8c pulse 1.06, the S1 kicker in 1e. board-sweep: the kicker
    landing 14.75, "+4" at 194.28. Both 0 failures (72 stills; 192 landings).
  - STORYBOARD (`$W/edits/sb.py` 15, `sb2.py` 5, plus 2.6's 6), HANDOFFS (`$W/edits/ho.py` 22 + 1), BUILD-GUIDE
    (`$W/edits/bg.py` 3), kit labs `open`, `coldopen` header comments.
- Measured: the cut's rows (`$W/bin/rowcon.py`): S11 last median 1.82 least 1.46 -> 1.98 / 1.96; S12 first 1.73 /
  1.51 -> 1.99 / 1.95; rows box S11 vs S12 mean 0.75 -> 0.05, on the 13 line rows 8.29 (largest 22) -> 0.67 (2).
- Running: after stills (`$W/after/`), then seek order after (`$W/seek-after/`).
- After stills (`$W/after/`): 140 compared, 13 differ, every one explained (crops `$W/crops/`, sheet `sheet.png`; the
  127 identical pairs removed, hashes kept in `base/*/SHA256`, `after/*/SHA256`). Seek order after
  (`$W/seek-after/SEEK.md`): S1 0 and 0; S8 46.00 now 0; S3 8.05 44 936 px by 1; S7 59.00 6 px by 2; S10 26.00 2 px
  by 1; S6 46.21 2 px by 1; the rest 0.
- Card fade (fresh renders in the harness, the title's ink share from the card's tIn, S5): before 0.25 at 0.033 s,
  0.62 at 0.10, 0.90 at 0.20, 0.95 at 0.25, 0.99 at 0.35; after 0.09, 0.28, 0.56, 0.70, 0.84 at 0.30, 0.99 at 0.35.
- S1 old against new, fresh pages (`$W/oldroot` = the backup's kit and scenes): 40.68 identical (so the baseline's
  1-level corner there was raster history); 27.13 to 36.18 differ only at the ghost rings', segments' and beads'
  edges (8872 to 9942 px, largest 44): the mask against the clip.
- S9 frame 0 fresh, old against new: identical (the baseline's 3 bottom-edge pixels were the run's noise).
- S1's probe: the lab's `probe-checks.js` stops at its sphere check (it reads the specular from the body, where it
  was before A's polish; A did not re-run the probe). Run from a copy (`$W/probe1/`) with that check reading the
  specular's own layer and the ring's want at HANDOFFS' new (1026, 646): 81/81.
- KIT-HYGIENE.md written (12 items and 3 found).
- Running: `$W/bin/checks.sh quick` (probe, clearance, contrast; log `$W/checks-quick.log`) and `$W/bin/clips.sh`
  (60 and 30 fps, measure.py; log `$W/clips.log`), results in `$W/checks/<sid>/`.
- Film-wide checks: root `hyperframes check` 0 errors (28 lint warnings: the new one S6's length, 330 lines over the
  300-line advice; 0 layout, 0 runtime; contrast 88 of 88); clock-lint silent; merc-tags --check 0 stale, 0 problems
  on all 14 scenes; board-geom 0 failures (72 stills), board-sweep 0 failures (192 landings).
- Quick checks done for S1, S4 to S8 (log `$W/checks-quick-1.log`): probes S1 81/81 (copy), S4 30/31, S5 34/34, S6
  79/80, S7 one failure, S8 99/100: every failure a ring timer at its old place (now 6 px right, or S6 6 px lower), as
  HANDOFFS now gives them. Clearance 0 failures each. Contrast all pass. The chain was stopped by the 30-minute limit
  in S9's contrast; resumed for S9 to S12 (`$W/checks-quick.log`). Clips S12, S11 done; resumed from S10.
- Clearance 12 to 13 px lists, before (the labs) against after: the same pairs in S1, S4 to S9 (0, 13, 8, 1, 3, 5, 0);
  no ring timer in any.
- S10's measure (60 fps) 2.0 s (2.0/30), longest 0.2, against the lab's 1.8 s: the added samples at 1.90 and 2.10 to
  2.30; fresh frames 1.85 to 2.35 old against new are identical (hosts hidden), so not the kit pass's.
- Quick checks done for S9 to S12: probes S9 71/72 (the ring at 1498.3, HANDOFFS' new 1498), S10 39/39, S11 61/61,
  S12 61/62 (the check's want adds 16 + 18; the ring stands 16 + 24 after the end, 1.9 px past the formula as it
  stood before, within the check's 3 px once r is 24). Clearance 0 failures each (S10 9, S11 5, S12 6 pairs at 12 to
  13 px, the same as before). Contrast all pass. Every lab file a tool wrote is back as the builders left it.
- Clips (60 and 30 fps, measure.py): S12, S11, S10, S9 both, S8 60 done. The chain then stopped on disk: HyperFrames'
  shared extract cache (`/tmp/hyperframes-extract-cache-0`) had grown 3.8 GB, all 18 of its entries made by this
  pass's renders (born 14:11 to 15:04, one per host per render); removed. `bin/clips.sh` now removes each render's
  entries right after it. Resumed: S8 30, then S7, S6, S5, S4, S1 (`$W/clips.log`; earlier logs `clips-1.log`,
  `clips-2.log`).
- Clips done (60 and 30 fps, whole scenes, measure.py; `$W/checks/<sid>/measure-60`, `measure-30`), holds inside the
  film, after (60 fps) against the labs' last 60 fps: S1 2.1 s (1.5/30), 0.4 [2.0, 1.5, 0.4]; S4 1.4 (2.4), 0.3
  [same]; S5 1.4 (1.1), 0.2 [same]; S6 3.4 (1.9), 0.4 [3.3, 1.8, 0.4]; S7 5.7 (2.9), 0.4 [same]; S8 3.8 (1.7), 0.3
  [same]; S9 4.0 (2.0), 0.3 [3.9, 1.9, 0.3]; S10 2.0 (2.0), 0.2 [1.8, 1.8, 0.2]; S11 2.4 (1.2), 0.3 [same]; S12 3.0
  (1.2), 0.4 [same]. 30 fps: S1 2.1, S4 1.5, S5 1.8, S6 3.1, S7 5.6, S8 4.1, S9 3.9, S10 1.5, S11 2.7, S12 3.4 s.
  No final holds but S6 0.1 and S8 0.2 (as before). The extract cache stayed empty after each render.
- PASS COMPLETE. Hand-back written (the coordinator's copy).
