# Brief: Lesson 7, the climb's picture onto its sound (one kit line, `gauge.js`)

S   = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P   = $S/l7film (this film's HyperFrames project)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## The finding (the sound step's, confirmed by the director)
`climb` is the push note climbing the column in S8 (STORYBOARD 8c to 8j): a line every 0.25 s from
n 0, held on n 8 until 2.75 s, then on to n 24 at 6.5 s, and 0.5 s on A4 to the cue's 7.0 s. FACTS
102, `tools/facts-check.py` (`climb_path`, `SOUNDS['climb']`) and `assets/lib/gauge.js`'s own
header all say so, and the sound is built to it.

The kit's code does not. `assets/lib/gauge.js:47`, `L.GAUGE.climb`'s `at(k)`, gives
`STEP * 8 + HOLD + STEP * (k - 8)` for k over 8. That holds n 8 for 1.0 s, not 0.75, so every move
from n 9 on comes 0.25 s late (n 9 at 3.00 s, A4 at 6.75 s). The picture is late on the climb's
last 16 notes. The director's call (LEAD-ANSWERS 178) is to fix the kit to match the facts.

## The change
- In `assets/lib/gauge.js`, `at(k)` for k over 8 becomes `G.STEP * 8 + G.HOLD + G.STEP * (k - 9)`,
  so n 9 leaves at 2.75 s and n 24 at 6.5 s. Make that change only. The header already says the
  right thing; correct it only if some part of it disagrees.
- Before you edit, copy `gauge.js` to `$S/l7-fix-gauge/gauge.pre.js`.

## The proofs
1. **Picture against sound, in numbers.** In node, read `L.GAUGE.climb`'s breakpoints the way
   `tools/sound-kit.mjs` does (read it), and compare every move's time and line with
   `facts-check.py`'s `climb_path()`: all equal within 1 ms. Do not run `sound-kit.mjs` in place:
   it writes `assets/audio/kit-sound.json`, which the sound step owns. Run a copy that writes in
   `$S/l7-fix-gauge/`, or call its functions without the write.
2. **Who draws the climb.** Prove by search that S8 is the only scene that calls
   `L.GAUGE.climb`, and say what else reads `gauge.js` (for example the mix-up card's trace at
   card size) and whether it moves.
3. **S8's stills.** Render S8 through `tools/lab.mjs`, on the kit before and after, at the climb's
   start, n 8's hold (2.0 and 2.6 s in), n 9 (2.8 s), n 16, n 24 (6.55 s) and the end, in film time
   from `cues.json`. Only the trace, the climbing note and the gauge's fill may change, and only
   from 2.75 s into the climb. Give the changed pixels per still, with crops.
4. **S8's probe** (`lab/s08-middle/`, `checks.js`): run it after the change. Five rows of
   "top dot (24)" failed before the change, on the old kit and the new alike (the kit pass, LEAD-ANSWERS
   177). Say whether they pass now. If one still fails, find out whether the probe or the picture
   is wrong, and say so. You may correct a probe row whose time was wrong; it is a lab file.
5. **The film's checks:** `board-geom.py --tight` and `board-sweep.py` (0 failures), `clock-lint.py`
   on S8 (silent), `merc-tags.py s08-middle --check` (scene ids only: the tool has no help flag),
   and seek order on the climb's window (each still directly, and after t - 0.1 and t - 1/60):
   0 px.
6. Name any line in STORYBOARD, HANDOFFS or BUILD-GUIDE that carries the late times (3.00 s, 6.75 s
   or a 1.0 s hold). Do not edit them: the director does.

## Rules
- Edit only `assets/lib/gauge.js` (that line), S8's probe records and rows in `lab/s08-middle/`, and
  `tools/CHANGES.md` (one entry, newest first). Write your own files in `$S/l7-fix-gauge/`.
- Do not touch the sound step's work: `assets/audio/`, `captions/`, `renders/listen/`,
  `review/sound-01/`, `tools/mix.py`, `captions.py`, `chapters.py`, `sound-kit.mjs`,
  `sound-measure.py` or `sync-check.py`. Do not edit any scene, `cues.json`, `script.json`, FACTS or
  the documents.
- Every render and Chromium run goes through `$S/bin/heavy`, one at a time. Other agents render at
  the same time. Note `/tmp/hyperframes-extract-cache-0`'s entries before each render, and remove
  only the ones your render added.
- Disk is short: keep your new files under 100 MB, and delete your own stills once their numbers
  and crops are written down. Never delete anything you did not make.
- Never production. No commits or pushes. No attribution, emojis or model names in any file.

## Hand back
- The diff of `gauge.js`.
- Proof 1's table (each move: the kit's time, `SOUNDS`' time, the difference).
- Proofs 2 to 5, each with its result, and the paths of the crops.
- Item 6's lines.
- Anything that did not go as written.
