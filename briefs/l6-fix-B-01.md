# Brief: Lesson 6's film, group B's fix round (s05-shape, s06-far, s07-slide)

Group B's three scenes are built and proven. Their critic asked for one more pass, and the lead's
calls 111 to 116 say what changes. You make that pass. A second and last critic round
(verification) follows, so leave nothing in 111 to 116 undone or unmeasured.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight: read what you need, not everything)
- `$S/briefs/l6-film-scenes-common.md`: the rules, the standing calls and the Prove section.
  Also read `$S/briefs/l6-film-scenes-B.md`.
- `P/review/critic-scenes-B-01/REPORT.md` (the critic, verbatim) and `P/LEAD-ANSWERS.md` calls 111
  to 116. Every bullet in them is either a change or a check. Two bullets change nothing: the
  beads on the bands' top rows and S7's switch.
- What the builder did: `P/lab/s05-shape/`, `s06-far/` and `s07-slide/` `BUILD-NOTES.md`, and the
  newest entries of `P/tools/CHANGES.md`.
- For the form of a fix round's proof, not its content: the last section of
  `P/lab/s01-cold-open/BUILD-NOTES.md` (group A's fix round, finished 27 November).

## What you may change, beyond the three scene files and their labs
- `L.SPECIMEN.travel` in `P/assets/lib/specimen.js`: an optional duration, with the default
  unchanged (116). Change nothing else in the kit. Every other scene loads the kit too, so
  snapshot a few frames of each scene that calls `L.SPECIMEN`, before and after. They must be
  bit-identical, the way the kit edit of 26 November was checked.
- `P/HANDOFFS.md` and `P/STORYBOARD.md`, only:
  - in rows 5a to 7l, and in the sections those rows' changes touch (§ Framings for F-two under
    115);
  - for 114, as a standing rule for every group, where groups C, D and E will read it: § Type or
    § Codes.
- `P/tools/board-geom.py` and `board-sweep.py`, to match. Both must still report 0 failures.
- Log every one of these in `P/tools/CHANGES.md`.

## Prove what changed (the common brief's Prove section, and these)
- Clips: a fresh 60 fps and 30 fps clip of S5, S6 and S7, with `measure.py` on each 60 fps clip.
  Report frozen time per 30 s and the longest hold, set against the critic's numbers (S7 3.0 s, S6
  1.9 s, S5 1.2 s per 30 s). The target is about 1 s per 30 s, with no hold over 0.5 s and holds
  only in scripted pauses. List every hold that remains, by time, and what is speaking.
- Stills, frame-exact where a timing is the point:
  - S6: 12.4, 17.0, 20.0, 25.0, 27.0 and 30.0, showing the panel, the question and its switch;
  - S7, signature 2: 19.5 to 21.2 and 35.6 to 37.4 every 0.2 s, then 31.4 to 33.2 for "every
    interval" and 41.0 to 44.0 for the definition lighting on its words;
  - S6's and S7's chapter cards at 0.4, 1.2 and 2.0, with the strokes at 10 %;
  - S5: 5.6 to 8.4 (the sweep) and 25.2 to 27.0 (the stretches);
  - S6: 42.0 to 42.2 (the E copy) and 45.2 to 46.1 (the "-1").
- The push (115): the travel of the frame's four corners on the world layer, in px a second, and
  where it drops under 8 px a second.
- Seek order (116): S7 at 59.0, rendered first and rendered after 19.6 and 35.92, with the pixel
  difference. If the browser's raster cache is the cause, show that a straight render in order
  is unaffected.
- Checks:
  - `tools/clearance.mjs`: 0 failures on S5, S6 and S7;
  - contrast at each new label's settled time;
  - the root check: 0 errors;
  - clock-lint: silent;
  - merc-tags `--check`: current;
  - `board-geom.py` and `board-sweep.py`: 0 failures;
  - `CUTS.md` for S4 to S5, S5 to S6 and S6 to S7, and S7's last frame against HANDOFFS' B-to-C cut.
    Group C builds from that frame.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
  - Lesson 5's final render will hold both heavy slots for an hour or more, some time after about
    04:00 UTC, so a heavy job may wait.
  - Run long jobs in the background and wait for them, rather than polling.
  - Keep BUILD-NOTES.md current as you go, so the work can resume if a worker restart or a usage
    limit stops you.
- Disk: about 5 GB is free, and it is shared. Keep clips and stills lean. Never delete anything
  you did not make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- Each call's result (111 to 116), with its numbers and the paths of its stills and clips.
- `measure.py`'s numbers before and after for each scene.
- Every doc and tool you changed.
- Anything you decided that the calls did not settle.
