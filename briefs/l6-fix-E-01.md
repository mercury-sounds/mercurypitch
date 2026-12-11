# Brief: Lesson 6's film, group E's fix round (s12-recap, s13-next, s14-end)

Group E's three scenes are built and proven. Their first critic asked for one more pass, and the
lead's call 131 says what changes. You make that pass. A second and last critic round
(verification) follows, so leave nothing in 131 undone or unmeasured.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight)
- `$S/briefs/l6-film-scenes-common.md`: the rules, the standing calls and the Prove section.
- `P/review/critic-scenes-E-01/REPORT.md` (the critic, verbatim), and `P/LEAD-ANSWERS.md` calls 131
  and 130.
- `P/lab/s12-recap/BUILD-NOTES.md` and the other two scenes' notes, if they have their own.

## Do item 4 first: the clock
Call 131 item 4 moves the end sting 0.9 s later, by its `gap` in `P/script.json`. Make that change
before any other, so every other fix is built on the new clock.
- Read `P/tools/cues.py` before you run it, and run it only with `--no-tts`. It must call no
  voice service.
- Write the new cue sheet and voice track beside the old ones. Prove that every cue before `end`
  is unchanged to the millisecond, and that `voice.wav` is sample-identical up to 524.04. Then
  move them into place.
- Group D's fix round renders S10 and S11 from the same root at the same time, so a half-written
  file must never be visible.
- Then map S14 and 13b onto the new clock, in HANDOFFS, the STORYBOARD rows and
  `board-sweep.py`.
- Back up every file you change into `$S/l6-pre-E-fix/` first, and log the change in
  `P/tools/CHANGES.md`.

## What you may change
- `P/script.json`: the `end` sting's `gap`, and nothing else.
- What `cues.py --no-tts` writes.
- The three scene files and their labs.
- `P/HANDOFFS.md` and `P/STORYBOARD.md`, in rows 12a to 13b, the end card, and the sections those
  rows touch (the S13-to-S14 cut, the clock-dependent times of S14), by exact replacement only.
  Group D's builder edits its own rows of the same files at the same time.
- S12's first frame stays matched to S11's last (CUT_LINE_A, the rows at 0.24).
- `P/tools/board-geom.py` and `board-sweep.py`, to match; both report 0 failures.
- Nothing in the kit. Log every change in `P/tools/CHANGES.md`.

## Prove what changed
For each item of 131, give its numbers, with frame-exact stills where timing is the point:
- the new clock: the cue diff, and the voice track's identity up to 524.04;
- every frame from 514.3 to 516.2 (the beads and the column's rows);
- the column's row bands and outline levels, in S13 and on the end card;
- 12c's rings against "first note", "second" and the two onsets;
- 12d's five bands and the scale;
- 12h's card at its landing;
- each leave's rise, tracked;
- the Leap title against "Ear";
- the hook's whole-line time after "note?";
- the hops' apex;
- the plates' clearance;
- the card copy against FACTS, word for word;
- the column's steps per frame across the S13-to-S14 cut, rendered from the root;
- the sparkles' call against the performances table.

Then:
- fresh 60 and 30 fps clips of the three scenes, with measure.py;
- the probe;
- clearance 0;
- contrast;
- the root check 0;
- clock-lint;
- merc-tags;
- the board tools 0;
- seek order after any scale change, with the type re-laid out (128);
- the cuts S11 to S12 (the matched cut), S12 to S13 and S13 to S14.

## Rules
- Every heavy job goes through `$S/bin/heavy`. Run long jobs in the background, and keep
  BUILD-NOTES.md current so the work can resume.
- Disk is shared and about 3.3 GB is free, so keep it lean: write clips once, and keep sheets
  small. Never delete anything you did not make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- Each item of 131, with its numbers and paths.
- The new clock: the cue diff, and the identity proof.
- measure.py's numbers, before and after.
- The docs and tools you changed.
- Anything you decided.
