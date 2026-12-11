# Lesson 6's final run: notes to resume from (brief `$S/briefs/l6-final-run.md`)

Run from the film's root (`l6film/`), every heavy job through `$S/bin/heavy`, one at a time.
The log of record is `tools/CHANGES.md` (28 November, the final run). Part A is S1 to S11; Part B
(S12 to S14, the render, the deliverables) waits for the director's word that the six takes are in.

## Where the run is

| Step | What | State |
| ---- | ---- | ----- |
| 0 | Copies of what the run rewrites: `lab/final-run/before/` (14 scene files, `merc/`, `assets/merc/` as `assets-merc/`, `index.html`, `scenes.js`, `review/merc/`, the tools; `before.sha256`) | done |
| A1 | `MIX=full python3 tools/gen-root.py` in place: 12 root `data-duration` values, nothing else (`logs/01-gen-root*.txt`; identical to `$S/l6-voices/root-aside/compositions/`); clock-lint mark on `s12-recap.html:131`, lint silent; `check` 0 errors, 34 warnings, contrast 101/101 (`logs/01-check.txt`) | done |
| A2 | `merc-shots.py --final` with this run's additions (Merc's entrance with Tavi + b4a talk, MERC_IN; a breath in before each host's own sung sound); non-final output proved byte for byte (`nonfinal-check/`); as-is vs new in `shots-asis/`, `shots-new/`; S3 and S4's stand-in tags and gates replaced by the pass's own (probes re-keyed); tags written and checked for S1 to S11 (`logs/03-tags-*`): 40 tags, 0 problems, nearest boundary 7.50 ms | done: do NOT run merc-shots.py again in Part A (it would make every pass stale) |
| A3 | the 20 jobs (S1 to S11, `plan-A.md`, 54,850 frames, about 3.3 h), roots, joins, tags check, verify: `run-passes-A.sh` (state `run-passes-A.state`, lock `run-passes-A.lock`) | done 20:20 UTC (2 h 25 min). roots/joins/verify on the whole project stop on the scratch S12 to S14 chunks, so they were run on `partA-root/` (S1 to S11 only, fresh dumps): verify 20 of 20 whole, joins 16 of 16, `roots.js` = 20 new + 6 scratch S12 to S14 entries kept; tags 11 of 11 scenes 0 problems; sheet `passes-sheet-A.png` (`sheet-A.py`; merc-sheet.py needs S12+) |
| A4a | probes on S1 to S11 (`run-probes-A.sh`, old records in `before/probes/`): S3's two root rows wait for the new `roots.js`; stale old film times re-keyed in S3 (the pull's 7.8 s), S10 (353.90 to 358.50, 381.15 to 382.05) and S11 (the three wipe windows); S8 (2) and S9 (2) fail on the new clock's word timing: findings for the director, not probe faults | done |
| A4b | clearance on S1 to S11 (`run-clearance-A.sh`; old records `before/clearance/`): 0 failures but S4 (2: "mi = F♯" 11.4 px from two stairs at 16.116, motion) and S6 (2: the chapter kicker 10.1 px from two specimen copies at 5.017, motion), both new with the re-time (0 before): findings for the director | done |
| A4c | `run-checks-A.sh` (waits for the passes' lock): probes S3, S4, S10, S11 again; seek order S3, S4; per scene a 60 fps clip (`clips/`, cache in `/dev/shm/l6-final-A`, cleared each time) and measure (`measure/<scene>/`); contrast at re-keyed times (`contrast/`, helper `rekey.py`). State `run-checks-A.state`; rerun skips scenes already measured | done 21:24:55 UTC 28 Nov: probes S3 42/42, S4 35/35, S10 43/43, S11 62/62; seek order S3, S4 0 px; 11 clips (79 MB) and measures; contrast every run passes, 0 findings; holds in `HOLDS-A.md` (S1 to S11 0.63 s per 30 s, was 1.60; no scene over 1) |

## Part A is finished and handed back (3 December). Part B started on the director's word (3 December, after 22:47 UTC)

The six takes are `voice-takes/takes/{b48,b49,b50,b51,b53,o14}.mp3`, eleven_v3, one take per line. They were made
in the account's other workspace with copies of the two voices (Merc `Ivp5Jej5rXt8Jl5NLW1B`, Tavi `XYny48LKIm88HHO5LW6u`,
in place of `B4fBPRmasEsTgd6YlSok` and `nIlUZMilnuQseg9riG4H`); say so in `voice-takes/DECISIONS.md` and `DELIVERY.md`.
Disk is shared with two Lesson 7 builders: stop before a render if free space is under about 300 MB.

