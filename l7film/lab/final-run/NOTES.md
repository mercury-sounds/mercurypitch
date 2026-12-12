# Lesson 7's final run: notes to resume from (brief `$S/briefs/l7-final-run.md`)

Run from the film's root (`l7film/`), every heavy job through `$S/bin/heavy`, one at a time. The log of
record is `tools/CHANGES.md` (11 December, the final run). Part A is the hosts' final passes on S1 to S14
at 60 fps and the checks after them; Parts B and C wait for the director's word. Start state: the film as
the voice import's part 3 left it (560.895 s, S14 from 554.695; LEAD-ANSWERS 182).

## Where the run is

| Step | What | State |
| ---- | ---- | ----- |
| 0 | Copies of what the run rewrites: `lab/final-run/before/` (14 scene files, `merc/`, `assets/merc/` as `assets-merc/`, `index.html`, `scenes.js`, the merc tools; `before.sha256`, 100 files, the dumps not hashed). Lab files the checks overwrite: `before/lab-files/` (S8's checks.js, kit-probe and kit-gauge results, each scene's CLEARANCE.md and clearance.json/html, `lab/<id>/proj` for S8 to S14) | done |
| A1 | clock-lint silent (exit 0, `logs/01-clock-lint.txt` empty: nothing to mark); `check` through heavy: 0 errors, 23 warnings (`logs/01-check.txt`, the old-clock `L.mercGate s12-recap` among them) | done |
| A2 | `merc-shots.py --final` adapted (tools/CHANGES.md, 11 December); non-final output proved byte for byte (`nonfinal-check/result.txt`); shots and envelopes written (`logs/02-merc-shots-final.txt`, `merc/final-report.md`); tags written, `--check` 56 tags 0 problems (`logs/02-tags-*.txt`); stills `stills/sheet.png` | done |
| A3 | the 28 jobs at 60 fps (`merc-queue.py --order=final`) from `run-passes-A.sh` (lock `run-passes-A.lock`, state `run-passes-A.state`), started 09:27:05 UTC under `timeout 10h`; then roots, joins, verify, extents, tags check and margins, PASSES.md, sheet (`logs/03-*.txt`) | done 13:40 UTC |
| A4 | `run-checks-A.sh` (13:43 to 15:12 UTC, `checks-A/`): check, kit gauge probe, seek order S2 and S12, per scene probe, clearance, 60 fps clip, measure.py, mholds.py, contrast; lab projects put back. All pass but S8's clearance (2 failures at 54.95, a finding: `checks-A/s08-middle/shots/`, `run-extra-A.sh`). Holds: `holds-table.py` | done |
| A5 | the items 3 to 6 look (`lab/final-run/look36.py`, `faces.py`, sheets in `look/`): items 3 to 6 drawn from the rendered chunks and looked at (10:20 and 12:20 UTC); what was seen is under "The look" below; then hand back Part A | handed back 15:20 UTC; accepted (LEAD-ANSWERS 183) |
| 183 | LEAD-ANSWERS 183's two scene fixes (S8 the column's words leave by SHRINK, line 288; S4 one bead pulse more at `WHAT - 0.15`, line 121), copies first in `before-183/`; then `run-183.sh` (lock, state `run-183.state`, `checks-183/`, `clips-183/`): check, clock-lint, and for S4 and S8 the probe, clearance, the 60 fps clip, measure.py, mholds, contrast; lab projects put back. Erratum line in CHANGES.md | done 15:34 UTC: check 0 errors, clock-lint silent; S8 clearance 0 failures; S4 "note, what" 0.3 s masked; probes 0 FAIL; contrast 0 findings (CHANGES.md) |
| B0 | `run-seek-B.sh` (waits for run-183's lock; state `run-seek-B.state`, output `seek-B/`): S7 scan 0.25 to 17 s, S8 window 33.2 to 38 s, every piece start at film 30 k, the candidates film 175.0 and 200.0 | done 15:41 UTC: S7 residual 8.0 to 16.5 contains film 180.0, so piece 5/6's boundary moves to film 175.0 (frame 10500; `render-pieces.sh` `span`); S8's lasts 33.30 to 33.34; every other start 0 px (CHANGES.md) |
| B1 | `render-pieces.sh` (L6's, copied: paths, 560.895 s, 33,654 frames, 19 pieces of 1,800 but 5 (1,500) and 6 (2,100); disk floor 1,100 MB; each piece's record `renders/pieces/piece-NNN.json`, table `PIECES.md`; piece projects in `$S/l7film-pieces/`; state `render-pieces.state`; logs `logs/B1-*`) | done 17:11 UTC: 19 pieces, 15:42 to 17:11 (check 2.6 min, then 3.3 to 6.1 min a piece), 165 MB; lint 0 errors on each; no extract-cache entry added |
| B2 | `finish-film.sh [step]` (join, mux, joins, frames, measure, cuts, sync, sheets; state `finish-film.state`; lock `finish-film.lock`; outputs `renders/film-draft-01*.mp4`, `review/film-01/`, `review/film-01-measure/`) | done 17:50 UTC (all steps exit 0); `joins-motion.py` 17:52; `run-straddle-B.sh` (joins 9000, 10500, 21600) 17:50 to 18:04; `tools-B/sync-lag.py` (`review/film-01/sync/LAG.md`). Results in CHANGES.md |
| B3 | hand back Part B (SubagentHandback) | handing back 18:10 UTC; no Part C |

## LEAD-ANSWERS 185 (critic F-01's calls, ONE MORE PASS), from 19:00 UTC

| Step | What | State |
| ---- | ---- | ----- |
| 185.0 | copies of every file the round touches: `before-185/` (7 scene files and S14's, `merc-shots.py`, `mix.py`, `merc/shots/`, `merc/review/`, the 12 chunks the shots change and their dumps, `roots.js`, the stems, `full.wav` and `music-only.wav` as lossless FLAC (samples proved identical; `audio/wav.sha256` holds the WAVs' own hashes), the 19 piece records, the lab files the checks touch; `before-185.sha256`, 376 files). The pieces' MP4s are not copied: `film-draft-01.mp4` holds their video stream as joined | done 19:03 |
| 185.1 | item 1: `merc-shots.py` (NO_WINK: no `listen` for Tavi on Merc's lines from b30 to b42a and b41, none for Merc on o10, o11; NO_WINK_TURNS; plan_final step 2b and `Track.one_blink`: at most one blink where `listen` held its shut eye; `lab/final-run/nowink-blinks.py merc/shots`: 0 lines bad); the eye measure `eyes.py` calibrated on the old chunks (`eyes-185/old-*.txt`: 3 held runs in S10, 9 in S11, 2 for Merc in S8, as the critic found); shots written 19:14 (`logs/185-merc-shots-final.txt`); `logs/185-merc-inputs.md` (12 chunks, 16 touched current); the queue `run-passes-185.sh` (state `run-passes-185.state`; resume: rerun it, it skips done jobs) started 19:14:38; the eye measure on the new chunks: m-blue-s08 0 held (o10, o11), m-orange-s10 0 held (was 3), m-orange-s11 0 held (was 9; 41 single-frame ONE runs, 40 blinks over 98.7 s): `eyes-185/new-*.txt`. Queue done 22:06; roots, joins, tags check (56 Merc tags, 0 stale, 0 problems) and margins in the project; verify, extents, PASSES.md and the sheet failed there on the 3 December dumps as in Part A (11 false problems; IndexError), so they ran on Part A's view root (`run-view-185.sh`, state `run-view-185.state`, logs `185b-*`): verify 1 problem (m-blue-s09's 12686, as in Part A), extents as before but fewer listen frames, PASSES.md and the sheet written; installed in `merc/review/` (verify.md, extents.md and .json, contact-sheet.png) and `merc/PASSES.md`. nowink-blinks: 0 lines bad; each NO_WINK line's speaker is in `sing` through it | done 22:20 |
| 185.2 | items 2 to 7: the scene edits (S1, S3, S6, S9, S10, S11, S12); S14 unchanged (item 7d: Lesson 6 does not label its carried column). Quick probes `quick-probe-185.sh` (shots in `probe-185/`), all exit 0, 0 FAIL; S11's together pulse moved about the row's centre after the first probe (two capsules touched) | done 19:30 |
| 185.3 | the changed scenes' checks as in 183 (`run-185.sh <scenes>`, lock, state `run-185.state`, `checks-185/`, `clips-185/`): S1, S3, S6 started 19:30 (beside the merc queue, through heavy's other slot), S9 and S10 after their chunks; S9 run three times: the beads on their onsets left a 0.4 s hold at 277.57 (`checks-185/s09-types-first/`), the light `NOTEX` across all six fills then hid note 1 from the sync check (`checks-185/s09-types-second/`), so it now leaves Bass's fill still (third run 20:41 to 20:51: clearance 0 failures, measure 1.1 s, masked holds the same as Part A's, contrast 45/45 and 51/51, sync 6 of 6 read at +12.7 to +15.7 ms; the seek rule at S9's two piece starts again 0 px; clock-lint clean); S11 run twice: the first (21:00, `checks-185/s11-your-turn-first/`) found the question on "How" inside the 1.2 s pull and on the leaving guide's hill (clearance 1 failure, -1.3 px at 415.48) and the silence before `feel` uncovered (0.7 s still at 420.39); the question stays on "feel?" (item 4's S11 half reported, not made: board-sweep check 4, LEAD-ANSWERS 63 (8)) and the shared light rises from the line's end; second run 21:26 to 21:48: probe 0 FAIL, clearance 0 failures, measure 1.9 s (longest 0.4), masked holds 19.9 s (Part A's plus 0.4 s at 420.39 in "uncomfortable?" and 0.4 s at 422.60 in the pause), contrast 58/58 and 48/48; seek at S11's four starts again 0 px; S12 run twice: the first (21:48, `checks-185/s12-recap-first/`) found 8 practise items outside their own outline as they were revealed from their tops (to -37.5 px); revealed from their feet, second run 22:05 to 22:18: probe 0 FAIL, clearance 0 failures (least 5.0 px inside the outline), measure 0.8 s (longest 0.2), masked holds the same as Part A's, contrast 72/72 and 85/85 (frames `checks-185/s12-recap/frames/`: the panel's first frame is its 40 px strip, the first line in from the second). Root check 0 errors, 25 warnings (2 new: S1 325 lines, S3 315); clock-lint clean after every edit. Seek rule at the changed scenes' piece starts: `run-seek-185.sh` (state `run-seek-185.state`, `seek-185/`): all 0 px, S9's and S11's again after their last edits | done 22:18 |
| 185.4 | item 8: the whoosh shelf in `mix.py` (-9 dB from 1.5 kHz, tried first with `whoosh-shelf.py`); `full.wav` re-mixed through heavy (`logs/185-mix.txt`: gain -0.90 dB as before, -16.0 LUFS, -2.8 dBTP); `music-only.wav` byte for byte as before (its sha256); full.wav differs only inside the eight whoosh spans; `assets/audio/cache` removed. measure.py audio on the critic's two files rebuilt from the stems (`fx-files.py`, `audio-185/old`, `audio-185/new`): the whooshes' 2-8 kHz lift 5.4 to 6.6 dB before (the critic's numbers), 2.2 to 3.5 after; in band still +13.8 to +18.5 dB over the music | done 19:44 |
| 185.5 | the seek rules at the changed scenes' piece starts; the pieces whose records no longer match, re-rendered: `pieces-stale.py` found all 19 (each piece holds a changed scene or pass); their MP4s removed by literal path, `render-pieces-185.sh` (state `render-pieces-185.state`, logs `185-B1-*`) 22:18 to 23:48: check 0 errors, 25 warnings; 19 pieces, lint 0 errors each, peak use 9.90 GiB (piece 15), least free 4.79 GiB; the extract cache unchanged; `pieces-stale.py` after: every piece matches; piece 0's frame 0 the same as draft-01's (0 px) | done 23:48 |
| 185.6 | join; mux with item 9 (800 samples later) into `renders/film-draft-02.mp4` and its music-only; Part B's checks on draft-02 (`finish-film-02.sh`, `review/film-02/`): joined 33,654 frames (169 MB); joins as draft-01's but join 5 (S6's lanes: 17,402 px above y 520, encoder noise on the thin strokes); both films 560.900 s, 182 MB, sound +800 samples at all six times; -16.0 LUFS, -2.8 dBTP (music-only -30.6); frames 0 to 2 as draft-01's, frame 0 equal to draft-01's; measure 5.5 s inside, longest 0.4; cuts as draft-01's; sync on the muxed sound 53 read, 3 over 33 ms (twinkle 2, 3, 5), median shift -17.2 ms; sheets `film-draft-02-contact-*` | done 00:25 |
| 185.7 | hand back; `lab/final-run/shots-185b/` and the scratch `tmp185/` (this run's own) removed by literal path; `before-185/` kept until the F-02 critic hands back | done 00:30 |

Disk (LEAD-ANSWERS 185, addendum, from the coordinator): draft-01's two films may be deleted, by literal path, once
draft-02's picture is joined and its joins check out (before the mux if the 1,100 MB floor would be crossed sooner),
and the frames under `review/film-01-measure/` once draft-02's measure is written (its .md reports kept). Nothing else
is deleted for room; `before-185/` stays until the F-02 critic hands back. Draft-01's frame 0 and its sound offset
(0 samples) are kept first in `lab/final-run/draft-01-keep/` for draft-02's checks. Deletions, as made:

| When (UTC) | Deleted (literal path) | Free before / after |
| ---------- | ---------------------- | ------------------- |
| -          | none: from 21:26 the disk held 6.7 GB or more free (space freed outside this run), so draft-01's two films and its measure frames were kept; draft-02's join and muxes left 6,756 MB free | - |

## LEAD-ANSWERS 187 (critic F-02's calls, Part C), from 00:59 UTC on 12 December

The worker restarted at about 00:55 UTC; nothing of this run was running then. Disk 6,022 MB free at the start.

| Step | What | State |
| ---- | ---- | ----- |
| 187.0 | copies of every file the round touches: `before-187/` (`merc-shots.py`, S11, `merc/shots/`, `merc/review/`, `PASSES.md`, `final-report.md`, the 19 piece records and PIECES.md; the chunks the shots change added once known) | done 01:05 |
| 187.1 | Fix A: NO_WINK widened in `merc-shots.py` (both hosts, b29's start to b53's end, and b51); shots written; `merc-inputs.py before-187/merc/shots --touch`; the changed chunks by `run-passes-187.sh`; merc checks on the view root; eye measure, nowink-blinks, tags, the wink counts per host | todo |
| 187.2 | Fix B: S11's hill fades over the pull's first 0.6 s, the question from 415.30 to 415.60; stills at 415.30, 415.45, 415.60, 416.00; S11's checks (`run-187.sh`) | todo |
| 187.3 | the pieces the hashes prove changed (`pieces-stale.py`), rendered by `render-pieces-187.sh` | todo |
| 187.4 | join, prove the joins, mux `renders/film-final-60.mp4` and its music-only (+800 samples, 560.900 s); the final's measures into `review/final-film/` and `review/final-measure/` (`finish-final.sh`) | todo |
| 187.5 | captions and chapters on the final clock (`captions/`), the contact sheets, `LEDGER.md`, `DELIVERY.md` | todo |
| 187.6 | the deletions 187.7 lists, by literal path, once the final is proved (table below) | todo |
| 187.7 | hand back Part C | todo |

Deletions (187.7), as made:

| When (UTC) | Deleted (literal path) | Free before / after |
| ---------- | ---------------------- | ------------------- |

## How to resume

- Part B: each queue script resumes from its state and refuses a second copy (its lock). render-pieces.sh keeps any
  piece already in `renders/pieces/` (a half-written piece is `piece-NNN.tmp.mp4`, removed by its trap). finish-film.sh
  takes a step name (join, mux, joins, frames, measure, cuts, sync, sheets); a snapshot folder from an earlier run must be
  removed by its literal path first (`review/film-01/joins/snap`, `review/film-01/frame01/snap`).
- `tools/film-cuts.py` was updated to this film's hosts and carried objects (copy before: `before-B/film-cuts.py`).

- Read the table above and the newest section of `tools/CHANGES.md`.
- A3: if `run-passes-A.state` does not end in `finished`, check `pgrep -f run-passes-A.sh` first. If no copy runs,
  start it again exactly as before (`setsid nohup timeout 10h bash lab/final-run/run-passes-A.sh >>
  lab/final-run/logs/03-run-passes-A.out 2>&1 &` from `l7film/`): merc-queue skips every job whose WebM and
  sidecar are newer than its shot and the bundle, so it resumes from where it stopped. Never two copies (the lock
  refuses a second).
- A4: the same for `run-checks-A.sh`; it skips any scene whose `checks-A/<id>/done` exists.
- Lab files the checks touch are restored from `before/lab-files/` at the end of A4 (the script does it); S8's
  `checks.js` stays re-keyed to scene times (the climb's start + 2.02 s), which is the brief's change.

## The look at items 3 to 6 (the rendered chunks, `lab/final-run/look/`)

- Item 3 (`item3-s02-s03.png`, `item3-drops-zoom.png`): Merc lands 52.03 (eyes shut happy), eyes open by 52.083,
  talking from about 52.13; no eye move from 52.11 to the cut. The landing drops on the floor disk are bright to
  52.267, faint at 52.283 and 52.300 (S2's last frame), a trace at 52.317 (S3's first frame), gone by 52.333: they
  end about one frame after the cut at 52.31 (the finding: a leap 0.25 s earlier is a board change). Tavi in S2's
  last frames: eyes open, no move across the cut.
- Item 4 (`item4-faces.png`): Tavi's eyes still from 62.2 to 62.7 across the cut at 62.545; her blink is 63.27 to
  about 63.45 (shut at 63.333), 0.72 s after the cut.
- Item 5 (`item5-faces-start.png`, `item5-faces-exit.png`): frame 0 Tavi turned left, eyes high on the left
  (on the top bead), settling to Merc by 0.55; at the exit she faces left at 47.45, front at 47.55, and is turned
  right from 47.65 on.
- Item 6 (`item6-faces-first.png`, `item6-faces-looks.png`): listen's wink to 329.90, the shut eye opening at 329.95,
  both eyes open from 330.0, so open at the first look (330.17); each of the six looks turns her head (the face
  goes with the eyes), both eyes open. A blink at 331.1, just after the first look ends (331.08).
