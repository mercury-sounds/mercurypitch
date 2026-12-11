# Brief: Lesson 6's film, group C's fix round (s08-swap, s09-names)

Group C's two scenes are finished and proven. Their first critic asked for one more pass, and the
lead's call 124 says what changes. You make that pass. A second and last critic round
(verification) follows, so leave nothing in 124 undone or unmeasured.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight: read what you need, not everything)
- `$S/briefs/l6-film-scenes-common.md`: the rules, the standing calls and the Prove section.
- `P/review/critic-scenes-C-01/REPORT.md` (the critic's report, verbatim) and `P/LEAD-ANSWERS.md`
  call 124, with 120 to 122 for the background.
- `P/lab/s08-swap/BUILD-NOTES.md` and `P/lab/s09-names/BUILD-NOTES.md`, including the finish's
  sections of 27 November.
- How S7 counts its rows on "semitones" (`P/lab/s07-slide/BUILD-NOTES.md`, fix round, call 113),
  so the counting in S9 speaks the same language.

## What you may change
- The two scene files and their labs.
- `P/HANDOFFS.md` and `P/STORYBOARD.md`, in rows 8a to 9n and in the sections those rows' changes
  touch: F-swap's name, the world place P5a, 9m's framing, and the cuts if a cut's text changes.
  - The S9-to-S10 handoff must not change, since group D builds from it.
  - Edit these files with exact replacements, never by rewriting them whole.
- `P/tools/board-geom.py` and `board-sweep.py`, to match. Both must still report 0 failures.
- Nothing in the kit. Use `L.SPECIMEN.travel` as it is; it takes an optional duration. If the kit
  has no keyboard drawing, draw the keys in the scene.
- Log every change in `P/tools/CHANGES.md`. Back up every file before you change it, into
  `$S/l6-pre-C-fix/`.

## Prove what changed (the common brief's Prove section, and these)
- **The counting:** frame-exact stills of each count in 9d, 9l, 9m and 9n, from its first cell to
  the settle, with each cell's measured gap and its time against its word.
- **8c, the swap:** stills every 0.1 s through both travels, with the peak px a frame, and the
  landings against their word.
- **8f:** stills at `compare`, with the evidence labels at 40 % and their measured gap to the
  question and the pill.
- **8h's push:** the four corners' travel in px a second, and S8's last frame unchanged.
- **9c:** P5a's new place, and the rise at "By".
- **9m:** the 1.5x framing, with the share of the frame the payoff fills, and the labels' new places.
- **The card:** the rows' baseline steps, and the keys.
- **226.4 to 226.8:** every frame of the card's exit.
- **Clips:** fresh 60 and 30 fps clips of both scenes, with measure.py on the 60 fps ones. Report
  the holds per 30 s, the longest hold, and each hold of 0.4 s or more with its word.
- **Checks:**
  - the probe;
  - `tools/clearance.mjs`, with 0 failures;
  - contrast;
  - the root check, with 0 errors;
  - clock-lint, silent;
  - merc-tags `--check`;
  - `board-geom.py` and `board-sweep.py`, with 0 failures.
- **The cuts:** S7 to S8 and S8 to S9, rendered on both sides, and S9's last frame against HANDOFFS'
  C-to-D cut.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
  - Lesson 5's final render holds both slots for an hour or more this morning, so a heavy job may
    wait.
  - Run long jobs in the background and wait for them, rather than polling.
  - Keep BUILD-NOTES.md current as you go, so the work can resume if a limit or a worker restart
    stops you.
- Disk is shared and about 4.5 GB is free. Keep your clips and stills lean, and never delete
  anything you did not make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- Each item of 124's result, with its numbers and the paths of its stills and clips.
- measure.py's numbers before and after.
- Every doc and tool you changed.
- Anything you decided that 124 did not settle.
