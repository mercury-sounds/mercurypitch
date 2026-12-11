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
| A4 | `run-checks-A.sh` (13:43 to 15:12 UTC, `checks-A/`): check, kit gauge probe, seek order S2 and S12, per scene probe, clearance, 60 fps clip, measure.py, mholds.py, contrast; lab projects put back. All pass but S8's clearance (2 failures at 54.95, a finding: `checks-A/s08-middle/shots/`, `run-extra-A.sh`). Holds: `holds-table.py` | done |
| A5 | the items 3 to 6 look (`lab/final-run/look36.py`, `faces.py`, sheets in `look/`): items 3 to 6 drawn from the rendered chunks and looked at (10:20 and 12:20 UTC); what was seen is under "The look" below; then hand back Part A | handing back 15:20 UTC |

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
