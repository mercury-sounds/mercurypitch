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
| A3 | the 28 jobs at 60 fps (`merc-queue.py --order=final`) from `run-passes-A.sh` (lock `run-passes-A.lock`, state `run-passes-A.state`), started 09:27:05 UTC under `timeout 10h`; then roots, joins, verify, extents, tags check and margins, PASSES.md, sheet (`logs/03-*.txt`) | running |
| A4 | `run-checks-A.sh` (lock and state of its own; waits on the passes' lock): per scene a 60 fps clip, measure.py, mholds.py, contrast, clearance, probes; the kit gauge probe; seek order on S2 and S12 (`logs/04-*`) | not started |
| A5 | the items 3 to 6 contact sheet (looked at by eye), `check` again, hand back Part A | not started |

## How to resume

- Read the table above and the newest section of `tools/CHANGES.md`.
- A3: if `run-passes-A.state` does not end in `finished`, check `pgrep -f run-passes-A.sh` first. If no copy runs,
  start it again exactly as before (`setsid nohup timeout 10h bash lab/final-run/run-passes-A.sh >>
  lab/final-run/logs/03-run-passes-A.out 2>&1 &` from `l7film/`): merc-queue skips every job whose WebM and
  sidecar are newer than its shot and the bundle, so it resumes from where it stopped. Never two copies (the lock
  refuses a second).
- A4: the same for `run-checks-A.sh`; it skips any scene whose `checks-A/<id>/done` exists.
- Lab files the checks touch are restored from `before/lab-files/` at the end of A4 (the script does it); S8's
  `checks.js` stays re-keyed to scene times (the climb's start + 2.02 s), which is the brief's change.
