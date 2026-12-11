# Brief: Lesson 6's film, the film fix round after F-01, side A (s01-cold-open to s07-slide (S1 to S7))

The whole film has had its first review round (critic F-01). The lead's call 141 says what
changes. Two builders run this round at once: side A has S1 to S7 and side B has S8 to S14. You are
side A. A second and last film round (F-02, verification) follows, then the owner's look, so
leave nothing of yours undone or unmeasured.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## Read, lean (the model budget is tight)
- `$S/briefs/l6-film-scenes-common.md`: the rules, the standing calls and the Prove section.
- `P/LEAD-ANSWERS.md` call 141 (and 140, the kit pass). Your items: 3's chapter 3 move (S7); 2 (S5, 83 to 99); 4 at 44.0 and 53.9; 6 in S1 to S7; the title's grey field; frame 0's alignment.
- `P/review/critic-F-01/REPORT.md` (the critic, verbatim), and its crops in that folder.
- Your scenes' `BUILD-NOTES.md`, their newest sections only.
- For frame 0: Lesson 5's tease ends at 563.54 in
  `$S/l5film/renders/film-final-60.mp4` (take the frame at 563.45 at full size). Measure its
  beads, rings and "?" and this film's frame 0 on the same scale.
- `P/KIT-PASS.md`, for what the kit now gives (the per-layer push rates, the ring timers,
  `L.RECAP.CUT_ROWS`).

## What you may change
- Your scene files and their labs.
- `P/HANDOFFS.md` and `P/STORYBOARD.md` in rows 1a to 7z and the sections those rows touch, by exact
  replacement only. The other side edits its own rows of the same files at the same time.
- `P/tools/board-geom.py` and `board-sweep.py`, to match, and both must report 0 failures. The
  other side edits them too: re-read the file just before each edit and make each edit one exact
  replacement.
- Your scenes' lab probes, which must all pass. That includes S1's sphere check, and the ring places in S4, S6 and S7, which still expect their
  places from before the kit pass.
- Nothing in the kit, the cue sheet, `script.json`, the audio, the captions or FACTS.
- Back up every file first into `$S/l6-pre-F-fix-A/`, and log every change in
  `P/tools/CHANGES.md`.

## Prove what changed
- **For each item of 141 on your side:** its numbers, with frame-exact stills where timing is the
  point:
  - each move's path, its layer rates and its corner speed;
  - the frames either side of each change;
  - each speaker's host on screen through each of their lines (item 6), as a table of lines.
- **Then:**
  - fresh 60 and 30 fps clips of every scene you changed, with measure.py;
  - the probe;
  - clearance 0;
  - contrast;
  - the root check 0;
  - clock-lint;
  - merc-tags `--check`;
  - the board tools 0;
  - seek order after every new move, with the type re-laid out (128);
  - every cut from frame 0 to S7 to S8.

## Rules
- Every heavy job goes through `$S/bin/heavy`. Run long jobs in the background, give them a
  time limit long enough to finish, and wait for them. Keep BUILD-NOTES.md current so the work
  can resume.
- **Disk is shared.** HyperFrames' extract cache (`/tmp/hyperframes-extract-cache-0`) gains an
  entry per host on every render. Note its entries before each render and remove only the ones
  your render added (the kit pass's `$S/l6-kit-pass/bin/clips.sh` does this; read it). Keep your
  own files under 300 MB, and never delete anything you did not make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- Each item of 141 on your side, with its numbers and paths.
- measure.py's numbers, before and after, for each scene you changed.
- The cuts.
- The docs and tools you changed.
- Anything you decided or could not do.