| Step | What | State |
| ---- | ---- | ----- |
| B0 | copies of what step 1 rewrites: `lab/final-run/before-B/` (cues.json, index.html, scenes.js, 14 scene files, captions, SCRIPT.md, mix-report; audio checksums) | done |
| B1 | `rerun-six.sh` as written, through `run-B1.sh` (state `run-B1.state`, lock `run-B1.lock`, log `logs/B1-rerun-six.out`, its own logs in `$S/l6-voices/rerun/`); then gen-root in place (`logs/B1-gen-root.txt`), check (`logs/B1-check.json`: 0 errors, 28 warnings, contrast 94/94), clock-lint silent; voice-takes/DECISIONS.md item 3 and `import.py --report` (needs `W2V_MODEL=$S/l5film/models/w2v`) | done 23:03 |
| B2a | item 4 in `merc-shots.py` (Tavi's end `hop`, stops light 0, under --final); S13's stopgap retired, S14's lead gone and Tavi's carry on `L.HOP` (scene edits) | done |
| B2b | `run-B2.sh` (state `run-B2.state`, lock): shots, `prove-shots.py` (S1 to S11 the same), touch S1 to S11 chunks, queue S12 to S14 (6 jobs, 11,162 frames), roots, joins, tags s12/s13/s14, tags check x14, verify, sheet. Rerun skips the done stages | running (shots, proof, touch done) |
| B2c | `run-checks-B.sh` (started 23:12 UTC, detached; waits on run-B2's lock; state `run-checks-B.state`): probes, clearance, seek S13/S14, clips `clips/<s>-60-B.mp4`, `measure-B/`, `contrast-B/`. Group E's records copied to `before-B/probes/` | waiting |
| B3 | `render-pieces.sh` (19 pieces of 1,800 frames, 33,727 frames; each piece in its own heavy slot; lint per piece; state `render-pieces.state`; pieces in `renders/pieces/`, piece projects in `$S/l6film-pieces/`) | not started |
| B4 | `finish-film.sh [step]` (join, mux, joins, frames 0 to 2, scene frames, measure, cuts, sync, sheets; state `finish-film.state`) | done 03:25:50 UTC 4 Dec; join-motion check `review/final-film/joins-motion.md` |
| B5 | deliverables: DELIVERY.md, LEDGER.md (new), captions and chapters paths; delete own pieces once the film is proved | done 4 Dec: `DELIVERY.md`, `LEDGER.md`; pieces and piece projects deleted |

## How to resume Part A

- `python3 -I tools/merc-queue.py --order=final --scenes=s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11 --list`
  shows what is done. If `run-passes-A.sh` is not running (`flock -n lab/final-run/run-passes-A.lock true`
  succeeds), start it again:
  `setsid nohup bash lab/final-run/run-passes-A.sh > lab/final-run/logs/03-run-passes-A.out 2>&1 &`
  (a dead job's `assets/merc/*.part.webm` is rendered again whole).
- `--scenes=` is this run's addition to `merc-queue.py` (tools/CHANGES.md).

## For Part B (from what Part A found)

- `merc-shots.py --final` must run again after the six (S12 and S13 move). A chunk's frames are a pure function
  of the state changes before them (merc-pass.mjs header), and the six change nothing before S12's start
  (469.24), so S1 to S11's passes stay valid: prove it by comparing the new shots' cues, voice, arcs and bias
  before 469.24 with Part A's (copy kept: `lab/final-run/shots-A/`), then render only S12 to S14
  (`--scenes=s12,s13,s14`). The queue's and merc-verify's "newer than the shot" test will call S1 to S11 stale
  after the rewrite: touch their WebMs and sidecars only after that proof, and log it.
- Items 3 and 4 (the end chunks, Tavi's `hop` with no sparkles: `'sparkles': 'none'` is already in every final
  shot) are not built yet.

## LEAD-ANSWERS 148: six fixes in S4, S6, S8 and S9 (3 December)

- Copies first: `lab/final-run/before-148/` (the four scene files, their probe files and records).
- Built: S8 `PUSH_D = min(1.8, rise - 0.05 - b22)`; S8 `SO_RUN = min(0.8, PREDICT_OUT - 0.05 - SO)` (L.run dur SO_RUN - 0.2);
  S9 the push from b27's "letters"; S4 the answer's up-fast exit 12 px (`out.dy * 0.75`); S6 `GROW1 = word('b10', 'The')`.
  S9's ruler rows: not changed (their lights finish 1.07 s before FILL2; what the probe read at FILL2 - 0.05 is the
  count's 1 s hold settling back): the probe reads them at FILL2 - 0.1, the call's rule.
- Measured first at 480 fps (`c148/`): S4's pass is 11.3 px continuously (an alpha-edge frame), S6's 5.2 px (the copies
  cross the kicker's row at ~1800 px a second; the 60 fps run read 10.1). S6 on "The" and on "distance": 0 failures at 60
  fps, still 5.4 to 5.6 px continuously.
- Checks: `run-148.sh` (state `run-148.state`; outputs `c148/`, clips `clips/*-60-148.mp4`): done 02:51 UTC 3 Dec, all
  pass (tools/CHANGES.md, 3 December). Handed back; Part B waits for the six takes.

## Part B: where it stopped (handed back mid-run, 3 December, about 23:15 UTC)

- `run-B2.sh` and `run-checks-B.sh` were left running, detached. If either is gone (its lock is free:
  `flock -n lab/final-run/run-B2.lock true`), restart it with the command in its header. A rerun of run-B2 skips the
  shots, the proof and the touch (they are in its state) and the queue skips done jobs.
- Then: read `run-B2.state` (roots, joins, tags, verify, sheet) and `run-checks-B.state` (probes, clearance, seek,
  holds, contrast); re-key any probe row that holds an old film time, as in part A.
- Then B3: `setsid nohup bash lab/final-run/render-pieces.sh > lab/final-run/logs/B3-render-pieces.out 2>&1 &`
  (written, syntax-checked, not run yet), then B4 `finish-film.sh`, then B5 (DELIVERY.md, LEDGER.md, delete the pieces
  once the film is proved). `straddle.sh` is there for any join the snapshots cannot settle.

## Part B resumed on the director's word (3 December, 23:41 UTC)

- b49 is settled, no retake: Scribe heard the take exactly ("Free: mercurypitch dot com slash pitch training.", word
  times matching its 4.56 s; `$S/l6-voices/b49-scribe.json`). DELIVERY.md names both checks.
- Order: B3 starts as soon as run-B2's state ends "finished" (run-checks-B need not finish first). A real fault in
  S12 to S14 gets the smallest fix and only the pieces from S12's start (piece 15 on) render again.
- run-B2 fails once: restart it once; twice: hand back with the log.

## 4 December, after the container restart (00:24 UTC)

- render-pieces.sh restarted at 00:26 (piece 4's half-done work dir removed first); it skipped pieces 0 to 3 and
  rendered piece 4 whole (00:38). run-checks-B.sh restarted at 00:26 (s14's clip left).
- run-B2's verify and sheet exit 1 are the stale 21 November dumps (and merc-sheet assuming Tavi's end `celebrate`):
  on the view `partB-root/` verify is 26 files, 1 finding (m-orange-s13: 4 identical frames, 67 ms, at 548.38 in
  Tavi's `listen`; RUN_MAX 3 is a 30 fps rule); `merc-sheet.py` fixed; both outputs installed in `merc/review/`.
- S12: two probe rows re-keyed (65/65); one clearance failure fixed in the scene ("+7" drifts 4 px right as it leaves;
  00:32, before any S12 piece); seek order noted (CHANGES.md). The S12 clip in `clips/` predates the fix.
- Next: wait for render-pieces (lock) and run-checks-B (lock), then `finish-film.sh`, then B5.

## B4 and B5, 4 December

- finish-film: joined 33,727 frames; film and music-only 562.117 s, 1080p60, 182 MB each. Measure: holds 0.7 per 30 s,
  longest 0.4 s (460.70, 516.60), no final hold; -16.0 LUFS, LRA 5.1, -2.7 dBTP. Cuts 13 in place. Sync 117/117, -32.0 to
  +6.3 ms. Joins: no repeat or skip; each join is a key frame with a one-frame re-code step, largest at 450.0 (join 15,
  S11's safety text). Holds by scene: all under 1.0 per 30 s but S14 (1.9).
- B5: `DELIVERY.md` and `LEDGER.md` written; `voice-takes/b49-scribe.json` copied from `$S/l6-voices/`; `cuts.md`'s
  title said draft-03 (the script's fixed heading), changed to film-final-60.
- Deleted (all made by this run): `renders/pieces/` (19 pieces, their perf files, list.txt, picture.mp4: 337 MB) and
  `$S/l6film-pieces/` (19 piece projects, 1.3 MB); my /dev/shm scratch files. Disk free after: 4.8 GB.
- Part B is finished.
