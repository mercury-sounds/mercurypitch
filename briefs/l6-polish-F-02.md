# Brief: Lesson 6's film, the polish after the film's last review round (F-02)

The film's second and last review round (critic F-02) left five mechanical items and nothing
structural. The lead's call 145 says what changes. No critic follows: the owner watches the film
next, so make each change exact and prove it yourself.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## Read, lean (the model budget is tight)
- `$S/briefs/l6-film-scenes-common.md`: the rules, the standing calls and the Prove section.
- `P/LEAD-ANSWERS.md` call 145, with 134, 141 and 144 for the background.
- `P/review/critic-F-02/REPORT.md` (verbatim), and its crops in that folder.
- The newest sections of the BUILD-NOTES.md of S7, S8, S9, S10 and S12.
- For the sound: `P/tools/mix.py` (how the stems are built and balanced) and the rebuild
  sequence in `P/review/sound-01/NOTES.md`. The mixer runs on Lesson 5's interpreter
  (`$S/l5film/.venv/bin/python`), only run, never written to.

## The work (call 145)
1. **The duet: -3 dB.** In `mix.py`, `sing-d`, `count-d`, `sing-f` and `count-f` each take -3 dB
   before the stems are balanced.
2. **The whooshes: -6 dB, with a -6 dB shelf above 2 kHz**, on the `fx` stem.
3. **12c (S12):** the push to the two beads on b45 goes as far as clearance allows, and at least
   1.8x, so the pair fills about 60 % of the frame's height. The bracket draws in place.
4. **381.50 (S10):** the care block's re-wrap runs as the wipe by lines (134), never two wraps
   over each other. Its move up happens while its lines are out.
5. **The room breath:** S7 210 to 223, S8 281.8 to 287.3 and S9 317.2 to 322.1.
   - The room's far layers (glows, bokeh and dust) drift 1 to 2 % on the per-layer rig.
   - The chart and all type stay still.
6. **184.0 (S7):** read the BRIEF and STORYBOARD row 7e. If they have the letters and the gap
   numbers change together at the landing, make them do so.
7. **Then the mix.** Run the rebuild sequence (facts-check, `mix.py`, `captions.py`, `chapters.py`,
   `sound-measure.py`). If `sound-kit.mjs` stops, report why; do not change the scenes to suit it
   without saying so.

## What you may change
- The scene files of S7, S8, S9, S10 and S12, and their labs.
- `P/tools/mix.py`, and `assets/audio/` only through the rebuild sequence.
- `P/HANDOFFS.md` and `P/STORYBOARD.md` in those scenes' rows, by exact replacement only.
- The board tools, to match; both must report 0 failures.
- Nothing in the kit, the cue sheet, `script.json` or FACTS.
- Back up every file first into `$S/l6-pre-F-polish/`, and log every change in
  `P/tools/CHANGES.md`.

## Prove what changed
- **The sound.** Short-term LUFS of the duet, the solo examples and the speech, before and
  after. The whooshes against the pad and the voice: RMS, their own band, and 2 to 8 kHz. The
  full mix's integrated loudness, range and true peak.
- **12c:** the scale, the frame fill, and the clearances at the push.
- **381.50:** every frame from 381.0 to 382.0, with no two wraps overprinting.
- **The room breath:** each span's far-layer drift, and the chart and type standing still (their
  pixel difference across the span).
- **184.0:** frames either side of the landing.
- **The rest:**
  - fresh 60 and 30 fps clips of every scene you changed, with measure.py;
  - the probe;
  - clearance 0;
  - contrast;
  - the root check 0;
  - clock-lint;
  - merc-tags `--check`;
  - the board tools 0;
  - seek order after every new move;
  - the cuts S6 to S7 through S12 to S13.

## Rules
- Every heavy job goes through `$S/bin/heavy`. Run long jobs in the background, give them a
  time limit long enough to finish, and wait for them. Keep BUILD-NOTES.md current so the work
  can resume.
- **Disk is shared** (about 3.5 GB free). HyperFrames' extract cache
  (`/tmp/hyperframes-extract-cache-0`) gains an entry per host on every render. Note its entries
  before each render and remove only those your render added (`$S/l6-kit-pass/bin/clips.sh`
  shows how). Keep your own files under 300 MB, and never delete anything you did not make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- Each item of 145, with its numbers and paths.
- measure.py's numbers before and after, per scene changed.
- The sound tables.
- The docs and tools you changed.
- Anything you decided or could not do.
